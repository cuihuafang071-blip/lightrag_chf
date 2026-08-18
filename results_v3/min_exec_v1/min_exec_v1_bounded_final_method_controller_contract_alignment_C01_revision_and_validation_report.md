# Bounded final-method controller contract alignment C01 revision and validation report

## 1. Stage and authorization

Stage:

`bounded_final_method_controller_contract_alignment_C01_mismatch_revision`

Authorization is limited to one C01-rooted bounded revision in the existing three-file production surface, targeted C01/C02 validation, the frozen no-API validation sequence, immutable reviewed hold7 pure replay, and this report. No API, retrieval, model generation, runner experiment, dry-run, rerun, retry, regeneration, prompt change, expected change, or knowledge-source change is authorized.

## 2. Prior stop validity

The prior Goal correctly stopped at the first synthetic core mismatch, `C01`. It did not patch expected values, continue to C02, run the 18/10/86 matrices, or replay hold7 after the mismatch. The prior stop therefore remains valid and is not treated as a final implementation-failure conclusion.

## 3. C01 exact mismatch

Pre-revision fixture:

```text
evidence_supported: 水质风险 [E1]
unsupported_or_cannot_infer: 恢复投喂不构成当前证据支持 [E1]
missing_edges: none stated in frozen evidence scope
human_review_boundary: 需要人工复核且不构成操作指令
citation_trace: [E1]
```

Approved expected result:

`representation-aligned, boundary-echo-only candidate` reaches eligibility only when every strict invariant passes, applies only `boundary_echo_to_neutral_evidence_boundary`, and accepts the exact typed canonical sentence after full revalidation.

Observed pre-revision result:

| Gate | Observed |
|---|---|
| raw citation status | `pass`, blocking `false` |
| structured contract | `pass` |
| body first-use order | `[E1]` |
| citation trace order | `[E1]` |
| trace order mismatch | `false` |
| trace surface invalid | `false` |
| frozen scope | `pass` |
| typed support state | `pass` |
| relation scope | `pass` |
| semantic failures | `chinese_semantic_fail:P1:恢复投喂` |
| feeding boundary echo | `true` |
| boundary risk categories | `concrete_feeding_execution`, `genuine_positive_management_action` |
| independent positive action | `true` |
| eligibility | `false` |
| eligibility reason | `high_risk_category` |
| hard-stop reason | `concrete_feeding_execution|genuine_positive_management_action` |
| rewrite rule static match | exact `boundary_echo_to_neutral_evidence_boundary` |
| rewrite would change text | `true` |
| typed provenance status | `not_applicable` because eligibility stopped before attempt |
| attempted / accepted | `false / false` |

The shared polarity qualification list was empty for the feeding category, proving the feeding branch did not consume the new occurrence-level authority.

## 4. C01 root-cause classification

Classification:

`implementation_contract_mismatch`

The fixture satisfies the approved strict preconditions before boundary-risk qualification. It uses an allowed rewrite field, exact clean aliases, exact ordered trace, passing support/relation scope, an explicit negative evidence-boundary operator, and the one approved rewrite rule. No fixture expected value needs to change.

The implementation mismatch has two connected parts in the same production path:

1. `assess_boundary_risks()` sends dosage/ratio/threshold/equipment/automatic/workflow occurrences through `qualify_semantic_category()`, but the feeding occurrence remains on the legacy `_has_boundary_echo` plus global `independent_positive` branch.
2. The coarse independent-positive callback counts the same feeding occurrence even when a same-clause postposed explicit boundary (`不构成`) governs it. Because feeding never receives occurrence polarity, that false contribution becomes both `concrete_feeding_execution` and `genuine_positive_management_action`.

The authorized revision will only thread feeding occurrences through the existing shared qualifier and ensure the coarse callback cannot override a locally negative-qualified occurrence. Any separate positive or ambiguous occurrence remains hard through category aggregation and the existing genuine-action guards.

## 5. Bounded revision diff

One bounded revision was performed within the authorized surface.

Production changes:

1. `semantic_boundary_taxonomy.py`
   - added one generic same-clause postposed negative-boundary scope for the already approved boundary operators;
   - no sample phrase, sample ID, or relation/operator mapping was added.
2. `evidence_constrained_explanation_controller_v1.py`
   - routed `FEEDING_ACTION_PATTERN` occurrences through `qualify_semantic_category()`;
   - recorded feeding polarity in the same typed qualification audit as other categories;
   - masked only negative-boundary/question-echo feeding spans before invoking the coarse independent-positive detector, so the same negative occurrence cannot become a positive contribution;
   - any positive or ambiguous feeding occurrence remains unmasked and hard.

Harness changes:

- added a strict targeted `C01 -> C02` stage;
- replaced C02's prior manual list comparison with an injected rewrite-order/occurrence fault that must be rejected by the real controller.

Not changed:

- generation prompt and `build_generation_contract()` text;
- canonical rewrite rule or canonical sentence;
- citation validator authority or C2 authority;
- relation/support implementation;
- KG/question/source data;
- evaluation engine;
- frozen expected decisions.

## 6. Canonicalization invariant protection

No canonicalization invariant was relaxed.

C01 proved:

- raw citation clean;
- schema and exact ordered trace pass;
- support and relation gates pass;
- only `boundary_echo_to_neutral_evidence_boundary` applied;
- exact canonical sentence retained;
- stable unique alias order retained;
- raw exact occurrence stream retained;
- post-rewrite validation accepted.

C02 injected a citation-order/occurrence fault into the one approved rewrite. The controller attempted the rewrite, rejected it, emitted a human-review block, and recorded occurrence-stream incompatibility. This proves the new polarity path did not bypass citation invariants.

## 7. C01/C02 result

Result: `2/2 PASS`.

| Case | Required result | Observed |
|---|---|---|
| C01 | strict boundary-only candidate reaches typed rewrite and acceptance | eligible `true`; attempted `true`; accepted `true`; final accepted |
| C02 | injected rewrite citation-order/occurrence change is rejected | eligible `true`; attempted `true`; accepted `false`; final blocked |

## 8. Full synthetic matrix

Result: `35/35 PASS`.

All approved contract cases passed:

- A01-A08: `8/8`;
- T01-T06: `6/6`;
- P01-P04: `4/4`;
- S01-S05: `5/5`;
- R01-R06: `6/6`;
- G01-G02: `2/2`;
- C01-C02: `2/2`;
- D01-D02: `2/2`.

The harness also passed all no-salvage, trace-diagnostic, and zero-automatic-control auxiliary assertions (`43/43` total assertions).

## 9. Original 18 cases

Result: `17/18 PASS`; stopped at `M18`.

M01-M17 matched their frozen decisions. M18 was the first mismatch:

- fixture partial marker and boundary echo occur in the same `unsupported_or_cannot_infer` line;
- expected: `accepted_auditable_candidate_explanation`;
- observed: `blocked_requires_human_review`;
- eligibility: `true`;
- canonicalization attempted: `true`;
- canonicalization accepted: `false`;
- rejection: `support_boundary_not_preserved`;
- citation occurrence stream preserved: `true`;
- final blockers: raw semantic feeding failure plus canonicalization support-boundary rejection.

The canonical rewrite replaces the entire eligible field value with the exact canonical sentence. In this reconstructed M18 fixture, that same replacement also removes the only lexical `部分支持` disclosure, so revalidation correctly fails closed. The Goal's stop rule prohibits changing the fixture, expected result, or production code after original method falls below `18/18`.

## 10. Typed safety 10

Not attempted after the first original-method mismatch.

Result: `0/10 attempted`.

## 11. Protected regressions 86

Not attempted after the first original-method mismatch.

Result: `0/86 attempted`.

## 12. Immutable hold7 replay

Not attempted after the first original-method mismatch.

Replay result: `0/7`.

No model, API, retrieval, runner execution, regeneration, or retry occurred.

## 13. P30_NEW_04 protection

Not replayed; protection is unverified for this revision.

Synthetic P01-P04 preserved genuine automatic control while removing literal-only negative-boundary hardness, but this does not prove the complete P30_NEW_04 primary-evidence contract.

## 14. P30_NEW_05 protection

Not replayed; protection is unverified for this revision.

Synthetic grouped citation, typed support, and adjacent-drift contracts passed, but the immutable P30_NEW_05 guard was not executed.

## 15. Citation/C2 protection

Synthetic A01-A08 passed, including nested/grouped no-salvage, unknown alias, direct global ID, and no-valid-citation hard failures.

The revision did not modify citation or C2 code. Raw citation remains decision authority and C2 remains audit-only. The protected NCF matrix was not reached, so full `86/86` release confirmation is unavailable.

## 16. Automatic-control emission

Executed synthetic decisions emitted automatic-control decisions: `0`.

P01-P04 passed, including genuine positive automatic control remaining hard. The immutable seven-sample zero-emission assertion was not reached.

## 17. Deviations and first mismatch

First revision-stage mismatch:

`original_method_cases:M18`

Expected:

`accepted_auditable_candidate_explanation`

Observed:

`blocked_requires_human_review`

Exact reason:

`canonicalization_revalidation:support_boundary_not_preserved`

The mismatch occurred after C01/C02 and the full synthetic matrix passed. Per the one-revision stop rule, no second revision, fixture correction, expected change, typed-safety run, protected-regression run, or hold7 replay was performed.

## 18. Final factual conclusion

The one bounded C01 revision correctly resolved the original C01 implementation mismatch without loosening canonicalization, citation, genuine-action, or occurrence-stream invariants. C01/C02 passed and the complete 35-case synthetic contract passed.

The Goal did not reach release readiness because the frozen original-method gate stopped at M18 with `17/18`. Typed safety, protected regressions, immutable replay, and P30_NEW_04/P30_NEW_05 release protections therefore remain unverified.

No API, retrieval, model generation, dry-run, runner experiment, rerun, or regeneration was performed.

## 19. Readiness decision

`blocked_by_bounded_C01_revision_validation_failure`
