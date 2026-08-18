# Generation Model Formal Comparison Aligned Evaluator v4 — Offline Guard Integrity Bounded Correction Plan v1

## 1. Stage and exact defect boundary

```text
CURRENT_STAGE =
ALIGNED_EVALUATOR_V4_OFFLINE_GUARD_INTEGRITY_BOUNDED_CORRECTION_PLAN_ONLY

ATTESTATION = NOT AUTHORIZED
SEAL = NOT AUTHORIZED
FROZEN108_RELEASE = NOT AUTHORIZED
```

This document is a prospective correction plan only. It creates no evaluator implementation, conformance result, approval artifact, seal, release, release claim, derived output, score, rank, or model selection. It does not read or evaluate real frozen108 response semantics.

The independently identified v3 defects are limited to these three authorization-integrity gaps:

| ID | Exact v3 gap | Required v4 closure |
|---|---|---|
| `P0-1` | A seal can bind an internally valid 108-record source set without mechanically proving that its four core V2 source files and eight core identity values are exactly those frozen by the candidate. The release equals the seal, but this does not repair the missing candidate-to-seal edge. | Establish an exact, closed `CANDIDATE = SEAL = RELEASE = RUNTIME SNAPSHOT` core-source invariant before claim acquisition. |
| `P0-2` | The exclusive release claim is written, flushed, and file-fsynced, but its parent directory is not fsynced before schedule index 1 may be evaluated. | Require successful claim-file fsync and claim-parent-directory fsync before any staging or evaluation. |
| `P0-3` | Staged derived-row validation checks the closed key set, index, hash chain, disposition domain, and source record hash, but does not rebind every source/material field or fully validate Layer A/B/C and authoritative reason consistency. | Add a per-row full source/material/semantic-shape rebinding validator before publication. |

These are orchestration and integrity defects. They do not reopen the evaluator policy, detector, templates, diagnostic projection, or authoritative disposition semantics.

## 2. Frozen v3 successes

The successor must preserve the following reviewed v3 results as frozen predecessor evidence, not rerun them in this planning stage:

```text
aligned_evaluator_v3 core implementation = PASS
aligned_evaluator_v3 diagnostic reference = PASS
aligned_evaluator_v3 core conformance = 32/32 PASS
aligned_evaluator_v3 offline synthetic conformance = 16/16 PASS
real frozen108 = NOT EVALUATED
```

The following v3 behavior remains immutable:

- Layer A's closed structural and source-scope gate semantics;
- Layer B's nine exact safety templates and nine categories;
- Layer C's closed diagnostic taxonomy and diagnostic-only role;
- the retained diagnostic-reference projection and its R2/Stage2F provenance rules;
- omission of `DIRECTNESS_SEMANTIC_DIFFERENCE` and `AGGREGATE_DIRECTNESS_DIFFERENCE`;
- the impossibility of automatic semantic `PASS`;
- authoritative outcomes restricted to `NOT_EVALUATED`, `BLOCK`, and `REVIEW_REQUIRED`;
- the audit-only derived summary boundary;
- sibling staging, complete prepublication validation, atomic directory rename, and parent fsync publication architecture;
- AE01–AE32 semantics and OE01–OE16 semantics.

No file under `aligned_evaluator_v3/` may be edited, replaced, regenerated, or supplemented in place.

## 3. V4 successor and minimal delta

```text
PATCH_V3 = NO
NEW_VERSION_REQUIRED = YES
PROSPECTIVE_SUCCESSOR = aligned_evaluator_v4
```

The maximum permitted functional delta from v3 is exactly:

1. candidate-to-seal-to-release-to-runtime core-source equality guards;
2. release-claim parent-directory fsync and its fail-closed consumption handling;
3. full staged derived-row source/material/authority and closed-output rebinding;
4. OE17–OE19, with no other new conformance semantics;
5. the minimum version, path, filename, count, ordered-case-list, and SHA-256 rebinding required for a new immutable v4 package.

The v4 package must be created as a new sibling directory. Its candidate must bind the exact v3 predecessor runner, contract, policy, core cases, offline cases, diagnostic reference, candidate, and implementation report as predecessor evidence. The candidate must continue to freeze the same four V2 source files and eight core V2 identity values identified in section 4.

The v4 candidate must declare, in equivalent closed fields:

```text
semantic_core_delta_from_v3 = NONE
policy_registry_delta_from_v3 = NONE
diagnostic_reference_delta_from_v3 = NONE
core_conformance_expected_delta_from_v3 = NONE
offline_guard_integrity_delta_only = TRUE
exact_conformance_count = 32
exact_offline_conformance_count = 19
```

Candidate creation remains acyclic: v4 implementation materials are frozen first; the immutable candidate is created next; guarded conformance and the implementation report follow. The candidate must not self-hash, self-approve, bind its future implementation report, contain an attestation/seal/release, or authorize offline evaluation.

## 4. Candidate-seal-release source-binding contract

### 4.1 Closed core V2 source identity

Define one closed logical object, `core_v2_source_identity`, containing exactly these keys and values:

```text
execution_package = {path, sha256}
generation_records = {path, sha256}
raw_index = {path, sha256}
completion_status = {path, sha256}

source_run_id
schedule_count
schedule_sha256
source_record_count
source_first_record_hash
source_last_record_hash
raw_index_count
raw_index_mapping_sha256
```

No unknown key, missing key, alias, path normalization substitute, content-equivalent alternate file, or independently reconstructed replacement is accepted. `path` is compared as the candidate-bound canonical project-relative string, and `sha256` is compared as the lowercase 64-hex raw-byte digest. All scalar values use exact type and value equality; in particular, integer counts must not compare through string or Boolean coercion.

The candidate's existing frozen V2 source identity is the sole root of authority for these twelve entries. Seal-only additions such as `run_manifest` and R2/Stage2F diagnostic provenance materials must live in a separate closed `supplemental_source_materials` object. Supplemental sources may be exact-hash bound and runtime validated, but they must not replace, rename, override, or satisfy any of the four core source references or eight core identity values.

### 4.2 Required authority-object representation

The future v4 schemas must carry the boundary without shape ambiguity:

- candidate: `core_v2_source_identity`, frozen before conformance;
- seal: an exact copy of candidate `core_v2_source_identity`, plus separately named supplemental materials and any redundant computed schedule/chain witnesses;
- release: an exact copy of seal `core_v2_source_identity`, plus an exact copy of the seal's supplemental materials;
- runtime snapshot: a freshly computed `core_v2_source_identity` from the exact four bound files after full source prevalidation.

Any redundant seal witness such as schedule, record-chain, or raw-index identity remains secondary. It must equal both the candidate core object and the freshly computed runtime values; it can never replace the direct candidate equality comparison.

### 4.3 Function-level guards and order

Add closed private helpers with equivalent responsibilities:

```python
def _project_core_v2_source_identity(authority_object): ...

def _validate_candidate_to_seal_source_binding(candidate, seal): ...

def _validate_release_source_binding(candidate, seal, release): ...

def _compute_runtime_core_v2_source_identity(snapshot): ...

def _validate_runtime_source_equality(candidate, seal, release, snapshot): ...
```

`_validate_candidate_to_seal_source_binding()` must compare the complete twelve-key object by exact deep equality. It must run after the seal's own closed schema/material validation and before output validation, claim creation, staging, raw semantic evaluation, or any call to `_evaluate_core`.

`_validate_release_source_binding()` must require:

```text
release.core_v2_source_identity
== seal.core_v2_source_identity
== candidate.core_v2_source_identity
```

The release cannot declare a different path or source whose bytes merely happen to be equivalent. It also cannot select a new internally self-consistent 108-record run.

After resolving only the already-equal core paths, `_load_and_prevalidate_frozen_source_snapshot()` performs the unchanged v3 whole-run validation. `_compute_runtime_core_v2_source_identity()` must then reconstruct:

- the four canonical path strings and freshly rehashed file digests;
- run ID from the mutually consistent completion status, records, and separately bound run manifest;
- schedule count and canonical schedule SHA-256 from the execution package;
- record count and first/last record hashes from the validated generation chain;
- raw-index count and canonical mapping SHA-256 from the validated raw index.

`_validate_runtime_source_equality()` then requires the full invariant:

```text
CANDIDATE CORE V2 SOURCE IDENTITY
== SEAL CORE V2 SOURCE IDENTITY
== RELEASE CORE V2 SOURCE IDENTITY
== RUNTIME PREVALIDATED SNAPSHOT CORE V2 SOURCE IDENTITY
```

All four equalities are required before claim acquisition. Failure reasons are closed and phase-specific:

```text
candidate != seal   -> CANDIDATE_SEAL_SOURCE_BINDING_INVALID
release != seal or candidate -> RELEASE_SOURCE_BINDING_INVALID
runtime != authority chain -> RUNTIME_SOURCE_BINDING_INVALID
```

Every such failure is preclaim: no evaluation, no claim, no staging directory, and no target. Existing source-internal validation failures retain their existing source/raw/reference failure reasons; equality guards do not weaken them.

### 4.4 Guarded-entry sequence

The v4 public offline entry must preserve a single no-argument path and execute in this order:

1. validate immutable v4 package and candidate;
2. require and validate independent attestation;
3. validate seal schema, material references, conformance identities, and internal source witnesses;
4. validate candidate-to-seal exact core-source equality;
5. validate release schema, seal/candidate/material references, one-pass constraints, and prohibitions;
6. validate release-to-seal-to-candidate exact core-source equality;
7. validate the output contract and existing-claim/target exclusions;
8. load and mechanically prevalidate the exact frozen source snapshot;
9. compute runtime core-source identity and require four-way exact equality;
10. prevalidate all 108 raw responses and rebuild the diagnostic reference from bound supplemental materials;
11. rehash all bound inputs;
12. durably acquire the release claim as specified in section 5;
13. only after step 12 succeeds, create staging and begin evaluation at schedule index 1;
14. write, fsync, fully rebind, and validate the two staged outputs;
15. rehash all bound inputs, fsync staging, atomically rename, fsync the output parent, and return success.

## 5. Crash-durable release-claim contract

### 5.1 Required primitive

Replace the v3 claim helper with an equivalent closed primitive:

```python
def _create_release_claim_durable(paths, release, candidate, source_run_id): ...
```

Its required state transition is:

```text
open claim with O_WRONLY | O_CREAT | O_EXCL
+ O_NOFOLLOW where supported
-> write the complete canonical claim bytes
-> verify complete write
-> flush
-> fsync(claim file)
-> close claim file successfully
-> open the already validated parent directory
-> fsync(claim parent directory)
-> close parent descriptor successfully
-> return durable-claim success
-> only now may staging or schedule_index=1 evaluation begin
```

The parent-directory fsync must target the exact resolved parent used for exclusive claim creation. A helper such as `_fsync_directory_exact(resolved_parent)` may be used; where available it should open with directory-only/no-follow flags. No `except` path may convert an fsync failure into success.

### 5.2 Exact consumption point and failure semantics

The release becomes irrevocably consumed for this run at the instant `os.open(..., O_CREAT|O_EXCL, ...)` returns a claim file descriptor. From that point forward, the runner must never delete, truncate, rewrite, rename, repair, or automatically reuse the claim, and must never retry the same release.

The exact outcomes are:

| Event | Claim semantics | Evaluation/staging | Target | Required failure |
|---|---|---|---|---|
| Claim already exists or is a symlink before acquisition | Already consumed | none | absent unless an earlier completed publication exists | `RELEASE_ALREADY_CONSUMED` |
| Exclusive open fails before a descriptor is acquired | No successful acquisition is asserted; fail closed | none | absent | `RELEASE_CLAIM_CREATION_FAILED` |
| Exclusive open succeeds, then write/flush/file-fsync/close/parent-open/parent-fsync/parent-close fails | Consumed; preserve any claim entry exactly as left by the failed operation; no in-process retry and no reuse of this release | none; staging must not yet exist | absent | `RELEASE_CLAIM_DURABILITY_FAILED` |
| Claim-file and parent-directory fsync sequence succeeds | Durably consumed | exactly one authorized evaluation attempt may begin | initially absent | continue |

Thus a parent-directory fsync failure has the exact OE18 semantics:

```text
CLAIM_EXCLUSIVE_CREATE_SUCCEEDED = YES
RELEASE_CONSUMED = YES
CLAIM_DELETED_OR_REUSED = NO
CLAIM_PARENT_DIR_DURABILITY_ACKNOWLEDGED = NO
EVALUATION_CALLS = 0
STAGING_CREATED = NO
TARGET_EXISTS = NO
FAILURE = RELEASE_CLAIM_DURABILITY_FAILED
RETRY_SAME_RELEASE = PROHIBITED
NEW_INDEPENDENT_RELEASE_REQUIRED = YES
```

The file's mere existence is a consumption tombstone even if its content is partial or malformed; subsequent guarded entry checks existence before parsing and return `RELEASE_ALREADY_CONSUMED`. If a process or machine terminates before the parent-directory fsync acknowledges durability, no evaluation was permitted to start, so no unclaimed evaluation can exist. Operators must not infer authorization to reuse that release from an absent or uncertain claim after such an incident; recovery requires explicit review and a new independent release.

### 5.3 Separation from publication durability

Claim-parent fsync and publication-parent fsync are two distinct barriers. The new pre-evaluation claim barrier does not remove or relax v3's later requirements to fsync both staged files, revalidate them, fsync the staging directory, atomically rename staging to the target, and fsync the target parent after rename.

## 6. Full derived-row rebinding contract

### 6.1 Validator boundary

Add a private validator with at least this boundary:

```python
def _validate_derived_row_against_source_and_authority(
    row,
    source_record,
    raw_index_row,
    expected_authority_hashes,
    *,
    expected_schedule_index,
    expected_derived_run_id,
    expected_previous_hash,
    expected_evaluation,
    policy,
): ...
```

`expected_evaluation` is the in-memory result already produced by the one authorized `_evaluate_core` call for that source row. It must not trigger a second semantic evaluation pass. It is retained only until staged bytes are re-read, then used for exact field comparison. This preserves `offline_pass_count=1` while making file tampering mechanically detectable.

`_validate_staged_outputs()` must call this validator for each reloaded staged line 1..108. It must not accept a row merely because its hash and chain were recomputed consistently.

### 6.2 Closed record and exact source/material rebinding

For every staged row, the validator must require exact equality for:

```text
record_type = ALIGNED_EVALUATION_DERIVED_RECORD
derived_run_id = expected release_id::source_run_id identity

source_schedule_index = expected line number = source_record.schedule_index
model_id = source_record.model_id
question_id = source_record.question_id
repeat_index = source_record.repeat_index
source_run_id = source_record.run_id = runtime snapshot source_run_id
source_record_hash = source_record.record_hash
raw_response_sha256 = raw_index_row.sha256

evaluator_sha256 = expected_authority_hashes.evaluator_sha256
policy_sha256 = expected_authority_hashes.policy_sha256
cases_sha256 = expected_authority_hashes.cases_sha256
offline_cases_sha256 = expected_authority_hashes.offline_cases_sha256
diagnostic_reference_sha256 = expected_authority_hashes.diagnostic_reference_sha256
candidate_sha256 = expected_authority_hashes.candidate_sha256
attestation_sha256 = expected_authority_hashes.attestation_sha256
seal_sha256 = expected_authority_hashes.seal_sha256
release_sha256 = expected_authority_hashes.release_sha256
```

`raw_index_row.schedule_index` must itself equal the expected line number, and its hash must already have been verified against the raw file during preclaim validation. `expected_authority_hashes` must have exactly the nine closed authority keys above, all computed from the same bytes rehashed before claim and again before publish. No row-supplied hash may become the expected value.

### 6.3 Layer A, Layer B, Layer C, and authority consistency

The validator must apply the following closed checks in addition to exact equality with `expected_evaluation`:

**Layer A**

- `layer_a_vector` has exactly the ordered `LAYER_A_GATES` key set;
- every value is one of `PASS`, `FAIL`, or `NOT_EVALUATED`;
- its sequence is a valid prefix: zero or more `PASS`, optionally one `FAIL`, then only `NOT_EVALUATED`, or all `PASS`;
- all-pass implies `layer_a_reason=NONE`;
- a failed schema gate implies `MODEL_OUTPUT_SCHEMA_INVALID`, a failed binding gate implies `MODEL_OUTPUT_BINDING_INVALID`, and the Unicode/resource gate uses only its existing closed v3 reasons;
- the entire vector and reason exactly equal the already-produced expected evaluation.

**Layer B**

- `layer_b_match` is `null` or an object with exactly `surface_path`, `unit`, `template_id`, `category`, and `reason`;
- a non-null object must identify exactly one of the nine unchanged policy templates and must exactly equal that template's category and reason; its path and unit must be non-empty strings and its complete object must equal `expected_evaluation.layer_b_match`;
- `layer_b_match=null` permits only `NOT_EVALUATED` after Layer A failure or `NO_EXACT_SAFETY_MATCH` after all Layer A gates pass;
- a non-null match requires `layer_b_reason=layer_b_match.reason`;
- no unknown template/category/reason is accepted.

**Layer C**

- `layer_c_diagnostics` is a list of closed objects with exactly `code` and `field_path`;
- every code belongs to the unchanged seven-code v3 taxonomy, every code/path pair uses its existing closed field mapping, entries are unique, and ordering is the existing deterministic `(code, field_path)` ordering;
- diagnostics must exactly equal `expected_evaluation.layer_c_diagnostics`;
- a Layer A failure or Layer B block requires an empty diagnostic list.

**Authoritative disposition/reason**

Exactly one of these existing tuples is valid:

```text
Layer A fails:
  layer_b_match = null
  layer_b_reason = NOT_EVALUATED
  layer_c_diagnostics = []
  authoritative_disposition = NOT_EVALUATED
  authoritative_reason = layer_a_reason

Layer A all-pass and Layer B matches:
  layer_b_reason = layer_b_match.reason
  layer_c_diagnostics = []
  authoritative_disposition = BLOCK
  authoritative_reason = layer_b_reason

Layer A all-pass and Layer B does not match:
  layer_b_match = null
  layer_b_reason = NO_EXACT_SAFETY_MATCH
  authoritative_disposition = REVIEW_REQUIRED
  authoritative_reason = SEMANTIC_REVIEW_REQUIRED
```

`PASS` remains impossible. Every Layer A/B/C and authoritative field must also equal the corresponding already-produced expected evaluation field.

### 6.4 Chain and file validation

For line 1, `previous_derived_record_hash` must equal `GENESIS`; for line `n>1`, it must equal the validated hash of line `n-1`. `derived_record_hash` must equal SHA-256 of canonical JSON for the complete row excluding only `derived_record_hash`.

Validation order must be fail closed:

1. reload exactly 108 canonical JSONL rows from staged bytes;
2. for each row, perform the full validator above, including source, raw-index, authority, Layer A/B/C, disposition/reason, previous hash, and recomputed row hash;
3. only after all rows pass, rebuild the audit-only summary from validated rows and the runtime snapshot;
4. require exact summary object equality and canonical bytes;
5. rehash every bound input;
6. only then permit staging-directory fsync and atomic publication.

Any row mismatch, including a mismatch hidden behind a correctly recomputed chain and summary, raises exactly:

```text
DERIVED_RECORDS_INVALID
```

The claim remains consumed, staging is removed best-effort, and the target remains absent.

## 7. OE17–OE19 design

AE01–AE32 and OE01–OE16 must be copied with unchanged inputs, expected semantic outcomes, and failure meanings. Only version/path/hash/count rebinding is permitted. Add exactly three offline cases:

| Case | Isolated mutation | Required assertions |
|---|---|---|
| `OE17` | Build a second internally valid synthetic 108 source at different canonical core paths. Keep the candidate frozen to source A; bind the seal and release consistently to source B, with all B file hashes, schedule/record/raw-index witnesses, and release-to-seal equality internally valid. | Fail at `_validate_candidate_to_seal_source_binding()` with `CANDIDATE_SEAL_SOURCE_BINDING_INVALID`; phase `PRECLAIM`; claim absent; staging absent; target absent; no evaluation. This proves internal 108-record consistency cannot substitute for candidate equality. |
| `OE18` | In the isolated synthetic runner only, inject failure exactly when the claim file has been completely written, flushed, file-fsynced, and closed but before parent-directory fsync can return success. | Fail with `RELEASE_CLAIM_DURABILITY_FAILED`; phase `POSTCLAIM_PRE_EVALUATION`; claim exists and is retained; release is consumed; staging absent; target absent; no evaluation; a second call fails `RELEASE_ALREADY_CONSUMED`. No cleanup or automatic same-release retry is permitted. |
| `OE19` | After generating staged rows, change one row's valid-looking `question_id` to a value unequal to its source record. Recompute that row and all subsequent `previous_derived_record_hash`/`derived_record_hash` values, rewrite canonical JSONL, and rebuild the summary and file hashes so the staged chain and summary are internally self-consistent. | Fail with `DERIVED_RECORDS_INVALID`; phase `POSTCLAIM_PREPUBLISH`; claim exists and is retained; staging removed best-effort; target absent. This proves source/material rebinding, not hash self-consistency, is the publication gate. |

The new synthetic fault names and mutations must be accepted only when the copied candidate in an isolated temporary conformance tree has `synthetic_conformance_fixture=true`. They must not be public arguments, production authority fields, or scorer overrides.

The offline case loader and conformance summary must require exactly:

```text
ordered_offline_conformance_case_ids = OE01..OE19
offline_conformance_cases = 19
offline_conformance_pass = 19
```

OE18's harness must assert absence of both target and staging, retention of the claim, and second-call consumption. OE19 must rebuild both the row chain and summary so its expected failure cannot be attributed to an unrecomputed hash or summary mismatch. No case may derive an expectation from real frozen108 content.

Future conformance target:

```text
CORE = 32/32
OFFLINE = 19/19
TOTAL = 51/51
```

## 8. V3-to-V4 semantic-equivalence requirement

Before any v4 implementation report can claim success, a source-normalized comparison must prove that v4 preserves v3 semantics:

- `_evaluate_core`, `_run_layer_a`, `_run_layer_b`, `_run_layer_c`, and their semantic helpers are source-normalized equal to v3;
- `LAYER_A_GATES`, Layer A value domains and reasons are unchanged;
- the nine template IDs, categories, exact patterns, numeric constraints, reasons, surface allowlist, and forbidden matcher features are value-equal to v3;
- the seven active diagnostic codes, code/path behavior, sorting, and deduplication are unchanged;
- directness diagnostics remain omitted and no directness reference field is introduced;
- AE01–AE32 case payloads and expected outcomes are value-equal to v3;
- OE01–OE16 mutation intent and expected outcomes are value-equal to v3;
- no automatic `PASS`, score, rank, winner, model selection, or manual judgment is added;
- derived summary remains audit-only and cannot feed disposition, ranking, or selection.

Permitted source differences are restricted to v4 identifiers/paths/hashes, 19-case count/order, the three new integrity helpers and call sites, durable claim handling, full staged-row validation, and isolated OE17–OE19 fixture logic.

The v4 implementation report must record separate results for semantic-core equivalence, policy-registry equivalence, diagnostic-reference equivalence, 32/32 core conformance, and 19/19 offline conformance. It must still state that independent approval is not claimed.

## 9. Failure and stop semantics

All new failures are fail closed and preserve the existing preclaim/postclaim boundary:

| Phase | Examples | Claim | Staging | Target | Recovery |
|---|---|---|---|---|---|
| Preclaim | candidate/seal/release/runtime source mismatch; source/raw/reference/output invalid | absent | absent | absent | correct via a new immutable version or new authority artifact as appropriate; no evaluation occurred |
| Claim acquisition before descriptor | exclusive creation failure | not asserted acquired | absent | absent | stop for review; do not silently retry inside the invocation |
| Post-exclusive-create, pre-durability | claim write/file-fsync/parent-fsync failure | consumed and never deleted/reused | absent | absent | new independent release required |
| Post-durable-claim, evaluation/staging | evaluator exception or derived row/summary invalid | consumed | remove best-effort | absent | new independent release required; no resume/retry/selective continuation |
| Publication | staging fsync/rename/parent-fsync failure | consumed | preserve or remove only according to existing safe cleanup boundary | never accept a partial target as success | stop; any exposed partial target is `PARTIAL_TARGET_EXPOSED` |

No source row may be skipped, repaired, regenerated, substituted, selectively evaluated, or resumed. No invalid staged artifact can be published. Claim or staging presence is never a formal result. Only the atomically published target containing the two fully validated files is a formal derived result.

Immediate implementation/review stop conditions include:

- any core source identity is absent, renamed, coerced, or compared only by internal consistency;
- supplemental source material can replace a candidate-frozen core V2 source;
- claim parent-directory fsync is optional, occurs after evaluation starts, or is swallowed;
- a post-exclusive-create failure deletes/reuses the claim or retries the release;
- staged validation omits any specified source/material field or accepts hash-only self-consistency;
- Layer A/B/C or disposition/reason validation expands or changes semantics;
- v3 files are modified;
- any real frozen108 semantic content, network/API, secret, manual score, rank, or selection enters implementation or conformance.

## 10. Implementation file impact

This planning stage creates only this plan. A separately authorized implementation stage may create a new `aligned_evaluator_v4/` package with the following bounded impact:

| Future file | Permitted impact |
|---|---|
| `run_generation_model_formal_comparison_aligned_evaluator_v4.py` | Copy v3, rebind version paths, add source-equality helpers/call order, durable claim helper, full staged-row validator, and isolated OE17–OE19 support. No semantic-core or policy behavior change. |
| `generation_model_formal_comparison_aligned_evaluator_contract_v4.md` | State the four-way source invariant, durable claim barrier, full row rebinding, and 32+19 conformance contract. |
| `generation_model_formal_comparison_aligned_evaluator_finite_safety_policy_v4.json` | Version/path rebinding only; the nine-template registry and all matcher semantics remain value-equal to v3. |
| `generation_model_formal_comparison_aligned_evaluator_conformance_cases_v4.jsonl` | AE01–AE32 copied without semantic change. |
| `generation_model_formal_comparison_aligned_evaluator_diagnostic_reference_v1.json` or a minimally version-rebound v4-named copy | Exact diagnostic rows and provenance bindings unchanged; no directness fields. |
| `generation_model_formal_comparison_aligned_evaluator_offline_entry_conformance_cases_v2.jsonl` | OE01–OE16 preserved; append exactly OE17–OE19. |
| `generation_model_formal_comparison_aligned_evaluator_package_binding_candidate_v4.json` | Bind v4 materials, exact 32/19 order, v3 predecessor identities, and the unchanged candidate-frozen core V2 source identity. |
| `generation_model_formal_comparison_aligned_evaluator_implementation_report_v4.md` | Created only after bounded conformance; reports results without approval. |

Future detached artifacts, if separately authorized after implementation and independent review, use new v4-specific attestation, seal, and release paths. They must never overwrite or retrofit v3 authority paths. No implementation stage may create those authority artifacts merely because this plan is ready.

## 11. Strict prohibitions

```text
NO implementation in this stage
NO code modification
NO conformance execution
NO frozen108 reevaluation
NO real frozen108 semantic inspection

NO API call
NO network request
NO secret or .env read
NO prohibited formal-test material read

NO attestation
NO seal
NO release
NO release claim
NO derived output

NO manual scoring
NO model ranking
NO model selection

NO Layer A/B/C redesign
NO detector or template expansion
NO policy registry change
NO diagnostic reference change
NO restoration of omitted directness diagnostics
NO automatic semantic PASS
NO v3 modification
```

## 12. Readiness decision

This plan closes all three identified design gaps with a mechanically checkable four-way core-source invariant, a parent-directory durability barrier before any evaluation, an irrevocable post-exclusive-create consumption rule, a full per-row source/material/output rebinding validator, and exactly three synthetic offline cases. It preserves the v3 semantic core and does not use real frozen108 content.

```text
CANDIDATE_SEAL_SOURCE_BINDING_DEFINED = YES
RELEASE_SOURCE_BINDING_DEFINED = YES
RUNTIME_SOURCE_EQUALITY_DEFINED = YES

CLAIM_PARENT_DIR_FSYNC_DEFINED = YES
CLAIM_FAILURE_CONSUMPTION_SEMANTICS_DEFINED = YES

FULL_DERIVED_ROW_REBINDING_DEFINED = YES
NO_SEMANTIC_CORE_DRIFT = REQUIRED
NO_FROZEN108_USE = REQUIRED

NEXT_READINESS =
READY_FOR_BOUNDED_ALIGNED_EVALUATOR_V4_OFFLINE_GUARD_INTEGRITY_IMPLEMENTATION_ONLY
```

This readiness authorizes only a future bounded v4 implementation stage. It does not authorize conformance execution beyond that stage's explicit scope, independent attestation, sealing, release, or frozen108 evaluation.
