# LightRAG 研究方向 A/B 对比与正式实验总计划重置方案 v1

## 1. 总体结论

当前项目不是缺少文献，也不是缺少通用方法基础。真正缺失的是：

```text
基于既有正式证据资产，
完成一次可审计的 A/B 方向可行性比较，
并据此冻结唯一主方向和正式实验方案。
```

此前文献工作已经用于候选 claim 提取、原文核验、原子化拆分和正式证据准入，但没有完成独立的“方向可行性评分与二选一决策”。因此当前不应继续 builder、KB、LightRAG 或模型实验，而应先补上这一唯一缺口。

## 2. 两个候选方向

### 方向 A：南美白对虾

> 面向南美白对虾水质—摄食解释的条件化证据充分性与动作边界约束 LightRAG 方法。

核心变量：

- 溶解氧；
- 氨氮；
- 亚硝酸盐；
- 水质与摄食量、摄食行为、生理应激和生产表现的关系。

核心判断：

```text
检索相关
≠
证据条件适用
≠
直接测量摄食
≠
证据路径完整
≠
允许生成管理动作
```

### 方向 B：循环水养殖系统 RAS

> 面向循环水养殖系统水质异常的证据充分性与维护边界约束 LightRAG 方法。

核心链条：

```text
投喂负荷
→ 残饵、排泄物和氮负荷
→ 氨氮、亚硝酸盐和固体负荷
→ 生物滤池、曝气和系统处理性能
→ 水质与养殖对象响应
```

核心判断：

```text
异常相关
≠
组件故障已确认
≠
原因链完整
≠
允许生成设备或维护动作
```

## 3. 已经完成且保留的工作

以下成果不重做、不推翻：

```text
28 篇全文的候选 claim 提取基础
87 条 working candidate records
46 个 Stage2E verification objects
40 VERIFIED / 6 HOLD
18 个正式 SOURCE
104 个正式 CLAIM
208 个正式 EVIDENCE_SUPPORT
104 个完整原子证据事务
```

已完成的直接性、摄食测量、复合暴露、实验单位、RAS 组件范围、allowed conclusion 和 forbidden extrapolation 规则继续有效。

Stage2G-A 和 Stage2G-B0 仅作为后续技术支撑设计保留，不再作为当前研究主线推进。

## 4. 历史问题定位

项目曾完成“证据结构观察”，但没有完成正式方向决策。

已有初步观察：

| 维度 | 方向 A：对虾 | 方向 B：RAS |
|---|---|---|
| 水质到直接摄食证据 | 相对较强 | 有，但物种分散 |
| F4/F5 直接摄食证据 | 相对较多 | 较少 |
| 物种一致性 | 较高，以南美白对虾为主 | 较低，多物种 |
| 单一变量控制实验 | 相对较多 | 有，但系统耦合更强 |
| 工程组件关系 | 较少 | 很丰富 |
| 多层系统路径 | 中等 | 较强 |
| 现场数据依赖 | 较低 | 较高 |
| 伪重复和系统耦合风险 | 相对较低 | 较高 |
| 与原“水质—投喂解释”题目匹配 | 较高 | 中等，易转向运维诊断 |

这些只能作为先验，不是最终选择依据。

## 5. 当前唯一正确阶段

```text
CURRENT_STAGE =
RESEARCH_DIRECTION_RECONCILIATION
_AND_FORMAL_A_B_EVIDENCE_COMPARISON_ONLY

MINIMAL_BUILDER = PAUSED
NEW_BACKEND_WORK = NOT_AUTHORIZED
NEW_LITERATURE_EXPANSION = NOT_AUTHORIZED
LIGHTRAG_OR_MODEL_EXPERIMENT = NOT_AUTHORIZED
```

## 6. 一次性完成的 A/B 正式比较任务

### 6.1 输入

只读使用：

- Stage2C/2D 候选 claim 记录；
- Stage2E 最终 verification objects；
- Stage2F-D v2 语义和 locator ledgers；
- Stage2F-E 正式 source、claim、evidence 和 transaction registries；
- 已有对虾与 RAS 全文及其冻结定位。

不得重新批量提取文献，不得修改任何正式准入记录。

### 6.2 每条正式 claim 的方向标注

对 104 条正式 claim 标注：

```text
A_CORE
B_CORE
A_AND_B_SHARED
BACKGROUND_ONLY
NOT_DIRECTION_DECISIVE
```

同时记录：

- 物种；
- 养殖系统；
- 水质因素；
- outcome；
- evidence directness；
- feeding measurement level F0–F5；
- causal isolation；
- experiment/independence cluster；
- 是否支持完整解释路径；
- missing edge；
- 可形成的问题类型；
- 动作边界类型。

### 6.3 只允许两个产物

目录：

```text
/Users/cuihuafang/projects/LightRAG/results_v3/
research_direction_reconciliation/
```

产物一：

```text
direction_ab_formal_evidence_comparison_matrix_v1.tsv
```

产物二：

```text
direction_ab_research_and_experiment_decision_report_v1.md
```

不再创建 manifest、wrapper、profile、额外 summary 或 correction package。

## 7. A/B 比较标准

### 7.1 硬门槛

每个方向必须回答：

1. 是否与硕士课题“水质—投喂协同解释”直接一致；
2. 是否存在足够的正式证据支持多个核心问题类型；
3. 是否有可区分直接测量、代理指标、模型预测和推断的证据层次；
4. 是否可以设计 evidence sufficiency、missing edge 和 action boundary 样本；
5. 是否能在不依赖新增现场设备和生产数据的条件下完成；
6. 是否能与 no-retrieval、普通 LightRAG 和 structured path 形成公平比较。

任一关键门槛失败，该方向不得作为唯一主方向。

### 7.2 100 分决策量表

| 维度 | 权重 |
|---|---:|
| 与课题题目和研究问题匹配度 | 20 |
| 正式证据数量、独立性与覆盖 | 20 |
| 直接测量与证据充分性层次 | 15 |
| 可形成完整问题集和缺失边样本 | 15 |
| 实验可执行性与数据可获得性 | 10 |
| 方法创新辨识度 | 10 |
| 工程负担与跑偏风险 | 5 |
| 论文叙事和投稿适配性 | 5 |
| 合计 | 100 |

决策规则：

```text
一方未通过硬门槛：
另一方作为主方向。

双方均通过且分差 >= 8：
高分方向作为主方向。

双方均通过且分差 < 8：
优先选择与原课题题目更一致、
工程负担更低、实验闭环更清晰的方向；
另一方向降为边界泛化或外部验证场景。
```

该量表只用于研究方向治理，不作为论文实验评价指标。

## 8. 方向冻结后的实验总计划

### 阶段 R1：方向与研究问题冻结

只冻结：

- 主研究对象；
- 三至四个核心变量；
- 研究问题 RQ1–RQ4；
- 方法名称；
- 主方向和次级边界场景；
- 明确非目标。

停止条件：

```text
RESEARCH_DIRECTION = FROZEN
```

### 阶段 R2：主方向证据子集与问题蓝图

从 104 条正式 claim 中选择：

- 主方向核心证据事务；
- partial-support 样本；
- missing-edge 样本；
- conflict/null 样本；
- action-boundary 样本；
- 少量次级方向边界样本。

形成问题蓝图，不运行模型。

停止条件：

```text
FORMAL_EXPERIMENT_EVIDENCE_SCOPE = FROZEN
QUESTION_ARCHETYPES = FROZEN
```

### 阶段 R3：最小离线实验输入构建

方向冻结后再决定：

```text
构建完整 104 条派生包
或
只构建正式实验所需的冻结子集
```

选择标准是最小充分性，不默认全量。

只实现：

- exact normalizer；
- validator；
- retrieval projection；
- evidence resolver。

完成两次构建一致性验证。不得调用 LightRAG、embedding 或模型。

### 阶段 R4：小规模证据链检索验证

只验证：

```text
问题
→ formal_claim_id
→ 完整 evidence transaction
```

不生成最终回答，不做 baseline comparison。

### 阶段 R5：最终模型与实验合同冻结

冻结：

- 模型；
- decoding 参数；
- question set；
- prompt；
- retrieval top-k；
- 重复次数；
- baseline 公平性；
- automatic gates；
- manual scoring rubric；
- 统计方案；
- 停止条件。

建议比较路径：

```text
B1 No Retrieval
B2 Ordinary LightRAG
B3 Structured Evidence Path
M  Condition-Aware Evidence-Constrained LightRAG
```

是否保留 B3，由方向决策报告根据独立实验价值最终确认。

### 阶段 R6：正式对比实验

按冻结合同一次性执行：

- 固定问题集；
- 固定模型；
- 固定运行次数；
- 固定检索配置；
- 固定评分规则；
- 不边跑边改方法。

### 阶段 R7：稳定性、人工评分与统计

只有 automatic gate 达到 manual-scoring readiness 后才进行：

- 多次运行稳定性；
- 双人或多轮人工评分；
- 组间统计；
- 误差与失败类型分析。

### 阶段 R8：论文结果收口

形成：

- 方法图；
- 实验设计；
- 主结果；
- 消融和失败分析；
- 安全边界讨论；
- 局限性；
- 不做自动控制的研究边界。

## 9. 防止再次跑偏的治理规则

以后每个任务都必须满足：

```text
直接服务已冻结研究问题
当前阶段必需
最小可交付
一个阶段一次闭环
达到门槛立即停止
```

明确禁止：

- 因实现细节重新打开研究方向；
- 因追求工程完美建设生产 backend；
- 因文档不够“完整”产生递归 manifest；
- 在方向冻结前继续 builder；
- 在实验合同冻结前运行正式模型；
- 用基础设施完成度替代学术贡献。

## 10. 当前阶段决策

```text
PREVIOUS_LITERATURE_WORK = PRESERVED_AND_REUSED
FORMAL_EVIDENCE_ASSET = PRESERVED
FORMAL_A_B_DIRECTION_DECISION = NOT_YET_COMPLETED

NEXT_TASK =
ONE_READONLY_FORMAL_A_B_EVIDENCE_COMPARISON
_AND_DIRECTION_DECISION

BUILDER = PAUSED
KB_OR_INDEX = NOT_AUTHORIZED
MODEL_OR_API = NOT_AUTHORIZED
FORMAL_EXPERIMENT = NOT_AUTHORIZED
```

完成 A/B 决策报告并通过独立复核后，才允许冻结主方向并恢复后续最小实验准备。
