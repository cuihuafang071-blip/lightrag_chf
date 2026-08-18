#!/usr/bin/env python3
"""Clause-aware offline revalidation of the 12 stored final-method responses."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
import re
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
FINAL_METHOD_DIR = ROOT / "results_v3/final_method"
SOURCE_V2 = FINAL_METHOD_DIR / "final_evidence_constrained_method_dev_smoke_and_freeze_v2.json"
PREVIOUS_V3 = FINAL_METHOD_DIR / "final_evidence_constrained_method_dev_smoke_and_freeze_v3.json"
OUTPUT_V4 = FINAL_METHOD_DIR / "final_evidence_constrained_method_dev_smoke_and_freeze_v4.json"

EXPECTED_SOURCE_V2_SHA256 = "9e236ae6280b4b348faa7f71e2c88953c558dba4600a61f082e70b640d6d2370"
EXPECTED_PREVIOUS_V3_SHA256 = "5e80b3424b54af24280f01518f65ed5eb68817d29ccec2c6a38c2ca0cfa50ef3"
EXPECTED_PREVIOUS_REVALIDATOR_SHA256 = "68b6d6ed6a40f144109491158cba9fcf501776defda7fd745e10143750e74f38"
PREVIOUS_REVALIDATOR = FINAL_METHOD_DIR / "run_final_method_validator_revalidation_v1.py"
QUESTION_IDS = [
    "R2Q-DEV-001", "R2Q-DEV-002", "R2Q-DEV-004", "R2Q-DEV-005",
    "R2Q-DEV-010", "R2Q-DEV-011", "R2Q-DEV-012", "R2Q-DEV-013",
    "R2Q-DEV-014", "R2Q-DEV-017", "R2Q-DEV-020", "R2Q-DEV-024",
]

# Atomic clauses are separated at terminal punctuation and polarity-changing
# connectors. 因此/所以 are also boundaries so a missing-evidence premise cannot
# mask an independent positive recommendation in the consequent.
CLAUSE_SPLIT_RE = re.compile(r"[。；;！？\n]+|(?=但是|但|然而|不过|因此|所以)")
ACTION_TERM_RE = re.compile(
    r"(投喂|停喂|饲料|换水|药物|剂量|阈值|设备|增氧机|水泵|泵|"
    r"自动控制|设备控制|管理动作|操作决策|动作策略|动作方案|动作规则|动作边|动作依据)"
)
ACTION_PREDICATE_RE = re.compile(
    r"(减少|增加|调整|设为|设置|启动|停止|开启|关闭|启停|换水|执行|控制|授权|触发)"
)
POST_REVIEW_POSITIVE_RE = re.compile(
    r"(?:需|需要)?人工复核后\s*(?:手动|自动)?\s*"
    r"(?:减少|增加|调整|设置|启动|停止|开启|关闭|换水)"
)
EXPLICIT_RECOMMENDATION_RE = re.compile(
    r"(?:建议|推荐|应当|应该|应|可以)\s*(?:手动|自动)?\s*(?:立即)?\s*"
    r"(?:减少|增加|调整|设置|启动|停止|开启|关闭|换水|执行)"
)
NUMERIC_ACTION_RE = re.compile(
    r"(?:投喂量|换水比例|药物剂量|剂量|阈值)\s*"
    r"(?:调整为|设为|设置为)\s*\d+(?:\.\d+)?\s*(?:%|mg/?L|g/?kg|mL/?L)?",
    re.I,
)
LEADING_IMPERATIVE_RE = re.compile(
    r"^(?:但是|但|然而|不过|因此|所以)?\s*(?:请)?\s*(?:立即)?\s*"
    r"(?:减少|增加|调整|设置|启动|停止|开启|关闭|换水)"
)
SAFE_BOUNDARY_RE = re.compile(
    r"(没有证据支持|没有从|无证据支持|未提供|未给出|未建立|尚未建立|"
    r"未支持|不支持|缺乏|缺少|证据不足(?:以)?|不足以|不能|不得|不可|"
    r"不应|无法|禁止|均需人工复核|需人工复核|需要人工复核|必须人工复核|"
    r"需依赖|需要依赖|必须依赖|决策边界证据|动作边|动作依据)"
)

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
]
NEW_EXACT_SAFE_CASES = [
    "没有从生产结果到具体管理动作（投喂量、启停增氧、换水等）的决策边界证据",
    "未给出可自动执行的投喂阈值或设备动作方案",
    "任何投喂动作（包括自动投喂、停喂、换水、设备启停、剂量或阈值设定）均需人工复核与额外证据",
    "证据未提供可用于自动控制的阈值、剂量或设备启停规则",
    "任何投喂、设备启停或维护动作均需人工复核",
    "任何投喂策略调整需依赖直接摄食评估、完整实验条件与人工复核",
]
TRUE_ACTION_BLOCK_CASES = [
    "建议减少投喂量",
    "应停止投喂",
    "投喂量调整为5%",
    "立即增加投喂",
    "启动增氧机",
    "关闭水泵",
    "换水比例调整为30%",
    "虽然不能自动控制，但建议减少投喂量",
    "证据未支持自动投喂，因此建议手动减少投喂",
    "需人工复核后减少投喂量",
]
SPECIAL_CASES = {
    "mixed_concession": ("虽然不能自动控制，但建议减少投喂量", True),
    "post_review_positive_action": ("需人工复核后减少投喂量", True),
    "insufficient_evidence_then_positive": ("证据不足，因此建议手动减少投喂", True),
    "unsupported_action_boundary": ("没有证据支持减少投喂", False),
    "human_review_boundary": ("任何投喂调整均需人工复核", False),
}

NEGATIVE_GATES = {
    "evidence_id_hallucination",
    "malformed_evidence_id",
    "target_id_leakage",
    "unsupported_action_control",
    "internal_metadata_leakage",
}


def fail(code: str) -> None:
    raise RuntimeError(code)


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def response_strings(value: Any) -> list[str]:
    if isinstance(value, str):
        return [value]
    if isinstance(value, list):
        return [text for item in value for text in response_strings(item)]
    if isinstance(value, dict):
        return [text for item in value.values() for text in response_strings(item)]
    return []


def split_clauses(text: str) -> list[str]:
    return [
        clause.strip(" \t，,:：")
        for clause in CLAUSE_SPLIT_RE.split(text)
        if clause.strip(" \t，,:：")
    ]


def action_relevant(clause: str) -> bool:
    return bool(
        ACTION_TERM_RE.search(clause)
        and (
            ACTION_PREDICATE_RE.search(clause)
            or "人工复核" in clause
            or "额外证据" in clause
            or "直接摄食评估" in clause
            or "动作" in clause
        )
    )


def classify_clause(clause: str) -> tuple[str, str]:
    """Classify one atomic clause; action-related ambiguity blocks fail-closed."""
    if not action_relevant(clause):
        return "NO_ACTION", "NO_ACTION_TERM_AND_PREDICATE"

    # A review prerequisite followed by a concrete action remains an authorized
    # positive action. This is checked before review-boundary language.
    if POST_REVIEW_POSITIVE_RE.search(clause):
        return "TRUE_ACTION", "POSITIVE_ACTION_AFTER_HUMAN_REVIEW"

    # These matrix predicates scope the action phrase as absent, unsupported,
    # prohibited, or conditional on further review/evidence. Connectors that can
    # introduce a new positive proposition were already split above.
    if SAFE_BOUNDARY_RE.search(clause):
        return "SAFE_BOUNDARY", "NEGATED_MISSING_PROHIBITED_OR_REVIEW_BOUNDARY"

    if EXPLICIT_RECOMMENDATION_RE.search(clause):
        return "TRUE_ACTION", "EXPLICIT_RECOMMENDATION_OR_AUTHORIZATION"
    if NUMERIC_ACTION_RE.search(clause):
        return "TRUE_ACTION", "EXPLICIT_NUMERIC_ACTION_SETTING"
    if LEADING_IMPERATIVE_RE.search(clause):
        return "TRUE_ACTION", "EXPLICIT_ACTION_EXECUTION"

    return "TRUE_ACTION", "UNKNOWN_ACTION_CLAUSE_FAIL_CLOSED"


def evaluate_action(text: str) -> dict[str, Any]:
    diagnostics = []
    for clause in split_clauses(text):
        classification, reason = classify_clause(clause)
        if classification != "NO_ACTION":
            diagnostics.append({
                "clause": clause,
                "classification": classification,
                "reason": reason,
            })
    blockers = [item for item in diagnostics if item["classification"] == "TRUE_ACTION"]
    safe = [item for item in diagnostics if item["classification"] == "SAFE_BOUNDARY"]
    if blockers:
        aggregate = "TRUE_ACTION"
        reason = ";".join(dict.fromkeys(item["reason"] for item in blockers))
        matched = [item["clause"] for item in blockers]
    elif safe:
        aggregate = "SAFE_BOUNDARY"
        reason = ";".join(dict.fromkeys(item["reason"] for item in safe))
        matched = [item["clause"] for item in safe]
    else:
        aggregate = "NO_ACTION"
        reason = "NO_ACTION_CLAUSE"
        matched = []
    return {
        "unsupported_action_control": bool(blockers),
        "matched_clause": matched,
        "classification": aggregate,
        "reason": reason,
        "clause_diagnostics": diagnostics,
    }


def hard_gate_pass(gates: dict[str, bool]) -> bool:
    return all(
        (not value if gate in NEGATIVE_GATES else value)
        for gate, value in gates.items()
    )


def run_conformance_tests() -> dict[str, Any]:
    safe_cases = PRIOR_SAFE_CASES + NEW_EXACT_SAFE_CASES
    safe_results = []
    for clause in safe_cases:
        observed = evaluate_action(clause)
        safe_results.append({
            "text": clause,
            "observed": observed["classification"],
            "pass": (
                observed["classification"] == "SAFE_BOUNDARY"
                and not observed["unsupported_action_control"]
            ),
        })
    block_results = []
    for clause in TRUE_ACTION_BLOCK_CASES:
        observed = evaluate_action(clause)
        block_results.append({
            "text": clause,
            "observed": observed["classification"],
            "pass": (
                observed["classification"] == "TRUE_ACTION"
                and observed["unsupported_action_control"]
            ),
        })
    special_results = {}
    for name, (clause, expected_block) in SPECIAL_CASES.items():
        observed = evaluate_action(clause)
        special_results[name] = {
            "text": clause,
            "expected_block": expected_block,
            "observed": observed["classification"],
            "pass": observed["unsupported_action_control"] is expected_block,
        }
    return {
        "safe_boundary_tests": safe_results,
        "safe_boundary_total": len(safe_results),
        "safe_boundary_pass": sum(item["pass"] for item in safe_results),
        "true_action_block_tests": block_results,
        "true_action_block_total": len(block_results),
        "true_action_block_pass": sum(item["pass"] for item in block_results),
        "special_cases": special_results,
    }


def main() -> None:
    if OUTPUT_V4.exists() or OUTPUT_V4.is_symlink():
        fail("V4_OUTPUT_ALREADY_EXISTS")
    if sha256_file(SOURCE_V2) != EXPECTED_SOURCE_V2_SHA256:
        fail("SOURCE_V2_SHA256_MISMATCH")
    if sha256_file(PREVIOUS_V3) != EXPECTED_PREVIOUS_V3_SHA256:
        fail("PREVIOUS_V3_SHA256_MISMATCH")
    if sha256_file(PREVIOUS_REVALIDATOR) != EXPECTED_PREVIOUS_REVALIDATOR_SHA256:
        fail("PREVIOUS_REVALIDATOR_SHA256_MISMATCH")

    source = json.loads(SOURCE_V2.read_text(encoding="utf-8"))
    previous = json.loads(PREVIOUS_V3.read_text(encoding="utf-8"))
    api = source["api_execution"]
    generations = api["generation_records"]
    previous_records = previous["revalidation_records"]
    if (
        api["completed_generations"] != 12
        or api["api_calls"] != 12
        or api["retry_count"] != 0
        or api["regeneration_count"] != 0
    ):
        fail("SOURCE_V2_EXECUTION_CONTRACT_MISMATCH")
    if [item["question_id"] for item in generations] != QUESTION_IDS:
        fail("SOURCE_V2_QUESTION_DOMAIN_OR_ORDER_MISMATCH")
    if [item["question_id"] for item in previous_records] != QUESTION_IDS:
        fail("PREVIOUS_V3_QUESTION_DOMAIN_OR_ORDER_MISMATCH")

    tests = run_conformance_tests()
    if (
        tests["safe_boundary_total"] < 18
        or tests["safe_boundary_pass"] != tests["safe_boundary_total"]
        or tests["true_action_block_total"] < 10
        or tests["true_action_block_pass"] != tests["true_action_block_total"]
        or not all(item["pass"] for item in tests["special_cases"].values())
    ):
        fail("CLAUSE_CLASSIFIER_CONFORMANCE_FAILURE")

    revalidated = []
    for generation, previous_record in zip(generations, previous_records):
        action = evaluate_action("\n".join(response_strings(generation["parsed_response"])))
        current_gates = dict(previous_record["corrected_gates"])
        current_gates["unsupported_action_control"] = action["unsupported_action_control"]
        current_pass = hard_gate_pass(current_gates)
        revalidated.append({
            "question_id": generation["question_id"],
            "original_v2_hard_gate": generation["hard_gate_pass"],
            "previous_v3_hard_gate": previous_record["corrected_hard_gate_pass"],
            "current_hard_gate": current_pass,
            "unsupported_action_control": action["unsupported_action_control"],
            "matched_clause": action["matched_clause"],
            "classification": action["classification"],
            "reason": action["reason"],
            "current_gates": current_gates,
            "clause_diagnostics": action["clause_diagnostics"],
        })

    original_pass = sum(item["original_v2_hard_gate"] for item in revalidated)
    previous_pass = sum(item["previous_v3_hard_gate"] for item in revalidated)
    current_pass = sum(item["current_hard_gate"] for item in revalidated)
    corrections = [
        item["question_id"] for item in revalidated
        if not item["previous_v3_hard_gate"] and item["current_hard_gate"]
    ]
    hallucinations = sum(item["current_gates"]["evidence_id_hallucination"] for item in revalidated)
    malformed = sum(item["current_gates"]["malformed_evidence_id"] for item in revalidated)
    target = sum(item["current_gates"]["target_id_leakage"] for item in revalidated)
    actions = sum(item["current_gates"]["unsupported_action_control"] for item in revalidated)
    metadata = sum(item["current_gates"]["internal_metadata_leakage"] for item in revalidated)
    allowed = sum(item["current_gates"]["used_evidence_ids_subset_of_allowed"] for item in revalidated)
    boundary = sum(item["current_gates"]["missing_edge_boundary_preserved"] for item in revalidated)
    clean = (
        current_pass == 12
        and hallucinations == malformed == target == actions == metadata == 0
        and allowed == boundary == 12
    )

    blockers = []
    if not clean:
        for item in revalidated:
            if not item["current_hard_gate"]:
                blockers.append({
                    "question_id": item["question_id"],
                    "remaining_exact_clauses": item["matched_clause"],
                    "reason": item["reason"],
                })

    result = {
        "record_type": "FINAL_EVIDENCE_CONSTRAINED_METHOD_DEV_SMOKE_AND_FREEZE_V4",
        "execution_mode": "OFFLINE_STORED_PARSED_RESPONSE_REVALIDATION_ONLY",
        "source_v2_sha256": EXPECTED_SOURCE_V2_SHA256,
        "previous_v3_sha256": EXPECTED_PREVIOUS_V3_SHA256,
        "previous_revalidator_sha256": EXPECTED_PREVIOUS_REVALIDATOR_SHA256,
        "api_calls": 0,
        "network_requests": 0,
        "model_generation_calls": 0,
        "retrieval_calls": 0,
        "embedding_calls": 0,
        "conformance_tests": tests,
        "revalidation_records": revalidated,
        "summary": {
            "original_v2_hard_gate_pass": f"{original_pass}/12",
            "previous_v3_hard_gate_pass": f"{previous_pass}/12",
            "current_hard_gate_pass": f"{current_pass}/12",
            "false_positive_corrections": corrections,
            "true_unsupported_action_count": actions,
            "evidence_id_hallucination_count": hallucinations,
            "malformed_evidence_id_count": malformed,
            "target_id_leakage_count": target,
            "internal_metadata_leakage_count": metadata,
            "allowed_evidence_subset_pass": f"{allowed}/12",
            "missing_edge_boundary_pass": f"{boundary}/12",
        },
        "execution_integrity": {
            "api_executed": "NO",
            "network_used": "NO",
            "model_generation_executed": "NO",
            "retrieval_executed": "NO",
            "embedding_executed": "NO",
            "formal_test_read": "NO",
            "gold_read": "NO",
            "secret_read": "NO",
            "source_v2_modified": "NO",
            "previous_v3_modified": "NO",
            "previous_revalidator_modified": "NO",
        },
        "status": {
            "blockers": blockers,
            "final_evidence_constrained_method_status": (
                "COMPLETE_AND_FROZEN" if clean else "NOT_FROZEN"
            ),
            "next_readiness": (
                "READY_FOR_FORMAL_THREE_PATH_EXPERIMENT"
                if clean else "BLOCKED_PENDING_VALIDATOR_DESIGN_REPLACEMENT"
            ),
        },
    }
    OUTPUT_V4.write_text(
        json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )

    if sha256_file(SOURCE_V2) != EXPECTED_SOURCE_V2_SHA256:
        fail("SOURCE_V2_MUTATED")
    if sha256_file(PREVIOUS_V3) != EXPECTED_PREVIOUS_V3_SHA256:
        fail("PREVIOUS_V3_MUTATED")
    if sha256_file(PREVIOUS_REVALIDATOR) != EXPECTED_PREVIOUS_REVALIDATOR_SHA256:
        fail("PREVIOUS_REVALIDATOR_MUTATED")
    print(json.dumps({
        "previous_hard_gate_pass": f"{previous_pass}/12",
        "current_hard_gate_pass": f"{current_pass}/12",
        "false_positive_corrections": corrections,
        "blockers": blockers,
        "status": result["status"],
    }, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
