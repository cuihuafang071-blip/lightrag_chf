# 证据约束机制失败分析与改进验证整合说明

阶段：5N 证据约束机制分析整合

## 1. 分析目的

本文件整合阶段 5M-1 的证据约束失败分析和阶段 5M-2 的 strict evidence constraint 小规模改进验证结果，用于说明当前 evidence-constrained 方法的价值、失败原因和后续改进方向。

本阶段不重新运行模型实验，不修改 full 结果，不重新评分，不覆盖原 evidence-constrained 结果。

## 2. 原 evidence-constrained 方法的设计目标

原 `evidence_constrained_path` 方法的目标是：

1. 在结构化 triples 和 reasoning paths 检索结果基础上生成解释；
2. 将可引用的 triple_id、path_id 和 source_id 限定在 allowed IDs 范围内；
3. 通过生成后编号检测识别模型回答中出现的未 allowed 编号；
4. 提高解释结果的证据可检查性和可追溯性。

因此，evidence-constrained 方法的核心价值不是保证完全消除幻觉，而是将证据编号是否越界显式化，使错误引用可以被自动检测和后续分析。

## 3. 原方法中的失败现象

在原状态案例 evidence-constrained 实验中，共有 5 个案例出现 evidence_id_hallucination：

| case_id | hallucinated_ids |
|---|---|
| C003 | T014 |
| C008 | T083 |
| C009 | T004 |
| C011 | T036, T037, T038, T041, T042, T043, T044 |
| C013 | T045 |

在原 30 题问答实验中，也存在一个边界失败案例：

| question_id | hallucinated_ids |
|---|---|
| Q030 | T003, T006 |

这些失败案例说明，单纯在 prompt 中列出 allowed IDs 并不能完全阻止模型引用未 allowed 编号。

## 4. 失败原因分类

阶段 5M-1 将失败原因划分为以下类型：

| 类型 | 含义 |
|---|---|
| A | allowed 集合覆盖不足，但是否应扩展还需确认 |
| B | 检索相邻但未进入 allowed IDs |
| C | 模型无视 prompt 约束，引用未 allowed 编号 |
| D | 部分支持路径被过强解释 |
| E | 编号检测正常，但生成内容存在语义越界 |
| F | allowed IDs 构建逻辑错误：内容上应被 allow 的三元组或路径未进入 allowed 集合 |

其中 F 类问题尤其重要。原方法中 allowed IDs 的构建方式为：

- `allowed_triple_ids` 来自检索到的 triples；
- `allowed_path_ids` 来自检索到的 reasoning paths；
- `allowed_source_ids` 来自检索到的 triples 的 source_id；
- retrieved paths 的 `supporting_triple_ids` 不会自动合并进 `allowed_triple_ids`。

这会导致一种结构性问题：某个 reasoning path 被检索并允许引用，但该 path 支撑的 triples 没有进入 allowed_triple_ids。当模型在解释 path 时引用了这些 supporting triples，就会被自动判定为编号越界。

## 5. 典型失败案例说明

### 5.1 C011：强氨氮风险案例

C011 中出现多个未 allowed 编号：

- T036
- T037
- T038
- T041
- T042
- T043
- T044

这些编号规模较大，不能简单视为模型随机编造。阶段 5M-1 分析表明，该案例更可能同时涉及 allowed IDs 覆盖不足、path supporting triples 未合并以及 prompt 约束不足等问题。

因此，C011 的失败性质更接近“allowed IDs 构建逻辑与生成约束共同导致的编号越界”，而不是单纯的模型胡编。

### 5.2 C013：过滤维护与水质反复案例

C013 中出现 T045 未 allowed 编号。T045 在语义上与氨氮轻度升高存在一定相关性，但未进入 allowed IDs。该案例说明，证据约束不仅要检查编号是否存在，还要检查编号是否真正位于当前 allowed evidence 范围内。

### 5.3 Q030：投喂后低氧边界案例

Q030 中出现 T003、T006 未 allowed 编号。阶段 5M-1 分析指出，这些编号与 P013 的 supporting triples 相关。由于原方法允许 P013 进入 allowed_path_ids，但没有自动把 P013 的 supporting triples 合并进 allowed_triple_ids，因此出现了 F 类边界问题。

同时，Q030 还涉及 partial support path 被过强解释的问题，即模型可能将“部分支持关系”写成完整因果链。

## 6. strict evidence constraint 改进设计

阶段 5M-2 构建了 `evidence_constrained_path_strict` 小规模改进版本。该版本不覆盖原实验结果，只用于验证改进方向。

strict 版本包含两个主要修改：

### 6.1 strict prompt

在原 prompt 基础上新增约束：

1. 只能引用 allowed 列表中的 T/P/K 编号；
2. 每个编号只能支持其原始 triple/path 语义；
3. 不能因为主题相近而替代使用编号；
4. 如果 reasoning path 存在 partial support 或 missing_edges，必须区分“已支持边”和“缺失边”；
5. 不允许把间接关系、缺失边或推测关系写成证据已直接证明的关系；
6. 如果证据不足，应说明证据不足，而不是补充未 allowed 编号；
7. 在列出证据编号前要求模型自查编号是否均在 allowed 列表中。

### 6.2 allowed IDs 扩展

strict 版本将 retrieved reasoning paths 的 `supporting_triple_ids` 合并进 `allowed_triple_ids`，同时将这些 triples 对应的 source_id 合并进 `allowed_source_ids`。

该扩展仅限于已经检索到的 paths，不按相邻编号、同 source_id 或主题相近关系无条件扩展，以避免 allowed 集合过宽。

## 7. strict 小规模验证结果

strict 版本只运行原状态案例中的 5 个失败案例：

| case_id | 原 hallucinated_ids | strict hallucinated_ids |
|---|---|---|
| C003 | T014 | 无 |
| C008 | T083 | 无 |
| C009 | T004 | 无 |
| C011 | T036, T037, T038, T041, T042, T043, T044 | 无 |
| C013 | T045 | 无 |

汇总结果：

| 指标 | 原 evidence-constrained | strict 版本 |
|---|---:|---:|
| 出现编号幻觉的案例数 | 5 | 0 |
| hallucinated_ids 数量 | 11 | 0 |

该结果表明，在已知失败案例中，strict prompt 与 path-supporting triples 扩展能够有效减少未 allowed 编号。

## 8. 结果解释

strict 版本的改善说明：

1. 原方法中的部分编号幻觉与 prompt 约束不足有关；
2. 原方法中的部分编号幻觉与 allowed IDs 构建覆盖不足有关；
3. 将 retrieved paths 的 supporting triples 合并进 allowed triples 有助于缓解 F 类问题；
4. evidence_id_hallucination 的自动检测机制有助于发现并定位这些问题；
5. 证据约束机制的价值在于“使证据引用错误可检测”，并支持后续迭代改进。

## 9. 不能夸大的地方

当前结果仍需保守解释：

1. strict 版本只验证了 5 个已知失败状态案例，不是全量 13 个案例。
2. strict 版本尚未重新人工评分。
3. 编号合法不等于语义使用完全正确。
4. allowed IDs 扩展可能引入“合法编号但语义误用”的新风险。
5. strict 版本不替代原 evidence-constrained full 结果。
6. 当前实验不能证明真实养殖场决策有效性。
7. 当前实验不涉及 Neo4j 图数据库、Agent 或真实设备控制。

## 10. 对论文写作的建议表述

论文中可以采用以下保守表述：

> 原始证据约束方法能够显式检测模型回答中超出 allowed evidence 范围的编号引用，但在多指标状态案例中仍存在未 allowed 编号。失败分析表明，部分问题并非单纯由模型生成错误引起，而与 allowed IDs 构建逻辑和 partial support path 的表达边界有关。进一步的小规模 strict 约束验证显示，在将 retrieved paths 的 supporting triples 合并至 allowed triples 并强化 prompt 约束后，已知失败案例中的未 allowed 编号得到缓解。该结果说明证据约束机制具有可诊断和可迭代优化的价值，但仍需进一步验证其在全量案例和语义边界控制方面的稳定性。

## 11. 后续建议

后续可选择：

1. 对 strict 版本进行人工语义抽查，确认是否存在 allowed 内语义误用。
2. 如时间允许，将 strict 版本扩展到全部 13 个状态案例。
3. 暂不覆盖原 full 结果和原评分表。
4. 将 strict 版本作为“机制改进验证”写入讨论或补充实验，而不是替代主实验。
5. 后续如果继续优化，应同时控制编号越界和语义越界。

## 12. 本阶段未做事项

- 未重新运行模型实验。
- 未修改原 full 结果。
- 未修改原评分表。
- 未重新评分。
- 未修改测试集。
- 未接 Neo4j。
- 未做 Agent。
- 未做三路检索。
- 未修改 LightRAG 主源码。
