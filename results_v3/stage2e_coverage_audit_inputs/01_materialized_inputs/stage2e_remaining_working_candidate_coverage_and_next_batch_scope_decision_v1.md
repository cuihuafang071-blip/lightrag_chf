# Stage 2E remaining working-candidate coverage and next-batch scope decision v1

## Scope

This is a local, read-only semantic coverage audit of the reconstructed 87-row working baseline against the frozen 33-object Stage 2E ledger. It is not formal evidence admission, academic re-adjudication, KB/path construction, or Batch3 package design.

## Inputs

- `stage2e_working_candidate_records_source_reconstructed_v1.tsv`: 87 unique working rows.
- `stage2e_verification_objects_final_33_semantically_recovered_v3.tsv`: 33 unique verification objects; Batch1=19, Batch2=14, VERIFIED=28, HOLD=5.
- Existing local reconstruction/reconciliation material was used only to interpret saved semantic boundaries. No paper was re-read to create a new academic judgment, and no web or external literature source was used.

## Mapping method

Coverage was assigned row by row. `COVERED` requires compatible source/context, factor identity, outcome identity, polarity or statement type, and mapping-critical methodological boundary. Source or topic similarity alone is insufficient.

`PARTIALLY_COVERED` is limited to two explicit structures:

1. `S2E-B2-07` covers the composite-factor and no-component-causal-split boundary shared by `SRCREC-006` through `SRCREC-011`, but not their six outcome relations.
2. `S2E-B1-14` covers TAN within bundled `SRCREC-078`, while the same working row's NO2-N relation remains uncovered.

All other same-source but different-outcome rows remain `NOT_COVERED`. HOLD objects are completed verification attempts; exact HOLD mappings are treated as covered attempts and are not automatically returned to Batch3.

## Programmatically recomputed totals

```text
N_working_records_total = 87
N_verification_objects = 33
N_COVERED = 28
N_PARTIALLY_COVERED = 7
N_NOT_COVERED = 52
N_UNCERTAIN = 0

N_ONE_TO_ONE = 29
N_ONE_OBJECT_TO_MULTI_ROW = 6
N_MULTI_OBJECT_TO_ONE_ROW = 0
N_MANY_TO_MANY = 0
N_UNMAPPED = 52
```

The mapping-relation counts are counts of rows in the 87-row external coverage ledger and sum to 87.

## Coverage by domain

| domain | total | covered | partially covered | not covered | uncertain |
|---|---:|---:|---:|---:|---:|
| SHRIMP | 46 | 14 | 6 | 26 | 0 |
| RAS | 41 | 14 | 1 | 26 | 0 |
| METHOD_SHARED | 0 | 0 | 0 | 0 | 0 |
| **TOTAL** | **87** | **28** | **7** | **52** | **0** |

## Coverage by primary candidate type

| type | total | covered | partially covered | not covered | uncertain |
|---|---:|---:|---:|---:|---:|
| DIRECT_RELATION | 33 | 10 | 4 | 19 | 0 |
| NULL_OR_LIMITED_RESULT | 17 | 15 | 0 | 2 | 0 |
| CAUSAL_BOUNDARY | 1 | 0 | 0 | 1 | 0 |
| MEASUREMENT_OR_SURROGATE_BOUNDARY | 8 | 2 | 0 | 6 | 0 |
| PHYSIOLOGY_OR_MECHANISM | 9 | 0 | 3 | 6 | 0 |
| MICROBIOME | 4 | 1 | 0 | 3 | 0 |
| BIOFILTER_OR_COMPONENT | 7 | 0 | 0 | 7 | 0 |
| SYSTEM_ENGINEERING | 1 | 0 | 0 | 1 | 0 |
| MODEL_OR_PREDICTION | 7 | 0 | 0 | 7 | 0 |
| MEASUREMENT_METHOD | 0 | 0 | 0 | 0 | 0 |
| OTHER | 0 | 0 | 0 | 0 | 0 |

The type table is derived from the primary candidate type of each of the 87 ledger rows. It is machine-reproduced in `stage2e_candidate_type_coverage_summary_v1.tsv`.

## Reverse-map reconciliation

The reverse map contains exactly 33 unique object IDs and preserves all 28 VERIFIED and five HOLD verdicts. Thirty objects map to at least one reconstructed working row. Three are reverse-map-only:

- `HOLD-H1`: completed San Andres survival-conflict HOLD; no distinct reconstructed working row.
- `HOLD-H2`: completed Li feed-intake/shared-loop HOLD; no distinct reconstructed working row.
- `S2E-B2-10`: verified Huang alpha-diversity object; no distinct alpha-diversity row in the reconstructed 87-row baseline.

These reverse-map-only objects are not treated as uncovered working rows and do not enter the provisional shortlist automatically.

## Boundary protection checks

- Feed input was not mapped as feed intake.
- FCR was not mapped as direct intake.
- Click/PAM behavior or proxy rows were not mapped as intake rows.
- Alpha diversity was kept distinct from community composition.
- TAN, NO2-N, and NO3-N were mapped separately.
- Biofilter or bio-element evidence was not promoted to whole-RAS evidence.
- Association, feature importance, or prediction was not promoted to causality.
- Composite treatments were not split into isolated-factor claims.
- HOLD remained distinct from NOT_COVERED and REJECTED.
- `S2E-B2-12` maps only to `SRCREC-076` as `DESCRIPTIVE_ONLY`: both nitrate groups had cumulative survival above 99%; `survival_specific_inferential_test=NOT_LOCATED`; `inferential_null_claim_allowed=NO`. It was not mapped as survival NULL.

## provisional_batch3_shortlist

This list is a provisional scope shortlist only. It is not a formal Batch3 package.

| rank | working_candidate_reference | candidate_type | coverage_gap | why_not_already_covered | priority | source_traceability | mapping_confidence |
|---:|---|---|---|---|---|---|---|
| 1 | SRCREC-011 | PHYSIOLOGY_OR_MECHANISM | Composite waste-accumulation program to hepatopancreas histopathology | B2-07 covers only the composite-factor/causal boundary, not the pathology outcome | HIGH | SHR-GAP-02, Han et al. 2017 | HIGH |
| 2 | SRCREC-013 | PHYSIOLOGY_OR_MECHANISM | NH4+-N exposure to antioxidant-marker damage and incomplete recovery | No existing object covers this exposure-recovery mechanism | HIGH | SHR-PDF-06, Lin et al. 2024 | HIGH |
| 3 | SRCREC-014 | PHYSIOLOGY_OR_MECHANISM | NH4+-N exposure to immune-enzyme suppression and recovery | Distinct immune/recovery outcome absent from the ledger | HIGH | SHR-PDF-06, Lin et al. 2024 | HIGH |
| 4 | SRCREC-023 | BIOFILTER_OR_COMPONENT | Feeding frequency to biofilter ammonia/nitrite removal | Existing RAS objects do not cover component removal performance | HIGH | RAS-GAP-01, Guo et al. 2025 | HIGH |
| 5 | SRCREC-024 | MICROBIOME | Feeding frequency to biofilter alpha-diversity NULL | Existing alpha-diversity object is a different source/treatment; community composition is distinct | HIGH | RAS-GAP-01, Guo et al. 2025 | HIGH |
| 6 | SRCREC-028 | MEASUREMENT_OR_SURROGATE_BOUNDARY | RAS turbidity to feeding latency and feeding duration | Existing intake/click objects use different sources, factors, and outcome identities | HIGH | RAS-GAP-03, Ende et al. 2021 | HIGH |
| 7 | SRCREC-031 | CAUSAL_BOUNDARY | Historical prediction study lacks causal identification | No object freezes the prediction-versus-causality boundary for this dataset | HIGH | RAS-32, Costa et al. 2024 | HIGH |
| 8 | SRCREC-044 | PHYSIOLOGY_OR_MECHANISM | Cyclic DO treatment to selected physiological/blood-marker NULLs | Existing San Andres objects cover growth and feed-utilization outcomes only | HIGH | SHR-PDF-04, San Andres et al. 2025 | HIGH |
| 9 | SRCREC-062 | MEASUREMENT_OR_SURROGATE_BOUNDARY | Temperature to feeding-click activity under system confounding | B1-05 covers food consumption and B1-06 covers click-intake association, not temperature-to-click response | HIGH | SHR-GAP-05, Costa Filho et al. 2026 thermal PAM | HIGH |
| 10 | SRCREC-070 | BIOFILTER_OR_COMPONENT | Temperature to bio-element TAN removal rate | No object covers temperature-response of a RAS component | HIGH | RAS-11, Kinyage and Pedersen 2016 | HIGH |
| 11 | SRCREC-073 | MODEL_OR_PREDICTION | Validated gas-transfer/respiration component model | Existing objects do not cover system-engineering model validation boundaries | HIGH | RAS-20, Wood 1996 | HIGH |
| 12 | SRCREC-082 | BIOFILTER_OR_COMPONENT | Hydraulic loading to trickling-biofilter N-TAN removal | No object covers the component hydraulic-control relation or its bounded NULL contrast | HIGH | RAS-GAP-04, Godoy-Olmos et al. 2019 | HIGH |

The shortlist is bounded at 12 because additional gaps are either ordinary direct relations, redundant rows within the same source/mechanism family, prediction-only molecular details, adjacent evidence, or lower-priority supplements. Ranking is a scoping priority, not direction scoring or a new evidence verdict.

## Static validation and readiness

```text
WORKING_ROWS = 87
WORKING_IDS_UNIQUE = 87
WORKING_ROW_ORDER_PRESERVED = YES
VERIFICATION_OBJECTS = 33
VERIFICATION_OBJECT_IDS_UNIQUE = 33
BATCH1 = 19
BATCH2 = 14
VERIFIED = 28
HOLD = 5
LEDGER_STATUS_TOTAL = 87
MAPPING_RELATION_TOTAL = 87
REVERSE_MAP_ROWS = 33
PROVISIONAL_BATCH3_SHORTLIST_SIZE = 12
UNRESOLVED_MAPPING_DISTORTION = NO
FILES_MODIFIED = NONE
COVERAGE_AUDIT_STATUS = COMPLETED
NEXT_READINESS = READY_FOR_STAGE2E_BATCH3_PACKAGE_DESIGN_ONLY
```

Files created:

1. `stage2e_working_candidate_coverage_ledger_v1.tsv`
2. `stage2e_verification_object_reverse_map_v1.tsv`
3. `stage2e_candidate_type_coverage_summary_v1.tsv`
4. `stage2e_remaining_working_candidate_coverage_and_next_batch_scope_decision_v1.md`

No existing file was modified. The audit stops here and does not enter Batch3 design.
