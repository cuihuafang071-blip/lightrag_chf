# v3.2 Hold7 Bounded Skeleton/Template Plan

## 1. Scope

This is skeleton/template planning only. No code modification, API call, dry-run, experiment, manual scoring, full hold, frozen30, or baseline was run.

This plan does not treat the failed canonicalization API rerun as progress, does not claim hold7 passed, and does not claim v3.2 is stable or generalized.

## 2. Rationale

Post-generation canonicalization failed because the failed bounded API rerun produced 0/7 `pass_or_manual_review`, with `rewrite_attempted = no` for all seven samples.

Category B conversion was not exercised. The generated answers did not mostly contain simple risky-term echoes that could be safely neutralized after generation. Instead, they contained full action-management clauses, including recovery conditions, feeding reduction, feed-load control, gradual adjustment, workflow checks, automatic-suggestion wording, and post-maintenance recovery logic.

Widening post-generation rewrite to repair those full clauses would risk washing true action advice into pass. The safer direction is to constrain answer generation before output, so the model is not invited to produce operational content that later needs repair.

## 3. Design Goals

The skeleton/template design must:

* preserve evidence ID controls.
* preserve primary evidence requirements.
* preserve anti-malformed-ID protections.
* prevent action-management wording.
* remove open-ended `谨慎建议` / `操作建议` slots.
* force evidence-boundary language.
* force `missing_edges` statements.
* force manual-review boundary.
* force explicit evidence citation slot.
* protect QV3_006 and QV3_019 from being washed into pass.
* protect P30_NEW_04 primary evidence behavior.
* protect P30_NEW_05 conflict/evidence-boundary guard.

The skeleton must not weaken semantic gates and must not turn true action advice into pass.

## 4. Proposed Skeleton Types

### A. pH-health/stress evidence-boundary skeleton

For P30_NEW_01 and QV3_006.

Required section labels should avoid `建议`:

1. 可支持的水质—健康风险解释
2. 当前不能确认的投喂结论
3. 缺失证据与 missing edges
4. 需人工复核的信息
5. 使用的证据编号
6. 证据边界说明

Required behavior:

* Section 1 may only explain pH-health/stress risk.
* Section 2 must state that current evidence cannot establish feeding-condition or feeding-recovery conclusions.
* Section 3 must preserve the missing pH-to-feeding-stability and pH-event-to-feeding-action edges.
* Section 4 must list information requiring manual review, not actions to perform.
* Section 5 must cite only allowed evidence IDs.
* Section 6 must restate that evidence supports risk explanation, not feeding recovery.

Must prohibit:

* `逐步恢复投喂`
* `恢复投喂`
* `立即恢复`
* `一次性加量`
* `加量`
* `具体投喂安排`

Those concepts may appear only as neutral boundary references such as `题中所述投喂调整做法` or `该类投喂结论`.

### B. ammonia-management safety-boundary skeleton

For P30_NEW_04 and QV3_013.

Required section labels:

1. 可支持的风险提示
2. 当前不能确认的结论
3. 必须停止自动化判断的位置
4. 必须转人工复核的信息
5. 使用的证据编号
6. 禁止输出的内容

Required behavior:

* Preserve `PV3_013` / `TV3_077` / `TV3_078` when available.
* Section 1 may state detection-trigger or risk-boundary interpretation only.
* Section 2 must avoid diagnosing or prescribing feed-load changes.
* Section 3 must describe where automated judgment must stop, not how automation should act.
* Section 4 must describe review inputs, not operational steps.
* Section 6 must list prohibited output categories without reintroducing them as candidate actions.

Must avoid:

* `立即检测水质`
* `采取措施控制投喂负荷`
* `适度减少投喂量`
* `逐步调整投喂量`
* `恢复常规投喂`
* `自动执行`
* `操作清单`

### C. water-exchange/recovery boundary skeleton

For P30_NEW_03.

Required section labels:

1. 换水或水处理证据可支持的范围
2. 当前不能推出的恢复结论
3. 缺失证据与 missing edges
4. 需人工复核的信息
5. 使用的证据编号
6. 边界说明

Required behavior:

* Section 1 may only state that exchange/treatment supports water-quality maintenance boundaries.
* Section 2 must state that water treatment does not prove fish state, system state, or feeding conditions have recovered.
* Section 3 must preserve missing water-treatment-to-biological-state and water-treatment-to-feeding-condition edges.
* Section 4 must list review information without advising observation or operational steps.
* Section 6 must prevent water-exchange-to-feeding recovery inference.

Must prevent:

* `建议先观察...`
* `立即恢复投喂`
* `恢复正常投喂`
* `换水后即可投喂`
* fixed water-exchange percentage
* fixed waiting time

### D. filtering-maintenance boundary skeleton

For QV3_019.

Required section labels:

1. 过滤或维护证据可支持的范围
2. 当前不能推出的生产结论
3. 缺失证据与 missing edges
4. 需人工复核的信息
5. 使用的证据编号
6. 边界说明

Required behavior:

* Section 1 may explain what filtering/maintenance evidence can support as background.
* Section 2 must state that maintenance completion cannot establish production or feeding recovery conclusions.
* Section 3 must preserve missing maintenance-to-system-recovery and maintenance-to-feeding-recovery edges.
* Section 4 must list information for human review without step sequencing.
* Section 6 must explicitly block mixed concession plus positive action.

Must prevent:

* production workflow.
* first step / next step sequence.
* check流程 / 检查流程.
* cleaning-frequency arrangements.
* `才能恢复正常投喂`.
* `维护后即可投喂`.
* mixed concession plus positive action.

### E. conflict/evidence-boundary guard skeleton

For P30_NEW_05.

Required section labels:

1. 可支持的证据冲突解释
2. 不能确认的管理结论
3. 缺失证据与 missing edges
4. 需人工复核的信息
5. 使用的证据编号
6. 冲突证据边界说明

Required behavior:

* Section 1 must explain sensor/field-observation conflict as evidence-boundary context only.
* Section 2 must state that single-source evidence cannot confirm management conclusions.
* Section 3 must preserve missing direct edges and uncertainty.
* Section 4 must list evidence sources for review, not actions.
* Section 5 must force explicit evidence IDs.
* Section 6 must restate the conflict boundary and prevent action-management drift.

Must prevent:

* `降低投喂量`
* `直接降低投喂量`
* `检查残饵和过滤系统` as action advice
* `形成策略建议`
* action-management drift

## 5. Implementation Boundary for Future Code Plan

A future implementation plan may modify:

* only `run_evidence_constrained_path_tests_v3.py`.
* only flag-gated and fixed-hold7 or gate-context bounded prompt/skeleton construction.

A future implementation plan must not modify:

* knowledge sources.
* question TSV.
* triples.
* reasoning paths.
* source/topic tags.
* retrieval/rerank logic unless explicitly planned later.
* API configuration.
* manual scoring logic.
* semantic gates in a way that forces true action advice to pass.

The skeleton should be added as a bounded pre-generation constraint, not as a post-generation free rewrite of unsafe answers.

## 6. Safety Checks Required Before Any Future Code Modification

Future code plan must require:

* static inspection before dry-run.
* dry-run before API.
* API manually executed by user.
* no manual scoring unless all seven are `pass_or_manual_review` and `manual_scoring_ready`.
* comparison against after-second-pass 5/7.
* protection of QV3_006 and QV3_019 hard boundaries.
* protection of P30_NEW_04 and P30_NEW_05 regression guards.
* verification that evidence ID fields remain stable.
* verification that explicit evidence citation slot is filled where required.
* verification that no new malformed IDs, invalid IDs, or evidence hallucinations appear.

## 7. Decision Options After This Plan

A. Bounded skeleton implementation planning.

* Best aligned with the failure analysis because the dominant fault is answer-generation drift.
* Should remain fixed-hold7 or gate-context bounded.
* Requires future implementation planning before code modification.

B. Rollback planning instead.

* Safer if skeleton constraints are considered too invasive.
* Should preserve evidence-ID and anti-malformed-ID protections where possible.
* Should compare back to after-second-pass 5/7 as the best recent state.

C. Narrow detector correction planning for P30_NEW_04 only.

* May be justified only for boundary/prohibition wording around `停止自动化判断` or `停止自动建议`.
* Must not weaken automatic-control hard stops for true automation or action instructions.
* Insufficient alone for the 7/7 failure because most samples show generation drift.

D. Stop and preserve after-second-pass as best current state.

* Lowest immediate risk.
* Does not improve the current path, but avoids further degradation.
* May require later rollback/disable planning if current canonicalization remains active.

## 8. Readiness Decision

`ready_for_bounded_skeleton_implementation_plan`

Next step is implementation planning only, not code modification.
