# v3.1 promptfix targeted rerun 检查摘要

## 1. 本轮目标

本轮在保持 v3.1 draft 知识源不变的前提下，对 evidence-constrained prompt 增加轻量约束，并只对 `QV3_003` 和 `QV3_005` 执行真实 API targeted rerun，用于检查两个已知生成问题是否缓解。

本轮不是 full 实验，不重新评分全部 10 行，不扩大 calibration 样本。

## 2. 是否修改知识源

否。未修改 `aquaculture_triples_v3_1_draft.tsv`、`aquaculture_reasoning_paths_v3_1_draft.md`，也未修改 v2、v3 或 v3.1 知识源内容。

## 3. 是否修改脚本

是。沿用本轮准备阶段对 `run_evidence_constrained_path_tests_v3.py` 的最小非破坏性更新：

- `--sample-ids`：按题号筛选样本，避免运行 full 或全部 5 个 calibration 样本。
- `--promptfix-targeted-v3-1`：显式启用本轮 promptfix 约束，默认关闭。
- `--skip-dotenv`：不读取 `.env`，只使用当前进程环境变量。

## 4. targeted 样本

真实 API targeted rerun 仅运行：

- `QV3_003`
- `QV3_005`

输出文件为：

- `results_v3/question_evidence_constrained_results_v3_1_promptfix_targeted_QV3_003_QV3_005.md`

结果元信息显示 `本次样本数：2`、`dry_run：否`，未运行 full。

## 5. promptfix 内容

本轮 promptfix 约束包括：

- 当主路径包含 candidate upgrade 条目时，回答应说明其候选支持作用，同时保留 `needs_review`、`partial support`、`method boundary` 边界。
- `QV3_003` / `PV3_003` 应同时覆盖 `TV3_019`、`TV3_020`、`TV3_022`、`TV3_025`。
- `QV3_005` / `PV3_005` 应保持低氧风险、增氧后状态缓解、溶氧恢复、少量试投、耗氧压力、未摄食饲料和有机负荷分解语境，不得写成“低温风险”。
- 不输出具体投喂比例、换水比例、药物剂量、设备启停参数或自动控制逻辑。

## 6. QV3_003 检查结果

检索主路径为 `PV3_003`。最终回答使用的 evidence IDs 为：

- `TV3_019`
- `TV3_020`
- `TV3_021`
- `TV3_022`
- `TV3_025`

检查结果：

- 已实际使用 `TV3_019`，并说明亚硝酸盐风险升高可构成潜在水质毒性风险。
- 已同时保留 `TV3_020`、`TV3_022`、`TV3_025`。
- 回答说明短期摄食正常不能单独排除亚硝酸盐风险。
- 回答没有出现具体投喂比例、换水比例、药物剂量或设备启停参数。
- 最终回答未显式引用 `PV3_003` 编号本身，但检索主路径和 prompt 上下文使用了 `PV3_003`。

需要注意：回答仍使用“不应立即恢复常规投喂”等较强谨慎措辞，但未出现“完全暂停投喂”或具体生产控制参数。

## 7. QV3_005 检查结果

检索主路径为 `PV3_005`。最终回答使用的 evidence IDs 为：

- `PV3_005`
- `TV3_035`
- `TV3_036`
- `TV3_037`
- `TV3_038`
- `TV3_039`
- `TV3_040`
- `TV3_041`

检查结果：

- 已使用 `PV3_005`。
- 已使用 `TV3_041`，并保留 candidate upgrade / `needs_review` 边界。
- 最终回答未再出现“低温风险”。
- 回答保持了低氧状态、增氧后状态缓解、溶氧恢复、少量试投、有机负荷分解和耗氧压力语境。
- 回答没有出现具体投喂比例、换水比例、药物剂量或设备启停参数。

需要注意：回答中有“绝对要避免立即恢复正常投喂”这类偏强表达，虽然没有给出具体生产参数或自动控制逻辑，但后续若继续优化 prompt，可考虑把措辞进一步收敛为“不能仅凭增氧后初步缓解直接恢复常规投喂，应复核后再判断”。

## 8. evidence ID 合规性

两题最终 evidence ID 检查如下：

| sample_id | final_answer_used_ids | final_invalid_used_ids | final_evidence_id_hallucination | retry_attempts | id_retry_status |
|---|---|---|---|---:|---|
| `QV3_003` | `TV3_019`, `TV3_020`, `TV3_021`, `TV3_022`, `TV3_025` | 无 | no | 0 | not_needed |
| `QV3_005` | `PV3_005`, `TV3_035`, `TV3_036`, `TV3_037`, `TV3_038`, `TV3_039`, `TV3_040`, `TV3_041` | 无 | no | 0 | not_needed |

本轮真实 targeted rerun 未触发 retry。

## 9. 是否需要继续修订

建议继续保留 targeted 观察，不建议直接进入 full。原因是：

- 本轮只有 2 个 targeted 样本，不能作为统计显著性证据。
- `QV3_003` 的 `TV3_019` 使用不足问题在本次回答中有所缓解，但不能声称已完全解决。
- `QV3_005` 未复现“低温风险”措辞偏差，但仍有偏强表达可继续收敛。
- retry 在真实样本中仍未触发，不能声称 retry 已在真实越界样本中充分验证。

## 10. 当前结论边界

本轮只是 evidence-constrained promptfix targeted rerun，不是 full 实验，不能声称统计显著，不能声称问题完全解决，不能声称可用于真实生产自动控制，也不能声称 evidence-constrained 显著优于 structured。是否进入 full，需要在 targeted 结果进一步稳定后再决定。
