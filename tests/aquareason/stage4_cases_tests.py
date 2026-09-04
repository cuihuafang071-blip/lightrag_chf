from __future__ import annotations

import unittest
from collections import Counter
from pathlib import Path

from aquareason.benchmark import HIDDEN_LEAK_KEYS
from aquareason.data import FWIDataset
from aquareason.evidence import canonical_json
from aquareason.stage4_cases import Stage4CaseBuilder, summarize_case_coverage


REPO_ROOT = Path(__file__).resolve().parents[2]
DATASET_ROOT = REPO_ROOT / "inputs/aquareason_stage2_fwi/Data-Campaign-Data"


class Stage4CaseBuilderTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.dataset = FWIDataset.load(DATASET_ROOT)
        cls.first = Stage4CaseBuilder(cls.dataset).build()
        cls.second = Stage4CaseBuilder(cls.dataset).build()

    def test_exact_32_real_fwi_cases_with_eight_per_task(self) -> None:
        self.assertEqual(len(self.first.cases), 32)
        self.assertEqual(Counter(case.public.task_type for case in self.first.cases), Counter({"T1_TREND": 8, "T2_CHANGE_POINT": 8, "T3_OBSERVATION_ANOMALY": 8, "T4_SENSOR_SUSPECT": 8}))
        self.assertTrue(all(case.hidden.ground_truth_source for case in self.first.cases))

    def test_case_set_and_manifest_are_deterministic(self) -> None:
        self.assertEqual(canonical_json(self.first.case_manifest), canonical_json(self.second.case_manifest))
        self.assertEqual([case.public.case_id for case in self.first.cases], [case.public.case_id for case in self.second.cases])

    def test_stage3_cases_and_source_rows_are_excluded(self) -> None:
        self.assertEqual(self.first.stage3_case_overlap, ())
        self.assertEqual(self.first.stage3_source_row_overlap, ())
        all_refs = [
            (ref["file"], ref["row_number"], ref["timestamp"])
            for case in self.first.cases
            for ref in case.hidden.ground_truth_source
            if ref["file"].startswith("csv/ara2_")
        ]
        self.assertEqual(len(all_refs), len(set(all_refs)))

    def test_pond_and_variable_hygiene(self) -> None:
        coverage = summarize_case_coverage(self.first)
        self.assertGreaterEqual(coverage["distinct_ponds"], 8)
        self.assertLessEqual(coverage["max_cases_per_pond"], 4)
        self.assertEqual(coverage["variable_coverage"], {"DO": 12, "pH": 12, "temperature": 8})
        for task in coverage["task_variable_coverage"]:
            self.assertEqual(coverage["task_variable_coverage"][task], {"DO": 3, "pH": 3, "temperature": 2})

    def test_visible_payload_contains_no_hidden_gold_key(self) -> None:
        for case in self.first.cases:
            serialized = canonical_json(case.model_visible_payload())
            self.assertTrue(all(f'"{key}"' not in serialized for key in HIDDEN_LEAK_KEYS))

    def test_variable_scoped_qc_visibility(self) -> None:
        for case in self.first.cases:
            for observation in case.public.observations:
                keys = set(observation["qc"])
                expected = {"QC_Flag_DateTime"}
                if case.public.variable == "DO":
                    expected.add("QC_Flag_DO")
                elif case.public.variable == "pH":
                    expected.add("QC_Flag_pH")
                self.assertEqual(keys, expected)

    def test_model_values_bind_to_exact_source_rows(self) -> None:
        for case in self.first.cases:
            window = self.first.windows[case.public.case_id]
            visible = [(item["timestamp"], item["value"]) for item in case.public.observations]
            expected = [(row.timestamp_original, row.values[case.public.variable]) for row in sorted(window.rows, key=lambda row: (row.timestamp_parsed, row.source_row))]
            self.assertEqual(visible, expected)

    def test_support_context_is_raw_and_date_level_only(self) -> None:
        contexts = [context for case in self.first.cases for context in case.public.support_event_context]
        for context in contexts:
            self.assertEqual(context["source_context"], "publisher support record; date-level overlap only")
            self.assertNotIn("EXPECTED_STATE", context["raw_event_description"])
            self.assertNotIn("DEFINITELY SENSOR FAILURE", context["raw_event_description"])


if __name__ == "__main__":
    unittest.main()
