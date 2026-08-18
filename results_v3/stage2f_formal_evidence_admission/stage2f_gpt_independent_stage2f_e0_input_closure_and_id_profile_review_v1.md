# GPT Independent Stage2F-E0 Input Closure and ID Profile Review v1

## 1. Review decision

```text
GPT_INDEPENDENT_REVIEW_STATUS =
FAILED_CLOSED_WITH_BOUNDED_STAGE2F_E0_CORRECTION_REQUIRED

STAGE2F_E0_CLOSED = NO
FORMAL_ADMISSION_AUTHORIZED = NO
FORMAL_IDS_ASSIGNED = NO
FORMAL_ADMISSION_PERFORMED = NO

STAGE2F_D_V2_AUTHORITY = PRESERVED
ACTIVE_SUCCESSOR_CANDIDATES = 104
READY_FOR_ADMISSION = 104
ADMITTED = 0
```

The Stage2F-E0 package has a strong and internally consistent population/mapping layer, but it does **not** yet satisfy the stricter requirement of a self-contained, reproducible formal-ID materialization profile and a cryptographically self-consistent closure package.

The result is not a rejection of Stage2F-D v2 and does not invalidate the 104 READY successors. It only means Stage2F-E0 cannot be closed and Stage2F-E formal admission cannot begin.

## 2. Review scope

Reviewed the 11 uploaded Stage2F-E0 files only:

1. formal ID materialization profile MD;
2. formal ID materialization profile JSON;
3. conformance test vectors;
4. source bibliographic metadata ledger;
5. source metadata field provenance ledger;
6. source identity basis decision ledger;
7. prospective identity input registry;
8. prospective token collision preflight;
9. input closure blocker register;
10. formal admission input closure manifest;
11. formal admission input closure summary.

No web search, Crossref, Scholar, CNKI, OCR, API, model execution, KB operation, formal admission, or experiment was performed.

The referenced Stage2F-D/Stage2F-B input ledgers and local PDFs were not included in the uploaded review package. Therefore their content could not be reopened independently; only the E0 ledgers, recorded paths, locators, and hashes were reviewed.

## 3. Independently confirmed results

### 3.1 Population and mapping

```text
SOURCE rows = 18
CLAIM rows = 104
EVIDENCE_SUPPORT rows = 208
prospective registry rows = 330
```

All 104 claims are unique by upstream key and pre-admission candidate fingerprint.

Each claim has exactly:

```text
1 source
1 DIRECT_RESULT evidence
1 METHOD_BOUNDARY evidence
```

All 208 locator association keys are unique and structurally consistent with their claim key and support role.

### 3.2 Source metadata and identity basis

```text
source metadata rows = 18
metadata completion status COMPLETE = 18
DOI basis = 17
BIBLIOGRAPHIC_FINGERPRINT basis = 1
basis decision PASS = 18
```

The 17 DOI strings are lowercase, contain no spaces or URL prefixes, and match the basic DOI shape used by the package.

For the one bibliographic-basis source, the metadata ledger contains:

```text
ordered authors
exact title
publication year
venue
```

All declared author counts match the semicolon-separated author lists.

### 3.3 Provenance ledger structure

```text
provenance rows = 432
sources = 18
fields per source = 24
duplicate source+field pairs = 0
blank provenance cells = 0
conflict status NO_CONFLICT = 432
```

Every metadata value in the bibliographic ledger has a corresponding provenance row and the values agree exactly.

However, all 432 provenance rows point to the same frozen upstream record:

```text
results_v3/stage2f_pre_admission_audit/
stage2f_pre_admission_source_identity_candidates_v2.tsv
```

This is structurally traceable, but the referenced file was not uploaded, so the review could not independently verify that each DOI/title/author/year/venue value is actually present in that frozen source row.

### 3.4 Fingerprints and tokens

The following were independently recomputed:

```text
104 / 104 CLAIM full SHA-256 fingerprints = exact match
208 / 208 EVIDENCE_SUPPORT full SHA-256 fingerprints = exact match
330 / 330 visible tokens = first 24 hash hex, uppercase
```

All entity-local full hashes and visible tokens are unique:

```text
SOURCE: 18 / 18
CLAIM: 104 / 104
EVIDENCE_SUPPORT: 208 / 208
full-hash collisions = 0
visible-token collisions = 0
cross-entity token reuse = 0
```

The 18 SOURCE fingerprints can also be reproduced, but only after **inferring** the undocumented input:

```text
source_identity_basis_version = stage2f_e0_id_profile_v1
```

That inference matches all 18 recorded source hashes, but a frozen profile must state the value explicitly rather than require reverse engineering.

### 3.5 Dataset-family and independence controls

```text
dataset families = 18
independence clusters = 18
COUNT_AS_INDEPENDENT = 16
UNRESOLVED_DO_NOT_COUNT = 2
```

The two unresolved-do-not-count families are preserved:

```text
LI_2019_SHARED_LOOP_FLOW
SEA8_SENEGALESE_SOLE_OPERATIONAL_DATA_FAMILY
```

### 3.6 Formal-ID and stage-boundary checks

No instantiated IDs matching these forms were found in the uploaded files:

```text
SRC-{24HEX}
CLM-{24HEX}-{24HEX}
EVR-{24HEX}-{24HEX}-{24HEX}
```

All 330 registry rows state:

```text
formal_id_assigned = NO
```

No uploaded file records formal admission, KB materialization, model execution, API use, or experiment execution.

## 4. Blocking findings

### BLOCKER E0-GPT-01: manifest and summary are not cryptographically consistent

The uploaded manifest has:

```text
actual SHA-256 =
cc61df48fdc21455dc624d06ea04b677fd9b28d1ec81029c68392a88514f070d
```

The summary embeds that manifest hash. However, the manifest records the summary as:

```text
recorded bytes = 579
recorded SHA-256 =
5956817405a2dae5d2c3b7695272a299016869fcc739c8ca8a0dfb0bde31c10f
```

The uploaded summary is actually:

```text
actual bytes = 582
actual SHA-256 =
bfdac92e78b859c9e1eca218b56a3b84c5aafcf804be603c069ebae9fbe77d03
```

The other nine non-manifest E0 outputs match the manifest exactly.

This is consistent with a write-order/circular-reference defect: the summary appears to have been changed after its manifest row was computed, likely to insert the final manifest hash.

**Required correction:** use a non-circular closure design. For example, freeze the summary first, hash it into the manifest, and report the final manifest hash only outside both files or in a separate sidecar/terminal record.

### BLOCKER E0-GPT-02: the ID materialization profile is not self-contained

The MD and JSON agree on the rules they contain, but both omit material required for deterministic future ID generation:

1. the literal value and derivation rule for `source_identity_basis_version`;
2. exact DOI normalization steps, including prefix stripping and case normalization;
3. exact order of UTF-8 decoding, NFC, whitespace normalization, trimming, and casefolding;
4. the exact fields to which casefolding applies;
5. the exact author decomposition rule from `ordered_authors_display` to `ordered_author_0001..N`;
6. the exact relationship between `locator_type` and `support_role`;
7. exact missing-value/sentinel rules for absent optional identity inputs;
8. the exact future formal-ID templates:
   - `SRC-{SOURCE_24HEX}`
   - `CLM-{SOURCE_24HEX}-{CLAIM_24HEX}`
   - `EVR-{SOURCE_24HEX}-{CLAIM_24HEX}-{EVIDENCE_24HEX}`

The profile mentions future `SRC/CLM/EVR` templates but does not freeze their actual string formats.

A profile that requires reverse inference from already-generated hashes is not yet a frozen materialization contract.

### BLOCKER E0-GPT-03: four named normalization vectors do not test normalization

All 11 canonical-payload hashes and visible tokens were independently recomputed and are correct.

However, these vectors already contain normalized values in `raw_inputs`:

```text
TV01_DOI_URL_PREFIX -> already "10.1234/abc"
TV02_DOI_LOWERCASE  -> already lowercase
TV03_UNICODE_NFC    -> already composed "Café"
TV04_WHITESPACE     -> already collapsed "A B"
```

Therefore the vectors test hashing/serialization of canonical bytes, not the transformations named by the test IDs.

**Required correction:** each normalization vector must contain:

```text
true raw input
expected normalized value(s)
expected ordered field sequence
expected canonical UTF-8 payload
expected SHA-256
expected visible token
```

At least one negative/fail-closed vector should also cover malformed UTF-8 or an invalid/ambiguous identity input.

### BLOCKER E0-GPT-04: the prospective input package is not independently replayable without inference

The registry stores the payload hash, but not the canonical payload bytes or every materialization input.

Examples:

- SOURCE rows do not carry `source_identity_basis_version`;
- the bibliographic source does not carry individual normalized author identity fields;
- EVIDENCE_SUPPORT rows do not carry a separate `locator_type`;
- source identity reconstruction requires cross-ledger joins plus undocumented derivation assumptions.

The package is internally consistent, but a later formal-admission step should not depend on reverse engineering the current implementation.

**Required correction:** either make the registry fully input-complete or add an authoritative canonical-payload registry/hex field from which every prospective identity can be independently replayed.

## 5. Non-blocking accounting ambiguity

The manifest contains 12 `OUTPUT` entries plus one `MANIFEST_SELF` entry. Two `OUTPUT` entries are the pre-existing Codex instruction and execution-decision files, while the declared E0 deliverable set contains 11 files including the manifest.

This does not prove unauthorized modification, but `FILES_CREATED = 11` is not directly derivable from the manifest as written. The bounded correction should distinguish:

```text
pre-existing governance inputs
new E0 deliverables
manifest self-entry
```

## 6. Review matrix

| Review item | Decision |
|---|---|
| Exactly 18 sources | PASS |
| 18 complete metadata rows | PASS structurally |
| Field-level provenance present | PASS structurally |
| DOI/local-material content independently reopened | NOT VERIFIED from uploaded package |
| 17 DOI + 1 bibliographic basis | PASS |
| MD/JSON agree on included rules | PASS |
| Profile complete and unambiguous | FAIL |
| 11 canonical hash vectors recompute | PASS |
| Raw normalization transformations tested | FAIL |
| Registry exactly 330 | PASS |
| 18/104/208 uniqueness | PASS |
| Each claim has 1 source + 2 required evidence roles | PASS |
| 18 families / 18 clusters / 16+2 | PASS |
| Formal IDs accidentally generated | NO |
| Formal admission/KB/model/experiment overreach | NO evidence found |
| Manifest/summary integrity | FAIL |

## 7. Readiness decision

```text
NEXT_READINESS =
READY_FOR_STAGE2F_E0_BOUNDED_PROFILE_AND_PACKAGE_INTEGRITY_CORRECTION_PLANNING_ONLY
```

The next task must remain inside Stage2F-E0 and may correct only:

1. the formal ID profile MD/JSON;
2. conformance vectors;
3. prospective identity replayability fields or canonical payload materialization;
4. manifest/summary closure mechanics;
5. output-scope accounting;
6. any provenance-review input gap needed to verify local/frozen support.

It must not:

```text
assign formal SRC/CLM/EVR IDs
perform formal admission
change Stage2F-D claim semantics
change the 104 READY population
change dataset-family or independence decisions
enter KB/path/model/API/experiment/manual scoring
```

No new formal Codex instruction should be issued until the user confirms this bounded-correction scope.
