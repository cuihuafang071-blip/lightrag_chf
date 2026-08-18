"""Immutable Route A contracts and deterministic canonicalization primitives.

This module performs no filesystem, environment, network, or provider access.
"""

from __future__ import annotations

import hashlib
import json
import re
import unicodedata
from dataclasses import dataclass
from enum import Enum
from typing import Any, Mapping, Sequence


MODULE_ID = "BLIND_ROUTE_A_CONTRACTS@v1"
SCHEMA_VERSION = "blind_route_a_contracts_schema_v1"

_LOWER_SHA256 = re.compile(r"^[0-9a-f]{64}$")


class ContractFailureCode(str, Enum):
    INVALID_TYPE = "INVALID_TYPE"
    UNKNOWN_FIELD = "UNKNOWN_FIELD"
    MISSING_FIELD = "MISSING_FIELD"
    DUPLICATE_KEY = "DUPLICATE_KEY"
    NON_NFC_STRING = "NON_NFC_STRING"
    INVALID_LINE_SEPARATOR = "INVALID_LINE_SEPARATOR"
    INVALID_UTF8 = "INVALID_UTF8"
    UNSUPPORTED_NUMBER = "UNSUPPORTED_NUMBER"
    NON_FINITE_NUMBER = "NON_FINITE_NUMBER"
    IMPLICIT_COERCION = "IMPLICIT_COERCION"
    INVALID_SHA256 = "INVALID_SHA256"
    HASH_MISMATCH = "HASH_MISMATCH"
    INVALID_SCHEMA = "INVALID_SCHEMA"


class RouteAStatus(str, Enum):
    BLOCKED = "BLOCKED"
    READY = "READY"
    EXECUTING = "EXECUTING"
    COMPLETE = "COMPLETE"
    FAILED_CLOSED = "FAILED_CLOSED"


class NextDecision(str, Enum):
    NONE = "NONE"
    ROUTE_D = "ROUTE_D"


class AuditDecision(str, Enum):
    ALLOW = "ALLOW"
    BLOCK = "BLOCK"
    NA = "NA"


class AuditResult(str, Enum):
    PASS = "PASS"
    FAIL = "FAIL"
    BLOCKED = "BLOCKED"
    UNKNOWN = "UNKNOWN"


class ContractViolation(ValueError):
    """Typed, value-redacted contract failure."""

    def __init__(self, code: ContractFailureCode, field: str) -> None:
        self.code = code
        self.field = field
        super().__init__(f"{code.value}:{field}")


@dataclass(frozen=True, slots=True)
class CanonicalJsonInput:
    value: object
    allowed_root_keys: tuple[str, ...] | None = None


@dataclass(frozen=True, slots=True)
class CanonicalJsonDigest:
    canonical_bytes: bytes
    canonical_sha256: str


@dataclass(frozen=True, slots=True)
class FrozenPayloadBytes:
    role_id: str
    filename: str
    expected_size_bytes: int
    expected_raw_sha256: str
    content: bytes


@dataclass(frozen=True, slots=True)
class DnsObservation:
    query_name: str
    answer_set: tuple[str, ...]
    selected_ip: str


@dataclass(frozen=True, slots=True)
class TlsObservation:
    host: str
    selected_ip: str
    tls_version: str
    sni: str
    certificate_hostname_match: bool


@dataclass(frozen=True, slots=True)
class RedirectObservation:
    source_url: str
    status: int
    location_bytes: bytes
    decision: AuditDecision


@dataclass(frozen=True, slots=True)
class SourceEvidenceBundle:
    schema_id: str
    requested_url: str
    request_sequence: tuple[str, ...]
    dns_observations: tuple[DnsObservation, ...]
    tls_observations: tuple[TlsObservation, ...]
    redirect_observations: tuple[RedirectObservation, ...]
    final_url: str
    status: int
    content_type: str
    response_headers_allowlist: tuple[tuple[str, str], ...]
    raw_body_bytes: bytes
    raw_body_sha256: str
    byte_count: int
    strict_utf8_text: str
    text_sha256: str
    controller_module_sha256: str


@dataclass(frozen=True, slots=True)
class RequestedProviderIdentity:
    provider_identity_id: str
    requested_model_identifier: str
    immutable_revision_required: bool


@dataclass(frozen=True, slots=True)
class FixedGenerationParameters:
    temperature: str
    top_p: str
    seed: int
    frequency_penalty: str
    presence_penalty: str
    stop: None
    stream: bool
    response_count: int
    retry_count: int
    regeneration: bool


@dataclass(frozen=True, slots=True)
class CanonicalReviewRequestEnvelope:
    schema_id: str
    candidate_id: str
    canonical_bytes: bytes
    canonical_sha256: str
    payload_manifest_sha256: str
    source_bundle_canonical_sha256: str
    output_schema_sha256: str
    system_contract_sha256: str
    generation_parameters_sha256: str
    requested_model_identifier: str


@dataclass(frozen=True, slots=True)
class ProviderResponseEnvelope:
    schema_id: str
    request_envelope_sha256: str
    transport_module_sha256: str
    requested_model_identifier: str
    provider_returned_model: str
    provider_returned_deployment: str
    provider_returned_revision: str
    provider_revision_is_immutable: bool
    provider_revision_evidence: str
    provider_request_id: str
    provider_response_id: str
    http_status: int
    response_headers_allowlist: tuple[tuple[str, str], ...]
    raw_response_body_bytes: bytes
    raw_response_body_sha256: str
    reviewer_content: str
    reviewer_content_raw_sha256: str
    canonical_response_bytes: bytes
    canonical_response_sha256: str
    generation_parameters_sha256: str
    invocation_count: int


@dataclass(frozen=True, slots=True)
class AuditEventRecord:
    event_id: int
    timestamp: str
    timezone: str
    actor_id: str
    action: str
    object_id: str
    decision: AuditDecision
    result: AuditResult
    evidence_sha256: str


def _raise_json_constant(_: str) -> None:
    raise ContractViolation(
        ContractFailureCode.NON_FINITE_NUMBER,
        "json_number",
    )


def _pairs_without_duplicates(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key, value in pairs:
        if key in result:
            raise ContractViolation(
                ContractFailureCode.DUPLICATE_KEY,
                key,
            )
        result[key] = value
    return result


def strict_utf8_text(raw: bytes, *, field: str) -> str:
    if type(raw) is not bytes:
        raise ContractViolation(ContractFailureCode.INVALID_TYPE, field)
    try:
        text = raw.decode("utf-8", errors="strict")
    except UnicodeDecodeError as exc:
        raise ContractViolation(
            ContractFailureCode.INVALID_UTF8,
            field,
        ) from exc
    if text.startswith("\ufeff"):
        raise ContractViolation(ContractFailureCode.INVALID_UTF8, field)
    require_nfc(text, field=field)
    return text


def require_nfc(value: str, *, field: str) -> str:
    if type(value) is not str:
        raise ContractViolation(ContractFailureCode.INVALID_TYPE, field)
    if unicodedata.normalize("NFC", value) != value:
        raise ContractViolation(ContractFailureCode.NON_NFC_STRING, field)
    if "\r" in value or "\u2028" in value or "\u2029" in value:
        raise ContractViolation(
            ContractFailureCode.INVALID_LINE_SEPARATOR,
            field,
        )
    return value


def require_lower_sha256(value: str, *, field: str) -> str:
    require_nfc(value, field=field)
    if _LOWER_SHA256.fullmatch(value) is None:
        raise ContractViolation(ContractFailureCode.INVALID_SHA256, field)
    return value


def sha256_bytes(value: bytes) -> str:
    if type(value) is not bytes:
        raise ContractViolation(
            ContractFailureCode.INVALID_TYPE,
            "sha256_input",
        )
    return hashlib.sha256(value).hexdigest()


def require_exact_keys(
    value: Mapping[str, object],
    *,
    allowed_keys: Sequence[str],
    field: str,
) -> None:
    if type(value) is not dict:
        raise ContractViolation(ContractFailureCode.INVALID_TYPE, field)
    expected = tuple(allowed_keys)
    expected_set = set(expected)
    observed_set = set(value)
    unknown = observed_set - expected_set
    missing = expected_set - observed_set
    if unknown:
        raise ContractViolation(
            ContractFailureCode.UNKNOWN_FIELD,
            f"{field}.{sorted(unknown)[0]}",
        )
    if missing:
        raise ContractViolation(
            ContractFailureCode.MISSING_FIELD,
            f"{field}.{sorted(missing)[0]}",
        )


def decode_closed_json_object(
    raw: bytes,
    *,
    allowed_root_keys: Sequence[str],
) -> dict[str, object]:
    text = strict_utf8_text(raw, field="json_bytes")
    try:
        value = json.loads(
            text,
            object_pairs_hook=_pairs_without_duplicates,
            parse_constant=_raise_json_constant,
        )
    except ContractViolation:
        raise
    except (json.JSONDecodeError, TypeError, ValueError) as exc:
        raise ContractViolation(
            ContractFailureCode.INVALID_SCHEMA,
            "json_bytes",
        ) from exc
    if not isinstance(value, dict):
        raise ContractViolation(
            ContractFailureCode.INVALID_TYPE,
            "json_root",
        )
    require_exact_keys(
        value,
        allowed_keys=allowed_root_keys,
        field="json_root",
    )
    _validated_json_value(value, field="json_root")
    return value


def _validated_json_value(value: object, *, field: str) -> object:
    if value is None or type(value) is bool or type(value) is int:
        return value
    if type(value) is float:
        raise ContractViolation(
            ContractFailureCode.UNSUPPORTED_NUMBER,
            field,
        )
    if type(value) is str:
        return require_nfc(value, field=field)
    if type(value) is list:
        return [
            _validated_json_value(item, field=f"{field}[{index}]")
            for index, item in enumerate(value)
        ]
    if type(value) is dict:
        validated: dict[str, object] = {}
        for key, item in value.items():
            if type(key) is not str:
                raise ContractViolation(
                    ContractFailureCode.INVALID_TYPE,
                    f"{field}.key",
                )
            require_nfc(key, field=f"{field}.key")
            if key in validated:
                raise ContractViolation(
                    ContractFailureCode.DUPLICATE_KEY,
                    f"{field}.{key}",
                )
            validated[key] = _validated_json_value(
                item,
                field=f"{field}.{key}",
            )
        return validated
    raise ContractViolation(ContractFailureCode.INVALID_TYPE, field)


def canonical_json_bytes(value: object) -> bytes:
    validated = _validated_json_value(value, field="canonical_root")
    try:
        text = json.dumps(
            validated,
            ensure_ascii=False,
            allow_nan=False,
            sort_keys=True,
            separators=(",", ":"),
        )
    except (TypeError, ValueError) as exc:
        raise ContractViolation(
            ContractFailureCode.INVALID_SCHEMA,
            "canonical_root",
        ) from exc
    require_nfc(text, field="canonical_json")
    return text.encode("utf-8")


def canonical_json_digest(value: object) -> CanonicalJsonDigest:
    raw = canonical_json_bytes(value)
    return CanonicalJsonDigest(
        canonical_bytes=raw,
        canonical_sha256=sha256_bytes(raw),
    )


def pairs_to_closed_object(
    pairs: Sequence[tuple[str, str]],
    *,
    field: str,
) -> dict[str, str]:
    result: dict[str, str] = {}
    for key, value in pairs:
        require_nfc(key, field=f"{field}.key")
        require_nfc(value, field=f"{field}.{key}")
        if key in result:
            raise ContractViolation(
                ContractFailureCode.DUPLICATE_KEY,
                f"{field}.{key}",
            )
        result[key] = value
    return result


PUBLIC_INPUT_TYPE = CanonicalJsonInput
PUBLIC_OUTPUT_TYPE = CanonicalJsonDigest
TYPED_FAILURE_ENUM = ContractFailureCode
