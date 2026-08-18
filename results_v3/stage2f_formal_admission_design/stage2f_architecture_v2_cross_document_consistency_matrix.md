# Stage 2F architecture v2 cross-document consistency matrix

## 0. Scope and result

This matrix checks the four v2 architecture documents only. It does not execute the pre-admission audit, assign object readiness, create records, allocate IDs, or admit evidence.

```text
V2_DOCUMENTS_CHECKED = 4
MANDATORY_CORRECTIONS_APPLIED = 5
CROSS_DOCUMENT_CONSISTENCY_CHECK = PASS
PRE_ADMISSION_AUDIT_PERFORMED = NO
OBJECT_READINESS_STATUSES_ASSIGNED = 0
FORMAL_IDS_ASSIGNED = NO
FORMAL_ADMISSION_PERFORMED = NO
```

## 1. Documents

| Code | Document |
|---|---|
| P | `stage2f_formal_evidence_admission_protocol_v2.md` |
| S | `stage2f_canonical_source_claim_evidence_schema_v2.md` |
| I | `stage2f_formal_identity_and_provenance_contract_v2.md` |
| A | `stage2f_pre_admission_readiness_audit_spec_v2.md` |

## 2. Mandatory-correction matrix

| # | Contract | Frozen v2 definition | P | S | I | A | Result |
|---:|---|---|:---:|:---:|:---:|:---:|---|
| 1 | Orthogonal support/inference | Statement type is `PRIMARY_RESULT / DESCRIPTIVE_ONLY / MODEL_OR_PREDICTION / CONSTRAINT_ONLY / METHOD_ONLY`; inferential status is only `TEST_LOCATED / NO_TEST_LOCATED / NOT_APPLICABLE`; descriptive-only never acts as inferential-status value | yes | yes | yes | yes | PASS |
| 1a | Descriptive-only | `NO_TEST_LOCATED` or `NOT_APPLICABLE`; NULL permission `NO` | yes | yes | yes | yes | PASS |
| 1b | Inferential NULL | polarity/result class plus `TEST_LOCATED`; NULL permission `YES` | yes | yes | yes | yes | PASS |
| 2 | Claim scope | `CANONICAL_CLAIM_SCOPE = SOURCE_SCOPED_ATOMIC_CLAIM`; exactly one primary canonical source | yes | yes | yes | yes | PASS |
| 2a | Many-to-one object mapping | Same source + same atomic factor/outcome + same polarity/statement type + compatible conditions/boundaries | yes | yes | yes | yes | PASS |
| 2b | Cross-source similarity | Different publications yield different claims; family layer is future-only and not instantiated | yes | yes | yes | yes | PASS |
| 3 | Object result vs audit failure | Object gets READY or specific BLOCKED; individual blocker does not fail global audit | yes | yes | yes | yes | PASS |
| 3a | Audit-level statuses | `COMPLETED / COMPLETED_WITH_BLOCKERS / FAILED_CLOSED`; failed-closed restricted to global integrity faults | yes | yes | yes | yes | PASS |
| 3b | Transaction unit | One source-scoped atomic claim candidate + source upsert/reuse + required evidence + contributing provenance | yes | yes | yes | yes | PASS |
| 3c | Rollback | Failure rolls back one claim transaction only; all 40 need not succeed together | yes | yes | yes | yes | PASS |
| 4 | Source identity basis | First materialization freezes `DOI` or `BIBLIOGRAPHIC_FINGERPRINT` | yes | yes | yes | yes | PASS |
| 4a | Later compatible DOI | Add as verified alias/metadata; source ID and basis unchanged | yes | yes | yes | yes | PASS |
| 4b | Identity conflict | Replacement/supersedes only after authorized identity-bearing correction | yes | yes | yes | yes | PASS |
| 5 | Historical/source text split | `historical_final_text_status` is independent from `source_evidence_text_status` | yes | yes | yes | yes | PASS |
| 5a | Semantic-only protection | Future source locator cannot turn `SEMANTICALLY_RECOVERED_ONLY` into historical verbatim recovery | yes | yes | yes | yes | PASS |

## 3. Core-governance matrix

| Concept | Exact v2 contract | P | S | I | A | Result |
|---|---|:---:|:---:|:---:|:---:|---|
| Verdict/admission separation | `VERIFIED != READY_FOR_ADMISSION != ADMITTED` | yes | yes | yes | yes | PASS |
| HOLD exclusion | `HOLD = HOLD_EXCLUDED`; no formal claim | yes | yes | yes | yes | PASS |
| Atomicity | `ONE_RELATION_ONE_CLAIM = REQUIRED` | yes | yes | yes | yes | PASS |
| Authorities | `USER_DIRECT / USER_DIRECT_PRIOR_FROZEN / GPT_DELEGATED_BY_USER` preserved exactly | yes | yes | yes | yes | PASS |
| Historical text | `historical_final_text_status = RECOVERED / NOT_RECOVERED` | yes | yes | yes | yes | PASS |
| Source text | `source_evidence_text_status = DIRECTLY_LOCATED / NOT_LOCATED / NOT_APPLICABLE` | yes | yes | yes | yes | PASS |
| Semantic recovery | `SEMANTICALLY_RECOVERED_ONLY` remains provenance and is not verbatim | yes | yes | yes | yes | PASS |
| Dataset family | Publication identity separate from dataset family/independence cluster | yes | yes | yes | yes | PASS |
| Independence counting | `COUNT_AS_INDEPENDENT / DO_NOT_COUNT_AS_INDEPENDENT / UNRESOLVED_DO_NOT_COUNT` | yes | yes | yes | yes | PASS |
| Unresolved dataset | May admit if other gates pass; cannot count as independent | yes | yes | yes | yes | PASS |
| Formal-ID boundary | Templates/design only; no instantiated source/claim/evidence/family ID | yes | yes | yes | yes | PASS |
| Audit boundary | Audit spec only; no object-level result assigned | yes | yes | yes | yes | PASS |

## 4. Global fail-closed boundary

All four documents reserve `FAILED_CLOSED` for global structural invalidity: ledger/population mismatch, missing/duplicate object, HOLD contamination, input hash/version drift, incompatible architecture versions, provenance/authority loss, inability to preserve read-only inputs, accidental formal-ID/record/admission creation, or output structure that prevents reliable reconciliation.

Ordinary object deficiencies resolve to their specific `BLOCKED_*` state and support audit-level `COMPLETED_WITH_BLOCKERS`.

## 5. Static forbidden-state check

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
ARCHITECTURE_V2_STATUS = CORRECTED_PENDING_GPT_INDEPENDENT_REVIEW
NEXT_READINESS = READY_FOR_GPT_INDEPENDENT_STAGE2F_ARCHITECTURE_V2_REVIEW_ONLY
```
