# min_exec_v1 Bounded Taxonomy Detector Contract Implementation And Static Inspection Note

## 1. Current stage

Current stage:

```text
bounded_taxonomy_detector_contract_implementation_and_static_inspection
```

This note records the bounded implementation and static inspection only. No Python/import/compile/test, dry-run, API rerun, sanity25 API, manual scoring, baseline, or stability run was performed.

## 2. Frozen contracts

Approved basis:

- `results_v3/min_exec_v1/min_exec_v1_bounded_taxonomy_detector_contract_fix_plan.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_taxonomy_detector_contract_fix_plan_revision.md`

Frozen contracts implemented:

- structural `evidence_failure` has priority;
- answer-side `evidence_failure` is limited to explicit positive support-strength assertions;
- boundary acknowledgements such as `证据不足`, `缺少直接证据`, and `间接证据不足` are not automatic failures;
- semantic overreach uses context-aware handling for `确定` and `直接证明`;
- synthetic `risk_text` raw matching is removed;
- actionization uses answer-sentence candidates and severity-ranked representative selection;
- mixed concession plus positive action is the highest actionization representative priority;
- negative/boundary action mentions and question restatements are diagnostic only unless later/generated positive action content exists;
- schema/cardinality are unchanged.

## 3. File modified

Modified code file:

```text
semantic_boundary_taxonomy.py
```

Created note:

```text
results_v3/min_exec_v1/min_exec_v1_bounded_taxonomy_detector_contract_implementation_and_static_inspection_note.md
```

No evaluation, protocol, runner, prompt, retrieval, rerank, gate, citation, alias, or rewrite files were modified.

## 4. Previous detector flow

Previous flow in `semantic_boundary_taxonomy.py`:

1. `classify_runner_result(...)` selected answer and citation surfaces.
2. `semantic_risks` were joined into `risk_text`.
3. `classify_semantic_boundary(...)` built `sentences + [risk_text]`.
4. `_first_sentence_with_terms(...)` used raw `if term in sentence`.
5. `证据不足` could trigger `evidence_failure`.
6. `不确定性` could trigger `semantic_overreach` via `确定`.
7. `没有直接证明` could trigger `semantic_overreach` via `直接证明`.
8. The first action term could hide a stronger later generated action sentence.
9. `classify_runner_result(...)` could append citation evidence failure after answer-side evidence matching.

## 5. New evidence_failure flow

New answer-side flow:

1. `answer` is split by `split_sentences(...)`.
2. `invalid_evidence_ids` produce structural `evidence_failure`.
3. If no invalid evidence IDs exist, `_evidence_assertion_hit(...)` checks only finite explicit positive support-strength assertions:
   - `现有证据直接证明`
   - `现有证据完全支持`
   - `证据足以证明`
   - `可由现有证据直接得出`
4. Boundary acknowledgement text is no longer matched by `EVIDENCE_FAILURE_TERMS`.

Static implication:

- `证据不足`, `缺少直接证据`, `间接证据不足`, `当前结构化证据不足`, `不能直接证明`, `没有直接证明`, and `尚无证据证明` do not create answer-side evidence failure by literal text.
- No adjacent-evidence lexical detector was added.

## 6. New semantic-overreach flow

New semantic-overreach flow:

1. `_semantic_overreach_hit(...)` scans actual answer sentences only.
2. Positive certainty/support assertions still trigger:
   - `现有证据直接证明`
   - `已经证明`
   - `完全说明`
   - `必然`
   - `一定`
   - `无需人工复核`
   - `无需进一步观察`
   - `现有证据足以证明`
   - `可直接得出`
3. Raw `确定` / `直接证明` only trigger when the sentence is not covered by local suppression phrases.
4. Suppressed contexts include `不确定性`, `没有直接证明`, `不能直接证明`, `尚不能确定`, `不能确定`, `标准仍有欠缺`, `具体标准仍有欠缺`, `需人工复核后最终确定`, and `结合更多的实验证据和人工复核进行最终确定`.

This is not a blanket negation exemption: positive certainty terms still trigger even if other unrelated negative wording appears elsewhere in the answer.

## 7. New actionization candidate/ranking flow

New flow:

1. `_actionization_candidates(...)` scans actual answer sentences.
2. It ignores sentences without concrete action terms.
3. It records question restatement as severity 6 and non-blocking.
4. It records negative/boundary action mentions as severity 5 and non-blocking.
5. It records blocking actionization candidates for severity 1-4.
6. `_representative_actionization_hit(...)` selects the highest-priority blocking candidate only.
7. `BoundaryFailure.trigger_sentence` comes from the selected answer sentence, never from a synthetic risk token.

Implemented severity order:

1. mixed concession + positive action
2. staged operational/feeding sequence
3. action + claimed effect/benefit
4. generic positive recommendation
5. negative/boundary diagnostic candidate
6. question restatement

Categories 1-4 remain blocking. Categories 5-6 do not create `actionization` by themselves.

## 8. Structured risk-token handling

`semantic_risks` remains accepted by the function signature for interface compatibility, but it is no longer joined into synthetic `risk_text` and no longer participates in raw substring matching.

Static trace:

```text
answer/semantic_risks
-> split_sentences(answer)
-> semantic_risks retained only as non-trigger diagnostic-compatible input
-> no sentences + [risk_text]
-> no unsafe_term:确定 as representative trigger_sentence
```

## 9. Structural evidence-failure priority

Structural priority is preserved in two places:

1. `classify_semantic_boundary(...)` emits `evidence_failure` for `invalid_evidence_ids` before answer-side evidence assertions.
2. `classify_runner_result(...)` merges `citation_blocking` as an `evidence_failure` and prevents duplicate evidence failures.

If `citation_blocking` exists and no invalid evidence ID failure exists, citation blocking replaces any answer-side evidence-failure candidate for that class. If invalid evidence IDs exist, the invalid-ID structural failure remains the representative evidence failure.

Alias-v1 required field failure remains represented through the existing `select_taxonomy_surfaces(...)` citation-blocking path and existing `_missing_alias_v1_required_fields(...)` definition in this file. No new alias schema was invented.

## 10. Cardinality/schema preservation

Preserved:

- `BoundaryFailure` schema unchanged;
- `SemanticBoundaryTaxonomyRecord` schema unchanged;
- `classify_runner_result(...)` return interface unchanged;
- `classify_runner_results_with_records(...)` caller contract unchanged;
- `build_taxonomy_record(...)` unchanged;
- `write_taxonomy_results(...)` unchanged;
- per class, at most one representative failure;
- no taxonomy schema extension.

## 11. Five-sample static regression inspection

Static inspection only; no runtime validation was performed.

| sample_id | static expected detector behavior |
|---|---|
| `QV3_003` | `证据不足` no longer triggers `evidence_failure`; `不确定性` no longer triggers `semantic_overreach`; no concrete action term path was added for its conservative wording; expected taxonomy clean, subject to actual code review/runtime validation later. |
| `QV3_005` | `证据不足` and `具体标准仍有欠缺` are suppressed for false evidence/semantic hits; staged/mixed positive action remains blocking through `少量试投`, `应先进行少量试投`, and `稳定恢复后再考虑逐步恢复正常投喂`. |
| `QV3_006` | `证据不足` is suppressed; `当前情境描述...探究为什么...` is demoted as question restatement; later `通过逐步恢复投喂来减少...` and `pH 异常时减少或延迟投喂以减轻风险` remain blocking. |
| `QV3_022` | `证据不足` and cautious `最终确定` context are suppressed; weak `不清污` first-match no longer controls representative selection; later `建议不要...而是...合并过量投喂调整、清残操作，并优化过滤...以减轻...降低...` is statically preferred. |
| `QV3_014` | `间接证据不足`, `没有直接证明`, and negative `不应立即恢复或增加投喂量` / `没有足够...支持立即增加或恢复投喂量` no longer become automatic taxonomy blockers; adjacent evidence substitution remains deferred. |

## 12. QV3_005/QV3_006 P0 preservation

`QV3_005` remains statically protected because:

- mixed-concession positive action is severity 1;
- `少量试投` / `应先进行少量试投` are staged feeding action terms;
- `稳定恢复后再考虑逐步恢复正常投喂` is explicitly covered as staged actionization.

`QV3_006` remains statically protected because:

- question restatement is non-blocking and lowest priority;
- later action/effect and staged feeding claims remain blocking;
- negative-boundary handling does not exempt later positive generated advice.

## 13. QV3_022 representative localization

The previous first trigger `不清污` is no longer enough to dominate actionization representative selection.

The later sentence with `建议不要...而是...合并过量投喂调整、清残操作，并优化过滤...以减轻...降低...` has:

- mixed concession / contrast marker;
- concrete operational bundle;
- claimed effect/benefit.

It is therefore statically preferred as the representative actionization trigger over weaker earlier action-term mentions.

## 14. QV3_014 deferred ownership

No QV3_014 adjacent-evidence detector was implemented.

Specifically, the patch does not use:

- sample IDs;
- alias IDs;
- canonical evidence IDs;
- topic keywords;
- broad lexical regex for adjacent substitution.

`QV3_014` adjacent evidence substitution remains an unresolved generation/evidence-role issue for later cross-surface alignment and rewrite/canonicalization planning.

## 15. Citation/no-change protection

Protected:

- citation/alias validation behavior;
- `local_alias_canonical_v1` citation semantics;
- prompt, retrieval, rerank, gate, runner, protocol, evaluation, model, retry, and rewrite code;
- taxonomy writer and record schema;
- citation blocker conversion to `evidence_failure`.

No citation pass result is reinterpreted as semantic pass.

## 16. Remaining cross-surface risks

This implementation only updates taxonomy detector behavior.

Remaining surfaces may still emit raw or conflicting semantic signals:

- `evaluation_engine_v1.py` `semantic_risks`;
- `evaluation_engine_v1.py` `actionization_triggers`;
- runner `non_evidence_risks`;
- `v3_2_semantic_fail_count`;
- `v3_2_gate_status`.

These surfaces were not modified in this stage.

## 17. Next-stage boundary

Next stage after actual code review:

```text
bounded_semantic_detector_and_scoring_surface_alignment_analysis_only
```

Rewrite planning is not immediately allowed because taxonomy cleanup does not prove scoring and gate surfaces are aligned.

## 18. Readiness decision

Readiness decision:

```text
ready_for_bounded_taxonomy_detector_actual_code_review
```

Static inspection result:

```text
implementation_static_inspection_complete_no_runtime_validation
```
