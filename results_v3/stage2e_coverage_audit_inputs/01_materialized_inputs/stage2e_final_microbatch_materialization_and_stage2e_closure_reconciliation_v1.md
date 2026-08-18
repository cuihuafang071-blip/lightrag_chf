# Stage 2E final microbatch materialization and closure reconciliation v1

## Scope and authority

This is deterministic materialization of frozen object `S2E-B4-F1-01`, a 45-to-46 object merge, the final 87-row coverage recomputation, and a closure reconciliation. It does not create a new academic judgment, read a PDF, change a verdict, create a second B4 object or Batch5, perform formal evidence admission, assign formal source/claim IDs, build a KB/path, choose shrimp versus RAS, or run model/API/LightRAG experiments.

Authoritative academic input: `stage2e_final_microbatch_b4_f1_src027_academic_verification_v1.md`.

## 1. Final microbatch materialization

```text
B4_F1_OBJECTS = 1
OBJECT_ID = S2E-B4-F1-01
WORKING_CANDIDATE_REFERENCE = SRCREC-027
FINAL_VERDICT = VERIFIED
ADJUDICATION_AUTHORITY = GPT_DELEGATED_BY_USER
F4_DIRECT_QUANTITATIVE_INTAKE = YES
CAUSAL_ISOLATION = NO
SOURCE_INTERNAL_CONSISTENCY_FLAG = EFFECT_SIZE_PERCENTAGE_WORDING_CONFLICT
CONSISTENCY_FLAG_EFFECT = NON_FATAL
```

The object preserves the sequential 0/15/38 FAU treatment order, time-cohort and body-size confounding, shared RAS loop, and the prohibition on management thresholds. It does not claim an independent turbidity effect, a 38 FAU optimum, or automatic feeding-control support.

## 2. 46-object reconciliation

```text
PREVIOUS_OBJECTS = 45
NEW_OBJECTS = 1
STAGE2E_TOTAL_OBJECTS = 46
STAGE2E_VERIFIED = 40
STAGE2E_HOLD = 6
NARROWING_REQUIRED = 0
REJECTED = 0
OLD_45_OBJECTS_CHANGED = 0
FORMAL_VERIFIED_CLAIMS = 0
FORMAL_EVIDENCE_RECORDS_ADMITTED = 0
FORMAL_SOURCE_ID = NOT_ASSIGNED
FORMAL_CLAIM_ID = NOT_ASSIGNED
FORMAL_ADMISSION = NOT_AUTHORIZED
```

All 28 common fields of the previous 45-object ledger are copied cell-for-cell and in the same order before the new object is appended.

## 3. Final 87-row coverage

Only `SRCREC-027` changes:

```text
SRCREC-027: NOT_COVERED -> COVERED
MAPPING_RELATION = ONE_TO_ONE
COVERED_BY = S2E-B4-F1-01
UNEXPECTED_COVERAGE_ROWS_CHANGED = 0
```

Final programmatic counts:

```text
FINAL_COVERED = 39
FINAL_PARTIALLY_COVERED = 6
FINAL_NOT_COVERED = 42
FINAL_UNCERTAIN = 0
TOTAL = 87

ONE_TO_ONE = 37
ONE_OBJECT_TO_MULTI_ROW = 5
MULTI_OBJECT_TO_ONE_ROW = 3
MANY_TO_MANY = 0
UNMAPPED = 42
```

HOLD remains a completed verification attempt and is neither NOT_COVERED nor REJECTED.

## 4. Remaining gap reconciliation

The remaining set contains 48 rows: six partially covered and 42 not covered. The classification is carried forward from the existing post-Batch3 closure reconciliation using current working-row semantics; `SRCREC-027` is removed after exact coverage. No paper is re-read and no new academic interpretation is added.

### By candidate type

| candidate_type | remaining total | partially covered | not covered |
|---|---:|---:|---:|
| DIRECT_RELATION | 22 | 4 | 18 |
| NULL_OR_LIMITED_RESULT | 2 | 0 | 2 |
| MEASUREMENT_OR_SURROGATE_BOUNDARY | 4 | 0 | 4 |
| PHYSIOLOGY_OR_MECHANISM | 5 | 2 | 3 |
| MICROBIOME | 3 | 0 | 3 |
| BIOFILTER_OR_COMPONENT | 4 | 0 | 4 |
| SYSTEM_ENGINEERING | 1 | 0 | 1 |
| MODEL_OR_PREDICTION | 7 | 0 | 7 |

### By domain

| domain | remaining total | partially covered | not covered |
|---|---:|---:|---:|
| SHRIMP | 27 | 5 | 22 |
| RAS | 21 | 1 | 20 |
| METHOD_SHARED | 0 | 0 | 0 |

### By source family

| source family | remaining total | partially covered | not covered |
|---|---:|---:|---:|
| RAS-02 \| Huang et al. 2024 | 1 | 0 | 1 |
| RAS-11 \| Kinyage and Pedersen 2016 | 2 | 0 | 2 |
| RAS-20 \| Wood 1996 | 2 | 0 | 2 |
| RAS-32 \| Costa et al. 2024 | 2 | 0 | 2 |
| RAS-GAP-01 \| Guo et al. 2025 | 6 | 0 | 6 |
| RAS-GAP-02 \| Choi et al. 2025 | 3 | 1 | 2 |
| RAS-GAP-04 \| Godoy-Olmos et al. 2019 | 2 | 0 | 2 |
| RAS-GAP-05 \| Li et al. 2019 | 2 | 0 | 2 |
| RAS-GAP-06 \| Lopes et al. 2021 | 1 | 0 | 1 |
| SHR-GAP-00 \| Frias-Espericueta et al. 2000 | 2 | 0 | 2 |
| SHR-GAP-01 \| Seidman and Lawrence 1985 | 1 | 0 | 1 |
| SHR-GAP-02 \| Han et al. 2017 | 5 | 5 | 0 |
| SHR-GAP-03 \| Valencia-Castañeda et al. 2019 | 2 | 0 | 2 |
| SHR-GAP-04 \| Strebel et al. 2023 | 3 | 0 | 3 |
| SHR-PDF-01 \| Zhang et al. 2025 | 3 | 0 | 3 |
| SHR-PDF-02 \| Costa Filho et al. 2026 gradual/abrupt hypoxia | 1 | 0 | 1 |
| SHR-PDF-03 \| Araujo et al. 2025 | 1 | 0 | 1 |
| SHR-PDF-04 \| San Andres et al. 2025 | 1 | 0 | 1 |
| SHR-PDF-05 \| Lin and Chen 2001 acute ammonia-salinity | 2 | 0 | 2 |
| SHR-PDF-06 \| Lin et al. 2024 | 1 | 0 | 1 |
| SHR-PDF-07 \| Lin and Chen 2003 | 2 | 0 | 2 |
| SHR-PDF-08 \| Huang et al. 2020 | 3 | 0 | 3 |

### Structural classification

| gap class | rows | redundancy/profile | structural novelty | likely publication relevance | working rows |
|---|---:|---|---|---|---|
| STRUCTURALLY_NECESSARY | 0 | No unresolved structural category remains after the frozen final microbatch. | None | Would be required for current-scope publication logic; no such row remains. | NONE |
| USEFUL_BUT_REDUNDANT | 24 | Same-source outcome variants, represented boundary families, or overlapping mechanism/component evidence. | Low to moderate | Supporting detail, not required for current structural closure. | SRCREC-006; SRCREC-007; SRCREC-008; SRCREC-009; SRCREC-010; SRCREC-078; SRCREC-003; SRCREC-024; SRCREC-025; SRCREC-033; SRCREC-036; SRCREC-038; SRCREC-045; SRCREC-050; SRCREC-052; SRCREC-054; SRCREC-067; SRCREC-071; SRCREC-072; SRCREC-079; SRCREC-081; SRCREC-083; SRCREC-084; SRCREC-085 |
| LOW_PRIORITY_SUPPLEMENT | 7 | Ordinary direct relations or limited supplementary outcomes without a new structural boundary. | Low | Supplementary only. | SRCREC-005; SRCREC-012; SRCREC-020; SRCREC-021; SRCREC-022; SRCREC-041; SRCREC-080 |
| DEFER_METHOD_MODEL | 7 | Prediction, simulation, or method/model variants after the relevant causal/model boundaries are represented. | Methodological rather than evidentiary | Potential methods discussion, not a current verification necessity. | SRCREC-026; SRCREC-029; SRCREC-030; SRCREC-053; SRCREC-073; SRCREC-074; SRCREC-087 |
| ADJACENT_OR_OUT_OF_SCOPE | 10 | Acute toxicity, adjacent evidence, or peripheral relations outside current structural priorities. | Outside or adjacent | Not needed for current publication-scope verification. | SRCREC-004; SRCREC-046; SRCREC-047; SRCREC-048; SRCREC-049; SRCREC-056; SRCREC-057; SRCREC-058; SRCREC-059; SRCREC-060 |

```text
STRUCTURALLY_NECESSARY_GAPS = 0
USEFUL_BUT_REDUNDANT = 24
LOW_PRIORITY_SUPPLEMENT = 7
DEFER_METHOD_MODEL = 7
ADJACENT_OR_OUT_OF_SCOPE = 10
CLASSIFIED_REMAINING_ROWS = 48
```

The raw number of non-covered rows is not used as a reason to create another batch.

## 5. Closure recommendation

```text
STRUCTURALLY_NECESSARY_GAPS = 0
CLOSURE_RECOMMENDATION = STAGE2E_EVIDENCE_VERIFICATION_SUFFICIENT_FOR_CURRENT_RESEARCH_SCOPE
STAGE2E_FORMALLY_CLOSED_BY_CODEX = NO
SECOND_B4_OBJECT_CREATED = NO
BATCH5_CREATED = NO
```

This is a recommendation for independent final closure review. Codex does not declare Stage2E formally closed.

## Static validation

```text
PREVIOUS_OBJECTS = 45
NEW_OBJECTS = 1
TOTAL_OBJECTS = 46
VERIFIED = 40
HOLD = 6
OLD_45_OBJECTS_CHANGED = 0
WORKING_ROWS = 87
SRCREC_027_CHANGED = YES
UNEXPECTED_COVERAGE_ROWS_CHANGED = 0
FINAL_COVERAGE_TOTAL = 87
REVERSE_MAP_ROWS = 46
TYPE_SUMMARY_TOTAL = 87
FILES_MODIFIED = NONE
MATERIALIZATION_STATUS = COMPLETED
NEXT_READINESS = READY_FOR_GPT_INDEPENDENT_STAGE2E_FINAL_CLOSURE_REVIEW_ONLY
```

Files created:

1. `stage2e_final_microbatch_b4_f1_verification_object_v1.tsv`
2. `stage2e_verification_objects_final_46_post_b4_f1_v1.tsv`
3. `stage2e_working_candidate_coverage_ledger_final_v1.tsv`
4. `stage2e_verification_object_reverse_map_final_v1.tsv`
5. `stage2e_candidate_type_coverage_summary_final_v1.tsv`
6. `stage2e_final_microbatch_materialization_and_stage2e_closure_reconciliation_v1.md`

No existing file was modified. Work stops here.
