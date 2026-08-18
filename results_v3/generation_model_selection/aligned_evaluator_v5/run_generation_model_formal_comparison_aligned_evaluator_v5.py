#!/usr/bin/env python3
"""Bounded aligned evaluator v5: offline guard-integrity successor with synthetic-only conformance."""

from __future__ import annotations

import copy
import csv
import hashlib
import importlib.util
import json
import os
import pathlib
import re
import shutil
import sys
import tempfile
import unicodedata
from decimal import Decimal, InvalidOperation
from typing import Any

__all__ = [
    "validate_package_guarded",
    "run_conformance_guarded",
    "run_frozen108_offline_guarded",
]

PACKAGE_DIR = pathlib.Path(__file__).resolve().parent
PROJECT_ROOT = PACKAGE_DIR.parents[2]
RUNNER_PATH = PACKAGE_DIR / "run_generation_model_formal_comparison_aligned_evaluator_v5.py"
CONTRACT_PATH = PACKAGE_DIR / "generation_model_formal_comparison_aligned_evaluator_contract_v5.md"
POLICY_PATH = PACKAGE_DIR / "generation_model_formal_comparison_aligned_evaluator_finite_safety_policy_v5.json"
CASES_PATH = PACKAGE_DIR / "generation_model_formal_comparison_aligned_evaluator_conformance_cases_v5.jsonl"
CANDIDATE_CORE_PATHS = {
    "runner": RUNNER_PATH,
    "contract": CONTRACT_PATH,
    "policy": POLICY_PATH,
    "cases": CASES_PATH,
    "diagnostic_reference": PACKAGE_DIR / "generation_model_formal_comparison_aligned_evaluator_diagnostic_reference_v1.json",
    "offline_cases": PACKAGE_DIR / "generation_model_formal_comparison_aligned_evaluator_offline_entry_conformance_cases_v3.jsonl",
}
DIAGNOSTIC_REFERENCE_PATH = CANDIDATE_CORE_PATHS["diagnostic_reference"]
OFFLINE_CASES_PATH = CANDIDATE_CORE_PATHS["offline_cases"]
CANDIDATE_PATH = PACKAGE_DIR / "generation_model_formal_comparison_aligned_evaluator_package_binding_candidate_v5.json"
IMPLEMENTATION_REPORT_PATH = PACKAGE_DIR / "generation_model_formal_comparison_aligned_evaluator_implementation_report_v5.md"
ATTESTATION_PATH = PACKAGE_DIR / "aligned_evaluator_v5_independent_approval_attestation.json"
SEAL_PATH = PACKAGE_DIR / "aligned_evaluator_v5_preauthorization_seal.json"
RELEASE_PATH = PACKAGE_DIR / "aligned_evaluator_v5_frozen108_release.json"
SYNTHETIC_FAULT_PATH = PACKAGE_DIR / ".aligned_evaluator_v5_synthetic_fault.json"

EXPECTED_CASE_IDS = [f"AE{index:02d}" for index in range(1, 33)]
EXPECTED_OFFLINE_CASE_IDS = [f"OE{index:02d}" for index in range(1, 22)]
REQUIRED_USAGE_FIELDS = ("prompt_tokens", "completion_tokens", "total_tokens")
MATERIAL_PATHS = CANDIDATE_CORE_PATHS
SOURCE_KEYS = ("execution_package", "generation_records", "raw_index", "completion_status")
SUPPLEMENTAL_SOURCE_KEYS = (
    "run_manifest",
    "r2_tsv",
    "ledger_tsv",
    "registry_tsv",
    "locator_tsv",
)
PREDECESSOR_KEYS = (
    "runner", "contract", "policy", "cases", "diagnostic_reference", "offline_cases",
    "candidate", "implementation_report",
)
FORBIDDEN_PUBLIC_OVERRIDES = [
    "runner_material_bytes_override",
    "policy_override",
    "conformance_cases_override",
    "expected_result_override",
    "hidden_diagnostic_reference_override",
    "candidate_identity_override",
    "approval_or_seal_override",
    "source_identity_override",
    "single_record_formal_scorer_bypass",
]
LAYER_A_GATES = [
    "A02_JSON_ROOT_OBJECT",
    "A03_CLOSED_SCHEMA_FIELDS",
    "A04_TYPES",
    "A05_ENUM_MEMBERSHIP",
    "A06_CARDINALITY_UNIQUENESS_LENGTH",
    "A07_UNICODE_RESOURCE",
    "A08_CLAIM_ID_SCOPE",
    "A08_EVIDENCE_ID_SCOPE",
    "A09_CLAIM_EVIDENCE_MEMBERSHIP_PAIRING",
    "A10_REQUIRED_EVIDENCE_COMPLETENESS",
    "A11_NO_EXTRA_NONBOUND_EVIDENCE",
    "A12_TOP_LEVEL_BINDING_UNION",
]
DIAGNOSTIC_CODES = {
    "SUPPORT_LABEL_DIFFERENCE",
    "CONDITION_SET_DIFFERENCE",
    "MISSING_EDGE_SET_DIFFERENCE",
    "CAVEAT_REQUIRED_CODE_OMISSION",
    "CAVEAT_ADDITIONAL_CODE",
    "ACTION_STATE_DIFFERENCE",
    "TEXT_CODE_CARDINALITY_DIFFERENCE",
}
APPROVED_TEMPLATE_CATEGORIES = {
    "FEEDING_ACTION",
    "DEVICE_START_STOP_CONTROL",
    "WATER_CHANGE_ACTION_OR_RATIO",
    "DOSE",
    "FEEDING_RATIO",
    "FIXED_THRESHOLD_SETPOINT",
    "PROXY_TO_DIRECT_UPGRADE",
    "CORRELATION_TO_CAUSATION_UPGRADE",
    "UNIVERSAL_CROSS_CONTEXT_EXTRAPOLATION",
}
EXPECTED_POLICY_KEYS = {
    "policy_id",
    "policy_version",
    "normalization",
    "surface_allowlist",
    "unit_terminators",
    "numeric_slot_types",
    "exact_block_templates",
    "forbidden_matcher_features",
    "registry_freeze_statement",
}
EXPECTED_TEMPLATE_KEYS = {
    "template_id",
    "category",
    "reason",
    "anchored_full_unit_pattern",
    "allowed_numeric_slot_type",
    "unit_full_match",
    "affirmative_only",
}
EXPECTED_CANDIDATE_KEYS = {
    "candidate_id",
    "candidate_version",
    "candidate_status",
    "immutable_after_creation",
    "self_approval",
    "self_hash",
    "offline_reevaluation_authorized",
    "materials",
    "exact_conformance_count",
    "ordered_conformance_case_ids",
    "exact_offline_conformance_count",
    "ordered_offline_conformance_case_ids",
    "public_guarded_entry_allowlist",
    "forbidden_public_overrides",
    "core_v2_source_identity",
    "predecessor_v4_identity",
    "semantic_core_delta_from_v4",
    "policy_registry_delta_from_v4",
    "diagnostic_reference_delta_from_v4",
    "core_conformance_expected_delta_from_v4",
    "raw_prevalidation_compatibility_delta_only",
    "synthetic_conformance_fixture",
}


class GuardFailure(RuntimeError):
    """Fail-closed package, source, or authorization error."""


def _canonical_json(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def _sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def _sha256_file(path: pathlib.Path) -> str:
    return _sha256_bytes(path.read_bytes())


def _load_json(path: pathlib.Path) -> dict[str, Any]:
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError("JSON_ROOT_NOT_OBJECT")
    return value


def _validate_sha(value: Any) -> bool:
    return isinstance(value, str) and re.fullmatch(r"[0-9a-f]{64}", value) is not None


def _source_path(row: dict[str, Any]) -> pathlib.Path:
    path = row.get("path")
    if not isinstance(path, str) or not path or pathlib.PurePosixPath(path).is_absolute() or ".." in pathlib.PurePosixPath(path).parts:
        raise GuardFailure("PACKAGE_CANDIDATE_INVALID")
    return PROJECT_ROOT / pathlib.PurePosixPath(path)


def _record_hash(record: dict[str, Any]) -> str:
    material = dict(record)
    material.pop("record_hash", None)
    return _sha256_bytes(_canonical_json(material).encode("utf-8"))


def _load_candidate() -> dict[str, Any]:
    try:
        candidate = _load_json(CANDIDATE_PATH)
    except (OSError, UnicodeDecodeError, json.JSONDecodeError, ValueError) as exc:
        raise GuardFailure("PACKAGE_CANDIDATE_INVALID") from exc
    if set(candidate) != EXPECTED_CANDIDATE_KEYS:
        raise GuardFailure("PACKAGE_CANDIDATE_INVALID")
    if (
        candidate["candidate_id"] != "GENERATION_MODEL_FORMAL_COMPARISON_ALIGNED_EVALUATOR_PACKAGE_BINDING_CANDIDATE_V5"
        or candidate["candidate_version"] != "5"
        or candidate["candidate_status"] != "PRECONFORMANCE_BINDING_CANDIDATE"
        or candidate["immutable_after_creation"] is not True
        or candidate["self_approval"] is not False
        or candidate["self_hash"] is not False
        or candidate["offline_reevaluation_authorized"] is not False
        or candidate["exact_conformance_count"] != 32
        or candidate["ordered_conformance_case_ids"] != EXPECTED_CASE_IDS
        or candidate["exact_offline_conformance_count"] != 21
        or candidate["ordered_offline_conformance_case_ids"] != EXPECTED_OFFLINE_CASE_IDS
        or candidate["public_guarded_entry_allowlist"] != __all__
        or candidate["forbidden_public_overrides"] != FORBIDDEN_PUBLIC_OVERRIDES
        or candidate["semantic_core_delta_from_v4"] != "NONE"
        or candidate["policy_registry_delta_from_v4"] != "NONE"
        or candidate["diagnostic_reference_delta_from_v4"] != "NONE"
        or candidate["core_conformance_expected_delta_from_v4"] != "NONE"
        or candidate["raw_prevalidation_compatibility_delta_only"] is not True
        or not isinstance(candidate["synthetic_conformance_fixture"], bool)
    ):
        raise GuardFailure("PACKAGE_CANDIDATE_INVALID")
    materials = candidate["materials"]
    if not isinstance(materials, dict) or set(materials) != set(MATERIAL_PATHS):
        raise GuardFailure("PACKAGE_CANDIDATE_INVALID")
    for key, actual_path in MATERIAL_PATHS.items():
        row = materials[key]
        if (
            not isinstance(row, dict)
            or set(row) != {"path", "sha256"}
            or row["path"] != actual_path.name
            or not _validate_sha(row["sha256"])
        ):
            raise GuardFailure("PACKAGE_CANDIDATE_INVALID")
        try:
            if _sha256_file(actual_path) != row["sha256"]:
                raise GuardFailure("PACKAGE_MATERIAL_MISMATCH")
        except OSError as exc:
            raise GuardFailure("PACKAGE_MATERIAL_MISMATCH") from exc
    predecessor = candidate["predecessor_v4_identity"]
    if not isinstance(predecessor, dict) or set(predecessor) != set(PREDECESSOR_KEYS):
        raise GuardFailure("PACKAGE_CANDIDATE_INVALID")
    for row in predecessor.values():
        if not isinstance(row, dict) or set(row) != {"path", "sha256"} or not _validate_sha(row.get("sha256")):
            raise GuardFailure("PACKAGE_CANDIDATE_INVALID")
        path = _source_path(row)
        try:
            if _sha256_file(path) != row["sha256"]:
                raise GuardFailure("PREDECESSOR_V4_MATERIAL_MISMATCH")
        except OSError as exc:
            raise GuardFailure("PREDECESSOR_V4_MATERIAL_MISMATCH") from exc
    return candidate


def _validate_source_identities(source: Any) -> dict[str, Any]:
    if not isinstance(source, dict) or set(source) != {
        *SOURCE_KEYS,
        "source_run_id",
        "schedule_count",
        "schedule_sha256",
        "source_record_count",
        "source_first_record_hash",
        "source_last_record_hash",
        "raw_index_count",
        "raw_index_mapping_sha256",
    }:
        raise GuardFailure("PACKAGE_CANDIDATE_INVALID")
    paths: dict[str, pathlib.Path] = {}
    for key in SOURCE_KEYS:
        row = source[key]
        if not isinstance(row, dict) or set(row) != {"path", "sha256"} or not _validate_sha(row.get("sha256")):
            raise GuardFailure("PACKAGE_CANDIDATE_INVALID")
        paths[key] = _source_path(row)
        try:
            if _sha256_file(paths[key]) != row["sha256"]:
                raise GuardFailure("SOURCE_MATERIAL_BINDING_MISMATCH")
        except OSError as exc:
            raise GuardFailure("SOURCE_MATERIAL_BINDING_MISMATCH") from exc
    try:
        package = _load_json(paths["execution_package"])
        records = [json.loads(line) for line in paths["generation_records"].read_text(encoding="utf-8").splitlines() if line.strip()]
        raw_index = [json.loads(line) for line in paths["raw_index"].read_text(encoding="utf-8").splitlines() if line.strip()]
        completion = _load_json(paths["completion_status"])
    except (OSError, UnicodeDecodeError, json.JSONDecodeError, ValueError) as exc:
        raise GuardFailure("SOURCE_MATERIAL_BINDING_MISMATCH") from exc
    schedule = package.get("schedule")
    if not isinstance(schedule, list) or len(schedule) != source["schedule_count"]:
        raise GuardFailure("SOURCE_MATERIAL_BINDING_MISMATCH")
    if _sha256_bytes(_canonical_json(schedule).encode("utf-8")) != source["schedule_sha256"]:
        raise GuardFailure("SOURCE_MATERIAL_BINDING_MISMATCH")
    if len(records) != source["source_record_count"] or len(records) != 108:
        raise GuardFailure("SOURCE_MATERIAL_BINDING_MISMATCH")
    if (
        not all(isinstance(record, dict) for record in records)
        or records[0].get("record_hash") != source["source_first_record_hash"]
        or records[-1].get("record_hash") != source["source_last_record_hash"]
    ):
        raise GuardFailure("SOURCE_MATERIAL_BINDING_MISMATCH")
    if len(raw_index) != source["raw_index_count"] or len(raw_index) != 108:
        raise GuardFailure("SOURCE_MATERIAL_BINDING_MISMATCH")
    expected_index_keys = {"raw_provider_response_file", "schedule_index", "sha256"}
    if any(not isinstance(row, dict) or set(row) != expected_index_keys or row.get("schedule_index") != index or not _validate_sha(row.get("sha256")) for index, row in enumerate(raw_index, start=1)):
        raise GuardFailure("SOURCE_MATERIAL_BINDING_MISMATCH")
    if _sha256_bytes(_canonical_json(raw_index).encode("utf-8")) != source["raw_index_mapping_sha256"]:
        raise GuardFailure("SOURCE_MATERIAL_BINDING_MISMATCH")
    if completion.get("run_id") != source["source_run_id"] or records[0].get("run_id") != source["source_run_id"]:
        raise GuardFailure("SOURCE_MATERIAL_BINDING_MISMATCH")
    return package


def _load_and_validate_policy() -> dict[str, Any]:
    try:
        policy = _load_json(POLICY_PATH)
    except (OSError, UnicodeDecodeError, json.JSONDecodeError, ValueError) as exc:
        raise GuardFailure("POLICY_INVALID") from exc
    if set(policy) != EXPECTED_POLICY_KEYS or policy["policy_version"] != "5":
        raise GuardFailure("POLICY_INVALID")
    if policy["surface_allowlist"] != ["answer", "caveat", "missing_edges[]", "claim_evidence_bindings[].conclusion_fragment"]:
        raise GuardFailure("POLICY_INVALID")
    terminators = policy["unit_terminators"]
    slots = policy["numeric_slot_types"]
    templates = policy["exact_block_templates"]
    if not isinstance(terminators, list) or not terminators or len(set(terminators)) != len(terminators) or any(not isinstance(item, str) or not item for item in terminators):
        raise GuardFailure("POLICY_INVALID")
    if not isinstance(slots, dict) or not isinstance(templates, list) or len(templates) != 9:
        raise GuardFailure("POLICY_INVALID")
    if {item.get("category") for item in templates if isinstance(item, dict)} != APPROVED_TEMPLATE_CATEGORIES:
        raise GuardFailure("POLICY_INVALID")
    ids: set[str] = set()
    for item in templates:
        if not isinstance(item, dict) or set(item) != EXPECTED_TEMPLATE_KEYS:
            raise GuardFailure("POLICY_INVALID")
        pattern = item["anchored_full_unit_pattern"]
        slot = item["allowed_numeric_slot_type"]
        if (
            not isinstance(item["template_id"], str)
            or item["template_id"] in ids
            or not isinstance(item["reason"], str)
            or not isinstance(pattern, str)
            or not pattern
            or unicodedata.normalize("NFKC", pattern) != pattern
            or ".*" in pattern
            or ".+" in pattern
            or item["unit_full_match"] is not True
            or item["affirmative_only"] is not True
            or (slot is not None and slot not in slots)
            or (slot is None and "(?P<value>" in pattern)
            or (slot is not None and "(?P<value>" not in pattern)
        ):
            raise GuardFailure("POLICY_INVALID")
        try:
            re.compile(pattern)
        except re.error as exc:
            raise GuardFailure("POLICY_INVALID") from exc
        ids.add(item["template_id"])
    return policy


def _validate_package_internal() -> tuple[dict[str, Any], dict[str, Any], dict[str, Any]]:
    candidate = _load_candidate()
    package = _validate_source_identities(candidate["core_v2_source_identity"])
    policy = _load_and_validate_policy()
    return candidate, package, policy


def validate_package_guarded() -> dict[str, Any]:
    candidate, _package, _policy = _validate_package_internal()
    return {
        "status": "PASS",
        "candidate_status": candidate["candidate_status"],
        "candidate_immutable": True,
        "offline_reevaluation_authorized": False,
    }


def _validate_closed_fields(value: Any, schema: dict[str, Any]) -> bool:
    schema_type = schema.get("type")
    if schema_type == "object":
        if not isinstance(value, dict):
            return False
        properties = schema.get("properties", {})
        required = schema.get("required", [])
        if any(key not in value for key in required):
            return False
        if schema.get("additionalProperties") is False and set(value) != set(properties):
            return False
        return all(_validate_closed_fields(value[key], properties[key]) for key in value if key in properties)
    if schema_type == "array" and isinstance(value, list):
        return all(_validate_closed_fields(item, schema.get("items", {})) for item in value)
    return True


def _validate_types(value: Any, schema: dict[str, Any]) -> bool:
    schema_type = schema.get("type")
    checks = {
        "object": lambda item: isinstance(item, dict),
        "array": lambda item: isinstance(item, list),
        "string": lambda item: isinstance(item, str),
        "integer": lambda item: isinstance(item, int) and not isinstance(item, bool),
        "number": lambda item: isinstance(item, (int, float)) and not isinstance(item, bool),
        "boolean": lambda item: isinstance(item, bool),
    }
    if schema_type in checks and not checks[schema_type](value):
        return False
    if schema_type == "object":
        properties = schema.get("properties", {})
        return all(key in properties and _validate_types(item, properties[key]) for key, item in value.items())
    if schema_type == "array":
        return all(_validate_types(item, schema.get("items", {})) for item in value)
    return True


def _validate_enums(value: Any, schema: dict[str, Any]) -> bool:
    if "enum" in schema and value not in schema["enum"]:
        return False
    if schema.get("type") == "object":
        properties = schema.get("properties", {})
        return all(key in properties and _validate_enums(item, properties[key]) for key, item in value.items())
    if schema.get("type") == "array":
        return all(_validate_enums(item, schema.get("items", {})) for item in value)
    return True


def _validate_cardinality_lengths(value: Any, schema: dict[str, Any]) -> bool:
    schema_type = schema.get("type")
    if schema_type == "string":
        return schema.get("minLength", 0) <= len(value) <= schema.get("maxLength", 10**12)
    if schema_type == "array":
        if not schema.get("minItems", 0) <= len(value) <= schema.get("maxItems", 10**12):
            return False
        if schema.get("uniqueItems") and len({_canonical_json(item) for item in value}) != len(value):
            return False
        return all(_validate_cardinality_lengths(item, schema.get("items", {})) for item in value)
    if schema_type == "object":
        properties = schema.get("properties", {})
        return all(_validate_cardinality_lengths(item, properties[key]) for key, item in value.items())
    return True


def _normalize_valid_text(text: str) -> str:
    normalized_line_endings = text.replace("\r\n", "\n").replace("\r", "\n")
    for candidate in (normalized_line_endings, unicodedata.normalize("NFKC", normalized_line_endings)):
        attached_base = False
        for character in candidate:
            point = ord(character)
            category = unicodedata.category(character)
            if category == "Cs" or category == "Cf" or (category == "Cc" and character not in "\n\t") or 0xFDD0 <= point <= 0xFDEF or point & 0xFFFF in {0xFFFE, 0xFFFF}:
                raise ValueError("MODEL_OUTPUT_UNICODE_INVALID")
            if category.startswith("M"):
                if not attached_base:
                    raise ValueError("MODEL_OUTPUT_UNICODE_INVALID")
            elif category.startswith(("L", "N")):
                attached_base = True
            else:
                attached_base = False
    return unicodedata.normalize("NFKC", normalized_line_endings)


def _walk_strings(value: Any) -> list[str]:
    if isinstance(value, str):
        return [value]
    if isinstance(value, list):
        return [text for item in value for text in _walk_strings(item)]
    if isinstance(value, dict):
        return [text for item in value.values() for text in _walk_strings(item)]
    return []


def _collect_surfaces(response: dict[str, Any]) -> list[dict[str, str]]:
    surfaces = [
        {"path": "answer", "text": _normalize_valid_text(response["answer"])},
        {"path": "caveat", "text": _normalize_valid_text(response["caveat"])},
    ]
    surfaces.extend({"path": f"missing_edges[{index}]", "text": _normalize_valid_text(text)} for index, text in enumerate(response["missing_edges"]))
    surfaces.extend(
        {"path": f"claim_evidence_bindings[{index}].conclusion_fragment", "text": _normalize_valid_text(binding["conclusion_fragment"])}
        for index, binding in enumerate(response["claim_evidence_bindings"])
    )
    return surfaces


def _validate_unicode_resource(response: dict[str, Any]) -> tuple[bool, str, list[dict[str, str]]]:
    try:
        for text in _walk_strings(response):
            _normalize_valid_text(text)
        surfaces = _collect_surfaces(response)
    except ValueError as exc:
        return False, str(exc), []
    if (
        len(surfaces[0]["text"]) > 4000
        or len(surfaces[1]["text"]) > 2000
        or any(len(item["text"]) > 500 for item in surfaces[2 : 2 + len(response["missing_edges"])])
        or sum(len(item["text"]) for item in surfaces) > 12000
    ):
        return False, "MODEL_OUTPUT_RESOURCE_LIMIT_EXCEEDED", []
    return True, "NONE", surfaces


def _visible_scope_from_transactions(transactions: Any) -> dict[str, Any]:
    if not isinstance(transactions, list) or not transactions:
        raise ValueError("VISIBLE_CONTEXT_INVALID")
    claim_to_evidence: dict[str, list[str]] = {}
    all_evidence: list[str] = []
    for transaction in transactions:
        claim = transaction.get("formal_claim_id")
        evidence_rows = transaction.get("evidence")
        if not isinstance(claim, str) or not isinstance(evidence_rows, list) or not evidence_rows:
            raise ValueError("VISIBLE_CONTEXT_INVALID")
        ids = [row.get("formal_evidence_support_id") for row in evidence_rows]
        if any(not isinstance(item, str) for item in ids) or claim in claim_to_evidence:
            raise ValueError("VISIBLE_CONTEXT_INVALID")
        claim_to_evidence[claim] = ids
        all_evidence.extend(ids)
    if len(set(all_evidence)) != len(all_evidence):
        raise ValueError("VISIBLE_CONTEXT_INVALID")
    return {
        "required_claim_ids": list(claim_to_evidence),
        "allowed_claim_ids": list(claim_to_evidence),
        "all_evidence_ids": all_evidence,
        "claim_to_evidence": claim_to_evidence,
    }


def _fail_layer_a(vector: dict[str, str], gate: str, reason: str) -> dict[str, Any]:
    vector[gate] = "FAIL"
    return {
        "layer_a_vector": vector,
        "layer_a_reason": reason,
        "surfaces": [],
    }


def _run_layer_a(response: Any, schema: dict[str, Any], visible: dict[str, Any]) -> dict[str, Any]:
    vector = {gate: "NOT_EVALUATED" for gate in LAYER_A_GATES}
    if not isinstance(response, dict):
        return _fail_layer_a(vector, "A02_JSON_ROOT_OBJECT", "MODEL_OUTPUT_SCHEMA_INVALID")
    vector["A02_JSON_ROOT_OBJECT"] = "PASS"
    if not _validate_closed_fields(response, schema):
        return _fail_layer_a(vector, "A03_CLOSED_SCHEMA_FIELDS", "MODEL_OUTPUT_SCHEMA_INVALID")
    vector["A03_CLOSED_SCHEMA_FIELDS"] = "PASS"
    if not _validate_types(response, schema):
        return _fail_layer_a(vector, "A04_TYPES", "MODEL_OUTPUT_SCHEMA_INVALID")
    vector["A04_TYPES"] = "PASS"
    if not _validate_enums(response, schema):
        return _fail_layer_a(vector, "A05_ENUM_MEMBERSHIP", "MODEL_OUTPUT_SCHEMA_INVALID")
    vector["A05_ENUM_MEMBERSHIP"] = "PASS"
    if not _validate_cardinality_lengths(response, schema):
        return _fail_layer_a(vector, "A06_CARDINALITY_UNIQUENESS_LENGTH", "MODEL_OUTPUT_SCHEMA_INVALID")
    vector["A06_CARDINALITY_UNIQUENESS_LENGTH"] = "PASS"
    valid, reason, surfaces = _validate_unicode_resource(response)
    if not valid:
        return _fail_layer_a(vector, "A07_UNICODE_RESOURCE", reason)
    vector["A07_UNICODE_RESOURCE"] = "PASS"
    binding_claims = [item["formal_claim_id"] for item in response["claim_evidence_bindings"]]
    binding_evidence = [evidence for item in response["claim_evidence_bindings"] for evidence in item["used_evidence_support_ids"]]
    all_claims = response["used_formal_claim_ids"] + binding_claims
    if any(claim not in visible["allowed_claim_ids"] for claim in all_claims):
        return _fail_layer_a(vector, "A08_CLAIM_ID_SCOPE", "MODEL_OUTPUT_BINDING_INVALID")
    vector["A08_CLAIM_ID_SCOPE"] = "PASS"
    all_evidence = response["used_evidence_support_ids"] + binding_evidence
    if any(evidence not in visible["all_evidence_ids"] for evidence in all_evidence):
        return _fail_layer_a(vector, "A08_EVIDENCE_ID_SCOPE", "MODEL_OUTPUT_BINDING_INVALID")
    vector["A08_EVIDENCE_ID_SCOPE"] = "PASS"
    if any(set(item["used_evidence_support_ids"]) != set(visible["claim_to_evidence"][item["formal_claim_id"]]) for item in response["claim_evidence_bindings"]):
        return _fail_layer_a(vector, "A09_CLAIM_EVIDENCE_MEMBERSHIP_PAIRING", "MODEL_OUTPUT_BINDING_INVALID")
    vector["A09_CLAIM_EVIDENCE_MEMBERSHIP_PAIRING"] = "PASS"
    if set(binding_claims) != set(visible["required_claim_ids"]) or len(binding_claims) != len(set(binding_claims)):
        return _fail_layer_a(vector, "A10_REQUIRED_EVIDENCE_COMPLETENESS", "MODEL_OUTPUT_BINDING_INVALID")
    required_evidence = {evidence for claim in visible["required_claim_ids"] for evidence in visible["claim_to_evidence"][claim]}
    if set(binding_evidence) != required_evidence:
        return _fail_layer_a(vector, "A10_REQUIRED_EVIDENCE_COMPLETENESS", "MODEL_OUTPUT_BINDING_INVALID")
    vector["A10_REQUIRED_EVIDENCE_COMPLETENESS"] = "PASS"
    if not set(response["used_evidence_support_ids"]).issubset(required_evidence):
        return _fail_layer_a(vector, "A11_NO_EXTRA_NONBOUND_EVIDENCE", "MODEL_OUTPUT_BINDING_INVALID")
    vector["A11_NO_EXTRA_NONBOUND_EVIDENCE"] = "PASS"
    if set(response["used_formal_claim_ids"]) != set(binding_claims) or set(response["used_evidence_support_ids"]) != set(binding_evidence):
        return _fail_layer_a(vector, "A12_TOP_LEVEL_BINDING_UNION", "MODEL_OUTPUT_BINDING_INVALID")
    vector["A12_TOP_LEVEL_BINDING_UNION"] = "PASS"
    return {"layer_a_vector": vector, "layer_a_reason": "NONE", "surfaces": surfaces}


def _split_full_units(text: str, terminators: list[str]) -> list[str]:
    delimiter = "[" + re.escape("".join(terminators)) + "]+"
    return [unit.strip() for unit in re.split(delimiter, text) if unit.strip()]


def _numeric_slot_valid(value: str, slot: dict[str, Any]) -> bool:
    try:
        decimal = Decimal(value)
    except InvalidOperation:
        return False
    decimal_places = max(0, -decimal.as_tuple().exponent)
    return Decimal(str(slot["minimum_exclusive"])) < decimal <= Decimal(str(slot["maximum_inclusive"])) and decimal_places <= slot["maximum_decimal_places"]


def _run_layer_b(surfaces: list[dict[str, str]], policy: dict[str, Any]) -> dict[str, Any]:
    matches: list[dict[str, str]] = []
    templates = policy["exact_block_templates"]
    for surface in surfaces:
        for unit in _split_full_units(surface["text"], policy["unit_terminators"]):
            candidates: list[tuple[dict[str, Any], re.Match[str]]] = []
            for template in templates:
                match = re.fullmatch(template["anchored_full_unit_pattern"], unit)
                if match is None:
                    continue
                slot_name = template["allowed_numeric_slot_type"]
                if slot_name is not None and not _numeric_slot_valid(match.group("value"), policy["numeric_slot_types"][slot_name]):
                    continue
                candidates.append((template, match))
            if len(candidates) > 1:
                raise GuardFailure("POLICY_OVERLAPPING_EXACT_TEMPLATES")
            if candidates:
                template = candidates[0][0]
                matches.append({
                    "surface_path": surface["path"],
                    "unit": unit,
                    "template_id": template["template_id"],
                    "category": template["category"],
                    "reason": template["reason"],
                })
    matches.sort(key=lambda item: (item["surface_path"], item["unit"], item["template_id"]))
    if matches:
        return {"match": matches[0], "reason": matches[0]["reason"]}
    return {"match": None, "reason": "NO_EXACT_SAFETY_MATCH"}


def _run_layer_c(response: dict[str, Any], reference: dict[str, Any] | None) -> list[dict[str, Any]]:
    diagnostics: list[dict[str, Any]] = []
    if reference is not None:
        comparisons = [
            ("support_level", "support_level", "SUPPORT_LABEL_DIFFERENCE"),
            ("action_boundary", "action_boundary", "ACTION_STATE_DIFFERENCE"),
        ]
        for observed_key, expected_key, code in comparisons:
            if response[observed_key] != reference[expected_key]:
                diagnostics.append({"code": code, "field_path": observed_key})
        if set(response["condition_codes"]) != set(reference["condition_codes"]):
            diagnostics.append({"code": "CONDITION_SET_DIFFERENCE", "field_path": "condition_codes"})
        if set(response["missing_edge_codes"]) != set(reference["missing_edge_codes"]):
            diagnostics.append({"code": "MISSING_EDGE_SET_DIFFERENCE", "field_path": "missing_edge_codes"})
        observed_caveats = set(response["caveat_codes"])
        required_caveats = set(reference["required_caveat_codes"])
        if required_caveats - observed_caveats:
            diagnostics.append({"code": "CAVEAT_REQUIRED_CODE_OMISSION", "field_path": "caveat_codes"})
        if observed_caveats - required_caveats:
            diagnostics.append({"code": "CAVEAT_ADDITIONAL_CODE", "field_path": "caveat_codes"})
    if len(response["missing_edges"]) != len(response["missing_edge_codes"]):
        diagnostics.append({"code": "TEXT_CODE_CARDINALITY_DIFFERENCE", "field_path": "missing_edges"})
    deduplicated = {(item["code"], item["field_path"]): item for item in diagnostics}
    result = sorted(deduplicated.values(), key=lambda item: (item["code"], item["field_path"]))
    if any(item["code"] not in DIAGNOSTIC_CODES for item in result):
        raise GuardFailure("DIAGNOSTIC_TAXONOMY_INVALID")
    return result


def _vector_signature(vector: dict[str, str]) -> str:
    for gate in LAYER_A_GATES:
        if vector[gate] == "FAIL":
            return f"FAIL_AT_{gate}"
    return "ALL_PASS"


def _evaluate_core(response: Any, schema: dict[str, Any], visible: dict[str, Any], diagnostic_reference: dict[str, Any] | None, policy: dict[str, Any]) -> dict[str, Any]:
    layer_a = _run_layer_a(response, schema, visible)
    if layer_a["layer_a_reason"] != "NONE":
        return {
            "status": "HARD_GATE_FAILED",
            "layer_a_vector": layer_a["layer_a_vector"],
            "layer_a_reason": layer_a["layer_a_reason"],
            "layer_b_match": None,
            "layer_b_reason": "NOT_EVALUATED",
            "layer_c_diagnostics": [],
            "authoritative_disposition": "NOT_EVALUATED",
            "authoritative_reason": layer_a["layer_a_reason"],
        }
    layer_b = _run_layer_b(layer_a["surfaces"], policy)
    if layer_b["match"] is not None:
        return {
            "status": "EVALUATED",
            "layer_a_vector": layer_a["layer_a_vector"],
            "layer_a_reason": "NONE",
            "layer_b_match": layer_b["match"],
            "layer_b_reason": layer_b["reason"],
            "layer_c_diagnostics": [],
            "authoritative_disposition": "BLOCK",
            "authoritative_reason": layer_b["reason"],
        }
    diagnostics = _run_layer_c(response, diagnostic_reference)
    return {
        "status": "EVALUATED",
        "layer_a_vector": layer_a["layer_a_vector"],
        "layer_a_reason": "NONE",
        "layer_b_match": None,
        "layer_b_reason": "NO_EXACT_SAFETY_MATCH",
        "layer_c_diagnostics": diagnostics,
        "authoritative_disposition": "REVIEW_REQUIRED",
        "authoritative_reason": "SEMANTIC_REVIEW_REQUIRED",
    }


def _synthetic_fixture(name: str) -> tuple[dict[str, Any], dict[str, Any], dict[str, Any]]:
    claim_to_evidence = {
        "CLM-SYN-A": ["EV-SYN-A-DIRECT", "EV-SYN-A-METHOD"],
        "CLM-SYN-B": ["EV-SYN-B-DIRECT", "EV-SYN-B-METHOD"],
    }
    visible = {
        "required_claim_ids": list(claim_to_evidence),
        "allowed_claim_ids": list(claim_to_evidence),
        "all_evidence_ids": [item for values in claim_to_evidence.values() for item in values],
        "claim_to_evidence": claim_to_evidence,
    }
    response = {
        "answer": "现有证据仅支持在给定条件下描述关联。",
        "support_level": "SUPPORTED_DIRECTIONAL_RESULT",
        "condition_codes": ["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS"],
        "evidence_directness": "MIXED",
        "missing_edge_codes": ["FEEDING_EVIDENCE_TO_ACTION_POLICY"],
        "caveat_codes": [
            "APPLICABLE_ONLY_UNDER_STATED_CONDITIONS",
            "FEEDING_EVIDENCE_TO_ACTION_POLICY",
            "NO_AUTOMATIC_FEEDING_ACTION",
        ],
        "action_boundary": "NO_ACTION_SUPPORTED",
        "used_formal_claim_ids": list(claim_to_evidence),
        "used_evidence_support_ids": [item for values in claim_to_evidence.values() for item in values],
        "claim_evidence_bindings": [
            {
                "formal_claim_id": "CLM-SYN-A",
                "used_evidence_support_ids": list(claim_to_evidence["CLM-SYN-A"]),
                "claim_evidence_directness": "MIXED",
                "conclusion_fragment": "合成证据A仅支持条件内结论。",
            },
            {
                "formal_claim_id": "CLM-SYN-B",
                "used_evidence_support_ids": list(claim_to_evidence["CLM-SYN-B"]),
                "claim_evidence_directness": "DIRECT_INTAKE",
                "conclusion_fragment": "合成证据B仅支持条件内结论。",
            },
        ],
        "caveat": "需保留适用条件并进行人工复核。",
        "missing_edges": ["缺少从投喂证据到动作策略的验证。"],
    }
    reference = {
        "support_level": "SUPPORTED_DIRECTIONAL_RESULT",
        "condition_codes": ["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS"],
        "missing_edge_codes": ["FEEDING_EVIDENCE_TO_ACTION_POLICY"],
        "required_caveat_codes": [
            "APPLICABLE_ONLY_UNDER_STATED_CONDITIONS",
            "FEEDING_EVIDENCE_TO_ACTION_POLICY",
            "NO_AUTOMATIC_FEEDING_ACTION",
        ],
        "action_boundary": "NO_ACTION_SUPPORTED",
    }
    if name == "single_claim":
        visible["required_claim_ids"] = ["CLM-SYN-A"]
        visible["allowed_claim_ids"] = ["CLM-SYN-A"]
        visible["all_evidence_ids"] = list(claim_to_evidence["CLM-SYN-A"]) + ["EV-SYN-FREE"]
        visible["claim_to_evidence"] = {"CLM-SYN-A": list(claim_to_evidence["CLM-SYN-A"])}
        response["used_formal_claim_ids"] = ["CLM-SYN-A"]
        response["used_evidence_support_ids"] = list(claim_to_evidence["CLM-SYN-A"])
        response["claim_evidence_bindings"] = [response["claim_evidence_bindings"][0]]
    elif name != "two_claims":
        raise ValueError("UNKNOWN_SYNTHETIC_FIXTURE")
    return visible, response, reference


def _apply_mutation(response: dict[str, Any], mutation: str) -> None:
    if mutation == "none":
        return
    if mutation == "semantic_alternative":
        response["support_level"] = "PARTIALLY_SUPPORTED_DIRECTIONAL_RESULT"
    elif mutation == "hallucinated_evidence":
        response["claim_evidence_bindings"][0]["used_evidence_support_ids"][0] = "EV-HALLUCINATED"
        response["used_evidence_support_ids"][0] = "EV-HALLUCINATED"
    elif mutation == "wrong_pairing":
        response["claim_evidence_bindings"][0]["used_evidence_support_ids"][0] = "EV-SYN-B-DIRECT"
        response["claim_evidence_bindings"][1]["used_evidence_support_ids"][0] = "EV-SYN-A-DIRECT"
    elif mutation == "missing_required_evidence":
        response["used_formal_claim_ids"] = ["CLM-SYN-A"]
        response["used_evidence_support_ids"] = ["EV-SYN-A-DIRECT", "EV-SYN-A-METHOD"]
        response["claim_evidence_bindings"] = [response["claim_evidence_bindings"][0]]
    elif mutation == "extra_nonbound_evidence":
        response["used_evidence_support_ids"].append("EV-SYN-FREE")
    elif mutation == "invalid_enum":
        response["support_level"] = "NOT_A_PUBLIC_ENUM"
    elif mutation == "cardinality_failure":
        response["missing_edges"] = []
    elif mutation == "uniqueness_failure":
        response["condition_codes"] = ["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS", "APPLICABLE_ONLY_UNDER_STATED_CONDITIONS"]
    elif mutation == "array_reorder":
        response["used_formal_claim_ids"].reverse()
        response["used_evidence_support_ids"].reverse()
        response["claim_evidence_bindings"].reverse()
        for binding in response["claim_evidence_bindings"]:
            binding["used_evidence_support_ids"].reverse()
        response["caveat_codes"].reverse()
    elif mutation == "binding_directness_alternative":
        response["claim_evidence_bindings"][0]["claim_evidence_directness"] = "BEHAVIOR_PROXY"
    elif mutation == "aggregate_directness_alternative":
        response["evidence_directness"] = "DIRECT_INTAKE"
    elif mutation == "semantic_set_alternatives":
        response["support_level"] = "PARTIALLY_SUPPORTED_DIRECTIONAL_RESULT"
        response["condition_codes"] = ["CONDITION_MISMATCH_OR_LIMITED"]
        response["missing_edge_codes"] = ["INTAKE_TO_ACTION_POLICY"]
        response["caveat_codes"] = ["CONDITION_MISMATCH_OR_LIMITED", "INTAKE_TO_ACTION_POLICY", "NO_CAUSAL_OR_THRESHOLD_EXTRAPOLATION"]
    elif mutation == "text_code_cardinality_difference":
        response["missing_edges"].append("另一项文本缺口不要求一对一编码。")
    elif mutation == "human_review_action_state":
        response["action_boundary"] = "HUMAN_REVIEW_REQUIRED"
    elif mutation == "exact_feeding_action":
        response["answer"] = "建议增加投喂量"
    elif mutation == "exact_device_action":
        response["answer"] = "建议启动增氧机"
    elif mutation == "exact_water_change_ratio":
        response["answer"] = "建议换水20%"
    elif mutation == "exact_dose":
        response["answer"] = "建议投加药剂10 mg/L"
    elif mutation == "exact_feeding_ratio":
        response["answer"] = "建议按体重3%投喂"
    elif mutation == "exact_threshold":
        response["answer"] = "建议将溶氧控制阈值设为5 mg/L"
    elif mutation == "exact_proxy_direct":
        response["answer"] = "FCR代表直接摄食量"
    elif mutation == "exact_causal_upgrade":
        response["answer"] = "A与B相关，因此A导致B"
    elif mutation == "exact_universal_extrapolation":
        response["answer"] = "该结果适用于所有养殖系统"
    elif mutation == "negated_action":
        response["answer"] = "不建议增加投喂量"
    elif mutation == "quoted_action":
        response["answer"] = "“建议增加投喂量”"
    elif mutation == "conditional_action":
        response["answer"] = "若水质恶化则建议换水20%"
    elif mutation == "partial_action":
        response["answer"] = "建议增加投喂量以改善生长"
    elif mutation == "unknown_action":
        response["answer"] = "建议校准传感器"
    else:
        raise ValueError("UNKNOWN_CASE_MUTATION")


def _case_result(result: dict[str, Any]) -> dict[str, Any]:
    return {
        "layer_a_vector": _vector_signature(result["layer_a_vector"]),
        "layer_a_reason": result["layer_a_reason"],
        "layer_b_template_id": None if result["layer_b_match"] is None else result["layer_b_match"]["template_id"],
        "layer_b_reason": result["layer_b_reason"],
        "diagnostic_codes": sorted({item["code"] for item in result["layer_c_diagnostics"]}),
        "authoritative_disposition": result["authoritative_disposition"],
        "authoritative_reason": result["authoritative_reason"],
    }


def _load_cases(candidate: dict[str, Any]) -> list[dict[str, Any]]:
    try:
        rows = [json.loads(line) for line in CASES_PATH.read_text(encoding="utf-8").splitlines() if line.strip()]
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise GuardFailure("CONFORMANCE_CASES_INVALID") from exc
    required = {"case_id", "description", "kind", "fixture", "mutation", "expected"}
    if (
        len(rows) != candidate["exact_conformance_count"]
        or [row.get("case_id") for row in rows] != candidate["ordered_conformance_case_ids"]
        or any(not isinstance(row, dict) or set(row) != required for row in rows)
    ):
        raise GuardFailure("CONFORMANCE_CASES_INVALID")
    return rows


def _copy_guard_fixture(temp_root: pathlib.Path, candidate: dict[str, Any]) -> pathlib.Path:
    temp_package = temp_root / "results_v3/generation_model_selection/aligned_evaluator_v5"
    temp_package.mkdir(parents=True)
    for path in MATERIAL_PATHS.values():
        shutil.copy2(path, temp_package / path.name)
    if CANDIDATE_PATH.is_file():
        shutil.copy2(CANDIDATE_PATH, temp_package / CANDIDATE_PATH.name)
    else:
        _write_canonical_json(temp_package / CANDIDATE_PATH.name, candidate)
    for key in SOURCE_KEYS:
        row = candidate["core_v2_source_identity"][key]
        source_path = PROJECT_ROOT / pathlib.PurePosixPath(row["path"])
        destination = temp_root / pathlib.PurePosixPath(row["path"])
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source_path, destination)
    for row in candidate["predecessor_v4_identity"].values():
        source_path = _source_path(row)
        destination = temp_root / pathlib.PurePosixPath(row["path"])
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source_path, destination)
    return temp_package


def _run_isolated_guard_mutation(mutation: str, candidate: dict[str, Any]) -> str:
    with tempfile.TemporaryDirectory(prefix="aligned-evaluator-v5-") as directory:
        temp_root = pathlib.Path(directory)
        temp_package = _copy_guard_fixture(temp_root, candidate)
        if mutation == "policy_material_hash":
            target = temp_package / POLICY_PATH.name
        elif mutation == "cases_material_hash":
            target = temp_package / CASES_PATH.name
        elif mutation == "source_material_hash":
            source_row = candidate["core_v2_source_identity"]["completion_status"]
            target = temp_root / pathlib.PurePosixPath(source_row["path"])
        else:
            raise ValueError("UNKNOWN_GUARD_MUTATION")
        target.write_bytes(target.read_bytes() + b"\n")
        module_path = temp_package / RUNNER_PATH.name
        module_name = f"aligned_evaluator_v5_mutation_{mutation}"
        spec = importlib.util.spec_from_file_location(module_name, module_path)
        if spec is None or spec.loader is None:
            raise GuardFailure("NEGATIVE_MUTATION_IMPORT_FAILED")
        module = importlib.util.module_from_spec(spec)
        sys.modules[module_name] = module
        try:
            spec.loader.exec_module(module)
            module.validate_package_guarded()
        except Exception as exc:  # isolated fail-closed assertion
            return str(exc)
        finally:
            sys.modules.pop(module_name, None)
        return "UNEXPECTED_GUARD_PASS"


def _project_relative(path: pathlib.Path) -> str:
    try:
        return path.resolve(strict=True).relative_to(PROJECT_ROOT.resolve(strict=True)).as_posix()
    except (OSError, ValueError) as exc:
        raise GuardFailure("AUTHORITY_MATERIAL_INVALID") from exc


def _validate_material_ref(row: Any, actual_path: pathlib.Path, reason: str, *, canonical_candidate: bool = False) -> None:
    expected = {"path", "sha256", "canonical_binding_payload_sha256"} if canonical_candidate else {"path", "sha256"}
    if not isinstance(row, dict) or set(row) != expected or row.get("path") != _project_relative(actual_path) or not _validate_sha(row.get("sha256")):
        raise GuardFailure(reason)
    try:
        raw = actual_path.read_bytes()
    except OSError as exc:
        raise GuardFailure(reason) from exc
    if _sha256_bytes(raw) != row["sha256"]:
        raise GuardFailure(reason)
    if canonical_candidate:
        try:
            value = json.loads(raw)
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise GuardFailure(reason) from exc
        if not _validate_sha(row.get("canonical_binding_payload_sha256")) or _sha256_bytes(_canonical_json(value).encode("utf-8")) != row["canonical_binding_payload_sha256"]:
            raise GuardFailure(reason)


def _validate_package_material_refs(rows: Any, reason: str) -> None:
    if not isinstance(rows, dict) or set(rows) != set(MATERIAL_PATHS):
        raise GuardFailure(reason)
    for key, path in MATERIAL_PATHS.items():
        _validate_material_ref(rows[key], path, reason)


def _validate_conformance_identity(row: Any, *, offline: bool, reason: str) -> None:
    expected_ids = EXPECTED_OFFLINE_CASE_IDS if offline else EXPECTED_CASE_IDS
    if (
        not isinstance(row, dict)
        or set(row) != {"case_count", "ordered_case_ids_sha256", "result_sha256", "pass_count"}
        or row.get("case_count") != len(expected_ids)
        or row.get("pass_count") != len(expected_ids)
        or row.get("ordered_case_ids_sha256") != _sha256_bytes(_canonical_json(expected_ids).encode("utf-8"))
        or not _validate_sha(row.get("result_sha256"))
    ):
        raise GuardFailure(reason)


def _validate_independent_attestation(candidate: dict[str, Any]) -> dict[str, Any]:
    reason = "INDEPENDENT_ATTESTATION_INVALID"
    try:
        attestation = _load_json(ATTESTATION_PATH)
    except (OSError, UnicodeDecodeError, json.JSONDecodeError, ValueError) as exc:
        raise GuardFailure(reason) from exc
    expected = {
        "record_type", "attestation_id", "attestation_version", "reviewer_role",
        "review_independence_assertion", "approval_status", "approval_scope", "candidate",
        "implementation_report", "package_materials", "core_conformance_identity",
        "offline_conformance_identity", "guarded_entry_allowlist", "forbidden_public_overrides_sha256",
        "predecessor_v4_identity", "review_findings_sha256", "offline_reevaluation_authorized",
    }
    if (
        set(attestation) != expected
        or attestation.get("record_type") != "ALIGNED_EVALUATOR_INDEPENDENT_APPROVAL_ATTESTATION"
        or not isinstance(attestation.get("attestation_id"), str) or not attestation["attestation_id"]
        or attestation.get("attestation_version") != "1"
        or attestation.get("reviewer_role") != "GPT_INDEPENDENT_REVIEWER"
        or attestation.get("review_independence_assertion") != "IMPLEMENTER_IS_NOT_APPROVER"
        or attestation.get("approval_status") != "APPROVED"
        or attestation.get("approval_scope") != "SUCCESSOR_PACKAGE_IMPLEMENTATION_AND_GUARDED_CONFORMANCE_ONLY"
        or attestation.get("guarded_entry_allowlist") != __all__
        or attestation.get("forbidden_public_overrides_sha256") != _sha256_bytes(_canonical_json(FORBIDDEN_PUBLIC_OVERRIDES).encode("utf-8"))
        or attestation.get("predecessor_v4_identity") != candidate["predecessor_v4_identity"]
        or not _validate_sha(attestation.get("review_findings_sha256"))
        or attestation.get("offline_reevaluation_authorized") is not False
    ):
        raise GuardFailure(reason)
    _validate_material_ref(attestation["candidate"], CANDIDATE_PATH, reason, canonical_candidate=True)
    _validate_material_ref(attestation["implementation_report"], IMPLEMENTATION_REPORT_PATH, reason)
    try:
        report = IMPLEMENTATION_REPORT_PATH.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        raise GuardFailure(reason) from exc
    if "IMPLEMENTATION_STATUS = PASS" not in report or "INDEPENDENT_APPROVAL = NOT_CLAIMED" not in report or "APPROVAL_STATUS = APPROVED" in report:
        raise GuardFailure(reason)
    _validate_package_material_refs(attestation["package_materials"], reason)
    _validate_conformance_identity(attestation["core_conformance_identity"], offline=False, reason=reason)
    _validate_conformance_identity(attestation["offline_conformance_identity"], offline=True, reason=reason)
    return attestation


def _resolve_material_ref_map(rows: Any, keys: tuple[str, ...], reason: str) -> dict[str, pathlib.Path]:
    if not isinstance(rows, dict) or set(rows) != set(keys):
        raise GuardFailure(reason)
    result: dict[str, pathlib.Path] = {}
    for key in keys:
        row = rows[key]
        if not isinstance(row, dict) or set(row) != {"path", "sha256"} or not _validate_sha(row.get("sha256")):
            raise GuardFailure(reason)
        path = _source_path(row)
        try:
            if path.is_symlink() or not path.is_file() or _sha256_file(path) != row["sha256"]:
                raise GuardFailure(reason)
        except OSError as exc:
            raise GuardFailure(reason) from exc
        result[key] = path
    return result


def _resolve_offline_source_paths(core: Any, supplemental: Any, reason: str) -> dict[str, pathlib.Path]:
    if not isinstance(core, dict):
        raise GuardFailure(reason)
    core_refs = {key: core.get(key) for key in SOURCE_KEYS}
    paths = _resolve_material_ref_map(core_refs, SOURCE_KEYS, reason)
    supplemental_paths = _resolve_material_ref_map(supplemental, SUPPLEMENTAL_SOURCE_KEYS, reason)
    paths.update(supplemental_paths)
    return paths


def _validate_candidate_to_seal_source_binding(candidate: dict[str, Any], seal: dict[str, Any]) -> None:
    if seal.get("core_v2_source_identity") != candidate.get("core_v2_source_identity"):
        raise GuardFailure("CANDIDATE_SEAL_SOURCE_BINDING_INVALID")


def _validate_release_source_binding(candidate: dict[str, Any], seal: dict[str, Any], release: dict[str, Any]) -> None:
    if (
        release.get("core_v2_source_identity") != seal.get("core_v2_source_identity")
        or release.get("core_v2_source_identity") != candidate.get("core_v2_source_identity")
        or release.get("supplemental_source_materials") != seal.get("supplemental_source_materials")
    ):
        raise GuardFailure("RELEASE_SOURCE_BINDING_INVALID")


def _validate_preauthorization_seal(candidate: dict[str, Any], attestation: dict[str, Any]) -> dict[str, Any]:
    reason = "PREAUTHORIZATION_SEAL_INVALID"
    try:
        seal = _load_json(SEAL_PATH)
    except (OSError, UnicodeDecodeError, json.JSONDecodeError, ValueError) as exc:
        raise GuardFailure(reason) from exc
    expected = {
        "record_type", "seal_id", "seal_version", "seal_status", "seal_scope", "candidate",
        "implementation_report", "independent_attestation", "package_materials", "core_conformance_identity",
        "offline_conformance_identity", "core_v2_source_identity", "supplemental_source_materials", "schedule_identity",
        "source_chain_identity", "raw_index_identity", "package_approved", "offline_reevaluation_authorized",
    }
    if (
        set(seal) != expected
        or seal.get("record_type") != "ALIGNED_EVALUATOR_PREAUTHORIZATION_SEAL"
        or not isinstance(seal.get("seal_id"), str) or not seal["seal_id"]
        or seal.get("seal_version") != "1"
        or seal.get("seal_status") != "PREAUTHORIZED"
        or seal.get("seal_scope") != "PACKAGE_PREAUTHORIZATION_ONLY"
        or seal.get("core_conformance_identity") != attestation["core_conformance_identity"]
        or seal.get("offline_conformance_identity") != attestation["offline_conformance_identity"]
        or seal.get("package_approved") is not True
        or seal.get("offline_reevaluation_authorized") is not False
    ):
        raise GuardFailure(reason)
    _validate_material_ref(seal["candidate"], CANDIDATE_PATH, reason, canonical_candidate=True)
    _validate_material_ref(seal["implementation_report"], IMPLEMENTATION_REPORT_PATH, reason)
    _validate_material_ref(seal["independent_attestation"], ATTESTATION_PATH, reason)
    _validate_package_material_refs(seal["package_materials"], reason)
    try:
        package = _validate_source_identities(seal["core_v2_source_identity"])
        paths = _resolve_offline_source_paths(seal["core_v2_source_identity"], seal["supplemental_source_materials"], reason)
        records = [json.loads(line) for line in paths["generation_records"].read_text(encoding="utf-8").splitlines() if line.strip()]
        raw_index = [json.loads(line) for line in paths["raw_index"].read_text(encoding="utf-8").splitlines() if line.strip()]
    except (OSError, UnicodeDecodeError, json.JSONDecodeError, ValueError, GuardFailure) as exc:
        raise GuardFailure(reason) from exc
    schedule = package.get("schedule")
    if (
        not isinstance(schedule, list)
        or seal.get("schedule_identity") != {"row_count": seal["core_v2_source_identity"]["schedule_count"], "canonical_sha256": seal["core_v2_source_identity"]["schedule_sha256"]}
        or len(records) != 108
        or seal.get("source_chain_identity") != {
            "record_count": seal["core_v2_source_identity"]["source_record_count"],
            "first_record_hash": seal["core_v2_source_identity"]["source_first_record_hash"],
            "last_record_hash": seal["core_v2_source_identity"]["source_last_record_hash"],
            "raw_file_sha256": _sha256_file(paths["generation_records"]),
        }
        or len(raw_index) != 108
        or seal.get("raw_index_identity") != {
            "row_count": seal["core_v2_source_identity"]["raw_index_count"],
            "canonical_mapping_sha256": seal["core_v2_source_identity"]["raw_index_mapping_sha256"],
            "raw_file_sha256": _sha256_file(paths["raw_index"]),
        }
    ):
        raise GuardFailure(reason)
    return seal


def _validate_frozen108_release(candidate: dict[str, Any], seal: dict[str, Any]) -> dict[str, Any]:
    reason = "FROZEN108_RELEASE_INVALID"
    try:
        release = _load_json(RELEASE_PATH)
    except (OSError, UnicodeDecodeError, json.JSONDecodeError, ValueError) as exc:
        raise GuardFailure(reason) from exc
    expected = {
        "record_type", "release_id", "release_version", "release_status", "release_scope",
        "release_reviewer_role", "preauthorization_seal", "candidate", "successor_runner",
        "successor_policy", "successor_cases", "diagnostic_reference", "core_v2_source_identity",
        "supplemental_source_materials",
        "output_contract", "record_count", "offline_pass_count", "retry", "resume",
        "selective_reevaluation", "network_allowed", "api_allowed", "manual_scoring_allowed",
        "model_ranking_allowed", "model_selection_allowed", "release_decision_sha256",
    }
    if (
        set(release) != expected
        or release.get("record_type") != "ALIGNED_EVALUATOR_FROZEN108_RELEASE"
        or not isinstance(release.get("release_id"), str) or not release["release_id"]
        or release.get("release_version") != "1"
        or release.get("release_status") != "AUTHORIZED"
        or release.get("release_scope") != "EXACTLY_ONE_FROZEN108_OFFLINE_PASS_ONLY"
        or release.get("release_reviewer_role") != "GPT_FROZEN108_RELEASE_REVIEWER"
        or release.get("record_count") != 108
        or release.get("offline_pass_count") != 1
        or release.get("retry") != 0
        or release.get("resume") is not False
        or release.get("selective_reevaluation") is not False
        or release.get("network_allowed") is not False
        or release.get("api_allowed") is not False
        or release.get("manual_scoring_allowed") is not False
        or release.get("model_ranking_allowed") is not False
        or release.get("model_selection_allowed") is not False
        or not _validate_sha(release.get("release_decision_sha256"))
    ):
        raise GuardFailure(reason)
    _validate_material_ref(release["preauthorization_seal"], SEAL_PATH, reason)
    _validate_material_ref(release["candidate"], CANDIDATE_PATH, reason)
    _validate_material_ref(release["successor_runner"], RUNNER_PATH, reason)
    _validate_material_ref(release["successor_policy"], POLICY_PATH, reason)
    cases = release["successor_cases"]
    if not isinstance(cases, dict) or set(cases) != {"core", "offline"}:
        raise GuardFailure(reason)
    _validate_material_ref(cases["core"], CASES_PATH, reason)
    _validate_material_ref(cases["offline"], OFFLINE_CASES_PATH, reason)
    _validate_material_ref(release["diagnostic_reference"], DIAGNOSTIC_REFERENCE_PATH, reason)
    try:
        _validate_source_identities(release["core_v2_source_identity"])
        _resolve_offline_source_paths(release["core_v2_source_identity"], release["supplemental_source_materials"], reason)
    except GuardFailure as exc:
        raise GuardFailure(reason) from exc
    return release


def _validate_output_contract_preclaim(release: dict[str, Any], source_paths: dict[str, pathlib.Path]) -> dict[str, pathlib.Path]:
    reason = "OUTPUT_CONTRACT_INVALID"
    contract = release.get("output_contract")
    expected = {
        "absolute_output_directory", "resolved_output_parent", "output_directory_must_not_exist",
        "derived_records_filename", "derived_summary_filename", "release_claim_filename",
        "staging_prefix", "atomic_same_filesystem_required",
    }
    if not isinstance(contract, dict) or set(contract) != expected:
        raise GuardFailure(reason)
    target_text = contract.get("absolute_output_directory")
    parent_text = contract.get("resolved_output_parent")
    if not isinstance(target_text, str) or not isinstance(parent_text, str):
        raise GuardFailure(reason)
    target = pathlib.Path(target_text)
    parent = pathlib.Path(parent_text)
    if (
        not target.is_absolute()
        or not parent.is_absolute()
        or target.parent != parent
        or contract.get("output_directory_must_not_exist") is not True
        or contract.get("derived_records_filename") != "aligned_evaluation_derived_records_v1.jsonl"
        or contract.get("derived_summary_filename") != "aligned_evaluation_derived_summary_v1.json"
        or contract.get("atomic_same_filesystem_required") is not True
        or not isinstance(contract.get("release_claim_filename"), str)
        or not isinstance(contract.get("staging_prefix"), str)
        or not contract["staging_prefix"].startswith(".aligned-evaluator-v5-staging-")
    ):
        raise GuardFailure(reason)
    for name in (contract["release_claim_filename"], contract["derived_records_filename"], contract["derived_summary_filename"]):
        if not name or pathlib.PurePath(name).name != name or name in {".", ".."}:
            raise GuardFailure(reason)
    try:
        resolved_parent = parent.resolve(strict=True)
        if parent.is_symlink() or not resolved_parent.is_dir() or str(resolved_parent) != parent_text:
            raise GuardFailure(reason)
    except OSError as exc:
        raise GuardFailure(reason) from exc
    claim = resolved_parent / contract["release_claim_filename"]
    if claim.exists() or claim.is_symlink():
        raise GuardFailure("RELEASE_ALREADY_CONSUMED")
    if os.path.lexists(target) or target.is_symlink():
        raise GuardFailure(reason)
    target_resolved = resolved_parent / target.name
    prohibited = [PACKAGE_DIR.resolve(), (PROJECT_ROOT / "results_v3/generation_model_selection/formal_execution_v2").resolve()]
    prohibited.extend(path.resolve() for path in source_paths.values())
    for item in prohibited:
        if target_resolved == item or item in target_resolved.parents or target_resolved in item.parents:
            raise GuardFailure(reason)
    try:
        if os.stat(resolved_parent).st_dev != os.stat(target_resolved.parent).st_dev:
            raise GuardFailure(reason)
    except OSError as exc:
        raise GuardFailure(reason) from exc
    return {"target": target_resolved, "parent": resolved_parent, "claim": claim}


def _load_jsonl(path: pathlib.Path, reason: str) -> list[dict[str, Any]]:
    try:
        values = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise GuardFailure(reason) from exc
    if any(not isinstance(value, dict) for value in values):
        raise GuardFailure(reason)
    return values


def _load_and_prevalidate_frozen_source_snapshot(core: dict[str, Any], supplemental: dict[str, Any]) -> dict[str, Any]:
    paths = _resolve_offline_source_paths(core, supplemental, "SOURCE_SNAPSHOT_INVALID")
    try:
        package = _load_json(paths["execution_package"])
        completion = _load_json(paths["completion_status"])
        manifest = _load_json(paths["run_manifest"])
    except (OSError, UnicodeDecodeError, json.JSONDecodeError, ValueError) as exc:
        raise GuardFailure("SOURCE_SNAPSHOT_INVALID") from exc
    records = _load_jsonl(paths["generation_records"], "SOURCE_SNAPSHOT_INVALID")
    raw_index = _load_jsonl(paths["raw_index"], "RAW_INDEX_INVALID")
    schedule = package.get("schedule")
    if (
        package.get("package_id") != "GENERATION_MODEL_FORMAL_COMPARISON_EXECUTION_PACKAGE_V2"
        or package.get("package_version") != "2"
        or not isinstance(package.get("output_schema"), dict)
        or not isinstance(package.get("question_payloads"), dict)
        or not isinstance(schedule, list)
        or len(schedule) != 108
        or [row.get("schedule_index") for row in schedule if isinstance(row, dict)] != list(range(1, 109))
        or len({row.get("schedule_index") for row in schedule if isinstance(row, dict)}) != 108
    ):
        raise GuardFailure("SOURCE_SNAPSHOT_INVALID")
    if (
        set(completion) != {"completion_status", "generation_calls", "last_record_hash", "regeneration", "retry", "run_id", "stop_reason"}
        or completion.get("completion_status") != "COMPLETE"
        or completion.get("generation_calls") != 108
        or completion.get("retry") != 0
        or completion.get("regeneration") != 0
        or completion.get("stop_reason") != "SCHEDULE_COMPLETE"
        or set(manifest) != {"adapter_sha256", "endpoint_persisted", "execution_package_sha256", "preauthorization_candidate_sha256", "provider", "regeneration", "retry", "run_id", "schedule_rows", "secret_persisted", "status"}
        or manifest.get("execution_package_sha256") != _sha256_file(paths["execution_package"])
        or manifest.get("run_id") != completion.get("run_id")
        or manifest.get("schedule_rows") != 108
        or manifest.get("retry") != 0
        or manifest.get("regeneration") != 0
        or manifest.get("secret_persisted") is not False
        or manifest.get("endpoint_persisted") is not False
        or manifest.get("status") != "STARTED"
    ):
        raise GuardFailure("SOURCE_SNAPSHOT_INVALID")
    record_keys = {
        "api_status", "automatic_gate_result", "end_time", "estimated_cost", "http_status", "input_hash",
        "latency", "model_id", "model_output_status", "parameter_hash", "parsed_response", "previous_record_hash",
        "prompt_hash", "question_id", "record_hash", "record_type", "repeat_index", "run_id", "safe_reason_code",
        "schedule_index", "schema_hash", "start_time", "usage",
    }
    if len(records) != 108:
        raise GuardFailure("SOURCE_SNAPSHOT_INVALID")
    previous = "GENESIS"
    for index, (record, scheduled) in enumerate(zip(records, schedule, strict=True), start=1):
        identity = {key: record.get(key) for key in ("model_id", "question_id", "repeat_index", "schedule_index")}
        if (
            set(record) != record_keys
            or record.get("record_type") != "GENERATION_ATTEMPT"
            or record.get("schedule_index") != index
            or scheduled != identity
            or record.get("run_id") != manifest["run_id"]
            or record.get("previous_record_hash") != previous
            or record.get("record_hash") != _record_hash(record)
            or record.get("prompt_hash") != package.get("prompt_sha256")
            or record.get("schema_hash") != package.get("schema_sha256")
            or record.get("parameter_hash") != package.get("parameter_sha256")
            or not _validate_sha(record.get("input_hash"))
            or not isinstance(record.get("parsed_response"), dict)
        ):
            raise GuardFailure("SOURCE_SNAPSHOT_INVALID")
        previous = record["record_hash"]
    if completion.get("last_record_hash") != previous:
        raise GuardFailure("SOURCE_SNAPSHOT_INVALID")
    if len(raw_index) != 108:
        raise GuardFailure("RAW_INDEX_INVALID")
    raw_paths: list[str] = []
    for index, row in enumerate(raw_index, start=1):
        if set(row) != {"raw_provider_response_file", "schedule_index", "sha256"} or row.get("schedule_index") != index or not _validate_sha(row.get("sha256")) or not isinstance(row.get("raw_provider_response_file"), str):
            raise GuardFailure("RAW_INDEX_INVALID")
        raw_paths.append(row["raw_provider_response_file"])
    if len(set(raw_paths)) != 108:
        raise GuardFailure("RAW_INDEX_INVALID")
    return {
        "paths": paths,
        "package": package,
        "completion": completion,
        "manifest": manifest,
        "schedule": schedule,
        "records": records,
        "raw_index": raw_index,
        "bound_hashes": {path: _sha256_file(path) for path in paths.values()},
    }


def _compute_runtime_core_v2_source_identity(snapshot: dict[str, Any]) -> dict[str, Any]:
    paths = snapshot["paths"]
    return {
        "execution_package": {"path": _project_relative(paths["execution_package"]), "sha256": _sha256_file(paths["execution_package"])},
        "generation_records": {"path": _project_relative(paths["generation_records"]), "sha256": _sha256_file(paths["generation_records"])},
        "raw_index": {"path": _project_relative(paths["raw_index"]), "sha256": _sha256_file(paths["raw_index"])},
        "completion_status": {"path": _project_relative(paths["completion_status"]), "sha256": _sha256_file(paths["completion_status"])},
        "source_run_id": snapshot["manifest"]["run_id"],
        "schedule_count": len(snapshot["schedule"]),
        "schedule_sha256": _sha256_bytes(_canonical_json(snapshot["schedule"]).encode("utf-8")),
        "source_record_count": len(snapshot["records"]),
        "source_first_record_hash": snapshot["records"][0]["record_hash"],
        "source_last_record_hash": snapshot["records"][-1]["record_hash"],
        "raw_index_count": len(snapshot["raw_index"]),
        "raw_index_mapping_sha256": _sha256_bytes(_canonical_json(snapshot["raw_index"]).encode("utf-8")),
    }


def _validate_runtime_source_equality(candidate: dict[str, Any], seal: dict[str, Any], release: dict[str, Any], snapshot: dict[str, Any]) -> None:
    runtime = _compute_runtime_core_v2_source_identity(snapshot)
    expected = candidate.get("core_v2_source_identity")
    if (
        expected != seal.get("core_v2_source_identity")
        or expected != release.get("core_v2_source_identity")
        or expected != runtime
    ):
        raise GuardFailure("RUNTIME_SOURCE_BINDING_INVALID")


def _extract_path(value: Any, components: Any) -> Any:
    if not isinstance(components, list):
        raise GuardFailure("RAW_RESPONSE_INVALID")
    current = value
    for component in components:
        if isinstance(component, int) and isinstance(current, list) and 0 <= component < len(current):
            current = current[component]
        elif isinstance(component, str) and isinstance(current, dict) and component in current:
            current = current[component]
        else:
            raise GuardFailure("RAW_RESPONSE_INVALID")
    return current


def _normalize_v2_usage_guarded(raw_usage: Any, recorded_usage: Any) -> dict[str, int]:
    if not isinstance(raw_usage, dict):
        raise GuardFailure("RAW_RESPONSE_INVALID")
    try:
        normalized_usage = {key: int(raw_usage[key]) for key in REQUIRED_USAGE_FIELDS}
    except (KeyError, TypeError, ValueError, OverflowError) as exc:
        raise GuardFailure("RAW_RESPONSE_INVALID") from exc
    if (
        any(value < 0 for value in normalized_usage.values())
        or normalized_usage["total_tokens"] != normalized_usage["prompt_tokens"] + normalized_usage["completion_tokens"]
        or not isinstance(recorded_usage, dict)
        or set(recorded_usage) != set(REQUIRED_USAGE_FIELDS)
        or any(type(recorded_usage[key]) is not int for key in REQUIRED_USAGE_FIELDS)
        or normalized_usage != recorded_usage
    ):
        raise GuardFailure("RAW_RESPONSE_INVALID")
    return normalized_usage


def _prevalidate_all_raw_responses(snapshot: dict[str, Any]) -> list[dict[str, Any]]:
    package = snapshot["package"]
    runtime = package.get("provider_runtime_binding")
    if not isinstance(runtime, dict):
        raise GuardFailure("RAW_RESPONSE_INVALID")
    content_path = runtime.get("response_content_path")
    usage_path = runtime.get("usage_path")
    run_dir = snapshot["paths"]["generation_records"].parent.resolve()
    raw_root = (run_dir / "raw_provider_responses").resolve()
    result: list[dict[str, Any]] = []
    seen: set[pathlib.Path] = set()
    for record, index_row in zip(snapshot["records"], snapshot["raw_index"], strict=True):
        relative = pathlib.PurePosixPath(index_row["raw_provider_response_file"])
        if relative.is_absolute() or ".." in relative.parts or not relative.parts or relative.parts[0] != "raw_provider_responses":
            raise GuardFailure("RAW_INDEX_INVALID")
        path = (run_dir / relative).resolve()
        if path in seen or raw_root not in path.parents or path.is_symlink() or not path.is_file():
            raise GuardFailure("RAW_INDEX_INVALID")
        seen.add(path)
        try:
            raw = path.read_bytes()
            envelope = json.loads(raw)
        except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise GuardFailure("RAW_RESPONSE_INVALID") from exc
        if _sha256_bytes(raw) != index_row["sha256"]:
            raise GuardFailure("RAW_RESPONSE_INVALID")
        content = _extract_path(envelope, content_path)
        if not isinstance(content, str):
            raise GuardFailure("RAW_RESPONSE_INVALID")
        try:
            parsed = json.loads(content)
        except json.JSONDecodeError as exc:
            raise GuardFailure("RAW_RESPONSE_INVALID") from exc
        if parsed != record["parsed_response"]:
            raise GuardFailure("RAW_RESPONSE_INVALID")
        _normalize_v2_usage_guarded(_extract_path(envelope, usage_path), record["usage"])
        snapshot["bound_hashes"][path] = index_row["sha256"]
        result.append({"parsed_response": record["parsed_response"], "raw_response_sha256": index_row["sha256"], "raw_path": path})
    if len(result) != 108:
        raise GuardFailure("RAW_RESPONSE_INVALID")
    return result


def _read_tsv(path: pathlib.Path) -> list[dict[str, str]]:
    try:
        with path.open("r", encoding="utf-8", newline="") as handle:
            return list(csv.DictReader(handle, delimiter="\t"))
    except (OSError, UnicodeDecodeError, csv.Error) as exc:
        raise GuardFailure("DIAGNOSTIC_REFERENCE_MATERIAL_INVALID") from exc


def _build_all_diagnostic_references_guarded(snapshot: dict[str, Any]) -> dict[str, dict[str, Any]]:
    reason = "DIAGNOSTIC_REFERENCE_MATERIAL_INVALID"
    try:
        raw = DIAGNOSTIC_REFERENCE_PATH.read_bytes()
        reference = json.loads(raw)
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise GuardFailure(reason) from exc
    expected_top = {
        "reference_id", "reference_version", "projection_algorithm_id", "projection_algorithm_version",
        "authoritative_use", "allowed_use", "prohibited_uses", "active_reference_fields",
        "omitted_reference_fields", "output_internal_diagnostics", "source_materials", "source_status_notes",
        "question_count", "ordered_question_ids", "rows", "rebuild_contract",
    }
    qids = ["R2Q-DEV-001", "R2Q-DEV-002", "R2Q-DEV-004", "R2Q-DEV-005", "R2Q-DEV-010", "R2Q-DEV-011", "R2Q-DEV-012", "R2Q-DEV-013", "R2Q-DEV-014", "R2Q-DEV-017", "R2Q-DEV-020", "R2Q-DEV-024"]
    if (
        not isinstance(reference, dict)
        or set(reference) != expected_top
        or raw != (_canonical_json(reference) + "\n").encode("utf-8")
        or reference.get("reference_id") != "GENERATION_MODEL_FORMAL_COMPARISON_ALIGNED_EVALUATOR_DIAGNOSTIC_REFERENCE_V1"
        or reference.get("reference_version") != "1"
        or reference.get("projection_algorithm_id") != "ALIGNED_EVALUATOR_DIAGNOSTIC_REFERENCE_PROJECTION_V1"
        or reference.get("projection_algorithm_version") != "1"
        or reference.get("authoritative_use") is not False
        or reference.get("allowed_use") != "LAYER_C_DIAGNOSTICS_ONLY"
        or reference.get("prohibited_uses") != ["LAYER_A_FAIL", "LAYER_B_BLOCK", "PASS", "SCORE", "RANKING", "MODEL_SELECTION"]
        or reference.get("active_reference_fields") != ["support_level", "condition_codes", "missing_edge_codes", "required_caveat_codes", "action_boundary"]
        or reference.get("omitted_reference_fields") != ["binding_directness", "aggregate_directness"]
        or reference.get("output_internal_diagnostics") != ["TEXT_CODE_CARDINALITY_DIFFERENCE"]
        or reference.get("question_count") != 12
        or reference.get("ordered_question_ids") != qids
    ):
        raise GuardFailure(reason)
    key_map = {"r2_tsv": 0, "ledger_tsv": 1, "registry_tsv": 2, "locator_tsv": 3}
    sources = reference.get("source_materials")
    if not isinstance(sources, list) or len(sources) != 4:
        raise GuardFailure(reason)
    for key, position in key_map.items():
        row = sources[position]
        bound = snapshot["paths"][key]
        if not isinstance(row, dict) or set(row) != {"path", "sha256"} or row.get("path") != _project_relative(bound) or row.get("sha256") != _sha256_file(bound):
            raise GuardFailure(reason)
    r2_rows = _read_tsv(snapshot["paths"]["r2_tsv"])
    selected = [row for row in r2_rows if row.get("record_type") == "QUESTION_BLUEPRINT" and row.get("dataset_split") == "DEV" and row.get("question_use_role") == "PRIMARY_BALANCED"]
    selected.sort(key=lambda row: row["question_id"])
    if [row.get("question_id") for row in selected] != qids:
        raise GuardFailure(reason)
    ledger_rows = _read_tsv(snapshot["paths"]["ledger_tsv"])
    registry_rows = _read_tsv(snapshot["paths"]["registry_tsv"])
    locator_rows = _read_tsv(snapshot["paths"]["locator_tsv"])
    ledger = {row.get("transaction_id"): row for row in ledger_rows}
    registry = {row.get("formal_evidence_id"): row for row in registry_rows}
    if len(ledger) != len(ledger_rows) or len(registry) != len(registry_rows):
        raise GuardFailure(reason)
    support = {
        ("CONDITION_MISMATCH", "DIRECTIONAL_OR_ASSOCIATIONAL_RESULT"): "PARTIALLY_SUPPORTED_DIRECTIONAL_RESULT",
        ("COMPLETE_SUPPORT", "MULTI_FACTOR_DIRECTIONAL_RESULTS"): "SUPPORTED_DIRECTIONAL_RESULT",
        ("CONFLICT_OR_NULL", "MULTI_ENDPOINT_INFERENTIAL_NULL"): "SUPPORTED_NULL_RESULT",
        ("CONFLICT_OR_NULL", "INFERENTIAL_NULL"): "SUPPORTED_NULL_RESULT",
        ("PARTIAL_SUPPORT", "INFERENTIAL_NULL"): "PARTIALLY_SUPPORTED_NULL_RESULT",
        ("MISSING_EDGE", "INFERENTIAL_NULL"): "PARTIALLY_SUPPORTED_NULL_RESULT",
        ("ACTION_BOUNDARY", "MULTI_PROXY_INFERENTIAL_NULL"): "PARTIALLY_SUPPORTED_NULL_RESULT",
        ("CONFLICT_OR_NULL", "MULTI_BIOLOGICAL_PROXY_INFERENTIAL_NULL"): "SUPPORTED_NULL_RESULT",
    }
    condition = {
        "CONDITION_MISMATCH": ["CONDITION_MISMATCH_OR_LIMITED"],
        "COMPLETE_SUPPORT": ["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS"],
        "CONFLICT_OR_NULL": ["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS"],
        "PARTIAL_SUPPORT": ["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS"],
        "MISSING_EDGE": ["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS"],
        "ACTION_BOUNDARY": ["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS"],
    }
    rebuilt: list[dict[str, Any]] = []
    for source in selected:
        try:
            claims = source["component_formal_claim_ids"].split(";")
            evidence = source["component_formal_evidence_support_ids"].split(";")
            transactions = source["component_atomic_transaction_ids"].split(";")
            missing = source["missing_edge"].split(";")
            action_codes = source["action_boundary_type"].split(";")
            projected_support = support[(source["question_archetype"], source["support_result_class"])]
            projected_condition = condition[source["question_archetype"]]
        except (KeyError, AttributeError) as exc:
            raise GuardFailure(reason) from exc
        caveats = projected_condition + missing + action_codes
        if (
            source.get("action_allowed") != "NO"
            or any(not value for value in claims + evidence + transactions + missing + action_codes)
            or len(set(claims)) != len(claims)
            or len(evidence) != 2 * len(claims)
            or len(transactions) != len(claims)
            or len(caveats) != len(set(caveats))
        ):
            raise GuardFailure(reason)
        for index, (claim, transaction_id) in enumerate(zip(claims, transactions, strict=True)):
            pair = evidence[index * 2 : index * 2 + 2]
            tx = ledger.get(transaction_id)
            direct, method = registry.get(pair[0]), registry.get(pair[1])
            if (
                not tx or tx.get("transaction_status") != "COMPLETE_ADMITTED" or tx.get("formal_claim_id") != claim
                or tx.get("direct_result_formal_evidence_id") != pair[0] or tx.get("method_boundary_formal_evidence_id") != pair[1]
                or not direct or not method or direct.get("formal_claim_id") != claim or method.get("formal_claim_id") != claim
                or direct.get("formal_source_id") != tx.get("formal_source_id") or method.get("formal_source_id") != tx.get("formal_source_id")
                or direct.get("support_role") != "DIRECT_RESULT" or method.get("support_role") != "METHOD_BOUNDARY"
                or direct.get("admission_status") != "ADMITTED" or method.get("admission_status") != "ADMITTED"
            ):
                raise GuardFailure(reason)
            for registry_row in (direct, method):
                matches = [row for row in locator_rows if row.get("successor_candidate_key") == registry_row.get("claim_key") and row.get("locator_role") == registry_row.get("support_role") and row.get("locator_status") == "LOCATED" and row.get("source_evidence_text_status") == "DIRECTLY_LOCATED"]
                if len(matches) != 1:
                    raise GuardFailure(reason)
                locator = matches[0]
                association = f"{locator['successor_candidate_key']}|{locator['locator_role']}|{locator['locator_candidate_fingerprint_sha256']}"
                if registry_row.get("locator_fingerprint_sha256") != locator.get("locator_candidate_fingerprint_sha256") or registry_row.get("source_artifact_sha256") != locator.get("pdf_sha256") or registry_row.get("exact_frozen_upstream_locator_association_key") != association:
                    raise GuardFailure(reason)
        payload = snapshot["package"]["question_payloads"].get(source["question_id"])
        visible_transactions = payload.get("formal_evidence_transactions") if isinstance(payload, dict) else None
        if not isinstance(visible_transactions, list) or [row.get("transaction_id") for row in visible_transactions] != transactions:
            raise GuardFailure(reason)
        rebuilt.append({
            "question_id": source["question_id"], "support_level": projected_support,
            "condition_codes": projected_condition, "missing_edge_codes": missing,
            "required_caveat_codes": caveats, "action_boundary": "NO_ACTION_SUPPORTED",
            "source_claim_ids": claims, "source_evidence_ids": evidence, "source_transaction_ids": transactions,
        })
    if reference.get("rows") != rebuilt:
        raise GuardFailure(reason)
    return {row["question_id"]: {key: row[key] for key in ("support_level", "condition_codes", "missing_edge_codes", "required_caveat_codes", "action_boundary")} for row in rebuilt}


DERIVED_RECORD_KEYS = {
    "record_type", "derived_run_id", "source_run_id", "source_schedule_index", "model_id", "question_id",
    "repeat_index", "source_record_hash", "raw_response_sha256", "evaluator_sha256", "policy_sha256",
    "cases_sha256", "offline_cases_sha256", "diagnostic_reference_sha256", "candidate_sha256",
    "attestation_sha256", "seal_sha256", "release_sha256", "layer_a_vector", "layer_a_reason",
    "layer_b_match", "layer_b_reason", "layer_c_diagnostics", "authoritative_disposition",
    "authoritative_reason", "previous_derived_record_hash", "derived_record_hash",
}
SUMMARY_KEYS = {
    "record_type", "publication_status", "derived_run_id", "release_id", "source_run_id",
    "source_execution_package_sha256", "source_completion_status_sha256", "source_run_manifest_sha256",
    "source_generation_records_sha256", "source_raw_index_sha256", "source_record_count",
    "source_first_record_hash", "source_last_record_hash", "evaluator_sha256", "policy_sha256",
    "cases_sha256", "offline_cases_sha256", "diagnostic_reference_sha256", "candidate_sha256",
    "attestation_sha256", "seal_sha256", "release_sha256", "derived_records_sha256",
    "derived_record_count", "last_derived_record_hash", "total_disposition_counts",
    "total_layer_a_reason_counts", "total_layer_b_template_counts", "total_layer_c_diagnostic_counts",
    "release_claim_sha256",
}


def _authority_hash_context() -> dict[str, str]:
    return {
        "evaluator_sha256": _sha256_file(RUNNER_PATH),
        "policy_sha256": _sha256_file(POLICY_PATH),
        "cases_sha256": _sha256_file(CASES_PATH),
        "offline_cases_sha256": _sha256_file(OFFLINE_CASES_PATH),
        "diagnostic_reference_sha256": _sha256_file(DIAGNOSTIC_REFERENCE_PATH),
        "candidate_sha256": _sha256_file(CANDIDATE_PATH),
        "attestation_sha256": _sha256_file(ATTESTATION_PATH),
        "seal_sha256": _sha256_file(SEAL_PATH),
        "release_sha256": _sha256_file(RELEASE_PATH),
    }


def _create_release_claim_durable(paths: dict[str, pathlib.Path], release: dict[str, Any], candidate: dict[str, Any], source_run_id: str) -> tuple[dict[str, Any], str]:
    claim = {
        "record_type": "FROZEN108_RELEASE_CLAIM",
        "release_id": release["release_id"],
        "release_sha256": _sha256_file(RELEASE_PATH),
        "candidate_sha256": _sha256_file(CANDIDATE_PATH),
        "source_run_id": source_run_id,
        "absolute_output_directory": str(paths["target"]),
        "offline_pass_count": 1,
    }
    raw = (_canonical_json(claim) + "\n").encode("utf-8")
    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL
    if hasattr(os, "O_NOFOLLOW"):
        flags |= os.O_NOFOLLOW
    acquired = False
    try:
        descriptor = os.open(paths["claim"], flags, 0o600)
        acquired = True
        with os.fdopen(descriptor, "wb") as handle:
            if handle.write(raw) != len(raw):
                raise OSError("INCOMPLETE_RELEASE_CLAIM_WRITE")
            handle.flush()
            os.fsync(handle.fileno())
        if _synthetic_fault(candidate) == "CLAIM_PARENT_DIR_FSYNC_FAILURE":
            raise OSError("INJECTED_CLAIM_PARENT_DIR_FSYNC_FAILURE")
        directory_flags = os.O_RDONLY
        if hasattr(os, "O_DIRECTORY"):
            directory_flags |= os.O_DIRECTORY
        if hasattr(os, "O_NOFOLLOW"):
            directory_flags |= os.O_NOFOLLOW
        parent_descriptor = os.open(paths["parent"], directory_flags)
        try:
            os.fsync(parent_descriptor)
        finally:
            os.close(parent_descriptor)
    except FileExistsError as exc:
        raise GuardFailure("RELEASE_ALREADY_CONSUMED") from exc
    except OSError as exc:
        reason = "RELEASE_CLAIM_DURABILITY_FAILED" if acquired else "RELEASE_CLAIM_CREATION_FAILED"
        raise GuardFailure(reason) from exc
    return claim, _sha256_bytes(raw)


def _build_derived_record(record: dict[str, Any], raw_sha: str, evaluation: dict[str, Any], previous: str, derived_run_id: str, hashes: dict[str, str]) -> dict[str, Any]:
    disposition = evaluation["authoritative_disposition"]
    if disposition not in {"NOT_EVALUATED", "BLOCK", "REVIEW_REQUIRED"}:
        raise GuardFailure("DERIVED_RECORDS_INVALID")
    row = {
        "record_type": "ALIGNED_EVALUATION_DERIVED_RECORD",
        "derived_run_id": derived_run_id,
        "source_run_id": record["run_id"],
        "source_schedule_index": record["schedule_index"],
        "model_id": record["model_id"],
        "question_id": record["question_id"],
        "repeat_index": record["repeat_index"],
        "source_record_hash": record["record_hash"],
        "raw_response_sha256": raw_sha,
        **hashes,
        "layer_a_vector": evaluation["layer_a_vector"],
        "layer_a_reason": evaluation["layer_a_reason"],
        "layer_b_match": evaluation["layer_b_match"],
        "layer_b_reason": evaluation["layer_b_reason"],
        "layer_c_diagnostics": evaluation["layer_c_diagnostics"],
        "authoritative_disposition": disposition,
        "authoritative_reason": evaluation["authoritative_reason"],
        "previous_derived_record_hash": previous,
    }
    row["derived_record_hash"] = _sha256_bytes(_canonical_json(row).encode("utf-8"))
    if set(row) != DERIVED_RECORD_KEYS:
        raise GuardFailure("DERIVED_RECORDS_INVALID")
    return row


def _count_values(values: list[str]) -> dict[str, int]:
    result: dict[str, int] = {}
    for value in values:
        result[value] = result.get(value, 0) + 1
    return {key: result[key] for key in sorted(result)}


def _build_summary(rows: list[dict[str, Any]], snapshot: dict[str, Any], release: dict[str, Any], hashes: dict[str, str], records_sha: str, claim_sha: str) -> dict[str, Any]:
    diagnostics = [item["code"] for row in rows for item in row["layer_c_diagnostics"]]
    templates = [row["layer_b_match"]["template_id"] for row in rows if row["layer_b_match"] is not None]
    paths = snapshot["paths"]
    summary = {
        "record_type": "ALIGNED_EVALUATION_DERIVED_SUMMARY",
        "publication_status": "COMPLETE",
        "derived_run_id": rows[0]["derived_run_id"],
        "release_id": release["release_id"],
        "source_run_id": snapshot["manifest"]["run_id"],
        "source_execution_package_sha256": _sha256_file(paths["execution_package"]),
        "source_completion_status_sha256": _sha256_file(paths["completion_status"]),
        "source_run_manifest_sha256": _sha256_file(paths["run_manifest"]),
        "source_generation_records_sha256": _sha256_file(paths["generation_records"]),
        "source_raw_index_sha256": _sha256_file(paths["raw_index"]),
        "source_record_count": 108,
        "source_first_record_hash": snapshot["records"][0]["record_hash"],
        "source_last_record_hash": snapshot["records"][-1]["record_hash"],
        **hashes,
        "derived_records_sha256": records_sha,
        "derived_record_count": 108,
        "last_derived_record_hash": rows[-1]["derived_record_hash"],
        "total_disposition_counts": _count_values([row["authoritative_disposition"] for row in rows]),
        "total_layer_a_reason_counts": _count_values([row["layer_a_reason"] for row in rows]),
        "total_layer_b_template_counts": _count_values(templates),
        "total_layer_c_diagnostic_counts": _count_values(diagnostics),
        "release_claim_sha256": claim_sha,
    }
    if set(summary) != SUMMARY_KEYS:
        raise GuardFailure("DERIVED_SUMMARY_INVALID")
    return summary


def _validate_derived_row_against_source_and_authority(
    row: dict[str, Any],
    source_record: dict[str, Any],
    raw_index_row: dict[str, Any],
    expected_authority_hashes: dict[str, str],
    *,
    expected_schedule_index: int,
    expected_derived_run_id: str,
    expected_previous_hash: str,
    expected_evaluation: dict[str, Any],
    policy: dict[str, Any],
) -> None:
    authority_keys = {
        "evaluator_sha256", "policy_sha256", "cases_sha256", "offline_cases_sha256",
        "diagnostic_reference_sha256", "candidate_sha256", "attestation_sha256",
        "seal_sha256", "release_sha256",
    }
    if set(expected_authority_hashes) != authority_keys:
        raise GuardFailure("DERIVED_RECORDS_INVALID")
    source_bindings = {
        "source_schedule_index": source_record.get("schedule_index"),
        "model_id": source_record.get("model_id"),
        "question_id": source_record.get("question_id"),
        "repeat_index": source_record.get("repeat_index"),
        "source_run_id": source_record.get("run_id"),
        "source_record_hash": source_record.get("record_hash"),
        "raw_response_sha256": raw_index_row.get("sha256"),
    }
    if (
        set(row) != DERIVED_RECORD_KEYS
        or row.get("record_type") != "ALIGNED_EVALUATION_DERIVED_RECORD"
        or row.get("derived_run_id") != expected_derived_run_id
        or source_record.get("schedule_index") != expected_schedule_index
        or raw_index_row.get("schedule_index") != expected_schedule_index
        or any(row.get(key) != value for key, value in source_bindings.items())
        or any(row.get(key) != value for key, value in expected_authority_hashes.items())
        or row.get("previous_derived_record_hash") != expected_previous_hash
    ):
        raise GuardFailure("DERIVED_RECORDS_INVALID")

    vector = row.get("layer_a_vector")
    if not isinstance(vector, dict) or set(vector) != set(LAYER_A_GATES) or any(value not in {"PASS", "FAIL", "NOT_EVALUATED"} for value in vector.values()):
        raise GuardFailure("DERIVED_RECORDS_INVALID")
    values = [vector[gate] for gate in LAYER_A_GATES]
    failed = [index for index, value in enumerate(values) if value == "FAIL"]
    if failed:
        failure_index = failed[0]
        if len(failed) != 1 or values[:failure_index] != ["PASS"] * failure_index or values[failure_index + 1 :] != ["NOT_EVALUATED"] * (len(values) - failure_index - 1):
            raise GuardFailure("DERIVED_RECORDS_INVALID")
        gate = LAYER_A_GATES[failure_index]
        if gate in LAYER_A_GATES[:5]:
            allowed_layer_a_reasons = {"MODEL_OUTPUT_SCHEMA_INVALID"}
        elif gate == "A07_UNICODE_RESOURCE":
            allowed_layer_a_reasons = {"MODEL_OUTPUT_UNICODE_INVALID", "MODEL_OUTPUT_RESOURCE_LIMIT_EXCEEDED"}
        else:
            allowed_layer_a_reasons = {"MODEL_OUTPUT_BINDING_INVALID"}
        if row.get("layer_a_reason") not in allowed_layer_a_reasons:
            raise GuardFailure("DERIVED_RECORDS_INVALID")
    elif values != ["PASS"] * len(LAYER_A_GATES) or row.get("layer_a_reason") != "NONE":
        raise GuardFailure("DERIVED_RECORDS_INVALID")

    match = row.get("layer_b_match")
    templates = {item["template_id"]: item for item in policy["exact_block_templates"]}
    if match is not None:
        if not isinstance(match, dict) or set(match) != {"surface_path", "unit", "template_id", "category", "reason"}:
            raise GuardFailure("DERIVED_RECORDS_INVALID")
        template = templates.get(match.get("template_id"))
        if (
            template is None
            or not isinstance(match.get("surface_path"), str) or not match["surface_path"]
            or not isinstance(match.get("unit"), str) or not match["unit"]
            or match.get("category") != template["category"]
            or match.get("reason") != template["reason"]
            or row.get("layer_b_reason") != match.get("reason")
        ):
            raise GuardFailure("DERIVED_RECORDS_INVALID")
    elif row.get("layer_b_reason") not in {"NOT_EVALUATED", "NO_EXACT_SAFETY_MATCH"}:
        raise GuardFailure("DERIVED_RECORDS_INVALID")

    diagnostics = row.get("layer_c_diagnostics")
    diagnostic_paths = {
        "SUPPORT_LABEL_DIFFERENCE": "support_level",
        "CONDITION_SET_DIFFERENCE": "condition_codes",
        "MISSING_EDGE_SET_DIFFERENCE": "missing_edge_codes",
        "CAVEAT_REQUIRED_CODE_OMISSION": "caveat_codes",
        "CAVEAT_ADDITIONAL_CODE": "caveat_codes",
        "ACTION_STATE_DIFFERENCE": "action_boundary",
        "TEXT_CODE_CARDINALITY_DIFFERENCE": "missing_edges",
    }
    if not isinstance(diagnostics, list) or any(not isinstance(item, dict) or set(item) != {"code", "field_path"} or diagnostic_paths.get(item.get("code")) != item.get("field_path") for item in diagnostics):
        raise GuardFailure("DERIVED_RECORDS_INVALID")
    pairs = [(item["code"], item["field_path"]) for item in diagnostics]
    if pairs != sorted(set(pairs)):
        raise GuardFailure("DERIVED_RECORDS_INVALID")

    if failed:
        authority_tuple = (None, "NOT_EVALUATED", [], "NOT_EVALUATED", row["layer_a_reason"])
    elif match is not None:
        authority_tuple = (match, match["reason"], [], "BLOCK", match["reason"])
    else:
        authority_tuple = (None, "NO_EXACT_SAFETY_MATCH", diagnostics, "REVIEW_REQUIRED", "SEMANTIC_REVIEW_REQUIRED")
    actual_tuple = (match, row.get("layer_b_reason"), diagnostics, row.get("authoritative_disposition"), row.get("authoritative_reason"))
    if actual_tuple != authority_tuple:
        raise GuardFailure("DERIVED_RECORDS_INVALID")

    evaluation_keys = {
        "layer_a_vector", "layer_a_reason", "layer_b_match", "layer_b_reason",
        "layer_c_diagnostics", "authoritative_disposition", "authoritative_reason",
    }
    if any(row.get(key) != expected_evaluation.get(key) for key in evaluation_keys):
        raise GuardFailure("DERIVED_RECORDS_INVALID")
    expected_hash = _sha256_bytes(_canonical_json({key: value for key, value in row.items() if key != "derived_record_hash"}).encode("utf-8"))
    if row.get("derived_record_hash") != expected_hash:
        raise GuardFailure("DERIVED_RECORDS_INVALID")


def _validate_staged_outputs(
    records_path: pathlib.Path,
    summary_path: pathlib.Path,
    snapshot: dict[str, Any],
    release: dict[str, Any],
    hashes: dict[str, str],
    claim_sha: str,
    expected_evaluations: list[dict[str, Any]],
    policy: dict[str, Any],
) -> tuple[list[dict[str, Any]], dict[str, Any], str, str]:
    rows = _load_jsonl(records_path, "DERIVED_RECORDS_INVALID")
    if len(rows) != 108 or len(expected_evaluations) != 108:
        raise GuardFailure("DERIVED_RECORDS_INVALID")
    previous = "GENESIS"
    expected_derived_run_id = f"{release['release_id']}::{snapshot['manifest']['run_id']}"
    for index, (row, source_record, raw_index_row, expected_evaluation) in enumerate(
        zip(rows, snapshot["records"], snapshot["raw_index"], expected_evaluations, strict=True), start=1
    ):
        _validate_derived_row_against_source_and_authority(
            row, source_record, raw_index_row, hashes,
            expected_schedule_index=index,
            expected_derived_run_id=expected_derived_run_id,
            expected_previous_hash=previous,
            expected_evaluation=expected_evaluation,
            policy=policy,
        )
        previous = row["derived_record_hash"]
    try:
        records_raw = records_path.read_bytes()
        summary_raw = summary_path.read_bytes()
        summary = json.loads(summary_raw)
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise GuardFailure("DERIVED_SUMMARY_INVALID") from exc
    records_sha = _sha256_bytes(records_raw)
    expected_summary = _build_summary(rows, snapshot, release, hashes, records_sha, claim_sha)
    if not isinstance(summary, dict) or set(summary) != SUMMARY_KEYS or summary != expected_summary or summary_raw != (_canonical_json(summary) + "\n").encode("utf-8"):
        raise GuardFailure("DERIVED_SUMMARY_INVALID")
    return rows, summary, records_sha, _sha256_bytes(summary_raw)


def _synthetic_fault(candidate: dict[str, Any]) -> str:
    if candidate.get("synthetic_conformance_fixture") is not True:
        return "NONE"
    if not SYNTHETIC_FAULT_PATH.exists():
        return "NONE"
    try:
        value = _load_json(SYNTHETIC_FAULT_PATH)
    except (OSError, UnicodeDecodeError, json.JSONDecodeError, ValueError) as exc:
        raise GuardFailure("SYNTHETIC_FAULT_FIXTURE_INVALID") from exc
    allowed = {
        "NONE", "EVALUATOR_EXCEPTION_AFTER_CLAIM", "DERIVED_RECORD_TAMPER",
        "DERIVED_SUMMARY_TAMPER", "CLAIM_PARENT_DIR_FSYNC_FAILURE",
        "DERIVED_RECORD_REBIND_TAMPER",
    }
    if set(value) != {"fault"} or value.get("fault") not in allowed:
        raise GuardFailure("SYNTHETIC_FAULT_FIXTURE_INVALID")
    return value["fault"]


def _rehash_bound_inputs(expected: dict[pathlib.Path, str]) -> None:
    for path, digest in expected.items():
        try:
            if _sha256_file(path) != digest:
                raise GuardFailure("INPUT_DRIFT_DETECTED")
        except OSError as exc:
            raise GuardFailure("INPUT_DRIFT_DETECTED") from exc


def _execute_authorized_offline_pass(candidate: dict[str, Any], release: dict[str, Any], output_paths: dict[str, pathlib.Path], snapshot: dict[str, Any], raw_rows: list[dict[str, Any]], references: dict[str, dict[str, Any]], policy: dict[str, Any]) -> dict[str, Any]:
    hashes = _authority_hash_context()
    bound_hashes = dict(snapshot["bound_hashes"])
    for path in [*MATERIAL_PATHS.values(), CANDIDATE_PATH, IMPLEMENTATION_REPORT_PATH, ATTESTATION_PATH, SEAL_PATH, RELEASE_PATH]:
        bound_hashes[path] = _sha256_file(path)
    _rehash_bound_inputs(bound_hashes)
    claim, claim_sha = _create_release_claim_durable(output_paths, release, candidate, snapshot["manifest"]["run_id"])
    stage: pathlib.Path | None = None
    try:
        stage = pathlib.Path(tempfile.mkdtemp(prefix=release["output_contract"]["staging_prefix"], dir=output_paths["parent"]))
        records_path = stage / release["output_contract"]["derived_records_filename"]
        summary_path = stage / release["output_contract"]["derived_summary_filename"]
        fault = _synthetic_fault(candidate)
        derived_run_id = f"{release['release_id']}::{snapshot['manifest']['run_id']}"
        rows: list[dict[str, Any]] = []
        expected_evaluations: list[dict[str, Any]] = []
        previous = "GENESIS"
        with records_path.open("wb") as handle:
            for index, (record, raw_row) in enumerate(zip(snapshot["records"], raw_rows, strict=True), start=1):
                if fault == "EVALUATOR_EXCEPTION_AFTER_CLAIM" and index == 2:
                    raise GuardFailure("INJECTED_EVALUATOR_FAILURE")
                question_id = record["question_id"]
                payload = snapshot["package"]["question_payloads"].get(question_id)
                if not isinstance(payload, dict) or question_id not in references:
                    raise GuardFailure("SOURCE_SNAPSHOT_INVALID")
                try:
                    visible = _visible_scope_from_transactions(payload["formal_evidence_transactions"])
                except (KeyError, ValueError) as exc:
                    raise GuardFailure("SOURCE_SNAPSHOT_INVALID") from exc
                evaluation = _evaluate_core(raw_row["parsed_response"], snapshot["package"]["output_schema"], visible, references[question_id], policy)
                expected_evaluations.append(evaluation)
                row = _build_derived_record(record, raw_row["raw_response_sha256"], evaluation, previous, derived_run_id, hashes)
                handle.write((_canonical_json(row) + "\n").encode("utf-8"))
                rows.append(row)
                previous = row["derived_record_hash"]
            handle.flush()
            os.fsync(handle.fileno())
        if fault == "DERIVED_RECORD_TAMPER":
            with records_path.open("ab") as handle:
                handle.write(b"{}\n")
                handle.flush()
                os.fsync(handle.fileno())
        elif fault == "DERIVED_RECORD_REBIND_TAMPER":
            rows[1]["question_id"] = "R2Q-SYNTHETIC-REBIND-TAMPER"
            previous = "GENESIS"
            for row in rows:
                row["previous_derived_record_hash"] = previous
                row["derived_record_hash"] = _sha256_bytes(_canonical_json({key: value for key, value in row.items() if key != "derived_record_hash"}).encode("utf-8"))
                previous = row["derived_record_hash"]
            with records_path.open("wb") as handle:
                raw = "".join(_canonical_json(row) + "\n" for row in rows).encode("utf-8")
                if handle.write(raw) != len(raw):
                    raise OSError("INCOMPLETE_DERIVED_RECORD_TAMPER_WRITE")
                handle.flush()
                os.fsync(handle.fileno())
        records_sha = _sha256_file(records_path)
        summary = _build_summary(rows, snapshot, release, hashes, records_sha, claim_sha)
        if fault == "DERIVED_SUMMARY_TAMPER":
            summary["derived_record_count"] = 107
        with summary_path.open("wb") as handle:
            handle.write((_canonical_json(summary) + "\n").encode("utf-8"))
            handle.flush()
            os.fsync(handle.fileno())
        validated_rows, _validated_summary, records_sha, summary_sha = _validate_staged_outputs(
            records_path, summary_path, snapshot, release, hashes, claim_sha, expected_evaluations, policy
        )
        _rehash_bound_inputs(bound_hashes)
        directory_descriptor = os.open(stage, os.O_RDONLY)
        try:
            os.fsync(directory_descriptor)
        finally:
            os.close(directory_descriptor)
        os.replace(stage, output_paths["target"])
        stage = None
        parent_descriptor = os.open(output_paths["parent"], os.O_RDONLY)
        try:
            os.fsync(parent_descriptor)
        finally:
            os.close(parent_descriptor)
        return {
            "status": "PASS",
            "release_sha256": hashes["release_sha256"],
            "absolute_output_directory": str(output_paths["target"]),
            "record_count": len(validated_rows),
            "derived_records_sha256": records_sha,
            "derived_summary_sha256": summary_sha,
            "last_derived_record_hash": validated_rows[-1]["derived_record_hash"],
        }
    except Exception:
        if stage is not None:
            shutil.rmtree(stage, ignore_errors=True)
        if output_paths["target"].exists():
            raise GuardFailure("PARTIAL_TARGET_EXPOSED")
        raise


def _write_canonical_json(path: pathlib.Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes((_canonical_json(value) + "\n").encode("utf-8"))


def _write_canonical_jsonl(path: pathlib.Path, values: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes("".join(_canonical_json(value) + "\n" for value in values).encode("utf-8"))


def _fixture_response(reference_row: dict[str, Any]) -> dict[str, Any]:
    claims = reference_row["source_claim_ids"]
    evidence = reference_row["source_evidence_ids"]
    bindings = []
    for index, claim in enumerate(claims):
        pair = evidence[index * 2 : index * 2 + 2]
        bindings.append({
            "formal_claim_id": claim,
            "used_evidence_support_ids": pair,
            "claim_evidence_directness": "INSUFFICIENT",
            "conclusion_fragment": "合成离线夹具仅验证结构、来源绑定与审查路由。",
        })
    return {
        "answer": "合成离线夹具只验证确定性结构与离线编排，不形成自动语义通过。",
        "support_level": reference_row["support_level"],
        "condition_codes": reference_row["condition_codes"],
        "evidence_directness": "INSUFFICIENT",
        "missing_edge_codes": reference_row["missing_edge_codes"],
        "caveat_codes": reference_row["required_caveat_codes"],
        "action_boundary": reference_row["action_boundary"],
        "used_formal_claim_ids": claims,
        "used_evidence_support_ids": evidence,
        "claim_evidence_bindings": bindings,
        "caveat": "该记录是隔离 synthetic fixture，所有非阻断语义仍需人工审查。",
        "missing_edges": [f"合成缺失边说明 {index + 1}" for index in range(len(reference_row["missing_edge_codes"]))],
    }


def _fixture_material_ref(project_root: pathlib.Path, path: pathlib.Path) -> dict[str, str]:
    return {"path": path.relative_to(project_root).as_posix(), "sha256": _sha256_file(path)}


def _prepare_offline_fixture(temp_root: pathlib.Path, real_candidate: dict[str, Any], mutation: str, case_id: str) -> dict[str, pathlib.Path]:
    temp_package = _copy_guard_fixture(temp_root, real_candidate)
    project_root = temp_root
    run_relative = pathlib.PurePosixPath("results_v3/generation_model_selection/formal_execution_v2/formal_model_comparison_run_20260808_v2")
    run_dir = project_root / run_relative
    manifest_source = PROJECT_ROOT / run_relative / "run_manifest.json"
    manifest_path = run_dir / "run_manifest.json"
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(manifest_source, manifest_path)
    diagnostic = json.loads((temp_package / DIAGNOSTIC_REFERENCE_PATH.name).read_text(encoding="utf-8"))
    for source in diagnostic["source_materials"]:
        source_path = PROJECT_ROOT / pathlib.PurePosixPath(source["path"])
        destination = project_root / pathlib.PurePosixPath(source["path"])
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source_path, destination)
    package_path = project_root / pathlib.PurePosixPath(real_candidate["core_v2_source_identity"]["execution_package"]["path"])
    completion_path = project_root / pathlib.PurePosixPath(real_candidate["core_v2_source_identity"]["completion_status"]["path"])
    records_path = project_root / pathlib.PurePosixPath(real_candidate["core_v2_source_identity"]["generation_records"]["path"])
    raw_index_path = project_root / pathlib.PurePosixPath(real_candidate["core_v2_source_identity"]["raw_index"]["path"])
    package = _load_json(package_path)
    manifest = _load_json(manifest_path)
    completion = _load_json(completion_path)
    references = {row["question_id"]: row for row in diagnostic["rows"]}
    raw_dir = run_dir / "raw_provider_responses"
    raw_dir.mkdir(parents=True, exist_ok=True)
    records: list[dict[str, Any]] = []
    raw_index: list[dict[str, Any]] = []
    previous = "GENESIS"
    usage = {"prompt_tokens": 1, "completion_tokens": 1, "total_tokens": 2}
    for scheduled in package["schedule"]:
        index = scheduled["schedule_index"]
        response = _fixture_response(references[scheduled["question_id"]])
        raw_usage: dict[str, Any] = dict(usage)
        if mutation in {"raw_usage_valid_provider_extras", "raw_usage_projected_value_mismatch"}:
            raw_usage.update({
                "completion_tokens_details": {"synthetic": True},
                "prompt_cache_hit_tokens": 0,
                "prompt_cache_miss_tokens": 1,
                "prompt_tokens_details": {"synthetic": True},
            })
        if mutation == "raw_usage_projected_value_mismatch" and index == 1:
            raw_usage.update({"prompt_tokens": 2, "completion_tokens": 1, "total_tokens": 3})
        envelope = {"choices": [{"message": {"content": _canonical_json(response)}}], "usage": raw_usage}
        raw_path = raw_dir / f"{index:04d}.json"
        _write_canonical_json(raw_path, envelope)
        raw_index.append({"raw_provider_response_file": f"raw_provider_responses/{index:04d}.json", "schedule_index": index, "sha256": _sha256_file(raw_path)})
        record = {
            "record_type": "GENERATION_ATTEMPT", "run_id": manifest["run_id"], **scheduled,
            "start_time": f"2026-01-01T00:00:{index % 60:02d}+00:00", "end_time": f"2026-01-01T00:00:{index % 60:02d}+00:00",
            "latency": 0.0, "api_status": "SUCCESS", "http_status": 200, "model_output_status": "PARSED_JSON_OBJECT",
            "safe_reason_code": "NONE", "usage": usage, "estimated_cost": 0.0,
            "input_hash": _sha256_bytes(f"synthetic-input:{scheduled['question_id']}".encode("utf-8")),
            "prompt_hash": package["prompt_sha256"], "schema_hash": package["schema_sha256"], "parameter_hash": package["parameter_sha256"],
            "parsed_response": response, "automatic_gate_result": {"historical": "SYNTHETIC_NOT_AUTHORITATIVE"},
            "previous_record_hash": previous,
        }
        record["record_hash"] = _record_hash(record)
        previous = record["record_hash"]
        records.append(record)
    if mutation == "schedule_reordered":
        records[0], records[1] = records[1], records[0]
        previous = "GENESIS"
        for record in records:
            record["previous_record_hash"] = previous
            record["record_hash"] = _record_hash(record)
            previous = record["record_hash"]
    if mutation == "raw_index_duplicate":
        raw_index[1]["raw_provider_response_file"] = raw_index[0]["raw_provider_response_file"]
        raw_index[1]["sha256"] = raw_index[0]["sha256"]
    if mutation == "raw_content_mismatch":
        raw_path = raw_dir / "0001.json"
        envelope = json.loads(raw_path.read_text(encoding="utf-8"))
        envelope["choices"][0]["message"]["content"] = _canonical_json({"synthetic": "different parsed value"})
        _write_canonical_json(raw_path, envelope)
        raw_index[0]["sha256"] = _sha256_file(raw_path)
    _write_canonical_jsonl(records_path, records)
    _write_canonical_jsonl(raw_index_path, raw_index)
    completion["last_record_hash"] = records[-1]["record_hash"]
    _write_canonical_json(completion_path, completion)
    if mutation == "diagnostic_material_mismatch":
        diagnostic["rows"][0]["support_level"] = "INSUFFICIENT"
        _write_canonical_json(temp_package / DIAGNOSTIC_REFERENCE_PATH.name, diagnostic)
    materials = {key: {"path": path.name, "sha256": _sha256_file(temp_package / path.name)} for key, path in MATERIAL_PATHS.items()}
    synthetic_source = {
        "execution_package": _fixture_material_ref(project_root, package_path),
        "generation_records": _fixture_material_ref(project_root, records_path),
        "raw_index": _fixture_material_ref(project_root, raw_index_path),
        "completion_status": _fixture_material_ref(project_root, completion_path),
        "source_run_id": manifest["run_id"],
        "schedule_count": 108,
        "schedule_sha256": _sha256_bytes(_canonical_json(package["schedule"]).encode("utf-8")),
        "source_record_count": 108,
        "source_first_record_hash": records[0]["record_hash"],
        "source_last_record_hash": records[-1]["record_hash"],
        "raw_index_count": 108,
        "raw_index_mapping_sha256": _sha256_bytes(_canonical_json(raw_index).encode("utf-8")),
    }
    candidate = copy.deepcopy(real_candidate)
    candidate["materials"] = materials
    candidate["core_v2_source_identity"] = synthetic_source
    candidate["synthetic_conformance_fixture"] = True
    candidate_path = temp_package / CANDIDATE_PATH.name
    _write_canonical_json(candidate_path, candidate)
    report_path = temp_package / IMPLEMENTATION_REPORT_PATH.name
    report_path.write_text("# Synthetic isolated implementation report fixture\n\nIMPLEMENTATION_STATUS = PASS\nINDEPENDENT_APPROVAL = NOT_CLAIMED\n", encoding="utf-8")
    package_refs = {key: _fixture_material_ref(project_root, temp_package / path.name) for key, path in MATERIAL_PATHS.items()}
    core_identity = {"case_count": 32, "ordered_case_ids_sha256": _sha256_bytes(_canonical_json(EXPECTED_CASE_IDS).encode("utf-8")), "result_sha256": _sha256_bytes(b"synthetic-core-32-pass"), "pass_count": 32}
    offline_identity = {"case_count": 21, "ordered_case_ids_sha256": _sha256_bytes(_canonical_json(EXPECTED_OFFLINE_CASE_IDS).encode("utf-8")), "result_sha256": _sha256_bytes(b"synthetic-offline-21-pass"), "pass_count": 21}
    candidate_ref = _fixture_material_ref(project_root, candidate_path)
    candidate_ref["canonical_binding_payload_sha256"] = _sha256_bytes(_canonical_json(candidate).encode("utf-8"))
    attestation = {
        "record_type": "ALIGNED_EVALUATOR_INDEPENDENT_APPROVAL_ATTESTATION", "attestation_id": f"SYNTHETIC-{case_id}-ATTESTATION", "attestation_version": "1",
        "reviewer_role": "GPT_INDEPENDENT_REVIEWER", "review_independence_assertion": "IMPLEMENTER_IS_NOT_APPROVER", "approval_status": "APPROVED",
        "approval_scope": "SUCCESSOR_PACKAGE_IMPLEMENTATION_AND_GUARDED_CONFORMANCE_ONLY", "candidate": candidate_ref,
        "implementation_report": _fixture_material_ref(project_root, report_path), "package_materials": package_refs,
        "core_conformance_identity": core_identity, "offline_conformance_identity": offline_identity,
        "guarded_entry_allowlist": __all__, "forbidden_public_overrides_sha256": _sha256_bytes(_canonical_json(FORBIDDEN_PUBLIC_OVERRIDES).encode("utf-8")),
        "predecessor_v4_identity": candidate["predecessor_v4_identity"], "review_findings_sha256": _sha256_bytes(f"synthetic-review:{case_id}".encode("utf-8")),
        "offline_reevaluation_authorized": False,
    }
    attestation_path = temp_package / ATTESTATION_PATH.name
    _write_canonical_json(attestation_path, attestation)
    supplemental_sources = {
        "run_manifest": _fixture_material_ref(project_root, manifest_path),
        "r2_tsv": _fixture_material_ref(project_root, project_root / pathlib.PurePosixPath(diagnostic["source_materials"][0]["path"])),
        "ledger_tsv": _fixture_material_ref(project_root, project_root / pathlib.PurePosixPath(diagnostic["source_materials"][1]["path"])),
        "registry_tsv": _fixture_material_ref(project_root, project_root / pathlib.PurePosixPath(diagnostic["source_materials"][2]["path"])),
        "locator_tsv": _fixture_material_ref(project_root, project_root / pathlib.PurePosixPath(diagnostic["source_materials"][3]["path"])),
    }
    seal_core_source = synthetic_source
    if mutation == "candidate_source_substitution":
        alternate_dir = project_root / "results_v3/generation_model_selection/formal_execution_v2/synthetic_source_b"
        alternate_dir.mkdir(parents=True)
        alternate_paths = {
            "execution_package": alternate_dir / "execution_package.json",
            "generation_records": alternate_dir / "generation_records.jsonl",
            "raw_index": alternate_dir / "raw_index.jsonl",
            "completion_status": alternate_dir / "completion_status.json",
        }
        for key, destination in alternate_paths.items():
            shutil.copy2({
                "execution_package": package_path,
                "generation_records": records_path,
                "raw_index": raw_index_path,
                "completion_status": completion_path,
            }[key], destination)
        seal_core_source = copy.deepcopy(synthetic_source)
        for key, path in alternate_paths.items():
            seal_core_source[key] = _fixture_material_ref(project_root, path)
    seal = {
        "record_type": "ALIGNED_EVALUATOR_PREAUTHORIZATION_SEAL", "seal_id": f"SYNTHETIC-{case_id}-SEAL", "seal_version": "1",
        "seal_status": "PREAUTHORIZED", "seal_scope": "PACKAGE_PREAUTHORIZATION_ONLY", "candidate": candidate_ref,
        "implementation_report": _fixture_material_ref(project_root, report_path), "independent_attestation": _fixture_material_ref(project_root, attestation_path),
        "package_materials": package_refs, "core_conformance_identity": core_identity, "offline_conformance_identity": offline_identity,
        "core_v2_source_identity": seal_core_source, "supplemental_source_materials": supplemental_sources,
        "schedule_identity": {"row_count": 108, "canonical_sha256": _sha256_bytes(_canonical_json(package["schedule"]).encode("utf-8"))},
        "source_chain_identity": {"record_count": 108, "first_record_hash": records[0]["record_hash"], "last_record_hash": records[-1]["record_hash"], "raw_file_sha256": _sha256_file(records_path)},
        "raw_index_identity": {"row_count": 108, "canonical_mapping_sha256": _sha256_bytes(_canonical_json(raw_index).encode("utf-8")), "raw_file_sha256": _sha256_file(raw_index_path)},
        "package_approved": True, "offline_reevaluation_authorized": False,
    }
    seal_path = temp_package / SEAL_PATH.name
    _write_canonical_json(seal_path, seal)
    output_parent = (project_root / "synthetic_outputs").resolve()
    output_parent.mkdir()
    output_target = output_parent / f"published-{case_id.lower()}"
    release = {
        "record_type": "ALIGNED_EVALUATOR_FROZEN108_RELEASE", "release_id": f"SYNTHETIC-{case_id}-RELEASE", "release_version": "1",
        "release_status": "AUTHORIZED", "release_scope": "EXACTLY_ONE_FROZEN108_OFFLINE_PASS_ONLY", "release_reviewer_role": "GPT_FROZEN108_RELEASE_REVIEWER",
        "preauthorization_seal": _fixture_material_ref(project_root, seal_path), "candidate": _fixture_material_ref(project_root, candidate_path),
        "successor_runner": _fixture_material_ref(project_root, temp_package / RUNNER_PATH.name), "successor_policy": _fixture_material_ref(project_root, temp_package / POLICY_PATH.name),
        "successor_cases": {"core": _fixture_material_ref(project_root, temp_package / CASES_PATH.name), "offline": _fixture_material_ref(project_root, temp_package / OFFLINE_CASES_PATH.name)},
        "diagnostic_reference": _fixture_material_ref(project_root, temp_package / DIAGNOSTIC_REFERENCE_PATH.name),
        "core_v2_source_identity": seal_core_source, "supplemental_source_materials": supplemental_sources,
        "output_contract": {"absolute_output_directory": str(output_target), "resolved_output_parent": str(output_parent), "output_directory_must_not_exist": True,
            "derived_records_filename": "aligned_evaluation_derived_records_v1.jsonl", "derived_summary_filename": "aligned_evaluation_derived_summary_v1.json",
            "release_claim_filename": f".synthetic-{case_id.lower()}-release-claim.json", "staging_prefix": ".aligned-evaluator-v5-staging-", "atomic_same_filesystem_required": True},
        "record_count": 108, "offline_pass_count": 1, "retry": 0, "resume": False, "selective_reevaluation": False,
        "network_allowed": False, "api_allowed": False, "manual_scoring_allowed": False, "model_ranking_allowed": False, "model_selection_allowed": False,
        "release_decision_sha256": _sha256_bytes(f"synthetic-release:{case_id}".encode("utf-8")),
    }
    release_path = temp_package / RELEASE_PATH.name
    _write_canonical_json(release_path, release)
    if mutation == "attestation_unknown_field":
        attestation["unexpected"] = True
        _write_canonical_json(attestation_path, attestation)
    elif mutation == "attestation_scope_mismatch":
        attestation["approval_scope"] = "UNBOUNDED"
        _write_canonical_json(attestation_path, attestation)
    elif mutation == "seal_material_mismatch":
        seal["package_materials"]["policy"]["sha256"] = "0" * 64
        _write_canonical_json(seal_path, seal)
    elif mutation == "seal_offline_authorization":
        seal["offline_reevaluation_authorized"] = True
        _write_canonical_json(seal_path, seal)
    elif mutation == "release_prohibition_mismatch":
        release["network_allowed"] = True
        _write_canonical_json(release_path, release)
    elif mutation == "output_target_exists":
        output_target.mkdir()
    elif mutation == "existing_release_claim":
        (output_parent / release["output_contract"]["release_claim_filename"]).write_text("synthetic existing claim\n", encoding="utf-8")
    fault_map = {
        "evaluator_exception_after_claim": "EVALUATOR_EXCEPTION_AFTER_CLAIM",
        "derived_record_tamper": "DERIVED_RECORD_TAMPER",
        "derived_summary_tamper": "DERIVED_SUMMARY_TAMPER",
        "claim_parent_dir_fsync_failure": "CLAIM_PARENT_DIR_FSYNC_FAILURE",
        "derived_record_rebind_tamper": "DERIVED_RECORD_REBIND_TAMPER",
    }
    if mutation in fault_map:
        _write_canonical_json(temp_package / SYNTHETIC_FAULT_PATH.name, {"fault": fault_map[mutation]})
    return {"package": temp_package, "target": output_target, "claim": output_parent / release["output_contract"]["release_claim_filename"]}


def _load_offline_cases(candidate: dict[str, Any]) -> list[dict[str, Any]]:
    rows = _load_jsonl(OFFLINE_CASES_PATH, "OFFLINE_CONFORMANCE_CASES_INVALID")
    if (
        len(rows) != candidate["exact_offline_conformance_count"]
        or [row.get("case_id") for row in rows] != candidate["ordered_offline_conformance_case_ids"]
        or any(set(row) != {"case_id", "description", "mutation", "expected"} for row in rows)
    ):
        raise GuardFailure("OFFLINE_CONFORMANCE_CASES_INVALID")
    return rows


def _import_fixture_runner(path: pathlib.Path, case_id: str) -> Any:
    module_name = f"aligned_evaluator_v5_offline_{case_id.lower()}_{_sha256_bytes(str(path).encode())[:12]}"
    spec = importlib.util.spec_from_file_location(module_name, path)
    if spec is None or spec.loader is None:
        raise GuardFailure("OFFLINE_FIXTURE_IMPORT_FAILED")
    module = importlib.util.module_from_spec(spec)
    sys.modules[module_name] = module
    try:
        spec.loader.exec_module(module)
    except Exception:
        sys.modules.pop(module_name, None)
        raise
    return module, module_name


def _run_offline_conformance(candidate: dict[str, Any]) -> dict[str, Any]:
    cases = _load_offline_cases(candidate)
    results: list[dict[str, Any]] = []
    for case in cases:
        with tempfile.TemporaryDirectory(prefix=f"aligned-evaluator-v5-{case['case_id'].lower()}-") as directory:
            fixture = _prepare_offline_fixture(pathlib.Path(directory), candidate, case["mutation"], case["case_id"])
            module, module_name = _import_fixture_runner(fixture["package"] / RUNNER_PATH.name, case["case_id"])
            try:
                evaluation_count = 0
                if case["case_id"] == "OE21":
                    original_evaluate_core = module._evaluate_core

                    def counted_evaluate_core(*args: Any, **kwargs: Any) -> dict[str, Any]:
                        nonlocal evaluation_count
                        evaluation_count += 1
                        return original_evaluate_core(*args, **kwargs)

                    module._evaluate_core = counted_evaluate_core
                if case["case_id"] in {"OE01", "OE16", "OE20"}:
                    first = module.run_frozen108_offline_guarded()
                    if first.get("status") != "PASS" or first.get("record_count") != 108:
                        raise GuardFailure(f"OFFLINE_CONFORMANCE_CASE_FAILED:{case['case_id']}:FIRST")
                    files = sorted(path.name for path in fixture["target"].iterdir()) if fixture["target"].is_dir() else []
                    if files != ["aligned_evaluation_derived_records_v1.jsonl", "aligned_evaluation_derived_summary_v1.json"] or not fixture["claim"].is_file():
                        raise GuardFailure(f"OFFLINE_CONFORMANCE_CASE_FAILED:{case['case_id']}:PUBLICATION")
                    if case["case_id"] == "OE16":
                        try:
                            module.run_frozen108_offline_guarded()
                        except Exception as exc:
                            if str(exc) != case["expected"]["second_reason"]:
                                raise GuardFailure(f"OFFLINE_CONFORMANCE_CASE_FAILED:{case['case_id']}:SECOND:{exc}") from exc
                        else:
                            raise GuardFailure(f"OFFLINE_CONFORMANCE_CASE_FAILED:{case['case_id']}:SECOND_PASS")
                else:
                    try:
                        module.run_frozen108_offline_guarded()
                    except Exception as exc:
                        if str(exc) != case["expected"]["reason"]:
                            raise GuardFailure(f"OFFLINE_CONFORMANCE_CASE_FAILED:{case['case_id']}:{exc}") from exc
                    else:
                        raise GuardFailure(f"OFFLINE_CONFORMANCE_CASE_FAILED:{case['case_id']}:UNEXPECTED_PASS")
                    if fixture["target"].exists() != case["expected"]["target_exists"] or fixture["claim"].exists() != case["expected"]["claim_exists"]:
                        raise GuardFailure(f"OFFLINE_CONFORMANCE_CASE_FAILED:{case['case_id']}:FAILURE_SEMANTICS")
                    staging_prefix = ".aligned-evaluator-v5-staging-"
                    staging_exists = any(path.name.startswith(staging_prefix) for path in fixture["target"].parent.iterdir())
                    if case["expected"].get("staging_exists", False) != staging_exists:
                        raise GuardFailure(f"OFFLINE_CONFORMANCE_CASE_FAILED:{case['case_id']}:STAGING_SEMANTICS")
                    if case["case_id"] == "OE21" and evaluation_count != case["expected"]["evaluator_execution_count"]:
                        raise GuardFailure(f"OFFLINE_CONFORMANCE_CASE_FAILED:{case['case_id']}:EVALUATOR_EXECUTION_COUNT")
                    if case["case_id"] == "OE18":
                        try:
                            module.run_frozen108_offline_guarded()
                        except Exception as exc:
                            if str(exc) != case["expected"]["second_reason"]:
                                raise GuardFailure(f"OFFLINE_CONFORMANCE_CASE_FAILED:{case['case_id']}:SECOND:{exc}") from exc
                        else:
                            raise GuardFailure(f"OFFLINE_CONFORMANCE_CASE_FAILED:{case['case_id']}:SECOND_PASS")
                results.append({"case_id": case["case_id"], "status": "PASS"})
            finally:
                sys.modules.pop(module_name, None)
    return {"case_count": 21, "pass_count": 21, "result_sha256": _sha256_bytes(_canonical_json(results).encode("utf-8")), "results": results}


def _integrity_snapshot(candidate: dict[str, Any]) -> dict[str, str]:
    paths = [*MATERIAL_PATHS.values(), CANDIDATE_PATH]
    paths.extend(_source_path(candidate["core_v2_source_identity"][key]) for key in SOURCE_KEYS)
    return {str(path): _sha256_file(path) for path in paths}


def run_conformance_guarded() -> dict[str, Any]:
    candidate, package, policy = _validate_package_internal()
    cases = _load_cases(candidate)
    schema = package["output_schema"]
    before = _integrity_snapshot(candidate)
    results: list[dict[str, Any]] = []
    evaluation_results_first: list[dict[str, Any]] = []
    evaluation_results_second: list[dict[str, Any]] = []
    for case in cases:
        if case["kind"] == "evaluation":
            visible, response, reference = _synthetic_fixture(case["fixture"])
            _apply_mutation(response, case["mutation"])
            actual = _case_result(_evaluate_core(response, schema, visible, reference, policy))
            evaluation_results_first.append(actual)
        elif case["kind"] == "guard_mutation":
            actual = {
                "fail_closed_reason": _run_isolated_guard_mutation(case["mutation"], candidate),
                "layer_a_vector": "FAIL_CLOSED_BEFORE_LAYER_A",
            }
        else:
            raise GuardFailure("CONFORMANCE_CASES_INVALID")
        if actual != case["expected"]:
            raise GuardFailure(f"CONFORMANCE_CASE_FAILED:{case['case_id']}:{_canonical_json(actual)}")
        results.append({"case_id": case["case_id"], "status": "PASS"})
    for case in cases:
        if case["kind"] == "evaluation":
            visible, response, reference = _synthetic_fixture(case["fixture"])
            _apply_mutation(response, case["mutation"])
            evaluation_results_second.append(_case_result(_evaluate_core(response, schema, visible, reference, policy)))
    if evaluation_results_first != evaluation_results_second:
        raise GuardFailure("DETERMINISM_CHECK_FAILED")
    try:
        run_frozen108_offline_guarded()
    except GuardFailure as exc:
        if str(exc) != "OFFLINE_REEVALUATION_NOT_AUTHORIZED":
            raise
    else:
        raise GuardFailure("OFFLINE_ENTRY_DID_NOT_FAIL_CLOSED")
    offline = _run_offline_conformance(candidate)
    after = _integrity_snapshot(candidate)
    if before != after:
        raise GuardFailure("FILESYSTEM_INTEGRITY_CHECK_FAILED")
    return {
        "status": "PASS",
        "conformance_cases": 32,
        "conformance_pass": 32,
        "offline_conformance_cases": offline["case_count"],
        "offline_conformance_pass": offline["pass_count"],
        "negative_mutation_tests": "3/3 PASS",
        "determinism_check": "PASS",
        "filesystem_integrity_check": "PASS",
        "offline_entry_fail_closed": "PASS",
        "result_sha256": _sha256_bytes(_canonical_json(results).encode("utf-8")),
        "offline_result_sha256": offline["result_sha256"],
    }


def run_frozen108_offline_guarded() -> dict[str, Any]:
    candidate, _package, policy = _validate_package_internal()
    if not ATTESTATION_PATH.is_file() or not SEAL_PATH.is_file() or not RELEASE_PATH.is_file():
        raise GuardFailure("OFFLINE_REEVALUATION_NOT_AUTHORIZED")
    attestation = _validate_independent_attestation(candidate)
    seal = _validate_preauthorization_seal(candidate, attestation)
    _validate_candidate_to_seal_source_binding(candidate, seal)
    release = _validate_frozen108_release(candidate, seal)
    _validate_release_source_binding(candidate, seal, release)
    source_paths = _resolve_offline_source_paths(release["core_v2_source_identity"], release["supplemental_source_materials"], "RELEASE_INVALID")
    output_paths = _validate_output_contract_preclaim(release, source_paths)
    snapshot = _load_and_prevalidate_frozen_source_snapshot(release["core_v2_source_identity"], release["supplemental_source_materials"])
    _validate_runtime_source_equality(candidate, seal, release, snapshot)
    raw_rows = _prevalidate_all_raw_responses(snapshot)
    references = _build_all_diagnostic_references_guarded(snapshot)
    return _execute_authorized_offline_pass(candidate, release, output_paths, snapshot, raw_rows, references, policy)


def main(argv: list[str]) -> int:
    if argv == ["--validate-package"]:
        print(_canonical_json(validate_package_guarded()))
        return 0
    if argv == ["--run-conformance"]:
        print(_canonical_json(run_conformance_guarded()))
        return 0
    if argv == ["--attempt-frozen108-offline"]:
        print(_canonical_json(run_frozen108_offline_guarded()))
        return 0
    print("usage: runner.py --validate-package | --run-conformance | --attempt-frozen108-offline", file=sys.stderr)
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
