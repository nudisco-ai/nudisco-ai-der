import copy
import hashlib
import json
import json
import shutil
import stat
import tempfile
import unittest
import warnings
import zipfile
from pathlib import Path
from unittest.mock import patch

from tools.package_release import ARCHIVE_ROOT, ROOT, pack, verify
from tools.public_files import PUBLIC_FILES, validate_public_files
from tools.validate import validate


class NudiscoAiPublicReleaseTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='nudisco-ai-der-release-tests-')
        self.base = Path(self.temp.name)
        self.root = self.base / 'source'
        shutil.copytree(ROOT, self.root,
                        ignore=shutil.ignore_patterns('.git', '__pycache__', '*.pyc'))

    def tearDown(self):
        self.temp.cleanup()

    def release(self):
        output = self.base / 'release.zip'
        pack(output, self.root)
        return output

    def rewrite(self, source, transform):
        with zipfile.ZipFile(source) as archive:
            records = [(copy.copy(info), archive.read(info)) for info in archive.infolist()]
        records = transform(records)
        target = self.base / 'changed.zip'
        with warnings.catch_warnings():
            warnings.simplefilter('ignore', UserWarning)
            with zipfile.ZipFile(target, 'w') as archive:
                for info, data in records:
                    archive.writestr(info, data)
        return target

    def test_deterministic_public_release_and_verify(self):
        first = self.release()
        second = self.base / 'same-content.zip'
        (self.root / 'README.md').touch()
        pack(second, self.root)
        self.assertEqual(first.read_bytes(), second.read_bytes())
        result = verify(first)
        self.assertEqual(result['public_files'], len(PUBLIC_FILES))
        self.assertEqual(result['version'], json.loads((self.root / 'plugin.json').read_text())['version'])
        with zipfile.ZipFile(first) as archive:
            prepared = json.loads(archive.read('RELEASE-MANIFEST.json'))['release_date']
            stamp = tuple(map(int, prepared.split('-'))) + (0, 0, 0)
            self.assertEqual({z.date_time for z in archive.infolist()}, {stamp})
            self.assertEqual(set(archive.namelist()),
                             {f'{ARCHIVE_ROOT}/{name}' for name in PUBLIC_FILES} |
                             {'RELEASE-MANIFEST.json', 'SHA256SUMS.txt'})

    def test_extracted_release_source_passes_validation(self):
        source = self.release()
        destination = self.base / 'extracted'
        # This is a fixture generated from this reviewed test source, verified
        # above by pack(). No downloaded or untrusted archive is executed.
        with zipfile.ZipFile(source) as archive:
            archive.extractall(destination)
        extracted_root = destination / ARCHIVE_ROOT
        self.assertEqual(validate(extracted_root), validate(self.root))
        self.assertEqual(validate_public_files(extracted_root),
                         {'public_files': len(PUBLIC_FILES)})
        self.assertTrue((destination / 'RELEASE-MANIFEST.json').is_file())
        self.assertTrue((destination / 'SHA256SUMS.txt').is_file())
        self.assertFalse((extracted_root / 'RELEASE-MANIFEST.json').exists())
        self.assertFalse((extracted_root / 'SHA256SUMS.txt').exists())

    def test_reject_private_note_even_when_ignored_by_git(self):
        (self.root / 'OBJECTIVE.md').write_text('Private fixture. Do not publish.\n')
        with self.assertRaisesRegex(ValueError, 'Unreviewed public file: OBJECTIVE.md'):
            pack(self.base / 'blocked.zip', self.root)
        self.assertFalse((self.base / 'blocked.zip').exists())

    def test_reject_source_symlink(self):
        private = self.base / 'private.txt'
        private.write_text('Private fixture.\n')
        (self.root / 'README.md').unlink()
        (self.root / 'README.md').symlink_to(private)
        with self.assertRaisesRegex(ValueError, 'symlinks'):
            validate_public_files(self.root)

    def test_reject_unreviewed_directory(self):
        (self.root / 'private').mkdir()
        with self.assertRaisesRegex(ValueError, 'Unreviewed public directory'):
            validate_public_files(self.root)

    def test_local_git_and_bytecode_are_excluded(self):
        (self.root / '.git').mkdir()
        (self.root / '.git' / 'config').write_text('local-only fixture\n')
        (self.root / 'tools' / '__pycache__').mkdir()
        (self.root / 'tools' / '__pycache__' / 'local.pyc').write_bytes(b'local-only')
        (self.root / 'orphan.pyc').write_bytes(b'local-only')
        validate_public_files(self.root)
        with zipfile.ZipFile(self.release()) as archive:
            self.assertFalse(any('/.git/' in name or name.endswith('.pyc')
                                 for name in archive.namelist()))

    def test_existing_output_is_untouched(self):
        target = self.base / 'exists.zip'
        target.write_bytes(b'existing owner bytes')
        with self.assertRaises(FileExistsError):
            pack(target, self.root)
        self.assertEqual(target.read_bytes(), b'existing owner bytes')

    def test_output_inside_source_is_refused(self):
        target = self.root / 'release.zip'
        with self.assertRaisesRegex(ValueError, 'outside the source'):
            pack(target, self.root)
        self.assertFalse(target.exists())

    def test_material_validation_failure_leaves_no_output(self):
        target = self.base / 'blocked.zip'
        with patch('tools.validate.validate', side_effect=ValueError('material check failed')):
            with self.assertRaisesRegex(ValueError, 'material check failed'):
                pack(target, self.root)
        self.assertFalse(target.exists())

    def test_tampered_payload_fails_hash_check(self):
        source = self.release()
        changed = self.rewrite(source, lambda records: [
            (info, data + b'changed\n' if info.filename.endswith('/README.md') else data)
            for info, data in records
        ])
        with self.assertRaisesRegex(ValueError, 'Checksum mismatch'):
            verify(changed)

    def test_duplicate_zip_member_is_rejected(self):
        source = self.release()
        changed = self.rewrite(source, lambda records: records + [records[0]])
        with self.assertRaisesRegex(ValueError, 'Duplicate ZIP member'):
            verify(changed)

    def test_zip_traversal_is_rejected(self):
        def change(records):
            records[0][0].filename = '../OBJECTIVE.md'
            return records
        changed = self.rewrite(self.release(), change)
        with self.assertRaisesRegex(ValueError, 'Unsafe ZIP member path'):
            verify(changed)

    def test_zip_symlink_is_rejected(self):
        def change(records):
            records[0][0].external_attr = (stat.S_IFLNK | 0o777) << 16
            return records
        changed = self.rewrite(self.release(), change)
        with self.assertRaisesRegex(ValueError, 'Symlink ZIP member'):
            verify(changed)

    def test_manifest_size_mismatch_fails_even_with_updated_ledger(self):
        def change(records):
            manifest_name = 'RELEASE-MANIFEST.json'
            manifest = next(json.loads(data) for info, data in records
                            if info.filename == manifest_name)
            manifest['files'][0]['bytes'] += 1
            manifest_data = (json.dumps(manifest, indent=2) + '\n').encode()
            result = [(info, manifest_data if info.filename == manifest_name else data)
                      for info, data in records]
            hashes = {info.filename: hashlib.sha256(data).hexdigest()
                      for info, data in result if info.filename != 'SHA256SUMS.txt'}
            ledger = ''.join(f'{hashes[name]}  {name}\n' for name in sorted(hashes)).encode()
            return [(info, ledger if info.filename == 'SHA256SUMS.txt' else data)
                    for info, data in result]
        changed = self.rewrite(self.release(), change)
        with self.assertRaisesRegex(ValueError, 'Manifest size mismatch'):
            verify(changed)


if __name__ == '__main__':
    unittest.main()
