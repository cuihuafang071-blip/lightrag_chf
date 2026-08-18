# Reviewer-Visible Dual-Machine Amendment Normative Projection v1

## 1. Projection identity and boundary

```text
projection_id=DMSV_PROJ_AMENDMENT_NORMATIVE@v1
projection_schema_id=DMSV_AMENDMENT_NORMATIVE_PROJECTION_SCHEMA@v1
projection_purpose=BLIND_REVIEW_OUTCOME_FREE_DUAL_MACHINE_RULES
candidate_matrix_included=false
existing_chain_comparison_included=false
source_specific_finding_included=false
```

This independently materialized projection contains only normative dual-machine review rules. It contains no existing reviewer result, candidate matrix, candidate finding, prior comparison, excerpt, locator, scope conclusion, or recommendation.

## 2. Source artifacts and field projection

```text
source_artifact_1=C0_DUAL_MACHINE_SOURCE_VERIFICATION_AMENDMENT@v1
source_artifact_1_raw_sha256=fe665809ed13437301d3a33175ead5e3e0baa1468131fbcf86ecf8b599e14e8b
source_artifact_2=AMENDMENT_AUTHORIZATION_TIMEZONE_CORRECTION@v1
source_artifact_2_raw_sha256=32cbb66925ebcaf6b1bc77f54871990ad43af597da22adc21a7db72f6716c978
selected_field_paths=[dual_machine_definition,reviewer_depth_enum,qualification_depth_derivation,input_isolation_rules,independence_controls,template_fields,attestation_fields,log_fields,review_artifact_fields,canonicalization_rules,stage_separation,fail_closed_rules,effective_timezone]
excluded_field_paths=[candidate matrix,current chain status,current chain comparison,source-specific findings,prior outcomes,prior excerpts,prior locators,prior scope conclusions,all recommendations,current state summary]
```

Both complete source artifacts must remain excluded from the blind reviewer.

## 3. Canonical reviewer-visible normative projection

Canonicalization: UTF-8, LF, exact key order below, one LF after every line including the last.

<!-- BEGIN_PROJECTION_CANONICAL -->
```text
projection_id=DMSV_PROJ_AMENDMENT_NORMATIVE@v1
projection_schema_id=DMSV_AMENDMENT_NORMATIVE_PROJECTION_SCHEMA@v1
verification_authority=HUMAN_ORIGINAL_SOURCE|DUAL_MACHINE_CONSTRAINED|NONE_PENDING
dual_machine_is_human_verification=false
human_fields_repurposed_for_machine_path=false
verification_depth=FULL_TEXT_HTML|FULL_TEXT_PDF_OFFICIAL|ABSTRACT_ONLY|METADATA_ONLY|INDEXED_TEXT_NOT_DIRECT|NO_READABLE_CONTENT
qualification_depth_class=FULL_TEXT_DIRECT_BOTH|NONQUALIFYING
depth_derivation_rule=IF anchor_verification_depth is FULL_TEXT_HTML or FULL_TEXT_PDF_OFFICIAL AND blind_verification_depth is FULL_TEXT_HTML or FULL_TEXT_PDF_OFFICIAL THEN qualification_depth_class is FULL_TEXT_DIRECT_BOTH ELSE qualification_depth_class is NONQUALIFYING
depth_noninference_rule=Reviewer depths remain exact closed-enum values; pair depth never rewrites, averages, aliases, or upgrades either reviewer value.
allowed_input_rule=Before result freeze the reviewer may receive only independently materialized outcome-free normative projections, one exact candidate identity projection, one neutral template, exact official top-level URLs, and security instructions.
excluded_input_rule=Complete projection-source artifacts, prior review artifacts, prior comparisons, result-bearing summaries, conversations, caches, notes, screenshots, and derived outcome content remain unavailable before freeze.
projection_rule=Every reviewer-visible projection has independent bytes, schema, source binding, selected and excluded paths, raw hash, canonical hash, and leak review.
full_source_rule=Every complete projection source is separately hash-bound in the excluded set and cannot resolve to the reviewer-visible projection path or bytes.
isolated_context_required=true
inherited_history_required=false
main_project_filesystem_access_required=false
general_web_search_required=false
exact_official_URL_access_only_required=true
excluded_artifact_access_count_required=0
crossfeed_derivation_rule=review_input_crossfeed is false only when isolated context, no inherited history, exact allowed inputs, zero excluded access, complete logs, result freeze before comparison, and independent control review are all evidenced.
independence_fail_closed_rule=Any false or UNKNOWN required control prevents confirmed process independence; actual excluded-content access makes the review process failed.
environment_attestation_required_fields=workspace identity; creation method; file inventory hashes; allowed and excluded set hashes; filesystem, tool, network and connector policies; cache, history and credential state; start and end date/time/timezone; log completeness; freeze-before-comparison evidence; independent review identity.
access_log_required_fields=ordered sequence; date/time/timezone; event type; actor or tool; exact resource identifier; local resource hash; requested and final URL; redirect chain; allowlist decision; bytes read or written; operation result; previous entry hash; entry canonical hash.
access_log_closure_fields=entry count; sequence-gap count; excluded-access counts; unlogged-open detection; completeness; reviewer-artifact freeze sequence; frozen artifact hash; comparison disabled before freeze; log hashes.
blind_review_artifact_required_fields=reviewer and tool identity; manifest, workspace, attestation and log bindings; exact source identity and version; official carrier; exact reviewer depth; field observations; excerpt, locator and context; license witness; scope inclusions and exclusions; unresolved fields; access limits; correction, retraction and expression-of-concern checks; freeze record; raw, canonical and normalized identities.
blind_review_artifact_prohibition=The blind artifact contains no anchor comparison, qualification decision, admission decision, expected answer, or fabricated human verification.
canonicalization_rule=UTF-8 without BOM; LF; schema-ordered key-value lines; deterministic set sorting; case-sensitive enums; explicit UNKNOWN and NOT_APPLICABLE semantics; auditable timestamps only.
hash_rule=raw hash covers stored bytes; canonical hash covers the declared canonical block; normalized-self follows the artifact-declared reproducible rule.
time_rule=Unsupported hour, minute, second or instant precision is UNKNOWN_NOT_RECORDED and is never inferred.
effective_timezone=Asia/Singapore
stage_separation_rule=Plan review, package creation, package review, workspace preflight, execution authorization, one blind review, artifact review, comparison planning, qualification, admission and sealing are separate stages.
automatic_continuation=false
automatic_retry=false
fail_closed_rule=Any hash mismatch, input leak, scope mismatch, source-version mismatch, unallowlisted navigation, incomplete log, unresolved isolation control, or post-freeze mutation stops the path without fallback.
source_access_authorization_rule=A package or projection never authorizes source access; only a later explicit execution instruction may do so.
projection_outcome_leak_scan=PASS
```
<!-- END_PROJECTION_CANONICAL -->

## 4. Reviewer-use boundary

These rules define process and recording constraints only. They provide no expected source value and cannot be used to infer an outcome. All source-specific fields remain blank until a future separately authorized blind review directly observes the exact official carrier.

## 5. Projection identities

`projection_raw_sha256=reported_out_of_band_after_final_write`

`projection_canonical_sha256=d52c7cc4a1deb6c2467dae49968af03cb7e3236223f188d06cbc6e23a15614be`

Normalized-self reproduction rule: on the unique standalone backticked identity line whose unquoted content starts exactly with `normalized_self_sha256=`, replace its 64 hexadecimal value with 64 ASCII `0` characters, preserve all other final UTF-8 bytes exactly, then compute SHA-256.

`normalized_self_sha256=9df1a4aa80bdef005f480276389dbabb442289acf387d994615cd3d4fd588a37`
