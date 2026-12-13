"""Offline HTML reference and fragment review; no URL fetching or source execution."""
import argparse
import json
import os
import stat
from html.parser import HTMLParser
from pathlib import Path, PurePosixPath
from urllib.parse import unquote, urlsplit

HTML = {'.html', '.htm'}
IGNORE = {'.git', '.hg', '.svn', '__pycache__', 'node_modules', '.venv', 'venv'}
MAX_ENTRIES = 10000
MAX_DEPTH = 64
MAX_HTML = 500
MAX_FILE = 1024 * 1024
MAX_TOTAL = 8 * 1024 * 1024
MAX_FINDINGS = 1000
ATTRIBUTES = {'a': ('href',), 'area': ('href',), 'link': ('href',),
              'img': ('src',), 'script': ('src',), 'iframe': ('src',),
              'audio': ('src',), 'video': ('src', 'poster'), 'source': ('src',),
              'track': ('src',), 'object': ('data',), 'embed': ('src',),
              'input': ('src',)}


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.anchors, self.refs = set(), []
        self.base = False
        self.duplicate_anchors = []

    def handle_starttag(self, tag, attrs):
        fields = {}
        for key, value in attrs:
            fields.setdefault(key, value)
        line = self.getpos()[0]
        anchors = {fields.get('id')}
        if tag == 'a':
            anchors.add(fields.get('name'))
        for anchor in anchors - {None, ''}:
            if anchor in self.anchors:
                self.duplicate_anchors.append(line)
            self.anchors.add(anchor)
        if tag == 'base' and fields.get('href') is not None:
            self.base = True
        for attr in ATTRIBUTES.get(tag, ()):
            if fields.get(attr) is not None:
                self.refs.append((line, fields[attr]))

    handle_startendtag = handle_starttag


def local_target(source, value):
    """Return (relative target, fragment), None for nonlocal, or raise ValueError."""
    value = value.strip()
    if not value:
        return source, ''
    if any(ord(c) < 32 or ord(c) == 127 for c in value) or '\\' in value:
        raise ValueError('ambiguous-reference')
    parsed = urlsplit(value)
    if parsed.scheme or parsed.netloc or value.startswith('//'):
        return None
    raw = unquote(parsed.path, errors='strict')
    # Only a literal directive delimiter ends the fallback anchor.
    fragment = unquote(parsed.fragment.partition(':~:')[0], errors='strict')
    if '\\' in raw or any(ord(c) < 32 or ord(c) == 127 for c in raw):
        raise ValueError('ambiguous-reference')
    if not raw:
        return source, fragment
    parts = [] if raw.startswith('/') else list(PurePosixPath(source).parent.parts)
    for item in raw.split('/'):
        if item in ('', '.'):
            continue
        if item == '..':
            if not parts:
                raise ValueError('outside-root')
            parts.pop()
        else:
            parts.append(item)
    result = '/'.join(parts)
    if raw.endswith('/') or raw.rsplit('/', 1)[-1] in ('.', '..'):
        result = result + '/' if result else '/'
    return result, fragment


def check_site(path):
    """Inspect a selected directory, not a web origin. Reports omit URL values."""
    # Check every component before normalizing paths such as link/../site.
    supplied = Path(path)
    absolute = supplied if supplied.is_absolute() else Path.cwd() / supplied
    for item in (*reversed(absolute.parents), absolute):
        if item.is_symlink() or not item.is_dir():
            raise ValueError('Select an existing directory without symlink components.')
    root = Path(os.path.abspath(absolute))
    findings, issues, files, dirs, pages = [], set(), set(), {''}, {}
    count = total = 0
    skipped = set()

    def finding(source, line, rule):
        if len(findings) >= MAX_FINDINGS:
            issues.add('finding-limit')
            return
        findings.append({'path': source, 'line': line, 'rule': rule})

    def walk(folder, depth=0):
        nonlocal count, total
        if depth > MAX_DEPTH:
            skipped.add(Path(folder).relative_to(root).as_posix())
            issues.add('depth-limit'); return
        try:
            with os.scandir(folder) as iterator:
                entries = []
                for entry in iterator:
                    count += 1
                    if count > MAX_ENTRIES:
                        issues.add('entry-limit'); return
                    entries.append(entry)
            for entry in sorted(entries, key=lambda e: e.name):
                if count > MAX_ENTRIES:
                    return
                rel = Path(entry.path).relative_to(root).as_posix()
                if entry.is_symlink():
                    skipped.add(rel)
                    issues.add('symlink-skipped'); continue
                if entry.is_dir(follow_symlinks=False):
                    if entry.name in IGNORE:
                        skipped.add(rel)
                        issues.add('excluded-directory'); continue
                    dirs.add(rel); walk(entry.path, depth+1); continue
                if not entry.is_file(follow_symlinks=False):
                    skipped.add(rel)
                    issues.add('nonregular-skipped'); continue
                files.add(rel)
                if Path(rel).suffix.lower() not in HTML:
                    continue
                if len(pages) >= MAX_HTML:
                    issues.add('html-limit'); continue
                if entry.stat(follow_symlinks=False).st_size > MAX_FILE or total >= MAX_TOTAL:
                    issues.add('byte-limit'); continue
                try:
                    fd = os.open(entry.path, os.O_RDONLY | getattr(os, 'O_NOFOLLOW', 0) | getattr(os, 'O_NONBLOCK', 0))
                    with os.fdopen(fd, 'rb') as stream:
                        if not stat.S_ISREG(os.fstat(stream.fileno()).st_mode):
                            issues.add('nonregular-skipped'); continue
                        budget = min(MAX_FILE, MAX_TOTAL-total)
                        data = stream.read(budget+1)
                    total += len(data)
                    if len(data) > budget:
                        issues.add('byte-limit'); continue
                    page = Page()
                    page.feed(data.decode('utf-8-sig').replace('\r\n', '\n').replace('\r', '\n'))
                    page.close()
                    pages[rel] = page
                except (OSError, UnicodeError, ValueError, AssertionError):
                    issues.add('unreadable-html')
        except OSError:
            skipped.add(Path(folder).relative_to(root).as_posix())
            issues.add('unreadable-directory')
    walk(root)

    def inventory_uncertain(target):
        if 'entry-limit' in issues or '.' in skipped:
            return True
        if not skipped:
            return False
        # Only walk prefixes that could have appeared in the bounded inventory.
        parts = target.split('/', MAX_DEPTH + 1)[:MAX_DEPTH + 1]
        return any('/'.join(parts[:i]) in skipped for i in range(1, len(parts) + 1))

    external = 0
    for source, page in sorted(pages.items()):
        for line in page.duplicate_anchors:
            finding(source, line, 'duplicate-anchor')
        if page.base:
            issues.add('base-href-not-resolved'); continue
        for line, value in page.refs:
            try:
                resolved = local_target(source, value)
            except (ValueError, UnicodeError):
                finding(source, line, 'ambiguous-or-outside-root'); continue
            if resolved is None:
                external += 1; continue
            target, fragment = resolved
            directory = target.rstrip('/')
            if directory in dirs:
                target = (directory + '/' if directory else '') + 'index.html'
            if target not in files:
                if not inventory_uncertain(target):
                    finding(source, line, 'missing-local-target')
                else:
                    issues.add('target-inventory-incomplete')
                continue
            if fragment and Path(target).suffix.lower() in HTML:
                if target not in pages:
                    issues.add('anchor-target-unreadable')
                elif fragment not in pages[target].anchors and fragment.lower() != 'top':
                    finding(source, line, 'missing-anchor')
    if not pages:
        issues.add('no-html-read')
    return {'tool': 'nudisco ai static website integrity', 'schema_version': 1,
            'status': 'incomplete' if issues else ('review-needed' if findings else 'no-findings'),
            'complete': not issues, 'html_files': len(pages), 'bytes_read': total,
            'external_references_not_checked': external, 'findings': findings,
            'coverage_issues': sorted(issues)}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('path', help='Root of the local generated static website')
    parser.add_argument('--format', choices=('text', 'json'), default='text')
    args = parser.parse_args(argv)
    try:
        result = check_site(args.path)
    except (OSError, ValueError):
        result = {'tool': 'nudisco ai static website integrity', 'status': 'invalid-input', 'complete': False}
    if args.format == 'json':
        print(json.dumps(result, ensure_ascii=True, indent=2))
    else:
        print(result['tool'] + ' — ' + result['status'])
        for item in result.get('findings', []):
            print(f"{json.dumps(item['path'], ensure_ascii=True)}:{item['line']} [{item['rule']}]")
        for issue in result.get('coverage_issues', []):
            print('Coverage: ' + issue)
        print('HTML files: ' + str(result.get('html_files', 0)))
    return {'no-findings': 0, 'invalid-input': 2}.get(result['status'], 1)


if __name__ == '__main__':
    raise SystemExit(main())
