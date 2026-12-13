#!/usr/bin/env python3
"""Build or verify a deterministic, public-only nudisco ai der source ZIP.

pack validates local material and writes a new ZIP outside the source tree.
Reviewed source stays in nudisco-ai-der/; the generated manifest and hash ledger
sit beside that directory at the ZIP root. Ledger paths are full member paths.
verify only reads archive entries: it never extracts or executes their contents.
The hash ledger proves internal consistency, not authorship or client support.
"""
import argparse
import hashlib
import json
import os
import re
import stat
import sys
import tempfile
import zipfile
from datetime import date
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
if __package__ in (None, ''):
    sys.path.insert(0, str(ROOT))

from tools.public_files import PUBLIC_FILES, validate_public_files


ARCHIVE_ROOT = 'nudisco-ai-der'
MANIFEST_NAME = 'RELEASE-MANIFEST.json'
SUMS_NAME = 'SHA256SUMS.txt'
RELEASE_DATE = '2026-12-13'  # local source preparation date, not publication
ZIP_TIMESTAMP = date.fromisoformat(RELEASE_DATE).timetuple()[:3] + (0, 0, 0)
MAX_MEMBER_BYTES = 5 * 1024 * 1024
MAX_TOTAL_BYTES = 20 * 1024 * 1024
MAX_ARCHIVE_BYTES = MAX_TOTAL_BYTES + 1024 * 1024
STABLE_VERSION = re.compile(r'^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)$')
LICENSE_STATE = {
    'identifier': 'MIT',
    'status': 'included',
    'scope': 'new der material only',
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def parse_json(data):
    def unique_pairs(pairs):
        result = {}
        for key, value in pairs:
            require(key not in result, f'Duplicate JSON key: {key}')
            result[key] = value
        return result
    return json.loads(data.decode('utf-8'), object_pairs_hook=unique_pairs)


def manifest_bytes(payloads):
    plugin = parse_json(payloads['plugin.json'])
    version = plugin.get('version')
    require(isinstance(version, str) and STABLE_VERSION.fullmatch(version),
            'Expected a stable package version')
    manifest = {
        'format': 'nudisco-ai-der-release-v1',
        'name': ARCHIVE_ROOT,
        'version': version,
        'release_date': RELEASE_DATE,
        'status': 'source-package',
        'publication': 'packaging-does-not-publish',
        'license': LICENSE_STATE,
        'files': [
            {'path': f'{ARCHIVE_ROOT}/{name}', 'bytes': len(payloads[name]),
             'sha256': sha256(payloads[name])}
            for name in PUBLIC_FILES
        ],
    }
    return (json.dumps(manifest, indent=2, ensure_ascii=False) + '\n').encode('utf-8')


def _read_regular(path):
    """Do not follow a final-component symlink when collecting a payload."""
    flags = os.O_RDONLY | getattr(os, 'O_NOFOLLOW', 0)
    fd = os.open(path, flags)
    with os.fdopen(fd, 'rb') as handle:
        info = os.fstat(handle.fileno())
        require(stat.S_ISREG(info.st_mode), 'Release input must be a regular file')
        require(info.st_size <= MAX_MEMBER_BYTES, 'Release input exceeds size limit')
        data = handle.read(MAX_MEMBER_BYTES + 1)
    require(len(data) <= MAX_MEMBER_BYTES, 'Release input exceeds size limit')
    return data


def pack(output, root=ROOT):
    """Return a verification summary after exclusively creating a new ZIP."""
    root = Path(root)
    require(not root.is_symlink(), 'Public source root must not be a symlink')
    root = root.resolve(strict=True)
    output = Path(output).expanduser()
    output = output.parent.resolve(strict=True) / output.name
    require(not output.is_relative_to(root), 'Release output must be outside the source tree')
    if os.path.lexists(output):
        raise FileExistsError(f'Refusing to overwrite release: {output}')

    validate_public_files(root)
    payloads = {name: _read_regular(root / name) for name in PUBLIC_FILES}

    # Import only for packing. Verification does not load archive code or run
    # the material validator. A private immutable snapshot keeps the validated
    # bytes identical to the bytes written into the release.
    from tools.validate import validate
    with tempfile.TemporaryDirectory(prefix='nudisco-ai-der-validate-') as staging:
        staged_root = Path(staging)
        for name, data in payloads.items():
            target = staged_root / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
        validate(staged_root)

    manifest = manifest_bytes(payloads)
    archive_payloads = {f'{ARCHIVE_ROOT}/{name}': data for name, data in payloads.items()}
    archive_payloads[MANIFEST_NAME] = manifest
    archive_payloads[SUMS_NAME] = ''.join(
        f'{sha256(archive_payloads[name])}  {name}\n' for name in sorted(archive_payloads)
    ).encode('utf-8')
    require(sum(map(len, archive_payloads.values())) <= MAX_TOTAL_BYTES,
            'Release exceeds size limit')
    temp_path = None
    try:
        with tempfile.NamedTemporaryFile(prefix='.nudisco-ai-der-release-', suffix='.zip',
                                         dir=output.parent, delete=False) as temp:
            temp_path = Path(temp.name)
        with zipfile.ZipFile(temp_path, 'w', compression=zipfile.ZIP_DEFLATED,
                             compresslevel=9) as archive:
            for name in sorted(archive_payloads):
                entry = zipfile.ZipInfo(name, ZIP_TIMESTAMP)
                entry.create_system = 3
                entry.external_attr = (stat.S_IFREG | 0o644) << 16
                entry.compress_type = zipfile.ZIP_DEFLATED
                archive.writestr(entry, archive_payloads[name], compress_type=zipfile.ZIP_DEFLATED,
                                 compresslevel=9)
        result = verify(temp_path)
        with temp_path.open('rb') as handle:
            os.fsync(handle.fileno())
        os.chmod(temp_path, 0o644)
        # Same-directory hard linking installs complete bytes atomically and
        # fails if the destination appeared since the first existence check.
        os.link(temp_path, output)
        result['archive'] = str(output)
        return result
    finally:
        if temp_path is not None:
            temp_path.unlink(missing_ok=True)


def verify(archive_path):
    """Validate a ZIP's exact boundary, sizes and hashes without extraction."""
    archive_path = Path(archive_path)
    require(archive_path.stat().st_size <= MAX_ARCHIVE_BYTES, 'Archive exceeds file size limit')
    source_members = [f'{ARCHIVE_ROOT}/{name}' for name in PUBLIC_FILES]
    expected = set(source_members) | {MANIFEST_NAME, SUMS_NAME}
    payloads = {}
    with zipfile.ZipFile(archive_path) as archive:
        entries = archive.infolist()
        names = [entry.filename for entry in entries]
        require(len(names) == len(set(names)), 'Duplicate ZIP member')
        require(len(entries) == len(expected), 'Unexpected ZIP member count')
        require(sum(entry.file_size for entry in entries) <= MAX_TOTAL_BYTES,
                'Archive exceeds uncompressed size limit')
        for entry in entries:
            name = entry.filename
            path = PurePosixPath(name)
            require(not path.is_absolute() and '..' not in path.parts and '\\' not in name,
                    f'Unsafe ZIP member path: {name}')
            require(not entry.is_dir(),
                    f'Unexpected ZIP member path: {name}')
            require(name in expected, f'Unreviewed ZIP member: {name}')
            mode = entry.external_attr >> 16
            require(not stat.S_ISLNK(mode), f'Symlink ZIP member: {name}')
            require(stat.S_IFMT(mode) in (0, stat.S_IFREG),
                    f'Non-regular ZIP member: {name}')
            require(not entry.flag_bits & 1, 'Encrypted ZIP members are not supported')
            require(0 <= entry.file_size <= MAX_MEMBER_BYTES,
                    f'ZIP member exceeds size limit: {name}')
            data = archive.read(entry)
            require(len(data) == entry.file_size, f'ZIP size mismatch: {name}')
            payloads[name] = data
    require(set(payloads) == expected, 'Missing reviewed ZIP members')

    sums = {}
    for line in payloads[SUMS_NAME].decode('utf-8').splitlines():
        match = re.fullmatch(r'([0-9a-f]{64})  (.+)', line)
        require(match is not None, 'Malformed checksum ledger')
        digest, name = match.groups()
        require(name not in sums, f'Duplicate checksum entry: {name}')
        sums[name] = digest
    require(set(sums) == expected - {SUMS_NAME}, 'Checksum ledger boundary mismatch')
    for name, digest in sums.items():
        require(sha256(payloads[name]) == digest, f'Checksum mismatch: {name}')

    manifest = parse_json(payloads[MANIFEST_NAME])
    require(isinstance(manifest, dict), 'Release manifest must be an object')
    require(set(manifest) == {'format', 'name', 'version', 'release_date', 'status',
                              'publication', 'license', 'files'},
            'Unexpected release manifest fields')
    require(manifest['format'] == 'nudisco-ai-der-release-v1' and
            manifest['name'] == ARCHIVE_ROOT, 'Unexpected release identity')
    require(manifest['release_date'] == RELEASE_DATE, 'Unexpected release date')
    require(manifest['status'] == 'source-package' and
            manifest['publication'] == 'packaging-does-not-publish' and
            manifest['license'] == LICENSE_STATE, 'Unexpected package or license status')
    version = manifest['version']
    require(isinstance(version, str) and STABLE_VERSION.fullmatch(version),
            'Invalid release version')
    file_records = manifest['files']
    require(isinstance(file_records, list) and
            all(isinstance(record, dict) for record in file_records),
            'Invalid release file records')
    require([record.get('path') for record in file_records] == source_members,
            'Release manifest file boundary mismatch')
    for record in file_records:
        require(set(record) == {'path', 'bytes', 'sha256'}, 'Invalid release file record fields')
        name = record['path']
        require(type(record['bytes']) is int and record['bytes'] == len(payloads[name]),
                f'Manifest size mismatch: {name}')
        require(record['sha256'] == sha256(payloads[name]), f'Manifest hash mismatch: {name}')
    for name in ('plugin.json', '.codex-plugin/plugin.json', '.claude-plugin/plugin.json'):
        plugin = parse_json(payloads[f'{ARCHIVE_ROOT}/{name}'])
        require(plugin.get('name') == ARCHIVE_ROOT and plugin.get('version') == version,
                f'Manifest/package identity mismatch: {name}')
    return {
        'archive': str(archive_path),
        'version': version,
        'public_files': len(PUBLIC_FILES),
        'generated_files': 2,
        'bytes': archive_path.stat().st_size,
        'sha256': sha256(archive_path.read_bytes()),
        'status': 'source-package',
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest='command', required=True)
    pack_parser = subparsers.add_parser('pack', help='Create a new validated public source ZIP')
    pack_parser.add_argument('output')
    verify_parser = subparsers.add_parser('verify', help='Read and verify a public source ZIP')
    verify_parser.add_argument('archive')
    args = parser.parse_args(argv)
    try:
        result = pack(args.output) if args.command == 'pack' else verify(args.archive)
    except (OSError, ValueError, TypeError, KeyError, AttributeError,
            UnicodeError, NotImplementedError, zipfile.BadZipFile) as error:
        print(f'FAIL: {error}', file=sys.stderr)
        return 1
    print('PASS — nudisco ai der release:', json.dumps(result, sort_keys=True))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
