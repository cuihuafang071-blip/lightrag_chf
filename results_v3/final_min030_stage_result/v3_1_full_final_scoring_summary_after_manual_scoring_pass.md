# v3.1 Full Final Scoring Summary After Manual Scoring Pass

## Stage

Final scoring summary material for the frozen 30-sample full setting after manual scoring pass.

## Boundary

- No API, dry-run, runner, full API run, state cases, targeted rerun, or targeted rescore was run in this summary preparation stage.
- No runner, official question bank, TSV, triples, reasoning paths, or knowledge source was modified.
- No `.env`, API key, base URL, token, or secret value was read or reported.
- This summary is reusable stage material, not a final paper conclusion.

## Score Summary

| Metric | Value |
|---|---:|
| sample_count | 30 |
| total_sum | 462 |
| average | 15.40 |
| median | 15 |
| min | 14 |
| max | 17 |
| pass_count | 30 |
| below14_count | 0 |
| blocking_issue_count | 0 |

## Grade Distribution

| Grade | Count | Samples |
|---|---:|---|
| A | 14 | QV3_001, QV3_002, QV3_003, QV3_004, QV3_005, QV3_012, QV3_015, QV3_023, QV3_024, QV3_030, P30_NEW_01, P30_NEW_02R, P30_NEW_04, P30_NEW_05 |
| B | 16 | QV3_006, QV3_007, QV3_008, QV3_009, QV3_010, QV3_011, QV3_013, QV3_014, QV3_016, QV3_019, QV3_021, QV3_022, QV3_025, QV3_026, QV3_027, P30_NEW_03 |
| C | 0 | none |
| D | 0 | none |
| F | 0 | none |

## Lowest Passing Samples

```text
QV3_006,QV3_007,QV3_011,QV3_014,QV3_016,QV3_025,P30_NEW_03
```

These samples scored total=14 and should be retained in later stage-level interpretation as passing but risk-observed cases.

## Pass And Blocking Status

- pass_count = 30
- below14_count = 0
- blocking_issue_count = 0

No targeted repair is indicated by this scoring summary. This does not authorize targeted rerun, targeted rescore, or final paper conclusion drafting.

## Reporting Boundary

Recommended wording:

> In the frozen 30-sample setting, manual scoring showed 30/30 samples meeting the v3.1 pass threshold, with no below14 samples and no blocking issue observed.

Do not use this summary to claim method stability, production readiness, or automatic feeding-control validation.
