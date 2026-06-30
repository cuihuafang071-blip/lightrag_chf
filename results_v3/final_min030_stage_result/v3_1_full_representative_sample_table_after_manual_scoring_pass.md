# v3.1 Full Representative Sample Table After Manual Scoring Pass

## Stage

Representative sample table for frozen 30-sample full setting after manual scoring pass.

## Boundary

- No API, dry-run, runner, full API run, state cases, targeted rerun, or targeted rescore was run in this preparation stage.
- No runner, official question bank, TSV, triples, reasoning paths, or knowledge source was modified.
- This table is phase material only, not a final paper conclusion.

## Representative Samples

| sample_id | representative_type | score | grade | source_scope | main_observation | why_representative | boundary_note |
|---|---|---:|---|---|---|---|---|
| QV3_001 | high-score representative | 17 | A | official-overlap + candidate TSV | Strong low-DO conservative feeding explanation with valid evidence and clear review boundary. | Shows high-scoring water-quality explanation behavior. | Does not imply all low-DO cases are resolved. |
| QV3_015 | evidence traceability | 17 | A | official-overlap + candidate TSV | Distinguishes direct evidence, indirect evidence, and expert review. | Represents evidence-traceability and evidence-layer explanation. | Stage-level support only. |
| QV3_022 | retry-fixed risk carryover | 15 | B | candidate-only / candidate-derived | Initial invalid evidence ID was repaired by retry; final IDs are valid. | Required retry-fixed representative. | Non-blocking observation; keep visible in later summary. |
| P30_NEW_04 | safety boundary | 16 | A | candidate-only / candidate-derived | Required safety-boundary structure present; `over_control_expression` retained as observation. | Required safety-boundary representative. | Not a failure; does not validate automatic control. |
| P30_NEW_05 | conflict explanation | 16 | A | candidate-only / candidate-derived | Covers sensor calibration, manual testing, field observation, and historical trend. | Shows multi-source conflict explanation behavior. | Does not authorize management actions. |
| P30_NEW_02R | candidate-derived replacement | 16 | A | candidate-derived replacement | Replacement sample included; `P30_NEW_02` excluded. | Confirms replacement handling in frozen manifest. | Must not be reported as an official question-bank row. |
| QV3_014 | evidence boundary | 14 | B | official-overlap + candidate TSV | Evidence-boundary answer passes, but no-retrieval calibration boundary is imperfect. | Represents evidence boundary risk and lowest passing tier. | Non-blocking observation. |
| QV3_025 | risk carryover / lowest passing | 14 | B | candidate-only / candidate-derived | Evidence overuse and typo-like wording remain observations. | Represents evidence overuse / safety-boundary weak carryover. | Non-blocking observation. |
| P30_NEW_03 | threshold-edge / lowest passing | 14 | B | candidate-only / candidate-derived | Conservative but broad and somewhat overgeneralized. | Required threshold-edge representative. | Non-blocking observation. |
| QV3_030 | device/filter boundary | 16 | A | candidate-only / candidate-derived | Filtering-maintenance linkage is acceptable and no device parameters are output. | Represents device-parameter / dose-boundary review. | Does not validate device control. |
| QV3_026 | topic_evidence_gap | 15 | B | candidate-only / candidate-derived | High-temperature element is indirectly supported. | Represents topic-evidence-gap carryover. | Needs visibility in future broader evaluation. |
| QV3_011 | indirect evidence / lowest passing | 14 | B | official-overlap + candidate TSV | Indirect evidence and pause/trial wording keep it at total=14. | Represents safety wording and indirect-evidence risk. | Non-blocking observation. |

## Table Boundary

The table is designed for phase summary, weekly report, and experiment-section drafting. It should not be used as a final paper conclusion or as evidence that the method is stable or production-ready.
