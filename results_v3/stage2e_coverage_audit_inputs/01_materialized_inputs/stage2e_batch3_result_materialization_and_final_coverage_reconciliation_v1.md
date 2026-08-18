# Stage 2E Batch3 result materialization and final coverage reconciliation v1

## Scope and frozen authority

This report performs deterministic Batch3 result materialization, ledger merging, programmatic coverage recomputation, and a Stage2E structural closure assessment. It does not reinterpret papers, change any frozen academic verdict, execute Batch4, perform formal evidence admission, assign formal source/claim IDs, build a KB/path, select shrimp versus RAS, or run LightRAG/model/API experiments.

Authoritative Batch3 academic input: `stage2e_batch3_academic_verification_final_reconciliation_v1.md`. All 12 Batch3 objects are marked `GPT_RECONSTRUCTED_OR_REVIEWED_SEMANTIC_BINDING` and `NOT_HISTORICAL_VERBATIM`; adjudication authority is preserved separately as `USER_DIRECT` or `GPT_DELEGATED_BY_USER`.

## 1. Factual ledger reconciliation

### Batch3 object materialization

```text
BATCH3_SELECTED_WORKING_ROWS = 10
BATCH3_ATOMIC_OBJECTS = 12
USER_DIRECT_OBJECTS = 4
GPT_DELEGATED_BY_USER_OBJECTS = 8
BATCH3_VERIFIED = 11
BATCH3_HOLD = 1
BATCH3_NARROWING_REQUIRED = 0
BATCH3_REJECTED = 0
SOLE_BATCH3_HOLD = S2E-B3-05
```

The atomic splits are preserved:

- `SRCREC-023` -> `S2E-B3-06A` ammonia removal + `S2E-B3-06B` nitrite removal.
- `SRCREC-028` -> `S2E-B3-07A` feeding latency + `S2E-B3-07B` total feeding time.

### Merged Stage2E ledger

```text
STAGE2E_TOTAL_OBJECTS = 45
STAGE2E_VERIFIED = 39
STAGE2E_HOLD = 6
STAGE2E_NARROWING_REQUIRED = 0
STAGE2E_REJECTED = 0
FORMAL_VERIFIED_CLAIMS = 0
FORMAL_EVIDENCE_RECORDS_ADMITTED = 0
FORMAL_SOURCE_ID = NOT_ASSIGNED
FORMAL_CLAIM_ID = NOT_ASSIGNED
FORMAL_ADMISSION = NOT_AUTHORIZED
```

The common 25 fields of the previous 33 objects are copied cell-for-cell without semantic or verdict changes. Their adjudication provenance is `USER_DIRECT_PRIOR_FROZEN`; none is relabeled as GPT delegated.

### Post-Batch3 87-row coverage

```text
POST_BATCH3_COVERED = 38
POST_BATCH3_PARTIALLY_COVERED = 6
POST_BATCH3_NOT_COVERED = 43
POST_BATCH3_UNCERTAIN = 0
TOTAL = 87
```

Only the ten frozen Batch3 selected working rows changed relative to the old coverage ledger. `SRCREC-011` changed from partial to covered; the other nine changed from not covered to covered. No unrelated row changed.

`SRCREC-062` is covered because the exact HOLD verification attempt is complete; the temperature/RAS-system confounding remains intact. HOLD is neither NOT_COVERED nor REJECTED.

`SRCREC-023` and `SRCREC-028` use `MULTI_OBJECT_TO_ONE_ROW`; their atomic objects are not merged.

Post-Batch3 row-centric mapping counts:

```text
ONE_TO_ONE = 36
ONE_OBJECT_TO_MULTI_ROW = 5
MULTI_OBJECT_TO_ONE_ROW = 3
MANY_TO_MANY = 0
UNMAPPED = 43
TOTAL = 87
```

## 2. Remaining structural gaps

There are 49 remaining non-covered or partially covered rows: six partial and 43 not covered. These counts describe residual working-row scope, not a mandate for Batch4.

### By candidate type

| candidate_type | remaining total | partially covered | not covered |
|---|---:|---:|---:|
| DIRECT_RELATION | 23 | 4 | 19 |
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
| RAS | 22 | 1 | 21 |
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
| RAS-GAP-03 \| Ende et al. 2021 | 1 | 0 | 1 |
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

### Redundancy, structural novelty, and likely publication relevance

The classification below is a deterministic closure/scoping classification anchored to the prior coverage audit priorities and the frozen Batch3 reconciliation. It is not a new paper verdict.

| gap class | rows | redundancy/profile | structural novelty | likely publication relevance | working rows |
|---|---:|---|---|---|---|
| STRUCTURALLY_NECESSARY | 0 | No unresolved structural category remains after the frozen Batch3 additions. | None | Would be required for current-scope publication logic; no such row remains. | NONE |
| USEFUL_BUT_REDUNDANT | 24 | Same-source outcome variants, already represented boundary families, or overlapping component/mechanism evidence. | Low to moderate | Potentially useful supporting detail, not required to close the current verification structure. | SRCREC-006; SRCREC-007; SRCREC-008; SRCREC-009; SRCREC-010; SRCREC-078; SRCREC-003; SRCREC-024; SRCREC-025; SRCREC-033; SRCREC-036; SRCREC-038; SRCREC-045; SRCREC-050; SRCREC-052; SRCREC-054; SRCREC-067; SRCREC-071; SRCREC-072; SRCREC-079; SRCREC-081; SRCREC-083; SRCREC-084; SRCREC-085 |
| LOW_PRIORITY_SUPPLEMENT | 8 | Ordinary direct relations or limited supplementary outcomes without a new structural boundary. | Low | Supplementary only. | SRCREC-005; SRCREC-012; SRCREC-020; SRCREC-021; SRCREC-022; SRCREC-027; SRCREC-041; SRCREC-080 |
| DEFER_METHOD_MODEL | 7 | Prediction, feature-importance, simulation, or method/model variants after prediction-versus-causality and component-model boundaries are represented. | Methodological rather than evidentiary gap | Potential methods discussion, not a current-scope verification necessity. | SRCREC-026; SRCREC-029; SRCREC-030; SRCREC-053; SRCREC-073; SRCREC-074; SRCREC-087 |
| ADJACENT_OR_OUT_OF_SCOPE | 10 | Acute toxicity, adjacent-evidence, or peripheral production relations outside the present structural priorities. | Outside or adjacent | Not needed for current publication-scope evidence verification. | SRCREC-004; SRCREC-046; SRCREC-047; SRCREC-048; SRCREC-049; SRCREC-056; SRCREC-057; SRCREC-058; SRCREC-059; SRCREC-060 |

```text
STRUCTURALLY_NECESSARY_GAPS = 0
USEFUL_BUT_REDUNDANT = 24
LOW_PRIORITY_SUPPLEMENT = 8
DEFER_METHOD_MODEL = 7
ADJACENT_OR_OUT_OF_SCOPE = 10
CLASSIFIED_REMAINING_ROWS = 49
```

The frozen Batch3 set now represents the previously identified structural families: physiology/recovery, measurement-surrogate boundaries, prediction-versus-causality, biofilter ammonia and nitrite removal, temperature-component response, and hydraulic-loading component response. The remaining rows add redundancy, supplements, model variants, or adjacent scope rather than a missing structure required by the current research scope.

## 3. Closure recommendation

```text
CLOSURE_RECOMMENDATION = STAGE2E_EVIDENCE_VERIFICATION_SUFFICIENT_FOR_CURRENT_RESEARCH_SCOPE
STRUCTURALLY_NECESSARY_GAPS = 0
BATCH4_RECOMMENDED = NO
BATCH4_EXECUTED = NO
```

This recommendation does not use the raw NOT_COVERED count alone. It follows the frozen academic reconciliation and the structural classification above. No Batch4 work is started.

## Static validation

```text
WORKING_BASELINE_ROWS = 87
EXISTING_OBJECTS = 33
EXISTING_VERIFIED = 28
EXISTING_HOLD = 5
BATCH3_ATOMIC_OBJECTS = 12
BATCH3_VERIFIED = 11
BATCH3_HOLD = 1
MERGED_OBJECTS = 45
MERGED_VERIFIED = 39
MERGED_HOLD = 6
OLD_COMMON_FIELDS_CHANGED = 0
UNRELATED_COVERAGE_ROWS_CHANGED = 0
POST_COVERAGE_TOTAL = 87
REVERSE_MAP_ROWS = 45
TYPE_SUMMARY_TOTAL = 87
FILES_MODIFIED = NONE
MATERIALIZATION_STATUS = COMPLETED
NEXT_READINESS = READY_FOR_STAGE2E_CLOSURE_REVIEW_ONLY
```

Files created:

1. `stage2e_batch3_verification_objects_final_12_v1.tsv`
2. `stage2e_verification_objects_final_45_post_batch3_v1.tsv`
3. `stage2e_working_candidate_coverage_ledger_post_batch3_v1.tsv`
4. `stage2e_verification_object_reverse_map_post_batch3_v1.tsv`
5. `stage2e_candidate_type_coverage_summary_post_batch3_v1.tsv`
6. `stage2e_batch3_result_materialization_and_final_coverage_reconciliation_v1.md`

No existing file was modified. Work stops here.
