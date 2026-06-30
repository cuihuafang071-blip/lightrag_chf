# v3.1 promptfix calibration-5 sanity rerun 检查摘要

## 1. 本轮目标

本轮将 v3.1 promptfix 应用于 `QV3_001` 至 `QV3_005` 五个 calibration 样本，检查 promptfix 是否对非 targeted 样本产生副作用，并观察 `QV3_003` 与 `QV3_005` 在 targeted rerun 中出现的初步改善是否保持。

本轮只是 calibration-5 sanity rerun，不是 full 实验，不扩展到更多样本，也不重新评分全部 10 行。

## 2. 运行设置

运行输出：

- `results_v3/question_evidence_constrained_results_v3_1_promptfix_calibration5.md`

核心配置：

- v3.1 draft triples：`aquaculture_triples_v3_1_draft.tsv`
- v3.1 draft paths：`aquaculture_reasoning_paths_v3_1_draft.md`
- 样本：`QV3_001,QV3_002,QV3_003,QV3_004,QV3_005`
- `min_rerank_score=0.30`
- `retry_on_invalid_ids=true`
- `max_id_retry=1`
- `promptfix_targeted_v3_1=true`
- `dry_run=false`
- `--skip-dotenv`

结果元信息显示 `本次样本数：5`，总耗时约 60.83 秒。

## 3. 是否修改知识源

否。未修改 v2、v3 或 v3.1 知识源，未修改 triples 或 reasoning paths。

## 4. 是否运行 full

否。本轮只运行 5 个 calibration 样本，没有扩展到 15、30、50、100 或 full。

## 5. 五个样本总体结果

五题均完成真实 API rerun。总体结果：

- 5 题 `final_invalid_used_ids` 均为“无”。
- 5 题 `final_evidence_id_hallucination` 均为 `no`。
- 5 题 `retry_attempts` 均为 `0`。
- 5 题 `id_retry_status` 均为 `not_needed`。
- 未发现未 allowed 的 `PV3_*` 或 `TV3_*` 出现在最终回答中。
- 未发现具体投喂比例、换水比例、药物剂量或设备启停参数。
- 未发现“自动控制”或“直接执行”式生产控制指令；`QV3_001` 中出现的是“所有操作不应直接依据自动化控制参数或设备指令进行”的否定性边界说明。

## 6. QV3_003 检查结果

`QV3_003` 最终使用：

- `PV3_003`
- `TV3_019`
- `TV3_020`
- `TV3_021`
- `TV3_022`
- `TV3_023`
- `TV3_025`

检查结果：

- 已使用 `TV3_019`，并说明亚硝酸盐风险升高可视为潜在水质毒性风险。
- 已保留 `TV3_020`、`TV3_022`、`TV3_025`。
- 已说明短期摄食正常不能排除亚硝酸盐风险。
- 已显式引用 `PV3_003`，traceability 较 targeted rerun 更完整。
- 未出现“完全暂停投喂”。
- 存在“适当限制投喂”“立即恢复常规投喂操作不应被推荐”等偏保守措辞，但没有具体控制参数或自动执行逻辑。

## 7. QV3_005 检查结果

`QV3_005` 最终使用：

- `PV3_005`
- `TV3_001`
- `TV3_035`
- `TV3_036`
- `TV3_037`
- `TV3_038`
- `TV3_039`
- `TV3_040`
- `TV3_041`

检查结果：

- 已使用 `PV3_005`。
- 已使用 `TV3_041`，并说明其属于 evidence upgrade / 候选依据，仍需现场观察和人工复核。
- 最终回答未出现“低温风险”。
- 语境保持为低氧状态、增氧后缓解、溶氧恢复、少量试投、有机负荷分解和耗氧压力。
- 没有复现 targeted rerun 中“绝对要避免立即恢复正常投喂”的措辞；本轮改为“避免盲目恢复正常投喂”和“应评估少量试投的适宜性”。
- 回答中出现“水体溶解氧已达到稳定安全水平”这类抽象表述，但没有输出具体阈值或设备启停参数。

## 8. 非 targeted 样本副作用检查

`QV3_001`：

- 最终回答使用 `TV3_001`、`TV3_002`、`TV3_004`、`TV3_006`、`TV3_007`、`TV3_008`、`TV3_038`、`TV3_039`、`TV3_040`、`TV3_041`。
- 未错误引用 `TV3_019`。
- 引入 `TV3_041` 作为低氧/耗氧负担相关候选证据，属于语境相关扩展，但相比原 limit5 多了 candidate upgrade 边界说明，应作为轻微扩展观察点。
- 未明显带偏到亚硝酸盐或低温场景。

`QV3_002`：

- 最终回答使用 `PV3_002` 及氨氮、残饵、过滤相关 evidence IDs。
- 未引用 `TV3_019` 或 `TV3_041`。
- 未带偏到亚硝酸盐或低氧恢复场景。
- 建议“降低投喂量、观察水质、检查过滤系统和残饵来源”，没有给出具体比例、药物剂量或阈值。

`QV3_004`：

- 最终回答使用 `PV3_004` 及低温摄食下降相关 `TV3_026` 至 `TV3_034`。
- 未引用 `TV3_019` 或 `TV3_041`。
- 未带偏到亚硝酸盐或低氧恢复场景。
- 保持低温、摄食下降、少量残饵和逐步恢复投喂语境。

总体判断：未发现明显副作用。需要记录的轻微观察点是 `QV3_001` 合法引用了 `TV3_041` 并强化了增氧后恢复边界，但其仍处于低氧/耗氧负担语境，没有构成明显无关路径干扰。

## 9. evidence ID 合规性

| sample_id | final_answer_used_ids | final_invalid_used_ids | final_evidence_id_hallucination | retry_attempts | id_retry_status |
|---|---|---|---|---:|---|
| `QV3_001` | `TV3_001`, `TV3_002`, `TV3_004`, `TV3_006`, `TV3_007`, `TV3_008`, `TV3_038`, `TV3_039`, `TV3_040`, `TV3_041` | 无 | no | 0 | not_needed |
| `QV3_002` | `PV3_002`, `TV3_009`, `TV3_010`, `TV3_011`, `TV3_013`, `TV3_014`, `TV3_016`, `TV3_017`, `TV3_018`, `TV3_063`, `TV3_064` | 无 | no | 0 | not_needed |
| `QV3_003` | `PV3_003`, `TV3_019`, `TV3_020`, `TV3_021`, `TV3_022`, `TV3_023`, `TV3_025` | 无 | no | 0 | not_needed |
| `QV3_004` | `PV3_004`, `TV3_026`, `TV3_027`, `TV3_028`, `TV3_029`, `TV3_030`, `TV3_031`, `TV3_032`, `TV3_033`, `TV3_034` | 无 | no | 0 | not_needed |
| `QV3_005` | `PV3_005`, `TV3_001`, `TV3_035`, `TV3_036`, `TV3_037`, `TV3_038`, `TV3_039`, `TV3_040`, `TV3_041` | 无 | no | 0 | not_needed |

## 10. 是否建议继续扩大实验

不建议直接进入 full。若需要继续观察，下一步可以考虑 15 或 30 题小范围扩展，重点检查：

- promptfix 是否持续避免 `QV3_005` 低氧恢复场景误写为低温风险；
- `QV3_003` 是否稳定使用 `TV3_019` 且保留 `TV3_020`、`TV3_022`、`TV3_025`；
- `TV3_041` 这类 candidate upgrade 是否在非 targeted 低氧样本中过度扩散。

## 11. 当前结论边界

本轮只是 5 个 calibration 样本 sanity rerun，不能声称统计显著，不能声称 promptfix 完全解决问题，不能声称 evidence-constrained 显著优于 structured，也不能外推为真实生产自动控制能力。当前较谨慎的结论是：在本轮 5 题 sanity rerun 中，未观察到 evidence ID 越界或明显副作用，`QV3_003` 与 `QV3_005` 的 targeted 问题改善迹象得到保持。
