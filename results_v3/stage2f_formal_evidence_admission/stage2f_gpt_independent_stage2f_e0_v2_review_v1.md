# GPT Independent Stage2F-E0 v2 Review

## 1. Independent decision

```text
GPT_INDEPENDENT_STAGE2F_E0_V2_REVIEW_STATUS =
FAILED_CLOSED_WITH_BOUNDED_EVIDENCE_IDENTITY_LINEAGE_CORRECTION_REQUIRED

STAGE2F_E0_CLOSED = NO
FORMAL_ADMISSION_AUTHORIZED = NO
FORMAL_IDS_ASSIGNED = NO
FORMAL_ADMISSION_PERFORMED = NO

STAGE2F_D_V2_AUTHORITY = PRESERVED
ACTIVE_SOURCE_CANDIDATES = 18
ACTIVE_SUCCESSOR_CANDIDATES = 104
LOCATOR_ASSOCIATIONS = 208
READY_FOR_ADMISSION = 104
ADMITTED = 0
```

The v2 bounded correction successfully fixes the profile completeness, raw-input conformance, canonical payload replayability, collision preflight, and non-circular manifest closure problems found in the first E0 review.

However, Stage2F-E0 still cannot be closed because the v1-to-v2 lineage explanation for all 208 EVIDENCE_SUPPORT fingerprints is not independently reproducible and conflicts with the claim that the changes arise only from the profile-version and transitive source/claim fingerprint changes.

This is a bounded E0 lineage/audit blocker. It does not invalidate Stage2F-D v2, the 104 READY candidates, or the v2 canonical payloads themselves.

## 2. Review scope

Reviewed the ten uploaded v2 files together with the mounted E0 v1 files from the previous review.

No web search, Crossref, Scholar, CNKI, OCR, download, API, model run, KB operation, formal admission, or experiment was performed.

The following frozen upstream files listed by the v2 manifest were not included in the uploaded package and could not be reopened independently:

- Stage2F-E0 instruction and execution-decision files;
- Stage2F-B source identity candidate ledger;
- five Stage2F-D v2 ledgers/maps/registers.

Their manifest declarations were reviewed, but their local content was not independently recalculated in this review.

## 3. Confirmed PASS findings

### 3.1 Output scope and manifest closure

```text
new non-manifest deliverables = 9
manifest self = 1
FILES_CREATED = 10
FILES_MODIFIED = 0
```

The manifest uses a non-circular design.

The uploaded manifest raw SHA-256 independently recalculates to:

```text
7b05ffb995391e137de9f0059c2515c90af4b5d608610d1f903ba82b4dd1aab3
```

This matches the terminal handoff.

Thirteen manifest rows whose files were mounted in the review environment were independently checked for both byte size and raw SHA-256. All 13 matched. This includes all nine non-manifest v2 deliverables.

The summary contains no manifest hash, so the v1 circular-reference defect is resolved.

### 3.2 Population and registry consistency

All three v2 registries independently contain:

```text
SOURCE = 18
CLAIM = 104
EVIDENCE_SUPPORT = 208
TOTAL = 330
```

The canonical payload registry and prospective input registry join exactly on all 330 entity/upstream-key pairs.

No differences were found for:

```text
source candidate fingerprint
pre-admission candidate fingerprint
recorded locator association field
support role
locator type
source artifact SHA-256
formal-ID assignment flag
```

### 3.3 Canonical payload replay

For all 330 rows, the review independently confirmed:

1. payload hex decodes as strict UTF-8;
2. decoded bytes match the escaped payload text;
3. ordered normalized fields reconstruct the same canonical payload;
4. SHA-256 of payload bytes matches the recorded full fingerprint;
5. the visible token equals the first 24 hash hex characters in uppercase.

```text
canonical replay failures = 0 / 330
```

All payload field orders match the v2 profile:

```text
17 DOI SOURCE payloads
1 BIBLIOGRAPHIC_FINGERPRINT SOURCE payload
104 CLAIM payloads
208 EVIDENCE_SUPPORT payloads
```

### 3.4 Relationship integrity

The review confirmed:

```text
104 unique claims
208 unique evidence-support records
```

Each claim has exactly:

```text
1 source
1 DIRECT_RESULT evidence
1 METHOD_BOUNDARY evidence
```

All claim-to-source and evidence-to-source/claim fingerprint dependencies point to the correct v2 canonical full hashes.

### 3.5 Profile and conformance vectors

The profile MD and JSON contain the required v2 rules, including:

- fixed `source_identity_basis_version`;
- deterministic normalization order;
- DOI normalization;
- field-specific casefolding;
- ordered-author parsing;
- present-flag handling;
- locator-role/type rules;
- exact serialization;
- future formal-ID templates;
- collision fail-closed rules.

No blocking MD/JSON semantic conflict was found.

All 12 conformance vectors begin from actual raw inputs or explicit invalid bytes. Their expected normalization outcomes were independently reproduced:

```text
PROFILE_TESTS_RUN = 12
PROFILE_TESTS_PASSED = 12
PROFILE_TESTS_FAILED = 0
```

Their positive payload hashes and visible tokens also recalculate correctly.

### 3.6 Collision and boundary checks

```text
SOURCE full/token uniqueness = 18 / 18
CLAIM full/token uniqueness = 104 / 104
EVIDENCE full/token uniqueness = 208 / 208
cross-entity full-hash duplicates = 0
cross-entity visible-token duplicates = 0
preflight PASS rows = 330
```

No instantiated formal IDs matching the frozen `SRC`, `CLM`, or `EVR` formats were found.

All 330 registry rows state:

```text
formal_id_assigned = NO
```

No formal admission, KB, model, API, or experiment execution is recorded.

### 3.7 Stage2F-D population controls

From the frozen source metadata ledger:

```text
dataset families = 18
independence clusters = 18
COUNT_AS_INDEPENDENT = 16
UNRESOLVED_DO_NOT_COUNT = 2
```

These values remain unchanged.

## 4. Blocking finding

### E0V2-GPT-01: the 208 EVIDENCE_SUPPORT v1-to-v2 fingerprint changes are not explained by the declared cause

The v2 summary and change ledger state that all 330 fingerprint changes are expected from:

```text
explicit v2 profile version
+ transitive source/claim fingerprint dependency
+ no unexpected semantic change
```

The review tested this claim by reconstructing the v1 identities from the frozen v1 profile and the semantic inputs recorded in v2.

#### SOURCE reconstruction

Using:

- v1 profile version;
- v1 source-identity-basis version;
- the same DOI or bibliographic identity inputs recorded in v2;

the review reproduced:

```text
v1 SOURCE fingerprints = 18 / 18 exact match
v2 SOURCE fingerprints = 18 / 18 exact match
```

#### CLAIM reconstruction

Using:

- v1 profile version;
- the independently reproduced v1 source fingerprints;
- the unchanged pre-admission candidate fingerprints;

the review reproduced:

```text
v1 CLAIM fingerprints = 104 / 104 exact match
v2 CLAIM fingerprints = 104 / 104 exact match
```

#### EVIDENCE_SUPPORT reconstruction

Using the v1 profile field order together with:

- v1 profile version;
- the independently reproduced v1 source fingerprint;
- the independently reproduced v1 claim fingerprint;
- the same support role recorded in v1 and v2;
- the locator fingerprint preserved from the v1 locator-association key;
- the v2-recorded locator type;
- the v2-recorded source artifact SHA-256;

the result was:

```text
v1 EVIDENCE_SUPPORT fingerprints reproduced = 0 / 208
v2 EVIDENCE_SUPPORT fingerprints reproduced = 208 / 208
```

Therefore at least one additional evidence-identity input or implementation behavior changed between v1 and v2.

The unresolved possibilities include:

```text
locator_type value or derivation
source_artifact_sha256 value or derivation
v1 evidence serialization/materialization behavior
another unrecorded v1 evidence input difference
```

The current change ledger does not disclose such a change and the blocker register is empty. Consequently:

```text
UNEXPECTED_SEMANTIC_CHANGES = 0
```

and

```text
all evidence changes are only profile-version/transitive changes
```

are not independently supported.

### Related traceability issue

The v1 evidence registry records the exact locator association key as:

```text
claim_key | support_role | locator_fingerprint_sha256
```

The v2 registries store the `locator_association_key` as only:

```text
claim_key | support_role
```

and move the locator fingerprint into a separate column.

All 208 associations can be reconstructed as tuples and no association is lost. However, the v2 field named `locator_association_key` is not the exact frozen upstream key. This representation change is not documented in the change ledger and contributes to the incomplete v1-to-v2 lineage.

## 5. Required bounded correction

The next correction must remain inside Stage2F-E0 and must not change the 18/104/208/330 population or automatically regenerate v2 fingerprints.

It must first establish the exact v1 evidence identity inputs by reading the frozen Stage2F-D locator map, source artifact source, and any implementation/output material that generated the v1 evidence hashes.

It must then create a per-row evidence transition audit containing at least:

```text
exact frozen upstream locator association key
v1 source fingerprint
v1 claim fingerprint
v1 support role
v1 locator fingerprint
v1 locator type
v1 source artifact SHA-256
v1 canonical payload or exact reconstruction inputs
v1 evidence fingerprint
v2 corresponding inputs
v2 canonical payload
v2 evidence fingerprint
field-level change classification
expected/unexpected status
resolution
```

The correction must explicitly determine one of the following:

```text
A. v1 was profile-conformant and a specific input changed;
B. v1 evidence materialization was nonconformant with the v1 profile;
C. the current v2 evidence input is incorrect;
D. the available frozen inputs are insufficient, requiring fail-closed retention.
```

If v2 inputs are confirmed authoritative and only the transition documentation is incomplete, the 330 v2 canonical payloads may remain unchanged. The change ledger, blocker register, summary, and manifest must then be versioned and corrected.

The exact frozen upstream locator association key must be retained in a dedicated field. A separate prospective-identity key may also be kept, but it must not be mislabeled as the upstream locator association key.

## 6. Prohibited next actions

```text
no formal SRC/CLM/EVR ID assignment
no formal admission
no Stage2F-D semantic modification
no change to the 104 READY population
no KB/path/model/API/experiment/manual scoring
no web/Crossref/Scholar/CNKI/OCR/download
no overwrite of v1 or v2 files
```

## 7. Readiness decision

```text
NEXT_READINESS =
READY_FOR_STAGE2F_E0_BOUNDED_EVIDENCE_IDENTITY_LINEAGE_CORRECTION_PLANNING_ONLY
```

A new Codex instruction must not be generated until the user confirms the purpose, scope, allowed inputs, outputs, stop conditions, and independent-review method for this narrowly bounded correction.
