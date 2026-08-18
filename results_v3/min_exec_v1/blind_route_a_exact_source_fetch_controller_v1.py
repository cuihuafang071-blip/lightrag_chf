"""Exact-source policy controller with injected DNS/TLS/HTTP interfaces.

No socket, resolver, TLS context, HTTP client, browser, cache, or environment
configuration is created at import time or by this module itself.
"""

from __future__ import annotations

import ipaddress
from dataclasses import dataclass
from enum import Enum
from typing import Protocol

from blind_route_a_contracts_v1 import (
    AuditDecision,
    AuditResult,
    DnsObservation,
    RedirectObservation,
    SourceEvidenceBundle,
    TlsObservation,
    canonical_json_digest,
    require_lower_sha256,
    require_nfc,
    sha256_bytes,
    strict_utf8_text,
)


MODULE_ID = "BLIND_ROUTE_A_EXACT_SOURCE_FETCH_CONTROLLER@v1"
SCHEMA_VERSION = "blind_route_a_exact_source_fetch_controller_schema_v1"

DOI_URL = "https://doi.org/10.1371/journal.pone.0268114"
PLOS_URL = (
    "https://journals.plos.org/plosone/article?"
    "id=10.1371%2Fjournal.pone.0268114"
)
DOI_URL_BYTES = DOI_URL.encode("ascii")
PLOS_URL_BYTES = PLOS_URL.encode("ascii")

_URL_TARGETS = {
    DOI_URL_BYTES: (
        "doi.org",
        "/10.1371/journal.pone.0268114",
        DOI_URL,
    ),
    PLOS_URL_BYTES: (
        "journals.plos.org",
        "/plosone/article?id=10.1371%2Fjournal.pone.0268114",
        PLOS_URL,
    ),
}
_REDIRECT_STATUSES = frozenset({301, 302, 303, 307, 308})
_ALLOWED_FINAL_STATUSES = frozenset({200})
_ALLOWED_RESPONSE_HEADERS = frozenset(
    {
        "content-type",
        "content-length",
        "etag",
        "last-modified",
    }
)
_CONTROL_RESPONSE_HEADERS = _ALLOWED_RESPONSE_HEADERS | frozenset(
    {"location", "content-encoding"}
)


class FetchMethod(str, Enum):
    GET = "GET"


class SourceFetchFailureCode(str, Enum):
    INVALID_SCHEMA = "INVALID_SCHEMA"
    AUTHORIZATION_MISSING = "AUTHORIZATION_MISSING"
    URL_NOT_EXACT = "URL_NOT_EXACT"
    METHOD_NOT_ALLOWED = "METHOD_NOT_ALLOWED"
    SIZE_LIMIT = "SIZE_LIMIT"
    AUDIT_FAILURE = "AUDIT_FAILURE"
    DNS_FAILURE = "DNS_FAILURE"
    DNS_INVALID_ANSWER = "DNS_INVALID_ANSWER"
    TLS_FAILURE = "TLS_FAILURE"
    REQUEST_IDENTITY_MISMATCH = "REQUEST_IDENTITY_MISMATCH"
    REDIRECT_NOT_ALLOWED = "REDIRECT_NOT_ALLOWED"
    REDIRECT_TARGET_MISMATCH = "REDIRECT_TARGET_MISMATCH"
    STATUS_NOT_ALLOWED = "STATUS_NOT_ALLOWED"
    RESPONSE_HEADER = "RESPONSE_HEADER"
    RESPONSE_TOO_LARGE = "RESPONSE_TOO_LARGE"
    RESPONSE_ENCODING = "RESPONSE_ENCODING"
    SOURCE_UNAVAILABLE = "SOURCE_UNAVAILABLE"


class SourceFetchFailure(RuntimeError):
    def __init__(self, code: SourceFetchFailureCode, field: str) -> None:
        self.code = code
        self.field = field
        super().__init__(f"{code.value}:{field}")


@dataclass(frozen=True, slots=True)
class TLSHTTPResponse:
    request_url_bytes: bytes
    status: int
    headers: tuple[tuple[str, str], ...]
    body: bytes
    selected_ip: str
    tls_version: str
    sni: str
    certificate_hostname_match: bool


class ResolverPort(Protocol):
    def resolve_exact_host(self, host: str) -> tuple[str, ...]:
        """Return a complete synthetic or production answer set."""


class TLSHTTPPort(Protocol):
    def request_once(
        self,
        *,
        host: str,
        selected_ip: str,
        port: int,
        method: str,
        target: str,
        request_url_bytes: bytes,
        server_name: str,
        allow_redirects: bool,
        use_cookies: bool,
        use_cache: bool,
        use_environment_proxy: bool,
        automatic_decompression: bool,
        javascript: bool,
        authentication: bool,
        fetch_subresources: bool,
        maximum_response_bytes: int,
    ) -> TLSHTTPResponse:
        """Perform exactly one non-redirecting injected request."""


class SourceAuditPort(Protocol):
    def record_source_control_event(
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
class ExactSourceFetchCommand:
    schema_id: str
    requested_url_bytes: bytes
    method: FetchMethod
    maximum_response_bytes: int
    execution_authorization_id: str
    controller_module_sha256: str
    resolver_port: ResolverPort
    tls_http_port: TLSHTTPPort
    audit_port: SourceAuditPort


@dataclass(frozen=True, slots=True)
class ExactSourceFetchResult:
    source_evidence_bundle: SourceEvidenceBundle
    request_count: int
    redirect_count: int


def _failure(
    code: SourceFetchFailureCode,
    field: str,
) -> SourceFetchFailure:
    return SourceFetchFailure(code, field)


def _audit(
    port: SourceAuditPort,
    *,
    action: str,
    object_id: str,
    decision: AuditDecision,
    result: AuditResult,
    evidence: object,
) -> None:
    digest = canonical_json_digest(evidence).canonical_sha256
    committed = port.record_source_control_event(
        action=action,
        object_id=object_id,
        decision=decision,
        result=result,
        evidence_sha256=digest,
    )
    if committed is not True:
        raise _failure(SourceFetchFailureCode.AUDIT_FAILURE, action)


def _validate_url_bytes(value: bytes) -> tuple[str, str, str]:
    if type(value) is not bytes or value not in _URL_TARGETS:
        raise _failure(SourceFetchFailureCode.URL_NOT_EXACT, "requested_url_bytes")
    return _URL_TARGETS[value]


def _resolve_host(
    command: ExactSourceFetchCommand,
    *,
    host: str,
) -> DnsObservation:
    _audit(
        command.audit_port,
        action="DNS_QUERY_PROPOSED",
        object_id=host,
        decision=AuditDecision.ALLOW,
        result=AuditResult.PASS,
        evidence={"host": host},
    )
    try:
        answers = command.resolver_port.resolve_exact_host(host)
    except Exception as exc:
        raise _failure(SourceFetchFailureCode.DNS_FAILURE, "resolver_port") from exc
    if type(answers) is not tuple or not answers:
        raise _failure(SourceFetchFailureCode.DNS_FAILURE, "answer_set")
    validated: list[str] = []
    for index, answer in enumerate(answers):
        if type(answer) is not str:
            raise _failure(
                SourceFetchFailureCode.DNS_INVALID_ANSWER,
                f"answer_set[{index}]",
            )
        try:
            normalized = str(ipaddress.ip_address(answer))
        except ValueError as exc:
            raise _failure(
                SourceFetchFailureCode.DNS_INVALID_ANSWER,
                f"answer_set[{index}]",
            ) from exc
        if normalized != answer:
            raise _failure(
                SourceFetchFailureCode.DNS_INVALID_ANSWER,
                f"answer_set[{index}]",
            )
        validated.append(answer)
    if len(set(validated)) != len(validated):
        raise _failure(SourceFetchFailureCode.DNS_INVALID_ANSWER, "answer_set")
    ordered = tuple(sorted(validated))
    selected_ip = ordered[0]
    _audit(
        command.audit_port,
        action="DNS_RESULT",
        object_id=host,
        decision=AuditDecision.ALLOW,
        result=AuditResult.PASS,
        evidence={
            "host": host,
            "answer_set": list(ordered),
            "selected_ip": selected_ip,
        },
    )
    return DnsObservation(
        query_name=host,
        answer_set=ordered,
        selected_ip=selected_ip,
    )


def _header_map(
    headers: tuple[tuple[str, str], ...],
) -> dict[str, str]:
    if type(headers) is not tuple:
        raise _failure(SourceFetchFailureCode.RESPONSE_HEADER, "headers")
    result: dict[str, str] = {}
    for index, pair in enumerate(headers):
        if type(pair) is not tuple or len(pair) != 2:
            raise _failure(
                SourceFetchFailureCode.RESPONSE_HEADER,
                f"headers[{index}]",
            )
        name, value = pair
        require_nfc(name, field=f"headers[{index}].name")
        require_nfc(value, field=f"headers[{index}].value")
        normalized = name.lower()
        if name != normalized:
            raise _failure(
                SourceFetchFailureCode.RESPONSE_HEADER,
                f"headers[{index}].name",
            )
        if normalized not in _CONTROL_RESPONSE_HEADERS:
            continue
        if normalized in result:
            raise _failure(
                SourceFetchFailureCode.RESPONSE_HEADER,
                f"headers[{index}].name",
            )
        result[normalized] = value
    return result


def _request_one(
    command: ExactSourceFetchCommand,
    *,
    url_bytes: bytes,
) -> tuple[TLSHTTPResponse, DnsObservation, TlsObservation]:
    host, target, url_text = _validate_url_bytes(url_bytes)
    dns = _resolve_host(command, host=host)
    _audit(
        command.audit_port,
        action="SOURCE_REQUEST_PROPOSED",
        object_id=url_text,
        decision=AuditDecision.ALLOW,
        result=AuditResult.PASS,
        evidence={
            "url_base16": url_bytes.hex(),
            "host": host,
            "selected_ip": dns.selected_ip,
            "method": command.method.value,
            "port": 443,
        },
    )
    try:
        response = command.tls_http_port.request_once(
            host=host,
            selected_ip=dns.selected_ip,
            port=443,
            method=command.method.value,
            target=target,
            request_url_bytes=url_bytes,
            server_name=host,
            allow_redirects=False,
            use_cookies=False,
            use_cache=False,
            use_environment_proxy=False,
            automatic_decompression=False,
            javascript=False,
            authentication=False,
            fetch_subresources=False,
            maximum_response_bytes=command.maximum_response_bytes,
        )
    except Exception as exc:
        raise _failure(
            SourceFetchFailureCode.SOURCE_UNAVAILABLE,
            "tls_http_port",
        ) from exc
    if response.request_url_bytes != url_bytes:
        raise _failure(
            SourceFetchFailureCode.REQUEST_IDENTITY_MISMATCH,
            "request_url_bytes",
        )
    if response.selected_ip != dns.selected_ip:
        raise _failure(
            SourceFetchFailureCode.REQUEST_IDENTITY_MISMATCH,
            "selected_ip",
        )
    if (
        response.sni != host
        or not response.certificate_hostname_match
        or not response.tls_version
    ):
        raise _failure(SourceFetchFailureCode.TLS_FAILURE, "tls_observation")
    require_nfc(response.tls_version, field="response.tls_version")
    if type(response.body) is not bytes:
        raise _failure(SourceFetchFailureCode.RESPONSE_ENCODING, "body")
    if len(response.body) > command.maximum_response_bytes:
        raise _failure(SourceFetchFailureCode.RESPONSE_TOO_LARGE, "body")
    tls = TlsObservation(
        host=host,
        selected_ip=dns.selected_ip,
        tls_version=response.tls_version,
        sni=response.sni,
        certificate_hostname_match=response.certificate_hostname_match,
    )
    _audit(
        command.audit_port,
        action="TLS_RESULT",
        object_id=url_text,
        decision=AuditDecision.ALLOW,
        result=AuditResult.PASS,
        evidence={
            "host": host,
            "selected_ip": dns.selected_ip,
            "tls_version": response.tls_version,
            "sni": response.sni,
            "certificate_hostname_match": (
                response.certificate_hostname_match
            ),
        },
    )
    return response, dns, tls


def fetch_exact_source(
    command: ExactSourceFetchCommand,
) -> ExactSourceFetchResult:
    if command.schema_id != SCHEMA_VERSION:
        raise _failure(SourceFetchFailureCode.INVALID_SCHEMA, "schema_id")
    if type(command.execution_authorization_id) is not str:
        raise _failure(
            SourceFetchFailureCode.AUTHORIZATION_MISSING,
            "execution_authorization_id",
        )
    require_nfc(
        command.execution_authorization_id,
        field="execution_authorization_id",
    )
    if not command.execution_authorization_id:
        raise _failure(
            SourceFetchFailureCode.AUTHORIZATION_MISSING,
            "execution_authorization_id",
        )
    if command.method is not FetchMethod.GET:
        raise _failure(SourceFetchFailureCode.METHOD_NOT_ALLOWED, "method")
    if (
        type(command.maximum_response_bytes) is not int
        or command.maximum_response_bytes <= 0
    ):
        raise _failure(
            SourceFetchFailureCode.SIZE_LIMIT,
            "maximum_response_bytes",
        )
    require_lower_sha256(
        command.controller_module_sha256,
        field="controller_module_sha256",
    )
    _, _, requested_text = _validate_url_bytes(command.requested_url_bytes)

    first, first_dns, first_tls = _request_one(
        command,
        url_bytes=command.requested_url_bytes,
    )
    request_sequence = [requested_text]
    dns_observations = [first_dns]
    tls_observations = [first_tls]
    redirects: list[RedirectObservation] = []
    response = first
    final_url = requested_text
    request_count = 1

    first_headers = _header_map(first.headers)
    if first.status in _REDIRECT_STATUSES:
        if command.requested_url_bytes != DOI_URL_BYTES:
            raise _failure(
                SourceFetchFailureCode.REDIRECT_NOT_ALLOWED,
                "redirect",
            )
        location = first_headers.get("location")
        if location is None:
            raise _failure(
                SourceFetchFailureCode.REDIRECT_TARGET_MISMATCH,
                "location",
            )
        try:
            location_bytes = location.encode("ascii", errors="strict")
        except UnicodeEncodeError as exc:
            raise _failure(
                SourceFetchFailureCode.REDIRECT_TARGET_MISMATCH,
                "location",
            ) from exc
        decision = (
            AuditDecision.ALLOW
            if location_bytes == PLOS_URL_BYTES
            else AuditDecision.BLOCK
        )
        redirect = RedirectObservation(
            source_url=DOI_URL,
            status=first.status,
            location_bytes=location_bytes,
            decision=decision,
        )
        redirects.append(redirect)
        _audit(
            command.audit_port,
            action="SOURCE_REDIRECT_DECISION",
            object_id=DOI_URL,
            decision=decision,
            result=(
                AuditResult.PASS
                if decision is AuditDecision.ALLOW
                else AuditResult.BLOCKED
            ),
            evidence={
                "source_url": DOI_URL,
                "status": first.status,
                "location_base16": location_bytes.hex(),
            },
        )
        if decision is not AuditDecision.ALLOW:
            raise _failure(
                SourceFetchFailureCode.REDIRECT_TARGET_MISMATCH,
                "location",
            )
        response, second_dns, second_tls = _request_one(
            command,
            url_bytes=PLOS_URL_BYTES,
        )
        request_count = 2
        request_sequence.append(PLOS_URL)
        dns_observations.append(second_dns)
        tls_observations.append(second_tls)
        final_url = PLOS_URL
        if response.status in _REDIRECT_STATUSES:
            raise _failure(
                SourceFetchFailureCode.REDIRECT_NOT_ALLOWED,
                "second_redirect",
            )

    if response.status not in _ALLOWED_FINAL_STATUSES:
        raise _failure(SourceFetchFailureCode.STATUS_NOT_ALLOWED, "status")
    final_headers = _header_map(response.headers)
    content_encoding = final_headers.get("content-encoding")
    if content_encoding not in (None, "", "identity"):
        raise _failure(
            SourceFetchFailureCode.RESPONSE_ENCODING,
            "content-encoding",
        )
    content_type = final_headers.get("content-type", "")
    if not content_type:
        raise _failure(
            SourceFetchFailureCode.RESPONSE_HEADER,
            "content-type",
        )
    text = strict_utf8_text(response.body, field="source_body")
    raw_hash = sha256_bytes(response.body)
    text_hash = sha256_bytes(text.encode("utf-8"))
    allowlisted_headers = tuple(
        (name, final_headers[name])
        for name in sorted(_ALLOWED_RESPONSE_HEADERS)
        if name in final_headers
    )
    _audit(
        command.audit_port,
        action="SOURCE_RESPONSE",
        object_id=final_url,
        decision=AuditDecision.ALLOW,
        result=AuditResult.PASS,
        evidence={
            "final_url": final_url,
            "status": response.status,
            "content_type": content_type,
            "byte_count": len(response.body),
            "raw_body_sha256": raw_hash,
        },
    )

    bundle = SourceEvidenceBundle(
        schema_id=SCHEMA_VERSION,
        requested_url=requested_text,
        request_sequence=tuple(request_sequence),
        dns_observations=tuple(dns_observations),
        tls_observations=tuple(tls_observations),
        redirect_observations=tuple(redirects),
        final_url=final_url,
        status=response.status,
        content_type=content_type,
        response_headers_allowlist=allowlisted_headers,
        raw_body_bytes=response.body,
        raw_body_sha256=raw_hash,
        byte_count=len(response.body),
        strict_utf8_text=text,
        text_sha256=text_hash,
        controller_module_sha256=command.controller_module_sha256,
    )
    return ExactSourceFetchResult(
        source_evidence_bundle=bundle,
        request_count=request_count,
        redirect_count=len(redirects),
    )


PUBLIC_INPUT_TYPE = ExactSourceFetchCommand
PUBLIC_OUTPUT_TYPE = ExactSourceFetchResult
TYPED_FAILURE_ENUM = SourceFetchFailureCode
