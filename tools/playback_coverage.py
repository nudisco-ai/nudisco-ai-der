"""Measure unique played media time and gaps for one source load, in seconds."""

import argparse
import json
import re
import sys


MAX_RANGES = 1000
MAX_SECONDS = 7 * 24 * 60 * 60


def milliseconds(text):
    """Parse decimal seconds without double rounding adjacent range boundaries."""
    if not re.fullmatch(r'[0-9]{1,6}(?:\.[0-9]{1,3})?', text):
        raise ValueError('Use nonnegative seconds with up to three decimal places.')
    whole, _, fraction = text.partition('.')
    return int(whole) * 1000 + int(fraction.ljust(3, '0'))


def coverage(duration, ranges):
    length = milliseconds(duration)
    if not 0 < length <= MAX_SECONDS * 1000:
        raise ValueError('Duration must be positive and at most seven days.')
    if len(ranges) > MAX_RANGES:
        raise ValueError(f'Provide at most {MAX_RANGES} played ranges.')
    intervals = []
    for number, pair in enumerate(ranges, 1):
        start, _, end = pair.partition(':')
        left, right = milliseconds(start), milliseconds(end)
        if not 0 <= left < right <= length:
            raise ValueError(f'Range {number} must have positive length within the duration.')
        intervals.append((left, right))

    # The furthest covered endpoint never retreats on a replay or nested range.
    cursor = covered = 0
    gaps = []
    for left, right in sorted(intervals):
        if left > cursor:
            gaps.append([cursor / 1000, left / 1000])
        covered += max(0, right - max(left, cursor))
        cursor = max(cursor, right)
    if cursor < length:
        gaps.append([cursor / 1000, length / 1000])
    return dict(duration_seconds=length / 1000, covered_seconds=covered / 1000,
                uncovered_seconds=(length - covered) / 1000,
                complete=not gaps, gaps_seconds=gaps)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('duration', help='Duration in seconds, up to 604800')
    parser.add_argument('ranges', metavar='START:END', nargs='*',
                        help='Played intervals in any order, millisecond precision')
    args = parser.parse_args(argv)
    try:
        result = coverage(args.duration, args.ranges)
    except ValueError as error:
        parser.error(str(error))
    print(json.dumps(result, sort_keys=True))
    return 0


if __name__ == '__main__':
    sys.exit(main())
