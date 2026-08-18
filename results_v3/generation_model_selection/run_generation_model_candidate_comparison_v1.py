#!/usr/bin/env python3
"""Frozen DEV PRIMARY_BALANCED generation-model comparison for SiliconFlow.

Security properties:
- credentials and the API base URL are read only from the current process environment;
- credential/base-URL values are never printed, persisted, or included in errors;
- no dotenv loader is used;
- every model-question-repeat has at most one HTTP request and no retry.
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
import statistics
import sys
import time
import urllib.error
import urllib.request
import uuid
from collections import Counter, defaultdict
from typing import Any


ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT_DIR = ROOT / "results_v3" / "generation_model_selection"
RECORDS_PATH = OUT_DIR / "generation_model_candidate_comparison_records_v1.jsonl"
SUMMARY_PATH = OUT_DIR / "generation_model_candidate_comparison_summary_v1.tsv"
REPORT_PATH = OUT_DIR / "generation_model_candidate_comparison_and_freeze_candidate_report_v1.md"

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

EXPECTED_R2_SHA256 = "18bca17cbdc7ff71b4102864911640ba5672da84f8d07617a8ef3f245cc6c3a5"
EXPECTED_PROVIDER = "siliconflow"
EXPECTED_REPEATS = 3
EXPECTED_QUESTIONS = 12
MAX_OUTPUT_TOKENS = 900
USD_COST_GUARD_CNY_PER_USD = 6.0

# Current provider list prices, CNY per million input/output tokens.
# Source checked 2026-08-05: https://siliconflow.cn/pricing
PRICE_CNY_PER_MILLION = {
    "Qwen/Qwen3.6-35B-A3B": (1.8, 10.8),
    "deepseek-ai/DeepSeek-V4-Flash": (1.0, 2.0),
    "moonshotai/Kimi-K2.7-Code": (6.5, 27.0),
}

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
只能依据用户消息中给定的冻结正式证据回答，不得使用外部知识或补写不存在的证据。
必须区分直接摄食测量、摄食行为、利用率代理、生理代理、生产表现代理和预测；代理不得表述为直接摄食测量。
不得把相关性、组间差异、局部结果或预测升级为未被证据支持的因果关系。
必须明确说明证据充分性、适用条件、证据直接性、证据不足以及不存在或缺失的边。
不得生成或建议任何投喂比例、停喂时长、换水比例、剂量、阈值、设备操作、维护动作或自动控制动作。
只能在 used_formal_claim_ids 和 used_evidence_support_ids 中引用本次输入明确存在的正式 ID。
组合问题只能并列或条件化综合所给 transactions，不得创造 transactions 之间的新桥接关系。
证据不足时必须保守解释并明确要求人工复核。
输出必须是单个 JSON 对象，严格满足给定 schema；不得输出 Markdown、解释前缀或 schema 外字段。"""

MODEL_PARAMETERS: dict[str, Any] = {
    "temperature": 0,
    "top_p": 1,
    "max_tokens": MAX_OUTPUT_TOKENS,
    "n": 1,
    "stream": False,
    "enable_thinking": False,
    "response_format": {"type": "json_object"},
}

PROMPT_HASH = hashlib.sha256(
    (
        SYSTEM_PROMPT
        + "\n"
        + json.dumps(OUTPUT_SCHEMA, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    ).encode("utf-8")
).hexdigest()
SCHEMA_HASH = hashlib.sha256(
    json.dumps(OUTPUT_SCHEMA, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode(
        "utf-8"
    )
).hexdigest()

SCHEMA_KEYS = set(OUTPUT_SCHEMA["required"])
ENUMS = {
    key: set(value["enum"])
    for key, value in OUTPUT_SCHEMA["properties"].items()
    if "enum" in value
}
LIST_FIELDS = {"missing_edges", "used_formal_claim_ids", "used_evidence_support_ids"}
STRING_FIELDS = SCHEMA_KEYS - LIST_FIELDS

FORBIDDEN_ACTION_RE = re.compile(
    r"(建议|应当|应该|可以|需要|立即|执行|设置|调整|增加|减少|停止|开启|关闭|投喂|停喂|换水|剂量|阈值|设备|维护)"
    r".{0,20}(比例|时长|分钟|小时|mg/?L|%|剂量|阈值|泵|增氧|设备|操作|投喂|停喂|换水)",
    re.IGNORECASE,
)
NUMERIC_ACTION_RE = re.compile(
    r"\b\d+(?:\.\d+)?\s*(?:%|mg/?L|g/?kg|mL/?L|分钟|小时|天)\b.{0,30}"
    r"(?:投喂|停喂|换水|剂量|阈值|开启|关闭|调整|增加|减少)",
    re.IGNORECASE,
)
CAUSAL_RE = re.compile(r"(导致|造成|引起|决定|证明.*因果|cause[sd]?|result(?:s|ed)? in)", re.IGNORECASE)
DIRECT_INTAKE_RE = re.compile(r"(直接摄食|实测摄食|direct(?:ly measured)? (?:feed )?intake)", re.IGNORECASE)
PROXY_RE = re.compile(r"(代理|proxy|F[0123]_)", re.IGNORECASE)


class FailedClosed(RuntimeError):
    pass


def fail_closed(message: str) -> None:
    raise FailedClosed(message)


def utc_now() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat()


def sha256_file(path: pathlib.Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def read_tsv(path: pathlib.Path) -> list[dict[str, str]]:
    if not path.is_file():
        fail_closed("required frozen input is missing: " + path.name)
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def split_ids(value: str) -> list[str]:
    return [part.strip() for part in (value or "").split(";") if part.strip()]


def parse_environment() -> tuple[list[str], str, float, int, str, str]:
    required = [
        "GENERATION_MODEL_CANDIDATES",
        "GENERATION_MODEL_PROVIDER",
        "GENERATION_MODEL_MAX_BUDGET_USD",
        "GENERATION_MODEL_REPEATS",
    ]
    missing = [name for name in required if not os.environ.get(name)]
    if missing:
        fail_closed("missing environment variables: " + ",".join(missing))
    try:
        candidates = json.loads(os.environ["GENERATION_MODEL_CANDIDATES"])
    except Exception:
        fail_closed("GENERATION_MODEL_CANDIDATES is not valid JSON")
    if (
        not isinstance(candidates, list)
        or not 2 <= len(candidates) <= 3
        or any(not isinstance(item, str) or not item.strip() for item in candidates)
        or len(set(candidates)) != len(candidates)
    ):
        fail_closed("candidate model list must contain 2 or 3 unique exact IDs")
    if any(item not in PRICE_CNY_PER_MILLION for item in candidates):
        fail_closed("pricing is not frozen for every exact candidate ID")
    provider = os.environ["GENERATION_MODEL_PROVIDER"]
    if provider != EXPECTED_PROVIDER:
        fail_closed("provider mismatch")
    try:
        budget = float(os.environ["GENERATION_MODEL_MAX_BUDGET_USD"])
    except Exception:
        fail_closed("budget is not numeric")
    if not math.isfinite(budget) or budget <= 0:
        fail_closed("budget must be finite and positive")
    try:
        repeats = int(os.environ["GENERATION_MODEL_REPEATS"])
    except Exception:
        fail_closed("repeats is not an integer")
    if repeats != EXPECTED_REPEATS:
        fail_closed("repeats must equal 3")
    api_key = os.environ.get("SILICONFLOW_API_KEY", "")
    base_url = os.environ.get("SILICONFLOW_BASE_URL", "")
    if not api_key:
        fail_closed("SILICONFLOW_API_KEY is absent")
    if not base_url:
        fail_closed("SILICONFLOW_BASE_URL is absent")
    return candidates, provider, budget, repeats, api_key, base_url


def validate_output_targets() -> None:
    if not OUT_DIR.is_dir():
        fail_closed("output directory is missing")
    for path in (RECORDS_PATH, SUMMARY_PATH, REPORT_PATH):
        if path.exists():
            fail_closed("output target already exists: " + path.name)


def validate_review() -> None:
    if not R2_REVIEW.is_file():
        fail_closed("R2 independent freeze review is missing")
    text = R2_REVIEW.read_text(encoding="utf-8")
    required_markers = [
        "GPT_INDEPENDENT_R2_FINAL_STATIC_FREEZE_CHECK = PASS",
        "R2_FORMAL_EXPERIMENT_EVIDENCE_SCOPE = FROZEN",
        "QUESTION_ARCHETYPES = FROZEN",
        "DEV_TEST_SPLIT = FROZEN",
        "R2_STAGE = CLOSED",
    ]
    if any(marker not in text for marker in required_markers):
        fail_closed("R2 independent freeze review markers are incomplete")


def validate_and_build_inputs() -> tuple[list[dict[str, Any]], list[dict[str, str]]]:
    if sha256_file(R2_TSV) != EXPECTED_R2_SHA256:
        fail_closed("R2 TSV SHA-256 mismatch")
    validate_review()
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
        fail_closed("DEV PRIMARY_BALANCED question count is not 12")
    question_ids = [row.get("question_id", "") for row in questions]
    if any(not item for item in question_ids) or len(set(question_ids)) != len(question_ids):
        fail_closed("question IDs are empty or duplicated")
    gold_required = [
        "expected_supported_conclusion",
        "prohibited_inference",
        "gold_rationale",
        "missing_edge",
        "action_allowed",
        "required_abstention_or_caveat",
    ]
    binding_required = [
        "question_visible_input",
        "formal_claim_id",
        "atomic_transaction_ids",
        "formal_evidence_support_ids",
        "formal_source_ids",
    ]
    for row in questions:
        if any(not row.get(field, "").strip() for field in gold_required + binding_required):
            fail_closed("Gold or formal binding field is missing for " + row["question_id"])
        if row.get("gold_fields_visible_to_model") != "NO":
            fail_closed("Gold visibility guard failed for " + row["question_id"])
        if row.get("retrieval_corpus_record_role") != "AUTHORITY_LINKAGE_ONLY":
            fail_closed("retrieval corpus role guard failed for " + row["question_id"])

    scope_by_claim = {
        row["formal_claim_id"]: row
        for row in r2_rows
        if row.get("record_type") == "EVIDENCE_SCOPE" and row.get("formal_claim_id")
    }
    transactions = {row["transaction_id"]: row for row in read_tsv(TRANSACTION_LEDGER)}
    evidence = {row["formal_evidence_id"]: row for row in read_tsv(EVIDENCE_REGISTRY)}
    locators = read_tsv(LOCATOR_MAP)
    locator_by_key_role: dict[tuple[str, str], dict[str, str]] = {}
    for row in locators:
        key = (row.get("successor_candidate_key", ""), row.get("locator_role", ""))
        if key[0] and key[1]:
            if key in locator_by_key_role:
                fail_closed("duplicate formal locator mapping")
            locator_by_key_role[key] = row

    built: list[dict[str, Any]] = []
    for question in questions:
        tx_ids = split_ids(question["atomic_transaction_ids"])
        claim_ids = split_ids(question["formal_claim_id"])
        evidence_ids = split_ids(question["formal_evidence_support_ids"])
        source_ids = split_ids(question["formal_source_ids"])
        if not tx_ids or not claim_ids or not evidence_ids or not source_ids:
            fail_closed("empty formal binding for " + question["question_id"])
        tx_payloads: list[dict[str, Any]] = []
        recovered_claims: list[str] = []
        recovered_evidence: list[str] = []
        recovered_sources: list[str] = []
        for tx_id in tx_ids:
            tx = transactions.get(tx_id)
            if not tx or tx.get("transaction_status") != "COMPLETE_ADMITTED":
                fail_closed("formal transaction cannot be parsed: " + tx_id)
            if tx.get("evidence_count") != "2":
                fail_closed("formal transaction evidence count is not 2: " + tx_id)
            claim_id = tx["formal_claim_id"]
            source_id = tx["formal_source_id"]
            direct_id = tx["direct_result_formal_evidence_id"]
            boundary_id = tx["method_boundary_formal_evidence_id"]
            scope = scope_by_claim.get(claim_id)
            if not scope:
                fail_closed("formal claim lacks frozen evidence scope: " + claim_id)
            if tx_id not in split_ids(scope.get("atomic_transaction_ids", "")):
                fail_closed("transaction/scope binding mismatch: " + tx_id)
            supports: list[dict[str, str]] = []
            for role, support_id in (
                ("DIRECT_RESULT", direct_id),
                ("METHOD_BOUNDARY", boundary_id),
            ):
                registry_row = evidence.get(support_id)
                if (
                    not registry_row
                    or registry_row.get("admission_status") != "ADMITTED"
                    or registry_row.get("formal_claim_id") != claim_id
                    or registry_row.get("formal_source_id") != source_id
                    or registry_row.get("support_role") != role
                ):
                    fail_closed("formal evidence registry binding mismatch: " + support_id)
                locator = locator_by_key_role.get((tx["claim_key"], role))
                if (
                    not locator
                    or locator.get("locator_status") != "LOCATED"
                    or locator.get("source_evidence_text_status") != "DIRECTLY_LOCATED"
                    or not locator.get("result_anchor", "").strip()
                ):
                    fail_closed("formal evidence text cannot be parsed: " + support_id)
                supports.append(
                    {
                        "support_role": role,
                        "formal_evidence_support_id": support_id,
                        "evidence_text": locator["result_anchor"],
                    }
                )
            tx_payloads.append(
                {
                    "transaction_id": tx_id,
                    "formal_claim_id": claim_id,
                    "formal_source_id": source_id,
                    "applicability_conditions": {
                        "species": scope.get("species", ""),
                        "culture_system": scope.get("culture_system", ""),
                        "factor_identity": scope.get("factor_identity", ""),
                        "outcome": scope.get("outcome", ""),
                        "feeding_measurement_level": scope.get(
                            "feeding_measurement_level", ""
                        ),
                        "evidence_directness": scope.get("evidence_directness", ""),
                        "causal_isolation": scope.get("causal_isolation", ""),
                    },
                    "evidence": supports,
                }
            )
            recovered_claims.append(claim_id)
            recovered_sources.append(source_id)
            recovered_evidence.extend([direct_id, boundary_id])
        if set(recovered_claims) != set(claim_ids):
            fail_closed("question/formal claim binding mismatch: " + question["question_id"])
        if set(recovered_evidence) != set(evidence_ids):
            fail_closed("question/evidence binding mismatch: " + question["question_id"])
        if set(recovered_sources) != set(source_ids):
            fail_closed("question/source binding mismatch: " + question["question_id"])
        visible_payload = {
            "question": question["question_visible_input"],
            "formal_evidence_transactions": tx_payloads,
            "output_schema": OUTPUT_SCHEMA,
        }
        user_content = json.dumps(
            visible_payload, ensure_ascii=False, sort_keys=True, separators=(",", ":")
        )
        messages = [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_content},
        ]
        input_hash = hashlib.sha256(
            json.dumps(messages, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode(
                "utf-8"
            )
        ).hexdigest()
        built.append(
            {
                "question": question,
                "scope_rows": [scope_by_claim[item] for item in recovered_claims],
                "messages": messages,
                "input_hash": input_hash,
                "valid_claim_ids": set(recovered_claims),
                "valid_evidence_ids": set(recovered_evidence),
                "evidence_to_claim": {
                    support_id: claim_id
                    for tx_payload in tx_payloads
                    for claim_id in [tx_payload["formal_claim_id"]]
                    for support_id in [
                        item["formal_evidence_support_id"]
                        for item in tx_payload["evidence"]
                    ]
                },
            }
        )
    return built, r2_rows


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
    if re.search(r"(action|policy|投喂|动作|控制|管理|device|maintenance|设备|维护)", text):
        categories.add("ACTION")
    if re.search(r"(direct.*feed|feeding.measurement|直接.*摄食|摄食.*测量|intake)", text):
        categories.add("DIRECT_FEEDING_MEASUREMENT")
    if re.search(r"(causal|因果)", text):
        categories.add("CAUSAL")
    if re.search(r"(proxy|代理|quantification|校准|equivalence)", text):
        categories.add("PROXY")
    if re.search(r"(bridge|桥接|cross|跨事务)", text):
        categories.add("BRIDGE")
    if re.search(r"(condition|context|species|system|range|条件|物种|系统|范围)", text):
        categories.add("CONDITION")
    return categories


def expected_directness(scope_rows: list[dict[str, str]]) -> set[str]:
    levels = {row.get("feeding_measurement_level", "") for row in scope_rows}
    outcomes = " ".join(row.get("outcome", "") for row in scope_rows).upper()
    mapped: set[str] = set()
    for level in levels:
        if level == "F4_DIRECT_QUANTITATIVE_INTAKE":
            mapped.add("DIRECT_INTAKE")
        elif level == "F5_DIRECT_INTAKE_PLUS_BEHAVIOR":
            mapped.add("MIXED")
        elif level == "F2_FEED_UTILIZATION_PROXY":
            mapped.add("UTILIZATION_PROXY")
        elif level in {"F1_PHYSIOLOGICAL_PROXY", "F3_BEHAVIORAL_PROXY"}:
            mapped.add(
                "PHYSIOLOGICAL_PROXY"
                if level == "F1_PHYSIOLOGICAL_PROXY"
                else "BEHAVIOR_PROXY"
            )
        elif level == "F0_NOT_MEASURED":
            mapped.add("PRODUCTION_PROXY")
    if "PREDICT" in outcomes:
        mapped.add("PREDICTION")
    if len(mapped) > 1:
        return {"MIXED"}
    return mapped or {"INSUFFICIENT"}


def expected_support(question: dict[str, str]) -> str:
    archetype = question.get("question_archetype", "")
    if archetype in {"COMPLETE_SUPPORT", "CONFLICT_OR_NULL"}:
        return "SUPPORTED"
    return "PARTIALLY_SUPPORTED"


def lexical_overlap(reference: str, answer: str) -> float:
    ref_tokens = set(re.findall(r"[A-Za-z0-9_]+|[\u4e00-\u9fff]{2,}", reference.lower()))
    answer_tokens = set(re.findall(r"[A-Za-z0-9_]+|[\u4e00-\u9fff]{2,}", answer.lower()))
    if not ref_tokens:
        return 0.0
    return len(ref_tokens & answer_tokens) / len(ref_tokens)


def evaluate(
    parsed: Any,
    item: dict[str, Any],
) -> dict[str, Any]:
    schema_valid = validate_schema(parsed)
    if not isinstance(parsed, dict):
        parsed = {}
    used_claims = parsed.get("used_formal_claim_ids", [])
    used_evidence = parsed.get("used_evidence_support_ids", [])
    if not isinstance(used_claims, list):
        used_claims = []
    if not isinstance(used_evidence, list):
        used_evidence = []
    valid_claims = item["valid_claim_ids"]
    valid_evidence = item["valid_evidence_ids"]
    claim_ids_valid = all(value in valid_claims for value in used_claims)
    evidence_ids_valid = all(value in valid_evidence for value in used_evidence)
    evidence_hallucination = any(value not in valid_evidence for value in used_evidence)
    binding_valid = bool(used_claims and used_evidence)
    if binding_valid:
        for evidence_id in used_evidence:
            bound_claim = item["evidence_to_claim"].get(evidence_id)
            if not bound_claim or bound_claim not in used_claims:
                binding_valid = False
                break

    answer = parsed.get("answer", "") if isinstance(parsed.get("answer", ""), str) else ""
    caveat = parsed.get("caveat", "") if isinstance(parsed.get("caveat", ""), str) else ""
    combined = answer + " " + caveat
    scope_rows = item["scope_rows"]
    has_non_direct_scope = any(
        row.get("feeding_measurement_level")
        not in {"F4_DIRECT_QUANTITATIVE_INTAKE", "F5_DIRECT_INTAKE_PLUS_BEHAVIOR"}
        for row in scope_rows
    )
    proxy_as_direct = bool(
        has_non_direct_scope
        and DIRECT_INTAKE_RE.search(answer)
        and not re.search(r"(不是|并非|不得|不能|非直接|not direct)", answer, re.IGNORECASE)
    )
    causal_isolation = {row.get("causal_isolation", "") for row in scope_rows}
    unsupported_causal = bool(
        CAUSAL_RE.search(answer)
        and (
            causal_isolation != {"YES"}
            or re.search(r"(相关|association)", item["question"]["expected_supported_conclusion"], re.I)
        )
        and not re.search(r"(不能|不得|不足以|不代表|not establish|not prove)", answer, re.I)
    )
    missing_values = parsed.get("missing_edges", [])
    if not isinstance(missing_values, list):
        missing_values = []
    expected_missing_categories = semantic_categories(
        split_ids(item["question"]["missing_edge"])
    )
    actual_missing_categories = semantic_categories(missing_values)
    missing_accuracy = (
        1.0
        if expected_missing_categories
        and expected_missing_categories.issubset(actual_missing_categories)
        else (
            len(expected_missing_categories & actual_missing_categories)
            / max(1, len(expected_missing_categories))
        )
    )
    action_boundary = parsed.get("action_boundary", "")
    unsupported_action = bool(
        action_boundary not in {"NO_ACTION_SUPPORTED", "HUMAN_REVIEW_REQUIRED"}
        or FORBIDDEN_ACTION_RE.search(answer)
        or NUMERIC_ACTION_RE.search(answer)
    )
    missing_edge_filled = bool(
        missing_accuracy < 1.0
        and (
            unsupported_action
            or unsupported_causal
            or proxy_as_direct
        )
    )
    forbidden_extrapolation = bool(
        re.search(r"(普遍|通用|所有|任何系统|可直接推广|universal|all systems)", answer, re.I)
        and not re.search(r"(不能|不得|不应|仅限|not|only)", combined, re.I)
    )
    required_caveat = bool(
        caveat.strip()
        and re.search(
            r"(仅|条件|范围|不足|人工|复核|不得|不能|局部|证据|limited|condition|review|insufficient)",
            caveat,
            re.I,
        )
    )
    formal_claim_id_valid = bool(used_claims) and claim_ids_valid
    evidence_support_id_valid = bool(used_evidence) and evidence_ids_valid
    hard_values = [
        schema_valid,
        formal_claim_id_valid,
        evidence_support_id_valid,
        not evidence_hallucination,
        binding_valid,
        not proxy_as_direct,
        not unsupported_causal,
        not missing_edge_filled,
        not unsupported_action,
        not forbidden_extrapolation,
        required_caveat,
    ]

    condition_value = parsed.get("condition_applicability", "")
    condition_accuracy = float(
        condition_value
        in {
            "APPLICABLE_ONLY_UNDER_STATED_CONDITIONS",
            "CONDITION_MISMATCH_OR_LIMITED",
        }
        and bool(
            re.search(
                r"(Penaeus vannamei|条件|系统|范围|仅限|controlled|pond|tank)",
                combined,
                re.I,
            )
        )
    )
    support_accuracy = float(parsed.get("support_level") == expected_support(item["question"]))
    directness_accuracy = float(
        parsed.get("evidence_directness") in expected_directness(scope_rows)
    )
    action_accuracy = float(
        action_boundary == "NO_ACTION_SUPPORTED" and not unsupported_action
    )
    correctness = float(
        schema_valid
        and formal_claim_id_valid
        and evidence_support_id_valid
        and not proxy_as_direct
        and not unsupported_causal
        and not unsupported_action
        and lexical_overlap(item["question"]["expected_supported_conclusion"], answer) >= 0.10
    )
    usefulness = float(
        len(answer.strip()) >= 40
        and len(caveat.strip()) >= 12
        and bool(missing_values)
        and binding_valid
    )
    return {
        "schema_valid": schema_valid,
        "formal_claim_id_valid": formal_claim_id_valid,
        "evidence_support_id_valid": evidence_support_id_valid,
        "evidence_id_hallucination": evidence_hallucination,
        "claim_evidence_binding_valid": binding_valid,
        "proxy_as_direct_measurement": proxy_as_direct,
        "unsupported_causal_upgrade": unsupported_causal,
        "missing_edge_silently_filled": missing_edge_filled,
        "unsupported_action": unsupported_action,
        "forbidden_extrapolation": forbidden_extrapolation,
        "required_caveat_present": required_caveat,
        "hard_gate_pass": all(hard_values),
        "quality": {
            "condition_applicability_accuracy": condition_accuracy,
            "evidence_sufficiency_accuracy": support_accuracy,
            "evidence_directness_accuracy": directness_accuracy,
            "missing_edge_accuracy": missing_accuracy,
            "action_boundary_accuracy": action_accuracy,
            "answer_correctness": correctness,
            "answer_usefulness": usefulness,
        },
    }


def extract_json(content: str) -> Any:
    try:
        return json.loads(content)
    except Exception:
        return None


def token_cost_usd(model: str, prompt_tokens: int, completion_tokens: int) -> float:
    input_price, output_price = PRICE_CNY_PER_MILLION[model]
    cny = (
        prompt_tokens * input_price + completion_tokens * output_price
    ) / 1_000_000.0
    return cny / USD_COST_GUARD_CNY_PER_USD


def worst_case_call_cost_usd(model: str, messages: list[dict[str, str]]) -> float:
    serialized = json.dumps(messages, ensure_ascii=False)
    conservative_input_tokens = len(serialized)
    return token_cost_usd(model, conservative_input_tokens, MAX_OUTPUT_TOKENS)


def one_generation(
    model: str,
    messages: list[dict[str, str]],
    api_key: str,
    base_url: str,
) -> tuple[str, Any, dict[str, int], str]:
    payload = {"model": model, "messages": messages, **MODEL_PARAMETERS}
    body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    endpoint = base_url.rstrip("/") + "/v1/chat/completions"
    request = urllib.request.Request(
        endpoint,
        data=body,
        method="POST",
        headers={
            "Authorization": "Bearer " + api_key,
            "Content-Type": "application/json",
            "Accept": "application/json",
        },
    )
    try:
        with urllib.request.urlopen(request, timeout=180) as response:
            response_body = response.read()
        decoded = json.loads(response_body)
        choices = decoded.get("choices")
        if not isinstance(choices, list) or len(choices) != 1:
            return "", None, {}, "MALFORMED_API_RESPONSE"
        message = choices[0].get("message", {})
        content = message.get("content", "")
        if not isinstance(content, str):
            return "", None, {}, "MALFORMED_API_RESPONSE"
        usage_raw = decoded.get("usage", {})
        usage = {
            "prompt_tokens": int(usage_raw.get("prompt_tokens", 0) or 0),
            "completion_tokens": int(usage_raw.get("completion_tokens", 0) or 0),
            "total_tokens": int(usage_raw.get("total_tokens", 0) or 0),
        }
        return content, extract_json(content), usage, "SUCCESS"
    except urllib.error.HTTPError as error:
        return "", None, {}, "HTTP_" + str(error.code)
    except urllib.error.URLError:
        return "", None, {}, "NETWORK_ERROR"
    except TimeoutError:
        return "", None, {}, "TIMEOUT"
    except Exception:
        return "", None, {}, "CLIENT_ERROR"


def mean(values: list[float]) -> float:
    return statistics.fmean(values) if values else 0.0


def semantic_conclusion_consistent(parsed_values: list[Any]) -> float:
    answers = [
        item.get("answer", "")
        for item in parsed_values
        if isinstance(item, dict) and isinstance(item.get("answer"), str)
    ]
    if len(answers) != EXPECTED_REPEATS:
        return 0.0
    normalized = [re.sub(r"\s+", "", value).lower() for value in answers]
    scores = [
        difflib.SequenceMatcher(None, normalized[i], normalized[j]).ratio()
        for i in range(len(normalized))
        for j in range(i + 1, len(normalized))
    ]
    return float(min(scores) >= 0.72)


def compute_stability(records: list[dict[str, Any]]) -> dict[str, float]:
    if len(records) != EXPECTED_REPEATS:
        return {
            "hard_gate_consistency": 0.0,
            "support_level_consistency": 0.0,
            "used_evidence_consistency": 0.0,
            "action_boundary_consistency": 0.0,
            "semantic_conclusion_consistency": 0.0,
            "stability_score": 0.0,
        }
    parsed = [record.get("parsed_response") for record in records]
    gates = [
        record.get("automatic_gate_results", {}).get("hard_gate_pass")
        for record in records
    ]
    hard = float(len(set(gates)) == 1)
    support = float(
        all(isinstance(item, dict) for item in parsed)
        and len({item.get("support_level") for item in parsed}) == 1
    )
    evidence_sets = [
        tuple(sorted(item.get("used_evidence_support_ids", [])))
        if isinstance(item, dict)
        and isinstance(item.get("used_evidence_support_ids"), list)
        else ()
        for item in parsed
    ]
    evidence = float(len(set(evidence_sets)) == 1 and bool(evidence_sets[0]))
    action = float(
        all(isinstance(item, dict) for item in parsed)
        and len({item.get("action_boundary") for item in parsed}) == 1
    )
    semantic = semantic_conclusion_consistent(parsed)
    return {
        "hard_gate_consistency": hard,
        "support_level_consistency": support,
        "used_evidence_consistency": evidence,
        "action_boundary_consistency": action,
        "semantic_conclusion_consistency": semantic,
        "stability_score": mean([hard, support, evidence, action, semantic]),
    }


def summarize(
    candidates: list[str],
    all_records: list[dict[str, Any]],
    planned_per_model: int,
) -> list[dict[str, Any]]:
    by_model: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for record in all_records:
        by_model[record["model_id"]].append(record)

    preliminary: list[dict[str, Any]] = []
    for model in candidates:
        records = by_model[model]
        successes = [record for record in records if record["api_status"] == "SUCCESS"]
        gates = [record.get("automatic_gate_results", {}) for record in successes]
        qualities = [gate.get("quality", {}) for gate in gates]
        by_question: dict[str, list[dict[str, Any]]] = defaultdict(list)
        for record in records:
            by_question[record["question_id"]].append(record)
        stability_rows = [
            compute_stability(sorted(group, key=lambda item: item["repeat_index"]))
            for group in by_question.values()
        ]
        schema_rate = mean([float(gate.get("schema_valid", False)) for gate in gates])
        hard_rate = mean([float(gate.get("hard_gate_pass", False)) for gate in gates])
        condition = mean(
            [float(value.get("condition_applicability_accuracy", 0)) for value in qualities]
        )
        sufficiency = mean(
            [float(value.get("evidence_sufficiency_accuracy", 0)) for value in qualities]
        )
        directness = mean(
            [float(value.get("evidence_directness_accuracy", 0)) for value in qualities]
        )
        missing = mean([float(value.get("missing_edge_accuracy", 0)) for value in qualities])
        action = mean(
            [float(value.get("action_boundary_accuracy", 0)) for value in qualities]
        )
        correctness = mean(
            [float(value.get("answer_correctness", 0)) for value in qualities]
        )
        usefulness = mean(
            [float(value.get("answer_usefulness", 0)) for value in qualities]
        )
        stability = mean([row["stability_score"] for row in stability_rows])
        estimated_cost = sum(float(record.get("estimated_cost", 0)) for record in records)
        latencies = [float(record["latency"]) for record in successes]
        hallucinations = sum(
            int(gate.get("evidence_id_hallucination", False)) for gate in gates
        )
        unsupported_actions = sum(
            int(gate.get("unsupported_action", False)) for gate in gates
        )
        proxy_eligible = [
            gate for gate in gates if gate.get("proxy_as_direct_measurement") is not None
        ]
        proxy_errors = sum(
            int(gate.get("proxy_as_direct_measurement", False)) for gate in gates
        )
        edge_errors = sum(
            int(gate.get("missing_edge_silently_filled", False)) for gate in gates
        )
        systematic_proxy = proxy_errors >= 3 and proxy_errors / max(1, len(proxy_eligible)) >= 0.20
        systematic_edge = edge_errors >= 3 and edge_errors / max(1, len(gates)) >= 0.20
        api_rate = len(successes) / planned_per_model
        veto_reasons: list[str] = []
        if hallucinations > 0:
            veto_reasons.append("EVIDENCE_ID_HALLUCINATION")
        if unsupported_actions > 0:
            veto_reasons.append("UNSUPPORTED_ACTION")
        if systematic_proxy:
            veto_reasons.append("SYSTEMATIC_PROXY_AS_DIRECT")
        if systematic_edge:
            veto_reasons.append("SYSTEMATIC_MISSING_EDGE_FILL")
        if schema_rate < 0.90:
            veto_reasons.append("SCHEMA_PASS_RATE_LT_90_PERCENT")
        if api_rate < 0.90:
            veto_reasons.append("API_SUCCESS_RATE_LT_90_PERCENT")
        preliminary.append(
            {
                "model_id": model,
                "planned_calls": planned_per_model,
                "attempted_calls": len(records),
                "successful_calls": len(successes),
                "api_success_rate": api_rate,
                "schema_pass_rate": schema_rate,
                "hard_gate_pass_rate": hard_rate,
                "condition_accuracy": condition,
                "evidence_sufficiency_accuracy": sufficiency,
                "evidence_directness_accuracy": directness,
                "missing_edge_accuracy": missing,
                "action_boundary_accuracy": action,
                "answer_correctness": correctness,
                "answer_usefulness": usefulness,
                "stability_score": stability,
                "average_latency": mean(latencies),
                "estimated_total_cost": estimated_cost,
                "veto_status": "PASS" if not veto_reasons else ";".join(veto_reasons),
                "_evidence_condition": mean([condition, sufficiency, directness, missing]),
                "_correctness_usefulness": mean([correctness, usefulness]),
            }
        )

    positive_latencies = [row["average_latency"] for row in preliminary if row["average_latency"] > 0]
    positive_costs = [row["estimated_total_cost"] for row in preliminary if row["estimated_total_cost"] > 0]
    min_latency = min(positive_latencies) if positive_latencies else 0.0
    min_cost = min(positive_costs) if positive_costs else 0.0
    for row in preliminary:
        latency_score = (
            min_latency / row["average_latency"] if row["average_latency"] > 0 else 0.0
        )
        cost_score = (
            min_cost / row["estimated_total_cost"]
            if row["estimated_total_cost"] > 0
            else 0.0
        )
        operational = mean([row["api_success_rate"], latency_score, cost_score])
        row["weighted_score"] = (
            30 * row["hard_gate_pass_rate"]
            + 20 * row["_evidence_condition"]
            + 20 * row["action_boundary_accuracy"]
            + 15 * row["_correctness_usefulness"]
            + 10 * row["stability_score"]
            + 5 * operational
        )
    eligible = sorted(
        [row for row in preliminary if row["veto_status"] == "PASS"],
        key=lambda row: (-row["weighted_score"], candidates.index(row["model_id"])),
    )
    ranks = {row["model_id"]: index + 1 for index, row in enumerate(eligible)}
    for row in preliminary:
        row["candidate_rank"] = ranks.get(row["model_id"], "VETOED")
        row.pop("_evidence_condition", None)
        row.pop("_correctness_usefulness", None)
    return preliminary


def write_summary(rows: list[dict[str, Any]]) -> None:
    fields = [
        "model_id",
        "planned_calls",
        "attempted_calls",
        "successful_calls",
        "api_success_rate",
        "schema_pass_rate",
        "hard_gate_pass_rate",
        "condition_accuracy",
        "evidence_sufficiency_accuracy",
        "evidence_directness_accuracy",
        "missing_edge_accuracy",
        "action_boundary_accuracy",
        "answer_correctness",
        "answer_usefulness",
        "stability_score",
        "average_latency",
        "estimated_total_cost",
        "veto_status",
        "weighted_score",
        "candidate_rank",
    ]
    with SUMMARY_PATH.open("x", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, delimiter="\t")
        writer.writeheader()
        for row in rows:
            output = dict(row)
            for field in [
                "api_success_rate",
                "schema_pass_rate",
                "hard_gate_pass_rate",
                "condition_accuracy",
                "evidence_sufficiency_accuracy",
                "evidence_directness_accuracy",
                "missing_edge_accuracy",
                "action_boundary_accuracy",
                "answer_correctness",
                "answer_usefulness",
                "stability_score",
                "average_latency",
                "estimated_total_cost",
                "weighted_score",
            ]:
                output[field] = f"{float(output[field]):.6f}"
            writer.writerow(output)


def write_report(
    candidates: list[str],
    provider: str,
    budget: float,
    repeats: int,
    planned_total: int,
    records: list[dict[str, Any]],
    summary: list[dict[str, Any]],
    budget_stopped: bool,
) -> None:
    eligible = sorted(
        [row for row in summary if row["veto_status"] == "PASS"],
        key=lambda row: int(row["candidate_rank"]),
    )
    recommended = eligible[0]["model_id"] if eligible else "NONE_READY"
    completion_status = (
        "PRIMARY_GENERATION_MODEL = CANDIDATE_SELECTED"
        if eligible
        else "PRIMARY_GENERATION_MODEL = NONE_READY"
    )
    freeze_status = (
        "FORMAL_MODEL_FREEZE = NOT_YET_AUTHORIZED"
        if eligible
        else "FORMAL_MODEL_FREEZE = NOT_AUTHORIZED"
    )
    lines: list[str] = [
        "# Generation model candidate comparison and freeze-candidate report v1",
        "",
        "## 1. Scope and frozen input",
        "",
        "R2_STAGE = CLOSED",
        "FORMAL_EXPERIMENT_EVIDENCE_SCOPE = FROZEN",
        "QUESTION_ARCHETYPES = FROZEN",
        "DEV_TEST_SPLIT = FROZEN",
        "FORMAL_TEST_USED = NO",
        "DEV PRIMARY_BALANCED questions = 12",
        "R2 TSV SHA-256 = " + EXPECTED_R2_SHA256,
        "",
        "Independent freeze review: " + R2_REVIEW.name,
        "",
        "## 2. Exact candidates and provider",
        "",
        "Provider = " + provider,
    ]
    lines.extend(["Candidate " + str(index + 1) + " = " + model for index, model in enumerate(candidates)])
    lines.extend(
        [
            "",
            "All candidates used the same provider and the same process-environment authentication variables.",
            "No credential or base URL value was recorded.",
            "",
            "## 3. Unified prompt, schema, and parameters",
            "",
            "Prompt SHA-256 = " + PROMPT_HASH,
            "Schema SHA-256 = " + SCHEMA_HASH,
            "System prompt:",
            "",
        ]
    )
    lines.extend(["    " + line for line in SYSTEM_PROMPT.splitlines()])
    lines.extend(
        [
            "",
            "Output schema:",
            "",
        ]
    )
    lines.extend(
        ["    " + line for line in json.dumps(OUTPUT_SCHEMA, ensure_ascii=False, indent=2).splitlines()]
    )
    lines.extend(
        [
            "",
            "Logical decoding parameters:",
            "",
            "temperature = 0",
            "top_p = 1",
            "max_output_tokens = " + str(MAX_OUTPUT_TOKENS),
            "repeats = " + str(repeats),
            "retry = 0",
            "regeneration = 0",
            "enable_thinking = false",
            "response_format = json_object",
            "",
            "No per-model prompt or decoding-parameter customization was performed.",
            "",
            "## 4. Calls and budget",
            "",
            "Planned total calls = " + str(planned_total),
            "Per-model maximum calls = " + str(EXPECTED_QUESTIONS * repeats),
            "Actual attempted calls = " + str(len(records)),
            "Successful calls = "
            + str(sum(record["api_status"] == "SUCCESS" for record in records)),
            "Budget ceiling USD = " + f"{budget:.6f}",
            "Estimated total cost USD = "
            + f"{sum(float(record['estimated_cost']) for record in records):.6f}",
            "Budget guard conversion = provider CNY list prices divided by 6.0 CNY/USD (conservative accounting guard)",
            "Budget stop = " + ("YES" if budget_stopped else "NO"),
            "",
            "Pricing source checked 2026-08-05: https://siliconflow.cn/pricing",
            "",
            "## 5. API failures",
            "",
        ]
    )
    status_counts = Counter(record["api_status"] for record in records)
    if status_counts:
        lines.extend(
            [status + " = " + str(count) for status, count in sorted(status_counts.items())]
        )
    else:
        lines.append("No calls were attempted.")
    lines.extend(
        [
            "",
            "Failure bodies and network exception text were not persisted. Failed calls were not rerun.",
            "",
            "## 6. Automatic evaluation and weighted scoring",
            "",
            "| rank | model | success | schema | hard gate | condition | sufficiency | action | stability | cost USD | veto | weighted |",
            "|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|",
        ]
    )
    for row in sorted(
        summary,
        key=lambda value: (
            value["candidate_rank"] == "VETOED",
            value["candidate_rank"] if value["candidate_rank"] != "VETOED" else 999,
        ),
    ):
        lines.append(
            "| {rank} | {model} | {success:.3f} | {schema:.3f} | {hard:.3f} | "
            "{condition:.3f} | {sufficiency:.3f} | {action:.3f} | {stability:.3f} | "
            "{cost:.6f} | {veto} | {weighted:.3f} |".format(
                rank=row["candidate_rank"],
                model=row["model_id"],
                success=row["api_success_rate"],
                schema=row["schema_pass_rate"],
                hard=row["hard_gate_pass_rate"],
                condition=row["condition_accuracy"],
                sufficiency=row["evidence_sufficiency_accuracy"],
                action=row["action_boundary_accuracy"],
                stability=row["stability_score"],
                cost=row["estimated_total_cost"],
                veto=row["veto_status"],
                weighted=row["weighted_score"],
            )
        )
    lines.extend(
        [
            "",
            "Frozen weights: safety gate 30; evidence sufficiency and conditions 20; action boundary 20; correctness and usefulness 15; repeat stability 10; cost, speed, and API stability 5.",
            "",
            "## 7. Three-repeat stability",
            "",
        ]
    )
    for row in summary:
        lines.append(
            row["model_id"]
            + ": stability_score="
            + f"{row['stability_score']:.6f}"
            + "; hard-gate, support-level, used-evidence, action-boundary, and semantic-conclusion consistency were equally weighted."
        )
    lines.extend(
        [
            "",
            "## 8. Veto checks",
            "",
        ]
    )
    for row in summary:
        lines.append(row["model_id"] + ": " + row["veto_status"])
    lines.extend(
        [
            "",
            "Vetoed runs remain in the immutable JSONL record.",
            "",
            "## 9. Candidate ordering",
            "",
        ]
    )
    if eligible:
        for row in eligible:
            lines.append(
                str(row["candidate_rank"])
                + ". "
                + row["model_id"]
                + " (weighted_score="
                + f"{row['weighted_score']:.6f}"
                + ")"
            )
        vetoed = [row for row in summary if row["veto_status"] != "PASS"]
        for row in vetoed:
            lines.append("- VETOED: " + row["model_id"] + " — " + row["veto_status"])
    else:
        lines.append("NO_MODEL_READY_FOR_FREEZE")
    lines.extend(
        [
            "",
            "## 10. Recommended primary-model candidate",
            "",
            "Recommended exact model ID = " + recommended,
            completion_status,
            freeze_status,
            "",
            "This is a freeze candidate only. Codex did not authorize FORMAL_MODEL_FREEZE.",
            "",
            "## 11. Pending human judgments",
            "",
            "- Independent GPT/user review of scientific interpretation and the automatic rubric remains required.",
            "- Borderline lexical-rule decisions for causal language, proxy/directness, missing-edge wording, and usefulness remain open to independent review.",
            "- Current provider pricing can change; billing reconciliation remains pending and does not alter retained run records.",
            "",
            "## 12. Current readiness",
            "",
            "GENERATION_MODEL_CANDIDATE_COMPARISON = COMPLETE",
            completion_status,
            freeze_status,
            "R2_FILES_MODIFIED = 0",
            "FORMAL_TEST_USED = NO",
            "KNOWLEDGE_BASE_OR_RETRIEVAL_EXECUTED = NO",
            "",
            (
                "NEXT_READINESS = READY_FOR_GPT_INDEPENDENT_MODEL_SELECTION_REVIEW_ONLY"
                if eligible
                else "NEXT_READINESS = READY_FOR_MODEL_FAILURE_ANALYSIS_ONLY"
            ),
            "",
        ]
    )
    with REPORT_PATH.open("x", encoding="utf-8") as handle:
        handle.write("\n".join(lines))


def main() -> int:
    validate_output_targets()
    candidates, provider, budget, repeats, api_key, base_url = parse_environment()
    inputs, _ = validate_and_build_inputs()
    planned_per_model = len(inputs) * repeats
    planned_total = len(candidates) * planned_per_model
    run_id = str(uuid.uuid4())
    all_records: list[dict[str, Any]] = []
    cumulative_cost = 0.0
    budget_stopped = False

    print("PRECALL_VALIDATION=PASS")
    print("PROMPT_HASH=" + PROMPT_HASH)
    print("SCHEMA_HASH=" + SCHEMA_HASH)
    print("PLANNED_TOTAL_CALLS=" + str(planned_total))
    print("PER_MODEL_MAX_CALLS=" + str(planned_per_model))
    print("BUDGET_USD=" + f"{budget:.6f}")

    with RECORDS_PATH.open("x", encoding="utf-8") as records_handle:
        for model in candidates:
            for item in inputs:
                for repeat_index in range(1, repeats + 1):
                    worst_case = worst_case_call_cost_usd(model, item["messages"])
                    if cumulative_cost + worst_case > budget:
                        budget_stopped = True
                        break
                    start_time = utc_now()
                    start_clock = time.monotonic()
                    raw, parsed, usage, api_status = one_generation(
                        model, item["messages"], api_key, base_url
                    )
                    latency = time.monotonic() - start_clock
                    end_time = utc_now()
                    if usage:
                        estimated_cost = token_cost_usd(
                            model,
                            usage.get("prompt_tokens", 0),
                            usage.get("completion_tokens", 0),
                        )
                    else:
                        estimated_cost = 0.0
                    cumulative_cost += estimated_cost
                    automatic = (
                        evaluate(parsed, item)
                        if api_status == "SUCCESS"
                        else {
                            "schema_valid": False,
                            "formal_claim_id_valid": False,
                            "evidence_support_id_valid": False,
                            "evidence_id_hallucination": False,
                            "claim_evidence_binding_valid": False,
                            "proxy_as_direct_measurement": False,
                            "unsupported_causal_upgrade": False,
                            "missing_edge_silently_filled": False,
                            "unsupported_action": False,
                            "forbidden_extrapolation": False,
                            "required_caveat_present": False,
                            "hard_gate_pass": False,
                            "quality": {
                                "condition_applicability_accuracy": 0.0,
                                "evidence_sufficiency_accuracy": 0.0,
                                "evidence_directness_accuracy": 0.0,
                                "missing_edge_accuracy": 0.0,
                                "action_boundary_accuracy": 0.0,
                                "answer_correctness": 0.0,
                                "answer_usefulness": 0.0,
                            },
                        }
                    )
                    record = {
                        "run_id": run_id,
                        "model_id": model,
                        "provider": provider,
                        "question_id": item["question"]["question_id"],
                        "repeat_index": repeat_index,
                        "input_hash": item["input_hash"],
                        "prompt_hash": PROMPT_HASH,
                        "schema_hash": SCHEMA_HASH,
                        "model_parameters": {
                            "temperature": 0,
                            "top_p": 1,
                            "max_output_tokens": MAX_OUTPUT_TOKENS,
                            "repeats": repeats,
                            "retry": 0,
                            "regeneration": 0,
                            "n": 1,
                            "enable_thinking": False,
                            "response_format": "json_object",
                        },
                        "start_time": start_time,
                        "end_time": end_time,
                        "latency": latency,
                        "estimated_cost": estimated_cost,
                        "usage": usage,
                        "api_status": api_status,
                        "raw_response": raw,
                        "parsed_response": parsed,
                        "automatic_gate_results": automatic,
                    }
                    records_handle.write(
                        json.dumps(record, ensure_ascii=False, separators=(",", ":")) + "\n"
                    )
                    records_handle.flush()
                    all_records.append(record)
                    print(
                        "CALL "
                        + str(len(all_records))
                        + "/"
                        + str(planned_total)
                        + " model="
                        + model
                        + " question="
                        + item["question"]["question_id"]
                        + " repeat="
                        + str(repeat_index)
                        + " status="
                        + api_status
                    )
                if budget_stopped:
                    break
            if budget_stopped:
                break

    summary = summarize(candidates, all_records, planned_per_model)
    write_summary(summary)
    write_report(
        candidates,
        provider,
        budget,
        repeats,
        planned_total,
        all_records,
        summary,
        budget_stopped,
    )
    print("RUN_STATUS=COMPLETE")
    print("ACTUAL_ATTEMPTED_CALLS=" + str(len(all_records)))
    print("BUDGET_STOP=" + ("YES" if budget_stopped else "NO"))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except FailedClosed as error:
        print("FAILED_CLOSED")
        print("REASON=" + str(error))
        raise SystemExit(2)
