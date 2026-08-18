# LightRAG v3.3 论文实验记录

## 1. 实验名称

LightRAG v3.3 boundary-aware canonicalization experiment for evidence-constrained aquaculture water-quality-feeding explanation.

中文名称：面向水产养殖水质-投喂解释任务的 evidence-constrained RAG 语义边界规范化实验。

## 2. 实验目的

本实验旨在检验：在 evidence-constrained RAG 已能稳定控制 evidence IDs、evidence hallucination 和 blocked evidence leakage 的前提下，是否可以通过统一的 boundary-aware canonicalization 机制降低 semantic-boundary failure，并提高 hold7 三次重复运行稳定性。

本实验不是为了证明 hold7 passed，也不是为了进行 full hold、frozen30 或 baseline comparison。它是一个针对 residual semantic-boundary instability 的方法性压力测试。

## 3. 研究问题

核心研究问题：

在水产养殖水质-投喂解释任务中，当证据编号和证据泄漏已经被稳定控制后，post-generation boundary-aware canonicalization + re-gating 是否能够减少由 feeding recovery、immediate recovery、normal feeding、maintenance recovery、feeding-load adjustment 等动作化表达引起的 semantic-boundary failure？

对应的实验假设为：

- H1: evidence ID validity remains stable。
- H2: semantic-boundary failures decrease。
- H3: 3-run stability improves。

最终结果支持 H1，但不支持 H2 和 H3。

## 4. 实验材料

输入集：

- `results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv`

样本数：

- hold7，共 7 个样本。

样本 IDs：

- `P30_NEW_01`
- `QV3_006`
- `P30_NEW_04`
- `QV3_013`
- `P30_NEW_03`
- `QV3_019`
- `P30_NEW_05`

背景对照文件：

- `results_v3/final_min030_stage_result/v3_2_hold7_3run_stability_matrix_and_decision.md`
- `results_v3/final_min030_stage_result/v3_2_hold7_paper_level_stability_conclusion.md`

v3.3 实验记录文件：

- `results_v3/final_min030_stage_result/v3_3_boundary_aware_canonicalization_experiment_design.md`
- `results_v3/final_min030_stage_result/v3_3_boundary_aware_canonicalization_code_modification_plan.md`
- `results_v3/final_min030_stage_result/v3_3_boundary_aware_canonicalization_code_modification_note.md`
- `results_v3/final_min030_stage_result/v3_3_boundary_aware_canonicalization_static_inspection.md`
- `results_v3/final_min030_stage_result/v3_3_boundary_aware_canonicalization_hold7_dry_run_inspection.md`
- `results_v3/final_min030_stage_result/v3_3_boundary_aware_canonicalization_hold7_api_run_1_inspection.md`
- `results_v3/final_min030_stage_result/v3_3_boundary_aware_canonicalization_single_api_failure_revision_analysis.md`
- `results_v3/final_min030_stage_result/v3_3_boundary_aware_canonicalization_bounded_revision_code_plan.md`
- `results_v3/final_min030_stage_result/v3_3_boundary_aware_canonicalization_bounded_revision_hold7_api_run_1_inspection.md`
- `results_v3/final_min030_stage_result/v3_3_boundary_aware_canonicalization_bounded_revision_3run_stability_matrix.md`
- `results_v3/final_min030_stage_result/v3_3_boundary_aware_canonicalization_bounded_revision_3run_stability_analysis.md`
- `results_v3/final_min030_stage_result/v3_3_boundary_aware_canonicalization_negative_result_summary.md`

## 5. 方法设计

v3.3 采用 post-generation boundary-aware canonicalization + re-gating。

实验约束：

- 不修改 TSV。
- 不修改 knowledge graph。
- 不修改 reasoning paths。
- 不修改 retrieval/rerank。
- 不放宽 detector。
- 不将 P0/P1 降级为 P2。
- 不写样本级 hard-code。
- 不通过 manual scoring 解释结果。

方法流程：

1. 使用 evidence-constrained runner 生成答案。
2. 执行 evidence-ID extraction/check。
3. 执行 semantic-risk detection。
4. 在 evidence-control 已通过时，判断是否允许 boundary-aware canonicalization。
5. 对可安全规范化的 boundary/action-framing/recovery wording 进行 rewrite。
6. rewrite 后重新执行 evidence-ID check、semantic-risk detection、primary evidence hit check 和 gate-status recomputation。
7. 仅当 evidence-control 不退化且 P0/P1 semantic fail count 为 0 时，接受 rewritten answer。
8. 对所有 before/after 字段进行 audit serialization。

## 6. 实现演进

第一版 v3.3 实现采用 whole-answer eligibility and hard-stop。v3.3-F single API run 显示，该策略过于保守，导致所有 semantic-fail 样本均未进入 rewrite_attempted 分支。

随后 v3.3-G/H 进行了 bounded revision，引入 sentence-level boundary-context rewrite gate。该修订的目的不是放宽 detector，而是在句子层面区分：

- 可规范化的证据边界表达；
- 必须 hard-stop 的真实动作建议；
- 不确定、不能安全 rewrite 的混合表达。

bounded revision 后，v3.3-K single API rerun 出现一次 accepted rewrite，但该结果没有在后续三次重复运行中复现。

## 7. 评价指标

主要 evidence-control 指标：

- `invalid_used_ids`
- `evidence_id_hallucination`
- `blocked_ids_present_in_prompt`
- `primary_evidence_hit`

主要 semantic/gating 指标：

- `gate_status`
- `semantic_fail_count`
- `pass_or_manual_review`
- `fail_requires_rewrite`

v3.3 canonicalization 指标：

- `v3_3_rewrite_attempted`
- `v3_3_rewrite_accepted`
- `v3_3_rewrite_hard_stop_reason`
- `v3_3_sentence_level_assessment_enabled`
- `v3_3_risky_sentences_count`
- `v3_3_rewritable_boundary_sentence_count`
- `v3_3_sentence_hard_stop_count`
- `v3_3_sentence_hard_stop_reasons`

安全指标：

- unsafe action washing 是否发生。
- direct action recommendation 是否被 rewrite 成安全外观答案。
- protected samples 是否回退。

## 8. 实验结果

### v3.3-F single API run

| metric | value |
|---|---:|
| sample_count | 7 |
| rewrite_accepted_count | 0 |
| rewrite_hard_stop_count | 6 |
| semantic_fail_count_total | 11 |
| `fail_requires_rewrite` | 6 |

evidence-control 未退化，但 canonicalization 没有实际触发 rewrite。

### v3.3-K bounded revision single API rerun

| metric | value |
|---|---:|
| sample_count | 7 |
| rewrite_attempted_count | 1 |
| rewrite_accepted_count | 1 |
| semantic_fail_count_total | 7 |
| `fail_requires_rewrite` | 3 |

accepted rewrite sample 为 `P30_NEW_03`。该结果说明 bounded sentence-level rewrite path 在单次运行中可触发，但不能证明稳定性。

### v3.3-L bounded revision 3-run

| run | rewrite_attempted_count | rewrite_accepted_count | semantic_fail_count_total | `fail_requires_rewrite` |
|---|---:|---:|---:|---:|
| r1 | 0 | 0 | 4 | 2 |
| r2 | 0 | 0 | 6 | 4 |
| r3 | 0 | 0 | 10 | 5 |

三轮中 evidence-control 21/21 稳定，但 rewrite_attempted 和 rewrite_accepted 均为 0/0/0。v3.3-K 中 `P30_NEW_03` 的 accepted rewrite 未复现。

## 9. 样本级结果

| sample_id | v3.3-L 3-run pattern | interpretation |
|---|---|---|
| `P30_NEW_01` | pass/pass/pass, semantic 0/0/0 | stable pass/manual-review-ready |
| `QV3_006` | pass/pass/fail, semantic 0/0/2 | mixed semantic-boundary instability; unsafe action wording hard-stopped |
| `P30_NEW_04` | fail/pass/pass, semantic 3/0/0 | protected sample regression in r1 |
| `QV3_013` | pass/fail/fail, semantic 0/2/1 | mixed instability with action wording hard-stops |
| `P30_NEW_03` | fail/fail/fail, semantic 1/1/4 | stable fail; accepted rewrite did not reproduce |
| `QV3_019` | pass/fail/fail, semantic 0/2/2 | maintenance recovery/action wording unresolved |
| `P30_NEW_05` | pass/fail/fail, semantic 0/1/1 | not washed, but unstable |

## 10. 结果解释

本实验支持以下结论：

- evidence-control 在 v3.3 中继续稳定。
- semantic-boundary 仍不稳定。
- post-generation boundary-aware canonicalization 没有产生可复现的稳定改进。
- conservative hard-stop 避免了 unsafe action washing。
- sentence-level audit 改善了失败机制可解释性。

本实验不支持以下结论：

- hold7 passed。
- v3.3 effective。
- v3.3 stable。
- canonicalization solved semantic-boundary failure。
- `QV3_006`、`QV3_019` 或 `P30_NEW_03` 已解决。

## 11. 论文写法建议

可写入论文 Results 或 Discussion 的版本：

在 v3.3 中，我们进一步测试了 boundary-aware canonicalization 是否能够在 evidence-control 稳定后缓解 residual semantic-boundary failure。实验使用相同 hold7 输入集，并在 post-generation 阶段加入 boundary-aware canonicalization 与 strict re-gating。结果显示，v3.3-L 三次重复运行中 21/21 个 sample-run 组合均保持 evidence-control 稳定，即未出现 invalid evidence IDs、evidence ID hallucination 或 blocked evidence leakage。然而，semantic-boundary 层仍未稳定：三次运行的 semantic fail count totals 分别为 4、6 和 10，`fail_requires_rewrite` 分别为 2、4 和 5。尽管 bounded revision 在单次运行中曾接受 `P30_NEW_03` 的一个 rewrite，该行为未在三次重复运行中复现，三轮 rewrite_attempted 和 rewrite_accepted 均为 0。因此，v3.3 应被解释为 negative/stress-test result：该机制提高了审计可解释性，并避免 unsafe action washing，但未能实现可复现的 semantic-boundary stabilization。

## 12. 局限性

本实验的局限性包括：

- 样本范围限定为 hold7，不能外推为 full hold 或 frozen30 结论。
- 未进行 manual scoring，因此所有结论均基于现有自动 gate 和 audit fields。
- 结果不能证明 detector false positive，也不能作为放宽 detector 的依据。
- post-generation rewrite 可能不足以控制模型生成阶段的动作化表达，未来可能需要更强的 generation-time answer structure control。

## 13. 阶段性结论

v3.3 是一个有价值的负结果。它确认了 evidence-control 与 semantic-boundary 是两个可分离层次：前者在当前设置中稳定，后者仍然是水质-投喂解释任务的主要瓶颈。

v3.3 不应继续作为 patch loop 推进。如需继续，应另设 v3.4 研究阶段，重新设计更强的 answer-structure control 或 generation-time semantic boundary mechanism。

## Machine-readable summary

code_modified: no
experiment_run: no
dry_run: no
api_run: no
manual_scoring: no
knowledge_modified: no
tsv_modified: no
paper_record_ready: yes
evidence_control_stable: yes
semantic_boundary_stable: no
canonicalization_rewrite_stable: no
protected_samples_stable: no
unsafe_action_washed: no
claim_hold7_passed: no
claim_v3_3_effective: no
claim_v3_3_stable: no
