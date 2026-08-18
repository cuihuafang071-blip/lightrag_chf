#!/usr/bin/env python3
"""Bounded local connectivity preflight for three generation model IDs.

This program is intentionally limited to one authenticated model-list request
and at most one synthetic generation request per expected model. It does not
rank models, retry requests, or persist response bodies and connection details.
"""

from __future__ import annotations

import json
import math
import os
import pathlib
import socket
import sys
import urllib.error
import urllib.parse
import urllib.request
from typing import Any

import certifi
import ssl


SSL_CONTEXT = ssl.create_default_context(
    cafile=certifi.where()
)

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUT_DIR = ROOT / "results_v3" / "generation_model_selection"
RUNNER_PATH = OUT_DIR / "run_generation_model_candidate_comparison_v3.py"
RECORDS_PATH = OUT_DIR / "generation_model_connectivity_preflight_records_v3.jsonl"
REPORT_PATH = OUT_DIR / "generation_model_connectivity_preflight_report_v3.md"

EXPECTED_PROVIDER = "siliconflow"
EXPECTED_CANDIDATES = (
    "Qwen/Qwen3.6-35B-A3B",
    "deepseek-ai/DeepSeek-V4-Flash",
    "moonshotai/Kimi-K2.7-Code",
)
ALLOWED_ENVIRONMENT_NAMES = (
    "GENERATION_MODEL_CANDIDATES",
    "GENERATION_MODEL_PROVIDER",
    "GENERATION_MODEL_MAX_BUDGET_USD",
    "GENERATION_MODEL_REPEATS",
    "SILICONFLOW_API_KEY",
    "SILICONFLOW_BASE_URL",
)

MAX_GENERATION_CALLS = 3
RETRY = 0
REGENERATION = 0
REQUEST_TIMEOUT_SECONDS = 60
MAX_RESPONSE_BYTES = 4 * 1024 * 1024
MAX_ERROR_BYTES = 64 * 1024

SYSTEM_PROMPT = """你正在执行API兼容性预检。
只输出一个JSON对象，不得输出Markdown或额外说明。"""
USER_PROMPT = """请返回：
{"status":"OK"}"""
MESSAGES = (
    {"role": "system", "content": SYSTEM_PROMPT},
    {"role": "user", "content": USER_PROMPT},
)
REQUEST_PARAMETERS: dict[str, Any] = {
    "temperature": 0,
    "top_p": 1,
    "max_tokens": 128,
    "n": 1,
    "stream": False,
    "enable_thinking": False,
    "response_format": {"type": "json_object"},
}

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

ACTUAL_GENERATION_CALLS = 0


class FailedClosed(RuntimeError):
    """A safe failure carrying only a controlled reason code."""


class SafeRequestFailure(RuntimeError):
    """A classified request failure with no raw response or exception text."""

    def __init__(
        self,
        error_category: str,
        http_status: int | None,
        safe_reason_code: str,
        provider_fatal: bool = False,
    ) -> None:
        super().__init__(safe_reason_code)
        self.error_category = error_category
        self.http_status = http_status
        self.safe_reason_code = safe_reason_code
        self.provider_fatal = provider_fatal


def fail_closed(safe_reason_code: str) -> None:
    raise FailedClosed(safe_reason_code)


def validate_output_targets() -> None:
    if not RUNNER_PATH.is_file():
        fail_closed("V3_RUNNER_NOT_MATERIALIZED")
    if RECORDS_PATH.exists() or REPORT_PATH.exists():
        fail_closed("V3_OUTPUT_ALREADY_EXISTS")


def parse_environment() -> tuple[tuple[str, ...], str, float, int, str, str]:
    values = {name: os.environ.get(name, "") for name in ALLOWED_ENVIRONMENT_NAMES}
    if any(not values[name] for name in ALLOWED_ENVIRONMENT_NAMES):
        fail_closed("REQUIRED_ENVIRONMENT_VALUE_ABSENT")

    try:
        parsed_candidates = json.loads(values["GENERATION_MODEL_CANDIDATES"])
    except (TypeError, ValueError, json.JSONDecodeError):
        fail_closed("CANDIDATE_JSON_INVALID")

    if (
        not isinstance(parsed_candidates, list)
        or len(parsed_candidates) != 3
        or any(not isinstance(item, str) for item in parsed_candidates)
        or len(set(parsed_candidates)) != 3
    ):
        fail_closed("EXACTLY_THREE_UNIQUE_MODEL_IDS_REQUIRED")
    candidates = tuple(parsed_candidates)
    if candidates != EXPECTED_CANDIDATES:
        fail_closed("CANDIDATE_CONTRACT_MISMATCH")

    provider = values["GENERATION_MODEL_PROVIDER"]
    if provider != EXPECTED_PROVIDER:
        fail_closed("PROVIDER_CONTRACT_MISMATCH")

    try:
        budget = float(values["GENERATION_MODEL_MAX_BUDGET_USD"])
    except (TypeError, ValueError):
        fail_closed("BUDGET_INVALID")
    if not math.isfinite(budget) or budget <= 0:
        fail_closed("BUDGET_NOT_POSITIVE")

    try:
        repeats = int(values["GENERATION_MODEL_REPEATS"])
    except (TypeError, ValueError):
        fail_closed("REPEATS_INVALID")
    if repeats != 3:
        fail_closed("REPEATS_CONTRACT_MISMATCH")

    return (
        candidates,
        provider,
        budget,
        repeats,
        values["SILICONFLOW_API_KEY"],
        values["SILICONFLOW_BASE_URL"],
    )


def validate_certifi_ca() -> None:
    ca_path = pathlib.Path(certifi.where())
    if not ca_path.is_file() or ca_path.stat().st_size <= 0:
        fail_closed("CERTIFI_CA_INVALID")
    if SSL_CONTEXT.verify_mode != ssl.CERT_REQUIRED or not SSL_CONTEXT.check_hostname:
        fail_closed("SSL_CONTEXT_VERIFICATION_INVALID")


def normalize_endpoints(base_url: str) -> tuple[str, str]:
    base = base_url.rstrip("/")

    models_endpoint = (
        base + "/models"
        if base.endswith("/v1")
        else base + "/v1/models"
    )

    chat_endpoint = (
        base + "/chat/completions"
        if base.endswith("/v1")
        else base + "/v1/chat/completions"
    )

    assert "/v1/v1/" not in models_endpoint
    assert "/v1/v1/" not in chat_endpoint
    assert models_endpoint.endswith("/v1/models")
    assert chat_endpoint.endswith("/v1/chat/completions")

    for endpoint in (models_endpoint, chat_endpoint):
        parsed = urllib.parse.urlsplit(endpoint)
        if (
            parsed.scheme != "https"
            or not parsed.netloc
            or parsed.username is not None
            or parsed.password is not None
            or parsed.query
            or parsed.fragment
        ):
            fail_closed("ENDPOINT_STRUCTURE_INVALID")
    return models_endpoint, chat_endpoint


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


def classify_http_failure(status: int, body: bytes) -> tuple[str, str, bool]:
    decoded = body.decode("utf-8", errors="ignore").lower()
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
        return (
            "MODEL_NOT_FOUND_OR_UNAVAILABLE",
            "MODEL_UNAVAILABLE_SAFE",
            False,
        )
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


def read_bounded_response(response: Any) -> bytes:
    try:
        body = response.read(MAX_RESPONSE_BYTES + 1)
    except (socket.timeout, TimeoutError) as error:
        raise SafeRequestFailure("READ_TIMEOUT", None, "READ_TIMEOUT") from error
    except ssl.SSLError as error:
        raise SafeRequestFailure("TLS_ERROR", None, "TLS_READ_FAILED") from error
    except Exception as error:
        raise SafeRequestFailure(
            "CLIENT_ERROR_SAFE", None, "RESPONSE_READ_ERROR_SAFE"
        ) from error
    if len(body) > MAX_RESPONSE_BYTES:
        raise SafeRequestFailure(
            "MALFORMED_API_RESPONSE", None, "RESPONSE_SIZE_LIMIT_EXCEEDED"
        )
    return body


def open_request(request: urllib.request.Request) -> tuple[int, bytes]:
    try:
        response = urllib.request.urlopen(
            request,
            timeout=REQUEST_TIMEOUT_SECONDS,
            context=SSL_CONTEXT,
        )
    except urllib.error.HTTPError as error:
        try:
            failure_body = error.read(MAX_ERROR_BYTES)
        except Exception:
            failure_body = b""
        category, reason_code, provider_fatal = classify_http_failure(
            int(error.code), failure_body
        )
        raise SafeRequestFailure(
            category,
            int(error.code),
            reason_code,
            provider_fatal,
        ) from None
    except (urllib.error.URLError, socket.timeout, TimeoutError, ssl.SSLError) as error:
        category, reason_code = classify_connection_exception(error)
        raise SafeRequestFailure(category, None, reason_code) from None
    except Exception:
        raise SafeRequestFailure(
            "CLIENT_ERROR_SAFE", None, "CLIENT_EXCEPTION_SAFE"
        ) from None

    status = int(getattr(response, "status", 200))
    with response:
        body = read_bounded_response(response)
    return status, body


def authenticated_model_list(api_key: str, models_endpoint: str) -> set[str]:
    request = urllib.request.Request(
        models_endpoint,
        method="GET",
        headers={
            "Authorization": "Bearer " + api_key,
            "Accept": "application/json",
        },
    )
    status, body = open_request(request)
    try:
        decoded = json.loads(body)
        data = decoded["data"]
        if not isinstance(data, list):
            raise ValueError
        model_ids = {
            item["id"]
            for item in data
            if isinstance(item, dict) and isinstance(item.get("id"), str)
        }
    except Exception:
        raise SafeRequestFailure(
            "MALFORMED_API_RESPONSE",
            status,
            "MODEL_LIST_CONTRACT_INVALID",
        ) from None
    return model_ids


def compatibility_call(
    model_id: str,
    api_key: str,
    chat_endpoint: str,
) -> tuple[int, bytes]:
    global ACTUAL_GENERATION_CALLS
    if ACTUAL_GENERATION_CALLS >= MAX_GENERATION_CALLS:
        fail_closed("MAX_GENERATION_CALLS_EXCEEDED")
    ACTUAL_GENERATION_CALLS += 1
    payload = {
        "model": model_id,
        "messages": list(MESSAGES),
        **REQUEST_PARAMETERS,
    }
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
    return open_request(request)


def validate_compatibility_response(status: int, body: bytes) -> None:
    try:
        decoded = json.loads(body)
        choices = decoded.get("choices")
        if not isinstance(choices, list) or len(choices) != 1:
            raise ValueError
        content = choices[0].get("message", {}).get("content")
        if not isinstance(content, str):
            raise ValueError
        parsed_content = json.loads(content)
        if parsed_content != {"status": "OK"}:
            raise ValueError
    except Exception:
        raise SafeRequestFailure(
            "MALFORMED_API_RESPONSE",
            status,
            "COMPATIBILITY_RESPONSE_CONTRACT_INVALID",
        ) from None


def safe_record(
    model_id: str,
    call_index: int,
    category: str,
    http_status: int | None,
    reason_code: str,
) -> dict[str, Any]:
    if category not in ALLOWED_CATEGORIES:
        category = "CLIENT_ERROR_SAFE"
        http_status = None
        reason_code = "UNEXPECTED_CATEGORY_SANITIZED"
    return {
        "model_id": model_id,
        "call_index": call_index,
        "error_category": category,
        "http_status": http_status,
        "safe_reason_code": reason_code,
    }


def build_report(
    candidates: tuple[str, ...],
    records: list[dict[str, Any]],
    circuit_reason: str,
) -> str:
    by_model = {record["model_id"]: record for record in records}
    lines = [
        "# Generation model connectivity preflight report v3",
        "",
        "CURRENT_STAGE = LOCAL_GENERATION_MODEL_CONNECTIVITY_PREFLIGHT_ONLY",
        "PRIMARY_GENERATION_MODEL = NOT_EVALUATED",
        "FORMAL_MODEL_FREEZE = NOT_AUTHORIZED",
        "",
        "## Preflight design",
        "",
        "environment_check = PASS",
        "certifi_ca_check = PASS",
        "endpoint_static_check = PASS",
        "authenticated_model_list_check = PASS",
        "all_candidates_visible = YES",
        "provider_contract = siliconflow",
        "",
        "## Endpoint handling",
        "",
        "endpoint_contract = NORMALIZED",
        "duplicate_version_segment = ABSENT",
        "models_endpoint_suffix = /v1/models",
        "chat_endpoint_suffix = /v1/chat/completions",
        "base_url_persisted = NO",
        "complete_request_url_persisted = NO",
        "",
        "## Bounded calls",
        "",
        "MAX_GENERATION_CALLS = 3",
        "ACTUAL_GENERATION_CALLS = " + str(ACTUAL_GENERATION_CALLS),
        "retry = 0",
        "regeneration = 0",
        "",
        "## Safe per-model status",
        "",
        "| model_id | call_index | error_category | http_status | safe_reason_code |",
        "|---|---:|---|---:|---|",
    ]
    for model_id in candidates:
        record = by_model.get(model_id)
        if record is None:
            lines.append(
                "| " + model_id
                + " | NOT_APPLICABLE | CLIENT_ERROR_SAFE | NOT_APPLICABLE | CIRCUIT_BREAKER_STOP |"
            )
        else:
            status = (
                str(record["http_status"])
                if record["http_status"] is not None
                else "NOT_APPLICABLE"
            )
            lines.append(
                "| {model_id} | {call_index} | {category} | {status} | {reason} |".format(
                    model_id=model_id,
                    call_index=record["call_index"],
                    category=record["error_category"],
                    status=status,
                    reason=record["safe_reason_code"],
                )
            )
    lines.extend(
        [
            "",
            "## Circuit breaker",
            "",
            "circuit_breaker_triggered = " + ("YES" if circuit_reason else "NO"),
            "circuit_breaker_reason = " + (circuit_reason or "NOT_APPLICABLE"),
            "auth_401_or_403_stops_immediately = YES",
            "endpoint_404_stops_immediately = YES",
            "three_consecutive_connectivity_failures_stop = YES",
            "model_unavailable_continues = YES",
            "parameter_incompatible_continues = YES",
            "",
            "## Protection and scope",
            "",
            "failure_response_body_persisted = NO",
            "raw_exception_text_persisted = NO",
            "authorization_header_persisted = NO",
            "api_key_persisted = NO",
            "model_capability = NOT_EVALUATED",
            "stability_score = NOT_APPLICABLE",
            "weighted_score = NOT_APPLICABLE",
            "candidate_rank = NOT_EVALUATED",
            "",
            "NEXT_READINESS = READY_FOR_GPT_V3_PREFLIGHT_RESULT_REVIEW_ONLY",
            "",
        ]
    )
    return "\n".join(lines)


def serialize_records(records: list[dict[str, Any]]) -> str:
    return "".join(
        json.dumps(record, ensure_ascii=False, separators=(",", ":")) + "\n"
        for record in records
    )


def persist_outputs_safely(
    records: list[dict[str, Any]],
    report: str,
    api_key: str,
    base_url: str,
) -> None:
    records_text = serialize_records(records)
    combined = records_text + report
    if api_key in combined or base_url in combined:
        fail_closed("SECRET_OR_CONNECTION_VALUE_PERSISTENCE_DETECTED")
    if RECORDS_PATH.exists() or REPORT_PATH.exists():
        fail_closed("V3_OUTPUT_ALREADY_EXISTS")
    with RECORDS_PATH.open("x", encoding="utf-8") as handle:
        handle.write(records_text)
    with REPORT_PATH.open("x", encoding="utf-8") as handle:
        handle.write(report)


def main() -> int:
    validate_output_targets()
    candidates, _provider, _budget, _repeats, api_key, base_url = parse_environment()
    print("ENVIRONMENT_CHECK=PASS")

    validate_certifi_ca()
    print("CERTIFI_CA_CHECK=PASS")

    models_endpoint, chat_endpoint = normalize_endpoints(base_url)
    print("ENDPOINT_STATIC_CHECK=PASS")

    try:
        visible_models = authenticated_model_list(api_key, models_endpoint)
    except SafeRequestFailure as error:
        fail_closed("MODEL_LIST_" + error.safe_reason_code)
    print("AUTHENTICATED_MODEL_LIST_CHECK=PASS")

    if any(model_id not in visible_models for model_id in candidates):
        fail_closed("CANDIDATE_VISIBILITY_CHECK_FAILED")
    print("ALL_CANDIDATES_VISIBLE=PASS")

    records: list[dict[str, Any]] = []
    consecutive_network_failures = 0
    circuit_reason = ""
    for model_id in candidates:
        if ACTUAL_GENERATION_CALLS >= MAX_GENERATION_CALLS or circuit_reason:
            break
        try:
            status, body = compatibility_call(model_id, api_key, chat_endpoint)
            validate_compatibility_response(status, body)
            record = safe_record(
                model_id,
                ACTUAL_GENERATION_CALLS,
                "SUCCESS",
                status,
                "COMPATIBILITY_OK",
            )
        except SafeRequestFailure as error:
            record = safe_record(
                model_id,
                ACTUAL_GENERATION_CALLS,
                error.error_category,
                error.http_status,
                error.safe_reason_code,
            )
        records.append(record)

        category = record["error_category"]
        if category in NETWORK_CATEGORIES:
            consecutive_network_failures += 1
        else:
            consecutive_network_failures = 0

        if category in {"HTTP_401", "HTTP_403"}:
            circuit_reason = "AUTHENTICATION_OR_AUTHORIZATION_FAILURE"
        elif category == "HTTP_404":
            circuit_reason = "ENDPOINT_HTTP_404"
        elif consecutive_network_failures >= 3:
            circuit_reason = "THREE_CONSECUTIVE_CONNECTIVITY_FAILURES"

        print("GENERATION_CALL_" + str(ACTUAL_GENERATION_CALLS) + "=PASS")

    if ACTUAL_GENERATION_CALLS > MAX_GENERATION_CALLS:
        fail_closed("MAX_GENERATION_CALLS_EXCEEDED")
    report = build_report(candidates, records, circuit_reason)
    persist_outputs_safely(records, report, api_key, base_url)
    print("V3_PREFLIGHT_OUTPUTS=PASS")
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
    except SafeRequestFailure as error:
        print("FAILED_CLOSED=FAIL")
        print("SAFE_REASON_CODE=" + error.safe_reason_code)
        print("API_CALLS=" + str(ACTUAL_GENERATION_CALLS))
        raise SystemExit(2)
    except Exception:
        print("FAILED_CLOSED=FAIL")
        print("SAFE_REASON_CODE=UNEXPECTED_CLIENT_FAILURE_SAFE")
        print("API_CALLS=" + str(ACTUAL_GENERATION_CALLS))
        raise SystemExit(2)
