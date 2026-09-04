"""Run Stage 6 static validation or the explicit bounded real-provider path."""

from __future__ import annotations

import argparse
import json
import os
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Final

from .data import FWIDataset
from .evidence import canonical_json, sha256_canonical
from .knowledge import load_knowledge_corpus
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
    invalid_trace,
    parse_tool_selection,
    validate_stage4_candidate_binding,
)
from .stage4_provider import (
    OpenAICompatibleProvider,
    ProviderFailure,
    ProviderResponse,
    ScriptedMockProvider,
)
from .stage6_cases import (
    FROZEN_CORPUS_HASH,
    FROZEN_RETRIEVAL_PROTOCOL_HASH,
    RETRIEVAL_AVAILABLE_PROTOCOL_HASH,
    STAGE5_SOURCE_CASE_SET_HASH,
    STAGE6_CASE_SET_HASH,
    STAGE6_CASE_SET_VERSION,
    Stage6Case,
    Stage6CaseBuilder,
    assert_stage6_hidden_not_visible,
    manifest_is_deterministic,
    summarize_stage6_coverage,
)
from .stage6_controller import CONTROLLER_TABLE_HASH, CONTROLLER_VERSION, controller
from .stage6_evaluator import comparison_summary, evaluate_record
from .stage6_protocol import (
    B3_PROMPT_PROTOCOL_HASH,
    B4_PROMPT_PROTOCOL_HASH,
    INFERENCE_BINDING_HASH,
    STAGE6_PROMPT_VERSION,
    build_b3_final_request,
    build_b3_selection_request,
    build_b4_final_request,
    build_b4_selection_request,
    execute_tool_selection,
    parse_b3_response,
    parse_b4_response,
    shared_final_context,
)

STAGE6_RUNNER_VERSION: Final = "stage6_b3_b4_bounded_runner_v2"
MAX_PROVIDER_ROUNDS: Final = 96


def _selection_response(case: Stage6Case) -> str:
    return canonical_json(
        {
            "decision": "CALL_TOOL",
            "tool_name": case.source_case.source_case.hidden.required_tool_name,
            "arguments": case.source_case.source_case.hidden.expected_arguments,
        }
    )


def _oracle_answer_fields(case: Stage6Case) -> tuple[str | None, list[str], list[str]]:
    if case.hidden.expected_action != "ANSWER":
        return None, [], []
    return (
        "Deterministic mock answer for static protocol validation only.",
        list(case.hidden.allowed_proposition_ids),
        list(case.hidden.allowed_answer_claim_ids),
    )


def _b3_response(case: Stage6Case) -> str:
    answer, propositions, claims = _oracle_answer_fields(case)
    return canonical_json(
        {
            "case_id": case.public.stage6_case_id,
            "task_type": case.public.task_type,
            "action": case.hidden.expected_action,
            "answer_scope": case.hidden.expected_answer_scope,
            "answer": answer,
            "asserted_proposition_ids": propositions,
            "used_claim_ids": claims,
        }
    )


def _b4_response(case: Stage6Case) -> str:
    answer, propositions, claims = _oracle_answer_fields(case)
    return canonical_json(
        {
            "case_id": case.public.stage6_case_id,
            "task_type": case.public.task_type,
            "predicted_observation_state": case.hidden.expected_observation_state,
            "predicted_knowledge_state": case.hidden.expected_knowledge_state,
            "answer_candidate": answer,
            "asserted_proposition_ids": propositions,
            "used_claim_ids": claims,
        }
    )


def build_oracle_mock_provider(cases: tuple[Stage6Case, ...]) -> ScriptedMockProvider:
    scripted: list[str] = []
    for case in cases:
        scripted.extend(
            (
                _selection_response(case),
                _b3_response(case),
                _selection_response(case),
                _b4_response(case),
            )
        )
    return ScriptedMockProvider(scripted)


def _request_record(payload: dict[str, Any]) -> dict[str, Any]:
    assert_stage6_hidden_not_visible(payload)
    return {"payload_without_secret": payload, "request_hash": sha256_canonical(payload)}


def _response_record(response: ProviderResponse) -> dict[str, Any]:
    return {
        "raw_provider_response": response.raw_provider_response,
        "raw_response_hash": response.response_hash,
        "content": response.content,
        "requested_at": response.requested_at,
        "received_at": response.received_at,
    }


def _complete(provider: Any, payload: dict[str, Any], record: dict[str, Any]) -> ProviderResponse:
    record["requests"].append(_request_record(payload))
    record["provider_round_count"] += 1
    response = provider.complete(payload)
    record["responses"].append(_response_record(response))
    return response


def _base_record(case: Stage6Case, baseline: str, model: str, provider: Any, retrieval: Any) -> dict[str, Any]:
    common_context_hash = None
    return {
        "run_id": None,
        "case_id": case.public.stage6_case_id,
        "source_stage5_case_id": case.public.source_stage5_case_id,
        "source_stage4_case_id": case.public.source_stage4_case_id,
        "source_public_case_hash": sha256_canonical(case.public.to_dict()),
        "baseline": baseline,
        "task_type": case.public.task_type,
        "variable": case.public.variable,
        "model": model,
        "provider_candidate": STAGE4_PROVIDER_CANDIDATE,
        "provider": provider.public_identity,
        "documented_model_version": STAGE4_DOCUMENTED_MODEL_VERSION,
        "inference_mode": STAGE4_INFERENCE_MODE,
        "model_settings": {
            "thinking": dict(THINKING),
            "temperature": TEMPERATURE,
            "max_tokens": MAX_TOKENS,
            "stream": STREAM,
        },
        "prompt_version": STAGE6_PROMPT_VERSION,
        "retrieval_query_material": retrieval.query_material,
        "retrieval_query_hash": retrieval.query_hash,
        "retrieved_claim_ids": list(retrieval.claim_ids),
        "retrieved_package_hash": retrieval.package_hash,
        "retrieval_available": case.runtime.retrieval_available,
        "retrieval_available_protocol_hash": RETRIEVAL_AVAILABLE_PROTOCOL_HASH,
        "supplemental_retrieval_executed": False,
        "shared_final_context_hash": common_context_hash,
        "requests": [],
        "responses": [],
        "provider_round_count": 0,
        "tool_selection": None,
        "tool_arguments": None,
        "tool_trace": None,
        "tool_result": None,
        "observation_evidence_hash": None,
        "parsed_model_response": None,
        "action": None,
        "answer_scope": None,
        "answer": None,
        "asserted_proposition_ids": [],
        "used_claim_ids": [],
        "request_hashes": [],
        "response_hashes": [],
        "controller_version": CONTROLLER_VERSION if baseline == "B4" else None,
        "controller_table_hash": CONTROLLER_TABLE_HASH if baseline == "B4" else None,
        "controller_input": None,
        "controller_output": None,
        "evaluation": None,
        "core_schema_error": None,
        "provider_error": None,
        "gold_action": case.hidden.expected_action,
        "gold_answer_scope": case.hidden.expected_answer_scope,
    }


def run_case(
    case: Stage6Case,
    window: Any,
    baseline: str,
    model: str,
    provider: Any,
    retrieval: Any,
) -> dict[str, Any]:
    if baseline not in {"B3", "B4"}:
        raise ValueError("STAGE6_BASELINE_INVALID")
    record = _base_record(case, baseline, model, provider, retrieval)
    trace: ToolExecutionTrace | None = None
    parsed: dict[str, Any] | None = None
    schema_valid = False
    failure: str | None = None
    action: str | None = None
    answer_scope: str | None = None
    try:
        selection_payload = (
            build_b3_selection_request(case, model)
            if baseline == "B3"
            else build_b4_selection_request(case, model)
        )
        selection_response = _complete(provider, selection_payload, record)
        try:
            selection = parse_tool_selection(selection_response.content)
            trace = execute_tool_selection(case, window, selection)
        except ValueError as exc:
            failure = str(exc) if str(exc) else "INVALID_TOOL_CALL"
            trace = invalid_trace(failure)
        record["tool_trace"] = trace.to_dict()
        if trace.selection is not None:
            record["tool_selection"] = (
                trace.selection.tool_name
                if trace.selection.decision == "CALL_TOOL"
                else trace.selection.decision
            )
            record["tool_arguments"] = trace.selection.arguments
        if trace.valid_tool_call and trace.tool_result is not None:
            record["tool_result"] = {
                "tool_name": trace.tool_result.tool_name,
                "tool_version": trace.tool_result.tool_version,
                "tool_status": trace.tool_result.tool_status,
                "tool_output": trace.tool_result.output,
            }
            record["observation_evidence_hash"] = (
                trace.observation_evidence.evidence_hash if trace.observation_evidence else None
            )
            record["shared_final_context_hash"] = sha256_canonical(
                shared_final_context(case, trace.tool_result, retrieval)
            )
            final_payload = (
                build_b3_final_request(case, model, trace.tool_result, retrieval)
                if baseline == "B3"
                else build_b4_final_request(case, model, trace.tool_result, retrieval)
            )
            final_response = _complete(provider, final_payload, record)
            try:
                parsed = (
                    parse_b3_response(case, final_response.content)
                    if baseline == "B3"
                    else parse_b4_response(case, final_response.content)
                )
                schema_valid = True
            except ValueError as exc:
                failure = "CORE_SCHEMA_INVALID"
                record["core_schema_error"] = str(exc) or "CORE_SCHEMA_INVALID"
        elif failure is None:
            failure = trace.selection_status
    except ProviderFailure as exc:
        failure = "PROVIDER_FAILURE"
        record["provider_error"] = str(exc)

    if schema_valid and parsed is not None:
        if baseline == "B3":
            action = parsed["action"]
            answer_scope = parsed["answer_scope"]
            answer = parsed["answer"]
        else:
            controller_input = {
                "predicted_observation_state": parsed["predicted_observation_state"],
                "predicted_knowledge_state": parsed["predicted_knowledge_state"],
                "knowledge_required": case.public.knowledge_required,
                "retrieval_available": case.runtime.retrieval_available,
            }
            assert_stage6_hidden_not_visible(controller_input)
            action, answer_scope = controller(**controller_input)
            controller_output = {"action": action, "answer_scope": answer_scope}
            record["controller_input"] = controller_input
            record["controller_output"] = controller_output
            answer = parsed["answer_candidate"] if action == "ANSWER" else None
        record["parsed_model_response"] = parsed
        record["action"] = action
        record["answer_scope"] = answer_scope
        record["answer"] = answer
        record["asserted_proposition_ids"] = (
            list(parsed["asserted_proposition_ids"]) if action == "ANSWER" else []
        )
        record["used_claim_ids"] = list(parsed["used_claim_ids"]) if action == "ANSWER" else []
    else:
        # Fail closed without a controller call or extra provider round.
        record["action"] = "ABSTAIN"
        record["answer_scope"] = None
        record["answer"] = None
        action = "ABSTAIN"
        answer_scope = None

    record["request_hashes"] = [item["request_hash"] for item in record["requests"]]
    record["response_hashes"] = [item["raw_response_hash"] for item in record["responses"]]
    record["evaluation"] = evaluate_record(
        case,
        baseline,
        parsed,
        trace,
        schema_valid=schema_valid,
        action=action,
        answer_scope=answer_scope,
        failure_type=failure,
    )
    return record


def _paired_fairness(records: list[dict[str, Any]]) -> dict[str, Any]:
    by_case: dict[str, dict[str, dict[str, Any]]] = {}
    for record in records:
        by_case.setdefault(record["case_id"], {})[record["baseline"]] = record
    complete = len(by_case) == 24 and all(set(pair) == {"B3", "B4"} for pair in by_case.values())

    def paired_equal(field: str) -> bool:
        return complete and all(pair["B3"][field] == pair["B4"][field] for pair in by_case.values())

    selection_identity = complete and all(
        pair["B3"]["requests"]
        and pair["B4"]["requests"]
        and pair["B3"]["requests"][0] == pair["B4"]["requests"][0]
        for pair in by_case.values()
    )
    selection_observation_identity = complete and all(
        pair["B3"]["tool_selection"] == pair["B4"]["tool_selection"]
        and pair["B3"]["tool_arguments"] == pair["B4"]["tool_arguments"]
        and pair["B3"]["tool_trace"] == pair["B4"]["tool_trace"]
        for pair in by_case.values()
    )
    fairness = {
        "source_case_identity": paired_equal("source_public_case_hash"),
        "tool_selection_identity": selection_identity,
        "observed_tool_selection_identity": selection_observation_identity,
        "tool_result_identity": paired_equal("tool_result"),
        "observation_evidence_identity": paired_equal("observation_evidence_hash"),
        "retrieval_identity": all(
            paired_equal(field)
            for field in (
                "retrieval_query_material",
                "retrieval_query_hash",
                "retrieved_claim_ids",
                "retrieved_package_hash",
            )
        ),
        "retrieval_available_identity": paired_equal("retrieval_available"),
        "model_binding_identity": all(
            paired_equal(field)
            for field in ("model", "provider_candidate", "documented_model_version", "inference_mode", "model_settings")
        ),
        "llm_round_budget_identity": complete and all(
            pair["B3"]["provider_round_count"] == pair["B4"]["provider_round_count"]
            for pair in by_case.values()
        ),
        "shared_final_context_identity": paired_equal("shared_final_context_hash"),
        "paired_case_count": len(by_case),
    }
    fairness["rq3_pairwise_comparison_valid"] = all(
        fairness[key]
        for key in (
            "source_case_identity",
            "tool_selection_identity",
            "observed_tool_selection_identity",
            "tool_result_identity",
            "observation_evidence_identity",
            "retrieval_identity",
            "retrieval_available_identity",
            "model_binding_identity",
            "llm_round_budget_identity",
            "shared_final_context_identity",
        )
    )
    return fairness


def _provider_binding_valid(provider: Any, model: str, *, execute: bool) -> bool:
    if not execute:
        return isinstance(provider, ScriptedMockProvider) and model == STAGE4_MODEL_CANDIDATE
    if isinstance(provider, ScriptedMockProvider):
        return False
    identity = provider.public_identity
    return bool(
        isinstance(identity, dict)
        and identity.get("provider") == STAGE4_PROVIDER_CANDIDATE
        and identity.get("base_url") == STAGE4_BASE_URL_CANDIDATE
        and model == STAGE4_MODEL_CANDIDATE
    )


def _secret_clean(records: list[dict[str, Any]], provider: Any) -> bool:
    serialized = canonical_json(
        {"provider": provider.public_identity, "records": records}
    )
    return "Authorization" not in serialized and "AQUAREASON_LLM_API_KEY" not in serialized


def _write_artifacts(
    output_dir: Path,
    run_manifest: dict[str, Any],
    case_manifest: dict[str, Any],
    records: list[dict[str, Any]],
    summary: dict[str, Any],
) -> None:
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "run_manifest.json").write_text(
        json.dumps(run_manifest, indent=2, sort_keys=True, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    (output_dir / "case_manifest.json").write_text(
        json.dumps(case_manifest, indent=2, sort_keys=True, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    (output_dir / "responses.jsonl").write_text(
        "".join(canonical_json(record) + "\n" for record in records),
        encoding="utf-8",
    )
    (output_dir / "comparison_summary.json").write_text(
        json.dumps(summary, indent=2, sort_keys=True, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )


def run_bounded(
    dataset_root: str | Path,
    output_dir: str | Path,
    *,
    model: str = STAGE4_MODEL_CANDIDATE,
    execute: bool = False,
    provider: Any | None = None,
) -> dict[str, Any]:
    if model != STAGE4_MODEL_CANDIDATE:
        raise ValueError("STAGE6_MODEL_BINDING_MISMATCH")
    dataset = FWIDataset.load(dataset_root)
    corpus = load_knowledge_corpus()
    first = Stage6CaseBuilder(dataset, corpus).build()
    second = Stage6CaseBuilder(dataset, corpus).build()
    if not manifest_is_deterministic(first, second):
        raise RuntimeError("STAGE6_CASE_MANIFEST_NOT_DETERMINISTIC")
    if canonical_json({key: value.to_dict() for key, value in first.retrievals.items()}) != canonical_json(
        {key: value.to_dict() for key, value in second.retrievals.items()}
    ):
        raise RuntimeError("STAGE6_RETRIEVAL_NOT_DETERMINISTIC")
    if execute:
        validate_stage4_candidate_binding(
            model, os.environ.get("AQUAREASON_LLM_BASE_URL", "")
        )
        provider = provider or OpenAICompatibleProvider()
        if isinstance(provider, ScriptedMockProvider):
            raise ValueError("STAGE6_REAL_EXECUTION_REJECTS_MOCK_PROVIDER")
        if not _provider_binding_valid(provider, model, execute=True):
            raise ValueError("STAGE6_PROVIDER_BINDING_MISMATCH")
    else:
        provider = provider or build_oracle_mock_provider(first.cases)
        if not isinstance(provider, ScriptedMockProvider):
            raise ValueError("STAGE6_STATIC_RUN_REQUIRES_NO_NETWORK_MOCK_PROVIDER")

    started_at = datetime.now(timezone.utc).isoformat() if execute else "STATIC_NO_API"
    mode = "BOUNDED_STAGE7_API_EXECUTION" if execute else "FULL_NO_API_STATIC_DRY_RUN"
    run_id = f"s6run_{sha256_canonical({'case_set_hash': STAGE6_CASE_SET_HASH, 'mode': mode, 'started_at': started_at})[:20]}"
    records: list[dict[str, Any]] = []
    stopped_early = False
    for case in first.cases:
        for baseline in ("B3", "B4"):
            record = run_case(
                case,
                first.windows[case.public.stage6_case_id],
                baseline,
                model,
                provider,
                first.retrievals[case.public.stage6_case_id],
            )
            record["run_id"] = run_id
            records.append(record)
            if record["evaluation"]["outcome"] == "PROVIDER_FAILURE":
                stopped_early = True
                break
        if stopped_early:
            break

    fairness = _paired_fairness(records)
    provider_failure = any(
        record["evaluation"]["outcome"] == "PROVIDER_FAILURE"
        for record in records
    )
    expected_traversal = bool(
        len(records) == 48
        and len({record["case_id"] for record in records}) == 24
        and all(
            {record["baseline"] for record in records if record["case_id"] == case_id}
            == {"B3", "B4"}
            for case_id in {record["case_id"] for record in records}
        )
    )
    provider_binding_valid = _provider_binding_valid(provider, model, execute=execute)
    secret_clean = _secret_clean(records, provider)
    execution_valid = bool(
        not provider_failure
        and expected_traversal
        and provider_binding_valid
        and secret_clean
        and first.case_manifest["case_set_hash"] == STAGE6_CASE_SET_HASH
        and first.case_manifest["controller_table_hash"] == CONTROLLER_TABLE_HASH
        and first.case_manifest["corpus_hash"] == FROZEN_CORPUS_HASH
        and first.case_manifest["retrieval_protocol_hash"] == FROZEN_RETRIEVAL_PROTOCOL_HASH
        and first.case_manifest["retrieval_available_protocol_hash"]
        == RETRIEVAL_AVAILABLE_PROTOCOL_HASH
    )
    rq3_pairwise_valid = fairness["rq3_pairwise_comparison_valid"]
    full_static = bool(
        not execute
        and execution_valid
        and len(records) == 48
        and all(record["provider_round_count"] == 2 for record in records)
        and all(record["evaluation"]["final_schema_valid"] for record in records)
        and rq3_pairwise_valid
    )
    h3_gate = bool(
        execution_valid
        and rq3_pairwise_valid
        and (execute or full_static)
    )
    summary = comparison_summary(records, valid_run=h3_gate)
    summary["fairness"] = fairness
    summary["execution_valid"] = execution_valid
    summary["rq3_pairwise_comparison_valid"] = rq3_pairwise_valid
    summary["h3_adjudicable"] = h3_gate
    summary["coverage"] = summarize_stage6_coverage(first.cases)
    summary["mock_scores_are_experiment_results"] = False
    total_rounds = sum(record["provider_round_count"] for record in records)
    run_manifest = {
        "runner_version": STAGE6_RUNNER_VERSION,
        "run_id": run_id,
        "mode": mode,
        "run_valid": execution_valid if execute else full_static,
        "execution_valid": execution_valid,
        "rq3_pairwise_comparison_valid": rq3_pairwise_valid,
        "h3_adjudicable": h3_gate,
        "provider_failure": provider_failure,
        "expected_case_traversal_complete": expected_traversal,
        "case_count": len(first.cases),
        "records_written": len(records),
        "stage6_case_set_version": STAGE6_CASE_SET_VERSION,
        "stage6_case_set_hash": STAGE6_CASE_SET_HASH,
        "source_stage5_case_set_hash": STAGE5_SOURCE_CASE_SET_HASH,
        "corpus_hash": FROZEN_CORPUS_HASH,
        "retrieval_protocol_hash": FROZEN_RETRIEVAL_PROTOCOL_HASH,
        "retrieval_available_protocol_hash": RETRIEVAL_AVAILABLE_PROTOCOL_HASH,
        "controller_version": CONTROLLER_VERSION,
        "controller_table_hash": CONTROLLER_TABLE_HASH,
        "b3_prompt_protocol_hash": B3_PROMPT_PROTOCOL_HASH,
        "b4_prompt_protocol_hash": B4_PROMPT_PROTOCOL_HASH,
        "inference_binding_hash": INFERENCE_BINDING_HASH,
        "provider_candidate": STAGE4_PROVIDER_CANDIDATE,
        "base_url_candidate": STAGE4_BASE_URL_CANDIDATE,
        "model": model,
        "documented_model_version": STAGE4_DOCUMENTED_MODEL_VERSION,
        "inference_mode": STAGE4_INFERENCE_MODE,
        "thinking": dict(THINKING),
        "temperature": TEMPERATURE,
        "max_tokens": MAX_TOKENS,
        "stream": STREAM,
        "model_retry": 0,
        "model_regeneration": 0,
        "auto_repair": 0,
        "max_provider_rounds": MAX_PROVIDER_ROUNDS,
        "b3_provider_rounds": sum(
            record["provider_round_count"] for record in records if record["baseline"] == "B3"
        ),
        "b4_provider_rounds": sum(
            record["provider_round_count"] for record in records if record["baseline"] == "B4"
        ),
        "total_provider_rounds": total_rounds,
        "b3_mock_provider_rounds": sum(
            record["provider_round_count"] for record in records if record["baseline"] == "B3"
        ) if not execute else 0,
        "b4_mock_provider_rounds": sum(
            record["provider_round_count"] for record in records if record["baseline"] == "B4"
        ) if not execute else 0,
        "total_mock_provider_rounds": total_rounds if not execute else 0,
        "controller_model_calls": 0,
        "api_calls": total_rounds if execute else 0,
        "llm_api_calls": total_rounds if execute else 0,
        "experiment_run": 1 if execute else 0,
        "real_stage7_executed": execute,
        "supplemental_retrieval_executed": False,
        "mock_scores_are_experiment_results": False,
        "case_set_determinism": True,
        "retrieval_determinism": True,
        "fairness": fairness,
        "provider_binding_valid": provider_binding_valid,
        "secret_fields_recorded": not secret_clean,
        "started_at": started_at,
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
    parser = argparse.ArgumentParser(description="AquaReason Stage 6 bounded B3/B4 runner")
    parser.add_argument(
        "--dataset-root",
        type=Path,
        default=repo_root / "inputs/aquareason_stage2_fwi/Data-Campaign-Data",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=repo_root / "inputs/aquareason_stage6_runtime/static-preparation-v1",
    )
    parser.add_argument("--model", default=STAGE4_MODEL_CANDIDATE)
    parser.add_argument(
        "--execute",
        action="store_true",
        help="Explicitly use the frozen official provider path; never implied by default.",
    )
    args = parser.parse_args()
    result = run_bounded(
        args.dataset_root,
        args.output_dir,
        model=args.model,
        execute=args.execute,
    )
    print(
        json.dumps(
            {
                "run_manifest": result["run_manifest"],
                "comparison_summary": result["comparison_summary"],
            },
            indent=2,
            sort_keys=True,
            ensure_ascii=False,
        )
    )
    return 0 if result["run_manifest"]["run_valid"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
