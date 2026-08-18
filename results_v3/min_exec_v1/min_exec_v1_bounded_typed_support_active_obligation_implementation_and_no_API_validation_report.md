# Bounded typed-support active-obligation implementation and no-API validation report

## 1. Stage

Stage:

`bounded_typed_support_active_obligation_contract_implementation`

One bounded implementation revision was performed. Validation then stopped at the first AO19 mismatch, as required.

No API, model, retrieval, hold7 dry-run, retry, regeneration, manual scoring, full/frozen/baseline run, or stability run was performed.

## 2. Authorization

Authorized production surface:

- `evidence_constrained_explanation_controller_v1.py`

Authorized validation surface:

- `results_v3/min_exec_v1/validate_bounded_final_method_controller_contract_alignment.py`

Created report:

- `results_v3/min_exec_v1/min_exec_v1_bounded_typed_support_active_obligation_implementation_and_no_API_validation_report.md`

No runner, taxonomy, evaluation, prompt, citation parser, schema validator, semantic detector, canonicalizer, knowledge, question, or expected matrix was modified in this revision.

## 3. Production diff

The controller revision added:

- `RelationBindingAudit`;
- `ClaimUnitBindingAudit`;
- `ObligationActivationAudit`;
- `ActiveSupportObligationResolution`;
- `SupportPromotionAudit`;
- active-obligation and promotion audit fields on `SupportStateValidation`;
- exact expectation-to-license and missing-path mapping helpers;
- complete endpoint-signature and bounded relation/role compatibility checks;
- stable per-ClaimUnit IDs;
- exact local/postposed alias binding audit;
- unique endpoint and exact constituent-sequence path candidate audit;
- `resolve_active_support_obligations()`;
- active-only omission validation;
- exact-supported promotion audit;
- exact-resolved untyped disclosure validation;
- structured contract threading into typed-support validation before and after canonicalization.

Baseline controller SHA256:

`cf32a8e3bf4864cc8ea5075fcd254135bf2d42498abdbe067a62587c2741759f`

Post-revision controller SHA256:

`49cf063e650c1942ba7bc7c2df8d23dcd34586df16f8fd290ce557eb07b826d6`

## 4. Metadata completeness

`typed_support_authority_complete()` was not weakened or filtered by active subsets.

The runner's complete frozen expectation construction was not modified. Incomplete typed metadata therefore remains governed by the existing fail-closed compatibility path.

Runner SHA256 remained:

`7760221e70d8fd9dbda8ac7630fe5d68e3559973704346c22e5fa7377896fb6e`

Metadata completeness unchanged: `yes`.

## 5. Active resolver

The controller-local pure resolver was implemented and emits:

- frozen support/missing keys;
- active and inactive support/missing keys;
- activation reasons, unit IDs, exact relation keys, and provenance routes;
- alias-bound relation keys per unit;
- anchor candidates and unique anchor relation per unit;
- path candidates per unit;
- ambiguous anchor units;
- structured non-primary activation status.

The resolver separates frozen metadata completeness from per-answer activation. However, AO07 exposed one invalid-surface gap in the implementation, described below.

## 6. Primary activation

Primary non-full support and primary path missing-edge activation were implemented from exact matching frozen licenses with `scope_role=primary`, without depending on citation, material binding, schema pass, or primary alias appearance.

Observed targeted results before the stop:

- AO01 primary partial/no citation: PASS;
- AO02 primary needs-review omission: PASS;
- AO03 primary missing-edge omission: PASS.

Primary unconditional activation: `yes` for the executed guards.

## 7. Non-primary binding

Implemented non-primary routes:

- exact valid local alias material binding;
- approved postposed exact alias binding;
- unique exact endpoint binding;
- exact path alias binding;
- unique exact path composition.

Observed targeted results before the stop:

- AO04 unused adjacent partial inactive/no omission: PASS;
- AO05 exact adjacent alias material activation: PASS;
- AO06 trace-only alias does not activate: PASS.

AO07 then revealed that malformed-unit exclusion was applied to the alias route but not to the anchor-only route.

## 8. Unique anchor

The unique endpoint implementation requires subject-side and object-side exact anchors, at least two distinct anchors, at least one concept anchor, and bounded role/relation compatibility. Candidate count zero or greater than one does not select a relation.

The defect is narrower:

- local malformed alias scan correctly disabled exact alias binding;
- the same material unit was still allowed to enter unique endpoint candidate resolution;
- its exact text `低温状态与摄食下降... [[P2]]` uniquely matched P2 endpoints;
- P2 was therefore activated through `unique_exact_endpoint_binding` despite the malformed alias in that ClaimUnit.

This violates the approved rule that a malformed/grouped/nested alias unit must not activate by any provenance route.

No second revision was authorized, so the defect was not patched.

## 9. Path activation

Exact path alias and exact ordered constituent-sequence logic was implemented in the controller.

AO08 and AO09 were not executed because validation stopped at AO07. Parent/sibling fanout removal is therefore not release-validated in this goal.

## 10. Promotion authority

The implementation requires:

- active non-full expectation;
- material ClaimUnit;
- `role=supported`;
- positive supported assertion;
- exact resolved relation key;
- exact alias/postposed alias or unique endpoint provenance.

Promotion audit records:

- expectation key;
- supported ClaimUnit ID;
- exact resolved relation key;
- binding provenance route.

Unsupported, missing-edge, and human-review roles do not directly create promotion.

AO13 and AO15A-D were not reached, so exact-supported E7 promotion authority and removal of the historical sibling fanout are implemented but not release-validated.

## 11. Audit model

The implemented typed-support audit separates:

- frozen expectations;
- active expectations;
- inactive expectations;
- satisfied expectations;
- omitted expectations;
- promoted expectations;
- untyped disclosures.

Claim-unit binding audit includes exact alias keys, anchor candidates, unique anchor, path candidates, resolved relation routes, and ambiguity.

AO07's serialized audit made the first mismatch fully observable:

- citation: `fail_malformed_alias`;
- exact alias-bound P2 keys: none;
- anchor candidate: P2;
- unique anchor relation: P2;
- activation reason: `unique_exact_endpoint_binding`;
- active P2 expectation: present;
- P2 expectation: satisfied.

## 12. AO01-AO19

Validation command:

`python3 results_v3/min_exec_v1/validate_bounded_final_method_controller_contract_alignment.py --stage ao`

No API/model/retrieval path is called by this harness stage.

| Case | Result |
| --- | --- |
| AO01 | PASS |
| AO02 | PASS |
| AO03 | PASS |
| AO04 | PASS |
| AO05 | PASS |
| AO06 | PASS |
| AO07 | FAIL — first mismatch |
| AO08-AO14 | not run after stop |
| AO15A-AO15D | not run after stop |
| AO16 | not run after stop |

AO result: `6/19 PASS before first mismatch`.

Compile/import preflight passed before AO execution.

## 13. Existing gates

The required downstream gates were not run because AO19 did not pass:

- CP 7: not run;
- PB 8: not run;
- M18 3: not run;
- C01/C02 2: not run;
- synthetic 35: not run;
- method 18: not run;
- typed safety 10: not run;
- protected regressions 86: not run.

This is the required first-mismatch stop behavior, not missing execution authorization.

## 14. Stored artifact replay

Immutable hold7 replay: not run after AO07 stop.

Valid manual API artifact stored-object replay: not run after AO07 stop.

No API, model, retrieval, dry-run, or regeneration occurred.

## 15. Protected invariants

Observed at AO07:

- malformed nested alias citation hard fail remained intact;
- no malformed alias salvage occurred;
- final decision remained `blocked_requires_human_review`;
- automatic-control decision emitted remained false.

Not release-validated because of the stop:

- QV3_006 causal/action protection;
- P30_NEW_04 primary/action/relation protection;
- QV3_013 omission/relation/action protection;
- P30_NEW_03 exact schema protection;
- QV3_019 no-salvage protection in full gates;
- P30_NEW_05 primary/off-topic/conflict/relation/action protection;
- canonical provenance and occurrence/order full gates;
- P30_NEW_05 E7/sibling authority.

Automatic-control emitted count across executed AO01-AO07 observations: `0`.

## 16. Diff audit

Files changed in this goal:

- production: `evidence_constrained_explanation_controller_v1.py`;
- validation: `results_v3/min_exec_v1/validate_bounded_final_method_controller_contract_alignment.py`;
- report: this file.

Validation harness baseline SHA256:

`54cfe84b5d528911f8dc3fec914d80f4d2287e0e00540d1f834f56ae94d26110`

Post-revision validation harness SHA256:

`92e8114f51681342a18b6ffcaa05f88a984bbb6fde02689409b0791fe5031463`

Unchanged code hashes:

- runner: `7760221e70d8fd9dbda8ac7630fe5d68e3559973704346c22e5fa7377896fb6e`;
- taxonomy: `8e251dbbc20645a18bfb23d121688c34160cb563df857a46088985867f7c1d1e`;
- evaluation: `a2d69d04e510ddf0040764ecb06a22b1d99ca19dd0f3c33e358a276559e1f114`.

No runner expectation, prompt, citation, schema, semantic, or canonicalization code was modified.

## 17. First mismatch

First mismatch:

`active_obligation_matrix:AO07`

Fixture:

material unsupported ClaimUnit containing malformed nested alias `[[P2]]` and exact endpoint text for P2.

Expected:

- citation hard fail;
- no P2 activation by any route;
- malformed surface cannot be salvaged or replaced by anchor provenance.

Observed:

- citation status: `fail_malformed_alias`;
- exact alias binding: none;
- anchor candidate keys: `ao:[P2]:PV3_002`;
- unique anchor relation: `ao:[P2]:PV3_002`;
- activation reason: `unique_exact_endpoint_binding`;
- P2 expectation active and satisfied;
- final decision still blocked by citation/relation guards.

Root cause:

`malformed_claim_unit_not_excluded_from_unique_endpoint_activation`

Stop decision:

`no second bounded revision; no downstream gates`

## 18. Conclusion

The bounded revision implemented the planned authority separation, audit model, primary activation, exact alias activation, unique endpoint/path machinery, and exact-supported promotion authority. AO01-AO06 passed.

AO07 proved that the implementation does not yet enforce the invalid-surface boundary across all activation routes. Although citation hard fail and final blocking remain safe, a malformed unit incorrectly activates and satisfies an adjacent typed expectation through its endpoint text.

Because AO19 is below 19/19, the implementation is not release-ready. No conclusion is available for downstream release gates, sibling fanout, stored-artifact replay, or protected sample regressions.

Goal completion status:

`stopped_at_first_AO07_active_obligation_mismatch_after_one_bounded_revision`

## 19. Readiness

`blocked_by_typed_support_active_obligation_implementation_validation_failure`

