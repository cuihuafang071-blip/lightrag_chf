# LightRAG Stage C1-C Codex-assisted exact-source verification batch v1

## 1. Stage, scope, and hard stop

| Field | Value |
|---|---|
| stage | `LightRAG_stage_C1_C_codex_assisted_exact_source_verification_batch_v1_only` |
| artifact type | machine-assisted, source-grounded verification report and recommendation record |
| exact identities | `C1A_CAND_0001`, `C1A_CAND_0003`, `C1A_CAND_0004`, `C1A_CAND_0006`, `C1A_CAND_0009` |
| human decision status | not performed; all worksheet `USER_TO_COMPLETE` fields remain untouched |
| state-transition authority | none |
| hard stop | Stop after this report and its identities. No human decision, admission, withdrawal, source/excerpt seal, snapshot, registry/KB mutation, scoring, experiment, or downstream execution. |

This report records Codex-assisted judgments only. A `PASS` below means that the frozen worksheet claims could be checked to the explicitly recorded access depth; it is not human verification, admission, scientific-truth certification, U12 closure, or final eligibility. A `PENDING` is fail-closed and does not imply failure of the article itself.

## 2. Frozen input and hash gate

The unique output path was absent both at entry and immediately before first write. Every required frozen input existed. The seven user-specified raw hashes matched exactly; the five required C0/C1 planning artifacts also existed and were hashed read-only.

| Frozen input | Exact path | Observed raw SHA-256 | Gate |
|---|---|---|---|
| C1-A manifest | `results_v3/min_exec_v1/min_exec_v1_stage_C1_A_candidate_discovery_and_registration_batch_v1.md` | `c2cb41dc2d1eff0181dd7d00f6cb5a3900eeafd1369cbf689eee8773323e0378` | MATCH |
| C1-B v1 | `results_v3/min_exec_v1/min_exec_v1_stage_C1_B_excerpt_verification_batch_v1.md` | `9b9a6de7ced48f01ba061266a077ade95711fa7fcbd53ea926b003798b02ce6e` | MATCH |
| C1-B correction v2 | `results_v3/min_exec_v1/min_exec_v1_stage_C1_B_excerpt_verification_batch_correction_v2.md` | `bad80e6ef9561dcd1ae0400806c07115e8c670504c6cd332646898a20877fef0` | MATCH |
| C1-C pending manifest | `results_v3/min_exec_v1/min_exec_v1_stage_C1_C_admission_and_sealing_batch_v1.md` | `cfafd74c97e2613d6e8935e56f2aae6a389cfd8dcf5e2ac2f6b634d91ebddb3f` | MATCH |
| admission invalidation/gap record | `results_v3/min_exec_v1/min_exec_v1_stage_C1_C_human_source_admission_transition_batch_v1_independent_review_invalidation_and_gap_record.md` | `813b2d2c8149fb8c99eac21a3d450dc9ad53ac4f7e22832b9053482a5bee9c5a` | MATCH |
| human worksheet v1 | `results_v3/min_exec_v1/min_exec_v1_stage_C1_C_human_source_verification_and_evidence_role_decision_worksheet_v1.md` | `ca6a368bce8afdcd19a4a5deed045da9c1f0a1ea12ab1628b441c8393c8215ed` | MATCH |
| worksheet field-count correction | `results_v3/min_exec_v1/min_exec_v1_stage_C1_C_human_source_verification_and_evidence_role_decision_worksheet_v1_field_count_correction.md` | `3624325306e31b62ca011fabd2c1f390ff616bdb5bd569fda35de0dfde86c13c` | MATCH |
| C0 protocol v1 | `results_v3/min_exec_v1/min_exec_v1_stage_C0_source_admission_scope_vocabulary_quota_and_provenance_protocol_design_v1.md` | `f544381cb765d50b49733583f898a867d5aac73999a56496f9654324aa94a1f6` | PRESENT / READ-ONLY |
| C0 correction v2 | `results_v3/min_exec_v1/min_exec_v1_stage_C0_source_admission_scope_vocabulary_quota_and_provenance_protocol_design_correction_v2.md` | `40c6bd13ecbac34fae6b0d9771e81144cde54c13da35113dbed8fc65a47487ce` | PRESENT / READ-ONLY |
| C0 correction v3 | `results_v3/min_exec_v1/min_exec_v1_stage_C0_source_admission_scope_vocabulary_quota_and_provenance_protocol_design_correction_v3.md` | `fca3a1c28256a09a58eac111ea43ddc9eac2b28f82c4274c4640dcd403bbf9c7` | PRESENT / READ-ONLY |
| C1 plan v1 | `results_v3/min_exec_v1/min_exec_v1_stage_C1_first_bounded_source_admission_batch_plan_v1.md` | `b0576444c1b31f53737ecd2d2a176faea32607d1dc5a91c1e4fac10c8cc4692a` | PRESENT / READ-ONLY |
| C1 plan correction v2 | `results_v3/min_exec_v1/min_exec_v1_stage_C1_first_bounded_source_admission_batch_plan_correction_v2.md` | `cbabcb734ce3c742ec27a6f2d2c9026584f8dff0aaf8225afa1489fd008bde85` | PRESENT / READ-ONLY |

The historical human admission transition v1 was not used for any effective admitted state, verifier attribution, verification time, rights decision, or evidence-role decision. Its only effective interpretation here is the independently reviewed pair:

```text
integrity=HASH_VALID
semantic_authority=INVALID_NOT_EFFECTIVE
```

## 3. External access policy

- Access was restricted to the user-listed publisher VOR/corrigendum pages, DTU institutional record, DOAJ, DOI/Crossref-compatible identity surfaces, Creative Commons license targets, and narrowly scoped official-domain correction/retraction searches.
- No blog, Q&A site, AI summary, ResearchGate copy, unofficial mirror, or unidentified version was used as evidence.
- No paywall, security interstitial, robots control, or access restriction was bypassed.
- No PDF, source body, attachment, supplement, cache, or page snapshot was saved in the project.
- `ABSTRACT_ONLY` is reported exactly where only publisher/DOAJ abstract text was directly readable. Indexed text returned for an exact official ScienceDirect URL is logged separately and is not promoted to direct full-text access.
- Direct-access failure or missing critical direct context produces `codex_verification_assessment=PENDING`, while other sources continue independently.
- Access session: `2026-07-22T13:03:39+08:00` through `2026-07-22T13:11:37+08:00` (`Asia/Shanghai`; UTC `05:03:39Z` through `05:11:37Z`). Per-URL rows below use this recorded session window rather than inventing unsupported seconds.

## 4. Per-source access log

| Candidate | Access time | URL | Access depth | Result |
|---|---|---|---|---|
| `C1A_CAND_0001` | session window above | <https://www.sciencedirect.com/science/article/pii/S0044848623000121> | `ABSTRACT_ONLY_DIRECT`; exact official-page indexed text also exposed Results/Methods text | direct HTML exposed metadata/highlights/abstract/license link; Results §3.3 was not directly exposed |
| `C1A_CAND_0001` | session window above | <https://orbit.dtu.dk/en/publications/individual-and-combined-effects-of-hypoxia-and-hypercapnia-on-fee/> | institutional metadata/abstract/license record | accessible; title/authors/journal/year/DOI/CC BY and final-published-version identity matched |
| `C1A_CAND_0001` | session window above | `https://orbit.dtu.dk/files/306115576/1_s2.0_S0044848623000121_main.pdf` | `NO_READABLE_CONTENT` | official full-text link returned HTTP 403 to the text fetcher; two bounded in-app-browser attempts returned no page; not bypassed |
| `C1A_CAND_0003` | session window above | <https://www.sciencedirect.com/science/article/pii/S2352513426000669> | `ABSTRACT_ONLY` | accessible exact VOR metadata, highlights, abstract, DOI and license target; no full-text claim |
| `C1A_CAND_0004` | session window above | <https://www.sciencedirect.com/science/article/pii/S2468550X23000692> | `ABSTRACT_ONLY` | accessible exact VOR metadata/abstract/DOI/license target |
| `C1A_CAND_0004` | session window above | <https://doaj.org/article/5c242046c5954fe99165ef07686939d2> | DOAJ metadata/abstract via exact official-index result; direct open initially returned an internal parsing error | title/authors/date/issue/pages/DOI/abstract identity matched; not treated as VOR full text |
| `C1A_CAND_0004` | session window above | <https://www.sciencedirect.com/science/article/pii/S2468550X25001182> | metadata direct; item 51 visible only in exact official-page indexed text | title/DOI/issue/pages/license target directly accessible; corrigendum body was not directly exposed and in-app browser stayed blank |
| `C1A_CAND_0006` | session window above | <https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0268114> | `FULL_TEXT_HTML` | accessible metadata, license, Methods §§2.1–2.2, Results §§3.1–3.4, tables/figures, discussion and conclusion |
| `C1A_CAND_0009` | session window above | <https://www.sciencedirect.com/science/article/pii/S2352513421002611> | `ABSTRACT_ONLY` | accessible exact VOR metadata/highlights/abstract/DOI/license target |
| `C1A_CAND_0009` | session window above | <https://doaj.org/article/c59403f370b04b9b9021a9746349a4bf> | `ABSTRACT_ONLY` plus independent identity metadata | accessible title/authors/DOI/issue/article number/abstract; matched publisher abstract |

## 5. Per-source metadata, version, and license verification

### `C1A_CAND_0001`

- Publisher and DTU records match the frozen title; authors Muumin Iddi Hamad, Heiromin Amon Lamtane, Renalda Nanziga Munubi, and Peter Vilhelm Skov; *Aquaculture* 567; 2023; article 739239; DOI `10.1016/j.aquaculture.2023.739239`.
- ScienceDirect identifies the article as open access and its license link resolves to CC BY 4.0. DTU independently labels the DOI and final published version `CC BY`.
- The exact VOR/DOI identity is matched. Direct full-text carrier access was not achieved.

### `C1A_CAND_0003`

- ScienceDirect matches the full frozen title, all nine authors in frozen order, *Aquaculture Reports* 47, publication date 15 April 2026, article 103426, and DOI `10.1016/j.aqrep.2026.103426`.
- The VOR license link resolves to CC BY-NC-ND 4.0.
- Version identity `VOR_2026` matches. Access remained `ABSTRACT_ONLY`.

### `C1A_CAND_0004`

- VOR metadata matches the frozen title, eight authors, *Aquaculture and Fisheries* 9(6), 2024, pages 921–928, and DOI `10.1016/j.aaf.2023.04.005`; DOAJ corroborates the identity.
- The VOR license link resolves to CC BY-NC-ND 4.0.
- Corrigendum metadata matches *Aquaculture and Fisheries* 10(6), November 2025, pages 1107–1113, title and DOI `10.1016/j.aaf.2025.09.001`; its license link also resolves to CC BY-NC-ND 4.0.
- The chain label `VOR_2024_PLUS_CORRIGENDUM_2025-09-001` is bibliographically correct, but the corrigendum body was not directly readable.

### `C1A_CAND_0006`

- PLOS matches the title, authors Bingliang Qu, Hui Zhao, Ying Chen, and Xiangyong Yu, publication date 6 May 2022, *PLOS ONE* 17(5), e0268114, and DOI `10.1371/journal.pone.0268114`.
- PLOS labels the item an open-access, peer-reviewed Research Article and states the Creative Commons Attribution License; the link resolves to CC BY 4.0.
- Exact PLOS VOR identity `VOR_2022` matches.

### `C1A_CAND_0009`

- ScienceDirect and DOAJ match the title, six authors in frozen order, *Aquaculture Reports* 21, November 2021, article 100845, and DOI `10.1016/j.aqrep.2021.100845`.
- The ScienceDirect license link resolves to CC BY-NC-ND 4.0.
- Version identity `VOR_2021` matches. Access remained `ABSTRACT_ONLY`.

## 6. Excerpt and locator comparison

| Candidate | Frozen minimum excerpt | Observed comparison | Locator result |
|---|---|---|---|
| `C1A_CAND_0001` | “never fully recovered their appetite” | exact phrase appears in indexed text attributed to the exact ScienceDirect VOR, within the sentence about the combined group; it was not visible in either direct carrier | `Results 3.3 Appetite assessment`, paragraph 1, Fig. 3 context is consistent with indexed text but not directly verified; fail-closed |
| `C1A_CAND_0003` | “High temperature (33 °C) enhanced feed intake and final body weight, but reduced feed efficiency” | exact contiguous words occur in the publisher abstract; the source continues with `(FE)` and reduced apparent digestibility of crude protein and total essential amino acids | direct publisher Abstract, results paragraph: MATCH |
| `C1A_CAND_0004` VOR | “the final average length and weight of grass carp in the BFT system were significantly higher than those in the RAS” | exact sentence fragment occurs in the final results sentence of the direct publisher abstract | direct VOR Abstract: MATCH |
| `C1A_CAND_0004` corrigendum | “Author Jiale Li is an Editorial Board Member” | exact words occur in indexed text attributed to item 51 of the exact corrigendum URL; body not directly exposed | item 51 / Declaration of competing interest / sentence 1 is indexed but not directly verified; fail-closed |
| `C1A_CAND_0006` | “The experiment was sustained for 15 days” | exact sentence occurs in direct PLOS full-text HTML | Methods §2.2 `Light stress and survival rate analysis`, paragraph 1: MATCH |
| `C1A_CAND_0009` | “The percent body weight consumed by all treatment groups was less than 0.21% day−1” | lexical content and unit match in both direct publisher and DOAJ abstracts; HTML flattening displays the exponent as `day −1` with presentation whitespace | direct Abstract, results paragraph: MATCH after preserving the superscript-minus unit; no threshold inference |

## 7. Surrounding-context review

### `C1A_CAND_0001`

The direct abstract states that the experiment used a digestibility system and that appetite after a single nocturnal stressor recovered by midday, whereas combined exposure caused day-long appetite loss. Indexed exact-page text places the excerpt in Results §3.3 and states that the combined group could not exceed about 1% body mass intake. The wording is consistent with C1-B, but because direct Results/Fig. 3 context was unavailable, this is not full-text verification.

### `C1A_CAND_0003`

The abstract immediately bounds the statement to `27 °C` versus `33 °C`, four experimental diets, 24 tanks, 30 fish/tank, three replicates and eight weeks. The continuation adds reduced protein/amino-acid digestibility and adverse intestinal/oxidative/microbiota effects, while an optimized blend mitigated some effects. This preserves `polarity=mixed`; the excerpt must not be read as an unqualified benefit of 33 °C.

### `C1A_CAND_0004`

The VOR abstract compares BFT with RAS for microbial communities, predicted pathogenicity, intestinal immune-gene expression and final mean length/weight. It does not provide direct residual-feed accumulation, turbidity, or filtration-mechanism evidence. Indexed corrigendum text binds item 51 to the exact original title/DOI and supplies a competing-interest declaration; no method/result/data language was visible in that indexed item. Direct corrigendum context remains unresolved.

### `C1A_CAND_0006`

Full text confirms mixed directions: pH, DO and ammonia were lower under low light; nitrite, total phosphorus and bacterial counts were higher; survival was lower at 0 lx; immune-related transcript increases peaked and then recovered. The methods quantify survival and gene expression, not a pathogen-challenge endpoint. The authors use stronger “disease resistance” wording in the title/abstract/conclusion, but the measured evidence is biomarker/transient activation plus survival under light treatments. Correction-v2's conservative boundary is therefore necessary. No feeding-behavior outcome was measured; routine feeding and a discussion statement about visual predation are not feeding-behavior support.

### `C1A_CAND_0009`

The abstract binds the excerpt to three northern largemouth bass size classes, 35 °C, 28 days, ten fish/tank, triplicate treatments and 180-L recirculating tanks. It also reports minimal biologically meaningful growth and group-specific FCR. The `0.21% day−1` observation is descriptive for this experiment and is not a universal upper thermal/feed threshold.

## 8. Scope and boundary review

| Candidate | Species/strain | System | Temperature, weight, duration, treatments | Scope result |
|---|---|---|---|---|
| `C1A_CAND_0001` | all-male Nile tilapia; formal life-stage label remains `UNKNOWN` | sixteen 120-L cylindrical-conical digestibility tanks; earthen ponds appear as background, not the experimental system | `114.5 ± 26.9 g`, `n=160`, `26 ± 1 °C`, four gas treatments, five weeks/35 days | frozen scope is consistent with indexed exact-page text, but direct full-text scope was not available: PENDING boundary |
| `C1A_CAND_0003` | exactly `Carassius gibelio var. CAS Ⅴ`; no generalization to other gibel/crucian carp or *Carassius* | 24 tanks; circulation/system type and detailed water quality remain `UNKNOWN_NOT_IN_READ_RANGE` | `3.45 ± 0.03 g`, 30 fish/tank, four diets at each of 27/33 °C, three replicates, eight weeks | MATCH_WITH_UNKNOWN_PRESERVED |
| `C1A_CAND_0004` | grass carp (*Ctenopharyngodon idella*) | BFT versus RAS | direct abstract does not expose starting weight, formal life stage, temperature, duration or detailed water-quality values | MATCH_WITH_UNKNOWN_PRESERVED; `PARTIAL` only; no residual-feed/turbidity/filter mechanism |
| `C1A_CAND_0006` | Nile tilapia; formal life-stage label remains `UNKNOWN` | nine 8-m³ seawater experimental tanks with one-third water exchange every three days; neither pond nor RAS | `200 ± 10 g`, 50 fish/tank, three replicates/group, 0/100/500 lx, 12 h:12 h, `28 ± 0.3 °C`, 15 days | MATCH; `mixed_compound`; no feeding-behavior or pathogen-challenge support |
| `C1A_CAND_0009` | northern subspecies *Micropterus salmoides salmoides* only | 180-L tanks in a recirculating system | 80/105/137 g groups, ten fish/tank, triplicate treatments, 35 °C, 28 days | MATCH; no universal threshold or action recommendation |

## 9. Correction, retraction, and expression-of-concern review

Checks were limited to the exact official records and narrowly scoped exact-DOI official-domain searches during the recorded session. “None located” is not a guarantee that no future or unindexed notice exists.

| Candidate | Result |
|---|---|
| `C1A_CAND_0001` | No correction, retraction, or EOC notice was located in the exact ScienceDirect/DTU records or exact-DOI official-domain search. Direct full-text verification remains pending for a different reason. |
| `C1A_CAND_0003` | No correction, retraction, or EOC notice was located in the exact ScienceDirect record or exact-DOI official-domain search. |
| `C1A_CAND_0004` | Formal corrigendum DOI/version identity matched. Indexed exact-page text identifies item 51 as a competing-interest correction for the exact VOR title/DOI and shows no result/method/data amendment. Direct item-51 body was unavailable, so the correction-content check is PENDING. No retraction or EOC was located. |
| `C1A_CAND_0006` | No article-linked correction, retraction, or EOC banner/text was found on the direct PLOS VOR; exact-DOI official-domain search returned the VOR only. |
| `C1A_CAND_0009` | No correction, retraction, or EOC notice was located in the exact ScienceDirect/DOAJ records or exact-DOI official-domain search. |

## 10. C1-B difference matrix

| Candidate | C1-B support/polarity/modality after correction precedence | Current machine-assisted finding | Important difference from C1-B |
|---|---|---|---|
| `C1A_CAND_0001` | `SUPPORTED`; negative; specified experiment | Scientifically consistent with direct abstract and indexed exact-page Results text | Access-depth difference: this run could not directly read Results §3.3/Fig. 3 or the DTU PDF; therefore C1-B's direct locator claim is not independently closed here. |
| `C1A_CAND_0003` | `SUPPORTED`; mixed; specified diets/temperatures | Still holds at `ABSTRACT_ONLY` depth | None material. The abstract continuation reinforces reduced digestibility and intestinal-health harms; system/circulation remains UNKNOWN. |
| `C1A_CAND_0004` | `PARTIAL`; mixed/comparative; no proposed mechanism support | Still the only defensible framing | Access-depth difference: VOR excerpt is direct, but corrigendum item 51 was visible only through exact official-page indexed text. No basis to add residual-feed, turbidity or filtration-mechanism support. |
| `C1A_CAND_0006` | `SUPPORTED`; `mixed_compound`; component-separated biomarker-bounded modality | Full text supports the corrected decomposition | None material. The authors' stronger “disease resistance” wording exceeds the demonstrated design; correction-v2's pathogen-challenge boundary remains necessary. |
| `C1A_CAND_0009` | `SUPPORTED`; negative; bounded experimental observation | Still holds at `ABSTRACT_ONLY` depth | Only a carrier-rendering note: HTML extraction inserts presentation whitespace before superscript `−1`; no numerical or semantic difference. |

## 11. Codex PASS/FAIL/PENDING assessments

### `C1A_CAND_0001`

```text
codex_source_access_result=PARTIAL_DIRECT_METADATA_ABSTRACT_PLUS_EXACT_OFFICIAL_PAGE_INDEXED_TEXT; DTU_PDF_403_AND_BROWSER_BLANK
access_depth=ABSTRACT_ONLY_DIRECT; FULL_TEXT_INDEXED_OFFICIAL_PAGE_NOT_DIRECTLY_VERIFIED
codex_metadata_match=MATCH
codex_version_match=MATCH_VOR_2023
codex_license_match=MATCH_CC_BY_4.0
codex_excerpt_match=MATCH_IN_EXACT_OFFICIAL_PAGE_INDEXED_TEXT_ONLY
codex_locator_match=CONSISTENT_BUT_NOT_DIRECTLY_VERIFIED
codex_context_match=CONSISTENT_BUT_NOT_DIRECTLY_VERIFIED
codex_scope_match=CONSISTENT_WITH_DIRECT_ABSTRACT_AND_INDEXED_TEXT; EARTHEN_POND_BACKGROUND_EXCLUDED
codex_correction_retraction_check=NO_LINKED_NOTICE_LOCATED_IN_EXACT_OFFICIAL_CHECKS_AS_OF_2026-07-22
codex_differences_from_C1B=DIRECT_RESULTS_3.3_AND_FIGURE_3_CONTEXT_NOT_ACCESSIBLE_IN_THIS_RUN
codex_verification_assessment=PENDING
codex_rights_recommendation=permitted_for_internal_research
codex_evidence_role_recommendation=PENDING_HUMAN_DECISION
codex_reasoning_summary=Identity, VOR status, CC BY and abstract-level claim matched, and indexed exact-page text agrees with the excerpt and digestibility-tank boundary. Because the critical Results/Fig. 3 carrier was not directly readable and the official PDF returned 403/blank, this run cannot claim full-text verification.
```

### `C1A_CAND_0003`

```text
codex_source_access_result=SUCCESS_EXACT_SCIENCEDIRECT_VOR_METADATA_HIGHLIGHTS_ABSTRACT_LICENSE
access_depth=ABSTRACT_ONLY
codex_metadata_match=MATCH
codex_version_match=MATCH_VOR_2026
codex_license_match=MATCH_CC_BY-NC-ND_4.0
codex_excerpt_match=MATCH_EXACT_CONTIGUOUS_ABSTRACT_WORDING
codex_locator_match=MATCH_VOR_ABSTRACT_RESULTS_PARAGRAPH
codex_context_match=MATCH_MIXED_EFFECTS_PRESERVED
codex_scope_match=MATCH_WITH_CARASSIUS_GIBELIO_VAR_CAS_V_EXACT_AND_SYSTEM_UNKNOWN_PRESERVED
codex_correction_retraction_check=NO_LINKED_NOTICE_LOCATED_IN_EXACT_OFFICIAL_CHECKS_AS_OF_2026-07-22
codex_differences_from_C1B=NONE_MATERIAL; ABSTRACT_CONTINUATION_REINFORCES_REDUCED_DIGESTIBILITY_AND_INTESTINAL_HARM
codex_verification_assessment=PASS
codex_rights_recommendation=permitted_for_internal_research
codex_evidence_role_recommendation=PENDING_HUMAN_DECISION
codex_reasoning_summary=Every frozen field needed for the abstract-located excerpt is visible on the exact VOR. The result remains limited to CAS V, the tested diet-temperature matrix and eight weeks; circulation and water-quality details stay UNKNOWN. PASS is abstract-level only, not full-text verification or a final-core recommendation.
```

### `C1A_CAND_0004`

```text
codex_source_access_result=VOR_ABSTRACT_DIRECT; CORRIGENDUM_METADATA_DIRECT_AND_ITEM_51_EXACT_OFFICIAL_PAGE_INDEXED_TEXT_ONLY
access_depth=ABSTRACT_ONLY_VOR_PLUS_INDEXED_CORRIGENDUM_TEXT_NOT_DIRECTLY_VERIFIED
codex_metadata_match=MATCH_VOR_AND_CORRIGENDUM
codex_version_match=MATCH_CHAIN_VOR_2024_PLUS_CORRIGENDUM_2025-09-001
codex_license_match=MATCH_CC_BY-NC-ND_4.0_FOR_VOR_AND_CORRIGENDUM
codex_excerpt_match=VOR_MATCH_DIRECT; CORRIGENDUM_MATCH_INDEXED_ONLY
codex_locator_match=VOR_MATCH_DIRECT; CORRIGENDUM_ITEM_51_NOT_DIRECTLY_VERIFIED
codex_context_match=VOR_MATCH_PARTIAL_BOUNDARY; CORRIGENDUM_CONTEXT_NOT_DIRECTLY_VERIFIED
codex_scope_match=MATCH_WITH_PARTIAL_AND_UNKNOWN_FIELDS_PRESERVED
codex_correction_retraction_check=FORMAL_CORRIGENDUM_IDENTITY_MATCHED; ITEM_51_COMPETING_INTEREST_ONLY_IN_INDEXED_TEXT; NO_RETRACTION_OR_EOC_LOCATED
codex_differences_from_C1B=DIRECT_CORRIGENDUM_BODY_UNAVAILABLE_IN_THIS_RUN; NO_NEW_SUPPORT_FOR_RESIDUAL_FEED_TURBIDITY_OR_FILTER_MECHANISM
codex_verification_assessment=PENDING
codex_rights_recommendation=permitted_for_internal_research
codex_evidence_role_recommendation=partial_conflict_stress_only
codex_reasoning_summary=The VOR abstract and its PARTIAL BFT-versus-RAS boundary match. The formal corrigendum's identity, license and indexed item-51 wording also agree with C1-B, but the critical corrigendum body was not directly exposed. Fail-closed PENDING is required; the same-source corrigendum is not independent evidence, and final-core support is not recommended.
```

### `C1A_CAND_0006`

```text
codex_source_access_result=SUCCESS_EXACT_PLOS_VOR_FULL_TEXT_HTML
access_depth=FULL_TEXT_HTML
codex_metadata_match=MATCH
codex_version_match=MATCH_VOR_2022
codex_license_match=MATCH_CC_BY_4.0
codex_excerpt_match=MATCH_EXACT_SENTENCE
codex_locator_match=MATCH_METHODS_2.2_PARAGRAPH_1
codex_context_match=MATCH_MIXED_DIRECTIONAL_COMPONENTS_AND_TRANSIENT_GENE_EXPRESSION
codex_scope_match=MATCH_SEAWATER_EXPERIMENTAL_TANKS_NOT_POND_NOT_RAS_NO_FEEDING_BEHAVIOR_SUPPORT
codex_correction_retraction_check=NO_ARTICLE_LINKED_CORRECTION_RETRACTION_OR_EOC_LOCATED_AS_OF_2026-07-22
codex_differences_from_C1B=NONE_MATERIAL; CORRECTION_V2_BOUNDARY_REINFORCED_BY_FULL_TEXT_METHODS
codex_verification_assessment=PASS
codex_rights_recommendation=permitted_for_internal_research
codex_evidence_role_recommendation=PENDING_HUMAN_DECISION
codex_reasoning_summary=Direct full text matches metadata, license, exact excerpt, locator, tank/light/temperature/weight/duration scope and mixed directions. Immune-gene expression recovered after its peak and no pathogen challenge was conducted; it cannot establish demonstrated resistance benefit. A single source does not close U12 or justify an automatic evidence role.
```

### `C1A_CAND_0009`

```text
codex_source_access_result=SUCCESS_EXACT_SCIENCEDIRECT_VOR_ABSTRACT_PLUS_DOAJ_IDENTITY_ABSTRACT
access_depth=ABSTRACT_ONLY
codex_metadata_match=MATCH
codex_version_match=MATCH_VOR_2021
codex_license_match=MATCH_CC_BY-NC-ND_4.0
codex_excerpt_match=MATCH_LEXICAL_CONTENT_AND_SUPERSCRIPT_UNIT; HTML_FLATTENING_WHITESPACE_NOTED
codex_locator_match=MATCH_VOR_ABSTRACT_RESULTS_PARAGRAPH
codex_context_match=MATCH_THREE_SIZE_CLASSES_35C_28_DAYS_180L_RECIRCULATING_TANKS
codex_scope_match=MATCH_NORTHERN_SUBSPECIES_ONLY_AND_NO_UNIVERSAL_THRESHOLD
codex_correction_retraction_check=NO_LINKED_NOTICE_LOCATED_IN_EXACT_OFFICIAL_CHECKS_AS_OF_2026-07-22
codex_differences_from_C1B=ONLY_HTML_SUPERSCRIPT_FLATTENING_DISPLAYS_DAY_SPACE_MINUS_ONE; NO_SCIENTIFIC_DIFFERENCE
codex_verification_assessment=PASS
codex_rights_recommendation=permitted_for_internal_research
codex_evidence_role_recommendation=PENDING_HUMAN_DECISION
codex_reasoning_summary=The exact publisher and DOAJ abstracts independently match the frozen identity, excerpt, full bounded experimental setup and negative feeding/growth context. PASS is abstract-level only. The 0.21 percent per day observation remains specific to these groups and conditions and must not become a general threshold or action recommendation.
```

## 12. Rights recommendations

| Candidate | License witness | Codex recommendation | Boundary |
|---|---|---|---|
| `C1A_CAND_0001` | publisher and DTU CC BY 4.0 | `permitted_for_internal_research` | attribution, license link, minimum necessary retention; access PENDING does not change the license witness |
| `C1A_CAND_0003` | publisher CC BY-NC-ND 4.0 | `permitted_for_internal_research` | internal noncommercial research; only minimal, unaltered, attributed quotation; no distributed derivative |
| `C1A_CAND_0004` | VOR and corrigendum publisher links each CC BY-NC-ND 4.0 | `permitted_for_internal_research` | same NC/ND boundary; PENDING direct corrigendum access; no independent-source treatment |
| `C1A_CAND_0006` | PLOS CC BY 4.0 | `permitted_for_internal_research` | attribution and source/license preservation |
| `C1A_CAND_0009` | publisher CC BY-NC-ND 4.0 | `permitted_for_internal_research` | internal noncommercial research; minimal unaltered attributed quote; no distributed derivative |

These are non-legal Codex recommendations, not researcher rights assignments. They do not fill `rights_and_use_status` in the human worksheet and do not authorize admission or sealing.

## 13. Evidence-role recommendations

| Candidate | Codex recommendation | Reason |
|---|---|---|
| `C1A_CAND_0001` | `PENDING_HUMAN_DECISION` | direct critical Results/Fig. 3 access unresolved; single source; no automatic final-core inference |
| `C1A_CAND_0003` | `PENDING_HUMAN_DECISION` | supported abstract-level bounded claim, but exact role and U12 relationship require human decision |
| `C1A_CAND_0004` | `partial_conflict_stress_only` | provisional recommendation only; preserves mandatory `PARTIAL`, excludes residual-feed/turbidity/filter mechanism and final-core support; corrigendum remains same-source chain |
| `C1A_CAND_0006` | `PENDING_HUMAN_DECISION` | mixed-compound evidence, no pathogen challenge, no feeding-behavior support, and no automatic final-core inference |
| `C1A_CAND_0009` | `PENDING_HUMAN_DECISION` | bounded abstract evidence only; single source and no universal-threshold role |

No recommendation above is an effective evidence-role assignment. `SUPPORTED` is not treated as `final_core_eligible`, and no single source is treated as closing U12.

## 14. Unresolved issues

1. `C1A_CAND_0001`: direct Results §3.3/Fig. 3 text was not exposed by the direct ScienceDirect page; the DTU PDF returned 403 to the text fetcher and blank in two bounded browser attempts. Human/direct-carrier confirmation of excerpt, locator and context remains required.
2. `C1A_CAND_0004`: direct corrigendum HTML exposed metadata but not item 51 body; the in-app browser remained blank. Exact official-page indexed text supports C1-B, but direct-carrier confirmation remains required.
3. `C1A_CAND_0003` and `C1A_CAND_0009`: only abstract-level verification was possible. No full-text statements are made; fields outside the abstract remain UNKNOWN.
4. `C1A_CAND_0009`: HTML/DOAJ flattening displays presentation whitespace before the superscript `−1`. Human review should compare the VOR-rendered unit if character-level typography, rather than lexical content, is decisive.
5. Correction/retraction/EOC checks are time-bounded and index-bounded; “none located” is not a perpetual status guarantee.
6. All 90 human completion fields remain `USER_TO_COMPLETE`; no human verification actor or time exists in this report.

## 15. Cross-source summary

```text
N_exact_candidates=5
N_codex_PASS=3
N_codex_FAIL=0
N_codex_PENDING=2

PASS=C1A_CAND_0003,C1A_CAND_0006,C1A_CAND_0009
PENDING=C1A_CAND_0001,C1A_CAND_0004
FAIL=none

N_access_depth_FULL_TEXT_HTML=1
N_access_depth_ABSTRACT_ONLY_PASS=2
N_pending_due_direct_critical_context_unavailable=2
```

Across the five sources, frozen bibliographic identities and license witnesses matched. The three PASS assessments preserve their narrow species/system/treatment boundaries. The two PENDING assessments result from direct-carrier access gaps, not adverse scientific findings. C1-B correction-v2 precedence for `C1A_CAND_0006` remains necessary; `C1A_CAND_0004` remains `PARTIAL`; no source creates a threshold, production instruction, automatic-control recommendation, final-core status, or U12 closure.

## 16. Authoritative state unchanged declaration

The effective authoritative state is unchanged:

```text
current_admission_status=candidate
stage_status_C=SOURCE_PENDING_C
N_admitted_effective=0
N_pending_C_effective=5
N_sealed=0
final_eligible=false
```

The historical human admission transition v1 remains `HASH_VALID` but `INVALID_NOT_EFFECTIVE`. None of its attempted admitted states, verifier attribution, verification time, rights field, or evidence-role field is used as effective state. This report creates no admission, withdrawal, snapshot, seal, excerpt-seal, registry row, triple, path, question, KB entry, or human verification record.

## 17. File-change list

- CREATED: `results_v3/min_exec_v1/min_exec_v1_stage_C1_C_codex_assisted_exact_source_verification_batch_v1.md`
- MODIFIED: none
- DELETED: none
- Source/PDF/HTML/attachment/supplement/cache files saved: none
- Worksheet fields populated: none
- Admission/withdrawal/seal/snapshot/registry/KB/code/history files changed: none

No project API, LLM generation pipeline, runner, validator, hold7, frozen30, baseline, manual scoring, or experiment was run. No `.env`, API key, base URL, token, or secret was read.

## 18. Raw and normalized-self identity

Embedding the final raw SHA-256 in the same immutable bytes is circular. The final raw SHA-256 is reported out of band immediately after final write.

Normalized-self reproduction rule: replace the 64 hexadecimal characters immediately following `normalized_self_sha256=` with 64 ASCII `0` characters, preserve all other final UTF-8 bytes exactly, then compute SHA-256.

`normalized_self_sha256=8d2e0b4be33da1084eaddfe1d156c9e7476bb36323a7bc45209e7023ba31bd46`

`actual_final_raw_sha256=reported_out_of_band_after_final_write`

## 19. Readiness

`ready_for_independent_LightRAG_stage_C1_C_codex_assisted_exact_source_verification_batch_v1_review_only`
