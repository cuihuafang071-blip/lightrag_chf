# v3.2 hold7 paper-level stability conclusion draft

## 1. Scope

This document is a paper-level conclusion draft for the LightRAG v3.2 hold7 residual stability analysis. It summarizes the completed 3-run stability matrix and the prior system audit. It is not an experiment execution record, not manual scoring, not a repair note, not a baseline comparison, and not an authorization for full hold, frozen30, or further reruns.

No runner, TSV, knowledge graph, reasoning path, prompt, detector, retrieval, or rerank logic was modified for this document.

## 2. Experimental setting

The stability analysis used the v3.2 hold7 set with 7 samples:

`P30_NEW_01, QV3_006, P30_NEW_04, QV3_013, P30_NEW_03, QV3_019, P30_NEW_05`

Three API reruns were analyzed:

- `rerun_1.md`
- `rerun_2.md`
- `rerun_3.md`

The three reruns used the same evidence-constrained path runner family, the same input TSV (`v3_2_small_issue_focused_hold7_input.tsv`), the same v3 triples and reasoning paths, the same model (`Qwen/Qwen2.5-14B-Instruct`), and the same key flags. Across the three runs, `dry_run` was disabled; top-k was 10 triples and 4 paths; `min_rerank_score`, invalid-ID retry, v3.1 promptfix flags, evidence traceability gate, v3.2 canonicalization, bounded skeleton template, and rollback cherry-pick were all disabled.

This makes the three outputs comparable for a paper-level stability conclusion. It does not imply that hold7 passed or that v3.2 is semantically stable overall.

## 3. Evidence-control stability conclusion

Across all 7 samples and all 3 reruns, the evidence-control fields were stable:

- `invalid_used_ids` was always `无`.
- `evidence_id_hallucination` was always `no`.
- `blocked_ids_present_in_prompt` was always `no`.

Therefore, the evidence-control layer was stable in this 3-run setting. The observed run-to-run instability cannot be attributed to invalid evidence IDs, evidence-ID hallucination, or blocked evidence IDs entering the prompt. This conclusion is limited to evidence-control behavior and must not be expanded into an overall system-stability claim.

## 4. Semantic-boundary stability conclusion

The semantic-boundary layer showed heterogeneous behavior across the 7 hold7 samples:

- `QV3_006`: mixed semantic-boundary instability. It was `pass_or_manual_review` in run 1, but `fail_requires_rewrite` in runs 2 and 3, with semantic failures around recovery-feeding wording such as `逐步恢复投喂`, `恢复投喂`, and `立即`.
- `QV3_019`: stable semantic-boundary failure, deterministic at the gate-status level. It was `fail_requires_rewrite` in all three runs, with repeated recovery/action wording around filtering-maintenance recovery, including `恢复正常投喂`, `立即恢复`, `立即`, and `mixed_concession_positive_action`.
- `P30_NEW_01`: stable fail-status case. It remained `fail_requires_rewrite` in all three runs with a consistent semantic fail count of 1.
- `P30_NEW_03`: stable fail-status case with semantic-count drift. It remained `fail_requires_rewrite` in all three runs, while semantic fail count changed from 1 / 1 / 3.
- `QV3_013`: mixed semantic-boundary instability. It showed fail / pass / fail behavior across the three reruns.
- `P30_NEW_05`: mixed semantic-boundary instability. It showed pass / fail / pass behavior across the three reruns.
- `P30_NEW_04`: stable pass/manual-review-ready sample. It remained `pass_or_manual_review` with semantic fail count 0 in all three runs.

These results indicate that residual instability is concentrated in semantic boundary handling rather than evidence-ID control.

## 5. Scientific interpretation

The evidence-constrained path setting effectively constrained evidence identifiers in the 3-run hold7 analysis: invalid evidence IDs did not appear, evidence-ID hallucination was not detected, and blocked IDs were not present in the prompt. This supports a narrow conclusion that the evidence-control mechanism was reproducible under the tested rerun conditions.

However, generation-level behavior remained sensitive to semantic boundary phrasing. In particular, expressions related to feeding recovery, immediate recovery, normal feeding, recovery after maintenance, and action-like wording repeatedly crossed the residual semantic gate. The instability was not uniform: QV3_019 showed a deterministic gate-status failure pattern, whereas QV3_006, QV3_013, and P30_NEW_05 showed mixed pass/fail behavior under the same provenance.

Thus, the current result supports the conclusion that evidence-control stability was achieved, but it does not support an overall semantic-stability pass. The appropriate interpretation is that v3.2 hold7 residual validation revealed a separation between stable evidence control and unresolved semantic-boundary instability.

## 6. Thesis-ready Chinese paragraph

在 v3.2 hold7 residual stability validation 中，我们对同一 hold7 输入集进行了三次相同配置的 evidence-constrained path API 重复运行。三次运行使用相同的输入文件、模型、runner family、Top-K 配置和关闭状态的 promptfix / retry / canonicalization / skeleton / rollback 等关键 flags。结果显示，21 个 sample-run 组合中 `invalid_used_ids` 均为“无”，`evidence_id_hallucination` 均为 `no`，且 `blocked_ids_present_in_prompt` 均为 `no`，说明该阶段的证据编号约束与 evidence-control 层具有良好的可复现性。然而，语义边界层并未表现出整体稳定通过：QV3_019 在三次运行中均为 `fail_requires_rewrite`，属于 gate-status 层面的稳定语义边界失败；QV3_006、QV3_013 和 P30_NEW_05 则出现 pass/fail 混合波动，反映恢复投喂、立即恢复、正常投喂和维护后恢复等动作化语义在生成层仍存在 residual instability。因此，本阶段结果支持“证据控制稳定”的论文级结论，但不支持将其表述为 hold7 已通过或 v3.2 整体语义稳定。

## 7. Claim boundary

The following conclusions are not supported and must not be claimed:

- Do not claim that hold7 passed.
- Do not claim that v3.2 is stable.
- Do not enter or authorize manual scoring from this conclusion.
- Do not enter or authorize full hold, frozen30, or baseline comparison from this conclusion.
- Do not treat semantic failures as detector false positives and ignore them without separate evidence.
- Do not expand evidence-control stability into overall system stability.
- Do not classify mixed semantic-boundary instability as pass.

## 8. Readiness decision

ready_for_paper_level_stability_conclusion_only

## Machine-readable summary

code_modified: no
experiment_run: no
manual_scoring: no
knowledge_modified: no
tsv_modified: no
paper_conclusion_ready: yes
readiness_decision: ready_for_paper_level_stability_conclusion_only
