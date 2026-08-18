#!/usr/bin/env python3
"""Evaluate the final field-aware DEV candidate and freeze the selected method."""

from __future__ import annotations

import asyncio
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path
import re
import sys
import types
from typing import Any

import numpy as np


ROOT = Path(__file__).resolve().parents[2]
FORMAL_ROOT = ROOT / "results_v3/formal_lightrag_kb"
CANONICAL = FORMAL_ROOT / "build_v1/build_A/generation"
WORKSPACE = FORMAL_ROOT / "lightrag_workspace_v1"
V2_RUNNER = FORMAL_ROOT / "run_formal_lightrag_dev_retrieval_v2.py"
V2_RESULT = FORMAL_ROOT / "formal_lightrag_dev_retrieval_and_method_config_v2.json"
FREEZE_MANIFEST = FORMAL_ROOT / "formal_lightrag_kb_freeze_manifest_v1.json"
QUESTION_PACKAGE = (
    ROOT
    / "results_v3/generation_model_selection/formal_execution_v2"
    / "generation_model_formal_comparison_execution_package_v2.json"
)
OUTPUT = FORMAL_ROOT / "formal_lightrag_final_retrieval_config_v1.json"

EXPECTED_V2_RUNNER_SHA256 = (
    "7bcf546b0c054e7efd7df0f674141c333ccae7e3efa268fd5646a17fe21ce12c"
)
EXPECTED_V2_RESULT_SHA256 = (
    "9f15b667e133ad58b6a073e87dbccb105581869e40165384f06655ca997d67d6"
)
EXPECTED_FREEZE_SHA256 = (
    "62483f272e9219ae34efcd0804d1e42724f6c557d8cad31e94039c387fe731a2"
)
EXPECTED_GENERATION_SHA256 = (
    "e14203d39bed42176dfe577359a2a36ab1c81e955f02f67c0a3dfc527c428a82"
)

MODEL_ID = "BAAI/bge-small-zh-v1.5"
MODEL_REVISION = "7999e1d3359715c523056ef9478215996d62a620"
MODEL_SNAPSHOT = (
    Path.home()
    / ".cache/huggingface/hub/models--BAAI--bge-small-zh-v1.5/snapshots"
    / MODEL_REVISION
)
MODEL_HASHES = {
    "config.json": "3853a7979202c348751b753e36f579c41d8da7d36af617d3d907e1fc9b441f2a",
    "model.safetensors": "354763b9b1357bc9c44f62c6be2276321081ed2567773608c0d0785b61d5a026",
    "tokenizer.json": "48cea5d44424912a6fd1ea647bf4fe50b55ab8b1e5879c3275f80e339e8fae26",
    "tokenizer_config.json": "e6f3b96db926a37d4039995fbf5ad17de158dfb8f6343d607e4dbaad18d75f5a",
    "special_tokens_map.json": "b6d346be366a7d1d48332dbc9fdf3bf8960b5d879522b7799ddba59e76237ee3",
    "vocab.txt": "45bbac6b341c319adc98a532532882e91a9cefc0329aa57bac9ae761c27b291c",
}
EMBEDDING_DIMENSION = 512
MAX_LENGTH = 512

QUESTION_IDS = [
    "R2Q-DEV-001", "R2Q-DEV-002", "R2Q-DEV-004", "R2Q-DEV-005",
    "R2Q-DEV-010", "R2Q-DEV-011", "R2Q-DEV-012", "R2Q-DEV-013",
    "R2Q-DEV-014", "R2Q-DEV-017", "R2Q-DEV-020", "R2Q-DEV-024",
]
QUESTION_COUNT = 12
TARGET_COUNT = 16
FIELD_AWARE_TOP_K = 8
DENSE_QUERY_K = 104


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


def normalize_field_text(value: str) -> str:
    """Apply only casefold, whitespace collapse, and strip to the Unicode string."""
    return re.sub(r"\s+", " ", value.casefold()).strip()


def field_tier(query: str, factor: str, outcome: str) -> tuple[int, bool, bool]:
    normalized_query = normalize_field_text(query)
    normalized_factor = normalize_field_text(factor)
    normalized_outcome = normalize_field_text(outcome)
    outcome_match = bool(normalized_outcome) and normalized_outcome in normalized_query
    factor_match = bool(normalized_factor) and normalized_factor in normalized_query
    if outcome_match and factor_match:
        tier = 3
    elif outcome_match:
        tier = 2
    elif factor_match:
        tier = 1
    else:
        tier = 0
    return tier, outcome_match, factor_match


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


def verify_inputs() -> dict[str, Any]:
    if OUTPUT.exists() or OUTPUT.is_symlink():
        fail("OUTPUT_ALREADY_EXISTS")
    if sha256_file(V2_RUNNER) != EXPECTED_V2_RUNNER_SHA256:
        fail("V2_RUNNER_SHA256_MISMATCH")
    if sha256_file(V2_RESULT) != EXPECTED_V2_RESULT_SHA256:
        fail("V2_RESULT_SHA256_MISMATCH")
    if sha256_file(FREEZE_MANIFEST) != EXPECTED_FREEZE_SHA256:
        fail("FREEZE_MANIFEST_SHA256_MISMATCH")
    manifest = json.loads(FREEZE_MANIFEST.read_text(encoding="utf-8"))
    if manifest["generation_sha256"] != EXPECTED_GENERATION_SHA256:
        fail("GENERATION_SHA256_MISMATCH")
    canonical_hashes = {}
    for item in manifest["package_files"]:
        observed = sha256_file(CANONICAL / item["file_name"])
        if observed != item["sha256"]:
            fail(f"CANONICAL_FILE_SHA256_MISMATCH:{item['file_name']}")
        canonical_hashes[item["file_name"]] = observed
    workspace_hashes = {
        str(path.relative_to(ROOT)): sha256_file(path)
        for path in sorted(WORKSPACE.iterdir()) if path.is_file()
    }
    for name, expected in MODEL_HASHES.items():
        path = MODEL_SNAPSHOT / name
        if not path.is_file() or sha256_file(path) != expected:
            fail(f"MODEL_SNAPSHOT_IDENTITY_MISMATCH:{name}")
    return {
        "v2_runner_sha256": EXPECTED_V2_RUNNER_SHA256,
        "v2_result_sha256": EXPECTED_V2_RESULT_SHA256,
        "freeze_manifest_sha256": EXPECTED_FREEZE_SHA256,
        "formal_kb_generation_sha256": EXPECTED_GENERATION_SHA256,
        "question_package_sha256": sha256_file(QUESTION_PACKAGE),
        "canonical_package_file_sha256": canonical_hashes,
        "workspace_file_sha256": workspace_hashes,
        "embedding_model": {
            "model_id": MODEL_ID,
            "revision": MODEL_REVISION,
            "pooling": "CLS",
            "normalization": "L2",
            "dimension": EMBEDDING_DIMENSION,
            "device": "CPU",
            "dtype": "float32",
            "snapshot_file_sha256": MODEL_HASHES,
        },
    }


def load_questions() -> tuple[dict[str, dict[str, Any]], list[str]]:
    package = json.loads(QUESTION_PACKAGE.read_text(encoding="utf-8"))
    if package["dev_question_ids"] != QUESTION_IDS:
        fail("DEV_QUESTION_AUTHORITY_MISMATCH")
    questions = {}
    all_targets = set()
    for question_id in QUESTION_IDS:
        payload = package["question_payloads"][question_id]
        query = payload["question_visible_input"]
        targets = sorted({
            transaction["formal_claim_id"]
            for transaction in payload["formal_evidence_transactions"]
        })
        questions[question_id] = {"query": query, "targets": targets}
        all_targets.update(targets)
    if len(questions) != QUESTION_COUNT or len(all_targets) != TARGET_COUNT:
        fail("QUESTION_OR_TARGET_COUNT_MISMATCH")
    return questions, sorted(all_targets)


def exact_resolution(
    claim_id: str,
    retrieval: dict[str, Any],
    sidecar: dict[str, Any],
) -> dict[str, str]:
    direct = sidecar.get("direct_result", {})
    method = sidecar.get("method_boundary", {})
    direct_exact = (
        direct.get("formal_claim_id") == claim_id
        and direct.get("support_role") == "DIRECT_RESULT"
        and direct.get("formal_evidence_id")
        == retrieval.get("direct_result_formal_evidence_id")
    )
    method_exact = (
        method.get("formal_claim_id") == claim_id
        and method.get("support_role") == "METHOD_BOUNDARY"
        and method.get("formal_evidence_id")
        == retrieval.get("method_boundary_formal_evidence_id")
    )
    return {
        "formal_to_sidecar_resolution": "exact",
        "direct_result_resolution": "exact" if direct_exact else "FAIL",
        "method_boundary_resolution": "exact" if method_exact else "FAIL",
    }


def verify_post_run(inputs: dict[str, Any]) -> None:
    if sha256_file(V2_RUNNER) != EXPECTED_V2_RUNNER_SHA256:
        fail("V2_RUNNER_MUTATED")
    if sha256_file(V2_RESULT) != EXPECTED_V2_RESULT_SHA256:
        fail("V2_RESULT_MUTATED")
    current_workspace = {
        str(path.relative_to(ROOT)): sha256_file(path)
        for path in sorted(WORKSPACE.iterdir()) if path.is_file()
    }
    if current_workspace != inputs["workspace_file_sha256"]:
        fail("WORKSPACE_MUTATED")
    manifest = json.loads(FREEZE_MANIFEST.read_text(encoding="utf-8"))
    current_canonical = {
        item["file_name"]: sha256_file(CANONICAL / item["file_name"])
        for item in manifest["package_files"]
    }
    if current_canonical != inputs["canonical_package_file_sha256"]:
        fail("CANONICAL_KB_MUTATED")
    if sha256_file(QUESTION_PACKAGE) != inputs["question_package_sha256"]:
        fail("QUESTION_PACKAGE_MUTATED")


async def main() -> None:
    inputs = verify_inputs()
    questions, unique_targets = load_questions()
    v2 = json.loads(V2_RESULT.read_text(encoding="utf-8"))
    a_metrics = v2["correction_A"]["results"]["16"]["metrics"]
    if (
        a_metrics["target_claim_hits_fraction"] != "6/16"
        or a_metrics["question_complete_coverage_fraction"] != "4/12"
        or a_metrics["question_at_least_one_target_fraction"] != "4/12"
    ):
        fail("FROZEN_CANDIDATE_A_METRICS_MISMATCH")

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
    tokenizer = AutoTokenizer.from_pretrained(MODEL_SNAPSHOT, local_files_only=True)
    model = AutoModel.from_pretrained(
        MODEL_SNAPSHOT, local_files_only=True, dtype=torch.float32
    ).to("cpu").eval()
    embedding_calls = 0

    async def frozen_no_prefix_cls_embedding(texts: list[str]) -> np.ndarray:
        nonlocal embedding_calls
        embedding_calls += 1
        encoded = tokenizer(
            texts, padding=True, truncation=True,
            max_length=MAX_LENGTH, return_tensors="pt"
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
            max_token_size=MAX_LENGTH,
            func=frozen_no_prefix_cls_embedding,
        ),
        embedding_func_max_async=1,
        llm_model_func=forbidden_llm,
        auto_manage_storages_states=False,
    )
    await rag.initialize_storages()
    stored_chunks = await rag.text_chunks.get_all()
    retrieval_rows = read_jsonl(CANONICAL / "retrieval_records.jsonl")
    sidecar_rows = read_jsonl(CANONICAL / "evidence_sidecar.jsonl")
    retrieval_by_claim = {row["formal_claim_id"]: row for row in retrieval_rows}
    sidecar_by_claim = {row["formal_claim_id"]: row for row in sidecar_rows}
    if (
        len(stored_chunks) != 104
        or len(retrieval_by_claim) != 104
        or set(retrieval_by_claim) != set(sidecar_by_claim)
        or not set(unique_targets).issubset(retrieval_by_claim)
    ):
        fail("FROZEN_RETRIEVAL_DOMAIN_MISMATCH")

    question_results = []
    target_hits = complete_coverage = at_least_one = repeat_matches = 0
    resolution_count = direct_count = method_count = 0
    target_ids_used_for_retrieval = False
    for question_id in QUESTION_IDS:
        query = questions[question_id]["query"]
        repeat_rankings = []
        for _repeat in range(2):
            raw_results = await rag.chunks_vdb.query(query, top_k=DENSE_QUERY_K)
            if len(raw_results) != 104:
                fail(f"DENSE_TOP_104_INCOMPLETE:{question_id}")
            candidates = []
            for raw in raw_results:
                internal_chunk_id = raw["id"]
                stored = stored_chunks.get(internal_chunk_id)
                if stored is None or stored.get("content") != raw.get("content"):
                    fail(f"INTERNAL_CHUNK_EXACT_RESOLUTION_FAILURE:{internal_chunk_id}")
                claim_id = stored.get("source_id")
                retrieval = retrieval_by_claim.get(claim_id)
                sidecar = sidecar_by_claim.get(claim_id)
                if retrieval is None or sidecar is None:
                    fail(f"CLAIM_SIDECAR_EXACT_RESOLUTION_FAILURE:{claim_id}")
                tier, outcome_match, factor_match = field_tier(
                    query, retrieval["factor_identity"], retrieval["outcome_identity"]
                )
                candidates.append({
                    "internal_chunk_id": internal_chunk_id,
                    "formal_claim_id": claim_id,
                    "field_tier": tier,
                    "outcome_match": outcome_match,
                    "factor_match": factor_match,
                    "dense_score": float(raw["distance"]),
                    **exact_resolution(claim_id, retrieval, sidecar),
                })
            candidates.sort(
                key=lambda row: (
                    -row["field_tier"],
                    -row["dense_score"],
                    row["formal_claim_id"],
                )
            )
            final_rows = candidates[:FIELD_AWARE_TOP_K]
            for rank, row in enumerate(final_rows, 1):
                row["final_rank"] = rank
                resolution_count += int(row["formal_to_sidecar_resolution"] == "exact")
                direct_count += int(row["direct_result_resolution"] == "exact")
                method_count += int(row["method_boundary_resolution"] == "exact")
            repeat_rankings.append(final_rows)

        signatures = [
            [
                (
                    row["internal_chunk_id"], row["formal_claim_id"],
                    row["field_tier"], row["dense_score"],
                )
                for row in ranking
            ]
            for ranking in repeat_rankings
        ]
        repeat_match = signatures[0] == signatures[1]
        repeat_matches += int(repeat_match)

        # Evaluator-side scoring begins only after both rankings are finalized.
        targets = questions[question_id]["targets"]
        retrieved = [row["formal_claim_id"] for row in repeat_rankings[0]]
        hits = [target for target in targets if target in retrieved]
        missing = [target for target in targets if target not in retrieved]
        target_hits += len(hits)
        complete_coverage += int(not missing)
        at_least_one += int(bool(hits))
        question_results.append({
            "question_id": question_id,
            "query_source": "question_visible_input verbatim",
            "target_formal_claim_ids_evaluator_side_only": targets,
            "retrieved_ordered_formal_claim_ids": retrieved,
            "target_hit_count": len(hits),
            "missing_target_formal_claim_ids": missing,
            "all_target_claims_retrieved": "YES" if not missing else "NO",
            "exact_ranking_repeat_match": "YES" if repeat_match else "NO",
            "rankings": {
                "repeat_1": repeat_rankings[0],
                "repeat_2": repeat_rankings[1],
            },
        })

    expected_final_rows = QUESTION_COUNT * 2 * FIELD_AWARE_TOP_K
    sidecar_100 = (
        resolution_count == expected_final_rows
        and direct_count == expected_final_rows
        and method_count == expected_final_rows
    )
    b_metrics = {
        "target_claim_hits": target_hits,
        "target_claim_hits_fraction": f"{target_hits}/{TARGET_COUNT}",
        "target_claim_recall": target_hits / TARGET_COUNT,
        "question_complete_coverage": complete_coverage,
        "question_complete_coverage_fraction": f"{complete_coverage}/{QUESTION_COUNT}",
        "question_at_least_one_target": at_least_one,
        "question_at_least_one_target_fraction": f"{at_least_one}/{QUESTION_COUNT}",
        "ranking_repeat_match": repeat_matches,
        "ranking_repeat_match_fraction": f"{repeat_matches}/{QUESTION_COUNT}",
        "sidecar_resolution_100_percent": "YES" if sidecar_100 else "NO",
    }

    candidate_a = {
        "method": "OFFICIAL_QUERY_PREFIX",
        "target_hits": a_metrics["target_claim_hits"],
        "complete_coverage": a_metrics["question_complete_coverage"],
        "at_least_one_target": a_metrics["question_at_least_one_target"],
        "final_top_k": 16,
        "extra_field_routing": False,
    }
    candidate_b = {
        "method": "FIELD_AWARE_DENSE_V1",
        "target_hits": target_hits,
        "complete_coverage": complete_coverage,
        "at_least_one_target": at_least_one,
        "final_top_k": FIELD_AWARE_TOP_K,
        "extra_field_routing": True,
    }

    def selection_key(candidate: dict[str, Any]) -> tuple[int, int, int, int, int]:
        return (
            candidate["target_hits"],
            candidate["complete_coverage"],
            candidate["at_least_one_target"],
            -candidate["final_top_k"],
            int(not candidate["extra_field_routing"]),
        )

    selected = max([candidate_a, candidate_b], key=selection_key)
    if selected["method"] == "OFFICIAL_QUERY_PREFIX":
        final_config = {
            "final_retrieval_method": "OFFICIAL_QUERY_PREFIX",
            "query_prefix_policy": "BGE_ZH_RETRIEVAL_INSTRUCTION_V1",
            "query_prefix": "为这个句子生成表示以用于检索相关文章：",
            "field_routing_policy": "NONE",
            "dense_backend": "LightRAG 1.2.8 chunks_vdb",
            "embedding_identity": (
                "BAAI/bge-small-zh-v1.5@" + MODEL_REVISION + " CLS L2 float32"
            ),
            "final_top_k": 16,
            "dev_target_hits": a_metrics["target_claim_hits_fraction"],
            "dev_target_recall": a_metrics["target_claim_recall"],
            "dev_complete_coverage": a_metrics["question_complete_coverage_fraction"],
            "dev_at_least_one_target": a_metrics[
                "question_at_least_one_target_fraction"
            ],
        }
    else:
        final_config = {
            "final_retrieval_method": "FIELD_AWARE_DENSE_V1",
            "query_prefix_policy": "NONE",
            "query_prefix": "NONE",
            "field_routing_policy": (
                "normalized exact substring tier 3 outcome+factor; tier 2 outcome; "
                "tier 1 factor; tier 0 neither"
            ),
            "dense_backend": "LightRAG 1.2.8 chunks_vdb top_k=104",
            "embedding_identity": (
                "BAAI/bge-small-zh-v1.5@" + MODEL_REVISION + " CLS L2 float32"
            ),
            "final_top_k": FIELD_AWARE_TOP_K,
            "dev_target_hits": b_metrics["target_claim_hits_fraction"],
            "dev_target_recall": b_metrics["target_claim_recall"],
            "dev_complete_coverage": b_metrics["question_complete_coverage_fraction"],
            "dev_at_least_one_target": b_metrics[
                "question_at_least_one_target_fraction"
            ],
        }
    final_config.update({
        "claim_id_source": "stored chunk source_id",
        "evidence_resolution": "exact evidence_sidecar lookup by formal_claim_id",
        "allowed_evidence_per_retrieved_claim": ["DIRECT_RESULT", "METHOD_BOUNDARY"],
        "graph_neighbor_expansion": "NO",
        "adjacent_evidence_borrowing": "NO",
        "query_rewrite": "NO",
        "llm_retrieval_planning": "NO",
    })

    verify_post_run(inputs)
    await rag.finalize_storages()
    finalize_share_data()
    verify_post_run(inputs)
    integrity_pass = (
        repeat_matches == QUESTION_COUNT
        and sidecar_100
        and not target_ids_used_for_retrieval
        and model_generation_calls == 0
    )
    if not integrity_pass:
        fail("RETRIEVAL_PIPELINE_INTEGRITY_FAILURE")

    result = {
        "record_type": "FORMAL_LIGHTRAG_FINAL_RETRIEVAL_CONFIG_V1",
        "input_hashes": inputs,
        "candidate_A_frozen_observation": {
            "method": "OFFICIAL_QUERY_PREFIX",
            "final_top_k": 16,
            "metrics": a_metrics,
            "source": "v2 result correction_A top_k=16",
        },
        "candidate_B_field_aware_observation": {
            "method": "FIELD_AWARE_DENSE_V1",
            "normalization": "Unicode original string -> casefold -> whitespace collapse -> strip",
            "tier_rule": {
                "3": "outcome_match AND factor_match",
                "2": "outcome_match",
                "1": "factor_match",
                "0": "neither",
            },
            "dense_query_k": DENSE_QUERY_K,
            "final_top_k": FIELD_AWARE_TOP_K,
            "sort": "field_tier DESC, dense_score DESC, formal_claim_id ASC exact tie fallback",
            "metrics": b_metrics,
            "questions": question_results,
        },
        "mechanical_selection": {
            "ordered_rules": [
                "higher target_hits",
                "higher complete_coverage",
                "higher question_at_least_one_target",
                "smaller final_top_k",
                "candidate A without extra field routing",
            ],
            "candidate_A_selection_key": list(selection_key(candidate_a)),
            "candidate_B_selection_key": list(selection_key(candidate_b)),
            "selected_method": selected["method"],
        },
        "final_retrieval_config": final_config,
        "integrity_checks": {
            "ranking_deterministic": "YES",
            "ranking_repeat_match": b_metrics["ranking_repeat_match_fraction"],
            "sidecar_resolution": "100% exact",
            "direct_result_resolution": "100% exact",
            "method_boundary_resolution": "100% exact",
            "target_ids_used_for_retrieval": "NO",
            "formal_test_read": "NO",
            "gold_read": "NO",
            "api_calls": 0,
            "network_requests": 0,
            "model_generation_calls": model_generation_calls,
            "workspace_mutated": "NO",
            "canonical_kb_mutated": "NO",
            "v2_runner_mutated": "NO",
            "v2_result_mutated": "NO",
            "claim_split": 0,
            "claim_merge": 0,
            "adjacent_evidence_borrowing": "NO",
            "graph_neighbor_expansion": "NO",
            "embedding_calls": embedding_calls,
        },
        "status": {
            "retrieval_pipeline_integrity": "PASS",
            "retrieval_config_freeze": "COMPLETE",
            "further_retrieval_tuning": "PROHIBITED",
            "blockers": [],
            "next_readiness": (
                "READY_FOR_FINAL_EVIDENCE_CONSTRAINED_METHOD_ASSEMBLY_DEV_SMOKE_AND_FREEZE"
            ),
        },
    }
    OUTPUT.write_text(
        json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(json.dumps({
        "field_aware_metrics": b_metrics,
        "selected_method": selected["method"],
        "status": result["status"],
    }, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    asyncio.run(main())
