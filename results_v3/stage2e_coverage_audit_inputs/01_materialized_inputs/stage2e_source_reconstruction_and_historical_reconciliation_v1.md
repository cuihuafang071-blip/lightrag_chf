# Stage 2C/2D source-grounded working baseline reconstruction and historical reconciliation v1

## 0. Scope and status

- Stage: `STAGE2C_2D_SOURCE_GROUNDED_WORKING_BASELINE_RECONSTRUCTION_ONLY`
- Reconstruction protocol: `candidate_claim_extraction_v1_patched`
- Claim granularity: `ONE_RELATION_ONE_CLAIM`
- Internet/literature search: **NO**
- External sources: **NO**
- Formal evidence admission: **NO**
- Coverage audit: **NO**
- Formal source_id / claim_id: **NOT ASSIGNED**
- Reconstructed files are non-authoritative working/review artifacts only.
- **RECONSTRUCTION_STATUS = FAILED_CLOSED**

Fail-closed cause: the two saved history files preserve all 33 verification-object identities, batch membership, final verdict counts, HOLD identities/reasons, and several special-object details, but do not preserve the exact semantic relation and final frozen/narrowed text for 25 of the 33 objects. Exact 33-object semantic reconstruction would require invention, so it was not done.

## 1. Actual files read

### 1.1 Full-text PDFs (28)

1. `source fulltexts/Acute toxicity of ammonia on Litopenaeus Õannamei Boone juveniles at different salinity levels.pdf`
2. `source fulltexts/RAS_BIOFILTER_2006_Chen_nitrification_kinetics_review.pdf`
3. `source fulltexts/RAS_BIOFILTER_2006_Malone_rating_fixed_film.pdf`
4. `source fulltexts/RAS_BIOFILTER_2016_Kinyage_temperature_removal_rates.pdf`
5. `source fulltexts/RAS_BIOFILTER_2019_Godoy_temperature_ammonia_hydraulic_accepted_manuscript.pdf`
6. `source fulltexts/RAS_FEEDING_2021_Ende_turbidity_feeding_behavior.pdf`
7. `source fulltexts/RAS_FEED_2012_Pedersen_nitrogen_balances.pdf`
8. `source fulltexts/RAS_FEED_2025_Guo_feeding_frequency_water_quality.pdf`
9. `source fulltexts/RAS_FEED_SYSTEM_2025_Choi_eel_feed_types.pdf`
10. `source fulltexts/RAS_FEED_WATER_2024_Huang_dietary_CN_ratio.pdf`
11. `source fulltexts/RAS_FLOW_2019_Li_turbot_stress_immunity.pdf`
12. `source fulltexts/RAS_METHOD_2021_Lopes_mortality_anomaly_detection.pdf`
13. `source fulltexts/RAS_METHOD_2024_Costa_mortality_prediction.pdf`
14. `source fulltexts/RAS_NITRATE_2017_Davidson_chronic_salmon_health.pdf`
15. `source fulltexts/RAS_OXYGEN_1996_Wood_gas_transfer_respiration_model.pdf`
16. `source fulltexts/SHRIMP_AMMONIA_2000_Frias_mortality_feeding.pdf`
17. `source fulltexts/SHRIMP_AMMONIA_2024_Lin_exposure_recovery.pdf`
18. `source fulltexts/SHRIMP_AMMONIA_NITRITE_2017_Han_accumulation_growth.pdf`
19. `source fulltexts/SHRIMP_DO_1985_Seidman_growth_digestibility.pdf`
20. `source fulltexts/SHRIMP_DO_2025_Araujo_minimum_DO_setpoints.pdf`
21. `source fulltexts/SHRIMP_DO_2025_SanAndres_diurnal_oxygen_variation.pdf`
22. `source fulltexts/SHRIMP_DO_2026_CostaFilho_gradual_abrupt_hypoxia_feeding.pdf`
23. `source fulltexts/SHRIMP_FEEDING_2023_Strebel_on_demand_protein.pdf`
24. `source fulltexts/SHRIMP_FEEDING_2025_Zhang_environmental_factors_PAM.pdf`
25. `source fulltexts/SHRIMP_FEEDING_2026_CostaFilho_thermal_PAM.pdf`
26. `source fulltexts/SHRIMP_NITRITE_2003_Lin_acute_toxicity_salinity.pdf`
27. `source fulltexts/SHRIMP_NITRITE_2020_Huang_chronic_growth_health.pdf`
28. `source fulltexts/SHRIMP_NITROGEN_2019_Valencia_single_ternary_toxicity_accepted_manuscript.pdf`

### 1.2 Saved history files (2)

1. `results_v3/stage2e_coverage_audit_inputs/00_raw_chat_exports/01_stage2c_stage2d_candidate_pool_raw_chat.md`
2. `results_v3/stage2e_coverage_audit_inputs/00_raw_chat_exports/02_stage2e_authoritative_status_reconciliation.md`

No other literature or external source was used.

## 2. PDF count and 28-paper completeness check

- Expected core PDF count: **28**
- Actual core PDF count: **28**
- Count check: **PASS**
- File-level text extraction: all 28 PDFs produced extractable text.
- Encryption: no encrypted input was detected.
- One older PDF emitted malformed/cross-reference-object warnings during parsing, but its pages and substantive text remained extractable. No replacement or external copy was sought.
- Historical-source correspondence: all 28 files could be associated with the Stage 2C/2D source descriptions by author/year/topic. Review/method-only sources were retained as inputs but were not inflated into domain claims.

## 3. Reconstruction method

1. Counted and enumerated the 28 local PDFs without changing them.
2. Read the complete `01_*` and `02_*` history files.
3. Recovered the frozen extraction rules: minimal source-supported relation, `ONE_RELATION_ONE_CLAIM`, directness schema, feeding-measurement schema, NULL preservation, compound-treatment constraints, RAS scope/validation fields, shared-dataset risk, experimental-unit structure, variable-identity status, and support-statement type.
4. Read each PDF text locally and located Methods/Results/Table/Figure support where available.
5. Rebuilt only the historically selected working-relation scope. Reviews did not enter the working candidate count; Malone method notes also did not enter it.
6. Applied the recorded Stage 2D mechanics: source-grounded 84 pre-QC selected candidates, four net additions from result-category splits, and exclusion of one Araujo treatment-manipulation check.
7. Assigned only new `SRCREC-###` candidate temporary IDs. These are not formal claim IDs and do not claim identity with any missing historical row IDs.
8. Used `NOT_REPORTED`, `NOT_LOCATED`, `PENDING_STRUCTURE_VERIFICATION`, and partial-mapping notes rather than inferring unavailable details.
9. Reconstructed the 33-object ledger only to the degree saved history permits. Missing final texts were marked `NOT_LOCATED_IN_SAVED_HISTORY`.
10. Performed static TSV row/column/count/verdict checks. No coverage mapping was performed.

## 4. Working-candidate count

```text
source_grounded_reconstructed_count = 87
historical_declared_count = 87
COUNT_MATCH = YES
```

The count match is an outcome of the recovered source selection and Stage 2D split/demotion mechanics, not a quota adjustment. No record was deleted, duplicated, merged, or invented merely to make the count equal 87.

## 5. Historical mapping reconciliation

### 5.1 Relation-summary mapping

- Clearly mapped to a saved pilot/Stage2C/Stage2D/Stage2E relation summary: **79**
- Partially mapped to saved history but directly supported by the PDF: **8**
- Source-grounded reconstructed relations with no historical relation-summary anchor: **0**

Breakdown of the eight partial mappings:

- `PARTIAL_PILOT_MAPPING`: 6
- `PARTIAL_STAGE2C_MAPPING`: 2

### 5.2 Missing historical row identity

The saved inputs do not contain the original 87-row ledger, its original temporary IDs, or a full row-by-row text dump. Therefore:

```text
exact_original_historical_row_identity_mapping = 0/87
relation-level clear/partial reconstruction mapping = 79/8
```

This is not a coverage audit and must not be used as one.

## 6. Stage 2D split/demotion reconstruction

The Stage 2D arithmetic is reproducible:

```text
84 original selected candidates
+ 4 net additions from splitting
- 1 demoted manipulation check
= 87 normalized working candidates
```

The four Stage 2D split families can be reconstructed from source and history:

1. Han 2017: survival separated from growth.
2. Pedersen 2012: FCR NULL separated from SGR NULL.
3. Guo 2025: growth separated from FCR.
4. San Andres 2025: physiological-marker NULL separated from gene-expression NULL.

The Araujo 2025 “different setpoints produced different DO exposure” item is reproducible as an experimental manipulation check and is excluded from the 87 working candidate rows.

The earlier pilot-patch splits are also protected: Han digestive/oxidative/histological outcomes; Guo time profile/removal performance and alpha/beta/PICRUSt; Costa 2024 prediction-feature and non-causal boundary.

## 7. NULL, boundary, and constraint protection checks

Static inspection confirmed the following protections are present in the reconstructed TSV:

- feed input is not feed intake;
- FCR/digestibility are not direct intake;
- PAM/click measures are feeding behavior/proxy and are not automatically intake;
- Han 2017 remains a composite waste-accumulation program;
- Araujo 2025 remains a composite DO-management treatment;
- Choi 2025 remains a composite feed-type treatment;
- biofilter-component evidence is not promoted to whole-RAS evidence;
- model prediction and feature importance are not causal evidence;
- NULL results are retained;
- RAS-32/Costa 2024 retains `TERMINOLOGY_CONFLICT`;
- Lopes 2021/Costa 2024 retain the high shared-dataset risk and one provisional Sea Eight family;
- Li 2019 retains shared-loop experimental-unit risk;
- San Andres survival is not silently converted into a working candidate;
- Li flow-velocity-to-feed-intake is not silently converted into a working candidate;
- HOLD is not encoded as NOT_COVERED or REJECTED.

## 8. Verification-object reconstruction check

### 8.1 Count/verdict ledger

```text
verification_objects = 33
Batch1 = 19
Batch2 = 14
VERIFIED = 28
HOLD = 5
NARROWING_REQUIRED = 0
REJECTED = 0
```

Count and verdict reconciliation: **PASS**

### 8.2 Exact semantic reconstruction

- Objects with recoverable semantic relation and recoverable/meaningful final text from the saved history: **8**
- Objects for which identity and final verdict are known but exact semantic relation and/or final frozen/narrowed text are missing: **25**
- Exact 33-object semantic reconstruction: **FAIL**

The 25 missing object texts were not reverse-engineered from likely candidates because doing so would invent user-verdict content.

### 8.3 HOLD objects

Batch 1 HOLDs:

- `S2E-B1-05`: temperature completely confounded with recirculating-system identity.
- `HOLD-H1`: San Andres 2025 internal survival-result conflict.
- `HOLD-H2`: Li 2019 feed-intake direction unresolved plus experimental-unit independence unresolved.

Batch 2 HOLDs:

- `S2E-B2-02`: feed-input NULL not directly located with inferential statistics.
- `S2E-B2-05`: full-text result-level support incomplete.

All remain HOLD; none was reclassified as rejected or not covered.

## 9. B2-12 special check

`S2E-B2-12` is reconstructed as:

```text
comparison_support_type = DESCRIPTIVE_ONLY
~10 mg/L NO3-N group cumulative survival >99%
~99 mg/L NO3-N group cumulative survival >99%
survival_specific_inferential_test = NOT_LOCATED
inferential_null_claim_allowed = NO
```

It is **not** reconstructed as “survival inferential NULL.” Check: **PASS**

## 10. Uncertainties

1. The original 87-row historical ledger is absent; new `SRCREC-###` IDs cannot establish historical row identity.
2. Eight working relations have only partial historical summary mapping.
3. Some paper-specific species, size, duration, factor-unit, or exact result-location details were not recoverable from the saved selection narrative and are explicitly marked.
4. One old PDF generated internal object warnings during parsing; content remained available, but the warning is retained.
5. Twenty-five verification objects lack exact semantic/final text in the two saved files.
6. Batch 1 object IDs and verdicts are exact, but most Batch 1 source/relation assignments are not saved.
7. Batch 2 objects 09-11 and 13-14 have exact IDs/verdicts but no saved semantic text; B2-01, B2-03, and B2-04 preserve source/boundary information but not exact final narrowed text.
8. The independently source-grounded Davidson descriptive survival record is present in the reconstructed working TSV, but the saved Stage 2E note states B2-12 had been a package-level placeholder and was not written back to the historical 87 rows. No claim of historical row identity is made.
9. Because exact 33-object reconstruction fails, these artifacts are not safe for an unreviewed downstream coverage audit.

## 11. Files created

1. `results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/stage2e_working_candidate_records_source_reconstructed_v1.tsv`
2. `results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/stage2e_verification_objects_final_33_reconstructed_v1.tsv`
3. `results_v3/stage2e_coverage_audit_inputs/01_materialized_inputs/stage2e_source_reconstruction_and_historical_reconciliation_v1.md`

## 12. Existing-file modification statement

No pre-existing file was modified, deleted, renamed, or replaced. Only the three files listed above were created in the authorized output directory.

## 13. Final gate

```text
PDF_COUNT = 28
RECONSTRUCTED_WORKING_RECORDS = 87
HISTORICAL_DECLARED_WORKING_RECORDS = 87
COUNT_MATCH = YES
VERIFICATION_OBJECTS = 33
BATCH1_OBJECTS = 19
BATCH2_OBJECTS = 14
VERIFIED = 28
HOLD = 5
RECONSTRUCTION_STATUS = FAILED_CLOSED
COVERAGE_AUDIT_PERFORMED = NO
NEXT_READINESS = READY_FOR_GPT_INDEPENDENT_RECONSTRUCTION_REVIEW_ONLY
```
