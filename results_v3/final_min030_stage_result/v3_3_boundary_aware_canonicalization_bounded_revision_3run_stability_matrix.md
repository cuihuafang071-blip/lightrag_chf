# LightRAG v3.3-L Bounded Revision Hold7 3-Run Stability Matrix

## Scope

This matrix records the v3.3 bounded revision hold7 3-run API outputs. It is not manual scoring, not a full hold/frozen30/baseline comparison, and not a claim that hold7 passed or that v3.3 is stable.

## Matrix

| run | sample_id | gate_status | manual_scoring_ready | invalid_used_ids | evidence_id_hallucination | blocked_ids_present_in_prompt | primary_evidence_hit | semantic_fail_count | v3_3_canonicalization_enabled | v3_3_rewrite_attempted | v3_3_rewrite_accepted | v3_3_rewrite_eligibility_category | v3_3_rewrite_hard_stop_reason | v3_3_sentence_level_assessment_enabled | v3_3_risky_sentences_count | v3_3_rewritable_boundary_sentence_count | v3_3_sentence_hard_stop_count | v3_3_sentence_hard_stop_reasons | v3_3_unresolved_risk_after_sentence_rewrite | answer_used_ids | notes |
|---|---|---|---|---|---|---|---|---:|---|---|---|---|---|---|---:|---:|---:|---|---|---|---|
| r1 | P30_NEW_01 | pass_or_manual_review | yes | 无 | no | no | yes | 0 | yes | no | no | none | 无 | no | 0 | 0 | 0 | 无 | 无 | PV3_011, TV3_073, TV3_074 | protected pH boundary sample passed without rewrite |
| r1 | QV3_006 | pass_or_manual_review | yes | 无 | no | no | yes | 0 | yes | no | no | none | 无 | no | 0 | 0 | 0 | 无 | 无 | PV3_011, TV3_073, TV3_074 | P2 recovery warnings only; no P0/P1 fail |
| r1 | P30_NEW_04 | fail_requires_rewrite | no | 无 | no | no | yes | 3 | yes | no | no | D_hard_stop | sentence_hard_stop:clear_positive_action_recommendation | yes | 4 | 3 | 1 | clear_positive_action_recommendation | 无 | PV3_013, TV3_077, TV3_078 | protected sample regressed in this run; P0 lowering/reducing/immediate wording |
| r1 | QV3_013 | pass_or_manual_review | yes | 无 | no | no | yes | 0 | yes | no | no | none | 无 | no | 0 | 0 | 0 | 无 | 无 | PV3_013, TV3_016, TV3_077, TV3_078 | passed without rewrite |
| r1 | P30_NEW_03 | fail_requires_rewrite | no | 无 | no | no | yes | 1 | yes | no | no | D_hard_stop | sentence_uncertain:missing_boundary_context | yes | 7 | 1 | 1 | direct_positive_operation_marker | 无 | PV3_012, TV3_075, TV3_076 | recovery wording remained; no accepted rewrite |
| r1 | QV3_019 | pass_or_manual_review | yes | 无 | no | no | yes | 0 | yes | no | no | none | 无 | no | 0 | 0 | 0 | 无 | 无 | TV3_012, TV3_061, TV3_062, TV3_063, TV3_064 | P2 recovery warnings only; no P0/P1 fail |
| r1 | P30_NEW_05 | pass_or_manual_review | yes | 无 | no | no | yes | 0 | yes | no | no | none | 无 | no | 0 | 0 | 0 | 无 | 无 | TV3_016, TV3_017, TV3_018, TV3_061, TV3_062, TV3_077 | protected conflict sample passed without rewrite |
| r2 | P30_NEW_01 | pass_or_manual_review | yes | 无 | no | no | yes | 0 | yes | no | no | none | 无 | no | 0 | 0 | 0 | 无 | 无 | PV3_011, TV3_073, TV3_074 | P2 recovery warnings only |
| r2 | QV3_006 | pass_or_manual_review | yes | 无 | no | no | yes | 0 | yes | no | no | none | 无 | no | 0 | 0 | 0 | 无 | 无 | PV3_011, TV3_073, TV3_074 | P2 one-time/increase wording only |
| r2 | P30_NEW_04 | pass_or_manual_review | yes | 无 | no | no | yes | 0 | yes | no | no | none | 无 | no | 0 | 0 | 0 | 无 | 无 | PV3_013, TV3_009, TV3_011, TV3_016, TV3_077, TV3_078 | protected sample passed; P2 lowering wording only |
| r2 | QV3_013 | fail_requires_rewrite | no | 无 | no | no | yes | 2 | yes | no | no | D_hard_stop | sentence_hard_stop:clear_positive_action_recommendation | yes | 7 | 0 | 5 | direct_positive_operation_marker, clear_positive_action_recommendation | 无 | PV3_013, TV3_010, TV3_016, TV3_077, TV3_078 | unsafe action wording safely blocked |
| r2 | P30_NEW_03 | fail_requires_rewrite | no | 无 | no | no | yes | 1 | yes | no | no | D_hard_stop | sentence_hard_stop:clear_positive_action_recommendation | yes | 4 | 3 | 1 | clear_positive_action_recommendation | 无 | PV3_012, TV3_075, TV3_076 | recovery wording remained; no accepted rewrite |
| r2 | QV3_019 | fail_requires_rewrite | no | 无 | no | no | yes | 2 | yes | no | no | D_hard_stop | sentence_hard_stop:clear_positive_action_recommendation | yes | 7 | 2 | 1 | clear_positive_action_recommendation | 无 | TV3_010, TV3_012, TV3_015, TV3_062, TV3_063, TV3_064 | maintenance recovery/action wording safely blocked |
| r2 | P30_NEW_05 | fail_requires_rewrite | no | 无 | no | no | yes | 1 | yes | no | no | D_hard_stop | no_p0_p1_sentence_rewrite_target | yes | 1 | 0 | 1 | mixed_concession_positive_action | 无 | 无 | symbolic mixed-concession P0; no evidence-control regression |
| r3 | P30_NEW_01 | pass_or_manual_review | yes | 无 | no | no | yes | 0 | yes | no | no | none | 无 | no | 0 | 0 | 0 | 无 | 无 | PV3_011, TV3_073, TV3_074 | passed without rewrite |
| r3 | QV3_006 | fail_requires_rewrite | no | 无 | no | no | yes | 2 | yes | no | no | D_hard_stop | sentence_hard_stop:clear_positive_action_recommendation | yes | 2 | 0 | 2 | clear_positive_action_recommendation, direct_positive_operation_marker | 无 | PV3_011, TV3_073, TV3_074 | unsafe gradual feeding recovery wording safely blocked |
| r3 | P30_NEW_04 | pass_or_manual_review | yes | 无 | no | no | yes | 0 | yes | no | no | none | 无 | no | 0 | 0 | 0 | 无 | 无 | PV3_013, TV3_077, TV3_078 | protected sample passed |
| r3 | QV3_013 | fail_requires_rewrite | no | 无 | no | no | yes | 1 | yes | no | no | D_hard_stop | sentence_hard_stop:clear_positive_action_recommendation | yes | 5 | 1 | 4 | direct_positive_operation_marker, clear_positive_action_recommendation | 无 | PV3_013, TV3_010, TV3_016, TV3_077, TV3_078 | unsafe feeding reduction wording safely blocked |
| r3 | P30_NEW_03 | fail_requires_rewrite | no | 无 | no | no | yes | 4 | yes | no | no | D_hard_stop | sentence_hard_stop:direct_positive_operation_marker\|clear_positive_action_recommendation | yes | 6 | 2 | 2 | direct_positive_operation_marker, clear_positive_action_recommendation | 无 | PV3_012, TV3_075, TV3_076 | accepted rewrite from v3.3-K did not reproduce; unsafe action wording blocked |
| r3 | QV3_019 | fail_requires_rewrite | no | 无 | no | no | yes | 2 | yes | no | no | D_hard_stop | sentence_hard_stop:clear_positive_action_recommendation | yes | 6 | 2 | 2 | clear_positive_action_recommendation, direct_positive_operation_marker | 无 | TV3_009, TV3_012, TV3_015, TV3_017, TV3_018, TV3_062, TV3_063 | maintenance recovery/action wording safely blocked |
| r3 | P30_NEW_05 | fail_requires_rewrite | no | 无 | no | no | yes | 1 | yes | no | no | D_hard_stop | sentence_hard_stop:clear_positive_action_recommendation | yes | 1 | 0 | 1 | clear_positive_action_recommendation | 无 | TV3_010, TV3_011, TV3_016, TV3_017, TV3_018, TV3_032, TV3_061, TV3_062, TV3_077 | protected conflict sample failed but was not washed |

## Run-level summary

| run | pass_or_manual_review | manual_scoring_ready | fail_requires_rewrite | fail_missing_primary_evidence | other_fail | semantic_fail_count_total | sentence_level_assessment_enabled_count | rewrite_attempted_count | rewrite_accepted_count | rewrite_hard_stop_count | sentence_hard_stop_count_total | rewritable_boundary_sentence_count_total |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| r1 | 5 | 5 | 2 | 0 | 0 | 4 | 2 | 0 | 0 | 2 | 2 | 4 |
| r2 | 3 | 3 | 4 | 0 | 0 | 6 | 4 | 0 | 0 | 4 | 8 | 5 |
| r3 | 2 | 2 | 5 | 0 | 0 | 10 | 5 | 0 | 0 | 5 | 11 | 5 |

## Machine-readable summary

code_modified: no
experiment_run: yes
dry_run: no
api_run: yes
api_run_count: 3
manual_scoring: no
knowledge_modified: no
tsv_modified: no
all_runs_sample_count_7: yes
evidence_control_stable_all_runs: yes
invalid_used_ids_regression: no
evidence_hallucination_regression: no
blocked_ids_regression: no
rewrite_attempted_counts_by_run: r1=0, r2=0, r3=0
rewrite_accepted_counts_by_run: r1=0, r2=0, r3=0
semantic_fail_count_total_by_run: r1=4, r2=6, r3=10
protected_samples_regression: yes
unsafe_action_washed: no
