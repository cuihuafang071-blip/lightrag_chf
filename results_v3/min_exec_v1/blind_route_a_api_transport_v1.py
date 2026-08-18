"""One-shot, injected Route A API transport with complete evidence binding.

This module has no provider SDK, environment/configuration reader, cache,
retry middleware, filesystem access, or module-level client initialization.
"""

from __future__ import annotations

import base64
from dataclasses import dataclass
from enum import Enum
from typing import Protocol

from blind_route_a_contracts_v1 import (
    AuditDecision,
    AuditResult,
    CanonicalReviewRequestEnvelope,
    FixedGenerationParameters,
    ProviderResponseEnvelope,
    canonical_json_digest,
    pairs_to_closed_object,
    require_lower_sha256,
    require_nfc,
    sha256_bytes,
)


MODULE_ID = "BLIND_ROUTE_A_API_TRANSPORT@v1"
SCHEMA_VERSION = "blind_route_a_api_transport_schema_v1"

_ALLOWED_PROVIDER_HEADERS = frozenset(
    {
        "content-type",
        "date",
        "x-request-id",
        "x-response-id",
    }
)


class ProviderRevisionKind(str, Enum):
    IMMUTABLE_DEPLOYMENT = "IMMUTABLE_DEPLOYMENT"
    MUTABLE_ALIAS = "MUTABLE_ALIAS"
    UNKNOWN = "UNKNOWN"


class RequiredProviderRevisionPolicy(str, Enum):
    IMMUTABLE_DEPLOYMENT_ONLY = "IMMUTABLE_DEPLOYMENT_ONLY"


class APITransportFailureCode(str, Enum):
    INVALID_REQUEST_ENVELOPE = "INVALID_REQUEST_ENVELOPE"
    INVALID_TRANSPORT_IDENTITY = "INVALID_TRANSPORT_IDENTITY"
    CAPABILITY_REUSED = "CAPABILITY_REUSED"
    AUDIT_FAILURE = "AUDIT_FAILURE"
    SECOND_INVOCATION = "SECOND_INVOCATION"
    PROVIDER_EXCEPTION = "PROVIDER_EXCEPTION"
    INVALID_RESPONSE = "INVALID_RESPONSE"
    MULTIPLE_RESPONSES = "MULTIPLE_RESPONSES"
    PROVIDER_IDENTITY_MISSING = "PROVIDER_IDENTITY_MISSING"
    MUTABLE_MODEL_ALIAS = "MUTABLE_MODEL_ALIAS"
    RESPONSE_ID_MISSING = "RESPONSE_ID_MISSING"
    RESPONSE_HASH_MISMATCH = "RESPONSE_HASH_MISMATCH"
    SECRET_LEAK = "SECRET_LEAK"


class APITransportFailure(RuntimeError):
    """Typed transport failure with a fixed, value-redacted message."""

    def __init__(self, code: APITransportFailureCode, field: str) -> None:
        self.code = code
        self.field = field
        super().__init__(f"{code.value}:{field}")


class OpaqueCapability:
    """A non-printable, non-serializable, single-borrow capability handle."""

    __slots__ = ("__handle", "__borrowed")

    def __init__(self, handle: object) -> None:
        self.__handle = handle
        self.__borrowed = False

    def borrow_once(self) -> object:
        if self.__borrowed:
            raise APITransportFailure(
                APITransportFailureCode.CAPABILITY_REUSED,
                "opaque_capability",
            )
        self.__borrowed = True
        return self.__handle

    def __repr__(self) -> str:
        return "<opaque-capability>"

    def __str__(self) -> str:
        raise TypeError("opaque capability cannot be converted to text")

    def __reduce__(self) -> object:
        raise TypeError("opaque capability cannot be serialized")

    def __getstate__(self) -> object:
        raise TypeError("opaque capability cannot be serialized")


class OpaqueEndpointCapability(OpaqueCapability):
    pass


class OpaqueCredentialCapability(OpaqueCapability):
    pass


@dataclass(frozen=True, slots=True)
class RawProviderResponse:
    raw_response_body_bytes: bytes
    http_status: int
    headers: tuple[tuple[str, str], ...]
    reviewer_content: str
    choice_count: int
    provider_returned_model: str
    provider_returned_deployment: str
    provider_returned_revision: str
    provider_revision_kind: ProviderRevisionKind
    provider_revision_evidence: str
    provider_request_id: str
    provider_response_id: str


class ProviderInvokePort(Protocol):
    def invoke_exactly_once(
        self,
        *,
        endpoint_handle: object,
        credential_handle: object,
        canonical_request_bytes: bytes,
        requested_model_identifier: str,
        generation_parameters: FixedGenerationParameters,
        stream: bool,
        response_count: int,
        retry_count: int,
        retrieval: bool,
        browser: bool,
        filesystem: bool,
        regeneration: bool,
        use_cache: bool,
        allow_fallback: bool,
        tools: tuple[object, ...],
        history_messages: tuple[object, ...],
    ) -> RawProviderResponse:
        """Invoke one preconfigured provider transport without retry."""


class TransportAuditPort(Protocol):
    def record_transport_control_event(
        self,
        *,
        action: str,
        object_id: str,
        decision: AuditDecision,
        result: AuditResult,
        evidence_sha256: str,
    ) -> bool:
        """Return True only after the event is durably committed."""


@dataclass(frozen=True, slots=True)
class StatelessProviderCall:
    request_envelope: CanonicalReviewRequestEnvelope
    requested_model_identifier: str
    required_provider_revision_policy: RequiredProviderRevisionPolicy
    fixed_generation_parameters: FixedGenerationParameters
    transport_module_sha256: str
    endpoint_capability: OpaqueEndpointCapability
    credential_capability: OpaqueCredentialCapability
    provider_invoke_port: ProviderInvokePort
    audit_port: TransportAuditPort
    synthetic_leak_canaries: tuple[bytes, ...] = ()


@dataclass(frozen=True, slots=True)
class StatelessProviderCallResult:
    response_envelope: ProviderResponseEnvelope
    invocation_count: int
    provider_identity_gate: AuditResult


def _failure(
    code: APITransportFailureCode,
    field: str,
) -> APITransportFailure:
    return APITransportFailure(code, field)


def _audit(
    port: TransportAuditPort,
    *,
    action: str,
    object_id: str,
    decision: AuditDecision,
    result: AuditResult,
    evidence: object,
) -> None:
    evidence_sha256 = canonical_json_digest(evidence).canonical_sha256
    committed = port.record_transport_control_event(
        action=action,
        object_id=object_id,
        decision=decision,
        result=result,
        evidence_sha256=evidence_sha256,
    )
    if committed is not True:
        raise _failure(APITransportFailureCode.AUDIT_FAILURE, action)


def _generation_parameters_object(
    value: FixedGenerationParameters,
) -> dict[str, object]:
    if (
        type(value.temperature) is not str
        or type(value.top_p) is not str
        or type(value.seed) is not int
        or type(value.frequency_penalty) is not str
        or type(value.presence_penalty) is not str
        or value.stop is not None
        or type(value.stream) is not bool
        or type(value.response_count) is not int
        or type(value.retry_count) is not int
        or type(value.regeneration) is not bool
    ):
        raise _failure(
            APITransportFailureCode.INVALID_REQUEST_ENVELOPE,
            "fixed_generation_parameter_types",
        )
    expected = FixedGenerationParameters(
        temperature="0.0",
        top_p="1.0",
        seed=0,
        frequency_penalty="0.0",
        presence_penalty="0.0",
        stop=None,
        stream=False,
        response_count=1,
        retry_count=0,
        regeneration=False,
    )
    if value != expected:
        raise _failure(
            APITransportFailureCode.INVALID_REQUEST_ENVELOPE,
            "fixed_generation_parameters",
        )
    return {
        "temperature": value.temperature,
        "top_p": value.top_p,
        "seed": value.seed,
        "frequency_penalty": value.frequency_penalty,
        "presence_penalty": value.presence_penalty,
        "stop": value.stop,
        "stream": value.stream,
        "response_count": value.response_count,
        "retry_count": value.retry_count,
        "regeneration": value.regeneration,
    }


def _allowlisted_headers(
    headers: tuple[tuple[str, str], ...],
) -> tuple[tuple[str, str], ...]:
    selected: dict[str, str] = {}
    for index, pair in enumerate(headers):
        if type(pair) is not tuple or len(pair) != 2:
            raise _failure(
                APITransportFailureCode.INVALID_RESPONSE,
                f"headers[{index}]",
            )
        name, value = pair
        require_nfc(name, field=f"headers[{index}].name")
        require_nfc(value, field=f"headers[{index}].value")
        normalized = name.lower()
        if normalized in _ALLOWED_PROVIDER_HEADERS:
            if normalized in selected:
                raise _failure(
                    APITransportFailureCode.INVALID_RESPONSE,
                    f"headers.{normalized}",
                )
            selected[normalized] = value
    return tuple((name, selected[name]) for name in sorted(selected))


def _scan_synthetic_canaries(
    canaries: tuple[bytes, ...],
    *surfaces: bytes,
) -> None:
    for index, canary in enumerate(canaries):
        if type(canary) is not bytes or not canary:
            raise _failure(
                APITransportFailureCode.SECRET_LEAK,
                f"synthetic_leak_canaries[{index}]",
            )
        if any(canary in surface for surface in surfaces):
            raise _failure(
                APITransportFailureCode.SECRET_LEAK,
                f"synthetic_leak_canaries[{index}]",
            )


def call_stateless_provider_once(
    command: StatelessProviderCall,
) -> StatelessProviderCallResult:
    envelope = command.request_envelope
    if (
        envelope.schema_id != "blind_route_a_request_packager_schema_v1"
        or envelope.candidate_id != "C1A_CAND_0006"
        or sha256_bytes(envelope.canonical_bytes) != envelope.canonical_sha256
        or envelope.requested_model_identifier
        != command.requested_model_identifier
    ):
        raise _failure(
            APITransportFailureCode.INVALID_REQUEST_ENVELOPE,
            "request_envelope",
        )
    if (
        command.required_provider_revision_policy
        is not RequiredProviderRevisionPolicy.IMMUTABLE_DEPLOYMENT_ONLY
    ):
        raise _failure(
            APITransportFailureCode.INVALID_REQUEST_ENVELOPE,
            "required_provider_revision_policy",
        )
    require_lower_sha256(
        command.transport_module_sha256,
        field="transport_module_sha256",
    )
    generation_object = _generation_parameters_object(
        command.fixed_generation_parameters
    )
    generation_digest = canonical_json_digest(generation_object)
    if generation_digest.canonical_sha256 != envelope.generation_parameters_sha256:
        raise _failure(
            APITransportFailureCode.INVALID_REQUEST_ENVELOPE,
            "generation_parameters_sha256",
        )

    _audit(
        command.audit_port,
        action="API_CALL_PROPOSED",
        object_id=envelope.canonical_sha256,
        decision=AuditDecision.ALLOW,
        result=AuditResult.PASS,
        evidence={
            "request_envelope_sha256": envelope.canonical_sha256,
            "requested_model_identifier": command.requested_model_identifier,
            "transport_module_sha256": command.transport_module_sha256,
            "generation_parameters_sha256": generation_digest.canonical_sha256,
            "history_message_count": 0,
            "tool_count": 0,
            "response_count": 1,
            "retry_count": 0,
            "stream": False,
        },
    )

    endpoint_handle = command.endpoint_capability.borrow_once()
    credential_handle = command.credential_capability.borrow_once()
    invocation_count = 0
    try:
        if invocation_count != 0:
            raise _failure(
                APITransportFailureCode.SECOND_INVOCATION,
                "provider_invoke_port",
            )
        invocation_count = 1
        raw = command.provider_invoke_port.invoke_exactly_once(
            endpoint_handle=endpoint_handle,
            credential_handle=credential_handle,
            canonical_request_bytes=envelope.canonical_bytes,
            requested_model_identifier=command.requested_model_identifier,
            generation_parameters=command.fixed_generation_parameters,
            stream=False,
            response_count=1,
            retry_count=0,
            retrieval=False,
            browser=False,
            filesystem=False,
            regeneration=False,
            use_cache=False,
            allow_fallback=False,
            tools=(),
            history_messages=(),
        )
    except APITransportFailure:
        raise
    except Exception:
        raise _failure(
            APITransportFailureCode.PROVIDER_EXCEPTION,
            "provider_invoke_port",
        ) from None

    if invocation_count != 1:
        raise _failure(
            APITransportFailureCode.SECOND_INVOCATION,
            "invocation_count",
        )
    if type(raw.raw_response_body_bytes) is not bytes:
        raise _failure(
            APITransportFailureCode.INVALID_RESPONSE,
            "raw_response_body_bytes",
        )
    if type(raw.choice_count) is not int or raw.choice_count != 1:
        raise _failure(
            APITransportFailureCode.MULTIPLE_RESPONSES,
            "choice_count",
        )
    if (
        type(raw.http_status) is not int
        or raw.http_status < 200
        or raw.http_status >= 300
    ):
        raise _failure(
            APITransportFailureCode.INVALID_RESPONSE,
            "http_status",
        )
    require_nfc(raw.reviewer_content, field="reviewer_content")
    if not raw.reviewer_content.strip():
        raise _failure(
            APITransportFailureCode.INVALID_RESPONSE,
            "reviewer_content",
        )
    identity_values = (
        raw.provider_returned_model,
        raw.provider_returned_deployment,
        raw.provider_returned_revision,
        raw.provider_revision_evidence,
    )
    for index, value in enumerate(identity_values):
        require_nfc(value, field=f"provider_identity[{index}]")
        if not value:
            raise _failure(
                APITransportFailureCode.PROVIDER_IDENTITY_MISSING,
                f"provider_identity[{index}]",
            )
    if raw.provider_revision_kind is not ProviderRevisionKind.IMMUTABLE_DEPLOYMENT:
        raise _failure(
            APITransportFailureCode.MUTABLE_MODEL_ALIAS,
            "provider_revision_kind",
        )
    for field, value in (
        ("provider_request_id", raw.provider_request_id),
        ("provider_response_id", raw.provider_response_id),
    ):
        require_nfc(value, field=field)
        if not value:
            raise _failure(APITransportFailureCode.RESPONSE_ID_MISSING, field)

    allowlisted_headers = _allowlisted_headers(raw.headers)
    header_object = pairs_to_closed_object(
        allowlisted_headers,
        field="response_headers_allowlist",
    )
    raw_body_sha256 = sha256_bytes(raw.raw_response_body_bytes)
    reviewer_content_bytes = raw.reviewer_content.encode("utf-8")
    reviewer_content_sha256 = sha256_bytes(reviewer_content_bytes)
    response_object = {
        "schema_id": SCHEMA_VERSION,
        "request_envelope_sha256": envelope.canonical_sha256,
        "transport_module_sha256": command.transport_module_sha256,
        "requested_model_identifier": command.requested_model_identifier,
        "provider_returned_model": raw.provider_returned_model,
        "provider_returned_deployment": raw.provider_returned_deployment,
        "provider_returned_revision": raw.provider_returned_revision,
        "provider_revision_kind": raw.provider_revision_kind.value,
        "provider_revision_evidence": raw.provider_revision_evidence,
        "provider_request_id": raw.provider_request_id,
        "provider_response_id": raw.provider_response_id,
        "http_status": raw.http_status,
        "response_headers_allowlist": header_object,
        "raw_response_body_base64": base64.b64encode(
            raw.raw_response_body_bytes
        ).decode("ascii"),
        "raw_response_body_sha256": raw_body_sha256,
        "reviewer_content": raw.reviewer_content,
        "reviewer_content_raw_sha256": reviewer_content_sha256,
        "generation_parameters": generation_object,
        "generation_parameters_sha256": generation_digest.canonical_sha256,
        "invocation_count": invocation_count,
    }
    response_digest = canonical_json_digest(response_object)
    _scan_synthetic_canaries(
        command.synthetic_leak_canaries,
        envelope.canonical_bytes,
        raw.raw_response_body_bytes,
        response_digest.canonical_bytes,
    )

    _audit(
        command.audit_port,
        action="API_RESPONSE_RECEIVED",
        object_id=raw.provider_response_id,
        decision=AuditDecision.NA,
        result=AuditResult.PASS,
        evidence={
            "request_envelope_sha256": envelope.canonical_sha256,
            "raw_response_body_sha256": raw_body_sha256,
            "canonical_response_sha256": response_digest.canonical_sha256,
            "provider_request_id": raw.provider_request_id,
            "provider_response_id": raw.provider_response_id,
            "provider_returned_model": raw.provider_returned_model,
            "provider_returned_deployment": raw.provider_returned_deployment,
            "provider_returned_revision": raw.provider_returned_revision,
            "provider_revision_kind": raw.provider_revision_kind.value,
            "invocation_count": invocation_count,
        },
    )

    response_envelope = ProviderResponseEnvelope(
        schema_id=SCHEMA_VERSION,
        request_envelope_sha256=envelope.canonical_sha256,
        transport_module_sha256=command.transport_module_sha256,
        requested_model_identifier=command.requested_model_identifier,
        provider_returned_model=raw.provider_returned_model,
        provider_returned_deployment=raw.provider_returned_deployment,
        provider_returned_revision=raw.provider_returned_revision,
        provider_revision_is_immutable=True,
        provider_revision_evidence=raw.provider_revision_evidence,
        provider_request_id=raw.provider_request_id,
        provider_response_id=raw.provider_response_id,
        http_status=raw.http_status,
        response_headers_allowlist=allowlisted_headers,
        raw_response_body_bytes=raw.raw_response_body_bytes,
        raw_response_body_sha256=raw_body_sha256,
        reviewer_content=raw.reviewer_content,
        reviewer_content_raw_sha256=reviewer_content_sha256,
        canonical_response_bytes=response_digest.canonical_bytes,
        canonical_response_sha256=response_digest.canonical_sha256,
        generation_parameters_sha256=generation_digest.canonical_sha256,
        invocation_count=invocation_count,
    )
    return StatelessProviderCallResult(
        response_envelope=response_envelope,
        invocation_count=invocation_count,
        provider_identity_gate=AuditResult.PASS,
    )


PUBLIC_INPUT_TYPE = StatelessProviderCall
PUBLIC_OUTPUT_TYPE = StatelessProviderCallResult
TYPED_FAILURE_ENUM = APITransportFailureCode
