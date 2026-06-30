# v3.2 Minimal Gate Patch Bugfix Static Review

## Review Method

Manual static review only. No Python command, runner, dry-run, tests, formatting, API call, or model call was executed.

## Static Review Checklist

| Item | Static review result |
|---|---|
| Only allowed code file modified | Yes: run_evidence_constrained_path_tests_v3.py |
| Formal knowledge unchanged | Yes |
| Question TSV/source/scoring files unchanged | Yes |
| QV3_017 spaced pH trigger covered | Yes: regex supports `pH\s*偏低` and case-insensitive PH. |
| QV3_017 ph primary rerank strengthened | Yes: PV3_011/TV3_073/TV3_074 boosted; adjacent evidence demoted. |
| QV3_017 prompt constraints strengthened | Yes |
| QV3_018 action/recovery wording added to prompt and semantic detector | Yes |
| QV3_029 boundary markers expanded | Yes |
| Existing evidence ID check/retry/traceability/v3.1 logic preserved | Yes |

## Remaining Risks

1. No syntax/runtime validation was run by request.
2. Chinese semantic classification remains heuristic; complex multi-clause statements may still need manual review.
3. Very broad term `立即` may create P2/P1 noise, but it is intentionally tracked because target samples are safety-boundary sensitive.
4. Rerank boost/demotion values are static and should be reviewed after the next manual targeted rerun.

## Static Readiness

The bugfix is limited and suitable for user manual targeted rerun, not full hold.
