# Stage2G-A Bounded Mapping and Derived-ID Correction Note v1

## Decision basis

```text
GPT_INDEPENDENT_STAGE2G_A_DESIGN_REVIEW_STATUS =
FAILED_CLOSED_WITH_BOUNDED_MAPPING_AND_REVIEW_EVIDENCE_CORRECTION_REQUIRED

STAGE2G_A_STATUS = NOT_YET_CLOSED_OR_FROZEN
STAGE2G_B_MATERIALIZATION = NOT_AUTHORIZED
STAGE2G_C_RETRIEVAL_INDEX = NOT_AUTHORIZED
```

This note records the bounded C2 design correction. It does not claim that the
independent review has passed.

## Mapping corrections

The v1 mapping omitted these evidence-lineage fields identified by review:
`prospective_identity_local_key`, `claim_key`, `evidence_visible_token`,
`admission_status`, and `locator_note`. Mapping v2 adds them as
`MAP-EVR-019` through `MAP-EVR-023`, and adds `pdf_sha256` as
`MAP-EVR-024` to make the source-artifact binding explicit.

The independent `derived_atomic_transactions` logical table is now defined by
`MAP-TX-001` through `MAP-TX-007`:

- `transaction_id`
- `formal_claim_id`
- `formal_source_id`
- `direct_result_formal_evidence_id`
- `method_boundary_formal_evidence_id`
- `evidence_count`
- `transaction_status`

Retrieval-record corrections are `MAP-RET-013` through `MAP-RET-022`.
They bind `formal_claim_id`, `successor_candidate_key`, both role-specific
exact upstream locator keys, `source_artifact_sha256`,
`inferential_null_claim_allowed`, `admission_status`,
`derived_generation_id`, `derived_schema_version`, and the retrieval
serialization profile version. Label-level mappings `MAP-RTL-001` through
`MAP-RTL-014` freeze the authority field, role selection, order, and
missing-value policy for every retrieval-text label.

Coverage audit:

```text
evidence-lineage omissions = 0
atomic-transaction omissions = 0
retrieval-metadata omissions = 0
retrieval-label omissions = 0
mapping rows = 124
mapping columns = 18
duplicate mapping IDs = 0
```

The v1 provenance-grain rule is retained: field provenance uses the exact
`(source_candidate_fingerprint_sha256, field_name)` composite key. The 24
provenance rows per source are not collapsed into a false source-level
one-to-one relationship.

## Deterministic identity and serialization

```text
profile_document_version =
stage2g_a_derived_identity_and_retrieval_profile_v1

derived_schema_version =
stage2g_a_formal_derived_schema_v1

node_identity_profile_version =
stage2g_a_derived_node_identity_profile_v1

derived_edge_identity_profile_version =
stage2g_a_derived_edge_identity_profile_v1

retrieval_serialization_profile_version =
stage2g_a_retrieval_serialization_profile_v1
```

Dataset-family and cluster node IDs require already-NFC input, UTF-8 bytes,
RFC3986 unreserved safe characters, uppercase percent hex, explicit `DFM:` or
`ICL:` namespaces, no truncation, and fail-closed handling for empty,
non-NFC, collision, or backend-length failures.

Edge IDs use a frozen five-field, length-framed canonical payload and lowercase
SHA-256. The visible token is the first 24 hash characters uppercased and the
visible ID is `DGE-` plus that token. A duplicate canonical edge within one
generation fails closed; it is never silently deduplicated.

Retrieval serialization freezes 14 display labels, nested source and locator
orders, and a 25-field canonical payload. All eight boundary fields are
machine-readable payload fields; `retrieval_text` cannot replace them.
Retrieval fingerprints are lowercase SHA-256 and visible tokens are the first
24 hash characters uppercased. The token never replaces `formal_claim_id`.

`derived_generation_id` remains `NOT_ASSIGNED` in Stage2G-A. Stage2G-B must
provide a non-empty NFC UTF-8 value without C0/C1 controls under a separately
frozen build plan.

## Conformance and review evidence

```text
conformance vectors = 19
positive vectors replayed exactly = 14/14
negative vectors rejected = 5/5
profile collisions observed = 0

review evidence originals present = 9/9
review evidence copies present = 9/9
copy SHA-256 matches = 9/9
copy byte-size matches = 9/9
```

The copies are byte-exact, non-authority review inputs. Integrity verification
does not substitute for the GPT reviewer opening and independently inspecting
the two Stage2F-D ledgers and six LightRAG code files.

## Preserved architecture and remaining blockers

No Stage2G-A v1 design file was modified. The accepted architecture remains:
layered authority binding, rebuildable non-authoritative graph and retrieval
views, one atomic transaction per formal claim, inferential-null boundary
retention, cluster-based counting, and fail-closed isolation.

The future Stage2G-B remains blocked until a backend or adapter proves:

- lossless typed-node and evidence-lineage preservation;
- directed relation preservation;
- atomic graph/KV/vector commit or an equivalent immutable-generation design;
- reliable namespace generation switching and rollback;
- idempotent end-to-end replay;
- partial-write detection and completion marking.

Current default LightRAG paths remain blocked where the v1 capability matrix
reports `LOSSY`, `UNSUPPORTED`, or `UNKNOWN`. No adapter prototype or
write experiment was created.

```text
STAGE2G_A_BOUNDED_CORRECTION_STATUS =
COMPLETED_PENDING_GPT_INDEPENDENT_REVIEW
```
