# v3.1 promptfix microfix 方案

## 1. 修订目的

本方案针对 question-15 sanity rerun 中发现的局部问题，提出 prompt 层面的最小微调约束，目标是减少：

- allowed IDs 列表式证据堆叠；
- 相邻路径证据范围过宽；
- `TV3_019` 等 candidate upgrade 在非主题问题中的潜在扩散；
- “禁食”“维持低水平投喂量”等偏执行化或偏强建议。

本方案只提出 prompt 文本，不运行 API。

## 2. 不修改内容

本轮不修改以下内容：

- v2、v3 或 v3.1 知识源；
- `aquaculture_triples_v3_1_draft.tsv`；
- `aquaculture_reasoning_paths_v3_1_draft.md`；
- 已有 targeted、calibration-5 或 question-15 结果文件；
- 全量实验设置或评分体系。

## 3. 需要解决的问题

`QV3_011`：回答围绕投喂后溶氧下降展开，但引入 `PV3_006`、`TV3_048`、`TV3_049` 等相邻复合交互证据，存在 evidence scope too broad；同时出现“短暂过渡性禁食”“相应降低摄食量”等 over-strong suggestion。

`QV3_014`：证据边界题中出现“维持低水平饲料投喂量”，属于 execution-like wording，虽无具体参数，但容易被读作生产执行建议。

`QV3_015`：证据层级题中出现“允许的证据编号如下”并列出大量 allowed IDs，属于 evidence list over-inclusion；其中 `TV3_019` 属于 potential topic leakage，需要通过 prompt 约束避免把 allowed IDs 当成实际使用证据。

`QV3_004`：初始 evidence ID 越界已由 retry 修复，可作为 retry 修复案例记录；当前不作为 microfix 主目标。

## 4. prompt 微调约束文本

建议在现有 `v3.1 promptfix targeted 约束` 后追加以下最小约束文本：

```text
v3.1 promptfix microfix 约束：
1. 证据编号使用约束：不得把 allowed IDs 全量列为“使用证据”。只能列出回答中实际用于推理、解释或边界说明的证据编号。若某证据只是 allowed，但未实际参与推理，不应放入“使用的证据编号”。
2. 主路径优先约束：若问题主题已有直接主路径支持，应优先围绕主路径作答。相邻路径只能用于补充边界或背景，不得主导回答。若使用相邻路径，必须说明其是补充证据而不是主证据。
3. 建议措辞收敛约束：避免使用“禁食”“维持低水平投喂量”“立即降低”“直接执行”等强执行表述。应改为“暂缓恢复常规投喂”“保持保守解释”“结合现场检测和人工复核评估是否调整投喂强度”。
4. 证据层级问题专用约束：对于证据层级、证据边界或方法解释类问题，应重点区分直接证据、间接证据、candidate upgrade、needs_review、method boundary，不应堆砌大量 allowed IDs。
```

可选补充说明：

```text
5. candidate upgrade 使用范围约束：candidate upgrade 只应在与问题主题直接相关时作为候选支持使用。若 candidate upgrade 来自相邻主题，只能用于说明边界或背景，并需明确其不是本题主证据。
```

## 5. 后续 targeted rerun 建议

若用户确认实施 microfix，建议下一轮只运行 targeted rerun：

- `QV3_011`
- `QV3_014`
- `QV3_015`

可选加入 `QV3_004` 作为 retry regression 观察样本，但不建议把它列为主要问题样本。

运行后只检查：

- evidence ID 是否仍合规；
- `QV3_011` 是否收敛证据范围和建议措辞；
- `QV3_014` 是否避免偏执行化表述；
- `QV3_015` 是否不再输出 allowed IDs 列表式证据堆叠；
- `TV3_019` 是否仍在非亚硝酸盐主题中以实际证据形式出现。

## 6. 是否进入 30 题

当前不建议直接进入 30 题。

建议先完成 microfix targeted rerun，并确认 `QV3_011`、`QV3_014`、`QV3_015` 的问题没有复现或明显缓解，再考虑是否进入 30 题 sanity。

当前也不建议进入 full。

## 7. 结论边界

本方案只是 prompt 层面的最小微调建议，不修改知识源，不改变 triples 或 reasoning paths。

本方案不能证明 promptfix 已完全解决问题，不能证明结果具有统计显著性，也不能证明 evidence-constrained 显著优于 structured。

所有建议仍属于实验回答约束，不能外推为真实生产自动控制能力。
