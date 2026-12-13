import io
import json
import os
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest.mock import patch

from tools.compare_urls import MAX_BYTES, MAX_LINES, compare, main


BASE = 'https://example.invalid'


class CompareUrlsTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.left = self.root / 'expected.txt'
        self.right = self.root / 'actual.txt'
        for path in (self.left, self.right):
            path.write_text(BASE + '/\n', encoding='utf-8')

    def test_order_bom_blank_lines_and_default_port(self):
        self.left.write_bytes(('\ufeff' + BASE + '\r\n\r\n' + BASE + '/café\r\n').encode())
        self.right.write_text('HTTPS://EXAMPLE.INVALID:443/café\n' + BASE + '/')
        result = compare(self.left, self.right)
        self.assertTrue(result['match'])
        self.assertEqual(result['expected_unique'], 2)

    def test_missing_extra_and_repeat_line_numbers(self):
        self.left.write_text(f'{BASE}/\n\n{BASE}/old\n{BASE}/old\n')
        self.right.write_text(f'{BASE}/new\n{BASE}/\n{BASE}/new\n{BASE}/new')
        self.assertEqual(compare(self.left, self.right), dict(
            match=False, expected_unique=2, actual_unique=2,
            missing_expected_lines=[3], extra_actual_lines=[1],
            expected_duplicates=[[3, 4]], actual_duplicates=[[1, 3], [1, 4]]))

    def test_duplicate_alone_fails_comparison(self):
        self.right.write_text(f'{BASE}/\n{BASE}')
        self.assertFalse(compare(self.left, self.right)['match'])

    def test_exact_path_and_query_spelling(self):
        paths = [('/a', '/A'), ('/a', '/a/'), ('/%61', '/a'), ('/', '/?'),
                 ('/?a=1&b=2', '/?b=2&a=1')]
        for left, right in paths:
            with self.subTest(left=left):
                self.left.write_text(BASE + left)
                self.right.write_text(BASE + right)
                self.assertFalse(compare(self.left, self.right)['match'])

    def test_reject_malformed_or_different_origins(self):
        for value in ('', '   ', '/local', 'file:///page', 'http://example.invalid',
                      'https://elsewhere.invalid/', BASE + ':80', BASE + ':99999',
                      BASE + ':', BASE + '/#part', BASE + '/a b', BASE + '/%aZ',
                      BASE + '/a\tb', BASE + '/a\\b', BASE + '/\x00',
                      'https://user' + '@' + 'example.invalid', BASE + '/\nhttps://other.invalid/'):
            with self.subTest(value=value), self.assertRaises(ValueError):
                self.right.write_text(value)
                compare(self.left, self.right)

    def test_limits_and_utf8(self):
        for data in (b'\xff', b'x' * (MAX_BYTES + 1), BASE.encode() + b'/' * 4096,
                     b'\n' * MAX_LINES + BASE.encode()):
            self.right.write_bytes(data)
            with self.assertRaises(ValueError):
                compare(self.left, self.right)

    def test_symlink_and_directory_rejected(self):
        linked = self.root / 'linked'
        linked.symlink_to(self.right)
        for path in (linked, self.root, self.root / 'absent'):
            with self.assertRaises(ValueError):
                compare(self.left, path)

    @unittest.skipUnless(hasattr(os, 'mkfifo'), 'requires FIFO support')
    def test_fifo_rejected(self):
        fifo = self.root / 'fifo'
        os.mkfifo(fifo)
        with self.assertRaises(ValueError):
            compare(self.left, fifo)

    def test_no_requests_writes_or_values_in_output(self):
        args = [str(self.left), str(self.right)]
        with patch('socket.socket', side_effect=AssertionError('network')):
            for data, code in [(BASE, 0), (BASE + '/PRIVATE?q=PRIVATE', 1)]:
                self.right.write_text(data)
                out = io.StringIO()
                with redirect_stdout(out):
                    self.assertEqual(main(args), code)
                self.assertEqual(json.loads(out.getvalue())['match'], code == 0)
                for value in (BASE, 'PRIVATE', str(self.root)):
                    self.assertNotIn(value, out.getvalue())
                self.assertEqual(self.right.read_text(), data)
        self.assertEqual(set(self.root.iterdir()), {self.left, self.right})

    def test_bad_input_reports_side_and_line_only(self):
        self.right.write_text(BASE + '\nPRIVATE')
        err = io.StringIO()
        with redirect_stderr(err), self.assertRaises(SystemExit) as error:
            main([str(self.left), str(self.right)])
        self.assertEqual(error.exception.code, 2)
        self.assertIn('Actual line 2', err.getvalue())
        self.assertNotIn('PRIVATE', err.getvalue())
        self.assertNotIn(str(self.root), err.getvalue())
