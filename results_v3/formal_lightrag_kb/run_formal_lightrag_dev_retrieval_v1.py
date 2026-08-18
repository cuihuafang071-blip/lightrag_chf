#!/usr/bin/env python3
"""Run the frozen, offline DEV retrieval-integrity grid for Formal LightRAG."""

from __future__ import annotations

import asyncio
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path
import sys
import types
from typing import Any

import numpy as np


PROJECT_ROOT = Path(__file__).resolve().parents[2]
FORMAL_ROOT = PROJECT_ROOT / "results_v3" / "formal_lightrag_kb"
CANONICAL_GENERATION = FORMAL_ROOT / "build_v1" / "build_A" / "generation"
FREEZE_MANIFEST = FORMAL_ROOT / "formal_lightrag_kb_freeze_manifest_v1.json"
WORKSPACE = FORMAL_ROOT / "lightrag_workspace_v1"
ADAPTER = (
    FORMAL_ROOT
    / "lightrag_adapter_v1"
    / "load_frozen_formal_kb_into_lightrag_v1.py"
)
QUESTION_PACKAGE = (
    PROJECT_ROOT
    / "results_v3"
    / "generation_model_selection"
    / "formal_execution_v2"
    / "generation_model_formal_comparison_execution_package_v2.json"
)
OUTPUT = FORMAL_ROOT / "formal_lightrag_dev_retrieval_and_method_config_v1.json"

EXPECTED_GENERATION_SHA256 = (
    "e14203d39bed42176dfe577359a2a36ab1c81e955f02f67c0a3dfc527c428a82"
)
EXPECTED_FREEZE_MANIFEST_SHA256 = (
    "62483f272e9219ae34efcd0804d1e42724f6c557d8cad31e94039c387fe731a2"
)
EXPECTED_ADAPTER_SHA256 = (
    "3e10a51b422b99d026fa7de32d37e37dbf4e0f7e7fd6f95b01b6c329f89b4d1b"
)
EXPECTED_LIGHTRAG_VERSION = "1.2.8"

MODEL_ID = "BAAI/bge-small-zh-v1.5"
MODEL_REVISION = "7999e1d3359715c523056ef9478215996d62a620"
MODEL_SNAPSHOT = (
    Path.home()
    / ".cache"
    / "huggingface"
    / "hub"
    / "models--BAAI--bge-small-zh-v1.5"
    / "snapshots"
    / MODEL_REVISION
)
EMBEDDING_DIMENSION = 512
MAX_LENGTH = 512
EXPECTED_SNAPSHOT_HASHES = {
    "config.json": "3853a7979202c348751b753e36f579c41d8da7d36af617d3d907e1fc9b441f2a",
    "model.safetensors": "354763b9b1357bc9c44f62c6be2276321081ed2567773608c0d0785b61d5a026",
    "tokenizer.json": "48cea5d44424912a6fd1ea647bf4fe50b55ab8b1e5879c3275f80e339e8fae26",
    "tokenizer_config.json": "e6f3b96db926a37d4039995fbf5ad17de158dfb8f6343d607e4dbaad18d75f5a",
    "special_tokens_map.json": "b6d346be366a7d1d48332dbc9fdf3bf8960b5d879522b7799ddba59e76237ee3",
    "vocab.txt": "45bbac6b341c319adc98a532532882e91a9cefc0329aa57bac9ae761c27b291c",
}

QUESTION_IDS = [
    "R2Q-DEV-001",
    "R2Q-DEV-002",
    "R2Q-DEV-004",
    "R2Q-DEV-005",
    "R2Q-DEV-010",
    "R2Q-DEV-011",
    "R2Q-DEV-012",
    "R2Q-DEV-013",
    "R2Q-DEV-014",
    "R2Q-DEV-017",
    "R2Q-DEV-020",
    "R2Q-DEV-024",
]
TOP_K_CANDIDATES = [2, 3, 5, 8]
EXPECTED_QUESTIONS = 12
EXPECTED_UNIQUE_TARGET_CLAIMS = 16
EXPECTED_RETRIEVAL_EXECUTIONS = 96


def fail(code: str) -> None:
    raise RuntimeError(code)


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def sha256_text(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    with path.open("r", encoding="utf-8") as handle:
        return [json.loads(line) for line in handle if line.strip()]


def configure_offline_runtime() -> None:
    os.environ["HF_HUB_OFFLINE"] = "1"
    os.environ["TRANSFORMERS_OFFLINE"] = "1"
    os.environ["HF_DATASETS_OFFLINE"] = "1"
    os.environ["TOKENIZERS_PARALLELISM"] = "false"
    sys.dont_write_bytecode = True

    import dotenv

    dotenv.load_dotenv = lambda *args, **kwargs: False


def configure_lightrag_dependency_runtime() -> None:
    if str(PROJECT_ROOT) not in sys.path:
        sys.path.insert(0, str(PROJECT_ROOT))
    venv_packages = PROJECT_ROOT / ".venv" / "lib" / "python3.11" / "site-packages"
    if str(venv_packages) not in sys.path:
        sys.path.append(str(venv_packages))

    graspologic = types.ModuleType("graspologic")
    graspologic.embed = types.SimpleNamespace(
        node2vec_embed=lambda *args, **kwargs: fail("NODE2VEC_FORBIDDEN")
    )
    sys.modules["graspologic"] = graspologic

    import pipmaster

    pipmaster.install = lambda *args, **kwargs: fail("PACKAGE_INSTALL_FORBIDDEN")


def verify_frozen_inputs() -> dict[str, Any]:
    if OUTPUT.exists() or OUTPUT.is_symlink():
        fail("OUTPUT_ALREADY_EXISTS")
    if sha256_file(ADAPTER) != EXPECTED_ADAPTER_SHA256:
        fail("ADAPTER_SHA256_MISMATCH")
    if sha256_file(FREEZE_MANIFEST) != EXPECTED_FREEZE_MANIFEST_SHA256:
        fail("FREEZE_MANIFEST_SHA256_MISMATCH")

    manifest = json.loads(FREEZE_MANIFEST.read_text(encoding="utf-8"))
    if manifest.get("generation_sha256") != EXPECTED_GENERATION_SHA256:
        fail("GENERATION_SHA256_MISMATCH")
    if manifest.get("freeze_status") != "FROZEN":
        fail("FORMAL_KB_NOT_FROZEN")

    canonical_hashes: dict[str, str] = {}
    for item in manifest.get("package_files", []):
        file_name = item["file_name"]
        observed = sha256_file(CANONICAL_GENERATION / file_name)
        if observed != item["sha256"]:
            fail(f"CANONICAL_FILE_SHA256_MISMATCH:{file_name}")
        canonical_hashes[file_name] = observed
    if len(canonical_hashes) != 10:
        fail("CANONICAL_FILE_CARDINALITY_MISMATCH")

    workspace_hashes = {
        str(path.relative_to(PROJECT_ROOT)): sha256_file(path)
        for path in sorted(WORKSPACE.iterdir())
        if path.is_file()
    }
    if set(path.name for path in WORKSPACE.iterdir() if path.is_file()) != {
        "graph_chunk_entity_relation.graphml",
        "kv_store_text_chunks.json",
        "vdb_chunks.json",
        "vdb_entities.json",
        "vdb_relationships.json",
    }:
        fail("WORKSPACE_FILE_SET_MISMATCH")

    return {
        "formal_kb_generation_sha256": EXPECTED_GENERATION_SHA256,
        "freeze_manifest_sha256": EXPECTED_FREEZE_MANIFEST_SHA256,
        "adapter_sha256": EXPECTED_ADAPTER_SHA256,
        "question_package_sha256": sha256_file(QUESTION_PACKAGE),
        "canonical_package_file_sha256": canonical_hashes,
        "workspace_file_sha256": workspace_hashes,
        "model_snapshot_file_sha256": dict(EXPECTED_SNAPSHOT_HASHES),
    }


def verify_snapshot() -> None:
    if not MODEL_SNAPSHOT.is_dir() or MODEL_SNAPSHOT.name != MODEL_REVISION:
        fail("FROZEN_MODEL_SNAPSHOT_MISSING_OR_WRONG_REVISION")
    for file_name, expected_hash in EXPECTED_SNAPSHOT_HASHES.items():
        path = MODEL_SNAPSHOT / file_name
        if not path.is_file() or sha256_file(path) != expected_hash:
            fail(f"FROZEN_MODEL_FILE_IDENTITY_MISMATCH:{file_name}")


def load_question_authority() -> tuple[dict[str, dict[str, Any]], list[str]]:
    package = json.loads(QUESTION_PACKAGE.read_text(encoding="utf-8"))
    payloads = package.get("question_payloads", {})
    if package.get("dev_question_ids") != QUESTION_IDS:
        fail("DEV_QUESTION_ID_AUTHORITY_MISMATCH")
    if list(payloads) != QUESTION_IDS:
        fail("QUESTION_PAYLOAD_DOMAIN_OR_ORDER_MISMATCH")

    questions: dict[str, dict[str, Any]] = {}
    all_targets: set[str] = set()
    for question_id in QUESTION_IDS:
        payload = payloads[question_id]
        query = payload.get("question_visible_input")
        transactions = payload.get("formal_evidence_transactions")
        if not isinstance(query, str) or not query:
            fail(f"QUESTION_VISIBLE_INPUT_INVALID:{question_id}")
        if not isinstance(transactions, list) or not transactions:
            fail(f"FORMAL_EVIDENCE_TRANSACTIONS_INVALID:{question_id}")
        targets = []
        for transaction in transactions:
            claim_id = transaction.get("formal_claim_id")
            if not isinstance(claim_id, str) or not claim_id:
                fail(f"TARGET_CLAIM_ID_INVALID:{question_id}")
            targets.append(claim_id)
        target_ids = sorted(set(targets))
        if len(target_ids) != len(targets):
            fail(f"DUPLICATE_TARGET_CLAIM_IN_QUESTION:{question_id}")
        all_targets.update(target_ids)
        questions[question_id] = {
            "question_visible_input": query,
            "question_visible_input_sha256": sha256_text(query),
            "target_formal_claim_ids": target_ids,
        }

    if len(questions) != EXPECTED_QUESTIONS:
        fail("QUESTION_COUNT_MISMATCH")
    if len(all_targets) != EXPECTED_UNIQUE_TARGET_CLAIMS:
        fail("UNIQUE_TARGET_CLAIM_COUNT_MISMATCH")
    return questions, sorted(all_targets)


def verify_workspace_post_run(baseline: dict[str, Any]) -> None:
    current_workspace_hashes = {
        str(path.relative_to(PROJECT_ROOT)): sha256_file(path)
        for path in sorted(WORKSPACE.iterdir())
        if path.is_file()
    }
    if current_workspace_hashes != baseline["workspace_file_sha256"]:
        fail("WORKSPACE_MUTATED")

    manifest = json.loads(FREEZE_MANIFEST.read_text(encoding="utf-8"))
    current_canonical_hashes = {
        item["file_name"]: sha256_file(CANONICAL_GENERATION / item["file_name"])
        for item in manifest["package_files"]
    }
    if current_canonical_hashes != baseline["canonical_package_file_sha256"]:
        fail("CANONICAL_KB_MUTATED")
    if sha256_file(QUESTION_PACKAGE) != baseline["question_package_sha256"]:
        fail("QUESTION_PACKAGE_MUTATED")
    if sha256_file(ADAPTER) != baseline["adapter_sha256"]:
        fail("ADAPTER_MUTATED")


def resolution_status(
    claim_id: str,
    retrieval_by_claim: dict[str, dict[str, Any]],
    sidecar_by_claim: dict[str, dict[str, Any]],
) -> dict[str, str]:
    retrieval = retrieval_by_claim.get(claim_id)
    sidecar = sidecar_by_claim.get(claim_id)
    formal_to_sidecar = "exact" if retrieval is not None and sidecar is not None else "FAIL"

    direct_result = "FAIL"
    method_boundary = "FAIL"
    if retrieval is not None and sidecar is not None:
        direct = sidecar.get("direct_result", {})
        if (
            direct.get("formal_claim_id") == claim_id
            and direct.get("support_role") == "DIRECT_RESULT"
            and direct.get("formal_evidence_id")
            == retrieval.get("direct_result_formal_evidence_id")
        ):
            direct_result = "exact"
        method = sidecar.get("method_boundary", {})
        if (
            method.get("formal_claim_id") == claim_id
            and method.get("support_role") == "METHOD_BOUNDARY"
            and method.get("formal_evidence_id")
            == retrieval.get("method_boundary_formal_evidence_id")
        ):
            method_boundary = "exact"
    return {
        "formal_to_sidecar_resolution": formal_to_sidecar,
        "direct_result_resolution": direct_result,
        "method_boundary_resolution": method_boundary,
    }


async def main() -> None:
    input_hashes = verify_frozen_inputs()
    verify_snapshot()
    questions, unique_target_claims = load_question_authority()
    configure_offline_runtime()

    import torch
    import torch.nn.functional as torch_functional
    import transformers
    from transformers import AutoModel, AutoTokenizer

    if transformers.__version__ != "5.5.3":
        fail("TRANSFORMERS_VERSION_MISMATCH")
    if torch.__version__ != "2.11.0":
        fail("TORCH_VERSION_MISMATCH")

    torch.set_num_threads(1)
    try:
        torch.set_num_interop_threads(1)
    except RuntimeError:
        pass
    torch.use_deterministic_algorithms(True)

    tokenizer = AutoTokenizer.from_pretrained(MODEL_SNAPSHOT, local_files_only=True)
    model = AutoModel.from_pretrained(
        MODEL_SNAPSHOT, local_files_only=True, torch_dtype=torch.float32
    )
    model.to("cpu")
    model.eval()
    if model.config.hidden_size != EMBEDDING_DIMENSION:
        fail("MODEL_HIDDEN_SIZE_MISMATCH")
    if model.config.max_position_embeddings != MAX_LENGTH:
        fail("MODEL_MAX_POSITION_MISMATCH")
    if tokenizer.model_max_length != MAX_LENGTH:
        fail("TOKENIZER_MAX_LENGTH_MISMATCH")

    embedding_calls = 0

    async def frozen_cls_embedding(texts: list[str]) -> np.ndarray:
        nonlocal embedding_calls
        embedding_calls += 1
        if not texts:
            return np.empty((0, EMBEDDING_DIMENSION), dtype=np.float32)
        encoded = tokenizer(
            texts,
            padding=True,
            truncation=True,
            max_length=MAX_LENGTH,
            return_tensors="pt",
        )
        encoded = {key: value.to("cpu") for key, value in encoded.items()}
        with torch.inference_mode():
            cls = model(**encoded).last_hidden_state[:, 0, :]
            normalized = torch_functional.normalize(cls, p=2, dim=1)
        result = normalized.detach().cpu().contiguous().numpy().astype(
            np.float32, copy=False
        )
        if result.shape != (len(texts), EMBEDDING_DIMENSION):
            fail("EMBEDDING_OUTPUT_SHAPE_MISMATCH")
        if result.dtype != np.float32 or not np.isfinite(result).all():
            fail("EMBEDDING_OUTPUT_INVALID")
        return np.ascontiguousarray(result, dtype=np.float32)

    configure_lightrag_dependency_runtime()
    if importlib.metadata.version("lightrag-hku") != EXPECTED_LIGHTRAG_VERSION:
        fail("LIGHTRAG_VERSION_MISMATCH")

    from lightrag import LightRAG
    from lightrag.kg.shared_storage import finalize_share_data, initialize_share_data
    from lightrag.utils import EmbeddingFunc

    model_generation_calls = 0

    async def forbidden_llm(*args: Any, **kwargs: Any) -> str:
        nonlocal model_generation_calls
        model_generation_calls += 1
        fail("MODEL_GENERATION_FORBIDDEN")

    initialize_share_data(workers=1)
    rag = LightRAG(
        working_dir=str(WORKSPACE),
        embedding_func=EmbeddingFunc(
            embedding_dim=EMBEDDING_DIMENSION,
            max_token_size=MAX_LENGTH,
            func=frozen_cls_embedding,
        ),
        embedding_func_max_async=1,
        llm_model_func=forbidden_llm,
        auto_manage_storages_states=False,
    )
    await rag.initialize_storages()

    stored_chunks = await rag.text_chunks.get_all()
    vector_storage = await rag.chunks_vdb.client_storage
    if len(stored_chunks) != 104 or len(vector_storage.get("data", [])) != 104:
        fail("WORKSPACE_RETRIEVAL_UNIT_COUNT_MISMATCH")
    if vector_storage.get("embedding_dim") != EMBEDDING_DIMENSION:
        fail("WORKSPACE_EMBEDDING_DIMENSION_MISMATCH")

    retrieval_records = read_jsonl(CANONICAL_GENERATION / "retrieval_records.jsonl")
    sidecars = read_jsonl(CANONICAL_GENERATION / "evidence_sidecar.jsonl")
    retrieval_by_claim = {row["formal_claim_id"]: row for row in retrieval_records}
    sidecar_by_claim = {row["formal_claim_id"]: row for row in sidecars}
    if len(retrieval_by_claim) != 104 or len(sidecar_by_claim) != 104:
        fail("CANONICAL_RETRIEVAL_OR_SIDECAR_DOMAIN_MISMATCH")
    if set(retrieval_by_claim) != set(sidecar_by_claim):
        fail("CANONICAL_RETRIEVAL_SIDECAR_DOMAIN_MISMATCH")
    if not set(unique_target_claims).issubset(retrieval_by_claim):
        fail("TARGET_CLAIM_NOT_IN_CANONICAL_KB")

    per_k: dict[str, Any] = {}
    retrieval_executions = 0
    all_resolution_counts = {
        "retrieved_results": 0,
        "formal_to_sidecar_exact": 0,
        "direct_result_exact": 0,
        "method_boundary_exact": 0,
    }

    for top_k in TOP_K_CANDIDATES:
        question_results = []
        target_hits = 0
        complete_coverage = 0
        at_least_one_target = 0
        non_target_counts: list[int] = []
        ranking_repeat_matches = 0
        k_resolution_counts = {
            "retrieved_results": 0,
            "formal_to_sidecar_exact": 0,
            "direct_result_exact": 0,
            "method_boundary_exact": 0,
        }

        for question_id in QUESTION_IDS:
            question = questions[question_id]
            rankings: list[list[dict[str, Any]]] = []
            for _repeat in range(2):
                raw_results = await rag.chunks_vdb.query(
                    question["question_visible_input"], top_k=top_k
                )
                retrieval_executions += 1
                ranking = []
                for rank, raw in enumerate(raw_results, start=1):
                    internal_chunk_id = raw.get("id")
                    stored = stored_chunks.get(internal_chunk_id)
                    if stored is None:
                        fail(f"INTERNAL_CHUNK_NOT_RESOLVED:{internal_chunk_id}")
                    claim_id = stored.get("source_id")
                    if not isinstance(claim_id, str):
                        fail(f"STORED_SOURCE_ID_INVALID:{internal_chunk_id}")
                    if stored.get("content") != raw.get("content"):
                        fail(f"VECTOR_TO_CHUNK_CONTENT_MISMATCH:{internal_chunk_id}")
                    resolutions = resolution_status(
                        claim_id, retrieval_by_claim, sidecar_by_claim
                    )
                    row = {
                        "rank": rank,
                        "internal_chunk_id": internal_chunk_id,
                        "formal_claim_id": claim_id,
                        "retrieval_score": float(raw["distance"]),
                        **resolutions,
                    }
                    ranking.append(row)
                    k_resolution_counts["retrieved_results"] += 1
                    all_resolution_counts["retrieved_results"] += 1
                    for field, count_field in (
                        ("formal_to_sidecar_resolution", "formal_to_sidecar_exact"),
                        ("direct_result_resolution", "direct_result_exact"),
                        ("method_boundary_resolution", "method_boundary_exact"),
                    ):
                        if row[field] == "exact":
                            k_resolution_counts[count_field] += 1
                            all_resolution_counts[count_field] += 1
                rankings.append(ranking)

            repeat_signatures = [
                [
                    (
                        row["internal_chunk_id"],
                        row["formal_claim_id"],
                        row["retrieval_score"],
                    )
                    for row in ranking
                ]
                for ranking in rankings
            ]
            repeat_match = repeat_signatures[0] == repeat_signatures[1]
            if repeat_match:
                ranking_repeat_matches += 1

            first_claim_ids = [row["formal_claim_id"] for row in rankings[0]]
            target_ids = question["target_formal_claim_ids"]
            hit_ids = [claim_id for claim_id in target_ids if claim_id in first_claim_ids]
            missing_ids = [
                claim_id for claim_id in target_ids if claim_id not in first_claim_ids
            ]
            hit_count = len(hit_ids)
            target_hits += hit_count
            if hit_count == len(target_ids):
                complete_coverage += 1
            if hit_count > 0:
                at_least_one_target += 1
            non_target_count = sum(
                claim_id not in set(target_ids) for claim_id in first_claim_ids
            )
            non_target_counts.append(non_target_count)

            question_results.append(
                {
                    "question_id": question_id,
                    "query_source": "question_visible_input verbatim",
                    "question_visible_input": question["question_visible_input"],
                    "question_visible_input_sha256": question[
                        "question_visible_input_sha256"
                    ],
                    "target_formal_claim_ids": target_ids,
                    "retrieved_ordered_formal_claim_ids": first_claim_ids,
                    "retrieval_scores": [
                        row["retrieval_score"] for row in rankings[0]
                    ],
                    "target_hit_count": hit_count,
                    "hit_target_formal_claim_ids": hit_ids,
                    "missing_target_formal_claim_ids": missing_ids,
                    "all_target_claims_retrieved": (
                        "YES" if hit_count == len(target_ids) else "NO"
                    ),
                    "non_target_retrieved_claim_count": non_target_count,
                    "exact_ranking_repeat_match": "YES" if repeat_match else "NO",
                    "rankings": {
                        "repeat_1": rankings[0],
                        "repeat_2": rankings[1],
                    },
                }
            )

        retrieved_count = k_resolution_counts["retrieved_results"]
        sidecar_exact = (
            retrieved_count > 0
            and k_resolution_counts["formal_to_sidecar_exact"] == retrieved_count
            and k_resolution_counts["direct_result_exact"] == retrieved_count
            and k_resolution_counts["method_boundary_exact"] == retrieved_count
        )
        per_k[str(top_k)] = {
            "top_k": top_k,
            "metrics": {
                "target_claim_hits": target_hits,
                "target_claim_hits_fraction": f"{target_hits}/{EXPECTED_UNIQUE_TARGET_CLAIMS}",
                "target_claim_recall": target_hits / EXPECTED_UNIQUE_TARGET_CLAIMS,
                "question_complete_coverage": complete_coverage,
                "question_complete_coverage_fraction": (
                    f"{complete_coverage}/{EXPECTED_QUESTIONS}"
                ),
                "question_at_least_one_target": at_least_one_target,
                "question_at_least_one_target_fraction": (
                    f"{at_least_one_target}/{EXPECTED_QUESTIONS}"
                ),
                "mean_non_target_retrieved_claims": (
                    sum(non_target_counts) / EXPECTED_QUESTIONS
                ),
                "exact_ranking_repeat_match": ranking_repeat_matches,
                "exact_ranking_repeat_match_fraction": (
                    f"{ranking_repeat_matches}/{EXPECTED_QUESTIONS}"
                ),
                "formal_to_sidecar_resolution": (
                    f"{k_resolution_counts['formal_to_sidecar_exact']}/{retrieved_count}"
                ),
                "direct_result_resolution": (
                    f"{k_resolution_counts['direct_result_exact']}/{retrieved_count}"
                ),
                "method_boundary_resolution": (
                    f"{k_resolution_counts['method_boundary_exact']}/{retrieved_count}"
                ),
                "sidecar_resolution_100_percent": "YES" if sidecar_exact else "NO",
            },
            "questions": question_results,
        }

    if retrieval_executions != EXPECTED_RETRIEVAL_EXECUTIONS:
        fail("RETRIEVAL_EXECUTION_COUNT_MISMATCH")
    if embedding_calls != EXPECTED_RETRIEVAL_EXECUTIONS:
        fail("QUERY_EMBEDDING_CALL_COUNT_MISMATCH")
    if model_generation_calls != 0:
        fail("MODEL_GENERATION_CALL_DETECTED")

    selected_top_k: int | None = None
    for top_k in TOP_K_CANDIDATES:
        metrics = per_k[str(top_k)]["metrics"]
        if (
            metrics["target_claim_hits"] == EXPECTED_UNIQUE_TARGET_CLAIMS
            and metrics["question_complete_coverage"] == EXPECTED_QUESTIONS
            and metrics["question_at_least_one_target"] == EXPECTED_QUESTIONS
            and metrics["exact_ranking_repeat_match"] == EXPECTED_QUESTIONS
            and metrics["sidecar_resolution_100_percent"] == "YES"
        ):
            selected_top_k = top_k
            break

    all_retrieved_count = all_resolution_counts["retrieved_results"]
    all_exact = all(
        all_resolution_counts[field] == all_retrieved_count
        for field in (
            "formal_to_sidecar_exact",
            "direct_result_exact",
            "method_boundary_exact",
        )
    )
    if not all_exact:
        fail("RETRIEVED_CLAIM_RESOLUTION_FAILURE")

    verify_workspace_post_run(input_hashes)
    await rag.finalize_storages()
    finalize_share_data()
    verify_workspace_post_run(input_hashes)

    success = selected_top_k is not None
    selected_config = None
    if success:
        selected_config = {
            "query_source": "question_visible_input verbatim",
            "retrieval_backend": "LightRAG 1.2.8 chunks_vdb",
            "embedding": "frozen BAAI/bge-small-zh-v1.5 CLS",
            "embedding_revision": MODEL_REVISION,
            "embedding_pooling": "CLS",
            "embedding_l2_normalization": "YES",
            "embedding_dimension": EMBEDDING_DIMENSION,
            "query_prefix": "NONE",
            "top_k": selected_top_k,
            "claim_id_source": "stored chunk source_id",
            "evidence_resolution": (
                "exact evidence_sidecar lookup by formal_claim_id"
            ),
            "allowed_evidence_per_retrieved_claim": [
                "DIRECT_RESULT",
                "METHOD_BOUNDARY",
            ],
            "graph_neighbor_claim_expansion": "NO",
            "adjacent_evidence_borrowing": "NO",
            "query_rewrite": "NO",
            "llm_retrieval_planning": "NO",
        }

    k8_failures = [
        {
            "question_id": row["question_id"],
            "missing_target_formal_claim_ids": row[
                "missing_target_formal_claim_ids"
            ],
            "missing_target_rank": "NOT_WITHIN_TESTED_TOP_8",
        }
        for row in per_k["8"]["questions"]
        if row["missing_target_formal_claim_ids"]
    ]

    result = {
        "record_type": "FORMAL_LIGHTRAG_DEV_RETRIEVAL_AND_METHOD_CONFIG_V1",
        "package_version": "1",
        "input_hashes": input_hashes,
        "protocol": {
            "stage": "DEV_RETRIEVAL_INTEGRITY_AND_METHOD_CONFIGURATION",
            "questions": EXPECTED_QUESTIONS,
            "unique_target_claims": EXPECTED_UNIQUE_TARGET_CLAIMS,
            "question_ids": QUESTION_IDS,
            "unique_target_formal_claim_ids": unique_target_claims,
            "top_k_candidates": TOP_K_CANDIDATES,
            "identical_repeats_per_question_per_k": 2,
            "retrieval_executions": retrieval_executions,
            "retrieval_primitive": "chunks_vdb.query",
            "execution_mode": "offline pure retrieval",
        },
        "per_k": per_k,
        "selected_config": selected_config,
        "integrity_checks": {
            "input_hashes_unchanged_after_run": "YES",
            "workspace_mutated": "NO",
            "canonical_kb_mutated": "NO",
            "formal_to_sidecar_resolution": (
                f"{all_resolution_counts['formal_to_sidecar_exact']}/{all_retrieved_count} exact"
            ),
            "direct_result_resolution": (
                f"{all_resolution_counts['direct_result_exact']}/{all_retrieved_count} exact"
            ),
            "method_boundary_resolution": (
                f"{all_resolution_counts['method_boundary_exact']}/{all_retrieved_count} exact"
            ),
            "ranking_repeat_match": {
                str(top_k): per_k[str(top_k)]["metrics"][
                    "exact_ranking_repeat_match_fraction"
                ]
                for top_k in TOP_K_CANDIDATES
            },
            "api_calls": 0,
            "network_requests": 0,
            "model_generation_calls": model_generation_calls,
            "formal_test_read": "NO",
            "query_rewrite": "NO",
            "llm_keyword_extraction": "NO",
            "reranker": "NO",
            "graph_neighbor_claim_expansion": "NO",
            "adjacent_evidence_borrowing": "NO",
        },
        "failures_at_k8": k8_failures,
        "status": {
            "blockers": [] if success else k8_failures,
            "dev_retrieval_integrity": "PASS" if success else "FAIL",
            "retrieval_config_freeze": "COMPLETE" if success else "NO",
            "next_readiness": (
                "READY_FOR_FINAL_EVIDENCE_CONSTRAINED_METHOD_ASSEMBLY_AND_DEV_SMOKE"
                if success
                else "BLOCKED_PENDING_BOUNDED_RETRIEVAL_FAILURE_ANALYSIS"
            ),
        },
    }
    OUTPUT.write_text(
        json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(json.dumps(result["status"], ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    asyncio.run(main())
