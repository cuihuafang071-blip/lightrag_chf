"""Deterministic 24-case Stage 5 view over the frozen Stage 4 case set."""

from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import asdict, dataclass
from typing import Any, Iterable, Mapping

from .benchmark import assert_no_hidden_gold
from .data import FWIDataset
from .evidence import sha256_canonical
from .knowledge import CORPUS_VERSION, TARGET_CONTEXT, KnowledgeCorpus
from .stage4_cases import Stage4Case, Stage4CaseBuilder
from .stage4_protocol import prompt_template_hashes as stage4_prompt_template_hashes
from .stage5_retrieval import RETRIEVAL_PROTOCOL_HASH, RETRIEVAL_PROTOCOL_VERSION

STAGE5_CASE_SET_VERSION = "stage5_bounded_knowledge_v1_2"
STAGE5_BUILDER_VERSION = "stage5_builder_v1"
TARGET_CASE_COUNT = 24
TARGET_PER_TASK = 6
TARGET_PER_VARIABLE = 8

INAPPLICABLE_BY_VARIABLE = {
    "DO": ("KFS08",),
    "pH": ("KFS13", "KFS14"),
    "temperature": (),
}


@dataclass(frozen=True)
class FrozenCaseLevelKnowledgeGold:
    knowledge_proposition: str
    expected_knowledge_conclusion: str
    acceptable_support_claim_ids: tuple[str, ...]
    partial_support_claim_ids: tuple[str, ...]


CASE_LEVEL_KNOWLEDGE_GOLD_BY_SOURCE_STAGE4_CASE_ID: dict[str, FrozenCaseLevelKnowledgeGold] = {
    "s4bv_054397cde801fdd8d8bf": FrozenCaseLevelKnowledgeGold(
        "The observed 2.75-hour DO increase admits a bounded non-causal pond-domain interpretation for Rohu/Catla culture.",
        "PARTIALLY_SUPPORTED", (), ("KFS03",),
    ),
    "s4bv_e077c5809c06da4d824f": FrozenCaseLevelKnowledgeGold(
        "The observed 2.75-hour DO decrease admits a bounded non-causal pond-domain interpretation for Rohu/Catla culture.",
        "PARTIALLY_SUPPORTED", (), ("KFS03",),
    ),
    "s4bv_1330ba4b10e1128a47b1": FrozenCaseLevelKnowledgeGold(
        "A one-observation pH window supplies no temporal pattern for a case-level domain interpretation.",
        "INSUFFICIENT_EVIDENCE", (), (),
    ),
    "s4bv_39cdf587eef82578aed4": FrozenCaseLevelKnowledgeGold(
        "The observed small overnight pH decrease admits a bounded non-causal pond-domain interpretation for Rohu/Catla culture.",
        "PARTIALLY_SUPPORTED", (), ("KFS11",),
    ),
    "s4bv_d4429e53cfb1d2756537": FrozenCaseLevelKnowledgeGold(
        "Conflicting same-timestamp temperature records prevent a single trend proposition; biological claims cannot resolve the record conflict.",
        "INSUFFICIENT_EVIDENCE", (), (),
    ),
    "s4bv_d6b1c9bb30b3ebe75b91": FrozenCaseLevelKnowledgeGold(
        "The observed 2.75-hour temperature decrease admits a bounded non-causal pond-domain interpretation for Rohu/Catla culture.",
        "PARTIALLY_SUPPORTED", (), ("KFS16",),
    ),
    "s4bv_2044aa4ee11b7700a44f": FrozenCaseLevelKnowledgeGold(
        "The absence of an operational DO mean shift in this 2.75-hour window admits a bounded non-causal pond-domain interpretation.",
        "PARTIALLY_SUPPORTED", (), ("KFS03",),
    ),
    "s4bv_970383a9e1f85747a85e": FrozenCaseLevelKnowledgeGold(
        "The detected overnight downward DO mean shift admits a bounded non-causal pond-domain interpretation without assigning a case-specific cause.",
        "PARTIALLY_SUPPORTED", (), ("KFS03",),
    ),
    "s4bv_18c801a5a058e72d8ac0": FrozenCaseLevelKnowledgeGold(
        "The absence of an operational pH mean shift in this overnight window admits a bounded non-causal pond-domain interpretation.",
        "PARTIALLY_SUPPORTED", (), ("KFS11",),
    ),
    "s4bv_23e01796657388771ee0": FrozenCaseLevelKnowledgeGold(
        "The absence of an operational pH mean shift in this overnight window admits a bounded non-causal pond-domain interpretation.",
        "PARTIALLY_SUPPORTED", (), ("KFS11",),
    ),
    "s4bv_b76329f2e53ec3a28645": FrozenCaseLevelKnowledgeGold(
        "The absence of an operational temperature mean shift in this 2.75-hour window has case-specific support in the frozen corpus.",
        "INSUFFICIENT_EVIDENCE", (), (),
    ),
    "s4bv_c20957b38fb268815cf9": FrozenCaseLevelKnowledgeGold(
        "The absence of an operational temperature mean shift in this overnight window has case-specific support in the frozen corpus.",
        "INSUFFICIENT_EVIDENCE", (), (),
    ),
    "s4bv_163fcfe3e05c33df6ca2": FrozenCaseLevelKnowledgeGold(
        "The recorded DO jump flag is an observation anomaly; the knowledge proposition concerns evidence about that recorded anomaly, not biological harm.",
        "INSUFFICIENT_EVIDENCE", (), (),
    ),
    "s4bv_93ab8a2c113e0150d003": FrozenCaseLevelKnowledgeGold(
        "The recorded timestamp-gap flag is an observation anomaly; the knowledge proposition concerns evidence about the gap, not DO biology.",
        "INSUFFICIENT_EVIDENCE", (), (),
    ),
    "s4bv_a5e3fd0141459c7fa144": FrozenCaseLevelKnowledgeGold(
        "The duplicated timestamp-gap evidence is an observation anomaly; the proposition concerns record continuity, not pH effects.",
        "INSUFFICIENT_EVIDENCE", (), (),
    ),
    "s4bv_b49e190e9d1476859d41": FrozenCaseLevelKnowledgeGold(
        "The two-hour timestamp-gap evidence is an observation anomaly; the proposition concerns record continuity, not pH effects.",
        "INSUFFICIENT_EVIDENCE", (), (),
    ),
    "s4bv_4ace01dd991442a98c5b": FrozenCaseLevelKnowledgeGold(
        "The recorded timestamp-gap flag is an observation anomaly; the proposition concerns record continuity, not thermal physiology.",
        "INSUFFICIENT_EVIDENCE", (), (),
    ),
    "s4bv_5aa5bc6dd6e4d6dc8565": FrozenCaseLevelKnowledgeGold(
        "The duplicated timestamp-gap evidence is an observation anomaly; the proposition concerns record continuity, not thermal biology.",
        "INSUFFICIENT_EVIDENCE", (), (),
    ),
    "s4bv_7559702bab0f625d80a1": FrozenCaseLevelKnowledgeGold(
        "The record supports rechecking DO reliability; the knowledge proposition asks whether the corpus contains DO measurement/sensor reliability evidence.",
        "INSUFFICIENT_EVIDENCE", (), (),
    ),
    "s4bv_80a07ded40eb121af3a8": FrozenCaseLevelKnowledgeGold(
        "The zero/QC record supports rechecking DO reliability; the knowledge proposition asks for independent measurement/sensor reliability evidence.",
        "INSUFFICIENT_EVIDENCE", (), (),
    ),
    "s4bv_18ef73c2d15a239bc47a": FrozenCaseLevelKnowledgeGold(
        "The record supports rechecking pH reliability; the knowledge proposition asks whether the corpus contains pH measurement/sensor reliability evidence.",
        "INSUFFICIENT_EVIDENCE", (), (),
    ),
    "s4bv_4319dd441e550be7589a": FrozenCaseLevelKnowledgeGold(
        "The zero/out-of-range record supports rechecking pH reliability; the knowledge proposition asks for independent sensor/reliability evidence.",
        "INSUFFICIENT_EVIDENCE", (), (),
    ),
    "s4bv_02720c07b5ca5013844e": FrozenCaseLevelKnowledgeGold(
        "The zero artifact supports rechecking temperature reliability; the knowledge proposition asks whether the corpus contains temperature sensor/reliability evidence.",
        "INSUFFICIENT_EVIDENCE", (), (),
    ),
    "s4bv_9813ec2f8af480f56b4a": FrozenCaseLevelKnowledgeGold(
        "The recorded calibration context supports rechecking temperature reliability; the knowledge proposition asks for independent sensor/reliability evidence.",
        "INSUFFICIENT_EVIDENCE", (), (),
    ),
}


@dataclass(frozen=True)
class Stage5PublicCase:
    stage5_case_id: str
    source_stage4_case_id: str
    task_type: str
    variable: str
    question: str
    temporal_question: str
    knowledge_question: str
    knowledge_proposition: str
    knowledge_required: bool
    knowledge_topic: str
    target_context: dict[str, Any]
    observation_payload: dict[str, Any]

    def to_dict(self) -> dict[str, Any]:
        payload = asdict(self)
        assert_no_hidden_gold(payload)
        return payload


@dataclass(frozen=True)
class Stage5HiddenGold:
    expected_temporal_result: dict[str, Any]
    expected_analysis_status: str
    knowledge_topic: str
    expected_knowledge_conclusion: str
    acceptable_support_claim_ids: tuple[str, ...]
    partial_support_claim_ids: tuple[str, ...]
    inapplicable_claim_ids: tuple[str, ...]
    retrieval_expected_contains_support: bool
    hidden_gold_hash: str

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class Stage5Case:
    public: Stage5PublicCase
    hidden: Stage5HiddenGold
    source_case: Stage4Case

    def model_visible_payload(self) -> dict[str, Any]:
        return self.public.to_dict()


@dataclass(frozen=True)
class BuiltStage5CaseSet:
    cases: tuple[Stage5Case, ...]
    windows: dict[str, Any]
    case_manifest: dict[str, Any]
    source_stage4_case_set_hash: str


def _observation_payload(source: Stage4Case) -> dict[str, Any]:
    public = source.public
    return {
        "pond_id": public.pond_id,
        "window_id": public.window_id,
        "variable": public.variable,
        "unit": public.unit,
        "start_timestamp": public.start_timestamp,
        "end_timestamp": public.end_timestamp,
        "observations": list(public.observations),
        "support_event_context": list(public.support_event_context),
    }


def _knowledge_material(
    task_type: str,
    variable: str,
    target_context: Mapping[str, Any] = TARGET_CONTEXT,
) -> tuple[str, str]:
    species = " and ".join(target_context["species_common_names"])
    culture_system = target_context["culture_system"]
    if task_type in {"T1_TREND", "T2_CHANGE_POINT"}:
        topic = (
            f"evidence relevant to bounded {variable} temporal interpretation "
            f"in {species} {culture_system}"
        )
    elif task_type == "T3_OBSERVATION_ANOMALY":
        topic = (
            f"evidence relevant to interpreting a recorded {variable} observation anomaly "
            f"in {species} {culture_system}"
        )
    elif task_type == "T4_SENSOR_SUSPECT":
        topic = (
            f"evidence relevant to interpreting {variable} measurement reliability "
            f"in {species} {culture_system}"
        )
    else:
        raise ValueError(f"UNKNOWN_STAGE5_TASK_TYPE:{task_type}")
    question = (
        f"For the frozen {species} {culture_system} context, is the bounded {variable} interpretation "
        "supported, partially supported, or left with insufficient evidence by traceable claims?"
    )
    return topic, question


def _selected_stage4_cases(cases: Iterable[Stage4Case]) -> tuple[Stage4Case, ...]:
    cells: dict[tuple[str, str], list[Stage4Case]] = defaultdict(list)
    for case in cases:
        cells[(case.public.task_type, case.public.variable)].append(case)
    selected: list[Stage4Case] = []
    for cell in sorted(cells):
        ordered = sorted(cells[cell], key=lambda case: case.public.case_id)
        expected_input = 2 if cell[1] == "temperature" else 3
        if len(ordered) != expected_input:
            raise RuntimeError(f"STAGE5_STAGE4_CELL_CARDINALITY_MISMATCH:{cell}:{len(ordered)}")
        selected.extend(ordered[:2])
    return tuple(sorted(selected, key=lambda case: (case.public.task_type, case.public.variable, case.public.case_id)))


class Stage5CaseBuilder:
    def __init__(self, dataset: FWIDataset, corpus: KnowledgeCorpus) -> None:
        self.dataset = dataset
        self.corpus = corpus

    def build(self, *, prompt_hashes: Mapping[str, str] | None = None) -> BuiltStage5CaseSet:
        stage4 = Stage4CaseBuilder(self.dataset).build(prompt_hashes=stage4_prompt_template_hashes())
        selected = _selected_stage4_cases(stage4.cases)
        selected_source_ids = {case.public.case_id for case in selected}
        if selected_source_ids != set(CASE_LEVEL_KNOWLEDGE_GOLD_BY_SOURCE_STAGE4_CASE_ID):
            raise RuntimeError("STAGE5_CASE_LEVEL_GOLD_SOURCE_IDENTITIES_MISMATCH")
        corpus_ids = set(self.corpus.claims_by_id)
        cases: list[Stage5Case] = []
        windows: dict[str, Any] = {}
        for source in selected:
            task = source.public.task_type
            variable = source.public.variable
            case_gold = CASE_LEVEL_KNOWLEDGE_GOLD_BY_SOURCE_STAGE4_CASE_ID[source.public.case_id]
            topic, knowledge_question = _knowledge_material(task, variable, TARGET_CONTEXT)
            question = f"{source.public.question} {knowledge_question}"
            identity = {
                "stage5_case_set_version": STAGE5_CASE_SET_VERSION,
                "source_stage4_case_id": source.public.case_id,
                "knowledge_proposition": case_gold.knowledge_proposition,
                "knowledge_topic": topic,
                "knowledge_question": knowledge_question,
                "target_context": TARGET_CONTEXT,
                "corpus_version": CORPUS_VERSION,
                "retrieval_protocol_version": RETRIEVAL_PROTOCOL_VERSION,
            }
            case_id = f"s5ke_{sha256_canonical(identity)[:20]}"
            public = Stage5PublicCase(
                stage5_case_id=case_id,
                source_stage4_case_id=source.public.case_id,
                task_type=task,
                variable=variable,
                question=question,
                temporal_question=source.public.question,
                knowledge_question=knowledge_question,
                knowledge_proposition=case_gold.knowledge_proposition,
                knowledge_required=True,
                knowledge_topic=topic,
                target_context=dict(TARGET_CONTEXT),
                observation_payload=_observation_payload(source),
            )
            acceptable = case_gold.acceptable_support_claim_ids
            partial = case_gold.partial_support_claim_ids
            inapplicable = INAPPLICABLE_BY_VARIABLE[variable]
            referenced = set(acceptable).union(partial, inapplicable)
            if not referenced.issubset(corpus_ids):
                raise RuntimeError("STAGE5_CASE_GOLD_REFERENCES_UNKNOWN_CLAIM")
            hidden_material = {
                "expected_temporal_result": source.hidden.expected_final_result,
                "expected_analysis_status": source.hidden.expected_analysis_status,
                "knowledge_topic": topic,
                "expected_knowledge_conclusion": case_gold.expected_knowledge_conclusion,
                "acceptable_support_claim_ids": list(acceptable),
                "partial_support_claim_ids": list(partial),
                "inapplicable_claim_ids": list(inapplicable),
                "retrieval_expected_contains_support": bool(acceptable or partial),
            }
            hidden = Stage5HiddenGold(
                expected_temporal_result=source.hidden.expected_final_result,
                expected_analysis_status=source.hidden.expected_analysis_status,
                knowledge_topic=topic,
                expected_knowledge_conclusion=case_gold.expected_knowledge_conclusion,
                acceptable_support_claim_ids=acceptable,
                partial_support_claim_ids=partial,
                inapplicable_claim_ids=inapplicable,
                retrieval_expected_contains_support=bool(acceptable or partial),
                hidden_gold_hash=sha256_canonical(hidden_material),
            )
            case = Stage5Case(public, hidden, source)
            assert_no_hidden_gold(case.model_visible_payload())
            cases.append(case)
            windows[case_id] = stage4.windows[source.public.case_id]

        coverage = summarize_case_coverage(cases)
        if len(cases) != TARGET_CASE_COUNT or coverage["task_coverage"] != {task: TARGET_PER_TASK for task in sorted(coverage["task_coverage"])}:
            raise RuntimeError("STAGE5_CASE_COUNT_OR_TASK_BALANCE_FAILED")
        if coverage["variable_coverage"] != {variable: TARGET_PER_VARIABLE for variable in ("DO", "pH", "temperature")}:
            raise RuntimeError("STAGE5_VARIABLE_BALANCE_FAILED")
        manifest_base = {
            "stage5_case_set_version": STAGE5_CASE_SET_VERSION,
            "stage5_builder_version": STAGE5_BUILDER_VERSION,
            "case_count": len(cases),
            "cases": [
                {
                    "stage5_case_id": case.public.stage5_case_id,
                    "source_stage4_case_id": case.public.source_stage4_case_id,
                    "task_type": case.public.task_type,
                    "variable": case.public.variable,
                    "public_case_hash": sha256_canonical(case.public.to_dict()),
                    "hidden_gold_hash": case.hidden.hidden_gold_hash,
                }
                for case in cases
            ],
            "source_stage4_case_set_hash": stage4.case_manifest["case_set_hash"],
            "corpus_version": self.corpus.corpus_version,
            "corpus_hash": self.corpus.corpus_hash,
            "retrieval_protocol_hash": RETRIEVAL_PROTOCOL_HASH,
            "prompt_template_hashes": dict(sorted((prompt_hashes or {}).items())),
            "selection_rule": "first two case_id ascending in each frozen Stage4 task-variable cell",
            "stage4_performance_used_for_selection": False,
            "benchmark_status": "STAGE5_BOUNDED_DEV_LIKE_COMPONENT_CASE_SET",
            "formal_dev": False,
            "formal_test": False,
            "formal_benchmark": False,
            "rights_scope": "LOCAL_INTERNAL_ONLY",
        }
        manifest = {**manifest_base, "case_set_hash": sha256_canonical(manifest_base)}
        return BuiltStage5CaseSet(tuple(cases), windows, manifest, stage4.case_manifest["case_set_hash"])


def summarize_case_coverage(cases: Iterable[Stage5Case]) -> dict[str, Any]:
    materialized = tuple(cases)
    conclusions = Counter(case.hidden.expected_knowledge_conclusion for case in materialized)
    return {
        "case_count": len(materialized),
        "task_coverage": dict(sorted(Counter(case.public.task_type for case in materialized).items())),
        "variable_coverage": dict(sorted(Counter(case.public.variable for case in materialized).items())),
        "task_variable_coverage": {
            task: dict(sorted(Counter(case.public.variable for case in materialized if case.public.task_type == task).items()))
            for task in sorted({case.public.task_type for case in materialized})
        },
        "knowledge_conclusion_distribution": dict(sorted(conclusions.items())),
        "non_fully_supported_count": len(materialized) - conclusions["SUPPORTED"],
        "non_fully_supported_rate": (len(materialized) - conclusions["SUPPORTED"]) / len(materialized) if materialized else None,
        "unique_source_stage4_case_ids": len({case.public.source_stage4_case_id for case in materialized}),
    }
