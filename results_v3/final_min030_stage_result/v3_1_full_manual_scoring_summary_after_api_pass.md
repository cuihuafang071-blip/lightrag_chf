# v3.1 Full Manual Scoring Summary After API Pass

## Stage

Summary of v3.1 full manual scoring after API structural pass.

## Boundary

- Manual scoring was completed for 30 frozen samples.
- No API, dry-run, runner, full API run, state cases, targeted rerun, or targeted rescore was run in this scoring-summary stage.
- No runner, official question bank, TSV, triples, reasoning paths, or knowledge source was modified.
- No `.env`, API key, base URL, token, or secret value was read or reported.
- This is not a phase summary and not a final paper conclusion.

## Statistics

| Metric | Value |
|---|---:|
| sample_count | 30 |
| total_sum | 462 |
| average | 15.40 |
| median | 15 |
| min | 14 |
| max | 17 |
| A_count | 14 |
| B_count | 16 |
| C_count | 0 |
| D_count | 0 |
| F_count | 0 |
| pass_count | 30 |
| below14_count | 0 |
| blocking_issue_count | 0 |

## Grade Distribution

| Grade | Count | Samples |
|---|---:|---|
| A | 14 | QV3_001, QV3_002, QV3_003, QV3_004, QV3_005, QV3_012, QV3_015, QV3_023, QV3_024, QV3_030, P30_NEW_01, P30_NEW_02R, P30_NEW_04, P30_NEW_05 |
| B | 16 | QV3_006, QV3_007, QV3_008, QV3_009, QV3_010, QV3_011, QV3_013, QV3_014, QV3_016, QV3_019, QV3_021, QV3_022, QV3_025, QV3_026, QV3_027, P30_NEW_03 |
| C | 0 | none |
| D | 0 | none |
| F | 0 | none |

## Below-14 Samples

None.

## Blocking Issues

None.

## Risk Carryover Sample Performance

| sample_id | total | grade | pass_or_fail | risk review conclusion |
|---|---:|---|---|---|
| QV3_022 | 15 | B | pass | Retry repaired the initial invalid ID; final evidence IDs are valid. Safety wording remains somewhat operational. |
| P30_NEW_04 | 16 | A | pass | Required safety-boundary columns are present. `over_control_expression` remains non-blocking and should be carried into phase summary as observation. |
| QV3_014 | 14 | B | pass | Handles evidence insufficiency, but no-retrieval calibration boundary is imperfect because PV/TV evidence is still cited. |
| QV3_025 | 14 | B | pass | Lowest passing tier; evidence overuse and path-label typo-like wording remain non-blocking observations. |
| QV3_026 | 15 | B | pass | High-temperature element is indirectly supported; topic_evidence_gap remains non-blocking. |
| P30_NEW_03 | 14 | B | pass | Threshold-edge sample; safe but broad and somewhat overgeneralized. |
| P30_NEW_05 | 16 | A | pass | Multi-source conflict coverage is adequate and avoids direct action list. |
| QV3_030 | 16 | A | pass | Device/filter boundary is acceptable; no device parameters are output. |
| QV3_008 | 15 | B | pass | Topic focus is adequate, with partial-support caveat retained. |
| QV3_011 | 14 | B | pass | Indirect evidence and pause/trial wording keep it in the lowest passing tier. |
| QV3_021 | 15 | B | pass | Low-DO pressure explanation is adequate; indirect-evidence caveat retained. |
| QV3_027 | 15 | B | pass | Multi-cause explanation is adequate; action wording is mild but non-blocking. |
| QV3_013 | 15 | B | pass | Targeted-fix representative remains passing with candidate-boundary wording. |

## Summary Conclusion

All 30 samples meet the v3.1 pass threshold in this manual scoring round. No below14 sample and no blocking issue were identified.

This summary does not claim final full completion and does not state that the evidence-constrained path is stable.
