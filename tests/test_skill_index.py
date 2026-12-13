import hashlib
import tempfile
import unittest
from pathlib import Path
from tools.skill_index import ROOT, SCHEMA, PREFIX, build_index, stage, verify


class SkillIndexTests(unittest.TestCase):
    def setUp(self):
        temp=tempfile.TemporaryDirectory(); self.addCleanup(temp.cleanup)
        self.output=Path(temp.name)/'stage'

    def test_index_exact_names_descriptions_and_digests(self):
        index, files=build_index()
        self.assertEqual(index['$schema'],SCHEMA); self.assertEqual(len(files),9)
        for entry in index['skills']:
            self.assertEqual(entry['type'],'skill-md')
            self.assertEqual(entry['url'],entry['name']+'/SKILL.md')
            self.assertEqual(entry['digest'],'sha256:'+hashlib.sha256(files[PREFIX+entry['url']]).hexdigest())
            self.assertEqual(files[PREFIX+entry['url']],(ROOT/'skills'/entry['url']).read_bytes())

    def test_stage_and_verify(self):
        self.assertEqual(stage(self.output),9); self.assertEqual(verify(self.output),9)
        with self.assertRaises(ValueError): stage(self.output)

    def test_artifact_tamper(self):
        stage(self.output)
        path=next(self.output.rglob('SKILL.md')); path.write_bytes(path.read_bytes()+b'changed')
        with self.assertRaisesRegex(ValueError,'artifact differs'): verify(self.output)

    def test_extra_file_rejected(self):
        stage(self.output); (self.output/'extra').write_text('fictional')
        with self.assertRaisesRegex(ValueError,'inventory'): verify(self.output)

    def test_index_tamper(self):
        stage(self.output); path=next(self.output.rglob('index.json')); path.write_text('{}')
        with self.assertRaisesRegex(ValueError,'artifact differs'): verify(self.output)

    def test_original_staging_components(self):
        base = self.output.parent
        (base / 'real').mkdir()
        (base / 'other/nested').mkdir(parents=True)
        (base / 'shortcut').symlink_to(base / 'other/nested')
        for component in ('shortcut', 'absent'):
            with self.subTest(component=component):
                name = 'stage-' + component
                with self.assertRaises(ValueError):
                    stage(base / component / '..' / name)
                self.assertFalse((base / name).exists())
                self.assertFalse((base / 'other' / name).exists())
        self.assertEqual(stage(base / 'real/../stage'), 9)
        self.assertEqual(verify(self.output), 9)

    def test_inside_source_refused(self):
        with self.assertRaises(ValueError): stage(ROOT/'staging-not-created')
