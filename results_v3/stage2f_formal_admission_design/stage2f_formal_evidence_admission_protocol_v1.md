# Stage 2F formal evidence admission protocol v1

## 0. Document status and scope

```text
STAGE = STAGE2F_FORMAL_EVIDENCE_ADMISSION_ARCHITECTURE_AND_CANONICAL_RECORD_SCHEMA_DESIGN_ONLY
PROTOCOL_STATUS = DESIGN_ONLY
FORMAL_ADMISSION_PERFORMED = NO
FORMAL_IDS_ASSIGNED = NO
PRE_ADMISSION_AUDIT_PERFORMED = NO
```

This protocol defines how a frozen Stage2E verification object may later be evaluated for formal admission. It does not evaluate any of the 40 VERIFIED objects, assign an admission state to a specific VERIFIED object, create a formal record, or change a Stage2E verdict.

Frozen input state:

```text
WORKING_CANDIDATE_RECORDS = 87
FINAL_VERIFICATION_OBJECTS = 46
VERIFIED = 40
HOLD = 6
NARROWING_REQUIRED = 0
REJECTED = 0
COVERED / PARTIALLY_COVERED / NOT_COVERED / UNCERTAIN = 39 / 6 / 42 / 0
STRUCTURALLY_NECESSARY_GAPS = 0
FORMAL_VERIFIED_CLAIMS = 0
FORMAL_EVIDENCE_RECORDS_ADMITTED = 0
```

Stage2E `VERIFIED` means the frozen verification object passed its Stage2E academic adjudication. It does **not** mean `READY_FOR_ADMISSION` or `ADMITTED`.

## 1. Admission unit and separation of concerns

Formal admission is a transaction across three separate record types:

1. `canonical_source_record`: identity and provenance of the publication/full text.
2. `canonical_claim_record`: one atomic factor–outcome relation under explicit conditions (`ONE_RELATION_ONE_CLAIM`).
3. `evidence_support_record`: the precise source locator and the descriptive/inferential result that supports or limits the claim.

The three types must never be collapsed into one row. A source can exist with no admitted claim; a claim can have multiple evidence-support records; one evidence-support record supports exactly one claim in v1. Cross-claim reuse requires separate evidence-support records that point to the same locator and declare `shared_locator_group`.

## 2. Eligibility and hard exclusions

### 2.1 Verdict eligibility

| Stage2E final verdict | Pre-admission eligibility | Required state |
|---|---|---|
| VERIFIED | Eligible to be audited, not automatically ready | `PRE_ADMISSION` until all gates pass |
| HOLD | Not admissible | `HOLD_EXCLUDED` |
| NARROWING_REQUIRED | Not admissible until a later authoritative adjudication exists | no transition in this protocol |
| REJECTED | Not admissible | no transition in this protocol |

Hard rule: `HOLD -> NOT_ADMISSIBLE`. A HOLD object may be retained in an exclusion/history registry, but it must not generate an admitted canonical claim or evidence-support record.

### 2.2 No coverage-based admission

`COVERED`, `PARTIALLY_COVERED`, and `NOT_COVERED` are Stage2E coverage states, not admission decisions. Coverage may locate candidate mappings, but cannot satisfy any admission gate.

## 3. State machine

### 3.1 Legal states

```text
PRE_ADMISSION
READY_FOR_ADMISSION
BLOCKED_LOCATOR
BLOCKED_SOURCE_IDENTITY
BLOCKED_VARIABLE_IDENTITY
BLOCKED_PROVENANCE
BLOCKED_ATOMICITY
BLOCKED_METHOD_BOUNDARY
HOLD_EXCLUDED
ADMITTED
```

`ADMITTED` is defined for the future admission stage only. It is unreachable in this design stage.

### 3.2 Transitions

```text
VERIFIED object -> PRE_ADMISSION
HOLD object -> HOLD_EXCLUDED

PRE_ADMISSION -> READY_FOR_ADMISSION
  only when every gate in section 4 passes

PRE_ADMISSION -> one or more BLOCKED_* states
  when any required gate fails or remains unresolved

BLOCKED_* -> PRE_ADMISSION
  only after a versioned correction or authoritative supplemental record

READY_FOR_ADMISSION -> ADMITTED
  only in a separately authorized formal-admission transaction
```

If several gates fail, the audit records one `primary_state` and a complete `blocking_reasons[]` list. Precedence for `primary_state` is:

1. `HOLD_EXCLUDED`
2. `BLOCKED_SOURCE_IDENTITY`
3. `BLOCKED_PROVENANCE`
4. `BLOCKED_LOCATOR`
5. `BLOCKED_VARIABLE_IDENTITY`
6. `BLOCKED_ATOMICITY`
7. `BLOCKED_METHOD_BOUNDARY`

This precedence is reporting-only; it does not hide secondary blockers.

## 4. Mandatory admission gates

Every gate is binary `PASS` or `BLOCK`. `UNKNOWN`, blank, inferred, or merely plausible values are `BLOCK`.

| Gate | PASS requirement | Blocking state |
|---|---|---|
| G01 final verdict eligibility | Stage2E final verdict is exactly VERIFIED and immutable provenance links to the frozen object | `HOLD_EXCLUDED` for HOLD; otherwise fail-closed |
| G02 source identity | One publication identity is resolved by DOI or a complete normalized bibliographic fingerprint; duplicate resolution completed | `BLOCKED_SOURCE_IDENTITY` |
| G03 atomic relation | Exactly one factor identity, one outcome identity, one polarity/statement type, and one condition set; composite factor remains composite | `BLOCKED_ATOMICITY` |
| G04 evidence locator | Direct locator reaches the supporting Methods/Results/Table/Figure content; page plus section/table/figure anchor is recorded | `BLOCKED_LOCATOR` |
| G05 factor identity | Source wording and canonical factor term are both preserved; no unauthorized variable substitution | `BLOCKED_VARIABLE_IDENTITY` |
| G06 outcome identity | Outcome and measurement level are explicit; feed input/intake, FCR/intake, PAM/click/intake, alpha diversity/composition, TAN/NO2-N/NO3-N remain distinct | `BLOCKED_VARIABLE_IDENTITY` |
| G07 polarity and statement type | Positive/negative/mixed/NULL/descriptive/association/prediction semantics are explicit and compatible with source support | `BLOCKED_VARIABLE_IDENTITY` or `BLOCKED_METHOD_BOUNDARY` |
| G08 methodological boundary | Critical conditions, confounding, unit structure, system/component scope, and allowed/forbidden claims are preserved without weakening | `BLOCKED_METHOD_BOUNDARY` |
| G09 causal isolation | Controlled value records whether causality is isolated; `NO` or `PARTIAL` cannot produce an independent causal claim | `BLOCKED_METHOD_BOUNDARY` |
| G10 experimental-unit structure | Unit, replication, nesting, shared loop/dataset, repeated measures, and independence are explicit | `BLOCKED_METHOD_BOUNDARY` |
| G11 provenance | Frozen object, working-row/reverse-map link, semantic-recovery status, input artifact/version, and transformation history are complete | `BLOCKED_PROVENANCE` |
| G12 adjudication authority | Exact controlled value retained: `USER_DIRECT`, `USER_DIRECT_PRIOR_FROZEN`, or `GPT_DELEGATED_BY_USER` | `BLOCKED_PROVENANCE` |
| G13 variable identity status | Conflict-free canonical identity or an explicitly bounded terminology conflict is documented | `BLOCKED_VARIABLE_IDENTITY` |
| G14 dataset-family/shared-data risk | Dataset family is known or explicitly unresolved; non-independence rules are attached | `BLOCKED_PROVENANCE` or `BLOCKED_METHOD_BOUNDARY` |
| G15 source internal consistency | Conflict scope and fatality are recorded; unresolved result-direction conflict blocks | `BLOCKED_METHOD_BOUNDARY` |
| G16 conclusion envelope | `allowed_conclusion` is no broader than support; `forbidden_extrapolation` is populated and enforced | `BLOCKED_METHOD_BOUNDARY` |

## 5. Boundary-preservation rules

### 5.1 Measurement identity

- `feed input != feed intake`.
- `FCR != direct intake`.
- PAM/click activity may be a feeding-behavior proxy, not intake itself.
- `alpha diversity != community composition`.
- `TAN != NO2-N != NO3-N`.
- A biofilter/component result is not whole-RAS evidence.
- Prediction/association is not causality.
- Descriptive survival above 99% is not an inferential survival NULL.

Any attempted normalization that collapses one of these distinctions fails G06/G07.

### 5.2 Descriptive-only versus inferential NULL

The claim schema must carry both `support_statement_type` and `inferential_status`.

```text
DESCRIPTIVE_ONLY:
  inferential_status = NOT_LOCATED or NOT_APPLICABLE
  inferential_null_claim_allowed = NO

INFERENTIAL_NULL:
  inferential_status = TEST_LOCATED
  statistical_result explicitly supports no detected difference/effect
  inferential_null_claim_allowed = YES
```

No conversion is allowed between these classes based on similar means or absence of reported significance.

### 5.3 Composite treatments

A composite treatment is stored as one factor identity. It may not be decomposed into a single-factor causal claim unless a separately randomized/isolated comparison and an authoritative Stage2E-compatible adjudication explicitly support that component. Otherwise, decomposition fails G03 and G09.

### 5.4 Terminology conflicts

Both `source_variable_term` and `canonical_variable_term` are required. A resolved alias may pass only when the reconciliation rule and authority are recorded. A conflict that changes chemical species, measurement level, treatment identity, or outcome meaning blocks under `BLOCKED_VARIABLE_IDENTITY`. The protocol never silently repairs source terminology.

### 5.5 Shared datasets

Claims or evidence records linked to the same dataset family must carry a common `dataset_family_id` placeholder and `shared_dataset_risk`. Evidence synthesis counts unique independent dataset families, not record count. Lopes 2021/Costa 2024 shared-data risk and any analogous family remain explicit.

## 6. Source internal consistency

Controlled values:

- `NONE_IDENTIFIED`
- `NON_FATAL_LOCALIZED_CONFLICT`
- `FATAL_RESULT_CONFLICT`
- `UNRESOLVED`

A non-fatal localized wording conflict may pass only if the locator, supported direction, allowed conclusion, and forbidden extrapolation remain unambiguous. A fatal or unresolved conflict affecting the target result, polarity, or variable identity blocks admission.

## 7. Admission transaction design

Future admission must be atomic:

1. Freeze the audited input object and audit report hashes.
2. Resolve or reuse one canonical source record.
3. Resolve or create one atomic claim record per authorized atomic relation.
4. Create one or more evidence-support records with exact locators.
5. Validate referential integrity and provenance chains.
6. Re-run all gates against the materialized records.
7. Commit the transaction only when all records validate.

If any step fails, create no admitted records and assign no formal IDs. Partial admission of a transaction is prohibited.

## 8. Special-object handling

### S2E-B3-06A / S2E-B3-06B

They share source and factor but have different component outcomes: biofilter ammonia removal and biofilter nitrite removal. They remain two claim candidates under one future source record. Both are descriptive-only; no significance claim and no whole-RAS management conclusion are permitted. Shared source/locator does not merge their outcome identities.

### S2E-B3-07A / S2E-B3-07B

They share the sequential turbidity factor but have different outcomes: feeding latency and total feeding time. They remain separate claims, both non-intake and non-causal because order, time/cohort, body size, and shared-loop confounding are retained.

### S2E-B2-10

This VERIFIED alpha-diversity object is outside the reconstructed 87-row baseline. It remains eligible for future pre-admission audit through the frozen object and reverse-map provenance. No synthetic 88th working row may be created. Its claim must remain alpha diversity only, not community composition.

### HOLD-H1 / HOLD-H2 and all six HOLD objects

All six HOLD objects map to `HOLD_EXCLUDED` and generate no formal claim by default or exception in v1. `HOLD-H1` retains the publication-internal survival conflict without selecting a side. `HOLD-H2` retains mixed/time-dependent intake direction and unresolved shared-loop experimental-unit independence. The other HOLD objects retain their frozen confounding, locator, or support-completeness blockers. Resolving a HOLD requires a separately authorized academic adjudication outside this protocol.

| HOLD object | Frozen exclusion basis | Formal-layer handling |
|---|---|---|
| `S2E-B1-05` | Temperature is completely confounded with recirculating-system identity | `HOLD_EXCLUDED`; no causal temperature claim |
| `HOLD-H1` | Publication-internal survival-result conflict | `HOLD_EXCLUDED`; do not select abstract or Results/Discussion side |
| `HOLD-H2` | Mixed/time-dependent feed-intake direction plus unresolved shared-loop experimental unit | `HOLD_EXCLUDED`; no unified direction or independent causal claim |
| `S2E-B2-02` | Feed-input NULL inferential statistics not directly located; composite management treatment | `HOLD_EXCLUDED`; feed input remains distinct from intake |
| `S2E-B2-05` | Full-text result-level support incomplete | `HOLD_EXCLUDED`; abstract-level support cannot substitute for a result locator |
| `S2E-B3-05` | Temperature completely confounded with RAS identity; feeding clicks are a proxy | `HOLD_EXCLUDED`; no intake or independent temperature claim |

## 9. Governance answers

1. **Can 40 VERIFIED objects yield fewer than 40 formal claims?** Yes. A VERIFIED object may be blocked at pre-admission, may supply evidence for an already canonicalized semantic duplicate, or may represent a boundary/support record rather than a new distinct claim. Object count is not claim count.
2. **When may one verification object generate multiple formal records?** Normally it generates/reuses one source record, generates at most one atomic claim record, and may generate multiple evidence-support records for distinct locators/statistical results. Multiple claim records require an explicitly authorized atomic decomposition; the unsplit object is otherwise `BLOCKED_ATOMICITY`.
3. **How is B2-10 preserved?** Through object-origin and reverse-map provenance with `working_row_link_status = NO_BASELINE_ROW`; never by fabricating a working row.
4. **Does HOLD generate a formal claim?** No. HOLD is `HOLD_EXCLUDED`.
5. **How are descriptive-only and inferential NULL isolated?** By separate controlled fields and a hard rule that descriptive-only cannot set `inferential_null_claim_allowed = YES`.
6. **How is composite treatment protected?** Its composite identity is atomic for admission; component causal decomposition is blocked absent independent design and authoritative adjudication.
7. **How does terminology conflict affect admission?** Meaning-changing or unresolved conflict blocks variable identity; a bounded alias preserves both terms and its reconciliation authority.
8. **How is shared-data double counting prevented?** Evidence is clustered by dataset family and counted once for independence; multiple papers/records remain visible but are not independent replications.
9. **How does GPT delegated provenance enter formal records?** The exact `GPT_DELEGATED_BY_USER` value is copied into adjudication provenance with delegation basis and frozen-object link; it is not relabeled as user-direct.
10. **How is semantic-only recovery protected?** `SEMANTICALLY_RECOVERED_ONLY` is immutable provenance, `verbatim_final_text` remains absent/not recovered, and no downstream display may label it historical verbatim.

## 10. Protocol invariant

```text
STAGE2E_VERIFIED != READY_FOR_ADMISSION
READY_FOR_ADMISSION != ADMITTED
HOLD = HOLD_EXCLUDED
FORMAL_ADMISSION_PERFORMED_IN_THIS_STAGE = NO
FORMAL_IDS_ASSIGNED = NO
PRE_ADMISSION_AUDIT_PERFORMED = NO
STAGE2F_ADMISSION_ARCHITECTURE_STATUS = DESIGNED_PENDING_GPT_INDEPENDENT_REVIEW
NEXT_READINESS = READY_FOR_GPT_INDEPENDENT_STAGE2F_ARCHITECTURE_REVIEW_ONLY
```
