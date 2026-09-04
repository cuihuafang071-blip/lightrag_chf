from __future__ import annotations

import subprocess
import unittest
from pathlib import Path

from aquareason.evidence import canonical_json
from aquareason.run_stage3_validation import validate

REPO_ROOT = Path(__file__).resolve().parents[2]
DATA_ROOT = REPO_ROOT / "inputs/aquareason_stage2_fwi/Data-Campaign-Data"


class FullStage3PipelineTests(unittest.TestCase):
    def test_full_real_fwi_pipeline_passes(self) -> None:
        summary = validate(DATA_ROOT)
        self.assertEqual("READY_FOR_GPT_STAGE3_REVIEW", summary["stage3_status"])
        self.assertEqual(8, summary["validation"]["cases_passed"])
        self.assertEqual(0, summary["validation"]["cases_failed"])

    def test_full_pipeline_is_deterministic_across_runs(self) -> None:
        first = validate(DATA_ROOT)
        second = validate(DATA_ROOT)
        self.assertEqual(canonical_json(first), canonical_json(second))
        self.assertTrue(first["determinism_passed"])
        self.assertTrue(first["case_identity_determinism_passed"])

    def test_pipeline_covers_required_tools_and_states(self) -> None:
        summary = validate(DATA_ROOT)["validation"]
        self.assertEqual(4, len(summary["tool_coverage"]))
        self.assertEqual({"VALID", "ANOMALOUS", "SENSOR_SUSPECTED", "INSUFFICIENT", "CONFLICTING"}, set(summary["state_coverage"]))

    def test_frozen_input_git_worktree_is_clean(self) -> None:
        status = subprocess.run(
            ["git", "status", "--short"],
            cwd=DATA_ROOT,
            check=True,
            capture_output=True,
            text=True,
        ).stdout
        self.assertEqual("", status)

    def test_stage3_does_not_close_stage_or_start_stage4(self) -> None:
        summary = validate(DATA_ROOT)
        self.assertFalse(summary["stage3_closed"])
        self.assertFalse(summary["stage4_started"])
        self.assertFalse(summary["validation"]["formal_benchmark_built"])
        self.assertFalse(summary["validation"]["formal_split_created"])
        self.assertFalse(summary["validation"]["llm_used"])


if __name__ == "__main__":
    unittest.main()
