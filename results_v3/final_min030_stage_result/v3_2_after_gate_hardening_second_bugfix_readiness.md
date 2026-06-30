# v3.2 After Gate Hardening Second Bugfix Readiness

## Readiness Decision

1. Can proceed to user manual targeted rerun after second hardening bugfix, not full hold.

## Basis

- Second hardening bugfix was limited to run_evidence_constrained_path_tests_v3.py.
- Formal knowledge files were not modified.
- No triples, paths, sources, topic tags, question TSVs, sealed/baseline/hold/scoring files were changed.
- No API, runner, dry-run, rerun, rescore, test, format, or Python command was executed during the bugfix.
- Manual targeted rerun instructions were provided with `--skip-dotenv` and the target-only TSV.

## Required Manual Validation Scope

The next manual run should remain limited to:

- evidence-constrained path runner only;
- target-only TSV only;
- sample IDs QV3_017,QV3_018,QV3_029 only;
- `--skip-dotenv`;
- new output filename.

## Not Supported

This second hardening bugfix does not support claims that v3.2 is fixed, hold-passing, stable, generalized, or production-ready. It only makes the patch ready for a user manual targeted rerun.
