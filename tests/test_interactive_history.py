"""Exercise the real interactive-history script with DOM/observer doubles.

These checks do not establish native layout, focus, selection or accessibility.
Node is optional and its absence is reported as an explicit skip.
"""
import json
from pathlib import Path
import shutil
import subprocess
import unittest


ROOT = Path(__file__).resolve().parents[1]
HARNESS = ROOT / "tests" / "interactive_history_harness.cjs"
NODE = shutil.which("node")


@unittest.skipUnless(NODE, "Node is not installed; interactive-history script checks were not run")
class NudiscoAiInteractiveHistoryTests(unittest.TestCase):
    def run_case(self, name):
        result = subprocess.run(
            [NODE, str(HARNESS), name], cwd=ROOT, capture_output=True,
            text=True, timeout=10, check=False,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertEqual(json.loads(result.stdout), {"status": "passed", "cases": [name]})

    def test_cumulative_losses_never_rewrite_earlier_stages(self):
        self.run_case("cumulative_losses")

    def test_earlier_continue_extends_latest_independent_state(self):
        self.run_case("independent_state")

    def test_remount_restores_reading_state_and_measured_height(self):
        self.run_case("remount_state")

    def test_focus_and_selection_pin_until_reconsidered(self):
        self.run_case("focus_and_selection")

    def test_blank_continuations_keep_only_lightweight_shells(self):
        self.run_case("blank_continuations")

    def test_fallback_hidden_document_print_and_reset(self):
        self.run_case("fallback_reset_print")

    def test_snapshot_is_detached_and_append_requests_no_navigation(self):
        self.run_case("snapshot_and_navigation")


if __name__ == "__main__":
    unittest.main()
