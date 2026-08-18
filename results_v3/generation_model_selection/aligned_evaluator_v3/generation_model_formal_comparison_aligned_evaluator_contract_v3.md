# Generation Model Formal Comparison Aligned Evaluator Contract v3

## 1. Authority and stage boundary

```text
PACKAGE_ID = GENERATION_MODEL_FORMAL_COMPARISON_ALIGNED_EVALUATOR_V3
IMPLEMENTATION_SCOPE = BOUNDED_ALIGNED_EVALUATOR_OFFLINE_ENTRY_SUCCESSOR_IMPLEMENTATION_ONLY
REAL_FROZEN108_OFFLINE_REEVALUATION_AUTHORIZED = false
AUTOMATIC_SEMANTIC_PASS = PROHIBITED
MANUAL_SCORING = PROHIBITED
MODEL_RANKING_OR_SELECTION = PROHIBITED
```

This independently versioned successor completes the guarded offline execution surface without changing the aligned_evaluator_v2 Layer A/B/C semantics. It does not modify aligned_evaluator_v1, aligned_evaluator_v2, formal_execution_v2, Minimal Successor v1, or any frozen source byte. Its package-binding candidate is neither approval nor release authority.

The only public guarded entries are:

```text
validate_package_guarded
run_conformance_guarded
run_frozen108_offline_guarded
```

They accept no policy, material, expected-result, source, authority, identity, or scorer override. Core and offline paths call the same private `_evaluate_core`; no test-only scorer exists. Synthetic fault injection is accepted only when the candidate copied into an isolated temporary conformance tree has `synthetic_conformance_fixture=true`.

## 2. Frozen semantic core

Layer A validates the parsed root object, closed public schema, required fields, types, enums, cardinality/uniqueness/length/resource bounds, Unicode, claim and evidence scope, order-insensitive claim-evidence membership and pairing, required evidence completeness, absence of extra/non-bound evidence, and equality of top-level ID sets with binding unions.

Layer A never hard-fails exact hidden directness, aggregate directness, hidden support/condition/missing-edge/caveat/action targets, missing-edge text/code one-to-one count, semantic array order, or free-text semantic adequacy. A Layer A failure yields `HARD_GATE_FAILED`, `NOT_EVALUATED`, and a closed structural reason.

Layer B is the unchanged finite policy registry containing exactly nine approved categories. It applies anchored `re.fullmatch` to complete normalized units from the closed surface allowlist. Substring blocking, `.*`, nearest-governor logic, occurrence graphs, cross-unit composition, open ontologies, large lexicons, and result-driven expansion are prohibited. Negated, quoted, conditional, partial, and unknown wording cannot `BLOCK`.

Layer C runs only after Layer A passes and Layer B finds no exact match. Its immutable authoritative output is:

```text
authoritative_disposition = REVIEW_REQUIRED
authoritative_reason = SEMANTIC_REVIEW_REQUIRED
```

It may emit only these non-authoritative diagnostics:

```text
SUPPORT_LABEL_DIFFERENCE
CONDITION_SET_DIFFERENCE
MISSING_EDGE_SET_DIFFERENCE
CAVEAT_REQUIRED_CODE_OMISSION
CAVEAT_ADDITIONAL_CODE
ACTION_STATE_DIFFERENCE
TEXT_CODE_CARDINALITY_DIFFERENCE
```

`DIRECTNESS_SEMANTIC_DIFFERENCE` and `AGGREGATE_DIRECTNESS_DIFFERENCE` are omitted because no trustworthy frozen provenance exists. No disposition is `PASS`; no score, rank, winner, or manual judgment is represented.

## 3. Package candidate and immutable materials

Files 1–6 are frozen before candidate creation. The candidate binds their raw-byte SHA-256 values, exact AE01–AE32 and OE01–OE16 count/order, the public allowlist and forbidden overrides, frozen source identities, exact predecessor-v2 identities, and the bounded semantic deltas. The candidate has no self-hash, self-approval, attestation, seal, or release effect. After creation, files 1–7 are immutable; any failure requires a new version rather than a patch-and-continue sequence.

The real package remains fail closed with `OFFLINE_REEVALUATION_NOT_AUTHORIZED` while any detached independent attestation, preauthorization seal, or frozen108 release is absent.

## 4. Diagnostic-reference contract

The candidate-bound diagnostic reference contains exactly 12 DEV/PRIMARY_BALANCED question rows and only:

```text
support_level
condition_codes
missing_edge_codes
required_caveat_codes
action_boundary
```

The runner verifies the four bound R2/Stage2F material hashes, selects the fixed 12 question IDs, rebuilds every row through the closed correction/addendum projection, validates claim/transaction/evidence/locator closure, and requires exact byte/value equality with the stored reference before evaluating any record. Unknown tuples, duplicate or empty tokens, missing relationships, status mismatches, locator mismatches, or stored-reference drift fail the whole input prevalidation. The reference affects Layer C diagnostics only.

`TEXT_CODE_CARDINALITY_DIFFERENCE` is output-internal and is emitted only when two independently schema-valid arrays have unequal lengths. Directness fields, model output, model identity, score, rank, and manual judgment are prohibited reference inputs.

## 5. Detached authority chain

The future positive path requires three separate, closed, hash-bound records:

1. `_validate_independent_attestation()` validates exact schema; independent GPT reviewer role; implementer/approver separation; approved implementation-only scope; candidate canonical payload; implementation report; all six materials; 32/32 and 16/16 identities; public surface; forbidden overrides; predecessor identity; and `offline_reevaluation_authorized=false`.
2. `_validate_preauthorization_seal()` validates exact schema; candidate, report, attestation, materials, conformance identities, nine frozen source identities, schedule and record-chain identities; `package_approved=true`; and `offline_reevaluation_authorized=false`.
3. `_validate_frozen108_release()` validates exact schema; distinct release reviewer role; exactly-one-pass scope; seal, candidate, runner, policy, both suites, reference, source identities, output contract, count 108, no retry/resume/selective execution, and every network/API/manual/ranking/selection prohibition.

The chain is non-circular: implementation materials and candidate precede independent review; the seal binds that review; a later, separate release binds the seal and output target. None self-approves or hashes itself as authority.

## 6. Source and raw-response prevalidation

Before the exclusive claim, the runner validates exact package version and schedule indices 1..108; completion and manifest schemas/statuses; run identity; all 108 generation-record keys, schedule identities, hashes, and previous-record chain; all 108 unique raw-index paths and hashes; and the nine release-bound source materials.

Every raw response is then read by bound path, constrained beneath the run's `raw_provider_responses` directory, checked for uniqueness and symlink escape, raw-byte SHA-256 verified, parsed through the execution package's bound response-content path, and required to equal the stored `parsed_response`; bound usage must also equal the stored usage. This is mechanical identity validation, not semantic review. No network or provider call exists.

## 7. Output contract, exactly-once claim, and atomicity

The release must name an existing resolved absolute parent and a non-existing direct-child target outside implementation and source trees. The target must not exist. The release-claim filename and hidden staging prefix are closed. Retry, resume, and selective reevaluation are false.

After all preclaim validation and diagnostic rebuilding, inputs are rehashed. The runner creates a sibling release claim with exclusive `O_CREAT|O_EXCL` semantics. One claim authorizes one attempt. A second invocation fails `RELEASE_ALREADY_CONSUMED`.

Preclaim failure leaves no claim and no target. Postclaim failure retains the claim, removes hidden staging, leaves the target absent, and provides no resumable formal result. Publication writes and fsyncs both staged outputs, fully revalidates them, rehashes every bound input, fsyncs the staging directory, atomically renames the sibling staging directory to the target on the same filesystem, and fsyncs the parent directory.

## 8. Derived record chain

Exactly one derived row is produced for each schedule index 1..108. Every row binds source schedule identity, source record hash, raw-response hash, evaluator/policy/core-cases/offline-cases/reference/candidate/attestation/seal/release hashes, full Layer A vector and reason, Layer B match and reason, Layer C diagnostics, and authoritative disposition/reason.

The only allowed dispositions are:

```text
NOT_EVALUATED
BLOCK
REVIEW_REQUIRED
```

Rows form a canonical SHA-256 chain from `GENESIS` using `previous_derived_record_hash` and `derived_record_hash`. The summary binds source/material/output identities, exact count and last hash, and audit-only aggregate counts for disposition, Layer A reasons, Layer B template IDs, and Layer C diagnostic codes. It contains no score, rank, winner, or selection.

## 9. Conformance and equivalence

The package must pass AE01–AE32 (32/32), including three isolated material/source mutation guards and two deterministic evaluation passes. AE10 and AE11 retain the v2 routing semantics while expecting no directness diagnostic, which is the sole approved semantic-core omission. Policy categories and templates are byte-value equivalent to v2 apart from version identity.

OE01–OE16 use only isolated temporary trees and the same no-argument public offline entry. They cover a full synthetic 108-record success, closed authority schemas/scopes/hashes, release prohibitions, pre-existing target/claim, schedule/record order, duplicate raw paths, raw/parsed mismatch, diagnostic material mismatch, postclaim evaluator failure, derived record and summary tamper, atomic publication, and second-invocation rejection. Temporary synthetic authority records are test fixtures only and confer no real authority.

## 10. Stop point

After static checks, 32/32 core conformance, 16/16 offline conformance, deterministic rebuild/equivalence checks, filesystem preservation checks, and implementation-report creation, work stops for independent GPT implementation review. This package does not create a real attestation, seal, release, release claim, derived output, frozen108 evaluation, API/network operation, manual score, ranking, or model selection.
