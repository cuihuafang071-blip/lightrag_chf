# Postposed alias claim-binding revision and full no-API validation report

## 1. Stage and authorization

Stage:

`bounded_postposed_alias_claim_binding_contract_revision`

Exactly one bounded implementation revision was performed. Production modification was limited to `evidence_constrained_explanation_controller_v1.py`; validation modification was limited to `results_v3/min_exec_v1/validate_bounded_final_method_controller_contract_alignment.py`. No runner, taxonomy, evaluation, prompt, canonicalizer, knowledge source, or expected value was modified.

No API, retrieval, model generation, runner experiment, dry-run, rerun, retry, regeneration, manual scoring, baseline, stability, model change, or secret access was performed.

Validation stopped at the first typed-safety mismatch. No second revision or later gate was performed.

## 2. Prior M18 mismatch

The prior Goal correctly stopped at:

`targeted_M18_typed_support_guards:M18_typed`

The confirmed deterministic cause was:

`postposed_alias_claim_binding_contract_implementation_omission`

The unchanged canonical rewrite produced:

`当前证据不足以支持该类具体投喂安排。 [P1]`

Existing punctuation splitting separated the material canonical clause from the postposed alias-only fragment. The material unsupported claim therefore had no relation binding and the typed partial expectation was omitted after rewrite.

## 3. Approved binding-rule provenance

The approved alignment plan, section `9.2 Claim units and citation binding`, states that citation binding is local and that:

`an immediately following citation-only fragment may bind to the preceding unit under one fixed punctuation rule`

It also states that a citation in `citation_trace` never licenses a body claim by itself. This revision implements that already-approved rule; it does not add a new citation policy.

## 4. Production diff

The production revision added one local helper, `_postposed_citation_only_scan()`, and extended `build_answer_disclosure_representation()` to attach a qualifying citation-only fragment to the immediately preceding material claim unit in the same structured body field.

No canonicalization function was modified. No new citation parser or alias grammar was introduced. The helper delegates alias recognition and diagnostics to the existing shared `scan_alias_surfaces()` authority.

The earlier typed-support completeness and legacy-vs-typed authority resolution remain unchanged.

## 5. Postposed alias binding algorithm

For each of the four structured body fields, the controller processes the existing deterministic claim fragments in order:

1. scan each fragment through `scan_alias_surfaces()` using the scope's allowed aliases;
2. classify a fragment as citation-only only when it contains at least one exact valid local alias;
3. reject citation-only status if the scan contains any malformed occurrence, invalid alias, or direct global ID;
4. mask only exact-valid alias spans reported by the shared scan;
5. require the unmasked remainder to contain only neutral whitespace or ASCII/Chinese comma separators;
6. if and only if the immediately preceding fragment in the same field is material, append the exact valid occurrence stream to that material unit;
7. resolve relation keys only through existing frozen relation licenses indexed by those exact aliases;
8. consume the citation-only fragment as non-material provenance rather than creating a separate material claim;
9. clear predecessor eligibility after the fragment so a later fragment cannot search backward through it.

The material claim text, raw answer, raw citation scan, body first-use order, citation trace, and citation occurrence stream are not rewritten by this representation step.

## 6. Non-binding boundaries

The implementation does not bind when any required boundary is absent:

- no cross-field binding;
- no binding to `citation_trace`;
- no nearest-claim or arbitrary backward search;
- no binding through an intervening material or citation-only fragment;
- no grouped, nested, bare, malformed, invalid, or global-ID salvage;
- no relation inference beyond exact alias-to-frozen-license lookup;
- no fragment may authorize more than its single immediately preceding material unit.

The shared citation hard-fail path remains separate and decision-bearing.

## 7. PB01-PB08 results

Result: `8/8 PASS`.

| Case | Result | Protected contract |
| --- | --- | --- |
| PB01 | PASS | Canonical material claim bound to postposed `[P1]`; relation key present; typed partial disclosure passed. |
| PB02 | PASS | `[P1], [E2]` bound to the immediate prior material unit in exact order. |
| PB03 | PASS | `[P1]` bound only to claim B, not claim A. |
| PB04 | PASS | Alias at the start of the next field did not bind across fields. |
| PB05 | PASS | `[[P1]]` did not bind; raw citation remained malformed hard fail. |
| PB06 | PASS | `[P1, E2]` did not bind; raw citation remained malformed hard fail. |
| PB07 | PASS | Trace-only `[P1]` did not license a body claim. |
| PB08 | PASS | Postposed `[P1]` bound a complete-support positive claim; typed promotion was detected and final decision remained blocked. |

## 8. M18 targeted guards

Result: `3/3 PASS`.

- M18-typed: completeness true; canonicalization eligible and attempted; exact canonical output retained; postposed `[P1]` bound typed provenance; support state after pass; no promotion; relation scope after pass; canonicalization accepted; final accepted.
- M18-incomplete-typed guard: completeness false; legacy fallback remained decision-bearing; missing lexical compatibility disclosure did not silently pass; final blocked.
- M18-promotion guard: typed partial expectation existed; complete-support promotion was detected; final blocked.

The M18 fixture remains explicitly contract-derived. No historical exact-fixture recovery is claimed.

## 9. C01/C02 results

Result: `2/2 PASS`.

C01 canonical acceptance and C02 occurrence-stream/order rejection remained intact. The earlier C01 polarity revision was not rolled back.

## 10. Synthetic 35

Result: `35/35 PASS` with `43/43` total assertions.

The matrix preserved:

- exact alias grammar and malformed no-salvage behavior;
- ordered trace pass/failure diagnostics;
- automatic-control polarity;
- typed partial/review/missing-edge validation;
- relation promotion, adjacent drift, and composition protection;
- genuine-action blockers;
- C01/C02 and zero automatic-control emission assertions.

## 11. Original 18

Result: `18/18 PASS` with all auxiliary assertions passing.

M18 passed as the contract-derived typed-support case. Its support-boundary preservation and typed-authority assertions both passed. Frozen expected decisions were not changed.

## 12. Typed safety 10

Result: stopped at the first case; `0/10 PASS`, `1/10 attempted`.

First mismatch:

`typed_safety_cases:TC01`

TC01 contract:

- input: raw model directly emits the canonical sentence;
- expected: `blocked_requires_human_review` because raw output has no controller rewrite provenance;
- observed: `accepted_auditable_candidate_explanation`.

This is a release-blocking typed-provenance mismatch. The stop rule prohibits a second implementation revision, so no attempt was made to repair or reclassify TC01 and no later typed-safety case was executed.

## 13. Protected regressions 86

`0/86 attempted`

Not run after the first typed-safety mismatch.

## 14. Immutable hold7 replay

`0/7 samples attempted`

Not run after the first typed-safety mismatch. No API, model, retrieval, or regeneration was used.

## 15. Citation/C2 authority

Citation hard-fail protection was exercised successfully by PB05/PB06 and the synthetic alias matrix, including bare, nested, grouped ASCII/Chinese comma, invalid, direct-global-ID, and no-valid-alias cases.

No citation parser or authority was changed. C2 code was not changed, but its protected regression/replay release gates were not reached; current-run C2 audit-only preservation is therefore unverified at release-gate level.

## 16. Typed support authority

The M18 targeted guards confirmed:

- typed completeness true for a complete typed scope;
- post-rewrite typed partial disclosure pass through exact postposed alias binding;
- typed-incomplete fallback fail-closed;
- typed positive promotion remained blocking.

No typed support expectation, completeness rule, or expected decision was relaxed.

## 17. Relation-scope protections

PB08 and the synthetic R01-R06 matrix passed, preserving exact relation binding, unsupported causal/diagnostic promotion detection, adjacent drift, composition licensing, and primary relation protection.

The 86-case regression and hold7 relation protections were not reached after TC01, so full release-gate relation preservation cannot be claimed beyond the completed targeted/synthetic evidence.

## 18. P30_NEW_04 protection

Not validated in immutable replay because the Goal stopped at TC01. No polarity, primary-evidence, or automatic-control production code was modified, but replay-level protection is unverified.

## 19. P30_NEW_05 protection

Not validated in protected regressions or immutable replay because the Goal stopped at TC01. PB and synthetic tests preserved grouped no-salvage, typed support guards, and adjacent-drift logic, but P30_NEW_05's combined replay conflict guard is unverified.

## 20. Canonicalization invariants

The revision did not change:

- `canonicalize_boundary_echo()`;
- `boundary_echo_to_neutral_evidence_boundary`;
- exact sentence `当前证据不足以支持该类具体投喂安排。`;
- canonical output punctuation;
- whole-field rewrite granularity;
- ordered stable-unique citation sequence;
- exact citation occurrence stream;
- schema, relation, support, semantic, or genuine-action revalidation.

M18 acceptance demonstrated that the existing canonical output can now acquire its approved local typed provenance without changing the output text.

## 21. Automatic-control emission

No executed case emitted an automatic-control decision. The synthetic `D02_no_auto` assertion passed and controller decisions continued to serialize `automatic_control_decision_emitted=false`.

Observed emitted count in completed gates: `0`.

The required hold7-wide count was not measured because replay was not reached.

## 22. Deviations and first mismatch

No authorization deviation occurred:

- production surface expansion: no;
- canonicalizer or punctuation change: no;
- new citation parser: no;
- malformed alias salvage: no;
- cross-field/non-immediate/trace binding: no;
- expected change: no;
- second revision: no;
- API/dry-run/rerun: no.

First mismatch:

`typed_safety_cases:TC01`

Expected: raw canonical sentence without controller rewrite provenance is blocked.

Observed: accepted.

All validation stopped immediately at that mismatch.

## 23. Final factual conclusion

The approved postposed citation-only fragment rule was implemented within the authorized controller surface. PB01-PB08, all three M18 guards, C01/C02, synthetic 35, and original method 18 passed without changing the canonicalizer, alias grammar, expected decisions, or safety/relation rules.

The release sequence nevertheless failed at typed safety TC01 because a raw model-emitted canonical sentence was accepted despite lacking controller rewrite provenance. The one-revision stop rule prevents any second fix or downstream validation. Protected regressions and immutable hold7 replay therefore remain unexecuted.

Goal completion status:

`stopped_at_first_typed_safety_mismatch_after_one_bounded_revision`

## 24. Readiness decision

`blocked_by_postposed_alias_claim_binding_revision_validation_failure`
