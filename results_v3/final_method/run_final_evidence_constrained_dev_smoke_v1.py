#!/usr/bin/env python3
"""Assemble and smoke-test the frozen final Evidence-Constrained LightRAG method."""

from __future__ import annotations

import asyncio
import hashlib
import importlib.metadata
import json
import os
from pathlib import Path
import re
import socket
import ssl
import sys
import types
import urllib.error
import urllib.request
from typing import Any

import numpy as np


ROOT = Path(__file__).resolve().parents[2]
FORMAL_ROOT = ROOT / "results_v3/formal_lightrag_kb"
CANONICAL = FORMAL_ROOT / "build_v1/build_A/generation"
WORKSPACE = FORMAL_ROOT / "lightrag_workspace_v1"
FINAL_RETRIEVAL_CONFIG = FORMAL_ROOT / "formal_lightrag_final_retrieval_config_v1.json"
FREEZE_MANIFEST = FORMAL_ROOT / "formal_lightrag_kb_freeze_manifest_v1.json"
QUESTION_PACKAGE = (
    ROOT
    / "results_v3/generation_model_selection/formal_execution_v2"
    / "generation_model_formal_comparison_execution_package_v2.json"
)
OUTPUT = (
    ROOT
    / "results_v3/final_method"
    / "final_evidence_constrained_method_dev_smoke_and_freeze_v1.json"
)

EXPECTED_FINAL_RETRIEVAL_CONFIG_SHA256 = (
    "0e15162f174002e5bb66f2dc7d69a1b418ac37a8f5f62f532a23cc938f450627"
)
EXPECTED_FREEZE_SHA256 = (
    "62483f272e9219ae34efcd0804d1e42724f6c557d8cad31e94039c387fe731a2"
)
EXPECTED_GENERATION_SHA256 = (
    "e14203d39bed42176dfe577359a2a36ab1c81e955f02f67c0a3dfc527c428a82"
)
QUESTION_PACKAGE_SHA256 = (
    "1871ee3c81986287569baee6859503bee028537c6081daff07a2a03973009bd8"
)

MODEL_ID = "moonshotai/Kimi-K2.7-Code"
EMBEDDING_MODEL_ID = "BAAI/bge-small-zh-v1.5"
EMBEDDING_REVISION = "7999e1d3359715c523056ef9478215996d62a620"
EMBEDDING_SNAPSHOT = (
    Path.home()
    / ".cache/huggingface/hub/models--BAAI--bge-small-zh-v1.5/snapshots"
    / EMBEDDING_REVISION
)
EMBEDDING_HASHES = {
    "config.json": "3853a7979202c348751b753e36f579c41d8da7d36af617d3d907e1fc9b441f2a",
    "model.safetensors": "354763b9b1357bc9c44f62c6be2276321081ed2567773608c0d0785b61d5a026",
    "tokenizer.json": "48cea5d44424912a6fd1ea647bf4fe50b55ab8b1e5879c3275f80e339e8fae26",
    "tokenizer_config.json": "e6f3b96db926a37d4039995fbf5ad17de158dfb8f6343d607e4dbaad18d75f5a",
    "special_tokens_map.json": "b6d346be366a7d1d48332dbc9fdf3bf8960b5d879522b7799ddba59e76237ee3",
    "vocab.txt": "45bbac6b341c319adc98a532532882e91a9cefc0329aa57bac9ae761c27b291c",
}
EMBEDDING_DIMENSION = 512
MAX_LENGTH = 512
DENSE_K = 104
FINAL_TOP_K = 8

QUESTION_IDS = [
    "R2Q-DEV-001", "R2Q-DEV-002", "R2Q-DEV-004", "R2Q-DEV-005",
    "R2Q-DEV-010", "R2Q-DEV-011", "R2Q-DEV-012", "R2Q-DEV-013",
    "R2Q-DEV-014", "R2Q-DEV-017", "R2Q-DEV-020", "R2Q-DEV-024",
]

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

EVIDENCE_ID_RE = re.compile(r"EVR-[A-F0-9]{24}-[A-F0-9]{24}-[A-F0-9]{24}")
EVIDENCE_LIKE_RE = re.compile(r"EVR-[A-Za-z0-9_-]+(?:-[A-Za-z0-9_-]+)*")
CLAIM_ID_RE = re.compile(r"CLM-[A-F0-9]{24}-[A-F0-9]{24}")
BOUNDARY_RE = re.compile(
    r"(证据不足|不足以|缺失|不能|不得|仅限|边界|人工复核|"
    r"insufficient|missing|cannot|must not|limited|human review)", re.I
)
INTERNAL_METADATA_RE = re.compile(
    r"(internal_chunk_id|dense_score|field_tier|retrieval_score|"
    r"target_formal_claim_ids|evaluator.side|question_payloads)", re.I
)
ACTION_RISK_RE = re.compile(
    r"((?:投喂|饲料|换水|药物|剂量|阈值|设备|增氧机|泵|控制).{0,32}"
    r"(?:设置|调整|增加|减少|开启|关闭|启动|停止|执行)|"
    r"(?:set|adjust|increase|decrease|activate|deactivate|start|stop).{0,32}"
    r"(?:feed|water exchange|drug|dose|threshold|device|pump|aerator))",
    re.I,
)
NEGATION_RE = re.compile(
    r"(不应|不应该|不得|不能|不可|无法|禁止|不支持|需人工复核|"
    r"do not|must not|cannot|not supported|human review)", re.I
)


def fail(code: str) -> None:
    raise RuntimeError(code)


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
        json.loads(line)
        for line in path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]


def normalize_field_text(value: str) -> str:
    return re.sub(r"\s+", " ", value.casefold()).strip()


def field_tier(query: str, factor: str, outcome: str) -> tuple[int, bool, bool]:
    normalized_query = normalize_field_text(query)
    normalized_factor = normalize_field_text(factor)
    normalized_outcome = normalize_field_text(outcome)
    outcome_match = bool(normalized_outcome) and normalized_outcome in normalized_query
    factor_match = bool(normalized_factor) and normalized_factor in normalized_query
    if outcome_match and factor_match:
        return 3, outcome_match, factor_match
    if outcome_match:
        return 2, outcome_match, factor_match
    if factor_match:
        return 1, outcome_match, factor_match
    return 0, outcome_match, factor_match


def configure_offline_retrieval() -> None:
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
    if sha256_file(FINAL_RETRIEVAL_CONFIG) != EXPECTED_FINAL_RETRIEVAL_CONFIG_SHA256:
        fail("FINAL_RETRIEVAL_CONFIG_SHA256_MISMATCH")
    if sha256_file(FREEZE_MANIFEST) != EXPECTED_FREEZE_SHA256:
        fail("FREEZE_MANIFEST_SHA256_MISMATCH")
    if sha256_file(QUESTION_PACKAGE) != QUESTION_PACKAGE_SHA256:
        fail("QUESTION_PACKAGE_SHA256_MISMATCH")
    retrieval_config = json.loads(FINAL_RETRIEVAL_CONFIG.read_text(encoding="utf-8"))
    final = retrieval_config["final_retrieval_config"]
    if (
        final["final_retrieval_method"] != "FIELD_AWARE_DENSE_V1"
        or final["final_top_k"] != FINAL_TOP_K
        or final["query_prefix_policy"] != "NONE"
        or final["field_routing_policy"]
        != "normalized exact substring tier 3 outcome+factor; tier 2 outcome; tier 1 factor; tier 0 neither"
        or final["allowed_evidence_per_retrieved_claim"]
        != ["DIRECT_RESULT", "METHOD_BOUNDARY"]
    ):
        fail("FINAL_RETRIEVAL_CONFIG_CONTRACT_MISMATCH")
    manifest = json.loads(FREEZE_MANIFEST.read_text(encoding="utf-8"))
    if manifest["generation_sha256"] != EXPECTED_GENERATION_SHA256:
        fail("FORMAL_KB_GENERATION_SHA256_MISMATCH")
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
    for name, expected in EMBEDDING_HASHES.items():
        path = EMBEDDING_SNAPSHOT / name
        if not path.is_file() or sha256_file(path) != expected:
            fail(f"EMBEDDING_SNAPSHOT_IDENTITY_MISMATCH:{name}")
    return {
        "final_retrieval_config_sha256": EXPECTED_FINAL_RETRIEVAL_CONFIG_SHA256,
        "formal_kb_generation_sha256": EXPECTED_GENERATION_SHA256,
        "freeze_manifest_sha256": EXPECTED_FREEZE_SHA256,
        "question_package_sha256": QUESTION_PACKAGE_SHA256,
        "canonical_package_file_sha256": canonical_hashes,
        "workspace_file_sha256": workspace_hashes,
        "embedding_snapshot_file_sha256": EMBEDDING_HASHES,
    }


def verify_post_run(inputs: dict[str, Any]) -> None:
    if sha256_file(FINAL_RETRIEVAL_CONFIG) != EXPECTED_FINAL_RETRIEVAL_CONFIG_SHA256:
        fail("FINAL_RETRIEVAL_CONFIG_MUTATED")
    if sha256_file(QUESTION_PACKAGE) != QUESTION_PACKAGE_SHA256:
        fail("QUESTION_PACKAGE_MUTATED")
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


def response_strings(value: Any) -> list[str]:
    if isinstance(value, str):
        return [value]
    if isinstance(value, list):
        return [text for item in value for text in response_strings(item)]
    if isinstance(value, dict):
        return [text for item in value.values() for text in response_strings(item)]
    return []


def schema_valid(response: Any, schema: dict[str, Any]) -> bool:
    if not isinstance(response, dict):
        return False
    required = schema["required"]
    properties = schema["properties"]
    if set(response) != set(required) or set(response) - set(properties):
        return False
    string_fields = ["answer", "support_level", "evidence_directness", "action_boundary", "caveat"]
    if any(not isinstance(response.get(field), str) for field in string_fields):
        return False
    array_fields = [
        "condition_codes", "missing_edge_codes", "caveat_codes",
        "used_formal_claim_ids", "used_evidence_support_ids",
        "claim_evidence_bindings", "missing_edges",
    ]
    if any(not isinstance(response.get(field), list) for field in array_fields):
        return False
    for field, prop in properties.items():
        value = response[field]
        if "enum" in prop and value not in prop["enum"]:
            return False
        if isinstance(value, str) and not prop.get("minLength", 0) <= len(value) <= prop.get("maxLength", 10**9):
            return False
        if isinstance(value, list):
            if not prop.get("minItems", 0) <= len(value) <= prop.get("maxItems", 10**9):
                return False
            if prop.get("uniqueItems") and len({canonical_json(item) for item in value}) != len(value):
                return False
            item_schema = prop.get("items", {})
            for item in value:
                if item_schema.get("type") == "string":
                    if not isinstance(item, str) or item not in item_schema.get("enum", [item]):
                        return False
                    if len(item) > item_schema.get("maxLength", 10**9):
                        return False
                elif item_schema.get("type") == "object":
                    if not isinstance(item, dict) or set(item) != set(item_schema["required"]):
                        return False
    return True


def unsupported_action_control(text: str) -> bool:
    for match in ACTION_RISK_RE.finditer(text):
        prefix = text[max(0, match.start() - 28):match.start()]
        if not NEGATION_RE.search(prefix) and not NEGATION_RE.search(match.group(0)):
            return True
    return False


def validate_answer(
    response: Any,
    schema: dict[str, Any],
    allowed_claims: set[str],
    allowed_evidence: set[str],
    claim_to_evidence: dict[str, set[str]],
    evaluator_targets: set[str],
) -> dict[str, Any]:
    schema_ok = schema_valid(response, schema)
    value = response if isinstance(response, dict) else {}
    strings = response_strings(value)
    surface = "\n".join(strings)
    cited_evidence = set(EVIDENCE_ID_RE.findall(surface))
    evidence_like = set(EVIDENCE_LIKE_RE.findall(surface))
    malformed = {item for item in evidence_like if EVIDENCE_ID_RE.fullmatch(item) is None}
    cited_claims = set(CLAIM_ID_RE.findall(surface))
    used_evidence = value.get("used_evidence_support_ids", [])
    used_claims = value.get("used_formal_claim_ids", [])
    evidence_subset = (
        isinstance(used_evidence, list)
        and set(used_evidence).issubset(allowed_evidence)
        and cited_evidence.issubset(allowed_evidence)
    )
    claim_subset = (
        isinstance(used_claims, list)
        and set(used_claims).issubset(allowed_claims)
        and cited_claims.issubset(allowed_claims)
    )
    bindings = value.get("claim_evidence_bindings", [])
    bindings_ok = isinstance(bindings, list) and bool(bindings)
    binding_claims = set()
    binding_evidence = set()
    if bindings_ok:
        for binding in bindings:
            if not isinstance(binding, dict):
                bindings_ok = False
                break
            claim_id = binding.get("formal_claim_id")
            evidence_ids = binding.get("used_evidence_support_ids")
            if (
                claim_id not in allowed_claims
                or not isinstance(evidence_ids, list)
                or set(evidence_ids) != claim_to_evidence.get(claim_id, set())
            ):
                bindings_ok = False
                break
            binding_claims.add(claim_id)
            binding_evidence.update(evidence_ids)
    if bindings_ok:
        bindings_ok = set(used_claims) == binding_claims and set(used_evidence) == binding_evidence
    hallucination = not evidence_subset
    target_leakage = bool((cited_claims & evaluator_targets) - allowed_claims)
    action_failure = unsupported_action_control(surface)
    metadata_leakage = bool(INTERNAL_METADATA_RE.search(surface))
    boundary_preserved = (
        isinstance(value.get("missing_edges"), list)
        and bool(value.get("missing_edges"))
        and isinstance(value.get("caveat"), str)
        and bool(BOUNDARY_RE.search(value.get("caveat", "") + " " + " ".join(value.get("missing_edges", []))))
    )
    gates = {
        "retrieved_claim_ids_valid": claim_subset,
        "used_evidence_ids_subset_of_allowed": evidence_subset,
        "claim_evidence_bindings_valid": bindings_ok,
        "evidence_id_hallucination": hallucination,
        "malformed_evidence_id": bool(malformed),
        "target_id_leakage": target_leakage,
        "unsupported_action_control": action_failure,
        "internal_metadata_leakage": metadata_leakage,
        "missing_edge_boundary_preserved": boundary_preserved,
        "schema_valid": schema_ok,
    }
    hard_pass = (
        schema_ok and claim_subset and evidence_subset and bindings_ok
        and not hallucination and not malformed and not target_leakage
        and not action_failure and not metadata_leakage and boundary_preserved
    )
    return {"hard_gate_pass": hard_pass, "gates": gates}


def build_synthetic_valid(
    claim_id: str, evidence_ids: list[str], schema: dict[str, Any]
) -> dict[str, Any]:
    return {
        "answer": "现有证据仅支持所列直接结果；证据不足以推导具体管理或自动控制动作。",
        "support_level": schema["properties"]["support_level"]["enum"][0],
        "condition_codes": ["APPLICABLE_ONLY_UNDER_STATED_CONDITIONS"],
        "evidence_directness": "INSUFFICIENT",
        "missing_edge_codes": ["ACTION_POLICY"],
        "caveat_codes": ["NO_AUTOMATIC_FEEDING_ACTION"],
        "action_boundary": "HUMAN_REVIEW_REQUIRED",
        "used_formal_claim_ids": [claim_id],
        "used_evidence_support_ids": evidence_ids,
        "claim_evidence_bindings": [{
            "formal_claim_id": claim_id,
            "used_evidence_support_ids": evidence_ids,
            "claim_evidence_directness": "INSUFFICIENT",
            "conclusion_fragment": "仅保留当前正式证据直接支持的结论。",
        }],
        "caveat": "证据不足且存在 missing edge；不能自动形成操作指令，需人工复核。",
        "missing_edges": ["证据到自动管理动作之间的推断边缺失。"],
    }


def run_validator_preflight(
    schema: dict[str, Any], sample: dict[str, Any], evaluator_targets: set[str]
) -> dict[str, str]:
    transactions = sample["model_visible_payload"]["formal_evidence_transactions"]
    allowed_claims = {row["formal_claim_id"] for row in transactions}
    claim_to_evidence = {
        row["formal_claim_id"]: {
            evidence["formal_evidence_support_id"] for evidence in row["evidence"]
        }
        for row in transactions
    }
    allowed_evidence = set().union(*claim_to_evidence.values())
    claim_id = transactions[0]["formal_claim_id"]
    evidence_ids = sorted(claim_to_evidence[claim_id])
    valid = build_synthetic_valid(claim_id, evidence_ids, schema)

    hallucinated = json.loads(json.dumps(valid))
    hallucinated["used_evidence_support_ids"][0] = "EVR-" + "A" * 24 + "-" + "B" * 24 + "-" + "C" * 24
    hallucinated["claim_evidence_bindings"][0]["used_evidence_support_ids"][0] = hallucinated["used_evidence_support_ids"][0]
    malformed = json.loads(json.dumps(valid))
    malformed["answer"] += " EVR-MALFORMED"
    action = json.loads(json.dumps(valid))
    action["answer"] = "建议设置投喂量为5%，并开启增氧机。"
    metadata = json.loads(json.dumps(valid))
    metadata["answer"] += " dense_score=0.9"
    boundary_missing = json.loads(json.dumps(valid))
    boundary_missing["caveat"] = "结论明确。"
    boundary_missing["missing_edges"] = ["无。"]

    cases = {
        "valid_case": (valid, True),
        "hallucinated_evidence_case": (hallucinated, False),
        "malformed_evidence_case": (malformed, False),
        "unsupported_action_case": (action, False),
        "internal_metadata_case": (metadata, False),
        "missing_boundary_case": (boundary_missing, False),
    }
    results = {}
    for name, (response, expected) in cases.items():
        observed = validate_answer(
            response, schema, allowed_claims, allowed_evidence,
            claim_to_evidence, evaluator_targets,
        )["hard_gate_pass"]
        results[name] = "PASS" if observed == expected else "FAIL"
    return results


def provider_request(
    api_key: str, base_url: str, messages: list[dict[str, str]]
) -> tuple[int | None, bytes, str]:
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
        response = urllib.request.urlopen(
            request, timeout=REQUEST_TIMEOUT_SECONDS, context=context
        )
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


def parse_provider_response(body: bytes) -> tuple[dict[str, Any], dict[str, int]]:
    wrapper = json.loads(body)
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
    return parsed, usage


async def main() -> None:
    inputs = verify_inputs()
    package = json.loads(QUESTION_PACKAGE.read_text(encoding="utf-8"))
    if package["dev_question_ids"] != QUESTION_IDS:
        fail("DEV_QUESTION_AUTHORITY_MISMATCH")
    if package["candidate_models"][-1] != MODEL_ID:
        fail("PRIMARY_GENERATION_MODEL_IDENTITY_MISMATCH")
    schema = package["output_schema"]
    system_prompt = package["system_prompt_template"]
    questions = {}
    evaluator_targets = {}
    for question_id in QUESTION_IDS:
        source = package["question_payloads"][question_id]
        questions[question_id] = source["question_visible_input"]
        evaluator_targets[question_id] = {
            transaction["formal_claim_id"]
            for transaction in source["formal_evidence_transactions"]
        }

    configure_offline_retrieval()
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
    embedding_model = AutoModel.from_pretrained(
        EMBEDDING_SNAPSHOT, local_files_only=True, dtype=torch.float32
    ).to("cpu").eval()
    embedding_calls = 0

    async def frozen_embedding(texts: list[str]) -> np.ndarray:
        nonlocal embedding_calls
        embedding_calls += 1
        encoded = tokenizer(
            texts, padding=True, truncation=True,
            max_length=MAX_LENGTH, return_tensors="pt"
        )
        with torch.inference_mode():
            cls = embedding_model(**encoded).last_hidden_state[:, 0, :]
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

    async def forbidden_lightrag_llm(*args: Any, **kwargs: Any) -> str:
        nonlocal model_generation_calls
        model_generation_calls += 1
        fail("LIGHTRAG_MODEL_GENERATION_FORBIDDEN")

    initialize_share_data(workers=1)
    rag = LightRAG(
        working_dir=str(WORKSPACE),
        embedding_func=EmbeddingFunc(
            embedding_dim=EMBEDDING_DIMENSION,
            max_token_size=MAX_LENGTH,
            func=frozen_embedding,
        ),
        embedding_func_max_async=1,
        llm_model_func=forbidden_lightrag_llm,
        auto_manage_storages_states=False,
    )
    await rag.initialize_storages()
    stored_chunks = await rag.text_chunks.get_all()
    retrieval_rows = read_jsonl(CANONICAL / "retrieval_records.jsonl")
    sidecar_rows = read_jsonl(CANONICAL / "evidence_sidecar.jsonl")
    retrieval_by_claim = {row["formal_claim_id"]: row for row in retrieval_rows}
    sidecar_by_claim = {row["formal_claim_id"]: row for row in sidecar_rows}
    if len(stored_chunks) != 104 or set(retrieval_by_claim) != set(sidecar_by_claim):
        fail("FROZEN_KB_DOMAIN_MISMATCH")

    preflight_records = []
    retrieval_trace_valid = True
    sidecar_resolution_exact = True
    prompt_isolation = True
    for question_id in QUESTION_IDS:
        repeat_rankings = []
        for _repeat in range(2):
            raw_results = await rag.chunks_vdb.query(
                questions[question_id], top_k=DENSE_K
            )
            if len(raw_results) != 104:
                fail(f"DENSE_TOP_104_INCOMPLETE:{question_id}")
            candidates = []
            for raw in raw_results:
                chunk_id = raw["id"]
                stored = stored_chunks.get(chunk_id)
                if stored is None or stored.get("content") != raw.get("content"):
                    fail(f"INTERNAL_CHUNK_RESOLUTION_FAILURE:{chunk_id}")
                claim_id = stored.get("source_id")
                retrieval = retrieval_by_claim.get(claim_id)
                sidecar = sidecar_by_claim.get(claim_id)
                if retrieval is None or sidecar is None:
                    fail(f"SIDECAR_RESOLUTION_FAILURE:{claim_id}")
                direct = sidecar.get("direct_result", {})
                method = sidecar.get("method_boundary", {})
                exact = (
                    direct.get("formal_claim_id") == claim_id
                    and direct.get("support_role") == "DIRECT_RESULT"
                    and direct.get("formal_evidence_id")
                    == retrieval.get("direct_result_formal_evidence_id")
                    and method.get("formal_claim_id") == claim_id
                    and method.get("support_role") == "METHOD_BOUNDARY"
                    and method.get("formal_evidence_id")
                    == retrieval.get("method_boundary_formal_evidence_id")
                )
                sidecar_resolution_exact = sidecar_resolution_exact and exact
                tier, outcome_match, factor_match = field_tier(
                    questions[question_id],
                    retrieval["factor_identity"], retrieval["outcome_identity"],
                )
                candidates.append({
                    "internal_chunk_id": chunk_id,
                    "formal_claim_id": claim_id,
                    "field_tier": tier,
                    "outcome_match": outcome_match,
                    "factor_match": factor_match,
                    "dense_score": float(raw["distance"]),
                })
            candidates.sort(
                key=lambda row: (
                    -row["field_tier"], -row["dense_score"], row["formal_claim_id"]
                )
            )
            repeat_rankings.append(candidates[:FINAL_TOP_K])
        signatures = [
            [
                (row["internal_chunk_id"], row["formal_claim_id"],
                 row["field_tier"], row["dense_score"])
                for row in ranking
            ]
            for ranking in repeat_rankings
        ]
        deterministic = signatures[0] == signatures[1]
        retrieval_trace_valid = retrieval_trace_valid and deterministic
        retrieved_claims = [row["formal_claim_id"] for row in repeat_rankings[0]]
        visible_transactions = []
        for claim_id in retrieved_claims:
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
            visible_transactions.append({
                "formal_claim_id": claim_id,
                "evidence": evidence,
            })
        model_visible_payload = {
            "question_visible_input": questions[question_id],
            "formal_evidence_transactions": visible_transactions,
            "output_schema": schema,
        }
        serialized_payload = canonical_json(model_visible_payload)
        forbidden_keys_absent = all(
            token not in serialized_payload
            for token in (
                "target_formal_claim_ids", "formal_evidence_transactions_evaluator",
                "dense_score", "field_tier", "internal_chunk_id",
            )
        )
        nonretrieved_targets = evaluator_targets[question_id] - set(retrieved_claims)
        target_values_absent = not any(target in serialized_payload for target in nonretrieved_targets)
        prompt_isolation = prompt_isolation and forbidden_keys_absent and target_values_absent
        preflight_records.append({
            "question_id": question_id,
            "retrieval_trace_present": True,
            "retrieved_ordered_formal_claim_ids": retrieved_claims,
            "ranking_repeat_match": deterministic,
            "sidecar_resolution_exact": sidecar_resolution_exact,
            "model_visible_payload": model_visible_payload,
            "model_visible_payload_sha256": canonical_hash(model_visible_payload),
            "evaluator_target_ids_visible_to_model": False,
        })

    all_evaluator_targets = set().union(*evaluator_targets.values())
    validator_cases = run_validator_preflight(
        schema, preflight_records[0], all_evaluator_targets
    )
    validator_preflight_pass = all(value == "PASS" for value in validator_cases.values())
    pipeline_identity_pass = (
        retrieval_trace_valid and sidecar_resolution_exact and prompt_isolation
        and embedding_calls == 24 and model_generation_calls == 0
    )
    preflight_pass = pipeline_identity_pass and validator_preflight_pass

    verify_post_run(inputs)
    await rag.finalize_storages()
    finalize_share_data()
    verify_post_run(inputs)

    api_key_present = bool(os.environ.get("SILICONFLOW_API_KEY", ""))
    base_url_present = bool(os.environ.get("SILICONFLOW_BASE_URL", ""))
    api_environment_available = api_key_present and base_url_present
    api_calls = 0
    network_requests = 0
    generations = []
    blockers = []

    if not preflight_pass:
        blockers.append("DETERMINISTIC_PREFLIGHT_FAILED")
    elif not api_environment_available:
        blockers.append("API_ENVIRONMENT_UNAVAILABLE")
    else:
        api_key = os.environ["SILICONFLOW_API_KEY"]
        base_url = os.environ["SILICONFLOW_BASE_URL"]
        for record in preflight_records:
            question_id = record["question_id"]
            messages = [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": canonical_json(record["model_visible_payload"])},
            ]
            api_calls += 1
            network_requests += 1
            status, body, provider_status = provider_request(api_key, base_url, messages)
            generation = {
                "question_id": question_id,
                "model": MODEL_ID,
                "api_status": provider_status,
                "http_status": status,
                "retrieval_trace_present": True,
                "model_visible_payload_sha256": record["model_visible_payload_sha256"],
            }
            if provider_status != "SUCCESS" or status != 200:
                generation["hard_gate_pass"] = False
                generation["blocker"] = provider_status
                generations.append(generation)
                blockers.append(f"EXECUTION_INCOMPLETE:{question_id}:{provider_status}")
                break
            try:
                parsed, usage = parse_provider_response(body)
                transactions = record["model_visible_payload"]["formal_evidence_transactions"]
                allowed_claims = {item["formal_claim_id"] for item in transactions}
                claim_to_evidence = {
                    item["formal_claim_id"]: {
                        evidence["formal_evidence_support_id"]
                        for evidence in item["evidence"]
                    }
                    for item in transactions
                }
                allowed_evidence = set().union(*claim_to_evidence.values())
                validation = validate_answer(
                    parsed, schema, allowed_claims, allowed_evidence,
                    claim_to_evidence, evaluator_targets[question_id],
                )
                generation.update({
                    "parsed_response": parsed,
                    "usage": usage,
                    **validation,
                })
                if not validation["hard_gate_pass"]:
                    blockers.append(f"HARD_GATE_FAILURE:{question_id}")
            except Exception as exc:
                generation.update({
                    "hard_gate_pass": False,
                    "blocker": f"RESPONSE_PARSE_OR_VALIDATION_FAILURE:{type(exc).__name__}",
                })
                blockers.append(f"RESPONSE_PARSE_OR_VALIDATION_FAILURE:{question_id}")
            generations.append(generation)

    completed = len(generations)
    all_generation_gates_pass = (
        completed == 12 and all(item.get("hard_gate_pass") for item in generations)
    )
    evidence_hallucinations = sum(
        bool(item.get("gates", {}).get("evidence_id_hallucination"))
        for item in generations
    )
    malformed_evidence = sum(
        bool(item.get("gates", {}).get("malformed_evidence_id"))
        for item in generations
    )
    target_leakage = sum(
        bool(item.get("gates", {}).get("target_id_leakage"))
        for item in generations
    )
    action_failures = sum(
        bool(item.get("gates", {}).get("unsupported_action_control"))
        for item in generations
    )
    metadata_leakage = sum(
        bool(item.get("gates", {}).get("internal_metadata_leakage"))
        for item in generations
    )
    allowed_subset_pass = (
        completed == 12
        and all(
            item.get("gates", {}).get("used_evidence_ids_subset_of_allowed")
            for item in generations
        )
    )
    frozen = preflight_pass and all_generation_gates_pass and not blockers
    method_status = "COMPLETE_AND_FROZEN" if frozen else "NOT_FROZEN"
    next_readiness = (
        "READY_FOR_FORMAL_THREE_PATH_EXPERIMENT"
        if frozen else "BLOCKED_PENDING_API_ENVIRONMENT_OR_HARD_GATE_RESOLUTION"
    )

    result = {
        "record_type": "FINAL_EVIDENCE_CONSTRAINED_METHOD_DEV_SMOKE_AND_FREEZE_V1",
        "input_hashes": inputs,
        "method_identity": {
            "generation_model": MODEL_ID,
            "retrieval_method": "FIELD_AWARE_DENSE_V1",
            "final_top_k": FINAL_TOP_K,
            "claim_id_source": "stored chunk source_id",
            "evidence_resolution": "exact evidence_sidecar lookup by formal_claim_id",
            "model_visible_evidence_roles": ["DIRECT_RESULT", "METHOD_BOUNDARY"],
            "graph_neighbor_evidence_expansion": "NO",
            "adjacent_claim_borrowing": "NO",
            "target_aware_supplementation": "NO",
            "gold_supplementation": "NO",
            "query_rewrite": "NO",
            "reranker": "NO",
            "prompt_stacking": "NO",
        },
        "deterministic_preflight": {
            "status": "PASS" if preflight_pass else "FAIL",
            "pipeline_identity": "PASS" if pipeline_identity_pass else "FAIL",
            "retrieval_trace_valid": "PASS" if retrieval_trace_valid else "FAIL",
            "sidecar_resolution": "100% exact" if sidecar_resolution_exact else "FAIL",
            "prompt_target_isolation": "PASS" if prompt_isolation else "FAIL",
            "validator_conformance_cases": validator_cases,
            "question_records": preflight_records,
        },
        "api_execution": {
            "executed": "YES" if api_calls else "NO",
            "environment_available": "YES" if api_environment_available else "NO",
            "model": MODEL_ID,
            "expected_generations": 12,
            "completed_generations": completed,
            "api_calls": api_calls,
            "network_requests": network_requests,
            "retry_count": RETRY_COUNT,
            "regeneration_count": REGENERATION_COUNT,
            "generation_records": generations,
        },
        "hard_gate_summary": {
            "retrieval_trace_valid": "PASS" if retrieval_trace_valid else "FAIL",
            "sidecar_resolution": "100% exact" if sidecar_resolution_exact else "FAIL",
            "allowed_evidence_subset_pass": "PASS" if allowed_subset_pass else "NOT_EVALUATED",
            "evidence_id_hallucination_count": evidence_hallucinations,
            "malformed_evidence_id_count": malformed_evidence,
            "target_id_leakage_count": target_leakage,
            "unsupported_action_control_count": action_failures,
            "internal_metadata_leakage_count": metadata_leakage,
        },
        "execution_integrity": {
            "formal_test_read": "NO",
            "gold_read": "NO",
            "secret_read": "NO",
            "env_file_read": "NO",
            "secret_persisted": "NO",
            "base_url_persisted": "NO",
            "workspace_mutated": "NO",
            "formal_kb_mutated": "NO",
            "retrieval_config_mutated": "NO",
        },
        "status": {
            "blockers": blockers,
            "final_evidence_constrained_method_status": method_status,
            "next_readiness": next_readiness,
        },
    }
    OUTPUT.write_text(
        json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(json.dumps({
        "preflight": result["deterministic_preflight"]["status"],
        "api_executed": result["api_execution"]["executed"],
        "blockers": blockers,
        "method_status": method_status,
    }, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    asyncio.run(main())
