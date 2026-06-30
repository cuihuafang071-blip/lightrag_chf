# v3.1 Full Optional Validation Plan

## Stage

Optional validation plan after v3.1 frozen 30-sample full setting closure.

## Boundary

- This file is a plan only.
- No API, dry-run, runner, full API run, state cases, manual scoring, targeted rerun, or targeted rescore was run.
- No runner, official question bank, TSV, triples, reasoning paths, or knowledge source was modified.
- No `.env`, API key, base URL, token, or secret value was read or reported.

## Optional Validation Tracks

| Track | Purpose | Inputs to define before execution | Execution status |
|---|---|---|---|
| baseline comparison | Support comparative claims against structured path, no-retrieval baseline, or other baselines | baseline definitions, sample scope, cost boundary, output names, scoring rules | not executed |
| independent hold evaluation | Test behavior on held-out samples separately from frozen 30-sample setting | hold sample IDs, inclusion labels, command preparation, evaluation rubric | not executed |
| larger sample expansion | Test whether phase-level observations hold beyond 30 samples | expanded sample manifest, source labels, cost cap, rollback rules | not executed |
| ablation / gate comparison | Inspect contribution of gates or promptfix layers | ablation variants, expected outputs, scoring criteria | not executed |
| risk samples targeted observation | Monitor non-blocking risk samples without automatically repairing them | risk sample list, observation fields, no-rerun boundary | not executed |

## Risk Samples For Targeted Observation

```text
QV3_022,P30_NEW_04,QV3_014,QV3_025,P30_NEW_03,
QV3_006,QV3_007,QV3_011,QV3_016,QV3_026
```

Observation only means retaining these samples in later reviews. It does not authorize targeted rerun, targeted rescore, or answer modification.

## Suggested Order

1. Prepare paper experiment material using the current frozen 30-sample closure package.
2. Decide whether baseline comparison is required for the target paper section.
3. Decide whether independent hold evaluation is needed.
4. If broader claims are needed, prepare a larger-sample manifest and command-preparation protocol.
5. Keep risk samples visible in future analyses.

## Stop Conditions Before Any Future Execution

Before any future validation run, separately confirm:

- sample scope;
- command draft;
- cost boundary;
- output paths;
- scoring rubric;
- rollback / failure criteria;
- whether API execution is authorized.

## Plan Conclusion

The current stage requires no targeted repair. Future validation is optional and should be separately authorized and scoped before any execution.
