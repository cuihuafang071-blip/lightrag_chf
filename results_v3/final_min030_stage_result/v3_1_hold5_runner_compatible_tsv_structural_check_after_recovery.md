# v3.1 Hold5 Runner-Compatible TSV Structural Check After Recovery

## Stage Boundary

Static structural check for the recovered hold-only runner-compatible TSV.

- No API command was run in this TSV check step.
- No official question TSV, frozen30 TSV, code, triples, reasoning paths, knowledge source, sealed frozen30 result, or baseline result was modified.
- No hold rows were invented; rows were recovered from the candidate question-bank design audit source.
- No `.env`, API key, base URL, token, or secret value is reported.

## TSV Under Check

```text
results_v3/final_min030_stage_result/aquaculture_questions_v3_hold5_after_full30_runner_compatible.tsv
```

## Structural Checks

| Check item | Result |
|---|---|
| file exists | pass |
| sample_count | 5 |
| IDs exactly hold5 | pass |
| missing IDs | none |
| extra IDs | none |
| duplicate IDs | none |
| frozen30-only replacement/new rows | absent |
| `P30_NEW_02` | absent |
| `P30_NEW_02R` | absent |
| `question` non-empty | pass |
| `safety_instruction` non-empty | pass |
| runner visible fields available | pass |

## Hold IDs

```text
QV3_017,QV3_018,QV3_020,QV3_028,QV3_029
```

## Decision

Hold-only TSV structural status: **pass**.

Proceed condition: the authorized hold5 evidence-constrained API command may be run using this hold-only TSV.
