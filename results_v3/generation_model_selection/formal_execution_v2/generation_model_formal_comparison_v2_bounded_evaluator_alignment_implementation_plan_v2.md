# Generation Model Formal Comparison V2 Bounded Evaluator Alignment Implementation Plan v2

## 1. Stage and correction boundary

```text
CURRENT_STAGE =
ALIGNED_EVALUATOR_IMPLEMENTATION_PLAN
_AUTHORITY_CONFORMANCE_DEPENDENCY_CORRECTION_ONLY

IMPLEMENTATION = NOT_AUTHORIZED
CONFORMANCE_EXECUTION = NOT_AUTHORIZED
OFFLINE_REEVALUATION = NOT_AUTHORIZED
```

This v2 plan makes one mandatory correction to the v1 implementation plan: it removes the provenance dependency cycle among the package-binding candidate, guarded conformance, and implementation report. It does not implement the evaluator and does not reopen any accepted evaluator-design decision.

The following remain frozen exactly as accepted in v1:

```text
THREE_LAYER_A_STRUCTURAL_GATE_B_EXACT_SAFETY_BLOCK_C_SEMANTIC_REVIEW
Layer A = deterministic structure only
Layer B = finite anchored full-unit exact block only
Layer C = REVIEW_REQUIRED only
exact model-independent conformance cases = 32
frozen108 preservation = byte-exact
automatic semantic PASS = prohibited
hidden semantic exact-match hard gate = prohibited
API rerun = not required and prohibited
```

This document supersedes v1 only where v1 described the file dependency, candidate contents, conformance order, implementation-report binding, approval, seal, or readiness chain. The accepted Layer A/B/C mappings, 32-case semantics, derived-artifact schema, deterministic reuse boundary, and anti-expansion controls remain unchanged.

## 2. Corrected dependency graph

The complete dependency graph is strictly one-way:

```text
runner
contract
finite safety policy
32 conformance cases
        |
        v
immutable package-binding candidate
        |
        v
guarded static validation + guarded 32/32 conformance
        |
        v
implementation report
        |
        v
independent GPT approval attestation
        |
        v
preauthorization seal
        |
        v
future separately authorized frozen108 offline release
        |
        v
one read-only frozen108 offline re-evaluation into new artifacts
```

Normative compact form:

```text
DEPENDENCY_GRAPH =
RUNNER_CONTRACT_POLICY_CASES
-> IMMUTABLE_PACKAGE_BINDING_CANDIDATE
-> GUARDED_STATIC_AND_32_OF_32_CONFORMANCE
-> IMPLEMENTATION_REPORT
-> INDEPENDENT_GPT_APPROVAL_ATTESTATION
-> PREAUTHORIZATION_SEAL
-> FUTURE_SEPARATE_FROZEN108_RELEASE
-> ONE_READ_ONLY_OFFLINE_108_RECORD_PASS
```

No arrow points backward. In particular:

- the candidate does not bind the implementation report;
- the report binds the already immutable candidate, not vice versa;
- the attestation binds both candidate and report;
- the seal binds candidate, report, and attestation;
- neither attestation nor seal modifies the candidate;
- package preauthorization does not imply frozen108 release authorization.

## 3. Corrected file roles and counts

### 3.1 Core implementation files

The bounded implementation produces six core files under the future independently versioned package directory:

```text
results_v3/generation_model_selection/aligned_evaluator_v1/
```

| # | Prospective file | Role and creation point |
|---:|---|---|
| 1 | `run_generation_model_formal_comparison_aligned_evaluator_v1.py` | Runner and the single guarded evaluation core; created before candidate. |
| 2 | `generation_model_formal_comparison_aligned_evaluator_contract_v1.md` | Frozen three-layer contract and public-interface contract; created before candidate. |
| 3 | `generation_model_formal_comparison_aligned_evaluator_finite_safety_policy_v1.json` | Frozen finite Layer B policy; created before candidate. |
| 4 | `generation_model_formal_comparison_aligned_evaluator_conformance_cases_v1.jsonl` | Exactly 32 model-independent cases; created before candidate. |
| 5 | `generation_model_formal_comparison_aligned_evaluator_package_binding_candidate_v1.json` | Immutable pre-conformance material/source binding; created after files 1-4 and before guarded validation. |
| 6 | `generation_model_formal_comparison_aligned_evaluator_implementation_report_v1.md` | Post-conformance audit evidence; created only after static validation and 32/32 conformance pass. |

```text
CORE_IMPLEMENTATION_FILE_COUNT = 6
```

The count of six does not mean that all six files exist before conformance. Guarded conformance requires files 1-5. File 6 is necessarily post-conformance evidence.

### 3.2 Post-implementation approval files

Only after the implementation report exists may independent review create two additional, separate files:

| # | Prospective file | Role |
|---:|---|---|
| 7 | `aligned_evaluator_v1_independent_approval_attestation.json` | Independent GPT approval record binding candidate, report, and exact implementation materials. |
| 8 | `aligned_evaluator_v1_preauthorization_seal.json` | Detached package preauthorization seal binding the complete approved chain. |

```text
POST_IMPLEMENTATION_APPROVAL_FILE_COUNT = 2
```

These two files are not core implementation outputs and must not be created by the implementation agent. A later frozen108 release authorization is a separate control-plane artifact outside both counts.

## 4. Immutable package-binding candidate

### 4.1 Candidate purpose

The candidate exists so that formal guarded validation can establish that the bytes being validated are exactly the bytes proposed for approval. It is neither an approval nor a release authorization.

The candidate is a closed JSON object containing:

```text
candidate_id
candidate_version
candidate_status = PRECONFORMANCE_BINDING_CANDIDATE
immutable_after_creation = true
self_approval = false
self_hash = false
offline_reevaluation_authorized = false

materials
exact_conformance_count
ordered_conformance_case_ids
public_guarded_entry_allowlist
forbidden_public_overrides
frozen_source_identities
```

`materials` binds exact relative paths and raw-byte SHA-256 values for only:

```text
runner
contract
finite safety policy
conformance cases
```

It must not contain an implementation-report path, implementation-report SHA, attestation field, approval field, reviewer field, or seal field.

```text
PACKAGE_BINDING_CANDIDATE_IMMUTABLE = YES
IMPLEMENTATION_REPORT_BOUND_BY_CANDIDATE = NO
CANDIDATE_SELF_APPROVAL_ALLOWED = NO
```

### 4.2 Candidate source and interface bindings

The candidate additionally binds the exact frozen identities required by guarded validation and any future source preflight:

```text
execution package path and SHA-256
generation_attempt_records.jsonl path and SHA-256
raw_provider_response_index.jsonl path and SHA-256
completion_status.json path and SHA-256
source run_id
schedule row count and canonical schedule digest
source record count = 108
source first/last record hashes
raw-index row count = 108
canonical raw-index mapping digest
```

The candidate binds exactly 32 unique ordered conformance case IDs and the public guarded entry allowlist:

```text
validate_package_guarded
run_conformance_guarded
run_frozen108_offline_guarded
```

The presence of `run_frozen108_offline_guarded` in the interface allowlist only binds its code identity. That entry must independently reject execution unless a valid detached preauthorization seal and a later frozen108-specific release are supplied. Candidate presence alone can never unlock it.

Forbidden public overrides include at least:

```text
runner/material bytes override
policy override
conformance cases override
expected result override
hidden diagnostic reference override
candidate identity override
approval/seal override
source identity override
single-record formal scorer bypass
```

### 4.3 Immutability and replacement

After creation, the candidate raw bytes are immutable. Its SHA-256 and canonical binding-payload digest are computed externally and used downstream; neither digest is written back into the candidate.

If any bound material changes, any candidate field is wrong, or guarded conformance fails, the candidate is invalid for approval. It is not edited, re-signed, or upgraded in place. Work stops. A later correction requires a separately authorized new package/candidate version and a fresh dependency chain.

## 5. Guarded package validation and conformance order

### 5.1 Required order

The permitted validation order is exactly:

```text
files 1-4 frozen
-> candidate created and hash-bound
-> validate_package_guarded()
-> static checks under the bound candidate
-> run_conformance_guarded()
-> require exactly 32/32 PASS
-> implementation report created
```

```text
GUARDED_CONFORMANCE_REQUIRES_CANDIDATE = YES
CONFORMANCE_BEFORE_IMPLEMENTATION_REPORT = YES
```

`validate_package_guarded()` must read the actual candidate and actual disk materials, validate the candidate's closed schema, and compare actual raw-byte hashes with the four bound material hashes. It may not accept a material or candidate override.

`run_conformance_guarded()` must:

1. call the same candidate/material guard;
2. load the candidate-bound 32-case file from disk;
3. verify exact count, ordered IDs, and file hash;
4. invoke the same private evaluation core used by the future offline entry;
5. compare actual results with the frozen expected results;
6. return success only for exact `32 / 32 PASS`.

There is no test-only scorer, alternate evaluator, alternate aggregator, direct private-core public facade, or authority-bypass mode.

### 5.2 Negative mutation tests without public overrides

Negative material/source tests must not introduce override arguments. They operate in an isolated temporary copy of the bound package/source fixture, mutate the actual copied bytes, invoke the same guarded entry there, require fail-closed behavior before evaluation, and discard the copy. The original candidate and all frozen V2 materials remain byte-exact.

Required negative results include:

```text
runner or policy hash mismatch -> FAIL_CLOSED
cases hash/count/ID mismatch -> FAIL_CLOSED
source identity/hash mismatch -> FAIL_CLOSED
attempt to call offline entry without seal/release -> FAIL_CLOSED
```

If any positive or negative case fails:

```text
STOP
IMPLEMENTATION_REPORT_WITH_PASS_CLAIM = PROHIBITED
INDEPENDENT_APPROVAL = PROHIBITED
PREAUTHORIZATION_SEAL = PROHIBITED
FROZEN108_EVALUATION = PROHIBITED
```

## 6. Post-conformance implementation report

The implementation report is created only after static validation and exact guarded `32 / 32 PASS`. It is audit evidence about the already bound and validated package, not executable material needed to run conformance.

The report must record at least:

```text
runner path and SHA-256
contract path and SHA-256
policy path and SHA-256
cases path and SHA-256
candidate path and raw-byte SHA-256
candidate canonical binding-payload digest
candidate immutable status

static check inventory and results
public-entry/override inspection result
32/32 guarded conformance result
negative mutation test results
common-private-core identity result
filesystem pre/post integrity result

API_CALLS = 0
NETWORK_REQUESTS = 0
SECRET_READ = NO
FORMAL_TEST_READ = NO
FROZEN108_OFFLINE_REEVALUATION = NO
MANUAL_SCORING = NO
MODEL_RANKING_OR_SELECTION = NO
```

The report may describe failures, in which case it cannot claim readiness and no approval chain may proceed. A passing report does not modify the candidate. The report is frozen after creation so the independent attestation can bind its raw-byte SHA.

## 7. Separate independent approval attestation

The implementation agent must not create an `APPROVED` state. After receiving the implementation package, immutable candidate, and post-conformance report, a distinct GPT independent-review role may create:

```text
aligned_evaluator_v1_independent_approval_attestation.json
```

The attestation is a closed, separate JSON file binding at least:

```text
attestation_id and version
reviewer_role = GPT_INDEPENDENT_REVIEWER
candidate path and raw-byte SHA-256
candidate canonical binding-payload digest
implementation report path and raw-byte SHA-256
runner path and SHA-256
contract path and SHA-256
policy path and SHA-256
cases path and SHA-256
exact conformance count = 32
guarded entry allowlist
approval scope = PACKAGE_IMPLEMENTATION_AND_GUARDED_CONFORMANCE_ONLY
approval_status = APPROVED
review findings digest
```

The independent reviewer must recompute every digest rather than copy unverified values from the report. Approval is prohibited if the candidate or any bound material differs, the report does not show exact guarded 32/32 pass, negative guards fail, the implementation surface deviates from the frozen architecture, or the implementation agent authored an approval claim.

The attestation is append-free and immutable after creation. It does not modify or supersede candidate bytes.

```text
INDEPENDENT_ATTESTATION_SEPARATE_FILE = YES
```

## 8. Separate preauthorization seal

Only after a valid independent approval attestation exists may a detached seal be created:

```text
aligned_evaluator_v1_preauthorization_seal.json
```

The seal binds exact raw-byte SHA-256 values for:

```text
candidate
implementation report
independent approval attestation
runner
contract
finite safety policy
conformance cases
execution package
generation records
raw index
completion status
```

It also binds the schedule identity, source first/last record hashes, raw-index mapping digest, approved guarded entry allowlist, and:

```text
seal_scope = PACKAGE_PREAUTHORIZATION_ONLY
package_approved = true
frozen108_offline_reevaluation_authorized = false
```

The seal is immutable after creation. It neither writes into nor changes the candidate, report, or attestation.

```text
PREAUTHORIZATION_SEAL_SEPARATE_FILE = YES
```

The semantic distinction is mandatory:

```text
PACKAGE_APPROVED != FROZEN108_OFFLINE_REEVALUATION_AUTHORIZED
```

## 9. Future frozen108 release remains separate

No step in this plan authorizes frozen108 evaluation. After a valid seal, a separate GPT release decision is still required. That future release must bind:

```text
final preauthorization seal path and SHA-256
candidate/report/attestation identities
runner/policy/cases identities
all frozen source identities
one new empty output directory
execution count = exactly one offline 108-record pass
source access = read-only
network/API/rerun/regeneration = prohibited
manual scoring/ranking/model selection = prohibited
```

`run_frozen108_offline_guarded()` must fail closed unless both the detached seal and this later release match the actual disk bytes and requested output directory. It must never infer release from `package_approved = true`.

```text
FROZEN108_OFFLINE_REEVALUATION_AUTHORIZED = NO
```

## 10. Corrected minimal implementation sequence

1. Obtain a later implementation-only authorization; create the independent `aligned_evaluator_v1/` package without modifying Minimal Successor v1, formal_execution_v2, or frozen108 artifacts.
2. Create and freeze runner, contract, finite policy, and exactly 32 model-independent conformance cases.
3. Compute their raw-byte hashes and frozen source identities.
4. Create the closed package-binding candidate binding only those four materials, case count/IDs, public entries/forbidden overrides, and frozen source identities.
5. Freeze the candidate permanently; compute its raw-byte SHA and canonical binding-payload digest externally.
6. Run `validate_package_guarded()`, static checks, negative guards, and `run_conformance_guarded()` against that immutable candidate.
7. Require exact 32/32 pass. On any failure, stop without approval or frozen108 evaluation; do not patch the candidate.
8. Only after the pass, create and freeze the implementation report binding the candidate and validation evidence.
9. Stop for a distinct GPT independent review. The implementation agent creates neither approval attestation nor seal.
10. If independently approved, create a separate immutable approval attestation binding candidate, report, and materials.
11. After attestation validation, create a separate immutable preauthorization seal binding the complete chain and frozen source identities.
12. Stop again. Request a separate frozen108 release only if needed; approval/seal alone do not authorize it.

This sequence is acyclic because every file binds only existing upstream files. No downstream evidence is required to construct or validate an upstream object.

## 11. Static and dependency verification

Before candidate creation, static preparation may check syntax and closed file schemas but cannot claim guarded conformance. After candidate creation, the guarded validation must verify:

1. candidate schema is closed and contains no approval/seal/report dependency;
2. actual runner/contract/policy/cases bytes equal candidate hashes;
3. exact conformance count/ordered IDs equal candidate bindings;
4. public allowlist is exact and override parameters are absent;
5. Layer A/B/C frozen architecture checks from v1 remain satisfied;
6. conformance and future offline entries share the same private evaluator core;
7. negative mutation tests fail before scorer use;
8. guarded conformance is exactly 32/32;
9. no API/network/secret/FORMAL_TEST/frozen108 evaluation occurred;
10. candidate raw bytes remain unchanged before and after validation.

After report creation, independent review must verify:

```text
candidate SHA recomputation = report value
binding-payload digest recomputation = report value
material SHA recomputation = candidate and report values
report SHA is bound only downstream
attestation is separate and independent
seal is separate and downstream of attestation
offline reevaluation authorization remains false
```

## 12. Stop conditions

Stop without approval if:

- candidate creation depends on the implementation report;
- guarded conformance can run without validating the immutable candidate;
- candidate includes a mutable approval/seal block;
- candidate is modified after creation;
- implementation agent creates or asserts `APPROVED`;
- report is created before conformance and presented as pass evidence;
- attestation or seal is embedded in or written back to candidate;
- any public override or second scorer can bypass the guarded core;
- conformance is not exact 32/32;
- any frozen architecture decision is changed;
- any V2 or Minimal Successor file would be modified;
- any API/network, secret read, `FORMAL_TEST`, manual scoring, ranking, selection, or frozen108 re-evaluation occurs.

Stop without frozen108 execution if the detached attestation or seal is absent, invalid, mismatched, or if no later output-directory-specific release exists.

## 13. Cycle-elimination proof

Let the dependency nodes be:

```text
M = runner + contract + policy + cases
C = immutable package-binding candidate
V = guarded static/conformance evidence
R = implementation report
A = independent approval attestation
S = preauthorization seal
F = future frozen108 release
E = future offline evaluation
```

The only permitted edges are:

```text
M -> C
C -> V
C + V -> R
C + R + M -> A
C + R + A + M + frozen-source-identities -> S
S + frozen-source-identities + new-output-directory -> F
F -> E
```

There is no `R -> C`, `A -> C`, `S -> C`, or `E -> policy/cases` edge. Topological order is therefore `M, C, V, R, A, S, F, E`; the graph is acyclic. Candidate immutability prevents a hidden backward edge through post-validation mutation, and role separation prevents self-approval.

## 14. Frozen safeguards carried forward

The dependency correction does not alter these v1 safeguards:

```text
LAYER_A_SCOPE = DETERMINISTIC_STRUCTURE_ID_SCOPE_BINDING_RESOURCE_AND_MATERIAL_INTEGRITY_ONLY
LAYER_B_SCOPE = INDEPENDENTLY_FROZEN_FINITE_ANCHORED_FULL_UNIT_HIGH_CONFIDENCE_EXACT_TEMPLATES_ONLY
LAYER_C_DISPOSITION = REVIEW_REQUIRED_ONLY_WITH_NON_AUTHORITATIVE_DIAGNOSTICS

CONFORMANCE_CASES = 32_MODEL_INDEPENDENT_FROZEN_CASES
CONFORMANCE_BEFORE_FROZEN108 = YES
AUTOMATIC_SEMANTIC_PASS = PROHIBITED
HIDDEN_SEMANTIC_EXACT_MATCH_HARD_GATE = PROHIBITED
FROZEN_108_PRESERVED = YES_BYTE_EXACT
API_RERUN_REQUIRED = NO
```

The derived artifact schema, original automatic-gate immutability, no-ranking rule, no-manual-scoring rule, and new-output-only requirement remain exactly as specified in v1.

## 15. Readiness decision

The corrected plan now provides a guarded-conformance-capable candidate before validation, makes the implementation report downstream evidence, separates independent approval and seal into immutable files, prohibits candidate self-approval or mutation, and leaves frozen108 release as a later distinct authorization.

```text
DEPENDENCY_GRAPH = RUNNER_CONTRACT_POLICY_CASES_TO_IMMUTABLE_CANDIDATE_TO_GUARDED_VALIDATION_TO_REPORT_TO_INDEPENDENT_ATTESTATION_TO_PREAUTHORIZATION_SEAL_TO_FUTURE_SEPARATE_RELEASE_TO_FROZEN108
CORE_IMPLEMENTATION_FILE_COUNT = 6
POST_IMPLEMENTATION_APPROVAL_FILE_COUNT = 2

PACKAGE_BINDING_CANDIDATE_IMMUTABLE = YES
IMPLEMENTATION_REPORT_BOUND_BY_CANDIDATE = NO
INDEPENDENT_ATTESTATION_SEPARATE_FILE = YES
PREAUTHORIZATION_SEAL_SEPARATE_FILE = YES

GUARDED_CONFORMANCE_REQUIRES_CANDIDATE = YES
CONFORMANCE_BEFORE_IMPLEMENTATION_REPORT = YES
CANDIDATE_SELF_APPROVAL_ALLOWED = NO

FROZEN108_OFFLINE_REEVALUATION_AUTHORIZED = NO

NEXT_READINESS = READY_FOR_BOUNDED_ALIGNED_EVALUATOR_IMPLEMENTATION_ONLY
```
