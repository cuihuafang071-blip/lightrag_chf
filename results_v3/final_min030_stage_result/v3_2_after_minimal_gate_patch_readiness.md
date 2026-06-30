# v3.2 After Minimal Gate Patch Readiness

## Readiness Decision

1. Can proceed to user manual targeted rerun, not full hold.

## Basis

- Minimal gate code implementation was limited to run_evidence_constrained_path_tests_v3.py.
- Formal knowledge files were not modified.
- No triples, paths, sources, topic tags, question TSVs, sealed/baseline/hold/scoring files were changed.
- No API, runner, dry-run, rerun, rescore, test, format, or Python command was executed during implementation.
- Manual targeted rerun instructions were provided with `--skip-dotenv` and the target-only TSV.

## Required Manual Validation Scope

The next run, if the user chooses to perform it manually, should be limited to:

- evidence-constrained path runner only;
- target-only TSV only;
- sample IDs QV3_017,QV3_018,QV3_029 only;
- `--skip-dotenv`;
- new output filename.

## Not Supported

This patch does not support claims that v3.2 is fixed, hold-passing, stable, generalized, or production-ready. It only makes the runner ready for a user manual targeted rerun.
