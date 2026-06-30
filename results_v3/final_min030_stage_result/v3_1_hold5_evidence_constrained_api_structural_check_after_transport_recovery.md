# v3.1 Hold5 Evidence-Constrained API Structural Check After Transport Recovery

## Boundary

Current-output structural check for the existing hold5 API output after transport recovery.

- No API, runner, dry-run, hold rerun, frozen30 run, baseline rerun, evidence rerun, targeted rerun, targeted rescore, larger sample run, or v3.2 modification was run.
- No code, TSV, triples, reasoning paths, knowledge source, sealed frozen30 result, or baseline result was modified.
- No stale preflight file was overwritten.
- No `.env`, API key, base URL, token, or secret value is reported.

## Input

```text
results_v3/question_evidence_constrained_results_v3_1_hold5_after_full30.md
```

## Structural Checks

| Check item | Result |
|---|---|
| output exists | pass |
| output non-empty | pass |
| sample_count | 5 |
| IDs exactly hold5 | pass |
| missing IDs | none |
| extra IDs | none |
| duplicate IDs | none |
| frozen30-only rows | absent |
| `P30_NEW_02` | absent |
| `P30_NEW_02R` | absent |
| answer sections | 5 |
| empty answers | none detected |
| API failure marker | none detected |
| half-output marker | none detected |
| final invalid evidence IDs | none |
| evidence hallucination | no for all 5 samples |
| ID retry attempts | 0 for all 5 samples |
| non-evidence risk flags | none detected by runner |

## IDs

```text
QV3_017,QV3_018,QV3_020,QV3_028,QV3_029
```

## Evidence ID Check

| sample_id | final_invalid_used_ids | final_evidence_id_hallucination | id_retry_status |
|---|---|---|---|
| QV3_017 | none | no | not_needed |
| QV3_018 | none | no | not_needed |
| QV3_020 | none | no | not_needed |
| QV3_028 | none | no | not_needed |
| QV3_029 | none | no | not_needed |

## Structural Decision

Hold5 current-output structural status: **pass**.

This permits manual scoring under the current authorization. It does not mean the hold evaluation is successful, stable, production-ready, or suitable for final conclusions.
