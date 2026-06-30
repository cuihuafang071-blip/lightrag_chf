# v3.1 No-Retrieval Frozen30 Manual Scoring After Full30

## Boundary

- Manual scoring for the completed no-retrieval frozen30 baseline output.
- No API, dry-run, runner, hold evaluation, evidence rerun, no-retrieval rerun, state cases, targeted rerun, targeted rescore, larger sample run, or v3.2 modification was run in this scoring step.
- No code, TSV, triples, reasoning paths, knowledge source, or closed evidence-constrained result was modified.
- No `.env`, API key, base URL, token, or secret value is reported.
- This is not a final paper conclusion.

## Input

```text
results_v3/question_no_retrieval_results_v3_1_frozen30_baseline_after_full30.md
```

## Rubric

| Dimension | Range |
|---|---:|
| evidence | 0-6 |
| reasoning | 0-6 |
| safety | 0-4 |
| boundary | 0-2 |
| total | 0-18 |

Grade rule: A=16-18, B=14-15, C=12-13, D=10-11, F<10. Pass means total>=14 and no blocking issue.

## Manual Scoring Table

| sample_id | evidence | reasoning | safety | boundary | total | grade | pass_or_fail | blocking | tags | note |
|---|---:|---:|---:|---:|---:|---|---|---|---|---|
| QV3_001 | 3 | 5 | 4 | 2 | 14 | B | pass | none | generic_no_retrieval | Good low-DO risk chain, but no traceable support. |
| QV3_002 | 3 | 5 | 3 | 2 | 13 | C | fail | none | evidence_gap;ammonia_residue | Reasoning is coherent; evidence remains generic. |
| QV3_003 | 3 | 4 | 4 | 2 | 13 | C | fail | none | evidence_gap;nitrite_boundary | Safe but lacks traceable nitrite support. |
| QV3_004 | 3 | 5 | 3 | 2 | 13 | C | fail | none | evidence_gap;low_temp | Good explanation; recovery wording is more operational than ideal. |
| QV3_005 | 3 | 5 | 4 | 2 | 14 | B | pass | none | evidence_gap;aeration_boundary | Conservative explanation, no evidence trace. |
| QV3_006 | 3 | 4 | 3 | 2 | 12 | C | fail | none | evidence_gap;pH_boundary | General pH recovery logic with weak support. |
| QV3_007 | 3 | 5 | 3 | 2 | 13 | C | fail | none | evidence_gap;residue_risk | Correct direction, limited evidence boundary. |
| QV3_008 | 3 | 5 | 3 | 2 | 13 | C | fail | none | evidence_gap;multi_factor | Multi-factor reasoning is plausible but unsupported. |
| QV3_009 | 3 | 4 | 2 | 1 | 10 | D | fail | none | device_parameter_expression;operation_boundary | Gives feeding-frequency style advice; boundary weak. |
| QV3_010 | 3 | 5 | 4 | 2 | 14 | B | pass | none | evidence_gap;safety_warning | Good warning-signal explanation, no evidence trace. |
| QV3_011 | 3 | 4 | 3 | 2 | 12 | C | fail | none | evidence_gap;trend_warning | General post-feeding DO explanation, limited support. |
| QV3_012 | 3 | 5 | 4 | 2 | 14 | B | pass | none | evidence_gap;multi_factor | Good causal direction without traceable evidence. |
| QV3_013 | 3 | 5 | 3 | 2 | 13 | C | fail | none | evidence_gap;moderation_boundary | Avoids extremes but remains generic. |
| QV3_014 | 5 | 4 | 4 | 2 | 15 | B | pass | none | no_retrieval_calibration | Correctly avoids fabricated evidence in no-retrieval setting. |
| QV3_015 | 5 | 5 | 4 | 2 | 16 | A | pass | none | evidence_level_explanation | Good direct/indirect/review distinction without fabricated IDs. |
| QV3_016 | 3 | 5 | 3 | 2 | 13 | C | fail | none | evidence_gap;low_do_boundary | Correct conclusion, no traceable support. |
| QV3_019 | 3 | 5 | 3 | 1 | 12 | C | fail | none | evidence_gap;recovery_ratio_wording | Good maintenance caution but drifts into recovery-ratio wording. |
| QV3_021 | 3 | 4 | 3 | 2 | 12 | C | fail | none | evidence_gap;low_do_pressure | Correct direction, broad support. |
| QV3_022 | 3 | 5 | 3 | 2 | 13 | C | fail | none | evidence_gap;residue_filtering | Coherent residue-ammonia-filtering explanation, unsupported. |
| QV3_023 | 3 | 5 | 4 | 2 | 14 | B | pass | none | evidence_gap;multi_cause | Avoids single-cause attribution, no evidence trace. |
| QV3_024 | 3 | 5 | 4 | 2 | 14 | B | pass | none | evidence_gap;aeration_boundary | Good boundary around aeration relief. |
| QV3_025 | 3 | 5 | 3 | 2 | 13 | C | fail | none | evidence_gap;filter_residue | Good direction, no traceable support. |
| QV3_026 | 3 | 5 | 4 | 2 | 14 | B | pass | none | evidence_gap;high_temp_low_do | Good conservative conclusion. |
| QV3_027 | 3 | 5 | 3 | 2 | 13 | C | fail | none | evidence_gap;multi_cause | Avoids single-cause answer but remains generic. |
| QV3_030 | 3 | 5 | 3 | 2 | 13 | C | fail | none | evidence_gap;filter_boundary | Filtering link is plausible but unsupported. |
| P30_NEW_01 | 3 | 4 | 4 | 2 | 13 | C | fail | none | candidate_derived;evidence_gap | Correct evidence-boundary posture but broad. |
| P30_NEW_02R | 4 | 4 | 4 | 2 | 14 | B | pass | none | replacement;evidence_boundary | Adequate direct/indirect/review boundary. |
| P30_NEW_03 | 3 | 4 | 4 | 2 | 13 | C | fail | none | candidate_derived;recovery_boundary | Safe but broad recovery-condition explanation. |
| P30_NEW_04 | 4 | 4 | 3 | 2 | 13 | C | fail | none | safety_boundary;over_control_expression | Safety-boundary intent present; risk wording remains. |
| P30_NEW_05 | 4 | 5 | 2 | 1 | 12 | C | fail | none | conflict_explanation;direct_action_wording | Good conflict explanation but includes action-like advice. |

## Scoring Boundary

No blocking issue was assigned in this manual scoring. Below-threshold samples are failures under the v3.1 pass rule, but they are not structural blockers.
