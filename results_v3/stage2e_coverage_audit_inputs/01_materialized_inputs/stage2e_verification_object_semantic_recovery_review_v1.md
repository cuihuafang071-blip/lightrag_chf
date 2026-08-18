# Stage 2E verification-object semantic-ledger recovery review v1

## 1. Scope

- Stage: `STAGE2E_VERIFICATION_OBJECT_SEMANTIC_LEDGER_RECOVERY_ONLY`
- Task type: historical semantic recovery only
- Coverage mapping: **NOT PERFORMED**
- New academic adjudication: **NOT PERFORMED**
- Verdict changes: **NONE**
- 87-row working baseline modification: **NONE**
- Existing v1-file modification: **NONE**
- Web or external-source use: **NONE**

Authority order followed: final Stage 2E adjudication -> saved final/narrowed semantics -> current 33-object v1 fields -> local PDF Methods/Results/Tables/Figures -> reconstructed 87-row baseline -> Stage 2C/2D summary.

## 2. Frozen-ledger preservation

```text
TOTAL_OBJECTS = 33
BATCH1_OBJECTS = 19
BATCH2_OBJECTS = 14
VERIFIED = 28
HOLD = 5
NARROWING_REQUIRED = 0
REJECTED = 0
VERDICTS_PRESERVED = YES
IDS_UNIQUE = YES
IDS_MISSING = NO
```

The five frozen HOLD objects remain:

- `S2E-B1-05`
- `HOLD-H1`
- `HOLD-H2`
- `S2E-B2-02`
- `S2E-B2-05`

## 3. Semantic-recovery counts

```text
SEMANTIC_KEY_RECOVERED = 9
SOURCE_REFERENCE_RECOVERED = 12
CRITICAL_BOUNDARY_SUFFICIENT_FOR_MAPPING = 9
VERBATIM_RECOVERED = 0
SEMANTICALLY_RECOVERED_ONLY = 9
UNRESOLVED_SEMANTIC_OBJECTS = 24
```

No object is marked `VERBATIM_RECOVERED`. The saved files contain semantic adjudication summaries and field values, but no complete, demonstrably verbatim final frozen sentence for any object. Codex-authored recovery text is therefore never represented as historical verbatim text.

The nine semantically recovered objects are:

```text
HOLD-H1
HOLD-H2
S2E-B2-01
S2E-B2-02
S2E-B2-05
S2E-B2-06
S2E-B2-07
S2E-B2-08
S2E-B2-12
```

## 4. Unresolved and low-confidence objects

```text
LOW_CONFIDENCE_OBJECT_IDS =
S2E-B1-01
S2E-B1-02
S2E-B1-03
S2E-B1-04
S2E-B1-05
S2E-B1-06
S2E-B1-07A
S2E-B1-07B
S2E-B1-08
S2E-B1-09A
S2E-B1-09B
S2E-B1-10
S2E-B1-11
S2E-B1-12
S2E-B1-13
S2E-B1-14
S2E-B1-15
S2E-B2-03
S2E-B2-04
S2E-B2-09
S2E-B2-10
S2E-B2-11
S2E-B2-13
S2E-B2-14

UNRESOLVED_OBJECT_IDS =
S2E-B1-01
S2E-B1-02
S2E-B1-03
S2E-B1-04
S2E-B1-05
S2E-B1-06
S2E-B1-07A
S2E-B1-07B
S2E-B1-08
S2E-B1-09A
S2E-B1-09B
S2E-B1-10
S2E-B1-11
S2E-B1-12
S2E-B1-13
S2E-B1-14
S2E-B1-15
S2E-B2-03
S2E-B2-04
S2E-B2-09
S2E-B2-10
S2E-B2-11
S2E-B2-13
S2E-B2-14
```

Why unresolved:

1. The saved history does not contain the original Batch 1 parent-object semantic list or a source/outcome binding for the 17 ordinary Batch 1 objects.
2. `S2E-B1-05` can be uniquely associated with the Costa Filho thermal-PAM source and its temperature/system confounding boundary, but the historical object outcome cannot be uniquely recovered as food consumption, click activity, or both.
3. `S2E-B2-03` and `S2E-B2-04` are explicitly tied to San Andres 2025, but the saved history does not bind each ID to one of the multiple non-survival NULL outcomes.
4. `S2E-B2-09`, `S2E-B2-10`, `S2E-B2-11`, `S2E-B2-13`, and `S2E-B2-14` retain identity and verdict only; source, factor, and outcome are not saved.
5. Ordering, expected topic distribution, or likely correspondence to one of the 87 rows was not used to guess missing object identities.

## 5. Five-HOLD hard checks

### S2E-B1-05

- Final status: `HOLD`
- Source reference recoverable: `SHR-GAP-05 | Costa Filho et al. 2026 thermal PAM`
- Frozen boundary retained: each temperature corresponded to one independent recirculating-system identity; temperature and system identity are completely confounded.
- Object-specific outcome: **NOT RECOVERED**
- HOLD resolved: **NO**
- Check: **PASS**

### HOLD-H1

- Final status: `HOLD`
- Source: San Andres 2025
- Relation: cyclic/diurnal DO-aeration treatment -> survival
- Frozen boundary retained: publication-internal survival-result conflict.
- Abstract-versus-main-text side selected: **NO**
- Conflict generalized to other outcomes: **NO**
- Check: **PASS**

### HOLD-H2

- Final status: `HOLD`
- Source: Li 2019
- Relation: flow velocity -> feed intake
- Frozen boundary retained: mixed/time-dependent and source-internally inconsistent direction.
- Shared-loop/experimental-unit problem retained independently.
- Direction selected or conflict resolved: **NO**
- Check: **PASS**

### S2E-B2-02

- Final status: `HOLD`
- HOLD reason retained: `FEED_INPUT_NULL_NOT_DIRECTLY_LOCATED_WITH_INFERENTIAL_STATISTICS`
- `FEED_INPUT != FEED_INTAKE`
- Composite DO-management treatment retained.
- Check: **PASS**

### S2E-B2-05

- Final status: `HOLD`
- HOLD reason retained: `FULL_TEXT_RESULT_LEVEL_SUPPORT_INCOMPLETE`
- Apparent digestibility remains a feed-utilization proxy, not direct intake.
- Abstract-level NULL was not upgraded to full-text result support.
- Check: **PASS**

## 6. B2-12 hard check

```text
verification_object_id = S2E-B2-12
comparison_support_type = DESCRIPTIVE_ONLY
~10 mg/L NO3-N group cumulative survival >99%
~99 mg/L NO3-N group cumulative survival >99%
survival_specific_inferential_test = NOT_LOCATED
inferential_null_claim_allowed = NO
semantic_identity = DESCRIPTIVE_CUMULATIVE_SURVIVAL
SURVIVAL_NULL = NO
```

B2-12 verdict remains `VERIFIED`, but it is a verified descriptive result object and not an inferential NULL object. Check: **PASS**

## 7. Mapping-readiness assessment

The ledger is structurally complete but semantically incomplete:

- all 33 IDs and verdicts are preserved;
- only 9 objects have complete source-factor-outcome-polarity/boundary semantic keys;
- 12 objects have recoverable sources;
- only 9 objects have boundaries sufficient for unambiguous downstream mapping;
- 24 objects remain unresolved.

Because source, factor identity, outcome identity, or mapping-critical boundary is missing for one or more objects, the fail-closed condition is triggered.

```text
SEMANTIC_LEDGER_RECOVERY_STATUS = FAILED_CLOSED
COVERAGE_AUDIT_READY = NO
VERDICTS_PRESERVED = YES
COVERAGE_AUDIT_PERFORMED = NO
```

## 8. Files created and modified

```text
FILES_CREATED =
stage2e_verification_objects_final_33_semantically_recovered_v2.tsv
stage2e_verification_object_semantic_recovery_review_v1.md

FILES_MODIFIED = NONE
```

## 9. Final readiness

```text
NEXT_READINESS = NOT_READY_FOR_COVERAGE_AUDIT
REQUIRED_NEXT_INPUT = AUTHORITATIVE_STAGE2E_OBJECT_TEXT_OR_SOURCE_FACTOR_OUTCOME_BINDING_FOR_ALL_24_UNRESOLVED_IDS
```
