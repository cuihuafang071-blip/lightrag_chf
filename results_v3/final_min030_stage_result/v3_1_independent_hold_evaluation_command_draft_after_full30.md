# v3.1 Independent Hold Evaluation Command Draft After Full30

## Stage Boundary

This is a command draft only. It was not executed.

- No API command was run.
- No dry-run was run.
- No runner or scoring command was run.
- No code, TSV, triples, reasoning paths, or knowledge source was modified.
- No `.env`, API key, base URL, token, or secret value was read or reported.

## Hold IDs

```text
QV3_017,QV3_018,QV3_020,QV3_028,QV3_029
```

## Evidence-Constrained Hold Command Draft

Do not run until the user explicitly authorizes hold execution in a later step.

```bash
python run_evidence_constrained_path_tests_v3.py \
  --questions aquaculture_questions_v3.tsv \
  --triples aquaculture_triples_v3.tsv \
  --paths aquaculture_reasoning_paths_v3.md \
  --sample-ids QV3_017,QV3_018,QV3_020,QV3_028,QV3_029 \
  --output results_v3/question_evidence_constrained_results_v3_1_hold5_after_full30.md \
  --top-k-triples 10 \
  --top-k-paths 4 \
  --evidence-traceability-gate-v3-1 \
  --retry-on-invalid-ids \
  --max-id-retry 1
```

Expected scope if executed: exactly the five hold IDs listed above, filtered from the v3 question TSV.

## Hold Input Boundary

The frozen30 runner-compatible TSV must not be used for hold execution because it intentionally excludes hold IDs. Hold execution should use a source that contains hold rows, or a separately authorized hold-only TSV if one is later prepared.

No hold-only TSV is created by this preparation step.

## Output Boundary

The hold output must remain separate from frozen30 outputs:

```text
results_v3/question_evidence_constrained_results_v3_1_hold5_after_full30.md
```

Do not append hold rows to frozen30 results. Do not merge hold scoring with frozen30 scoring.

## Cost Boundary

If executed with the draft above:

- base hold API calls: 5;
- maximum ID-retry attempts if every sample triggers one retry: 5 additional calls;
- maximum planned hold API calls for this draft: 10;
- no manual scoring is included;
- no targeted repair is included;
- no larger sample expansion is included.

## Authorization Boundary

This command is not part of the next recommended authorization. The next authorization should be baseline comparison execution first, not hold execution.
