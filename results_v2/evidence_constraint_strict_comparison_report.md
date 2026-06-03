# Strict Evidence Constraint 小规模改进验证报告

阶段：5M-2 strict evidence constraint 小规模改进实验

## 1. 实验目的

阶段 5M-1 的证据约束失败分析显示，原 `evidence_constrained_path` 方法在部分状态案例中出现未 allowed 编号引用。进一步分析发现，部分失败并非单纯由模型无视 prompt 造成，还可能与 allowed IDs 构建逻辑有关：原方法允许 retrieved reasoning paths 进入上下文，但未将这些 paths 的 `supporting_triple_ids` 同步合并进 `allowed_triple_ids`。

因此，本阶段在不覆盖原正式实验结果的前提下，构建 `evidence_constrained_path_strict` 小规模改进版本，用于验证：

1. 加强 prompt 中的 evidence constraint 是否能减少编号越界；
2. 将 retrieved paths 的 supporting triples 合并进 allowed triples 是否能缓解 F 类 allowed IDs 构建问题；
3. strict 版本是否值得作为后续方法改进方向。

## 2. 实验范围

本阶段只针对状态案例实验中原 evidence-constrained 方法出现编号幻觉的 5 个案例进行小规模验证：

| case_id | 原 hallucinated_ids |
|---|---|
| C003 | T014 |
| C008 | T083 |
| C009 | T004 |
| C011 | T036, T037, T038, T041, T042, T043, T044 |
| C013 | T045 |

本阶段未重新运行全部 13 个状态案例，也未重新运行 30 题问答实验。

## 3. strict 版本改进内容

### 3.1 strict prompt

在原 evidence-constrained prompt 基础上，新增以下约束：

1. 只能引用 allowed 列表中明确列出的 T/P/K 编号。
2. 每个编号只能支持其原始 triple/path 语义，不能因为主题相近而替代使用。
3. 如果 reasoning path 标记为 partial support 或存在 missing_edges，必须明确区分“已支持边”和“缺失边”。
4. 不允许把缺失边、间接关系或推测关系写成已被证据直接证明的关系。
5. 如果 allowed evidence 不足，应明确说明证据不足，而不是补充未 allowed 编号。
6. 在最后列出证据编号前，要求模型自查所有编号均在 allowed 列表中。

### 3.2 allowed IDs 扩展

原方法中：

- `allowed_triple_ids` 来自检索到的 triples；
- `allowed_path_ids` 来自检索到的 reasoning paths；
- 但 retrieved paths 的 `supporting_triple_ids` 不会自动进入 `allowed_triple_ids`。

strict 版本中新增规则：

- 对于已经检索到的 reasoning paths，将其 `supporting_triple_ids` 合并进 `allowed_triple_ids`；
- 同时将这些 supporting triples 对应的 `source_id` 合并进 `allowed_source_ids`；
- 不按相邻编号或同 source_id 无条件扩展；
- 不覆盖原 full 结果，只作为独立改进验证。

## 4. 运行文件

新增脚本：

- `run_state_case_explanation_tests_v2_strict.py`

输出文件：

- `results_v2/state_case_evidence_constrained_path_v2_results_strict_failures.md`

本阶段虽然复制了 `run_evidence_constrained_path_tests_v2_strict.py`，但尚未运行 30 题问答 strict 实验。

## 5. 改进前后编号幻觉对比

| case_id | 原 hallucinated_ids | strict hallucinated_ids | 是否改善 |
|---|---|---|---|
| C003 | T014 | 无 | 是 |
| C008 | T083 | 无 | 是 |
| C009 | T004 | 无 | 是 |
| C011 | T036, T037, T038, T041, T042, T043, T044 | 无 | 是 |
| C013 | T045 | 无 | 是 |

汇总：

| 指标 | 原 evidence_constrained_path | strict 版本 |
|---|---:|---:|
| 失败案例数 | 5 | 0 |
| hallucinated_ids 数量 | 11 | 0 |

## 6. 初步分析

strict 版本在 5 个已知失败状态案例中未再出现未 allowed 编号，说明原 evidence-constrained 方法中的部分失败确实与 prompt 约束不足和 allowed IDs 构建覆盖不足有关。

特别是对于 C011、C013 等案例，原方法中部分幻觉编号内容上与检索到的 reasoning paths 存在关联，但由于 path 的 supporting triples 未合并进 allowed_triple_ids，导致模型引用这些编号时被自动判定为越界。strict 版本将 retrieved paths 的 supporting triples 纳入 allowed 范围后，能够缓解这类 F 类问题。

## 7. 需要保留的边界

虽然 strict 版本在 5 个失败案例中消除了未 allowed 编号，但不能据此声称完全解决证据幻觉问题。原因包括：

1. 本阶段只验证了 5 个已知失败案例，不是全量 13 个状态案例。
2. 本阶段只检查编号是否越界，尚未重新人工评分。
3. 编号合法不等于语义使用完全正确。
4. 如果 allowed 集合扩展过宽，可能引入“合法编号但语义误用”的新风险。
5. 当前结果不覆盖原 evidence_constrained_path full 结果，也不替代原评分表。

## 8. 后续建议

建议后续将 strict 版本作为“改进验证实验”保留，而不是直接替换原正式实验结果。

后续可选工作包括：

1. 对 strict 输出进行人工抽查，确认是否存在 allowed 内语义误用。
2. 如时间允许，可将 strict 版本扩展到全部 13 个状态案例。
3. 暂不建议立刻重跑 30 题问答实验，除非需要验证 Q030 的边界案例。
4. 论文中可将该实验作为证据约束机制改进方向的补充分析，而不是主实验结果。
5. 若后续继续优化，应区分“编号越界问题”和“语义边界问题”。

## 9. 本阶段未做事项

- 未覆盖原 evidence-constrained full 结果。
- 未修改原评分表。
- 未重新评分。
- 未重新运行全部 13 个状态案例。
- 未重新运行 30 题问答实验。
- 未修改 v2 测试集。
- 未接 Neo4j。
- 未做 Agent。
- 未做三路检索。
- 未修改 LightRAG 主源码。
