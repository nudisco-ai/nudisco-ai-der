import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from nudisco_ai_der.integrity import check_site, local_target


class IntegrityTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)

    def write(self, name, text):
        path = self.root/name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding='utf-8')

    def rules(self):
        return [x['rule'] for x in check_site(self.root)['findings']]

    def test_clean_internal_navigation_and_assets(self):
        self.write('index.html','<a href="/notes/#hello">Read</a><img src="img/a.png?cache=x"><a href="#top">top</a>')
        self.write('notes/index.html','<h1 id="hello">Hello</h1><a href="../index.html">Home</a>')
        self.write('img/a.png','synthetic')
        report=check_site(self.root)
        self.assertTrue(report['complete']); self.assertEqual(report['status'],'no-findings')

    def test_missing_target_anchor_duplicate(self):
        self.write('index.html','<a href="absent.html">a</a><a href="#missing">b</a><p id="same"><p id="same">')
        self.assertCountEqual(self.rules(), ['missing-local-target','missing-anchor','duplicate-anchor'])

    def test_percent_encoded_names_and_fragments(self):
        self.write('index.html','<a href="a%20b.html#caf%C3%A9">read</a>')
        self.write('a b.html','<a name="café">anchor</a>')
        self.assertEqual(self.rules(),[])

    def test_text_directives_check_the_file_and_fallback_only(self):
        self.write('notes.html', '<p id="café">hello</p>')
        self.write('index.html', '<a href="notes.html#caf%C3%A9:~:text=hello">a</a>'
                   '<a href="notes.html#:~:text=absent">b</a>')
        self.assertEqual(self.rules(), [])
        self.write('index.html', '<a href="notes.html#missing:~:text=hello">a</a>'
                   '<a href="missing.html#:~:text=hello">b</a>')
        self.assertEqual(self.rules(), ['missing-anchor', 'missing-local-target'])

    def test_encoded_directive_delimiter_remains_part_of_id(self):
        self.write('index.html', '<p id="intro:~:text=one"></p>'
                   '<a href="#intro%3A~%3Atext=one">a</a>'
                   '<a href="#%3A~%3Atext=two">b</a>')
        self.assertEqual(self.rules(), ['missing-anchor'])

    def test_unrelated_exclusion_preserves_known_missing_links(self):
        (self.root/'node_modules').mkdir()
        self.write('index.html', '<a href="node_modules/unknown">a</a>' + '\n'
                   '<a href="node_modules2/gone">b</a>')
        report = check_site(self.root)
        self.assertFalse(report['complete'])
        self.assertIn('target-inventory-incomplete', report['coverage_issues'])
        self.assertEqual(report['findings'], [
            {'path': 'index.html', 'line': 2, 'rule': 'missing-local-target'}])

    def test_external_and_sensitive_values_not_reported(self):
        self.write('index.html','<img src="https://example.invalid/SECRET"><a href="missing?secret=DO_NOT_COPY">a</a>')
        report=check_site(self.root); encoded=json.dumps(report)
        self.assertEqual(report['external_references_not_checked'],1)
        self.assertNotIn('SECRET',encoded); self.assertNotIn('DO_NOT_COPY',encoded)

    def test_root_escape_and_backslash(self):
        self.write('index.html','<a href="../x">a</a><a href="%2e%2e/y">b</a><a href="a\\b">c</a>')
        self.assertEqual(self.rules(),['ambiguous-or-outside-root']*3)

    def test_base_marks_incomplete(self):
        self.write('index.html','<base href="/other/"><a href="x.html">a</a>')
        report=check_site(self.root); self.assertFalse(report['complete']); self.assertIn('base-href-not-resolved', report['coverage_issues'])
        self.assertFalse(report['findings'])

    def test_original_root_components(self):
        (self.root / 'real').mkdir()
        (self.root / 'other/nested').mkdir(parents=True)
        (self.root / 'shortcut').symlink_to(self.root / 'other/nested')
        self.write('ok/index.html', '<p>clean</p>')
        self.write('other/ok/index.html', '<img src="missing.png">')
        for component in ('shortcut', 'absent'):
            with self.subTest(component=component), self.assertRaises(ValueError):
                check_site(self.root / component / '..' / 'ok')
        self.assertEqual(check_site(self.root / 'real/../ok')['status'], 'no-findings')

    def test_line_endings(self):
        for eol in ('\r', '\r\n', '\n'):
            with self.subTest(eol=eol):
                data = ('<p>a</p>' + eol + '<img src="absent.png">').encode()
                (self.root / 'index.html').write_bytes(data)
                report = check_site(self.root)
                self.assertEqual(report['bytes_read'], len(data))
                self.assertEqual(report['findings'], [
                    {'path': 'index.html', 'line': 2, 'rule': 'missing-local-target'}])

    def test_symlink_is_not_followed(self):
        self.write('index.html','<a href="linked.html">a</a>')
        (self.root/'linked.html').symlink_to(self.root/'index.html')
        report=check_site(self.root); self.assertFalse(report['complete']); self.assertEqual(report['html_files'],1)
        self.assertIn('symlink-skipped',report['coverage_issues'])

    def test_unreadable_html_and_budget(self):
        (self.root/'index.html').write_bytes(b'\xff')
        self.assertIn('unreadable-html',check_site(self.root)['coverage_issues'])
        self.write('index.html','<h1>large</h1>')
        with patch('nudisco_ai_der.integrity.MAX_FILE',2):
            self.assertIn('byte-limit',check_site(self.root)['coverage_issues'])

    def test_empty_directory_incomplete(self):
        self.assertEqual(check_site(self.root)['status'],'incomplete')

    def test_no_network_or_execution_or_write(self):
        self.write('index.html','<script src="https://example.invalid/script.js"></script>')
        before=(self.root/'index.html').read_bytes()
        with patch('socket.socket',side_effect=AssertionError('network')), patch('subprocess.Popen',side_effect=AssertionError('execution')):
            self.assertEqual(check_site(self.root)['status'],'no-findings')
        self.assertEqual((self.root/'index.html').read_bytes(),before)
        self.assertEqual(list(self.root.iterdir()),[self.root/'index.html'])

    def test_entry_limit_reports_incomplete(self):
        self.write('index.html','<h1>1</h1>'); self.write('other.html','<h1>2</h1>')
        with patch('nudisco_ai_der.integrity.MAX_ENTRIES',1):
            self.assertIn('entry-limit', check_site(self.root)['coverage_issues'])

    def test_directory_url_requires_index(self):
        self.write('index.html','<a href="empty/">a</a>'); (self.root/'empty').mkdir()
        self.assertEqual(self.rules(),['missing-local-target'])

    def test_query_only_and_same_page(self):
        self.assertEqual(local_target('sub/index.html','?x=1#anchor'),('sub/index.html','anchor'))
