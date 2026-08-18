# Stage2G-A C1 Correction Wrapper v2
CURRENT_STAGE=STAGE2G_A_C1_INSTRUCTION_BOUNDED_CORRECTION_ONLY
C2_EXECUTION_AUTHORIZED=NO
STAGE2G_A=NOT_YET_CLOSED_OR_FROZEN
STAGE2G_B_MATERIALIZATION=NOT_AUTHORIZED
STAGE2G_C_RETRIEVAL_INDEX=NOT_AUTHORIZED
C2 needs user authorization.

FROZEN_DETAIL_SPEC
path=/Users/cuihuafang/projects/LightRAG/results_v3/stage2g_formal_admitted_evidence_downstream_design/stage2g_a_bounded_mapping_derived_id_profile_and_review_evidence_correction_codex_instruction_v1.md
byte_size=25729
sha256=8dfacef6adccf3a7fca22864c3020724180c41512e5e646121e839956e3ac69f
Keep v1 unchanged. V2 controls only five corrections; all other v1 rules bind.

C2_CREATE_ONLY_ALLOWLIST
Correction files:
1 stage2g_a_formal_to_derived_field_mapping_v2.tsv
2 stage2g_a_derived_identity_and_retrieval_serialization_profile_v1.md
3 stage2g_a_derived_identity_and_retrieval_serialization_profile_v1.json
4 stage2g_a_derived_identity_and_retrieval_conformance_test_vectors_v1.tsv
5 stage2g_a_acceptance_invariant_matrix_v2.tsv
6 stage2g_a_bounded_mapping_and_derived_id_correction_note_v1.md
7 stage2g_a_independent_review_evidence_manifest_v1.tsv
8 stage2g_a_bounded_correction_summary_v1.md
9 stage2g_a_bounded_correction_manifest_v1.tsv

Directory: stage2g_a_independent_review_inputs_v1/
Byte-exact NON_AUTHORITY copies:
01_stage2g_a_batch1_instruction.md
02_stage2f_d_successor_pre_admission_candidate_ledger_v2.tsv
03_stage2f_d_successor_locator_association_map_v2.tsv
04_lightrag.py
05_base.py
06_namespace.py
07_networkx_impl.py
08_nano_vector_db_impl.py
09_json_kv_impl.py
C2_CREATED_FILES=18
C2_CREATED_DIRECTORIES=1
Existing target=FAILED_CLOSED before writes.

FIVE_CORRECTIONS

1 SCHEMA_GENERATION
derived_schema_version=stage2g_a_formal_derived_schema_v1
derived_generation_id:
authority=future Stage2G-B frozen build plan
required_at_materialization_time=YES
Stage2G-A actual value=NOT_ASSIGNED
contract=UTF-8,NFC,non-empty,no control characters
exact format=MUST_BE_FROZEN_BY_STAGE2G_B
Missing/invalid at materialization=FAILED_CLOSED.

2 RETRIEVAL_BOUNDARY_BINDING
Canonical retrieval payload contains separate ordered fields:
support_statement_type
experimental_unit_structure
causal_confounding_boundary
critical_conditions
allowed_conclusion
forbidden_extrapolation
inferential_status
inferential_null_claim_allowed
retrieval_text cannot replace them. Freeze order, length framing, UTF-8/no-BOM, LF, and missing rules in profile MD+JSON.

3 EDGE_DUPLICATES
Duplicate canonical edge payload within one generation build=FAILED_CLOSED; never silently deduplicate. Whole-generation replay may reuse/reject only by completed-manifest identity.

4 RETRIEVAL_FINGERPRINT
retrieval_full_fingerprint_sha256=lowercase SHA-256 hex of canonical retrieval payload
retrieval_visible_token=uppercase first 24 hex characters of full hash
Token never replaces formal_claim_id. PASS vectors replay both.

5 MAPPING_INVARIANTS
Mapping v2 covers complete evidence lineage, seven atomic-transaction fields, all required retrieval metadata, and one row per retrieval label. Required omissions=0.
Invariant v2 finalizes DIN-024. Materialization invariants remain not executed.

PROHIBITED
No changes to v1, Stage2F-D/E0/E, LightRAG, legacy, or unrelated files.
No graph/KB/embedding/index/adapter/LightRAG write/model/API/experiment.
No changes to 18/104/208/104, inference, independence, or expected 366/728.
No Git write/cleanup/reset/staging/commit/branch/push.

STOP
Hash mismatch, missing source, target collision, mapping omission, profile conflict, vector mismatch, review-copy mismatch, or non-allowlisted write=FAILED_CLOSED.

SUCCESS_STATUS_ONLY
STAGE2G_A_BOUNDED_CORRECTION_STATUS=COMPLETED_PENDING_GPT_INDEPENDENT_REVIEW
STAGE2G_A=NOT_YET_CLOSED_OR_FROZEN
NEXT_READINESS=READY_FOR_GPT_INDEPENDENT_STAGE2G_A_BOUNDED_CORRECTION_REVIEW_ONLY
STAGE2G_B_MATERIALIZATION=NOT_AUTHORIZED
STAGE2G_C_RETRIEVAL_INDEX=NOT_AUTHORIZED
INSTRUCTION_STATUS=READY_FOR_C2_EXECUTION_USER_AUTHORIZATION_REQUIRED

