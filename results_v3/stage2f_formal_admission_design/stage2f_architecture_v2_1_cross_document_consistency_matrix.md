# Stage 2F architecture v2.1 cross-document consistency matrix

## 0. Scope and result

This matrix checks only the four v2.1 architecture documents and the bounded support-semantics normalization from v2. It does not execute the 40-object pre-admission audit, assign object readiness, read PDFs, create canonical records, allocate formal IDs, or perform admission.

```text
V2_1_DOCUMENTS_CHECKED = 4
SUPPORT_SEMANTICS_NORMALIZATION = PASS
INFERENTIAL_NULL_RULE_IDENTICAL = YES
MODEL_OR_PREDICTION_NULL_PERMISSION = NO in all documents
INVALID_COMBINATION_RULE_PRESENT = YES in all relevant protocol/schema/audit validators
SOURCE_SCOPED_ATOMIC_CLAIM_UNCHANGED = YES
TRANSACTION_CONTRACT_UNCHANGED = YES
PROVENANCE_CONTRACT_UNCHANGED = YES
V2_1_CROSS_DOCUMENT_CONSISTENCY = PASS
PRE_ADMISSION_AUDIT_PERFORMED = NO
OBJECT_READINESS_STATUSES_ASSIGNED = 0
FORMAL_IDS_ASSIGNED = NO
FORMAL_ADMISSION_PERFORMED = NO
```

## 1. Documents

| Code | Document |
|---|---|
| P | `stage2f_formal_evidence_admission_protocol_v2_1.md` |
| S | `stage2f_canonical_source_claim_evidence_schema_v2_1.md` |
| I | `stage2f_formal_identity_and_provenance_contract_v2_1.md` |
| A | `stage2f_pre_admission_readiness_audit_spec_v2_1.md` |

## 2. Normalized support-semantics contract

The common normative contract is textually identical in P, S, I, and A. It freezes:

```text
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
```

The separate candidate is a design rule for a future authorized stage. No claim is created or materialized here.

| Contract | P | S | I | A | Result |
|---|:---:|:---:|:---:|:---:|---|
| `INFERENTIAL_NULL` requires `PRIMARY_RESULT` | yes | yes | yes | yes | PASS |
| `INFERENTIAL_NULL` requires `TEST_LOCATED` | yes | yes | yes | yes | PASS |
| `INFERENTIAL_NULL` requires NULL permission `YES` | yes | yes | yes | yes | PASS |
| `MODEL_OR_PREDICTION` requires NULL permission `NO` | yes | yes | yes | yes | PASS |
| Separate directly supported inferential NULL becomes a future independent source-scoped atomic claim candidate | yes | yes | yes | yes | PASS |
| NULL semantics cannot attach to `MODEL_OR_PREDICTION` | yes | yes | yes | yes | PASS |

## 3. Validator hard-rule matrix

| Required rejection | P | S | A | Result |
|---|:---:|:---:|:---:|---|
| `INFERENTIAL_NULL` and statement type not `PRIMARY_RESULT` | yes | yes | yes | PASS |
| `INFERENTIAL_NULL` and inferential status not `TEST_LOCATED` | yes | yes | yes | PASS |
| `INFERENTIAL_NULL` and NULL permission not `YES` | yes | yes | yes | PASS |
| `DESCRIPTIVE_ONLY` and `TEST_LOCATED` | yes | yes | yes | PASS |
| `DESCRIPTIVE_ONLY` and NULL permission `YES` | yes | yes | yes | PASS |
| `MODEL_OR_PREDICTION` and NULL permission `YES` | yes | yes | yes | PASS |
| Absence of a test treated as inferential NULL | yes | yes | yes | PASS |

```text
INVALID_COMBINATION_RULE_PRESENT = YES in all relevant protocol/schema/audit validators
```

## 4. Unchanged v2 core architecture

| Contract | P | S | I | A | Result |
|---|:---:|:---:|:---:|:---:|---|
| `VERIFIED != READY_FOR_ADMISSION != ADMITTED` | yes | yes | yes | yes | PASS |
| `HOLD = HOLD_EXCLUDED` | yes | yes | yes | yes | PASS |
| `ONE_RELATION_ONE_CLAIM = REQUIRED` | yes | yes | yes | yes | PASS |
| `CANONICAL_CLAIM_SCOPE = SOURCE_SCOPED_ATOMIC_CLAIM` | yes | yes | yes | yes | PASS |
| Object `BLOCKED_*` differs from audit `FAILED_CLOSED` | yes | yes | yes | yes | PASS |
| `AUDIT_LEVEL_STATUS = COMPLETED / COMPLETED_WITH_BLOCKERS / FAILED_CLOSED` | yes | yes | yes | yes | PASS |
| Per-claim admission transaction and rollback | yes | yes | yes | yes | PASS |
| Stable `source_identity_basis` and later DOI alias rule | yes | yes | yes | yes | PASS |
| Historical final text differs from source evidence text | yes | yes | yes | yes | PASS |
| Exact three-value adjudication authority | yes | yes | yes | yes | PASS |
| `SEMANTICALLY_RECOVERED_ONLY` protection | yes | yes | yes | yes | PASS |
| Dataset-family and conservative independence-count contract | yes | yes | yes | yes | PASS |

The v2.1 files retain the v2 source/claim/evidence layers, cardinalities, object/audit distinction, source identity, transaction, provenance, historical/source-text, authority, semantic-recovery, dataset-family, independence-count, special-object, and fail-closed contracts. Outside the bounded support-semantics normalization and required v2.1 status/version labels, no architectural rule is added, removed, or redesigned.

```text
SOURCE_SCOPED_ATOMIC_CLAIM_UNCHANGED = YES
TRANSACTION_CONTRACT_UNCHANGED = YES
PROVENANCE_CONTRACT_UNCHANGED = YES
NON_NECESSARY_ARCHITECTURAL_REWRITE = NO
```

## 5. Fail-closed and forbidden-state check

If the four v2.1 documents do not retain the identical NULL contract or if a new cross-file conflict is detected, the required result is:

```text
V2_1_STATUS = FAILED_CLOSED
PRE_ADMISSION_AUDIT_READY = NO
```

The completed static text checks found no such conflict. Forbidden-state counters remain:

```text
40_OBJECT_READINESS_AUDIT_EXECUTED = NO
READY_OBJECTS_ASSIGNED = 0
BLOCKED_OBJECTS_ASSIGNED = 0
CANONICAL_SOURCE_RECORDS_CREATED = 0
CANONICAL_CLAIM_RECORDS_CREATED = 0
EVIDENCE_SUPPORT_RECORDS_CREATED = 0
FORMAL_IDS_ASSIGNED = NO
FORMAL_ADMISSION_PERFORMED = NO
```

## 6. Candidate status

```text
SUPPORT_SEMANTICS_NORMALIZATION = PASS
V2_1_CROSS_DOCUMENT_CONSISTENCY = PASS
PRE_ADMISSION_AUDIT_PERFORMED = NO
OBJECT_READINESS_STATUSES_ASSIGNED = 0
FORMAL_IDS_ASSIGNED = NO
FORMAL_ADMISSION_PERFORMED = NO
ARCHITECTURE_V2_1_STATUS = NORMALIZED_PENDING_GPT_FINAL_FREEZE_REVIEW
NEXT_READINESS = READY_FOR_GPT_INDEPENDENT_STAGE2F_ARCHITECTURE_V2_1_FINAL_FREEZE_REVIEW_ONLY
```
