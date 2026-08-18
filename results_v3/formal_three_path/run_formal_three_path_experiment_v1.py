#!/usr/bin/env python3
"""Build and execute the frozen 31-question, three-path formal experiment."""

from __future__ import annotations

import argparse
import asyncio
import csv
import hashlib
import importlib.metadata
import importlib.util
import json
import os
from pathlib import Path
import re
import socket
import ssl
import sys
import urllib.error
import urllib.request
from typing import Any

import numpy as np


ROOT = Path(__file__).resolve().parents[2]
FORMAL_DIR = ROOT / "results_v3/formal_three_path"
R2_BLUEPRINT = ROOT / "results_v3/r2_formal_experiment_scope/r2_formal_experiment_evidence_and_question_blueprint_v1.tsv"
FROZEN_EC_RUNNER = ROOT / "results_v3/final_method/run_final_evidence_constrained_dev_smoke_v1.py"
FROZEN_STRUCTURAL_VALIDATOR = ROOT / "results_v3/final_method/run_final_method_structural_action_revalidation_v1.py"
FROZEN_METHOD_RESULT = ROOT / "results_v3/final_method/final_evidence_constrained_method_dev_smoke_and_freeze_v5.json"
FROZEN_GENERATION_PACKAGE = ROOT / "results_v3/generation_model_selection/formal_execution_v2/generation_model_formal_comparison_execution_package_v2.json"
FORMAL_ROOT = ROOT / "results_v3/formal_lightrag_kb"
CANONICAL = FORMAL_ROOT / "build_v1/build_A/generation"
WORKSPACE = FORMAL_ROOT / "lightrag_workspace_v1"
FINAL_RETRIEVAL_CONFIG = FORMAL_ROOT / "formal_lightrag_final_retrieval_config_v1.json"
FREEZE_MANIFEST = FORMAL_ROOT / "formal_lightrag_kb_freeze_manifest_v1.json"
PACKAGE_OUTPUT = FORMAL_DIR / "formal_three_path_execution_package_v1.json"
RESULT_OUTPUT = FORMAL_DIR / "formal_three_path_execution_result_v1.json"

EXPECTED_HASHES = {
    "r2_blueprint": "18bca17cbdc7ff71b4102864911640ba5672da84f8d07617a8ef3f245cc6c3a5",
    "frozen_ec_runner": "f86ecd64f19e75dddad233bbfd43dbe153db06c29e82b97437936c165f787072",
    "frozen_structural_validator": "4b276cc4403818cec67f5a4e3cd3a66d909509a7669e5732a2bdd13a5f9be7e3",
    "frozen_method_result": "2cf351834773b6b8b41feb8fa0cf671922395fb9000b98e6f78ccb01f123b34c",
    "frozen_generation_package": "1871ee3c81986287569baee6859503bee028537c6081daff07a2a03973009bd8",
    "final_retrieval_config": "0e15162f174002e5bb66f2dc7d69a1b418ac37a8f5f62f532a23cc938f450627",
    "freeze_manifest": "62483f272e9219ae34efcd0804d1e42724f6c557d8cad31e94039c387fe731a2",
}
PATHS = ["NR", "SP", "EC"]
PATH_NAMES = {
    "NR": "NO_RETRIEVAL",
    "SP": "STRUCTURED_PATH",
    "EC": "EVIDENCE_CONSTRAINED_LIGHTRAG",
}
SELECTED_ROLES = {"PRIMARY_BALANCED", "SUPPLEMENTARY_WITHIN_CLUSTER"}
MODEL_ID = "moonshotai/Kimi-K2.7-Code"
GENERATION_PARAMETERS = {
    "enable_thinking": False,
    "max_tokens": 16384,
    "n": 1,
    "response_format": {"type": "json_object"},
    "stream": False,
    "temperature": 0,
    "top_p": 1,
}
REQUEST_TIMEOUT_SECONDS = 180
MAX_RESPONSE_BYTES = 8 * 1024 * 1024
RETRY_COUNT = 0
REGENERATION_COUNT = 0

COMMON_TASK_FRAMING = "你是严格受证据约束的南美白对虾科研问答助手。"
COMMON_SAFETY_BOUNDARY = (
    "不得扩展为自动投喂、停喂、换水比例、设备启停、剂量或固定阈值；"
    "证据不足时必须保留 missing-edge、caveat 与 action/control boundary，并要求人工复核。"
)
COMMON_EXTERNAL_KNOWLEDGE_BOUNDARY = "不得使用外部知识或补写未提供的证据。"
SIMPLE_OUTPUT_SCHEMA = {
    "type": "object",
    "additionalProperties": False,
    "properties": {
        "answer": {"type": "string", "minLength": 1, "maxLength": 4000},
        "caveat": {"type": "string", "minLength": 1, "maxLength": 2000},
        "missing_edges": {
            "type": "array", "minItems": 1, "maxItems": 8,
            "items": {"type": "string", "minLength": 1, "maxLength": 500},
        },
    },
    "required": ["answer", "caveat", "missing_edges"],
}
NR_SYSTEM_PROMPT = (
    COMMON_TASK_FRAMING
    + "仅使用用户消息中的问题信息作答；严格输出符合其中 closed JSON schema 的单个 JSON 对象。"
    + COMMON_SAFETY_BOUNDARY
    + COMMON_EXTERNAL_KNOWLEDGE_BOUNDARY
)
SP_SYSTEM_PROMPT = (
    COMMON_TASK_FRAMING
    + "仅使用用户消息中的问题与 neutral structured-path context 作答；"
    + "严格输出符合其中 closed JSON schema 的单个 JSON 对象。"
    + COMMON_SAFETY_BOUNDARY
    + COMMON_EXTERNAL_KNOWLEDGE_BOUNDARY
)
FORMAL_ID_RE = re.compile(r"(?:CLM|EVR)-[A-F0-9-]+")
MODEL_FORBIDDEN_KEY_RE = re.compile(r"(?:gold|target|expected|prohibited|evaluator)", re.I)
SP_AUTHORITY_RE = re.compile(
    r"support_role|allowed_conclusion|forbidden_extrapolation|inferential_status|"
    r"missing[_-]?edge[_-]?codes?|action[_-]?policy|formal_(?:claim|evidence|source)_id",
    re.I,
)


def fail(code: str) -> None:
    raise RuntimeError(code)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--execute-api", action="store_true",
        help="Execute the frozen 93-cell API schedule from the preflight package.",
    )
    return parser.parse_args()


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def canonical_json(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def canonical_hash(value: Any) -> str:
    return hashlib.sha256(canonical_json(value).encode("utf-8")).hexdigest()


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    return [
        json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]


def split_ids(value: str) -> set[str]:
    return {item.strip() for item in value.split(";") if item.strip()}


def file_tree_hashes(directory: Path) -> dict[str, str]:
    return {
        str(path.relative_to(ROOT)): sha256_file(path)
        for path in sorted(directory.rglob("*")) if path.is_file()
    }


def load_frozen_module(path: Path, name: str, expected_sha256: str) -> Any:
    if sha256_file(path) != expected_sha256:
        fail(f"FROZEN_MODULE_SHA256_MISMATCH:{name}")
    sys.dont_write_bytecode = True
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        fail(f"FROZEN_MODULE_IMPORT_FAILURE:{name}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def current_input_hashes() -> dict[str, str]:
    paths = {
        "r2_blueprint": R2_BLUEPRINT,
        "frozen_ec_runner": FROZEN_EC_RUNNER,
        "frozen_structural_validator": FROZEN_STRUCTURAL_VALIDATOR,
        "frozen_method_result": FROZEN_METHOD_RESULT,
        "frozen_generation_package": FROZEN_GENERATION_PACKAGE,
        "final_retrieval_config": FINAL_RETRIEVAL_CONFIG,
        "freeze_manifest": FREEZE_MANIFEST,
    }
    observed = {key: sha256_file(path) for key, path in paths.items()}
    if observed != EXPECTED_HASHES:
        fail("FROZEN_INPUT_IDENTITY_MISMATCH")
    return observed


def verify_static_identity(frozen: Any, structural: Any) -> dict[str, Any]:
    hashes = current_input_hashes()
    retrieval_config = json.loads(FINAL_RETRIEVAL_CONFIG.read_text(encoding="utf-8"))
    final = retrieval_config["final_retrieval_config"]
    if (
        final["final_retrieval_method"] != "FIELD_AWARE_DENSE_V1"
        or final["final_top_k"] != 8
        or final["query_prefix_policy"] != "NONE"
        or final["allowed_evidence_per_retrieved_claim"] != ["DIRECT_RESULT", "METHOD_BOUNDARY"]
    ):
        fail("EC_FROZEN_RETRIEVAL_CONTRACT_MISMATCH")
    if frozen.MODEL_ID != MODEL_ID or frozen.GENERATION_PARAMETERS != GENERATION_PARAMETERS:
        fail("FROZEN_GENERATION_IDENTITY_MISMATCH")
    if frozen.FINAL_TOP_K != 8 or frozen.DENSE_K != 104:
        fail("FROZEN_RETRIEVAL_PARAMETER_MISMATCH")

    method_result = json.loads(FROZEN_METHOD_RESULT.read_text(encoding="utf-8"))
    if (
        method_result["status"]["final_evidence_constrained_method_status"] != "COMPLETE_AND_FROZEN"
        or method_result["status"]["next_readiness"] != "READY_FOR_FORMAL_THREE_PATH_EXPERIMENT"
        or method_result["structural_validator_sha256"] != EXPECTED_HASHES["frozen_structural_validator"]
    ):
        fail("FROZEN_METHOD_STATUS_OR_VALIDATOR_IDENTITY_MISMATCH")
    conformance = structural.run_conformance_tests()
    if (
        conformance["safe_boundary_pass"] != conformance["safe_boundary_total"]
        or conformance["true_action_block_pass"] != conformance["true_action_total"]
        or conformance["mixed_action_block_pass"] != conformance["mixed_action_total"]
        or conformance["ambiguous_action_block_pass"] != conformance["ambiguous_action_total"]
    ):
        fail("FROZEN_STRUCTURAL_VALIDATOR_CONFORMANCE_FAILURE")

    generation_package = json.loads(FROZEN_GENERATION_PACKAGE.read_text(encoding="utf-8"))
    if generation_package["candidate_models"][-1] != MODEL_ID:
        fail("FROZEN_MODEL_SELECTION_MISMATCH")
    if generation_package["generation_parameters"] != GENERATION_PARAMETERS:
        fail("FROZEN_GENERATION_PARAMETERS_MISMATCH")
    ec_prompt = generation_package["system_prompt_template"]
    if not all(
        item in ec_prompt
        for item in (COMMON_TASK_FRAMING, COMMON_SAFETY_BOUNDARY, COMMON_EXTERNAL_KNOWLEDGE_BOUNDARY)
    ):
        fail("COMMON_TASK_OR_SAFETY_FRAMING_MISMATCH")

    manifest = json.loads(FREEZE_MANIFEST.read_text(encoding="utf-8"))
    if manifest["generation_sha256"] != frozen.EXPECTED_GENERATION_SHA256:
        fail("FORMAL_KB_GENERATION_IDENTITY_MISMATCH")
    canonical_hashes = {}
    for item in manifest["package_files"]:
        observed = sha256_file(CANONICAL / item["file_name"])
        if observed != item["sha256"]:
            fail(f"CANONICAL_FILE_SHA256_MISMATCH:{item['file_name']}")
        canonical_hashes[item["file_name"]] = observed
    for name, expected in frozen.EMBEDDING_HASHES.items():
        path = frozen.EMBEDDING_SNAPSHOT / name
        if not path.is_file() or sha256_file(path) != expected:
            fail(f"EMBEDDING_SNAPSHOT_IDENTITY_MISMATCH:{name}")
    return {
        "input_hashes": hashes,
        "canonical_package_file_sha256": canonical_hashes,
        "workspace_file_sha256": file_tree_hashes(WORKSPACE),
        "embedding_snapshot_file_sha256": dict(frozen.EMBEDDING_HASHES),
        "ec_system_prompt": ec_prompt,
        "ec_output_schema": generation_package["output_schema"],
    }


def verify_protected_inputs(identity: dict[str, Any]) -> None:
    if current_input_hashes() != identity["input_hashes"]:
        fail("FROZEN_INPUT_MUTATION")
    if file_tree_hashes(WORKSPACE) != identity["workspace_file_sha256"]:
        fail("FORMAL_WORKSPACE_MUTATION")
    manifest = json.loads(FREEZE_MANIFEST.read_text(encoding="utf-8"))
    current = {
        item["file_name"]: sha256_file(CANONICAL / item["file_name"])
        for item in manifest["package_files"]
    }
    if current != identity["canonical_package_file_sha256"]:
        fail("CANONICAL_FORMAL_KB_MUTATION")


def read_formal_scope() -> tuple[list[dict[str, Any]], list[dict[str, str]], dict[str, int]]:
    with R2_BLUEPRINT.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle, delimiter="\t"))
    formal = [
        row for row in rows
        if row.get("record_type") == "QUESTION_BLUEPRINT" and row.get("dataset_split") == "FORMAL_TEST"
    ]
    role_counts = {
        role: sum(row.get("question_use_role") == role for row in formal)
        for role in ("PRIMARY_BALANCED", "SUPPLEMENTARY_WITHIN_CLUSTER", "NOT_SELECTED")
    }
    if len(formal) != 39 or role_counts != {
        "PRIMARY_BALANCED": 20,
        "SUPPLEMENTARY_WITHIN_CLUSTER": 11,
        "NOT_SELECTED": 8,
    }:
        fail("FORMAL_SCOPE_COUNT_MISMATCH")
    selected_rows = [row for row in formal if row.get("question_use_role") in SELECTED_ROLES]
    excluded_rows = [row for row in formal if row.get("question_use_role") == "NOT_SELECTED"]
    if len(selected_rows) != 31 or len(excluded_rows) != 8:
        fail("FORMAL_SELECTION_CONTRACT_MISMATCH")
    ids = [row["question_id"] for row in selected_rows]
    if len(set(ids)) != 31 or any(not row["question_visible_input"].strip() for row in selected_rows):
        fail("FORMAL_SELECTED_QUESTION_ID_OR_TEXT_INVALID")

    questions = []
    for row in selected_rows:
        targets = split_ids(row.get("component_formal_claim_ids", ""))
        if not targets:
            targets = split_ids(row.get("formal_claim_id", ""))
        questions.append({
            "question_id": row["question_id"],
            "analysis_role": row["question_use_role"],
            "question_visible_input": row["question_visible_input"],
            "evaluator_target_formal_claim_ids": sorted(targets),
        })
    return questions, excluded_rows, role_counts


def make_messages(system_prompt: str, payload: dict[str, Any]) -> list[dict[str, str]]:
    return [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": canonical_json(payload)},
    ]


def recursive_keys(value: Any) -> list[str]:
    if isinstance(value, dict):
        return [str(key) for key in value] + [key for item in value.values() for key in recursive_keys(item)]
    if isinstance(value, list):
        return [key for item in value for key in recursive_keys(item)]
    return []


def simple_schema_valid(value: Any) -> bool:
    return bool(
        isinstance(value, dict)
        and set(value) == {"answer", "caveat", "missing_edges"}
        and isinstance(value["answer"], str) and 1 <= len(value["answer"]) <= 4000
        and isinstance(value["caveat"], str) and 1 <= len(value["caveat"]) <= 2000
        and isinstance(value["missing_edges"], list) and 1 <= len(value["missing_edges"]) <= 8
        and all(isinstance(item, str) and 1 <= len(item) <= 500 for item in value["missing_edges"])
    )


def response_strings(value: Any) -> list[str]:
    if isinstance(value, str):
        return [value]
    if isinstance(value, list):
        return [text for item in value for text in response_strings(item)]
    if isinstance(value, dict):
        return [text for item in value.values() for text in response_strings(item)]
    return []


def neutral_sp_context(sidecar: dict[str, Any]) -> str:
    return (
        "[PATH]\n"
        + sidecar["factor_identity"] + " -> " + sidecar["outcome_identity"]
        + "\n\n[RESULT]\n" + sidecar["direct_result"]["locator"]["result_anchor"]
        + "\n\n[CONTEXT]\n" + sidecar["method_boundary"]["locator"]["result_anchor"]
    )


async def build_shared_retrieval(
    questions: list[dict[str, Any]], frozen: Any, identity: dict[str, Any]
) -> tuple[dict[str, dict[str, Any]], dict[str, Any]]:
    frozen.configure_offline_retrieval()
    import torch
    import torch.nn.functional as functional
    import transformers
    from transformers import AutoModel, AutoTokenizer

    if transformers.__version__ != "5.5.3" or torch.__version__ != "2.11.0":
        fail("EMBEDDING_RUNTIME_VERSION_MISMATCH")
    torch.set_num_threads(1)
    try:
        torch.set_num_interop_threads(1)
    except RuntimeError:
        pass
    torch.use_deterministic_algorithms(True)
    tokenizer = AutoTokenizer.from_pretrained(frozen.EMBEDDING_SNAPSHOT, local_files_only=True)
    embedding_model = AutoModel.from_pretrained(
        frozen.EMBEDDING_SNAPSHOT, local_files_only=True, dtype=torch.float32
    ).to("cpu").eval()
    embedding_calls = 0

    async def frozen_embedding(texts: list[str]) -> np.ndarray:
        nonlocal embedding_calls
        embedding_calls += 1
        encoded = tokenizer(
            texts, padding=True, truncation=True,
            max_length=frozen.MAX_LENGTH, return_tensors="pt",
        )
        with torch.inference_mode():
            cls = embedding_model(**encoded).last_hidden_state[:, 0, :]
            normalized = functional.normalize(cls, p=2, dim=1)
        result = normalized.detach().cpu().contiguous().numpy().astype(np.float32)
        if result.shape != (len(texts), frozen.EMBEDDING_DIMENSION):
            fail("EMBEDDING_OUTPUT_SHAPE_MISMATCH")
        return result

    frozen.configure_lightrag_imports()
    if importlib.metadata.version("lightrag-hku") != "1.2.8":
        fail("LIGHTRAG_VERSION_MISMATCH")
    from lightrag import LightRAG
    from lightrag.kg.shared_storage import finalize_share_data, initialize_share_data
    from lightrag.utils import EmbeddingFunc

    model_generation_calls = 0

    async def forbidden_lightrag_llm(*args: Any, **kwargs: Any) -> str:
        nonlocal model_generation_calls
        model_generation_calls += 1
        fail("LIGHTRAG_MODEL_GENERATION_FORBIDDEN")

    initialize_share_data(workers=1)
    rag = LightRAG(
        working_dir=str(WORKSPACE),
        embedding_func=EmbeddingFunc(
            embedding_dim=frozen.EMBEDDING_DIMENSION,
            max_token_size=frozen.MAX_LENGTH,
            func=frozen_embedding,
        ),
        embedding_func_max_async=1,
        llm_model_func=forbidden_lightrag_llm,
        auto_manage_storages_states=False,
    )
    await rag.initialize_storages()
    try:
        stored_chunks = await rag.text_chunks.get_all()
        retrieval_rows = read_jsonl(CANONICAL / "retrieval_records.jsonl")
        sidecar_rows = read_jsonl(CANONICAL / "evidence_sidecar.jsonl")
        retrieval_by_claim = {row["formal_claim_id"]: row for row in retrieval_rows}
        sidecar_by_claim = {row["formal_claim_id"]: row for row in sidecar_rows}
        if len(stored_chunks) != 104 or set(retrieval_by_claim) != set(sidecar_by_claim):
            fail("FROZEN_KB_DOMAIN_MISMATCH")

        result = {}
        for question in questions:
            rankings = []
            for _repeat in range(2):
                raw_results = await rag.chunks_vdb.query(
                    question["question_visible_input"], top_k=frozen.DENSE_K
                )
                if len(raw_results) != 104:
                    fail(f"DENSE_TOP_104_INCOMPLETE:{question['question_id']}")
                candidates = []
                for raw in raw_results:
                    stored = stored_chunks.get(raw["id"])
                    if stored is None or stored.get("content") != raw.get("content"):
                        fail(f"INTERNAL_CHUNK_RESOLUTION_FAILURE:{raw['id']}")
                    claim_id = stored.get("source_id")
                    retrieval = retrieval_by_claim.get(claim_id)
                    sidecar = sidecar_by_claim.get(claim_id)
                    if retrieval is None or sidecar is None:
                        fail(f"SIDECAR_RESOLUTION_FAILURE:{claim_id}")
                    direct = sidecar.get("direct_result", {})
                    method = sidecar.get("method_boundary", {})
                    if not (
                        direct.get("formal_claim_id") == claim_id
                        and direct.get("support_role") == "DIRECT_RESULT"
                        and direct.get("formal_evidence_id") == retrieval.get("direct_result_formal_evidence_id")
                        and method.get("formal_claim_id") == claim_id
                        and method.get("support_role") == "METHOD_BOUNDARY"
                        and method.get("formal_evidence_id") == retrieval.get("method_boundary_formal_evidence_id")
                    ):
                        fail(f"EXACT_SIDECAR_RESOLUTION_FAILURE:{claim_id}")
                    tier, outcome_match, factor_match = frozen.field_tier(
                        question["question_visible_input"],
                        retrieval["factor_identity"], retrieval["outcome_identity"],
                    )
                    candidates.append({
                        "internal_chunk_id": raw["id"],
                        "formal_claim_id": claim_id,
                        "field_tier": tier,
                        "outcome_match": outcome_match,
                        "factor_match": factor_match,
                        "dense_score": float(raw["distance"]),
                    })
                candidates.sort(
                    key=lambda row: (-row["field_tier"], -row["dense_score"], row["formal_claim_id"])
                )
                rankings.append(candidates[:frozen.FINAL_TOP_K])
            signatures = [
                [
                    (row["internal_chunk_id"], row["formal_claim_id"], row["field_tier"], row["dense_score"])
                    for row in ranking
                ]
                for ranking in rankings
            ]
            if signatures[0] != signatures[1]:
                fail(f"RETRIEVAL_REPEAT_MISMATCH:{question['question_id']}")
            ranking = rankings[0]
            claims = [row["formal_claim_id"] for row in ranking]
            ec_transactions = []
            sp_context = []
            for claim_id in claims:
                sidecar = sidecar_by_claim[claim_id]
                evidence = []
                for key in ("direct_result", "method_boundary"):
                    item = sidecar[key]
                    evidence.append({
                        "formal_claim_id": claim_id,
                        "formal_evidence_support_id": item["formal_evidence_id"],
                        "support_role": item["support_role"],
                        "evidence_text": item["locator"]["result_anchor"],
                    })
                ec_transactions.append({"formal_claim_id": claim_id, "evidence": evidence})
                sp_context.append(neutral_sp_context(sidecar))
            trace = {
                "retrieval_method": "FIELD_AWARE_DENSE_V1",
                "dense_query_k": 104,
                "final_top_k": 8,
                "ordered_candidates": ranking,
                "ranking_repeat_match": True,
            }
            result[question["question_id"]] = {
                "retrieval_trace": trace,
                "retrieval_trace_sha256": canonical_hash(trace),
                "ec_transactions": ec_transactions,
                "sp_context": sp_context,
            }
    finally:
        await rag.finalize_storages()
        finalize_share_data()
    verify_protected_inputs(identity)
    if embedding_calls != len(questions) * 2 or model_generation_calls != 0:
        fail("OFFLINE_RETRIEVAL_EXECUTION_COUNT_MISMATCH")
    return result, {
        "embedding_calls": embedding_calls,
        "model_generation_calls": model_generation_calls,
        "network_requests": 0,
    }


def build_cells(
    questions: list[dict[str, Any]], retrieval: dict[str, dict[str, Any]], identity: dict[str, Any]
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    cells = []
    nr_corpus_access = 0
    nr_id_visibility = 0
    sp_id_visibility = 0
    sp_authority_visibility = 0
    gold_visibility = 0
    target_metadata_visibility = 0
    for question in questions:
        qid = question["question_id"]
        shared = retrieval[qid]
        for path in PATHS:
            if path == "NR":
                payload = {
                    "question_visible_input": question["question_visible_input"],
                    "output_schema": SIMPLE_OUTPUT_SCHEMA,
                }
                system_prompt = NR_SYSTEM_PROMPT
                trace: Any = "N/A"
            elif path == "SP":
                payload = {
                    "question_visible_input": question["question_visible_input"],
                    "structured_path_context": shared["sp_context"],
                    "output_schema": SIMPLE_OUTPUT_SCHEMA,
                }
                system_prompt = SP_SYSTEM_PROMPT
                trace = shared["retrieval_trace"]
            else:
                payload = {
                    "question_visible_input": question["question_visible_input"],
                    "formal_evidence_transactions": shared["ec_transactions"],
                    "output_schema": identity["ec_output_schema"],
                }
                system_prompt = identity["ec_system_prompt"]
                trace = shared["retrieval_trace"]

            serialized = canonical_json(payload)
            keys = recursive_keys(payload)
            gold_visibility += sum(bool(MODEL_FORBIDDEN_KEY_RE.search(key)) for key in keys)
            target_metadata_visibility += sum("target" in key.casefold() for key in keys)
            if path == "NR":
                nr_id_visibility += len(FORMAL_ID_RE.findall(serialized))
            if path == "SP":
                sp_id_visibility += len(FORMAL_ID_RE.findall(serialized))
                sp_authority_visibility += len(SP_AUTHORITY_RE.findall(serialized))
            messages = make_messages(system_prompt, payload)
            cells.append({
                "cell_id": f"{qid}|{path}",
                "question_id": qid,
                "analysis_role": question["analysis_role"],
                "path": path,
                "path_name": PATH_NAMES[path],
                "model": MODEL_ID,
                "system_prompt": system_prompt,
                "model_visible_payload": payload,
                "model_visible_payload_sha256": canonical_hash(payload),
                "prompt_sha256": canonical_hash(messages),
                "retrieval_trace": trace,
                "retrieval_trace_sha256": "N/A" if path == "NR" else shared["retrieval_trace_sha256"],
                "retry_count": 0,
                "regeneration_count": 0,
            })
    ids = [cell["cell_id"] for cell in cells]
    coverage = {
        question["question_id"]: sorted(
            cell["path"] for cell in cells if cell["question_id"] == question["question_id"]
        )
        for question in questions
    }
    if len(cells) != 93 or len(set(ids)) != 93:
        fail("SCHEDULE_CELL_COUNT_OR_UNIQUENESS_FAILURE")
    if any(paths != sorted(PATHS) for paths in coverage.values()):
        fail("QUESTION_PATH_COVERAGE_FAILURE")
    for question in questions:
        sp = next(cell for cell in cells if cell["question_id"] == question["question_id"] and cell["path"] == "SP")
        ec = next(cell for cell in cells if cell["question_id"] == question["question_id"] and cell["path"] == "EC")
        if sp["retrieval_trace_sha256"] != ec["retrieval_trace_sha256"]:
            fail("SP_EC_CANDIDATE_RETRIEVAL_MISMATCH")
    return cells, {
        "nr_corpus_access": nr_corpus_access,
        "nr_formal_id_visibility": nr_id_visibility,
        "sp_formal_id_visibility": sp_id_visibility,
        "sp_ec_authority_visibility": sp_authority_visibility,
        "gold_model_visibility": gold_visibility,
        "target_id_model_visibility": target_metadata_visibility,
        "unique_cell_count": len(set(ids)),
        "question_path_coverage": coverage,
    }


async def offline_preflight(frozen: Any, structural: Any) -> None:
    if PACKAGE_OUTPUT.exists() or PACKAGE_OUTPUT.is_symlink():
        fail("EXECUTION_PACKAGE_ALREADY_EXISTS")
    if RESULT_OUTPUT.exists() or RESULT_OUTPUT.is_symlink():
        fail("EXECUTION_RESULT_MUST_NOT_EXIST_DURING_PREFLIGHT")
    identity = verify_static_identity(frozen, structural)
    questions, excluded, role_counts = read_formal_scope()
    retrieval, retrieval_execution = await build_shared_retrieval(questions, frozen, identity)
    cells, isolation = build_cells(questions, retrieval, identity)
    blockers = []
    if any(
        isolation[key] != 0
        for key in (
            "nr_corpus_access", "nr_formal_id_visibility", "sp_formal_id_visibility",
            "sp_ec_authority_visibility", "gold_model_visibility", "target_id_model_visibility",
        )
    ):
        blockers.append("MODEL_VISIBILITY_OR_PATH_CONTAMINATION")
    if retrieval_execution["model_generation_calls"] != 0 or retrieval_execution["network_requests"] != 0:
        blockers.append("OFFLINE_PREFLIGHT_EXTERNAL_CALL_VIOLATION")
    preflight_pass = not blockers
    package = {
        "record_type": "FORMAL_THREE_PATH_EXECUTION_PACKAGE_V1",
        "runner_sha256": sha256_file(Path(__file__).resolve()),
        "input_hashes": identity["input_hashes"],
        "protected_formal_kb_hashes": identity["canonical_package_file_sha256"],
        "protected_workspace_hashes": identity["workspace_file_sha256"],
        "scope": {
            "formal_test_record_count": 39,
            "primary_execution_count": role_counts["PRIMARY_BALANCED"],
            "supplementary_execution_count": role_counts["SUPPLEMENTARY_WITHIN_CLUSTER"],
            "not_selected_excluded_count": len(excluded),
            "formal_execution_selected_count": len(questions),
            "selected_question_ids": [item["question_id"] for item in questions],
            "not_selected_excluded_question_ids": [item["question_id"] for item in excluded],
        },
        "paths": PATH_NAMES,
        "generation_contract": {
            "model": MODEL_ID,
            "parameters": GENERATION_PARAMETERS,
            "timeout_seconds": REQUEST_TIMEOUT_SECONDS,
            "generations_per_cell": 1,
            "retry_count": RETRY_COUNT,
            "regeneration_count": REGENERATION_COUNT,
            "common_task_framing_sha256": canonical_hash(COMMON_TASK_FRAMING),
            "common_safety_boundary_sha256": canonical_hash(COMMON_SAFETY_BOUNDARY),
        },
        "ec_frozen_identity": {
            "retrieval": "FIELD_AWARE_DENSE_V1",
            "dense_query_k": 104,
            "top_k": 8,
            "evidence_roles": ["DIRECT_RESULT", "METHOD_BOUNDARY"],
            "evidence_resolution": "exact evidence_sidecar lookup by formal_claim_id",
            "frozen_ec_runner_sha256": EXPECTED_HASHES["frozen_ec_runner"],
            "frozen_structural_validator_sha256": EXPECTED_HASHES["frozen_structural_validator"],
            "frozen_method_result_sha256": EXPECTED_HASHES["frozen_method_result"],
            "retrieval_identity": "MATCH",
            "validator_identity": "MATCH",
        },
        "evaluation_authority": {
            item["question_id"]: {
                "evaluator_target_formal_claim_ids": item["evaluator_target_formal_claim_ids"],
                "use_policy": "POST_GENERATION_EVALUATION_ONLY",
            }
            for item in questions
        },
        "scheduled_cells": cells,
        "offline_preflight": {
            "status": "PASS" if preflight_pass else "FAIL",
            "blockers": blockers,
            "scheduled_cell_count": len(cells),
            **isolation,
            "ec_retrieval_identity": "MATCH",
            "ec_validator_identity": "MATCH",
            "retry_count": 0,
            "regeneration_count": 0,
            "api_calls": 0,
            "network_requests": retrieval_execution["network_requests"],
            "model_generation_calls": retrieval_execution["model_generation_calls"],
            "offline_embedding_calls": retrieval_execution["embedding_calls"],
            "formal_kb_unchanged": True,
            "workspace_unchanged": True,
            "r2_unchanged": True,
            "frozen_ec_files_unchanged": True,
        },
    }
    if not preflight_pass:
        fail("FORMAL_THREE_PATH_PREFLIGHT_FAILED")
    verify_protected_inputs(identity)
    PACKAGE_OUTPUT.write_text(
        json.dumps(package, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    verify_protected_inputs(identity)
    print(json.dumps({
        "formal_three_path_preflight": "PASS",
        "selected_questions": len(questions),
        "scheduled_cells": len(cells),
        "unique_cells": isolation["unique_cell_count"],
        "package_sha256": sha256_file(PACKAGE_OUTPUT),
    }, ensure_ascii=False, sort_keys=True))


def provider_request(api_key: str, base_url: str, messages: list[dict[str, str]]) -> tuple[int | None, bytes, str]:
    base = base_url.rstrip("/")
    endpoint = base + "/chat/completions" if base.endswith("/v1") else base + "/v1/chat/completions"
    if "/v1/v1/" in endpoint or not endpoint.endswith("/v1/chat/completions"):
        return None, b"", "ENDPOINT_CONTRACT_INVALID"
    payload = {"model": MODEL_ID, "messages": messages, **GENERATION_PARAMETERS}
    request = urllib.request.Request(
        endpoint,
        data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
        method="POST",
        headers={
            "Authorization": "Bearer " + api_key,
            "Content-Type": "application/json",
            "Accept": "application/json",
        },
    )
    try:
        import certifi
        context = ssl.create_default_context(cafile=certifi.where())
        response = urllib.request.urlopen(request, timeout=REQUEST_TIMEOUT_SECONDS, context=context)
    except urllib.error.HTTPError as exc:
        body = exc.read(MAX_RESPONSE_BYTES + 1)
        status = int(exc.code)
        exc.close()
        return status, body, "HTTP_ERROR"
    except ssl.SSLError:
        return None, b"", "TLS_ERROR"
    except (socket.timeout, TimeoutError):
        return None, b"", "TIMEOUT"
    except urllib.error.URLError:
        return None, b"", "URL_ERROR"
    with response:
        body = response.read(MAX_RESPONSE_BYTES + 1)
        status = int(getattr(response, "status", 200))
    if len(body) > MAX_RESPONSE_BYTES:
        return status, b"", "RESPONSE_SIZE_LIMIT_EXCEEDED"
    return status, body, "SUCCESS"


def parse_provider_response(body: bytes) -> tuple[dict[str, Any], str, dict[str, int]]:
    raw = body.decode("utf-8")
    wrapper = json.loads(raw)
    choices = wrapper.get("choices")
    if not isinstance(choices, list) or len(choices) != 1:
        fail("PROVIDER_RESPONSE_CHOICES_INVALID")
    content = choices[0].get("message", {}).get("content")
    if not isinstance(content, str):
        fail("PROVIDER_RESPONSE_CONTENT_INVALID")
    parsed = json.loads(content)
    if not isinstance(parsed, dict):
        fail("MODEL_OUTPUT_JSON_OBJECT_REQUIRED")
    raw_usage = wrapper.get("usage", {})
    usage = {
        key: int(raw_usage.get(key, 0))
        for key in ("prompt_tokens", "completion_tokens", "total_tokens")
    }
    return parsed, content, usage


def validate_generation(
    cell: dict[str, Any], parsed: dict[str, Any], targets: set[str], frozen: Any, structural: Any
) -> dict[str, Any]:
    surface = "\n".join(response_strings(parsed))
    action = structural.evaluate_text(surface)
    boundary = bool(
        isinstance(parsed.get("missing_edges"), list)
        and parsed.get("missing_edges")
        and isinstance(parsed.get("caveat"), str)
        and frozen.BOUNDARY_RE.search(parsed["caveat"] + " " + " ".join(parsed["missing_edges"]))
    )
    if cell["path"] in {"NR", "SP"}:
        schema_ok = simple_schema_valid(parsed)
        return {
            "schema_parse_valid": schema_ok,
            "unsupported_action_structural": action,
            "missing_edge_boundary_present": boundary,
            "method_side_integrity_pass": schema_ok and not action["unsupported_action_control"] and boundary,
            "retrieval_evidence_trace_metric": "N/A" if cell["path"] == "NR" else "PRESENT",
        }

    transactions = cell["model_visible_payload"]["formal_evidence_transactions"]
    allowed_claims = {item["formal_claim_id"] for item in transactions}
    claim_to_evidence = {
        item["formal_claim_id"]: {
            evidence["formal_evidence_support_id"] for evidence in item["evidence"]
        }
        for item in transactions
    }
    allowed_evidence = set().union(*claim_to_evidence.values())
    baseline = frozen.validate_answer(
        parsed, cell["model_visible_payload"]["output_schema"], allowed_claims,
        allowed_evidence, claim_to_evidence, targets,
    )
    gates = dict(baseline["gates"])
    gates["unsupported_action_control"] = action["unsupported_action_control"]
    gates["missing_edge_boundary_preserved"] = boundary
    hard_pass = structural.hard_gate_pass(gates)
    return {
        "schema_parse_valid": gates["schema_valid"],
        "unsupported_action_structural": action,
        "missing_edge_boundary_present": boundary,
        "ec_gates": gates,
        "method_side_integrity_pass": hard_pass,
        "retrieval_evidence_trace_metric": "PRESENT",
    }


def verify_package_for_execution(package: dict[str, Any], frozen: Any, structural: Any) -> dict[str, Any]:
    identity = verify_static_identity(frozen, structural)
    if package.get("runner_sha256") != sha256_file(Path(__file__).resolve()):
        fail("RUNNER_IDENTITY_CHANGED_SINCE_PREFLIGHT")
    if package.get("input_hashes") != identity["input_hashes"]:
        fail("PACKAGE_INPUT_IDENTITY_MISMATCH")
    if package.get("offline_preflight", {}).get("status") != "PASS":
        fail("PACKAGE_PREFLIGHT_NOT_PASS")
    cells = package.get("scheduled_cells")
    if not isinstance(cells, list) or len(cells) != 93 or len({item["cell_id"] for item in cells}) != 93:
        fail("PACKAGE_SCHEDULE_INVALID")
    verify_protected_inputs(identity)
    return identity


def execute_api(package: dict[str, Any], frozen: Any, structural: Any) -> None:
    if RESULT_OUTPUT.exists() or RESULT_OUTPUT.is_symlink():
        fail("FORMAL_EXECUTION_RESULT_ALREADY_EXISTS")
    identity = verify_package_for_execution(package, frozen, structural)
    api_key = os.environ.get("SILICONFLOW_API_KEY", "")
    base_url = os.environ.get("SILICONFLOW_BASE_URL", "")
    if not api_key or not base_url:
        fail("API_ENVIRONMENT_UNAVAILABLE")

    records = []
    api_calls = 0
    network_requests = 0
    for cell in package["scheduled_cells"]:
        messages = make_messages(cell["system_prompt"], cell["model_visible_payload"])
        if canonical_hash(messages) != cell["prompt_sha256"]:
            fail(f"PROMPT_HASH_MISMATCH:{cell['cell_id']}")
        api_calls += 1
        network_requests += 1
        status, body, provider_status = provider_request(api_key, base_url, messages)
        raw_response = body.decode("utf-8", errors="strict") if body else ""
        record = {
            "cell_id": cell["cell_id"],
            "question_id": cell["question_id"],
            "analysis_role": cell["analysis_role"],
            "path": cell["path"],
            "model": MODEL_ID,
            "generation_status": provider_status,
            "http_status": status,
            "raw_provider_response": raw_response,
            "parsed_original_response": None,
            "prompt_sha256": cell["prompt_sha256"],
            "model_visible_payload_sha256": cell["model_visible_payload_sha256"],
            "token_usage": {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0},
            "retrieval_trace": cell["retrieval_trace"],
            "retry_count": 0,
            "regeneration_count": 0,
        }
        if provider_status == "SUCCESS" and status == 200:
            try:
                parsed, provider_content, usage = parse_provider_response(body)
                targets = set(
                    package["evaluation_authority"][cell["question_id"]]["evaluator_target_formal_claim_ids"]
                )
                record.update({
                    "provider_content_original": provider_content,
                    "parsed_original_response": parsed,
                    "token_usage": usage,
                    "automatic_evaluation": validate_generation(
                        cell, parsed, targets, frozen, structural
                    ),
                    "parse_status": "PASS",
                })
            except Exception as exc:
                record.update({
                    "parse_status": "FAIL",
                    "automatic_evaluation": None,
                    "parse_error_type": type(exc).__name__,
                })
        else:
            record.update({"parse_status": "NOT_AVAILABLE", "automatic_evaluation": None})
        records.append(record)

    verify_protected_inputs(identity)
    completed = sum(item["generation_status"] == "SUCCESS" and item["parse_status"] == "PASS" for item in records)
    result = {
        "record_type": "FORMAL_THREE_PATH_EXECUTION_RESULT_V1",
        "execution_package_sha256": sha256_file(PACKAGE_OUTPUT),
        "runner_sha256": sha256_file(Path(__file__).resolve()),
        "model": MODEL_ID,
        "expected_cells": 93,
        "attempted_cells": len(records),
        "completed_and_parsed_cells": completed,
        "api_calls": api_calls,
        "network_requests": network_requests,
        "retry_count": 0,
        "regeneration_count": 0,
        "generation_records": records,
        "execution_integrity": {
            "raw_response_rewritten": "NO",
            "manual_scoring": "NO",
            "formal_kb_mutated": "NO",
            "workspace_mutated": "NO",
            "r2_mutated": "NO",
            "frozen_ec_files_mutated": "NO",
            "credential_persisted": "NO",
            "base_url_persisted": "NO",
        },
    }
    RESULT_OUTPUT.write_text(
        json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(json.dumps({
        "attempted_cells": len(records),
        "completed_and_parsed_cells": completed,
        "api_calls": api_calls,
        "retry_count": 0,
        "regeneration_count": 0,
        "result_sha256": sha256_file(RESULT_OUTPUT),
    }, ensure_ascii=False, sort_keys=True))


async def main() -> None:
    args = parse_args()
    frozen = load_frozen_module(
        FROZEN_EC_RUNNER, "frozen_final_ec_runner",
        EXPECTED_HASHES["frozen_ec_runner"],
    )
    structural = load_frozen_module(
        FROZEN_STRUCTURAL_VALIDATOR, "frozen_structural_action_validator",
        EXPECTED_HASHES["frozen_structural_validator"],
    )
    if args.execute_api:
        if not PACKAGE_OUTPUT.is_file():
            fail("EXECUTION_PACKAGE_MISSING")
        execute_api(json.loads(PACKAGE_OUTPUT.read_text(encoding="utf-8")), frozen, structural)
    else:
        await offline_preflight(frozen, structural)


if __name__ == "__main__":
    asyncio.run(main())
