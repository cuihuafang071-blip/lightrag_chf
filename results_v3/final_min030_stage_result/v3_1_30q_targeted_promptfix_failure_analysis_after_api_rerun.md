# v3.1 30q targeted promptfix failure analysis after API rerun

## 1. 本轮目标

本轮分析 targeted API rerun 后 `P30_NEW_04/P30_NEW_05` 的 promptfix 失效原因，检查 prompt assembly 中 targeted promptfix 与通用 6 段结构的冲突关系，并为最小 promptfix revision 提供依据。

## 2. 输入文件

- targeted API rerun raw output: `results_v3/question_evidence_constrained_results_v3_1_30q_targeted_api_rerun_after_round1_patch.md`
- targeted API rerun check report: `results_v3/final_min030_stage_result/v3_1_30q_targeted_api_rerun_check_after_round1_patch.md`
- runner: `run_evidence_constrained_path_tests_v3.py`
- patched TSV: `results_v3/final_min030_stage_result/aquaculture_questions_v3_30q_candidate_draft_runner_compatible_after_round1_patch.tsv`

## 3. 是否运行 API / dry-run / runner

本轮未运行 API，未运行 dry-run，未运行 runner，未运行 full，未运行 `py_compile`。本轮只做文本静态检查和最小 runner prompt assembly patch。

## 4. 上一轮 API rerun 结论

上一轮 targeted API rerun 已执行完成，结构/ID 层面无阻断：样本范围为 `QV3_013,P30_NEW_04,P30_NEW_05`，使用 patched TSV，`dry_run：否`，final answers 非空，final paths / allowed IDs 非空，final invalid IDs 为无，final evidence hallucination 为 no，retry 状态正常。

上一轮最终结论为：

```text
Cannot proceed, targeted promptfix ineffective
```

## 5. P30_NEW_04 failure analysis

`P30_NEW_04` 的 targeted safety boundary promptfix 已出现在 prompt 中，要求输出 5 个小节：可支持的风险提示、当前不能确认的结论、必须停止自动建议的位置、必须转人工复核的信息、禁止输出的内容。

但 prompt 末尾仍追加了通用 6 段结构：

1. 风险或问题理解
2. 可用证据链
3. 证据不足或 missing edges
4. 投喂或干预上的谨慎建议
5. 使用的证据编号
6. 证据边界与人工复核说明

API final answer 实际服从了通用 6 段结构，没有输出 targeted 5 小节。因此 `P30_NEW_04` 的 failure 主要不是 targeted promptfix 缺失，而是 targeted structure 被后置的通用 final structure 覆盖。

## 6. P30_NEW_05 failure analysis

`P30_NEW_05` 的 targeted conflict explanation promptfix 已出现在 prompt 中，要求输出 5 个小节：冲突证据描述、单一数据源不能确认的结论、需要复核的证据来源、候选解释边界、禁止转成管理动作清单。

但 prompt 末尾仍追加通用 6 段结构，API final answer 实际服从了通用结构，并在第 4 段“投喂或干预上的谨慎建议”中写出“建议采取加强过滤或进行清污的措施来预防水质持续恶化”。该管理动作建议来自检索证据中的过滤/清污方向，例如 `PV3_008` / `TV3_062` 周边路径被模型转写为现场管理建议。

因此 `P30_NEW_05` 同时存在 targeted structure 被覆盖和操作类证据边被转成管理动作建议两个问题。

## 7. Prompt conflict analysis

| sample_id | targeted_promptfix_present | generic_6_section_present_after_targeted_promptfix | final_answer_followed | root_cause |
|---|---|---|---|---|
| `P30_NEW_04` | yes | yes | generic 6-section structure | Targeted safety boundary instruction was present, but the final instruction block still required the generic 6-section answer, so the model followed the later generic structure. |
| `P30_NEW_05` | yes | yes | generic 6-section structure | Targeted conflict explanation instruction was present, but the later generic structure overrode it; operation-related retrieved evidence was also converted into a management recommendation. |

## 8. Root cause conclusion

The targeted promptfix was appended before the final answer-structure instruction. The prompt then ended with a universal 6-section structure, so the model treated that as the final formatting authority. The minimal fix should not merely append stronger targeted text; it should replace the final answer structure for targeted records so the generic 6-section structure is not present for `P30_NEW_04/P30_NEW_05`.

## 9. Current boundary

本轮不能声称 targeted promptfix 已通过，不能声称低分问题已修复或升分，不能进入 targeted manual rescore、phase summary 或 full。后续仍需 targeted static check、targeted dry-run、targeted API rerun 和 targeted rescore。
