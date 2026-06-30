# v3.1 Hold5 Issue Analysis After Full30

## Boundary

Issue analysis for the failed hold5 preflight. No API, scoring, rerun, repair, or dataset modification was performed.

## Blocking Issue

| Issue | Severity | Evidence | Consequence |
|---|---|---|---|
| Requested hold IDs are absent from `aquaculture_questions_v3.tsv` | blocking | Static ID check returned all five requested IDs as missing. | The authorized hold5 runner command cannot produce the requested 5-sample hold evaluation. |

## Not Performed

- Hold5 API run was not performed.
- Hold5 manual scoring was not performed.
- Frozen30 results were not modified.
- Baseline comparison results were not modified.
- No hold-only TSV was created.
- No v3.2 or larger-sample change was made.

## Required Resolution Before Execution

Before hold execution can be authorized again, the user must separately decide how the hold rows should be supplied. Any solution that creates or modifies a TSV, restores source rows, or maps hold IDs to another file is outside this turn's authorization and must be explicitly scoped.

## Claim Boundary

This blocker does not evaluate hold-set performance. It only shows that the requested hold IDs are not present in the authorized source question file for this run.
