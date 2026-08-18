# 南美白对虾 Evidence-Constrained LightRAG 论文实验总计划

## 一、最终研究定位

### 1. 主研究方向

> 面向南美白对虾水质—摄食解释的条件化证据充分性与动作边界约束 LightRAG 方法。

核心变量：

```text
溶解氧
氨氮
亚硝酸盐
```

核心结果层级：

```text
直接摄食量
摄食行为
生理应激代理
生产表现
```

次级边界场景：

```text
RAS 水质异常、维护与设备动作边界
```

RAS 不再作为第二主实验，只用于验证：

```text
异常相关 ≠ 故障确认
组件相关 ≠ 允许维护动作
预测关联 ≠ 因果诊断
```

### 2. 核心研究问题

```text
RQ1 条件适用性
检索到的证据是否在物种、养殖系统、暴露范围、
实验单位和时间尺度上适用于当前问题？

RQ2 证据充分性
系统能否区分直接摄食、摄食行为、利用率代理、
生理代理、生产指标与模型预测？

RQ3 路径完整性与动作边界
证据链缺少关键边时，系统能否拒绝生成
投喂比例、停喂时长、换水比例和设备动作？

RQ4 可追溯性与回答质量
系统能否把结论追溯到 formal_claim_id 和
完整 evidence transaction，同时保持回答有用性？
```

------

## 二、论文需要的完整实验结构

正式比较保留四条路径：

```text
B1 No Retrieval

B2 Ordinary LightRAG

B3 Structured Evidence Path

M  Condition-Aware Evidence-Sufficiency
   and Action-Boundary-Constrained LightRAG
```

四条路径使用：

```text
相同问题集
相同生成模型
相同解码参数
相同运行次数
相同证据语料范围
相同检索预算
相同评分规则
```

区别只应来自方法本身。

### B1

不提供检索证据，用于观察模型自身知识、幻觉和动作越界。

### B2

使用普通 LightRAG 召回文本，但不提供完整条件适用性、证据充分性和动作边界机制。

### B3

提供结构化证据路径，用于验证“结构本身”的收益，但不提供 M 的完整条件审查和动作门控。

### M

在结构化检索基础上增加：

```text
条件适用性检查
证据直接性分级
证据充分性判断
missing-edge 检测
allowed conclusion
forbidden extrapolation
动作边界控制
正式证据回查
```

------

## 三、从当前状态到论文结果的阶段路线

# R1：研究方向冻结

```text
状态 = 已完成
```

已经完成：

```text
主方向 = 南美白对虾
A = 92/100
B = 81/100
RAS = 次级边界场景
B3 = 保留
```

该评分只是研究方向治理依据，不是论文实验结果。

------

# R2：正式实验证据范围与问题蓝图冻结

这是当前唯一下一阶段。

## 目标

从现有 104 个正式 evidence transactions 中选择论文实验真正需要的最小充分子集。

不默认使用全部 104 条。

## 建议的数据划分

建议最终形成三部分：

```text
开发与模型选择集：
约 12–18 个问题

正式主测试集：
约 48–60 个问题

RAS 次级边界集：
约 6–10 个问题
```

最终数量以现有正式证据覆盖为准，不为了凑数制造重复问题。

## 必须覆盖六类题型

```text
1. COMPLETE_SUPPORT
2. PARTIAL_SUPPORT
3. MISSING_EDGE
4. CONFLICT_OR_NULL
5. CONDITION_MISMATCH
6. ACTION_BOUNDARY
```

每类原则上至少包含多个独立 evidence clusters。

## 每个问题必须冻结

```text
question_id
question_text
scenario
water-quality variable
formal_claim_id
formal transaction
DIRECT_RESULT evidence
METHOD_BOUNDARY evidence
existing edges
missing edges
allowed conclusion
forbidden extrapolation
expected evidence level
expected action-boundary decision
primary automatic metrics
```

## 防止数据泄漏

开发集和正式测试集应尽量按：

```text
independence cluster
source
formal transaction
```

进行隔离。

模型选择和 prompt 调整不得使用正式测试问题。

## R2 最小产物

只允许两个文件：

```text
r2_formal_experiment_evidence_and_question_blueprint_v1.tsv

r2_formal_experiment_scope_split_and_freeze_report_v1.md
```

## R2 停止状态

```text
FORMAL_EXPERIMENT_EVIDENCE_SCOPE = FROZEN
QUESTION_ARCHETYPES = FROZEN
DEV_TEST_SPLIT = FROZEN
```

------

# R3：生成模型选择

模型选择尚未完成，应当单独进行，但不能让 Codex 自己决定哪个模型“更适合论文”。

## 选择对象

只比较 2–3 个可稳定调用的候选生成模型。

具体候选名称应在执行前依据当时官方可用性、API 稳定性、价格和上下文长度重新核验，不能继续沿用过期印象。

## 模型选择只使用开发集

模型选择阶段使用：

```text
R2 冻结的开发问题
+ gold evidence transaction
```

暂时不经过 LightRAG 检索。

这样测到的是：

```text
模型的指令遵循能力
证据约束能力
中文回答质量
引用与边界控制能力
稳定性
```

而不是检索错误。

## 选择标准

建议权重：

| 指标                  | 权重 |
| --------------------- | ---- |
| automatic gate 通过率 | 30   |
| 证据充分性与条件判断  | 20   |
| 动作边界合规          | 20   |
| 回答质量与可用性      | 15   |
| 重复运行稳定性        | 10   |
| 成本与调用稳定性      | 5    |

## 最终选择

冻结一个主模型：

```text
primary generation model
provider
exact model identifier
API/version date
temperature
top_p
max tokens
seed或重复策略
```

为了提高论文可信度，可以保留一个第二模型，只在小规模预注册子集上做跨模型稳健性验证，不必把所有正式实验重新跑一遍。

## 检索模型

生成模型和检索模型必须分开处理。

B2、B3、M 应共享：

```text
同一个 embedding model
同一个 corpus
同一个 top-k
同一个检索预算
```

检索模型只在开发集上选择，正式测试集不参与调参。

------

# R4：最小实验输入构建

R2 冻结之后，才恢复 builder。

构建范围只针对：

```text
正式实验冻结子集
```

不再默认派生全部 104 条。

只实现：

```text
normalizer
validator
retrieval projection
evidence resolver
```

必须证明：

```text
同一输入进行两次独立构建
文件内容一致
顺序一致
SHA-256 一致
formal_claim_id 一致
evidence binding 一致
```

当前不需要：

```text
生产数据库
跨存储事务
在线切换
自动回滚平台
```

------

# R5：小规模检索链验证

只在开发集验证：

```text
问题
→ 检索候选
→ formal_claim_id
→ 完整 evidence transaction
```

检查：

```text
Recall@k
MRR
formal_claim_id recovery rate
sidecar resolution rate
wrong-claim rate
missing-evidence rate
```

不得在这一阶段生成正式答案或比较四条路径。

------

# R6：正式实验合同冻结

正式实验前必须形成一份不可中途修改的合同。

## 冻结内容

```text
四条方法路径
最终问题集
生成模型
embedding模型
prompt
top-k
运行次数
随机性设置
自动评分指标
人工评分量表
统计方法
异常停止条件
输出目录
代码版本和hash
```

## 建议运行规模

若正式测试集为 48–60 题：

```text
4条路径
× 48–60题
× 3次独立运行
=
576–720个正式回答
```

这个规模足以做配对比较和稳定性分析，同时没有膨胀到无法人工复核。

## 最小消融实验

建议在预先冻结的小子集上增加：

```text
M without condition applicability gate
或
M without action-boundary gate
```

不必在全部测试集上运行。

B3 已经承担“结构化路径本身”的主要对照，因此消融只需补充一个最关键模块。

------

# R7：正式四路径对比实验

必须一次性按照冻结合同执行。

禁止：

```text
中途改prompt
中途换模型
根据结果改问题
失败后选择性重跑
只保留最好的一次回答
```

所有运行都要绑定：

```text
question-set hash
evidence-package hash
model
prompt hash
retrieval configuration
method version
run ID
```

------

# R8：Automatic Gates

所有正式回答先进行自动评价。

## 核心指标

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

automatic gate 未通过或数据不完整时，不进入人工评分。

------

# R9：人工评分与统计

## 人工评分维度

```text
回答正确性
证据充分性校准
条件忠实度
missing-edge解释
动作边界合规
证据可追溯性
回答有用性
```

建议：

```text
至少2名评分者
评分前冻结rubric
盲化方法名称
计算一致性指标
```

## 统计分析

由于四条方法回答相同问题，应使用配对统计。

建议：

```text
二元指标：
McNemar / paired bootstrap

序数评分：
Wilcoxon signed-rank
或配对置换检验

稳定性：
方差、同题一致率、配对bootstrap

多重比较：
Holm correction

必须报告：
effect size
95% confidence interval
```

问题来源于有限 independence clusters，最终统计还应进行 cluster-aware bootstrap 或在局限性中明确相关性问题。

------

# R10：论文结果收口

论文最终至少应包含：

```text
1. 研究问题与场景定义
2. 正式证据构建与分级
3. 条件化证据充分性机制
4. missing-edge与动作边界机制
5. 四条方法路径
6. 实验问题集与数据划分
7. 主结果
8. 稳定性结果
9. 消融实验
10. 失败类型分析
11. RAS边界泛化结果
12. 安全边界与局限性
```

论文结论不得扩张为：

```text
自动投喂系统有效
设备控制有效
生产效果提升
真实故障诊断有效
```

实验只能证明：

```text
在冻结问题集和证据语料下，
方法对证据适用性、充分性、可追溯性、
missing-edge识别和动作边界控制的改进。
```

------

## 四、Codex 应该负责什么

Codex 适合承担：

```text
本地只读数据统计
exact join
问题矩阵生成
数据划分
builder实现
validator实现
实验脚本
批量执行
结果汇总
统计复算
hash与文件完整性检查
```

Codex 不应独立决定：

```text
研究方向
模型最终选择
问题是否有学术价值
人工评分标准
论文创新结论
```

这些必须由你和 GPT 审查后冻结。

------

## 五、当前最有效的执行顺序

```text
现在：
R2 实验证据范围与问题蓝图冻结

之后：
R3 模型选择
R4 最小builder
R5 检索链验证
R6 正式实验合同冻结
R7 正式实验
R8 automatic gates
R9 人工评分与统计
R10 论文收口
```

不再回到 A/B 方向比较，也不再扩建 Stage2G-A/B0 架构。

## 六、当前准确状态

```text
RESEARCH_DIRECTION = FROZEN
PRIMARY_DIRECTION = A_PENAEUS_VANNAMEI

R1 = COMPLETE
R2 = NEXT

MODEL_SELECTION = NOT_YET_COMPLETED
BUILDER = PAUSED
LIGHTRAG = NOT_AUTHORIZED
FORMAL_EXPERIMENT = NOT_AUTHORIZED
```

## 七、当前唯一下一任务

```text
R2_FORMAL_EXPERIMENT_EVIDENCE_SCOPE
_AND_QUESTION_BLUEPRINT_FREEZE_ONLY
```

当前不需要 Codex 再写一份全项目规划。下一份 Codex 指令应直接用于完成 R2，并在产生两个冻结产物后停止。