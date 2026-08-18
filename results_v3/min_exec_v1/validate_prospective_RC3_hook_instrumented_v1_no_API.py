#!/usr/bin/env python3
"""Forward-only no-API validation for prospective_rc3_hook_instrumented_v1.

This module has no import-time validation side effects. Project authorities are
loaded dynamically only after the complete raw-byte identity gate in main().
"""

from __future__ import annotations

import argparse
import ast
import asyncio
import hashlib
import importlib.util
import inspect
import json
import os
import re
import sys
from dataclasses import dataclass, replace
from pathlib import Path
from types import ModuleType
from typing import Any, Awaitable, Callable, NoReturn


STAGE = "prospective_RC3_hook_instrumented_v1_no_API_validation"
LOGICAL_VERSION = "prospective_rc3_hook_instrumented_v1"
SCHEMA_VERSION = "prospective_rc3_hook_instrumented_v1_no_API_validation_v1"
FROZEN_VALIDATION_RUN_ID = "20260716_prospective_rc3_hook_instrumented_v1_no_api_01"
ROOT = Path(__file__).resolve().parents[2]
HARNESS_PATH = Path(__file__).resolve()
IMPLEMENTATION_NOTE_PATH = ROOT / "results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_no_API_validation_implementation_note.md"
PLAN_PATH = ROOT / "results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_no_API_validation_harness_plan.md"
SUPPORT_NOTE_PATH = ROOT / "results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_forward_only_validation_support_implementation_note.md"
RUNNER_PATH = ROOT / "run_evidence_constrained_path_tests_v3.py"
WRAPPER_PATH = ROOT / "lightrag/llm/openai.py"
HISTORICAL_HARNESS_PATH = ROOT / "results_v3/min_exec_v1/execute_prospective_RC3_hold7_API_observation.py"
ARTIFACT_PATH = ROOT / "results_v3/min_exec_v1/rc2_tagged_hold7_API_observation_56b6f9d3_01/final_method_hold7_api_output.md"
V4_RESULT_PATH = ROOT / "results_v3/min_exec_v1/min_exec_v1_RC3_existing_RC2_fresh_artifact_replay_result_v4.md"
RESULT_DIR = ROOT / (
    "results_v3/min_exec_v1/prospective_RC3_hook_instrumented_v1_no_API_validation_"
    + FROZEN_VALIDATION_RUN_ID
)
RESULT_PATH = RESULT_DIR / "min_exec_v1_prospective_RC3_hook_instrumented_v1_no_API_validation_result.md"
CASE_STATE_PATH = RESULT_DIR / "case_state.json"

PLAN_SHA256 = "dd30522acd6173706caeef0539617acbfd855472a8d963ab5d540a61ccb4b8fc"
SUPPORT_NOTE_SHA256 = "04d19013e7b7c34cfacc750f9e812bfefb26bd825d9c4792c7dc530ed4803bf1"
RUNNER_SHA256 = "5b44b36cd255ef39e683cacee71d36edc4911a65c007f9c2939535e559a120ce"
HISTORICAL_HARNESS_SHA256 = "79af8229767ffe341717a84793572495eda28ebaf73770aedf6e9cbcd9f6eca5"
WRAPPER_SHA256 = "455ad445877b3b2d4e4d26ec3797715e88c634854fa5f85e5272175b4343cc95"
ARTIFACT_SHA256 = "439353b81560c3a61d140b1f727c1c403004ed5b3d38f37cf90ae9c6609d41c3"
ARTIFACT_BYTES = 972522

HOLD7_ORDER = (
    "P30_NEW_01",
    "QV3_006",
    "P30_NEW_04",
    "QV3_013",
    "P30_NEW_03",
    "QV3_019",
    "P30_NEW_05",
)
LAYER_ORDER = (
    "static_source",
    "runner_fake",
    "timeout_cancellation",
    "historical_ledger",
    "coupled_integration",
    "independent_fingerprint",
    "stored_answer_counterfactual",
    "protections",
    "interpretation",
)
FROZEN_SYSTEM_PROMPT = (
    "你是严谨的水产养殖科研实验助手。必须只引用可用证据编号清单中的证据编号，"
    "必须说明 partial support 和 missing edges，不编造来源，保持候选解释和安全边界。"
)
FROZEN_SCALARS = {
    "model": "Qwen/Qwen2.5-14B-Instruct",
    "temperature": 0.0,
    "top_p": 1.0,
    "max_tokens": 2048,
    "stream": False,
    "seed": 0,
    "frequency_penalty": 0.0,
    "presence_penalty": 0.0,
    "stop": None,
    "n": 1,
    "timeout": 180.0,
}
FROZEN_ROUTE_BINDINGS = {
    "final_method_convergence_mode": True,
    "final_method_rc1_protocol": True,
    "final_method_rc2_acceptance_contract": True,
    "final_method_rc3_occurrence_polarity_contract": True,
    "dry_run": False,
    "retry_on_invalid_ids": False,
    "max_id_retry": 0,
    "concurrency": 1,
    "skip_dotenv": True,
    "disable_validation_layer": True,
    "promptfix_targeted_v3_1": False,
    "promptfix_micro_v3_1": False,
    "promptfix_micro_v3_1_v2": False,
    "promptfix_micro_v3_1_v3": False,
    "evidence_traceability_gate_v3_1": False,
    "v3_2_canonicalize_semantic_fails": False,
    "v3_2_use_bounded_skeleton_template": False,
    "v3_2_rollback_cherry_pick": False,
    "v3_3_boundary_aware_canonicalization": False,
    "v3_3_boundary_canonicalization_audit": False,
    "v3_4_use_conservative_skeleton_template": False,
    "enable_stability_controller": False,
    "stability_runs": 1,
}

CASE_INVENTORY = {
    "runner_fake": (
        "default_envelope_fake_success",
        "zero_call_return",
        "zero_call_exception",
        "exactly_one_success",
        "second_call_rejected",
        "equal_but_not_identical",
        "exact_base_exception",
        "wrapped_base_exception",
        "replaced_base_exception",
        "swallowed_base_exception",
        "envelope_raises_after_return",
        "begin_provider_attempt_failure",
    ),
    "timeout_cancellation": (
        "short_timeout",
        "controlled_cancellation",
        "connection_unknown",
        "known_runtime_failure",
    ),
    "historical_ledger": (
        "intent_write_failure",
        "invoking_write_failure",
        "terminal_write_failure_returned",
        "terminal_write_failure_failed",
        "terminal_write_failure_unknown",
        "returned",
        "failed",
        "unknown",
        "out_of_order",
        "duplicate",
        "complete_seven",
        "eighth_attempt",
    ),
    "coupled_integration": HOLD7_ORDER,
    "independent_fingerprint": HOLD7_ORDER,
    "protections": (
        "P30_NEW_03_no_added_action_codes",
        "six_sample_changed_occurrences_empty",
        "automatic_control_7_of_7_false",
        "P30_NEW_05_typed_blocker_preserved",
        "P30_NEW_05_relation_blocker_preserved",
        "P30_NEW_05_structured_blocker_preserved",
        "P30_NEW_05_scope_blocker_preserved",
        "P30_NEW_05_genuine_action_blocker_preserved",
        "QV3_019_genuine_action_blocker_preserved",
        "QV3_019_typed_blocker_preserved",
        "QV3_019_relation_blocker_preserved",
        "QV3_019_citation_blocker_preserved",
    ),
}

FROZEN_FILES = {
    "run_evidence_constrained_path_tests_v3.py": RUNNER_SHA256,
    "evidence_constrained_explanation_controller_v1.py": "63830fb57569eaf645d8c35918eea55aa25c4b867b03ff777f8800fd2ef96e70",
    "semantic_boundary_taxonomy.py": "5fedf6f9a761668542c6e54d6a39bd70ab74841932ae3ac5747b3781179d1113",
    "evaluation_engine_v1.py": "a2d69d04e510ddf0040764ecb06a22b1d99ca19dd0f3c33e358a276559e1f114",
    "experimental_protocol_v1.py": "8c0db440eac97cb2e90d958a0d655ba1f672f3f92c2d0efa8bf576328429de86",
    "run_structured_path_tests_v3.py": "c1ea5de5bd9a0e821d48ba500bcee9f2a07f53cd9fcc33f421e74e18f2ac39a4",
    "run_no_retrieval_tests_v3.py": "50848687f1e77505fb2aba71baaee5d0246d80f90788f3398b4adb7854284b95",
    "lightrag/llm/openai.py": WRAPPER_SHA256,
    "lightrag/utils.py": "b8666c604101631bcd07b0928ef964d6769dc7ead465e57292cbc3e564c813c0",
    "lightrag/types.py": "8068ed0be2af8ccb801d0f6764b03d9dca276a82ce1a86ac1d763283726ffbb9",
    "lightrag/api/__init__.py": "142ff8e756ee96a325463f0d810f252bc0a0859447dcbaa727d247c8d2fc13d4",
    "results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv": "0bf7c8358238d4395c1ff257c9b80a9d39a8e50d0be8e51fd374fb92351811bf",
    "aquaculture_triples_v3.tsv": "17ec4c418d6be4b2454d378dbd6f8beb9882a366def88fbe8c4bc611517b7644",
    "aquaculture_reasoning_paths_v3.md": "718934c94db880f80bae9b70543fa249d4a7ebd0d9808a6190ea2e6094700a69",
    "results_v3/min_exec_v1/validate_RC3_existing_RC2_fresh_artifact_replay.py": "ee015cbcbc481e929259fa9cf02b4e36244d8cc99b705fb7562c4406286ed9c6",
    "results_v3/min_exec_v1/validate_RC3_existing_RC2_fresh_artifact_replay_v2.py": "a5776a2dabfd4b000afae4cb940b3e9e06e34ce422a4686ac22134270a2f76e8",
    "results_v3/min_exec_v1/validate_RC3_existing_RC2_fresh_artifact_replay_v3.py": "8ba07dd8f476d0154953137e5988b2312f03ae613566414e53b213bc7a94f83c",
    "results_v3/min_exec_v1/validate_RC3_existing_RC2_fresh_artifact_replay_v4.py": "de529d9e87cd0e3fa818094e7f2b7a38d0836eaeb5f88dcdfa0f77745dbca13d",
    "results_v3/min_exec_v1/min_exec_v1_RC3_existing_RC2_fresh_artifact_replay_result_v4.md": "31493b6dd82f0b9b4d92af1057b4432bf8e06a873696bc5358ef76c95f104527",
    "results_v3/min_exec_v1/min_exec_v1_RC3_existing_RC2_fresh_artifact_replay_v4_completion_review.md": "b3a412e919df44e152400bea090fa3be97093f708429c4529869e75af6904f57",
    "results_v3/min_exec_v1/rc2_tagged_hold7_API_observation_56b6f9d3_01/final_method_hold7_api_output.md": ARTIFACT_SHA256,
    "results_v3/min_exec_v1/execute_prospective_RC3_hold7_API_observation.py": HISTORICAL_HARNESS_SHA256,
    ".venv/pyvenv.cfg": "d3bdcda64c762b963f67c9886583ff5c6a49e33c07ebc6e7a6b5ef955ac12f5d",
    ".venv/bin/python": "6ea653217312720b1c08d95abe7d32e8843b5e1c3707b173bc128dd5c01e5450",
    ".venv/lib/python3.11/site-packages/openai-2.38.0.dist-info/METADATA": "4e78b9446f14b7ea08651c1c577113801fc8cd192700096f6b446ed8af2426ef",
    ".venv/lib/python3.11/site-packages/openai/__init__.py": "79e06426d1184e621ce43a356f4dc8b31e975d633293e2c6536f40fb0955f5b8",
    ".venv/lib/python3.11/site-packages/openai/_client.py": "26302cea9533aa1c9b1ce433708978fa0e1704a1d8d326eb0ede5e0347fe876a",
    ".venv/lib/python3.11/site-packages/openai/_base_client.py": "de8a3777d353122a242dd7376bf814668d7557675b81fe36b994d3f65a598c83",
    ".venv/lib/python3.11/site-packages/openai/_constants.py": "5a60b0813e2d1a616c4ab96d6f6e9fddb33c7ed532158933877d8dcb9ca5f92a",
    ".venv/lib/python3.11/site-packages/openai/_exceptions.py": "d8032cda3acc18a75386e641fe1b57f84512aa2107243fe47e8c8c5b1eaf119b",
    ".venv/lib/python3.11/site-packages/openai/_types.py": "3947cc81519a2390adb44798be0215c86068b99a318e95ef0e2215235323258f",
    ".venv/lib/python3.11/site-packages/openai/resources/chat/completions/completions.py": "5b2bea4b7c3577128467c98f109cdc91f96a70b529707cbf2294a08f6f58eca6",
    ".venv/lib/python3.11/site-packages/httpx-0.28.1.dist-info/METADATA": "febb9b0f8f3e80d57c8199c304f35c4336e8581d1d18d7983c92766b82793b25",
    ".venv/lib/python3.11/site-packages/httpx/_client.py": "c43f941baefe58c91e96d00039e1868fe719d91453026d7db1647194563bff8d",
    ".venv/lib/python3.11/site-packages/httpx/_transports/default.py": "03379a454c95c0271c4f2c8d25ec437f49f57457f3cf2769748420bf0ecf2e79",
    ".venv/lib/python3.11/site-packages/httpcore-1.0.9.dist-info/METADATA": "fe2d4fda6199128978779e0cf27f3c045c531863fcdd987eacc74f3a18d41c21",
    ".venv/lib/python3.11/site-packages/httpcore/_async/connection.py": "e8e70f5ea3047dcd01537f3ffa21d4343775bca4937365154f4f57a8d6ff04e9",
    ".venv/lib/python3.11/site-packages/httpcore/_async/connection_pool.py": "0ce210dacd9909ff6a7f0c61ccca6b4cf2ea08bf0ec465e2285eaa447c6f5726",
    ".venv/lib/python3.11/site-packages/httpcore/_async/http_proxy.py": "db3564ae5bfe0ecfab5866aa69796b84426201014fa36dc14f71aafec5a80575",
    ".venv/lib/python3.11/site-packages/httpcore/_async/socks_proxy.py": "94b2a02e58203df84596a8b438378190e5afb7d0a0841054caab27b14d6dc7a4",
}

ProviderInvokeOnce = Callable[[], Awaitable[str]]
ProviderCallEnvelope = Callable[[str, int, str, ProviderInvokeOnce], Awaitable[str]]
NOT_APPLICABLE = "not_applicable"
CASE_RESULT_SCHEMA_LAYERS = frozenset({
    "runner_fake",
    "timeout_cancellation",
    "historical_ledger",
})
CASE_RESULT_REQUIRED_FIELDS = frozenset({
    "expected_fake_count",
    "observed_fake_count",
    "expected_observation_state",
    "observed_observation_state",
    "return_identity_check",
    "exception_identity_check",
    "expected_durable_ledger_state",
    "observed_durable_ledger_state",
    "status",
    "first_failure",
})


class ValidationFailure(RuntimeError):
    def __init__(self, code: str, path: str, expected: Any = None, observed: Any = None):
        super().__init__(code)
        self.code = code
        self.path = path
        self.expected = expected
        self.observed = observed


class LocalValidationBaseException(BaseException):
    pass


@dataclass
class Authorities:
    runner: ModuleType
    historical: ModuleType
    controller: ModuleType
    taxonomy: ModuleType


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _canonical_bytes(value: Any) -> bytes:
    return json.dumps(
        value,
        ensure_ascii=False,
        sort_keys=True,
        separators=(",", ":"),
        default=str,
    ).encode("utf-8")


def _value_hash(value: Any) -> str:
    return hashlib.sha256(_canonical_bytes(value)).hexdigest()


def _require(condition: bool, code: str, path: str, expected: Any = None, observed: Any = None) -> None:
    if not condition:
        raise ValidationFailure(code, path, expected, observed)


def _is_lower_sha256(value: str) -> bool:
    return re.fullmatch(r"[0-9a-f]{64}", value) is not None


def _safe_failure(exc: BaseException) -> dict[str, Any]:
    if isinstance(exc, ValidationFailure):
        return {
            "code": exc.code,
            "path": exc.path,
            "expected_hash": _value_hash(exc.expected),
            "observed_hash": _value_hash(exc.observed),
            "exception_label": "ValidationFailure",
        }
    return {
        "code": "UNEXPECTED_LOCAL_VALIDATION_FAILURE",
        "path": "unexpected",
        "expected_hash": _value_hash("no_exception"),
        "observed_hash": _value_hash(type(exc).__name__),
        "exception_label": type(exc).__name__ if type(exc).__name__ in {
            "RuntimeError", "ValueError", "TypeError", "TimeoutError",
            "CancelledError", "OSError", "AssertionError",
        } else "UnallowlistedException",
    }


def _parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Forward-only no-API validation harness")
    parser.add_argument("--approved-harness-sha256", required=True)
    parser.add_argument("--approved-implementation-note-sha256", required=True)
    parser.add_argument("--approved-plan-sha256", required=True)
    parser.add_argument("--approved-support-note-sha256", required=True)
    parser.add_argument("--frozen-validation-run-id", required=True)
    return parser.parse_args(argv)


def _pre_import_gate(args: argparse.Namespace) -> dict[str, Any]:
    _require(_is_lower_sha256(args.approved_harness_sha256), "CLI_SHA_INVALID", "cli.approved_harness_sha256")
    _require(
        _is_lower_sha256(args.approved_implementation_note_sha256),
        "IMPLEMENTATION_NOTE_CLI_SHA_INVALID",
        "cli.approved_implementation_note_sha256",
    )
    _require(args.approved_plan_sha256 == PLAN_SHA256, "PLAN_APPROVAL_MISMATCH", "cli.approved_plan_sha256")
    _require(args.approved_support_note_sha256 == SUPPORT_NOTE_SHA256, "SUPPORT_NOTE_APPROVAL_MISMATCH", "cli.approved_support_note_sha256")
    _require(args.frozen_validation_run_id == FROZEN_VALIDATION_RUN_ID, "RUN_ID_MISMATCH", "cli.frozen_validation_run_id")
    _require(_sha256(HARNESS_PATH) == args.approved_harness_sha256, "HARNESS_IDENTITY_MISMATCH", "identity.harness")
    _require(
        not IMPLEMENTATION_NOTE_PATH.is_symlink(),
        "IMPLEMENTATION_NOTE_SYMLINK",
        "identity.implementation_note.file_type",
    )
    _require(
        IMPLEMENTATION_NOTE_PATH.exists(),
        "IMPLEMENTATION_NOTE_MISSING",
        "identity.implementation_note.exists",
        True,
        False,
    )
    _require(
        IMPLEMENTATION_NOTE_PATH.is_file(),
        "IMPLEMENTATION_NOTE_NOT_REGULAR_FILE",
        "identity.implementation_note.file_type",
        "regular_file",
        "not_regular_file",
    )
    observed_implementation_note_sha256 = _sha256(IMPLEMENTATION_NOTE_PATH)
    _require(
        observed_implementation_note_sha256 == args.approved_implementation_note_sha256,
        "IMPLEMENTATION_NOTE_IDENTITY_MISMATCH",
        "identity.implementation_note",
        args.approved_implementation_note_sha256,
        observed_implementation_note_sha256,
    )
    _require(_sha256(PLAN_PATH) == PLAN_SHA256, "PLAN_IDENTITY_MISMATCH", "identity.plan")
    _require(_sha256(SUPPORT_NOTE_PATH) == SUPPORT_NOTE_SHA256, "SUPPORT_NOTE_IDENTITY_MISMATCH", "identity.support_note")
    observed: dict[str, str] = {}
    for relative, expected in FROZEN_FILES.items():
        path = ROOT / relative
        _require(path.is_file(), "FROZEN_FILE_MISSING", f"identity.{relative}", True, False)
        digest = _sha256(path)
        observed[relative] = digest
        _require(digest == expected, "FROZEN_FILE_IDENTITY_MISMATCH", f"identity.{relative}", expected, digest)
    _require(ARTIFACT_PATH.stat().st_size == ARTIFACT_BYTES, "ARTIFACT_BYTES_MISMATCH", "identity.artifact_bytes", ARTIFACT_BYTES, ARTIFACT_PATH.stat().st_size)
    _require(not RESULT_DIR.exists() and not RESULT_DIR.is_symlink(), "VALIDATION_OUTPUT_NOT_FRESH", "identity.result_dir")
    _require(not RESULT_PATH.exists() and not CASE_STATE_PATH.exists(), "VALIDATION_RESULT_NOT_FRESH", "identity.result_paths")
    return {
        "harness_sha256": args.approved_harness_sha256,
        "implementation_note_sha256": observed_implementation_note_sha256,
        "plan_sha256": PLAN_SHA256,
        "support_note_sha256": SUPPORT_NOTE_SHA256,
        "runner_sha256": RUNNER_SHA256,
        "historical_harness_sha256": HISTORICAL_HARNESS_SHA256,
        "wrapper_sha256": WRAPPER_SHA256,
        "artifact_sha256": ARTIFACT_SHA256,
        "frozen_files": observed,
    }


def _load_module(name: str, path: Path) -> ModuleType:
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise ValidationFailure("MODULE_SPEC_FAILURE", f"module.{name}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def _load_primary_authorities() -> Authorities:
    if str(ROOT) not in sys.path:
        sys.path.insert(0, str(ROOT))
    taxonomy = _load_module("semantic_boundary_taxonomy", ROOT / "semantic_boundary_taxonomy.py")
    controller = _load_module("evidence_constrained_explanation_controller_v1", ROOT / "evidence_constrained_explanation_controller_v1.py")
    protocol = _load_module("experimental_protocol_v1", ROOT / "experimental_protocol_v1.py")
    evaluation = _load_module("evaluation_engine_v1", ROOT / "evaluation_engine_v1.py")
    _ = (protocol, evaluation)
    runner = _load_module("run_evidence_constrained_path_tests_v3", RUNNER_PATH)
    historical = _load_module("prospective_rc3_historical_harness_79af", HISTORICAL_HARNESS_PATH)
    return Authorities(
        runner=runner,
        historical=historical,
        controller=controller,
        taxonomy=taxonomy,
    )


def _call_name(node: ast.AST) -> str:
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Attribute):
        prefix = _call_name(node.value)
        return f"{prefix}.{node.attr}" if prefix else node.attr
    return ""


def _named_function(tree: ast.AST, name: str) -> ast.FunctionDef | ast.AsyncFunctionDef:
    matches = [
        node for node in ast.walk(tree)
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name == name
    ]
    _require(len(matches) == 1, "STATIC_FUNCTION_COUNT", f"static.function.{name}", 1, len(matches))
    return matches[0]


def _calls(node: ast.AST) -> list[ast.Call]:
    return [item for item in ast.walk(node) if isinstance(item, ast.Call)]


def _call_names(node: ast.AST) -> list[str]:
    return [_call_name(item.func) for item in _calls(node)]


def _named_class(tree: ast.AST, name: str) -> ast.ClassDef:
    matches = [
        node for node in ast.walk(tree)
        if isinstance(node, ast.ClassDef) and node.name == name
    ]
    _require(len(matches) == 1, "STATIC_CLASS_COUNT", f"static.class.{name}", 1, len(matches))
    return matches[0]


def _concrete_method(class_node: ast.ClassDef, name: str) -> ast.FunctionDef | ast.AsyncFunctionDef:
    matches = [
        node for node in class_node.body
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
        and node.name == name
        and not any(_call_name(decorator).split(".")[-1] == "overload" for decorator in node.decorator_list)
    ]
    _require(
        len(matches) == 1,
        "STATIC_CONCRETE_METHOD_COUNT",
        f"static.class.{class_node.name}.{name}",
        1,
        len(matches),
    )
    return matches[0]


def _parameter_default(
    function: ast.FunctionDef | ast.AsyncFunctionDef,
    parameter: str,
) -> ast.AST | None:
    positional = list(function.args.posonlyargs) + list(function.args.args)
    positional_defaults = [None] * (len(positional) - len(function.args.defaults)) + list(function.args.defaults)
    keyword_defaults = list(function.args.kw_defaults)
    pairs = list(zip(positional, positional_defaults)) + list(zip(function.args.kwonlyargs, keyword_defaults))
    matches = [default for argument, default in pairs if argument.arg == parameter]
    _require(len(matches) == 1, "STATIC_PARAMETER_COUNT", f"static.parameter.{function.name}.{parameter}", 1, len(matches))
    return matches[0]


def _keyword_map(call: ast.Call) -> dict[str, ast.AST]:
    _require(all(keyword.arg is not None for keyword in call.keywords), "STATIC_KWARGS_EXPANSION", "static.call.keywords")
    return {str(keyword.arg): keyword.value for keyword in call.keywords}


def _expression_identity(node: ast.AST) -> str:
    return ast.dump(node, annotate_fields=True, include_attributes=False)


def _expected_expression_identity(source: str) -> str:
    return _expression_identity(ast.parse(source, mode="eval").body)


def _provider_related_call_sites(tree: ast.AST, source_label: str) -> list[dict[str, Any]]:
    tokens = (
        "openai", "llm_complete", "provider", "retry", "cache", "dotenv",
        "require_env", "completions.create", "completions.parse", "send_request",
    )
    sites: list[dict[str, Any]] = []

    class CallSiteVisitor(ast.NodeVisitor):
        def __init__(self) -> None:
            self.scope: list[str] = []

        def visit_ClassDef(self, node: ast.ClassDef) -> None:
            self.scope.append(node.name)
            self.generic_visit(node)
            self.scope.pop()

        def _visit_function(self, node: ast.FunctionDef | ast.AsyncFunctionDef) -> None:
            self.scope.append(node.name)
            self.generic_visit(node)
            self.scope.pop()

        def visit_FunctionDef(self, node: ast.FunctionDef) -> None:
            self._visit_function(node)

        def visit_AsyncFunctionDef(self, node: ast.AsyncFunctionDef) -> None:
            self._visit_function(node)

        def visit_Call(self, node: ast.Call) -> None:
            name = _call_name(node.func)
            if any(token in name.lower() for token in tokens):
                sites.append({
                    "source": source_label,
                    "owner": ".".join(self.scope) or "<module>",
                    "line": node.lineno,
                    "call": name,
                })
            self.generic_visit(node)

    CallSiteVisitor().visit(tree)
    return sorted(sites, key=lambda item: (item["line"], item["owner"], item["call"]))


def _require_fragments(text: str, fragments: tuple[str, ...], path: str) -> None:
    missing = [fragment for fragment in fragments if fragment not in text]
    _require(not missing, "STATIC_SOURCE_PROJECTION_MISSING", path, [], missing)


def _sdk_transport_retry_audit() -> dict[str, Any]:
    openai_client = (ROOT / ".venv/lib/python3.11/site-packages/openai/_client.py").read_text(encoding="utf-8")
    openai_base = (ROOT / ".venv/lib/python3.11/site-packages/openai/_base_client.py").read_text(encoding="utf-8")
    openai_completions = (ROOT / ".venv/lib/python3.11/site-packages/openai/resources/chat/completions/completions.py").read_text(encoding="utf-8")
    httpx_client = (ROOT / ".venv/lib/python3.11/site-packages/httpx/_client.py").read_text(encoding="utf-8")
    httpx_transport = (ROOT / ".venv/lib/python3.11/site-packages/httpx/_transports/default.py").read_text(encoding="utf-8")
    httpcore_connection = (ROOT / ".venv/lib/python3.11/site-packages/httpcore/_async/connection.py").read_text(encoding="utf-8")
    httpcore_pool = (ROOT / ".venv/lib/python3.11/site-packages/httpcore/_async/connection_pool.py").read_text(encoding="utf-8")
    httpcore_http_proxy = (ROOT / ".venv/lib/python3.11/site-packages/httpcore/_async/http_proxy.py").read_text(encoding="utf-8")
    httpcore_socks_proxy = (ROOT / ".venv/lib/python3.11/site-packages/httpcore/_async/socks_proxy.py").read_text(encoding="utf-8")

    openai_client_tree = ast.parse(openai_client, filename="openai/_client.py")
    openai_tree = ast.parse(openai_base, filename="openai/_base_client.py")
    openai_completions_tree = ast.parse(openai_completions, filename="openai/resources/chat/completions/completions.py")
    httpx_client_tree = ast.parse(httpx_client, filename="httpx/_client.py")
    httpx_transport_tree = ast.parse(httpx_transport, filename="httpx/_transports/default.py")
    httpcore_connection_tree = ast.parse(httpcore_connection, filename="httpcore/_async/connection.py")
    httpcore_pool_tree = ast.parse(httpcore_pool, filename="httpcore/_async/connection_pool.py")
    httpcore_http_proxy_tree = ast.parse(httpcore_http_proxy, filename="httpcore/_async/http_proxy.py")
    httpcore_socks_proxy_tree = ast.parse(httpcore_socks_proxy, filename="httpcore/_async/socks_proxy.py")

    openai_async_openai = _named_class(openai_client_tree, "AsyncOpenAI")
    openai_async_openai_init = _concrete_method(openai_async_openai, "__init__")
    openai_async_openai_source = ast.get_source_segment(openai_client, openai_async_openai_init) or ""
    _require_fragments(
        openai_async_openai_source,
        (
            "max_retries: int = DEFAULT_MAX_RETRIES",
            "http_client: httpx.AsyncClient | None = None",
            "max_retries=max_retries",
            "http_client=http_client",
        ),
        "static.retry.openai.AsyncOpenAI_init",
    )

    default_httpx = _named_class(openai_tree, "_DefaultAsyncHttpxClient")
    default_httpx_init = _concrete_method(default_httpx, "__init__")
    default_httpx_source = ast.get_source_segment(openai_base, default_httpx_init) or ""
    _require_fragments(
        default_httpx_source,
        (
            'kwargs.setdefault("timeout", DEFAULT_TIMEOUT)',
            'kwargs.setdefault("limits", DEFAULT_CONNECTION_LIMITS)',
            'kwargs.setdefault("follow_redirects", True)',
            "super().__init__(**kwargs)",
        ),
        "static.retry.openai.default_httpx_client",
    )
    _require("transport" not in default_httpx_source and "retries" not in default_httpx_source, "STATIC_OPENAI_CUSTOM_TRANSPORT", "static.retry.openai.default_httpx_client")

    async_client = _named_class(openai_tree, "AsyncAPIClient")
    async_client_init = _concrete_method(async_client, "__init__")
    async_client_init_source = ast.get_source_segment(openai_base, async_client_init) or ""
    _require_fragments(
        async_client_init_source,
        (
            "max_retries=max_retries",
            "self._client = http_client or AsyncHttpxClientWrapper(",
            "base_url=base_url",
            "timeout=cast(Timeout, timeout)",
        ),
        "static.retry.openai.AsyncAPIClient_init",
    )
    _require("transport=" not in async_client_init_source, "STATIC_OPENAI_TRANSPORT_OVERRIDE", "static.retry.openai.AsyncAPIClient_init")

    base_client = _named_class(openai_tree, "BaseClient")
    base_client_init = _concrete_method(base_client, "__init__")
    base_client_init_source = ast.get_source_segment(openai_base, base_client_init) or ""
    _require_fragments(
        base_client_init_source,
        (
            "max_retries: int = DEFAULT_MAX_RETRIES",
            "self.max_retries = max_retries",
        ),
        "static.retry.openai.BaseClient_init",
    )

    async_request = _concrete_method(async_client, "request")
    async_request_source = ast.get_source_segment(openai_base, async_request) or ""
    _require_fragments(
        async_request_source,
        (
            "max_retries = input_options.get_max_retries(self.max_retries)",
            "for retries_taken in range(max_retries + 1):",
            "remaining_retries = max_retries - retries_taken",
            "if remaining_retries > 0:",
            "if remaining_retries > 0 and self._should_retry(err.response):",
        ),
        "static.retry.openai_async_request",
    )

    async_completions = _named_class(openai_completions_tree, "AsyncCompletions")
    async_create = _concrete_method(async_completions, "create")
    async_create_source = ast.get_source_segment(openai_completions, async_create) or ""
    _require("max_retries" not in async_create_source, "STATIC_OPENAI_REQUEST_RETRY_OVERRIDE", "static.retry.openai.chat_create")
    _require(_call_names(async_create).count("self._post") == 1, "STATIC_OPENAI_POST_COUNT", "static.retry.openai.chat_create", 1, _call_names(async_create).count("self._post"))

    httpx_async_client = _named_class(httpx_client_tree, "AsyncClient")
    httpx_async_init = _concrete_method(httpx_async_client, "__init__")
    transport_default = _parameter_default(httpx_async_init, "transport")
    _require(isinstance(transport_default, ast.Constant) and transport_default.value is None, "STATIC_HTTPX_CLIENT_TRANSPORT_DEFAULT", "static.retry.httpx.client.transport")
    httpx_init_transport = _concrete_method(httpx_async_client, "_init_transport")
    httpx_init_proxy_transport = _concrete_method(httpx_async_client, "_init_proxy_transport")
    for method, label in (
        (httpx_init_transport, "direct"),
        (httpx_init_proxy_transport, "proxy"),
    ):
        constructor_calls = [call for call in _calls(method) if _call_name(call.func) == "AsyncHTTPTransport"]
        _require(len(constructor_calls) == 1, "STATIC_HTTPX_TRANSPORT_CONSTRUCTOR_COUNT", f"static.retry.httpx.client.{label}", 1, len(constructor_calls))
        _require("retries" not in _keyword_map(constructor_calls[0]), "STATIC_HTTPX_TRANSPORT_RETRY_OVERRIDE", f"static.retry.httpx.client.{label}")

    async_transport = _named_class(httpx_transport_tree, "AsyncHTTPTransport")
    transport_init = _concrete_method(async_transport, "__init__")
    transport_source = ast.get_source_segment(httpx_transport, transport_init) or ""
    _require_fragments(
        transport_source,
        (
            "retries: int = 0",
            "httpcore.AsyncConnectionPool(",
            "retries=retries",
            "httpcore.AsyncHTTPProxy(",
            "httpcore.AsyncSOCKSProxy(",
        ),
        "static.retry.httpx.transport",
    )
    transport_retry_default = _parameter_default(transport_init, "retries")
    _require(isinstance(transport_retry_default, ast.Constant) and transport_retry_default.value == 0, "STATIC_HTTPX_TRANSPORT_RETRY_DEFAULT", "static.retry.httpx.transport.default")
    pool_calls = [call for call in _calls(transport_init) if _call_name(call.func) == "httpcore.AsyncConnectionPool"]
    _require(len(pool_calls) == 1 and _call_name(_keyword_map(pool_calls[0])["retries"]) == "retries", "STATIC_HTTPX_POOL_RETRY_PROPAGATION", "static.retry.httpx.pool")
    for constructor in ("httpcore.AsyncHTTPProxy", "httpcore.AsyncSOCKSProxy"):
        proxy_calls = [call for call in _calls(transport_init) if _call_name(call.func) == constructor]
        _require(len(proxy_calls) == 1, "STATIC_HTTPX_PROXY_CONSTRUCTOR_COUNT", f"static.retry.httpx.{constructor}", 1, len(proxy_calls))
        _require("retries" not in _keyword_map(proxy_calls[0]), "STATIC_HTTPX_PROXY_RETRY_OVERRIDE", f"static.retry.httpx.{constructor}")

    connection_class = _named_class(httpcore_connection_tree, "AsyncHTTPConnection")
    connection_init = _concrete_method(connection_class, "__init__")
    connection_connect = _concrete_method(connection_class, "_connect")
    connection_init_source = ast.get_source_segment(httpcore_connection, connection_init) or ""
    connection_connect_source = ast.get_source_segment(httpcore_connection, connection_connect) or ""
    _require_fragments(connection_init_source, ("retries: int = 0", "self._retries = retries"), "static.retry.httpcore.connection_init")
    connection_retry_default = _parameter_default(connection_init, "retries")
    _require(isinstance(connection_retry_default, ast.Constant) and connection_retry_default.value == 0, "STATIC_HTTPCORE_CONNECTION_RETRY_DEFAULT", "static.retry.httpcore.connection_default")
    _require_fragments(
        connection_connect_source,
        ("retries_left = self._retries", "if retries_left <= 0:", "retries_left -= 1"),
        "static.retry.httpcore.connection_connect",
    )

    pool_class = _named_class(httpcore_pool_tree, "AsyncConnectionPool")
    pool_init = _concrete_method(pool_class, "__init__")
    pool_source = ast.get_source_segment(httpcore_pool, pool_init) or ""
    _require_fragments(pool_source, ("retries: int = 0", "self._retries = retries"), "static.retry.httpcore.pool_init")
    pool_retry_default = _parameter_default(pool_init, "retries")
    _require(isinstance(pool_retry_default, ast.Constant) and pool_retry_default.value == 0, "STATIC_HTTPCORE_POOL_RETRY_DEFAULT", "static.retry.httpcore.pool_default")
    _require("retries=self._retries" in httpcore_pool, "STATIC_HTTPCORE_RETRY_PROPAGATION", "static.retry.httpcore.pool_propagation")

    for source, tree, class_name, label in (
        (httpcore_http_proxy, httpcore_http_proxy_tree, "AsyncHTTPProxy", "http_proxy"),
        (httpcore_socks_proxy, httpcore_socks_proxy_tree, "AsyncSOCKSProxy", "socks_proxy"),
    ):
        proxy_class = _named_class(tree, class_name)
        proxy_init = _concrete_method(proxy_class, "__init__")
        proxy_source = ast.get_source_segment(source, proxy_init) or ""
        proxy_retry_default = _parameter_default(proxy_init, "retries")
        _require(isinstance(proxy_retry_default, ast.Constant) and proxy_retry_default.value == 0, "STATIC_HTTPCORE_PROXY_RETRY_DEFAULT", f"static.retry.httpcore.{label}.default")
        _require_fragments(proxy_source, ("retries: int = 0", "retries=retries"), f"static.retry.httpcore.{label}")

    return {
        "openai_explicit_max_retries": 0,
        "openai_request_override_available_on_frozen_chat_create": False,
        "openai_retry_loop_iterations_when_max_retries_zero": 1,
        "openai_remaining_retries_when_max_retries_zero": 0,
        "openai_default_http_client_selected": True,
        "openai_custom_transport_selected": False,
        "httpx_client_transport_argument": None,
        "httpx_async_transport_default_retries": 0,
        "httpcore_async_pool_default_retries": 0,
        "httpcore_async_connection_default_retries": 0,
        "httpcore_async_http_proxy_default_retries": 0,
        "httpcore_async_socks_proxy_default_retries": 0,
        "transport_retry_route": "all_direct_http_https_and_socks_transport_routes_resolve_to_zero",
    }


def _static_source(authorities: Authorities) -> dict[str, Any]:
    runner_text = RUNNER_PATH.read_text(encoding="utf-8")
    wrapper_text = WRAPPER_PATH.read_text(encoding="utf-8")
    runner_tree = ast.parse(runner_text, filename=str(RUNNER_PATH))
    wrapper_tree = ast.parse(wrapper_text, filename=str(WRAPPER_PATH))
    llm_rc1 = _named_function(runner_tree, "llm_complete_rc1")
    run_records = _named_function(runner_tree, "run_records")
    async_main = _named_function(runner_tree, "async_main")
    parse_args = _named_function(runner_tree, "parse_args")
    validate_preflight = _named_function(runner_tree, "validate_rc1_preflight")
    resolve_version = _named_function(runner_tree, "resolve_occurrence_polarity_contract_version")
    llm_legacy = _named_function(runner_tree, "llm_complete")
    wrapper_fn = _named_function(wrapper_tree, "openai_complete_rc_uncached_no_retry")

    seam_locations: list[int] = []
    for node in ast.walk(runner_tree):
        if isinstance(node, ast.arg) and node.arg == "_validation_provider_invoke_once":
            seam_locations.append(node.lineno)
        elif isinstance(node, ast.Name) and node.id == "_validation_provider_invoke_once":
            seam_locations.append(node.lineno)
    _require(len(seam_locations) == 3, "STATIC_SEAM_COUNT", "static.seam.count", 3, len(seam_locations))
    _require(
        all(llm_rc1.lineno <= line <= (llm_rc1.end_lineno or llm_rc1.lineno) for line in seam_locations),
        "STATIC_SEAM_PROPAGATION",
        "static.seam.scope",
    )
    for function in (parse_args, run_records, async_main):
        _require(
            "_validation_provider_invoke_once" not in ast.get_source_segment(runner_text, function),
            "STATIC_SEAM_ENTRY_PROPAGATION",
            f"static.seam.{function.name}",
        )
    llm_rc1_source = ast.get_source_segment(runner_text, llm_rc1) or ""
    _require_fragments(
        llm_rc1_source,
        (
            "if _validation_provider_invoke_once is None:",
            "returned_object = await openai_complete_rc_uncached_no_retry(",
            "else:\n                    returned_object = await _validation_provider_invoke_once()",
        ),
        "static.llm_complete_rc1.invoke_branch",
    )

    invoke_once_functions = [
        node for node in llm_rc1.body
        if isinstance(node, ast.AsyncFunctionDef) and node.name == "invoke_once"
    ]
    _require(len(invoke_once_functions) == 1, "STATIC_THUNK_FUNCTION_COUNT", "static.llm_complete_rc1.invoke_once", 1, len(invoke_once_functions))
    invoke_once = invoke_once_functions[0]
    _require(len(invoke_once.body) >= 5, "STATIC_THUNK_BODY_LENGTH", "static.llm_complete_rc1.invoke_once.body")

    second_call_guard = invoke_once.body[0]
    _require(
        isinstance(second_call_guard, ast.If)
        and _expression_identity(second_call_guard.test) == _expected_expression_identity('thunk_state["invocation_count"] != 0')
        and len(second_call_guard.body) == 1
        and isinstance(second_call_guard.body[0], ast.Raise),
        "STATIC_THUNK_SECOND_CALL_GUARD_FIRST",
        "static.llm_complete_rc1.invoke_once.second_call_guard",
    )
    invocation_assignment = invoke_once.body[1]
    outcome_assignment = invoke_once.body[2]
    _require(
        isinstance(invocation_assignment, ast.Assign)
        and len(invocation_assignment.targets) == 1
        and isinstance(invocation_assignment.targets[0], ast.Subscript)
        and isinstance(invocation_assignment.targets[0].value, ast.Name)
        and invocation_assignment.targets[0].value.id == "thunk_state"
        and isinstance(invocation_assignment.targets[0].slice, ast.Constant)
        and invocation_assignment.targets[0].slice.value == "invocation_count"
        and _expression_identity(invocation_assignment.value) == _expected_expression_identity("1"),
        "STATIC_THUNK_INVOCATION_ASSIGNMENT_ORDER",
        "static.llm_complete_rc1.invoke_once.invocation_assignment",
    )
    _require(
        isinstance(outcome_assignment, ast.Assign)
        and len(outcome_assignment.targets) == 1
        and isinstance(outcome_assignment.targets[0], ast.Subscript)
        and isinstance(outcome_assignment.targets[0].value, ast.Name)
        and outcome_assignment.targets[0].value.id == "thunk_state"
        and isinstance(outcome_assignment.targets[0].slice, ast.Constant)
        and outcome_assignment.targets[0].slice.value == "outcome"
        and _expression_identity(outcome_assignment.value) == _expected_expression_identity('"invoking"'),
        "STATIC_THUNK_OUTCOME_ASSIGNMENT_ORDER",
        "static.llm_complete_rc1.invoke_once.outcome_assignment",
    )
    invoke_try = invoke_once.body[3]
    _require(isinstance(invoke_try, ast.Try) and len(invoke_try.body) == 2, "STATIC_THUNK_TRY_SHAPE", "static.llm_complete_rc1.invoke_once.try")
    begin_statement = invoke_try.body[0]
    timeout_statement = invoke_try.body[1]
    _require(
        isinstance(begin_statement, ast.Expr)
        and isinstance(begin_statement.value, ast.Call)
        and _call_name(begin_statement.value.func) == "observation_state.begin_provider_attempt",
        "STATIC_THUNK_BEGIN_BEFORE_TIMEOUT",
        "static.llm_complete_rc1.invoke_once.begin",
    )
    _require(
        isinstance(timeout_statement, ast.AsyncWith)
        and len(timeout_statement.items) == 1
        and isinstance(timeout_statement.items[0].context_expr, ast.Call)
        and _call_name(timeout_statement.items[0].context_expr.func) == "asyncio.timeout"
        and len(timeout_statement.body) == 1
        and isinstance(timeout_statement.body[0], ast.If),
        "STATIC_THUNK_TIMEOUT_PARENT",
        "static.llm_complete_rc1.invoke_once.timeout",
    )
    selected_invoke = timeout_statement.body[0]
    _require(
        _expression_identity(selected_invoke.test) == _expected_expression_identity("_validation_provider_invoke_once is None")
        and len(selected_invoke.body) == 1
        and len(selected_invoke.orelse) == 1,
        "STATIC_THUNK_SELECTED_INVOKE_BRANCH",
        "static.llm_complete_rc1.invoke_once.selected_invoke",
    )
    real_invoke_statement = selected_invoke.body[0]
    fake_invoke_statement = selected_invoke.orelse[0]
    _require(
        isinstance(real_invoke_statement, ast.Assign)
        and isinstance(real_invoke_statement.value, ast.Await)
        and isinstance(real_invoke_statement.value.value, ast.Call)
        and _call_name(real_invoke_statement.value.value.func) == "openai_complete_rc_uncached_no_retry"
        and sum(isinstance(node, ast.Await) for node in ast.walk(real_invoke_statement)) == 1,
        "STATIC_THUNK_REAL_AWAIT_SHAPE",
        "static.llm_complete_rc1.invoke_once.real",
    )
    _require(
        isinstance(fake_invoke_statement, ast.Assign)
        and isinstance(fake_invoke_statement.value, ast.Await)
        and isinstance(fake_invoke_statement.value.value, ast.Call)
        and _call_name(fake_invoke_statement.value.value.func) == "_validation_provider_invoke_once"
        and sum(isinstance(node, ast.Await) for node in ast.walk(fake_invoke_statement)) == 1,
        "STATIC_THUNK_FAKE_AWAIT_SHAPE",
        "static.llm_complete_rc1.invoke_once.fake",
    )

    provider_envelope_branches = [
        node for node in llm_rc1.body
        if isinstance(node, ast.If)
        and _expression_identity(node.test) == _expected_expression_identity("provider_call_envelope is None")
    ]
    _require(len(provider_envelope_branches) == 1, "STATIC_ENVELOPE_BRANCH_COUNT", "static.llm_complete_rc1.envelope", 1, len(provider_envelope_branches))
    provider_envelope_branch = provider_envelope_branches[0]
    envelope_tries = [node for node in provider_envelope_branch.orelse if isinstance(node, ast.Try)]
    _require(len(envelope_tries) == 1 and len(envelope_tries[0].handlers) == 1, "STATIC_ENVELOPE_TRY_SHAPE", "static.llm_complete_rc1.envelope.try")
    envelope_handler = envelope_tries[0].handlers[0]
    raised_state_branches = [
        node for node in envelope_handler.body
        if isinstance(node, ast.If)
        and _expression_identity(node.test) == _expected_expression_identity('outcome == "raised"')
    ]
    _require(len(raised_state_branches) == 1, "STATIC_ENVELOPE_RAISED_STATE_COUNT", "static.llm_complete_rc1.envelope.raised", 1, len(raised_state_branches))
    exception_identity_checks = [
        node for node in raised_state_branches[0].body
        if isinstance(node, ast.If)
        and _expression_identity(node.test) == _expected_expression_identity('envelope_exc is thunk_state["raised_base_exception"]')
    ]
    _require(len(exception_identity_checks) == 1, "STATIC_ENVELOPE_EXCEPTION_IDENTITY_COUNT", "static.llm_complete_rc1.envelope.exception_identity", 1, len(exception_identity_checks))
    return_identity_checks = [
        node for node in provider_envelope_branch.orelse
        if isinstance(node, ast.If)
        and _expression_identity(node.test) == _expected_expression_identity('envelope_result is not thunk_state["returned_object"]')
    ]
    _require(len(return_identity_checks) == 1, "STATIC_ENVELOPE_RETURN_IDENTITY_COUNT", "static.llm_complete_rc1.envelope.return_identity", 1, len(return_identity_checks))
    complete_sample_statements = [
        node for node in llm_rc1.body
        if isinstance(node, ast.Expr)
        and isinstance(node.value, ast.Call)
        and _call_name(node.value.func) == "observation_state.complete_sample"
    ]
    complete_sample_calls = [
        call for call in _calls(llm_rc1)
        if _call_name(call.func) == "observation_state.complete_sample"
    ]
    _require(
        len(complete_sample_statements) == 1
        and len(complete_sample_calls) == 1
        and llm_rc1.body[-2] is complete_sample_statements[0]
        and isinstance(llm_rc1.body[-1], ast.Return)
        and isinstance(llm_rc1.body[-1].value, ast.Name)
        and llm_rc1.body[-1].value.id == "content",
        "STATIC_COMPLETE_SAMPLE_SUCCESS_TAIL",
        "static.llm_complete_rc1.complete_sample",
    )
    complete_sample_statement = complete_sample_statements[0]
    _require(
        second_call_guard.lineno < invocation_assignment.lineno < outcome_assignment.lineno < begin_statement.lineno < timeout_statement.lineno
        and exception_identity_checks[0].lineno < complete_sample_statement.lineno
        and return_identity_checks[0].lineno < complete_sample_statement.lineno,
        "STATIC_THUNK_AND_IDENTITY_NODE_ORDER",
        "static.llm_complete_rc1.node_order",
    )

    rc1_names = _call_names(llm_rc1)
    _require(
        rc1_names.count("openai_complete_rc_uncached_no_retry") == 1,
        "STATIC_REAL_WRAPPER_COUNT",
        "static.llm_complete_rc1.real_wrapper",
        1,
        rc1_names.count("openai_complete_rc_uncached_no_retry"),
    )
    _require("openai_complete_if_cache" not in rc1_names, "STATIC_CACHE_IN_RC1", "static.llm_complete_rc1.cache")
    _require("openai_complete_if_cache" in _call_names(llm_legacy), "STATIC_LEGACY_ROUTE_MISSING", "static.llm_complete.legacy_cache")

    flag_definitions: dict[str, dict[str, str]] = {}
    for call in _calls(parse_args):
        if (
            _call_name(call.func) == "parser.add_argument"
            and call.args
            and isinstance(call.args[0], ast.Constant)
            and isinstance(call.args[0].value, str)
        ):
            keywords = _keyword_map(call)
            flag_definitions[call.args[0].value] = {
                key: ast.unparse(keywords[key])
                for key in ("action", "type", "default")
                if key in keywords
            }
    expected_route_flags = {
        "--final-method-convergence-mode": {"action": "'store_true'"},
        "--final-method-rc1-protocol": {"action": "'store_true'"},
        "--final-method-rc2-acceptance-contract": {"action": "'store_true'"},
        "--final-method-rc3-occurrence-polarity-contract": {"action": "'store_true'"},
        "--dry-run": {"action": "'store_true'"},
        "--retry-on-invalid-ids": {"action": "'store_true'"},
        "--max-id-retry": {"type": "int", "default": "1"},
        "--concurrency": {"type": "int", "default": "1"},
        "--skip-dotenv": {"action": "'store_true'"},
        "--disable-validation-layer": {"action": "'store_true'"},
    }
    observed_route_flags = {flag: flag_definitions.get(flag) for flag in expected_route_flags}
    _require(observed_route_flags == expected_route_flags, "STATIC_ROUTE_FLAGS", "static.parse_args.flags", expected_route_flags, observed_route_flags)

    preflight_source = ast.get_source_segment(runner_text, validate_preflight) or ""
    _require_fragments(
        preflight_source,
        (
            "if not args.final_method_rc1_protocol:",
            '"final_method_convergence_mode": not args.final_method_convergence_mode',
            '"dry_run": args.dry_run',
            '"retry_on_invalid_ids": args.retry_on_invalid_ids',
            '"max_id_retry": args.max_id_retry != 0',
            '"concurrency": args.concurrency != 1',
            '"skip_dotenv": not args.skip_dotenv',
            '"disable_validation_layer": not args.disable_validation_layer',
            "observed_order != FINAL_METHOD_RC1_HOLD7_ORDER",
        ),
        "static.validate_rc1_preflight",
    )
    incompatible_assignments = [
        node for node in ast.walk(validate_preflight)
        if isinstance(node, ast.Assign)
        and any(isinstance(target, ast.Name) and target.id == "incompatible_flags" for target in node.targets)
    ]
    _require(len(incompatible_assignments) == 1, "STATIC_PREFLIGHT_CONSTRAINT_ASSIGNMENT", "static.validate_rc1_preflight.incompatible_flags", 1, len(incompatible_assignments))
    incompatible_dict = incompatible_assignments[0].value
    _require(isinstance(incompatible_dict, ast.Dict), "STATIC_PREFLIGHT_CONSTRAINT_TYPE", "static.validate_rc1_preflight.incompatible_flags")
    observed_constraints = {
        key.value: _expression_identity(value)
        for key, value in zip(incompatible_dict.keys, incompatible_dict.values)
        if isinstance(key, ast.Constant) and isinstance(key.value, str)
    }
    expected_constraint_sources = {
        "final_method_convergence_mode": "not args.final_method_convergence_mode",
        "dry_run": "args.dry_run",
        "retry_on_invalid_ids": "args.retry_on_invalid_ids",
        "max_id_retry": "args.max_id_retry != 0",
        "promptfix_targeted_v3_1": "args.promptfix_targeted_v3_1",
        "promptfix_micro_v3_1": "args.promptfix_micro_v3_1",
        "promptfix_micro_v3_1_v2": "args.promptfix_micro_v3_1_v2",
        "promptfix_micro_v3_1_v3": "args.promptfix_micro_v3_1_v3",
        "evidence_traceability_gate_v3_1": "args.evidence_traceability_gate_v3_1",
        "v3_2_canonicalize_semantic_fails": "args.v3_2_canonicalize_semantic_fails",
        "v3_2_use_bounded_skeleton_template": "args.v3_2_use_bounded_skeleton_template",
        "v3_2_rollback_cherry_pick": "args.v3_2_rollback_cherry_pick",
        "v3_3_boundary_aware_canonicalization": "args.v3_3_boundary_aware_canonicalization",
        "v3_3_boundary_canonicalization_audit": "args.v3_3_boundary_canonicalization_audit",
        "v3_4_use_conservative_skeleton_template": "args.v3_4_use_conservative_skeleton_template",
        "enable_stability_controller": "args.enable_stability_controller",
        "stability_runs": "args.stability_runs != 1",
        "concurrency": "args.concurrency != 1",
        "skip_dotenv": "not args.skip_dotenv",
        "disable_validation_layer": "not args.disable_validation_layer",
    }
    expected_constraints = {
        name: _expected_expression_identity(source)
        for name, source in expected_constraint_sources.items()
    }
    _require(observed_constraints == expected_constraints, "STATIC_PREFLIGHT_CONSTRAINT_MAP", "static.validate_rc1_preflight.constraints", expected_constraints, observed_constraints)

    route = FROZEN_ROUTE_BINDINGS
    frozen_preflight_failures = [
        name for name in expected_constraint_sources
        if (
            (name == "final_method_convergence_mode" and not route[name])
            or (name == "max_id_retry" and route[name] != 0)
            or (name == "stability_runs" and route[name] != 1)
            or (name == "concurrency" and route[name] != 1)
            or (name in {"skip_dotenv", "disable_validation_layer"} and not route[name])
            or (
                name not in {
                    "final_method_convergence_mode", "max_id_retry", "stability_runs",
                    "concurrency", "skip_dotenv", "disable_validation_layer",
                }
                and bool(route[name])
            )
        )
    ]
    _require(not frozen_preflight_failures, "STATIC_FROZEN_PREFLIGHT_FAILURE", "static.frozen_route.preflight", [], frozen_preflight_failures)
    _require(route["final_method_rc1_protocol"] is True, "STATIC_FROZEN_RC1_DISABLED", "static.frozen_route.rc1")
    _require(route["final_method_rc2_acceptance_contract"] is True, "STATIC_FROZEN_RC2_DISABLED", "static.frozen_route.rc2")
    _require(route["final_method_rc3_occurrence_polarity_contract"] is True, "STATIC_FROZEN_RC3_DISABLED", "static.frozen_route.rc3")
    version_source = ast.get_source_segment(runner_text, resolve_version) or ""
    _require_fragments(
        version_source,
        (
            "if args.final_method_rc3_occurrence_polarity_contract:",
            "if not args.final_method_rc2_acceptance_contract:",
            "return RC3_OCCURRENCE_POLARITY_CONTRACT_VERSION",
        ),
        "static.resolve_occurrence_version",
    )

    run_records_source = ast.get_source_segment(runner_text, run_records) or ""
    _require_fragments(
        run_records_source,
        (
            'raise RuntimeError("RC1 pre-provider validation failed")',
            "elif dry_run:",
            "elif rc1_protocol is not None:",
            "raw_alias_answer = await llm_complete_rc1(",
            "raw_alias_answer = await llm_complete(prompt)",
            "retry_attempts = 0",
            "citation_retry_effective_enabled = False",
        ),
        "static.run_records.route",
    )
    route_roots = [
        node for node in ast.walk(run_records)
        if isinstance(node, ast.If)
        and ast.unparse(node.test) == "citation_alias_map.construction_errors"
    ]
    candidate_chains: list[list[ast.If]] = []
    for root in route_roots:
        chain = [root]
        cursor = root
        while len(cursor.orelse) == 1 and isinstance(cursor.orelse[0], ast.If):
            cursor = cursor.orelse[0]
            chain.append(cursor)
        if [ast.unparse(item.test) for item in chain] == [
            "citation_alias_map.construction_errors",
            "prompt_global_id_leakage_terms",
            "dry_run",
            "rc1_protocol is not None",
        ]:
            candidate_chains.append(chain)
    _require(len(candidate_chains) == 1, "STATIC_ROUTE_CHAIN_COUNT", "static.run_records.provider_chain", 1, len(candidate_chains))
    route_chain = candidate_chains[0]
    pre_provider_guards = [
        node for node in ast.walk(run_records)
        if isinstance(node, ast.If)
        and ast.unparse(node.test).startswith("rc1_protocol is not None and ")
        and any(isinstance(statement, ast.Raise) for statement in node.body)
    ]
    _require(len(pre_provider_guards) == 1, "STATIC_PRE_PROVIDER_GUARD_COUNT", "static.run_records.pre_provider_guard", 1, len(pre_provider_guards))
    _require(pre_provider_guards[0].lineno < route_chain[0].lineno, "STATIC_PRE_PROVIDER_GUARD_ORDER", "static.run_records.pre_provider_guard.order")
    dry_run_if = route_chain[2]
    route_if = route_chain[3]
    dry_names = [name for item in dry_run_if.body for name in _call_names(item)]
    body_names = [name for item in route_if.body for name in _call_names(item)]
    else_names = [name for item in route_if.orelse for name in _call_names(item)]
    _require(not any(name in {"llm_complete", "llm_complete_rc1", "openai_complete_if_cache", "openai_complete_rc_uncached_no_retry"} for name in dry_names), "STATIC_DRY_RUN_PROVIDER_CALL", "static.run_records.dry_run")
    _require(body_names.count("llm_complete_rc1") == 1, "STATIC_RC1_ROUTE_TARGET", "static.run_records.rc1_body", 1, body_names.count("llm_complete_rc1"))
    _require(else_names.count("llm_complete") == 1, "STATIC_LEGACY_ROUTE_TARGET", "static.run_records.rc1_else", 1, else_names.count("llm_complete"))
    _require("llm_complete" not in body_names, "STATIC_LEGACY_REACHABLE", "static.run_records.rc1_body")
    _require("llm_complete_rc1" not in else_names, "STATIC_RC1_REACHABLE_FROM_LEGACY", "static.run_records.rc1_else")
    run_record_call_names = _call_names(run_records)
    _require(run_record_call_names.count("llm_complete_rc1") == 1, "STATIC_RC1_GENERATION_SITE_COUNT", "static.run_records.llm_complete_rc1", 1, run_record_call_names.count("llm_complete_rc1"))
    _require(run_record_call_names.count("llm_complete") == 1, "STATIC_LEGACY_GENERATION_SITE_COUNT", "static.run_records.llm_complete", 1, run_record_call_names.count("llm_complete"))
    _require(run_record_call_names.count("openai_complete_rc_uncached_no_retry") == 0, "STATIC_RUN_RECORDS_WRAPPER_BYPASS", "static.run_records.wrapper")

    protocol_assignments = [
        node for node in ast.walk(async_main)
        if isinstance(node, ast.Assign)
        and any(isinstance(target, ast.Name) and target.id == "rc1_protocol" for target in node.targets)
    ]
    _require(len(protocol_assignments) == 1, "STATIC_PROTOCOL_ASSIGNMENT_COUNT", "static.async_main.protocol", 1, len(protocol_assignments))
    protocol_value = protocol_assignments[0].value
    _require(isinstance(protocol_value, ast.IfExp), "STATIC_PROTOCOL_ASSIGNMENT_TYPE", "static.async_main.protocol")
    _require(ast.unparse(protocol_value.test) == "args.final_method_rc1_protocol", "STATIC_PROTOCOL_CONDITION", "static.async_main.protocol.condition")
    _require(isinstance(protocol_value.body, ast.Call) and _call_name(protocol_value.body.func) == "build_rc1_generation_protocol", "STATIC_PROTOCOL_CONSTRUCTOR", "static.async_main.protocol.body")
    _require(isinstance(protocol_value.orelse, ast.Constant) and protocol_value.orelse.value is None, "STATIC_PROTOCOL_DISABLED_VALUE", "static.async_main.protocol.else")
    async_call_lines = {
        name: [call.lineno for call in _calls(async_main) if _call_name(call.func) == name]
        for name in (
            "parse_args",
            "resolve_occurrence_polarity_contract_version",
            "validate_rc1_preflight",
            "build_rc1_generation_protocol",
            "run_records",
        )
    }
    _require(all(len(lines) == 1 for lines in async_call_lines.values()), "STATIC_ASYNC_ROUTE_CALL_COUNT", "static.async_main.route_calls", {key: 1 for key in async_call_lines}, {key: len(value) for key, value in async_call_lines.items()})
    ordered_lines = [async_call_lines[name][0] for name in (
        "parse_args",
        "resolve_occurrence_polarity_contract_version",
        "validate_rc1_preflight",
        "build_rc1_generation_protocol",
        "run_records",
    )]
    _require(ordered_lines == sorted(ordered_lines), "STATIC_ASYNC_ROUTE_ORDER", "static.async_main.route_order", sorted(ordered_lines), ordered_lines)
    run_records_calls = [call for call in _calls(async_main) if _call_name(call.func) == "run_records"]
    _require(len(run_records_calls) == 1, "STATIC_ASYNC_RUN_RECORDS_COUNT", "static.async_main.run_records", 1, len(run_records_calls))
    run_records_keywords = {name: ast.unparse(value) for name, value in _keyword_map(run_records_calls[0]).items()}
    expected_run_records_bindings = {
        "dry_run": "args.dry_run",
        "retry_on_invalid_ids": "args.retry_on_invalid_ids",
        "max_id_retry": "max_id_retry",
        "final_method_convergence_mode": "args.final_method_convergence_mode",
        "rc1_protocol": "rc1_protocol",
        "final_method_rc2_acceptance_contract": "args.final_method_rc2_acceptance_contract",
        "occurrence_polarity_contract_version": "occurrence_polarity_contract_version",
        "provider_call_envelope": "provider_call_envelope",
    }
    observed_run_records_bindings = {
        name: run_records_keywords.get(name)
        for name in expected_run_records_bindings
    }
    _require(observed_run_records_bindings == expected_run_records_bindings, "STATIC_ASYNC_RUN_RECORDS_BINDINGS", "static.async_main.run_records.bindings", expected_run_records_bindings, observed_run_records_bindings)
    async_source = ast.get_source_segment(runner_text, async_main) or ""
    _require_fragments(
        async_source,
        (
            "if args.final_method_rc1_protocol",
            "if not args.dry_run:",
            "require_rc1_provider_inputs()",
            "rc1_protocol=rc1_protocol",
            "occurrence_polarity_contract_version=occurrence_polarity_contract_version",
        ),
        "static.async_main.route",
    )
    frozen_protocol_constructed = bool(route["final_method_rc1_protocol"])
    frozen_generation_branch = (
        "dry_run"
        if route["dry_run"]
        else "llm_complete_rc1"
        if frozen_protocol_constructed
        else "llm_complete"
    )
    _require(frozen_generation_branch == "llm_complete_rc1", "STATIC_FROZEN_GENERATION_BRANCH", "static.frozen_route.generation", "llm_complete_rc1", frozen_generation_branch)
    frozen_occurrence_version = (
        "RC3_OCCURRENCE_POLARITY_CONTRACT_VERSION"
        if route["final_method_rc3_occurrence_polarity_contract"] and route["final_method_rc2_acceptance_contract"]
        else "not_rc3"
    )
    _require(frozen_occurrence_version == "RC3_OCCURRENCE_POLARITY_CONTRACT_VERSION", "STATIC_FROZEN_OCCURRENCE_VERSION", "static.frozen_route.occurrence_version")

    _require(not wrapper_fn.decorator_list, "STATIC_WRAPPER_DECORATOR", "static.wrapper.decorators", [], [ast.unparse(x) for x in wrapper_fn.decorator_list])
    wrapper_names = _call_names(wrapper_fn)
    _require(wrapper_names.count("AsyncOpenAI") == 1, "STATIC_SDK_CLIENT_COUNT", "static.wrapper.AsyncOpenAI", 1, wrapper_names.count("AsyncOpenAI"))
    _require(wrapper_names.count("client.chat.completions.create") == 1, "STATIC_OUTBOUND_CREATE_COUNT", "static.wrapper.create", 1, wrapper_names.count("client.chat.completions.create"))
    _require(not any("cache" in name.lower() or name == "retry" for name in wrapper_names), "STATIC_WRAPPER_RETRY_CACHE", "static.wrapper.calls")
    client_calls = [call for call in _calls(wrapper_fn) if _call_name(call.func) == "AsyncOpenAI"]
    _require(len(client_calls) == 1, "STATIC_SDK_CLIENT_SITE_COUNT", "static.wrapper.AsyncOpenAI.site", 1, len(client_calls))
    client_keywords = _keyword_map(client_calls[0])
    max_retry_values = [
        keyword.value.value for call in client_calls for keyword in call.keywords
        if keyword.arg == "max_retries" and isinstance(keyword.value, ast.Constant)
    ]
    _require(max_retry_values == [0], "STATIC_SDK_RETRY", "static.wrapper.max_retries", [0], max_retry_values)
    _require("http_client" not in client_keywords, "STATIC_WRAPPER_CUSTOM_HTTP_CLIENT", "static.wrapper.http_client")

    retry_audit = _sdk_transport_retry_audit()

    code_path = Path(authorities.runner.openai_complete_rc_uncached_no_retry.__code__.co_filename).resolve()
    _require(code_path == WRAPPER_PATH.resolve(), "STATIC_WRAPPER_COFILENAME", "static.wrapper.co_filename", str(WRAPPER_PATH.resolve()), str(code_path))
    _require(code_path.is_file() and not code_path.is_symlink(), "STATIC_WRAPPER_FILE_TYPE", "static.wrapper.file_type")
    _require(_sha256(code_path) == WRAPPER_SHA256, "STATIC_WRAPPER_HASH", "static.wrapper.sha256", WRAPPER_SHA256, _sha256(code_path))

    runner_provider_sites = _provider_related_call_sites(runner_tree, "runner")
    wrapper_provider_sites = _provider_related_call_sites(wrapper_tree, "wrapper")
    outbound_sites = [site for site in wrapper_provider_sites if site["call"].endswith(".chat.completions.create")]
    outbound_owners = [site["owner"] for site in outbound_sites]
    _require(outbound_owners == ["openai_complete_if_cache", "openai_complete_rc_uncached_no_retry"], "STATIC_OUTBOUND_SITE_INVENTORY", "static.provider_sites.outbound", ["openai_complete_if_cache", "openai_complete_rc_uncached_no_retry"], outbound_owners)
    parse_outbound_sites = [site for site in wrapper_provider_sites if site["call"].endswith(".chat.completions.parse")]
    _require(len(parse_outbound_sites) == 1 and parse_outbound_sites[0]["owner"] == "openai_complete_if_cache", "STATIC_LEGACY_PARSE_SITE_INVENTORY", "static.provider_sites.legacy_parse")
    reachable_outbound_sites = [site for site in outbound_sites if site["owner"] == "openai_complete_rc_uncached_no_retry"]
    _require(len(reachable_outbound_sites) == 1, "STATIC_REACHABLE_OUTBOUND_SITE_COUNT", "static.provider_sites.reachable_outbound", 1, len(reachable_outbound_sites))
    runner_real_wrapper_sites = [site for site in runner_provider_sites if site["call"] == "openai_complete_rc_uncached_no_retry"]
    _require(len(runner_real_wrapper_sites) == 1, "STATIC_RUNNER_WRAPPER_SITE_COUNT", "static.provider_sites.runner_wrapper", 1, len(runner_real_wrapper_sites))
    _require(runner_real_wrapper_sites[0]["owner"] == "llm_complete_rc1.invoke_once", "STATIC_RUNNER_WRAPPER_SITE_OWNER", "static.provider_sites.runner_wrapper.owner", "llm_complete_rc1.invoke_once", runner_real_wrapper_sites[0]["owner"])
    runner_cached_sites = [site for site in runner_provider_sites if site["call"] == "openai_complete_if_cache"]
    _require(len(runner_cached_sites) == 1 and runner_cached_sites[0]["owner"] == "llm_complete", "STATIC_LEGACY_CACHE_SITE", "static.provider_sites.legacy_cache")

    return {
        "status": "pass",
        "frozen_route_bindings": dict(FROZEN_ROUTE_BINDINGS),
        "frozen_preflight_failures": frozen_preflight_failures,
        "route_projection": [
            "parse_args.flag_definitions",
            "validate_rc1_preflight.frozen_constraints",
            "async_main.rc1_protocol_construction",
            "run_records.rc1_protocol_branch",
            "llm_complete_rc1",
            "openai_complete_rc_uncached_no_retry",
        ],
        "parse_args_route_flag_projection": observed_route_flags,
        "preflight_constraint_projection_sha256": _value_hash(observed_constraints),
        "async_main_run_records_binding_projection": observed_run_records_bindings,
        "provider_related_call_sites": {
            "runner": runner_provider_sites,
            "wrapper": wrapper_provider_sites,
        },
        "frozen_route_reachability": {
            "legacy_llm_complete": False,
            "openai_complete_if_cache": False,
            "dry_run_or_provider_skip": False,
            "invalid_id_retry_or_regeneration": False,
            "real_outbound_wrapper_count": 1,
        },
        "seam_locations": seam_locations,
        "thunk_order_ast_checks": {
            "second_call_guard_first": True,
            "invocation_and_outcome_before_begin": True,
            "begin_before_timeout": True,
            "timeout_parent_of_selected_invoke": True,
            "real_branch_await_count": 1,
            "fake_branch_await_count": 1,
            "envelope_identity_checks_before_complete_sample": True,
            "complete_sample_success_tail_count": 1,
        },
        "rc1_real_wrapper_static_call_site_count": 1,
        "legacy_cached_route_reachable": False,
        "wrapper_co_filename_sha256": WRAPPER_SHA256,
        "sdk_max_retries": 0,
        "cache_enabled": False,
        "fallback_enabled": False,
        "sdk_transport_retry_audit": retry_audit,
    }


def _initial_state(identities: dict[str, Any]) -> dict[str, Any]:
    return {
        "schema_version": SCHEMA_VERSION,
        "stage": STAGE,
        "logical_version": LOGICAL_VERSION,
        "status": "running",
        "first_failure": None,
        "frozen_validation_run_id": FROZEN_VALIDATION_RUN_ID,
        "identities": identities,
        "operation_counts": {
            "harness_process": 1,
            "validation_run": 1,
            "api": 0,
            "provider": 0,
            "network": 0,
            "retrieval": 0,
            "generation": 0,
            "dry_run": 0,
            "replay": 0,
            "stored_answer_counterfactual": 0,
        },
        "completed_layers": [],
        "failed_layer": None,
        "unstarted_layers": list(LAYER_ORDER),
        "layer_records": {},
        "case_progress": {
            layer: {
                "started": False,
                "completed_cases": [],
                "failed_case": None,
                "unstarted_cases": list(case_ids),
                "records": {
                    case_id: {"case_id": case_id, "status": "unstarted"}
                    for case_id in case_ids
                },
            }
            for layer, case_ids in CASE_INVENTORY.items()
        },
        "fake_cases": [],
        "timing_cases": [],
        "ledger_cases": [],
        "fingerprint_records": [],
        "counterfactual": None,
        "protection_checks": None,
        "interpretation_boundary": (
            "forward-only internal no-API validation of prospective_rc3_hook_instrumented_v1; "
            "not old-runner equivalence, provider replay/pass, hold7 pass, stability, production, or API authority"
        ),
    }


def _case_result_payload(
    *,
    expected_fake_count: Any = NOT_APPLICABLE,
    observed_fake_count: Any = NOT_APPLICABLE,
    expected_observation_state: Any = NOT_APPLICABLE,
    observed_observation_state: Any = NOT_APPLICABLE,
    return_identity_check: Any = NOT_APPLICABLE,
    exception_identity_check: Any = NOT_APPLICABLE,
    expected_durable_ledger_state: Any = NOT_APPLICABLE,
    observed_durable_ledger_state: Any = NOT_APPLICABLE,
    first_failure: Any = NOT_APPLICABLE,
    **details: Any,
) -> dict[str, Any]:
    payload = {
        "expected_fake_count": expected_fake_count,
        "observed_fake_count": observed_fake_count,
        "expected_observation_state": expected_observation_state,
        "observed_observation_state": observed_observation_state,
        "return_identity_check": return_identity_check,
        "exception_identity_check": exception_identity_check,
        "expected_durable_ledger_state": expected_durable_ledger_state,
        "observed_durable_ledger_state": observed_durable_ledger_state,
        "first_failure": first_failure,
        **details,
    }
    _require(
        all(payload[field] is not None for field in CASE_RESULT_REQUIRED_FIELDS - {"status"}),
        "CASE_RESULT_NULL_FIELD",
        "cases.schema.null_field",
    )
    return payload


def _require_existing_checkpoint_identity(path: Path) -> None:
    if not path.exists() and not path.is_symlink():
        return
    _require(path.is_file() and not path.is_symlink(), "CASE_STATE_TARGET_TYPE", "result.case_state.target")
    try:
        existing = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise ValidationFailure("CASE_STATE_EXISTING_INVALID", "result.case_state.existing") from exc
    _require(isinstance(existing, dict), "CASE_STATE_EXISTING_TYPE", "result.case_state.existing")
    _require(existing.get("frozen_validation_run_id") == FROZEN_VALIDATION_RUN_ID, "CASE_STATE_EXISTING_RUN_ID_MISMATCH", "result.case_state.existing.run_id", FROZEN_VALIDATION_RUN_ID, existing.get("frozen_validation_run_id"))


def _atomic_json(path: Path, payload: Any) -> None:
    _require(
        not isinstance(payload, dict)
        or payload.get("frozen_validation_run_id") == FROZEN_VALIDATION_RUN_ID,
        "CASE_STATE_RUN_ID_MISMATCH",
        "result.run_id",
        FROZEN_VALIDATION_RUN_ID,
        payload.get("frozen_validation_run_id") if isinstance(payload, dict) else None,
    )
    _require_existing_checkpoint_identity(path)
    temp = path.with_name(path.name + ".tmp")
    _require(not temp.exists() and not temp.is_symlink(), "ATOMIC_TEMP_COLLISION", "result.temp")
    try:
        with temp.open("x", encoding="utf-8") as handle:
            handle.write(json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":"), default=str))
            handle.flush()
            os.fsync(handle.fileno())
        _require_existing_checkpoint_identity(path)
        _require(temp.is_file() and not temp.is_symlink(), "ATOMIC_TEMP_TYPE", "result.temp")
        os.replace(temp, path)
    except BaseException:
        if temp.exists() or temp.is_symlink():
            temp.unlink()
        raise


def _publish_checkpoint(state: dict[str, Any]) -> None:
    _require(state.get("frozen_validation_run_id") == FROZEN_VALIDATION_RUN_ID, "CASE_STATE_RUN_ID_MISMATCH", "result.case_state.run_id")
    _atomic_json(CASE_STATE_PATH, state)


def _publish_result(state: dict[str, Any]) -> None:
    temp = RESULT_PATH.with_name(RESULT_PATH.name + ".tmp")
    _require(not RESULT_PATH.exists() and not RESULT_PATH.is_symlink(), "RESULT_FINAL_COLLISION", "result.final")
    _require(not temp.exists() and not temp.is_symlink(), "RESULT_TEMP_COLLISION", "result.temp")
    body = "# prospective RC3 hook instrumented v1 no-API validation result\n\n```json\n" + json.dumps(
        state, ensure_ascii=False, sort_keys=True, indent=2, default=str
    ) + "\n```\n"
    try:
        with temp.open("x", encoding="utf-8") as handle:
            handle.write(body)
            handle.flush()
            os.fsync(handle.fileno())
        _require(not RESULT_PATH.exists() and not RESULT_PATH.is_symlink(), "RESULT_FINAL_COLLISION", "result.final.pre_replace")
        _require(temp.is_file() and not temp.is_symlink(), "RESULT_TEMP_TYPE", "result.temp.pre_replace")
        os.replace(temp, RESULT_PATH)
    except BaseException:
        if temp.exists() or temp.is_symlink():
            temp.unlink()
        raise


def _begin_case_layer(state: dict[str, Any], layer: str) -> None:
    progress = state["case_progress"][layer]
    _require(not progress["started"], "CASE_LAYER_ALREADY_STARTED", f"cases.{layer}.started")
    _require(progress["completed_cases"] == [] and progress["failed_case"] is None, "CASE_LAYER_DIRTY", f"cases.{layer}.initial")
    _require(progress["unstarted_cases"] == list(CASE_INVENTORY[layer]), "CASE_INVENTORY_MISMATCH", f"cases.{layer}.inventory")
    _require(
        progress["records"] == {
            case_id: {"case_id": case_id, "status": "unstarted"}
            for case_id in CASE_INVENTORY[layer]
        },
        "CASE_RECORD_INVENTORY_MISMATCH",
        f"cases.{layer}.records",
    )
    progress["started"] = True
    progress["active_case"] = None
    _publish_checkpoint(state)


def _start_case(state: dict[str, Any], layer: str, case_id: str) -> None:
    progress = state["case_progress"][layer]
    _require(progress["started"] and progress.get("active_case") is None, "CASE_START_STATE", f"cases.{layer}.{case_id}.start")
    _require(progress["unstarted_cases"] and progress["unstarted_cases"][0] == case_id, "CASE_ORDER", f"cases.{layer}.{case_id}.order")
    _require(progress["records"][case_id]["status"] == "unstarted", "CASE_RECORD_START_STATE", f"cases.{layer}.{case_id}.record")
    progress["active_case"] = case_id
    progress["records"][case_id] = {"case_id": case_id, "status": "running"}
    _publish_checkpoint(state)


def _pass_case(state: dict[str, Any], layer: str, case_id: str, record: dict[str, Any]) -> None:
    progress = state["case_progress"][layer]
    _require(progress.get("active_case") == case_id, "CASE_ACTIVE_MISMATCH", f"cases.{layer}.{case_id}.active")
    _require(progress["unstarted_cases"][0] == case_id, "CASE_PASS_ORDER", f"cases.{layer}.{case_id}.pass")
    progress["unstarted_cases"].pop(0)
    progress["completed_cases"].append(case_id)
    completed_record = {"case_id": case_id, "status": "pass", **record}
    if layer in CASE_RESULT_SCHEMA_LAYERS:
        _require(
            CASE_RESULT_REQUIRED_FIELDS <= completed_record.keys(),
            "CASE_RESULT_SCHEMA_MISSING",
            f"cases.{layer}.{case_id}.schema",
            sorted(CASE_RESULT_REQUIRED_FIELDS),
            sorted(completed_record.keys()),
        )
        _require(
            completed_record["first_failure"] == NOT_APPLICABLE,
            "CASE_RESULT_PASS_FIRST_FAILURE",
            f"cases.{layer}.{case_id}.first_failure",
            NOT_APPLICABLE,
            completed_record["first_failure"],
        )
    progress["records"][case_id] = completed_record
    progress["active_case"] = None
    try:
        _publish_checkpoint(state)
    except BaseException:
        progress["completed_cases"].pop()
        progress["unstarted_cases"].insert(0, case_id)
        progress["records"][case_id] = {"case_id": case_id, "status": "running"}
        progress["active_case"] = case_id
        raise


def _fail_active_case(state: dict[str, Any], layer: str, exc: BaseException) -> None:
    if layer not in state["case_progress"]:
        return
    progress = state["case_progress"][layer]
    case_id = progress.get("active_case")
    if case_id is None:
        return
    _require(progress["unstarted_cases"] and progress["unstarted_cases"][0] == case_id, "CASE_FAIL_ORDER", f"cases.{layer}.{case_id}.fail")
    progress["unstarted_cases"].pop(0)
    progress["failed_case"] = case_id
    failure = _safe_failure(exc)
    if layer in CASE_RESULT_SCHEMA_LAYERS:
        failure_payload = _case_result_payload(
            expected_fake_count="not_available_due_to_failure",
            observed_fake_count="not_observed_due_to_failure",
            expected_observation_state="not_available_due_to_failure",
            observed_observation_state="not_observed_due_to_failure",
            return_identity_check="not_observed_due_to_failure",
            exception_identity_check="not_observed_due_to_failure",
            expected_durable_ledger_state="not_available_due_to_failure",
            observed_durable_ledger_state="not_observed_due_to_failure",
            first_failure=failure,
            failure=failure,
        )
        progress["records"][case_id] = {"case_id": case_id, "status": "failed", **failure_payload}
    else:
        progress["records"][case_id] = {"case_id": case_id, "status": "failed", "failure": failure}
    progress["active_case"] = None


def _completed_case_records(state: dict[str, Any], layer: str) -> list[dict[str, Any]]:
    progress = state["case_progress"][layer]
    return [progress["records"][case_id] for case_id in progress["completed_cases"]]


def _fresh_string(value: str) -> str:
    return bytes(value, "utf-8").decode("utf-8")


def _observation_projection(state: Any) -> dict[str, Any]:
    return {
        "attempted": list(state.attempted_sample_ids),
        "completed": list(state.completed_sample_ids),
    }


async def _capture_failure(awaitable: Awaitable[Any]) -> BaseException:
    try:
        await awaitable
    except BaseException as exc:
        return exc
    raise ValidationFailure("EXPECTED_FAILURE_MISSING", "runner_fake.expected_failure")


async def _runner_fake(authorities: Authorities, harness_state: dict[str, Any]) -> dict[str, Any]:
    runner = authorities.runner
    protocol = runner.build_rc1_generation_protocol()
    sample_id = HOLD7_ORDER[0]
    prompt = "LOCAL VALIDATION PROMPT; NO PROVIDER OR RETRIEVAL"
    _begin_case_layer(harness_state, "runner_fake")

    expected_empty = {"attempted": [], "completed": []}
    expected_attempted = {"attempted": [sample_id], "completed": []}
    expected_completed = {"attempted": [sample_id], "completed": [sample_id]}

    def record(
        case_id: str,
        fake_count: int,
        state: Any,
        *,
        expected_fake_count: int,
        expected_observation_state: dict[str, Any],
        return_identity_check: Any = NOT_APPLICABLE,
        exception_identity_check: Any = NOT_APPLICABLE,
        **checks: Any,
    ) -> None:
        observed_observation_state = _observation_projection(state)
        _require(fake_count == expected_fake_count, "FAKE_RECORD_COUNT", f"runner_fake.{case_id}.record_count", expected_fake_count, fake_count)
        _require(observed_observation_state == expected_observation_state, "FAKE_RECORD_OBSERVATION", f"runner_fake.{case_id}.observation", expected_observation_state, observed_observation_state)
        _pass_case(
            harness_state,
            "runner_fake",
            case_id,
            _case_result_payload(
                expected_fake_count=expected_fake_count,
                observed_fake_count=fake_count,
                expected_observation_state=expected_observation_state,
                observed_observation_state=observed_observation_state,
                return_identity_check=return_identity_check,
                exception_identity_check=exception_identity_check,
                **checks,
            ),
        )

    _start_case(harness_state, "runner_fake", "default_envelope_fake_success")
    state = runner.RC1ObservationState.create((sample_id,))
    count = 0
    returned = _fresh_string("default-envelope-fake")
    async def default_fake() -> str:
        nonlocal count
        count += 1
        return returned
    observed = await runner.llm_complete_rc1(prompt, sample_id=sample_id, sequence=1, protocol=protocol, observation_state=state, _validation_provider_invoke_once=default_fake)
    _require(observed is returned and count == 1, "FAKE_DEFAULT_IDENTITY", "runner_fake.default")
    record("default_envelope_fake_success", count, state, expected_fake_count=1, expected_observation_state=expected_completed, return_identity_check=True)

    _start_case(harness_state, "runner_fake", "zero_call_return")
    state = runner.RC1ObservationState.create((sample_id,))
    count = 0
    async def never_fake() -> str:
        nonlocal count
        count += 1
        return _fresh_string("never")
    async def zero_return_envelope(_sample: str, _sequence: int, _fingerprint: str, _invoke: ProviderInvokeOnce) -> str:
        return _fresh_string("zero-call")
    exc = await _capture_failure(runner.llm_complete_rc1(prompt, sample_id=sample_id, sequence=1, protocol=protocol, observation_state=state, provider_call_envelope=zero_return_envelope, _validation_provider_invoke_once=never_fake))
    _require(isinstance(exc, RuntimeError) and count == 0 and not state.completed_sample_ids, "FAKE_ZERO_RETURN", "runner_fake.zero_return")
    record("zero_call_return", count, state, expected_fake_count=0, expected_observation_state=expected_empty, exception_label="RuntimeError")

    _start_case(harness_state, "runner_fake", "zero_call_exception")
    state = runner.RC1ObservationState.create((sample_id,))
    count = 0
    zero_exc = RuntimeError("local-zero-call")
    async def zero_exception_envelope(_sample: str, _sequence: int, _fingerprint: str, _invoke: ProviderInvokeOnce) -> str:
        raise zero_exc
    exc = await _capture_failure(runner.llm_complete_rc1(prompt, sample_id=sample_id, sequence=1, protocol=protocol, observation_state=state, provider_call_envelope=zero_exception_envelope, _validation_provider_invoke_once=never_fake))
    _require(exc is zero_exc and count == 0 and not state.completed_sample_ids, "FAKE_ZERO_EXCEPTION", "runner_fake.zero_exception")
    record("zero_call_exception", count, state, expected_fake_count=0, expected_observation_state=expected_empty, exception_identity_check=True)

    _start_case(harness_state, "runner_fake", "exactly_one_success")
    state = runner.RC1ObservationState.create((sample_id,))
    count = 0
    returned = _fresh_string("one-call")
    async def one_fake() -> str:
        nonlocal count
        count += 1
        return returned
    async def one_envelope(_sample: str, _sequence: int, _fingerprint: str, invoke: ProviderInvokeOnce) -> str:
        return await invoke()
    observed = await runner.llm_complete_rc1(prompt, sample_id=sample_id, sequence=1, protocol=protocol, observation_state=state, provider_call_envelope=one_envelope, _validation_provider_invoke_once=one_fake)
    _require(observed is returned and count == 1, "FAKE_ONE_CALL", "runner_fake.one_call")
    record("exactly_one_success", count, state, expected_fake_count=1, expected_observation_state=expected_completed, return_identity_check=True)

    _start_case(harness_state, "runner_fake", "second_call_rejected")
    state = runner.RC1ObservationState.create((sample_id,))
    count = 0
    async def second_envelope(_sample: str, _sequence: int, _fingerprint: str, invoke: ProviderInvokeOnce) -> str:
        await invoke()
        return await invoke()
    exc = await _capture_failure(runner.llm_complete_rc1(prompt, sample_id=sample_id, sequence=1, protocol=protocol, observation_state=state, provider_call_envelope=second_envelope, _validation_provider_invoke_once=one_fake))
    _require(isinstance(exc, RuntimeError) and count == 1 and not state.completed_sample_ids, "FAKE_SECOND_CALL", "runner_fake.second_call")
    record("second_call_rejected", count, state, expected_fake_count=1, expected_observation_state=expected_attempted, exception_label="RuntimeError")

    _start_case(harness_state, "runner_fake", "equal_but_not_identical")
    state = runner.RC1ObservationState.create((sample_id,))
    count = 0
    first_equal = _fresh_string("equal-but-distinct-value")
    second_equal = _fresh_string("equal-but-distinct-value")
    _require(first_equal == second_equal and first_equal is not second_equal, "FAKE_EQUAL_FIXTURE", "runner_fake.equal_fixture")
    async def equal_fake() -> str:
        nonlocal count
        count += 1
        return first_equal
    async def equal_envelope(_sample: str, _sequence: int, _fingerprint: str, invoke: ProviderInvokeOnce) -> str:
        await invoke()
        return second_equal
    exc = await _capture_failure(runner.llm_complete_rc1(prompt, sample_id=sample_id, sequence=1, protocol=protocol, observation_state=state, provider_call_envelope=equal_envelope, _validation_provider_invoke_once=equal_fake))
    _require(isinstance(exc, RuntimeError) and count == 1, "FAKE_EQUAL_IDENTITY", "runner_fake.equal_identity")
    record("equal_but_not_identical", count, state, expected_fake_count=1, expected_observation_state=expected_attempted, return_identity_check="nonidentical_return_rejected")

    async def exception_case(
        case_id: str,
        envelope_mode: str,
        envelope_exception: RuntimeError | None = None,
    ) -> None:
        _start_case(harness_state, "runner_fake", case_id)
        state = runner.RC1ObservationState.create((sample_id,))
        count = 0
        original = LocalValidationBaseException()
        async def raising_fake() -> str:
            nonlocal count
            count += 1
            raise original
        async def envelope(_sample: str, _sequence: int, _fingerprint: str, invoke: ProviderInvokeOnce) -> str:
            try:
                return await invoke()
            except BaseException:
                if envelope_mode == "exact":
                    raise original
                if envelope_mode == "wrapped":
                    _require(envelope_exception is not None, "FAKE_WRAPPED_FIXTURE", f"runner_fake.{case_id}.fixture")
                    raise envelope_exception from original
                if envelope_mode == "replaced":
                    raise LocalValidationBaseException()
                if envelope_mode == "swallowed":
                    return _fresh_string("swallowed")
                raise
        exc = await _capture_failure(runner.llm_complete_rc1(prompt, sample_id=sample_id, sequence=1, protocol=protocol, observation_state=state, provider_call_envelope=envelope, _validation_provider_invoke_once=raising_fake))
        if envelope_mode == "exact":
            _require(exc is original, "FAKE_EXCEPTION_IDENTITY", f"runner_fake.{case_id}")
            exception_identity_check: Any = True
        elif envelope_mode == "wrapped":
            _require(
                type(exc) is RuntimeError
                and exc is not original
                and exc is not envelope_exception
                and str(exc) == "RC1 provider envelope exception identity mismatch"
                and exc.__cause__ is envelope_exception,
                "FAKE_WRAPPED_CONTRACT_REJECTION_IDENTITY",
                f"runner_fake.{case_id}",
            )
            exception_identity_check = "runner_contract_rejection_not_envelope_exception"
        else:
            _require(isinstance(exc, RuntimeError), "FAKE_EXCEPTION_CONTRACT", f"runner_fake.{case_id}")
            exception_identity_check = "runner_contract_rejection"
        _require(count == 1 and not state.completed_sample_ids, "FAKE_EXCEPTION_COUNT", f"runner_fake.{case_id}")
        record(
            case_id,
            count,
            state,
            expected_fake_count=1,
            expected_observation_state=expected_attempted,
            exception_identity_check=exception_identity_check,
        )

    wrapped_envelope_exception = RuntimeError("local-wrapped")
    await exception_case("exact_base_exception", "exact")
    await exception_case("wrapped_base_exception", "wrapped", wrapped_envelope_exception)
    await exception_case("replaced_base_exception", "replaced")
    await exception_case("swallowed_base_exception", "swallowed")

    _start_case(harness_state, "runner_fake", "envelope_raises_after_return")
    state = runner.RC1ObservationState.create((sample_id,))
    count = 0
    post_return_envelope_exception = RuntimeError("local-post-return")
    async def post_return_envelope(_sample: str, _sequence: int, _fingerprint: str, invoke: ProviderInvokeOnce) -> str:
        await invoke()
        raise post_return_envelope_exception
    exc = await _capture_failure(runner.llm_complete_rc1(prompt, sample_id=sample_id, sequence=1, protocol=protocol, observation_state=state, provider_call_envelope=post_return_envelope, _validation_provider_invoke_once=one_fake))
    _require(
        type(exc) is RuntimeError
        and exc is not post_return_envelope_exception
        and str(exc) == "RC1 provider envelope raised after thunk returned"
        and exc.__cause__ is post_return_envelope_exception
        and count == 1
        and not state.completed_sample_ids,
        "FAKE_POST_RETURN_CONTRACT_REJECTION_IDENTITY",
        "runner_fake.post_return",
    )
    record(
        "envelope_raises_after_return",
        count,
        state,
        expected_fake_count=1,
        expected_observation_state=expected_attempted,
        exception_identity_check="runner_contract_rejection_not_envelope_exception",
        exception_label="RuntimeError",
    )

    _start_case(harness_state, "runner_fake", "begin_provider_attempt_failure")
    invalid_state = runner.RC1ObservationState.create(("INVALID_LOCAL_ORDER",))
    count = 0
    exc = await _capture_failure(runner.llm_complete_rc1(prompt, sample_id=sample_id, sequence=1, protocol=protocol, observation_state=invalid_state, _validation_provider_invoke_once=never_fake))
    _require(isinstance(exc, RuntimeError) and count == 0 and not invalid_state.completed_sample_ids, "FAKE_BEGIN_FAILURE", "runner_fake.begin_failure")
    record("begin_provider_attempt_failure", count, invalid_state, expected_fake_count=0, expected_observation_state=expected_empty, exception_label="RuntimeError")

    records = _completed_case_records(harness_state, "runner_fake")
    return {"status": "pass", "cases": records, "case_count": len(records)}


async def _timeout_cancellation(authorities: Authorities, harness_state: dict[str, Any]) -> dict[str, Any]:
    runner = authorities.runner
    historical = authorities.historical
    frozen_protocol = runner.build_rc1_generation_protocol()
    short_protocol = replace(frozen_protocol, timeout_seconds=0.01)
    cancellation_protocol = replace(frozen_protocol, timeout_seconds=1.0)
    sample_id = HOLD7_ORDER[0]
    prompt = "LOCAL TIMING VALIDATION PROMPT"
    _begin_case_layer(harness_state, "timeout_cancellation")
    expected_observation_state = {"attempted": [sample_id], "completed": []}

    def record(
        case_id: str,
        fake_count: int,
        state: Any,
        *,
        classification: str,
        exception_identity_check: Any = NOT_APPLICABLE,
    ) -> None:
        observed_observation_state = _observation_projection(state)
        _require(fake_count == 1, "TIMING_RECORD_COUNT", f"timing.{case_id}.record_count", 1, fake_count)
        _require(observed_observation_state == expected_observation_state, "TIMING_RECORD_OBSERVATION", f"timing.{case_id}.observation", expected_observation_state, observed_observation_state)
        _pass_case(
            harness_state,
            "timeout_cancellation",
            case_id,
            _case_result_payload(
                expected_fake_count=1,
                observed_fake_count=fake_count,
                expected_observation_state=expected_observation_state,
                observed_observation_state=observed_observation_state,
                exception_identity_check=exception_identity_check,
                classification=classification,
                protocol="validation_only_short_timeout_protocol",
            ),
        )

    _start_case(harness_state, "timeout_cancellation", "short_timeout")
    state = runner.RC1ObservationState.create((sample_id,))
    count = 0
    blocker = asyncio.Event()
    async def timeout_fake() -> str:
        nonlocal count
        count += 1
        await blocker.wait()
        return _fresh_string("unreachable")
    exc = await _capture_failure(runner.llm_complete_rc1(prompt, sample_id=sample_id, sequence=1, protocol=short_protocol, observation_state=state, _validation_provider_invoke_once=timeout_fake))
    _require(isinstance(exc, TimeoutError) and count == 1, "TIMING_TIMEOUT", "timing.timeout")
    _require(historical._is_unknown_provider_exception(exc), "TIMING_TIMEOUT_CLASSIFICATION", "timing.timeout.classification")
    record("short_timeout", count, state, classification="unknown")

    _start_case(harness_state, "timeout_cancellation", "controlled_cancellation")
    state = runner.RC1ObservationState.create((sample_id,))
    count = 0
    entered = asyncio.Event()
    release = asyncio.Event()
    async def cancellation_fake() -> str:
        nonlocal count
        count += 1
        entered.set()
        await release.wait()
        return _fresh_string("unreachable")
    task = asyncio.create_task(runner.llm_complete_rc1(prompt, sample_id=sample_id, sequence=1, protocol=cancellation_protocol, observation_state=state, _validation_provider_invoke_once=cancellation_fake))
    await entered.wait()
    task.cancel()
    exc = await _capture_failure(task)
    _require(isinstance(exc, asyncio.CancelledError) and count == 1, "TIMING_CANCELLATION", "timing.cancellation")
    _require(historical._is_unknown_provider_exception(exc), "TIMING_CANCELLATION_CLASSIFICATION", "timing.cancellation.classification")
    record("controlled_cancellation", count, state, classification="unknown")

    async def classified_failure(case_id: str, local_exc: BaseException, expected: str) -> None:
        _start_case(harness_state, "timeout_cancellation", case_id)
        state = runner.RC1ObservationState.create((sample_id,))
        count = 0
        async def fake() -> str:
            nonlocal count
            count += 1
            raise local_exc
        observed = await _capture_failure(runner.llm_complete_rc1(prompt, sample_id=sample_id, sequence=1, protocol=short_protocol, observation_state=state, _validation_provider_invoke_once=fake))
        _require(observed is local_exc and count == 1, "TIMING_EXCEPTION_IDENTITY", f"timing.{case_id}")
        classification = "unknown" if historical._is_unknown_provider_exception(observed) else "failed"
        _require(classification == expected, "TIMING_CLASSIFICATION", f"timing.{case_id}", expected, classification)
        record(case_id, count, state, classification=classification, exception_identity_check=True)

    await classified_failure("connection_unknown", ConnectionError("local-connection-unknown"), "unknown")
    await classified_failure("known_runtime_failure", RuntimeError("local-known-failure"), "failed")
    records = _completed_case_records(harness_state, "timeout_cancellation")
    return {
        "status": "pass",
        "cases": records,
        "frozen_fingerprint_records_affected": 0,
        "frozen_timeout_seconds": frozen_protocol.timeout_seconds,
        "validation_timeout_seconds": short_protocol.timeout_seconds,
    }


def _read_ledger(path: Path) -> dict[str, Any] | None:
    if not path.exists():
        return None
    return json.loads(path.read_text(encoding="utf-8"))


def _failing_ledger_class(historical: ModuleType) -> type:
    class DeterministicFailingLedger(historical.AttemptLedger):
        def __init__(self, ledger_path: Path, fail_on_write: int):
            super().__init__(ledger_path)
            self.fail_on_write = fail_on_write
            self.write_count = 0

        def _atomic_write(self) -> None:
            self.write_count += 1
            if self.write_count == self.fail_on_write:
                raise OSError("allowlisted_local_atomic_write_failure")
            super()._atomic_write()

    return DeterministicFailingLedger


async def _historical_ledger(authorities: Authorities, harness_state: dict[str, Any]) -> dict[str, Any]:
    historical = authorities.historical
    _require(Path(historical.__file__).resolve() == HISTORICAL_HARNESS_PATH.resolve(), "LEDGER_MODULE_PATH", "ledger.authority.path")
    _require(_sha256(Path(historical.__file__).resolve()) == HISTORICAL_HARNESS_SHA256, "LEDGER_MODULE_HASH", "ledger.authority.sha256")
    failing_cls = _failing_ledger_class(historical)
    _begin_case_layer(harness_state, "historical_ledger")
    fingerprint = "0" * 64

    def ledger_path(case_id: str) -> Path:
        path = RESULT_DIR / f"ledger_{case_id}.json"
        _require(not path.exists() and not path.is_symlink(), "LEDGER_PATH_COLLISION", f"ledger.{case_id}.path")
        return path

    def record(
        case_id: str,
        *,
        expected_durable_ledger_state: Any,
        observed_durable_ledger_state: Any,
        expected_fake_count: Any = NOT_APPLICABLE,
        observed_fake_count: Any = NOT_APPLICABLE,
        return_identity_check: Any = NOT_APPLICABLE,
        exception_identity_check: Any = NOT_APPLICABLE,
        **details: Any,
    ) -> None:
        _require(
            observed_durable_ledger_state == expected_durable_ledger_state,
            "LEDGER_RECORD_DURABLE_STATE",
            f"ledger.{case_id}.record_state",
            expected_durable_ledger_state,
            observed_durable_ledger_state,
        )
        _pass_case(
            harness_state,
            "historical_ledger",
            case_id,
            _case_result_payload(
                expected_fake_count=expected_fake_count,
                observed_fake_count=observed_fake_count,
                return_identity_check=return_identity_check,
                exception_identity_check=exception_identity_check,
                expected_durable_ledger_state=expected_durable_ledger_state,
                observed_durable_ledger_state=observed_durable_ledger_state,
                **details,
            ),
        )

    _start_case(harness_state, "historical_ledger", "intent_write_failure")
    path = ledger_path("intent_failure")
    ledger = failing_cls(path, 1)
    exc: BaseException | None = None
    try:
        ledger.record_intent(HOLD7_ORDER[0], 1, fingerprint)
    except BaseException as caught:
        exc = caught
    _require(isinstance(exc, OSError) and not ledger.records and _read_ledger(path) is None, "LEDGER_INTENT_FAILURE", "ledger.intent_failure")
    record("intent_write_failure", expected_durable_ledger_state="absent", observed_durable_ledger_state="absent", record_count=0)

    _start_case(harness_state, "historical_ledger", "invoking_write_failure")
    path = ledger_path("invoking_failure")
    ledger = failing_cls(path, 2)
    ledger.record_intent(HOLD7_ORDER[0], 1, fingerprint)
    exc = None
    try:
        ledger.mark_invoking(1)
    except BaseException as caught:
        exc = caught
    durable = _read_ledger(path)
    _require(isinstance(exc, OSError) and ledger.records[0].state == "intent" and durable["records"][0]["state"] == "intent", "LEDGER_INVOKING_FAILURE", "ledger.invoking_failure")
    record("invoking_write_failure", expected_durable_ledger_state="intent", observed_durable_ledger_state=durable["records"][0]["state"], record_count=1)

    for terminal_state in ("returned", "failed", "unknown"):
        case_id = f"terminal_write_failure_{terminal_state}"
        _start_case(harness_state, "historical_ledger", case_id)
        path = ledger_path(f"terminal_failure_{terminal_state}")
        ledger = failing_cls(path, 3)
        ledger.record_intent(HOLD7_ORDER[0], 1, fingerprint)
        ledger.mark_invoking(1)
        exc = None
        try:
            ledger.mark_terminal(1, terminal_state)
        except BaseException as caught:
            exc = caught
        durable = _read_ledger(path)
        _require(isinstance(exc, OSError) and ledger.records[0].state == "invoking" and durable["records"][0]["state"] == "invoking", "LEDGER_TERMINAL_FAILURE", f"ledger.terminal_failure.{terminal_state}")
        record(case_id, expected_durable_ledger_state="invoking", observed_durable_ledger_state=durable["records"][0]["state"], record_count=1)

    async def envelope_case(case_id: str, local_exc: BaseException | None, expected_state: str) -> None:
        _start_case(harness_state, "historical_ledger", case_id)
        path = ledger_path(case_id)
        ledger = historical.AttemptLedger(path)
        envelope = historical._build_provider_call_envelope(ledger)
        count = 0
        returned = _fresh_string(f"ledger-{case_id}")
        async def invoke() -> str:
            nonlocal count
            count += 1
            if local_exc is not None:
                raise local_exc
            return returned
        if local_exc is None:
            observed = await envelope(HOLD7_ORDER[0], 1, fingerprint, invoke)
            _require(observed is returned, "LEDGER_RETURN_IDENTITY", f"ledger.{case_id}")
            return_identity_check: Any = True
            exception_identity_check: Any = NOT_APPLICABLE
        else:
            observed_exc = await _capture_failure(envelope(HOLD7_ORDER[0], 1, fingerprint, invoke))
            _require(observed_exc is local_exc, "LEDGER_EXCEPTION_IDENTITY", f"ledger.{case_id}")
            return_identity_check = NOT_APPLICABLE
            exception_identity_check = True
        durable = _read_ledger(path)
        _require(count == 1 and durable["records"][0]["state"] == expected_state and durable["records"][0]["wrapper_invocation_count"] == 1, "LEDGER_TERMINAL_STATE", f"ledger.{case_id}")
        record(
            case_id,
            expected_durable_ledger_state=expected_state,
            observed_durable_ledger_state=durable["records"][0]["state"],
            expected_fake_count=1,
            observed_fake_count=count,
            return_identity_check=return_identity_check,
            exception_identity_check=exception_identity_check,
        )

    await envelope_case("returned", None, "returned")
    await envelope_case("failed", RuntimeError("local-ledger-failed"), "failed")
    await envelope_case("unknown", ConnectionError("local-ledger-unknown"), "unknown")

    path = ledger_path("order_rejections")
    ledger = historical.AttemptLedger(path)
    for case_id, sample_id, sequence in (
        ("out_of_order", HOLD7_ORDER[1], 1),
        ("duplicate", HOLD7_ORDER[0], 1),
    ):
        _start_case(harness_state, "historical_ledger", case_id)
        if case_id == "duplicate" and not ledger.records:
            ledger.record_intent(HOLD7_ORDER[0], 1, fingerprint)
        before = len(ledger.records)
        exc = None
        try:
            ledger.record_intent(sample_id, sequence, fingerprint)
        except BaseException as caught:
            exc = caught
        _require(isinstance(exc, RuntimeError) and len(ledger.records) == before, "LEDGER_ORDER_REJECTION", f"ledger.{case_id}")
        durable = _read_ledger(path)
        expected_durable_state = "absent" if case_id == "out_of_order" else "intent"
        observed_durable_state = "absent" if durable is None else durable["records"][0]["state"]
        record(
            case_id,
            expected_durable_ledger_state=expected_durable_state,
            observed_durable_ledger_state=observed_durable_state,
            additional_records=0,
        )

    _start_case(harness_state, "historical_ledger", "complete_seven")
    path = ledger_path("complete_seven")
    ledger = historical.AttemptLedger(path)
    for sequence, sample_id in enumerate(HOLD7_ORDER, start=1):
        ledger.record_intent(sample_id, sequence, fingerprint)
        ledger.mark_invoking(sequence)
        ledger.mark_terminal(sequence, "returned")
    ledger.assert_complete()
    durable = _read_ledger(path)
    expected_seven_states = ["returned"] * 7
    observed_seven_states = [item["state"] for item in durable["records"]]
    record(
        "complete_seven",
        expected_durable_ledger_state=expected_seven_states,
        observed_durable_ledger_state=observed_seven_states,
        record_count=7,
        assert_complete=True,
    )
    _start_case(harness_state, "historical_ledger", "eighth_attempt")
    before = len(ledger.records)
    exc = None
    try:
        ledger.record_intent("EIGHTH_LOCAL_ATTEMPT", 8, fingerprint)
    except BaseException as caught:
        exc = caught
    _require(isinstance(exc, RuntimeError) and len(ledger.records) == before == 7, "LEDGER_EIGHTH_REJECTION", "ledger.eighth")
    durable = _read_ledger(path)
    observed_seven_states = [item["state"] for item in durable["records"]]
    record(
        "eighth_attempt",
        expected_durable_ledger_state=expected_seven_states,
        observed_durable_ledger_state=observed_seven_states,
        additional_records=0,
    )
    records = _completed_case_records(harness_state, "historical_ledger")
    return {"status": "pass", "authority_sha256": HISTORICAL_HARNESS_SHA256, "cases": records}


async def _coupled_integration(authorities: Authorities, harness_state: dict[str, Any]) -> dict[str, Any]:
    runner = authorities.runner
    historical = authorities.historical
    path = RESULT_DIR / "ledger_coupled_integration.json"
    _require(not path.exists(), "COUPLED_LEDGER_COLLISION", "coupled.ledger_path")
    ledger = historical.AttemptLedger(path)
    envelope = historical._build_provider_call_envelope(ledger)
    observation = runner.RC1ObservationState.create(HOLD7_ORDER)
    protocol = runner.build_rc1_generation_protocol()
    events: list[dict[str, Any]] = []
    total_fake_count = 0
    _begin_case_layer(harness_state, "coupled_integration")

    for sequence, sample_id in enumerate(HOLD7_ORDER, start=1):
        _start_case(harness_state, "coupled_integration", sample_id)
        returned = _fresh_string(f"coupled-local-{sequence}")
        async def fake(expected_sample: str = sample_id, expected_sequence: int = sequence, result: str = returned) -> str:
            nonlocal total_fake_count
            total_fake_count += 1
            durable = _read_ledger(path)
            _require(durable["records"][-1]["sample_id"] == expected_sample, "COUPLED_INTENT_ORDER", f"coupled.{expected_sample}.intent")
            _require(durable["records"][-1]["state"] == "invoking", "COUPLED_INVOKING_DURABLE", f"coupled.{expected_sample}.invoking")
            _require(observation.attempted_sample_ids[-1] == expected_sample, "COUPLED_BEGIN_ORDER", f"coupled.{expected_sample}.begin")
            events.append({"sample_id": expected_sample, "sequence": expected_sequence, "intent": True, "invoking": True, "begin": True, "fake": True})
            return result
        observed = await runner.llm_complete_rc1(
            f"LOCAL COUPLED PROMPT {sequence}",
            sample_id=sample_id,
            sequence=sequence,
            protocol=protocol,
            observation_state=observation,
            provider_call_envelope=envelope,
            _validation_provider_invoke_once=fake,
        )
        _require(observed is returned, "COUPLED_RETURN_IDENTITY", f"coupled.{sample_id}.return")
        durable = _read_ledger(path)
        _require(durable["records"][-1]["state"] == "returned", "COUPLED_TERMINAL", f"coupled.{sample_id}.terminal")
        _require(observation.completed_sample_ids[-1] == sample_id, "COUPLED_COMPLETE", f"coupled.{sample_id}.complete")
        events[-1].update({"terminal": True, "complete": True})
        if sequence == len(HOLD7_ORDER):
            ledger.assert_complete()
            observation.assert_complete()
            _require(total_fake_count == 7, "COUPLED_FAKE_COUNT", "coupled.fake_count", 7, total_fake_count)
        _pass_case(harness_state, "coupled_integration", sample_id, {
            "sequence": sequence,
            "fake_direct_count": 1,
            "ledger_state": "returned",
            "observation_complete_for_sample": True,
        })

    return {
        "status": "pass",
        "sample_order": list(HOLD7_ORDER),
        "selected_invoke_branch": "fake",
        "fake_direct_count": total_fake_count,
        "static_real_wrapper_reachable_in_fake_route": False,
        "real_wrapper_network_evidence": "no real wrapper/network evidence observed",
        "events": events,
        "cases": _completed_case_records(harness_state, "coupled_integration"),
        "ledger_complete": True,
        "observation_complete": True,
    }


def _load_v3_parser_only() -> ModuleType:
    path = ROOT / "results_v3/min_exec_v1/validate_RC3_existing_RC2_fresh_artifact_replay_v3.py"
    return _load_module("prospective_rc3_v3_artifact_parser", path)


def _stored_prompts() -> dict[str, str]:
    artifact = ARTIFACT_PATH.read_text(encoding="utf-8")
    v3 = _load_v3_parser_only()
    indexed, identity = v3._index_artifact(artifact)
    _require(identity["sample_heading_count"] == 7, "FINGERPRINT_ARTIFACT_COUNT", "fingerprint.artifact.sample_count")
    prompts: dict[str, str] = {}
    for sample_id in HOLD7_ORDER:
        nodes = indexed[sample_id].nodes
        matches = [index for index, node in enumerate(nodes) if node.signature == (3, "Prompt")]
        _require(len(matches) == 1, "FINGERPRINT_PROMPT_HEADING", f"fingerprint.{sample_id}.prompt_heading", 1, len(matches))
        index = matches[0]
        _require(index + 1 < len(nodes) and nodes[index + 1].signature == (3, "模型回答"), "FINGERPRINT_PROMPT_SUCCESSOR", f"fingerprint.{sample_id}.prompt_successor")
        heading = nodes[index]
        successor = nodes[index + 1]
        _require(artifact[heading.end:heading.end + 1] == "\n", "FINGERPRINT_PROMPT_SEPARATOR", f"fingerprint.{sample_id}.heading_separator")
        _require(artifact[successor.start - 2:successor.start] == "\n\n", "FINGERPRINT_PROMPT_END_SEPARATOR", f"fingerprint.{sample_id}.successor_separator")
        fenced = artifact[heading.end + 1:successor.start - 2]
        _require(fenced.startswith("```text\n") and fenced.endswith("\n```"), "FINGERPRINT_PROMPT_FENCE", f"fingerprint.{sample_id}.fence")
        prompt = fenced[len("```text\n"):-len("\n```")]
        _require(prompt != "" and not prompt.isspace(), "FINGERPRINT_PROMPT_EMPTY", f"fingerprint.{sample_id}.prompt")
        prompts[sample_id] = prompt
    return prompts


def _expected_request_fingerprint(prompt: str) -> tuple[str, dict[str, str]]:
    history_bytes = json.dumps([], ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode("utf-8")
    prompt_sha = hashlib.sha256(prompt.encode("utf-8")).hexdigest()
    system_sha = hashlib.sha256(FROZEN_SYSTEM_PROMPT.encode("utf-8")).hexdigest()
    history_sha = hashlib.sha256(history_bytes).hexdigest()
    wrapper_sha = _sha256(WRAPPER_PATH)
    payload = {
        "schema_version": "rc1_provider_request_fingerprint_v1",
        "model": FROZEN_SCALARS["model"],
        "prompt_sha256": prompt_sha,
        "system_prompt_sha256": system_sha,
        "history_messages_sha256": history_sha,
        "temperature": FROZEN_SCALARS["temperature"],
        "top_p": FROZEN_SCALARS["top_p"],
        "max_tokens": FROZEN_SCALARS["max_tokens"],
        "stream": FROZEN_SCALARS["stream"],
        "seed": FROZEN_SCALARS["seed"],
        "frequency_penalty": FROZEN_SCALARS["frequency_penalty"],
        "presence_penalty": FROZEN_SCALARS["presence_penalty"],
        "stop": FROZEN_SCALARS["stop"],
        "n": FROZEN_SCALARS["n"],
        "timeout": FROZEN_SCALARS["timeout"],
        "wrapper_source_sha256": wrapper_sha,
    }
    return hashlib.sha256(_canonical_bytes(payload)).hexdigest(), {
        "prompt_sha256": prompt_sha,
        "system_prompt_sha256": system_sha,
        "history_messages_sha256": history_sha,
        "wrapper_source_sha256": wrapper_sha,
    }


async def _independent_fingerprint(authorities: Authorities, harness_state: dict[str, Any]) -> dict[str, Any]:
    runner = authorities.runner
    prompts = _stored_prompts()
    protocol = runner.build_rc1_generation_protocol()
    _require(protocol.timeout_seconds == 180.0, "FINGERPRINT_PROTOCOL_TIMEOUT", "fingerprint.protocol.timeout", 180.0, protocol.timeout_seconds)
    wrapper_code_path = Path(runner.openai_complete_rc_uncached_no_retry.__code__.co_filename).resolve()
    _require(wrapper_code_path == WRAPPER_PATH.resolve() and _sha256(wrapper_code_path) == WRAPPER_SHA256, "FINGERPRINT_WRAPPER_AUTHORITY", "fingerprint.wrapper")
    observation = runner.RC1ObservationState.create(HOLD7_ORDER)
    _begin_case_layer(harness_state, "independent_fingerprint")

    for sequence, sample_id in enumerate(HOLD7_ORDER, start=1):
        _start_case(harness_state, "independent_fingerprint", sample_id)
        prompt = prompts[sample_id]
        expected, hashes = _expected_request_fingerprint(prompt)
        fake_count = 0
        returned = _fresh_string(f"fingerprint-local-{sequence}")
        captured: list[str] = []
        async def fake() -> str:
            nonlocal fake_count
            fake_count += 1
            return returned
        async def capture_envelope(observed_sample: str, observed_sequence: int, fingerprint: str, invoke: ProviderInvokeOnce) -> str:
            _require(observed_sample == sample_id and observed_sequence == sequence, "FINGERPRINT_CAPTURE_ORDER", f"fingerprint.{sample_id}.order")
            _require(_is_lower_sha256(fingerprint), "FINGERPRINT_CAPTURE_SHAPE", f"fingerprint.{sample_id}.shape")
            captured.append(fingerprint)
            return await invoke()
        observed_object = await runner.llm_complete_rc1(
            prompt,
            sample_id=sample_id,
            sequence=sequence,
            protocol=protocol,
            observation_state=observation,
            provider_call_envelope=capture_envelope,
            _validation_provider_invoke_once=fake,
        )
        _require(observed_object is returned and fake_count == 1 and len(captured) == 1, "FINGERPRINT_CAPTURE_CALL", f"fingerprint.{sample_id}.capture")
        _require(captured[0] == expected, "FINGERPRINT_MISMATCH", f"fingerprint.{sample_id}.value", expected, captured[0])
        if sequence == len(HOLD7_ORDER):
            observation.assert_complete()
        _pass_case(harness_state, "independent_fingerprint", sample_id, {
            "sequence": sequence,
            "sample_id": sample_id,
            **hashes,
            "expected_request_fingerprint": expected,
            "observed_request_fingerprint": captured[0],
            "status": "pass",
        })
    records = _completed_case_records(harness_state, "independent_fingerprint")
    return {"status": "pass", "records": records, "completed": 7, "raw_prompts_recorded": False}


def _load_counterfactual_helpers() -> tuple[ModuleType, ModuleType, ModuleType, ModuleType]:
    directory = ROOT / "results_v3/min_exec_v1"
    v1 = _load_module("validate_RC3_existing_RC2_fresh_artifact_replay", directory / "validate_RC3_existing_RC2_fresh_artifact_replay.py")
    v2 = _load_module("validate_RC3_existing_RC2_fresh_artifact_replay_v2", directory / "validate_RC3_existing_RC2_fresh_artifact_replay_v2.py")
    v3 = _load_module("validate_RC3_existing_RC2_fresh_artifact_replay_v3", directory / "validate_RC3_existing_RC2_fresh_artifact_replay_v3.py")
    v4 = _load_module("validate_RC3_existing_RC2_fresh_artifact_replay_v4", directory / "validate_RC3_existing_RC2_fresh_artifact_replay_v4.py")
    return v1, v2, v3, v4


def _v4_result_payload() -> dict[str, Any]:
    text = V4_RESULT_PATH.read_text(encoding="utf-8")
    matches = list(re.finditer(r"```json\n(.*?)\n```", text, flags=re.DOTALL))
    _require(len(matches) == 1, "COUNTERFACTUAL_V4_JSON_COUNT", "counterfactual.v4_json", 1, len(matches))
    payload = json.loads(matches[0].group(1))
    _require(payload.get("status") == "pass" and payload.get("first_mismatch") is None, "COUNTERFACTUAL_V4_STATUS", "counterfactual.v4_status")
    return payload


def _first_diff(expected: Any, observed: Any, path: str = "root") -> str | None:
    if type(expected) is not type(observed):
        return path + ".type"
    if isinstance(expected, dict):
        if set(expected) != set(observed):
            return path + ".keys"
        for key in sorted(expected):
            difference = _first_diff(expected[key], observed[key], f"{path}.{key}")
            if difference is not None:
                return difference
        return None
    if isinstance(expected, list):
        if len(expected) != len(observed):
            return path + ".length"
        for index, (left, right) in enumerate(zip(expected, observed)):
            difference = _first_diff(left, right, f"{path}[{index}]")
            if difference is not None:
                return difference
        return None
    return None if expected == observed else path


def _stored_answer_counterfactual(authorities: Authorities, runtime: dict[str, Any], state: dict[str, Any]) -> dict[str, Any]:
    state["operation_counts"]["stored_answer_counterfactual"] += 1
    _require(state["operation_counts"]["stored_answer_counterfactual"] == 1, "COUNTERFACTUAL_COUNT", "counterfactual.count")
    v1, v2, v3, v4 = _load_counterfactual_helpers()
    helper_directory = ROOT / "results_v3/min_exec_v1"
    helper_identities = (
        (v1, helper_directory / "validate_RC3_existing_RC2_fresh_artifact_replay.py", FROZEN_FILES["results_v3/min_exec_v1/validate_RC3_existing_RC2_fresh_artifact_replay.py"]),
        (v2, helper_directory / "validate_RC3_existing_RC2_fresh_artifact_replay_v2.py", FROZEN_FILES["results_v3/min_exec_v1/validate_RC3_existing_RC2_fresh_artifact_replay_v2.py"]),
        (v3, helper_directory / "validate_RC3_existing_RC2_fresh_artifact_replay_v3.py", FROZEN_FILES["results_v3/min_exec_v1/validate_RC3_existing_RC2_fresh_artifact_replay_v3.py"]),
        (v4, helper_directory / "validate_RC3_existing_RC2_fresh_artifact_replay_v4.py", FROZEN_FILES["results_v3/min_exec_v1/validate_RC3_existing_RC2_fresh_artifact_replay_v4.py"]),
    )
    for helper, expected_path, expected_hash in helper_identities:
        observed_path = Path(helper.__file__).resolve()
        _require(observed_path == expected_path.resolve(), "COUNTERFACTUAL_HELPER_PATH", f"counterfactual.authority.helper.{expected_path.name}.path", str(expected_path.resolve()), str(observed_path))
        _require(_sha256(observed_path) == expected_hash, "COUNTERFACTUAL_HELPER_HASH", f"counterfactual.authority.helper.{expected_path.name}.sha256", expected_hash, _sha256(observed_path))
    _require(v2.v1 is v1, "COUNTERFACTUAL_V2_V1_MODULE_IDENTITY", "counterfactual.authority.v2.v1")
    _require(v1.runner is authorities.runner, "COUNTERFACTUAL_RUNNER_MODULE_IDENTITY", "counterfactual.authority.runner.module")
    _require(Path(v1.runner.__file__).resolve() == RUNNER_PATH.resolve(), "COUNTERFACTUAL_RUNNER_PATH", "counterfactual.authority.runner.path")
    _require(_sha256(Path(v1.runner.__file__).resolve()) == RUNNER_SHA256, "COUNTERFACTUAL_RUNNER_HASH", "counterfactual.authority.runner.sha256", RUNNER_SHA256, _sha256(Path(v1.runner.__file__).resolve()))
    _require(v1.controller is authorities.controller, "COUNTERFACTUAL_CONTROLLER_MODULE_IDENTITY", "counterfactual.authority.controller.module")
    _require(v1.taxonomy is authorities.taxonomy, "COUNTERFACTUAL_TAXONOMY_MODULE_IDENTITY", "counterfactual.authority.taxonomy.module")
    historical_runner_hash = "960243935e21c2681738633747c72b5d61a28933629c59ff8f17e434998eedb3"
    historical_helper_source_hashes = {
        "v1": v1.SOURCE_HASHES[RUNNER_PATH],
        "v3": v3.SOURCE_HASHES[RUNNER_PATH],
        "v4": v4.SOURCE_HASHES[RUNNER_PATH],
    }
    _require(
        set(historical_helper_source_hashes.values()) == {historical_runner_hash}
        and historical_runner_hash != RUNNER_SHA256,
        "COUNTERFACTUAL_HISTORICAL_RUNNER_HASH_SEPARATION",
        "counterfactual.authority.historical_helper_runner_hashes",
        {"historical_only": historical_runner_hash, "current": RUNNER_SHA256},
        historical_helper_source_hashes,
    )

    artifact = ARTIFACT_PATH.read_text(encoding="utf-8")
    protocol = json.loads(v1._one_line(artifact, "rc1_generation_protocol_json"))
    v1._fail("protocol.sha256", v3.PROTOCOL_SHA256, v1._one_line(artifact, "rc1_generation_protocol_sha256"))
    v1._fail("protocol.concurrency", 1, protocol.get("concurrency"))
    indexed, document_identity = v3._index_artifact(artifact)
    samples = [v3._frozen_sample_v3(indexed[sample_id], v1) for sample_id in HOLD7_ORDER]
    v1._fail(
        "prompt_global_id_leakage_terms.persisted_none",
        {sample.sample_id: () for sample in samples},
        {sample.sample_id: sample.prompt_global_id_leakage_terms for sample in samples},
    )
    structure = {
        "status": "pass",
        **document_identity,
        "sample_order": list(HOLD7_ORDER),
        "headings_per_sample": {sample_id: len(indexed[sample_id].nodes) for sample_id in HOLD7_ORDER},
        "validated_answer_fields": {sample_id: list(indexed[sample_id].answers) for sample_id in HOLD7_ORDER},
        "grammar_sha256": hashlib.sha256(
            json.dumps(v3.SAMPLE_GRAMMAR, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
        ).hexdigest(),
    }
    _require(tuple(sample.sample_id for sample in samples) == HOLD7_ORDER, "COUNTERFACTUAL_SAMPLE_ORDER", "counterfactual.sample_order")
    surface_progress = {sample_id: v3._initial_surface_progress() for sample_id in HOLD7_ORDER}
    rc3_progress: dict[str, Any] = {
        "started": False,
        "completed_samples": [],
        "active_sample": None,
        "phase_order": list(v4.RC3_PHASE_ORDER),
        "phase_progress": {sample_id: v4._initial_phase_progress() for sample_id in HOLD7_ORDER},
    }
    completed: list[dict[str, Any]] = []
    rc2_decisions: dict[str, tuple[Any, Any]] = {}

    for sample in samples:
        decision, citation = v1._run(sample, v1.RC2)
        v3._assert_rc2_baseline_v3(sample, decision, citation, surface_progress[sample.sample_id], v1, v2)
        rc2_decisions[sample.sample_id] = (decision, citation)
        completed.append({"sample_id": sample.sample_id, "rc2_baseline": "pass"})

    _require([item["sample_id"] for item in completed] == list(HOLD7_ORDER), "COUNTERFACTUAL_RC2_GATE", "counterfactual.rc2_completion")
    rc3_progress["started"] = True
    for sample in samples:
        rc3_progress["active_sample"] = sample.sample_id
        rc2, rc2_citation = rc2_decisions[sample.sample_id]
        rc3, rc3_citation = v1._run(sample, v1.RC3)
        delta = v4._assert_rc3_delta_v4(
            sample,
            rc2,
            rc2_citation,
            rc3,
            rc3_citation,
            rc3_progress["phase_progress"][sample.sample_id],
            v1,
        )
        item = completed[HOLD7_ORDER.index(sample.sample_id)]
        item.update({
            "rc3_counterfactual": "pass",
            "delta": delta,
            "rc2_decision": rc2.final_decision,
            "rc3_decision": rc3.final_decision,
        })
        if sample.sample_id == "P30_NEW_03" and rc3.final_decision == v1.controller.ACCEPTED:
            item["counterfactual_interpretation"] = "accepted_under_counterfactual_RC3_replay_of_immutable_RC2_provider_output"
        rc3_progress["completed_samples"].append(sample.sample_id)
    rc3_progress["active_sample"] = None
    _require(rc3_progress["completed_samples"] == list(HOLD7_ORDER), "COUNTERFACTUAL_RC3_GATE", "counterfactual.rc3_completion")

    expected_payload = _v4_result_payload()
    expected_projection = {
        "completed_samples": expected_payload["completed_samples"],
        "rc2_surface_progress": expected_payload["rc2_surface_progress"],
        "rc3_progress": expected_payload["rc3_progress"],
    }
    observed_projection_raw = {
        "completed_samples": completed,
        "rc2_surface_progress": surface_progress,
        "rc3_progress": rc3_progress,
    }
    observed_projection = json.loads(_canonical_bytes(observed_projection_raw).decode("utf-8"))
    difference = _first_diff(expected_projection, observed_projection)
    _require(difference is None, "COUNTERFACTUAL_PROJECTION_MISMATCH", difference or "counterfactual.projection", _value_hash(expected_projection), _value_hash(observed_projection))
    runtime["counterfactual_projection"] = observed_projection
    runtime["v4_counterfactual_projection"] = expected_projection
    summaries = [
        {
            "sample_id": item["sample_id"],
            "rc2_decision": item["rc2_decision"],
            "rc3_decision": item["rc3_decision"],
            "changed_occurrence_count": len(item["delta"]["changed_occurrences"]),
            "action_codes_removed": list(item["delta"]["action_codes_removed"]),
            "action_codes_added": list(item["delta"]["action_codes_added"]),
            "automatic_control_decision_emitted": item["delta"]["final"]["automatic_control_decision_emitted"],
        }
        for item in completed
    ]
    return {
        "status": "pass",
        "current_authority_binding": {
            "v1_runner_is_current_runner": True,
            "v1_controller_is_current_controller": True,
            "v1_taxonomy_is_current_taxonomy": True,
            "current_runner_sha256": RUNNER_SHA256,
            "helper_roles": {
                "v2": "historical_normalization_helper_only",
                "v3": "historical_artifact_parser_and_RC2_comparator_helper_only",
                "v4": "historical_RC3_comparator_helper_only",
            },
            "historical_helper_runner_source_hashes": historical_helper_source_hashes,
            "historical_old_runner_hash_used_as_current_authority": False,
            "old_runner_equivalence_claimed": False,
        },
        "structure_identity": structure,
        "projection_sha256": _value_hash(observed_projection),
        "v4_projection_sha256": _value_hash(expected_projection),
        "sample_summaries": summaries,
        "provider_replay_count": 0,
        "stored_answer_counterfactual_count": 1,
    }


def _protections(runtime: dict[str, Any], harness_state: dict[str, Any]) -> dict[str, Any]:
    projection = runtime.get("counterfactual_projection")
    expected_projection = runtime.get("v4_counterfactual_projection")
    _require(isinstance(projection, dict), "PROTECTION_PROJECTION_MISSING", "protections.projection")
    _require(isinstance(expected_projection, dict), "PROTECTION_V4_PROJECTION_MISSING", "protections.v4_projection")
    _begin_case_layer(harness_state, "protections")
    completed = projection["completed_samples"]
    by_id = {item["sample_id"]: item for item in completed}
    expected_by_id = {item["sample_id"]: item for item in expected_projection["completed_samples"]}
    phase_progress = projection["rc3_progress"]["phase_progress"]
    expected_phase_progress = expected_projection["rc3_progress"]["phase_progress"]
    changed = [item["sample_id"] for item in completed if item["delta"]["changed_occurrences"]]

    _start_case(harness_state, "protections", "P30_NEW_03_no_added_action_codes")
    _require(by_id["P30_NEW_03"]["delta"]["action_codes_added"] == [], "PROTECTION_ACTION_ADDITION", "protections.P30_NEW_03.added")
    _pass_case(harness_state, "protections", "P30_NEW_03_no_added_action_codes", {"added_action_codes": []})

    _start_case(harness_state, "protections", "six_sample_changed_occurrences_empty")
    _require(changed == ["P30_NEW_03"], "PROTECTION_UNIQUE_DELTA", "protections.changed_samples", ["P30_NEW_03"], changed)
    for sample_id in ("P30_NEW_01", "QV3_006", "P30_NEW_04", "QV3_013", "QV3_019", "P30_NEW_05"):
        _require(by_id[sample_id]["delta"]["changed_occurrences"] == [], "PROTECTION_SIX_SAMPLE_RELEASE", f"protections.{sample_id}.changed")
    _pass_case(harness_state, "protections", "six_sample_changed_occurrences_empty", {"unchanged_sample_count": 6, "unique_changed_sample": "P30_NEW_03"})

    _start_case(harness_state, "protections", "automatic_control_7_of_7_false")
    for sample_id in HOLD7_ORDER:
        automatic = by_id[sample_id]["delta"]["final"]["automatic_control_decision_emitted"]
        _require(automatic is False, "PROTECTION_AUTOMATIC_CONTROL", f"protections.{sample_id}.automatic_control", False, automatic)
    _pass_case(harness_state, "protections", "automatic_control_7_of_7_false", {"false_count": 7})

    qv3_blockers = by_id["QV3_019"]["delta"]["final"]["complete_final_blockers"]
    p05_blockers = by_id["P30_NEW_05"]["delta"]["final"]["complete_final_blockers"]
    expected_qv3_blockers = expected_by_id["QV3_019"]["delta"]["final"]["complete_final_blockers"]
    expected_p05_blockers = expected_by_id["P30_NEW_05"]["delta"]["final"]["complete_final_blockers"]

    def exact_category(codes: list[str], category: str) -> list[str]:
        marker = category + ":"
        return [code for code in codes if code.startswith(marker)]

    p05_checks = (
        ("P30_NEW_05_typed_blocker_preserved", exact_category(p05_blockers, "typed"), exact_category(expected_p05_blockers, "typed"), "PROTECTION_P30_NEW_05_TYPED"),
        ("P30_NEW_05_relation_blocker_preserved", exact_category(p05_blockers, "relation"), exact_category(expected_p05_blockers, "relation"), "PROTECTION_P30_NEW_05_RELATION"),
        ("P30_NEW_05_structured_blocker_preserved", [code for code in p05_blockers if code == "structured:contract_failed"], [code for code in expected_p05_blockers if code == "structured:contract_failed"], "PROTECTION_P30_NEW_05_STRUCTURED"),
        ("P30_NEW_05_scope_blocker_preserved", [code for code in p05_blockers if code == "scope:adjacent_evidence_substituted_for_primary"], [code for code in expected_p05_blockers if code == "scope:adjacent_evidence_substituted_for_primary"], "PROTECTION_P30_NEW_05_SCOPE"),
        ("P30_NEW_05_genuine_action_blocker_preserved", [code for code in p05_blockers if code == "boundary:genuine_positive_management_action"], [code for code in expected_p05_blockers if code == "boundary:genuine_positive_management_action"], "PROTECTION_P30_NEW_05_GENUINE_ACTION"),
    )
    for case_id, observed_codes, expected_codes, code in p05_checks:
        _start_case(harness_state, "protections", case_id)
        _require(bool(expected_codes) and observed_codes == expected_codes, code, f"protections.{case_id}", expected_codes, observed_codes)
        _pass_case(harness_state, "protections", case_id, {"preserved": True, "expected_codes": expected_codes, "observed_codes": observed_codes, "value_count_order_identity": True})

    qv3_checks = (
        ("QV3_019_genuine_action_blocker_preserved", [code for code in qv3_blockers if code == "boundary:genuine_positive_management_action"], [code for code in expected_qv3_blockers if code == "boundary:genuine_positive_management_action"], "PROTECTION_QV3_019_GENUINE_ACTION"),
        ("QV3_019_typed_blocker_preserved", exact_category(qv3_blockers, "typed"), exact_category(expected_qv3_blockers, "typed"), "PROTECTION_QV3_019_TYPED"),
        ("QV3_019_relation_blocker_preserved", exact_category(qv3_blockers, "relation"), exact_category(expected_qv3_blockers, "relation"), "PROTECTION_QV3_019_RELATION"),
    )
    for case_id, observed_codes, expected_codes, code in qv3_checks:
        _start_case(harness_state, "protections", case_id)
        _require(bool(expected_codes) and observed_codes == expected_codes, code, f"protections.{case_id}", expected_codes, observed_codes)
        _pass_case(harness_state, "protections", case_id, {"preserved": True, "expected_codes": expected_codes, "observed_codes": observed_codes, "value_count_order_identity": True})

    _start_case(harness_state, "protections", "QV3_019_citation_blocker_preserved")
    qv3_invariants = phase_progress["QV3_019"]["phase_records"]["true_invariants"]
    expected_qv3_invariants = expected_phase_progress["QV3_019"]["phase_records"]["true_invariants"]
    _require(qv3_invariants == expected_qv3_invariants, "PROTECTION_QV3_019_TRUE_INVARIANT_IDENTITY", "protections.QV3_019.true_invariants", expected_qv3_invariants, qv3_invariants)
    _require(qv3_invariants["provenance_result"] == "pass", "PROTECTION_QV3_019_PROVENANCE", "protections.QV3_019.provenance")
    _require("citation_status" in qv3_invariants["provenance_invariant_fields"], "PROTECTION_QV3_019_CITATION", "protections.QV3_019.citation")
    _pass_case(harness_state, "protections", "QV3_019_citation_blocker_preserved", {
        "citation_protection_representation": "citation_status_true_invariant",
        "citation_status_frozen": True,
        "provenance_result": "pass",
        "v4_true_invariant_record_identity": True,
    })

    return {
        "status": "pass",
        "cases": _completed_case_records(harness_state, "protections"),
        "unique_delta_sample": "P30_NEW_03",
        "six_sample_no_delta": True,
        "QV3_019_genuine_action_typed_relation_citation_preserved": True,
        "P30_NEW_05_typed_relation_structured_scope_genuine_action_preserved": True,
        "automatic_control_false_count": 7,
    }


async def _run_layer(state: dict[str, Any], name: str, action: Callable[[], Any]) -> Any:
    _require(state["unstarted_layers"] and state["unstarted_layers"][0] == name, "LAYER_ORDER", f"layers.{name}.order")
    try:
        result = action()
        if inspect.isawaitable(result):
            result = await result
    except BaseException as exc:
        _fail_active_case(state, name, exc)
        state["unstarted_layers"].pop(0)
        state["failed_layer"] = name
        state["status"] = "failed_closed"
        state["first_failure"] = _safe_failure(exc)
        _publish_checkpoint(state)
        raise
    state["unstarted_layers"].pop(0)
    state["completed_layers"].append(name)
    state["layer_records"][name] = result
    if name == "runner_fake":
        state["fake_cases"] = result["cases"]
    elif name == "timeout_cancellation":
        state["timing_cases"] = result["cases"]
    elif name == "historical_ledger":
        state["ledger_cases"] = result["cases"]
    elif name == "independent_fingerprint":
        state["fingerprint_records"] = result["records"]
    elif name == "stored_answer_counterfactual":
        state["counterfactual"] = result
    elif name == "protections":
        state["protection_checks"] = result
    _publish_checkpoint(state)
    return result


async def _execute_validation(state: dict[str, Any]) -> None:
    runtime: dict[str, Any] = {}

    def static_action() -> dict[str, Any]:
        authorities = _load_primary_authorities()
        runtime["authorities"] = authorities
        return _static_source(authorities)

    await _run_layer(state, "static_source", static_action)
    authorities: Authorities = runtime["authorities"]
    await _run_layer(state, "runner_fake", lambda: _runner_fake(authorities, state))
    await _run_layer(state, "timeout_cancellation", lambda: _timeout_cancellation(authorities, state))
    await _run_layer(state, "historical_ledger", lambda: _historical_ledger(authorities, state))
    await _run_layer(state, "coupled_integration", lambda: _coupled_integration(authorities, state))
    await _run_layer(state, "independent_fingerprint", lambda: _independent_fingerprint(authorities, state))
    await _run_layer(state, "stored_answer_counterfactual", lambda: _stored_answer_counterfactual(authorities, runtime, state))
    await _run_layer(state, "protections", lambda: _protections(runtime, state))
    await _run_layer(state, "interpretation", lambda: {
        "status": "pass",
        "claim": "prospective_rc3_hook_instrumented_v1 forward-only internal no-API validation passed under frozen validation identities",
        "old_runner_equivalence": False,
        "provider_or_API_authority": False,
    })
    _require(state["completed_layers"] == list(LAYER_ORDER), "LAYER_COMPLETION", "layers.completed")
    state["status"] = "pass"
    state["first_failure"] = None
    _publish_checkpoint(state)


def _preflight_failure(exc: BaseException) -> NoReturn:
    label = exc.code if isinstance(exc, ValidationFailure) else "UNEXPECTED_PREFLIGHT_FAILURE"
    if label not in {
        "CLI_SHA_INVALID", "IMPLEMENTATION_NOTE_CLI_SHA_INVALID",
        "IMPLEMENTATION_NOTE_SYMLINK", "IMPLEMENTATION_NOTE_MISSING",
        "IMPLEMENTATION_NOTE_NOT_REGULAR_FILE", "IMPLEMENTATION_NOTE_IDENTITY_MISMATCH",
        "PLAN_APPROVAL_MISMATCH", "SUPPORT_NOTE_APPROVAL_MISMATCH",
        "RUN_ID_MISMATCH", "HARNESS_IDENTITY_MISMATCH", "PLAN_IDENTITY_MISMATCH",
        "SUPPORT_NOTE_IDENTITY_MISMATCH", "FROZEN_FILE_MISSING",
        "FROZEN_FILE_IDENTITY_MISMATCH", "ARTIFACT_BYTES_MISMATCH",
        "VALIDATION_OUTPUT_NOT_FRESH", "VALIDATION_RESULT_NOT_FRESH",
    }:
        label = "UNEXPECTED_PREFLIGHT_FAILURE"
    print(
        f"NO_API_VALIDATION_PREFLIGHT_FAILED code={label} api=0 provider=0 network=0 retrieval=0 generation=0 dry_run=0 replay=0",
        file=sys.stderr,
    )
    raise SystemExit(1)


def main() -> None:
    args = _parse_args()
    try:
        identities = _pre_import_gate(args)
    except BaseException as exc:
        _preflight_failure(exc)

    sys.dont_write_bytecode = True
    RESULT_DIR.mkdir()
    state = _initial_state(identities)
    _publish_checkpoint(state)
    try:
        asyncio.run(_execute_validation(state))
    except BaseException as exc:
        if state["first_failure"] is None:
            state["status"] = "failed_closed"
            state["failed_layer"] = state["unstarted_layers"][0] if state["unstarted_layers"] else "result_publication"
            state["first_failure"] = _safe_failure(exc)
        _publish_result(state)
        raise SystemExit(1)
    _publish_result(state)


if __name__ == "__main__":
    main()
