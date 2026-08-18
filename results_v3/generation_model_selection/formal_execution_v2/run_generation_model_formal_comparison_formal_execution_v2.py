#!/usr/bin/env python3
"""V2 candidate-only formal execution adapter; current authorization is fail-closed."""
from __future__ import annotations

import ast
import hashlib
import importlib.util
import json
import os
import pathlib
import socket
import ssl
import sys
import time
import urllib.error
import urllib.request
import uuid
from datetime import datetime, timezone
from typing import Any, Callable

ROOT = pathlib.Path(__file__).resolve().parents[3]
GENERATION_SELECTION_DIR = ROOT / "results_v3/generation_model_selection"
HERE = pathlib.Path(__file__).resolve().parent
RUNNER_PATH = pathlib.Path(__file__).resolve()
EXECUTION_PACKAGE_PATH = HERE / "generation_model_formal_comparison_execution_package_v2.json"
PREAUTHORIZATION_PATH = HERE / "generation_model_formal_comparison_preauthorization_candidate_v2.json"
AUTHORITY_APPROVAL_ATTESTATION_PATH = HERE / "generation_model_formal_comparison_authority_approval_attestation_v2.json"
PREAUTHORIZATION_SEAL_PATH = HERE / "generation_model_formal_comparison_preauthorization_seal_v2.json"
SUCCESSOR_DIR = GENERATION_SELECTION_DIR / "minimal_successor_v1"
SUCCESSOR_RUNNER_PATH = SUCCESSOR_DIR / "run_generation_model_formal_comparison_minimal_successor_v1.py"
SUCCESSOR_AUTHORITY_PATH = SUCCESSOR_DIR / "generation_model_formal_comparison_minimal_successor_package_binding_authority_v1.json"
SUCCESSOR_CASES_PATH = SUCCESSOR_DIR / "generation_model_formal_comparison_minimal_successor_conformance_cases_v1.jsonl"

EXPECTED_MODELS = (
    "Qwen/Qwen3.6-35B-A3B",
    "deepseek-ai/DeepSeek-V4-Flash",
    "moonshotai/Kimi-K2.7-Code",
)
EXPECTED_QUESTION_IDS = (
    "R2Q-DEV-001", "R2Q-DEV-002", "R2Q-DEV-004", "R2Q-DEV-005",
    "R2Q-DEV-010", "R2Q-DEV-011", "R2Q-DEV-012", "R2Q-DEV-013",
    "R2Q-DEV-014", "R2Q-DEV-017", "R2Q-DEV-020", "R2Q-DEV-024",
)
EXPECTED_GUARDED_ENTRIES = (
    "evaluate_guarded", "projection_check_guarded", "future_formal_diagnostic_guarded",
)
EXECUTION_PACKAGE_SHA256 = "1871ee3c81986287569baee6859503bee028537c6081daff07a2a03973009bd8"
PREDECESSOR_EXECUTION_PACKAGE_SHA256 = "aa273dcf55b15d25feeb065fddef85f6cd3fe1ca96eab09593a8d67166b9c8e9"
SUCCESSOR_AUTHORITY_SHA256 = "c7491dc3e37cb61211e59a0e4442ff4223fc061337601ef62bcba87def416f50"
SUCCESSOR_AUTHORITY_ID = "MINIMAL_SUCCESSOR_DECISION_V2_PACKAGE_BINDING_AUTHORITY"
SUCCESSOR_AUTHORITY_VERSION = "1"
APPROVAL_SCOPE = "MINIMAL_SUCCESSOR_GUARDED_ENTRY_USE_FOR_FORMAL_EXECUTION_V2"
APPROVAL_ATTESTATION_ID = "GENERATION_MODEL_FORMAL_COMPARISON_AUTHORITY_APPROVAL_ATTESTATION_V2"
PREAUTHORIZATION_SEAL_ID = "GENERATION_MODEL_FORMAL_COMPARISON_PREAUTHORIZATION_SEAL_V2"
REPEATS = 3
MAX_GENERATION_CALLS = 108
RETRY = 0
REGENERATION = 0
MAX_RESPONSE_BYTES = 8 * 1024 * 1024
REQUEST_TIMEOUT_SECONDS = 180
API_CALLS = 0
NETWORK_REQUESTS = 0


def canonical_json(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def canonical_hash(value: Any) -> str:
    return sha256_bytes(canonical_json(value).encode("utf-8"))


def _read_json(path: pathlib.Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError("JSON_OBJECT_REQUIRED")
    return value


def _load_successor() -> Any:
    spec = importlib.util.spec_from_file_location("minimal_successor_formal_execution_binding_v2", SUCCESSOR_RUNNER_PATH)
    if spec is None or spec.loader is None:
        raise ValueError("MINIMAL_SUCCESSOR_IMPORT_FAILED")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    if tuple(module.__all__) != EXPECTED_GUARDED_ENTRIES:
        raise ValueError("GUARDED_ENTRY_ALLOWLIST_MISMATCH")
    return module


def _expected_schedule() -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for model_id in EXPECTED_MODELS:
        for question_id in EXPECTED_QUESTION_IDS:
            for repeat_index in range(1, REPEATS + 1):
                rows.append({
                    "schedule_index": len(rows) + 1,
                    "model_id": model_id,
                    "question_id": question_id,
                    "repeat_index": repeat_index,
                })
    return rows


def _payload_for_question(package: dict[str, Any], question_id: str) -> dict[str, Any]:
    question_row = package["question_payloads"][question_id]
    payload = {
        "formal_evidence_transactions": question_row["formal_evidence_transactions"],
        "output_schema": package["output_schema"],
        "question_visible_input": question_row["question_visible_input"],
    }
    if set(payload) != {"formal_evidence_transactions", "output_schema", "question_visible_input"}:
        raise ValueError("MODEL_VISIBLE_PAYLOAD_INVALID")
    if canonical_hash(payload) != package["model_visible_payload_sha256"][question_id]:
        raise ValueError("MODEL_VISIBLE_PAYLOAD_HASH_MISMATCH")
    return payload


def _validate_successor_binding(package: dict[str, Any]) -> dict[str, Any]:
    binding = package["minimal_successor_binding"]
    for row in binding["materials"]:
        path = GENERATION_SELECTION_DIR / row["path"]
        if not path.is_file() or sha256_bytes(path.read_bytes()) != row["sha256"]:
            raise ValueError("MINIMAL_SUCCESSOR_PACKAGE_MISMATCH")
    authority = _read_json(SUCCESSOR_AUTHORITY_PATH)
    if sha256_bytes(SUCCESSOR_AUTHORITY_PATH.read_bytes()) != binding["authority_sha256"]:
        raise ValueError("MINIMAL_SUCCESSOR_AUTHORITY_MISMATCH")
    if authority.get("approval_status") != "PENDING_GPT_INDEPENDENT_APPROVAL":
        raise ValueError("MINIMAL_SUCCESSOR_AUTHORITY_STATUS_UNEXPECTED")
    if tuple(authority.get("approved_public_guarded_entry_allowlist", [])) != EXPECTED_GUARDED_ENTRIES:
        raise ValueError("GUARDED_ENTRY_ALLOWLIST_MISMATCH")
    return authority


def _validate_execution_package(package: dict[str, Any]) -> None:
    if package.get("package_id") != "GENERATION_MODEL_FORMAL_COMPARISON_EXECUTION_PACKAGE_V2" or package.get("package_version") != "2":
        raise ValueError("EXECUTION_PACKAGE_IDENTITY_INVALID")
    if package.get("package_status") != "PREAUTHORIZATION_CANDIDATE_MATERIAL":
        raise ValueError("EXECUTION_PACKAGE_STATUS_INVALID")
    predecessor = package.get("predecessor_execution_package")
    if not isinstance(predecessor, dict) or predecessor.get("sha256") != PREDECESSOR_EXECUTION_PACKAGE_SHA256:
        raise ValueError("PREDECESSOR_EXECUTION_PACKAGE_MISMATCH")
    if package.get("replacement_reason") != "OUTPUT_TOKEN_CAP_DEFECT":
        raise ValueError("REPLACEMENT_REASON_MISMATCH")
    if tuple(package.get("candidate_models", [])) != EXPECTED_MODELS:
        raise ValueError("CANDIDATE_MODEL_BINDING_MISMATCH")
    if tuple(package.get("dev_question_ids", [])) != EXPECTED_QUESTION_IDS:
        raise ValueError("DEV_QUESTION_BINDING_MISMATCH")
    if package.get("repeats") != REPEATS or package.get("max_generation_calls") != MAX_GENERATION_CALLS:
        raise ValueError("SCHEDULE_CARDINALITY_MISMATCH")
    if package.get("retry") != RETRY or package.get("regeneration") != REGENERATION:
        raise ValueError("RETRY_REGENERATION_MISMATCH")
    expected_parameters = {
        "enable_thinking": False,
        "max_tokens": 16384,
        "n": 1,
        "response_format": {"type": "json_object"},
        "stream": False,
        "temperature": 0,
        "top_p": 1,
    }
    if package.get("generation_parameters") != expected_parameters:
        raise ValueError("GENERATION_PARAMETER_BINDING_MISMATCH")
    if package.get("schedule") != _expected_schedule():
        raise ValueError("SCHEDULE_ORDER_MISMATCH")
    if set(package.get("question_payloads", {})) != set(EXPECTED_QUESTION_IDS):
        raise ValueError("MODEL_VISIBLE_PAYLOAD_SET_MISMATCH")
    if package.get("provider_runtime_binding", {}).get("provider") != "siliconflow":
        raise ValueError("PROVIDER_RUNTIME_BINDING_UNRESOLVED")
    if package.get("required_environment_variable_names") != ["SILICONFLOW_API_KEY", "SILICONFLOW_BASE_URL"]:
        raise ValueError("ENVIRONMENT_NAME_CONTRACT_INVALID")
    if canonical_hash(package["system_prompt_template"]) != package["prompt_sha256"]:
        raise ValueError("PROMPT_HASH_MISMATCH")
    if canonical_hash(package["output_schema"]) != package["schema_sha256"]:
        raise ValueError("SCHEMA_HASH_MISMATCH")
    if canonical_hash(package["generation_parameters"]) != package["parameter_sha256"]:
        raise ValueError("PARAMETER_HASH_MISMATCH")
    for question_id in EXPECTED_QUESTION_IDS:
        _payload_for_question(package, question_id)
    _validate_successor_binding(package)


def _validate_preauthorization_candidate(package: dict[str, Any]) -> dict[str, Any]:
    candidate = _read_json(PREAUTHORIZATION_PATH)
    if candidate.get("candidate_id") != "GENERATION_MODEL_FORMAL_COMPARISON_PREAUTHORIZATION_CANDIDATE_V2" or candidate.get("candidate_version") != "2":
        raise ValueError("PREAUTHORIZATION_CANDIDATE_IDENTITY_INVALID")
    if candidate.get("preauthorization_status") != "PREAUTHORIZATION_CANDIDATE":
        raise ValueError("PREAUTHORIZATION_STATUS_INVALID")
    if candidate.get("approval_status") != "PENDING_GPT_INDEPENDENT_APPROVAL":
        raise ValueError("PREAUTHORIZATION_APPROVAL_STATUS_INVALID")
    if candidate.get("authorization_digest_sealed") is not False:
        raise ValueError("AUTHORIZATION_DIGEST_STATE_INVALID")
    if candidate.get("formal_execution_authorized") is not False:
        raise ValueError("FORMAL_EXECUTION_AUTHORIZATION_STATE_INVALID")
    hashes = candidate.get("candidate_material_sha256", {})
    if hashes.get(RUNNER_PATH.name) != sha256_bytes(RUNNER_PATH.read_bytes()):
        raise ValueError("EXECUTION_ADAPTER_HASH_MISMATCH")
    if sha256_bytes(EXECUTION_PACKAGE_PATH.read_bytes()) != EXECUTION_PACKAGE_SHA256:
        raise ValueError("EXECUTION_PACKAGE_IMMUTABILITY_MISMATCH")
    if hashes.get(EXECUTION_PACKAGE_PATH.name) != EXECUTION_PACKAGE_SHA256:
        raise ValueError("EXECUTION_PACKAGE_HASH_MISMATCH")
    if sha256_bytes(SUCCESSOR_AUTHORITY_PATH.read_bytes()) != SUCCESSOR_AUTHORITY_SHA256:
        raise ValueError("MINIMAL_SUCCESSOR_AUTHORITY_IMMUTABILITY_MISMATCH")
    if hashes.get(SUCCESSOR_AUTHORITY_PATH.name) != SUCCESSOR_AUTHORITY_SHA256:
        raise ValueError("MINIMAL_SUCCESSOR_AUTHORITY_MISMATCH")
    predecessor = candidate.get("predecessor_execution_package")
    if not isinstance(predecessor, dict) or predecessor.get("sha256") != PREDECESSOR_EXECUTION_PACKAGE_SHA256:
        raise ValueError("PREDECESSOR_EXECUTION_PACKAGE_MISMATCH")
    if candidate.get("v1_invalidation_reason") != "OUTPUT_TOKEN_CAP_DEFECT" or candidate.get("selected_max_tokens") != 16384:
        raise ValueError("VERSIONED_REPLACEMENT_BINDING_MISMATCH")
    if any(candidate.get(key) != expected for key, expected in {
        "candidate_models": 3, "dev_questions": 12, "repeats": REPEATS,
        "schedule_rows": MAX_GENERATION_CALLS, "retry": RETRY, "regeneration": REGENERATION,
    }.items()):
        raise ValueError("VERSIONED_REPLACEMENT_CARDINALITY_MISMATCH")
    if tuple(candidate.get("required_guarded_entries", [])) != EXPECTED_GUARDED_ENTRIES:
        raise ValueError("GUARDED_ENTRY_ALLOWLIST_MISMATCH")
    _validate_execution_package(package)
    return candidate


def _validate_approved_attestation(attestation: dict[str, Any]) -> None:
    if attestation.get("attestation_id") != APPROVAL_ATTESTATION_ID or attestation.get("attestation_version") != "1":
        raise ValueError("AUTHORITY_APPROVAL_ATTESTATION_IDENTITY_MISMATCH")
    target = attestation.get("target_authority")
    if not isinstance(target, dict):
        raise ValueError("AUTHORITY_APPROVAL_ATTESTATION_TARGET_INVALID")
    if target.get("sha256") != SUCCESSOR_AUTHORITY_SHA256:
        raise ValueError("AUTHORITY_APPROVAL_ATTESTATION_TARGET_HASH_MISMATCH")
    if target.get("path") != str(SUCCESSOR_AUTHORITY_PATH.relative_to(ROOT)):
        raise ValueError("AUTHORITY_APPROVAL_ATTESTATION_TARGET_PATH_MISMATCH")
    if target.get("authority_id") != SUCCESSOR_AUTHORITY_ID or target.get("authority_version") != SUCCESSOR_AUTHORITY_VERSION:
        raise ValueError("AUTHORITY_APPROVAL_ATTESTATION_TARGET_IDENTITY_MISMATCH")
    if attestation.get("approval_scope") != APPROVAL_SCOPE:
        raise ValueError("AUTHORITY_APPROVAL_ATTESTATION_SCOPE_MISMATCH")
    if tuple(attestation.get("approved_guarded_entry_allowlist", [])) != EXPECTED_GUARDED_ENTRIES:
        raise ValueError("AUTHORITY_APPROVAL_ATTESTATION_ALLOWLIST_MISMATCH")
    if attestation.get("attestation_status") != "APPROVED" or attestation.get("formal_approval_granted") is not True:
        raise ValueError("AUTHORITY_APPROVAL_ATTESTATION_NOT_APPROVED")


def _validate_preauthorization_seal(
    package: dict[str, Any], seal: dict[str, Any], approved_attestation_sha256: str,
) -> None:
    if seal.get("seal_id") != PREAUTHORIZATION_SEAL_ID or seal.get("seal_version") != "1":
        raise ValueError("PREAUTHORIZATION_SEAL_IDENTITY_MISMATCH")
    if seal.get("seal_status") != "SEALED" or seal.get("formal_execution_authorized") is not True:
        raise ValueError("PREAUTHORIZATION_SEAL_NOT_SEALED")
    bindings = seal.get("material_bindings")
    if not isinstance(bindings, dict):
        raise ValueError("PREAUTHORIZATION_SEAL_BINDINGS_INVALID")
    expected_bindings = {
        "corrected_formal_adapter_sha256": sha256_bytes(RUNNER_PATH.read_bytes()),
        "execution_package_sha256": EXECUTION_PACKAGE_SHA256,
        "preauthorization_candidate_sha256": sha256_bytes(PREAUTHORIZATION_PATH.read_bytes()),
        "predecessor_execution_package_sha256": PREDECESSOR_EXECUTION_PACKAGE_SHA256,
        "minimal_successor_authority_sha256": SUCCESSOR_AUTHORITY_SHA256,
        "approved_attestation_sha256": approved_attestation_sha256,
    }
    reason_by_key = {
        "corrected_formal_adapter_sha256": "PREAUTHORIZATION_SEAL_ADAPTER_HASH_MISMATCH",
        "execution_package_sha256": "PREAUTHORIZATION_SEAL_EXECUTION_PACKAGE_HASH_MISMATCH",
        "preauthorization_candidate_sha256": "PREAUTHORIZATION_SEAL_CANDIDATE_HASH_MISMATCH",
        "predecessor_execution_package_sha256": "PREAUTHORIZATION_SEAL_PREDECESSOR_HASH_MISMATCH",
        "minimal_successor_authority_sha256": "PREAUTHORIZATION_SEAL_AUTHORITY_HASH_MISMATCH",
        "approved_attestation_sha256": "PREAUTHORIZATION_SEAL_APPROVED_ATTESTATION_HASH_MISMATCH",
    }
    for key, expected in expected_bindings.items():
        if bindings.get(key) != expected:
            raise ValueError(reason_by_key[key])
    schedule = seal.get("schedule_binding")
    if not isinstance(schedule, dict):
        raise ValueError("PREAUTHORIZATION_SEAL_SCHEDULE_BINDING_INVALID")
    expected_schedule = {
        "schedule_sha256": canonical_hash(package["schedule"]),
        "candidate_models": len(EXPECTED_MODELS),
        "dev_questions": len(EXPECTED_QUESTION_IDS),
        "repeats": REPEATS,
        "schedule_rows": MAX_GENERATION_CALLS,
        "retry": RETRY,
        "regeneration": REGENERATION,
    }
    if schedule != expected_schedule:
        raise ValueError("PREAUTHORIZATION_SEAL_SCHEDULE_BINDING_MISMATCH")


def _authorization_reason_from_materials(
    package: dict[str, Any],
    approved_attestation: dict[str, Any] | None,
    approved_attestation_sha256: str | None,
    seal: dict[str, Any] | None,
) -> str:
    _validate_preauthorization_candidate(package)
    if approved_attestation is None or approved_attestation_sha256 is None:
        return "AUTHORITY_APPROVAL_ATTESTATION_MISSING"
    try:
        _validate_approved_attestation(approved_attestation)
    except ValueError as exc:
        return str(exc)
    if seal is None:
        return "PREAUTHORIZATION_SEAL_MISSING"
    try:
        _validate_preauthorization_seal(package, seal, approved_attestation_sha256)
    except ValueError as exc:
        return str(exc)
    return "NONE"


def _authorization_reason(package: dict[str, Any]) -> str:
    if not AUTHORITY_APPROVAL_ATTESTATION_PATH.is_file():
        return _authorization_reason_from_materials(package, None, None, None)
    try:
        attestation = _read_json(AUTHORITY_APPROVAL_ATTESTATION_PATH)
    except (OSError, ValueError, json.JSONDecodeError):
        return "AUTHORITY_APPROVAL_ATTESTATION_INVALID"
    attestation_sha256 = sha256_bytes(AUTHORITY_APPROVAL_ATTESTATION_PATH.read_bytes())
    if not PREAUTHORIZATION_SEAL_PATH.is_file():
        return _authorization_reason_from_materials(package, attestation, attestation_sha256, None)
    try:
        seal = _read_json(PREAUTHORIZATION_SEAL_PATH)
    except (OSError, ValueError, json.JSONDecodeError):
        return "PREAUTHORIZATION_SEAL_INVALID"
    return _authorization_reason_from_materials(package, attestation, attestation_sha256, seal)


def _json_file_bytes(value: Any) -> bytes:
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + "\n").encode("utf-8")


def _hypothetical_approved_attestation() -> dict[str, Any]:
    return {
        "attestation_id": APPROVAL_ATTESTATION_ID,
        "attestation_version": "1",
        "attestation_status": "APPROVED",
        "formal_approval_granted": True,
        "target_authority": {
            "path": str(SUCCESSOR_AUTHORITY_PATH.relative_to(ROOT)),
            "sha256": SUCCESSOR_AUTHORITY_SHA256,
            "authority_id": SUCCESSOR_AUTHORITY_ID,
            "authority_version": SUCCESSOR_AUTHORITY_VERSION,
        },
        "approved_guarded_entry_allowlist": list(EXPECTED_GUARDED_ENTRIES),
        "approval_scope": APPROVAL_SCOPE,
    }


def _hypothetical_seal(package: dict[str, Any], approved_attestation_sha256: str) -> dict[str, Any]:
    return {
        "seal_id": PREAUTHORIZATION_SEAL_ID,
        "seal_version": "1",
        "seal_status": "SEALED",
        "formal_execution_authorized": True,
        "material_bindings": {
            "corrected_formal_adapter_sha256": sha256_bytes(RUNNER_PATH.read_bytes()),
            "execution_package_sha256": EXECUTION_PACKAGE_SHA256,
            "preauthorization_candidate_sha256": sha256_bytes(PREAUTHORIZATION_PATH.read_bytes()),
            "predecessor_execution_package_sha256": PREDECESSOR_EXECUTION_PACKAGE_SHA256,
            "minimal_successor_authority_sha256": SUCCESSOR_AUTHORITY_SHA256,
            "approved_attestation_sha256": approved_attestation_sha256,
        },
        "schedule_binding": {
            "schedule_sha256": canonical_hash(package["schedule"]),
            "candidate_models": len(EXPECTED_MODELS),
            "dev_questions": len(EXPECTED_QUESTION_IDS),
            "repeats": REPEATS,
            "schedule_rows": MAX_GENERATION_CALLS,
            "retry": RETRY,
            "regeneration": REGENERATION,
        },
    }


def _authorization_state_machine_validation(package: dict[str, Any]) -> dict[str, str]:
    valid_attestation = _hypothetical_approved_attestation()
    valid_attestation_sha256 = sha256_bytes(_json_file_bytes(valid_attestation))
    wrong_attestation = json.loads(json.dumps(valid_attestation))
    wrong_attestation["target_authority"]["sha256"] = "0" * 64
    valid_seal = _hypothetical_seal(package, valid_attestation_sha256)
    wrong_seal = json.loads(json.dumps(valid_seal))
    wrong_seal["material_bindings"]["corrected_formal_adapter_sha256"] = "0" * 64
    return {
        "missing_approval": _authorization_reason_from_materials(package, None, None, None),
        "wrong_approval": _authorization_reason_from_materials(
            package, wrong_attestation, sha256_bytes(_json_file_bytes(wrong_attestation)), None,
        ),
        "missing_seal": _authorization_reason_from_materials(
            package, valid_attestation, valid_attestation_sha256, None,
        ),
        "wrong_seal": _authorization_reason_from_materials(
            package, valid_attestation, valid_attestation_sha256, wrong_seal,
        ),
        "valid_approval_and_seal": _authorization_reason_from_materials(
            package, valid_attestation, valid_attestation_sha256, valid_seal,
        ),
    }


def _sample_guarded_record_tools(successor: Any) -> tuple[Callable[..., dict[str, Any]], dict[str, Any]]:
    case = next(
        json.loads(line) for line in SUCCESSOR_CASES_PATH.read_text(encoding="utf-8").splitlines()
        if line.strip() and json.loads(line)["input"].get("kind", "scorer") == "scorer"
    )
    response = case["input"]["response"]
    question_id = case["input"]["question_id"]
    evaluated = successor.evaluate_guarded(response, question_id)
    diagnostic = successor.future_formal_diagnostic_guarded(response, question_id)
    if diagnostic["evaluator"] is not successor.evaluate_guarded or diagnostic["gate_result"] != evaluated:
        raise ValueError("GUARDED_EVALUATOR_IDENTITY_MISMATCH")
    return diagnostic["builder"], diagnostic


def _record_hash(record: dict[str, Any]) -> str:
    material = dict(record)
    material.pop("record_hash", None)
    return canonical_hash(material)


def _record_chain_valid(records: list[dict[str, Any]]) -> bool:
    previous = "GENESIS"
    for record in records:
        if record.get("previous_record_hash") != previous or record.get("record_hash") != _record_hash(record):
            return False
        previous = record["record_hash"]
    return bool(records)


def _adapter_static_boundary_check() -> tuple[bool, bool]:
    tree = ast.parse(RUNNER_PATH.read_text(encoding="utf-8"))
    function_names = {node.name for node in ast.walk(tree) if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))}
    scorer_duplicated = bool(function_names & {"evaluate", "evaluate_core", "exact_block_matcher", "validate_hidden_contract"})
    forbidden_calls = {"_evaluate_core", "_project_hidden_contract_core", "_model_visible_payload_core"}
    unguarded = any(
        isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute) and node.func.attr in forbidden_calls
        for node in ast.walk(tree)
    )
    return scorer_duplicated, unguarded


def _public_cli_flags() -> set[str]:
    tree = ast.parse(RUNNER_PATH.read_text(encoding="utf-8"))
    main_node = next(
        node for node in tree.body if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name == "main"
    )
    return {
        node.value for node in ast.walk(main_node)
        if isinstance(node, ast.Constant) and isinstance(node.value, str) and node.value.startswith("--")
    }


def run_offline_preflight() -> int:
    global API_CALLS, NETWORK_REQUESTS
    API_CALLS = 0
    NETWORK_REQUESTS = 0
    package = _read_json(EXECUTION_PACKAGE_PATH)
    _validate_preauthorization_candidate(package)
    successor = _load_successor()
    projection = successor.projection_check_guarded()
    if projection != {"frozen_projection": "PASS", "payload_isolation": "PASS"}:
        raise ValueError("GUARDED_PROJECTION_FAILED")
    schedule = package["schedule"]
    expected_keys = {
        (model, question, repeat)
        for model in EXPECTED_MODELS for question in EXPECTED_QUESTION_IDS for repeat in range(1, REPEATS + 1)
    }
    observed_keys = {(row["model_id"], row["question_id"], row["repeat_index"]) for row in schedule}
    schedule_ok = len(schedule) == MAX_GENERATION_CALLS and len(observed_keys) == MAX_GENERATION_CALLS and observed_keys == expected_keys
    payload_hashes: dict[str, set[str]] = {question_id: set() for question_id in EXPECTED_QUESTION_IDS}
    request_hashes: dict[str, set[str]] = {question_id: set() for question_id in EXPECTED_QUESTION_IDS}
    for row in schedule:
        payload = _payload_for_question(package, row["question_id"])
        payload_hashes[row["question_id"]].add(canonical_hash(payload))
        messages = _request_messages(package, payload)
        request_hashes[row["question_id"]].add(canonical_hash(messages))
    payload_equal = all(len(values) == 1 for values in payload_hashes.values())
    request_equal = all(len(values) == 1 for values in request_hashes.values())
    builder, diagnostic = _sample_guarded_record_tools(successor)
    first = diagnostic["record"]
    second_base = {key: value for key, value in first.items() if key not in {"previous_record_hash", "record_hash"}}
    second_base["schedule_index"] = 2
    second_base["repeat_index"] = 2
    second = builder(second_base, first["record_hash"])
    chain_ok = _record_chain_valid([first, second])
    scorer_duplicated, unguarded = _adapter_static_boundary_check()
    authorization_cases = _authorization_state_machine_validation(package)
    authorization_state_reachable = (
        authorization_cases["missing_approval"] == "AUTHORITY_APPROVAL_ATTESTATION_MISSING"
        and authorization_cases["wrong_approval"] == "AUTHORITY_APPROVAL_ATTESTATION_TARGET_HASH_MISMATCH"
        and authorization_cases["missing_seal"] == "PREAUTHORIZATION_SEAL_MISSING"
        and authorization_cases["wrong_seal"] == "PREAUTHORIZATION_SEAL_ADAPTER_HASH_MISMATCH"
        and authorization_cases["valid_approval_and_seal"] == "NONE"
    )
    authorization_reason = _authorization_reason(package)
    authorization_fail_closed = authorization_reason == "AUTHORITY_APPROVAL_ATTESTATION_MISSING"
    usage_exact_match, invalid_usage_controlled = _validate_usage_contract_and_failure_path(successor, builder, diagnostic)
    public_flags = _public_cli_flags()
    public_approval_override = "--approval" in public_flags
    public_seal_override = "--seal" in public_flags
    all_ok = (schedule_ok and payload_equal and request_equal and chain_ok and not scorer_duplicated and not unguarded
              and authorization_state_reachable and authorization_fail_closed
              and not public_approval_override and not public_seal_override
              and usage_exact_match and invalid_usage_controlled
              and API_CALLS == 0 and NETWORK_REQUESTS == 0)
    print(f"SCHEDULE_ROWS = {len(schedule)}")
    print(f"EACH_MODEL_QUESTION_REPEAT = {'EXACTLY_ONCE' if schedule_ok else 'INVALID'}")
    print(f"PROMPT_PAYLOAD_DETERMINISTIC_HASH = {'PASS' if payload_equal and request_equal else 'FAIL'}")
    print(f"SAME_QUESTION_PAYLOAD_EQUALITY = {'PASS' if payload_equal else 'FAIL'}")
    print("MODEL_SPECIFIC_PROMPT = NO")
    print(f"RECORD_HASH_CHAIN_SIMULATION = {'PASS' if chain_ok else 'FAIL'}")
    print(f"SCORER_DUPLICATED = {'YES' if scorer_duplicated else 'NO'}")
    print(f"UNGUARDED_SCORER_CALL = {'YES' if unguarded else 'NO'}")
    print("GUARDED_SCORER_USED = YES")
    print(f"MISSING_APPROVAL_RESULT = {authorization_cases['missing_approval']}")
    print(f"WRONG_APPROVAL_RESULT = {authorization_cases['wrong_approval']}")
    print(f"MISSING_SEAL_RESULT = {authorization_cases['missing_seal']}")
    print(f"WRONG_SEAL_RESULT = {authorization_cases['wrong_seal']}")
    print(f"HYPOTHETICAL_VALID_APPROVAL_AND_SEAL = {authorization_cases['valid_approval_and_seal']}")
    print(f"AUTHORIZATION_STATE_REACHABLE = {'YES' if authorization_state_reachable else 'NO'}")
    print("CURRENT_FORMAL_EXECUTION_AUTHORIZED = NO")
    print(f"CURRENT_SAFE_REASON_CODE = {authorization_reason}")
    print(f"PUBLIC_APPROVAL_OVERRIDE_PARAMETER = {'YES' if public_approval_override else 'NO'}")
    print(f"PUBLIC_SEAL_OVERRIDE_PARAMETER = {'YES' if public_seal_override else 'NO'}")
    print(f"USAGE_CONTRACT_EXACT_MATCH = {'PASS' if usage_exact_match else 'FAIL'}")
    print(f"INVALID_USAGE_CONTROLLED_FAILURE = {'PASS' if invalid_usage_controlled else 'FAIL'}")
    print(f"RETRY = {RETRY}")
    print(f"REGENERATION = {REGENERATION}")
    print(f"API_CALLS = {API_CALLS}")
    print(f"NETWORK_REQUESTS = {NETWORK_REQUESTS}")
    print("FORMAL_TEST_READ = NO")
    return 0 if all_ok else 1


def _request_messages(package: dict[str, Any], payload: dict[str, Any]) -> list[dict[str, str]]:
    return [
        {"role": "system", "content": package["system_prompt_template"]},
        {"role": "user", "content": canonical_json(payload)},
    ]


def _endpoint(base_url: str) -> str:
    base = base_url.rstrip("/")
    endpoint = base + "/chat/completions" if base.endswith("/v1") else base + "/v1/chat/completions"
    if "/v1/v1/" in endpoint or not endpoint.endswith("/v1/chat/completions"):
        raise ValueError("ENDPOINT_CONTRACT_INVALID")
    return endpoint


def _provider_request(model_id: str, messages: list[dict[str, str]], parameters: dict[str, Any], api_key: str, endpoint: str) -> tuple[int | None, bytes, str]:
    global API_CALLS, NETWORK_REQUESTS
    payload = {"model": model_id, "messages": messages, **parameters}
    request = urllib.request.Request(
        endpoint,
        data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
        method="POST",
        headers={"Authorization": "Bearer " + api_key, "Content-Type": "application/json", "Accept": "application/json"},
    )
    API_CALLS += 1
    NETWORK_REQUESTS += 1
    try:
        import certifi
        context = ssl.create_default_context(cafile=certifi.where())
        response = urllib.request.urlopen(request, timeout=REQUEST_TIMEOUT_SECONDS, context=context)
    except urllib.error.HTTPError as exc:
        body = exc.read(MAX_RESPONSE_BYTES + 1)
        exc.close()
        return int(exc.code), body, "HTTP_ERROR"
    except ssl.SSLError:
        return None, b"", "TLS_ERROR"
    except (socket.timeout, TimeoutError):
        return None, b"", "TIMEOUT"
    except urllib.error.URLError:
        return None, b"", "URL_ERROR"
    with response:
        body = response.read(MAX_RESPONSE_BYTES + 1)
        status = int(getattr(response, "status", 200))
    if len(body) > MAX_RESPONSE_BYTES:
        return status, body, "RESPONSE_SIZE_LIMIT_EXCEEDED"
    return status, body, "SUCCESS"


def _parse_provider_response(body: bytes) -> tuple[dict[str, Any], dict[str, int]]:
    decoded = json.loads(body)
    choices = decoded["choices"]
    if not isinstance(choices, list) or len(choices) != 1:
        raise ValueError("RESPONSE_CONTRACT_INVALID")
    content = choices[0]["message"]["content"]
    if not isinstance(content, str):
        raise ValueError("RESPONSE_CONTRACT_INVALID")
    parsed = json.loads(content)
    if not isinstance(parsed, dict):
        raise ValueError("RESPONSE_CONTRACT_INVALID")
    raw_usage = decoded["usage"]
    usage = {key: int(raw_usage[key]) for key in ("prompt_tokens", "completion_tokens", "total_tokens")}
    if any(value < 0 for value in usage.values()) or usage["total_tokens"] != usage["prompt_tokens"] + usage["completion_tokens"]:
        raise ValueError("RESPONSE_CONTRACT_INVALID")
    return parsed, usage


def _parse_and_evaluate_response(
    body: bytes, question_id: str, successor: Any,
) -> tuple[Any, dict[str, int], dict[str, Any], str]:
    usage = {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0}
    parsed_response: Any = "NOT_AVAILABLE"
    gate_result = {
        "status": "HARD_GATE_FAILED", "disposition": "NOT_EVALUATED",
        "reason": "RESPONSE_CONTRACT_INVALID", "gate_vector": {},
    }
    model_output_status = "PARSE_OR_EVALUATION_FAILED"
    try:
        parsed_response, usage = _parse_provider_response(body)
        gate_result = successor.evaluate_guarded(parsed_response, question_id)
        model_output_status = "PARSED_AND_EVALUATED"
    except Exception as exc:
        gate_result = {
            "status": "HARD_GATE_FAILED", "disposition": "NOT_EVALUATED",
            "reason": str(exc), "gate_vector": {},
        }
    return parsed_response, usage, gate_result, model_output_status


def _validate_usage_contract_and_failure_path(
    successor: Any, builder: Callable[..., dict[str, Any]], diagnostic: dict[str, Any],
) -> tuple[bool, bool]:
    invalid_body = json.dumps({
        "choices": [{"message": {"content": json.dumps({"offline": "usage_contract_probe"})}}],
        "usage": {"prompt_tokens": 10, "completion_tokens": 5, "total_tokens": 16},
    }).encode("utf-8")
    parsed_response, usage, gate_result, model_output_status = _parse_and_evaluate_response(
        invalid_body, diagnostic["record"]["question_id"], successor,
    )
    base_record = {
        key: value for key, value in diagnostic["record"].items()
        if key not in {"previous_record_hash", "record_hash"}
    }
    base_record.update({
        "usage": usage,
        "parsed_response": parsed_response,
        "automatic_gate_result": gate_result,
        "model_output_status": model_output_status,
        "safe_reason_code": gate_result["reason"],
        "api_status": "SUCCESS",
        "http_status": 200,
    })
    try:
        controlled_record = builder(base_record, "GENESIS")
    except Exception:
        return False, False
    exact_match = gate_result["reason"] == "RESPONSE_CONTRACT_INVALID"
    controlled_failure = (
        model_output_status == "PARSE_OR_EVALUATION_FAILED"
        and parsed_response == "NOT_AVAILABLE"
        and usage == {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0}
        and controlled_record["safe_reason_code"] == "RESPONSE_CONTRACT_INVALID"
    )
    return exact_match, controlled_failure


def _utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _write_json(path: pathlib.Path, value: Any) -> None:
    path.write_text(json.dumps(value, ensure_ascii=False, sort_keys=True, indent=2) + "\n", encoding="utf-8")


def execute_candidate(run_directory_text: str) -> int:
    package = _read_json(EXECUTION_PACKAGE_PATH)
    try:
        reason = _authorization_reason(package)
    except Exception as exc:
        reason = str(exc)
    if reason != "NONE":
        print("FAILED_CLOSED")
        print(f"SAFE_REASON_CODE = {reason}")
        print("API_CALLS = 0")
        print("NETWORK_REQUESTS = 0")
        return 2
    run_directory = pathlib.Path(run_directory_text)
    if not run_directory.is_absolute() or run_directory.exists():
        print("FAILED_CLOSED")
        print("SAFE_REASON_CODE = FRESH_ABSOLUTE_RUN_DIRECTORY_REQUIRED")
        print("API_CALLS = 0")
        print("NETWORK_REQUESTS = 0")
        return 2
    api_key = os.environ.get("SILICONFLOW_API_KEY", "")
    base_url = os.environ.get("SILICONFLOW_BASE_URL", "")
    if not api_key or not base_url:
        print("FAILED_CLOSED")
        print("SAFE_REASON_CODE = ENVIRONMENT_CONTRACT_INVALID")
        print("API_CALLS = 0")
        print("NETWORK_REQUESTS = 0")
        return 2
    successor = _load_successor()
    successor.projection_check_guarded()
    builder, _ = _sample_guarded_record_tools(successor)
    endpoint = _endpoint(base_url)
    run_directory.mkdir(parents=False, exist_ok=False)
    raw_directory = run_directory / "raw_provider_responses"
    raw_directory.mkdir()
    records_path = run_directory / "generation_attempt_records.jsonl"
    raw_index_path = run_directory / "raw_provider_response_index.jsonl"
    run_id = str(uuid.uuid4())
    manifest = {
        "run_id": run_id,
        "status": "STARTED",
        "execution_package_sha256": sha256_bytes(EXECUTION_PACKAGE_PATH.read_bytes()),
        "preauthorization_candidate_sha256": sha256_bytes(PREAUTHORIZATION_PATH.read_bytes()),
        "adapter_sha256": sha256_bytes(RUNNER_PATH.read_bytes()),
        "schedule_rows": MAX_GENERATION_CALLS,
        "retry": RETRY,
        "regeneration": REGENERATION,
        "provider": "siliconflow",
        "endpoint_persisted": False,
        "secret_persisted": False,
    }
    _write_json(run_directory / "run_manifest.json", manifest)
    previous_hash = "GENESIS"
    generation_calls = 0
    completion_status = "COMPLETE"
    stop_reason = "SCHEDULE_COMPLETE"
    with records_path.open("x", encoding="utf-8") as records_handle, raw_index_path.open("x", encoding="utf-8") as raw_index_handle:
        for row in package["schedule"]:
            payload = _payload_for_question(package, row["question_id"])
            messages = _request_messages(package, payload)
            start_time = _utc_now()
            started = time.monotonic()
            status, raw_body, provider_status = _provider_request(row["model_id"], messages, package["generation_parameters"], api_key, endpoint)
            generation_calls += 1
            end_time = _utc_now()
            latency = time.monotonic() - started
            raw_name = f"{row['schedule_index']:04d}.json"
            raw_path = raw_directory / raw_name
            raw_path.write_bytes(raw_body)
            raw_index_handle.write(canonical_json({"schedule_index": row["schedule_index"], "raw_provider_response_file": "raw_provider_responses/" + raw_name, "sha256": sha256_bytes(raw_body)}) + "\n")
            raw_index_handle.flush()
            usage = {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0}
            parsed_response: Any = "NOT_AVAILABLE"
            gate_result = {"status": "HARD_GATE_FAILED", "disposition": "NOT_EVALUATED", "reason": provider_status, "gate_vector": {}}
            model_output_status = provider_status
            if provider_status == "SUCCESS" and status == 200:
                parsed_response, usage, gate_result, model_output_status = _parse_and_evaluate_response(
                    raw_body, row["question_id"], successor,
                )
            base_record = {
                "record_type": "GENERATION_ATTEMPT", "run_id": run_id,
                "schedule_index": row["schedule_index"], "model_id": row["model_id"],
                "question_id": row["question_id"], "repeat_index": row["repeat_index"],
                "input_hash": canonical_hash(payload), "prompt_hash": package["prompt_sha256"],
                "schema_hash": package["schema_sha256"], "parameter_hash": package["parameter_sha256"],
                "start_time": start_time, "end_time": end_time, "latency": latency,
                "usage": usage, "estimated_cost": 0.0, "http_status": status,
                "api_status": provider_status, "model_output_status": model_output_status,
                "safe_reason_code": gate_result["reason"], "parsed_response": parsed_response,
                "automatic_gate_result": gate_result,
            }
            record = builder(base_record, previous_hash)
            serialized = canonical_json(record)
            if api_key in serialized or base_url in serialized or "Authorization" in serialized:
                raise ValueError("SECRET_OR_CONNECTION_VALUE_PERSISTENCE_DETECTED")
            records_handle.write(serialized + "\n")
            records_handle.flush()
            previous_hash = record["record_hash"]
            if provider_status != "SUCCESS" or status != 200 or model_output_status != "PARSED_AND_EVALUATED":
                completion_status = "PARTIAL_UNREVIEWED"
                stop_reason = gate_result["reason"]
                break
    _write_json(run_directory / "completion_status.json", {
        "run_id": run_id, "completion_status": completion_status, "stop_reason": stop_reason,
        "generation_calls": generation_calls, "last_record_hash": previous_hash,
        "retry": RETRY, "regeneration": REGENERATION,
    })
    print(f"RUN_STATUS = {completion_status}")
    print(f"GENERATION_CALLS = {generation_calls}")
    return 0 if completion_status == "COMPLETE" and generation_calls == MAX_GENERATION_CALLS else 2


def main(argv: list[str]) -> int:
    if argv == ["--offline-preflight"]:
        try:
            return run_offline_preflight()
        except Exception as exc:
            print("FAILED_CLOSED")
            print(f"SAFE_REASON_CODE = {str(exc)}")
            print("API_CALLS = 0")
            print("NETWORK_REQUESTS = 0")
            return 1
    if len(argv) == 3 and argv[0] == "--execute-candidate" and argv[1] == "--run-directory":
        return execute_candidate(argv[2])
    print("FAILED_CLOSED")
    print("SAFE_REASON_CODE = PREAUTHORIZATION_NOT_SEALED")
    print("API_CALLS = 0")
    print("NETWORK_REQUESTS = 0")
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
