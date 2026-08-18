# Neutral Exact-Source Verification Template v2

## 1. Template identity and boundary

```text
template_id=DMSV_NEUTRAL_EXACT_SOURCE_TEMPLATE@v2
template_schema_id=DMSV_NEUTRAL_EXACT_SOURCE_TEMPLATE_SCHEMA@v2
template_purpose=BLIND_MACHINE_EXACT_SOURCE_OBSERVATION
source_specific_values_prefilled=false
sample_answers_included=false
default_source_result_included=false
control_derived_fields_reviewer_editable=false
```

Source-observation fields remain blank. The fixed control fields in Section 4 are process metadata, not expected source answers. A future independent control-review artifact may derive final crossfeed and process-independence conclusions separately; it must not rewrite or overwrite the frozen blind artifact.

## 2. Closed reviewer-depth enum

The only allowed `verification_depth` values are:

```text
FULL_TEXT_HTML
FULL_TEXT_PDF_OFFICIAL
ABSTRACT_ONLY
METADATA_ONLY
INDEXED_TEXT_NOT_DIRECT
NO_READABLE_CONTENT
```

No alias, averaged depth, inferred depth, or pair-level class may be entered as reviewer depth.

## 3. Canonical blank source-observation fields

Canonicalization: UTF-8, LF, exact key order below, one LF after every line including the last. Blank values have no default interpretation.

<!-- BEGIN_TEMPLATE_OBSERVATION_CANONICAL -->
```text
review_artifact_id=
review_artifact_schema_version=
reviewer_type=
reviewer_id=
reviewer_tool_identity=
reviewer_tool_version=
review_date=
review_time=
review_timezone=

permit_manifest_projection_id=
permit_manifest_projection_raw_sha256=
workspace_id=
environment_attestation_id=
environment_attestation_raw_sha256=
access_log_id=
access_log_raw_sha256=

candidate_id=
candidate_version=
source_identity_sha256=
source_version_binding_hash=
title_observed=
authors_observed=
publication_year_observed=
journal_or_issuer_observed=
doi_or_formal_locator_observed=
source_version_observed=

official_carrier_type=
official_carrier_url_requested=
official_carrier_url_final=
official_carrier_identity_observed=
source_access_result=
verification_depth=
access_start_date=
access_start_time=
access_start_timezone=
access_end_date=
access_end_time=
access_end_timezone=
access_limitations=
blocked_navigation_events=

metadata_title_observation=
metadata_authors_observation=
metadata_year_observation=
metadata_journal_observation=
metadata_DOI_observation=
metadata_version_observation=
metadata_field_findings=

species_or_strain_observed=
species_or_strain_locator=
system_or_tank_observed=
system_or_tank_locator=
temperature_observed=
temperature_locator=
duration_observed=
duration_locator=
treatment_groups_observed=
treatment_groups_locator=
weight_or_life_stage_observed=
weight_or_life_stage_locator=
methods_or_system_notes=

minimum_excerpt_verbatim=
minimum_excerpt_language=
excerpt_character_normalization=
excerpt_observation=
locator_type=
exact_section=
exact_paragraph_or_record_locator=
figure_or_table_locator=
surrounding_context_before=
surrounding_context_after=
context_meaning_observation=

polarity_observed=
polarity_basis_locator=
modality_observed=
modality_basis_locator=

correction_retraction_EOC_check=
correction_retraction_EOC_surfaces_checked=
correction_retraction_EOC_access_limitations=

exact_license_identifier=
exact_license_version=
exact_license_url=
license_official_surface=
license_applies_to_exact_version_observation=
license_witness_access_limitations=

scope_inclusions=
scope_inclusion_locators=
scope_exclusions=
scope_exclusion_locators=
unresolved_fields=
unresolved_fields_set_sha256=
field_level_findings=
review_reasoning_summary=

review_result_frozen=
freeze_date=
freeze_time=
freeze_timezone=
freeze_access_log_sequence=
canonical_sha256=
raw_sha256=
normalized_self_sha256=
```
<!-- END_TEMPLATE_OBSERVATION_CANONICAL -->

## 4. Canonical fixed control fields

These fields are immutable in the reviewer artifact produced from this template:

<!-- BEGIN_TEMPLATE_CONTROL_CANONICAL -->
```text
no_anchor_comparison_before_freeze=true
human_verification=false
review_input_crossfeed=UNKNOWN
reviewer_process_independence=NOT_CONFIRMED
control_review_status=PENDING
control_derived_fields_reviewer_editable=false
```
<!-- END_TEMPLATE_CONTROL_CANONICAL -->

The reviewer cannot change these values. A later independent control-review artifact records its own derived fields and binds the frozen blind artifact hash; it cannot backfill, patch, or replace these frozen values.

## 5. Filling rules

1. Fill observation fields only from the exact official carrier during a separately authorized blind execution.
2. Do not copy unverified identity-projection values into observation fields.
3. Preserve exact reviewer-level access depth.
4. Excerpts are minimal, verbatim, and locator-bound; no expected excerpt is supplied.
5. Context, polarity, modality, scope, and access limitations are recorded independently.
6. License fields are observed witness fields, not a legal conclusion; no expected license is supplied.
7. Missing information remains explicit and is never inferred.
8. Unsupported time precision uses `UNKNOWN_NOT_RECORDED`.
9. Freeze review bytes and the access log before any comparison material becomes accessible.
10. No source agreement, qualification, admission, or state-transition conclusion is encoded by this template.

## 6. Template identities

`template_raw_sha256=reported_out_of_band_after_final_write`

`template_observation_canonical_sha256=350ec6d6b74ba5c0e4369cc4e1716db62edf4340748d2a5b742727c2410ca300`

`template_control_canonical_sha256=07b1c8e9d9f84d5daceb61a0cc12d99390b04d6c4d08c86968c65419e4870bac`

`template_combined_canonical_sha256=46b51a0294d080628e0ea0708bd4d4a5c96ebcff185b169031c011fd80d97d0b`

Combined canonical hash input is the exact observation canonical bytes immediately followed by the exact control canonical bytes, with no separator added beyond their existing final LF characters.

Normalized-self reproduction rule: on the unique standalone backticked identity line whose unquoted content starts exactly with `normalized_self_sha256=`, replace its 64 hexadecimal value with 64 ASCII `0` characters, preserve all other final UTF-8 bytes exactly, then compute SHA-256. Blank schema fields inside canonical blocks are not standalone self-identity lines.

`normalized_self_sha256=9d8be84d3de685967c2116ef05dcc7e4face6b5bd53dd39ca88ebcb153d799f0`
