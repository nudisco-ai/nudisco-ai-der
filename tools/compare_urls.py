"""Compare two local, single-origin lists of public URLs without fetching them."""

import argparse
import json
import os
import re
import stat
import sys
from pathlib import Path
from urllib.parse import urlsplit


MAX_BYTES = 1024 * 1024
MAX_LINES = 10000
MAX_URL = 4096
LABEL = re.compile(r'[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?')


def read_list(path):
    path = Path(path).absolute()
    if any(p.is_symlink() for p in (path, *path.parents)) or not path.is_file():
        raise ValueError('Select a regular file without symlinks.')
    flags = os.O_RDONLY | getattr(os, 'O_NOFOLLOW', 0) | getattr(os, 'O_NONBLOCK', 0)
    with os.fdopen(os.open(path, flags), 'rb') as stream:
        if not stat.S_ISREG(os.fstat(stream.fileno()).st_mode):
            raise ValueError('Select a regular file.')
        data = stream.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise ValueError('File exceeds 1 MiB.')
    try:
        return data.decode('utf-8-sig').replace('\r\n', '\n')
    except UnicodeError:
        raise ValueError('Expected UTF-8 text.') from None


def url_key(value):
    """Normalize only the origin and an empty path. Keep query order and spelling."""
    if (len(value) > MAX_URL or not value.isprintable() or
            any(c.isspace() or c in '#\\<>"' for c in value) or
            re.search(r'%(?![0-9A-Fa-f]{2})', value)):
        raise ValueError
    url = urlsplit(value)
    host = url.hostname or ''
    if (url.scheme not in ('http', 'https') or url.username is not None or
            url.netloc.endswith(':') or not url.netloc.isascii() or len(host) > 253 or
            not all(LABEL.fullmatch(part) for part in host.split('.'))):
        raise ValueError
    port = url.port if url.port is not None else (443 if url.scheme == 'https' else 80)
    if not port:
        raise ValueError
    return (url.scheme, host, port), (url.path or '/', '?' in value, url.query)


def inventory(path, label, origin=None):
    try:
        data = read_list(path)
    except OSError:
        raise ValueError(f'{label} cannot be read.') from None
    except ValueError as error:
        raise ValueError(f'{label} — {error}') from None
    lines = {}
    duplicates = []
    for number, value in enumerate(data.removesuffix('\n').split('\n'), 1):
        if number > MAX_LINES:
            raise ValueError(f'{label} exceeds {MAX_LINES} lines.')
        if not value:
            continue
        try:
            current, key = url_key(value)
        except ValueError:
            raise ValueError(f'{label} line {number} has an unsupported URL.') from None
        if origin is None:
            origin = current
        if current != origin:
            raise ValueError(f'{label} line {number} has a different origin.')
        if key in lines:
            duplicates.append([lines[key], number])
        else:
            lines[key] = number
    if not lines:
        raise ValueError(f'{label} has no URLs.')
    return origin, lines, duplicates


def compare(expected, actual):
    origin, left, left_repeats = inventory(expected, 'Expected')
    _, right, right_repeats = inventory(actual, 'Actual', origin)
    missing = [line for key, line in left.items() if key not in right]
    extra = [line for key, line in right.items() if key not in left]
    return dict(match=not (missing or extra or left_repeats or right_repeats),
                expected_unique=len(left), actual_unique=len(right),
                missing_expected_lines=missing, extra_actual_lines=extra,
                expected_duplicates=left_repeats, actual_duplicates=right_repeats)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('expected', help='Reference text file, one absolute HTTP(S) URL per line')
    parser.add_argument('actual', help='Generated text file for the same origin')
    args = parser.parse_args(argv)
    try:
        result = compare(args.expected, args.actual)
    except ValueError as error:
        parser.error(str(error))
    print(json.dumps(result, sort_keys=True))
    return 0 if result['match'] else 1


if __name__ == '__main__':
    sys.exit(main())
