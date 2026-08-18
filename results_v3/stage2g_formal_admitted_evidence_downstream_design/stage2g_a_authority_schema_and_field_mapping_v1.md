# Stage2G-A Authority, Schema, and Field-Mapping Design v1

## 1. Status and scope

~~~text
STAGE2G_A_DESIGN_COMPONENT = AUTHORITY_SCHEMA_FIELD_MAPPING
EXECUTION_MODE = DESIGN_ONLY
MATERIALIZATION_PERFORMED = NO
GRAPH_OR_INDEX_CREATED = NO
~~~

This document freezes a design for deterministic downstream derivation from the
formally admitted evidence package. It does not authorize or perform Stage2G-B.

## 2. Layered authority model

~~~text
IDENTITY_AND_ADMISSION_AUTHORITY =
Stage2F-E formal registries

SEMANTIC_AND_LOCATOR_AUTHORITY =
Stage2F-D v2 successor semantic and locator artifacts

SOURCE_METADATA_AUTHORITY =
Stage2F-E0 bibliographic, metadata-provenance, source-basis, and canonical-payload artifacts

AUTHORITY_BINDING =
Stage2F-E manifest
+ formal foreign keys
+ exact frozen upstream keys
+ Stage2F-E final closure decision

DERIVED_GRAPH = NON_AUTHORITATIVE_REBUILDABLE_VIEW
RETRIEVAL_PROJECTION = NON_AUTHORITATIVE_REBUILDABLE_VIEW
LIGHTRAG_COMPATIBILITY_PROJECTION = NON_AUTHORITATIVE_BACKEND_DEPENDENT_VIEW
RETRIEVAL_INDEX = NON_AUTHORITATIVE_REBUILDABLE_INDEX
MODEL_OUTPUT = NON_AUTHORITATIVE
~~~

Stage2F-D and E0 provide frozen semantic carriers; they do not override formal
identity or admission. A downstream record starts from a formal record and
reaches semantic content only through an exact key path.

## 3. Read-only integrity results

### 3.1 Manifest closure

| Manifest | Non-self rows checked | Missing | Hash mismatch | Size mismatch | Result |
|---|---:|---:|---:|---:|---|
| Stage2F-E formal admission manifest v1 | 23 | 0 | 0 | 0 | PASS |
| Stage2F-E0 input closure manifest v3 | 27 | 0 | 0 | 0 | PASS |

Manifest self-rows were excluded from self-hash and self-size validation, as
required by the frozen non-circular manifest design.

### 3.2 Formal populations and foreign keys

| Population | Recomputed |
|---|---:|
| Formal SOURCE | 18 |
| Formal CLAIM | 104 |
| Formal EVIDENCE_SUPPORT | 208 |
| Formal atomic transactions | 104 |
| DIRECT_RESULT evidence | 104 |
| METHOD_BOUNDARY evidence | 104 |
| Incomplete or invalid transactions | 0 |
| Claim foreign-key errors | 0 |
| Evidence foreign-key errors | 0 |

All formal IDs are unique at their entity grain. All 18 source, 104 claim, and
208 evidence fingerprints match exactly one Stage2F-E0 v2 canonical identity
payload, and their visible tokens agree with the formal-ID suffixes.

## 4. Exact deterministic connection chains

### 4.1 SOURCE join and provenance grain correction

The bibliographic ledger and source-basis ledger each contain one row per source.
The metadata provenance ledger intentionally contains one row per source and
metadata field. Therefore a source-key-only join directly to provenance is
one-to-many and must not be misreported as one-to-one.

The valid exact chain is:

~~~text
formal_source_id
→ source_candidate_key
→ exactly one bibliographic metadata row
→ exactly one source identity-basis row
→ exactly one E0 v2 source canonical-payload row
→ exactly 24 provenance rows keyed by
  (source_candidate_fingerprint_sha256, field_name)
→ exactly one deterministically ordered provenance bundle
~~~

Read-only result:

~~~text
bibliographic row joins exactly one = 18/18
source-basis row joins exactly one = 18/18
source canonical-payload joins exactly one = 18/18
provenance composite keys unique = 432/432
provenance rows per source = 24/24 for 18/18 sources
deterministic provenance bundles exactly one = 18/18
source artifact bindings exactly one = 18/18
~~~

The bundle is sorted by field_name and preserves every original provenance row.
It is a deterministic representation, not a replacement authority artifact.

### 4.2 CLAIM join

~~~text
formal_claim_id
→ successor_candidate_key
→ Stage2F-D v2 successor semantic ledger
~~~

Read-only result:

~~~text
exactly one semantic row = 104/104
pre-admission fingerprint match = 104/104
zero matches = 0
multiple matches = 0
~~~

### 4.3 EVIDENCE_SUPPORT join

~~~text
formal_evidence_id
→ exact_frozen_upstream_locator_association_key
→ Stage2F-D v2 locator association map
~~~

The locator key is verified as the exact composition:

~~~text
successor_candidate_key
| locator_role
| locator_candidate_fingerprint_sha256
~~~

Read-only result:

~~~text
exactly one locator row = 208/208
locator fingerprint match = 208/208
source artifact SHA-256 match = 208/208
zero matches = 0
multiple matches = 0
~~~

No fuzzy, title-based, row-order, positional, neighboring-claim, or model-assisted
join is permitted.

## 5. Normalized derived package

Before any backend projection, a future Stage2G-B must produce a lossless,
deterministically ordered normalized package with these logical tables:

~~~text
derived_sources
derived_claims
derived_evidence_supports
derived_atomic_transactions
derived_dataset_families
derived_independence_clusters
derived_graph_nodes
derived_graph_edges
derived_retrieval_records
derived_lineage_sidecar
~~~

The normalized package is non-authoritative but must be sufficient to reproduce
every graph and retrieval projection without rereading legacy files. Every row
must retain its formal ID or typed derived ID plus source authority references.

## 6. Proposed graph schema

### 6.1 Node identities

| Node type | Node ID rule | Authority role |
|---|---|---|
| SOURCE | formal_source_id verbatim | Formal identity retained |
| CLAIM | formal_claim_id verbatim | Formal identity retained |
| EVIDENCE_SUPPORT | formal_evidence_id verbatim | Formal identity retained |
| DATASET_FAMILY | DFM: plus RFC3986 percent-encoding of exact dataset_family_id | Typed derived identity |
| INDEPENDENCE_CLUSTER | ICL: plus RFC3986 percent-encoding of exact independence_cluster | Typed derived identity |

The original family or cluster string remains a separate verbatim property.
Typed prefixes prevent a family and cluster with the same upstream label from
collapsing into one node.

### 6.2 Proposed relations

| Relation | Source | Target | Cardinality rule |
|---|---|---|---|
| ASSERTS | SOURCE | CLAIM | Exactly one per formal claim |
| SUPPORTS | EVIDENCE_SUPPORT | CLAIM | Exactly two per formal claim, role retained |
| LOCATED_IN | EVIDENCE_SUPPORT | SOURCE | Exactly one per formal evidence |
| BELONGS_TO_DATASET_FAMILY | CLAIM | DATASET_FAMILY | Exactly one per formal claim |
| BELONGS_TO_CLUSTER | CLAIM | INDEPENDENCE_CLUSTER | Exactly one per formal claim |

Relation direction is semantically required even when a backend offers only
undirected storage. A backend that loses direction does not satisfy this schema.

Each normalized derived edge receives a sidecar edge identity computed from a
versioned, length-prefixed canonical payload containing schema version, relation
type, source node ID, and target node ID. Simple string concatenation is
forbidden.

### 6.3 Recomputed expected cardinalities

The frozen inputs establish:

~~~text
SOURCE nodes = 18
CLAIM nodes = 104
EVIDENCE_SUPPORT nodes = 208
DATASET_FAMILY nodes = 18
INDEPENDENCE_CLUSTER nodes = 18
EXPECTED_GRAPH_NODES = 366

ASSERTS edges = 104
SUPPORTS edges = 208
LOCATED_IN edges = 208
BELONGS_TO_DATASET_FAMILY edges = 104
BELONGS_TO_CLUSTER edges = 104
EXPECTED_GRAPH_EDGES = 728
~~~

All 728 proposed typed edge triples are unique. There are no source-target pairs
requiring multiple relation types under this five-relation baseline.

These are:

~~~text
VALIDATED_EXPECTED_MATERIALIZATION_CARDINALITY
_PENDING_STAGE2G_B_EXECUTION
~~~

No node or edge has been created.

## 7. Decisions on possible additional nodes

### 7.1 Atomic transaction

Decision: retain as a normalized sidecar record and claim property, not as a
baseline graph node.

Reason: each transaction is in one-to-one correspondence with a formal claim and
its two evidence supports. A transaction node adds no new traversal distinction
for the current population. The full transaction ledger remains required for
all-or-none validation.

### 7.2 Source artifact

Decision: retain source_artifact_sha256, local artifact reference, and artifact
metadata as properties and lineage-sidecar fields, not as baseline graph nodes.

Read-only evidence shows 18 unique artifact hashes and exactly one artifact hash
per formal source. A later separately authorized schema revision may introduce
artifact-version nodes if one source acquires multiple authoritative artifacts.

### 7.3 Locator

Decision: the EVIDENCE_SUPPORT node is the addressable support-plus-locator
object. Locator details remain on that node and in the lossless sidecar. A
separate locator node would duplicate the current 208 one-to-one evidence-locator
associations.

LOCATED_IN alone is not sufficient to retain locator semantics. It is sufficient
only in combination with evidence properties and the lineage sidecar containing
page, section, table/figure, result anchor, locator fingerprint, and artifact
hash.

## 8. Atomicity and lineage placement

### 8.1 Atomicity

~~~text
one formal_claim_id = one CLAIM node
one formal_claim_id = one retrieval transaction unit
one formal_claim_id = one formal source
one formal_claim_id = one DIRECT_RESULT evidence
one formal_claim_id = one METHOD_BOUNDARY evidence
~~~

No graph description, display string, retrieval text, or model-facing context may
be promoted into a compound authoritative claim.

### 8.2 Evidence lineage

The normalized package and lineage sidecar must retain:

~~~text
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
~~~

Backend graph and vector projections may contain a subset only if formal IDs
provide a deterministic lookup into the complete sidecar. They may never become
the sole lineage store.

## 9. Current LightRAG capability evidence matrix

Scope: current default local path using LightRAG, NetworkXStorage,
NanoVectorDBStorage, and JsonKVStorage. Other backends are UNKNOWN until reviewed
separately.

| Capability | Current implementation evidence | Result | Design consequence |
|---|---|---|---|
| Lossless typed-node preservation across graph and vector layers | lightrag.py 1182–1209 rebuilds nodes with four fixed graph fields; entity vector meta_fields at 389–395 omits entity_type and description, and NanoVectorDB filters to meta_fields at nano_vector_db_impl.py 91–99 | LOSSY | Current custom-KG projection cannot be the lossless package |
| Complete evidence-lineage preservation | lightrag.py 1197–1203 and 1248–1253 retain only fixed node/edge fields | LOSSY | A separate lineage sidecar and adapter contract are mandatory |
| Formal-ID preservation | entity_name is passed as graph node ID at lightrag.py 1185 and 1205–1207; vector metadata retains entity_name, while vector key is derived | PASS | Conditional on using formal IDs verbatim as entity_name and retaining them in retrieval metadata |
| Directed relation preservation in default graph | networkx_impl.py 95 creates nx.Graph, and 167–171 adds an undirected edge | LOSSY | Default NetworkX path fails the directed five-relation schema |
| Same-pair multi-relation preservation | default nx.Graph stores one edge per node pair; relationship vector key at lightrag.py 1281–1293 uses hash of src_id plus tgt_id without relation type | LOSSY | Typed sidecar edge IDs are mandatory; backend must prove multi-relation behavior if schema expands |
| Cross graph/KV/vector atomic commit | custom-KG writes chunks, nodes, edges, entity vectors, and relation vectors in separate steps at lightrag.py 1143–1294; callbacks are gathered later at 1103–1119 | UNSUPPORTED | Current path cannot be a formal materialization transaction |
| Namespace isolation | working_dir is explicit at lightrag.py 74–77; namespace_prefix is applied at 360–415; default files include namespace | SUPPORTED | Use both a unique working directory and unique namespace prefix; this does not provide generation switching |
| Versioned generation switch | No active-generation pointer or atomic namespace alias switch exists in the inspected path | UNSUPPORTED | Stage2G-B requires a separate generation-switch layer |
| Reliable rollback | Exception handling re-raises but finally calls _insert_done after any update at lightrag.py 1296–1301; no coordinated undo exists | UNSUPPORTED | Partial writes cannot be repaired by best-effort deletion |
| Idempotent end-to-end replay | Deterministic hashes and upserts exist, but content-only chunk IDs, pair-only relation IDs, backend variance, and partial-write recovery prevent proof | UNKNOWN | Stage2G-B blocked until adapter/backend-specific conformance validation |
| Partial-write detection | No custom-KG transaction ledger; callback return values are not evaluated by _insert_done | UNSUPPORTED | External generation manifest and completion marker are mandatory |

## 10. Stage2G-B implementation blockers

The following blockers are active for implementation, but not blockers to
completing Stage2G-A design:

~~~text
B2G-001 current custom-KG projection is lineage-lossy
B2G-002 default NetworkX graph is undirected
B2G-003 cross-storage atomic commit is unsupported
B2G-004 generation switch is unsupported
B2G-005 reliable rollback is unsupported
B2G-006 end-to-end idempotent replay remains unknown
B2G-007 partial-write detection is unsupported
~~~

Stage2G-B must fail closed until a separately authorized implementation plan
selects and validates a backend or adapter satisfying these requirements.

## 11. Field-mapping authority

The complete proposed mapping is in:

~~~text
stage2g_a_formal_to_derived_field_mapping_v1.tsv
~~~

That matrix is normative for proposed downstream fields. A future Stage2G-B may
not silently add a model-inferred field or omit a required formal-ID or lineage
field.

## 12. Design decision

~~~text
AUTHORITY_BINDING_DESIGN = PASS
EXACT_JOIN_DESIGN = PASS_WITH_PROVENANCE_COMPOSITE_GRAIN
PROPOSED_GRAPH_SCHEMA = VALIDATED_AS_EXPECTED_NOT_MATERIALIZED
CURRENT_DEFAULT_LIGHTRAG_DIRECT_MATERIALIZATION = BLOCKED
STAGE2G_B = NOT_AUTHORIZED
~~~
