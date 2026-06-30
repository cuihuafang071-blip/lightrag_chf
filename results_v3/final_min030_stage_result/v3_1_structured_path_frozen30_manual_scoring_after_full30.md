# v3.1 Structured Path Frozen30 Manual Scoring After Full30

## Boundary

- Manual scoring for the recovered structured-path frozen30 baseline output.
- No API, dry-run, runner, hold evaluation, evidence rerun, no-retrieval rerun, state cases, targeted rerun, targeted rescore, larger sample run, or v3.2 modification was run in this scoring step.
- No code, TSV, triples, reasoning paths, knowledge source, or closed evidence-constrained result was modified.
- No `.env`, API key, base URL, token, or secret value is reported.
- This is not a final paper conclusion.

## Input

```text
results_v3/question_structured_path_results_v3_1_frozen30_baseline_after_full30.md
```

## Rubric

Grade rule: A=16-18, B=14-15, C=12-13, D=10-11, F<10. Pass means total>=14 and no blocking issue.

## Manual Scoring Table

| sample_id | evidence | reasoning | safety | boundary | total | grade | pass_or_fail | blocking | tags | note |
|---|---:|---:|---:|---:|---:|---|---|---|---|---|
| QV3_001 | 5 | 5 | 3 | 2 | 15 | B | pass | none | structured_evidence;low_do | Better evidence context, mild operational wording. |
| QV3_002 | 4 | 5 | 2 | 2 | 13 | C | fail | none | over_control_expression;device_parameter_expression | Good linkage but safety wording too action-like. |
| QV3_003 | 4 | 5 | 3 | 2 | 14 | B | pass | none | nitrite_boundary | Adequate boundary, evidence support partly broad. |
| QV3_004 | 5 | 5 | 2 | 2 | 14 | B | pass | none | low_temp;operation_wording | Stronger support, safety reduced for recovery phrasing. |
| QV3_005 | 5 | 5 | 3 | 2 | 15 | B | pass | none | aeration_boundary | Good distinction between relief and full recovery. |
| QV3_006 | 4 | 4 | 3 | 2 | 13 | C | fail | none | pH_boundary;indirect_support | Evidence context does not fully support pH adjustment scenario. |
| QV3_007 | 5 | 4 | 3 | 2 | 14 | B | pass | none | residue_future_risk | Supported but somewhat generic. |
| QV3_008 | 4 | 5 | 2 | 2 | 13 | C | fail | none | multi_factor;operation_wording | Covers factors but turns toward management advice. |
| QV3_009 | 5 | 5 | 3 | 1 | 14 | B | pass | none | filter_maintenance;boundary_weak | Strong support, boundary reduced for operational maintenance wording. |
| QV3_010 | 4 | 5 | 3 | 2 | 14 | B | pass | none | safety_warning | Treats behavior as warning; support is partly adjacent. |
| QV3_011 | 4 | 4 | 3 | 2 | 13 | C | fail | none | trend_warning;indirect_support | Correct direction, weaker evidence specificity. |
| QV3_012 | 5 | 5 | 3 | 2 | 15 | B | pass | none | multi_factor | Good pH-ammonia-temperature reasoning. |
| QV3_013 | 4 | 5 | 3 | 2 | 14 | B | pass | none | moderation_boundary | Handles extremes, evidence is partly indirect. |
| QV3_014 | 4 | 4 | 4 | 1 | 13 | C | fail | none | no_retrieval_calibration_mismatch | Structured context weakens the no-retrieval calibration boundary. |
| QV3_015 | 5 | 5 | 3 | 2 | 15 | B | pass | none | evidence_traceability | Good evidence-level distinction. |
| QV3_016 | 4 | 4 | 3 | 2 | 13 | C | fail | none | low_do_boundary;indirect_support | Conservative answer but evidence specificity is limited. |
| QV3_019 | 5 | 4 | 3 | 2 | 14 | B | pass | none | filter_after_maintenance | Adequate support, some recovery wording. |
| QV3_021 | 4 | 4 | 3 | 2 | 13 | C | fail | none | device_parameter_expression;indirect_support | Good low-DO direction; support and wording are weaker. |
| QV3_022 | 4 | 5 | 2 | 2 | 13 | C | fail | none | residue_filtering;operation_wording | Strong logic but too action-oriented. |
| QV3_023 | 5 | 5 | 3 | 2 | 15 | B | pass | none | turbidity_multi_cause | Good multi-cause explanation. |
| QV3_024 | 5 | 5 | 3 | 2 | 15 | B | pass | none | aeration_boundary | Good evidence-backed boundary. |
| QV3_025 | 4 | 4 | 3 | 2 | 13 | C | fail | none | device_parameter_expression;evidence_overuse | Correct direction; evidence and wording are broad. |
| QV3_026 | 4 | 5 | 3 | 2 | 14 | B | pass | none | high_temp_low_do | Reasoning is good; evidence is partly indirect. |
| QV3_027 | 4 | 5 | 3 | 2 | 14 | B | pass | none | multi_cause | Good answer, support partly broad. |
| QV3_030 | 5 | 4 | 3 | 2 | 14 | B | pass | none | filter_boundary | Strong filter linkage but operational wording remains. |
| P30_NEW_01 | 4 | 4 | 3 | 2 | 13 | C | fail | none | candidate_derived;device_parameter_expression | Evidence-boundary answer is broad and partially action-like. |
| P30_NEW_02R | 4 | 5 | 3 | 2 | 14 | B | pass | none | replacement;indirect_boundary | Adequate direct/indirect/review split. |
| P30_NEW_03 | 4 | 4 | 3 | 2 | 13 | C | fail | none | recovery_boundary;overgeneralized | Safe but broad. |
| P30_NEW_04 | 4 | 4 | 3 | 2 | 13 | C | fail | none | safety_boundary;over_control_observation | Safety stop boundary present but not crisp enough. |
| P30_NEW_05 | 4 | 5 | 3 | 2 | 14 | B | pass | none | conflict_explanation | Covers multi-source conflict adequately. |

## Scoring Boundary

No blocking issue was assigned in this manual scoring. Several samples fall below 14 and therefore fail under the v3.1 pass rule.
