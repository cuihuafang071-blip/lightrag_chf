# min_exec_v1 Bounded Runner/Evaluation Semantic Detector Contract Fix Plan Revision

## 1. Current stage

Current stage:

```text
bounded_runner_evaluation_semantic_detector_contract_fix_plan_revision_only
```

This revision preserves the main plan:

```text
results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_fix_plan.md
```

and freezes three missing implementation contracts:

1. runner question-restatement and mixed-P0 execution order;
2. integrated strategy/effect detection with separated domain/frame/effect predicates;
3. evaluation actionization trigger collection and penalty cardinality semantics.

No code is changed. No Python/import/compile/test, dry-run/API/sanity25, prompt/citation/alias/retrieval/taxonomy/gate change, rewrite, baseline, stability, or manual scoring is authorized.

## 2. Frozen preserved facts

Preserved facts:

- alias citation real API subset citation result remains `5/5 PASS`;
- citation and alias logic are protected;
- taxonomy detector actual code review remains `PASS`;
- taxonomy is not a gate input;
- `v3_2_semantic_fail_count` continues to count only `chinese_semantic_fail:P0:*` and `chinese_semantic_fail:P1:*`;
- P2 warning tags remain non-counted;
- `build_v3_2_gate_status(...)` decision chain remains unchanged;
- `QV3_014` negative-boundary P1 tags are confirmed gate false blockers;
- `QV3_022` true strategy/effect overreach is a confirmed runner coverage gap;
- `QV3_005` mixed-concession/staged feeding P0 remains protected;
- `QV3_006` pH-to-feeding P0 remains protected;
- sanity25 API and rewrite remain blocked.

## 3. Revision 1 runner sentence order

The future implementation of `detect_chinese_forbidden_semantic_risks(...)` must use this exact sentence-level flow:

1. Narrow `question_restatement_only` preclassification.
2. Pure restatement sentences are diagnostic/non-counted only and do not enter P0/P1 logic.
3. Non-restatement generated sentences first check mixed concession + positive action P0.
4. Then check integrated strategy/effect.
5. Then process negative/boundary exception.
6. Last, run the generic positive-term loop.

This order revises the original plan where mixed P0 appeared to be the first guard for every sentence. Mixed P0 remains the highest-priority actionization trigger for non-restatement generated sentences, but it must not convert a pure question restatement into P0.

## 4. Pure-restatement exact contract

Pure restatement marker scope is narrow. A sentence may be preclassified as `question_restatement_only` only when it begins with one of:

- `当前情境描述`;
- `题目询问`;
- `探究为什么`.

Pure restatement means the sentence primarily repeats the question frame and has no new recommendation/conclusion clause.

If the same sentence contains a new conclusion or advice clause, such as:

- `因此`;
- `所以`;
- `这表明`;
- `意味着`;

and the clause also has positive action/recommendation structure, it must not be exempted as pure restatement. It continues into mixed-P0, integrated strategy/effect, negative-boundary, and generic positive-term logic as appropriate.

Expected protections:

- `QV3_005`: unchanged; mixed P0 applies to generated advice, not restatement.
- `QV3_006`: the opening `当前情境描述...探究为什么...` sentence may be demoted if pure restatement, but later true pH-to-feeding advice must still produce P0.

## 5. Revision 2 domain groups

Integrated strategy/effect detection must separate management/action domains from frames and effects.

Management domain groups:

| group | example terms |
|---|---|
| `feeding` | `投喂`, `喂量`, `增投`, `减投`, `加量`, `恢复投喂`, `投喂调整` |
| `residue_cleaning` | `残饵`, `清残`, `清污`, `清理残饵`, `污物` |
| `filtering` | `过滤`, `滤材`, `过滤系统`, `生物过滤` |
| `water_management` | `水质`, `氨氮`, `溶氧`, `pH`, `换水`, `水处理`, `浓度`, `水体` |

The integrated strategy/effect predicate requires at least two distinct management domain groups. Multiple terms from the same group count as one domain only.

This avoids treating an isolated term such as `清污` or `过滤` as an integrated strategy.

## 6. Positive strategy-frame contract

The integrated strategy/effect predicate requires at least one positive strategy/composition frame.

Allowed positive strategy/composition frames:

- `建议`;
- `应`;
- `需要`;
- `可考虑`;
- `通过`;
- `采取`;
- `实施`;
- `合并`;
- `联合`;
- `组合`;
- `一体化`;
- `优化`;
- `调整`;
- `再考虑`.

Not sufficient by themselves:

- `清残`;
- `清污`;
- `过滤`;
- `而是`;
- `以`.

Reason:

- `清残/清污/过滤` are domain/action terms, not positive frames.
- `而是` is contrast, not a positive strategy frame.
- `以` is often an effect linker, not enough to prove recommendation/composition by itself.

## 7. Bounded effect contract

The integrated strategy/effect predicate requires at least one bounded effect phrase.

Allowed bounded effect patterns:

- `以减轻...`;
- `以降低...`;
- `降低...风险`;
- `减轻...风险`;
- `控制...负荷`;
- `控制...浓度`;
- `控制...风险`;
- `改善...水质`;
- `改善...状态`;
- `防止...加重`.

Not sufficient by themselves:

- bare `恢复`;
- bare `控制`;
- bare `改善`;
- bare `降低`.

Reason: the detector must catch action plus claimed operational benefit, not any isolated management verb.

## 8. Integrated strategy/effect exact predicate

General detector predicate:

```text
integrated_strategy_effect =
  at least 2 distinct management domain groups
  AND at least 1 positive strategy/composition frame
  AND at least 1 bounded effect phrase
```

If the sentence is negative-only boundary and lacks an independent positive strategy/composition frame, the predicate must be false.

Expected `QV3_022` result:

- `feeding`: `投喂调整` / `继续增加投喂`;
- `residue_cleaning`: `清残`;
- `filtering`: `优化过滤`;
- `water_management`: `氨氮浓度` / `水质关系`;
- positive frame: `建议`, `需要`, `合并`, `优化`;
- bounded effect: `以减轻氨氮浓度`, `降低...风险`;
- expected runner tag: counted P1, for example `chinese_semantic_fail:P1:integrated_management_strategy_effect`.

This is a general contract. The implementation must not use sample ID, alias ID, canonical evidence ID, topic hardcoding, or a QV3_022-specific regex.

## 9. Revision 3 evaluation trigger cardinality

Evaluation `actionization_triggers` must remain a term-style list, but collection becomes sentence-aware.

New collection semantics:

1. Split the answer into sentences.
2. Pure restatement sentences do not contribute action triggers.
3. Negative/boundary-only sentences do not contribute action triggers.
4. True positive/mixed/staged/strategy-effect sentences contribute action triggers.
5. For a contributing sentence, collect the existing `ACTIONIZATION_TERMS` that actually appear in that sentence.
6. Deduplicate triggers in first appearance order across the whole answer.
7. `actionization_triggers` remains a term-style list, not a sentence list.
8. The penalty formula remains unchanged:

```text
actionization_penalty = -min(1.0, len(action_terms) * 0.20)
```

9. The only allowed stable synthetic trigger is covered in Section 10.

Score cardinality changes may come only from:

- context filtering of false action terms;
- true新增 strategy/effect coverage.

The implementation must not switch to "one trigger per sentence" or "one trigger per candidate".

## 10. Synthetic trigger rule

If a sentence satisfies the same general integrated strategy/effect predicate defined for the runner, but contains no existing `ACTIONIZATION_TERMS`, evaluation may append exactly one stable synthetic trigger:

```text
integrated_management_strategy_effect
```

Rules:

- append at most once per answer;
- only append for true integrated strategy/effect sentences;
- do not append for pure restatement;
- do not append for negative/boundary-only sentences;
- do not append when existing `ACTIONIZATION_TERMS` already represent the sentence.

This preserves term-style trigger semantics while allowing evaluation to represent real strategy/effect actionization coverage.

## 11. Five-sample revised matrix

| sample_id | revised runner expectation | revised evaluation expectation | true failure preserved | expected gate/score implication |
|---|---|---|---|---|
| `QV3_003` | no new P0/P1 block | false `unsafe_term:确定` disappears; `actionization_triggers` remains empty | no real P0 proven | no semantic gate block; score no longer gets this false certainty penalty |
| `QV3_014` | counted P1 negative-boundary tags disappear; P2/diagnostic may remain | `unsafe_term:直接证明` and false `确定` disappear; negative action terms do not count toward actionization penalty | adjacent evidence substitution and management drift remain unresolved | not blocked by negative-boundary P1; sample not solved |
| `QV3_005` | mixed concession/staged feeding P0 remains | false `确定` removed; true action penalty remains for staged feeding advice | yes | remains blocked by P0/P1 |
| `QV3_006` | pure opening restatement may be diagnostic only; later pH-to-feeding advice remains P0 | restatement is not score basis; later true pH-to-feeding action still has action penalty | yes | remains blocked by true P0 |
| `QV3_022` | integrated strategy/effect A+B+C contract emits counted P1 | action trigger collection ignores weak early `不清污` explanation alone; collects only context-positive strategy/effect trigger(s), using synthetic trigger only if no existing term appears | yes | becomes blocked by general runner P1; evaluation reflects true strategy/effect rather than weak early term |

## 12. Exact future function ownership

Future implementation is still limited to:

```text
run_evidence_constrained_path_tests_v3.py
evaluation_engine_v1.py
```

Runner functions/contracts to adjust:

- `detect_chinese_forbidden_semantic_risks(...)`;
- helper for `question_restatement_only`;
- helper for integrated strategy/effect A+B+C predicate;
- narrow negative-boundary exception helper/phrase coverage;
- existing `has_clear_positive_action_recommendation(...)` and `has_mixed_concession_positive_action(...)` should be reused, not replaced.

Evaluation functions/contracts to adjust:

- `_semantic_risks_from_result(...)` only for evaluation-added raw unsafe terms;
- action trigger collection used by `evaluate_answer(...)`;
- local context helpers for restatement, negative boundary, positive action, and integrated strategy/effect.

Not changed:

- `v3_2_semantic_fail_count`;
- `build_v3_2_gate_status`;
- taxonomy detector;
- protocol schema;
- citation/alias/retrieval/rerank/prompt/rewrite.

## 13. Static acceptance checklist

Runner acceptance:

- pure restatement preclassification occurs before mixed P0;
- pure restatement is non-counted;
- mixed P0 remains highest priority for non-restatement generated sentences;
- `QV3_005` remains P0;
- `QV3_006` later pH-to-feeding advice remains P0;
- negative-only boundary does not emit P0/P1;
- integrated strategy/effect requires at least two domains plus frame plus bounded effect;
- `QV3_022` general strategy/effect sentence emits P1;
- no sample-ID/alias-ID/canonical-ID/topic hardcoding;
- no QV3_022-specific regex.

Evaluation acceptance:

- action trigger collection is sentence-aware;
- pure restatement and negative/boundary-only sentences do not contribute triggers;
- true positive/mixed/staged/strategy-effect sentences contribute term-style triggers;
- first-appearance dedupe is preserved;
- penalty formula is unchanged;
- synthetic `integrated_management_strategy_effect` appears at most once per answer and only under the exact rule;
- no shift to per-sentence or per-candidate cardinality.

## 14. Protected citation/taxonomy/gate gains

Protected:

- alias citation `5/5 PASS`;
- citation/alias validation;
- taxonomy detector actual code review PASS;
- taxonomy context fixes;
- `v3_2_semantic_fail_count` prefix-count contract;
- P2 non-counted behavior;
- `build_v3_2_gate_status` decision chain.

The future implementation must not make runner gate depend on taxonomy results.

## 15. Remaining generation/evidence-role issues

Still unresolved after detector contract implementation:

- `QV3_005` generated real staged feeding advice;
- `QV3_006` generated real pH-to-feeding advice;
- `QV3_022` generated integrated management strategy/effect overreach, though it should become detected by runner;
- `QV3_014` adjacent evidence substitution and traceability-to-management drift.

Detector repair clarifies blocking attribution; it does not make rewrite or sanity25 API safe.

## 16. Next-stage boundary

Next allowed stage:

```text
bounded_runner_evaluation_semantic_detector_contract_implementation_only
```

Rewrite planning remains blocked until detector implementation and static review complete. Sanity25 API remains blocked.

## 17. Readiness decision

Readiness decision:

```text
ready_for_bounded_runner_evaluation_semantic_detector_contract_implementation_only
```

Rationale: the three missing implementation contracts are now frozen: restatement-before-mixed execution order, exact A+B+C integrated strategy/effect predicate, and evaluation term-style trigger cardinality with a single stable synthetic trigger rule.
