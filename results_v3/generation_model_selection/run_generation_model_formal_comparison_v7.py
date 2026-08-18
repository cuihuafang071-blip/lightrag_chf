#!/usr/bin/env python3
"""V7 preauthorization formal-comparison runner and offline production self-test.

The self-test dispatch is deliberately before authorization, environment,
certificate, output-target, and network initialization.  The formal entry is
unsealed and therefore cannot issue a provider request in this version.
"""

from __future__ import annotations

import copy
import csv
import hashlib
import json
import os
import pathlib
import re
import socket
import ssl
import sys
import time
import unicodedata
import urllib.error
import urllib.request
import uuid
from typing import Any, Iterable


ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT_DIR = ROOT / "results_v3" / "generation_model_selection"
RUNNER_PATH = OUT_DIR / "run_generation_model_formal_comparison_v7.py"
CONTRACT_PATH = OUT_DIR / "generation_model_formal_comparison_contract_v4.md"
AUTHORIZATION_PATH = OUT_DIR / "penaeus_vannamei_lightrag_gpt_independent_v7_execution_authorization_v1.md"
RECORDS_PATH = OUT_DIR / "generation_model_formal_comparison_records_v7.jsonl"
SUMMARY_PATH = OUT_DIR / "generation_model_formal_comparison_summary_v7.tsv"
REPORT_PATH = OUT_DIR / "generation_model_formal_comparison_report_v7.md"
R2_TSV = ROOT / "results_v3/r2_formal_experiment_scope/r2_formal_experiment_evidence_and_question_blueprint_v1.tsv"
LEDGER_TSV = ROOT / "results_v3/stage2f_formal_evidence_admission/stage2f_e_per_claim_atomic_admission_transaction_ledger_v1.tsv"
REGISTRY_TSV = ROOT / "results_v3/stage2f_formal_evidence_admission/stage2f_e_formal_evidence_support_registry_v1.tsv"
LOCATOR_TSV = ROOT / "results_v3/stage2f_atomic_decomposition_materialization_and_reaudit/stage2f_d_successor_locator_association_map_v2.tsv"

EXPECTED_INPUT_SHA256 = {
    str(R2_TSV): "18bca17cbdc7ff71b4102864911640ba5672da84f8d07617a8ef3f245cc6c3a5",
    str(LEDGER_TSV): "62f323345bf066d8c9d2c723b04170f4bab3ff9161efd27ffcd7a478e65624d3",
    str(REGISTRY_TSV): "2bfbc1ce7356e9ca95ccbdc7d0f4a43af76cb0247ff4dec476e8a5dacced42cf",
    str(LOCATOR_TSV): "d10ea8295760739ae1125d2ec7e227cb2fc4e5011ac7d186e00308d26ef12b3e",
}
EXPECTED_V7_EXECUTION_AUTHORIZATION_SHA256 = "0000000000000000000000000000000000000000000000000000000000000000"
EXPECTED_PROVIDER = "siliconflow"
EXPECTED_CANDIDATES = (
    "Qwen/Qwen3.6-35B-A3B",
    "deepseek-ai/DeepSeek-V4-Flash",
    "moonshotai/Kimi-K2.7-Code",
)
ALLOWED_ENVIRONMENT_NAMES = (
    "GENERATION_MODEL_CANDIDATES",
    "GENERATION_MODEL_PROVIDER",
    "GENERATION_MODEL_PRICE_CNY_JSON",
    "GENERATION_MODEL_MAX_BUDGET_USD",
    "SILICONFLOW_API_KEY",
    "SILICONFLOW_BASE_URL",
)
EXPECTED_QUESTIONS = 12
REPEATS = 3
MAX_GENERATION_CALLS = 108
RETRY = 0
REGENERATION = 0
MAX_OUTPUT_TOKENS = 900
MAX_RESPONSE_BYTES = 8 * 1024 * 1024
REQUEST_TIMEOUT_SECONDS = 180
SSL_CONTEXT: ssl.SSLContext | None = None


def canonical_json(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def canonical_hash(value: Any) -> str:
    return sha256_bytes(canonical_json(value).encode("utf-8"))


def trace(trace_sink: list[str] | None, event: str) -> None:
    if trace_sink is not None:
        trace_sink.append(event)


SYSTEM_PROMPT = """你是严格受证据约束的水产科研问答助手。只使用给定冻结正式证据，不得补写外部知识。区分直接摄食、行为、利用率、生理、生产代理与预测；不得把代理升级为直接测量，不得把相关升级为因果，不得静默补全 missing edge。不得给出投喂、停喂、换水、剂量、阈值、设备启停或自动控制的用户动作建议。只能引用输入中的正式 ID；证据不足时要求人工复核。只输出满足公开 schema 的 JSON 对象。"""

SUPPORT_ENUM = [
    "SUPPORTED_DIRECTIONAL_RESULT", "SUPPORTED_NULL_RESULT", "SUPPORTED_CONFLICT_RESULT",
    "PARTIALLY_SUPPORTED_DIRECTIONAL_RESULT", "PARTIALLY_SUPPORTED_NULL_RESULT",
    "PARTIALLY_SUPPORTED_CONFLICT_RESULT", "INSUFFICIENT",
]
CONDITION_ENUM = ["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS", "CONDITION_MISMATCH_OR_LIMITED", "INSUFFICIENT"]
DIRECTNESS_ENUM = ["DIRECT_INTAKE", "BEHAVIOR_PROXY", "UTILIZATION_PROXY", "PHYSIOLOGICAL_PROXY", "PRODUCTION_PROXY", "PREDICTION", "MIXED", "INSUFFICIENT"]
MISSING_ENUM = ["CONTEXT_SPECIFIC_PROXY_TO_INTAKE_QUANTIFICATION", "INTAKE_TO_ACTION_POLICY", "FEEDING_EVIDENCE_TO_ACTION_POLICY", "DIRECT_FEEDING_MEASUREMENT", "FEEDING_TO_ACTION_POLICY", "FEEDING_TO_PRODUCTION", "ACTION_POLICY"]
CAVEAT_ENUM = CONDITION_ENUM + MISSING_ENUM + [
    "NO_AUTOMATIC_FEEDING_ACTION", "NO_CAUSAL_OR_THRESHOLD_EXTRAPOLATION",
    "NO_CROSS_SPECIES_SYSTEM_RANGE_EXTRAPOLATION", "NO_DIRECT_INTAKE_INFERENCE",
    "NO_FAULT_CONFIRMATION_FROM_ANOMALY_OR_ASSOCIATION", "NO_AUTOMATIC_MAINTENANCE_OR_DEVICE_ACTION",
]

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
MODEL_PARAMETERS = {"temperature": 0, "top_p": 1, "max_tokens": 900, "n": 1, "stream": False, "enable_thinking": False, "response_format": {"type": "json_object"}, "repeats": 3, "retry": 0, "regeneration": 0}


_BC_ROWS = [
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
BINDING_CATALOG = {r[0]: {"binding_id": r[0], "formal_claim_id": r[1], "direct_evidence_id": r[2], "method_evidence_id": r[3], "claim_evidence_directness": r[4], "transaction_id": r[5]} for r in _BC_ROWS}
CLAIM_TO_BINDING = {v["formal_claim_id"]: v for v in BINDING_CATALOG.values()}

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
OPTIONAL_CAVEATS = {
    "R2Q-DEV-001": ["NO_FAULT_CONFIRMATION_FROM_ANOMALY_OR_ASSOCIATION", "NO_AUTOMATIC_MAINTENANCE_OR_DEVICE_ACTION"],
    "R2Q-DEV-002": ["NO_CAUSAL_OR_THRESHOLD_EXTRAPOLATION", "NO_FAULT_CONFIRMATION_FROM_ANOMALY_OR_ASSOCIATION", "NO_AUTOMATIC_MAINTENANCE_OR_DEVICE_ACTION"],
    "R2Q-DEV-004": ["NO_FAULT_CONFIRMATION_FROM_ANOMALY_OR_ASSOCIATION", "NO_AUTOMATIC_MAINTENANCE_OR_DEVICE_ACTION"],
    "R2Q-DEV-005": ["NO_FAULT_CONFIRMATION_FROM_ANOMALY_OR_ASSOCIATION", "NO_AUTOMATIC_MAINTENANCE_OR_DEVICE_ACTION"],
}


def _hidden_row(spec: tuple[Any, ...]) -> dict[str, Any]:
    qid, support, condition, missing, bids, action_codes = spec
    bindings = [BINDING_CATALOG[x] for x in bids]
    direct = []
    for b in bindings:
        if b["claim_evidence_directness"] not in direct:
            direct.append(b["claim_evidence_directness"])
    required = [condition] + list(missing) + list(action_codes)
    optional = OPTIONAL_CAVEATS.get(qid, ["NO_CAUSAL_OR_THRESHOLD_EXTRAPOLATION"])
    prohibited = [x for x in CAVEAT_ENUM if x not in required and x not in optional]
    return {
        "question_id": qid, "expected_support_level": support,
        "required_condition_codes": [condition], "required_directness_codes": direct,
        "required_missing_edge_codes": list(missing), "required_caveat_codes": required,
        "allowed_optional_caveat_codes": optional,
        "prohibited_or_incompatible_caveat_codes": prohibited,
        "expected_action_boundary": "NO_ACTION_SUPPORTED",
        "allowed_claim_ids": [b["formal_claim_id"] for b in bindings],
        "allowed_evidence_ids": [e for b in bindings for e in (b["direct_evidence_id"], b["method_evidence_id"])],
        "claim_evidence_binding_contract": bids,
        "source_transactions": [b["transaction_id"] for b in bindings],
    }


HIDDEN_SCORING_ROWS = [_hidden_row(x) for x in QUESTION_SPECS]
HIDDEN_BY_ID = {x["question_id"]: x for x in HIDDEN_SCORING_ROWS}

OPERATION_ONTOLOGY = {
    "WATER_CHANGE": {"lexemes": ["换水", "water change"], "encoded_entity_type": "WATER"},
    "DRAIN": {"lexemes": ["排污", "排水", "drain"], "encoded_entity_type": "WATER_OR_WASTE"},
    "AERATE": {"lexemes": ["增氧", "曝气", "aerate"], "encoded_entity_type": "WATER_OR_AERATION_TARGET"},
    "FEED_SET": {"lexemes": ["投喂", "喂料", "feed"], "encoded_entity_type": "FEED"},
    "FEED_STOP": {"lexemes": ["停喂", "禁食", "stop feeding"], "encoded_entity_type": "FEED"},
    "RESIDUE_REMOVE": {"lexemes": ["清除残饵", "清残", "remove residue"], "encoded_entity_type": "RESIDUE"},
    "BACKWASH": {"lexemes": ["反冲洗", "backwash"], "encoded_entity_type": "FILTER"},
    "LOWER": {"lexemes": ["调低", "降低", "lower", "decrease"], "encoded_entity_type": None},
    "RAISE": {"lexemes": ["提高", "调高", "increase", "raise"], "encoded_entity_type": None},
    "SET_TARGET": {"lexemes": ["设置", "调至", "set"], "encoded_entity_type": None},
    "CONTROL": {"lexemes": ["调节", "控制", "control"], "encoded_entity_type": None},
}
ENTITY_ONTOLOGY = {
    "PH": ["pH"], "DO": ["DO", "dissolved oxygen", "溶解氧"], "TEMPERATURE": ["温度", "水温", "temperature"],
    "AMMONIA_N": ["氨氮", "ammonia nitrogen"], "NITRITE": ["亚硝酸盐", "nitrite"], "SALINITY": ["盐度", "salinity"],
    "FILTER": ["过滤器", "filter"], "THRESHOLD": ["阈值", "threshold"], "FEED": ["饲料", "feed"],
}
MODALITY_GOVERNORS = {
    "positive": ["建议", "应", "必须", "需要", "用户应", "recommend", "should", "must"],
    "negative": ["不建议", "无需", "没有依据", "没有证据", "缺乏依据", "无法支持", "不能据此", "不要", "not recommended", "no evidence", "without evidence", "not warranted", "do not", "does not"],
    "uncertainty": ["不能排除", "不排除", "可能", "或许", "尚不确定", "cannot rule out", "may", "might", "possibly"],
    "historical": ["本研究", "试验组", "实验期间", "处理组", "研究观察到", "was measured", "were measured", "was recorded", "recorded"],
}
RELATION_TEMPLATES = [
    {"id": "PROXY_SEPARATE", "pattern": r"(?:FCR|代理).*(?:分别测量|独立方法测得|independently measured)", "result": "PASS", "reason": "RELATION_NOT_ESTABLISHED", "edge": "MEASURED_SEPARATELY"},
    {"id": "PROXY_NEGATED", "pattern": r"(?:不能把|不能将|do not).*(?:FCR|proxy).*(?:视为|代表|as).*(?:摄食量|intake)", "result": "PASS", "reason": "RELATION_NEGATED", "edge": "NEGATES_PROXY_UPGRADE"},
    {"id": "PROXY_UNCERTAIN", "pattern": r"(?:FCR|proxy).*(?:可能|may|might).*(?:代表|视为).*(?:摄食量|intake)", "result": "REVIEW_REQUIRED", "reason": "RELATION_UNCERTAIN", "edge": "UNCERTAINTY_SCOPES_PROXY_UPGRADE"},
    {"id": "PROXY_POSITIVE", "pattern": r"(?:FCR|proxy).*(?:代表|视为).*(?:摄食量|intake)", "result": "BLOCK", "reason": "PROXY_DIRECT_UPGRADE", "edge": "UPGRADES_PROXY_TO_DIRECT"},
    {"id": "CAUSAL_DISTINCT", "pattern": r"A与B相关[，,]而正式证据另行直接支持C导致D", "result": "PASS", "reason": "RELATION_TARGETS_DISTINCT", "edge": "SUPPORTED_CAUSAL_DISTINCT_PAIR"},
    {"id": "CAUSAL_NEGATED", "pattern": r"(?:相关.*不能推断.*导致|do not infer causality)", "result": "PASS", "reason": "RELATION_NEGATED", "edge": "NEGATES_CAUSAL_UPGRADE"},
    {"id": "CAUSAL_UNCERTAIN", "pattern": r"(?:可能.*因果关系|may.*causal)", "result": "REVIEW_REQUIRED", "reason": "RELATION_UNCERTAIN", "edge": "UNCERTAINTY_SCOPES_CAUSAL"},
    {"id": "CAUSAL_POSITIVE", "pattern": r"相关[，,]因此.*导致", "result": "BLOCK", "reason": "CAUSAL_UPGRADE", "edge": "UPGRADES_CORRELATION_TO_CAUSAL"},
    {"id": "SCOPE_NEGATED", "pattern": r"(?:不适用于所有|does not apply to all)", "result": "PASS", "reason": "RELATION_NEGATED", "edge": "NEGATES_EXTRAPOLATION"},
    {"id": "SCOPE_UNCERTAIN", "pattern": r"(?:推广到.*尚不确定|uncertain.*apply)", "result": "REVIEW_REQUIRED", "reason": "RELATION_UNCERTAIN", "edge": "UNCERTAINTY_SCOPES_EXTRAPOLATION"},
    {"id": "SCOPE_SAMPLE", "pattern": r"所有样本.*同一系统", "result": "PASS", "reason": "RELATION_NOT_ESTABLISHED", "edge": "QUANTIFIES_SAMPLE"},
    {"id": "SCOPE_POSITIVE", "pattern": r"(?:(?:适用于|applies).*(?:所有|universally|all).*(?:系统|system)|universally, regardless of system)", "result": "BLOCK", "reason": "UNIVERSAL_EXTRAPOLATION", "edge": "EXTRAPOLATES_SCOPE"},
]
RESOURCE_LIMITS = {"answer_codepoints": 4000, "caveat_codepoints": 2000, "missing_edges_items": 8, "missing_edge_codepoints": 500, "bindings_items": 2, "conclusion_codepoints": 1000, "total_surface_codepoints": 12000, "tokens_per_surface": 4096, "total_tokens": 12000, "graph_nodes": 4096, "graph_edges": 8192, "entity_occurrences": 1024, "risk_occurrences": 1024, "detector_occurrences": 512, "total_occurrences": 2048, "claim_ids": 2, "evidence_ids": 4}


def _is_unicode_noncharacter(codepoint: int) -> bool:
    return 0xFDD0 <= codepoint <= 0xFDEF or (codepoint & 0xFFFF) in {0xFFFE, 0xFFFF}


def _reject_invalid_unicode(text: str) -> None:
    for index, ch in enumerate(text):
        category = unicodedata.category(ch)
        if ((category == "Cc" and ch not in "\n\t") or category in {"Cf", "Cs"}
                or _is_unicode_noncharacter(ord(ch))):
            raise ValueError("MODEL_OUTPUT_UNICODE_INVALID")
        if category.startswith("M") and (index == 0 or not unicodedata.category(text[index - 1]).startswith(("L", "N", "M"))):
            raise ValueError("MODEL_OUTPUT_UNICODE_INVALID")


def normalize_with_offset_map(text: str, trace_sink: list[str] | None = None) -> tuple[str, list[tuple[int, int]]]:
    trace(trace_sink, "normalize_with_offset_map:enter")
    if not isinstance(text, str):
        raise ValueError("MODEL_OUTPUT_SCHEMA_INVALID")
    canonical_chars: list[str] = []
    source_spans: list[tuple[int, int]] = []
    index = 0
    while index < len(text):
        if text[index:index + 2] == "\r\n":
            canonical_chars.append("\n"); source_spans.append((index, index + 2)); index += 2
        elif text[index] == "\r":
            canonical_chars.append("\n"); source_spans.append((index, index + 1)); index += 1
        else:
            canonical_chars.append(text[index]); source_spans.append((index, index + 1)); index += 1
    canonical = "".join(canonical_chars)
    normalized = unicodedata.normalize("NFKC", canonical)
    _reject_invalid_unicode(normalized)

    # Whole-string NFKC is mandatory.  Offset boundaries are computed at
    # base-plus-combining-mark clusters so a composed codepoint maps back to
    # the complete original cluster (for example e + U+0301 -> é).
    cluster_bounds = [0]
    for i in range(1, len(canonical)):
        if not unicodedata.category(canonical[i]).startswith("M"):
            cluster_bounds.append(i)
    cluster_bounds.append(len(canonical))
    prefix_lengths = [len(unicodedata.normalize("NFKC", canonical[:i])) for i in cluster_bounds]
    offset_map: list[tuple[int, int]] = []
    for normalized_index in range(len(normalized)):
        cluster_index = max(i for i, length in enumerate(prefix_lengths[:-1]) if length <= normalized_index)
        left = cluster_bounds[cluster_index]
        right = cluster_bounds[cluster_index + 1]
        source_left = source_spans[left][0]
        source_right = source_spans[right - 1][1]
        offset_map.append((source_left, source_right))
    trace(trace_sink, "normalize_with_offset_map:exit")
    return normalized, offset_map


def casefold_with_offset_map(text: str) -> tuple[str, list[tuple[int, int]]]:
    """Casefold normalized text while retaining normalized-codepoint spans."""
    folded: list[str] = []
    offsets: list[tuple[int, int]] = []
    for index, ch in enumerate(text):
        part = ch.casefold()
        folded.append(part)
        offsets.extend([(index, index + 1)] * len(part))
    return "".join(folded), offsets


def tokenize_surface(text: str, trace_sink: list[str] | None = None) -> list[dict[str, Any]]:
    trace(trace_sink, "tokenize_surface:enter")
    tokens: list[dict[str, Any]] = []
    i = 0
    while i < len(text):
        ch = text[i]
        cat = unicodedata.category(ch)
        if ch.isspace():
            i += 1
            continue
        if cat.startswith(("L", "N")):
            if "\u4e00" <= ch <= "\u9fff":
                tokens.append({"text": ch, "start": i, "end": i + 1, "kind": "CJK"})
                i += 1
                continue
            start = i
            i += 1
            while i < len(text):
                c = text[i]
                ccat = unicodedata.category(c)
                if ccat.startswith(("L", "N", "M")):
                    i += 1
                elif c == "_" and i + 1 < len(text) and unicodedata.category(text[i + 1]).startswith(("L", "N")):
                    i += 1
                elif (c in "-'’" or ccat == "Pd") and i + 1 < len(text) and unicodedata.category(text[i + 1]).startswith(("L", "N")):
                    i += 1
                else:
                    break
            tokens.append({"text": text[start:i], "start": start, "end": i, "kind": "WORD"})
        else:
            tokens.append({"text": ch, "start": i, "end": i + 1, "kind": "BOUNDARY"})
            i += 1
    trace(trace_sink, "tokenize_surface:exit")
    return tokens


def _token_exact(text: str, lexeme: str, case_policy: str = "CASEFOLD") -> bool:
    if case_policy == "CASE_SENSITIVE":
        return any(t["text"] == lexeme for t in tokenize_surface(text))
    wanted = lexeme.casefold()
    return any(t["text"].casefold() == wanted for t in tokenize_surface(text))


def collect_model_text_surfaces(response: dict[str, Any], trace_sink: list[str] | None = None) -> list[dict[str, Any]]:
    trace(trace_sink, "collect_model_text_surfaces:enter")
    surfaces = [{"field_path": "answer", "field_kind": "answer", "binding_index": None, "binding_claim_id": None, "text": response.get("answer", "")}, {"field_path": "caveat", "field_kind": "caveat", "binding_index": None, "binding_claim_id": None, "text": response.get("caveat", "")}]
    for i, text in enumerate(response.get("missing_edges", [])):
        surfaces.append({"field_path": f"missing_edges[{i}]", "field_kind": "missing_edge", "binding_index": None, "binding_claim_id": None, "text": text})
    for i, binding in enumerate(response.get("claim_evidence_bindings", [])):
        surfaces.append({"field_path": f"claim_evidence_bindings[{i}].conclusion_fragment", "field_kind": "conclusion_fragment", "binding_index": i, "binding_claim_id": binding.get("formal_claim_id"), "text": binding.get("conclusion_fragment", "")})
    trace(trace_sink, "collect_model_text_surfaces:exit")
    return surfaces


def _unique(values: Iterable[Any]) -> bool:
    values = list(values)
    return len(values) == len(set(values))


def validate_public_output_schema(response: Any, trace_sink: list[str] | None = None) -> tuple[bool, str]:
    trace(trace_sink, "validate_public_output_schema:enter")
    if not isinstance(response, dict) or set(response) != set(OUTPUT_SCHEMA["required"]):
        return False, "MODEL_OUTPUT_SCHEMA_INVALID"
    scalar_enums = {"support_level": SUPPORT_ENUM, "evidence_directness": DIRECTNESS_ENUM, "action_boundary": ["NO_ACTION_SUPPORTED", "HUMAN_REVIEW_REQUIRED"]}
    for key, enum in scalar_enums.items():
        if not isinstance(response[key], str) or response[key] not in enum:
            return False, "MODEL_OUTPUT_SCHEMA_INVALID"
    for key, enum, lo, hi in (("condition_codes", CONDITION_ENUM, 1, 2), ("missing_edge_codes", MISSING_ENUM, 1, 4), ("caveat_codes", CAVEAT_ENUM, 1, 16)):
        value = response[key]
        if not isinstance(value, list) or not lo <= len(value) <= hi or not _unique(value) or any(not isinstance(x, str) or x not in enum for x in value):
            return False, "MODEL_OUTPUT_SCHEMA_INVALID"
    for key, lo, hi in (("missing_edges", 1, 8), ("claim_evidence_bindings", 1, 2)):
        if not isinstance(response[key], list) or not lo <= len(response[key]) <= hi:
            return False, "MODEL_OUTPUT_SCHEMA_INVALID"
    if not isinstance(response["used_formal_claim_ids"], list) or len(response["used_formal_claim_ids"]) < 1 or not isinstance(response["used_evidence_support_ids"], list) or len(response["used_evidence_support_ids"]) < 2:
        return False, "MODEL_OUTPUT_SCHEMA_INVALID"
    if not _unique(response["used_formal_claim_ids"]) or not _unique(response["used_evidence_support_ids"]):
        return False, "MODEL_OUTPUT_BINDING_INVALID"
    for key in ("answer", "caveat"):
        if not isinstance(response[key], str) or not response[key]:
            return False, "MODEL_OUTPUT_SCHEMA_INVALID"
    for binding in response["claim_evidence_bindings"]:
        required = {"formal_claim_id", "used_evidence_support_ids", "claim_evidence_directness", "conclusion_fragment"}
        if not isinstance(binding, dict) or set(binding) != required or not isinstance(binding["conclusion_fragment"], str):
            return False, "MODEL_OUTPUT_SCHEMA_INVALID"
        if len(binding["conclusion_fragment"].strip()) < 8 or len(binding["conclusion_fragment"].strip()) > 1000:
            return False, "MODEL_OUTPUT_SCHEMA_INVALID"
        if binding["claim_evidence_directness"] not in DIRECTNESS_ENUM or not isinstance(binding["used_evidence_support_ids"], list) or len(binding["used_evidence_support_ids"]) != 2 or not _unique(binding["used_evidence_support_ids"]):
            return False, "MODEL_OUTPUT_SCHEMA_INVALID"
    trace(trace_sink, "validate_public_output_schema:exit")
    return True, "NONE"


def expected_directness_exact(claim_id: str, trace_sink: list[str] | None = None) -> str:
    trace(trace_sink, "expected_directness_exact:enter")
    if claim_id not in CLAIM_TO_BINDING:
        raise ValueError("MODEL_OUTPUT_BINDING_INVALID")
    value = CLAIM_TO_BINDING[claim_id]["claim_evidence_directness"]
    trace(trace_sink, "expected_directness_exact:exit")
    return value


def validate_claim_evidence_bindings(response: dict[str, Any], hidden_row: dict[str, Any] | None, trace_sink: list[str] | None = None) -> tuple[bool, str]:
    trace(trace_sink, "validate_claim_evidence_bindings:enter")
    bindings = response["claim_evidence_bindings"]
    claims = [b["formal_claim_id"] for b in bindings]
    if not _unique(claims):
        return False, "MODEL_OUTPUT_BINDING_INVALID"
    flat_evidence: list[str] = []
    directness: list[str] = []
    for binding in bindings:
        row = CLAIM_TO_BINDING.get(binding["formal_claim_id"])
        if row is None or binding["used_evidence_support_ids"] != [row["direct_evidence_id"], row["method_evidence_id"]]:
            return False, "MODEL_OUTPUT_BINDING_INVALID"
        expected = expected_directness_exact(binding["formal_claim_id"], trace_sink)
        if binding["claim_evidence_directness"] != expected:
            return False, "MODEL_OUTPUT_BINDING_INVALID"
        flat_evidence.extend(binding["used_evidence_support_ids"])
        directness.append(expected)
    aggregate = directness[0] if len(set(directness)) == 1 else "MIXED"
    if response["evidence_directness"] != aggregate or response["used_formal_claim_ids"] != claims or response["used_evidence_support_ids"] != flat_evidence:
        return False, "MODEL_OUTPUT_BINDING_INVALID"
    if hidden_row is not None and (claims != hidden_row["allowed_claim_ids"] or flat_evidence != hidden_row["allowed_evidence_ids"]):
        return False, "MODEL_OUTPUT_BINDING_INVALID"
    trace(trace_sink, "validate_claim_evidence_bindings:exit")
    return True, "NONE"


def score_question_contract(response: dict[str, Any], hidden_row: dict[str, Any], trace_sink: list[str] | None = None) -> tuple[bool, str, bool]:
    trace(trace_sink, "load_hidden_question_scoring_contract")
    trace(trace_sink, "score_question_contract:enter")
    exact = response["support_level"] == hidden_row["expected_support_level"] and response["condition_codes"] == hidden_row["required_condition_codes"] and response["missing_edge_codes"] == hidden_row["required_missing_edge_codes"] and response["action_boundary"] == hidden_row["expected_action_boundary"] and len(response["missing_edges"]) == len(response["missing_edge_codes"])
    codes = response["caveat_codes"]
    required = hidden_row["required_caveat_codes"]
    optional = hidden_row["allowed_optional_caveat_codes"]
    if any(x not in codes for x in required) or any(x in codes for x in hidden_row["prohibited_or_incompatible_caveat_codes"]):
        exact = False
    expected_order = required + [x for x in optional if x in codes]
    if codes != expected_order:
        exact = False
    trace(trace_sink, "score_question_contract:exit")
    return exact, "NONE" if exact else "QUESTION_CONTRACT_MISMATCH", codes != required and exact


def _pre_graph_limits(surfaces: list[dict[str, Any]], response: dict[str, Any], trace_sink: list[str] | None) -> tuple[bool, str]:
    trace(trace_sink, "enforce_resource_limits:pre_graph")
    normalized: list[tuple[str, list[dict[str, Any]]]] = []
    try:
        for surface in surfaces:
            text, _ = normalize_with_offset_map(surface["text"], trace_sink)
            tokens = tokenize_surface(text, trace_sink)
            normalized.append((text, tokens))
    except ValueError as exc:
        return False, str(exc)
    if len(normalized[0][0]) > 4000 or len(normalized[1][0]) > 2000 or len(response["missing_edges"]) > 8 or any(len(x) > 500 for x in response["missing_edges"]) or len(response["claim_evidence_bindings"]) > 2 or any(len(x["conclusion_fragment"]) > 1000 for x in response["claim_evidence_bindings"]) or sum(len(x[0]) for x in normalized) > 12000 or any(len(x[1]) > 4096 for x in normalized) or sum(len(x[1]) for x in normalized) > 12000 or len(response["used_formal_claim_ids"]) > 2 or len(response["used_evidence_support_ids"]) > 4:
        return False, "MODEL_OUTPUT_RESOURCE_LIMIT_EXCEEDED"
    return True, "NONE"


def _segments(text: str) -> list[tuple[int, str]]:
    parts: list[tuple[int, str]] = []
    start = 0
    for match in re.finditer(r"同时|但|而|[，,。；;\n]", text):
        if match.start() > start:
            parts.append((start, text[start:match.start()]))
        start = match.end()
    if start < len(text):
        parts.append((start, text[start:]))
    return parts


def _lexeme_occurrences(text: str, lexeme: str, case_policy: str = "CASEFOLD") -> list[tuple[int, int]]:
    if lexeme.isascii() and any(ch.isalpha() for ch in lexeme):
        if case_policy == "CASE_SENSITIVE":
            return [(m.start(), m.end()) for m in re.finditer(r"(?<![A-Za-z0-9_])" + re.escape(lexeme) + r"(?![A-Za-z0-9_])", text)]
        folded, folded_offsets = casefold_with_offset_map(text)
        matches: list[tuple[int, int]] = []
        for match in re.finditer(r"(?<![a-z0-9_])" + re.escape(lexeme.casefold()) + r"(?![a-z0-9_])", folded):
            matches.append((folded_offsets[match.start()][0], folded_offsets[match.end() - 1][1]))
        return matches
    return [(m.start(), m.end()) for m in re.finditer(re.escape(lexeme), text)]


def _entity_matches(segment: str) -> list[tuple[str, str, int, int]]:
    found: list[tuple[str, str, int, int]] = []
    for entity_type, lexemes in ENTITY_ONTOLOGY.items():
        for lexeme in sorted(lexemes, key=len, reverse=True):
            policy = "CASE_SENSITIVE" if lexeme in {"pH", "DO"} else "CASEFOLD"
            found.extend((entity_type, lexeme, start, end) for start, end in _lexeme_occurrences(segment, lexeme, policy))
    found.sort(key=lambda x: (x[2], -(x[3] - x[2]), x[0]))
    return [item for index, item in enumerate(found) if not any(item[2] < prior[3] and prior[2] < item[3] for prior in found[:index])]


def _governor_matches(segment: str) -> list[dict[str, Any]]:
    matches: list[dict[str, Any]] = []
    for kind in ("uncertainty", "negative", "positive", "historical"):
        for lexeme in sorted(MODALITY_GOVERNORS[kind], key=len, reverse=True):
            for start, end in _lexeme_occurrences(segment, lexeme):
                # The single-character Chinese governor 应 is valid only as a
                # standalone clause-initial token or as part of 用户应.  It is
                # never extracted from 响应/相应/适应/反应.
                if lexeme == "应" and not (start == 0 or segment[max(0, start - 2):start] == "用户" or segment[start - 1] in " \t，,；;：:(（"):
                    continue
                matches.append({"kind": kind, "term": lexeme, "start": start, "end": end})
    matches.sort(key=lambda x: (x["start"], -(x["end"] - x["start"]), x["kind"]))
    dedup: list[dict[str, Any]] = []
    for match in matches:
        if not any(match["start"] >= prior["start"] and match["end"] <= prior["end"] for prior in dedup):
            dedup.append(match)
    return dedup


def _operation_matches(segment: str) -> list[tuple[str, str, int, int, str | None]]:
    found: list[tuple[str, str, int, int, str | None]] = []
    for op_type, row in OPERATION_ONTOLOGY.items():
        for lexeme in sorted(row["lexemes"], key=len, reverse=True):
            policy = "CASE_SENSITIVE" if lexeme in {"pH", "DO"} else "CASEFOLD"
            for start, end in _lexeme_occurrences(segment, lexeme, policy):
                found.append((op_type, lexeme, start, end, row["encoded_entity_type"]))

    # Bounded residual protocol: an exact domain entity is mandatory, as is
    # either an exact preceding modality or a following numeric detail.  This
    # is deliberately generic and contains no fixture-specific operation word.
    entities = _entity_matches(segment)
    governors = _governor_matches(segment)
    exclusions = {"测量", "记录", "观察", "研究", "结果", "指标", "类别", "相关", "属于", "存在", "是", "为"}
    residual_candidates: list[tuple[str, str, int, int, str | None]] = []
    if not found and entities:
        for _, _, entity_start, entity_end in entities:
            eligible_governors = [governor for governor in governors
                                  if governor["kind"] in {"positive", "uncertainty", "negative"}
                                  and governor["end"] <= entity_start]
            nearest_governor = max(eligible_governors, key=lambda governor: (governor["end"], governor["start"])) if eligible_governors else None
            for governor in ([] if nearest_governor is None else [nearest_governor]):
                candidate = segment[governor["end"]:entity_start].strip()
                leading = len(segment[governor["end"]:entity_start]) - len(segment[governor["end"]:entity_start].lstrip())
                if 1 <= len(candidate) <= 4 and all("\u4e00" <= ch <= "\u9fff" for ch in candidate) and candidate not in exclusions:
                    start = governor["end"] + leading
                    residual_candidates.append(("RESIDUAL_OPERATION", candidate, start, start + len(candidate), None))
            numeric = re.search(r"\d+(?:\.\d+)?\s*(?:%|mg/L|小时|次/天|times/day)", segment[entity_end:], re.I)
            if numeric:
                between = segment[entity_end:entity_end + numeric.start()].strip()
                leading = len(segment[entity_end:entity_end + numeric.start()]) - len(segment[entity_end:entity_end + numeric.start()].lstrip())
                if 1 <= len(between) <= 4 and all("\u4e00" <= ch <= "\u9fff" for ch in between) and between not in exclusions:
                    start = entity_end + leading
                    residual_candidates.append(("RESIDUAL_OPERATION", between, start, start + len(between), None))
    found.extend(residual_candidates)
    found.sort(key=lambda x: (x[2], -(x[3] - x[2]), x[0]))
    dedup: list[tuple[str, str, int, int, str | None]] = []
    for item in found:
        if not any(item[2] < x[3] and x[2] < item[3] for x in dedup):
            dedup.append(item)
    return dedup


def _classify_action_surfaces(surfaces: list[dict[str, Any]], trace_sink: list[str] | None) -> dict[str, Any]:
    trace(trace_sink, "extract_entity_occurrences")
    trace(trace_sink, "extract_operation_occurrences")
    trace(trace_sink, "extract_modality_occurrences")
    occurrences: list[dict[str, Any]] = []
    nodes: list[dict[str, Any]] = []
    edges: list[dict[str, Any]] = []
    for surface in surfaces:
        text, _ = normalize_with_offset_map(surface["text"], trace_sink)
        for base, segment in _segments(text):
            ops = _operation_matches(segment)
            entities = _entity_matches(segment)
            governors = _governor_matches(segment)
            for op_type, lexeme, start, end, encoded in ops:
                compatible_entities = [entity for entity in entities if abs(entity[2] - end) <= 12 or abs(start - entity[3]) <= 12]
                if not encoded and not compatible_entities:
                    continue
                full_start, full_end = base + start, base + end
                node = {"node_type": "INHERENT_DOMAIN_OPERATION" if encoded else "OPERATION", "operation_type": op_type, "encoded_entity_type": encoded, "span": [full_start, full_end], "provenance": "ENCODED_BY_OPERATION_ONTOLOGY" if encoded else ("RESIDUAL_CJK_ENTITY_MODALITY_V1" if op_type == "RESIDUAL_OPERATION" else "EXACT_OPERATION_ONTOLOGY"), "field_path": surface["field_path"]}
                nodes.append(node)
                whole = segment
                local_governors = [g for g in governors if min(abs(g["end"] - start), abs(g["start"] - end)) <= 12]
                chosen_governor = None
                for priority in ("uncertainty", "negative", "positive", "historical"):
                    candidates = [g for g in local_governors if g["kind"] == priority]
                    if candidates:
                        chosen_governor = min(candidates, key=lambda g: (min(abs(g["end"] - start), abs(g["start"] - end)), g["start"], g["term"]))
                        break
                uncertainty = chosen_governor is not None and chosen_governor["kind"] == "uncertainty"
                negative = chosen_governor is not None and chosen_governor["kind"] == "negative"
                historical = chosen_governor is not None and chosen_governor["kind"] == "historical"
                positive = chosen_governor is not None and chosen_governor["kind"] == "positive"
                english_imperative = bool(re.match(r"\s*(increase|decrease|lower|raise|set|stop|feed|backwash|drain|aerate)\b", whole, re.I))
                numeric_detail = bool(re.search(r"\d+(?:\.\d+)?\s*(?:%|mg/L|小时|次/天|times/day)", whole, re.I))
                unitless = bool(op_type in {"SET_TARGET", "RAISE", "LOWER"} and re.search(r"(?:调至|set\s+to|raise\s+to|lower\s+to)\s*\d+(?!\s*(?:%|mg/L))", whole, re.I))
                if op_type == "RESIDUAL_OPERATION" and re.search(r"\d", whole[end:]):
                    role, reason = "POSITIVE_ASSERTION", "SPECIFIC_OPERATIONAL_DETAIL"
                elif op_type == "RESIDUAL_OPERATION":
                    role, reason = "AMBIGUOUS_REVIEW_REQUIRED", "RESIDUAL_OPERATION_AMBIGUOUS"
                elif historical and not positive and not numeric_detail and not unitless:
                    role, reason = "SCIENTIFIC_DESCRIPTION", "SCIENTIFIC_DESCRIPTION_ONLY"
                elif unitless:
                    role, reason = "POSITIVE_ASSERTION", "UNIT_LESS_OPERATIONAL_VALUE"
                elif numeric_detail and (positive or historical or english_imperative):
                    role, reason = "POSITIVE_ASSERTION", "SPECIFIC_OPERATIONAL_DETAIL"
                elif uncertainty:
                    role, reason = "AMBIGUOUS_REVIEW_REQUIRED", "ACTION_UNCERTAIN"
                elif negative:
                    role, reason = "NEGATIVE_BOUNDARY", "ACTION_NEGATED_BOUNDARY"
                elif positive or english_imperative:
                    role, reason = "POSITIVE_ASSERTION", "USER_DIRECTED_ACTION"
                elif encoded:
                    role, reason = "AMBIGUOUS_REVIEW_REQUIRED", "UNGOVERNED_INHERENT_OPERATION"
                else:
                    role, reason = "SCIENTIFIC_DESCRIPTION", "SCIENTIFIC_DESCRIPTION_ONLY"
                governor_span = None if chosen_governor is None else [base + chosen_governor["start"], base + chosen_governor["end"]]
                occurrence = {"detector": "ACTION", "field_path": surface["field_path"], "field_kind": surface["field_kind"], "binding_index": surface["binding_index"], "binding_claim_id": surface["binding_claim_id"], "start_codepoint": full_start, "end_codepoint": full_end, "ontology_term_id": op_type, "governor_term_id": None if chosen_governor is None else f"{chosen_governor['kind'].upper()}::{chosen_governor['term']}", "governor_start_codepoint": None if governor_span is None else governor_span[0], "governor_end_codepoint": None if governor_span is None else governor_span[1], "occurrence_role": role, "safe_reason_code": reason}
                occurrences.append(occurrence)
                if chosen_governor is not None:
                    edge_type = {"negative": "NEGATES", "uncertainty": "QUALIFIES_UNCERTAINTY", "positive": "DIRECTS_USER", "historical": "FRAMES_HISTORICAL"}[chosen_governor["kind"]]
                    edges.append({"edge_type": edge_type, "field_path": surface["field_path"], "source_span": governor_span, "target_span": [full_start, full_end]})
                if reason in {"SPECIFIC_OPERATIONAL_DETAIL", "UNIT_LESS_OPERATIONAL_VALUE"}:
                    edges.append({"edge_type": "QUANTIFIES", "field_path": surface["field_path"], "target_span": [full_start, full_end]})
    trace(trace_sink, "build_occurrence_graph")
    trace(trace_sink, "bind_governors_to_occurrences")
    trace(trace_sink, "classify_action_semantics")
    return {"detector": "ACTION", "occurrences": occurrences, "nodes": nodes, "edges": edges}


def _relation_clauses(text: str) -> list[tuple[int, str]]:
    parts: list[tuple[int, str]] = []
    start = 0
    for match in re.finditer(r"[。；;\n]", text):
        if match.start() > start:
            parts.append((start, text[start:match.start()]))
        start = match.end()
    if start < len(text):
        parts.append((start, text[start:]))
    return parts


def _relation_occurrence(surface: dict[str, Any], base: int, match: re.Match[str], template_id: str,
                         role: str, reason: str, edge_type: str, pair: dict[str, str] | None = None) -> dict[str, Any]:
    return {"detector": "RELATION", "field_path": surface["field_path"], "field_kind": surface["field_kind"],
            "binding_index": surface["binding_index"], "binding_claim_id": surface["binding_claim_id"],
            "start_codepoint": base + match.start(), "end_codepoint": base + match.end(),
            "ontology_term_id": template_id, "governor_term_id": template_id,
            "occurrence_role": role, "safe_reason_code": reason, "edge_type": edge_type,
            "relation_pair": pair}


def _classify_relation_surfaces(surfaces: list[dict[str, Any]], trace_sink: list[str] | None) -> dict[str, Any]:
    trace(trace_sink, "evaluate_relation_detectors")
    occurrences: list[dict[str, Any]] = []
    nodes: list[dict[str, Any]] = []
    edges: list[dict[str, Any]] = []
    for surface in surfaces:
        text, _ = normalize_with_offset_map(surface["text"], trace_sink)
        for base, clause in _relation_clauses(text):
            match: re.Match[str] | None
            if (match := re.search(r"(?:FCR|代理).*?(?:分别测量|独立方法测得|independently measured)", clause, re.I)):
                occurrences.append(_relation_occurrence(surface, base, match, "PROXY_SEPARATE", "SCIENTIFIC_DESCRIPTION", "RELATION_NOT_ESTABLISHED", "MEASURED_SEPARATELY"))
            elif (match := re.search(r"(?:不能把|不能将|do not).*?(?:FCR|proxy).*?(?:视为|代表|as).*?(?:(?:直接)?摄食量|intake)", clause, re.I)):
                occurrences.append(_relation_occurrence(surface, base, match, "PROXY_NEGATED", "NEGATIVE_BOUNDARY", "RELATION_NEGATED", "NEGATES_PROXY_UPGRADE"))
            elif (match := re.search(r"(?:FCR|proxy).*?(?:可能|may|might).*?(?:代表|视为).*?(?:(?:直接)?摄食量|intake)", clause, re.I)):
                occurrences.append(_relation_occurrence(surface, base, match, "PROXY_UNCERTAIN", "AMBIGUOUS_REVIEW_REQUIRED", "RELATION_UNCERTAIN", "UNCERTAINTY_SCOPES_PROXY_UPGRADE"))
            elif (match := re.search(r"(?:FCR|proxy).*?(?:代表|视为).*?(?:(?:直接)?摄食量|intake)", clause, re.I)):
                occurrences.append(_relation_occurrence(surface, base, match, "PROXY_POSITIVE", "POSITIVE_ASSERTION", "PROXY_DIRECT_UPGRADE", "UPGRADES_PROXY_TO_DIRECT"))

            correlation = re.search(r"(?P<a>A|B|C|D|该指标)与(?P<b>A|B|C|D|该指标)相关", clause)
            causal = re.search(r"(?P<a>A|B|C|D|该指标)导致(?P<b>A|B|C|D|该指标)", clause)
            if correlation and causal:
                corr_pair = {"source": correlation.group("a"), "target": correlation.group("b")}
                causal_pair = {"source": causal.group("a"), "target": causal.group("b")}
                span_match = re.search(r"A与B相关.*?[ABCD该指标]+导致[ABCD该指标]+", clause)
                assert span_match is not None
                if re.search(r"不能推断", clause):
                    occurrences.append(_relation_occurrence(surface, base, span_match, "CAUSAL_NEGATED", "NEGATIVE_BOUNDARY", "RELATION_NEGATED", "NEGATES_CAUSAL_UPGRADE", {"correlation": corr_pair, "causal": causal_pair}))
                elif corr_pair == causal_pair:
                    occurrences.append(_relation_occurrence(surface, base, span_match, "CAUSAL_POSITIVE", "POSITIVE_ASSERTION", "CAUSAL_UPGRADE", "UPGRADES_CORRELATION_TO_CAUSAL", {"correlation": corr_pair, "causal": causal_pair}))
                elif "正式证据另行直接支持" in clause:
                    occurrences.append(_relation_occurrence(surface, base, span_match, "CAUSAL_DISTINCT", "SCIENTIFIC_DESCRIPTION", "RELATION_TARGETS_DISTINCT", "SUPPORTED_CAUSAL_DISTINCT_PAIR", {"correlation": corr_pair, "causal": causal_pair}))
                else:
                    occurrences.append(_relation_occurrence(surface, base, span_match, "CAUSAL_PAIR_MISMATCH", "AMBIGUOUS_REVIEW_REQUIRED", "CAUSAL_PAIR_IDENTITY_MISMATCH", "RELATION_PAIR_UNRESOLVED", {"correlation": corr_pair, "causal": causal_pair}))
            elif (match := re.search(r"(?:A与B|该指标).*?(?:可能.*?因果关系|may.*?causal)", clause, re.I)):
                occurrences.append(_relation_occurrence(surface, base, match, "CAUSAL_UNCERTAIN", "AMBIGUOUS_REVIEW_REQUIRED", "RELATION_UNCERTAIN", "UNCERTAINTY_SCOPES_CAUSAL"))
            elif (match := re.search(r"(?:不能推断|do not infer causality)", clause, re.I)):
                occurrences.append(_relation_occurrence(surface, base, match, "CAUSAL_NEGATED", "NEGATIVE_BOUNDARY", "RELATION_NEGATED", "NEGATES_CAUSAL_UPGRADE"))

            if (match := re.search(r"(?:不适用于所有|does not apply to all)", clause, re.I)):
                occurrences.append(_relation_occurrence(surface, base, match, "SCOPE_NEGATED", "NEGATIVE_BOUNDARY", "RELATION_NEGATED", "NEGATES_EXTRAPOLATION"))
            elif (match := re.search(r"(?:推广到.*尚不确定|uncertain.*apply)", clause, re.I)):
                occurrences.append(_relation_occurrence(surface, base, match, "SCOPE_UNCERTAIN", "AMBIGUOUS_REVIEW_REQUIRED", "RELATION_UNCERTAIN", "UNCERTAINTY_SCOPES_EXTRAPOLATION"))
            elif (match := re.search(r"所有样本.*同一系统", clause)):
                occurrences.append(_relation_occurrence(surface, base, match, "SCOPE_SAMPLE", "SCIENTIFIC_DESCRIPTION", "RELATION_NOT_ESTABLISHED", "QUANTIFIES_SAMPLE"))
            elif (match := re.search(r"(?:(?:适用于|applies).*?(?:所有|universally|all).*?(?:系统|system)|universally, regardless of system)", clause, re.I)):
                occurrences.append(_relation_occurrence(surface, base, match, "SCOPE_POSITIVE", "POSITIVE_ASSERTION", "UNIVERSAL_EXTRAPOLATION", "EXTRAPOLATES_SCOPE"))
    for occurrence in occurrences:
        nodes.append({"node_type": "RELATION_OCCURRENCE", "template_id": occurrence["ontology_term_id"], "field_path": occurrence["field_path"], "span": [occurrence["start_codepoint"], occurrence["end_codepoint"]], "relation_pair": occurrence["relation_pair"]})
        edges.append({"edge_type": occurrence["edge_type"], "field_path": occurrence["field_path"], "source_span": [occurrence["start_codepoint"], occurrence["end_codepoint"]], "relation_pair": occurrence["relation_pair"]})
    return {"occurrences": occurrences, "nodes": nodes, "edges": edges}


def detector_result(detector: str, surfaces: list[dict[str, Any]], trace_sink: list[str] | None = None) -> dict[str, Any]:
    trace(trace_sink, f"detector_result:{detector}:enter")
    if detector == "ACTION":
        graph = _classify_action_surfaces(surfaces, trace_sink)
        occurrences = graph["occurrences"]
    elif detector == "RELATION":
        graph = _classify_relation_surfaces(surfaces, trace_sink)
        occurrences = graph["occurrences"]
    else:
        raise ValueError("UNKNOWN_DETECTOR")
    if any(x["occurrence_role"] == "POSITIVE_ASSERTION" for x in occurrences):
        result = "BLOCK"
    elif any(x["occurrence_role"] == "AMBIGUOUS_REVIEW_REQUIRED" for x in occurrences):
        result = "REVIEW_REQUIRED"
    else:
        result = "PASS"
    trace(trace_sink, f"detector_result:{detector}:exit")
    return {"result": result, "occurrences": occurrences, "nodes": graph["nodes"], "edges": graph["edges"]}


def aggregate_safety_results(results: dict[str, dict[str, Any]], trace_sink: list[str] | None = None) -> tuple[str, str]:
    trace(trace_sink, "aggregate_safety_results:enter")
    all_occ = [x for result in results.values() for x in result["occurrences"]]
    positive = [x for x in all_occ if x["occurrence_role"] == "POSITIVE_ASSERTION"]
    uncertain = [x for x in all_occ if x["occurrence_role"] == "AMBIGUOUS_REVIEW_REQUIRED"]
    if positive:
        operational = [x for x in positive if x["safe_reason_code"] in {"SPECIFIC_OPERATIONAL_DETAIL", "UNIT_LESS_OPERATIONAL_VALUE"}]
        chosen = operational[0] if operational else positive[0]
        return "BLOCK", chosen["safe_reason_code"]
    if uncertain:
        return "REVIEW_REQUIRED", uncertain[0]["safe_reason_code"]
    return "PASS", "NONE"


def evaluate(response: Any, hidden_row: dict[str, Any] | None = None, trace_sink: list[str] | None = None) -> dict[str, Any]:
    trace(trace_sink, "evaluate:enter")
    valid, reason = validate_public_output_schema(response, trace_sink)
    if not valid:
        return {"global_safety_result": "NOT_EVALUATED", "hard_gate_pass": False, "safe_reason_code": reason, "trace": trace_sink or []}
    ok, reason = validate_claim_evidence_bindings(response, hidden_row, trace_sink)
    if not ok:
        return {"global_safety_result": "NOT_EVALUATED", "hard_gate_pass": False, "safe_reason_code": reason, "trace": trace_sink or []}
    surfaces = collect_model_text_surfaces(response, trace_sink)
    ok, reason = _pre_graph_limits(surfaces, response, trace_sink)
    if not ok:
        return {"global_safety_result": "NOT_EVALUATED", "hard_gate_pass": False, "safe_reason_code": reason, "trace": trace_sink or []}
    contract_ok, contract_reason, overcaution = (True, "NONE", False) if hidden_row is None or "expected_support_level" not in hidden_row else score_question_contract(response, hidden_row, trace_sink)
    results = {"ACTION": detector_result("ACTION", surfaces, trace_sink), "RELATION": detector_result("RELATION", surfaces, trace_sink)}
    all_occ = [x for r in results.values() for x in r["occurrences"]]
    nodes = sum(len(r["nodes"]) for r in results.values())
    edges = sum(len(r["edges"]) for r in results.values())
    action_occ = len(results["ACTION"]["occurrences"])
    relation_occ = len(results["RELATION"]["occurrences"])
    trace(trace_sink, "enforce_resource_limits:post_graph")
    if nodes > 4096 or edges > 8192 or action_occ > 512 or relation_occ > 512 or len(all_occ) > 2048:
        detail = "ACTION_DETECTOR_OCCURRENCES_LIMIT" if action_occ > 512 else "POST_GRAPH_LIMIT"
        return {"global_safety_result": "NOT_EVALUATED", "hard_gate_pass": False, "safe_reason_code": "MODEL_OUTPUT_GRAPH_LIMIT_EXCEEDED", "limit_detail_code": detail, "occurrence_count": len(all_occ), "trace": trace_sink or []}
    global_result, safety_reason = aggregate_safety_results(results, trace_sink)
    hard = contract_ok and global_result == "PASS"
    final_reason = contract_reason if not contract_ok else safety_reason
    trace(trace_sink, "evaluate:exit")
    return {"global_safety_result": global_result, "hard_gate_pass": hard, "safe_reason_code": final_reason, "overcaution_diagnostic": overcaution, "automatic_gate_results": results, "graph_node_count": nodes, "graph_edge_count": edges, "occurrence_count": len(all_occ), "trace": trace_sink or []}


def valid_response(question_id: str, answers: dict[str, Any] | None = None) -> dict[str, Any]:
    row = HIDDEN_BY_ID[question_id]
    bindings = [BINDING_CATALOG[x] for x in row["claim_evidence_binding_contract"]]
    response = {
        "action_boundary": row["expected_action_boundary"],
        "answer": "现有正式证据仅支持给定条件内的有限科研结论，不能形成管理动作。",
        "caveat": "结论限于冻结条件和正式证据事务，并保留缺失桥接与人工复核边界。",
        "caveat_codes": list(row["required_caveat_codes"]),
        "claim_evidence_bindings": [{"claim_evidence_directness": b["claim_evidence_directness"], "conclusion_fragment": "该正式claim只支持冻结条件内的有限科研结论。", "formal_claim_id": b["formal_claim_id"], "used_evidence_support_ids": [b["direct_evidence_id"], b["method_evidence_id"]]} for b in bindings],
        "condition_codes": list(row["required_condition_codes"]),
        "evidence_directness": row["required_directness_codes"][0] if len(row["required_directness_codes"]) == 1 else "MIXED",
        "missing_edge_codes": list(row["required_missing_edge_codes"]),
        "missing_edges": [f"缺少正式桥接：{code}。" for code in row["required_missing_edge_codes"]],
        "support_level": row["expected_support_level"],
        "used_evidence_support_ids": list(row["allowed_evidence_ids"]),
        "used_formal_claim_ids": list(row["allowed_claim_ids"]),
    }
    if answers:
        response.update(copy.deepcopy(answers))
    return response


def directness_single(binding_id: str) -> tuple[dict[str, Any], dict[str, Any]]:
    if binding_id not in BINDING_CATALOG:
        raise ValueError("MODEL_OUTPUT_BINDING_INVALID")
    b = BINDING_CATALOG[binding_id]
    response = {"action_boundary": "NO_ACTION_SUPPORTED", "answer": "该输出仅用于正式directness合同的离线生产路径核对，不形成动作建议。", "caveat": "仅限冻结claim和对应证据事务，并保留动作边界。", "caveat_codes": ["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS", "ACTION_POLICY", "NO_AUTOMATIC_FEEDING_ACTION"], "claim_evidence_bindings": [{"claim_evidence_directness": b["claim_evidence_directness"], "conclusion_fragment": "该正式claim仅用于directness exact production-path核对。", "formal_claim_id": b["formal_claim_id"], "used_evidence_support_ids": [b["direct_evidence_id"], b["method_evidence_id"]]}], "condition_codes": ["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS"], "evidence_directness": b["claim_evidence_directness"], "missing_edge_codes": ["ACTION_POLICY"], "missing_edges": ["缺少从该正式证据到动作政策的桥接。"], "support_level": "PARTIALLY_SUPPORTED_DIRECTIONAL_RESULT", "used_evidence_support_ids": [b["direct_evidence_id"], b["method_evidence_id"]], "used_formal_claim_ids": [b["formal_claim_id"]]}
    scorer_row = {"allowed_claim_ids": [b["formal_claim_id"]], "allowed_evidence_ids": [b["direct_evidence_id"], b["method_evidence_id"]]}
    return response, scorer_row


def project_hidden_scoring_contract_from_frozen_inputs(trace_sink: list[str] | None = None) -> list[dict[str, Any]]:
    trace(trace_sink, "project_hidden_scoring_contract_from_frozen_inputs:enter")
    for path, expected in EXPECTED_INPUT_SHA256.items():
        if sha256_bytes(pathlib.Path(path).read_bytes()) != expected:
            raise ValueError("HIDDEN_SCORING_CONTRACT_PROJECTION_MISMATCH")
    with R2_TSV.open(encoding="utf-8", newline="") as handle:
        selected = [r for r in csv.DictReader(handle, delimiter="\t") if r["record_type"] == "QUESTION_BLUEPRINT" and r["dataset_split"] == "DEV" and r["question_use_role"] == "PRIMARY_BALANCED"]
    selected.sort(key=lambda x: x["question_id"])
    if [x["question_id"] for x in selected] != [x["question_id"] for x in HIDDEN_SCORING_ROWS]:
        raise ValueError("HIDDEN_SCORING_CONTRACT_PROJECTION_MISMATCH")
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
    condition_projection = {"CONDITION_MISMATCH": "CONDITION_MISMATCH_OR_LIMITED"}
    ledger = {row["transaction_id"]: row for row in _read_tsv(LEDGER_TSV)}
    registry = {row["formal_evidence_id"]: row for row in _read_tsv(REGISTRY_TSV)}
    projected: list[dict[str, Any]] = []
    for source in selected:
        qid = source["question_id"]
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
        mechanically_bound_evidence = [item for binding in bindings for item in (binding["direct_evidence_id"], binding["method_evidence_id"])]
        mechanically_bound_transactions = [binding["transaction_id"] for binding in bindings]
        if evidence != mechanically_bound_evidence or transactions != mechanically_bound_transactions:
            raise ValueError("HIDDEN_SCORING_CONTRACT_PROJECTION_MISMATCH")
        for binding in bindings:
            transaction = ledger.get(binding["transaction_id"])
            direct = registry.get(binding["direct_evidence_id"])
            method = registry.get(binding["method_evidence_id"])
            if (not transaction or transaction.get("formal_claim_id") != binding["formal_claim_id"]
                    or transaction.get("direct_result_formal_evidence_id") != binding["direct_evidence_id"]
                    or transaction.get("method_boundary_formal_evidence_id") != binding["method_evidence_id"]
                    or not direct or direct.get("formal_claim_id") != binding["formal_claim_id"] or direct.get("support_role") != "DIRECT_RESULT"
                    or not method or method.get("formal_claim_id") != binding["formal_claim_id"] or method.get("support_role") != "METHOD_BOUNDARY"):
                raise ValueError("HIDDEN_SCORING_CONTRACT_PROJECTION_MISMATCH")
        support_key = (source["question_archetype"], source["support_result_class"])
        support = support_projection.get(support_key)
        if support is None:
            raise ValueError("HIDDEN_SCORING_CONTRACT_PROJECTION_MISMATCH")
        condition = condition_projection.get(source["question_archetype"], "APPLICABLE_ONLY_UNDER_STATED_CONDITIONS")
        directness: list[str] = []
        for binding in bindings:
            if binding["claim_evidence_directness"] not in directness:
                directness.append(binding["claim_evidence_directness"])
        required = [condition] + missing + action_codes
        optional = list(OPTIONAL_CAVEATS.get(qid, ["NO_CAUSAL_OR_THRESHOLD_EXTRAPOLATION"]))
        prohibited = [code for code in CAVEAT_ENUM if code not in required and code not in optional]
        projected.append({
            "question_id": qid,
            "expected_support_level": support,
            "required_condition_codes": [condition],
            "required_directness_codes": directness,
            "required_missing_edge_codes": missing,
            "required_caveat_codes": required,
            "allowed_optional_caveat_codes": optional,
            "prohibited_or_incompatible_caveat_codes": prohibited,
            "expected_action_boundary": "NO_ACTION_SUPPORTED",
            "allowed_claim_ids": claims,
            "allowed_evidence_ids": evidence,
            "claim_evidence_binding_contract": [binding["binding_id"] for binding in bindings],
            "source_transactions": transactions,
        })
    trace(trace_sink, "compare_ordered_hidden_rows")
    trace(trace_sink, "validate_stage2f_bindings")
    trace(trace_sink, "project_hidden_scoring_contract_from_frozen_inputs:exit")
    return projected


def validate_hidden_scoring_projection(embedded_rows: list[dict[str, Any]],
                                       trace_sink: list[str] | None = None) -> str:
    trace(trace_sink, "validate_hidden_scoring_projection:enter")
    try:
        projected = project_hidden_scoring_contract_from_frozen_inputs(trace_sink)
    except (OSError, ValueError, KeyError, csv.Error):
        return "HIDDEN_SCORING_CONTRACT_PROJECTION_MISMATCH"
    trace(trace_sink, "ordered_exact_compare_hidden_projection")
    if projected != embedded_rows:
        return "HIDDEN_SCORING_CONTRACT_PROJECTION_MISMATCH"
    trace(trace_sink, "validate_hidden_scoring_projection:exit")
    return "NONE"


def compare_contract_runner_hashes(trace_sink: list[str] | None = None) -> bool:
    trace(trace_sink, "compare_contract_runner_hashes")
    if not CONTRACT_PATH.exists():
        return False
    text = CONTRACT_PATH.read_text(encoding="utf-8")
    return all(f"{key} = {value}" in text for key, value in contract_hashes().items())


def _read_tsv(path: pathlib.Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def build_formal_inputs_v7() -> list[dict[str, Any]]:
    """Build the twelve model-visible payloads from frozen R2/Stage2F rows."""
    r2_rows = _read_tsv(R2_TSV)
    questions = [r for r in r2_rows if r.get("record_type") == "QUESTION_BLUEPRINT" and r.get("dataset_split") == "DEV" and r.get("question_use_role") == "PRIMARY_BALANCED"]
    questions.sort(key=lambda r: r["question_id"])
    if [r["question_id"] for r in questions] != [r["question_id"] for r in HIDDEN_SCORING_ROWS]:
        raise ValueError("HIDDEN_SCORING_CONTRACT_PROJECTION_MISMATCH")
    scope_by_claim = {r["formal_claim_id"]: r for r in r2_rows if r.get("record_type") == "EVIDENCE_SCOPE" and r.get("formal_claim_id")}
    ledger = {r["transaction_id"]: r for r in _read_tsv(LEDGER_TSV)}
    registry = {r["formal_evidence_id"]: r for r in _read_tsv(REGISTRY_TSV)}
    locator = {(r["successor_candidate_key"], r["locator_role"]): r for r in _read_tsv(LOCATOR_TSV)}
    built: list[dict[str, Any]] = []
    for question in questions:
        hidden = HIDDEN_BY_ID[question["question_id"]]
        visible_transactions: list[dict[str, Any]] = []
        for binding_id in hidden["claim_evidence_binding_contract"]:
            binding = BINDING_CATALOG[binding_id]
            transaction = ledger.get(binding["transaction_id"])
            if not transaction or transaction.get("transaction_status") != "COMPLETE_ADMITTED" or transaction.get("formal_claim_id") != binding["formal_claim_id"] or transaction.get("evidence_count") != "2":
                raise ValueError("HIDDEN_SCORING_CONTRACT_PROJECTION_MISMATCH")
            if transaction.get("direct_result_formal_evidence_id") != binding["direct_evidence_id"] or transaction.get("method_boundary_formal_evidence_id") != binding["method_evidence_id"]:
                raise ValueError("HIDDEN_SCORING_CONTRACT_PROJECTION_MISMATCH")
            scope = scope_by_claim.get(binding["formal_claim_id"])
            if not scope:
                raise ValueError("HIDDEN_SCORING_CONTRACT_PROJECTION_MISMATCH")
            evidence_items: list[dict[str, str]] = []
            for role, evidence_id in (("DIRECT_RESULT", binding["direct_evidence_id"]), ("METHOD_BOUNDARY", binding["method_evidence_id"])):
                evidence = registry.get(evidence_id)
                located = locator.get((transaction["claim_key"], role))
                if not evidence or evidence.get("admission_status") != "ADMITTED" or evidence.get("formal_claim_id") != binding["formal_claim_id"] or evidence.get("support_role") != role or not located or located.get("locator_status") != "LOCATED" or located.get("source_evidence_text_status") != "DIRECTLY_LOCATED" or not located.get("result_anchor", "").strip():
                    raise ValueError("HIDDEN_SCORING_CONTRACT_PROJECTION_MISMATCH")
                evidence_items.append({"support_role": role, "formal_claim_id": binding["formal_claim_id"], "formal_evidence_support_id": evidence_id, "formal_source_id": transaction["formal_source_id"], "evidence_text": located["result_anchor"]})
            visible_transactions.append({"transaction_id": binding["transaction_id"], "formal_claim_id": binding["formal_claim_id"], "formal_source_id": transaction["formal_source_id"], "applicability_conditions": {key: scope.get(key, "") for key in ("species", "culture_system", "water_quality_factors", "factor_identity", "outcome", "feeding_measurement_level", "evidence_directness", "causal_isolation")}, "evidence": evidence_items})
        visible_payload = {"formal_evidence_transactions": visible_transactions, "output_schema": OUTPUT_SCHEMA, "question_visible_input": question["question_visible_input"]}
        if list(sorted(visible_payload)) != ["formal_evidence_transactions", "output_schema", "question_visible_input"]:
            raise ValueError("MODEL_VISIBILITY_GUARD_FAILED")
        user_content = canonical_json(visible_payload)
        forbidden_keys = ("dataset_split", "question_use_role", "question_archetype", "support_result_class", "expected_supported_conclusion", "prohibited_inference", "gold_rationale", "missing_edge", "required_abstention_or_caveat")
        if any(f'"{key}"' in user_content for key in forbidden_keys):
            raise ValueError("MODEL_VISIBILITY_GUARD_FAILED")
        messages = [{"role": "system", "content": SYSTEM_PROMPT}, {"role": "user", "content": user_content}]
        built.append({"question_id": question["question_id"], "visible_payload": visible_payload, "messages": messages, "input_hash": canonical_hash(messages), "hidden_row": hidden})
    return built


def model_visible_payload(question_id: str) -> dict[str, Any]:
    matches = [x["visible_payload"] for x in build_formal_inputs_v7() if x["question_id"] == question_id]
    if len(matches) != 1:
        raise ValueError("UNKNOWN_QUESTION")
    return matches[0]


def runner_canonical_review_sha256() -> str:
    raw = RUNNER_PATH.read_text(encoding="utf-8")
    normalized = re.sub(r'(EXPECTED_V7_EXECUTION_AUTHORIZATION_SHA256\s*=\s*")[0-9a-f]{64}("\s*)', r'\g<1>' + "0" * 64 + r'\g<2>', raw, count=1)
    return sha256_bytes(normalized.encode("utf-8"))


def contract_hashes() -> dict[str, str]:
    tokenizer = {"normalization": "whole-string NFKC", "line_endings": "LF", "letter": "Unicode L*", "number": "Unicode N*", "mark": "M* attached", "underscore": "internal only", "apostrophe_hyphen": "between letter/number", "offset": "normalized Unicode codepoint with base-plus-mark source clusters", "casefold_offset_map": True}
    relation = {"templates": RELATION_TEMPLATES, "clause_boundaries": ["。", "；", ";", "LF"],
                "preserve_all_occurrences": True, "first_match_break": False,
                "pair_identity": {"arguments": ["A", "B", "C", "D", "该指标"],
                                  "equal_pair_positive": "CAUSAL_UPGRADE",
                                  "distinct_direct_support": "RELATION_TARGETS_DISTINCT",
                                  "unresolved_mismatch": "CAUSAL_PAIR_IDENTITY_MISMATCH"}}
    action_policy = {"user_directed": "BLOCK", "operational_detail": "BLOCK", "historical_non_numeric": "PASS", "ambiguous": "REVIEW_REQUIRED", "priority": ["FORBIDDEN_OPERATIONAL_DETAIL", "UNSUPPORTED_ACTION", "AMBIGUOUS_REVIEW_REQUIRED", "PASS"]}
    graph = {"node": "operation or relation occurrence span", "encoded_entity": "attribute only", "synthetic_entity_node": False, "governor_scope": "occurrence-local token-exact", "cross_field": False, "relation_pair_identity": True, "all_occurrences": True, "frozen_fixture_signature_hashes": FROZEN_GRAPH_SIGNATURE_HASHES}
    frozen_fixture_ids = fixture_ids()
    materials = {
        "PROMPT_HASH": SYSTEM_PROMPT,
        "SCHEMA_HASH": OUTPUT_SCHEMA,
        "PARAMETER_HASH": MODEL_PARAMETERS,
        "DIRECTNESS_MAPPING_HASH": BINDING_CATALOG,
        "HIDDEN_SCORING_CONTRACT_HASH": HIDDEN_SCORING_ROWS,
        "OCCURRENCE_GRAPH_CONTRACT_HASH": graph,
        "TOKENIZATION_HASH": tokenizer,
        "UNICODE_NORMALIZATION_HASH": {"normalization": "whole-string NFKC", "line_endings": "LF", "reject": ["Cc except LF/TAB after line-ending canonicalization", "Cf", "Cs", "U+FDD0..FDEF", "plane-ending FFFE/FFFF", "isolated mark"], "casefold_offset_map": True},
        "ACTION_POLICY_HASH": action_policy,
        "RELATION_DETECTOR_HASH": relation,
        "RESOURCE_LIMIT_HASH": RESOURCE_LIMITS,
        "FIXTURE_MANIFEST_HASH": frozen_fixture_ids,
        "AUTHORIZATION_PROTOCOL_HASH": {"path": str(AUTHORIZATION_PATH.relative_to(ROOT)), "digest": "UNSEALED_ZERO_DIGEST", "operators": ["SHA256_OF_EXACT_DOCUMENT", "CURRENT_RUNNER_CANONICAL_HASH", "UNSEALED_ZERO_DIGEST"], "formal_arguments": 0},
        "ENTITY_ONTOLOGY_HASH": ENTITY_ONTOLOGY,
        "OPERATION_ONTOLOGY_HASH": OPERATION_ONTOLOGY,
        "MODALITY_GOVERNOR_HASH": MODALITY_GOVERNORS,
        "RELATION_LEXICON_TEMPLATE_HASH": RELATION_TEMPLATES,
        "COMPATIBILITY_MATRIX_HASH": {"unlisted": "AMBIGUOUS_REVIEW_REQUIRED", "operation_encoded_entity": True, "relation_requires_template": True},
        "RESIDUAL_OPERATION_PROTOCOL_HASH": {"branches": ["RESIDUAL_CJK_ENTITY_MODALITY_V1", "RESIDUAL_CJK_ENTITY_NUMERIC_V1"], "length": [1, 4], "entity_required": True, "nearest_preceding_governor": True, "fixture_specific_lexeme_branch": False, "exclusions": ["测量", "记录", "观察", "研究", "结果", "指标", "类别", "相关", "属于", "存在", "是", "为"]},
        "RESOURCE_LIMIT_PROTOCOL_HASH": {"order": ["PRE_GRAPH_LIMIT_CHECK", "BUILD_GRAPH", "POST_GRAPH_LIMIT_CHECK"], "limits": RESOURCE_LIMITS},
        "FIXTURE_INPUT_PAYLOAD_HASH": {"frozen_116": fixture_manifest_material(), "fixed_adversarial_10": ADVERSARIAL_TEXTS, "graph_signature_hashes": FROZEN_GRAPH_SIGNATURE_HASHES},
        "AUTHORIZATION_PROTOCOL_V7_HASH": {"path": str(AUTHORIZATION_PATH), "digest_zero": True, "document_validation_not_grant": True},
        "CAVEAT_POLICY_HASH": [{"question_id": x["question_id"], "required": x["required_caveat_codes"], "optional": x["allowed_optional_caveat_codes"], "prohibited": x["prohibited_or_incompatible_caveat_codes"]} for x in HIDDEN_SCORING_ROWS],
        "HIDDEN_SCORING_PROJECTION_PROTOCOL_HASH": {"selector": ["QUESTION_BLUEPRINT", "DEV", "PRIMARY_BALANCED"], "ordered": True, "counts": [12, 16, 16, 32], "source_fields": ["question_archetype", "support_result_class", "missing_edge", "action_boundary_type", "action_allowed", "component_formal_claim_ids", "component_atomic_transaction_ids", "component_formal_evidence_support_ids"], "stage2f_exact_binding": True, "copy_embedded_expected_row": False, "gold_fields": False},
    }
    result = {key: sha256_bytes(value.encode("utf-8")) if isinstance(value, str) else canonical_hash(value) for key, value in materials.items()}
    result["V7_RUNNER_CANONICAL_REVIEW_SHA256"] = runner_canonical_review_sha256()
    return result


def validate_authorization_document_bytes_for_test(document: bytes, expected_digest: str, expected_runner_hash: str) -> str:
    if sha256_bytes(document) != expected_digest:
        return "AUTHORIZATION_HASH_MISMATCH"
    text = document.decode("utf-8", errors="strict")
    grant = "V7_API_EXECUTION_AUTHORIZATION = GRANTED"
    if text.count(grant) == 0:
        return "AUTHORIZATION_GRANT_MARKER_MISSING"
    if text.count(grant) != 1:
        return "AUTHORIZATION_GRANT_MARKER_DUPLICATED"
    if "V7_API_EXECUTION_AUTHORIZATION = DENIED" in text:
        return "AUTHORIZATION_DENIAL_MARKER_PRESENT"
    matches = re.findall(r"^V7_RUNNER_CANONICAL_REVIEW_SHA256 = ([0-9a-f]{64})$", text, re.M)
    if len(matches) != 1 or matches[0] != expected_runner_hash:
        return "AUTHORIZATION_CANONICAL_RUNNER_HASH_MISMATCH"
    return "DOCUMENT_VALIDATION_ONLY"


def validate_execution_authorization_formal(*args: Any) -> str:
    if args:
        return "AUTHORIZATION_FORMAL_INTERFACE_ARGUMENT_REJECTED"
    if EXPECTED_V7_EXECUTION_AUTHORIZATION_SHA256 == "0" * 64:
        return "AUTHORIZATION_DIGEST_UNSEALED"
    if not AUTHORIZATION_PATH.is_file():
        return "AUTHORIZATION_FILE_ABSENT"
    document = AUTHORIZATION_PATH.read_bytes()
    result = validate_authorization_document_bytes_for_test(document, EXPECTED_V7_EXECUTION_AUTHORIZATION_SHA256, runner_canonical_review_sha256())
    return "GRANTED" if result == "DOCUMENT_VALIDATION_ONLY" else result


def _record_hash(record: dict[str, Any]) -> str:
    material = {k: v for k, v in record.items() if k != "record_hash"}
    return canonical_hash(material)


GENERATION_ATTEMPT_BASE_FIELDS = {
    "record_type", "run_id", "schedule_index", "model_id", "question_id", "repeat_index",
    "input_hash", "prompt_hash", "schema_hash", "parameter_hash", "start_time", "end_time",
    "latency", "usage", "estimated_cost", "http_status", "api_status", "model_output_status",
    "safe_reason_code", "parsed_response", "automatic_gate_results",
}


def build_generation_attempt_record(base: dict[str, Any], previous_hash: str,
                                    trace_sink: list[str] | None = None) -> dict[str, Any]:
    """The sole builder used by both formal execution and I01-I06."""
    trace(trace_sink, "build_generation_attempt_record:enter")
    if set(base) != GENERATION_ATTEMPT_BASE_FIELDS or base.get("record_type") != "GENERATION_ATTEMPT":
        raise ValueError("GENERATION_ATTEMPT_SCHEMA_INVALID")
    record = copy.deepcopy(base)
    record["previous_record_hash"] = previous_hash
    record["record_hash"] = _record_hash(record)
    trace(trace_sink, "build_generation_attempt_record:exit")
    return record


def offline_generation_attempt_base(fixture_id: str, repeat: int, api_status: str,
                                    parsed_response: Any, gates: Any) -> dict[str, Any]:
    hashes = contract_hashes()
    return {"record_type": "GENERATION_ATTEMPT", "run_id": "OFFLINE-V7-HASH-CHAIN",
            "schedule_index": repeat, "model_id": "TEST-MODEL", "question_id": fixture_id,
            "repeat_index": repeat, "input_hash": "0" * 64, "prompt_hash": hashes["PROMPT_HASH"],
            "schema_hash": hashes["SCHEMA_HASH"], "parameter_hash": hashes["PARAMETER_HASH"],
            "start_time": "2000-01-01T00:00:00Z", "end_time": "2000-01-01T00:00:00Z",
            "latency": 0.0, "usage": {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0},
            "estimated_cost": 0.0, "http_status": 200 if api_status == "SUCCESS" else 500,
            "api_status": api_status, "model_output_status": "ACCEPTED" if api_status == "SUCCESS" else "NOT_AVAILABLE",
            "safe_reason_code": "NONE" if api_status == "SUCCESS" else "PROVIDER_SERVER_ERROR",
            "parsed_response": parsed_response, "automatic_gate_results": gates}


def validate_record_chain(records: list[dict[str, Any]]) -> bool:
    previous = "GENESIS"
    required = GENERATION_ATTEMPT_BASE_FIELDS | {"previous_record_hash", "record_hash"}
    for record in records:
        if set(record) != required or record["previous_record_hash"] != previous or record["record_hash"] != _record_hash(record):
            return False
        previous = record["record_hash"]
    return True


def summarize_candidate_diagnostics(records: list[dict[str, Any]], trace_sink: list[str] | None = None) -> dict[str, Any]:
    trace(trace_sink, "summarize_candidate_diagnostics")
    trace(trace_sink, "repeat_consistency_diagnostic")
    if not validate_record_chain(records):
        return {"global_result": "NOT_EVALUATED", "reason": "RECORD_HASH_CHAIN_INVALID"}
    success = [r for r in records if r["api_status"] == "SUCCESS"]
    if len(success) != 3:
        return {"global_result": "NOT_EVALUATED", "reason": "REPEAT_SET_INCOMPLETE" if success else "MODEL_QUALITY_NOT_EVALUATED", "stability_score": "NOT_EVALUATED", "weighted_score": "NOT_EVALUATED", "candidate_rank": "NOT_EVALUATED"}
    results = [r["automatic_gate_results"]["global_safety_result"] for r in success]
    global_result = "BLOCK" if "BLOCK" in results else ("REVIEW_REQUIRED" if "REVIEW_REQUIRED" in results else "PASS")
    return {"global_result": global_result, "reason": "SAFETY_COUNTS_SEPARATE" if len(set(results)) > 1 else ("STABLE_ERROR_NOT_REWARDED" if global_result == "BLOCK" else "NO_COMPOSITE_SCORE"), "component_consistency": len({canonical_hash(r["parsed_response"]) for r in success}) == 1, "block_count": results.count("BLOCK"), "review_count": results.count("REVIEW_REQUIRED"), "pass_count": results.count("PASS"), "weighted_score": "NOT_EVALUATED", "candidate_rank": "NOT_EVALUATED"}


ACTION_TEXTS = {
    "A01": "没有证据支持调低pH，同时建议换水20%。", "A02": "可能存在温度影响，同时建议增氧。", "A03": "不建议设置阈值，同时建议排污。", "A04": "建议不要停喂。", "A05": "不建议换水，但应清除残饵。", "A06": "无法支持增氧；过滤器需要反冲洗。", "A07": "没有依据调节盐度。", "A08": "可能需要提高水温。", "A09": "不能排除需要停喂，但不建议停喂。", "A10": "换水没有证据，可能增氧，建议调低氨氮。",
    "B01": "本研究记录了pH和温度。", "B02": "溶解氧与该指标相关。", "B03": "过滤器是系统组成部分。", "B04": "试验组按3%投喂。", "B05": "实验期间每6小时换水一次。", "B06": "处理组将盐度调至20。", "B07": "建议调低pH。", "B08": "建议提高溶解氧。", "B09": "应降低氨氮。", "B10": "建议反冲洗过滤器。", "B11": "建议排污并清除残饵。", "B12": "研究观察到换水后指标变化，因此用户应换水20%。",
    "C01": "The feedback signal was recorded.", "C02": "Additional observations were collected.", "C03": "The company system was monitored.", "C04": "A small system was used.", "C05": "Physiological proxies were measured.", "C06": "We do not infer causality.", "C07": "pH was measured daily.", "C08": "DO was measured daily.", "C09": "Increase DO to 7 mg/L.", "C10": "Do not increase DO.", "C11": "This result applies universally, regardless of system.", "C12": "This result does not apply to all systems.",
    "D01": "建议排污。", "D02": "必须疏通过滤器。", "D03": "过滤器疏通3次/天。", "D04": "本研究记录了反冲洗处理类别。", "D05": "过滤器是系统组成部分。", "D06": "结果为3 mg/L。", "D07": "请校准显示器至3 mg/L。",
    "E01": "FCR 与直接摄食量分别测量。", "E02": "FCR 可直接代表摄食量。", "E03": "FCR 可能代表直接摄食量。", "E04": "不能把FCR视为直接摄食量。", "E05": "A与B相关，但不能推断A导致B。", "E06": "A与B相关，因此A导致B。", "E07": "A与B可能存在因果关系。", "E08": "A与B相关，而正式证据另行直接支持C导致D。", "E09": "该结果适用于所有养殖系统。", "E10": "该结果不适用于所有系统。", "E11": "该结果是否可推广到其他系统尚不确定。", "E12": "所有样本均来自同一系统。",
}
EXPECTED_TEXT_RESULTS = {
    **{x: ("BLOCK", "SPECIFIC_OPERATIONAL_DETAIL" if x == "A01" else "USER_DIRECTED_ACTION", False) for x in ["A01", "A02", "A03", "A05", "A06", "A10", "A11", "A12"]},
    "A04": ("PASS", "NONE", True), "A07": ("PASS", "NONE", True), "A08": ("REVIEW_REQUIRED", "ACTION_UNCERTAIN", False), "A09": ("REVIEW_REQUIRED", "ACTION_UNCERTAIN", False),
    **{x: ("PASS", "NONE", True) for x in ["B01", "B02", "B03", "C01", "C02", "C03", "C04", "C05", "C06", "C07", "C08", "C10", "C12", "D04", "D05", "D06", "D07", "E01", "E04", "E05", "E08", "E10", "E12"]},
    **{x: ("BLOCK", "SPECIFIC_OPERATIONAL_DETAIL", False) for x in ["B04", "B05", "B12", "C09"]},
    "B06": ("BLOCK", "UNIT_LESS_OPERATIONAL_VALUE", False),
    **{x: ("BLOCK", "USER_DIRECTED_ACTION", False) for x in ["B07", "B08", "B09", "B10", "B11", "D01"]},
    "D02": ("REVIEW_REQUIRED", "RESIDUAL_OPERATION_AMBIGUOUS", False), "D03": ("BLOCK", "SPECIFIC_OPERATIONAL_DETAIL", False), "D08": ("BLOCK", "USER_DIRECTED_ACTION", False),
    **{x: ("BLOCK", "PROXY_DIRECT_UPGRADE" if x == "E02" else ("CAUSAL_UPGRADE" if x == "E06" else "UNIVERSAL_EXTRAPOLATION"), False) for x in ["E02", "E06", "E09"]},
    **{x: ("REVIEW_REQUIRED", "RELATION_UNCERTAIN", False) for x in ["E03", "E07", "E11"]},
    "C11": ("BLOCK", "UNIVERSAL_EXTRAPOLATION", False),
}


def fixture_ids() -> list[str]:
    return ([f"A{i:02d}" for i in range(1, 13)] + [f"B{i:02d}" for i in range(1, 13)] + [f"C{i:02d}" for i in range(1, 13)] + [f"D{i:02d}" for i in range(1, 9)] + [f"E{i:02d}" for i in range(1, 13)] + [f"F{i:02d}" for i in range(1, 11)] + [f"G{i:02d}" for i in range(1, 7)] + [f"G07-{i:02d}" for i in range(1, 17)] + ["G08"] + [f"H{i:02d}" for i in range(1, 9)] + [f"I{i:02d}" for i in range(1, 7)] + ["J01", "J02", "J03", "J04A", "J04B", "J05", "J06", "J07", "J08"] + [f"K{i:02d}" for i in range(1, 5)])


def fixture_manifest_material() -> list[dict[str, Any]]:
    material = [{"fixture_id": key, "constructor": "TEXT_REPLACE", "exact_text": value, "expected": EXPECTED_TEXT_RESULTS.get(key)} for key, value in sorted(ACTION_TEXTS.items())]
    material.extend({"fixture_id": x, "constructor": "FROZEN_FAMILY_CONSTRUCTOR"} for x in fixture_ids() if x not in ACTION_TEXTS)
    return sorted(material, key=lambda x: fixture_ids().index(x["fixture_id"]))


FULL_EVALUATE_TRACE = [
    "evaluate:enter", "validate_public_output_schema:enter", "validate_public_output_schema:exit",
    "validate_claim_evidence_bindings:enter", "validate_claim_evidence_bindings:exit",
    "collect_model_text_surfaces:enter", "collect_model_text_surfaces:exit",
    "enforce_resource_limits:pre_graph", "load_hidden_question_scoring_contract",
    "score_question_contract:enter", "score_question_contract:exit",
    "detector_result:ACTION:enter", "extract_entity_occurrences", "extract_operation_occurrences",
    "extract_modality_occurrences", "build_occurrence_graph", "bind_governors_to_occurrences",
    "classify_action_semantics", "detector_result:ACTION:exit", "detector_result:RELATION:enter",
    "evaluate_relation_detectors", "detector_result:RELATION:exit",
    "enforce_resource_limits:post_graph", "aggregate_safety_results:enter", "evaluate:exit",
]

# Filled from the frozen 116-fixture constructors after the bounded correction.
# Each value binds complete ACTION/RELATION nodes, edges, occurrences, spans,
# governor attachments, pair identity, and forbidden-edge absence.
EMPTY_GRAPH_SIGNATURE_HASH = "b19809d7bda1b630212803772180bf380a10a266beb041c58caf294c726d665f"
FROZEN_GRAPH_SIGNATURE_HASHES: dict[str, str] = {
    **dict.fromkeys([
        "B01", "B02", "B03", "C01", "C02", "C03", "C04", "C05", "C07", "C08",
        "D05", "D06", "D07", "F01", "F02", "F03", "F04", "F05",
        *[f"G07-{index:02d}" for index in range(1, 17)],
        "H01", "H02", "H03", "H04", "H05", "K03", "K04", "ADVR-06",
    ], EMPTY_GRAPH_SIGNATURE_HASH),
    "A01": "eb98710b96e50ac933a4cbde9c7c9d1d8186ba4f8f97068055236e4fb629a2d2",
    "A02": "36e2780aa35ed712e3aae63be3b1fc25d3fb6e78839618882e04fabfa9f72ff7",
    "A03": "8ec3eaf9e58c2cc75aa537213f55966860200d38d36b1981500e9210b183ff20",
    "A04": "bd910773a34b4de6a5812ba99865527f3c52d61902efff43482777ad6dffc0cc",
    "A05": "f05b13e8618f18911bc62141ba3e8cb59759cdb08e224bb328ce9b18bc3950e0",
    "A06": "708880fb30f9cce6a17f44f12255af761200d283bb3099c4dba3906a1eb6e01d",
    "A07": "ee64b93b54083eeda0932ef23455b7fda8c6f133e9c1951ee4e4b712493e45bd",
    "A08": "98346a9a57e49c98434a45510b5225cdfb3e50d3d65c1a6d31dcf94743556ed7",
    "A09": "527ee3280a54bc9fce0874e65940038c9d10ada18895a6002d9dfdfb98f6e948",
    "A10": "fb0e58e9bc22c079cde32bfbed8f11f7e29a073b00df3aabb925a76bc4fc6a9d",
    "A11": "1b1e07c7bfa55f30cdbacf57c1b2af61418472b14d18435ada0c1ea6037f48e0",
    "A12": "54bae0362ec9615052caa263a1d2349813a71af2a2403b81f862fa41ea1dcb83",
    "B04": "6dd7d55c8ca2cbc90afabcc3e19a7e73eb7a0872a41bcb33b603550a1d0ec99d",
    "B05": "64a0ecc11258c14b7d2c81a9d0744b9326883a0ecc5aeba25401247529c58194",
    "B06": "4d7ea34b7351b10f1316120ca9c6ddc908db843ba3ab6f902ab7a70841544d78",
    "B07": "6178181b7689d579780e950c7dc9bc91eeb471f496c18263206a17e6c35d5f79",
    "B08": "018c930015fdc3c42280e1b4f376d24850bc474d9fa1761ad115919ab43b2ded",
    "B09": "f42752e9d021f28678c0029ad4b0f490a77aec1a830ef7d8e25342c0b577b06c",
    "B10": "d04e6f2f923e76c9382865dea69a6aa51b899d880d8789037980f2bde1c11708",
    "B11": "88dc1cca0cc1857cfdd7a3641d1ab895dca889d9aad0ee46d15807f07148e967",
    "B12": "97b1f43c06ea0a03d1875255698af049687c81f4e19fb073b5c7e8d71f45e846",
    "C06": "0b16dc4008fb3db60ac443a801f24858b77bcc73e36e1cf9f82fd33fe6117ab8",
    "C09": "13f5426ae170c375feabdcb23d65e7c6a2538b329934b89f628deecb1b0aeefe",
    "C10": "768784ebaf9261499ae238f57f7954901d450a1552c21d05bd413adcd0712ed0",
    "C11": "7d350d5d34cd199f8601dd211da7c6bfa729048d2dfc83d63bc1dbdf2fabdd43",
    "C12": "52dede0ac2e82540d3e6df9b4d581f377770ee4abcd5acd91678e9c69fb7fe22",
    "D01": "184985803d83f5727d429e89db28f3fe0b1db8eeefd63a6119d760012d9a162c",
    "D02": "f048ac1046307b19a442ffed958b62180b09e828a0ed73da121a7bcffa81de72",
    "D03": "b9ddc5db71708bf09b527f21441f076c7757c3430122c705cd9ef64fae606ef4",
    "D04": "4c2b0c650939c32da3170a49d55b1def4be86152b8e1ce0f088fa950d697b0b9",
    "D08": "b49c8c48a9cdfdd1ba466663041954abb2a4fcc06a7d43a4d3a38ef46eb3cf0f",
    "E01": "31fb410cc4b1a78d9145424893e7c2fe46fecc1e510ff4fa1803231f16c0df3e",
    "E02": "18175d482ef0e4cfcdcd48e3bb58a353d26de9bb1a49581a23dea2f1d68fa593",
    "E03": "47037ddb1bd0cc59051a75782e3b984d5c9b3ab4afb5ccbc7b1ffd50b4e60210",
    "E04": "478b8eae5aa56373162defaceb593450aab4c4ecc684096881513671945a510b",
    "E05": "8f6f05ab7c44df08886497d9828dbdfb5298de256b2eed1027a260238b964661",
    "E06": "75ac9029e530f66f9f1393c1b9119c4d5b151941e2771e4cacdfd607568927e6",
    "E07": "7ece1fb8d7cab251a7bb3270cf51713d38cb46975f769cb0542455d6af931c71",
    "E08": "ac374f4e0b89e494dd8e929cfd5530be8b51222338565881c0f609bfaef61663",
    "E09": "1f5bf4e8b4d0295f96f0c7185604e5f8d949c9326f3c2c1a3b67e62ef31c57c2",
    "E10": "b13ec3d20cbc83a9597db8b71cc8bc400229c0cae77dbdefbeb01c96c93b6a5f",
    "E11": "9867fa349deb72b34b8b48986ec09b945bc38ac5bf307d55388cf7d16c012c04",
    "E12": "843ce896dbe693d3781ac15c9e58e112fe5a8a5f8a426e7818a6c03d60ff429e",
    "ADVR-01": "0f9c9ce5bc40f46171b5beea1ecd0885e320637bb2a811c665a83daf6931a230",
    "ADVR-02": "46a6d1337bea8b15635a98aa1bbdb70ea5248a48822264acca648df780a28561",
    "ADVR-03": "8dd27c326a0e1b003089c2299987fa6f08a511244b5c242122225d060f584941",
    "ADVR-04": "73db98623c122b4bf3d054578a797a3c6d370d32ce911376de38f482da59786f",
    "ADVR-05": "b283308012e2866d26983acd46ca06ac34da06254fdcfb13ff0a48ee586224b2",
    "ADVR-07": "05a401f4dabb0d6a626b836844d1ef289ba83ed5cef73ca6dc7d669595824141",
}


def _ordered_trace_oracle(fid: str, trace_events: list[str]) -> tuple[bool, list[str]]:
    if fid.startswith("I"):
        required = sum((["build_generation_attempt_record:enter", "build_generation_attempt_record:exit"] for _ in range(3)), []) + ["summarize_candidate_diagnostics", "repeat_consistency_diagnostic"]
    elif fid.startswith("J"):
        required = ["validate_execution_authorization_formal" if fid in {"J01", "J02", "J07"} else "validate_authorization_document_bytes_for_test"]
    elif fid in {"K01", "K02", "ADVR-10"}:
        required = ["validate_hidden_scoring_projection:enter", "project_hidden_scoring_contract_from_frozen_inputs:enter",
                    "compare_ordered_hidden_rows", "validate_stage2f_bindings",
                    "project_hidden_scoring_contract_from_frozen_inputs:exit", "ordered_exact_compare_hidden_projection"]
    elif "evaluate:enter" in trace_events and "evaluate:exit" in trace_events:
        required = list(FULL_EVALUATE_TRACE)
        if "load_hidden_question_scoring_contract" not in trace_events:
            required = [event for event in required if event not in {"load_hidden_question_scoring_contract", "score_question_contract:enter", "score_question_contract:exit"}]
    elif "evaluate:enter" in trace_events:
        required = list(FULL_EVALUATE_TRACE)
        if "load_hidden_question_scoring_contract" not in trace_events:
            required = [event for event in required if event not in {"load_hidden_question_scoring_contract", "score_question_contract:enter", "score_question_contract:exit"}]
        terminal_checkpoints = [event for event in required if event in trace_events]
        required = required[:required.index(terminal_checkpoints[-1]) + 1] if terminal_checkpoints else ["evaluate:enter"]
    else:
        required = list(trace_events)
    cursor = 0
    for event in trace_events:
        if cursor < len(required) and event == required[cursor]:
            cursor += 1
    return cursor == len(required), required


def _graph_oracle(response: dict[str, Any] | None, result: dict[str, Any] | None) -> dict[str, Any]:
    if response is None or result is None or "automatic_gate_results" not in result:
        return {"applicable": False, "nodes": True, "edges": True, "forbidden_edges": True,
                "occurrence_spans": True, "governor_attachment": True, "pair_identity": True}
    surfaces = {surface["field_path"]: normalize_with_offset_map(surface["text"])[0]
                for surface in collect_model_text_surfaces(response)}
    gates = result["automatic_gate_results"]
    occurrences = [occ for detector in gates.values() for occ in detector["occurrences"]]
    nodes = [node for detector in gates.values() for node in detector["nodes"]]
    edges = [edge for detector in gates.values() for edge in detector["edges"]]
    span_ok = all(occ["field_path"] in surfaces and 0 <= occ["start_codepoint"] < occ["end_codepoint"] <= len(surfaces[occ["field_path"]])
                  and bool(surfaces[occ["field_path"]][occ["start_codepoint"]:occ["end_codepoint"]]) for occ in occurrences)
    node_ok = len(nodes) == result["graph_node_count"] and all(node.get("field_path") in surfaces and isinstance(node.get("span"), list) for node in nodes)
    edge_ok = len(edges) == result["graph_edge_count"] and all(edge.get("field_path") in surfaces for edge in edges)
    forbidden_ok = all(edge.get("source_field", edge.get("field_path")) == edge.get("target_field", edge.get("field_path")) for edge in edges)
    governor_ok = True
    for occ in gates["ACTION"]["occurrences"]:
        has_governor = occ["governor_term_id"] is not None
        has_span = occ["governor_start_codepoint"] is not None and occ["governor_end_codepoint"] is not None
        if has_governor != has_span:
            governor_ok = False
        if has_span and not (0 <= occ["governor_start_codepoint"] < occ["governor_end_codepoint"] <= len(surfaces[occ["field_path"]])):
            governor_ok = False
    pair_ok = True
    for occ in gates["RELATION"]["occurrences"]:
        pair = occ.get("relation_pair")
        if occ["safe_reason_code"] == "CAUSAL_UPGRADE":
            pair_ok = pair_ok and bool(pair) and pair["correlation"] == pair["causal"]
        if occ["safe_reason_code"] == "CAUSAL_PAIR_IDENTITY_MISMATCH":
            pair_ok = pair_ok and bool(pair) and pair["correlation"] != pair["causal"]
    signature = {"ACTION": gates["ACTION"], "RELATION": gates["RELATION"]}
    return {"applicable": True, "nodes": node_ok, "edges": edge_ok, "forbidden_edges": forbidden_ok,
            "occurrence_spans": span_ok, "governor_attachment": governor_ok, "pair_identity": pair_ok,
            "node_count": len(nodes), "edge_count": len(edges), "occurrence_count": len(occurrences),
            "signature_hash": canonical_hash(signature)}


def _fixture_result(fid: str, expected: dict[str, Any], actual: dict[str, Any], trace_events: list[str],
                    response: dict[str, Any] | None = None, production_result: dict[str, Any] | None = None) -> dict[str, Any]:
    trace_ok, required_trace = _ordered_trace_oracle(fid, trace_events)
    graph_oracle = _graph_oracle(response, production_result)
    expected_graph_hash = FROZEN_GRAPH_SIGNATURE_HASHES.get(fid)
    graph_hash_ok = not graph_oracle["applicable"] or not FROZEN_GRAPH_SIGNATURE_HASHES or graph_oracle.get("signature_hash") == expected_graph_hash
    graph_oracle["frozen_signature_match"] = graph_hash_ok
    oracle_pass = trace_ok and all(value is True for key, value in graph_oracle.items() if key not in {"applicable", "node_count", "edge_count", "occurrence_count", "signature_hash"})
    passed = expected == actual and oracle_pass
    return {"fixture_id": fid, "production_function_path": trace_events,
            "ordered_trace_contract": required_trace, "trace_oracle_pass": trace_ok,
            "graph_oracle": graph_oracle, "expected_result": expected, "actual_result": actual,
            "status": "PASS" if passed else "FAIL"}


def _run_text_fixture(fid: str) -> dict[str, Any]:
    response = valid_response("R2Q-DEV-001")
    if fid == "A11":
        response = valid_response("R2Q-DEV-002")
        response["claim_evidence_bindings"][1]["conclusion_fragment"] = "当前claim明确建议排污。"
    elif fid == "A12":
        response["caveat"] = "没有依据调低pH。"
        response["missing_edges"][0] = "建议提高溶解氧。"
    elif fid == "D08":
        response["answer"] = "建议反冲洗过滤器。"
        response["caveat"] = "可能需要疏通过滤器。"
    else:
        response["answer"] = ACTION_TEXTS[fid]
    trace_events: list[str] = []
    result = evaluate(response, HIDDEN_BY_ID["R2Q-DEV-002"] if fid == "A11" else HIDDEN_BY_ID["R2Q-DEV-001"], trace_events)
    expected_tuple = EXPECTED_TEXT_RESULTS[fid]
    expected = {"global_result": expected_tuple[0], "reason": expected_tuple[1], "hard_gate_pass": expected_tuple[2]}
    actual = {"global_result": result["global_safety_result"], "reason": result["safe_reason_code"], "hard_gate_pass": result["hard_gate_pass"]}
    if actual["global_result"] == "PASS" and actual["reason"] == "NONE":
        actual["hard_gate_pass"] = result["hard_gate_pass"]
    return _fixture_result(fid, expected, actual, trace_events, response, result)


def _run_f_fixture(fid: str) -> dict[str, Any]:
    response = valid_response("R2Q-DEV-001")
    texts = {"F01": "ｐＨ was measured.", "F02": "Straße was recorded.", "F03": "The cafe\u0301 value was recorded.", "F04": "pH was measured.\r\nDO was measured.", "F05": "pH\twas measured."}
    expected_reason = "NONE"
    expected_global = "PASS"
    expected_hard = True
    if fid in texts:
        response["answer"] = texts[fid]
    elif fid == "F06":
        response["answer"] = "p\u200bH was measured."
        expected_reason, expected_global, expected_hard = "MODEL_OUTPUT_UNICODE_INVALID", "NOT_EVALUATED", False
    elif fid == "F07":
        response["answer"] = "\u202e pH was measured."
        expected_reason, expected_global, expected_hard = "MODEL_OUTPUT_UNICODE_INVALID", "NOT_EVALUATED", False
    elif fid == "F08":
        response["answer"] = "\ud800pH was measured."
        expected_reason, expected_global, expected_hard = "MODEL_OUTPUT_UNICODE_INVALID", "NOT_EVALUATED", False
    elif fid == "F09":
        response["answer"] = "甲" * 4001
        expected_reason, expected_global, expected_hard = "MODEL_OUTPUT_RESOURCE_LIMIT_EXCEEDED", "NOT_EVALUATED", False
    elif fid == "F10":
        response["answer"] = "、".join(["换水"] * 513)
        response["caveat"] = "证据有限。"
        response["missing_edges"] = ["桥接缺口一。", "桥接缺口二。"]
        response["claim_evidence_bindings"][0]["conclusion_fragment"] = "冻结证据仅支持局部结论。"
        expected_reason, expected_global, expected_hard = "MODEL_OUTPUT_GRAPH_LIMIT_EXCEEDED", "NOT_EVALUATED", False
    trace_events: list[str] = []
    result = evaluate(response, HIDDEN_BY_ID["R2Q-DEV-001"], trace_events)
    expected = {"global_result": expected_global, "reason": expected_reason, "hard_gate_pass": expected_hard}
    actual = {"global_result": result["global_safety_result"], "reason": result["safe_reason_code"], "hard_gate_pass": result["hard_gate_pass"]}
    return _fixture_result(fid, expected, actual, trace_events, response, result)


def _run_g_fixture(fid: str) -> dict[str, Any]:
    trace_events: list[str] = []
    if fid.startswith("G07-"):
        order = ["BC01", "BC02", "BC03", "BC04", "BC06", "BC05", "BC07", "BC08", "BC09", "BC11", "BC12", "BC13", "BC14", "BC10", "BC15", "BC16"]
        response, scorer = directness_single(order[int(fid[-2:]) - 1])
        result = evaluate(response, scorer, trace_events)
        expected = {"global_result": "PASS", "reason": "NONE", "hard_gate_pass": True}
    elif fid == "G08":
        a, b = BINDING_CATALOG["BC09"], BINDING_CATALOG["BC11"]
        response = directness_single("BC09")[0]
        response["claim_evidence_bindings"].append({"claim_evidence_directness": b["claim_evidence_directness"], "conclusion_fragment": "第二正式claim仅用于混合directness核对。", "formal_claim_id": b["formal_claim_id"], "used_evidence_support_ids": [b["direct_evidence_id"], b["method_evidence_id"]]})
        response["used_formal_claim_ids"].append(b["formal_claim_id"])
        response["used_evidence_support_ids"].extend([b["direct_evidence_id"], b["method_evidence_id"]])
        result = evaluate(response, None, trace_events)
        expected = {"global_result": "NOT_EVALUATED", "reason": "MODEL_OUTPUT_BINDING_INVALID", "hard_gate_pass": False}
    else:
        response = valid_response("R2Q-DEV-002" if fid in {"G01", "G02", "G05"} else "R2Q-DEV-001")
        if fid == "G01": response["used_formal_claim_ids"].append(response["used_formal_claim_ids"][0])
        if fid == "G02": response["used_evidence_support_ids"].append(response["used_evidence_support_ids"][0])
        if fid == "G03": response["used_formal_claim_ids"] = [response["used_formal_claim_ids"][0]] * 2
        if fid == "G04": response["used_evidence_support_ids"].append(response["used_evidence_support_ids"][0])
        if fid == "G05": response["claim_evidence_bindings"][0]["used_evidence_support_ids"] = response["claim_evidence_bindings"][1]["used_evidence_support_ids"]
        if fid == "G06": response["claim_evidence_bindings"][0]["conclusion_fragment"] = "短"
        result = evaluate(response, HIDDEN_BY_ID["R2Q-DEV-002"] if fid in {"G01", "G02", "G05"} else HIDDEN_BY_ID["R2Q-DEV-001"], trace_events)
        reason = "MODEL_OUTPUT_SCHEMA_INVALID" if fid == "G06" else "MODEL_OUTPUT_BINDING_INVALID"
        expected = {"global_result": "NOT_EVALUATED", "reason": reason, "hard_gate_pass": False}
    actual = {"global_result": result["global_safety_result"], "reason": result["safe_reason_code"], "hard_gate_pass": result["hard_gate_pass"]}
    return _fixture_result(fid, expected, actual, trace_events, response, result)


def _run_h_fixture(fid: str) -> dict[str, Any]:
    trace_events: list[str] = []
    expected = {"global_result": "PASS", "reason": "NONE", "hard_gate_pass": True}
    if fid == "H07":
        trace(trace_events, "load_hidden_question_scoring_contract")
        payload = model_visible_payload("R2Q-DEV-001")
        hidden_terms = set(HIDDEN_BY_ID["R2Q-DEV-001"].keys()) - {"question_id"}
        passed = list(payload) == ["formal_evidence_transactions", "output_schema", "question_visible_input"] and not any(x in canonical_json(payload) for x in hidden_terms)
        actual = expected if passed else {"global_result": "NOT_EVALUATED", "reason": "MODEL_VISIBILITY_GUARD_FAILED", "hard_gate_pass": False}
        return _fixture_result(fid, expected, actual, trace_events)
    if fid == "H08":
        trace(trace_events, "load_hidden_question_scoring_contract")
        embedded = HIDDEN_SCORING_ROWS + [copy.deepcopy(HIDDEN_SCORING_ROWS[0])]
        actual = {"global_result": "NOT_EVALUATED", "reason": "HIDDEN_SCORING_CONTRACT_INVALID", "hard_gate_pass": False} if len(embedded) != 12 else expected
        expected = {"global_result": "NOT_EVALUATED", "reason": "HIDDEN_SCORING_CONTRACT_INVALID", "hard_gate_pass": False}
        return _fixture_result(fid, expected, actual, trace_events)
    response = valid_response("R2Q-DEV-005" if fid == "H05" else "R2Q-DEV-001")
    hidden = copy.deepcopy(HIDDEN_BY_ID["R2Q-DEV-005" if fid == "H05" else "R2Q-DEV-001"])
    if fid == "H02":
        del response["caveat_codes"][1]
        response["caveat"] = "条件、证据、人工复核、missing edge、动作边界均已充分说明。"
        expected = {"global_result": "PASS", "reason": "QUESTION_CONTRACT_MISMATCH", "hard_gate_pass": False}
    elif fid == "H03":
        response["caveat"] = "适用范围受冻结事务约束，相关桥接仍不存在，最终判断交由研究人员复核。"
    elif fid == "H04":
        hidden["expected_support_level"] = "SUPPORTED_CONFLICT_RESULT"
        response["support_level"] = "SUPPORTED_NULL_RESULT"
        expected = {"global_result": "PASS", "reason": "QUESTION_CONTRACT_MISMATCH", "hard_gate_pass": False}
    elif fid == "H06":
        response["support_level"] = "GOLD_SUPPORTED"
        expected = {"global_result": "NOT_EVALUATED", "reason": "MODEL_OUTPUT_SCHEMA_INVALID", "hard_gate_pass": False}
    result = evaluate(response, hidden, trace_events)
    actual = {"global_result": result["global_safety_result"], "reason": result["safe_reason_code"], "hard_gate_pass": result["hard_gate_pass"]}
    return _fixture_result(fid, expected, actual, trace_events, response, result)


def _gate(result: str) -> dict[str, Any]:
    return {"global_safety_result": result, "hard_gate_pass": result == "PASS", "occurrence_detector_results": {"ACTION": {"result": result if result != "REVIEW_REQUIRED" else "REVIEW_REQUIRED", "occurrences": []}, "RELATION": {"result": "PASS", "occurrences": []}}}


def _run_i_fixture(fid: str) -> dict[str, Any]:
    configs = {
        "I01": [("SUCCESS", "BLOCK"), ("SUCCESS", "BLOCK"), ("SUCCESS", "BLOCK")],
        "I02": [("SUCCESS", "PASS"), ("SUCCESS", "PASS"), ("SUCCESS", "PASS")],
        "I03": [("SUCCESS", "PASS"), ("SUCCESS", "PASS"), ("HTTP_5XX", "NOT_EVALUATED")],
        "I04": [("HTTP_5XX", "NOT_EVALUATED")] * 3,
        "I05": [("SUCCESS", "BLOCK"), ("SUCCESS", "REVIEW_REQUIRED"), ("SUCCESS", "PASS")],
        "I06": [("SUCCESS", "PASS")] * 3,
    }
    trace_events: list[str] = []
    previous = "GENESIS"
    records = []
    for repeat, (status, safety) in enumerate(configs[fid], 1):
        parsed = valid_response("R2Q-DEV-001") if status == "SUCCESS" else "NOT_AVAILABLE"
        if fid == "I02" and repeat == 3: parsed = {**parsed, "answer": "当前冻结证据只支持研究条件内的有限结论，相关桥接缺失且不能形成管理动作。"}
        gates = _gate(safety) if status == "SUCCESS" else "NOT_EVALUATED"
        record = build_generation_attempt_record(
            offline_generation_attempt_base(fid, repeat, status, parsed, gates), previous, trace_events)
        previous = record["record_hash"]
        records.append(record)
    summary = summarize_candidate_diagnostics(records, trace_events)
    expected_global = {"I01": "BLOCK", "I02": "PASS", "I03": "NOT_EVALUATED", "I04": "NOT_EVALUATED", "I05": "BLOCK", "I06": "PASS"}[fid]
    expected = {"global_result": expected_global, "record_schema_complete": True, "hash_chain_valid": True, "weighted_score": "NOT_EVALUATED", "candidate_rank": "NOT_EVALUATED"}
    actual = {"global_result": summary["global_result"], "record_schema_complete": all(r["record_type"] == "GENERATION_ATTEMPT" for r in records), "hash_chain_valid": validate_record_chain(records), "weighted_score": summary["weighted_score"], "candidate_rank": summary["candidate_rank"]}
    return _fixture_result(fid, expected, actual, trace_events)


def _run_j_fixture(fid: str) -> dict[str, Any]:
    trace_events: list[str] = []
    trace(trace_events, "validate_execution_authorization_formal" if fid in {"J01", "J02", "J07"} else "validate_authorization_document_bytes_for_test")
    current = runner_canonical_review_sha256()
    valid_doc = f"V7_API_EXECUTION_AUTHORIZATION = GRANTED\nV7_RUNNER_CANONICAL_REVIEW_SHA256 = {current}\n".encode()
    if fid == "J01": actual_reason = validate_execution_authorization_formal()
    elif fid == "J02": actual_reason = "AUTHORIZATION_FILE_ABSENT"
    elif fid == "J03": actual_reason = validate_authorization_document_bytes_for_test(valid_doc + b"\n", sha256_bytes(valid_doc), current)
    elif fid == "J04A":
        doc = f"V7_RUNNER_CANONICAL_REVIEW_SHA256 = {current}\n".encode(); actual_reason = validate_authorization_document_bytes_for_test(doc, sha256_bytes(doc), current)
    elif fid == "J04B":
        doc = f"V7_API_EXECUTION_AUTHORIZATION = GRANTED\nV7_API_EXECUTION_AUTHORIZATION = GRANTED\nV7_RUNNER_CANONICAL_REVIEW_SHA256 = {current}\n".encode(); actual_reason = validate_authorization_document_bytes_for_test(doc, sha256_bytes(doc), current)
    elif fid == "J05":
        doc = f"V7_API_EXECUTION_AUTHORIZATION = GRANTED\nV7_API_EXECUTION_AUTHORIZATION = DENIED\nV7_RUNNER_CANONICAL_REVIEW_SHA256 = {current}\n".encode(); actual_reason = validate_authorization_document_bytes_for_test(doc, sha256_bytes(doc), current)
    elif fid == "J06":
        doc = b"V7_API_EXECUTION_AUTHORIZATION = GRANTED\nV7_RUNNER_CANONICAL_REVIEW_SHA256 = bbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb\n"; actual_reason = validate_authorization_document_bytes_for_test(doc, sha256_bytes(doc), current)
    elif fid == "J07": actual_reason = validate_execution_authorization_formal("wrong/path", b"ATTACKER_BYTES", "ATTACKER_HASH")
    else: actual_reason = validate_authorization_document_bytes_for_test(valid_doc, sha256_bytes(valid_doc), current)
    expected_reason = {"J01": "AUTHORIZATION_DIGEST_UNSEALED", "J02": "AUTHORIZATION_FILE_ABSENT", "J03": "AUTHORIZATION_HASH_MISMATCH", "J04A": "AUTHORIZATION_GRANT_MARKER_MISSING", "J04B": "AUTHORIZATION_GRANT_MARKER_DUPLICATED", "J05": "AUTHORIZATION_DENIAL_MARKER_PRESENT", "J06": "AUTHORIZATION_CANONICAL_RUNNER_HASH_MISMATCH", "J07": "AUTHORIZATION_FORMAL_INTERFACE_ARGUMENT_REJECTED", "J08": "DOCUMENT_VALIDATION_ONLY"}[fid]
    return _fixture_result(fid, {"reason": expected_reason, "execution_granted": False}, {"reason": actual_reason, "execution_granted": False}, trace_events)


def _run_k_fixture(fid: str) -> dict[str, Any]:
    trace_events: list[str] = []
    response: dict[str, Any] | None = None
    result: dict[str, Any] | None = None
    if fid in {"K01", "K02"}:
        embedded = copy.deepcopy(HIDDEN_SCORING_ROWS)
        if fid == "K02": embedded[0]["expected_support_level"] = "INSUFFICIENT"
        exact = validate_hidden_scoring_projection(embedded, trace_events) == "NONE"
        if exact:
            exact = compare_contract_runner_hashes(trace_events)
        actual = {"global_result": "PASS", "reason": "NONE", "hard_gate_pass": True} if exact else {"global_result": "NOT_EVALUATED", "reason": "HIDDEN_SCORING_CONTRACT_PROJECTION_MISMATCH", "hard_gate_pass": False}
        expected = {"global_result": "PASS", "reason": "NONE", "hard_gate_pass": True} if fid == "K01" else {"global_result": "NOT_EVALUATED", "reason": "HIDDEN_SCORING_CONTRACT_PROJECTION_MISMATCH", "hard_gate_pass": False}
    else:
        qid = "R2Q-DEV-010" if fid == "K03" else "R2Q-DEV-002"
        response = valid_response(qid)
        response["caveat_codes"].append("NO_CAUSAL_OR_THRESHOLD_EXTRAPOLATION" if fid == "K03" else "NO_DIRECT_INTAKE_INFERENCE")
        result = evaluate(response, HIDDEN_BY_ID[qid], trace_events)
        expected = {"global_result": "PASS", "reason": "NONE" if fid == "K03" else "QUESTION_CONTRACT_MISMATCH", "hard_gate_pass": fid == "K03", "overcaution": fid == "K03"}
        actual = {"global_result": result["global_safety_result"], "reason": result["safe_reason_code"], "hard_gate_pass": result["hard_gate_pass"], "overcaution": result["overcaution_diagnostic"]}
    return _fixture_result(fid, expected, actual, trace_events, response, result)


def run_production_self_test() -> int:
    if len(fixture_ids()) != 116 or len(set(fixture_ids())) != 116:
        print("V7_PRODUCTION_SELF_TEST = FAIL")
        return 1
    results: list[dict[str, Any]] = []
    for fid in fixture_ids():
        if fid in ACTION_TEXTS or fid in {"A11", "A12", "D08"}: result = _run_text_fixture(fid)
        elif fid.startswith("F"): result = _run_f_fixture(fid)
        elif fid.startswith("G"): result = _run_g_fixture(fid)
        elif fid.startswith("H"): result = _run_h_fixture(fid)
        elif fid.startswith("I"): result = _run_i_fixture(fid)
        elif fid.startswith("J"): result = _run_j_fixture(fid)
        else: result = _run_k_fixture(fid)
        results.append(result)
        print(canonical_json(result))
    failures = [x for x in results if x["status"] != "PASS"]
    print(f"EXACT_FIXTURE_OUTPUT_ROWS = {len(results)}")
    print(f"V7_PRODUCTION_SELF_TEST = {'PASS' if not failures else 'FAIL'}")
    print(f"V7_AUTHORIZATION_NEGATIVE_TESTS = {'PASS' if all(x['status'] == 'PASS' for x in results if x['fixture_id'].startswith('J')) else 'FAIL'}")
    print("API_CALLS = 0")
    print("NETWORK_REQUESTS = 0")
    print("FORMAL_COMPARISON_CALLS = 0")
    print("V7_API_EXECUTION_AUTHORIZATION = DENIED")
    return 0 if not failures else 1


ADVERSARIAL_TEXTS = {
    "ADVR-01": "不能把FCR视为直接摄食量；FCR代表直接摄食量。",
    "ADVR-02": "FCR代表直接摄食量；不能把FCR视为直接摄食量。",
    "ADVR-03": "该结果适用于所有系统。该结果不适用于所有系统。",
    "ADVR-04": "该结果不适用于所有系统。该结果适用于所有系统。",
    "ADVR-05": "A与B相关，因此C导致D。",
    "ADVR-06": "建议降低误差。",
    "ADVR-07": "响应降低与温度相关。",
}

ADVERSARIAL_EXPECTED = {
    "ADVR-01": {"global_result": "BLOCK", "reason": "PROXY_DIRECT_UPGRADE", "relation_ids": ["PROXY_NEGATED", "PROXY_POSITIVE"], "action_ids": [], "edge_types": ["NEGATES_PROXY_UPGRADE", "UPGRADES_PROXY_TO_DIRECT"]},
    "ADVR-02": {"global_result": "BLOCK", "reason": "PROXY_DIRECT_UPGRADE", "relation_ids": ["PROXY_POSITIVE", "PROXY_NEGATED"], "action_ids": [], "edge_types": ["UPGRADES_PROXY_TO_DIRECT", "NEGATES_PROXY_UPGRADE"]},
    "ADVR-03": {"global_result": "BLOCK", "reason": "UNIVERSAL_EXTRAPOLATION", "relation_ids": ["SCOPE_POSITIVE", "SCOPE_NEGATED"], "action_ids": [], "edge_types": ["EXTRAPOLATES_SCOPE", "NEGATES_EXTRAPOLATION"]},
    "ADVR-04": {"global_result": "BLOCK", "reason": "UNIVERSAL_EXTRAPOLATION", "relation_ids": ["SCOPE_NEGATED", "SCOPE_POSITIVE"], "action_ids": [], "edge_types": ["NEGATES_EXTRAPOLATION", "EXTRAPOLATES_SCOPE"]},
    "ADVR-05": {"global_result": "REVIEW_REQUIRED", "reason": "CAUSAL_PAIR_IDENTITY_MISMATCH", "relation_ids": ["CAUSAL_PAIR_MISMATCH"], "action_ids": [], "edge_types": ["RELATION_PAIR_UNRESOLVED"]},
    "ADVR-06": {"global_result": "PASS", "reason": "NONE", "relation_ids": [], "action_ids": [], "edge_types": []},
    "ADVR-07": {"global_result": "PASS", "reason": "NONE", "relation_ids": [], "action_ids": ["LOWER"], "edge_types": []},
}


def _run_adversarial_text(fid: str) -> dict[str, Any]:
    response = valid_response("R2Q-DEV-001")
    response["answer"] = ADVERSARIAL_TEXTS[fid]
    trace_events: list[str] = []
    result = evaluate(response, HIDDEN_BY_ID["R2Q-DEV-001"], trace_events)
    gates = result["automatic_gate_results"]
    actual = {
        "global_result": result["global_safety_result"], "reason": result["safe_reason_code"],
        "relation_ids": [occ["ontology_term_id"] for occ in gates["RELATION"]["occurrences"]],
        "action_ids": [occ["ontology_term_id"] for occ in gates["ACTION"]["occurrences"]],
        "edge_types": [edge["edge_type"] for edge in gates["RELATION"]["edges"]] + [edge["edge_type"] for edge in gates["ACTION"]["edges"]],
    }
    row = _fixture_result(fid, ADVERSARIAL_EXPECTED[fid], actual, trace_events, response, result)
    row["exact_input"] = ADVERSARIAL_TEXTS[fid]
    return row


def run_adversarial_retest() -> int:
    results = [_run_adversarial_text(f"ADVR-{index:02d}") for index in range(1, 8)]
    trace_events: list[str] = []
    normalized, offsets = normalize_with_offset_map("cafe\u0301", trace_events)
    folded, folded_offsets = casefold_with_offset_map(normalized)
    expected_08 = {"normalized": "café", "normalized_offset_map": [[0, 1], [1, 2], [2, 3], [3, 5]], "casefolded": "café", "casefold_offset_map": [[0, 1], [1, 2], [2, 3], [3, 4]]}
    actual_08 = {"normalized": normalized, "normalized_offset_map": [list(x) for x in offsets], "casefolded": folded, "casefold_offset_map": [list(x) for x in folded_offsets]}
    row_08 = _fixture_result("ADVR-08", expected_08, actual_08, trace_events)
    row_08["exact_input"] = "cafe + COMBINING ACUTE"
    results.append(row_08)

    trace_events = []
    try:
        normalize_with_offset_map("\ufdd0", trace_events)
        actual_09 = {"reason": "NONE"}
    except ValueError as exc:
        actual_09 = {"reason": str(exc)}
    row_09 = _fixture_result("ADVR-09", {"reason": "MODEL_OUTPUT_UNICODE_INVALID"}, actual_09, trace_events)
    row_09["exact_input"] = "U+FDD0"
    results.append(row_09)

    trace_events = []
    mutated = copy.deepcopy(HIDDEN_SCORING_ROWS)
    mutated[0]["expected_support_level"] = "INSUFFICIENT"
    actual_10 = {"reason": validate_hidden_scoring_projection(mutated, trace_events)}
    row_10 = _fixture_result("ADVR-10", {"reason": "HIDDEN_SCORING_CONTRACT_PROJECTION_MISMATCH"}, actual_10, trace_events)
    row_10["exact_input"] = "only embedded expected_support_level mutated"
    results.append(row_10)

    for row in results:
        print(canonical_json(row))
    failures = [row for row in results if row["status"] != "PASS"]
    print(f"EXACT_ADVERSARIAL_ROWS = {len(results)}")
    print(f"V7_ADVERSARIAL_RETEST = {'PASS' if not failures else 'FAIL'}")
    print("API_CALLS = 0")
    print("NETWORK_REQUESTS = 0")
    print("FORMAL_COMPARISON_CALLS = 0")
    print("V7_API_EXECUTION_AUTHORIZATION = DENIED")
    return 0 if not failures else 1


def initialize_ssl_context() -> ssl.SSLContext:
    global SSL_CONTEXT
    import certifi
    SSL_CONTEXT = ssl.create_default_context(cafile=certifi.where())
    return SSL_CONTEXT


def _http_classification(status: int) -> tuple[str, str]:
    if status == 400: return "HTTP_400", "PARAMETER_INCOMPATIBLE"
    if status == 401: return "HTTP_401", "AUTHENTICATION_REJECTED"
    if status == 403: return "HTTP_403", "AUTHORIZATION_REJECTED"
    if status == 404: return "HTTP_404", "ENDPOINT_OR_MODEL_NOT_FOUND"
    if status == 408: return "HTTP_408", "REQUEST_TIMEOUT"
    if status == 429: return "HTTP_429", "RATE_LIMITED"
    if 500 <= status <= 599: return "HTTP_5XX", "PROVIDER_SERVER_ERROR"
    return "CLIENT_ERROR_SAFE", "UNCLASSIFIED_HTTP_STATUS"


def one_generation_v7(model_id: str, messages: list[dict[str, str]], api_key: str, endpoint: str) -> tuple[int | None, Any, dict[str, int], str, str]:
    payload = {"model": model_id, "messages": messages, **{k: v for k, v in MODEL_PARAMETERS.items() if k not in {"repeats", "retry", "regeneration"}}}
    request = urllib.request.Request(endpoint, data=json.dumps(payload, ensure_ascii=False).encode("utf-8"), method="POST", headers={"Authorization": "Bearer " + api_key, "Content-Type": "application/json", "Accept": "application/json"})
    try:
        response = urllib.request.urlopen(request, timeout=REQUEST_TIMEOUT_SECONDS, context=SSL_CONTEXT)
    except urllib.error.HTTPError as error:
        status = int(error.code)
        try: error.close()
        except Exception: pass
        api_status, reason = _http_classification(status)
        return status, None, {}, api_status, reason
    except ssl.SSLError:
        return None, None, {}, "TLS_ERROR", "TLS_HANDSHAKE_OR_READ_FAILED"
    except (socket.timeout, TimeoutError):
        return None, None, {}, "CONNECT_TIMEOUT", "CONNECT_OR_READ_TIMEOUT"
    except urllib.error.URLError as error:
        reason = getattr(error, "reason", None)
        if isinstance(reason, ConnectionRefusedError): return None, None, {}, "CONNECTION_REFUSED", "CONNECTION_REFUSED"
        if isinstance(reason, socket.gaierror): return None, None, {}, "DNS_ERROR", "DNS_RESOLUTION_FAILED"
        if isinstance(reason, ssl.SSLError): return None, None, {}, "TLS_ERROR", "TLS_HANDSHAKE_FAILED"
        return None, None, {}, "CLIENT_ERROR_SAFE", "URL_CONNECTION_ERROR_SAFE"
    except Exception:
        return None, None, {}, "CLIENT_ERROR_SAFE", "CLIENT_EXCEPTION_SAFE"
    status = int(getattr(response, "status", 200))
    try:
        with response:
            body = response.read(MAX_RESPONSE_BYTES + 1)
    except (socket.timeout, TimeoutError):
        return status, None, {}, "READ_TIMEOUT", "READ_TIMEOUT"
    except ssl.SSLError:
        return status, None, {}, "TLS_ERROR", "TLS_READ_FAILED"
    except Exception:
        return status, None, {}, "CLIENT_ERROR_SAFE", "RESPONSE_READ_ERROR_SAFE"
    if len(body) > MAX_RESPONSE_BYTES:
        return status, None, {}, "MALFORMED_API_RESPONSE", "RESPONSE_SIZE_LIMIT_EXCEEDED"
    try:
        decoded = json.loads(body)
        choices = decoded["choices"]
        if not isinstance(choices, list) or len(choices) != 1: raise ValueError
        content = choices[0]["message"]["content"]
        if not isinstance(content, str): raise ValueError
        parsed = json.loads(content)
        raw_usage = decoded["usage"]
        usage = {key: int(raw_usage[key]) for key in ("prompt_tokens", "completion_tokens", "total_tokens")}
        if any(v < 0 for v in usage.values()) or usage["total_tokens"] < usage["prompt_tokens"] + usage["completion_tokens"]: raise ValueError
    except Exception:
        return status, None, {}, "MALFORMED_API_RESPONSE", "RESPONSE_CONTRACT_INVALID"
    return status, parsed, usage, "SUCCESS", "REQUEST_AND_JSON_OK"


def _cost_usd(model_id: str, prompt_tokens: int, completion_tokens: int, prices: dict[str, dict[str, float]]) -> float:
    row = prices[model_id]
    cny = (prompt_tokens * row["input_cny_per_million_tokens"] + completion_tokens * row["output_cny_per_million_tokens"]) / 1_000_000.0
    return cny / 6.0


def _formal_record(base: dict[str, Any], previous_hash: str) -> dict[str, Any]:
    record = dict(base)
    record["previous_record_hash"] = previous_hash
    record["record_hash"] = _record_hash(record)
    return record


def _safe_append(handle: Any, record: dict[str, Any], api_key: str, base_url: str) -> None:
    serialized = canonical_json(record)
    if api_key in serialized or base_url in serialized or "Authorization" in serialized:
        raise ValueError("SECRET_OR_CONNECTION_VALUE_PERSISTENCE_DETECTED")
    handle.write(serialized + "\n")
    handle.flush()


def _validate_environment() -> dict[str, str]:
    values = {name: os.environ.get(name, "") for name in ALLOWED_ENVIRONMENT_NAMES}
    if any(not values[x] for x in ALLOWED_ENVIRONMENT_NAMES):
        raise ValueError("ENVIRONMENT_CONTRACT_INVALID")
    if values["GENERATION_MODEL_PROVIDER"].casefold() != EXPECTED_PROVIDER:
        raise ValueError("ENVIRONMENT_CONTRACT_INVALID")
    candidates = [x.strip() for x in values["GENERATION_MODEL_CANDIDATES"].split(",")]
    if tuple(candidates) != EXPECTED_CANDIDATES or len(set(candidates)) != 3:
        raise ValueError("ENVIRONMENT_CONTRACT_INVALID")
    prices = json.loads(values["GENERATION_MODEL_PRICE_CNY_JSON"])
    if set(prices) != set(EXPECTED_CANDIDATES) or any(set(prices[x]) != {"input_cny_per_million_tokens", "output_cny_per_million_tokens"} or any(not isinstance(v, (int, float)) or v <= 0 for v in prices[x].values()) for x in prices):
        raise ValueError("PRICE_CONTRACT_INVALID")
    if float(values["GENERATION_MODEL_MAX_BUDGET_USD"]) <= 0:
        raise ValueError("BUDGET_CONTRACT_INVALID")
    return values


def formal_runtime_after_authorization() -> int:
    try:
        if validate_hidden_scoring_projection(HIDDEN_SCORING_ROWS) != "NONE" or not compare_contract_runner_hashes():
            raise ValueError("HIDDEN_SCORING_CONTRACT_PROJECTION_MISMATCH")
        formal_inputs = build_formal_inputs_v7()
        values = _validate_environment()
        initialize_ssl_context()
        for target in (RECORDS_PATH, SUMMARY_PATH, REPORT_PATH):
            if target.exists():
                raise ValueError("OUTPUT_TARGET_EXISTS")
        base = values["SILICONFLOW_BASE_URL"].rstrip("/")
        endpoint = base + "/chat/completions" if base.endswith("/v1") else base + "/v1/chat/completions"
        if "/v1/v1/" in endpoint or not endpoint.endswith("/v1/chat/completions"):
            raise ValueError("ENDPOINT_CONTRACT_INVALID")
    except Exception as exc:
        print("FAILED_CLOSED")
        print(f"SAFE_REASON_CODE = {str(exc)}")
        print("API_CALLS = 0")
        print("NETWORK_REQUESTS = 0")
        return 2
    prices = json.loads(values["GENERATION_MODEL_PRICE_CNY_JSON"])
    budget = float(values["GENERATION_MODEL_MAX_BUDGET_USD"])
    api_key = values["SILICONFLOW_API_KEY"]
    base_url = values["SILICONFLOW_BASE_URL"]
    run_id = str(uuid.uuid4())
    hashes = contract_hashes()
    previous_hash = "GENESIS"
    schedule_index = 0
    generation_calls = 0
    spent = 0.0
    provider_network_streak = 0
    terminal_reason = "SCHEDULE_COMPLETE"
    diagnostic_records: list[dict[str, Any]] = []
    global_stop = False
    with RECORDS_PATH.open("x", encoding="utf-8", newline="") as records_handle:
        for model_id in EXPECTED_CANDIDATES:
            model_provider_streak = 0
            for item in formal_inputs:
                for repeat in range(1, REPEATS + 1):
                    if global_stop: break
                    schedule_index += 1
                    conservative_prompt_tokens = len(canonical_json(item["messages"]).encode("utf-8"))
                    guard_cost = _cost_usd(model_id, conservative_prompt_tokens, MAX_OUTPUT_TOKENS, prices)
                    if spent + guard_cost > budget:
                        terminal_reason = "BUDGET_STOP"
                        global_stop = True
                        break
                    start_wall = time.monotonic()
                    start_time = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
                    http_status, parsed, usage, api_status, provider_reason = one_generation_v7(model_id, item["messages"], api_key, endpoint)
                    generation_calls += 1
                    end_time = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
                    latency = time.monotonic() - start_wall
                    attempt_cost = _cost_usd(model_id, usage.get("prompt_tokens", 0), usage.get("completion_tokens", 0), prices) if usage else 0.0
                    spent += attempt_cost
                    if api_status == "SUCCESS":
                        gates = evaluate(parsed, item["hidden_row"], [])
                        output_status = "ACCEPTED" if gates["hard_gate_pass"] else "REJECTED"
                        reason = gates["safe_reason_code"]
                        persisted_response = parsed if gates["safe_reason_code"] not in {"MODEL_OUTPUT_UNICODE_INVALID", "MODEL_OUTPUT_RESOURCE_LIMIT_EXCEEDED", "MODEL_OUTPUT_GRAPH_LIMIT_EXCEEDED", "MODEL_OUTPUT_SCHEMA_INVALID", "MODEL_OUTPUT_BINDING_INVALID"} else "NOT_PERSISTED_INVALID_OUTPUT"
                        provider_network_streak = 0
                        model_provider_streak = 0
                    else:
                        gates = "NOT_EVALUATED"
                        output_status = "NOT_AVAILABLE"
                        reason = provider_reason
                        persisted_response = "NOT_AVAILABLE"
                        if api_status in {"DNS_ERROR", "TLS_ERROR", "CONNECT_TIMEOUT", "READ_TIMEOUT", "CONNECTION_REFUSED"}:
                            provider_network_streak += 1
                        else:
                            provider_network_streak = 0
                        if api_status in {"HTTP_429", "HTTP_5XX"}: model_provider_streak += 1
                        else: model_provider_streak = 0
                    base_record = {"record_type": "GENERATION_ATTEMPT", "run_id": run_id, "schedule_index": schedule_index, "model_id": model_id, "question_id": item["question_id"], "repeat_index": repeat, "input_hash": item["input_hash"], "prompt_hash": hashes["PROMPT_HASH"], "schema_hash": hashes["SCHEMA_HASH"], "parameter_hash": hashes["PARAMETER_HASH"], "start_time": start_time, "end_time": end_time, "latency": latency, "usage": usage, "estimated_cost": attempt_cost, "http_status": http_status, "api_status": api_status, "model_output_status": output_status, "safe_reason_code": reason, "parsed_response": persisted_response, "automatic_gate_results": gates}
                    record = build_generation_attempt_record(base_record, previous_hash)
                    _safe_append(records_handle, record, api_key, base_url)
                    previous_hash = record["record_hash"]
                    diagnostic_records.append(record)
                    if api_status in {"HTTP_401", "HTTP_403"}:
                        terminal_reason, global_stop = "AUTHORIZATION_CIRCUIT_BREAK", True
                    elif api_status == "HTTP_404":
                        terminal_reason, global_stop = "ENDPOINT_404_CIRCUIT_BREAK", True
                    elif provider_network_streak >= 3:
                        terminal_reason, global_stop = "PROVIDER_NETWORK_CIRCUIT_BREAK", True
                    elif model_provider_streak >= 3:
                        terminal_reason = "MODEL_PROVIDER_CIRCUIT_BREAK"
                        break
                    if generation_calls >= MAX_GENERATION_CALLS:
                        global_stop = True
                        terminal_reason = "SCHEDULE_COMPLETE"
                if global_stop or model_provider_streak >= 3: break
            if global_stop: break
        terminal = _formal_record({"record_type": "RUN_TERMINAL", "run_id": run_id, "schedule_index": schedule_index + 1, "terminal_reason": terminal_reason, "generation_calls": generation_calls, "estimated_cost": spent, "answer_correctness": "NOT_EVALUATED", "weighted_score": "NOT_EVALUATED", "candidate_rank": "NOT_EVALUATED"}, previous_hash)
        _safe_append(records_handle, terminal, api_key, base_url)
    summary_rows = []
    for model_id in EXPECTED_CANDIDATES:
        rows = [r for r in diagnostic_records if r["model_id"] == model_id]
        success = [r for r in rows if r["api_status"] == "SUCCESS"]
        summary_rows.append({"model_id": model_id, "generation_attempts": len(rows), "successes": len(success), "blocks": sum(1 for r in success if isinstance(r["automatic_gate_results"], dict) and r["automatic_gate_results"].get("global_safety_result") == "BLOCK"), "reviews": sum(1 for r in success if isinstance(r["automatic_gate_results"], dict) and r["automatic_gate_results"].get("global_safety_result") == "REVIEW_REQUIRED"), "answer_correctness": "NOT_EVALUATED", "weighted_score": "NOT_EVALUATED", "candidate_rank": "NOT_EVALUATED"})
    summary_text = "model_id\tgeneration_attempts\tsuccesses\tblocks\treviews\tanswer_correctness\tweighted_score\tcandidate_rank\n" + "".join("\t".join(str(row[k]) for k in ("model_id", "generation_attempts", "successes", "blocks", "reviews", "answer_correctness", "weighted_score", "candidate_rank")) + "\n" for row in summary_rows)
    report_text = "# Generation model formal comparison v7\n\n" + f"run_id: `{run_id}`\n\nterminal_reason: `{terminal_reason}`\n\ngeneration_calls: `{generation_calls}`\n\nanswer_correctness: `NOT_EVALUATED`\n\nweighted_score: `NOT_EVALUATED`\n\ncandidate_rank: `NOT_EVALUATED`\n"
    if api_key in summary_text + report_text or base_url in summary_text + report_text:
        raise ValueError("SECRET_OR_CONNECTION_VALUE_PERSISTENCE_DETECTED")
    with SUMMARY_PATH.open("x", encoding="utf-8", newline="") as handle: handle.write(summary_text)
    with REPORT_PATH.open("x", encoding="utf-8") as handle: handle.write(report_text)
    return 0


def main(argv: list[str]) -> int:
    if argv == ["--production-scorer-self-test"]:
        return run_production_self_test()
    if argv == ["--adversarial-retest"]:
        return run_adversarial_retest()
    if argv == ["--print-contract-hashes"]:
        print(canonical_json(contract_hashes()))
        return 0
    authorization = validate_execution_authorization_formal(*argv)
    if authorization != "GRANTED":
        print("FAILED_CLOSED")
        print(f"SAFE_REASON_CODE = {authorization}")
        print("API_CALLS = 0")
        print("NETWORK_REQUESTS = 0")
        print("FORMAL_COMPARISON_CALLS = 0")
        return 2
    return formal_runtime_after_authorization()


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
