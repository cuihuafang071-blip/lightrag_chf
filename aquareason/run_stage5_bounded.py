"""Run the Stage 5 B1/B2/B3 harness; network access requires --execute."""

from __future__ import annotations

import argparse
import json
import os
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from .data import FWIDataset
from .evidence import canonical_json, sha256_canonical
from .knowledge import TARGET_CONTEXT, applicability_diagnostic, load_knowledge_corpus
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
    ToolExecutionTrace,
    validate_stage4_candidate_binding,
)
from .stage4_provider import OpenAICompatibleProvider, ProviderFailure, ProviderResponse, ScriptedMockProvider
from .stage5_cases import Stage5Case, Stage5CaseBuilder, summarize_case_coverage
from .stage5_evaluator import comparison_summary, evaluate_response
from .stage5_protocol import (
    STAGE5_PROMPT_VERSION,
    build_b1_request,
    build_b2_final_request,
    build_b2_selection_request,
    build_b3_final_request,
    build_b3_selection_request,
    execute_tool_selection,
    invalid_trace,
    parse_strict_json,
    parse_tool_selection,
    prompt_template_hashes,
)
from .stage5_retrieval import (
    BM25_B,
    BM25_K1,
    RETRIEVAL_PROTOCOL_HASH,
    RETRIEVAL_TYPE,
    TOP_K,
    RetrievalResult,
    retrieval_diagnostic,
    retrieve,
)


def _selected_mock_claim(case: Stage5Case, retrieval: RetrievalResult) -> list[str]:
    if case.hidden.expected_knowledge_conclusion == "INSUFFICIENT_EVIDENCE":
        return []
    if case.hidden.expected_knowledge_conclusion == "SUPPORTED":
        allowed = set(case.hidden.acceptable_support_claim_ids)
    else:
        allowed = set(case.hidden.partial_support_claim_ids)
    return [claim_id for claim_id in retrieval.claim_ids if claim_id in allowed][:1]


def _final_answer(case: Stage5Case, baseline: str, retrieval: RetrievalResult) -> str:
    used = [] if baseline == "B2" else _selected_mock_claim(case, retrieval)
    return canonical_json(
        {
            "case_id": case.public.stage5_case_id,
            "task_type": case.public.task_type,
            "analysis_status": case.hidden.expected_analysis_status,
            "result": case.hidden.expected_temporal_result,
            "knowledge_assessment": {
                "conclusion": case.hidden.expected_knowledge_conclusion,
                "used_claim_ids": used,
            },
            "answer": "Deterministic mock output for static protocol validation only.",
        }
    )


def build_oracle_mock_provider(
    cases: tuple[Stage5Case, ...],
    retrievals: dict[str, RetrievalResult],
) -> ScriptedMockProvider:
    scripted: list[str] = []
    for case in cases:
        retrieval = retrievals[case.public.stage5_case_id]
        selection = canonical_json(
            {
                "decision": "CALL_TOOL",
                "tool_name": case.source_case.hidden.required_tool_name,
                "arguments": case.source_case.hidden.expected_arguments,
            }
        )
        scripted.extend(
            (
                _final_answer(case, "B1", retrieval),
                selection,
                _final_answer(case, "B2", retrieval),
                selection,
                _final_answer(case, "B3", retrieval),
            )
        )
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


def _base_record(case: Stage5Case, baseline: str, model: str, provider: Any, retrieval: RetrievalResult) -> dict[str, Any]:
    return {
        "run_id": None,
        "case_id": case.public.stage5_case_id,
        "source_stage4_case_id": case.public.source_stage4_case_id,
        "task_type": case.public.task_type,
        "variable": case.public.variable,
        "baseline": baseline,
        "model": model,
        "provider": provider.public_identity,
        "prompt_version": STAGE5_PROMPT_VERSION,
        "model_settings": {
            "inference_mode": STAGE4_INFERENCE_MODE,
            "thinking": dict(THINKING),
            "temperature": TEMPERATURE,
            "max_tokens": MAX_TOKENS,
            "stream": STREAM,
        },
        "retrieval_available": baseline in {"B1", "B3"},
        "retrieval_query_hash": retrieval.query_hash if baseline in {"B1", "B3"} else None,
        "retrieved_claim_ids": list(retrieval.claim_ids) if baseline in {"B1", "B3"} else [],
        "retrieved_package_hash": retrieval.package_hash if baseline in {"B1", "B3"} else None,
        "requests": [],
        "provider_round_count": 0,
        "responses": [],
        "parsed_response": None,
        "tool_selection": "NOT_APPLICABLE" if baseline == "B1" else None,
        "tool_arguments": "NOT_APPLICABLE" if baseline == "B1" else None,
        "tool_result": "NOT_APPLICABLE" if baseline == "B1" else None,
        "observation_evidence_hash": "NOT_APPLICABLE" if baseline == "B1" else None,
        "evaluation": None,
        "provider_error": None,
    }


def _complete(provider: Any, payload: dict[str, Any], record: dict[str, Any]) -> ProviderResponse:
    record["requests"].append(_request_record(payload))
    record["provider_round_count"] += 1
    response = provider.complete(payload)
    record["responses"].append(_response_record(response))
    return response


def run_b1_case(
    case: Stage5Case,
    model: str,
    provider: Any,
    corpus: Any,
    retrieval: RetrievalResult,
) -> dict[str, Any]:
    record = _base_record(case, "B1", model, provider, retrieval)
    parsed: dict[str, Any] | None = None
    failure: str | None = None
    try:
        response = _complete(provider, build_b1_request(case, model, retrieval), record)
        try:
            parsed = parse_strict_json(response.content)
        except ValueError:
            failure = "PARSE_FAILURE"
    except ProviderFailure as exc:
        failure = "PROVIDER_FAILURE"
        record["provider_error"] = str(exc)
    record["parsed_response"] = parsed
    record["evaluation"] = evaluate_response(
        case, "B1", parsed, corpus, retrieval, failure_type=failure
    ).to_dict()
    return record


def run_tool_case(
    case: Stage5Case,
    window: Any,
    baseline: str,
    model: str,
    provider: Any,
    corpus: Any,
    retrieval: RetrievalResult,
) -> dict[str, Any]:
    if baseline not in {"B2", "B3"}:
        raise ValueError(baseline)
    record = _base_record(case, baseline, model, provider, retrieval)
    parsed: dict[str, Any] | None = None
    failure: str | None = None
    trace: ToolExecutionTrace | None = None
    try:
        selection_payload = (
            build_b2_selection_request(case, model)
            if baseline == "B2"
            else build_b3_selection_request(case, model)
        )
        selection_response = _complete(provider, selection_payload, record)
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
                final_payload = (
                    build_b2_final_request(case, model, trace.tool_result)
                    if baseline == "B2"
                    else build_b3_final_request(case, model, trace.tool_result, retrieval)
                )
                final_response = _complete(provider, final_payload, record)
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
    record["evaluation"] = evaluate_response(
        case,
        baseline,
        parsed,
        corpus,
        retrieval if baseline == "B3" else None,
        trace=trace,
        failure_type=failure,
    ).to_dict()
    return record


def _write_artifacts(
    output_dir: Path,
    run_manifest: dict[str, Any],
    case_manifest: dict[str, Any],
    records: list[dict[str, Any]],
    summary: dict[str, Any],
) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "run_manifest.json").write_text(json.dumps(run_manifest, indent=2, sort_keys=True, ensure_ascii=False) + "\n", encoding="utf-8")
    (output_dir / "case_manifest.json").write_text(json.dumps(case_manifest, indent=2, sort_keys=True, ensure_ascii=False) + "\n", encoding="utf-8")
    (output_dir / "responses.jsonl").write_text("".join(canonical_json(record) + "\n" for record in records), encoding="utf-8")
    (output_dir / "comparison_summary.json").write_text(json.dumps(summary, indent=2, sort_keys=True, ensure_ascii=False) + "\n", encoding="utf-8")


def run_bounded(
    dataset_root: str | Path,
    output_dir: str | Path,
    *,
    model: str = STAGE4_MODEL_CANDIDATE,
    execute: bool = False,
    provider: Any | None = None,
) -> dict[str, Any]:
    if not model.strip():
        raise ValueError("--model is required")
    if execute:
        validate_stage4_candidate_binding(model, os.environ.get("AQUAREASON_LLM_BASE_URL", ""))
    dataset = FWIDataset.load(dataset_root)
    corpus = load_knowledge_corpus()
    first = Stage5CaseBuilder(dataset, corpus).build(prompt_hashes=prompt_template_hashes())
    second = Stage5CaseBuilder(dataset, corpus).build(prompt_hashes=prompt_template_hashes())
    if canonical_json(first.case_manifest) != canonical_json(second.case_manifest):
        raise RuntimeError("Stage 5 case manifest is not deterministic")
    retrievals = {case.public.stage5_case_id: retrieve(corpus, case.public) for case in first.cases}
    second_retrievals = {case.public.stage5_case_id: retrieve(corpus, case.public) for case in second.cases}
    if canonical_json({key: value.to_dict() for key, value in retrievals.items()}) != canonical_json({key: value.to_dict() for key, value in second_retrievals.items()}):
        raise RuntimeError("Stage 5 retrieval is not deterministic")
    if provider is None:
        provider = OpenAICompatibleProvider() if execute else build_oracle_mock_provider(first.cases, retrievals)
    if execute and isinstance(provider, ScriptedMockProvider):
        raise ValueError("--execute cannot use the static mock provider")
    if not execute and isinstance(provider, OpenAICompatibleProvider):
        raise ValueError("network provider requires explicit --execute")

    started_at = datetime.now(timezone.utc).isoformat() if execute else "STATIC_NO_API"
    run_id = f"s5run_{sha256_canonical({'case_set_hash': first.case_manifest['case_set_hash'], 'model': model, 'execute': execute, 'started_at': started_at})[:20]}"
    records: list[dict[str, Any]] = []
    provider_failed = False
    for case in first.cases:
        retrieval = retrievals[case.public.stage5_case_id]
        b1_record = run_b1_case(case, model, provider, corpus, retrieval)
        b1_record["run_id"] = run_id
        records.append(b1_record)
        if b1_record["evaluation"]["outcome"] == "PROVIDER_FAILURE":
            provider_failed = True
            break

        b2_record = run_tool_case(
            case,
            first.windows[case.public.stage5_case_id],
            "B2",
            model,
            provider,
            corpus,
            retrieval,
        )
        b2_record["run_id"] = run_id
        records.append(b2_record)
        if b2_record["evaluation"]["outcome"] == "PROVIDER_FAILURE":
            provider_failed = True
            break

        b3_record = run_tool_case(
            case,
            first.windows[case.public.stage5_case_id],
            "B3",
            model,
            provider,
            corpus,
            retrieval,
        )
        b3_record["run_id"] = run_id
        records.append(b3_record)
        if b3_record["evaluation"]["outcome"] == "PROVIDER_FAILURE":
            provider_failed = True
            break

    summary = comparison_summary(records)
    summary["applicability_diagnostic"] = applicability_diagnostic(corpus, TARGET_CONTEXT)
    summary["retrieval_diagnostic"] = retrieval_diagnostic(first.cases, retrievals)
    summary["coverage"] = summarize_case_coverage(first.cases)
    summary["b1_b3_retrieval_identity"] = all(
        next(record for record in records if record["case_id"] == case.public.stage5_case_id and record["baseline"] == "B1")["retrieved_claim_ids"]
        == next(record for record in records if record["case_id"] == case.public.stage5_case_id and record["baseline"] == "B3")["retrieved_claim_ids"]
        for case in first.cases
    ) if not provider_failed else False
    b2_selection_hashes = {
        record["case_id"]: record["requests"][0]["request_hash"]
        for record in records if record["baseline"] == "B2" and record["requests"]
    }
    b3_selection_hashes = {
        record["case_id"]: record["requests"][0]["request_hash"]
        for record in records if record["baseline"] == "B3" and record["requests"]
    }
    summary["b2_b3_tool_selection_request_identity"] = b2_selection_hashes == b3_selection_hashes

    total_rounds = sum(record["provider_round_count"] for record in records)
    run_manifest = {
        "run_id": run_id,
        "mode": "BOUNDED_API_EXECUTION" if execute else "FULL_NO_API_STATIC_DRY_RUN",
        "run_valid": not provider_failed,
        "provider_failure": provider_failed,
        "provider": provider.public_identity,
        "provider_candidate": STAGE4_PROVIDER_CANDIDATE,
        "base_url_candidate": STAGE4_BASE_URL_CANDIDATE,
        "model": model,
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
        "experiment_run": 1 if execute else 0,
        "case_set_hash": first.case_manifest["case_set_hash"],
        "case_count": len(first.cases),
        "records_written": len(records),
        "b1_provider_rounds": sum(record["provider_round_count"] for record in records if record["baseline"] == "B1"),
        "b2_provider_rounds": sum(record["provider_round_count"] for record in records if record["baseline"] == "B2"),
        "b3_provider_rounds": sum(record["provider_round_count"] for record in records if record["baseline"] == "B3"),
        "total_mock_provider_rounds": total_rounds if not execute else 0,
        "total_provider_rounds": total_rounds,
        "api_calls": total_rounds if execute else 0,
        "llm_api_executed": execute,
        "started_at": started_at,
        "corpus_version": corpus.corpus_version,
        "corpus_hash": corpus.corpus_hash,
        "retrieval_type": RETRIEVAL_TYPE,
        "retrieval_protocol_hash": RETRIEVAL_PROTOCOL_HASH,
        "top_k": TOP_K,
        "bm25_k1": BM25_K1,
        "bm25_b": BM25_B,
        "b1_b3_retrieval_identity": summary["b1_b3_retrieval_identity"],
        "b2_b3_tool_identity": summary["b2_b3_tool_selection_request_identity"],
        "case_set_determinism": True,
        "retrieval_determinism": True,
        "stage4_performance_used_for_selection": False,
        "rights_scope": "LOCAL_INTERNAL_ONLY",
        "knowledge_corpus_public_release": "DEFERRED_RIGHTS_DEPENDENT",
        "secret_fields_recorded": False,
    }
    _write_artifacts(Path(output_dir), run_manifest, first.case_manifest, records, summary)
    return {
        "run_manifest": run_manifest,
        "case_manifest": first.case_manifest,
        "comparison_summary": summary,
        "records": records,
    }


def main() -> int:
    repo_root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description="AquaReason Stage 5 bounded B1/B2/B3 runner")
    parser.add_argument("--dataset-root", type=Path, default=repo_root / "inputs/aquareason_stage2_fwi/Data-Campaign-Data")
    parser.add_argument("--output-dir", type=Path, default=repo_root / "inputs/aquareason_stage5_runtime/static-preparation-v1")
    parser.add_argument("--model", default=STAGE4_MODEL_CANDIDATE)
    parser.add_argument("--execute", action="store_true", help="Explicit opt-in to the frozen real provider binding")
    args = parser.parse_args()
    result = run_bounded(args.dataset_root, args.output_dir, model=args.model, execute=args.execute)
    print(json.dumps({"run_manifest": result["run_manifest"], "comparison_summary": result["comparison_summary"]}, indent=2, sort_keys=True, ensure_ascii=False))
    return 0 if result["run_manifest"]["run_valid"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
