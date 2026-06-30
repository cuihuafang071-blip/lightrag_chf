# v3.1 Hold5 Evidence-Constrained API Structural Check After Full30

## Stage Boundary

Preflight and structural-blocking check for the requested independent hold5 evidence-constrained evaluation.

- Hold5 API was not run.
- No frozen30, baseline rerun, no-retrieval, structured path, state cases, targeted rerun, targeted rescore, larger sample, v3.2 modification, knowledge-base modification, code edit, TSV edit, triples edit, or reasoning-path edit was run or made.
- No closed frozen30 evidence-constrained or baseline comparison result was modified.
- No `.env`, API key, base URL, token, or secret value is reported here.
- This is not manual scoring and not a final paper conclusion.

## Requested Hold IDs

```text
QV3_017,QV3_018,QV3_020,QV3_028,QV3_029
```

## Preflight Result

| Check item | Result |
|---|---|
| intended output path | `results_v3/question_evidence_constrained_results_v3_1_hold5_after_full30.md` |
| intended output existed before run | no |
| source question file | `aquaculture_questions_v3.tsv` |
| hold IDs present in source question file | fail |
| `QV3_017` | missing |
| `QV3_018` | missing |
| `QV3_020` | missing |
| `QV3_028` | missing |
| `QV3_029` | missing |
| frozen30 TSV used | no |
| API command executed | no |
| output file created | no |

## Source File ID Observation

The allowed source question file currently exposes only the following IDs:

```text
QV3_001,QV3_002,QV3_003,QV3_004,QV3_005,QV3_006,QV3_007,QV3_008,QV3_009,QV3_010,QV3_011,QV3_012,QV3_013,QV3_014,QV3_015
```

The requested hold IDs are therefore not available to the authorized runner command as written.

## Structural Decision

Hold5 evidence-constrained structural status: **blocking preflight failure**.

Reason: the requested hold IDs are absent from the authorized source question file. Running the authorized command would not produce a valid hold5 evaluation scope.

## Required Stop

Per the user boundary, stop here:

- do not run hold API;
- do not create a fake API output;
- do not score hold results;
- do not run targeted repair or rescore;
- do not modify the source TSV or create a new hold TSV;
- do not run frozen30 or baseline reruns;
- do not proceed to v3.2 expansion or final synthesis.
