import io
import json
import unittest
from contextlib import redirect_stderr, redirect_stdout

from tools.playback_coverage import MAX_RANGES, coverage, main


class CoverageTests(unittest.TestCase):
    def test_partial_overlap_replay_seek_and_reordering(self):
        spans = ['60:90', '5:20', '0:15', '7:10', '0:15']
        result = coverage('90', spans)
        self.assertEqual(result, dict(duration_seconds=90, covered_seconds=50,
                                      uncovered_seconds=40, complete=False,
                                      gaps_seconds=[[20, 60]]))
        self.assertEqual(coverage('90', spans[::-1]), result)

    def test_adjacent_intervals_have_no_rounding_gap(self):
        result = coverage('0.3', ['0:0.1', '0.100:0.299', '0.299:0.3'])
        self.assertTrue(result['complete'])
        self.assertEqual(result['covered_seconds'], 0.3)
        self.assertEqual(result['gaps_seconds'], [])

    def test_start_internal_and_end_gaps(self):
        result = coverage('8', ['1:5', '5.001:7'])
        self.assertEqual(result['gaps_seconds'], [[0, 1], [5, 5.001], [7, 8]])
        self.assertEqual(result['uncovered_seconds'], 2.001)

    def test_new_load_has_no_credit(self):
        self.assertTrue(coverage('42', ['0:42'])['complete'])
        self.assertEqual(coverage('42', [])['gaps_seconds'], [[0, 42]])

    def test_invalid_intervals(self):
        for item in ('0', '0:', '0:1:2', '0:NaN', '-1:2', '1:1', '3:2',
                     '1:4.001', '0:0.0001', 'inf:1', '1e-3:2'):
            with self.subTest(item=item), self.assertRaises(ValueError):
                coverage('4', [item])

    def test_duration_and_interval_limits(self):
        for duration in ('0', '604800.001', 'NaN', '1000000', '-42'):
            with self.subTest(duration=duration), self.assertRaises(ValueError):
                coverage(duration, [])
        many = ['0:1'] * MAX_RANGES
        self.assertEqual(coverage('604800', many)['covered_seconds'], 1)
        with self.assertRaises(ValueError):
            coverage('604800', many + ['1:2'])

    def test_command_outputs_json_and_rejects_bad_data(self):
        out = io.StringIO()
        with redirect_stdout(out):
            self.assertEqual(main(['30', '0:8', '3:6', '20:24']), 0)
        self.assertEqual(json.loads(out.getvalue())['covered_seconds'], 12)
        with redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as error:
            main(['30', '28:31'])
        self.assertEqual(error.exception.code, 2)
