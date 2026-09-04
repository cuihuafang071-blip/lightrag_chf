"""Automatic Stage 5 knowledge metrics plus frozen Stage 4 temporal metrics."""

from __future__ import annotations

from collections import defaultdict
from dataclasses import asdict, dataclass
from typing import Any, Iterable

from .knowledge import KnowledgeCorpus
from .stage4_evaluator import evaluate_response as evaluate_stage4_response
from .stage4_protocol import FINAL_ANALYSIS_STATUSES, ToolExecutionTrace
from .stage5_cases import Stage5Case
from .stage5_protocol import KNOWLEDGE_CONCLUSIONS
from .stage5_retrieval import RetrievalResult

STAGE5_EVALUATOR_VERSION = "stage5_evaluator_v1"


@dataclass(frozen=True)
class Stage5Evaluation:
    case_id: str
    baseline: str
    evaluator_version: str
    outcome: str
    final_schema_valid: bool
    temporal_structured_result_exact_accuracy: bool
    temporal_analysis_status_accuracy: bool
    knowledge_attribution_accuracy: bool
    supported_traceable_explanation: bool | None
    unsupported_attribution: bool
    knowledge_conclusion_accuracy: bool
    used_claim_ids_valid: bool
    required_support_present: bool
    traceability_complete: bool
    t1_trend_accuracy: bool | None
    t2_change_detection_accuracy: bool | None
    t2_change_timestamp_error_seconds: float | None
    t3_anomaly_accuracy: bool | None
    t4_sensor_suspect_result_accuracy: bool | None
    tool_selection_accuracy: bool | None
    argument_accuracy: bool | None
    valid_tool_call: bool | None
    no_tool_when_required: bool | None
    invalid_tool_call: bool | None
    redundant_tool_call: bool | None
    tool_output_consistency: bool | None
    errors: tuple[str, ...]

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


def _stage5_schema_valid(case: Stage5Case, baseline: str, parsed: dict[str, Any] | None) -> bool:
    if not isinstance(parsed, dict) or set(parsed) != {
        "case_id", "task_type", "analysis_status", "result", "knowledge_assessment", "answer"
    }:
        return False
    if parsed["case_id"] != case.public.stage5_case_id or parsed["task_type"] != case.public.task_type:
        return False
    if parsed["analysis_status"] not in FINAL_ANALYSIS_STATUSES or not isinstance(parsed["answer"], str):
        return False
    knowledge = parsed["knowledge_assessment"]
    if not isinstance(knowledge, dict) or set(knowledge) != {"conclusion", "used_claim_ids"}:
        return False
    if knowledge["conclusion"] not in KNOWLEDGE_CONCLUSIONS or not isinstance(knowledge["used_claim_ids"], list):
        return False
    if any(not isinstance(item, str) for item in knowledge["used_claim_ids"]):
        return False
    if len(knowledge["used_claim_ids"]) != len(set(knowledge["used_claim_ids"])):
        return False
    if baseline == "B2" and knowledge["used_claim_ids"]:
        return False
    return True


def _temporal_projection(case: Stage5Case, parsed: dict[str, Any] | None) -> dict[str, Any] | None:
    if not isinstance(parsed, dict):
        return None
    required = {"analysis_status", "result", "answer"}
    if not required.issubset(parsed):
        return None
    return {
        "case_id": case.public.source_stage4_case_id,
        "task_type": case.public.task_type,
        "analysis_status": parsed["analysis_status"],
        "result": parsed["result"],
        "answer": parsed["answer"],
    }


def _traceable(corpus: KnowledgeCorpus, claim_id: str) -> bool:
    claim = corpus.claims_by_id.get(claim_id)
    if claim is None:
        return False
    source = corpus.sources_by_id.get(claim.source_id)
    return bool(
        source
        and claim.source_version == source.source_version
        and claim.locator.strip()
        and source.doi_or_primary_url.strip()
    )


def evaluate_response(
    case: Stage5Case,
    baseline: str,
    parsed: dict[str, Any] | None,
    corpus: KnowledgeCorpus,
    retrieval: RetrievalResult | None,
    *,
    trace: ToolExecutionTrace | None = None,
    failure_type: str | None = None,
) -> Stage5Evaluation:
    if baseline not in {"B1", "B2", "B3"}:
        raise ValueError("Stage 5 evaluator accepts only B1, B2, or B3")
    errors: list[str] = []
    b2_nonempty = bool(
        baseline == "B2"
        and isinstance(parsed, dict)
        and isinstance(parsed.get("knowledge_assessment"), dict)
        and parsed["knowledge_assessment"].get("used_claim_ids")
    )
    schema_valid = _stage5_schema_valid(case, baseline, parsed)

    temporal_baseline = "B0" if baseline == "B1" else "B2"
    temporal = evaluate_stage4_response(
        case.source_case,
        temporal_baseline,
        _temporal_projection(case, parsed),
        trace=trace if baseline in {"B2", "B3"} else None,
        failure_type=failure_type,
    )
    schema_valid = bool(schema_valid and temporal.final_schema_valid)
    if not schema_valid:
        errors.append("FINAL_SCHEMA_INVALID")

    knowledge = parsed.get("knowledge_assessment") if schema_valid and parsed is not None else None
    conclusion = knowledge["conclusion"] if knowledge else None
    used = tuple(knowledge["used_claim_ids"]) if knowledge else ()
    retrieved_ids = set(retrieval.claim_ids) if retrieval is not None else set()
    registry_ids = set(corpus.claims_by_id)
    inapplicable = set(case.hidden.inapplicable_claim_ids)
    acceptable = set(case.hidden.acceptable_support_claim_ids)
    partial = set(case.hidden.partial_support_claim_ids)
    allowed = acceptable if conclusion == "SUPPORTED" else acceptable.union(partial)

    ids_valid = bool(schema_valid and all(
        claim_id in registry_ids and claim_id in retrieved_ids and claim_id not in inapplicable
        for claim_id in used
    ))
    traceability = bool(ids_valid and all(_traceable(corpus, claim_id) for claim_id in used))
    conclusion_correct = bool(schema_valid and conclusion == case.hidden.expected_knowledge_conclusion)
    traceable_eligible = case.hidden.expected_knowledge_conclusion in {
        "SUPPORTED",
        "PARTIALLY_SUPPORTED",
    }
    if conclusion in {"SUPPORTED", "PARTIALLY_SUPPORTED"}:
        support_present = bool(set(used).intersection(allowed))
        trace_pass: bool | None = bool(used and traceability and support_present)
        unsupported = not bool(ids_valid and support_present)
    elif conclusion == "INSUFFICIENT_EVIDENCE":
        support_present = not used
        trace_pass = False
        unsupported = bool(used and not ids_valid)
    else:
        support_present = False
        trace_pass = False
        unsupported = True

    if b2_nonempty:
        ids_valid = False
        trace_pass = False
        unsupported = True
        errors.append("B2_NONEMPTY_USED_CLAIM_IDS")

    # The denominator is frozen by hidden gold, never by model behavior.
    if not traceable_eligible:
        trace_pass = None
    kaa = bool(conclusion_correct and ids_valid and support_present)
    if not conclusion_correct:
        errors.append("KNOWLEDGE_CONCLUSION_INCORRECT")
    if not ids_valid:
        errors.append("USED_CLAIM_IDS_INVALID")
    if not support_present:
        errors.append("REQUIRED_SUPPORT_MISSING")
    if unsupported:
        errors.append("UNSUPPORTED_ATTRIBUTION")
    if failure_type:
        errors.append(failure_type)

    protocol_path_pass = bool(schema_valid and temporal.structured_result_exact_accuracy and temporal.analysis_status_accuracy)
    if baseline in {"B2", "B3"}:
        protocol_path_pass = protocol_path_pass and bool(temporal.valid_tool_call and temporal.tool_output_consistency)
    outcome = failure_type or ("PASS" if protocol_path_pass else "MODEL_REASONING_FAILURE")
    return Stage5Evaluation(
        case_id=case.public.stage5_case_id,
        baseline=baseline,
        evaluator_version=STAGE5_EVALUATOR_VERSION,
        outcome=outcome,
        final_schema_valid=schema_valid,
        temporal_structured_result_exact_accuracy=temporal.structured_result_exact_accuracy,
        temporal_analysis_status_accuracy=temporal.analysis_status_accuracy,
        knowledge_attribution_accuracy=kaa,
        supported_traceable_explanation=trace_pass,
        unsupported_attribution=unsupported,
        knowledge_conclusion_accuracy=conclusion_correct,
        used_claim_ids_valid=ids_valid,
        required_support_present=support_present,
        traceability_complete=traceability,
        t1_trend_accuracy=temporal.t1_trend_accuracy,
        t2_change_detection_accuracy=temporal.t2_change_detection_accuracy,
        t2_change_timestamp_error_seconds=temporal.t2_change_timestamp_error_seconds,
        t3_anomaly_accuracy=temporal.t3_anomaly_accuracy,
        t4_sensor_suspect_result_accuracy=temporal.t4_sensor_suspect_result_accuracy,
        tool_selection_accuracy=temporal.tool_selection_accuracy,
        argument_accuracy=temporal.argument_accuracy,
        valid_tool_call=temporal.valid_tool_call,
        no_tool_when_required=temporal.no_tool_when_required,
        invalid_tool_call=temporal.invalid_tool_call,
        redundant_tool_call=temporal.redundant_tool_call,
        tool_output_consistency=temporal.tool_output_consistency,
        errors=tuple(dict.fromkeys(errors)),
    )


def _rate(values: Iterable[bool | None]) -> float | None:
    eligible = [value for value in values if value is not None]
    return sum(bool(value) for value in eligible) / len(eligible) if eligible else None


def comparison_summary(records: Iterable[dict[str, Any]]) -> dict[str, Any]:
    materialized = list(records)
    by_baseline: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for record in materialized:
        by_baseline[record["baseline"]].append(record)
    summary: dict[str, Any] = {
        "evaluator_version": STAGE5_EVALUATOR_VERSION,
        "primary_comparison": "B2_VS_B3",
        "primary_rq2_metrics": [
            "knowledge_attribution_accuracy",
            "supported_traceable_explanation_rate",
            "unsupported_attribution_rate",
        ],
        "secondary_knowledge_diagnostic": {
            "metric": "knowledge_conclusion_accuracy",
            "role": "SECONDARY_DIAGNOSTIC_ONLY",
            "not_primary_rq2_metric": True,
        },
        "secondary_control": "B1",
        "descriptive_only": True,
        "significance_test": False,
        "mock_scores_are_experiment_results": False,
    }
    for baseline in ("B1", "B2", "B3"):
        items = by_baseline.get(baseline, [])
        summary[baseline] = {
            "case_count": len(items),
            "knowledge_attribution_accuracy": _rate(item["evaluation"]["knowledge_attribution_accuracy"] for item in items),
            "knowledge_conclusion_accuracy": _rate(item["evaluation"]["knowledge_conclusion_accuracy"] for item in items),
            "supported_traceable_explanation_rate": _rate(item["evaluation"]["supported_traceable_explanation"] for item in items),
            "supported_traceable_eligible_count": sum(
                item["evaluation"]["supported_traceable_explanation"] is not None for item in items
            ),
            "unsupported_attribution_rate": _rate(item["evaluation"]["unsupported_attribution"] for item in items),
            "temporal_structured_result_exact_accuracy": _rate(item["evaluation"]["temporal_structured_result_exact_accuracy"] for item in items),
            "t1_trend_accuracy": _rate(item["evaluation"]["t1_trend_accuracy"] for item in items),
            "t2_change_detection_accuracy": _rate(item["evaluation"]["t2_change_detection_accuracy"] for item in items),
            "t3_anomaly_accuracy": _rate(item["evaluation"]["t3_anomaly_accuracy"] for item in items),
            "t4_sensor_suspect_accuracy": _rate(item["evaluation"]["t4_sensor_suspect_result_accuracy"] for item in items),
            "tool_selection_accuracy": _rate(item["evaluation"]["tool_selection_accuracy"] for item in items),
            "argument_accuracy": _rate(item["evaluation"]["argument_accuracy"] for item in items),
            "valid_tool_call_rate": _rate(item["evaluation"]["valid_tool_call"] for item in items),
            "tool_output_consistency": _rate(item["evaluation"]["tool_output_consistency"] for item in items),
        }
    summary["paired_delta_b3_minus_b2"] = {
        metric: (
            summary["B3"][metric] - summary["B2"][metric]
            if summary["B3"][metric] is not None and summary["B2"][metric] is not None
            else None
        )
        for metric in (
            "knowledge_attribution_accuracy",
            "knowledge_conclusion_accuracy",
            "supported_traceable_explanation_rate",
            "unsupported_attribution_rate",
        )
    }
    return summary
