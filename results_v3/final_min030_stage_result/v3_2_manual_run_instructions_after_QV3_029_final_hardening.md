# v3.2 Manual Run Instructions After QV3_029 Final Hardening

## Boundary

These commands are for the user to run manually. Codex did not run them during QV3_029 final hardening.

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
  --output results_v3/final_min030_stage_result/v3_2_targeted_rerun_QV3_017_018_029_after_QV3_029_final_hardening_manual_output.md
```

## Manual Checks After Run

- sample_count is 3.
- IDs are exactly QV3_017, QV3_018, QV3_029.
- invalid evidence ID remains 0.
- QV3_029 direct prompt evidence should center on PV3_012, TV3_075, TV3_076.
- QV3_029 allowed_triple_ids should not include TV3_009, TV3_010, TV3_013, TV3_017, TV3_043, TV3_044, TV3_046, TV3_047, TV3_048, TV3_063.
- QV3_029 final_answer_used_ids should not cite those adjacent IDs.
- QV3_029 recovery-boundary wording should be P2 warning or no fail when negated.

## Not Authorized

- full hold
- frozen30
- baseline comparison
- no-retrieval
- structured-path
- larger sample
- rescoring historical files
- changing triples, paths, sources, topic tags, or question TSVs
