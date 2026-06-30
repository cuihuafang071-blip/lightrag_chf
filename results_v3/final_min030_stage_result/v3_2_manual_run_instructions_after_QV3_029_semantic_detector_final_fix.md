# v3.2 Manual Run Instructions After QV3_029 Semantic Detector Final Fix

## Boundary

Use only the target-only TSV and `--skip-dotenv`. Do not paste or print API keys, base URLs, tokens, or secrets.

## Optional Syntax Check

```zsh
cd /Users/cuihuafang/projects/LightRAG
python - <<'PY'
from pathlib import Path
path = Path("run_evidence_constrained_path_tests_v3.py")
compile(path.read_text(encoding="utf-8"), str(path), "exec")
print("syntax ok")
PY
```

## Targeted Rerun Command

```zsh
cd /Users/cuihuafang/projects/LightRAG
source .venv/bin/activate
python run_evidence_constrained_path_tests_v3.py \
  --skip-dotenv \
  --questions results_v3/final_min030_stage_result/v3_2_targeted_rerun_QV3_017_018_029_input.tsv \
  --sample-ids QV3_017,QV3_018,QV3_029 \
  --output results_v3/final_min030_stage_result/v3_2_targeted_rerun_QV3_017_018_029_after_QV3_029_semantic_detector_final_fix_output.md
```

## Required Checks

- sample_count = 3
- sample IDs exactly QV3_017,QV3_018,QV3_029
- invalid_used_ids all empty
- QV3_017 manual_scoring_ready=yes
- QV3_018 manual_scoring_ready=yes
- QV3_029 direct_prompt_evidence_ids = PV3_012, TV3_075, TV3_076
- QV3_029 final_answer_used_ids only contains PV3_012, TV3_075, TV3_076
- QV3_029 semantic_fail_count = 0
- QV3_029 manual_scoring_ready=yes
- P2 warning may exist; P0/P1 semantic fail must not exist

## Not Authorized

- full hold
- frozen30
- baseline comparison
- no-retrieval
- structured-path
- larger sample
- historical rescore
