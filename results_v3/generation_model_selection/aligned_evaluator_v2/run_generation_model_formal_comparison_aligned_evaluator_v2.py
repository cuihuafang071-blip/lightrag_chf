#!/usr/bin/env python3
"""Bounded aligned evaluator v2: guarded synthetic conformance only at this stage."""

from __future__ import annotations

import copy
import hashlib
import importlib.util
import json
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
RUNNER_PATH = PACKAGE_DIR / "run_generation_model_formal_comparison_aligned_evaluator_v2.py"
CONTRACT_PATH = PACKAGE_DIR / "generation_model_formal_comparison_aligned_evaluator_contract_v2.md"
POLICY_PATH = PACKAGE_DIR / "generation_model_formal_comparison_aligned_evaluator_finite_safety_policy_v2.json"
CASES_PATH = PACKAGE_DIR / "generation_model_formal_comparison_aligned_evaluator_conformance_cases_v2.jsonl"
CANDIDATE_PATH = PACKAGE_DIR / "generation_model_formal_comparison_aligned_evaluator_package_binding_candidate_v2.json"
ATTESTATION_PATH = PACKAGE_DIR / "aligned_evaluator_v2_independent_approval_attestation.json"
SEAL_PATH = PACKAGE_DIR / "aligned_evaluator_v2_preauthorization_seal.json"
RELEASE_PATH = PACKAGE_DIR / "aligned_evaluator_v2_frozen108_release.json"

EXPECTED_CASE_IDS = [f"AE{index:02d}" for index in range(1, 33)]
MATERIAL_PATHS = {
    "runner": RUNNER_PATH,
    "contract": CONTRACT_PATH,
    "policy": POLICY_PATH,
    "cases": CASES_PATH,
}
SOURCE_KEYS = ("execution_package", "generation_records", "raw_index", "completion_status")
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
    "DIRECTNESS_SEMANTIC_DIFFERENCE",
    "AGGREGATE_DIRECTNESS_DIFFERENCE",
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
    "public_guarded_entry_allowlist",
    "forbidden_public_overrides",
    "frozen_source_identities",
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
        candidate["candidate_id"] != "GENERATION_MODEL_FORMAL_COMPARISON_ALIGNED_EVALUATOR_PACKAGE_BINDING_CANDIDATE_V2"
        or candidate["candidate_version"] != "2"
        or candidate["candidate_status"] != "PRECONFORMANCE_BINDING_CANDIDATE"
        or candidate["immutable_after_creation"] is not True
        or candidate["self_approval"] is not False
        or candidate["self_hash"] is not False
        or candidate["offline_reevaluation_authorized"] is not False
        or candidate["exact_conformance_count"] != 32
        or candidate["ordered_conformance_case_ids"] != EXPECTED_CASE_IDS
        or candidate["public_guarded_entry_allowlist"] != __all__
        or candidate["forbidden_public_overrides"] != FORBIDDEN_PUBLIC_OVERRIDES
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
    previous = "GENESIS"
    for index, record in enumerate(records, start=1):
        if (
            not isinstance(record, dict)
            or record.get("schedule_index") != index
            or record.get("previous_record_hash") != previous
            or record.get("record_hash") != _record_hash(record)
            or schedule[index - 1] != {key: record.get(key) for key in ("model_id", "question_id", "repeat_index", "schedule_index")}
        ):
            raise GuardFailure("SOURCE_MATERIAL_BINDING_MISMATCH")
        previous = record["record_hash"]
    if records[0].get("record_hash") != source["source_first_record_hash"] or records[-1].get("record_hash") != source["source_last_record_hash"]:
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
    if set(policy) != EXPECTED_POLICY_KEYS or policy["policy_version"] != "2":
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
    package = _validate_source_identities(candidate["frozen_source_identities"])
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
        expected_bindings = reference["binding_directness"]
        for binding in response["claim_evidence_bindings"]:
            claim = binding["formal_claim_id"]
            if claim in expected_bindings and binding["claim_evidence_directness"] != expected_bindings[claim]:
                diagnostics.append({"code": "DIRECTNESS_SEMANTIC_DIFFERENCE", "field_path": f"claim_evidence_bindings[{claim}].claim_evidence_directness"})
        comparisons = [
            ("evidence_directness", "aggregate_directness", "AGGREGATE_DIRECTNESS_DIFFERENCE"),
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
        "binding_directness": {"CLM-SYN-A": "MIXED", "CLM-SYN-B": "DIRECT_INTAKE"},
        "aggregate_directness": "MIXED",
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
        reference["binding_directness"] = {"CLM-SYN-A": "MIXED"}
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
    temp_package = temp_root / "results_v3/generation_model_selection/aligned_evaluator_v2"
    temp_package.mkdir(parents=True)
    for path in [*MATERIAL_PATHS.values(), CANDIDATE_PATH]:
        shutil.copy2(path, temp_package / path.name)
    for key in SOURCE_KEYS:
        row = candidate["frozen_source_identities"][key]
        source_path = PROJECT_ROOT / pathlib.PurePosixPath(row["path"])
        destination = temp_root / pathlib.PurePosixPath(row["path"])
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source_path, destination)
    return temp_package


def _run_isolated_guard_mutation(mutation: str, candidate: dict[str, Any]) -> str:
    with tempfile.TemporaryDirectory(prefix="aligned-evaluator-v2-") as directory:
        temp_root = pathlib.Path(directory)
        temp_package = _copy_guard_fixture(temp_root, candidate)
        if mutation == "policy_material_hash":
            target = temp_package / POLICY_PATH.name
        elif mutation == "cases_material_hash":
            target = temp_package / CASES_PATH.name
        elif mutation == "source_material_hash":
            source_row = candidate["frozen_source_identities"]["completion_status"]
            target = temp_root / pathlib.PurePosixPath(source_row["path"])
        else:
            raise ValueError("UNKNOWN_GUARD_MUTATION")
        target.write_bytes(target.read_bytes() + b"\n")
        module_path = temp_package / RUNNER_PATH.name
        module_name = f"aligned_evaluator_v2_mutation_{mutation}"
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


def _integrity_snapshot(candidate: dict[str, Any]) -> dict[str, str]:
    paths = [*MATERIAL_PATHS.values(), CANDIDATE_PATH]
    paths.extend(_source_path(candidate["frozen_source_identities"][key]) for key in SOURCE_KEYS)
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
    after = _integrity_snapshot(candidate)
    if before != after:
        raise GuardFailure("FILESYSTEM_INTEGRITY_CHECK_FAILED")
    try:
        run_frozen108_offline_guarded()
    except GuardFailure as exc:
        if str(exc) != "OFFLINE_REEVALUATION_NOT_AUTHORIZED":
            raise
    else:
        raise GuardFailure("OFFLINE_ENTRY_DID_NOT_FAIL_CLOSED")
    return {
        "status": "PASS",
        "conformance_cases": 32,
        "conformance_pass": 32,
        "negative_mutation_tests": "3/3 PASS",
        "determinism_check": "PASS",
        "filesystem_integrity_check": "PASS",
        "offline_entry_fail_closed": "PASS",
        "result_sha256": _sha256_bytes(_canonical_json(results).encode("utf-8")),
    }


def run_frozen108_offline_guarded() -> dict[str, Any]:
    _validate_package_internal()
    if not ATTESTATION_PATH.is_file() or not SEAL_PATH.is_file() or not RELEASE_PATH.is_file():
        raise GuardFailure("OFFLINE_REEVALUATION_NOT_AUTHORIZED")
    raise GuardFailure("OFFLINE_REEVALUATION_NOT_AUTHORIZED")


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
