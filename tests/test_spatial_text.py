"""Execute the checked-in spatial example's finite model, not a browser."""
import json
import shutil
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HARNESS = ROOT / 'tests' / 'spatial_text_harness.cjs'
NODE = shutil.which('node')


@unittest.skipUnless(NODE, 'Node is not installed; spatial-text model checks were not run')
class NudiscoAiSpatialTextTests(unittest.TestCase):
    def run_case(self, name):
        result = subprocess.run([NODE, str(HARNESS), name], cwd=ROOT,
                                capture_output=True, text=True, timeout=10,
                                check=False)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        report = json.loads(result.stdout)
        self.assertEqual(report['status'], 'passed')
        self.assertEqual(report['cases'], [name])

    def test_displaced_notes_are_found_at_current_coordinates(self):
        self.run_case('displaced_rediscovery')

    def test_late_admission_uses_whole_object_bounds(self):
        self.run_case('whole_object_late_admission')

    def test_overview_return_rechecks_current_view(self):
        self.run_case('overview_rechecks_current_camera')

    def test_zoom_keeps_pointer_world_anchor(self):
        self.run_case('zoom_keeps_pointer_anchor')

    def test_physics_work_and_velocity_are_bounded_and_settle(self):
        self.run_case('physics_limits_and_rest')

    def test_pinned_and_boundary_contacts_settle(self):
        self.run_case('pinned_and_boundary_contacts_settle')

    def test_motion_stops_for_reading_hidden_and_reduced_motion(self):
        self.run_case('reduced_hidden_and_reader_pause')

    def test_finite_state_focus_retention_reset_and_snapshot(self):
        self.run_case('finite_limits_focus_and_detached_state')

    def test_native_selection_does_not_leave_a_stale_gesture(self):
        self.run_case('native_selection_does_not_own_a_pointer')

    def test_pinch_cancellation_and_reader_focus_handoff(self):
        self.run_case('pinch_cancels_throw_and_reader_returns_focus')


if __name__ == '__main__':
    unittest.main()
