# LightRAG Stage C2-A source-discovery batch definition v1 content-access and locator-boundary correction

## 1. Correction identity / scope

```text
stage=LightRAG_stage_C2_A_evidence_gap_driven_source_discovery_batch_definition_v1_content_access_and_locator_boundary_correction_only
artifact_type=PROVENANCE_AND_SEMANTIC_BOUNDARY_CORRECTION_OVERLAY
base_artifact=min_exec_v1_stage_C2_A_evidence_gap_driven_source_discovery_batch_definition_v1.md
correction_scope=C2_A_CONTENT_ACCESS_LOCATOR_AND_SCOPE_BOUNDARY_ONLY
```

This overlay corrects the effective interpretation of C2-A content access, locator feasibility, and provisional scope fields. It does not modify or replace the base definition. It does not change the 14/8 caps, evidence-gap matrix, source-type priorities, HUMAN-ONLY fields, stop-on-infrastructure rule, or C2-A/B/C/D order.

The correction applies prospectively only if a later task separately authorizes actual C2-A execution. This overlay itself grants no discovery, network, source-access, or candidate-registration authority.

Hard stop: stop after creating and statically checking this correction overlay.

## 2. Frozen base and mainline gate

All files were checked read only, and the unique correction output was absent before first write.

| Frozen input | Required raw SHA-256 | Recomputed raw SHA-256 | Gate |
|---|---|---|---|
| C2-A batch definition v1 | `f443fdb9a0c86f65728ee5a52db2f9d7c7ac9358d2932edf977c4bbf5d0de270` | `f443fdb9a0c86f65728ee5a52db2f9d7c7ac9358d2932edf977c4bbf5d0de270` | MATCH |
| mainline reentry decision v1 | `ffc4bd815aa1cc3cc62ed4fb9d91bd02a1a7d0917d80dcdbaf61d865fd58c8ad` | `ffc4bd815aa1cc3cc62ed4fb9d91bd02a1a7d0917d80dcdbaf61d865fd58c8ad` | MATCH |
| mainline decision timezone correction | `6169a01e4164d99d4b1cb07e45723f707f8f41584d6324351c07bd50502aaf8b` | `6169a01e4164d99d4b1cb07e45723f707f8f41584d6324351c07bd50502aaf8b` | MATCH |

The base definition also contained and retains:

```text
registration_slot_cap=14
eligible_candidate_cap=8
```

```text
frozen_input_gate=PASS
output_absent_at_entry=true
base_definition_modified=false
```

## 3. Corrected C2-A content-access ceiling

If and only if a later, separately reviewed task authorizes actual C2-A discovery and registration, C2-A may observe no more than:

1. official bibliographic metadata;
2. the official landing page;
3. the official abstract;
4. DOI, standard number, or another formal identifier;
5. whether an official full-text carrier exists and its carrier type;
6. rights/license metadata;
7. version, correction, retraction, expression-of-concern, and supersession metadata;
8. species, production-system, life-stage, and time hints explicitly present in the title, official metadata, or official abstract.

The allowed observation is carrier and metadata triage only. “Official full-text carrier exists” means only that an official carrier is visibly available and its type can be recorded; it does not authorize opening or reading its body.

Future C2-A must not:

- open, read, download, save, cache, or parse full-text PDF or HTML body content;
- inspect supplements, attachments, full reports, or standard bodies;
- extract an excerpt, quotation, table cell, figure content, clause text, or body sentence;
- search within a source for a claim-bearing sentence;
- judge `SUPPORTED`, `PARTIAL`, unsupported, polarity, modality, entailment, or scientific sufficiency;
- freeze an exact section, page, table, figure, chapter, or clause locator;
- restate metadata/abstract hints as verified full-text scope;
- treat visibility, open access, or metadata rights as content-level rights verification.

```text
C2_A_content_access_level=OFFICIAL_METADATA_LANDING_PAGE_AND_ABSTRACT_ONLY
C2_A_full_text_body_access=false
C2_A_excerpt_extraction=false
C2_A_claim_support_judgment=false
C2_A_exact_locator_freeze=false
```

## 4. Locator interpretation correction

The base-definition phrases:

```text
an exact claim carrier is not locatable...
claim-carrier locator is insufficient
```

are effectively superseded only in meaning by:

```text
C2_A_locator_gate=LOCATOR_FEASIBILITY_ONLY
exact_claim_locator=UNKNOWN_PENDING_C2B
```

C2-A may determine only whether the official carrier provides a stable mechanism that a future C2-B reviewer can use. Examples include:

- an HTML section or heading structure;
- stable PDF pagination;
- numbered tables or figures;
- numbered standard clauses;
- report chapters and pages.

C2-A does not locate the claim within that mechanism. It cannot reject a candidate merely because the specific claim location has not been found during C2-A.

A locator-related C2-A early rejection is permitted only when the official carrier itself lacks a reproducible locator mechanism, or when no official full-text carrier exists for later C2-B examination. The rejection reason must describe carrier-level infeasibility, not absence of a C2-A claim search.

```text
C2_A_claim_search_performed=false
C2_A_specific_claim_location_required=false
C2_A_carrier_locator_mechanism_required=true
C2_A_missing_exact_claim_locator_is_rejection_reason=false
C2_A_missing_reproducible_carrier_locator_mechanism_may_be_rejection_reason=true
```

## 5. Scope-field interpretation correction

The base-definition fields:

```text
species_scope
production_system_scope
life_stage_scope
temporal_scope
```

may have only these C2-A status values:

```text
PROVISIONAL_METADATA_OR_ABSTRACT_SCOPE
UNKNOWN_PENDING_C2B
```

Any literal species, system, life-stage, or time wording observed in allowed metadata may be retained only as a separately labelled metadata/abstract hint. It is not verified scope and cannot be generalized beyond the exact title/metadata/abstract wording.

For every future C2-A candidate:

```text
scope_verified=false
scope_verification_stage=C2_B
```

C2-B may confirm, narrow, contradict, or leave unknown any C2-A scope hint after examining the exact official source body. A C2-A hint creates no presumption that the full text supports the same scope.

## 6. C2-B reserved authority

The following evidence operations belong exclusively to C2-B and require a separate authorization:

| Reserved C2-B operation | C2-A value |
|---|---|
| obtain and bind exact official source bytes | NOT_AUTHORIZED |
| open/read full-text or body content | NOT_AUTHORIZED |
| create or retain an excerpt | NOT_AUTHORIZED |
| identify the claim-bearing carrier passage | NOT_AUTHORIZED |
| freeze an exact claim locator | `UNKNOWN_PENDING_C2B` |
| judge support, partial support, polarity, or modality | NOT_AUTHORIZED |
| verify species/system/life-stage/time scope | NOT_AUTHORIZED |
| perform content-level rights/use verification | NOT_AUTHORIZED |
| perform content-level version/correction relation verification | NOT_AUTHORIZED |
| create the exact source/excerpt verification package | NOT_AUTHORIZED |

C2-A metadata screening of rights, version, correction, retraction, EOC, or supersession records is a feasibility observation only. C2-B must bind the relevant exact official evidence and may confirm, narrow, or reject the metadata-level interpretation.

```text
C2_B_exact_official_source_bytes_required=true
C2_B_exact_claim_locator_required=true
C2_B_scope_verification_required=true
C2_B_exact_source_excerpt_verification_package_required=true
```

## 7. Effective C2-A / C2-B handoff

A future C2-A handoff to C2-B may contain:

- candidate bibliographic/formal identity;
- official landing-page identity;
- official abstract identity or metadata presence;
- official full-text carrier presence and type;
- carrier locator-mechanism feasibility;
- metadata-level rights/version/integrity observations;
- provisional metadata/abstract hints;
- frozen gap/system tags from the base definition.

It must contain:

```text
exact_claim_locator=UNKNOWN_PENDING_C2B
scope_verified=false
claim_support_status=NOT_ASSESSED_IN_C2_A
excerpt_created=false
full_text_body_accessed=false
```

C2-B begins from those limitations and independently verifies the exact source body. C2-A handoff cannot be treated as a verification package.

## 8. Substantive definition unchanged

```text
registration_slot_cap=14
eligible_candidate_cap=8

C2_A=discovery_and_registration
C2_B=exact_source_and_excerpt_verification
C2_C=human_authorized_admission
C2_D=sealing_and_registry_freeze

actual_discovery_authorized=false
network_access_authorized=false
candidate_registration_authorized=false
```

The evidence-gap matrix, source-type ordering, topic/system coverage rules, HUMAN-ONLY authority fields, workload rationale, cap behavior, fail-closed infrastructure boundary, and Stage C dependency remain unchanged.

```text
new_candidate_outcome_enum_added=false
candidate_outcome_semantics_changed=false
HUMAN_ONLY_authority_changed=false
C2_stage_order_changed=false
```

Qualification, verification, admission, sealing, final-core eligibility, and registry freeze remain separate, non-automatic transitions.

## 9. State unchanged

```text
Stage_C_completion_status=NOT_COMPLETE
N_admitted_effective=0
N_sealed=0
source_registry_data_rows=0
actual_new_candidate_count=0
actual_source_discovery_executed=false
CAND_0006=SOURCE_PENDING_C
CAND_0006_dual_machine_pilot=CLOSED_FAIL_CLOSED
route_A_status=BLOCKED
```

No source, candidate, registry, KB, question, triple, path, tag, admission, seal, snapshot, or experiment state is changed by this correction.

## 10. Prohibited actions and execution record

No network or source search was performed. No PDF, HTML body, report body, standard body, excerpt, or claim-bearing text was opened, downloaded, read, extracted, or retained. No candidate was registered and no verification or support conclusion was created.

No source registry, KB, question, triple, path, tag, admission, sealing, snapshot, Route A module, access log, model, API, baseline, scoring, or experiment was modified or executed.

No `.env`, key, token, credential, endpoint, `base_url`, cookie, browser state, or secret was read or disclosed.

```text
network_accessed=false
source_accessed=false
full_text_body_accessed=false
PDF_or_HTML_body_downloaded=false
excerpt_created=false
verification_conclusion_created=false
candidate_registered=false
model_or_API_called=false
CAND_0006_Route_A_reopened=false
```

## 11. File changes

```text
created_file_count=1
created_file=results_v3/min_exec_v1/min_exec_v1_stage_C2_A_evidence_gap_driven_source_discovery_batch_definition_v1_content_access_and_locator_boundary_correction.md
existing_file_modified_count=0
existing_file_deleted_count=0
base_definition_modified=false
extra_artifact_created_count=0
```

The sole created artifact is this correction overlay.

## 12. Identity / readiness

```text
correction_status=COMPLETE
C2_A_locator_gate=LOCATOR_FEASIBILITY_ONLY
exact_claim_locator=UNKNOWN_PENDING_C2B
actual_discovery_authorized=false
network_access_authorized=false
candidate_registration_authorized=false
readiness=ready_for_independent_LightRAG_stage_C2_A_evidence_gap_driven_source_discovery_batch_definition_v1_content_access_and_locator_boundary_correction_review_only
```

`ready_for_independent_LightRAG_stage_C2_A_evidence_gap_driven_source_discovery_batch_definition_v1_content_access_and_locator_boundary_correction_review_only`
