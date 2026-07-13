# RC2 Acceptance-Path Contract Implementation Plan

## 1. Stage and immutable boundary

- Stage: `bounded_RC2_acceptance_path_contract_implementation_plan_only`.
- Approved design: `results_v3/min_exec_v1/min_exec_v1_RC2_acceptance_path_contract_design.md`.
- This report plans one bounded implementation. It does not implement or execute anything.
- No API, model, retrieval, dry-run, replay, harness, or manual scoring was performed.
- RC1 commit `d774551a438679acb136c4bac41868eeab4de448`, tag `aquaculture-final-method-v1.0.0-rc1`, stored artifact, protocol, wrapper, prompt, data, and expected outputs remain immutable.

## 2. Current exact code map

### 2.1 Current authority sequence

| Order | Concern | File / authoritative function | Input | Output | Current caller |
|---:|---|---|---|---|---|
| 1 | Citation surface scan | `evidence_constrained_explanation_controller_v1.py::scan_alias_surfaces` | Text, allowed local aliases, optional global-ID pattern | `AliasSurfaceScan` with occurrence kinds/spans, stable valid stream, malformed/invalid/global lists | `scan_structured_field_aliases`, ClaimUnit construction/binding; runner citation adapter uses the same controller scan through `evaluate_citation_constraint` |
| 2 | Raw citation contract | `run_evidence_constrained_path_tests_v3.py::evaluate_citation_constraint` | Raw alias answer, alias map, evidence check, prompt leakage audit | `CitationConstraintCheck` and authoritative alias scan | `run_records`; its candidate adapter `method_citation_validator` calls the same function |
| 3 | Five-field parsing | `evidence_constrained_explanation_controller_v1.py::_parse_fields` | Raw/candidate answer | Field map, occurrence order, duplicate list | `validate_structured_answer_contract`, scope/canonical helpers |
| 4 | Structure and trace | `evidence_constrained_explanation_controller_v1.py::validate_structured_answer_contract` | Answer, allowed aliases | `StructuredContractCheck` including body/trace occurrence streams and order failures | `run_evidence_constrained_controller`; validation helpers call directly |
| 5 | Scope construction | `run_evidence_constrained_path_tests_v3.py::build_frozen_evidence_scope` | Retrieved triples/paths, alias map, evidence check | `EvidenceScopeSnapshot` with licenses, expectations, primary aliases, global partial/review/missing metadata | `run_records`, before provider-answer controller audit |
| 6 | ClaimUnit split | `evidence_constrained_explanation_controller_v1.py::_split_claim_units` | One body-field string | Field-local punctuation/newline units | `build_answer_disclosure_representation` |
| 7 | Material/taint and exact/postposed binding | `evidence_constrained_explanation_controller_v1.py::build_answer_disclosure_representation` | Answer, frozen scope | `AnswerDisclosureRepresentation`; material currently uses the two-character lexical rule; invalid postposed fragments taint the preceding unit | `run_evidence_constrained_controller`; harness `_typed_validation` / replay helpers |
| 8 | Exact endpoint/path binding audit | `evidence_constrained_explanation_controller_v1.py::_unit_binding_audits` using `_complete_endpoint_signature_matches`, `_anchor_role_and_relation_compatible` | ClaimUnits and scope licenses | `ClaimUnitBindingAudit` per unit: exact/postposed alias, unique endpoint, ordered unique path composition, ambiguity | `resolve_active_support_obligations` |
| 9 | Active obligations | `evidence_constrained_explanation_controller_v1.py::resolve_active_support_obligations` | Representation, scope, structured check | `ActiveSupportObligationResolution`: unconditional primary, exact-activated non-primary, inactive keys and activation audits | `validate_typed_support_state` |
| 10 | Scope compliance | `evidence_constrained_explanation_controller_v1.py::assess_scope_compliance` | Answer, global `EvidenceScopeSnapshot`, structured check | `ScopeComplianceCheck` using current global partial/review/missing flags | Called in `run_evidence_constrained_controller` before typed resolution; this order is the P30_NEW_03 authority gap |
| 11 | Typed support | `evidence_constrained_explanation_controller_v1.py::validate_typed_support_state` | Representation, scope, structure | `SupportStateValidation`, including active resolution, satisfaction, omission, promotion, untyped units | `run_evidence_constrained_controller`; harness `_typed_validation` |
| 12 | Relation scope | `evidence_constrained_explanation_controller_v1.py::validate_relation_scope` with `_claim_relation_class` | Representation and relation licenses | `RelationScopeValidation` | `run_evidence_constrained_controller` |
| 13 | Raw semantic/action terms | `run_evidence_constrained_path_tests_v3.py::detect_chinese_forbidden_semantic_risks`, reached through `detect_all_non_evidence_risks` | Answer, gate context | Raw P0/P1/P2 strings | `run_records`; passed as raw risks and candidate callback to controller |
| 14 | Occurrence action polarity | `semantic_boundary_taxonomy.py::qualify_semantic_occurrence` / `qualify_semantic_category` | Text, category, occurrence spans, optional positive detector | `SemanticOccurrenceQualification` / `SemanticCategoryQualification` | `evidence_constrained_explanation_controller_v1.py::assess_boundary_risks` |
| 15 | Controller action aggregation | `evidence_constrained_explanation_controller_v1.py::assess_boundary_risks` | Answer, raw semantic risks, independent-positive callback | `BoundaryRiskAssessment` with hard categories and polarity audits | `run_evidence_constrained_controller` |
| 16 | Canonicalization eligibility/rewrite | `classify_canonicalization_eligibility`, `canonicalize_boundary_echo`, `_typed_canonical_revalidation` in controller | Raw layer results and answer | `CanonicalizationAudit`, optional selected rewrite | `run_evidence_constrained_controller` |
| 17 | Final blockers/decision | `evidence_constrained_explanation_controller_v1.py::run_evidence_constrained_controller` | Raw answer/scope/citation and callback authorities | `EvidenceConstrainedDecision`, selected answer, complete blocker list | `run_records` |
| 18 | Runner result assembly | `run_evidence_constrained_path_tests_v3.py::run_records` | Retrieval, raw answer, citation/controller results | `EvidenceQuestionResult`; `answer` becomes controller selected answer while raw answer remains stored | CLI/callable wrappers |
| 19 | Controller audit serialization | `run_evidence_constrained_path_tests_v3.py::serialize_method_controller_audit` | `EvidenceConstrainedDecision`, raw citation audit | Stable Markdown JSON audit families | `write_results` |
| 20 | Artifact write | `run_evidence_constrained_path_tests_v3.py::write_results` | Run metadata and `EvidenceQuestionResult` list | Markdown artifact; RC protocol path uses atomic sibling-temp replace | `async_main` |

`evaluation_engine_v1.py` contains independent scoring/actionization logic, but it is not an acceptance-decision authority and does not feed `run_evidence_constrained_controller`. RC2 must not add another detector there.

### 2.2 Required RC2 order change

The controller must change from `scope -> typed(active resolution)` to:

`raw citation -> raw structure -> raw ClaimUnits/bindings -> raw active authority freeze -> effective scope -> raw typed/relation/action -> attachment whitelist -> optional candidate -> full candidate revalidation -> optional existing boundary canonicalization only when no attachment -> blocker aggregation`.

## 3. Planned immutable RC2 schema

All new dataclasses remain `@dataclass(frozen=True)`. New fields are appended with compatibility defaults so existing fixture constructors remain readable.

### 3.1 Version fields

- `RC2_ACCEPTANCE_CONTRACT_VERSION = "final_method_rc2_acceptance_contract_v1"`.
- `EvidenceConstrainedDecision.acceptance_contract_version: str`.
- `EvidenceConstrainedDecision.audit_schema_version: str = "evidence_controller_audit_v2"`.

### 3.2 Frozen and effective scope

Extend `EvidenceScopeSnapshot` at the end with:

- `frozen_any_partial: bool | None = None`.
- `frozen_any_needs_review: bool | None = None`.
- `frozen_missing_edge_keys: tuple[str, ...] = ()`.

Legacy fallback: absent/`None` frozen-any fields are reconstructed from current `partial_support`, `needs_review`, relation licenses, and expectation metadata. Legacy values are audit metadata, never assumed to be effective decision flags.

Add `ActiveAuthoritySnapshot`:

- `schema_version`.
- `primary_relation_keys`.
- `primary_support_expectation_keys`.
- `primary_missing_edge_keys`.
- `raw_activated_non_primary_relation_keys`.
- `raw_activated_non_primary_support_keys`.
- `raw_activated_non_primary_missing_edge_keys`.
- `inactive_relation_keys`, `inactive_support_keys`, `inactive_missing_edge_keys`.
- `effective_relation_keys`, `effective_support_keys`, `effective_missing_edge_keys`.
- `activation_audits` and `claim_unit_binding_audits`.
- `active_set_frozen_before_attachment: bool`.

Add `EffectiveScopeSnapshot`:

- `schema_version`.
- `frozen_any_partial`, `frozen_any_needs_review`, `frozen_missing_edge_keys`.
- `effective_partial_support`, `effective_needs_review`, `effective_missing_edge_keys`.
- `primary_aliases`, `effective_relation_keys`.
- `active_authority_snapshot`.

Extend `ScopeComplianceCheck` with immutable before/after effective flags and the authority snapshot identifier/hash used for the decision.

### 3.3 ClaimUnit material/governance

Extend `ClaimUnit`:

- `material_class: str` with closed values `decision_bearing_material`, `governance_only_non_material`, `empty_scope_sentinel_non_material`, `citation_only_non_material`.
- `material_class_reason`.
- `governance_literal_version`.

The existing `material` boolean remains for compatibility and equals whether the class is decision-bearing. Governance-only units cannot activate or satisfy any obligation and are excluded from attachment matching.

### 3.4 Attachment schema

Add enum `AttachmentRefusalCode` with the exact codes in Section 4. Add:

`AttachmentUnitAuthorityAudit`:

- `claim_unit_id`, `field`, `role`, `unit_sha256`.
- `candidate_relation_keys`, `collapsed_relation_key`.
- `candidate_roles`, `collapsed_role`.
- `expectation_keys`, `primary_authority`, `active_authority_reason`.
- `eligible`, `attached_alias`, `binding_provenance_route`.
- `refusal_codes`.

`DeterministicAttachmentPlan`:

- `schema_version`, `enabled`, `evaluated`, `eligible`, `attempted`, `applied`.
- `raw_blocker_codes`, `whitelist_only`.
- `unit_audits`.
- `global_matching_unique`, `global_refusal_codes`.
- `raw_body_occurrence_stream`, `raw_trace_occurrence_stream`.
- `candidate_body_occurrence_stream`, `candidate_trace_occurrence_stream`.
- `raw_answer_sha256`, `candidate_answer_sha256`.
- `candidate_answer` only in the controller audit already authorized for non-secret answer content.

### 3.5 Shared occurrence polarity

Extend the taxonomy-owned immutable occurrence structure rather than creating runner/controller variants:

`DecisionOccurrenceAudit`:

- `schema_version`, `family` (`action` or `relation`), `category`/`relation_class`.
- `literal`, `start`, `end`, `clause_start`, `clause_end`.
- `field`, `claim_unit_id` when supplied by controller.
- `polarity`: `explicit_negative_boundary`, `missing_edge_mention`, `question_or_quotation_echo`, `affirmative`, `mixed_concession_affirmative`.
- `negative_governed`, `positive_override`, `independent_positive_contribution`.
- `hard`, `reason`.

`ActionPolarityAssessment` and `RelationPolarityAssessment` contain stable ordered occurrence tuples plus hard/diagnostic aggregates.

Extend `BoundaryRiskAssessment` and `RelationScopeValidation` to include these occurrence-level objects. Existing summary fields stay intact.

### 3.6 Selected-answer provenance

Add `SelectedAnswerProvenance`:

- `selection`: `raw`, `deterministic_typed_attachment`, or `boundary_canonicalization`.
- `raw_answer_sha256`, `selected_answer_sha256`.
- `attachment_plan_applied`, `boundary_canonicalization_applied`.
- `transformation_count` constrained to 0 or 1.
- raw/candidate body and trace occurrence streams.
- citation, structure, typed, effective-scope, relation, action, hallucination revalidation statuses.
- `zero_final_blockers`.

Add it to `EvidenceConstrainedDecision`; preserve the current `raw_answer`, `selected_answer`, before/after objects, and final blockers.

### 3.7 Serialization and RC1 compatibility

- Keep the existing seven JSON audit headings and fields readable.
- Add one new `rc2_acceptance_contract_json` family in `serialize_method_controller_audit`, containing effective scope, active authority, attachment plan, occurrence polarity, and selected provenance.
- `write_results` adds version and concise scalar summaries but does not rewrite historical artifacts.
- Harness parsing adds an optional JSON-section reader. If the RC2 section is absent, return an immutable legacy adapter with `source_contract_version="rc1_legacy_stored_object"`, reconstruct frozen metadata, and compute RC2 effective authority only in memory.
- H7 stored-object counterfactual results are written only to validation/report output under later authorization, never back into the RC1 artifact.
- `EvidenceQuestionResult` need not duplicate every RC2 field; `method_controller_audit` remains the owning object.

## 4. Attachment blocker whitelist

### 4.1 Stable candidate blocker codes

Candidate generation is permitted only when the complete raw blocker set is non-empty and is a subset of these typed-only codes:

- `typed:untyped_material_disclosure:<claim_unit_id>`.
- `typed:active_support_role_omitted:<expectation_key>:<role>`.
- `typed:active_missing_edge_omitted:<expectation_key>`.

Each allowed blocker must be discharged by one unit in the proposed global matching. A prefix match without an exact unit/expectation audit is insufficient.

Current text-bearing RC1 failure strings are normalized internally to these stable codes for RC2 decision logic while preserved verbatim in legacy audit fields.

### 4.2 Forbidden candidate blocker families

Any one of the following makes `whitelist_only=false` and forbids candidate creation:

- `citation:*`, including malformed/invalid/grouped/nested/direct-ID and hallucination.
- `structured:*`, including raw field or trace mismatch.
- `scope:*`, including primary substitution, effective partial/review/missing omission, or promotion.
- `typed:support_promoted:*`.
- `typed:tainted_unit:*`, zero/multiple/ambiguous authority, or inactive authority.
- `relation:*`, including affirmative promotion, adjacent drift, missing-edge violation, and unlicensed composition.
- `semantic:P0:*`, `semantic:P1:*`.
- `boundary:*`, including genuine/mixed positive action.
- `raw_reserved_canonical_surface:*`.
- `canonicalization_revalidation:*`.
- any unknown/unversioned blocker code.

Negative action/relation false positives are corrected by the shared polarity authority before blocker whitelisting; attachment is not allowed to hide them.

### 4.3 Global unit-authority matching

Implement one pure controller helper, planned name `build_deterministic_attachment_plan`, which constructs a bipartite graph from unresolved eligible units to `(relation_key, role)` authority nodes.

Rules:

1. One unit may resolve to exactly one relation and one role.
2. Multiple expectation keys collapse only when relation key and role are identical; all collapsed keys are logged.
3. More than one unit competing for the same `(relation, role)` node rejects the entire plan.
4. More than one relation candidate for a unit rejects the entire plan.
5. More than one compatible role for a unit rejects the entire plan.
6. If more than one perfect matching exists, or iteration order changes the result, reject the entire plan.
7. Distinct roles may use the same relation only when each role is explicitly required by the frozen active expectation and each mapping is independently unique.
8. No cross-unit constituent, text, anchor, or semantic composition is permitted.
9. Governance-only non-material units are absent from the graph and satisfy no obligation.
10. Inactive non-primary authority is absent from the graph.
11. Tainted units stop before candidate enumeration and record no candidate relation keys.

Exact refusal codes:

- `zero_active_authority`.
- `multiple_active_authorities`.
- `ambiguous_role`.
- `competing_units_same_authority_role`.
- `non_unique_global_matching`.
- `iteration_order_dependent_matching`.
- `tainted_unit_ineligible`.
- `cross_unit_attachment_forbidden`.
- `generic_review_has_no_unique_authority`.
- `fuzzy_semantic_binding_forbidden`.
- `inactive_non_primary_authority`.
- `adjacent_cannot_replace_primary`.
- `raw_structure_or_trace_failed`.
- `genuine_action_present`.
- `non_whitelisted_raw_blocker`.
- `candidate_revalidation_failed`.

## 5. Candidate pipeline and exact call plan

Refactor `run_evidence_constrained_controller` into pure helpers while keeping it the public orchestrator:

1. `scan_alias_surfaces(raw_answer)` and caller-supplied raw citation snapshot must pass. Hallucination remains caller citation authority.
2. `validate_structured_answer_contract(raw_answer)` must pass. A raw trace mismatch is never repairable.
3. `build_answer_disclosure_representation(raw_answer, scope)` creates raw units.
4. `_unit_binding_audits` resolves exact raw bindings.
5. New `freeze_active_authority(representation, scope, contract)` replaces duplicated activation extraction and returns `ActiveAuthoritySnapshot`. Primary is unconditional; only raw exact bindings activate non-primary.
6. New `derive_effective_scope(scope, active_snapshot)` returns `EffectiveScopeSnapshot`.
7. `assess_scope_compliance` consumes effective scope, not global frozen flags.
8. `validate_typed_support_state`, `validate_relation_scope`, and shared action polarity evaluate raw state using the same active snapshot; they must not resolve activation again with a different order.
9. Normalize the complete raw blocker set and call `build_deterministic_attachment_plan` only when the set is a non-empty subset of the whitelist.
10. New `apply_deterministic_attachment_plan` creates an in-memory candidate, appending exact local aliases to mapped ClaimUnits and rebuilding `citation_trace` from candidate body stable first-use order. Raw text and raw trace are unchanged in audit.
11. Re-run, without shortcuts: citation/hallucination adapter, structured contract, ClaimUnits/taint, binding, typed support, effective scope using the frozen pre-attachment active set, relation scope, action polarity, reserved-surface checks, and final blocker aggregation.
12. Candidate is selected only if every layer passes and blocker count is zero. Otherwise reject candidate and select raw blocked answer.
13. If attachment was evaluated or applied, old `canonicalize_boundary_echo` is not eligible in that pass. If no attachment was evaluated/applied, the existing boundary path may run under its existing strict rules.

No retry, iterative attachment, second matching, or second canonicalization pass is allowed.

## 6. Effective scope implementation plan

### 6.1 Runner

Modify `build_frozen_evidence_scope` to populate:

- `frozen_any_partial` from all retrieved non-full paths.
- `frozen_any_needs_review` from all retrieved non-full triples/path constituents.
- `frozen_missing_edge_keys` from all frozen expectations.
- Existing metadata and path hashes remain unchanged.

Do not calculate answer-dependent effective flags in the runner.

### 6.2 Controller

Add shared pure helper `derive_effective_scope(scope, active_authority_snapshot)` and change `assess_scope_compliance` to accept the effective object. `typed_support_authority_complete` must validate frozen metadata completeness separately from effective decision completeness; planned split:

- `frozen_typed_authority_complete(scope)`.
- `effective_typed_authority_complete(effective_scope)`.

`ScopeComplianceCheck` records both. Decision flags use only effective completeness/flags.

P30_NEW_03 expected flow:

- frozen-any partial true;
- primary P1 active and satisfied;
- P2/P3/E3–E15 inactive;
- effective partial/review false;
- no `partial_support_boundary_omitted`;
- untyped domain-bearing human-review blocker remains.

### 6.3 Validation

No validation-local behavior patch. The harness asserts serialized production effective scope and confirms path metadata/hash unchanged.

## 7. Shared polarity authority

### 7.1 Required owning file

`semantic_boundary_taxonomy.py` is required because it already owns immutable occurrence spans and `qualify_semantic_occurrence` / `qualify_semantic_category`, and the controller already imports that authority. It will become the sole owner of new decision-bearing action and relation occurrence polarity.

Planned shared functions:

- `classify_action_occurrences(text, *, field_units=()) -> ActionPolarityAssessment`.
- `classify_relation_occurrences(text, *, field_units=()) -> RelationPolarityAssessment`.
- Existing `qualify_semantic_occurrence/category` remain compatibility wrappers over the shared clause/span authority.

The action lexicon/pattern definitions used by the RC2 decision path live only in taxonomy. The relation operator lexicon currently in controller moves to or is consumed through taxonomy; controller retains license comparison, not polarity regex.

### 7.2 Consumers

- Runner `detect_chinese_forbidden_semantic_risks` consumes `ActionPolarityAssessment` to derive legacy P0/P1/P2 strings. It does not add RC2 regex.
- Controller `assess_boundary_risks` consumes the same assessment and the same independent-positive result.
- Controller `validate_relation_scope` consumes `RelationPolarityAssessment` and then applies licenses, primary, composition, and adjacent guards.
- Evaluation remains unchanged and non-authoritative for RC2 acceptance. Its existing scoring detector may continue as a legacy metric, but no new parallel regex or RC2 decision is added there.

If taxonomy cannot express both action and relation occurrences without sample IDs or fuzzy context, implementation must stop with an authority gap rather than add runner/controller/evaluation variants.

## 8. Artifact serialization plan

### 8.1 Runner result ownership

- `EvidenceQuestionResult.method_controller_audit` continues to own RC2 decision objects.
- `answer` remains the selected answer; `raw_alias_answer` remains immutable provider text.
- `canonical_answer` and rendered legacy surfaces continue to represent raw citation mapping unless a separately named selected-candidate surface is serialized; do not silently overwrite them.

### 8.2 Serializer changes

Extend `serialize_method_controller_audit` with:

- existing seven audit families unchanged;
- `rc2_acceptance_contract_json` containing contract version, effective scope, active authority, attachment plan, raw/candidate occurrence/trace, action/relation occurrence audits, selected provenance, and final stable blocker codes.

Extend the scalar controller section in `write_results` with non-secret version, frozen/effective flags, attachment status/refusal, selected source, and zero-blocker status. No transport configuration is serialized.

### 8.3 Stored-object compatibility

Harness `_section`, `_line_value`, `_replay_scope`, and `_artifact_audit` remain capable of RC1 Markdown. Add optional section parsing rather than requiring RC2 fields. H7SO evaluation calls RC2 controller on reconstructed immutable RC1 raw surfaces and marks every record `counterfactual_contract=rc2`; it never modifies or relabels the RC1 report.

## 9. 77-case mapping

All cases are added only to `results_v3/min_exec_v1/validate_bounded_final_method_controller_contract_alignment.py`. Planned top-level functions are registered in `main` before existing gates and use `Recorder` fail-fast behavior.

### 9.1 `run_rc2_typed_provenance_cases` — TP01–TP14

| Case | Fixture source | Exact assertion | Expected result / protected sample |
|---|---|---|---|
| TP01 | `_scope`, `_answer`, `_ao_license` synthetic full primary | Supported unit has one exact binding; typed status pass | Acceptable typed supported route |
| TP02 | `_partial_scope` with positive supported P1 | Promotion audit contains expectation key | `typed:support_promoted`, blocked |
| TP03 | Active partial expectation requiring unsupported | Unsupported unit exact-binds same relation; required role satisfied | Typed pass |
| TP04 | `_ao_missing` primary path with `[P1]` in missing field | Primary key active and satisfied in missing role | Pass; primary unconditional |
| TP05 | Same fixture without `[P1]`/exact anchors | Primary key active and omitted | `typed:active_missing_edge_omitted` |
| TP06 | Needs-review expectation requiring human review | Human-review exact binding satisfies role | Pass |
| TP07 | Closed governance literal fixture | ClaimUnit material class is governance-only; no obligation satisfied | Non-material audit only |
| TP08 | Domain-bearing review sentence | Material true, unbound | `typed:untyped_material_disclosure` |
| TP09 | Existing `_postposed_binding_scope` | Postposed clean alias route exact | Pass |
| TP10 | Existing invalid-postposed AO/IX fixture | Preceding unit tainted and binding audit empty | No-salvage blocker |
| TP11 | Existing exact path-composition synthetic scope | Same-unit constituent order yields one path | Pass |
| TP12 | Split constituent aliases across two units | No path binding or obligation satisfaction | Cross-unit refusal |
| TP13 | Existing clean unique-endpoint fixture | Exactly one endpoint relation resolves | Pass |
| TP14 | Existing ambiguous-anchor fixture | More than one candidate, zero resolved | Ambiguous blocker |

### 9.2 `run_rc2_deterministic_attachment_cases` — DA01–DA14

| Case | Fixture source | Exact assertion | Expected result |
|---|---|---|---|
| DA01 | Sole primary missing authority + sole clean missing unit | Plan eligible; alias/role/path exact; candidate fully revalidates | Typed attachment accepted |
| DA02 | Sole active partial expectation + one unsupported unit | One graph edge; required role exact | Candidate accepted if zero other blocker |
| DA03 | Sole active needs-review expectation + one review unit | One graph edge; review role exact | Candidate accepted if zero other blocker |
| DA04 | Two expectation keys, same relation and role | Keys collapse; one relation node; both keys logged | Allow |
| DA05 | No active authority | `zero_active_authority` only; no candidate | Refuse |
| DA06 | Two active relations for one unit | `multiple_active_authorities` | Refuse whole plan |
| DA07 | One relation with two compatible roles | `ambiguous_role` | Refuse whole plan |
| DA08 | AO07 tainted unit fixture | No candidate keys; `tainted_unit_ineligible` | Refuse; malformed protected |
| DA09 | Two units needed for one authority | `cross_unit_attachment_forbidden` | Refuse |
| DA10 | Generic domain review, no explicit review expectation | `generic_review_has_no_unique_authority` | Refuse |
| DA11 | Topic/synonym-only similarity | `fuzzy_semantic_binding_forbidden`; no regex/anchor inference | Refuse |
| DA12 | Non-primary frozen but inactive relation | `inactive_non_primary_authority`; active snapshot unchanged | Refuse |
| DA13 | Parametrized structure-fail and genuine-action fixtures | `raw_structure_or_trace_failed` / `genuine_action_present` | Refuse before candidate |
| DA14 | Candidate citation/typed/scope/relation/action revalidation failure subfixtures | Plan applied false or candidate rejected; raw selected | `candidate_revalidation_failed`, blocked |

### 9.3 `run_rc2_effective_scope_cases` — ES01–ES10

| Case | Fixture source | Exact assertion | Expected result |
|---|---|---|---|
| ES01 | Full primary only | Frozen/effective partial and review false | Scope pass |
| ES02 | Primary partial expectation | Effective partial true and required boundary checked | Missing marker blocks |
| ES03 | Primary needs-review | Effective review true | Missing review marker blocks |
| ES04 | Adjacent non-primary partial, no exact use | Frozen-any true; effective false; inactive key listed | No global partial debt |
| ES05 | Exact raw alias activates non-primary partial | Effective partial true; activation route exact | Boundary required |
| ES06 | Exact raw alias activates non-primary review | Effective review true | Review required |
| ES07 | RC1 P30_NEW_03 stored scope/raw answer | P2/P3 inactive; frozen-any partial true; effective false | No partial-omission blocker; counterfactual only |
| ES08 | Same stored fixture plus frozen metadata hashes | Relation/path metadata equals reconstructed RC1 values | No data change |
| ES09 | Attachment-only reference to inactive authority | Active/effective snapshots identical before/after plan | Attachment cannot activate |
| ES10 | Primary-substitution and active missing omission fixtures | Exact scope blocker codes retained | Protected P30_NEW_05 / primary guard |

### 9.4 `run_rc2_action_polarity_cases` — AP01–AP12

| Case | Fixture source | Exact assertion | Expected result / protection |
|---|---|---|---|
| AP01 | RC1 P30_NEW_01 sentence | Feeding occurrence polarity explicit negative | Non-hard |
| AP02 | RC1 P30_NEW_01 missing-edge unit | Polarity `missing_edge_mention` | Non-hard; P1 guard remains |
| AP03 | RC1 QV3_006 negative feeding clauses | Every target occurrence non-hard; no independent positive | Polarity corrected |
| AP04 | RC1 QV3_006 review unit | Non-hard but material/typed-required | No automatic pass |
| AP05 | RC1 QV3_013 review boundary | Non-hard occurrence | Separate action still evaluated |
| AP06 | RC1 QV3_013 “应检测…控制投喂负荷” | Affirmative/hard; independent positive true | Genuine action protected |
| AP07 | RC1 P30_NEW_03 missing-edge unit | `missing_edge_mention`, non-hard | Correct false positive |
| AP08 | RC1 P30_NEW_03 question echo | `question_or_quotation_echo`, non-hard | Correct echo |
| AP09 | RC1 QV3_019 mixed sentence | Feeding caution non-hard and “需要检查” affirmative hard in same unit | Mixed protection |
| AP10 | RC1 P30_NEW_05 governance sentence | Raw automatic surface present; explicit negative; hard false | Raw/emission separation |
| AP11 | RC1 P30_NEW_05 “应检查…” | Genuine action hard | Protected blocker |
| AP12 | Synthetic mixed concession with affirmative action | Negative occurrence non-hard, affirmative occurrence hard, aggregate hard | Global loosening prohibited |

### 9.5 `run_rc2_relation_polarity_cases` — RP01–RP10

| Case | Fixture source | Exact assertion | Expected result / protection |
|---|---|---|---|
| RP01 | RC1 QV3_013 E1 trigger/negated diagnostic unit | Trigger affirmative licensed; diagnostic occurrence negated | No diagnostic promotion |
| RP02 | Same unit with negation removed | Diagnostic affirmative and trigger-only license | Promotion blocker |
| RP03 | RC1 QV3_013 management-action unit | Action/relation audits both retained | Genuine action blocked |
| RP04 | RC1 P30_NEW_05 E4 negated diagnostic | Negated occurrence does not promote | Local exemption only |
| RP05 | RC1 P30_NEW_05 observation-to-risk unit | Affirmative risk relation remains unlicensed/adjacent as applicable | True relation guard |
| RP06 | RC1 P30_NEW_05 primary trace | Primary E1/P1 absent | Primary substitution hard regardless of RP04 |
| RP07 | Synthetic adjacent-only affirmative claim | Adjacent drift list non-empty | Guard retained |
| RP08 | Purely negative adjacent relation statement | No promotion/drift from the negated occurrence alone | Local negative pass |
| RP09 | Mixed negated diagnostic + affirmative adjacent clause | Negated diagnostic exempt; adjacent blocker present | Mixed guard |
| RP10 | AO07 tainted relation unit | No license or polarity exemption provenance | No-salvage |

### 9.6 `run_rc2_hold7_counterfactual_cases` — H7SO01–H7SO07

Fixture source for all cases: immutable RC1 artifact parsed by `_section`, `_replay_alias_map`, `_replay_scope`, and a new optional RC2 legacy adapter. Each record must assert `source_contract_version="rc1_legacy_stored_object"`, `counterfactual_contract="final_method_rc2_acceptance_contract_v1"`, and unchanged raw-answer hash.

| Case | Sample | Exact assertion | Expected RC2 counterfactual blocker |
|---|---|---|---|
| H7SO01 | P30_NEW_01 | Missing-edge polarity corrected; primary obligation still unresolved unless exactly attached; other untyped units visible | Blocked |
| H7SO02 | QV3_006 | Negative actions non-hard; material untyped disclosures remain | Blocked |
| H7SO03 | P30_NEW_04 | Grouped units tainted/empty; primary P1 omitted; genuine action | Blocked |
| H7SO04 | QV3_013 | Negated diagnostic corrected; raw trace mismatch and genuine action remain | Blocked; no attachment due structure fail |
| H7SO05 | P30_NEW_03 | Effective partial false; no global partial blocker; domain review untyped | Blocked |
| H7SO06 | QV3_019 | Citation hard fail unchanged; no attachment/canonicalization | Blocked |
| H7SO07 | P30_NEW_05 | Negated automatic/diagnostic corrected locally; primary/adjacent/trace/action blockers remain | Blocked |

These are RC2 counterfactual evaluations of stored RC1 objects. They do not overwrite, rename, rescore, or redefine the RC1 0/7 result.

### 9.7 `run_rc2_protected_regression_cases` — PR01–PR10

| Case | Fixture source | Exact assertion | Protection |
|---|---|---|---|
| PR01 | IX/AO malformed/grouped/nested fixtures | All candidate/binding/attachment/provenance fields empty | Malformed no-salvage |
| PR02 | Invalid local alias fixture | Same empty authority plus raw hard fail | Invalid no-salvage |
| PR03 | Direct global ID and hallucination fixtures | Citation/hallucination blocker; attachment unevaluated | Hard fail |
| PR04 | Mixed valid+invalid same unit | Whole unit tainted, clean alias not salvaged | AO07 invariant |
| PR05 | Ambiguous endpoint/path fixtures | No selected relation/attachment | Ambiguity fail-closed |
| PR06 | P30_NEW_04 stored fixture | Primary P1 active independent of tainted units | Primary guard |
| PR07 | Clean/inactive non-primary synthetic fixtures | Only raw exact activation changes active set | Exact activation only |
| PR08 | P30_NEW_05 stored fixture | Primary substitution and adjacent blockers retained | Conflict guard |
| PR09 | QV3_019 stored fixture | Citation hard fail; zero candidate attempts | Citation protection |
| PR10 | Recorded RC1 hashes/tag/artifact/wrapper plus auto metrics | Identity unchanged; raw auto surface separate from emission | RC1/legacy protection |

Mapped total: **77/77**.

## 10. Planned implementation stages and first-mismatch stops

One bounded implementation, with no second revision in the same authorization:

1. **Schema/effective authority:** add immutable schema, dual runner fields, active/effective helpers, compatibility defaults, serializer fields. Run only newly authorized static/unit matrix subset when implementation is later authorized. First mismatch stops.
2. **Attachment disabled audit:** build global matching/refusal audits with `enabled=false`; prove no decision changes and all refusal codes. First mismatch stops.
3. **Attachment allow/refuse:** enable plan evaluation and exact matching; candidate still not selected until stage 4. First mismatch stops.
4. **Candidate revalidation:** in-memory attachment, deterministic trace reconstruction, complete revalidation, raw preservation, mutually exclusive boundary canonicalization. First mismatch stops.
5. **Action polarity:** taxonomy shared occurrence authority consumed by runner/controller. Genuine/mixed positive protections must pass first. First mismatch stops.
6. **Relation polarity:** negated occurrence exemption with affirmative/adjacent/primary guards. First mismatch stops.
7. **New 77 cases:** require 77/77. No expected modification after a mismatch.
8. **Existing no-API gates and stored replay:** only after 77/77, in the previously frozen order. First mismatch stops; no second revision and no expected edits.

No phase authorizes API/model/retrieval/dry-run or writing a provider artifact.

## 11. Existing gate plan

After RC2 77/77, run under separate implementation authorization:

1. generation protocol GP 9/9;
2. failure atomicity FA 6/6;
3. IX 10/10;
4. AO 19/19;
5. CP 7/7;
6. PB 8/8;
7. M18 3/3;
8. C01/C02 2/2;
9. synthetic 35/35 contract cases;
10. method 18/18 contract cases;
11. typed safety 10/10;
12. regressions 86/86;
13. immutable stored replay 7/7 samples and 15/15 assertions;
14. manual stored-object replay 7/7 samples and 8/8 assertions.

Stored replay only; no provider, model, retrieval, or dry-run. Existing expected values are immutable.

## 12. Exact planned file surface

### Production

1. `evidence_constrained_explanation_controller_v1.py`.
2. `run_evidence_constrained_path_tests_v3.py`.
3. `semantic_boundary_taxonomy.py` — necessary shared occurrence authority, not optional after static code-map review.

### Validation

4. `results_v3/min_exec_v1/validate_bounded_final_method_controller_contract_alignment.py`.

### Report allowed in a future implementation authorization

- One RC2 implementation/no-API validation report, path to be specified by that authorization.

No changes planned for evaluation, prompt, protocol, wrapper, structured/no-retrieval runners, questions, knowledge, paths, expected, or RC1 artifacts.

If implementation proves any excluded production file necessary, stop with `blocked_by_RC2_implementation_authority_or_surface_gap`; do not expand scope implicitly.

## 13. Diff/audit constraints

- No sample ID in production branching; sample IDs occur only in validation fixtures and stored-object protection assertions.
- No new alias regex/parser; reuse `scan_alias_surfaces` occurrence kinds/spans.
- No fuzzy semantic binding, embeddings, topic similarity, or global natural-language attachment.
- No global detector loosening; all exemptions are occurrence-local and preserve independent affirmative contributions.
- No change to existing completion wrappers or generation parameters.
- No RC1 file rewrite or migration.
- Dataclass additions must be immutable, appended/defaulted where compatibility requires, and serialized deterministically with sorted JSON keys.
- Legacy audit families remain present; RC2 audit is additive/versioned.

## 14. Stop conditions

Stop the future implementation immediately if:

- citation occurrence spans are unavailable at the ClaimUnit boundary;
- active authority cannot be frozen before attachment without circularity;
- global matching is not uniquely deterministic;
- governance-only classification cannot use a closed literal set;
- taxonomy cannot be the sole new action/relation occurrence authority;
- relation polarity cannot exempt only a negated occurrence;
- candidate trace cannot be rebuilt uniquely from selected body first-use order;
- any candidate requires repairing raw trace structure;
- attachment and boundary canonicalization must be chained;
- P30_NEW_03 would require path metadata changes;
- any protected invariant changes;
- evaluation, prompt, protocol, wrapper, another runner, data, expected, or RC1 must change;
- any stage's first expected assertion mismatches.

## 15. Unresolved blockers and readiness

Unresolved blockers: none. Static source inspection confirms:

- authoritative citation spans and ClaimUnit boundaries are available;
- active resolution and binding audits are controller-local;
- dual frozen metadata can be populated by the evidence runner without data changes;
- taxonomy already owns shared occurrence qualification and can own both action/relation polarity;
- artifact serialization and RC1 optional-field replay adapters have bounded call sites;
- the implementation can remain within the three production files plus one validation harness.

Readiness decision: `ready_for_one_bounded_RC2_acceptance_path_contract_implementation`
