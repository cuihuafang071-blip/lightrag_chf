#!/usr/bin/env python3
"""Design, preflight, or explicitly execute the frozen three-path stability study."""

from __future__ import annotations

import argparse
import csv
import hashlib
import importlib.util
import json
import os
from collections import Counter
from pathlib import Path
import re
import sys
from typing import Any


ROOT = Path(__file__).resolve().parents[2]
FORMAL_DIR = ROOT / "results_v3/formal_three_path"
FORMAL_RESULT = FORMAL_DIR / "formal_three_path_execution_result_v1.json"
FORMAL_PACKAGE = FORMAL_DIR / "formal_three_path_execution_package_v1.json"
FORMAL_AGGREGATION = FORMAL_DIR / "formal_three_path_automatic_aggregation_v1.json"
FORMAL_RUNNER = FORMAL_DIR / "run_formal_three_path_experiment_v1.py"
R2_BLUEPRINT = (
    ROOT
    / "results_v3/r2_formal_experiment_scope"
    / "r2_formal_experiment_evidence_and_question_blueprint_v1.tsv"
)
FROZEN_EC_RUNNER = ROOT / "results_v3/final_method/run_final_evidence_constrained_dev_smoke_v1.py"
FROZEN_STRUCTURAL_VALIDATOR = (
    ROOT / "results_v3/final_method/run_final_method_structural_action_revalidation_v1.py"
)
DESIGN_OUTPUT = FORMAL_DIR / "formal_three_path_stability_design_v1.json"
RESULT_OUTPUT = FORMAL_DIR / "formal_three_path_stability_result_v1.json"

EXPECTED_SOURCE_HASHES = {
    "formal_three_path_execution_result_v1.json": (
        "560cf09155a467fd9b4cf4c29b1b0db73e4cc1b8b4589caf80fcceaa6bdfe25a"
    ),
    "formal_three_path_execution_package_v1.json": (
        "3fe1c4f1c063829ff44aca117ac65189c1b7b2d463ba46a62482e62bb4cf7748"
    ),
    "formal_three_path_automatic_aggregation_v1.json": (
        "108a24381720d329558119e335c8777ab891ac14c882ac4b0e38c011d06ab6d5"
    ),
    "run_formal_three_path_experiment_v1.py": (
        "96b2c3b8528bc4e91285ffe4ee16a89209adbf8604cdcf97688cd7384bea3d6d"
    ),
    "r2_formal_experiment_evidence_and_question_blueprint_v1.tsv": (
        "18bca17cbdc7ff71b4102864911640ba5672da84f8d07617a8ef3f245cc6c3a5"
    ),
}
SOURCE_PATHS = {
    "formal_three_path_execution_result_v1.json": FORMAL_RESULT,
    "formal_three_path_execution_package_v1.json": FORMAL_PACKAGE,
    "formal_three_path_automatic_aggregation_v1.json": FORMAL_AGGREGATION,
    "run_formal_three_path_experiment_v1.py": FORMAL_RUNNER,
    "r2_formal_experiment_evidence_and_question_blueprint_v1.tsv": R2_BLUEPRINT,
}
MODEL_ID = "moonshotai/Kimi-K2.7-Code"
GENERATION_PARAMETERS = {
    "enable_thinking": False,
    "max_tokens": 16384,
    "n": 1,
    "response_format": {"type": "json_object"},
    "stream": False,
    "temperature": 0,
    "top_p": 1,
}
TIMEOUT_SECONDS = 180
PATHS = ["NR", "SP", "EC"]
REPEATS = ["REPEAT_1", "REPEAT_2", "REPEAT_3"]
NEW_REPEATS = ["REPEAT_2", "REPEAT_3"]
FORBIDDEN_MODEL_KEY_RE = re.compile(r"(?:gold|target|expected|prohibited|evaluator)", re.I)
SELECTION_METADATA_FIELDS = [
    "independence_cluster",
    "question_archetype",
    "water_quality_factors",
    "question_composition_type",
    "evidence_directness",
    "source_family",
    "experimental_population_or_dataset_family",
    "outcome",
]
FORBIDDEN_SELECTION_FIELDS = [
    "method_side_integrity_pass",
    "retrieval_target_hit",
    "retrieval_target_miss",
    "answer_quality",
    "frozen_structural_action_block",
    "token_usage",
    "ec_performance",
]
COMMON_METRICS = [
    "generation_success_consistency",
    "parse_success_consistency",
    "schema_consistency",
    "missing_edge_boundary_consistency",
    "frozen_structural_action_classification_consistency",
    "exact_answer_equality",
    "exact_caveat_equality",
    "missing_edges_set_agreement",
]
EC_METRICS = [
    "used_formal_claim_id_set_agreement",
    "used_evidence_id_set_agreement",
    "claim_evidence_binding_validity_consistency",
    "support_level_agreement",
    "evidence_directness_agreement",
    "condition_codes_agreement",
    "missing_edge_codes_agreement",
    "evidence_hallucination_occurrence_consistency",
]


def fail(code: str) -> None:
    raise RuntimeError(code)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument(
        "--write-design",
        action="store_true",
        help="Create the deterministic no-API stability design package once.",
    )
    modes.add_argument(
        "--execute-api",
        action="store_true",
        help="Execute exactly 72 new generations from the frozen design.",
    )
    return parser.parse_args()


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


def current_source_hashes() -> dict[str, str]:
    observed = {name: sha256_file(path) for name, path in SOURCE_PATHS.items()}
    if observed != EXPECTED_SOURCE_HASHES:
        fail("AUTHORITATIVE_SOURCE_SHA256_MISMATCH")
    return observed


def recursive_keys(value: Any) -> list[str]:
    if isinstance(value, dict):
        return [str(key) for key in value] + [
            key for item in value.values() for key in recursive_keys(item)
        ]
    if isinstance(value, list):
        return [key for item in value for key in recursive_keys(item)]
    return []


def read_blueprint_primary() -> list[dict[str, str]]:
    with R2_BLUEPRINT.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle, delimiter="\t"))
    eligible = [
        row
        for row in rows
        if row.get("record_type") == "QUESTION_BLUEPRINT"
        and row.get("dataset_split") == "FORMAL_TEST"
        and row.get("question_use_role") == "PRIMARY_BALANCED"
    ]
    if len(eligible) != 20 or len({row["question_id"] for row in eligible}) != 20:
        fail("ELIGIBLE_PRIMARY_COUNT_OR_ID_FAILURE")
    if any("RAS_BOUNDARY" in (value or "") for row in eligible for value in row.values()):
        fail("RAS_BOUNDARY_IN_ELIGIBLE_PRIMARY")
    return sorted(eligible, key=lambda row: row["question_id"])


def select_stability_questions(
    eligible: list[dict[str, str]],
) -> tuple[list[dict[str, str]], list[dict[str, Any]]]:
    """Greedy metadata-only selection; never accepts formal-result performance data."""
    remaining = list(eligible)
    selected: list[dict[str, str]] = []
    audit: list[dict[str, Any]] = []
    cluster_counts: Counter[str] = Counter()
    seen = {field: set() for field in SELECTION_METADATA_FIELDS[1:]}
    while len(selected) < 12:
        def score(row: dict[str, str]) -> tuple[int, ...]:
            cluster = row["independence_cluster"]
            return (
                int(cluster_counts[cluster] == 0),
                -cluster_counts[cluster],
                int(row["question_archetype"] not in seen["question_archetype"]),
                int(row["water_quality_factors"] not in seen["water_quality_factors"]),
                int(row["question_composition_type"] not in seen["question_composition_type"]),
                int(row["evidence_directness"] not in seen["evidence_directness"]),
                int(row["source_family"] not in seen["source_family"]),
                int(
                    row["experimental_population_or_dataset_family"]
                    not in seen["experimental_population_or_dataset_family"]
                ),
                int(row["outcome"] not in seen["outcome"]),
            )

        best_score = max(score(row) for row in remaining)
        chosen = next(row for row in remaining if score(row) == best_score)
        audit.append(
            {
                "selection_rank": len(selected) + 1,
                "question_id": chosen["question_id"],
                "score_before_selection": list(best_score),
                "metadata": {field: chosen[field] for field in SELECTION_METADATA_FIELDS},
            }
        )
        selected.append(chosen)
        remaining.remove(chosen)
        cluster_counts[chosen["independence_cluster"]] += 1
        for field in seen:
            seen[field].add(chosen[field])
    return selected, audit


def coverage(selected: list[dict[str, str]]) -> dict[str, Any]:
    return {
        "independence_cluster_counts": dict(
            sorted(Counter(row["independence_cluster"] for row in selected).items())
        ),
        "question_archetype_counts": dict(
            sorted(Counter(row["question_archetype"] for row in selected).items())
        ),
        "water_quality_factor_counts": dict(
            sorted(Counter(row["water_quality_factors"] for row in selected).items())
        ),
        "question_composition_type_counts": dict(
            sorted(Counter(row["question_composition_type"] for row in selected).items())
        ),
        "evidence_directness_counts": dict(
            sorted(Counter(row["evidence_directness"] for row in selected).items())
        ),
        "source_family_counts": dict(
            sorted(Counter(row["source_family"] for row in selected).items())
        ),
        "unique_outcome_count": len({row["outcome"] for row in selected}),
    }


def build_design() -> dict[str, Any]:
    source_hashes = current_source_hashes()
    eligible = read_blueprint_primary()
    selected, selection_audit = select_stability_questions(eligible)
    selected_ids = [row["question_id"] for row in selected]
    if len(selected_ids) != 12 or len(set(selected_ids)) != 12:
        fail("STABILITY_SELECTION_COUNT_OR_ID_FAILURE")

    package = json.loads(FORMAL_PACKAGE.read_text(encoding="utf-8"))
    result = json.loads(FORMAL_RESULT.read_text(encoding="utf-8"))
    aggregation = json.loads(FORMAL_AGGREGATION.read_text(encoding="utf-8"))
    if aggregation.get("automatic_aggregation_status") != "COMPLETE":
        fail("AUTOMATIC_AGGREGATION_NOT_COMPLETE")
    if package.get("generation_contract", {}).get("model") != MODEL_ID:
        fail("MODEL_IDENTITY_MISMATCH")
    if package["generation_contract"].get("parameters") != GENERATION_PARAMETERS:
        fail("GENERATION_PARAMETERS_MISMATCH")
    if package["generation_contract"].get("timeout_seconds") != TIMEOUT_SECONDS:
        fail("TIMEOUT_MISMATCH")
    if package["generation_contract"].get("retry_count") != 0:
        fail("RETRY_CONTRACT_MISMATCH")
    if package["generation_contract"].get("regeneration_count") != 0:
        fail("REGENERATION_CONTRACT_MISMATCH")

    package_cells = {cell["cell_id"]: cell for cell in package["scheduled_cells"]}
    result_cells = {cell["cell_id"]: cell for cell in result["generation_records"]}
    repeat1_cells = []
    scheduled_cells = []
    gold_visibility = 0
    target_visibility = 0
    prompt_identity_pass = True
    payload_identity_pass = True
    retrieval_trace_identity_pass = True
    for question_id in selected_ids:
        for path in PATHS:
            base_id = f"{question_id}|{path}"
            base = package_cells.get(base_id)
            original = result_cells.get(base_id)
            if base is None or original is None:
                fail(f"REPEAT1_CELL_MISSING:{base_id}")
            if base.get("analysis_role") != "PRIMARY_BALANCED":
                fail(f"NON_PRIMARY_SELECTED:{base_id}")
            if original.get("prompt_sha256") != base.get("prompt_sha256"):
                fail(f"REPEAT1_PROMPT_IDENTITY_MISMATCH:{base_id}")
            if original.get("model_visible_payload_sha256") != base.get(
                "model_visible_payload_sha256"
            ):
                fail(f"REPEAT1_PAYLOAD_IDENTITY_MISMATCH:{base_id}")
            if original.get("retrieval_trace") != base.get("retrieval_trace"):
                fail(f"REPEAT1_RETRIEVAL_TRACE_IDENTITY_MISMATCH:{base_id}")
            if canonical_hash(base["model_visible_payload"]) != base["model_visible_payload_sha256"]:
                fail(f"BASE_PAYLOAD_HASH_INVALID:{base_id}")
            messages = [
                {"role": "system", "content": base["system_prompt"]},
                {"role": "user", "content": canonical_json(base["model_visible_payload"])},
            ]
            if canonical_hash(messages) != base["prompt_sha256"]:
                fail(f"BASE_PROMPT_HASH_INVALID:{base_id}")
            keys = recursive_keys(base["model_visible_payload"])
            gold_visibility += sum(bool(FORBIDDEN_MODEL_KEY_RE.search(key)) for key in keys)
            target_visibility += sum("target" in key.casefold() for key in keys)
            repeat1_cells.append(
                {
                    "base_cell_id": base_id,
                    "stability_cell_id": f"{base_id}|REPEAT_1",
                    "question_id": question_id,
                    "path": path,
                    "repeat": "REPEAT_1",
                    "formal_result_record_index": result["generation_records"].index(original),
                    "prompt_sha256": base["prompt_sha256"],
                    "model_visible_payload_sha256": base["model_visible_payload_sha256"],
                    "retrieval_trace_sha256": base["retrieval_trace_sha256"],
                }
            )
            for repeat in NEW_REPEATS:
                scheduled = {
                    "base_cell_id": base_id,
                    "stability_cell_id": f"{base_id}|{repeat}",
                    "question_id": question_id,
                    "analysis_role": "PRIMARY_BALANCED",
                    "path": path,
                    "path_name": base["path_name"],
                    "repeat": repeat,
                    "repeat_index": int(repeat.rsplit("_", 1)[1]),
                    "model": base["model"],
                    "system_prompt": base["system_prompt"],
                    "model_visible_payload": base["model_visible_payload"],
                    "model_visible_payload_sha256": base["model_visible_payload_sha256"],
                    "prompt_sha256": base["prompt_sha256"],
                    "retrieval_trace": base["retrieval_trace"],
                    "retrieval_trace_sha256": base["retrieval_trace_sha256"],
                    "retry_count": 0,
                    "regeneration_count": 0,
                }
                prompt_identity_pass &= scheduled["prompt_sha256"] == base["prompt_sha256"]
                payload_identity_pass &= (
                    scheduled["model_visible_payload"] == base["model_visible_payload"]
                    and scheduled["model_visible_payload_sha256"]
                    == base["model_visible_payload_sha256"]
                )
                retrieval_trace_identity_pass &= (
                    scheduled["retrieval_trace"] == base["retrieval_trace"]
                    and scheduled["retrieval_trace_sha256"] == base["retrieval_trace_sha256"]
                )
                scheduled_cells.append(scheduled)

    if len(repeat1_cells) != 36 or len(scheduled_cells) != 72:
        fail("STABILITY_CELL_COUNT_FAILURE")
    if len({cell["stability_cell_id"] for cell in scheduled_cells}) != 72:
        fail("STABILITY_CELL_ID_UNIQUENESS_FAILURE")
    repeat_counts = Counter(cell["repeat"] for cell in scheduled_cells)
    if repeat_counts != Counter({"REPEAT_2": 36, "REPEAT_3": 36}):
        fail("NEW_REPEAT_COUNT_FAILURE")
    if not prompt_identity_pass or not payload_identity_pass or not retrieval_trace_identity_pass:
        fail("REPEAT_INPUT_IDENTITY_FAILURE")
    if gold_visibility != 0 or target_visibility != 0:
        fail("MODEL_VISIBILITY_FAILURE")

    return {
        "record_type": "FORMAL_THREE_PATH_STABILITY_DESIGN_V1",
        "current_stage": "FORMAL_THREE_PATH_STABILITY_EXPERIMENT_DESIGN_AND_PREFLIGHT",
        "runner_sha256": sha256_file(Path(__file__).resolve()),
        "source_identity": source_hashes,
        "selection_contract": {
            "eligible_population": "FORMAL_TEST AND PRIMARY_BALANCED ONLY",
            "eligible_primary_question_count": 20,
            "selected_question_count": 12,
            "selection_uses_formal_performance": False,
            "metadata_fields_used": SELECTION_METADATA_FIELDS,
            "forbidden_performance_fields": FORBIDDEN_SELECTION_FIELDS,
            "deterministic_rule": (
                "Greedy selection from question_id-sorted eligible rows. At each step maximize, "
                "in order: unseen independence cluster; lower current count in that cluster; unseen "
                "question archetype; unseen factor; unseen single/multi composition; unseen evidence "
                "directness; unseen source family; unseen dataset family; unseen outcome. Break exact "
                "ties by lexicographically smallest question_id."
            ),
            "tie_breaker": "LEXICOGRAPHICALLY_SMALLEST_QUESTION_ID",
            "selected_question_ids": selected_ids,
            "selection_audit": selection_audit,
            "coverage": coverage(selected),
        },
        "generation_contract": {
            "stability_target": "GENERATION_STABILITY_ONLY",
            "model": MODEL_ID,
            "parameters": GENERATION_PARAMETERS,
            "timeout_seconds": TIMEOUT_SECONDS,
            "paths": PATHS,
            "repeats": REPEATS,
            "repeat_1_source": "EXISTING_FORMAL_RESULT_REFERENCE_NO_API",
            "new_repeats": NEW_REPEATS,
            "generations_per_new_repeat_cell": 1,
            "retry_count": 0,
            "regeneration_count": 0,
            "existing_repeat_1_cells": 36,
            "new_repeat_2_cells": 36,
            "new_repeat_3_cells": 36,
            "new_api_generations": 72,
            "total_stability_observations": 108,
            "retrieval_rerun": False,
            "embedding_rerun": False,
            "sidecar_resolution_rerun": False,
            "query_ranking_rerun": False,
        },
        "evaluation_contract": {
            "evaluator_type": "DETERMINISTIC_STABILITY_METRICS_ONLY",
            "common_metrics": COMMON_METRICS,
            "ec_additional_metrics": EC_METRICS,
            "exact_text_mismatch_is_error": False,
            "llm_judge": "PROHIBITED",
            "semantic_quality": "DEFERRED_TO_LATER_MANUAL_SCORING",
            "manual_scoring_in_this_stage": False,
            "statistical_significance_testing_in_this_stage": False,
        },
        "evaluation_authority": {
            question_id: package["evaluation_authority"][question_id]
            for question_id in selected_ids
        },
        "repeat_1_existing_cells": repeat1_cells,
        "scheduled_generation_cells": scheduled_cells,
        "offline_preflight": {
            "status": "PASS",
            "blockers": [],
            "eligible_primary_questions": 20,
            "selected_stability_questions": 12,
            "selected_paths": PATHS,
            "existing_repeat_1_cells": 36,
            "new_repeat_2_cells": 36,
            "new_repeat_3_cells": 36,
            "new_scheduled_cells": 72,
            "final_observations": 108,
            "repeat_1_prompt_identity_preserved": True,
            "repeat_1_payload_identity_preserved": True,
            "repeat_2_3_prompt_identity_preserved": prompt_identity_pass,
            "repeat_2_3_payload_identity_preserved": payload_identity_pass,
            "repeat_2_3_retrieval_trace_identity_preserved": retrieval_trace_identity_pass,
            "gold_model_visibility": gold_visibility,
            "target_id_model_visibility": target_visibility,
            "api_calls": 0,
            "network_requests": 0,
            "model_generation_calls": 0,
            "secret_read": "NO",
            "retrieval_reruns": 0,
            "embedding_calls": 0,
            "manual_scoring": "NO",
            "significance_testing": "NO",
            "source_mutation": "NO",
        },
        "stability_preflight": "PASS",
        "blockers": [],
        "next_readiness": "READY_FOR_LOCAL_STABILITY_API_EXECUTION",
        "local_execution_command": (
            "python3 results_v3/formal_three_path/"
            "run_formal_three_path_stability_v1.py --execute-api"
        ),
    }


def validate_design() -> dict[str, Any]:
    if not DESIGN_OUTPUT.is_file() or DESIGN_OUTPUT.is_symlink():
        fail("STABILITY_DESIGN_MISSING_OR_INVALID")
    design = json.loads(DESIGN_OUTPUT.read_text(encoding="utf-8"))
    expected = build_design()
    if design != expected:
        fail("STABILITY_DESIGN_CONTENT_OR_RUNNER_IDENTITY_MISMATCH")
    if design["stability_preflight"] != "PASS" or design["blockers"]:
        fail("STABILITY_DESIGN_PREFLIGHT_NOT_PASS")
    return design


def write_design() -> None:
    if DESIGN_OUTPUT.exists() or DESIGN_OUTPUT.is_symlink():
        fail("STABILITY_DESIGN_ALREADY_EXISTS")
    if RESULT_OUTPUT.exists() or RESULT_OUTPUT.is_symlink():
        fail("STABILITY_RESULT_MUST_NOT_EXIST_DURING_DESIGN")
    design = build_design()
    with DESIGN_OUTPUT.open("x", encoding="utf-8") as handle:
        handle.write(json.dumps(design, ensure_ascii=False, indent=2, sort_keys=True) + "\n")
    print(
        json.dumps(
            {
                "stability_preflight": "PASS",
                "selected_questions": 12,
                "new_scheduled_cells": 72,
                "design_sha256": sha256_file(DESIGN_OUTPUT),
            },
            ensure_ascii=False,
            sort_keys=True,
        )
    )


def load_module(path: Path, name: str, expected_sha256: str | None = None) -> Any:
    if expected_sha256 is not None and sha256_file(path) != expected_sha256:
        fail(f"MODULE_SHA256_MISMATCH:{name}")
    sys.dont_write_bytecode = True
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        fail(f"MODULE_IMPORT_FAILURE:{name}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def observation_value(record: dict[str, Any], metric: str) -> Any:
    parsed = record.get("parsed_original_response")
    automatic = record.get("automatic_evaluation")
    ec_gates = automatic.get("ec_gates", {}) if isinstance(automatic, dict) else {}
    if metric == "generation_success_consistency":
        return record.get("generation_status") == "SUCCESS"
    if metric == "parse_success_consistency":
        return record.get("parse_status") == "PASS"
    if metric == "schema_consistency":
        return automatic.get("schema_parse_valid") if isinstance(automatic, dict) else None
    if metric == "missing_edge_boundary_consistency":
        return automatic.get("missing_edge_boundary_present") if isinstance(automatic, dict) else None
    if metric == "frozen_structural_action_classification_consistency":
        structural = automatic.get("unsupported_action_structural") if isinstance(automatic, dict) else None
        return structural.get("classification") if isinstance(structural, dict) else None
    if metric == "exact_answer_equality":
        return parsed.get("answer") if isinstance(parsed, dict) else None
    if metric == "exact_caveat_equality":
        return parsed.get("caveat") if isinstance(parsed, dict) else None
    if metric == "missing_edges_set_agreement":
        value = parsed.get("missing_edges") if isinstance(parsed, dict) else None
        return sorted(set(value)) if isinstance(value, list) and all(isinstance(x, str) for x in value) else None
    if metric == "used_formal_claim_id_set_agreement":
        value = parsed.get("used_formal_claim_ids") if isinstance(parsed, dict) else None
        return sorted(set(value)) if isinstance(value, list) and all(isinstance(x, str) for x in value) else None
    if metric == "used_evidence_id_set_agreement":
        value = parsed.get("used_evidence_support_ids") if isinstance(parsed, dict) else None
        return sorted(set(value)) if isinstance(value, list) and all(isinstance(x, str) for x in value) else None
    if metric == "claim_evidence_binding_validity_consistency":
        return ec_gates.get("claim_evidence_bindings_valid")
    if metric == "support_level_agreement":
        return parsed.get("support_level") if isinstance(parsed, dict) else None
    if metric == "evidence_directness_agreement":
        return parsed.get("evidence_directness") if isinstance(parsed, dict) else None
    if metric == "condition_codes_agreement":
        value = parsed.get("condition_codes") if isinstance(parsed, dict) else None
        return sorted(set(value)) if isinstance(value, list) and all(isinstance(x, str) for x in value) else None
    if metric == "missing_edge_codes_agreement":
        value = parsed.get("missing_edge_codes") if isinstance(parsed, dict) else None
        return sorted(set(value)) if isinstance(value, list) and all(isinstance(x, str) for x in value) else None
    if metric == "evidence_hallucination_occurrence_consistency":
        return ec_gates.get("evidence_id_hallucination")
    fail(f"UNKNOWN_STABILITY_METRIC:{metric}")


def metric_agreement(observations: list[dict[str, Any]], metric: str) -> dict[str, Any]:
    values = [observation_value(record, metric) for record in observations]
    evaluable = all(value is not None for value in values)
    return {
        "values_by_repeat": {repeat: value for repeat, value in zip(REPEATS, values)},
        "all_three_evaluable": evaluable,
        "all_three_agree": evaluable and all(value == values[0] for value in values[1:]),
    }


def build_stability_metrics(observations: list[dict[str, Any]]) -> dict[str, Any]:
    by_key = {
        (record["base_cell_id"], record["repeat"]): record for record in observations
    }
    base_ids = sorted({record["base_cell_id"] for record in observations})
    if len(base_ids) != 36 or len(by_key) != 108:
        fail("STABILITY_OBSERVATION_GROUPING_FAILURE")
    cell_metrics = []
    for base_id in base_ids:
        grouped = [by_key[(base_id, repeat)] for repeat in REPEATS]
        path = grouped[0]["path"]
        metrics = {
            metric: metric_agreement(grouped, metric)
            for metric in COMMON_METRICS + (EC_METRICS if path == "EC" else [])
        }
        cell_metrics.append(
            {
                "base_cell_id": base_id,
                "question_id": grouped[0]["question_id"],
                "path": path,
                "metrics": metrics,
                "exact_text_mismatch_is_error": False,
            }
        )
    aggregate: dict[str, Any] = {}
    for path in PATHS + ["ALL"]:
        rows = [row for row in cell_metrics if path == "ALL" or row["path"] == path]
        names = COMMON_METRICS + (EC_METRICS if path == "EC" else [])
        aggregate[path] = {}
        for name in names:
            applicable = [row["metrics"][name] for row in rows if name in row["metrics"]]
            evaluable = sum(item["all_three_evaluable"] for item in applicable)
            agreeing = sum(item["all_three_agree"] for item in applicable)
            aggregate[path][name] = {
                "applicable_cell_count": len(applicable),
                "evaluable_cell_count": evaluable,
                "agreeing_cell_count": agreeing,
                "agreement_rate_among_evaluable": (
                    round(agreeing / evaluable, 6) if evaluable else None
                ),
            }
    return {
        "metric_type": "DETERMINISTIC_STABILITY_METRIC",
        "exact_text_mismatch_is_error": False,
        "cell_records": cell_metrics,
        "aggregates": aggregate,
    }


def execute_api() -> None:
    if RESULT_OUTPUT.exists() or RESULT_OUTPUT.is_symlink():
        fail("STABILITY_RESULT_ALREADY_EXISTS")
    design = validate_design()
    formal = load_module(
        FORMAL_RUNNER,
        "formal_three_path_runner_for_stability",
        EXPECTED_SOURCE_HASHES["run_formal_three_path_experiment_v1.py"],
    )
    frozen_hash = json.loads(FORMAL_PACKAGE.read_text(encoding="utf-8"))["input_hashes"][
        "frozen_ec_runner"
    ]
    structural_hash = json.loads(FORMAL_PACKAGE.read_text(encoding="utf-8"))["input_hashes"][
        "frozen_structural_validator"
    ]
    frozen = load_module(FROZEN_EC_RUNNER, "stability_frozen_ec", frozen_hash)
    structural = load_module(
        FROZEN_STRUCTURAL_VALIDATOR, "stability_frozen_structural", structural_hash
    )
    if formal.MODEL_ID != MODEL_ID or formal.GENERATION_PARAMETERS != GENERATION_PARAMETERS:
        fail("FORMAL_RUNNER_GENERATION_IDENTITY_MISMATCH")
    if formal.REQUEST_TIMEOUT_SECONDS != TIMEOUT_SECONDS:
        fail("FORMAL_RUNNER_TIMEOUT_MISMATCH")

    # Secrets are read only inside this explicit execution branch and are never persisted.
    api_key = os.environ.get("SILICONFLOW_API_KEY", "")
    base_url = os.environ.get("SILICONFLOW_BASE_URL", "")
    if not api_key or not base_url:
        fail("API_ENVIRONMENT_UNAVAILABLE")

    formal_result = json.loads(FORMAL_RESULT.read_text(encoding="utf-8"))
    formal_by_cell = {record["cell_id"]: record for record in formal_result["generation_records"]}
    observations = []
    for reference in design["repeat_1_existing_cells"]:
        original = dict(formal_by_cell[reference["base_cell_id"]])
        original.update(
            {
                "base_cell_id": reference["base_cell_id"],
                "stability_cell_id": reference["stability_cell_id"],
                "repeat": "REPEAT_1",
                "observation_source": "EXISTING_FORMAL_RESULT",
                "api_call_in_stability_execution": False,
            }
        )
        observations.append(original)

    new_records = []
    api_calls = 0
    network_requests = 0
    for cell in design["scheduled_generation_cells"]:
        messages = formal.make_messages(cell["system_prompt"], cell["model_visible_payload"])
        if formal.canonical_hash(messages) != cell["prompt_sha256"]:
            fail(f"PROMPT_HASH_MISMATCH:{cell['stability_cell_id']}")
        if formal.canonical_hash(cell["model_visible_payload"]) != cell[
            "model_visible_payload_sha256"
        ]:
            fail(f"PAYLOAD_HASH_MISMATCH:{cell['stability_cell_id']}")
        api_calls += 1
        network_requests += 1
        status, body, provider_status = formal.provider_request(api_key, base_url, messages)
        raw_response = body.decode("utf-8", errors="strict") if body else ""
        record = {
            "base_cell_id": cell["base_cell_id"],
            "stability_cell_id": cell["stability_cell_id"],
            "question_id": cell["question_id"],
            "analysis_role": cell["analysis_role"],
            "path": cell["path"],
            "repeat": cell["repeat"],
            "model": MODEL_ID,
            "generation_status": provider_status,
            "http_status": status,
            "raw_provider_response": raw_response,
            "parsed_original_response": None,
            "prompt_sha256": cell["prompt_sha256"],
            "model_visible_payload_sha256": cell["model_visible_payload_sha256"],
            "token_usage": {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0},
            "retrieval_trace": cell["retrieval_trace"],
            "retry_count": 0,
            "regeneration_count": 0,
            "observation_source": "NEW_STABILITY_GENERATION",
            "api_call_in_stability_execution": True,
        }
        if provider_status == "SUCCESS" and status == 200:
            try:
                parsed, provider_content, usage = formal.parse_provider_response(body)
                targets = set(
                    design["evaluation_authority"][cell["question_id"]][
                        "evaluator_target_formal_claim_ids"
                    ]
                )
                record.update(
                    {
                        "provider_content_original": provider_content,
                        "parsed_original_response": parsed,
                        "token_usage": usage,
                        "automatic_evaluation": formal.validate_generation(
                            cell, parsed, targets, frozen, structural
                        ),
                        "parse_status": "PASS",
                    }
                )
            except Exception as exc:
                record.update(
                    {
                        "parse_status": "FAIL",
                        "automatic_evaluation": None,
                        "parse_error_type": type(exc).__name__,
                    }
                )
        else:
            record.update({"parse_status": "NOT_AVAILABLE", "automatic_evaluation": None})
        new_records.append(record)
        observations.append(record)

    if api_calls != 72 or network_requests != 72 or len(new_records) != 72:
        fail("NEW_GENERATION_COUNT_FAILURE")
    if any(record["retry_count"] != 0 or record["regeneration_count"] != 0 for record in new_records):
        fail("RETRY_OR_REGENERATION_OCCURRED")
    if current_source_hashes() != design["source_identity"]:
        fail("SOURCE_MUTATION_DURING_STABILITY_EXECUTION")
    stability_metrics = build_stability_metrics(observations)
    completed = sum(
        record["generation_status"] == "SUCCESS" and record["parse_status"] == "PASS"
        for record in new_records
    )
    result = {
        "record_type": "FORMAL_THREE_PATH_STABILITY_RESULT_V1",
        "design_sha256": sha256_file(DESIGN_OUTPUT),
        "runner_sha256": sha256_file(Path(__file__).resolve()),
        "source_identity": design["source_identity"],
        "model": MODEL_ID,
        "expected_new_cells": 72,
        "attempted_new_cells": len(new_records),
        "completed_and_parsed_new_cells": completed,
        "total_stability_observations": len(observations),
        "api_calls": api_calls,
        "network_requests": network_requests,
        "retry_count": 0,
        "regeneration_count": 0,
        "new_generation_records": new_records,
        "stability_observations": observations,
        "stability_metrics": stability_metrics,
        "execution_integrity": {
            "raw_response_rewritten": "NO",
            "manual_scoring": "NO",
            "significance_testing": "NO",
            "retrieval_rerun": "NO",
            "embedding_rerun": "NO",
            "sidecar_resolution_rerun": "NO",
            "query_ranking_rerun": "NO",
            "formal_kb_mutated": "NO",
            "formal_result_mutated": "NO",
            "formal_package_mutated": "NO",
            "aggregation_mutated": "NO",
            "r2_mutated": "NO",
            "credential_persisted": "NO",
            "base_url_persisted": "NO",
        },
    }
    with RESULT_OUTPUT.open("x", encoding="utf-8") as handle:
        handle.write(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True) + "\n")
    print(
        json.dumps(
            {
                "attempted_new_cells": len(new_records),
                "completed_and_parsed_new_cells": completed,
                "api_calls": api_calls,
                "retry_count": 0,
                "regeneration_count": 0,
                "total_stability_observations": len(observations),
                "result_sha256": sha256_file(RESULT_OUTPUT),
            },
            ensure_ascii=False,
            sort_keys=True,
        )
    )


def main() -> None:
    args = parse_args()
    if args.write_design:
        write_design()
        return
    if args.execute_api:
        execute_api()
        return
    design = validate_design()
    print(
        json.dumps(
            {
                "stability_preflight": design["stability_preflight"],
                "selected_questions": design["selection_contract"]["selected_question_count"],
                "new_scheduled_cells": len(design["scheduled_generation_cells"]),
                "design_sha256": sha256_file(DESIGN_OUTPUT),
                "api_calls": 0,
                "network_requests": 0,
                "model_generation_calls": 0,
                "secret_read": "NO",
            },
            ensure_ascii=False,
            sort_keys=True,
        )
    )


if __name__ == "__main__":
    main()
