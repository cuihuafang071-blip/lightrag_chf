#!/usr/bin/env python3
"""Run the bounded DEV retrieval rescue and freeze a method only on full success."""

from __future__ import annotations

import asyncio
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path
import statistics
import sys
import types
from typing import Any

import numpy as np


ROOT = Path(__file__).resolve().parents[2]
FORMAL_ROOT = ROOT / "results_v3" / "formal_lightrag_kb"
CANONICAL = FORMAL_ROOT / "build_v1" / "build_A" / "generation"
WORKSPACE = FORMAL_ROOT / "lightrag_workspace_v1"
V1_RUNNER = FORMAL_ROOT / "run_formal_lightrag_dev_retrieval_v1.py"
V1_RESULT = FORMAL_ROOT / "formal_lightrag_dev_retrieval_and_method_config_v1.json"
EMBEDDING_RESOLUTION = (
    FORMAL_ROOT / "formal_lightrag_kb_embedding_dependency_resolution_v2.md"
)
FREEZE_MANIFEST = FORMAL_ROOT / "formal_lightrag_kb_freeze_manifest_v1.json"
QUESTION_PACKAGE = (
    ROOT
    / "results_v3/generation_model_selection/formal_execution_v2"
    / "generation_model_formal_comparison_execution_package_v2.json"
)
OUTPUT = FORMAL_ROOT / "formal_lightrag_dev_retrieval_and_method_config_v2.json"

EXPECTED_V1_RUNNER_SHA256 = (
    "b0aface77beeef6d949b1244043460a37cd4c8868e9b1265b2ccc666e7ac8be4"
)
EXPECTED_V1_RESULT_SHA256 = (
    "591a62e04bdbdc931f229889f421577fc60ee20bdcd819c134397e155bf9bf3d"
)
EXPECTED_EMBEDDING_RESOLUTION_SHA256 = (
    "d9f5aa79b353a3a5ff5a72a329772a6ce8d87a18415a72f40ca2eeed2ade607e"
)
EXPECTED_GENERATION_SHA256 = (
    "e14203d39bed42176dfe577359a2a36ab1c81e955f02f67c0a3dfc527c428a82"
)
EXPECTED_FREEZE_SHA256 = (
    "62483f272e9219ae34efcd0804d1e42724f6c557d8cad31e94039c387fe731a2"
)

EMBEDDING_MODEL_ID = "BAAI/bge-small-zh-v1.5"
EMBEDDING_REVISION = "7999e1d3359715c523056ef9478215996d62a620"
EMBEDDING_SNAPSHOT = (
    Path.home()
    / ".cache/huggingface/hub/models--BAAI--bge-small-zh-v1.5/snapshots"
    / EMBEDDING_REVISION
)
EMBEDDING_DIMENSION = 512
EMBEDDING_MAX_LENGTH = 512
EMBEDDING_HASHES = {
    "config.json": "3853a7979202c348751b753e36f579c41d8da7d36af617d3d907e1fc9b441f2a",
    "model.safetensors": "354763b9b1357bc9c44f62c6be2276321081ed2567773608c0d0785b61d5a026",
    "tokenizer.json": "48cea5d44424912a6fd1ea647bf4fe50b55ab8b1e5879c3275f80e339e8fae26",
    "tokenizer_config.json": "e6f3b96db926a37d4039995fbf5ad17de158dfb8f6343d607e4dbaad18d75f5a",
    "special_tokens_map.json": "b6d346be366a7d1d48332dbc9fdf3bf8960b5d879522b7799ddba59e76237ee3",
    "vocab.txt": "45bbac6b341c319adc98a532532882e91a9cefc0329aa57bac9ae761c27b291c",
}
QUERY_PREFIX = "为这个句子生成表示以用于检索相关文章："
QUERY_PREFIX_POLICY = "BGE_ZH_RETRIEVAL_INSTRUCTION_V1"

RERANKER_MODEL_ID = "BAAI/bge-reranker-base"
RERANKER_REVISION = "2cfc18c9415c912f9d8155881c133215df768a70"
RERANKER_SNAPSHOT = (
    Path.home()
    / ".cache/huggingface/hub/models--BAAI--bge-reranker-base/snapshots"
    / RERANKER_REVISION
)
RERANKER_HASHES = {
    "config.json": "289adf7ada1eb6b4afa7589a48a032d45a076cf2e46dcdb3b4cabc33be14f708",
    "model.safetensors": "ced967c45fd1902eb92716c9ceeca7c95a936770ea9db611f5a841b926e33fbd",
    "sentencepiece.bpe.model": "cfc8146abe2a0488e9e2a0c56de7952f7c11ab059eca145a0a727afce0db2865",
    "special_tokens_map.json": "d5469a60db23249c7f8945013d78df30b44b6bf686c6bb4740f4223f77b1b535",
    "tokenizer.json": "9eb652ac4e40cc093272bbbe0f55d521cf67570060227109b5cdc20945a4489e",
    "tokenizer_config.json": "a1d6bc8734a6f635dc158508bef000f8e2e5a759c7d92f984b2c86e5ff53425b",
}
RERANKER_MAX_LENGTH = 512
RERANKER_BATCH_SIZE = 8
DENSE_CANDIDATE_K = 32

QUESTION_IDS = [
    "R2Q-DEV-001", "R2Q-DEV-002", "R2Q-DEV-004", "R2Q-DEV-005",
    "R2Q-DEV-010", "R2Q-DEV-011", "R2Q-DEV-012", "R2Q-DEV-013",
    "R2Q-DEV-014", "R2Q-DEV-017", "R2Q-DEV-020", "R2Q-DEV-024",
]
TOP_K_GRID = [3, 5, 8, 12, 16]
QUESTION_COUNT = 12
TARGET_COUNT = 16


def fail(code: str) -> None:
    raise RuntimeError(code)


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    return [
        json.loads(line)
        for line in path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]


def configure_offline() -> None:
    os.environ["HF_HUB_OFFLINE"] = "1"
    os.environ["TRANSFORMERS_OFFLINE"] = "1"
    os.environ["HF_DATASETS_OFFLINE"] = "1"
    os.environ["TOKENIZERS_PARALLELISM"] = "false"
    sys.dont_write_bytecode = True
    import dotenv
    dotenv.load_dotenv = lambda *args, **kwargs: False


def configure_lightrag_imports() -> None:
    if str(ROOT) not in sys.path:
        sys.path.insert(0, str(ROOT))
    venv_packages = ROOT / ".venv/lib/python3.11/site-packages"
    if str(venv_packages) not in sys.path:
        sys.path.append(str(venv_packages))
    graspologic = types.ModuleType("graspologic")
    graspologic.embed = types.SimpleNamespace(
        node2vec_embed=lambda *args, **kwargs: fail("NODE2VEC_FORBIDDEN")
    )
    sys.modules["graspologic"] = graspologic
    import pipmaster
    pipmaster.install = lambda *args, **kwargs: fail("PACKAGE_INSTALL_FORBIDDEN")


def verify_file_hashes(directory: Path, expected: dict[str, str], label: str) -> None:
    for name, digest in expected.items():
        path = directory / name
        if not path.is_file() or sha256_file(path) != digest:
            fail(f"{label}_IDENTITY_MISMATCH:{name}")


def verify_inputs() -> dict[str, Any]:
    if OUTPUT.exists() or OUTPUT.is_symlink():
        fail("OUTPUT_ALREADY_EXISTS")
    fixed = {
        "v1_runner_sha256": (V1_RUNNER, EXPECTED_V1_RUNNER_SHA256),
        "v1_result_sha256": (V1_RESULT, EXPECTED_V1_RESULT_SHA256),
        "embedding_resolution_v2_sha256": (
            EMBEDDING_RESOLUTION, EXPECTED_EMBEDDING_RESOLUTION_SHA256
        ),
        "freeze_manifest_sha256": (FREEZE_MANIFEST, EXPECTED_FREEZE_SHA256),
    }
    for label, (path, expected) in fixed.items():
        if sha256_file(path) != expected:
            fail(f"{label.upper()}_MISMATCH")
    v1 = json.loads(V1_RESULT.read_text(encoding="utf-8"))
    if (
        v1["per_k"]["8"]["metrics"]["target_claim_hits_fraction"] != "5/16"
        or v1["per_k"]["8"]["metrics"]["question_complete_coverage_fraction"]
        != "3/12"
        or v1["integrity_checks"]["ranking_repeat_match"]["8"] != "12/12"
    ):
        fail("V1_BASELINE_CONTRACT_MISMATCH")
    manifest = json.loads(FREEZE_MANIFEST.read_text(encoding="utf-8"))
    if manifest["generation_sha256"] != EXPECTED_GENERATION_SHA256:
        fail("GENERATION_SHA256_MISMATCH")
    canonical_hashes = {}
    for item in manifest["package_files"]:
        observed = sha256_file(CANONICAL / item["file_name"])
        if observed != item["sha256"]:
            fail(f"CANONICAL_HASH_MISMATCH:{item['file_name']}")
        canonical_hashes[item["file_name"]] = observed
    workspace_hashes = {
        str(path.relative_to(ROOT)): sha256_file(path)
        for path in sorted(WORKSPACE.iterdir()) if path.is_file()
    }
    verify_file_hashes(EMBEDDING_SNAPSHOT, EMBEDDING_HASHES, "EMBEDDING_SNAPSHOT")
    return {
        **{label: expected for label, (_, expected) in fixed.items()},
        "formal_kb_generation_sha256": EXPECTED_GENERATION_SHA256,
        "question_package_sha256": sha256_file(QUESTION_PACKAGE),
        "canonical_package_file_sha256": canonical_hashes,
        "workspace_file_sha256": workspace_hashes,
        "embedding_model": {
            "model_id": EMBEDDING_MODEL_ID,
            "revision": EMBEDDING_REVISION,
            "snapshot_file_sha256": EMBEDDING_HASHES,
        },
    }


def load_questions() -> tuple[dict[str, dict[str, Any]], list[str]]:
    package = json.loads(QUESTION_PACKAGE.read_text(encoding="utf-8"))
    if package["dev_question_ids"] != QUESTION_IDS:
        fail("DEV_QUESTION_AUTHORITY_MISMATCH")
    questions = {}
    all_targets = set()
    for qid in QUESTION_IDS:
        payload = package["question_payloads"][qid]
        query = payload["question_visible_input"]
        targets = sorted({
            transaction["formal_claim_id"]
            for transaction in payload["formal_evidence_transactions"]
        })
        questions[qid] = {"query": query, "targets": targets}
        all_targets.update(targets)
    if len(questions) != QUESTION_COUNT or len(all_targets) != TARGET_COUNT:
        fail("QUESTION_OR_TARGET_CARDINALITY_MISMATCH")
    return questions, sorted(all_targets)


def resolution(
    claim_id: str,
    retrieval_by_claim: dict[str, dict[str, Any]],
    sidecar_by_claim: dict[str, dict[str, Any]],
) -> dict[str, str]:
    retrieval = retrieval_by_claim.get(claim_id)
    sidecar = sidecar_by_claim.get(claim_id)
    sidecar_exact = retrieval is not None and sidecar is not None
    direct_exact = sidecar_exact and (
        sidecar["direct_result"].get("formal_claim_id") == claim_id
        and sidecar["direct_result"].get("support_role") == "DIRECT_RESULT"
        and sidecar["direct_result"].get("formal_evidence_id")
        == retrieval.get("direct_result_formal_evidence_id")
    )
    method_exact = sidecar_exact and (
        sidecar["method_boundary"].get("formal_claim_id") == claim_id
        and sidecar["method_boundary"].get("support_role") == "METHOD_BOUNDARY"
        and sidecar["method_boundary"].get("formal_evidence_id")
        == retrieval.get("method_boundary_formal_evidence_id")
    )
    return {
        "formal_to_sidecar_resolution": "exact" if sidecar_exact else "FAIL",
        "direct_result_resolution": "exact" if direct_exact else "FAIL",
        "method_boundary_resolution": "exact" if method_exact else "FAIL",
    }


def resolve_dense_results(
    raw_results: list[dict[str, Any]],
    stored_chunks: dict[str, dict[str, Any]],
    retrieval_by_claim: dict[str, dict[str, Any]],
    sidecar_by_claim: dict[str, dict[str, Any]],
) -> list[dict[str, Any]]:
    rows = []
    for dense_rank, raw in enumerate(raw_results, 1):
        chunk_id = raw["id"]
        stored = stored_chunks.get(chunk_id)
        if stored is None or stored.get("content") != raw.get("content"):
            fail(f"DENSE_CHUNK_EXACT_RESOLUTION_FAILURE:{chunk_id}")
        claim_id = stored.get("source_id")
        if not isinstance(claim_id, str):
            fail(f"DENSE_SOURCE_ID_INVALID:{chunk_id}")
        rows.append({
            "dense_rank": dense_rank,
            "internal_chunk_id": chunk_id,
            "formal_claim_id": claim_id,
            "dense_score": float(raw["distance"]),
            **resolution(claim_id, retrieval_by_claim, sidecar_by_claim),
        })
    return rows


def score_grid(
    rankings_by_k: dict[int, dict[str, list[list[dict[str, Any]]]]],
    questions: dict[str, dict[str, Any]],
) -> dict[str, Any]:
    output = {}
    for top_k in TOP_K_GRID:
        target_hits = complete = at_least_one = repeat_matches = 0
        q_rows = []
        for qid in QUESTION_IDS:
            repeats = rankings_by_k[top_k][qid]
            signatures = [
                [(r["internal_chunk_id"], r.get("reranker_score"), r["dense_score"])
                 for r in ranking]
                for ranking in repeats
            ]
            repeat_match = signatures[0] == signatures[1]
            repeat_matches += int(repeat_match)
            retrieved = [row["formal_claim_id"] for row in repeats[0]]
            targets = questions[qid]["targets"]
            hits = [target for target in targets if target in retrieved]
            missing = [target for target in targets if target not in retrieved]
            target_hits += len(hits)
            complete += int(len(hits) == len(targets))
            at_least_one += int(bool(hits))
            q_rows.append({
                "question_id": qid,
                "target_formal_claim_ids": targets,
                "retrieved_ordered_formal_claim_ids": retrieved,
                "target_hit_count": len(hits),
                "missing_target_formal_claim_ids": missing,
                "all_target_claims_retrieved": "YES" if not missing else "NO",
                "exact_ranking_repeat_match": "YES" if repeat_match else "NO",
                "rankings": {"repeat_1": repeats[0], "repeat_2": repeats[1]},
            })
        resolution_rows = [
            row for qid in QUESTION_IDS
            for repeat in rankings_by_k[top_k][qid]
            for row in repeat
        ]
        exact = all(
            row[field] == "exact"
            for row in resolution_rows
            for field in (
                "formal_to_sidecar_resolution",
                "direct_result_resolution",
                "method_boundary_resolution",
            )
        )
        output[str(top_k)] = {
            "metrics": {
                "target_claim_hits": target_hits,
                "target_claim_hits_fraction": f"{target_hits}/{TARGET_COUNT}",
                "target_claim_recall": target_hits / TARGET_COUNT,
                "question_complete_coverage": complete,
                "question_complete_coverage_fraction": f"{complete}/{QUESTION_COUNT}",
                "question_at_least_one_target": at_least_one,
                "question_at_least_one_target_fraction": f"{at_least_one}/{QUESTION_COUNT}",
                "ranking_repeat_match": repeat_matches,
                "ranking_repeat_match_fraction": f"{repeat_matches}/{QUESTION_COUNT}",
                "sidecar_resolution_100_percent": "YES" if exact else "NO",
            },
            "questions": q_rows,
        }
    return output


def select_k(results: dict[str, Any]) -> int | None:
    for top_k in TOP_K_GRID:
        metrics = results[str(top_k)]["metrics"]
        if (
            metrics["target_claim_hits"] == TARGET_COUNT
            and metrics["question_complete_coverage"] == QUESTION_COUNT
            and metrics["question_at_least_one_target"] == QUESTION_COUNT
            and metrics["ranking_repeat_match"] == QUESTION_COUNT
            and metrics["sidecar_resolution_100_percent"] == "YES"
        ):
            return top_k
    return None


def verify_post_run(baseline: dict[str, Any]) -> None:
    if sha256_file(V1_RUNNER) != EXPECTED_V1_RUNNER_SHA256:
        fail("V1_RUNNER_MUTATED")
    if sha256_file(V1_RESULT) != EXPECTED_V1_RESULT_SHA256:
        fail("V1_RESULT_MUTATED")
    current_workspace = {
        str(path.relative_to(ROOT)): sha256_file(path)
        for path in sorted(WORKSPACE.iterdir()) if path.is_file()
    }
    if current_workspace != baseline["workspace_file_sha256"]:
        fail("WORKSPACE_MUTATED")
    manifest = json.loads(FREEZE_MANIFEST.read_text(encoding="utf-8"))
    current_canonical = {
        item["file_name"]: sha256_file(CANONICAL / item["file_name"])
        for item in manifest["package_files"]
    }
    if current_canonical != baseline["canonical_package_file_sha256"]:
        fail("CANONICAL_KB_MUTATED")
    if sha256_file(QUESTION_PACKAGE) != baseline["question_package_sha256"]:
        fail("QUESTION_PACKAGE_MUTATED")


async def main() -> None:
    inputs = verify_inputs()
    questions, unique_targets = load_questions()
    configure_offline()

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
    tokenizer = AutoTokenizer.from_pretrained(EMBEDDING_SNAPSHOT, local_files_only=True)
    model = AutoModel.from_pretrained(
        EMBEDDING_SNAPSHOT, local_files_only=True, dtype=torch.float32
    ).to("cpu").eval()

    query_prefix_enabled = False
    embedding_calls = 0

    async def frozen_cls_embedding(texts: list[str]) -> np.ndarray:
        nonlocal embedding_calls
        embedding_calls += 1
        actual = [QUERY_PREFIX + text for text in texts] if query_prefix_enabled else texts
        encoded = tokenizer(
            actual, padding=True, truncation=True,
            max_length=EMBEDDING_MAX_LENGTH, return_tensors="pt"
        )
        with torch.inference_mode():
            cls = model(**encoded).last_hidden_state[:, 0, :]
            normalized = functional.normalize(cls, p=2, dim=1)
        result = normalized.detach().cpu().contiguous().numpy().astype(np.float32)
        if result.shape != (len(texts), EMBEDDING_DIMENSION):
            fail("EMBEDDING_OUTPUT_SHAPE_MISMATCH")
        return result

    configure_lightrag_imports()
    if importlib.metadata.version("lightrag-hku") != "1.2.8":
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
            max_token_size=EMBEDDING_MAX_LENGTH,
            func=frozen_cls_embedding,
        ),
        embedding_func_max_async=1,
        llm_model_func=forbidden_llm,
        auto_manage_storages_states=False,
    )
    await rag.initialize_storages()
    stored_chunks = await rag.text_chunks.get_all()
    retrieval_records = read_jsonl(CANONICAL / "retrieval_records.jsonl")
    sidecars = read_jsonl(CANONICAL / "evidence_sidecar.jsonl")
    retrieval_by_claim = {row["formal_claim_id"]: row for row in retrieval_records}
    sidecar_by_claim = {row["formal_claim_id"]: row for row in sidecars}
    if len(stored_chunks) != 104 or set(retrieval_by_claim) != set(sidecar_by_claim):
        fail("FROZEN_KB_DOMAIN_MISMATCH")

    # Baseline rank diagnostic: exactly one no-prefix chunks_vdb top-104 query per DEV item.
    baseline_target_exact_ranks = []
    for qid in QUESTION_IDS:
        query_prefix_enabled = False
        dense = resolve_dense_results(
            await rag.chunks_vdb.query(questions[qid]["query"], top_k=104),
            stored_chunks, retrieval_by_claim, sidecar_by_claim,
        )
        by_claim = {row["formal_claim_id"]: row for row in dense}
        targets = []
        for claim_id in questions[qid]["targets"]:
            row = by_claim.get(claim_id)
            targets.append({
                "formal_claim_id": claim_id,
                "exact_rank": row["dense_rank"] if row else None,
                "retrieval_score": row["dense_score"] if row else None,
            })
        baseline_target_exact_ranks.append({"question_id": qid, "targets": targets})

    # Correction A: prefix only, unchanged document vectors, exact five-k grid.
    query_prefix_enabled = True
    a_rankings = {k: {} for k in TOP_K_GRID}
    for top_k in TOP_K_GRID:
        for qid in QUESTION_IDS:
            repeats = []
            for _ in range(2):
                repeats.append(resolve_dense_results(
                    await rag.chunks_vdb.query(questions[qid]["query"], top_k=top_k),
                    stored_chunks, retrieval_by_claim, sidecar_by_claim,
                ))
            a_rankings[top_k][qid] = repeats
    correction_a = score_grid(a_rankings, questions)
    a_selected_k = select_k(correction_a)

    correction_b: dict[str, Any] | None = None
    b_selected_k: int | None = None
    reranker_identity: dict[str, Any] | None = None
    reranker_executions = 0
    if a_selected_k is None:
        ref_path = RERANKER_SNAPSHOT.parents[1] / "refs/main"
        if not ref_path.is_file() or ref_path.read_text().strip() != RERANKER_REVISION:
            fail("RERANKER_REVISION_NOT_FIXED")
        verify_file_hashes(RERANKER_SNAPSHOT, RERANKER_HASHES, "RERANKER_SNAPSHOT")
        from transformers import AutoModelForSequenceClassification
        reranker_tokenizer = AutoTokenizer.from_pretrained(
            RERANKER_SNAPSHOT, local_files_only=True
        )
        reranker = AutoModelForSequenceClassification.from_pretrained(
            RERANKER_SNAPSHOT, local_files_only=True, dtype=torch.float32
        ).to("cpu").eval()
        if reranker.config.num_labels != 1:
            fail("RERANKER_SINGLE_LOGIT_CONTRACT_MISMATCH")
        reranker_identity = {
            "model_id": RERANKER_MODEL_ID,
            "revision": RERANKER_REVISION,
            "snapshot_file_sha256": RERANKER_HASHES,
            "library": "transformers + torch",
            "transformers_version": transformers.__version__,
            "torch_version": torch.__version__,
            "device": "CPU",
            "dtype": "float32",
            "max_length": RERANKER_MAX_LENGTH,
            "scoring_implementation": (
                "AutoModelForSequenceClassification.eval; tokenizer(query, candidate_retrieval_text, "
                "padding=true, truncation=true, max_length=512); torch.inference_mode; "
                "single raw logit; descending stable sort preserving dense rank on exact ties"
            ),
        }

        def rerank(query: str, candidates: list[dict[str, Any]]) -> list[dict[str, Any]]:
            nonlocal reranker_executions
            reranker_executions += 1
            scores = []
            texts = [stored_chunks[row["internal_chunk_id"]]["content"] for row in candidates]
            for offset in range(0, len(candidates), RERANKER_BATCH_SIZE):
                batch_queries = [query] * min(RERANKER_BATCH_SIZE, len(candidates) - offset)
                encoded = reranker_tokenizer(
                    batch_queries,
                    texts[offset:offset + RERANKER_BATCH_SIZE],
                    padding=True, truncation=True,
                    max_length=RERANKER_MAX_LENGTH, return_tensors="pt",
                )
                with torch.inference_mode():
                    logits = reranker(**encoded).logits.reshape(-1).float()
                scores.extend(float(value) for value in logits.cpu().tolist())
            if len(scores) != len(candidates) or not np.isfinite(scores).all():
                fail("RERANKER_SCORE_OUTPUT_INVALID")
            scored = [dict(row, reranker_score=score) for row, score in zip(candidates, scores)]
            scored.sort(key=lambda row: -row["reranker_score"])
            for rank, row in enumerate(scored, 1):
                row["reranked_rank"] = rank
            return scored

        b_full_rankings: dict[str, list[list[dict[str, Any]]]] = {}
        for qid in QUESTION_IDS:
            repeats = []
            for _ in range(2):
                dense = resolve_dense_results(
                    await rag.chunks_vdb.query(
                        questions[qid]["query"], top_k=DENSE_CANDIDATE_K
                    ),
                    stored_chunks, retrieval_by_claim, sidecar_by_claim,
                )
                repeats.append(rerank(questions[qid]["query"], dense))
            b_full_rankings[qid] = repeats
        b_rankings = {
            top_k: {
                qid: [ranking[:top_k] for ranking in b_full_rankings[qid]]
                for qid in QUESTION_IDS
            }
            for top_k in TOP_K_GRID
        }
        correction_b = score_grid(b_rankings, questions)
        b_selected_k = select_k(correction_b)
        del reranker

    selected_method = None
    selected_top_k = None
    selected_config = None
    if a_selected_k is not None:
        selected_method = "OFFICIAL_QUERY_PREFIX"
        selected_top_k = a_selected_k
        selected_config = {
            "query_prefix": QUERY_PREFIX,
            "query_prefix_policy": QUERY_PREFIX_POLICY,
            "dense_candidate_k": a_selected_k,
            "reranker": "NONE",
            "final_top_k": a_selected_k,
        }
    elif b_selected_k is not None:
        selected_method = "OFFICIAL_QUERY_PREFIX_PLUS_ONE_LOCAL_RERANKER"
        selected_top_k = b_selected_k
        selected_config = {
            "query_prefix": QUERY_PREFIX,
            "query_prefix_policy": QUERY_PREFIX_POLICY,
            "dense_candidate_k": DENSE_CANDIDATE_K,
            "reranker": reranker_identity,
            "final_top_k": b_selected_k,
        }
    if selected_config is not None:
        selected_config.update({
            "claim_id_source": "stored chunk source_id",
            "sidecar_resolution": "exact evidence_sidecar lookup by formal_claim_id",
            "allowed_evidence_per_retrieved_claim": ["DIRECT_RESULT", "METHOD_BOUNDARY"],
            "query_rewrite": "NO",
            "llm_retrieval_planning": "NO",
            "graph_neighbor_expansion": "NO",
            "adjacent_evidence_borrowing": "NO",
        })

    successful = selected_config is not None
    evaluated_results = [correction_a] + ([correction_b] if correction_b else [])
    all_rows = [
        row
        for result in evaluated_results
        for k_result in result.values()
        for question in k_result["questions"]
        for ranking in question["rankings"].values()
        for row in ranking
    ]
    if not all(
        row[field] == "exact"
        for row in all_rows
        for field in (
            "formal_to_sidecar_resolution",
            "direct_result_resolution",
            "method_boundary_resolution",
        )
    ):
        fail("EVIDENCE_EXACT_RESOLUTION_FAILURE")
    baseline_ranks = [
        target["exact_rank"]
        for question in baseline_target_exact_ranks
        for target in question["targets"]
        if target["exact_rank"] is not None
    ]
    if len(baseline_ranks) != TARGET_COUNT:
        fail("BASELINE_TARGET_EXACT_RANK_UNRESOLVED")

    verify_post_run(inputs)
    await rag.finalize_storages()
    finalize_share_data()
    verify_post_run(inputs)
    if model_generation_calls != 0:
        fail("MODEL_GENERATION_CALL_DETECTED")

    if reranker_identity is not None:
        inputs["reranker_model"] = reranker_identity
    blockers = []
    if not successful:
        best = correction_b if correction_b is not None else correction_a
        blockers = [
            {
                "question_id": q["question_id"],
                "missing_target_formal_claim_ids": q["missing_target_formal_claim_ids"],
                "failure": (
                    "NOT_WITHIN_RERANKED_TOP_16_FROM_DENSE_TOP_32"
                    if correction_b is not None
                    else "NOT_WITHIN_PREFIX_DENSE_TOP_16"
                ),
            }
            for q in best["16"]["questions"]
            if q["missing_target_formal_claim_ids"]
        ]

    result = {
        "record_type": "FORMAL_LIGHTRAG_DEV_RETRIEVAL_AND_METHOD_CONFIG_V2",
        "package_version": "2",
        "input_hashes": inputs,
        "baseline_target_exact_ranks": baseline_target_exact_ranks,
        "baseline_target_rank_summary": {
            "min": min(baseline_ranks),
            "median": statistics.median(baseline_ranks),
            "max": max(baseline_ranks),
        },
        "correction_A": {
            "executed": "YES",
            "method": "OFFICIAL_QUERY_PREFIX",
            "query_prefix": QUERY_PREFIX,
            "query_prefix_policy": QUERY_PREFIX_POLICY,
            "document_vectors_rebuilt": "NO",
            "results": correction_a,
            "selected_top_k": a_selected_k,
        },
        "correction_B": (
            {
                "executed": "YES",
                "method": "OFFICIAL_QUERY_PREFIX_PLUS_ONE_LOCAL_RERANKER",
                "dense_candidate_k": DENSE_CANDIDATE_K,
                "reranker": reranker_identity,
                "reranker_executions": reranker_executions,
                "results": correction_b,
                "selected_top_k": b_selected_k,
            }
            if correction_b is not None
            else {"executed": "NO", "reason": "CORRECTION_A_SATISFIED_FREEZE_GATE"}
        ),
        "selected_method": selected_method,
        "selected_config": selected_config,
        "integrity_checks": {
            "input_hashes_unchanged_after_run": "YES",
            "workspace_mutated": "NO",
            "canonical_kb_mutated": "NO",
            "v1_runner_mutated": "NO",
            "v1_result_mutated": "NO",
            "formal_to_sidecar_resolution": "100% exact",
            "direct_result_resolution": "100% exact",
            "method_boundary_resolution": "100% exact",
            "claim_split": 0,
            "claim_merge": 0,
            "adjacent_evidence_borrowing": "NO",
            "graph_neighbor_claim_expansion": "NO",
            "api_calls": 0,
            "network_requests": 0,
            "model_generation_calls": model_generation_calls,
            "formal_test_read": "NO",
            "secret_read": "NO",
            "embedding_calls": embedding_calls,
        },
        "status": {
            "blockers": blockers,
            "dev_retrieval_integrity": "PASS" if successful else "FAIL",
            "retrieval_config_freeze": "COMPLETE" if successful else "NO",
            "next_readiness": (
                "READY_FOR_FINAL_METHOD_ASSEMBLY_DEV_SMOKE_AND_FREEZE"
                if successful else "BLOCKED_RETRIEVAL_METHOD_REDESIGN_REQUIRED"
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
