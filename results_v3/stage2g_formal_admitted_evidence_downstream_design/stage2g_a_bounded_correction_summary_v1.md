# Stage2G-A Bounded Correction Summary v1

## Outcome

Batch C2 corrects the bounded mapping, derived-ID profile, serialization, and
review-evidence gaps raised by:

```text
GPT_INDEPENDENT_STAGE2G_A_DESIGN_REVIEW_STATUS =
FAILED_CLOSED_WITH_BOUNDED_MAPPING_AND_REVIEW_EVIDENCE_CORRECTION_REQUIRED
```

The correction basis is the unchanged Stage2G-A v1 design package, the detailed
C1 v1 execution specification, and the independently approved concise C1 v2
wrapper.

## Created scope

```text
correction-package files = 9
review-evidence copies = 9
Batch C2 total files = 18
Batch C2 created directories = 1
```

The correction manifest is created last. This summary intentionally omits its
self-hash.

## Corrected design results

```text
mapping rows = 124
mapping evidence-lineage omissions = 0
mapping atomic-transaction omissions = 0
mapping retrieval-metadata omissions = 0
mapping retrieval-label omissions = 0

derived_schema_version =
stage2g_a_formal_derived_schema_v1

node profile =
stage2g_a_derived_node_identity_profile_v1

edge profile =
stage2g_a_derived_edge_identity_profile_v1

retrieval profile =
stage2g_a_retrieval_serialization_profile_v1
```

Node IDs use NFC-gated RFC3986 byte percent-encoding with uppercase hex and
typed namespaces. Edge and retrieval identities use exact UTF-8
length-framing, lowercase SHA-256 full fingerprints, and uppercase 24-character
visible tokens. Duplicate canonical edges within one generation fail closed.
The retrieval fingerprint separately binds the complete eight-field boundary
bundle.

```text
conformance vectors = 19
positive vectors replayed exactly = 14/14
failure vectors rejected = 5/5
profile collisions = 0

review evidence original/copy presence = 9/9
review evidence SHA-256 equality = 9/9
review evidence byte-size equality = 9/9
```

The nine copies are non-authority review inputs. The GPT reviewer must still
open and independently inspect them; copy integrity alone is not substantive
review.

## Revalidated unchanged baselines

```text
formal SOURCE / CLAIM / EVIDENCE_SUPPORT / atomic transactions =
18 / 104 / 208 / 104

inferential-null NO / YES = 41 / 63
count-eligible / unresolved clusters = 16 / 2
claims in count-eligible / unresolved clusters = 96 / 8

validated expected graph nodes / edges = 366 / 728
```

The graph counts remain expected materialization invariants, not materialized
facts.

## Isolation and pending status

```text
Stage2G-A v1 files modified = 0
Stage2F-D / Stage2F-E0 / Stage2F-E authority files modified = 0
graph / KB / embedding / vector-index outputs = 0
LightRAG writes / adapters / models / APIs / experiments = 0
```

Stage2G-B remains blocked on lossless typed lineage, directed relations,
cross-store atomicity, versioned generation switching, reliable rollback,
idempotent replay, and partial-write detection. Existing capability results
marked `LOSSY`, `UNSUPPORTED`, or `UNKNOWN` are not implementation
authorization.

```text
STAGE2G_A_BOUNDED_CORRECTION_STATUS =
COMPLETED_PENDING_GPT_INDEPENDENT_REVIEW

STAGE2G_A = NOT_YET_CLOSED_OR_FROZEN
STAGE2G_B_MATERIALIZATION = NOT_AUTHORIZED
STAGE2G_C_RETRIEVAL_INDEX = NOT_AUTHORIZED
```
