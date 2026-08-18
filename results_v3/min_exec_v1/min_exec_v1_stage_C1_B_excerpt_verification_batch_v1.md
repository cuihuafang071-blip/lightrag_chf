# LightRAG Stage C1-B excerpt verification batch v1

## 1. Stage, authorization, and hard stop

| Field | Frozen value |
|---|---|
| stage | `LightRAG_stage_C1_B_excerpt_verification_batch_v1_only` |
| authorization | User explicitly authorized only Stage C1-B verification. |
| authorization_date | `2026-07-21` |
| authorization_timezone | `Asia/Shanghai` |
| authorization_time | `UNKNOWN_NOT_RECORDED` |
| authorized_population | The five A-stage frozen identities listed in Section 3 only. |
| hard_stop | Verification only; no admission, sealing, final-core, KB eligibility, registry update, or C1-C execution. |

No hour, minute, or second is invented. This file is a B-stage verification manifest, not a source-admission record.

## 2. Frozen input and hash gate

The unique output path did not exist before first write. All required inputs existed and matched before any B-stage content access. No failed-stop condition occurred at the entry gate.

| Frozen input | Exact path | Required and observed raw SHA-256 | Gate |
|---|---|---|---|
| Stage C1-A manifest | `results_v3/min_exec_v1/min_exec_v1_stage_C1_A_candidate_discovery_and_registration_batch_v1.md` | `c2cb41dc2d1eff0181dd7d00f6cb5a3900eeafd1369cbf689eee8773323e0378` | MATCH |
| Stage C1-A manifest normalized self | same; Section 13 rule | `eb4122042cd52c0a243a4136ed3507b5dc2e395f8645e94ce03c6d7ea8e58f91` | MATCH |
| Stage C1 correction v2 | `results_v3/min_exec_v1/min_exec_v1_stage_C1_first_bounded_source_admission_batch_plan_correction_v2.md` | `cbabcb734ce3c742ec27a6f2d2c9026584f8dff0aaf8225afa1489fd008bde85` | MATCH |
| Stage C1 plan v1 | `results_v3/min_exec_v1/min_exec_v1_stage_C1_first_bounded_source_admission_batch_plan_v1.md` | `b0576444c1b31f53737ecd2d2a176faea32607d1dc5a91c1e4fac10c8cc4692a` | MATCH |
| Stage C0 decision-freeze | `results_v3/min_exec_v1/min_exec_v1_stage_C0_user_decisions_and_decision_freeze_record_v1.md` | `b3b3bf1dbcd894e47cb085e4a48c2ec1e6c881447ff1c73271bd846053645cf7` | MATCH |
| Stage C0 protocol correction v3 | `results_v3/min_exec_v1/min_exec_v1_stage_C0_source_admission_scope_vocabulary_quota_and_provenance_protocol_design_correction_v3.md` | `fca3a1c28256a09a58eac111ea43ddc9eac2b28f82c4274c4640dcd403bbf9c7` | MATCH |
| Stage C0 protocol correction v2 | `results_v3/min_exec_v1/min_exec_v1_stage_C0_source_admission_scope_vocabulary_quota_and_provenance_protocol_design_correction_v2.md` | `40c6bd13ecbac34fae6b0d9771e81144cde54c13da35113dbed8fc65a47487ce` | MATCH |
| Stage C0 protocol v1 | `results_v3/min_exec_v1/min_exec_v1_stage_C0_source_admission_scope_vocabulary_quota_and_provenance_protocol_design_v1.md` | `f544381cb765d50b49733583f898a867d5aac73999a56496f9654324aa94a1f6` | MATCH |
| Stage B protocol correction v3 | `results_v3/min_exec_v1/min_exec_v1_stage_B_dataset_knowledge_base_audit_and_extension_design_correction_v3.md` | `9a61b8d226e6cc7bad5a2844c6236fdab4d1ff8ae6c366ecbd81802b6ee6c103` | MATCH |
| Stage B protocol correction v2 | `results_v3/min_exec_v1/min_exec_v1_stage_B_dataset_knowledge_base_audit_and_extension_design_correction_v2.md` | `869233a89c4655b5d7b3179de0db05b85d4527231f9716f93e606039e89a5c89` | MATCH |
| Stage B protocol v1 | `results_v3/min_exec_v1/min_exec_v1_stage_B_dataset_knowledge_base_audit_and_extension_design_v1.md` | `58d019e6ec097bed7a640b25b056103aa20247e9b24c7206400e8ce3fe18183b` | MATCH |
| Stage A decision | `results_v3/min_exec_v1/min_exec_v1_project_rebaseline_stage_A_infrastructure_blocked_branch_decision_v1.md` | `8a19682453096c2eb4519fa87221c1a78d0cb73d960d15c685b5dec29ae58bb1` | MATCH |
| Rebaseline report | `results_v3/min_exec_v1/min_exec_v1_project_rebaseline_state_inventory_and_master_experimental_roadmap_v1.md` | `bd5114bb450956b9a5e33b3ba6a5a25da8faa2b69a7738b6b2ada0f9c2727446` | MATCH |
| Source registry | `references_v3/source_registry.tsv` | `eed52fd2cd7b67b58cd0bfd961601e7500a9f777b1e8888560fcc3d79ca98fea` | MATCH; READ-ONLY |
| Triples v3 | `aquaculture_triples_v3.tsv` | `17ec4c418d6be4b2454d378dbd6f8beb9882a366def88fbe8c4bc611517b7644` | MATCH; READ-ONLY |
| Reasoning paths v3 | `aquaculture_reasoning_paths_v3.md` | `718934c94db880f80bae9b70543fa249d4a7ebd0d9808a6190ea2e6094700a69` | MATCH; READ-ONLY |
| Frozen30 | `results_v3/final_min030_stage_result/aquaculture_questions_v3_full_frozen_manifest_runner_compatible.tsv` | `6ccd9701c98a2e4ce49b20b477affabf0f97ceb9d53811a9889bab6a70f3f565` | MATCH; READ-ONLY |
| Hold7 | `results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv` | `0bf7c8358238d4395c1ff257c9b80a9d39a8e50d0be8e51fd374fb92351811bf` | MATCH; READ-ONLY |

Additional normalized-self checks passed for Stage C1 correction v2 (`a16c891debbca6d1240acd87d50eb133f8ded87d88c38730ce4f7b93432aece9`), C1 plan v1 (`fd04d7579c9dc25f54193c3b7577925d9d442fe6f934adf4dee45c778d0ec33d`), C0 decision-freeze (`79b6d71d24cd5f950adda3029554359e0ae6dffd9bc84b03406af318022c8b09`), C0 correction v3 (`b96e9e77318244d5b3124ecdd7f9c9c125dda96bb9e2eb6b4681d0d377aa3c4d`), C0 correction v2 (`8042feae1e2b1e458d78cddc30cd09fca73a35bf4a4550346460e1006ae0e64f`), and C0 protocol v1 (`cc128b784ef9cae6ac502d95e4ac23096a423aa0e379e314996c740527562abf`).

The upstream C1 plan defines the B step and contains no conflicting frozen output name. The user-specified formal name is therefore used without invention.

## 3. Exact five-identity binding

All five tuples matched the A manifest simultaneously on slot, candidate ID, frozen version, candidate raw SHA-256, bibliographic SHA-256, and A-stage eligibility. No source was replaced; no rejected or unfilled object was processed; `C1B1_SLOT_08` remains unfilled and untouched.

| Slot | Candidate | Frozen version | Candidate raw SHA-256 | Bibliographic SHA-256 | A state | B binding |
|---|---|---|---|---|---|---|
| `C1B1_SLOT_01` | `C1A_CAND_0001` | `VOR_2023` | `4a57d22c11c8308b3f094c4ad4a2babd1f40e270b12a232e1c32db7af6117466` | `d5d5307f6438c87e600b711b4bc269657d6148e78a8135a779eb7bf34981885b` | `A_REGISTERED_ELIGIBLE_FOR_B` | EXACT_MATCH |
| `C1B1_SLOT_03` | `C1A_CAND_0003` | `VOR_2026` | `fd65e960c422c5b7dd424392d0261367211a75f7dd8aef943ff23d993560c984` | `91e520184edbc05711355f9d8ec08467d028acf07049344d90a2e2a34edfb3c9` | `A_REGISTERED_ELIGIBLE_FOR_B` | EXACT_MATCH |
| `C1B1_SLOT_04` | `C1A_CAND_0004` | `VOR_2024_PLUS_CORRIGENDUM_2025-09-001` | `665605cb82f28eb8844d5ec74eb8470d85d79de6f2626cb4c14339ca90c465e3` | `fd38e699954c1fdb572b820a5a08e27be160840e6c6bf582cff749b56dddf3a2` | `A_REGISTERED_ELIGIBLE_FOR_B` | EXACT_MATCH |
| `C1B1_SLOT_06` | `C1A_CAND_0006` | `VOR_2022` | `c730d1376acaaa6356536402beeb18a29e47d3db4784a1e4a5710c3dd1e09bdb` | `83ebaa33966a19c646bc030b293142ae5eb43a58ac24f2b6bd90bb7a2947ea0a` | `A_REGISTERED_ELIGIBLE_FOR_B` | EXACT_MATCH |
| `C1B1_SLOT_10` | `C1A_CAND_0009` | `VOR_2021` | `8bd2d23c17e9becaa676ba6ca1fb5aaa95d9079975ead39abda67aebbc5f5eb2` | `777d5186056d46751e2e2137af58a7ec46dc3726e5ea1877fca7082ad12265e0` | `A_REGISTERED_ELIGIBLE_FOR_B` | EXACT_MATCH |

## 4. Content-access and rights log

Access was limited to exact-identity publisher VOR pages, exact publisher correction/version pages, DOAJ, the DTU institutional bibliographic/VOR record, and Creative Commons license pages. No paywall was bypassed. No full text, PDF, attachment, supplement, cache, or downloaded page was saved in the project. A publisher browser request for `C1A_CAND_0003` returned a security interstitial; it was not bypassed. The accessible exact publisher metadata/abstract and official license target were used, and unobserved system/water-quality fields remain `UNKNOWN`.

| Access ID | Candidate/source | Carrier actually read | Targeted range | Exact rights evidence | Minimal-retention result | Access date |
|---|---|---|---|---|---|---|
| `ACC_01` | `C1A_CAND_0001` VOR | ScienceDirect VOR HTML; DTU institutional VOR record | metadata, abstract, Methods §§2.1–2.3, Results §§3.1 and 3.3, Table 1, Fig. 3 context | Publisher license link and DTU record: CC BY 4.0, <https://creativecommons.org/licenses/by/4.0/> | one short attributed quote retained in this manifest | 2026-07-21 |
| `ACC_03` | `C1A_CAND_0003` VOR | ScienceDirect exact VOR HTML record | title/authors, highlights, abstract, data-availability/license metadata; no PDF | Publisher license link: CC BY-NC-ND 4.0, <https://creativecommons.org/licenses/by-nc-nd/4.0/> | one short unaltered attributed quote retained; no derivative excerpt | 2026-07-21 |
| `ACC_04A` | `C1A_CAND_0004` VOR | ScienceDirect VOR HTML; DOAJ exact article record | metadata, abstract, keywords | Publisher license link: CC BY-NC-ND 4.0 | one short unaltered attributed quote retained | 2026-07-21 |
| `ACC_04C` | `C1A_CAND_0004` corrigendum | ScienceDirect formal corrigendum HTML | exact item 51, including original DOI and replacement declaration | Publisher license link: CC BY-NC-ND 4.0 | one short unaltered attributed quote retained | 2026-07-21 |
| `ACC_06` | `C1A_CAND_0006` VOR | PLOS ONE VOR HTML | metadata/license, Methods §§2.1–2.3, Results §§3.1 and 3.3, Table 2, targeted discussion/conclusion | Article copyright statement and CC BY 4.0 link | one short attributed quote retained | 2026-07-21 |
| `ACC_09` | `C1A_CAND_0009` VOR | ScienceDirect VOR HTML; DOAJ exact article record | metadata, highlights, abstract | Publisher license link: CC BY-NC-ND 4.0 | one short unaltered attributed quote retained | 2026-07-21 |

Rights policy applied: accessibility is not permission. CC BY material is quoted minimally with attribution; CC BY-NC-ND material is kept as an unaltered, attributed, noncommercial verification quotation. Chinese explanations are separate paraphrases and are not represented as translated source excerpts. No full-text retention is claimed.

## 5. Verification records

### 5.1 `C1B1_SLOT_01 / C1A_CAND_0001`

**Exact identity and version.** Title: “Individual and combined effects of hypoxia and hypercapnia on feeding and feed utilization in Nile tilapia (Oreochromis niloticus)”. Authors: Muumin Iddi Hamad; Heiromin Amon Lamtane; Renalda Nanziga Munubi; Peter Vilhelm Skov. Journal: *Aquaculture* 567 (2023), article 739239. DOI: `10.1016/j.aquaculture.2023.739239`. Exact VOR locator: <https://www.sciencedirect.com/science/article/pii/S0044848623000121>. DTU version record: <https://orbit.dtu.dk/en/publications/individual-and-combined-effects-of-hypoxia-and-hypercapnia-on-fee/>. Version verified as `VOR_2023`. No linked correction, retraction, or expression of concern was located on the exact publisher record or exact-DOI publisher search as of the access date.

**Experimental scope.** Primary experimental source. All-male *Oreochromis niloticus*, mean body weight `114.5 ± 26.9 g`, `n=160`; formal life-stage label in the read range is `UNKNOWN`. Sixteen `120-L` cylindrical-conical/Guelph digestibility tanks, four treatments, four replicate tanks per treatment, ten fish per tank, flow `40 L h−1`; `26 ± 1 °C`; five-week/35-day growth trial. Treatments: control `>90%` oxygen saturation and CO2 `<3 mg L−1`; nocturnal hypoxia approximately `4%` oxygen saturation; nocturnal hypercapnia approximately `30 mg CO2 L−1`; and combined exposure. The earthen-pond sentence in the abstract is background only and is not pond-trial evidence.

**Claim verified.** Under this digestibility-tank protocol, combined nocturnal hypoxia and hypercapnia produced persistent appetite suppression during the observation day; single stressors recovered by midday. Polarity=`negative`; modality=`observed under the specified experiment`; directness=`direct experimental measurement`; support=`SUPPORTED`.

**Minimum original excerpt (English; source text only).** “never fully recovered their appetite”

**中文释义（非原文、非密封摘录）.** 在该特定消化率水槽、鱼体重、温度与昼夜处理条件下，联合夜间低氧和高碳酸血症组在观测日内的食欲没有完全恢复；这不能外推为土池试验证据。

**Exact locator.** VOR HTML, Results §3.3 “Appetite assessment”, first paragraph, linked to Fig. 3. Related bounded numerical context: feed intake as percent body mass was control `2.00`, hypoxia `1.98`, hypercapnia `1.61`, combined `1.12`; survival was `100%` in all groups. These values describe the experiment and do not establish a universal management threshold.

**Independence and limitation.** This is one separate primary experiment. Independence is described only; U12 closure is not decided. Formal life stage beyond the reported size is `UNKNOWN`; no pond-system evidence is assigned. `verification_minutes=8`; `single_review_disclosed=true`; `independent_reviewer_id=none`; `final_eligible=false; not admitted; not sealed; not KB-eligible`.

### 5.2 `C1B1_SLOT_03 / C1A_CAND_0003`

**Exact identity and version.** Title: “Influences of fishmeal substitution with protein blends on growth performance, protein digestibility, intestinal health, and gut microbiota of gibel carp (Carassius gibelio var. CAS Ⅴ) under thermal stress”. Authors: Yongning Yu; Zhuocheng Lou; Dong Han; Xiaoming Zhu; Haokun Liu; Zhimin Zhang; Yunxia Yang; Shouqi Xie; Junyan Jin. Journal: *Aquaculture Reports* 47 (2026), article 103426. DOI: `10.1016/j.aqrep.2026.103426`. Exact VOR locator: <https://www.sciencedirect.com/science/article/pii/S2352513426000669>. Version verified as `VOR_2026`. No linked correction, retraction, or expression of concern was located on the exact publisher record or exact-DOI publisher search as of the access date.

**Experimental scope.** Primary experimental source. Species/strain is exactly `Carassius gibelio var. CAS Ⅴ` (the Roman numeral form displayed by the VOR); it is not generalized to all gibel carp, crucian carp, *Carassius*, or other strains. Starting weight `3.45 ± 0.03 g`; the formal life-stage label is `UNKNOWN`. Twenty-four tanks, 30 fish per tank, four diets at each temperature, three tank replicates, eight-week feeding trial, `27 °C` versus `33 °C`. Circulation type and detailed water quality were not stated in the actually read range and remain `UNKNOWN_NOT_IN_READ_RANGE`; no pond or RAS label is inferred.

**Claim verified.** For the exact CAS Ⅴ strain under the tested diet matrix, `33 °C` increased feed intake and final body weight while reducing feed efficiency and apparent digestibility of crude protein/total essential amino acids; an optimized protein blend mitigated some adverse intestinal responses. Polarity=`mixed`; modality=`observed under specified diets and temperatures`; directness=`direct experimental comparison`; support=`SUPPORTED`.

**Minimum original excerpt (English; source text only).** “High temperature (33 °C) enhanced feed intake and final body weight, but reduced feed efficiency”

**中文释义（非原文、非密封摘录）.** 对 CAS Ⅴ 品系和该饲料配方矩阵而言，33°C 与摄食量和终末体重增加、饲料效率下降相关；结论严格限于该品系和实验条件。

**Exact locator.** VOR HTML, Abstract, results paragraph. Values and constraints: `27 °C` and `33 °C`; four dietary treatments; eight weeks; 30 fish per tank; three replicate tanks per diet-temperature combination. System circulation and detailed water-quality values are `UNKNOWN` rather than inferred.

**Independence and limitation.** This is one separate primary experiment. Independence is described only; U12 closure is not decided. The narrow strain identity is immutable. `verification_minutes=7`; `single_review_disclosed=true`; `independent_reviewer_id=none`; `final_eligible=false; not admitted; not sealed; not KB-eligible`.

### 5.3 `C1B1_SLOT_04 / C1A_CAND_0004`

**Exact identity and version.** Title: “Effects of biological flocculation technology (BFT) on water quality dynamics and immune response of grass carp (Ctenopharyngodon idella)”. Authors: Yuting Liu; Yan He; Xuewen Jia; Yaoran Fan; Li Yuan; Yubang Shen; Xiaoyan Xu; Jiale Li. Journal: *Aquaculture and Fisheries* 9(6) (2024), 921–928. DOI: `10.1016/j.aaf.2023.04.005`. VOR locator: <https://www.sciencedirect.com/science/article/pii/S2468550X23000692>; DOAJ identity record: <https://doaj.org/article/5c242046c5954fe99165ef07686939d2>. Frozen version chain verified as `VOR_2024_PLUS_CORRIGENDUM_2025-09-001`.

**Corrigendum verification.** Formal corrigendum title: “Corrigendum regarding incorrect declaration of competing interest statements in previously published articles”. Journal: *Aquaculture and Fisheries* 10(6) (2025), 1107–1113. DOI: `10.1016/j.aaf.2025.09.001`; exact locator: <https://www.sciencedirect.com/science/article/pii/S2468550X25001182>. Exact item 51 identifies the original title and DOI, then supplies a corrected declaration explaining that Jiale Li is an Editorial Board Member and was not involved in editorial review or the publication decision, with the remaining authors declaring no known competing interests. The item contains no method, data, result, figure, table, or conclusion correction. Therefore the verified change for this linked article is competing-interest disclosure only; this conclusion comes from reading the item, not from inferring from the corrigendum title. No other linked correction, retraction, or expression of concern was located in the exact publisher records/searches as of the access date.

**Experimental scope.** Primary experimental source comparing BFT and RAS for *Ctenopharyngodon idella*. The read range reports differences in microbial community, gut microbiota, predicted pathogenicity, immune-gene expression, and final mean length/weight. Exact starting weight, formal life stage, temperature, trial duration, and detailed water-quality values were not present in the actually read range and remain `UNKNOWN_NOT_IN_READ_RANGE`.

**Claim verified.** The VOR supports a bounded BFT-versus-RAS comparison for microbial/immune outcomes and final mean length/weight. It does not, in the read range, directly verify the A-stage proposed residual-feed accumulation, turbidity, or filtration-mechanism claim. Polarity=`mixed/comparative`; modality=`observed in the reported comparison`; directness=`direct for reported BFT/RAS outcomes, absent for proposed residual-feed/turbidity mechanism`; support=`PARTIAL`.

**Minimum original excerpt A (English; VOR source text only).** “the final average length and weight of grass carp in the BFT system were significantly higher than those in the RAS”

**Minimum original excerpt B (English; corrigendum source text only).** “Author Jiale Li is an Editorial Board Member”

**中文释义（非原文、非密封摘录）.** 该读取范围直接支持 BFT 与 RAS 在报告的微生物、免疫表达及终末平均体长/体重上的比较，但没有直接给出残饵、浊度或过滤机制证据。勘误的实质是更正利益冲突声明，而非研究结果。

**Exact locators.** Excerpt A: VOR HTML, Abstract, final results sentence. Excerpt B: formal corrigendum HTML, item 51, “Declaration of competing interest”, first sentence. The correction is a same-source version relation, not independent corroboration.

**Independence and limitation.** This is one separate primary experiment; the corrigendum belongs to its version chain. Independence is described only; U12 closure is not decided. Unknown experimental fields are not completed from title or common knowledge. `verification_minutes=9`; `single_review_disclosed=true`; `independent_reviewer_id=none`; `final_eligible=false; not admitted; not sealed; not KB-eligible`.

### 5.4 `C1B1_SLOT_06 / C1A_CAND_0006`

**Exact identity and version.** Title: “Effects of low-light stress on aquacultural water quality and disease resistance in Nile tilapia”. Authors: Bingliang Qu; Hui Zhao; Ying Chen; Xiangyong Yu. Journal: *PLOS ONE* 17(5) (2022), e0268114. DOI: `10.1371/journal.pone.0268114`. Exact VOR locator: <https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0268114>. Version verified as `VOR_2022`. No linked correction, retraction, or expression of concern was located on the exact PLOS record or exact-DOI PLOS search as of the access date.

**Experimental scope.** Primary experimental source. Nile tilapia, mean weight `200 ± 10 g`; formal life-stage label `UNKNOWN`. Nine `8-m³` seawater tanks, 50 fish per tank, three light groups with three replicate tanks; one-week acclimation; one-third water exchange every three days; room temperature `28 ± 0.3 °C`; light levels `0`, `100`, and `500 lx`; `12 h:12 h` photoperiod; 15-day experiment. The verified system is experimental seawater tanks with periodic partial water exchange—not pond and not RAS.

**Claim verified.** Under this 15-day tank experiment, low light was associated with differences in water-quality variables and survival/disease-resistance measures. Polarity=`negative for the lowest-light condition relative to higher light on bounded outcomes`; modality=`observed under specified experimental conditions`; directness=`direct experimental measurement`; support=`SUPPORTED`. Feeding behavior was not a verified measured outcome and receives no support assignment here.

**Minimum original excerpt (English; source text only).** “The experiment was sustained for 15 days”

**中文释义（非原文、非密封摘录）.** 这是 8 m³ 海水实验水槽、定期换水、15 天和给定光照强度下的结果；不能改写成池塘或循环水系统证据，也不能声称验证了摄食行为。

**Exact locator.** PLOS VOR HTML, Methods §2.2 “Experimental design”, first paragraph. Bounded numerical context from Results §3.1/Table 2 at day 15: mean dissolved oxygen `5.8`, `7.3`, and `9.1 mg L−1` for `0`, `100`, and `500 lx`; pH `7.5`, `7.7`, and `8.1`; survival for `0 lx` reported as `90.6%`. These are study observations, not universal thresholds or action advice.

**Independence and limitation.** This is one separate primary experiment. Independence is described only; U12 closure is not decided. The article’s reported seawater-tank setting is retained even though no broader farming-system inference is made. `verification_minutes=6`; `single_review_disclosed=true`; `independent_reviewer_id=none`; `final_eligible=false; not admitted; not sealed; not KB-eligible`.

### 5.5 `C1B1_SLOT_10 / C1A_CAND_0009`

**Exact identity and version.** Title: “Growth parameters in northern largemouth bass Micropterus salmoides salmoides raised near their upper thermal tolerance for 28 days”. Authors: Leticia E. Fantini; Matthew A. Smith; Michele Jones; Luke A. Roy; Rebecca Lochmann; Anita M. Kelly. Journal: *Aquaculture Reports* 21 (2021), article 100845. DOI: `10.1016/j.aqrep.2021.100845`. Exact VOR locator: <https://www.sciencedirect.com/science/article/pii/S2352513421002611>; DOAJ identity record: <https://doaj.org/article/c59403f370b04b9b9021a9746349a4bf>. Version verified as `VOR_2021`. No linked correction, retraction, or expression of concern was located on the exact publisher record or exact-DOI publisher search as of the access date.

**Experimental scope.** Primary experimental source. Exact scope: northern largemouth bass subspecies `Micropterus salmoides salmoides`; three weight groups `80 g`, `105 g`, and `137 g`; ten fish per tank; triplicate treatments; `180-L` tanks in a recirculating system; `35 °C`; 28 days. Other detailed water-quality values are `UNKNOWN_NOT_IN_READ_RANGE`. Nothing is generalized to all largemouth bass, all life stages, or other subspecies.

**Claim verified.** In the exact subspecies, size groups, recirculating-tank setup, `35 °C`, and 28-day duration, all groups consumed less than `0.21%` body weight per day and showed little biologically meaningful growth. Polarity=`negative`; modality=`bounded experimental observation`; directness=`direct`; support=`SUPPORTED`.

**Minimum original excerpt (English; source text only).** “The percent body weight consumed by all treatment groups was less than 0.21% day−1”

**中文释义（非原文、非密封摘录）.** 在北方大口黑鲈亚种、三个记录体重组、35°C、180-L 循环水水槽和 28 天条件下，各组摄食量均很低；该数值不是普适耐温阈值，也不是管理行动建议。

**Exact locator.** VOR HTML, Abstract, results paragraph; cross-checked against the DOAJ exact article abstract. Additional bounded context: reported feed conversion ratio for the `137 g` group was `4.0 ± 0.44`, compared with `5.5 ± 2.57` and `5.8 ± 2.77` for the `80 g` and `105 g` groups. No universal threshold is derived.

**Independence and limitation.** This is one separate primary experiment. Independence is described only; U12 closure is not decided. Subspecies, weight, temperature, tank size, system, and duration boundaries are mandatory. `verification_minutes=6`; `single_review_disclosed=true`; `independent_reviewer_id=none`; `final_eligible=false; not admitted; not sealed; not KB-eligible`.

## 6. Canonical excerpt, source, and hash rules

All hashes in this section are SHA-256 over the exact UTF-8 bytes inside the corresponding fenced canonical block, excluding the opening and closing fence lines and including one LF after every canonical line, including the last line. Field order is fixed as shown; keys and values are case-sensitive; no Unicode normalization, whitespace trimming, URL decoding, typography substitution, or roman-numeral substitution is applied. The quote is retained verbatim in `excerpt_text`; Chinese explanation is deliberately excluded. A hash authenticates this B record only; it does not seal or admit a source.

### Source canonical blocks

`SRC_01_CANONICAL_SHA256=04d1f3e482de3d180a9510c029b99dec3f050d357a0dd129faf3e95b6d1b6687`

```text
source_id=SRC_C1A_CAND_0001_VOR
candidate_id=C1A_CAND_0001
candidate_version=VOR_2023
doi=10.1016/j.aquaculture.2023.739239
publisher_locator=https://www.sciencedirect.com/science/article/pii/S0044848623000121
license=CC_BY_4.0
rights_locator=https://creativecommons.org/licenses/by/4.0/
access_date=2026-07-21
```

`SRC_03_CANONICAL_SHA256=db067a94576e7e3fc7e49d40d84bc6348fb299e3b416594207375caca6fbff78`

```text
source_id=SRC_C1A_CAND_0003_VOR
candidate_id=C1A_CAND_0003
candidate_version=VOR_2026
doi=10.1016/j.aqrep.2026.103426
publisher_locator=https://www.sciencedirect.com/science/article/pii/S2352513426000669
license=CC_BY-NC-ND_4.0
rights_locator=https://creativecommons.org/licenses/by-nc-nd/4.0/
access_date=2026-07-21
```

`SRC_04A_CANONICAL_SHA256=8de13d31faccc6274848e5b2169f7af2d4fe1378c4610dd9df81524e3d0ca296`

```text
source_id=SRC_C1A_CAND_0004_VOR
candidate_id=C1A_CAND_0004
candidate_version=VOR_2024
doi=10.1016/j.aaf.2023.04.005
publisher_locator=https://www.sciencedirect.com/science/article/pii/S2468550X23000692
license=CC_BY-NC-ND_4.0
rights_locator=https://creativecommons.org/licenses/by-nc-nd/4.0/
access_date=2026-07-21
```

`SRC_04C_CANONICAL_SHA256=20e6962f310d88c1877ec044a99b4701414a53a64fd8640b79ecbf0403ee67e4`

```text
source_id=SRC_C1A_CAND_0004_CORRIGENDUM
candidate_id=C1A_CAND_0004
candidate_version=CORRIGENDUM_2025-09-001
doi=10.1016/j.aaf.2025.09.001
publisher_locator=https://www.sciencedirect.com/science/article/pii/S2468550X25001182
license=CC_BY-NC-ND_4.0
rights_locator=https://creativecommons.org/licenses/by-nc-nd/4.0/
access_date=2026-07-21
```

`SRC_06_CANONICAL_SHA256=0537b023cffb1e66b5ac830d96eb936900dff9486c55c550751230fbb1b672f2`

```text
source_id=SRC_C1A_CAND_0006_VOR
candidate_id=C1A_CAND_0006
candidate_version=VOR_2022
doi=10.1371/journal.pone.0268114
publisher_locator=https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0268114
license=CC_BY_4.0
rights_locator=https://creativecommons.org/licenses/by/4.0/
access_date=2026-07-21
```

`SRC_09_CANONICAL_SHA256=f52ecae54400b36d028648212c06014b8816024ed04cc617e3ddae4efb4cfae7`

```text
source_id=SRC_C1A_CAND_0009_VOR
candidate_id=C1A_CAND_0009
candidate_version=VOR_2021
doi=10.1016/j.aqrep.2021.100845
publisher_locator=https://www.sciencedirect.com/science/article/pii/S2352513421002611
license=CC_BY-NC-ND_4.0
rights_locator=https://creativecommons.org/licenses/by-nc-nd/4.0/
access_date=2026-07-21
```

### Excerpt canonical blocks

`EX_01_CANONICAL_SHA256=0b65823556d7ad349ab35758eaa28103e117ca8bdafa6f04984552172f5f3e35`

```text
excerpt_id=EX_C1A_CAND_0001_01
source_id=SRC_C1A_CAND_0001_VOR
original_language=en
excerpt_text=never fully recovered their appetite
exact_locator=VOR HTML|Results 3.3 Appetite assessment|paragraph 1|Figure 3 context
retention_basis=CC_BY_4.0_MINIMUM_ATTRIBUTED_QUOTE
access_date=2026-07-21
```

`EX_03_CANONICAL_SHA256=97a990f42dfe6ff70449d337a7a2303e4b2521ab4131f208bef3e49e697357b3`

```text
excerpt_id=EX_C1A_CAND_0003_01
source_id=SRC_C1A_CAND_0003_VOR
original_language=en
excerpt_text=High temperature (33 °C) enhanced feed intake and final body weight, but reduced feed efficiency
exact_locator=VOR HTML|Abstract|results paragraph
retention_basis=CC_BY-NC-ND_4.0_MINIMUM_UNALTERED_ATTRIBUTED_QUOTE
access_date=2026-07-21
```

`EX_04A_CANONICAL_SHA256=ac908d6b0dd7927c6ada05f3b4b83e18bcbe232a2e141bfaf367d65b876be03c`

```text
excerpt_id=EX_C1A_CAND_0004_VOR_01
source_id=SRC_C1A_CAND_0004_VOR
original_language=en
excerpt_text=the final average length and weight of grass carp in the BFT system were significantly higher than those in the RAS
exact_locator=VOR HTML|Abstract|final results sentence
retention_basis=CC_BY-NC-ND_4.0_MINIMUM_UNALTERED_ATTRIBUTED_QUOTE
access_date=2026-07-21
```

`EX_04C_CANONICAL_SHA256=b059832c10a5908dd46f56c90c819dbeb930a0e08aed3db13f06db5d785a6981`

```text
excerpt_id=EX_C1A_CAND_0004_CORR_01
source_id=SRC_C1A_CAND_0004_CORRIGENDUM
original_language=en
excerpt_text=Author Jiale Li is an Editorial Board Member
exact_locator=Corrigendum HTML|item 51|Declaration of competing interest|sentence 1
retention_basis=CC_BY-NC-ND_4.0_MINIMUM_UNALTERED_ATTRIBUTED_QUOTE
access_date=2026-07-21
```

`EX_06_CANONICAL_SHA256=b9833a00792b8e7c9997e9aac9d62bdba9d306afcc10dc5d1f562aae7328a9e3`

```text
excerpt_id=EX_C1A_CAND_0006_01
source_id=SRC_C1A_CAND_0006_VOR
original_language=en
excerpt_text=The experiment was sustained for 15 days
exact_locator=VOR HTML|Methods 2.2 Experimental design|paragraph 1
retention_basis=CC_BY_4.0_MINIMUM_ATTRIBUTED_QUOTE
access_date=2026-07-21
```

`EX_09_CANONICAL_SHA256=d1125897a7d24260675b6cc86bf0b4204c5927885c8b22d94ab0dbad71e9b545`

```text
excerpt_id=EX_C1A_CAND_0009_01
source_id=SRC_C1A_CAND_0009_VOR
original_language=en
excerpt_text=The percent body weight consumed by all treatment groups was less than 0.21% day−1
exact_locator=VOR HTML|Abstract|results paragraph
retention_basis=CC_BY-NC-ND_4.0_MINIMUM_UNALTERED_ATTRIBUTED_QUOTE
access_date=2026-07-21
```

## 7. Version, corrigendum, retraction, and EOC review

| Candidate | Frozen VOR/version result | Linked correction result | Retraction/EOC result | Fail-closed boundary |
|---|---|---|---|---|
| `C1A_CAND_0001` | VOR identity and DOI matched | none linked in exact official checks | none linked in exact official checks | no claim beyond the checked VOR |
| `C1A_CAND_0003` | VOR identity and DOI matched | none linked in exact official checks | none linked in exact official checks | unavailable system details remain UNKNOWN |
| `C1A_CAND_0004` | VOR identity and DOI matched | formal corrigendum DOI matched; exact item 51 changes competing-interest disclosure only | none linked in exact official checks | correction is part of version chain, not independent evidence |
| `C1A_CAND_0006` | PLOS VOR identity and DOI matched | none linked in exact official checks | none linked in exact official checks | no pond/RAS inference |
| `C1A_CAND_0009` | VOR identity and DOI matched | none linked in exact official checks | none linked in exact official checks | no universal thermal threshold or advice |

“None linked” means none was found on the exact official records and exact-DOI official searches performed on `2026-07-21`; it is not an assertion that no future or unindexed notice can exist.

## 8. Scope, claim-support status, and limitations

| Candidate | Primary/secondary | Main support status | Frozen scope boundary | Main limitation |
|---|---|---|---|---|
| `C1A_CAND_0001` | PRIMARY | `SUPPORTED` | Nile tilapia; reported size; 120-L digestibility tanks; 26°C; specified nocturnal gases; 35 days | earthen-pond background is not experimental pond evidence |
| `C1A_CAND_0003` | PRIMARY | `SUPPORTED` | exactly *Carassius gibelio* var. CAS Ⅴ; 3.45 g; 27/33°C; tested diets; eight weeks | system circulation and detailed water quality UNKNOWN |
| `C1A_CAND_0004` | PRIMARY | `PARTIAL` | grass carp; BFT versus RAS; only outcomes visible in read range | no direct residual-feed/turbidity/filter-mechanism support in read range |
| `C1A_CAND_0006` | PRIMARY | `SUPPORTED` | Nile tilapia; 200 g; 8-m³ seawater tanks; 0/100/500 lx; 28°C; 15 days | no pond/RAS or feeding-behavior inference |
| `C1A_CAND_0009` | PRIMARY | `SUPPORTED` | northern largemouth bass subspecies; 80/105/137 g; 35°C; 180-L recirculating tanks; 28 days | not a general thermal threshold or action recommendation |

The main-status counts do not erase field-level unknowns. `UNKNOWN_NOT_IN_READ_RANGE` is retained for CAND_0003 system/water-quality detail, CAND_0004 weight/life-stage/temperature/duration/detailed water quality, and CAND_0009 detailed water quality. These unknowns were not required to restate the narrow, directly located claim and were not inferred or closed. They remain mandatory limitations for any later, independently authorized review.

## 9. Counts, minutes, and reconciliation

| Metric | Count |
|---|---:|
| exact frozen identities presented | 5 |
| exact frozen identities processed | 5 |
| `SUPPORTED` main records | 4 |
| `PARTIAL` main records | 1 |
| `CONTRADICTED` main records | 0 |
| `NOT_SUPPORTED` main records | 0 |
| `UNKNOWN` main records | 0 |
| records with one or more field-level UNKNOWNs | 3 |
| formal linked corrigenda verified | 1 |
| retractions linked in exact official checks | 0 |
| expressions of concern linked in exact official checks | 0 |
| admissions, seals, final-core, or KB-eligible decisions | 0 |

Reconciliation: `5 processed = 4 SUPPORTED + 1 PARTIAL + 0 CONTRADICTED + 0 NOT_SUPPORTED + 0 UNKNOWN`. Exactly five frozen eligible identities were processed; no replacement, backfill, rejected-object revival, or `SLOT_08` fill occurred.

| Candidate | Verification minutes |
|---|---:|
| `C1A_CAND_0001` | 8 |
| `C1A_CAND_0003` | 7 |
| `C1A_CAND_0004` | 9 |
| `C1A_CAND_0006` | 6 |
| `C1A_CAND_0009` | 6 |
| **Total** | **36** |
| **Median** | **7** |

Minutes are manually tracked whole-minute active verification/reconciliation estimates, not fabricated clock timestamps. All five records disclose single review: `single_review_disclosed=true`; `independent_reviewer_id=none`. No dual review, adjudication, inter-rater reliability, or expert validation is claimed.

## 10. Query and access record

All access occurred on `2026-07-21`. The exact entry points were:

1. DOI and exact-title publisher searches for each of the five frozen identities.
2. ScienceDirect exact PII pages: `S0044848623000121`, `S2352513426000669`, `S2468550X23000692`, `S2468550X25001182`, and `S2352513421002611`.
3. PLOS exact DOI page for `10.1371/journal.pone.0268114`.
4. DOAJ exact identity records for `10.1016/j.aaf.2023.04.005` and `10.1016/j.aqrep.2021.100845`.
5. DTU institutional record for `10.1016/j.aquaculture.2023.739239`.
6. Exact DOI/title publisher searches for correction, retraction, and expression-of-concern notices.
7. Official Creative Commons deeds for CC BY 4.0 and CC BY-NC-ND 4.0 after following publisher license targets.

No API, model, retrieval, generation, runner, experiment, validator, test, compile, import, manual scoring, formal split, frozen30, hold7, or baseline was run. No environment variable, API key, token, base URL, or secret was read.

## 11. Stop events and file-change list

Non-fatal access event: the CAND_0003 publisher page produced a security interstitial in one browser route. It was not bypassed. Exact official metadata, abstract, and license evidence remained available; unavailable contextual fields were frozen as `UNKNOWN`. This did not create an identity, rights, version, locator, hash, or scope blocker for the narrow claim recorded.

No batch failed-stop event occurred. A single PARTIAL record is not a batch failed-stop under the frozen protocol.

File-change list:

- CREATED: `results_v3/min_exec_v1/min_exec_v1_stage_C1_B_excerpt_verification_batch_v1.md`
- MODIFIED: none
- DELETED: none
- Full-text/PDF/attachment/supplement/cache files created: none

Source registry, triples, paths, questions, frozen30, hold7, KB, data, code, and all historical results were not modified.

## 12. No execution beyond C1-B

This stage performed verification only. No source is admitted, sealed, final-core, KB-ready, KB-eligible, or approved for knowledge-base use. No admission recommendation and no C-stage decision is made. Every record remains:

`final_eligible=false; not admitted; not sealed; not KB-eligible`

Execution stops after this file’s identity is reported. Stage C1-C is not started.

## 13. File self-identity

Embedding the final raw SHA-256 in the same immutable bytes is circular. The final raw SHA-256 is therefore reported out of band immediately after final write.

Normalized-self reproduction rule: replace the 64 hexadecimal characters immediately following `normalized_self_sha256=` with 64 ASCII `0` characters, preserve all other final UTF-8 bytes exactly, then compute SHA-256.

`normalized_self_sha256=7149700514f1ea384ac81d8bc78177c0618c826dcdd465c8d617fcda3236904d`

`actual_final_raw_sha256=reported_out_of_band_after_final_write`

## 14. Readiness

`ready_for_independent_LightRAG_stage_C1_B_excerpt_verification_batch_v1_review_only`
