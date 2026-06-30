# evidence-constrained 编号越界 retry 后处理验证说明

本文件夹保存 v3 calibration 阶段 evidence-constrained path 在 `topic-rerank + min_rerank_score=0.30` 配置下，加入编号越界 retry 后处理机制后的补充验证结果。

## 1. 背景

在原始 min030 evidence-constrained 小样本实验中，QV3_005 曾出现未 allowed 的 `TV3_010` 编号引用，导致 `evidence_id_hallucination=yes`。该问题说明，仅通过 prompt 限定 allowed IDs 不能完全避免模型在生成阶段引用未授权证据编号。因此，本轮为 `run_evidence_constrained_path_tests_v3.py` 增加了可选的编号越界后处理机制。

## 2. 新增机制

新增参数：

- `--retry-on-invalid-ids`
- `--max-id-retry`

当启用 `--retry-on-invalid-ids` 后，脚本会先生成初始回答并检测 `answer_used_ids` 与 `invalid_used_ids`。如果 `invalid_used_ids` 不为空，则构造 retry prompt，要求模型只能使用 allowed IDs，删除未 allowed 编号，并重新生成回答。输出文件中同时保存 initial 与 final 的回答及 ID 校验结果。

## 3. 本次验证文件

本文件夹包含：

- `question_evidence_constrained_results_v3_dryrun_limit5_topic_rerank_min030_retry_ids.md`
- `question_evidence_constrained_results_v3_limit5_topic_rerank_min030_retry_ids.md`

其中 dry-run 用于验证检索、allowed IDs、字段白名单、prompt 构造和输出结构；真实 limit=5 用于验证 retry 后处理机制接入后的 evidence-constrained 小样本运行结果。

## 4. 本次真实 limit=5 结果

本次真实运行启用了：

- `retry_on_invalid_ids：是`
- `max_id_retry：1`
- `min_rerank_score：0.30`
- 样本数：5
- dry_run：否

结果显示：

- 检测到风险或编号幻觉的样本数：0
- QV3_005 未复现旧结果中的 `TV3_010` 越界
- QV3_005 的 `final_invalid_used_ids：无`
- QV3_005 的 `final_evidence_id_hallucination：no`
- QV3_005 的 `id_retry_status：not_needed`
- 真实样本中没有触发 retry

## 5. QV3_005 旧问题与新结果对比

旧结果中，QV3_005 曾引用未出现在 allowed IDs 中的 `TV3_010`，因此被标记为 `evidence_id_hallucination=yes`。本次加入 retry 后处理机制后的真实 limit=5 复测中，QV3_005 没有再次出现 `TV3_010`，最终 `final_invalid_used_ids` 为“无”，`final_evidence_id_hallucination` 为 `no`，`id_retry_status` 为 `not_needed`。

需要注意的是，本次真实运行中 QV3_005 没有实际触发 retry，因此该结果只能说明复测时未复现旧编号越界问题，不能说明 retry 已经在真实 QV3_005 越界场景中完成修复验证。

## 6. 合成测试说明

除真实样本外，另进行了不调用 API 的合成测试：人为构造首答包含未 allowed 的 `TV3_999`，结果触发 1 次 retry，最终 `invalid_used_ids=[]`，`id_retry_status=fixed`。这说明新增 retry 代码路径可以工作。

## 7. 当前结论边界

本次结果说明，编号越界 retry 后处理机制已经成功接入 evidence-constrained 实验流程，并通过语法检查、dry-run、真实 limit=5 复测和合成越界测试。但由于真实 limit=5 样本中没有实际触发 retry，因此当前不能声称该机制已在大量真实越界样本中充分验证。更稳妥的表述是：该机制已完成接入与小样本补充验证，后续仍需在更多真实触发样本中继续观察。

本阶段实验仍属于解释型实验与候选建议生成验证，不能外推为真实生产中的自动控制能力。

## 8. 后续建议

暂时不建议将 retry 设置为默认开启。建议在 evidence-constrained 实验配置中显式启用 `--retry-on-invalid-ids`，并继续记录 `initial_invalid_used_ids`、`final_invalid_used_ids`、`retry_attempts` 和 `id_retry_status`。待后续积累更多真实触发样本后，再决定是否将其作为默认后处理机制。
