from __future__ import annotations

import json
import tempfile
import unittest
from collections import Counter
from dataclasses import asdict, replace
from pathlib import Path
from unittest.mock import patch

from aquareason import stage5_cases
from aquareason.data import FWIDataset
from aquareason.evidence import sha256_canonical
from aquareason.knowledge import (
    APPLICABILITY_CLASSES,
    CORPUS_PATH,
    TARGET_CONTEXT,
    applicability_diagnostic,
    corpus_hash_from_material,
    deterministic_applicability,
    expected_claim_hash,
    load_knowledge_corpus,
)
from aquareason.stage5_cases import (
    CASE_LEVEL_KNOWLEDGE_GOLD_BY_SOURCE_STAGE4_CASE_ID,
    STAGE5_CASE_SET_VERSION,
    Stage5CaseBuilder,
    _knowledge_material,
    summarize_case_coverage,
)
from aquareason.stage5_retrieval import (
    BM25_B,
    BM25_K1,
    RETRIEVAL_PROTOCOL_HASH,
    TOP_K,
    DeterministicBM25,
    build_query_material,
    retrieve,
)


REPO_ROOT = Path(__file__).resolve().parents[2]
DATASET_ROOT = REPO_ROOT / "inputs/aquareason_stage2_fwi/Data-Campaign-Data"


class Stage5KnowledgeRetrievalTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.corpus = load_knowledge_corpus()
        cls.dataset = FWIDataset.load(DATASET_ROOT)
        cls.built = Stage5CaseBuilder(cls.dataset, cls.corpus).build()

    def test_verified_corpus_counts_locators_and_variable_coverage(self) -> None:
        self.assertEqual(len(self.corpus.sources), 8)
        self.assertEqual(len(self.corpus.claims), 22)
        self.assertEqual(Counter(claim.variable for claim in self.corpus.claims), {"DO": 8, "pH": 6, "temperature": 8})
        self.assertTrue(all(claim.locator and claim.knowledge_evidence_hash == expected_claim_hash(claim.to_dict()) for claim in self.corpus.claims))

    def test_applicability_gold_vector_is_independent_and_exact(self) -> None:
        diagnostic = applicability_diagnostic(self.corpus)
        self.assertEqual(diagnostic["accuracy"], 1.0)
        self.assertFalse(diagnostic["self_proving"])
        self.assertEqual(diagnostic["gold_class_counts"], {"APPLICABLE": 9, "PARTIALLY_APPLICABLE": 8, "INAPPLICABLE": 3, "UNKNOWN": 2})
        claim = self.corpus.claims[0]
        predicted = deterministic_applicability(claim, TARGET_CONTEXT)
        altered_gold = replace(claim, gold_applicability=next(label for label in APPLICABILITY_CLASSES if label != claim.gold_applicability))
        self.assertEqual(deterministic_applicability(altered_gold, TARGET_CONTEXT), predicted)

    def test_all_applicability_rule_branches_are_present(self) -> None:
        predicted = Counter(deterministic_applicability(claim, TARGET_CONTEXT)[0] for claim in self.corpus.claims)
        self.assertEqual(predicted, {"APPLICABLE": 9, "PARTIALLY_APPLICABLE": 8, "INAPPLICABLE": 3, "UNKNOWN": 2})

    def test_corpus_and_claim_mutation_change_hashes(self) -> None:
        material = json.loads(CORPUS_PATH.read_text(encoding="utf-8"))
        original_corpus_hash = corpus_hash_from_material(material)
        original_claim_hash = expected_claim_hash(material["claims"][0])
        material["claims"][0]["claim"] += " mutation"
        self.assertNotEqual(corpus_hash_from_material(material), original_corpus_hash)
        self.assertNotEqual(expected_claim_hash(material["claims"][0]), original_claim_hash)

    def test_tampered_persisted_claim_hash_fails_closed(self) -> None:
        material = json.loads(CORPUS_PATH.read_text(encoding="utf-8"))
        material["claims"][0]["claim"] += " tampered"
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp) / "corpus.json"
            path.write_text(json.dumps(material), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "STAGE5_CLAIM_HASH_MISMATCH"):
                load_knowledge_corpus(path)

    def test_stage5_case_selection_is_balanced_and_performance_independent(self) -> None:
        coverage = summarize_case_coverage(self.built.cases)
        self.assertEqual(coverage["case_count"], 24)
        self.assertEqual(coverage["task_coverage"], {"T1_TREND": 6, "T2_CHANGE_POINT": 6, "T3_OBSERVATION_ANOMALY": 6, "T4_SENSOR_SUSPECT": 6})
        self.assertEqual(coverage["variable_coverage"], {"DO": 8, "pH": 8, "temperature": 8})
        self.assertEqual(coverage["unique_source_stage4_case_ids"], 24)
        self.assertFalse(self.built.case_manifest["stage4_performance_used_for_selection"])

    def test_source_stage4_case_identities_are_unchanged(self) -> None:
        self.assertEqual(
            tuple(case.public.source_stage4_case_id for case in self.built.cases),
            (
                "s4bv_054397cde801fdd8d8bf", "s4bv_e077c5809c06da4d824f",
                "s4bv_1330ba4b10e1128a47b1", "s4bv_39cdf587eef82578aed4",
                "s4bv_d4429e53cfb1d2756537", "s4bv_d6b1c9bb30b3ebe75b91",
                "s4bv_2044aa4ee11b7700a44f", "s4bv_970383a9e1f85747a85e",
                "s4bv_18c801a5a058e72d8ac0", "s4bv_23e01796657388771ee0",
                "s4bv_b76329f2e53ec3a28645", "s4bv_c20957b38fb268815cf9",
                "s4bv_163fcfe3e05c33df6ca2", "s4bv_93ab8a2c113e0150d003",
                "s4bv_a5e3fd0141459c7fa144", "s4bv_b49e190e9d1476859d41",
                "s4bv_4ace01dd991442a98c5b", "s4bv_5aa5bc6dd6e4d6dc8565",
                "s4bv_7559702bab0f625d80a1", "s4bv_80a07ded40eb121af3a8",
                "s4bv_18ef73c2d15a239bc47a", "s4bv_4319dd441e550be7589a",
                "s4bv_02720c07b5ca5013844e", "s4bv_9813ec2f8af480f56b4a",
            ),
        )

    def test_neutral_public_material_and_formal_case_level_gold_generators(self) -> None:
        case = self.built.cases[0]
        topic, question = _knowledge_material(
            case.public.task_type,
            case.public.variable,
            TARGET_CONTEXT,
        )
        self.assertEqual(topic, case.public.knowledge_topic)
        self.assertEqual(question, case.public.knowledge_question)
        for removed in (
            "KNOWLEDGE_CONCLUSION_BY_TASK_VARIABLE",
            "APPLICABLE_SUPPORT_BY_VARIABLE",
            "PARTIAL_SUPPORT_BY_VARIABLE",
            "_support_sets",
        ):
            self.assertFalse(hasattr(stage5_cases, removed))
        self.assertEqual(STAGE5_CASE_SET_VERSION, "stage5_bounded_knowledge_v1_2")

    def test_hidden_conclusion_change_does_not_change_public_or_retrieval_query_material(self) -> None:
        case = self.built.cases[0]
        changed_conclusion = next(
            value
            for value in ("SUPPORTED", "PARTIALLY_SUPPORTED", "INSUFFICIENT_EVIDENCE")
            if value != case.hidden.expected_knowledge_conclusion
        )
        altered = replace(
            case,
            hidden=replace(case.hidden, expected_knowledge_conclusion=changed_conclusion),
        )
        self.assertEqual(altered.public.knowledge_topic, case.public.knowledge_topic)
        self.assertEqual(altered.public.knowledge_question, case.public.knowledge_question)
        self.assertEqual(altered.public.knowledge_proposition, case.public.knowledge_proposition)
        self.assertEqual(build_query_material(altered.public), build_query_material(case.public))

    def test_case_level_gold_exact_distribution_support_sets_and_public_propositions(self) -> None:
        material = {
            key: asdict(value)
            for key, value in sorted(CASE_LEVEL_KNOWLEDGE_GOLD_BY_SOURCE_STAGE4_CASE_ID.items())
        }
        self.assertEqual(
            sha256_canonical(material),
            "9ce9e7aaee2296ebd0186e5a3cf7eff00394573d430cb3e7884ec1648eafce05",
        )
        self.assertEqual(len(material), 24)
        self.assertEqual(
            set(material),
            {case.public.source_stage4_case_id for case in self.built.cases},
        )
        self.assertTrue(all(case.public.knowledge_proposition.strip() for case in self.built.cases))
        self.assertTrue(all(not case.hidden.acceptable_support_claim_ids for case in self.built.cases))
        partial = Counter(case.hidden.partial_support_claim_ids for case in self.built.cases)
        self.assertEqual(
            partial,
            {(): 16, ("KFS03",): 4, ("KFS11",): 3, ("KFS16",): 1},
        )
        for case in self.built.cases:
            authority = CASE_LEVEL_KNOWLEDGE_GOLD_BY_SOURCE_STAGE4_CASE_ID[
                case.public.source_stage4_case_id
            ]
            self.assertEqual(case.public.knowledge_proposition, authority.knowledge_proposition)
            self.assertEqual(case.hidden.expected_knowledge_conclusion, authority.expected_knowledge_conclusion)
            self.assertEqual(case.hidden.acceptable_support_claim_ids, authority.acceptable_support_claim_ids)
            self.assertEqual(case.hidden.partial_support_claim_ids, authority.partial_support_claim_ids)

    def test_retrieval_is_not_used_to_define_corrected_gold(self) -> None:
        with patch("aquareason.stage5_retrieval.retrieve", side_effect=AssertionError("retrieval must not run")):
            rebuilt = Stage5CaseBuilder(self.dataset, self.corpus).build()
        self.assertEqual(
            [case.hidden.to_dict() for case in rebuilt.cases],
            [case.hidden.to_dict() for case in self.built.cases],
        )

    def test_case_id_and_manifest_are_deterministic(self) -> None:
        second = Stage5CaseBuilder(self.dataset, self.corpus).build()
        self.assertEqual(self.built.case_manifest, second.case_manifest)
        self.assertEqual([case.public.stage5_case_id for case in self.built.cases], [case.public.stage5_case_id for case in second.cases])

    def test_frozen_knowledge_distribution_has_nontrivial_negative_surface(self) -> None:
        coverage = summarize_case_coverage(self.built.cases)
        self.assertEqual(coverage["knowledge_conclusion_distribution"], {"INSUFFICIENT_EVIDENCE": 16, "PARTIALLY_SUPPORTED": 8})
        self.assertEqual(coverage["non_fully_supported_rate"], 1.0)

    def test_bm25_is_deterministic_and_ties_use_claim_id_ascending(self) -> None:
        original = self.corpus.claims[0]
        claims = (replace(original, claim_id="ZZZ"), replace(original, claim_id="AAA"))
        ranked = DeterministicBM25(claims).score("term absent from both")
        self.assertEqual([claim_id for claim_id, _ in ranked], ["AAA", "ZZZ"])
        self.assertEqual(ranked, DeterministicBM25(tuple(reversed(claims))).score("term absent from both"))

    def test_retrieval_uses_only_public_query_allowlist_and_is_frozen(self) -> None:
        case = self.built.cases[0]
        query = build_query_material(case.public)
        self.assertEqual(set(query), {"variable", "knowledge_topic", "target_species", "culture_system", "knowledge_question"})
        result = retrieve(self.corpus, case.public)
        self.assertEqual(len(result.claim_ids), TOP_K)
        self.assertEqual(result, retrieve(self.corpus, case.public))
        self.assertEqual((BM25_K1, BM25_B), (1.5, 0.75))
        self.assertEqual(result.retrieval_protocol_hash, RETRIEVAL_PROTOCOL_HASH)


if __name__ == "__main__":
    unittest.main()
