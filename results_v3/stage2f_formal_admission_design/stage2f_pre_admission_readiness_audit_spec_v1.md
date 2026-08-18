# Stage 2F pre-admission readiness audit specification v1

## 0. Scope

This is the specification for a future audit of the 40 Stage2E VERIFIED objects. It does not execute that audit, assign an object-level readiness result, read PDFs, change academic verdicts, create formal IDs, or admit evidence.

```text
INPUT_VERIFIED_OBJECTS_FOR_FUTURE_AUDIT = 40
HOLD_OBJECTS_EXCLUDED_FROM_AUDIT = 6
PRE_ADMISSION_AUDIT_PERFORMED = NO
```

## 1. Allowed future object outcomes

Each audited VERIFIED object must end with exactly one primary readiness state:

- `READY_FOR_ADMISSION`
- `BLOCKED_LOCATOR`
- `BLOCKED_SOURCE_IDENTITY`
- `BLOCKED_VARIABLE_IDENTITY`
- `BLOCKED_PROVENANCE`
- `BLOCKED_ATOMICITY`
- `BLOCKED_METHOD_BOUNDARY`

Multiple blocking reasons may coexist, but one primary state is selected by the protocol precedence. HOLD objects are not among the 40-object audit population and remain `HOLD_EXCLUDED`.

## 2. Audit input freeze

Before any future audit:

1. Verify the 46-object ledger hash and unique IDs.
2. Recompute `VERIFIED = 40`, `HOLD = 6`.
3. Verify the 87-row working baseline, final coverage ledger, and 46-row reverse map.
4. Freeze protocol/schema/identity-contract versions.
5. Record the exact source-artifact inventory used by the audit.
6. Refuse any run that would alter Stage2E inputs.

The audit population is selected only by `final_user_status = VERIFIED`; coverage status is not an eligibility filter.

## 3. Minimum audit ledger fields

| Field | Required | Description |
|---|---:|---|
| `verification_object_id` | yes | Exact frozen ID |
| `final_user_status` | yes | Must remain VERIFIED |
| `adjudication_authority` | yes | Exact preserved value |
| `historical_text_recovery_status` | yes | Semantic-only/verbatim distinction |
| `working_candidate_reference` | yes | Existing reference or `NO_BASELINE_ROW` |
| `source_reference` | yes | Frozen source label |
| `source_identity_gate` | yes | PASS/BLOCK plus reason |
| `source_identity_basis` | yes | DOI/bibliographic/full-text fingerprint basis |
| `duplicate_source_resolution` | yes | Unique/alias/unresolved |
| `atomicity_gate` | yes | PASS/BLOCK |
| `atomic_factor_identity` | yes | Composite status explicit |
| `atomic_outcome_identity` | yes | Measurement identity explicit |
| `polarity` | yes | Controlled value |
| `support_statement_type` | yes | Primary/descriptive/model/boundary |
| `inferential_status` | yes | Test located/descriptive/not located |
| `inferential_null_claim_allowed` | yes | Boolean |
| `evidence_locator_gate` | yes | PASS/BLOCK |
| `pdf_artifact_reference` | yes | Exact artifact/hash; no new source |
| `page_locator` | yes | Direct page/range |
| `section_table_figure_locator` | yes | At least one direct anchor |
| `methodological_boundary_gate` | yes | PASS/BLOCK |
| `critical_conditions` | yes | Comparator/context/duration |
| `experimental_unit_structure` | yes | Unit, nesting, independence |
| `causal_isolation` | yes | Controlled value |
| `variable_identity_gate` | yes | PASS/BLOCK |
| `source_variable_term` | yes | Source wording/status |
| `canonical_variable_term` | yes | Proposed canonical term |
| `terminology_conflict_status` | yes | None/bounded/blocking |
| `dataset_family_status` | yes | Known/unresolved |
| `shared_dataset_risk` | yes | Controlled value |
| `source_internal_consistency_status` | yes | None/non-fatal/fatal/unresolved |
| `provenance_gate` | yes | PASS/BLOCK |
| `allowed_conclusion` | yes | Frozen maximum conclusion |
| `forbidden_extrapolation` | yes | Preserved constraints |
| `primary_readiness_state` | yes | One allowed future outcome |
| `blocking_reasons` | yes | Complete structured list or `NONE` |
| `claim_candidate_count` | yes | Proposed count only; normally one |
| `evidence_locator_candidate_count` | yes | Proposed locator count |
| `audit_confidence` | yes | HIGH/MEDIUM/LOW; LOW cannot be ready |
| `audit_note` | yes | Bounded explanation |

## 4. Gate algorithm

For each of the 40 VERIFIED objects:

1. **Freeze check:** confirm object cell values and provenance against the authoritative ledger.
2. **Source check:** resolve exactly one canonical bibliographic identity without assigning `source_id`.
3. **Atomicity check:** confirm one factor–outcome relation; block unauthorized decomposition.
4. **Variable check:** retain source and canonical terms; protect all measurement distinctions.
5. **Locator check:** locate direct support and record page plus section/table/figure anchor.
6. **Support check:** classify descriptive/inferential/model/boundary and compatible polarity.
7. **Method check:** confirm conditions, unit structure, causal isolation, system scope, and confounding.
8. **Dataset check:** identify dataset family/shared-data risk or record explicit unresolved state.
9. **Consistency check:** assess the already recorded source-internal conflict only to determine gate compatibility; do not change the academic verdict.
10. **Provenance check:** retain object/working/reverse-map lineage, authority, and recovery status.
11. **Envelope check:** ensure allowed conclusion and forbidden extrapolation survive unchanged or become narrower.
12. **State assignment:** output READY only if every gate passes; otherwise output a concrete BLOCKED state.

No step may create a formal identifier or admitted record.

## 5. Counting rules

Required future audit totals:

```text
AUDIT_INPUT_VERIFIED = 40
READY_FOR_ADMISSION
BLOCKED_LOCATOR
BLOCKED_SOURCE_IDENTITY
BLOCKED_VARIABLE_IDENTITY
BLOCKED_PROVENANCE
BLOCKED_ATOMICITY
BLOCKED_METHOD_BOUNDARY
--------------------------------
SUM = 40
```

Report separately:

- unique verification objects;
- proposed unique source identities;
- proposed atomic claim candidates;
- proposed evidence locators;
- semantic duplicates/many-to-one candidates;
- one-object-to-multiple-record proposals;
- records by adjudication authority;
- records by historical text-recovery status;
- records by dataset family and unique independence cluster;
- descriptive-only, inferential NULL, positive/negative/mixed, prediction/association classes;
- causal isolation YES/PARTIAL/NO/NOT_ASSIGNABLE;
- source-internal consistency flags.

Do not report `READY_FOR_ADMISSION` count as an admitted-claim count.

## 6. Reverse mapping requirements

The future audit must emit a reverse map with one row per verification object and arrays for proposed source/claim/evidence candidates. It must support:

- object -> proposed canonical source identity;
- object -> proposed atomic claim fingerprint(s);
- object -> proposed locator fingerprint(s);
- proposed claim fingerprint -> all contributing verification objects;
- proposed claim fingerprint -> all working rows;
- working row -> proposed claim fingerprint(s);
- dataset family -> all sources/claims/evidence records;
- no-baseline-row objects -> explicit `NO_BASELINE_ROW` group.

Reverse mapping must explain all one-to-many and many-to-one relations. No object may disappear because of deduplication.

## 7. Completeness checks

The future audit passes structural validation only if:

1. exactly 40 unique VERIFIED object IDs are present;
2. all six HOLD IDs are absent from the audited READY/BLOCKED population and present in an exclusion check;
3. each object has exactly one primary readiness state;
4. readiness-state counts sum to 40;
5. every READY object passes every mandatory gate;
6. every BLOCKED object has at least one specific blocking reason;
7. every proposed claim is atomic;
8. every proposed evidence record has a direct locator candidate;
9. descriptive-only and inferential NULL sets are disjoint;
10. composite treatments are not decomposed;
11. source/component/system and proxy/direct distinctions are retained;
12. dataset-family dependence is represented;
13. authority and recovery-status distributions reconcile to the frozen ledger;
14. no formal ID or admission status appears;
15. Stage2E input hashes remain unchanged.

## 8. Fail-closed rules

The future audit status is `FAILED_CLOSED` if any of the following occurs:

- the 46/40/6 ledger does not reconcile;
- a VERIFIED object is missing or duplicated;
- a HOLD object enters admission eligibility;
- source identity cannot be reliably resolved;
- a direct result locator is absent;
- factor/outcome identity requires a new academic judgment;
- atomicity requires an unauthorized split/merge;
- methodological boundaries would be weakened;
- descriptive-only could be mistaken for inferential NULL;
- semantic-only recovery could be labeled verbatim;
- delegated provenance is lost or relabeled;
- shared datasets would be counted independently;
- an object can only be made ready by modifying Stage2E artifacts;
- the run assigns a formal ID or creates an admitted record.

When failed closed, all unresolved object IDs and all gate failures must be listed. No partial set is promoted to admission.

## 9. Special-object audit specifications

### S2E-B3-06A / S2E-B3-06B

- Require separate outcome identities and claim candidates.
- Require descriptive-only status and `inferential_null_claim_allowed = NO`.
- Require component scope; whole-RAS/management conclusions forbidden.
- Shared source/locator is represented without merging ammonia and nitrite.

### S2E-B3-07A / S2E-B3-07B

- Require separate latency and total-feeding-time outcomes.
- Both remain non-intake.
- Both require `causal_isolation = NO` and sequential/time/body-size/shared-loop confounding.

### S2E-B2-10

- Audit population includes it because it is VERIFIED.
- Set `working_candidate_reference = NO_BASELINE_ROW`.
- Preserve alpha diversity as distinct from community composition.
- Do not create an 88th working row.

### HOLD-H1 / HOLD-H2 and all six HOLD

- Exclusion check must find exactly six HOLD objects.
- None receive READY/BLOCKED audit outcomes among the 40 VERIFIED population.
- None generate proposed formal claims.
- H1 conflict and H2 direction/unit issues remain unresolved unless a later separately authorized adjudication changes them.

The exclusion register must enumerate exactly:

```text
S2E-B1-05
HOLD-H1
HOLD-H2
S2E-B2-02
S2E-B2-05
S2E-B3-05
```

Any missing, extra, or renamed HOLD ID fails the population check.

## 10. Audit output package design

A future authorized audit should create, at minimum:

1. `pre_admission_readiness_ledger.tsv` — exactly 40 object rows;
2. `pre_admission_reverse_map.tsv` — object/source/claim/evidence candidate mappings;
3. `pre_admission_blocker_register.tsv` — one row per blocker;
4. `pre_admission_readiness_summary.md` — counts, fail-closed checks, unresolved IDs, and next gate.

These are audit artifacts only. A separate user-authorized transaction is required for any formal admission.

## 11. Current-stage stop condition

```text
AUDIT_SPEC_DESIGNED = YES
PRE_ADMISSION_AUDIT_PERFORMED = NO
OBJECT_READINESS_STATUSES_ASSIGNED = 0
FORMAL_IDS_ASSIGNED = 0
FORMAL_ADMISSION_PERFORMED = NO
```
