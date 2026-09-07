"""SiliconFlow Qwen B3/B4 E2 no-API preflight; no formal API execution mode."""

from __future__ import annotations

import argparse
from contextlib import contextmanager, ExitStack
from copy import deepcopy
from dataclasses import asdict, replace
import hashlib
import json
from pathlib import Path
import subprocess
from tempfile import TemporaryDirectory
from unittest.mock import patch

from .data import FWIDataset, FROZEN_CONTINUOUS_FILE_HASHES, FROZEN_SUPPORT_FILE_HASHES
from .evidence import canonical_json, sha256_canonical
from .knowledge import load_knowledge_corpus
from .stage4_provider import ProviderFailure
from .stage5_retrieval import retrieval_protocol_material
from .stage8_formal_protocol import (
    FORMAL_CASE_SET_HASH, FORMAL_PROTOCOL_ADAPTER_VERSION, FROZEN_CONTROLLER_HASH,
    FROZEN_CORPUS_HASH, FROZEN_RETRIEVAL_PROTOCOL_HASH, _FORBIDDEN_PROVIDER_KEYS,
    build_provider_request, execute_public_tool, extract_user_content, file_sha256,
    final_response_schema, load_frozen_formal_benchmark, public_tool_selection,
    assert_provider_payload_public_only,
)
from .stage8_formal_runner import (
    DryRunFixtureProvider, _base_record, _response_projection, run_formal_case,
)
from .stage9e_e2_siliconflow_provider import (
    MODEL, ENDPOINT, SETTINGS, SYSTEM_MESSAGE_NORMALIZATION_HASH,
    SYSTEM_MESSAGE_SEPARATOR, SiliconFlowProvider, extract_response,
    map_stage8_request, normalize_leading_system_messages, public_identity,
    smoke_payload, system_message_normalization_rule, validate_payload,
)

ROOT = Path(__file__).resolve().parents[1]
NAMESPACE = Path("inputs/aquareason_stage9_e2_siliconflow_qwen")
MANIFEST_PATH = NAMESPACE / "preflight-v1/e2_execution_manifest.json"
PRE_E2_COMMIT = "7f0674dcc8ac7bfdf72c5673c377b2dde02f445a"
PRE_E2_TAG = "aquareason-pre-e2-manuscript-v1-20260904"
BASELINES = ("B3", "B4")
SOURCE_PATHS = tuple("aquareason/" + name + ".py" for name in (
    "__init__", "data", "evidence", "knowledge", "tools", "benchmark", "stage4_cases",
    "stage4_protocol", "stage4_provider", "stage4_evaluator", "stage5_cases",
    "stage5_protocol", "stage5_retrieval", "stage5_evaluator", "stage6_cases",
    "stage6_protocol", "stage6_controller", "stage6_evaluator",
    "stage8_formal_protocol", "stage8_formal_runner", "stage8_retrieval_available",
)) + ("aquareason/stage5_knowledge_corpus_v1.json",)
E2_SOURCE_PATHS = ("aquareason/stage9e_e2_siliconflow_provider.py",
                   "aquareason/stage9e_e2_siliconflow_runner.py",
                   "tests/aquareason/stage9e_e2_siliconflow_tests.py")
OPENAI_PREFLIGHT_STATUS = "SUPERSEDED_BEFORE_ANY_PROVIDER_CALL"
HISTORY_SHA256 = {
    "aquareason/stage9e_e2_openai_provider.py": "570c8329d9ba151ad3050357c5e42d28a5de522beff7d1d92bb2ffbc527c8899",
    "aquareason/stage9e_e2_runner.py": "0361cf8d546c4acf8da753cc4cda6c35ae208facd496664039e43a0ad28d6d58",
    "tests/aquareason/stage9e_e2_tests.py": "96043351e2e3662d96fdb7868820f003b5b5c669857ef235506e19aa625cd659",
    "inputs/aquareason_stage9_e2_secondary_model/preflight-v1/e2_execution_manifest.json": "ee85e6318c41702e93e0590cb223c30c1f9432fadddec54520afacbdef7ac0e9",
    "results_v3/aquareason/aquareason_e2_openai_adapter_and_no_api_preflight_v1.md": "b53f77507ebdde4d26ca7550ff4569ab8334536b40780e9b099dec3010005b90",
    "results_v3/aquareason/aquareason_e2_secondary_model_selection_and_static_compatibility_audit_v1.md": "48d24d395f5cc98f9da3a1c68c00f29694dd0a14400ba74c93831fcef1616885",
}
FORBIDDEN = _FORBIDDEN_PROVIDER_KEYS | frozenset({
    "hidden", "hidden_gold", "hidden_by_case_id", "hidden_proposition_metadata",
    "evaluator_only", "evaluator_only_fields", "allowed_proposition_ids",
    "allowed_answer_claim_ids", "acceptable_support_claim_ids", "partial_support_claim_ids",
    "inapplicable_claim_ids", "expected_arguments", "expected_tool_output",
    "internal_frozen_tool_args", "expected_analysis_status", "expected_tool_status",
    "proposition_freeze_hash", "publisher_event_id", "retrieval_query_hash_after_freeze",
})


def require(condition: bool, code: str) -> None:
    if not condition:
        raise RuntimeError(code)


@contextmanager
def no_network():
    """Fail before DNS, sockets, urllib transport, or a real provider call."""
    with ExitStack() as stack:
        for name in ("socket.create_connection", "socket.getaddrinfo", "socket.socket.connect",
                     "socket.socket.connect_ex", "socket.socket.sendto", "urllib.request.urlopen",
                     "urllib.request.OpenerDirector.open",
                     "aquareason.stage9e_e2_siliconflow_provider.SiliconFlowProvider.complete",
                     "aquareason.stage9e_e2_openai_provider.OpenAIOfficialProvider.complete",
                     "aquareason.stage4_provider.OpenAICompatibleProvider.complete"):
            stack.enter_context(patch(name, side_effect=AssertionError("E2_NO_NETWORK_GUARD")))
        yield


def assert_hidden_isolated(payload: dict) -> None:
    assert_provider_payload_public_only(payload)
    # Include JSON embedded inside message strings and plain-text field mentions.
    text = canonical_json(payload).lower()
    for key in FORBIDDEN:
        require(key.lower() not in text, "E2_HIDDEN_FIELD_LEAK:" + key)
    require("e2_hidden_mutation_canary" not in text, "E2_HIDDEN_CANARY_LEAK")


def load_context(root: Path = ROOT):
    benchmark = load_frozen_formal_benchmark(root / "inputs/aquareason_stage8_formal/frozen-v1")
    dataset = FWIDataset.load(root / "inputs/aquareason_stage2_fwi/Data-Campaign-Data")
    return benchmark, dataset


def collect_payloads(benchmark, dataset):
    """All 128 planned public-only payloads, using task-derived tool selection."""
    payloads = {baseline: {kind: [] for kind in ("selection", "final")} for baseline in BASELINES}
    traces = []
    for case in benchmark.public_cases:
        trace = execute_public_tool(case, dataset, public_tool_selection(case))
        require(trace.valid_tool_call and trace.tool_result is not None, "E2_PUBLIC_TOOL_FAILURE")
        traces.append(trace.to_dict())
        for baseline in BASELINES:
            for kind in ("selection", "final"):
                source = build_provider_request(case, baseline, kind,
                                                tool_result=trace.tool_result if kind == "final" else None)
                payloads[baseline][kind].append(source)
    return payloads, traces


def audit_static(benchmark, dataset):
    source, traces = collect_payloads(benchmark, dataset)
    corpus_hash = load_knowledge_corpus().corpus_hash
    mapped = {b: {k: [map_stage8_request(p) for p in items] for k, items in rounds.items()}
              for b, rounds in source.items()}
    checked = 0
    normalized_count = 0
    for b in BASELINES:
        for k in ("selection", "final"):
            for old, new in zip(source[b][k], mapped[b][k]):
                expected_messages = normalize_leading_system_messages(old["messages"])
                require(new["messages"] == expected_messages, "E2_PROVIDER_NORMALIZATION_CHANGED")
                require(
                    SYSTEM_MESSAGE_SEPARATOR.join(message["content"] for message in old["messages"]) ==
                    SYSTEM_MESSAGE_SEPARATOR.join(message["content"] for message in new["messages"]),
                    "E2_PROMPT_ORDERED_TEXT_CHANGED",
                )
                normalized_count += old["messages"] != new["messages"]
                assert_hidden_isolated(new)
                checked += 1
    # Pass an actually mutated benchmark to the same builder, rather than leaving
    # a mutated copy unused. Every hidden field is replaced with a unique canary.
    mutated = {cid: {key: "E2_HIDDEN_MUTATION_CANARY_" + key for key in hidden}
               for cid, hidden in benchmark.hidden_by_case_id.items()}
    after, _ = collect_payloads(replace(benchmark, hidden_by_case_id=mutated), dataset)
    require(source == after, "E2_HIDDEN_MUTATION_CHANGED_PROMPT")
    rows = []
    for index, case in enumerate(benchmark.public_cases):
        s3, s4 = (mapped[b]["selection"][index] for b in BASELINES)
        f3, f4 = (mapped[b]["final"][index] for b in BASELINES)
        c3, c4 = (extract_user_content(p)["shared_final_context"] for p in (f3, f4))
        checks = {
            "same_case_identity": c3["case"] == c4["case"],
            "same_case_order": case["public"]["formal_case_id"] == benchmark.case_order[index],
            "same_raw_facts": c3["case"] == c4["case"],
            "same_tool_surface": s3 == s4,
            "same_selected_tool_result": c3 == c4,
            "same_observation_evidence": c3 == c4,
            "same_retrieval_package": c3["initial_knowledge_evidence"] == c4["initial_knowledge_evidence"],
            "same_bm25_top_k": case["initial_retrieval"]["retrieval_protocol_hash"] ==
                sha256_canonical(retrieval_protocol_material()) == FROZEN_RETRIEVAL_PROTOCOL_HASH,
            "same_knowledge_corpus": corpus_hash == FROZEN_CORPUS_HASH,
            "same_retrieval_available": c3["case"]["runtime"] == c4["case"]["runtime"],
            "same_provider_model_settings": all({k: p[k] for k in SETTINGS} == SETTINGS for p in (s3, s4, f3, f4)),
            "same_two_round_budget": all(len(mapped[b][k]) == 32 for b in BASELINES for k in ("selection", "final")),
        }
        require(all(checks.values()), "E2_FAIRNESS_FAILED")
        rows.append({"case_id": benchmark.case_order[index], "checks": checks,
                     "public_record_hash": sha256_canonical(case),
                     "tool_trace_hash": sha256_canonical(traces[index]),
                     "shared_evidence_hash": sha256_canonical(c3)})
    prompt_hashes = {f"{b}_{k.upper()}_PROMPT_HASH": sha256_canonical({
        "adapter_version": FORMAL_PROTOCOL_ADAPTER_VERSION, "provider_payloads": source[b][k]})
        for b in BASELINES for k in ("selection", "final")}
    schemas = {b: sha256_canonical({"adapter_version": FORMAL_PROTOCOL_ADAPTER_VERSION,
               "baseline": b, "schemas_in_frozen_case_order":
               [final_response_schema(c, b) for c in benchmark.public_cases]}) for b in BASELINES}
    return {"payload_count": checked, "prompt_text_identity": "PASS", "b3_b4_fairness": "PASS",
            "hidden_gold_leakage_test": "PASS", "hidden_mutation_invariance": True,
            "provider_visible_normalization": "PASS_DETERMINISTIC_FROM_FROZEN_SOURCE",
            "normalized_payload_count": normalized_count,
            "system_message_normalization_rule": system_message_normalization_rule(),
            "system_message_normalization_hash": SYSTEM_MESSAGE_NORMALIZATION_HASH,
            "case_checks": rows, "stage8_prompt_hashes": prompt_hashes,
            "response_schema_hashes": schemas,
            "source_message_text_hashes": {b: {k: sha256_canonical([p["messages"] for p in items])
                                      for k, items in rounds.items()} for b, rounds in source.items()},
            "message_text_hashes": {b: {k: sha256_canonical([p["messages"] for p in items])
                                      for k, items in rounds.items()} for b, rounds in mapped.items()},
            "siliconflow_payload_hashes": {b: {k: [sha256_canonical(p) for p in items]
                                        for k, items in rounds.items()} for b, rounds in mapped.items()}}


def build_manifest(root: Path, benchmark, dataset):
    audit = audit_static(benchmark, dataset)
    authority_path = root / "inputs/aquareason_stage8_formal/execution-preflight-v2/formal_execution_protocol_manifest.json"
    authority = json.loads(authority_path.read_text())
    authority_unsigned = {k: v for k, v in authority.items() if k != "formal_execution_protocol_hash"}
    require(sha256_canonical(authority_unsigned) == authority["formal_execution_protocol_hash"], "E2_STAGE8_MANIFEST_HASH")
    for key, value in audit["stage8_prompt_hashes"].items():
        require(authority["prompt_template_hashes"][key] == value, "E2_STAGE8_PROMPT_BINDING")
    for b in BASELINES:
        require(authority["response_schema_hashes"][b] == audit["response_schema_hashes"][b], "E2_SCHEMA_BINDING")
    for ref in ("HEAD", PRE_E2_TAG):
        actual = subprocess.check_output(["git", "rev-parse", ref + "^{commit}"], cwd=root, text=True).strip()
        require(actual == PRE_E2_COMMIT, "E2_PRE_E2_GIT_BINDING")
    sources = {p: file_sha256(root / p) for p in SOURCE_PATHS}
    for p, digest in sources.items():
        original = subprocess.check_output(["git", "show", PRE_E2_COMMIT + ":" + p], cwd=root)
        require(hashlib.sha256(original).hexdigest() == digest, "E2_FROZEN_SOURCE_CHANGED:" + p)
    require(load_knowledge_corpus().corpus_hash == FROZEN_CORPUS_HASH, "E2_CORPUS_CHANGED")
    require({p: file_sha256(root / p) for p in HISTORY_SHA256} == HISTORY_SHA256,
            "E2_OPENAI_HISTORY_CHANGED")
    manifest = {
        "manifest_version": "e2_siliconflow_qwen_preflight_v1", "status": "FROZEN_NO_API_PREFLIGHT",
        "experiment_role": "SECONDARY_CROSS_MODEL_ROBUSTNESS_ONLY", "secondary_status": True,
        "stage8_primary": "FROZEN", "e3": "CLOSED", "provider_settings": public_identity(),
        "secondary_model_count": 1, "included_in_stage8_primary": False,
        "included_in_original_holm_family": False, "changes_h1_h2_h3": False,
        "model_access_verification_date": None,
        "model_access_verification_status": "NOT_EXECUTED_NO_API_REQUIRES_SINGLE_SMOKE",
        "model_id_binding": "EXACT_PROVIDER_MODEL_ID; NO_IMMUTABLE_WEIGHT_SNAPSHOT_CLAIM",
        "previous_openai_preflight": {
            "status": OPENAI_PREFLIGHT_STATUS, "artifact_sha256": HISTORY_SHA256,
            "prior_execution_state_source": "USER_DECLARATION_AND_PRIOR_NO_API_REPORT",
            "api_calls": 0, "provider_calls": 0, "smoke_executed": False,
            "formal_e2_executed": False, "secondary_results_observed": False,
            "further_execution_authorized": False,
        },
        "pre_e2_commit": PRE_E2_COMMIT, "pre_e2_tag": PRE_E2_TAG,
        "baselines": list(BASELINES), "case_count": 32, "repeat_count": 1,
        "provider_rounds_per_case": 2, "provider_rounds_per_baseline": {"B3": 64, "B4": 64},
        "provider_rounds_planned": 128, "baseline_order": list(BASELINES),
        "formal_case_set_hash": FORMAL_CASE_SET_HASH, "case_order": list(benchmark.case_order),
        "case_order_hash": benchmark.case_order_hash, "benchmark_artifact_sha256": benchmark.artifact_sha256,
        "stage8_execution_manifest_file_sha256": file_sha256(authority_path),
        "source_sha256": sources, "e2_source_sha256": {p: file_sha256(root / p) for p in E2_SOURCE_PATHS},
        "tool_hashes": {p: sources[p] for p in ("aquareason/tools.py", "aquareason/evidence.py", "aquareason/stage4_protocol.py")},
        "retrieval_protocol_hash": FROZEN_RETRIEVAL_PROTOCOL_HASH,
        "retrieval_settings": retrieval_protocol_material(), "corpus_hash": FROZEN_CORPUS_HASH,
        "retrieval_packages_hash": sha256_canonical([c["initial_retrieval"] for c in benchmark.public_cases]),
        "controller_hash": FROZEN_CONTROLLER_HASH,
        "evaluator_hashes": {p: h for p, h in sources.items() if "evaluator" in p},
        "dataset_file_sha256": {**FROZEN_CONTINUOUS_FILE_HASHES, **FROZEN_SUPPORT_FILE_HASHES},
        "prompt_and_isolation_audit": audit,
        "method_difference": {"B3": "LLM owns action", "B4": "LLM predicts states; frozen controller owns action"},
        "structured_output_policy": "PROMPT_JSON_TEXT_THEN_FROZEN_LOCAL_PARSER_ONLY",
        "provider_native_constraints": False,
        "failure_policy": {"auto_repair": 0, "regeneration": 0, "result_driven_retry": 0,
            "transport_retry": 0, "automatic_replacement": False,
            "transport_failure": "STOP_ENTIRE_PAIRED_RUN_INVALID_PRESERVE_ATTEMPT",
            "replacement": "ONLY_TRANSPORT_FAILURE_REPLACEMENT_MAY_BE_CONSIDERED_UNDER_SAME_FROZEN_PROTOCOL_NEW_ATTEMPT",
            "replacement_eligible_failures": ["E2_TRANSPORT_FAILURE", "HTTP_408", "HTTP_429", "HTTP_5XX"],
            "replacement_ineligible_failures": ["AUTHENTICATION_OR_MODEL_ACCESS", "REQUEST_CONFIGURATION",
                "MALFORMED_RESPONSE_ENVELOPE", "SCHEMA_OR_SELECTION_FAILURE", "MODEL_OUTPUT_OR_RESEARCH_RESULT"],
            "replacement_conditions": [
                "ORIGINAL_ATTEMPT_HAS_RECORDED_PROVIDER_TRANSPORT_FAILURE",
                "ENTIRE_ORIGINAL_PAIR_INVALID_AND_PRESERVED; NO_RESUME_OR_PARTIAL_SPLICING",
                "SEPARATE_EXPLICIT_AUTHORIZATION; NEVER_AUTOMATIC",
                "SAME_MANIFEST_MODEL_SETTINGS_CASE_ORDER_AND_B3_B4_128_ROUND_BUDGET",
                "NEW_NONEXISTENT_ATTEMPT_DIRECTORY_LINKED_TO_FAILED_ATTEMPT",
                "DECISION_INDEPENDENT_OF_RESEARCH_OUTCOMES; NO_REPAIR_OR_RESULT_BASED_REPLACEMENT",
            ],
            "final_schema_failure": "PRESERVE_RAW_FROZEN_ABSTAIN_NO_REPAIR_CONTINUE",
            "selection_failure": "PRESERVE_RAW_STOP_INCOMPLETE_PAIRED_RUN_NO_REPAIR_NO_REPLACEMENT"},
        "output_namespace": NAMESPACE.as_posix(), "planned_runtime_namespace": (NAMESPACE / "runtime").as_posix(),
        "preflight_outputs": "MANIFEST_AND_REPORT_ONLY; DRY_RUN_ARTIFACTS_IN_TEMPORARY_DIRECTORY_REMOVED",
        "single_smoke_test_required": True, "e2_smoke_test_ready": True, "e2_formal_api_ready": False,
        "smoke_contract": {"payload": smoke_payload(), "maximum_requests": 1,
                           "research_results_eligible": False, "formal_cases_or_prompts": False},
        "compatibility": {"max_tokens": "DOCUMENTED_SILICONFLOW_FIELD; FROZEN_AT_512",
            "model_listing": "EXACT_MODEL_ID_LISTED_IN_OFFICIAL_DOCUMENTATION",
            "enable_thinking": "DOCUMENTED_TOP_LEVEL_BOOLEAN; EXPLICIT_FALSE_REQUIRED",
            "exact_model_with_enable_thinking_false_temperature_0_max_tokens_512": "REQUIRES_SINGLE_SMOKE_VALIDATION",
            "authentication_model_access_response_extraction": "REQUIRES_SINGLE_SMOKE_VALIDATION"},
        "documentation": {"checked_date": "2026-09-05", "urls": [
            "https://docs.siliconflow.com/cn/api-reference/chat-completions/chat-completions",
            "https://docs.siliconflow.cn/docs/api/chat-completions-post"]},
    }
    return {**manifest, "manifest_hash": sha256_canonical(manifest)}


def verify_manifest(path: Path, root: Path, benchmark, dataset):
    saved = json.loads(path.read_text())
    unsigned = {k: v for k, v in saved.items() if k != "manifest_hash"}
    require(sha256_canonical(unsigned) == saved.get("manifest_hash"), "E2_MANIFEST_HASH_MISMATCH")
    require(saved == build_manifest(root, benchmark, dataset), "E2_MANIFEST_BINDING_MISMATCH")
    return saved


class E2MockProvider(DryRunFixtureProvider):
    """Frozen public-only fixtures exercised through SiliconFlow response extraction."""
    def __init__(self, baseline, *, fail_after=None, invalid_round=None):
        if baseline not in BASELINES:
            raise ValueError("E2_B3_B4_ONLY")
        super().__init__(baseline, fail_after=fail_after)
        self.invalid_round = invalid_round

    @property
    def public_identity(self):
        return {**public_identity(), "execution_mode": "DETERMINISTIC_MOCK", "network_access": False}

    def complete(self, payload):
        validate_payload(payload)
        assert_hidden_isolated(payload)
        response = super().complete(payload)
        raw = deepcopy(response.raw_provider_response)
        raw["model"] = MODEL
        if self.call_count == self.invalid_round:
            raw["choices"][0]["message"]["content"] = "{}"
        return extract_response(canonical_json(raw).encode(), response.requested_at, response.received_at)


class _TransportBridge:
    def __init__(self, provider):
        self.provider = provider
        self.requests = []
        self.responses = []

    @property
    def public_identity(self):
        return self.provider.public_identity

    def complete(self, source):
        wire = map_stage8_request(source)
        assert_hidden_isolated(wire)
        self.requests.append(wire)
        response = self.provider.complete(wire)
        self.responses.append(response)
        return response


def run_e2_case(case, dataset, baseline, prompt_hashes, provider):
    """Use unchanged Stage8 execution; substitute transport and E2 record metadata."""
    if baseline not in BASELINES:
        raise ValueError("E2_B3_B4_ONLY")
    if not isinstance(provider, E2MockProvider):
        raise PermissionError("E2_FORMAL_API_EXECUTION_UNAVAILABLE")
    bridge = _TransportBridge(provider)
    try:
        record = run_formal_case(case, dataset, baseline=baseline, repeat_index=1,
                                 attempt_id="e2-preflight-mock", prompt_hashes=prompt_hashes, provider=bridge)
    except ValueError:
        # Stage8 lets malformed selection text propagate. Preserve that attempted
        # round without generating a replacement or inventing a tool selection.
        record = _base_record(case, baseline, 1, "e2-preflight-mock", prompt_hashes, bridge, False, None)
        record.update(transport_status="LOCAL_PROTOCOL_FAILURE", finish_reason="INVALID_TOOL_CALL")
        if bridge.responses:
            record["tool_selection_response"] = _response_projection(bridge.responses[0])
    record["response_record_schema_version"] = "e2_siliconflow_response_record_v1"
    record["provider_identity"] = public_identity()
    record["execution_mode"] = "DETERMINISTIC_MOCK"
    record["provider_requests"] = [
        {"round": kind, "prompt_template_hash": record["prompt_template_hashes"][kind],
         "payload_without_secret": p, "provider_request_payload_hash": sha256_canonical(p)}
        for kind, p in zip(("selection", "final"), bridge.requests)]
    record["provider_request_payload_hashes"] = [sha256_canonical(p) for p in bridge.requests]
    record["provider_request_payload_hash"] = record["provider_request_payload_hashes"][-1] if bridge.requests else None
    record["provider_round_count"] = len(bridge.requests)
    record["round_raw_responses"] = [asdict(response) for response in bridge.responses]
    return record


def run_dry_pair(root, output_dir, benchmark, dataset, manifest, *, fail_at=None, invalid_at=None):
    """Only mock providers can be constructed here. Never writes a runtime output."""
    output_dir = Path(output_dir).resolve()
    root = Path(root).resolve()
    unsigned = {k: v for k, v in manifest.items() if k != "manifest_hash"}
    require(sha256_canonical(unsigned) == manifest.get("manifest_hash"), "E2_MANIFEST_HASH_MISMATCH")
    require(manifest["provider_settings"] == public_identity() and manifest["baselines"] == list(BASELINES)
            and manifest["case_order"] == list(benchmark.case_order) and len(benchmark.public_cases) == 32
            and manifest["repeat_count"] == 1 and manifest["secondary_model_count"] == 1
            and manifest["provider_rounds_planned"] == 128, "E2_DRY_RUN_DESIGN_BINDING")
    require(output_dir.is_relative_to(root / NAMESPACE / "preflight-v1") and
            output_dir.parent != root / NAMESPACE, "E2_OUTPUT_NAMESPACE_REJECTED")
    output_dir.mkdir(parents=True, exist_ok=False)  # reserve before any rounds
    records = []
    for baseline in BASELINES:
        provider = E2MockProvider(baseline, fail_after=fail_at[1] if fail_at and fail_at[0] == baseline else None,
                                 invalid_round=invalid_at[1] if invalid_at and invalid_at[0] == baseline else None)
        for case in benchmark.public_cases:
            record = run_e2_case(case, dataset, baseline,
                                 manifest["prompt_and_isolation_audit"]["stage8_prompt_hashes"], provider)
            records.append(record)
            with (output_dir / "responses.jsonl").open("a", encoding="utf-8") as handle:
                handle.write(canonical_json(record) + "\n")
            if record["transport_status"] != "OK":
                break
        if records[-1]["transport_status"] != "OK":
            break
    summary = {"api_calls": 0, "provider_calls": 0, "experiment_run": False,
               "b3_records": sum(r["baseline"] == "B3" for r in records),
               "b4_records": sum(r["baseline"] == "B4" for r in records),
               "simulated_provider_rounds": sum(r["provider_round_count"] for r in records),
               "run_valid": len(records) == 64 and all(r["transport_status"] == "OK" for r in records),
               "status": "COMPLETE_MOCK" if records[-1]["transport_status"] == "OK" else "INVALID_PAIRED_ATTEMPT"}
    for name, obj in (("run_summary.json", summary), ("run_manifest.json", {
            "execution_mode": "DETERMINISTIC_MOCK", "e2_manifest_hash": manifest["manifest_hash"],
            "provider": public_identity(), "repeat_index": 1, "formal_api_ready": False}),
            ("case_manifest.json", {"case_order": list(benchmark.case_order), "case_order_hash": benchmark.case_order_hash})):
        (output_dir / name).write_text(canonical_json(obj) + "\n", encoding="utf-8")
    return records, summary


def audit_dry_records(records, summary, benchmark, manifest):
    require(summary["run_valid"] and summary["b3_records"] == summary["b4_records"] == 32 and
            summary["simulated_provider_rounds"] == 128, "E2_DRY_ROUND_COUNTS")
    for baseline in BASELINES:
        selected = [r for r in records if r["baseline"] == baseline]
        require([r["formal_case_id"] for r in selected] == list(benchmark.case_order), "E2_DRY_ORDER")
        for index, record in enumerate(selected):
            require(record["provider_round_count"] == 2 and record["core_schema_valid"], "E2_DRY_SCHEMA_OR_ROUNDS")
            require(len(record["provider_requests"]) == len(record["round_raw_responses"]) == 2,
                    "E2_DRY_MISSING_ROUND_ARTIFACT")
            require(record["provider_identity"] == public_identity(), "E2_DRY_PROVIDER_IDENTITY")
            for kind, request, response in zip(("selection", "final"), record["provider_requests"], record["round_raw_responses"]):
                payload = request["payload_without_secret"]
                assert_hidden_isolated(payload)
                expected = manifest["prompt_and_isolation_audit"]["siliconflow_payload_hashes"][baseline][kind][index]
                require(sha256_canonical(payload) == request["provider_request_payload_hash"] == expected, "E2_WIRE_HASH")
                require(sha256_canonical(response["raw_provider_response"]) == response["response_hash"], "E2_RAW_HASH")
                require(hashlib.sha256(response["raw_response_body"].encode()).hexdigest() == response["raw_response_body_sha256"], "E2_RAW_BODY_HASH")
                require(json.loads(response["raw_response_body"]) == response["raw_provider_response"], "E2_RAW_BODY_PRESERVATION")
                require(response["raw_provider_response"]["choices"][0]["message"]["content"] == response["content"], "E2_RAW_TEXT_PRESERVATION")
            require(record["top_level_action_owner"] == ("LLM" if baseline == "B3" else "FROZEN_CONTROLLER"), "E2_ACTION_OWNER")
            if baseline == "B4":
                require(record["b4_controller_output"] == {"action": record["top_level_action"], "answer_scope": record["answer_scope"]}, "E2_CONTROLLER_EXECUTION")
    for b3, b4 in zip(records[:32], records[32:]):
        for key in ("public_case_hash", "tool_selection", "tool_execution_trace",
                    "frozen_retrieval_package_hash", "retrieval_available", "provider_identity", "provider_round_count"):
            require(b3[key] == b4[key], "E2_EXECUTED_FAIRNESS:" + key)


def run_preflight(root=ROOT):
    root = Path(root)
    with no_network():
        benchmark, dataset = load_context(root)
        manifest = build_manifest(root, benchmark, dataset)
        with TemporaryDirectory(prefix="e2-no-api-") as temp:
            temp_root = Path(temp)
            output = temp_root / NAMESPACE / "preflight-v1/dry-run"
            records, summary = run_dry_pair(temp_root, output, benchmark, dataset, manifest)
            reread = [json.loads(line) for line in (output / "responses.jsonl").read_text().splitlines()]
            require(records == reread, "E2_ARTIFACT_ROUNDTRIP")
            audit_dry_records(reread, summary, benchmark, manifest)
            try:
                run_dry_pair(temp_root, output, benchmark, dataset, manifest)
            except FileExistsError:
                summary["output_path_collision_test"] = "PASS"
            else:
                raise RuntimeError("E2_OUTPUT_COLLISION_NOT_BLOCKED")
        summary["temporary_artifacts_removed"] = not temp_root.exists()
        path = root / MANIFEST_PATH
        require(path.resolve().is_relative_to(root.resolve() / NAMESPACE / "preflight-v1"),
                "E2_OUTPUT_NAMESPACE_REJECTED")
        path.parent.mkdir(parents=True, exist_ok=True)
        if path.exists():
            verify_manifest(path, root, benchmark, dataset)
        else:
            with path.open("x", encoding="utf-8") as handle:
                handle.write(json.dumps(manifest, ensure_ascii=False, sort_keys=True, indent=2) + "\n")
        return {"manifest_path": str(path), "manifest_hash": manifest["manifest_hash"], **summary}


def verify_smoke_manifest(root):
    """Check the fixed smoke contract and executable binding without loading gold/cases."""
    manifest = json.loads((root / MANIFEST_PATH).read_text())
    unsigned = {k: v for k, v in manifest.items() if k != "manifest_hash"}
    require(sha256_canonical(unsigned) == manifest.get("manifest_hash"), "E2_MANIFEST_HASH_MISMATCH")
    require(manifest["provider_settings"] == public_identity() and
            manifest["smoke_contract"] == {"payload": smoke_payload(), "maximum_requests": 1,
                "research_results_eligible": False, "formal_cases_or_prompts": False} and
            manifest["e2_formal_api_ready"] is False and manifest["output_namespace"] == NAMESPACE.as_posix()
            and manifest["previous_openai_preflight"]["status"] == OPENAI_PREFLIGHT_STATUS,
            "E2_SMOKE_CONTRACT_MISMATCH")
    require(manifest["e2_source_sha256"] == {p: file_sha256(root / p) for p in E2_SOURCE_PATHS},
            "E2_SMOKE_SOURCE_BINDING_MISMATCH")
    return manifest


def single_smoke(root=ROOT, *, allow_single_request=False):
    """Future explicit smoke only, fixed non-research text, persistent one-use slot."""
    if not allow_single_request:
        raise PermissionError("E2_SINGLE_SMOKE_NOT_AUTHORIZED")
    root = Path(root)
    with no_network():
        manifest = verify_smoke_manifest(root)
    path = root / NAMESPACE / "preflight-v1/single-smoke-attempt"
    require(path.resolve().is_relative_to(root.resolve() / NAMESPACE / "preflight-v1"),
            "E2_OUTPUT_NAMESPACE_REJECTED")
    path.mkdir(parents=False, exist_ok=False)
    result = {"e2_manifest_hash": manifest["manifest_hash"], "research_results_eligible": False,
              "formal_api_ready": False, "status": "STARTED", "maximum_requests": 1}
    (path / "attempt.json").write_text(canonical_json(result) + "\n")
    provider = SiliconFlowProvider(allow_network=True, request_limit=1)
    try:
        response = provider.complete(smoke_payload())
        result.update(status="RESPONSE_RECEIVED", response=asdict(response),
                      exact_expected_text=response.content == '{"status":"ok"}')
    except ProviderFailure as exc:
        result.update(status="FAILED_NO_RETRY", error=str(exc))
    finally:
        result["provider_requests"] = provider.call_count
        (path / "attempt.json").write_text(canonical_json(result) + "\n")
    return {k: v for k, v in result.items() if k != "response"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("preflight", "smoke"))
    parser.add_argument("--allow-single-smoke-request", action="store_true")
    args = parser.parse_args()
    if args.mode == "preflight" and args.allow_single_smoke_request:
        parser.error("preflight does not accept API authorization")
    result = run_preflight() if args.mode == "preflight" else single_smoke(allow_single_request=args.allow_single_smoke_request)
    print(json.dumps(result, indent=2, sort_keys=True))
    return 1 if result.get("status") == "FAILED_NO_RETRY" else 0


if __name__ == "__main__":
    raise SystemExit(main())
