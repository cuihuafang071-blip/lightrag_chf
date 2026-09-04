"""Run the Stage 4 bounded B0/B2 harness; network access requires --execute."""

from __future__ import annotations

import argparse
import json
import os
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from .data import FWIDataset
from .evidence import canonical_json, sha256_canonical
from .stage4_cases import Stage4Case, Stage4CaseBuilder, summarize_case_coverage
from .stage4_evaluator import evaluate_response, paired_summary
from .stage4_protocol import (
    MAX_TOKENS,
    STAGE4_BASE_URL_CANDIDATE,
    STAGE4_DOCUMENTED_MODEL_VERSION,
    STAGE4_INFERENCE_MODE,
    STAGE4_MODEL_CANDIDATE,
    STAGE4_PROMPT_VERSION,
    STAGE4_PROVIDER_CANDIDATE,
    STREAM,
    TEMPERATURE,
    THINKING,
    ToolExecutionTrace,
    build_b0_request,
    build_b2_final_request,
    build_b2_selection_request,
    execute_tool_selection,
    invalid_trace,
    parse_strict_json,
    parse_tool_selection,
    prompt_template_hashes,
    validate_stage4_candidate_binding,
    validate_tool_schema_integrity,
)
from .stage4_provider import OpenAICompatibleProvider, ProviderFailure, ProviderResponse, ScriptedMockProvider


def _final_answer(case: Stage4Case) -> str:
    return canonical_json(
        {
            "case_id": case.public.case_id,
            "task_type": case.public.task_type,
            "analysis_status": case.hidden.expected_analysis_status,
            "result": case.hidden.expected_final_result,
            "answer": "Deterministic mock result for static protocol validation.",
        }
    )


def build_oracle_mock_provider(cases: tuple[Stage4Case, ...]) -> ScriptedMockProvider:
    scripted: list[str] = []
    for case in cases:
        scripted.append(_final_answer(case))
        scripted.append(
            canonical_json(
                {
                    "decision": "CALL_TOOL",
                    "tool_name": case.hidden.required_tool_name,
                    "arguments": case.hidden.expected_arguments,
                }
            )
        )
        scripted.append(_final_answer(case))
    return ScriptedMockProvider(scripted)


def _response_record(response: ProviderResponse) -> dict[str, Any]:
    return {
        "raw_provider_response": response.raw_provider_response,
        "raw_response_hash": response.response_hash,
        "content": response.content,
        "requested_at": response.requested_at,
        "received_at": response.received_at,
    }


def _request_record(payload: dict[str, Any]) -> dict[str, Any]:
    return {"payload_without_secret": payload, "request_hash": sha256_canonical(payload)}


def _base_record(case: Stage4Case, baseline: str, model: str, provider: Any) -> dict[str, Any]:
    not_applicable = "NOT_APPLICABLE"
    return {
        "run_id": None,
        "case_id": case.public.case_id,
        "task_type": case.public.task_type,
        "baseline": baseline,
        "model": model,
        "provider": provider.public_identity,
        "prompt_version": STAGE4_PROMPT_VERSION,
        "model_settings": {
            "inference_mode": STAGE4_INFERENCE_MODE,
            "thinking": dict(THINKING),
            "temperature": TEMPERATURE,
            "max_tokens": MAX_TOKENS,
            "stream": STREAM,
        },
        "requests": [],
        "provider_round_count": 0,
        "responses": [],
        "parsed_response": None,
        "tool_selection": not_applicable if baseline == "B0" else None,
        "tool_arguments": not_applicable if baseline == "B0" else None,
        "tool_result": not_applicable if baseline == "B0" else None,
        "observation_evidence_hash": not_applicable if baseline == "B0" else None,
        "evaluation": None,
        "provider_error": None,
    }


def _complete(provider: Any, payload: dict[str, Any], record: dict[str, Any]) -> ProviderResponse:
    record["requests"].append(_request_record(payload))
    record["provider_round_count"] += 1
    response = provider.complete(payload)
    record["responses"].append(_response_record(response))
    return response


def run_b0_case(case: Stage4Case, model: str, provider: Any) -> dict[str, Any]:
    record = _base_record(case, "B0", model, provider)
    parsed: dict[str, Any] | None = None
    failure: str | None = None
    try:
        response = _complete(provider, build_b0_request(case, model), record)
        try:
            parsed = parse_strict_json(response.content)
        except ValueError:
            failure = "PARSE_FAILURE"
    except ProviderFailure as exc:
        failure = "PROVIDER_FAILURE"
        record["provider_error"] = str(exc)
    record["parsed_response"] = parsed
    record["evaluation"] = evaluate_response(case, "B0", parsed, failure_type=failure).to_dict()
    return record


def run_b2_case(case: Stage4Case, window: Any, model: str, provider: Any) -> dict[str, Any]:
    record = _base_record(case, "B2", model, provider)
    parsed: dict[str, Any] | None = None
    failure: str | None = None
    trace: ToolExecutionTrace | None = None
    try:
        selection_response = _complete(provider, build_b2_selection_request(case, model), record)
        try:
            selection = parse_tool_selection(selection_response.content)
            trace = execute_tool_selection(case, window, selection)
            record["tool_selection"] = selection.decision if selection.decision == "NO_TOOL" else selection.tool_name
            record["tool_arguments"] = selection.arguments
            if trace.valid_tool_call and trace.tool_result is not None:
                record["tool_result"] = {
                    "tool_name": trace.tool_result.tool_name,
                    "tool_version": trace.tool_result.tool_version,
                    "tool_status": trace.tool_result.tool_status,
                    "tool_output": trace.tool_result.output,
                }
                record["observation_evidence_hash"] = trace.observation_evidence.evidence_hash if trace.observation_evidence else None
                final_response = _complete(provider, build_b2_final_request(case, model, trace.tool_result), record)
                try:
                    parsed = parse_strict_json(final_response.content)
                except ValueError:
                    failure = "PARSE_FAILURE"
            else:
                failure = trace.selection_status
        except ValueError as exc:
            status = str(exc) if str(exc) in {"PARSE_FAILURE", "INVALID_TOOL_CALL", "REDUNDANT_OR_INVALID_TOOL_CALL"} else "INVALID_TOOL_CALL"
            trace = invalid_trace(status)
            failure = status
    except ProviderFailure as exc:
        failure = "PROVIDER_FAILURE"
        record["provider_error"] = str(exc)
    record["parsed_response"] = parsed
    record["evaluation"] = evaluate_response(case, "B2", parsed, trace=trace, failure_type=failure).to_dict()
    return record


def _write_artifacts(output_dir: Path, run_manifest: dict[str, Any], case_manifest: dict[str, Any], records: list[dict[str, Any]], summary: dict[str, Any]) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "run_manifest.json").write_text(json.dumps(run_manifest, indent=2, sort_keys=True, ensure_ascii=False) + "\n", encoding="utf-8")
    (output_dir / "case_manifest.json").write_text(json.dumps(case_manifest, indent=2, sort_keys=True, ensure_ascii=False) + "\n", encoding="utf-8")
    (output_dir / "responses.jsonl").write_text("".join(canonical_json(record) + "\n" for record in records), encoding="utf-8")
    (output_dir / "comparison_summary.json").write_text(json.dumps(summary, indent=2, sort_keys=True, ensure_ascii=False) + "\n", encoding="utf-8")


def run_bounded(
    dataset_root: str | Path,
    output_dir: str | Path,
    *,
    model: str,
    execute: bool = False,
    provider: Any | None = None,
) -> dict[str, Any]:
    if not model.strip():
        raise ValueError("--model is required and has no default")
    if execute:
        validate_stage4_candidate_binding(model, os.environ.get("AQUAREASON_LLM_BASE_URL", ""))
    if not validate_tool_schema_integrity():
        raise RuntimeError("Stage 4 tool schemas do not match the frozen Stage 3 dispatch")
    dataset = FWIDataset.load(dataset_root)
    first = Stage4CaseBuilder(dataset).build(prompt_hashes=prompt_template_hashes())
    second = Stage4CaseBuilder(dataset).build(prompt_hashes=prompt_template_hashes())
    if canonical_json(first.case_manifest) != canonical_json(second.case_manifest):
        raise RuntimeError("Stage 4 case manifest is not deterministic")
    if provider is None:
        provider = OpenAICompatibleProvider() if execute else build_oracle_mock_provider(first.cases)
    if execute and isinstance(provider, ScriptedMockProvider):
        raise ValueError("--execute cannot use the static mock provider")
    if not execute and isinstance(provider, OpenAICompatibleProvider):
        raise ValueError("network provider requires explicit --execute")

    started_at = datetime.now(timezone.utc).isoformat() if execute else "STATIC_NO_API"
    run_id = f"s4run_{sha256_canonical({'case_set_hash': first.case_manifest['case_set_hash'], 'model': model, 'execute': execute, 'started_at': started_at})[:20]}"
    records: list[dict[str, Any]] = []
    provider_failed = False
    for case in first.cases:
        for record in (run_b0_case(case, model, provider),):
            record["run_id"] = run_id
            records.append(record)
            if record["evaluation"]["outcome"] == "PROVIDER_FAILURE":
                provider_failed = True
        if provider_failed:
            break
        b2_record = run_b2_case(case, first.windows[case.public.case_id], model, provider)
        b2_record["run_id"] = run_id
        records.append(b2_record)
        if b2_record["evaluation"]["outcome"] == "PROVIDER_FAILURE":
            provider_failed = True
            break

    summary = paired_summary(records)
    b0_calls = sum(record["provider_round_count"] for record in records if record["baseline"] == "B0")
    b2_selection_calls = sum(record["provider_round_count"] >= 1 for record in records if record["baseline"] == "B2")
    b2_final_calls = sum(record["provider_round_count"] == 2 for record in records if record["baseline"] == "B2")
    total_rounds = sum(record["provider_round_count"] for record in records)
    run_manifest = {
        "run_id": run_id,
        "mode": "BOUNDED_API_EXECUTION" if execute else "FULL_NO_API_STATIC_DRY_RUN",
        "run_valid": not provider_failed,
        "provider_failure": provider_failed,
        "provider": provider.public_identity,
        "model": model,
        "model_binding_explicit": True,
        "provider_candidate": STAGE4_PROVIDER_CANDIDATE,
        "base_url_candidate": STAGE4_BASE_URL_CANDIDATE,
        "model_candidate": STAGE4_MODEL_CANDIDATE,
        "documented_model_version": STAGE4_DOCUMENTED_MODEL_VERSION,
        "inference_mode": STAGE4_INFERENCE_MODE,
        "thinking": dict(THINKING),
        "temperature": TEMPERATURE,
        "max_tokens": MAX_TOKENS,
        "stream": STREAM,
        "model_retry": 0,
        "model_regeneration": 0,
        "auto_repair": 0,
        "execution_order": "TASK_THEN_HASH_ORDER_PAIRED_B0_THEN_B2",
        "case_set_hash": first.case_manifest["case_set_hash"],
        "case_count": len(first.cases),
        "records_written": len(records),
        "b0_provider_calls": b0_calls,
        "b2_tool_selection_calls": b2_selection_calls,
        "b2_final_calls": b2_final_calls,
        "total_provider_rounds": total_rounds,
        "api_calls": total_rounds if execute else 0,
        "llm_api_executed": execute,
        "started_at": started_at,
        "rights_scope": "LOCAL_INTERNAL_ONLY",
        "secret_fields_recorded": False,
        "case_set_determinism": True,
        "prompt_hash_determinism": True,
        "coverage": summarize_case_coverage(first),
    }
    _write_artifacts(Path(output_dir), run_manifest, first.case_manifest, records, summary)
    return {"run_manifest": run_manifest, "case_manifest": first.case_manifest, "comparison_summary": summary, "records": records}


def main() -> int:
    repo_root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description="AquaReason Stage 4 bounded B0/B2 runner")
    parser.add_argument("--dataset-root", type=Path, default=repo_root / "inputs/aquareason_stage2_fwi/Data-Campaign-Data")
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--model", required=True, help="Explicit provider model ID; no default is allowed")
    parser.add_argument("--execute", action="store_true", help="Opt in to real OpenAI-compatible provider requests")
    args = parser.parse_args()
    result = run_bounded(args.dataset_root, args.output_dir, model=args.model, execute=args.execute)
    print(json.dumps({"run_manifest": result["run_manifest"], "comparison_summary": result["comparison_summary"]}, indent=2, sort_keys=True, ensure_ascii=False))
    return 0 if result["run_manifest"]["run_valid"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
