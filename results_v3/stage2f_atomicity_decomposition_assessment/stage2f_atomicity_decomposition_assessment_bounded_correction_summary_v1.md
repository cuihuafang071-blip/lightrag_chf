# Stage2F-C decomposition assessment bounded correction summary v1

## Scope and authority

This v2 package is a bounded correction of the completed Stage2F-C v1 assessment. It covers exactly the same 13 frozen Stage2F-B `BLOCKED_ATOMICITY` parents and applies only the user-approved GPT independent-review corrections. It remains assessment material only.

The five v1 inputs were read without modification and matched their frozen raw SHA-256 values:

| v1 input | Raw SHA-256 |
|---|---|
| assessment ledger v1 | `73f757bfd128883ccd6a2d519eac9993cffeb60ae598798b94dca25559c9e2c3` |
| proposed child candidates v1 | `24c66ec12df098675ca24fbc85c376cbd8cbba3c2d55bc34547c34f738bb3582` |
| parent-child provenance map v1 | `a16e1d420f0e2aeeb685ac87cb8f180129b21aaf5408b859e769156ae6ea7ef9` |
| blocker register v1 | `597ce4ea02f6a2871f388d4e37bd7b2b15b49f2010b5600163fc513d5f91480c` |
| assessment summary v1 | `31dc53296c60e745217122dec1e4587ef672c10b0b2c1db2f85d65ae3509171b` |

## Corrected parent decisions and counting protection

| Parent | Decision | Proposed children | Inferential-null children | dataset_family_id | independence_cluster | independence eligibility |
|---|---:|---:|---:|---|---|---|
| S2E-B1-07A | ALLOW_DECOMPOSITION | 6 | 3 | AUBURN_PAM_HYPOXIA_2026 | INDEPENDENCE_CLUSTER_AUBURN_PAM_HYPOXIA_2026 | COUNT_AS_INDEPENDENT |
| S2E-B1-07B | ALLOW_DECOMPOSITION | 6 | 2 | AUBURN_PAM_HYPOXIA_2026 | INDEPENDENCE_CLUSTER_AUBURN_PAM_HYPOXIA_2026 | COUNT_AS_INDEPENDENT |
| S2E-B1-15 | ALLOW_DECOMPOSITION | 5 | 5 | DAVIDSON_2017_NITRATE | INDEPENDENCE_CLUSTER_DAVIDSON_2017_NITRATE | COUNT_AS_INDEPENDENT |
| S2E-B2-01 | ALLOW_DECOMPOSITION | 6 | 6 | ARAUJO_2025_DO_MANAGEMENT_BUNDLE | INDEPENDENCE_CLUSTER_ARAUJO_2025_DO_MANAGEMENT_BUNDLE | COUNT_AS_INDEPENDENT |
| S2E-B2-03 | ALLOW_DECOMPOSITION | 5 | 5 | SANANDRES_2025_DIURNAL_DO | INDEPENDENCE_CLUSTER_SANANDRES_2025_DIURNAL_DO | COUNT_AS_INDEPENDENT |
| S2E-B2-04 | ALLOW_DECOMPOSITION | 3 | 3 | SANANDRES_2025_DIURNAL_DO | INDEPENDENCE_CLUSTER_SANANDRES_2025_DIURNAL_DO | COUNT_AS_INDEPENDENT |
| S2E-B2-06 | ALLOW_DECOMPOSITION | 4 | 4 | HUANG_2020_CHRONIC_NITRITE | INDEPENDENCE_CLUSTER_HUANG_2020_CHRONIC_NITRITE | COUNT_AS_INDEPENDENT |
| S2E-B2-13 | ALLOW_DECOMPOSITION | 3 | 3 | DAVIDSON_2017_NITRATE | INDEPENDENCE_CLUSTER_DAVIDSON_2017_NITRATE | COUNT_AS_INDEPENDENT |
| S2E-B2-14 | ALLOW_DECOMPOSITION | 7 | 7 | LI_2019_SHARED_LOOP_FLOW | INDEPENDENCE_CLUSTER_LI_2019_SHARED_LOOP_FLOW | UNRESOLVED_DO_NOT_COUNT |
| S2E-B3-02 | ALLOW_DECOMPOSITION | 15 | 7 | LIN_2024_AMMONIA_RECOVERY | INDEPENDENCE_CLUSTER_LIN_2024_AMMONIA_RECOVERY | COUNT_AS_INDEPENDENT |
| S2E-B3-03 | ALLOW_DECOMPOSITION | 6 | 2 | LIN_2024_AMMONIA_RECOVERY | INDEPENDENCE_CLUSTER_LIN_2024_AMMONIA_RECOVERY | COUNT_AS_INDEPENDENT |
| S2E-B3-04 | ALLOW_DECOMPOSITION | 8 | 8 | SANANDRES_2025_DIURNAL_DO | INDEPENDENCE_CLUSTER_SANANDRES_2025_DIURNAL_DO | COUNT_AS_INDEPENDENT |
| S2E-B3-10 | ALLOW_DECOMPOSITION | 3 | 1 | GODOY_2019_BIOFILTER | INDEPENDENCE_CLUSTER_GODOY_2019_BIOFILTER | COUNT_AS_INDEPENDENT |

All 13 parents are `ALLOW_DECOMPOSITION`; no parent remains `KEEP_BLOCKED`. The package contains 77 proposed children, including 56 `INFERENTIAL_NULL` children. Every NULL child has `support_statement_type = PRIMARY_RESULT`, `inferential_status = TEST_LOCATED`, and `inferential_null_claim_allowed = YES`.

`CHILD_CLAIM_ROW_COUNT != INDEPENDENT_EVIDENCE_COUNT`. The 77 child rows map to 8 dataset families and 8 independence clusters, not 77 independent evidence items. Only 7 clusters are count-eligible at the frozen pre-admission level; the Li 2019 shared-loop family remains `UNRESOLVED_DO_NOT_COUNT`. This correction does not itself perform or transition any evidence count.

## Correction A: B3-02 and B3-03 recovery NULL separation

Nine original directional children are retained under their existing temporary IDs. Their corrected allowed conclusions contain only the exposure-period directional result and a non-inferential recovery trend. Independent recovery-versus-control NULL semantics were removed from those nine directional rows.

Nine new tissue-by-marker NULL children were added. Each factor explicitly names the recovery time point (24 h or 48 h) versus control. They do not state complete recovery, causality, or an overall antioxidant/immune conclusion.

## Correction B: S2E-B2-13 delegated adjudication

S2E-B2-13 is corrected from `KEEP_BLOCKED` to `ALLOW_DECOMPOSITION` under `academic_adjudication_authority = GPT_DELEGATED_BY_USER`. Exactly three restricted NULL children were added:

1. selected tissue histopathology assessment;
2. fin-quality scores;
3. Month-2 saprolegniasis prevalence.

No other B2-13 child exists. The child-level forbidden boundary explicitly prohibits chloride NULL, HCO3/bicarbonate NULL, all-blood-chemistry NULL, cataract inference, all-health-indicators-unchanged language, and universal nitrate-safety conclusions.

## Fingerprint reproducibility and provenance

Each v2 proposed-child fingerprint is raw SHA-256 over the UTF-8, pipe-delimited canonical sequence:

`child_temp_id | source_candidate_fingerprint_sha256 | dataset_family_id | independence_cluster | independence_counting_unit | independence_count_eligibility | atomic_factor_identity | atomic_outcome_identity | polarity_or_result_class | support_statement_type | inferential_status | inferential_null_claim_allowed | result_locator | method_locator | allowed_conclusion | forbidden_extrapolation | parent_boundary_inheritance`

All 77 temporary IDs and all 77 fingerprints are unique. Every child reverse-maps to its parent, parent claim-candidate fingerprint, working reference, source fingerprint, dataset family, independence cluster, and frozen locator fingerprints. No formal identifier namespace is used.

## Stop declaration

The v2 blocker register retains its header and has zero data rows. This correction performed no actual decomposition, no modification of Stage2F-B readiness, no readiness transition, no canonical record creation, no formal identifier assignment, and no formal admission. It did not enter KB/path, model/API, LightRAG execution, or experiments. No web, download, OCR, new source, or new academic adjudication was used.

`STAGE2F_C_CORRECTION_STATUS = COMPLETED_PENDING_GPT_FINAL_REVIEW`

`NEXT_READINESS = READY_FOR_GPT_INDEPENDENT_STAGE2F_C_FINAL_RECONCILIATION_ONLY`

