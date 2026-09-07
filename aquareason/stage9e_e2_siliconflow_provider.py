"""AquaReason E2-only SiliconFlow transport; no SDK retries or provider-native schema."""

from __future__ import annotations

from copy import deepcopy
from dataclasses import dataclass
from datetime import datetime, timezone
import hashlib
import http.client
import json
import os
import re
import urllib.error
import urllib.request

from .evidence import canonical_json, sha256_canonical
from .stage4_provider import ProviderFailure, ProviderResponse
from .stage8_formal_protocol import PROVIDER_SETTINGS, assert_provider_payload_public_only

PROVIDER = "SILICONFLOW"
MODEL = "Qwen/Qwen3.6-35B-A3B"
BASE_URL = "https://api.siliconflow.cn/v1"
ENDPOINT = BASE_URL + "/chat/completions"
SETTINGS = {"model": MODEL, "stream": False, "temperature": 0,
            "enable_thinking": False, "max_tokens": 512}
SMOKE_TEXT = 'Return exactly the JSON object {"status":"ok"}.'
SYSTEM_MESSAGE_NORMALIZATION_VERSION = "siliconflow_leading_system_merge_v1"
SYSTEM_MESSAGE_SEPARATOR = "\n\n"
_MAX_ERROR_BODY_BYTES = 65536
_SAFE_HTTP_ERROR_HEADERS = frozenset({
    "content-length", "content-type", "date", "request-id", "retry-after",
    "server", "x-request-id", "x-siliconcloud-trace-id",
})


def public_identity() -> dict:
    return {"provider": PROVIDER, "base_url": BASE_URL, "endpoint": ENDPOINT,
            "api_style": "chat/completions",
            **SETTINGS, "timeout_seconds": 60, "auto_repair": 0,
            "regeneration": 0, "result_driven_retry": 0, "transport_retry": 0}


def validate_payload(payload: dict) -> None:
    if set(payload) != set(SETTINGS) | {"messages"}:
        raise ValueError("E2_REQUEST_FIELD_SET_MISMATCH")
    if canonical_json({k: payload[k] for k in SETTINGS}) != canonical_json(SETTINGS):
        raise ValueError("E2_MODEL_OR_SETTINGS_MISMATCH")
    messages = payload["messages"]
    if not isinstance(messages, list) or not messages:
        raise ValueError("E2_MESSAGES_REQUIRED")
    for message in messages:
        if (not isinstance(message, dict) or set(message) != {"role", "content"}
                or message["role"] not in {"system", "user", "assistant"}
                or not isinstance(message["content"], str)):
            raise ValueError("E2_TEXT_MESSAGES_ONLY")
    assert_provider_payload_public_only(payload)


def system_message_normalization_rule() -> dict:
    return {
        "version": SYSTEM_MESSAGE_NORMALIZATION_VERSION,
        "scope": "CONSECUTIVE_LEADING_SYSTEM_MESSAGES_ONLY",
        "separator": SYSTEM_MESSAGE_SEPARATOR,
        "operation": "JOIN_COMPLETE_CONTENT_IN_SOURCE_ORDER_INTO_FIRST_SYSTEM_MESSAGE",
        "non_system_messages": "DEEP_COPY_UNCHANGED",
        "zero_or_one_leading_system_message": "DEEP_COPY_UNCHANGED",
        "source_prompt_builder_changed": False,
    }


SYSTEM_MESSAGE_NORMALIZATION_HASH = sha256_canonical(system_message_normalization_rule())


def normalize_leading_system_messages(messages: list[dict]) -> list[dict]:
    """Merge only a leading system run; preserve ordered text under the fixed separator."""
    copied = deepcopy(messages)
    leading = 0
    while leading < len(copied) and copied[leading].get("role") == "system":
        leading += 1
    if leading <= 1:
        return copied
    normalized = [
        {"role": "system", "content": SYSTEM_MESSAGE_SEPARATOR.join(
            message["content"] for message in copied[:leading]
        )},
        *copied[leading:],
    ]
    source_order_text = SYSTEM_MESSAGE_SEPARATOR.join(message["content"] for message in copied)
    normalized_order_text = SYSTEM_MESSAGE_SEPARATOR.join(message["content"] for message in normalized)
    if source_order_text != normalized_order_text:
        raise RuntimeError("E2_SYSTEM_MESSAGE_TEXT_PRESERVATION_FAILURE")
    return normalized


def map_stage8_request(payload: dict) -> dict:
    """Map the frozen envelope and apply the versioned SiliconFlow boundary correction."""
    fields = ("model", "stream", "temperature", "max_tokens", "thinking")
    if set(payload) != set(fields) | {"messages"} or any(
        canonical_json(payload[k]) != canonical_json(PROVIDER_SETTINGS[k]) for k in fields
    ):
        raise ValueError("E2_STAGE8_SOURCE_ENVELOPE_MISMATCH")
    source = {**SETTINGS, "messages": deepcopy(payload["messages"])}
    validate_payload(source)
    mapped = {**SETTINGS, "messages": normalize_leading_system_messages(source["messages"])}
    validate_payload(mapped)
    return mapped


def smoke_payload() -> dict:
    return {**SETTINGS, "messages": [{"role": "user", "content": SMOKE_TEXT}]}


@dataclass(frozen=True)
class SiliconFlowResponse(ProviderResponse):
    raw_response_body: str
    raw_response_body_sha256: str


class SiliconFlowHTTPFailure(ProviderFailure):
    """Sanitized HTTP failure material; never retains the HTTPError or credential."""

    def __init__(self, *, status: int, sanitized_response_body: str,
                 response_body_truncated: bool, trace_id: str | None,
                 response_headers: dict[str, str], requested_at: str,
                 received_at: str) -> None:
        super().__init__(f"E2_HTTP_FAILURE_STATUS_{status}")
        self.status = status
        self.sanitized_response_body = sanitized_response_body
        self.sanitized_response_body_sha256 = hashlib.sha256(
            sanitized_response_body.encode("utf-8")
        ).hexdigest()
        self.response_body_truncated = response_body_truncated
        self.trace_id = trace_id
        self.response_headers = response_headers
        self.requested_at = requested_at
        self.received_at = received_at

    def diagnostic_record(self) -> dict:
        return {
            "error_code": str(self),
            "http_status": self.status,
            "sanitized_response_body": self.sanitized_response_body,
            "sanitized_response_body_sha256": self.sanitized_response_body_sha256,
            "response_body_truncated": self.response_body_truncated,
            "x_siliconcloud_trace_id": self.trace_id,
            "response_headers": deepcopy(self.response_headers),
            "requested_at": self.requested_at,
            "received_at": self.received_at,
        }


def _redact_credential(text: str, credential: str) -> str:
    """Remove exact, JSON-escaped, bearer, and named credential representations."""
    if credential:
        representations = {
            credential,
            json.dumps(credential, ensure_ascii=False)[1:-1],
            "".join(f"\\u{ord(char):04x}" for char in credential),
        }
        for representation in sorted(representations, key=len, reverse=True):
            if representation:
                text = re.sub(re.escape(representation), "[REDACTED]", text, flags=re.IGNORECASE)
    text = re.sub(r"(?i)(bearer\s+)[A-Za-z0-9._~+/=-]+", r"\1[REDACTED]", text)
    text = re.sub(
        r'''(?ix)(["']?(?:api[_-]?key|authorization|access[_-]?token)["']?\s*[:=]\s*["']?)[^"',\s}]+''',
        r"\1[REDACTED]",
        text,
    )
    return text


def _http_error_diagnostic(exc: urllib.error.HTTPError, credential: str,
                           requested_at: str, received_at: str) -> SiliconFlowHTTPFailure:
    try:
        body = exc.read(_MAX_ERROR_BODY_BYTES + 1)
    except (OSError, ValueError, http.client.HTTPException):
        body = b""
    truncated = len(body) > _MAX_ERROR_BODY_BYTES
    body = body[:_MAX_ERROR_BODY_BYTES]
    sanitized_body = _redact_credential(body.decode("utf-8", errors="replace"), credential)
    headers: dict[str, str] = {}
    try:
        items = exc.headers.items() if exc.headers is not None else ()
        for name, value in items:
            normalized = str(name).lower()
            if normalized in _SAFE_HTTP_ERROR_HEADERS:
                headers[normalized] = _redact_credential(str(value), credential)
    except (AttributeError, TypeError, ValueError):
        headers = {}
    trace_id = headers.get("x-siliconcloud-trace-id")
    return SiliconFlowHTTPFailure(
        status=int(exc.code),
        sanitized_response_body=sanitized_body,
        response_body_truncated=truncated,
        trace_id=trace_id,
        response_headers=headers,
        requested_at=requested_at,
        received_at=received_at,
    )


def extract_response(body: bytes, requested_at: str, received_at: str) -> SiliconFlowResponse:
    """Preserve text verbatim; JSON/schema validation belongs to frozen local code."""
    try:
        body_text = body.decode("utf-8")
        raw = json.loads(body_text)
        content = raw["choices"][0]["message"]["content"]
        if not isinstance(content, str):
            raise TypeError
    except (UnicodeDecodeError, ValueError, KeyError, IndexError, TypeError):
        raise ProviderFailure("E2_MALFORMED_PROVIDER_ENVELOPE") from None
    return SiliconFlowResponse(raw, content, sha256_canonical(raw), requested_at,
                          received_at, body_text, hashlib.sha256(body).hexdigest())


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


class SiliconFlowProvider:
    """Network disabled by default; secrets exist only within an authorized call."""

    def __init__(self, *, allow_network: bool = False, request_limit: int = 1):
        if request_limit not in {1, 128}:
            raise ValueError("E2_REQUEST_LIMIT_INVALID")
        self.allow_network = allow_network
        self.request_limit = request_limit
        self.call_count = 0

    @property
    def public_identity(self) -> dict:
        return public_identity()

    def complete(self, payload: dict) -> SiliconFlowResponse:
        validate_payload(payload)
        if not self.allow_network:
            raise PermissionError("E2_NETWORK_DISABLED")
        if self.call_count >= self.request_limit:
            raise PermissionError("E2_REQUEST_LIMIT_REACHED")
        key = os.environ.get("SILICONFLOW_API_KEY", "")
        if not key:
            raise ProviderFailure("SILICONFLOW_API_KEY_REQUIRED")
        body = canonical_json(payload).encode("utf-8")
        if key in body.decode("utf-8"):
            raise ProviderFailure("E2_CREDENTIAL_IN_PAYLOAD_REJECTED")
        requested_at = datetime.now(timezone.utc).isoformat()
        request = urllib.request.Request(ENDPOINT, data=body, method="POST", headers={
            "Content-Type": "application/json", "Authorization": "Bearer " + key})
        self.call_count += 1
        try:
            # Disable environment proxies and redirects: one attempt means one POST.
            opener = urllib.request.build_opener(urllib.request.ProxyHandler({}), _NoRedirect())
            with opener.open(request, timeout=60) as response:
                raw_body = response.read()
        except urllib.error.HTTPError as exc:
            received_at = datetime.now(timezone.utc).isoformat()
            raise _http_error_diagnostic(exc, key, requested_at, received_at) from None
        except ValueError:
            raise ProviderFailure("E2_TRANSPORT_CONFIGURATION_FAILURE") from None
        except (urllib.error.URLError, TimeoutError, OSError, http.client.HTTPException):
            raise ProviderFailure("E2_TRANSPORT_FAILURE") from None
        received_at = datetime.now(timezone.utc).isoformat()
        # An echoed credential must never be serialized, even in a raw response.
        if key in raw_body.decode("utf-8", errors="replace"):
            raise ProviderFailure("E2_CREDENTIAL_IN_RESPONSE_REJECTED")
        result = extract_response(raw_body, requested_at, received_at)
        if key in canonical_json(result.raw_provider_response):
            raise ProviderFailure("E2_CREDENTIAL_IN_RESPONSE_REJECTED")
        return result
