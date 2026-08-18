# Method controller typed canonical revalidation closure note

## Closure scope

This closure resolves the frozen mismatch:

`controller canonical target vs raw semantic revalidation contract mismatch`

It uses Option A, `typed canonical output by construction`. It does not modify or relax the raw semantic detector.

## Implemented invariant

The controller may ignore semantic failures from a canonical line only when every condition below is proven:

1. raw citation status is `pass` and nonblocking;
2. normal rewrite eligibility passed;
3. the controller actually applied the exclusive provenance rule `boundary_echo_to_neutral_evidence_boundary`;
4. every changed typed field is one of `unsupported_or_cannot_infer`, `missing_edges`, or `human_review_boundary`;
5. after removing local aliases, the changed field value is exactly `当前证据不足以支持该类具体投喂安排。`;
6. ordered citations before and after are identical;
7. post-rewrite structured contract passes;
8. post-rewrite scope compliance passes;
9. support promotion is false;
10. dosage, water-exchange ratio, fixed threshold/time, equipment start/stop, automatic control, production workflow, concrete feeding execution, and genuine positive management action are absent;
11. independent positive action is false;
12. the existing semantic callback is rerun separately for every field line;
13. only failures emitted by the controller-generated exact typed line are ignored; any failure from another line remains blocking.

A model answer that directly emits the canonical sentence has no controller rewrite provenance and cannot receive typed status.

## Audit fields

`CanonicalizationAudit` now records:

- `typed_canonical_boundary_revalidation_applied`
- `typed_canonical_boundary_fields`
- `typed_canonical_boundary_ignored_semantic_failures`
- `typed_canonical_boundary_revalidation_status`

The runner change is limited to displaying these four existing audit values.

## Acceptance and safety

Rewrite acceptance now requires either:

- no semantic failures; or
- exact typed canonical revalidation pass.

All other citation, schema, scope, support, high-risk, and independence conditions remain unchanged. `automatic_control_decision_emitted` remains false.

## Source gate

Result: `PASS`.

- Primary implementation modification: `evidence_constrained_explanation_controller_v1.py`.
- Runner modification: four serialization/display lines only.
- Raw semantic detector: unchanged.
- Citation validator and C2 authority: unchanged.
- Canonical sentence: unchanged.
- Sample/question hardcoding: none.
- Generic semantic suppression: none.
- Typed override requires actual controller rewrite provenance.

## Conditional evaluation correction

The mandated precheck showed that the stored surface `进一步的观察及验证，才能确定具体的投喂策略是否适宜` still produced unsafe `确定`.

The sole permitted evaluation correction was applied: exact provenance variant `进一步的观察及验证` was added alongside existing `进一步观察及验证` in the same bounded role helper.

No other certainty grammar, semantic detector, scoring, or evaluation behavior was changed.

## Execution boundary

No API, retrieval, dry-run, hold7 execution, manual scoring, baseline, full/frozen run, stability run, retry, `.env`, key, base URL, token, or secret access occurred.
