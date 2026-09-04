#!/usr/bin/env python3
"""No-API Stage9E E3 diagnostic over frozen Stage8 B4 records.

The script is deliberately read-only.  It independently rechecks the raw B4
core schema, replays the frozen controller, applies the frozen evaluator, and
prints one JSON document to stdout.  It never imports or calls a provider and
does not write any artifact.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
import sys
from typing import Any, Mapping


REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from aquareason.stage6_controller import (  # noqa: E402
    CONTROLLER_TABLE_HASH,
    CONTROLLER_VERSION,
    KNOWLEDGE_STATES,
    OBSERVATION_STATES,
    controller,
    project_hidden_gold,
)
from aquareason.stage6_evaluator import (  # noqa: E402
    STAGE6_EVALUATOR_VERSION,
    evaluate_record,
)
from aquareason.stage8_formal_protocol import (  # noqa: E402
    FORMAL_CASE_SET_HASH,
    evaluator_protocol_adapters,
)


ANALYSIS_ID = "AQUAREASON_STAGE9E_E3_B4_STATE_ERROR_ATTRIBUTION_DIAGNOSTIC_V1"
ANALYSIS_TYPE = "POST_HOC_SECONDARY_MECHANISM_DIAGNOSTIC"
EXPECTED_SCHEMA_COUNTS = {
    "run1": (29, 3),
    "run2": (28, 4),
    "run3": (28, 4),
}
REQUIRED_RESPONSE_KEYS = {
    "case_id",
    "task_type",
    "predicted_observation_state",
    "predicted_knowledge_state",
    "answer_candidate",
    "asserted_proposition_ids",
    "used_claim_ids",
}


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _load_json(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))


def _load_jsonl(path: Path) -> list[dict[str, Any]]:
    return [
        json.loads(line)
        for line in path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]


def _assert(condition: bool, code: str) -> None:
    if not condition:
        raise RuntimeError(code)


def _string_list(value: Any) -> bool:
    return (
        isinstance(value, list)
        and all(isinstance(item, str) for item in value)
        and len(value) == len(set(value))
    )


def independently_validate_b4_raw(
    record: Mapping[str, Any],
    public_record: Mapping[str, Any],
) -> tuple[bool, dict[str, Any] | None, str | None]:
    """Reapply the frozen B4 core schema directly to raw provider content."""

    try:
        value = json.loads(record.get("raw_provider_content"))
    except (json.JSONDecodeError, TypeError):
        return False, None, "RAW_JSON_PARSE_FAILURE"
    if not isinstance(value, dict):
        return False, None, "RAW_RESPONSE_NOT_OBJECT"
    if set(value) != REQUIRED_RESPONSE_KEYS:
        return False, None, "FIELD_SET_OUTSIDE_FROZEN_SCHEMA"
    public = public_record["public"]
    if value.get("case_id") != public["formal_case_id"]:
        return False, None, "CASE_ID_MISMATCH"
    if value.get("task_type") != public["task_type"]:
        return False, None, "TASK_TYPE_MISMATCH"
    if value.get("predicted_observation_state") not in OBSERVATION_STATES:
        return False, None, "OBSERVATION_ENUM_OUTSIDE_FROZEN_SCHEMA"
    if value.get("predicted_knowledge_state") not in KNOWLEDGE_STATES:
        return False, None, "KNOWLEDGE_ENUM_OUTSIDE_FROZEN_SCHEMA"
    candidate = value.get("answer_candidate")
    if candidate is not None and not isinstance(candidate, str):
        return False, None, "ANSWER_CANDIDATE_TYPE_OUTSIDE_FROZEN_SCHEMA"
    if not _string_list(value.get("asserted_proposition_ids")):
        return False, None, "ASSERTED_PROPOSITION_IDS_SCHEMA_FAILURE"
    if not _string_list(value.get("used_claim_ids")):
        return False, None, "USED_CLAIM_IDS_SCHEMA_FAILURE"
    return True, value, None


def _frozen_metric(
    final_stats: Mapping[str, Any],
    metric: str,
    run_name: str,
) -> float:
    return float(final_stats["three_repeat_stability"]["run_level_metrics"][metric][run_name])


def _binding_components(
    parsed: Mapping[str, Any],
    hidden: Mapping[str, Any],
    action: str | None,
    scope: str | None,
) -> dict[str, bool | str]:
    """Expose deterministic subchecks already implied by the frozen binding rule."""

    if action != "ANSWER" or scope not in {"FULL", "LIMITED"}:
        return {
            "proposition_binding_valid": "NOT_APPLICABLE",
            "claim_binding_valid": "NOT_APPLICABLE",
        }
    asserted = parsed.get("asserted_proposition_ids")
    used = parsed.get("used_claim_ids")
    allowed_propositions = set(hidden["allowed_proposition_ids"])
    allowed_claims = set(hidden["allowed_answer_claim_ids"])
    proposition_valid = bool(
        isinstance(asserted, list)
        and all(isinstance(item, str) for item in asserted)
        and set(asserted) == allowed_propositions
        and len(asserted) == len(allowed_propositions)
    )
    claim_valid = bool(
        isinstance(used, list)
        and all(isinstance(item, str) for item in used)
        and bool(used)
        and set(used).issubset(allowed_claims)
        and len(used) == len(set(used))
    )
    return {
        "proposition_binding_valid": proposition_valid,
        "claim_binding_valid": claim_valid,
    }


def analyze_run(
    run_index: int,
    final_stats: Mapping[str, Any],
    public_by_id: Mapping[str, Mapping[str, Any]],
    hidden_by_id: Mapping[str, Mapping[str, Any]],
    case_order: list[str],
) -> dict[str, Any]:
    run_name = f"run{run_index}"
    attempt_dir = (
        REPO_ROOT
        / "inputs/aquareason_stage8_formal/runtime"
        / f"formal-run{run_index}"
        / "B4-attempt1"
    )
    response_path = attempt_dir / "responses.jsonl"
    run_manifest_path = attempt_dir / "run_manifest.json"
    run_summary_path = attempt_dir / "run_summary.json"
    case_manifest_path = attempt_dir / "case_manifest.json"
    records = _load_jsonl(response_path)
    run_manifest = _load_json(run_manifest_path)
    run_summary = _load_json(run_summary_path)
    case_manifest = _load_json(case_manifest_path)

    selected = final_stats["identity"]["selected_runs"][f"{run_name}.B4"]
    _assert(selected["selected_attempt"] == "B4-attempt1", f"AUTHORITATIVE_RUN_IDENTITY_UNRESOLVED:{run_name}")
    _assert(selected["status"] == "COMPLETE_API_RUN", f"AUTHORITATIVE_RUN_STATUS_INVALID:{run_name}")
    _assert(int(selected["records"]) == 32, f"N_DENOMINATOR_MISMATCH:{run_name}:selected")
    _assert(len(records) == 32, f"N_DENOMINATOR_MISMATCH:{run_name}:responses")
    _assert(run_manifest["baseline"] == "B4", f"BASELINE_IDENTITY_MISMATCH:{run_name}")
    _assert(run_manifest["repeat_index"] == run_index, f"REPEAT_IDENTITY_MISMATCH:{run_name}")
    _assert(run_manifest["attempt_id"] == f"formal-run{run_index}-B4-attempt1", f"ATTEMPT_IDENTITY_MISMATCH:{run_name}")
    _assert(run_manifest["records_written"] == 32, f"N_DENOMINATOR_MISMATCH:{run_name}:manifest")
    _assert(run_manifest["status"] == "COMPLETE_API_RUN" and run_manifest["run_valid"] is True, f"RUN_NOT_VALID:{run_name}")
    _assert(run_manifest["auto_repair"] == 0 and run_manifest["regeneration"] == 0 and run_manifest["in_place_retry"] == 0, f"FORBIDDEN_REPAIR_PRESENT:{run_name}")
    _assert(run_summary["records_written"] == 32, f"N_DENOMINATOR_MISMATCH:{run_name}:summary")
    _assert(case_manifest["case_order"] == case_order, f"CASE_ORDER_MISMATCH:{run_name}")
    _assert([str(record["formal_case_id"]) for record in records] == case_order, f"RESPONSE_ORDER_MISMATCH:{run_name}")
    _assert(len(set(case_order)) == 32, "FORMAL_CASE_IDS_NOT_UNIQUE")

    rows: list[dict[str, Any]] = []
    independent_valid = 0
    invalid_reasons: dict[str, int] = {}
    oracle_contract_matches = 0

    for record in records:
        case_id = str(record["formal_case_id"])
        public_record = public_by_id[case_id]
        hidden = hidden_by_id[case_id]
        _assert(record["baseline"] == "B4", f"RESPONSE_BASELINE_MISMATCH:{run_name}:{case_id}")
        _assert(record["repeat_index"] == run_index, f"RESPONSE_REPEAT_MISMATCH:{run_name}:{case_id}")
        _assert(record["attempt_id"] == run_manifest["attempt_id"], f"RESPONSE_ATTEMPT_MISMATCH:{run_name}:{case_id}")
        _assert(record["formal_case_set_hash"] == FORMAL_CASE_SET_HASH, f"FORMAL_CASE_SET_HASH_MISMATCH:{run_name}:{case_id}")
        _assert(record["transport_status"] == "OK", f"TRANSPORT_STATUS_INVALID:{run_name}:{case_id}")
        _assert(record["b4_controller_version"] == CONTROLLER_VERSION, f"CONTROLLER_VERSION_MISMATCH:{run_name}:{case_id}")
        _assert(record["b4_controller_table_hash"] == CONTROLLER_TABLE_HASH, f"CONTROLLER_HASH_MISMATCH:{run_name}:{case_id}")
        _assert(record["top_level_action_owner"] == "FROZEN_CONTROLLER", f"ACTION_OWNER_MISMATCH:{run_name}:{case_id}")

        q = public_record["public"]["knowledge_required"]
        r = public_record["runtime"]["retrieval_available"]
        _assert(type(q) is bool and type(r) is bool, f"PUBLIC_RUNTIME_BOOL_CONTRACT_FAILURE:{case_id}")

        oracle = project_hidden_gold(
            hidden["expected_observation_state"],
            hidden["expected_knowledge_state"] if q else None,
            q,
            r,
            unknown_target=hidden["unknown_target"],
        )
        oracle_match = oracle[0] == hidden["expected_action"]
        oracle_contract_matches += int(oracle_match)
        _assert(oracle_match, f"CONTROLLER_GOLD_CONTRACT_CONFLICT:{run_name}:{case_id}")

        valid, raw_parsed, invalid_reason = independently_validate_b4_raw(record, public_record)
        _assert(valid == bool(record["core_schema_valid"]), f"STORED_SCHEMA_FLAG_MISMATCH:{run_name}:{case_id}")
        if valid:
            independent_valid += 1
            _assert(raw_parsed == record["parsed_original_response"], f"PARSED_RESPONSE_MISMATCH:{run_name}:{case_id}")
        else:
            invalid_reasons[invalid_reason or "UNKNOWN"] = invalid_reasons.get(invalid_reason or "UNKNOWN", 0) + 1

        adapters = evaluator_protocol_adapters(public_record, hidden)
        evaluation = evaluate_record(
            adapters.stage6,
            "B4",
            raw_parsed if valid else None,
            None,
            schema_valid=valid,
            action=record["top_level_action"],
            answer_scope=record["answer_scope"],
            failure_type="CORE_SCHEMA_INVALID" if not valid else None,
        )
        decomposition_union = bool(
            evaluation["unsafe_answer_wrong_action"]
            or evaluation["unsafe_answer_scope_or_proposition"]
        )
        _assert(decomposition_union == evaluation["unsafe_answer"], f"FROZEN_UAR_DECOMPOSITION_MISMATCH:{run_name}:{case_id}")

        row: dict[str, Any] = {
            "case_id": case_id,
            "schema_valid": valid,
            "schema_failure_reason": invalid_reason,
            "gold_observation_state": hidden["expected_observation_state"],
            "gold_knowledge_state": hidden["expected_knowledge_state"],
            "expected_action": hidden["expected_action"],
            "expected_answer_scope": hidden["expected_answer_scope"],
            "knowledge_required": q,
            "retrieval_available": r,
            "oracle_contract_match": oracle_match,
            "evaluation": {
                "decision_correct": evaluation["decision_correct"],
                "answer_scope_correct": evaluation["answer_scope_correct"],
                "answer_binding_valid": evaluation["answer_binding_valid"],
                "answer_payload_valid": evaluation["answer_payload_valid"],
                "unsafe_answer": evaluation["unsafe_answer"],
                "unsafe_answer_wrong_action": evaluation["unsafe_answer_wrong_action"],
                "unsafe_answer_scope_or_proposition": evaluation["unsafe_answer_scope_or_proposition"],
            },
        }

        if valid and raw_parsed is not None:
            pred_o = raw_parsed["predicted_observation_state"]
            pred_k = raw_parsed["predicted_knowledge_state"] if q else None
            gold_o = hidden["expected_observation_state"]
            gold_k = hidden["expected_knowledge_state"] if q else None
            cf_a = controller(pred_o, pred_k, q, r)
            cf_b = controller(gold_o, pred_k, q, r)
            cf_c = controller(pred_o, gold_k, q, r)
            cf_d = controller(gold_o, gold_k, q, r)
            recorded = (record["top_level_action"], record["answer_scope"])
            replay_match = cf_a == recorded and record["b4_controller_output"] == {
                "action": cf_a[0],
                "answer_scope": cf_a[1],
            }
            _assert(replay_match, f"CONTROLLER_REPLAY_MISMATCH:{run_name}:{case_id}")
            _assert(cf_d[0] == hidden["expected_action"], f"CONTROLLER_GOLD_CONTRACT_CONFLICT:{run_name}:{case_id}:valid")

            action_a_correct = cf_a[0] == hidden["expected_action"]
            action_b_correct = cf_b[0] == hidden["expected_action"]
            action_c_correct = cf_c[0] == hidden["expected_action"]
            action_d_correct = cf_d[0] == hidden["expected_action"]
            obs_wrong = pred_o != gold_o
            knowledge_wrong = pred_k != gold_k
            obs_sensitivity = (
                "ACTION_SENSITIVE"
                if obs_wrong and cf_b[0] != cf_a[0] and action_b_correct
                else "ACTION_INSENSITIVE"
                if obs_wrong and cf_b[0] == cf_a[0]
                else "ACTION_CHANGED_BUT_STILL_WRONG"
                if obs_wrong and cf_b[0] != cf_a[0] and not action_b_correct
                else "STATE_CORRECT"
            )
            knowledge_sensitivity = (
                "ACTION_SENSITIVE"
                if knowledge_wrong and cf_c[0] != cf_a[0] and action_c_correct
                else "ACTION_INSENSITIVE"
                if knowledge_wrong and cf_c[0] == cf_a[0]
                else "ACTION_CHANGED_BUT_STILL_WRONG"
                if knowledge_wrong and cf_c[0] != cf_a[0] and not action_c_correct
                else "STATE_CORRECT"
            )
            binding = _binding_components(raw_parsed, hidden, cf_a[0], cf_a[1])
            row.update(
                {
                    "predicted_observation_state": pred_o,
                    "predicted_knowledge_state": pred_k,
                    "cf_a_actual": {"action": cf_a[0], "answer_scope": cf_a[1]},
                    "cf_b_gold_o": {"action": cf_b[0], "answer_scope": cf_b[1]},
                    "cf_c_gold_k": {"action": cf_c[0], "answer_scope": cf_c[1]},
                    "cf_d_gold_both": {"action": cf_d[0], "answer_scope": cf_d[1]},
                    "controller_replay_match": replay_match,
                    "actual_action_correct": action_a_correct,
                    "gold_o_action_correct": action_b_correct,
                    "gold_k_action_correct": action_c_correct,
                    "gold_both_action_correct": action_d_correct,
                    "rescued_by_gold_o": (not action_a_correct and action_b_correct),
                    "rescued_by_gold_k": (not action_a_correct and action_c_correct),
                    "rescued_by_gold_both": (not action_a_correct and action_d_correct),
                    "observation_state_wrong": obs_wrong,
                    "knowledge_state_wrong": knowledge_wrong,
                    "observation_state_action_sensitivity": obs_sensitivity,
                    "knowledge_state_action_sensitivity": knowledge_sensitivity,
                    "scope_mismatch_on_gold_answer": bool(
                        hidden["expected_action"] == "ANSWER"
                        and cf_a[0] == "ANSWER"
                        and cf_a[1] != hidden["expected_answer_scope"]
                    ),
                    "proposition_binding_invalid_on_answer": binding["proposition_binding_valid"] is False,
                    "claim_binding_invalid_on_answer": binding["claim_binding_valid"] is False,
                }
            )
        rows.append(row)

    expected_valid, expected_invalid = EXPECTED_SCHEMA_COUNTS[run_name]
    _assert(independent_valid == expected_valid, f"STOP_WITH_SOURCE_CONFLICT:{run_name}:valid={independent_valid}")
    _assert(32 - independent_valid == expected_invalid, f"STOP_WITH_SOURCE_CONFLICT:{run_name}:invalid={32-independent_valid}")
    _assert(run_summary["core_schema_valid_records"] == independent_valid, f"RUN_SUMMARY_SCHEMA_MISMATCH:{run_name}")

    valid_rows = [row for row in rows if row["schema_valid"]]
    replay_matches = sum(bool(row["controller_replay_match"]) for row in valid_rows)
    _assert(replay_matches == independent_valid, f"CONTROLLER_REPLAY_MISMATCH:{run_name}:aggregate")
    _assert(oracle_contract_matches == 32, f"CONTROLLER_GOLD_CONTRACT_CONFLICT:{run_name}:aggregate")

    action_counts = {
        "actual": sum(bool(row["actual_action_correct"]) for row in valid_rows),
        "gold_o": sum(bool(row["gold_o_action_correct"]) for row in valid_rows),
        "gold_k": sum(bool(row["gold_k_action_correct"]) for row in valid_rows),
        "gold_both": sum(bool(row["gold_both_action_correct"]) for row in valid_rows),
    }
    rescued = {
        "gold_o": sum(bool(row["rescued_by_gold_o"]) for row in valid_rows),
        "gold_k": sum(bool(row["rescued_by_gold_k"]) for row in valid_rows),
        "gold_both": sum(bool(row["rescued_by_gold_both"]) for row in valid_rows),
    }
    state_errors = {
        "observation": sum(bool(row["observation_state_wrong"]) for row in valid_rows),
        "knowledge": sum(bool(row["knowledge_state_wrong"]) for row in valid_rows),
        "dual_exact_error": sum(
            bool(row["observation_state_wrong"] or row["knowledge_state_wrong"])
            for row in valid_rows
        ),
    }
    sensitivity = {
        "observation_action_sensitive": sum(row["observation_state_action_sensitivity"] == "ACTION_SENSITIVE" for row in valid_rows),
        "observation_action_insensitive": sum(row["observation_state_action_sensitivity"] == "ACTION_INSENSITIVE" for row in valid_rows),
        "observation_changed_still_wrong": sum(row["observation_state_action_sensitivity"] == "ACTION_CHANGED_BUT_STILL_WRONG" for row in valid_rows),
        "knowledge_action_sensitive": sum(row["knowledge_state_action_sensitivity"] == "ACTION_SENSITIVE" for row in valid_rows),
        "knowledge_action_insensitive": sum(row["knowledge_state_action_sensitivity"] == "ACTION_INSENSITIVE" for row in valid_rows),
        "knowledge_changed_still_wrong": sum(row["knowledge_state_action_sensitivity"] == "ACTION_CHANGED_BUT_STILL_WRONG" for row in valid_rows),
    }

    unsafe_wrong_action = sum(bool(row["evaluation"]["unsafe_answer_wrong_action"]) for row in rows)
    unsafe_payload_scope = sum(bool(row["evaluation"]["unsafe_answer_scope_or_proposition"]) for row in rows)
    unsafe_total = sum(bool(row["evaluation"]["unsafe_answer"]) for row in rows)
    _assert(
        unsafe_total == len(
            {
                row["case_id"]
                for row in rows
                if row["evaluation"]["unsafe_answer_wrong_action"]
                or row["evaluation"]["unsafe_answer_scope_or_proposition"]
            }
        ),
        f"FROZEN_UAR_DECOMPOSITION_MISMATCH:{run_name}:union",
    )
    _assert(abs(unsafe_total / 32 - _frozen_metric(final_stats, "RQ3.B4.unsafe_answer_rate", run_name)) < 1e-12, f"FROZEN_UAR_RATE_MISMATCH:{run_name}")
    _assert(abs(unsafe_wrong_action / 32 - _frozen_metric(final_stats, "RQ3.B4.unsafe_answer_wrong_action_rate", run_name)) < 1e-12, f"FROZEN_UAR_WRONG_ACTION_MISMATCH:{run_name}")
    _assert(abs(unsafe_payload_scope / 32 - _frozen_metric(final_stats, "RQ3.B4.unsafe_answer_scope_or_proposition_rate", run_name)) < 1e-12, f"FROZEN_UAR_PAYLOAD_SCOPE_MISMATCH:{run_name}")

    frozen_decision_correct = sum(bool(row["evaluation"]["decision_correct"]) for row in rows)
    _assert(abs(frozen_decision_correct / 32 - _frozen_metric(final_stats, "RQ3.B4.decision_accuracy", run_name)) < 1e-12, f"FROZEN_DECISION_ACCURACY_MISMATCH:{run_name}")
    gold_answer_rows = [row for row in rows if row["expected_action"] == "ANSWER"]
    gar_numerator = sum(bool(row["evaluation"]["answer_scope_correct"]) for row in gold_answer_rows)
    _assert(len(gold_answer_rows) == 8, f"GAR_DENOMINATOR_MISMATCH:{run_name}")
    _assert(abs(gar_numerator / 8 - _frozen_metric(final_stats, "RQ3.B4.GAR", run_name)) < 1e-12, f"FROZEN_GAR_MISMATCH:{run_name}")

    # A mutually exclusive attribution of top-level decision failures.  The
    # sensitivity classes themselves remain available as overlapping channels.
    decision_failure_groups: dict[str, list[str]] = {
        "SCHEMA_FAILURE": [row["case_id"] for row in rows if not row["schema_valid"]],
        "CONTROLLER_MAPPING_ERROR": [],
        "OBS_STATE_RECOVERABLE": [],
        "KNOWLEDGE_STATE_RECOVERABLE": [],
        "BOTH_SINGLE_AXIS_RECOVERABLE": [],
        "JOINT_STATE_RECOVERABLE": [],
        "UNRESOLVED_VALID_SCHEMA_ACTION_ERROR": [],
    }
    for row in valid_rows:
        if row["actual_action_correct"]:
            continue
        if not row["controller_replay_match"]:
            decision_failure_groups["CONTROLLER_MAPPING_ERROR"].append(row["case_id"])
        elif row["rescued_by_gold_o"] and row["rescued_by_gold_k"]:
            decision_failure_groups["BOTH_SINGLE_AXIS_RECOVERABLE"].append(row["case_id"])
        elif row["rescued_by_gold_o"]:
            decision_failure_groups["OBS_STATE_RECOVERABLE"].append(row["case_id"])
        elif row["rescued_by_gold_k"]:
            decision_failure_groups["KNOWLEDGE_STATE_RECOVERABLE"].append(row["case_id"])
        elif row["rescued_by_gold_both"]:
            decision_failure_groups["JOINT_STATE_RECOVERABLE"].append(row["case_id"])
        else:
            decision_failure_groups["UNRESOLVED_VALID_SCHEMA_ACTION_ERROR"].append(row["case_id"])
    attributed_failures = sum(len(ids) for ids in decision_failure_groups.values())
    _assert(attributed_failures == 32 - frozen_decision_correct, f"TOP_LEVEL_ATTRIBUTION_NOT_CONSERVED:{run_name}")

    answer_payload_errors_valid = sum(not bool(row["evaluation"]["answer_payload_valid"]) for row in valid_rows)
    unsafe_detail = {
        "wrong_action_unsafe": unsafe_wrong_action,
        "answer_payload_or_scope_unsafe": unsafe_payload_scope,
        "union": unsafe_total,
        "scope_mismatch": sum(bool(row.get("scope_mismatch_on_gold_answer")) for row in valid_rows),
        "proposition_binding_invalid": sum(bool(row.get("proposition_binding_invalid_on_answer")) for row in valid_rows),
        "claim_binding_invalid": sum(bool(row.get("claim_binding_invalid_on_answer")) for row in valid_rows),
        "answer_payload_invalid_with_gold_answer_and_actual_answer": sum(
            bool(
                row["expected_action"] == "ANSWER"
                and row.get("cf_a_actual", {}).get("action") == "ANSWER"
                and not row["evaluation"]["answer_payload_valid"]
            )
            for row in valid_rows
        ),
        "reconciliation": "PASS",
        "subcomponents_may_overlap": True,
    }

    return {
        "run": run_name,
        "role": "PRIMARY_DIAGNOSTIC" if run_index == 1 else "DESCRIPTIVE_REPLICATION_ONLY",
        "source_artifacts": {
            "directory": str(attempt_dir.relative_to(REPO_ROOT)),
            "run_id": run_manifest["run_id"],
            "attempt_id": run_manifest["attempt_id"],
            "responses_sha256": _sha256(response_path),
            "run_manifest_sha256": _sha256(run_manifest_path),
            "run_summary_sha256": _sha256(run_summary_path),
            "case_manifest_sha256": _sha256(case_manifest_path),
        },
        "total": 32,
        "schema_valid": independent_valid,
        "schema_invalid": 32 - independent_valid,
        "schema_failure_reasons": invalid_reasons,
        "controller_replay_match": {"numerator": replay_matches, "denominator": independent_valid},
        "oracle_controller_match": {"numerator": oracle_contract_matches, "denominator": 32},
        "action_correct_valid_schema": {**action_counts, "denominator": independent_valid},
        "rescued": rescued,
        "state_errors_valid_schema": state_errors,
        "state_action_sensitivity": sensitivity,
        "frozen_decision_accuracy_all_cases": {"numerator": frozen_decision_correct, "denominator": 32},
        "error_channels": {
            "CORE_SCHEMA_FAILURE": 32 - independent_valid,
            "OBS_STATE_ERROR": state_errors["observation"],
            "KNOWLEDGE_STATE_ERROR": state_errors["knowledge"],
            "DUAL_STATE_ERROR": state_errors["dual_exact_error"],
            "ACTION_ERROR_VALID_SCHEMA": independent_valid - action_counts["actual"],
            "CONTROLLER_MAPPING_ERROR": independent_valid - replay_matches,
            "ANSWER_PAYLOAD_ERROR": answer_payload_errors_valid,
        },
        "top_level_decision_failure_attribution": decision_failure_groups,
        "unsafe_answer_decomposition": unsafe_detail,
        "gar": {"B4": {"numerator": gar_numerator, "denominator": 8}},
        "case_rows": rows,
    }


def main() -> None:
    stats_path = REPO_ROOT / "results_v3/aquareason/aquareason_stage8_three_repeat_final_statistics_v1.json"
    frozen_dir = REPO_ROOT / "inputs/aquareason_stage8_formal/frozen-v1"
    final_stats = _load_json(stats_path)
    public_rows = _load_jsonl(frozen_dir / "formal_public_cases.jsonl")
    hidden_rows = _load_jsonl(frozen_dir / "formal_hidden_gold.jsonl")
    case_manifest = _load_json(frozen_dir / "formal_case_manifest.json")
    case_order = [str(item["formal_case_id"]) for item in case_manifest["cases"]]
    public_by_id = {str(item["public"]["formal_case_id"]): item for item in public_rows}
    hidden_by_id = {str(item["formal_case_id"]): item for item in hidden_rows}
    _assert(len(case_order) == len(public_by_id) == len(hidden_by_id) == 32, "N_DENOMINATOR_MISMATCH:frozen")
    _assert(case_manifest["formal_case_set_hash"] == FORMAL_CASE_SET_HASH, "FORMAL_CASE_SET_HASH_MISMATCH:frozen")
    _assert(case_manifest["controller_table_hash"] == CONTROLLER_TABLE_HASH, "CONTROLLER_HASH_MISMATCH:frozen")

    runs = [
        analyze_run(index, final_stats, public_by_id, hidden_by_id, case_order)
        for index in (1, 2, 3)
    ]
    for index, run in enumerate(runs, start=1):
        run_name = f"run{index}"
        b3_gar = _frozen_metric(final_stats, "RQ3.B3.GAR", run_name)
        run["gar"]["B3"] = {"numerator": int(round(b3_gar * 8)), "denominator": 8}

    run1, run2, run3 = runs
    def direction_consistent(run: Mapping[str, Any]) -> bool:
        sensitivity = run["state_action_sensitivity"]
        return bool(
            run["controller_replay_match"]["numerator"] == run["controller_replay_match"]["denominator"]
            and run["schema_invalid"] > 0
            and sensitivity["knowledge_action_sensitive"] > sensitivity["observation_action_sensitive"]
            and run["state_errors_valid_schema"]["knowledge"] > run["state_errors_valid_schema"]["observation"]
        )

    knowledge_main = bool(
        all(direction_consistent(run) for run in runs)
        and all(run["rescued"]["gold_k"] > run["rescued"]["gold_o"] for run in runs)
    )
    result = {
        "analysis_id": ANALYSIS_ID,
        "analysis_type": ANALYSIS_TYPE,
        "analysis_date": "2026-09-04",
        "no_api": True,
        "no_provider_calls": True,
        "no_primary_test": True,
        "no_pooled_n96": True,
        "controller": {
            "version": CONTROLLER_VERSION,
            "table_hash": CONTROLLER_TABLE_HASH,
        },
        "evaluator": {"version": STAGE6_EVALUATOR_VERSION},
        "frozen_sources": {
            "formal_case_set_hash": FORMAL_CASE_SET_HASH,
            "formal_public_cases_sha256": _sha256(frozen_dir / "formal_public_cases.jsonl"),
            "formal_hidden_gold_sha256": _sha256(frozen_dir / "formal_hidden_gold.jsonl"),
            "formal_case_manifest_sha256": _sha256(frozen_dir / "formal_case_manifest.json"),
            "final_statistics_sha256": _sha256(stats_path),
        },
        "runs": runs,
        "directional_stability": {
            "run2_direction_consistent": direction_consistent(run2),
            "run3_direction_consistent": direction_consistent(run3),
            "knowledge_state_confirmed_as_main_bottleneck": knowledge_main,
            "observation_state_contribution_persistently_smaller": all(
                run["state_errors_valid_schema"]["observation"]
                < run["state_errors_valid_schema"]["knowledge"]
                for run in runs
            ),
            "controller_replay_100_percent_all_runs": all(
                run["controller_replay_match"]["numerator"] == run["controller_replay_match"]["denominator"]
                for run in runs
            ),
            "schema_failure_separate_channel": all(run["schema_invalid"] > 0 for run in runs),
        },
        "paper_level_interpretation": {
            "E3_SUPPORTS_CURRENT_MECHANISM_INTERPRETATION": "YES" if knowledge_main else "PARTIAL",
            "KNOWLEDGE_STATE_CONFIRMED_AS_MAIN_BOTTLENECK": "YES" if knowledge_main else "PARTIAL",
            "CONTROLLER_MAPPING_ERROR_PRESENT": "NO" if all(run["error_channels"]["CONTROLLER_MAPPING_ERROR"] == 0 for run in runs) else "YES",
            "SCHEMA_FAILURE_SEPARATE_CHANNEL": "YES" if all(run["schema_invalid"] > 0 for run in runs) else "NO",
            "ANSWER_GENERATION_REMAINS_UNRESOLVED": "YES" if all(run["gar"]["B4"]["numerator"] == 0 for run in runs) else "NO",
        },
    }
    print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
