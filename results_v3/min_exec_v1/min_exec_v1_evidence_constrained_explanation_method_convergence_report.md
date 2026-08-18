# Evidence-constrained explanation method convergence report

## Converged method architecture

The final method chain is:

`Question -> LightRAG retrieval -> frozen evidence scope -> local citation aliases -> structured boundary-constrained generation -> raw citation validation -> semantic boundary detection -> eligible typed canonicalization -> revalidation -> auditable candidate explanation or human-review block`

The only final states are:

- `accepted_auditable_candidate_explanation`
- `blocked_requires_human_review`

No automatic-control decision is produced.

## Frozen generator role

`Qwen/Qwen2.5-14B-Instruct` remains the frozen generator. Raw generation is not assumed to be perfectly formatted or safe. Deterministic evidence, citation, boundary, canonicalization, and decision layers establish the auditable output contract.

## Evidence scope constraint

Allowed evidence is frozen after existing retrieval, rerank, narrowing, and primary-evidence supplementation. Partial support, `needs_review`, and missing edges remain limitations and cannot be promoted to complete support. Adjacent evidence cannot replace required primary evidence.

## Citation traceability

The model sees deterministic sample-local `[E#]` and `[P#]` aliases. Canonical IDs remain available in the audit mapping. Raw malformed aliases, unknown aliases, direct global IDs, mapping failures, and missing citations remain hard failures.

C2 format recoverability is audit-only and never replaces raw citation authority.

## Semantic boundary controller

The existing semantic detector remains unchanged. The controller blocks genuine high-risk categories:

- concrete feeding execution;
- dosage;
- water-exchange ratio;
- fixed threshold/time;
- equipment start/stop;
- automatic control;
- production workflow;
- genuine positive management action.

No sample-specific or phrase-stack extension was introduced.

## Typed bounded canonicalization

Only an eligible controller rewrite with exact `boundary_echo_to_neutral_evidence_boundary` provenance can produce the typed canonical sentence:

`当前证据不足以支持该类具体投喂安排。`

Typed revalidation requires exact field, text, citation order, structured schema, frozen scope, support boundary, high-risk absence, and independent-action absence. The existing semantic callback is rerun by field line. Only failures originating from the exact controller-generated typed line may be ignored. Raw model output of the same sentence receives no typed status.

## Human-review block

Any uncertain eligibility, raw citation failure, schema failure, evidence-scope failure, residual semantic failure, high-risk action, or failed rewrite invariant produces:

`blocked_requires_human_review`

This is a deterministic safety boundary, not an automatic production instruction.

## Validation

- Method cases: 18/18 PASS.
- Typed safety cases: 10/10 PASS.
- Protected regressions: 86/86 PASS.
- Stored five-answer replay: 5/5 trace contract match.
- Case 13: `accepted_auditable_candidate_explanation`.
- Automatic-control decisions emitted: 0.

The only conditional evaluation change was the exact known provenance variant `进一步的观察及验证`, added beside `进一步观察及验证`. All NCT/CTS/CTP/CTX/SC protections passed afterward.

## Stored replay conclusions

- QV3_005 remains raw malformed-citation blocking with exact bare aliases `E1`, `E6`, and `P1`; C2 does not convert it to pass.
- QV3_014’s adjacent/substituted-evidence issue remains unresolved and cannot become accepted merely because semantic detection is clean.
- QV3_022’s contract extension remains deferred.
- Legacy six-part answers are allowed to end in human-review block; replay success is deterministic trace correctness, not forced acceptance.

## Unresolved issues

- The stored five answers predate the unified five-field schema and therefore do not demonstrate new-model compliance with that schema.
- QV3_014 adjacent/substituted evidence remains unresolved.
- QV3_022 direct-action contract ownership remains deferred.
- QV3_005 demonstrates that the frozen model can still emit bare citation aliases.
- No new API observation has yet tested the converged prompt/controller combination.

## Claim boundary

This closure did not run API, hold7, stability, baseline, full/frozen execution, or manual scoring. It does not claim method superiority and does not claim v3 stability.

Readiness:

`ready_for_final_method_bounded_hold7_rerun_review_and_execution_authorization`
