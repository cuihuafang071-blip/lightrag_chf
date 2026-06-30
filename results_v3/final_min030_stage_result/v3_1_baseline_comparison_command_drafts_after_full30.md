# v3.1 Baseline Comparison Command Drafts After Full30

## Stage Boundary

These are command drafts only. They were not executed.

- No API command was run.
- No dry-run was run.
- No runner or scoring command was run.
- No code, TSV, triples, reasoning paths, or knowledge source was modified.
- No `.env`, API key, base URL, token, or secret value was read or reported.

## Input Scope

Both baseline commands should use the sealed 30-row runner-compatible TSV:

```text
results_v3/final_min030_stage_result/aquaculture_questions_v3_full_frozen_manifest_runner_compatible.tsv
```

This resolves the fact that the no-retrieval and structured-path scripts do not expose a `--sample-ids` argument. The sealed TSV already excludes hold IDs and `P30_NEW_02`, and includes `P30_NEW_02R`.

## No-Retrieval Baseline Draft

Do not run until the user explicitly authorizes baseline API execution.

```bash
python run_no_retrieval_tests_v3.py \
  --task questions \
  --input results_v3/final_min030_stage_result/aquaculture_questions_v3_full_frozen_manifest_runner_compatible.tsv \
  --output results_v3/question_no_retrieval_results_v3_1_frozen30_baseline_after_full30.md
```

Expected scope if executed: 30 question rows from the sealed frozen manifest TSV.

## Structured Path Baseline Draft

Do not run until the user explicitly authorizes baseline API execution.

```bash
python run_structured_path_tests_v3.py \
  --questions results_v3/final_min030_stage_result/aquaculture_questions_v3_full_frozen_manifest_runner_compatible.tsv \
  --triples aquaculture_triples_v3.tsv \
  --paths aquaculture_reasoning_paths_v3.md \
  --output results_v3/question_structured_path_results_v3_1_frozen30_baseline_after_full30.md \
  --top-k-triples 10 \
  --top-k-paths 4
```

Expected scope if executed: 30 question rows from the sealed frozen manifest TSV.

## Evidence-Constrained Reference

No evidence-constrained rerun is planned for frozen30 baseline comparison. Use the existing closed output only:

```text
results_v3/question_evidence_constrained_results_v3_1_full_api_after_dryrun_pass.md
```

## Output Overwrite Rule

Before future execution, confirm that the proposed output files do not already exist or explicitly choose new output names. Do not overwrite closed evidence-constrained results or prior baseline outputs.

## Execution Authorization Boundary

The next authorization, if granted, should cover only the two baseline API commands above. It should not include hold execution, manual scoring, targeted repair, dry-run, state cases, or automatic comparison synthesis.
