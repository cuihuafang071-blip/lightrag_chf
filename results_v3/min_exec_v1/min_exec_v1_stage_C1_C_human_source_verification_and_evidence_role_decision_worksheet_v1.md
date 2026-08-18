# LightRAG Stage C1-C human source verification and evidence-role decision worksheet v1

## 1. Stage, purpose, and hard stop

| Field | Frozen value |
|---|---|
| stage | `LightRAG_stage_C1_C_human_source_verification_and_evidence_role_decision_worksheet_v1_only` |
| artifact type | uncompleted human original-source verification, rights confirmation, and per-source evidence-role decision worksheet |
| intended human actor | user/researcher, after personally checking each exact original source |
| worksheet status | `UNCOMPLETED_TEMPLATE` |
| automatic decisions made | none |
| hard stop | This worksheet does not verify, admit, withdraw, seal, assign an evidence role, or alter authoritative state. |

Only frozen C1-A/C1-B/C1-C metadata and already-retained minimum excerpts are prefilled. No webpage, source body, PDF, attachment, or supplement was revisited. Every human judgment field is `USER_TO_COMPLETE` and must remain so until the user personally performs the corresponding original-source check.

## 2. Frozen input and hash gate

The unique worksheet path did not exist before first write. Every required input existed and matched before worksheet creation.

| Frozen input | Exact path | Required and observed raw SHA-256 | Gate |
|---|---|---|---|
| C1-A manifest | `results_v3/min_exec_v1/min_exec_v1_stage_C1_A_candidate_discovery_and_registration_batch_v1.md` | `c2cb41dc2d1eff0181dd7d00f6cb5a3900eeafd1369cbf689eee8773323e0378` | MATCH |
| C1-B v1 | `results_v3/min_exec_v1/min_exec_v1_stage_C1_B_excerpt_verification_batch_v1.md` | `9b9a6de7ced48f01ba061266a077ade95711fa7fcbd53ea926b003798b02ce6e` | MATCH |
| C1-B correction v2 | `results_v3/min_exec_v1/min_exec_v1_stage_C1_B_excerpt_verification_batch_correction_v2.md` | `bad80e6ef9561dcd1ae0400806c07115e8c670504c6cd332646898a20877fef0` | MATCH |
| C1-C pending manifest | `results_v3/min_exec_v1/min_exec_v1_stage_C1_C_admission_and_sealing_batch_v1.md` | `cfafd74c97e2613d6e8935e56f2aae6a389cfd8dcf5e2ac2f6b634d91ebddb3f` | MATCH |
| admission invalidation/gap record | `results_v3/min_exec_v1/min_exec_v1_stage_C1_C_human_source_admission_transition_batch_v1_independent_review_invalidation_and_gap_record.md` | `813b2d2c8149fb8c99eac21a3d450dc9ad53ac4f7e22832b9053482a5bee9c5a` | MATCH |
| C0 protocol v1 | `results_v3/min_exec_v1/min_exec_v1_stage_C0_source_admission_scope_vocabulary_quota_and_provenance_protocol_design_v1.md` | `f544381cb765d50b49733583f898a867d5aac73999a56496f9654324aa94a1f6` | MATCH |
| C0 protocol correction v2 | `results_v3/min_exec_v1/min_exec_v1_stage_C0_source_admission_scope_vocabulary_quota_and_provenance_protocol_design_correction_v2.md` | `40c6bd13ecbac34fae6b0d9771e81144cde54c13da35113dbed8fc65a47487ce` | MATCH |
| C0 protocol correction v3 | `results_v3/min_exec_v1/min_exec_v1_stage_C0_source_admission_scope_vocabulary_quota_and_provenance_protocol_design_correction_v3.md` | `fca3a1c28256a09a58eac111ea43ddc9eac2b28f82c4274c4640dcd403bbf9c7` | MATCH |
| C1 plan v1 | `results_v3/min_exec_v1/min_exec_v1_stage_C1_first_bounded_source_admission_batch_plan_v1.md` | `b0576444c1b31f53737ecd2d2a176faea32607d1dc5a91c1e4fac10c8cc4692a` | MATCH |
| C1 plan correction v2 | `results_v3/min_exec_v1/min_exec_v1_stage_C1_first_bounded_source_admission_batch_plan_correction_v2.md` | `cbabcb734ce3c742ec27a6f2d2c9026584f8dff0aaf8225afa1489fd008bde85` | MATCH |

The invalidation/gap record normalized-self SHA-256 was independently reproduced as `2cdf3b6a39fa7e32f126bfb50ba5a21fa47f20ade20b2bad3aaf34f5558807d9` — MATCH.

## 3. Authoritative pending state

The hash-valid human admission transition v1 is a historical artifact only. Its semantic authority is `INVALID_NOT_EFFECTIVE`; none of its attempted `admitted` states, human-verifier attributions, verification times, or evidence-role assignments is used in this worksheet.

The authoritative state remains:

```text
current_admission_status=candidate
stage_status_C=SOURCE_PENDING_C
N_admitted_effective=0
N_pending_C_effective=5
N_sealed=0
final_eligible=false
```

Creating or later completing this worksheet does not itself change that state. A separate, schema-complete, explicitly authorized transition would be required after human verification and evidence-role decisions are independently reviewed.

## 4. Exact five-identity binding

| Slot | Candidate | Frozen version | Candidate raw SHA-256 | Bibliographic SHA-256 | Current state |
|---|---|---|---|---|---|
| `C1B1_SLOT_01` | `C1A_CAND_0001` | `VOR_2023` | `4a57d22c11c8308b3f094c4ad4a2babd1f40e270b12a232e1c32db7af6117466` | `d5d5307f6438c87e600b711b4bc269657d6148e78a8135a779eb7bf34981885b` | `candidate / SOURCE_PENDING_C` |
| `C1B1_SLOT_03` | `C1A_CAND_0003` | `VOR_2026` | `fd65e960c422c5b7dd424392d0261367211a75f7dd8aef943ff23d993560c984` | `91e520184edbc05711355f9d8ec08467d028acf07049344d90a2e2a34edfb3c9` | `candidate / SOURCE_PENDING_C` |
| `C1B1_SLOT_04` | `C1A_CAND_0004` | `VOR_2024_PLUS_CORRIGENDUM_2025-09-001` | `665605cb82f28eb8844d5ec74eb8470d85d79de6f2626cb4c14339ca90c465e3` | `fd38e699954c1fdb572b820a5a08e27be160840e6c6bf582cff749b56dddf3a2` | `candidate / SOURCE_PENDING_C` |
| `C1B1_SLOT_06` | `C1A_CAND_0006` | `VOR_2022` | `c730d1376acaaa6356536402beeb18a29e47d3db4784a1e4a5710c3dd1e09bdb` | `83ebaa33966a19c646bc030b293142ae5eb43a58ac24f2b6bd90bb7a2947ea0a` | `candidate / SOURCE_PENDING_C` |
| `C1B1_SLOT_10` | `C1A_CAND_0009` | `VOR_2021` | `8bd2d23c17e9becaa676ba6ca1fb5aaa95d9079975ead39abda67aebbc5f5eb2` | `777d5186056d46751e2e2137af58a7ec46dc3726e5ea1877fca7082ad12265e0` | `candidate / SOURCE_PENDING_C` |

No rejected/unfilled source, SLOT_08 object, replacement, or new source is included.

## 5. User completion instructions

For each source, the user must personally open the exact official VOR and, where applicable, the formal corrigendum; compare the frozen metadata, version, rights witness, minimum excerpt, exact locator, surrounding context, scope, and status notices; then complete all 19 fields in that source's `USER COMPLETION BLOCK`.

Completion rules:

1. Replace `USER_TO_COMPLETE` only after performing that specific check. Do not change the frozen prefill.
2. `human_verification_decision` permits only `PASS`, `FAIL`, or `PENDING`.
3. `rights_and_use_status` must be one exact frozen enum from Section 8, based on the user's own rights-witness check.
4. `evidence_role_decision` must be chosen independently for each source from Section 7. It cannot be derived from support, tier, license, or a desired admission result.
5. `human_verification_at` must be the actual time of the user's completed check, with timezone. It must not be copied from C1-B or the invalid admission artifact.
6. `researcher_verifier_id` may be filled only by the person who personally completed every required comparison for that source.
7. Describe every mismatch in `differences_from_C1B`; do not silently reconcile or infer missing data.
8. If any required point is unresolved, use `PENDING` for the verification decision and retain the authoritative candidate/pending state.

## 6. Five independent human verification worksheets

### 6.1 `C1B1_SLOT_01 / C1A_CAND_0001 / VOR_2023`

#### Frozen C1-B prefill — do not edit

- Title: *Individual and combined effects of hypoxia and hypercapnia on feeding and feed utilization in Nile tilapia (Oreochromis niloticus)*
- Authors: Muumin Iddi Hamad; Heiromin Amon Lamtane; Renalda Nanziga Munubi; Peter Vilhelm Skov
- Year/journal: 2023; *Aquaculture* 567, article 739239
- DOI: `10.1016/j.aquaculture.2023.739239`
- Official VOR: <https://www.sciencedirect.com/science/article/pii/S0044848623000121>
- Institutional VOR record: <https://orbit.dtu.dk/en/publications/individual-and-combined-effects-of-hypoxia-and-hypercapnia-on-fee/>
- License witness: `CC_BY_4.0`; <https://creativecommons.org/licenses/by/4.0/>
- Source canonical SHA-256: `04d1f3e482de3d180a9510c029b99dec3f050d357a0dd129faf3e95b6d1b6687`
- Excerpt canonical SHA-256: `0b65823556d7ad349ab35758eaa28103e117ca8bdafa6f04984552172f5f3e35`
- B-stage minimum excerpt: “never fully recovered their appetite”
- Exact locator: `VOR HTML|Results 3.3 Appetite assessment|paragraph 1|Figure 3 context`
- Frozen scope: all-male Nile tilapia; mean body weight `114.5 ± 26.9 g`; `n=160`; sixteen `120-L` digestibility tanks; `26 ± 1 °C`; five weeks/35 days; specified nocturnal hypoxia/hypercapnia treatments.
- B-stage finding: `support=SUPPORTED`; `polarity=negative`; `modality=observed under the specified experiment`; `directness=direct experimental measurement`.
- Frozen UNKNOWN: formal life-stage label is `UNKNOWN`.
- Version/status review: VOR/DOI matched; no linked correction, retraction, or EOC located in the frozen official checks as of `2026-07-21`.
- Mandatory risk prompt: digestibility tanks only; the earthen-pond sentence is background and must not be treated as pond-trial evidence.

#### USER COMPLETION BLOCK

```text
original_source_opened=USER_TO_COMPLETE
title_authors_year_doi_matched=USER_TO_COMPLETE
exact_VOR_or_corrigendum_matched=USER_TO_COMPLETE
license_witness_matched=USER_TO_COMPLETE
excerpt_text_matched=USER_TO_COMPLETE
exact_locator_matched=USER_TO_COMPLETE
surrounding_context_checked=USER_TO_COMPLETE
species_or_strain_matched=USER_TO_COMPLETE
system_scope_matched=USER_TO_COMPLETE
temperature_weight_duration_matched=USER_TO_COMPLETE
correction_retraction_EOC_checked=USER_TO_COMPLETE
differences_from_C1B=USER_TO_COMPLETE
human_verification_decision=USER_TO_COMPLETE
rights_and_use_status=USER_TO_COMPLETE
evidence_role_decision=USER_TO_COMPLETE
human_scope_note=USER_TO_COMPLETE
human_verification_at=USER_TO_COMPLETE
researcher_verifier_id=USER_TO_COMPLETE
```

### 6.2 `C1B1_SLOT_03 / C1A_CAND_0003 / VOR_2026`

#### Frozen C1-B prefill — do not edit

- Title: *Influences of fishmeal substitution with protein blends on growth performance, protein digestibility, intestinal health, and gut microbiota of gibel carp (Carassius gibelio var. CAS Ⅴ) under thermal stress*
- Authors: Yongning Yu; Zhuocheng Lou; Dong Han; Xiaoming Zhu; Haokun Liu; Zhimin Zhang; Yunxia Yang; Shouqi Xie; Junyan Jin
- Year/journal: 2026; *Aquaculture Reports* 47, article 103426
- DOI: `10.1016/j.aqrep.2026.103426`
- Official VOR: <https://www.sciencedirect.com/science/article/pii/S2352513426000669>
- License witness: `CC_BY-NC-ND_4.0`; <https://creativecommons.org/licenses/by-nc-nd/4.0/>
- Source canonical SHA-256: `db067a94576e7e3fc7e49d40d84bc6348fb299e3b416594207375caca6fbff78`
- Excerpt canonical SHA-256: `97a990f42dfe6ff70449d337a7a2303e4b2521ab4131f208bef3e49e697357b3`
- B-stage minimum excerpt: “High temperature (33 °C) enhanced feed intake and final body weight, but reduced feed efficiency”
- Exact locator: `VOR HTML|Abstract|results paragraph`
- Frozen scope: exactly `Carassius gibelio var. CAS Ⅴ`; starting weight `3.45 ± 0.03 g`; 24 tanks; 30 fish/tank; four diets at each temperature; three tank replicates; `27 °C` versus `33 °C`; eight weeks.
- B-stage finding: `support=SUPPORTED`; `polarity=mixed`; `modality=observed under specified diets and temperatures`; `directness=direct experimental comparison`.
- Frozen UNKNOWN: formal life stage is `UNKNOWN`; circulation type and detailed water quality are `UNKNOWN_NOT_IN_READ_RANGE`.
- Version/status review: VOR/DOI matched; no linked correction, retraction, or EOC located in the frozen official checks as of `2026-07-21`.
- Mandatory risk prompt: retain the exact `Carassius gibelio var. CAS Ⅴ` scope; do not generalize to all gibel carp, crucian carp, *Carassius*, or other strains; system/circulation remains UNKNOWN.

#### USER COMPLETION BLOCK

```text
original_source_opened=USER_TO_COMPLETE
title_authors_year_doi_matched=USER_TO_COMPLETE
exact_VOR_or_corrigendum_matched=USER_TO_COMPLETE
license_witness_matched=USER_TO_COMPLETE
excerpt_text_matched=USER_TO_COMPLETE
exact_locator_matched=USER_TO_COMPLETE
surrounding_context_checked=USER_TO_COMPLETE
species_or_strain_matched=USER_TO_COMPLETE
system_scope_matched=USER_TO_COMPLETE
temperature_weight_duration_matched=USER_TO_COMPLETE
correction_retraction_EOC_checked=USER_TO_COMPLETE
differences_from_C1B=USER_TO_COMPLETE
human_verification_decision=USER_TO_COMPLETE
rights_and_use_status=USER_TO_COMPLETE
evidence_role_decision=USER_TO_COMPLETE
human_scope_note=USER_TO_COMPLETE
human_verification_at=USER_TO_COMPLETE
researcher_verifier_id=USER_TO_COMPLETE
```

### 6.3 `C1B1_SLOT_04 / C1A_CAND_0004 / VOR_2024_PLUS_CORRIGENDUM_2025-09-001`

#### Frozen C1-B prefill — do not edit

- VOR title: *Effects of biological flocculation technology (BFT) on water quality dynamics and immune response of grass carp (Ctenopharyngodon idella)*
- Authors: Yuting Liu; Yan He; Xuewen Jia; Yaoran Fan; Li Yuan; Yubang Shen; Xiaoyan Xu; Jiale Li
- Year/journal: 2024; *Aquaculture and Fisheries* 9(6), 921–928
- VOR DOI: `10.1016/j.aaf.2023.04.005`
- Official VOR: <https://www.sciencedirect.com/science/article/pii/S2468550X23000692>
- DOAJ identity record: <https://doaj.org/article/5c242046c5954fe99165ef07686939d2>
- Corrigendum title: *Corrigendum regarding incorrect declaration of competing interest statements in previously published articles*
- Corrigendum DOI: `10.1016/j.aaf.2025.09.001`
- Official corrigendum: <https://www.sciencedirect.com/science/article/pii/S2468550X25001182>
- License witnesses: VOR and corrigendum `CC_BY-NC-ND_4.0`; <https://creativecommons.org/licenses/by-nc-nd/4.0/>
- VOR source canonical SHA-256: `8de13d31faccc6274848e5b2169f7af2d4fe1378c4610dd9df81524e3d0ca296`
- Corrigendum source canonical SHA-256: `20e6962f310d88c1877ec044a99b4701414a53a64fd8640b79ecbf0403ee67e4`
- VOR excerpt canonical SHA-256: `ac908d6b0dd7927c6ada05f3b4b83e18bcbe232a2e141bfaf367d65b876be03c`
- Corrigendum excerpt canonical SHA-256: `b059832c10a5908dd46f56c90c819dbeb930a0e08aed3db13f06db5d785a6981`
- B-stage VOR excerpt: “the final average length and weight of grass carp in the BFT system were significantly higher than those in the RAS”
- VOR locator: `VOR HTML|Abstract|final results sentence`
- B-stage corrigendum excerpt: “Author Jiale Li is an Editorial Board Member”
- Corrigendum locator: `Corrigendum HTML|item 51|Declaration of competing interest|sentence 1`
- Frozen scope: primary grass-carp experiment comparing BFT and RAS; only microbial/immune outcomes and final mean length/weight visible in the frozen read range.
- B-stage finding: `support=PARTIAL`; `polarity=mixed/comparative`; `modality=observed in the reported comparison`; direct for reported BFT/RAS outcomes and absent for the proposed residual-feed/turbidity mechanism.
- Frozen UNKNOWN: exact starting weight, formal life stage, temperature, duration, and detailed water-quality values are `UNKNOWN_NOT_IN_READ_RANGE`.
- Version/status review: item 51 matched the original title/DOI and changed the competing-interest declaration only; no result/method/data/figure/table/conclusion correction was found in the item; no other linked correction, retraction, or EOC located in the frozen official checks as of `2026-07-21`.
- Mandatory risk prompt: `PARTIAL`; do not use this record to support residual-feed accumulation, turbidity, or filtration mechanism; the corrigendum is the same source/version chain and is not independent corroboration.

#### USER COMPLETION BLOCK

For this identity, the user must compare both the exact VOR and formal corrigendum before completing the single identity-level block.

```text
original_source_opened=USER_TO_COMPLETE
title_authors_year_doi_matched=USER_TO_COMPLETE
exact_VOR_or_corrigendum_matched=USER_TO_COMPLETE
license_witness_matched=USER_TO_COMPLETE
excerpt_text_matched=USER_TO_COMPLETE
exact_locator_matched=USER_TO_COMPLETE
surrounding_context_checked=USER_TO_COMPLETE
species_or_strain_matched=USER_TO_COMPLETE
system_scope_matched=USER_TO_COMPLETE
temperature_weight_duration_matched=USER_TO_COMPLETE
correction_retraction_EOC_checked=USER_TO_COMPLETE
differences_from_C1B=USER_TO_COMPLETE
human_verification_decision=USER_TO_COMPLETE
rights_and_use_status=USER_TO_COMPLETE
evidence_role_decision=USER_TO_COMPLETE
human_scope_note=USER_TO_COMPLETE
human_verification_at=USER_TO_COMPLETE
researcher_verifier_id=USER_TO_COMPLETE
```

### 6.4 `C1B1_SLOT_06 / C1A_CAND_0006 / VOR_2022`

#### Frozen C1-B prefill — do not edit

- Title: *Effects of low-light stress on aquacultural water quality and disease resistance in Nile tilapia*
- Authors: Bingliang Qu; Hui Zhao; Ying Chen; Xiangyong Yu
- Year/journal: 2022; *PLOS ONE* 17(5), e0268114
- DOI: `10.1371/journal.pone.0268114`
- Official VOR: <https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0268114>
- License witness: `CC_BY_4.0`; <https://creativecommons.org/licenses/by/4.0/>
- Source canonical SHA-256: `0537b023cffb1e66b5ac830d96eb936900dff9486c55c550751230fbb1b672f2`
- Excerpt canonical SHA-256: `b9833a00792b8e7c9997e9aac9d62bdba9d306afcc10dc5d1f562aae7328a9e3`
- B-stage minimum excerpt: “The experiment was sustained for 15 days”
- Exact locator: `VOR HTML|Methods 2.2 Experimental design|paragraph 1`
- Frozen scope: Nile tilapia; mean body weight `200 ± 10 g`; nine `8-m³` seawater experimental tanks; 50 fish/tank; three replicates per light group; `0`, `100`, and `500 lx`; `12 h:12 h` photoperiod; `28 ± 0.3 °C`; 15 days; one-third water exchange every three days.
- B-stage finding after correction-v2 precedence: `support=SUPPORTED`; `polarity=mixed_compound`; modality is direct experimental observation within the specified light-treatment comparison with directional components kept separate.
- Directional boundaries: under low light, pH/DO lower; ammonia lower as a directional observation, not automatic management benefit; nitrite/total phosphorus/bacterial abundance higher; survival lower at `0 lx`; immune-related gene expression higher/transient activation.
- Frozen UNKNOWN: formal life-stage label is `UNKNOWN`.
- Version/status review: PLOS VOR/DOI matched; no linked correction, retraction, or EOC located in the frozen official checks as of `2026-07-21`.
- Mandatory risk prompt: experimental seawater tanks with periodic water exchange, not pond or RAS; no feeding-behavior support; immune-gene expression is biomarker/transient activation only, not completed pathogen-challenge validation or demonstrated disease-resistance benefit.

#### USER COMPLETION BLOCK

```text
original_source_opened=USER_TO_COMPLETE
title_authors_year_doi_matched=USER_TO_COMPLETE
exact_VOR_or_corrigendum_matched=USER_TO_COMPLETE
license_witness_matched=USER_TO_COMPLETE
excerpt_text_matched=USER_TO_COMPLETE
exact_locator_matched=USER_TO_COMPLETE
surrounding_context_checked=USER_TO_COMPLETE
species_or_strain_matched=USER_TO_COMPLETE
system_scope_matched=USER_TO_COMPLETE
temperature_weight_duration_matched=USER_TO_COMPLETE
correction_retraction_EOC_checked=USER_TO_COMPLETE
differences_from_C1B=USER_TO_COMPLETE
human_verification_decision=USER_TO_COMPLETE
rights_and_use_status=USER_TO_COMPLETE
evidence_role_decision=USER_TO_COMPLETE
human_scope_note=USER_TO_COMPLETE
human_verification_at=USER_TO_COMPLETE
researcher_verifier_id=USER_TO_COMPLETE
```

### 6.5 `C1B1_SLOT_10 / C1A_CAND_0009 / VOR_2021`

#### Frozen C1-B prefill — do not edit

- Title: *Growth parameters in northern largemouth bass Micropterus salmoides salmoides raised near their upper thermal tolerance for 28 days*
- Authors: Leticia E. Fantini; Matthew A. Smith; Michele Jones; Luke A. Roy; Rebecca Lochmann; Anita M. Kelly
- Year/journal: 2021; *Aquaculture Reports* 21, article 100845
- DOI: `10.1016/j.aqrep.2021.100845`
- Official VOR: <https://www.sciencedirect.com/science/article/pii/S2352513421002611>
- DOAJ identity record: <https://doaj.org/article/c59403f370b04b9b9021a9746349a4bf>
- License witness: `CC_BY-NC-ND_4.0`; <https://creativecommons.org/licenses/by-nc-nd/4.0/>
- Source canonical SHA-256: `f52ecae54400b36d028648212c06014b8816024ed04cc617e3ddae4efb4cfae7`
- Excerpt canonical SHA-256: `d1125897a7d24260675b6cc86bf0b4204c5927885c8b22d94ab0dbad71e9b545`
- B-stage minimum excerpt: “The percent body weight consumed by all treatment groups was less than 0.21% day−1”
- Exact locator: `VOR HTML|Abstract|results paragraph`
- Frozen scope: northern largemouth bass subspecies `Micropterus salmoides salmoides`; weight groups `80 g`, `105 g`, and `137 g`; ten fish/tank; triplicate treatments; `180-L` tanks in a recirculating system; `35 °C`; 28 days.
- B-stage finding: `support=SUPPORTED`; `polarity=negative`; `modality=bounded experimental observation`; `directness=direct`.
- Frozen UNKNOWN: other detailed water-quality values are `UNKNOWN_NOT_IN_READ_RANGE`.
- Version/status review: VOR/DOI matched; no linked correction, retraction, or EOC located in the frozen official checks as of `2026-07-21`.
- Mandatory risk prompt: exact northern subspecies, three weight groups, `35 °C`, `180-L` recirculating tanks, and 28 days only; do not create a universal thermal/feed threshold, generalize to other subspecies/life stages, or form an action recommendation.

#### USER COMPLETION BLOCK

```text
original_source_opened=USER_TO_COMPLETE
title_authors_year_doi_matched=USER_TO_COMPLETE
exact_VOR_or_corrigendum_matched=USER_TO_COMPLETE
license_witness_matched=USER_TO_COMPLETE
excerpt_text_matched=USER_TO_COMPLETE
exact_locator_matched=USER_TO_COMPLETE
surrounding_context_checked=USER_TO_COMPLETE
species_or_strain_matched=USER_TO_COMPLETE
system_scope_matched=USER_TO_COMPLETE
temperature_weight_duration_matched=USER_TO_COMPLETE
correction_retraction_EOC_checked=USER_TO_COMPLETE
differences_from_C1B=USER_TO_COMPLETE
human_verification_decision=USER_TO_COMPLETE
rights_and_use_status=USER_TO_COMPLETE
evidence_role_decision=USER_TO_COMPLETE
human_scope_note=USER_TO_COMPLETE
human_verification_at=USER_TO_COMPLETE
researcher_verifier_id=USER_TO_COMPLETE
```

## 7. Evidence-role enum and frozen rules

The C0 protocol freezes these evidence-role values:

```text
final_core_eligible
background_only
partial_conflict_stress_only
prohibited
```

The user must make one explicit decision per source. Rules:

- `admission_status` and `evidence_role` are orthogonal.
- `SUPPORTED`, a source tier, an open license, or a future `admitted` status does not automatically imply `final_core_eligible`.
- `PARTIAL` cannot be rewritten as complete support.
- Field-level `UNKNOWN` values remain unknown and cannot be filled by inference.
- An evidence-role decision does not itself admit or seal a source and does not establish scientific truth, U12 closure, registry eligibility, or KB eligibility.
- This worksheet does not recommend or preselect any evidence role.

## 8. Rights enum and use boundaries

The C0 protocol freezes these rights/use values:

```text
permitted_for_internal_research
citation_only
restricted
UNKNOWN
rejected
```

The C1-B license witnesses are prefilled solely to guide the user's own comparison. The user must confirm the exact source/version and actual license witness before choosing an enum. Web accessibility alone is not permission. `UNKNOWN` is fail-closed and cannot support admission or sealing.

For any user selection of `permitted_for_internal_research`, use remains bounded to the current project's internal, noncommercial research; attribution, the original license, minimum-excerpt retention, no expanded redistribution, and all scope restrictions continue to apply. For CC BY-NC-ND 4.0 witnesses, the retained quotation must remain minimal, unaltered, attributed, noncommercial, and non-derivative. This worksheet does not provide legal advice or expand a license.

## 9. Incomplete-field reconciliation

There are five worksheets and 18 human-only fields per worksheet.

```text
N_sources_in_worksheet=5
N_human_fields_per_source=18
N_human_fields_total=90
N_USER_TO_COMPLETE_fields=90

N_human_verification_complete=0
N_human_evidence_role_decided=0
N_human_rights_confirmed=0
N_pending_user_completion=5

5 sources
= 0 human-verification-complete
+ 5 pending-user-completion
```

No partially completed source is hidden or counted as complete. The counts describe this newly created blank worksheet only and do not reinterpret C1-B verification as human verification.

## 10. Prohibited automatic inference

Codex has not and must not:

- claim that the user opened, read, matched, or checked any source;
- populate a human verifier ID or verification timestamp;
- infer rights permission from accessibility or a license label without the user's check;
- derive an evidence role from `SUPPORTED`, `PARTIAL`, tier, rights, admission intent, or source class;
- promote any source to `final_core_eligible`;
- treat the hash-valid invalid admission artifact as authoritative state;
- infer UNKNOWN species/system/life-stage/water-quality/version fields;
- create an admission, withdrawal, seal, excerpt-seal, snapshot, registry, KB, triple, path, question, threshold, production instruction, or automatic-control decision.

## 11. File-change list

- CREATED: `results_v3/min_exec_v1/min_exec_v1_stage_C1_C_human_source_verification_and_evidence_role_decision_worksheet_v1.md`
- MODIFIED: none
- DELETED: none
- New admission/withdrawal/seal/excerpt-seal/snapshot/registry/KB/data files: none

No existing manifest, protocol, registry, triple, path, question, KB, code, or historical result was modified. No source search or source/PDF/HTML/attachment/supplement access occurred. No API, model, runner, validator, experiment, or manual scoring was run.

## 12. File self-identity

Embedding the final raw SHA-256 in the same immutable bytes is circular. The final raw SHA-256 is reported out of band after final write.

Normalized-self reproduction rule: replace the 64 hexadecimal characters immediately following `normalized_self_sha256=` with 64 ASCII `0` characters, preserve all other final UTF-8 bytes exactly, then compute SHA-256.

`normalized_self_sha256=295ce5ae06364755912120173f4256a1dc44fefa5c7648fb2b969df132b379a5`

`actual_final_raw_sha256=reported_out_of_band_after_final_write`

## 13. Readiness

`ready_for_user_manual_completion_of_human_source_verification_and_evidence_role_decision_worksheet_only`
