"""Local-only Stage 8 formal construction entry point; never invokes a provider."""

from __future__ import annotations

import argparse
from pathlib import Path

from .evidence import canonical_json
from .stage8_formal_cases import build_stage8_formal_benchmark, freeze_stage8_formal_artifacts


REPO_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DATASET_ROOT = REPO_ROOT / "inputs/aquareason_stage2_fwi/Data-Campaign-Data"
DEFAULT_OUTPUT_DIR = REPO_ROOT / "inputs/aquareason_stage8_formal/frozen-v1"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset-root", type=Path, default=DEFAULT_DATASET_ROOT)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT_DIR)
    args = parser.parse_args()
    built = build_stage8_formal_benchmark(args.dataset_root)
    frozen = freeze_stage8_formal_artifacts(built, args.output_dir)
    print(canonical_json(frozen))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
