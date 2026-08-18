#!/usr/bin/env python3
"""Identity-gated prospective RC3 hold7 observation harness.

Project authority is imported only after the complete no-generation preflight.
The runner-owned one-shot thunk is bound explicitly to this harness's atomic
attempt ledger through the narrow provider_call_envelope interface.
"""

from __future__ import annotations

import csv
import asyncio
import hashlib
import importlib.util
import json
import os
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Awaitable, Callable, NoReturn


STAGE = (
    "bounded_prospective_RC3_hold7_API_observation_"
    "preflight_and_execution_implementation_only"
)
SCHEMA_VERSION = "prospective_rc3_hold7_invocation_v1"
SELF_SHA256 = "<SELF_SHA256>"
PLAN_SHA256 = "5024eee935bfd834d13e02a3add6f23b941f2752881e7e1485a74177c0bdced5"
MODEL_LITERAL = "Qwen/Qwen2.5-14B-Instruct"
PYTHON_EXECUTABLE_RELATIVE_PATH = ".venv/bin/python"
HARNESS_RELATIVE_PATH = (
    "results_v3/min_exec_v1/execute_prospective_RC3_hold7_API_observation.py"
)
PLAN_RELATIVE_PATH = (
    "results_v3/min_exec_v1/"
    "min_exec_v1_prospective_RC3_hold7_API_observation_plan.md"
)
FROZEN_RUN_ID = "20260716_qwen25_14b_rc3_hold7_once_01"
RUN_DIRECTORY_RELATIVE_PATH = (
    "results_v3/min_exec_v1/prospective_RC3_hold7_API_observation_"
    + FROZEN_RUN_ID
)
PROVIDER_ATTEMPT_BUDGET = 7
FROZEN_PYTHON_VERSION = "3.11.15"

ProviderInvokeOnce = Callable[[], Awaitable[str]]
ProviderCallEnvelope = Callable[
    [str, int, str, ProviderInvokeOnce],
    Awaitable[str],
]

HOLD7_ORDER = (
    "P30_NEW_01",
    "QV3_006",
    "P30_NEW_04",
    "QV3_013",
    "P30_NEW_03",
    "QV3_019",
    "P30_NEW_05",
)

GENERATION_CONTRACT = {
    "model": MODEL_LITERAL,
    "temperature": 0.0,
    "top_p": 1.0,
    "max_tokens": 2048,
    "stream": False,
    "requested_seed": 0,
    "frequency_penalty": 0.0,
    "presence_penalty": 0.0,
    "stop": None,
    "n": 1,
    "timeout_seconds": 180.0,
    "concurrency": 1,
    "sdk_retry_count": 0,
    "wrapper_network_retry_count": 0,
    "application_regeneration_count": 0,
    "citation_retry_count": 0,
    "fallback_count": 0,
    "cache_read_enabled": False,
    "cache_write_enabled": False,
    "cache_substitution_count": 0,
}

RUNNER_ARGUMENT_VECTOR = (
    "--questions",
    "results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv",
    "--triples",
    "aquaculture_triples_v3.tsv",
    "--paths",
    "aquaculture_reasoning_paths_v3.md",
    "--output",
    RUN_DIRECTORY_RELATIVE_PATH + "/final_method_hold7_api_output.md",
    "--sample-ids",
    ",".join(HOLD7_ORDER),
    "--final-method-convergence-mode",
    "--final-method-rc1-protocol",
    "--final-method-rc2-acceptance-contract",
    "--final-method-rc3-occurrence-polarity-contract",
    "--skip-dotenv",
    "--disable-validation-layer",
    "--max-id-retry",
    "0",
    "--concurrency",
    "1",
)

# Project-local prompt, retrieval, detector, controller, taxonomy, evaluation,
# protocol, provider-wrapper, and wrapper-import closure plus immutable inputs.
FROZEN_FILE_SHA256 = {
    "run_evidence_constrained_path_tests_v3.py": (
        "e7029d4883af24eb82d2734fd68d8a37e471985160154c50c502b1cd94f573d2"
    ),
    "evidence_constrained_explanation_controller_v1.py": (
        "63830fb57569eaf645d8c35918eea55aa25c4b867b03ff777f8800fd2ef96e70"
    ),
    "semantic_boundary_taxonomy.py": (
        "5fedf6f9a761668542c6e54d6a39bd70ab74841932ae3ac5747b3781179d1113"
    ),
    "evaluation_engine_v1.py": (
        "a2d69d04e510ddf0040764ecb06a22b1d99ca19dd0f3c33e358a276559e1f114"
    ),
    "experimental_protocol_v1.py": (
        "8c0db440eac97cb2e90d958a0d655ba1f672f3f92c2d0efa8bf576328429de86"
    ),
    "run_structured_path_tests_v3.py": (
        "c1ea5de5bd9a0e821d48ba500bcee9f2a07f53cd9fcc33f421e74e18f2ac39a4"
    ),
    "run_no_retrieval_tests_v3.py": (
        "50848687f1e77505fb2aba71baaee5d0246d80f90788f3398b4adb7854284b95"
    ),
    "lightrag/llm/openai.py": (
        "455ad445877b3b2d4e4d26ec3797715e88c634854fa5f85e5272175b4343cc95"
    ),
    "lightrag/utils.py": (
        "b8666c604101631bcd07b0928ef964d6769dc7ead465e57292cbc3e564c813c0"
    ),
    "lightrag/types.py": (
        "8068ed0be2af8ccb801d0f6764b03d9dca276a82ce1a86ac1d763283726ffbb9"
    ),
    "lightrag/api/__init__.py": (
        "142ff8e756ee96a325463f0d810f252bc0a0859447dcbaa727d247c8d2fc13d4"
    ),
    "results_v3/final_min030_stage_result/"
    "v3_2_small_issue_focused_hold7_input.tsv": (
        "0bf7c8358238d4395c1ff257c9b80a9d39a8e50d0be8e51fd374fb92351811bf"
    ),
    "aquaculture_triples_v3.tsv": (
        "17ec4c418d6be4b2454d378dbd6f8beb9882a366def88fbe8c4bc611517b7644"
    ),
    "aquaculture_reasoning_paths_v3.md": (
        "718934c94db880f80bae9b70543fa249d4a7ebd0d9808a6190ea2e6094700a69"
    ),
    "results_v3/min_exec_v1/"
    "min_exec_v1_RC3_existing_RC2_fresh_artifact_replay_result_v4.md": (
        "31493b6dd82f0b9b4d92af1057b4432bf8e06a873696bc5358ef76c95f104527"
    ),
    "results_v3/min_exec_v1/"
    "min_exec_v1_RC3_existing_RC2_fresh_artifact_replay_v4_completion_review.md": (
        "b3a412e919df44e152400bea090fa3be97093f708429c4529869e75af6904f57"
    ),
    ".venv/pyvenv.cfg": (
        "d3bdcda64c762b963f67c9886583ff5c6a49e33c07ebc6e7a6b5ef955ac12f5d"
    ),
    ".venv/bin/python": (
        "6ea653217312720b1c08d95abe7d32e8843b5e1c3707b173bc128dd5c01e5450"
    ),
    ".venv/lib/python3.11/site-packages/openai-2.38.0.dist-info/METADATA": (
        "4e78b9446f14b7ea08651c1c577113801fc8cd192700096f6b446ed8af2426ef"
    ),
    ".venv/lib/python3.11/site-packages/openai/__init__.py": (
        "79e06426d1184e621ce43a356f4dc8b31e975d633293e2c6536f40fb0955f5b8"
    ),
    ".venv/lib/python3.11/site-packages/openai/_client.py": (
        "26302cea9533aa1c9b1ce433708978fa0e1704a1d8d326eb0ede5e0347fe876a"
    ),
    ".venv/lib/python3.11/site-packages/openai/_base_client.py": (
        "de8a3777d353122a242dd7376bf814668d7557675b81fe36b994d3f65a598c83"
    ),
    ".venv/lib/python3.11/site-packages/openai/_constants.py": (
        "5a60b0813e2d1a616c4ab96d6f6e9fddb33c7ed532158933877d8dcb9ca5f92a"
    ),
    ".venv/lib/python3.11/site-packages/openai/_exceptions.py": (
        "d8032cda3acc18a75386e641fe1b57f84512aa2107243fe47e8c8c5b1eaf119b"
    ),
    ".venv/lib/python3.11/site-packages/openai/_types.py": (
        "3947cc81519a2390adb44798be0215c86068b99a318e95ef0e2215235323258f"
    ),
    ".venv/lib/python3.11/site-packages/openai/resources/chat/completions/"
    "completions.py": (
        "5b2bea4b7c3577128467c98f109cdc91f96a70b529707cbf2294a08f6f58eca6"
    ),
    ".venv/lib/python3.11/site-packages/httpx-0.28.1.dist-info/METADATA": (
        "febb9b0f8f3e80d57c8199c304f35c4336e8581d1d18d7983c92766b82793b25"
    ),
    ".venv/lib/python3.11/site-packages/httpx/_client.py": (
        "c43f941baefe58c91e96d00039e1868fe719d91453026d7db1647194563bff8d"
    ),
    ".venv/lib/python3.11/site-packages/httpx/_transports/default.py": (
        "03379a454c95c0271c4f2c8d25ec437f49f57457f3cf2769748420bf0ecf2e79"
    ),
    ".venv/lib/python3.11/site-packages/httpcore-1.0.9.dist-info/METADATA": (
        "fe2d4fda6199128978779e0cf27f3c045c531863fcdd987eacc74f3a18d41c21"
    ),
    ".venv/lib/python3.11/site-packages/httpcore/_async/connection.py": (
        "e8e70f5ea3047dcd01537f3ffa21d4343775bca4937365154f4f57a8d6ff04e9"
    ),
    ".venv/lib/python3.11/site-packages/httpcore/_async/connection_pool.py": (
        "0ce210dacd9909ff6a7f0c61ccca6b4cf2ea08bf0ec465e2285eaa447c6f5726"
    ),
}

ALLOWED_PREFLIGHT_FAILURE_CODES = frozenset(
    {
        "CLI_INVALID",
        "PLAN_IDENTITY_MISMATCH",
        "HARNESS_IDENTITY_MISMATCH",
        "INVOCATION_MANIFEST_MISMATCH",
        "ENV_LITERAL_MISMATCH",
        "PROVIDER_INPUT_NAMES_MISSING",
        "RUNTIME_IDENTITY_MISMATCH",
        "FROZEN_IDENTITY_MISMATCH",
        "HOLD7_ORDER_MISMATCH",
        "OUTPUT_NOT_FRESH",
        "CONTRACT_MISMATCH",
        "INTERNAL_PREFLIGHT_FAILURE",
    }
)


class PreflightFailure(Exception):
    """Carries only an allowlisted, non-sensitive failure code."""

    def __init__(self, code: str) -> None:
        super().__init__(code)
        self.code = code


@dataclass(frozen=True)
class InvocationArguments:
    approved_plan_sha256: str
    approved_harness_sha256: str
    approved_invocation_manifest_sha256: str
    frozen_run_id: str


@dataclass
class AttemptRecord:
    sequence: int
    sample_id: str
    request_fingerprint: str
    state: str
    wrapper_invocation_count: int


class AttemptLedger:
    """Atomic ledger bound to the runner-owned provider thunk."""

    def __init__(self, ledger_path: Path) -> None:
        self.ledger_path = ledger_path
        self.records: list[AttemptRecord] = []

    def _payload(self) -> dict[str, object]:
        return {
            "schema_version": "prospective_rc3_attempt_ledger_v1",
            "attempt_budget": PROVIDER_ATTEMPT_BUDGET,
            "sample_order": list(HOLD7_ORDER),
            "records": [record.__dict__.copy() for record in self.records],
        }

    def _atomic_write(self) -> None:
        temp_path = self.ledger_path.with_name(self.ledger_path.name + ".tmp")
        if temp_path.exists() or temp_path.is_symlink():
            raise RuntimeError("ledger temporary path is not fresh")
        text = json.dumps(
            self._payload(),
            ensure_ascii=False,
            sort_keys=True,
            separators=(",", ":"),
        )
        try:
            temp_path.write_text(text, encoding="utf-8")
            os.replace(temp_path, self.ledger_path)
        except BaseException:
            if temp_path.exists() or temp_path.is_symlink():
                temp_path.unlink()
            raise

    def record_intent(
        self,
        sample_id: str,
        sequence: int,
        request_fingerprint: str,
    ) -> None:
        expected_sequence = len(self.records) + 1
        if sequence != expected_sequence:
            raise RuntimeError("provider attempt sequence mismatch")
        if sequence > PROVIDER_ATTEMPT_BUDGET:
            raise RuntimeError("provider attempt budget exceeded")
        if HOLD7_ORDER[sequence - 1] != sample_id:
            raise RuntimeError("provider attempt out of order")
        if any(record.sample_id == sample_id for record in self.records):
            raise RuntimeError("second sample intent prohibited")
        if not _is_lower_sha256(request_fingerprint):
            raise RuntimeError("provider request fingerprint invalid")
        self.records.append(
            AttemptRecord(
                sequence,
                sample_id,
                request_fingerprint,
                "intent",
                0,
            )
        )
        try:
            self._atomic_write()
        except BaseException:
            self.records.pop()
            raise

    def mark_invoking(self, sequence: int) -> None:
        record = self._record(sequence)
        if record.state != "intent" or record.wrapper_invocation_count != 0:
            raise RuntimeError("second wrapper invocation prohibited")
        previous_state = record.state
        record.state = "invoking"
        try:
            self._atomic_write()
        except BaseException:
            record.state = previous_state
            raise

    def mark_terminal(self, sequence: int, state: str) -> None:
        if state not in {"returned", "failed", "unknown"}:
            raise RuntimeError("invalid terminal attempt state")
        record = self._record(sequence)
        if record.state != "invoking" or record.wrapper_invocation_count != 0:
            raise RuntimeError("attempt terminal transition prohibited")
        previous_state = record.state
        previous_invocation_count = record.wrapper_invocation_count
        record.state = state
        record.wrapper_invocation_count = 1
        try:
            self._atomic_write()
        except BaseException:
            record.state = previous_state
            record.wrapper_invocation_count = previous_invocation_count
            raise

    def _record(self, sequence: int) -> AttemptRecord:
        if sequence < 1 or sequence > len(self.records):
            raise RuntimeError("unknown attempt sequence")
        return self.records[sequence - 1]

    def assert_complete(self) -> None:
        if len(self.records) != PROVIDER_ATTEMPT_BUDGET:
            raise RuntimeError("provider attempt ledger incomplete")
        if tuple(record.sample_id for record in self.records) != HOLD7_ORDER:
            raise RuntimeError("provider attempt ledger order mismatch")
        if any(
            record.state != "returned" or record.wrapper_invocation_count != 1
            for record in self.records
        ):
            raise RuntimeError("provider attempt ledger terminal state mismatch")


def _is_unknown_provider_exception(exc: BaseException) -> bool:
    if isinstance(exc, (TimeoutError, ConnectionError, asyncio.CancelledError)):
        return True
    return type(exc).__name__ in {
        "APITimeoutError",
        "APIConnectionError",
        "ConnectError",
        "ConnectTimeout",
        "ReadError",
        "ReadTimeout",
        "WriteError",
        "WriteTimeout",
        "PoolTimeout",
    }


def _build_provider_call_envelope(ledger: AttemptLedger) -> ProviderCallEnvelope:
    async def provider_call_envelope(
        sample_id: str,
        sequence: int,
        request_fingerprint: str,
        invoke_once: ProviderInvokeOnce,
    ) -> str:
        ledger.record_intent(sample_id, sequence, request_fingerprint)
        ledger.mark_invoking(sequence)
        try:
            returned_object = await invoke_once()
        except BaseException as provider_exc:
            terminal_state = (
                "unknown" if _is_unknown_provider_exception(provider_exc) else "failed"
            )
            try:
                ledger.mark_terminal(sequence, terminal_state)
            except BaseException as ledger_exc:
                raise RuntimeError(
                    "atomic provider ledger terminal write failed"
                ) from ledger_exc
            raise
        try:
            ledger.mark_terminal(sequence, "returned")
        except BaseException as ledger_exc:
            raise RuntimeError(
                "atomic provider ledger terminal write failed"
            ) from ledger_exc
        return returned_object

    return provider_call_envelope


def _project_root() -> Path:
    return Path(__file__).resolve().parents[2]


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as file_obj:
        for chunk in iter(lambda: file_obj.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _is_lower_sha256(value: str) -> bool:
    return re.fullmatch(r"[0-9a-f]{64}", value) is not None


def _parse_exact_cli(argv: list[str]) -> InvocationArguments:
    expected_flags = (
        "--approved-plan-sha256",
        "--approved-harness-sha256",
        "--approved-invocation-manifest-sha256",
        "--frozen-run-id",
    )
    if len(argv) != 9 or tuple(argv[1::2]) != expected_flags:
        raise PreflightFailure("CLI_INVALID")
    values = tuple(argv[2::2])
    if not all(values):
        raise PreflightFailure("CLI_INVALID")
    return InvocationArguments(*values)


def _normalized_argv(argv: list[str]) -> list[str]:
    flag = "--approved-invocation-manifest-sha256"
    positions = [index for index, value in enumerate(argv) if value == flag]
    if positions != [5] or positions[0] + 1 >= len(argv):
        raise PreflightFailure("INVOCATION_MANIFEST_MISMATCH")
    normalized = list(argv)
    normalized[positions[0] + 1] = SELF_SHA256
    return normalized


def _canonical_invocation_manifest(
    argv: list[str], args: InvocationArguments
) -> tuple[dict[str, object], bytes, str]:
    manifest: dict[str, object] = {
        "schema_version": SCHEMA_VERSION,
        "python_executable_relative_path": PYTHON_EXECUTABLE_RELATIVE_PATH,
        "harness_relative_path": HARNESS_RELATIVE_PATH,
        "argv": _normalized_argv(argv),
        "LLM_MODEL": MODEL_LITERAL,
        "PYTHONDONTWRITEBYTECODE": "1",
        "frozen_run_id": FROZEN_RUN_ID,
        "plan_sha256": PLAN_SHA256,
        "harness_sha256": args.approved_harness_sha256,
        "invocation_manifest_sha256": SELF_SHA256,
    }
    canonical_bytes = json.dumps(
        manifest,
        ensure_ascii=False,
        sort_keys=True,
        separators=(",", ":"),
    ).encode("utf-8")
    observed_sha256 = hashlib.sha256(canonical_bytes).hexdigest()
    return manifest, canonical_bytes, observed_sha256


def _check_file_identities(root: Path) -> None:
    for relative_path, expected_sha256 in FROZEN_FILE_SHA256.items():
        path = root / relative_path
        if not path.is_file() or _sha256_file(path) != expected_sha256:
            raise PreflightFailure("FROZEN_IDENTITY_MISMATCH")


def _check_hold7_order(root: Path) -> None:
    path = root / (
        "results_v3/final_min030_stage_result/"
        "v3_2_small_issue_focused_hold7_input.tsv"
    )
    try:
        with path.open("r", encoding="utf-8", newline="") as file_obj:
            reader = csv.DictReader(file_obj, delimiter="\t")
            if reader.fieldnames is None or "question_id" not in reader.fieldnames:
                raise PreflightFailure("HOLD7_ORDER_MISMATCH")
            observed = tuple(row["question_id"] for row in reader)
    except PreflightFailure:
        raise
    except BaseException as exc:
        raise PreflightFailure("HOLD7_ORDER_MISMATCH") from exc
    if observed != HOLD7_ORDER:
        raise PreflightFailure("HOLD7_ORDER_MISMATCH")


def _check_fresh_output(root: Path) -> None:
    run_dir = root / RUN_DIRECTORY_RELATIVE_PATH
    planned_paths = (
        run_dir,
        run_dir / "run_manifest.json",
        run_dir / "run_manifest.json.tmp",
        run_dir / "attempt_ledger.json",
        run_dir / "attempt_ledger.json.tmp",
        run_dir / "observation_summary.md",
        run_dir / "observation_summary.md.tmp",
        run_dir / "final_method_hold7_api_output.md",
        run_dir / "final_method_hold7_api_output.md.tmp",
        run_dir / "samples",
    )
    if any(path.exists() or path.is_symlink() for path in planned_paths):
        raise PreflightFailure("OUTPUT_NOT_FRESH")


def _check_contract_constants() -> None:
    expected_zeroes = (
        "sdk_retry_count",
        "wrapper_network_retry_count",
        "application_regeneration_count",
        "citation_retry_count",
        "fallback_count",
        "cache_substitution_count",
    )
    if any(GENERATION_CONTRACT[key] != 0 for key in expected_zeroes):
        raise PreflightFailure("CONTRACT_MISMATCH")
    if GENERATION_CONTRACT["cache_read_enabled"] is not False:
        raise PreflightFailure("CONTRACT_MISMATCH")
    if GENERATION_CONTRACT["cache_write_enabled"] is not False:
        raise PreflightFailure("CONTRACT_MISMATCH")
    if PROVIDER_ATTEMPT_BUDGET != len(HOLD7_ORDER):
        raise PreflightFailure("CONTRACT_MISMATCH")
    required_runner_flags = {
        "--final-method-convergence-mode",
        "--final-method-rc1-protocol",
        "--final-method-rc2-acceptance-contract",
        "--final-method-rc3-occurrence-polarity-contract",
        "--skip-dotenv",
        "--disable-validation-layer",
    }
    if not required_runner_flags.issubset(set(RUNNER_ARGUMENT_VECTOR)):
        raise PreflightFailure("CONTRACT_MISMATCH")
    forbidden_runner_flags = {
        "--dry-run",
        "--retry-on-invalid-ids",
        "--enable-stability-controller",
    }
    if forbidden_runner_flags & set(RUNNER_ARGUMENT_VECTOR):
        raise PreflightFailure("CONTRACT_MISMATCH")


def _load_frozen_runner(root: Path) -> object:
    runner_path = root / "run_evidence_constrained_path_tests_v3.py"
    module_name = "_prospective_rc3_frozen_runner"
    spec = importlib.util.spec_from_file_location(module_name, runner_path)
    if spec is None or spec.loader is None:
        raise RuntimeError("frozen runner import specification unavailable")
    module = importlib.util.module_from_spec(spec)
    root_text = str(root)
    inserted_root = root_text not in sys.path
    if inserted_root:
        sys.path.insert(0, root_text)
    sys.modules[module_name] = module
    try:
        spec.loader.exec_module(module)
    except BaseException:
        sys.modules.pop(module_name, None)
        raise
    finally:
        if inserted_root:
            try:
                sys.path.remove(root_text)
            except ValueError:
                pass
    return module


def _preflight(argv: list[str]) -> None:
    args = _parse_exact_cli(argv)
    root = _project_root()
    if Path.cwd().resolve() != root:
        raise PreflightFailure("RUNTIME_IDENTITY_MISMATCH")
    if argv[0] != HARNESS_RELATIVE_PATH:
        raise PreflightFailure("INVOCATION_MANIFEST_MISMATCH")
    if args.approved_plan_sha256 != PLAN_SHA256:
        raise PreflightFailure("PLAN_IDENTITY_MISMATCH")
    if _sha256_file(root / PLAN_RELATIVE_PATH) != PLAN_SHA256:
        raise PreflightFailure("PLAN_IDENTITY_MISMATCH")
    if not _is_lower_sha256(args.approved_harness_sha256):
        raise PreflightFailure("HARNESS_IDENTITY_MISMATCH")
    if _sha256_file(Path(__file__).resolve()) != args.approved_harness_sha256:
        raise PreflightFailure("HARNESS_IDENTITY_MISMATCH")
    if not _is_lower_sha256(args.approved_invocation_manifest_sha256):
        raise PreflightFailure("INVOCATION_MANIFEST_MISMATCH")
    if args.frozen_run_id != FROZEN_RUN_ID:
        raise PreflightFailure("INVOCATION_MANIFEST_MISMATCH")
    _, _, manifest_sha256 = _canonical_invocation_manifest(argv, args)
    if manifest_sha256 != args.approved_invocation_manifest_sha256:
        raise PreflightFailure("INVOCATION_MANIFEST_MISMATCH")
    if os.environ.get("LLM_MODEL") != MODEL_LITERAL:
        raise PreflightFailure("ENV_LITERAL_MISMATCH")
    if os.environ.get("PYTHONDONTWRITEBYTECODE") != "1":
        raise PreflightFailure("ENV_LITERAL_MISMATCH")
    # Presence only: values are never read, hashed, logged, or serialized.
    if not all(
        name in os.environ
        for name in ("SILICONFLOW_API_KEY", "SILICONFLOW_BASE_URL")
    ):
        raise PreflightFailure("PROVIDER_INPUT_NAMES_MISSING")
    expected_executable = (root / PYTHON_EXECUTABLE_RELATIVE_PATH).resolve()
    if Path(sys.executable).resolve() != expected_executable:
        raise PreflightFailure("RUNTIME_IDENTITY_MISMATCH")
    if sys.version.split()[0] != FROZEN_PYTHON_VERSION:
        raise PreflightFailure("RUNTIME_IDENTITY_MISMATCH")
    _check_file_identities(root)
    _check_hold7_order(root)
    _check_contract_constants()
    _check_fresh_output(root)


def _publish_preflight_failure(code: str) -> NoReturn:
    safe_code = (
        code
        if code in ALLOWED_PREFLIGHT_FAILURE_CODES
        else "INTERNAL_PREFLIGHT_FAILURE"
    )
    print(
        f"PREFLIGHT_FAILED code={safe_code} provider_attempt_count=0",
        file=sys.stderr,
    )
    raise SystemExit(1)


async def _run_after_preflight(root: Path) -> None:
    runner = _load_frozen_runner(root)
    runner_async_main = getattr(runner, "async_main", None)
    if not callable(runner_async_main):
        raise RuntimeError("frozen runner async entry unavailable")
    ledger = AttemptLedger(
        root / RUN_DIRECTORY_RELATIVE_PATH / "attempt_ledger.json"
    )
    provider_call_envelope = _build_provider_call_envelope(ledger)
    await runner_async_main(
        argv=RUNNER_ARGUMENT_VECTOR,
        provider_call_envelope=provider_call_envelope,
    )
    ledger.assert_complete()


def _publish_observation_failure() -> NoReturn:
    print(
        "OBSERVATION_FAILED code=RUNNER_PROVIDER_OR_LEDGER_FAILURE",
        file=sys.stderr,
    )
    raise SystemExit(1)


def main() -> None:
    try:
        _preflight(sys.argv)
    except PreflightFailure as exc:
        _publish_preflight_failure(exc.code)
    except BaseException:
        _publish_preflight_failure("INTERNAL_PREFLIGHT_FAILURE")
    try:
        asyncio.run(_run_after_preflight(_project_root()))
    except BaseException:
        _publish_observation_failure()


if __name__ == "__main__":
    main()
