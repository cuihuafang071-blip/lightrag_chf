from __future__ import annotations

import copy
import unittest
from datetime import datetime
from pathlib import Path

from aquareason.benchmark import (
    HIDDEN_GOLD_FIELDS,
    PUBLIC_CASE_FIELDS,
    RUNTIME_PROTOCOL_FIELDS,
    Stage3BenchmarkBuilder,
    assert_no_hidden_gold,
)
from aquareason.data import DEVICE_ID, DatasetError, FWIDataset, TIMESTAMP_FORMAT
from aquareason.evaluator import IndependentEvaluator
from aquareason.evidence import (
    REQUIRED_EVIDENCE_FIELDS,
    build_observation_evidence,
    canonical_json,
    compute_evidence_hash,
    sha256_canonical,
    source_hash_from_records,
)
from aquareason.run_stage3_validation import _tool_for_task
from aquareason.tools import ANOMALY_TOOL_NAME, SENSOR_TOOL_NAME, anomaly_tool, run_tool, sensor_suspect_tool

REPO_ROOT = Path(__file__).resolve().parents[2]
DATA_ROOT = REPO_ROOT / "inputs/aquareason_stage2_fwi/Data-Campaign-Data"


class EvidenceBenchmarkEvaluatorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.dataset = FWIDataset.load(DATA_ROOT)
        cls.benchmark = Stage3BenchmarkBuilder(cls.dataset).build()
        cls.evaluator = IndependentEvaluator(cls.dataset)

    def _evidence(self, index: int = 0):
        case = self.benchmark.cases[index]
        window = self.benchmark.windows[case.public.case_id]
        name = _tool_for_task(case.public.task_type)
        primary = run_tool(name, window, case.public.variable)
        anomaly = primary if name == ANOMALY_TOOL_NAME else anomaly_tool(window, case.public.variable)
        sensor = primary if name == SENSOR_TOOL_NAME else sensor_suspect_tool(window, case.public.variable)
        return case, build_observation_evidence(window, case.public.variable, case.public.window_id, primary, anomaly, sensor)

    def _bind_mutated_sources(self, evidence: dict) -> None:
        records = [self.dataset.resolve_source_ref(ref) for ref in evidence["source_rows"]]
        evidence["source_hash"] = source_hash_from_records(records)
        identity = {
            "dataset_id": evidence["dataset_id"],
            "dataset_version": evidence["dataset_version"],
            "pond_id": evidence["pond_id"],
            "window_id": evidence["window_id"],
            "variable": evidence["variable"],
            "tool_name": evidence["tool_name"],
            "tool_version": evidence["tool_version"],
            "tool_args": evidence["tool_args"],
            "source_hash": evidence["source_hash"],
        }
        evidence["evidence_id"] = f"oe_{sha256_canonical(identity)[:24]}"
        evidence["evidence_hash"] = compute_evidence_hash(evidence)

    def test_visibility_surfaces_have_exact_allowlists(self) -> None:
        case = self.benchmark.cases[0]
        self.assertEqual(set(PUBLIC_CASE_FIELDS), set(case.model_visible_payload()))
        self.assertEqual(set(RUNTIME_PROTOCOL_FIELDS), set(case.runtime_payload()))
        self.assertEqual(set(HIDDEN_GOLD_FIELDS), set(case.hidden.to_dict()))

    def test_hidden_gold_is_absent_from_visible_payloads(self) -> None:
        for case in self.benchmark.cases:
            visible = {**case.model_visible_payload(), **case.runtime_payload()}
            self.assertFalse(set(HIDDEN_GOLD_FIELDS).intersection(visible))
            assert_no_hidden_gold(visible)

    def test_hidden_gold_leakage_attempt_fails_closed(self) -> None:
        with self.assertRaises(ValueError):
            assert_no_hidden_gold({"case_id": "x", "tool_oracle": {"required_tool_set": ["x"]}})

    def test_bounded_case_set_covers_all_observation_states(self) -> None:
        self.assertEqual(8, len(self.benchmark.cases))
        self.assertEqual({"VALID", "ANOMALOUS", "SENSOR_SUSPECTED", "INSUFFICIENT", "CONFLICTING"}, {case.hidden.expected_observation_state for case in self.benchmark.cases})
        self.assertFalse(self.benchmark.formal_split_created)

    def test_case_identity_is_deterministic(self) -> None:
        again = Stage3BenchmarkBuilder(self.dataset).build()
        self.assertEqual([case.public.case_id for case in self.benchmark.cases], [case.public.case_id for case in again.cases])
        self.assertEqual([case.public.window_id for case in self.benchmark.cases], [case.public.window_id for case in again.cases])

    def test_observation_evidence_schema_is_exact(self) -> None:
        _, evidence = self._evidence()
        self.assertEqual(set(REQUIRED_EVIDENCE_FIELDS), set(evidence.to_dict()))
        self.assertEqual(DEVICE_ID, evidence.device_id)

    def test_source_rows_trace_to_exact_raw_records(self) -> None:
        _, evidence = self._evidence()
        for ref in evidence.source_rows:
            resolved = self.dataset.resolve_source_ref(ref)
            self.assertEqual(ref, resolved.source_ref())

    def test_hashes_are_deterministic(self) -> None:
        _, first = self._evidence()
        _, second = self._evidence()
        self.assertEqual(first.source_hash, second.source_hash)
        self.assertEqual(first.evidence_hash, second.evidence_hash)
        self.assertEqual(canonical_json(first.to_dict()), canonical_json(second.to_dict()))

    def test_hash_mutation_is_rejected(self) -> None:
        case, evidence = self._evidence()
        mutated = evidence.to_dict()
        mutated["tool_output"] = {**mutated["tool_output"], "trend_class": "STABLE"}
        result = self.evaluator.evaluate(case, mutated)
        self.assertFalse(result.checks["evidence_hash"])
        self.assertFalse(result.checks["tool_output_consistency"])

    def test_source_row_mutation_is_rejected(self) -> None:
        case, evidence = self._evidence()
        mutated = evidence.to_dict()
        mutated["source_rows"] = copy.deepcopy(mutated["source_rows"])
        mutated["source_rows"][0]["row_number"] = 999_999
        result = self.evaluator.evaluate(case, mutated)
        self.assertFalse(result.checks["source_binding"])
        self.assertFalse(result.checks["source_hash"])

    def test_valid_but_out_of_window_source_row_is_rejected(self) -> None:
        case, evidence = self._evidence()
        end = datetime.strptime(case.public.end_timestamp, TIMESTAMP_FORMAT)
        extra = next(
            row
            for row in self.dataset.rows_by_pond[case.public.pond_id]
            if row.timestamp_parsed > end
        )
        refs = [*evidence.source_rows, extra.source_ref()]
        with self.assertRaises(DatasetError):
            self.dataset.window_from_source_refs(
                case.public.pond_id,
                datetime.strptime(case.public.start_timestamp, TIMESTAMP_FORMAT),
                end,
                refs,
            )

    def test_valid_support_row_from_another_pond_is_rejected(self) -> None:
        case, evidence = self._evidence()
        foreign = next(record for record in self.dataset.support_records if record.pond_id != case.public.pond_id)
        continuous_ref = evidence.source_rows[0]
        continuous = self.dataset.resolve_source_ref(continuous_ref)
        start = min(continuous.timestamp_parsed, foreign.event_start)
        end = max(continuous.timestamp_parsed, foreign.event_end)
        with self.assertRaises(DatasetError):
            self.dataset.window_from_source_refs(case.public.pond_id, start, end, [continuous_ref, foreign.source_ref()])

    def test_source_subset_and_superset_fail_exact_binding(self) -> None:
        case, evidence = self._evidence()
        subset = evidence.to_dict()
        subset["source_rows"] = subset["source_rows"][:-1]
        self._bind_mutated_sources(subset)
        subset_result = self.evaluator.evaluate(case, subset)
        self.assertFalse(subset_result.checks["exact_source_set"])

        superset = evidence.to_dict()
        superset["source_rows"] = [*superset["source_rows"], copy.deepcopy(superset["source_rows"][0])]
        self._bind_mutated_sources(superset)
        superset_result = self.evaluator.evaluate(case, superset)
        self.assertFalse(superset_result.checks["exact_source_set"])

    def test_evidence_id_mutation_fails_after_evidence_rehash(self) -> None:
        case, evidence = self._evidence()
        mutated = evidence.to_dict()
        mutated["evidence_id"] = "oe_mutated_but_hash_consistent"
        mutated["evidence_hash"] = compute_evidence_hash(mutated)
        result = self.evaluator.evaluate(case, mutated)
        self.assertTrue(result.checks["evidence_hash"])
        self.assertFalse(result.checks["evidence_id"])

    def test_qc_state_mutation_fails_after_evidence_rehash(self) -> None:
        case, evidence = self._evidence()
        mutated = evidence.to_dict()
        mutated["qc_state"] = copy.deepcopy(mutated["qc_state"])
        mutated["qc_state"]["anomaly_types"] = [*mutated["qc_state"]["anomaly_types"], "FAKE_QC"]
        mutated["evidence_hash"] = compute_evidence_hash(mutated)
        result = self.evaluator.evaluate(case, mutated)
        self.assertTrue(result.checks["evidence_hash"])
        self.assertFalse(result.checks["full_qc_state"])

    def test_tool_argument_mutation_is_rejected(self) -> None:
        case, evidence = self._evidence()
        mutated = evidence.to_dict()
        mutated["tool_args"] = {"min_valid": 1}
        result = self.evaluator.evaluate(case, mutated)
        self.assertFalse(result.checks["tool_args"])
        self.assertFalse(result.checks["independent_args"])

    def test_independent_evaluator_passes_every_real_case(self) -> None:
        for index in range(len(self.benchmark.cases)):
            case, evidence = self._evidence(index)
            result = self.evaluator.evaluate(case, evidence.to_dict())
            self.assertTrue(result.passed, (case.hidden.ground_truth_target, result.errors))

    def test_expected_state_matches_evidence_state(self) -> None:
        for index in range(len(self.benchmark.cases)):
            case, evidence = self._evidence(index)
            self.assertEqual(case.hidden.expected_observation_state, evidence.qc_state["observation_state"])


if __name__ == "__main__":
    unittest.main()
