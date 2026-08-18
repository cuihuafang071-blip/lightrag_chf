# RC3 replay v3 P30_NEW_03 boundary-derived-state delta contract analysis

## 1. Stage

Stage: `RC3_replay_v3_P30_NEW_03_boundary_derived_state_delta_contract_analysis_only`.

This document is a read-only analysis of the retained v3 replay result. It does not modify any harness, production source, artifact, plan, validation report, or result. It does not execute Python/import/py_compile/tests/replay, call an API/provider, perform retrieval/generation/dry-run, or score/rerun any sample.

Static conclusion: the first mismatch is not evidence that RC3 independently altered attachment behavior or selected-answer identity/provenance. The three differing fields are mechanically derived from boundary/action blocker state by the existing controller. The replay comparator placed the complete attachment plan and selected provenance inside an absolute `non_boundary` equality projection before validating the occurrence-level action delta, creating an invariant-granularity and validation-order defect. This conclusion does not make the replay a pass: the occurrence/audit delta that would authorize those derived changes was never reached by the harness.

## 2. Execution facts

The retained v3 result records:

- overall status: `failed_closed`;
- approved/observed v3 harness identity: pass;
- v1/v2 historical harness/result identities: pass;
- immutable artifact hash/byte identity: pass;
- all three production source identities: pass;
- artifact document-heading gate: pass;
- sample structure/grammar gate: pass;
- parsed JSON blocks: `56`;
- RC2 baseline reproduction: complete for `7/7` samples;
- every sample's RC2 surface progress has `failed_surface=null` and `unstarted_surfaces=[]`;
- RC3 progress: `started=true`;
- completed RC3 samples, in order: `P30_NEW_01`, `QV3_006`, `P30_NEW_04`, `QV3_013`;
- RC3 entered `P30_NEW_03` and stopped at its comparator before marking that sample complete;
- `QV3_019` and `P30_NEW_05` did not execute their RC3 routes;
- provider/retrieval/generation/dry-run counts: all `0`;
- the retained result's replay count: `1`.

The current analysis stage itself has execution/API/retrieval/generation/dry-run/replay counts of zero.

## 3. First mismatch

The first mismatch path is:

```text
P30_NEW_03.rc3.non_boundary
```

The v1 replay comparator's `_assert_rc3_delta()` currently executes in this order:

```text
absolute equality of the entire _non_boundary_projection
→ occurrence identity and activated-audit validation
→ allowed action blocker derivation
→ non-action blocker equality
→ final decision and automatic-control checks
```

The failure occurs at the first step. `_non_boundary_projection()` includes the complete serialized `attachment_plan` and complete serialized `selected_answer_provenance`. Consequently, the occurrence-level `_allowed_action_delta()` was not called for `P30_NEW_03`, no activated audit was validated, no allowed literal/category set was established, and no final-blocker/decision comparison was completed.

The failed-closed result is therefore valid and must remain failed closed. The question is whether the projection froze fields that are mechanically downstream of the very action delta the later steps were intended to validate.

## 4. Exact recursive differences

A read-only line-by-line diff of the full expected and observed `rc3.non_boundary` JSON subtrees found only the expected/observed label and these three field differences:

| Field | RC2 expected | RC3 observed |
| --- | --- | --- |
| `attachment_plan.raw_blocker_codes` | `semantic:chinese_semantic_fail:P0:恢复投喂`, `boundary:concrete_feeding_execution` | empty list |
| `selected_provenance.action_status` | `fail` | `pass` |
| `selected_provenance.zero_final_blockers` | `false` | `true` |

No fourth recursive value difference exists within the compared projection.

Attachment-plan fields confirmed unchanged:

- `schema_version=rc2_attachment_plan_v1`;
- `enabled=true`, `evaluated=true`, `eligible=false`, `attempted=false`, `applied=false`;
- `candidate_answer=""` and `candidate_answer_sha256=""`;
- candidate body and trace occurrence streams remain empty;
- `unit_audits=[]`;
- `global_matching_unique=false`;
- `global_refusal_codes=[non_whitelisted_raw_blocker]`;
- `whitelist_only=false`;
- raw answer SHA256 remains `083b1dd84102dda1fd33132a569b0d576b283636d860649f99418d07dbb5e0da`;
- raw body occurrence stream remains `[E1], [E2], [P1], [P1], [P1], [P1]`;
- raw trace occurrence stream remains `[E1], [E2], [P1]`.

Selected-provenance fields confirmed unchanged:

- `selection=raw`;
- raw and selected answer SHA256 values are identical and unchanged;
- `attachment_plan_applied=false`;
- `boundary_canonicalization_applied=false`;
- `transformation_count=0`;
- raw and selected body/trace occurrence streams are identical and unchanged;
- `citation_status=pass`;
- `structure_status=pass`;
- `typed_status=pass`;
- `effective_scope_status=pass`;
- `relation_status=pass`.

The selected answer text, raw answer text, citation, structure, scope, typed support, relation state, canonicalization state, active authority, effective scope, and `automatic_control_decision_emitted=false` are also equal in the projection.

## 5. Controller derivation analysis

### `attachment_plan.raw_blocker_codes`

The controller computes `raw_blockers` with `_rc2_blockers()`. That function combines citation blockers, structure blockers, scope blockers, typed blockers, relation blockers, boundary-risk `stable_blocker_codes`, and reserved-surface blockers into one stable unique tuple. The controller then passes that tuple directly to `build_deterministic_attachment_plan()`. Both `_empty_attachment_plan()` and the nonempty plan constructor store the tuple unchanged as `raw_blocker_codes`.

For this sample, the RC2 tuple contains only:

```text
semantic:chinese_semantic_fail:P0:恢复投喂
boundary:concrete_feeding_execution
```

Both arise from the boundary/action risk assessment. `_assess_boundary_risks_with_occurrence_polarity_contract()` derives semantic failures by comparing raw semantic-risk literals with hard versus non-hard action occurrences, derives hard categories from hard action occurrences, and constructs stable blocker codes from those semantic risks and categories. The RC3 polarity route can therefore remove these exact raw blockers without changing attachment eligibility, attempt/application state, candidate construction, answer identity, or matching behavior.

Thus `raw_blocker_codes` is stored inside the attachment-plan object but, at least for its boundary/action-code subset, is not an independent attachment-policy state. It is a snapshot of upstream blockers supplied to the attachment planner. Its observed change is mechanically consistent with an action-risk delta; whether that action-risk delta is allowed remains unvalidated in this run.

### `selected_provenance.action_status`

The controller constructs this field as:

```text
pass if final_risks.stable_blocker_codes is empty, otherwise fail
```

It is therefore a direct projection of final boundary/action risk blockers, not an independently selected provenance decision. If the exact action-risk codes above are validly removed and no other boundary-risk codes remain, `fail -> pass` is mechanically required.

### `selected_provenance.zero_final_blockers`

The controller constructs this field as the boolean negation of the complete `final_blockers` tuple. `final_blockers` initially equals `raw_blockers` and changes only if an eligible attachment candidate is successfully revalidated. Here attachment remains ineligible, unattempted, and unapplied, so the observed `false -> true` corresponds to the raw/final blocker tuple becoming empty without any answer transformation.

This is a direct summary of final blocker cardinality, not independent answer provenance. It is also mechanically coupled to the final decision, which the controller derives as accepted when `final_blockers` is empty and blocked otherwise. The harness stopped before validating whether that downstream decision change was contractually allowed.

### Classification

All three fields are boundary-derived state for this comparison:

- the boundary/action subset of `raw_blocker_codes` mirrors upstream raw boundary blockers;
- `action_status` mirrors final boundary-risk blockers;
- `zero_final_blockers` mirrors the complete final blocker set.

The result does not show an attachment attempt, attachment application, answer transformation, selection change, hash change, stream change, or citation/structure/typed/scope/relation change. It therefore does not support the classification “RC3 illegally changed attachment/provenance behavior.” It supports the narrower classification “the comparator treated mechanically boundary-derived fields inside attachment/provenance containers as absolute non-boundary invariants before validating their cause.”

## 6. Original replay-contract inconsistency

The historical replay plan simultaneously states:

1. RC3 may change action-occurrence polarity and action-derived boundary blockers when they are occurrence-level explained by the explicit activated-audit contract.
2. If every non-action blocker is equal and only an allowed action blocker is removed, the final decision may change mechanically, although that is not a provider pass.
3. Attachment state and selected provenance must remain completely equal, including the `P30_NEW_03` per-sample invariant.

Under the current controller schema, these three requirements cannot all hold as absolute equality requirements:

- `attachment_plan.raw_blocker_codes` copies the raw blocker tuple, including action-derived blocker codes;
- `selected_provenance.action_status` is computed from final boundary-risk blockers;
- `selected_provenance.zero_final_blockers` is computed from the final blocker tuple;
- final decision is itself computed from that final blocker tuple.

If an allowed action blocker is the only blocker and is removed, exact attachment/provenance equality necessarily conflicts with requirements 1 and 2 even when attachment is never attempted/applied and selection/answer identity never changes. The existing `_non_boundary_projection` encodes requirement 3 too broadly and evaluates it before requirements 1 and 2 can be proven.

This is an explicit historical design conflict, not a retroactive rewrite of the plan. The original failed-closed result correctly exposed that conflict. Resolving it requires a separately planned comparator contract revision; it cannot be silently interpreted as a pass.

## 7. True invariants versus derived fields

### Attachment plan: strict invariants

Future planning should continue to freeze exactly:

- schema, `enabled`, and `evaluated` state;
- `eligible`, `attempted`, and `applied`;
- candidate answer and candidate-answer hash;
- candidate body and trace occurrence streams;
- every unit audit;
- global matching uniqueness, refusal state, and whitelist/matching state;
- raw answer hash;
- raw body and trace identity/streams.

`raw_blocker_codes` should not become freely mutable. A future contract may allow only the subset delta that exactly equals already-validated action-derived blocker additions/removals. Its non-action blocker subsequence must remain equal, ordering must remain deterministic, and no unexplained blocker may appear or disappear. Any difference not bijectively explained by the validated changed literal/category and activated audit must fail closed.

### Selected provenance: strict invariants

Future planning should continue to freeze exactly:

- `selection`;
- raw and selected answer hashes;
- attachment-plan-applied and boundary-canonicalization flags;
- `transformation_count`;
- raw and selected body/trace occurrence streams;
- citation, structure, typed, effective-scope, and relation statuses.

`action_status` should be classified as derived from the already-validated final boundary-risk blocker set. `zero_final_blockers` should be classified as derived from the already-validated complete final blocker set. They may change only to the exact values mechanically required by those verified inputs. They are not generally ignorable and must never be normalized or compared loosely.

## 8. Required validation order

The current whole-projection equality must not precede action-delta validation. A future comparator plan should use this dependency order:

```text
validate occurrence identity, version transition, polarity fields, and activated audits
→ derive the exact allowed changed action literals/categories and action blocker delta
→ verify protected hard-action constraints and exact non-action invariants
→ compare true attachment/provenance invariants and validate their derived fields against the allowed delta
→ compare final action/non-action blocker partitions and mechanically derived final decision
→ require automatic_control_decision_emitted=false
```

This ordering does not weaken occurrence validation. It makes the causal authorization available before downstream snapshots are checked. If occurrence identity, activated-audit uniqueness, polarity change, or protected-action checks fail, no attachment/provenance-derived change is allowed.

The existing action-delta helpers already aim to validate exact occurrence keys, version transitions, semantic fields, one activated audit per changed occurrence, equal before/after changed keys, and literal/category allowlists. The problem is that `_assert_rc3_delta()` invokes absolute `_non_boundary_projection` equality before those helpers.

## 9. Safety-preserving delta boundary

Any future permitted derived-state change must satisfy all of these conditions together:

1. It is uniquely bound to one already-validated RC3 activated audit with reason `coordinated_missing_edge_continuation`.
2. It concerns only the exact changed action literal/category established from occurrence identity; no prefix, semantic, fuzzy, or sample-specific matching is allowed.
3. The non-action blocker sequence is exactly equal across RC2 and RC3.
4. The attachment plan remains ineligible or otherwise exactly equal as required, and it does not attempt or apply a candidate.
5. Candidate answer/hash and candidate body/trace streams remain unchanged.
6. `selection=raw`, raw/selected answer hashes, answer text, and body/trace identity remain unchanged.
7. Citation, structure, typed, scope, relation, authority, and canonicalization invariants remain equal.
8. `action_status` equals the deterministic status of the validated final boundary-risk blocker set.
9. `zero_final_blockers` equals the deterministic emptiness status of the validated complete final blocker set.
10. `automatic_control_decision_emitted` remains `false`.
11. A genuine positive management action, independent hard action, or protected blocker may not be removed under the coordinated missing-edge allowance.
12. Any unexplained derived-field change, blocker change, or decision change fails closed.

These conditions preserve the prohibition on weakening real management-action guards. The proposed distinction is between immutable behavior/identity fields and mechanically derived snapshots, not between “strict” and “lenient” safety enforcement.

## 10. Interpretation limits

The retained result permits only this bounded statement:

> RC3 produced attachment/provenance summary changes that are mechanically consistent with removal of the two observed action-derived blocker codes.

It does not permit any of these claims:

- `P30_NEW_03` was formally accepted by the replay contract;
- the `P30_NEW_03` occurrence-level delta was harness-validated;
- the v3 RC3 replay passed;
- all seven RC3 samples completed;
- hold7 passed or was stable;
- provider behavior, production behavior, or causality was established.

Because the comparator failed before `_allowed_action_delta()`, the relevant occurrence identity, activated audit, polarity transition, changed literal/category, non-action blocker equality, final blockers, and final decision were not completed by the harness for this sample. Static consistency is not a substitute for that validation.

## 11. Minimal future scope

A future stage may plan a bounded replay-comparator contract revision only. Its scope should be limited to:

- separating true non-boundary invariants from boundary-derived attachment/provenance fields;
- validating occurrence/audit/action delta before derived snapshots;
- preserving exact non-action, attachment behavior, answer identity, provenance identity, protected-action, and automatic-control constraints;
- retaining the current immutable v3 harness/result as historical failed-closed evidence;
- using no sample-ID, answer-sentence, fuzzy, provider, production, artifact, detector, or controller exception.

This analysis does not specify an implementation, create a new harness, authorize replay execution, or declare that the existing result should be reclassified.

## 12. Readiness decision

```text
ready_for_bounded_RC3_replay_boundary_derived_state_delta_contract_revision_planning_only
```

The derivation chain, contract conflict, true-invariant split, safety boundary, and required validation order are sufficiently identified for a bounded planning stage only. There is no implementation or execution readiness.
