import json
import shutil
import tempfile
import unittest
from pathlib import Path
from tools.validate import ROOT, validate


class NudiscoAiMaterialTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix='nudisco-ai-der-material-tests-')
        self.root = Path(self.temp.name) / 'der'
        shutil.copytree(ROOT,self.root,ignore=shutil.ignore_patterns('.git','__pycache__'))

    def tearDown(self):
        self.temp.cleanup()

    def edit(self, name, func):
        p=self.root/name
        data=json.loads(p.read_text());func(data)
        p.write_text(json.dumps(data))

    def test_baseline(self):
        self.assertEqual(validate(self.root), {'skills':9,'manifests':3,'documented_read_routes':4,'cursor_rules':2,'n8n_workflows':4})

    def test_codemeta_author_divergence(self):
        self.edit('codemeta.json', lambda d:d['author'].update(name='unrelated'))
        with self.assertRaisesRegex(ValueError,'CodeMeta metadata'):
            validate(self.root)

    def test_codemeta_version_divergence(self):
        self.edit('codemeta.json', lambda d:d.update(version='9.0.0'))
        with self.assertRaisesRegex(ValueError,'CodeMeta metadata'):
            validate(self.root)

    def test_citation_version_divergence(self):
        path = self.root/'CITATION.cff'
        path.write_text(path.read_text().replace('version: "0.6.0"', 'version: "9.0.0"'))
        with self.assertRaisesRegex(ValueError,'CITATION.cff differs'):
            validate(self.root)

    def test_citation_rejects_invented_release_identifier(self):
        path = self.root/'CITATION.cff'
        path.write_text(path.read_text() + 'doi: "fictional"\n')
        with self.assertRaisesRegex(ValueError,'CITATION.cff differs'):
            validate(self.root)

    def test_repository_identity(self):
        for name in ('plugin.json','.codex-plugin/plugin.json','.claude-plugin/plugin.json'):
            self.edit(name, lambda d:d.update(repository='https://example.invalid/unrelated'))
        with self.assertRaisesRegex(ValueError,'Unexpected repository identity'):
            validate(self.root)

    def test_bad_skill_slug(self):
        p=next((self.root/'skills').glob('*/SKILL.md'))
        p.write_text(p.read_text().replace('name: '+p.parent.name,'name: unrelated',1))
        with self.assertRaisesRegex(ValueError,'skill name'):
            validate(self.root)

    def test_duplicate_skill(self):
        p,q=sorted((self.root/'skills').glob('*/SKILL.md'))[:2]
        header=p.read_text().split('\n---\n',1)[0]
        body=q.read_text().split('\n---\n',1)[1]
        p.write_text(header+'\n---\n'+body)
        with self.assertRaisesRegex(ValueError,'duplicate material'):
            validate(self.root)

    def test_manifest_divergence(self):
        self.edit('.claude-plugin/plugin.json',lambda d:d.update(version='2.0.0'))
        with self.assertRaisesRegex(ValueError,'inconsistent identity'):
            validate(self.root)

    def test_unsafe_skill_path(self):
        self.edit('.codex-plugin/plugin.json',lambda d:d.update(skills='../private/'))
        with self.assertRaisesRegex(ValueError,'remain local'):
            validate(self.root)

    def test_no_hook_manifest(self):
        self.edit('.codex-plugin/plugin.json',lambda d:d.update(hooks='./hooks.json'))
        with self.assertRaisesRegex(ValueError,'Unexpected Codex'):
            validate(self.root)

    def test_no_executable_skill_payload(self):
        p=next((self.root/'skills').glob('*/SKILL.md'))
        (p.parent/'run.sh').write_text('#!/bin/sh\nexit 0\n')
        with self.assertRaisesRegex(ValueError,'only reviewed text'):
            validate(self.root)

    def test_toolkit_version_divergence(self):
        path = self.root/'pyproject.toml'
        path.write_text(path.read_text().replace('version = "0.6.0"', 'version = "9.0.0"'))
        with self.assertRaisesRegex(ValueError, 'Toolkit metadata diverges'):
            validate(self.root)

    def test_no_missing_api_response_schema(self):
        self.edit('openapi.json', lambda d:d['paths']['/api/v1/search']['get']['responses']['200']['content']['application/json'].update(schema={}))
        with self.assertRaisesRegex(ValueError, 'missing reviewed response schema'):
            validate(self.root)

    def test_no_write_api(self):
        self.edit('openapi.json',lambda d:d['paths']['/api/v1/search'].update(post={}))
        with self.assertRaisesRegex(ValueError,'only documented read'):
            validate(self.root)

    def test_no_false_live_claim(self):
        self.edit('openapi.json',lambda d:d['x-nudisco-ai-provenance'].update({'live-verified':True}))
        with self.assertRaisesRegex(ValueError,'not live verified'):
            validate(self.root)

    def test_required_path_parameter(self):
        self.edit('openapi.json',lambda d:d['paths']['/api/v1/records/{id}']['get'].update(parameters=[]))
        with self.assertRaisesRegex(ValueError,'missing required path parameter'):
            validate(self.root)

    def test_duplicate_json_key(self):
        p=self.root/'plugin.json'
        p.write_text(p.read_text().replace('{','{"name":"shadow",',1))
        with self.assertRaisesRegex(ValueError,'duplicate key'):
            validate(self.root)


if __name__=='__main__':
    unittest.main()
