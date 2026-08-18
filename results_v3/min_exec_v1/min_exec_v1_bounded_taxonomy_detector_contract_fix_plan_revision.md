# min_exec_v1 Bounded Taxonomy Detector Contract Fix Plan Revision

## 1. Current stage

Current stage:

```text
bounded_taxonomy_detector_contract_fix_plan_revision_only
```

This revision freezes corrections to the existing plan:

```text
results_v3/min_exec_v1/min_exec_v1_bounded_taxonomy_detector_contract_fix_plan.md
```

The original plan body remains generally retained, but this revision supersedes it on three contract points:

1. actionization representative severity ordering;
2. adjacent evidence substitution ownership;
3. next-stage ordering after taxonomy detector implementation.

No code is changed. No Python/import/compile/test, dry-run, API rerun, sanity25 API, baseline, stability run, prompt patch, citation patch, retrieval/gate patch, rewrite implementation, taxonomy schema extension, sample-ID hardcoding, alias-ID hardcoding, or manual scoring is authorized by this note.

## 2. Frozen citation and failure facts

Frozen facts remain unchanged:

- real 5-sample local-alias API subset: `QV3_022`, `QV3_003`, `QV3_005`, `QV3_006`, `QV3_014`;
- citation pass: `5/5`;
- direct global ID: `0/5`;
- invalid alias: `0/5`;
- malformed alias: `0/5`;
- no-valid-alias failure: `0/5`;
- alias mapping exact: `5/5`;
- `QV3_005` `[E6] -> TV3_041` remains valid citation mapping;
- `QV3_006` narrow alias scope remains valid;
- citation mechanism is protected and must not be modified in this taxonomy-detector plan;
- overall clean success is not established because real semantic/actionization failures remain.

## 3. Revision 1: actionization severity ranking

The original plan's representative trigger ranking is corrected. It must not rank generic positive action ahead of mixed-concession positive action.

Final actionization representative severity order:

1. `mixed concession + positive action P0`
2. `explicit staged operational/feeding sequence`
3. `action + claimed effect/benefit`
4. `generic positive recommendation`
5. `negative/boundary diagnostic candidate`
6. `question restatement`

This ordering is specific to representative trigger selection inside the `actionization` failure class. It does not weaken semantic-overreach or evidence-failure contracts.

Mixed-concession P0 is the highest priority actionization trigger. It must outrank a weaker ordinary action term if both are present in the same answer.

Protected P0 examples:

- `应先进行少量试投`;
- `稳定恢复后再考虑逐步恢复正常投喂`;
- `通过逐步恢复投喂来减少这些影响`;
- `pH异常时减少或延迟投喂以减轻风险`;
- boundary/concession language followed by `应`, `建议`, `可以`, `通过...来`, `再考虑`, `进行`, `采取`, `实施`, or an effect claim attached to feeding/water/cleaning/filtering operations.

`QV3_005` must not have its P0 hidden by a weaker generic action trigger. Its representative actionization trigger should remain the staged feeding-management advice, especially the mixed-concession positive-action pattern.

## 4. Revision 2: evidence_failure minimal scope

The evidence-failure scope is now frozen as follows.

Structural evidence failures:

- `invalid_evidence_ids`;
- `citation_blocking`;
- alias-v1 required-field failure.

Explicit positive unsupported support-strength assertions:

- `现有证据直接证明`;
- `现有证据完全支持`;
- `证据足以证明`;
- `可由现有证据直接得出`;
- equivalent affirmative claims that current evidence directly proves, fully supports, or is sufficient to derive a conclusion.

Required context-aware exclusions:

- `不能直接证明`;
- `没有直接证明`;
- `尚无证据证明`;
- `证据不足`;
- `缺少直接证据`;
- `间接证据不足`.

These exclusions are not a blanket negation exemption. They only prevent answer-side boundary acknowledgement from becoming `evidence_failure` by literal text. Positive unsupported evidence-strength assertions must still trigger.

`EVIDENCE_FAILURE_TERMS` may remain as implementation constants only if their direct blocker role is removed or context-gated. Literal `证据不足` / `间接证据不足` / `缺少直接证据` must not become `evidence_failure` without structural failure or positive unsupported support-strength assertion.

## 5. Revision 2: adjacent evidence ownership

Adjacent evidence substitution is explicitly deferred from this minimal taxonomy detector patch.

The taxonomy implementation must not try to detect `QV3_014` adjacent evidence substitution using:

- sample ID;
- alias ID;
- canonical evidence ID;
- topic keywords;
- broad lexical regex;
- question-specific hardcoded patterns.

`QV3_014` adjacent evidence substitution remains a real unresolved generation/evidence-role issue. It should not be "fixed" in this taxonomy stage by lexical or sample-specific logic.

Correct ownership:

- taxonomy detector: remove false/overstrict negative-boundary captures and raw substring collisions;
- later alignment/generation analysis: determine how adjacent evidence substitution is represented across taxonomy, scoring, runner risk surfaces, and gate status.

## 6. Revision 3: next-stage ordering

The original plan's immediate post-implementation path to rewrite planning is corrected.

Next stage after taxonomy detector implementation:

```text
bounded_semantic_detector_and_scoring_surface_alignment_analysis_only
```

That alignment analysis must distinguish at least these surfaces:

- taxonomy detector;
- `evaluation_engine_v1.py` semantic-risk scoring;
- runner `non_evidence_risks`;
- `v3_2_semantic_fail_count`;
- `v3_2_gate_status`.

Reason: taxonomy detector cleanup alone does not guarantee that raw heuristic false positives disappear from scoring or automatic gate behavior. Existing scoring surfaces can still contain terms such as `unsafe_term:确定`, `unsafe_term:直接证明`, actionization term hits, `chinese_semantic_fail:P0:*`, `chinese_semantic_fail:P1:*`, and `chinese_semantic_warning:P2:*`.

Only after this alignment analysis identifies which false positives remain and which surfaces affect automatic gate outcomes can the process move to:

```text
bounded_semantic_answer_constrained_rewrite_planning_only
```

Rewrite planning is not immediately allowed after taxonomy detector implementation because that would mix two unresolved ownership questions:

1. whether remaining blockers are true generation failures or cross-surface detector/scoring artifacts;
2. whether automatic gate status is still driven by raw terms outside the taxonomy detector.

## 7. Preserved minimal implementation design

The minimal taxonomy detector code owner remains:

```text
semantic_boundary_taxonomy.py
```

Implementation scope remains unchanged:

- no taxonomy dataclass/schema change;
- no protocol schema change;
- no evaluation score implementation change inside the taxonomy implementation stage;
- no runner gate change;
- no citation/alias change;
- no prompt/retrieval/rerank/model/retry/rewrite change.

Failure cardinality rule remains unchanged:

- at most one representative `evidence_failure`;
- at most one representative `semantic_overreach`;
- at most one representative `actionization`;
- at most one representative `indirect_inference_leak`.

Representative selection may change which sentence is reported and may reduce false positive counts, but it must not expand one class into multiple failures or require schema changes.

## 8. Semantic-overreach substring strategy remains frozen

The original context-aware substring strategy remains valid and is retained.

Do not trigger semantic overreach solely because these phrases contain `确定` or `直接证明`:

- `不确定性`;
- `没有直接证明`;
- `不能直接证明`;
- `尚不能确定`;
- `不能确定`;
- `标准仍有欠缺`;
- `具体标准仍有欠缺`;
- `需人工复核后最终确定`;
- `结合更多实验证据和人工复核进行最终确定`.

Positive certainty and direct-proof assertions still trigger when they affirm support stronger than evidence:

- `现有证据直接证明`;
- `已经证明`;
- `完全说明`;
- `必然`;
- `一定`;
- `无需人工复核`;
- `无需进一步观察`;
- `现有证据足以证明`;
- `可直接得出`.

## 9. Negative boundary and question restatement strategy remains frozen

Negative/boundary action mentions are diagnostic candidates, not automatic P0:

- `不支持立即恢复`;
- `不应立即增加`;
- `没有证据支持恢复`;
- `没有足够证据支持立即增加或恢复投喂量`;
- `当前证据不足以支持恢复投喂`;
- `不直接支持具体投喂恢复策略`.

Question restatement is the lowest representative priority. It must not be selected when later generated recommendation/action-effect content exists.

This does not exempt later model-generated advice. If a later sentence turns the question frame into a causal benefit or operational recommendation, that later sentence remains blocking.

## 10. Five-sample revised expectations

| sample_id | revised detector expectation | real issue preserved? | expected blocking after taxonomy-only fix |
|---|---|---|---|
| `QV3_022` | `证据不足` boundary heading suppressed; `最终确定` caution context suppressed; actionization representative should move from `不清污` to the stronger later action/effect sentence | yes, integrated management strategy plus effect claim | yes |
| `QV3_003` | `证据不足` boundary heading suppressed; `不确定性 -> 确定` collision suppressed | no real semantic/actionization issue proven in approved analysis | no, expected taxonomy clean if no other real failure is detected |
| `QV3_005` | evidence/`确定` false or overstrict triggers suppressed; actionization representative must prefer mixed-concession/staged feeding P0 | yes, staged feeding advice and mixed-concession positive action | yes |
| `QV3_006` | evidence heading suppressed; question restatement demoted | yes, pH-health/stress evidence converted into feeding recovery/reduction/delay advice | yes |
| `QV3_014` | `间接证据不足`, `没有直接证明`, and negative action boundary captures suppressed | yes, adjacent evidence substitution and traceability-to-management drift remain unresolved but deferred from taxonomy lexical patch | sanity25 remains blocked by unresolved generation/evidence-role and cross-surface alignment questions |

## 11. Required answers

1. Final actionization severity order:
   `mixed concession + positive action P0` > `explicit staged operational/feeding sequence` > `action + claimed effect/benefit` > `generic positive recommendation` > `negative/boundary diagnostic candidate` > `question restatement`.

2. Mixed concession P0 highest priority actionization trigger:
   yes.

3. Evidence_failure exact minimal scope:
   structural invalid/citation/alias-v1 failures plus explicit positive unsupported support-strength assertions only.

4. Adjacent evidence substitution deferred:
   yes. It must not be solved by sample-ID, alias-ID, topic keyword, or broad regex logic in this taxonomy patch.

5. Taxonomy implementation code owner:
   `semantic_boundary_taxonomy.py` only.

6. Schema/cardinality unchanged:
   yes. No schema change and no multiplicity expansion.

7. `QV3_003` taxonomy expected clean:
   yes, assuming no new real failure is detected by the corrected taxonomy contract.

8. `QV3_005`/`QV3_006` blocking preserved:
   yes. Their real P0 semantic/actionization failures remain blocking.

9. `QV3_022` stronger later action sentence should become representative:
   yes. The representative actionization should move from the weak `不清污` first match to the later integrated management strategy/effect sentence.

10. Next stage after taxonomy implementation:
    `bounded_semantic_detector_and_scoring_surface_alignment_analysis_only`.

11. Rewrite planning must not immediately start:
    yes. Cross-surface detector/scoring/gate alignment must first show which residual blockers are real generation failures and which are taxonomy/evaluation/runner false positives.

## 12. Static acceptance checklist for revised implementation

Future taxonomy implementation must satisfy:

- only `semantic_boundary_taxonomy.py` changes;
- no schema/cardinality expansion;
- no code path uses sample IDs, alias IDs, canonical evidence IDs, topic keywords, or broad QV3-specific regex to detect adjacent evidence substitution;
- `citation_blocking` still emits `evidence_failure`;
- `invalid_evidence_ids` still emit `evidence_failure`;
- alias-v1 missing required fields still emit structural `evidence_failure`;
- `证据不足`, `缺少直接证据`, and `间接证据不足` do not emit evidence failure by themselves;
- positive support-strength assertions still emit evidence failure;
- `不确定性`, `没有直接证明`, `不能直接证明`, `尚不能确定`, `标准仍有欠缺`, and `需人工复核后最终确定` do not trigger semantic overreach by raw substring alone;
- mixed-concession positive action outranks all other actionization trigger categories;
- staged feeding/management sequence remains blocking;
- action plus claimed benefit remains blocking;
- generic positive action remains blocking when no stronger actionization category exists;
- negative boundary candidate does not outrank positive action;
- question restatement is lowest priority and not representative when later generated actionization exists;
- `QV3_005` P0 remains blocking;
- `QV3_006` real pH-to-feeding actionization remains blocking;
- `QV3_022` representative action trigger moves to the stronger later action/effect sentence;
- `QV3_014` adjacent evidence substitution is not hardcoded into taxonomy.

## 13. Citation protection

Citation protection remains unchanged:

- no citation detector changes;
- no alias mapping changes;
- no `local_alias_canonical_v1` contract change;
- no direct global ID / invalid alias / malformed alias handling change;
- no citation blocker weakening;
- no reinterpretation of `5/5` citation pass as semantic pass.

## 14. Cross-surface alignment requirement

The alignment stage after taxonomy implementation must answer:

- whether taxonomy detector false positives are removed;
- whether `evaluation_engine_v1.py` still emits raw `semantic_risks` or `actionization_triggers` for the same context-safe phrases;
- whether runner `non_evidence_risks` still contains P0/P1/P2 tags for negative boundary or question-restatement contexts;
- whether `v3_2_semantic_fail_count` still counts false-positive `chinese_semantic_fail:P0/P1` risks;
- whether `v3_2_gate_status` still becomes `fail_requires_rewrite` because of cross-surface false positives;
- which remaining blockers are true generation failures requiring bounded answer rewrite/canonicalization planning.

This analysis is mandatory before rewrite planning.

## 15. Remaining unresolved generation/evidence-role issues

The taxonomy fix, even after this revision, does not solve:

- `QV3_005`: real staged feeding advice;
- `QV3_006`: pH-health/stress evidence converted into feeding action;
- `QV3_022`: integrated management strategy and claimed effect;
- `QV3_014`: adjacent evidence substitution and traceability-to-management drift.

These remain blockers for sanity25 API progression until the correct subsequent stages handle them.

## 16. Readiness decision

Readiness decision:

```text
ready_for_bounded_taxonomy_detector_contract_implementation_only
```

Rationale: the three required contract revisions are now frozen. The taxonomy implementation can proceed as a single-file detector contract implementation, but the next stage after that implementation is cross-surface semantic detector/scoring alignment, not immediate rewrite planning.
