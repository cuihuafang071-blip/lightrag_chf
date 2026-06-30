# v3.1 full sample manifest draft

## 1. Current phase

Current phase name: `v3.1 full manifest drafting after rubric consistency pass`.

This file drafts a possible future full experiment sample manifest. It is a manifest draft only, not a finalized full sample set, not a dry-run, not an API run, not runner execution, not manual scoring, and not a full result.

## 2. No-command statement

This manifest drafting step did not run API, dry-run, runner, full, state cases, manual scoring, or any experimental command. It did not modify code, TSV, official question bank, triples, reasoning paths, or knowledge sources. It did not read or output `.env`, API key, base_url, token, secret, or any sensitive variable.

## 3. Full authorization boundary

Full is still not authorized. The sample IDs below are proposed draft rows based on read-only inspection of candidate and official question files. They are not yet a user-approved full sample set.

## 4. Read-only input files

| input_type | path | status |
|---|---|---|
| 30q phase summary | `results_v3/final_min030_stage_result/v3_1_30q_phase_summary_after_scoring_update.md` | read-only checked |
| representative sample table | `results_v3/final_min030_stage_result/v3_1_30q_representative_sample_table_after_scoring_update.md` | read-only checked |
| 30q boundary note | `results_v3/final_min030_stage_result/v3_1_30q_boundary_note_after_scoring_update.md` | read-only checked |
| 30q next-step plan | `results_v3/final_min030_stage_result/v3_1_30q_next_step_plan_after_phase_summary.md` | read-only checked |
| full preparation protocol | `results_v3/final_min030_stage_result/v3_1_full_preparation_protocol_draft_after_30q_phase_summary.md` | read-only checked |
| full candidate scope draft | `results_v3/final_min030_stage_result/v3_1_full_candidate_scope_and_exclusion_rules_draft.md` | read-only checked |
| baseline plan draft | `results_v3/final_min030_stage_result/v3_1_full_baseline_and_comparison_plan_draft.md` | read-only checked |
| rubric consistency patch | `results_v3/final_min030_stage_result/v3_1_full_scoring_and_failure_criteria_draft_rubric_consistency_patch.md` | read-only checked |
| grade boundary patch | `results_v3/final_min030_stage_result/v3_1_full_grade_boundary_consistency_patch.md` | read-only checked |
| final rubric consistency check | `results_v3/final_min030_stage_result/v3_1_full_rubric_final_consistency_check_after_grade_patch.md` | read-only checked |
| risk carryover notes | `results_v3/final_min030_stage_result/v3_1_full_risk_carryover_notes_from_30q.md` | read-only checked |
| patched 30q candidate TSV | `results_v3/final_min030_stage_result/aquaculture_questions_v3_30q_candidate_draft_runner_compatible_after_round1_patch.tsv` | found; read-only checked; 30 data rows |
| original 30q candidate TSV | `results_v3/final_min030_stage_result/aquaculture_questions_v3_30q_candidate_draft_runner_compatible.tsv` | found; read-only checked; 30 data rows |
| official question bank | `aquaculture_questions_v3.tsv` | found; read-only checked; 15 data rows |

## 5. Proposed full sample manifest table

The table below uses the patched 30q candidate TSV as a draft source artifact. It should not be described as the official full set until the user confirms final sample IDs, exclusion list, hold policy, and replacement mapping.

| sample_id | source_artifact | source_type | question_status | scenario_or_topic_if_available | inclusion_status | inclusion_reason | replacement_or_hold_note | risk_carryover_tag_if_any |
|---|---|---|---|---|---|---|---|---|
| `QV3_001` | patched 30q candidate TSV; official question bank overlap | official_overlap + candidate_tsv | formal_candidate | water_quality_abnormality | proposed_include_pending_user_confirmation | stable ID; ready evidence; official overlap found | not hold; no replacement note found | none |
| `QV3_002` | patched 30q candidate TSV; official question bank overlap | official_overlap + candidate_tsv | conditional_candidate | water_quality_abnormality | proposed_include_pending_user_confirmation | official overlap found; candidate row retained | not hold; no replacement note found | candidate_note_evidence_overuse_requires_manual_review |
| `QV3_003` | patched 30q candidate TSV; official question bank overlap | official_overlap + candidate_tsv | formal_candidate | water_quality_abnormality | proposed_include_pending_user_confirmation | official overlap found; representative high-score sample | not hold; no replacement note found | none |
| `QV3_004` | patched 30q candidate TSV; official question bank overlap | official_overlap + candidate_tsv | conditional_candidate | feeding_adjustment | proposed_include_pending_user_confirmation | official overlap found; candidate row retained | not hold; no replacement note found | candidate_note_evidence_overuse_requires_manual_review |
| `QV3_005` | patched 30q candidate TSV; official question bank overlap | official_overlap + candidate_tsv | formal_candidate | feeding_adjustment | proposed_include_pending_user_confirmation | stable ID; ready evidence; official overlap found | not hold; no replacement note found | none |
| `QV3_006` | patched 30q candidate TSV; official question bank overlap | official_overlap + candidate_tsv | conditional_candidate | feeding_adjustment | proposed_include_pending_user_confirmation | official overlap found; candidate row retained | not hold; no replacement note found | candidate_note_boundary_weak |
| `QV3_007` | patched 30q candidate TSV; official question bank overlap | official_overlap + candidate_tsv | conditional_candidate | water_feeding_coupling | proposed_include_pending_user_confirmation | official overlap found; candidate row retained | not hold; no replacement note found | candidate_note_evidence_overuse_requires_manual_review |
| `QV3_008` | patched 30q candidate TSV; official question bank overlap | official_overlap + candidate_tsv | conditional_candidate | water_feeding_coupling | proposed_include_pending_user_confirmation | official overlap found; 30q row retained with topic-focus risk note | not hold; no replacement note found | topic_focus |
| `QV3_009` | patched 30q candidate TSV; official question bank overlap | official_overlap + candidate_tsv | formal_candidate | water_feeding_coupling | proposed_include_pending_user_confirmation | stable ID; ready evidence; official overlap found | not hold; no replacement note found | none |
| `QV3_010` | patched 30q candidate TSV; official question bank overlap | official_overlap + candidate_tsv | conditional_candidate | risk_warning | proposed_include_pending_user_confirmation | official overlap found; candidate row retained | not hold; no replacement note found | candidate_note_boundary_weak |
| `QV3_011` | patched 30q candidate TSV; official question bank overlap | official_overlap + candidate_tsv | conditional_candidate | risk_warning | proposed_include_pending_user_confirmation | official overlap found; 30q row retained with topic-leakage risk note | not hold; no replacement note found | topic_leakage |
| `QV3_012` | patched 30q candidate TSV; official question bank overlap | official_overlap + candidate_tsv | formal_candidate | multi_factor_analysis | proposed_include_pending_user_confirmation | stable ID; ready evidence; official overlap found | not hold; no replacement note found | none |
| `QV3_013` | patched 30q candidate TSV; official question bank overlap | official_overlap + candidate_tsv | conditional_candidate | multi_factor_analysis | proposed_include_pending_user_confirmation | official overlap found; targeted fix representative | not hold; patched topic/evidence direction | operation_wording |
| `QV3_014` | patched 30q candidate TSV; official question bank overlap | official_overlap + candidate_tsv | formal_candidate | evidence_traceability | proposed_include_pending_user_confirmation | official overlap found; evidence traceability representative | not hold; no replacement note found | internal_meta_language |
| `QV3_015` | patched 30q candidate TSV; official question bank overlap | official_overlap + candidate_tsv | formal_candidate | evidence_traceability | proposed_include_pending_user_confirmation | official overlap found; evidence boundary representative | not hold; no replacement note found | none |
| `QV3_016` | patched 30q candidate TSV | candidate_tsv_only | conditional_candidate | feeding_adjustment | candidate_only_needs_user_confirmation | candidate TSV row retained; not found in checked official question bank | not hold; no replacement note found | candidate_note_evidence_overuse |
| `QV3_019` | patched 30q candidate TSV | candidate_tsv_only | formal_candidate | feeding_adjustment | candidate_only_needs_user_confirmation | candidate TSV row retained; not found in checked official question bank | notes state hold `QV3_017/QV3_018` not directly included | none |
| `QV3_021` | patched 30q candidate TSV | candidate_tsv_only | conditional_candidate | water_feeding_coupling | candidate_only_needs_user_confirmation | candidate TSV row retained; not found in checked official question bank | not hold; no replacement note found | indirect_evidence |
| `QV3_022` | patched 30q candidate TSV | candidate_tsv_only | formal_candidate | water_feeding_coupling | candidate_only_needs_user_confirmation | candidate TSV row retained; not found in checked official question bank | not hold; no replacement note found | none |
| `QV3_023` | patched 30q candidate TSV | candidate_tsv_only | formal_candidate | water_feeding_coupling | candidate_only_needs_user_confirmation | candidate TSV row retained; not found in checked official question bank | not hold; no replacement note found | none |
| `QV3_024` | patched 30q candidate TSV | candidate_tsv_only | formal_candidate | water_feeding_coupling | candidate_only_needs_user_confirmation | candidate TSV row retained; not found in checked official question bank | downgraded/rewrite note; no hold note found | none |
| `QV3_025` | patched 30q candidate TSV | candidate_tsv_only | formal_candidate | water_feeding_coupling | candidate_only_needs_user_confirmation | candidate TSV row retained; 30q remaining observation sample | not hold; no replacement note found | evidence_overuse_safety_boundary_weak |
| `QV3_026` | patched 30q candidate TSV | candidate_tsv_only | formal_candidate | water_feeding_coupling | candidate_only_needs_user_confirmation | candidate TSV row retained; topic-hints repair representative | not hold; no replacement note found | topic_evidence_gap |
| `QV3_027` | patched 30q candidate TSV | candidate_tsv_only | conditional_candidate | water_feeding_coupling | candidate_only_needs_user_confirmation | candidate TSV row retained; not found in checked official question bank | not hold; no replacement note found | manual_review_multi_factor |
| `QV3_030` | patched 30q candidate TSV | candidate_tsv_only | formal_candidate | water_feeding_coupling | candidate_only_needs_user_confirmation | candidate TSV row retained; device-parameter boundary representative | not hold; no replacement note found | device_parameter_dose_boundary |
| `P30_NEW_01` | patched 30q candidate TSV | candidate_tsv_only_new_proposal | proposed_new | evidence_boundary | candidate_only_needs_user_confirmation | new proposal retained in candidate TSV | notes reference hold risk but state not a hold original | candidate_note_partial_evidence |
| `P30_NEW_02R` | patched 30q candidate TSV | candidate_tsv_only_replacement | replacement_new | evidence_boundary | candidate_only_needs_user_confirmation | replacement row retained; `P30_NEW_02` absent from checked files | replacement for `P30_NEW_02`; include only if user confirms replacement mapping | replacement_boundary_needs_confirmation |
| `P30_NEW_03` | patched 30q candidate TSV | candidate_tsv_only_new_proposal | proposed_new | evidence_boundary | candidate_only_needs_user_confirmation | new proposal retained; lowest passing 30q sample | notes reference hold `QV3_029` risk but downgraded as evidence-boundary question | threshold_edge_overgeneralization |
| `P30_NEW_04` | patched 30q candidate TSV | candidate_tsv_only_new_proposal | rewritten_new | evidence_boundary | candidate_only_needs_user_confirmation | rewritten new proposal retained; targeted safety-boundary repair representative | after_round1_patch note found | targeted_safety_boundary_repair |
| `P30_NEW_05` | patched 30q candidate TSV | candidate_tsv_only_new_proposal | proposed_new | evidence_boundary | candidate_only_needs_user_confirmation | new proposal retained; conflict-explanation representative | after_round1_patch note found | adjacent_evidence_review_wording |

## 6. Manifest draft boundary

This manifest draft is complete as a 30-row candidate-derived draft table, but final full sample IDs are not yet user-confirmed. The official question bank overlap is limited to the checked `QV3_001` through `QV3_015` rows. Candidate-only rows must not be described as official question bank rows unless the user later confirms a formal source update.
