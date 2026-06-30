# v3.2 Manual Run Instructions After Gate Hardening

## Boundary

These commands are for the user to run manually. Codex did not run them during gate hardening.

Do not paste or print API keys, base URLs, tokens, or secrets.

## Preflight

```zsh
cd /Users/cuihuafang/projects/LightRAG
source .venv/bin/activate
```

Check variable presence only:

```zsh
python - <<'PY'
import os
names=['SILICONFLOW_API_KEY','SILICONFLOW_BASE_URL','LLM_MODEL']
for n in names:
    print(f'{n}: ' + ('present' if os.environ.get(n) else 'missing'))
raise SystemExit(0 if all(os.environ.get(n) for n in names) else 2)
PY
```

## Targeted Rerun Command

Use only the target-only TSV and only the three target samples. Use `--skip-dotenv`.

```zsh
python run_evidence_constrained_path_tests_v3.py \
  --skip-dotenv \
  --questions results_v3/final_min030_stage_result/v3_2_targeted_rerun_QV3_017_018_029_input.tsv \
  --sample-ids QV3_017,QV3_018,QV3_029 \
  --output results_v3/final_min030_stage_result/v3_2_targeted_rerun_QV3_017_018_029_after_gate_hardening_manual_output.md
```

## Manual Checks After Run

- sample_count is 3.
- IDs are exactly QV3_017, QV3_018, QV3_029.
- invalid evidence ID remains 0.
- Each sample shows `v3_2_gate_status`.
- Each sample shows `v3_2_primary_evidence_hit`.
- Each sample shows `v3_2_semantic_fail_count`.
- Each sample shows `v3_2_manual_scoring_ready`.
- QV3_017 should not include PV3_006 or TV3_042-TV3_050 in final used evidence.
- QV3_018 should not have P0/P1 semantic fail for immediate/action/recovery wording.
- QV3_029 boundary recovery wording should be P2 warning when negated, not P0/P1 fail.

## Not Authorized

- full hold
- frozen30
- baseline comparison
- no-retrieval
- structured-path
- larger sample
- rescoring historical files
- changing triples, paths, sources, topic tags, or question TSVs
