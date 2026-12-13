import contextlib
import io
import json
import os
import socket
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from tools.inspect_site import (InvalidInput, MAX_RECORDS, inspect_site,
                                main, render_text)


class NudiscoAiSiteInspectorTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix='nudisco-ai-inspector-')
        self.root = Path(self.temporary.name)

    def tearDown(self):
        self.temporary.cleanup()

    def write(self, relative, content):
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content.encode('utf-8') if isinstance(content, str) else content)
        return path

    def rules(self, report):
        return {item['rule'] for item in report['findings']}

    def test_local_site_including_build_output_and_ignored_dependencies(self):
        self.write('dist/index.html', '<!doctype html><title>Local</title><h1>Hello</h1>')
        self.write('build/site.css', 'body { color: #123; font-family: serif; }')
        self.write('site.mjs', 'const sum = (a, b) => a + b;')
        self.write('node_modules/not-reviewed.js', "fetch('https://example.invalid')")
        report = inspect_site(self.root)
        self.assertEqual(report['status'], 'no-patterns-found')
        self.assertEqual(report['files_scanned'], 3)
        self.assertEqual(report['ignored_directories'], 1)
        self.assertTrue(report['complete'])

    def test_markup_distinguishes_resources_navigation_and_submission(self):
        self.write('page.html', '''<!doctype html>
<title>Fictional review case</title>
<img src="https://assets.invalid/image?token=DO_NOT_PUBLISH">
<source srcset="small.png 1x, large.png 2x">
<a href="https://elsewhere.invalid" ping="/ping">Leave</a>
<form><button formaction="/submit">Send</button></form>
<base href="https://example.invalid/">
<meta http-equiv="refresh" content="10; url=/next">
<iframe srcdoc="&lt;img src='https://example.invalid'&gt;"></iframe>''')
        report = inspect_site(self.root)
        self.assertTrue({'html-resource-absolute', 'html-srcset', 'html-navigation',
                         'html-link-ping', 'html-form', 'html-base', 'html-refresh',
                         'html-srcdoc'} <= self.rules(report))
        self.assertTrue(report['complete'])
        self.assertEqual(report['status'], 'review-needed')
        first = next(x for x in report['findings'] if x['rule'] == 'html-resource-absolute')
        self.assertEqual(first['line'], 3)
        encoded = json.dumps(report)
        for sensitive in ['DO_NOT_PUBLISH', 'assets.invalid', str(self.root), '<img']:
            self.assertNotIn(sensitive, encoded)

    def test_duplicate_attribute_keeps_first_reference(self):
        self.write('page.html', '<img src="https://example.invalid/private" src="">')
        self.assertIn('html-resource-absolute', self.rules(inspect_site(self.root)))

    def test_line_endings_preserve_distinct_source_lines(self):
        for eol in ('\r', '\r\n', '\n'):
            with self.subTest(eol=eol):
                data = eol.join(['<button', ' onclick="f&#101;tch(1)">go</button>',
                                 '<script>fetch(2)</script>']).encode()
                report = inspect_site(self.write('index.html', data))
                self.assertEqual(report['bytes_read'], len(data))
                self.assertEqual([(f['rule'], f['line']) for f in report['findings']],
                                 [('js-fetch', 2), ('js-fetch', 3)])

    def test_multiline_inline_patterns_use_physical_lines_once(self):
        self.write('page.html', '''<button
 id="start"
 onclick="fetch(&quot;/page&quot;)"
 style="background:url(/tile)">go</button>
<script>fetch('/other')</script>''')
        report = inspect_site(self.root)
        self.assertEqual([(f['rule'], f['line']) for f in report['findings']],
                         [('js-fetch', 3), ('css-resource-other', 4), ('js-fetch', 5)])

    def test_decoded_inline_code_keeps_real_line_numbers(self):
        self.write('page.html', '''<button title="amp &amp; more"
 ONCLICK='&#10;f&#101;tch("/DO_NOT_PUBLISH")
 localStor&#97;ge.clear()'
 style="background:u&#114;l(//example.invalid/tile)">go</button>''')
        report = inspect_site(self.root)
        self.assertEqual([(f['rule'], f['line']) for f in report['findings']],
                         [('js-fetch', 2), ('js-web-storage', 3), ('css-resource-absolute', 4)])
        self.assertNotIn('DO_NOT_PUBLISH', json.dumps(report))

    def test_encoded_css_has_only_its_decoded_resource_kind(self):
        self.write('page.html', '''<!-- <p style="color:red"> -->
<p>text</p><span
 style="background:url(&quot;https://example.invalid/tile&quot;)"></span>
<button onclick="f&#101;tch('/')">go</button>''')
        report = inspect_site(self.root)
        self.assertEqual([(f['rule'], f['line']) for f in report['findings']],
                         [('css-resource-absolute', 3), ('js-fetch', 4)])

    def test_stylesheet_imports_and_resource_values_are_not_copied(self):
        self.write('site.css', '''@import "https://styles.invalid/DO_NOT_PUBLISH";
@font-face { src: url('/fonts/local.woff2'); }
body { background: url(//images.invalid/DO_NOT_PUBLISH); }
.filter { filter: url(#local-filter); }''')
        report = inspect_site(self.root)
        self.assertTrue({'css-import', 'css-resource-other', 'css-resource-absolute'}
                        <= self.rules(report))
        self.assertEqual(len(report['findings']), 3)
        self.assertNotIn('DO_NOT_PUBLISH', json.dumps(report))

    def test_javascript_network_storage_and_dynamic_code_remain_potential(self):
        self.write('site.js', '''fetch('/read'); navigator.sendBeacon('/collect', 'fictional');
new XMLHttpRequest(); new WebSocket('wss://example.invalid');
new Worker('./worker.js'); navigator.serviceWorker.register('./sw.js');
import('./part.js'); import { value } from './local.js';
document.cookie = 'DO_NOT_PUBLISH'; cookieStore.get('fictional');
localStorage.setItem('fictional', 'DO_NOT_PUBLISH'); sessionStorage.clear();
indexedDB.open('fictional'); caches.open('fictional');
eval('fictional'); new Function('return 1'); setTimeout('fictional', 1);
// localStorage is also mentioned in this comment.''')
        report = inspect_site(self.root)
        self.assertTrue({'network', 'storage', 'execution', 'resource'} <=
                        {x['category'] for x in report['findings']})
        self.assertIn('js-module-reference', self.rules(report))
        self.assertNotIn('DO_NOT_PUBLISH', json.dumps(report))
        self.assertTrue(any('comments and strings' in note for note in report['notes']))

    def test_sources_are_not_executed_fetched_or_modified(self):
        source = self.write('site.js', "fetch('https://example.invalid');\nrequire('child_process').exec('fictional');")
        before = (source.read_bytes(), source.stat().st_mtime_ns)
        with patch.object(socket, 'create_connection', side_effect=AssertionError('network')), \
                patch.object(socket, 'socket', side_effect=AssertionError('network')), \
                patch.object(subprocess, 'Popen', side_effect=AssertionError('execution')), \
                patch.object(os, 'system', side_effect=AssertionError('execution')):
            report = inspect_site(self.root)
        self.assertEqual(report['status'], 'review-needed')
        self.assertEqual(before, (source.read_bytes(), source.stat().st_mtime_ns))

    def test_per_file_total_and_file_count_limits_report_incomplete(self):
        self.write('a.js', 'let a=1;')
        self.write('b.js', 'let b=2;')
        report = inspect_site(self.root, max_file_bytes=4)
        self.assertIn('file-byte-limit', report['coverage_issues'])
        self.assertEqual(report['bytes_read'], 0)
        report = inspect_site(self.root, max_total_bytes=10)
        self.assertIn('total-byte-limit', report['coverage_issues'])
        self.assertEqual(report['files_scanned'], 1)
        self.assertLessEqual(report['bytes_read'], 10)
        report = inspect_site(self.root, max_files=1)
        self.assertIn('file-count-limit', report['coverage_issues'])
        self.assertEqual(report['files_scanned'], 1)
        self.assertEqual(report['status'], 'incomplete')

    def test_directory_budget_does_not_review_an_arbitrary_partial_listing(self):
        for name in ['c.js', 'a.js', 'b.js']:
            self.write(name, 'let local = true;')
        report = inspect_site(self.root, max_entries=2)
        self.assertEqual(report['files_scanned'], 0)
        self.assertIn('directory-entry-limit', report['coverage_issues'])
        self.assertEqual(report, inspect_site(self.root, max_entries=2))

    def test_record_budget_stops_at_a_bounded_report(self):
        self.write('many.js', "fetch('/fictional');\n" * (MAX_RECORDS + 10))
        report = inspect_site(self.root)
        self.assertEqual(len(report['findings']) + len(report['skipped']), MAX_RECORDS)
        self.assertIn('report-record-limit', report['coverage_issues'])
        self.assertFalse(report['complete'])

    def test_bad_encoding_nul_and_parser_failures_are_incomplete(self):
        self.write('bad.js', b'\xffDO_NOT_PUBLISH')
        self.write('nul.css', 'body\0DO_NOT_PUBLISH')
        self.write('broken.html', '<![DO_NOT_PUBLISH[>')
        report = inspect_site(self.root)
        self.assertTrue({'non-utf8-file', 'nul-containing-file'}
                        <= set(report['coverage_issues']))
        self.assertEqual(report['status'], 'incomplete')
        self.assertNotIn('DO_NOT_PUBLISH', json.dumps(report))
        with patch('tools.inspect_site.MarkupReview.feed',
                   side_effect=AssertionError('DO_NOT_PUBLISH')):
            report = inspect_site(self.root / 'broken.html')
        self.assertIn('markup-parse-error', report['coverage_issues'])
        self.assertNotIn('DO_NOT_PUBLISH', json.dumps(report))

    def test_empty_and_out_of_scope_trees_are_not_clean_reviews(self):
        self.write('notes.txt', 'No supported source here.')
        report = inspect_site(self.root)
        self.assertEqual(report['files_scanned'], 0)
        self.assertIn('no-supported-source-read', report['coverage_issues'])
        self.assertFalse(report['complete'])

    def test_fixed_errors_do_not_echo_filesystem_exception_details(self):
        self.write('site.js', 'const local = true;')
        with patch('tools.inspect_site.os.open', side_effect=PermissionError('DO_NOT_PUBLISH')):
            report = inspect_site(self.root)
        self.assertIn('unreadable-file', report['coverage_issues'])
        self.assertNotIn('DO_NOT_PUBLISH', json.dumps(report))

    @unittest.skipUnless(hasattr(os, 'symlink'), 'symlinks unavailable')
    def test_symlink_roots_ancestors_and_ignored_boundaries_are_not_followed(self):
        real = self.root / 'real'
        real.mkdir()
        self.write('real/page.html', '<h1>Local</h1>')
        linked = self.root / 'linked'
        try:
            linked.symlink_to(real, target_is_directory=True)
        except OSError:
            self.skipTest('creating symlinks is unavailable')
        for path in [linked, linked / 'page.html', linked / '..' / 'real']:
            with self.assertRaises(InvalidInput):
                inspect_site(path)
        (real / '.git').symlink_to(linked, target_is_directory=True)
        report = inspect_site(real)
        self.assertEqual(report['files_scanned'], 1)
        self.assertIn('symlink', report['coverage_issues'])
        self.assertEqual(report['ignored_directories'], 0)

    @unittest.skipUnless(hasattr(os, 'mkfifo'), 'FIFOs unavailable')
    def test_fifo_is_not_opened_or_treated_as_source(self):
        fifo = self.root / 'waiting.js'
        os.mkfifo(fifo)
        with self.assertRaises(InvalidInput):
            inspect_site(fifo)
        with patch('tools.inspect_site.os.open', side_effect=AssertionError('FIFO opened')):
            report = inspect_site(self.root)
        self.assertIn('non-regular-file', report['coverage_issues'])

    def test_text_output_quotes_untrusted_path_control_characters(self):
        self.write('odd\x1b[31m\nname.js', "fetch('/fictional');")
        output = render_text(inspect_site(self.root))
        self.assertNotIn('\x1b', output)
        self.assertIn('\\u001b', output)
        self.assertIn('\\nname.js', output)

    def test_cli_status_codes_json_and_invalid_input_redaction(self):
        path = self.write('local.html', '<h1>Hello</h1>')
        for arguments, expected in [([str(path)], 0),
                                    ([str(self.root / 'DO_NOT_PUBLISH')], 2),
                                    ([str(path), '--max-files', '0'], 2)]:
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                code = main(arguments + ['--format', 'json'])
            report = json.loads(output.getvalue())
            self.assertEqual(code, expected)
            self.assertNotIn('DO_NOT_PUBLISH', output.getvalue())
            self.assertEqual(report['complete'], expected == 0)
        self.write('request.js', "fetch('/fictional');")
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(main([str(self.root)]), 1)

    def test_result_order_is_deterministic(self):
        self.write('z.js', "localStorage.getItem('fictional');\nfetch('/read');")
        self.write('a.css', '@import "local.css";')
        self.assertEqual(inspect_site(self.root), inspect_site(self.root))


if __name__ == '__main__':
    unittest.main()
