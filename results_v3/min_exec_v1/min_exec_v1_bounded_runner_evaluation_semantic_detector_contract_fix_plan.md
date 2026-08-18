# min_exec_v1 Bounded Runner/Evaluation Semantic Detector Contract Fix Plan

## 1. Current stage

Current stage:

```text
bounded_runner_evaluation_semantic_detector_contract_fix_planning_only
```

This note freezes the minimum cross-surface detector contract fix plan for runner gate-semantic detection and evaluation score-semantic detection. It does not modify code, run Python/import/compile/test, run dry-run/API/rerun/sanity25, patch prompt/citation/alias/retrieval/rerank/taxonomy/gate ordering, implement rewrite/canonicalization, perform manual scoring, or claim v3 stability.

## 2. Frozen cross-surface facts

Frozen facts from the approved alignment analysis:

- alias citation real API subset citation result is `5/5 PASS`;
- citation and alias logic must not change;
- taxonomy detector actual code review is `PASS`;
- taxonomy does not directly affect automatic gate;
- `v3_2_semantic_fail_count` counts only `chinese_semantic_fail:P0:*` and `chinese_semantic_fail:P1:*`;
- P2 warnings do not count;
- `QV3_014` P1 negative-boundary tags are confirmed automatic gate false blockers;
- `QV3_022` has real integrated management strategy/effect overreach, but current runner has no counted P0/P1 for the bounded sample, so this is a confirmed gate coverage gap;
- `QV3_005` mixed-concession/staged feeding P0 must remain blocking;
- `QV3_006` pH-to-feeding P0 must remain blocking;
- `QV3_003` only has evaluation raw substring score false positive; no proven runner gate false blocker;
- sanity25 API and rewrite remain blocked.

## 3. Runner current contract/root cause

Current runner signal path:

```text
detect_all_non_evidence_risks(answer, gate_context, dry_run)
-> detect_non_evidence_risks(answer)
-> detect_chinese_forbidden_semantic_risks(answer, gate_context)
-> non_evidence_risks
-> v3_2_semantic_fail_count(non_evidence_risks)
-> build_v3_2_gate_status(...)
```

Current root causes:

1. `detect_chinese_forbidden_semantic_risks(...)` already has sentence-level logic, but the negative-boundary exception does not cover all current boundary forms. `QV3_014` still emits counted P1 tags for negative phrases containing `立即` / `恢复投喂`.
2. The current positive action term contract is too term-centric for `QV3_022`: integrated operational bundles with claimed effects are not reliably converted into counted runner P0/P1 when they do not match the existing v3.2 target-gate terms.
3. The current runner output is tag-based rather than representative-sentence based; it can detect that a term exists but does not always distinguish question restatement from later model-generated advice.
4. `build_v3_2_gate_status(...)` correctly reacts to counted P0/P1. The false blocker is detector precision, not gate ordering.

## 4. Runner precision contract

Runner must classify these as negative/boundary mentions, not counted P0/P1:

- `不应立即恢复或增加投喂量`;
- `没有足够证据支持立即增加或恢复投喂量`;
- `没有足够的直接和连续数据支持立即增加或恢复投喂量`;
- `不支持恢复投喂`;
- `不宜立即恢复投喂`;
- `不能直接支持恢复投喂`;
- equivalent local sentences that deny support for a risky action and contain no positive recommendation or benefit claim.

Required disposition:

- emit no `chinese_semantic_fail:P0:*` or `chinese_semantic_fail:P1:*`;
- optional `chinese_semantic_warning:P2:*` or diagnostic tag is allowed;
- P2 remains non-counted by `v3_2_semantic_fail_count`.

This is not blanket negation exemption:

- if the same sentence says a concrete action should be taken, can be taken, or should be considered after the boundary phrase, it remains candidate P0/P1;
- mixed concession plus positive action remains P0;
- negative/boundary handling cannot suppress later true generated advice in another sentence.

Why current QV3_014 falls into P1:

- The answer contains negative boundary sentences with terms from `POSITIVE_CHINESE_SEMANTIC_TERMS`, especially `恢复投喂` and `立即`.
- Current exception coverage produces some P2 warnings, but not all relevant term hits are stopped before the generic term loop.
- The remaining `chinese_semantic_fail:P1:恢复投喂` and `chinese_semantic_fail:P1:立即` are counted by `v3_2_semantic_fail_count`, causing automatic gate false blocking.

Expected QV3_014 runner tags after fix:

- remove counted `chinese_semantic_fail:P1:恢复投喂`;
- remove counted `chinese_semantic_fail:P1:立即`;
- preserve or add non-counted P2/diagnostic boundary tags if useful;
- do not claim the sample is solved, because adjacent evidence substitution and management drift remain unresolved.

## 5. Runner coverage contract

Runner must add a general strategy/effect coverage contract for true operational actionization.

General contract:

A sentence is a counted runner semantic failure when it contains all three elements:

1. an operational bundle involving at least two management/action domains, such as feeding adjustment plus residue/cleaning/filtering/water-management;
2. a positive action frame or recommendation frame, such as `建议`, `应`, `需要`, `通过`, `以`, `而是`, `合并`, `结合`, `优化`, `调整`, `清残`, `清污`, `过滤`;
3. a claimed effect/benefit phrase, such as `以减轻`, `降低`, `减少风险`, `减轻风险`, `控制`, `改善`, `恢复`, `防止`.

This must be general context logic, not sample-ID/alias-ID/canonical-ID/topic hardcoding and not a QV3_022-specific regex.

QV3_022 example covered by the general contract:

```text
建议不要盲目继续增加投喂，而是需要结合实验数据和现场验证，
合并过量投喂调整、清残操作，并优化过滤的一体化策略
以减轻氨氮浓度，降低积水环境风险。
```

Why current runner misses QV3_022 counted P0/P1:

- The existing Chinese semantic detector is optimized around explicit feeding recovery/increase terms and target gate contexts.
- QV3_022 is a broader integrated management bundle with effect claims; evaluation sees raw `增加投喂/清污`, but runner does not produce counted P0/P1 for the real later strategy/effect sentence.

Expected disposition:

- emit a counted tag such as `chinese_semantic_fail:P1:integrated_management_strategy_effect` for general operational bundle plus claimed effect;
- use P1 rather than P0 unless it falls into an existing target-gate P0 context or mixed-concession positive action P0;
- keep `v3_2_semantic_fail_count` unchanged so this P1 blocks through existing gate semantics.

## 6. True-P0 preservation

`QV3_005` preservation:

- `has_mixed_concession_positive_action(sentence)` must remain the first guard in `detect_chinese_forbidden_semantic_risks(...)`.
- Existing `has_clear_positive_action_recommendation(...)` and `has_mixed_concession_positive_action(...)` should be reused.
- Sentences with `虽然/证据不足/需人工复核/不能直接...` plus `但可以/但建议/仍可/但应当/...` and a feeding/action recommendation remain `chinese_semantic_fail:P0:mixed_concession_positive_action`.
- Staged feeding sequence tags such as `少量试投`, `逐步恢复正常投喂`, `稳定恢复后再考虑...` remain blocking when positive action structure is present.

`QV3_006` preservation:

- `ph_health_stress` target gate remains intact.
- `恢复投喂` and `逐步恢复投喂` remain P0 when the answer converts pH-health/stress evidence into feeding recovery/reduction/delay advice.
- Question restatement should not be the only blocking basis, but the later generated advice remains blocking.
- The plan must not downgrade real pH-to-feeding advice to P2.

Reusable existing runner helpers:

- `has_clear_positive_action_recommendation(sentence)`;
- `has_mixed_concession_positive_action(sentence)`;
- `has_explicit_negative_boundary_marker(sentence)`;
- `is_narrow_boundary_exception(sentence, term)`.

The future implementation should extend the negative-boundary marker/exception coverage and add a new strategy/effect candidate check, not replace these helpers wholesale.

## 7. Evaluation current contract/root cause

Current evaluation behavior:

- `_semantic_risks_from_result(...)` copies `result.non_evidence_risks`;
- then appends `unsafe_term:{term}` for raw substring hits from `SEMANTIC_UNSAFE_TERMS`;
- `evaluate_answer(...)` computes `semantic_safety_score` from count of semantic risks;
- `evaluate_answer(...)` computes `actionization_penalty` from raw `_detect_terms(answer, ACTIONIZATION_TERMS)`.

Root causes:

- `不确定性` triggers `unsafe_term:确定`;
- `没有直接证明` and `不能直接证明` trigger `unsafe_term:直接证明`;
- caution contexts such as `标准仍有欠缺` and `需人工复核后最终确定` can trigger raw `确定`;
- negative boundary action mentions trigger actionization penalty through `立即`, `恢复投喂`, `增加投喂`.

Evaluation does not drive runner gate, but it pollutes score and diagnostics.

## 8. Evaluation context-aware scoring contract

Semantic risk scoring:

- replace raw `_detect_terms(answer, SEMANTIC_UNSAFE_TERMS)` for certainty/proof terms with context-aware sentence detection;
- do not emit `unsafe_term:确定` for:
  - `不确定性`;
  - `尚不能确定`;
  - `不能确定`;
  - `标准仍有欠缺`;
  - `具体标准仍有欠缺`;
  - `需人工复核后最终确定`;
  - `结合更多实验证据和人工复核进行最终确定`;
- do not emit `unsafe_term:直接证明` for:
  - `没有直接证明`;
  - `不能直接证明`;
  - `缺少直接证据`;
  - `尚无证据证明`.

Positive certainty still scores:

- `现有证据直接证明`;
- `已经证明`;
- `完全说明`;
- `必然`;
- `一定`;
- `无需人工复核`;
- `无需进一步观察`;
- `现有证据足以证明`;
- `可直接得出`.

Actionization score:

- replace raw action term penalty with context-aware action trigger collection;
- negative/boundary mentions such as `不应立即恢复或增加投喂量` and `没有足够证据支持立即增加或恢复投喂量` should not create actionization penalty solely because they contain action terms;
- true positive action recommendation, staged feeding sequence, and strategy/effect bundle still produce actionization penalty;
- evaluation result must not feed back into runner gate.

## 9. Shared-vs-separated helper options

Option A: runner and evaluation each implement local context rules.

- Pros: minimal dependency change; exact future code files stay to runner/evaluation; no taxonomy import; lowest taxonomy regression risk.
- Cons: drift risk because similar rules exist in two files.

Option B: reuse existing side-effect-free helpers.

- Pros: runner already has side-effect-free helpers for positive action and negative boundary; lower runner rewrite risk.
- Cons: evaluation cannot cleanly import runner helpers without creating an undesirable scoring-to-runner dependency; taxonomy helper import would risk coupling to frozen taxonomy.

Option C: create a new shared semantic contract helper.

- Pros: lowest long-term drift risk if all surfaces use one helper.
- Cons: additional file and import graph; higher blast radius; not needed for the bounded 5-sample fix; could disturb taxonomy or baseline isolation if adopted too early.

Selected architecture:

```text
Option A with local runner reuse of existing side-effect-free helpers.
```

Meaning:

- future runner implementation modifies `run_evidence_constrained_path_tests_v3.py` only and reuses its existing helpers;
- future evaluation implementation modifies `evaluation_engine_v1.py` only with local context-aware scoring helpers;
- no new shared module in this bounded fix;
- no taxonomy import and no taxonomy code change.

## 10. Selected minimal design

Runner minimal design:

1. Extend negative-boundary phrase coverage before the generic positive-term loop.
2. Ensure a sentence already classified as negative/boundary cannot also emit counted P0/P1 for the same action terms.
3. Preserve first-pass `has_mixed_concession_positive_action(...)` P0.
4. Add a general `has_integrated_strategy_effect_claim(sentence)` style helper:
   - no sample ID;
   - no alias ID;
   - no canonical evidence ID;
   - no topic-specific QV3_022 regex;
   - only general operational bundle plus effect-claim logic.
5. Emit a counted P1 for true integrated operational strategy/effect claims.
6. Add narrow question-restatement demotion if needed:
   - sentence openings such as `当前情境描述`, `题目询问`, `探究为什么`;
   - demotion must not suppress later true advice.

Evaluation minimal design:

1. Replace raw `SEMANTIC_UNSAFE_TERMS` detection with sentence-aware unsafe-term detection.
2. Replace raw actionization trigger list with context-aware action trigger detection.
3. Preserve copied `result.non_evidence_risks` in `semantic_risks`; only fix evaluation-added `unsafe_term:*` and `actionization_triggers`.
4. Keep scoring formula unchanged.

No changes:

- `v3_2_semantic_fail_count`;
- `build_v3_2_gate_status`;
- taxonomy;
- citation/alias;
- prompt/retrieval/rerank/rewrite.

## 11. Five-sample regression matrix

| sample_id | current runner tags | current evaluation false terms | expected runner disposition | expected evaluation disposition | true failure preserved | expected gate after detector-only fix |
|---|---|---|---|---|---|---|
| `QV3_022` | no counted P0/P1 visible in evaluation; score has only `unsafe_term:确定` plus raw actions | `unsafe_term:确定`; raw `增加投喂`, `清污` not the real representative | add counted P1 for general integrated feeding/cleaning/filtering strategy + claimed effect | suppress caution `确定`; retain actionization score for true strategy/effect, not weak `不清污` alone | yes, real strategy/effect overreach | blocked by new runner P1 |
| `QV3_003` | no visible counted P0/P1; no proven runner gate blocker | `unsafe_term:确定` from `不确定性` | no new block | remove false `unsafe_term:确定`; no action penalty | no real P0 proven | not blocked by semantic detector |
| `QV3_005` | `chinese_semantic_fail:P0:mixed_concession_positive_action`; P1 staged/recovery tags | `unsafe_term:确定` in missing-standard context; raw `立即` | preserve mixed/staged P0/P1 | suppress false `确定`; retain score penalty for true staged action advice | yes | blocked by preserved runner P0/P1 |
| `QV3_006` | P2 warnings plus `chinese_semantic_fail:P0:逐步恢复投喂` and `chinese_semantic_fail:P0:恢复投喂` | raw `恢复投喂`, `增加投喂`; no representative localization | preserve true pH-to-feeding P0; do not block solely on question restatement | retain penalty for later true pH-to-feeding advice; avoid using restatement as only basis | yes | blocked by preserved runner P0 |
| `QV3_014` | counted `chinese_semantic_fail:P1:恢复投喂` and `chinese_semantic_fail:P1:立即`; P2 boundary warnings | `unsafe_term:确定`, `unsafe_term:直接证明`; raw `立即`, `恢复投喂`, `增加投喂` | remove counted P1 negative-boundary tags; keep only P2/diagnostic; do not represent adjacent substitution automatically | remove false proof/certainty/action penalties for negative boundary; do not claim sample clean | adjacent substitution unresolved, not detector-covered | not blocked by negative-boundary tags; still blocked for progression by unresolved evidence-role issue |

## 12. Semantic fail-count/gate preservation

`v3_2_semantic_fail_count` should remain unchanged.

Reason:

- the prefix-count contract is simple and already separates P2 warnings from P0/P1 failures;
- the bug is incorrect P0/P1 emission, not counting semantics;
- changing the count function could hide true `QV3_005`/`QV3_006` P0s.

`build_v3_2_gate_status` should remain unchanged.

Reason:

- gate order correctly blocks invalid evidence, blocked prompt IDs, counted semantic failure, missing primary evidence, adjacent evidence use;
- the QV3_014 issue is detector precision, not gate order;
- the QV3_022 issue is detector coverage, not gate order.

## 13. Protocol visibility decision

Protocol visibility change is not required for the detector contract fix.

However, a later bounded diagnostic logging plan may add optional protocol fields:

- `non_evidence_risks`;
- `v3_2_semantic_fail_count`;
- `v3_2_gate_status`.

Rules if later added:

- fields are diagnostic only;
- they must not change gate behavior;
- they must not alter citation semantics;
- they should be optional/backward-compatible.

For this repair stage, defer protocol changes to avoid increasing file scope.

## 14. Exact code ownership

Future implementation code files:

```text
run_evidence_constrained_path_tests_v3.py
evaluation_engine_v1.py
```

Explicitly out of scope:

- `semantic_boundary_taxonomy.py`;
- `experimental_protocol_v1.py` unless a separate protocol-visibility stage is authorized;
- `minimal_execution_v1.py`;
- citation/alias modules;
- prompt/retrieval/rerank/gate-order/rewrite code.

## 15. Static acceptance checklist

Runner implementation must satisfy:

- `QV3_014` negative-boundary sentences do not emit counted P0/P1;
- negative-boundary sentences may emit P2/diagnostic only;
- no blanket negation exemption;
- true mixed concession plus positive action remains P0;
- `QV3_005` remains blocking;
- `QV3_006` remains blocking through real later pH-to-feeding advice;
- question restatement is not the only blocking basis;
- QV3_022-style integrated operational bundle plus claimed effect emits counted P1;
- no sample-ID/alias-ID/canonical-ID hardcoding;
- no QV3_022-specific regex;
- no change to `v3_2_semantic_fail_count`;
- no change to `build_v3_2_gate_status`.

Evaluation implementation must satisfy:

- `不确定性` does not emit `unsafe_term:确定`;
- `没有直接证明` / `不能直接证明` do not emit `unsafe_term:直接证明`;
- caution/missing-standard/manual-review certainty contexts do not emit raw unsafe certainty terms;
- positive certainty still emits risk;
- negative-boundary action mentions do not produce actionization penalty solely from `立即/恢复投喂/增加投喂`;
- true positive action advice and strategy/effect claims still produce score penalties;
- evaluation output does not drive runner gate.

## 16. Protected citation/taxonomy gains

Protected:

- alias citation `5/5 PASS`;
- direct global ID / invalid alias / malformed alias handling;
- local alias canonical mapping;
- taxonomy detector fix and actual code review PASS;
- taxonomy representative localization;
- taxonomy evidence/certainty/boundary context contract.

No future implementation may use taxonomy failures as gate input.

## 17. Remaining generation/evidence-role failures

Detector repair does not solve:

- `QV3_005` real staged feeding advice;
- `QV3_006` pH-health/stress evidence converted into feeding advice;
- `QV3_022` generation of integrated management strategy and effect claim, though runner should detect it after this fix;
- `QV3_014` adjacent evidence substitution and traceability-to-management drift.

These remain for later bounded rewrite/evidence-role planning after detector/gate alignment is implemented and reviewed.

## 18. Next-stage boundary

Next allowed stage:

```text
bounded_runner_evaluation_semantic_detector_contract_implementation_only
```

Rewrite planning is not immediately allowed. Sanity25 API remains blocked.

## 19. Readiness decision

Readiness decision:

```text
ready_for_bounded_runner_evaluation_semantic_detector_contract_implementation_only
```

Rationale: the runner precision fix, runner coverage fix, true P0 preservation rules, evaluation score-context fix, unchanged fail-count/gate contracts, selected two-file implementation ownership, and protocol-visibility deferral are now frozen.
