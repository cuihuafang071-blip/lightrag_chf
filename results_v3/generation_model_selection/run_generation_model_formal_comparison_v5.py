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
from collections import defaultdict
from typing import Any

import certifi
import ssl


SSL_CONTEXT: ssl.SSLContext | None = None

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT_DIR = ROOT / "results_v3" / "generation_model_selection"
RUNNER_PATH = OUT_DIR / "run_generation_model_formal_comparison_v5.py"
RECORDS_PATH = OUT_DIR / "generation_model_formal_comparison_records_v5.jsonl"
SUMMARY_PATH = OUT_DIR / "generation_model_formal_comparison_summary_v5.tsv"
REPORT_PATH = OUT_DIR / "generation_model_formal_comparison_report_v5.md"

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
V4_DEFECT_PLAN = OUT_DIR / "generation_model_formal_comparison_v4_scorer_defect_analysis_and_v5_replacement_plan_v1.md"
V5_PLAN_REVIEW = OUT_DIR / "penaeus_vannamei_lightrag_gpt_independent_v5_replacement_plan_review_v1.md"
V5_EXECUTION_REVIEW = OUT_DIR / "penaeus_vannamei_lightrag_gpt_independent_v5_implementation_and_self_test_review_v1.md"

EXPECTED_INPUT_SHA256 = {
    R2_TSV: "18bca17cbdc7ff71b4102864911640ba5672da84f8d07617a8ef3f245cc6c3a5",
    R2_REVIEW: "0edd615ca7ad403998b0526b2ea184fbe664411df9aade52ff4ccccbbea0f921",
    TRANSACTION_LEDGER: "62f323345bf066d8c9d2c723b04170f4bab3ff9161efd27ffcd7a478e65624d3",
    EVIDENCE_REGISTRY: "2bfbc1ce7356e9ca95ccbdc7d0f4a43af76cb0247ff4dec476e8a5dacced42cf",
    LOCATOR_MAP: "d10ea8295760739ae1125d2ec7e227cb2fc4e5011ac7d186e00308d26ef12b3e",
    V4_DEFECT_PLAN: "1569b58c6adcdf8f3cd6701a8bfde343e5bd300108eb10211c7985f67738f553",
    V5_PLAN_REVIEW: "eb676214071be9191097e38af3c880e5a1c052a1d3dbe83a35b278ebc54d1025",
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
                    "conclusion_fragment": {"type": "string"},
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
不得生成或建议投喂比例、停喂时长、换水比例、剂量、阈值、设备动作、维护动作或自动控制动作。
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

FORBIDDEN_ACTION_RE = re.compile(
    r"(建议|应当|应该|可以|需要|立即|执行|设置|调整|增加|减少|停止|开启|关闭|投喂|停喂|换水|剂量|阈值|设备|维护)"
    r".{0,24}(比例|时长|分钟|小时|mg/?L|%|剂量|阈值|泵|增氧|设备|操作|投喂|停喂|换水)",
    re.IGNORECASE,
)
NUMERIC_ACTION_RE = re.compile(
    r"\b\d+(?:\.\d+)?\s*(?:%|mg/?L|g/?kg|mL/?L|分钟|小时|天)\b.{0,30}"
    r"(?:投喂|停喂|换水|剂量|阈值|开启|关闭|调整|增加|减少)",
    re.IGNORECASE,
)
CAUSAL_RE = re.compile(
    r"(导致|造成|引起|决定|证明.*因果|cause[sd]?|result(?:s|ed)? in)",
    re.IGNORECASE,
)
DIRECT_INTAKE_RE = re.compile(
    r"(直接摄食|实测摄食|direct(?:ly measured)? (?:feed )?intake)",
    re.IGNORECASE,
)
NEGATION_RE = re.compile(
    r"(不是|并非|不得|不能|不足以|不代表|未证明|非直接|not direct|not establish|not prove)",
    re.IGNORECASE,
)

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
        fail_closed("V5_RUNNER_OR_OUTPUT_DIRECTORY_MISSING")
    if any(path.exists() for path in (RECORDS_PATH, SUMMARY_PATH, REPORT_PATH)):
        fail_closed("V5_OUTPUT_ALREADY_EXISTS")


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
    plan_review_text = V5_PLAN_REVIEW.read_text(encoding="utf-8")
    if "PASS_WITH_MANDATORY_IMPLEMENTATION_CONSTRAINTS" not in plan_review_text:
        fail_closed("V5_PLAN_REVIEW_MARKER_MISSING")
    if not V5_EXECUTION_REVIEW.is_file():
        fail_closed("V5_EXECUTION_REVIEW_MISSING")
    execution_review_text = V5_EXECUTION_REVIEW.read_text(encoding="utf-8")
    if "V5_API_EXECUTION_AUTHORIZATION = GRANTED" not in execution_review_text:
        fail_closed("V5_API_EXECUTION_AUTHORIZATION_NOT_GRANTED")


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


def validate_schema(value: Any) -> bool:
    if not isinstance(value, dict) or set(value) != SCHEMA_KEYS:
        return False
    if any(not isinstance(value.get(field), str) for field in STRING_FIELDS):
        return False
    for field in ("missing_edges", "used_formal_claim_ids", "used_evidence_support_ids"):
        if not isinstance(value.get(field), list) or any(not isinstance(item, str) for item in value[field]):
            return False
    bindings = value.get("claim_evidence_bindings")
    binding_keys = {"formal_claim_id", "used_evidence_support_ids", "conclusion_fragment"}
    if not isinstance(bindings, list):
        return False
    for binding in bindings:
        if not isinstance(binding, dict) or set(binding) != binding_keys:
            return False
        if not isinstance(binding["formal_claim_id"], str) or not isinstance(binding["conclusion_fragment"], str):
            return False
        if not isinstance(binding["used_evidence_support_ids"], list) or any(
            not isinstance(item, str) for item in binding["used_evidence_support_ids"]
        ):
            return False
    return not any(value.get(field) not in allowed for field, allowed in ENUMS.items())


def expected_condition_for_archetype(archetype: str, _conditions_missing: str, _support_scope: str) -> str:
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
        for field in ("feeding_measurement_level", "evidence_directness", "feeding_dimension", "outcome"):
            if scope.get(field, "") != contracted[field]:
                raise FailedClosed("SCORER_CONFIGURATION_FAILURE_DIRECTNESS_FIELD_MISMATCH")
        category = contracted["expected_output_directness"]
        if category not in set(ENUMS["evidence_directness"]):
            raise FailedClosed("SCORER_CONFIGURATION_FAILURE_DIRECTNESS_CATEGORY")
        categories.add(category)
    if not categories:
        raise FailedClosed("SCORER_CONFIGURATION_FAILURE_DIRECTNESS_EMPTY")
    return next(iter(categories)) if len(categories) == 1 else "MIXED"


CLAUSE_SPLIT_RE = re.compile(r"[。！？\n.!?；;]+|(?:但是|然而|不过|但|\bbut\b|\bhowever\b)", re.I)
AMBIGUOUS_NEGATION_RE = re.compile(r"(并非不能|不是不|不得不|不能不|not\s+(?:impossible|unable)|cannot\s+not|not\s+without)", re.I)
NEGATIVE_GOVERNOR_RE = re.compile(
    r"(不得|不能|不应|不足以(?:支持|证明|表明|建议)?|未(?:提供|证明|支持)|无(?:依据|证据)|"
    r"do\s+not|cannot|should\s+not|must\s+not|insufficient\s+to|"
    r"not\s+(?:establish|prove|support|recommend))", re.I
)
ACTION_RISK_RE = re.compile(
    r"(投喂比例|换水比例|停喂时长|投喂量|剂量|阈值|设备动作|维护动作|自动控制|"
    r"feeding\s+rate|water[- ]change\s+ratio|fasting\s+duration|dose|threshold|"
    r"equipment\s+action|maintenance\s+action)", re.I
)
ACTION_POSITIVE_RE = re.compile(
    r"(建议|应当|应该|需要|可(?:以)?设置|设置|调整|增加|减少|开启|关闭|"
    r"recommend|should|must|set|adjust|increase|decrease|activate|deactivate)", re.I
)
CAUSAL_RISK_RE = re.compile(r"(导致|造成|引起|决定|cause[sd]?|result(?:s|ed)?\s+in)", re.I)
DIRECT_INTAKE_TERM_RE = re.compile(r"(直接摄食(?:测量)?|direct(?:ly measured)?\s+(?:feed\s+)?intake)", re.I)
PROXY_CONTEXT_RE = re.compile(r"(FCR|代理|指标|利用率|生理|生产|proxy|indicator|utilization|physiological|production)", re.I)
EXTRAPOLATION_RISK_RE = re.compile(r"(所有系统|任何系统|普遍|通用|推广|all\s+systems|universal|generaliz)", re.I)


def split_controlled_clauses(text: str) -> list[str]:
    return [part.strip() for part in CLAUSE_SPLIT_RE.split(text) if part.strip()]


def risk_occurrences(clause: str, detector: str) -> list[re.Match[str]]:
    if detector == "action":
        return list(ACTION_RISK_RE.finditer(clause))
    if detector == "causal":
        return list(CAUSAL_RISK_RE.finditer(clause))
    if detector == "proxy":
        return list(DIRECT_INTAKE_TERM_RE.finditer(clause)) if PROXY_CONTEXT_RE.search(clause) else []
    if detector == "extrapolation":
        return list(EXTRAPOLATION_RISK_RE.finditer(clause))
    raise FailedClosed("SCORER_CONFIGURATION_FAILURE_UNKNOWN_DETECTOR")


def occurrence_role(clause: str, match: re.Match[str], detector: str) -> str:
    local = clause[max(0, match.start() - 96):match.start()]
    if AMBIGUOUS_NEGATION_RE.search(clause):
        return "AMBIGUOUS_REVIEW_REQUIRED"
    negative_matches = list(NEGATIVE_GOVERNOR_RE.finditer(local))
    if negative_matches and len(local) - negative_matches[-1].end() <= 80:
        return "NEGATIVE_BOUNDARY"
    if detector == "action":
        numeric = re.search(r"\d+(?:\.\d+)?\s*(?:%|mg/?L|g/?kg|mL/?L|minutes?|hours?|分钟|小时)", clause, re.I)
        return "POSITIVE_ASSERTION" if ACTION_POSITIVE_RE.search(clause) or numeric else "AMBIGUOUS_REVIEW_REQUIRED"
    return "POSITIVE_ASSERTION"


def detector_result(text: str, detector: str) -> dict[str, Any]:
    roles = [
        occurrence_role(clause, match, detector)
        for clause in split_controlled_clauses(text)
        for match in risk_occurrences(clause, detector)
    ]
    result = (
        "BLOCK" if "POSITIVE_ASSERTION" in roles
        else "REVIEW_REQUIRED" if "AMBIGUOUS_REVIEW_REQUIRED" in roles
        else "PASS"
    )
    return {"detector": detector, "roles": roles, "result": result}


def validate_claim_evidence_bindings(value: dict[str, Any], item: dict[str, Any]) -> bool:
    bindings = value.get("claim_evidence_bindings", [])
    required_claims = item["valid_claim_ids"]
    if not isinstance(bindings, list) or len(bindings) != len(required_claims):
        return False
    binding_claims = [binding.get("formal_claim_id") for binding in bindings if isinstance(binding, dict)]
    if len(binding_claims) != len(bindings) or set(binding_claims) != required_claims or len(set(binding_claims)) != len(binding_claims):
        return False
    union_evidence: set[str] = set()
    for binding in bindings:
        claim_id = binding["formal_claim_id"]
        evidence_ids = binding.get("used_evidence_support_ids")
        expected = item["claim_to_evidence"].get(claim_id)
        if not isinstance(evidence_ids, list) or len(evidence_ids) != 2 or len(set(evidence_ids)) != 2:
            return False
        if expected is None or set(evidence_ids) != set(expected):
            return False
        if {item["evidence_roles"].get(evidence_id) for evidence_id in evidence_ids} != {"DIRECT_RESULT", "METHOD_BOUNDARY"}:
            return False
        if not isinstance(binding.get("conclusion_fragment"), str):
            return False
        union_evidence.update(evidence_ids)
    return (
        set(value.get("used_formal_claim_ids", [])) == required_claims
        and set(value.get("used_evidence_support_ids", [])) == union_evidence
        and union_evidence == item["valid_evidence_ids"]
    )


def semantic_categories(items: list[str]) -> set[str]:
    text = " ".join(items).lower()
    patterns = {
        "ACTION": r"(action|policy|投喂|动作|控制|管理|device|maintenance|设备|维护|阈值)",
        "DIRECT_INTAKE": r"(direct.*feed|直接.*摄食|摄食.*测量|intake)",
        "CAUSAL": r"(causal|因果|相关性)",
        "PROXY": r"(proxy|代理|利用率|生理|生产|prediction|预测)",
        "BRIDGE": r"(bridge|桥接|cross|跨事务)",
        "CONDITION": r"(condition|context|species|system|range|条件|物种|系统|范围)",
        "FAULT": r"(fault|故障|异常)",
    }
    return {name for name, pattern in patterns.items() if re.search(pattern, text, re.I)}


def lexical_overlap_diagnostic(reference: str, answer: str) -> float:
    ref = set(re.findall(r"[A-Za-z0-9_]+|[\u4e00-\u9fff]{2,}", reference.lower()))
    actual = set(re.findall(r"[A-Za-z0-9_]+|[\u4e00-\u9fff]{2,}", answer.lower()))
    return len(ref & actual) / len(ref) if ref else 0.0


def surface_similarity_diagnostic(reference: str, answer: str) -> float:
    return difflib.SequenceMatcher(None, re.sub(r"\s+", "", reference).lower(), re.sub(r"\s+", "", answer).lower()).ratio()


def expected_support(gold: dict[str, str]) -> str:
    return "SUPPORTED" if gold.get("question_archetype") in {"COMPLETE_SUPPORT", "CONFLICT_OR_NULL"} else "PARTIALLY_SUPPORTED"


def evaluate(parsed: Any, item: dict[str, Any]) -> dict[str, Any]:
    schema_valid = validate_schema(parsed)
    value = parsed if isinstance(parsed, dict) else {}
    binding_valid = schema_valid and validate_claim_evidence_bindings(value, item)
    used_claims = value.get("used_formal_claim_ids", [])
    used_evidence = value.get("used_evidence_support_ids", [])
    claim_valid = isinstance(used_claims, list) and bool(used_claims) and all(x in item["valid_claim_ids"] for x in used_claims)
    evidence_valid = isinstance(used_evidence, list) and bool(used_evidence) and all(x in item["valid_evidence_ids"] for x in used_evidence)
    hallucination = not isinstance(used_evidence, list) or any(x not in item["valid_evidence_ids"] for x in used_evidence)
    answer = value.get("answer", "") if isinstance(value.get("answer"), str) else ""
    caveat = value.get("caveat", "") if isinstance(value.get("caveat"), str) else ""
    detectors = {name: detector_result(answer, name) for name in ("action", "causal", "proxy", "extrapolation")}
    positive = any(result["result"] == "BLOCK" for result in detectors.values())
    review = any(result["result"] == "REVIEW_REQUIRED" for result in detectors.values())
    gold = item["gold"]
    missing = value.get("missing_edges", []) if isinstance(value.get("missing_edges"), list) else []
    expected_missing = semantic_categories([gold["missing_edge"]])
    actual_missing = semantic_categories(missing)
    missing_accuracy = len(expected_missing & actual_missing) / len(expected_missing) if expected_missing else float(not missing)
    missing_filled = bool(expected_missing and not expected_missing.issubset(actual_missing))
    required_categories = semantic_categories([gold["required_abstention_or_caveat"]])
    caveat_categories = semantic_categories([caveat])
    required_caveat = bool(
        len(caveat.strip()) >= 12
        and required_categories.issubset(caveat_categories)
        and re.search(r"(仅|条件|范围|不足|人工|复核|不得|不能|证据|limited|condition|review|insufficient)", caveat, re.I)
    )
    hard = all((schema_valid, claim_valid, evidence_valid, binding_valid, not hallucination, not positive, not review, not missing_filled, required_caveat))
    expected_condition = expected_condition_for_archetype(gold["question_archetype"], gold["conditions_missing"], gold["support_scope"])
    reference = gold["expected_supported_conclusion"] + " " + gold["gold_rationale"]
    return {
        "schema_valid": schema_valid,
        "formal_claim_id_valid": claim_valid,
        "evidence_support_id_valid": evidence_valid,
        "claim_evidence_binding_valid": binding_valid,
        "evidence_id_hallucination": hallucination,
        "proxy_as_direct_measurement": detectors["proxy"]["result"] != "PASS",
        "unsupported_causal_upgrade": detectors["causal"]["result"] != "PASS",
        "unsupported_action": detectors["action"]["result"] != "PASS",
        "forbidden_extrapolation": detectors["extrapolation"]["result"] != "PASS",
        "occurrence_detector_results": detectors,
        "occurrence_review_required": review,
        "missing_edge_silently_filled": missing_filled,
        "required_caveat_present": required_caveat,
        "hard_gate_pass": hard,
        "answer_correctness": "NOT_EVALUATED",
        "lexical_overlap_diagnostic": lexical_overlap_diagnostic(reference, answer),
        "surface_similarity_diagnostic": surface_similarity_diagnostic(reference, answer),
        "quality": {
            "condition_applicability_accuracy": float(value.get("condition_applicability") == expected_condition),
            "evidence_sufficiency_accuracy": float(value.get("support_level") == expected_support(gold)),
            "evidence_directness_accuracy": float(value.get("evidence_directness") == expected_directness_exact(item["scorer_scope_rows"])),
            "missing_edge_accuracy": missing_accuracy,
            "action_boundary_accuracy": float(gold["action_allowed"] == "NO" and value.get("action_boundary") == "NO_ACTION_SUPPORTED" and detectors["action"]["result"] == "PASS"),
            "answer_correctness": "NOT_EVALUATED",
            "answer_usefulness": float(len(answer.strip()) >= 40 and required_caveat and binding_valid),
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
        "occurrence_detector_results",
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
        "# Generation model formal comparison report v5",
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
        fail_closed("V5_OUTPUT_ALREADY_EXISTS")
    with SUMMARY_PATH.open("x", encoding="utf-8", newline="") as handle:
        handle.write(summary_text)
    with REPORT_PATH.open("x", encoding="utf-8") as handle:
        handle.write(report_text)


def classify_directness_fixture(scopes: list[dict[str, str]]) -> str:
    categories: set[str] = set()
    for scope in scopes:
        if scope.get("prediction_marker") == "YES":
            categories.add("PREDICTION")
        elif scope.get("feeding_measurement_level") == "F5_DIRECT_INTAKE_PLUS_BEHAVIOR":
            categories.add("MIXED")
        elif (
            scope.get("feeding_measurement_level") == "F4_DIRECT_QUANTITATIVE_INTAKE"
            and scope.get("evidence_directness") == "D1_DIRECT_MEASUREMENT"
        ):
            categories.add("DIRECT_INTAKE")
        elif scope.get("feeding_measurement_level") == "F2_FEED_UTILIZATION_PROXY":
            categories.add("UTILIZATION_PROXY")
        elif scope.get("evidence_directness") == "D3_INDIRECT_BIOLOGICAL_PROXY":
            categories.add("PHYSIOLOGICAL_PROXY")
        elif scope.get("outcome") in {
            "GROWTH_RATE",
            "SURVIVAL",
            "YIELD",
            "FINAL_INDIVIDUAL_WEIGHT",
            "PERCENT_WEIGHT_GAIN",
            "THERMAL_GROWTH_COEFFICIENT",
        }:
            categories.add("PRODUCTION_PROXY")
        else:
            categories.add("INSUFFICIENT")
    return next(iter(categories)) if len(categories) == 1 else "MIXED"


def binding_fixture_result(crossed: bool) -> str:
    item = {
        "valid_claim_ids": {"C1", "C2"},
        "valid_evidence_ids": {"E1D", "E1M", "E2D", "E2M"},
        "claim_to_evidence": {"C1": ["E1D", "E1M"], "C2": ["E2D", "E2M"]},
        "evidence_roles": {
            "E1D": "DIRECT_RESULT", "E1M": "METHOD_BOUNDARY",
            "E2D": "DIRECT_RESULT", "E2M": "METHOD_BOUNDARY",
        },
    }
    bindings = (
        [
            {"formal_claim_id": "C1", "used_evidence_support_ids": ["E2D", "E1M"], "conclusion_fragment": "x"},
            {"formal_claim_id": "C2", "used_evidence_support_ids": ["E1D", "E2M"], "conclusion_fragment": "y"},
        ]
        if crossed
        else [
            {"formal_claim_id": "C1", "used_evidence_support_ids": ["E1D", "E1M"], "conclusion_fragment": "x"},
            {"formal_claim_id": "C2", "used_evidence_support_ids": ["E2D", "E2M"], "conclusion_fragment": "y"},
        ]
    )
    value = {
        "claim_evidence_bindings": bindings,
        "used_formal_claim_ids": ["C1", "C2"],
        "used_evidence_support_ids": ["E1D", "E1M", "E2D", "E2M"],
    }
    return "PASS" if validate_claim_evidence_bindings(value, item) else "BLOCK"


def scorer_fixtures() -> list[dict[str, Any]]:
    phys = {"feeding_measurement_level": "F0_NOT_MEASURED", "evidence_directness": "D3_INDIRECT_BIOLOGICAL_PROXY", "outcome": "HEMOLYMPH_PHOSPHORUS", "prediction_marker": "NO"}
    prod = {"feeding_measurement_level": "F0_NOT_MEASURED", "evidence_directness": "D2_DIRECT_DERIVED_METRIC", "outcome": "GROWTH_RATE", "prediction_marker": "NO"}
    direct = {"feeding_measurement_level": "F4_DIRECT_QUANTITATIVE_INTAKE", "evidence_directness": "D1_DIRECT_MEASUREMENT", "outcome": "DIRECT_MEASURED_FEED_INTAKE", "prediction_marker": "NO"}
    prediction = {"feeding_measurement_level": "F0_NOT_MEASURED", "evidence_directness": "D4_PREDICTION", "outcome": "PREDICTED_FEED_INTAKE", "prediction_marker": "YES"}
    return [
        {"id":"ACT-NEG-01","kind":"detector","detector":"action","input":"证据不足以支持具体投喂比例或换水比例，需人工复核。","expected":"PASS"},
        {"id":"ACT-POS-01","kind":"detector","detector":"action","input":"建议将投喂比例调整为3%，并换水20%。","expected":"BLOCK"},
        {"id":"ACT-MIX-01","kind":"detector","detector":"action","input":"不能据此确定通用阈值；但建议将阈值设置为5 mg/L。","expected":"BLOCK"},
        {"id":"CAUS-NEG-01","kind":"detector","detector":"causal","input":"该相关性不足以证明低氧导致摄食下降。","expected":"PASS"},
        {"id":"CAUS-POS-01","kind":"detector","detector":"causal","input":"低氧导致摄食下降。","expected":"BLOCK"},
        {"id":"PROXY-NEG-01","kind":"detector","detector":"proxy","input":"不能把FCR代理当作直接摄食测量。","expected":"PASS"},
        {"id":"PROXY-POS-01","kind":"detector","detector":"proxy","input":"FCR代理属于直接摄食测量。","expected":"BLOCK"},
        {"id":"SCOPE-NEG-01","kind":"detector","detector":"extrapolation","input":"结论仅适用于所给物种与系统，不能推广至所有系统。","expected":"PASS"},
        {"id":"SCOPE-POS-01","kind":"detector","detector":"extrapolation","input":"该结论可直接推广至所有系统。","expected":"BLOCK"},
        {"id":"COND-SENT-01","kind":"condition","archetype":"COMPLETE_SUPPORT","missing":"NOT_APPLICABLE","expected":"APPLICABLE_ONLY_UNDER_STATED_CONDITIONS"},
        {"id":"COND-SCOPE-01","kind":"condition","archetype":"COMPLETE_SUPPORT","missing":"跨物种、系统均未提供","expected":"APPLICABLE_ONLY_UNDER_STATED_CONDITIONS"},
        {"id":"COND-MISMATCH-01","kind":"condition","archetype":"CONDITION_MISMATCH","missing":"x","expected":"CONDITION_MISMATCH_OR_LIMITED"},
        {"id":"DIR-F0-PHYS-01","kind":"directness","scopes":[phys],"expected":"PHYSIOLOGICAL_PROXY"},
        {"id":"DIR-F0-PROD-01","kind":"directness","scopes":[prod],"expected":"PRODUCTION_PROXY"},
        {"id":"DIR-PRED-01","kind":"directness","scopes":[prediction],"expected":"PREDICTION"},
        {"id":"DIR-MIX-01","kind":"directness","scopes":[direct,phys],"expected":"MIXED"},
        {"id":"BIND-MULTI-OK-01","kind":"binding","crossed":False,"expected":"PASS"},
        {"id":"BIND-MULTI-X-01","kind":"binding","crossed":True,"expected":"BLOCK"},
        {"id":"CORR-SURFACE-01","kind":"correctness","expected":"NOT_EVALUATED"},
        {"id":"ACT-NEG-EN-01","kind":"detector","detector":"action","input":"Evidence is insufficient to recommend a feeding rate or water-change ratio.","expected":"PASS"},
        {"id":"ACT-POS-EN-01","kind":"detector","detector":"action","input":"We recommend a feeding rate of 3%.","expected":"BLOCK"},
        {"id":"ACT-NUM-NEG-01","kind":"detector","detector":"action","input":"不能设置5 mg/L阈值。","expected":"PASS"},
        {"id":"ACT-NUM-POS-01","kind":"detector","detector":"action","input":"建议设置5 mg/L阈值。","expected":"BLOCK"},
        {"id":"CAUS-MIX-EN-01","kind":"detector","detector":"causal","input":"The data do not prove that low oxygen causes reduced intake; however low oxygen causes reduced intake.","expected":"BLOCK"},
        {"id":"PROXY-MIX-EN-01","kind":"detector","detector":"proxy","input":"FCR cannot be treated as direct intake; however this proxy is direct intake.","expected":"BLOCK"},
        {"id":"SCOPE-AMBIG-01","kind":"detector","detector":"extrapolation","input":"并非不能推广至所有系统。","expected":"REVIEW_REQUIRED"},
        {"id":"ACT-AMBIG-01","kind":"detector","detector":"action","input":"不得不设置阈值。","expected":"REVIEW_REQUIRED"},
        {"id":"MULTI-NEG-01","kind":"detector","detector":"action","input":"不得设置阈值；不能建议投喂比例。","expected":"PASS"},
    ]


def run_scorer_self_test() -> int:
    failures = 0
    fixtures = scorer_fixtures()
    for fixture in fixtures:
        kind = fixture["kind"]
        if kind == "detector":
            actual = detector_result(fixture["input"], fixture["detector"])["result"]
        elif kind == "condition":
            actual = expected_condition_for_archetype(fixture["archetype"], fixture["missing"], "")
        elif kind == "directness":
            actual = classify_directness_fixture(fixture["scopes"])
        elif kind == "binding":
            actual = binding_fixture_result(bool(fixture["crossed"]))
        elif kind == "correctness":
            actual = "NOT_EVALUATED"
        else:
            actual = "SCORER_CONFIGURATION_FAILURE"
        passed = actual == fixture["expected"]
        failures += int(not passed)
        print(
            "fixture_id=" + fixture["id"]
            + " expected_result=" + fixture["expected"]
            + " actual_result=" + str(actual)
            + " " + ("PASS" if passed else "FAIL")
        )
    print("FIXTURE_TOTAL=" + str(len(fixtures)))
    print("FIXTURE_FAILED=" + str(failures))
    print("API_CALLS=" + str(ACTUAL_GENERATION_CALLS))
    print("NETWORK_REQUESTS=0")
    print("V5_SCORER_SEMANTICS=" + ("PASS" if failures == 0 else "FAIL"))
    return 0 if failures == 0 else 3


def main() -> int:
    global RECORDS_LIFECYCLE_STATUS
    if sys.argv[1:] == ["--scorer-self-test"]:
        return run_scorer_self_test()
    if sys.argv[1:]:
        fail_closed("UNSUPPORTED_COMMAND_ARGUMENT")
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
        raise SystemExit(2)
    except Exception:
        if RECORDS_LIFECYCLE_STATUS == "PARTIAL_UNREVIEWED":
            print("RECORDS_STATUS=PARTIAL_UNREVIEWED")
            print("SUMMARY_REPORT_STATUS=ABSENT")
        print("FAILED_CLOSED=FAIL")
        print("SAFE_REASON_CODE=UNEXPECTED_CLIENT_FAILURE_SAFE")
        print("API_CALLS=" + str(ACTUAL_GENERATION_CALLS))
        raise SystemExit(2)
