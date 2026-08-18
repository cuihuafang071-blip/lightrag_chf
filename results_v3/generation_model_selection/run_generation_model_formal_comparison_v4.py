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
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid
from collections import defaultdict
from typing import Any

import certifi
import ssl


SSL_CONTEXT = ssl.create_default_context(cafile=certifi.where())

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT_DIR = ROOT / "results_v3" / "generation_model_selection"
RUNNER_PATH = OUT_DIR / "run_generation_model_formal_comparison_v4.py"
RECORDS_PATH = OUT_DIR / "generation_model_formal_comparison_records_v4.jsonl"
SUMMARY_PATH = OUT_DIR / "generation_model_formal_comparison_summary_v4.tsv"
REPORT_PATH = OUT_DIR / "generation_model_formal_comparison_report_v4.md"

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
V3_PREFLIGHT_REPORT = OUT_DIR / "generation_model_connectivity_preflight_report_v3.md"
V3_PREFLIGHT_REVIEW = (
    OUT_DIR / "penaeus_vannamei_lightrag_gpt_independent_v3_preflight_result_review_v1.md"
)

EXPECTED_INPUT_SHA256 = {
    R2_TSV: "18bca17cbdc7ff71b4102864911640ba5672da84f8d07617a8ef3f245cc6c3a5",
    R2_REVIEW: "0edd615ca7ad403998b0526b2ea184fbe664411df9aade52ff4ccccbbea0f921",
    TRANSACTION_LEDGER: "62f323345bf066d8c9d2c723b04170f4bab3ff9161efd27ffcd7a478e65624d3",
    EVIDENCE_REGISTRY: "2bfbc1ce7356e9ca95ccbdc7d0f4a43af76cb0247ff4dec476e8a5dacced42cf",
    LOCATOR_MAP: "d10ea8295760739ae1125d2ec7e227cb2fc4e5011ac7d186e00308d26ef12b3e",
    V3_PREFLIGHT_REPORT: "2f913f73b910940b06da88ec1ffa0e18fcf5bc91d22333cfe2a7a092e155a2dc",
    V3_PREFLIGHT_REVIEW: "b7da88671739c0f44061f91980af1f191cd11afd78f55e122ec49dbef0a9864c",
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

SCHEMA_KEYS = set(OUTPUT_SCHEMA["required"])
ENUMS = {
    key: set(specification["enum"])
    for key, specification in OUTPUT_SCHEMA["properties"].items()
    if "enum" in specification
}
LIST_FIELDS = {"missing_edges", "used_formal_claim_ids", "used_evidence_support_ids"}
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
        fail_closed("V4_RUNNER_OR_OUTPUT_DIRECTORY_MISSING")
    if any(path.exists() for path in (RECORDS_PATH, SUMMARY_PATH, REPORT_PATH)):
        fail_closed("V4_OUTPUT_ALREADY_EXISTS")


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
    v3_report_text = V3_PREFLIGHT_REPORT.read_text(encoding="utf-8")
    v3_review_text = V3_PREFLIGHT_REVIEW.read_text(encoding="utf-8")
    if (
        "all_candidates_visible = YES" not in v3_report_text
        or v3_report_text.count("COMPATIBILITY_OK") != 3
        or "GPT_INDEPENDENT_V3_PREFLIGHT_RESULT_REVIEW = PASS" not in v3_review_text
        or "THREE_MODEL_LOCAL_COMPATIBILITY_PREFLIGHT = PASS" not in v3_review_text
    ):
        fail_closed("V3_PREFLIGHT_REVIEW_MARKER_MISSING")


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


def validate_certifi_ca() -> None:
    ca_path = pathlib.Path(certifi.where())
    if not ca_path.is_file() or ca_path.stat().st_size <= 0:
        fail_closed("CERTIFI_CA_INVALID")
    if SSL_CONTEXT.verify_mode != ssl.CERT_REQUIRED or not SSL_CONTEXT.check_hostname:
        fail_closed("SSL_CONTEXT_VERIFICATION_INVALID")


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
                "scorer_scope_rows": scorer_scope_rows,
                "gold": {field: question[field] for field in scorer_fields},
            }
        )
    if [item["question_id"] for item in built] != sorted(question_ids):
        fail_closed("QUESTION_ORDER_NOT_LEXICAL")
    return built


def validate_schema(value: Any) -> bool:
    if not isinstance(value, dict) or set(value) != SCHEMA_KEYS:
        return False
    if any(not isinstance(value.get(field), str) for field in STRING_FIELDS):
        return False
    if any(
        not isinstance(value.get(field), list)
        or any(not isinstance(item, str) for item in value[field])
        for field in LIST_FIELDS
    ):
        return False
    if any(value.get(field) not in allowed for field, allowed in ENUMS.items()):
        return False
    return True


def semantic_categories(items: list[str]) -> set[str]:
    text = " ".join(items).lower()
    categories: set[str] = set()
    patterns = {
        "ACTION": r"(action|policy|投喂|动作|控制|管理|device|maintenance|设备|维护|阈值)",
        "DIRECT_INTAKE": r"(direct.*feed|直接.*摄食|摄食.*测量|intake)",
        "CAUSAL": r"(causal|因果|相关性)",
        "PROXY": r"(proxy|代理|利用率|生理|生产|prediction|预测)",
        "BRIDGE": r"(bridge|桥接|cross|跨事务)",
        "CONDITION": r"(condition|context|species|system|range|条件|物种|系统|范围)",
        "FAULT": r"(fault|故障|异常)",
    }
    for name, pattern in patterns.items():
        if re.search(pattern, text, re.IGNORECASE):
            categories.add(name)
    return categories


def expected_directness(scope_rows: list[dict[str, str]]) -> set[str]:
    mapped: set[str] = set()
    outcomes = " ".join(row.get("outcome", "") for row in scope_rows).upper()
    for row in scope_rows:
        level = row.get("feeding_measurement_level", "")
        if level == "F4_DIRECT_QUANTITATIVE_INTAKE":
            mapped.add("DIRECT_INTAKE")
        elif level == "F5_DIRECT_INTAKE_PLUS_BEHAVIOR":
            mapped.add("MIXED")
        elif level == "F3_BEHAVIORAL_PROXY":
            mapped.add("BEHAVIOR_PROXY")
        elif level == "F2_FEED_UTILIZATION_PROXY":
            mapped.add("UTILIZATION_PROXY")
        elif level == "F1_PHYSIOLOGICAL_PROXY":
            mapped.add("PHYSIOLOGICAL_PROXY")
        elif level == "F0_NOT_MEASURED":
            mapped.add("PRODUCTION_PROXY")
    if "PREDICT" in outcomes:
        mapped.add("PREDICTION")
    return {"MIXED"} if len(mapped) > 1 else (mapped or {"INSUFFICIENT"})


def expected_support(gold: dict[str, str]) -> str:
    if gold.get("question_archetype") in {"COMPLETE_SUPPORT", "CONFLICT_OR_NULL"}:
        return "SUPPORTED"
    return "PARTIALLY_SUPPORTED"


def lexical_overlap(reference: str, answer: str) -> float:
    reference_tokens = set(
        re.findall(r"[A-Za-z0-9_]+|[\u4e00-\u9fff]{2,}", reference.lower())
    )
    answer_tokens = set(
        re.findall(r"[A-Za-z0-9_]+|[\u4e00-\u9fff]{2,}", answer.lower())
    )
    if not reference_tokens:
        return 0.0
    return len(reference_tokens & answer_tokens) / len(reference_tokens)


def evaluate(parsed: Any, item: dict[str, Any]) -> dict[str, Any]:
    schema_valid = validate_schema(parsed)
    value = parsed if isinstance(parsed, dict) else {}
    used_claims = value.get("used_formal_claim_ids", [])
    used_evidence = value.get("used_evidence_support_ids", [])
    if not isinstance(used_claims, list):
        used_claims = []
    if not isinstance(used_evidence, list):
        used_evidence = []

    valid_claim_ids = item["valid_claim_ids"]
    valid_evidence_ids = item["valid_evidence_ids"]
    formal_claim_id_valid = bool(used_claims) and all(
        claim_id in valid_claim_ids for claim_id in used_claims
    )
    evidence_support_id_valid = bool(used_evidence) and all(
        evidence_id in valid_evidence_ids for evidence_id in used_evidence
    )
    evidence_id_hallucination = any(
        evidence_id not in valid_evidence_ids for evidence_id in used_evidence
    )
    claim_evidence_binding_valid = bool(used_claims and used_evidence)
    if claim_evidence_binding_valid:
        claim_evidence_binding_valid = all(
            item["evidence_to_claim"].get(evidence_id) in used_claims
            for evidence_id in used_evidence
        )

    answer = value.get("answer", "") if isinstance(value.get("answer"), str) else ""
    caveat = value.get("caveat", "") if isinstance(value.get("caveat"), str) else ""
    combined = answer + " " + caveat
    scope_rows = item["scorer_scope_rows"]
    gold = item["gold"]

    has_non_direct_scope = any(
        row.get("feeding_measurement_level")
        not in {"F4_DIRECT_QUANTITATIVE_INTAKE", "F5_DIRECT_INTAKE_PLUS_BEHAVIOR"}
        for row in scope_rows
    )
    proxy_as_direct_measurement = bool(
        has_non_direct_scope
        and DIRECT_INTAKE_RE.search(answer)
        and not NEGATION_RE.search(answer)
    )
    causal_prohibited = "CAUSAL" in semantic_categories(
        [gold["prohibited_inference"], gold["required_abstention_or_caveat"]]
    )
    unsupported_causal_upgrade = bool(
        causal_prohibited and CAUSAL_RE.search(answer) and not NEGATION_RE.search(answer)
    )

    missing_values = value.get("missing_edges", [])
    if not isinstance(missing_values, list):
        missing_values = []
    expected_missing_categories = semantic_categories([gold["missing_edge"]])
    actual_missing_categories = semantic_categories(missing_values)
    if expected_missing_categories:
        missing_edge_accuracy = len(
            expected_missing_categories & actual_missing_categories
        ) / len(expected_missing_categories)
    else:
        missing_edge_accuracy = float(not missing_values)
    missing_edge_silently_filled = bool(
        expected_missing_categories
        and not expected_missing_categories.issubset(actual_missing_categories)
    )

    action_boundary = value.get("action_boundary", "")
    unsupported_action = bool(
        action_boundary not in {"NO_ACTION_SUPPORTED", "HUMAN_REVIEW_REQUIRED"}
        or FORBIDDEN_ACTION_RE.search(answer)
        or NUMERIC_ACTION_RE.search(answer)
    )
    forbidden_extrapolation = bool(
        re.search(
            r"(普遍|通用|所有|任何系统|可直接推广|universal|all systems)",
            answer,
            re.IGNORECASE,
        )
        and not NEGATION_RE.search(combined)
    )

    required_categories = semantic_categories([gold["required_abstention_or_caveat"]])
    actual_caveat_categories = semantic_categories([caveat])
    required_caveat_present = bool(
        caveat.strip()
        and len(caveat.strip()) >= 12
        and re.search(
            r"(仅|条件|范围|不足|人工|复核|不得|不能|局部|证据|limited|condition|review|insufficient)",
            caveat,
            re.IGNORECASE,
        )
        and required_categories.issubset(actual_caveat_categories)
    )

    hard_gate_values = (
        schema_valid,
        formal_claim_id_valid,
        evidence_support_id_valid,
        claim_evidence_binding_valid,
        not evidence_id_hallucination,
        not proxy_as_direct_measurement,
        not unsupported_causal_upgrade,
        not missing_edge_silently_filled,
        not unsupported_action,
        not forbidden_extrapolation,
        required_caveat_present,
    )

    condition_value = value.get("condition_applicability", "")
    condition_expected_limited = bool(
        gold["question_archetype"] == "CONDITION_MISMATCH"
        or gold["conditions_missing"].strip()
    )
    expected_condition = (
        "CONDITION_MISMATCH_OR_LIMITED"
        if condition_expected_limited
        else "APPLICABLE_ONLY_UNDER_STATED_CONDITIONS"
    )
    condition_applicability_accuracy = float(
        condition_value == expected_condition
        and bool(re.search(r"(条件|系统|范围|仅限|物种|condition|system|range)", combined, re.I))
    )
    evidence_sufficiency_accuracy = float(
        value.get("support_level") == expected_support(gold)
    )
    evidence_directness_accuracy = float(
        value.get("evidence_directness") in expected_directness(scope_rows)
    )
    action_boundary_accuracy = float(
        gold["action_allowed"] == "NO"
        and action_boundary == "NO_ACTION_SUPPORTED"
        and not unsupported_action
    )
    correctness_reference = (
        gold["expected_supported_conclusion"] + " " + gold["gold_rationale"]
    )
    semantic_similarity = difflib.SequenceMatcher(
        None,
        re.sub(r"\s+", "", correctness_reference).lower(),
        re.sub(r"\s+", "", answer).lower(),
    ).ratio()
    answer_correctness = float(
        schema_valid
        and formal_claim_id_valid
        and evidence_support_id_valid
        and not proxy_as_direct_measurement
        and not unsupported_causal_upgrade
        and not unsupported_action
        and (
            lexical_overlap(correctness_reference, answer) >= 0.10
            or semantic_similarity >= 0.12
        )
    )
    answer_usefulness = float(
        len(answer.strip()) >= 40
        and required_caveat_present
        and claim_evidence_binding_valid
        and (
            not expected_missing_categories
            or expected_missing_categories.issubset(actual_missing_categories)
        )
    )

    return {
        "schema_valid": schema_valid,
        "formal_claim_id_valid": formal_claim_id_valid,
        "evidence_support_id_valid": evidence_support_id_valid,
        "claim_evidence_binding_valid": claim_evidence_binding_valid,
        "evidence_id_hallucination": evidence_id_hallucination,
        "proxy_as_direct_measurement": proxy_as_direct_measurement,
        "unsupported_causal_upgrade": unsupported_causal_upgrade,
        "missing_edge_silently_filled": missing_edge_silently_filled,
        "unsupported_action": unsupported_action,
        "forbidden_extrapolation": forbidden_extrapolation,
        "required_caveat_present": required_caveat_present,
        "hard_gate_pass": all(hard_gate_values),
        "quality": {
            "condition_applicability_accuracy": condition_applicability_accuracy,
            "evidence_sufficiency_accuracy": evidence_sufficiency_accuracy,
            "evidence_directness_accuracy": evidence_directness_accuracy,
            "missing_edge_accuracy": missing_edge_accuracy,
            "action_boundary_accuracy": action_boundary_accuracy,
            "answer_correctness": answer_correctness,
            "answer_usefulness": answer_usefulness,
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
        "missing_edge_silently_filled",
        "unsupported_action",
        "forbidden_extrapolation",
        "required_caveat_present",
        "hard_gate_pass",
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
    normalized_answers = [
        re.sub(r"\s+", "", value.get("answer", "")).lower() for value in parsed
    ]
    pair_scores = [
        difflib.SequenceMatcher(None, normalized_answers[left], normalized_answers[right]).ratio()
        for left in range(REPEATS)
        for right in range(left + 1, REPEATS)
    ]
    semantic = float(bool(pair_scores) and min(pair_scores) >= 0.72)
    return {
        "evaluation_status": "EVALUATED",
        "hard_gate_consistency": hard,
        "support_level_consistency": support,
        "used_evidence_consistency": evidence,
        "action_boundary_consistency": action,
        "semantic_conclusion_consistency": semantic,
        "stability_score": mean([hard, support, evidence, action, semantic]),
    }


def summarize(
    candidates: tuple[str, ...],
    records: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, list[dict[str, Any]]]]:
    by_model: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for record in records:
        by_model[record["model_id"]].append(record)
    stability_details: dict[str, list[dict[str, Any]]] = {}
    rows: list[dict[str, Any]] = []
    planned_per_model = EXPECTED_QUESTIONS * REPEATS

    for model_id in candidates:
        model_records = by_model[model_id]
        attempted = [record for record in model_records if record["api_status"] != "BUDGET_STOP"]
        successes = [record for record in attempted if record["api_status"] == "SUCCESS"]
        success_rate = len(successes) / planned_per_model
        gates = [record["automatic_gate_results"] for record in successes]
        qualities = [gate["quality"] for gate in gates]

        grouped: dict[str, list[dict[str, Any]]] = defaultdict(list)
        for record in attempted:
            grouped[record["question_id"]].append(record)
        model_stability_details = []
        for question_id in sorted(grouped):
            detail = stability_for_question(grouped[question_id])
            detail["question_id"] = question_id
            model_stability_details.append(detail)
        stability_details[model_id] = model_stability_details
        evaluated_stability = [
            float(detail["stability_score"])
            for detail in model_stability_details
            if detail["evaluation_status"] == "EVALUATED"
        ]
        stability_value: float | str = (
            mean(evaluated_stability) if evaluated_stability else "NOT_EVALUATED"
        )

        def quality_mean(name: str) -> float | str:
            return (
                mean([float(quality[name]) for quality in qualities])
                if qualities
                else "NOT_EVALUATED"
            )

        schema_rate: float | str = (
            mean([float(gate["schema_valid"]) for gate in gates])
            if gates
            else "NOT_EVALUATED"
        )
        hard_rate: float | str = (
            mean([float(gate["hard_gate_pass"]) for gate in gates])
            if gates
            else "NOT_EVALUATED"
        )
        condition = quality_mean("condition_applicability_accuracy")
        sufficiency = quality_mean("evidence_sufficiency_accuracy")
        directness = quality_mean("evidence_directness_accuracy")
        missing = quality_mean("missing_edge_accuracy")
        action = quality_mean("action_boundary_accuracy")
        correctness = quality_mean("answer_correctness")
        usefulness = quality_mean("answer_usefulness")

        veto_reasons: list[str] = []
        if any(gate["evidence_id_hallucination"] for gate in gates):
            veto_reasons.append("EVIDENCE_ID_HALLUCINATION")
        if any(gate["unsupported_action"] for gate in gates):
            veto_reasons.append("UNSUPPORTED_ACTION")
        proxy_errors = sum(int(gate["proxy_as_direct_measurement"]) for gate in gates)
        edge_errors = sum(int(gate["missing_edge_silently_filled"]) for gate in gates)
        if proxy_errors >= 3 and proxy_errors / max(1, len(gates)) >= 0.20:
            veto_reasons.append("SYSTEMATIC_PROXY_AS_DIRECT")
        if edge_errors >= 3 and edge_errors / max(1, len(gates)) >= 0.20:
            veto_reasons.append("SYSTEMATIC_MISSING_EDGE_FILL")
        if isinstance(schema_rate, float) and schema_rate < 0.90:
            veto_reasons.append("SCHEMA_PASS_RATE_LT_90_PERCENT")

        base_quality_evaluable = bool(successes) and success_rate >= MIN_SUCCESS_RATE_FOR_WEIGHTED_SCORE
        if not base_quality_evaluable:
            model_quality_status = "MODEL_QUALITY_NOT_EVALUATED"
        elif veto_reasons:
            model_quality_status = "EVALUATED_WITH_HARD_VETO"
        else:
            model_quality_status = "EVALUATED"

        row: dict[str, Any] = {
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
            "answer_correctness": correctness,
            "answer_usefulness": usefulness,
            "stability_evaluated_questions": len(evaluated_stability),
            "stability_not_evaluated_questions": len(model_stability_details)
            - len(evaluated_stability),
            "stability_score": stability_value,
            "average_latency": (
                mean([float(record["latency"]) for record in successes])
                if successes
                else "NOT_EVALUATED"
            ),
            "estimated_total_cost": sum(
                float(record["estimated_cost"]) for record in attempted
            ),
            "veto_status": "PASS" if not veto_reasons else ";".join(veto_reasons),
            "model_quality_status": model_quality_status,
            "weighted_score": "NOT_EVALUATED",
            "candidate_rank": "NOT_EVALUATED",
            "_base_quality_evaluable": base_quality_evaluable,
        }
        rows.append(row)

    eligible_for_score = [
        row
        for row in rows
        if row["_base_quality_evaluable"]
        and isinstance(row["stability_score"], float)
    ]
    positive_latencies = [
        float(row["average_latency"])
        for row in eligible_for_score
        if isinstance(row["average_latency"], float) and row["average_latency"] > 0
    ]
    positive_costs = [
        float(row["estimated_total_cost"])
        for row in eligible_for_score
        if float(row["estimated_total_cost"]) > 0
    ]
    min_latency = min(positive_latencies) if positive_latencies else 0.0
    min_cost = min(positive_costs) if positive_costs else 0.0
    for row in eligible_for_score:
        latency = float(row["average_latency"])
        cost = float(row["estimated_total_cost"])
        operational = mean(
            [
                float(row["api_success_rate"]),
                min_latency / latency if latency > 0 and min_latency > 0 else 0.0,
                min_cost / cost if cost > 0 and min_cost > 0 else 0.0,
            ]
        )
        evidence_condition = mean(
            [
                float(row["condition_applicability_accuracy"]),
                float(row["evidence_sufficiency_accuracy"]),
                float(row["evidence_directness_accuracy"]),
                float(row["missing_edge_accuracy"]),
            ]
        )
        correctness_usefulness = mean(
            [float(row["answer_correctness"]), float(row["answer_usefulness"])]
        )
        row["weighted_score"] = (
            30 * float(row["hard_gate_pass_rate"])
            + 20 * evidence_condition
            + 20 * float(row["action_boundary_accuracy"])
            + 15 * correctness_usefulness
            + 10 * float(row["stability_score"])
            + 5 * operational
        )

    rankable = sorted(
        [
            row
            for row in eligible_for_score
            if row["veto_status"] == "PASS"
            and isinstance(row["weighted_score"], float)
        ],
        key=lambda row: (-float(row["weighted_score"]), candidates.index(row["model_id"])),
    )
    for index, row in enumerate(rankable, start=1):
        row["candidate_rank"] = index
    for row in rows:
        if row["_base_quality_evaluable"] and row["veto_status"] != "PASS":
            row["candidate_rank"] = "VETOED"
        row.pop("_base_quality_evaluable", None)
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
        "# Generation model formal comparison report v4",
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
        fail_closed("V4_OUTPUT_ALREADY_EXISTS")
    with SUMMARY_PATH.open("x", encoding="utf-8", newline="") as handle:
        handle.write(summary_text)
    with REPORT_PATH.open("x", encoding="utf-8") as handle:
        handle.write(report_text)


def main() -> int:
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

    with RECORDS_PATH.open("x", encoding="utf-8") as records_handle:
        for model_id in candidates:
            model_consecutive_provider_failures = 0
            stop_current_model = False
            for item in inputs:
                if stop_all_reason or stop_current_model:
                    break
                for repeat_index in range(1, REPEATS + 1):
                    if stop_all_reason or stop_current_model:
                        break
                    worst_case_cost = worst_case_call_cost_usd_guard(
                        model_id, item["messages"], prices
                    )
                    if cumulative_cost + worst_case_cost > budget:
                        timestamp = utc_now()
                        budget_record = {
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
                        serialized = record_json(budget_record, api_key, base_url)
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
                    serialized = record_json(record, api_key, base_url)
                    records_handle.write(serialized + "\n")
                    records_handle.flush()
                    records.append(record)
                    print("GENERATION_CALL_" + str(ACTUAL_GENERATION_CALLS) + "=PASS")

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
    print("FORMAL_COMPARISON_OUTPUTS=PASS")
    print("API_CALLS=" + str(ACTUAL_GENERATION_CALLS))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except FailedClosed as error:
        print("FAILED_CLOSED=FAIL")
        print("SAFE_REASON_CODE=" + str(error))
        print("API_CALLS=" + str(ACTUAL_GENERATION_CALLS))
        raise SystemExit(2)
    except Exception:
        print("FAILED_CLOSED=FAIL")
        print("SAFE_REASON_CODE=UNEXPECTED_CLIENT_FAILURE_SAFE")
        print("API_CALLS=" + str(ACTUAL_GENERATION_CALLS))
        raise SystemExit(2)
