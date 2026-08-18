"""One-shot raw identity-representation client for explicit loopback HTTP."""

from __future__ import annotations

import socket
from dataclasses import dataclass
from pathlib import Path
from typing import Mapping
from urllib.parse import urljoin

from preflight_contracts import sha256_bytes, validate_loopback_url, validate_synthetic_root

MODULE_ID = "DMSV_C2B_P0_IDENTITY_REPRESENTATION_CLIENT@v2"
SCHEMA_VERSION = "C2B_P0_IDENTITY_CLIENT_v2"
MAXIMUM_RESPONSE_BYTES = 4 * 1024 * 1024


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
    request_count: int
    declared_content_length: int | None
    observed_entity_length: int
    failure: str | None


def _read_to_eof(connection: socket.socket) -> bytes:
    chunks: list[bytes] = []
    total = 0
    while True:
        chunk = connection.recv(65536)
        if not chunk:
            break
        total += len(chunk)
        if total > MAXIMUM_RESPONSE_BYTES:
            raise ValueError("synthetic response limit exceeded")
        chunks.append(chunk)
    return b"".join(chunks)


def _decode_chunked(body: bytes) -> bytes:
    cursor = 0
    output = bytearray()
    while True:
        line_end = body.find(b"\r\n", cursor)
        if line_end < 0:
            raise ValueError("chunk size line missing")
        size_token = body[cursor:line_end].split(b";", 1)[0]
        size = int(size_token, 16)
        cursor = line_end + 2
        if size == 0:
            trailer_end = body.find(b"\r\n\r\n", cursor)
            if trailer_end < 0 and body[cursor:] != b"\r\n":
                raise ValueError("chunk trailer terminator missing")
            return bytes(output)
        end = cursor + size
        if end + 2 > len(body) or body[end : end + 2] != b"\r\n":
            raise ValueError("chunk body incomplete")
        output.extend(body[cursor:end])
        cursor = end + 2


def _exchange(host: str, port: int, target: str, timeout_seconds: float) -> tuple[
    int, tuple[tuple[str, str], ...], bytes
]:
    request = (
        f"GET {target} HTTP/1.1\r\n"
        f"Host: {host}:{port}\r\n"
        "Accept-Encoding: identity\r\n"
        "Cache-Control: no-store\r\n"
        "Connection: close\r\n"
        "User-Agent: DMSV-C2B-P0-SYNTHETIC-v2\r\n"
        "\r\n"
    ).encode("ascii")
    with socket.create_connection((host, port), timeout=timeout_seconds) as connection:
        connection.settimeout(timeout_seconds)
        connection.sendall(request)
        raw = _read_to_eof(connection)
    head, separator, body = raw.partition(b"\r\n\r\n")
    if not separator:
        raise ValueError("HTTP header terminator missing")
    lines = head.split(b"\r\n")
    version, status_token, _reason = lines[0].decode("ascii", "strict").split(" ", 2)
    if version != "HTTP/1.1":
        raise ValueError("HTTP/1.1 required")
    headers: list[tuple[str, str]] = []
    for line in lines[1:]:
        name, marker, value = line.partition(b":")
        if not marker:
            raise ValueError("malformed header")
        headers.append(
            (name.decode("ascii", "strict"), value.decode("ascii", "strict").strip())
        )
    return int(status_token), tuple(headers), body


def _header_values(headers: tuple[tuple[str, str], ...], name: str) -> tuple[str, ...]:
    lowered = name.lower()
    return tuple(value for key, value in headers if key.lower() == lowered)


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
    request_count = 0
    for _hop in range(maximum_redirects + 1):
        host, port, target = validate_loopback_url(current)
        request_count += 1
        try:
            status, headers, wire_body = _exchange(host, port, target, timeout_seconds)
        except (OSError, ValueError) as exc:
            return RepresentationResult(
                "PENDING",
                original,
                current,
                None,
                (),
                b"",
                sha256_bytes(b""),
                tuple(redirects),
                request_count,
                None,
                0,
                f"TRANSPORT_OR_FRAMING:{type(exc).__name__}",
            )
        if status in {301, 302, 303, 307, 308}:
            locations = _header_values(headers, "Location")
            if len(locations) != 1:
                return RepresentationResult(
                    "PENDING",
                    original,
                    current,
                    status,
                    headers,
                    b"",
                    sha256_bytes(b""),
                    tuple(redirects),
                    request_count,
                    None,
                    0,
                    "REDIRECT_LOCATION",
                )
            next_url = urljoin(current, locations[0])
            validate_loopback_url(next_url)
            redirects.append(RedirectHop(status, current, locations[0]))
            current = next_url
            continue
        transfer_encodings = _header_values(headers, "Transfer-Encoding")
        content_lengths = _header_values(headers, "Content-Length")
        if transfer_encodings and content_lengths:
            failure = "AMBIGUOUS_FRAMING"
            entity = b""
            declared = None
        elif transfer_encodings:
            if tuple(value.lower() for value in transfer_encodings) != ("chunked",):
                failure = "UNSUPPORTED_TRANSFER_ENCODING"
                entity = b""
                declared = None
            else:
                try:
                    entity = _decode_chunked(wire_body)
                    failure = None
                except ValueError:
                    entity = b""
                    failure = "CHUNKED_FRAMING"
                declared = None
        else:
            entity = wire_body
            if len(content_lengths) > 1:
                failure = "DUPLICATE_CONTENT_LENGTH"
                declared = None
            elif content_lengths:
                try:
                    declared = int(content_lengths[0])
                except ValueError:
                    declared = None
                    failure = "INVALID_CONTENT_LENGTH"
                else:
                    failure = (
                        None if declared == len(entity) else "CONTENT_LENGTH_MISMATCH"
                    )
            else:
                declared = None
                failure = None
        content_encodings = _header_values(headers, "Content-Encoding")
        if len(content_encodings) > 1:
            failure = failure or "MULTIPLE_CONTENT_ENCODING"
        elif content_encodings and content_encodings[0].strip().lower() != "identity":
            failure = failure or "NON_IDENTITY_CONTENT_ENCODING"
        disposition = "ACCEPT" if failure is None else "PENDING"
        return RepresentationResult(
            disposition,
            original,
            current,
            status,
            headers,
            entity,
            sha256_bytes(entity),
            tuple(redirects),
            request_count,
            declared,
            len(entity),
            failure,
        )
    return RepresentationResult(
        "PENDING",
        original,
        current,
        None,
        (),
        b"",
        sha256_bytes(b""),
        tuple(redirects),
        request_count,
        None,
        0,
        "REDIRECT_LIMIT",
    )


def header_map(result: RepresentationResult) -> Mapping[str, str]:
    return {name.lower(): value for name, value in result.headers}
