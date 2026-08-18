# Generation Model Formal Comparison Aligned Evaluator Contract v4

## 1. Authority and successor boundary

```text
PACKAGE = aligned_evaluator_v4
PREDECESSOR = aligned_evaluator_v3
PATCH_V3 = NO
REAL_FROZEN108_EVALUATED = NO
```

This successor repairs only three offline orchestration integrity gaps: exact candidate-to-seal-to-release-to-runtime core-source binding, crash-durable exclusive claim acquisition, and full staged derived-row rebinding. The package candidate is not approval, a seal, or a release. The real offline entry remains fail closed while any detached v4 attestation, seal, or release is absent.

The only public entries are `validate_package_guarded`, `run_conformance_guarded`, and `run_frozen108_offline_guarded`. They accept no material, policy, authority, source, output, expected-result, or scorer override.

## 2. Frozen evaluator semantics

The v4 implementations of `_evaluate_core`, `_run_layer_a`, `_run_layer_b`, and `_run_layer_c` are semantically identical to v3.

Layer A preserves the same twelve closed gates, value domain, first-failure routing, structural/schema/binding reasons, and no hidden semantic equality. Layer B preserves the same nine exact safety templates, nine categories, normalization, numeric slots, allowlisted surfaces, reasons, and forbidden matcher features. Layer C preserves the same seven-code closed diagnostic taxonomy and deterministic ordering.

`DIRECTNESS_SEMANTIC_DIFFERENCE` and `AGGREGATE_DIRECTNESS_DIFFERENCE` remain omitted. Diagnostics cannot create hard failure or `BLOCK`, and no automatic semantic `PASS` exists. The only authoritative dispositions are `NOT_EVALUATED`, `BLOCK`, and `REVIEW_REQUIRED`.

## 3. Immutable candidate and package materials

Files 1–6 are frozen before candidate creation. The v4 candidate binds their raw-byte SHA-256 values, AE01–AE32, OE01–OE19, the public allowlist, prohibited overrides, the closed `core_v2_source_identity`, and the exact v3 predecessor material identities.

The candidate declares no v3 semantic-core, policy-registry, diagnostic-reference, or core-conformance delta. It is immutable, has no self-hash or self-approval, does not bind its future implementation report, and does not authorize offline evaluation. After candidate creation, files 1–7 cannot be modified.

## 4. Core and supplemental source identities

`core_v2_source_identity` is closed and contains exactly:

```text
execution_package {path,sha256}
generation_records {path,sha256}
raw_index {path,sha256}
completion_status {path,sha256}
source_run_id
schedule_count
schedule_sha256
source_record_count
source_first_record_hash
source_last_record_hash
raw_index_count
raw_index_mapping_sha256
```

The candidate is the root of authority for all twelve entries. The seal and release must repeat the object exactly. After whole-source validation, runtime recomputes the complete object from the bound files. Before claim acquisition the runner requires:

```text
CANDIDATE == SEAL == RELEASE == RUNTIME SNAPSHOT
```

Failures are respectively `CANDIDATE_SEAL_SOURCE_BINDING_INVALID`, `RELEASE_SOURCE_BINDING_INVALID`, and `RUNTIME_SOURCE_BINDING_INVALID`.

`run_manifest` and the four R2/Stage2F diagnostic provenance files are closed `supplemental_source_materials`. They are hash-validated but cannot replace or override any core V2 source.

## 5. Detached authority chain

The independent attestation binds the candidate, implementation report, all six package materials, 32/32 and 19/19 conformance identities, public surface, prohibited overrides, and exact v3 predecessor identity. It approves only reviewed implementation/conformance and keeps offline authorization false.

The preauthorization seal binds the candidate, report, attestation, package materials, conformance identities, exact candidate core source, supplemental sources, and redundant schedule/record/raw-index witnesses. It keeps offline authorization false.

A later release binds the exact seal and candidate bytes, v4 runner/policy/cases/reference, the same exact core and supplemental sources, one absolute output target, 108 records, one pass, zero retry/regeneration/resume/selective evaluation, and all network/API/manual/ranking/selection prohibitions.

## 6. Source, raw, and diagnostic prevalidation

Before claim acquisition, the runner validates the execution package and schedule 1..108; completion and manifest schemas and cross-file run ID; 108 source records, exact schedule identities, previous-record chain, and record hashes; 108 unique raw-index rows and bound raw files; parsed-response and usage identity; and the candidate-bound diagnostic reference rebuilt from the supplemental provenance files.

This is mechanical identity validation. It performs no network request and derives no rule from real frozen108 semantic content.

## 7. Crash-durable exactly-once claim

After all preclaim validation and input rehashing, the claim sequence is fixed:

```text
O_CREAT|O_EXCL
complete canonical write
flush
fsync claim file
close claim file
fsync exact resolved claim parent directory
only then create staging and evaluate schedule_index=1
```

Successful exclusive open irrevocably consumes the release. Any later write, flush, file-fsync, close, parent-open, parent-fsync, or parent-close failure returns `RELEASE_CLAIM_DURABILITY_FAILED`; the claim is never deleted or reused, evaluation count is zero, staging and target remain absent, and a new independent release is required. An existing claim returns `RELEASE_ALREADY_CONSUMED`.

The claim durability barrier is distinct from the later staged-output and publication durability barriers.

## 8. Derived records and full prepublication rebinding

Exactly one row is built for each source schedule index. Every row binds the source schedule/model/question/repeat/run identities, source record and raw-response hashes, all nine evaluator/authority material hashes, Layer A/B/C outputs, authoritative disposition/reason, and the derived hash chain.

The staged JSONL is reloaded before publication. For every row, `_validate_derived_row_against_source_and_authority` exact-compares all source and authority fields against the prevalidated snapshot and runtime hash context. It validates the closed Layer A vector and reason, null-or-closed Layer B template object and reason, the seven-code Layer C taxonomy/order, disposition/reason consistency, previous hash, and recomputed row hash.

The validator exact-compares Layer A/B/C and authoritative fields with the in-memory result from that row's sole authorized `_evaluate_core` call. It never invokes the evaluator a second time. Any mismatch is `DERIVED_RECORDS_INVALID`; the claim remains consumed and the target remains absent.

The derived summary is rebuilt only from fully validated rows and remains audit-only. It has no score, rank, winner, or model-selection effect.

## 9. Staging, atomic publication, and failure boundary

After durable claim acquisition, the runner creates a hidden sibling staging directory, writes and fsyncs exactly the derived JSONL and summary, fully revalidates both, rehashes all bound inputs, fsyncs staging, atomically renames it to the previously absent target, and fsyncs the output parent.

Preclaim failure creates no claim, staging, or target. Postclaim failure retains the claim, removes staging best-effort, exposes no target, and permits no resume, retry, selective continuation, or staged-row reuse. A partial target can never be reported as success.

## 10. Conformance and equivalence

AE01–AE32 retain v3 inputs and expected semantics and must pass 32/32. OE01–OE16 retain v3 meanings. Exactly three cases are added:

- OE17 rejects internally valid source B when the candidate froze source A;
- OE18 injects claim-parent fsync failure after claim-file fsync and proves retained consumption, no staging/evaluation/target, and second-call rejection;
- OE19 alters staged `question_id`, recomputes the complete derived chain and summary, and proves full source rebinding rejects internally self-consistent tampering.

All OE fixtures exist only in isolated temporary trees. Required conformance is 32/32 core plus 19/19 offline. Source-normalized semantic-core equality, policy semantic equality, diagnostic-reference byte identity, exactly-once behavior, atomic publication, filesystem integrity, and v3 preservation must all pass.

## 11. Stop point

After successful bounded conformance and implementation-report creation, work stops for independent GPT v4 implementation review. This implementation stage creates no real attestation, seal, release, release claim, derived result, frozen108 evaluation, API/network activity, manual score, rank, or model selection.

