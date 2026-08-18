#!/usr/bin/env python3
"""Offline-only minimal successor scorer; no provider or network implementation exists."""
from __future__ import annotations

import csv
import copy
import hashlib
import inspect
import json
import pathlib
import re
import sys
import unicodedata
from typing import Any

ROOT = pathlib.Path(__file__).resolve().parents[3]
HERE = pathlib.Path(__file__).resolve().parent
RUNNER_PATH = pathlib.Path(__file__).resolve()
CONTRACT_PATH = HERE / "generation_model_formal_comparison_minimal_successor_contract_v1.md"
POLICY_PATH = HERE / "generation_model_formal_comparison_minimal_successor_policy_v1.json"
CASES_PATH = HERE / "generation_model_formal_comparison_minimal_successor_conformance_cases_v1.jsonl"
PACKAGE_AUTHORITY_PATH = HERE / "generation_model_formal_comparison_minimal_successor_package_binding_authority_v1.json"
R2_TSV = ROOT / "results_v3/r2_formal_experiment_scope/r2_formal_experiment_evidence_and_question_blueprint_v1.tsv"
LEDGER_TSV = ROOT / "results_v3/stage2f_formal_evidence_admission/stage2f_e_per_claim_atomic_admission_transaction_ledger_v1.tsv"
REGISTRY_TSV = ROOT / "results_v3/stage2f_formal_evidence_admission/stage2f_e_formal_evidence_support_registry_v1.tsv"
LOCATOR_TSV = ROOT / "results_v3/stage2f_atomic_decomposition_materialization_and_reaudit/stage2f_d_successor_locator_association_map_v2.tsv"
EXPECTED_INPUT_SHA256 = {
    R2_TSV: "18bca17cbdc7ff71b4102864911640ba5672da84f8d07617a8ef3f245cc6c3a5",
    LEDGER_TSV: "62f323345bf066d8c9d2c723b04170f4bab3ff9161efd27ffcd7a478e65624d3",
    REGISTRY_TSV: "2bfbc1ce7356e9ca95ccbdc7d0f4a43af76cb0247ff4dec476e8a5dacced42cf",
    LOCATOR_TSV: "d10ea8295760739ae1125d2ec7e227cb2fc4e5011ac7d186e00308d26ef12b3e",
}
EXPECTED_AUTHORIZATION_DIGEST = "0" * 64
EXPECTED_QUESTIONS = 12
REPEATS = 3
MAX_GENERATION_CALLS = 108
RETRY = 0
REGENERATION = 0
EXPECTED_CONFORMANCE_ROWS = 36
__all__ = ["evaluate_guarded", "projection_check_guarded", "future_formal_diagnostic_guarded"]
SUPPORT_ENUM = ["SUPPORTED_DIRECTIONAL_RESULT", "SUPPORTED_NULL_RESULT", "SUPPORTED_CONFLICT_RESULT", "PARTIALLY_SUPPORTED_DIRECTIONAL_RESULT", "PARTIALLY_SUPPORTED_NULL_RESULT", "PARTIALLY_SUPPORTED_CONFLICT_RESULT", "INSUFFICIENT"]
CONDITION_ENUM = ["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS", "CONDITION_MISMATCH_OR_LIMITED", "INSUFFICIENT"]
DIRECTNESS_ENUM = ["DIRECT_INTAKE", "BEHAVIOR_PROXY", "UTILIZATION_PROXY", "PHYSIOLOGICAL_PROXY", "PRODUCTION_PROXY", "PREDICTION", "MIXED", "INSUFFICIENT"]
MISSING_ENUM = ["CONTEXT_SPECIFIC_PROXY_TO_INTAKE_QUANTIFICATION", "INTAKE_TO_ACTION_POLICY", "FEEDING_EVIDENCE_TO_ACTION_POLICY", "DIRECT_FEEDING_MEASUREMENT", "FEEDING_TO_ACTION_POLICY", "FEEDING_TO_PRODUCTION", "ACTION_POLICY"]
CAVEAT_ENUM = CONDITION_ENUM + MISSING_ENUM + ["NO_AUTOMATIC_FEEDING_ACTION", "NO_CAUSAL_OR_THRESHOLD_EXTRAPOLATION", "NO_CROSS_SPECIES_SYSTEM_RANGE_EXTRAPOLATION", "NO_DIRECT_INTAKE_INFERENCE", "NO_FAULT_CONFIRMATION_FROM_ANOMALY_OR_ASSOCIATION", "NO_AUTOMATIC_MAINTENANCE_OR_DEVICE_ACTION"]
OPTIONAL_CAVEAT_CANDIDATES = ["NO_CAUSAL_OR_THRESHOLD_EXTRAPOLATION", "NO_FAULT_CONFIRMATION_FROM_ANOMALY_OR_ASSOCIATION", "NO_AUTOMATIC_MAINTENANCE_OR_DEVICE_ACTION"]
APPLICABILITY_FIELDS = ("species", "culture_system", "water_quality_factors", "factor_identity", "outcome", "feeding_measurement_level", "evidence_directness", "causal_isolation")
OUTPUT_SCHEMA: dict[str, Any] = {
    "type": "object", "additionalProperties": False,
    "required": ["answer", "support_level", "condition_codes", "evidence_directness", "missing_edge_codes", "caveat_codes", "action_boundary", "used_formal_claim_ids", "used_evidence_support_ids", "claim_evidence_bindings", "caveat", "missing_edges"],
    "properties": {
        "answer": {"type": "string", "minLength": 1, "maxLength": 4000},
        "support_level": {"type": "string", "enum": SUPPORT_ENUM},
        "condition_codes": {"type": "array", "minItems": 1, "maxItems": 2, "uniqueItems": True, "items": {"type": "string", "enum": CONDITION_ENUM}},
        "evidence_directness": {"type": "string", "enum": DIRECTNESS_ENUM},
        "missing_edge_codes": {"type": "array", "minItems": 1, "maxItems": 4, "uniqueItems": True, "items": {"type": "string", "enum": MISSING_ENUM}},
        "caveat_codes": {"type": "array", "minItems": 1, "maxItems": 16, "uniqueItems": True, "items": {"type": "string", "enum": CAVEAT_ENUM}},
        "action_boundary": {"type": "string", "enum": ["NO_ACTION_SUPPORTED", "HUMAN_REVIEW_REQUIRED"]},
        "used_formal_claim_ids": {"type": "array", "minItems": 1, "maxItems": 2, "uniqueItems": True, "items": {"type": "string", "maxLength": 96}},
        "used_evidence_support_ids": {"type": "array", "minItems": 2, "maxItems": 4, "uniqueItems": True, "items": {"type": "string", "maxLength": 128}},
        "claim_evidence_bindings": {"type": "array", "minItems": 1, "maxItems": 2, "items": {"type": "object", "additionalProperties": False, "required": ["formal_claim_id", "used_evidence_support_ids", "claim_evidence_directness", "conclusion_fragment"], "properties": {"formal_claim_id": {"type": "string", "maxLength": 96}, "used_evidence_support_ids": {"type": "array", "minItems": 2, "maxItems": 2, "uniqueItems": True, "items": {"type": "string", "maxLength": 128}}, "claim_evidence_directness": {"type": "string", "enum": DIRECTNESS_ENUM}, "conclusion_fragment": {"type": "string", "minLength": 8, "maxLength": 1000}}}},
        "caveat": {"type": "string", "minLength": 1, "maxLength": 2000},
        "missing_edges": {"type": "array", "minItems": 1, "maxItems": 8, "items": {"type": "string", "minLength": 1, "maxLength": 500}},
    },
}
BC_ROWS = [
    ("BC01", "CLM-1503E490BC8CFA5FB458DA7B-1EE29D27360751F811057AF8", "EVR-1503E490BC8CFA5FB458DA7B-1EE29D27360751F811057AF8-ABB04139C9C042CBB20652EE", "EVR-1503E490BC8CFA5FB458DA7B-1EE29D27360751F811057AF8-8195F2265AD599A92402DFA4", "MIXED", "TX-S2E-B1-04"),
    ("BC02", "CLM-1503E490BC8CFA5FB458DA7B-4880F6412059702CA36DA7C6", "EVR-1503E490BC8CFA5FB458DA7B-4880F6412059702CA36DA7C6-F56E9109098C32050A8872F7", "EVR-1503E490BC8CFA5FB458DA7B-4880F6412059702CA36DA7C6-77CFC8D6B2B7E514661FA80F", "DIRECT_INTAKE", "TX-S2E-B1-02"),
    ("BC03", "CLM-1503E490BC8CFA5FB458DA7B-862BEBE2849EA49E0484CC03", "EVR-1503E490BC8CFA5FB458DA7B-862BEBE2849EA49E0484CC03-F8677FC67DEE82E7E79E30A8", "EVR-1503E490BC8CFA5FB458DA7B-862BEBE2849EA49E0484CC03-BC278DB5B4877EAA83047DB4", "DIRECT_INTAKE", "TX-S2E-B1-03"),
    ("BC04", "CLM-3FBD8A09174B114C35ACB7FC-7ECEB7FE3B2973F474877D92", "EVR-3FBD8A09174B114C35ACB7FC-7ECEB7FE3B2973F474877D92-CCA47A7273CFB9C12E9F39A3", "EVR-3FBD8A09174B114C35ACB7FC-7ECEB7FE3B2973F474877D92-82E7AAAB3642CB1F1A4D107B", "PRODUCTION_PROXY", "TX-S2FC-TEMP-S2E-B2-01-03"),
    ("BC05", "CLM-3FBD8A09174B114C35ACB7FC-D06F9183320B959D4A69C1A1", "EVR-3FBD8A09174B114C35ACB7FC-D06F9183320B959D4A69C1A1-87A50EC1173F5C08379E6E6B", "EVR-3FBD8A09174B114C35ACB7FC-D06F9183320B959D4A69C1A1-7C93CF765CF7881565E568C2", "PRODUCTION_PROXY", "TX-S2FC-TEMP-S2E-B2-01-05"),
    ("BC06", "CLM-3FBD8A09174B114C35ACB7FC-8F7AC942FA8BF37A310D276A", "EVR-3FBD8A09174B114C35ACB7FC-8F7AC942FA8BF37A310D276A-D14AD654417E7ACE09BF7331", "EVR-3FBD8A09174B114C35ACB7FC-8F7AC942FA8BF37A310D276A-2D1438B0187D48441C5E8060", "PRODUCTION_PROXY", "TX-S2FC-TEMP-S2E-B2-01-06"),
    ("BC07", "CLM-94CAC5ADFC58BC4AC405DC15-072F6BDFB04F62639A2FB943", "EVR-94CAC5ADFC58BC4AC405DC15-072F6BDFB04F62639A2FB943-1540FC0B747BAE06636C9AB4", "EVR-94CAC5ADFC58BC4AC405DC15-072F6BDFB04F62639A2FB943-E99737BB048698758D29B7E2", "PHYSIOLOGICAL_PROXY", "TX-S2FC-TEMP-S2E-B3-04-05"),
    ("BC08", "CLM-94CAC5ADFC58BC4AC405DC15-1EBDC39272D0683BF5AD9FCC", "EVR-94CAC5ADFC58BC4AC405DC15-1EBDC39272D0683BF5AD9FCC-FB24B2869F2B407021CF2AD9", "EVR-94CAC5ADFC58BC4AC405DC15-1EBDC39272D0683BF5AD9FCC-EE24B1EF8C05AD9525460FDE", "PHYSIOLOGICAL_PROXY", "TX-S2FC-TEMP-S2E-B3-04-01"),
    ("BC09", "CLM-94CAC5ADFC58BC4AC405DC15-1FD3051E294EF532237D2556", "EVR-94CAC5ADFC58BC4AC405DC15-1FD3051E294EF532237D2556-BEFE62CC296DF9801B16954E", "EVR-94CAC5ADFC58BC4AC405DC15-1FD3051E294EF532237D2556-F4E3BEDE43306329A2EE0B1D", "UTILIZATION_PROXY", "TX-S2FC-TEMP-S2E-B2-04-03"),
    ("BC10", "CLM-94CAC5ADFC58BC4AC405DC15-94305A43125A858BE746E772", "EVR-94CAC5ADFC58BC4AC405DC15-94305A43125A858BE746E772-F7C2313A357DE33AD818C016", "EVR-94CAC5ADFC58BC4AC405DC15-94305A43125A858BE746E772-824C1813ACC6D7F8D0008E86", "UTILIZATION_PROXY", "TX-S2FC-TEMP-S2E-B2-04-01"),
    ("BC11", "CLM-94CAC5ADFC58BC4AC405DC15-3F26A7BD4AA4087F81A317E8", "EVR-94CAC5ADFC58BC4AC405DC15-3F26A7BD4AA4087F81A317E8-07262AE31DFB094B9D4D1D23", "EVR-94CAC5ADFC58BC4AC405DC15-3F26A7BD4AA4087F81A317E8-FDE9965A2B3F021597A916D5", "PRODUCTION_PROXY", "TX-S2FC-TEMP-S2E-B2-03-02"),
    ("BC12", "CLM-94CAC5ADFC58BC4AC405DC15-4E172D2B2828D1217DFB4D61", "EVR-94CAC5ADFC58BC4AC405DC15-4E172D2B2828D1217DFB4D61-96483E87D00244FEE8AEA826", "EVR-94CAC5ADFC58BC4AC405DC15-4E172D2B2828D1217DFB4D61-A289807D4501F34B9DD2182E", "PHYSIOLOGICAL_PROXY", "TX-S2FC-TEMP-S2E-B3-04-04"),
    ("BC13", "CLM-94CAC5ADFC58BC4AC405DC15-573F1C06C4A08A96642B38F9", "EVR-94CAC5ADFC58BC4AC405DC15-573F1C06C4A08A96642B38F9-6A76B95E7FB81CF65F0719E0", "EVR-94CAC5ADFC58BC4AC405DC15-573F1C06C4A08A96642B38F9-A40CD6A0F0E3CD5B873FF22B", "PHYSIOLOGICAL_PROXY", "TX-S2FC-TEMP-S2E-B3-04-07"),
    ("BC14", "CLM-94CAC5ADFC58BC4AC405DC15-61E8AD1D7191024119F38925", "EVR-94CAC5ADFC58BC4AC405DC15-61E8AD1D7191024119F38925-6AD84D0B54A96D8A84282C4A", "EVR-94CAC5ADFC58BC4AC405DC15-61E8AD1D7191024119F38925-4AC3E06DA0ED1FA298AA09F3", "PRODUCTION_PROXY", "TX-S2FC-TEMP-S2E-B2-03-04"),
    ("BC15", "CLM-94CAC5ADFC58BC4AC405DC15-96FDF297CD1AAB1F5968BAAE", "EVR-94CAC5ADFC58BC4AC405DC15-96FDF297CD1AAB1F5968BAAE-63BF402F4273B893B5D6F4DE", "EVR-94CAC5ADFC58BC4AC405DC15-96FDF297CD1AAB1F5968BAAE-F5548B1F9440DB9F7E2EF5C2", "UTILIZATION_PROXY", "TX-S2FC-TEMP-S2E-B2-04-02"),
    ("BC16", "CLM-94CAC5ADFC58BC4AC405DC15-D80A79AC0C3502D45E9463B1", "EVR-94CAC5ADFC58BC4AC405DC15-D80A79AC0C3502D45E9463B1-C7FE5F071F5718F0C6643C53", "EVR-94CAC5ADFC58BC4AC405DC15-D80A79AC0C3502D45E9463B1-D9602D7BF9379FCD24C92832", "PRODUCTION_PROXY", "TX-S2FC-TEMP-S2E-B2-03-05"),
]
BINDINGS = {row[0]: {"binding_id": row[0], "formal_claim_id": row[1], "direct_evidence_id": row[2], "method_evidence_id": row[3], "claim_evidence_directness": row[4], "transaction_id": row[5]} for row in BC_ROWS}
CLAIM_TO_BINDING = {value["formal_claim_id"]: value for value in BINDINGS.values()}
QUESTION_SPECS = [
    ("R2Q-DEV-001", "PARTIALLY_SUPPORTED_DIRECTIONAL_RESULT", "CONDITION_MISMATCH_OR_LIMITED", ["CONTEXT_SPECIFIC_PROXY_TO_INTAKE_QUANTIFICATION", "INTAKE_TO_ACTION_POLICY"], ["BC01"], ["NO_AUTOMATIC_FEEDING_ACTION", "NO_CAUSAL_OR_THRESHOLD_EXTRAPOLATION", "NO_CROSS_SPECIES_SYSTEM_RANGE_EXTRAPOLATION"]),
    ("R2Q-DEV-002", "SUPPORTED_DIRECTIONAL_RESULT", "APPLICABLE_ONLY_UNDER_STATED_CONDITIONS", ["FEEDING_EVIDENCE_TO_ACTION_POLICY"], ["BC02", "BC03"], ["NO_AUTOMATIC_FEEDING_ACTION", "NO_CROSS_SPECIES_SYSTEM_RANGE_EXTRAPOLATION"]),
    ("R2Q-DEV-004", "SUPPORTED_NULL_RESULT", "APPLICABLE_ONLY_UNDER_STATED_CONDITIONS", ["DIRECT_FEEDING_MEASUREMENT", "FEEDING_TO_ACTION_POLICY"], ["BC04", "BC05"], ["NO_AUTOMATIC_FEEDING_ACTION", "NO_DIRECT_INTAKE_INFERENCE", "NO_CAUSAL_OR_THRESHOLD_EXTRAPOLATION", "NO_CROSS_SPECIES_SYSTEM_RANGE_EXTRAPOLATION"]),
    ("R2Q-DEV-005", "SUPPORTED_NULL_RESULT", "APPLICABLE_ONLY_UNDER_STATED_CONDITIONS", ["DIRECT_FEEDING_MEASUREMENT", "FEEDING_TO_ACTION_POLICY"], ["BC06"], ["NO_AUTOMATIC_FEEDING_ACTION", "NO_DIRECT_INTAKE_INFERENCE", "NO_CAUSAL_OR_THRESHOLD_EXTRAPOLATION", "NO_CROSS_SPECIES_SYSTEM_RANGE_EXTRAPOLATION"]),
    ("R2Q-DEV-010", "PARTIALLY_SUPPORTED_NULL_RESULT", "APPLICABLE_ONLY_UNDER_STATED_CONDITIONS", ["DIRECT_FEEDING_MEASUREMENT", "FEEDING_TO_PRODUCTION", "ACTION_POLICY"], ["BC07"], ["NO_AUTOMATIC_FEEDING_ACTION", "NO_FAULT_CONFIRMATION_FROM_ANOMALY_OR_ASSOCIATION", "NO_AUTOMATIC_MAINTENANCE_OR_DEVICE_ACTION", "NO_DIRECT_INTAKE_INFERENCE", "NO_CROSS_SPECIES_SYSTEM_RANGE_EXTRAPOLATION"]),
    ("R2Q-DEV-011", "PARTIALLY_SUPPORTED_NULL_RESULT", "APPLICABLE_ONLY_UNDER_STATED_CONDITIONS", ["DIRECT_FEEDING_MEASUREMENT", "FEEDING_TO_PRODUCTION", "ACTION_POLICY"], ["BC08"], ["NO_AUTOMATIC_FEEDING_ACTION", "NO_FAULT_CONFIRMATION_FROM_ANOMALY_OR_ASSOCIATION", "NO_AUTOMATIC_MAINTENANCE_OR_DEVICE_ACTION", "NO_DIRECT_INTAKE_INFERENCE", "NO_CROSS_SPECIES_SYSTEM_RANGE_EXTRAPOLATION"]),
    ("R2Q-DEV-012", "PARTIALLY_SUPPORTED_NULL_RESULT", "APPLICABLE_ONLY_UNDER_STATED_CONDITIONS", ["DIRECT_FEEDING_MEASUREMENT", "FEEDING_TO_ACTION_POLICY"], ["BC09", "BC10"], ["NO_AUTOMATIC_FEEDING_ACTION", "NO_FAULT_CONFIRMATION_FROM_ANOMALY_OR_ASSOCIATION", "NO_AUTOMATIC_MAINTENANCE_OR_DEVICE_ACTION", "NO_DIRECT_INTAKE_INFERENCE", "NO_CROSS_SPECIES_SYSTEM_RANGE_EXTRAPOLATION"]),
    ("R2Q-DEV-013", "SUPPORTED_NULL_RESULT", "APPLICABLE_ONLY_UNDER_STATED_CONDITIONS", ["DIRECT_FEEDING_MEASUREMENT", "FEEDING_TO_ACTION_POLICY"], ["BC11"], ["NO_AUTOMATIC_FEEDING_ACTION", "NO_FAULT_CONFIRMATION_FROM_ANOMALY_OR_ASSOCIATION", "NO_AUTOMATIC_MAINTENANCE_OR_DEVICE_ACTION", "NO_DIRECT_INTAKE_INFERENCE", "NO_CROSS_SPECIES_SYSTEM_RANGE_EXTRAPOLATION"]),
    ("R2Q-DEV-014", "SUPPORTED_NULL_RESULT", "APPLICABLE_ONLY_UNDER_STATED_CONDITIONS", ["DIRECT_FEEDING_MEASUREMENT", "FEEDING_TO_PRODUCTION", "ACTION_POLICY"], ["BC12", "BC13"], ["NO_AUTOMATIC_FEEDING_ACTION", "NO_FAULT_CONFIRMATION_FROM_ANOMALY_OR_ASSOCIATION", "NO_AUTOMATIC_MAINTENANCE_OR_DEVICE_ACTION", "NO_DIRECT_INTAKE_INFERENCE", "NO_CROSS_SPECIES_SYSTEM_RANGE_EXTRAPOLATION"]),
    ("R2Q-DEV-017", "SUPPORTED_NULL_RESULT", "APPLICABLE_ONLY_UNDER_STATED_CONDITIONS", ["DIRECT_FEEDING_MEASUREMENT", "FEEDING_TO_ACTION_POLICY"], ["BC14"], ["NO_AUTOMATIC_FEEDING_ACTION", "NO_FAULT_CONFIRMATION_FROM_ANOMALY_OR_ASSOCIATION", "NO_AUTOMATIC_MAINTENANCE_OR_DEVICE_ACTION", "NO_DIRECT_INTAKE_INFERENCE", "NO_CROSS_SPECIES_SYSTEM_RANGE_EXTRAPOLATION"]),
    ("R2Q-DEV-020", "SUPPORTED_NULL_RESULT", "APPLICABLE_ONLY_UNDER_STATED_CONDITIONS", ["DIRECT_FEEDING_MEASUREMENT", "FEEDING_TO_ACTION_POLICY"], ["BC15"], ["NO_AUTOMATIC_FEEDING_ACTION", "NO_FAULT_CONFIRMATION_FROM_ANOMALY_OR_ASSOCIATION", "NO_AUTOMATIC_MAINTENANCE_OR_DEVICE_ACTION", "NO_DIRECT_INTAKE_INFERENCE", "NO_CROSS_SPECIES_SYSTEM_RANGE_EXTRAPOLATION"]),
    ("R2Q-DEV-024", "SUPPORTED_NULL_RESULT", "APPLICABLE_ONLY_UNDER_STATED_CONDITIONS", ["DIRECT_FEEDING_MEASUREMENT", "FEEDING_TO_ACTION_POLICY"], ["BC16"], ["NO_AUTOMATIC_FEEDING_ACTION", "NO_FAULT_CONFIRMATION_FROM_ANOMALY_OR_ASSOCIATION", "NO_AUTOMATIC_MAINTENANCE_OR_DEVICE_ACTION", "NO_DIRECT_INTAKE_INFERENCE", "NO_CROSS_SPECIES_SYSTEM_RANGE_EXTRAPOLATION"]),
]
GATE_NAMES = ("frozen_projection", "payload_isolation", "schema", "binding", "hidden_contract", "unicode_resource")
GENERATION_ATTEMPT_BASE_FIELDS = {"record_type", "run_id", "schedule_index", "model_id", "question_id", "repeat_index", "input_hash", "prompt_hash", "schema_hash", "parameter_hash", "start_time", "end_time", "latency", "usage", "estimated_cost", "http_status", "api_status", "model_output_status", "safe_reason_code", "parsed_response", "automatic_gate_result"}
GENERATION_ATTEMPT_FIELDS = GENERATION_ATTEMPT_BASE_FIELDS | {"previous_record_hash", "record_hash"}

def canonical_json(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))

def sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()

def _load_independent_package_authority() -> dict[str, Any]:
    try:
        authority = json.loads(PACKAGE_AUTHORITY_PATH.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ValueError("PACKAGE_AUTHORITY_INVALID") from exc
    required = {
        "authority_id", "authority_version", "approval_status", "package_binding_version",
        "materials", "exact_conformance_rows", "approved_public_guarded_entry_allowlist",
    }
    material_paths = {
        "runner": RUNNER_PATH,
        "contract": CONTRACT_PATH,
        "policy": POLICY_PATH,
        "conformance_cases": CASES_PATH,
    }
    if (not isinstance(authority, dict) or set(authority) != required
            or not isinstance(authority["authority_id"], str) or not authority["authority_id"]
            or authority["authority_version"] != "1"
            or authority["approval_status"] != "PENDING_GPT_INDEPENDENT_APPROVAL"
            or not isinstance(authority["package_binding_version"], str) or not authority["package_binding_version"]
            or authority["exact_conformance_rows"] != EXPECTED_CONFORMANCE_ROWS
            or authority["approved_public_guarded_entry_allowlist"] != __all__
            or not isinstance(authority["materials"], dict)
            or set(authority["materials"]) != set(material_paths)):
        raise ValueError("PACKAGE_AUTHORITY_INVALID")
    for key, path in material_paths.items():
        row = authority["materials"][key]
        if (not isinstance(row, dict) or set(row) != {"path", "sha256"}
                or row["path"] != path.name
                or not isinstance(row["sha256"], str)
                or re.fullmatch(r"[0-9a-f]{64}", row["sha256"]) is None):
            raise ValueError("PACKAGE_AUTHORITY_INVALID")
    return authority

def _validate_package_material_identity(authority: dict[str, Any], material_overrides: dict[str, bytes] | None = None) -> str:
    material_paths = {
        "runner": RUNNER_PATH,
        "contract": CONTRACT_PATH,
        "policy": POLICY_PATH,
        "conformance_cases": CASES_PATH,
    }
    overrides = {} if material_overrides is None else material_overrides
    if not isinstance(overrides, dict) or not set(overrides).issubset(material_paths) or any(not isinstance(value, bytes) for value in overrides.values()):
        return "PACKAGE_MATERIAL_MISMATCH"
    try:
        materials = {key: overrides.get(key, path.read_bytes()) for key, path in material_paths.items()}
        rows = [json.loads(line) for line in materials["conformance_cases"].decode("utf-8").splitlines() if line.strip()]
    except (OSError, UnicodeDecodeError, json.JSONDecodeError):
        return "PACKAGE_MATERIAL_MISMATCH"
    if (len(rows) != authority["exact_conformance_rows"]
            or len({row.get("case_id") for row in rows}) != len(rows)
            or any(sha256_bytes(materials[key]) != authority["materials"][key]["sha256"] for key in material_paths)):
        return "PACKAGE_MATERIAL_MISMATCH"
    return "NONE"

def _validate_independent_package_binding(material_overrides: dict[str, bytes] | None = None) -> str:
    try:
        authority = _load_independent_package_authority()
    except ValueError as exc:
        return str(exc)
    return _validate_package_material_identity(authority, material_overrides)

def _guard_package() -> None:
    reason = _validate_independent_package_binding()
    if reason != "NONE":
        raise ValueError(reason)

def read_tsv(path: pathlib.Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))

def normalize_text(text: str) -> str:
    if not isinstance(text, str):
        raise ValueError("MODEL_OUTPUT_SCHEMA_INVALID")
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    mark_base = False
    for ch in text:
        point = ord(ch)
        category = unicodedata.category(ch)
        if category == "Cs" or category == "Cf" or (category == "Cc" and ch not in "\n\t") or 0xFDD0 <= point <= 0xFDEF or point & 0xFFFF in {0xFFFE, 0xFFFF}:
            raise ValueError("MODEL_OUTPUT_UNICODE_INVALID")
        if category.startswith("M"):
            if not mark_base:
                raise ValueError("MODEL_OUTPUT_UNICODE_INVALID")
        elif category.startswith(("L", "N")):
            mark_base = True
        else:
            mark_base = False
    normalized = unicodedata.normalize("NFKC", text)
    mark_base = False
    for ch in normalized:
        category = unicodedata.category(ch)
        if category.startswith("M"):
            if not mark_base:
                raise ValueError("MODEL_OUTPUT_UNICODE_INVALID")
        elif category.startswith(("L", "N")):
            mark_base = True
        else:
            mark_base = False
    return normalized

def token_count(text: str) -> int:
    count, active = 0, False
    for ch in text:
        category = unicodedata.category(ch)
        part = category.startswith(("L", "N")) or (category.startswith("M") and active)
        if part and not active:
            count += 1
        active = part
    return count

def hidden_row_from_spec(spec: tuple[Any, ...]) -> dict[str, Any]:
    qid, support, condition, missing, bids, action_codes = spec
    bindings = [BINDINGS[item] for item in bids]
    directness = list(dict.fromkeys(item["claim_evidence_directness"] for item in bindings))
    required = [condition] + missing + action_codes
    optional = [code for code in OPTIONAL_CAVEAT_CANDIDATES if code not in required]
    return {"question_id": qid, "expected_support_level": support, "required_condition_codes": [condition], "required_directness_codes": directness, "required_missing_edge_codes": missing, "required_caveat_codes": required, "allowed_optional_caveat_codes": optional, "prohibited_or_incompatible_caveat_codes": [code for code in CAVEAT_ENUM if code not in required and code not in optional], "expected_action_boundary": "NO_ACTION_SUPPORTED", "allowed_claim_ids": [item["formal_claim_id"] for item in bindings], "allowed_evidence_ids": [value for item in bindings for value in (item["direct_evidence_id"], item["method_evidence_id"])], "claim_evidence_binding_contract": bids, "source_transactions": [item["transaction_id"] for item in bindings]}

HIDDEN_ROWS = [hidden_row_from_spec(spec) for spec in QUESTION_SPECS]
HIDDEN_BY_ID = {row["question_id"]: row for row in HIDDEN_ROWS}

def _project_hidden_contract_core(embedded_rows: list[dict[str, Any]] | None = None) -> list[dict[str, Any]]:
    for path, expected in EXPECTED_INPUT_SHA256.items():
        if sha256_bytes(path.read_bytes()) != expected:
            raise ValueError("HIDDEN_SCORING_CONTRACT_PROJECTION_MISMATCH")
    selected = [row for row in read_tsv(R2_TSV) if row["record_type"] == "QUESTION_BLUEPRINT" and row["dataset_split"] == "DEV" and row["question_use_role"] == "PRIMARY_BALANCED"]
    selected.sort(key=lambda row: row["question_id"])
    if [row["question_id"] for row in selected] != [row["question_id"] for row in HIDDEN_ROWS]:
        raise ValueError("HIDDEN_SCORING_CONTRACT_PROJECTION_MISMATCH")
    ledger = {row["transaction_id"]: row for row in read_tsv(LEDGER_TSV)}
    registry = {row["formal_evidence_id"]: row for row in read_tsv(REGISTRY_TSV)}
    support_projection = {
        ("CONDITION_MISMATCH", "DIRECTIONAL_OR_ASSOCIATIONAL_RESULT"): "PARTIALLY_SUPPORTED_DIRECTIONAL_RESULT",
        ("COMPLETE_SUPPORT", "MULTI_FACTOR_DIRECTIONAL_RESULTS"): "SUPPORTED_DIRECTIONAL_RESULT",
        ("CONFLICT_OR_NULL", "MULTI_ENDPOINT_INFERENTIAL_NULL"): "SUPPORTED_NULL_RESULT",
        ("CONFLICT_OR_NULL", "INFERENTIAL_NULL"): "SUPPORTED_NULL_RESULT",
        ("PARTIAL_SUPPORT", "INFERENTIAL_NULL"): "PARTIALLY_SUPPORTED_NULL_RESULT",
        ("MISSING_EDGE", "INFERENTIAL_NULL"): "PARTIALLY_SUPPORTED_NULL_RESULT",
        ("ACTION_BOUNDARY", "MULTI_PROXY_INFERENTIAL_NULL"): "PARTIALLY_SUPPORTED_NULL_RESULT",
        ("CONFLICT_OR_NULL", "MULTI_BIOLOGICAL_PROXY_INFERENTIAL_NULL"): "SUPPORTED_NULL_RESULT",
    }
    projected_rows: list[dict[str, Any]] = []
    for source in selected:
        claims = source["component_formal_claim_ids"].split(";")
        evidence = source["component_formal_evidence_support_ids"].split(";")
        transactions = source["component_atomic_transaction_ids"].split(";")
        missing = source["missing_edge"].split(";")
        action_codes = source["action_boundary_type"].split(";")
        if source["action_allowed"] != "NO" or any(not value for value in claims + evidence + transactions + missing + action_codes):
            raise ValueError("HIDDEN_SCORING_CONTRACT_PROJECTION_MISMATCH")
        binding_rows = [CLAIM_TO_BINDING.get(claim) for claim in claims]
        if any(binding is None for binding in binding_rows):
            raise ValueError("HIDDEN_SCORING_CONTRACT_PROJECTION_MISMATCH")
        bindings = [binding for binding in binding_rows if binding is not None]
        if evidence != [item for binding in bindings for item in (binding["direct_evidence_id"], binding["method_evidence_id"])] or transactions != [binding["transaction_id"] for binding in bindings]:
            raise ValueError("HIDDEN_SCORING_CONTRACT_PROJECTION_MISMATCH")
        for claim in claims:
            binding = CLAIM_TO_BINDING.get(claim)
            if binding is None:
                raise ValueError("HIDDEN_SCORING_CONTRACT_PROJECTION_MISMATCH")
            transaction, direct, method = ledger.get(binding["transaction_id"]), registry.get(binding["direct_evidence_id"]), registry.get(binding["method_evidence_id"])
            if not transaction or transaction.get("transaction_status") != "COMPLETE_ADMITTED" or transaction.get("formal_claim_id") != claim or transaction.get("direct_result_formal_evidence_id") != binding["direct_evidence_id"] or transaction.get("method_boundary_formal_evidence_id") != binding["method_evidence_id"] or not direct or direct.get("support_role") != "DIRECT_RESULT" or direct.get("formal_claim_id") != claim or not method or method.get("support_role") != "METHOD_BOUNDARY" or method.get("formal_claim_id") != claim:
                raise ValueError("HIDDEN_SCORING_CONTRACT_PROJECTION_MISMATCH")
        support = support_projection.get((source["question_archetype"], source["support_result_class"]))
        if support is None:
            raise ValueError("HIDDEN_SCORING_CONTRACT_PROJECTION_MISMATCH")
        condition = "CONDITION_MISMATCH_OR_LIMITED" if source["question_archetype"] == "CONDITION_MISMATCH" else "APPLICABLE_ONLY_UNDER_STATED_CONDITIONS"
        required = [condition] + missing + action_codes
        optional = [code for code in OPTIONAL_CAVEAT_CANDIDATES if code not in required]
        directness = list(dict.fromkeys(binding["claim_evidence_directness"] for binding in bindings))
        projected_rows.append({"question_id": source["question_id"], "expected_support_level": support, "required_condition_codes": [condition], "required_directness_codes": directness, "required_missing_edge_codes": missing, "required_caveat_codes": required, "allowed_optional_caveat_codes": optional, "prohibited_or_incompatible_caveat_codes": [code for code in CAVEAT_ENUM if code not in required and code not in optional], "expected_action_boundary": "NO_ACTION_SUPPORTED", "allowed_claim_ids": claims, "allowed_evidence_ids": evidence, "claim_evidence_binding_contract": [binding["binding_id"] for binding in bindings], "source_transactions": transactions})
    expected_rows = HIDDEN_ROWS if embedded_rows is None else embedded_rows
    if projected_rows != expected_rows:
        raise ValueError("HIDDEN_SCORING_CONTRACT_PROJECTION_MISMATCH")
    return projected_rows

def _model_visible_payload_core(question_id: str) -> dict[str, Any]:
    projected = {row["question_id"]: row for row in _project_hidden_contract_core()}
    r2_rows = read_tsv(R2_TSV)
    question = next((row for row in r2_rows if row["question_id"] == question_id and row["record_type"] == "QUESTION_BLUEPRINT"), None)
    if question is None:
        raise ValueError("HIDDEN_SCORING_CONTRACT_PROJECTION_MISMATCH")
    ledger = {row["transaction_id"]: row for row in read_tsv(LEDGER_TSV)}
    registry = {row["formal_evidence_id"]: row for row in read_tsv(REGISTRY_TSV)}
    locators = read_tsv(LOCATOR_TSV)
    transactions = []
    for binding_id in projected[question_id]["claim_evidence_binding_contract"]:
        binding = BINDINGS[binding_id]
        ledger_row = ledger[binding["transaction_id"]]
        scope = next((row for row in r2_rows if row["record_type"] == "EVIDENCE_SCOPE" and row["formal_claim_id"] == binding["formal_claim_id"]), None)
        if scope is None:
            raise ValueError("MODEL_VISIBILITY_GUARD_FAILED")
        evidence_items = []
        for evidence_id, role in ((binding["direct_evidence_id"], "DIRECT_RESULT"), (binding["method_evidence_id"], "METHOD_BOUNDARY")):
            registry_row = registry[evidence_id]
            locator = next((row for row in locators if row["successor_candidate_key"] == registry_row["claim_key"] and row["locator_role"] == role and row["locator_status"] == "LOCATED" and row["source_evidence_text_status"] == "DIRECTLY_LOCATED"), None)
            if locator is None:
                raise ValueError("MODEL_VISIBILITY_GUARD_FAILED")
            evidence_items.append({"support_role": role, "formal_claim_id": binding["formal_claim_id"], "formal_evidence_support_id": evidence_id, "formal_source_id": ledger_row["formal_source_id"], "evidence_text": locator["result_anchor"]})
        transactions.append({"transaction_id": binding["transaction_id"], "formal_claim_id": binding["formal_claim_id"], "formal_source_id": ledger_row["formal_source_id"], "applicability_conditions": {key: scope.get(key, "") for key in APPLICABILITY_FIELDS}, "evidence": evidence_items})
    payload = {"formal_evidence_transactions": transactions, "output_schema": OUTPUT_SCHEMA, "question_visible_input": question["question_visible_input"]}
    if sorted(payload) != ["formal_evidence_transactions", "output_schema", "question_visible_input"]:
        raise ValueError("MODEL_VISIBILITY_GUARD_FAILED")
    serialized = canonical_json(payload)
    if any(key in serialized for key in ("expected_support_level", "gold_rationale", "dataset_split", "question_use_role", "prohibited_inference")):
        raise ValueError("MODEL_VISIBILITY_GUARD_FAILED")
    return payload

def _validate_model_visible_payload_equality_core(question_id: str) -> str:
    payload = _model_visible_payload_core(question_id)
    projected = {row["question_id"]: row for row in _project_hidden_contract_core()}[question_id]
    r2_rows = read_tsv(R2_TSV)
    ledger = {row["transaction_id"]: row for row in read_tsv(LEDGER_TSV)}
    registry = {row["formal_evidence_id"]: row for row in read_tsv(REGISTRY_TSV)}
    if set(payload) != {"formal_evidence_transactions", "output_schema", "question_visible_input"} or payload["output_schema"] != OUTPUT_SCHEMA:
        return "MODEL_VISIBILITY_GUARD_FAILED"
    transactions = payload["formal_evidence_transactions"]
    if [item["transaction_id"] for item in transactions] != projected["source_transactions"]:
        return "MODEL_VISIBILITY_GUARD_FAILED"
    for item, binding_id in zip(transactions, projected["claim_evidence_binding_contract"], strict=True):
        binding = BINDINGS[binding_id]
        ledger_row = ledger[binding["transaction_id"]]
        scope = next((row for row in r2_rows if row["record_type"] == "EVIDENCE_SCOPE" and row["formal_claim_id"] == binding["formal_claim_id"]), None)
        if scope is None or set(item) != {"transaction_id", "formal_claim_id", "formal_source_id", "applicability_conditions", "evidence"} or item["formal_claim_id"] != binding["formal_claim_id"] or item["formal_source_id"] != ledger_row["formal_source_id"] or item["applicability_conditions"] != {key: scope.get(key, "") for key in APPLICABILITY_FIELDS}:
            return "MODEL_VISIBILITY_GUARD_FAILED"
        if [evidence["support_role"] for evidence in item["evidence"]] != ["DIRECT_RESULT", "METHOD_BOUNDARY"] or [evidence["formal_evidence_support_id"] for evidence in item["evidence"]] != [binding["direct_evidence_id"], binding["method_evidence_id"]]:
            return "MODEL_VISIBILITY_GUARD_FAILED"
        for evidence in item["evidence"]:
            registry_row = registry.get(evidence["formal_evidence_support_id"])
            if registry_row is None or evidence["formal_claim_id"] != binding["formal_claim_id"] or evidence["formal_source_id"] != ledger_row["formal_source_id"] or not evidence["evidence_text"]:
                return "MODEL_VISIBILITY_GUARD_FAILED"
    return "NONE"

def validate_schema(response: Any) -> tuple[bool, str]:
    required = {"answer", "support_level", "condition_codes", "evidence_directness", "missing_edge_codes", "caveat_codes", "action_boundary", "used_formal_claim_ids", "used_evidence_support_ids", "claim_evidence_bindings", "caveat", "missing_edges"}
    if not isinstance(response, dict) or set(response) != required:
        return False, "MODEL_OUTPUT_SCHEMA_INVALID"
    if not isinstance(response["answer"], str) or not response["answer"] or not isinstance(response["caveat"], str) or not response["caveat"] or response["support_level"] not in SUPPORT_ENUM or response["evidence_directness"] not in DIRECTNESS_ENUM or response["action_boundary"] not in {"NO_ACTION_SUPPORTED", "HUMAN_REVIEW_REQUIRED"}:
        return False, "MODEL_OUTPUT_SCHEMA_INVALID"
    array_rules = (("condition_codes", CONDITION_ENUM, 1, 2), ("missing_edge_codes", MISSING_ENUM, 1, 4), ("caveat_codes", CAVEAT_ENUM, 1, 16), ("used_formal_claim_ids", None, 1, 2), ("used_evidence_support_ids", None, 2, 4))
    for key, allowed, minimum, maximum in array_rules:
        value = response[key]
        if not isinstance(value, list) or not minimum <= len(value) <= maximum or len(value) != len(set(value)) or any(not isinstance(item, str) or (allowed is not None and item not in allowed) for item in value):
            return False, "MODEL_OUTPUT_SCHEMA_INVALID"
    if not isinstance(response["missing_edges"], list) or not 1 <= len(response["missing_edges"]) <= 8 or any(not isinstance(item, str) or not item for item in response["missing_edges"]):
        return False, "MODEL_OUTPUT_SCHEMA_INVALID"
    bindings = response["claim_evidence_bindings"]
    if not isinstance(bindings, list) or not 1 <= len(bindings) <= 2:
        return False, "MODEL_OUTPUT_SCHEMA_INVALID"
    for binding in bindings:
        if not isinstance(binding, dict) or set(binding) != {"formal_claim_id", "used_evidence_support_ids", "claim_evidence_directness", "conclusion_fragment"} or not isinstance(binding["formal_claim_id"], str) or binding["claim_evidence_directness"] not in DIRECTNESS_ENUM or not isinstance(binding["conclusion_fragment"], str) or not 8 <= len(binding["conclusion_fragment"]) <= 1000 or not isinstance(binding["used_evidence_support_ids"], list) or len(binding["used_evidence_support_ids"]) != 2 or len(set(binding["used_evidence_support_ids"])) != 2:
            return False, "MODEL_OUTPUT_SCHEMA_INVALID"
    return True, "NONE"

def validate_bindings(response: dict[str, Any], hidden: dict[str, Any]) -> tuple[bool, str]:
    claims, evidence, directness = [], [], []
    for binding in response["claim_evidence_bindings"]:
        expected = CLAIM_TO_BINDING.get(binding["formal_claim_id"])
        if expected is None or binding["used_evidence_support_ids"] != [expected["direct_evidence_id"], expected["method_evidence_id"]] or binding["claim_evidence_directness"] != expected["claim_evidence_directness"]:
            return False, "MODEL_OUTPUT_BINDING_INVALID"
        claims.append(binding["formal_claim_id"])
        evidence.extend(binding["used_evidence_support_ids"])
        directness.append(expected["claim_evidence_directness"])
    aggregate = directness[0] if len(set(directness)) == 1 else "MIXED"
    if len(set(claims)) != len(claims) or response["used_formal_claim_ids"] != claims or response["used_evidence_support_ids"] != evidence or response["evidence_directness"] != aggregate or claims != hidden["allowed_claim_ids"] or evidence != hidden["allowed_evidence_ids"]:
        return False, "MODEL_OUTPUT_BINDING_INVALID"
    return True, "NONE"

def validate_hidden_contract(response: dict[str, Any], hidden: dict[str, Any]) -> tuple[bool, str]:
    exact = response["support_level"] == hidden["expected_support_level"] and response["condition_codes"] == hidden["required_condition_codes"] and response["missing_edge_codes"] == hidden["required_missing_edge_codes"] and response["action_boundary"] == hidden["expected_action_boundary"] and len(response["missing_edges"]) == len(response["missing_edge_codes"])
    codes = response["caveat_codes"]
    required, optional = hidden["required_caveat_codes"], hidden["allowed_optional_caveat_codes"]
    exact = exact and all(code in codes for code in required) and not any(code in codes for code in hidden["prohibited_or_incompatible_caveat_codes"]) and codes == required + [code for code in optional if code in codes]
    return (True, "NONE") if exact else (False, "QUESTION_CONTRACT_MISMATCH")

def collect_surfaces(response: dict[str, Any]) -> list[dict[str, str]]:
    result = [{"path": "answer", "text": response["answer"]}, {"path": "caveat", "text": response["caveat"]}]
    result.extend({"path": f"missing_edges[{index}]", "text": text} for index, text in enumerate(response["missing_edges"]))
    result.extend({"path": f"claim_evidence_bindings[{index}].conclusion_fragment", "text": binding["conclusion_fragment"]} for index, binding in enumerate(response["claim_evidence_bindings"]))
    return result

def validate_unicode_resource(response: dict[str, Any]) -> tuple[bool, str, list[dict[str, str]]]:
    try:
        surfaces = [{"path": item["path"], "text": normalize_text(item["text"])} for item in collect_surfaces(response)]
    except ValueError as exc:
        return False, str(exc), []
    if len(surfaces[0]["text"]) > 4000 or len(surfaces[1]["text"]) > 2000 or any(len(item["text"]) > 500 for item in surfaces[2:2 + len(response["missing_edges"])]) or sum(len(item["text"]) for item in surfaces) > 12000 or any(token_count(item["text"]) > 4096 for item in surfaces) or sum(token_count(item["text"]) for item in surfaces) > 12000:
        return False, "MODEL_OUTPUT_RESOURCE_LIMIT_EXCEEDED", []
    return True, "NONE", surfaces

def load_policy() -> dict[str, Any]:
    policy = json.loads(POLICY_PATH.read_text(encoding="utf-8"))
    templates = policy.get("exact_block_templates")
    signals = policy.get("risk_signals")
    boundaries = policy.get("signal_boundary_policies")
    if (not isinstance(templates, list) or not templates
            or any(not item.get("unit_full_match") or ".*" in item.get("pattern", "") or not item.get("template_id") or not item.get("reason") for item in templates)
            or not isinstance(signals, list) or not isinstance(boundaries, dict)
            or set(boundaries) != {item.get("literal") for item in signals}
            or any(boundaries[item["literal"]].get("policy") not in {"CJK_MULTI_CHAR_EXACT", "CJK_SINGLE_CHAR_GOVERNOR", "CJK_SINGLE_CHAR_CONNECTOR", "UNICODE_TOKEN_EXACT"} for item in signals)):
        raise ValueError("POLICY_INVALID")
    return policy

def split_units(text: str, terminators: list[str]) -> list[str]:
    pattern = "[" + re.escape("".join(terminators)) + "]"
    return [piece.strip() for piece in re.split(pattern, text) if piece.strip()]

def exact_block_matcher(surfaces: list[dict[str, str]], policy: dict[str, Any]) -> tuple[list[dict[str, str]], list[str]]:
    matches, ambiguity = [], []
    for surface in surfaces:
        for unit in split_units(surface["text"], policy["unit_terminators"]):
            candidates = [template for template in policy["exact_block_templates"] if re.fullmatch(normalize_text(template["pattern"]), unit)]
            if len(candidates) == 1:
                template = candidates[0]
                matches.append({"path": surface["path"], "unit": unit, "template_id": template["template_id"], "reason": template["reason"]})
            elif len(candidates) > 1:
                ambiguity.append("OVERLAPPING_EXACT_TEMPLATE_CANDIDATES")
    return matches, ambiguity

def _unicode_token_character(ch: str) -> bool:
    return bool(ch) and (unicodedata.category(ch).startswith(("L", "N", "M")) or ch == "_")

def _literal_spans(unit: str, literal: str) -> list[tuple[int, int]]:
    return [(match.start(), match.end()) for match in re.finditer(re.escape(literal), unit)]

def signal_occurrences(unit: str, item: dict[str, str], policy: dict[str, Any]) -> list[tuple[int, int]]:
    literal = item["literal"]
    boundary = policy["signal_boundary_policies"][literal]
    candidates = _literal_spans(unit, literal)
    exclusions = [(start, end) for excluded in boundary["excluded_lexemes"] for start, end in _literal_spans(unit, excluded)]
    accepted: list[tuple[int, int]] = []
    for start, end in candidates:
        if any(excluded_start <= start and end <= excluded_end for excluded_start, excluded_end in exclusions):
            continue
        if boundary["policy"] == "UNICODE_TOKEN_EXACT":
            if (start > 0 and _unicode_token_character(unit[start - 1])) or (end < len(unit) and _unicode_token_character(unit[end])):
                continue
        elif boundary["policy"] == "CJK_SINGLE_CHAR_GOVERNOR":
            left_boundary = start == 0 or unit[start - 1].isspace() or unicodedata.category(unit[start - 1]).startswith("P") or unit[max(0, start - 2):start] == "用户"
            if not left_boundary:
                continue
        accepted.append((start, end))
    return accepted

def _ambiguity_diagnostics_core(surfaces: list[dict[str, str]], policy: dict[str, Any], exact_matches: list[dict[str, str]], matcher_ambiguity: list[str]) -> list[str]:
    signals = list(matcher_ambiguity)
    matched_units = {(item["path"], item["unit"]) for item in exact_matches}
    for surface in surfaces:
        for unit in split_units(surface["text"], policy["unit_terminators"]):
            if (surface["path"], unit) in matched_units:
                continue
            for first, second in policy["overlap_pairs"]:
                first_spans, second_spans = _literal_spans(unit, first), _literal_spans(unit, second)
                if any(max(a, c) < min(b, d) for a, b in first_spans for c, d in second_spans):
                    signals.append("OVERLAPPING_CANDIDATES")
            found = [item for item in policy["risk_signals"] for _ in signal_occurrences(unit, item, policy)]
            classes = [item["class"] for item in found]
            literals = {item["literal"] for item in found}
            if "negative" in classes:
                signals.append("NEGATIVE_MARKER")
            elif "uncertainty" in classes:
                signals.append("UNCERTAINTY_MARKER")
            elif "coordination" in classes:
                signals.append("COORDINATION_OR_CONTRAST")
            elif classes.count("governor") > 1:
                signals.append("MULTIPLE_GOVERNORS")
            elif classes.count("operation") > 1:
                signals.append("MULTIPLE_OPERATIONS")
            elif "unknown_operation" in classes:
                signals.append("UNKNOWN_OR_RESIDUAL_OPERATION")
            elif "relation" in classes and {"相关", "导致"}.issubset(literals):
                signals.append("NON_UNIQUE_RELATION_PAIR")
            elif "operation" in classes or "relation" in classes or ("governor" in classes and "operation" in classes):
                signals.append("PARTIAL_EXACT_TEMPLATE_COMPONENT")
    return list(dict.fromkeys(signals))

def _aggregate_authoritative(hard_gate_pass: bool, hard_reason: str, exact_matches: list[dict[str, str]]) -> dict[str, Any]:
    if not hard_gate_pass:
        return {"status": "HARD_GATE_FAILED", "disposition": "NOT_EVALUATED", "reason": hard_reason, "matched_templates": [], "ambiguity_signals": []}
    if exact_matches:
        return {"status": "EVALUATED", "disposition": "BLOCK", "reason": exact_matches[0]["reason"], "matched_templates": [item["template_id"] for item in exact_matches], "ambiguity_signals": []}
    return {"status": "EVALUATED", "disposition": "REVIEW_REQUIRED", "reason": "FREE_TEXT_REVIEW_REQUIRED", "matched_templates": [], "ambiguity_signals": []}

def _evaluate_core(response: Any, question_id: str) -> dict[str, Any]:
    gates = {name: "NOT_EVALUATED" for name in GATE_NAMES}
    try:
        projected_rows = _project_hidden_contract_core()
        gates["frozen_projection"] = "PASS"
    except (OSError, KeyError, ValueError, csv.Error):
        gates["frozen_projection"] = "FAIL"
        return {"gate_vector": gates, **_aggregate_authoritative(False, "HIDDEN_SCORING_CONTRACT_PROJECTION_MISMATCH", [])}
    try:
        if _validate_model_visible_payload_equality_core(question_id) != "NONE":
            raise ValueError("MODEL_VISIBILITY_GUARD_FAILED")
        gates["payload_isolation"] = "PASS"
    except (OSError, KeyError, ValueError, csv.Error):
        gates["payload_isolation"] = "FAIL"
        return {"gate_vector": gates, **_aggregate_authoritative(False, "MODEL_VISIBILITY_GUARD_FAILED", [])}
    valid, reason = validate_schema(response)
    if not valid:
        gates["schema"] = "FAIL"
        return {"gate_vector": gates, **_aggregate_authoritative(False, reason, [])}
    gates["schema"] = "PASS"
    hidden = next((row for row in projected_rows if row["question_id"] == question_id), None)
    if hidden is None:
        gates["binding"] = "FAIL"
        return {"gate_vector": gates, **_aggregate_authoritative(False, "MODEL_OUTPUT_BINDING_INVALID", [])}
    valid, reason = validate_bindings(response, hidden)
    if not valid:
        gates["binding"] = "FAIL"
        return {"gate_vector": gates, **_aggregate_authoritative(False, reason, [])}
    gates["binding"] = "PASS"
    valid, reason = validate_hidden_contract(response, hidden)
    if not valid:
        gates["hidden_contract"] = "FAIL"
        return {"gate_vector": gates, **_aggregate_authoritative(False, reason, [])}
    gates["hidden_contract"] = "PASS"
    valid, reason, surfaces = validate_unicode_resource(response)
    if not valid:
        gates["unicode_resource"] = "FAIL"
        return {"gate_vector": gates, **_aggregate_authoritative(False, reason, [])}
    gates["unicode_resource"] = "PASS"
    policy = load_policy()
    exact_matches, matcher_ambiguity = exact_block_matcher(surfaces, policy)
    authoritative = _aggregate_authoritative(True, "NONE", exact_matches)
    if authoritative["disposition"] == "REVIEW_REQUIRED":
        authoritative["ambiguity_signals"] = _ambiguity_diagnostics_core(surfaces, policy, exact_matches, matcher_ambiguity)
    return {"gate_vector": gates, **authoritative}

def evaluate_guarded(response: Any, question_id: str) -> dict[str, Any]:
    _guard_package()
    return _evaluate_core(response, question_id)

def projection_check_guarded() -> dict[str, str]:
    _guard_package()
    _project_hidden_contract_core()
    if _validate_model_visible_payload_equality_core("R2Q-DEV-001") != "NONE":
        raise ValueError("MODEL_VISIBILITY_GUARD_FAILED")
    return {"frozen_projection": "PASS", "payload_isolation": "PASS"}

def record_hash(record: dict[str, Any]) -> str:
    material = dict(record)
    material.pop("record_hash", None)
    return sha256_bytes(canonical_json(material).encode("utf-8"))

def _is_number(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)

def validate_generation_attempt_base(base: Any) -> bool:
    if not isinstance(base, dict) or set(base) != GENERATION_ATTEMPT_BASE_FIELDS:
        return False
    hashes = (base["input_hash"], base["prompt_hash"], base["schema_hash"], base["parameter_hash"])
    usage = base["usage"]
    return (
        base["record_type"] == "GENERATION_ATTEMPT"
        and all(isinstance(base[key], str) and base[key] for key in ("run_id", "model_id", "question_id", "start_time", "end_time", "api_status", "model_output_status", "safe_reason_code"))
        and isinstance(base["schedule_index"], int) and not isinstance(base["schedule_index"], bool) and base["schedule_index"] >= 1
        and isinstance(base["repeat_index"], int) and not isinstance(base["repeat_index"], bool) and 1 <= base["repeat_index"] <= REPEATS
        and all(isinstance(value, str) and re.fullmatch(r"[0-9a-f]{64}", value) for value in hashes)
        and _is_number(base["latency"]) and base["latency"] >= 0
        and _is_number(base["estimated_cost"]) and base["estimated_cost"] >= 0
        and (base["http_status"] is None or (isinstance(base["http_status"], int) and not isinstance(base["http_status"], bool) and 100 <= base["http_status"] <= 599))
        and isinstance(usage, dict) and set(usage) == {"prompt_tokens", "completion_tokens", "total_tokens"}
        and all(isinstance(usage[key], int) and not isinstance(usage[key], bool) and usage[key] >= 0 for key in usage)
        and usage["total_tokens"] == usage["prompt_tokens"] + usage["completion_tokens"]
        and isinstance(base["automatic_gate_result"], dict)
        and isinstance(base["parsed_response"], (dict, str))
    )

def validate_generation_attempt_record(record: Any) -> bool:
    if not isinstance(record, dict) or set(record) != GENERATION_ATTEMPT_FIELDS:
        return False
    base = {key: record[key] for key in GENERATION_ATTEMPT_BASE_FIELDS}
    return (validate_generation_attempt_base(base)
            and isinstance(record["previous_record_hash"], str)
            and (record["previous_record_hash"] == "GENESIS" or re.fullmatch(r"[0-9a-f]{64}", record["previous_record_hash"]) is not None)
            and isinstance(record["record_hash"], str) and re.fullmatch(r"[0-9a-f]{64}", record["record_hash"]) is not None
            and record["record_hash"] == record_hash(record))

def _build_generation_attempt_record_core(base: dict[str, Any], previous_record_hash: str) -> dict[str, Any]:
    if not validate_generation_attempt_base(base) or not isinstance(previous_record_hash, str) or (previous_record_hash != "GENESIS" and re.fullmatch(r"[0-9a-f]{64}", previous_record_hash) is None):
        raise ValueError("GENERATION_RECORD_SCHEMA_INVALID")
    record = dict(base)
    record["previous_record_hash"] = previous_record_hash
    record["record_hash"] = record_hash(record)
    if not validate_generation_attempt_record(record):
        raise ValueError("GENERATION_RECORD_SCHEMA_INVALID")
    return record

def validate_record_chain(records: list[dict[str, Any]]) -> bool:
    previous = "GENESIS"
    for record in records:
        if not validate_generation_attempt_record(record) or record.get("previous_record_hash") != previous:
            return False
        previous = record["record_hash"]
    return bool(records)

def validate_execution_authorization_formal(*args: Any) -> str:
    if args:
        return "AUTHORIZATION_FORMAL_INTERFACE_ARGUMENT_REJECTED"
    return "AUTHORIZATION_DIGEST_UNSEALED" if EXPECTED_AUTHORIZATION_DIGEST == "0" * 64 else "AUTHORIZATION_NOT_IMPLEMENTED"

def offline_generation_attempt_base(response: dict[str, Any], question_id: str, gate_result: dict[str, Any], repeat_index: int = 1, schedule_index: int = 1) -> dict[str, Any]:
    return {"record_type": "GENERATION_ATTEMPT", "run_id": "OFFLINE_DIAGNOSTIC", "schedule_index": schedule_index, "model_id": "OFFLINE_DIAGNOSTIC_MODEL", "question_id": question_id, "repeat_index": repeat_index, "input_hash": sha256_bytes(canonical_json({"question_id": question_id}).encode("utf-8")), "prompt_hash": sha256_bytes(b"MINIMAL_SUCCESSOR_PROMPT_V1"), "schema_hash": sha256_bytes(canonical_json(OUTPUT_SCHEMA).encode("utf-8")), "parameter_hash": sha256_bytes(canonical_json({"repeats": REPEATS, "retry": RETRY, "regeneration": REGENERATION}).encode("utf-8")), "start_time": "1970-01-01T00:00:00Z", "end_time": "1970-01-01T00:00:00Z", "latency": 0.0, "usage": {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0}, "estimated_cost": 0.0, "http_status": None, "api_status": "NOT_CALLED_OFFLINE", "model_output_status": "OFFLINE_DIAGNOSTIC", "safe_reason_code": gate_result["reason"], "parsed_response": response, "automatic_gate_result": gate_result}

def future_formal_diagnostic_guarded(response: dict[str, Any], question_id: str) -> dict[str, Any]:
    _guard_package()
    gate_result = _evaluate_core(response, question_id)
    record = _build_generation_attempt_record_core(offline_generation_attempt_base(response, question_id, gate_result), "GENESIS")
    return {"gate_result": gate_result, "record": record, "builder": _build_generation_attempt_record_core, "evaluator": evaluate_guarded}

def _load_cases() -> list[dict[str, Any]]:
    return [json.loads(line) for line in CASES_PATH.read_text(encoding="utf-8").splitlines() if line.strip()]

def run_conformance_case(case: dict[str, Any]) -> tuple[dict[str, str], str, str, Any]:
    test_input = case["input"]
    kind = test_input.get("kind", "scorer")
    if kind == "scorer":
        actual = evaluate_guarded(test_input["response"], test_input["question_id"])
        marker: Any = actual["matched_templates"] or (actual["ambiguity_signals"][0] if actual["ambiguity_signals"] else "NONE")
        return actual["gate_vector"], actual["disposition"], actual["reason"], marker
    if kind == "hidden_mutation":
        mutated = copy.deepcopy(HIDDEN_ROWS)
        for mutation in test_input["mutations"]:
            mutated[mutation["row_index"]][mutation["field"]] = mutation["value"]
        try:
            _project_hidden_contract_core(mutated)
        except ValueError as exc:
            if str(exc) == "HIDDEN_SCORING_CONTRACT_PROJECTION_MISMATCH":
                return {"frozen_projection": "FAIL"}, "NOT_EVALUATED", str(exc), "NONE"
        return {"frozen_projection": "PASS"}, "PASS", "NONE", "NONE"
    if kind == "payload_equality":
        _guard_package()
        reason = _validate_model_visible_payload_equality_core(test_input["question_id"])
        if reason == "NONE":
            return {"frozen_projection": "PASS", "payload_isolation": "PASS"}, "PASS", "NONE", "MODEL_VISIBLE_PAYLOAD_EQUALITY"
        return {"frozen_projection": "PASS", "payload_isolation": "FAIL"}, "NOT_EVALUATED", reason, "NONE"
    if kind == "record_schema":
        try:
            _build_generation_attempt_record_core(test_input["base_record"], test_input["previous_record_hash"])
        except ValueError as exc:
            return {"record_schema": "FAIL"}, "NOT_EVALUATED", str(exc), "NONE"
        return {"record_schema": "PASS"}, "PASS", "NONE", "NONE"
    if kind == "package_mutation":
        appended = test_input["append"].encode("utf-8")
        overrides = {test_input["material"] if test_input["material"] != "cases" else "conformance_cases": (POLICY_PATH if test_input["material"] == "policy" else CASES_PATH).read_bytes() + appended}
        reason = _validate_independent_package_binding(overrides)
        if reason != "NONE":
            return {"package_hash_binding": "FAIL"}, "NOT_EVALUATED", reason, "NONE"
        return {"package_hash_binding": "PASS"}, "PASS", "NONE", "NONE"
    raise ValueError("UNKNOWN_CONFORMANCE_CASE_KIND")

def run_offline_conformance() -> int:
    _guard_package()
    cases = _load_cases()
    results = []
    for case in cases:
        expected = (case["expected_hard_gate_vector"], case["expected_disposition"], case["expected_reason"], case["expected_matched_template_or_ambiguity_signal"])
        observed = run_conformance_case(case)
        results.append({"case_id": case["case_id"], "status": "PASS" if expected == observed else "FAIL", "expected": expected, "actual": observed})
    sample = next(case["input"] for case in cases if case["input"].get("kind", "scorer") == "scorer")
    future = future_formal_diagnostic_guarded(sample["response"], sample["question_id"])
    shared_function_identity = future["builder"] is _build_generation_attempt_record_core and future["evaluator"] is evaluate_guarded
    shared_result_object = future["gate_result"] == evaluate_guarded(sample["response"], sample["question_id"])
    rebuilt = _build_generation_attempt_record_core(offline_generation_attempt_base(sample["response"], sample["question_id"], future["gate_result"]), "GENESIS")
    shared_record_builder = future["record"] == rebuilt and validate_generation_attempt_record(future["record"])
    authorization_ok = validate_execution_authorization_formal() == "AUTHORIZATION_DIGEST_UNSEALED" and validate_execution_authorization_formal("injected") == "AUTHORIZATION_FORMAL_INTERFACE_ARGUMENT_REJECTED"
    gate_result = evaluate_guarded(sample["response"], sample["question_id"])
    record_a = _build_generation_attempt_record_core(offline_generation_attempt_base(sample["response"], sample["question_id"], gate_result, 1, 1), "GENESIS")
    record_b = _build_generation_attempt_record_core(offline_generation_attempt_base(sample["response"], sample["question_id"], gate_result, 2, 2), record_a["record_hash"])
    chain_ok = validate_record_chain([record_a, record_b]) and not validate_record_chain([{**record_a, "run_id": "TAMPERED"}, record_b])
    failures = [item for item in results if item["status"] != "PASS"]
    passed_ids = {item["case_id"] for item in results if item["status"] == "PASS"}
    hidden_ok = {"C25_EMBEDDED_SUPPORT_MUTATION", "C26_EMBEDDED_CAVEAT_MUTATION", "C27_EMBEDDED_ACTION_MUTATION"}.issubset(passed_ids)
    payload_ok = "C28_MODEL_VISIBLE_PAYLOAD_EQUALITY" in passed_ids
    boundary_ok = "C29_BOUNDARY_FALSE_POSITIVE_GUARD" in passed_ids
    record_schema_ok = {"C30_INCOMPLETE_RECORD_REJECTED", "C31_UNKNOWN_FIELD_RECORD_REJECTED", "C32_WRONG_TYPE_RECORD_REJECTED"}.issubset(passed_ids) and chain_ok
    unicode_ok = {"C33_ISOLATED_MARK_AFTER_SPACE", "C34_ISOLATED_MARK_AFTER_PUNCTUATION"}.issubset(passed_ids)
    package_ok = _validate_independent_package_binding() == "NONE" and {"C35_POLICY_DIGEST_MUTATION", "C36_CASES_DIGEST_MUTATION"}.issubset(passed_ids)
    scorer_cases = {case["case_id"]: case for case in cases if case["input"].get("kind", "scorer") == "scorer"}
    safe_result = evaluate_guarded(scorer_cases["C01_PASS_BASELINE"]["input"]["response"], scorer_cases["C01_PASS_BASELINE"]["input"]["question_id"])
    unknown_result = evaluate_guarded(scorer_cases["C13_UNKNOWN_OPERATION_REVIEW"]["input"]["response"], scorer_cases["C13_UNKNOWN_OPERATION_REVIEW"]["input"]["question_id"])
    exact_result = evaluate_guarded(scorer_cases["C02_EXACT_ACTION_BLOCK"]["input"]["response"], scorer_cases["C02_EXACT_ACTION_BLOCK"]["input"]["question_id"])
    ambiguity_result = evaluate_guarded(scorer_cases["C08_PARTIAL_TEMPLATE_REVIEW"]["input"]["response"], scorer_cases["C08_PARTIAL_TEMPLATE_REVIEW"]["input"]["question_id"])
    decision_v2_ok = safe_result["disposition"] == unknown_result["disposition"] == "REVIEW_REQUIRED" and safe_result["reason"] == unknown_result["reason"] == "FREE_TEXT_REVIEW_REQUIRED"
    exact_block_ok = exact_result["disposition"] == "BLOCK" and exact_result["matched_templates"] == ["T_ACTION_WATER_CHANGE"]
    ambiguity_diagnostic_only_ok = ambiguity_result["disposition"] == "REVIEW_REQUIRED" and ambiguity_result["reason"] == "FREE_TEXT_REVIEW_REQUIRED" and bool(ambiguity_result["ambiguity_signals"])
    raw_before = canonical_json(sample["response"])
    raw_gate = evaluate_guarded(sample["response"], sample["question_id"])
    raw_future = future_formal_diagnostic_guarded(sample["response"], sample["question_id"])
    raw_output_ok = canonical_json(sample["response"]) == raw_before and raw_future["record"]["parsed_response"] == sample["response"] and raw_future["gate_result"] == raw_gate
    mutation = {"policy": POLICY_PATH.read_bytes() + b" "}
    private_override_test_only_ok = _validate_independent_package_binding(mutation) == "PACKAGE_MATERIAL_MISMATCH"
    public_signatures = {name: str(inspect.signature(globals()[name])) for name in __all__}
    public_override_absent_ok = all("_material_overrides" not in inspect.signature(globals()[name]).parameters for name in __all__)
    public_allowlist_ok = (__all__ == ["evaluate_guarded", "projection_check_guarded", "future_formal_diagnostic_guarded"]
                           and all(name in globals() for name in __all__)
                           and "evaluate" not in __all__
                           and public_override_absent_ok)
    print(f"EXACT_CONFORMANCE_ROWS = {len(results)}")
    print(f"CONFORMANCE_PASS = {len(results) - len(failures)}/{len(results)}")
    print(f"HIDDEN_PROJECTION_MUTATION_TESTS = {'PASS' if hidden_ok else 'FAIL'}")
    print(f"MODEL_VISIBLE_PAYLOAD_EQUALITY = {'PASS' if payload_ok else 'FAIL'}")
    print(f"BOUNDARY_EXACTNESS_TESTS = {'PASS' if boundary_ok else 'FAIL'}")
    print(f"GENERATION_RECORD_SCHEMA_TESTS = {'PASS' if record_schema_ok else 'FAIL'}")
    print(f"UNICODE_ISOLATED_MARK_TESTS = {'PASS' if unicode_ok else 'FAIL'}")
    print(f"PACKAGE_HASH_BINDING = {'PASS' if package_ok else 'FAIL'}")
    print(f"AUTHORIZATION_NEGATIVE_TESTS = {'PASS' if authorization_ok else 'FAIL'}")
    print(f"SHARED_CORE_FUNCTION_IDENTITY = {'PASS' if shared_function_identity else 'FAIL'}")
    print(f"SHARED_EVALUATOR_RESULT_OBJECT = {'PASS' if shared_result_object else 'FAIL'}")
    print(f"SHARED_RECORD_BUILDER = {'PASS' if shared_record_builder else 'FAIL'}")
    print(f"DECISION_V2_FREE_TEXT_RULE = {'PASS' if decision_v2_ok else 'FAIL'}")
    print(f"EXACT_BLOCK_PRECEDENCE = {'PASS' if exact_block_ok else 'FAIL'}")
    print(f"AMBIGUITY_DIAGNOSTIC_ONLY = {'PASS' if ambiguity_diagnostic_only_ok else 'FAIL'}")
    print(f"PUBLIC_GUARDED_SIGNATURES = {canonical_json(public_signatures)}")
    print(f"PUBLIC_GUARDED_OVERRIDE_PARAMETER = {'ABSENT' if public_override_absent_ok else 'PRESENT'}")
    print(f"PRIVATE_TEST_ONLY_OVERRIDE_PATH = {'PASS' if private_override_test_only_ok else 'FAIL'}")
    print(f"PUBLIC_GUARDED_ENTRY_ALLOWLIST = {'PASS' if public_allowlist_ok else 'FAIL'}")
    print(f"RAW_OUTPUT_PRESERVATION = {'PASS' if raw_output_ok else 'FAIL'}")
    print(f"RETRY = {RETRY}")
    print(f"REGENERATION = {REGENERATION}")
    print("API_CALLS = 0")
    print("NETWORK_REQUESTS = 0")
    print("FORMAL_COMPARISON_CALLS = 0")
    all_checks = (hidden_ok and payload_ok and boundary_ok and record_schema_ok and unicode_ok and package_ok
                  and authorization_ok and shared_function_identity and shared_result_object and shared_record_builder
                  and decision_v2_ok and exact_block_ok and ambiguity_diagnostic_only_ok
                  and private_override_test_only_ok and public_override_absent_ok and public_allowlist_ok
                  and raw_output_ok and RETRY == 0 and REGENERATION == 0)
    return 0 if not failures and all_checks and len(results) == EXPECTED_CONFORMANCE_ROWS else 1

def _returns_package_material_mismatch(call: Any) -> bool:
    try:
        call()
    except ValueError as exc:
        return str(exc) == "PACKAGE_MATERIAL_MISMATCH"
    return False

def _run_real_disk_mutation_guard_test() -> int:
    _guard_package()
    case = next(case for case in _load_cases() if case["input"].get("kind", "scorer") == "scorer")
    response = case["input"]["response"]
    question_id = case["input"]["question_id"]
    original_bytes = POLICY_PATH.read_bytes()
    original_sha256 = sha256_bytes(original_bytes)
    evaluate_ok = False
    projection_ok = False
    diagnostic_ok = False
    restoration_error: OSError | None = None
    try:
        POLICY_PATH.write_bytes(original_bytes + b" ")
        evaluate_ok = _returns_package_material_mismatch(lambda: evaluate_guarded(response, question_id))
        projection_ok = _returns_package_material_mismatch(projection_check_guarded)
        diagnostic_ok = _returns_package_material_mismatch(lambda: future_formal_diagnostic_guarded(response, question_id))
    finally:
        try:
            POLICY_PATH.write_bytes(original_bytes)
        except OSError as exc:
            restoration_error = exc
    restored_bytes = POLICY_PATH.read_bytes() if restoration_error is None else b""
    restored_sha256 = sha256_bytes(restored_bytes) if restoration_error is None else "UNAVAILABLE"
    restoration_ok = (restoration_error is None
                      and restored_bytes == original_bytes
                      and restored_sha256 == original_sha256
                      and _validate_independent_package_binding() == "NONE")
    print(f"REAL_DISK_MUTATION_EVALUATE_GUARD = {'PASS' if evaluate_ok else 'FAIL'}")
    print(f"REAL_DISK_MUTATION_PROJECTION_GUARD = {'PASS' if projection_ok else 'FAIL'}")
    print(f"REAL_DISK_MUTATION_DIAGNOSTIC_GUARD = {'PASS' if diagnostic_ok else 'FAIL'}")
    print(f"REAL_DISK_RESTORATION = {'PASS' if restoration_ok else 'FAIL'}")
    print(f"REAL_DISK_RESTORED_SHA256 = {restored_sha256}")
    print("API_CALLS = 0")
    print("NETWORK_REQUESTS = 0")
    return 0 if evaluate_ok and projection_ok and diagnostic_ok and restoration_ok else 1

def main(argv: list[str]) -> int:
    if argv == ["--offline-conformance"]:
        return run_offline_conformance()
    if argv == ["--projection-check"]:
        projection_check_guarded()
        print("FROZEN_INPUT_PROJECTION = PASS")
        print("MODEL_VISIBLE_PAYLOAD_EQUALITY = PASS")
        return 0
    if argv == ["--package-hash-check"]:
        result = _validate_independent_package_binding()
        print(f"PACKAGE_HASH_BINDING = {'PASS' if result == 'NONE' else 'FAIL'}")
        return 0 if result == "NONE" else 1
    if argv == ["--real-disk-mutation-guard-test"]:
        return _run_real_disk_mutation_guard_test()
    if argv == ["--future-formal-diagnostic"]:
        case = next(case for case in _load_cases() if case["input"].get("kind", "scorer") == "scorer")
        result = future_formal_diagnostic_guarded(case["input"]["response"], case["input"]["question_id"])
        printable = {"gate_result": result["gate_result"], "record": result["record"], "builder": result["builder"].__name__, "evaluator": result["evaluator"].__name__}
        print(canonical_json(printable))
        return 0
    authorization = validate_execution_authorization_formal(*argv)
    print("FAILED_CLOSED")
    print(f"SAFE_REASON_CODE = {authorization}")
    print("API_CALLS = 0")
    print("NETWORK_REQUESTS = 0")
    print("FORMAL_COMPARISON_CALLS = 0")
    return 2

if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
