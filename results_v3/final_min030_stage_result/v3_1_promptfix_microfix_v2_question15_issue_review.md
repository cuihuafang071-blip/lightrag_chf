# v3.1 promptfix microfix-v2 question-15 问题复核记录

## 1. 复核目的

本轮只对 `QV3_011`、`QV3_012`、`QV3_014` 做人工阅读式复核，判断 microfix-v2 question-15 sanity rerun 中残留的文本质量、method boundary 使用和场景词问题是否需要进入 microfix-v3。

本轮不运行 API，不进入 30 题，不运行 full，不运行 state cases。

## 2. 复核范围

参考文件：

- `results_v3/question_evidence_constrained_results_v3_1_promptfix_microfix_v2_question15.md`
- `results_v3/final_min030_stage_result/v3_1_promptfix_microfix_v2_question15_rerun_summary.md`
- `results_v3/final_min030_stage_result/v3_1_promptfix_microfix_v2_question15_comparison.md`
- `results_v3/final_min030_stage_result/v3_1_promptfix_microfix_v2_question15_risk_check.md`
- `run_evidence_constrained_path_tests_v3.py`

复核样本：

- `QV3_011`
- `QV3_012`
- `QV3_014`

不重新评分全部 15 题。

## 3. QV3_011 method boundary 类比问题

### 复核结果

`QV3_011` final used IDs 包含 `TV3_025`：

- final used IDs：`TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_025`
- `final_invalid_used_ids=无`
- `final_evidence_id_hallucination=no`

`TV3_025` 原本属于亚硝酸盐直接证据不足时的 method boundary。该题主题是投喂后短时间溶氧下降、低氧风险、耗氧压力和人工复核。回答主体仍以低氧主路径为主，核心证据链使用 `TV3_001/TV3_003/TV3_006/TV3_007`，没有把 `TV3_025` 作为低氧机制主证据。

但 `TV3_025` 在 evidence ID 抽取中进入 final used IDs，说明模型在证据边界说明中显式引用了这个跨主题 method boundary。该用法不是 evidence ID 越界，也不是严重 topic leakage，但属于 method boundary over-generalization 的轻度风险。

### 问题判断

- method boundary over-generalization：轻度存在。
- topic-specific boundary evidence misuse：轻度存在，但未主导回答。
- evidence scope too broad：轻度存在。
- acceptable but needs monitoring：是。

### 是否削弱主线

未明显削弱低氧、投喂后耗氧、有机负荷和人工复核主线。回答仍保持低氧风险和投喂后耗氧压力语境。

### 是否需要 microfix-v3

单独看 `QV3_011`，不构成必须追加 prompt 的强证据；但可作为 microfix-v3 targeted rerun 的回归样本，检查跨主题 method boundary 约束是否不破坏低氧主线。

## 4. QV3_012 内部校验语言问题

### 复核结果

`QV3_012` final answer 中出现：

- “编造证据编号：TV3_050”

同时：

- final used IDs：`PV3_006, TV3_042, TV3_043, TV3_044, TV3_045, TV3_047, TV3_048, TV3_049, TV3_050, TV3_058, TV3_067`
- `final_invalid_used_ids=无`
- `final_evidence_id_hallucination=no`
- `retry_attempts=0`

`TV3_050` 本身在 allowed 范围内，因此该问题不是 evidence ID 越界，也不是编号 hallucination。问题在于 final answer 暴露了内部校验/诊断语言，把面向实验流程的“编造证据编号”概念写给了最终用户。

### 问题判断

- internal validation language leakage：明显存在。
- evidence scope too broad：轻度存在，回答引入 `PV3_006/TV3_049/TV3_050/TV3_058/TV3_067`，总体仍与 pH、温度、氨氮复合胁迫相关，但证据链偏宽。
- topic-specific boundary evidence misuse：不明显。
- acceptable but needs monitoring：否，属于需要修复的明显文本质量问题。

### 是否暴露内部机制

是。回答虽未输出 `.env`、API 信息或敏感变量，但暴露了“编造证据编号”这种内部验证语言。类似表达还应包括 `invalid ID`、`allowed IDs`、`编号幻觉`、`retry`、`校验失败` 等，均不应进入 final answer。

### 建议改写方向

应改为：

- “当前结构化证据不足以支持更强结论。”
- “该复合关系仍需文献或专家复核。”
- “不能把候选边界写成已验证结论。”

不应输出内部编号校验过程或错误类型标签。

### 是否需要 microfix-v3

需要。`QV3_012` 是 microfix-v3 的主要触发样本。

## 5. QV3_014 场景词噪声与 method boundary 用法

### 复核结果

`QV3_014` final used IDs：

- `TV3_025, TV3_071, TV3_072`
- `final_invalid_used_ids=无`
- `final_evidence_id_hallucination=no`

原先 `PV3_006/TV3_049` 证据范围偏宽问题未复现，回答没有再把复合胁迫路径作为主证据。回答保持证据边界题定位，重点说明低溶氧限制投喂缺少直接结构化证据，以及间接证据不能等同于直接证据。

残留问题包括：

- `TV3_025` 被用于通用 method boundary 类比，虽然回答明确说明它来自亚硝酸盐风险，不能直接应用到低氧限制投喂的具体建议中。
- 出现“脂溶氧限制投喂证据”疑似错字或场景词噪声。
- 回答引入低氧和亚硝酸盐两个主题词，虽与证据边界说明有关，但对证据边界题来说仍有不必要场景词扩散。

### 问题判断

- method boundary over-generalization：中等风险。
- topic-specific boundary evidence misuse：轻度到中等风险，因文本已声明不能作为直接场景证据，风险有所缓解。
- scene-word noise：明显存在。
- evidence scope too broad：较前一轮已缓解。
- acceptable but needs monitoring：部分可接受，但需要继续观察。

### 是否出现执行化建议

未观察到具体投喂比例、换水比例、药物剂量、设备启停参数或自动控制逻辑。回答仍保留人工巡检、现场检测和证据边界说明。

### 是否需要 microfix-v3

建议纳入 microfix-v3 targeted rerun。重点不是 ID 合规，而是检查 topic-specific method boundary 限制和证据边界题场景词收敛是否能减少噪声。

## 6. 问题归类汇总

| sample_id | 主要问题 | 严重程度 | 归类 |
|---|---|---|---|
| QV3_011 | `TV3_025` 进入低氧题 final used IDs | 轻度 | method boundary over-generalization；acceptable but needs monitoring |
| QV3_012 | 输出“编造证据编号：TV3_050” | 明显 | internal validation language leakage |
| QV3_012 | 复合胁迫证据链较宽 | 轻度 | evidence scope too broad |
| QV3_014 | `TV3_025` 作为跨主题 method boundary 类比 | 中等 | method boundary over-generalization；topic-specific boundary evidence misuse |
| QV3_014 | “脂溶氧”疑似错字 | 明显但局部 | scene-word noise |

## 7. 是否需要 microfix-v3

建议准备 microfix-v3 候选方案，但不要立即扩大到 30 题。

理由：

- `QV3_012` 的 internal validation language leakage 是明确问题，需要 prompt 约束。
- `QV3_014` 的 scene-word noise 和跨主题 method boundary 类比仍不够稳。
- `QV3_011` 单独看可以归档观察，但适合作为回归样本，验证新的 method boundary 限制不会削弱低氧主线。

如果实施 microfix-v3，建议只做 targeted rerun：

- `QV3_011,QV3_012,QV3_014`

不建议直接进入 30 题或 full。

## 8. 当前结论边界

本轮只做人工复核和候选方案准备，不运行 API。

本轮不修改知识源，不覆盖已有 question-15 结果，不进入 full，不进入 30 题。

不能声称 microfix-v2 已完全解决问题。

不能外推为真实生产自动控制能力。

当前结论仅限于：`QV3_012` 存在明确内部校验语言泄露，`QV3_014` 存在场景词噪声和跨主题 method boundary 使用风险，`QV3_011` 为轻度 method boundary 泛化观察点。
