"""Minimal OpenAI-compatible provider and deterministic no-network mocks."""

from __future__ import annotations

import json
import os
import urllib.error
import urllib.request
from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any, Iterable

from .evidence import sha256_canonical
from .stage4_protocol import STAGE4_PROVIDER_CANDIDATE, canonicalize_stage4_base_url


class ProviderFailure(RuntimeError):
    pass


@dataclass(frozen=True)
class ProviderResponse:
    raw_provider_response: dict[str, Any]
    content: str
    response_hash: str
    requested_at: str
    received_at: str


class OpenAICompatibleProvider:
    def __init__(self, *, base_url: str | None = None, api_key: str | None = None, timeout_seconds: float = 60.0) -> None:
        self.base_url = canonicalize_stage4_base_url(base_url or os.environ.get("AQUAREASON_LLM_BASE_URL", ""))
        self.api_key = api_key or os.environ.get("AQUAREASON_LLM_API_KEY", "")
        self.timeout_seconds = timeout_seconds
        self.call_count = 0
        if not self.base_url:
            raise ProviderFailure("AQUAREASON_LLM_BASE_URL is required")
        if not self.api_key:
            raise ProviderFailure("AQUAREASON_LLM_API_KEY is required")

    @property
    def public_identity(self) -> dict[str, Any]:
        return {"provider": STAGE4_PROVIDER_CANDIDATE, "base_url": self.base_url, "timeout_seconds": self.timeout_seconds}

    def complete(self, payload: dict[str, Any]) -> ProviderResponse:
        requested_at = datetime.now(timezone.utc).isoformat()
        body = json.dumps(payload, ensure_ascii=False, allow_nan=False).encode("utf-8")
        request = urllib.request.Request(
            f"{self.base_url}/chat/completions",
            data=body,
            headers={"Content-Type": "application/json", "Authorization": f"Bearer {self.api_key}"},
            method="POST",
        )
        self.call_count += 1
        try:
            with urllib.request.urlopen(request, timeout=self.timeout_seconds) as response:
                raw_bytes = response.read()
        except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError, OSError) as exc:
            raise ProviderFailure(f"PROVIDER_FAILURE: {type(exc).__name__}: {exc}") from exc
        received_at = datetime.now(timezone.utc).isoformat()
        try:
            raw = json.loads(raw_bytes.decode("utf-8"))
            content = raw["choices"][0]["message"]["content"]
            if not isinstance(content, str):
                raise TypeError("provider content is not text")
        except (json.JSONDecodeError, KeyError, IndexError, TypeError, UnicodeDecodeError) as exc:
            raise ProviderFailure(f"PROVIDER_FAILURE: malformed provider response: {exc}") from exc
        return ProviderResponse(raw, content, sha256_canonical(raw), requested_at, received_at)


class ScriptedMockProvider:
    """Return a fixed response/error sequence; never performs network I/O."""

    def __init__(self, scripted: Iterable[str | Exception]) -> None:
        self.scripted = list(scripted)
        self.call_count = 0
        self.requests: list[dict[str, Any]] = []

    @property
    def public_identity(self) -> dict[str, Any]:
        return {"provider": "DETERMINISTIC_MOCK", "base_url": "NOT_APPLICABLE"}

    def complete(self, payload: dict[str, Any]) -> ProviderResponse:
        self.requests.append(payload)
        if self.call_count >= len(self.scripted):
            raise ProviderFailure("PROVIDER_FAILURE: mock response sequence exhausted")
        item = self.scripted[self.call_count]
        self.call_count += 1
        if isinstance(item, Exception):
            raise ProviderFailure(f"PROVIDER_FAILURE: {item}") from item
        raw = {"choices": [{"message": {"content": item}}], "mock": True}
        timestamp = f"MOCK_ROUND_{self.call_count:04d}"
        return ProviderResponse(raw, item, sha256_canonical(raw), timestamp, timestamp)
