# Stage2G-A Design Summary v1

## 1. Scope and status

~~~text
STAGE = STAGE2G_A
EXECUTION_MODE = DESIGN_ONLY
BATCH = 2

STAGE2G_A_DESIGN_STATUS =
COMPLETED_PENDING_GPT_INDEPENDENT_REVIEW

STAGE2G_A = NOT_YET_CLOSED_OR_FROZEN
~~~

This batch created specifications and audit matrices only. It did not create or
initialize a graph, KB, embedding, vector index, retrieval index, LightRAG
workspace, adapter prototype, fixture, sample materialization, model output, API
output, experiment output, or reasoning path.

## 2. Layered authority decision

~~~text
IDENTITY_AND_ADMISSION_AUTHORITY =
Stage2F-E formal registries

SEMANTIC_AND_LOCATOR_AUTHORITY =
Stage2F-D v2 successor semantic and locator artifacts

SOURCE_METADATA_AUTHORITY =
Stage2F-E0 bibliographic, provenance, source-basis, and canonical-payload artifacts

AUTHORITY_BINDING =
Stage2F-E manifest
+ formal foreign keys
+ exact frozen upstream keys
+ final Stage2F-E closure decision

DERIVED_GRAPH = NON_AUTHORITATIVE_REBUILDABLE_VIEW
RETRIEVAL_PROJECTION = NON_AUTHORITATIVE_REBUILDABLE_VIEW
~~~

Stage2F-D and E0 remain frozen semantic carriers. They do not become competing
formal identity authorities.

## 3. Read-only preflight results

### 3.1 Manifest integrity

~~~text
Stage2F-E non-self manifest rows checked = 23
missing = 0
hash mismatches = 0
size mismatches = 0

Stage2F-E0 non-self manifest rows checked = 27
missing = 0
hash mismatches = 0
size mismatches = 0
~~~

### 3.2 Formal population

~~~text
formal SOURCE = 18
formal CLAIM = 104
formal EVIDENCE_SUPPORT = 208
formal atomic transactions = 104

DIRECT_RESULT = 104
METHOD_BOUNDARY = 104
invalid or incomplete transactions = 0
formal foreign-key errors = 0
~~~

### 3.3 Exact joins

~~~text
formal source to bibliographic row exactly one = 18/18
formal source to source-basis row exactly one = 18/18
formal source to E0 v2 canonical payload exactly one = 18/18

metadata provenance composite keys unique = 432/432
metadata provenance rows per source = 24 for 18/18 sources
deterministic source provenance bundle exactly one = 18/18

formal claim to frozen semantic row exactly one = 104/104
formal evidence to frozen locator row exactly one = 208/208

zero-match joins = 0
multiple matches at the defined join grain = 0
key mismatches = 0
hash mismatches = 0
~~~

The metadata provenance ledger is intentionally one row per source and field. A
source-key-only direct join would be one-to-many. The design therefore freezes
the correct composite key:

~~~text
(source_candidate_fingerprint_sha256, field_name)
~~~

Twenty-four unique field provenance rows are deterministically sorted into one
lossless provenance bundle per source.

No fuzzy, title-based, row-order, positional, neighboring-claim, or model-assisted
join was used.

## 4. Graph schema decision

The proposed schema uses:

~~~text
SOURCE
CLAIM
EVIDENCE_SUPPORT
DATASET_FAMILY
INDEPENDENCE_CLUSTER
~~~

and:

~~~text
ASSERTS
SUPPORTS
LOCATED_IN
BELONGS_TO_DATASET_FAMILY
BELONGS_TO_CLUSTER
~~~

Formal source, claim, and evidence IDs remain graph node IDs verbatim. Dataset
families and independence clusters use separate typed namespaces.

Read-only recomputation validates these future materialization expectations:

~~~text
EXPECTED_GRAPH_NODES = 366
EXPECTED_GRAPH_EDGES = 728
~~~

All 728 typed edge triples are unique and no source-target pair requires multiple
relation types in the current five-relation baseline.

These are validated expected materialization cardinalities. They are not
materialized facts and have not received a materialization PASS.

Atomic transactions, source artifacts, and locators remain complete sidecar or
node-property records rather than additional baseline graph nodes. This decision
does not discard their lineage.

## 5. Inferential and independence policy

Read-only recomputation produced:

~~~text
inferential_null_claim_allowed YES = 63
inferential_null_claim_allowed NO = 41

dataset families = 18
independence clusters = 18
count-eligible clusters = 16
unresolved-do-not-count clusters = 2

claims mapped to count-eligible clusters = 96
claims mapped to unresolved clusters = 8
~~~

The two unresolved clusters contain seven and one claim respectively. They remain
UNRESOLVED_DO_NOT_COUNT.

The policy keeps separate:

~~~text
inferential_status
retrieval_eligibility
counting_eligibility
~~~

All 104 claims, including the 63 inferential-null-allowed claims, are eligible for
a future deterministic retrieval representation only with their frozen
boundaries. Automatic causal, prescriptive, or missing-relation promotion is
forbidden.

The upstream ledger has no field literally named missing_relation_boundary.
Therefore no such content is invented. The actual frozen boundary bundle is
retained.

## 6. Retrieval design

The proposed retrieval unit is one complete formal claim transaction:

~~~text
1 formal claim
1 formal source
1 DIRECT_RESULT evidence support
1 METHOD_BOUNDARY evidence support
1 dataset family
1 independence cluster
~~~

Expected future retrieval records:

~~~text
EXPECTED_RETRIEVAL_RECORDS = 104
~~~

No retrieval records or embeddings were created.

Formal IDs, evidence roles, source artifact hash, locator keys, inferential
status, retrieval eligibility, and counting eligibility remain mandatory
machine-readable metadata.

## 7. LightRAG read-only capability findings

The current default local path was inspected without calling a write interface.

| Capability | Result |
|---|---|
| Lossless typed-node preservation across graph/vector | LOSSY |
| Complete evidence-lineage preservation | LOSSY |
| Formal node-ID preservation when formal ID is entity_name | PASS |
| Directed relations in default NetworkX graph | LOSSY |
| Cross graph/KV/vector atomic commit | UNSUPPORTED |
| Namespace isolation by working_dir plus prefix | SUPPORTED |
| Versioned generation switch | UNSUPPORTED |
| Reliable rollback | UNSUPPORTED |
| End-to-end idempotent replay | UNKNOWN |
| Partial-write detection | UNSUPPORTED |

Key implementation evidence:

- custom-KG rebuilds fixed node and edge dictionaries rather than retaining all
  input lineage fields;
- vector metadata is filtered by configured meta_fields;
- default NetworkXStorage initializes nx.Graph, not a directed graph;
- chunk, graph, KV, and vector writes occur in separate operations;
- persistence callbacks are gathered without a common transaction decision;
- exception handling may persist partial updates;
- no active-generation switch or coordinated rollback is present.

Consequently:

~~~text
CURRENT_DEFAULT_LIGHTRAG_DIRECT_MATERIALIZATION =
FAILED_CLOSED_FOR_STAGE2G_B_IMPLEMENTATION
~~~

This is an implementation blocker, not a reason to perform a prototype write.

## 8. Isolation and transaction design

The preferred future architecture is:

~~~text
formal authority inputs
→ deterministic normalized derived package
→ isolated versioned generation
→ complete validation
→ immutable generation manifest
→ atomic active-generation switch
→ rebuildable graph and retrieval projections
~~~

It remains BACKEND_CAPABILITY_DEPENDENT.

Rollback must switch back to a previous immutable validated generation. Deleting
partially written records is not accepted as rollback.

Current Stage2G-B readiness:

~~~text
BLOCKED_PENDING_BACKEND_AND_ADAPTER_CONTRACT
~~~

## 9. Design outputs

Batch 2 output set:

~~~text
1. stage2g_a_authority_schema_and_field_mapping_v1.md
2. stage2g_a_formal_to_derived_field_mapping_v1.tsv
3. stage2g_a_inference_independence_and_retrieval_policy_v1.md
4. stage2g_a_isolation_transaction_and_rollback_contract_v1.md
5. stage2g_a_acceptance_invariant_matrix_v1.tsv
6. stage2g_a_design_summary_v1.md
7. stage2g_a_design_manifest_v1.tsv
~~~

Files 1–6 are frozen before file 7 is created. The design manifest is created
last. This summary intentionally omits the design-manifest self-hash.

The Batch 1 instruction is recorded as FROZEN_GOVERNANCE_INPUT, not as a Batch 2
new output.

## 10. Active blockers

No blocker prevents completion of the Stage2G-A design package.

The following block Stage2G-B implementation:

~~~text
B2G-001 current custom-KG projection is lineage-lossy
B2G-002 default NetworkX graph is undirected
B2G-003 cross-storage atomic commit is unsupported
B2G-004 generation switch is unsupported
B2G-005 reliable rollback is unsupported
B2G-006 end-to-end idempotent replay is unknown
B2G-007 partial-write detection is unsupported
~~~

Unknown or unsupported capabilities may not be treated as implicitly available.

## 11. Scope verification

~~~text
authority artifacts modified = 0
legacy artifacts modified = 0
unrelated worktree artifacts modified = 0

graph artifacts created = 0
KB artifacts created = 0
embedding artifacts created = 0
vector or retrieval indexes created = 0
LightRAG workspaces created = 0
adapter code or prototypes created = 0
model or API outputs created = 0
experiment outputs created = 0
reasoning paths created = 0
~~~

## 12. Terminal status

~~~text
STAGE2G_A_DESIGN_STATUS =
COMPLETED_PENDING_GPT_INDEPENDENT_REVIEW

STAGE2G_A = NOT_YET_CLOSED_OR_FROZEN

NEXT_READINESS =
READY_FOR_GPT_INDEPENDENT_STAGE2G_A_DESIGN_REVIEW_ONLY

STAGE2G_B_MATERIALIZATION = NOT_AUTHORIZED
STAGE2G_C_RETRIEVAL_INDEX = NOT_AUTHORIZED
~~~
