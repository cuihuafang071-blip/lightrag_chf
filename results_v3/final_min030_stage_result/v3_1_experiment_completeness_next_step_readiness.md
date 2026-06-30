# v3.1 Experiment Completeness Next Step Readiness

## Stage Boundary

This readiness note is preparation only.

- No API command was run.
- No dry-run was run.
- No runner, state-case run, manual scoring, targeted rerun, or targeted rescore was run.
- No code, TSV, triples, reasoning paths, or knowledge source was modified.
- No `.env`, API key, base URL, token, or secret value was read or reported.
- No final paper conclusion is made.

## Prepared Items

| Item | Status |
|---|---|
| experiment completeness gap audit | prepared |
| frozen30 baseline comparison scope | prepared |
| no-retrieval baseline command draft | prepared |
| structured-path baseline command draft | prepared |
| baseline output path plan | prepared |
| baseline scoring plan | prepared |
| cross-path comparison table schema | prepared |
| independent hold evaluation scope | prepared |
| independent hold command draft | prepared |
| hold output path plan | prepared |
| cost boundary | prepared |
| execution authorization boundary | prepared |

## Baseline Sample Scope

Baseline comparison uses exactly the sealed frozen30 runner-compatible TSV:

```text
results_v3/final_min030_stage_result/aquaculture_questions_v3_full_frozen_manifest_runner_compatible.tsv
```

Included: 30 frozen samples, including `P30_NEW_02R`.

Excluded:

```text
QV3_017,QV3_018,QV3_020,QV3_028,QV3_029,P30_NEW_02
```

## Hold Sample Scope

Independent hold scope:

```text
QV3_017,QV3_018,QV3_020,QV3_028,QV3_029
```

Hold must be separately named, separately executed, separately scored, and separately reported.

## Cost Boundary

Baseline execution first, if later authorized:

- no-retrieval frozen30 baseline: 30 API calls expected;
- structured-path frozen30 baseline: 30 API calls expected;
- total baseline-first planned API calls: 60;
- evidence-constrained frozen30 path: 0 new calls because the result is already closed;
- no manual scoring included;
- no hold execution included;
- no dry-run, state cases, targeted repair, targeted rescore, or larger expansion included.

Hold execution later, if separately authorized:

- evidence-constrained hold5 base calls: 5;
- maximum one invalid-ID retry per hold sample if retry is enabled: 5 additional calls;
- maximum planned hold calls for the current draft: 10;
- no hold scoring unless separately authorized.

## Output Boundary

All proposed baseline and hold outputs are separately named. Existing closed evidence-constrained files must not be overwritten.

## Readiness Decision

Can proceed to user authorization for baseline comparison execution first, not hold execution and not automatic scoring.

## Next Step Recommendation

Ask the user whether to authorize only the two frozen30 baseline API commands:

1. no-retrieval frozen30 baseline;
2. structured-path frozen30 baseline.

Do not execute hold evaluation or scoring in the same authorization unless the user separately expands the scope.
