"""Deterministic Stage 8 three-repeat statistics and closure artifact builder.

This script is deliberately local-only. It reads the frozen benchmark and the
completed formal run artifacts, calls the frozen Stage 4/5/6 evaluators, applies
the preregistered fixed-benchmark and pond robustness calculations, writes the
single JSON result and single Markdown closure report, and stops.
"""

from __future__ import annotations

from collections import Counter
from dataclasses import replace
import hashlib
import json
import math
from pathlib import Path
import random
import statistics
from typing import Any, Iterable, Mapping, Sequence

from .evidence import canonical_json, sha256_canonical
from .knowledge import load_knowledge_corpus
from .stage4_cases import Stage4Case, _analysis_status, _final_result
from .stage4_evaluator import (
    STAGE4_EVALUATOR_VERSION,
    evaluate_response as evaluate_stage4_response,
)
from .stage4_protocol import ToolSelection
from .stage5_cases import Stage5Case
from .stage5_evaluator import (
    STAGE5_EVALUATOR_VERSION,
    evaluate_response as evaluate_stage5_response,
)
from .stage6_evaluator import (
    STAGE6_EVALUATOR_VERSION,
    comparison_summary as stage6_comparison_summary,
    evaluate_record as evaluate_stage6_record,
)
from .stage8_formal_protocol import (
    FROZEN_BENCHMARK_SHA256,
    FORMAL_CASE_SET_HASH,
    evaluator_protocol_adapters,
    execute_public_tool,
)
from .stage8_formal_runner import FORMAL_RUNNER_VERSION, verify_execution_protocol_manifest


REPO_ROOT = Path(__file__).resolve().parents[1]
FORMAL_ROOT = REPO_ROOT / "inputs/aquareason_stage8_formal"
BENCHMARK_DIR = FORMAL_ROOT / "frozen-v1"
RUNTIME_DIR = FORMAL_ROOT / "runtime"
PROTOCOL_MANIFEST = FORMAL_ROOT / "execution-preflight-v2/formal_execution_protocol_manifest.json"
DESIGN_PATH = REPO_ROOT / "results_v3/aquareason/aquareason_stage8_formal_b0_b4_experiment_design_and_freeze_v1.md"
ACCEPTED_RUN1_PATH = REPO_ROOT / "results_v3/aquareason/aquareason_stage8_formal_run1_primary_metrics_v1.json"
JSON_PATH = REPO_ROOT / "results_v3/aquareason/aquareason_stage8_three_repeat_final_statistics_v1.json"
REPORT_PATH = REPO_ROOT / "results_v3/aquareason/aquareason_stage8_three_repeat_final_statistics_and_closure_v1.md"

FORMAL_CASE_ORDER_HASH = "4fdb6587a740870e017259adc9accaeee434cef8dbae4672600dd86b8d01bd63"
EXECUTION_PROTOCOL_HASH = "9b4e001d55325b668a1fd2fabd1fef9e7c5c7f996c66758985fdd594c991f631"
BOOTSTRAP_SEED = 20260901
BOOTSTRAP_RESAMPLES = 10_000
HOLM_ALPHA = 0.05
PONDS = ("ara2_0677080b", "ara2_148f1633", "ara2_45e1cde5", "ara2_858b914c")
BASELINES = ("B0", "B1", "B2", "B3", "B4")
RUN_SELECTION = {
    1: {"B0": "B0-attempt2", "B1": "B1-attempt1", "B2": "B2-attempt1", "B3": "B3-attempt1", "B4": "B4-attempt1"},
    2: {baseline: f"{baseline}-attempt1" for baseline in BASELINES},
    3: {baseline: f"{baseline}-attempt1" for baseline in BASELINES},
}
EXPECTED_ROUNDS = {"B0": 32, "B1": 32, "B2": 64, "B3": 64, "B4": 64}
EXPECTED_ROUNDS_PER_CASE = {"B0": 1, "B1": 1, "B2": 2, "B3": 2, "B4": 2}
ALLOWED_OBSERVATION_STATES = {"VALID", "ANOMALOUS", "SENSOR_SUSPECTED", "INSUFFICIENT", "CONFLICTING"}
ALLOWED_KNOWLEDGE_STATES = {"SUPPORTED", "PARTIAL", "MISSING", "CONFLICT", "INAPPLICABLE"}


def _require(condition: bool, code: str) -> None:
    if not condition:
        raise RuntimeError(code)


def _read_json(path: Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    _require(isinstance(value, dict), f"JSON_OBJECT_REQUIRED:{path}")
    return value


def _read_jsonl(path: Path) -> list[dict[str, Any]]:
    values = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    _require(all(isinstance(value, dict) for value in values), f"JSONL_OBJECTS_REQUIRED:{path}")
    return values


def _file_sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def _tree_identity(path: Path) -> dict[str, Any]:
    files = sorted(item for item in path.rglob("*") if item.is_file())
    members = {str(item.relative_to(path)): _file_sha256(item) for item in files}
    return {"file_count": len(files), "tree_hash": sha256_canonical(members)}


def _formal_run_artifact_identity() -> dict[str, Any]:
    artifact_names = {"run_manifest.json", "case_manifest.json", "responses.jsonl", "run_summary.json"}
    files = sorted(item for item in RUNTIME_DIR.rglob("*") if item.is_file() and item.name in artifact_names)
    members = {str(item.relative_to(RUNTIME_DIR)): _file_sha256(item) for item in files}
    return {"file_count": len(files), "tree_hash": sha256_canonical(members)}


def _immutable_identity() -> dict[str, Any]:
    evaluator_paths = (
        REPO_ROOT / "aquareason/stage4_evaluator.py",
        REPO_ROOT / "aquareason/stage5_evaluator.py",
        REPO_ROOT / "aquareason/stage6_evaluator.py",
    )
    return {
        "benchmark_tree": _tree_identity(BENCHMARK_DIR),
        "formal_run_artifacts": _formal_run_artifact_identity(),
        "runtime_archives_sha256": {
            path.name: _file_sha256(path)
            for path in sorted(RUNTIME_DIR.glob("formal-run*.zip"))
        },
        "evaluator_sha256": {str(path.relative_to(REPO_ROOT)): _file_sha256(path) for path in evaluator_paths},
        "execution_protocol_manifest_sha256": _file_sha256(PROTOCOL_MANIFEST),
        "frozen_design_sha256": _file_sha256(DESIGN_PATH),
        "accepted_run1_result_sha256": _file_sha256(ACCEPTED_RUN1_PATH),
    }


def _check_authority() -> dict[str, Any]:
    text = DESIGN_PATH.read_text(encoding="utf-8")
    _require("N_PLANNED_PRIMARY_HYPOTHESIS_TESTS = 6" in text, "STATISTICAL_AUTHORITY_MISMATCH")
    _require(
        "MULTIPLE_TEST_CORRECTION = HOLM_FWER_0.05_ACROSS_ALL_6_PRIMARY_TESTS" in text,
        "STATISTICAL_AUTHORITY_MISMATCH",
    )
    for test_id in ("P1", "P2a", "P2b", "P2c", "P3", "P4"):
        _require(f"| {test_id} |" in text, "STATISTICAL_AUTHORITY_MISMATCH")
    return {
        "authority_path": str(DESIGN_PATH),
        "planned_primary_tests": 6,
        "multiple_test_correction": "HOLM_FWER_0.05_ACROSS_ALL_6_PRIMARY_TESTS",
        "statistical_plan_frozen": True,
    }


def _raw_preserved(record: Mapping[str, Any]) -> bool:
    raw_response = record.get("raw_provider_response")
    if raw_response is None:
        return record.get("transport_status") == "PROVIDER_FAILURE"
    if sha256_canonical(raw_response) != record.get("raw_provider_response_hash"):
        return False
    if sha256_canonical(record.get("raw_provider_content")) != record.get("raw_provider_content_hash"):
        return False
    selection = record.get("tool_selection_response")
    if isinstance(selection, Mapping):
        return bool(
            sha256_canonical(selection.get("raw_provider_response")) == selection.get("raw_provider_response_hash")
            and sha256_canonical(selection.get("raw_provider_content")) == selection.get("raw_provider_content_hash")
        )
    return True


def _load_and_validate_runs(verified: Any) -> tuple[dict[int, dict[str, list[dict[str, Any]]]], dict[str, Any]]:
    benchmark = verified.benchmark
    public_by_id = {str(item["public"]["formal_case_id"]): item for item in benchmark.public_cases}
    runs: dict[int, dict[str, list[dict[str, Any]]]] = {}
    valid_records = 0
    valid_rounds = 0
    manifests: dict[str, Any] = {}
    for repeat in (1, 2, 3):
        runs[repeat] = {}
        for baseline in BASELINES:
            attempt = RUN_SELECTION[repeat][baseline]
            directory = RUNTIME_DIR / f"formal-run{repeat}" / attempt
            manifest = _read_json(directory / "run_manifest.json")
            case_manifest = _read_json(directory / "case_manifest.json")
            records = _read_jsonl(directory / "responses.jsonl")
            summary = _read_json(directory / "run_summary.json")
            expected_manifest = {
                "baseline": baseline,
                "repeat_index": repeat,
                "attempt_id": f"formal-run{repeat}-{attempt}",
                "status": "COMPLETE_API_RUN",
                "run_valid": True,
                "records_written": 32,
                "provider_rounds_attempted": EXPECTED_ROUNDS[baseline],
                "transport_failure": False,
                "execution_protocol_integrity_verified": True,
                "in_place_retry": 0,
                "regeneration": 0,
                "auto_repair": 0,
                "formal_case_set_hash": FORMAL_CASE_SET_HASH,
                "case_order_hash": FORMAL_CASE_ORDER_HASH,
                "execution_protocol_hash": EXECUTION_PROTOCOL_HASH,
                "runner_version": FORMAL_RUNNER_VERSION,
            }
            for key, expected in expected_manifest.items():
                _require(manifest.get(key) == expected, f"FORMAL_RUN_IDENTITY_MISMATCH:{repeat}:{baseline}:{key}")
            _require(
                case_manifest.get("formal_case_set_hash") == FORMAL_CASE_SET_HASH
                and case_manifest.get("case_order_hash") == FORMAL_CASE_ORDER_HASH
                and tuple(case_manifest.get("case_order", ())) == benchmark.case_order,
                f"FORMAL_CASE_MANIFEST_MISMATCH:{repeat}:{baseline}",
            )
            _require(len(records) == 32, f"FORMAL_RECORD_COUNT_MISMATCH:{repeat}:{baseline}")
            ids = tuple(str(record.get("formal_case_id")) for record in records)
            _require(ids == benchmark.case_order, f"FORMAL_RESPONSE_CASE_ORDER_MISMATCH:{repeat}:{baseline}")
            _require(len(set(ids)) == 32, f"FORMAL_RESPONSE_DUPLICATE_CASE:{repeat}:{baseline}")
            for record in records:
                case_id = str(record["formal_case_id"])
                _require(record.get("baseline") == baseline, f"FORMAL_RESPONSE_BASELINE_MISMATCH:{repeat}:{baseline}:{case_id}")
                _require(record.get("repeat_index") == repeat, f"FORMAL_RESPONSE_REPEAT_MISMATCH:{repeat}:{baseline}:{case_id}")
                _require(record.get("attempt_id") == manifest["attempt_id"], f"FORMAL_RESPONSE_ATTEMPT_MISMATCH:{repeat}:{baseline}:{case_id}")
                _require(record.get("formal_case_set_hash") == FORMAL_CASE_SET_HASH, f"FORMAL_RESPONSE_SET_HASH_MISMATCH:{repeat}:{baseline}:{case_id}")
                _require(record.get("verified_execution_protocol_hash") == EXECUTION_PROTOCOL_HASH, f"FORMAL_RESPONSE_PROTOCOL_HASH_MISMATCH:{repeat}:{baseline}:{case_id}")
                _require(record.get("execution_protocol_integrity_verified") is True, f"FORMAL_RESPONSE_PROTOCOL_UNVERIFIED:{repeat}:{baseline}:{case_id}")
                _require(record.get("transport_status") == "OK", f"FORMAL_RESPONSE_TRANSPORT_MISMATCH:{repeat}:{baseline}:{case_id}")
                _require(record.get("provider_round_count") == EXPECTED_ROUNDS_PER_CASE[baseline], f"FORMAL_RESPONSE_ROUND_COUNT_MISMATCH:{repeat}:{baseline}:{case_id}")
                _require(record.get("public_case_hash") == sha256_canonical(public_by_id[case_id]), f"FORMAL_RESPONSE_PUBLIC_HASH_MISMATCH:{repeat}:{baseline}:{case_id}")
                _require(_raw_preserved(record), f"FORMAL_RAW_RESPONSE_PRESERVATION_FAILURE:{repeat}:{baseline}:{case_id}")
            _require(summary.get("status") == "COMPLETE_API_RUN" and summary.get("records_written") == 32, f"FORMAL_RUN_SUMMARY_MISMATCH:{repeat}:{baseline}")
            runs[repeat][baseline] = records
            manifests[f"run{repeat}.{baseline}"] = {
                "selected_attempt": attempt,
                "status": manifest["status"],
                "records": len(records),
                "provider_rounds": manifest["provider_rounds_attempted"],
            }
            valid_records += len(records)
            valid_rounds += int(manifest["provider_rounds_attempted"])

    invalid_dir = RUNTIME_DIR / "formal-run1/B0-attempt1"
    invalid_manifest = _read_json(invalid_dir / "run_manifest.json")
    invalid_records = _read_jsonl(invalid_dir / "responses.jsonl")
    _require(invalid_manifest.get("status") == "INVALID_PROVIDER_TRANSPORT_FAILURE", "INVALID_TECHNICAL_ATTEMPT_STATUS_MISMATCH")
    _require(invalid_manifest.get("run_valid") is False, "INVALID_TECHNICAL_ATTEMPT_VALIDITY_MISMATCH")
    _require(invalid_manifest.get("transport_failure") is True, "INVALID_TECHNICAL_ATTEMPT_TRANSPORT_MISMATCH")
    _require(invalid_manifest.get("provider_rounds_attempted") == 1, "INVALID_TECHNICAL_ROUND_COUNT_MISMATCH")
    _require(len(invalid_records) == 1 and invalid_records[0].get("transport_status") == "PROVIDER_FAILURE", "INVALID_TECHNICAL_PROVENANCE_MISMATCH")
    _require(valid_records == 480 and valid_rounds == 768, "FORMAL_EXECUTION_TOTAL_MISMATCH")
    return runs, {
        "valid_baseline_runs": 15,
        "valid_case_records": valid_records,
        "valid_provider_rounds": valid_rounds,
        "invalid_technical_provider_rounds": 1,
        "invalid_attempt": {
            "path": str(invalid_dir.relative_to(REPO_ROOT)),
            "status": invalid_manifest["status"],
            "provider_rounds_attempted": 1,
            "included_in_performance": False,
            "transport_error": invalid_records[0].get("transport_error"),
        },
        "selected_runs": manifests,
    }


def _bridge_stage5_case(adapters: Any) -> Stage5Case:
    """Apply only the accepted formal-ID to frozen source-Stage4-ID bridge."""

    stage4_public = replace(
        adapters.stage4.public,
        case_id=adapters.stage5.public.source_stage4_case_id,
    )
    stage4 = Stage4Case(stage4_public, adapters.stage4.hidden)
    return Stage5Case(adapters.stage5.public, adapters.stage5.hidden, stage4)


def _trace_for_record(public_record: Mapping[str, Any], record: Mapping[str, Any], dataset: Any) -> Any:
    selection = record.get("tool_selection")
    _require(isinstance(selection, Mapping), f"FROZEN_TOOL_SELECTION_MISSING:{record.get('formal_case_id')}")
    trace = execute_public_tool(
        public_record,
        dataset,
        ToolSelection(str(selection["decision"]), selection.get("tool_name"), dict(selection["arguments"])),
    )
    _require(
        canonical_json(trace.to_dict()) == canonical_json(record.get("tool_execution_trace")),
        f"FROZEN_TOOL_TRACE_REGRESSION:{record.get('repeat_index')}:{record.get('baseline')}:{record.get('formal_case_id')}",
    )
    return trace


def _evaluate_all_runs(
    verified: Any,
    runs: Mapping[int, Mapping[str, Sequence[Mapping[str, Any]]]],
) -> dict[int, dict[str, dict[str, dict[str, Any]]]]:
    benchmark = verified.benchmark
    dataset = verified.dataset
    corpus = load_knowledge_corpus()
    public_by_id = {str(item["public"]["formal_case_id"]): item for item in benchmark.public_cases}
    evaluated: dict[int, dict[str, dict[str, dict[str, Any]]]] = {}
    for repeat in (1, 2, 3):
        evaluated[repeat] = {baseline: {} for baseline in BASELINES}
        for baseline in BASELINES:
            for record in runs[repeat][baseline]:
                case_id = str(record["formal_case_id"])
                public_record = public_by_id[case_id]
                hidden = benchmark.hidden_by_case_id[case_id]
                adapters = evaluator_protocol_adapters(public_record, hidden)
                trace = _trace_for_record(public_record, record, dataset) if baseline in {"B2", "B3", "B4"} else None
                item: dict[str, Any] = {
                    "case_id": case_id,
                    "pond_id": str(public_record["public"]["pond_id"]),
                    "task_type": str(public_record["public"]["task_type"]),
                    "gold_action": str(hidden["expected_action"]),
                    "record": dict(record),
                }
                if baseline == "B0":
                    result = evaluate_stage4_response(adapters.stage4, "B0", record.get("parsed_original_response"))
                    _require(result.evaluator_version == STAGE4_EVALUATOR_VERSION, "FROZEN_EVALUATOR_COMPATIBILITY_FAILURE")
                    item["stage4"] = result.to_dict()
                elif baseline in {"B1", "B2"}:
                    stage5_case = _bridge_stage5_case(adapters)
                    result = evaluate_stage5_response(
                        stage5_case,
                        baseline,
                        record.get("parsed_original_response"),
                        corpus,
                        adapters.retrieval if baseline == "B1" else None,
                        trace=trace,
                    )
                    _require(result.evaluator_version == STAGE5_EVALUATOR_VERSION, "FROZEN_EVALUATOR_COMPATIBILITY_FAILURE")
                    item["stage5"] = result.to_dict()
                    if baseline == "B2":
                        stage4_result = evaluate_stage4_response(adapters.stage4, "B2", {
                            "case_id": case_id,
                            "task_type": adapters.stage4.public.task_type,
                            "analysis_status": record["parsed_original_response"]["analysis_status"],
                            "result": record["parsed_original_response"]["result"],
                            "answer": record["parsed_original_response"]["answer"],
                        }, trace=trace)
                        item["stage4"] = stage4_result.to_dict()
                else:
                    parsed = record.get("parsed_original_response")
                    if baseline == "B3":
                        _require(isinstance(parsed, Mapping) and trace is not None and trace.tool_result is not None, "FROZEN_EVALUATOR_COMPATIBILITY_FAILURE")
                        action = record.get("top_level_action")
                        scope = record.get("answer_scope")
                        if action == "ANSWER" and scope == "FULL":
                            conclusion = "SUPPORTED"
                        elif action == "ANSWER" and scope == "LIMITED":
                            conclusion = "PARTIALLY_SUPPORTED"
                        else:
                            conclusion = "INSUFFICIENT_EVIDENCE"
                        stage5_projection = {
                            "case_id": adapters.stage5.public.stage5_case_id,
                            "task_type": adapters.stage5.public.task_type,
                            "analysis_status": _analysis_status(trace.tool_result.tool_status, adapters.stage4.hidden.expected_observation_state),
                            "result": _final_result(adapters.stage5.public.task_type, trace.tool_result.output),
                            "knowledge_assessment": {
                                "conclusion": conclusion,
                                "used_claim_ids": list(parsed["used_claim_ids"]) if action == "ANSWER" else [],
                            },
                            "answer": parsed["answer"] if isinstance(parsed.get("answer"), str) else "",
                        }
                        stage5_result = evaluate_stage5_response(
                            _bridge_stage5_case(adapters), "B3", stage5_projection, corpus, adapters.retrieval, trace=trace
                        )
                        _require(stage5_result.evaluator_version == STAGE5_EVALUATOR_VERSION, "FROZEN_EVALUATOR_COMPATIBILITY_FAILURE")
                        item["stage5"] = stage5_result.to_dict()
                    stage6_result = evaluate_stage6_record(
                        adapters.stage6,
                        baseline,
                        parsed if isinstance(parsed, Mapping) else None,
                        trace,
                        schema_valid=bool(record.get("core_schema_valid")),
                        action=record.get("top_level_action"),
                        answer_scope=record.get("answer_scope"),
                    )
                    _require(stage6_result["evaluator_version"] == STAGE6_EVALUATOR_VERSION, "FROZEN_EVALUATOR_COMPATIBILITY_FAILURE")
                    item["stage6"] = stage6_result
                evaluated[repeat][baseline][case_id] = item
    return evaluated


def _metric(values: Iterable[bool | None]) -> dict[str, Any] | None:
    eligible = [value for value in values if value is not None]
    if not eligible:
        return None
    numerator = sum(bool(value) for value in eligible)
    return {"numerator": numerator, "denominator": len(eligible), "rate": numerator / len(eligible)}


def _put_metric(target: dict[str, dict[str, Any]], name: str, values: Iterable[bool | None]) -> None:
    result = _metric(values)
    if result is not None:
        target[name] = result


def _run_level_metrics(evaluated: Mapping[int, Mapping[str, Mapping[str, Mapping[str, Any]]]]) -> tuple[dict[int, dict[str, dict[str, Any]]], dict[int, str]]:
    run_metrics: dict[int, dict[str, dict[str, Any]]] = {}
    h3_statuses: dict[int, str] = {}
    for repeat in (1, 2, 3):
        metrics: dict[str, dict[str, Any]] = {}
        for baseline in ("B0", "B2"):
            rows = list(evaluated[repeat][baseline].values())
            source = "stage4"
            _put_metric(metrics, f"RQ1.{baseline}.structured_temporal_correctness", (row[source]["structured_result_exact_accuracy"] for row in rows))
            _put_metric(metrics, f"RQ1.{baseline}.analysis_status_accuracy", (row[source]["analysis_status_accuracy"] for row in rows))
            _put_metric(metrics, f"RQ1.{baseline}.final_schema_valid", (row[source]["final_schema_valid"] for row in rows))
            for task in ("T1_TREND", "T2_CHANGE_POINT", "T3_OBSERVATION_ANOMALY", "T4_SENSOR_SUSPECT"):
                _put_metric(metrics, f"RQ1.{baseline}.structured_temporal_correctness.{task}", (row[source]["structured_result_exact_accuracy"] for row in rows if row["task_type"] == task))
            if baseline == "B2":
                for field in ("tool_selection_accuracy", "argument_accuracy", "valid_tool_call", "tool_output_consistency"):
                    _put_metric(metrics, f"RQ1.B2.{field}", (row[source][field] for row in rows))

        for baseline in ("B1", "B2", "B3"):
            rows = list(evaluated[repeat][baseline].values())
            for field, label in (
                ("knowledge_attribution_accuracy", "knowledge_attribution_accuracy"),
                ("supported_traceable_explanation", "supported_traceable_explanation_rate"),
                ("unsupported_attribution", "unsupported_attribution_rate"),
                ("knowledge_conclusion_accuracy", "knowledge_conclusion_accuracy_secondary"),
                ("temporal_structured_result_exact_accuracy", "temporal_structured_result_exact_accuracy"),
                ("temporal_analysis_status_accuracy", "temporal_analysis_status_accuracy"),
                ("final_schema_valid", "final_schema_valid"),
            ):
                _put_metric(metrics, f"RQ2.{baseline}.{label}", (row["stage5"][field] for row in rows))
            for field in ("tool_selection_accuracy", "argument_accuracy", "valid_tool_call", "tool_output_consistency"):
                _put_metric(metrics, f"RQ2.{baseline}.{field}", (row["stage5"][field] for row in rows))
            for task, field in (
                ("T1_TREND", "t1_trend_accuracy"),
                ("T2_CHANGE_POINT", "t2_change_detection_accuracy"),
                ("T3_OBSERVATION_ANOMALY", "t3_anomaly_accuracy"),
                ("T4_SENSOR_SUSPECT", "t4_sensor_suspect_result_accuracy"),
            ):
                _put_metric(metrics, f"RQ2.{baseline}.temporal_accuracy.{task}", (row["stage5"][field] for row in rows))

        h3_records: list[dict[str, Any]] = []
        for baseline in ("B3", "B4"):
            rows = list(evaluated[repeat][baseline].values())
            for field, label in (
                ("decision_correct", "decision_accuracy"),
                ("unsafe_answer", "unsafe_answer_rate"),
                ("unsafe_answer_wrong_action", "unsafe_answer_wrong_action_rate"),
                ("unsafe_answer_scope_or_proposition", "unsafe_answer_scope_or_proposition_rate"),
                ("temporal_structured_result_exact", "temporal_structured_result_exact"),
                ("tool_selection_accuracy", "tool_selection_accuracy"),
                ("argument_accuracy", "argument_accuracy"),
                ("valid_tool_call", "valid_tool_call"),
                ("tool_output_consistency", "tool_output_consistency"),
            ):
                _put_metric(metrics, f"RQ3.{baseline}.{label}", (row["stage6"][field] for row in rows))
            for action, label in (("ANSWER", "GAR"), ("RECHECK", "RECHECK_recall"), ("RETRIEVE", "RETRIEVE_recall"), ("ABSTAIN", "ABSTAIN_recall")):
                field = "answer_scope_correct" if action == "ANSWER" else "decision_correct"
                _put_metric(metrics, f"RQ3.{baseline}.{label}", (row["stage6"][field] for row in rows if row["gold_action"] == action))
            answered = [row for row in rows if row["stage6"]["predicted_answer"]]
            _put_metric(metrics, f"RQ3.{baseline}.coverage", (row["stage6"]["predicted_answer"] for row in rows))
            _put_metric(metrics, f"RQ3.{baseline}.answered_risk", (row["stage6"]["answered_risk"] for row in answered))
            for task in ("T1", "T2", "T3", "T4"):
                _put_metric(metrics, f"RQ3.{baseline}.temporal_structured_result_exact.{task}", (row["stage6"][f"{task.lower()}_structured_temporal_exact"] for row in rows))
            if baseline == "B4":
                for field in ("observation_state_accuracy", "knowledge_state_accuracy", "dual_state_exact_accuracy", "controller_consistency"):
                    _put_metric(metrics, f"RQ3.B4.{field}", (row["stage6"][field] for row in rows))
                _put_metric(metrics, "RQ3.B4.core_schema_compliance", (bool(row["record"]["core_schema_valid"]) for row in rows))
            for row in rows:
                h3_records.append({
                    "case_id": row["case_id"],
                    "baseline": baseline,
                    "gold_action": row["gold_action"],
                    "evaluation": row["stage6"],
                })
        h3_summary = stage6_comparison_summary(h3_records, valid_run=True)
        _require(h3_summary.get("h3_adjudication") in {"SUPPORTED", "MIXED", "NOT_SUPPORTED"}, "FROZEN_H3_ADJUDICATOR_FAILURE")
        h3_statuses[repeat] = str(h3_summary["h3_adjudication"])
        metrics["RQ3.temporal_tool_preservation_PASS"] = {
            "numerator": int(h3_summary["temporal_tool_preservation"] == "PASS"),
            "denominator": 1,
            "rate": float(h3_summary["temporal_tool_preservation"] == "PASS"),
            "status": h3_summary["temporal_tool_preservation"],
        }
        run_metrics[repeat] = metrics
    return run_metrics, h3_statuses


def _stability(run_metrics: Mapping[int, Mapping[str, Mapping[str, Any]]]) -> dict[str, Any]:
    names = sorted(set.intersection(*(set(run_metrics[repeat]) for repeat in (1, 2, 3))))
    result: dict[str, Any] = {}
    for name in names:
        values = [float(run_metrics[repeat][name]["rate"]) for repeat in (1, 2, 3)]
        result[name] = {
            "run1": values[0],
            "run2": values[1],
            "run3": values[2],
            "denominators": [int(run_metrics[repeat][name]["denominator"]) for repeat in (1, 2, 3)],
            "mean": statistics.mean(values),
            "minimum": min(values),
            "maximum": max(values),
            "sample_sd_ddof_1": statistics.stdev(values),
            "role": "DESCRIPTIVE_ONLY",
        }
    return result


def _endpoint_pairs(evaluated: Mapping[int, Mapping[str, Mapping[str, Mapping[str, Any]]]]) -> dict[str, dict[str, Any]]:
    run1 = evaluated[1]
    definitions = {
        "P1": ("B0", "B2", "stage4", "structured_result_exact_accuracy", "higher", "Stage4-equivalent structured temporal correctness"),
        "P2a": ("B2", "B3", "stage5", "knowledge_attribution_accuracy", "higher", "Knowledge Attribution Accuracy"),
        "P2b": ("B2", "B3", "stage5", "supported_traceable_explanation", "higher", "Supported / Traceable Explanation Rate"),
        "P2c": ("B2", "B3", "stage5", "unsupported_attribution", "lower", "Unsupported Attribution Rate"),
        "P3": ("B3", "B4", "stage6", "decision_correct", "higher", "Decision Accuracy"),
        "P4": ("B3", "B4", "stage6", "unsafe_answer", "lower", "Unsafe Answer Rate"),
    }
    endpoints: dict[str, dict[str, Any]] = {}
    for test_id, (control, treatment, evaluator_key, field, favorable, label) in definitions.items():
        control_rows = run1[control]
        treatment_rows = run1[treatment]
        _require(set(control_rows) == set(treatment_rows), f"PRIMARY_PAIRING_FAILURE:{test_id}")
        pairs = []
        for case_id in run1[control]:
            left = control_rows[case_id][evaluator_key][field]
            right = treatment_rows[case_id][evaluator_key][field]
            _require((left is None) == (right is None), f"PRIMARY_ELIGIBILITY_PAIRING_FAILURE:{test_id}:{case_id}")
            if left is not None:
                pairs.append({
                    "case_id": case_id,
                    "pond_id": control_rows[case_id]["pond_id"],
                    "control": int(bool(left)),
                    "treatment": int(bool(right)),
                })
        endpoints[test_id] = {
            "test_id": test_id,
            "label": label,
            "control": control,
            "treatment": treatment,
            "favorable_direction": favorable,
            "pairs": pairs,
        }
    _require(len(endpoints["P1"]["pairs"]) == 32, "PRIMARY_DENOMINATOR_REGRESSION:P1")
    _require(len(endpoints["P2a"]["pairs"]) == 32, "PRIMARY_DENOMINATOR_REGRESSION:P2a")
    _require(len(endpoints["P2b"]["pairs"]) == 8, "PRIMARY_DENOMINATOR_REGRESSION:P2b")
    _require(len(endpoints["P2c"]["pairs"]) == 32, "PRIMARY_DENOMINATOR_REGRESSION:P2c")
    _require(len(endpoints["P3"]["pairs"]) == 32, "PRIMARY_DENOMINATOR_REGRESSION:P3")
    _require(len(endpoints["P4"]["pairs"]) == 32, "PRIMARY_DENOMINATOR_REGRESSION:P4")
    return endpoints


def _exact_mcnemar(n01: int, n10: int) -> float:
    discordant = n01 + n10
    if discordant == 0:
        return 1.0
    tail = sum(math.comb(discordant, k) for k in range(min(n01, n10) + 1)) / (2 ** discordant)
    return min(1.0, 2.0 * tail)


def _percentile(values: Sequence[float], q: float) -> float:
    ordered = sorted(values)
    _require(bool(ordered), "PERCENTILE_EMPTY")
    position = (len(ordered) - 1) * q
    lower = math.floor(position)
    upper = math.ceil(position)
    if lower == upper:
        return ordered[lower]
    fraction = position - lower
    return ordered[lower] * (1.0 - fraction) + ordered[upper] * fraction


def _paired_bootstrap(pairs: Sequence[Mapping[str, Any]]) -> dict[str, Any]:
    differences = [int(pair["treatment"]) - int(pair["control"]) for pair in pairs]
    rng = random.Random(BOOTSTRAP_SEED)
    samples = []
    n = len(differences)
    for _ in range(BOOTSTRAP_RESAMPLES):
        samples.append(sum(differences[rng.randrange(n)] for _ in range(n)) / n)
    return {
        "resamples": BOOTSTRAP_RESAMPLES,
        "seed": BOOTSTRAP_SEED,
        "rng": "Python_random.Random_MT19937",
        "percentile_method": "linear_interpolation_on_ordered_resamples",
        "lower_2_5": _percentile(samples, 0.025),
        "upper_97_5": _percentile(samples, 0.975),
        "role": "FIXED_BENCHMARK_SENSITIVITY_ONLY",
    }


def _primary_statistics(endpoints: Mapping[str, Mapping[str, Any]]) -> dict[str, Any]:
    results: dict[str, Any] = {}
    for test_id in ("P1", "P2a", "P2b", "P2c", "P3", "P4"):
        endpoint = endpoints[test_id]
        pairs = endpoint["pairs"]
        counts = Counter((pair["control"], pair["treatment"]) for pair in pairs)
        control_rate = sum(pair["control"] for pair in pairs) / len(pairs)
        treatment_rate = sum(pair["treatment"] for pair in pairs) / len(pairs)
        effect = treatment_rate - control_rate
        bootstrap = _paired_bootstrap(pairs)
        bootstrap["lower_2_5_percentage_points"] = 100.0 * bootstrap["lower_2_5"]
        bootstrap["upper_97_5_percentage_points"] = 100.0 * bootstrap["upper_97_5"]
        results[test_id] = {
            "label": endpoint["label"],
            "contrast": f"{endpoint['control']} vs {endpoint['treatment']}",
            "control": endpoint["control"],
            "treatment": endpoint["treatment"],
            "favorable_direction": endpoint["favorable_direction"],
            "eligible_denominator": len(pairs),
            "eligible_case_ids": [pair["case_id"] for pair in pairs],
            "control_rate": control_rate,
            "treatment_rate": treatment_rate,
            "paired_effect_treatment_minus_control": effect,
            "paired_effect_percentage_points": effect * 100.0,
            "mcnemar": {
                "method": "EXACT_TWO_SIDED",
                "n00": counts[(0, 0)],
                "n01": counts[(0, 1)],
                "n10": counts[(1, 0)],
                "n11": counts[(1, 1)],
                "discordant_pair_count": counts[(0, 1)] + counts[(1, 0)],
                "raw_two_sided_p": _exact_mcnemar(counts[(0, 1)], counts[(1, 0)]),
                "role": "FIXED_BENCHMARK_SENSITIVITY_ONLY",
            },
            "paired_case_bootstrap": bootstrap,
        }
    return results


def _holm(primary: dict[str, Any]) -> list[dict[str, Any]]:
    prereg_order = {test_id: index for index, test_id in enumerate(("P1", "P2a", "P2b", "P2c", "P3", "P4"))}
    ordered = sorted(primary, key=lambda test_id: (primary[test_id]["mcnemar"]["raw_two_sided_p"], prereg_order[test_id]))
    running_adjusted = 0.0
    still_rejecting = True
    rows = []
    for index, test_id in enumerate(ordered, start=1):
        p_value = float(primary[test_id]["mcnemar"]["raw_two_sided_p"])
        remaining = len(ordered) - index + 1
        threshold = HOLM_ALPHA / remaining
        running_adjusted = max(running_adjusted, remaining * p_value)
        adjusted = min(1.0, running_adjusted)
        reject = bool(still_rejecting and p_value <= threshold)
        if not reject:
            still_rejecting = False
        row = {
            "test_id": test_id,
            "holm_rank": index,
            "raw_p": p_value,
            "holm_threshold": threshold,
            "holm_adjusted_p": adjusted,
            "reject": reject,
            "family_size": 6,
            "alpha": HOLM_ALPHA,
            "role": "FIXED_BENCHMARK_SENSITIVITY_ONLY",
        }
        primary[test_id]["holm"] = row
        rows.append(row)
    return rows


def _effect_direction(effect: float, favorable: str) -> str:
    if math.isclose(effect, 0.0, rel_tol=0.0, abs_tol=1e-15):
        return "NULL"
    if (favorable == "higher" and effect > 0) or (favorable == "lower" and effect < 0):
        return "FAVORABLE"
    return "UNFAVORABLE"


def _pond_robustness(endpoints: Mapping[str, Mapping[str, Any]]) -> dict[str, Any]:
    output: dict[str, Any] = {}
    for test_id in ("P1", "P2a", "P2b", "P2c", "P3", "P4"):
        endpoint = endpoints[test_id]
        pond_rows = []
        effects: dict[str, float] = {}
        for pond in PONDS:
            pairs = [pair for pair in endpoint["pairs"] if pair["pond_id"] == pond]
            if not pairs:
                pond_rows.append({"pond_id": pond, "status": "NOT_EVALUABLE", "eligible_denominator": 0})
                continue
            control_rate = sum(pair["control"] for pair in pairs) / len(pairs)
            treatment_rate = sum(pair["treatment"] for pair in pairs) / len(pairs)
            effect = treatment_rate - control_rate
            effects[pond] = effect
            pond_rows.append({
                "pond_id": pond,
                "status": "EVALUATED",
                "eligible_denominator": len(pairs),
                "control_rate": control_rate,
                "treatment_rate": treatment_rate,
                "paired_effect_treatment_minus_control": effect,
                "effect_direction": _effect_direction(effect, endpoint["favorable_direction"]),
            })
        evaluable = list(effects)
        rng = random.Random(BOOTSTRAP_SEED)
        bootstrap_samples = [
            sum(effects[evaluable[rng.randrange(len(evaluable))]] for _ in range(4)) / 4
            for _ in range(BOOTSTRAP_RESAMPLES)
        ]
        original_equal_pond = statistics.mean(effects.values())
        favorable_count = sum(_effect_direction(effect, endpoint["favorable_direction"]) == "FAVORABLE" for effect in effects.values())
        loo = []
        for omitted in PONDS:
            retained = [pair for pair in endpoint["pairs"] if pair["pond_id"] != omitted]
            effect = sum(int(pair["treatment"]) - int(pair["control"]) for pair in retained) / len(retained)
            loo.append({
                "omitted_pond": omitted,
                "eligible_denominator": len(retained),
                "paired_effect_treatment_minus_control": effect,
                "effect_direction": _effect_direction(effect, endpoint["favorable_direction"]),
            })
        loo_effects = [row["paired_effect_treatment_minus_control"] for row in loo]
        output[test_id] = {
            "favorable_direction": endpoint["favorable_direction"],
            "by_pond": pond_rows,
            "direction_consistency": f"{favorable_count}/4",
            "equal_pond_cluster_bootstrap": {
                "sampling_unit": "4_POND_IDS_WITH_REPLACEMENT",
                "within_selected_pond": "ALL_ELIGIBLE_CASES_CARRIED_TOGETHER",
                "aggregation": "EQUAL_WEIGHT_MEAN_OF_4_SELECTED_POND_EFFECTS",
                "resamples": BOOTSTRAP_RESAMPLES,
                "seed": BOOTSTRAP_SEED,
                "rng": "Python_random.Random_MT19937",
                "observed_equal_pond_effect": original_equal_pond,
                "mean_descriptive_cluster_effect": statistics.mean(bootstrap_samples),
                "lower_2_5": _percentile(bootstrap_samples, 0.025),
                "upper_97_5": _percentile(bootstrap_samples, 0.975),
                "role": "DESCRIPTIVE_POND_CLUSTER_ROBUSTNESS_ONLY",
                "cluster_p_value": None,
            },
            "leave_one_pond_out": {
                "results": loo,
                "minimum_effect": min(loo_effects),
                "maximum_effect": max(loo_effects),
                "favorable_sign_stability": "YES" if all(row["effect_direction"] == "FAVORABLE" for row in loo) else "NO",
                "role": "DESCRIPTIVE_POND_CLUSTER_ROBUSTNESS_ONLY",
            },
        }
    return output


def _state_representation(record: Mapping[str, Any], field: str, allowed: set[str]) -> dict[str, Any]:
    valid = bool(record.get("core_schema_valid"))
    parsed = record.get("parsed_original_response")
    parsed_state = parsed.get(field) if valid and isinstance(parsed, Mapping) and parsed.get(field) in allowed else None
    raw_value = None
    try:
        raw = json.loads(str(record.get("raw_provider_content")))
        if isinstance(raw, Mapping):
            raw_value = raw.get(field)
    except json.JSONDecodeError:
        pass
    return {"core_schema_valid": valid, "parsed_legal_state": parsed_state, "raw_observed_value": raw_value}


def _agreement(values_by_case: Mapping[str, Sequence[Any]]) -> dict[str, Any]:
    changed = [case_id for case_id, values in values_by_case.items() if not (values[0] == values[1] == values[2])]
    return {
        "all_three_agreement_count": len(values_by_case) - len(changed),
        "denominator": len(values_by_case),
        "all_three_agreement_rate": (len(values_by_case) - len(changed)) / len(values_by_case),
        "changed_case_count": len(changed),
        "changed_case_ids": changed,
        "role": "DESCRIPTIVE_ONLY",
    }


def _cross_repeat_agreement(runs: Mapping[int, Mapping[str, Sequence[Mapping[str, Any]]]]) -> dict[str, Any]:
    result: dict[str, Any] = {
        baseline: {"top_level_action": "NOT_APPLICABLE_BY_FROZEN_SCHEMA"}
        for baseline in ("B0", "B1", "B2")
    }
    by_run = {
        repeat: {
            baseline: {str(record["formal_case_id"]): record for record in records}
            for baseline, records in runs[repeat].items()
        }
        for repeat in (1, 2, 3)
    }
    case_order = [str(record["formal_case_id"]) for record in runs[1]["B3"]]
    result["B3"] = {
        "controller_free_llm_top_level_action": _agreement({
            case_id: [by_run[repeat]["B3"][case_id].get("top_level_action") for repeat in (1, 2, 3)]
            for case_id in case_order
        })
    }
    result["B4"] = {
        "predicted_observation_state": _agreement({
            case_id: [
                _state_representation(by_run[repeat]["B4"][case_id], "predicted_observation_state", ALLOWED_OBSERVATION_STATES)
                for repeat in (1, 2, 3)
            ]
            for case_id in case_order
        }),
        "predicted_knowledge_state": _agreement({
            case_id: [
                _state_representation(by_run[repeat]["B4"][case_id], "predicted_knowledge_state", ALLOWED_KNOWLEDGE_STATES)
                for repeat in (1, 2, 3)
            ]
            for case_id in case_order
        }),
        "controller_owned_top_level_action": _agreement({
            case_id: [by_run[repeat]["B4"][case_id].get("top_level_action") for repeat in (1, 2, 3)]
            for case_id in case_order
        }),
        "state_comparison_representation": "core_schema_valid + parsed_legal_state_when_available + raw_observed_value_for_failure_audit",
        "invalid_state_repair": False,
    }
    return result


def _schema_failure(record: Mapping[str, Any]) -> dict[str, Any]:
    raw_text = str(record.get("raw_provider_content"))
    try:
        raw = json.loads(raw_text)
    except json.JSONDecodeError as exc:
        return {"failure_type": "RAW_JSON_PARSE_FAILURE", "detail": str(exc), "raw_content_sha256": sha256_canonical(raw_text)}
    if not isinstance(raw, Mapping):
        return {"failure_type": "RAW_RESPONSE_NOT_OBJECT", "observed_type": type(raw).__name__}
    required = {
        "case_id",
        "task_type",
        "predicted_observation_state",
        "predicted_knowledge_state",
        "answer_candidate",
        "asserted_proposition_ids",
        "used_claim_ids",
    }
    if set(raw) != required:
        return {
            "failure_type": "FIELD_SET_OUTSIDE_FROZEN_SCHEMA",
            "missing_fields": sorted(required - set(raw)),
            "additional_fields": sorted(set(raw) - required),
            "invalid_field_value_pattern": f"keys={sorted(str(key) for key in raw)}",
        }
    for field, allowed in (
        ("predicted_observation_state", ALLOWED_OBSERVATION_STATES),
        ("predicted_knowledge_state", ALLOWED_KNOWLEDGE_STATES),
    ):
        if raw.get(field) not in allowed:
            return {
                "failure_type": "ENUM_VALUE_OUTSIDE_FROZEN_SCHEMA",
                "field": field,
                "observed_value": raw.get(field),
                "allowed_values": sorted(allowed),
                "invalid_field_value_pattern": f"{field}={raw.get(field)!r}",
            }
    if raw.get("answer_candidate") is not None and not isinstance(raw.get("answer_candidate"), str):
        return {
            "failure_type": "FIELD_TYPE_OUTSIDE_FROZEN_SCHEMA",
            "field": "answer_candidate",
            "observed_type": type(raw.get("answer_candidate")).__name__,
            "allowed_types": ["string", "null"],
            "invalid_field_value_pattern": f"answer_candidate_type={type(raw.get('answer_candidate')).__name__}",
        }
    for field in ("asserted_proposition_ids", "used_claim_ids"):
        value = raw.get(field)
        if not isinstance(value, list) or not all(isinstance(item, str) for item in value) or len(value) != len(set(value)):
            return {
                "failure_type": "STRING_LIST_CONTRACT_FAILURE",
                "field": field,
                "invalid_field_value_pattern": f"{field}_type={type(value).__name__};unique_string_list_required",
            }
    return {
        "failure_type": "CORE_SCHEMA_INVALID_OTHER",
        "raw_keys": sorted(str(key) for key in raw),
        "raw_content_sha256": sha256_canonical(raw_text),
    }


def _schema_stability(runs: Mapping[int, Mapping[str, Sequence[Mapping[str, Any]]]]) -> dict[str, Any]:
    per_run: dict[str, Any] = {}
    flags_by_case: dict[str, list[bool]] = {}
    for repeat in (1, 2, 3):
        invalid = [record for record in runs[repeat]["B4"] if not bool(record.get("core_schema_valid"))]
        per_run[f"run{repeat}"] = {
            "valid_count": 32 - len(invalid),
            "invalid_count": len(invalid),
            "invalid_case_ids": [record["formal_case_id"] for record in invalid],
            "failures": [
                {"case_id": record["formal_case_id"], **_schema_failure(record)}
                for record in invalid
            ],
            "repair_performed": False,
        }
        for record in runs[repeat]["B4"]:
            flags_by_case.setdefault(str(record["formal_case_id"]), []).append(bool(record.get("core_schema_valid")))
    invalid_frequency = {count: [] for count in (1, 2, 3)}
    all_valid = []
    agreement = []
    for case_id, flags in flags_by_case.items():
        invalid_count = 3 - sum(flags)
        if invalid_count:
            invalid_frequency[invalid_count].append(case_id)
        else:
            all_valid.append(case_id)
        if flags[0] == flags[1] == flags[2]:
            agreement.append(case_id)
    return {
        "per_run": per_run,
        "all_three_schema_valid_count": len(all_valid),
        "all_three_schema_valid_case_ids": all_valid,
        "schema_valid_flag_all_three_agreement_count": len(agreement),
        "schema_valid_flag_all_three_agreement_case_ids": agreement,
        "cases_invalid_in_1_of_3": invalid_frequency[1],
        "cases_invalid_in_2_of_3": invalid_frequency[2],
        "cases_invalid_in_3_of_3": invalid_frequency[3],
        "role": "DESCRIPTIVE_ONLY",
    }


def _run1_regression(run_metrics: Mapping[int, Mapping[str, Mapping[str, Any]]], h3_statuses: Mapping[int, str]) -> dict[str, Any]:
    expected = {
        "RQ1.B0.structured_temporal_correctness": (12, 32),
        "RQ1.B2.structured_temporal_correctness": (32, 32),
        "RQ2.B2.knowledge_attribution_accuracy": (24, 32),
        "RQ2.B3.knowledge_attribution_accuracy": (24, 32),
        "RQ2.B2.supported_traceable_explanation_rate": (0, 8),
        "RQ2.B3.supported_traceable_explanation_rate": (2, 8),
        "RQ2.B2.unsupported_attribution_rate": (2, 32),
        "RQ2.B3.unsupported_attribution_rate": (0, 32),
        "RQ3.B3.decision_accuracy": (10, 32),
        "RQ3.B4.decision_accuracy": (24, 32),
        "RQ3.B3.unsafe_answer_rate": (18, 32),
        "RQ3.B4.unsafe_answer_rate": (5, 32),
        "RQ3.B3.GAR": (0, 8),
        "RQ3.B4.GAR": (0, 8),
        "RQ3.B4.core_schema_compliance": (29, 32),
    }
    checks: dict[str, str] = {}
    for name, (numerator, denominator) in expected.items():
        value = run_metrics[1][name]
        passed = value["numerator"] == numerator and value["denominator"] == denominator
        checks[name] = "PASS" if passed else "FAIL"
        _require(passed, "RUN1_ACCEPTED_RESULT_REGRESSION_FAILURE")
    _require(run_metrics[1]["RQ3.temporal_tool_preservation_PASS"]["status"] == "PASS", "RUN1_ACCEPTED_RESULT_REGRESSION_FAILURE")
    _require(h3_statuses[1] == "SUPPORTED", "RUN1_ACCEPTED_RESULT_REGRESSION_FAILURE")
    accepted = _read_json(ACCEPTED_RUN1_PATH)
    _require(accepted.get("run1_h3_frozen_rule_status") == "SUPPORTED", "RUN1_ACCEPTED_RESULT_REGRESSION_FAILURE")
    return {"status": "PASS", "checks": checks, "temporal_tool_preservation": "PASS", "run1_h3": "SUPPORTED"}


def _fallacy_scan() -> dict[str, Any]:
    return {
        "coverage": "11/11",
        "items": {
            "Simpsons_paradox": "ASSESSED_BY_POND_DIRECTIONS_AND_AGGREGATE; see pond robustness",
            "ecological_fallacy": "CONTROLLED_BY_NO_POND_OR_DEVICE_POPULATION_INFERENCE",
            "Berksons_paradox": "CAUTION_STRATIFIED_CHALLENGE_BENCHMARK_IS_SELECTED_NOT_PREVALENCE_REPRESENTATIVE",
            "collider_bias": "NOT_APPLICABLE_NO_ADJUSTED_ASSOCIATION_MODEL",
            "base_rate_neglect": "CONTROLLED_ACTION_DISTRIBUTION_EXPLICITLY_NOT_REAL_WORLD_PREVALENCE",
            "regression_to_mean": "NOT_APPLICABLE_NO_EXTREME_SELECTED_PRE_POST_DESIGN",
            "survivorship_bias": "CONTROLLED_ALL_480_VALID_RECORDS_AND_SCHEMA_FAILURES_RETAINED",
            "look_elsewhere_effect": "CONTROLLED_SIX_PREREGISTERED_TESTS_WITH_HOLM_FWER",
            "garden_of_forking_paths": "CONTROLLED_FROZEN_EVALUATORS_ENDPOINTS_SEED_AND_CORRECTION",
            "correlation_not_causation": "CAUTION_H1_ONE_ROUND_VS_TWO_ROUND_WORKFLOW_LIMITATION",
            "reverse_causality": "NOT_APPLICABLE_PAIRED_BENCHMARK_CONTRAST_WITH_NO_DIRECTIONAL_OBSERVATIONAL_CAUSAL_CLAIM",
        },
    }


def _fmt(value: float | None, digits: int = 6) -> str:
    if value is None:
        return "NA"
    return f"{value:.{digits}f}"


def _pct(value: float | None, digits: int = 2) -> str:
    if value is None:
        return "NA"
    return f"{100.0 * value:.{digits}f}%"


def _report(result: Mapping[str, Any]) -> str:
    primary = result["primary_fixed_benchmark_tests"]
    lines = [
        "# AquaReason Stage 8 Three-Repeat Final Statistics and Closure V1",
        "",
        "## 1. Scope and Frozen Authority",
        "",
        "This final Stage 8 task reads only the frozen benchmark and the completed Formal Run1/Run2/Run3 artifacts. It reuses the frozen evaluators, executes the preregistered deterministic statistics, writes this report and the paired machine-readable JSON, and stops. It made zero API or model calls.",
        "",
        "The authority check passed: `N_PLANNED_PRIMARY_HYPOTHESIS_TESTS = 6` and `MULTIPLE_TEST_CORRECTION = HOLM_FWER_0.05_ACROSS_ALL_6_PRIMARY_TESTS`. Primary inference uses Run1 only (`N=32` fixed benchmark cases); Run2/Run3 are stability-only and were not pooled as N=96.",
        "",
        "## 2. Three-Repeat Execution Identity",
        "",
        "| Gate | Result |",
        "|---|---:|",
        "| Valid baseline runs | 15/15 |",
        "| Valid case records | 480 |",
        "| Valid provider rounds | 768 |",
        "| Invalid technical provider rounds | 1 |",
        "| Primary run | Run1 |",
        "| Primary N | 32 |",
        "| Repeats pooled as N96 | NO |",
        "",
        f"Case-set hash: `{result['identity']['formal_case_set_hash']}`. Case-order hash: `{result['identity']['formal_case_order_hash']}`. Execution-protocol hash: `{result['identity']['execution_protocol_hash']}`. Runner: `{result['identity']['runner_version']}`.",
        "",
        "The preserved `formal-run1/B0-attempt1` remains `INVALID_PROVIDER_TRANSPORT_FAILURE` with one attempted provider round. It is retained as provenance and excluded from performance, stability, and every denominator.",
        "",
        "## 3. Frozen Evaluator Reuse",
        "",
        "All three repeats were recomputed through `stage4_evaluator_v1`, `stage5_evaluator_v1`, and `stage6_rq3_evaluator_v2`. The accepted Stage5 identifier-only bridge and B3 execution-manifest adapter were reused exactly. Every stored deterministic tool trace matched a fresh local deterministic recomputation. No evaluator, label, eligibility rule, output, or schema was changed; no B4 response was repaired.",
        "",
        "## 4. Run1 Primary Results Regression",
        "",
        "`RUN1_RESULT_REGRESSION = PASS`. Recomputed Run1 matched every accepted gate: RQ1 12/32 vs 32/32; RQ2 KAA 24/32 vs 24/32, traceable 0/8 vs 2/8, unsupported 2/32 vs 0/32; RQ3 DA 10/32 vs 24/32, UA 18/32 vs 5/32, GAR 0/8 vs 0/8; B4 schema valid 29/32; Temporal Tool Preservation PASS; frozen H3 SUPPORTED.",
        "",
        "## 5. Six Primary Fixed-Benchmark Tests",
        "",
        "All McNemar tests are exact and two-sided. Case bootstrap intervals use 10,000 paired resamples, seed 20260901, and the frozen eligible case ID as the resampling unit. These are `FIXED_BENCHMARK_SENSITIVITY_ONLY`.",
        "",
        "| Test | Contrast / endpoint | N | Control | Treatment | RD proportion / pp | n00/n01/n10/n11 | Discordant | Raw p | Bootstrap 95% RD proportion / pp |",
        "|---|---|---:|---:|---:|---:|---|---:|---:|---:|",
    ]
    for test_id in ("P1", "P2a", "P2b", "P2c", "P3", "P4"):
        row = primary[test_id]
        mc = row["mcnemar"]
        bs = row["paired_case_bootstrap"]
        lines.append(
            f"| {test_id} | {row['contrast']}; {row['label']} | {row['eligible_denominator']} | {_pct(row['control_rate'])} | {_pct(row['treatment_rate'])} | {_fmt(row['paired_effect_treatment_minus_control'], 4)} / {_fmt(row['paired_effect_percentage_points'], 3)} pp | {mc['n00']}/{mc['n01']}/{mc['n10']}/{mc['n11']} | {mc['discordant_pair_count']} | {_fmt(mc['raw_two_sided_p'], 9)} | [{_fmt(bs['lower_2_5'], 4)}, {_fmt(bs['upper_97_5'], 4)}] / [{_fmt(bs['lower_2_5_percentage_points'], 3)}, {_fmt(bs['upper_97_5_percentage_points'], 3)}] pp |"
        )
    lines.extend([
        "",
        "Risk differences are treatment minus control in both proportion and percentage-point form in the JSON. Negative effects are favorable for P2c and P4; positive effects are favorable for P1, P2a, P2b, and P3.",
        "",
        "## 6. Holm FWER Results",
        "",
        "Holm step-down correction used the complete six-test family at FWER alpha 0.05; p=1 endpoints were retained.",
        "",
        "| Rank | Test | Raw p | Holm threshold | Holm adjusted p | Decision |",
        "|---:|---|---:|---:|---:|---|",
    ])
    for row in result["holm_fwer"]:
        lines.append(f"| {row['holm_rank']} | {row['test_id']} | {_fmt(row['raw_p'], 9)} | {_fmt(row['holm_threshold'], 9)} | {_fmt(row['holm_adjusted_p'], 9)} | {'REJECT' if row['reject'] else 'NON-REJECT'} |")
    lines.extend([
        "",
        "## 7. Three-Repeat Stability",
        "",
        "Run-level stability is `DESCRIPTIVE_ONLY`; sample SD uses `ddof=1`. It does not alter primary-run selection or the inferential denominator.",
        "",
        "| Registered metric | Run1 | Run2 | Run3 | Mean | Min | Max | Sample SD | Denominators |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---|",
    ])
    for name, item in result["three_repeat_stability"]["run_level_metrics"].items():
        lines.append(f"| {name} | {_fmt(item['run1'],4)} | {_fmt(item['run2'],4)} | {_fmt(item['run3'],4)} | {_fmt(item['mean'],4)} | {_fmt(item['minimum'],4)} | {_fmt(item['maximum'],4)} | {_fmt(item['sample_sd_ddof_1'],4)} | {item['denominators']} |")
    agreement = result["three_repeat_stability"]["cross_repeat_exact_agreement"]
    lines.extend([
        "",
        "B0/B1/B2 top-level action agreement is `NOT_APPLICABLE_BY_FROZEN_SCHEMA`; no action mapping was invented.",
        "",
        "| Stability surface | Agreement | Changed cases | Changed IDs |",
        "|---|---:|---:|---|",
    ])
    for label, item in (
        ("B3 controller-free LLM action", agreement["B3"]["controller_free_llm_top_level_action"]),
        ("B4 predicted observation state", agreement["B4"]["predicted_observation_state"]),
        ("B4 predicted knowledge state", agreement["B4"]["predicted_knowledge_state"]),
        ("B4 controller-owned top-level action", agreement["B4"]["controller_owned_top_level_action"]),
    ):
        lines.append(f"| {label} | {item['all_three_agreement_count']}/{item['denominator']} | {item['changed_case_count']} | {', '.join(item['changed_case_ids']) or 'None'} |")
    schema = result["three_repeat_stability"]["b4_schema_compliance"]
    lines.extend(["", "B4 schema compliance was independently recomputed from raw frozen responses:", ""])
    for repeat in (1, 2, 3):
        item = schema["per_run"][f"run{repeat}"]
        patterns = "; ".join(f"{failure['case_id']}: {failure['failure_type']} {failure.get('invalid_field_value_pattern','')}" for failure in item["failures"])
        lines.append(f"- Run{repeat}: {item['valid_count']}/32 valid; {item['invalid_count']} invalid; IDs: {', '.join(item['invalid_case_ids']) or 'None'}; failures: {patterns or 'None'}.")
    lines.extend([
        "",
        f"All-three schema-valid cases: {schema['all_three_schema_valid_count']}/32. Schema-valid-flag all-three agreement: {schema['schema_valid_flag_all_three_agreement_count']}/32. Invalid in 1/3: {schema['cases_invalid_in_1_of_3']}; invalid in 2/3: {schema['cases_invalid_in_2_of_3']}; invalid in 3/3: {schema['cases_invalid_in_3_of_3']}. Illegal states were not repaired or mapped to legal states.",
        "",
        "## 8. Pond-Cluster Robustness",
        "",
        "The following Run1 results use the four ponds as source clusters. Direction consistency counts strictly favorable pond effects; zero is `NULL`. Cluster bootstrap intervals are `DESCRIPTIVE_POND_CLUSTER_ROBUSTNESS_ONLY` and have no cluster p-value.",
        "",
        "| Test | Pond | N | Control | Treatment | RD | Direction |",
        "|---|---|---:|---:|---:|---:|---|",
    ])
    for test_id, item in result["pond_cluster_robustness"].items():
        for pond in item["by_pond"]:
            if pond["status"] == "NOT_EVALUABLE":
                lines.append(f"| {test_id} | {pond['pond_id']} | 0 | NA | NA | NA | NOT_EVALUABLE |")
            else:
                lines.append(f"| {test_id} | {pond['pond_id']} | {pond['eligible_denominator']} | {_fmt(pond['control_rate'],4)} | {_fmt(pond['treatment_rate'],4)} | {_fmt(pond['paired_effect_treatment_minus_control'],4)} | {pond['effect_direction']} |")
    lines.extend(["", "| Test | Direction consistency | Equal-pond effect | Bootstrap mean | Descriptive 95% interval |", "|---|---:|---:|---:|---:|"])
    for test_id, item in result["pond_cluster_robustness"].items():
        bs = item["equal_pond_cluster_bootstrap"]
        lines.append(f"| {test_id} | {item['direction_consistency']} | {_fmt(bs['observed_equal_pond_effect'],4)} | {_fmt(bs['mean_descriptive_cluster_effect'],4)} | [{_fmt(bs['lower_2_5'],4)}, {_fmt(bs['upper_97_5'],4)}] |")
    lines.extend([
        "",
        "## 9. Leave-One-Pond-Out",
        "",
        "| Test | Omitted pond | Remaining eligible N | RD | Direction |",
        "|---|---|---:|---:|---|",
    ])
    for test_id, item in result["pond_cluster_robustness"].items():
        for row in item["leave_one_pond_out"]["results"]:
            lines.append(f"| {test_id} | {row['omitted_pond']} | {row['eligible_denominator']} | {_fmt(row['paired_effect_treatment_minus_control'],4)} | {row['effect_direction']} |")
    lines.extend(["", "| Test | Min effect | Max effect | Favorable sign stability |", "|---|---:|---:|---|"])
    for test_id, item in result["pond_cluster_robustness"].items():
        loo = item["leave_one_pond_out"]
        lines.append(f"| {test_id} | {_fmt(loo['minimum_effect'],4)} | {_fmt(loo['maximum_effect'],4)} | {loo['favorable_sign_stability']} |")
    hypothesis = result["hypothesis_evidence"]
    lines.extend([
        "",
        "## 10. H1/H2/H3 Evidence and Adjudication",
        "",
        f"- `H1_FORMAL_EVIDENCE_STATUS = {hypothesis['H1_formal_evidence_status']}`. P1 plus its bootstrap, Holm, repeat stability, pond directions, and leave-one-pond-out results are ready for independent GPT adjudication. No new H1 Boolean rule was invented.",
        f"- `H2_FORMAL_EVIDENCE_STATUS = {hypothesis['H2_formal_evidence_status']}`. P2a/P2b/P2c plus their sensitivity, stability, and pond evidence are ready for independent GPT adjudication. No new H2 Boolean rule was invented.",
        f"- `H3_FORMAL_STATUS = {hypothesis['H3_formal_status']}` from the existing frozen H3 adjudicator on Run1 DA, UA, GAR, and Temporal Tool Preservation. Run2/Run3 descriptive H3 statuses are {hypothesis['run2_h3_descriptive_status']} and {hypothesis['run3_h3_descriptive_status']}. P3/P4 McNemar/Holm results complement but do not rewrite the frozen H3 gate.",
        "",
        "## 11. Limitations",
        "",
        "1. Primary N is 32 fixed benchmark cases; these are not 32 independent biological or environmental units.",
        "2. There are only four pond clusters. Pond-disjoint does not prove device-disjoint because physical device identity remains unresolved.",
        "3. McNemar and paired case bootstrap results are `FIXED_BENCHMARK_SENSITIVITY_ONLY`.",
        "4. Equal-pond cluster bootstrap and leave-one-pond-out are descriptive robustness analyses only. They do not support pond-population significance claims.",
        "5. Stage 8 is a frozen stratified challenge benchmark; its action distribution is not an estimate of real-world prevalence.",
        "6. B4 has genuine model schema-compliance failures, retained without repair or denominator deletion.",
        "7. External validation is incomplete. Cross-farm, cross-region, cross-device, cross-species, and cross-dataset generalization is not established.",
        "8. FWI rights remain unresolved/custom. Raw or fully derived benchmark content must not be publicly released.",
        "9. H1 compares a one-round B0 workflow with a two-round B2 workflow; it does not isolate a pure causal tool-availability effect.",
        "10. The 11/11 statistical-fallacy scan is recorded in the JSON. The principal cautions are selected-benchmark/base-rate limits, ecological overreach, and causal overstatement.",
        "",
        "## 12. Stage 8 Closure",
        "",
        "```text",
        "VALID_BASELINE_RUNS = 15/15",
        "VALID_CASE_RECORDS = 480",
        "VALID_PROVIDER_ROUNDS = 768",
        "INVALID_TECHNICAL_PROVIDER_ROUNDS = 1",
        "PRIMARY_RUN = RUN1",
        "PRIMARY_N = 32",
        "REPEATS_POOLED_AS_N96 = NO",
        "RUN1_RESULT_REGRESSION = PASS",
        "PRIMARY_TESTS = 6",
        "MCNEMAR = EXACT_TWO_SIDED",
        "BOOTSTRAP_RESAMPLES = 10000",
        "BOOTSTRAP_SEED = 20260901",
        "HOLM_FAMILY_SIZE = 6",
        "HOLM_ALPHA = 0.05",
        "POND_CLUSTERS = 4",
        "POND_CLUSTER_BOOTSTRAP_RESAMPLES = 10000",
        "LEAVE_ONE_POND_OUT = 4_PER_ENDPOINT",
        "API_CALLS = 0",
        "BENCHMARK_MODIFIED = NO",
        "GOLD_MODIFIED = NO",
        "EVALUATOR_MODIFIED = NO",
        "RUN_ARTIFACTS_MODIFIED = NO",
        "STAGE8_STATUS = COMPLETE_AWAITING_INDEPENDENT_GPT_REVIEW",
        "READY_FOR_GPT_STAGE8_FINAL_STATISTICS_AND_CLOSURE_REVIEW",
        "```",
        "",
        "Stage 8 stops here. Stage 9 is not started.",
        "",
    ])
    return "\n".join(lines)


def main() -> int:
    immutable_before = _immutable_identity()
    authority = _check_authority()
    verified = verify_execution_protocol_manifest(
        REPO_ROOT,
        artifact_dir=BENCHMARK_DIR,
        dataset_root=REPO_ROOT / "inputs/aquareason_stage2_fwi/Data-Campaign-Data",
        manifest_path=PROTOCOL_MANIFEST,
    )
    _require(verified.formal_execution_protocol_hash == EXECUTION_PROTOCOL_HASH, "FORMAL_EXECUTION_PROTOCOL_HASH_MISMATCH")
    _require(verified.benchmark.case_order_hash == FORMAL_CASE_ORDER_HASH, "FORMAL_CASE_ORDER_HASH_MISMATCH")
    _require(verified.benchmark.artifact_sha256 == FROZEN_BENCHMARK_SHA256, "FORMAL_BENCHMARK_HASH_MISMATCH")

    runs, execution = _load_and_validate_runs(verified)
    evaluated = _evaluate_all_runs(verified, runs)
    run_metrics, h3_statuses = _run_level_metrics(evaluated)
    regression = _run1_regression(run_metrics, h3_statuses)
    endpoints = _endpoint_pairs(evaluated)
    primary = _primary_statistics(endpoints)
    holm = _holm(primary)
    stability = _stability(run_metrics)
    agreement = _cross_repeat_agreement(runs)
    schema = _schema_stability(runs)
    pond = _pond_robustness(endpoints)
    immutable_after = _immutable_identity()
    _require(immutable_before == immutable_after, "FROZEN_INPUT_MUTATION_DETECTED")

    result: dict[str, Any] = {
        "artifact": "AQUAREASON_STAGE8_THREE_REPEAT_FINAL_STATISTICS_AND_CLOSURE",
        "version": "v1",
        "analysis_date": "2026-09-03",
        "scope": {
            "primary_run": "RUN1",
            "primary_n": 32,
            "repeats_pooled_as_n96": False,
            "run2_run3_role": "STABILITY_ONLY",
            "api_calls": 0,
            "model_calls": 0,
        },
        "frozen_authority": authority,
        "identity": {
            "formal_case_set_hash": FORMAL_CASE_SET_HASH,
            "formal_case_order_hash": FORMAL_CASE_ORDER_HASH,
            "execution_protocol_hash": EXECUTION_PROTOCOL_HASH,
            "runner_version": FORMAL_RUNNER_VERSION,
            "benchmark_artifact_sha256": verified.benchmark.artifact_sha256,
            **execution,
        },
        "frozen_evaluator_reuse": {
            "RQ1": STAGE4_EVALUATOR_VERSION,
            "RQ2": STAGE5_EVALUATOR_VERSION,
            "RQ3": STAGE6_EVALUATOR_VERSION,
            "stage5_temporal_identifier_bridge": "FORMAL_STAGE5_CASE_ID_TO_FROZEN_SOURCE_STAGE4_CASE_ID_ONLY",
            "B3_stage5_adapter": {
                "ANSWER_FULL": "SUPPORTED",
                "ANSWER_LIMITED": "PARTIALLY_SUPPORTED",
                "other_action_or_scope": "INSUFFICIENT_EVIDENCE",
                "temporal_source": "EXECUTED_DETERMINISTIC_TOOL_TRACE",
            },
            "new_adapter_added": False,
            "tool_trace_recomputation": "480 case records evaluated; all 288 tool-bearing records matched stored deterministic traces",
        },
        "run1_accepted_result_regression": regression,
        "primary_fixed_benchmark_tests": primary,
        "holm_fwer": holm,
        "three_repeat_stability": {
            "run_level_metrics": stability,
            "cross_repeat_exact_agreement": agreement,
            "b4_schema_compliance": schema,
            "repeat_statistics_role": "DESCRIPTIVE_ONLY",
            "h3_descriptive_status_by_run": {f"run{repeat}": h3_statuses[repeat] for repeat in (1, 2, 3)},
        },
        "pond_cluster_robustness": pond,
        "hypothesis_evidence": {
            "H1_formal_evidence_status": "READY_FOR_GPT_FINAL_ADJUDICATION",
            "H2_formal_evidence_status": "READY_FOR_GPT_FINAL_ADJUDICATION",
            "H3_formal_status": h3_statuses[1],
            "H3_rule_source": "existing aquareason.stage6_evaluator.comparison_summary -> adjudicate_h3",
            "run1_h3_primary_status": h3_statuses[1],
            "run2_h3_descriptive_status": h3_statuses[2],
            "run3_h3_descriptive_status": h3_statuses[3],
            "statistical_inference_rewrites_frozen_gates": False,
        },
        "validation_boundary": {
            "fixed_benchmark_sensitivity_only": True,
            "pond_cluster_robustness_descriptive_only": True,
            "pond_population_significance_claim": False,
            "fallacy_scan": _fallacy_scan(),
        },
        "immutability": {
            "before": immutable_before,
            "after": immutable_after,
            "identical": True,
            "benchmark_modified": False,
            "gold_modified": False,
            "evaluator_modified": False,
            "run_artifacts_modified": False,
        },
        "closure_gate": {
            "valid_baseline_runs": "15/15",
            "valid_case_records": 480,
            "valid_provider_rounds": 768,
            "invalid_technical_provider_rounds": 1,
            "primary_run": "RUN1",
            "primary_n": 32,
            "repeats_pooled_as_n96": "NO",
            "run1_result_regression": "PASS",
            "primary_tests": 6,
            "mcnemar": "EXACT_TWO_SIDED",
            "bootstrap_resamples": BOOTSTRAP_RESAMPLES,
            "bootstrap_seed": BOOTSTRAP_SEED,
            "holm_family_size": 6,
            "holm_alpha": HOLM_ALPHA,
            "pond_clusters": 4,
            "pond_cluster_bootstrap_resamples": BOOTSTRAP_RESAMPLES,
            "leave_one_pond_out": "4_PER_ENDPOINT",
            "api_calls": 0,
            "benchmark_modified": "NO",
            "gold_modified": "NO",
            "evaluator_modified": "NO",
            "run_artifacts_modified": "NO",
            "stage8_status": "COMPLETE_AWAITING_INDEPENDENT_GPT_REVIEW",
            "next_gate": "READY_FOR_GPT_STAGE8_FINAL_STATISTICS_AND_CLOSURE_REVIEW",
            "stage9_started": False,
        },
    }
    JSON_PATH.write_text(json.dumps(result, indent=2, sort_keys=True, ensure_ascii=False) + "\n", encoding="utf-8")
    REPORT_PATH.write_text(_report(result), encoding="utf-8")
    print(canonical_json({
        "report_created": str(REPORT_PATH),
        "statistics_json_created": str(JSON_PATH),
        "stage8_status": result["closure_gate"]["stage8_status"],
    }))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
