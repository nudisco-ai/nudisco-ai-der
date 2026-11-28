"""Run the actual demo script with DOM/timer doubles, not a native browser.

Node is optional for this test module; absent Node is an explicit skip. The
Python validator, release tools and site inspector do not depend on Node.
"""
import json
import shutil
import subprocess
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
HARNESS = ROOT / 'tests' / 'rendering_harness.cjs'
NODE = shutil.which('node')


@unittest.skipUnless(NODE, 'Node is not installed; rendering script-model checks were not run')
class NudiscoAiRenderingTests(unittest.TestCase):
    def run_case(self, name):
        result = subprocess.run(
            [NODE, str(HARNESS), name], cwd=ROOT, capture_output=True,
            text=True, timeout=10, check=False,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        report = json.loads(result.stdout)
        self.assertEqual(report['status'], 'passed')
        self.assertEqual(report['cases'], [name])

    def test_whole_objects_wait_for_offscreen_admission(self):
        self.run_case('whole_object_admission')

    def test_center_only_example_exposes_overlap(self):
        self.run_case('center_only_failure')

    def test_finite_scene_limits_and_reset(self):
        self.run_case('finite_limits_and_reset')

    def test_playback_pauses_for_hidden_document(self):
        self.run_case('hidden_document_pauses')

    def test_playback_ends_and_manual_actions_pause(self):
        self.run_case('playback_end_and_manual_step')

    def test_dialog_pauses_and_requests_focus_return(self):
        self.run_case('dialog_pause_and_focus_request')

    def test_snapshot_cannot_mutate_live_scene(self):
        self.run_case('snapshot_is_detached')


if __name__ == '__main__':
    unittest.main()
