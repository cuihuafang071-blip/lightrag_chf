# v3.2 Manual Run Instructions After Gate Hardening Second Bugfix

## Boundary

These commands are for the user to run manually. Codex did not run them during the second hardening bugfix.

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
  --output results_v3/final_min030_stage_result/v3_2_targeted_rerun_QV3_017_018_029_after_gate_hardening_second_bugfix_manual_output.md
```

## Manual Checks After Run

- sample_count is 3.
- IDs are exactly QV3_017, QV3_018, QV3_029.
- invalid evidence ID remains 0.
- Each sample shows `v3_2_gate_status`.
- Each sample shows `v3_2_hard_narrowing_removed_ids`.
- Each sample shows `v3_2_direct_prompt_evidence_ids`.
- Each sample shows `v3_2_blocked_ids_present_in_prompt`.
- QV3_017 direct prompt evidence should not include PV3_006, PV3_013, PV3_012, TV3_032, TV3_040, or TV3_042-TV3_050.
- QV3_018 direct prompt evidence should center on PV3_013 and TV3_077-TV3_078, not PV3_002/PV3_006/TV3_013/TV3_017.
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
