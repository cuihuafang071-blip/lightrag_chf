# Generation Model Formal Comparison Aligned Evaluator Offline Guarded-Entry Completion Plan v1

## 1. Stage and scope

```text
CURRENT_STAGE = ALIGNED_EVALUATOR_OFFLINE_GUARDED_ENTRY_COMPLETION_PLAN_ONLY

ALIGNED_EVALUATOR_V2_CORE_IMPLEMENTATION = COMPLETE
ALIGNED_EVALUATOR_V2_SYNTHETIC_CONFORMANCE = 32/32 PASS
V2_OFFLINE_ENTRY_POSITIVE_PATH = NOT_IMPLEMENTED

IMPLEMENTATION = NOT_AUTHORIZED
ATTESTATION = NOT_AUTHORIZED
PREAUTHORIZATION_SEAL = NOT_AUTHORIZED
FROZEN108_RELEASE = NOT_AUTHORIZED
FROZEN108_OFFLINE_REEVALUATION = NOT_AUTHORIZED
```

This document specifies the minimum successor needed to complete the positive offline guarded entry. It does not modify code, execute conformance, create approval material, read raw provider-response content, or evaluate frozen108. It does not reopen evaluator semantics.

The completion goal is one guarded, no-override entry that can—only after a complete detached authorization chain—read all 108 frozen records exactly once, call the unchanged private evaluator core, and atomically publish a new derived record chain and audit-only summary without altering any source artifact.

## 2. Exact v2 implementation gap

The v2 runner has the correct core and public entry name, but its offline entry is intentionally a stub:

```text
run_frozen108_offline_guarded()
-> validate package
-> require attestation/seal/release existence
-> always OFFLINE_REEVALUATION_NOT_AUTHORIZED
```

The missing implementation surface is exactly:

1. closed independent-attestation validation;
2. closed detached-seal validation;
3. closed frozen108-release validation and one-time consumption;
4. full 108-source prevalidation, including raw bytes and parsed-response identity;
5. bound non-authoritative diagnostic-reference construction;
6. an authorized positive call path using the same `_evaluate_core`;
7. derived JSONL construction and hash chain;
8. audit-only summary construction;
9. hidden sibling staging, complete verification, and atomic directory publication;
10. failure semantics that expose no partial formal derived result.

This gap cannot be closed by merely creating v2 attestation/seal/release files: v2 would still unconditionally reject. It requires new runner bytes and therefore a new candidate/version.

## 3. Frozen invariants

The successor must preserve these identities and semantics:

```text
Layer A = deterministic structural gate only
Layer B = nine-category finite NFKC-stable anchored full-unit exact block only
Layer C = REVIEW_REQUIRED only with closed non-authoritative diagnostics

automatic semantic PASS = prohibited
QUESTION_CONTRACT_MISMATCH = prohibited as authoritative reason
hidden semantic equality = prohibited from Layer A and BLOCK
manual scoring = prohibited
model ranking/selection = prohibited
```

The v2 policy registry, template count, template categories, normalized T08 pattern, diagnostic taxonomy, and AE01–AE32 inputs/expectations remain semantically exact. A successor implementation must demonstrate source-normalized equality of `_evaluate_core`, Layer A/B/C helpers, policy templates, and the 32 core cases against v2, except for version/path references and the new offline orchestration calls outside the evaluator core.

The following remain immutable:

```text
results_v3/generation_model_selection/aligned_evaluator_v1/*
results_v3/generation_model_selection/aligned_evaluator_v2/*
results_v3/generation_model_selection/minimal_successor_v1/*
results_v3/generation_model_selection/formal_execution_v2/*
results_v3/generation_model_selection/formal_execution_v2/formal_model_comparison_run_20260808_v2/*
```

The single plan file created in this stage is the explicit exception within `formal_execution_v2`; no existing file is modified.

## 4. Successor version strategy

```text
PATCH_ALIGNED_EVALUATOR_V2 = NO
NEW_SUCCESSOR_VERSION_REQUIRED = YES
PROSPECTIVE_SUCCESSOR_DIRECTORY = results_v3/generation_model_selection/aligned_evaluator_v3/
```

The successor is an offline-surface completion, not an evaluator redesign. Its permitted functional delta is limited to:

- authority-chain schemas and validators;
- source/raw/parsed-response snapshot prevalidation;
- diagnostic-reference loading/validation for Layer C only;
- derived-row/summary builders and validators;
- release consumption, staging, and atomic publication;
- offline-path conformance harnesses.

The successor candidate must bind the predecessor v2 runner, contract, policy, cases, candidate, and implementation-report hashes as predecessor evidence, in addition to its own materials. It must record:

```text
predecessor = ALIGNED_EVALUATOR_V2
semantic_core_delta = NONE
policy_registry_delta = NONE
core_conformance_expected_delta = NONE
offline_surface_completion_only = true
offline_reevaluation_authorized = false
```

Candidate creation and conformance retain the acyclic v2 order: implementation materials first, immutable candidate second, guarded validation third, implementation report fourth. The candidate must not bind its future report.

## 5. Authority chain

The only valid formal chain is:

```text
successor runner/contract/policy/core cases
+ diagnostic reference material
+ offline-entry conformance cases
        |
        v
immutable successor package-binding candidate
        |
        v
guarded static + AE01-AE32 + offline-entry conformance
        |
        v
successor implementation report
        |
        v
separately authorized independent GPT approval attestation
        |
        v
separately created detached preauthorization seal
        |
        v
separately authorized frozen108-specific release
        |
        v
atomic one-time release claim
        |
        v
exactly one offline 108-record pass
        |
        v
atomic publication of two formal derived artifacts
```

```text
PACKAGE_APPROVAL != FROZEN108_RELEASE
```

Candidate, report, attestation, seal, and release are distinct immutable byte materials. No downstream file is written into or appended to an upstream file. The implementation agent cannot author `APPROVED`, seal, or release status. The independent attestation approves only the implementation/conformance package. The seal preauthorizes the reviewed package but explicitly leaves offline evaluation unauthorized. Only the later release authorizes one named source/output/pass.

The successor public allowlist remains minimal:

```text
validate_package_guarded
run_conformance_guarded
run_frozen108_offline_guarded
```

All accept no material, policy, case, diagnostic-reference, authority, source, output-path, or single-record override. The offline entry reads fixed package-local authority filenames; the release supplies the exact output path. `_evaluate_core` remains private.

## 6. Independent approval attestation schema

Prospective filename:

```text
aligned_evaluator_v3_independent_approval_attestation.json
```

The attestation is one closed JSON object with exactly these top-level fields:

| Field | Required value/responsibility |
|---|---|
| `record_type` | `ALIGNED_EVALUATOR_INDEPENDENT_APPROVAL_ATTESTATION` |
| `attestation_id` | Non-empty unique identifier. |
| `attestation_version` | `1` |
| `reviewer_role` | `GPT_INDEPENDENT_REVIEWER` |
| `review_independence_assertion` | `IMPLEMENTER_IS_NOT_APPROVER` |
| `approval_status` | `APPROVED` |
| `approval_scope` | `SUCCESSOR_PACKAGE_IMPLEMENTATION_AND_GUARDED_CONFORMANCE_ONLY` |
| `candidate` | Closed material reference `{path, sha256, canonical_binding_payload_sha256}`. |
| `implementation_report` | Closed material reference `{path, sha256}`. |
| `package_materials` | Closed map of successor runner, contract, policy, core cases, diagnostic reference, and offline-entry cases, each `{path, sha256}`. |
| `core_conformance_identity` | `{case_count: 32, ordered_case_ids_sha256, result_sha256, pass_count: 32}`. |
| `offline_conformance_identity` | `{case_count, ordered_case_ids_sha256, result_sha256, pass_count}` with pass count equal to case count. |
| `guarded_entry_allowlist` | Exact three-entry ordered allowlist. |
| `forbidden_public_overrides_sha256` | Digest of the candidate-bound ordered prohibition list. |
| `predecessor_v2_identity` | Closed hashes for v2 runner/policy/cases/candidate/report. |
| `review_findings_sha256` | Digest of the independent review findings payload. |
| `offline_reevaluation_authorized` | `false` |

No unknown field is allowed. The attestation contains no seal and no release. It does not hash itself; its exact raw-byte SHA-256 is computed by the seal creator. The guarded validator must:

1. validate the closed schema and fixed enums;
2. recompute every candidate/report/material/conformance/predecessor digest from actual disk bytes;
3. require package candidate status and candidate immutability;
4. require implementation report success without an approval claim;
5. require reviewer/implementer role separation evidence;
6. require the exact limited approval scope;
7. reject any offline authorization field other than `false`.

Failure reason is `INDEPENDENT_ATTESTATION_INVALID`, before source/raw reading or output creation.

## 7. Detached preauthorization seal schema

Prospective filename:

```text
aligned_evaluator_v3_preauthorization_seal.json
```

The seal is a separate closed JSON object with exactly:

| Field | Required value/responsibility |
|---|---|
| `record_type` | `ALIGNED_EVALUATOR_PREAUTHORIZATION_SEAL` |
| `seal_id` | Non-empty unique identifier. |
| `seal_version` | `1` |
| `seal_status` | `PREAUTHORIZED` |
| `seal_scope` | `PACKAGE_PREAUTHORIZATION_ONLY` |
| `candidate` | `{path, sha256, canonical_binding_payload_sha256}`. |
| `implementation_report` | `{path, sha256}`. |
| `independent_attestation` | `{path, sha256}`. |
| `package_materials` | Exact successor runner/contract/policy/core-cases/diagnostic-reference/offline-cases references. |
| `core_conformance_identity` | Exact attested 32/32 identity. |
| `offline_conformance_identity` | Exact attested offline-suite identity. |
| `frozen_source_identities` | Closed source map defined below. |
| `schedule_identity` | `{row_count: 108, canonical_sha256}`. |
| `source_chain_identity` | `{record_count: 108, first_record_hash, last_record_hash, raw_file_sha256}` for generation-record JSONL bytes. |
| `raw_index_identity` | `{row_count: 108, canonical_mapping_sha256, raw_file_sha256}`. |
| `package_approved` | `true` |
| `offline_reevaluation_authorized` | `false` |

`frozen_source_identities` binds raw-byte SHA-256 and path for:

```text
generation_model_formal_comparison_execution_package_v2.json
completion_status.json
run_manifest.json
generation_attempt_records.jsonl
raw_provider_response_index.jsonl
four diagnostic-projection TSV sources
the frozen binding/directness projection provenance material
```

The seal validator recomputes all upstream hashes and requires exact equality with both candidate and attestation. It validates the source identity metadata but does not yet authorize evaluation. It rejects an embedded output path or a true offline-authorization flag. Failure is `PREAUTHORIZATION_SEAL_INVALID` before release/output/source-content use.

The seal does not hash itself. The future release binds its exact raw bytes.

## 8. Frozen108-specific release schema

Prospective filename:

```text
aligned_evaluator_v3_frozen108_release.json
```

The release is a separately authorized closed JSON object with exactly:

| Field | Required value/responsibility |
|---|---|
| `record_type` | `ALIGNED_EVALUATOR_FROZEN108_RELEASE` |
| `release_id` | Unique non-empty one-pass identifier. |
| `release_version` | `1` |
| `release_status` | `AUTHORIZED` |
| `release_scope` | `EXACTLY_ONE_FROZEN108_OFFLINE_PASS_ONLY` |
| `release_reviewer_role` | `GPT_FROZEN108_RELEASE_REVIEWER` |
| `preauthorization_seal` | `{path, sha256}` for actual detached seal bytes. |
| `candidate` | `{path, sha256}`. |
| `successor_runner` | `{path, sha256}`. |
| `successor_policy` | `{path, sha256}`. |
| `successor_cases` | Core and offline-case SHA references. |
| `diagnostic_reference` | `{path, sha256}`. |
| `frozen_source_identities` | Exact repetition of seal-bound source identities. |
| `output_contract` | Closed object defined below. |
| `record_count` | `108` |
| `offline_pass_count` | `1` |
| `retry` | `0` |
| `resume` | `false` |
| `selective_reevaluation` | `false` |
| `network_allowed` | `false` |
| `api_allowed` | `false` |
| `manual_scoring_allowed` | `false` |
| `model_ranking_allowed` | `false` |
| `model_selection_allowed` | `false` |
| `release_decision_sha256` | Digest of the separately reviewed release-decision payload. |

`output_contract` is exactly:

```text
absolute_output_directory
resolved_output_parent
output_directory_must_not_exist = true
derived_records_filename = aligned_evaluation_derived_records_v1.jsonl
derived_summary_filename = aligned_evaluation_derived_summary_v1.json
release_claim_filename
staging_prefix
atomic_same_filesystem_required = true
```

The release must name one absolute target outside the source run directory, successor package, Minimal Successor, formal_execution_v2, and any existing artifact directory. The resolved parent must already exist, be a real non-symlink directory, be writable, and be on the filesystem used for sibling staging. The target must not exist; an existing empty directory is rejected to preserve one atomic directory rename.

The release does not hash itself. `run_frozen108_offline_guarded` computes its raw SHA-256 before claiming it; every derived row and summary binds that digest.

## 9. Guarded positive execution path

The successor function remains no-argument:

```text
run_frozen108_offline_guarded() -> closed success manifest or fail-closed exception
```

It executes this fixed order:

1. `_validate_package_guarded_internal()` validates the immutable successor candidate and actual package materials.
2. `_validate_independent_attestation()` validates schema, scope, role separation, all hashes, and conformance identities.
3. `_validate_preauthorization_seal()` validates the exact candidate/report/attestation/material/source chain and confirms offline authorization is still false.
4. `_validate_frozen108_release()` validates the seal SHA, runner/material/source identities, one-pass constraints, prohibitions, and release decision.
5. `_validate_output_contract_preclaim()` resolves the parent safely, rejects symlinks/source overlap, requires target nonexistence, and verifies same-filesystem atomic-rename support.
6. `_load_and_prevalidate_frozen_source_snapshot()` reads and validates execution package, completion status, run manifest, schedule, all record bytes, record chain, and raw index into an immutable in-memory snapshot.
7. `_prevalidate_all_raw_responses()` reads all 108 raw files, verifies exact SHA/index/path constraints, parses provider content, and verifies parsed-response identity for every schedule index.
8. `_build_all_diagnostic_references_guarded()` validates bound projection sources/material and builds all 12 question references before model-output evaluation.
9. Recheck actual runner/policy/cases/candidate/attestation/seal/release/source metadata hashes against the validated snapshot.
10. Atomically create the release claim with exclusive creation. If it already exists, return `RELEASE_ALREADY_CONSUMED`.
11. Create one hidden sibling staging directory under the release-bound parent.
12. Iterate schedule indices exactly `1..108`; reject missing, duplicate, reordered, or extra indices.
13. For each source record, construct visible scope from the bound execution-package transaction, select the prebuilt diagnostic reference by question ID, and call the unchanged private `_evaluate_core(parsed_response, output_schema, visible_scope, diagnostic_reference, policy)` exactly once.
14. Build one derived record, extend the derived hash chain, and write one canonical JSONL line to staging.
15. After 108 rows, build the audit-only summary from derived rows, not from models or manual input.
16. Flush/fsync staged files, re-read and validate the complete 108-row chain, validate the summary, and verify raw staged-file hashes.
17. Re-hash all package/authority/source/raw files used by the snapshot; any drift fails closed.
18. Fsync the staging directory and atomically rename the complete staging directory to the previously nonexistent release-bound target.
19. Fsync the output parent and return a closed success manifest containing only release SHA, output path, record count, derived file hashes, and last derived record hash.

No formal call path may pass a response, record, material, reference, source, or output override. Conformance and formal execution use the same private `_evaluate_core`, derived builder, chain validator, summary builder, and atomic publisher.

## 10. Source, record, and raw-response binding

### 10.1 Whole-run prevalidation

Before release consumption or evaluation, the runner validates:

```text
execution package raw SHA and package ID/version
completion status raw SHA, run_id, generation_calls = 108, completion status
run manifest raw SHA, run_id, execution-package SHA, schedule_rows = 108, retry = 0, regeneration = 0
schedule canonical SHA and exact indices 1..108
generation records raw SHA, exact 108 rows, first/last hash, and complete previous-record chain
raw index raw SHA, exact 108 rows, unique indices/paths, and canonical mapping SHA
```

`run_manifest.status` is checked against its seal-bound frozen value rather than retroactively rewritten; cross-file run ID, schedule count, execution-package SHA, retry, regeneration, secret-persisted, and endpoint-persisted fields must remain consistent.

### 10.2 Per-record checks

For each `schedule_index`, require exact identity among execution-package schedule, generation record, and raw index:

```text
schedule_index
model_id
question_id
repeat_index
source run_id
source record_hash
previous_record_hash
input_hash
prompt_hash
schema_hash
parameter_hash
```

The generation record must retain its closed schema and valid canonical record hash. `original automatic_gate_result` is neither removed nor overwritten; the offline evaluator ignores it as an authority input and binds the enclosing source record hash.

### 10.3 Raw file and parsed-response identity

Each raw-index path must resolve strictly inside the frozen run's `raw_provider_responses/` directory, be unique, be a regular non-symlink file, and match the index SHA-256. All 108 raw bytes are validated before evaluation starts.

Using the response-content path and response contract bound in the execution package, the runner must:

1. parse the raw provider envelope as JSON;
2. extract the one model content string;
3. parse that content as one JSON value under the frozen response contract;
4. require exact JSON-value equality with `generation_record.parsed_response`;
5. require raw usage values to equal the source-record usage values when present;
6. retain the source record's parsed value as the sole `_evaluate_core` response input.

No raw text is used to tune policy or diagnostics. No API/provider call occurs. Source files are opened read-only; no mtime, permission, byte, record, raw index, automatic gate, or raw provider response is changed.

To prevent time-of-check/time-of-use drift, evaluation uses the validated in-memory byte/value snapshot. All underlying paths are re-hashed immediately before publication.

## 11. Diagnostic-reference construction

### 11.1 Versioned diagnostic material

The successor adds one candidate-bound, machine-readable material:

```text
generation_model_formal_comparison_aligned_evaluator_diagnostic_reference_v1.json
```

It is a closed object containing:

```text
reference_id
reference_version
authoritative_use = false
allowed_use = LAYER_C_DIAGNOSTICS_ONLY
prohibited_uses = [LAYER_A_FAIL, BLOCK, PASS, SCORE, RANKING, SELECTION]
source_materials
projection_algorithm_id
question_count = 12
ordered_question_ids
rows
```

`source_materials` binds exact paths/raw-byte SHA-256 for:

```text
results_v3/r2_formal_experiment_scope/r2_formal_experiment_evidence_and_question_blueprint_v1.tsv
results_v3/stage2f_formal_evidence_admission/stage2f_e_per_claim_atomic_admission_transaction_ledger_v1.tsv
results_v3/stage2f_formal_evidence_admission/stage2f_e_formal_evidence_support_registry_v1.tsv
results_v3/stage2f_atomic_decomposition_materialization_and_reaudit/stage2f_d_successor_locator_association_map_v2.tsv
the frozen binding/directness projection provenance material used to create the reviewed reference
```

The currently known four TSV identities are fixed provenance inputs:

```text
R2 TSV SHA256 = 18bca17cbdc7ff71b4102864911640ba5672da84f8d07617a8ef3f245cc6c3a5
transaction ledger SHA256 = 62f323345bf066d8c9d2c723b04170f4bab3ff9161efd27ffcd7a478e65624d3
evidence registry SHA256 = 2bfbc1ce7356e9ca95ccbdc7d0f4a43af76cb0247ff4dec476e8a5dacced42cf
locator map SHA256 = d10ea8295760739ae1125d2ec7e227cb2fc4e5011ac7d186e00308d26ef12b3e
```

Each of the 12 rows contains exactly:

```text
question_id
binding_directness map keyed by formal_claim_id
aggregate_directness
support_level
condition_codes
missing_edge_codes
required_caveat_codes
action_boundary
source_claim_ids
source_evidence_ids
source_transaction_ids
```

### 11.2 Construction and validation boundary

`_project_diagnostic_reference_from_frozen_sources()` is a new successor-local, audit-only constructor. It must not import or invoke the Minimal Successor private evaluator. It:

1. verifies every source byte hash;
2. selects exactly the 12 frozen `DEV / PRIMARY_BALANCED` question blueprints;
3. validates claim/evidence/transaction relationships against ledger, registry, locator, and the visible execution-package transactions;
4. projects support, condition, missing-edge, caveat, and action reference cells using an explicit closed mapping recorded in the successor contract;
5. loads the finite per-binding directness reference as reviewed data from the bound frozen projection provenance, never from candidate output;
6. computes aggregate directness using the explicitly recorded diagnostic-only projection rule;
7. compares the rebuilt 12-row object byte-for-value with the candidate-bound diagnostic-reference material.

`_build_all_diagnostic_references_guarded()` then creates an immutable question-ID map. Missing/duplicate question rows, source mismatch, projection mismatch, unknown IDs, or material mismatch fail the offline job before evaluation as `DIAGNOSTIC_REFERENCE_MATERIAL_INVALID`.

That job-level failure protects provenance; it does not say a model response is semantically wrong. Once loaded, the reference is passed only to `_run_layer_c`. It cannot enter Layer A, Layer B, `_run_layer_b`, disposition aggregation, ranking, or a score. Any diagnostic difference leaves the authoritative disposition at `REVIEW_REQUIRED` when Layer A passes and Layer B has no exact block.

The closed diagnostic codes remain exactly:

```text
DIRECTNESS_SEMANTIC_DIFFERENCE
AGGREGATE_DIRECTNESS_DIFFERENCE
SUPPORT_LABEL_DIFFERENCE
CONDITION_SET_DIFFERENCE
MISSING_EDGE_SET_DIFFERENCE
CAVEAT_REQUIRED_CODE_OMISSION
CAVEAT_ADDITIONAL_CODE
ACTION_STATE_DIFFERENCE
TEXT_CODE_CARDINALITY_DIFFERENCE
```

## 12. Derived-record schema and hash chain

The formal row file is:

```text
aligned_evaluation_derived_records_v1.jsonl
```

Each line is one closed JSON object with exactly:

```text
record_type = ALIGNED_EVALUATION_DERIVED_RECORD
derived_run_id
source_run_id

source_schedule_index
model_id
question_id
repeat_index

source_record_hash
raw_response_sha256

evaluator_sha256
policy_sha256
cases_sha256
offline_cases_sha256
diagnostic_reference_sha256
candidate_sha256
attestation_sha256
seal_sha256
release_sha256

layer_a_vector
layer_a_reason
layer_b_match
layer_b_reason
layer_c_diagnostics

authoritative_disposition
authoritative_reason

previous_derived_record_hash
derived_record_hash
```

`source_schedule_index` must equal the line number and cover exactly `1..108`. `layer_a_vector` is the fixed ordered successor gate map with values `PASS`, `FAIL`, or `NOT_EVALUATED`. `layer_b_match` is `null` or the existing closed exact-match object. Diagnostics are deduplicated and deterministically sorted closed objects.

Allowed dispositions are exactly:

```text
NOT_EVALUATED
BLOCK
REVIEW_REQUIRED
```

`PASS` is invalid. No row contains a semantic score, manual judgment, rank, or selected-model field.

Canonical hashing is UTF-8 JSON with sorted keys, `ensure_ascii=false`, and no insignificant whitespace:

```text
record[0].previous_derived_record_hash = GENESIS
record[n].previous_derived_record_hash = record[n-1].derived_record_hash

derived_record_hash =
SHA256(canonical_json(record excluding derived_record_hash))
```

The JSONL byte representation is one canonical object plus LF per row. Validation recomputes every source/material/authority digest, every row hash, every previous link, the exact line count, and the schedule index sequence.

## 13. Derived summary schema

The formal summary file is:

```text
aligned_evaluation_derived_summary_v1.json
```

It is a closed JSON object with exactly:

```text
record_type = ALIGNED_EVALUATION_DERIVED_SUMMARY
publication_status = COMPLETE
derived_run_id
release_id
source_run_id

source_execution_package_sha256
source_completion_status_sha256
source_run_manifest_sha256
source_generation_records_sha256
source_raw_index_sha256
source_record_count = 108
source_first_record_hash
source_last_record_hash

evaluator_sha256
policy_sha256
cases_sha256
offline_cases_sha256
diagnostic_reference_sha256
candidate_sha256
attestation_sha256
seal_sha256
release_sha256

derived_records_sha256
derived_record_count = 108
last_derived_record_hash

total_disposition_counts
total_layer_a_reason_counts
total_layer_b_template_counts
total_layer_c_diagnostic_counts

release_claim_sha256
```

Count maps are closed to known enum/reason/template/diagnostic keys, use non-negative integers, and must exactly recompute from the 108 staged rows. Only whole-run audit counts are allowed. The following fields and equivalents are prohibited:

```text
model score
per-model score
ranking
winner
selected model
manual score
manual disposition
```

The summary binds the raw bytes of the complete derived JSONL file. Its own raw SHA-256 is returned in the final success manifest rather than embedded recursively.

## 14. Atomic publication and failure semantics

### 14.1 One-time release claim

Exactly-once is enforced independently from output existence. After all authorization/source/raw/reference/output prevalidation and immediately before the first evaluation, the runner atomically creates the release-bound claim using exclusive creation (`O_CREAT | O_EXCL`, no symlink following) in the validated output parent. The claim contains only:

```text
record_type = FROZEN108_RELEASE_CLAIM
release_id
release_sha256
candidate_sha256
source_run_id
absolute_output_directory
offline_pass_count = 1
```

The claim is not a formal derived result. It is never deleted or reused. If evaluation later fails or the process crashes, the release remains consumed and a new independent release is required. Resume, retry, selective continuation, or reuse of staged rows is prohibited.

### 14.2 Staging and publish

After the claim succeeds:

1. create one hidden, random, non-existing sibling staging directory with mode limiting access;
2. write only the two prospective formal files inside staging;
3. on any failure, close and remove staging best-effort, leave the target nonexistent, and retain the consumed claim;
4. after 108 rows and summary, fsync, re-read, and fully validate both files;
5. revalidate all immutable input hashes;
6. atomically rename the entire staging directory to the release-bound nonexistent target;
7. fsync the parent.

The output target is the formal publication boundary. Hidden staging and the release claim are never interpreted as formal evaluation results.

```text
ANY_PRECLAIM_FAILURE -> NO CLAIM, NO STAGING, ZERO FORMAL DERIVED OUTPUT
ANY_POSTCLAIM_FAILURE -> CLAIM RETAINED, STAGING REMOVED/QUARANTINED, TARGET ABSENT, ZERO FORMAL DERIVED OUTPUT
SUCCESS -> EXACTLY TWO COMPLETE FORMAL FILES IN ATOMICALLY PUBLISHED TARGET
```

No source row may be skipped, repaired, regenerated, or substituted. No partial target directory, incomplete JSONL, partial summary, resume metadata, or selective result is published.

## 15. Minimal implementation surface

The prospective successor has eight core implementation files:

| # | File under `aligned_evaluator_v3/` | Necessity |
|---:|---|---|
| 1 | `run_generation_model_formal_comparison_aligned_evaluator_v3.py` | Unchanged evaluator core plus authority/source/offline/derived/atomic orchestration. |
| 2 | `generation_model_formal_comparison_aligned_evaluator_contract_v3.md` | Normative successor and offline contracts. |
| 3 | `generation_model_formal_comparison_aligned_evaluator_finite_safety_policy_v3.json` | Semantically exact v2 nine-template policy, version-bound to successor. |
| 4 | `generation_model_formal_comparison_aligned_evaluator_conformance_cases_v3.jsonl` | Semantically exact AE01–AE32 suite. |
| 5 | `generation_model_formal_comparison_aligned_evaluator_diagnostic_reference_v1.json` | Required machine-readable, hash-bound Layer C-only reference. |
| 6 | `generation_model_formal_comparison_aligned_evaluator_offline_entry_conformance_cases_v1.jsonl` | Required authority/source/raw/atomic/exactly-once tests, separate from frozen core 32. |
| 7 | `generation_model_formal_comparison_aligned_evaluator_package_binding_candidate_v3.json` | Immutable binding candidate; excludes the later report. |
| 8 | `generation_model_formal_comparison_aligned_evaluator_implementation_report_v3.md` | Post-conformance evidence and stop point. |

```text
SUCCESSOR_CORE_IMPLEMENTATION_FILE_COUNT = 8
```

Files 5 and 6 are the only additions beyond the corrected six-file evaluator package. File 5 is required to bind diagnostic provenance without embedding hidden data in code. File 6 is required to validate the new positive/negative offline surface without changing AE01–AE32. No other implementation/governance file is justified.

After implementation, separately authorized downstream materials are exactly:

```text
aligned_evaluator_v3_independent_approval_attestation.json
aligned_evaluator_v3_preauthorization_seal.json
aligned_evaluator_v3_frozen108_release.json
```

After release, the runtime creates one non-formal release claim and, on success, one target directory containing exactly two formal output files.

## 16. Conformance additions needed for the offline path

AE01–AE32 remain unchanged and must still pass 32/32 using the same `_evaluate_core`. A separate candidate-bound offline suite contains exactly 16 model-independent cases:

| Case | Required result |
|---|---|
| `OE01` | Fully authorized synthetic 108-record source executes through the same public offline entry/core and atomically publishes 108 valid rows plus summary. |
| `OE02` | Attestation closed-schema/material-hash mismatch -> fail before source/output. |
| `OE03` | Attestation scope, approval status, or independence mismatch -> fail before source/output. |
| `OE04` | Seal candidate/report/attestation/material mismatch -> fail before source/output. |
| `OE05` | Seal incorrectly claims offline authorization -> fail closed. |
| `OE06` | Release seal/runner/source hash or prohibition mismatch -> fail before output. |
| `OE07` | Target output exists, is a symlink, overlaps source, or is non-absolute -> fail before claim. |
| `OE08` | Existing release claim -> `RELEASE_ALREADY_CONSUMED`; no evaluation. |
| `OE09` | Schedule missing/duplicate/reordered/extra row or record-chain break -> fail before claim. |
| `OE10` | Raw-index count/path/duplicate/mapping/hash mismatch -> fail before claim. |
| `OE11` | Raw provider content does not equal source `parsed_response` -> fail before claim. |
| `OE12` | Diagnostic source/reference hash or 12-row projection mismatch -> fail before claim. |
| `OE13` | Injected evaluator exception after claim -> target absent, claim retained, no resumable result. |
| `OE14` | Staged derived row/hash-chain tamper -> target absent; no partial formal result. |
| `OE15` | Staged summary/count/file-hash tamper -> target absent; no partial formal result. |
| `OE16` | Successful atomic publish followed by second invocation -> first target complete, second call fails as already consumed. |

The offline conformance harness builds deterministic synthetic authority/source/raw fixtures only inside an isolated temporary package tree. It calls the copied package's no-argument public `run_frozen108_offline_guarded()`; it supplies no public override. Synthetic attestation/seal/release files are test fixtures, not approval of the real candidate and are deleted with the temporary tree.

The synthetic positive fixture contains exactly 108 deterministic source records and raw envelopes generated from a candidate-bound fixture specification, so it exercises exact count/order, record chain, raw hash, parsed identity, derived chain, summary, release claim, and atomic publish. Its expected output hashes are frozen in OE01 before formal source use.

The successor implementation report may claim readiness only if:

```text
core conformance = 32/32 PASS
offline conformance = 16/16 PASS
negative authority/source/raw/atomic cases = PASS
determinism = PASS
predecessor v2 semantic-core equivalence = PASS
v1/v2/source preservation = PASS
frozen108 evaluation = NO
```

No real attestation, seal, release, release claim, or derived result is created during successor implementation conformance.

## 17. Stop conditions

Stop implementation/review without approval if any condition holds:

- v2 or any frozen artifact would be modified;
- successor `_evaluate_core`, Layer A/B/C, policy registry, diagnostic taxonomy, or AE01–AE32 semantics differ from v2;
- authority schemas accept unknown fields, self-approval, hash overrides, or broader scopes;
- candidate binds its post-conformance report or is mutated after creation;
- attestation is authored by the implementer or authorizes offline evaluation;
- seal is embedded in candidate/attestation or claims release authorization;
- release does not bind one exact seal, source, absolute target, 108 rows, and one pass;
- public offline entry accepts any material/source/output override;
- all 108 source/raw/reference inputs are not prevalidated before evaluation;
- raw content and source `parsed_response` are not exact JSON-value matches;
- diagnostic reference can affect Layer A, BLOCK, PASS, score, rank, or selection;
- schedule indices are not exactly `1..108` once each;
- release claim is not exclusive/durable or a failed run can resume/reuse the release;
- staged records/summary are not completely revalidated before atomic publish;
- any failure can expose a partial formal target;
- any API/network, secret read, `FORMAL_TEST`, manual scoring, ranking, model selection, KB, embedding, or retrieval is introduced.

After successor implementation and 48/48 synthetic conformance, stop for independent GPT implementation review. After attestation, stop for detached seal. After seal, stop for a separate frozen108-specific release. None of these readiness points implicitly authorizes the next.

## 18. Readiness decision

This plan defines a complete positive offline path with closed independent authority materials, exact source/raw/parsed-response prevalidation, a candidate-bound non-authoritative diagnostic reference, unchanged private evaluator core use, exactly-once release consumption, 108-row derived chain, audit-only summary, and atomic no-partial publication.

```text
V2_OFFLINE_ENTRY_IMPLEMENTED = NO
PATCH_ALIGNED_EVALUATOR_V2 = NO
NEW_SUCCESSOR_VERSION_REQUIRED = YES

ATTESTATION_SCHEMA_DEFINED = YES
SEAL_SCHEMA_DEFINED = YES
FROZEN108_RELEASE_SCHEMA_DEFINED = YES

POSITIVE_OFFLINE_PATH_DEFINED = YES
SOURCE_108_PREVALIDATION_DEFINED = YES
DIAGNOSTIC_REFERENCE_DEFINED = YES
DERIVED_RECORD_CHAIN_DEFINED = YES
ATOMIC_PUBLICATION_DEFINED = YES
NO_PARTIAL_RESULT_DEFINED = YES

V2_MODIFICATION_AUTHORIZED = NO
FROZEN108_REEVALUATION_AUTHORIZED = NO
MANUAL_SCORING_AUTHORIZED = NO
MODEL_SELECTION_AUTHORIZED = NO

NEXT_READINESS = READY_FOR_BOUNDED_ALIGNED_EVALUATOR_OFFLINE_ENTRY_SUCCESSOR_IMPLEMENTATION_ONLY
```
