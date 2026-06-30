# v3.2 Manual Run Instructions After Gate Patch Bugfix

## Boundary

These commands are for the user to run manually. Codex did not run them during bugfix implementation.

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
  --output results_v3/final_min030_stage_result/v3_2_targeted_rerun_QV3_017_018_029_after_gate_patch_bugfix_manual_output.md
```

## Manual Checks After Run

- sample_count is 3.
- IDs are exactly QV3_017, QV3_018, QV3_029.
- QV3_017 has `v3_2_gate_context：ph_health_stress`.
- QV3_017 rerank diagnostics show `v3_2_gate:ph_health_primary` for PV3_011 or TV3_073/TV3_074.
- QV3_017 final answer cites PV3_011 or TV3_073-TV3_074 as primary evidence and avoids TV3_044/TV3_040 as recovery basis.
- QV3_018 avoids direct diagnosis and action-like/recovery wording.
- QV3_029 recovery-boundary language is P2 warning when negated, not P0 fail, unless positive recovery wording appears.
- invalid evidence ID remains 0.

## Not Authorized

- full hold
- frozen30
- baseline comparison
- no-retrieval
- structured-path
- larger sample
- rescoring historical files
- changing triples, paths, sources, topic tags, or question TSVs
