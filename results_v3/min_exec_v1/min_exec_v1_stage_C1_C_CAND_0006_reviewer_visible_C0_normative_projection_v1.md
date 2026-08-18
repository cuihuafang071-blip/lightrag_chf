# Reviewer-Visible C0 Normative Projection v1

## 1. Projection identity and boundary

```text
projection_id=DMSV_PROJ_C0_NORMATIVE@v1
projection_schema_id=DMSV_C0_NORMATIVE_PROJECTION_SCHEMA@v1
projection_purpose=BLIND_REVIEW_OUTCOME_FREE_NORMATIVE_RULES
candidate_specific_content_included=false
historical_result_content_included=false
```

This independently materialized projection contains only general source-verification schema and fail-closed rules. It contains no candidate result, historical admission result, worksheet content, prior review outcome, source-specific conclusion, or expected answer.

## 2. Source artifacts and field projection

```text
source_artifact_1=C0_PROTOCOL_V1
source_artifact_1_raw_sha256=f544381cb765d50b49733583f898a867d5aac73999a56496f9654324aa94a1f6
source_artifact_2=C0_PROTOCOL_CORRECTION_V2
source_artifact_2_raw_sha256=40c6bd13ecbac34fae6b0d9771e81144cde54c13da35113dbed8fc65a47487ce
source_artifact_3=C0_PROTOCOL_CORRECTION_V3
source_artifact_3_raw_sha256=fca3a1c28256a09a58eac111ea43ddc9eac2b28f82c4274c4640dcd403bbf9c7
selected_field_paths=[source_identity_fields,version_fields,locator_fields,excerpt_fields,missing_value_semantics,scope_noninference_rules,rights_status_enum,parseability_enum,fail_closed_rules,immutable_hash_rules,reviewer_independence_rules,security_and_no_execution_rules]
excluded_field_paths=[all candidate rows,all historical events,all batch outcomes,all worksheet content,all source-specific findings,all decision ledgers,all current-state summaries]
```

All three complete source artifacts must remain excluded from the blind reviewer.

## 3. Canonical reviewer-visible normative projection

Canonicalization: UTF-8, LF, exact key order below, one LF after every line including the last.

<!-- BEGIN_PROJECTION_CANONICAL -->
```text
projection_id=DMSV_PROJ_C0_NORMATIVE@v1
projection_schema_id=DMSV_C0_NORMATIVE_PROJECTION_SCHEMA@v1
rule_001=Source management status, evidence use, source tier, and domain-truth validity are orthogonal fields; none implies another.
rule_002=Source identity fields include immutable source ID/version, exact title, authors or issuing organization, publication year, source type, publisher or issuing body, and formal locator.
rule_003=Version fields include edition, revision, effective date, supersedes version, and superseded-by version; unknown values are explicit.
rule_004=A DOI is normalized as a checkable DOI string; absence of DOI requires another formal institutional identifier and never authorizes an unofficial substitute.
rule_005=Excerpt evidence preserves original-language verbatim text, exact section/page/clause/table/figure/paragraph locator, excerpt hashes, and any separate translation provenance.
rule_006=Scope axes are recorded from direct source evidence with per-value locators; parent categories never expand automatically to all child categories and child evidence never becomes universal.
rule_007=UNKNOWN means relevant information is not reliably determined; it is not universal applicability, an empty string, or no effect.
rule_008=NOT_APPLICABLE means logically inapplicable and requires a reason code; it is not a substitute for missing information.
rule_009=Multiple values are allowed only when the source explicitly covers them; each value retains its own locator.
rule_010=Conflicting observations remain separate with as-reported value, canonical value, polarity, locator, and conflict-set identity; no majority vote or silent overwrite is allowed.
rule_011=Missing species, system, stage, geography, duration, treatment, or other scope information cannot be inferred as broad applicability.
rule_012=machine_parseability is one of structured_text|searchable_text|ocr_required|image_only|metadata_only|UNKNOWN.
rule_013=rights_and_use_status is one of permitted_for_internal_research|citation_only|restricted|UNKNOWN|rejected.
rule_014=An unknown, conflicting, or insufficient rights state fails closed for any later state transition; a rights record is an operational project decision, not a legal conclusion.
rule_015=Formal version, locator, excerpt, scope, rights, parseability, and correction or withdrawal checks remain independent fields and cannot be inferred from one another.
rule_016=An LLM output, generated summary, search-result page, unofficial retelling, or untraceable web page is not an original-source witness.
rule_017=Hash validity proves byte identity only; it does not prove semantic authority, scientific correctness, human review, or state-transition validity.
rule_018=Records and events are append-only and versioned; correction, withdrawal, or invalidation creates a new artifact and never overwrites sealed or historical bytes.
rule_019=Canonical records use declared schema order, explicit controlled values, stable array ordering, UTF-8 bytes, and LF line endings.
rule_020=raw_sha256 hashes stored bytes; canonical_sha256 hashes the declared canonical block; normalized-self follows the artifact-declared reproducible normalization rule.
rule_021=Any hash mismatch, unresolved blocking field, incomplete dependency coverage, ambiguous version, or unsupported inference triggers failed-stop.
rule_022=A second review is independent only when the reviewer and input process are demonstrably separate; repeated viewing by the same actor cannot be labeled independent review.
rule_023=Unknown reviewer identity is recorded explicitly; no human identity, time, or verification action may be fabricated.
rule_024=Verification records do not create admission, sealing, final eligibility, registry integration, knowledge-base integration, or downstream execution automatically.
rule_025=Security boundaries prohibit secret retrieval, access-control bypass, undisclosed external inputs, and unlogged mutation of review evidence.
projection_outcome_leak_scan=PASS
```
<!-- END_PROJECTION_CANONICAL -->

## 4. Reviewer-use boundary

These rules define how to record observations and uncertainty. They contain no expected observation. A reviewer must determine all source-specific values directly from the exact allowlisted official carrier during a separately authorized execution stage.

## 5. Projection identities

`projection_raw_sha256=reported_out_of_band_after_final_write`

`projection_canonical_sha256=46765e3f6b0a130469a30f66ff35c5f978a61df9e46877e02b7eda18e3c0c8c0`

Normalized-self reproduction rule: on the unique standalone backticked identity line whose unquoted content starts exactly with `normalized_self_sha256=`, replace its 64 hexadecimal value with 64 ASCII `0` characters, preserve all other final UTF-8 bytes exactly, then compute SHA-256.

`normalized_self_sha256=ee6ddd8c1293934b667f59e8e0d12e623c4dc9b823d6b66167681ffe126beacd`
