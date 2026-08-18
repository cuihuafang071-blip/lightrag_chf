"""One-shot identity-representation client restricted to explicit loopback HTTP."""

from __future__ import annotations

import http.client
from dataclasses import dataclass
from pathlib import Path
from typing import Mapping
from urllib.parse import urljoin

from preflight_contracts import sha256_bytes, validate_loopback_url, validate_synthetic_root

MODULE_ID = "DMSV_C2B_P0_IDENTITY_REPRESENTATION_CLIENT@v1"
SCHEMA_VERSION = "C2B_P0_IDENTITY_CLIENT_v1"


@dataclass(frozen=True)
class RedirectHop:
    status: int
    requested_url: str
    location: str


@dataclass(frozen=True)
class RepresentationResult:
    disposition: str
    requested_url: str
    final_url: str
    status: int | None
    headers: tuple[tuple[str, str], ...]
    entity_bytes: bytes
    entity_sha256: str
    redirect_chain: tuple[RedirectHop, ...]
    failure: str | None


def _headers_tuple(message: http.client.HTTPMessage) -> tuple[tuple[str, str], ...]:
    return tuple((name, value) for name, value in message.items())


def fetch_identity_once(
    synthetic_root: str | Path,
    url: str,
    *,
    timeout_seconds: float,
    maximum_redirects: int = 2,
) -> RepresentationResult:
    validate_synthetic_root(synthetic_root)
    original = url
    current = url
    redirects: list[RedirectHop] = []
    for _hop in range(maximum_redirects + 1):
        host, port, target = validate_loopback_url(current)
        connection = http.client.HTTPConnection(host, port, timeout=timeout_seconds)
        try:
            connection.request(
                "GET",
                target,
                body=None,
                headers={
                    "Accept-Encoding": "identity",
                    "Cache-Control": "no-store",
                    "Connection": "close",
                    "User-Agent": "DMSV-C2B-P0-SYNTHETIC-v1",
                },
            )
            response = connection.getresponse()
            headers = _headers_tuple(response.headers)
            if response.status in {301, 302, 303, 307, 308}:
                location = response.getheader("Location")
                response.read()
                if location is None:
                    return RepresentationResult(
                        "PENDING",
                        original,
                        current,
                        response.status,
                        headers,
                        b"",
                        sha256_bytes(b""),
                        tuple(redirects),
                        "REDIRECT_WITHOUT_LOCATION",
                    )
                next_url = urljoin(current, location)
                validate_loopback_url(next_url)
                redirects.append(RedirectHop(response.status, current, location))
                current = next_url
                continue
            try:
                entity = response.read()
            except http.client.IncompleteRead as exc:
                return RepresentationResult(
                    "PENDING",
                    original,
                    current,
                    response.status,
                    headers,
                    bytes(exc.partial),
                    sha256_bytes(bytes(exc.partial)),
                    tuple(redirects),
                    "CONTENT_LENGTH_INCOMPLETE",
                )
            content_encoding = response.getheader("Content-Encoding")
            disposition = (
                "ACCEPT"
                if content_encoding is None or content_encoding.strip().lower() == "identity"
                else "PENDING"
            )
            declared = response.getheader("Content-Length")
            if declared is not None and int(declared) != len(entity):
                disposition = "PENDING"
                failure = "CONTENT_LENGTH_MISMATCH"
            elif disposition == "PENDING":
                failure = "NON_IDENTITY_CONTENT_ENCODING"
            else:
                failure = None
            return RepresentationResult(
                disposition,
                original,
                current,
                response.status,
                headers,
                entity,
                sha256_bytes(entity),
                tuple(redirects),
                failure,
            )
        finally:
            connection.close()
    return RepresentationResult(
        "PENDING",
        original,
        current,
        None,
        (),
        b"",
        sha256_bytes(b""),
        tuple(redirects),
        "REDIRECT_LIMIT",
    )


def header_map(result: RepresentationResult) -> Mapping[str, str]:
    return {name.lower(): value for name, value in result.headers}
