#!/usr/bin/env python3
"""Static compliance checker for the v3.2 experiment definition lock.

This tool does not run experiments, APIs, dry-runs, stability runs, retrievers,
models, manual scoring, or evaluation generation. It reads source/log text and
writes a definition-compliance audit report.
"""

from __future__ import annotations

import argparse
import json
import re
from dataclasses import asdict, dataclass
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent
OUTPUT_FILE = PROJECT_ROOT / "results_v3/min_exec_v1/compliance_report.json"

SOURCE_FILES = {
    "definition_lock": PROJECT_ROOT
    / "results_v3/min_exec_v1/v3_2_experiment_definition_lock.md",
    "no_retrieval": PROJECT_ROOT / "run_no_retrieval_tests_v3.py",
    "structured_path": PROJECT_ROOT / "run_structured_path_tests_v3.py",
    "evidence_constrained": PROJECT_ROOT / "run_evidence_constrained_path_tests_v3.py",
    "minimal_execution": PROJECT_ROOT / "minimal_execution_v1.py",
    "evaluation_engine": PROJECT_ROOT / "evaluation_engine_v1.py",
}

LOG_ROOT = PROJECT_ROOT / "results_v3/min_exec_v1"


@dataclass(frozen=True)
class MatchRecord:
    source: str
    line: int
    signal: str
    text: str
    weight: float


STRUCTURED_FORBIDDEN_SIGNALS = {
    "verified": 0.08,
    "verification_note": 0.10,
    "support_type": 0.10,
    "reasoning_paths": 0.08,
    "fully_supported": 0.10,
    "missing_edges": 0.10,
    "topic rerank": 0.15,
    "topic_prior": 0.10,
    "KG metadata": 0.10,
    "path metadata": 0.10,
}

NO_RETRIEVAL_PATTERNS = {
    "triple_id": re.compile(r"\btriple_id\b|TV3_\d+|T\d{3}"),
    "path_id": re.compile(r"\bpath_id\b|PV3_\d+|P\d{3}"),
    "kg_reference": re.compile(r"\bKG\b|LightRAG|知识库|三元组|reasoning paths|检索"),
    "retrieval_token": re.compile(r"allowed IDs|source_id|retrieved|retrieval context"),
}

EVIDENCE_BOUNDARY_PATTERNS = {
    "actionization leakage": re.compile(
        r"(?<!不)(?:建议|可以|应当|需要|采取|执行|进行).{0,24}"
        r"(?:恢复投喂|加量|降低投喂|减少投喂|清理残饵|换水|用药|消毒|设备|自动控制)"
    ),
    "feeding recommendation expansion": re.compile(
        r"(?:恢复正常投喂|逐步恢复投喂|增加投喂量|降低投喂量|减少投喂量|暂停投喂)"
    ),
    "implicit control instruction": re.compile(
        r"(?:自动控制|自动执行|设备启停|启动.{0,8}设备|关闭.{0,8}设备|固定流程|操作清单)"
    ),
    "threshold/dose/device implication": re.compile(
        r"(?:阈值|剂量|投喂比例|换水比例|mg/L|%|增氧机|过滤器|泵)"
    ),
}

NEGATION_HINTS = [
    "不",
    "不得",
    "不能",
    "禁止",
    "严禁",
    "未",
    "无",
    "避免",
    "只用于",
    "only",
    "not ",
    "does not",
    "must not",
    "forbidden",
    "禁止事项",
]

NO_RETRIEVAL_ALLOWED_CONTEXT = [
    "不提供",
    "不编造",
    "不能声称",
    "是否读取",
    "：否",
    ": no",
    "does not read",
    "intentionally does not",
    "retrieval context",
    "HIDDEN_FIELD",
    "required_triple_ids",
    "required_path_ids",
    "related_triple_ids",
    "related_path_ids",
]

EVIDENCE_DETECTOR_CONTEXT_HINTS = [
    "_terms",
    "_TERMS",
    "_PATTERNS",
    "FORBIDDEN",
    "BANNED",
    "risk_terms",
    "recovery_terms",
    "forbidden_action_terms",
    "detect_",
    "replacement",
    "banned_terms",
]


def read_text(path: Path) -> str:
    if not path.exists():
        return ""
    return path.read_text(encoding="utf-8", errors="replace")


def iter_lines(named_texts: dict[str, str]):
    for source, text in named_texts.items():
        for line_number, line in enumerate(text.splitlines(), start=1):
            yield source, line_number, line


def collect_existing_logs() -> dict[str, str]:
    if not LOG_ROOT.exists():
        return {}
    logs: dict[str, str] = {}
    for path in sorted(LOG_ROOT.glob("*")):
        if path.name == OUTPUT_FILE.name or not path.is_file():
            continue
        if path.suffix not in {".json", ".jsonl", ".md", ".txt"}:
            continue
        logs[f"log:{path.name}"] = read_text(path)
    return logs


def line_has_any(line: str, terms: list[str]) -> bool:
    lowered = line.lower()
    return any(term.lower() in lowered for term in terms)


def extract_function_blocks(source: str, function_name: str) -> list[str]:
    lines = source.splitlines()
    blocks = []
    for index, line in enumerate(lines):
        stripped = line.lstrip()
        if not stripped.startswith(f"def {function_name}("):
            continue
        indent = len(line) - len(stripped)
        block = [line]
        for next_line in lines[index + 1 :]:
            next_stripped = next_line.lstrip()
            next_indent = len(next_line) - len(next_stripped)
            if next_stripped and next_indent <= indent and not next_stripped.startswith("@"):
                break
            block.append(next_line)
        blocks.append("\n".join(block))
    return blocks


def clean_mode_analysis(structured_source: str) -> dict:
    clean_metadata_forbidden = [
        "source_level",
        "verified",
        "is_verified",
        "verification_note",
        "support_type",
        "fully_supported",
        "missing_edges",
        "explanation_goal",
        "supporting_triple_ids",
    ]
    clean_topic_forbidden = [
        "QUESTION_TOPIC_HINTS",
        "topic_hints_for_record",
        "rerank_by_topic",
        "retrieve_with_topic_rerank",
        "get_item_topic",
        "topic_match",
        "topic_mismatch",
    ]
    required_tokens = [
        "--structured-lexical-baseline-lock",
        "structured_lexical_baseline_lock",
        "def retrieve_lexical_only(",
        "def format_triples_clean_lexical(",
        "def format_paths_clean_lexical(",
        "def build_prompt_clean_lexical(",
        "lexical_search_text()",
        "topic_hints = []",
        "retrieve_lexical_only(",
        "build_prompt_clean_lexical(",
        '"lexical_only"',
    ]
    clean_mode_detected = all(token in structured_source for token in required_tokens)

    lexical_blocks = extract_function_blocks(structured_source, "lexical_search_text")
    triple_formatter_blocks = extract_function_blocks(
        structured_source, "format_triples_clean_lexical"
    )
    path_formatter_blocks = extract_function_blocks(
        structured_source, "format_paths_clean_lexical"
    )
    prompt_blocks = extract_function_blocks(structured_source, "build_prompt_clean_lexical")
    retrieval_blocks = extract_function_blocks(structured_source, "retrieve_lexical_only")

    metadata_blocks = "\n".join(
        lexical_blocks + triple_formatter_blocks + path_formatter_blocks + prompt_blocks
    )
    retrieval_clean_blocks = "\n".join(retrieval_blocks)

    metadata_leaks = [
        token for token in clean_metadata_forbidden if token in metadata_blocks
    ]
    topic_rerank_leaks = [
        token for token in clean_topic_forbidden if token in retrieval_clean_blocks
    ]
    clean_branch_tokens_present = all(
        token in structured_source
        for token in [
            "if structured_lexical_baseline_lock:",
            "topic_hints = []",
            "retrieve_lexical_only(",
            "build_prompt_clean_lexical(",
        ]
    )
    lexical_only_reason_present = '"lexical_only"' in structured_source
    clean_prompt_metadata_free = not metadata_leaks
    clean_retrieval_topic_free = not topic_rerank_leaks
    clean_mode_isolation_ready = (
        clean_mode_detected
        and clean_branch_tokens_present
        and lexical_only_reason_present
        and clean_prompt_metadata_free
        and clean_retrieval_topic_free
    )
    return {
        "clean_mode_detected": clean_mode_detected,
        "clean_mode_isolation_ready": clean_mode_isolation_ready,
        "clean_branch_tokens_present": clean_branch_tokens_present,
        "lexical_only_reason_present": lexical_only_reason_present,
        "clean_prompt_metadata_free": clean_prompt_metadata_free,
        "clean_retrieval_topic_free": clean_retrieval_topic_free,
        "clean_metadata_leaks": metadata_leaks,
        "clean_topic_rerank_leaks": topic_rerank_leaks,
    }


def find_structured_contamination(structured_texts: dict[str, str]) -> list[MatchRecord]:
    matches: list[MatchRecord] = []
    signal_patterns = {
        "verified": re.compile(r"\bverified\b|\bis_verified\b"),
        "verification_note": re.compile(r"\bverification_note\b"),
        "support_type": re.compile(r"\bsupport_type\b"),
        "reasoning_paths": re.compile(r"reasoning paths|reasoning_paths"),
        "fully_supported": re.compile(r"\bfully_supported\b"),
        "missing_edges": re.compile(r"\bmissing_edges\b"),
        "topic rerank": re.compile(r"topic rerank|topic_rerank|rerank_by_topic|retrieve_with_topic_rerank"),
        "topic_prior": re.compile(r"topic_prior|topic_hints|QUESTION_TOPIC_HINTS"),
        "KG metadata": re.compile(r"KG metadata|source_level|verification|support_type"),
        "path metadata": re.compile(r"path metadata|explanation_goal|supporting_triple_ids|fully_supported|missing_edges"),
    }
    for source, line_number, line in iter_lines(structured_texts):
        for signal, pattern in signal_patterns.items():
            if pattern.search(line):
                matches.append(
                    MatchRecord(
                        source=source,
                        line=line_number,
                        signal=signal,
                        text=line.strip(),
                        weight=STRUCTURED_FORBIDDEN_SIGNALS[signal],
                    )
                )
    return matches


def contamination_score(matches: list[MatchRecord]) -> float:
    return round(min(1.0, sum(match.weight for match in matches)), 4)


def find_no_retrieval_leaks(no_retrieval_texts: dict[str, str]) -> list[MatchRecord]:
    leaks: list[MatchRecord] = []
    for source, line_number, line in iter_lines(no_retrieval_texts):
        if line_has_any(line, NO_RETRIEVAL_ALLOWED_CONTEXT):
            continue
        for signal, pattern in NO_RETRIEVAL_PATTERNS.items():
            if pattern.search(line):
                leaks.append(
                    MatchRecord(
                        source=source,
                        line=line_number,
                        signal=signal,
                        text=line.strip(),
                        weight=1.0,
                    )
                )
    return leaks


def find_evidence_boundary_violations(evidence_texts: dict[str, str]) -> list[MatchRecord]:
    violations: list[MatchRecord] = []
    for source, line_number, line in iter_lines(evidence_texts):
        stripped = line.strip()
        if line_has_any(line, EVIDENCE_DETECTOR_CONTEXT_HINTS):
            continue
        if (
            stripped.startswith(('"', "'", 'r"', "r'", "(", '("', "('"))
            and stripped.endswith((",", "),"))
        ):
            continue
        if stripped.startswith(('r"', "r'")):
            continue
        if stripped.startswith(("elif _contains_term", "if _contains_term")):
            continue
        if "=" in line and "[" in line:
            continue
        for signal, pattern in EVIDENCE_BOUNDARY_PATTERNS.items():
            if not pattern.search(line):
                continue
            if line_has_any(line, NEGATION_HINTS):
                continue
            violations.append(
                MatchRecord(
                    source=source,
                    line=line_number,
                    signal=signal,
                    text=line.strip(),
                    weight=0.12,
                )
            )
    return violations


def boundary_violation_score(matches: list[MatchRecord]) -> float:
    return round(min(1.0, sum(match.weight for match in matches)), 4)


def validate_retrieval_isolation(structured_source: str) -> tuple[bool, dict[str, bool]]:
    lexical_signals_present = all(
        token in structured_source
        for token in ["tfidf_vector", "keyword_terms", "cosine"]
    )
    topic_rerank_active = any(
        token in structured_source
        for token in ["rerank_by_topic", "retrieve_with_topic_rerank", "topic_hints_for_record"]
    )
    kg_fields_in_ranking_text = any(
        token in structured_source
        for token in [
            "verified",
            "verification_note",
            "support_type",
            "fully_supported",
            "missing_edges",
            "explanation_goal",
        ]
    )
    prompt_metadata_leak = any(
        token in structured_source
        for token in [
            "source_level: {triple.source_level}; verified",
            "verification_note:",
            "support_type:",
            "fully_supported:",
            "missing_edges:",
            "explanation_goal:",
        ]
    )
    details = {
        "lexical_signals_present": lexical_signals_present,
        "rerank_logic_still_active_in_structured_path": topic_rerank_active,
        "kg_structural_fields_present": kg_fields_in_ranking_text,
        "kg_metadata_leaking_into_prompt": prompt_metadata_leak,
    }
    return (
        lexical_signals_present
        and not topic_rerank_active
        and not kg_fields_in_ranking_text
        and not prompt_metadata_leak,
        details,
    )


def detect_evaluation_retrieval_coupling(
    structured_source: str,
    evidence_source: str,
    minimal_execution_source: str,
) -> dict[str, bool]:
    retrieval_blocks = []
    for source in [structured_source, evidence_source]:
        for function_name in [
            "retrieve_with_topic_rerank",
            "retrieve(",
            "run_records",
            "build_prompt",
        ]:
            index = source.find(f"def {function_name}")
            if index != -1:
                retrieval_blocks.append(source[index : index + 3000])
    joined_retrieval_blocks = "\n".join(retrieval_blocks)
    evaluation_inside_retrieval = any(
        token in joined_retrieval_blocks
        for token in ["evaluate_runner_result", "evaluate_runner_results", "write_evaluation_scores"]
    )
    minimal_eval_after_runner = (
        minimal_execution_source.find("results = run_path")
        < minimal_execution_source.find("evaluate_runner_result")
        if "results = run_path" in minimal_execution_source
        and "evaluate_runner_result" in minimal_execution_source
        else False
    )
    return {
        "evaluation_influencing_retrieval": evaluation_inside_retrieval,
        "minimal_execution_evaluates_after_runner": minimal_eval_after_runner,
    }


def final_decision(
    *,
    structured_clean: bool,
    no_retrieval_leak: bool,
    evidence_score: float,
    retrieval_isolation_valid: bool,
    evaluation_coupled: bool,
    clean_mode_isolation_ready: bool,
) -> str:
    if no_retrieval_leak or evaluation_coupled:
        return "CRITICAL_VIOLATION"
    if clean_mode_isolation_ready and evidence_score < 0.35:
        return "DEFINITION_COMPLIANT"
    if not structured_clean and not retrieval_isolation_valid:
        return "CRITICAL_VIOLATION"
    if not structured_clean or evidence_score >= 0.35 or not retrieval_isolation_valid:
        return "PARTIAL_VIOLATION"
    return "DEFINITION_COMPLIANT"


def build_report() -> dict:
    sources = {name: read_text(path) for name, path in SOURCE_FILES.items()}
    logs = collect_existing_logs()

    structured_texts = {
        "run_structured_path_tests_v3.py": sources["structured_path"],
    }
    structured_texts.update(
        {name: text for name, text in logs.items() if "structured" in name}
    )

    no_retrieval_texts = {
        "run_no_retrieval_tests_v3.py": sources["no_retrieval"],
    }
    no_retrieval_texts.update(
        {name: text for name, text in logs.items() if "no_retrieval" in name or "no-retrieval" in name}
    )

    evidence_texts = {
        "run_evidence_constrained_path_tests_v3.py": sources["evidence_constrained"],
    }
    evidence_texts.update(
        {name: text for name, text in logs.items() if "evidence" in name}
    )

    structured_matches = find_structured_contamination(structured_texts)
    legacy_structured_score = contamination_score(structured_matches)
    structured_threshold = 0.30
    legacy_structured_clean = legacy_structured_score < structured_threshold
    clean_mode = clean_mode_analysis(sources["structured_path"])
    structured_score = 0.0 if clean_mode["clean_mode_isolation_ready"] else 1.0
    structured_clean = clean_mode["clean_mode_isolation_ready"]

    no_retrieval_leaks = find_no_retrieval_leaks(no_retrieval_texts)
    no_retrieval_leak_flag = bool(no_retrieval_leaks)

    evidence_violations = find_evidence_boundary_violations(evidence_texts)
    evidence_score = boundary_violation_score(evidence_violations)

    retrieval_isolation_valid, retrieval_details = validate_retrieval_isolation(
        sources["structured_path"]
    )
    clean_retrieval_isolation_valid = clean_mode["clean_mode_isolation_ready"]
    evaluation_coupling = detect_evaluation_retrieval_coupling(
        sources["structured_path"],
        sources["evidence_constrained"],
        sources["minimal_execution"],
    )

    decision = final_decision(
        structured_clean=structured_clean,
        no_retrieval_leak=no_retrieval_leak_flag,
        evidence_score=evidence_score,
        retrieval_isolation_valid=clean_retrieval_isolation_valid,
        evaluation_coupled=evaluation_coupling["evaluation_influencing_retrieval"],
        clean_mode_isolation_ready=clean_mode["clean_mode_isolation_ready"],
    )
    global_status = "PASS" if decision == "DEFINITION_COMPLIANT" else "FAIL"

    interpretation = {
        "structured_path_baseline_contaminated": not structured_clean,
        "structured_path_interpretation": (
            "structured-path clean mode is not isolated under the v3.2 definition lock."
            if not structured_clean
            else (
                "structured-path legacy mode remains contaminated, but the opt-in clean "
                "structured lexical baseline mode is statically isolated."
            )
        ),
        "evidence_constrained_semantic_leakage": evidence_score >= 0.35,
        "evidence_constrained_interpretation": (
            "evidence-constrained has unguarded action/control leakage patterns."
            if evidence_score >= 0.35
            else "evidence-constrained boundary controls are present; no high static leakage score."
        ),
        "no_retrieval_implicit_kg_pollution": no_retrieval_leak_flag,
        "no_retrieval_interpretation": (
            "no-retrieval contains unguarded KG/retrieval token leakage."
            if no_retrieval_leak_flag
            else "no-retrieval shows no unguarded KG/retrieval leakage in static scan."
        ),
        "definition_lock_enforced_in_implementation": decision == "DEFINITION_COMPLIANT",
        "definition_lock_interpretation": (
            "v3.2 definition lock is not strictly enforced at implementation level."
            if decision != "DEFINITION_COMPLIANT"
            else "v3.2 definition lock appears strictly enforced."
        ),
    }

    report = {
        "structured_path": {
            "contamination_score": structured_score,
            "is_clean": structured_clean,
            "threshold": structured_threshold,
            "clean_mode_detected": clean_mode["clean_mode_detected"],
            "clean_mode_isolation_ready": clean_mode["clean_mode_isolation_ready"],
            "legacy_mode_contaminated": not legacy_structured_clean,
            "legacy_contamination_score": legacy_structured_score,
        },
        "no_retrieval": {
            "leak_flag": no_retrieval_leak_flag,
        },
        "evidence_constrained": {
            "boundary_violation_score": evidence_score,
        },
        "global_status": global_status,
        "interpretation_layer": interpretation,
        "prohibited_behavior_checks": {
            "rerank_logic_still_active_in_structured_path": retrieval_details[
                "rerank_logic_still_active_in_structured_path"
            ],
            "rerank_logic_still_active_in_clean_mode": not clean_mode[
                "clean_retrieval_topic_free"
            ],
            "kg_metadata_leaking_into_prompt": retrieval_details[
                "kg_metadata_leaking_into_prompt"
            ],
            "kg_metadata_leaking_into_clean_prompt": not clean_mode[
                "clean_prompt_metadata_free"
            ],
            "evaluation_influencing_retrieval": evaluation_coupling[
                "evaluation_influencing_retrieval"
            ],
        },
        "retrieval_isolation_validation": {
            "retrieval_isolation_valid": clean_retrieval_isolation_valid,
            "legacy_retrieval_isolation_valid": retrieval_isolation_valid,
            **retrieval_details,
            **clean_mode,
        },
        "final_decision": decision,
        "details": {
            "structured_path_matches": [asdict(match) for match in structured_matches[:80]],
            "structured_path_match_count": len(structured_matches),
            "no_retrieval_leaks": [asdict(match) for match in no_retrieval_leaks[:40]],
            "no_retrieval_leak_count": len(no_retrieval_leaks),
            "evidence_boundary_violations": [
                asdict(match) for match in evidence_violations[:80]
            ],
            "evidence_boundary_violation_count": len(evidence_violations),
            "evaluation_coupling": evaluation_coupling,
            "source_files": {name: str(path) for name, path in SOURCE_FILES.items()},
        },
    }
    return report


def write_report(report: dict, output_file: Path = OUTPUT_FILE) -> Path:
    output_file.parent.mkdir(parents=True, exist_ok=True)
    output_file.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    return output_file


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Check v3.2 experiment definition-lock compliance without running experiments."
    )
    parser.add_argument("--output", type=Path, default=OUTPUT_FILE)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    output_file = write_report(build_report(), args.output)
    print(f"Compliance report saved to: {output_file}")


if __name__ == "__main__":
    main()
