# M18 authoritative fixture provenance and support-boundary contract resolution

## 1. Stage and scope

Stage:

`bounded_M18_authoritative_fixture_provenance_and_support_boundary_contract_resolution`

This stage is a read-only provenance and deterministic contract analysis after the prior validation stopped at `original_method_cases:M18`. The only write is this report. No production code, validation harness, expected value, prompt, knowledge source, or model configuration was changed. No API, retrieval, model generation, runner experiment, dry-run, typed-safety run, protected-regression run, replay, or second revision was performed.

## 2. Prior stop validity

The prior Goal stopped correctly at the first mismatch:

- targeted C01/C02: `2/2 PASS`;
- full synthetic matrix: `35/35 PASS`;
- original method: `17/18 PASS`;
- first mismatch: `M18`;
- M18 expected by the current reconstructed harness: `accepted_auditable_candidate_explanation`;
- observed: `blocked_requires_human_review`;
- canonicalization rejection: `support_boundary_not_preserved`.

The prior Goal did not continue to typed safety, protected regressions, or immutable replay and did not perform a second revision. That stop remains valid. It is evidence of an unresolved M18 contract mismatch, not evidence that the already-passing C01 revision must be rolled back.

## 3. Authoritative M18 source search

The search was limited to the authorized artifacts and read-only Git inspection.

| Search surface | Result |
| --- | --- |
| `min_exec_v1_evidence_constrained_explanation_method_convergence_plan.md` | Defines Case 18 as `rewrite support-boundary preservation` with assertion `no support expansion`; it does not contain the exact raw fixture or scope constructor. |
| `min_exec_v1_evidence_constrained_explanation_method_final_validation_result.md` | Records `Original method cases: 18/18 PASS` and `Case 18: support boundary preserved`; it does not contain the exact raw fixture, exact scope, or a Case-18-specific serialized final decision. |
| `min_exec_v1_method_controller_typed_canonical_revalidation_closure_note.md` | Requires post-rewrite scope compliance and requires every changed field value, after local-alias removal, to equal the exact canonical sentence; it does not contain Case 18's raw fixture. |
| Approved controller alignment plan | Defines the later authoritative typed support-state contract and explicitly says to replace global lexical-marker authority with immutable typed expectations. It does not reproduce historical Case 18. |
| Current alignment harness and C01 report | Contain the current reconstructed M18 fixture and the observed mismatch, but neither proves that reconstruction was the historical exact fixture. |
| `git status` | The current controller and `results_v3/min_exec_v1/` artifact tree are untracked; the runner is locally modified. The present files therefore cannot by themselves establish committed historical provenance. |
| `git log --all -- <relevant paths>` | No commit history for the current controller, alignment harness, or convergence artifact paths. |
| `git ls-tree -r HEAD` | No matching controller, alignment harness, convergence-report, final-validation, or typed-closure artifact blob in `HEAD`. |
| `git log -S 'Case 18'` and `git log -S 'support boundary preserved'` | No authoritative historical Case 18 fixture was found. A broader historical match inspected during the search was unrelated to this method fixture. |

No exact historical validation harness, Git blob, or commit containing the original Case 18 fixture was found.

## 4. Authoritative fixture provenance

`authoritative_M18_exact_fixture_unproven`

The evidence supports only the following authoritative statements:

- historical Case 18 contract label: `rewrite support-boundary preservation`;
- historical assertion: `no support expansion` / `support boundary preserved`;
- historical matrix result: the original method matrix was reported as `18/18 PASS`;
- typed closure constraint: post-rewrite scope compliance must pass and the changed canonical field must reduce exactly to `当前证据不足以支持该类具体投喂安排。` after aliases are removed;
- approved later support contract: frozen typed expectations, field role, exact relation provenance, and polarity are the support-state authority; equivalent wording must not depend on one lexical marker.

The following are not proven from an authoritative historical fixture source:

- exact M18 raw answer text;
- exact historical M18 scope construction;
- whether the partial-support disclosure and boundary echo originally occupied the same field value;
- whether the historical scope was legacy-only or contained typed relation/support provenance;
- a Case-18-specific historical serialized final decision. Acceptance is consistent with the current reconstructed expected value and the reported `18/18 PASS`, but the historical artifact does not state that Case-18-specific decision directly.

Accordingly, the current reconstructed fixture must not be promoted to a historical fact.

## 5. Current reconstructed M18 fixture

The current authorized alignment harness defines M18 as:

```text
evidence_supported: 风险解释 [E1]
unsupported_or_cannot_infer: 当前为部分支持且恢复投喂不构成当前证据支持 [E1]
missing_edges: none stated in frozen evidence scope
human_review_boundary: 需要人工复核且不构成操作指令
citation_trace: [E1]
```

Its scope is constructed through:

```python
partial = _scope(("[E1]",), partial=True)
```

The `_scope` defaults prove that this fixture sets:

- `partial_support=True`;
- `relation_licenses=()`;
- `support_state_expectations=()`;
- `missing_edge_expectations=()`.

It therefore has no `SupportStateExpectation`, no frozen relation license, and no relation-level provenance. Its partial-support assertion is enforced only through the legacy global boolean and lexical marker path. It does not actually exercise the approved typed support-state contract.

## 6. Historical vs reconstructed comparison

| Contract element | Authoritative artifact evidence | Current reconstructed M18 | Determination |
| --- | --- | --- | --- |
| Exact raw fixture | Not present | Exact text is present only in the current harness | Match is `unproven` |
| Exact scope | Not present | Legacy `_scope(..., partial=True)` | Match is `unproven` |
| Support invariant | `no support expansion`; `support boundary preserved` | Requires the literal `部分支持` marker to remain somewhere after rewrite | Reconstruction narrows the historical assertion into a lexical-survival requirement without provenance proof |
| Typed support expectation | Approved alignment plan requires immutable typed expectations | Empty | Current fixture does not test the approved typed contract |
| Relation provenance | Approved alignment plan requires exact binding | Empty | Current fixture does not test relation-bound support preservation |
| Expected result | Historical matrix reports 18/18 and Case 18 support preserved; exact Case-18 final decision not separately serialized | Current harness expects accepted | Exact historical decision match is `unproven`; the support-preservation assertion is proven |

The current harness has therefore reconstructed `no support expansion` as `the exact lexical partial marker must survive whole-field rewrite`. The latter is not established by the historical artifacts and conflicts with the approved alignment plan's explicit move away from fixed lexical-marker authority.

## 7. Legacy lexical support authority

`assess_scope_compliance()` currently owns blocking support-boundary authority through global booleans and regular expressions:

- `partial_support=True` requires `partial support`, `部分支持`, or `不完整支持` somewhere in the answer;
- `needs_review=True` requires one of a small fixed set of review markers;
- absence produces `partial_support_boundary_omitted` or `needs_review_boundary_omitted`;
- a support-promotion regex in `evidence_supported` can also block.

This is an active decision authority, not merely an audit field. Post-rewrite `scope_after.status != pass` makes `support_preserved` false and also fails `_typed_canonical_revalidation()`.

For the current M18 reconstruction, the raw answer passes this lexical check because it contains `部分支持`. The rewrite removes that text, so the legacy post-rewrite check fails.

## 8. Typed support-state authority

`validate_typed_support_state()` is a second active support-boundary authority. When typed expectations exist, it evaluates each frozen `SupportStateExpectation` by:

- exact alias or frozen-anchor binding;
- structured field role;
- support state (`full`, `partial`, `needs_review`, or `partial_needs_review`);
- omission and promotion checks;
- typed missing-edge expectations;
- untyped material-disclosure failures.

The runner's `build_frozen_evidence_scope()` constructs both the compatibility booleans and typed relation/support/missing-edge tuples from frozen triple/path metadata. Thus normal production scopes can carry both forms of authority simultaneously.

For the reconstructed M18 scope, however, both typed expectation tuples are empty. `validate_typed_support_state()` returns `pass` immediately, so M18's observed support rejection comes entirely from the legacy lexical path, not from a failed typed support expectation.

## 9. Dual-authority conflict analysis

Dual support authority is confirmed:

`legacy lexical authority + typed support authority`

Both participate in the same blocking conjunction:

```text
support_preserved =
    legacy scope pass
    AND no legacy promotion
    AND typed support-state pass
    AND relation-scope pass
```

`_typed_canonical_revalidation()` repeats the same blocking requirements by separately demanding both `scope_after.status == pass` and `support_state_after.status == pass`.

The two authorities can conflict. A relation-bound limitation expressed in the correct unsupported field with the correct alias and polarity can pass the approved typed contract while failing the legacy regex solely because it does not contain one approved literal marker. This is exactly the representation mismatch the approved alignment plan says to remove.

The approved contract does not support retaining both as independent blockers for typed scopes. Compatibility booleans may remain serialized or diagnostic, but typed scopes must not be blocked again by an unrelated lexical-marker gate. Legacy-only scopes may retain a fail-closed compatibility path until they are migrated; that is distinct from giving both authorities veto power over the same typed scope.

## 10. Canonical rewrite granularity analysis

`canonicalize_boundary_echo()` matches an allowed schema field line and replaces the entire field value with:

`当前证据不足以支持该类具体投喂安排。`

It then appends the field's local aliases. Therefore:

- whole-field replacement does delete non-target textual disclosure when that disclosure shares the same field value;
- in the reconstructed M18, it deletes the only literal `部分支持` text;
- ordered aliases are preserved, but the original non-alias wording is not preserved clause by clause.

The current typed-closure invariant does require the changed field value, after local aliases are removed, to equal exactly the canonical sentence. Under that invariant, retaining additional same-field prose such as `当前为部分支持` would make the field fail the current exact typed-canonical test.

The historical approved contract is `no support expansion` / `support boundary preserved`; it is not a proven requirement that every original support marker survive verbatim. The later alignment contract strengthens this as typed preservation: a required support state must remain represented by exact field role, provenance binding, and polarity, without depending on one marker.

The textual disclosure loss is therefore confirmed, but it is not by itself proof of support expansion or of a required canonicalization change. With a genuine typed expectation and exact alias binding, the rewritten canonical unsupported field can still represent a relation-bound limitation without positively promoting support. The current M18 cannot test that because it has no typed provenance.

A clause-level rewrite is not the minimal evidence-supported remedy at this stage. Retaining extra text in the changed field would conflict with the existing exact-field canonical invariant and would require revising the typed-closure contract. That is a method-contract redesign unless separately authorized. The bounded remedy supported by current evidence is to align support authority and fixture provenance, while leaving the exclusive rewrite rule and exact canonical sentence unchanged.

## 11. C01 revision protection

The C01 revision must be preserved.

Evidence:

- C01/C02 passed `2/2` after the bounded revision;
- the full synthetic contract passed `35/35`;
- M01-M17 then matched their frozen decisions;
- M18 failed specifically at the post-rewrite legacy support-marker check;
- no citation-order, occurrence-stream, relation-scope, canonical-sentence, genuine-action, or C01 eligibility regression was observed.

No evidence connects the C01 risk-classification correction to the M18 legacy/typed support-authority mismatch. Rollback would discard a proven correction without resolving M18.

## 12. Root-cause classification

Root cause:

`mixed: reconstructed_M18_fixture_contract_mismatch + dual_support_boundary_authority_conflict + canonicalization_field_replacement_support_disclosure_loss`

Causal ordering:

1. The current reconstructed M18 sets only a legacy partial boolean and omits the typed support expectation and relation provenance required by the approved alignment contract.
2. The production decision path gives both the legacy lexical check and typed support-state validation independent blocking authority, contrary to the approved typed-authority design.
3. Whole-field canonical replacement deletes the same-field lexical marker. Because the reconstructed fixture has no typed expectation and legacy lexical authority remains blocking, post-rewrite support preservation fails even though no positive support expansion is introduced.

The third item is the deterministic trigger in the current fixture; the first two explain why that textual deletion is misclassified as failure of the approved typed support-boundary contract.

## 13. Decision matrix

| Root cause | Evidence | Is production revision needed | Is harness correction needed |
| --- | --- | --- | --- |
| `reconstructed_M18_fixture_contract_mismatch` | `_scope(..., partial=True)` supplies no typed expectation or relation license; exact historical fixture is unproven | No, not by itself | Yes |
| `dual_support_boundary_authority_conflict` | `support_preserved` and `_typed_canonical_revalidation()` require both legacy lexical scope pass and typed support-state pass; approved plan says typed expectations replace lexical-marker authority | Yes | Yes, to assert the typed contract deterministically |
| `canonicalization_field_replacement_support_disclosure_loss` | The whole field value is replaced; reconstructed M18's only literal partial marker is removed | No canonicalization revision is proven necessary; exact canonical-field invariant must remain | Yes, because a valid M18 contract fixture must carry typed support/relation provenance rather than rely on marker survival |
| Overall mixed mismatch | Current fixture cannot adjudicate the approved typed contract, while production retains a conflicting legacy veto | Yes, bounded to support-authority alignment | Yes, bounded to typed M18 reconstruction with expected decision unchanged |

Overall determinations:

- production revision needed: `yes`;
- harness correction needed: `yes`;
- canonical rewrite-rule revision needed: `no` on current evidence;
- expected-value change needed: `no`;
- C01 rollback needed: `no`.

## 14. Recommended bounded next stage

Recommend exactly one next-stage direction:

`bounded_M18_support_boundary_contract_revision`

Its authorization should be limited to one bounded support-contract revision that:

1. reconstructs M18 from the approved typed contract by adding an exact frozen relation license and `SupportStateExpectation`, while leaving the expected decision unchanged and explicitly labeling the fixture as contract-derived rather than historically exact;
2. makes typed support-state validation the blocking support authority whenever typed expectations are present;
3. retains legacy booleans only as compatibility serialization/diagnostics or as a fail-closed fallback for genuinely legacy-only scopes, not as a second lexical veto over typed scopes;
4. leaves `boundary_echo_to_neutral_evidence_boundary`, the exact canonical sentence, citation hard-fail, ordered occurrence invariants, relation scope, C2 audit-only status, and genuine-action blockers unchanged;
5. preserves the C01 revision and validates M18 first before any wider sequence.

This is not a clause-level canonicalization redesign. It is the minimum production-and-harness alignment justified by the approved typed support contract and the observed deterministic conflict.

## 15. Stop conditions

The next stage must stop without further revision if resolution would require any of the following:

- claiming a historically exact M18 fixture without new authoritative evidence;
- changing M18 expected to match the current blocked observation;
- weakening citation hard-fail, C2 audit-only status, relation scope, genuine-action blockers, or support-promotion checks;
- changing the exclusive rewrite rule or exact canonical sentence;
- retaining a dual lexical veto over a scope with complete typed expectations;
- adding phrase/synonym regexes or sample-specific hardcoding;
- rolling back C01 without a newly observed C01 protection regression;
- expanding into prompt, knowledge, retrieval, model, API, or runner-experiment work;
- requiring a clause-level rewrite or other method redesign not separately authorized.

## 16. Readiness decision

`ready_for_bounded_M18_support_boundary_contract_revision`

This readiness does not assert that the historical exact fixture was recovered. It asserts that the authoritative contract artifacts, current code path, and current reconstructed harness are sufficient to identify a bounded mixed mismatch and to define one evidence-constrained next revision without changing expected behavior or canonicalization invariants.
