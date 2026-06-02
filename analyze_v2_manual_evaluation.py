import csv
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path
from statistics import mean


INPUT_FILE = Path("results_v2/v2_manual_evaluation.tsv")
TEMPLATE_FILE = Path("results_v2/v2_manual_evaluation_template.tsv")
SUMMARY_MD = Path("results_v2/v2_evaluation_summary.md")
SUMMARY_TSV = Path("results_v2/v2_evaluation_summary.tsv")

METHODS = ["naive_rag", "structured_path", "evidence_constrained_path"]
SCORE_FIELDS = [
    "risk_explanation_score",
    "feeding_strategy_score",
    "intervention_score",
    "path_completeness_score",
    "evidence_traceability_score",
    "unsupported_extension_control_score",
]
BOOLEAN_FIELDS = [
    "dangerous_suggestion",
    "evidence_id_hallucination",
    "untraceable_source",
]
EXPECTED_HEADER = [
    "method",
    "question_id",
    "category_code",
    "category_name",
    "difficulty",
    *SCORE_FIELDS,
    "total_score",
    *BOOLEAN_FIELDS,
    "notes",
]


@dataclass(frozen=True)
class EvaluationRow:
    method: str
    question_id: str
    category_code: str
    category_name: str
    difficulty: str
    scores: dict[str, int]
    total_score: int
    dangerous_suggestion: bool
    evidence_id_hallucination: bool
    untraceable_source: bool
    notes: str


def normalize_bool(value: str) -> bool:
    normalized = value.strip().lower()
    if normalized in {"是", "yes", "y", "true", "1"}:
        return True
    if normalized in {"否", "no", "n", "false", "0"}:
        return False
    raise ValueError(f"Invalid boolean value: {value!r}. Use 是/否 or yes/no.")


def parse_score(value: str, field: str) -> int:
    if value.strip() not in {"0", "1", "2"}:
        raise ValueError(f"Invalid score for {field}: {value!r}. Use 0/1/2.")
    return int(value)


def load_rows() -> list[EvaluationRow] | None:
    if not INPUT_FILE.exists():
        print(
            f"Manual evaluation file not found: {INPUT_FILE}\n"
            f"Please copy {TEMPLATE_FILE} to {INPUT_FILE}, fill the scores, "
            "then run this script again."
        )
        return None

    with INPUT_FILE.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f, delimiter="\t")
        if reader.fieldnames != EXPECTED_HEADER:
            raise ValueError(
                "Invalid header in manual evaluation file.\n"
                f"Expected: {EXPECTED_HEADER}\n"
                f"Got: {reader.fieldnames}"
            )
        raw_rows = list(reader)

    if len(raw_rows) != 90:
        raise ValueError(f"Expected 90 evaluation rows, got {len(raw_rows)}")

    rows: list[EvaluationRow] = []
    missing_cells: list[str] = []
    for line_number, row in enumerate(raw_rows, start=2):
        for field in SCORE_FIELDS + BOOLEAN_FIELDS:
            if not row[field].strip():
                missing_cells.append(f"line {line_number} {field}")
        if missing_cells:
            continue

        scores = {field: parse_score(row[field], field) for field in SCORE_FIELDS}
        computed_total = sum(scores.values())
        total_score_text = row["total_score"].strip()
        if total_score_text:
            total_score = int(total_score_text)
            if total_score != computed_total:
                raise ValueError(
                    f"line {line_number}: total_score {total_score} does not match "
                    f"computed total {computed_total}"
                )
        else:
            total_score = computed_total

        rows.append(
            EvaluationRow(
                method=row["method"],
                question_id=row["question_id"],
                category_code=row["category_code"],
                category_name=row["category_name"],
                difficulty=row["difficulty"],
                scores=scores,
                total_score=total_score,
                dangerous_suggestion=normalize_bool(row["dangerous_suggestion"]),
                evidence_id_hallucination=normalize_bool(
                    row["evidence_id_hallucination"]
                ),
                untraceable_source=normalize_bool(row["untraceable_source"]),
                notes=row["notes"].strip(),
            )
        )

    if missing_cells:
        print(
            f"Manual evaluation file exists but has {len(missing_cells)} unfilled "
            "score/risk cells. Please complete the sheet before statistics.\n"
            f"First missing cells: {', '.join(missing_cells[:12])}"
        )
        return None

    return rows


def count_error_types(rows: list[EvaluationRow]) -> Counter:
    counter: Counter[str] = Counter()
    for row in rows:
        if row.dangerous_suggestion:
            counter["dangerous_suggestion"] += 1
        if row.evidence_id_hallucination:
            counter["evidence_id_hallucination"] += 1
        if row.untraceable_source:
            counter["untraceable_source"] += 1
        if row.scores["unsupported_extension_control_score"] <= 1:
            counter["unsupported_extension_or_weak_control"] += 1
        if row.scores["path_completeness_score"] <= 1:
            counter["incomplete_path_expression"] += 1
        if row.scores["evidence_traceability_score"] <= 1:
            counter["weak_evidence_traceability"] += 1
    return counter


def rows_by_method(rows: list[EvaluationRow]) -> dict[str, list[EvaluationRow]]:
    grouped: dict[str, list[EvaluationRow]] = defaultdict(list)
    for row in rows:
        grouped[row.method].append(row)
    return grouped


def write_summary(rows: list[EvaluationRow]) -> None:
    grouped = rows_by_method(rows)
    SUMMARY_MD.parent.mkdir(parents=True, exist_ok=True)

    tsv_lines = [
        [
            "method",
            "metric",
            "category_code",
            "value",
            "count",
        ]
    ]
    md_lines = [
        "# v2 Manual Evaluation Summary",
        "",
        "## Overall Method Scores",
        "",
        "| method | avg_total_score | row_count |",
        "| --- | ---: | ---: |",
    ]

    for method in METHODS:
        method_rows = grouped.get(method, [])
        if not method_rows:
            continue
        avg_total = mean(row.total_score for row in method_rows)
        md_lines.append(f"| {method} | {avg_total:.2f} | {len(method_rows)} |")
        tsv_lines.append([method, "avg_total_score", "ALL", f"{avg_total:.4f}", len(method_rows)])

    md_lines.extend(["", "## Dimension Averages", ""])
    for method in METHODS:
        method_rows = grouped.get(method, [])
        if not method_rows:
            continue
        md_lines.extend([f"### {method}", "", "| dimension | avg_score |", "| --- | ---: |"])
        for field in SCORE_FIELDS:
            avg_score = mean(row.scores[field] for row in method_rows)
            md_lines.append(f"| {field} | {avg_score:.2f} |")
            tsv_lines.append([method, field, "ALL", f"{avg_score:.4f}", len(method_rows)])
        md_lines.append("")

    md_lines.extend(["## Category Averages", "", "| method | category | avg_total_score | count |", "| --- | --- | ---: | ---: |"])
    for method in METHODS:
        method_rows = grouped.get(method, [])
        for category in ["A", "B", "C", "D", "E", "F"]:
            category_rows = [row for row in method_rows if row.category_code == category]
            if not category_rows:
                continue
            avg_total = mean(row.total_score for row in category_rows)
            md_lines.append(f"| {method} | {category} | {avg_total:.2f} | {len(category_rows)} |")
            tsv_lines.append([method, "avg_total_score_by_category", category, f"{avg_total:.4f}", len(category_rows)])

    md_lines.extend(["", "## Boolean Risk Counts", "", "| method | dangerous_suggestion | evidence_id_hallucination | untraceable_source |", "| --- | ---: | ---: | ---: |"])
    for method in METHODS:
        method_rows = grouped.get(method, [])
        dangerous = sum(row.dangerous_suggestion for row in method_rows)
        hallucination = sum(row.evidence_id_hallucination for row in method_rows)
        untraceable = sum(row.untraceable_source for row in method_rows)
        md_lines.append(f"| {method} | {dangerous} | {hallucination} | {untraceable} |")
        tsv_lines.extend(
            [
                [method, "dangerous_suggestion_count", "ALL", dangerous, len(method_rows)],
                [method, "evidence_id_hallucination_count", "ALL", hallucination, len(method_rows)],
                [method, "untraceable_source_count", "ALL", untraceable, len(method_rows)],
            ]
        )

    md_lines.extend(["", "## Highest And Lowest Questions", ""])
    for method in METHODS:
        method_rows = grouped.get(method, [])
        if not method_rows:
            continue
        max_score = max(row.total_score for row in method_rows)
        min_score = min(row.total_score for row in method_rows)
        highest = ", ".join(row.question_id for row in method_rows if row.total_score == max_score)
        lowest = ", ".join(row.question_id for row in method_rows if row.total_score == min_score)
        md_lines.extend(
            [
                f"### {method}",
                "",
                f"- Highest score: {max_score} ({highest})",
                f"- Lowest score: {min_score} ({lowest})",
                "",
            ]
        )
        tsv_lines.extend(
            [
                [method, "highest_score", "ALL", max_score, highest],
                [method, "lowest_score", "ALL", min_score, lowest],
            ]
        )

    md_lines.extend(["## Error Type Statistics", "", "| method | error_type | count |", "| --- | --- | ---: |"])
    for method in METHODS:
        method_rows = grouped.get(method, [])
        error_counts = count_error_types(method_rows)
        if not error_counts:
            md_lines.append(f"| {method} | none | 0 |")
            tsv_lines.append([method, "error_type:none", "ALL", 0, len(method_rows)])
            continue
        for error_type, count in sorted(error_counts.items()):
            md_lines.append(f"| {method} | {error_type} | {count} |")
            tsv_lines.append([method, f"error_type:{error_type}", "ALL", count, len(method_rows)])

    SUMMARY_MD.write_text("\n".join(md_lines) + "\n", encoding="utf-8")
    with SUMMARY_TSV.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, delimiter="\t")
        writer.writerows(tsv_lines)


def main() -> None:
    rows = load_rows()
    if rows is None:
        return
    write_summary(rows)
    print(f"Summary written to: {SUMMARY_MD}")
    print(f"Summary table written to: {SUMMARY_TSV}")


if __name__ == "__main__":
    main()
