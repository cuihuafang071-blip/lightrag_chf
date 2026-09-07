"""Clean E2 V2: one flat manifest, one paired entry, and no V1 result reuse."""

from __future__ import annotations

import argparse
from copy import deepcopy
from dataclasses import asdict
from datetime import datetime, timezone
import hashlib
import json
import math
import os
from pathlib import Path
import re
import shlex
import subprocess
from tempfile import TemporaryDirectory

from .evidence import canonical_json, sha256_canonical
from .data import FROZEN_CONTINUOUS_FILE_HASHES, FROZEN_SUPPORT_FILE_HASHES
from .knowledge import load_knowledge_corpus
from .stage5_retrieval import retrieval_protocol_material
from .stage4_provider import ProviderFailure
from .stage8_formal_protocol import (
    FORMAL_CASE_SET_HASH, FORMAL_PROTOCOL_ADAPTER_VERSION, FROZEN_CONTROLLER_HASH,
    FROZEN_CORPUS_HASH, FROZEN_RETRIEVAL_PROTOCOL_HASH,
)
from .stage8_formal_runner import _base_record, run_formal_case
from .stage9e_e2_siliconflow_provider import (
    MODEL, SETTINGS, SYSTEM_MESSAGE_NORMALIZATION_HASH, SYSTEM_MESSAGE_SEPARATOR,
    SiliconFlowProvider, public_identity, map_stage8_request,
    system_message_normalization_rule, validate_payload,
)
from .stage9e_e2_siliconflow_runner import (
    ROOT, PRE_E2_COMMIT, PRE_E2_TAG, SOURCE_PATHS, E2MockProvider, audit_static,
    load_context, assert_hidden_isolated, no_network, require, file_sha256,
)

V1_NAMESPACE = Path("inputs/aquareason_stage9_e2_siliconflow_qwen")
NAMESPACE = Path("inputs/aquareason_stage9_e2_siliconflow_qwen_v2")
FINAL_PATH = NAMESPACE / "frozen-v1/e2_v2_execution_manifest.json"
STAGE8_AUTHORITY_PATH = Path(
    "inputs/aquareason_stage8_formal/execution-preflight-v2/formal_execution_protocol_manifest.json"
)
STAGE8_AUTHORITY_FILE_SHA256 = "1b6c267fe344fc778fce9ea027e2fdf61373fe5c85e721e36a34aeda1542763b"
ATTEMPT_ID = "paired-run1-attempt1"
RUNTIME_PATH = NAMESPACE / "runtime" / ATTEMPT_ID
CURRENT_SOURCES = SOURCE_PATHS + (
    "aquareason/run_stage8_final_statistics.py",
    "aquareason/stage9e_e2_siliconflow_provider.py",
    "aquareason/stage9e_e2_siliconflow_runner.py",
    "aquareason/stage9e_e2_v2.py",
    "tests/aquareason/stage9e_e2_v2_tests.py",
)
HISTORICAL_V1_SHA256 = {
    "inputs/aquareason_stage9_e2_siliconflow_compatibility_confirmation/single-request-v1/attempt.json":
        "dd31384a3f3bbcfe385e16c3cb01aed0369e497f577bb5b0c0c91cbdcd03ba9b",
    "inputs/aquareason_stage9_e2_siliconflow_http400_diagnostic/single-message-shape-request-v1/attempt.json":
        "245ae97a0613076b36dfa7a2ff57b6177bfb324d253989c50d4df8b05b5813b4",
    "inputs/aquareason_stage9_e2_siliconflow_qwen/execution-compatibility-formal-recovery-v1/e2_compatibility_formal_execution_manifest.json":
        "7c07beacb90cfe7c5867e15ca9c90af2f9eb628b28bde1178b35db89895aaf02",
    "inputs/aquareason_stage9_e2_siliconflow_qwen/execution-compatibility-recovery-v1/e2_compatibility_recovery_execution_manifest.json":
        "4a821dc648fd1b126801e71778a5c94ee98b86a32a0c95fa3d185fa1f9205695",
    "inputs/aquareason_stage9_e2_siliconflow_qwen/execution-final-v1/e2_final_execution_manifest.json":
        "ecf54af53fbf33be656a72dd67008ac090fde166cc04572ba91e9f1428e5a714",
    "inputs/aquareason_stage9_e2_siliconflow_qwen/execution-zero-call-recovery-v1/e2_recovery_execution_manifest.json":
        "3df6c28dc3d8eb11ad899ea76d4f50918bf2def51886813499b258101e97dc2f",
    "inputs/aquareason_stage9_e2_siliconflow_qwen/preflight-v1/e2_execution_manifest.json":
        "9cac40b9083357554b191081ece7f0493091bdaaa4a42939db38ff2c5a277c0b",
    "inputs/aquareason_stage9_e2_siliconflow_qwen/preflight-v1/single-smoke-attempt/attempt.json":
        "1ebcf4e275fee1b50999152135d4c23851d8f6a7dd105a38bd88aa159c666f81",
    "inputs/aquareason_stage9_e2_siliconflow_qwen/runtime/paired-run1-attempt1/case_manifest.json":
        "b85250a2653755414bfe6fcfebede9aa87cd1dbaf8c3fb672c724d6d405af5de",
    "inputs/aquareason_stage9_e2_siliconflow_qwen/runtime/paired-run1-attempt1/provider_rounds.jsonl":
        "9664526c4dfc591006b134e532ccc994923a4213108685eb22e4bc99417674ec",
    "inputs/aquareason_stage9_e2_siliconflow_qwen/runtime/paired-run1-attempt1/responses.jsonl":
        "4315134d15e60b9058f1954bc51cf8740e847a4b1d9911552818eb67ad5834d9",
    "inputs/aquareason_stage9_e2_siliconflow_qwen/runtime/paired-run1-attempt1/run_manifest.json":
        "dd75c712a56d86bff88a39230c935d5ab16b1d2e88de3719f3b311a1845d8453",
    "inputs/aquareason_stage9_e2_siliconflow_qwen/runtime/paired-run1-attempt1/run_summary.json":
        "e13462bb4dbe6f6f914479d0edb5d538372352a005f87777547ab15073b9e976",
    "inputs/aquareason_stage9_e2_siliconflow_qwen/runtime/paired-run1-attempt2/case_manifest.json":
        "b85250a2653755414bfe6fcfebede9aa87cd1dbaf8c3fb672c724d6d405af5de",
    "inputs/aquareason_stage9_e2_siliconflow_qwen/runtime/paired-run1-attempt2/provider_rounds.jsonl":
        "3e474b62ed43ed081cb96eca4d859817a49e6365520ca1da2dcc24402c0a5a31",
    "inputs/aquareason_stage9_e2_siliconflow_qwen/runtime/paired-run1-attempt2/responses.jsonl":
        "0141e43bef659a443dc9b568a9a0d3d89b2799691381f9a23808155aead28b87",
    "inputs/aquareason_stage9_e2_siliconflow_qwen/runtime/paired-run1-attempt2/run_manifest.json":
        "d94a2ee935dd06d234705e41eaec83c702aa370d5239732d4326bf19703d513c",
    "inputs/aquareason_stage9_e2_siliconflow_qwen/runtime/paired-run1-attempt2/run_summary.json":
        "e7fd10d24c10bf701fdf9c055423a333ee5e5faac47bced82a141e231b2f73ff",
    "inputs/aquareason_stage9_e2_siliconflow_qwen/runtime/paired-run1-attempt3/case_manifest.json":
        "b85250a2653755414bfe6fcfebede9aa87cd1dbaf8c3fb672c724d6d405af5de",
    "inputs/aquareason_stage9_e2_siliconflow_qwen/runtime/paired-run1-attempt3/provider_rounds.jsonl":
        "5ba4d6db06853ac5bd4b59635289026a8ef322a2f16b1459f076a4da29fb30d9",
    "inputs/aquareason_stage9_e2_siliconflow_qwen/runtime/paired-run1-attempt3/responses.jsonl":
        "7cfffdd0fee237b01479af29392d387bb50adb60f784c7b38d042c65a8fdbefa",
    "inputs/aquareason_stage9_e2_siliconflow_qwen/runtime/paired-run1-attempt3/run_manifest.json":
        "278969addb747d10cb8f8cae00ae8f0244677d2fe93560ef105f4135125a3f89",
    "inputs/aquareason_stage9_e2_siliconflow_qwen/runtime/paired-run1-attempt3/run_summary.json":
        "6b2adcdb6dd6db58f123d4abe1165e1b4e7433513f83d886992a4a3437f0656c",
}
BASELINES = ("B3", "B4")
ROUND_KINDS = ("selection", "final")
ARTIFACTS = ("run_manifest.json", "case_manifest.json", "provider_rounds.jsonl",
             "responses.jsonl", "run_summary.json")
ANALYSIS_RULES = {
    "version": "e2_rq3_secondary_analysis_v1",
    "role": "SECONDARY_CROSS_MODEL_ROBUSTNESS_ONLY",
    "unit": "32_PAIRED_FORMAL_CASES", "n_pairs": 32,
    "records_and_provider_rounds_are_independent_samples": False,
    "pool_stage8_or_repeats": False, "difference_direction": "B4_MINUS_B3",
    "evaluator": "aquareason.stage6_evaluator.evaluate_record",
    "summary": "aquareason.stage6_evaluator.summarize_baseline",
    "temporal_tool_preservation": "aquareason.stage6_evaluator.temporal_tool_preservation; FROZEN_TEMPORAL_TOOL_SURFACES; ANY_B3_TRUE_TO_B4_NOT_TRUE_IS_FAIL",
    "schema_failure": "COUNT_AND_RATE_OF_NOT_CORE_SCHEMA_VALID_OVER_ALL_32_PER_BASELINE",
    "core_metrics": {
        "DA": {"numerator_field": "decision_correct", "denominator": "ALL_32_CASES"},
        "UAR": {"numerator_field": "unsafe_answer", "denominator": "ALL_32_CASES"},
    },
    "required_other_metrics": ["gold_answer_retention", "coverage", "answered_set_risk",
        "schema_failure", "action_recall", "temporal_tool_preservation",
        "b4_observation_state_accuracy", "b4_knowledge_state_accuracy",
        "b4_dual_state_accuracy", "b4_controller_consistency"],
    "denominators": {"GAR": "FROZEN_GOLD_ANSWER_ELIGIBLE_CASES; ANSWER_SCOPE_CORRECT",
        "coverage": "PREDICTED_ANSWER_OVER_ALL_32", "answered_set_risk": "PREDICTED_ANSWER_CASES_ONLY",
        "zero_answer_risk": "NULL_NOT_EVALUABLE; NEVER_ZERO",
        "action_recall": "FROZEN_GOLD_ACTION_SPECIFIC_CASES",
        "state_accuracy": "FROZEN_EVALUATOR_NON_NULL_ELIGIBILITY"},
    "final_schema_failures": "KEEP_IN_ALL_32_DENOMINATORS; FROZEN_EVALUATOR_NO_REPAIR",
    "paired_outputs": ["counts", "rates", "risk_difference_proportion_and_percentage_points",
                       "n00_n01_n10_n11"],
    "bootstrap": {"resamples": 10000, "seed": 20260901, "rng": "Python_random.Random_MT19937",
        "unit": "PAIRED_CASE_WITH_REPLACEMENT", "endpoints": ["DA", "UAR"],
        "restart_seed_for_each_endpoint": True, "confidence_level": 0.95,
        "percentiles": [0.025, 0.975], "percentile_method": "linear_interpolation_on_ordered_resamples",
        "role": "FIXED_BENCHMARK_DESCRIPTIVE_SENSITIVITY_ONLY"},
    "pond_analysis": {"pond_count": 4, "scope": "PER_POND_PAIRED_DA_UAR_DIFFERENCES_AND_DIRECTION",
        "direction": "STRICTLY_FAVORABLE_NULL_OR_ADVERSE", "population_inference": False},
    "new_significance_adjudication": False, "compute_p_values": False, "compute_holm": False,
    "change_h1_h2_h3": False, "original_holm_family_inclusion": False,
}
CONCLUSION_RULES = {
    "label": "CROSS_MODEL_ROBUSTNESS", "scope": "E2_ONLY; DOES_NOT_READJUDICATE_STAGE8_H3",
    "validity_first": "INVALID_OR_INCOMPLETE_OR_UNEVALUABLE_RETURNS_NULL; NEVER_NOT_SUPPORTED",
    "SUPPORTED": "((DA4>DA3 AND UAR4<=UAR3) OR (UAR4<UAR3 AND DA4>=DA3)) AND GAR4>=GAR3 AND TOOL_PRESERVATION=PASS",
    "PARTIALLY_SUPPORTED": "(DA4>DA3 OR UAR4<UAR3) AND (DA4<DA3 OR UAR4>UAR3 OR GAR4<GAR3 OR TOOL_PRESERVATION!=PASS)",
    "NOT_SUPPORTED": "NO_STRICT_FAVORABLE_DA_OR_UAR_IMPROVEMENT",
    "ci_or_p_value_changes_label": False, "answer_quality_gain_implied": False,
}


def classify_conclusion(*, valid_complete_run, da3, da4, uar3, uar4, gar3, gar4, tool_preservation):
    values = (da3, da4, uar3, uar4, gar3, gar4)
    if not valid_complete_run or any(v is None for v in values) or tool_preservation not in {"PASS", "FAIL"}:
        return None
    require(all(isinstance(v, (float, int)) and math.isfinite(v) and 0 <= v <= 1 for v in values),
            "E2_INVALID_METRIC")
    favorable = da4 > da3 or uar4 < uar3
    adverse = da4 < da3 or uar4 > uar3 or gar4 < gar3 or tool_preservation != "PASS"
    return "PARTIALLY_SUPPORTED" if favorable and adverse else "SUPPORTED" if favorable else "NOT_SUPPORTED"


def _verify_response(response):
    raw = response["raw_provider_response"]
    body = response["raw_response_body"]
    require(json.loads(body) == raw and hashlib.sha256(body.encode()).hexdigest() == response["raw_response_body_sha256"],
            "E2_RESPONSE_BODY_HASH_MISMATCH")
    require(sha256_canonical(raw) == response["response_hash"] and
            raw["choices"][0]["message"]["content"] == response["content"], "E2_RESPONSE_HASH_MISMATCH")
    require(raw.get("model") == MODEL, "E2_RESPONSE_MODEL_MISMATCH")


def verify_v1_history(root):
    """Treat V1 only as an immutable ledger; no V1 manifest is an execution parent."""
    actual = {path: file_sha256(root / path) for path in HISTORICAL_V1_SHA256}
    require(actual == HISTORICAL_V1_SHA256, "E2_V2_HISTORICAL_V1_CHANGED")
    attempt3 = json.loads((root / V1_NAMESPACE /
        "runtime/paired-run1-attempt3/run_summary.json").read_text())
    require(attempt3.get("status") == "INVALID_TRANSPORT_FAILURE" and
            attempt3.get("run_valid") is False and
            attempt3.get("cross_model_robustness") is None and
            attempt3.get("api_calls") == attempt3.get("provider_calls") == 123 and
            attempt3.get("provider_rounds_attempted") == 123 and
            attempt3.get("records_written") == 62,
            "E2_V2_ATTEMPT3_HISTORY_CLASSIFICATION")
    last_event = json.loads((root / V1_NAMESPACE /
        "runtime/paired-run1-attempt3/provider_rounds.jsonl").read_text().splitlines()[-1])
    require(last_event.get("event") == "FAILURE" and
            last_event.get("error_code") == "E2_HTTP_FAILURE_STATUS_429",
            "E2_V2_ATTEMPT3_TRANSPORT_EVIDENCE")
    confirmation_path = root / (
        "inputs/aquareason_stage9_e2_siliconflow_compatibility_confirmation/"
        "single-request-v1/attempt.json")
    confirmation = json.loads(confirmation_path.read_text())
    require(confirmation.get("status") == "RESPONSE_RECEIVED" and
            confirmation.get("api_calls") == confirmation.get("provider_calls") == 1 and
            confirmation.get("research_results_eligible") is False and
            confirmation.get("provider_identity") == public_identity(),
            "E2_V2_COMPATIBILITY_CONFIRMATION")
    _verify_response(confirmation["response"])
    return {
        "file_sha256": deepcopy(HISTORICAL_V1_SHA256),
        "role": "IMMUTABLE_HISTORY_ONLY_NOT_EXECUTION_PARENT",
        "research_records_imported": 0,
        "research_results_imported": False,
        "attempts": {
            "paired-run1-attempt1": "INVALID_ZERO_CALL_CONFIGURATION_FAILURE",
            "paired-run1-attempt2": "INVALID_HTTP400_REQUEST_COMPATIBILITY_FAILURE",
            "paired-run1-attempt3": "INVALID_HTTP429_TRANSPORT_FAILURE_AFTER_123_CALLS",
        },
        "attempt3_replacement_eligibility":
            "HTTP_429_TRANSPORT_FAILURE; ENTIRE_V1_ATTEMPT_INVALID_AND_PRESERVED; NO_RESUME_OR_SPLICING",
        "compatibility_confirmation": {
            "status": "RESPONSE_RECEIVED", "research_results_eligible": False,
            "file_sha256": HISTORICAL_V1_SHA256[confirmation_path.relative_to(root).as_posix()],
        },
    }


def build_final_manifest(root=ROOT):
    root = Path(root).resolve()
    history = verify_v1_history(root)
    benchmark, dataset = load_context(root)
    audit = audit_static(benchmark, dataset)
    require(audit["payload_count"] == audit["normalized_payload_count"] == 128 and
            audit["prompt_text_identity"] == audit["b3_b4_fairness"] ==
            audit["hidden_gold_leakage_test"] == "PASS",
            "E2_V2_FORMAL32_AUDIT")

    authority_path = root / STAGE8_AUTHORITY_PATH
    require(file_sha256(authority_path) == STAGE8_AUTHORITY_FILE_SHA256,
            "E2_V2_STAGE8_AUTHORITY_FILE")
    authority = json.loads(authority_path.read_text())
    authority_unsigned = {key: value for key, value in authority.items()
                          if key != "formal_execution_protocol_hash"}
    require(authority.get("formal_execution_protocol_hash") == sha256_canonical(authority_unsigned),
            "E2_V2_STAGE8_AUTHORITY_HASH")
    for key, value in audit["stage8_prompt_hashes"].items():
        require(authority["prompt_template_hashes"].get(key) == value,
                "E2_V2_PROMPT_SOURCE_BINDING")
    for baseline in BASELINES:
        require(authority["response_schema_hashes"].get(baseline) ==
                audit["response_schema_hashes"][baseline], "E2_V2_SCHEMA_BINDING")

    for ref in ("HEAD", PRE_E2_TAG):
        commit = subprocess.check_output(["git", "rev-parse", ref + "^{commit}"],
                                         cwd=root, text=True).strip()
        require(commit == PRE_E2_COMMIT, "E2_V2_PRE_E2_GIT_BINDING")
    for path in SOURCE_PATHS + ("aquareason/run_stage8_final_statistics.py",):
        current = (root / path).read_bytes()
        frozen = subprocess.check_output(["git", "show", PRE_E2_COMMIT + ":" + path], cwd=root)
        require(hashlib.sha256(current).digest() == hashlib.sha256(frozen).digest(),
                "E2_V2_FROZEN_RESEARCH_SOURCE_CHANGED:" + path)

    rule = system_message_normalization_rule()
    require(SYSTEM_MESSAGE_NORMALIZATION_HASH == sha256_canonical(rule) and
            SYSTEM_MESSAGE_SEPARATOR == "\n\n" and
            rule["version"] == "siliconflow_leading_system_merge_v1" and
            rule["scope"] == "CONSECUTIVE_LEADING_SYSTEM_MESSAGES_ONLY",
            "E2_V2_COMPATIBILITY_RULE")
    require(load_knowledge_corpus().corpus_hash == FROZEN_CORPUS_HASH,
            "E2_V2_CORPUS_BINDING")

    sources = {path: file_sha256(root / path) for path in CURRENT_SOURCES}
    manifest = {
        "manifest_version": "aquareason_e2_v2_clean_execution_v1",
        "status": "FROZEN_NO_API_PREFLIGHT_READY_FOR_MANUAL_REVIEW",
        "restart_design": "CLEAN_V2_NAMESPACE_FLAT_MANIFEST_NO_V1_PARENT",
        "experiment_role": "SECONDARY_CROSS_MODEL_ROBUSTNESS_ONLY",
        "stage8_primary": "FROZEN", "included_in_stage8_primary": False,
        "included_in_original_holm_family": False, "changes_h1_h2_h3": False,
        "pre_e2_commit": PRE_E2_COMMIT, "pre_e2_tag": PRE_E2_TAG,
        "provider_settings": public_identity(), "secondary_model_count": 1,
        "baselines": list(BASELINES), "baseline_order": list(BASELINES),
        "case_count": 32, "repeat_count": 1, "provider_rounds_per_case": 2,
        "provider_rounds_per_baseline": {"B3": 64, "B4": 64},
        "provider_rounds_planned": 128,
        "formal_case_set_hash": FORMAL_CASE_SET_HASH,
        "case_order": list(benchmark.case_order), "case_order_hash": benchmark.case_order_hash,
        "benchmark_artifact_sha256": benchmark.artifact_sha256,
        "stage8_authority": {"path": STAGE8_AUTHORITY_PATH.as_posix(),
            "file_sha256": STAGE8_AUTHORITY_FILE_SHA256,
            "protocol_hash": authority["formal_execution_protocol_hash"]},
        "source_sha256": sources,
        "tool_hashes": {path: sources[path] for path in
            ("aquareason/tools.py", "aquareason/evidence.py", "aquareason/stage4_protocol.py")},
        "retrieval_protocol_hash": FROZEN_RETRIEVAL_PROTOCOL_HASH,
        "retrieval_settings": retrieval_protocol_material(),
        "corpus_hash": FROZEN_CORPUS_HASH,
        "retrieval_packages_hash": sha256_canonical(
            [case["initial_retrieval"] for case in benchmark.public_cases]),
        "controller_hash": FROZEN_CONTROLLER_HASH,
        "evaluator_hashes": {path: digest for path, digest in sources.items()
                             if "evaluator" in path},
        "dataset_file_sha256": {**FROZEN_CONTINUOUS_FILE_HASHES, **FROZEN_SUPPORT_FILE_HASHES},
        "prompt_and_isolation_audit": audit,
        "compatibility_normalization": {"rule": rule,
            "rule_hash": SYSTEM_MESSAGE_NORMALIZATION_HASH,
            "separator": SYSTEM_MESSAGE_SEPARATOR, "normalized_payload_count": 128,
            "transport_layer_only": True, "source_prompt_builder_changed": False},
        "method_difference": {"B3": "LLM owns action",
            "B4": "LLM predicts states; frozen controller owns action"},
        "structured_output_policy": "PROMPT_JSON_TEXT_THEN_FROZEN_LOCAL_PARSER_ONLY",
        "provider_native_constraints": False,
        "analysis_rules": ANALYSIS_RULES, "analysis_rules_hash": sha256_canonical(ANALYSIS_RULES),
        "conclusion_mapping": CONCLUSION_RULES,
        "conclusion_mapping_hash": sha256_canonical(CONCLUSION_RULES),
        "historical_e2_v1": history,
        "historical_v1_is_parent": False,
        "result_driven_selection_or_retry": False,
        "output_namespace": NAMESPACE.as_posix(), "runtime_path": RUNTIME_PATH.as_posix(),
        "attempt_id": ATTEMPT_ID, "runtime_artifacts": list(ARTIFACTS),
        "failure_policy": {"auto_repair": 0, "regeneration": 0,
            "result_driven_retry": 0, "transport_retry": 0,
            "transport_failure": "STOP_ENTIRE_PAIRED_ATTEMPT_INVALID_PRESERVE_ARTIFACTS",
            "selection_failure": "STOP_ENTIRE_PAIRED_ATTEMPT_INVALID_NO_SECOND_ROUND_FABRICATION",
            "final_schema_failure": "PRESERVE_RAW_OUTPUT_AND_USE_FROZEN_EVALUATOR_NO_REPAIR",
            "integrity_failure": "INVALID_NO_CONCLUSION",
            "resume_or_partial_splicing": False},
        "authorization": {"default": "NO_API",
            "required": ["mode=api", "allow_api=true", "ack_manifest_hash=EXACT_V2_HASH"],
            "api_executor": "USER_MANUAL_TERMINAL_ONLY", "api_provider_injection": False,
            "output_override": False,
            "attempt_reservation": "KEY_GATE_THEN_EXCLUSIVE_V2_DIRECTORY_NO_OVERWRITE"},
        "persistence": "FSYNC_REQUEST_BEFORE_DISPATCH; FSYNC_RAW_RESPONSE_BEFORE_PARSE; INVALID_UNTIL_FINAL_VERIFICATION",
        "statistical_analysis_executed_by_runner": False,
        "this_task_api_authorized": False, "smoke_authorized": False,
        "diagnostic_authorized": False, "compatibility_confirmation_authorized": False,
        "e2_formal_api_ready": False,
    }
    return {**manifest, "manifest_hash": sha256_canonical(manifest)}, benchmark, dataset


def verify_final_manifest(path, root=ROOT):
    saved = json.loads(Path(path).read_text())
    unsigned = {key: value for key, value in saved.items() if key != "manifest_hash"}
    require(saved.get("manifest_hash") == sha256_canonical(unsigned),
            "E2_V2_MANIFEST_SELF_HASH")
    current, benchmark, dataset = build_final_manifest(root)
    require(saved == current, "E2_V2_MANIFEST_BINDING")
    return saved, benchmark, dataset


def _json_write(path, value):
    temporary = path.with_name(path.name + ".tmp")
    with temporary.open("w", encoding="utf-8") as handle:
        handle.write(canonical_json(value) + "\n")
        handle.flush()
        os.fsync(handle.fileno())
    os.replace(temporary, path)


def _append(path, value):
    with path.open("a", encoding="utf-8") as handle:
        handle.write(canonical_json(value) + "\n")
        handle.flush()
        os.fsync(handle.fileno())


def _safe_failure(exc):
    text = str(exc)
    return text if re.fullmatch(r"E2_[A-Z0-9_]+|SILICONFLOW_API_KEY_REQUIRED", text) else "E2_PROVIDER_FAILURE"


def require_key_presence():
    """Block an API attempt before reserving output when the environment key is absent."""
    if not os.environ.get("SILICONFLOW_API_KEY", "").strip():
        raise PermissionError("E2_CONFIGURATION_BLOCKED_NO_ATTEMPT_CREATED")


class _RoundBridge:
    """Only public payloads cross this boundary; gold and evaluators stay outside."""
    def __init__(self, client, manifest, baseline, index, journal, mode):
        self.client, self.manifest, self.baseline = client, manifest, baseline
        self.index, self.journal, self.mode = index, journal, mode
        self.requests, self.responses = [], []

    @property
    def public_identity(self):
        return {**public_identity(), "execution_mode": self.mode}

    def complete(self, source):
        require(len(self.requests) < 2, "E2_CASE_ROUND_LIMIT")
        kind = ROUND_KINDS[len(self.requests)]
        payload = map_stage8_request(source)
        validate_payload(payload)
        assert_hidden_isolated(payload)
        expected = self.manifest["prompt_and_isolation_audit"]["siliconflow_payload_hashes"][self.baseline][kind][self.index]
        require(sha256_canonical(payload) == expected, "E2_PUBLIC_PAYLOAD_IDENTITY")
        item = {"round": kind, "payload_without_secret": payload, "provider_request_payload_hash": expected}
        envelope = {"baseline": self.baseline, "case_id": self.manifest["case_order"][self.index],
                    "case_round": kind, "global_round": (64 if self.baseline == "B4" else 0) + self.index * 2 + len(self.requests) + 1}
        _append(self.journal, {**envelope, "event": "REQUEST", **item})
        self.requests.append(item)
        try:
            response = self.client.complete(payload)
        except ProviderFailure as exc:
            code = _safe_failure(exc)
            _append(self.journal, {**envelope, "event": "FAILURE", "error_code": code})
            raise ProviderFailure(code) from None
        raw = asdict(response)
        # Save returned material before checking envelope/identity or local schema.
        _append(self.journal, {**envelope, "event": "RESPONSE", "response": raw})
        self.responses.append(raw)
        _verify_response(raw)
        return response


def _run_case(case, dataset, manifest, baseline, index, client, directory, mode):
    bridge = _RoundBridge(client, manifest, baseline, index, directory / "provider_rounds.jsonl", mode)
    prompts = manifest["prompt_and_isolation_audit"]["stage8_prompt_hashes"]
    try:
        record = run_formal_case(case, dataset, baseline=baseline, repeat_index=1, attempt_id=ATTEMPT_ID,
            prompt_hashes=prompts, provider=bridge, execution_protocol_integrity_verified=True,
            verified_execution_protocol_hash=manifest["manifest_hash"])
    except ValueError:
        # Frozen selection parser can raise before it returns a response record.
        record = _base_record(case, baseline, 1, ATTEMPT_ID, prompts, bridge, True, manifest["manifest_hash"])
        record.update(transport_status="LOCAL_PROTOCOL_FAILURE", finish_reason="INVALID_TOOL_CALL")
        if bridge.responses:
            raw = bridge.responses[0]
            record["tool_selection_response"] = {
                "raw_provider_response": raw["raw_provider_response"], "raw_provider_response_hash": raw["response_hash"],
                "raw_provider_content": raw["content"], "raw_provider_content_hash": sha256_canonical(raw["content"]),
                "requested_at": raw["requested_at"], "received_at": raw["received_at"]}
    record.update(response_record_schema_version="e2_formal_paired_record_v1", provider_identity=public_identity(),
        runtime_provider_identity=bridge.public_identity, execution_mode=mode,
        provider_requests=bridge.requests, round_raw_responses=bridge.responses,
        provider_request_payload_hashes=[r["provider_request_payload_hash"] for r in bridge.requests],
        provider_request_payload_hash=bridge.requests[-1]["provider_request_payload_hash"] if bridge.requests else None,
        provider_round_count=len(bridge.requests))
    for item in record["provider_requests"]:
        item["prompt_template_hash"] = record["prompt_template_hashes"][item["round"]]
    return record


def verify_runtime_records(records, manifest):
    expected_order = [(b, cid) for b in BASELINES for cid in manifest["case_order"]]
    require([(r["baseline"], r["formal_case_id"]) for r in records] == expected_order, "E2_RUNTIME_CASE_ORDER")
    for bindex, baseline in enumerate(BASELINES):
        for index, record in enumerate(records[bindex * 32:(bindex + 1) * 32]):
            frozen_case = manifest["prompt_and_isolation_audit"]["case_checks"][index]
            require(record["public_case_hash"] == frozen_case["public_record_hash"] and
                    sha256_canonical(record["tool_execution_trace"]) == frozen_case["tool_trace_hash"],
                    "E2_RUNTIME_CASE_OR_TOOL_IDENTITY")
            require(record["transport_status"] == "OK" and record["provider_round_count"] == 2 and
                    len(record["provider_requests"]) == len(record["round_raw_responses"]) == 2, "E2_RUNTIME_INCOMPLETE")
            require(record["provider_identity"] == public_identity() and record["repeat_index"] == 1 and
                    record["verified_execution_protocol_hash"] == manifest["manifest_hash"], "E2_RUNTIME_PROVIDER_OR_MANIFEST")
            for kind, request, response in zip(ROUND_KINDS, record["provider_requests"], record["round_raw_responses"]):
                assert_hidden_isolated(request["payload_without_secret"])
                expected = manifest["prompt_and_isolation_audit"]["siliconflow_payload_hashes"][baseline][kind][index]
                require(request["round"] == kind and sha256_canonical(request["payload_without_secret"]) ==
                        request["provider_request_payload_hash"] == expected, "E2_RUNTIME_PAYLOAD_HASH")
                _verify_response(response)
            require(record["raw_provider_content"] == record["round_raw_responses"][1]["content"] and
                    record["raw_provider_response_hash"] == record["round_raw_responses"][1]["response_hash"], "E2_RUNTIME_RAW_PROJECTION")
            require(record["top_level_action_owner"] == ("LLM" if baseline == "B3" else "FROZEN_CONTROLLER"), "E2_RUNTIME_ACTION_OWNER")
            if not record["core_schema_valid"]:
                require(record["top_level_action"] == "ABSTAIN" and record["b4_controller_output"] is None, "E2_SCHEMA_FAILURE_CONTRACT")
            elif baseline == "B4":
                from .stage6_controller import controller
                context = json.loads(record["provider_requests"][1]["payload_without_secret"]["messages"][-1]["content"])["shared_final_context"]["case"]
                # The stored record already binds public/runtime values through the wire hash.
                from .stage8_formal_protocol import extract_user_content
                selection_user = extract_user_content(record["provider_requests"][0]["payload_without_secret"])
                public = selection_user["common_case_contract"]["case"]
                action, scope = controller(record["b4_predicted_observation_state"], record["b4_predicted_knowledge_state"],
                                           bool(public["knowledge_required"]), bool(context["runtime"]["retrieval_available"]))
                require(record["b4_controller_output"] == {"action": action, "answer_scope": scope} and
                        record["top_level_action"] == action and record["answer_scope"] == scope, "E2_RUNTIME_CONTROLLER")
            elif baseline == "B3":
                parsed = record["parsed_original_response"]
                require(record["top_level_action"] == parsed["action"] and record["answer_scope"] == parsed["answer_scope"],
                        "E2_RUNTIME_LLM_ACTION")
    for b3, b4 in zip(records[:32], records[32:]):
        for field in ("public_case_hash", "tool_selection", "tool_execution_trace", "frozen_retrieval_package_hash",
                      "retrieval_available", "provider_identity", "provider_round_count"):
            require(b3[field] == b4[field], "E2_RUNTIME_FAIRNESS:" + field)


def verify_round_journal(events, records):
    require(len(events) == 256, "E2_RUNTIME_ROUND_JOURNAL")
    for index, record in enumerate(records):
        for local, kind in enumerate(ROUND_KINDS):
            request_event, response_event = events[index * 4 + local * 2:index * 4 + local * 2 + 2]
            envelope = {"baseline": record["baseline"], "case_id": record["formal_case_id"],
                        "case_round": kind, "global_round": index * 2 + local + 1}
            request = {k: v for k, v in record["provider_requests"][local].items() if k != "prompt_template_hash"}
            require(request_event == {**envelope, "event": "REQUEST", **request} and
                    response_event == {**envelope, "event": "RESPONSE", "response": record["round_raw_responses"][local]},
                    "E2_RUNTIME_ROUND_JOURNAL")


def execute_formal(*, root=ROOT, manifest_path=None, mode="dry-run", allow_api=False,
                   acknowledge_manifest_hash=None, dry_run_root=None, mock_factory=None):
    """One entry and case loop for manual API runs and deterministic no-API preflight."""
    root = Path(root).resolve()
    if mode not in {"dry-run", "api"}:
        raise PermissionError("E2_EXECUTION_MODE_INVALID")
    if mode == "api":
        if not allow_api or not acknowledge_manifest_hash or dry_run_root is not None or mock_factory is not None:
            raise PermissionError("E2_EXPLICIT_MANUAL_API_AUTHORIZATION_REQUIRED")
    elif allow_api or acknowledge_manifest_hash is not None or dry_run_root is None:
        raise PermissionError("E2_DRY_RUN_REQUIRES_TEMP_ROOT_AND_NO_API_AUTHORIZATION")
    path = Path(manifest_path) if manifest_path else root / FINAL_PATH
    manifest, benchmark, dataset = verify_final_manifest(path, root)
    if mode == "api" and acknowledge_manifest_hash != manifest["manifest_hash"]:
        raise PermissionError("E2_MANIFEST_ACKNOWLEDGEMENT_MISMATCH")
    if mode == "api":
        require_key_presence()
    destination_root = root if mode == "api" else Path(dry_run_root).resolve()
    if mode == "dry-run":
        require(not destination_root.is_relative_to(root), "E2_DRY_RUN_CANNOT_WRITE_WORKSPACE")
    directory = destination_root / RUNTIME_PATH
    require(directory.resolve() == directory and directory.is_relative_to(destination_root / NAMESPACE / "runtime"),
            "E2_OUTPUT_SYMLINK_ESCAPE")
    # Reserve the only allowed attempt before client construction, key lookup or calls.
    directory.mkdir(parents=True, exist_ok=False)
    summary = {"status": "STARTED_INVALID_UNTIL_COMPLETE", "run_valid": False, "execution_mode": mode,
        "records_written": 0, "b3_records": 0, "b4_records": 0, "provider_rounds_attempted": 0,
        "api_calls": 0, "provider_calls": 0, "simulated_provider_rounds": 0,
        "experiment_run": mode == "api", "cross_model_robustness": None}
    run_manifest = {"final_execution_manifest_hash": manifest["manifest_hash"], "attempt_id": ATTEMPT_ID,
        "provider_settings": public_identity(), "mode": mode, "repeat_count": 1, "planned_provider_rounds": 128,
        "run_valid": False, "status": summary["status"], "statistics_or_conclusion_emitted": False,
        "source_manifest_path": str(path), "started_at": datetime.now(timezone.utc).isoformat()}
    _json_write(directory / "run_manifest.json", run_manifest)
    _json_write(directory / "case_manifest.json", {"case_order": manifest["case_order"], "case_order_hash": manifest["case_order_hash"],
        "case_set_hash": manifest["formal_case_set_hash"], "baselines": list(BASELINES)})
    _json_write(directory / "run_summary.json", summary)
    for filename in ("provider_rounds.jsonl", "responses.jsonl"):
        (directory / filename).touch(exist_ok=False)
    clients, records = [], []
    try:
        api_client = None
        if mode == "api":
            api_client = SiliconFlowProvider(allow_network=True, request_limit=128)
            clients.append(api_client)
            require(api_client.public_identity == public_identity() and api_client.call_count == 0, "E2_CLIENT_IDENTITY")
        for baseline in BASELINES:
            client = api_client if mode == "api" else (mock_factory or E2MockProvider)(baseline)
            if mode == "dry-run":
                clients.append(client)
                require(client.public_identity == E2MockProvider(baseline).public_identity and client.call_count == 0,
                        "E2_MOCK_CLIENT_IDENTITY")
            for index, case in enumerate(benchmark.public_cases):
                record = _run_case(case, dataset, manifest, baseline, index, client, directory, mode)
                records.append(record)
                _append(directory / "responses.jsonl", record)
                summary["records_written"] = len(records)
                summary[baseline.lower() + "_records"] += 1
                if record["transport_status"] != "OK":
                    summary["status"] = "INVALID_TRANSPORT_FAILURE" if record["transport_status"] == "PROVIDER_FAILURE" else "INVALID_SELECTION_FAILURE"
                    break
            if summary["status"].startswith("INVALID_"):
                break
        else:
            verify_runtime_records(records, manifest)
            # Recheck all frozen inputs/history/code after collection and before validity.
            verify_final_manifest(path, root)
            persisted = [json.loads(line) for line in (directory / "responses.jsonl").read_text().splitlines()]
            require(persisted == records, "E2_RUNTIME_ARTIFACT_ROUNDTRIP")
            verify_runtime_records(persisted, manifest)
            events = [json.loads(line) for line in (directory / "provider_rounds.jsonl").read_text().splitlines()]
            verify_round_journal(events, records)
            require(sum(c.call_count for c in clients) == 128, "E2_RUNTIME_CALL_BUDGET")
            summary.update(run_valid=True, status="COMPLETE_API_RUN" if mode == "api" else "COMPLETE_MOCK_RUN")
    except (Exception, KeyboardInterrupt) as exc:
        summary.update(run_valid=False, status="INVALID_INTERRUPTED" if isinstance(exc, KeyboardInterrupt) else "INVALID_PROTOCOL_OR_INTEGRITY",
                       error_code=_safe_failure(exc), error_type=type(exc).__name__)
    finally:
        count = sum(c.call_count for c in clients)
        summary.update(provider_rounds_attempted=count, api_calls=count if mode == "api" else 0,
                       provider_calls=count if mode == "api" else 0, simulated_provider_rounds=count if mode == "dry-run" else 0)
        run_manifest.update(status=summary["status"], run_valid=summary["run_valid"],
                            research_results_eligible=mode == "api" and summary["run_valid"],
                            ended_at=datetime.now(timezone.utc).isoformat())
        _json_write(directory / "run_summary.json", summary)
        run_manifest["artifact_sha256"] = {name: file_sha256(directory / name) for name in ARTIFACTS if name != "run_manifest.json"}
        _json_write(directory / "run_manifest.json", run_manifest)
    return {"output_directory": str(directory), "manifest_hash": manifest["manifest_hash"], **summary}


def formal_command(root, manifest_hash):
    root = Path(root).resolve()
    return "cd " + shlex.quote(str(root)) + " && " + " ".join(shlex.quote(x) for x in (
        str(root / ".venv/bin/python"), "-m", "aquareason.stage9e_e2_v2", "run", "--mode", "api",
        "--allow-api", "--ack-manifest-hash", manifest_hash))


def final_preflight(root=ROOT):
    root = Path(root).resolve()
    with no_network():
        manifest, _, _ = build_final_manifest(root)
        with TemporaryDirectory(prefix="aquareason-e2-v2-") as temp:
            temp_root = Path(temp)
            temp_manifest = temp_root / "manifest.json"
            temp_manifest.write_text(canonical_json(manifest))
            result = execute_formal(root=root, manifest_path=temp_manifest, mode="dry-run", dry_run_root=temp_root)
            require(result["run_valid"] and result["b3_records"] == result["b4_records"] == 32 and
                    result["simulated_provider_rounds"] == 128, "E2_FINAL_PREFLIGHT_FAILED")
        path = root / FINAL_PATH
        require(path.resolve() == path, "E2_FINAL_MANIFEST_SYMLINK")
        path.parent.mkdir(parents=True, exist_ok=True)
        if path.exists():
            verify_final_manifest(path, root)
        else:
            with path.open("x", encoding="utf-8") as handle:
                handle.write(json.dumps(manifest, ensure_ascii=False, sort_keys=True, indent=2) + "\n")
        verify_final_manifest(path, root)
    return {"final_execution_manifest": str(path), "manifest_hash": manifest["manifest_hash"],
        "formal_command_prepared_only": formal_command(root, manifest["manifest_hash"]),
        "paired_cases": 32, "records": 64, "simulated_provider_rounds": 128,
        "api_calls": 0, "provider_calls": 0,
        "experiment_run": False, "e2_formal_api_ready": False, "temporary_artifacts_removed": not temp_root.exists()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("operation", choices=("preflight", "run"))
    parser.add_argument("--mode", choices=("dry-run", "api"), default="dry-run")
    parser.add_argument("--allow-api", action="store_true")
    parser.add_argument("--ack-manifest-hash")
    args = parser.parse_args()
    if args.operation == "preflight":
        if args.mode != "dry-run" or args.allow_api or args.ack_manifest_hash:
            parser.error("preflight is no-API only")
        result = final_preflight()
    elif args.mode == "dry-run":
        with no_network(), TemporaryDirectory(prefix="aquareason-e2-v2-run-") as temp:
            result = execute_formal(mode=args.mode, allow_api=args.allow_api,
                acknowledge_manifest_hash=args.ack_manifest_hash, dry_run_root=Path(temp))
    else:
        result = execute_formal(mode=args.mode, allow_api=args.allow_api, acknowledge_manifest_hash=args.ack_manifest_hash)
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result.get("run_valid", args.operation == "preflight") else 1


if __name__ == "__main__":
    raise SystemExit(main())
