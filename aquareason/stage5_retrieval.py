"""Frozen deterministic claim-level BM25 retrieval for Stage 5."""

from __future__ import annotations

import math
import re
from collections import Counter
from dataclasses import dataclass
from typing import Any, Iterable, Mapping, Sequence

from .evidence import canonical_json, sha256_canonical
from .knowledge import KnowledgeClaim, KnowledgeCorpus, assert_model_visible_claim_projection

RETRIEVAL_TYPE = "FROZEN_CLAIM_LEVEL_DETERMINISTIC_BM25"
RETRIEVAL_PROTOCOL_VERSION = "stage5_claim_bm25_v1"
TOP_K = 3
RETRIEVAL_BUDGET = 1
BM25_K1 = 1.5
BM25_B = 0.75
TOKEN_PATTERN = r"[a-z0-9]+"
INDEX_FIELDS = (
    "claim",
    "variable",
    "species",
    "life_stage",
    "culture_system",
    "salinity_regime",
    "measurement_method",
    "management_context",
    "temporal_context",
)
QUERY_FIELDS = ("variable", "knowledge_topic", "target_species", "culture_system", "knowledge_question")


def retrieval_protocol_material() -> dict[str, Any]:
    return {
        "retrieval_type": RETRIEVAL_TYPE,
        "retrieval_protocol_version": RETRIEVAL_PROTOCOL_VERSION,
        "top_k": TOP_K,
        "retrieval_budget": RETRIEVAL_BUDGET,
        "tokenization": TOKEN_PATTERN,
        "lowercasing": True,
        "index_fields": list(INDEX_FIELDS),
        "query_fields": list(QUERY_FIELDS),
        "k1": BM25_K1,
        "b": BM25_B,
        "idf": "ln(1 + (N - df + 0.5) / (df + 0.5))",
        "tie_break": "claim_id ascending",
        "query_rewrite": False,
        "llm_generated_query": False,
        "reranker": False,
        "embedding": False,
        "hybrid": False,
        "graph": False,
    }


RETRIEVAL_PROTOCOL_HASH = sha256_canonical(retrieval_protocol_material())


def tokenize(text: str) -> tuple[str, ...]:
    return tuple(re.findall(TOKEN_PATTERN, text.lower()))


def _flatten(value: Any) -> str:
    if isinstance(value, (list, tuple)):
        return " ".join(str(item) for item in value)
    return str(value)


def claim_document(claim: KnowledgeClaim) -> str:
    material = claim.to_dict()
    return " ".join(_flatten(material[field]) for field in INDEX_FIELDS)


def build_query_material(public_case: Any) -> dict[str, Any]:
    """Use only the frozen public query allowlist."""
    target = public_case.target_context
    return {
        "variable": public_case.variable,
        "knowledge_topic": public_case.knowledge_topic,
        "target_species": list(target["species"]),
        "culture_system": target["culture_system"],
        "knowledge_question": public_case.knowledge_question,
    }


@dataclass(frozen=True)
class RetrievalResult:
    query_material: dict[str, Any]
    query_hash: str
    claim_ids: tuple[str, ...]
    scores: tuple[tuple[str, float], ...]
    model_visible_claims: tuple[dict[str, Any], ...]
    package_hash: str
    retrieval_protocol_hash: str = RETRIEVAL_PROTOCOL_HASH

    def to_dict(self) -> dict[str, Any]:
        return {
            "query_material": self.query_material,
            "query_hash": self.query_hash,
            "claim_ids": list(self.claim_ids),
            "scores": [{"claim_id": claim_id, "score": score} for claim_id, score in self.scores],
            "model_visible_claims": list(self.model_visible_claims),
            "package_hash": self.package_hash,
            "retrieval_protocol_hash": self.retrieval_protocol_hash,
        }


class DeterministicBM25:
    def __init__(self, claims: Sequence[KnowledgeClaim]) -> None:
        self.claims = tuple(sorted(claims, key=lambda claim: claim.claim_id))
        self.documents = {claim.claim_id: tokenize(claim_document(claim)) for claim in self.claims}
        self.term_frequencies = {claim_id: Counter(tokens) for claim_id, tokens in self.documents.items()}
        self.document_lengths = {claim_id: len(tokens) for claim_id, tokens in self.documents.items()}
        self.average_length = sum(self.document_lengths.values()) / len(self.documents) if self.documents else 0.0
        self.document_frequency: Counter[str] = Counter()
        for tokens in self.documents.values():
            self.document_frequency.update(set(tokens))

    def score(self, query: str) -> tuple[tuple[str, float], ...]:
        query_terms = tokenize(query)
        document_count = len(self.documents)
        scored: list[tuple[str, float]] = []
        for claim in self.claims:
            claim_id = claim.claim_id
            score = 0.0
            length = self.document_lengths[claim_id]
            for term in query_terms:
                frequency = self.term_frequencies[claim_id][term]
                if not frequency:
                    continue
                df = self.document_frequency[term]
                idf = math.log(1.0 + (document_count - df + 0.5) / (df + 0.5))
                denominator = frequency + BM25_K1 * (1.0 - BM25_B + BM25_B * length / self.average_length)
                score += idf * frequency * (BM25_K1 + 1.0) / denominator
            scored.append((claim_id, score))
        return tuple(sorted(scored, key=lambda item: (-item[1], item[0])))


def retrieve(corpus: KnowledgeCorpus, public_case: Any, *, top_k: int = TOP_K) -> RetrievalResult:
    if top_k != TOP_K:
        raise ValueError("STAGE5_TOP_K_IS_FROZEN_AT_3")
    query_material = build_query_material(public_case)
    query = canonical_json(query_material)
    ranked = DeterministicBM25(corpus.claims).score(query)[:top_k]
    claims_by_id = corpus.claims_by_id
    selected = tuple(claims_by_id[claim_id] for claim_id, _ in ranked)
    assert_model_visible_claim_projection(selected)
    package = tuple(claim.model_visible() for claim in selected)
    return RetrievalResult(
        query_material=query_material,
        query_hash=sha256_canonical(query_material),
        claim_ids=tuple(claim.claim_id for claim in selected),
        scores=ranked,
        model_visible_claims=package,
        package_hash=sha256_canonical(package),
    )


def retrieval_diagnostic(cases: Iterable[Any], results: Mapping[str, RetrievalResult]) -> dict[str, Any]:
    eligible = [case for case in cases if case.hidden.acceptable_support_claim_ids or case.hidden.partial_support_claim_ids]
    hits = []
    for case in eligible:
        acceptable = set(case.hidden.acceptable_support_claim_ids)
        if case.hidden.expected_knowledge_conclusion == "PARTIALLY_SUPPORTED":
            acceptable.update(case.hidden.partial_support_claim_ids)
        hit = bool(acceptable.intersection(results[case.public.stage5_case_id].claim_ids))
        hits.append({"case_id": case.public.stage5_case_id, "hit": hit})
    hit_count = sum(item["hit"] for item in hits)
    return {
        "metric": "RETRIEVAL_ACCEPTABLE_SUPPORT_RECALL_AT_3",
        "eligible_cases": len(eligible),
        "hit_count": hit_count,
        "rate": hit_count / len(eligible) if eligible else None,
        "per_case": hits,
    }
