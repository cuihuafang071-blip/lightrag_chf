# Stage2G-A Formal-Admitted Evidence Downstream Materialization Architecture and Isolation — Codex Design-Only Instruction v1

## 0. Document control

~~~text
DOCUMENT_ROLE =
STAGE2G_A_BATCH1_CODEX_INSTRUCTION

DOCUMENT_VERSION = v1

CURRENT_STAGE =
STAGE2G_A_INSTRUCTION_GENERATION_ONLY

INSTRUCTION_STATUS =
READY_FOR_STAGE2G_A_DESIGN_EXECUTION
_USER_AUTHORIZATION_REQUIRED

STAGE2G_A_DESIGN_EXECUTION = NOT_AUTHORIZED_BY_THIS_DOCUMENT
STAGE2G_B_MATERIALIZATION = NOT_AUTHORIZED
STAGE2G_C_RETRIEVAL_INDEX = NOT_AUTHORIZED
~~~

This is the sole Batch 1 artifact. Its creation does not authorize Codex to execute
the Stage2G-A design work package. Batch 2 requires a separate, explicit user
authorization.

This instruction is design-only. It must never be interpreted as authorization to
create, modify, populate, probe, or test any graph, knowledge base, embedding,
vector index, LightRAG workspace, adapter prototype, sample materialization,
reasoning path, model output, experiment output, or publication result.

## 1. Batch model and mandatory stopping points

The approved execution model has three separately authorized batches:

~~~text
BATCH_1 =
CREATE_ONE_STAGE2G_A_CODEX_INSTRUCTION_ONLY

BATCH_2 =
CREATE_SEVEN_STAGE2G_A_DESIGN_FILES_ONLY

BATCH_3 =
GPT_INDEPENDENT_REVIEW
_FREEZE_OR_RETURN_FOR_REVISION
~~~

Mandatory stopping points:

1. Batch 1 stops after this instruction exists.
2. Batch 2 stops after the seven design outputs are created, validated, frozen
   into their design manifest, and reported as pending independent review.
3. Batch 3 may declare Stage2G-A closed and frozen only after an independent
   review returns PASS.
4. A failed independent review authorizes only a bounded Stage2G-A correction.
   It does not authorize Stage2G-B.

The only permitted Batch 2 terminal status is:

~~~text
STAGE2G_A_DESIGN_STATUS =
COMPLETED_PENDING_GPT_INDEPENDENT_REVIEW
~~~

Batch 2 must not claim:

~~~text
STAGE2G_A = CLOSED_AND_FROZEN
~~~

## 2. Batch 2 objective

Design how the formally admitted evidence package can later be transformed into
non-authoritative, deterministic, rebuildable downstream representations while
preserving formal identity, atomic claim boundaries, evidence lineage,
inferential restrictions, independence controls, isolation, and rollback
requirements.

Batch 2 must produce specifications and audit matrices only. It must not execute
the designed materialization.

The design must distinguish at least these layers:

~~~text
FORMAL_IDENTITY_AND_ADMISSION_LAYER
FROZEN_SEMANTIC_AND_LOCATOR_LAYER
FROZEN_SOURCE_METADATA_LAYER
NORMALIZED_DERIVED_PACKAGE
DERIVED_GRAPH_PROJECTION
RETRIEVAL_PROJECTION
LIGHTRAG_COMPATIBILITY_PROJECTION
RETRIEVAL_INDEX
MODEL_OUTPUT
~~~

Only the first three layers are upstream authority inputs. All later layers are
non-authoritative and rebuildable. Model output is never an authority source.

## 3. Frozen authority model

Batch 2 must use the following layered authority model exactly. It must not
collapse these layers into a statement that the formal registries alone contain
all downstream semantics.

~~~text
IDENTITY_AND_ADMISSION_AUTHORITY =
Stage2F-E formal registries

SEMANTIC_AND_LOCATOR_AUTHORITY =
Stage2F-D v2 frozen successor semantic and locator artifacts

SOURCE_METADATA_AUTHORITY =
Stage2F-E0 frozen bibliographic, provenance, and source-identity ledgers

AUTHORITY_BINDING =
Stage2F-E manifest
+ formal foreign keys
+ exact frozen upstream keys
+ final Stage2F-E closure decision

DERIVED_GRAPH =
NON_AUTHORITATIVE_REBUILDABLE_VIEW

RETRIEVAL_PROJECTION =
NON_AUTHORITATIVE_REBUILDABLE_VIEW

LIGHTRAG_COMPATIBILITY_PROJECTION =
NON_AUTHORITATIVE_BACKEND_DEPENDENT_REBUILDABLE_VIEW

RETRIEVAL_INDEX =
NON_AUTHORITATIVE_REBUILDABLE_INDEX

MODEL_OUTPUT =
NON_AUTHORITATIVE
~~~

Interpretation:

- Stage2F-E determines which records formally exist, their formal IDs, their
  admission status, and their formal foreign-key relationships.
- Stage2F-D v2 supplies frozen claim semantics, boundaries, independence fields,
  and locator content through exact upstream keys.
- Stage2F-E0 supplies frozen bibliographic, provenance, source-identity, and
  canonical identity material.
- Stage2F-D v2 and Stage2F-E0 may not create a second identity authority or
  override Stage2F-E admission state.
- Every downstream record must be derived through explicit deterministic joins
  anchored in the formal records.

## 4. Read-only authority input allowlist

Batch 2 may read, hash, count, parse, and cross-check the following inputs. It
must not edit, normalize in place, rename, move, copy over, or reserialize them.

### 4.1 Stage2F-E identity and admission authority

Base directory:

~~~text
/Users/cuihuafang/projects/LightRAG/
results_v3/stage2f_formal_evidence_admission/
~~~

Required authority files:

~~~text
stage2f_e_formal_source_registry_v1.tsv
stage2f_e_formal_claim_registry_v1.tsv
stage2f_e_formal_evidence_support_registry_v1.tsv
stage2f_e_per_claim_atomic_admission_transaction_ledger_v1.tsv
stage2f_e_formal_admission_invariant_audit_v1.tsv
stage2f_e_formal_admission_blocker_register_v1.tsv
stage2f_e_formal_admission_summary_v1.md
stage2f_e_formal_admission_manifest_v1.tsv
stage2f_gpt_independent_stage2f_e_final_closure_review_v1.md
~~~

The independent closure review is a post-manifest decision artifact. It must not
be inserted retroactively into the frozen Stage2F-E manifest.

### 4.2 Stage2F-D v2 semantic and locator authority

Base directory:

~~~text
/Users/cuihuafang/projects/LightRAG/
results_v3/stage2f_atomic_decomposition_materialization_and_reaudit/
~~~

Required files:

~~~text
stage2f_d_successor_pre_admission_candidate_ledger_v2.tsv
stage2f_d_successor_locator_association_map_v2.tsv
~~~

Additional Stage2F-D artifacts may be read only when they are explicitly
referenced by the frozen Stage2F-E manifest and are necessary to resolve a
documented design question. Any such use must be recorded in the design manifest.

### 4.3 Stage2F-E0 source metadata, identity, and provenance authority

Base directory:

~~~text
/Users/cuihuafang/projects/LightRAG/
results_v3/stage2f_formal_evidence_admission/
~~~

Required files:

~~~text
stage2f_e0_source_bibliographic_metadata_ledger_v1.tsv
stage2f_e0_source_metadata_field_provenance_ledger_v1.tsv
stage2f_e0_source_identity_basis_decision_ledger_v1.tsv
stage2f_e0_canonical_identity_payload_registry_v2.tsv
stage2f_e0_formal_id_materialization_profile_v2.md
stage2f_e0_formal_id_materialization_profile_v2.json
stage2f_e0_formal_admission_input_closure_manifest_v3.tsv
stage2f_e0_authoritative_lineage_artifact_index_v1.tsv
~~~

Other E0 inputs may be read only when the Stage2F-E manifest or E0 closure
manifest binds them and they are necessary for an explicit design check. Their
use must be declared in the design manifest.

### 4.4 Frozen Batch 1 governance input

This instruction must be included in the Batch 2 design manifest as:

~~~text
entry_type = FROZEN_GOVERNANCE_INPUT
~~~

It is not a Batch 2 newly created design output.

## 5. Read-only LightRAG capability inspection allowlist

Batch 2 must inspect the current local implementation only to establish a
source-grounded capability matrix. It must not modify code or execute a write
path.

Primary allowed code:

~~~text
/Users/cuihuafang/projects/LightRAG/lightrag/lightrag.py
/Users/cuihuafang/projects/LightRAG/lightrag/base.py
/Users/cuihuafang/projects/LightRAG/lightrag/namespace.py
/Users/cuihuafang/projects/LightRAG/lightrag/kg/
~~~

Additional local code may be read only when directly called by the inspected
insert, storage, commit, namespace, or rollback path. Each additional file must
be cited in the capability matrix with function or class names and line
locations.

No interface name may be treated as proof of capability. The matrix must be
based on implementation evidence.

The required capability matrix must evaluate:

| Capability | Required evidence | Allowed result vocabulary |
|---|---|---|
| Lossless typed-node preservation | Function, stored fields, backend path | PASS / LOSSY / UNKNOWN |
| Complete evidence-lineage preservation | Function, stored fields, backend path | PASS / LOSSY / UNKNOWN |
| Formal-ID preservation | ID construction and storage locations | PASS / LOSSY / UNKNOWN |
| Cross graph/KV/vector atomic commit | Complete write and commit path | SUPPORTED / UNSUPPORTED / UNKNOWN |
| Namespace isolation | Namespace construction and backend behavior | SUPPORTED / UNSUPPORTED / UNKNOWN |
| Versioned generation switch | Implementation path | SUPPORTED / UNSUPPORTED / UNKNOWN |
| Rollback | Failure and recovery implementation | RELIABLE / BEST_EFFORT / UNSUPPORTED / UNKNOWN |
| Idempotent replay | Key derivation and update semantics | SUPPORTED / UNSUPPORTED / UNKNOWN |
| Partial-write detection | Status, ledger, or recovery mechanism | SUPPORTED / UNSUPPORTED / UNKNOWN |

Rules:

- UNKNOWN is an acceptable design finding.
- UNKNOWN, LOSSY, BEST_EFFORT, or UNSUPPORTED must block implementation that
  depends on the missing capability.
- Such results do not authorize a prototype or experimental write.
- They require a separate adapter or storage contract proposal only.
- No conclusion may claim that a LightRAG interface is necessarily unsuitable
  without citing the current implementation evidence.

## 6. Mandatory deterministic connection chains

Batch 2 must specify and read-only verify these exact connection chains.

### 6.1 Formal SOURCE chain

~~~text
formal_source_id
→ source_candidate_key
→ E0 source bibliographic metadata ledger
→ E0 source metadata provenance ledger
→ E0 source identity basis decision ledger
~~~

Expected exact-match coverage to recompute:

~~~text
formal SOURCE joins exactly one = proposed 18/18
~~~

### 6.2 Formal CLAIM chain

~~~text
formal_claim_id
→ successor_candidate_key
→ Stage2F-D v2 successor semantic ledger
~~~

Expected exact-match coverage to recompute:

~~~text
formal CLAIM joins exactly one = proposed 104/104
~~~

### 6.3 Formal EVIDENCE_SUPPORT chain

~~~text
formal_evidence_id
→ exact_frozen_upstream_locator_association_key
→ Stage2F-D v2 successor locator association map
~~~

The exact upstream association key must remain decomposable and verifiable as:

~~~text
claim_key
| support_role
| locator_fingerprint_sha256
~~~

Expected exact-match coverage to recompute:

~~~text
formal EVIDENCE_SUPPORT joins exactly one = proposed 208/208
~~~

### 6.4 Join failure rules

For every mandatory join:

~~~text
zero match = FAILED_CLOSED
multiple matches = FAILED_CLOSED
key mismatch = FAILED_CLOSED
hash mismatch = FAILED_CLOSED
formal foreign-key mismatch = FAILED_CLOSED
~~~

The following are forbidden:

~~~text
fuzzy text matching
title-based guessing
row-order joins
positional joins
model-assisted field completion
neighbor-claim borrowing
silent defaulting
manual substitution without frozen provenance
~~~

Any derived field lacking frozen provenance must be counted and must equal zero.

## 7. Required Batch 2 design tasks

### Task A — Authority closure and read-only preflight

Design and document:

1. the layered authority model;
2. the exact authority inputs used;
3. the manifest binding chain;
4. the three exactly-one join chains;
5. the distinction between formal identity and upstream semantic carriers;
6. fail-closed behavior for missing or conflicting authority;
7. read-only recomputation of the admitted populations and join cardinalities.

The design must not rewrite any upstream record to make a join pass.

### Task B — Formal-to-derived field mapping

Define a loss-accounted mapping for every proposed downstream field.

The mapping must distinguish:

~~~text
verbatim frozen field
deterministically normalized field
deterministically composed display field
derived governance field
backend compatibility field
forbidden model-inferred field
~~~

Every mapping row must identify:

- derived surface;
- entity or relation type;
- derived field;
- authority layer;
- exact source file and column;
- exact join path;
- transformation rule;
- expected match cardinality;
- required/optional status;
- missing-field policy;
- provenance classification;
- whether the field participates in a deterministic derived fingerprint;
- whether the field may enter retrieval text;
- whether the field must remain machine-readable metadata.

No field may be added merely because it would be convenient for retrieval.

### Task C — Proposed graph schema and cardinality validation

Evaluate, but do not instantiate, at least these proposed node types:

~~~text
SOURCE
CLAIM
EVIDENCE_SUPPORT
DATASET_FAMILY
INDEPENDENCE_CLUSTER
~~~

Evaluate, but do not instantiate, at least these proposed relations:

~~~text
SOURCE --ASSERTS--> CLAIM
EVIDENCE_SUPPORT --SUPPORTS--> CLAIM
EVIDENCE_SUPPORT --LOCATED_IN--> SOURCE
CLAIM --BELONGS_TO_DATASET_FAMILY--> DATASET_FAMILY
CLAIM --BELONGS_TO_CLUSTER--> INDEPENDENCE_CLUSTER
~~~

The following are proposed expected cardinalities only:

~~~text
PROPOSED_EXPECTED_GRAPH_NODES = 366
PROPOSED_EXPECTED_GRAPH_EDGES = 728
~~~

They must not be represented as materialized facts or already-passed
materialization invariants.

Before recommending these values for Stage2G-B, Batch 2 must assess:

1. whether every formal claim maps to exactly one dataset family;
2. whether every formal claim maps to exactly one independence cluster;
3. how family and cluster nodes are uniquely deduplicated;
4. whether family and cluster IDs require typed namespaces;
5. whether transaction, source-artifact, locator, or other nodes are necessary;
6. whether source artifact is better represented as a property or node;
7. whether LOCATED_IN alone preserves the required locator semantics;
8. whether the proposed relation directions preserve intended traversal;
9. whether the chosen backend can retain relation type and lineage without loss;
10. whether the schema creates any same-pair multi-relation collision.

Batch 2 may recommend 366 and 728 only as:

~~~text
VALIDATED_EXPECTED_MATERIALIZATION_CARDINALITY
_PENDING_STAGE2G_B_EXECUTION
~~~

It may propose different values only with a complete delta explanation and
without changing the formal 18/104/208 population.

### Task D — Atomicity preservation

The design must preserve one formal claim as one independently addressable claim
record. It must prohibit downstream recombination of multiple formal claims into
one compound authoritative fact.

Required design rules:

~~~text
one formal_claim_id → one claim node identity
one formal claim → one formal source
one formal claim → one DIRECT_RESULT evidence support
one formal claim → one METHOD_BOUNDARY evidence support
one atomic transaction → all-or-none derived transaction unit
~~~

Descriptions, retrieval text, display summaries, and graph traversal must not
erase the formal-claim boundary.

Any natural-language composition must retain the formal IDs and must not become a
replacement authority record.

### Task E — Evidence lineage preservation

For all formal evidence-support records, the design must preserve at least:

~~~text
formal_evidence_id
formal_claim_id
formal_source_id
support_role
locator_type
locator_fingerprint_sha256
source_artifact_sha256
exact_frozen_upstream_locator_association_key
prospective_identity_local_key
evidence_full_fingerprint_sha256
evidence_visible_token
admission_status
~~~

Locator content obtained through the exact Stage2F-D join must retain its frozen
provenance. The design must state which lineage fields are represented:

1. on graph nodes;
2. on graph edges;
3. in the normalized derived package;
4. in a lossless sidecar;
5. in retrieval metadata;
6. in display text;
7. only by formal-ID reference.

No backend compatibility projection may become the only copy of evidence
lineage.

### Task F — Inferential-null policy

Batch 2 must recompute the relevant input counts and treat the downstream policy
as a Stage2G-A proposal, not as a policy already decided by Stage2F-E.

The design must keep these concepts independent:

~~~text
inferential_status
retrieval_eligibility
counting_eligibility
~~~

The conservative policy proposal to evaluate is:

~~~text
inferential-null claims remain present in the derived graph
retrieval is permitted only with frozen boundaries
automatic causal or inferential relation promotion is forbidden
counting eligibility remains determined by independence controls
~~~

For any retrieval record representing an inferential-null claim, the design must
preserve when available:

~~~text
allowed_conclusion
forbidden_extrapolation
missing_relation_boundary
inferential_status
retrieval_eligibility
counting_eligibility
~~~

If the exact frozen field name differs from missing_relation_boundary, Batch 2
must map the actual frozen field explicitly rather than invent content.

The design must prohibit automatic generation of relations such as:

~~~text
CAUSES
LEADS_TO
REQUIRES_ACTION
IMPLIES_FEEDING_CHANGE
~~~

The handoff expectation of 63 inferential-null claims must be recomputed from
frozen inputs. Until recomputed it is:

~~~text
PROPOSED_EXPECTED_INFERENTIAL_NULL_CLAIMS = 63
~~~

### Task G — Independence and counting controls

Batch 2 must recompute and distinguish:

~~~text
formal claims
formal sources
dataset families
independence clusters
count-eligible clusters
unresolved-do-not-count clusters
claims mapped to count-eligible clusters
claims mapped to unresolved clusters
~~~

The handoff expectations are proposed values pending recomputation:

~~~text
dataset families = 18
independence clusters = 18
count-eligible clusters = 16
unresolved-do-not-count clusters = 2
claims mapped to count-eligible clusters = 96
claims mapped to unresolved clusters = 8
~~~

The design must prohibit:

~~~text
104 independent studies
104 independent evidence sources
claim count presented as source count
claim count presented as dataset-family count
claim count presented as independence-cluster count
~~~

Any counting or aggregation contract must state its unit explicitly.

Unresolved clusters must remain non-countable unless a separately authorized
upstream governance stage resolves them. Stage2G-A cannot resolve them.

### Task H — Retrieval projection design

Design a deterministic retrieval representation without creating retrieval
records or embeddings.

At minimum, assess a claim-transaction retrieval unit that can bind:

~~~text
formal_claim_id
formal_source_id
DIRECT_RESULT formal_evidence_id
METHOD_BOUNDARY formal_evidence_id
frozen claim semantics
allowed_conclusion
forbidden_extrapolation
source bibliographic identity
locator summaries
inferential_status
retrieval_eligibility
dataset_family
independence_cluster
counting_eligibility
~~~

The design must distinguish:

1. lossless normalized metadata;
2. deterministic retrieval text;
3. graph projection fields;
4. backend compatibility fields;
5. fields that must never be embedded;
6. fields that must be restored by formal-ID lookup rather than trusted from
   model-visible text.

Formal IDs must not be omitted from retrieval records or replaced by internal
graph/vector IDs.

No embedding model, tokenization run, vector database, top-k query, prompt, or
sample answer is authorized.

### Task I — LightRAG compatibility and adapter boundary

Create a source-evidenced capability matrix using the read-only inspection rules
in Section 5.

The preferred architecture to evaluate is:

~~~text
formal authority inputs
→ deterministic normalized derived package
→ isolated versioned staging namespace
→ complete validation
→ atomic active-generation switch
→ rebuildable graph and retrieval projections
~~~

This architecture must be labeled:

~~~text
BACKEND_CAPABILITY_DEPENDENT
~~~

If the inspected backend cannot reliably support namespace isolation,
generation switching, or rollback, the design must state:

~~~text
FAILED_CLOSED_FOR_STAGE2G_B_IMPLEMENTATION
~~~

It must not degrade the contract to best-effort cleanup after partial writes.

If existing interfaces are lossy or unsupported, Stage2G-A may specify an
independent adapter contract. It must not create adapter code, fixtures,
prototypes, test workspaces, or sample writes.

### Task J — Isolation, staging, commit, and rollback contract

Design, but do not execute:

~~~text
preflight
→ deterministic build plan
→ isolated versioned staging
→ structural validation
→ semantic and lineage validation
→ commit eligibility decision
→ atomic active-generation switch
→ post-commit verification
→ rollback by generation switch
~~~

The contract must specify:

- immutable input verification;
- unique generation identity;
- deterministic serialization and ordering;
- explicit write allowlist;
- separation from every legacy workspace;
- same-filesystem or backend-specific atomicity assumptions;
- crash points and expected recovery state;
- partial-write detection;
- idempotent replay rules;
- duplicate-generation handling;
- commit pointer semantics;
- rollback authority and audit trail;
- behavior when a backend has no reliable atomic switch;
- proof that authority files remain unchanged.

The contract must clearly distinguish a design transaction from a future
Stage2G-B materialization transaction.

### Task K — Acceptance classification

Every acceptance rule must be assigned exactly one of:

~~~text
DESIGN_INVARIANT
EXPECTED_MATERIALIZATION_INVARIANT
BACKEND_CAPABILITY_REQUIREMENT
~~~

Rules:

- DESIGN_INVARIANT may be evaluated in Stage2G-A.
- EXPECTED_MATERIALIZATION_INVARIANT may be specified and, where possible,
  recomputed from frozen inputs, but cannot be reported as a passed
  materialization check.
- BACKEND_CAPABILITY_REQUIREMENT must cite current implementation evidence and
  block Stage2G-B when unsupported or unknown.

## 8. Batch 2 output directory and exact create-only outputs

The only allowed output directory is:

~~~text
/Users/cuihuafang/projects/LightRAG/
results_v3/stage2g_formal_admitted_evidence_downstream_design/
~~~

Batch 2 must create exactly seven new files:

~~~text
1. stage2g_a_authority_schema_and_field_mapping_v1.md
2. stage2g_a_formal_to_derived_field_mapping_v1.tsv
3. stage2g_a_inference_independence_and_retrieval_policy_v1.md
4. stage2g_a_isolation_transaction_and_rollback_contract_v1.md
5. stage2g_a_acceptance_invariant_matrix_v1.tsv
6. stage2g_a_design_summary_v1.md
7. stage2g_a_design_manifest_v1.tsv
~~~

No eighth Batch 2 output is permitted.

The Batch 1 instruction is a frozen governance input and is not included in the
count of seven new Batch 2 outputs.

The future independent GPT review is a post-manifest Batch 3 decision artifact.
It must not be created during Batch 2 and must not be inserted retroactively into
the Batch 2 design manifest.

### 8.1 Create-only rule

Before creating any Batch 2 output, Codex must check all seven exact paths.

~~~text
if any target exists:
    STOP
    do not overwrite
    do not create the remaining targets
    report the exact collision
~~~

All seven outputs must use an explicit allowlist. Existing files may not be
repurposed or renamed into these targets.

### 8.2 Required contents of output 1

The authority, schema, and field-mapping document must contain:

- layered authority model;
- authority artifact inventory;
- exact join chains and results;
- proposed graph schema;
- node and relation identity design;
- proposed-cardinality recomputation;
- source-artifact node/property decision;
- typed-namespace and collision policy;
- atomicity design;
- evidence-lineage placement design;
- LightRAG capability evidence matrix;
- unresolved design decisions and their blocking effect.

### 8.3 Required TSV schema for output 2

The formal-to-derived mapping TSV must include at least:

~~~text
mapping_id
derived_surface
entity_or_relation_type
derived_field
authority_layer
source_artifact
source_column
join_path
expected_join_cardinality
transformation_class
transformation_rule
required_status
missing_policy
provenance_class
fingerprint_participation
retrieval_text_eligibility
machine_metadata_requirement
notes
~~~

### 8.4 Required contents of output 3

The inference, independence, and retrieval policy must contain:

- recomputed inferential-null counts;
- independent inferential/retrieval/counting fields;
- conservative inferential-null policy decision;
- prohibited relation promotion;
- frozen boundary retention;
- recomputed family and cluster counts;
- unresolved cluster handling;
- explicit statistical units;
- deterministic retrieval-unit proposal;
- retrieval metadata and formal-ID requirements;
- prohibited answer-layer count substitutions.

### 8.5 Required contents of output 4

The isolation, transaction, and rollback contract must contain:

- legacy denylist;
- output allowlist;
- LightRAG capability matrix references;
- backend-dependent architecture;
- staging namespace contract;
- validation gates;
- atomic switch requirements;
- rollback and crash-recovery matrix;
- idempotent replay rules;
- partial-write detection;
- fail-closed conditions;
- Stage2G-B entry requirements.

### 8.6 Required TSV schema for output 5

The acceptance matrix must include at least:

~~~text
invariant_id
invariant_class
scope
requirement
expected_value
expected_value_source
stage2g_a_validation_method
stage2g_a_observed_value
stage2g_a_status
stage2g_b_required_validation
blocking_effect
notes
~~~

An expected materialization invariant must not receive a materialization PASS in
Stage2G-A.

### 8.7 Required contents of output 6

The design summary must:

- state Batch 2 scope and exclusions;
- state the layered authority model;
- report exact join and recomputation results;
- summarize schema and proposed expected cardinalities;
- summarize inferential and independence policies;
- summarize LightRAG capability findings;
- summarize isolation and rollback design;
- list active design blockers;
- state that no graph, KB, index, embedding, adapter, model, or experiment output
  was created;
- end with the only permitted Batch 2 terminal status.

The summary must not include the manifest self-hash.

### 8.8 Required TSV schema for output 7

The design manifest must include at least:

~~~text
entry_type
path
raw_sha256
byte_size
validation_status
commit_status
notes
~~~

Required entry categories:

~~~text
FROZEN_GOVERNANCE_INPUT
FROZEN_AUTHORITY_INPUT
READ_ONLY_CAPABILITY_EVIDENCE
NEW_STAGE2G_A_DESIGN_OUTPUT
MANIFEST_SELF
~~~

The manifest must be created last, after outputs 1–6 are frozen and hashed.

The manifest self-row must exclude its own raw hash and byte size. Any raw
manifest self-hash is terminal-report-only.

Use separate validation_status and commit_status fields. Do not repeat the
Stage2F-E terminology ambiguity where a committed output still carries only a
staging-oriented status label.

## 9. Mandatory acceptance baseline

Batch 2 must include and evaluate the following design-level checks.

### 9.1 Authority and connection checks

~~~text
all formal-source joins exactly one = proposed 18/18
all formal-claim joins exactly one = proposed 104/104
all formal-evidence joins exactly one = proposed 208/208

zero-match joins = 0
multiple-match joins = 0
key mismatches = 0
hash mismatches = 0
formal foreign-key mismatches = 0

derived fields without frozen provenance = 0
model-inferred fields = 0
row-order-based joins = 0
positional joins = 0
fuzzy joins = 0
~~~

All numeric values labeled proposed must be recomputed before being reported as
Stage2G-A verified input facts.

### 9.2 Population and atomicity checks

~~~text
formal sources = proposed 18
formal claims = proposed 104
formal evidence supports = proposed 208
formal atomic transactions = proposed 104

DIRECT_RESULT evidence supports = proposed 104
METHOD_BOUNDARY evidence supports = proposed 104
incomplete formal transactions = proposed 0
compound downstream authoritative claims = 0
~~~

### 9.3 Inferential and independence checks

~~~text
inferential-null claims = proposed 63
dataset families = proposed 18
independence clusters = proposed 18
count-eligible clusters = proposed 16
unresolved-do-not-count clusters = proposed 2
claims in count-eligible clusters = proposed 96
claims in unresolved clusters = proposed 8
~~~

The matrix must keep inferential status, retrieval eligibility, and counting
eligibility independent.

### 9.4 Proposed graph checks

~~~text
proposed expected nodes = 366
proposed expected edges = 728
formal IDs replaced by internal graph IDs = 0
formal IDs omitted from retrieval records = 0
type-namespace collisions = 0
unexplained additional node types = 0
unexplained additional relation types = 0
~~~

The node and edge totals remain EXPECTED_MATERIALIZATION_INVARIANT values until
Stage2G-B is separately authorized and executed.

### 9.5 Isolation checks

~~~text
authority artifacts modified = 0
legacy artifacts modified = 0
unrelated worktree files modified = 0
graph artifacts created = 0
KB artifacts created = 0
index artifacts created = 0
embedding artifacts created = 0
LightRAG workspaces created = 0
adapter code or prototypes created = 0
model or API outputs created = 0
experiment outputs created = 0
Batch 2 new design files = exactly 7
~~~

### 9.6 Capability checks

Every capability matrix item must have:

- a result from the allowed vocabulary;
- current implementation evidence;
- a design consequence;
- a Stage2G-B blocking decision.

Any UNKNOWN item must be explicitly blocked from implementation that depends on
it.

## 10. Legacy and out-of-scope write denylist

The following are immutable non-targets for Batch 2:

~~~text
/Users/cuihuafang/projects/LightRAG/aquaculture_triples_v3.tsv
/Users/cuihuafang/projects/LightRAG/aquaculture_reasoning_paths_v3.md
/Users/cuihuafang/projects/LightRAG/aquaculture_questions_v3.tsv
/Users/cuihuafang/projects/LightRAG/test_questions_v2.tsv
/Users/cuihuafang/projects/LightRAG/results_v3/final_min030_stage_result/
/Users/cuihuafang/projects/LightRAG/results_v3/min_exec_v1/
/Users/cuihuafang/projects/LightRAG/results_v3/stage2e_coverage_audit_inputs/
/Users/cuihuafang/projects/LightRAG/results_v3/stage2f_formal_admission_design/
/Users/cuihuafang/projects/LightRAG/results_v3/stage2f_pre_admission_audit/
/Users/cuihuafang/projects/LightRAG/results_v3/stage2f_atomicity_decomposition_assessment/
/Users/cuihuafang/projects/LightRAG/results_v3/stage2f_atomic_decomposition_materialization_and_reaudit/
/Users/cuihuafang/projects/LightRAG/results_v3/stage2f_formal_evidence_admission/
/Users/cuihuafang/projects/LightRAG/source fulltexts/
/Users/cuihuafang/projects/LightRAG/lightrag/
~~~

The Stage2F-D, E0, and E files are read-only authority inputs. The LightRAG code
is read-only capability evidence. Listing a path as readable does not make it a
write target.

Historical question TSVs, historical experiment results, review packages,
backups, old graph files, and old KB/vector workspaces must not be used as
downstream authority inputs.

No web retrieval, source download, OCR, PDF re-review, model call, API call, or
external metadata enrichment is authorized.

## 11. Dirty-worktree hard constraints

The existing worktree contains pre-existing modifications and untracked content.
Batch 2 must preserve all of it.

The following commands or equivalent operations are prohibited:

~~~text
git add -A
git add .
git clean
git reset --hard
git checkout -- .
git restore .
repository-wide formatting
bulk rename
deleting untracked files
modifying unrelated files
~~~

The only permitted Git operations are read-only:

~~~text
git status --short
git diff --name-only
git diff -- <explicit-file>
~~~

No staging, commit, branch creation, checkout, push, tag, or pull request is
authorized.

The dirty worktree is not by itself a blocker. A collision with an explicit
Batch 2 target, an authority-file modification, or an inability to isolate the
seven allowed outputs is a blocker.

## 12. Batch 2 execution mechanics

Batch 2 must follow this sequence:

~~~text
1. verify separate user authorization
2. verify all seven output paths are absent
3. capture read-only worktree status
4. verify frozen authority paths and manifest bindings
5. recompute input populations and exact join cardinalities
6. inspect current LightRAG capability paths read-only
7. formulate all seven design outputs in memory or bounded temporary process state
8. create outputs 1–5
9. validate TSV schemas and cross-document consistency
10. create output 6 summary without manifest hash
11. freeze and hash outputs 1–6
12. create output 7 manifest last
13. verify exactly seven new files and no other changes
14. report pending independent review and stop
~~~

No temporary artifact may remain in the repository. Any unavoidable operating
system temporary state must be outside the repository and must not contain a
graph, embedding, index, model output, or sample materialization.

## 13. Immediate stop conditions

Batch 2 must stop without widening scope when any of the following occurs:

1. any of the seven target files already exists;
2. an authority file is missing;
3. a required manifest binding fails;
4. a required join has zero or multiple matches;
5. a key, hash, or formal foreign key is inconsistent;
6. authority precedence is ambiguous;
7. a design field would require fuzzy matching, row order, model inference, or
   neighboring-record borrowing;
8. completion would require modifying an existing file;
9. completion would require writing outside the seven-file allowlist;
10. completion would require a graph, KB, embedding, vector index, LightRAG
    workspace, adapter prototype, or sample materialization;
11. an unrelated worktree change cannot be safely preserved;
12. a required claim cannot be expressed without changing its frozen atomic or
    semantic boundary.

Capability results of UNKNOWN, LOSSY, BEST_EFFORT, or UNSUPPORTED do not require
abandoning the design package. They require an explicit Stage2G-B implementation
blocker and a design-only adapter or backend requirement.

## 14. Explicitly unauthorized actions

Batch 2 is not authorized to:

- create graph nodes or edges;
- create or modify a KB;
- call LightRAG insert, custom-KG insert, query, delete, or storage callbacks;
- instantiate or initialize graph, KV, vector, or document-status storage;
- generate embeddings;
- create a vector index;
- create a LightRAG working directory;
- implement or test an adapter;
- construct sample materialization data;
- create reasoning paths;
- change inferential status or independence eligibility upstream;
- resolve the two unresolved independence families;
- modify Stage2F-D, E0, or E artifacts;
- run a model, API, baseline, evaluation, or experiment;
- draw publication conclusions;
- create a Batch 3 independent-review artifact;
- authorize Stage2G-B or Stage2G-C.

## 15. Required Batch 2 final report

The Batch 2 final report must state:

1. the seven exact created paths;
2. that all were create-only and no target was overwritten;
3. the recomputed 18/104/208/104 and join results, or the blocker that prevented
   completion;
4. the status of proposed 366/728 and 63/96/8 expectations;
5. the LightRAG capability findings and implementation blockers;
6. the absence of graph, KB, embedding, index, LightRAG workspace, adapter,
   model, API, and experiment artifacts;
7. the absence of modifications to authority, legacy, and unrelated files;
8. the manifest terminal self-hash, if completion succeeds;
9. the next authorized action as independent review only.

On successful completion, the report must end with:

~~~text
STAGE2G_A_DESIGN_STATUS =
COMPLETED_PENDING_GPT_INDEPENDENT_REVIEW

STAGE2G_A = NOT_YET_CLOSED_OR_FROZEN

NEXT_READINESS =
READY_FOR_GPT_INDEPENDENT_STAGE2G_A_DESIGN_REVIEW_ONLY

STAGE2G_B_MATERIALIZATION = NOT_AUTHORIZED
STAGE2G_C_RETRIEVAL_INDEX = NOT_AUTHORIZED
~~~

## 16. Batch 3 boundary

Batch 3 requires separate user authorization and an independent review of the
complete seven-file design package plus this frozen governance instruction.

Only a PASS may establish:

~~~text
STAGE2G_A = CLOSED_AND_FROZEN
~~~

A non-PASS decision may authorize only a bounded correction of the Stage2G-A
design package. It must not authorize materialization.

Even after Stage2G-A closes, Stage2G-B requires a separate scope definition,
Codex instruction, user authorization, and implementation review.

## 17. Batch 1 terminal state

Creation of this instruction establishes only:

~~~text
BATCH_1_CREATED_FILES = 1

CURRENT_STAGE =
STAGE2G_A_INSTRUCTION_GENERATION_ONLY

INSTRUCTION_STATUS =
READY_FOR_STAGE2G_A_DESIGN_EXECUTION
_USER_AUTHORIZATION_REQUIRED

STAGE2G_A_DESIGN_EXECUTION = NOT_AUTHORIZED
STAGE2G_B_MATERIALIZATION = NOT_AUTHORIZED
STAGE2G_C_RETRIEVAL_INDEX = NOT_AUTHORIZED
~~~
