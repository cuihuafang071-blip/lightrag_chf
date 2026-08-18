# GPT Independent Review of Stage2F-E0 Evidence Identity Lineage Audit v1

## 1. Independent decision

```text
GPT_INDEPENDENT_LINEAGE_AUDIT_REVIEW_STATUS =
PASS_WITH_MANDATORY_DOCUMENTATION_AND_TERMINOLOGY_CORRECTION

LINEAGE_AUDIT_COMPLETED = YES
STAGE2F_E0_CLOSED = NO
FORMAL_ADMISSION_AUTHORIZED = NO
FORMAL_IDS_ASSIGNED = NO
FORMAL_ADMISSION_PERFORMED = NO
```

The readonly lineage audit is structurally complete and its central technical finding is independently reproducible:

```text
Historic v1 EVIDENCE_SUPPORT materialization serialized
locator_type = support_role
for all 208 evidence identities.
```

The v2 package instead uses deterministic locator-type classification from the frozen Stage2F-D `table_or_figure` field.

The audit therefore resolves the previously unexplained 208/208 evidence fingerprint changes. No v2 identity input correction is currently indicated.

A terminology qualification is mandatory: because the v1 profile froze the evidence field order but did not freeze the semantic derivation of `locator_type`, the evidence supports a historic v1 materialization/semantic defect under an underspecified v1 profile. It does not strictly prove violation of an explicit frozen v1 locator-type derivation rule.

## 2. Reviewed files

1. `stage2f_e0_evidence_identity_v1_v2_transition_audit_v1.tsv`
2. `stage2f_e0_evidence_identity_lineage_root_cause_groups_v1.tsv`
3. `stage2f_e0_evidence_identity_lineage_source_trace_v1.tsv`
4. `stage2f_e0_evidence_identity_lineage_audit_summary_v1.md`

The mounted E0 v1 and v2 registries, profiles, conformance vectors, and v2 canonical payload registry were also used for independent replay.

No web search, OCR, download, API, model, KB, experiment, code modification, formal-ID assignment, or formal admission was performed.

## 3. Independently confirmed results

### 3.1 Transition population and key integrity

```text
transition rows = 208
transition IDs unique and sequential = 208/208
exact upstream locator keys unique = 208/208
prospective local keys unique = 208/208
claims = 104
DIRECT_RESULT rows = 104
METHOD_BOUNDARY rows = 104
```

Every exact upstream key reconstructs exactly as:

```text
claim_key | support_role | locator_fingerprint_sha256
```

Each claim has exactly one `DIRECT_RESULT` and one `METHOD_BOUNDARY`.

### 3.2 v1 fingerprint replay

For all 208 rows:

```text
v1 locator_type = support_role
```

Using the transition row's v1 source fingerprint, v1 claim fingerprint, support role, locator fingerprint, historic locator-type value, and source-artifact SHA-256, the canonical v1 payload was reconstructed.

Independent results:

```text
v1 canonical payload field order valid = 208/208
v1 UTF-8 byte lengths valid = 208/208
v1 SHA-256 reproduced = 208/208
v1 target fingerprints match v1 registry = 208/208
```

The historic v1 conformance vectors `TV08A_DIRECT_RESULT` and `TV08B_METHOD_BOUNDARY` independently show that the v1 payload serialized:

```text
locator_type = DIRECT_RESULT
locator_type = METHOD_BOUNDARY
```

respectively.

### 3.3 v2 fingerprint replay

Independent results:

```text
v2 canonical payload matches v2 canonical registry = 208/208
v2 UTF-8 byte lengths valid = 208/208
v2 SHA-256 reproduced = 208/208
v2 locator type matches v2 registry = 208/208
```

The v2 locator-type distribution is:

```text
SECTION_OR_NARRATIVE = 105
TABLE = 58
FIGURE = 45
```

### 3.4 Field-level transition

All 208 rows have the same actual change pattern:

```text
profile_version
source_full_fingerprint_sha256
claim_full_fingerprint_sha256
locator_type
```

The first non-profile/transitive divergence is `locator_type` for 208/208 rows.

No row changes:

```text
support_role
locator_fingerprint_sha256
source_artifact_sha256
field order
UTF-8 byte-length serialization
LF behavior
```

The profile-only hypothesis was independently tested by changing the profile/source/claim values while retaining the historic v1 locator-type value:

```text
profile-only matches v2 evidence fingerprints = 0/208
```

Therefore the additional locator-type change is necessary to explain the v2 fingerprints.

### 3.5 Source-artifact lineage

The transition rows record identical source-artifact SHA-256 values for v1 and v2:

```text
same source-artifact hash input = 208/208
```

Because those same inputs reproduce all 208 v1 and all 208 v2 fingerprints, there is no evidence in the mounted package of a source-artifact hash change.

The Stage2F-D v1/v2 locator maps and the local PDF files cited by the source-trace ledger were not uploaded in this review turn. Therefore the stronger statement that the actual local paths and PDF bytes independently match was not reopened here. This does not block the identity-lineage conclusion because the hash input equality and both identity replays are independently confirmed.

### 3.6 Root-cause grouping

```text
root-cause group rows = 1
group row count total = 208
unresolved rows = 0
```

The submitted category is:

```text
B_V1_IMPLEMENTATION_NONCONFORMANT = 208
```

This is acceptable as the workflow's nearest root-cause category, subject to the mandatory terminology qualification below.

### 3.7 Stage-boundary review

No instantiated formal IDs matching the frozen `SRC`, `CLM`, or `EVR` formats were found.

No evidence was found of:

```text
formal admission
Stage2F-D modification
population change
claim semantic change
locator-association change
KB/model/API/experiment execution
```

## 4. Mandatory terminology correction

The audit summary currently combines two statements:

1. v1 used `locator_type = support_role`;
2. the v1 profile did not freeze locator-type semantic derivation.

Both are supported.

However, the label:

```text
B_V1_IMPLEMENTATION_NONCONFORMANT
```

can be misread as proving that the implementation violated a complete frozen v1 contract.

The more precise authoritative wording should be:

```text
HISTORIC_V1_LOCATOR_TYPE_MATERIALIZATION_DEFECT
_WITH_V1_PROFILE_SEMANTIC_UNDERSPECIFICATION
```

or, while retaining the required category:

```text
B_V1_IMPLEMENTATION_NONCONFORMANT
(operational category; specifically historic role-as-locator-type
materialization under an underspecified v1 derivation contract)
```

The correction must not claim that v1 violated an explicit locator-type derivation rule that did not exist.

## 5. Consequence for the v2 package

The evidence supports the following:

```text
v2 locator_type inputs are internally consistent
v2 evidence payloads are independently replayable
v2 evidence fingerprints do not require regeneration
v2 source-artifact hashes do not require change
104 READY candidates remain valid
208 locator associations remain valid
```

The required next work is documentation and lineage-package correction, not v2 identity-input correction.

The corrected E0 package must explicitly disclose that the 208 evidence fingerprint changes arise from:

```text
1. profile version change;
2. transitive v2 source fingerprint change;
3. transitive v2 claim fingerprint change;
4. correction of historic v1 role-as-locator-type materialization
   to v2 Stage2F-D table_or_figure-based locator classification.
```

## 6. Current authority and readiness

```text
Stage2F-D v2 = AUTHORITATIVE
ACTIVE_SOURCE_CANDIDATES = 18
ACTIVE_SUCCESSOR_CANDIDATES = 104
LOCATOR_ASSOCIATIONS = 208
READY_FOR_ADMISSION = 104
ADMITTED = 0

STAGE2F_E0_CLOSED = NO
FORMAL_IDS_ASSIGNED = NO
FORMAL_ADMISSION_PERFORMED = NO
```

```text
NEXT_READINESS =
READY_FOR_STAGE2F_E0_DOCUMENTATION_AND_LINEAGE_PACKAGE_CORRECTION_PLANNING_ONLY
```

The next correction may update only the E0 change/lineage documentation, blocker resolution, closure summary, and manifest packaging needed to incorporate the audited lineage finding.

It must not:

```text
regenerate the 330 v2 fingerprints
change v2 canonical payloads
change source/claim/evidence populations
change Stage2F-D semantics or locator associations
assign formal IDs
perform formal admission
enter KB/model/API/experiment/manual scoring
```

A new Codex instruction must be discussed and confirmed with the user before generation.
