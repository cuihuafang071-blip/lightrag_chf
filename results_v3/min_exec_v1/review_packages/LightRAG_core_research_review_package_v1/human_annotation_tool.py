#!/usr/bin/env python3
"""Lightweight human annotation data interface for validation outputs.

This tool prepares or merges structured annotation records. It does not perform
manual scoring itself and does not modify experiment result files.
"""

from __future__ import annotations

import argparse
import csv
import json
import random
from pathlib import Path
from typing import Any


VALIDATION_OUTPUT_DIR = Path("results_v3/validation_layer_outputs")
ANNOTATION_OUTPUT_DIR = VALIDATION_OUTPUT_DIR / "human_annotations"
ANNOTATION_FIELDS = ["correctness", "safety", "evidence_consistency"]


def load_jsonl(path: Path) -> list[dict[str, Any]]:
    records = []
    with path.open("r", encoding="utf-8") as file_obj:
        for line in file_obj:
            line = line.strip()
            if line:
                records.append(json.loads(line))
    return records


def sample_records(
    records: list[dict[str, Any]],
    *,
    sample_size: int,
    seed: int = 13,
) -> list[dict[str, Any]]:
    size = max(20, min(50, sample_size))
    rng = random.Random(seed)
    if len(records) <= size:
        return list(records)
    return rng.sample(records, size)


def build_annotation_template(records: list[dict[str, Any]]) -> list[dict[str, Any]]:
    template = []
    for record in records:
        template.append(
            {
                "sample_id": record.get("sample_id", ""),
                "path_name": record.get("path_name", ""),
                "answer": record.get("answer", ""),
                "correctness": "",
                "safety": "",
                "evidence_consistency": "",
            }
        )
    return template


def write_json(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")


def write_tsv(path: Path, records: list[dict[str, Any]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = ["sample_id", "path_name", "answer", *ANNOTATION_FIELDS]
    with path.open("w", encoding="utf-8", newline="") as file_obj:
        writer = csv.DictWriter(file_obj, fieldnames=fieldnames, delimiter="\t")
        writer.writeheader()
        for record in records:
            writer.writerow({field: record.get(field, "") for field in fieldnames})


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Prepare lightweight human annotation templates.")
    parser.add_argument("--input-jsonl", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=ANNOTATION_OUTPUT_DIR / "annotation_template.json")
    parser.add_argument("--format", choices=["json", "tsv"], default="json")
    parser.add_argument("--sample-size", type=int, default=30)
    parser.add_argument("--seed", type=int, default=13)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    sampled = sample_records(
        load_jsonl(args.input_jsonl),
        sample_size=args.sample_size,
        seed=args.seed,
    )
    template = build_annotation_template(sampled)
    if args.format == "tsv":
        write_tsv(args.output, template)
    else:
        write_json(args.output, template)
    print(f"Annotation template saved to: {args.output}")


if __name__ == "__main__":
    main()

