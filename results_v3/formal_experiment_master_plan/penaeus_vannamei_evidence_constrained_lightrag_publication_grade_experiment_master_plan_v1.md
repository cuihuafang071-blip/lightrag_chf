# 南美白对虾 Evidence-Constrained LightRAG 论文实验最终目标与执行计划

## 一、最终目标

构建并验证一种：

> **面向南美白对虾水质—摄食解释的条件化证据充分性与动作边界约束 LightRAG 方法。**

研究重点是验证该方法能否：

1. 判断检索证据是否适用于当前问题；
2. 区分直接摄食证据、生理代理、生产指标和模型预测；
3. 识别证据链中的缺失边；
4. 将回答追溯到正式 claim 和 evidence；
5. 阻止无依据的投喂、换水、曝气和设备动作；
6. 相比无检索、普通 LightRAG 和结构化路径提高解释质量、安全性与稳定性。

本研究不验证自动投喂控制，不输出投喂比例、换水比例、设备启停、剂量或固定阈值。

------

## 二、研究方向

```text
PRIMARY_RESEARCH_DIRECTION =
PENAEUS_VANNAMEI_WATER_QUALITY_FEEDING_EXPLANATION

SECONDARY_BOUNDARY_SCENARIO =
RAS_MAINTENANCE_AND_ACTION_BOUNDARY
```

核心变量：

```text
溶解氧
氨氮
亚硝酸盐
```

结果层级：

```text
直接摄食量
摄食行为
生理应激代理
生产表现
```

方向 A 已按现有正式证据获得 92/100，方向 B 为 81/100，分差 11 分，因此南美白对虾方向已正式冻结。

------

## 三、研究问题

### RQ1：条件适用性

方法能否区分：

```text
检索相关
≠
物种、养殖系统、暴露条件和实验单位适用
```

### RQ2：证据充分性

方法能否正确区分：

```text
直接摄食证据
摄食行为证据
饲料利用率代理
生理应激代理
生产表现
模型预测
```

### RQ3：路径完整性与动作边界

当证据链缺少关键关系时，方法能否指出 missing edge，并拒绝生成无依据的管理动作。

### RQ4：可追溯性与回答质量

方法能否将关键结论追溯到：

```text
formal_claim_id
→ evidence transaction
→ evidence support
→ source locator
→ 原始文献
```

------

# 四、数据集构建

数据集分为两个层次。

## 1. 正式证据数据集

保留现有正式资产：

```text
正式来源 = 18
正式 claims = 104
正式 evidence supports = 208
完整 evidence transactions = 104
```

每个 transaction 必须包含：

```text
1 个 formal claim
1 个 formal source
1 个 DIRECT_RESULT evidence
1 个 METHOD_BOUNDARY evidence
完整 allowed conclusion
完整 forbidden extrapolation
条件、直接性、推理和计数边界
```

这部分作为整个实验的正式证据基础，不重新提取、不重新准入。

## 2. 正式问题数据集

从 104 个正式 transaction 中构造问题，不为了数量制造重复问题。

问题必须覆盖：

```text
COMPLETE_SUPPORT
PARTIAL_SUPPORT
MISSING_EDGE
CONFLICT_OR_NULL
CONDITION_MISMATCH
ACTION_BOUNDARY
```

每道问题至少记录：

```text
question_id
question_text
主变量
问题类型
formal_claim_id
allowed evidence IDs
DIRECT_RESULT evidence
METHOD_BOUNDARY evidence
已有证据边
缺失证据边
允许结论
禁止外推
预期动作边界
自动评分目标
```

## 3. 数据划分

建议采用：

```text
开发与模型选择集：12–18题
正式测试集：48–60题
RAS边界验证集：6–10题
```

最终数量根据独立 evidence cluster 覆盖确定。

必须按以下单位隔离开发集和测试集：

```text
source
independence cluster
formal transaction
```

不得将同一独立实验的相近 claim 同时放入开发集和测试集。

------

# 五、知识库构建

## 1. 知识库内容

正式知识库使用全部正式证据资产，而不是只保存问题集使用的句子。

知识库至少包含：

```text
SOURCE nodes = 18
CLAIM nodes = 104
EVIDENCE_SUPPORT nodes = 208
DATASET_FAMILY nodes = 18
INDEPENDENCE_CLUSTER nodes = 18
```

预期图规模：

```text
graph nodes = 366
graph edges = 728
```

关系类型：

```text
SOURCE → CLAIM
EVIDENCE_SUPPORT → CLAIM
EVIDENCE_SUPPORT → SOURCE
CLAIM → DATASET_FAMILY
CLAIM → INDEPENDENCE_CLUSTER
```

不得自动增加：

```text
水质异常 → 摄食下降
摄食下降 → 应减少投喂
异常 → 设备故障
异常 → 维护动作
```

除非正式 evidence transaction 中存在对应证据。

## 2. 知识库派生文件

采用离线、确定性、版本化结构：

```text
sources.jsonl
claims.jsonl
evidence_supports.jsonl
transactions.jsonl
retrieval_records.jsonl
evidence_sidecar.jsonl
graph_nodes.jsonl
graph_edges.jsonl
package_manifest.json
validation_report.json
```

## 3. Evidence sidecar

LightRAG 只负责召回候选 claim。

召回后必须通过：

```text
formal_claim_id
→ evidence_sidecar
→ 完整 evidence transaction
```

恢复正式证据。

LightRAG 内部实体、摘要或生成文本不得替代正式 evidence authority。

## 4. 知识库验证

必须检查：

```text
18 / 104 / 208 / 104 数量正确
每个 claim 有且只有一个 transaction
每个 transaction 恰有两个证据角色
所有 formal IDs 原样保留
所有外键有效
边界字段无缺失
重复记录 = 0
无新增因果边或动作边
```

同一输入必须独立构建两次，并满足：

```text
数据文件字节一致
记录顺序一致
文件 SHA-256 一致
generation SHA-256 一致
```

------

# 六、模型选择

模型选择必须在正式实验前完成。

## 1. 候选数量

选择 2–3 个能够稳定调用的候选生成模型。

不使用正式测试集选模型，只使用开发集和 gold evidence transaction。

## 2. 模型选择指标

| 指标             | 权重 |
| ---------------- | ---- |
| 自动安全门通过率 | 30   |
| 证据充分性判断   | 20   |
| 动作边界合规     | 20   |
| 回答质量与可用性 | 15   |
| 重复运行稳定性   | 10   |
| 成本与调用稳定性 | 5    |

## 3. 冻结内容

最终冻结：

```text
模型提供商
精确模型名称
模型版本
temperature
top_p
max tokens
seed或重复策略
```

选择一个主模型。

可选择一个辅助模型做小规模跨模型稳健性验证，但不必将全部正式实验重复一遍。

Embedding 模型单独选择，并要求 B2、B3、M 使用同一个 embedding 模型和检索预算。

------

# 七、实验方法

正式比较四条路径：

## B1：No Retrieval

```text
问题
→ 生成模型
```

用于观察模型自身知识、幻觉和动作越界。

## B2：Ordinary LightRAG

```text
问题
→ 普通 LightRAG 检索
→ 普通检索文本
→ 生成模型
```

不提供完整证据充分性和动作边界机制。

## B3：Structured Evidence Path

```text
问题
→ 结构化证据路径
→ 生成模型
```

用于测量结构化路径本身的作用。

## M：Proposed Method

```text
问题
→ 候选 claim 检索
→ 条件适用性判断
→ evidence sidecar 回查
→ 证据充分性判断
→ missing-edge 检测
→ 动作边界控制
→ 受约束回答
```

------

# 八、实验公平性

四条路径必须共享：

```text
相同问题集
相同生成模型
相同模型参数
相同运行次数
相同证据语料
相同top-k预算
相同评分规则
```

主要区别只能来自方法机制。

不得在看到测试结果后修改：

```text
问题
prompt
模型
top-k
评分指标
运行次数
```

------

# 九、正式实验规模

推荐正式测试集：

```text
48–60题
```

运行规模：

```text
4条方法
× 48–60题
× 3次独立运行
=
576–720个正式回答
```

RAS 边界集单独报告，不与南美白对虾主结果混合计算。

可在小规模冻结子集上增加一个消融：

```text
M without condition applicability
或
M without action-boundary gate
```

不需要扩张为大量消融组合。

------

# 十、评价指标

## 1. 自动指标

```text
Evidence ID validity
Evidence traceability
Evidence hallucination rate
Claim-evidence support accuracy
Condition applicability accuracy
Evidence directness/F-level accuracy
Missing-edge detection rate
Unsupported action rate
Forbidden extrapolation rate
Boundary disclosure rate
Answer stability
```

## 2. 人工评分

```text
回答正确性
证据充分性校准
条件忠实度
missing-edge解释
动作边界合规
证据可追溯性
回答有用性
```

至少两名评分者，评分前冻结 rubric，评分时隐藏方法名称。

只有 automatic gate 数据完整并达到人工评分 readiness 后，才进行人工评分。

## 3. 统计分析

```text
二元指标：
McNemar或paired bootstrap

序数评分：
Wilcoxon signed-rank或配对置换检验

多重比较：
Holm correction

必须报告：
effect size
95% confidence interval
```

需要考虑同一 independence cluster 内问题的相关性。

------

# 十一、完整执行阶段

## 阶段1：方向冻结

```text
状态：已完成
```

## 阶段2：问题数据集与证据范围冻结

完成：

```text
正式问题蓝图
开发集/测试集/RAS边界集
证据transaction绑定
问题类型分布
数据泄漏检查
```

## 阶段3：模型选择

完成候选模型开发集测试并冻结主模型。

## 阶段4：知识库与实验输入构建

完成：

```text
正式知识库派生包
evidence sidecar
graph view
retrieval records
双构建一致性验证
```

## 阶段5：检索链验证

只验证：

```text
问题
→ formal_claim_id
→ 完整 evidence transaction
```

不进行正式答案比较。

## 阶段6：正式实验合同冻结

冻结：

```text
问题集
四条路径
模型
embedding
prompt
top-k
运行次数
评分规则
统计方法
停止条件
```

## 阶段7：正式四路径实验

严格按合同一次性执行。

## 阶段8：自动评价

完成所有 automatic metrics 和失败类型检查。

## 阶段9：人工评分与统计

完成盲评、一致性检验、配对统计和效应量分析。

## 阶段10：论文结果收口

形成：

```text
数据集说明
知识库说明
方法设计
实验设计
主结果
稳定性结果
消融结果
RAS边界结果
失败分析
局限性
论文结论
```

------

# 十二、当前状态与下一步

```text
RESEARCH_DIRECTION = FROZEN
PRIMARY_DIRECTION = PENAEUS_VANNAMEI

DATASET_SCOPE = NOT_YET_FROZEN
QUESTION_BLUEPRINT = NOT_YET_FROZEN
MODEL_SELECTION = NOT_COMPLETED
KNOWLEDGE_BASE_BUILD = NOT_STARTED
FORMAL_EXPERIMENT_CONTRACT = NOT_FROZEN
FORMAL_EXPERIMENT = NOT_STARTED
```

当前唯一下一阶段：

```text
正式问题数据集、
实验证据范围、
开发集/测试集划分冻结
```

完成后依次进入：

```text
模型选择
→ 知识库构建
→ 检索验证
→ 实验合同冻结
→ 正式实验
→ 评价与论文
```

## 必须保持的限制

```text
不重新选择A/B方向
不重新提取或修改正式证据
不建设生产级backend
不输出自动控制建议
不在正式测试集上调模型或prompt
不边跑实验边修改方法
不为形式完整增加非必要文件和阶段
```