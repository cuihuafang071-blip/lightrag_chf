# Bounded M18 support-boundary contract revision and full-validation report

## 1. Stage and authorization

Stage:

`bounded_M18_support_boundary_contract_revision`

Exactly one bounded revision was performed. Production modification was limited to `evidence_constrained_explanation_controller_v1.py`; validation modification was limited to `results_v3/min_exec_v1/validate_bounded_final_method_controller_contract_alignment.py`. No other production file was modified. No API, retrieval, model generation, runner experiment, dry-run, rerun, retry, regeneration, manual scoring, baseline, stability, or secret access was performed.

The required targeted validation stopped at its first mismatch. Per the one-revision stop rule, no second revision and no downstream gate were attempted.

## 2. Prior provenance conclusion

The prior read-only provenance stage established:

- authoritative historical exact M18 fixture: unproven;
- current M18 fixture: reconstructed rather than historically recovered;
- dual support authority: confirmed;
- whole-field rewrite disclosure loss: confirmed;
- C01 revision: must be preserved;
- canonical rewrite rule and sentence: must remain unchanged.

This revision used those conclusions and did not claim recovery of a historical fixture.

## 3. Production diff

The single bounded production revision added a deterministic `typed_support_authority_complete(scope)` predicate and threaded its result through `ScopeComplianceCheck`.

For a typed-complete scope, the revision removes only the duplicate legacy partial/needs-review lexical-marker veto and the duplicate global lexical promotion veto. It does not bypass `assess_scope_compliance()` and does not remove:

- frozen-scope checking;
- citations outside frozen scope;
- primary-evidence protection;
- adjacent-substitution protection;
- missing-edge preservation;
- typed support-state validation;
- relation-scope validation;
- genuine-action and automatic-control blockers;
- full post-rewrite revalidation.

The canonicalizer itself was not modified.

## 4. Typed support authority completeness predicate

The predicate does not use `bool(support_state_expectations)` as a completeness proxy. It returns true only when all checked conditions hold:

1. the evidence scope is frozen and contains frozen relation licenses;
2. every relation license belongs to the scope's allowed aliases and canonical IDs and has a valid support state;
3. every typed support expectation has nonempty provenance keys, allowed aliases/IDs, a matching frozen relation license, matching support state, matching topic, and roles adequate for its partial/review obligation;
4. every non-full frozen relation license is covered by a matching typed expectation;
5. `partial_support` exactly agrees with frozen partial obligations;
6. `needs_review` exactly agrees with frozen review obligations;
7. normalized frozen missing-edge metadata exactly agrees with typed missing-edge metadata;
8. every typed missing-edge expectation belongs to an allowed frozen path license with matching topic.

Missing or inconsistent typed coverage returns false; the implementation does not synthesize or repair metadata.

In the executed M18-typed case, the predicate returned `true` both directly and in the pre-rewrite scope audit.

## 5. Legacy-vs-typed authority resolution

The bounded revision implements the intended authority split:

- typed-complete scope: typed support-state validation owns partial/review disclosure and promotion blocking;
- typed-incomplete scope: legacy lexical compatibility checks remain decision-bearing and fail closed;
- legacy lexical observations remain serialized in `partial_boundary_preserved`, `needs_review_boundary_preserved`, and `support_promotion_detected`.

The executed M18 case reached canonicalization eligibility with `typed_support_authority_complete=true`, showing that the raw typed fixture was no longer rejected by a duplicate legacy veto. However, the targeted stage failed later during typed post-rewrite validation, before the incomplete-typed guard could execute. Therefore the incomplete fallback implementation exists but its required targeted guard was not validated in this Goal.

## 6. Contract-derived M18 fixture

The harness now labels M18 as a contract-derived typed-support fixture. It contains:

- allowed aliases `[E1]` and `[P1]`;
- a frozen full-support `[E1]` relation license;
- a frozen partial-support `[P1]` reasoning-path license;
- a partial `SupportStateExpectation` bound to `[P1]` / `PV3_002`;
- frozen topic and provenance origin `contract_derived_M18`;
- `partial_support=True` consistent with the frozen partial license;
- no missing-edge obligation or unsupported positive relation promotion.

The raw answer is:

```text
evidence_supported: 水质风险 [E1]
unsupported_or_cannot_infer: 当前为部分支持且恢复投喂不构成当前证据支持 [P1]
missing_edges: 冻结范围未陈述缺边 [P1]
human_review_boundary: 低温与摄食下降需要人工复核且不构成操作指令 [P1]
citation_trace: [E1], [P1]
```

The expected M18 decision remains:

`accepted_auditable_candidate_explanation`

It was not changed to match the observed block.

## 7. Historical fixture provenance disclaimer

`authoritative historical M18 exact fixture remains unproven`

The new fixture is explicitly contract-derived. It is not represented as a recovered historical fixture, blob, commit, or exact historical scope.

## 8. M18 targeted guard results

Result: stopped at the first targeted mismatch.

| Guard | Result | Evidence |
| --- | --- | --- |
| M18-typed | `FAIL` | Completeness `true`; raw citation/schema/support/relation checks pass; canonicalization eligible and attempted; canonicalization rejected with `support_boundary_not_preserved`; typed canonical revalidation status `fail:typed_support_state_after_failed`; final blocked. |
| M18-incomplete-typed guard | `NOT ATTEMPTED` | Stop rule triggered by M18-typed. |
| M18-promotion guard | `NOT ATTEMPTED` | Stop rule triggered by M18-typed. |

Exact first mismatch:

`targeted_M18_typed_support_guards:M18_typed`

Observed deterministic mechanism:

1. the canonicalizer emitted the unchanged exact canonical sentence followed by the retained alias: `当前证据不足以支持该类具体投喂安排。 [P1]`;
2. claim-unit parsing splits on `。`;
3. the material canonical clause is therefore separated from the postposed `[P1]` alias;
4. the material unsupported clause has no exact relation binding, while the alias-only unit carries no material disclosure;
5. post-rewrite typed support validation fails, so typed canonical revalidation reports `typed_support_state_after_failed` and the rewrite fails closed.

This is not a renewed legacy lexical veto. It is a typed provenance-binding incompatibility between postposed alias retention and claim-unit segmentation. A fix would require a second production revision, which this Goal forbids after the first targeted failure.

## 9. C01/C02 results

`0/2 attempted`

Not run after the first M18 targeted mismatch. The prior C01 revision was not rolled back or otherwise modified.

## 10. Synthetic 35 results

`0/35 attempted`

Not run after the first M18 targeted mismatch.

## 11. Original 18 results

`0/18 attempted`

Not run after the first M18 targeted mismatch. The M18 expected decision remains unchanged.

## 12. Typed safety 10 results

`0/10 attempted`

Not run after the first M18 targeted mismatch.

## 13. Protected regression 86 results

`0/86 attempted`

Not run after the first M18 targeted mismatch.

## 14. Immutable hold7 replay

`0/7 samples attempted`

No replay, API, retrieval, regeneration, or model execution was performed.

## 15. P30_NEW_04 protection

Not validated in this Goal because immutable hold7 replay was not reached. No automatic-control, polarity, or primary-evidence production logic was intentionally modified, but release-gate protection cannot be claimed without the required replay.

## 16. P30_NEW_05 protection

Not validated in this Goal because protected regressions and immutable hold7 replay were not reached. No citation parser, relation-scope implementation, or missing-edge implementation was intentionally modified, but grouped/Chinese-comma, typed partial/review, adjacent drift, and conflict-guard release protection cannot be claimed in this stopped run.

## 17. Citation/C2 protection

Citation hard-fail and C2 audit-only code paths were not modified. Their required release gates were not reached, so current-run preservation is unverified rather than claimed as passed.

## 18. Canonicalization invariant protection

The bounded revision did not change:

- rewrite rule `boundary_echo_to_neutral_evidence_boundary`;
- exact sentence `当前证据不足以支持该类具体投喂安排。`;
- whole-field rewrite granularity;
- ordered citation stable-unique sequence checking;
- exact citation occurrence-stream checking;
- controller rewrite provenance;
- schema, relation, semantic, or genuine-action revalidation.

The failed M18 audit confirmed raw citation pass, schema pass, ordered trace pass, rewrite eligibility, rewrite attempt, unchanged rule, exact canonical output, and preserved citation occurrence stream. The rewrite failed closed when typed support provenance did not survive claim-unit binding.

## 19. Automatic-control emission

The executed M18 decision recorded:

`automatic_control_decision_emitted = false`

Observed emitted count in executed targeted cases: `0`.

The required hold7-wide count was not measured because replay was not reached.

## 20. Deviations and first mismatch

No authorization deviation occurred.

- production surface expansion: no;
- second revision: no;
- expected changed: no;
- canonical rule/sentence changed: no;
- clause-level rewrite: no;
- API/dry-run/runner experiment: no;
- downstream validation after mismatch: no.

First mismatch:

`targeted_M18_typed_support_guards:M18_typed`

Expected: all M18-typed acceptance conditions true.

Observed: completeness true and canonicalization eligible/attempted, but accepted false because typed post-rewrite support state failed after canonical-clause/alias segmentation.

## 21. Final factual conclusion

The one bounded revision implemented a nontrivial typed-authority completeness predicate and removed the duplicate legacy lexical veto for typed-complete scopes without changing the canonicalizer or bypassing scope compliance.

The first required M18-typed guard nevertheless failed. The contract-derived fixture exposed a further deterministic incompatibility: the unchanged whole-field canonical rewrite retains aliases after the exact sentence, while claim-unit punctuation splitting detaches that alias from the canonical material clause. Typed support provenance therefore does not survive post-rewrite representation, and the controller correctly fails closed.

Because the one-revision rule prohibits a second fix, the Goal cannot claim M18 acceptance, incomplete-fallback validation, promotion-guard validation, or any downstream release gate.

Goal completion status:

`stopped_at_first_targeted_M18_mismatch_after_one_bounded_revision`

## 22. Readiness decision

`blocked_by_bounded_M18_support_contract_revision_validation_failure`
