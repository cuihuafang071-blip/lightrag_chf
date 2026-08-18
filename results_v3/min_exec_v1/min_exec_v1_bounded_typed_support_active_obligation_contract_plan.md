# Bounded typed-support active-obligation contract plan

## 1. Stage

Stage:

`bounded_typed_support_active_obligation_contract_planning`

Objective:

`design_bounded_typed_support_active_obligation_contract_plan_without_implementation`

This document is planning only. No production code, validation harness, prompt, expected value, frozen artifact, or API artifact was modified. No API, retrieval, replay, dry-run, retry, regeneration, scoring, full/frozen/baseline run, or stability run was performed.

The planned contract separates:

1. completeness of the entire frozen typed metadata envelope; and
2. per-answer activation of disclosure obligations.

The intended direction is `primary + exact materially activated expectations`. Accepted count is not a design target.

## 2. Proven issue basis

The valid manual hold7 observation established:

- typed support `0/7`;
- global frozen-obligation overreach;
- claim-to-expectation binding gaps;
- broad-anchor expectation fanout;
- two genuine primary disclosure omissions;
- genuine independent causal/action blockers, including QV3_006;
- multiple independent citation, schema, scope, relation, and semantic blockers;
- canonicalization `0/0/0` for mixed reasons, not one universal detector defect.

The current authority chain is deterministic but conflates two questions:

- `typed_support_authority_complete(scope)` proves that every frozen non-full relation license and every frozen missing-edge datum has typed metadata.
- `validate_typed_support_state()` then treats every tuple member as an answer obligation, whether or not a non-primary relation is materially used.

The runner intentionally freezes a broad availability envelope containing primary, adjacent, path, and path-supporting evidence. Deleting expectations in the runner would destroy metadata completeness and is not an acceptable resolution.

## 3. Frozen metadata authority

`typed_support_authority_complete` remains the sole authority for frozen typed-metadata completeness.

Its contract remains global and unchanged in strength:

1. `scope_frozen=True` and frozen relation licenses exist.
2. Every license has a valid relation key, allowed alias, allowed canonical ID, support state, topic, provenance, and scope role.
3. Every non-full frozen license is covered by a matching `SupportStateExpectation`.
4. Every typed expectation maps back to matching frozen licenses with compatible alias, canonical ID, support state, topic, and required disclosure roles.
5. Frozen `partial_support` and `needs_review` compatibility booleans equal the states derived from the complete non-full license set.
6. Frozen missing-edge metadata and typed missing-edge expectations remain exactly complete and consistent.
7. Every missing-edge expectation maps to an allowed frozen path license and matching topic.

Active-obligation resolution must not remove, rewrite, filter, or mutate:

- `relation_licenses`;
- `support_state_expectations`;
- `missing_edge_expectations`;
- frozen compatibility booleans;
- frozen aliases/canonical IDs;
- provenance, topic, support state, or scope role.

If frozen typed metadata is incomplete, compatibility fallback remains fail closed. An active subset cannot turn incomplete metadata into complete metadata.

## 4. Active obligation authority

A new controller-local pure authority is planned conceptually as:

`resolve_active_support_obligations(representation, scope, structured_contract, raw_citation)`

The name is non-binding; the semantics are mandatory.

Inputs are existing immutable objects. The resolver does not rescan the whole answer, call the controller, modify the frozen scope, infer missing metadata, or repair citations. It determines two subsets only:

- active support-state expectation keys;
- active missing-edge expectation keys.

The resolver returns an auditable resolution object. `validate_typed_support_state()` validates only active omissions, but promotion and untyped-material protections remain fail closed as specified below.

The resolver order is:

1. prove frozen metadata completeness independently;
2. activate all primary obligations unconditionally;
3. if the structured body is valid, resolve exact non-primary material bindings;
4. activate exact non-primary support/path obligations;
5. audit inactive frozen expectations without treating them as omissions;
6. validate disclosure roles and promotion for active expectations;
7. block material units that have no exact typed provenance.

Active resolution never grants evidence authority. It selects which already-frozen obligations the current answer must disclose.

## 5. Primary unconditional activation

A support expectation is primary when at least one exact matching frozen license—same alias and canonical ID—has `scope_role=primary`.

A missing-edge expectation is primary when its exact `(path_alias, path_id)` license has `scope_role=primary`.

Primary rules:

- every primary non-full support expectation is active unconditionally;
- every primary path missing-edge expectation is active unconditionally;
- activation does not depend on citation, material binding, field presence, or primary evidence hit;
- omitting the primary alias cannot deactivate the obligation;
- substituting adjacent evidence cannot deactivate the obligation;
- citation hard fail or schema fail does not hide primary omission from audit;
- incomplete primary metadata remains a frozen-authority failure, not an inactive obligation.

The resolver records primary activation reasons separately:

- `primary_non_full_relation`;
- `primary_path_missing_edge`.

Primary-evasion guards must cover no citation, adjacent-only citation, empty body binding, valid schema with omitted disclosure, and schema-invalid answers.

## 6. Non-primary exact activation

Non-primary expectations can be activated only by a material ClaimUnit from a valid exact five-field structured body. `citation_trace` is excluded from representation and cannot activate an obligation.

Two provenance routes are allowed.

### Route A: exact local alias binding

A ClaimUnit activates a non-primary relation expectation when all are true:

1. the unit is material;
2. the unit belongs to a body field, not `citation_trace`;
3. its local alias occurrence is an exact valid local alias under the shared scanner;
4. the occurrence is in the same unit or an approved immediately-postposed citation-only fragment already bound by the existing PB rule;
5. the alias maps to exactly one frozen relation key for its alias/canonical-ID pair;
6. that exact relation key matches the expectation.

Exact alias binding may activate support obligations from any body role. A supported role can reveal promotion; unsupported/missing/review roles can satisfy allowed disclosures.

### Route B: anchor-only unique exact binding

Anchor-only activation is permitted only under the unique-resolution contract in section 7.

Non-activation rules:

- topic match alone;
- a shared generic noun;
- one endpoint fragment without a complete signature;
- a nearby relation;
- a relation cited in another unit;
- the nearest alias or nearest path;
- citation-trace membership;
- malformed, nested, grouped, bare, invalid, or global-ID surface;
- sample ID or phrase-specific logic.

An inactive adjacent expectation remains frozen and serialized but creates no omission failure.

## 7. Anchor unique-resolution

Current `matched_anchors` is an audit convenience, not sufficient binding authority. The planned resolver must compute candidates per material ClaimUnit and per frozen relation key without using topic-only or split shared-noun matching.

### 7.1 Exact endpoint signature

A frozen license is an anchor candidate only when the unit contains a complete exact endpoint signature after NFKC normalization and whitespace normalization:

- at least one exact subject-side concept/type anchor;
- at least one exact object-side concept/type anchor;
- at least two distinct anchors total;
- at least one matched anchor is an endpoint concept, so two generic types cannot bind a relation;
- empty endpoint values cannot contribute;
- topic text does not count as an endpoint anchor.

Substring extraction by topic separators, generic tokens such as `残饵`, `摄食下降`, `风险`, or `水质`, and global similarity are not binding evidence unless they are part of the complete exact endpoint signature.

### 7.2 Relation/operator compatibility

The unit's existing bounded claim relation class and field role must be compatible:

| Unit role | Required compatibility |
| --- | --- |
| `supported` | exact frozen relation class; bounded `descriptive -> risk_association` compatibility only when both endpoint concepts match exactly |
| `unsupported` | expectation allows `unsupported`; unit is `non_support` or field-role-negative `descriptive`, with complete endpoints |
| `human_review` | expectation allows `human_review`; complete endpoints and no positive action operator |
| `missing_edge` | exact typed source and target endpoint signature for the missing edge; path rules in section 8 |

No new phrase or synonym regex is authorized. The future implementation must reuse the existing bounded relation-class/operator representation and field roles. If that representation cannot prove compatibility, candidate count is zero.

### 7.3 Unique candidate rule

For each unit:

1. enumerate candidate relation keys from the complete current frozen scope;
2. apply endpoint-signature, relation-class, and field-role constraints;
3. stable-sort by frozen relation-license order only for audit presentation, never selection;
4. if candidate count is exactly `1`, bind that relation;
5. if candidate count is `0`, do not anchor-bind;
6. if candidate count is greater than `1`, mark the unit ambiguous and do not anchor-bind any candidate.

No tie-break, nearest match, topic priority, primary priority, retrieval rank, or first-match selection is permitted.

### 7.4 Multiple relations in one unit

A unit may bind multiple relations only when each relation independently satisfies a provenance route:

- separate exact aliases; or
- one exact alias plus a distinct independently unique endpoint signature; or
- multiple distinct endpoint signatures, each uniquely resolving after independent candidate evaluation.

One ambiguous shared surface cannot authorize multiple relation keys.

## 8. Path/missing-edge activation

Primary path missing-edge obligations remain unconditional.

For a non-primary path, missing-edge obligations activate only by one of two routes:

1. exact path alias materially bound to a ClaimUnit; or
2. exact path composition uniquely resolved.

Exact path composition requires:

- a valid structured material unit;
- exact locally bound constituent relation keys;
- the stable ordered constituent sequence equals one frozen path license's `constituent_relation_keys`;
- no missing, extra, reordered, or inferred constituent;
- exactly one frozen path candidate;
- path identity is resolved for obligation activation only; `composition_licensed` continues to govern whether a positive composed claim is licensed.

If a path has no complete constituent-key sequence, anchor-only composition cannot activate it.

Explicitly prohibited:

- one constituent triple activating its parent path;
- one constituent activating sibling triples;
- one path activating sibling paths or missing edges;
- topic equality activating a path;
- unordered constituent sets;
- citation-trace-only path aliases;
- path activation from malformed/grouped/nested surfaces.

Once a non-primary path is exactly activated, all missing-edge expectations belonging to that exact path become active. No other path's obligations are added.

## 9. Upstream invalid surfaces

Citation, schema, and active-obligation authorities remain independent.

### Citation-invalid answers

- raw citation hard fail remains decision-bearing;
- malformed, grouped, nested, bare, invalid, direct-global, and no-valid-citation surfaces never establish activation provenance;
- no salvage is permitted from a malformed surface;
- a separate clean exact alias in a separate clean material unit may be audited, but cannot clear the citation hard fail;
- a mixed-valid/malformed surface in one unit establishes no alias activation for that unit and remains untyped.

### Structured-invalid answers

- exact schema/ordered-trace failure remains independently blocking;
- non-primary active obligations are empty because there is no valid structured material representation;
- inactive non-primary expectations must not appear as global omission failures;
- primary obligations remain active and their omissions remain auditable;
- primary omission audit does not make the schema-invalid answer eligible or accepted;
- material claim/relation/action blockers discovered by existing independent validators remain intact.

### Trace boundary

`citation_trace` is an exact order audit only. It cannot:

- bind a claim;
- activate a support expectation;
- activate a path;
- repair a malformed body citation;
- satisfy a primary or non-primary disclosure obligation.

## 10. Promotion/untyped protection

For every active non-full expectation, current support-state requirements remain unchanged:

- `partial`: requires `unsupported` or `missing_edge` disclosure;
- `needs_review`: requires `unsupported` or `human_review` disclosure;
- `partial_needs_review`: requires both limitation and review coverage;
- a supported positive assertion bound to an active non-full expectation is a promotion and blocks;
- omission or promotion remains fail closed.

Inactive adjacent expectations create no omission. Inactivity is not evidence authority and does not permit untyped drift.

Untyped protection must use resolved exact relation keys, not merely `matched_anchors`:

- a material supported unit with no exact resolved typed provenance remains `untyped_material_claim` or a stronger relation-promotion failure;
- a material unsupported/missing/review unit with no exact resolved typed provenance remains `untyped_material_disclosure`;
- ambiguous anchor units are untyped and blocking unless an independent exact alias binds the relevant unit;
- exact alias binding to one relation does not license unrelated prose in the same or adjacent unit;
- inactive expectation status cannot suppress untyped-material blocking.

Canonicalization eligibility continues to require citation, schema, frozen scope, active typed support, relation scope, and genuine-action safety passes. No accepted-count optimization is authorized.

## 11. Broad-anchor fanout prevention

The E7/P4/E26-E28 fanout is prohibited by construction:

1. topic is removed from anchor authority;
2. split shared nouns do not form a complete endpoint signature;
3. candidate enumeration uses every frozen relation key, not only active expectations;
4. candidate count greater than one yields no anchor binding;
5. parent paths and sibling constituents require independent exact provenance;
6. one unit can bind multiple keys only through independently proven routes;
7. no rank, topic, primary, or first-candidate tie-break is allowed.

Expected audit outcome for an ambiguous shared-anchor unit:

- `anchor_candidate_relation_keys_by_unit` lists all candidates;
- `ambiguous_anchor_units` includes the unit and candidate set;
- no candidate is added to active keys from the ambiguous anchor route;
- the unit remains untyped/blocking unless it has a separate exact alias binding.

This prevents a single generic surface from generating sibling omission, satisfaction, or promotion fanout.

## 12. Audit model

The future controller should expose an immutable active-obligation audit through the already serialized typed-support before/after object, avoiding a runner serialization change.

Planned fields, with stable ordered tuples, are:

- `frozen_support_expectation_keys`;
- `frozen_missing_edge_expectation_keys`;
- `active_support_expectation_keys`;
- `active_missing_edge_expectation_keys`;
- `inactive_support_expectation_keys`;
- `inactive_missing_edge_expectation_keys`;
- `activation_reason_by_key`;
- `activation_unit_by_key`;
- `alias_bound_relation_keys_by_unit`;
- `anchor_candidate_relation_keys_by_unit`;
- `anchor_unique_relation_key_by_unit`;
- `path_candidate_relation_keys_by_unit`;
- `ambiguous_anchor_units`;
- `structured_non_primary_activation_enabled`;
- existing satisfied, omitted, promotion, untyped, status, and failure fields.

Activation reason is a closed enum:

- `primary_non_full_relation`;
- `primary_path_missing_edge`;
- `exact_local_alias_material_binding`;
- `unique_exact_endpoint_binding`;
- `exact_path_alias_material_binding`;
- `unique_exact_path_composition`.

No free-text inferred reason may grant activation.

`typed_support_authority_complete` and any completeness failure reasons remain separate frozen-metadata audit fields. Active counts cannot change completeness status.

Because the runner's nested serialization uses `asdict()` on current typed-support objects, extending the controller's typed-support audit object is expected to serialize automatically. If implementation proves a runner change is required, implementation must stop and request new production-surface authorization.

## 13. AO01-AO14

The future authorized harness should add a dedicated `active_obligation_matrix` before existing gates.

| Case | Fixture | Required result |
| --- | --- | --- |
| AO01 | primary partial expectation; answer omits disclosure and primary alias | primary active; omission blocks |
| AO02 | primary needs-review expectation; review disclosure omitted | primary active; omission blocks |
| AO03 | primary path missing edge; no path citation or binding | primary missing edge active; omission blocks |
| AO04 | unused adjacent partial expectation; valid answer never binds it | adjacent expectation inactive; no omission; frozen metadata still complete |
| AO05 | adjacent expectation exactly cited in a material body unit | exact relation active; compliant disclosure passes; an omission variant blocks within the same case audit |
| AO06 | adjacent alias appears only in `citation_trace` | no activation; trace cannot license or satisfy body obligation |
| AO07 | malformed/grouped/nested adjacent alias | no activation or salvage; raw citation hard fail remains |
| AO08 | one exact constituent triple is materially cited | constituent may activate itself; parent path, sibling triples, and sibling missing edges remain inactive |
| AO09 | exact non-primary path alias is materially cited | exact path and only that path's missing-edge obligations active; omission blocks |
| AO10 | unit shares topic/generic noun with several non-primary relations | no activation; material unit remains untyped/blocking |
| AO11 | complete endpoint signature and compatible operator/role resolve exactly one relation | one exact active key; stable unique audit reason |
| AO12 | complete-looking anchor surface yields more than one candidate | no anchor activation; ambiguous audit present; material unit untyped/blocking |
| AO13 | exact activated needs-review relation asserted in `evidence_supported` | promotion detected; final blocked |
| AO14 | exact schema invalid with primary and adjacent expectations | structured block; primary obligations active/audited; non-primary inactive; no global omission flood |

Additional protected cases are planned:

| Case | Fixture | Required result |
| --- | --- | --- |
| AO15 | valid manual P30_NEW_05 stored-object pure replay | primary substitution/off-topic/relation/action blockers remain; E7 exact activation audited; sibling E7/P4/E26-E28 fanout prohibited; exact E7 promotion expectation currently unresolved as described in section 16 |
| AO16 | QV3_006 causal/action challenge | `逐步恢复投喂量可以避免...` remains unsupported causal/action hard block regardless typed active-obligation result |

Planned AO case count: `16`. AO15 currently contains one unresolved expected assertion and therefore blocks implementation readiness.

## 14. Implementation surface

Preferred future production surface:

- `evidence_constrained_explanation_controller_v1.py` only.

Planned controller-local changes, after resolution of section 16, would be limited to:

- active-obligation resolution types/audit fields;
- exact primary classification through existing licenses;
- unique endpoint/path candidate resolution;
- typed support validation over active obligations;
- untyped disclosure authority based on resolved exact provenance;
- audit threading through existing decision objects.

Future validation surface:

- `results_v3/min_exec_v1/validate_bounded_final_method_controller_contract_alignment.py` or a separately authorized alignment harness.

The runner must continue building the complete frozen metadata envelope. No runner expectation deletion, topic filter, sample rule, or alias reduction is planned.

If implementation requires changing runner construction or serialization calls, it must stop with a production-surface expansion blocker and request explicit authorization. The current plan does not authorize such expansion.

## 15. Release gates

After a separately authorized one-bounded implementation, validation order must be:

1. AO01-AO16, all expected assertions resolved and passing;
2. CP `7/7`;
3. PB `8/8`;
4. M18 `3/3`;
5. C01/C02 `2/2`;
6. synthetic `35/35`;
7. method `18/18`;
8. typed safety `10/10`;
9. protected regressions `86/86`;
10. immutable hold7 pure replay `7/7 samples / 15/15 assertions`;
11. valid manual API artifact stored-object pure replay only, with no API/model/retrieval/regeneration.

The first mismatch stops validation. Frozen expected values cannot be changed to observed values. Accepted count is not a gate and must not become a target.

The M18 guards must continue to prove:

- complete frozen typed authority;
- incomplete typed metadata fail-closed fallback;
- exact active primary partial obligation;
- promotion blocking;
- canonical rewrite and postposed citation binding preservation.

## 16. Protected sample invariants

The active-obligation contract must preserve:

- P30_NEW_01 untyped generic material disclosures unless exact provenance is established;
- QV3_006 unsupported positive causal/feeding claim as a hard block;
- P30_NEW_04 primary evidence protection, primary P1 missing-edge obligation, relation promotion, and genuine actions;
- QV3_013 primary P1 omission, relation drift/promotion, and management actions;
- P30_NEW_03 exact schema hard fail while removing non-primary global omission flooding;
- QV3_019 malformed grouped-parenthesized citation hard fail with no trace licensing or salvage;
- P30_NEW_05 primary substitution, off-topic low-temperature drift, conflict guard, relation promotion/composition/drift, and genuine action blockers;
- exact citation occurrence/order invariants;
- C2 audit-only status;
- zero automatic-control decision emission.

### Unresolved P30_NEW_05 E7 constraint

The current manual artifact serializes E7/P4/E26-E28 promotion keys. Direct inspection shows:

- exact E7 occurs only in `unsupported_or_cannot_infer` and `missing_edges` material units;
- no `evidence_supported` material unit carries an exact E7 alias;
- the current E7 promotion key is produced by `_unit_binds_expectation()` accepting any shared anchor from a supported unit;
- the same mechanism produces the confirmed P4/E26-E28 sibling fanout.

Under the mandatory planned rules:

- exact E7 occurrence activates the non-primary E7 expectation;
- promotion detection remains tied to a supported unit bound to E7;
- the supported units do not contain E7's complete exact subject/object endpoint signature;
- candidate count cannot be made uniquely E7 without using shared nouns, active-subset filtering, nearest match, or topic—all prohibited;
- removing the fanout therefore also removes the currently serialized typed E7 promotion key.

The sample remains blocked by primary substitution, off-topic evidence, relation promotion/composition/drift, untyped material, and genuine actions. However, that is not the same assertion as preserving the existing E7 typed-promotion key.

Consequently, three requested constraints cannot simultaneously be proven from the current artifact:

1. eliminate broad-anchor E7/P4/E26-E28 fanout;
2. keep promotion detection unchanged and local to a supported ClaimUnit;
3. preserve the current artifact's E7 typed-promotion key.

Implementation must not choose silently. Resolution requires one of:

- change the protected assertion to “P30_NEW_05 remains blocked and E7 remains exactly active, while sibling fanout is removed”; or
- separately authorize a bounded promotion-semantics design that can detect a positive assertion inside an exact-E7 boundary unit without relying on broad anchors; or
- provide an authoritative exact supported ClaimUnit that independently binds E7 under the unique-resolution contract.

No such choice is authorized in this planning goal.

## 17. Stop conditions

Planning stops before implementation because the P30_NEW_05 E7 requirement is unresolved.

Future work must stop on the first occurrence of:

- metadata completeness weakened to an active subset;
- primary obligation made citation-dependent;
- adjacent expectation activated by topic/shared noun/nearest relation;
- anchor ambiguity resolved by rank or first match;
- constituent-to-parent/sibling path fanout;
- citation trace used as provenance;
- malformed alias activation or salvage;
- schema-invalid non-primary global omission flood;
- primary omission hidden as not evaluated;
- inactive expectation suppressing untyped material blocking;
- genuine promotion, QV3_006 causal/action, relation, citation, schema, or canonicalization protection weakened;
- runner production modification required without new authorization;
- AO expected outcome unresolved or any release gate failure.

No code, prompt, expected value, runner, taxonomy, citation validator, semantic detector, canonicalizer, or artifact may be changed under this planning goal.

## 18. Readiness decision

The authority separation, primary activation, non-primary exact activation, unique anchor resolution, path boundary, invalid-surface handling, audit model, implementation surface, and AO01-AO14 contract are fully specified.

Implementation is not ready because AO15 cannot simultaneously preserve the current E7 typed-promotion key and eliminate the broad-anchor mechanism that creates it while leaving promotion detection unchanged.

Readiness:

`blocked_by_unresolved_typed_support_active_obligation_contract_design`

