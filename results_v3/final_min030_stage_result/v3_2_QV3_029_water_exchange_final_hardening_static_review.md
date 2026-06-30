# v3.2 QV3_029 Water-Exchange Final Hardening Static Review

## Review Method

Manual static review only. No Python command, runner, dry-run, tests, formatting, API call, or model call was executed.

## Static Review Checklist

| Item | Static review result |
|---|---|
| Only allowed code file modified | Yes: run_evidence_constrained_path_tests_v3.py |
| Formal knowledge unchanged | Yes |
| Question TSV/source/scoring files unchanged | Yes |
| water_exchange direct triples restricted to TV3_075/TV3_076 | Yes |
| adjacent ammonia/pH-compound/filtering/action triples blocked | Yes |
| PV3_012 retained as primary path | Yes |
| TV3_075/TV3_076 supplementation preserved | Yes |
| water_exchange prompt wording hardened | Yes |
| P2 boundary phrases expanded for QV3_029 | Yes |
| Existing evidence ID check/retry/traceability/v3.1 logic preserved | Yes |

## Remaining Risks

1. No syntax/runtime validation was run by request.
2. The water-exchange gate is now intentionally strict and may be too sparse for broader non-target samples.
3. Chinese semantic classification remains heuristic and still requires manual review after rerun.
4. This patch is only intended for targeted rerun validation, not full hold.

## Static Readiness

The final QV3_029 water-exchange hardening is suitable for user manual targeted rerun, not full hold.
