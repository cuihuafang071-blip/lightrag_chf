# Reviewer-Visible Candidate Identity Projection — C1A_CAND_0006 v1

## 1. Projection identity and boundary

```text
projection_id=DMSV_PROJ_C1A_CAND_0006_IDENTITY@v1
projection_schema_id=DMSV_CANDIDATE_IDENTITY_PROJECTION_SCHEMA@v1
projection_purpose=BLIND_REVIEW_IDENTITY_BINDING_ONLY
candidate_count=1
source_finding_content_included=false
```

This file is an independently materialized identity projection. It contains no prior access result, excerpt, locator, scope finding, polarity, modality, rights finding, evidence role, correction/retraction conclusion, or source-review outcome.

## 2. Source binding and field projection

```text
source_artifact_id=C1_A_CANDIDATE_DISCOVERY_AND_REGISTRATION_BATCH@v1
source_artifact_raw_sha256=c2cb41dc2d1eff0181dd7d00f6cb5a3900eeafd1369cbf689eee8773323e0378
source_candidate_record_id=C1A_CAND_0006@VOR_2022
source_candidate_identity_record_sha256=c730d1376acaaa6356536402beeb18a29e47d3db4784a1e4a5710c3dd1e09bdb
source_candidate_version_binding_hash=85f93f26be2dc565a6edd352841b44efedc31c6bc38b70aae7edaf8926562717
selected_field_paths=[candidate_id,candidate_version,title,authors,year,journal_or_institution,locator]
excluded_field_paths=[source_candidate_record.* EXCEPT selected_field_paths]
```

The complete C1-A source artifact is not reviewer-visible and must remain in the pre-review manifest excluded set.

## 3. Canonical reviewer-visible projection

Canonicalization: UTF-8, LF, exact key order below, one LF after every line including the last.

<!-- BEGIN_PROJECTION_CANONICAL -->
```text
projection_id=DMSV_PROJ_C1A_CAND_0006_IDENTITY@v1
projection_schema_id=DMSV_CANDIDATE_IDENTITY_PROJECTION_SCHEMA@v1
candidate_id=C1A_CAND_0006
candidate_version=VOR_2022
title=Effects of low-light stress on aquacultural water quality and disease resistance in Nile tilapia
authors=Bingliang Qu; Hui Zhao; Ying Chen; Xiangyong Yu
year=2022
journal=PLOS ONE 17(5), e0268114
doi=10.1371/journal.pone.0268114
official_top_level_url_1=https://doi.org/10.1371/journal.pone.0268114
official_top_level_url_2=https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0268114
frozen_bibliographic_identity_fields_hash=83ebaa33966a19c646bc030b293142ae5eb43a58ac24f2b6bd90bb7a2947ea0a
frozen_candidate_identity_record_sha256=c730d1376acaaa6356536402beeb18a29e47d3db4784a1e4a5710c3dd1e09bdb
frozen_candidate_source_version_binding_hash=85f93f26be2dc565a6edd352841b44efedc31c6bc38b70aae7edaf8926562717
projection_outcome_leak_scan=PASS
```
<!-- END_PROJECTION_CANONICAL -->

## 4. Explicit exclusions

Only the canonical bytes in Section 3 are reviewer-visible identity content. No additional source-record field may be inferred, reconstructed, joined, or requested from the full source artifact. Missing verification fields remain for the blind reviewer to determine from the official source during a separately authorized execution stage.

## 5. Projection identities

`projection_raw_sha256=reported_out_of_band_after_final_write`

`projection_canonical_sha256=ef663c170015257c0e5ac0199b06d188913ffba72ecceb959d97b4b464d6db7f`

Normalized-self reproduction rule: on the unique standalone backticked identity line whose unquoted content starts exactly with `normalized_self_sha256=`, replace its 64 hexadecimal value with 64 ASCII `0` characters, preserve all other final UTF-8 bytes exactly, then compute SHA-256.

`normalized_self_sha256=1d34d7142ffb3a127c7b0becea63123970b14efba038869aa9375c77b65c8faf`
