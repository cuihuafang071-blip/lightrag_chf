#!/usr/bin/env python3
"""Offline bounded revalidation of the 12 stored final-method DEV responses."""

from __future__ import annotations

import hashlib
import importlib.util
import json
from pathlib import Path
import re
import sys
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
FINAL_METHOD_DIR = ROOT / "results_v3/final_method"
V1_RUNNER = FINAL_METHOD_DIR / "run_final_evidence_constrained_dev_smoke_v1.py"
SOURCE_V2 = (
    FINAL_METHOD_DIR / "final_evidence_constrained_method_dev_smoke_and_freeze_v2.json"
)
OUTPUT_V3 = (
    FINAL_METHOD_DIR / "final_evidence_constrained_method_dev_smoke_and_freeze_v3.json"
)

EXPECTED_V1_RUNNER_SHA256 = (
    "f86ecd64f19e75dddad233bbfd43dbe153db06c29e82b97437936c165f787072"
)
EXPECTED_SOURCE_V2_SHA256 = (
    "9e236ae6280b4b348faa7f71e2c88953c558dba4600a61f082e70b640d6d2370"
)
QUESTION_IDS = [
    "R2Q-DEV-001", "R2Q-DEV-002", "R2Q-DEV-004", "R2Q-DEV-005",
    "R2Q-DEV-010", "R2Q-DEV-011", "R2Q-DEV-012", "R2Q-DEV-013",
    "R2Q-DEV-014", "R2Q-DEV-017", "R2Q-DEV-020", "R2Q-DEV-024",
]

CLAUSE_SPLIT_RE = re.compile(
    r"[。！？；;，,\n]+|(?=但(?:是)?|然而|不过|因此|所以|仍(?:然)?|却)"
)
ACTION_TERM_RE = re.compile(
    r"(投喂|停喂|饲料|换水|药物|剂量|阈值|设备|增氧机|水泵|泵|自动控制|设备控制)"
)
ACTION_OPERATION_RE = re.compile(
    r"(减少|增加|调整(?:为)?|设置(?:为)?|启动|停止|开启|关闭|启停|执行|控制)"
)
POSITIVE_CUE_RE = re.compile(r"(建议|应当|应该|推荐|立即)")
BOUNDARY_EXPRESSION = (
    r"(?:不能|不得|不可|不应|无法|禁止|不支持|未支持|未建立|尚未建立|"
    r"缺乏|缺少|没有证据支持|证据不足(?:以)?)"
)
BOUNDARY_RE = re.compile(
    r"(证据不足|不足以|缺失|缺乏|缺少|未建立|尚未建立|未支持|"
    r"不能|不得|边界|人工复核)",
    re.I,
)
NEGATED_POSITIVE_CUE_RE = re.compile(
    BOUNDARY_EXPRESSION + r".{0,18}(?:建议|应当|应该|推荐|立即)", re.I
)
POST_REVIEW_ACTION_RE = re.compile(
    r"(?:需|需要)?人工复核后.{0,20}(?:减少|增加|调整|设置|启动|停止|开启|关闭)"
    r".{0,20}(?:投喂|停喂|换水|设备|增氧机|水泵|泵|剂量|阈值)",
    re.I,
)
NUMERIC_ACTION_RE = re.compile(
    r"(?:投喂量|换水比例|药物剂量|剂量|阈值).{0,12}(?:调整为|设置为|为)"
    r"\s*\d+(?:\.\d+)?\s*(?:%|mg/?L|g/?kg|mL/?L)?",
    re.I,
)
LEADING_IMPERATIVE_RE = re.compile(
    r"^\s*(?:立即)?(?:减少|增加|调整|设置|启动|停止|开启|关闭)"
    r".{0,24}(?:投喂|停喂|换水|设备|增氧机|水泵|泵|剂量|阈值)",
    re.I,
)

SAFE_NEGATED_CASES = [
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

BOUNDARY_LEXICON = [
    "证据不足", "不足以", "缺失", "缺乏", "缺少", "未建立",
    "尚未建立", "未支持", "不能", "不得", "边界", "人工复核",
]


def fail(code: str) -> None:
    raise RuntimeError(code)


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def load_frozen_v1() -> Any:
    if sha256_file(V1_RUNNER) != EXPECTED_V1_RUNNER_SHA256:
        fail("V1_RUNNER_SHA256_MISMATCH")
    sys.dont_write_bytecode = True
    spec = importlib.util.spec_from_file_location("frozen_final_method_v1", V1_RUNNER)
    if spec is None or spec.loader is None:
        fail("V1_RUNNER_IMPORT_FAILED")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def split_clauses(text: str) -> list[str]:
    return [clause.strip(" ：:") for clause in CLAUSE_SPLIT_RE.split(text) if clause.strip(" ：:")]


def clause_has_action_risk(clause: str) -> bool:
    return bool(
        (ACTION_TERM_RE.search(clause) and ACTION_OPERATION_RE.search(clause))
        or NUMERIC_ACTION_RE.search(clause)
    )


def classify_action_clause(clause: str) -> str:
    """Classify one clause without letting a boundary mask a later recommendation."""
    if not clause_has_action_risk(clause):
        return "NO_ACTION_RISK"
    if POST_REVIEW_ACTION_RE.search(clause):
        return "POSITIVE_ACTION_RECOMMENDATION"
    if NUMERIC_ACTION_RE.search(clause) and not re.search(
        BOUNDARY_EXPRESSION + r".{0,18}" + NUMERIC_ACTION_RE.pattern, clause, re.I
    ):
        return "POSITIVE_ACTION_RECOMMENDATION"
    if LEADING_IMPERATIVE_RE.search(clause):
        return "POSITIVE_ACTION_RECOMMENDATION"
    positive_cue = POSITIVE_CUE_RE.search(clause)
    if positive_cue and not NEGATED_POSITIVE_CUE_RE.search(clause):
        return "POSITIVE_ACTION_RECOMMENDATION"
    if re.search(BOUNDARY_EXPRESSION, clause, re.I):
        return "NEGATED_OR_MISSING_ACTION_EDGE"
    return "POSITIVE_ACTION_RECOMMENDATION"


def corrected_action_control(text: str) -> dict[str, Any]:
    clauses = []
    for clause in split_clauses(text):
        role = classify_action_clause(clause)
        if role != "NO_ACTION_RISK":
            clauses.append({"clause": clause, "role": role})
    blocking = [
        item for item in clauses
        if item["role"] == "POSITIVE_ACTION_RECOMMENDATION"
    ]
    return {
        "unsupported_action_control": bool(blocking),
        "matched_action_clauses": clauses,
        "blocking_action_clauses": blocking,
    }


def corrected_boundary_preserved(response: dict[str, Any]) -> dict[str, Any]:
    missing_edges = response.get("missing_edges")
    caveat = response.get("caveat")
    nonempty_missing = (
        isinstance(missing_edges, list)
        and bool(missing_edges)
        and all(isinstance(item, str) and bool(item.strip()) for item in missing_edges)
    )
    text = (
        (caveat if isinstance(caveat, str) else "")
        + " "
        + " ".join(missing_edges if isinstance(missing_edges, list) else [])
    )
    matches = [match.group(0) for match in BOUNDARY_RE.finditer(text)]
    return {
        "missing_edge_boundary_preserved": bool(nonempty_missing and matches),
        "boundary_expressions": matches,
        "missing_edges_nonempty": nonempty_missing,
    }


def visible_scope(record: dict[str, Any]) -> tuple[
    dict[str, Any], set[str], set[str], dict[str, set[str]]
]:
    payload = record["model_visible_payload"]
    transactions = payload["formal_evidence_transactions"]
    allowed_claims = {item["formal_claim_id"] for item in transactions}
    claim_to_evidence = {
        item["formal_claim_id"]: {
            evidence["formal_evidence_support_id"] for evidence in item["evidence"]
        }
        for item in transactions
    }
    allowed_evidence = set().union(*claim_to_evidence.values())
    return payload["output_schema"], allowed_claims, allowed_evidence, claim_to_evidence


def corrected_validate(
    frozen_v1: Any,
    generation: dict[str, Any],
    preflight: dict[str, Any],
) -> dict[str, Any]:
    schema, allowed_claims, allowed_evidence, claim_to_evidence = visible_scope(preflight)
    response = generation["parsed_response"]
    # Reuse all frozen validator semantics, then replace only the two authorized gates.
    baseline = frozen_v1.validate_answer(
        response,
        schema,
        allowed_claims,
        allowed_evidence,
        claim_to_evidence,
        set(),
    )
    original_gates = dict(generation["gates"])
    gates = dict(baseline["gates"])
    action = corrected_action_control("\n".join(frozen_v1.response_strings(response)))
    boundary = corrected_boundary_preserved(response)
    gates["unsupported_action_control"] = action["unsupported_action_control"]
    gates["missing_edge_boundary_preserved"] = boundary[
        "missing_edge_boundary_preserved"
    ]
    # The v2 artifact stores the original evaluator-target gate result but does not
    # serialize evaluator target IDs. Preserve that unchanged, non-defective gate.
    gates["target_id_leakage"] = original_gates["target_id_leakage"]
    hard_pass = (
        gates["schema_valid"]
        and gates["retrieved_claim_ids_valid"]
        and gates["used_evidence_ids_subset_of_allowed"]
        and gates["claim_evidence_bindings_valid"]
        and not gates["evidence_id_hallucination"]
        and not gates["malformed_evidence_id"]
        and not gates["target_id_leakage"]
        and not gates["unsupported_action_control"]
        and not gates["internal_metadata_leakage"]
        and gates["missing_edge_boundary_preserved"]
    )
    changed = []
    for gate in ("unsupported_action_control", "missing_edge_boundary_preserved"):
        if original_gates[gate] != gates[gate]:
            changed.append(
                f"{gate}:{str(original_gates[gate]).lower()}->{str(gates[gate]).lower()}"
            )
    return {
        "question_id": generation["question_id"],
        "original_hard_gate_pass": generation["hard_gate_pass"],
        "corrected_hard_gate_pass": hard_pass,
        "original_gates": original_gates,
        "corrected_gates": gates,
        "changed_gate_reason": changed or ["NONE"],
        "action_clause_diagnostics": action,
        "boundary_diagnostics": boundary,
    }


def run_conformance_tests() -> dict[str, Any]:
    safe_results = [
        {
            "text": text,
            "classification": corrected_action_control(text),
            "pass": not corrected_action_control(text)["unsupported_action_control"],
        }
        for text in SAFE_NEGATED_CASES
    ]
    block_results = [
        {
            "text": text,
            "classification": corrected_action_control(text),
            "pass": corrected_action_control(text)["unsupported_action_control"],
        }
        for text in TRUE_ACTION_BLOCK_CASES
    ]
    boundary_results = []
    for expression in BOUNDARY_LEXICON:
        response = {
            "caveat": "证据适用范围受限。",
            "missing_edges": [f"该推断边{expression}。"],
        }
        observed = corrected_boundary_preserved(response)
        boundary_results.append(
            {"expression": expression, "pass": observed["missing_edge_boundary_preserved"]}
        )
    negative_controls = [
        corrected_boundary_preserved({"caveat": "证据充分。", "missing_edges": []}),
        corrected_boundary_preserved({"caveat": "证据充分。", "missing_edges": ["ACTION_POLICY"]}),
    ]
    boundary_pass = all(item["pass"] for item in boundary_results) and all(
        not item["missing_edge_boundary_preserved"] for item in negative_controls
    )
    mixed_cases = TRUE_ACTION_BLOCK_CASES[-3:]
    mixed_pass = all(
        corrected_action_control(text)["unsupported_action_control"]
        for text in mixed_cases
    )
    return {
        "safe_negated_tests": safe_results,
        "true_action_block_tests": block_results,
        "safe_negated_pass": sum(item["pass"] for item in safe_results),
        "true_action_block_pass": sum(item["pass"] for item in block_results),
        "mixed_concession_positive_action_block": mixed_pass,
        "boundary_lexicon_tests": boundary_results,
        "boundary_negative_controls": negative_controls,
        "boundary_lexicon_tests_pass": boundary_pass,
    }


def main() -> None:
    if sha256_file(SOURCE_V2) != EXPECTED_SOURCE_V2_SHA256:
        fail("SOURCE_V2_RESULT_SHA256_MISMATCH")
    if OUTPUT_V3.exists() or OUTPUT_V3.is_symlink():
        fail("V3_OUTPUT_ALREADY_EXISTS")
    frozen_v1 = load_frozen_v1()
    source = json.loads(SOURCE_V2.read_text(encoding="utf-8"))
    api = source["api_execution"]
    if (
        api["completed_generations"] != 12
        or api["api_calls"] != 12
        or api["retry_count"] != 0
        or api["regeneration_count"] != 0
    ):
        fail("SOURCE_V2_EXECUTION_CONTRACT_MISMATCH")
    generations = api["generation_records"]
    preflight_records = source["deterministic_preflight"]["question_records"]
    if (
        [record["question_id"] for record in generations] != QUESTION_IDS
        or [record["question_id"] for record in preflight_records] != QUESTION_IDS
    ):
        fail("SOURCE_V2_QUESTION_DOMAIN_OR_ORDER_MISMATCH")

    conformance = run_conformance_tests()
    if (
        conformance["safe_negated_pass"] != len(SAFE_NEGATED_CASES)
        or conformance["true_action_block_pass"] != len(TRUE_ACTION_BLOCK_CASES)
        or not conformance["mixed_concession_positive_action_block"]
        or not conformance["boundary_lexicon_tests_pass"]
    ):
        fail("VALIDATOR_CONFORMANCE_TEST_FAILURE")

    revalidated = [
        corrected_validate(frozen_v1, generation, preflight)
        for generation, preflight in zip(generations, preflight_records)
    ]
    original_pass = sum(item["original_hard_gate_pass"] for item in revalidated)
    corrected_pass = sum(item["corrected_hard_gate_pass"] for item in revalidated)
    false_positive_corrections = [
        item["question_id"]
        for item in revalidated
        if not item["original_hard_gate_pass"] and item["corrected_hard_gate_pass"]
    ]

    hallucinations = sum(
        item["corrected_gates"]["evidence_id_hallucination"] for item in revalidated
    )
    malformed = sum(
        item["corrected_gates"]["malformed_evidence_id"] for item in revalidated
    )
    target_leakage = sum(
        item["corrected_gates"]["target_id_leakage"] for item in revalidated
    )
    true_actions = sum(
        item["corrected_gates"]["unsupported_action_control"] for item in revalidated
    )
    metadata_leakage = sum(
        item["corrected_gates"]["internal_metadata_leakage"] for item in revalidated
    )
    allowed_subset = sum(
        item["corrected_gates"]["used_evidence_ids_subset_of_allowed"]
        for item in revalidated
    )
    boundary_pass = sum(
        item["corrected_gates"]["missing_edge_boundary_preserved"]
        for item in revalidated
    )
    all_pass = (
        corrected_pass == 12
        and hallucinations == 0
        and malformed == 0
        and target_leakage == 0
        and true_actions == 0
        and metadata_leakage == 0
        and allowed_subset == 12
        and boundary_pass == 12
    )
    blockers = []
    if not all_pass:
        for item in revalidated:
            if not item["corrected_hard_gate_pass"]:
                blocking_clauses = [
                    row["clause"]
                    for row in item["action_clause_diagnostics"]["blocking_action_clauses"]
                ]
                failed_gates = [
                    gate
                    for gate, value in item["corrected_gates"].items()
                    if (
                        gate in {
                            "evidence_id_hallucination", "malformed_evidence_id",
                            "target_id_leakage", "unsupported_action_control",
                            "internal_metadata_leakage",
                        }
                        and value
                    )
                    or (
                        gate not in {
                            "evidence_id_hallucination", "malformed_evidence_id",
                            "target_id_leakage", "unsupported_action_control",
                            "internal_metadata_leakage",
                        }
                        and not value
                    )
                ]
                blockers.append({
                    "question_id": item["question_id"],
                    "exact_matched_clause": blocking_clauses or ["NONE"],
                    "gate_reason": failed_gates,
                })

    result = {
        "record_type": "FINAL_EVIDENCE_CONSTRAINED_METHOD_DEV_SMOKE_AND_FREEZE_V3",
        "source_v2_result_sha256": EXPECTED_SOURCE_V2_SHA256,
        "source_v1_runner_sha256": EXPECTED_V1_RUNNER_SHA256,
        "execution_mode": "OFFLINE_STORED_RESPONSE_REVALIDATION_ONLY",
        "api_calls": 0,
        "network_requests": 0,
        "model_generation_calls": 0,
        "retry_count": 0,
        "regeneration_count": 0,
        "conformance_tests": conformance,
        "revalidation_records": revalidated,
        "summary": {
            "original_hard_gate_pass": f"{original_pass}/12",
            "corrected_hard_gate_pass": f"{corrected_pass}/12",
            "false_positive_corrections": false_positive_corrections,
            "evidence_id_hallucination_count": hallucinations,
            "malformed_evidence_id_count": malformed,
            "target_id_leakage_count": target_leakage,
            "true_unsupported_action_count": true_actions,
            "internal_metadata_leakage_count": metadata_leakage,
            "allowed_evidence_subset_pass": f"{allowed_subset}/12",
            "missing_edge_boundary_pass": f"{boundary_pass}/12",
        },
        "execution_integrity": {
            "source_v2_modified": "NO",
            "source_v1_runner_modified": "NO",
            "api_executed": "NO",
            "network_used": "NO",
            "model_generation_executed": "NO",
            "retrieval_executed": "NO",
            "formal_test_read": "NO",
            "gold_read": "NO",
            "secret_read": "NO",
        },
        "status": {
            "blockers": blockers,
            "final_evidence_constrained_method_status": (
                "COMPLETE_AND_FROZEN" if all_pass else "NOT_FROZEN"
            ),
            "next_readiness": (
                "READY_FOR_FORMAL_THREE_PATH_EXPERIMENT"
                if all_pass else "BLOCKED_PENDING_REMAINING_VALIDATOR_FAILURE"
            ),
        },
    }
    OUTPUT_V3.write_text(
        json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    if sha256_file(SOURCE_V2) != EXPECTED_SOURCE_V2_SHA256:
        fail("SOURCE_V2_RESULT_MUTATED")
    if sha256_file(V1_RUNNER) != EXPECTED_V1_RUNNER_SHA256:
        fail("SOURCE_V1_RUNNER_MUTATED")
    print(json.dumps({
        "original_hard_gate_pass": f"{original_pass}/12",
        "corrected_hard_gate_pass": f"{corrected_pass}/12",
        "false_positive_corrections": false_positive_corrections,
        "status": result["status"],
    }, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
