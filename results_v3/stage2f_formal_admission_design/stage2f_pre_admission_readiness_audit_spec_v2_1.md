# Stage 2F pre-admission readiness audit specification v2.1

## 0. Scope

This v2.1 document inherits the v2 audit architecture unchanged and applies only the final support-semantics normalization. It specifies a future audit but does not execute it. No one among the 40 VERIFIED objects receives READY/BLOCKED here; no PDF is read; no formal record/ID is created.

## 1. Common normative contract

```text
VERIFIED != READY_FOR_ADMISSION != ADMITTED
HOLD = HOLD_EXCLUDED
ONE_RELATION_ONE_CLAIM = REQUIRED
CANONICAL_CLAIM_SCOPE = SOURCE_SCOPED_ATOMIC_CLAIM

support_statement_type =
  PRIMARY_RESULT |
  DESCRIPTIVE_ONLY |
  MODEL_OR_PREDICTION |
  CONSTRAINT_ONLY |
  METHOD_ONLY

inferential_status =
  TEST_LOCATED |
  NO_TEST_LOCATED |
  NOT_APPLICABLE

DESCRIPTIVE_ONLY -> inferential_status in {NO_TEST_LOCATED, NOT_APPLICABLE}
DESCRIPTIVE_ONLY -> inferential_null_claim_allowed = NO
INFERENTIAL_NULL -> support_statement_type = PRIMARY_RESULT
INFERENTIAL_NULL -> inferential_status = TEST_LOCATED
INFERENTIAL_NULL -> inferential_null_claim_allowed = YES
MODEL_OR_PREDICTION -> inferential_null_claim_allowed = NO

SEPARATELY_SUPPORTED_INFERENTIAL_NULL ->
  FUTURE_INDEPENDENT_SOURCE_SCOPED_ATOMIC_CLAIM_CANDIDATE
  + support_statement_type = PRIMARY_RESULT
  + polarity_or_result_class = INFERENTIAL_NULL
  + inferential_status = TEST_LOCATED
  + inferential_null_claim_allowed = YES

MODEL_OR_PREDICTION_CLAIM -> INFERENTIAL_NULL_SEMANTICS_ATTACHED = PROHIBITED

OBJECT_RESULT = READY_FOR_ADMISSION | specific BLOCKED_*
AUDIT_LEVEL_STATUS = COMPLETED | COMPLETED_WITH_BLOCKERS | FAILED_CLOSED

ADMISSION_TRANSACTION_UNIT = ONE_SOURCE_SCOPED_ATOMIC_CLAIM_CANDIDATE
  + SOURCE_UPSERT_OR_REUSE
  + REQUIRED_EVIDENCE_SUPPORT_RECORDS
  + CONTRIBUTING_VERIFICATION_PROVENANCE

source_identity_basis = DOI | BIBLIOGRAPHIC_FINGERPRINT

historical_final_text_status = RECOVERED | NOT_RECOVERED
source_evidence_text_status = DIRECTLY_LOCATED | NOT_LOCATED | NOT_APPLICABLE

adjudication_authority =
  USER_DIRECT |
  USER_DIRECT_PRIOR_FROZEN |
  GPT_DELEGATED_BY_USER

SEMANTICALLY_RECOVERED_ONLY != historical verbatim recovered

independence_count_eligibility =
  COUNT_AS_INDEPENDENT |
  DO_NOT_COUNT_AS_INDEPENDENT |
  UNRESOLVED_DO_NOT_COUNT
```

## 2. Future population and object outcomes

The future audit population is exactly 40 frozen VERIFIED objects. The six HOLD objects are checked for exclusion and remain `HOLD_EXCLUDED`.

Each VERIFIED object receives exactly one future primary result:

```text
READY_FOR_ADMISSION
BLOCKED_LOCATOR
BLOCKED_SOURCE_IDENTITY
BLOCKED_VARIABLE_IDENTITY
BLOCKED_PROVENANCE
BLOCKED_ATOMICITY
BLOCKED_METHOD_BOUNDARY
```

Additional blockers may be recorded in `blocking_reasons[]`. A blocker is a valid audit result, not a global audit failure.

## 3. Audit-level outcomes

| Audit status | Definition |
|---|---|
| `COMPLETED` | Exactly 40 structurally valid object results; all READY |
| `COMPLETED_WITH_BLOCKERS` | Exactly 40 structurally valid object results; at least one specific BLOCKED result |
| `FAILED_CLOSED` | Global population/input/schema/provenance integrity invalidates the audit |

Examples such as unresolved source identity or missing locator for one object produce `BLOCKED_SOURCE_IDENTITY` or `BLOCKED_LOCATOR` and allow `COMPLETED_WITH_BLOCKERS`.

`FAILED_CLOSED` is limited to global faults:

- 46/40/6 mismatch;
- object missing/duplicate or wrong population;
- HOLD enters the 40-object population;
- frozen input hash/version changes during run;
- incompatible protocol/schema/identity-contract versions;
- systematic provenance or authority loss;
- inability to guarantee read-only inputs;
- accidental formal ID, canonical record, or admission creation;
- output cardinality/structure prevents reliable object accounting.

## 4. Minimum future audit fields

| Field | Required purpose |
|---|---|
| `verification_object_id`, `final_user_status` | Frozen object identity/verdict |
| `adjudication_authority` | Exact authority enum |
| `semantic_recovery_status` | Preserve `SEMANTICALLY_RECOVERED_ONLY` |
| `historical_final_text_status` | Historical final wording only |
| `working_candidate_reference` | Existing reference or `NO_BASELINE_ROW` |
| `source_reference` | Frozen source label |
| `source_identity_gate` / `source_identity_basis` | PASS/BLOCK plus frozen proposed basis |
| `source_identity_alias_note` | Later DOI alias behavior, if applicable |
| `duplicate_source_resolution` | Unique/alias/unresolved |
| `claim_scope` | Fixed source-scoped atomic claim |
| `atomicity_gate` | PASS/BLOCK |
| `atomic_factor_identity`, `atomic_outcome_identity` | One relation |
| `polarity_or_result_class` | Includes inferential NULL class when applicable |
| `support_statement_type` | Exact canonical enum |
| `support_statement_type_original` | Frozen Stage2E wording |
| `inferential_status` | Exact canonical enum |
| `inferential_null_claim_allowed` | YES/NO |
| `evidence_locator_gate` | PASS/BLOCK |
| `source_evidence_text_status` | Source-text locator axis |
| `pdf_artifact_reference`, `page_locator`, `section_table_figure_locator` | Proposed direct locator |
| `methodological_boundary_gate` | PASS/BLOCK |
| `critical_conditions`, `experimental_unit_structure`, `causal_isolation` | Boundary fields |
| `variable_identity_gate`, source/canonical terms, conflict status | Variable control |
| `dataset_family_status`, `shared_dataset_risk`, `independence_cluster` | Dataset provenance |
| `independence_count_eligibility` | Conservative evidence counting |
| `source_internal_consistency_status` | Conflict control |
| `provenance_gate` | PASS/BLOCK |
| `allowed_conclusion`, `forbidden_extrapolation` | Conclusion envelope |
| `primary_object_result`, `blocking_reasons[]` | Object result |
| `claim_candidate_count`, `locator_candidate_count` | Proposed cardinality only |
| `audit_confidence`, `audit_note` | Traceability |

No formal-ID column may contain an instantiated value.

## 5. Future gate procedure

For each object, a future authorized audit would:

1. confirm frozen row/provenance;
2. resolve one source identity candidate and proposed frozen basis without assigning ID;
3. confirm a source-scoped atomic factor–outcome relation;
4. normalize support semantics into the orthogonal fields;
5. locate source evidence and set only the source-text status;
6. preserve historical final-text status independently;
7. check variable identity and all measurement distinctions;
8. check critical conditions, unit structure, causal isolation, scope, and confounding;
9. record dataset family/risk and conservative independence eligibility;
10. preserve exact authority and semantic recovery provenance;
11. confirm conclusion/forbidden-extrapolation envelope;
12. assign one future READY or specific BLOCKED object result.

This specification performs none of those assignments.

## 6. Source-scoped mapping rules

Many-to-one object-to-claim-candidate mapping is allowed only for the same canonical source, same factor/outcome, same polarity/statement type, and compatible conditions/boundaries. Similar claims from different publications remain separate candidates.

The reverse map must support object -> source candidate -> source-scoped claim candidate -> locator candidates, and the reverse direction. Cross-source grouping may be proposed only as future architecture discussion; no family entity or ID is created.

The proposed `source_identity_basis` is frozen at first authorized materialization. If a source first uses `BIBLIOGRAPHIC_FINGERPRINT` and a later DOI is verified as the same source, the DOI is a verified alias/metadata addition; the basis and `source_id` remain unchanged. Only an authorized identity-bearing conflict correction may create replacement/supersedes.

## 7. Support-semantics validation

The audit validator must reject invalid combinations, including:

- `polarity_or_result_class = INFERENTIAL_NULL` with `support_statement_type != PRIMARY_RESULT`;
- `INFERENTIAL_NULL` with `inferential_status != TEST_LOCATED`;
- `INFERENTIAL_NULL` with `inferential_null_claim_allowed != YES`;
- statement type `DESCRIPTIVE_ONLY` with inferential status `TEST_LOCATED`;
- descriptive-only with NULL permission `YES`;
- statement type `MODEL_OR_PREDICTION` with NULL permission `YES`;
- use of `DESCRIPTIVE_ONLY` as an inferential-status value;
- absence of a test treated as evidence for inferential NULL.

If the same source separately and directly supports an inferential NULL relation, a future authorized stage must create an independent `SOURCE_SCOPED_ATOMIC_CLAIM` candidate with `support_statement_type = PRIMARY_RESULT`, `polarity_or_result_class = INFERENTIAL_NULL`, `inferential_status = TEST_LOCATED`, and `inferential_null_claim_allowed = YES`. This audit specification creates no claim, and NULL semantics must never be attached to a `MODEL_OR_PREDICTION` claim.

`support_statement_type_original` is preserved separately and never changes the Stage2E ledger.

## 8. Historical/source-text separation

`historical_final_text_status` is derived only from historical final-text recovery. `source_evidence_text_status` is derived only from the source locator. Direct source text cannot upgrade historical recovery.

All current semantic-only objects retain `SEMANTICALLY_RECOVERED_ONLY` regardless of future locator success.

## 9. Dataset-independence audit

The audit records one of three eligibility values. `UNRESOLVED_DO_NOT_COUNT` permits an otherwise READY object but prevents it from increasing independent-evidence counts. Summary statistics include:

- evidence/claim candidate count;
- resolved unique dataset families/clusters;
- `COUNT_AS_INDEPENDENT` count;
- `DO_NOT_COUNT_AS_INDEPENDENT` count;
- `UNRESOLVED_DO_NOT_COUNT` count.

## 10. Future counting and completeness

```text
READY_FOR_ADMISSION
+ all specific BLOCKED_* counts
= 40 object results
```

The audit separately reports its one audit-level status. Structural completion requires exactly 40 unique object results, exact authority/recovery reconciliation, all six HOLDs excluded, complete reverse mapping, and no formal IDs/records/admission.

A result set such as 39 READY plus 1 `BLOCKED_LOCATOR` is structurally valid and yields `COMPLETED_WITH_BLOCKERS`, not `FAILED_CLOSED`.

## 11. Admission transaction handoff design

The future audit may output transaction candidates, but admission is separate. Each transaction candidate contains one source-scoped atomic claim, source upsert/reuse, required evidence records, and contributing provenance. Failure of one future transaction rolls back only that transaction; all 40 do not have to pass together.

## 12. Special-object protections

- `S2E-B3-06A` and `S2E-B3-06B`: separate descriptive-only component outcomes; no inferential NULL.
- `S2E-B3-07A` and `S2E-B3-07B`: separate non-intake outcomes; same-source confounding retained.
- `S2E-B2-10`: stays in VERIFIED audit population with `NO_BASELINE_ROW`; no synthetic row.
- Exactly six excluded HOLD IDs: `S2E-B1-05`, `HOLD-H1`, `HOLD-H2`, `S2E-B2-02`, `S2E-B2-05`, `S2E-B3-05`.

## 13. Current stop state

```text
AUDIT_SPEC_DESIGNED = YES
PRE_ADMISSION_AUDIT_PERFORMED = NO
OBJECT_READINESS_STATUSES_ASSIGNED = 0
FORMAL_IDS_ASSIGNED = NO
FORMAL_ADMISSION_PERFORMED = NO
SUPPORT_SEMANTICS_NORMALIZATION = PASS
V2_1_CROSS_DOCUMENT_CONSISTENCY = PASS
ARCHITECTURE_V2_1_STATUS = NORMALIZED_PENDING_GPT_FINAL_FREEZE_REVIEW
NEXT_READINESS = READY_FOR_GPT_INDEPENDENT_STAGE2F_ARCHITECTURE_V2_1_FINAL_FREEZE_REVIEW_ONLY
```
