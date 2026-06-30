# v3.2 Gate Hardening Bugfix Static Review

## Review Method

Manual static review only. No Python command, runner, dry-run, tests, formatting, API call, or model call was executed.

## Static Review Checklist

| Item | Static review result |
|---|---|
| Only allowed code file modified | Yes: run_evidence_constrained_path_tests_v3.py |
| Formal knowledge unchanged | Yes |
| Question TSV/source/scoring files unchanged | Yes |
| Hard narrowing runs before allowed-ID construction | Yes |
| ph_health_stress adjacent evidence blocked from final retrieved evidence | Yes |
| ammonia filtering/cleaning operation evidence blocked from direct prompt evidence | Yes |
| water-exchange primary evidence retained as primary target | Yes |
| P0/P2 semantic phrase lists expanded | Yes |
| Per-sample gate status fields added | Yes |
| Existing evidence ID check/retry/traceability/v3.1 logic preserved | Yes |

## Remaining Risks

1. No syntax/runtime validation was run by request.
2. Hard narrowing is intentionally narrow but may reduce useful secondary context in pH-health/stress samples.
3. Chinese semantic classification is still heuristic and may require manual review for long multi-clause sentences.
4. Primary triples are retained when present in retrieved triples or as supporting triples through the retained primary path; the patch does not add new triples from the knowledge base.
5. The next manual rerun must inspect `v3_2_gate_status` and `v3_2_manual_scoring_ready` before any scoring decision.

## Static Readiness

The hardening patch is suitable for user manual targeted rerun, not full hold.
