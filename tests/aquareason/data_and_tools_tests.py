from __future__ import annotations

import hashlib
import tempfile
import unittest
from dataclasses import replace
from datetime import timedelta
from pathlib import Path

from aquareason.data import (
    FROZEN_CONTINUOUS_FILE_HASHES,
    FROZEN_SUPPORT_FILE_HASHES,
    FWIDataset,
    MissingSourceError,
    UnknownPondError,
    UnknownVariableError,
    WindowContinuityError,
)
from aquareason.evidence import derive_observation_state
from aquareason.tools import (
    anomaly_tool,
    change_point_tool,
    run_tool,
    sensor_suspect_tool,
    trend_tool,
)
from tests.aquareason.helpers import numeric_window

REPO_ROOT = Path(__file__).resolve().parents[2]
DATA_ROOT = REPO_ROOT / "inputs/aquareason_stage2_fwi/Data-Campaign-Data"


class DataLoaderTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.dataset = FWIDataset.load(DATA_ROOT)

    def test_loads_frozen_17_ponds_and_72750_rows(self) -> None:
        self.assertEqual(17, len(self.dataset.pond_ids))
        self.assertEqual(72_750, self.dataset.row_count)

    def test_source_identity_and_timestamp_are_preserved(self) -> None:
        row = next(self.dataset.all_rows())
        self.assertEqual(2, row.source_row)
        self.assertEqual(row.timestamp_original, row.timestamp_parsed.strftime("%Y-%m-%d %H:%M:%S"))
        self.assertTrue(row.source_file.startswith("csv/ara2_"))

    def test_all_frozen_file_hashes_match_stage2(self) -> None:
        for relative, expected in {**FROZEN_CONTINUOUS_FILE_HASHES, **FROZEN_SUPPORT_FILE_HASHES}.items():
            actual = hashlib.sha256((DATA_ROOT / relative).read_bytes()).hexdigest()
            self.assertEqual(expected, actual, relative)

    def test_conflicting_duplicates_preserve_all_rows(self) -> None:
        conflicts = [row for row in self.dataset.all_rows() if row.duplicate_conflict]
        groups = {(row.pond_id, row.timestamp_parsed) for row in conflicts}
        self.assertEqual(512, len(conflicts))
        self.assertEqual(254, len(groups))
        self.assertEqual({"ara2_3ed4df8e", "ara2_6ca69422"}, {pond for pond, _ in groups})

    def test_zero_is_preserved_but_not_a_valid_numeric_point(self) -> None:
        row = next(row for row in self.dataset.all_rows() if row.values["DO"] == 0.0)
        window = self.dataset.window(row.pond_id, row.timestamp_parsed, row.timestamp_parsed)
        self.assertEqual(0.0, window.rows[0].values["DO"])
        self.assertEqual([], window.valid_points("DO"))

    def test_gap_window_fails_closed_by_default(self) -> None:
        rows = self.dataset.rows_by_pond["ara2_0677080b"]
        pair = next((left, right) for left, right in zip(rows, rows[1:]) if right.timestamp_parsed - left.timestamp_parsed > timedelta(minutes=20))
        with self.assertRaises(WindowContinuityError):
            self.dataset.window(pair[0].pond_id, pair[0].timestamp_parsed, pair[1].timestamp_parsed)

    def test_missing_source_file_fails_closed(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaises(MissingSourceError):
                FWIDataset.load(directory, verify_hashes=False)

    def test_unknown_pond_fails_closed(self) -> None:
        with self.assertRaises(UnknownPondError):
            self.dataset.window("unknown", next(self.dataset.all_rows()).timestamp_parsed, next(self.dataset.all_rows()).timestamp_parsed)

    def test_unknown_variable_fails_closed(self) -> None:
        window = numeric_window([1, 2, 3, 4, 5, 6])
        with self.assertRaises(UnknownVariableError):
            window.valid_points("salinity")


class GoldenVectorToolTests(unittest.TestCase):
    @staticmethod
    def _replace_first(window, *, values=None, qc_fields=None):
        rows = list(window.rows)
        rows[0] = replace(
            rows[0],
            values=values if values is not None else rows[0].values,
            qc_fields=qc_fields if qc_fields is not None else rows[0].qc_fields,
        )
        return replace(window, rows=tuple(rows))

    def test_trend_strictly_increasing(self) -> None:
        self.assertEqual("INCREASING", trend_tool(numeric_window([1, 2, 3, 4, 5, 6, 7, 8]), "DO").output["trend_class"])

    def test_trend_strictly_decreasing(self) -> None:
        self.assertEqual("DECREASING", trend_tool(numeric_window([8, 7, 6, 5, 4, 3, 2, 1]), "DO").output["trend_class"])

    def test_trend_flat(self) -> None:
        result = trend_tool(numeric_window([5] * 8), "DO")
        self.assertEqual("STABLE", result.output["trend_class"])
        self.assertEqual(0.0, result.output["slope_per_hour"])

    def test_change_point_single_obvious_shift(self) -> None:
        result = change_point_tool(numeric_window([1] * 4 + [5] * 4), "DO")
        self.assertTrue(result.output["change_detected"])
        self.assertEqual(4, result.output["change_index"])
        self.assertEqual(4.0, result.output["change_magnitude"])

    def test_change_point_flat_negative_case(self) -> None:
        result = change_point_tool(numeric_window([5] * 8), "DO")
        self.assertFalse(result.output["change_detected"])

    def test_insufficient_points(self) -> None:
        self.assertEqual("INSUFFICIENT", trend_tool(numeric_window([1, 2, 3]), "DO").tool_status)
        self.assertEqual("INSUFFICIENT", change_point_tool(numeric_window([1, 2, 3]), "DO").tool_status)

    def test_conflicting_duplicate_timestamp(self) -> None:
        window = numeric_window([1, 2, 3, 4, 5, 6, 7, 8], duplicate_conflict=True)
        self.assertEqual("CONFLICTING_INPUT", trend_tool(window, "DO").tool_status)
        self.assertEqual("CONFLICTING_INPUT", change_point_tool(window, "DO").tool_status)

    def test_frozen_state_priority_puts_insufficient_above_conflicting(self) -> None:
        window = numeric_window([1, 2, 3, 4], duplicate_conflict=True)
        primary = trend_tool(window, "DO")
        anomaly = anomaly_tool(window, "DO")
        sensor = sensor_suspect_tool(window, "DO")
        self.assertEqual("INSUFFICIENT", derive_observation_state(primary, anomaly, sensor))

    def test_publisher_qc_and_programmatic_anomaly_are_distinct(self) -> None:
        recorded = anomaly_tool(numeric_window([1] * 8, qc_flag="DO_jump_>2"), "DO")
        zero = anomaly_tool(numeric_window([0, 1, 1, 1, 1, 1, 1, 1]), "DO")
        self.assertIn("RECORDED_QC_EVENT:DO_jump_>2", recorded.output["anomaly_types"])
        self.assertIn("PROGRAMMATIC_ANOMALY:ZERO_ARTIFACT", zero.output["anomaly_types"])

    def test_sensor_suspect_zero_is_hard_recorded(self) -> None:
        result = sensor_suspect_tool(numeric_window([0, 1, 1, 1, 1, 1, 1, 1]), "DO")
        self.assertEqual("HARD_RECORDED", result.output["evidence_authority"])
        self.assertEqual("SENSOR_SUSPECTED", result.output["recommended_observation_state"])

    def test_sensor_suspect_qc_only_is_weak_anomalous(self) -> None:
        result = sensor_suspect_tool(numeric_window([1] * 8, qc_flag="DO_jump_>2"), "DO")
        self.assertEqual("WEAK", result.output["evidence_authority"])
        self.assertEqual("ANOMALOUS", result.output["recommended_observation_state"])

    def test_invalid_args_fail_closed(self) -> None:
        result = trend_tool(numeric_window([1] * 8), "DO", {"min_valid": 1})
        self.assertEqual("INVALID_ARGUMENT", result.tool_status)

    def test_unknown_tool_and_variable_fail_closed(self) -> None:
        window = numeric_window([1] * 8)
        self.assertEqual("INVALID_ARGUMENT", run_tool("unknown", window, "DO").tool_status)
        self.assertEqual("INVALID_ARGUMENT", run_tool("stage3_endpoint_median_trend", window, "salinity").tool_status)

    def test_ph_zero_does_not_leak_into_do_anomaly_scope(self) -> None:
        window = numeric_window([5] * 8)
        values = {**window.rows[0].values, "pH": 0.0}
        result = anomaly_tool(self._replace_first(window, values=values), "DO")
        self.assertNotIn("PROGRAMMATIC_ANOMALY:ZERO_ARTIFACT", result.output["anomaly_types"])

    def test_ph_qc_does_not_leak_into_do_t3_or_t4_scope(self) -> None:
        window = numeric_window([5] * 8)
        qc = {**window.rows[0].qc_fields, "QC_Flag_pH": "pH_jump_>1"}
        scoped = self._replace_first(window, qc_fields=qc)
        self.assertFalse(anomaly_tool(scoped, "DO").output["anomaly_present"])
        self.assertEqual("VALID", sensor_suspect_tool(scoped, "DO").output["recommended_observation_state"])

    def test_do_qc_counts_for_do_scope(self) -> None:
        window = numeric_window([5] * 8)
        qc = {**window.rows[0].qc_fields, "QC_Flag_DO": "DO_jump_>2"}
        result = anomaly_tool(self._replace_first(window, qc_fields=qc), "DO")
        self.assertIn("RECORDED_QC_EVENT:DO_jump_>2", result.output["anomaly_types"])

    def test_datetime_qc_applies_to_all_variable_scopes(self) -> None:
        window = numeric_window([5] * 8)
        qc = {**window.rows[0].qc_fields, "QC_Flag_DateTime": "time_gap_>20min"}
        scoped = self._replace_first(window, qc_fields=qc)
        for variable in ("DO", "pH", "temperature"):
            with self.subTest(variable=variable):
                result = anomaly_tool(scoped, variable)
                self.assertIn("RECORDED_QC_EVENT:time_gap_>20min", result.output["anomaly_types"])


if __name__ == "__main__":
    unittest.main()
