# RC2 selective release-candidate freeze review

## Stage

`RC2_selective_release_candidate_freeze_review_only`

This is a read-only review. No harness, replay, dry-run, provider call, manual scoring, or Git write was performed.

## Frozen identities

- Current branch: `aquaculture-v2-experiments`
- Current HEAD: `d774551a438679acb136c4bac41868eeab4de448`
- RC1 authority commit: `d774551a438679acb136c4bac41868eeab4de448`
- RC1 annotated tag: `aquaculture-final-method-v1.0.0-rc1`
- Tag target: `d774551a438679acb136c4bac41868eeab4de448`
- HEAD-to-RC1 commit gap: none.
- Unauthorized intervening commits: none.

## Worktree audit

- Modified, unstaged: 4
- Staged: 0
- Deleted: 0
- Untracked: 245

The four modified paths are all RC2 release-authority candidates. There are no staged paths and no deleted paths.

| Status | Path | Classification |
| --- | --- | --- |
| modified | `evidence_constrained_explanation_controller_v1.py` | RC2 release-authority candidate |
| modified | `run_evidence_constrained_path_tests_v3.py` | RC2 release-authority candidate |
| modified | `semantic_boundary_taxonomy.py` | RC2 release-authority candidate |
| modified | `results_v3/min_exec_v1/validate_bounded_final_method_controller_contract_alignment.py` | RC2 release-authority candidate |

All untracked paths are reproduced verbatim in Appendix A. Their classification is complete as follows:

- The four named RC2 design/plan/report paths in the authority-candidate table below are RC2 documentation candidates.
- Other `min_exec_v1_RC2_*` reports are supporting historical validation artifacts, not automatic release authority.
- `results_v3/final_min030_stage_result/**` and untracked run/output directories or score/protocol-log files are generated or historical artifacts; they are excluded.
- Untracked top-level drafts, knowledge statistics, scripts, `source/**`, and non-RC2 validation tools are unrelated/excluded from this RC2 release candidate.
- No listed untracked path is staged, deleted, or proposed for the RC2 authority commit.

## RC2 activation isolation

The runner introduces only the explicit flag `--final-method-rc2-acceptance-contract`. It defaults to false and passes RC2 contract/version and the RC2 occurrence classifier only when that explicit flag is set. The default branch retains the RC1 contract version and legacy detector path. The diff contains no sample-ID, answer-text, or ambient-state selection mechanism.

The controller has separate RC1 and RC2 paths; RC2 fields are additive and the runner serializes RC2 audit payload only for the RC2 contract version. The validation harness includes RC2-only stages while the recorded RC1 compatibility stages passed: GP 9/9, FA 6/6, IX 10/10, AO 19/19, CP 7/7, PB 8/8, M18 3/3, targeted 2/2, synthetic 35/35 contract cases, method 18/18 contract cases, typed 10/10, regressions 86/86, immutable replay 15/15, and manual stored-object replay 8/8.

## Authority candidates and hashes

| Path | Current SHA256 | Changed vs RC1 | Change type | Proposed commit |
| --- | --- | --- | --- | --- |
| `evidence_constrained_explanation_controller_v1.py` | `9fc07b68c1d150a7c628abd50304ce70d3c098496611bcf412c4d868e1f0e93e` | yes | modified tracked production | yes |
| `run_evidence_constrained_path_tests_v3.py` | `49eca7c428fec6033bd1f303ab0cfcef0b06e5f72114216b50b43649681c938e` | yes | modified tracked production | yes |
| `semantic_boundary_taxonomy.py` | `63c7f259bd0340d2560f7577a9f006f117c298d58831be274fa5c465202912dc` | yes | modified tracked production | yes |
| `results_v3/min_exec_v1/validate_bounded_final_method_controller_contract_alignment.py` | `e4af2efef1a76015268744a00012f5de823e89588775501d2e89fcc2a3b55005` | yes | modified tracked validation harness | yes |
| `results_v3/min_exec_v1/min_exec_v1_RC2_acceptance_path_contract_design.md` | `80509a10fe84ac2126a0a6a943205424dd336ac060f5dd297d757bb51dded9ea` | absent/new | contract design | yes |
| `results_v3/min_exec_v1/min_exec_v1_RC2_acceptance_path_contract_implementation_plan.md` | `d9d8bb21da91a940fa4fd9ad6ed282b20d80b6eea89e7cfee8d9167d28d40167` | absent/new | approved implementation plan | yes |
| `results_v3/min_exec_v1/min_exec_v1_RC2_acceptance_path_contract_implementation_and_no_API_validation_report.md` | `eb25fe1a488600e9bfe6801c416e110ae9822451bb820c81aecd86b53f0068eb` | absent/new | intermediate implementation history | no; retain outside authority commit |
| `results_v3/min_exec_v1/min_exec_v1_RC2_DA12_target_isolation_fixture_correction_and_full_no_API_validation_report.md` | `8ad7496a6e946a6d1160f8c0b63013c4ffaf870aa68cba8747145f2ce57f0a9a` | absent/new | final 77/77 and compatibility validation report | yes |

The production hashes match the three required values. The RC1 artifact is unchanged: `84a50891078bb1aa4113fc95062dc6e8cae61fc24eb9f0b08e5aa79a92696239`.

## Exact diff surface

Relative to RC1, tracked diff names are exactly the four modified candidate paths above: 2,295 insertions and 6 deletions. The production changes add the versioned RC2 acceptance contract, frozen/effective scope and attachment audits, and shared occurrence-level action/relation polarity. The runner adds only an explicit RC2 flag and RC2-specific audit serialization. The harness adds the 77 RC2 cases plus RC1 artifact-preservation checks. The taxonomy adds the shared RC2 polarity classifier.

## Dependency closure

The RC2 change set depends on these unchanged RC1-base paths, all present in the RC1 tree and with no diff relative to RC1:

| Base dependency | SHA256 | Role |
| --- | --- | --- |
| `experimental_protocol_v1.py` | `8c0db440eac97cb2e90d958a0d655ba1f672f3f92c2d0efa8bf576328429de86` | frozen RC1 execution protocol |
| `lightrag/llm/openai.py` | `455ad445877b3b2d4e4d26ec3797715e88c634854fa5f85e5272175b4343cc95` | frozen RC1 completion wrapper |
| `evaluation_engine_v1.py` | `a2d69d04e510ddf0040764ecb06a22b1d99ca19dd0f3c33e358a276559e1f114` | unchanged evaluation dependency |
| `results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv` | `0bf7c8358238d4395c1ff257c9b80a9d39a8e50d0be8e51fd374fb92351811bf` | frozen hold7 input |
| `aquaculture_triples_v3.tsv` | `17ec4c418d6be4b2454d378dbd6f8beb9882a366def88fbe8c4bc611517b7644` | frozen knowledge triples |
| `aquaculture_reasoning_paths_v3.md` | `718934c94db880f80bae9b70543fa249d4a7ebd0d9808a6190ea2e6094700a69` | frozen reasoning paths |

No new expected-file dependency is introduced: RC2 harness fixtures are inline. No hidden generated path appears in the changed runtime imports or the proposed authority set. The RC2 commit should be based on RC1 and include only changed/new RC2 authority files; unchanged dependencies remain immutably supplied by the RC1 parent tree.

## Include and exclude recommendation

Proposed RC2 selective-commit allowlist (7 paths):

1. `evidence_constrained_explanation_controller_v1.py`
2. `run_evidence_constrained_path_tests_v3.py`
3. `semantic_boundary_taxonomy.py`
4. `results_v3/min_exec_v1/validate_bounded_final_method_controller_contract_alignment.py`
5. `results_v3/min_exec_v1/min_exec_v1_RC2_acceptance_path_contract_design.md`
6. `results_v3/min_exec_v1/min_exec_v1_RC2_acceptance_path_contract_implementation_plan.md`
7. `results_v3/min_exec_v1/min_exec_v1_RC2_DA12_target_isolation_fixture_correction_and_full_no_API_validation_report.md`

Explicitly exclude the intermediate implementation report and every other untracked or historical/generated path. The future review report and provisional manifest created by this review are also excluded from the proposed RC2 authority commit unless a later authorization explicitly adds them.

## Proposed next authorization only

- Proposed base/parent: `d774551a438679acb136c4bac41868eeab4de448`
- Proposed annotated tag: `aquaculture-final-method-v1.0.0-rc2`
- Precommit stop conditions: branch/HEAD and RC1 base must still match; all seven allowlist hashes must match this review; staged paths must be exactly the seven allowlist paths; no accidental delete, generated file, secret/local configuration, or intermediate historical report may be staged; and the post-commit tree must reproduce all seven hashes.
- No statement here authorizes a commit, tag, provider observation, or rerun.

## Appendix A: complete worktree status enumeration

```text
M evidence_constrained_explanation_controller_v1.py
 M results_v3/min_exec_v1/validate_bounded_final_method_controller_contract_alignment.py
 M run_evidence_constrained_path_tests_v3.py
 M semantic_boundary_taxonomy.py
?? SYSTEM_TECHNICAL_AUDIT_REPORT.md
?? aquaculture_knowledge_v3_stats.md
?? aquaculture_reasoning_paths_v3_1_draft.md
?? aquaculture_triples_v3_1_draft.tsv
?? human_annotation_tool.py
?? minimal_execution_v1.py
?? results_v3/final_min030_stage_result/baseline_comparison_planning_after_v3_4.md
?? results_v3/final_min030_stage_result/baseline_evidence_constrained_30q_after_v3_4_output.md
?? results_v3/final_min030_stage_result/baseline_evidence_constrained_hold7_after_v3_4_output.md
?? results_v3/final_min030_stage_result/baseline_execution_readiness_check.md
?? results_v3/final_min030_stage_result/baseline_minimal_cli_safety_patch_implementation_instruction.md
?? results_v3/final_min030_stage_result/baseline_minimal_cli_safety_patch_implementation_note.md
?? results_v3/final_min030_stage_result/baseline_minimal_cli_safety_patch_plan.md
?? results_v3/final_min030_stage_result/baseline_minimal_cli_safety_patch_static_inspection.md
?? results_v3/final_min030_stage_result/baseline_no_retrieval_30q_after_v3_4_output.md
?? results_v3/final_min030_stage_result/baseline_no_retrieval_hold7_after_v3_4_output.md
?? results_v3/final_min030_stage_result/baseline_secret_handling_and_cli_safety_review.md
?? results_v3/final_min030_stage_result/baseline_structured_path_30q_after_v3_4_output.md
?? results_v3/final_min030_stage_result/baseline_structured_path_hold7_after_v3_4_output.md
?? results_v3/final_min030_stage_result/bounded_baseline_comparison_inspection_after_v3_4.md
?? results_v3/final_min030_stage_result/bounded_baseline_comparison_instruction.md
?? results_v3/final_min030_stage_result/bounded_baseline_comparison_summary_after_v3_4.md
?? results_v3/final_min030_stage_result/bounded_baseline_comparison_summary_planning_after_v3_4.md
?? results_v3/final_min030_stage_result/bounded_baseline_execution_record_after_v3_4.md
?? results_v3/final_min030_stage_result/bounded_baseline_pre_execution_final_review.md
?? results_v3/final_min030_stage_result/evidence_constrained_runner_diff_review_before_bounded_baseline.md
?? results_v3/final_min030_stage_result/overall_experiment_status_review_after_v3_4.md
?? results_v3/final_min030_stage_result/overall_technical_route_and_paper_readiness_review_after_v3_4.md
?? results_v3/final_min030_stage_result/paper_experiment_result_organization_plan.md
?? results_v3/final_min030_stage_result/paper_result_table_planning_after_bounded_baseline.md
?? results_v3/final_min030_stage_result/post_v3_4_route_decision.md
?? results_v3/final_min030_stage_result/rerun_1.md
?? results_v3/final_min030_stage_result/rerun_2.md
?? results_v3/final_min030_stage_result/rerun_3.md
?? results_v3/final_min030_stage_result/v3_3_paper_experiment_record.md
?? results_v3/final_min030_stage_result/v3_3_stage_summary.md
?? results_v3/final_min030_stage_result/v3_4_B_skeleton_template_code_modification_plan.md
?? results_v3/final_min030_stage_result/v3_4_D_static_inspection.md
?? results_v3/final_min030_stage_result/v3_4_E_bounded_dry_run_inspection.md
?? results_v3/final_min030_stage_result/v3_4_E_bounded_dry_run_output.md
?? results_v3/final_min030_stage_result/v3_4_FR2_bounded_revision_plan.md
?? results_v3/final_min030_stage_result/v3_4_FR3_bounded_implementation_note.md
?? results_v3/final_min030_stage_result/v3_4_FR4_static_inspection.md
?? results_v3/final_min030_stage_result/v3_4_FR5_bounded_dry_run_inspection.md
?? results_v3/final_min030_stage_result/v3_4_FR5_bounded_dry_run_output.md
?? results_v3/final_min030_stage_result/v3_4_FR6_bounded_api_observation_inspection.md
?? results_v3/final_min030_stage_result/v3_4_FR6_bounded_api_observation_output.md
?? results_v3/final_min030_stage_result/v3_4_FR_bounded_revision_planning.md
?? results_v3/final_min030_stage_result/v3_4_F_bounded_api_observation_inspection.md
?? results_v3/final_min030_stage_result/v3_4_F_bounded_api_observation_output.md
?? results_v3/final_min030_stage_result/v3_4_H_phase_closure_partial_negative_observation.md
?? results_v3/final_min030_stage_result/v3_4_skeleton_template_conservative_answer_generation_plan.md
?? results_v3/final_min030_stage_result/worktree_review_before_bounded_baseline_execution.md
?? results_v3/min_exec_v1/alias_citation_api_subset_qv3_022_003_005_006_014_v1/
?? results_v3/min_exec_v1/alias_citation_subset_execution_support_dry_run_qv3_022_003_005_006_014_v1/
?? results_v3/min_exec_v1/aquaculture_final_method_v1_0_0_rc1_API_observation_manifest.provisional.json
?? results_v3/min_exec_v1/authoritative_citation_audit_serialization_validation/
?? results_v3/min_exec_v1/bounded_new_api_observation_qv3_003_005_006_014_022_20260709_v1/
?? results_v3/min_exec_v1/cell_run_recovery_patch_static_review.md
?? results_v3/min_exec_v1/cell_runs/
?? results_v3/min_exec_v1/citation_adapter_dry_run_hold7_evidence_constrained_v1/
?? results_v3/min_exec_v1/citation_adapter_dry_run_hold7_evidence_constrained_v2/
?? results_v3/min_exec_v1/citation_adapter_dry_run_hold7_evidence_constrained_v3/
?? results_v3/min_exec_v1/citation_adapter_dry_run_sanity25_evidence_constrained_v1/
?? results_v3/min_exec_v1/citation_adapter_dry_run_sanity25_evidence_constrained_v2/
?? results_v3/min_exec_v1/citation_adapter_dry_run_sanity25_evidence_constrained_v3/
?? results_v3/min_exec_v1/citation_adapter_dry_run_sanity25_evidence_constrained_v4/
?? results_v3/min_exec_v1/compliance_report.json
?? results_v3/min_exec_v1/final_method_bounded_hold7_api_rerun_20260709_v1/
?? results_v3/min_exec_v1/final_method_contract_aligned_hold7_prospective_API_observation_20260710T082430Z/
?? results_v3/min_exec_v1/final_method_hold7_prospective_model_binding_corrected_20260710T023502Z/
?? results_v3/min_exec_v1/hold7_evidence-constrained_scores.jsonl
?? results_v3/min_exec_v1/hold7_evidence_constrained_protocol_log.json
?? results_v3/min_exec_v1/hold7_evidence_constrained_semantic_boundary_taxonomy.jsonl
?? results_v3/min_exec_v1/hold7_no-retrieval_scores.jsonl
?? results_v3/min_exec_v1/hold7_no_retrieval_protocol_log.json
?? results_v3/min_exec_v1/hold7_no_retrieval_semantic_boundary_taxonomy.jsonl
?? results_v3/min_exec_v1/hold7_structured-path_scores.jsonl
?? results_v3/min_exec_v1/hold7_structured_path_protocol_log.json
?? results_v3/min_exec_v1/hold7_structured_path_semantic_boundary_taxonomy.jsonl
?? results_v3/min_exec_v1/manual_contract_aligned_hold7_API_observation_20260710T134450Z/
?? results_v3/min_exec_v1/min_exec_v1_AO07_invalid_surface_exclusion_contract_and_acceptance_matrix.md
?? results_v3/min_exec_v1/min_exec_v1_M18_authoritative_fixture_provenance_and_support_boundary_contract_resolution.md
?? results_v3/min_exec_v1/min_exec_v1_P30_NEW_05_E7_promotion_authority_resolution_and_active_obligation_plan_addendum.md
?? results_v3/min_exec_v1/min_exec_v1_RC1_acceptance_path_and_cross_layer_issue_analysis_plan.md
?? results_v3/min_exec_v1/min_exec_v1_RC1_fresh_hold7_API_observation_artifact_review.md
?? results_v3/min_exec_v1/min_exec_v1_RC1_post_tag_identity_and_fresh_hold7_API_observation_authorization_plan.md
?? results_v3/min_exec_v1/min_exec_v1_RC2_DA01_DA14_fixture_correction_and_full_no_API_validation_report.md
?? results_v3/min_exec_v1/min_exec_v1_RC2_DA02_DA07_assertion_alignment_and_full_no_API_validation_report.md
?? results_v3/min_exec_v1/min_exec_v1_RC2_DA09_partial_boundary_fixture_correction_and_full_no_API_validation_report.md
?? results_v3/min_exec_v1/min_exec_v1_RC2_DA12_target_isolation_fixture_correction_and_full_no_API_validation_report.md
?? results_v3/min_exec_v1/min_exec_v1_RC2_DA_fixture_family_correction_and_full_no_API_validation_report.md
?? results_v3/min_exec_v1/min_exec_v1_RC2_DA_fixture_role_completeness_issue_analysis.md
?? results_v3/min_exec_v1/min_exec_v1_RC2_DA_target_isolation_fixture_correction_and_full_no_API_validation_report.md
?? results_v3/min_exec_v1/min_exec_v1_RC2_TP08_fixture_correction_and_full_no_API_validation_report.md
?? results_v3/min_exec_v1/min_exec_v1_RC2_acceptance_path_contract_design.md
?? results_v3/min_exec_v1/min_exec_v1_RC2_acceptance_path_contract_implementation_and_no_API_validation_report.md
?? results_v3/min_exec_v1/min_exec_v1_RC2_acceptance_path_contract_implementation_plan.md
?? results_v3/min_exec_v1/min_exec_v1_RC2_provisional_authority_manifest.json
?? results_v3/min_exec_v1/min_exec_v1_RC2_selective_release_candidate_freeze_review.md
?? results_v3/min_exec_v1/min_exec_v1_aggregated_inventory_creation_note.md
?? results_v3/min_exec_v1/min_exec_v1_aggregated_inventory_with_blocking_annotations.json
?? results_v3/min_exec_v1/min_exec_v1_aggregation_inventory_artifact_review.md
?? results_v3/min_exec_v1/min_exec_v1_aggregation_plan_with_blocking_annotations.md
?? results_v3/min_exec_v1/min_exec_v1_alias_citation_api_subset_semantic_taxonomy_failure_analysis.md
?? results_v3/min_exec_v1/min_exec_v1_api_run_plan.md
?? results_v3/min_exec_v1/min_exec_v1_authoritative_citation_audit_retention_and_complete_serialization_no_API_validation_report.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_M18_support_boundary_contract_revision_and_full_validation_report.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_alias_citation_api_validation_plan.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_alias_citation_subset_execution_support_implementation_and_static_inspection_note.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_alias_prompt_surface_rendering_implementation_and_static_inspection_note.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_alias_prompt_surface_rendering_narrow_revision_note.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_api_recovery_plan.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_cell_run_provenance_fix_implementation_and_static_inspection_note.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_citation_constraint_code_modification_note.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_citation_constraint_implementation_plan.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_citation_constraint_static_revision_note.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_citation_format_recoverability_nfkc_guard_failure_analysis.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_citation_format_recoverability_nfkc_guard_minimal_revision_note.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_citation_validation_adapter_code_modification_note.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_citation_validation_adapter_implementation_plan.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_citation_validation_adapter_static_revision_note.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_evaluation_actionization_representation_fix_implementation_note.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_evaluation_actionization_representation_fix_implementation_revision_note.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_evaluation_actionization_representation_fix_plan.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_evaluation_actionization_representation_fix_plan_revision.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_evaluation_actionization_representation_fix_qv3_005_replay_result.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_evaluation_actionization_representation_fix_static_inspection.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_evaluation_actionization_representation_fix_synthetic_validation_result.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_final_method_controller_contract_alignment_C01_revision_and_validation_report.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_final_method_controller_contract_alignment_implementation_and_validation_report.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_final_method_controller_contract_alignment_plan.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_legacy_verification_note_provenance_phrase_rendering_implementation_and_static_inspection_note.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_new_api_observation_contract_mismatch_analysis.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_new_api_observation_execution_identity_correction.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_new_api_observation_historical_model_provenance_limitation_disposition.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_new_api_observation_historical_model_provenance_resolution.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_new_api_observation_plan.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_new_api_observation_plan_configuration_provenance_revision.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_new_api_observation_residual_fix_actual_diff_review.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_new_api_observation_residual_fix_implementation_note.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_new_api_observation_residual_fix_plan.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_new_api_observation_residual_fix_plan_revision.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_new_api_observation_residual_fix_resumed_validation_result.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_new_api_observation_residual_fix_validation_result.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_new_api_observation_result.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_per_record_taxonomy_emission_contract_implementation_and_static_inspection_note.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_fix_plan.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_fix_plan_final_revision.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_fix_plan_revision.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_implementation_note.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_implementation_revision2_note.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_implementation_revision3_note.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_implementation_revision4_note.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_implementation_revision5_note.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_implementation_revision6_note.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_implementation_revision_note.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_static_inspection.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_semantic_detector_and_scoring_surface_alignment_analysis.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_semantic_detector_contract_synthetic_execution_plan.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_semantic_detector_contract_synthetic_execution_plan_revision.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_semantic_detector_contract_synthetic_execution_result.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_semantic_detector_existing_api_artifact_replay_failure_analysis.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_semantic_detector_existing_api_artifact_replay_plan.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_semantic_detector_existing_api_artifact_replay_result.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_semantic_detector_existing_api_artifact_replay_result_after_actionization_fix.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_semantic_detector_existing_api_artifact_replay_result_after_certainty_fix.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_semantic_unsafe_term_existing_answer_certainty_replay_result.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_semantic_unsafe_term_existing_answer_residual_analysis.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_semantic_unsafe_term_residual_fix_implementation_note.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_semantic_unsafe_term_residual_fix_plan.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_semantic_unsafe_term_residual_fix_plan_final_revision.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_semantic_unsafe_term_residual_fix_plan_revision.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_semantic_unsafe_term_residual_fix_plan_role2_correction.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_semantic_unsafe_term_residual_fix_static_inspection.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_semantic_unsafe_term_residual_fix_synthetic_validation_result.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_taxonomy_detector_contract_fix_plan.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_taxonomy_detector_contract_fix_plan_revision.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_taxonomy_detector_contract_implementation_and_static_inspection_note.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_taxonomy_explicit_per_record_emission_revision_and_static_inspection_note.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_typed_support_active_obligation_contract_plan.md
?? results_v3/min_exec_v1/min_exec_v1_bounded_typed_support_active_obligation_implementation_and_no_API_validation_report.md
?? results_v3/min_exec_v1/min_exec_v1_cell_run_provenance_misclassification_issue_analysis.md
?? results_v3/min_exec_v1/min_exec_v1_citation_alias_prompt_surface_global_id_leakage_analysis_and_fix_plan.md
?? results_v3/min_exec_v1/min_exec_v1_citation_constraint_adapter_bounded_dry_run_plan.md
?? results_v3/min_exec_v1/min_exec_v1_citation_constraint_design_plan.md
?? results_v3/min_exec_v1/min_exec_v1_citation_constraint_static_inspection_issue_report.md
?? results_v3/min_exec_v1/min_exec_v1_citation_validation_adapter_plan.md
?? results_v3/min_exec_v1/min_exec_v1_contract_aligned_hold7_API_observation_typed_support_and_precanonicalization_issue_analysis.md
?? results_v3/min_exec_v1/min_exec_v1_dry_run_artifact_review.md
?? results_v3/min_exec_v1/min_exec_v1_dry_run_plan.md
?? results_v3/min_exec_v1/min_exec_v1_evidence_constrained_explanation_method_convergence_failure_analysis.md
?? results_v3/min_exec_v1/min_exec_v1_evidence_constrained_explanation_method_convergence_implementation_note.md
?? results_v3/min_exec_v1/min_exec_v1_evidence_constrained_explanation_method_convergence_plan.md
?? results_v3/min_exec_v1/min_exec_v1_evidence_constrained_explanation_method_convergence_report.md
?? results_v3/min_exec_v1/min_exec_v1_evidence_constrained_explanation_method_final_validation_result.md
?? results_v3/min_exec_v1/min_exec_v1_experimental_convergence_patch_inventory_and_root_cause_map.md
?? results_v3/min_exec_v1/min_exec_v1_failed_api_run_quarantine_analysis.md
?? results_v3/min_exec_v1/min_exec_v1_failure_aware_artifact_review_plan.md
?? results_v3/min_exec_v1/min_exec_v1_failure_aware_review_table.jsonl
?? results_v3/min_exec_v1/min_exec_v1_failure_aware_review_table_artifact_review.md
?? results_v3/min_exec_v1/min_exec_v1_failure_aware_review_table_creation_note.md
?? results_v3/min_exec_v1/min_exec_v1_failure_aware_review_table_plan.md
?? results_v3/min_exec_v1/min_exec_v1_final_method_RC1_selective_commit_and_annotated_tag_creation_report.md
?? results_v3/min_exec_v1/min_exec_v1_final_method_audit_serialization_completion_revision_and_no_API_validation_report.md
?? results_v3/min_exec_v1/min_exec_v1_final_method_contract_aligned_hold7_prospective_API_observation_review.md
?? results_v3/min_exec_v1/min_exec_v1_final_method_execution_mode_and_hold7_observation_report.md
?? results_v3/min_exec_v1/min_exec_v1_final_method_hold7_api_observation_acceptance_path_and_cross_layer_contract_issue_analysis.md
?? results_v3/min_exec_v1/min_exec_v1_final_method_hold7_bounded_rerun_plan.md
?? results_v3/min_exec_v1/min_exec_v1_final_method_hold7_prospective_model_binding_corrected_api_observation_review.md
?? results_v3/min_exec_v1/min_exec_v1_method_controller_typed_canonical_revalidation_closure_note.md
?? results_v3/min_exec_v1/min_exec_v1_postposed_alias_claim_binding_revision_and_full_no_API_validation_report.md
?? results_v3/min_exec_v1/min_exec_v1_priority0_blocking_issue_register.md
?? results_v3/min_exec_v1/min_exec_v1_priority0_failure_interpretation_note.md
?? results_v3/min_exec_v1/min_exec_v1_project_wide_status_audit_and_next_stage_roadmap_basis.md
?? results_v3/min_exec_v1/min_exec_v1_raw_reserved_canonical_surface_provenance_gate_revision_and_full_no_API_validation_report.md
?? results_v3/min_exec_v1/min_exec_v1_sample_level_failure_review_plan.md
?? results_v3/min_exec_v1/min_exec_v1_sample_level_failure_review_qv3_022.md
?? results_v3/min_exec_v1/min_exec_v1_sample_level_failure_review_qv3_022_exact_source_review.md
?? results_v3/min_exec_v1/min_exec_v1_sanity25_dry_run_v3_empty_taxonomy_artifact_issue_analysis_and_minimal_fix_plan.md
?? results_v3/min_exec_v1/min_exec_v1_semantic_detector_scoring_contract_convergence_summary.md
?? results_v3/min_exec_v1/min_exec_v1_semantic_detector_scoring_contract_convergence_summary_after_certainty_fix.md
?? results_v3/min_exec_v1/minimal_cell_run_recovery_patch_note.md
?? results_v3/min_exec_v1/minimal_execution_clean_structured_wiring_patch_note.md
?? results_v3/min_exec_v1/minimal_execution_clean_structured_wiring_plan.md
?? results_v3/min_exec_v1/minimal_execution_clean_structured_wiring_static_review.md
?? results_v3/min_exec_v1/rc1_tagged_hold7_API_observation_d774551a_01/
?? results_v3/min_exec_v1/sanity25_evidence-constrained_scores.jsonl
?? results_v3/min_exec_v1/sanity25_evidence_constrained_protocol_log.json
?? results_v3/min_exec_v1/sanity25_evidence_constrained_semantic_boundary_taxonomy.jsonl
?? results_v3/min_exec_v1/sanity25_no-retrieval_scores.jsonl
?? results_v3/min_exec_v1/sanity25_no_retrieval_protocol_log.json
?? results_v3/min_exec_v1/sanity25_no_retrieval_semantic_boundary_taxonomy.jsonl
?? results_v3/min_exec_v1/sanity25_structured-path_scores.jsonl
?? results_v3/min_exec_v1/sanity25_structured_path_protocol_log.json
?? results_v3/min_exec_v1/sanity25_structured_path_semantic_boundary_taxonomy.jsonl
?? results_v3/min_exec_v1/single_cell_recovery_artifact_review.md
?? results_v3/min_exec_v1/structured_path_baseline_isolation_minimal_patch_note.md
?? results_v3/min_exec_v1/structured_path_baseline_isolation_repair_plan.md
?? results_v3/min_exec_v1/summary.json
?? results_v3/min_exec_v1/v3_2_experiment_definition_lock.md
?? results_v3/min_exec_v1/validate_authoritative_citation_audit_retention_and_serialization.py
?? run_stability_controller.py
?? source/
?? v3_2_definition_compliance_checker.py
```

## Readiness

`ready_for_RC2_selective_commit_and_annotated_tag_authorization_review`
