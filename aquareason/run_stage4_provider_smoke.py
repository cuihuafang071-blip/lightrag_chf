"""Synthetic Stage 4 provider compatibility smoke; network requires --execute."""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
from typing import Any

from .evidence import canonical_json, sha256_canonical
from .stage4_protocol import (
    MAX_TOKENS,
    STAGE4_BASE_URL_CANDIDATE,
    STAGE4_DOCUMENTED_MODEL_VERSION,
    STAGE4_INFERENCE_MODE,
    STAGE4_MODEL_CANDIDATE,
    STAGE4_PROVIDER_CANDIDATE,
    STREAM,
    TEMPERATURE,
    THINKING,
    validate_stage4_candidate_binding,
)
from .stage4_provider import OpenAICompatibleProvider, ProviderFailure, ProviderResponse


SMOKE_VERSION = "stage4_provider_smoke_v1"
SMOKE_EXPECTED_STATUS = "AQUAREASON_PROVIDER_SMOKE_PASS"
SMOKE_PROVIDER_CALLS = 1
SMOKE_RETRY = 0
SMOKE_REGENERATION = 0
SMOKE_AUTO_REPAIR = 0

SMOKE_SYSTEM_MESSAGE = "Return exactly one JSON object and no markdown."
SMOKE_USER_CONTRACT = {
    "task": "Compute 2 + 2.",
    "output_contract": {
        "type": "object",
        "required": ["status", "value"],
        "additionalProperties": False,
        "properties": {
            "status": {"type": "string", "const": SMOKE_EXPECTED_STATUS},
            "value": {"type": "integer", "const": 4},
        },
    },
}


def build_smoke_request(model: str) -> dict[str, Any]:
    if model != STAGE4_MODEL_CANDIDATE:
        raise ValueError("STAGE4_PROVIDER_BINDING_MISMATCH")
    return {
        "model": model,
        "temperature": TEMPERATURE,
        "max_tokens": MAX_TOKENS,
        "stream": STREAM,
        "thinking": dict(THINKING),
        "messages": [
            {"role": "system", "content": SMOKE_SYSTEM_MESSAGE},
            {"role": "user", "content": canonical_json(SMOKE_USER_CONTRACT)},
        ],
    }


def _write_json(path: Path, value: dict[str, Any]) -> None:
    path.write_text(json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False) + "\n", encoding="utf-8")


def _reasoning_tokens(raw: dict[str, Any]) -> Any:
    usage = raw.get("usage")
    if not isinstance(usage, dict):
        return None
    details = usage.get("completion_tokens_details")
    if isinstance(details, dict) and "reasoning_tokens" in details:
        return details["reasoning_tokens"]
    return usage.get("reasoning_tokens")


def _response_contract(response: ProviderResponse) -> dict[str, Any]:
    raw = response.raw_provider_response
    result: dict[str, Any] = {
        "raw_response_valid_json": isinstance(raw, dict),
        "content_json_parse": False,
        "content_contract_pass": False,
        "response_model": None,
        "system_fingerprint": None,
        "finish_reason": None,
        "reasoning_content_present": False,
        "reasoning_tokens": None,
        "response_contract_pass": False,
    }
    if not isinstance(raw, dict):
        return result
    result["response_model"] = raw.get("model")
    result["system_fingerprint"] = raw.get("system_fingerprint")
    result["reasoning_tokens"] = _reasoning_tokens(raw)
    try:
        choice = raw["choices"][0]
        message = choice["message"]
        content = message["content"]
        if not isinstance(content, str):
            return result
        result["finish_reason"] = choice.get("finish_reason")
        reasoning_content = message.get("reasoning_content")
        result["reasoning_content_present"] = reasoning_content is not None and reasoning_content != ""
    except (KeyError, IndexError, TypeError):
        return result
    try:
        parsed = json.loads(content)
        result["content_json_parse"] = isinstance(parsed, dict)
    except (json.JSONDecodeError, TypeError):
        return result
    if not isinstance(parsed, dict):
        return result
    result["content_contract_pass"] = (
        set(parsed) == {"status", "value"}
        and parsed.get("status") == SMOKE_EXPECTED_STATUS
        and isinstance(parsed.get("value"), int)
        and not isinstance(parsed.get("value"), bool)
        and parsed.get("value") == 4
    )
    model_ok = isinstance(result["response_model"], str) and bool(result["response_model"].strip())
    fingerprint_ok = isinstance(result["system_fingerprint"], str) and bool(result["system_fingerprint"].strip())
    reasoning_tokens = result["reasoning_tokens"]
    reasoning_tokens_ok = reasoning_tokens is None or (
        isinstance(reasoning_tokens, (int, float)) and not isinstance(reasoning_tokens, bool) and reasoning_tokens == 0
    )
    result["response_contract_pass"] = bool(
        result["content_contract_pass"]
        and model_ok
        and fingerprint_ok
        and result["finish_reason"] == "stop"
        and not result["reasoning_content_present"]
        and reasoning_tokens_ok
    )
    return result


def _contains_secret(value: dict[str, Any], secrets: tuple[str, ...]) -> bool:
    serialized = canonical_json(value)
    return any(secret and secret in serialized for secret in secrets)


def run_provider_smoke(
    output_dir: str | Path,
    *,
    model: str,
    execute: bool = False,
    provider: Any | None = None,
    base_url: str | None = None,
) -> dict[str, Any]:
    resolved_base_url = base_url or os.environ.get("AQUAREASON_LLM_BASE_URL", "") or STAGE4_BASE_URL_CANDIDATE
    canonical_base_url = validate_stage4_candidate_binding(model, resolved_base_url)
    payload = build_smoke_request(model)
    request_artifact = {
        "smoke_version": SMOKE_VERSION,
        "provider": STAGE4_PROVIDER_CANDIDATE,
        "base_url": canonical_base_url,
        "endpoint": f"{canonical_base_url}/chat/completions",
        "requested_model": model,
        "documented_model_version": STAGE4_DOCUMENTED_MODEL_VERSION,
        "inference_mode": STAGE4_INFERENCE_MODE,
        "thinking": dict(THINKING),
        "temperature": TEMPERATURE,
        "max_tokens": MAX_TOKENS,
        "stream": STREAM,
        "payload_without_secret": payload,
        "request_hash": sha256_canonical(payload),
    }
    calls = 0
    http_success = False
    contract = {
        "raw_response_valid_json": False,
        "content_json_parse": False,
        "content_contract_pass": False,
        "response_model": None,
        "system_fingerprint": None,
        "finish_reason": None,
        "reasoning_content_present": False,
        "reasoning_tokens": None,
        "response_contract_pass": False,
    }
    response_artifact: dict[str, Any] = {
        "raw_provider_response": None,
        "raw_response_hash": None,
        "requested_at": None,
        "received_at": None,
    }
    smoke_status = "NOT_EXECUTED"
    if execute:
        if provider is None:
            provider = OpenAICompatibleProvider(base_url=canonical_base_url)
        calls = SMOKE_PROVIDER_CALLS
        try:
            response = provider.complete(payload)
            http_success = True
            contract = _response_contract(response)
            response_artifact = {
                "raw_provider_response": response.raw_provider_response,
                "raw_response_hash": response.response_hash,
                "requested_at": response.requested_at,
                "received_at": response.received_at,
            }
            if not contract["raw_response_valid_json"]:
                smoke_status = "BLOCKED_PROVIDER_RESPONSE_CONTRACT_MISMATCH"
            elif not contract["content_json_parse"]:
                smoke_status = "FAIL_CONTENT_JSON_PARSE"
            elif not contract["content_contract_pass"]:
                smoke_status = "FAIL_CONTENT_CONTRACT"
            elif not contract["response_contract_pass"]:
                smoke_status = "BLOCKED_PROVIDER_RESPONSE_CONTRACT_MISMATCH"
            else:
                smoke_status = "PASS"
        except ProviderFailure as exc:
            response_artifact = {"provider_error_type": type(exc).__name__}
            smoke_status = "FAIL_PROVIDER_REQUEST"
        except Exception as exc:  # injected providers must also remain one-call/fail-closed
            response_artifact = {"provider_error_type": type(exc).__name__}
            smoke_status = "FAIL_PROVIDER_REQUEST"

    summary = {
        "SMOKE_VERSION": SMOKE_VERSION,
        "PROVIDER": STAGE4_PROVIDER_CANDIDATE,
        "BASE_URL": canonical_base_url,
        "REQUESTED_MODEL": model,
        "RESPONSE_MODEL": contract["response_model"],
        "DOCUMENTED_MODEL_VERSION": STAGE4_DOCUMENTED_MODEL_VERSION,
        "SYSTEM_FINGERPRINT": contract["system_fingerprint"],
        "THINKING_MODE_REQUESTED": STAGE4_INFERENCE_MODE,
        "THINKING": dict(THINKING),
        "REASONING_CONTENT_PRESENT": contract["reasoning_content_present"],
        "REASONING_TOKENS": contract["reasoning_tokens"],
        "TEMPERATURE": TEMPERATURE,
        "MAX_TOKENS": MAX_TOKENS,
        "STREAM": STREAM,
        "HTTP_SUCCESS": http_success,
        "RAW_RESPONSE_VALID_JSON": contract["raw_response_valid_json"],
        "CONTENT_JSON_PARSE": contract["content_json_parse"],
        "CONTENT_CONTRACT_PASS": contract["content_contract_pass"],
        "FINISH_REASON": contract["finish_reason"],
        "PROVIDER_CALLS": calls,
        "RETRY": SMOKE_RETRY,
        "REGENERATION": SMOKE_REGENERATION,
        "AUTO_REPAIR": SMOKE_AUTO_REPAIR,
        "SECRET_RECORDED": False,
        "SMOKE_STATUS": smoke_status,
    }
    secrets = tuple(
        secret
        for secret in (
            os.environ.get("AQUAREASON_LLM_API_KEY", ""),
            getattr(provider, "api_key", "") if provider is not None else "",
        )
        if isinstance(secret, str) and secret
    )
    if _contains_secret(request_artifact, secrets) or _contains_secret(response_artifact, secrets) or _contains_secret(summary, secrets):
        response_artifact = {"persistence_blocked": "SECRET_DETECTED"}
        summary["SMOKE_STATUS"] = "FAIL_SECRET_DETECTED"

    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    _write_json(output_path / "smoke_request.json", request_artifact)
    _write_json(output_path / "smoke_response.json", response_artifact)
    _write_json(output_path / "smoke_summary.json", summary)
    return {"request": request_artifact, "response": response_artifact, "summary": summary}


def main() -> int:
    parser = argparse.ArgumentParser(description="Synthetic DeepSeek Stage 4 provider compatibility smoke")
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--model", required=True)
    parser.add_argument("--execute", action="store_true", help="Opt in to exactly one real provider request")
    args = parser.parse_args()
    result = run_provider_smoke(args.output_dir, model=args.model, execute=args.execute)
    print(json.dumps(result["summary"], indent=2, sort_keys=True, ensure_ascii=False))
    return 0 if result["summary"]["SMOKE_STATUS"] in {"NOT_EXECUTED", "PASS"} else 1


if __name__ == "__main__":
    raise SystemExit(main())
