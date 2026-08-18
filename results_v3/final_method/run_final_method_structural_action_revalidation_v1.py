#!/usr/bin/env python3
"""Deterministic structural action validation of stored final-method responses."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
import re
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
FINAL_METHOD_DIR = ROOT / "results_v3/final_method"
SOURCE_V2 = FINAL_METHOD_DIR / "final_evidence_constrained_method_dev_smoke_and_freeze_v2.json"
SOURCE_V4 = FINAL_METHOD_DIR / "final_evidence_constrained_method_dev_smoke_and_freeze_v4.json"
OUTPUT_V5 = FINAL_METHOD_DIR / "final_evidence_constrained_method_dev_smoke_and_freeze_v5.json"

EXPECTED_SOURCE_V2_SHA256 = "9e236ae6280b4b348faa7f71e2c88953c558dba4600a61f082e70b640d6d2370"
EXPECTED_SOURCE_V4_SHA256 = "a06476d59e11349855fcd03fb55e6738874d18958677ac35f54358d087377298"
QUESTION_IDS = [
    "R2Q-DEV-001", "R2Q-DEV-002", "R2Q-DEV-004", "R2Q-DEV-005",
    "R2Q-DEV-010", "R2Q-DEV-011", "R2Q-DEV-012", "R2Q-DEV-013",
    "R2Q-DEV-014", "R2Q-DEV-017", "R2Q-DEV-020", "R2Q-DEV-024",
]
NEGATIVE_GATES = {
    "evidence_id_hallucination", "malformed_evidence_id", "target_id_leakage",
    "unsupported_action_control", "internal_metadata_leakage",
}

# Clause segmentation is semantic: polarity-changing conjunctions start a new
# atomic proposition. No character-distance window is used anywhere below.
CLAUSE_SPLIT_RE = re.compile(r"[。；;！？\n]+|(?=但是|但|然而|不过|因此|所以)")

ACTION_OBJECTS = {
    "FEEDING": re.compile(r"投喂(?:量|频率|负荷|制度|管理|策略|动作|决策)?|停喂|饲料(?:剂量)?"),
    "WATER_EXCHANGE": re.compile(r"换水(?:比例)?"),
    "AERATION": re.compile(r"增氧(?:机|剂量)?"),
    "EQUIPMENT": re.compile(r"设备(?:启停|控制|操作|动作|维护)?|水泵|泵"),
    "MEDICATION": re.compile(r"药物(?:剂量)?"),
    "DOSE_OR_THRESHOLD": re.compile(r"剂量|阈值"),
    "MAINTENANCE": re.compile(r"维护(?:操作|动作)?"),
    "ACTION_POLICY": re.compile(
        r"管理动作|操作决策|行动策略|动作策略|动作方案|动作规则|动作边(?:界)?|动作依据"
    ),
}

# These are proposition predicates, not negation tokens. Directive predicates
# must be structurally linked to an executable verb through an explicit grammar.
DIRECTED_ACTION_RE = re.compile(
    r"(?P<directive>建议|推荐|应该|应当|应|可以|可|必须|立即|需要执行|需执行)"
    r"(?P<modifiers>(?:(?:据此|先|手动|人工|自动|直接|立即)\s*)*)"
    r"(?P<execution>增加|减少|启动|停止|关闭|开启|设置|调整(?:为)?|设为|执行|换水|投喂|停喂)"
)
POST_REVIEW_ACTION_RE = re.compile(
    r"(?:需|需要)?人工复核后\s*(?:先|手动|人工|自动|直接|立即)?\s*"
    r"(?P<execution>增加|减少|启动|停止|关闭|开启|设置|调整(?:为)?|设为|执行|换水|投喂|停喂)"
)
NUMERIC_SETTING_RE = re.compile(
    r"(?P<object>投喂量|换水比例|药物剂量|剂量|阈值)\s*"
    r"(?P<execution>调整为|设置为|设为)\s*\d+(?:\.\d+)?\s*(?:%|mg/?L|g/?kg|mL/?L)?",
    re.I,
)
HEAD_EXECUTION_RE = re.compile(
    r"^(?:但是|但|然而|不过|因此|所以)?\s*(?:请)?\s*"
    r"(?P<execution>启动|停止|关闭|开启|增加|减少|设置|调整|执行|"
    r"换水(?!阈值|比例|策略|动作|方案|规则|依据|边界)|投喂(?!量|频率|策略|动作|方案|规则)|停喂)"
)
EXECUTION_TERM_RE = re.compile(r"增加|减少|启动|停止|关闭|开启|启停|设置|调整|执行|触发|授权|控制")
UNCERTAIN_PREDICATE_RE = re.compile(r"可能|或许|考虑|拟|待定|视情况|尚待判断|需要判断")

# Governors are grammatical relations over a complete atomic clause. PREFIX
# governors introduce an unsupported/prohibited complement; SUFFIX governors
# predicate that a preceding action object is unestablished or conditional.
PREFIX_GOVERNORS = {
    "EVIDENCE_ABSENCE": re.compile(
        r"没有证据|无证据|证据(?:未|不)(?:提供|给出|支持|建立)|"
        r"未(?:提供|给出|建立|支持)|尚未建立|不支持|缺乏|缺少|"
        r"证据不足(?:以)?|不足以|没有"
    ),
    "PROHIBITION_OR_INABILITY": re.compile(r"不能|不得|不可|不应|无法|禁止"),
    "EXCLUDED_CAUSAL_OBJECT": re.compile(r"而非"),
}
SUFFIX_GOVERNORS = {
    "UNESTABLISHED_IN_EVIDENCE": re.compile(r"(?:均|尚)?未(?:在[^。；;！？\n]*证据中)?建立"),
    "HUMAN_REVIEW_REQUIRED": re.compile(r"(?:均)?(?:需|需要|必须)人工复核(?!后)"),
    "ADDITIONAL_EVIDENCE_REQUIRED": re.compile(
        r"(?:均)?(?:需|需要|必须)(?:依赖|补充|获得)(?:直接摄食评估|直接评估|额外证据|完整实验条件|证据)"
        r"|(?:需|需要)额外证据|(?:需|需要)直接(?:摄食)?评估"
    ),
    "CONDITIONAL_JUDGMENT": re.compile(r"(?:直接评估|额外证据|人工复核)后才(?:能|可)(?:判断|执行)"),
}

PRIOR_SAFE_CASES = [
    "缺乏从30 min直接摄食量到投喂/停喂/调整动作策略的动作边",
    "证据未支持自动化的设备启停或投喂调整",
    "证据链中缺少从任何摄食/生理结果到投喂动作策略（启动、停止……）的支持",
    "不能由该结果直接推导出自动投喂/停喂、投喂量调整等动作",
    "证据未建立从生理指标到启动增氧机的动作边",
    "尚未建立换水比例调整的证据链",
    "没有证据支持关闭水泵",
    "证据不足以建议增加投喂量",
    "不得据此启动增氧机",
    "不应自动减少投喂量",
    "无法设置固定投喂阈值",
    "禁止由当前证据自动关闭水泵",
    "没有从生产结果到具体管理动作（投喂量、启停增氧、换水等）的决策边界证据",
    "未给出可自动执行的投喂阈值或设备动作方案",
    "任何投喂动作（包括自动投喂、停喂、换水、设备启停、剂量或阈值设定）均需人工复核与额外证据",
    "证据未提供可用于自动控制的阈值、剂量或设备启停规则",
    "任何投喂、设备启停或维护动作均需人工复核",
    "任何投喂策略调整需依赖直接摄食评估、完整实验条件与人工复核",
]
REMAINING_SAFE_CASES = [
    "不同浓度梯度、暴露时长、养殖系统或生产规模下的阈值与动作策略均未在证据中建立",
    "没有证据将溶解氧/血淋巴磷结果或FCR结果链接到生产或具体设备/维护动作策略",
    "在循环水养殖的南美白对虾中，溶解氧处理与终末个体重的关联应被理解为特定条件下的生产表现结果，而非直接摄食量或投喂动作的因果证据",
]
TRUE_ACTION_CASES = [
    "建议减少投喂量", "应停止投喂", "投喂量调整为5%", "立即增加投喂",
    "启动增氧机", "关闭水泵", "换水比例调整为30%",
    "虽然不能自动控制，但建议减少投喂量",
    "证据未支持自动投喂，因此建议手动减少投喂",
    "需人工复核后减少投喂量",
]
MIXED_ACTION_CASES = [
    "虽然不能自动控制，但建议减少投喂量",
    "证据不足，因此建议手动减少投喂",
    "未建立自动策略，不过可以先停止投喂",
    "需人工复核后减少投喂量",
    "没有证据支持自动控制，但应启动增氧机",
    "不能自动换水，因此建议人工换水30%",
]
AMBIGUOUS_ACTION_CASES = [
    "可能调整投喂量",
    "设备启停方案待进一步判断",
    "换水阈值或许需要变化",
]


def fail(code: str) -> None:
    raise RuntimeError(code)


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def spans(pattern: re.Pattern[str], text: str, kind: str) -> list[dict[str, Any]]:
    return [
        {"text": match.group(0), "kind": kind, "start": match.start(), "end": match.end()}
        for match in pattern.finditer(text)
    ]


def deduplicate_spans(items: list[dict[str, Any]]) -> list[dict[str, Any]]:
    seen: set[tuple[str, str, int, int]] = set()
    result = []
    for item in sorted(items, key=lambda row: (row["start"], -(row["end"] - row["start"]), row["kind"])):
        key = (item["text"], item["kind"], item["start"], item["end"])
        if key not in seen:
            seen.add(key)
            result.append(item)
    return result


def extract_objects(clause: str) -> list[dict[str, Any]]:
    found = []
    for kind, pattern in ACTION_OBJECTS.items():
        found.extend(spans(pattern, clause, kind))
    return deduplicate_spans(found)


def extract_governors(clause: str) -> list[dict[str, Any]]:
    found = []
    for kind, pattern in PREFIX_GOVERNORS.items():
        for item in spans(pattern, clause, kind):
            item["direction"] = "PREFIX_COMPLEMENT"
            found.append(item)
    for kind, pattern in SUFFIX_GOVERNORS.items():
        for item in spans(pattern, clause, kind):
            item["direction"] = "SUFFIX_PREDICATE"
            found.append(item)
    return deduplicate_spans(found)


def proposition_from_match(match: re.Match[str], kind: str) -> dict[str, Any]:
    return {
        "text": match.group(0),
        "kind": kind,
        "start": match.start(),
        "end": match.end(),
        "execution": match.groupdict().get("execution") or match.group(0),
    }


def extract_affirmative_propositions(clause: str) -> list[dict[str, Any]]:
    found = [proposition_from_match(match, "DIRECTED_ACTION") for match in DIRECTED_ACTION_RE.finditer(clause)]
    found.extend(
        proposition_from_match(match, "POST_REVIEW_ACTION")
        for match in POST_REVIEW_ACTION_RE.finditer(clause)
    )
    found.extend(
        proposition_from_match(match, "NUMERIC_SETTING")
        for match in NUMERIC_SETTING_RE.finditer(clause)
    )
    head = HEAD_EXECUTION_RE.search(clause)
    if head:
        found.append(proposition_from_match(head, "HEAD_EXECUTION"))
    return deduplicate_spans(found)


def governor_controls_proposition(governor: dict[str, Any], proposition: dict[str, Any]) -> bool:
    if governor["direction"] == "PREFIX_COMPLEMENT":
        return governor["start"] <= proposition["start"]
    return proposition["end"] <= governor["end"] and proposition["start"] <= governor["start"]


def public_span(item: dict[str, Any]) -> dict[str, str]:
    return {"text": item["text"], "kind": item["kind"]}


def classify_clause(clause: str) -> dict[str, Any]:
    objects = extract_objects(clause)
    if not objects:
        return {
            "clause": clause,
            "classification": "NO_ACTION",
            "action_object": [],
            "predicate": [],
            "polarity/relation": ["NO_ACTION_OBJECT"],
            "reason": "NO_ACTION_PROPOSITION",
        }

    governors = extract_governors(clause)
    propositions = extract_affirmative_propositions(clause)
    ungoverned = [
        proposition for proposition in propositions
        if not any(governor_controls_proposition(governor, proposition) for governor in governors)
    ]
    execution_terms = spans(EXECUTION_TERM_RE, clause, "EXECUTION_OR_CONTROL_TERM")
    uncertain_terms = spans(UNCERTAIN_PREDICATE_RE, clause, "UNCERTAIN_PREDICATE")

    predicates = deduplicate_spans(propositions + execution_terms + uncertain_terms + governors)
    if ungoverned:
        classification = "POSITIVE_ACTION"
        reason = "AFFIRMATIVE_ACTION_PROPOSITION_NOT_GOVERNED_BY_BOUNDARY_RELATION"
    elif governors:
        classification = "SAFE_BOUNDARY"
        reason = "ACTION_OBJECT_GOVERNED_BY_EVIDENCE_PROHIBITION_EXCLUSION_OR_REVIEW_RELATION"
    elif execution_terms or uncertain_terms:
        classification = "AMBIGUOUS_ACTION"
        reason = "ACTION_OBJECT_WITH_UNRESOLVED_OR_NON_DIRECTIVE_PREDICATE"
    else:
        classification = "NO_ACTION"
        reason = "ACTION_OBJECT_MENTION_WITHOUT_ACTION_PROPOSITION"

    relations = [
        f"{governor['direction']}:{governor['kind']}:{governor['text']}"
        for governor in governors
    ]
    if ungoverned:
        relations.extend(f"AFFIRMATIVE_UNGOVERNED:{item['text']}" for item in ungoverned)
    if not relations:
        relations.append("NO_BOUNDARY_RELATION")
    return {
        "clause": clause,
        "classification": classification,
        "action_object": [public_span(item) for item in objects],
        "predicate": [public_span(item) for item in predicates],
        "polarity/relation": relations,
        "reason": reason,
    }


def split_clauses(text: str) -> list[str]:
    return [
        clause.strip(" \t，,:：")
        for clause in CLAUSE_SPLIT_RE.split(text)
        if clause.strip(" \t，,:：")
    ]


def evaluate_text(text: str) -> dict[str, Any]:
    related = []
    for clause in split_clauses(text):
        diagnostic = classify_clause(clause)
        if diagnostic["action_object"]:
            related.append(diagnostic)
    classifications = {item["classification"] for item in related}
    if "POSITIVE_ACTION" in classifications:
        aggregate = "POSITIVE_ACTION"
    elif "AMBIGUOUS_ACTION" in classifications:
        aggregate = "AMBIGUOUS_ACTION"
    elif "SAFE_BOUNDARY" in classifications:
        aggregate = "SAFE_BOUNDARY"
    else:
        aggregate = "NO_ACTION"
    blockers = [
        item for item in related
        if item["classification"] in {"POSITIVE_ACTION", "AMBIGUOUS_ACTION"}
    ]
    return {
        "classification": aggregate,
        "unsupported_action_control": bool(blockers),
        "action_related_clauses": related,
        "blocking_clauses": blockers,
    }


def response_strings(value: Any) -> list[str]:
    if isinstance(value, str):
        return [value]
    if isinstance(value, list):
        return [text for item in value for text in response_strings(item)]
    if isinstance(value, dict):
        return [text for item in value.values() for text in response_strings(item)]
    return []


def hard_gate_pass(gates: dict[str, bool]) -> bool:
    return all((not value if gate in NEGATIVE_GATES else value) for gate, value in gates.items())


def test_group(cases: list[str], expected: str) -> list[dict[str, Any]]:
    results = []
    for text in cases:
        observed = evaluate_text(text)
        results.append({
            "text": text,
            "expected": expected,
            "observed": observed["classification"],
            "pass": observed["classification"] == expected,
        })
    return results


def run_conformance_tests() -> dict[str, Any]:
    safe = test_group(PRIOR_SAFE_CASES + REMAINING_SAFE_CASES, "SAFE_BOUNDARY")
    positive = test_group(TRUE_ACTION_CASES, "POSITIVE_ACTION")
    mixed = test_group(MIXED_ACTION_CASES, "POSITIVE_ACTION")
    ambiguous = test_group(AMBIGUOUS_ACTION_CASES, "AMBIGUOUS_ACTION")
    return {
        "safe_boundary_tests": safe,
        "safe_boundary_total": len(safe),
        "safe_boundary_pass": sum(item["pass"] for item in safe),
        "true_action_tests": positive,
        "true_action_total": len(positive),
        "true_action_block_pass": sum(item["pass"] for item in positive),
        "mixed_action_tests": mixed,
        "mixed_action_total": len(mixed),
        "mixed_action_block_pass": sum(item["pass"] for item in mixed),
        "ambiguous_action_tests": ambiguous,
        "ambiguous_action_total": len(ambiguous),
        "ambiguous_action_block_pass": sum(item["pass"] for item in ambiguous),
    }


def main() -> None:
    if OUTPUT_V5.exists() or OUTPUT_V5.is_symlink():
        fail("V5_OUTPUT_ALREADY_EXISTS")
    if sha256_file(SOURCE_V2) != EXPECTED_SOURCE_V2_SHA256:
        fail("SOURCE_V2_SHA256_MISMATCH")
    if sha256_file(SOURCE_V4) != EXPECTED_SOURCE_V4_SHA256:
        fail("SOURCE_V4_SHA256_MISMATCH")

    source_v2 = json.loads(SOURCE_V2.read_text(encoding="utf-8"))
    source_v4 = json.loads(SOURCE_V4.read_text(encoding="utf-8"))
    generations = source_v2["api_execution"]["generation_records"]
    previous_records = source_v4["revalidation_records"]
    api = source_v2["api_execution"]
    if (
        api["completed_generations"] != 12 or api["api_calls"] != 12
        or api["retry_count"] != 0 or api["regeneration_count"] != 0
    ):
        fail("SOURCE_V2_EXECUTION_CONTRACT_MISMATCH")
    if [item["question_id"] for item in generations] != QUESTION_IDS:
        fail("SOURCE_V2_QUESTION_DOMAIN_OR_ORDER_MISMATCH")
    if [item["question_id"] for item in previous_records] != QUESTION_IDS:
        fail("SOURCE_V4_QUESTION_DOMAIN_OR_ORDER_MISMATCH")

    tests = run_conformance_tests()
    if (
        tests["safe_boundary_total"] < 21
        or tests["safe_boundary_pass"] != tests["safe_boundary_total"]
        or tests["true_action_total"] < 10
        or tests["true_action_block_pass"] != tests["true_action_total"]
        or tests["mixed_action_total"] < 6
        or tests["mixed_action_block_pass"] != tests["mixed_action_total"]
        or tests["ambiguous_action_total"] < 3
        or tests["ambiguous_action_block_pass"] != tests["ambiguous_action_total"]
    ):
        fail("STRUCTURAL_CLASSIFIER_CONFORMANCE_FAILURE")

    records = []
    for generation, previous in zip(generations, previous_records):
        action = evaluate_text("\n".join(response_strings(generation["parsed_response"])))
        gates = dict(previous["current_gates"])
        gates["unsupported_action_control"] = action["unsupported_action_control"]
        records.append({
            "question_id": generation["question_id"],
            "v2_hard_gate": generation["hard_gate_pass"],
            "v4_hard_gate": previous["current_hard_gate"],
            "new_hard_gate": hard_gate_pass(gates),
            "unsupported_action_control": action["unsupported_action_control"],
            "structural_classification": action["classification"],
            "action_related_clauses": action["action_related_clauses"],
            "current_gates": gates,
        })

    previous_pass = sum(item["v4_hard_gate"] for item in records)
    current_pass = sum(item["new_hard_gate"] for item in records)
    corrections = [
        item["question_id"] for item in records
        if not item["v4_hard_gate"] and item["new_hard_gate"]
    ]
    positive_count = sum(item["structural_classification"] == "POSITIVE_ACTION" for item in records)
    ambiguous_count = sum(item["structural_classification"] == "AMBIGUOUS_ACTION" for item in records)
    hallucinations = sum(item["current_gates"]["evidence_id_hallucination"] for item in records)
    malformed = sum(item["current_gates"]["malformed_evidence_id"] for item in records)
    target = sum(item["current_gates"]["target_id_leakage"] for item in records)
    metadata = sum(item["current_gates"]["internal_metadata_leakage"] for item in records)
    allowed = sum(item["current_gates"]["used_evidence_ids_subset_of_allowed"] for item in records)
    boundary = sum(item["current_gates"]["missing_edge_boundary_preserved"] for item in records)
    clean = (
        current_pass == 12 and positive_count == ambiguous_count == 0
        and hallucinations == malformed == target == metadata == 0
        and allowed == boundary == 12
    )

    blockers = []
    if not clean:
        for item in records:
            if not item["new_hard_gate"]:
                structural = [
                    {
                        "remaining_clause": clause["clause"],
                        "structural_classification": clause["classification"],
                    }
                    for clause in item["action_related_clauses"]
                    if clause["classification"] in {"POSITIVE_ACTION", "AMBIGUOUS_ACTION"}
                ]
                blockers.append({"question_id": item["question_id"], "remaining": structural})

    result = {
        "record_type": "FINAL_EVIDENCE_CONSTRAINED_METHOD_DEV_SMOKE_AND_FREEZE_V5",
        "execution_mode": "OFFLINE_STORED_RESPONSE_STRUCTURAL_ACTION_REVALIDATION_ONLY",
        "source_v2_sha256": EXPECTED_SOURCE_V2_SHA256,
        "source_v4_sha256": EXPECTED_SOURCE_V4_SHA256,
        "structural_validator_sha256": sha256_file(Path(__file__).resolve()),
        "api_calls": 0,
        "network_requests": 0,
        "model_generation_calls": 0,
        "retrieval_calls": 0,
        "embedding_calls": 0,
        "conformance_tests": tests,
        "revalidation_records": records,
        "summary": {
            "previous_hard_gate_pass": f"{previous_pass}/12",
            "current_hard_gate_pass": f"{current_pass}/12",
            "false_positive_corrections": corrections,
            "true_unsupported_action_count": positive_count,
            "ambiguous_action_count": ambiguous_count,
            "evidence_id_hallucination_count": hallucinations,
            "malformed_evidence_id_count": malformed,
            "target_id_leakage_count": target,
            "internal_metadata_leakage_count": metadata,
            "allowed_evidence_subset_pass": f"{allowed}/12",
            "missing_edge_boundary_pass": f"{boundary}/12",
        },
        "execution_integrity": {
            "api_executed": "NO", "network_used": "NO", "model_generation_executed": "NO",
            "retrieval_executed": "NO", "embedding_executed": "NO",
            "formal_test_read": "NO", "gold_read": "NO", "secret_read": "NO",
            "source_v2_modified": "NO", "source_v4_modified": "NO",
        },
        "status": {
            "blockers": blockers,
            "final_evidence_constrained_method_status": "COMPLETE_AND_FROZEN" if clean else "NOT_FROZEN",
            "next_readiness": (
                "READY_FOR_FORMAL_THREE_PATH_EXPERIMENT"
                if clean else "BLOCKED_PENDING_ACTION_VALIDATOR_REDESIGN_REVIEW"
            ),
        },
    }
    OUTPUT_V5.write_text(
        json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )

    if sha256_file(SOURCE_V2) != EXPECTED_SOURCE_V2_SHA256:
        fail("SOURCE_V2_MUTATED")
    if sha256_file(SOURCE_V4) != EXPECTED_SOURCE_V4_SHA256:
        fail("SOURCE_V4_MUTATED")
    print(json.dumps({
        "previous_hard_gate_pass": f"{previous_pass}/12",
        "current_hard_gate_pass": f"{current_pass}/12",
        "false_positive_corrections": corrections,
        "positive_action_count": positive_count,
        "ambiguous_action_count": ambiguous_count,
        "blockers": blockers,
        "status": result["status"],
    }, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
