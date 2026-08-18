# LightRAG Stage C1-B excerpt verification batch minimal correction v2

## 1. Stage, authorization, and hard stop

| Field | Value |
|---|---|
| stage | `LightRAG_stage_C1_B_excerpt_verification_batch_v1_minimal_correction_only` |
| authorized_action | Create one correction artifact for the independently reviewed timezone and `C1A_CAND_0006` polarity/modality findings. |
| authorization_date | `2026-07-21` |
| corrected_authorization_timezone | `Asia/Singapore` |
| authorization_time | `UNKNOWN_NOT_RECORDED` |
| hard_stop | No C1-B re-execution; no content re-access or source search; no C1-C; no admission, sealing, final-core, or KB-eligibility decision. |

This correction is an overlay on the immutable C1-B v1 artifact. It does not modify or replace that artifact. No hour, minute, or second is invented.

## 2. C1-B v1 raw and normalized-self hash gate

The correction output path did not exist before first write. The frozen C1-B v1 file existed and both required identities matched before this correction was written.

| Gate item | Exact path or value | Required value | Observed value | Gate |
|---|---|---|---|---|
| C1-B v1 | `results_v3/min_exec_v1/min_exec_v1_stage_C1_B_excerpt_verification_batch_v1.md` | present | present | PASS |
| C1-B v1 raw SHA-256 | same file | `9b9a6de7ced48f01ba061266a077ade95711fa7fcbd53ea926b003798b02ce6e` | `9b9a6de7ced48f01ba061266a077ade95711fa7fcbd53ea926b003798b02ce6e` | MATCH |
| C1-B v1 normalized-self SHA-256 | same file; v1 Section 13 rule | `7149700514f1ea384ac81d8bc78177c0618c826dcdd465c8d617fcda3236904d` | `7149700514f1ea384ac81d8bc78177c0618c826dcdd465c8d617fcda3236904d` | MATCH |
| correction output pre-existence | `results_v3/min_exec_v1/min_exec_v1_stage_C1_B_excerpt_verification_batch_correction_v2.md` | absent | absent | PASS |

Frozen-chain read-only confirmation:

| Frozen input | Observed raw SHA-256 | Result |
|---|---|---|
| C1-A manifest | `c2cb41dc2d1eff0181dd7d00f6cb5a3900eeafd1369cbf689eee8773323e0378` | unchanged/matched |
| C1 plan correction v2 | `cbabcb734ce3c742ec27a6f2d2c9026584f8dff0aaf8225afa1489fd008bde85` | unchanged/matched |
| C1 plan v1 | `b0576444c1b31f53737ecd2d2a176faea32607d1dc5a91c1e4fac10c8cc4692a` | unchanged/matched |
| C0 decision-freeze | `b3b3bf1dbcd894e47cb085e4a48c2ec1e6c881447ff1c73271bd846053645cf7` | unchanged/matched |
| C0 protocol correction v3 | `fca3a1c28256a09a58eac111ea43ddc9eac2b28f82c4274c4640dcd403bbf9c7` | unchanged/matched |
| C0 protocol correction v2 | `40c6bd13ecbac34fae6b0d9771e81144cde54c13da35113dbed8fc65a47487ce` | unchanged/matched |
| C0 protocol v1 | `f544381cb765d50b49733583f898a867d5aac73999a56496f9654324aa94a1f6` | unchanged/matched |
| source registry | `eed52fd2cd7b67b58cd0bfd961601e7500a9f777b1e8888560fcc3d79ca98fea` | unchanged/read-only |
| triples v3 | `17ec4c418d6be4b2454d378dbd6f8beb9882a366def88fbe8c4bc611517b7644` | unchanged/read-only |
| reasoning paths v3 | `718934c94db880f80bae9b70543fa249d4a7ebd0d9808a6190ea2e6094700a69` | unchanged/read-only |
| frozen30 | `6ccd9701c98a2e4ce49b20b477affabf0f97ceb9d53811a9889bab6a70f3f565` | unchanged/read-only |
| hold7 | `0bf7c8358238d4395c1ff257c9b80a9d39a8e50d0be8e51fd374fb92351811bf` | unchanged/read-only |

No gate failed. Had the C1-B v1 identity mismatched or the output existed, this correction would have failed-stop without writing.

## 3. Independent-review findings

The independent-review findings supplied with the correction authorization are accepted only for the following two bounded defects:

1. **Authorization provenance mismatch.** C1-B v1 records `Asia/Shanghai`, whereas the frozen authorization provenance requires `Asia/Singapore`.
2. **CAND_0006 compound-direction compression.** The v1 overall polarity phrase, `negative for the lowest-light condition relative to higher light on bounded outcomes`, is too one-directional for the mixed directions reported across pH, dissolved oxygen, ammonia, nitrite, total phosphorus, bacterial abundance, survival, and immune-related gene expression. Its modality also requires an explicit boundary preventing immune-gene expression from being treated as completed pathogen-challenge evidence.

The independent reviewer’s identity and exact review timestamp were not supplied and are not invented. These findings authorize only this minimal overlay; they do not reopen source access, support adjudication, or any other candidate record.

## 4. Correction 1 — authorization timezone

```text
incorrect_v1_value=Asia/Shanghai
corrected_effective_value=Asia/Singapore
```

Effective interpretation: wherever C1-B v1 Section 1 binds the authorization provenance to `Asia/Shanghai`, this correction overlays `Asia/Singapore`. The authorization date remains `2026-07-21`. The specific hour, minute, and second were never recorded, so `authorization_time=UNKNOWN_NOT_RECORDED` remains unchanged. This timezone correction preserves frozen provenance consistency and does not create or infer a timestamp.

## 5. Correction 2 — `C1A_CAND_0006` polarity and modality

### 5.1 Immutable identity and status binding

| Field | Frozen unchanged value |
|---|---|
| slot | `C1B1_SLOT_06` |
| candidate | `C1A_CAND_0006` |
| version | `VOR_2022` |
| candidate raw SHA-256 | `c730d1376acaaa6356536402beeb18a29e47d3db4784a1e4a5710c3dd1e09bdb` |
| bibliographic SHA-256 | `83ebaa33966a19c646bc030b293142ae5eb43a58ac24f2b6bd90bb7a2947ea0a` |
| source canonical SHA-256 | `0537b023cffb1e66b5ac830d96eb936900dff9486c55c550751230fbb1b672f2` |
| excerpt canonical SHA-256 | `b9833a00792b8e7c9997e9aac9d62bdba9d306afcc10dc5d1f562aae7328a9e3` |
| support | `SUPPORTED` |
| terminal non-admission status | `final_eligible=false; not admitted; not sealed; not KB-eligible` |

The exact title, authors, DOI, locator, license, source/excerpt text, locator, hashes, verification minutes, and single-review disclosure in C1-B v1 remain unchanged.

### 5.2 Corrected compound claim framing

The v1 one-directional overall polarity is superseded only for this candidate by:

```text
polarity=mixed_compound
```

Corrected modality:

```text
modality=direct experimental observations within the specified light-treatment comparison; directional components must remain separate; immune-related gene-expression change is a biomarker/transient-activation observation, not completed pathogen-challenge validation or demonstrated disease-resistance benefit
```

Corrected bounded claim statement:

> Within the specified 15-day light-treatment experiment, the recorded responses had mixed directions across water-quality, survival, bacterial-abundance, and immune-related gene-expression measures. The record supports those bounded experimental observations, not a single uniformly beneficial or harmful response and not a production recommendation.

### 5.3 Mandatory directional decomposition

| Component | Corrected direction under low light | Modality and interpretation boundary |
|---|---|---|
| pH | lower | Direct study observation within the specified light treatments; no universal desirable range or management threshold is inferred. |
| dissolved oxygen (DO) | lower | Direct study observation within the specified light treatments; no general oxygen threshold or action conclusion is formed. |
| ammonia | lower | Directional observation only. The lower value is not automatically interpreted as a management benefit, improved system performance, or recommendation. |
| nitrite | higher | Direct bounded observation; no extrapolation beyond the experiment. |
| total phosphorus | higher | Direct bounded observation; no production threshold or intervention advice. |
| bacterial abundance | higher | Direct bounded observation; abundance direction alone does not establish pathogenicity or disease outcome. |
| survival | lower at `0 lx` | Direct bounded survival observation under the specified 15-day setup; no universal mortality threshold is inferred. |
| immune-related gene expression | higher / transient activation | Biomarker-level or transient-activation observation only. It is not equivalent to completed pathogen-challenge validation, proven resistance to infection, or an established disease-resistance benefit. |

The compound outcome cannot be collapsed into `negative`, `beneficial`, or `improved disease resistance`. `support=SUPPORTED` continues to mean that the bounded, decomposed experimental observations are supported—not that every direction is favorable and not that a causal production recommendation has been validated.

### 5.4 Preserved experimental scope and prohibitions

The following v1 scope remains unchanged:

- primary experimental source concerning Nile tilapia;
- mean body weight `200 ± 10 g`;
- nine `8-m³` seawater experimental tanks;
- 50 fish per tank, three light groups, and three replicate tanks;
- `0`, `100`, and `500 lx` treatments with a `12 h:12 h` photoperiod;
- room temperature `28 ± 0.3 °C`;
- 15-day duration;
- one-third water exchange every three days;
- system description limited to experimental seawater tanks with periodic partial water exchange;
- no pond inference and no RAS inference;
- no feeding-behavior support.

No production advice, operating threshold, treatment recommendation, action conclusion, or cross-system/species generalization is created. The title phrase “disease resistance” does not override the verified modality boundary.

## 6. Unchanged-content declaration

This correction does not modify C1-B v1 bytes. It does not revisit, replace, add, download, or re-read any source, VOR, PDF, HTML content, attachment, or supplement. It does not change the five-candidate population, any identity/version/bibliographic binding, any support status, any excerpt or source canonical block, or any of the 12 existing canonical hashes.

Specifically unchanged:

- `C1A_CAND_0001`: `support=SUPPORTED`;
- `C1A_CAND_0003`: `support=SUPPORTED`;
- `C1A_CAND_0004`: `support=PARTIAL`;
- `C1A_CAND_0006`: `support=SUPPORTED`;
- `C1A_CAND_0009`: `support=SUPPORTED`;
- counts and reconciliation in C1-B v1;
- all source rights/version/locator records;
- all minimum excerpts and Chinese explanations;
- all single-review disclosures;
- every record’s `final_eligible=false; not admitted; not sealed; not KB-eligible` status.

No new source or excerpt canonical hash is created by this correction. The correction file’s own self-identity in Section 9 is only an artifact-integrity identity and is not a source seal.

## 7. Affected and unaffected field matrix

| Object | Field | v1 value | Effective corrected value | Effect |
|---|---|---|---|---|
| authorization provenance | timezone | `Asia/Shanghai` | `Asia/Singapore` | AFFECTED |
| authorization provenance | date | `2026-07-21` | unchanged | UNAFFECTED |
| authorization provenance | exact time | `UNKNOWN_NOT_RECORDED` | unchanged | UNAFFECTED; no fabrication |
| `C1A_CAND_0006` | overall polarity | `negative for the lowest-light condition relative to higher light on bounded outcomes` | `mixed_compound` | AFFECTED |
| `C1A_CAND_0006` | modality | bounded experimental observation without sufficient immune-marker caveat | component-separated experimental observation plus explicit biomarker/pathogen-challenge boundary | AFFECTED |
| `C1A_CAND_0006` | support | `SUPPORTED` | unchanged | UNAFFECTED |
| `C1A_CAND_0006` | identity/version/candidate hash/bibliographic hash | frozen values in Section 5.1 | unchanged | UNAFFECTED |
| `C1A_CAND_0006` | experimental scope | v1 scope | unchanged | UNAFFECTED |
| `C1A_CAND_0006` | source and excerpt canonical hashes | v1 hashes in Section 5.1 | unchanged | UNAFFECTED |
| `C1A_CAND_0006` | pond/RAS inference | prohibited | prohibited | UNAFFECTED |
| `C1A_CAND_0006` | feeding-behavior support | none | none | UNAFFECTED |
| other four candidates | all fields and support statuses | v1 values | unchanged | UNAFFECTED |
| all five candidates | admission/sealing/final-core/KB eligibility | false/not assigned | unchanged | UNAFFECTED |

Precedence rule: this correction governs only the two AFFECTED field families above. All other C1-B v1 content remains authoritative and unchanged.

## 8. File-change list and execution boundary

File-change list:

- CREATED: `results_v3/min_exec_v1/min_exec_v1_stage_C1_B_excerpt_verification_batch_correction_v2.md`
- MODIFIED: none
- DELETED: none
- Source/PDF/HTML/attachment/supplement/cache files created: none

No registry, triples, paths, questions, KB, code, C1-A manifest, C1-B v1, frozen30, hold7, baseline, or historical result was modified. No API, model, retrieval, generation, runner, validator, experiment, manual scoring, frozen30, hold7, or baseline was run. Stage C1-B was not re-executed. Stage C1-C was not entered.

## 9. File self-identity

Embedding the final raw SHA-256 in the same immutable bytes is circular. The final raw SHA-256 is therefore reported out of band immediately after final write.

Normalized-self reproduction rule: replace the 64 hexadecimal characters immediately following `normalized_self_sha256=` with 64 ASCII `0` characters, preserve all other final UTF-8 bytes exactly, then compute SHA-256.

`normalized_self_sha256=aeb079be09eb6062ebb11321c0cbbe9024fd0fa7db694427f0f2737254150cce`

`actual_final_raw_sha256=reported_out_of_band_after_final_write`

## 10. Readiness

`ready_for_independent_LightRAG_stage_C1_B_excerpt_verification_batch_correction_v2_review_only`
