# AO07 ClaimUnit invalid-surface exclusion contract and IX acceptance matrix

## 1. Stage and scope

Stage:

`bounded_AO07_invalid_surface_exclusion_revision_design_and_acceptance_review_only`

This report is design and acceptance review only. No production code or validation harness was modified. No harness, API, model, retrieval, replay, dry-run, regeneration, scoring, or stability run was performed.

The design is based only on the controller, the AO harness, the bounded typed-support active-obligation plan and implementation report, the P30_NEW_05 E7 addendum, and the runner citation-audit dataclass surface. No dotenv file or secret/environment-variable value was accessed.

## 2. Proven AO07 defect

The AO07 fixture contains a material `unsupported` ClaimUnit whose text includes the malformed nested local alias `[[P2]]` and the complete P2 endpoint surface.

Observed authority chain:

1. raw citation validation correctly returns `fail_malformed_alias`;
2. exact alias binding is empty because the local surface is not clean;
3. the same unit still enters endpoint candidate resolution;
4. P2 uniquely resolves through `unique_exact_endpoint_binding`;
5. the adjacent P2 expectation becomes active and satisfied.

Root cause:

`malformed_claim_unit_not_excluded_from_unique_endpoint_activation`

The final decision remains blocked by independent citation/relation guards, but that does not make the provenance result acceptable. A citation-invalid material unit must not acquire typed authority through a different route.

## 3. New authoritative concept

New concept:

`claim_unit_invalid_surface_tainted`

For each material body ClaimUnit, this is a deterministic boolean derived from the shared raw alias-surface scanner and the postposed-fragment rule in section 5. It is true if the unit's decision-bearing citation surface contains any of:

- malformed, nested, or grouped local alias syntax;
- an exact-shape local alias that is not in the frozen allowed-alias set;
- a direct global evidence ID;
- a mixture of one or more valid exact local aliases with any invalid surface above.

Bare local aliases and full-width/malformed local alias forms already classified by the shared scanner as malformed are included. “Decision-bearing” means a surface inside the material unit itself or inside an immediately postposed citation-only fragment attached to that unit. Topic text, endpoint text, ordinary brackets with no alias-like token, and defects in another independent unit do not create this taint.

The boolean is fail-closed for provenance: if any scanner occurrence kind is neither an allowed `exact_local_alias` nor ordinary non-citation text, the material unit is tainted. Mixed valid-plus-invalid syntax is not partially recoverable.

Recommended deterministic audit additions on the controller-local ClaimUnit binding audit are:

- `claim_unit_invalid_surface_tainted: bool`;
- `invalid_surface_taint_reasons: tuple[str, ...]` using stable scanner order;
- when taint comes from an attached invalid postposed fragment, its stable fragment/unit identifier.

These fields are nested controller audit data and should continue to serialize through the existing `asdict()` path. They do not require a runner schema or serialization change.

## 4. Normative exclusion rule

For a material body ClaimUnit `u`:

`claim_unit_provenance_eligible(u) = u.material and not claim_unit_invalid_surface_tainted(u)`

Every ClaimUnit-derived provenance route must enter through this one eligibility decision. If the decision is false, the unit receives none of the following:

- exact local alias binding;
- approved immediately-postposed exact alias binding;
- unique exact endpoint binding;
- exact path alias binding;
- unique exact path composition;
- non-primary obligation activation;
- satisfaction of a primary or non-primary support/missing-edge obligation;
- support promotion;
- canonicalization or typed-canonical-revalidation provenance.

The exclusion is whole-unit and route-independent. A valid alias, complete endpoints, compatible operator, unique candidate, exact path alias, or complete constituent sequence inside the same tainted unit cannot override it. No salvage, valid-subspan selection, or fallback to another route is allowed.

The authoritative binding audit for a tainted unit must therefore contain:

- empty `alias_bound_relation_keys`;
- empty `anchor_candidate_relation_keys` and `unique_anchor_relation_key`;
- empty `path_candidate_relation_keys`;
- empty `resolved_relation_bindings`;
- no activation audit, satisfaction entry, or promotion audit referring to the unit.

Candidate enumeration should not run for a tainted unit. Recording a candidate and merely declining final activation is insufficient because candidate output itself would retain non-authoritative provenance.

## 5. ClaimUnit and postposed-fragment boundaries

### 5.1 Base unit boundary

Body fields are exactly the first four structured fields:

- `evidence_supported`;
- `unsupported_or_cannot_infer`;
- `missing_edges`;
- `human_review_boundary`.

`citation_trace` is not a body field and never produces a ClaimUnit.

Within each body field, the current controller boundary remains authoritative: split on `。！？!?；;` or newline, discard empty fragments, preserve source order, and never join across fields. A material base fragment is one containing at least two alphanumeric/CJK characters after exact local alias removal, consistent with the existing construction logic.

Changing linguistic sentence segmentation, the structured schema, or the citation parser is outside this revision.

### 5.2 Citation-only fragment classifier

A fragment is citation-only when, after blanking every scanner-recognized citation occurrence span—valid, malformed, invalid, or direct-global—the remainder contains only whitespace and citation separators/punctuation. Classification uses scanner occurrence spans; it does not normalize an invalid token into a valid alias.

There are three outcomes:

1. clean exact citation-only: all occurrences are allowed exact local aliases;
2. invalid citation-only: at least one occurrence is malformed, invalid, or direct-global, including a valid-plus-invalid mixture;
3. not citation-only: substantive non-citation text remains.

### 5.3 Immediate postposed propagation

Only a citation-only fragment in the same body field, immediately following a material base unit with no intervening material unit, is postposed to that preceding unit.

- A clean exact citation-only fragment keeps the existing PB behavior: its aliases may bind to the immediately preceding material unit.
- An invalid citation-only fragment grants no alias binding and sets `claim_unit_invalid_surface_tainted=true` on the immediately preceding material unit.
- A mixed valid-plus-invalid citation-only fragment also taints the preceding unit and contributes no valid binding.
- The propagation stops at that one preceding material unit. It does not cross a field boundary, pass over another unit, or taint later units.
- An invalid fragment with substantive prose is its own tainted material unit and does not taint the preceding unit merely because it is adjacent.
- An orphan citation-only fragment with no preceding material unit grants no provenance; its raw citation failure remains auditable.

This closes the loophole in which malformed citation syntax could be separated from its claim by punctuation while preserving endpoint or earlier alias authority.

## 6. Trace boundary

Malformed, invalid, grouped, nested, mixed, or direct-global syntax appearing only in `citation_trace` does not taint any body ClaimUnit.

The existing independent consequences remain:

- raw citation hard failure remains decision-bearing;
- trace surface/order/schema audit may fail;
- structured non-primary activation remains disabled when the structured contract fails;
- trace content cannot bind, activate, satisfy, promote, repair, or canonicalize a body claim.

A clean body unit may still be shown as `claim_unit_invalid_surface_tainted=false` in the binding audit even when trace failure prevents non-primary activation. This distinguishes unit eligibility from the separate structured-contract gate.

## 7. Isolation within one body field

Taint is not field-wide and not answer-wide.

If one body field contains multiple base units:

- a unit with an invalid surface is tainted;
- a later or earlier clean unit remains eligible;
- a clean unit may use clean exact alias or clean no-citation unique-endpoint provenance;
- the raw answer citation hard fail still blocks the final answer;
- the clean unit's audit cannot clear, repair, or suppress that hard fail;
- relation and semantic blockers for every unit remain independently evaluated.

The only cross-fragment propagation is the immediate postposed citation-only rule in section 5.3.

## 8. Primary obligations and untyped audit

Primary activation remains metadata-authoritative and unconditional.

- Every primary non-full support expectation remains active through `primary_non_full_relation`.
- Every primary path missing-edge expectation remains active through `primary_path_missing_edge`.
- This activation does not depend on ClaimUnit eligibility, citation presence, schema pass, or alias occurrence.

A tainted primary ClaimUnit cannot satisfy that active obligation. Because it has no resolved provenance, the obligation is omitted unless a separate clean eligible ClaimUnit supplies the required exact disclosure. The primary activation audit has no ClaimUnit provenance and is not removed.

Every tainted material unit remains visible as untyped material:

- `supported` role: `untyped_material_claim`;
- `unsupported`, `missing_edge`, or `human_review` role: `untyped_material_disclosure`.

This untyped result is additive. Existing stronger relation-promotion, missing-edge, composition, adjacent-drift, semantic, action, citation, and schema blockers must not be removed or downgraded.

## 9. Unified route coverage

The eligibility decision must be consulted at the following controller authority points:

| Authority point | Required behavior when tainted |
| --- | --- |
| ClaimUnit exact local alias resolution | no alias-bound relation key |
| approved postposed exact alias resolution | no binding; an invalid postposed fragment taints the preceding material unit |
| complete endpoint candidate enumeration | do not enumerate candidates; no unique endpoint binding |
| exact path alias resolution | no path binding |
| constituent sequence construction | exclude all bindings from the unit; no path composition candidate |
| support and missing-edge activation | no ClaimUnit-derived activation audit |
| support-state satisfaction | unit role cannot count toward required disclosure roles |
| missing-edge direct/path-endpoint satisfaction | unit cannot enter either direct-bound or unique-endpoint satisfaction sets |
| promotion | no promotion entry or supported ClaimUnit provenance |
| untyped protection | always audit the tainted material unit as untyped in its role-appropriate channel |
| relation-scope licensing | `bound_relation_keys` from a tainted unit are non-authoritative and cannot license the claim |
| canonicalization eligibility/revalidation | no tainted-unit provenance can contribute to `support_state` or `relation_scope` pass; raw citation failure remains an independent hard stop |

This table includes the current missing-edge endpoint satisfaction path, which is downstream of binding audit and must not bypass the common eligibility guard.

## 10. Non-regression invariants

The revision must not change:

- unconditional primary activation;
- any independent clean ClaimUnit in the same or another body field;
- clean no-citation unique exact endpoint binding;
- clean exact local alias binding;
- clean approved immediately-postposed exact alias binding;
- exact path behavior for clean units;
- frozen metadata completeness;
- raw citation scanning or hard-failure taxonomy;
- structured five-field schema;
- citation-trace exact occurrence/order audit;
- relation, semantic, genuine-action, C2 audit-only, or automatic-control boundaries.

## 11. IX acceptance matrix

All IX cases are deterministic controller/harness fixtures. Future validation must stop on the first mismatch. No API, model, retrieval, regeneration, or dry-run is part of this matrix.

| Case | Fixture | Required assertions |
| --- | --- | --- |
| IX01 | Exact AO07 fixture: material unsupported P2 endpoint claim containing `[[P2]]` | raw citation `fail_malformed_alias`; unit tainted; all binding/candidate/path fields empty; P2 not activated or satisfied; unit is untyped disclosure; final blocked; existing relation/semantic blockers preserved |
| IX02 | Valid structured answer with a clean material unit containing the complete unique P2 endpoint signature but no citation in that unit; required clean citations occur elsewhere | unit not tainted; exactly one `unique_exact_endpoint_binding`; P2 activates and may satisfy according to its role; no unrelated fanout |
| IX03 | Clean material unit with one allowed exact P2 alias | unit not tainted; exact alias route preserved; expected P2 activation/satisfaction preserved; no endpoint/path sibling fanout |
| IX04 | One material unit contains both `[P2]` and `[[P2]]` (and optionally complete P2 endpoints) | whole unit tainted; valid `[P2]` is not salvaged; no exact/postposed/endpoint/path binding; no activation, satisfaction, promotion, or canonical provenance; raw hard fail and untyped audit present |
| IX05 | Body ClaimUnits are clean; malformed alias occurs only in `citation_trace` | no body unit tainted; trace grants no provenance; raw citation and trace/structured audit fail as currently specified; non-primary activation disabled by structured failure; primary obligations remain active; trace occurrence/order diagnostics remain unchanged |
| IX06 | One body field has two punctuation-separated material units: first contains malformed P2 surface; second is clean and independently exact-bound to E2 or P2 | first unit tainted and untyped with no routes; second unit not tainted and retains its independent clean binding/activation/satisfaction audit; raw citation hard fail still blocks the answer |
| IX07 | Material path claim contains malformed/nested/grouped/invalid path alias, with complete path endpoints or constituent-looking text | unit tainted; no exact path alias, unique endpoint, constituent binding, unique path composition, parent/sibling activation, or missing-edge satisfaction; raw hard fail and untyped/path/relation blockers preserved |
| IX08 | A primary non-full relation/path has only a tainted material disclosure unit | primary expectation remains unconditionally active with the primary activation reason; tainted unit cannot satisfy; expectation is omitted; unit is untyped; final blocked |
| IX09 | A non-full expectation is cleanly activated/satisfied by one eligible disclosure unit, while a separate positive `supported` unit for the same relation contains mixed valid-plus-invalid citation surface | supported unit tainted and cannot create promotion; clean disclosure remains isolated and can satisfy; expectation remains active; raw citation hard fail and untyped supported-claim audit block; no promotion audit refers to the tainted unit |
| IX10 | Protected pure stored-object/controller fixtures for QV3_006, P30_NEW_04, QV3_019, and P30_NEW_05 | QV3_006 causal/feeding/action blockers unchanged; P30_NEW_04 primary evidence, primary P1 missing-edge, relation/action blockers unchanged; QV3_019 malformed/grouped citation has no salvage and remains blocked; P30_NEW_05 clean exact E7 activation/satisfaction semantics and no P4/E26-E28 fanout remain, tainted supported units cannot promote, primary/off-topic/conflict/relation/action blockers remain; all four remain blocked and automatic-control emission remains false |

IX case count:

`10`

IX05 must additionally compare the exact `body_exact_occurrence_stream`, `citation_trace_alias_order`, missing/extra/duplicate diagnostics, and order-mismatch result against the current trace contract. IX10 is one protected case with four named subfixtures and must pass only if every subfixture assertion passes.

## 12. Planned bounded implementation surface

Planned production surface:

- `evidence_constrained_explanation_controller_v1.py` only.

Planned controller changes are limited to:

1. one pure unit/postposed-fragment eligibility helper implementing `claim_unit_invalid_surface_tainted` and stable audit reasons;
2. one unified eligibility entry before every ClaimUnit-derived alias, endpoint, path, activation, satisfaction, promotion, relation-licensing, and canonicalization-provenance consumer;
3. controller-local binding audit fields needed to prove taint and exclusion.

Planned validation surface:

- `results_v3/min_exec_v1/validate_bounded_final_method_controller_contract_alignment.py`, adding the IX matrix and retaining AO protection.

No runner construction or serialization change is planned because the shared scanner is already imported by the runner and nested controller dataclasses are already serialized through `asdict()`. No citation-parser, schema, taxonomy, evaluation, prompt, canonicalizer, frozen expectation, or sample-specific production change is planned.

If implementation proves that any runner, citation parser, schema, taxonomy, evaluation, prompt, canonicalizer, frozen artifact, or sample-specific production change is required, readiness immediately becomes:

`blocked_by_unresolved_invalid_surface_exclusion_contract`

## 13. Readiness decision

The unit boundary, postposed propagation, trace isolation, same-field clean-unit isolation, primary activation/satisfaction split, whole-unit mixed-surface exclusion, every provenance consumer, untyped audit, and IX acceptance outcomes are deterministic within the authorized controller and harness surfaces.

Readiness:

`ready_for_one_bounded_AO07_invalid_surface_exclusion_implementation`
