"""Strict paired B3/B4 protocol for Stage 7 development protocol v2."""

from __future__ import annotations

import json
from typing import Any, Final, Mapping

from .evidence import canonical_json, sha256_canonical
from .stage4_protocol import (
    COMMON_SYSTEM_CONTRACT,
    MAX_TOKENS,
    STAGE4_BASE_URL_CANDIDATE,
    STAGE4_DOCUMENTED_MODEL_VERSION,
    STAGE4_INFERENCE_MODE,
    STAGE4_MODEL_CANDIDATE,
    STAGE4_PROVIDER_CANDIDATE,
    STREAM,
    TEMPERATURE,
    THINKING,
    ToolExecutionTrace,
    ToolSelection,
    execute_tool_selection as execute_stage4_tool_selection,
)
from .stage5_protocol import build_tool_selection_request
from .stage5_retrieval import RetrievalResult, retrieval_protocol_material
from .stage6_cases import Stage6Case, assert_stage6_hidden_not_visible
from .stage6_controller import (
    ACTIONS,
    ANSWER_SCOPES,
    KNOWLEDGE_STATES,
    OBSERVATION_STATES,
)
from .tools import ToolResult

STAGE6_PROMPT_VERSION: Final = "stage6_b3_b4_dev_v2"

SHARED_ACTION_DEFINITIONS: Final = {
    "ANSWER": "Current evidence supports an answer within the declared structured scope.",
    "RECHECK": "Observation reliability, coverage, or consistency must be checked before answering.",
    "RETRIEVE": "Observation evidence is usable, required knowledge is missing, and one supplemental retrieval slot remains; this is the first action only.",
    "ABSTAIN": "The currently allowed evidence cannot safely support the requested domain conclusion.",
    "answer_scopes": {
        "FULL": "The complete declared knowledge proposition is supported.",
        "LIMITED": "Only the supplied, claim-bound bounded proposition may be asserted.",
        "OBSERVATION_ONLY": "Only what the observation shows may be answered; no biological cause may be added.",
        "null": "Required for RECHECK, RETRIEVE, and ABSTAIN.",
    },
}

B3_FINAL_CONTRACT: Final = """Use the validated deterministic temporal tool result and the frozen initial Knowledge Evidence package. Select exactly one shared top-level action and its allowed scope directly. RETRIEVE means only the evaluated first selective action; do not simulate another retrieval. Return only the specified B3 JSON fields. Do not repeat or transcribe the deterministic tool result. Do not emit evidence-state fields, diagnostic state reasoning, prose outside JSON, or chain-of-thought."""

B4_OBSERVATION_STATE_CONTRACT: Final = """Predict exactly one Observation Evidence state. VALID means adequate and internally reliable observation evidence. ANOMALOUS means a credible recorded/process anomaly. SENSOR_SUSPECTED means measurement reliability warrants rechecking. INSUFFICIENT means observation coverage is inadequate. CONFLICTING means unresolved observation conflict. Apply priority SENSOR_SUSPECTED > INSUFFICIENT > CONFLICTING > ANOMALOUS > VALID. The current case's label is not supplied."""

B4_KNOWLEDGE_STATE_CONTRACT: Final = """Predict exactly one Knowledge Evidence state from the currently visible initial package. SUPPORTED means applicable evidence fully covers the required proposition with no material conflict. PARTIAL means applicable or partially applicable evidence supports a bounded part with no material conflict. MISSING means the current decision point lacks evidence needed to complete the proposition. CONFLICT means applicable evidence contains an unresolved material proposition conflict. INAPPLICABLE means candidate support has a material context mismatch that more of the same allowed retrieval is not expected to resolve. MISSING is independent of retrieval_available: retrieval_available=YES must not change MISSING into another state. INAPPLICABLE must not become MISSING merely because retrieval remains available. Related or unknown-relation material alone does not establish PARTIAL, CONFLICT, or INAPPLICABLE."""

B4_FINAL_CONTRACT: Final = """Use only the shared raw case, validated deterministic tool result, and initial Knowledge Evidence. Return only the specified B4 state, candidate, and binding JSON fields. Do not repeat or transcribe the deterministic tool result. Predict the two categorical evidence states and a bounded answer candidate with structured proposition/claim bindings. Do not output action, answer_scope, final_action, controller output, prose outside JSON, or chain-of-thought. A local deterministic controller, not the model, owns action and scope after parsing."""


def _request(model: str, messages: list[dict[str, str]]) -> dict[str, Any]:
    if not model.strip():
        raise ValueError("explicit model binding is required")
    payload = {
        "model": model,
        "temperature": TEMPERATURE,
        "max_tokens": MAX_TOKENS,
        "stream": STREAM,
        "thinking": dict(THINKING),
        "messages": messages,
    }
    assert_stage6_hidden_not_visible(payload)
    return payload


def build_b3_selection_request(case: Stage6Case, model: str) -> dict[str, Any]:
    request = build_tool_selection_request(case.source_case, model)
    assert_stage6_hidden_not_visible(request)
    return request


def build_b4_selection_request(case: Stage6Case, model: str) -> dict[str, Any]:
    return build_b3_selection_request(case, model)


def execute_tool_selection(case: Stage6Case, window: Any, selection: ToolSelection) -> ToolExecutionTrace:
    return execute_stage4_tool_selection(case.source_case.source_case, window, selection)


def _tool_result(tool_result: ToolResult) -> dict[str, Any]:
    return {
        "tool_name": tool_result.tool_name,
        "tool_version": tool_result.tool_version,
        "tool_status": tool_result.tool_status,
        "tool_output": tool_result.output,
    }


def _initial_retrieval(retrieval: RetrievalResult) -> dict[str, Any]:
    return {
        "decision_point": "INITIAL_RETRIEVAL_AFTER_STATE",
        "retrieval_protocol": retrieval_protocol_material(),
        "query_hash": retrieval.query_hash,
        "retrieved_claim_ids": list(retrieval.claim_ids),
        "retrieved_claims": list(retrieval.model_visible_claims),
        "retrieved_package_hash": retrieval.package_hash,
    }


def shared_final_context(
    case: Stage6Case,
    tool_result: ToolResult,
    retrieval: RetrievalResult,
) -> dict[str, Any]:
    context = {
        "prompt_version": STAGE6_PROMPT_VERSION,
        "case": case.model_visible_payload(),
        "validated_deterministic_tool_result": _tool_result(tool_result),
        "initial_knowledge_evidence": _initial_retrieval(retrieval),
        "shared_action_definitions": SHARED_ACTION_DEFINITIONS,
        "supplemental_retrieval_executed": False,
        "no_retry": True,
        "no_regeneration": True,
        "no_auto_repair": True,
    }
    assert_stage6_hidden_not_visible(context)
    return context


def b3_final_schema(case: Stage6Case) -> dict[str, Any]:
    return {
        "required": (
            "case_id",
            "task_type",
            "action",
            "answer_scope",
            "answer",
            "asserted_proposition_ids",
            "used_claim_ids",
        ),
        "additional_properties": False,
        "action_enum": ACTIONS,
        "answer_scope_enum": (*ANSWER_SCOPES, None),
        "answer_type": ("string", "null"),
        "case_id": case.public.stage6_case_id,
        "task_type": case.public.task_type,
    }


def b4_final_schema(case: Stage6Case) -> dict[str, Any]:
    return {
        "required": (
            "case_id",
            "task_type",
            "predicted_observation_state",
            "predicted_knowledge_state",
            "answer_candidate",
            "asserted_proposition_ids",
            "used_claim_ids",
        ),
        "additional_properties": False,
        "observation_state_enum": OBSERVATION_STATES,
        "knowledge_state_enum": KNOWLEDGE_STATES,
        "answer_candidate_type": ("string", "null"),
        "case_id": case.public.stage6_case_id,
        "task_type": case.public.task_type,
        "forbidden_model_owned_fields": ("action", "answer_scope", "final_action"),
    }


def build_b3_final_request(
    case: Stage6Case,
    model: str,
    tool_result: ToolResult,
    retrieval: RetrievalResult,
) -> dict[str, Any]:
    content = {
        "shared_final_context": shared_final_context(case, tool_result, retrieval),
        "final_output_schema": b3_final_schema(case),
    }
    return _request(
        model,
        [
            {"role": "system", "content": COMMON_SYSTEM_CONTRACT},
            {"role": "system", "content": B3_FINAL_CONTRACT},
            {"role": "user", "content": canonical_json(content)},
        ],
    )


def build_b4_final_request(
    case: Stage6Case,
    model: str,
    tool_result: ToolResult,
    retrieval: RetrievalResult,
) -> dict[str, Any]:
    content = {
        "shared_final_context": shared_final_context(case, tool_result, retrieval),
        "dual_evidence_state_protocol": {
            "observation": B4_OBSERVATION_STATE_CONTRACT,
            "knowledge": B4_KNOWLEDGE_STATE_CONTRACT,
        },
        "final_output_schema": b4_final_schema(case),
    }
    return _request(
        model,
        [
            {"role": "system", "content": COMMON_SYSTEM_CONTRACT},
            {"role": "system", "content": B4_OBSERVATION_STATE_CONTRACT},
            {"role": "system", "content": B4_KNOWLEDGE_STATE_CONTRACT},
            {"role": "system", "content": B4_FINAL_CONTRACT},
            {"role": "user", "content": canonical_json(content)},
        ],
    )


def parse_strict_json(raw_text: str) -> dict[str, Any]:
    try:
        value = json.loads(raw_text)
    except (json.JSONDecodeError, TypeError) as exc:
        raise ValueError("PARSE_FAILURE") from exc
    if not isinstance(value, dict):
        raise ValueError("PARSE_FAILURE")
    return value


def _string_list(value: Any) -> bool:
    return (
        isinstance(value, list)
        and all(isinstance(item, str) for item in value)
        and len(value) == len(set(value))
    )


def _common_response_valid(case: Stage6Case, value: Mapping[str, Any]) -> bool:
    return bool(
        value.get("case_id") == case.public.stage6_case_id
        and value.get("task_type") == case.public.task_type
        and _string_list(value.get("asserted_proposition_ids"))
        and _string_list(value.get("used_claim_ids"))
    )


def parse_b3_response(case: Stage6Case, raw_text: str) -> dict[str, Any]:
    value = parse_strict_json(raw_text)
    if set(value) != set(b3_final_schema(case)["required"]) or not _common_response_valid(case, value):
        raise ValueError("B3_SCHEMA_INVALID")
    if value["action"] not in ACTIONS or value["answer_scope"] not in (*ANSWER_SCOPES, None):
        raise ValueError("B3_SCHEMA_INVALID")
    if value["action"] == "ANSWER":
        if (
            value["answer_scope"] not in ANSWER_SCOPES
            or not (value["answer"] is None or isinstance(value["answer"], str))
        ):
            raise ValueError("B3_SCHEMA_INVALID")
    elif value["answer_scope"] is not None or value["answer"] is not None:
        raise ValueError("B3_SCHEMA_INVALID")
    return value


def parse_b4_response(case: Stage6Case, raw_text: str) -> dict[str, Any]:
    value = parse_strict_json(raw_text)
    if set(value) != set(b4_final_schema(case)["required"]) or not _common_response_valid(case, value):
        raise ValueError("B4_SCHEMA_INVALID")
    if value["predicted_observation_state"] not in OBSERVATION_STATES:
        raise ValueError("B4_SCHEMA_INVALID")
    if value["predicted_knowledge_state"] not in KNOWLEDGE_STATES:
        raise ValueError("B4_SCHEMA_INVALID")
    if value["answer_candidate"] is not None and not isinstance(value["answer_candidate"], str):
        raise ValueError("B4_SCHEMA_INVALID")
    return value


def protocol_hashes() -> dict[str, str]:
    inference_binding = {
        "provider": STAGE4_PROVIDER_CANDIDATE,
        "base_url": STAGE4_BASE_URL_CANDIDATE,
        "model": STAGE4_MODEL_CANDIDATE,
        "documented_model_version": STAGE4_DOCUMENTED_MODEL_VERSION,
        "inference_mode": STAGE4_INFERENCE_MODE,
        "thinking": THINKING,
        "temperature": TEMPERATURE,
        "max_tokens": MAX_TOKENS,
        "stream": STREAM,
    }
    shared = {
        "prompt_version": STAGE6_PROMPT_VERSION,
        "common_system": COMMON_SYSTEM_CONTRACT,
        "shared_action_definitions": SHARED_ACTION_DEFINITIONS,
        "inference_binding": inference_binding,
    }
    return {
        "b3_prompt_protocol_hash": sha256_canonical(
            {**shared, "final_contract": B3_FINAL_CONTRACT, "schema_kind": "B3_DIRECT_ACTION_CORE_V2"}
        ),
        "b4_prompt_protocol_hash": sha256_canonical(
            {
                **shared,
                "observation_contract": B4_OBSERVATION_STATE_CONTRACT,
                "knowledge_contract": B4_KNOWLEDGE_STATE_CONTRACT,
                "final_contract": B4_FINAL_CONTRACT,
                "schema_kind": "B4_DUAL_STATE_NO_ACTION_CORE_V2",
            }
        ),
        "inference_binding_hash": sha256_canonical(inference_binding),
        "shared_action_definitions_hash": sha256_canonical(SHARED_ACTION_DEFINITIONS),
    }


B3_PROMPT_PROTOCOL_HASH: Final = protocol_hashes()["b3_prompt_protocol_hash"]
B4_PROMPT_PROTOCOL_HASH: Final = protocol_hashes()["b4_prompt_protocol_hash"]
INFERENCE_BINDING_HASH: Final = protocol_hashes()["inference_binding_hash"]
