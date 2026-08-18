# GPT Independent Stage2G-A Design Review v1

## 1. Review decision

```text
GPT_INDEPENDENT_STAGE2G_A_DESIGN_REVIEW_STATUS =
FAILED_CLOSED_WITH_BOUNDED_MAPPING_AND_REVIEW_EVIDENCE_CORRECTION_REQUIRED

STAGE2G_A_STATUS =
NOT_YET_CLOSED_OR_FROZEN

STAGE2G_B_MATERIALIZATION = NOT_AUTHORIZED
STAGE2G_C_RETRIEVAL_INDEX = NOT_AUTHORIZED
```

The Stage2G-A package has a strong architectural direction and correctly preserves
the authority/derived boundary, atomic claim structure, inferential-null policy,
independence controls, legacy isolation, and fail-closed backend posture.

However, Stage2G-A cannot yet be closed because:

1. the normative field-mapping matrix omits fields that the architecture and
   retrieval policy themselves declare mandatory;
2. deterministic derived-ID rules are not fully frozen;
3. several source artifacts needed for independent verification of the
   Stage2F-D joins and LightRAG capability findings were not included in the
   uploaded review package.

These are bounded Stage2G-A design and review-input issues. They do not invalidate
Stage2F-E, alter any admitted record, or authorize Stage2G-B.

## 2. Reviewed files

1. `stage2g_a_authority_schema_and_field_mapping_v1.md`
2. `stage2g_a_formal_to_derived_field_mapping_v1.tsv`
3. `stage2g_a_inference_independence_and_retrieval_policy_v1.md`
4. `stage2g_a_isolation_transaction_and_rollback_contract_v1.md`
5. `stage2g_a_acceptance_invariant_matrix_v1.tsv`
6. `stage2g_a_design_summary_v1.md`
7. `stage2g_a_design_manifest_v1.tsv`

Mounted frozen Stage2F-E and E0 files from prior review turns were also used for
independent recomputation.

No graph, KB, embedding, index, LightRAG write, model, API, or experiment was
executed.

## 3. Independently confirmed PASS findings

### 3.1 Design manifest

The uploaded design manifest independently recalculates to:

```text
8d5b36b9789715b7895292baa90252df6da792d3e11b493307287147bd819547
```

This matches the terminal handoff.

Manifest structure:

```text
FROZEN_GOVERNANCE_INPUT = 1
FROZEN_AUTHORITY_INPUT = 19
READ_ONLY_CAPABILITY_EVIDENCE = 6
NEW_STAGE2G_A_DESIGN_OUTPUT = 6
MANIFEST_SELF = 1
TOTAL ROWS = 33
```

The six uploaded non-manifest design outputs all match their manifest byte sizes
and SHA-256 values.

Of 32 non-self manifest entries:

```text
directly mounted and hash/size checked = 23
direct mismatches = 0
```

The two non-mounted Stage2F-D files have hash and size values identical to their
previously frozen Stage2F-E0 and Stage2F-E manifest records.

The remaining seven unavailable entries are:

```text
1 Batch-1 instruction file
6 LightRAG source-code capability-evidence files
```

### 3.2 Formal population and atomicity

Independently recomputed from the frozen formal registries:

```text
formal SOURCE = 18
formal CLAIM = 104
formal EVIDENCE_SUPPORT = 208
formal atomic transactions = 104

DIRECT_RESULT = 104
METHOD_BOUNDARY = 104
invalid role sets = 0
incomplete transactions = 0
formal foreign-key errors = 0
```

### 3.3 Source authority joins and provenance

Independently confirmed:

```text
formal source -> bibliographic row exactly one = 18/18
formal source -> source-basis row exactly one = 18/18
formal source -> E0 v2 source identity exactly one = 18/18

provenance composite keys unique = 432/432
provenance rows per source = 24 for 18/18 sources
source artifact SHA-256 unique by source = 18/18
source artifact hash matches E0 local-fulltext hash = 18/18
```

The composite provenance key correction is valid:

```text
(source_candidate_fingerprint_sha256, field_name)
```

A source-only direct provenance join would incorrectly be one-to-many.

### 3.4 Independence controls

Independently recomputed from the formal registries:

```text
dataset families = 18
independence clusters = 18
COUNT_AS_INDEPENDENT clusters = 16
UNRESOLVED_DO_NOT_COUNT clusters = 2

claims in count-eligible clusters = 96
claims in unresolved clusters = 8
```

The reported `63 YES / 41 NO` inferential-null split could not be independently
reopened because the Stage2F-D semantic ledger was not included in the uploaded
review package.

### 3.5 Expected graph cardinalities

Using the proposed five node types and five directed relation types, independent
recomputation confirms:

```text
SOURCE nodes = 18
CLAIM nodes = 104
EVIDENCE_SUPPORT nodes = 208
DATASET_FAMILY nodes = 18
INDEPENDENCE_CLUSTER nodes = 18
TOTAL EXPECTED NODES = 366

ASSERTS = 104
SUPPORTS = 208
LOCATED_IN = 208
BELONGS_TO_DATASET_FAMILY = 104
BELONGS_TO_CLUSTER = 104
TOTAL EXPECTED EDGES = 728
```

All 728 proposed typed edge triples are unique. No source-target pair requires
multiple relation types in the current baseline.

These remain expected materialization invariants, not materialized facts.

### 3.6 Scope and stage boundary

The uploaded design files consistently state:

```text
DESIGN_ONLY
MATERIALIZATION_PERFORMED = NO
GRAPH_OR_INDEX_CREATED = NO
STAGE2G_B = NOT_AUTHORIZED
STAGE2G_C = NOT_AUTHORIZED
```

No graph, KB, embedding, retrieval index, adapter, model, API, or experiment
artifact is present among the uploaded Stage2G-A outputs.

## 4. Blocking finding 1:
## Normative field mapping is incomplete

The architecture document states that the normalized package and lossless lineage
sidecar must retain the following EVIDENCE_SUPPORT fields:

```text
formal_evidence_id
formal_claim_id
formal_source_id
prospective_identity_local_key
exact_frozen_upstream_locator_association_key
claim_key
support_role
locator_fingerprint_sha256
locator_type
source_artifact_sha256
evidence_full_fingerprint_sha256
evidence_visible_token
admission_status
pdf_artifact_reference
pdf_page_1based
printed_page_label
section
table_or_figure
result_anchor
source_evidence_text_status
locator_status
locator_note
```

The normative field-mapping matrix omits at least:

```text
prospective_identity_local_key
claim_key
evidence_visible_token
admission_status
locator_note
```

A Stage2G-B implementation following the matrix would therefore not satisfy the
architecture's own lossless-lineage contract.

### Retrieval-record mismatch

The retrieval policy declares that every future retrieval record must contain:

```text
record_id
formal_source_id
direct_result_formal_evidence_id
method_boundary_formal_evidence_id
successor_candidate_key
exact upstream locator keys
source_artifact_sha256
dataset_family_id
independence_cluster
inferential_status
inferential_null_claim_allowed
retrieval_eligibility
counting_eligibility
admission_status
derived_generation_id
derived_schema_version
```

The retrieval-record rows in the normative mapping matrix omit at least:

```text
successor_candidate_key
both exact upstream locator keys
source_artifact_sha256
inferential_null_claim_allowed
admission_status
derived_generation_id
derived_schema_version
```

Some of these fields appear elsewhere in graph-node or lineage-sidecar mappings,
but the policy explicitly requires them on each retrieval record. Resolvability
through another table is not the same contract as mandatory record-local metadata.

### Atomic-transaction table mismatch

The architecture requires a logical table:

```text
derived_atomic_transactions
```

The mapping matrix does not define a complete normalized transaction-table
mapping. It lacks an explicit transaction surface retaining, at minimum:

```text
transaction_id
formal_claim_id
formal_source_id
direct_result_formal_evidence_id
method_boundary_formal_evidence_id
evidence_count
transaction_status
```

The current retrieval-record mapping uses parts of the transaction ledger, but
that does not materialize the separately required atomic-transaction table.

### Required correction

The mapping matrix must become genuinely normative and complete. Every mandatory
field in the architecture, lineage sidecar, retrieval policy, and normalized
logical-table inventory must have exactly one explicit mapping row or a clearly
specified deterministic bundle rule.

## 5. Blocking finding 2:
## Derived identity rules are underspecified

### Dataset-family and cluster node IDs

The current rule is:

```text
DFM: + RFC3986 percent-encoding of exact dataset_family_id
ICL: + RFC3986 percent-encoding of exact independence_cluster
```

This does not fully freeze:

```text
input Unicode normalization
UTF-8 encoding rule
RFC3986 safe-character set
percent-hex case
handling of existing percent signs
empty/invalid input behavior
collision check and fail-closed behavior
```

Different libraries can produce different encodings unless these details are
frozen.

### Derived edge IDs

The current rule says that a derived edge ID is SHA-256 of a versioned,
length-prefixed payload containing:

```text
schema version
relation type
source node ID
target node ID
```

But it does not freeze:

```text
profile/version literal
exact field names
exact field order
normalization rules
serialization syntax
encoding/newline/BOM rules
full-hash versus visible-ID form
collision handling
formal derived-edge ID namespace
```

The rule is directionally correct but not yet independently implementable.

### Retrieval-text composition

The policy defines a fixed label order, but the mapping matrix records the
retrieval text source only as:

```text
MULTIPLE_ALLOWLISTED_INPUTS
mapped eligible fields
```

The exact field-to-label binding and deterministic treatment of missing values
must be explicit in the normative mapping or an incorporated serialization
profile.

## 6. Blocking finding 3:
## Independent evidence package is incomplete

Nine non-self manifest artifacts were not uploaded:

```text
stage2g_a_downstream_materialization_architecture_and_isolation_design_only_codex_instruction_v1.md

stage2f_d_successor_pre_admission_candidate_ledger_v2.tsv
stage2f_d_successor_locator_association_map_v2.tsv

lightrag/lightrag.py
lightrag/base.py
lightrag/namespace.py
lightrag/kg/networkx_impl.py
lightrag/kg/nano_vector_db_impl.py
lightrag/kg/json_kv_impl.py
```

The Stage2F-D file hashes match prior frozen manifests, so their identity is
stable, but their content was not reopened in this review. Consequently the
following could not be independently recomputed from raw authority rows:

```text
formal claim -> semantic row exactly one = 104/104
formal evidence -> locator row exactly one = 208/208
inferential-null YES/NO = 63/41
all claimed Stage2F-D semantic field mappings
```

The six LightRAG code files are essential evidence for the capability matrix.
Without their content, this review cannot independently confirm the exact
line-number claims concerning:

```text
fixed-field custom-KG projection
undirected NetworkX graph
vector metadata filtering
cross-storage write order
persistence callback behavior
namespace handling
rollback and generation-switch absence
```

The conservative decision to block Stage2G-B remains safe, but Stage2G-A cannot
claim independently reviewed closure of that capability analysis until these
files are supplied or an equivalent frozen source-excerpt audit package is
provided.

## 7. Non-blocking consistency note

The acceptance matrix row `DIN-024` remains:

```text
PASS_PENDING_MANIFEST_FINALIZATION
```

although the manifest now exists and is valid.

Because the matrix was frozen before manifest creation, the final GPT review can
resolve this check without retroactively modifying v1. If a bounded v2 correction
package is created for the blocking issues above, the new matrix should record
the finalized state explicitly.

## 8. Current authority

No Stage2F authority is changed:

```text
Stage2F-D v2 = AUTHORITATIVE
Stage2F-E0 = CLOSED_AND_FROZEN
Stage2F-E = CLOSED_AND_FROZEN

FORMAL SOURCE = 18
FORMAL CLAIM = 104
FORMAL EVIDENCE_SUPPORT = 208
ATOMIC TRANSACTIONS = 104
```

The following Stage2G-A decisions remain acceptable foundations:

```text
layered authority model
derived graph and retrieval as rebuildable non-authority views
one claim per graph/retrieval transaction
evidence-support nodes retained
63 inferential-null claims not automatically promoted
counting by independence cluster
legacy and authority isolation
versioned inactive staging
atomic generation-switch requirement
best-effort deletion rejected as rollback
current default LightRAG direct materialization blocked
```

The `63` value remains pending raw-ledger independent reconfirmation in this review.

## 9. Required bounded next step

```text
NEXT_READINESS =
READY_FOR_STAGE2G_A_BOUNDED_MAPPING
_DERIVED_ID_PROFILE
_AND_REVIEW_EVIDENCE_CORRECTION_PLANNING_ONLY
```

The correction may:

1. produce a complete v2 formal-to-derived field-mapping matrix;
2. freeze an exact derived-node/edge/retrieval serialization and ID profile;
3. add all mandatory evidence-lineage, transaction, and retrieval metadata fields;
4. update the acceptance invariant matrix;
5. provide the missing frozen Stage2F-D and LightRAG capability-evidence inputs
   for independent review;
6. create a versioned correction note, summary, and non-circular manifest.

It must not:

```text
create graph nodes or edges
create a KB or retrieval index
create embeddings
write to LightRAG
create an adapter prototype
modify Stage2F-D, E0, or E
change 18/104/208/104
change inferential or independence decisions
authorize Stage2G-B or Stage2G-C
run models, APIs, or experiments
```

A new Codex instruction must not be generated until the user confirms the bounded
correction scope, outputs, stop conditions, and independent-review method.
