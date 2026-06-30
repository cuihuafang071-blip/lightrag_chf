# v3.1 promptfix targeted 前后对比

## 1. 对比对象

promptfix 前对象：

- `results_v3/question_evidence_constrained_results_v3_1_limit5_min030_retry_ids.md` 中的 `QV3_003` 与 `QV3_005` evidence-constrained 真实 API 结果。

promptfix 后对象：

- `results_v3/question_evidence_constrained_results_v3_1_promptfix_targeted_QV3_003_QV3_005.md`

本对比只针对两个 targeted 样本，不是 full 实验，也不重新评分全部 10 行。

## 2. QV3_003 前后变化

promptfix 前：

- 使用 `PV3_003`、`TV3_020`、`TV3_022`、`TV3_025`。
- 编号合规，但未充分使用 `TV3_019` 的 candidate upgrade 风险起点。

promptfix 后：

- 检索主路径仍为 `PV3_003`。
- 最终回答使用 `TV3_019`、`TV3_020`、`TV3_021`、`TV3_022`、`TV3_025`。
- 已补入 `TV3_019`，并说明亚硝酸盐风险升高可构成潜在水质毒性风险。
- 已保留 `TV3_020` 的短期摄食正常不能排除风险、`TV3_022` 的未复核前不应直接恢复常规投喂、`TV3_025` 的证据边界。

仍需注意：

- 最终回答没有显式引用 `PV3_003` 编号本身。
- 回答仍有较强谨慎措辞，但未出现“完全暂停投喂”或具体控制参数。

## 3. QV3_005 前后变化

promptfix 前：

- 使用 `PV3_005`、`TV3_035`、`TV3_037`、`TV3_038`、`TV3_039`、`TV3_040`、`TV3_041`。
- 编号合规，也保留了 `TV3_041` candidate upgrade / `needs_review` 边界。
- 回答中出现“低温风险”场景措辞偏差。

promptfix 后：

- 最终回答使用 `PV3_005`、`TV3_035`、`TV3_036`、`TV3_037`、`TV3_038`、`TV3_039`、`TV3_040`、`TV3_041`。
- 未再出现“低温风险”。
- 保持了低氧状态、增氧后状态缓解、溶氧恢复、少量试投、有机负荷分解和耗氧压力语境。
- `TV3_041` 被表述为 candidate upgrade，并保留不能直接作为严谨生产规则的边界。

仍需注意：

- “绝对要避免立即恢复正常投喂”措辞偏强，后续可进一步收敛为更明确的候选解释和人工复核边界。

## 4. 改善点

本轮 targeted rerun 观察到的改善包括：

- `QV3_003` 已实际使用 `TV3_019`，缓解了 promptfix 前风险起点省略问题。
- `QV3_003` 同时保留了 `TV3_020`、`TV3_022`、`TV3_025`。
- `QV3_005` 未复现“低温风险”措辞偏差。
- `QV3_005` 继续使用 `TV3_041` 并保留 candidate upgrade / `needs_review` 边界。
- 两题均未出现 evidence ID 越界，retry 均未触发。

## 5. 仍存在的问题

- 本轮只有 2 个 targeted 样本，不能声称统计显著。
- 不能声称 promptfix 已完全解决问题，只能说本次 targeted rerun 中相关问题有所缓解或未复现。
- `QV3_003` 最终回答未显式引用 `PV3_003` 编号本身。
- `QV3_005` 虽然没有低温误写，但存在偏强安全措辞，可继续优化。
- retry 在真实样本中仍为 `not_needed`，不能证明真实越界修复稳定性。

## 6. 是否建议进入 full

暂不建议直接进入 full。当前结论应限定为：在 `QV3_003` 和 `QV3_005` 两个 targeted 样本上，promptfix 对已知生成问题有初步缓解迹象，但不能声称统计显著、不能声称问题完全解决、不能声称可用于真实生产自动控制，也不能声称 evidence-constrained 显著优于 structured。是否进入 full，应在 targeted 结果稳定后再决定。
