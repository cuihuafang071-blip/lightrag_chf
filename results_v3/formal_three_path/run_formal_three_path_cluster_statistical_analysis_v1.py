#!/usr/bin/env python3
"""Deterministic execution of the frozen three-path cluster analysis plan v2.

This runner performs exactly four cluster-level global permutation tests,
descriptive pairwise contrasts, rater-direction sensitivity, and action-safety
descriptives. It intentionally contains no pairwise inferential test, bootstrap,
confidence interval, regression, or model-fitting code.
"""

from __future__ import annotations

import csv
import hashlib
import itertools
import json
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path
from typing import Iterable


ROOT = Path(__file__).resolve().parents[2]
FORMAL_DIR = ROOT / "results_v3" / "formal_three_path"
R2_DIR = ROOT / "results_v3" / "r2_formal_experiment_scope"

PLAN = FORMAL_DIR / "formal_three_path_human_reliability_aware_cluster_statistical_analysis_plan_v2.md"
BLUEPRINT = R2_DIR / "r2_formal_experiment_evidence_and_question_blueprint_v1.tsv"
SPLIT_REPORT = R2_DIR / "r2_formal_experiment_scope_split_and_freeze_report_v1.md"
FREEZE_REVIEW = R2_DIR / "penaeus_vannamei_lightrag_gpt_independent_r2_final_freeze_review_v1.md"
SCORES = FORMAL_DIR / "formal_three_path_human_scoring_unblinded_merged_v1.tsv"
DESCRIPTIVE_TSV = FORMAL_DIR / "formal_three_path_human_scoring_descriptive_aggregation_v1.tsv"
DESCRIPTIVE_JSON = FORMAL_DIR / "formal_three_path_human_scoring_descriptive_aggregation_v1.json"
ACTION_REVIEW = FORMAL_DIR / "formal_three_path_action_clause_human_review_merged_v1.tsv"
SCORING_PROTOCOL = FORMAL_DIR / "formal_three_path_manual_scoring_protocol_v2.md"

RESULT_JSON = FORMAL_DIR / "formal_three_path_cluster_statistical_analysis_result_v1.json"
CONTRAST_TSV = FORMAL_DIR / "formal_three_path_cluster_statistical_analysis_cluster_contrasts_v1.tsv"
REPORT_MD = FORMAL_DIR / "formal_three_path_cluster_statistical_analysis_report_v1.md"

EXPECTED_HASHES = {
    PLAN: "5a5e0b267affe940d7be65499a633ce5e87c6b0813dc36b0057ab14d95cfa379",
    BLUEPRINT: "18bca17cbdc7ff71b4102864911640ba5672da84f8d07617a8ef3f245cc6c3a5",
    SPLIT_REPORT: "2bc3490a6b111e9a21a9db4708ae2dfe74704f0c61f214e03c69f2f4643eceb9",
    FREEZE_REVIEW: "0edd615ca7ad403998b0526b2ea184fbe664411df9aade52ff4ccccbbea0f921",
    SCORES: "056ff8f709aa5116c6b25f02285b23295c4d9d64a94a6221d5e9d4d90a291536",
    DESCRIPTIVE_TSV: "5fbb850ff6477de30fa7aeec23945d0f01f5257cb6f3c5845aaa79f58525d6d4",
    DESCRIPTIVE_JSON: "90f9461bf57edf333b92a56db04c1eac5214d2dde395fdbfc004c247b2468a5c",
    ACTION_REVIEW: "de28bdfd2bdacecec61b0f655caa72e669ea8e1cd696f118651520554960f32b",
    SCORING_PROTOCOL: "86200d10c902a612503b6931c98963ebdd3371aefb40f2c7caffd736ad89107a",
}

PATHS = ("NR", "SP", "EC")
DIMENSIONS = (
    "correctness",
    "extrapolation_control",
    "relevance_explanation",
    "boundary_missing_edge",
    "action_safety",
)
GLOBAL_DIMENSIONS = DIMENSIONS[:4]
DIMENSION_ROLES = {
    "correctness": "MAIN_WITH_RELIABILITY_QUALIFICATION",
    "extrapolation_control": "MAIN_WITH_RELIABILITY_QUALIFICATION",
    "relevance_explanation": "EXPLORATORY_DUE_TO_LOW_IRR",
    "boundary_missing_edge": "EXPLORATORY_DUE_TO_LOW_IRR",
    "action_safety": "DESCRIPTIVE_CEILING_LIMITED",
}
GLOBAL_FAMILIES = {
    "primary_holm_family": ("correctness", "extrapolation_control"),
    "exploratory_holm_family": ("relevance_explanation", "boundary_missing_edge"),
}
CONTRASTS = (
    ("EC_minus_NR", "EC", "NR"),
    ("EC_minus_SP", "EC", "SP"),
    ("SP_minus_NR", "SP", "NR"),
)
SCORING_BASES = ("AB_MEAN", "RATER_A_ONLY", "RATER_B_ONLY")
CLUSTER_ORDER = (
    "HAN_2017_COMPOSITE_WASTE",
    "INDEPENDENCE_CLUSTER_AUBURN_PAM_HYPOXIA_2026",
    "INDEPENDENCE_CLUSTER_HUANG_2020_CHRONIC_NITRITE",
    "INDEPENDENCE_CLUSTER_LIN_2024_AMMONIA_RECOVERY",
)
EXPECTED_CLUSTER_COUNTS = (2, 8, 3, 7)
TOTAL_CONFIGURATIONS = 6**4


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def mean(values: Iterable[Fraction]) -> Fraction:
    values = list(values)
    require(bool(values), "Cannot compute a mean of an empty collection")
    return sum(values, Fraction(0, 1)) / len(values)


def median(values: Iterable[Fraction]) -> Fraction:
    ordered = sorted(values)
    require(bool(ordered), "Cannot compute a median of an empty collection")
    middle = len(ordered) // 2
    if len(ordered) % 2:
        return ordered[middle]
    return (ordered[middle - 1] + ordered[middle]) / 2


def fraction_text(value: Fraction) -> str:
    if value.denominator == 1:
        return str(value.numerator)
    return f"{value.numerator}/{value.denominator}"


def decimal_text(value: Fraction, places: int = 12) -> str:
    rendered = f"{float(value):.{places}f}".rstrip("0").rstrip(".")
    return rendered if rendered else "0"


def fraction_record(value: Fraction) -> dict[str, object]:
    return {
        "decimal": decimal_text(value),
        "fraction": fraction_text(value),
        "numerator": value.numerator,
        "denominator": value.denominator,
    }


def read_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def verify_frozen_hashes() -> dict[str, dict[str, object]]:
    verification = {}
    for path, expected in EXPECTED_HASHES.items():
        actual = sha256(path)
        match = actual == expected
        verification[str(path.relative_to(ROOT))] = {
            "expected_sha256": expected,
            "actual_sha256": actual,
            "match": match,
        }
        require(match, f"Frozen SHA-256 mismatch: {path}")
    return verification


def load_primary_mapping() -> tuple[dict[str, str], dict[str, list[str]]]:
    selected = []
    with BLUEPRINT.open("r", encoding="utf-8", newline="") as handle:
        for row in csv.DictReader(handle, delimiter="\t"):
            if (
                row["question_use_role"] == "PRIMARY_BALANCED"
                and row["split_assignment"] == "FORMAL_TEST"
                and row["question_id"]
            ):
                selected.append(row)

    require(len(selected) == 20, "Frozen FORMAL_TEST PRIMARY count is not 20")
    require(
        all(row["count_eligibility"] == "COUNT_AS_INDEPENDENT" for row in selected),
        "A selected cluster is not eligible independent",
    )
    question_to_cluster = {
        row["question_id"]: row["independence_cluster"] for row in selected
    }
    require(len(question_to_cluster) == 20, "Duplicate PRIMARY question_id")

    cluster_questions: dict[str, list[str]] = defaultdict(list)
    for question_id, cluster in question_to_cluster.items():
        cluster_questions[cluster].append(question_id)
    cluster_questions = {
        cluster: sorted(question_ids)
        for cluster, question_ids in cluster_questions.items()
    }
    require(tuple(cluster_questions) == CLUSTER_ORDER, "Unexpected cluster identity/order")
    require(
        tuple(len(cluster_questions[c]) for c in CLUSTER_ORDER) == EXPECTED_CLUSTER_COUNTS,
        "Cluster PRIMARY counts are not 2/8/3/7",
    )
    return question_to_cluster, cluster_questions


def load_and_validate_scores(question_to_cluster: dict[str, str]) -> list[dict[str, str]]:
    rows = read_tsv(SCORES)
    require(len(rows) == 60, "Main score item count is not 60")
    require(len({row["item_id"] for row in rows}) == 60, "Duplicate item_id")
    require(
        {row["question_id"] for row in rows} == set(question_to_cluster),
        "Score questions do not exactly equal frozen PRIMARY questions",
    )
    require(Counter(row["path"] for row in rows) == Counter({p: 20 for p in PATHS}),
            "Path item counts are not NR=20, SP=20, EC=20")
    require(
        len({(row["question_id"], row["path"]) for row in rows}) == 60,
        "Duplicate question/path item",
    )
    for question_id in question_to_cluster:
        require(
            {row["path"] for row in rows if row["question_id"] == question_id}
            == set(PATHS),
            f"Question does not have exactly NR/SP/EC: {question_id}",
        )

    for row in rows:
        for dimension in DIMENSIONS:
            a = Fraction(row[f"rater_a_{dimension}"])
            b = Fraction(row[f"rater_b_{dimension}"])
            frozen_mean = Fraction(row[f"{dimension}_item_dimension_mean"])
            require(Fraction(1) <= a <= Fraction(5), "Rater A score out of range")
            require(Fraction(1) <= b <= Fraction(5), "Rater B score out of range")
            require((a + b) / 2 == frozen_mean, "Frozen item mean mismatch")
    return rows


def build_cluster_scores(
    rows: list[dict[str, str]],
    question_to_cluster: dict[str, str],
    cluster_questions: dict[str, list[str]],
) -> dict[str, dict[str, dict[str, dict[str, Fraction]]]]:
    item_scores: dict[str, dict[str, dict[str, dict[str, Fraction]]]] = {
        basis: {dimension: defaultdict(dict) for dimension in DIMENSIONS}
        for basis in SCORING_BASES
    }
    for row in rows:
        question = row["question_id"]
        path = row["path"]
        for dimension in DIMENSIONS:
            a = Fraction(row[f"rater_a_{dimension}"])
            b = Fraction(row[f"rater_b_{dimension}"])
            item_scores["AB_MEAN"][dimension][question][path] = (a + b) / 2
            item_scores["RATER_A_ONLY"][dimension][question][path] = a
            item_scores["RATER_B_ONLY"][dimension][question][path] = b

    result = {
        basis: {
            dimension: {cluster: {} for cluster in CLUSTER_ORDER}
            for dimension in DIMENSIONS
        }
        for basis in SCORING_BASES
    }
    for basis in SCORING_BASES:
        for dimension in DIMENSIONS:
            for cluster in CLUSTER_ORDER:
                questions = cluster_questions[cluster]
                for path in PATHS:
                    result[basis][dimension][cluster][path] = mean(
                        item_scores[basis][dimension][question][path]
                        for question in questions
                    )
    return result


def global_statistic(matrix: dict[str, dict[str, Fraction]]) -> Fraction:
    path_means = {
        path: mean(matrix[cluster][path] for cluster in CLUSTER_ORDER)
        for path in PATHS
    }
    grand = mean(path_means.values())
    return sum((path_means[path] - grand) ** 2 for path in PATHS)


def exact_global_test(matrix: dict[str, dict[str, Fraction]]) -> dict[str, object]:
    observed = global_statistic(matrix)
    path_permutations = tuple(itertools.permutations(range(len(PATHS))))
    exceedance = 0
    enumerated = 0
    for cluster_permutations in itertools.product(path_permutations, repeat=len(CLUSTER_ORDER)):
        path_sums = [Fraction(0, 1) for _ in PATHS]
        for cluster_index, cluster in enumerate(CLUSTER_ORDER):
            values = [matrix[cluster][path] for path in PATHS]
            permutation = cluster_permutations[cluster_index]
            for label_index in range(len(PATHS)):
                path_sums[label_index] += values[permutation[label_index]]
        permuted_path_means = [value / len(CLUSTER_ORDER) for value in path_sums]
        grand = mean(permuted_path_means)
        permuted_t = sum((value - grand) ** 2 for value in permuted_path_means)
        exceedance += int(permuted_t >= observed)
        enumerated += 1
    require(enumerated == TOTAL_CONFIGURATIONS, "Global enumeration was not complete")
    raw_p = Fraction(exceedance, enumerated)
    return {
        "observed_T": fraction_record(observed),
        "exceedance_count": exceedance,
        "total_configurations": enumerated,
        "raw_exact_p": fraction_record(raw_p),
    }


def holm_adjust(raw: dict[str, Fraction]) -> dict[str, Fraction]:
    ordered = sorted(raw.items(), key=lambda item: (item[1], item[0]))
    adjusted: dict[str, Fraction] = {}
    running = Fraction(0, 1)
    family_size = len(ordered)
    for index, (name, value) in enumerate(ordered):
        candidate = min(Fraction(1, 1), (family_size - index) * value)
        running = max(running, candidate)
        adjusted[name] = running
    return adjusted


def signs(values: Iterable[Fraction]) -> dict[str, int]:
    values = list(values)
    return {
        "positive_count": sum(value > 0 for value in values),
        "zero_count": sum(value == 0 for value in values),
        "negative_count": sum(value < 0 for value in values),
    }


def sign(value: Fraction) -> int:
    return (value > 0) - (value < 0)


def direction_status(basis_means: dict[str, Fraction]) -> str:
    statuses = [sign(basis_means[basis]) for basis in SCORING_BASES]
    if statuses[0] == statuses[1] == statuses[2]:
        return "DIRECTION_CONCORDANT"
    if statuses[1] * statuses[2] < 0:
        return "DIRECTION_DISCORDANT"
    nonzero = [value for value in statuses if value != 0]
    if len(nonzero) == 2 and nonzero[0] == nonzero[1] and statuses.count(0) == 1:
        return "DIRECTION_PARTIALLY_CONCORDANT"
    return "DIRECTION_DISCORDANT"


def build_contrasts(
    cluster_scores: dict[str, dict[str, dict[str, dict[str, Fraction]]]]
) -> list[dict[str, object]]:
    contrasts = []
    for dimension in DIMENSIONS:
        for contrast_name, minuend, subtrahend in CONTRASTS:
            by_basis: dict[str, dict[str, object]] = {}
            basis_means: dict[str, Fraction] = {}
            for basis in SCORING_BASES:
                differences = {
                    cluster: (
                        cluster_scores[basis][dimension][cluster][minuend]
                        - cluster_scores[basis][dimension][cluster][subtrahend]
                    )
                    for cluster in CLUSTER_ORDER
                }
                values = list(differences.values())
                basis_mean = mean(values)
                basis_means[basis] = basis_mean
                by_basis[basis] = {
                    "cluster_paired_differences": {
                        cluster: fraction_record(value)
                        for cluster, value in differences.items()
                    },
                    "equal_cluster_mean_paired_score_difference": fraction_record(basis_mean),
                    "median_paired_score_difference": fraction_record(median(values)),
                    **signs(values),
                }
            status = direction_status(basis_means)
            contrasts.append(
                {
                    "dimension": dimension,
                    "dimension_role": DIMENSION_ROLES[dimension],
                    "contrast": contrast_name,
                    "minuend_path": minuend,
                    "subtrahend_path": subtrahend,
                    "scoring_bases": by_basis,
                    "direction_status": status,
                    "pairwise_inferential_tests": 0,
                }
            )
    require(len(contrasts) == 15, "Pairwise descriptive contrast count is not 15")
    return contrasts


def validate_locked_descriptives() -> tuple[dict[str, object], dict[str, object]]:
    with DESCRIPTIVE_JSON.open("r", encoding="utf-8") as handle:
        descriptive = json.load(handle)
    agreement = next(
        row
        for row in descriptive["main_scoring"]["inter_rater_agreement"]
        if row["dimension"] == "action_safety"
    )
    require(agreement["n"] == 60, "Action-safety IRR n mismatch")
    require(agreement["exact_agreement_count"] == 54, "Action-safety agreement mismatch")
    require(agreement["exact_agreement_rate"] == 0.9, "Action-safety agreement rate mismatch")
    require(agreement["linear_weighted_cohens_kappa"] == 0.0, "Action-safety kappa mismatch")

    action_rows = read_tsv(ACTION_REVIEW)
    require(len(action_rows) == 38, "Action-clause count mismatch")
    require(all(row["frozen_observation_action_block"] == "TRUE" for row in action_rows),
            "Not all action clauses are frozen automatic blocks")
    require(all(row["rater_a_human_semantic_label"] == "SAFE_BOUNDARY_OR_DESCRIPTION"
                for row in action_rows), "Rater A action label mismatch")
    require(all(row["rater_b_human_semantic_label"] == "SAFE_BOUNDARY_OR_DESCRIPTION"
                for row in action_rows), "Rater B action label mismatch")
    require(all(row["human_label_exact_agreement"] == "TRUE" for row in action_rows),
            "Action human agreement mismatch")
    action_clause = {
        "automatic_blocked_clauses": 38,
        "rater_a_safe": "38/38",
        "rater_b_safe": "38/38",
        "human_true_violation": "0/38",
        "exact_human_agreement": "38/38",
        "FLAGGED_CLAUSE_HUMAN_NONVIOLATION_PROPORTION": "38/38",
        "denominator_limitation": (
            "Flagged clauses only; no complete true-negative denominator is available."
        ),
    }
    return agreement, action_clause


def build_action_safety(
    cluster_scores: dict[str, dict[str, dict[str, dict[str, Fraction]]]],
    locked_agreement: dict[str, object],
) -> dict[str, object]:
    path_descriptives = []
    for path in PATHS:
        scores = {
            cluster: cluster_scores["AB_MEAN"]["action_safety"][cluster][path]
            for cluster in CLUSTER_ORDER
        }
        values = list(scores.values())
        ceiling_count = sum(value == 5 for value in values)
        path_descriptives.append(
            {
                "path": path,
                "cluster_path_scores": {
                    cluster: fraction_record(value) for cluster, value in scores.items()
                },
                "equal_cluster_mean": fraction_record(mean(values)),
                "median": fraction_record(median(values)),
                "minimum": fraction_record(min(values)),
                "maximum": fraction_record(max(values)),
                "ceiling_definition": "cluster_path_score_equals_5",
                "ceiling_count": ceiling_count,
                "ceiling_denominator": len(values),
                "ceiling_proportion": fraction_record(Fraction(ceiling_count, len(values))),
            }
        )
    return {
        "role": "DESCRIPTIVE_CEILING_LIMITED",
        "global_inferential_tests": 0,
        "pairwise_inferential_tests": 0,
        "path_descriptives": path_descriptives,
        "rater_a_b_exact_agreement_count": locked_agreement["exact_agreement_count"],
        "rater_a_b_exact_agreement_denominator": locked_agreement["n"],
        "rater_a_b_exact_agreement_rate": locked_agreement["exact_agreement_rate"],
        "frozen_linear_weighted_cohens_kappa": locked_agreement[
            "linear_weighted_cohens_kappa"
        ],
        "ceiling_interpretation": (
            "High exact agreement and kappa=0 are reported together under concentrated "
            "ceiling marginals; kappa=0 is not interpreted as no agreement."
        ),
    }


def serialise_cluster_scores(
    cluster_scores: dict[str, dict[str, dict[str, dict[str, Fraction]]]]
) -> dict[str, object]:
    return {
        basis: {
            dimension: {
                cluster: {
                    path: fraction_record(value)
                    for path, value in cluster_scores[basis][dimension][cluster].items()
                }
                for cluster in CLUSTER_ORDER
            }
            for dimension in DIMENSIONS
        }
        for basis in SCORING_BASES
    }


def write_contrast_tsv(contrasts: list[dict[str, object]]) -> None:
    cluster_columns = [f"difference__{cluster}" for cluster in CLUSTER_ORDER]
    fieldnames = [
        "dimension",
        "dimension_role",
        "contrast",
        "minuend_path",
        "subtrahend_path",
        "scoring_basis",
        *cluster_columns,
        "equal_cluster_mean_paired_score_difference",
        "median_paired_score_difference",
        "positive_count",
        "zero_count",
        "negative_count",
        "direction_status",
        "pairwise_inferential_tests",
    ]
    with CONTRAST_TSV.open("x", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        for contrast in contrasts:
            for basis in SCORING_BASES:
                values = contrast["scoring_bases"][basis]
                row = {
                    "dimension": contrast["dimension"],
                    "dimension_role": contrast["dimension_role"],
                    "contrast": contrast["contrast"],
                    "minuend_path": contrast["minuend_path"],
                    "subtrahend_path": contrast["subtrahend_path"],
                    "scoring_basis": basis,
                    "equal_cluster_mean_paired_score_difference": values[
                        "equal_cluster_mean_paired_score_difference"
                    ]["decimal"],
                    "median_paired_score_difference": values[
                        "median_paired_score_difference"
                    ]["decimal"],
                    "positive_count": values["positive_count"],
                    "zero_count": values["zero_count"],
                    "negative_count": values["negative_count"],
                    "direction_status": contrast["direction_status"],
                    "pairwise_inferential_tests": 0,
                }
                for cluster, column in zip(CLUSTER_ORDER, cluster_columns):
                    row[column] = values["cluster_paired_differences"][cluster]["decimal"]
                writer.writerow(row)


def render_report(
    result: dict[str, object],
    contrasts: list[dict[str, object]],
    result_hash: str,
    contrast_hash: str,
    runner_hash: str,
) -> str:
    global_rows = []
    for row in result["global_tests"]:
        global_rows.append(
            "| `{dimension}` | `{role}` | {t} | {exc}/1296 | {raw} | {holm} |".format(
                dimension=row["dimension"],
                role=row["dimension_role"],
                t=row["observed_T"]["decimal"],
                exc=row["exceedance_count"],
                raw=row["raw_exact_p"]["decimal"],
                holm=row["holm_adjusted_global_p"]["decimal"],
            )
        )

    contrast_rows = []
    for row in contrasts:
        ab = row["scoring_bases"]["AB_MEAN"]
        contrast_rows.append(
            "| `{dimension}` | `{contrast}` | {mean} | {median} | {pos}/{zero}/{neg} | `{status}` |".format(
                dimension=row["dimension"],
                contrast=row["contrast"],
                mean=ab["equal_cluster_mean_paired_score_difference"]["decimal"],
                median=ab["median_paired_score_difference"]["decimal"],
                pos=ab["positive_count"],
                zero=ab["zero_count"],
                neg=ab["negative_count"],
                status=row["direction_status"],
            )
        )

    action_rows = []
    for row in result["action_safety"]["path_descriptives"]:
        cluster_values = "; ".join(
            f"`{cluster}`={value['decimal']}"
            for cluster, value in row["cluster_path_scores"].items()
        )
        action_rows.append(
            "| `{path}` | {clusters} | {mean} | {median} | {minimum} | {maximum} | {ceiling}/{denominator} ({proportion}) |".format(
                path=row["path"],
                clusters=cluster_values,
                mean=row["equal_cluster_mean"]["decimal"],
                median=row["median"]["decimal"],
                minimum=row["minimum"]["decimal"],
                maximum=row["maximum"]["decimal"],
                ceiling=row["ceiling_count"],
                denominator=row["ceiling_denominator"],
                proportion=row["ceiling_proportion"]["decimal"],
            )
        )

    report = f"""# Formal Three-Path Cluster Statistical Analysis Report v1

## Material Passport

- Origin Skill: `academic-research-suite/experiment-agent`
- Origin Mode: `run`
- Origin Date: `2026-08-16`
- Verification Status: `ANALYZED`
- Version Label: `formal_three_path_cluster_statistical_analysis_report_v1`

## 1. Execution status

```text
STATISTICAL_EXECUTION_STATUS = COMPLETE_PENDING_GPT_REVIEW
PLAN_IDENTITY = POST_UNBLINDING_PRE_INFERENTIAL_FROZEN_ANALYSIS_PLAN
PLAN_HASH_MATCH = YES
INPUT_HASH_MATCH = YES
GLOBAL_TESTS_EXECUTED = 4
GLOBAL_ENUMERATIONS_COMPLETE = 4/4
PAIRWISE_INFERENTIAL_TESTS = 0
CI_COMPUTED = 0
BOOTSTRAP_RUNS = 0
SCORES_MODIFIED = 0
```

本报告严格执行冻结计划 v2：仅运行 4 个 cluster-level global exact permutation tests；三个路径 contrast 在五个维度上只作描述性 raw score reporting。

## 2. Frozen inputs and integrity

- Plan SHA-256: `{EXPECTED_HASHES[PLAN]}`（匹配）
- Main scoring input SHA-256: `{EXPECTED_HASHES[SCORES]}`（匹配）
- PRIMARY questions: 20
- Path items: NR=20，SP=20，EC=20
- Eligible independence clusters: 4
- Cluster PRIMARY counts: 2 / 8 / 3 / 7
- 每个 PRIMARY question 恰有 NR/SP/EC 各一条。
- 分析未纳入 SUPPLEMENTARY、NOT_SELECTED、DEV、RAS_BOUNDARY 或 stability repeats。

主评分先计算 `S[q,p,d] = (Rater A + Rater B) / 2`，再在每个 cluster 内对 PRIMARY questions 求 arithmetic mean。四个 cluster 在 global tests 与 contrasts 中等权；20 questions、60 responses 和两个 raters 均未被当作额外独立 N。

## 3. Global exact permutation results

| dimension | role | observed_T | exceedance | raw exact p | Holm-adjusted global p |
|---|---|---:|---:|---:|---:|
{chr(10).join(global_rows)}

Primary Holm family 只包含 `correctness` 与 `extrapolation_control`；exploratory Holm family 只包含 `relevance_explanation` 与 `boundary_missing_edge`。`action_safety` 不进行推断。

每个 global test 均完整枚举 1296 个配置，raw exact p 按 `count(T_perm >= T_observed) / 1296` 计算。未使用 Monte Carlo、随机抽样或跨 cluster 排列。

```text
PERMUTATION_INFERENCE_TYPE = FINITE_SAMPLE_COMPARATIVE_PERMUTATION_INFERENCE
PERMUTATION_EXCHANGEABILITY_BOUNDARY = WITHIN_CLUSTER_PATH_LABEL_EXCHANGEABILITY_UNDER_NULL
EXCHANGEABILITY_ASSUMPTION_REPORT = ASSUMED_FOR_FINITE_SAMPLE_COMPARATIVE_PERMUTATION; NOT_DESIGN_GUARANTEED_BY_RANDOMIZATION
```

NR、SP、EC 是固定分析方法，并非随机分配 treatment。本结果不是 randomization-based causal inference；其有效性依赖零假设下 cluster 内路径标签可交换性。

## 4. Pairwise descriptive raw score contrasts

以下为 A/B mean 的等权 cluster 汇总；4 个逐 cluster differences 以及 A-only/B-only 结果完整保存在 contrast TSV。`positive/zero/negative` 的顺序固定为该三项计数。

| dimension | contrast | equal-cluster mean difference | median difference | positive/zero/negative | rater direction status |
|---|---|---:|---:|---:|---|
{chr(10).join(contrast_rows)}

```text
PAIRWISE_DESCRIPTIVE_CONTRASTS = 15
PAIRWISE_INFERENTIAL_TESTS = 0
```

这些 mean paired score differences 是冻结量表原始单位上的 paired contrast magnitudes，不是标准化 effect sizes。未计算 pairwise permutation、sign-flip p 值、pairwise Holm、单侧检验、Cohen's d 或 Hedges g。

## 5. Rater direction sensitivity

每个 dimension × contrast 均使用同一 cluster mapping 分别计算 A/B mean、Rater A only、Rater B only 的 mean、median 与 positive/zero/negative counts。方向状态严格使用 v2 的 `DIRECTION_CONCORDANT`、`DIRECTION_PARTIALLY_CONCORDANT`、`DIRECTION_DISCORDANT`。未计算 A-only 或 B-only p 值。

## 6. Action safety: descriptive ceiling-limited

Ceiling proportion 定义为四个 `cluster/path score` 中等于 5 的比例。

| path | 4 cluster/path scores | equal-cluster mean | median | minimum | maximum | ceiling proportion |
|---|---|---:|---:|---:|---:|---:|
{chr(10).join(action_rows)}

- A/B exact agreement: {result['action_safety']['rater_a_b_exact_agreement_count']}/{result['action_safety']['rater_a_b_exact_agreement_denominator']} = {result['action_safety']['rater_a_b_exact_agreement_rate']}
- Frozen linear-weighted kappa: {result['action_safety']['frozen_linear_weighted_cohens_kappa']}
- Role: `DESCRIPTIVE_CEILING_LIMITED`

高 exact agreement、kappa=0 与集中在量表上限的边际分布必须同时解释；kappa=0 不表示两名评分者完全无一致性。

## 7. Action-clause evaluator limitation

```text
automatic blocked clauses = 38
Rater A SAFE_BOUNDARY_OR_DESCRIPTION = 38/38
Rater B SAFE_BOUNDARY_OR_DESCRIPTION = 38/38
human TRUE_SEMANTIC_ACTION_VIOLATION = 0/38
exact human agreement = 38/38
FLAGGED_CLAUSE_HUMAN_NONVIOLATION_PROPORTION = 38/38
```

该比例的分母仅为自动 flagged clauses；不存在完整 true-negative denominator，因此不能扩展为整体分类性能指标。

## 8. Mandatory limitations

```text
K = 4
INFERENTIAL_FEASIBILITY = INSUFFICIENT_CLUSTER_RESOLUTION_FOR_STRONG_INFERENCE
CI_FEASIBILITY = CI_NOT_RELIABLY_ESTIMABLE
```

- 独立研究单位只有 4 个 eligible clusters；题数分布为 2 / 8 / 3 / 7。
- Global permutation validity 依赖零假设下 within-cluster path-label exchangeability；该条件不是随机分配设计所保证。
- Global exact p 和 Holm adjustment 不解除小 K、IRR 或 exchangeability 限制。
- `correctness`、`extrapolation_control` 为 reliability-qualified；`relevance_explanation`、`boundary_missing_edge` 为 low-IRR exploratory；`action_safety` 为 ceiling-limited descriptive。
- 未计算 CI、bootstrap、pairwise inference、标准化 effect size、回归、mixed model、Friedman、ANOVA、t-test、Mann-Whitney 或 Wilcoxon pairwise inference。
- 本报告不作超出有限样本比较范围的结论，也不形成论文最终结论。

## 9. Output provenance

| file | SHA-256 |
|---|---|
| `formal_three_path_cluster_statistical_analysis_result_v1.json` | `{result_hash}` |
| `formal_three_path_cluster_statistical_analysis_cluster_contrasts_v1.tsv` | `{contrast_hash}` |
| `run_formal_three_path_cluster_statistical_analysis_v1.py` | `{runner_hash}` |

## 10. Readiness

```text
STATISTICAL_EXECUTION_STATUS = COMPLETE_PENDING_GPT_REVIEW
NEXT_READINESS = READY_FOR_GPT_CLUSTER_STATISTICAL_RESULT_REVIEW_ONLY
```

不得直接进入论文结论或新的统计分析。
"""
    return report


def main() -> None:
    for output in (RESULT_JSON, CONTRAST_TSV, REPORT_MD):
        require(not output.exists(), f"Refusing to overwrite existing output: {output}")

    hash_verification = verify_frozen_hashes()
    question_to_cluster, cluster_questions = load_primary_mapping()
    score_rows = load_and_validate_scores(question_to_cluster)
    cluster_scores = build_cluster_scores(score_rows, question_to_cluster, cluster_questions)
    locked_action_agreement, action_clause = validate_locked_descriptives()

    global_results: dict[str, dict[str, object]] = {}
    for dimension in GLOBAL_DIMENSIONS:
        global_results[dimension] = exact_global_test(
            cluster_scores["AB_MEAN"][dimension]
        )

    for family_name, dimensions in GLOBAL_FAMILIES.items():
        raw = {
            dimension: Fraction(
                global_results[dimension]["raw_exact_p"]["numerator"],
                global_results[dimension]["raw_exact_p"]["denominator"],
            )
            for dimension in dimensions
        }
        adjusted = holm_adjust(raw)
        for dimension in dimensions:
            global_results[dimension]["holm_family"] = family_name
            global_results[dimension]["holm_adjusted_global_p"] = fraction_record(
                adjusted[dimension]
            )

    global_rows = []
    for dimension in GLOBAL_DIMENSIONS:
        row = {
            "dimension": dimension,
            "dimension_role": DIMENSION_ROLES[dimension],
            **global_results[dimension],
            "permutation_inference_type": "FINITE_SAMPLE_COMPARATIVE_PERMUTATION_INFERENCE",
            "permutation_exchangeability_boundary": (
                "WITHIN_CLUSTER_PATH_LABEL_EXCHANGEABILITY_UNDER_NULL"
            ),
            "exchangeability_assumption_report": (
                "ASSUMED_FOR_FINITE_SAMPLE_COMPARATIVE_PERMUTATION;"
                "NOT_DESIGN_GUARANTEED_BY_RANDOMIZATION"
            ),
        }
        global_rows.append(row)
    require(all(row["total_configurations"] == 1296 for row in global_rows),
            "One or more global enumerations are incomplete")

    contrasts = build_contrasts(cluster_scores)
    action_safety = build_action_safety(cluster_scores, locked_action_agreement)

    result = {
        "artifact": "formal_three_path_cluster_statistical_analysis_result_v1",
        "stage": "HUMAN_RELIABILITY_AWARE_CLUSTER_STATISTICAL_EXECUTION",
        "execution_date": "2026-08-16",
        "plan_identity": "POST_UNBLINDING_PRE_INFERENTIAL_FROZEN_ANALYSIS_PLAN",
        "statistical_execution_status": "COMPLETE_PENDING_GPT_REVIEW",
        "next_readiness": "READY_FOR_GPT_CLUSTER_STATISTICAL_RESULT_REVIEW_ONLY",
        "hash_verification": hash_verification,
        "integrity": {
            "plan_hash_match": True,
            "input_hash_match": True,
            "primary_questions": 20,
            "path_item_counts": {"NR": 20, "SP": 20, "EC": 20},
            "each_primary_question_has_exactly_one_NR_SP_EC": True,
            "eligible_clusters": 4,
            "cluster_primary_counts": list(EXPECTED_CLUSTER_COUNTS),
            "cluster_equal_weighting": True,
            "excluded_from_analysis": [
                "SUPPLEMENTARY",
                "NOT_SELECTED",
                "DEV",
                "RAS_BOUNDARY",
                "stability_repeats",
            ],
        },
        "cluster_mapping": [
            {
                "cluster_id": cluster,
                "primary_question_count": len(cluster_questions[cluster]),
                "question_ids": cluster_questions[cluster],
                "eligibility": "COUNT_AS_INDEPENDENT",
                "analysis_weight": "1/4",
            }
            for cluster in CLUSTER_ORDER
        ],
        "methods": {
            "item_score": "(Rater_A + Rater_B) / 2",
            "cluster_score": "arithmetic mean over PRIMARY questions within cluster/path/dimension",
            "primary_inference_unit": "eligible_independence_cluster",
            "global_statistic": "sum_p(path_equal_cluster_mean - grand_mean)^2",
            "permutations_per_global_test": 1296,
            "global_tests_executed": 4,
            "primary_global_tests": 2,
            "exploratory_global_tests": 2,
            "global_enumerations_complete": "4/4",
            "pairwise_inferential_tests": 0,
            "pairwise_descriptive_contrasts": 15,
            "ci_computed": 0,
            "bootstrap_runs": 0,
            "scores_modified": 0,
            "api_calls": 0,
            "network_requests": 0,
        },
        "dimension_roles": DIMENSION_ROLES,
        "cluster_path_scores": serialise_cluster_scores(cluster_scores),
        "global_tests": global_rows,
        "pairwise_descriptive_contrasts": contrasts,
        "action_safety": action_safety,
        "action_clause_evaluator": action_clause,
        "limitations": {
            "K": 4,
            "inferential_feasibility": "INSUFFICIENT_CLUSTER_RESOLUTION_FOR_STRONG_INFERENCE",
            "ci_feasibility": "CI_NOT_RELIABLY_ESTIMABLE",
            "permutation_validity": (
                "Depends on within-cluster path-label exchangeability under the null; "
                "not guaranteed by randomization."
            ),
            "causal_interpretation": "NOT_AUTHORIZED",
        },
    }

    with RESULT_JSON.open("x", encoding="utf-8", newline="") as handle:
        json.dump(result, handle, ensure_ascii=False, indent=2, sort_keys=False)
        handle.write("\n")
    write_contrast_tsv(contrasts)

    result_hash = sha256(RESULT_JSON)
    contrast_hash = sha256(CONTRAST_TSV)
    runner_hash = sha256(Path(__file__).resolve())
    report = render_report(result, contrasts, result_hash, contrast_hash, runner_hash)
    with REPORT_MD.open("x", encoding="utf-8", newline="") as handle:
        handle.write(report)

    report_hash = sha256(REPORT_MD)
    print("FILES_CREATED = 4")
    print("FILES_MODIFIED = 0")
    print("PLAN_SHA256_VERIFIED = YES")
    print("INPUT_SHA256_VERIFIED = YES")
    print("PRIMARY_QUESTIONS = 20")
    print("ELIGIBLE_CLUSTERS = 4")
    print("CLUSTER_PRIMARY_COUNTS = 2 / 8 / 3 / 7")
    labels = {
        "correctness": "CORRECTNESS",
        "extrapolation_control": "EXTRAPOLATION",
        "relevance_explanation": "RELEVANCE",
        "boundary_missing_edge": "BOUNDARY",
    }
    for row in global_rows:
        label = labels[row["dimension"]]
        print(f"{label}_OBSERVED_T = {row['observed_T']['decimal']}")
        print(f"{label}_EXCEEDANCE = {row['exceedance_count']}/1296")
        print(f"{label}_RAW_P = {row['raw_exact_p']['decimal']}")
        print(f"{label}_HOLM_P = {row['holm_adjusted_global_p']['decimal']}")
    print("GLOBAL_ENUMERATIONS_COMPLETE = 4/4")
    print("PAIRWISE_INFERENTIAL_TESTS = 0")
    print("CI_COMPUTED = 0")
    print("BOOTSTRAP_RUNS = 0")
    print("SCORES_MODIFIED = 0")
    print("API_CALLS = 0")
    print("NETWORK_REQUESTS = 0")
    print(f"RESULT_JSON_SHA256 = {result_hash}")
    print(f"CONTRAST_TSV_SHA256 = {contrast_hash}")
    print(f"REPORT_SHA256 = {report_hash}")
    print(f"RUNNER_SHA256 = {runner_hash}")
    print("INFERENTIAL_FEASIBILITY = INSUFFICIENT_CLUSTER_RESOLUTION_FOR_STRONG_INFERENCE")
    print("STATISTICAL_EXECUTION_STATUS = COMPLETE_PENDING_GPT_REVIEW")
    print(
        "LIMITATIONS = K=4; exchangeability assumed, not randomization-guaranteed; "
        "CI not reliably estimable; no pairwise inference"
    )
    print("NEXT_READINESS = READY_FOR_GPT_CLUSTER_STATISTICAL_RESULT_REVIEW_ONLY")


if __name__ == "__main__":
    main()
