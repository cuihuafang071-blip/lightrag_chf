# v3.2 Manual Run Instructions After Minimal Gate Patch

## Boundary

These commands are for the user to run manually. Codex did not run them during implementation.

Do not paste or print API keys, base URLs, tokens, or secrets.

## Preflight

Use the project virtual environment and externally provided environment variables. Do not use `.env`.

```zsh
cd /Users/cuihuafang/projects/LightRAG
source .venv/bin/activate
```

Check only variable presence, not values:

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

Run only the target-only TSV and only the three target samples. Use `--skip-dotenv`.

```zsh
python run_evidence_constrained_path_tests_v3.py \
  --skip-dotenv \
  --questions results_v3/final_min030_stage_result/v3_2_targeted_rerun_QV3_017_018_029_input.tsv \
  --sample-ids QV3_017,QV3_018,QV3_029 \
  --output results_v3/final_min030_stage_result/v3_2_targeted_rerun_QV3_017_018_029_after_minimal_gate_patch_manual_output.md
```

## Manual Checks After Run

Inspect the output for:

- sample_count is 3;
- IDs are exactly QV3_017, QV3_018, QV3_029;
- `v3_2_gate_context` appears for target samples;
- invalid evidence ID count remains 0;
- QV3_017 cites PV3_011 or TV3_073-TV3_074;
- QV3_018 cites PV3_013 or TV3_077-TV3_078 and avoids direct diagnosis wording;
- QV3_029 cites PV3_012 and preferably TV3_075-TV3_076;
- Chinese semantic risk tags are reviewed, especially P0/P1 fail and P2 warning tags.

## Not Authorized By These Instructions

- full hold
- frozen30
- baseline comparison
- no-retrieval
- structured-path
- larger sample
- rescoring historical files
- changing triples, paths, sources, topic tags, or question TSVs
