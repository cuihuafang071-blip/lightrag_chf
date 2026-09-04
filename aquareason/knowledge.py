"""Frozen, minimal Stage 5 Knowledge Evidence corpus and applicability rule."""

from __future__ import annotations

import json
from collections import Counter, defaultdict
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, Iterable, Mapping

from .evidence import canonical_json, sha256_canonical

CORPUS_VERSION = "stage5_knowledge_corpus_v1"
CORPUS_PATH = Path(__file__).with_name("stage5_knowledge_corpus_v1.json")
APPLICABILITY_RULE_VERSION = "stage5_applicability_rule_v1"
APPLICABILITY_CLASSES = ("APPLICABLE", "PARTIALLY_APPLICABLE", "INAPPLICABLE", "UNKNOWN")

TARGET_CONTEXT: dict[str, Any] = {
    "species": ["Labeo rohita", "Catla catla"],
    "species_common_names": ["Rohu", "Catla"],
    "culture_system": "pond aquaculture",
    "life_stage": "UNKNOWN_UNLESS_EXACT_WINDOW_LINKAGE_IS_ESTABLISHED",
    "salinity_regime": "UNKNOWN",
    "measurement_context": "continuous water-quality monitoring",
    "management_context": "production pond; otherwise UNKNOWN where unsupported",
}

MODEL_VISIBLE_CLAIM_FIELDS = (
    "claim_id",
    "claim",
    "source_id",
    "source_version",
    "locator",
    "species",
    "life_stage",
    "culture_system",
    "salinity_regime",
    "measurement_method",
    "management_context",
    "temporal_context",
)


@dataclass(frozen=True)
class KnowledgeSource:
    source_id: str
    title: str
    authors: tuple[str, ...]
    year: int | None
    source_type: str
    journal_or_organization: str
    doi_or_primary_url: str
    source_version: str
    rights_note: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class KnowledgeClaim:
    claim_id: str
    variable: str
    claim: str
    source_id: str
    source_version: str
    locator: str
    species: tuple[str, ...]
    life_stage: str
    culture_system: str
    salinity_regime: str
    measurement_method: str
    management_context: str
    temporal_context: str
    gold_applicability: str
    gold_applicability_basis: str
    knowledge_evidence_hash: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    def model_visible(self) -> dict[str, Any]:
        material = self.to_dict()
        return {field: material[field] for field in MODEL_VISIBLE_CLAIM_FIELDS}


@dataclass(frozen=True)
class KnowledgeCorpus:
    corpus_version: str
    sources: tuple[KnowledgeSource, ...]
    claims: tuple[KnowledgeClaim, ...]
    corpus_hash: str

    @property
    def sources_by_id(self) -> dict[str, KnowledgeSource]:
        return {source.source_id: source for source in self.sources}

    @property
    def claims_by_id(self) -> dict[str, KnowledgeClaim]:
        return {claim.claim_id: claim for claim in self.claims}


def claim_hash_material(record: Mapping[str, Any]) -> dict[str, Any]:
    """Canonical claim material; the hash field cannot hash itself."""
    return {key: value for key, value in record.items() if key != "knowledge_evidence_hash"}


def expected_claim_hash(record: Mapping[str, Any]) -> str:
    return sha256_canonical(claim_hash_material(record))


def corpus_hash_from_material(material: Mapping[str, Any]) -> str:
    return sha256_canonical(material)


def load_knowledge_corpus(path: str | Path = CORPUS_PATH) -> KnowledgeCorpus:
    material = json.loads(Path(path).read_text(encoding="utf-8"))
    if set(material) != {"corpus_version", "sources", "claims"} or material["corpus_version"] != CORPUS_VERSION:
        raise ValueError("STAGE5_CORPUS_SCHEMA_OR_VERSION_MISMATCH")
    source_records = material["sources"]
    claim_records = material["claims"]
    if len({item["source_id"] for item in source_records}) != len(source_records):
        raise ValueError("STAGE5_DUPLICATE_SOURCE_ID")
    if len({item["claim_id"] for item in claim_records}) != len(claim_records):
        raise ValueError("STAGE5_DUPLICATE_CLAIM_ID")
    sources = tuple(
        KnowledgeSource(**{**item, "authors": tuple(item["authors"])})
        for item in sorted(source_records, key=lambda value: value["source_id"])
    )
    source_map = {source.source_id: source for source in sources}
    claims: list[KnowledgeClaim] = []
    for item in sorted(claim_records, key=lambda value: value["claim_id"]):
        if item["source_id"] not in source_map or item["source_version"] != source_map[item["source_id"]].source_version:
            raise ValueError("STAGE5_CLAIM_SOURCE_PROVENANCE_MISMATCH")
        if not item["locator"].strip() or item["gold_applicability"] not in APPLICABILITY_CLASSES:
            raise ValueError("STAGE5_CLAIM_LOCATOR_OR_APPLICABILITY_INVALID")
        if item["knowledge_evidence_hash"] != expected_claim_hash(item):
            raise ValueError(f"STAGE5_CLAIM_HASH_MISMATCH:{item['claim_id']}")
        claims.append(KnowledgeClaim(**{**item, "species": tuple(item["species"])}))
    if len(claims) < 18 or not {"DO", "pH", "temperature"}.issubset(claim.variable for claim in claims):
        raise ValueError("STAGE5_VERIFIED_CORPUS_SIZE_OR_COVERAGE_GATE_FAILED")
    return KnowledgeCorpus(CORPUS_VERSION, sources, tuple(claims), corpus_hash_from_material(material))


def deterministic_applicability(claim: KnowledgeClaim, target_context: Mapping[str, Any]) -> tuple[str, str]:
    """Apply the frozen ordered rule to one claim/context pair.

    This function never reads evaluator-side gold fields. Its output is compared
    with the independently frozen gold vector stored in the corpus artifact.
    """
    target_species = set(target_context.get("species", ()))
    claim_species = set(claim.species)
    context_text = " ".join(
        (claim.culture_system, claim.salinity_regime, claim.management_context, claim.life_stage)
    ).lower()

    hard_species_mismatch = bool(
        claim_species
        and not claim_species.intersection(target_species)
        and not any(species.startswith("GENERAL_") or species == "CONTEXT_INDEPENDENT_POND_PROCESS" for species in claim_species)
    )
    hard_system_mismatch = any(token in context_text for token in ("seawater", "salinity 39", "marine cage", "brackish", "shrimp"))
    if hard_species_mismatch or hard_system_mismatch:
        return "INAPPLICABLE", "material species, salinity, or culture-system conflict"

    if "target pathogen context unknown" in context_text:
        return "UNKNOWN", "a missing material pathogen context prevents a defensible transfer judgment"

    general_or_physical = any(
        species.startswith("GENERAL_") or species == "CONTEXT_INDEPENDENT_POND_PROCESS"
        for species in claim_species
    )
    if general_or_physical and "pond" in claim.culture_system.lower():
        return "APPLICABLE", "context-compatible general pond or physical water-process claim"

    target_coverage = claim_species.intersection(target_species)
    if target_coverage and target_coverage != target_species:
        return "PARTIALLY_APPLICABLE", "the evidence covers only one member of the target species pair"

    partial_context = any(
        token in context_text
        for token in ("laboratory", "respirometer", "fingerling", "fry", "larval", "juvenile", "broodstock")
    )
    if partial_context:
        return "PARTIALLY_APPLICABLE", "laboratory or life-stage specificity limits transfer to unknown-stage production ponds"

    if target_species.issubset(claim_species) and "pond" in claim.culture_system.lower():
        return "APPLICABLE", "both target species and the compatible pond context are explicit"

    if target_species.issubset(claim_species):
        return "PARTIALLY_APPLICABLE", "species match but remaining system or exposure context is only partially compatible"

    return "UNKNOWN", "material context is insufficient for a deterministic applicability judgment"


def applicability_diagnostic(
    corpus: KnowledgeCorpus,
    target_context: Mapping[str, Any] = TARGET_CONTEXT,
) -> dict[str, Any]:
    gold_counts = Counter(claim.gold_applicability for claim in corpus.claims)
    confusion: dict[str, Counter[str]] = defaultdict(Counter)
    records: list[dict[str, Any]] = []
    for claim in corpus.claims:
        predicted, basis = deterministic_applicability(claim, target_context)
        confusion[claim.gold_applicability][predicted] += 1
        records.append(
            {
                "claim_id": claim.claim_id,
                "gold": claim.gold_applicability,
                "predicted": predicted,
                "correct": predicted == claim.gold_applicability,
                "rule_basis": basis,
            }
        )
    correct = sum(record["correct"] for record in records)
    return {
        "role": "KNOWLEDGE_COMPONENT_DIAGNOSTIC_ONLY",
        "rule_version": APPLICABILITY_RULE_VERSION,
        "pair_count": len(records),
        "correct_count": correct,
        "accuracy": correct / len(records) if records else None,
        "gold_class_counts": {label: gold_counts[label] for label in APPLICABILITY_CLASSES},
        "confusion": {
            gold: {predicted: confusion[gold][predicted] for predicted in APPLICABILITY_CLASSES}
            for gold in APPLICABILITY_CLASSES
        },
        "gold_vector_hash": sha256_canonical(
            [{"claim_id": claim.claim_id, "expected_applicability": claim.gold_applicability} for claim in corpus.claims]
        ),
        "records": records,
        "self_proving": False,
        "gold_source": "independently frozen corpus fields",
    }


def assert_model_visible_claim_projection(claims: Iterable[KnowledgeClaim]) -> None:
    forbidden = {"gold_applicability", "gold_applicability_basis", "knowledge_evidence_hash"}
    for claim in claims:
        visible = claim.model_visible()
        if set(visible) != set(MODEL_VISIBLE_CLAIM_FIELDS) or forbidden.intersection(visible):
            raise RuntimeError("STAGE5_GOLD_APPLICABILITY_MODEL_VISIBLE")
        serialized = canonical_json(visible)
        if claim.gold_applicability_basis in serialized:
            raise RuntimeError("STAGE5_GOLD_APPLICABILITY_BASIS_LEAK")
