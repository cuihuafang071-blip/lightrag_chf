# Neutral Exact-Source Verification Template v1

## 1. Template identity and neutrality contract

```text
template_id=DMSV_NEUTRAL_EXACT_SOURCE_TEMPLATE@v1
template_schema_id=DMSV_NEUTRAL_EXACT_SOURCE_TEMPLATE_SCHEMA@v1
template_purpose=BLIND_MACHINE_EXACT_SOURCE_OBSERVATION
source_specific_values_prefilled=false
sample_answers_included=false
expected_excerpt_included=false
expected_license_included=false
default_result_included=false
anchor_content_included=false
```

The reviewer fills this template only from direct observation of the exact official carrier during a separately authorized execution stage. Blank fields do not imply agreement, disagreement, absence, applicability, or a default outcome.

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

No alias or inferred access depth is permitted.

## 3. Canonical blank template

Canonicalization: UTF-8, LF, exact key order below, one LF after every line including the last. Values after `=` remain blank until future execution unless a fixed machine-review metadata value is explicitly required by the separately reviewed manifest.

<!-- BEGIN_TEMPLATE_CANONICAL -->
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

manifest_id=
manifest_raw_sha256=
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

no_anchor_comparison_before_freeze=
human_verification=
review_input_crossfeed=
reviewer_process_independence=
review_result_frozen=
freeze_date=
freeze_time=
freeze_timezone=
freeze_access_log_sequence=
canonical_sha256=
raw_sha256=
normalized_self_sha256=
```
<!-- END_TEMPLATE_CANONICAL -->

## 4. Filling rules

1. Record exact observed strings and locators; do not copy values from identity or normative projections into observation fields without checking the official carrier.
2. Use explicit `UNKNOWN`, `NOT_APPLICABLE` with reason, or an empty unresolved-field entry as defined by the normative projections; never infer a missing value.
3. Preserve the exact reviewer-level depth enum value supported by actual access.
4. Excerpts remain minimal, verbatim, and locator-bound.
5. Context, polarity, and modality are recorded separately from the excerpt.
6. License fields are source-observed witness fields and do not express a legal conclusion.
7. Every unresolved field is listed and included in the deterministic set hash.
8. Unsupported hour, minute, second, or UTC instant precision uses `UNKNOWN_NOT_RECORDED`.
9. The review bytes and access log are frozen before any anchor material becomes accessible.
10. This template contains no comparison, downstream transition, or state-change logic.

## 5. Template identities

`template_raw_sha256=reported_out_of_band_after_final_write`

`template_canonical_sha256=6a2bddc23db37d419660103b979d4aee10a80a8edd566089790cb0fd301febd7`

Normalized-self reproduction rule: on the unique standalone backticked identity line whose unquoted content starts exactly with `normalized_self_sha256=`, replace its 64 hexadecimal value with 64 ASCII `0` characters, preserve all other final UTF-8 bytes exactly, then compute SHA-256. The blank schema field inside the canonical template is not the standalone identity line.

`normalized_self_sha256=4f24fdea69b636024191d79d8deb8ab19dc9f6e8687fac3958520c22255d5bc8`
