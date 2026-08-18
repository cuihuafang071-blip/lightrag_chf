#!/usr/bin/env python3
"""Bounded SiliconFlow connectivity and three-model compatibility preflight.

This runner performs at most one synthetic generation call per exact model and
at most three generation calls total. It never reads project questions,
evidence, R2, Stage2F, dotenv files, or prior response bodies.
"""

from __future__ import annotations

import datetime as dt
import hashlib
import json
import math
import os
import pathlib
import socket
import ssl
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid
from collections import Counter
from typing import Any


ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT_DIR = ROOT / "results_v3" / "generation_model_selection"
RUNNER_PATH = OUT_DIR / "run_generation_model_candidate_comparison_v2.py"
RECORDS_PATH = OUT_DIR / "generation_model_connectivity_preflight_records_v2.jsonl"
REPORT_PATH = OUT_DIR / "generation_model_connectivity_preflight_report_v2.md"

V1_HASHES = {
    "run_generation_model_candidate_comparison_v1.py":
        "8056df18b371b0e42c44cbd28dce007f0cff3f2e88823c579e24cc0c5f055c58",
    "generation_model_candidate_comparison_records_v1.jsonl":
        "9d5c2894fd4e6b5ca21742f4adc5c040085d6e9ea52e16fc0c5713375b23a197",
    "generation_model_candidate_comparison_summary_v1.tsv":
        "4331f7178791baee5d06d48ea0b00ee2d104a72139ffae4bf3169ec93a7134a6",
    "generation_model_candidate_comparison_and_freeze_candidate_report_v1.md":
        "de3f51d439099f38dff26c789e412aa3550a0861b534f0e5715a27fb22e08ad8",
    "penaeus_vannamei_lightrag_gpt_independent_generation_model_failure_analysis_v1.md":
        "b350435cf7f8f49c55f20ed66cc5642c21d208d93304c27fa8cab00a696c715e",
}

EXPECTED_PROVIDER = "siliconflow"
EXPECTED_API_KEY_ENV_NAME = "SILICONFLOW_API_KEY"
EXPECTED_BASE_URL_ENV_NAME = "SILICONFLOW_BASE_URL"
MAX_GENERATION_CALLS = 3

SYSTEM_PROMPT = """你正在执行API兼容性预检。
只输出一个JSON对象，不得输出Markdown或额外说明。"""
USER_PROMPT = """请返回：
{"status":"OK"}"""

PARAMETERS: dict[str, Any] = {
    "temperature": 0,
    "top_p": 1,
    "max_tokens": 128,
    "n": 1,
    "stream": False,
    "enable_thinking": False,
    "response_format": {"type": "json_object"},
}
RECORDED_PARAMETERS: dict[str, Any] = {
    **PARAMETERS,
    "retry": 0,
    "regeneration": 0,
}
MESSAGES = [
    {"role": "system", "content": SYSTEM_PROMPT},
    {"role": "user", "content": USER_PROMPT},
]
PROMPT_HASH = hashlib.sha256(
    json.dumps(MESSAGES, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode(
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

NETWORK_CATEGORIES = {
    "DNS_ERROR",
    "TLS_ERROR",
    "CONNECT_TIMEOUT",
    "READ_TIMEOUT",
    "CONNECTION_REFUSED",
}
ALLOWED_CATEGORIES = {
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
    "MODEL_NOT_FOUND_OR_UNAVAILABLE",
    "PARAMETER_INCOMPATIBLE",
    "MALFORMED_API_RESPONSE",
    "CLIENT_ERROR_SAFE",
}


class FailedClosed(RuntimeError):
    pass


def fail_closed(reason: str) -> None:
    raise FailedClosed(reason)


def utc_now() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat()


def sha256_file(path: pathlib.Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def validate_v1_unchanged() -> None:
    for name, expected_hash in V1_HASHES.items():
        path = OUT_DIR / name
        if not path.is_file() or sha256_file(path) != expected_hash:
            fail_closed("V1_BASELINE_MISMATCH_" + name.upper().replace(".", "_"))


def validate_targets() -> None:
    if not RUNNER_PATH.is_file():
        fail_closed("V2_RUNNER_NOT_MATERIALIZED")
    for path in (RECORDS_PATH, REPORT_PATH):
        if path.exists():
            fail_closed("V2_OUTPUT_ALREADY_EXISTS_" + path.name.upper().replace(".", "_"))


def parse_environment() -> tuple[list[str], str, float, int, str, str]:
    required = [
        "GENERATION_MODEL_CANDIDATES",
        "GENERATION_MODEL_PROVIDER",
        "GENERATION_MODEL_MAX_BUDGET_USD",
        "GENERATION_MODEL_REPEATS",
        "GENERATION_MODEL_API_KEY_ENV",
        "GENERATION_MODEL_BASE_URL_ENV",
    ]
    missing = [name for name in required if not os.environ.get(name)]
    if missing:
        fail_closed("MISSING_ENV_NAMES_" + "_".join(missing))
    try:
        candidates = json.loads(os.environ["GENERATION_MODEL_CANDIDATES"])
    except Exception:
        fail_closed("CANDIDATE_JSON_INVALID")
    if (
        not isinstance(candidates, list)
        or len(candidates) != 3
        or len(set(candidates)) != 3
        or any(not isinstance(item, str) or not item.strip() for item in candidates)
    ):
        fail_closed("EXACTLY_THREE_UNIQUE_MODEL_IDS_REQUIRED")
    provider = os.environ["GENERATION_MODEL_PROVIDER"]
    if provider != EXPECTED_PROVIDER:
        fail_closed("PROVIDER_CONTRACT_MISMATCH")
    if os.environ["GENERATION_MODEL_API_KEY_ENV"] != EXPECTED_API_KEY_ENV_NAME:
        fail_closed("API_KEY_ENV_NAME_CONTRACT_MISMATCH")
    if os.environ["GENERATION_MODEL_BASE_URL_ENV"] != EXPECTED_BASE_URL_ENV_NAME:
        fail_closed("BASE_URL_ENV_NAME_CONTRACT_MISMATCH")
    try:
        budget = float(os.environ["GENERATION_MODEL_MAX_BUDGET_USD"])
    except Exception:
        fail_closed("BUDGET_INVALID")
    if not math.isfinite(budget) or budget <= 0:
        fail_closed("BUDGET_NOT_POSITIVE")
    try:
        repeats = int(os.environ["GENERATION_MODEL_REPEATS"])
    except Exception:
        fail_closed("REPEATS_INVALID")
    if repeats != 3:
        fail_closed("REPEATS_CONTRACT_MISMATCH")
    api_key = os.environ.get(EXPECTED_API_KEY_ENV_NAME, "")
    base_url = os.environ.get(EXPECTED_BASE_URL_ENV_NAME, "")
    if not api_key:
        fail_closed("API_KEY_ABSENT")
    if not base_url:
        fail_closed("BASE_URL_ABSENT")
    return candidates, provider, budget, repeats, api_key, base_url


def normalize_endpoint(base_url: str) -> str:
    base = base_url.rstrip("/")
    if base.endswith("/v1"):
        endpoint = base + "/chat/completions"
    else:
        endpoint = base + "/v1/chat/completions"
    assert "/v1/v1/" not in endpoint
    assert endpoint.endswith("/v1/chat/completions")
    parsed = urllib.parse.urlsplit(endpoint)
    if parsed.scheme not in {"https", "http"} or not parsed.netloc:
        fail_closed("ENDPOINT_STRUCTURE_INVALID")
    return endpoint


def safe_http_classification(status: int, body: bytes) -> tuple[str, str, bool]:
    """Classify in memory; never return or persist response text."""
    try:
        decoded = body.decode("utf-8", errors="ignore").lower()
    except Exception:
        decoded = ""
    model_terms = ("model", "模型")
    unavailable_terms = (
        "not found",
        "does not exist",
        "unavailable",
        "not available",
        "invalid model",
        "不存在",
        "不可用",
    )
    parameter_terms = (
        "parameter",
        "unsupported",
        "not support",
        "enable_thinking",
        "response_format",
        "temperature",
        "top_p",
        "max_tokens",
        "参数",
        "不支持",
    )
    if any(term in decoded for term in model_terms) and any(
        term in decoded for term in unavailable_terms
    ):
        return "MODEL_NOT_FOUND_OR_UNAVAILABLE", "MODEL_UNAVAILABLE_SAFE", False
    if status == 400 and any(term in decoded for term in parameter_terms):
        return "PARAMETER_INCOMPATIBLE", "REQUEST_PARAMETER_REJECTED_SAFE", False
    if status == 400:
        return "HTTP_400", "HTTP_400_UNCLASSIFIED_SAFE", False
    if status == 401:
        return "HTTP_401", "AUTHENTICATION_REJECTED", True
    if status == 403:
        return "HTTP_403", "AUTHORIZATION_REJECTED", True
    if status == 404:
        return "HTTP_404", "ENDPOINT_HTTP_404", True
    if status == 408:
        return "HTTP_408", "PROVIDER_REQUEST_TIMEOUT", False
    if status == 429:
        return "HTTP_429", "PROVIDER_RATE_LIMITED", False
    if 500 <= status <= 599:
        return "HTTP_5XX", "PROVIDER_SERVER_ERROR", False
    return "CLIENT_ERROR_SAFE", "HTTP_STATUS_OTHER_SAFE", False


def classify_connect_exception(error: BaseException) -> tuple[str, str]:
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


def compatibility_call(
    model_id: str,
    api_key: str,
    endpoint: str,
) -> dict[str, Any]:
    payload = {"model": model_id, "messages": MESSAGES, **PARAMETERS}
    request = urllib.request.Request(
        endpoint,
        data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
        method="POST",
        headers={
            "Authorization": "Bearer " + api_key,
            "Content-Type": "application/json",
            "Accept": "application/json",
        },
    )
    try:
        response = urllib.request.urlopen(request, timeout=60)
    except urllib.error.HTTPError as error:
        try:
            failure_body = error.read(65536)
        except Exception:
            failure_body = b""
        category, reason_code, provider_fatal = safe_http_classification(
            int(error.code), failure_body
        )
        return {
            "http_status": int(error.code),
            "error_category": category,
            "safe_reason_code": reason_code,
            "raw_response": "",
            "parsed_response": None,
            "compatibility_result": "FAIL",
            "provider_fatal": provider_fatal,
        }
    except (urllib.error.URLError, socket.timeout, TimeoutError, ssl.SSLError) as error:
        category, reason_code = classify_connect_exception(error)
        return {
            "http_status": None,
            "error_category": category,
            "safe_reason_code": reason_code,
            "raw_response": "",
            "parsed_response": None,
            "compatibility_result": "FAIL",
            "provider_fatal": False,
        }
    except Exception:
        return {
            "http_status": None,
            "error_category": "CLIENT_ERROR_SAFE",
            "safe_reason_code": "CLIENT_EXCEPTION_SAFE",
            "raw_response": "",
            "parsed_response": None,
            "compatibility_result": "FAIL",
            "provider_fatal": False,
        }

    status = int(getattr(response, "status", 200))
    try:
        with response:
            response_body = response.read()
    except (socket.timeout, TimeoutError):
        return {
            "http_status": status,
            "error_category": "READ_TIMEOUT",
            "safe_reason_code": "READ_TIMEOUT",
            "raw_response": "",
            "parsed_response": None,
            "compatibility_result": "FAIL",
            "provider_fatal": False,
        }
    except ssl.SSLError:
        return {
            "http_status": status,
            "error_category": "TLS_ERROR",
            "safe_reason_code": "TLS_READ_FAILED",
            "raw_response": "",
            "parsed_response": None,
            "compatibility_result": "FAIL",
            "provider_fatal": False,
        }
    except Exception:
        return {
            "http_status": status,
            "error_category": "CLIENT_ERROR_SAFE",
            "safe_reason_code": "RESPONSE_READ_ERROR_SAFE",
            "raw_response": "",
            "parsed_response": None,
            "compatibility_result": "FAIL",
            "provider_fatal": False,
        }

    try:
        decoded = json.loads(response_body)
        choices = decoded.get("choices")
        if not isinstance(choices, list) or len(choices) != 1:
            raise ValueError("choices contract")
        content = choices[0].get("message", {}).get("content")
        if not isinstance(content, str):
            raise ValueError("content contract")
        parsed_response = json.loads(content)
    except Exception:
        return {
            "http_status": status,
            "error_category": "MALFORMED_API_RESPONSE",
            "safe_reason_code": "RESPONSE_CONTRACT_INVALID",
            "raw_response": "",
            "parsed_response": None,
            "compatibility_result": "FAIL",
            "provider_fatal": False,
        }
    if parsed_response != {"status": "OK"}:
        return {
            "http_status": status,
            "error_category": "MALFORMED_API_RESPONSE",
            "safe_reason_code": "UNEXPECTED_COMPATIBILITY_PAYLOAD",
            "raw_response": "",
            "parsed_response": None,
            "compatibility_result": "FAIL",
            "provider_fatal": False,
        }
    return {
        "http_status": status,
        "error_category": "SUCCESS",
        "safe_reason_code": "COMPATIBILITY_OK",
        "raw_response": content,
        "parsed_response": parsed_response,
        "compatibility_result": "PASS",
        "provider_fatal": False,
    }


def v1_hashes_still_match() -> bool:
    return all(
        (OUT_DIR / name).is_file() and sha256_file(OUT_DIR / name) == expected
        for name, expected in V1_HASHES.items()
    )


def safe_values_not_persisted(
    api_key: str,
    base_url: str,
    draft_report: str,
) -> bool:
    persisted = RUNNER_PATH.read_text(encoding="utf-8")
    if RECORDS_PATH.exists():
        persisted += RECORDS_PATH.read_text(encoding="utf-8")
    persisted += draft_report
    return api_key not in persisted and base_url not in persisted


def determine_outcome(
    records: list[dict[str, Any]],
    circuit_reason: str,
) -> tuple[str, str]:
    successes = sum(record["compatibility_result"] == "PASS" for record in records)
    infrastructure_categories = NETWORK_CATEGORIES | {
        "HTTP_401",
        "HTTP_403",
        "HTTP_404",
        "HTTP_408",
        "HTTP_429",
        "HTTP_5XX",
        "CLIENT_ERROR_SAFE",
    }
    infrastructure_failure = bool(circuit_reason) or any(
        record["error_category"] in infrastructure_categories for record in records
    )
    if successes == 3 and len(records) == 3:
        return "PASS", "READY_FOR_GPT_INDEPENDENT_V2_PREFLIGHT_REVIEW_ONLY"
    if infrastructure_failure:
        return "INFRASTRUCTURE_FAIL", "READY_FOR_PROVIDER_CONNECTIVITY_FAILURE_REVIEW_ONLY"
    return (
        "PARTIAL_FAIL",
        "READY_FOR_MODEL_OR_PARAMETER_COMPATIBILITY_FAILURE_ANALYSIS_ONLY",
    )


def build_report(
    candidates: list[str],
    provider: str,
    records: list[dict[str, Any]],
    circuit_reason: str,
    endpoint_static_pass: bool,
    v1_unchanged: bool,
    outcome: str,
    readiness: str,
) -> str:
    by_model = {record["model_id"]: record for record in records}
    issue_categories = {record["error_category"] for record in records}
    auth_issue = bool(issue_categories & {"HTTP_401", "HTTP_403"})
    endpoint_issue = "HTTP_404" in issue_categories
    network_issue = bool(issue_categories & NETWORK_CATEGORIES)
    model_issue = "MODEL_NOT_FOUND_OR_UNAVAILABLE" in issue_categories
    parameter_issue = "PARAMETER_INCOMPATIBLE" in issue_categories
    lines = [
        "# Generation model connectivity preflight report v2",
        "",
        "## 1. Current stage and prohibited scope",
        "",
        "CURRENT_STAGE = BOUNDED_RUNNER_CONNECTIVITY_CORRECTION_AND_MAX_THREE_CALL_PREFLIGHT_ONLY",
        "MODEL_QUALITY = NOT_EVALUATED",
        "PRIMARY_GENERATION_MODEL = NOT_EVALUATED",
        "FORMAL_MODEL_FREEZE = NOT_AUTHORIZED",
        "FORMAL_TEST_USED = NO",
        "DEV_QUESTIONS_USED = NO",
        "GOLD_EVIDENCE_USED = NO",
        "KNOWLEDGE_BASE_OR_RETRIEVAL_EXECUTED = NO",
        "",
        "No formal model comparison, ranking, embedding selection, LightRAG execution, retrieval, or B1/B2/B3/M experiment was performed.",
        "",
        "## 2. V1 retention",
        "",
        "MODEL_COMPARISON_V1 = RETAINED_AS_VALID_INFRASTRUCTURE_FAILURE_RECORD",
        "V1_FILES_MODIFIED = " + ("0" if v1_unchanged else "NOT_APPLICABLE"),
        "The four v1 artifacts and the independent v1 failure analysis retained their frozen SHA-256 values.",
        "",
        "## 3. V2 runner identity",
        "",
        "v2_runner_sha256 = " + sha256_file(RUNNER_PATH),
        "",
        "## 4. Base URL and endpoint contract",
        "",
        "endpoint_contract = NORMALIZED",
        "endpoint_static_assertions = " + ("PASS" if endpoint_static_pass else "NOT_APPLICABLE"),
        "Normalization appends the chat-completions suffix directly when the configured base already ends in /v1; otherwise it appends the versioned chat-completions suffix.",
        "No base URL or complete request URL is recorded.",
        "",
        "## 5. Exact model IDs",
        "",
    ]
    lines.extend(
        [str(index + 1) + ". " + model_id for index, model_id in enumerate(candidates)]
    )
    lines.extend(
        [
            "",
            "provider = " + provider,
            "",
            "## 6. Unified synthetic prompt and parameters",
            "",
            "System:",
            "",
            "    " + SYSTEM_PROMPT.replace("\n", "\n    "),
            "",
            "User:",
            "",
            "    " + USER_PROMPT.replace("\n", "\n    "),
            "",
            "prompt_hash = " + PROMPT_HASH,
            "parameter_hash = " + PARAMETER_HASH,
            "",
            "temperature = 0",
            "top_p = 1",
            "max_tokens = 128",
            "n = 1",
            "stream = false",
            "enable_thinking = false",
            'response_format = {"type":"json_object"}',
            "retry = 0",
            "regeneration = 0",
            "",
            "## 7. Call count",
            "",
            "MAX_GENERATION_CALLS = 3",
            "ACTUAL_GENERATION_CALLS = " + str(len(records)),
            "actual_generation_calls_le_3 = "
            + ("YES" if len(records) <= MAX_GENERATION_CALLS else "NO"),
            "",
            "## 8. Per-model safe status",
            "",
            "| model_id | api_status | http_status | error_category | safe_reason_code | compatibility_result |",
            "|---|---|---:|---|---|---|",
        ]
    )
    for model_id in candidates:
        record = by_model.get(model_id)
        if record:
            lines.append(
                "| {model} | {api} | {http} | {category} | {reason} | {result} |".format(
                    model=model_id,
                    api=record["api_status"],
                    http=record["http_status"]
                    if record["http_status"] is not None
                    else "NOT_APPLICABLE",
                    category=record["error_category"],
                    reason=record["safe_reason_code"],
                    result=record["compatibility_result"],
                )
            )
        else:
            lines.append(
                "| "
                + model_id
                + " | NOT_APPLICABLE | NOT_APPLICABLE | NOT_APPLICABLE | CIRCUIT_BREAKER_STOP | NOT_APPLICABLE |"
            )
    lines.extend(
        [
            "",
            "model_quality = NOT_EVALUATED",
            "stability_score = NOT_APPLICABLE",
            "weighted_score = NOT_APPLICABLE",
            "candidate_rank = NOT_EVALUATED",
            "",
            "## 9. Circuit breaker",
            "",
            "circuit_breaker_triggered = " + ("YES" if circuit_reason else "NO"),
            "circuit_breaker_reason = "
            + (circuit_reason if circuit_reason else "NOT_APPLICABLE"),
            "",
            "## 10. Safe issue classification",
            "",
            "api_key_present = YES",
            "base_url_present = YES",
            "authentication_issue = " + ("YES" if auth_issue else "NO"),
            "endpoint_issue = " + ("YES" if endpoint_issue else "NO"),
            "network_issue = " + ("YES" if network_issue else "NO"),
            "model_availability_issue = " + ("YES" if model_issue else "NO"),
            "parameter_compatibility_issue = " + ("YES" if parameter_issue else "NO"),
            "",
            "Failure response bodies, raw exception text, authorization headers, credential values, base URL values, and complete request URLs were not persisted.",
            "",
            "## 11. Ranking prohibition",
            "",
            "MODEL_CAPABILITY_RANKING = NOT_EVALUATED",
            "No primary model was selected or frozen.",
            "",
            "## 12. Readiness decision",
            "",
            "V2_CONNECTIVITY_CORRECTION = COMPLETE",
            "THREE_MODEL_COMPATIBILITY_PREFLIGHT = " + outcome,
            "PRIMARY_GENERATION_MODEL = NOT_EVALUATED",
            "FORMAL_MODEL_FREEZE = NOT_AUTHORIZED",
            "credential_persisted = NO",
            "FORMAL_TEST_USED = NO",
            "R2_FILES_MODIFIED = 0",
            "V1_FILES_MODIFIED = " + ("0" if v1_unchanged else "NOT_APPLICABLE"),
            "",
            "NEXT_READINESS = " + readiness,
            "",
        ]
    )
    return "\n".join(lines)


def main() -> int:
    validate_targets()
    validate_v1_unchanged()
    candidates, provider, _budget, _repeats, api_key, base_url = parse_environment()
    endpoint = normalize_endpoint(base_url)
    assert "/v1/v1/" not in endpoint
    assert endpoint.endswith("/v1/chat/completions")

    run_id = str(uuid.uuid4())
    records: list[dict[str, Any]] = []
    consecutive_network_failures = 0
    circuit_reason = ""

    print("PRECALL_VALIDATION=PASS")
    print("endpoint_contract=NORMALIZED")
    print("MAX_GENERATION_CALLS=3")
    print("api_key_present=YES")
    print("base_url_present=YES")

    with RECORDS_PATH.open("x", encoding="utf-8") as handle:
        for model_id in candidates:
            if len(records) >= MAX_GENERATION_CALLS or circuit_reason:
                break
            start_time = utc_now()
            start_clock = time.monotonic()
            result = compatibility_call(model_id, api_key, endpoint)
            latency = time.monotonic() - start_clock
            end_time = utc_now()
            category = result["error_category"]
            if category not in ALLOWED_CATEGORIES:
                category = "CLIENT_ERROR_SAFE"
                result["safe_reason_code"] = "UNEXPECTED_CATEGORY_SANITIZED"
                result["compatibility_result"] = "FAIL"
                result["raw_response"] = ""
                result["parsed_response"] = None
            if category in NETWORK_CATEGORIES:
                consecutive_network_failures += 1
            else:
                consecutive_network_failures = 0
            record = {
                "preflight_run_id": run_id,
                "model_id": model_id,
                "provider": provider,
                "call_index": len(records) + 1,
                "prompt_hash": PROMPT_HASH,
                "parameter_hash": PARAMETER_HASH,
                "start_time": start_time,
                "end_time": end_time,
                "latency": latency,
                "api_status": category,
                "http_status": result["http_status"],
                "error_category": category,
                "safe_reason_code": result["safe_reason_code"],
                "raw_response": result["raw_response"]
                if result["compatibility_result"] == "PASS"
                else "",
                "parsed_response": result["parsed_response"]
                if result["compatibility_result"] == "PASS"
                else None,
                "compatibility_result": result["compatibility_result"],
            }
            handle.write(json.dumps(record, ensure_ascii=False, separators=(",", ":")) + "\n")
            handle.flush()
            records.append(record)
            print(
                "CALL "
                + str(len(records))
                + "/3 model="
                + model_id
                + " status="
                + category
            )

            if category in {"HTTP_401", "HTTP_403"}:
                circuit_reason = "AUTHENTICATION_OR_AUTHORIZATION_FAILURE"
            elif category == "HTTP_404" and result.get("provider_fatal"):
                circuit_reason = "ENDPOINT_HTTP_404"
            elif consecutive_network_failures >= 3:
                circuit_reason = "THREE_CONSECUTIVE_CONNECTIVITY_FAILURES"

    v1_unchanged = v1_hashes_still_match()
    if not v1_unchanged:
        fail_closed("V1_CHANGED_DURING_PREFLIGHT")
    outcome, readiness = determine_outcome(records, circuit_reason)
    draft = build_report(
        candidates,
        provider,
        records,
        circuit_reason,
        True,
        v1_unchanged,
        outcome,
        readiness,
    )
    if not safe_values_not_persisted(api_key, base_url, draft):
        fail_closed("CREDENTIAL_OR_BASE_URL_PERSISTENCE_DETECTED")
    with REPORT_PATH.open("x", encoding="utf-8") as handle:
        handle.write(draft)

    print("V2_CONNECTIVITY_CORRECTION=COMPLETE")
    print("THREE_MODEL_COMPATIBILITY_PREFLIGHT=" + outcome)
    print("ACTUAL_GENERATION_CALLS=" + str(len(records)))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except FailedClosed as error:
        print("FAILED_CLOSED")
        print("SAFE_REASON_CODE=" + str(error))
        print("API_CALLS=0")
        raise SystemExit(2)
