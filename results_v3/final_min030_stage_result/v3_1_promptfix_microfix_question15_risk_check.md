# v3.1 promptfix microfix question-15 风险检查

## 1. 检查对象

检查对象为：

- `results_v3/question_evidence_constrained_results_v3_1_promptfix_microfix_question15.md`

样本范围为 `QV3_001` 至 `QV3_015`。本轮使用 v3.1 draft 知识源、`min_rerank_score=0.30`、`retry_on_invalid_ids=true`、`max_id_retry=1`、`--promptfix-targeted-v3-1`、`--promptfix-micro-v3-1` 和 `--skip-dotenv`。

## 2. evidence ID 越界风险

发现 evidence ID 越界：

- `QV3_007`：`final_invalid_used_ids=TV3_040`，`final_evidence_id_hallucination=yes`，`retry_attempts=1`，`id_retry_status=still_invalid`。

风险说明：

- `TV3_040` 在 `QV3_007` final answer 中出现在“TV3_018 至 TV3_040 范围”这样的范围表达中。虽然语义上试图说明未纳入推论，但 ID 检测会将其计为实际使用 ID。
- retry 修复没有删除该范围表达，因此本轮 retry 机制未能修复该样本。

## 3. topic leakage 风险

发现 topic leakage 风险：

- `QV3_015`：问题是证据层级/证据追溯，但 final answer 引入 `PV3_003`、`TV3_019`、`TV3_020`、`TV3_022`、`TV3_025` 作为 missing edges 示例，导致 `TV3_019` 在非亚硝酸盐主题中再次成为 final used ID。

未发现的风险：

- `TV3_041` 在 `QV3_001`、`QV3_005`、`QV3_010` 中仍处于低氧、增氧恢复或耗氧压力语境，暂未判为明显 topic leakage。

## 4. evidence scope too broad 风险

需要人工复核的 evidence scope 风险：

- `QV3_014`：使用 `TV3_049` 说明无明确直接证据时的处理方式。该证据与复合水质胁迫和投喂边界相关，但对低溶氧限制投喂证据边界题而言仍偏相邻。
- `QV3_011`：未使用 `PV3_006`、`TV3_048`、`TV3_049`，但使用 `TV3_046`、`TV3_047` 作为高温/溶氧背景证据，需观察相邻背景证据是否逐步扩大。
- `QV3_008`、`QV3_013`：使用 `PV3_006`、`TV3_048`、`TV3_049` 等复合交互证据。当前与多因素或复合风险语境有关，不直接判为错误，但仍建议后续监测。

## 5. evidence list over-inclusion 风险

`QV3_015` 未再出现“允许的证据编号如下”，也未出现 allowed IDs 全量列表式证据堆叠。

但 `QV3_015` 仍在 missing edges 中列出多组示例证据，导致 `PV3_003` 和 `TV3_019` 等非主问题证据进入 final used IDs。该问题更接近 topic leakage / evidence scope too broad，而不是 allowed IDs 全量列表式堆叠。

## 6. 过强建议或执行化表述风险

未发现具体投喂比例、换水比例、药物剂量、设备启停参数或自动控制逻辑。

未复现的问题：

- `QV3_011`：未再出现“禁食”“短暂过渡性禁食”“相应降低摄食量”。
- `QV3_014`：未再出现“维持低水平饲料投喂量”。

需要注意的表达：

- 部分样本仍使用“适度减少投喂量”“动态调整投喂”等措辞，但没有具体比例或自动执行逻辑。建议后续继续要求“人工复核后评估是否调整投喂强度”。

## 7. 非 targeted 样本副作用风险

明确副作用：

- `QV3_007`：evidence ID 合规退化，retry 未修复。

潜在副作用：

- `QV3_003`：`TV3_025` 未进入 final used IDs，证据边界覆盖弱于此前结果。
- `QV3_008`、`QV3_013`：复合交互证据继续进入回答，需观察是否过度扩散。

未发现明显副作用：

- `QV3_001`、`QV3_002`、`QV3_004`、`QV3_005`、`QV3_006`、`QV3_009`、`QV3_010`、`QV3_012` 整体仍围绕主问题作答，未见明显过度拒答或完全泛化。

## 8. 需要人工复核的样本

优先复核：

- `QV3_007`：retry 后仍 evidence ID 越界。
- `QV3_015`：`TV3_019` topic leakage 复现。
- `QV3_014`：`TV3_049` 相邻证据仍偏宽。

次级观察：

- `QV3_003`：`TV3_025` 边界证据未覆盖。
- `QV3_011`：`TV3_046`、`TV3_047` 背景证据是否造成证据范围扩大。

## 9. 后续建议

不建议进入 30 题或 full。

建议下一轮先做 issue-focused targeted microfix：

- `QV3_007`：修复“范围表达中的 evidence ID 被检测为使用证据”问题，并检查 retry prompt 是否需要禁止用 invalid ID 描述“未纳入范围”。
- `QV3_015`：进一步限制证据层级题中的示例证据，只使用主路径和直接相关方法边界，不引入亚硝酸盐专题路径作为示例。
- `QV3_014`：继续收敛相邻证据，只保留证据边界和 no-retrieval 方法学证据，减少 `TV3_049` 这类复合水质胁迫边进入回答。

本轮只是 microfix 后的 15 题 sanity rerun，不能声称统计显著，不能声称 microfix 完全解决问题，不能声称 evidence-constrained 显著优于 structured，也不能外推为真实生产自动控制能力。
