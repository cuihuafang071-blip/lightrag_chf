# Stage2F project directory organization plan v1

## Scope and immutable snapshot basis

- Scan root: results_v3
- Snapshot files scanned before report creation: 1287
- Snapshot directories scanned, including results_v3 and excluding the subsequently created governance directory: 70
- PDF files found under results_v3: 0; no PDF content was read or academically reviewed.
- The inventory excludes its own three reports to avoid recursive self-hash records.
- Authority was determined from declared stage state, version succession, closure/freeze reviews, and raw hashes; final in a filename alone was not authority.
- No conflicting current-authority candidates were found. Exact duplicates are retained and are not authority conflicts.

## Current directory tree summary

~~~text
results_v3/                                      79 root-level pre-existing files
├── final_min030_stage_result/                 563 files
├── final_min030_stage_result_backup_20260623_101825/  7 files
├── min_exec_v1/                               561 files
├── stage2e_coverage_audit_inputs/              49 files
│   ├── 00_raw_chat_exports/
│   └── 01_materialized_inputs/
├── stage2f_formal_admission_design/            15 files
├── stage2f_pre_admission_audit/                 12 files
├── stage2f_atomicity_decomposition_assessment/   1 file
└── stage2f_file_governance/                      3 newly generated reports
~~~

## Stage and classification counts

| Bucket | Files | Interpretation |
|---|---:|---|
| STAGE2E | 33 | Historical inputs, materialized artifacts, and current authority |
| STAGE2F_A | 21 | Architecture history, v2.1 authority, decisions, instructions, reviews |
| STAGE2F_B | 18 | Audit history, v2 authority, decisions, instructions, reviews |
| STAGE2F_C | 3 | Current decision, instruction, status pointer; no outputs |
| OTHER_PROJECT_PHASE | 1192 | Outside this Stage2E-F chain; kept in place |
| UNRESOLVED | 20 | Opaque .DS_Store metadata; fail-closed |
| Total | 1287 | Pre-report snapshot |

Classification totals:

- CODEX_INSTRUCTION_HISTORY: 8
- GENERAL_PROJECT_GOVERNANCE: 1193
- GPT_REVIEW_HISTORY: 2
- STAGE2E_FINAL_AUTHORITY: 4
- STAGE2E_HISTORICAL_INPUT: 4
- STAGE2E_MATERIALIZED_ARTIFACT: 23
- STAGE2F_A_ARCHITECTURE_HISTORY: 10
- STAGE2F_A_AUTHORITATIVE_V2_1: 6
- STAGE2F_B_AUDIT_HISTORY: 8
- STAGE2F_B_AUTHORITATIVE_V2: 6
- STAGE2F_B_FINAL_GPT_REVIEW: 1
- STAGE2F_C_CODEX_INSTRUCTION: 1
- STAGE2F_C_TASK_DECISION: 1
- UNRESOLVED_NO_MOVE: 20

Git-state totals:

- TRACKED_CLEAN: 609
- UNTRACKED: 617
- UNTRACKED_IGNORED: 61

## Current authoritative files

- STAGE2E | GPT_INDEPENDENT_FINAL_CLOSURE_REVIEW | results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/stage2e_gpt_independent_final_closure_review_and_authoritative_state_v1.md | proposed: KEEP_IN_PLACE_NO_MOVE -> results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/stage2e_gpt_independent_final_closure_review_and_authoritative_state_v1.md
- STAGE2E | FINAL_REVERSE_MAP | results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/stage2e_verification_object_reverse_map_final_v1.tsv | proposed: KEEP_IN_PLACE_NO_MOVE -> results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/stage2e_verification_object_reverse_map_final_v1.tsv
- STAGE2E | FINAL_46_OBJECT_LEDGER | results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/stage2e_verification_objects_final_46_post_b4_f1_v1.tsv | proposed: KEEP_IN_PLACE_NO_MOVE -> results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/stage2e_verification_objects_final_46_post_b4_f1_v1.tsv
- STAGE2E | FINAL_87_ROW_COVERAGE_LEDGER | results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/stage2e_working_candidate_coverage_ledger_final_v1.tsv | proposed: KEEP_IN_PLACE_NO_MOVE -> results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/stage2e_working_candidate_coverage_ledger_final_v1.tsv
- STAGE2F_C | CURRENT_CODEX_INSTRUCTION | results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/stage2f_atomicity_decomposition_assessment_codex_instruction_v1.md | proposed: COPY_LATER_AND_KEEP_ORIGINAL_PENDING_REVIEW -> results_v3/stage2f_atomicity_decomposition_assessment/stage2f_atomicity_decomposition_assessment_codex_instruction_v1.md
- STAGE2F_C | CURRENT_STAGE_EXECUTION_DECISION | results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/stage2f_atomicity_decomposition_assessment_execution_decision_v1.md | proposed: COPY_LATER_AND_KEEP_ORIGINAL_PENDING_REVIEW -> results_v3/stage2f_atomicity_decomposition_assessment/stage2f_atomicity_decomposition_assessment_execution_decision_v1.md
- STAGE2F_A | GPT_INDEPENDENT_FINAL_FREEZE_REVIEW | results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/stage2f_gpt_independent_architecture_v2_1_final_freeze_review_v1.md | proposed: COPY_LATER_AND_KEEP_ORIGINAL_PENDING_REVIEW -> results_v3/stage2f_formal_admission_design/stage2f_gpt_independent_architecture_v2_1_final_freeze_review_v1.md
- STAGE2F_B | GPT_INDEPENDENT_FINAL_RECONCILIATION | results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/stage2f_gpt_independent_pre_admission_audit_final_reconciliation_v1.md | proposed: COPY_LATER_AND_KEEP_ORIGINAL_PENDING_REVIEW -> results_v3/stage2f_pre_admission_audit/stage2f_gpt_independent_pre_admission_audit_final_reconciliation_v1.md
- STAGE2F_C | CURRENT_STATUS_POINTER | results_v3/stage2f_atomicity_decomposition_assessment/README_stage2f_c_current_status.md | proposed: KEEP_IN_PLACE_NO_MOVE -> results_v3/stage2f_atomicity_decomposition_assessment/README_stage2f_c_current_status.md
- STAGE2F_A | CROSS_DOCUMENT_CONSISTENCY_MATRIX | results_v3/stage2f_formal_admission_design/stage2f_architecture_v2_1_cross_document_consistency_matrix.md | proposed: KEEP_IN_PLACE_NO_MOVE -> results_v3/stage2f_formal_admission_design/stage2f_architecture_v2_1_cross_document_consistency_matrix.md
- STAGE2F_A | CANONICAL_SCHEMA | results_v3/stage2f_formal_admission_design/stage2f_canonical_source_claim_evidence_schema_v2_1.md | proposed: KEEP_IN_PLACE_NO_MOVE -> results_v3/stage2f_formal_admission_design/stage2f_canonical_source_claim_evidence_schema_v2_1.md
- STAGE2F_A | FORMAL_ADMISSION_PROTOCOL | results_v3/stage2f_formal_admission_design/stage2f_formal_evidence_admission_protocol_v2_1.md | proposed: KEEP_IN_PLACE_NO_MOVE -> results_v3/stage2f_formal_admission_design/stage2f_formal_evidence_admission_protocol_v2_1.md
- STAGE2F_A | IDENTITY_PROVENANCE_CONTRACT | results_v3/stage2f_formal_admission_design/stage2f_formal_identity_and_provenance_contract_v2_1.md | proposed: KEEP_IN_PLACE_NO_MOVE -> results_v3/stage2f_formal_admission_design/stage2f_formal_identity_and_provenance_contract_v2_1.md
- STAGE2F_A | PRE_ADMISSION_AUDIT_SPEC | results_v3/stage2f_formal_admission_design/stage2f_pre_admission_readiness_audit_spec_v2_1.md | proposed: KEEP_IN_PLACE_NO_MOVE -> results_v3/stage2f_formal_admission_design/stage2f_pre_admission_readiness_audit_spec_v2_1.md
- STAGE2F_B | BLOCKER_REGISTER | results_v3/stage2f_pre_admission_audit/stage2f_pre_admission_blocker_register_v2.tsv | proposed: KEEP_IN_PLACE_NO_MOVE -> results_v3/stage2f_pre_admission_audit/stage2f_pre_admission_blocker_register_v2.tsv
- STAGE2F_B | LOCATOR_CANDIDATES | results_v3/stage2f_pre_admission_audit/stage2f_pre_admission_locator_candidates_v2.tsv | proposed: KEEP_IN_PLACE_NO_MOVE -> results_v3/stage2f_pre_admission_audit/stage2f_pre_admission_locator_candidates_v2.tsv
- STAGE2F_B | BOUNDED_CORRECTION_SUMMARY | results_v3/stage2f_pre_admission_audit/stage2f_pre_admission_readiness_audit_bounded_correction_summary_v1.md | proposed: KEEP_IN_PLACE_NO_MOVE -> results_v3/stage2f_pre_admission_audit/stage2f_pre_admission_readiness_audit_bounded_correction_summary_v1.md
- STAGE2F_B | READINESS_LEDGER | results_v3/stage2f_pre_admission_audit/stage2f_pre_admission_readiness_ledger_v2.tsv | proposed: KEEP_IN_PLACE_NO_MOVE -> results_v3/stage2f_pre_admission_audit/stage2f_pre_admission_readiness_ledger_v2.tsv
- STAGE2F_B | PRE_ADMISSION_REVERSE_MAP | results_v3/stage2f_pre_admission_audit/stage2f_pre_admission_reverse_map_v2.tsv | proposed: KEEP_IN_PLACE_NO_MOVE -> results_v3/stage2f_pre_admission_audit/stage2f_pre_admission_reverse_map_v2.tsv
- STAGE2F_B | SOURCE_CANDIDATES | results_v3/stage2f_pre_admission_audit/stage2f_pre_admission_source_identity_candidates_v2.tsv | proposed: KEEP_IN_PLACE_NO_MOVE -> results_v3/stage2f_pre_admission_audit/stage2f_pre_admission_source_identity_candidates_v2.tsv

Authoritative/control file count: 20. This includes three current Stage2F-C control artifacts; it does not imply that assessment outputs exist.

## Version-chain conclusions

- Stage2E: 33-object/45-object and v1/post_batch3 artifacts are history; the 46-object ledger, final 87-row coverage ledger, final reverse map, and GPT closure review are authority.
- Stage2F-A: v1/v2 are history; five v2.1 architecture documents plus GPT final freeze review establish CLOSED_AND_FROZEN and authoritative v2.1.
- Stage2F-B: v1 is history; v2 package, bounded correction summary, and GPT final reconciliation establish CLOSED with 40 audited, 27 READY_FOR_ADMISSION, 13 BLOCKED_ATOMICITY, 0 other blockers.
- Stage2F-C: decision, Codex instruction, and README are current controls. No assessment output exists.
- v1/v2 source candidates are byte-identical; v1/v2 locator candidates are byte-identical. This is not conflict; v2 is authoritative because final reconciliation names package V2.

## Exact-content duplicate groups

### DG001 — SHA-256 29aa636280796eb1c9e8f902ac2a8e4f6fc300649792a3e848247dc7f400ffd1 — 3 files

- results_v3/min_exec_v1/citation_adapter_dry_run_hold7_evidence_constrained_v1/hold7_evidence_constrained_semantic_boundary_taxonomy.jsonl
- results_v3/min_exec_v1/citation_adapter_dry_run_hold7_evidence_constrained_v2/hold7_evidence_constrained_semantic_boundary_taxonomy.jsonl
- results_v3/min_exec_v1/citation_adapter_dry_run_hold7_evidence_constrained_v3/hold7_evidence_constrained_semantic_boundary_taxonomy.jsonl

### DG002 — SHA-256 2fed087f950c787648ed6be064550f3a79efee985a82f0ee3cbc4b938147b94b — 3 files

- results_v3/final_min030_stage_result/retry_id_check/question_evidence_constrained_results_v3_limit5_topic_rerank_min030_retry_ids.md
- results_v3/final_min030_stage_result_backup_20260623_101825/retry_id_check/question_evidence_constrained_results_v3_limit5_topic_rerank_min030_retry_ids.md
- results_v3/question_evidence_constrained_results_v3_limit5_topic_rerank_min030_retry_ids.md

### DG003 — SHA-256 4fce08ec48055b173dbfa81d48f8ff11042f80dbff087c10259c1c8fd3ca3165 — 3 files

- results_v3/final_min030_stage_result/retry_id_check/question_evidence_constrained_results_v3_dryrun_limit5_topic_rerank_min030_retry_ids.md
- results_v3/final_min030_stage_result_backup_20260623_101825/retry_id_check/question_evidence_constrained_results_v3_dryrun_limit5_topic_rerank_min030_retry_ids.md
- results_v3/question_evidence_constrained_results_v3_dryrun_limit5_topic_rerank_min030_retry_ids.md

### DG004 — SHA-256 7551204fb3ff6bfc60b0f74f92c42896d7f6932bdbf66cc56edc185ba273f13d — 3 files

- results_v3/min_exec_v1/citation_adapter_dry_run_hold7_evidence_constrained_v1/hold7_evidence-constrained_scores.jsonl
- results_v3/min_exec_v1/citation_adapter_dry_run_hold7_evidence_constrained_v2/hold7_evidence-constrained_scores.jsonl
- results_v3/min_exec_v1/citation_adapter_dry_run_hold7_evidence_constrained_v3/hold7_evidence-constrained_scores.jsonl

### DG005 — SHA-256 c51e5dc2ef392e4422cbe923e12475e21d9bbe1d87ae9136d485c6f15b7cae7b — 3 files

- results_v3/min_exec_v1/prospective_RC3_hook_instrumented_v1_no_API_validation_20260716_prospective_rc3_hook_instrumented_v1_no_api_01/ledger_terminal_failure_failed.json
- results_v3/min_exec_v1/prospective_RC3_hook_instrumented_v1_no_API_validation_20260716_prospective_rc3_hook_instrumented_v1_no_api_01/ledger_terminal_failure_returned.json
- results_v3/min_exec_v1/prospective_RC3_hook_instrumented_v1_no_API_validation_20260716_prospective_rc3_hook_instrumented_v1_no_api_01/ledger_terminal_failure_unknown.json

### DG006 — SHA-256 0ebb30091bca418366f9561e906b7e4d3ef51cd4767c8cbe1e3df6f354346415 — 2 files

- results_v3/min_exec_v1/C2B_pre_execution_capability_preflight_v1/P0_corrected_v1_tools_unresolved/fixture_inventory.tsv
- results_v3/min_exec_v1/C2B_pre_execution_capability_preflight_v1/P0_corrected_v2_tools_unresolved/fixture_inventory.tsv

### DG007 — SHA-256 15f5f1e812550790d3f0150d3c64ad82cac8024a48dd0d48bf22a38614902517 — 2 files

- results_v3/min_exec_v1/C2B_pre_execution_capability_preflight_v1/P0_corrected_v1_tools_unresolved/fixtures/synthetic_fixture_catalog.json
- results_v3/min_exec_v1/C2B_pre_execution_capability_preflight_v1/P0_corrected_v2_tools_unresolved/fixtures/synthetic_fixture_catalog.json

### DG008 — SHA-256 19cfaa1800141f6ed0901081e47b10d8c2094720b583ff455c9c4da5be987192 — 2 files

- results_v3/final_min030_stage_result/retry_id_check/README_retry_ids.md
- results_v3/final_min030_stage_result_backup_20260623_101825/retry_id_check/README_retry_ids.md

### DG009 — SHA-256 1b1541e365cd7aba66b7dff06aca65eb3f87a9c0524a08fc5a13b5eddc78e525 — 2 files

- results_v3/min_exec_v1/C2B_pre_execution_capability_preflight_v1/P0_corrected_v1_tools_unresolved/expected_results.tsv
- results_v3/min_exec_v1/C2B_pre_execution_capability_preflight_v1/P0_corrected_v2_tools_unresolved/expected_results.tsv

### DG010 — SHA-256 310fa8ebfcd3708fd923a7ec226fe57ca9845b4be25b2363fdbba01f72a401c8 — 2 files

- results_v3/min_exec_v1/min_exec_v1_project_latest_authoritative_state_reconciliation_and_next_stage_gate_decision_v1.md
- results_v3/min_exec_v1/review_packages/LightRAG_core_research_review_package_v1/results_v3/min_exec_v1/min_exec_v1_project_latest_authoritative_state_reconciliation_and_next_stage_gate_decision_v1.md

### DG011 — SHA-256 33a4579b6004ae423b4dd7e6e6b7dad0db6c25b3a8797b7140ad7d1d3b141429 — 2 files

- results_v3/min_exec_v1/min_exec_v1_publication_upgrade_project_readonly_inventory_and_asset_map_v1.md
- results_v3/min_exec_v1/review_packages/LightRAG_core_research_review_package_v1/results_v3/min_exec_v1/min_exec_v1_publication_upgrade_project_readonly_inventory_and_asset_map_v1.md

### DG012 — SHA-256 39d7dd0d985dceba0f7d984e19e40ac87598fc7a2dda84915e1d65dcb0f8751c — 2 files

- results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/stage2f_architecture_bounded_correction_codex_instruction_v1.md
- results_v3/stage2f_formal_admission_design/stage2f_architecture_bounded_correction_codex_instruction_v1.md

### DG013 — SHA-256 3ab10d9b1548cd554b1779bb4439df264be4f3555d14169cd6c488b45f3c2814 — 2 files

- results_v3/min_exec_v1/C2B_pre_execution_capability_preflight_v1/P0_corrected_v1_tools_unresolved/code/html_extractor_wrapper.py
- results_v3/min_exec_v1/C2B_pre_execution_capability_preflight_v1/P0_corrected_v2_tools_unresolved/code/html_extractor_wrapper.py

### DG014 — SHA-256 3d7ed44c5d067bbfd24ff13d022aa9660fb43f5230b71c838b326b3f056469a5 — 2 files

- results_v3/min_exec_v1/C2B_pre_execution_capability_preflight_v1/P0_corrected_v1_tools_unresolved/code/loopback_http_fixture_server.py
- results_v3/min_exec_v1/C2B_pre_execution_capability_preflight_v1/P0_corrected_v2_tools_unresolved/code/loopback_http_fixture_server.py

### DG015 — SHA-256 427915c19e94161a8b9b29fe842cd61764bfea58980054c22468d9ccdf34242c — 2 files

- results_v3/min_exec_v1/C2B_pre_execution_capability_preflight_v1/P0_corrected_v1_tools_unresolved/code/excerpt_lineage_read_coverage.py
- results_v3/min_exec_v1/C2B_pre_execution_capability_preflight_v1/P0_corrected_v2_tools_unresolved/code/excerpt_lineage_read_coverage.py

### DG016 — SHA-256 46393bfe9239fdc9e52414897c9f0a062b795625cb65ef3b958ec3d0d096af19 — 2 files

- results_v3/min_exec_v1/C2B_pre_execution_capability_preflight_v1/P0_corrected_v1_tools_unresolved/code/pdf_extractor_wrapper.py
- results_v3/min_exec_v1/C2B_pre_execution_capability_preflight_v1/P0_corrected_v2_tools_unresolved/code/pdf_extractor_wrapper.py

### DG017 — SHA-256 4f588662383a91424253d7fca6d573ee179e654c617e2e5e1ec6f60804b64dff — 2 files

- results_v3/min_exec_v1/review_packages/LightRAG_core_research_review_package_v1/results_v3/min_exec_v1/v3_2_experiment_definition_lock.md
- results_v3/min_exec_v1/v3_2_experiment_definition_lock.md

### DG018 — SHA-256 520ddb7c0f55f7de1c9c19638d21d59f3156d7879ac7cbcfa03330710ff3267c — 2 files

- results_v3/min_exec_v1/C2B_pre_execution_capability_preflight_v1/P0_corrected_v1_tools_unresolved/code/repeat_extractor_worker.py
- results_v3/min_exec_v1/C2B_pre_execution_capability_preflight_v1/P0_corrected_v2_tools_unresolved/code/repeat_extractor_worker.py

### DG019 — SHA-256 5f49427d59b6f2c85b89b425fd534828ea4b5af74190d868e641825b1afab140 — 2 files

- results_v3/min_exec_v1/C2B_pre_execution_capability_preflight_v1/P0_corrected_v1_tools_unresolved/code/transient_buffer_boundary.py
- results_v3/min_exec_v1/C2B_pre_execution_capability_preflight_v1/P0_corrected_v2_tools_unresolved/code/transient_buffer_boundary.py

### DG020 — SHA-256 652cfabcd5274c2f72cc1e26e8b27a7a4cd5257199cade44f70dd85499207f5e — 2 files

- results_v3/min_exec_v1/prospective_RC3_hook_instrumented_v1_no_API_validation_20260716_prospective_rc3_hook_instrumented_v1_no_api_01/ledger_invoking_failure.json
- results_v3/min_exec_v1/prospective_RC3_hook_instrumented_v1_no_API_validation_20260716_prospective_rc3_hook_instrumented_v1_no_api_01/ledger_order_rejections.json

### DG021 — SHA-256 6ccd9701c98a2e4ce49b20b477affabf0f97ceb9d53811a9889bab6a70f3f565 — 2 files

- results_v3/final_min030_stage_result/aquaculture_questions_v3_30q_candidate_draft_runner_compatible_after_round1_patch.tsv
- results_v3/final_min030_stage_result/aquaculture_questions_v3_full_frozen_manifest_runner_compatible.tsv

### DG022 — SHA-256 778d32dcea5adc03459a987370b2da570493e1c05ee787b93d86c90dc1697679 — 2 files

- results_v3/stage2f_pre_admission_audit/stage2f_pre_admission_locator_candidates_v1.tsv
- results_v3/stage2f_pre_admission_audit/stage2f_pre_admission_locator_candidates_v2.tsv

### DG023 — SHA-256 7880d5fa8f17c2724b5d247c659dc559f27fe4c9e7f8fb49f2e8d5b3c913d007 — 2 files

- results_v3/min_exec_v1/C2B_pre_execution_capability_preflight_v1/P0_corrected_v1_tools_unresolved/code/identity_representation_client.py
- results_v3/min_exec_v1/C2B_pre_execution_capability_preflight_v1/P0_corrected_v2_tools_unresolved/code/identity_representation_client.py

### DG024 — SHA-256 7bcf37154d3243bd88b7f1aebf93e85cc4de77662402e6d11c066f25d0d3d6e9 — 2 files

- results_v3/final_min030_stage_result/v3_stage_experiment_results_analysis_with_retry.md
- results_v3/final_min030_stage_result_backup_20260623_101825/v3_stage_experiment_results_analysis_with_retry.md

### DG025 — SHA-256 9177ff4848b395cd57224e3874b6162837f8fe2126aa7a51e66da8357cfa94bf — 2 files

- results_v3/final_min030_stage_result/v3_calibration_small_sample_results_and_analysis.md
- results_v3/final_min030_stage_result_backup_20260623_101825/v3_calibration_small_sample_results_and_analysis.md

### DG026 — SHA-256 9a61b8d226e6cc7bad5a2844c6236fdab4d1ff8ae6c366ecbd81802b6ee6c103 — 2 files

- results_v3/min_exec_v1/min_exec_v1_stage_B_dataset_knowledge_base_audit_and_extension_design_correction_v3.md
- results_v3/min_exec_v1/review_packages/LightRAG_core_research_review_package_v1/results_v3/min_exec_v1/min_exec_v1_stage_B_dataset_knowledge_base_audit_and_extension_design_correction_v3.md

### DG027 — SHA-256 9eb32e52311611227dc2e64175db1c3e754f67b7c19da9f4319ff248ab43318e — 2 files

- results_v3/stage2f_pre_admission_audit/stage2f_pre_admission_source_identity_candidates_v1.tsv
- results_v3/stage2f_pre_admission_audit/stage2f_pre_admission_source_identity_candidates_v2.tsv

### DG028 — SHA-256 ad8e414b7ffd32d70ff9deb03b47b9aa0932b8a06fa04051e24011b7ea6580e4 — 2 files

- results_v3/min_exec_v1/citation_adapter_dry_run_sanity25_evidence_constrained_v3/sanity25_evidence-constrained_scores.jsonl
- results_v3/min_exec_v1/citation_adapter_dry_run_sanity25_evidence_constrained_v4/sanity25_evidence-constrained_scores.jsonl

### DG029 — SHA-256 bd11d4c4776822b6432dc5e9750a4baed4c03d2e9160eac5cde26545a7a6c5d4 — 2 files

- results_v3/min_exec_v1/citation_adapter_dry_run_hold7_evidence_constrained_v1/hold7_evidence_constrained_protocol_log.json
- results_v3/min_exec_v1/citation_adapter_dry_run_hold7_evidence_constrained_v2/hold7_evidence_constrained_protocol_log.json

### DG030 — SHA-256 c00f604182ccd53ce79ef1d52a3cea7933fb361f1e7f678cc514cab4be7a1be4 — 2 files

- results_v3/min_exec_v1/C2B_pre_execution_capability_preflight_v1/P0_corrected_v1_tools_unresolved/code/macos_atomic_no_replace_writer.py
- results_v3/min_exec_v1/C2B_pre_execution_capability_preflight_v1/P0_corrected_v2_tools_unresolved/code/macos_atomic_no_replace_writer.py

### DG031 — SHA-256 d0878e182d3c1c3076dd13db283b9600130b3cee0bea5eed00ea9bb642ff69a2 — 2 files

- results_v3/min_exec_v1/citation_adapter_dry_run_hold7_evidence_constrained_v1/summary.json
- results_v3/min_exec_v1/citation_adapter_dry_run_hold7_evidence_constrained_v2/summary.json

### DG032 — SHA-256 d65165279105ca6773180500688df4bdc69a2c7b771752f0a46ef120b7fd8ec3 — 2 files

- results_v3/min_exec_v1/authority_candidates/.DS_Store
- results_v3/stage2e_coverage_audit_inputs/00_raw_chat_exports/.DS_Store

### DG033 — SHA-256 db659f1c19a3bf2e50b69db9e6999f7518ad5441bef1aac88260cc9b971fd97c — 2 files

- results_v3/min_exec_v1/min_exec_v1_stage_C2_B_P0_infrastructure_substage_closure_with_residual_limitations_and_publication_upgrade_transition_decision_v1.md
- results_v3/min_exec_v1/review_packages/LightRAG_core_research_review_package_v1/results_v3/min_exec_v1/min_exec_v1_stage_C2_B_P0_infrastructure_substage_closure_with_residual_limitations_and_publication_upgrade_transition_decision_v1.md

### DG034 — SHA-256 e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855 — 2 files

- results_v3/min_exec_v1/citation_adapter_dry_run_sanity25_evidence_constrained_v3/sanity25_evidence_constrained_semantic_boundary_taxonomy.jsonl
- results_v3/min_exec_v1/sanity25_evidence_constrained_semantic_boundary_taxonomy.jsonl

### DG035 — SHA-256 fc3a17a6204f017b5313452474dad75b7c7ac8f34140a8d97d11f9474378d214 — 2 files

- results_v3/min_exec_v1/min_exec_v1_project_wide_status_audit_and_next_stage_roadmap_basis.md
- results_v3/min_exec_v1/review_packages/LightRAG_core_research_review_package_v1/results_v3/min_exec_v1/min_exec_v1_project_wide_status_audit_and_next_stage_roadmap_basis.md

### DG036 — SHA-256 fc69850c1335cd92ca4b60bd651b534db20884e9d8d8d6f7d977a0f47590d493 — 2 files

- results_v3/min_exec_v1/C2B_pre_execution_capability_preflight_v1/P0_corrected_v1_tools_unresolved/code/synthetic_fixture_materializer.py
- results_v3/min_exec_v1/C2B_pre_execution_capability_preflight_v1/P0_corrected_v2_tools_unresolved/code/synthetic_fixture_materializer.py

No duplicate is proposed for deletion.

## Stage2F files located under the Stage2E directory

| Current path | Stage | Duplicate | Proposed action | Proposed target |
|---|---|---|---|---|
| results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/stage2f_architecture_bounded_correction_codex_instruction_v1.md | STAGE2F_A | DG012 | KEEP_ORIGINAL_PENDING_REVIEW_TARGET_DUPLICATE_EXISTS | results_v3/stage2f_formal_admission_design/stage2f_architecture_bounded_correction_codex_instruction_v1.md |
| results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/stage2f_architecture_v2_1_support_semantics_normalization_codex_instruction_v1.md | STAGE2F_A | NONE | COPY_LATER_AND_KEEP_ORIGINAL_PENDING_REVIEW | results_v3/stage2f_formal_admission_design/stage2f_architecture_v2_1_support_semantics_normalization_codex_instruction_v1.md |
| results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/stage2f_atomicity_decomposition_assessment_codex_instruction_v1.md | STAGE2F_C | NONE | COPY_LATER_AND_KEEP_ORIGINAL_PENDING_REVIEW | results_v3/stage2f_atomicity_decomposition_assessment/stage2f_atomicity_decomposition_assessment_codex_instruction_v1.md |
| results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/stage2f_atomicity_decomposition_assessment_execution_decision_v1.md | STAGE2F_C | NONE | COPY_LATER_AND_KEEP_ORIGINAL_PENDING_REVIEW | results_v3/stage2f_atomicity_decomposition_assessment/stage2f_atomicity_decomposition_assessment_execution_decision_v1.md |
| results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/stage2f_formal_admission_architecture_codex_instruction_v1.md | STAGE2F_A | NONE | COPY_LATER_AND_KEEP_ORIGINAL_PENDING_REVIEW | results_v3/stage2f_formal_admission_design/stage2f_formal_admission_architecture_codex_instruction_v1.md |
| results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/stage2f_formal_admission_architecture_stage_decision_v1.md | STAGE2F_A | NONE | COPY_LATER_AND_KEEP_ORIGINAL_PENDING_REVIEW | results_v3/stage2f_formal_admission_design/stage2f_formal_admission_architecture_stage_decision_v1.md |
| results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/stage2f_gpt_independent_architecture_v2_1_final_freeze_review_v1.md | STAGE2F_A | NONE | COPY_LATER_AND_KEEP_ORIGINAL_PENDING_REVIEW | results_v3/stage2f_formal_admission_design/stage2f_gpt_independent_architecture_v2_1_final_freeze_review_v1.md |
| results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/stage2f_gpt_independent_architecture_v2_review_v1.md | STAGE2F_A | NONE | COPY_LATER_AND_KEEP_ORIGINAL_PENDING_REVIEW | results_v3/stage2f_formal_admission_design/stage2f_gpt_independent_architecture_v2_review_v1.md |
| results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/stage2f_gpt_independent_pre_admission_audit_final_reconciliation_v1.md | STAGE2F_B | NONE | COPY_LATER_AND_KEEP_ORIGINAL_PENDING_REVIEW | results_v3/stage2f_pre_admission_audit/stage2f_gpt_independent_pre_admission_audit_final_reconciliation_v1.md |
| results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/stage2f_gpt_independent_pre_admission_audit_review_v1.md | STAGE2F_B | NONE | COPY_LATER_AND_KEEP_ORIGINAL_PENDING_REVIEW | results_v3/stage2f_pre_admission_audit/stage2f_gpt_independent_pre_admission_audit_review_v1.md |
| results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/stage2f_pre_admission_audit_bounded_correction_codex_instruction_v1.md | STAGE2F_B | NONE | COPY_LATER_AND_KEEP_ORIGINAL_PENDING_REVIEW | results_v3/stage2f_pre_admission_audit/stage2f_pre_admission_audit_bounded_correction_codex_instruction_v1.md |
| results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/stage2f_pre_admission_audit_bounded_correction_execution_decision_v1.md | STAGE2F_B | NONE | COPY_LATER_AND_KEEP_ORIGINAL_PENDING_REVIEW | results_v3/stage2f_pre_admission_audit/stage2f_pre_admission_audit_bounded_correction_execution_decision_v1.md |
| results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/stage2f_pre_admission_readiness_audit_codex_instruction_v1.md | STAGE2F_B | NONE | COPY_LATER_AND_KEEP_ORIGINAL_PENDING_REVIEW | results_v3/stage2f_pre_admission_audit/stage2f_pre_admission_readiness_audit_codex_instruction_v1.md |
| results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/stage2f_pre_admission_readiness_audit_execution_method_decision_v1.md | STAGE2F_B | NONE | COPY_LATER_AND_KEEP_ORIGINAL_PENDING_REVIEW | results_v3/stage2f_pre_admission_audit/stage2f_pre_admission_readiness_audit_execution_method_decision_v1.md |

Misplaced Stage2F files: 14. Future copy candidates: 13. One additional misplaced file already has a byte-identical target copy.

## Recommended directory tree

~~~text
results_v3/
├── stage2e_coverage_audit_inputs/
│   ├── 00_raw_chat_exports/
│   └── 01_materialized_inputs/
├── stage2f_formal_admission_design/
├── stage2f_pre_admission_audit/
├── stage2f_atomicity_decomposition_assessment/
└── stage2f_file_governance/
~~~

The directory skeleton now exists because the permitted governance directory was created. This plan does not authorize any artifact copy or move.

## Future COPY, MOVE, and KEEP recommendations

- COPY_LATER_AND_KEEP_ORIGINAL_PENDING_REVIEW: 13 files.
- KEEP_ORIGINAL_PENDING_REVIEW_TARGET_DUPLICATE_EXISTS: 1 file.
- MOVE_LATER: 0 files.
- KEEP_IN_PLACE_NO_MOVE: 1253 files.
- UNRESOLVED_NO_MOVE: 20 files.
- All 1287 existing files remain retained; deletion count is 0.

## Files prohibited from moving

The following Stage2E files are protected in place:

- results_v3/stage2e_coverage_audit_inputs/00_raw_chat_exports/01_stage2c_stage2d_candidate_pool_raw_chat.md
- results_v3/stage2e_coverage_audit_inputs/00_raw_chat_exports/02_stage2e_authoritative_status_reconciliation.md
- results_v3/stage2e_coverage_audit_inputs/00_raw_chat_exports/03_stage2e_semantic_bindings_gpt_recovered_not_verbatim_v1.md
- results_v3/stage2e_coverage_audit_inputs/00_raw_chat_exports/03_stage2e_semantic_bindings_gpt_recovered_not_verbatim_v1.tsv
- results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/stage2e_batch3_academic_verification_final_reconciliation_v1.md
- results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/stage2e_batch3_materialization_and_final_coverage_reconciliation_codex_instruction_v1.md
- results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/stage2e_batch3_result_materialization_and_final_coverage_reconciliation_v1.md
- results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/stage2e_batch3_verification_objects_final_12_v1.tsv
- results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/stage2e_candidate_type_coverage_summary_final_v1.tsv
- results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/stage2e_candidate_type_coverage_summary_post_batch3_v1.tsv
- results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/stage2e_candidate_type_coverage_summary_v1.tsv
- results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/stage2e_final_microbatch_b4_f1_src027_academic_verification_v1.md
- results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/stage2e_final_microbatch_b4_f1_verification_object_v1.tsv
- results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/stage2e_final_microbatch_materialization_and_closure_codex_instruction_v1.md
- results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/stage2e_final_microbatch_materialization_and_stage2e_closure_reconciliation_v1.md
- results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/stage2e_gpt_independent_final_closure_review_and_authoritative_state_v1.md
- results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/stage2e_independent_closure_review_and_final_microbatch_decision_v1.md
- results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/stage2e_remaining_working_candidate_coverage_and_next_batch_scope_decision_v1.md
- results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/stage2e_source_reconstruction_and_historical_reconciliation_v1.md
- results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/stage2e_verification_object_reverse_map_final_v1.tsv
- results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/stage2e_verification_object_reverse_map_post_batch3_v1.tsv
- results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/stage2e_verification_object_reverse_map_v1.tsv
- results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/stage2e_verification_object_semantic_recovery_review_v1.md
- results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/stage2e_verification_object_semantic_recovery_review_v2.md
- results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/stage2e_verification_objects_final_33_reconstructed_v1.tsv
- results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/stage2e_verification_objects_final_33_semantically_recovered_v2.tsv
- results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/stage2e_verification_objects_final_33_semantically_recovered_v3.tsv
- results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/stage2e_verification_objects_final_45_post_batch3_v1.tsv
- results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/stage2e_verification_objects_final_46_post_b4_f1_v1.tsv
- results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/stage2e_working_candidate_coverage_ledger_final_v1.tsv
- results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/stage2e_working_candidate_coverage_ledger_post_batch3_v1.tsv
- results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/stage2e_working_candidate_coverage_ledger_v1.tsv
- results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/stage2e_working_candidate_records_source_reconstructed_v1.tsv

Every current authoritative Stage2F file already in its recommended directory is also KEEP_IN_PLACE_NO_MOVE. Misplaced Stage2F originals remain retained pending review.

## Unresolved files

- results_v3/.DS_Store — UNRESOLVED_NO_MOVE; opaque macOS filesystem metadata.
- results_v3/final_min030_stage_result/.DS_Store — UNRESOLVED_NO_MOVE; opaque macOS filesystem metadata.
- results_v3/final_min030_stage_result_backup_20260623_101825/.DS_Store — UNRESOLVED_NO_MOVE; opaque macOS filesystem metadata.
- results_v3/min_exec_v1/.DS_Store — UNRESOLVED_NO_MOVE; opaque macOS filesystem metadata.
- results_v3/min_exec_v1/C2B_pre_execution_capability_preflight_v1/.DS_Store — UNRESOLVED_NO_MOVE; opaque macOS filesystem metadata.
- results_v3/min_exec_v1/C2B_pre_execution_capability_preflight_v1/P0_frozen_artifacts/.DS_Store — UNRESOLVED_NO_MOVE; opaque macOS filesystem metadata.
- results_v3/min_exec_v1/authority_candidates/.DS_Store — UNRESOLVED_NO_MOVE; opaque macOS filesystem metadata.
- results_v3/min_exec_v1/cell_runs/.DS_Store — UNRESOLVED_NO_MOVE; opaque macOS filesystem metadata.
- results_v3/min_exec_v1/final_method_contract_aligned_hold7_prospective_API_observation_20260710T082430Z/.DS_Store — UNRESOLVED_NO_MOVE; opaque macOS filesystem metadata.
- results_v3/min_exec_v1/final_method_contract_aligned_hold7_prospective_API_observation_20260710T082430Z/pycache/.DS_Store — UNRESOLVED_NO_MOVE; opaque macOS filesystem metadata.
- results_v3/min_exec_v1/final_method_contract_aligned_hold7_prospective_API_observation_20260710T082430Z/pycache/Library/.DS_Store — UNRESOLVED_NO_MOVE; opaque macOS filesystem metadata.
- results_v3/min_exec_v1/final_method_contract_aligned_hold7_prospective_API_observation_20260710T082430Z/pycache/Library/Frameworks/.DS_Store — UNRESOLVED_NO_MOVE; opaque macOS filesystem metadata.
- results_v3/min_exec_v1/final_method_contract_aligned_hold7_prospective_API_observation_20260710T082430Z/pycache/Library/Frameworks/Python.framework/.DS_Store — UNRESOLVED_NO_MOVE; opaque macOS filesystem metadata.
- results_v3/min_exec_v1/final_method_contract_aligned_hold7_prospective_API_observation_20260710T082430Z/pycache/Users/.DS_Store — UNRESOLVED_NO_MOVE; opaque macOS filesystem metadata.
- results_v3/min_exec_v1/final_method_contract_aligned_hold7_prospective_API_observation_20260710T082430Z/pycache/Users/cuihuafang/.DS_Store — UNRESOLVED_NO_MOVE; opaque macOS filesystem metadata.
- results_v3/min_exec_v1/final_method_contract_aligned_hold7_prospective_API_observation_20260710T082430Z/pycache/Users/cuihuafang/projects/.DS_Store — UNRESOLVED_NO_MOVE; opaque macOS filesystem metadata.
- results_v3/min_exec_v1/review_packages/.DS_Store — UNRESOLVED_NO_MOVE; opaque macOS filesystem metadata.
- results_v3/min_exec_v1/review_packages/LightRAG_core_research_review_package_v1/.DS_Store — UNRESOLVED_NO_MOVE; opaque macOS filesystem metadata.
- results_v3/stage2e_coverage_audit_inputs/.DS_Store — UNRESOLVED_NO_MOVE; opaque macOS filesystem metadata.
- results_v3/stage2e_coverage_audit_inputs/00_raw_chat_exports/.DS_Store — UNRESOLVED_NO_MOVE; opaque macOS filesystem metadata.

No unresolved file has an automatic target or move proposal.

The system-managed `results_v3/.DS_Store` changed while the permitted governance directory and reports were being created and may continue to drift when the directory is observed. Its inventory row is therefore a point-in-time hash and it remains `UNRESOLVED_NO_MOVE`. No project artifact was edited; `EXISTING_FILES_MODIFIED = 0` below refers to task-performed edits of pre-existing artifacts.

## Authority-conflict check

- No conflicting current authority candidates were found.
- Stage2F-A authority is v2.1; v1/v2 are historical.
- Stage2F-B authority is v2; final GPT reconciliation controls package status.
- Exact duplicates do not justify deletion or override version/status evidence.

## Safe later organization sequence

1. Obtain GPT independent review of this plan only.
2. Freeze the 13-item future-copy allowlist and the one target-duplicate keep decision.
3. Recompute source and target SHA-256 before any later authorized copy.
4. Use no-overwrite copy semantics and abort on a differing existing target.
5. Verify copied bytes and retain every Stage2E original pending separate review.
6. Do not move, delete, rename, deduplicate, Git-stage, or commit without new authorization.
7. Keep Stage2F-C assessment execution separate from file governance.

## Estimated later operations

- Files expected to be copied after separate authorization and review: 13
- Files expected to be moved: 0
- Files expected to be deleted: 0
- Files expected to be renamed: 0

## This-run execution declaration

FILES_MOVED = 0

FILES_COPIED = 0

FILES_RENAMED = 0

FILES_DELETED = 0

EXISTING_FILES_MODIFIED = 0

ORGANIZATION_EXECUTED = NO

INVENTORY_STATUS = COMPLETED_PENDING_GPT_REVIEW

NEXT_READINESS = READY_FOR_GPT_INDEPENDENT_DIRECTORY_ORGANIZATION_PLAN_REVIEW_ONLY

This run created only the three governance reports. It did not execute organization, Stage2F-C assessment, formal admission, KB/path work, model/API/LightRAG operation, or experiment.
