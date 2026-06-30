# v3.1 promptfix microfix targeted 前后对比

## 1. 对比对象

对比基线为 `results_v3/question_evidence_constrained_results_v3_1_promptfix_question15.md` 及其人工复核记录。

microfix targeted rerun 结果为：

- dry-run：`results_v3/question_evidence_constrained_results_v3_1_promptfix_microfix_targeted_QV3_011_QV3_014_QV3_015_dryrun.md`
- 真实 rerun：`results_v3/question_evidence_constrained_results_v3_1_promptfix_microfix_targeted_QV3_011_QV3_014_QV3_015.md`

本轮只比较 `QV3_011`、`QV3_014`、`QV3_015`。

## 2. QV3_011 前后变化

question-15 版本：

- final used IDs 包含 `PV3_005`, `PV3_006`, `TV3_001`-`TV3_008`, `TV3_035`-`TV3_041`, `TV3_048`, `TV3_049`。
- 存在证据范围偏宽，尤其是 pH-温度-氨氮交互证据进入投喂后溶氧下降问题。
- 出现“短暂过渡性禁食”“相应降低摄食量”等偏强建议。

microfix targeted 版本：

- final used IDs 收敛为 `TV3_001`-`TV3_008`。
- 未再使用 `PV3_006`, `TV3_048`, `TV3_049` 作为实际证据。
- 未再出现“禁食”“短暂过渡性禁食”“相应降低摄食量”。
- 建议措辞转为观察水质稳定性、避免直接恢复常规投喂、现场复核后调整。

当前判断：主要问题有缓解。

## 3. QV3_014 前后变化

question-15 版本：

- final used IDs 为 `TV3_025`, `TV3_066`, `TV3_069`, `TV3_071`。
- 出现“维持低水平饲料投喂量”，表述偏执行化。

microfix targeted 版本：

- final used IDs 为 `PV3_006`, `PV3_010`, `TV3_049`, `TV3_065`, `TV3_066`, `TV3_069`, `TV3_071`。
- 未再出现“维持低水平饲料投喂量”。
- 回答强调当前结构化证据不足、直接证据与间接证据差异、人工巡检和现场检测。
- `PV3_006`、`TV3_049` 仍出现，但被说明为间接关联而不是直接证据。

当前判断：偏执行化问题有缓解；证据范围仍需人工监测。

## 4. QV3_015 前后变化

question-15 版本：

- final used IDs 包含 `TV3_019`, `TV3_020`, `TV3_021`, `TV3_022`, `TV3_025`, `TV3_042`, `TV3_043`, `TV3_045`, `TV3_047`, `TV3_048`, `TV3_049`, `TV3_065`-`TV3_072`。
- 回答出现“允许的证据编号如下”，属于 allowed IDs 列表式证据堆叠。
- `TV3_019` 在非亚硝酸盐主题中以列表形式出现，记录为 potential topic leakage。

microfix targeted 版本：

- final used IDs 收敛为 `PV3_010`, `TV3_065`, `TV3_066`, `TV3_070`, `TV3_071`, `TV3_072`。
- 未再出现“允许的证据编号如下”。
- `TV3_019` 未出现在 final used IDs 中。
- 回答围绕直接证据、间接证据、专家复核和 needs_review 边界展开。

当前判断：证据堆叠和 `TV3_019` potential topic leakage 均有缓解。

## 5. 改善点

- 三题最终均无 evidence ID 越界。
- 三题均未触发 retry，final evidence ID 合规。
- `QV3_011` 的相邻复合交互证据从 final used IDs 中退出。
- `QV3_011` 的偏强建议明显收敛。
- `QV3_014` 不再出现“维持低水平饲料投喂量”。
- `QV3_015` 不再输出 allowed IDs 全量列表。
- `QV3_015` 不再使用 `TV3_019`。

## 6. 仍存在的问题

- `QV3_014` 仍引入 `PV3_006` 和 `TV3_049`，虽然回答已说明其为间接关联，但后续应继续观察证据范围是否仍偏宽。
- `QV3_015` 存在少量自然语言噪声，需要人工阅读记录，但不构成本轮 evidence ID 或安全边界失败。
- 本轮只有 3 个 targeted 样本，不能判断 microfix 对 question-15 其他样本是否有副作用。

## 7. 是否需要 QV3_004 retry regression

当前不需要立刻 rerun `QV3_004`。

若后续重新跑 question-15 sanity，可将 `QV3_004` 作为 retry regression 观察点，检查此前初始越界后 retry 修复的行为是否仍稳定。

## 8. 是否进入 30 题

不建议直接进入 30 题。

建议先在 microfix 条件下重新跑 question-15 sanity，确认非 targeted 样本没有副作用，尤其观察 `TV3_019`、`TV3_041` 和相邻路径证据是否重新扩散。question-15 稳定后，再考虑 30 题 sanity，而不是直接 full。

本轮不能声称 microfix 完全解决问题，不能声称结果具有统计显著性，也不能外推为真实生产自动控制能力。
