#!/usr/bin/env python3
"""Load the frozen Formal LightRAG KB into one fresh, isolated LightRAG workspace.

This adapter is deliberately narrow: it verifies frozen identities, constructs the
frozen offline CLS embedding wrapper, invokes LightRAG 1.2.8 insert_custom_kg, and
performs structural validation. It does not run retrieval or model generation.
"""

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


PROJECT_ROOT = Path(__file__).resolve().parents[3]
FORMAL_ROOT = PROJECT_ROOT / "results_v3" / "formal_lightrag_kb"
FREEZE_MANIFEST = FORMAL_ROOT / "formal_lightrag_kb_freeze_manifest_v1.json"
CANONICAL_GENERATION = FORMAL_ROOT / "build_v1" / "build_A" / "generation"
WORKSPACE = FORMAL_ROOT / "lightrag_workspace_v1"

EXPECTED_FREEZE_SHA256 = (
    "62483f272e9219ae34efcd0804d1e42724f6c557d8cad31e94039c387fe731a2"
)
EXPECTED_GENERATION_SHA256 = (
    "e14203d39bed42176dfe577359a2a36ab1c81e955f02f67c0a3dfc527c428a82"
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
BATCH_SIZE_MAX = 16

EXPECTED_SNAPSHOT_HASHES = {
    "config.json": "3853a7979202c348751b753e36f579c41d8da7d36af617d3d907e1fc9b441f2a",
    "model.safetensors": "354763b9b1357bc9c44f62c6be2276321081ed2567773608c0d0785b61d5a026",
    "tokenizer.json": "48cea5d44424912a6fd1ea647bf4fe50b55ab8b1e5879c3275f80e339e8fae26",
    "tokenizer_config.json": "e6f3b96db926a37d4039995fbf5ad17de158dfb8f6343d607e4dbaad18d75f5a",
    "special_tokens_map.json": "b6d346be366a7d1d48332dbc9fdf3bf8960b5d879522b7799ddba59e76237ee3",
    "vocab.txt": "45bbac6b341c319adc98a532532882e91a9cefc0329aa57bac9ae761c27b291c",
}


def fail(code: str) -> None:
    raise RuntimeError(code)


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def canonical_json(value: Any) -> str:
    return json.dumps(
        value, ensure_ascii=False, sort_keys=True, separators=(",", ":")
    )


def read_jsonl(path: Path) -> list[dict[str, Any]]:
    with path.open("r", encoding="utf-8") as handle:
        return [json.loads(line) for line in handle if line.strip()]


def verify_frozen_inputs() -> tuple[dict[str, Any], dict[str, str]]:
    if WORKSPACE.exists() or WORKSPACE.is_symlink():
        fail("WORKSPACE_NOT_FRESH")
    if sha256_file(FREEZE_MANIFEST) != EXPECTED_FREEZE_SHA256:
        fail("FREEZE_MANIFEST_SHA256_MISMATCH")

    manifest = json.loads(FREEZE_MANIFEST.read_text(encoding="utf-8"))
    if manifest.get("generation_sha256") != EXPECTED_GENERATION_SHA256:
        fail("FREEZE_GENERATION_SHA256_MISMATCH")
    canonical = manifest.get("canonical_generation", {})
    if canonical.get("role") != "CANONICAL_FORMAL_KB":
        fail("CANONICAL_ROLE_MISMATCH")
    if canonical.get("path") != str(CANONICAL_GENERATION.relative_to(PROJECT_ROOT)):
        fail("CANONICAL_PATH_MISMATCH")

    expected = {
        row["file_name"]: row["sha256"] for row in manifest["package_files"]
    }
    if len(expected) != 10:
        fail("CANONICAL_FILE_CARDINALITY_MISMATCH")
    observed: dict[str, str] = {}
    for file_name, expected_hash in expected.items():
        path = CANONICAL_GENERATION / file_name
        if not path.is_file():
            fail(f"CANONICAL_FILE_MISSING:{file_name}")
        observed[file_name] = sha256_file(path)
        if observed[file_name] != expected_hash:
            fail(f"CANONICAL_FILE_SHA256_MISMATCH:{file_name}")

    package_manifest = json.loads(
        (CANONICAL_GENERATION / "package_manifest.json").read_text(encoding="utf-8")
    )
    if package_manifest.get("generation_sha256") != EXPECTED_GENERATION_SHA256:
        fail("CANONICAL_PACKAGE_GENERATION_SHA256_MISMATCH")
    return manifest, observed


def verify_snapshot() -> None:
    if not MODEL_SNAPSHOT.is_dir():
        fail("FROZEN_MODEL_SNAPSHOT_MISSING")
    if MODEL_SNAPSHOT.name != MODEL_REVISION:
        fail("FROZEN_MODEL_REVISION_MISMATCH")
    for file_name, expected_hash in EXPECTED_SNAPSHOT_HASHES.items():
        path = MODEL_SNAPSHOT / file_name
        if not path.is_file() or sha256_file(path) != expected_hash:
            fail(f"FROZEN_MODEL_FILE_IDENTITY_MISMATCH:{file_name}")


def configure_offline_runtime() -> None:
    os.environ["HF_HUB_OFFLINE"] = "1"
    os.environ["TRANSFORMERS_OFFLINE"] = "1"
    os.environ["HF_DATASETS_OFFLINE"] = "1"
    os.environ["TOKENIZERS_PARALLELISM"] = "false"

    # LightRAG imports call load_dotenv at module import. Replace that call before
    # importing LightRAG so no dotenv file is searched for or read in this stage.
    import dotenv

    dotenv.load_dotenv = lambda *args, **kwargs: False


def configure_lightrag_dependency_runtime() -> None:
    """Expose LightRAG-only dependencies after transformers is fully loaded."""
    if str(PROJECT_ROOT) not in sys.path:
        sys.path.insert(0, str(PROJECT_ROOT))
    # The project LightRAG package is editable in the Python 3.11 venv, while the
    # frozen torch/transformers runtime is installed in the invoking Python 3.13.
    # Delaying this path addition prevents transformers from mistaking unrelated
    # Python-3.11 binary packages for compatible optional system dependencies.
    venv_packages = PROJECT_ROOT / ".venv" / "lib" / "python3.11" / "site-packages"
    if str(venv_packages) not in sys.path:
        sys.path.append(str(venv_packages))

    # NetworkXStorage imports graspologic only for an optional node2vec method that
    # this insertion path never invokes. The installed Python-3.11 graspologic
    # binary is not loadable in Python 3.13, so provide a fail-closed import shim.
    # The graph storage itself remains the unmodified LightRAG NetworkXStorage.
    graspologic = types.ModuleType("graspologic")
    embed = types.SimpleNamespace(
        node2vec_embed=lambda *args, **kwargs: fail("NODE2VEC_FORBIDDEN")
    )
    graspologic.embed = embed
    sys.modules["graspologic"] = graspologic

    import pipmaster

    pipmaster.install = lambda *args, **kwargs: fail("PACKAGE_INSTALL_FORBIDDEN")


class FrozenTokenizerCounter:
    """Offline token counter used only for LightRAG chunk metadata."""

    def __init__(self, tokenizer: Any):
        self.tokenizer = tokenizer

    def encode(self, text: str) -> list[int]:
        return self.tokenizer.encode(
            text, add_special_tokens=True, truncation=False
        )


def node_identity(node: dict[str, Any]) -> str:
    return "FORMAL_NODE|" + canonical_json(
        {"node_key": node["node_key"], "node_type": node["node_type"]}
    )


def endpoint_identity(endpoint: dict[str, Any]) -> str:
    return "FORMAL_NODE|" + canonical_json(endpoint)


def build_custom_kg(
    retrieval_records: list[dict[str, Any]],
    sidecars: list[dict[str, Any]],
    graph_nodes: list[dict[str, Any]],
    graph_edges: list[dict[str, Any]],
) -> tuple[dict[str, Any], dict[str, str]]:
    if not (
        len(retrieval_records) == 104
        and len(sidecars) == 104
        and len(graph_nodes) == 366
        and len(graph_edges) == 728
    ):
        fail("FROZEN_RECORD_COUNT_MISMATCH")

    claim_ids = [row["formal_claim_id"] for row in retrieval_records]
    if len(set(claim_ids)) != 104:
        fail("FORMAL_CLAIM_ID_DUPLICATE")
    if {row["formal_claim_id"] for row in sidecars} != set(claim_ids):
        fail("SIDECAR_CLAIM_DOMAIN_MISMATCH")

    claims_by_source: dict[str, list[str]] = {}
    claims_by_dataset: dict[str, list[str]] = {}
    claims_by_cluster: dict[str, list[str]] = {}
    for row in retrieval_records:
        claims_by_source.setdefault(row["formal_source_id"], []).append(
            row["formal_claim_id"]
        )
        claims_by_dataset.setdefault(row["dataset_family_id"], []).append(
            row["formal_claim_id"]
        )
        claims_by_cluster.setdefault(row["independence_cluster"], []).append(
            row["formal_claim_id"]
        )

    node_claim: dict[str, str] = {}
    entities: list[dict[str, Any]] = []
    for node in graph_nodes:
        node_id = node_identity(node)
        node_type = node["node_type"]
        key = node["node_key"]
        props = node["properties"]
        if node_type == "CLAIM":
            source_claim = key["formal_claim_id"]
        elif node_type == "EVIDENCE_SUPPORT":
            source_claim = props["formal_claim_id"]
        elif node_type == "SOURCE":
            source_claim = min(claims_by_source[key["formal_source_id"]])
        elif node_type == "DATASET_FAMILY":
            source_claim = min(claims_by_dataset[key["dataset_family_id"]])
        elif node_type == "INDEPENDENCE_CLUSTER":
            source_claim = min(claims_by_cluster[key["independence_cluster"]])
        else:
            fail(f"UNSUPPORTED_FROZEN_NODE_TYPE:{node_type}")
        if source_claim not in set(claim_ids):
            fail("GRAPH_NODE_PROVENANCE_UNRESOLVED")
        node_claim[node_id] = source_claim
        entities.append(
            {
                "entity_name": node_id,
                "entity_type": node_type,
                "description": canonical_json(node),
                "source_id": source_claim,
            }
        )

    if len(node_claim) != 366:
        fail("GRAPH_NODE_IDENTITY_COLLISION")

    relationships: list[dict[str, Any]] = []
    pair_domain: set[tuple[str, str]] = set()
    for edge in graph_edges:
        src_id = endpoint_identity(edge["source"])
        tgt_id = endpoint_identity(edge["target"])
        if src_id not in node_claim or tgt_id not in node_claim:
            fail("GRAPH_EDGE_ENDPOINT_UNRESOLVED")
        pair = (src_id, tgt_id)
        if pair in pair_domain:
            fail("GRAPH_EDGE_PAIR_COLLISION")
        pair_domain.add(pair)
        relationships.append(
            {
                "src_id": src_id,
                "tgt_id": tgt_id,
                "description": canonical_json(edge),
                "keywords": edge["relation_type"],
                "weight": 1.0,
                "source_id": min(node_claim[src_id], node_claim[tgt_id]),
            }
        )

    custom_kg = {
        "chunks": [
            {
                "content": row["retrieval_text"],
                "source_id": row["formal_claim_id"],
                "chunk_order_index": 0,
            }
            for row in retrieval_records
        ],
        "entities": entities,
        "relationships": relationships,
    }
    return custom_kg, node_claim


async def main() -> None:
    _, baseline_hashes = verify_frozen_inputs()
    verify_snapshot()
    configure_offline_runtime()

    import networkx as nx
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

    tokenizer = AutoTokenizer.from_pretrained(
        MODEL_SNAPSHOT, local_files_only=True
    )
    model = AutoModel.from_pretrained(
        MODEL_SNAPSHOT,
        local_files_only=True,
        torch_dtype=torch.float32,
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
        outputs: list[np.ndarray] = []
        for offset in range(0, len(texts), BATCH_SIZE_MAX):
            batch = texts[offset : offset + BATCH_SIZE_MAX]
            encoded = tokenizer(
                batch,
                padding=True,
                truncation=True,
                max_length=MAX_LENGTH,
                return_tensors="pt",
            )
            encoded = {key: value.to("cpu") for key, value in encoded.items()}
            with torch.inference_mode():
                cls = model(**encoded).last_hidden_state[:, 0, :]
                normalized = torch_functional.normalize(cls, p=2, dim=1)
            matrix = normalized.detach().cpu().contiguous().numpy().astype(
                np.float32, copy=False
            )
            outputs.append(matrix)
        result = np.ascontiguousarray(np.concatenate(outputs, axis=0), dtype=np.float32)
        if result.shape != (len(texts), EMBEDDING_DIMENSION):
            fail("EMBEDDING_OUTPUT_SHAPE_MISMATCH")
        if result.dtype != np.float32:
            fail("EMBEDDING_OUTPUT_DTYPE_MISMATCH")
        if not np.isfinite(result).all():
            fail("EMBEDDING_NONFINITE_VALUE")
        return result

    smoke_inputs = [
        "水温与南美白对虾摄食行为的关系。",
        "Dissolved oxygen and shrimp feeding behavior.",
    ]
    smoke_a = await frozen_cls_embedding(smoke_inputs)
    smoke_b = await frozen_cls_embedding(smoke_inputs)
    if not np.array_equal(smoke_a, smoke_b):
        fail("EMBEDDING_REPEAT_DETERMINISM_FAILURE")
    if not np.allclose(np.linalg.norm(smoke_a, axis=1), 1.0, atol=1e-6):
        fail("EMBEDDING_L2_NORM_FAILURE")

    retrieval_records = read_jsonl(CANONICAL_GENERATION / "retrieval_records.jsonl")
    sidecars = read_jsonl(CANONICAL_GENERATION / "evidence_sidecar.jsonl")
    graph_nodes = read_jsonl(CANONICAL_GENERATION / "graph_nodes.jsonl")
    graph_edges = read_jsonl(CANONICAL_GENERATION / "graph_edges.jsonl")
    custom_kg, node_claim = build_custom_kg(
        retrieval_records, sidecars, graph_nodes, graph_edges
    )

    configure_lightrag_dependency_runtime()
    if importlib.metadata.version("lightrag-hku") != EXPECTED_LIGHTRAG_VERSION:
        fail("LIGHTRAG_VERSION_MISMATCH")

    from lightrag import LightRAG
    from lightrag.kg.shared_storage import (
        finalize_share_data,
        initialize_pipeline_status,
        initialize_share_data,
    )
    from lightrag.utils import EmbeddingFunc, clean_text, compute_mdhash_id
    import lightrag.utils as lightrag_utils

    # Prevent tiktoken from attempting to acquire an encoding asset. The token
    # count is chunk metadata only; no splitting uses it in insert_custom_kg.
    lightrag_utils.ENCODER = FrozenTokenizerCounter(tokenizer)

    expected_chunk_by_claim: dict[str, str] = {}
    for row in retrieval_records:
        chunk_id = compute_mdhash_id(clean_text(row["retrieval_text"]), prefix="chunk-")
        expected_chunk_by_claim[row["formal_claim_id"]] = chunk_id
    if len(set(expected_chunk_by_claim.values())) != 104:
        fail("RETRIEVAL_UNIT_CONTENT_ID_COLLISION")

    llm_calls = 0

    async def forbidden_llm(*args: Any, **kwargs: Any) -> str:
        nonlocal llm_calls
        llm_calls += 1
        fail("MODEL_GENERATION_FORBIDDEN")

    initialize_share_data(workers=1)
    await initialize_pipeline_status()
    WORKSPACE.mkdir(parents=False, exist_ok=False)

    rag = LightRAG(
        working_dir=str(WORKSPACE),
        embedding_func=EmbeddingFunc(
            embedding_dim=EMBEDDING_DIMENSION,
            max_token_size=MAX_LENGTH,
            func=frozen_cls_embedding,
        ),
        embedding_batch_num=BATCH_SIZE_MAX,
        embedding_func_max_async=1,
        llm_model_func=forbidden_llm,
        auto_manage_storages_states=False,
    )
    await rag.initialize_storages()

    graph_storage = rag.chunk_entity_relation_graph
    if graph_storage._graph.number_of_nodes() or graph_storage._graph.number_of_edges():
        fail("WORKSPACE_GRAPH_NOT_EMPTY")
    # Preserve the frozen source -> target direction. This is an adapter-level
    # deterministic representation choice within the stock NetworkXStorage.
    # NetworkXStorage 1.2.8 uses the mutable update-flag object itself in one
    # single-process reload condition; clear it to a boolean before first upsert
    # so the freshly assigned directed graph is not replaced by an empty Graph.
    graph_storage.storage_updated = False
    graph_storage._graph = nx.DiGraph()

    await rag.ainsert_custom_kg(
        custom_kg,
        full_doc_id=None,
        file_path="formal_lightrag_kb_l1_freeze_v1",
    )

    stored_chunks = await rag.text_chunks.get_all()
    if len(stored_chunks) != 104:
        fail("INSERTED_RETRIEVAL_UNIT_COUNT_MISMATCH")

    sidecar_by_claim = {row["formal_claim_id"]: row for row in sidecars}
    preserved = 0
    roundtrips = 0
    sidecar_resolutions = 0
    direct_resolutions = 0
    method_resolutions = 0
    for row in retrieval_records:
        claim_id = row["formal_claim_id"]
        internal_id = expected_chunk_by_claim[claim_id]
        stored = stored_chunks.get(internal_id)
        if stored is None:
            continue
        if stored.get("source_id") == claim_id:
            preserved += 1
        if (
            stored.get("source_id") == claim_id
            and stored.get("content") == clean_text(row["retrieval_text"])
            and expected_chunk_by_claim.get(stored["source_id"]) == internal_id
        ):
            roundtrips += 1
        sidecar = sidecar_by_claim.get(claim_id)
        if sidecar is None:
            continue
        sidecar_resolutions += 1
        direct = sidecar.get("direct_result", {})
        if (
            direct.get("formal_claim_id") == claim_id
            and direct.get("support_role") == "DIRECT_RESULT"
            and direct.get("formal_evidence_id")
            == row.get("direct_result_formal_evidence_id")
        ):
            direct_resolutions += 1
        method = sidecar.get("method_boundary", {})
        if (
            method.get("formal_claim_id") == claim_id
            and method.get("support_role") == "METHOD_BOUNDARY"
            and method.get("formal_evidence_id")
            == row.get("method_boundary_formal_evidence_id")
        ):
            method_resolutions += 1

    if (
        preserved,
        roundtrips,
        sidecar_resolutions,
        direct_resolutions,
        method_resolutions,
    ) != (104, 104, 104, 104, 104):
        fail("FORMAL_CLAIM_ROUNDTRIP_VALIDATION_FAILURE")

    graph = graph_storage._graph
    if not graph.is_directed():
        fail("GRAPH_DIRECTION_NOT_PRESERVED")
    if graph.number_of_nodes() != 366 or graph.number_of_edges() != 728:
        fail("GRAPH_CARDINALITY_MISMATCH")
    for node in graph_nodes:
        identity = node_identity(node)
        data = graph.nodes.get(identity)
        if data is None or data.get("description") != canonical_json(node):
            fail("GRAPH_NODE_IDENTITY_MISMATCH")
        expected_source = expected_chunk_by_claim[node_claim[identity]]
        if data.get("source_id") != expected_source:
            fail("GRAPH_NODE_PROVENANCE_MISMATCH")
    for edge in graph_edges:
        src_id = endpoint_identity(edge["source"])
        tgt_id = endpoint_identity(edge["target"])
        data = graph.get_edge_data(src_id, tgt_id)
        if (
            data is None
            or data.get("description") != canonical_json(edge)
            or data.get("keywords") != edge["relation_type"]
        ):
            fail("GRAPH_EDGE_IDENTITY_MISMATCH")

    chunks_vdb = await rag.chunks_vdb.client_storage
    entities_vdb = await rag.entities_vdb.client_storage
    relationships_vdb = await rag.relationships_vdb.client_storage
    if len(chunks_vdb["data"]) != 104:
        fail("CHUNK_VECTOR_CARDINALITY_MISMATCH")
    if len(entities_vdb["data"]) != 366:
        fail("ENTITY_VECTOR_CARDINALITY_MISMATCH")
    if len(relationships_vdb["data"]) != 728:
        fail("RELATION_VECTOR_CARDINALITY_MISMATCH")

    graphml_path = WORKSPACE / "graph_chunk_entity_relation.graphml"
    if not graphml_path.is_file():
        fail("GRAPH_WORKSPACE_ARTIFACT_MISSING")
    persisted_graph = nx.read_graphml(graphml_path)
    if (
        not persisted_graph.is_directed()
        or persisted_graph.number_of_nodes() != 366
        or persisted_graph.number_of_edges() != 728
    ):
        fail("PERSISTED_GRAPH_IDENTITY_MISMATCH")

    if llm_calls != 0:
        fail("MODEL_GENERATION_CALL_DETECTED")

    await rag.finalize_storages()
    finalize_share_data()

    # Re-check all source bytes after insertion to prove the canonical package was
    # read-only throughout this execution.
    _, final_hashes = verify_frozen_inputs_post_run()
    if final_hashes != baseline_hashes:
        fail("SOURCE_KB_MUTATED")

    workspace_files = sorted(
        str(path.relative_to(PROJECT_ROOT))
        for path in WORKSPACE.rglob("*")
        if path.is_file()
    )
    result = {
        "adapter_status": "PASS",
        "canonical_kb_hash_match": "10/10",
        "source_kb_mutated": "NO",
        "embedding_smoke_check": "PASS",
        "embedding_calls": embedding_calls,
        "model_generation_calls": llm_calls,
        "inserted_retrieval_units": 104,
        "formal_claim_id_preserved": "104/104",
        "internal_to_formal_roundtrip": "104/104",
        "formal_to_sidecar_resolution": "104/104",
        "direct_result_resolution": "104/104",
        "method_boundary_resolution": "104/104",
        "claim_split_count": 0,
        "claim_merge_count": 0,
        "graph_nodes": 366,
        "graph_edges": 728,
        "graph_identity_match": "PASS",
        "workspace_files": workspace_files,
    }
    print("RESULT_JSON=" + canonical_json(result))


def verify_frozen_inputs_post_run() -> tuple[dict[str, Any], dict[str, str]]:
    """Post-run variant that permits the now-created workspace."""
    if sha256_file(FREEZE_MANIFEST) != EXPECTED_FREEZE_SHA256:
        fail("POST_RUN_FREEZE_MANIFEST_SHA256_MISMATCH")
    manifest = json.loads(FREEZE_MANIFEST.read_text(encoding="utf-8"))
    expected = {
        row["file_name"]: row["sha256"] for row in manifest["package_files"]
    }
    observed = {
        file_name: sha256_file(CANONICAL_GENERATION / file_name)
        for file_name in expected
    }
    if observed != expected:
        fail("POST_RUN_CANONICAL_FILE_SHA256_MISMATCH")
    return manifest, observed


if __name__ == "__main__":
    asyncio.run(main())
