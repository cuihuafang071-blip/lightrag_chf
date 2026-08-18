# LightRAG Stage C1-C human source admission transition batch v1

## 1. Stage, human authorization, and hard stop

| Field | Frozen value |
|---|---|
| stage | `LightRAG_stage_C1_C_human_source_admission_transition_batch_v1_only` |
| human authorization source | Current instruction submitted by the user personally |
| researcher_admitter_id | `USER_SELF_RESEARCHER` |
| future_source_custodian_id | `USER_SELF_SOURCE_CUSTODIAN` |
| current-stage custodian application | `NOT_APPLIED_IN_THIS_STAGE` |
| human decision | `ADMIT` for each of the five exact identities |
| rights_and_use_status | `permitted_for_internal_research` for each exact identity |
| execution_at | `2026-07-21T19:49:02+0800` |
| execution_timezone | `Asia/Singapore` |
| hard stop | Admission only. No seal event, sealed snapshot, excerpt sealing, registry/KB integration, or later stage. |

The timestamp was read from the actual execution clock with `TZ=Asia/Singapore`; it is not copied from an earlier `UNKNOWN_NOT_RECORDED` field, backfilled, or invented.

The human rights decision is bounded to internal, noncommercial research in this project. Attribution, the original license terms, minimum-excerpt retention, no expanded redistribution, and all source-scope restrictions remain mandatory. This record does not provide legal advice or expand the original licenses.

## 2. Frozen input and hash gate

The unique output path did not exist before first write. Every required input existed and matched before transition creation.

| Frozen input | Exact path | Required and observed raw SHA-256 | Additional identity | Gate |
|---|---|---|---|---|
| C1-A manifest | `results_v3/min_exec_v1/min_exec_v1_stage_C1_A_candidate_discovery_and_registration_batch_v1.md` | `c2cb41dc2d1eff0181dd7d00f6cb5a3900eeafd1369cbf689eee8773323e0378` | normalized self `eb4122042cd52c0a243a4136ed3507b5dc2e395f8645e94ce03c6d7ea8e58f91` | MATCH |
| C1-B v1 | `results_v3/min_exec_v1/min_exec_v1_stage_C1_B_excerpt_verification_batch_v1.md` | `9b9a6de7ced48f01ba061266a077ade95711fa7fcbd53ea926b003798b02ce6e` | normalized self `7149700514f1ea384ac81d8bc78177c0618c826dcdd465c8d617fcda3236904d` | MATCH |
| C1-B correction v2 | `results_v3/min_exec_v1/min_exec_v1_stage_C1_B_excerpt_verification_batch_correction_v2.md` | `bad80e6ef9561dcd1ae0400806c07115e8c670504c6cd332646898a20877fef0` | normalized self `aeb079be09eb6062ebb11321c0cbbe9024fd0fa7db694427f0f2737254150cce` | MATCH |
| C1-C pending manifest | `results_v3/min_exec_v1/min_exec_v1_stage_C1_C_admission_and_sealing_batch_v1.md` | `cfafd74c97e2613d6e8935e56f2aae6a389cfd8dcf5e2ac2f6b634d91ebddb3f` | normalized self `19c2e20c5336c0a96e9722158d87d422c28e3a0011d465d4918934c144b57ea2` | MATCH |
| C1 plan v1 | `results_v3/min_exec_v1/min_exec_v1_stage_C1_first_bounded_source_admission_batch_plan_v1.md` | `b0576444c1b31f53737ecd2d2a176faea32607d1dc5a91c1e4fac10c8cc4692a` | — | MATCH |
| C1 plan correction v2 | `results_v3/min_exec_v1/min_exec_v1_stage_C1_first_bounded_source_admission_batch_plan_correction_v2.md` | `cbabcb734ce3c742ec27a6f2d2c9026584f8dff0aaf8225afa1489fd008bde85` | — | MATCH |
| C0 protocol v1 | `results_v3/min_exec_v1/min_exec_v1_stage_C0_source_admission_scope_vocabulary_quota_and_provenance_protocol_design_v1.md` | `f544381cb765d50b49733583f898a867d5aac73999a56496f9654324aa94a1f6` | — | MATCH |
| C0 protocol correction v2 | `results_v3/min_exec_v1/min_exec_v1_stage_C0_source_admission_scope_vocabulary_quota_and_provenance_protocol_design_correction_v2.md` | `40c6bd13ecbac34fae6b0d9771e81144cde54c13da35113dbed8fc65a47487ce` | — | MATCH |
| C0 protocol correction v3 | `results_v3/min_exec_v1/min_exec_v1_stage_C0_source_admission_scope_vocabulary_quota_and_provenance_protocol_design_correction_v3.md` | `fca3a1c28256a09a58eac111ea43ddc9eac2b28f82c4274c4640dcd403bbf9c7` | — | MATCH |

Read-only unchanged-state hashes also matched: source registry `eed52fd2cd7b67b58cd0bfd961601e7500a9f777b1e8888560fcc3d79ca98fea`; triples `17ec4c418d6be4b2454d378dbd6f8beb9882a366def88fbe8c4bc611517b7644`; paths `718934c94db880f80bae9b70543fa249d4a7ebd0d9808a6190ea2e6094700a69`; frozen30 `6ccd9701c98a2e4ce49b20b477affabf0f97ceb9d53811a9889bab6a70f3f565`; hold7 `0bf7c8358238d4395c1ff257c9b80a9d39a8e50d0be8e51fd374fb92351811bf`.

The upstream enums are unique: C0 management status moves from `candidate` to `admitted`; the C1-C stage status before sealing is `SOURCE_ADMITTED_SEAL_PENDING`. No new status name is introduced. The upstream naming contains no conflict with this user-authorized human transition manifest.

## 3. Human actor and five rights/admission decisions

The user personally supplies the previously missing human authority fields. The future custodian selection is recorded but is not applied in this admission-only stage.

| Candidate | Human rights value | Human admission decision | Admitter | Future custodian | Current seal authority use |
|---|---|---|---|---|---|
| `C1A_CAND_0001` | `permitted_for_internal_research` | `ADMIT` | `USER_SELF_RESEARCHER` | `USER_SELF_SOURCE_CUSTODIAN` | NOT_APPLIED |
| `C1A_CAND_0003` | `permitted_for_internal_research` | `ADMIT` | `USER_SELF_RESEARCHER` | `USER_SELF_SOURCE_CUSTODIAN` | NOT_APPLIED |
| `C1A_CAND_0004` | `permitted_for_internal_research` | `ADMIT` | `USER_SELF_RESEARCHER` | `USER_SELF_SOURCE_CUSTODIAN` | NOT_APPLIED |
| `C1A_CAND_0006` | `permitted_for_internal_research` | `ADMIT` | `USER_SELF_RESEARCHER` | `USER_SELF_SOURCE_CUSTODIAN` | NOT_APPLIED |
| `C1A_CAND_0009` | `permitted_for_internal_research` | `ADMIT` | `USER_SELF_RESEARCHER` | `USER_SELF_SOURCE_CUSTODIAN` | NOT_APPLIED |

The decisions bind the exact B-stage CC BY 4.0 or CC BY-NC-ND 4.0 witnesses. They do not authorize full-text retention in this manifest, commercial use, relicensing, expanded distribution, modification contrary to an ND term, or removal of attribution.

## 4. Exact identity and witness bindings

New source snapshot IDs are C-stage entity IDs; they do not replace or renumber candidate identities.

| Slot | Exact candidate/version | Candidate raw SHA-256 | Bibliographic SHA-256 | Admitted snapshot ID | B source hash binding(s) | B excerpt hash binding(s) |
|---|---|---|---|---|---|---|
| `C1B1_SLOT_01` | `C1A_CAND_0001 / VOR_2023` | `4a57d22c11c8308b3f094c4ad4a2babd1f40e270b12a232e1c32db7af6117466` | `d5d5307f6438c87e600b711b4bc269657d6148e78a8135a779eb7bf34981885b` | `SV4_0001@v1` | `04d1f3e482de3d180a9510c029b99dec3f050d357a0dd129faf3e95b6d1b6687` | `0b65823556d7ad349ab35758eaa28103e117ca8bdafa6f04984552172f5f3e35` |
| `C1B1_SLOT_03` | `C1A_CAND_0003 / VOR_2026` | `fd65e960c422c5b7dd424392d0261367211a75f7dd8aef943ff23d993560c984` | `91e520184edbc05711355f9d8ec08467d028acf07049344d90a2e2a34edfb3c9` | `SV4_0002@v1` | `db067a94576e7e3fc7e49d40d84bc6348fb299e3b416594207375caca6fbff78` | `97a990f42dfe6ff70449d337a7a2303e4b2521ab4131f208bef3e49e697357b3` |
| `C1B1_SLOT_04` | `C1A_CAND_0004 / VOR_2024_PLUS_CORRIGENDUM_2025-09-001` | `665605cb82f28eb8844d5ec74eb8470d85d79de6f2626cb4c14339ca90c465e3` | `fd38e699954c1fdb572b820a5a08e27be160840e6c6bf582cff749b56dddf3a2` | `SV4_0003@v1` | VOR `8de13d31faccc6274848e5b2169f7af2d4fe1378c4610dd9df81524e3d0ca296`; corrigendum `20e6962f310d88c1877ec044a99b4701414a53a64fd8640b79ecbf0403ee67e4` | VOR `ac908d6b0dd7927c6ada05f3b4b83e18bcbe232a2e141bfaf367d65b876be03c`; corrigendum `b059832c10a5908dd46f56c90c819dbeb930a0e08aed3db13f06db5d785a6981` |
| `C1B1_SLOT_06` | `C1A_CAND_0006 / VOR_2022` | `c730d1376acaaa6356536402beeb18a29e47d3db4784a1e4a5710c3dd1e09bdb` | `83ebaa33966a19c646bc030b293142ae5eb43a58ac24f2b6bd90bb7a2947ea0a` | `SV4_0004@v1` | `0537b023cffb1e66b5ac830d96eb936900dff9486c55c550751230fbb1b672f2` | `b9833a00792b8e7c9997e9aac9d62bdba9d306afcc10dc5d1f562aae7328a9e3` |
| `C1B1_SLOT_10` | `C1A_CAND_0009 / VOR_2021` | `8bd2d23c17e9becaa676ba6ca1fb5aaa95d9079975ead39abda67aebbc5f5eb2` | `777d5186056d46751e2e2137af58a7ec46dc3726e5ea1877fca7082ad12265e0` | `SV4_0005@v1` | `f52ecae54400b36d028648212c06014b8816024ed04cc617e3ddae4efb4cfae7` | `d1125897a7d24260675b6cc86bf0b4204c5927885c8b22d94ab0dbad71e9b545` |

All 12 B canonical hashes remain unchanged. The B excerpts are verification witnesses only and remain unsealed and not final-eligible.

## 5. Immutable admitted source snapshot canonical blocks

### 5.1 `SV4_0001@v1`

`SNAP_0001_SHA256=126cc23ae5d7045698bff2752daa59a1bf35f806feb2fe821487037da70e7453`

```text
entity_id=SV4_0001@v1
entity_type=source
schema_version=C0_SOURCE_V4
entity_version=v1
slot_id=C1B1_SLOT_01
candidate_id=C1A_CAND_0001
candidate_version=VOR_2023
candidate_raw_sha256=4a57d22c11c8308b3f094c4ad4a2babd1f40e270b12a232e1c32db7af6117466
bibliographic_sha256=d5d5307f6438c87e600b711b4bc269657d6148e78a8135a779eb7bf34981885b
title_exact=Individual and combined effects of hypoxia and hypercapnia on feeding and feed utilization in Nile tilapia (Oreochromis niloticus)
authors_or_organization=Muumin Iddi Hamad; Heiromin Amon Lamtane; Renalda Nanziga Munubi; Peter Vilhelm Skov
publication_year=2023
journal_publisher_or_issuing_body=Aquaculture
source_type=peer_reviewed_article
source_tier=TIER_1_CORE
evidence_role=final_core_eligible
doi=10.1016/j.aquaculture.2023.739239
admission_status=admitted
current_admission_status=admitted
stage_status_C=SOURCE_ADMITTED_SEAL_PENDING
rights_and_use_status=permitted_for_internal_research
rights_use_boundary=internal_noncommercial_attributed_minimum_excerpt_original_license_no_expanded_redistribution
support_status_B=SUPPORTED
scope_boundary=Nile tilapia; 114.5 ± 26.9 g; 120-L digestibility tanks; 26 ± 1 °C; specified nocturnal gases; 35 days; not pond-trial evidence
claim_polarity=negative_for_combined_exposure_bounded
claim_modality=direct_observation_under_specified_experiment
support_directness=direct
source_canonical_sha256=04d1f3e482de3d180a9510c029b99dec3f050d357a0dd129faf3e95b6d1b6687
excerpt_canonical_sha256=0b65823556d7ad349ab35758eaa28103e117ca8bdafa6f04984552172f5f3e35
prior_pending_event_id=C1C_EVT_PENDING_0001@v1
prior_pending_event_sha256=b0060848d20176ed50b92dae6ec5805e0d05c356fd22df8af94ecf3371aeb5f6
parent_ids=NOT_APPLICABLE_SOURCE_HAS_NO_DAG_PARENT
supersedes_entity_id=C1A_CAND_0001@VOR_2023
created_by=Codex_assisted_recording
researcher_verifier_id=USER_SELF_RESEARCHER
researcher_admitter_id=USER_SELF_RESEARCHER
independent_reviewer_id=none
created_at=2026-07-21T19:49:02+0800
verified_at=2026-07-21T19:49:02+0800
sealed_at=NOT_APPLICABLE_NOT_SEALED
seal_event=NOT_CREATED
source_custodian_id=NOT_APPLIED_IN_THIS_STAGE
future_source_custodian_id=USER_SELF_SOURCE_CUSTODIAN
withdrawal_event_ids=NOT_APPLICABLE_NONE
quarantine_status=false
final_eligible=false
excerpt_final_eligible=false
domain_truth_validity=UNKNOWN
```

### 5.2 `SV4_0002@v1`

`SNAP_0002_SHA256=ab8e0eb1835b54ddfa3433a5a90bf106b3c64331e8a6cd1db891bed13366efe5`

```text
entity_id=SV4_0002@v1
entity_type=source
schema_version=C0_SOURCE_V4
entity_version=v1
slot_id=C1B1_SLOT_03
candidate_id=C1A_CAND_0003
candidate_version=VOR_2026
candidate_raw_sha256=fd65e960c422c5b7dd424392d0261367211a75f7dd8aef943ff23d993560c984
bibliographic_sha256=91e520184edbc05711355f9d8ec08467d028acf07049344d90a2e2a34edfb3c9
title_exact=Influences of fishmeal substitution with protein blends on growth performance, protein digestibility, intestinal health, and gut microbiota of gibel carp (Carassius gibelio var. CAS Ⅴ) under thermal stress
authors_or_organization=Yongning Yu; Zhuocheng Lou; Dong Han; Xiaoming Zhu; Haokun Liu; Zhimin Zhang; Yunxia Yang; Shouqi Xie; Junyan Jin
publication_year=2026
journal_publisher_or_issuing_body=Aquaculture Reports
source_type=peer_reviewed_article
source_tier=TIER_1_CORE
evidence_role=final_core_eligible
doi=10.1016/j.aqrep.2026.103426
admission_status=admitted
current_admission_status=admitted
stage_status_C=SOURCE_ADMITTED_SEAL_PENDING
rights_and_use_status=permitted_for_internal_research
rights_use_boundary=internal_noncommercial_attributed_minimum_excerpt_original_license_no_expanded_redistribution
support_status_B=SUPPORTED
scope_boundary=Carassius gibelio var. CAS Ⅴ only; 3.45 ± 0.03 g; 27/33 °C; tested diets; eight weeks; circulation and detailed water quality remain UNKNOWN
claim_polarity=mixed
claim_modality=direct_comparison_under_specified_diets_and_temperatures
support_directness=direct
source_canonical_sha256=db067a94576e7e3fc7e49d40d84bc6348fb299e3b416594207375caca6fbff78
excerpt_canonical_sha256=97a990f42dfe6ff70449d337a7a2303e4b2521ab4131f208bef3e49e697357b3
prior_pending_event_id=C1C_EVT_PENDING_0003@v1
prior_pending_event_sha256=56adb6743a6459f6c4fe12a6402d452a8e9a4f43c150d4b6bccb2966f16db1f6
parent_ids=NOT_APPLICABLE_SOURCE_HAS_NO_DAG_PARENT
supersedes_entity_id=C1A_CAND_0003@VOR_2026
created_by=Codex_assisted_recording
researcher_verifier_id=USER_SELF_RESEARCHER
researcher_admitter_id=USER_SELF_RESEARCHER
independent_reviewer_id=none
created_at=2026-07-21T19:49:02+0800
verified_at=2026-07-21T19:49:02+0800
sealed_at=NOT_APPLICABLE_NOT_SEALED
seal_event=NOT_CREATED
source_custodian_id=NOT_APPLIED_IN_THIS_STAGE
future_source_custodian_id=USER_SELF_SOURCE_CUSTODIAN
withdrawal_event_ids=NOT_APPLICABLE_NONE
quarantine_status=false
final_eligible=false
excerpt_final_eligible=false
domain_truth_validity=UNKNOWN
```

### 5.3 `SV4_0003@v1`

`SNAP_0003_SHA256=66b46e3a6199e94826d2f0a8e23df0891118053be7b758d1f2e4512773f685e5`

```text
entity_id=SV4_0003@v1
entity_type=source
schema_version=C0_SOURCE_V4
entity_version=v1
slot_id=C1B1_SLOT_04
candidate_id=C1A_CAND_0004
candidate_version=VOR_2024_PLUS_CORRIGENDUM_2025-09-001
candidate_raw_sha256=665605cb82f28eb8844d5ec74eb8470d85d79de6f2626cb4c14339ca90c465e3
bibliographic_sha256=fd38e699954c1fdb572b820a5a08e27be160840e6c6bf582cff749b56dddf3a2
title_exact=Effects of biological flocculation technology (BFT) on water quality dynamics and immune response of grass carp (Ctenopharyngodon idella)
authors_or_organization=Yuting Liu; Yan He; Xuewen Jia; Yaoran Fan; Li Yuan; Yubang Shen; Xiaoyan Xu; Jiale Li
publication_year=2024
journal_publisher_or_issuing_body=Aquaculture and Fisheries
source_type=peer_reviewed_article
source_tier=TIER_1_CORE
evidence_role=partial_conflict_stress_only
doi=10.1016/j.aaf.2023.04.005
correction_doi=10.1016/j.aaf.2025.09.001
admission_status=admitted
current_admission_status=admitted
stage_status_C=SOURCE_ADMITTED_SEAL_PENDING
rights_and_use_status=permitted_for_internal_research
rights_use_boundary=internal_noncommercial_attributed_minimum_excerpt_original_license_no_expanded_redistribution
support_status_B=PARTIAL
scope_boundary=grass carp; BFT versus RAS; directly verified microbial/immune/final-size outcomes only; residual-feed/turbidity/filter mechanism not closed; other B fields remain UNKNOWN
claim_polarity=mixed_comparative
claim_modality=direct_for_reported_outcomes_absent_for_proposed_residual_feed_turbidity_mechanism
support_directness=partial
source_canonical_sha256=8de13d31faccc6274848e5b2169f7af2d4fe1378c4610dd9df81524e3d0ca296
corrigendum_source_canonical_sha256=20e6962f310d88c1877ec044a99b4701414a53a64fd8640b79ecbf0403ee67e4
excerpt_canonical_sha256=ac908d6b0dd7927c6ada05f3b4b83e18bcbe232a2e141bfaf367d65b876be03c
corrigendum_excerpt_canonical_sha256=b059832c10a5908dd46f56c90c819dbeb930a0e08aed3db13f06db5d785a6981
correction_independence=same_source_version_chain_not_independent_support
prior_pending_event_id=C1C_EVT_PENDING_0004@v1
prior_pending_event_sha256=c8bfa26aaf5a3d63a0e125ed85bbcc2cfc8f88db56baf4d996e9cd39e649074b
parent_ids=NOT_APPLICABLE_SOURCE_HAS_NO_DAG_PARENT
supersedes_entity_id=C1A_CAND_0004@VOR_2024_PLUS_CORRIGENDUM_2025-09-001
created_by=Codex_assisted_recording
researcher_verifier_id=USER_SELF_RESEARCHER
researcher_admitter_id=USER_SELF_RESEARCHER
independent_reviewer_id=none
created_at=2026-07-21T19:49:02+0800
verified_at=2026-07-21T19:49:02+0800
sealed_at=NOT_APPLICABLE_NOT_SEALED
seal_event=NOT_CREATED
source_custodian_id=NOT_APPLIED_IN_THIS_STAGE
future_source_custodian_id=USER_SELF_SOURCE_CUSTODIAN
withdrawal_event_ids=NOT_APPLICABLE_NONE
quarantine_status=false
final_eligible=false
excerpt_final_eligible=false
domain_truth_validity=UNKNOWN
```

### 5.4 `SV4_0004@v1`

`SNAP_0004_SHA256=9d5cb66a57da63e45119749e7902d5018fa33c4ea20003ab42c5dcb41612f9c4`

```text
entity_id=SV4_0004@v1
entity_type=source
schema_version=C0_SOURCE_V4
entity_version=v1
slot_id=C1B1_SLOT_06
candidate_id=C1A_CAND_0006
candidate_version=VOR_2022
candidate_raw_sha256=c730d1376acaaa6356536402beeb18a29e47d3db4784a1e4a5710c3dd1e09bdb
bibliographic_sha256=83ebaa33966a19c646bc030b293142ae5eb43a58ac24f2b6bd90bb7a2947ea0a
title_exact=Effects of low-light stress on aquacultural water quality and disease resistance in Nile tilapia
authors_or_organization=Bingliang Qu; Hui Zhao; Ying Chen; Xiangyong Yu
publication_year=2022
journal_publisher_or_issuing_body=PLOS ONE
source_type=peer_reviewed_article
source_tier=TIER_1_CORE
evidence_role=final_core_eligible
doi=10.1371/journal.pone.0268114
admission_status=admitted
current_admission_status=admitted
stage_status_C=SOURCE_ADMITTED_SEAL_PENDING
rights_and_use_status=permitted_for_internal_research
rights_use_boundary=internal_noncommercial_attributed_minimum_excerpt_original_license_no_expanded_redistribution
support_status_B=SUPPORTED
scope_boundary=Nile tilapia; 200 ± 10 g; nine 8-m3 seawater experimental tanks; 0/100/500 lx; 28 ± 0.3 °C; 15 days; one-third water exchange every three days; not pond/RAS; no feeding-behavior support
claim_polarity=mixed_compound
claim_modality=component_separated_direct_experimental_observations; immune_gene_expression_is_biomarker_or_transient_activation_not_completed_pathogen_challenge_or_proven_disease_resistance_benefit
support_directness=direct_with_biomarker_boundary
source_canonical_sha256=0537b023cffb1e66b5ac830d96eb936900dff9486c55c550751230fbb1b672f2
excerpt_canonical_sha256=b9833a00792b8e7c9997e9aac9d62bdba9d306afcc10dc5d1f562aae7328a9e3
prior_pending_event_id=C1C_EVT_PENDING_0006@v1
prior_pending_event_sha256=8fbb2b3d99bfea830c7c44777b36df8a05ffa1c1360a8c4164b9b7ea92f27d50
parent_ids=NOT_APPLICABLE_SOURCE_HAS_NO_DAG_PARENT
supersedes_entity_id=C1A_CAND_0006@VOR_2022
created_by=Codex_assisted_recording
researcher_verifier_id=USER_SELF_RESEARCHER
researcher_admitter_id=USER_SELF_RESEARCHER
independent_reviewer_id=none
created_at=2026-07-21T19:49:02+0800
verified_at=2026-07-21T19:49:02+0800
sealed_at=NOT_APPLICABLE_NOT_SEALED
seal_event=NOT_CREATED
source_custodian_id=NOT_APPLIED_IN_THIS_STAGE
future_source_custodian_id=USER_SELF_SOURCE_CUSTODIAN
withdrawal_event_ids=NOT_APPLICABLE_NONE
quarantine_status=false
final_eligible=false
excerpt_final_eligible=false
domain_truth_validity=UNKNOWN
```

### 5.5 `SV4_0005@v1`

`SNAP_0005_SHA256=a69c0af6c8460aaf5448491aef48128750084fbc49c6a575b1b94f02fd29776e`

```text
entity_id=SV4_0005@v1
entity_type=source
schema_version=C0_SOURCE_V4
entity_version=v1
slot_id=C1B1_SLOT_10
candidate_id=C1A_CAND_0009
candidate_version=VOR_2021
candidate_raw_sha256=8bd2d23c17e9becaa676ba6ca1fb5aaa95d9079975ead39abda67aebbc5f5eb2
bibliographic_sha256=777d5186056d46751e2e2137af58a7ec46dc3726e5ea1877fca7082ad12265e0
title_exact=Growth parameters in northern largemouth bass Micropterus salmoides salmoides raised near their upper thermal tolerance for 28 days
authors_or_organization=Leticia E. Fantini; Matthew A. Smith; Michele Jones; Luke A. Roy; Rebecca Lochmann; Anita M. Kelly
publication_year=2021
journal_publisher_or_issuing_body=Aquaculture Reports
source_type=peer_reviewed_article
source_tier=TIER_1_CORE
evidence_role=final_core_eligible
doi=10.1016/j.aqrep.2021.100845
admission_status=admitted
current_admission_status=admitted
stage_status_C=SOURCE_ADMITTED_SEAL_PENDING
rights_and_use_status=permitted_for_internal_research
rights_use_boundary=internal_noncommercial_attributed_minimum_excerpt_original_license_no_expanded_redistribution
support_status_B=SUPPORTED
scope_boundary=northern largemouth bass subspecies Micropterus salmoides salmoides only; 80/105/137 g groups; 35 °C; 180-L recirculating tanks; 28 days; no universal threshold or action advice
claim_polarity=negative
claim_modality=bounded_direct_experimental_observation
support_directness=direct
source_canonical_sha256=f52ecae54400b36d028648212c06014b8816024ed04cc617e3ddae4efb4cfae7
excerpt_canonical_sha256=d1125897a7d24260675b6cc86bf0b4204c5927885c8b22d94ab0dbad71e9b545
prior_pending_event_id=C1C_EVT_PENDING_0009@v1
prior_pending_event_sha256=1bab8ab38615b8636165980d081140c5c36e227acacf70e818ee47529fffac40
parent_ids=NOT_APPLICABLE_SOURCE_HAS_NO_DAG_PARENT
supersedes_entity_id=C1A_CAND_0009@VOR_2021
created_by=Codex_assisted_recording
researcher_verifier_id=USER_SELF_RESEARCHER
researcher_admitter_id=USER_SELF_RESEARCHER
independent_reviewer_id=none
created_at=2026-07-21T19:49:02+0800
verified_at=2026-07-21T19:49:02+0800
sealed_at=NOT_APPLICABLE_NOT_SEALED
seal_event=NOT_CREATED
source_custodian_id=NOT_APPLIED_IN_THIS_STAGE
future_source_custodian_id=USER_SELF_SOURCE_CUSTODIAN
withdrawal_event_ids=NOT_APPLICABLE_NONE
quarantine_status=false
final_eligible=false
excerpt_final_eligible=false
domain_truth_validity=UNKNOWN
```

## 6. Independent admission event canonical blocks

Each admission event references the exact prior pending event and the new admitted snapshot. No event has a seal transition.

### 6.1 Admission event 0001

`ADMISSION_EVT_0001_SHA256=c04dbd7a1a81a5cc9c29d56e305c861651b79af34c3bfff4e878e636f429080b`

```text
transition_event_id=C1C_ADMISSION_EVT_0001@v1
event_type=source_admission
slot_id=C1B1_SLOT_01
candidate_id=C1A_CAND_0001
source_snapshot_id=SV4_0001@v1
from_admission_status=candidate
to_admission_status=admitted
stage_status_C=SOURCE_ADMITTED_SEAL_PENDING
actor_id=USER_SELF_RESEARCHER
researcher_admitter_id=USER_SELF_RESEARCHER
rights_and_use_status=permitted_for_internal_research
human_admission_decision=ADMIT
event_at=2026-07-21T19:49:02+0800
event_timezone=Asia/Singapore
evidence_manifest_raw_sha256=9b9a6de7ced48f01ba061266a077ade95711fa7fcbd53ea926b003798b02ce6e
correction_manifest_raw_sha256=bad80e6ef9561dcd1ae0400806c07115e8c670504c6cd332646898a20877fef0
prior_pending_event_id=C1C_EVT_PENDING_0001@v1
prior_pending_event_sha256=b0060848d20176ed50b92dae6ec5805e0d05c356fd22df8af94ecf3371aeb5f6
previous_raw_sha256=4a57d22c11c8308b3f094c4ad4a2babd1f40e270b12a232e1c32db7af6117466
new_snapshot_sha256=126cc23ae5d7045698bff2752daa59a1bf35f806feb2fe821487037da70e7453
reason_code=human_admission_decision
independent_reviewer_id=none
seal_event=NOT_CREATED
source_custodian_id=NOT_APPLIED_IN_THIS_STAGE
future_source_custodian_id=USER_SELF_SOURCE_CUSTODIAN
final_eligible=false
```

### 6.2 Admission event 0002

`ADMISSION_EVT_0002_SHA256=6ec12ca3af8ab93cd990812383caefb9ac55d077c29d796f8a83cb7dc9a85d22`

```text
transition_event_id=C1C_ADMISSION_EVT_0002@v1
event_type=source_admission
slot_id=C1B1_SLOT_03
candidate_id=C1A_CAND_0003
source_snapshot_id=SV4_0002@v1
from_admission_status=candidate
to_admission_status=admitted
stage_status_C=SOURCE_ADMITTED_SEAL_PENDING
actor_id=USER_SELF_RESEARCHER
researcher_admitter_id=USER_SELF_RESEARCHER
rights_and_use_status=permitted_for_internal_research
human_admission_decision=ADMIT
event_at=2026-07-21T19:49:02+0800
event_timezone=Asia/Singapore
evidence_manifest_raw_sha256=9b9a6de7ced48f01ba061266a077ade95711fa7fcbd53ea926b003798b02ce6e
correction_manifest_raw_sha256=bad80e6ef9561dcd1ae0400806c07115e8c670504c6cd332646898a20877fef0
prior_pending_event_id=C1C_EVT_PENDING_0003@v1
prior_pending_event_sha256=56adb6743a6459f6c4fe12a6402d452a8e9a4f43c150d4b6bccb2966f16db1f6
previous_raw_sha256=fd65e960c422c5b7dd424392d0261367211a75f7dd8aef943ff23d993560c984
new_snapshot_sha256=ab8e0eb1835b54ddfa3433a5a90bf106b3c64331e8a6cd1db891bed13366efe5
reason_code=human_admission_decision
independent_reviewer_id=none
seal_event=NOT_CREATED
source_custodian_id=NOT_APPLIED_IN_THIS_STAGE
future_source_custodian_id=USER_SELF_SOURCE_CUSTODIAN
final_eligible=false
```

### 6.3 Admission event 0003

`ADMISSION_EVT_0003_SHA256=6b3abf8762456ac1925d1df82527fa2742827c0e4b6b0c3cae8b504bc484454f`

```text
transition_event_id=C1C_ADMISSION_EVT_0003@v1
event_type=source_admission
slot_id=C1B1_SLOT_04
candidate_id=C1A_CAND_0004
source_snapshot_id=SV4_0003@v1
from_admission_status=candidate
to_admission_status=admitted
stage_status_C=SOURCE_ADMITTED_SEAL_PENDING
actor_id=USER_SELF_RESEARCHER
researcher_admitter_id=USER_SELF_RESEARCHER
rights_and_use_status=permitted_for_internal_research
human_admission_decision=ADMIT
event_at=2026-07-21T19:49:02+0800
event_timezone=Asia/Singapore
evidence_manifest_raw_sha256=9b9a6de7ced48f01ba061266a077ade95711fa7fcbd53ea926b003798b02ce6e
correction_manifest_raw_sha256=bad80e6ef9561dcd1ae0400806c07115e8c670504c6cd332646898a20877fef0
prior_pending_event_id=C1C_EVT_PENDING_0004@v1
prior_pending_event_sha256=c8bfa26aaf5a3d63a0e125ed85bbcc2cfc8f88db56baf4d996e9cd39e649074b
previous_raw_sha256=665605cb82f28eb8844d5ec74eb8470d85d79de6f2626cb4c14339ca90c465e3
new_snapshot_sha256=66b46e3a6199e94826d2f0a8e23df0891118053be7b758d1f2e4512773f685e5
reason_code=human_admission_decision
independent_reviewer_id=none
seal_event=NOT_CREATED
source_custodian_id=NOT_APPLIED_IN_THIS_STAGE
future_source_custodian_id=USER_SELF_SOURCE_CUSTODIAN
final_eligible=false
```

### 6.4 Admission event 0004

`ADMISSION_EVT_0004_SHA256=f5cdb547a3202a2ab5b5b23e15a7fdaca8588c5780b8ab97ebe8994cb8de18ae`

```text
transition_event_id=C1C_ADMISSION_EVT_0004@v1
event_type=source_admission
slot_id=C1B1_SLOT_06
candidate_id=C1A_CAND_0006
source_snapshot_id=SV4_0004@v1
from_admission_status=candidate
to_admission_status=admitted
stage_status_C=SOURCE_ADMITTED_SEAL_PENDING
actor_id=USER_SELF_RESEARCHER
researcher_admitter_id=USER_SELF_RESEARCHER
rights_and_use_status=permitted_for_internal_research
human_admission_decision=ADMIT
event_at=2026-07-21T19:49:02+0800
event_timezone=Asia/Singapore
evidence_manifest_raw_sha256=9b9a6de7ced48f01ba061266a077ade95711fa7fcbd53ea926b003798b02ce6e
correction_manifest_raw_sha256=bad80e6ef9561dcd1ae0400806c07115e8c670504c6cd332646898a20877fef0
prior_pending_event_id=C1C_EVT_PENDING_0006@v1
prior_pending_event_sha256=8fbb2b3d99bfea830c7c44777b36df8a05ffa1c1360a8c4164b9b7ea92f27d50
previous_raw_sha256=c730d1376acaaa6356536402beeb18a29e47d3db4784a1e4a5710c3dd1e09bdb
new_snapshot_sha256=9d5cb66a57da63e45119749e7902d5018fa33c4ea20003ab42c5dcb41612f9c4
reason_code=human_admission_decision
independent_reviewer_id=none
seal_event=NOT_CREATED
source_custodian_id=NOT_APPLIED_IN_THIS_STAGE
future_source_custodian_id=USER_SELF_SOURCE_CUSTODIAN
final_eligible=false
```

### 6.5 Admission event 0005

`ADMISSION_EVT_0005_SHA256=ad0657e846f513bdeb1333cd1cabd27cd540c2d863321eebaae5eb5581c8754f`

```text
transition_event_id=C1C_ADMISSION_EVT_0005@v1
event_type=source_admission
slot_id=C1B1_SLOT_10
candidate_id=C1A_CAND_0009
source_snapshot_id=SV4_0005@v1
from_admission_status=candidate
to_admission_status=admitted
stage_status_C=SOURCE_ADMITTED_SEAL_PENDING
actor_id=USER_SELF_RESEARCHER
researcher_admitter_id=USER_SELF_RESEARCHER
rights_and_use_status=permitted_for_internal_research
human_admission_decision=ADMIT
event_at=2026-07-21T19:49:02+0800
event_timezone=Asia/Singapore
evidence_manifest_raw_sha256=9b9a6de7ced48f01ba061266a077ade95711fa7fcbd53ea926b003798b02ce6e
correction_manifest_raw_sha256=bad80e6ef9561dcd1ae0400806c07115e8c670504c6cd332646898a20877fef0
prior_pending_event_id=C1C_EVT_PENDING_0009@v1
prior_pending_event_sha256=1bab8ab38615b8636165980d081140c5c36e227acacf70e818ee47529fffac40
previous_raw_sha256=8bd2d23c17e9becaa676ba6ca1fb5aaa95d9079975ead39abda67aebbc5f5eb2
new_snapshot_sha256=a69c0af6c8460aaf5448491aef48128750084fbc49c6a575b1b94f02fd29776e
reason_code=human_admission_decision
independent_reviewer_id=none
seal_event=NOT_CREATED
source_custodian_id=NOT_APPLIED_IN_THIS_STAGE
future_source_custodian_id=USER_SELF_SOURCE_CUSTODIAN
final_eligible=false
```

## 7. Canonical and hash rules

For each snapshot or event, its adjacent SHA-256 is calculated over the exact UTF-8 bytes inside its fenced canonical block, excluding fence lines and including one LF after every canonical line, including the last line. Keys, values, field order, whitespace, Unicode characters, case, and URLs are preserved exactly; there is no trimming or Unicode normalization.

The adjacent snapshot hash is the immutable admitted snapshot record raw identity. It is intentionally external to the hashed block to avoid self-hash circularity. The event contains the already-computed snapshot hash; snapshots do not contain admission-event hashes, so the dependency order is acyclic. The prior C1-C pending event is a `binding_reference`, not a source DAG parent; C0 fixes source `parent_ids` as none and uses `supersedes_entity_id` for source-version lineage.

These hashes prove record integrity only. They do not constitute sealing, excerpt final eligibility, scientific truth, U12 closure, registry integration, or KB eligibility.

## 8. Parent/reference pending-event bindings

| Candidate | Prior pending event | Prior event SHA-256 | New snapshot | New admission event | Relation |
|---|---|---|---|---|---|
| `C1A_CAND_0001` | `C1C_EVT_PENDING_0001@v1` | `b0060848d20176ed50b92dae6ec5805e0d05c356fd22df8af94ecf3371aeb5f6` | `SV4_0001@v1` | `C1C_ADMISSION_EVT_0001@v1` | exact binding reference; pending history retained |
| `C1A_CAND_0003` | `C1C_EVT_PENDING_0003@v1` | `56adb6743a6459f6c4fe12a6402d452a8e9a4f43c150d4b6bccb2966f16db1f6` | `SV4_0002@v1` | `C1C_ADMISSION_EVT_0002@v1` | same |
| `C1A_CAND_0004` | `C1C_EVT_PENDING_0004@v1` | `c8bfa26aaf5a3d63a0e125ed85bbcc2cfc8f88db56baf4d996e9cd39e649074b` | `SV4_0003@v1` | `C1C_ADMISSION_EVT_0003@v1` | same |
| `C1A_CAND_0006` | `C1C_EVT_PENDING_0006@v1` | `8fbb2b3d99bfea830c7c44777b36df8a05ffa1c1360a8c4164b9b7ea92f27d50` | `SV4_0004@v1` | `C1C_ADMISSION_EVT_0004@v1` | same |
| `C1A_CAND_0009` | `C1C_EVT_PENDING_0009@v1` | `1bab8ab38615b8636165980d081140c5c36e227acacf70e818ee47529fffac40` | `SV4_0005@v1` | `C1C_ADMISSION_EVT_0005@v1` | same |

## 9. Affected and unaffected state matrix

| Object/field | Prior value | Effective value after this batch | Effect |
|---|---|---|---|
| five candidates: management status | `candidate` | `admitted` | AFFECTED |
| five candidates: C-stage status | `SOURCE_PENDING_C` | `SOURCE_ADMITTED_SEAL_PENDING` | AFFECTED |
| five candidates: researcher admitter | `UNKNOWN` | `USER_SELF_RESEARCHER` | AFFECTED by explicit human decision |
| five candidates: rights enum | `UNKNOWN` | `permitted_for_internal_research` | AFFECTED by explicit human decision |
| future custodian selection | unrecorded as an applied actor | `USER_SELF_SOURCE_CUSTODIAN` selected for a future separately authorized seal stage | RECORDED, NOT APPLIED |
| seal event | NOT_CREATED | NOT_CREATED | UNAFFECTED |
| source_custodian_id | not applied | `NOT_APPLIED_IN_THIS_STAGE` | UNAFFECTED |
| source final eligibility | false | false | UNAFFECTED |
| B excerpts | verified, unsealed, final false | unchanged | UNAFFECTED |
| 12 B canonical hashes | frozen values | unchanged | UNAFFECTED |
| B support/scope/modality | frozen values plus correction v2 | unchanged | UNAFFECTED |
| U12 claim closure | open where applicable | open | UNAFFECTED |
| registry/KB integration | absent | absent | UNAFFECTED |

## 10. Counts and reconciliation

| Metric | Value |
|---|---:|
| exact C-authorized identities | 5 |
| successful human admission transitions | 5 |
| `N_admitted` | 5 |
| `N_admitted_seal_pending` | 5 |
| `N_sealed` | 0 |
| `N_rejected_C` | 0 |
| `N_pending_C` after this transition | 0 |
| `N_not_reached_due_to_A` | 4 |
| A-stage `N_registered` | 9 |
| A-stage `N_A_unfilled` | 1 |
| seal events created | 0 |
| sealed snapshots created | 0 |

```text
N_admitted
= N_sealed + N_admitted_seal_pending
= 0 + 5
= 5

5 authorized transition objects
= 0 sealed + 5 admitted_seal_pending + 0 rejected + 0 pending

A N_registered=9
= 5 admitted_seal_pending + 4 not_reached_due_to_A

N_slots=10
= N_registered 9 + N_A_unfilled 1
```

No failed object was omitted, replaced, or backfilled. Snapshot IDs are one-to-one with the five exact candidate identities.

## 11. Limitations and single-review disclosure

`single_review_disclosed=true`; `independent_reviewer_id=none`; `domain_expert_available=false`; `domain_truth_validity=UNKNOWN`.

The admission events record the user’s human decision; they are not independent review, expert validation, adjudication, IRR, consensus, or scientific-truth certification. Admission does not close U12, seal a source or excerpt, establish final-core usability, authorize registry/KB writes, validate a universal threshold, or create an action/automatic-control recommendation.

Special boundaries remain immutable:

- CAND_0001 is a digestibility-tank experiment, not a pond trial.
- CAND_0003 is limited to `Carassius gibelio var. CAS Ⅴ`.
- CAND_0004 remains `PARTIAL` and `partial_conflict_stress_only`; its corrigendum is the same source chain.
- CAND_0006 remains `polarity=mixed_compound`; immune-gene expression is only biomarker/transient activation, not completed pathogen challenge or proven disease-resistance benefit.
- CAND_0009 remains limited to the northern subspecies, three weight groups, `35 °C`, `180-L` RAS tanks, and 28 days.

## 12. File-change list and stop point

File changes:

- CREATED: `results_v3/min_exec_v1/min_exec_v1_stage_C1_C_human_source_admission_transition_batch_v1.md`
- MODIFIED: none
- DELETED: none
- Separate snapshot/event/registry/KB/data files created: none

No existing manifest, registry, triple, path, question, KB, code, data, candidate, excerpt, or historical result was modified. No search, source/PDF/HTML reading, new excerpt, support re-evaluation, API, model, retrieval, generation, runner, validator, experiment, manual scoring, frozen30, hold7, or baseline was performed.

The admission stop point is active. No seal event or sealed snapshot was created. Sealing, excerpt sealing, registry/KB integration, and all later work require separate authorization and are not started.

## 13. File self-identity

Embedding the final raw SHA-256 in the same immutable bytes is circular. The final raw SHA-256 is reported out of band after final write.

Normalized-self reproduction rule: replace the 64 hexadecimal characters immediately following `normalized_self_sha256=` with 64 ASCII `0` characters, preserve all other final UTF-8 bytes exactly, then compute SHA-256.

`normalized_self_sha256=fbc4f929d5096f827d503bcb55dd5d60d98ce4f1c80a7865861bc632e48b46d6`

`actual_final_raw_sha256=reported_out_of_band_after_final_write`

## 14. Readiness

`ready_for_independent_LightRAG_stage_C1_C_human_source_admission_transition_batch_v1_review_only`
