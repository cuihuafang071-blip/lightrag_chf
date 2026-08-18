# LightRAG Stage C2-A evidence-gap-driven source discovery and registration batch v1

## 1. Stage / scope / hard stop

```text
stage=LightRAG_stage_C2_A_evidence_gap_driven_source_discovery_and_registration_batch_v1
artifact_type=BOUNDED_METADATA_LEVEL_SOURCE_DISCOVERY_AND_REGISTRATION_MANIFEST
registration_slot_cap=14
eligible_candidate_cap=8
C2_A=discovery_and_registration
C2_B=exact_source_and_excerpt_verification
C2_C=human_authorized_admission
C2_D=sealing_and_registry_freeze
```

This batch performed metadata-level candidate discovery and registration only. It did not open, read, download, save, cache, or parse any PDF, HTML full-text body, supplement, attachment, report body, or standard body. It did not create excerpts, find claim-bearing sentences, judge support, freeze exact claim locators, verify scope, admit, seal, freeze the source registry, or modify the knowledge base.

Hard stop: eligible candidate 8 was registered in Slot 0010. The eligible cap was therefore reached and Slots 0011–0014 were not opened. No rejected slot was backfilled.

## 2. Frozen input gate

The unique output path was absent at entry. All local inputs were checked read only.

| Frozen input | Required raw SHA-256 | Observed raw SHA-256 | Gate |
|---|---|---|---|
| C2-A batch definition v1 | `f443fdb9a0c86f65728ee5a52db2f9d7c7ac9358d2932edf977c4bbf5d0de270` | `f443fdb9a0c86f65728ee5a52db2f9d7c7ac9358d2932edf977c4bbf5d0de270` | MATCH |
| C2-A content-access and locator-boundary correction | `f9fdb264c97c00be226227dbcdd25d00a7bf9f942412b0cc973145531d736e96` | `f9fdb264c97c00be226227dbcdd25d00a7bf9f942412b0cc973145531d736e96` | MATCH |
| mainline reentry decision v1 | frozen by authority chain | `ffc4bd815aa1cc3cc62ed4fb9d91bd02a1a7d0917d80dcdbaf61d865fd58c8ad` | MATCH |
| mainline decision timezone correction | frozen by authority chain | `6169a01e4164d99d4b1cb07e45723f707f8f41584d6324351c07bd50502aaf8b` | MATCH |
| `aquaculture_triples_v3.tsv` | frozen current bytes | `17ec4c418d6be4b2454d378dbd6f8beb9882a366def88fbe8c4bc611517b7644` | MATCH |
| `aquaculture_reasoning_paths_v3.md` | frozen current bytes | `718934c94db880f80bae9b70543fa249d4a7ebd0d9808a6190ea2e6094700a69` | MATCH |
| `references_v3/source_registry.tsv` | frozen current bytes | `eed52fd2cd7b67b58cd0bfd961601e7500a9f777b1e8888560fcc3d79ca98fea` | MATCH |
| historical C1 discovery manifest | frozen current bytes | `c2cb41dc2d1eff0181dd7d00f6cb5a3900eeafd1369cbf689eee8773323e0378` | MATCH |

```text
frozen_input_gate=PASS
output_absent_at_entry=true
effective_manifest_timezone=Asia/Singapore
manifest_created_time=2026-07-24T13:50:44+0800
```

## 3. Discovery and access boundary record

Permitted routes used were search-engine candidate discovery, Crossref bibliographic metadata, DOI metadata, official publisher/issuer landing-page metadata, official abstracts, and official rights/version/integrity metadata. Crossref requests were metadata-only and used no credential. No model API was called.

Search results occasionally exposed more text than the requested bibliographic/abstract surface. Such over-return was not opened, retained as evidence, quoted, or used for eligibility beyond allowed metadata and official abstract hints.

```text
full_text_body_accessed=false
PDF_downloaded_or_read=false
HTML_full_text_body_accessed=false
supplement_or_attachment_accessed=false
excerpt_created=false
claim_bearing_sentence_search_performed=false
claim_support_status=NOT_ASSESSED_IN_C2_A
exact_claim_locator=UNKNOWN_PENDING_C2B
scope_verified=false
paywall_bypass_used=false
secret_or_credential_read=false
browser_proxy_broker_created_or_used=false
model_API_called=false
```

For all opened candidates, correction/retraction/EOC/supersession observations are metadata-feasibility observations only. `NO_RELATION_RECORDED_AT_METADATA_LEVEL` is not a content-level integrity clearance.

## 4. Hash rules

For each slot, `row_raw_sha256` is SHA-256 over the single canonical JSON line between that slot's markers, encoded as UTF-8 and followed by exactly one LF. Keys are lexicographically sorted, arrays preserve the recorded order, and no whitespace occurs outside JSON strings.

For opened candidate identities, `candidate_identity_raw_sha256` is SHA-256 over:

```text
candidate_id|bare_lowercase_DOI_token|title|year|candidate_version
```

encoded as UTF-8 and followed by one LF. `bare_lowercase_DOI_token` is the DOI value after the `DOI:` prefix and before the first semicolon in `formal_identifier`; no `DOI:` prefix is hashed. Candidate titles in this identity rule are the exact `title` values in the canonical row.

## 5. Ordered slot manifest

### Slot 0001

Outcome: `C2A_ELIGIBLE_FOR_C2B_REVIEW`.

Metadata-level rationale: official Elsevier/Aquaculture identity and landing route; official abstract availability observed; official VOR full-text carriers appear available as structured text and publisher carrier; Crossref records a VOR CC BY 4.0 license and an empty relation map. Title/abstract hints bind Atlantic salmon, RAS tanks, feeding, and feed withdrawal. No body carrier was opened.

<!-- SLOT_ROW_0001_BEGIN -->
{"abstract_availability":"OFFICIAL_ABSTRACT_OBSERVED","author_or_organization":["Gaute A.N. Helberg","Marianna Anichini","Jelena Kolarevic","Bjørn-Steinar Sæther","Chris Noble"],"candidate_id":"C2A_CAND_0001","candidate_identity_raw_sha256":"97787de2401f19bd967e6e7645cd194f30abc5405614c454a03059e193d38360","candidate_version":"VOR","claim_support_status":"NOT_ASSESSED_IN_C2_A","duplicate_or_version_relation":"NO_DUPLICATE_IDENTITY_IN_C1_OR_CURRENT_BATCH; CROSSREF_RELATION_EMPTY","early_gate_reason":"ALL_C2A_METADATA_ELIGIBILITY_GATES_OBSERVED","early_gate_result":"C2A_ELIGIBLE_FOR_C2B_REVIEW","exact_claim_locator":"UNKNOWN_PENDING_C2B","excerpt_created":false,"formal_identifier":"DOI:10.1016/j.aquaculture.2024.741325","full_text_body_accessed":false,"full_text_carrier_presence_type":"APPEARS_AVAILABLE; OFFICIAL_PUBLISHER_STRUCTURED_TEXT_AND_ARTICLE_CARRIER; NOT_OPENED","gap_ids":["T05","T07","T10","QD25","MP06"],"integrity_metadata":"CROSSREF_RELATION_EMPTY; OFFICIAL_METADATA_ROUTE_CHECKABLE; CONTENT_LEVEL_PENDING_C2B","life_stage_scope":{"hint":"not stated in retained title-level hint","status":"UNKNOWN_PENDING_C2B"},"locator_feasibility":"YES; HTML_SECTION_OR_PDF_PAGE_TABLE_FIGURE_MECHANISM_EXPECTED; EXACT_LOCATOR_PENDING_C2B","official_landing_page":"https://doi.org/10.1016/j.aquaculture.2024.741325","production_system_scope":{"hint":"RAS tanks","status":"PROVISIONAL_METADATA_OR_ABSTRACT_SCOPE"},"rights_use_metadata":"CROSSREF_VOR_LICENSE_CC_BY_4.0; RIGHTS_ENUM_CONFIRMATION_HUMAN_ONLY","scope_verified":false,"slot_id":"0001","source_type":"peer_reviewed_primary_research","species_scope":{"hint":"Atlantic salmon (Salmo salar)","status":"PROVISIONAL_METADATA_OR_ABSTRACT_SCOPE"},"temporal_scope":{"hint":"during feeding and feed withdrawal","status":"PROVISIONAL_METADATA_OR_ABSTRACT_SCOPE"},"title":"Soundscape characteristics of RAS tanks holding Atlantic salmon (Salmo salar) during feeding and feed withdrawal","year":2024}
<!-- SLOT_ROW_0001_END -->

`row_raw_sha256=c948cceed73f048b0f160f7df36da5a16a67fed7cfab2883b7f4b658da37222a`

### Slot 0002

Outcome: `C2A_ELIGIBLE_FOR_C2B_REVIEW`.

Metadata-level rationale: official OUP identity, official abstract, VOR carrier and CC BY-NC 4.0 rights metadata are directly observable. Title/abstract hints bind RAS, pikeperch, grow-out, feeding behavior, and stress-related parameters. No body or PDF was opened.

<!-- SLOT_ROW_0002_BEGIN -->
{"abstract_availability":"OFFICIAL_ABSTRACT_OBSERVED","author_or_organization":["Stephan S W Ende","Ekaterina Larceva","Mirko Bögner","Vincent Lugert","Matthew James Slater","Joachim Henjes"],"candidate_id":"C2A_CAND_0002","candidate_identity_raw_sha256":"023755725684cd607bf5cb01165b58c6a79dc609a3cc3e15e02d466cd4e469f3","candidate_version":"VOR","claim_support_status":"NOT_ASSESSED_IN_C2_A","duplicate_or_version_relation":"NO_DUPLICATE_IDENTITY_IN_C1_OR_CURRENT_BATCH; CROSSREF_RELATION_EMPTY","early_gate_reason":"ALL_C2A_METADATA_ELIGIBILITY_GATES_OBSERVED","early_gate_result":"C2A_ELIGIBLE_FOR_C2B_REVIEW","exact_claim_locator":"UNKNOWN_PENDING_C2B","excerpt_created":false,"formal_identifier":"DOI:10.1093/tas/txab223","full_text_body_accessed":false,"full_text_carrier_presence_type":"APPEARS_AVAILABLE; OFFICIAL_OUP_HTML_AND_PDF_VOR; NOT_OPENED","gap_ids":["T05","T07","T10","QD25","MP06"],"integrity_metadata":"CROSSREF_RELATION_EMPTY; OFFICIAL_METADATA_ROUTE_CHECKABLE; CONTENT_LEVEL_PENDING_C2B","life_stage_scope":{"hint":"grow-out","status":"PROVISIONAL_METADATA_OR_ABSTRACT_SCOPE"},"locator_feasibility":"YES; HTML_SECTION_AND_STABLE_PDF_PAGE_TABLE_FIGURE_MECHANISMS; EXACT_LOCATOR_PENDING_C2B","official_landing_page":"https://academic.oup.com/tas/article/doi/10.1093/tas/txab223/6458000","production_system_scope":{"hint":"recirculating aquaculture systems (RAS)","status":"PROVISIONAL_METADATA_OR_ABSTRACT_SCOPE"},"rights_use_metadata":"CROSSREF_VOR_LICENSE_CC_BY_NC_4.0; RIGHTS_ENUM_CONFIRMATION_HUMAN_ONLY","scope_verified":false,"slot_id":"0002","source_type":"peer_reviewed_primary_research","species_scope":{"hint":"pikeperch (Sander lucioperca)","status":"PROVISIONAL_METADATA_OR_ABSTRACT_SCOPE"},"temporal_scope":{"hint":"during grow-out","status":"PROVISIONAL_METADATA_OR_ABSTRACT_SCOPE"},"title":"Low turbidity in recirculating aquaculture systems (RAS) reduces feeding behavior and increases stress-related physiological parameters in pikeperch (Sander lucioperca) during grow-out","year":2021}
<!-- SLOT_ROW_0002_END -->

`row_raw_sha256=39b64ae6e62951c4f8f1f9dd06359f4ae663ef021b37502dae7ef034e9f99c17`

### Slot 0003

Outcome: `C2A_REJECTED_EARLY`.

Metadata-level rationale: the Elsevier identity and RAS/appetite relevance were observable, but Crossref exposed only an Elsevier TDM user license, not explicit reviewable public reuse rights for the VOR. Open visibility was not inferred. The slot is frozen and was not backfilled.

<!-- SLOT_ROW_0003_BEGIN -->
{"abstract_availability":"OFFICIAL_ABSTRACT_OR_METADATA_SUMMARY_OBSERVED","author_or_organization":["Jian Zhao","Wei Jun Bao","Feng Deng Zhang","Zhang Ying Ye","Ying Liu","Ming Wei Shen","Song Ming Zhu"],"candidate_id":"C2A_CAND_0003","candidate_identity_raw_sha256":"9afc6851e5109846f98854abb8301a57838e4fc45aed1010485f292b26041658","candidate_version":"VOR","claim_support_status":"NOT_ASSESSED_IN_C2_A","duplicate_or_version_relation":"NO_DUPLICATE_IDENTITY_IN_C1_OR_CURRENT_BATCH; CROSSREF_RELATION_EMPTY","early_gate_reason":"RIGHTS_USE_EXPLICIT_REVIEWABLE_VOR_EVIDENCE_NOT_OBSERVED; TDM_LICENSE_ONLY; FAIL_CLOSED","early_gate_result":"C2A_REJECTED_EARLY","exact_claim_locator":"UNKNOWN_PENDING_C2B","excerpt_created":false,"formal_identifier":"DOI:10.1016/j.aquaeng.2017.07.008","full_text_body_accessed":false,"full_text_carrier_presence_type":"OFFICIAL_PUBLISHER_STRUCTURED_TEXT_CARRIER_RECORDED; NOT_OPENED","gap_ids":["T05","T09"],"integrity_metadata":"CROSSREF_RELATION_EMPTY; OFFICIAL_METADATA_ROUTE_CHECKABLE; CONTENT_LEVEL_NOT_PERFORMED","life_stage_scope":{"hint":null,"status":"UNKNOWN_PENDING_C2B"},"locator_feasibility":"YES_AT_CARRIER_LEVEL; EXACT_LOCATOR_PENDING_C2B","official_landing_page":"https://doi.org/10.1016/j.aquaeng.2017.07.008","production_system_scope":{"hint":"recirculating aquaculture system","status":"PROVISIONAL_METADATA_OR_ABSTRACT_SCOPE"},"rights_use_metadata":"CROSSREF_TDM_USER_LICENSE_ONLY; PUBLIC_VOR_REUSE_RIGHTS_NOT_CONFIRMED","scope_verified":false,"slot_id":"0003","source_type":"peer_reviewed_primary_research","species_scope":{"hint":"fish; species not retained in title-level hint","status":"PROVISIONAL_METADATA_OR_ABSTRACT_SCOPE"},"temporal_scope":{"hint":null,"status":"UNKNOWN_PENDING_C2B"},"title":"Assessing appetite of the swimming fish based on spontaneous collective behaviors in a recirculating aquaculture system","year":2017}
<!-- SLOT_ROW_0003_END -->

`row_raw_sha256=b291d03fbcf4dd8838e1098068a5ea09a2952650d1a6504b6e0f29b0cc8a5dae`

### Slot 0004

Outcome: `C2A_ELIGIBLE_FOR_C2B_REVIEW`.

Metadata-level rationale: official MDPI identity, abstract, VOR carrier, and CC BY 4.0 rights are observable. Title/abstract hints explicitly bind pond aquaculture, fish feeding management, and feeding-behavior analysis. The title's model reference is a study characteristic only; no model was invoked in this batch.

<!-- SLOT_ROW_0004_BEGIN -->
{"abstract_availability":"OFFICIAL_ABSTRACT_OBSERVED","author_or_organization":["Divas Karimanzira"],"candidate_id":"C2A_CAND_0004","candidate_identity_raw_sha256":"a7f88c57e9115733acc28fc7469f62abace03d0c531e71bcb069f6015483651b","candidate_version":"VOR","claim_support_status":"NOT_ASSESSED_IN_C2_A","duplicate_or_version_relation":"NO_DUPLICATE_IDENTITY_IN_C1_OR_CURRENT_BATCH; CROSSREF_RELATION_EMPTY","early_gate_reason":"ALL_C2A_METADATA_ELIGIBILITY_GATES_OBSERVED","early_gate_result":"C2A_ELIGIBLE_FOR_C2B_REVIEW","exact_claim_locator":"UNKNOWN_PENDING_C2B","excerpt_created":false,"formal_identifier":"DOI:10.3390/aquacj5030015","full_text_body_accessed":false,"full_text_carrier_presence_type":"APPEARS_AVAILABLE; OFFICIAL_MDPI_HTML_AND_PDF_VOR; NOT_OPENED","gap_ids":["T05","T09","T10","QD25","MP06"],"integrity_metadata":"CROSSREF_RELATION_EMPTY; OFFICIAL_METADATA_ROUTE_CHECKABLE; CONTENT_LEVEL_PENDING_C2B","life_stage_scope":{"hint":null,"status":"UNKNOWN_PENDING_C2B"},"locator_feasibility":"YES; HTML_SECTION_AND_PDF_PAGE_TABLE_FIGURE_MECHANISMS; EXACT_LOCATOR_PENDING_C2B","official_landing_page":"https://www.mdpi.com/2673-9496/5/3/15","production_system_scope":{"hint":"pond aquaculture","status":"PROVISIONAL_METADATA_OR_ABSTRACT_SCOPE"},"rights_use_metadata":"CROSSREF_VOR_LICENSE_CC_BY_4.0; RIGHTS_ENUM_CONFIRMATION_HUMAN_ONLY","scope_verified":false,"slot_id":"0004","source_type":"peer_reviewed_primary_research","species_scope":{"hint":"fish; species not stated in retained title-level hint","status":"PROVISIONAL_METADATA_OR_ABSTRACT_SCOPE"},"temporal_scope":{"hint":null,"status":"UNKNOWN_PENDING_C2B"},"title":"Comprehensive Fish Feeding Management in Pond Aquaculture Based on Fish Feeding Behavior Analysis Using a Vision Language Model","year":2025}
<!-- SLOT_ROW_0004_END -->

`row_raw_sha256=01146a5f63b76a3c77f4b1bf2ee9503749dbb62ec320a6df608478a61741323a`

### Slot 0005

Outcome: `C2A_ELIGIBLE_FOR_C2B_REVIEW`.

Metadata-level rationale: the official Engineering Journal landing page supplies identity and abstract metadata, and an official full-text carrier appears present without requiring a credential or bypass. The journal's official copyright policy provides a reviewable rights route, while Crossref records no license; final project rights enum remains HUMAN-ONLY. Search-result over-return beyond abstract-level metadata was ignored and not used.

<!-- SLOT_ROW_0005_BEGIN -->
{"abstract_availability":"OFFICIAL_JOURNAL_ABSTRACT_OBSERVED","author_or_organization":["Kritsada Puangsuwan","Siriwan Kajornkasirat","Jaruphat Wongpanich","Tanakorn Inthasuth","Sahapong Somwong"],"candidate_id":"C2A_CAND_0005","candidate_identity_raw_sha256":"c3e23d68c0a0dbb670eee53950ae0cc8376ba96529d1e62df158d96d90752595","candidate_version":"VOR","claim_support_status":"NOT_ASSESSED_IN_C2_A","duplicate_or_version_relation":"NO_DUPLICATE_IDENTITY_IN_C1_OR_CURRENT_BATCH; CROSSREF_RELATION_EMPTY","early_gate_reason":"ALL_C2A_METADATA_ELIGIBILITY_GATES_OBSERVED; EXACT_RIGHTS_ENUM_PENDING_HUMAN","early_gate_result":"C2A_ELIGIBLE_FOR_C2B_REVIEW","exact_claim_locator":"UNKNOWN_PENDING_C2B","excerpt_created":false,"formal_identifier":"DOI:10.4186/ej.2025.29.1.71","full_text_body_accessed":false,"full_text_carrier_presence_type":"APPEARS_AVAILABLE; OFFICIAL_JOURNAL_ARTICLE_OR_PDF_CARRIER; NOT_OPENED","gap_ids":["T07","T09","T10","MP06"],"integrity_metadata":"CROSSREF_RELATION_EMPTY; OFFICIAL_JOURNAL_METADATA_ROUTE_CHECKABLE; CONTENT_LEVEL_PENDING_C2B","life_stage_scope":{"hint":null,"status":"UNKNOWN_PENDING_C2B"},"locator_feasibility":"YES; JOURNAL_ARTICLE_WITH_STABLE_PDF_PAGE_OR_NUMBERED_STRUCTURE; EXACT_LOCATOR_PENDING_C2B","official_landing_page":"https://engj.org/index.php/ej/article/view/4606","production_system_scope":{"hint":"aquaculture pond","status":"PROVISIONAL_METADATA_OR_ABSTRACT_SCOPE"},"rights_use_metadata":"OFFICIAL_JOURNAL_COPYRIGHT_POLICY_OBSERVED; CROSSREF_LICENSE_NULL; FINAL_RIGHTS_ENUM_UNKNOWN_NOT_RECORDED","scope_verified":false,"slot_id":"0005","source_type":"peer_reviewed_primary_research","species_scope":{"hint":null,"status":"UNKNOWN_PENDING_C2B"},"temporal_scope":{"hint":null,"status":"UNKNOWN_PENDING_C2B"},"title":"Water Quality Control and Aquaculture Pond Feeding System with Internet of Things Technology","year":2025}
<!-- SLOT_ROW_0005_END -->

`row_raw_sha256=5a344685b8b72b6198b00ad1e84235c961c5129cc1784acfc2b20258f3a27bcd`

### Slot 0006

Outcome: `C2A_REJECTED_EARLY`.

Metadata-level rationale: the official journal landing route and pond/automatic-feeding title relevance were observable, but the DOI was not resolvable in Crossref during this batch and explicit rights/use metadata was not confirmed at the allowed surface. No source-specific infrastructure or body access was attempted. The slot is frozen and was not backfilled.

<!-- SLOT_ROW_0006_BEGIN -->
{"abstract_availability":"OFFICIAL_JOURNAL_ABSTRACT_OR_METADATA_SUMMARY_OBSERVED","author_or_organization":["Tang Rong","Shen Yi","Xu Peng","Yang Jiapeng","Liu Yabing","Liu Xingguo"],"candidate_id":"C2A_CAND_0006","candidate_identity_raw_sha256":"8856879e958bd5b811053dc56b54f7e297f5c94905850171bc2706174ae7633d","candidate_version":"VOR_UNCONFIRMED","claim_support_status":"NOT_ASSESSED_IN_C2_A","duplicate_or_version_relation":"NO_DUPLICATE_IDENTITY_IN_C1_OR_CURRENT_BATCH","early_gate_reason":"FORMAL_ID_NOT_CROSSREF_RESOLVABLE_DURING_BATCH_AND_RIGHTS_USE_METADATA_UNCONFIRMED; FAIL_CLOSED","early_gate_result":"C2A_REJECTED_EARLY","exact_claim_locator":"UNKNOWN_PENDING_C2B","excerpt_created":false,"formal_identifier":"DOI:10.11975/j.issn.1002-6819.2021.09.033","full_text_body_accessed":false,"full_text_carrier_presence_type":"OFFICIAL_JOURNAL_CARRIER_APPEARS_PRESENT; NOT_OPENED","gap_ids":["T05","T09"],"integrity_metadata":"OFFICIAL_METADATA_ROUTE_PRESENT; VERSION_AND_CONTENT_LEVEL_INTEGRITY_NOT_CONFIRMED","life_stage_scope":{"hint":null,"status":"UNKNOWN_PENDING_C2B"},"locator_feasibility":"APPEARS_FEASIBLE_AT_JOURNAL_CARRIER_LEVEL; EXACT_LOCATOR_PENDING_C2B","official_landing_page":"https://www.aeeisp.com/nygcxb/en/article/doi/10.11975/j.issn.1002-6819.2021.09.033","production_system_scope":{"hint":"pond aquaculture","status":"PROVISIONAL_METADATA_OR_ABSTRACT_SCOPE"},"rights_use_metadata":"NOT_CONFIRMED_AT_ALLOWED_METADATA_SURFACE","scope_verified":false,"slot_id":"0006","source_type":"peer_reviewed_primary_research","species_scope":{"hint":null,"status":"UNKNOWN_PENDING_C2B"},"temporal_scope":{"hint":null,"status":"UNKNOWN_PENDING_C2B"},"title":"Design and application of the automatic precision feeding system of pond aquaculture","year":2021}
<!-- SLOT_ROW_0006_END -->

`row_raw_sha256=0013f71d62ab4cecc741a694aed7ae942afe48d9a7fd9e3f52247fc3bede003d`

### Slot 0007

Outcome: `C2A_ELIGIBLE_FOR_C2B_REVIEW`.

Metadata-level rationale: official Springer Nature identity, abstract, HTML VOR carrier, and CC BY 4.0 rights are observable. Title/abstract hints explicitly bind fish feeding behavior to industrial RAS. No body page was opened.

<!-- SLOT_ROW_0007_BEGIN -->
{"abstract_availability":"OFFICIAL_ABSTRACT_OBSERVED","author_or_organization":["Changrui Hu","Ziquan Feng","Yuanhang Li","Juan Chen","Shanzhou Wei","Xin Guo","Zemin Zhang"],"candidate_id":"C2A_CAND_0007","candidate_identity_raw_sha256":"546a0f813b8d12efc7f6bf4e827c0944824e695a8c53489431c16d29188bd29f","candidate_version":"VOR","claim_support_status":"NOT_ASSESSED_IN_C2_A","duplicate_or_version_relation":"NO_DUPLICATE_IDENTITY_IN_C1_OR_CURRENT_BATCH; CROSSREF_RELATION_EMPTY","early_gate_reason":"ALL_C2A_METADATA_ELIGIBILITY_GATES_OBSERVED","early_gate_result":"C2A_ELIGIBLE_FOR_C2B_REVIEW","exact_claim_locator":"UNKNOWN_PENDING_C2B","excerpt_created":false,"formal_identifier":"DOI:10.1038/s41598-026-54934-x","full_text_body_accessed":false,"full_text_carrier_presence_type":"APPEARS_AVAILABLE; OFFICIAL_SPRINGER_NATURE_HTML_VOR; NOT_OPENED","gap_ids":["T05","T10","QD25","MP06"],"integrity_metadata":"CROSSREF_RELATION_EMPTY; OFFICIAL_METADATA_ROUTE_CHECKABLE; CONTENT_LEVEL_PENDING_C2B","life_stage_scope":{"hint":null,"status":"UNKNOWN_PENDING_C2B"},"locator_feasibility":"YES; HTML_SECTION_AND_STABLE_ARTICLE_STRUCTURE; EXACT_LOCATOR_PENDING_C2B","official_landing_page":"https://www.nature.com/articles/s41598-026-54934-x","production_system_scope":{"hint":"industrial recirculating aquaculture systems","status":"PROVISIONAL_METADATA_OR_ABSTRACT_SCOPE"},"rights_use_metadata":"CROSSREF_CC_BY_4.0_FOR_VOR_OR_ACCEPTED_MANUSCRIPT_METADATA; RIGHTS_ENUM_CONFIRMATION_HUMAN_ONLY","scope_verified":false,"slot_id":"0007","source_type":"peer_reviewed_primary_research","species_scope":{"hint":"fish; species not stated in retained title-level hint","status":"PROVISIONAL_METADATA_OR_ABSTRACT_SCOPE"},"temporal_scope":{"hint":null,"status":"UNKNOWN_PENDING_C2B"},"title":"A vision-based framework for quantifying fish feeding behavior in industrial recirculating aquaculture systems","year":2026}
<!-- SLOT_ROW_0007_END -->

`row_raw_sha256=be68bb578bbd981599eec99e47273bb31a74ca43686c20525533ecc7df1bba41`

### Slot 0008

Outcome: `C2A_ELIGIBLE_FOR_C2B_REVIEW`.

Metadata-level rationale: official Elsevier identity, abstract metadata, VOR structured-text carrier, and CC BY-NC-ND 4.0 rights are observable. Title/abstract hints bind intelligent aeration strategy to factory RAS and therefore the T09 operational-boundary gap; no safety or efficacy conclusion was inferred.

<!-- SLOT_ROW_0008_BEGIN -->
{"abstract_availability":"OFFICIAL_ABSTRACT_OBSERVED","author_or_organization":["Junchao Yang","Yuting Zhou","Zhiwei Guo","Yueming Zhou","Yu Shen"],"candidate_id":"C2A_CAND_0008","candidate_identity_raw_sha256":"a926adad1ef5533711d2d5d41bba3b4b65829d50ec4cc0e546c09b939e544791","candidate_version":"VOR","claim_support_status":"NOT_ASSESSED_IN_C2_A","duplicate_or_version_relation":"NO_DUPLICATE_IDENTITY_IN_C1_OR_CURRENT_BATCH; CROSSREF_RELATION_EMPTY","early_gate_reason":"ALL_C2A_METADATA_ELIGIBILITY_GATES_OBSERVED","early_gate_result":"C2A_ELIGIBLE_FOR_C2B_REVIEW","exact_claim_locator":"UNKNOWN_PENDING_C2B","excerpt_created":false,"formal_identifier":"DOI:10.1016/j.aiia.2024.04.001","full_text_body_accessed":false,"full_text_carrier_presence_type":"APPEARS_AVAILABLE; OFFICIAL_PUBLISHER_STRUCTURED_TEXT_AND_ARTICLE_CARRIER; NOT_OPENED","gap_ids":["T07","T09","T10","MP06"],"integrity_metadata":"CROSSREF_RELATION_EMPTY; OFFICIAL_METADATA_ROUTE_CHECKABLE; CONTENT_LEVEL_PENDING_C2B","life_stage_scope":{"hint":null,"status":"UNKNOWN_PENDING_C2B"},"locator_feasibility":"YES; HTML_SECTION_OR_PDF_PAGE_TABLE_FIGURE_MECHANISM_EXPECTED; EXACT_LOCATOR_PENDING_C2B","official_landing_page":"https://doi.org/10.1016/j.aiia.2024.04.001","production_system_scope":{"hint":"factory recirculating aquaculture systems","status":"PROVISIONAL_METADATA_OR_ABSTRACT_SCOPE"},"rights_use_metadata":"CROSSREF_VOR_LICENSE_CC_BY_NC_ND_4.0; RIGHTS_ENUM_CONFIRMATION_HUMAN_ONLY","scope_verified":false,"slot_id":"0008","source_type":"peer_reviewed_primary_research","species_scope":{"hint":null,"status":"UNKNOWN_PENDING_C2B"},"temporal_scope":{"hint":null,"status":"UNKNOWN_PENDING_C2B"},"title":"Deep learning-based intelligent precise aeration strategy for factory recirculating aquaculture systems","year":2024}
<!-- SLOT_ROW_0008_END -->

`row_raw_sha256=8237f7dd7d01cbad5e9a24675637c5a06c0f066e20de2fff253b06fe37f510e6`

### Slot 0009

Outcome: `C2A_ELIGIBLE_FOR_C2B_REVIEW`.

Metadata-level rationale: FAO official identity, DOI, ISBN, publication landing page, summary, and official PDF carrier presence are observable. The carrier was not opened. FAO's official post-2018 publication policy supplies a reviewable CC BY-NC-SA 3.0 IGO rights route, while the work-level Crossref license field is null; exact content-level license and final project rights enum remain pending. This candidate has a bounded system-general T08/T10 traceability role and is not counted as pond or RAS coverage.

<!-- SLOT_ROW_0009_BEGIN -->
{"abstract_availability":"OFFICIAL_FAO_METADATA_SUMMARY_OBSERVED","author_or_organization":["F. Blaha","A. Vincent","Y. Piedrahita","Food and Agriculture Organization of the United Nations"],"candidate_id":"C2A_CAND_0009","candidate_identity_raw_sha256":"7192e96567fa283e48ca2b722e84d4f51020b0c9127ebcb216e0810632c5d86a","candidate_version":"FAO_VOR","claim_support_status":"NOT_ASSESSED_IN_C2_A","duplicate_or_version_relation":"NO_DUPLICATE_IDENTITY_IN_C1_OR_CURRENT_BATCH; CROSSREF_RELATION_EMPTY","early_gate_reason":"ALL_C2A_METADATA_ELIGIBILITY_GATES_OBSERVED; EXACT_WORK_LEVEL_LICENSE_PENDING_C2B_AND_HUMAN_ENUM","early_gate_result":"C2A_ELIGIBLE_FOR_C2B_REVIEW","exact_claim_locator":"UNKNOWN_PENDING_C2B","excerpt_created":false,"formal_identifier":"DOI:10.4060/cc5484en; ISBN:978-92-5-137835-9; FAO_CODE:CC5484EN","full_text_body_accessed":false,"full_text_carrier_presence_type":"APPEARS_AVAILABLE; OFFICIAL_FAO_PDF_REPORT; NOT_OPENED","gap_ids":["T08","T10"],"integrity_metadata":"CROSSREF_RELATION_EMPTY; FAO_OFFICIAL_METADATA_ROUTE_CHECKABLE; CONTENT_LEVEL_PENDING_C2B","life_stage_scope":{"hint":null,"status":"UNKNOWN_PENDING_C2B"},"locator_feasibility":"YES; REPORT_CHAPTER_AND_STABLE_PAGE_MECHANISMS; EXACT_LOCATOR_PENDING_C2B","official_landing_page":"https://www.fao.org/family-farming/detail/en/c/1640146/","production_system_scope":{"hint":"aquaculture value chains; system-general boundary role only","status":"PROVISIONAL_METADATA_OR_ABSTRACT_SCOPE"},"rights_use_metadata":"FAO_POST_2018_PUBLICATION_POLICY_ROUTE_CC_BY_NC_SA_3.0_IGO; WORK_LEVEL_CROSSREF_LICENSE_NULL; EXACT_CONFIRMATION_PENDING_C2B_AND_HUMAN","scope_verified":false,"slot_id":"0009","source_type":"FAO_government_or_official_authority","species_scope":{"hint":"capture fisheries and aquaculture value chains; no species-specific scope retained","status":"PROVISIONAL_METADATA_OR_ABSTRACT_SCOPE"},"temporal_scope":{"hint":null,"status":"UNKNOWN_PENDING_C2B"},"title":"Guidance document: Advancing end-to-end traceability","year":2023}
<!-- SLOT_ROW_0009_END -->

`row_raw_sha256=f4c5939b874a9eb9f1d04ab65be49d73fb04582efcc7cc1edca197414e17b7a7`

### Slot 0010

Outcome: `C2A_ELIGIBLE_FOR_C2B_REVIEW`.

Metadata-level rationale: FAO official identity, DOI, ISBN, publication landing page, summary, and full-text carrier presence are observable. The carrier was not opened. FAO's official post-2018 publication policy supplies a reviewable rights route; the work-level Crossref license field is null and exact content-level confirmation remains pending. This is a bounded system-general T08/T09/T10 authority candidate. Registration of this row reached `eligible_candidates=8`.

<!-- SLOT_ROW_0010_BEGIN -->
{"abstract_availability":"OFFICIAL_FAO_METADATA_SUMMARY_OBSERVED","author_or_organization":["Food and Agriculture Organization of the United Nations"],"candidate_id":"C2A_CAND_0010","candidate_identity_raw_sha256":"76bb74af0df5858c63053457a571a5094c47e71258c5d2716a942ced7471c0a2","candidate_version":"FAO_VOR","claim_support_status":"NOT_ASSESSED_IN_C2_A","duplicate_or_version_relation":"NO_DUPLICATE_IDENTITY_IN_C1_OR_CURRENT_BATCH; CROSSREF_RELATION_EMPTY","early_gate_reason":"ALL_C2A_METADATA_ELIGIBILITY_GATES_OBSERVED; EXACT_WORK_LEVEL_LICENSE_PENDING_C2B_AND_HUMAN_ENUM; ELIGIBLE_CAP_REACHED","early_gate_result":"C2A_ELIGIBLE_FOR_C2B_REVIEW","exact_claim_locator":"UNKNOWN_PENDING_C2B","excerpt_created":false,"formal_identifier":"DOI:10.4060/cd3785en; ISBN:978-92-5-139497-7; FAO_CODE:CD3785EN","full_text_body_accessed":false,"full_text_carrier_presence_type":"APPEARS_AVAILABLE; OFFICIAL_FAO_REPORT_OR_GUIDELINE_CARRIER; NOT_OPENED","gap_ids":["T08","T09","T10"],"integrity_metadata":"CROSSREF_RELATION_EMPTY; FAO_OFFICIAL_METADATA_AND_SUBCOMMITTEE_DOCUMENT_ROUTES_CHECKABLE; CONTENT_LEVEL_PENDING_C2B","life_stage_scope":{"hint":null,"status":"UNKNOWN_PENDING_C2B"},"locator_feasibility":"YES; GUIDELINE_CHAPTER_AND_STABLE_PAGE_MECHANISMS; EXACT_LOCATOR_PENDING_C2B","official_landing_page":"https://www.fao.org/family-farming/detail/en/c/1741568/","production_system_scope":{"hint":"sustainable aquaculture; system-general boundary role only","status":"PROVISIONAL_METADATA_OR_ABSTRACT_SCOPE"},"rights_use_metadata":"FAO_POST_2018_PUBLICATION_POLICY_ROUTE_CC_BY_NC_SA_3.0_IGO; WORK_LEVEL_CROSSREF_LICENSE_NULL; EXACT_CONFIRMATION_PENDING_C2B_AND_HUMAN","scope_verified":false,"slot_id":"0010","source_type":"FAO_government_or_official_authority","species_scope":{"hint":null,"status":"UNKNOWN_PENDING_C2B"},"temporal_scope":{"hint":null,"status":"UNKNOWN_PENDING_C2B"},"title":"Guidelines for sustainable aquaculture","year":2025}
<!-- SLOT_ROW_0010_END -->

`row_raw_sha256=fa75c60a9c868491881f9c182cd2d9f4b8506b19817eab96aac81dca6240b490`

### Slots 0011–0014

The eligible cap was already reached by Slot 0010. These slots were not opened, no discovery query was assigned to them, and no candidate identity exists.

<!-- SLOT_ROW_0011_BEGIN -->
{"candidate_id":null,"early_gate_reason":"ELIGIBLE_CANDIDATE_CAP_8_REACHED_AT_SLOT_0010","early_gate_result":"C2A_NOT_OPENED_CAP_REACHED","slot_id":"0011"}
<!-- SLOT_ROW_0011_END -->

`row_raw_sha256=e13fd87884aa33334a5af7300a5b9dab5106c6da6e01001fa50412090acafa27`

<!-- SLOT_ROW_0012_BEGIN -->
{"candidate_id":null,"early_gate_reason":"ELIGIBLE_CANDIDATE_CAP_8_REACHED_AT_SLOT_0010","early_gate_result":"C2A_NOT_OPENED_CAP_REACHED","slot_id":"0012"}
<!-- SLOT_ROW_0012_END -->

`row_raw_sha256=302bf169c90dc34fb36dd79eb550728338b4eae47161f13ff76a4e5139bc911f`

<!-- SLOT_ROW_0013_BEGIN -->
{"candidate_id":null,"early_gate_reason":"ELIGIBLE_CANDIDATE_CAP_8_REACHED_AT_SLOT_0010","early_gate_result":"C2A_NOT_OPENED_CAP_REACHED","slot_id":"0013"}
<!-- SLOT_ROW_0013_END -->

`row_raw_sha256=0a32865d78c8c4bb28fbaad8c3fc8d96e514912cf41a9fd13c5d769de0c44f0b`

<!-- SLOT_ROW_0014_BEGIN -->
{"candidate_id":null,"early_gate_reason":"ELIGIBLE_CANDIDATE_CAP_8_REACHED_AT_SLOT_0010","early_gate_result":"C2A_NOT_OPENED_CAP_REACHED","slot_id":"0014"}
<!-- SLOT_ROW_0014_END -->

`row_raw_sha256=9080978707447542bed7bd500f4a75fcd7d2e0a0094f5721da810b79213ca250`

## 6. Counts and stop result

```text
registration_slot_cap=14
eligible_candidate_cap=8
opened_slots=10
eligible_candidates=8
rejected_early_slots=2
unfilled_no_eligible_discovery_slots=0
not_opened_cap_reached_slots=4
total_ordered_slots=14
rejected_slot_backfill_count=0
extra_slot_count=0
stop_condition=eligible_candidates_8
governance_cost_exceeds_gap_benefit=false
compliant_direct_source_route_unavailable=false
prohibited_infrastructure_dependency_detected=false
```

Count reconciliation: `8 + 2 + 0 + 4 = 14`. Opened-slot reconciliation: `8 + 2 = 10`.

## 7. Gap and system coverage ledger

Coverage means only metadata-level candidate binding for later C2-B review. It is not support, verification, admission, or gap closure.

| Gap/system | Eligible candidates | Count | C2-A closure state |
|---|---|---:|---|
| `T05` | 0001, 0002, 0004, 0007 | 4 | METADATA_CANDIDATES_REGISTERED |
| `T07` | 0001, 0002, 0005, 0008 | 4 | METADATA_CANDIDATES_REGISTERED |
| `T08` | 0009, 0010 | 2 | METADATA_CANDIDATES_REGISTERED |
| `T09` | 0004, 0005, 0008, 0010 | 4 | METADATA_CANDIDATES_REGISTERED |
| `T10` | 0001, 0002, 0004, 0005, 0007, 0008, 0009, 0010 | 8 | METADATA_CANDIDATES_REGISTERED |
| `QD25` | 0001, 0002, 0004, 0007 | 4 | POTENTIAL_CROSSWALK_ONLY |
| `MP06` | 0001, 0002, 0004, 0005, 0007, 0008 | 6 | POTENTIAL_MISSING_EDGE_CROSSWALK_ONLY |
| pond | 0004, 0005 | 2 | EXPLICIT_METADATA_OR_ABSTRACT_HINT_PRESENT |
| RAS | 0001, 0002, 0007, 0008 | 4 | EXPLICIT_METADATA_OR_ABSTRACT_HINT_PRESENT |
| system-general boundary | 0009, 0010 | 2 | NOT_COUNTED_AS_POND_OR_RAS |

<!-- COVERAGE_LEDGER_BEGIN -->
{"MP06":["0001","0002","0004","0005","0007","0008"],"QD25":["0001","0002","0004","0007"],"RAS":["0001","0002","0007","0008"],"T05":["0001","0002","0004","0007"],"T07":["0001","0002","0005","0008"],"T08":["0009","0010"],"T09":["0004","0005","0008","0010"],"T10":["0001","0002","0004","0005","0007","0008","0009","0010"],"pond":["0004","0005"],"system_general_boundary":["0009","0010"]}
<!-- COVERAGE_LEDGER_END -->

`coverage_ledger_raw_sha256=f36fa2740d7a98c884c623c0065efae24ade156218d7e7b85bdc903804fa114c`

The 25 needs-review triples and six partial paths remain unchanged. Candidate binding above does not verify, promote, retire, or complete any triple or path.

## 8. HUMAN-ONLY fields

The following values apply uniformly to every opened candidate:

```text
researcher_verifier_id=UNKNOWN_NOT_RECORDED
evidence_role_decision=UNKNOWN_NOT_RECORDED
admission_authority_id=UNKNOWN_NOT_RECORDED
source_custodian_id=UNKNOWN_NOT_RECORDED
rights_enum_confirmation=UNKNOWN_NOT_RECORDED
final_core_eligibility=UNKNOWN_NOT_RECORDED
```

No human identity or authority conclusion was inferred.

## 9. C2-A / C2-B boundary and state

For every opened candidate:

```text
exact_claim_locator=UNKNOWN_PENDING_C2B
scope_verified=false
claim_support_status=NOT_ASSESSED_IN_C2_A
excerpt_created=false
full_text_body_accessed=false
```

Only C2-B may access exact official source bytes/body content, create excerpts, identify claim carriers, freeze exact locators, assess polarity/modality/support, verify scope, and create an exact-source/excerpt verification package. This manifest is not a C2-B authorization.

```text
C2B_execution_authorized=false
qualification_created=false
admission_created=false
sealing_created=false
source_registry_modified=false
triples_modified=false
paths_modified=false
questions_modified=false
tags_modified=false
Stage_C_completion_status=NOT_COMPLETE
N_admitted_effective=0
N_sealed=0
source_registry_data_rows=0
CAND_0006=SOURCE_PENDING_C
CAND_0006_Route_A_reopened=false
```

## 10. Prohibited actions record

No existing file was modified or deleted. No source file, registry, KB, question, triple, path, tag, runner, experiment, model, admission, seal, snapshot, CAND_0006 Route A module, access log, secret, `.env`, key, token, `base_url`, credential, cookie, or browser state was read beyond the expressly allowed local frozen inputs and metadata routes, or changed.

No PDF or HTML full-text body was opened, downloaded, read, saved, cached, or parsed. No excerpt, quotation, table, figure, clause, claim-bearing sentence, support judgment, exact claim locator, or verified scope was produced.

## 11. Created / modified file inventory

```text
created_file_count=1
created_file=results_v3/min_exec_v1/min_exec_v1_stage_C2_A_evidence_gap_driven_source_discovery_and_registration_batch_v1.md
existing_file_modified_count=0
existing_file_deleted_count=0
formal_source_registry_write_count=0
```

## 12. Manifest identities

The canonical manifest payload is the ordered concatenation of the 14 canonical slot JSON lines, each with its LF, followed by the canonical coverage-ledger JSON line and its LF. Its raw SHA-256 is:

`canonical_manifest_payload_raw_sha256=ae6a992826b1db580fedbbb5b79a1a3cd2a8578a12a8905c481d3b45feef6558`

Embedding the final whole-file raw SHA-256 inside the same final bytes is circular. The final whole-file raw SHA-256 is therefore computed after freeze and reported out of band in the handoff.

Normalized-self reproduction rule: on the unique standalone backticked identity line whose unquoted content starts exactly with `normalized_self_sha256=`, replace its 64 hexadecimal value with 64 ASCII `0` characters, preserve all other final UTF-8 bytes exactly, then compute SHA-256.

`normalized_self_sha256=af1d469a75a931384182181d724567bc3741f164f499b8549a25656a6f71a068`

## 13. Identity / readiness

```text
batch_status=FROZEN_FOR_INDEPENDENT_REVIEW
next_stage_execution_authorized=false
readiness=ready_for_independent_LightRAG_stage_C2_A_evidence_gap_driven_source_discovery_and_registration_batch_v1_review_only
```

`ready_for_independent_LightRAG_stage_C2_A_evidence_gap_driven_source_discovery_and_registration_batch_v1_review_only`
