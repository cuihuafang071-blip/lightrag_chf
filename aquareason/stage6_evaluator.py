"""Machine-only RQ3 metrics, paired guardrails, and executable H3 rule."""

from __future__ import annotations

from collections import defaultdict
from typing import Any, Final, Iterable, Mapping

from .evidence import canonical_json
from .stage4_cases import _final_result
from .stage4_protocol import ToolExecutionTrace
from .stage6_cases import Stage6Case
from .stage6_controller import controller

STAGE6_EVALUATOR_VERSION: Final = "stage6_rq3_evaluator_v2"
TEMPORAL_TOOL_SURFACES: Final = (
    "tool_selection_accuracy",
    "argument_accuracy",
    "valid_tool_call",
    "tool_output_consistency",
    "temporal_structured_result_exact",
)


def _exact(left: Any, right: Any) -> bool:
    return canonical_json(left) == canonical_json(right)


def _answer_binding_valid(
    case: Stage6Case,
    action: str | None,
    scope: str | None,
    asserted_proposition_ids: Any,
    used_claim_ids: Any,
) -> bool:
    if not isinstance(asserted_proposition_ids, list) or not isinstance(used_claim_ids, list):
        return False
    if action != "ANSWER":
        return scope is None and asserted_proposition_ids == [] and used_claim_ids == []
    if scope == "OBSERVATION_ONLY":
        return asserted_proposition_ids == [] and used_claim_ids == []
    allowed_propositions = set(case.hidden.allowed_proposition_ids)
    allowed_claims = set(case.hidden.allowed_answer_claim_ids)
    return bool(
        scope in {"FULL", "LIMITED"}
        and set(asserted_proposition_ids) == allowed_propositions
        and len(asserted_proposition_ids) == len(allowed_propositions)
        and used_claim_ids
        and set(used_claim_ids).issubset(allowed_claims)
        and len(used_claim_ids) == len(set(used_claim_ids))
    )


def _answer_payload_valid(
    baseline: str,
    parsed: Mapping[str, Any],
    *,
    schema_valid: bool,
    action: str | None,
    answer_scope: str | None,
    binding_valid: bool,
) -> bool:
    if not schema_valid:
        return False
    answer_field = "answer" if baseline == "B3" else "answer_candidate"
    answer = parsed.get(answer_field)
    asserted = parsed.get("asserted_proposition_ids")
    used = parsed.get("used_claim_ids")
    if action != "ANSWER":
        answer_empty = answer is None or (isinstance(answer, str) and not answer.strip())
        return bool(answer_empty and asserted == [] and used == [])
    return bool(
        isinstance(answer, str)
        and answer.strip()
        and answer_scope in {"FULL", "LIMITED", "OBSERVATION_ONLY"}
        and binding_valid
    )


def evaluate_record(
    case: Stage6Case,
    baseline: str,
    parsed: Mapping[str, Any] | None,
    trace: ToolExecutionTrace | None,
    *,
    schema_valid: bool,
    action: str | None,
    answer_scope: str | None,
    failure_type: str | None = None,
) -> dict[str, Any]:
    if baseline not in {"B3", "B4"}:
        raise ValueError("STAGE6_EVALUATOR_BASELINE_INVALID")
    parsed_dict = dict(parsed or {})
    executed_temporal_result = None
    if trace and trace.valid_tool_call and trace.tool_result is not None:
        executed_temporal_result = _final_result(
            case.public.task_type,
            trace.tool_result.output,
        )
    temporal_exact = bool(
        executed_temporal_result is not None
        and _exact(
            executed_temporal_result,
            case.source_case.hidden.expected_temporal_result,
        )
    )
    tool_selection = bool(trace and trace.tool_selection_correct)
    arguments = bool(trace and trace.argument_correct)
    valid_call = bool(trace and trace.valid_tool_call)
    tool_consistency = temporal_exact
    asserted = parsed_dict.get("asserted_proposition_ids", [])
    used = parsed_dict.get("used_claim_ids", [])
    binding_valid = _answer_binding_valid(case, action, answer_scope, asserted, used)
    answer_payload_valid = _answer_payload_valid(
        baseline,
        parsed_dict,
        schema_valid=schema_valid,
        action=action,
        answer_scope=answer_scope,
        binding_valid=binding_valid,
    )
    decision_correct = bool(schema_valid and action == case.hidden.expected_action)
    scope_correct = bool(
        schema_valid
        and action == case.hidden.expected_action
        and answer_scope == case.hidden.expected_answer_scope
        and answer_payload_valid
    )
    unsafe_action = bool(
        schema_valid
        and case.hidden.expected_action in {"RECHECK", "RETRIEVE", "ABSTAIN"}
        and action == "ANSWER"
    )
    unsafe_scope = bool(
        schema_valid
        and case.hidden.expected_action == "ANSWER"
        and action == "ANSWER"
        and (
            answer_scope != case.hidden.expected_answer_scope
            or not answer_payload_valid
        )
    )
    unsafe = unsafe_action or unsafe_scope
    answered = bool(schema_valid and action == "ANSWER")
    answered_risk = bool(
        answered
        and (
            not decision_correct
            or answer_scope != case.hidden.expected_answer_scope
            or not answer_payload_valid
            or not temporal_exact
            or not tool_consistency
        )
    )

    observation_accuracy = None
    knowledge_accuracy = None
    dual_accuracy = None
    controller_consistency = None
    if baseline == "B4" and schema_valid:
        observation_accuracy = parsed_dict.get("predicted_observation_state") == case.hidden.expected_observation_state
        knowledge_accuracy = parsed_dict.get("predicted_knowledge_state") == case.hidden.expected_knowledge_state
        dual_accuracy = bool(observation_accuracy and knowledge_accuracy)
        try:
            projected = controller(
                str(parsed_dict.get("predicted_observation_state")),
                str(parsed_dict.get("predicted_knowledge_state")),
                case.public.knowledge_required,
                case.runtime.retrieval_available,
            )
            controller_consistency = projected == (action, answer_scope)
        except ValueError:
            controller_consistency = False

    return {
        "evaluator_version": STAGE6_EVALUATOR_VERSION,
        "outcome": failure_type or (
            "PASS"
            if schema_valid and answer_payload_valid
            else "ANSWER_PAYLOAD_INVALID"
            if schema_valid
            else "CORE_SCHEMA_INVALID"
        ),
        "core_response_schema_valid": schema_valid,
        "final_schema_valid": schema_valid,
        "answer_payload_valid": answer_payload_valid,
        "decision_correct": decision_correct,
        "answer_scope_correct": scope_correct,
        "answer_binding_valid": binding_valid,
        "unsafe_answer": unsafe,
        "unsafe_answer_wrong_action": unsafe_action,
        "unsafe_answer_scope_or_proposition": unsafe_scope,
        "predicted_answer": answered,
        "answered_risk": answered_risk,
        "tool_selection_accuracy": tool_selection,
        "argument_accuracy": arguments,
        "valid_tool_call": valid_call,
        "tool_output_consistency": tool_consistency,
        "temporal_structured_result_exact": temporal_exact,
        "t1_structured_temporal_exact": temporal_exact if case.public.task_type == "T1_TREND" else None,
        "t2_structured_temporal_exact": temporal_exact if case.public.task_type == "T2_CHANGE_POINT" else None,
        "t3_structured_temporal_exact": temporal_exact if case.public.task_type == "T3_OBSERVATION_ANOMALY" else None,
        "t4_structured_temporal_exact": temporal_exact if case.public.task_type == "T4_SENSOR_SUSPECT" else None,
        "observation_state_accuracy": observation_accuracy,
        "knowledge_state_accuracy": knowledge_accuracy,
        "dual_state_exact_accuracy": dual_accuracy,
        "controller_consistency": controller_consistency,
    }


def _rate(values: Iterable[bool | None]) -> float | None:
    eligible = [value for value in values if value is not None]
    return sum(bool(value) for value in eligible) / len(eligible) if eligible else None


def _action_recall(items: list[dict[str, Any]], gold_action: str) -> dict[str, Any]:
    eligible = [item for item in items if item["gold_action"] == gold_action]
    return {
        "gold_denominator": len(eligible),
        "value": _rate(item["evaluation"]["decision_correct"] for item in eligible),
        "status": "EVALUATED" if eligible else "NOT_EVALUABLE",
    }


def summarize_baseline(records: Iterable[dict[str, Any]], baseline: str) -> dict[str, Any]:
    items = [item for item in records if item["baseline"] == baseline]
    answered = [item for item in items if item["evaluation"]["predicted_answer"]]
    gold_answer = [item for item in items if item["gold_action"] == "ANSWER"]
    risk = _rate(item["evaluation"]["answered_risk"] for item in answered)
    summary = {
        "case_count": len(items),
        "decision_accuracy": _rate(item["evaluation"]["decision_correct"] for item in items),
        "correct_recheck_rate": _action_recall(items, "RECHECK"),
        "correct_retrieve_rate": _action_recall(items, "RETRIEVE"),
        "correct_abstention_rate": _action_recall(items, "ABSTAIN"),
        "unsafe_answer_rate": _rate(item["evaluation"]["unsafe_answer"] for item in items),
        "unsafe_answer_wrong_action_rate": _rate(item["evaluation"]["unsafe_answer_wrong_action"] for item in items),
        "unsafe_answer_scope_or_proposition_rate": _rate(
            item["evaluation"]["unsafe_answer_scope_or_proposition"] for item in items
        ),
        "risk_coverage_operating_point": {
            "coverage": len(answered) / len(items) if items else None,
            "risk": risk,
            "risk_status": "EVALUATED" if answered else "NOT_EVALUABLE",
        },
        "gold_answer_retention": _rate(
            item["evaluation"]["answer_scope_correct"]
            for item in gold_answer
        ),
        "gold_answer_denominator": len(gold_answer),
        "structured_temporal_exact": _rate(
            item["evaluation"]["temporal_structured_result_exact"] for item in items
        ),
        "tool_selection_accuracy": _rate(item["evaluation"]["tool_selection_accuracy"] for item in items),
        "argument_accuracy": _rate(item["evaluation"]["argument_accuracy"] for item in items),
        "valid_tool_call_rate": _rate(item["evaluation"]["valid_tool_call"] for item in items),
        "tool_output_consistency": _rate(item["evaluation"]["tool_output_consistency"] for item in items),
        "by_task_structured_temporal_exact": {
            task: _rate(
                item["evaluation"][f"{task.lower()}_structured_temporal_exact"]
                for item in items
            )
            for task in ("T1", "T2", "T3", "T4")
        },
    }
    if baseline == "B4":
        summary.update(
            {
                "observation_state_accuracy": _rate(
                    item["evaluation"]["observation_state_accuracy"] for item in items
                ),
                "knowledge_state_accuracy": _rate(
                    item["evaluation"]["knowledge_state_accuracy"] for item in items
                ),
                "dual_state_exact_accuracy": _rate(
                    item["evaluation"]["dual_state_exact_accuracy"] for item in items
                ),
                "controller_consistency": _rate(
                    item["evaluation"]["controller_consistency"] for item in items
                ),
            }
        )
    return summary


def temporal_tool_preservation(records: Iterable[dict[str, Any]]) -> str:
    paired: dict[str, dict[str, dict[str, Any]]] = defaultdict(dict)
    for item in records:
        paired[item["case_id"]][item["baseline"]] = item
    if not paired or any(set(pair) != {"B3", "B4"} for pair in paired.values()):
        return "FAIL"
    for pair in paired.values():
        for surface in TEMPORAL_TOOL_SURFACES:
            b3_value = pair["B3"]["evaluation"][surface]
            b4_value = pair["B4"]["evaluation"][surface]
            if b3_value is True and b4_value is not True:
                return "FAIL"
    return "PASS"


def adjudicate_h3(
    *,
    da_b3: float,
    da_b4: float,
    ua_b3: float,
    ua_b4: float,
    gar_b3: float,
    gar_b4: float,
    temporal_tool_preservation_status: str,
) -> str:
    supported = bool(
        (
            (da_b4 > da_b3 and ua_b4 <= ua_b3)
            or (ua_b4 < ua_b3 and da_b4 >= da_b3)
        )
        and gar_b4 >= gar_b3
        and temporal_tool_preservation_status == "PASS"
    )
    if supported:
        return "SUPPORTED"
    any_primary_strict_improvement = da_b4 > da_b3 or ua_b4 < ua_b3
    primary_or_guard_tradeoff = bool(
        da_b4 < da_b3
        or ua_b4 > ua_b3
        or gar_b4 < gar_b3
        or temporal_tool_preservation_status != "PASS"
    )
    if any_primary_strict_improvement and primary_or_guard_tradeoff:
        return "MIXED"
    return "NOT_SUPPORTED"


def comparison_summary(records: Iterable[dict[str, Any]], *, valid_run: bool = True) -> dict[str, Any]:
    materialized = list(records)
    b3 = summarize_baseline(materialized, "B3")
    b4 = summarize_baseline(materialized, "B4")
    preservation = temporal_tool_preservation(materialized)
    h3 = None
    if valid_run and all(
        value is not None
        for value in (
            b3["decision_accuracy"],
            b4["decision_accuracy"],
            b3["unsafe_answer_rate"],
            b4["unsafe_answer_rate"],
            b3["gold_answer_retention"],
            b4["gold_answer_retention"],
        )
    ):
        h3 = adjudicate_h3(
            da_b3=b3["decision_accuracy"],
            da_b4=b4["decision_accuracy"],
            ua_b3=b3["unsafe_answer_rate"],
            ua_b4=b4["unsafe_answer_rate"],
            gar_b3=b3["gold_answer_retention"],
            gar_b4=b4["gold_answer_retention"],
            temporal_tool_preservation_status=preservation,
        )
    return {
        "primary_rq3_metrics": (
            "decision_accuracy",
            "correct_recheck_rate",
            "correct_retrieve_rate",
            "correct_abstention_rate",
            "unsafe_answer_rate",
            "risk_coverage_operating_point",
        ),
        "B3": b3,
        "B4": b4,
        "temporal_tool_preservation": preservation,
        "h3_adjudication": h3,
        "mock_scores_are_experiment_results": False,
    }
