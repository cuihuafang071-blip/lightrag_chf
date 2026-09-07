"""Offline supplementary verification of existing evidence; no experiment edits/API.

Run from the repository root with .venv/bin/python <this path>.
Writes only beside this script. Does not rerun models or calculate new performance.
"""
from __future__ import annotations

import csv
import hashlib
import io
import json
import platform
import subprocess
import sys
import unittest
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from aquareason.benchmark import Stage3BenchmarkBuilder
from aquareason.data import FWIDataset, FROZEN_CONTINUOUS_FILE_HASHES, FROZEN_SUPPORT_FILE_HASHES
from aquareason.evaluator import IndependentEvaluator
from aquareason.evidence import build_observation_evidence
from aquareason.run_stage3_validation import _tool_for_task, validate
from aquareason.tools import ANOMALY_TOOL_NAME, SENSOR_TOOL_NAME, anomaly_tool, sensor_suspect_tool, run_tool
from aquareason import run_stage8_final_statistics as s8

MODULES = ["tests.aquareason." + name for name in (
    "data_and_tools_tests", "evidence_benchmark_evaluator_tests", "stage3_pipeline_tests")]
DATA = ROOT / "inputs/aquareason_stage2_fwi/Data-Campaign-Data"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_json(name, value):
    (OUT / name).write_text(json.dumps(value, ensure_ascii=False, indent=2, sort_keys=True) + "\n")


def write_csv(name, rows):
    with (OUT / name).open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def protected_identity():
    paths = sorted(set(
        list((ROOT / "aquareason").glob("*.py"))
        + list((ROOT / "tests/aquareason").glob("*.py"))
        + list((ROOT / "results_v3/aquareason").glob("*.json"))
        + [DATA / p for p in {**FROZEN_CONTINUOUS_FILE_HASHES, **FROZEN_SUPPORT_FILE_HASHES}]
    ))
    return {"stage8": s8._immutable_identity(),
            "sources": {str(p.relative_to(ROOT)): sha(p) for p in paths}}


class RecordingResult(unittest.TextTestResult):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.records = []

    def addSuccess(self, test):
        super().addSuccess(test)
        self.records.append({"test_id": test.id(), "status": "PASS"})

    def addFailure(self, test, err):
        super().addFailure(test, err)
        self.records.append({"test_id": test.id(), "status": "FAIL"})

    def addError(self, test, err):
        super().addError(test, err)
        self.records.append({"test_id": test.id(), "status": "ERROR"})

    def addSkip(self, test, reason):
        super().addSkip(test, reason)
        self.records.append({"test_id": test.id(), "status": "SKIP"})


def main():
    before = protected_identity()
    suite = unittest.defaultTestLoader.loadTestsFromNames(MODULES)
    stream = io.StringIO()
    tests = unittest.TextTestRunner(stream=stream, verbosity=2, resultclass=RecordingResult).run(suite)
    (OUT / "stage3_tests.log").write_text(stream.getvalue())
    write_csv("stage3_test_inventory.csv", sorted(tests.records, key=lambda r: r["test_id"]))
    current = validate(DATA)
    write_json("stage3_current_summary.json", current)
    historical_path = ROOT / "results_v3/aquareason/aquareason_stage3_validation_summary_v1.json"
    historical = json.loads(historical_path.read_text())

    dataset = FWIDataset.load(DATA)
    benchmark = Stage3BenchmarkBuilder(dataset).build()
    evaluator = IndependentEvaluator(dataset)
    cases, full = [], []
    for case in benchmark.cases:
        window = benchmark.windows[case.public.case_id]
        tool_name = _tool_for_task(case.public.task_type)
        primary = run_tool(tool_name, window, case.public.variable)
        anomaly = primary if tool_name == ANOMALY_TOOL_NAME else anomaly_tool(window, case.public.variable)
        sensor = primary if tool_name == SENSOR_TOOL_NAME else sensor_suspect_tool(window, case.public.variable)
        evidence = build_observation_evidence(window, case.public.variable, case.public.window_id, primary, anomaly, sensor).to_dict()
        evaluation = evaluator.evaluate(case, evidence)
        refs_roundtrip = all(dataset.resolve_source_ref(ref).source_ref() == ref for ref in evidence["source_rows"])
        cases.append({"case_id": case.public.case_id, "task_type": case.public.task_type,
                      "observation_state": evidence["qc_state"]["observation_state"],
                      "source_ref_count": len(evidence["source_rows"]),
                      "source_ref_roundtrip": refs_roundtrip, **evaluation.checks,
                      "passed": evaluation.passed})
        full.append({"case_id": case.public.case_id, "evidence": evidence, "evaluation": evaluation.to_dict()})
    write_csv("stage3_case_checks.csv", cases)
    write_json("stage3_evidence_and_checks.json", full)

    # Reuse the frozen execution binding and selected-attempt validation.
    # Only replay deterministic traces; do not invoke the statistics main() or providers.
    verified = s8.verify_execution_protocol_manifest(
        ROOT, artifact_dir=s8.BENCHMARK_DIR, dataset_root=DATA,
        manifest_path=s8.PROTOCOL_MANIFEST)
    runs, execution = s8._load_and_validate_runs(verified)
    public = {str(r["public"]["formal_case_id"]): r for r in verified.benchmark.public_cases}
    traces = []
    for repeat in (1, 2, 3):
        for baseline in ("B2", "B3", "B4"):
            for record in runs[repeat][baseline]:
                # Raises if canonical stored/replayed traces differ at any field.
                trace = s8._trace_for_record(public[record["formal_case_id"]], record, verified.dataset)
                traces.append({"repeat": repeat, "baseline": baseline,
                               "case_id": record["formal_case_id"],
                               "stored_trace_exact_match": True,
                               "has_tool_result": trace.tool_result is not None})
    write_csv("stage8_trace_checks.csv", traces)
    after = protected_identity()
    write_json("protected_input_identity.json", {"before": before, "after": after, "unchanged": before == after})

    mutation_names = {
        "test_hash_mutation_is_rejected", "test_source_row_mutation_is_rejected",
        "test_valid_but_out_of_window_source_row_is_rejected",
        "test_valid_support_row_from_another_pond_is_rejected",
        "test_source_subset_and_superset_fail_exact_binding",
        "test_evidence_id_mutation_fails_after_evidence_rehash",
        "test_qc_state_mutation_fails_after_evidence_rehash",
        "test_tool_argument_mutation_is_rejected"}
    mutation_tests = [r for r in tests.records if r["test_id"].split(".")[-1] in mutation_names]
    write_csv("mutation_test_inventory.csv", mutation_tests)
    groups = {
        "source-row trace": ["source_ref_roundtrip", "source_binding", "exact_source_set"],
        "source-hash": ["source_hash"],
        "evidence-hash": ["evidence_hash"],
        "tool recomputation": ["tool_name", "tool_version", "tool_args", "independent_args", "independent_tool_status", "tool_output_consistency", "sealed_temporal_result"],
        "QC reconstruction": ["full_qc_state", "derived_observation_state", "expected_observation_state"],
        "case-window binding": ["dataset_identity", "case_binding", "device_identity", "unit", "time_bounds", "evidence_id", "exact_source_set"],
    }
    matrix = [{"dimension": name, "passed": sum(all(r[k] for k in checks) for r in cases),
               "denominator": len(cases), "unit": "fixed Stage3 internal case",
               "evidence_file": "stage3_case_checks.csv", "checks": ";".join(checks)}
              for name, checks in groups.items()]
    matrix.append({"dimension": "mutation detection", "passed": sum(r["status"] == "PASS" for r in mutation_tests),
                   "denominator": len(mutation_tests), "unit": "existing test method (not mutation instances)",
                   "evidence_file": "mutation_test_inventory.csv", "checks": "8 methods; subset/superset are 2 paths in 1 method; hidden leakage separate"})
    write_csv("supplementary_verification_matrix.csv", matrix)
    gate = (tests.wasSuccessful() and tests.testsRun == 49 and len(tests.records) == 49 and not tests.skipped
            and current["validation"]["cases_passed"] == 8
            and current["determinism_passed"] and current["case_identity_determinism_passed"]
            and all(r["passed"] and r["source_ref_roundtrip"] for r in cases)
            and len(mutation_tests) == 8 and all(r["status"] == "PASS" for r in mutation_tests)
            and len(traces) == 288 and before == after and current == historical
            and (OUT / "stage3_current_summary.json").read_bytes() == historical_path.read_bytes())
    result = {
        "artifact": "S1_OBSERVATION_EVIDENCE_FORMAL_VERIFICATION_V1",
        "verification_kind": "bounded executable contract verification, not mathematical proof",
        "date_utc": datetime.now(timezone.utc).isoformat(), "python": platform.python_version(),
        "git_head": subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip(),
        "api_calls": 0, "new_performance_experiments": 0,
        "stage3_tests_run": tests.testsRun, "stage3_tests_passed": sum(r["status"] == "PASS" for r in tests.records),
        "stage3_test_classes": dict(Counter(r["test_id"].rsplit(".", 1)[0] for r in tests.records)),
        "stage3_historical_summary_sha256": sha(historical_path),
        "stage3_historical_summary_semantic_exact_match": current == historical,
        "stage3_historical_summary_byte_exact_match": (OUT / "stage3_current_summary.json").read_bytes() == historical_path.read_bytes(),
        "stage3_historical_report_40_roster_available": False,
        "stage3_case_count": len(cases), "mutation_test_methods": len(mutation_tests),
        "stage8_existing_execution": execution,
        "stage8_traces_exact_matched": len(traces),
        "stage8_trace_denominator": "32 fixed cases x 3 tool-bearing baselines x 3 repeats = 288 records, not independent cases",
        "stage8_unique_formal_cases": len({r["case_id"] for r in traces}),
        "protected_inputs_unchanged": before == after,
        "verification_gate": "PASS" if gate else "FAIL",
        "independent_review": "SEPARATE_ARTIFACT_REQUIRED",
    }
    write_json("verification_summary.json", result)
    files = sorted(p for p in OUT.iterdir() if p.is_file() and p.name not in {
        "artifact_manifest.json", "independent_review.md", "closure.md"})
    write_json("artifact_manifest.json", {p.name: sha(p) for p in files})
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if gate else 1


if __name__ == "__main__":
    raise SystemExit(main())
