# Stage 2F formal identity and provenance contract v1

## 0. Contract status

This document defines future identifier formats and provenance behavior. It does not allocate any identifier. All examples are templates with placeholders, not identifiers for current sources, claims, or evidence.

```text
FORMAL_SOURCE_ID = NOT_ASSIGNED
FORMAL_CLAIM_ID = NOT_ASSIGNED
FORMAL_EVIDENCE_RECORD_ID = NOT_ASSIGNED
```

## 1. Future identifier formats

### 1.1 Source identifier

Template:

```text
SRC-{B32_12_OF_CANONICAL_BIBLIOGRAPHIC_FINGERPRINT}
regex: ^SRC-[A-Z2-7]{12}$
```

Fingerprint inputs, after normalization: DOI when valid; otherwise ordered authors, normalized full title, publication year, venue, and stable full-text/bibliographic fingerprint. Mutable paths, local filenames, and timestamps are excluded.

### 1.2 Claim identifier

Template:

```text
CLM-{SOURCE_TOKEN}-{B32_12_OF_ATOMIC_CLAIM_FINGERPRINT}
regex: ^CLM-[A-Z2-7]{12}-[A-Z2-7]{12}$
```

Claim fingerprint inputs: source identity; factor identity and level; outcome identity and measurement method; polarity/result direction; support statement type; critical conditions; species/life stage; culture system/system scope; duration; causal isolation; experimental-unit boundary. Allowed/forbidden conclusion text is normalized into constraint tokens rather than free-text order.

### 1.3 Evidence-record identifier

Template:

```text
EVR-{SOURCE_TOKEN}-{CLAIM_TOKEN}-{B32_10_OF_LOCATOR_RESULT_FINGERPRINT}
regex: ^EVR-[A-Z2-7]{12}-[A-Z2-7]{12}-[A-Z2-7]{10}$
```

Evidence fingerprint inputs: source artifact fingerprint, claim fingerprint, page/section/table/figure/span locator, support type, and statistical/descriptive result identity.

No template is instantiated in Stage2F design.

## 2. Identity stability

1. IDs are content-derived from normalized identity fields and are independent of row order, filenames, storage paths, and ingestion date.
2. Correcting presentation-only metadata does not change an ID.
3. Correcting identity-bearing metadata creates a replacement record and a `supersedes`/alias edge; the old record is never silently overwritten.
4. Claim wording may be edited without ID change only when its normalized relation, conditions, polarity, and boundary fingerprint are unchanged.
5. A change to factor, outcome, polarity/statement type, critical conditions, causal isolation, unit structure, or support class creates a new claim identity.
6. A changed locator or statistical result creates a new evidence-record identity, with the old version retained as superseded/withdrawn.

Collision handling: compare the full SHA-256 fingerprint before accepting a truncated token. A collision extends the visible token length deterministically; it never appends a mutable sequence number.

## 3. Versioning contract

Each record has:

- immutable `*_id` for a stable semantic identity;
- `record_version` using semantic versioning;
- immutable creation event;
- append-only change events;
- optional `supersedes_id` for identity-changing correction;
- `effective_status` (`DRAFT_PRE_ADMISSION`, `ACTIVE`, `SUPERSEDED`, `WITHDRAWN`).

Suggested version semantics:

- PATCH: non-semantic metadata/format clarification;
- MINOR: additional locator/provenance detail without broadening the claim;
- MAJOR: schema migration or constraint change that still preserves the same identity fingerprint;
- new ID: any identity-bearing semantic change.

## 4. Duplicate-source resolution

Resolution order:

1. exact normalized DOI match;
2. exact bibliographic fingerprint match;
3. full-text artifact fingerprint plus compatible metadata;
4. manual/authorized duplicate review when conflicting.

Rules:

- One canonical source record is active; duplicate inputs become aliases with preserved provenance.
- DOI mismatch, title/author conflict, or incompatible full-text fingerprint is `BLOCKED_SOURCE_IDENTITY`.
- Two papers from one dataset are not duplicate sources; they share `dataset_family_id` and an independence cluster.
- No duplicate merge may erase an object, working-row link, authority, recovery status, or source-internal conflict flag.

## 5. Cardinality contract

### One source -> many claims

Expected. Each claim is atomic and independently bounded. Source identity is reused; it is not duplicated for each claim.

### One working row -> multiple claims

Allowed only when an authoritative verification history has already split genuinely different outcome/relation identities and every resulting claim can pass atomicity and locator gates. The mapping is one-to-many and preserves the original working row. This rule describes architecture; it does not authorize a new split.

### Multiple verification objects -> one claim candidate

Allowed when objects are semantic duplicates or complementary verification attempts for the same atomic relation. Their provenance remains many-to-one; object count is not inflated into claim count.

### One verification object -> multiple formal records

Normal cross-layer behavior is one reused/created source record, at most one atomic claim, and one or more evidence-support records. If one object contains multiple atomic relations, it is blocked until an explicitly authorized decomposition is recorded; the current design does not perform that decomposition.

## 6. Provenance event model

Every future canonical record carries an append-only provenance chain:

| Field | Requirement |
|---|---|
| `origin_stage` | Stage2C/2D reconstruction, Stage2E verification, or future admission stage |
| `origin_artifact` | File name, version, and SHA-256 |
| `origin_row_reference` | Verification object and working-row reference where applicable |
| `transformation_type` | copy, normalization, mapping, split, merge, correction |
| `transformation_rule_version` | Exact protocol/schema version |
| `actor_type` | User, GPT delegated by user, deterministic materialization |
| `adjudication_authority` | Exact controlled Stage2E authority |
| `historical_text_recovery_status` | Exact recovery status |
| `verbatim_text_status` | Separate explicit status |
| `input_hashes` / `output_hash` | Immutable artifact integrity |
| `timestamp` | Event time; never part of semantic identity |
| `notes` | Bounded explanation; cannot override structured fields |

## 7. Authority preservation

Exact values must be retained:

- `USER_DIRECT`
- `USER_DIRECT_PRIOR_FROZEN`
- `GPT_DELEGATED_BY_USER`

They are not ranked into a generic `VERIFIED` authority. `GPT_DELEGATED_BY_USER` records additionally retain the user delegation basis and the frozen academic reconciliation artifact. Delegation does not become `USER_DIRECT` through materialization.

## 8. Semantic recovery versus verbatim text

The following fields are orthogonal:

```text
historical_text_recovery_status
verbatim_text_status
semantic_summary
source_locator_status
```

For `SEMANTICALLY_RECOVERED_ONLY`:

- `verbatim_text_status` must be `NOT_RECOVERED` unless a later authorized process locates actual historical final text;
- the semantic summary is labeled reconstructed/recovered;
- source facts later located in a PDF are source evidence, not historical-verbatim recovery;
- user-interface labels, exports, and citations must not say “verbatim frozen text.”

The current 46-object ledger contains 46 `SEMANTICALLY_RECOVERED_ONLY` objects. This fact is a provenance constraint, not an audit result.

## 9. Dataset-family and independence contract

1. `dataset_family_id` represents experimental-data identity, not publication identity.
2. `independence_cluster` groups records that must not be counted as independent replications.
3. Multiple claims from one dataset may be distinct claims but contribute one dataset to evidence-independence counts for the relevant relation family.
4. Shared-data risk values (`POSSIBLE`, `CONFIRMED`, `UNCERTAIN`) must survive source merge, claim materialization, and evidence export.
5. Evidence summaries report both record count and unique independence-cluster count.

## 10. Special-object provenance

### S2E-B3-06A / S2E-B3-06B

Both point to the same source/factor and working reference but retain separate outcome identities. Their future claim fingerprints differ by ammonia versus nitrite removal. Their evidence may share a locator group; descriptive-only status and component scope are inherited by both.

### S2E-B3-07A / S2E-B3-07B

Both point to the same source/factor and working reference but differ by latency versus total feeding time. Their claim fingerprints differ by outcome. Shared confounding tokens are identical and mandatory.

### S2E-B2-10

Preserve:

```text
working_row_link_status = NO_BASELINE_ROW
reverse_mapping = UNMAPPED_WITH_HIGH_CONFIDENCE
origin_verification_object = S2E-B2-10
```

This absence is valid provenance. It must not create a fictitious working row and does not by itself block a future audit.

### HOLD-H1 / HOLD-H2 / all HOLD

HOLD objects live in the immutable verification/exclusion history. They receive no claim or evidence IDs and cannot be admitted. `HOLD-H1` retains its source-internal survival conflict; `HOLD-H2` retains mixed/time-dependent direction and unresolved experimental-unit independence. All six HOLD reasons remain queryable.

## 11. Negative provenance constraints

The system must reject any transaction that:

- changes or drops a Stage2E object ID;
- replaces a working-row absence with a fabricated row;
- relabels delegated authority;
- relabels semantic recovery as verbatim;
- loses a forbidden extrapolation or methodological boundary;
- counts shared-data records as independent evidence;
- assigns an identifier before an authorized admission transaction;
- mutates an existing Stage2E artifact.

## 12. Current-stage invariant

```text
IDENTITY_FORMATS_DESIGNED = YES
IDENTIFIERS_INSTANTIATED = 0
FORMAL_RECORDS_CREATED = 0
FORMAL_ADMISSION_PERFORMED = NO
```
