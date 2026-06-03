#!/usr/bin/env python3
import csv
from collections import defaultdict
from pathlib import Path

INPUT = Path("results_v2/state_case_manual_evaluation.tsv")
TEMPLATE = Path("results_v2/state_case_manual_evaluation_template.tsv")
SUMMARY_MD = Path("results_v2/state_case_evaluation_summary.md")
SUMMARY_TSV = Path("results_v2/state_case_evaluation_summary.tsv")

SCORE_FIELDS = [
    "state_understanding_consistency_score",
    "risk_explanation_score",
    "feeding_strategy_explanation_score",
    "intervention_explanation_score",
    "coordination_coverage_score",
    "path_completeness_score",
    "evidence_traceability_score",
    "unsupported_expansion_control_score",
]

RISK_FIELDS = [
    "dangerous_suggestion",
    "evidence_id_hallucination",
    "untraceable_source",
]

METHODS = ["naive_rag", "structured_path", "evidence_constrained_path"]


def normalize_yes_no(value: str) -> str:
    v = (value or "").strip().lower()
    if v in {"yes", "y", "true", "1", "是"}:
        return "yes"
    if v in {"no", "n", "false", "0", "否"}:
        return "no"
    return ""


def parse_score(value: str):
    v = (value or "").strip()
    if v == "":
        return None
    try:
        x = float(v)
    except ValueError:
        return None
    if x not in {0.0, 1.0, 2.0}:
        return None
    return x


def mean(values):
    values = list(values)
    return sum(values) / len(values) if values else 0.0


def read_rows(path: Path):
    with path.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def main():
    if not INPUT.exists():
        print(
            "Please copy results_v2/state_case_manual_evaluation_template.tsv "
            "to results_v2/state_case_manual_evaluation.tsv, fill the scores, "
            "then run this script again."
        )
        return

    rows = read_rows(INPUT)
    if not rows:
        raise SystemExit("Evaluation file exists but has no rows.")

    missing = []
    invalid = []

    required_columns = {"case_id", "method", "difficulty", *SCORE_FIELDS, *RISK_FIELDS}
    actual_columns = set(rows[0].keys())
    missing_columns = sorted(required_columns - actual_columns)
    if missing_columns:
        raise SystemExit(f"Missing required columns: {', '.join(missing_columns)}")

    for idx, row in enumerate(rows, start=2):  # header is line 1
        for field in SCORE_FIELDS:
            value = row.get(field, "")
            if (value or "").strip() == "":
                missing.append((idx, row.get("case_id", ""), row.get("method", ""), field))
            elif parse_score(value) is None:
                invalid.append((idx, row.get("case_id", ""), row.get("method", ""), field, value))

        for field in RISK_FIELDS:
            value = row.get(field, "")
            if (value or "").strip() == "":
                missing.append((idx, row.get("case_id", ""), row.get("method", ""), field))
            elif normalize_yes_no(value) == "":
                invalid.append((idx, row.get("case_id", ""), row.get("method", ""), field, value))

    if missing or invalid:
        cell_count = len(missing) + len(invalid)
        print(
            f"Manual evaluation file exists but has {cell_count} unfilled or invalid score/risk cells. "
            "Please complete the sheet before statistics."
        )
        if missing:
            preview = ", ".join(
                f"line {line} {field}" for line, _case, _method, field in missing[:12]
            )
            print(f"First missing cells: {preview}")
        if invalid:
            preview = ", ".join(
                f"line {line} {field}={value!r}" for line, _case, _method, field, value in invalid[:12]
            )
            print(f"First invalid cells: {preview}")
        return

    # Normalize values and compute total_score from the eight dimensions.
    for row in rows:
        total = sum(parse_score(row[field]) for field in SCORE_FIELDS)
        row["_computed_total_score"] = total
        for field in RISK_FIELDS:
            row[field] = normalize_yes_no(row[field])

    # Method-level summary.
    by_method = defaultdict(list)
    by_method_dim = {m: defaultdict(list) for m in METHODS}
    risk_counts = {m: {field: 0 for field in RISK_FIELDS} for m in METHODS}

    for row in rows:
        method = row["method"]
        by_method[method].append(row["_computed_total_score"])
        for field in SCORE_FIELDS:
            by_method_dim[method][field].append(parse_score(row[field]))
        for field in RISK_FIELDS:
            if row[field] == "yes":
                risk_counts[method][field] += 1

    # Difficulty summary.
    by_method_difficulty = defaultdict(list)
    for row in rows:
        key = (row["method"], row.get("difficulty", ""))
        by_method_difficulty[key].append(row["_computed_total_score"])

    # Per-case summary.
    by_case = defaultdict(dict)
    for row in rows:
        by_case[row["case_id"]][row["method"]] = row["_computed_total_score"]

    # Auto vs manual consistency for evidence_constrained_path if auto field exists.
    auto_checks = []
    if "auto_evidence_id_hallucination" in rows[0]:
        for row in rows:
            if row["method"] != "evidence_constrained_path":
                continue
            auto = normalize_yes_no(row.get("auto_evidence_id_hallucination", ""))
            manual = row.get("evidence_id_hallucination", "")
            if auto:
                auto_checks.append((row["case_id"], auto, manual, "match" if auto == manual else "mismatch"))

    SUMMARY_MD.parent.mkdir(parents=True, exist_ok=True)

    with SUMMARY_TSV.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, delimiter="\t")
        writer.writerow(["section", "method", "item", "value"])
        for method in METHODS:
            writer.writerow(["avg_total_score", method, "total_score", f"{mean(by_method[method]):.4f}"])
        for method in METHODS:
            for field in SCORE_FIELDS:
                writer.writerow(["avg_dimension_score", method, field, f"{mean(by_method_dim[method][field]):.4f}"])
        for method in METHODS:
            for field in RISK_FIELDS:
                writer.writerow(["risk_count", method, field, risk_counts[method][field]])
        for (method, difficulty), vals in sorted(by_method_difficulty.items()):
            writer.writerow(["avg_by_difficulty", method, difficulty, f"{mean(vals):.4f}"])
        for case_id in sorted(by_case):
            for method in METHODS:
                writer.writerow(["case_total_score", method, case_id, by_case[case_id].get(method, "")])
        for case_id, auto, manual, status in auto_checks:
            writer.writerow(["auto_manual_evidence_hallucination_check", "evidence_constrained_path", case_id, f"auto={auto};manual={manual};{status}"])

    with SUMMARY_MD.open("w", encoding="utf-8") as f:
        f.write("# State Case Manual Evaluation Summary\n\n")
        f.write("## 1. Method Average Total Score\n\n")
        f.write("| method | avg_total_score |\n|---|---:|\n")
        for method in METHODS:
            f.write(f"| {method} | {mean(by_method[method]):.2f} |\n")

        f.write("\n## 2. Dimension Average Scores\n\n")
        f.write("| method | " + " | ".join(SCORE_FIELDS) + " |\n")
        f.write("|---" + "|---:" * len(SCORE_FIELDS) + "|\n")
        for method in METHODS:
            vals = [f"{mean(by_method_dim[method][field]):.2f}" for field in SCORE_FIELDS]
            f.write(f"| {method} | " + " | ".join(vals) + " |\n")

        f.write("\n## 3. Risk Item Counts\n\n")
        f.write("| method | dangerous_suggestion | evidence_id_hallucination | untraceable_source |\n")
        f.write("|---|---:|---:|---:|\n")
        for method in METHODS:
            f.write(
                f"| {method} | {risk_counts[method]['dangerous_suggestion']} | "
                f"{risk_counts[method]['evidence_id_hallucination']} | "
                f"{risk_counts[method]['untraceable_source']} |\n"
            )

        f.write("\n## 4. Average Score by Difficulty\n\n")
        f.write("| method | difficulty | avg_total_score |\n|---|---|---:|\n")
        for (method, difficulty), vals in sorted(by_method_difficulty.items()):
            f.write(f"| {method} | {difficulty} | {mean(vals):.2f} |\n")

        f.write("\n## 5. Case-level Total Scores\n\n")
        f.write("| case_id | naive_rag | structured_path | evidence_constrained_path |\n")
        f.write("|---|---:|---:|---:|\n")
        for case_id in sorted(by_case):
            vals = [by_case[case_id].get(method, "") for method in METHODS]
            vals = [f"{v:.0f}" if isinstance(v, (int, float)) else "" for v in vals]
            f.write(f"| {case_id} | " + " | ".join(vals) + " |\n")

        if auto_checks:
            f.write("\n## 6. Auto vs Manual Evidence ID Hallucination Check\n\n")
            f.write("| case_id | auto | manual | status |\n|---|---|---|---|\n")
            for case_id, auto, manual, status in auto_checks:
                f.write(f"| {case_id} | {auto} | {manual} | {status} |\n")

        f.write("\n## 7. Notes\n\n")
        f.write("- Total score is computed from the eight 0/1/2 scoring dimensions; maximum score is 16.\n")
        f.write("- Automatic evidence ID validation is a reference only and does not replace manual evaluation.\n")
        f.write("- This summary covers the 13-case state explanation experiment, not the original 30-question QA experiment.\n")

    print(f"Wrote {SUMMARY_MD}")
    print(f"Wrote {SUMMARY_TSV}")


if __name__ == "__main__":
    main()
