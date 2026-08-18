# LightRAG Stage C2-B exact-source and excerpt-verification batch v1 plan

## 1. Stage / scope / hard stop

```text
stage=LightRAG_stage_C2_B_exact_source_and_excerpt_verification_batch_v1_plan_only
artifact_type=BOUNDED_NON_EXECUTING_VERIFICATION_BATCH_PLAN
C2_B_execution_authorized=false
network_accessed=false
source_body_accessed=false
source_bytes_saved=false
excerpt_created=false
verification_executed=false
```

This artifact plans one future, separately authorized C2-B batch for the eight frozen C2-A eligible candidates. It does not fetch, open, download, save, cache, parse, or inspect source bodies. It creates no source bytes, excerpt, locator, support result, admission, seal, registry row, or downstream evidence object.

Hard stop: stop after creating and statically checking this plan. Independent review and a separate execution authorization are mandatory before any C2-B action.

## 2. Frozen input gate

The unique output path was absent at entry. All inputs were read only and their stored bytes were rehashed.

### 2.1 Required C2-A inputs

| Frozen input | Required raw SHA-256 | Observed raw SHA-256 | Gate |
|---|---|---|---|
| C2-A discovery/registration manifest v1 | `bc938ace473e1d2f9e92bad1451be2a7757df4a7d50b81a435ed9125828dcb4c` | `bc938ace473e1d2f9e92bad1451be2a7757df4a7d50b81a435ed9125828dcb4c` | MATCH |
| candidate-version and gap-binding correction | `f514c8de829825131cffbfe21416a897b52cd95989d2080d499932bf46240cb4` | `f514c8de829825131cffbfe21416a897b52cd95989d2080d499932bf46240cb4` | MATCH |
| C2-A batch definition v1 | `f443fdb9a0c86f65728ee5a52db2f9d7c7ac9358d2932edf977c4bbf5d0de270` | `f443fdb9a0c86f65728ee5a52db2f9d7c7ac9358d2932edf977c4bbf5d0de270` | MATCH |
| content-access and locator-boundary correction | `f9fdb264c97c00be226227dbcdd25d00a7bf9f942412b0cc973145531d736e96` | `f9fdb264c97c00be226227dbcdd25d00a7bf9f942412b0cc973145531d736e96` | MATCH |

### 2.2 Effective C1-B verification protocol

| Protocol artifact | Observed raw SHA-256 | Effective use |
|---|---|---|
| C1-B excerpt verification batch v1 | `9b9a6de7ced48f01ba061266a077ade95711fa7fcbd53ea926b003798b02ce6e` | source/excerpt canonicalization, minimum quotation, exact locator, scope, polarity, modality, support, version/integrity pattern |
| C1-B minimal correction v2 | `bad80e6ef9561dcd1ae0400806c07115e8c670504c6cd332646898a20877fef0` | effective timezone `Asia/Singapore`; compound polarity must remain component-separated; biomarker observations cannot be promoted to outcome validation |

### 2.3 Effective C0 protocol and amendment chain

| Chain artifact | Observed raw SHA-256 | Gate/effect |
|---|---|---|
| source-admission protocol v1 | `f544381cb765d50b49733583f898a867d5aac73999a56496f9654324aa94a1f6` | MATCH; non-conflicting base rules |
| source-admission correction v2 | `40c6bd13ecbac34fae6b0d9771e81144cde54c13da35113dbed8fc65a47487ce` | MATCH; source/excerpt order and deterministic rights matrix |
| source-admission correction v3 | `fca3a1c28256a09a58eac111ea43ddc9eac2b28f82c4274c4640dcd403bbf9c7` | MATCH; provenance/DAG closure |
| dual-machine amendment drafting plan v1 | `86b78a83574721f61600dc06f1e23a35f4bd8c5c2ca764573739e2a0678c6c89` | MATCH; historical planning parent |
| invalid verification-depth correction v1 | `bb8cbd03e080386c1a0b74e744a6075586f9ef201c8ab20d74a712f754d83feb` | identity matched; `INVALID_NOT_EFFECTIVE` |
| effective verification-depth correction v2 | `0c92d3afdbad764c6521bad9156c0ec90926a9abe401dcf3829cdac46269e96a` | MATCH; effective |
| v1-integrity provenance correction | `3fa2cc3f54e498073f137a00816e1a59361f78aff4661fc9256e8ddfc00f9c0b` | MATCH; effective |
| project-lead decision freeze v1 | `00af02d5a2da55da3a01b04ecaa375dfe4cfca353b07369439c97613fb01482a` | MATCH |
| formal dual-machine amendment v1 | `fe665809ed13437301d3a33175ead5e3e0baa1468131fbcf86ecf8b599e14e8b` | MATCH; machine/human separation, rights witness, version and canonicalization rules |
| formal amendment timezone correction | `32cbb66925ebcaf6b1bc77f54871990ad43af597da22adc21a7db72f6716c978` | MATCH; effective timezone `Asia/Singapore` |

The formal C0 dual-machine pilot's qualification mechanics are not transferred to C2-B. Only its stricter generally applicable controls—exact identity/version, machine/human separation, deterministic rights witness, minimal excerpt, canonical hashes, fail-closed behavior, and no admission implication—are reused.

### 2.4 Current data-state inputs

| Current input | Observed raw SHA-256 | Read-only state |
|---|---|---|
| `aquaculture_triples_v3.tsv` | `17ec4c418d6be4b2454d378dbd6f8beb9882a366def88fbe8c4bc611517b7644` | 25 `needs_review` rows remain unchanged |
| `aquaculture_reasoning_paths_v3.md` | `718934c94db880f80bae9b70543fa249d4a7ebd0d9808a6190ea2e6094700a69` | 6 partial paths remain unchanged |
| `references_v3/source_registry.tsv` | `eed52fd2cd7b67b58cd0bfd961601e7500a9f777b1e8888560fcc3d79ca98fea` | 0 data rows |

```text
frozen_input_gate=PASS
output_absent_at_entry=true
effective_plan_timezone=Asia/Singapore
```

## 3. Frozen candidate set

The future batch may process only these eight identities:

| Order | Candidate | Formal identifier | Effective version |
|---:|---|---|---|
| 1 | `C2A_CAND_0001` | `DOI:10.1016/j.aquaculture.2024.741325` | `VOR` |
| 2 | `C2A_CAND_0002` | `DOI:10.1093/tas/txab223` | `VOR` |
| 3 | `C2A_CAND_0004` | `DOI:10.3390/aquacj5030015` | `VOR` |
| 4 | `C2A_CAND_0005` | `DOI:10.4186/ej.2025.29.1.71` | `VOR` |
| 5 | `C2A_CAND_0007` | `DOI:10.1038/s41598-026-54934-x` | `UNEDITED_EARLY_ACCESS_PUBLISHED_VERSION_PENDING_FINAL_EDITING` |
| 6 | `C2A_CAND_0008` | `DOI:10.1016/j.aiia.2024.04.001` | `VOR` |
| 7 | `C2A_CAND_0009` | `DOI:10.4060/cc5484en; ISBN:978-92-5-137835-9; FAO_CODE:CC5484EN` | `FAO_VOR` |
| 8 | `C2A_CAND_0010` | `DOI:10.4060/cd3785en; ISBN:978-92-5-139497-7; FAO_CODE:CD3785EN` | `FAO_VOR` |

```text
frozen_candidate_count=8
C2A_CAND_0003_included=false
C2A_CAND_0006_included=false
new_candidate_allowed=false
replacement_candidate_allowed=false
```

## 4. Effective gap ledger and T07 shortfall

This plan binds the correction overlay, not the superseded base coverage ledger.

| Gap | Frozen candidates | C2-B interpretation |
|---|---|---|
| `T05` | 0001, 0002, 0004, 0007 | verify exact feeding-behavior/feeding-state evidence families |
| `T07` | none | unresolved shortfall; no candidate, inference, or restored label |
| `T08` | 0009 | verify exact traceability-event/data-element evidence family |
| `T09` | 0005, 0008 | verify exact operational-control/strategy boundary evidence families |
| `T10` | 0002, 0010 | verify exact scope/governance boundary evidence families |
| `QD25` | 0001, 0002, 0004, 0007 | potential crosswalk only |
| `MP06` | 0001, 0002, 0004, 0005, 0007, 0008 | potential crosswalk only |

```text
effective_T07_coverage=0
T07_shortfall_status=UNRESOLVED_NOT_TO_BE_INFERRED
T07_candidate_recovery_allowed=false
QD25_status=POTENTIAL_CROSSWALK_ONLY
MP06_status=POTENTIAL_CROSSWALK_ONLY
```

No C2-B outcome closes a QD25/MP06 crosswalk or changes a triple/path. Such downstream decisions require later, separately authorized stages.

## 5. Carrier and version policy

### 5.1 Exact carrier rule

Each candidate has exactly one official landing page and one planned carrier class. A future executor may follow only the official landing's exact issuer/publisher path to the declared carrier class. Search engines, mirrors, repositories not named by the issuer, cached copies, text-mining APIs, browser caches, supplements, and alternate editions are excluded.

The planned source body must be fetched once without cookies, credentials, environment proxy, cache, automatic content substitution, or silent fallback. Redirects must be recorded and remain within the DOI-to-official-publisher/issuer chain. An unexpected domain, carrier class, identifier, title, version, or content type causes candidate-level `PENDING`.

### 5.2 Version preflight

Before body access, record from the official landing:

```text
candidate_id
formal_identifier
title
effective_version
official_landing_url
selected_carrier_type
selected_carrier_url
published_or_version_date
version_banner
correction_retraction_EOC_links
rights_license_witness
```

Hash the canonical version-preflight block. Body access is forbidden until identity, version, rights-retention permission, carrier class, and integrity-route gates pass.

### 5.3 CAND_0007 special version gate

At C2-B execution start, re-open only the frozen Nature official landing and recheck its version banner before source-byte retrieval.

If it still states an unedited early-access published version pending final editing:

```text
version_gate=PASS_AS_EARLY_ACCESS
version_transition_detected=false
```

If it has become a final edited version, or the early-access banner has disappeared or materially changed:

```text
version_transition_detected=true
execution_for_CAND_0007=STOP
support_status=PENDING
```

The executor must first create a separately reviewed prospective version-transition correction that binds the new version identity and planned source bytes. Silent replacement, same-ID byte substitution, or treating final bytes as the corrected early-access version is forbidden.

## 6. Per-candidate verification plan

All target questions are questions for future exact-body verification, not conclusions.

### 6.1 `C2A_CAND_0001`

| Field | Frozen plan |
|---|---|
| formal ID / version | `10.1016/j.aquaculture.2024.741325` / `VOR` |
| unique official landing | `https://doi.org/10.1016/j.aquaculture.2024.741325` |
| planned official carrier | `FULL_TEXT_HTML`; exact Elsevier VOR article HTML reached from the DOI/publisher landing |
| future source-byte path | `results_v3/min_exec_v1/C2B_exact_source_and_excerpt_verification_batch_v1/source_bytes/C2A_CAND_0001/VOR/source.html` |
| gap binding | primary `T05`; secondary `QD25`, `MP06` as potential crosswalks |
| claim family | RAS salmon feeding-state acoustic observation under feeding versus feed withdrawal |
| verification question | Does the exact body provide direct, locatable observations connecting soundscape measurements with feeding and feed-withdrawal states, under what conditions and scope? |
| system boundary | RAS; Atlantic salmon hint must be body-verified; no pond inference |
| metadata rights expectation | `CC_BY_4.0`; exact official witness and version applicability must be rebound |
| candidate-specific pending rule | feeding/feed-withdrawal wording without direct soundscape-to-state evidence, or no exact locator, cannot be upgraded by adjacent acoustic discussion |

### 6.2 `C2A_CAND_0002`

| Field | Frozen plan |
|---|---|
| formal ID / version | `10.1093/tas/txab223` / `VOR` |
| unique official landing | `https://academic.oup.com/tas/article/doi/10.1093/tas/txab223/6458000` |
| planned official carrier | `FULL_TEXT_HTML`; exact OUP VOR article HTML |
| future source-byte path | `results_v3/min_exec_v1/C2B_exact_source_and_excerpt_verification_batch_v1/source_bytes/C2A_CAND_0002/VOR/source.html` |
| gap binding | primary `T05`; secondary `T10`, `QD25`, `MP06` |
| claim family | RAS pikeperch feeding-behavior response under explicitly bounded turbidity and grow-out scope |
| verification question | Does the exact body directly bind turbidity condition, feeding behavior, stress measures, pikeperch, RAS, and grow-out scope, without extrapolating beyond the study? |
| system boundary | RAS; pikeperch and grow-out scope require exact-body locators |
| metadata rights expectation | `CC_BY_NC_4.0`; this exact enum is not mapped by the formal C0 deterministic mapper |
| candidate-specific pending rule | absent separately authorized rights mapping/confirmation means no persistent source bytes or excerpt and `support_status=PENDING` |

### 6.3 `C2A_CAND_0004`

| Field | Frozen plan |
|---|---|
| formal ID / version | `10.3390/aquacj5030015` / `VOR` |
| unique official landing | `https://www.mdpi.com/2673-9496/5/3/15` |
| planned official carrier | `FULL_TEXT_HTML`; exact MDPI VOR article HTML |
| future source-byte path | `results_v3/min_exec_v1/C2B_exact_source_and_excerpt_verification_batch_v1/source_bytes/C2A_CAND_0004/VOR/source.html` |
| gap binding | primary `T05`; secondary `QD25`, `MP06` |
| claim family | pond fish feeding-behavior analysis for feeding-management review |
| verification question | Does the exact body contain direct, locatable pond feeding-behavior evidence, and what is observation versus model/system proposal? |
| system boundary | pond only if exact body confirms pond study/application scope; no RAS inference |
| metadata rights expectation | `CC_BY_4.0`; exact official witness and applicability must be rebound |
| candidate-specific pending rule | management or model description cannot substitute for measured feeding-behavior evidence |

### 6.4 `C2A_CAND_0005`

| Field | Frozen plan |
|---|---|
| formal ID / version | `10.4186/ej.2025.29.1.71` / `VOR` |
| unique official landing | `https://engj.org/index.php/ej/article/view/4606` |
| planned official carrier | `FULL_TEXT_PDF_OFFICIAL`; exact journal-issued VOR PDF reached from the official landing |
| future source-byte path | `results_v3/min_exec_v1/C2B_exact_source_and_excerpt_verification_batch_v1/source_bytes/C2A_CAND_0005/VOR/source.pdf` |
| gap binding | primary `T09`; secondary `MP06` potential crosswalk |
| claim family | pond water-quality control and feeding-system operational-boundary review |
| verification question | Does the exact source define a locatable control/feeding-system design, monitored variables, decision boundaries, thresholds, or actuation limits, and which parts are proposal versus tested observation? |
| system boundary | pond; no RAS inference |
| metadata rights expectation | custom journal copyright policy; Crossref license absent |
| candidate-specific pending rule | without an exact, applicable, auditable retention basis, body persistence and excerpt retention are denied and status is `PENDING` |

### 6.5 `C2A_CAND_0007`

| Field | Frozen plan |
|---|---|
| formal ID / version | `10.1038/s41598-026-54934-x` / `UNEDITED_EARLY_ACCESS_PUBLISHED_VERSION_PENDING_FINAL_EDITING` |
| unique official landing | `https://www.nature.com/articles/s41598-026-54934-x` |
| planned official carrier | `FULL_TEXT_HTML`; exact Nature published early-access HTML only after Section 5.3 gate |
| future source-byte path | `results_v3/min_exec_v1/C2B_exact_source_and_excerpt_verification_batch_v1/source_bytes/C2A_CAND_0007/UNEDITED_EARLY_ACCESS_PUBLISHED_VERSION_PENDING_FINAL_EDITING/source.html` |
| gap binding | primary `T05`; secondary `QD25`, `MP06` |
| claim family | industrial-RAS fish feeding-behavior quantification |
| verification question | Does the early-access body directly and locatably define feeding-behavior quantification, ground truth/labels, tested conditions, species/system scope, and limitations? |
| system boundary | industrial RAS; species/life stage/time remain unverified until exact-body evidence |
| metadata rights expectation | `CC_BY_4.0`; exact official witness and early-access applicability must be rebound |
| candidate-specific pending rule | any version transition stops this candidate before source-byte retrieval; model accuracy alone cannot substitute for the target evidence family |

### 6.6 `C2A_CAND_0008`

| Field | Frozen plan |
|---|---|
| formal ID / version | `10.1016/j.aiia.2024.04.001` / `VOR` |
| unique official landing | `https://doi.org/10.1016/j.aiia.2024.04.001` |
| planned official carrier | `FULL_TEXT_HTML`; exact Elsevier VOR article HTML reached from DOI/publisher landing |
| future source-byte path | `results_v3/min_exec_v1/C2B_exact_source_and_excerpt_verification_batch_v1/source_bytes/C2A_CAND_0008/VOR/source.html` |
| gap binding | primary `T09`; secondary `MP06` potential crosswalk |
| claim family | factory-RAS intelligent aeration-strategy operational-boundary review |
| verification question | Does the exact body define direct, locatable aeration strategy inputs, outputs, decision/threshold rules, equipment actuation limits, and tested versus simulated conditions? |
| system boundary | factory RAS; no pond inference |
| metadata rights expectation | `CC_BY_NC_ND_4.0`; exact witness maps to internal research only with attribution and minimal unaltered quotation |
| candidate-specific pending rule | generic sensor/model discussion cannot substitute for direct control-boundary evidence; excerpt must remain unaltered |

### 6.7 `C2A_CAND_0009`

| Field | Frozen plan |
|---|---|
| formal ID / version | `10.4060/cc5484en`; `978-92-5-137835-9`; `CC5484EN` / `FAO_VOR` |
| unique official landing | `https://www.fao.org/family-farming/detail/en/c/1640146/` |
| planned official carrier | `FULL_TEXT_PDF_OFFICIAL`; exact FAO-issued report PDF |
| future source-byte path | `results_v3/min_exec_v1/C2B_exact_source_and_excerpt_verification_batch_v1/source_bytes/C2A_CAND_0009/FAO_VOR/source.pdf` |
| gap binding | primary `T08`; no secondary gap |
| claim family | end-to-end traceability events and data-element provenance for aquaculture value chains |
| verification question | Does the exact report directly define locatable critical tracking events, key data elements, provenance roles, and aquaculture applicability? |
| system boundary | system-general aquaculture value-chain boundary; not pond/RAS biological evidence |
| metadata rights expectation | FAO post-2018 policy route suggests `CC_BY_NC_SA_3.0_IGO`, but the work-level Crossref license was absent |
| candidate-specific pending rule | exact work-level license/applicability must be bound before persistence; system-general guidance cannot become a biological/mechanistic claim |

### 6.8 `C2A_CAND_0010`

| Field | Frozen plan |
|---|---|
| formal ID / version | `10.4060/cd3785en`; `978-92-5-139497-7`; `CD3785EN` / `FAO_VOR` |
| unique official landing | `https://www.fao.org/family-farming/detail/en/c/1741568/` |
| planned official carrier | `FULL_TEXT_PDF_OFFICIAL`; exact FAO-issued guideline PDF |
| future source-byte path | `results_v3/min_exec_v1/C2B_exact_source_and_excerpt_verification_batch_v1/source_bytes/C2A_CAND_0010/FAO_VOR/source.pdf` |
| gap binding | primary `T10`; no secondary gap |
| claim family | system-general sustainable-aquaculture scope and governance boundary |
| verification question | Does the exact guideline directly and locatably define scope, uncertainty, governance, implementation boundaries, and human/institutional responsibility relevant to aquaculture? |
| system boundary | system-general authority; not counted as pond or RAS experimental evidence |
| metadata rights expectation | FAO post-2018 policy route suggests `CC_BY_NC_SA_3.0_IGO`, but the work-level Crossref license was absent |
| candidate-specific pending rule | exact work-level license/applicability must be bound; broad sustainability language cannot substitute for a specific scope/governance boundary |

## 7. Source-byte and hash contract

### 7.1 Pre-persistence gate

Before writing any body bytes, the future executor must pass:

```text
official_landing_identity_gate=PASS
formal_identifier_gate=PASS
effective_version_gate=PASS
selected_carrier_type_gate=PASS
official_final_url_gate=PASS
rights_full_text_retention_gate=PASS
integrity_route_gate=PASS
```

Any non-PASS value stops that candidate. Public visibility, open-access badges, a DOI, prior C2-A metadata, or an existing local copy cannot replace the exact rights-retention gate.

### 7.2 Exact-byte persistence

- HTML: save the exact non-rendered response-body bytes from the selected official HTML carrier; do not serialize a browser DOM. Record response content type, character-set declaration, content encoding, redirect chain, ETag, Last-Modified, retrieval time/timezone, and final URL.
- PDF: save the exact response-body bytes from the selected official PDF carrier. Validate PDF signature and record response metadata without rendering or modifying bytes.
- Never normalize line endings, re-encode, OCR, repair, decompress embedded objects, annotate, or overwrite source bytes.
- Use a same-directory temporary file, exclusive creation, file fsync, atomic no-replace rename, directory fsync, and post-write raw-hash/size verification. A pre-existing target is a failed-stop; no overwrite or suffix fallback is allowed.
- No cookies, credentials, environment proxy, browser cache, general downloader, secret, paywall bypass, or alternate mirror is allowed.

### 7.3 Required hashes

For each candidate:

```text
source_raw_sha256=SHA256(exact stored source bytes)
source_size_bytes=exact stored byte count
landing_metadata_raw_sha256=SHA256(canonical version-preflight block)
version_identity_sha256=SHA256(canonical candidate/formal-ID/title/version/landing/final-carrier/source-hash block)
rights_witness_raw_sha256=SHA256(canonical exact-license witness block)
integrity_witness_set_sha256=SHA256(canonical sorted correction/retraction/EOC/supersession witness set)
```

The source-byte manifest must bind this plan's final raw hash, the base C2-A manifest raw hash, correction raw hash, supplemental gap-binding row hash, exact source raw hash, and version identity hash.

## 8. Excerpt and locator contract

### 8.1 Minimum necessary excerpt

1. Start from the frozen claim family and verification question; do not search for a preferred outcome.
2. Retain at most two excerpt units per candidate. One unit is preferred. More than two requires a new reviewed variance plan.
3. Each excerpt is one minimal contiguous passage necessary to assess one claim component: normally one sentence, up to three adjacent sentences only when antecedent, qualifier, method, or comparison context is required.
4. Never stitch noncontiguous text. Separate passages receive separate excerpt IDs and locators.
5. A table/figure/clause excerpt is permitted only when indispensable and rights allow it; retain only the necessary title/label, cells or caption segment, notes, and exact locator. No decorative image or unrelated row/column is retained.
6. Exact excerpts remain in the source language and exact Unicode/whitespace as stored. Translation or Chinese explanation is a separate labeled paraphrase and is excluded from the excerpt hash.
7. For `CC_BY_NC_ND_4.0`, only a minimal unaltered attributed quotation is allowed; no translated excerpt, derivative reproduction, or expanded dissemination.
8. If rights do not allow excerpt retention, record `PENDING` with the rights blocker; do not retain excerpt text or a content-derived hash.

### 8.2 Exact locator

Every retained excerpt must have a reproducible carrier-specific locator:

- HTML: final official URL, heading hierarchy, section name, paragraph ordinal, sentence range, and stable anchor/element ID when present.
- PDF article: final official URL, printed page, PDF page index, section heading, paragraph/table/figure/caption identifier.
- FAO report/guideline: final official URL, chapter/section hierarchy, printed page, PDF page index, table/figure/box/clause identifier where applicable.

The locator must resolve the exact excerpt without relying on search snippets, nearby text, page-search result ordering, or an abstract. If the carrier lacks a reproducible locator mechanism, the candidate is `PENDING`; no approximate locator is accepted.

### 8.3 Excerpt hashes

Each excerpt record must bind:

```text
excerpt_id
candidate_id
exact_source_raw_sha256
version_identity_sha256
excerpt_text_raw_sha256
exact_locator_canonical_sha256
rights_witness_raw_sha256
context_dependency_ids
```

The excerpt text hash covers exact retained UTF-8 bytes only. Locator and context are separately canonicalized and hashed.

## 9. Support / polarity / modality / scope schema

### 9.1 Support status

The closed C2-B support enum reuses effective C1-B semantics:

```text
support_status=
SUPPORTED
|PARTIAL
|NOT_SUPPORTED
|PENDING
```

No new PASS type is defined.

- `SUPPORTED`: the exact official body and locator directly support every material component of the frozen claim family within the recorded scope.
- `PARTIAL`: exact evidence directly supports some but not all material components; supported and unsupported/missing components must be separately listed. Adjacent evidence cannot fill the missing component.
- `NOT_SUPPORTED`: a complete, exact-carrier review establishes that the frozen claim family is absent, contradicted, or materially different. The exact reason and search/read coverage must be recorded; no excerpt is fabricated.
- `PENDING`: identity/version, official carrier, rights, integrity, locator, claim completeness, or access control prevents a valid determination.

Support status is source/claim-family verification only. It is not qualification, human verification, admission, sealing, evidence role, final-core eligibility, KB eligibility, or scientific truth.

### 9.2 Polarity and modality

Required fields:

```text
claim_text_bounded
polarity_components=[target_outcome,direction,comparator,exact_locator]
overall_polarity
modality
directness
limitations
```

Directional components must remain separate. If components differ, `overall_polarity=mixed_compound`; they cannot be collapsed into beneficial, harmful, positive, or negative. Biomarkers, model outputs, simulations, associations, guidance, system descriptions, and direct experiments must retain distinct modality wording. A title's operational wording does not prove an implemented control law or outcome.

### 9.3 Scope

Required scope fields:

```text
species_scope
production_system_scope
life_stage_scope
temporal_scope
geography_or_climate_scope
experimental_or_guidance_scope
scope_evidence_locator_by_field
scope_verified
scope_unknown_fields
scope_conflicts
```

Each verified scope value requires an exact-body locator. `UNKNOWN_NOT_IN_READ_RANGE` or `UNKNOWN_NOT_STATED` remains unknown and cannot be inferred. Pond, RAS, system-general authority, tank, cage, raceway, biofloc, laboratory, and value-chain scopes are not interchangeable.

## 10. Rights and integrity policy

### 10.1 Rights witness

The future executor records official license facts, not a legal conclusion:

```text
rights_determination_method=DETERMINISTIC_POLICY_FROM_OFFICIAL_LICENSE_WITNESS
rights_legal_conclusion=false
not_legal_advice=true
rights_enum_confirmation=UNKNOWN_NOT_RECORDED
```

Effective deterministic mappings reused from the formal C0 amendment:

| Exact official license witness | Operational status | C2-B retention rule |
|---|---|---|
| `CC_BY_4.0` | `permitted_for_internal_research` | exact source bytes and minimal attributed excerpt permitted after all other gates |
| `CC_BY_NC_ND_4.0` | `permitted_for_internal_research` | internal noncommercial bytes; minimal unaltered attributed quotation only |
| `CC_BY_NC_4.0`, `CC_BY_NC_SA_3.0_IGO`, custom, conflicting, absent, version-misaligned, or unrecognized | `UNKNOWN` | fail closed; no persistent body bytes or excerpt without a separately reviewed mapping or authorized HUMAN-ONLY confirmation |

The plan does not resolve the likely rights blockers for 0002, 0005, 0009, or 0010. It records them as execution gates.

### 10.2 Integrity and version

For every candidate, inspect only official metadata and exact source surfaces for:

- correction or corrigendum;
- retraction;
- expression of concern;
- supersession/replacement;
- version/date mismatch;
- linked supplementary correction affecting the target claim.

The executor records the exact official witness URL, title, date, relation type, applicability, and raw/canonical hashes. Absence may be recorded only after the planned official routes are checked. An unclear or conflicting state is `PENDING`, never “none inferred.”

## 11. HUMAN-ONLY boundary

The machine-produced C2-B package must leave these fields exactly:

```text
researcher_verifier_id=UNKNOWN_NOT_RECORDED
evidence_role_decision=UNKNOWN_NOT_RECORDED
rights_enum_confirmation=UNKNOWN_NOT_RECORDED
admission_authority_id=UNKNOWN_NOT_RECORDED
source_custodian_id=UNKNOWN_NOT_RECORDED
final_core_eligibility=UNKNOWN_NOT_RECORDED
```

Additional required boundaries:

```text
machine_package_is_human_verification=false
human_original_source_verified=false
machine_identity_in_human_field_allowed=false
machine_support_implies_admission=false
machine_support_implies_sealing=false
machine_support_implies_final_core=false
```

## 12. Failure and pending rules

### 12.1 Candidate-level fail-closed matrix

| Condition | Required result |
|---|---|
| official carrier unavailable | stop candidate; `support_status=PENDING` |
| identity/title/DOI/formal-ID mismatch | stop candidate; `PENDING`; preserve mismatch witness |
| version changed or cannot be proven | stop candidate; `PENDING`; version-correction path before any new bytes |
| CAND_0007 final edited transition | stop candidate before retrieval; prospective version-transition correction required |
| rights or integrity cannot be exactly bound | no persistent body/excerpt; `PENDING` |
| only abstract, metadata, snippet, index, or non-official copy is obtainable | stop candidate; `PENDING` |
| carrier lacks reproducible locator | stop candidate; `PENDING` |
| complete body review finds no frozen claim family | `NOT_SUPPORTED` with complete-coverage record; no invented excerpt |
| body access/read completeness is uncertain | `PENDING`, not `NOT_SUPPORTED` |
| only adjacent evidence exists | `PARTIAL` or `NOT_SUPPORTED` according to direct target components; no substitution |
| paywall bypass, secret, credential, proxy, broker, browser cache, or candidate-specific infrastructure required | stop candidate; `PENDING` |
| redirect or access leaves frozen official carrier scope | stop candidate; `PENDING` |
| hash, atomic-write, or parent-binding failure | delete only uncommitted temp; preserve audit receipt; `PENDING`; no retry |

### 12.2 Batch behavior

- A candidate failure never opens a new slot, restores 0003/0006, searches for a replacement, or changes another candidate's result.
- No implicit retry, alternate carrier, mirror fallback, or second download is allowed.
- Batch outputs may contain fewer than eight completed verification packages.
- T07 remains unresolved regardless of other results.
- One candidate's `SUPPORTED` result cannot repair another candidate's missing evidence or rights/version gate.

## 13. Prospective output inventory and parent-child hashes

No path in this section is created now.

### 13.1 Per-candidate prospective files

For each frozen candidate:

1. exact source bytes at the candidate-specific path in Section 6, created only after all pre-persistence gates;
2. `results_v3/min_exec_v1/C2B_exact_source_and_excerpt_verification_batch_v1/source_manifests/<candidate_id>_source_manifest_v1.json`;
3. zero to two files at `results_v3/min_exec_v1/C2B_exact_source_and_excerpt_verification_batch_v1/excerpts/<candidate_id>_excerpt_<NN>_v1.txt`;
4. `results_v3/min_exec_v1/C2B_exact_source_and_excerpt_verification_batch_v1/verification_records/<candidate_id>_verification_record_v1.md`.

If a candidate stops before persistent source-byte authorization, only its verification record may be created, containing public bibliographic/landing metadata and the blocker; it must not contain body-derived hashes or text.

### 13.2 Batch prospective files

```text
results_v3/min_exec_v1/C2B_exact_source_and_excerpt_verification_batch_v1/batch_manifest_v1.md
results_v3/min_exec_v1/C2B_exact_source_and_excerpt_verification_batch_v1/file_inventory_v1.tsv
```

### 13.3 Parent-child relation

```text
C2_A_manifest_raw
  + C2_A_correction_raw
  + C2_B_plan_raw
  + candidate_base_row_hash
  + supplemental_gap_binding_row_hash
    -> source_manifest/version_preflight_hash
      -> exact_source_raw_sha256
        -> excerpt_text_raw_sha256 + locator_canonical_sha256
          -> candidate_verification_record_raw_sha256
            -> batch_manifest_raw_sha256
              -> file_inventory_raw_sha256
```

Every child stores exact parent ID, version, path, raw SHA-256, and relevant canonical SHA-256. Missing or changed parents make the child invalid; no child is rewritten in place. A semantic or version change creates a new prospective version after separate authorization.

## 14. Stop conditions

Immediately stop the affected candidate, fail closed, and do not substitute when:

- the official carrier is unavailable;
- version changes or identity is inconsistent;
- rights/integrity cannot be bound;
- the body lacks a reproducible locator;
- the frozen claim family is absent;
- only an abstract, metadata record, snippet, index, mirror, or non-official copy is available;
- access requires paywall bypass, secret, cookie, credential, environment proxy, broker, browser cache, general browser automation, or candidate-specific infrastructure;
- any redirect, carrier, attachment, supplement, API, or URL exceeds the candidate's frozen scope;
- source, version, excerpt, locator, rights, integrity, or parent hash fails;
- two excerpt units are insufficient;
- completion would require inventing T07 coverage, modifying a gap label, or using an adjacent claim.

Stop the whole batch if the plan/frozen-input hash gate fails, the output inventory would exceed the frozen structure, source bytes cannot be isolated from prohibited paths, or any execution attempts to modify existing project data.

## 15. State unchanged

```text
Stage_C_completion_status=NOT_COMPLETE
N_admitted_effective=0
N_sealed=0
source_registry_data_rows=0
candidate_set_size=8
eligible_candidates_effective=8
effective_T07_coverage=0
T07_shortfall_status=UNRESOLVED_NOT_TO_BE_INFERRED
source_bytes_created=0
excerpt_count=0
verification_record_count=0
qualification_created=false
admission_created=false
sealing_created=false
registry_modified=false
triples_modified=false
paths_modified=false
questions_modified=false
tags_modified=false
CAND_0006_Route_A_reopened=false
```

## 16. Prohibited actions

This stage performed and authorizes none of the following:

- network access, source search, landing-page access, body/PDF/HTML access, download, cache, or source-byte retention;
- excerpt creation, exact locator creation, support/polarity/modality/scope judgment, or C2-B execution;
- addition of 0003, 0006, or any new/replacement candidate;
- qualification, admission, sealing, snapshot, registry freeze/write, or final-core assignment;
- KB, triples, paths, questions, tags, code, data, runner, model, API, retrieval, baseline, scoring, or experiment activity;
- CAND_0006 Route A reopening;
- reading or disclosing `.env`, key, token, credential, cookie, `base_url`, secret, browser state, or proxy configuration.

## 17. File changes

```text
created_file_count=1
created_file=results_v3/min_exec_v1/min_exec_v1_stage_C2_B_exact_source_and_excerpt_verification_batch_v1_plan.md
existing_file_modified_count=0
existing_file_deleted_count=0
prospective_output_created_count=0
```

## 18. Identity / readiness

### 18.1 Material Passport

```text
origin_skill=academic-research-suite/experiment-agent
origin_mode=plan
origin_date=2026-07-24T14:33:50+0800
verification_status=UNVERIFIED
version_label=C2B_EXACT_SOURCE_EXCERPT_VERIFICATION_BATCH_PLAN_v1
repro_lock=null
```

Embedding the final whole-file raw SHA-256 inside the same final bytes is circular. The final raw SHA-256 is computed after freeze and reported out of band in the handoff.

Normalized-self reproduction rule: on the unique standalone backticked identity line whose unquoted content starts exactly with `normalized_self_sha256=`, replace its 64 hexadecimal value with 64 ASCII `0` characters, preserve all other final UTF-8 bytes exactly, then compute SHA-256.

`normalized_self_sha256=9ab4539b41436e4816c0ab063dc7e105c01a33ecf167dff2356aa80ff422f6b9`

```text
plan_status=FROZEN_FOR_INDEPENDENT_REVIEW
C2_B_execution_authorized=false
next_stage_execution_authorized=false
readiness=ready_for_independent_LightRAG_stage_C2_B_exact_source_and_excerpt_verification_batch_v1_plan_review_only
```

`ready_for_independent_LightRAG_stage_C2_B_exact_source_and_excerpt_verification_batch_v1_plan_review_only`
