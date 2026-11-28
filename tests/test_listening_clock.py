"""Exercise the actual listening-clock example with small DOM doubles.

Node is optional. This is not a native browser or audio-playback test.
"""
import json
import shutil
import subprocess
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
HARNESS = ROOT / 'tests' / 'listening_clock_harness.cjs'
NODE = shutil.which('node')


@unittest.skipUnless(NODE, 'Node is not installed; listening-clock script checks were not run')
class NudiscoAiListeningClockTests(unittest.TestCase):
    def run_case(self, name):
        result = subprocess.run(
            [NODE, str(HARNESS), name], cwd=ROOT, capture_output=True,
            text=True, timeout=15, check=False,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        report = json.loads(result.stdout)
        self.assertEqual(report, {'status': 'passed', 'cases': [name]})

    def test_pause_seek_and_overlapping_ranges(self):
        self.run_case('pause_seek_and_union')

    def test_fresh_source_load_starts_a_new_epoch(self):
        self.run_case('fresh_load_counts_again')

    def test_stories_require_coverage_and_expected_order(self):
        self.run_case('story_completion_requires_coverage_and_order')

    def test_seek_to_endpoint_cannot_complete_a_story(self):
        self.run_case('seeking_to_endpoint_is_not_natural_completion')

    def test_target_thresholds_and_interlude_budget(self):
        self.run_case('threshold_integration_and_category_scope')

    def test_specials_wait_for_a_boundary_without_backlog(self):
        self.run_case('overdue_special_waits_without_catchup')

    def test_input_bounds_reset_and_detached_snapshot(self):
        self.run_case('input_bounds_reset_and_detached_snapshot')

    def test_simulation_has_finite_resource_limits(self):
        self.run_case('finite_session_and_load_limits')


if __name__ == '__main__':
    unittest.main()
