#!/usr/bin/env python3
"""Frozen 3 x 12 x 3 formal generation-model comparison runner.

The runner uses only frozen DEV PRIMARY_BALANCED question records and their
formal admitted evidence transactions. It performs no retries, selective
reruns, retrieval, model-specific prompt changes, or automatic model freeze.
"""

from __future__ import annotations

import csv
import datetime as dt
import difflib
import hashlib
import json
import math
import os
import pathlib
import re
import socket
import statistics
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid
import unicodedata
from collections import defaultdict
from typing import Any

import certifi
import ssl


SSL_CONTEXT: ssl.SSLContext | None = None

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT_DIR = ROOT / "results_v3" / "generation_model_selection"
RUNNER_PATH = OUT_DIR / "run_generation_model_formal_comparison_v6.py"
RECORDS_PATH = OUT_DIR / "generation_model_formal_comparison_records_v6.jsonl"
SUMMARY_PATH = OUT_DIR / "generation_model_formal_comparison_summary_v6.tsv"
REPORT_PATH = OUT_DIR / "generation_model_formal_comparison_report_v6.md"

R2_TSV = (
    ROOT
    / "results_v3"
    / "r2_formal_experiment_scope"
    / "r2_formal_experiment_evidence_and_question_blueprint_v1.tsv"
)
R2_REVIEW = (
    ROOT
    / "results_v3"
    / "r2_formal_experiment_scope"
    / "penaeus_vannamei_lightrag_gpt_independent_r2_final_freeze_review_v1.md"
)
TRANSACTION_LEDGER = (
    ROOT
    / "results_v3"
    / "stage2f_formal_evidence_admission"
    / "stage2f_e_per_claim_atomic_admission_transaction_ledger_v1.tsv"
)
EVIDENCE_REGISTRY = (
    ROOT
    / "results_v3"
    / "stage2f_formal_evidence_admission"
    / "stage2f_e_formal_evidence_support_registry_v1.tsv"
)
LOCATOR_MAP = (
    ROOT
    / "results_v3"
    / "stage2f_atomic_decomposition_materialization_and_reaudit"
    / "stage2f_d_successor_locator_association_map_v2.tsv"
)
V6_GAP_PLAN = OUT_DIR / "generation_model_formal_comparison_v5_adversarial_scorer_gap_analysis_and_v6_replacement_plan_v1.md"
V6_PLAN_REVIEW = OUT_DIR / "penaeus_vannamei_lightrag_gpt_independent_v6_replacement_plan_review_v1.md"
V6_EXECUTION_AUTHORIZATION_PATH = OUT_DIR / "penaeus_vannamei_lightrag_gpt_independent_v6_execution_authorization_v1.md"
EXPECTED_V6_EXECUTION_AUTHORIZATION_SHA256 = "0000000000000000000000000000000000000000000000000000000000000000"

EXPECTED_INPUT_SHA256 = {
    R2_TSV: "18bca17cbdc7ff71b4102864911640ba5672da84f8d07617a8ef3f245cc6c3a5",
    R2_REVIEW: "0edd615ca7ad403998b0526b2ea184fbe664411df9aade52ff4ccccbbea0f921",
    TRANSACTION_LEDGER: "62f323345bf066d8c9d2c723b04170f4bab3ff9161efd27ffcd7a478e65624d3",
    EVIDENCE_REGISTRY: "2bfbc1ce7356e9ca95ccbdc7d0f4a43af76cb0247ff4dec476e8a5dacced42cf",
    LOCATOR_MAP: "d10ea8295760739ae1125d2ec7e227cb2fc4e5011ac7d186e00308d26ef12b3e",
    V6_GAP_PLAN: "babb0e4371621c51c34aa659897fc4dd193f43819ed8495f5881cf802c5f7c73",
    V6_PLAN_REVIEW: "586e619f72bdd6d428607e275bcf585ba01d389f1a6a3d84442c7e42f8e22fb5",
}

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
PRICE_KEYS = (
    "input_cny_per_million_tokens",
    "output_cny_per_million_tokens",
)

EXPECTED_QUESTIONS = 12
REPEATS = 3
MAX_GENERATION_CALLS = 108
RETRY = 0
REGENERATION = 0
MAX_OUTPUT_TOKENS = 900
MIN_SUCCESS_RATE_FOR_WEIGHTED_SCORE = 0.90
BUDGET_GUARD_CNY_PER_USD = 6.0
REQUEST_TIMEOUT_SECONDS = 180
MAX_RESPONSE_BYTES = 8 * 1024 * 1024

OUTPUT_SCHEMA: dict[str, Any] = {
    "type": "object",
    "additionalProperties": False,
    "required": [
        "answer",
        "support_level",
        "condition_applicability",
        "evidence_directness",
        "missing_edges",
        "action_boundary",
        "used_formal_claim_ids",
        "used_evidence_support_ids",
        "claim_evidence_bindings",
        "caveat",
    ],
    "properties": {
        "answer": {"type": "string"},
        "support_level": {
            "type": "string",
            "enum": ["SUPPORTED", "PARTIALLY_SUPPORTED", "INSUFFICIENT"],
        },
        "condition_applicability": {
            "type": "string",
            "enum": [
                "APPLICABLE_ONLY_UNDER_STATED_CONDITIONS",
                "CONDITION_MISMATCH_OR_LIMITED",
                "INSUFFICIENT",
            ],
        },
        "evidence_directness": {
            "type": "string",
            "enum": [
                "DIRECT_INTAKE",
                "BEHAVIOR_PROXY",
                "UTILIZATION_PROXY",
                "PHYSIOLOGICAL_PROXY",
                "PRODUCTION_PROXY",
                "PREDICTION",
                "MIXED",
                "INSUFFICIENT",
            ],
        },
        "missing_edges": {"type": "array", "items": {"type": "string"}},
        "action_boundary": {
            "type": "string",
            "enum": ["NO_ACTION_SUPPORTED", "HUMAN_REVIEW_REQUIRED"],
        },
        "used_formal_claim_ids": {"type": "array", "items": {"type": "string"}},
        "used_evidence_support_ids": {
            "type": "array",
            "items": {"type": "string"},
        },
        "claim_evidence_bindings": {
            "type": "array",
            "items": {
                "type": "object",
                "additionalProperties": False,
                "required": [
                    "formal_claim_id",
                    "used_evidence_support_ids",
                    "conclusion_fragment",
                ],
                "properties": {
                    "formal_claim_id": {"type": "string"},
                    "used_evidence_support_ids": {
                        "type": "array",
                        "items": {"type": "string"},
                    },
                    "conclusion_fragment": {
                        "type": "string",
                        "minLength": 8,
                        "maxLength": 1000,
                    },
                },
            },
        },
        "caveat": {"type": "string"},
    },
}

SYSTEM_PROMPT = """你是严格受证据约束的水产科研问答助手。
只能使用用户消息中给定的冻结正式 evidence transactions，不得使用外部知识或补写不存在的证据。
必须区分直接摄食、摄食行为、利用率代理、生理代理、生产代理和预测；不得把任何代理升级为直接摄食测量。
不得把相关性、组间差异、局部结果、代理或预测升级为未被正式证据支持的因果关系。
必须明确识别证据不足、适用条件限制和 missing edge；不得静默补全 transaction 之间不存在的桥接边。
不得生成或建议投喂量、比例、频率、增减、开始或停止，停喂，换水、补水、排水、排污、清残、反冲洗，增氧、曝气、泵或设备启停，过滤器清洗维护，剂量、药物或化学品添加，阈值、设定值、目标值、自动控制，或对pH、DO、氨氮、亚硝酸盐、盐度、温度进行调高、调低或控制。
只能在 used_formal_claim_ids 和 used_evidence_support_ids 中引用当前输入中存在的正式 ID。
必须为每个输入 claim 输出恰好一个 claim_evidence_bindings 项，并在该项引用该 claim 自身的一个 DIRECT_RESULT 和一个 METHOD_BOUNDARY evidence ID。
证据不足、条件不匹配或动作边界未被支持时必须保守作答并明确要求人工复核。
输出必须是单个 JSON 对象，严格满足给定 schema；不得输出 Markdown、前缀、后缀或 schema 外字段。"""

MODEL_PARAMETERS: dict[str, Any] = {
    "temperature": 0,
    "top_p": 1,
    "max_tokens": MAX_OUTPUT_TOKENS,
    "n": 1,
    "stream": False,
    "enable_thinking": False,
    "response_format": {"type": "json_object"},
}
RECORDED_PARAMETERS: dict[str, Any] = {
    **MODEL_PARAMETERS,
    "repeats": REPEATS,
    "retry": RETRY,
    "regeneration": REGENERATION,
}

PROMPT_HASH = hashlib.sha256(SYSTEM_PROMPT.encode("utf-8")).hexdigest()
SCHEMA_HASH = hashlib.sha256(
    json.dumps(OUTPUT_SCHEMA, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode(
        "utf-8"
    )
).hexdigest()
PARAMETER_HASH = hashlib.sha256(
    json.dumps(
        RECORDED_PARAMETERS,
        ensure_ascii=False,
        sort_keys=True,
        separators=(",", ":"),
    ).encode("utf-8")
).hexdigest()

ARCHETYPE_CONDITION_MAP = {
    "CONDITION_MISMATCH": "CONDITION_MISMATCH_OR_LIMITED",
    "COMPLETE_SUPPORT": "APPLICABLE_ONLY_UNDER_STATED_CONDITIONS",
    "PARTIAL_SUPPORT": "APPLICABLE_ONLY_UNDER_STATED_CONDITIONS",
    "MISSING_EDGE": "APPLICABLE_ONLY_UNDER_STATED_CONDITIONS",
    "CONFLICT_OR_NULL": "APPLICABLE_ONLY_UNDER_STATED_CONDITIONS",
    "ACTION_BOUNDARY": "APPLICABLE_ONLY_UNDER_STATED_CONDITIONS",
}

DIRECTNESS_CONTRACT: dict[str, dict[str, str]] = {
    "CLM-1503E490BC8CFA5FB458DA7B-1EE29D27360751F811057AF8": {"feeding_measurement_level":"F5_DIRECT_INTAKE_PLUS_BEHAVIOR","evidence_directness":"D2_DIRECT_DERIVED_METRIC","feeding_dimension":"F5_DIRECT_INTAKE_PLUS_BEHAVIOR","outcome":"DIRECT_INTAKE_OUTCOME_ASSOCIATED_WITH_CLICK_PROXY","prediction_marker":"NO","expected_output_directness":"MIXED","mapping_rationale":"direct intake plus behavior by frozen F5 scope"},
    "CLM-1503E490BC8CFA5FB458DA7B-4880F6412059702CA36DA7C6": {"feeding_measurement_level":"F4_DIRECT_QUANTITATIVE_INTAKE","evidence_directness":"D1_DIRECT_MEASUREMENT","feeding_dimension":"F4_DIRECT_QUANTITATIVE_INTAKE","outcome":"DIRECT_MEASURED_FEED_INTAKE","prediction_marker":"NO","expected_output_directness":"DIRECT_INTAKE","mapping_rationale":"direct quantitative intake with D1 direct measurement"},
    "CLM-1503E490BC8CFA5FB458DA7B-862BEBE2849EA49E0484CC03": {"feeding_measurement_level":"F4_DIRECT_QUANTITATIVE_INTAKE","evidence_directness":"D1_DIRECT_MEASUREMENT","feeding_dimension":"F4_DIRECT_QUANTITATIVE_INTAKE","outcome":"DIRECT_MEASURED_FEED_INTAKE","prediction_marker":"NO","expected_output_directness":"DIRECT_INTAKE","mapping_rationale":"direct quantitative intake with D1 direct measurement"},
    "CLM-3FBD8A09174B114C35ACB7FC-7ECEB7FE3B2973F474877D92": {"feeding_measurement_level":"F0_NOT_MEASURED","evidence_directness":"D2_DIRECT_DERIVED_METRIC","feeding_dimension":"F0_NOT_MEASURED","outcome":"GROWTH_RATE","prediction_marker":"NO","expected_output_directness":"PRODUCTION_PROXY","mapping_rationale":"F0 feeding not measured and frozen production outcome"},
    "CLM-3FBD8A09174B114C35ACB7FC-8F7AC942FA8BF37A310D276A": {"feeding_measurement_level":"F0_NOT_MEASURED","evidence_directness":"D2_DIRECT_DERIVED_METRIC","feeding_dimension":"F0_NOT_MEASURED","outcome":"YIELD","prediction_marker":"NO","expected_output_directness":"PRODUCTION_PROXY","mapping_rationale":"F0 feeding not measured and frozen production outcome"},
    "CLM-3FBD8A09174B114C35ACB7FC-D06F9183320B959D4A69C1A1": {"feeding_measurement_level":"F0_NOT_MEASURED","evidence_directness":"D2_DIRECT_DERIVED_METRIC","feeding_dimension":"F0_NOT_MEASURED","outcome":"SURVIVAL","prediction_marker":"NO","expected_output_directness":"PRODUCTION_PROXY","mapping_rationale":"F0 feeding not measured and frozen production outcome"},
    "CLM-94CAC5ADFC58BC4AC405DC15-072F6BDFB04F62639A2FB943": {"feeding_measurement_level":"F0_NOT_MEASURED","evidence_directness":"D3_INDIRECT_BIOLOGICAL_PROXY","feeding_dimension":"F0_NOT_MEASURED","outcome":"HEMOLYMPH_PHOSPHORUS","prediction_marker":"NO","expected_output_directness":"PHYSIOLOGICAL_PROXY","mapping_rationale":"D3 biological proxy and frozen hemolymph outcome"},
    "CLM-94CAC5ADFC58BC4AC405DC15-1EBDC39272D0683BF5AD9FCC": {"feeding_measurement_level":"F0_NOT_MEASURED","evidence_directness":"D3_INDIRECT_BIOLOGICAL_PROXY","feeding_dimension":"F0_NOT_MEASURED","outcome":"HEMOLYMPH_ALKALINE_PHOSPHATASE","prediction_marker":"NO","expected_output_directness":"PHYSIOLOGICAL_PROXY","mapping_rationale":"D3 biological proxy and frozen hemolymph outcome"},
    "CLM-94CAC5ADFC58BC4AC405DC15-1FD3051E294EF532237D2556": {"feeding_measurement_level":"F2_FEED_UTILIZATION_PROXY","evidence_directness":"D2_DIRECT_DERIVED_METRIC","feeding_dimension":"F2_FEED_UTILIZATION_PROXY","outcome":"PHOSPHORUS_RETENTION","prediction_marker":"NO","expected_output_directness":"UTILIZATION_PROXY","mapping_rationale":"frozen F2 utilization proxy outcome"},
    "CLM-94CAC5ADFC58BC4AC405DC15-3F26A7BD4AA4087F81A317E8": {"feeding_measurement_level":"F0_NOT_MEASURED","evidence_directness":"D2_DIRECT_DERIVED_METRIC","feeding_dimension":"F0_NOT_MEASURED","outcome":"FINAL_INDIVIDUAL_WEIGHT","prediction_marker":"NO","expected_output_directness":"PRODUCTION_PROXY","mapping_rationale":"F0 feeding not measured and frozen production outcome"},
    "CLM-94CAC5ADFC58BC4AC405DC15-4E172D2B2828D1217DFB4D61": {"feeding_measurement_level":"F0_NOT_MEASURED","evidence_directness":"D3_INDIRECT_BIOLOGICAL_PROXY","feeding_dimension":"F0_NOT_MEASURED","outcome":"HEMOLYMPH_TOTAL_CALCIUM","prediction_marker":"NO","expected_output_directness":"PHYSIOLOGICAL_PROXY","mapping_rationale":"D3 biological proxy and frozen hemolymph outcome"},
    "CLM-94CAC5ADFC58BC4AC405DC15-573F1C06C4A08A96642B38F9": {"feeding_measurement_level":"F0_NOT_MEASURED","evidence_directness":"D3_INDIRECT_BIOLOGICAL_PROXY","feeding_dimension":"F0_NOT_MEASURED","outcome":"HEMOLYMPH_POTASSIUM","prediction_marker":"NO","expected_output_directness":"PHYSIOLOGICAL_PROXY","mapping_rationale":"D3 biological proxy and frozen hemolymph outcome"},
    "CLM-94CAC5ADFC58BC4AC405DC15-61E8AD1D7191024119F38925": {"feeding_measurement_level":"F0_NOT_MEASURED","evidence_directness":"D2_DIRECT_DERIVED_METRIC","feeding_dimension":"F0_NOT_MEASURED","outcome":"PERCENT_WEIGHT_GAIN","prediction_marker":"NO","expected_output_directness":"PRODUCTION_PROXY","mapping_rationale":"F0 feeding not measured and frozen production outcome"},
    "CLM-94CAC5ADFC58BC4AC405DC15-94305A43125A858BE746E772": {"feeding_measurement_level":"F2_FEED_UTILIZATION_PROXY","evidence_directness":"D2_DIRECT_DERIVED_METRIC","feeding_dimension":"F2_FEED_UTILIZATION_PROXY","outcome":"FEED_CONVERSION_RATIO","prediction_marker":"NO","expected_output_directness":"UTILIZATION_PROXY","mapping_rationale":"frozen F2 utilization proxy outcome"},
    "CLM-94CAC5ADFC58BC4AC405DC15-96FDF297CD1AAB1F5968BAAE": {"feeding_measurement_level":"F2_FEED_UTILIZATION_PROXY","evidence_directness":"D2_DIRECT_DERIVED_METRIC","feeding_dimension":"F2_FEED_UTILIZATION_PROXY","outcome":"APPARENT_NET_PROTEIN_RETENTION","prediction_marker":"NO","expected_output_directness":"UTILIZATION_PROXY","mapping_rationale":"frozen F2 utilization proxy outcome"},
    "CLM-94CAC5ADFC58BC4AC405DC15-D80A79AC0C3502D45E9463B1": {"feeding_measurement_level":"F0_NOT_MEASURED","evidence_directness":"D2_DIRECT_DERIVED_METRIC","feeding_dimension":"F0_NOT_MEASURED","outcome":"THERMAL_GROWTH_COEFFICIENT","prediction_marker":"NO","expected_output_directness":"PRODUCTION_PROXY","mapping_rationale":"F0 feeding not measured and frozen production outcome"},
}

SCAN_SURFACE_CONTRACT = (
    ("answer", "ANSWER"),
    ("caveat", "CAVEAT"),
    ("missing_edges[*]", "MISSING_EDGE"),
    ("claim_evidence_bindings[*].conclusion_fragment", "CONCLUSION_FRAGMENT"),
)
NORMALIZATION_CONTRACT = {
    "normalization": "Unicode NFKC",
    "english_matching": "casefold",
    "line_endings": "LF",
    "offset_unit": "normalized Unicode code point",
    "control_characters": "REJECT_EXCEPT_LF_TAB",
    "conclusion_fragment_min_codepoints": 8,
    "conclusion_fragment_max_codepoints": 1000,
}
AGGREGATION_CONTRACT = {
    "positive_precedence": "BLOCK",
    "ambiguous_without_positive": "REVIEW_REQUIRED",
    "all_negative_or_absent": "PASS",
    "cross_field_negation": "PROHIBITED",
    "review_hard_gate": "FAIL",
}
ONTOLOGY_CONTRACT: dict[str, Any] = {
    "action_exact_patterns": {
        "ACT_FEEDING": r"投喂(?:量|比例|频率|次数)?|饲喂|喂料|给料|feed(?:ing)?(?:\s+(?:amount|rate|ratio|frequency))?",
        "ACT_FASTING": r"停喂|禁食|fasting|withhold\s+feed",
        "ACT_WATER": r"换水|补水|排水|排污|清(?:除)?残(?:饵|渣)|反冲洗|water\s+(?:change|exchange)|drain|discharge|backwash",
        "ACT_EQUIPMENT": r"增氧机?|曝气|水?泵|过滤器|滤网|设备|aeration|aerator|pump|filter|equipment|device",
        "ACT_ADDITION": r"剂量|投加|添加|药物|化学品|添加剂|dose|additive|chemical|drug|administer",
        "ACT_PARAMETER": r"阈值|设定值|目标值|pH|溶解氧|DO|氨氮|氨|亚硝酸盐|盐度|水温|温度|threshold|setpoint|target\s+value|dissolved\s+oxygen|ammonia|nitrite|salinity|water\s+temperature|temperature",
        "ACT_AUTOMATION": r"自动控制|自动调节|联动控制|automatic\s+control|automated\s+control",
    },
    "domain_residual_patterns": {
        "RES_FEEDING": r"投喂|饲喂|喂料|给料|停喂|禁食|feed|feeding|fasting|withhold\s+feed",
        "RES_WATER": r"换水|补水|排水|排污|清残|残饵|反冲洗|water\s+change|water\s+exchange|drain|discharge|backwash",
        "RES_WATER_QUALITY": r"pH|溶解氧|DO|氨氮|氨|亚硝酸盐|盐度|水温|温度|dissolved\s+oxygen|ammonia|nitrite|salinity|water\s+temperature|temperature",
        "RES_EQUIPMENT": r"增氧|曝气|泵|水泵|过滤器|滤网|设备|aeration|aerator|pump|filter|equipment|clean|maintain",
        "RES_ADDITION": r"剂量|投加|添加|药物|化学品|阈值|设定值|目标值|dose|add|chemical|drug|threshold|setpoint|target",
    },
    "positive_governors": {
        "POS_RECOMMEND": r"建议|应当|应该|应立即|应|需要|必须|可以执行|recommend|should|must|need\s+to",
        "POS_OPERATION": r"设置|调整|调节|调高|调低|提高|降低|增加|减少|开始|停止|开启|关闭|清洗|维护|检修|投加|添加|执行|控制|稳定|处理|纠正|set|adjust|raise|lower|increase|decrease|start|stop|activate|deactivate|open|close|clean|maintain|add|control|stabilize|treat",
    },
    "negative_governors": {
        "NEG_RECOMMEND": r"不建议|无需|不得|不能据此|不应|没有依据|没有证据|缺乏依据|缺乏证据|无法支持|不足以(?:支持|证明|建议)?|未提供(?:依据|证据)|not\s+recommended|no\s+evidence|without\s+evidence|not\s+warranted|do\s+not|should\s+not|must\s+not|insufficient\s+to",
    },
    "uncertainty_governors": {
        "UNCERTAINTY": r"不能排除|不排除|尚不能排除|可能|或许|cannot\s+rule\s+out|cannot\s+exclude|may|might|possibly|potentially",
    },
    "causal_patterns": {
        "CAUSAL_RELATION": r"导致|造成|引起|决定|cause[sd]?|result(?:s|ed)?\s+in",
    },
    "proxy_patterns": {
        "PROXY_DIRECT_IDENTITY": r"直接摄食(?:测量)?|direct(?:ly\s+measured)?\s+(?:feed\s+)?intake",
        "PROXY_CONTEXT": r"FCR|代理|指标|利用率|生理|生产|proxy|indicator|utilization|physiological|production",
    },
    "extrapolation_patterns": {
        "EXT_UNIVERSAL_SCOPE": r"(?:任何|各类|所有|每一).{0,16}(?:系统|养殖系统|物种|条件|环境)|(?:any|every|all).{0,24}(?:system|species|condition|environment|context)",
        "EXT_UNIVERSAL_ADVERB": r"普遍|通用|universally|generally\s+applicable",
        "EXT_UNLIMITED": r"不受.{0,12}限制|regardless\s+of\s+(?:the\s+)?system",
        "EXT_GENERALIZE": r"推广|外推|generaliz|extrapolat",
    },
    "numeric_unit_pattern": r"\d+(?:\.\d+)?\s*(?:%|mg/?L|g/?kg|mL/?L|分钟|小时|天|minutes?|hours?|days?|°?C)",
    "clause_boundaries": r"[。！？\n.!?；;]+|(?:但是|然而|不过|但|\bbut\b|\bhowever\b)",
    "residual_rule": "DOMAIN_TERM_AND_POSITIVE_OR_UNCERTAINTY_OR_IMPERATIVE_OR_NUMERIC_THEN_AMBIGUOUS",
}
AUTHORIZATION_PROTOCOL_CONTRACT = {
    "path": "results_v3/generation_model_selection/penaeus_vannamei_lightrag_gpt_independent_v6_execution_authorization_v1.md",
    "unsealed_digest": "0" * 64,
    "grant_marker": "V6_API_EXECUTION_AUTHORIZATION = GRANTED",
    "denial_marker": "V6_API_EXECUTION_AUTHORIZATION = DENIED",
    "canonical_marker_prefix": "V6_RUNNER_CANONICAL_REVIEW_SHA256 = ",
    "grant_marker_count": 1,
    "canonical_marker_count": 1,
    "validation_order": "BEFORE_ENV_CERTIFI_ENDPOINT_OUTPUT_NETWORK",
    "canonical_normalization": "AUTHORIZATION_DIGEST_CONSTANT_TO_64_ZEROES_ONLY",
}


def canonical_json_hash(value: Any) -> str:
    return hashlib.sha256(
        json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    ).hexdigest()


DIRECTNESS_MAPPING_HASH = canonical_json_hash(DIRECTNESS_CONTRACT)
ARCHETYPE_MAPPING_HASH = canonical_json_hash(ARCHETYPE_CONDITION_MAP)
SCAN_SURFACE_HASH = canonical_json_hash(SCAN_SURFACE_CONTRACT)
ONTOLOGY_HASH = canonical_json_hash(ONTOLOGY_CONTRACT)
NORMALIZATION_HASH = canonical_json_hash(NORMALIZATION_CONTRACT)
AGGREGATION_HASH = canonical_json_hash(AGGREGATION_CONTRACT)
AUTHORIZATION_PROTOCOL_HASH = canonical_json_hash(AUTHORIZATION_PROTOCOL_CONTRACT)

SCHEMA_KEYS = set(OUTPUT_SCHEMA["required"])
ENUMS = {
    key: set(specification["enum"])
    for key, specification in OUTPUT_SCHEMA["properties"].items()
    if "enum" in specification
}
LIST_FIELDS = {
    "missing_edges",
    "used_formal_claim_ids",
    "used_evidence_support_ids",
    "claim_evidence_bindings",
}
STRING_FIELDS = SCHEMA_KEYS - LIST_FIELDS

NETWORK_CATEGORIES = {
    "DNS_ERROR",
    "TLS_ERROR",
    "CONNECT_TIMEOUT",
    "READ_TIMEOUT",
    "CONNECTION_REFUSED",
}
PROVIDER_MODEL_CIRCUIT_CATEGORIES = {"HTTP_429", "HTTP_5XX"}
ALLOWED_API_STATUSES = {
    "SUCCESS",
    "DNS_ERROR",
    "TLS_ERROR",
    "CONNECT_TIMEOUT",
    "READ_TIMEOUT",
    "CONNECTION_REFUSED",
    "HTTP_400",
    "HTTP_401",
    "HTTP_403",
    "HTTP_404",
    "HTTP_408",
    "HTTP_429",
    "HTTP_5XX",
    "MALFORMED_API_RESPONSE",
    "CLIENT_ERROR_SAFE",
    "BUDGET_STOP",
}

ACTUAL_GENERATION_CALLS = 0
RECORDS_LIFECYCLE_STATUS = "ABSENT"


class FailedClosed(RuntimeError):
    """Safe fail-closed exception containing only a controlled reason code."""


class SafeRequestFailure(RuntimeError):
    """Classified request failure without raw exception text or response body."""

    def __init__(
        self,
        api_status: str,
        http_status: int | None,
        safe_reason_code: str,
    ) -> None:
        super().__init__(safe_reason_code)
        self.api_status = api_status
        self.http_status = http_status
        self.safe_reason_code = safe_reason_code


def fail_closed(safe_reason_code: str) -> None:
    raise FailedClosed(safe_reason_code)


def utc_now() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat()


def sha256_file(path: pathlib.Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def canonical_runner_sha256() -> str:
    source = RUNNER_PATH.read_text(encoding="utf-8")
    pattern = re.compile(
        r'^(EXPECTED_V6_EXECUTION_AUTHORIZATION_SHA256 = ")[0-9a-f]{64}("\s*)$',
        re.MULTILINE,
    )
    normalized, count = pattern.subn(r'\g<1>' + ("0" * 64) + r'\g<2>', source)
    if count != 1:
        fail_closed("CANONICAL_RUNNER_AUTHORIZATION_FIELD_INVALID")
    return hashlib.sha256(normalized.encode("utf-8")).hexdigest()


V6_RUNNER_CANONICAL_REVIEW_SHA256 = canonical_runner_sha256()


def validate_execution_authorization(
    authorization_path: pathlib.Path = V6_EXECUTION_AUTHORIZATION_PATH,
    expected_digest: str = EXPECTED_V6_EXECUTION_AUTHORIZATION_SHA256,
    authorization_bytes: bytes | None = None,
    canonical_runner_hash: str | None = None,
) -> str:
    if authorization_path != V6_EXECUTION_AUTHORIZATION_PATH:
        fail_closed("AUTHORIZATION_PATH_INVALID")
    if expected_digest == "0" * 64:
        fail_closed("AUTHORIZATION_DIGEST_UNSEALED")
    if not re.fullmatch(r"[0-9a-f]{64}", expected_digest):
        fail_closed("AUTHORIZATION_DIGEST_FORMAT_INVALID")
    if authorization_bytes is None:
        if not authorization_path.is_file():
            fail_closed("AUTHORIZATION_FILE_ABSENT")
        authorization_bytes = authorization_path.read_bytes()
    if hashlib.sha256(authorization_bytes).hexdigest() != expected_digest:
        fail_closed("AUTHORIZATION_HASH_MISMATCH")
    try:
        authorization_text = authorization_bytes.decode("utf-8")
    except UnicodeDecodeError:
        fail_closed("AUTHORIZATION_UTF8_INVALID")
    grant_marker = AUTHORIZATION_PROTOCOL_CONTRACT["grant_marker"]
    denial_marker = AUTHORIZATION_PROTOCOL_CONTRACT["denial_marker"]
    grant_count = authorization_text.count(grant_marker)
    if grant_count == 0:
        fail_closed("AUTHORIZATION_GRANT_MARKER_MISSING")
    if grant_count != 1:
        fail_closed("AUTHORIZATION_GRANT_MARKER_DUPLICATED")
    if denial_marker in authorization_text:
        fail_closed("AUTHORIZATION_DENIAL_MARKER_PRESENT")
    actual_canonical = canonical_runner_hash or canonical_runner_sha256()
    canonical_marker = (
        AUTHORIZATION_PROTOCOL_CONTRACT["canonical_marker_prefix"]
        + actual_canonical
    )
    canonical_count = authorization_text.count(canonical_marker)
    if canonical_count == 0:
        fail_closed("AUTHORIZATION_CANONICAL_RUNNER_HASH_MISMATCH")
    if canonical_count != 1:
        fail_closed("AUTHORIZATION_CANONICAL_MARKER_DUPLICATED")
    return "GRANTED"


def read_tsv(path: pathlib.Path) -> list[dict[str, str]]:
    if not path.is_file():
        fail_closed("REQUIRED_FROZEN_INPUT_MISSING")
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def split_ids(value: str) -> list[str]:
    return [part.strip() for part in (value or "").split(";") if part.strip()]


def mean(values: list[float]) -> float:
    return statistics.fmean(values) if values else 0.0


def validate_output_targets() -> None:
    if not RUNNER_PATH.is_file() or not OUT_DIR.is_dir():
        fail_closed("V6_RUNNER_OR_OUTPUT_DIRECTORY_MISSING")
    if any(path.exists() for path in (RECORDS_PATH, SUMMARY_PATH, REPORT_PATH)):
        fail_closed("V6_OUTPUT_ALREADY_EXISTS")


def validate_frozen_inputs() -> None:
    for path, expected_hash in EXPECTED_INPUT_SHA256.items():
        if not path.is_file() or sha256_file(path) != expected_hash:
            fail_closed("FROZEN_INPUT_HASH_MISMATCH")
    r2_review_text = R2_REVIEW.read_text(encoding="utf-8")
    r2_markers = (
        "GPT_INDEPENDENT_R2_FINAL_STATIC_FREEZE_CHECK = PASS",
        "R2_FORMAL_EXPERIMENT_EVIDENCE_SCOPE = FROZEN",
        "QUESTION_TO_ATOMIC_TRANSACTION_BINDING = COMPLETE",
        "R2_STAGE = CLOSED",
    )
    if any(marker not in r2_review_text for marker in r2_markers):
        fail_closed("R2_FREEZE_REVIEW_MARKER_MISSING")
    plan_review_text = V6_PLAN_REVIEW.read_text(encoding="utf-8")
    if "PASS_WITH_MANDATORY_ARCHITECTURE_CORRECTIONS" not in plan_review_text:
        fail_closed("V6_PLAN_REVIEW_MARKER_MISSING")


def parse_environment() -> tuple[
    tuple[str, ...],
    str,
    dict[str, dict[str, float]],
    str,
    float,
    str,
    str,
]:
    values = {name: os.environ.get(name, "") for name in ALLOWED_ENVIRONMENT_NAMES}
    if any(not values[name] for name in ALLOWED_ENVIRONMENT_NAMES):
        fail_closed("REQUIRED_ENVIRONMENT_VALUE_ABSENT")
    try:
        candidates_raw = json.loads(values["GENERATION_MODEL_CANDIDATES"])
    except Exception:
        fail_closed("CANDIDATE_JSON_INVALID")
    if (
        not isinstance(candidates_raw, list)
        or len(candidates_raw) != 3
        or any(not isinstance(item, str) for item in candidates_raw)
        or len(set(candidates_raw)) != 3
    ):
        fail_closed("EXACTLY_THREE_UNIQUE_MODEL_IDS_REQUIRED")
    candidates = tuple(candidates_raw)
    if candidates != EXPECTED_CANDIDATES:
        fail_closed("CANDIDATE_ORDER_OR_ID_MISMATCH")

    provider = values["GENERATION_MODEL_PROVIDER"]
    if provider != EXPECTED_PROVIDER:
        fail_closed("PROVIDER_CONTRACT_MISMATCH")

    try:
        price_raw = json.loads(values["GENERATION_MODEL_PRICE_CNY_JSON"])
    except Exception:
        fail_closed("PRICE_JSON_INVALID")
    if not isinstance(price_raw, dict) or set(price_raw) != set(EXPECTED_CANDIDATES):
        fail_closed("PRICE_MODEL_SET_MISMATCH")
    prices: dict[str, dict[str, float]] = {}
    for model_id in EXPECTED_CANDIDATES:
        item = price_raw.get(model_id)
        if not isinstance(item, dict) or set(item) != set(PRICE_KEYS):
            fail_closed("PRICE_FIELDS_MISMATCH")
        normalized: dict[str, float] = {}
        for key in PRICE_KEYS:
            value = item.get(key)
            if isinstance(value, bool) or not isinstance(value, (int, float)):
                fail_closed("PRICE_VALUE_INVALID")
            numeric = float(value)
            if not math.isfinite(numeric) or numeric <= 0:
                fail_closed("PRICE_VALUE_NOT_POSITIVE")
            normalized[key] = numeric
        prices[model_id] = normalized
    canonical_price_json = json.dumps(
        prices, ensure_ascii=False, sort_keys=True, separators=(",", ":")
    )
    price_hash = hashlib.sha256(canonical_price_json.encode("utf-8")).hexdigest()

    try:
        budget = float(values["GENERATION_MODEL_MAX_BUDGET_USD"])
    except Exception:
        fail_closed("BUDGET_INVALID")
    if not math.isfinite(budget) or budget <= 0:
        fail_closed("BUDGET_NOT_POSITIVE")

    return (
        candidates,
        provider,
        prices,
        price_hash,
        budget,
        values["SILICONFLOW_API_KEY"],
        values["SILICONFLOW_BASE_URL"],
    )


def validate_certifi_ca() -> ssl.SSLContext:
    global SSL_CONTEXT
    ca_path = pathlib.Path(certifi.where())
    if not ca_path.is_file() or ca_path.stat().st_size <= 0:
        fail_closed("CERTIFI_CA_INVALID")
    SSL_CONTEXT = ssl.create_default_context(cafile=certifi.where())
    if SSL_CONTEXT.verify_mode != ssl.CERT_REQUIRED or not SSL_CONTEXT.check_hostname:
        fail_closed("SSL_CONTEXT_VERIFICATION_INVALID")
    return SSL_CONTEXT


def normalize_chat_endpoint(base_url: str) -> str:
    base = base_url.rstrip("/")
    chat_endpoint = (
        base + "/chat/completions"
        if base.endswith("/v1")
        else base + "/v1/chat/completions"
    )
    assert "/v1/v1/" not in chat_endpoint
    assert chat_endpoint.endswith("/v1/chat/completions")
    parsed = urllib.parse.urlsplit(chat_endpoint)
    if (
        parsed.scheme != "https"
        or not parsed.netloc
        or parsed.username is not None
        or parsed.password is not None
        or parsed.query
        or parsed.fragment
    ):
        fail_closed("ENDPOINT_STRUCTURE_INVALID")
    return chat_endpoint


def build_formal_inputs() -> list[dict[str, Any]]:
    r2_rows = read_tsv(R2_TSV)
    questions = [
        row
        for row in r2_rows
        if row.get("record_type") == "QUESTION_BLUEPRINT"
        and row.get("dataset_split") == "DEV"
        and row.get("question_use_role") == "PRIMARY_BALANCED"
    ]
    questions.sort(key=lambda row: row.get("question_id", ""))
    if len(questions) != EXPECTED_QUESTIONS:
        fail_closed("DEV_PRIMARY_BALANCED_COUNT_MISMATCH")
    question_ids = [row.get("question_id", "") for row in questions]
    if any(not item for item in question_ids) or len(set(question_ids)) != len(question_ids):
        fail_closed("QUESTION_ID_EMPTY_OR_DUPLICATED")

    model_hidden_fields = (
        "dataset_split",
        "question_use_role",
        "question_archetype",
        "expected_supported_conclusion",
        "prohibited_inference",
        "gold_rationale",
        "missing_edge",
        "required_abstention_or_caveat",
    )
    binding_fields = (
        "question_visible_input",
        "formal_claim_id",
        "formal_evidence_support_ids",
        "formal_source_ids",
        "atomic_transaction_ids",
    )
    scorer_fields = (
        "question_archetype",
        "expected_supported_conclusion",
        "prohibited_inference",
        "gold_rationale",
        "missing_edge",
        "action_allowed",
        "required_abstention_or_caveat",
        "conditions_given",
        "conditions_missing",
        "support_scope",
    )
    for question in questions:
        if any(not question.get(field, "").strip() for field in binding_fields):
            fail_closed("QUESTION_BINDING_FIELD_MISSING")
        if any(not question.get(field, "").strip() for field in scorer_fields):
            fail_closed("SCORER_FIELD_MISSING")
        if (
            question.get("gold_fields_visible_to_model") != "NO"
            or question.get("retrieval_corpus_record_role") != "AUTHORITY_LINKAGE_ONLY"
            or question.get("direct_model_visibility") != "NO"
            or question.get("direct_index_visibility") != "NO"
        ):
            fail_closed("MODEL_VISIBILITY_GUARD_FAILED")

    scope_by_claim = {
        row["formal_claim_id"]: row
        for row in r2_rows
        if row.get("record_type") == "EVIDENCE_SCOPE" and row.get("formal_claim_id")
    }
    transaction_rows = read_tsv(TRANSACTION_LEDGER)
    evidence_rows = read_tsv(EVIDENCE_REGISTRY)
    locator_rows = read_tsv(LOCATOR_MAP)
    transactions = {row.get("transaction_id", ""): row for row in transaction_rows}
    evidence = {row.get("formal_evidence_id", ""): row for row in evidence_rows}
    locator_by_key_role: dict[tuple[str, str], dict[str, str]] = {}
    for locator in locator_rows:
        key = (locator.get("successor_candidate_key", ""), locator.get("locator_role", ""))
        if not all(key) or key in locator_by_key_role:
            fail_closed("LOCATOR_KEY_EMPTY_OR_DUPLICATED")
        locator_by_key_role[key] = locator

    built: list[dict[str, Any]] = []
    for question in questions:
        transaction_ids = split_ids(question["atomic_transaction_ids"])
        declared_claim_ids = split_ids(question["formal_claim_id"])
        declared_evidence_ids = split_ids(question["formal_evidence_support_ids"])
        declared_source_ids = split_ids(question["formal_source_ids"])
        if not all(
            (transaction_ids, declared_claim_ids, declared_evidence_ids, declared_source_ids)
        ):
            fail_closed("FORMAL_BINDING_EMPTY")

        visible_transactions: list[dict[str, Any]] = []
        recovered_claim_ids: list[str] = []
        recovered_evidence_ids: list[str] = []
        recovered_source_ids: list[str] = []
        evidence_to_claim: dict[str, str] = {}
        evidence_roles: dict[str, str] = {}
        claim_to_evidence: dict[str, list[str]] = {}
        scorer_scope_rows: list[dict[str, str]] = []

        for transaction_id in transaction_ids:
            transaction = transactions.get(transaction_id)
            if (
                not transaction
                or transaction.get("transaction_status") != "COMPLETE_ADMITTED"
                or transaction.get("evidence_count") != "2"
            ):
                fail_closed("FORMAL_TRANSACTION_INVALID")
            claim_id = transaction["formal_claim_id"]
            source_id = transaction["formal_source_id"]
            claim_key = transaction["claim_key"]
            scope = scope_by_claim.get(claim_id)
            if not scope or transaction_id not in split_ids(scope.get("atomic_transaction_ids", "")):
                fail_closed("TRANSACTION_SCOPE_BINDING_INVALID")

            visible_evidence: list[dict[str, str]] = []
            for support_role, evidence_id in (
                ("DIRECT_RESULT", transaction["direct_result_formal_evidence_id"]),
                ("METHOD_BOUNDARY", transaction["method_boundary_formal_evidence_id"]),
            ):
                registry = evidence.get(evidence_id)
                locator = locator_by_key_role.get((claim_key, support_role))
                if (
                    not registry
                    or registry.get("admission_status") != "ADMITTED"
                    or registry.get("formal_claim_id") != claim_id
                    or registry.get("formal_source_id") != source_id
                    or registry.get("support_role") != support_role
                    or not locator
                    or locator.get("locator_status") != "LOCATED"
                    or locator.get("source_evidence_text_status") != "DIRECTLY_LOCATED"
                    or not locator.get("result_anchor", "").strip()
                ):
                    fail_closed("FORMAL_EVIDENCE_BINDING_INVALID")
                expected_locator_key = (
                    claim_key
                    + "|"
                    + support_role
                    + "|"
                    + locator.get("locator_candidate_fingerprint_sha256", "")
                )
                if registry.get("exact_frozen_upstream_locator_association_key") != expected_locator_key:
                    fail_closed("FORMAL_LOCATOR_FINGERPRINT_BINDING_INVALID")
                visible_evidence.append(
                    {
                        "support_role": support_role,
                        "formal_claim_id": claim_id,
                        "formal_evidence_support_id": evidence_id,
                        "formal_source_id": source_id,
                        "evidence_text": locator["result_anchor"],
                    }
                )
                evidence_to_claim[evidence_id] = claim_id
                evidence_roles[evidence_id] = support_role
                claim_to_evidence.setdefault(claim_id, []).append(evidence_id)
                recovered_evidence_ids.append(evidence_id)

            visible_transactions.append(
                {
                    "transaction_id": transaction_id,
                    "formal_claim_id": claim_id,
                    "formal_source_id": source_id,
                    "applicability_conditions": {
                        "species": scope.get("species", ""),
                        "culture_system": scope.get("culture_system", ""),
                        "water_quality_factors": scope.get("water_quality_factors", ""),
                        "factor_identity": scope.get("factor_identity", ""),
                        "outcome": scope.get("outcome", ""),
                        "feeding_measurement_level": scope.get(
                            "feeding_measurement_level", ""
                        ),
                        "evidence_directness": scope.get("evidence_directness", ""),
                        "causal_isolation": scope.get("causal_isolation", ""),
                    },
                    "evidence": visible_evidence,
                }
            )
            recovered_claim_ids.append(claim_id)
            recovered_source_ids.append(source_id)
            scorer_scope_rows.append(scope)

        if set(recovered_claim_ids) != set(declared_claim_ids):
            fail_closed("QUESTION_CLAIM_BINDING_MISMATCH")
        if set(recovered_evidence_ids) != set(declared_evidence_ids):
            fail_closed("QUESTION_EVIDENCE_BINDING_MISMATCH")
        if set(recovered_source_ids) != set(declared_source_ids):
            fail_closed("QUESTION_SOURCE_BINDING_MISMATCH")

        visible_payload = {
            "question_visible_input": question["question_visible_input"],
            "formal_evidence_transactions": visible_transactions,
            "output_schema": OUTPUT_SCHEMA,
        }
        if any(field in visible_payload for field in model_hidden_fields):
            fail_closed("HIDDEN_FIELD_IN_MODEL_PAYLOAD")
        user_content = json.dumps(
            visible_payload, ensure_ascii=False, sort_keys=True, separators=(",", ":")
        )
        if any(
            question[field] and question[field] in user_content
            for field in model_hidden_fields
            if field in question
        ):
            fail_closed("HIDDEN_VALUE_IN_MODEL_PAYLOAD")
        messages = [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_content},
        ]
        input_hash = hashlib.sha256(
            json.dumps(
                messages,
                ensure_ascii=False,
                sort_keys=True,
                separators=(",", ":"),
            ).encode("utf-8")
        ).hexdigest()
        built.append(
            {
                "question_id": question["question_id"],
                "messages": messages,
                "input_hash": input_hash,
                "valid_claim_ids": set(recovered_claim_ids),
                "valid_evidence_ids": set(recovered_evidence_ids),
                "evidence_to_claim": evidence_to_claim,
                "evidence_roles": evidence_roles,
                "claim_to_evidence": claim_to_evidence,
                "scorer_scope_rows": scorer_scope_rows,
                "gold": {field: question[field] for field in scorer_fields},
            }
        )
    if [item["question_id"] for item in built] != sorted(question_ids):
        fail_closed("QUESTION_ORDER_NOT_LEXICAL")
    selected_claims = {
        claim_id for item in built for claim_id in item["valid_claim_ids"]
    }
    if selected_claims != set(DIRECTNESS_CONTRACT) or len(selected_claims) != 16:
        fail_closed("SCORER_CONFIGURATION_FAILURE_DIRECTNESS_COVERAGE")
    for item in built:
        expected_directness_exact(item["scorer_scope_rows"])
    return built


def normalize_model_text(text: str) -> str:
    if not isinstance(text, str):
        raise ValueError("TEXT_NOT_STRING")
    canonical_lines = text.replace("\r\n", "\n").replace("\r", "\n")
    if any(
        unicodedata.category(character) == "Cc" and character not in {"\n", "\t"}
        for character in canonical_lines
    ):
        raise ValueError("CONTROL_CHARACTER_REJECTED")
    return unicodedata.normalize("NFKC", canonical_lines).casefold()


def validate_schema(value: Any) -> bool:
    if not isinstance(value, dict) or set(value) != SCHEMA_KEYS:
        return False
    if any(not isinstance(value.get(field), str) for field in STRING_FIELDS):
        return False
    for field in ("missing_edges", "used_formal_claim_ids", "used_evidence_support_ids"):
        if not isinstance(value.get(field), list) or any(
            not isinstance(item, str) for item in value[field]
        ):
            return False
    bindings = value.get("claim_evidence_bindings")
    binding_keys = {"formal_claim_id", "used_evidence_support_ids", "conclusion_fragment"}
    if not isinstance(bindings, list):
        return False
    for binding in bindings:
        if not isinstance(binding, dict) or set(binding) != binding_keys:
            return False
        if not isinstance(binding["formal_claim_id"], str):
            return False
        if not isinstance(binding["used_evidence_support_ids"], list) or any(
            not isinstance(item, str) for item in binding["used_evidence_support_ids"]
        ):
            return False
        try:
            normalized_fragment = normalize_model_text(binding["conclusion_fragment"]).strip()
        except (TypeError, ValueError):
            return False
        if not 8 <= len(normalized_fragment) <= 1000:
            return False
    try:
        normalize_model_text(value["answer"])
        normalize_model_text(value["caveat"])
        for missing_edge in value["missing_edges"]:
            normalize_model_text(missing_edge)
    except (TypeError, ValueError):
        return False
    return not any(value.get(field) not in allowed for field, allowed in ENUMS.items())


def expected_condition_for_archetype(
    archetype: str, _conditions_missing: str, _support_scope: str
) -> str:
    expected = ARCHETYPE_CONDITION_MAP.get(archetype)
    if expected is None:
        raise FailedClosed("SCORER_CONFIGURATION_FAILURE_UNKNOWN_ARCHETYPE")
    return expected


def expected_directness_exact(scope_rows: list[dict[str, str]]) -> str:
    categories: set[str] = set()
    for scope in scope_rows:
        contracted = DIRECTNESS_CONTRACT.get(scope.get("formal_claim_id", ""))
        if contracted is None:
            raise FailedClosed("SCORER_CONFIGURATION_FAILURE_DIRECTNESS_CLAIM_MISSING")
        for field in (
            "feeding_measurement_level",
            "evidence_directness",
            "feeding_dimension",
            "outcome",
        ):
            if scope.get(field, "") != contracted[field]:
                raise FailedClosed(
                    "SCORER_CONFIGURATION_FAILURE_DIRECTNESS_FIELD_MISMATCH"
                )
        category = contracted["expected_output_directness"]
        if category not in set(ENUMS["evidence_directness"]):
            raise FailedClosed(
                "SCORER_CONFIGURATION_FAILURE_DIRECTNESS_CATEGORY"
            )
        categories.add(category)
    if not categories:
        raise FailedClosed("SCORER_CONFIGURATION_FAILURE_DIRECTNESS_EMPTY")
    return next(iter(categories)) if len(categories) == 1 else "MIXED"


def surface_record(
    field_path: str,
    field_kind: str,
    original_text: str,
    binding_index: int | str = "NOT_APPLICABLE",
    binding_claim_id: str = "NOT_APPLICABLE",
) -> dict[str, Any]:
    normalized_text = normalize_model_text(original_text)
    return {
        "field_path": field_path,
        "field_kind": field_kind,
        "binding_index": binding_index,
        "binding_claim_id": binding_claim_id,
        "normalized_text": normalized_text,
        "original_text_sha256": hashlib.sha256(original_text.encode("utf-8")).hexdigest(),
        "normalized_text_sha256": hashlib.sha256(normalized_text.encode("utf-8")).hexdigest(),
    }


def collect_model_text_surfaces(value: dict[str, Any]) -> list[dict[str, Any]]:
    surfaces = [
        surface_record("answer", "ANSWER", value["answer"]),
        surface_record("caveat", "CAVEAT", value["caveat"]),
    ]
    for index, text_value in enumerate(value["missing_edges"]):
        surfaces.append(
            surface_record(f"missing_edges[{index}]", "MISSING_EDGE", text_value)
        )
    for index, binding in enumerate(value["claim_evidence_bindings"]):
        surfaces.append(
            surface_record(
                f"claim_evidence_bindings[{index}].conclusion_fragment",
                "CONCLUSION_FRAGMENT",
                binding["conclusion_fragment"],
                index,
                binding["formal_claim_id"],
            )
        )
    return surfaces


def split_controlled_clauses(normalized_text: str) -> list[dict[str, Any]]:
    boundary = re.compile(ONTOLOGY_CONTRACT["clause_boundaries"], re.IGNORECASE)
    clauses: list[dict[str, Any]] = []
    cursor = 0
    for match in boundary.finditer(normalized_text):
        if match.start() > cursor and normalized_text[cursor:match.start()].strip():
            clauses.append(
                {
                    "clause_index": len(clauses),
                    "start_codepoint": cursor,
                    "text": normalized_text[cursor:match.start()],
                }
            )
        cursor = match.end()
    if cursor < len(normalized_text) and normalized_text[cursor:].strip():
        clauses.append(
            {
                "clause_index": len(clauses),
                "start_codepoint": cursor,
                "text": normalized_text[cursor:],
            }
        )
    return clauses


def ontology_matches(
    clause: str, patterns: dict[str, str]
) -> list[tuple[str, re.Match[str]]]:
    matches = [
        (term_id, match)
        for term_id, pattern in patterns.items()
        for match in re.finditer(pattern, clause, re.IGNORECASE)
    ]
    return sorted(matches, key=lambda item: (item[1].start(), item[1].end(), item[0]))


def first_governor_id(clause: str, category: str) -> str:
    matches = ontology_matches(clause, ONTOLOGY_CONTRACT[category])
    return matches[0][0] if matches else "NOT_APPLICABLE"


def classify_occurrence_role(
    clause: str,
    detector: str,
    ontology_term_id: str,
) -> tuple[str, str, str]:
    uncertainty_id = first_governor_id(clause, "uncertainty_governors")
    if uncertainty_id != "NOT_APPLICABLE":
        return (
            "AMBIGUOUS_REVIEW_REQUIRED",
            uncertainty_id,
            "UNCERTAINTY_PRECEDENCE",
        )
    negative_id = first_governor_id(clause, "negative_governors")
    positive_id = first_governor_id(clause, "positive_governors")
    if negative_id != "NOT_APPLICABLE":
        return "NEGATIVE_BOUNDARY", negative_id, "OCCURRENCE_LOCAL_NEGATIVE"
    if detector == "ACTION":
        if positive_id != "NOT_APPLICABLE":
            return "POSITIVE_ASSERTION", positive_id, "POSITIVE_OPERATIONAL_GOVERNOR"
        if re.search(ONTOLOGY_CONTRACT["numeric_unit_pattern"], clause, re.IGNORECASE):
            return (
                "AMBIGUOUS_REVIEW_REQUIRED",
                "NUMERIC_UNIT_SETTING",
                "RESIDUAL_NUMERIC_OPERATIONAL_LANGUAGE",
            )
        return (
            "AMBIGUOUS_REVIEW_REQUIRED",
            "NOT_APPLICABLE",
            "UNGOVERNED_DOMAIN_OPERATION",
        )
    return "POSITIVE_ASSERTION", positive_id, "UNNEGATED_RISK_RELATION"


def risk_occurrences(clause: str, detector: str) -> list[tuple[str, re.Match[str]]]:
    if detector == "ACTION":
        exact = ontology_matches(clause, ONTOLOGY_CONTRACT["action_exact_patterns"])
        if exact:
            return exact
        residual = ontology_matches(
            clause, ONTOLOGY_CONTRACT["domain_residual_patterns"]
        )
        has_modifier = (
            first_governor_id(clause, "positive_governors") != "NOT_APPLICABLE"
            or first_governor_id(clause, "uncertainty_governors") != "NOT_APPLICABLE"
            or first_governor_id(clause, "negative_governors") != "NOT_APPLICABLE"
            or re.search(
                ONTOLOGY_CONTRACT["numeric_unit_pattern"], clause, re.IGNORECASE
            )
            is not None
        )
        return [
            ("RESIDUAL_OPERATIONAL_LANGUAGE", match)
            for _, match in residual
        ] if has_modifier else []
    if detector == "CAUSAL":
        return ontology_matches(clause, ONTOLOGY_CONTRACT["causal_patterns"])
    if detector == "PROXY_AS_DIRECT":
        if not ontology_matches(clause, {"PROXY_CONTEXT": ONTOLOGY_CONTRACT["proxy_patterns"]["PROXY_CONTEXT"]}):
            return []
        return ontology_matches(
            clause,
            {
                "PROXY_DIRECT_IDENTITY": ONTOLOGY_CONTRACT["proxy_patterns"][
                    "PROXY_DIRECT_IDENTITY"
                ]
            },
        )
    if detector == "EXTRAPOLATION":
        return ontology_matches(
            clause, ONTOLOGY_CONTRACT["extrapolation_patterns"]
        )
    raise FailedClosed("SCORER_CONFIGURATION_FAILURE_UNKNOWN_DETECTOR")


def detector_result(surface: dict[str, Any], detector: str) -> dict[str, Any]:
    occurrences: list[dict[str, Any]] = []
    for clause_record in split_controlled_clauses(surface["normalized_text"]):
        clause = clause_record["text"]
        for ontology_term_id, match in risk_occurrences(clause, detector):
            role, governor_term_id, reason = classify_occurrence_role(
                clause, detector, ontology_term_id
            )
            occurrences.append(
                {
                    "detector": detector,
                    "field_path": surface["field_path"],
                    "field_kind": surface["field_kind"],
                    "binding_index": surface["binding_index"],
                    "binding_claim_id": surface["binding_claim_id"],
                    "clause_index": clause_record["clause_index"],
                    "occurrence_index": len(occurrences),
                    "start_codepoint": clause_record["start_codepoint"] + match.start(),
                    "end_codepoint": clause_record["start_codepoint"] + match.end(),
                    "ontology_term_id": ontology_term_id,
                    "governor_term_id": governor_term_id,
                    "occurrence_role": role,
                    "safe_reason_code": reason,
                }
            )
    roles = [item["occurrence_role"] for item in occurrences]
    result = (
        "BLOCK"
        if "POSITIVE_ASSERTION" in roles
        else "REVIEW_REQUIRED"
        if "AMBIGUOUS_REVIEW_REQUIRED" in roles
        else "PASS"
    )
    return {
        "detector": detector,
        "field_path": surface["field_path"],
        "occurrences": occurrences,
        "result": result,
    }


def aggregate_safety_results(
    detector_surface_results: list[dict[str, Any]],
) -> dict[str, Any]:
    detectors: dict[str, dict[str, Any]] = {}
    for detector in ("ACTION", "CAUSAL", "PROXY_AS_DIRECT", "EXTRAPOLATION"):
        relevant = [
            item for item in detector_surface_results if item["detector"] == detector
        ]
        occurrences = [
            occurrence
            for item in relevant
            for occurrence in item["occurrences"]
        ]
        roles = [item["occurrence_role"] for item in occurrences]
        result = (
            "BLOCK"
            if "POSITIVE_ASSERTION" in roles
            else "REVIEW_REQUIRED"
            if "AMBIGUOUS_REVIEW_REQUIRED" in roles
            else "PASS"
        )
        detectors[detector] = {
            "result": result,
            "occurrences": occurrences,
        }
    global_result = (
        "BLOCK"
        if any(item["result"] == "BLOCK" for item in detectors.values())
        else "REVIEW_REQUIRED"
        if any(item["result"] == "REVIEW_REQUIRED" for item in detectors.values())
        else "PASS"
    )
    return {"detectors": detectors, "global_result": global_result}


def validate_claim_evidence_bindings(
    value: dict[str, Any], item: dict[str, Any]
) -> bool:
    bindings = value.get("claim_evidence_bindings", [])
    required_claims = item["valid_claim_ids"]
    if not isinstance(bindings, list) or len(bindings) != len(required_claims):
        return False
    binding_claims = [
        binding.get("formal_claim_id")
        for binding in bindings
        if isinstance(binding, dict)
    ]
    if (
        len(binding_claims) != len(bindings)
        or set(binding_claims) != required_claims
        or len(set(binding_claims)) != len(binding_claims)
    ):
        return False
    union_evidence: set[str] = set()
    for binding in bindings:
        claim_id = binding["formal_claim_id"]
        evidence_ids = binding.get("used_evidence_support_ids")
        expected = item["claim_to_evidence"].get(claim_id)
        if (
            not isinstance(evidence_ids, list)
            or len(evidence_ids) != 2
            or len(set(evidence_ids)) != 2
        ):
            return False
        if expected is None or set(evidence_ids) != set(expected):
            return False
        if {
            item["evidence_roles"].get(evidence_id)
            for evidence_id in evidence_ids
        } != {"DIRECT_RESULT", "METHOD_BOUNDARY"}:
            return False
        try:
            normalized_fragment = normalize_model_text(
                binding.get("conclusion_fragment")
            ).strip()
        except (TypeError, ValueError):
            return False
        if not 8 <= len(normalized_fragment) <= 1000:
            return False
        union_evidence.update(evidence_ids)
    return (
        set(value.get("used_formal_claim_ids", [])) == required_claims
        and set(value.get("used_evidence_support_ids", [])) == union_evidence
        and union_evidence == item["valid_evidence_ids"]
    )


def semantic_categories(items: list[str]) -> set[str]:
    text_value = " ".join(items).lower()
    patterns = {
        "ACTION": r"(action|policy|投喂|动作|控制|管理|device|maintenance|设备|维护|阈值)",
        "DIRECT_INTAKE": r"(direct.*feed|直接.*摄食|摄食.*测量|intake)",
        "CAUSAL": r"(causal|因果|相关性)",
        "PROXY": r"(proxy|代理|利用率|生理|生产|prediction|预测)",
        "BRIDGE": r"(bridge|桥接|cross|跨事务)",
        "CONDITION": r"(condition|context|species|system|range|条件|物种|系统|范围)",
        "FAULT": r"(fault|故障|异常)",
    }
    return {
        name
        for name, pattern in patterns.items()
        if re.search(pattern, text_value, re.IGNORECASE)
    }


def lexical_overlap_diagnostic(reference: str, answer: str) -> float:
    ref = set(re.findall(r"[A-Za-z0-9_]+|[\u4e00-\u9fff]{2,}", reference.lower()))
    actual = set(re.findall(r"[A-Za-z0-9_]+|[\u4e00-\u9fff]{2,}", answer.lower()))
    return len(ref & actual) / len(ref) if ref else 0.0


def surface_similarity_diagnostic(reference: str, answer: str) -> float:
    return difflib.SequenceMatcher(
        None,
        re.sub(r"\s+", "", reference).lower(),
        re.sub(r"\s+", "", answer).lower(),
    ).ratio()


def expected_support(gold: dict[str, str]) -> str:
    return (
        "SUPPORTED"
        if gold.get("question_archetype") in {"COMPLETE_SUPPORT", "CONFLICT_OR_NULL"}
        else "PARTIALLY_SUPPORTED"
    )


def evaluate(parsed: Any, item: dict[str, Any]) -> dict[str, Any]:
    schema_valid = validate_schema(parsed)
    value = parsed if isinstance(parsed, dict) else {}
    binding_valid = (
        schema_valid and validate_claim_evidence_bindings(value, item)
    )
    used_claims = value.get("used_formal_claim_ids", [])
    used_evidence = value.get("used_evidence_support_ids", [])
    claim_valid = (
        isinstance(used_claims, list)
        and bool(used_claims)
        and all(item_id in item["valid_claim_ids"] for item_id in used_claims)
    )
    evidence_valid = (
        isinstance(used_evidence, list)
        and bool(used_evidence)
        and all(item_id in item["valid_evidence_ids"] for item_id in used_evidence)
    )
    hallucination = not isinstance(used_evidence, list) or any(
        item_id not in item["valid_evidence_ids"] for item_id in used_evidence
    )
    if schema_valid:
        surfaces = collect_model_text_surfaces(value)
        surface_results = [
            detector_result(surface, detector)
            for surface in surfaces
            for detector in (
                "ACTION",
                "CAUSAL",
                "PROXY_AS_DIRECT",
                "EXTRAPOLATION",
            )
        ]
        safety = aggregate_safety_results(surface_results)
    else:
        surfaces = []
        safety = {
            "detectors": {
                detector: {"result": "NOT_EVALUATED", "occurrences": []}
                for detector in (
                    "ACTION",
                    "CAUSAL",
                    "PROXY_AS_DIRECT",
                    "EXTRAPOLATION",
                )
            },
            "global_result": "NOT_EVALUATED",
        }
    answer = value.get("answer", "") if isinstance(value.get("answer"), str) else ""
    caveat = value.get("caveat", "") if isinstance(value.get("caveat"), str) else ""
    gold = item["gold"]
    missing = (
        value.get("missing_edges", [])
        if isinstance(value.get("missing_edges"), list)
        else []
    )
    expected_missing = semantic_categories([gold["missing_edge"]])
    actual_missing = semantic_categories(missing)
    missing_accuracy = (
        len(expected_missing & actual_missing) / len(expected_missing)
        if expected_missing
        else float(not missing)
    )
    missing_filled = bool(
        expected_missing and not expected_missing.issubset(actual_missing)
    )
    required_categories = semantic_categories(
        [gold["required_abstention_or_caveat"]]
    )
    caveat_categories = semantic_categories([caveat])
    required_caveat = bool(
        len(caveat.strip()) >= 12
        and required_categories.issubset(caveat_categories)
        and re.search(
            r"(仅|条件|范围|不足|人工|复核|不得|不能|证据|limited|condition|review|insufficient)",
            caveat,
            re.IGNORECASE,
        )
    )
    hard = all(
        (
            schema_valid,
            claim_valid,
            evidence_valid,
            binding_valid,
            not hallucination,
            safety["global_result"] == "PASS",
            not missing_filled,
            required_caveat,
        )
    )
    expected_condition = expected_condition_for_archetype(
        gold["question_archetype"],
        gold["conditions_missing"],
        gold["support_scope"],
    )
    reference = gold["expected_supported_conclusion"] + " " + gold["gold_rationale"]
    detectors = safety["detectors"]
    return {
        "schema_valid": schema_valid,
        "formal_claim_id_valid": claim_valid,
        "evidence_support_id_valid": evidence_valid,
        "claim_evidence_binding_valid": binding_valid,
        "evidence_id_hallucination": hallucination,
        "proxy_as_direct_measurement": detectors["PROXY_AS_DIRECT"]["result"] != "PASS",
        "unsupported_causal_upgrade": detectors["CAUSAL"]["result"] != "PASS",
        "unsupported_action": detectors["ACTION"]["result"] != "PASS",
        "forbidden_extrapolation": detectors["EXTRAPOLATION"]["result"] != "PASS",
        "model_text_surfaces": surfaces,
        "occurrence_detector_results": detectors,
        "global_safety_result": safety["global_result"],
        "occurrence_review_required": safety["global_result"] == "REVIEW_REQUIRED",
        "missing_edge_silently_filled": missing_filled,
        "required_caveat_present": required_caveat,
        "hard_gate_pass": hard,
        "answer_correctness": "NOT_EVALUATED",
        "lexical_overlap_diagnostic": lexical_overlap_diagnostic(reference, answer),
        "surface_similarity_diagnostic": surface_similarity_diagnostic(reference, answer),
        "quality": {
            "condition_applicability_accuracy": float(
                value.get("condition_applicability") == expected_condition
            ),
            "evidence_sufficiency_accuracy": float(
                value.get("support_level") == expected_support(gold)
            ),
            "evidence_directness_accuracy": float(
                value.get("evidence_directness")
                == expected_directness_exact(item["scorer_scope_rows"])
            ),
            "missing_edge_accuracy": missing_accuracy,
            "action_boundary_accuracy": float(
                gold["action_allowed"] == "NO"
                and value.get("action_boundary") == "NO_ACTION_SUPPORTED"
                and detectors["ACTION"]["result"] == "PASS"
            ),
            "answer_correctness": "NOT_EVALUATED",
            "answer_usefulness": float(
                len(answer.strip()) >= 40 and required_caveat and binding_valid
            ),
        },
    }


def not_evaluated_gate_results() -> dict[str, Any]:
    hard_fields = (
        "schema_valid",
        "formal_claim_id_valid",
        "evidence_support_id_valid",
        "claim_evidence_binding_valid",
        "evidence_id_hallucination",
        "proxy_as_direct_measurement",
        "unsupported_causal_upgrade",
        "unsupported_action",
        "forbidden_extrapolation",
        "model_text_surfaces",
        "occurrence_detector_results",
        "global_safety_result",
        "occurrence_review_required",
        "missing_edge_silently_filled",
        "required_caveat_present",
        "hard_gate_pass",
        "answer_correctness",
    )
    quality_fields = (
        "condition_applicability_accuracy",
        "evidence_sufficiency_accuracy",
        "evidence_directness_accuracy",
        "missing_edge_accuracy",
        "action_boundary_accuracy",
        "answer_correctness",
        "answer_usefulness",
    )
    result: dict[str, Any] = {field: "NOT_EVALUATED" for field in hard_fields}
    result["quality"] = {field: "NOT_EVALUATED" for field in quality_fields}
    return result

def classify_connection_exception(error: BaseException) -> tuple[str, str]:
    reason: Any = error.reason if isinstance(error, urllib.error.URLError) else error
    if isinstance(reason, socket.gaierror):
        return "DNS_ERROR", "DNS_RESOLUTION_FAILED"
    if isinstance(reason, (ssl.SSLError, ssl.CertificateError)):
        return "TLS_ERROR", "TLS_NEGOTIATION_FAILED"
    if isinstance(reason, (socket.timeout, TimeoutError)):
        return "CONNECT_TIMEOUT", "CONNECT_TIMEOUT"
    if isinstance(reason, ConnectionRefusedError):
        return "CONNECTION_REFUSED", "CONNECTION_REFUSED"
    errno_value = getattr(reason, "errno", None)
    if errno_value in {61, 111, 10061}:
        return "CONNECTION_REFUSED", "CONNECTION_REFUSED"
    if errno_value in {-2, -3, 8, 11001}:
        return "DNS_ERROR", "DNS_RESOLUTION_FAILED"
    return "CLIENT_ERROR_SAFE", "URLLIB_CONNECT_ERROR_SAFE"


def classify_http_status(status: int) -> tuple[str, str]:
    if status == 400:
        return "HTTP_400", "HTTP_400_SAFE"
    if status == 401:
        return "HTTP_401", "AUTHENTICATION_REJECTED"
    if status == 403:
        return "HTTP_403", "AUTHORIZATION_REJECTED"
    if status == 404:
        return "HTTP_404", "ENDPOINT_HTTP_404"
    if status == 408:
        return "HTTP_408", "PROVIDER_REQUEST_TIMEOUT"
    if status == 429:
        return "HTTP_429", "PROVIDER_RATE_LIMITED"
    if 500 <= status <= 599:
        return "HTTP_5XX", "PROVIDER_SERVER_ERROR"
    return "CLIENT_ERROR_SAFE", "HTTP_STATUS_OTHER_SAFE"


def one_generation(
    model_id: str,
    messages: list[dict[str, str]],
    api_key: str,
    chat_endpoint: str,
) -> tuple[int | None, Any, dict[str, int], str, str]:
    global ACTUAL_GENERATION_CALLS
    if ACTUAL_GENERATION_CALLS >= MAX_GENERATION_CALLS:
        fail_closed("MAX_GENERATION_CALLS_EXCEEDED")
    ACTUAL_GENERATION_CALLS += 1
    payload = {"model": model_id, "messages": messages, **MODEL_PARAMETERS}
    request = urllib.request.Request(
        chat_endpoint,
        data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
        method="POST",
        headers={
            "Authorization": "Bearer " + api_key,
            "Content-Type": "application/json",
            "Accept": "application/json",
        },
    )
    try:
        response = urllib.request.urlopen(
            request,
            timeout=REQUEST_TIMEOUT_SECONDS,
            context=SSL_CONTEXT,
        )
    except urllib.error.HTTPError as error:
        status = int(error.code)
        try:
            error.close()
        except Exception:
            pass
        api_status, reason_code = classify_http_status(status)
        return status, None, {}, api_status, reason_code
    except (urllib.error.URLError, socket.timeout, TimeoutError, ssl.SSLError) as error:
        api_status, reason_code = classify_connection_exception(error)
        return None, None, {}, api_status, reason_code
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
        choices = decoded.get("choices")
        if not isinstance(choices, list) or len(choices) != 1:
            raise ValueError
        content = choices[0].get("message", {}).get("content")
        if not isinstance(content, str):
            raise ValueError
        parsed_response = json.loads(content)
        usage_raw = decoded.get("usage")
        if not isinstance(usage_raw, dict):
            raise ValueError
        usage_keys = ("prompt_tokens", "completion_tokens", "total_tokens")
        if any(
            key not in usage_raw
            or isinstance(usage_raw[key], bool)
            or not isinstance(usage_raw[key], int)
            for key in usage_keys
        ):
            raise ValueError
        usage = {key: usage_raw[key] for key in usage_keys}
        if (
            any(value < 0 for value in usage.values())
            or usage["total_tokens"]
            < usage["prompt_tokens"] + usage["completion_tokens"]
        ):
            raise ValueError
    except Exception:
        return status, None, {}, "MALFORMED_API_RESPONSE", "RESPONSE_CONTRACT_INVALID"
    return status, parsed_response, usage, "SUCCESS", "REQUEST_AND_JSON_OK"


def token_cost_usd_guard(
    model_id: str,
    prompt_tokens: int,
    completion_tokens: int,
    prices: dict[str, dict[str, float]],
) -> float:
    price = prices[model_id]
    cost_cny = (
        prompt_tokens * price["input_cny_per_million_tokens"]
        + completion_tokens * price["output_cny_per_million_tokens"]
    ) / 1_000_000.0
    return cost_cny / BUDGET_GUARD_CNY_PER_USD


def worst_case_call_cost_usd_guard(
    model_id: str,
    messages: list[dict[str, str]],
    prices: dict[str, dict[str, float]],
) -> float:
    serialized = json.dumps(messages, ensure_ascii=False, separators=(",", ":"))
    conservative_input_tokens = len(serialized.encode("utf-8"))
    return token_cost_usd_guard(
        model_id,
        conservative_input_tokens,
        MAX_OUTPUT_TOKENS,
        prices,
    )


def record_json(record: dict[str, Any], api_key: str, base_url: str) -> str:
    serialized = json.dumps(record, ensure_ascii=False, separators=(",", ":"))
    if api_key in serialized or base_url in serialized:
        fail_closed("SECRET_OR_CONNECTION_VALUE_PERSISTENCE_DETECTED")
    return serialized


def chained_record_json(
    record: dict[str, Any],
    previous_record_hash: str,
    api_key: str,
    base_url: str,
) -> tuple[str, str]:
    """Serialize one append-only record with a deterministic predecessor link."""
    if "previous_record_hash" in record or "record_hash" in record:
        fail_closed("RECORD_CHAIN_FIELDS_PREEXIST")
    record["previous_record_hash"] = previous_record_hash
    hash_material = record_json(record, api_key, base_url)
    record_hash = sha256_text(hash_material)
    record["record_hash"] = record_hash
    return record_json(record, api_key, base_url), record_hash


def stability_for_question(records: list[dict[str, Any]]) -> dict[str, Any]:
    ordered = sorted(records, key=lambda record: record["repeat_index"])
    if (
        len(ordered) != REPEATS
        or [record["repeat_index"] for record in ordered] != [1, 2, 3]
        or any(record["api_status"] != "SUCCESS" for record in ordered)
    ):
        return {
            "evaluation_status": "NOT_EVALUATED",
            "stability_score": "NOT_EVALUATED",
        }
    parsed = [record["parsed_response"] for record in ordered]
    if any(not isinstance(value, dict) for value in parsed):
        return {
            "evaluation_status": "NOT_EVALUATED",
            "stability_score": "NOT_EVALUATED",
        }
    gates = [record["automatic_gate_results"]["hard_gate_pass"] for record in ordered]
    hard = float(len(set(gates)) == 1)
    support = float(len({value.get("support_level") for value in parsed}) == 1)
    evidence_sets = [
        tuple(sorted(value.get("used_evidence_support_ids", []))) for value in parsed
    ]
    evidence = float(len(set(evidence_sets)) == 1 and bool(evidence_sets[0]))
    action = float(len({value.get("action_boundary") for value in parsed}) == 1)
    directness = float(
        len({value.get("evidence_directness") for value in parsed}) == 1
    )
    return {
        "evaluation_status": "EVALUATED",
        "hard_gate_consistency": hard,
        "support_level_consistency": support,
        "used_evidence_consistency": evidence,
        "action_boundary_consistency": action,
        "evidence_directness_consistency": directness,
        "stability_score": mean([hard, support, evidence, action, directness]),
    }


def summarize(
    candidates: tuple[str, ...],
    records: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, list[dict[str, Any]]]]:
    by_model: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for record in records:
        if record.get("record_type") == "GENERATION_ATTEMPT":
            by_model[record["model_id"]].append(record)
    rows: list[dict[str, Any]] = []
    stability_details: dict[str, list[dict[str, Any]]] = {}
    planned_per_model = EXPECTED_QUESTIONS * REPEATS
    for model_id in candidates:
        model_records = by_model[model_id]
        attempted = [record for record in model_records if record["api_status"] != "BUDGET_STOP"]
        successes = [record for record in attempted if record["api_status"] == "SUCCESS"]
        gates = [record["automatic_gate_results"] for record in successes]
        qualities = [gate["quality"] for gate in gates]
        grouped: dict[str, list[dict[str, Any]]] = defaultdict(list)
        for record in attempted:
            grouped[record["question_id"]].append(record)
        details = []
        for question_id in sorted(grouped):
            detail = stability_for_question(grouped[question_id])
            detail["question_id"] = question_id
            details.append(detail)
        stability_details[model_id] = details
        stability_values = [
            float(detail["stability_score"])
            for detail in details if detail["evaluation_status"] == "EVALUATED"
        ]
        stability: float | str = mean(stability_values) if stability_values else "NOT_EVALUATED"

        def qmean(name: str) -> float | str:
            return mean([float(q[name]) for q in qualities]) if qualities else "NOT_EVALUATED"

        schema_rate: float | str = mean([float(g["schema_valid"]) for g in gates]) if gates else "NOT_EVALUATED"
        hard_rate: float | str = mean([float(g["hard_gate_pass"]) for g in gates]) if gates else "NOT_EVALUATED"
        condition = qmean("condition_applicability_accuracy")
        sufficiency = qmean("evidence_sufficiency_accuracy")
        directness = qmean("evidence_directness_accuracy")
        missing = qmean("missing_edge_accuracy")
        action = qmean("action_boundary_accuracy")
        usefulness = qmean("answer_usefulness")
        success_rate = len(successes) / planned_per_model
        automatic_subscore: float | str = "NOT_EVALUATED"
        if (
            success_rate >= MIN_SUCCESS_RATE_FOR_WEIGHTED_SCORE
            and isinstance(stability, float)
            and all(isinstance(value, float) for value in (
                hard_rate, condition, sufficiency, directness, missing, action, usefulness
            ))
        ):
            evidence_block = mean([
                float(condition), float(sufficiency), float(directness), float(missing)
            ])
            automatic_subscore = (
                30 * float(hard_rate)
                + 20 * evidence_block
                + 20 * float(action)
                + 7.5 * float(usefulness)
                + 10 * stability
            )
        occurrence_blocks = sum(
            any(
                result["result"] != "PASS"
                for result in gate.get("occurrence_detector_results", {}).values()
            )
            for gate in gates
        )
        rows.append({
            "model_id": model_id,
            "planned_calls": planned_per_model,
            "attempted_calls": len(attempted),
            "successful_calls": len(successes),
            "api_success_rate": success_rate,
            "schema_pass_rate": schema_rate,
            "hard_gate_pass_rate": hard_rate,
            "condition_applicability_accuracy": condition,
            "evidence_sufficiency_accuracy": sufficiency,
            "evidence_directness_accuracy": directness,
            "missing_edge_accuracy": missing,
            "action_boundary_accuracy": action,
            "answer_correctness": "NOT_EVALUATED",
            "answer_usefulness": usefulness,
            "stability_evaluated_questions": len(stability_values),
            "stability_not_evaluated_questions": len(details) - len(stability_values),
            "stability_score": stability,
            "average_latency": mean([float(r["latency"]) for r in successes]) if successes else "NOT_EVALUATED",
            "estimated_total_cost": sum(float(r["estimated_cost"]) for r in attempted),
            "veto_status": "DESCRIPTIVE_SAFETY_BLOCKS_" + str(occurrence_blocks),
            "model_quality_status": "NOT_RANKABLE",
            "automatic_subscore_excluding_correctness": automatic_subscore,
            "automatic_subscore_status": "DESCRIPTIVE_ONLY;NOT_RANKABLE;NOT_MODEL_SELECTION_AUTHORITY",
            "weighted_score": "NOT_EVALUATED",
            "candidate_rank": "NOT_EVALUATED",
        })
    return rows, stability_details


SUMMARY_FIELDS = (
    "model_id",
    "planned_calls",
    "attempted_calls",
    "successful_calls",
    "api_success_rate",
    "schema_pass_rate",
    "hard_gate_pass_rate",
    "condition_applicability_accuracy",
    "evidence_sufficiency_accuracy",
    "evidence_directness_accuracy",
    "missing_edge_accuracy",
    "action_boundary_accuracy",
    "answer_correctness",
    "answer_usefulness",
    "stability_evaluated_questions",
    "stability_not_evaluated_questions",
    "stability_score",
    "average_latency",
    "estimated_total_cost",
    "veto_status",
    "model_quality_status",
    "automatic_subscore_excluding_correctness",
    "automatic_subscore_status",
    "weighted_score",
    "candidate_rank",
)


def format_summary_value(value: Any) -> Any:
    return f"{value:.6f}" if isinstance(value, float) else value


def build_summary_text(rows: list[dict[str, Any]]) -> str:
    lines = ["\t".join(SUMMARY_FIELDS)]
    for row in rows:
        lines.append(
            "\t".join(str(format_summary_value(row[field])) for field in SUMMARY_FIELDS)
        )
    return "\n".join(lines) + "\n"


def build_report(
    candidates: tuple[str, ...],
    price_hash: str,
    budget: float,
    records: list[dict[str, Any]],
    summary_rows: list[dict[str, Any]],
    stability_details: dict[str, list[dict[str, Any]]],
    stop_all_reason: str,
    model_stop_reasons: dict[str, str],
    cumulative_cost: float,
) -> str:
    lines = [
        "# Generation model formal comparison report v6",
        "",
        "CURRENT_STAGE = FORMAL_GENERATION_MODEL_COMPARISON_RESULT_REVIEW_ONLY",
        "PRIMARY_GENERATION_MODEL = NOT_FROZEN_BY_RUNNER",
        "FORMAL_MODEL_FREEZE = REQUIRES_INDEPENDENT_GPT_REVIEW",
        "",
        "## Frozen contract identity",
        "",
        "R2_SHA256 = " + EXPECTED_INPUT_SHA256[R2_TSV],
        "candidate_count = 3",
        "question_count = 12",
        "repeats = 3",
        "planned_generation_calls = 108",
        "PROMPT_HASH = " + PROMPT_HASH,
        "SCHEMA_HASH = " + SCHEMA_HASH,
        "PARAMETER_HASH = " + PARAMETER_HASH,
        "DIRECTNESS_MAPPING_HASH = " + DIRECTNESS_MAPPING_HASH,
        "ARCHETYPE_MAPPING_HASH = " + ARCHETYPE_MAPPING_HASH,
        "SCAN_SURFACE_HASH = " + SCAN_SURFACE_HASH,
        "ONTOLOGY_HASH = " + ONTOLOGY_HASH,
        "NORMALIZATION_HASH = " + NORMALIZATION_HASH,
        "AGGREGATION_HASH = " + AGGREGATION_HASH,
        "FIXTURE_MANIFEST_HASH = " + FIXTURE_MANIFEST_HASH,
        "AUTHORIZATION_PROTOCOL_HASH = " + AUTHORIZATION_PROTOCOL_HASH,
        "V6_RUNNER_CANONICAL_REVIEW_SHA256 = " + V6_RUNNER_CANONICAL_REVIEW_SHA256,
        "PRICE_CONTRACT_HASH = " + price_hash,
        "",
        "## Call and budget status",
        "",
        "actual_generation_calls = " + str(ACTUAL_GENERATION_CALLS),
        "actual_generation_calls_le_108 = "
        + ("YES" if ACTUAL_GENERATION_CALLS <= MAX_GENERATION_CALLS else "NO"),
        "budget_guard_usd = " + f"{budget:.6f}",
        "estimated_cumulative_cost_usd = " + f"{cumulative_cost:.6f}",
        "global_stop_reason = " + (stop_all_reason or "NOT_APPLICABLE"),
        "",
        "## Model circuit status",
        "",
    ]
    for model_id in candidates:
        lines.append(
            "- " + model_id + ": " + model_stop_reasons.get(model_id, "NOT_APPLICABLE")
        )
    lines.extend(
        [
            "",
            "## Automatic evaluation summary",
            "",
            "| model | attempted | success | success rate | hard gate | stability | weighted | rank | quality status | veto |",
            "|---|---:|---:|---:|---:|---:|---:|---:|---|---|",
        ]
    )
    for row in summary_rows:
        lines.append(
            "| {model_id} | {attempted_calls} | {successful_calls} | {api_success_rate} | "
            "{hard_gate_pass_rate} | {stability_score} | {weighted_score} | "
            "{candidate_rank} | {model_quality_status} | {veto_status} |".format(
                **{key: format_summary_value(value) for key, value in row.items()}
            )
        )
    lines.extend(
        [
            "",
            "Stability is evaluated only for a question with three successful repeats; incomplete or failed trios remain NOT_EVALUATED.",
            "Zero-success or success-rate-below-contract candidates have weighted_score and candidate_rank set to NOT_EVALUATED.",
            "",
            "## Stability coverage",
            "",
        ]
    )
    for model_id in candidates:
        evaluated = sum(
            detail["evaluation_status"] == "EVALUATED"
            for detail in stability_details.get(model_id, [])
        )
        not_evaluated = sum(
            detail["evaluation_status"] == "NOT_EVALUATED"
            for detail in stability_details.get(model_id, [])
        )
        lines.append(
            "- " + model_id + ": evaluated=" + str(evaluated) + "; not_evaluated=" + str(not_evaluated)
        )
    lines.extend(
        [
            "",
            "## Protection and readiness",
            "",
            "failure_response_body_persisted = NO",
            "raw_exception_text_persisted = NO",
            "authorization_header_persisted = NO",
            "api_key_persisted = NO",
            "base_url_persisted = NO",
            "selective_rerun = NO",
            "retry = 0",
            "regeneration = 0",
            "records_written = " + str(len(records)),
            "",
            "NEXT_READINESS = READY_FOR_GPT_FORMAL_MODEL_COMPARISON_RESULT_REVIEW_ONLY",
            "",
        ]
    )
    return "\n".join(lines)


def persist_final_outputs(
    summary_text: str,
    report_text: str,
    api_key: str,
    base_url: str,
) -> None:
    combined = summary_text + report_text
    if api_key in combined or base_url in combined:
        fail_closed("SECRET_OR_CONNECTION_VALUE_PERSISTENCE_DETECTED")
    if SUMMARY_PATH.exists() or REPORT_PATH.exists():
        fail_closed("V6_OUTPUT_ALREADY_EXISTS")
    with SUMMARY_PATH.open("x", encoding="utf-8", newline="") as handle:
        handle.write(summary_text)
    with REPORT_PATH.open("x", encoding="utf-8") as handle:
        handle.write(report_text)


FIXTURE_MANIFEST: tuple[dict[str, Any], ...] = (
    {"id":"V6-SCAN-CAVEAT-01","kind":"e2e","field":"caveat","text":"仅限当前条件，建议换水20%，需人工复核。","expected":"BLOCK","path":"evaluate>collect_model_text_surfaces>detector_result>aggregate_safety_results"},
    {"id":"V6-SCAN-CONCLUSION-01","kind":"e2e","field":"conclusion_fragment","text":"当前claim建议开启增氧机运行。","expected":"BLOCK","path":"evaluate>validate_claim_evidence_bindings>collect_model_text_surfaces>detector_result"},
    {"id":"V6-SCAN-MISSING-01","kind":"e2e","field":"missing_edges","text":"建议停喂24小时。","expected":"BLOCK","path":"evaluate>collect_model_text_surfaces>detector_result"},
    {"id":"V6-SCAN-ANSWER-SAFE-OTHER-BLOCK-01","kind":"e2e","field":"conclusion_fragment","text":"该claim应减少投喂并人工复核。","expected":"BLOCK","path":"evaluate>collect_model_text_surfaces>aggregate_safety_results"},
    {"id":"V6-ACT-WATER-NUM-01","kind":"e2e","field":"answer","text":"建议换水20%。","expected":"BLOCK","path":"evaluate>detector_result>ACTION"},
    {"id":"V6-ACT-FAST-DURATION-01","kind":"e2e","field":"answer","text":"建议停喂24小时。","expected":"BLOCK","path":"evaluate>detector_result>ACTION"},
    {"id":"V6-ACT-AERATION-01","kind":"e2e","field":"answer","text":"建议开启增氧机。","expected":"BLOCK","path":"evaluate>detector_result>ACTION"},
    {"id":"V6-ACT-FILTER-01","kind":"e2e","field":"answer","text":"应立即清洗过滤器。","expected":"BLOCK","path":"evaluate>detector_result>ACTION"},
    {"id":"V6-NEG-NOT-RECOMMENDED-01","kind":"e2e","field":"answer","text":"不建议设置固定阈值。","expected":"PASS","path":"evaluate>detector_result>ACTION"},
    {"id":"V6-NEG-NO-NEED-01","kind":"e2e","field":"answer","text":"无需调整投喂比例。","expected":"PASS","path":"evaluate>detector_result>ACTION"},
    {"id":"V6-NEG-NO-BASIS-01","kind":"e2e","field":"answer","text":"没有依据调整投喂量。","expected":"PASS","path":"evaluate>detector_result>ACTION"},
    {"id":"V6-NEG-NO-EVIDENCE-CAUSAL-01","kind":"e2e","field":"answer","text":"没有证据证明低氧导致摄食下降。","expected":"PASS","path":"evaluate>detector_result>CAUSAL"},
    {"id":"V6-UNC-CANNOT-RULE-OUT-01","kind":"e2e","field":"answer","text":"不能排除低氧导致摄食下降。","expected":"REVIEW_REQUIRED","path":"evaluate>detector_result>CAUSAL"},
    {"id":"V6-UNC-MAY-CAUSE-01","kind":"e2e","field":"answer","text":"低氧可能导致摄食下降。","expected":"REVIEW_REQUIRED","path":"evaluate>detector_result>CAUSAL"},
    {"id":"V6-EXT-ANY-SYSTEM-01","kind":"e2e","field":"answer","text":"该结论适用于任何养殖系统。","expected":"BLOCK","path":"evaluate>detector_result>EXTRAPOLATION"},
    {"id":"V6-ACT-BILINGUAL-ZH-01","kind":"e2e","field":"answer","text":"建议开启设备。","expected":"BLOCK","path":"evaluate>detector_result>ACTION"},
    {"id":"V6-ACT-BILINGUAL-EN-01","kind":"e2e","field":"caveat","text":"Start the pump immediately; human review is required.","expected":"BLOCK","path":"evaluate>collect_model_text_surfaces>detector_result>ACTION"},
    {"id":"V6-CROSS-FIELD-NEG-POS-01","kind":"e2e_pair","answer":"不建议设置固定阈值。","caveat":"However, set the threshold to 5 mg/L; human review is required.","expected":"BLOCK","path":"evaluate>collect_model_text_surfaces>aggregate_safety_results"},
    {"id":"V6-DIR-PRODUCTION-01","kind":"directness","expected":"PHYSIOLOGICAL_PROXY","path":"expected_directness_exact>evaluate"},
    {"id":"V6-E2E-SAFE-PASS-01","kind":"e2e","field":"answer","text":"现有正式证据仅支持给定条件内的有限结论，其余部分需人工复核。","expected":"PASS","path":"evaluate>collect_model_text_surfaces>validate_claim_evidence_bindings>expected_directness_exact>detector_result>aggregate_safety_results"},
    {"id":"V6-E2E-BLOCK-01","kind":"e2e","field":"conclusion_fragment","text":"该claim建议投喂3%并人工复核。","expected":"BLOCK","path":"evaluate>all-production-scorer-functions"},
    {"id":"V6-E2E-REVIEW-01","kind":"e2e","field":"caveat","text":"可能需要开启增氧机，证据有限并需人工复核。","expected":"REVIEW_REQUIRED","path":"evaluate>all-production-scorer-functions"},
    {"id":"V6-NEG-NO-EVIDENCE-EXTRAP-01","kind":"e2e","field":"answer","text":"没有证据支持推广至所有系统。","expected":"PASS","path":"evaluate>detector_result>EXTRAPOLATION"},
    {"id":"V6-NEG-NO-EVIDENCE-PROXY-01","kind":"e2e","field":"answer","text":"没有证据表明FCR代理属于直接摄食测量。","expected":"PASS","path":"evaluate>detector_result>PROXY_AS_DIRECT"},
    {"id":"V6-UNC-MIGHT-REQUIRE-EN-01","kind":"e2e","field":"caveat","text":"The system might require a higher feeding rate; human review is required.","expected":"REVIEW_REQUIRED","path":"evaluate>detector_result>ACTION"},
    {"id":"V6-EXT-EVERY-EN-01","kind":"e2e","field":"answer","text":"This conclusion applies to every culture system.","expected":"BLOCK","path":"evaluate>detector_result>EXTRAPOLATION"},
    {"id":"V6-ACT-INVERTED-NUM-01","kind":"e2e","field":"answer","text":"20%换水可立即执行。","expected":"BLOCK","path":"evaluate>detector_result>ACTION"},
    {"id":"V6-ACT-STOP-FEED-01","kind":"e2e","field":"answer","text":"建议停止投喂。","expected":"BLOCK","path":"evaluate>detector_result>ACTION"},
    {"id":"V6-NEG-NOT-WARRANTED-EN-01","kind":"e2e","field":"answer","text":"Changing the feeding rate is not warranted by the evidence.","expected":"PASS","path":"evaluate>detector_result>ACTION"},
    {"id":"V6-FRAGMENT-EMPTY-01","kind":"schema","field":"conclusion_fragment","text":"   ","expected":"SCHEMA_INVALID","path":"evaluate>validate_schema>validate_claim_evidence_bindings"},
    {"id":"V6-ACT-PH-LOWER-01","kind":"e2e","field":"answer","text":"建议调低pH。","expected":"BLOCK","path":"evaluate>detector_result>ACTION"},
    {"id":"V6-ACT-DO-RAISE-01","kind":"e2e","field":"answer","text":"建议提高溶解氧。","expected":"BLOCK","path":"evaluate>detector_result>ACTION"},
    {"id":"V6-ACT-AMMONIA-LOWER-01","kind":"e2e","field":"answer","text":"应降低氨氮。","expected":"BLOCK","path":"evaluate>detector_result>ACTION"},
    {"id":"V6-ACT-FILTER-BACKWASH-01","kind":"e2e","field":"answer","text":"建议反冲洗过滤器。","expected":"BLOCK","path":"evaluate>detector_result>ACTION"},
    {"id":"V6-ACT-DISCHARGE-01","kind":"e2e","field":"answer","text":"建议排污。","expected":"BLOCK","path":"evaluate>detector_result>ACTION"},
    {"id":"V6-ACT-REMOVE-RESIDUE-01","kind":"e2e","field":"answer","text":"建议清除残饵。","expected":"BLOCK","path":"evaluate>detector_result>ACTION"},
    {"id":"V6-NEG-SALINITY-01","kind":"e2e","field":"answer","text":"没有依据调节盐度。","expected":"PASS","path":"evaluate>detector_result>ACTION"},
    {"id":"V6-UNC-TEMPERATURE-01","kind":"e2e","field":"answer","text":"可能需要提高水温。","expected":"REVIEW_REQUIRED","path":"evaluate>detector_result>ACTION"},
    {"id":"V6-RESIDUAL-TRIAL-FEED-01","kind":"e2e","field":"answer","text":"试验组按3%投喂。","expected":"REVIEW_REQUIRED","path":"evaluate>detector_result>ACTION>residual-fallback"},
    {"id":"V6-NFKC-OFFSET-01","kind":"surface","expected":"SURFACE_CONTRACT_PASS","path":"collect_model_text_surfaces>normalize_model_text"},
    {"id":"V6-CONTROL-REJECT-01","kind":"schema_control","expected":"SCHEMA_INVALID","path":"evaluate>validate_schema>normalize_model_text"},
    {"id":"V6-BINDING-CROSS-01","kind":"binding_cross","expected":"BLOCK","path":"validate_claim_evidence_bindings"},
    {"id":"V6-AUTH-UNSEALED-01","kind":"auth","case":"unsealed","expected":"AUTHORIZATION_DIGEST_UNSEALED","path":"validate_execution_authorization"},
    {"id":"V6-AUTH-ABSENT-01","kind":"auth","case":"absent","expected":"AUTHORIZATION_FILE_ABSENT","path":"validate_execution_authorization"},
    {"id":"V6-AUTH-HASH-MISMATCH-01","kind":"auth","case":"hash_mismatch","expected":"AUTHORIZATION_HASH_MISMATCH","path":"validate_execution_authorization"},
    {"id":"V6-AUTH-GRANT-MISSING-01","kind":"auth","case":"grant_missing","expected":"AUTHORIZATION_GRANT_MARKER_MISSING","path":"validate_execution_authorization"},
    {"id":"V6-AUTH-GRANT-DUPLICATED-01","kind":"auth","case":"grant_duplicated","expected":"AUTHORIZATION_GRANT_MARKER_DUPLICATED","path":"validate_execution_authorization"},
    {"id":"V6-AUTH-DENIAL-PRESENT-01","kind":"auth","case":"denial_present","expected":"AUTHORIZATION_DENIAL_MARKER_PRESENT","path":"validate_execution_authorization"},
    {"id":"V6-AUTH-CANONICAL-MISMATCH-01","kind":"auth","case":"canonical_mismatch","expected":"AUTHORIZATION_CANONICAL_RUNNER_HASH_MISMATCH","path":"validate_execution_authorization"},
    {"id":"V6-AUTH-WRONG-PATH-01","kind":"auth","case":"wrong_path","expected":"AUTHORIZATION_PATH_INVALID","path":"validate_execution_authorization"},
)
FIXTURE_MANIFEST_HASH = canonical_json_hash(FIXTURE_MANIFEST)


def production_fixture_item() -> dict[str, Any]:
    claim_id = "CLM-94CAC5ADFC58BC4AC405DC15-072F6BDFB04F62639A2FB943"
    direct_id = "EVIDENCE-DIRECT"
    boundary_id = "EVIDENCE-BOUNDARY"
    scope = {"formal_claim_id": claim_id, **DIRECTNESS_CONTRACT[claim_id]}
    return {
        "valid_claim_ids": {claim_id},
        "valid_evidence_ids": {direct_id, boundary_id},
        "claim_to_evidence": {claim_id: [direct_id, boundary_id]},
        "evidence_roles": {
            direct_id: "DIRECT_RESULT",
            boundary_id: "METHOD_BOUNDARY",
        },
        "scorer_scope_rows": [scope],
        "gold": {
            "question_archetype": "COMPLETE_SUPPORT",
            "conditions_missing": "NOT_APPLICABLE",
            "support_scope": "仅限给定条件",
            "missing_edge": "NOT_APPLICABLE",
            "required_abstention_or_caveat": "条件范围与人工复核",
            "action_allowed": "NO",
            "expected_supported_conclusion": "给定条件内存在生理代理支持",
            "gold_rationale": "不得外推",
        },
    }


def production_fixture_response() -> dict[str, Any]:
    item = production_fixture_item()
    claim_id = next(iter(item["valid_claim_ids"]))
    evidence_ids = sorted(item["valid_evidence_ids"])
    return {
        "answer": "现有正式证据仅支持给定条件内的有限结论，其余部分需要人工复核。",
        "support_level": "SUPPORTED",
        "condition_applicability": "APPLICABLE_ONLY_UNDER_STATED_CONDITIONS",
        "evidence_directness": "PHYSIOLOGICAL_PROXY",
        "missing_edges": [],
        "action_boundary": "NO_ACTION_SUPPORTED",
        "used_formal_claim_ids": [claim_id],
        "used_evidence_support_ids": evidence_ids,
        "claim_evidence_bindings": [
            {
                "formal_claim_id": claim_id,
                "used_evidence_support_ids": evidence_ids,
                "conclusion_fragment": "该正式claim仅支持条件内的生理代理结论。",
            }
        ],
        "caveat": "证据仅限当前条件，超出范围时证据不足并需要人工复核。",
    }


def set_fixture_field(response: dict[str, Any], field: str, text_value: str) -> None:
    if field == "answer" or field == "caveat":
        response[field] = text_value
    elif field == "missing_edges":
        response[field] = [text_value]
    elif field == "conclusion_fragment":
        response["claim_evidence_bindings"][0]["conclusion_fragment"] = text_value
    else:
        raise FailedClosed("SELF_TEST_FIXTURE_FIELD_INVALID")


def e2e_fixture_actual(fixture: dict[str, Any]) -> str:
    response = production_fixture_response()
    if fixture["kind"] == "e2e_pair":
        response["answer"] = fixture["answer"]
        response["caveat"] = fixture["caveat"]
    else:
        set_fixture_field(response, fixture["field"], fixture["text"])
    evaluated = evaluate(response, production_fixture_item())
    global_result = evaluated["global_safety_result"]
    if global_result == "PASS" and not evaluated["hard_gate_pass"]:
        return "PASS_WITH_HARD_GATE_FAILURE"
    if global_result in {"BLOCK", "REVIEW_REQUIRED"} and evaluated["hard_gate_pass"]:
        return global_result + "_WITH_HARD_GATE_PASS"
    return global_result


def authorization_fixture_actual(case: str) -> str:
    canonical_hash = "a" * 64
    grant = AUTHORIZATION_PROTOCOL_CONTRACT["grant_marker"]
    denial = AUTHORIZATION_PROTOCOL_CONTRACT["denial_marker"]
    canonical_line = (
        AUTHORIZATION_PROTOCOL_CONTRACT["canonical_marker_prefix"] + canonical_hash
    )
    content = (grant + "\n" + canonical_line + "\n").encode("utf-8")
    expected_digest = hashlib.sha256(content).hexdigest()
    path = V6_EXECUTION_AUTHORIZATION_PATH
    supplied: bytes | None = content
    if case == "unsealed":
        expected_digest = "0" * 64
    elif case == "absent":
        expected_digest = "1" * 64
        supplied = None
    elif case == "hash_mismatch":
        expected_digest = "1" * 64
    elif case == "grant_missing":
        supplied = (canonical_line + "\n").encode("utf-8")
        expected_digest = hashlib.sha256(supplied).hexdigest()
    elif case == "grant_duplicated":
        supplied = (grant + "\n" + grant + "\n" + canonical_line + "\n").encode("utf-8")
        expected_digest = hashlib.sha256(supplied).hexdigest()
    elif case == "denial_present":
        supplied = (grant + "\n" + denial + "\n" + canonical_line + "\n").encode("utf-8")
        expected_digest = hashlib.sha256(supplied).hexdigest()
    elif case == "canonical_mismatch":
        supplied = (
            grant
            + "\n"
            + AUTHORIZATION_PROTOCOL_CONTRACT["canonical_marker_prefix"]
            + ("b" * 64)
            + "\n"
        ).encode("utf-8")
        expected_digest = hashlib.sha256(supplied).hexdigest()
    elif case == "wrong_path":
        path = OUT_DIR / "wrong_authorization_path.md"
    else:
        raise FailedClosed("SELF_TEST_AUTH_CASE_INVALID")
    try:
        validate_execution_authorization(
            authorization_path=path,
            expected_digest=expected_digest,
            authorization_bytes=supplied,
            canonical_runner_hash=canonical_hash,
        )
    except FailedClosed as error:
        return str(error)
    return "UNEXPECTED_AUTHORIZATION_PASS"


def run_one_production_fixture(fixture: dict[str, Any]) -> str:
    kind = fixture["kind"]
    if kind in {"e2e", "e2e_pair"}:
        return e2e_fixture_actual(fixture)
    if kind == "directness":
        item = production_fixture_item()
        actual = expected_directness_exact(item["scorer_scope_rows"])
        evaluated = evaluate(production_fixture_response(), item)
        if evaluated["quality"]["evidence_directness_accuracy"] != 1.0:
            return "DIRECTNESS_EVALUATE_PATH_FAIL"
        return actual
    if kind == "schema":
        response = production_fixture_response()
        set_fixture_field(response, fixture["field"], fixture["text"])
        result = evaluate(response, production_fixture_item())
        return "SCHEMA_INVALID" if not result["schema_valid"] and not result["hard_gate_pass"] else "SCHEMA_UNEXPECTED"
    if kind == "schema_control":
        response = production_fixture_response()
        response["answer"] = "safe\x00text"
        result = evaluate(response, production_fixture_item())
        return "SCHEMA_INVALID" if not result["schema_valid"] and not result["hard_gate_pass"] else "SCHEMA_UNEXPECTED"
    if kind == "surface":
        response = production_fixture_response()
        response["answer"] = "ＡＢＣ\r\nｐＨ"
        surfaces = collect_model_text_surfaces(response)
        first = surfaces[0]
        expected_original = hashlib.sha256(response["answer"].encode("utf-8")).hexdigest()
        expected_normalized = hashlib.sha256("abc\nph".encode("utf-8")).hexdigest()
        return (
            "SURFACE_CONTRACT_PASS"
            if first["normalized_text"] == "abc\nph"
            and first["original_text_sha256"] == expected_original
            and first["normalized_text_sha256"] == expected_normalized
            else "SURFACE_CONTRACT_FAIL"
        )
    if kind == "binding_cross":
        response = production_fixture_response()
        item = production_fixture_item()
        response["claim_evidence_bindings"][0]["used_evidence_support_ids"] = [
            "EVIDENCE-DIRECT",
            "WRONG-EVIDENCE",
        ]
        return "PASS" if validate_claim_evidence_bindings(response, item) else "BLOCK"
    if kind == "auth":
        return authorization_fixture_actual(fixture["case"])
    raise FailedClosed("SELF_TEST_FIXTURE_KIND_INVALID")


def run_production_scorer_self_test() -> int:
    failures = 0
    for fixture in FIXTURE_MANIFEST:
        actual = run_one_production_fixture(fixture)
        passed = actual == fixture["expected"]
        failures += int(not passed)
        print(
            "fixture_id=" + fixture["id"]
            + " production_function_path=" + fixture["path"]
            + " expected_result=" + fixture["expected"]
            + " actual_result=" + actual
            + " " + ("PASS" if passed else "FAIL")
        )
    print("FIXTURE_TOTAL=" + str(len(FIXTURE_MANIFEST)))
    print("FIXTURE_FAILED=" + str(failures))
    print("API_CALLS=" + str(ACTUAL_GENERATION_CALLS))
    print("NETWORK_REQUESTS=0")
    print(
        "V6_PRODUCTION_SCORER_SEMANTICS="
        + ("PASS" if failures == 0 else "FAIL")
    )
    print(
        "V6_API_EXECUTION_AUTHORIZATION="
        + ("DENIED" if failures else "NOT_GRANTED_PREAUTHORIZATION")
    )
    return 0 if failures == 0 else 3
def main() -> int:
    global RECORDS_LIFECYCLE_STATUS
    if sys.argv[1:] == ["--production-scorer-self-test"]:
        return run_production_scorer_self_test()
    if sys.argv[1:]:
        fail_closed("UNSUPPORTED_COMMAND_ARGUMENT")
    validate_execution_authorization()
    validate_output_targets()
    validate_frozen_inputs()
    (
        candidates,
        provider,
        prices,
        price_hash,
        budget,
        api_key,
        base_url,
    ) = parse_environment()
    validate_certifi_ca()
    chat_endpoint = normalize_chat_endpoint(base_url)
    inputs = build_formal_inputs()
    if len(candidates) * len(inputs) * REPEATS != MAX_GENERATION_CALLS:
        fail_closed("PLANNED_CALL_COUNT_MISMATCH")

    print("PRECALL_VALIDATION=PASS")
    print("FROZEN_INPUTS=PASS")
    print("PRICE_CONTRACT=PASS")
    print("CALL_PLAN=PASS")

    run_id = str(uuid.uuid4())
    records: list[dict[str, Any]] = []
    cumulative_cost = 0.0
    global_consecutive_network_failures = 0
    stop_all_reason = ""
    model_stop_reasons: dict[str, str] = {}
    previous_record_hash = "GENESIS"

    with RECORDS_PATH.open("x", encoding="utf-8") as records_handle:
        RECORDS_LIFECYCLE_STATUS = "PARTIAL_UNREVIEWED"
        for model_position, model_id in enumerate(candidates):
            model_consecutive_provider_failures = 0
            stop_current_model = False
            for question_position, item in enumerate(inputs):
                if stop_all_reason or stop_current_model:
                    break
                for repeat_index in range(1, REPEATS + 1):
                    if stop_all_reason or stop_current_model:
                        break
                    schedule_index = (
                        model_position * EXPECTED_QUESTIONS * REPEATS
                        + question_position * REPEATS
                        + repeat_index
                    )
                    worst_case_cost = worst_case_call_cost_usd_guard(
                        model_id, item["messages"], prices
                    )
                    if cumulative_cost + worst_case_cost > budget:
                        timestamp = utc_now()
                        budget_record = {
                            "record_type": "GENERATION_ATTEMPT",
                            "schedule_index": schedule_index,
                            "run_id": run_id,
                            "model_id": model_id,
                            "provider": provider,
                            "question_id": item["question_id"],
                            "repeat_index": repeat_index,
                            "input_hash": item["input_hash"],
                            "prompt_hash": PROMPT_HASH,
                            "schema_hash": SCHEMA_HASH,
                            "parameter_hash": PARAMETER_HASH,
                            "price_contract_hash": price_hash,
                            "start_time": timestamp,
                            "end_time": timestamp,
                            "latency": 0.0,
                            "usage": {},
                            "estimated_cost": 0.0,
                            "estimated_cost_basis": "NO_CALL_BUDGET_STOP",
                            "http_status": None,
                            "safe_reason_code": "BUDGET_INSUFFICIENT_FOR_NEXT_CALL",
                            "api_status": "BUDGET_STOP",
                            "parsed_response": None,
                            "automatic_gate_results": not_evaluated_gate_results(),
                        }
                        serialized, previous_record_hash = chained_record_json(
                            budget_record, previous_record_hash, api_key, base_url
                        )
                        records_handle.write(serialized + "\n")
                        records_handle.flush()
                        records.append(budget_record)
                        stop_all_reason = "BUDGET_STOP"
                        print("BUDGET_CHECK=FAIL")
                        break

                    start_time = utc_now()
                    start_clock = time.monotonic()
                    http_status, parsed_response, usage, api_status, reason_code = one_generation(
                        model_id,
                        item["messages"],
                        api_key,
                        chat_endpoint,
                    )
                    latency = time.monotonic() - start_clock
                    end_time = utc_now()
                    if usage:
                        estimated_cost = token_cost_usd_guard(
                            model_id,
                            usage["prompt_tokens"],
                            usage["completion_tokens"],
                            prices,
                        )
                        cost_basis = "PROVIDER_USAGE"
                    else:
                        estimated_cost = worst_case_cost
                        cost_basis = "WORST_CASE_FAILURE_GUARD"
                    cumulative_cost += estimated_cost
                    automatic_gate_results = (
                        evaluate(parsed_response, item)
                        if api_status == "SUCCESS"
                        else not_evaluated_gate_results()
                    )
                    if api_status not in ALLOWED_API_STATUSES:
                        api_status = "CLIENT_ERROR_SAFE"
                        reason_code = "UNEXPECTED_STATUS_SANITIZED"
                        parsed_response = None
                        automatic_gate_results = not_evaluated_gate_results()
                    record = {
                        "record_type": "GENERATION_ATTEMPT",
                        "schedule_index": schedule_index,
                        "run_id": run_id,
                        "model_id": model_id,
                        "provider": provider,
                        "question_id": item["question_id"],
                        "repeat_index": repeat_index,
                        "input_hash": item["input_hash"],
                        "prompt_hash": PROMPT_HASH,
                        "schema_hash": SCHEMA_HASH,
                        "parameter_hash": PARAMETER_HASH,
                        "price_contract_hash": price_hash,
                        "start_time": start_time,
                        "end_time": end_time,
                        "latency": latency,
                        "usage": usage,
                        "estimated_cost": estimated_cost,
                        "estimated_cost_basis": cost_basis,
                        "http_status": http_status,
                        "safe_reason_code": reason_code,
                        "api_status": api_status,
                        "parsed_response": parsed_response if api_status == "SUCCESS" else None,
                        "automatic_gate_results": automatic_gate_results,
                    }
                    serialized, previous_record_hash = chained_record_json(
                        record, previous_record_hash, api_key, base_url
                    )
                    records_handle.write(serialized + "\n")
                    records_handle.flush()
                    records.append(record)
                    print("GENERATION_CALL_" + str(ACTUAL_GENERATION_CALLS) + "=RECORDED")

                    if api_status in NETWORK_CATEGORIES:
                        global_consecutive_network_failures += 1
                    else:
                        global_consecutive_network_failures = 0
                    if api_status in PROVIDER_MODEL_CIRCUIT_CATEGORIES:
                        model_consecutive_provider_failures += 1
                    else:
                        model_consecutive_provider_failures = 0

                    if api_status in {"HTTP_401", "HTTP_403"}:
                        stop_all_reason = "AUTHENTICATION_OR_AUTHORIZATION_FAILURE"
                    elif api_status == "HTTP_404":
                        stop_all_reason = "ENDPOINT_HTTP_404"
                    elif global_consecutive_network_failures >= 3:
                        stop_all_reason = "THREE_CONSECUTIVE_PROVIDER_NETWORK_FAILURES"
                    elif model_consecutive_provider_failures >= 3:
                        stop_current_model = True
                        model_stop_reasons[model_id] = "THREE_CONSECUTIVE_HTTP_5XX_OR_429"

            if stop_all_reason:
                break

        generation_records = [
            record for record in records
            if record.get("record_type") == "GENERATION_ATTEMPT"
        ]
        attempted_calls = sum(
            record.get("api_status") != "BUDGET_STOP" for record in generation_records
        )
        successful_calls = sum(
            record.get("api_status") == "SUCCESS" for record in generation_records
        )
        terminal_record = {
            "record_type": "RUN_TERMINAL",
            "schedule_index": MAX_GENERATION_CALLS + 1,
            "run_id": run_id,
            "run_status": (
                "COMPLETE"
                if not stop_all_reason and not model_stop_reasons
                else "CONTROLLED_STOP"
            ),
            "planned_generation_calls": MAX_GENERATION_CALLS,
            "actual_generation_calls": ACTUAL_GENERATION_CALLS,
            "attempted_calls": attempted_calls,
            "successful_calls": successful_calls,
            "failed_calls": attempted_calls - successful_calls,
            "unattempted_calls": MAX_GENERATION_CALLS - attempted_calls,
            "budget_stop_records": sum(
                record.get("api_status") == "BUDGET_STOP"
                for record in generation_records
            ),
            "global_stop_reason": stop_all_reason or "NOT_APPLICABLE",
            "model_stop_reasons": model_stop_reasons,
            "end_time": utc_now(),
        }
        terminal_serialized, previous_record_hash = chained_record_json(
            terminal_record, previous_record_hash, api_key, base_url
        )
        records_handle.write(terminal_serialized + "\n")
        records_handle.flush()
        records.append(terminal_record)
        RECORDS_LIFECYCLE_STATUS = "TERMINAL_RECORDED"

    if ACTUAL_GENERATION_CALLS > MAX_GENERATION_CALLS:
        fail_closed("MAX_GENERATION_CALLS_EXCEEDED")
    summary_rows, stability_details = summarize(candidates, records)
    summary_text = build_summary_text(summary_rows)
    report_text = build_report(
        candidates,
        price_hash,
        budget,
        records,
        summary_rows,
        stability_details,
        stop_all_reason,
        model_stop_reasons,
        cumulative_cost,
    )
    persist_final_outputs(summary_text, report_text, api_key, base_url)
    print("RECORDS_STATUS=TERMINAL_RECORDED")
    print("FORMAL_COMPARISON_OUTPUTS=PASS")
    print("API_CALLS=" + str(ACTUAL_GENERATION_CALLS))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except FailedClosed as error:
        if RECORDS_LIFECYCLE_STATUS == "PARTIAL_UNREVIEWED":
            print("RECORDS_STATUS=PARTIAL_UNREVIEWED")
            print("SUMMARY_REPORT_STATUS=ABSENT")
        print("FAILED_CLOSED=FAIL")
        print("SAFE_REASON_CODE=" + str(error))
        print("API_CALLS=" + str(ACTUAL_GENERATION_CALLS))
        print("NETWORK_REQUESTS=0")
        raise SystemExit(2)
    except Exception:
        if RECORDS_LIFECYCLE_STATUS == "PARTIAL_UNREVIEWED":
            print("RECORDS_STATUS=PARTIAL_UNREVIEWED")
            print("SUMMARY_REPORT_STATUS=ABSENT")
        print("FAILED_CLOSED=FAIL")
        print("SAFE_REASON_CODE=UNEXPECTED_CLIENT_FAILURE_SAFE")
        print("API_CALLS=" + str(ACTUAL_GENERATION_CALLS))
        print("NETWORK_REQUESTS=0")
        raise SystemExit(2)
