"""Raw loopback-only HTTP/1.1 fixture server with no import-time socket."""

from __future__ import annotations

import base64
import socketserver
import threading
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any
from urllib.parse import parse_qs, urlsplit

from preflight_contracts import (
    assert_loopback_host,
    reject_real_world_tokens,
    validate_synthetic_root,
)

MODULE_ID = "DMSV_C2B_P0_LOOPBACK_HTTP_FIXTURE_SERVER@v2"
SCHEMA_VERSION = "C2B_P0_LOOPBACK_HTTP_SERVER_v2"


@dataclass
class FixtureState:
    catalog: dict[str, Any]
    requests: list[dict[str, Any]] = field(default_factory=list)
    per_path_count: dict[str, int] = field(default_factory=dict)
    lock: threading.Lock = field(default_factory=threading.Lock)


def _status_line(code: int) -> bytes:
    labels = {200: "OK", 302: "Found", 404: "Not Found"}
    return f"HTTP/1.1 {code} {labels[code]}\r\n".encode("ascii")


def _body_for(case: dict[str, Any], shared: dict[str, Any], count: int) -> bytes:
    if "body_base64_ref" in case:
        return base64.b64decode(shared[case["body_base64_ref"]], validate=True)
    if "sequence_utf8" in case:
        values = case["sequence_utf8"]
        return values[min(count, len(values) - 1)].encode("utf-8")
    if "body_utf8" in case:
        return case["body_utf8"].encode("utf-8")
    if "payload_ref" in case:
        return shared[case["payload_ref"]].encode("utf-8")
    return b""


def _render_response(
    case_id: str,
    case: dict[str, Any],
    shared: dict[str, Any],
    count: int,
    request_headers: dict[str, str],
    query: dict[str, list[str]],
) -> bytes:
    if case_id == "HTTP-08":
        stage = query.get("stage", ["start"])[0]
        if stage == "start":
            return _status_line(302) + b"Location: /http/08-start?stage=middle\r\nContent-Length: 0\r\n\r\n"
        if stage == "middle":
            return _status_line(302) + b"Location: /http/08-start?stage=final\r\nContent-Length: 0\r\n\r\n"
    body = _body_for(case, shared, count)
    headers = {str(k): str(v) for k, v in case.get("headers", {}).items()}
    if case.get("request_echo"):
        body = request_headers.get("accept-encoding", "").encode("ascii", "strict")
    if case.get("vary_on_cookie") and "cookie" in request_headers:
        body = b"COOKIE_RETURNED_UNEXPECTEDLY"
    if case.get("transfer") == "chunked":
        chunks = case["chunks_utf8"]
        framed = bytearray()
        for item in chunks:
            encoded = item.encode("utf-8")
            framed.extend(f"{len(encoded):X};p0=1\r\n".encode("ascii"))
            framed.extend(encoded + b"\r\n")
        framed.extend(b"0\r\nX-P0-Trailer: synthetic\r\n\r\n")
        headers["Transfer-Encoding"] = "chunked"
        entity = bytes(framed)
    else:
        entity = body
        declared = len(body)
        if case_id == "HTTP-10":
            variant = query.get("variant", [""])[0]
            deltas = {
                str(item["name"]): int(item["declared_delta"])
                for item in case["variants"]
            }
            if variant not in deltas:
                raise ValueError("HTTP-10 requires a frozen mismatch variant")
            declared += deltas[variant]
        headers["Content-Length"] = str(max(0, declared))
    headers.setdefault("Content-Type", "text/plain; charset=utf-8")
    header_bytes = b"".join(
        f"{name}: {value}\r\n".encode("ascii", "strict")
        for name, value in headers.items()
    )
    return _status_line(200) + header_bytes + b"Connection: close\r\n\r\n" + entity


class _RawFixtureHandler(socketserver.BaseRequestHandler):
    def handle(self) -> None:
        raw = bytearray()
        while b"\r\n\r\n" not in raw and len(raw) <= 65536:
            part = self.request.recv(4096)
            if not part:
                break
            raw.extend(part)
        head = bytes(raw).split(b"\r\n\r\n", 1)[0]
        lines = head.split(b"\r\n")
        if not lines:
            return
        method, target, _version = lines[0].decode("ascii", "strict").split(" ", 2)
        headers: dict[str, str] = {}
        for line in lines[1:]:
            name, value = line.split(b":", 1)
            headers[name.decode("ascii").strip().lower()] = value.decode("ascii").strip()
        parsed = urlsplit(target)
        path = parsed.path
        case_id = self.server.route_map.get(path)  # type: ignore[attr-defined]
        if method != "GET" or case_id is None:
            self.request.sendall(_status_line(404) + b"Content-Length: 0\r\nConnection: close\r\n\r\n")
            return
        state: FixtureState = self.server.fixture_state  # type: ignore[attr-defined]
        with state.lock:
            count = state.per_path_count.get(path, 0)
            state.per_path_count[path] = count + 1
            state.requests.append(
                {
                    "method": method,
                    "target": target,
                    "headers": headers,
                    "peer": self.client_address[0],
                }
            )
        case = state.catalog["cases"][case_id]
        payload = _render_response(
            case_id,
            case,
            state.catalog["shared_payloads"],
            count,
            headers,
            parse_qs(parsed.query),
        )
        self.request.sendall(payload)


class LoopbackFixtureServer(socketserver.ThreadingTCPServer):
    allow_reuse_address = False
    daemon_threads = False


def build_server(
    synthetic_root: str | Path,
    host: str,
    port: int,
    catalog: dict[str, Any],
) -> tuple[LoopbackFixtureServer, FixtureState]:
    validate_synthetic_root(synthetic_root)
    assert_loopback_host(host)
    reject_real_world_tokens(str(catalog))
    state = FixtureState(catalog)
    route_map = {
        case["path"]: case_id
        for case_id, case in catalog["cases"].items()
        if case.get("kind") in {"http", "transient"} and "path" in case
    }
    server = LoopbackFixtureServer((host, port), _RawFixtureHandler, bind_and_activate=False)
    server.fixture_state = state  # type: ignore[attr-defined]
    server.route_map = route_map  # type: ignore[attr-defined]
    return server, state
