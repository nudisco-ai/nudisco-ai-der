"""Bounded, offline source review for nudisco ai der; never executes input."""

import argparse
import io
import json
import os
import re
import stat
import sys
from html import unescape
from html.parser import HTMLParser
from pathlib import Path


EXTENSIONS = {'.html', '.htm', '.css', '.js', '.mjs'}
IGNORED_DIRECTORIES = {'.git', '.hg', '.svn', '.venv', 'venv',
                       'node_modules', '__pycache__'}
DEFAULTS = dict(max_files=200, max_file_bytes=1048576,
                max_total_bytes=8388608, max_entries=10000)
CEILINGS = dict(max_files=10000, max_file_bytes=16777216,
                max_total_bytes=67108864, max_entries=100000)
MAX_RECORDS = 1000
MAX_DEPTH = 64
MAX_PATH_LENGTH = 512
NOTES = [
    'Potential patterns only: comments and strings can match; computed or '
    'obfuscated behavior can be missed.',
    'Complete means selected source was read within the stated scope and '
    'limits; it is not a privacy, security or browser-behavior verdict.',
    'No code execution, dependency resolution, network requests, browser '
    'inspection or hosting/header inspection is performed.',
    'Source excerpts and destination values are omitted; relative filenames '
    'can still disclose private information.',
]

# Fixed messages deliberately exclude source values and destination strings.
JS_RULES = [
    ('js-fetch', 'network', r'\bfetch\s*\(',
     'Fetch API reference; review its trigger, destination and request data.'),
    ('js-xhr', 'network', r'\bXMLHttpRequest\b',
     'XMLHttpRequest reference; review its trigger and request data.'),
    ('js-beacon', 'network', r'\bsendBeacon\s*\(',
     'Beacon API reference; review background transmission and request data.'),
    ('js-connection', 'network', r'\b(?:WebSocket|EventSource)\s*\(',
     'Persistent connection API reference; review its destination and lifetime.'),
    ('js-worker', 'execution', r'\b(?:Worker|SharedWorker|importScripts)\s*\(',
     'Worker or worker-import reference; inspect the separate code and requests.'),
    ('js-service-worker', 'storage', r'\bserviceWorker\s*\.\s*register\s*\(',
     'Service worker registration reference; review lifetime, caching and requests.'),
    ('js-module-import', 'execution', r'\bimport\s*\(',
     'Dynamic module import reference; inspect the selected module separately.'),
    ('js-module-reference', 'resource',
     r'\bimport\s*[\'\"]|\b(?:import|export)\b[^;\r\n]{0,512}?\bfrom\s*[\'\"]',
     'Module reference; inspect the selected module and any deployed requests.'),
    ('js-cookie', 'storage', r'\bdocument\s*\.\s*cookie\b|\bcookieStore\b',
     'Cookie API reference; review reads, writes, lifetime and consent.'),
    ('js-web-storage', 'storage', r'\b(?:localStorage|sessionStorage)\b',
     'Web Storage reference; review keys, lifetime and consent.'),
    ('js-indexeddb', 'storage', r'\bindexedDB\b',
     'IndexedDB reference; review stored data, lifetime and consent.'),
    ('js-cache-storage', 'storage',
     r'\bcaches\s*\.\s*(?:open|match|delete|keys|has)\s*\(',
     'Cache Storage reference; distinguish application storage from HTTP cache.'),
    ('js-dynamic-code', 'execution', r'\b(?:eval|Function)\s*\(',
     'Dynamic code evaluation reference; its resulting behavior is not inspected.'),
    ('js-string-timer', 'execution',
     r'\b(?:setTimeout|setInterval)\s*\(\s*[\'\"]',
     'String-valued timer reference; its resulting code is not inspected.'),
]
JS_RULES = [(rule, category, re.compile(pattern), message)
            for rule, category, pattern, message in JS_RULES]
CSS_URL = re.compile(r'\burl\s*\(\s*([^\)\r\n]{0,4096})\)', re.IGNORECASE)
CSS_IMPORT = re.compile(r'@import\b', re.IGNORECASE)
# Match complete attribute values, including quoted text containing apparent
# attributes. Used only to locate character references in parsed start tags.
ATTRIBUTE = re.compile(r'''(?<=[\s/])([^\s"'=<>/]+)\s*=\s*("[^"]*"|'[^']*'|[^\s>]+)''')


class InvalidInput(ValueError):
    """Only fixed, non-sensitive explanations are used for invalid inputs."""


class StopScan(Exception):
    pass


class Review:
    def __init__(self, limits):
        self.limits = limits
        self.findings = []
        self.skipped = []
        self.issues = set()
        self.seen = set()
        self.files_considered = 0
        self.files_scanned = 0
        self.bytes_scanned = 0
        self.bytes_read = 0
        self.entries_examined = 0
        self.ignored_directories = 0
        self.other_files = 0

    def add(self, record, skipped=False):
        if not skipped:
            key = (record['path'], record['line'], record['rule'])
            if key in self.seen:
                return
        if len(self.findings) + len(self.skipped) >= MAX_RECORDS:
            self.issues.add('report-record-limit')
            raise StopScan
        if skipped:
            self.issues.add(record['reason'])
            self.skipped.append(record)
        else:
            self.seen.add(key)
            self.findings.append(record)

    def skip(self, path, reason):
        self.add({'path': path[:MAX_PATH_LENGTH], 'reason': reason}, skipped=True)

    def finding(self, path, line, category, rule, message):
        self.add(dict(path=path, line=line, category=category,
                      rule=rule, message=message))

    def result(self):
        complete = not self.issues
        status = ('incomplete' if not complete else
                  'review-needed' if self.findings else 'no-patterns-found')
        return dict(schema_version=1, tool='nudisco ai site inspector',
                    status=status, complete=complete,
                    files_considered=self.files_considered,
                    files_scanned=self.files_scanned,
                    bytes_scanned=self.bytes_scanned, bytes_read=self.bytes_read,
                    entries_examined=self.entries_examined,
                    ignored_directories=self.ignored_directories,
                    other_files=self.other_files,
                    findings=sorted(self.findings,
                                    key=lambda x: (x['path'], x['line'], x['rule'])),
                    skipped=sorted(self.skipped, key=lambda x: (x['path'], x['reason'])),
                    coverage_issues=sorted(self.issues),
                    limits={**self.limits, 'max_records': MAX_RECORDS,
                            'max_depth': MAX_DEPTH, 'max_path_length': MAX_PATH_LENGTH},
                    scope={'extensions': sorted(EXTENSIONS),
                           'ignored_directories': sorted(IGNORED_DIRECTORIES)},
                    notes=NOTES.copy())


def scan_js(source, path, review):
    for rule, category, pattern, message in JS_RULES:
        line, previous = 1, 0
        for match in pattern.finditer(source):
            line += source.count('\n', previous, match.start())
            previous = match.start()
            review.finding(path, line, category, rule, message)


def resource_kind(value):
    value = value.strip().lower()
    if not value or value.startswith('#'):
        return None
    if value.startswith(('http:', 'https:', '//')):
        return 'absolute'
    if value.startswith(('data:', 'blob:')):
        return 'embedded'
    return 'other'


def resource_finding(value, path, line, review, rule):
    kind = resource_kind(value)
    if kind is None:
        return
    messages = {
        'absolute': 'Absolute or scheme-relative resource reference; review its destination.',
        'embedded': 'Embedded or object resource reference; its payload is not recursively inspected.',
        'other': 'Resource reference may load additional content; review the referenced file and deployed requests.',
    }
    review.finding(path, line, 'resource', rule + '-' + kind, messages[kind])


def scan_css(source, path, review):
    line, previous = 1, 0
    for match in CSS_IMPORT.finditer(source):
        line += source.count('\n', previous, match.start())
        previous = match.start()
        review.finding(path, line,
                       'resource', 'css-import',
                       'Stylesheet import reference; inspect the imported content separately.')
    line, previous = 1, 0
    for match in CSS_URL.finditer(source):
        line += source.count('\n', previous, match.start())
        previous = match.start()
        resource_finding(match[1].strip().strip('\'"'), path,
                         line,
                         review, 'css-resource')


class MarkupReview(HTMLParser):
    def __init__(self, path, review, source):
        super().__init__(convert_charrefs=True)
        self.path, self.review = path, review
        self.source = source
        self.output = io.StringIO()
        self.line, self.line_start, self.copied = 1, 0, 0

    def decode_inline(self):
        """Substitute inline values in a lexical copy, preserving physical lines."""
        raw = self.get_starttag_text()
        if '&' not in raw:
            return
        line, column = self.getpos()
        seen = set()
        for match in ATTRIBUTE.finditer(raw):
            name, value = match[1].lower(), match[2]
            if name in seen:
                continue
            seen.add(name)
            if '&' not in value or not (name.startswith('on') or name == 'style'):
                continue
            while self.line < line:
                self.line_start = self.source.index('\n', self.line_start) + 1
                self.line += 1
            start = self.line_start + column + match.start(2)
            self.output.write(self.source[self.copied:start])
            # Character references can introduce whitespace but no source lines.
            self.output.write(re.sub(r'[^\n]+', lambda m: unescape(m[0]).replace('\n', ' '), value))
            self.copied = start + len(value)

    def lexical_source(self):
        if not self.copied:
            return self.source
        self.output.write(self.source[self.copied:])
        return self.output.getvalue()

    def handle_starttag(self, tag, attrs):
        line = self.getpos()[0]
        first_attrs = {}
        for name, value in attrs:
            first_attrs.setdefault(name, value)
        attrs = first_attrs
        find = lambda category, rule, message: self.review.finding(
            self.path, line, category, rule, message)
        resources = {
            'src': {'script', 'img', 'iframe', 'audio', 'video', 'source',
                    'track', 'input', 'embed'},
            'href': {'link', 'image', 'use'},
            'xlink:href': {'image', 'use'},
            'poster': {'video'}, 'data': {'object'},
            'background': {'body', 'table', 'td', 'th'},
        }
        for attribute, tags in resources.items():
            if tag in tags and attrs.get(attribute):
                resource_finding(attrs[attribute], self.path, line, self.review,
                                 'html-resource')
        if tag in {'img', 'source'} and attrs.get('srcset'):
            find('resource', 'html-srcset',
                 'Responsive resource candidates; review each candidate and deployed requests.')
        if tag in {'a', 'area'}:
            if resource_kind(attrs.get('href') or '') == 'absolute':
                find('navigation', 'html-navigation',
                     'Absolute navigation link; a user action may contact its destination.')
            if attrs.get('ping'):
                find('network', 'html-link-ping',
                     'Link ping attribute; review requests triggered by navigation.')
        if tag == 'form' or 'formaction' in attrs:
            find('network', 'html-form',
                 'Form submission target; review submitted fields and destination.')
        if tag == 'base' and 'href' in attrs:
            find('navigation', 'html-base',
                 'Base URL changes relative URL resolution; review all affected references.')
        if tag == 'meta' and (attrs.get('http-equiv') or '').lower() == 'refresh':
            find('navigation', 'html-refresh',
                 'Refresh directive; review timed navigation and its destination.')
        if 'srcdoc' in attrs:
            find('execution', 'html-srcdoc',
                 'Embedded HTML document; its contents are not recursively inspected.')
        for name, value in attrs.items():
            if value and name in {'src', 'href', 'action', 'formaction'} and \
                    value.strip().lower().startswith('javascript:'):
                find('execution', 'html-script-url',
                     'Script-valued URL reference; review the resulting code separately.')
        self.decode_inline()

    handle_startendtag = handle_starttag


def inspect_source(source, suffix, path, review):
    if suffix in {'.html', '.htm'}:
        parser = MarkupReview(path, review, source)
        try:
            parser.feed(source)
            parser.close()
        except (AssertionError, ValueError):
            review.skip(path, 'markup-parse-error')
        # One lexical pass per language, including comments and ordinary text.
        lexical = parser.lexical_source()
        scan_js(lexical, path, review)
        scan_css(lexical, path, review)
    elif suffix == '.css':
        scan_css(source, path, review)
    else:
        scan_js(source, path, review)


def read_candidate(path, relative, review):
    if review.files_considered >= review.limits['max_files']:
        review.skip(relative, 'file-count-limit')
        raise StopScan
    review.files_considered += 1
    remaining = review.limits['max_total_bytes'] - review.bytes_read
    if remaining <= 0:
        review.skip(relative, 'total-byte-limit')
        raise StopScan
    flags = os.O_RDONLY | getattr(os, 'O_NOFOLLOW', 0) | getattr(os, 'O_NONBLOCK', 0)
    try:
        descriptor = os.open(path, flags)
        with os.fdopen(descriptor, 'rb') as stream:
            before = os.fstat(stream.fileno())
            if not stat.S_ISREG(before.st_mode):
                review.skip(relative, 'non-regular-file')
                return
            if before.st_size > review.limits['max_file_bytes']:
                review.skip(relative, 'file-byte-limit')
                return
            if before.st_size > remaining:
                review.skip(relative, 'total-byte-limit')
                raise StopScan
            data = stream.read(min(review.limits['max_file_bytes'] + 1, remaining))
            review.bytes_read += len(data)
            after = os.fstat(stream.fileno())
            if (before.st_size, before.st_mtime_ns, before.st_ino) != \
                    (after.st_size, after.st_mtime_ns, after.st_ino) or \
                    len(data) != before.st_size:
                review.skip(relative, 'file-changed-during-read')
                return
    except OSError:
        review.skip(relative, 'unreadable-file')
        return
    try:
        source = data.decode('utf-8-sig').replace('\r\n', '\n').replace('\r', '\n')
    except UnicodeDecodeError:
        review.skip(relative, 'non-utf8-file')
        return
    if '\0' in source:
        review.skip(relative, 'nul-containing-file')
        return
    review.files_scanned += 1
    review.bytes_scanned += len(data)
    inspect_source(source, path.suffix.lower(), relative, review)


def walk(directory, root, review, depth=0):
    relative = directory.relative_to(root).as_posix()
    if depth > MAX_DEPTH:
        review.skip(relative, 'directory-depth-limit')
        return
    remaining = review.limits['max_entries'] - review.entries_examined
    entries = []
    try:
        with os.scandir(directory) as iterator:
            for entry in iterator:
                if len(entries) >= remaining:
                    review.skip(relative, 'directory-entry-limit')
                    raise StopScan
                entries.append(entry)
    except OSError:
        review.skip(relative, 'unreadable-directory')
        return
    review.entries_examined += len(entries)
    for entry in sorted(entries, key=lambda item: item.name):
        path = Path(entry.path)
        relative = path.relative_to(root).as_posix()
        if len(relative) > MAX_PATH_LENGTH:
            review.skip(relative, 'path-length-limit')
            continue
        try:
            mode = entry.stat(follow_symlinks=False).st_mode
        except OSError:
            review.skip(relative, 'unreadable-entry')
            continue
        if stat.S_ISLNK(mode):
            review.skip(relative, 'symlink')
        elif stat.S_ISDIR(mode):
            if entry.name in IGNORED_DIRECTORIES:
                review.ignored_directories += 1
            else:
                walk(path, root, review, depth + 1)
        elif not stat.S_ISREG(mode):
            review.skip(relative, 'non-regular-file')
        elif path.suffix.lower() in EXTENSIONS:
            read_candidate(path, relative, review)
        else:
            review.other_files += 1


def inspect_site(path, **limits):
    """Read a local file/tree; return only bounded, redacted potential findings."""
    if limits.keys() - DEFAULTS.keys():
        raise InvalidInput('Unknown inspection limit.')
    limits = {**DEFAULTS, **limits}
    if any(type(value) is not int or not 1 <= value <= CEILINGS[key]
           for key, value in limits.items()):
        raise InvalidInput('Inspection limits must be positive integers within documented ceilings.')
    try:
        supplied = Path(path)
        absolute = supplied if supplied.is_absolute() else Path.cwd() / supplied
        # Inspect lexical components before normalization can erase link/.. .
        for component in [*reversed(absolute.parents), absolute]:
            if stat.S_ISLNK(component.lstat().st_mode):
                raise InvalidInput('Input path must not contain symlink components.')
        root = Path(os.path.abspath(absolute))
        mode = root.lstat().st_mode
    except (OSError, TypeError, ValueError) as error:
        if isinstance(error, InvalidInput):
            raise
        raise InvalidInput('Input path could not be inspected.') from None
    if not (stat.S_ISDIR(mode) or stat.S_ISREG(mode)):
        raise InvalidInput('Input must be a regular file or directory.')
    if stat.S_ISREG(mode) and root.suffix.lower() not in EXTENSIONS:
        raise InvalidInput('Input file extension is outside the documented scope.')
    review = Review(limits)
    try:
        if stat.S_ISDIR(mode):
            walk(root, root, review)
        elif len(root.name) > MAX_PATH_LENGTH:
            review.skip(root.name, 'path-length-limit')
        else:
            read_candidate(root, root.name, review)
        if review.files_scanned == 0:
            review.skip('.', 'no-supported-source-read')
    except StopScan:
        pass
    return review.result()


def render_text(report):
    lines = [f"nudisco ai site inspector — {report['status']}",
             f"Selected files read: {report['files_scanned']}; bytes read: {report['bytes_read']}",
             f"Potential findings: {len(report['findings'])}; skipped entries: {len(report['skipped'])}"]
    for finding in report['findings']:
        path = json.dumps(finding['path'], ensure_ascii=True)
        lines.append(f"{path}:{finding['line']} [{finding['rule']}] {finding['message']}")
    for skipped in report['skipped']:
        path = json.dumps(skipped['path'], ensure_ascii=True)
        lines.append(f"{path} [skipped: {skipped['reason']}]")
    if report['coverage_issues']:
        lines.append('Coverage issues: ' + ', '.join(report['coverage_issues']))
    lines.extend(report['notes'])
    return '\n'.join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(
        description='nudisco ai offline source inspector; potential patterns, not a privacy verdict.')
    parser.add_argument('path', help='Local HTML/HTM/CSS/JS/MJS file or source directory.')
    parser.add_argument('--format', choices=('text', 'json'), default='text')
    for name, default in DEFAULTS.items():
        parser.add_argument('--' + name.replace('_', '-'), type=int, default=default,
                            help=f'Default {default}; allowed 1..{CEILINGS[name]}.')
    args = parser.parse_args(argv)
    try:
        report = inspect_site(args.path, **{key: getattr(args, key) for key in DEFAULTS})
    except InvalidInput as error:
        report = dict(schema_version=1, tool='nudisco ai site inspector',
                      status='invalid-input', complete=False, message=str(error))
        print(json.dumps(report, ensure_ascii=True) if args.format == 'json'
              else 'nudisco ai site inspector — invalid-input\n' + str(error))
        return 2
    print(json.dumps(report, ensure_ascii=True, indent=2) if args.format == 'json'
          else render_text(report))
    return 0 if report['status'] == 'no-patterns-found' else 1


if __name__ == '__main__':
    sys.exit(main())
