# v3.1 Full API Issue Analysis After Dry-Run Pass

## Stage

Issue analysis for v3.1 full API output after dry-run pass.

## Command Boundary

- API execution was completed once for the authorized frozen 30-sample manifest.
- No dry-run, state cases, or manual scoring were run in this issue-analysis stage.
- No code, TSV, official question bank, triples, reasoning paths, or knowledge source was modified.
- No `.env`, API key, base URL, token, or secret value is included here.

## Blocking Issue Review

| Issue class | Count | Blocking status |
|---|---:|---|
| sample count mismatch | 0 | none |
| missing frozen sample IDs | 0 | none |
| extra sample IDs | 0 | none |
| duplicate sample IDs | 0 | none |
| hold IDs mixed in | 0 | none |
| `P30_NEW_02` mixed in | 0 | none |
| `P30_NEW_02R` missing | 0 | none |
| empty final paths | 0 | none |
| empty allowed IDs | 0 | none |
| empty final answers | 0 | none |
| final invalid evidence IDs | 0 | none |
| evidence hallucination | 0 | none |
| retry abnormality | 0 | none |
| blocking internal / meta-language leakage | 0 | none |
| blocking unsafe operation suggestion | 0 | none |

## Non-Blocking Observations

| Sample | Observation | Carryover action |
|---|---|---|
| QV3_022 | Initial invalid evidence ID `TV3_025` appeared before retry. The retry repaired the output, and final invalid evidence IDs are none. | Retain as retry-behavior note for manual scoring preparation. |
| P30_NEW_04 | Runner flagged `over_control_expression`. The final answer frames the case as safety review and avoids automatic control, fixed dosage, or direct operational execution. | Retain as safety-boundary observation for manual scoring. |

## Risk Carryover Notes

The following 30q carryover samples remain relevant for manual scoring review:

```text
QV3_008,QV3_011,QV3_013,QV3_014,QV3_021,
QV3_025,QV3_026,QV3_027,QV3_030,
P30_NEW_03,P30_NEW_05
```

These are risk notes, not structural blocking issues in the API run check.

## Boundary

- This issue analysis is structural and preparatory only.
- It does not assign manual scores.
- It does not state that full has passed.
- It does not state that the evidence-constrained path is stable.
- It does not authorize targeted rescore or manual scoring.

## Conclusion

No blocking API structural issue remains. The output can proceed to manual scoring preparation, not manual scoring execution.
