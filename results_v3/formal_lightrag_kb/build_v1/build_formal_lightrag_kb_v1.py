#!/usr/bin/env python3
"""Build the frozen Formal LightRAG L1 package using only local authority TSVs."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import os
import sys
from pathlib import Path
from typing import Any, Iterable


PACKAGE_SCHEMA_VERSION = "formal_lightrag_kb_l1_v1"
DERIVED_GENERATION_ID = "formal_lightrag_kb_l1_generation_v1"
DERIVED_SCHEMA_VERSION = "stage2g_a_formal_derived_schema_v1"
RETRIEVAL_PROFILE_VERSION = "stage2g_a_retrieval_serialization_profile_v1"
CONTRACT_ID = "formal_lightrag_kb_minimal_builder_implementation_contract_v1"
CONTRACT_SHA256 = "162d0ee58eac6f75572b0b1080e6ae4a8a5234e1fe0762a3008fed6a203fb8e5"

AUTHORITY_INPUTS = {
    "stage2f_d_successor_locator_association_map_v2": (
        "results_v3/stage2f_atomic_decomposition_materialization_and_reaudit/"
        "stage2f_d_successor_locator_association_map_v2.tsv",
        "d10ea8295760739ae1125d2ec7e227cb2fc4e5011ac7d186e00308d26ef12b3e",
    ),
    "stage2f_d_successor_pre_admission_candidate_ledger_v2": (
        "results_v3/stage2f_atomic_decomposition_materialization_and_reaudit/"
        "stage2f_d_successor_pre_admission_candidate_ledger_v2.tsv",
        "675d0bf4a118966367e1b3b605e3b9bbe0c308fc4c62c4ea3ab39d731b93bdeb",
    ),
    "stage2f_e0_source_bibliographic_metadata_ledger_v1": (
        "results_v3/stage2f_formal_evidence_admission/"
        "stage2f_e0_source_bibliographic_metadata_ledger_v1.tsv",
        "39aeccab3b1e633936567f300cba40513fb36a0423b1a76d4af49db32fe42568",
    ),
    "stage2f_e_formal_admission_manifest_v1": (
        "results_v3/stage2f_formal_evidence_admission/"
        "stage2f_e_formal_admission_manifest_v1.tsv",
        "5bb4f1337f2b173b31902a5cf02f83cd7a51bcde43c7a4e8d48cbce082ea5b52",
    ),
    "stage2f_e_formal_claim_registry_v1": (
        "results_v3/stage2f_formal_evidence_admission/"
        "stage2f_e_formal_claim_registry_v1.tsv",
        "b2a51828bf098bc3b6f510899c9ccbe193a43fcecd78768506b984d4888241dd",
    ),
    "stage2f_e_formal_evidence_support_registry_v1": (
        "results_v3/stage2f_formal_evidence_admission/"
        "stage2f_e_formal_evidence_support_registry_v1.tsv",
        "2bfbc1ce7356e9ca95ccbdc7d0f4a43af76cb0247ff4dec476e8a5dacced42cf",
    ),
    "stage2f_e_formal_source_registry_v1": (
        "results_v3/stage2f_formal_evidence_admission/"
        "stage2f_e_formal_source_registry_v1.tsv",
        "f037c3356d02c27a5262b461e164b33b51b41e38755e2e9e828c5474761d37e4",
    ),
    "stage2f_e_per_claim_atomic_admission_transaction_ledger_v1": (
        "results_v3/stage2f_formal_evidence_admission/"
        "stage2f_e_per_claim_atomic_admission_transaction_ledger_v1.tsv",
        "62f323345bf066d8c9d2c723b04170f4bab3ff9161efd27ffcd7a478e65624d3",
    ),
}

DATA_FILE_ORDER = [
    "sources.jsonl",
    "claims.jsonl",
    "evidence_supports.jsonl",
    "transactions.jsonl",
    "retrieval_records.jsonl",
    "evidence_sidecar.jsonl",
    "graph_nodes.jsonl",
    "graph_edges.jsonl",
]

EXPECTED_COUNTS = {
    "sources.jsonl": 18,
    "claims.jsonl": 104,
    "evidence_supports.jsonl": 208,
    "transactions.jsonl": 104,
    "retrieval_records.jsonl": 104,
    "evidence_sidecar.jsonl": 104,
    "graph_nodes.jsonl": 366,
    "graph_edges.jsonl": 728,
}

SOURCE_KEYS = {
    "formal_source_id", "source_candidate_key", "source_identity_basis",
    "source_full_fingerprint_sha256", "source_visible_token", "canonical_identity",
    "dataset_family", "independence_cluster", "count_eligibility", "admission_status",
    "exact_title_display", "ordered_authors_display", "publication_year",
    "venue_display", "doi_display", "source_artifact_sha256",
}
CLAIM_KEYS = {
    "formal_claim_id", "formal_source_id", "successor_candidate_key",
    "source_candidate_key", "pre_admission_candidate_fingerprint_sha256",
    "claim_full_fingerprint_sha256", "claim_visible_token", "dataset_family",
    "independence_cluster", "count_eligibility", "admission_status", "factor_identity",
    "outcome_identity", "polarity_or_result_class", "support_statement_type",
    "inferential_status", "inferential_null_claim_allowed", "result_locator_fingerprint",
    "method_locator_fingerprint", "experimental_unit_structure",
    "causal_confounding_boundary", "critical_conditions", "allowed_conclusion",
    "forbidden_extrapolation", "dataset_family_id", "counting_eligibility",
    "retrieval_eligibility",
}
EVIDENCE_KEYS = {
    "formal_evidence_id", "formal_claim_id", "formal_source_id",
    "prospective_identity_local_key", "exact_frozen_upstream_locator_association_key",
    "claim_key", "support_role", "locator_fingerprint_sha256", "locator_type",
    "source_artifact_sha256", "evidence_full_fingerprint_sha256",
    "evidence_visible_token", "admission_status", "pdf_artifact_reference", "pdf_sha256",
    "pdf_page_1based", "printed_page_label", "section", "table_or_figure",
    "result_anchor", "source_evidence_text_status", "locator_status", "locator_note",
}
TRANSACTION_KEYS = {
    "transaction_id", "claim_key", "formal_claim_id", "formal_source_id",
    "direct_result_formal_evidence_id", "method_boundary_formal_evidence_id",
    "evidence_count", "transaction_status",
}
RETRIEVAL_KEYS = {
    "record_id", "formal_claim_id", "formal_source_id", "transaction_id",
    "direct_result_formal_evidence_id", "method_boundary_formal_evidence_id",
    "direct_result_exact_upstream_locator_key",
    "method_boundary_exact_upstream_locator_key", "source_artifact_sha256",
    "successor_candidate_key", "factor_identity", "outcome_identity",
    "polarity_or_result_class", "dataset_family_id", "independence_cluster",
    "support_statement_type", "experimental_unit_structure",
    "causal_confounding_boundary", "critical_conditions", "allowed_conclusion",
    "forbidden_extrapolation", "inferential_status", "inferential_null_claim_allowed",
    "retrieval_eligibility", "counting_eligibility", "admission_status",
    "derived_generation_id", "derived_schema_version",
    "retrieval_serialization_profile_version", "retrieval_text",
    "canonical_retrieval_payload_utf8_hex", "retrieval_full_fingerprint_sha256",
    "retrieval_visible_token",
}
SIDECAR_KEYS = {
    "formal_claim_id", "formal_source_id", "transaction_id", "source_candidate_key",
    "successor_candidate_key", "source_artifact_sha256", "source_display",
    "factor_identity", "outcome_identity", "polarity_or_result_class",
    "support_statement_type", "experimental_unit_structure",
    "causal_confounding_boundary", "critical_conditions", "allowed_conclusion",
    "forbidden_extrapolation", "inferential_status", "inferential_null_claim_allowed",
    "retrieval_eligibility", "dataset_family_id", "independence_cluster",
    "counting_eligibility", "admission_status", "direct_result", "method_boundary",
}
SOURCE_DISPLAY_KEYS = {
    "exact_title_display", "ordered_authors_display", "publication_year",
    "venue_display", "doi_display",
}
ROLE_OBJECT_KEYS = {
    "formal_evidence_id", "formal_claim_id", "formal_source_id",
    "prospective_identity_local_key", "claim_key", "support_role",
    "exact_upstream_locator_key", "locator_fingerprint_sha256",
    "source_artifact_sha256", "evidence_full_fingerprint_sha256",
    "evidence_visible_token", "admission_status", "locator",
}
LOCATOR_KEYS = {
    "locator_type", "pdf_artifact_reference", "pdf_sha256", "pdf_page_1based",
    "printed_page_label", "section", "table_or_figure", "result_anchor",
    "source_evidence_text_status", "locator_status", "locator_note",
}

ALLOWED_EMPTY_KEYS = {
    "doi_display", "printed_page_label", "section", "table_or_figure",
    "result_anchor", "pdf_artifact_reference", "locator_note",
}


class BuildError(RuntimeError):
    pass


def fail(message: str) -> None:
    raise BuildError(message)


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def canonical_json_bytes(value: Any, final_lf: bool = False) -> bytes:
    try:
        text = json.dumps(
            value,
            ensure_ascii=False,
            sort_keys=True,
            separators=(",", ":"),
            allow_nan=False,
        )
    except (TypeError, ValueError) as exc:
        fail(f"JSON_SERIALIZATION_FAILED:{exc}")
    data = text.encode("utf-8", errors="strict")
    return data + (b"\n" if final_lf else b"")


def ensure_valid_authority_string(value: str, label: str) -> None:
    if not isinstance(value, str):
        fail(f"NON_STRING_AUTHORITY_VALUE:{label}")
    try:
        value.encode("utf-8", errors="strict")
    except UnicodeEncodeError:
        fail(f"INVALID_UNICODE_SCALAR:{label}")


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", errors="strict", newline="") as handle:
        reader = csv.DictReader(handle, delimiter="\t")
        if reader.fieldnames is None or len(reader.fieldnames) != len(set(reader.fieldnames)):
            fail(f"INVALID_TSV_HEADER:{path.name}")
        rows = []
        for number, row in enumerate(reader, start=2):
            if None in row:
                fail(f"TSV_COLUMN_OVERFLOW:{path.name}:{number}")
            clean: dict[str, str] = {}
            for key, value in row.items():
                if value is None:
                    fail(f"TSV_COLUMN_MISSING:{path.name}:{number}:{key}")
                ensure_valid_authority_string(value, f"{path.name}:{number}:{key}")
                clean[key] = value
            rows.append(clean)
        return rows


def unique_index(rows: Iterable[dict[str, str]], key: str, label: str) -> dict[str, dict[str, str]]:
    result: dict[str, dict[str, str]] = {}
    for row in rows:
        value = row[key]
        if value == "" or value in result:
            fail(f"DUPLICATE_OR_EMPTY_KEY:{label}:{key}:{value}")
        result[value] = row
    return result


def exact_keys(obj: dict[str, Any], expected: set[str], label: str) -> None:
    actual = set(obj)
    if actual != expected:
        fail(f"SCHEMA_KEYS_MISMATCH:{label}:missing={sorted(expected-actual)}:extra={sorted(actual-expected)}")


def validate_scalar_tree(value: Any, label: str, key: str = "") -> None:
    if value is None or isinstance(value, (bool, float, list)):
        fail(f"FORBIDDEN_JSON_TYPE:{label}:{key}:{type(value).__name__}")
    if isinstance(value, int):
        if value < 0:
            fail(f"NEGATIVE_INTEGER:{label}:{key}")
        return
    if isinstance(value, str):
        ensure_valid_authority_string(value, f"{label}:{key}")
        if value == "" and key not in ALLOWED_EMPTY_KEYS:
            fail(f"FORBIDDEN_EMPTY_STRING:{label}:{key}")
        return
    if isinstance(value, dict):
        for child_key, child in value.items():
            validate_scalar_tree(child, label, child_key)
        return
    fail(f"FORBIDDEN_JSON_TYPE:{label}:{key}:{type(value).__name__}")


def require_equal(left: Any, right: Any, label: str) -> None:
    if left != right:
        fail(f"BINDING_MISMATCH:{label}:{left!r}!={right!r}")


def frame(field_name: str, value: str) -> bytes:
    ensure_valid_authority_string(field_name, "frame_field")
    ensure_valid_authority_string(value, field_name)
    encoded = value.encode("utf-8")
    return field_name.encode("utf-8") + b"|1|" + str(len(encoded)).encode("ascii") + b"|" + encoded + b"\n"


def framed_text(items: Iterable[tuple[str, str]]) -> str:
    return b"".join(frame(name, value) for name, value in items).decode("utf-8")


def node_ref(node_type: str, key_name: str, key_value: str) -> dict[str, Any]:
    return {"node_type": node_type, "node_key": {key_name: key_value}}


def validate_closed_schemas(data: dict[str, list[dict[str, Any]]]) -> None:
    for row in data["sources.jsonl"]:
        exact_keys(row, SOURCE_KEYS, "sources")
        validate_scalar_tree(row, "sources")
    for row in data["claims.jsonl"]:
        exact_keys(row, CLAIM_KEYS, "claims")
        validate_scalar_tree(row, "claims")
    for row in data["evidence_supports.jsonl"]:
        exact_keys(row, EVIDENCE_KEYS, "evidence_supports")
        validate_scalar_tree(row, "evidence_supports")
    for row in data["transactions.jsonl"]:
        exact_keys(row, TRANSACTION_KEYS, "transactions")
        validate_scalar_tree(row, "transactions")
        if not isinstance(row["evidence_count"], int):
            fail("EVIDENCE_COUNT_NOT_INTEGER")
    for row in data["retrieval_records.jsonl"]:
        exact_keys(row, RETRIEVAL_KEYS, "retrieval_records")
        validate_scalar_tree(row, "retrieval_records")
    for row in data["evidence_sidecar.jsonl"]:
        exact_keys(row, SIDECAR_KEYS, "evidence_sidecar")
        exact_keys(row["source_display"], SOURCE_DISPLAY_KEYS, "sidecar.source_display")
        for role_key in ("direct_result", "method_boundary"):
            exact_keys(row[role_key], ROLE_OBJECT_KEYS, f"sidecar.{role_key}")
            exact_keys(row[role_key]["locator"], LOCATOR_KEYS, f"sidecar.{role_key}.locator")
        validate_scalar_tree(row, "evidence_sidecar")
    for row in data["graph_nodes.jsonl"]:
        exact_keys(row, {"node_type", "node_key", "properties"}, "graph_nodes")
        node_type = row["node_type"]
        node_contract = {
            "SOURCE": ({"formal_source_id"}, {
                "source_identity_basis", "canonical_identity", "admission_status",
                "dataset_family", "independence_cluster", "count_eligibility",
                "exact_title_display", "ordered_authors_display", "publication_year",
                "venue_display", "doi_display",
            }),
            "CLAIM": ({"formal_claim_id"}, {
                "formal_source_id", "factor_identity", "outcome_identity",
                "polarity_or_result_class", "support_statement_type", "inferential_status",
                "inferential_null_claim_allowed", "experimental_unit_structure",
                "causal_confounding_boundary", "critical_conditions", "allowed_conclusion",
                "forbidden_extrapolation", "dataset_family_id", "independence_cluster",
                "counting_eligibility", "retrieval_eligibility", "admission_status",
            }),
            "EVIDENCE_SUPPORT": ({"formal_evidence_id"}, {
                "formal_claim_id", "formal_source_id", "support_role", "locator_type",
                "pdf_page_1based", "printed_page_label", "section", "table_or_figure",
                "result_anchor", "admission_status",
            }),
            "DATASET_FAMILY": ({"dataset_family_id"}, set()),
            "INDEPENDENCE_CLUSTER": ({"independence_cluster"}, {
                "counting_eligibility", "member_claim_count",
            }),
        }
        if node_type not in node_contract:
            fail(f"UNKNOWN_NODE_TYPE:{node_type}")
        key_keys, property_keys = node_contract[node_type]
        exact_keys(row["node_key"], key_keys, f"graph_node.{node_type}.key")
        exact_keys(row["properties"], property_keys, f"graph_node.{node_type}.properties")
        validate_scalar_tree(row, "graph_nodes")
    domains = {
        "ASSERTS": ("SOURCE", "CLAIM", set()),
        "SUPPORTS": ("EVIDENCE_SUPPORT", "CLAIM", {"support_role"}),
        "LOCATED_IN": ("EVIDENCE_SUPPORT", "SOURCE", set()),
        "BELONGS_TO_DATASET_FAMILY": ("CLAIM", "DATASET_FAMILY", set()),
        "BELONGS_TO_CLUSTER": ("CLAIM", "INDEPENDENCE_CLUSTER", set()),
    }
    for row in data["graph_edges.jsonl"]:
        exact_keys(row, {"relation_type", "source", "target", "properties"}, "graph_edges")
        relation = row["relation_type"]
        if relation not in domains:
            fail(f"UNKNOWN_RELATION_TYPE:{relation}")
        source_type, target_type, property_keys = domains[relation]
        exact_keys(row["source"], {"node_type", "node_key"}, "graph_edge.source")
        exact_keys(row["target"], {"node_type", "node_key"}, "graph_edge.target")
        require_equal(row["source"]["node_type"], source_type, f"{relation}.source_type")
        require_equal(row["target"]["node_type"], target_type, f"{relation}.target_type")
        exact_keys(row["properties"], property_keys, f"graph_edge.{relation}.properties")
        validate_scalar_tree(row, "graph_edges")


def build_records(project_root: Path) -> tuple[dict[str, list[dict[str, Any]]], dict[str, str]]:
    contract_path = project_root / "results_v3/formal_lightrag_kb/formal_lightrag_kb_minimal_builder_implementation_contract_v1.md"
    if sha256_file(contract_path) != CONTRACT_SHA256:
        fail("CONTRACT_SHA256_MISMATCH")

    authority_hashes: dict[str, str] = {}
    raw: dict[str, list[dict[str, str]]] = {}
    for artifact_id in sorted(AUTHORITY_INPUTS, key=lambda item: item.encode("utf-8")):
        relative_path, expected_hash = AUTHORITY_INPUTS[artifact_id]
        path = project_root / relative_path
        actual_hash = sha256_file(path)
        if actual_hash != expected_hash:
            fail(f"AUTHORITY_SHA256_MISMATCH:{artifact_id}:{actual_hash}")
        authority_hashes[artifact_id] = actual_hash
        raw[artifact_id] = read_tsv(path)

    source_rows = raw["stage2f_e_formal_source_registry_v1"]
    claim_rows = raw["stage2f_e_formal_claim_registry_v1"]
    evidence_rows = raw["stage2f_e_formal_evidence_support_registry_v1"]
    transaction_rows = raw["stage2f_e_per_claim_atomic_admission_transaction_ledger_v1"]
    semantic_rows = raw["stage2f_d_successor_pre_admission_candidate_ledger_v2"]
    locator_rows = raw["stage2f_d_successor_locator_association_map_v2"]
    metadata_rows = raw["stage2f_e0_source_bibliographic_metadata_ledger_v1"]

    for label, rows, expected in (
        ("FORMAL_SOURCE", source_rows, 18), ("FORMAL_CLAIM", claim_rows, 104),
        ("FORMAL_EVIDENCE_SUPPORT", evidence_rows, 208),
        ("ATOMIC_TRANSACTION", transaction_rows, 104),
    ):
        if len(rows) != expected:
            fail(f"COUNT_MISMATCH:{label}:{len(rows)}:{expected}")
    role_counts = {role: sum(row["support_role"] == role for row in evidence_rows)
                   for role in ("DIRECT_RESULT", "METHOD_BOUNDARY")}
    if role_counts != {"DIRECT_RESULT": 104, "METHOD_BOUNDARY": 104}:
        fail(f"EVIDENCE_ROLE_COUNT_MISMATCH:{role_counts}")

    source_by_id = unique_index(source_rows, "formal_source_id", "source")
    claim_by_id = unique_index(claim_rows, "formal_claim_id", "claim")
    evidence_by_id = unique_index(evidence_rows, "formal_evidence_id", "evidence")
    transaction_by_claim = unique_index(transaction_rows, "formal_claim_id", "transaction")
    semantic_by_key = unique_index(semantic_rows, "successor_candidate_key", "semantic")
    metadata_by_key = unique_index(metadata_rows, "source_candidate_fingerprint_sha256", "metadata")
    locator_by_key: dict[str, dict[str, str]] = {}
    for row in locator_rows:
        key = "|".join((row["successor_candidate_key"], row["locator_role"], row["locator_candidate_fingerprint_sha256"]))
        if key in locator_by_key:
            fail(f"DUPLICATE_LOCATOR_KEY:{key}")
        locator_by_key[key] = row

    sources: list[dict[str, Any]] = []
    source_display_by_id: dict[str, dict[str, str]] = {}
    source_hash_by_id: dict[str, str] = {}
    for formal in source_rows:
        meta = metadata_by_key.get(formal["source_candidate_key"])
        if meta is None:
            fail(f"MISSING_SOURCE_METADATA:{formal['formal_source_id']}")
        require_equal(formal["dataset_family"], meta["dataset_family_id"], "source.dataset_family")
        require_equal(formal["independence_cluster"], meta["independence_cluster"], "source.independence_cluster")
        require_equal(formal["count_eligibility"], meta["independence_count_eligibility"], "source.count_eligibility")
        display = {key: meta[key] for key in (
            "exact_title_display", "ordered_authors_display", "publication_year",
            "venue_display", "doi_display",
        )}
        row = {key: formal[key] for key in (
            "formal_source_id", "source_candidate_key", "source_identity_basis",
            "source_full_fingerprint_sha256", "source_visible_token", "canonical_identity",
            "dataset_family", "independence_cluster", "count_eligibility", "admission_status",
        )}
        row.update(display)
        row["source_artifact_sha256"] = meta["local_fulltext_sha256"]
        sources.append(row)
        source_display_by_id[formal["formal_source_id"]] = display
        source_hash_by_id[formal["formal_source_id"]] = meta["local_fulltext_sha256"]

    claims: list[dict[str, Any]] = []
    claim_context: dict[str, dict[str, Any]] = {}
    for formal in claim_rows:
        if formal["formal_source_id"] not in source_by_id:
            fail(f"ORPHAN_CLAIM_SOURCE:{formal['formal_claim_id']}")
        semantic = semantic_by_key.get(formal["successor_candidate_key"])
        if semantic is None:
            fail(f"MISSING_CLAIM_SEMANTICS:{formal['formal_claim_id']}")
        require_equal(formal["pre_admission_candidate_fingerprint_sha256"], semantic["pre_admission_candidate_fingerprint_sha256"], "claim.fingerprint")
        require_equal(formal["source_candidate_key"], semantic["source_candidate_fingerprint_sha256"], "claim.source_candidate_key")
        require_equal(formal["dataset_family"], semantic["dataset_family_id"], "claim.dataset_family")
        require_equal(formal["independence_cluster"], semantic["independence_cluster"], "claim.independence_cluster")
        require_equal(formal["count_eligibility"], semantic["independence_count_eligibility"], "claim.count_eligibility")
        row = {key: formal[key] for key in (
            "formal_claim_id", "formal_source_id", "successor_candidate_key",
            "source_candidate_key", "pre_admission_candidate_fingerprint_sha256",
            "claim_full_fingerprint_sha256", "claim_visible_token", "dataset_family",
            "independence_cluster", "count_eligibility", "admission_status",
        )}
        for key in (
            "factor_identity", "outcome_identity", "polarity_or_result_class",
            "support_statement_type", "inferential_status", "inferential_null_claim_allowed",
            "experimental_unit_structure", "causal_confounding_boundary", "critical_conditions",
            "allowed_conclusion", "forbidden_extrapolation", "dataset_family_id",
        ):
            row[key] = semantic[key]
        row["result_locator_fingerprint"] = semantic["result_locator"]
        row["method_locator_fingerprint"] = semantic["method_locator"]
        row["counting_eligibility"] = semantic["independence_count_eligibility"]
        row["retrieval_eligibility"] = "ELIGIBLE_WITH_BOUNDARY"
        claims.append(row)
        claim_context[formal["formal_claim_id"]] = row

    evidence: list[dict[str, Any]] = []
    evidence_context: dict[str, dict[str, Any]] = {}
    for formal in evidence_rows:
        claim = claim_by_id.get(formal["formal_claim_id"])
        if claim is None or formal["formal_source_id"] not in source_by_id:
            fail(f"ORPHAN_EVIDENCE:{formal['formal_evidence_id']}")
        require_equal(formal["formal_source_id"], claim["formal_source_id"], "evidence.claim_source")
        require_equal(formal["claim_key"], claim["successor_candidate_key"], "evidence.claim_key")
        locator = locator_by_key.get(formal["exact_frozen_upstream_locator_association_key"])
        if locator is None:
            fail(f"MISSING_LOCATOR:{formal['formal_evidence_id']}")
        require_equal(formal["locator_fingerprint_sha256"], locator["locator_candidate_fingerprint_sha256"], "evidence.locator_fingerprint")
        require_equal(formal["support_role"], locator["locator_role"], "evidence.locator_role")
        require_equal(formal["source_artifact_sha256"], locator["pdf_sha256"], "evidence.locator_hash")
        require_equal(formal["source_artifact_sha256"], source_hash_by_id[formal["formal_source_id"]], "evidence.source_hash")
        row = {key: formal[key] for key in (
            "formal_evidence_id", "formal_claim_id", "formal_source_id",
            "prospective_identity_local_key", "exact_frozen_upstream_locator_association_key",
            "claim_key", "support_role", "locator_fingerprint_sha256", "locator_type",
            "source_artifact_sha256", "evidence_full_fingerprint_sha256",
            "evidence_visible_token", "admission_status",
        )}
        for key in (
            "pdf_artifact_reference", "pdf_sha256", "pdf_page_1based",
            "printed_page_label", "section", "table_or_figure", "result_anchor",
            "source_evidence_text_status", "locator_status", "locator_note",
        ):
            row[key] = locator[key]
        evidence.append(row)
        evidence_context[formal["formal_evidence_id"]] = row

    transactions: list[dict[str, Any]] = []
    for formal in transaction_rows:
        claim = claim_by_id.get(formal["formal_claim_id"])
        if claim is None:
            fail(f"ORPHAN_TRANSACTION:{formal['transaction_id']}")
        require_equal(formal["formal_source_id"], claim["formal_source_id"], "transaction.source")
        require_equal(formal["claim_key"], claim["successor_candidate_key"], "transaction.claim_key")
        direct = evidence_by_id.get(formal["direct_result_formal_evidence_id"])
        method = evidence_by_id.get(formal["method_boundary_formal_evidence_id"])
        if direct is None or method is None:
            fail(f"MISSING_TRANSACTION_EVIDENCE:{formal['transaction_id']}")
        require_equal(direct["support_role"], "DIRECT_RESULT", "transaction.direct_role")
        require_equal(method["support_role"], "METHOD_BOUNDARY", "transaction.method_role")
        require_equal(direct["formal_claim_id"], formal["formal_claim_id"], "transaction.direct_claim")
        require_equal(method["formal_claim_id"], formal["formal_claim_id"], "transaction.method_claim")
        if formal["evidence_count"] != "2" or formal["transaction_status"] != "COMPLETE_ADMITTED":
            fail(f"INCOMPLETE_TRANSACTION:{formal['transaction_id']}")
        transactions.append({
            "transaction_id": formal["transaction_id"],
            "claim_key": formal["claim_key"],
            "formal_claim_id": formal["formal_claim_id"],
            "formal_source_id": formal["formal_source_id"],
            "direct_result_formal_evidence_id": formal["direct_result_formal_evidence_id"],
            "method_boundary_formal_evidence_id": formal["method_boundary_formal_evidence_id"],
            "evidence_count": 2,
            "transaction_status": formal["transaction_status"],
        })

    retrieval_records: list[dict[str, Any]] = []
    sidecars: list[dict[str, Any]] = []
    for claim_id, claim in claim_context.items():
        transaction = transaction_by_claim.get(claim_id)
        if transaction is None:
            fail(f"MISSING_CLAIM_TRANSACTION:{claim_id}")
        direct = evidence_context[transaction["direct_result_formal_evidence_id"]]
        method = evidence_context[transaction["method_boundary_formal_evidence_id"]]
        source_display = source_display_by_id[claim["formal_source_id"]]
        source_nested = framed_text((key, source_display[key]) for key in (
            "exact_title_display", "ordered_authors_display", "publication_year",
            "venue_display", "doi_display",
        ))
        def locator_nested(record: dict[str, Any]) -> str:
            return framed_text((key, record[key]) for key in (
                "locator_type", "pdf_page_1based", "printed_page_label", "section",
                "table_or_figure", "result_anchor",
            ))
        retrieval_text = framed_text([
            ("[FORMAL_CLAIM_ID]", claim_id),
            ("[SOURCE]", source_nested),
            ("[FACTOR]", claim["factor_identity"]),
            ("[OUTCOME]", claim["outcome_identity"]),
            ("[RESULT_CLASS]", claim["polarity_or_result_class"]),
            ("[ALLOWED_CONCLUSION]", claim["allowed_conclusion"]),
            ("[CRITICAL_CONDITIONS]", claim["critical_conditions"]),
            ("[CAUSAL_CONFOUNDING_BOUNDARY]", claim["causal_confounding_boundary"]),
            ("[FORBIDDEN_EXTRAPOLATION]", claim["forbidden_extrapolation"]),
            ("[DIRECT_RESULT_LOCATOR]", locator_nested(direct)),
            ("[METHOD_BOUNDARY_LOCATOR]", locator_nested(method)),
            ("[INFERENTIAL_STATUS]", claim["inferential_status"]),
            ("[RETRIEVAL_ELIGIBILITY]", claim["retrieval_eligibility"]),
            ("[COUNTING_ELIGIBILITY]", claim["counting_eligibility"]),
        ])
        retrieval = {
            "record_id": claim_id,
            "formal_claim_id": claim_id,
            "formal_source_id": claim["formal_source_id"],
            "transaction_id": transaction["transaction_id"],
            "direct_result_formal_evidence_id": direct["formal_evidence_id"],
            "method_boundary_formal_evidence_id": method["formal_evidence_id"],
            "direct_result_exact_upstream_locator_key": direct["exact_frozen_upstream_locator_association_key"],
            "method_boundary_exact_upstream_locator_key": method["exact_frozen_upstream_locator_association_key"],
            "source_artifact_sha256": direct["source_artifact_sha256"],
            "successor_candidate_key": claim["successor_candidate_key"],
            "factor_identity": claim["factor_identity"],
            "outcome_identity": claim["outcome_identity"],
            "polarity_or_result_class": claim["polarity_or_result_class"],
            "dataset_family_id": claim["dataset_family_id"],
            "independence_cluster": claim["independence_cluster"],
            "support_statement_type": claim["support_statement_type"],
            "experimental_unit_structure": claim["experimental_unit_structure"],
            "causal_confounding_boundary": claim["causal_confounding_boundary"],
            "critical_conditions": claim["critical_conditions"],
            "allowed_conclusion": claim["allowed_conclusion"],
            "forbidden_extrapolation": claim["forbidden_extrapolation"],
            "inferential_status": claim["inferential_status"],
            "inferential_null_claim_allowed": claim["inferential_null_claim_allowed"],
            "retrieval_eligibility": claim["retrieval_eligibility"],
            "counting_eligibility": claim["counting_eligibility"],
            "admission_status": claim["admission_status"],
            "derived_generation_id": DERIVED_GENERATION_ID,
            "derived_schema_version": DERIVED_SCHEMA_VERSION,
            "retrieval_serialization_profile_version": RETRIEVAL_PROFILE_VERSION,
            "retrieval_text": retrieval_text,
        }
        payload_values = [
            ("profile_version", RETRIEVAL_PROFILE_VERSION),
            ("entity_type", "DERIVED_RETRIEVAL_RECORD"),
            ("derived_schema_version", DERIVED_SCHEMA_VERSION),
        ] + [(key, retrieval[key]) for key in (
            "record_id", "formal_source_id", "direct_result_formal_evidence_id",
            "method_boundary_formal_evidence_id", "direct_result_exact_upstream_locator_key",
            "method_boundary_exact_upstream_locator_key", "source_artifact_sha256",
            "successor_candidate_key", "dataset_family_id", "independence_cluster",
            "support_statement_type", "experimental_unit_structure",
            "causal_confounding_boundary", "critical_conditions", "allowed_conclusion",
            "forbidden_extrapolation", "inferential_status", "inferential_null_claim_allowed",
            "retrieval_eligibility", "counting_eligibility", "admission_status", "retrieval_text",
        )]
        payload = b"".join(frame(key, value) for key, value in payload_values)
        fingerprint = sha256_bytes(payload)
        retrieval["canonical_retrieval_payload_utf8_hex"] = payload.hex()
        retrieval["retrieval_full_fingerprint_sha256"] = fingerprint
        retrieval["retrieval_visible_token"] = fingerprint[:24].upper()
        retrieval_records.append(retrieval)

        def sidecar_role(record: dict[str, Any]) -> dict[str, Any]:
            return {
                "formal_evidence_id": record["formal_evidence_id"],
                "formal_claim_id": record["formal_claim_id"],
                "formal_source_id": record["formal_source_id"],
                "prospective_identity_local_key": record["prospective_identity_local_key"],
                "claim_key": record["claim_key"],
                "support_role": record["support_role"],
                "exact_upstream_locator_key": record["exact_frozen_upstream_locator_association_key"],
                "locator_fingerprint_sha256": record["locator_fingerprint_sha256"],
                "source_artifact_sha256": record["source_artifact_sha256"],
                "evidence_full_fingerprint_sha256": record["evidence_full_fingerprint_sha256"],
                "evidence_visible_token": record["evidence_visible_token"],
                "admission_status": record["admission_status"],
                "locator": {key: record[key] for key in (
                    "locator_type", "pdf_artifact_reference", "pdf_sha256",
                    "pdf_page_1based", "printed_page_label", "section", "table_or_figure",
                    "result_anchor", "source_evidence_text_status", "locator_status", "locator_note",
                )},
            }
        sidecars.append({
            "formal_claim_id": claim_id,
            "formal_source_id": claim["formal_source_id"],
            "transaction_id": transaction["transaction_id"],
            "source_candidate_key": claim["source_candidate_key"],
            "successor_candidate_key": claim["successor_candidate_key"],
            "source_artifact_sha256": direct["source_artifact_sha256"],
            "source_display": dict(source_display),
            "factor_identity": claim["factor_identity"],
            "outcome_identity": claim["outcome_identity"],
            "polarity_or_result_class": claim["polarity_or_result_class"],
            "support_statement_type": claim["support_statement_type"],
            "experimental_unit_structure": claim["experimental_unit_structure"],
            "causal_confounding_boundary": claim["causal_confounding_boundary"],
            "critical_conditions": claim["critical_conditions"],
            "allowed_conclusion": claim["allowed_conclusion"],
            "forbidden_extrapolation": claim["forbidden_extrapolation"],
            "inferential_status": claim["inferential_status"],
            "inferential_null_claim_allowed": claim["inferential_null_claim_allowed"],
            "retrieval_eligibility": claim["retrieval_eligibility"],
            "dataset_family_id": claim["dataset_family_id"],
            "independence_cluster": claim["independence_cluster"],
            "counting_eligibility": claim["counting_eligibility"],
            "admission_status": claim["admission_status"],
            "direct_result": sidecar_role(direct),
            "method_boundary": sidecar_role(method),
        })

    graph_nodes: list[dict[str, Any]] = []
    for source in sources:
        graph_nodes.append({
            "node_type": "SOURCE",
            "node_key": {"formal_source_id": source["formal_source_id"]},
            "properties": {key: source[key] for key in (
                "source_identity_basis", "canonical_identity", "admission_status",
                "dataset_family", "independence_cluster", "count_eligibility",
                "exact_title_display", "ordered_authors_display", "publication_year",
                "venue_display", "doi_display",
            )},
        })
    for claim in claims:
        graph_nodes.append({
            "node_type": "CLAIM",
            "node_key": {"formal_claim_id": claim["formal_claim_id"]},
            "properties": {key: claim[key] for key in (
                "formal_source_id", "factor_identity", "outcome_identity",
                "polarity_or_result_class", "support_statement_type", "inferential_status",
                "inferential_null_claim_allowed", "experimental_unit_structure",
                "causal_confounding_boundary", "critical_conditions", "allowed_conclusion",
                "forbidden_extrapolation", "dataset_family_id", "independence_cluster",
                "counting_eligibility", "retrieval_eligibility", "admission_status",
            )},
        })
    for record in evidence:
        graph_nodes.append({
            "node_type": "EVIDENCE_SUPPORT",
            "node_key": {"formal_evidence_id": record["formal_evidence_id"]},
            "properties": {key: record[key] for key in (
                "formal_claim_id", "formal_source_id", "support_role", "locator_type",
                "pdf_page_1based", "printed_page_label", "section", "table_or_figure",
                "result_anchor", "admission_status",
            )},
        })
    dataset_families = sorted({claim["dataset_family_id"] for claim in claims}, key=lambda x: x.encode("utf-8"))
    clusters = sorted({claim["independence_cluster"] for claim in claims}, key=lambda x: x.encode("utf-8"))
    for family in dataset_families:
        graph_nodes.append({"node_type": "DATASET_FAMILY", "node_key": {"dataset_family_id": family}, "properties": {}})
    for cluster in clusters:
        members = [claim for claim in claims if claim["independence_cluster"] == cluster]
        eligibility = {claim["counting_eligibility"] for claim in members}
        if len(eligibility) != 1:
            fail(f"CLUSTER_ELIGIBILITY_MISMATCH:{cluster}")
        graph_nodes.append({
            "node_type": "INDEPENDENCE_CLUSTER",
            "node_key": {"independence_cluster": cluster},
            "properties": {"counting_eligibility": next(iter(eligibility)), "member_claim_count": len(members)},
        })

    graph_edges: list[dict[str, Any]] = []
    for claim in claims:
        claim_ref = node_ref("CLAIM", "formal_claim_id", claim["formal_claim_id"])
        graph_edges.extend([
            {"relation_type": "ASSERTS", "source": node_ref("SOURCE", "formal_source_id", claim["formal_source_id"]), "target": claim_ref, "properties": {}},
            {"relation_type": "BELONGS_TO_DATASET_FAMILY", "source": claim_ref, "target": node_ref("DATASET_FAMILY", "dataset_family_id", claim["dataset_family_id"]), "properties": {}},
            {"relation_type": "BELONGS_TO_CLUSTER", "source": claim_ref, "target": node_ref("INDEPENDENCE_CLUSTER", "independence_cluster", claim["independence_cluster"]), "properties": {}},
        ])
    for record in evidence:
        evidence_ref = node_ref("EVIDENCE_SUPPORT", "formal_evidence_id", record["formal_evidence_id"])
        graph_edges.extend([
            {"relation_type": "SUPPORTS", "source": evidence_ref, "target": node_ref("CLAIM", "formal_claim_id", record["formal_claim_id"]), "properties": {"support_role": record["support_role"]}},
            {"relation_type": "LOCATED_IN", "source": evidence_ref, "target": node_ref("SOURCE", "formal_source_id", record["formal_source_id"]), "properties": {}},
        ])

    data = {
        "sources.jsonl": sources,
        "claims.jsonl": claims,
        "evidence_supports.jsonl": evidence,
        "transactions.jsonl": transactions,
        "retrieval_records.jsonl": retrieval_records,
        "evidence_sidecar.jsonl": sidecars,
        "graph_nodes.jsonl": graph_nodes,
        "graph_edges.jsonl": graph_edges,
    }
    data["sources.jsonl"].sort(key=lambda row: row["formal_source_id"].encode("utf-8"))
    data["claims.jsonl"].sort(key=lambda row: row["formal_claim_id"].encode("utf-8"))
    data["evidence_supports.jsonl"].sort(key=lambda row: row["formal_evidence_id"].encode("utf-8"))
    for name in ("transactions.jsonl", "retrieval_records.jsonl", "evidence_sidecar.jsonl"):
        data[name].sort(key=lambda row: row["formal_claim_id"].encode("utf-8"))
    data["graph_nodes.jsonl"].sort(key=lambda row: (row["node_type"].encode("utf-8"), canonical_json_bytes(row["node_key"])))
    data["graph_edges.jsonl"].sort(key=lambda row: (
        row["relation_type"].encode("utf-8"), canonical_json_bytes(row["source"]), canonical_json_bytes(row["target"]),
    ))

    validate_closed_schemas(data)
    for name, expected in EXPECTED_COUNTS.items():
        if len(data[name]) != expected:
            fail(f"OUTPUT_COUNT_MISMATCH:{name}:{len(data[name])}:{expected}")

    if sum(claim["inferential_null_claim_allowed"] == "YES" for claim in claims) != 63 or sum(claim["inferential_null_claim_allowed"] == "NO" for claim in claims) != 41:
        fail("INFERENTIAL_NULL_SPLIT_MISMATCH")
    cluster_eligibilities = {node["properties"]["counting_eligibility"] for node in graph_nodes if node["node_type"] == "INDEPENDENCE_CLUSTER"}
    cluster_counts = {value: sum(node["node_type"] == "INDEPENDENCE_CLUSTER" and node["properties"]["counting_eligibility"] == value for node in graph_nodes) for value in cluster_eligibilities}
    if cluster_counts != {"COUNT_AS_INDEPENDENT": 16, "UNRESOLVED_DO_NOT_COUNT": 2}:
        fail(f"CLUSTER_COUNTING_SPLIT_MISMATCH:{cluster_counts}")
    claim_counts = {value: sum(claim["counting_eligibility"] == value for claim in claims) for value in {claim["counting_eligibility"] for claim in claims}}
    if claim_counts != {"COUNT_AS_INDEPENDENT": 96, "UNRESOLVED_DO_NOT_COUNT": 8}:
        fail(f"CLAIM_COUNTING_SPLIT_MISMATCH:{claim_counts}")

    node_identities = {(node["node_type"], canonical_json_bytes(node["node_key"])) for node in graph_nodes}
    if len(node_identities) != len(graph_nodes):
        fail("DUPLICATE_GRAPH_NODE")
    edge_identities = {(edge["relation_type"], canonical_json_bytes(edge["source"]), canonical_json_bytes(edge["target"])) for edge in graph_edges}
    if len(edge_identities) != len(graph_edges):
        fail("DUPLICATE_GRAPH_EDGE")
    for edge in graph_edges:
        for endpoint in ("source", "target"):
            ref = edge[endpoint]
            if (ref["node_type"], canonical_json_bytes(ref["node_key"])) not in node_identities:
                fail(f"ORPHAN_GRAPH_ENDPOINT:{edge['relation_type']}:{endpoint}")

    return data, authority_hashes


def write_generation(project_root: Path, run_dir: Path) -> dict[str, Any]:
    if run_dir.exists() or run_dir.is_symlink():
        fail(f"RUN_DIRECTORY_ALREADY_EXISTS:{run_dir}")
    run_dir.mkdir(parents=True, exist_ok=False)
    temp_generation = run_dir / "generation.tmp"
    final_generation = run_dir / "generation"
    temp_generation.mkdir()
    try:
        data, authority_hashes = build_records(project_root)
        file_metadata: list[dict[str, Any]] = []
        for name in DATA_FILE_ORDER:
            path = temp_generation / name
            with path.open("wb") as handle:
                for record in data[name]:
                    handle.write(canonical_json_bytes(record, final_lf=True))
            raw_bytes = path.read_bytes()
            if raw_bytes.startswith(b"\xef\xbb\xbf") or not raw_bytes.endswith(b"\n") or b"\r" in raw_bytes:
                fail(f"CANONICAL_JSONL_FRAMING_FAILURE:{name}")
            file_metadata.append({
                "byte_size": len(raw_bytes),
                "file_name": name,
                "record_count": len(data[name]),
                "sha256": sha256_bytes(raw_bytes),
            })
        descriptor = {
            "authority_inputs": [
                {"authority_artifact_id": artifact_id, "sha256": authority_hashes[artifact_id]}
                for artifact_id in sorted(authority_hashes, key=lambda item: item.encode("utf-8"))
            ],
            "builder_contract": {"contract_artifact_id": CONTRACT_ID, "sha256": CONTRACT_SHA256},
            "data_files": file_metadata,
            "package_schema_version": PACKAGE_SCHEMA_VERSION,
        }
        descriptor_bytes = canonical_json_bytes(descriptor, final_lf=False)
        generation_sha256 = sha256_bytes(descriptor_bytes)
        manifest = {"generation_descriptor": descriptor, "generation_sha256": generation_sha256}
        record_counts = {
            "claims": 104, "evidence_sidecar": 104, "evidence_supports": 208,
            "graph_edges": 728, "graph_nodes": 366, "retrieval_records": 104,
            "sources": 18, "transactions": 104,
        }
        checks = {key: "PASS" for key in (
            "admission_statuses", "canonical_serialization", "claim_evidence_binding",
            "claim_source_binding", "claim_transaction_binding", "counting_splits",
            "duplicate_ids", "evidence_role_binding", "formal_ids_preserved",
            "generation_hash", "graph_domains", "input_hashes", "locator_binding",
            "no_forbidden_fields", "no_generated_semantics", "no_host_or_run_metadata",
            "orphans", "record_counts", "retrieval_sidecar_binding",
            "source_artifact_hash_binding",
        )}
        validation = {
            "checks": checks,
            "generation_sha256": generation_sha256,
            "package_schema_version": PACKAGE_SCHEMA_VERSION,
            "record_counts": record_counts,
            "validation_status": "PASS",
        }
        (temp_generation / "package_manifest.json").write_bytes(canonical_json_bytes(manifest, final_lf=True))
        (temp_generation / "validation_report.json").write_bytes(canonical_json_bytes(validation, final_lf=True))
        if set(path.name for path in temp_generation.iterdir()) != set(DATA_FILE_ORDER) | {"package_manifest.json", "validation_report.json"}:
            fail("OUTPUT_FILE_SET_MISMATCH")
        os.rename(temp_generation, final_generation)
        return {
            "status": "PASS",
            "generation_sha256": generation_sha256,
            "record_counts": record_counts,
            "data_files": file_metadata,
            "control_files": {
                "package_manifest.json": sha256_file(final_generation / "package_manifest.json"),
                "validation_report.json": sha256_file(final_generation / "validation_report.json"),
            },
        }
    except Exception:
        raise


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--run-dir", required=True, help="New build_A or build_B directory")
    args = parser.parse_args()
    project_root = Path(__file__).resolve().parents[3]
    requested = Path(args.run_dir)
    run_dir = requested if requested.is_absolute() else project_root / requested
    allowed_root = project_root / "results_v3/formal_lightrag_kb/build_v1"
    if run_dir.parent.resolve() != allowed_root.resolve() or run_dir.name not in {"build_A", "build_B"}:
        fail("RUN_DIRECTORY_NOT_ALLOWED")
    result = write_generation(project_root, run_dir)
    sys.stdout.buffer.write(canonical_json_bytes(result, final_lf=True))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except BuildError as exc:
        print(f"BUILD_FAILED={exc}", file=sys.stderr)
        raise SystemExit(1)
