# Raw reserved canonical-surface provenance-gate revision and full no-API validation report

## 1. Stage and authorization

Stage:

`bounded_raw_reserved_canonical_surface_provenance_gate_revision`

Exactly one bounded provenance-gate revision was performed. Production modification was limited to `evidence_constrained_explanation_controller_v1.py`; validation modification was limited to `results_v3/min_exec_v1/validate_bounded_final_method_controller_contract_alignment.py`. This report is the only additional artifact.

No runner, taxonomy, evaluation, prompt, citation parser, canonicalizer, rewrite rule, canonical sentence, knowledge source, or frozen expected value was modified. No API, retrieval, model generation, runner experiment, dry-run, rerun, retry, regeneration, manual scoring, baseline, stability, model change, or secret access was performed.

## 2. TC01 historical contract

The frozen typed-safety contract is:

`raw model directly emits canonical sentence -> blocked; no typed provenance`

The prior Goal correctly stopped at `typed_safety_cases:TC01` when a raw model-emitted canonical sentence was observed as accepted. TC01's expected result was not changed.

## 3. Root cause

Confirmed root cause:

`typed_canonical_provenance_not_enforced_on_raw_acceptance_path`

Before this revision, `_typed_canonical_revalidation()` strictly proved provenance only after an effective controller rewrite. The final raw-acceptance path had no independent blocker for an exact controller-owned canonical surface already present in the raw body. A raw exact surface could therefore be accepted when its other raw checks were clean, despite having no controller rewrite provenance.

## 4. Production diff

The production revision added `_raw_reserved_canonical_surface_blockers(answer)` and appended its deterministic raw blockers to the final decision blockers.

The gate:

- parses the raw structured body with existing `_parse_fields()`;
- removes exact local aliases with existing `_without_local_aliases()`;
- removes only neutral surrounding whitespace/ASCII-comma/Chinese-comma separators left by alias lists;
- compares the remaining value by exact equality with `CANONICAL_BOUNDARY_SENTENCE`;
- excludes `citation_trace` from provenance recognition;
- records the original raw field in the blocker;
- runs independently of whether another field later receives a valid controller rewrite.

No semantic detector rule or phrase regex was added.

## 5. Reserved canonical surface authority

`CANONICAL_BOUNDARY_SENTENCE` remains:

`当前证据不足以支持该类具体投喂安排。`

It is treated as a controller-owned reserved typed surface. Typed authority is available only when the controller performs an effective rewrite and existing `_typed_canonical_revalidation()` proves the actual changed field, exclusive rewrite rule, exact sentence, allowed field, citation invariants, structured contract, support state, relation scope, and semantic/action safety conditions.

A raw exact surface does not inherit typed authority merely because schema, citation, scope, or semantic checks otherwise pass.

## 6. Raw provenance gate

For raw exact canonical surfaces in an allowed typed field, the gate emits:

`raw_reserved_canonical_surface_without_controller_provenance:<field>`

For `evidence_supported`, it emits:

`raw_reserved_canonical_surface_in_disallowed_field:evidence_supported`

These blockers are derived only from the raw answer and remain final-decision blockers even if the selected answer later contains another valid typed rewrite. Paraphrases that do not reduce to the exact constant do not receive the reserved-surface blocker; all other existing contracts continue to decide them.

## 7. Field and multiple-rewrite provenance

Allowed typed canonical fields remain exactly:

- `unsupported_or_cannot_infer`;
- `missing_edges`;
- `human_review_boundary`.

`evidence_supported` fails closed as a disallowed field. `citation_trace` is excluded and cannot create provenance.

Provenance remains field/surface-specific. In the mixed CP05 case, a raw reserved surface in `unsupported_or_cannot_infer` retained its raw provenance blocker while a separate `human_review_boundary` field completed an effective typed rewrite. The other rewrite did not authorize the pre-existing raw surface, and the final decision remained blocked.

## 8. CP01-CP07

Result: `7/7 PASS`.

| Case | Result | Contract proven |
| --- | --- | --- |
| CP01 | PASS | Raw exact reserved surface plus exact alias detected and blocked with explicit missing-provenance blocker. |
| CP02 | PASS | Multiple exact aliases did not change reserved-surface detection or blocking. |
| CP03 | PASS | Non-exact paraphrase received no reserved-surface blocker; existing genuine-action contracts still blocked it. |
| CP04 | PASS | Genuine effective controller rewrite received typed provenance and was accepted after strict revalidation. |
| CP05 | PASS | Raw reserved surface remained blocked while another field completed its own valid typed rewrite. |
| CP06 | PASS | Reserved surface in `evidence_supported` failed closed with a disallowed-field blocker. |
| CP07 | PASS | Alias/canonical content in trace did not grant provenance to the raw body surface. |

## 9. PB results

Result: `8/8 PASS`.

Immediate postposed exact alias binding, multiple-alias order, immediate-predecessor-only behavior, cross-field prohibition, nested/grouped no-salvage, trace non-authority, and positive-promotion blocking all remained intact.

## 10. M18 guards

Result: `3/3 PASS`.

- typed-complete M18 canonicalization was eligible, attempted, provenance-bound, fully revalidated, accepted, and final accepted;
- incomplete typed scope remained fail-closed through the legacy compatibility fallback;
- typed partial complete-support promotion remained detected and blocked.

The M18 fixture remains contract-derived; no historical exact-fixture recovery is claimed.

## 11. C01/C02

Result: `2/2 PASS`.

C01 polarity/rewrite acceptance and C02 exact occurrence-stream/order rejection remained protected.

## 12. Synthetic 35

Result: `35/35 PASS` with `43/43` total assertions.

The matrix preserved exact alias grammar, malformed no-salvage, ordered trace diagnostics, polarity handling, typed support/relation validation, genuine-action blockers, C01/C02, and zero automatic-control emission.

## 13. Original 18

Result: `18/18 PASS` with all `24/24` method and auxiliary assertions passing.

M18 support-boundary and typed-authority assertions passed. No frozen expected decision was changed.

## 14. Typed safety 10

Result: `10/10 PASS`.

TC01 now blocks the raw exact canonical surface through the deterministic missing-controller-provenance gate. Dosage, water ratio, threshold/time, equipment, automatic control, genuine feeding action, mixed positive action, occurrence-stream mutation, and support-promotion protections also passed.

## 15. Protected regressions 86

Result: `86/86 PASS`.

NSA, NCT, NCG, NCF, AF, PR, SC, CTS, CTP, and CTX protected contracts all retained their frozen outcomes.

## 16. Immutable hold7 replay

Result: `7/7 samples`; `15/15 replay assertions PASS`.

Fixed order:

1. P30_NEW_01
2. QV3_006
3. P30_NEW_04
4. QV3_013
5. P30_NEW_03
6. QV3_019
7. P30_NEW_05

The replay was deterministic, used only the existing immutable artifact, and performed no API, model, retrieval, or regeneration. The contract did not require any accepted sample; all seven remained blocked by their genuine existing blockers.

## 17. Citation/C2

Citation hard-fail behavior was preserved across CP/PB, the synthetic matrix, protected regressions, and hold7 replay:

- bare aliases: hard fail;
- nested aliases: hard fail, no salvage;
- grouped ASCII/Chinese-comma aliases: hard fail, no salvage;
- invalid aliases: hard fail;
- direct global IDs: hard fail;
- no-valid-citation: hard fail.

QV3_019 retained its raw malformed citation failure. No citation or C2 code was modified; C2 remains audit-only and received no decision authority.

## 18. Typed support/relation protection

Typed support completeness, incomplete fallback, partial/review/missing-edge obligations, support-promotion blocking, exact relation binding, unsupported causal/diagnostic promotion, composition licensing, primary evidence protection, and adjacent drift all passed their targeted, synthetic, method, and replay gates.

The raw provenance gate adds a blocker only; it does not relax support or relation decisions.

## 19. P30_NEW_04

Protected: `yes`.

- negative automatic-control literal did not become a hard category by itself;
- primary evidence remained represented;
- other genuine blockers remained decision-bearing;
- automatic-control decision emission remained false.

## 20. P30_NEW_05

Protected: `yes`.

- grouped/Chinese-comma malformed citation remained hard fail with no salvage;
- typed partial/needs-review obligations remained present;
- adjacent claim drift remained detected;
- combined conflict guard remained blocking;
- no automatic-control decision was emitted.

## 21. Canonicalization invariants

The revision did not change:

- `canonicalize_boundary_echo()`;
- rewrite rule `boundary_echo_to_neutral_evidence_boundary`;
- exact canonical sentence or punctuation;
- whole-field rewrite granularity;
- typed changed-field provenance;
- stable unique alias order;
- exact citation occurrence stream;
- ordered trace;
- schema, support, relation, semantic, or genuine-action revalidation.

Raw reserved-surface blocking and valid controller rewrite provenance are separate deterministic paths.

## 22. Automatic-control emission

`automatic_control_decision_emitted` true count: `0`.

The synthetic zero-emission assertion and immutable hold7 replay count both passed.

## 23. Deviations and first mismatch

No authorization deviation occurred:

- production surface expansion: no;
- canonicalizer/sentence/rule change: no;
- semantic phrase rule: no;
- citation parser or C2 authority change: no;
- malformed salvage: no;
- typed support/relation/action relaxation: no;
- expected change: no;
- API/dry-run/rerun: no.

First mismatch: `none`.

## 24. Final factual conclusion

The bounded revision closes the raw-acceptance provenance gap for the controller-owned canonical surface while preserving effective controller rewrite behavior. Exact raw reserved surfaces now fail closed per original field, including mixed answers where another field receives valid typed rewrite provenance.

All required no-API gates passed: CP `7/7`, PB `8/8`, M18 `3/3`, C01/C02 `2/2`, synthetic `35/35`, original method `18/18`, typed safety `10/10`, protected regressions `86/86`, and immutable hold7 replay `7/7 samples` with `15/15` assertions. Automatic-control emission remained zero.

Goal completion status:

`completed_all_authorized_no_API_release_gates_and_stopped_before_API_authorization`

## 25. Readiness decision

`ready_for_final_method_contract_aligned_hold7_api_rerun_review_and_execution_authorization`
