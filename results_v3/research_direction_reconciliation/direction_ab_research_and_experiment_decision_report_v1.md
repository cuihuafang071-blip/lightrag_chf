# LightRAG 研究方向 A/B 正式证据比较与实验决策报告 v1

## 1. 决策结论

本次只读比较覆盖全部 18 个正式来源、104 条正式 claim、208 条正式 evidence support 与 104 个完整原子证据事务。两个方向均通过六项硬门槛；方向 A 得分 **92/100**，方向 B 得分 **81/100**，分差 **11 分**。按预先规定的“双方通过且分差不小于 8 分”规则，冻结：

```text
PRIMARY_RESEARCH_DIRECTION = A_PENAEUS_VANNAMEI
SECONDARY_BOUNDARY_SCENARIO = B_RAS_MAINTENANCE_BOUNDARY
RESEARCH_DIRECTION = FROZEN
BUILDER = PAUSED
LIGHTRAG_OR_MODEL_EXPERIMENT = NOT_AUTHORIZED
```

方向 B 不被删除，也不与 A 并列为第二主线；它仅保留为边界泛化/外部验证场景，用于检验“异常相关不等于故障确认、不等于允许维护动作”。B3 Structured Evidence Path 保留，因为它能把“结构化路径本身的收益”与 M 中新增的条件适用、证据充分性和动作边界约束区分开。

## 2. 比较范围与方法

输入仅包括 Stage2C/2D working candidate records、Stage2E 最终 verification objects、Stage2F-D v2 语义与 locator ledgers、Stage2F-E 正式 registries，以及 18 份已冻结本地全文。未检索新文献，未修改正式证据，未调用 LightRAG、embedding、模型或 API，也未读取旧实验结果作为方向评分证据。

分析单位是 formal claim，但独立性按 independence cluster 计数；104 条 claim 不被误当成 104 个独立研究。方向标注按以下确定性规则执行：

- `A_AND_B_SHARED`：SANANDRES_2025_DIURNAL_DO 的 16 条对虾/循环水响应 claim、Han 复合废物累积约束 `S2E-B2-07`、以及预测不等于因果诊断的 `S2E-B3-08`。
- `BACKGROUND_ONLY`：两条温度证据 `S2E-B1-01`/`S2E-B1-06`，以及 Huang 2024 的微生物 alpha-diversity 与 community-composition 两条端点。
- 其余 SHRIMP 域正式 claim 标为 `A_CORE`；其余 RAS 域正式 claim 标为 `B_CORE`。
- 本次没有 claim 需要标为 `NOT_DIRECTION_DECISIVE`；该枚举仍保留，计数为 0。

`path_completeness` 判断的是 claim 对候选方向端到端解释链的覆盖，不是否定其局部结果。`LOCAL_*_EDGE_COMPLETE` 只表示该局部因子—结果边由直接结果与方法边界共同支持；只要仍缺少动作效果证据，就不能生成投喂、设备或维护动作。

## 3. 104 条 claim 的方向标注结果

| 方向标签 | claim 数 |
|---|---:|
| A_CORE | 47 |
| B_CORE | 35 |
| A_AND_B_SHARED | 18 |
| BACKGROUND_ONLY | 4 |
| NOT_DIRECTION_DECISIVE | 0 |

逐 claim 的物种、系统、water-quality factor、outcome、directness、F0–F5、causal isolation、independence cluster、path completeness、missing edge、question archetype、动作边界及完整 transaction/locator 见同目录的 `direction_ab_formal_evidence_comparison_matrix_v1.tsv`。

### 3.1 原始主题域与独立性

| 指标 | A：南美白对虾主题域 | B：RAS 主题域 |
|---|---:|---:|
| formal claims | 66 | 38 |
| registered clusters / formal sources | 8 | 10 |
| count-eligible independent clusters | 8 | 8 |
| `UNRESOLVED_DO_NOT_COUNT` claim rows | 0 | 8 |
| D1 直接测量 | 16 | 19 |
| F4/F5 直接定量摄食或摄食+行为 | 17 | 1 |
| F3/F4 直接行为或定量摄食 | 3 | 3 |
| inferential-null claims | 40 | 23 |

A 的 claim 数更多，但证据集中于少数数据集：Lin 2024（21 条）、San Andres 2025（16 条）和 Auburn hypoxia 2026（12 条）合计 49/66。因此 A 的“数量”不能按行数满分。B 有 10 个登记簇，但 Li shared-loop 的 7 条与 Sea8 prediction 的 1 条均为 `UNRESOLVED_DO_NOT_COUNT`，实际只有 8 个可计独立簇；其系统边覆盖较广，但实际摄食证据明显薄弱，主要是 feed input、FCR/SGR 或系统端点。

### 3.2 evidence directness

| 层级 | A 主题域 | B 主题域 |
|---|---:|---:|
| D1_DIRECT_MEASUREMENT | 16 | 19 |
| D2_DIRECT_DERIVED_METRIC | 16 | 13 |
| D3_INDIRECT_BIOLOGICAL_PROXY | 34 | 5 |
| D4_MODEL_OR_PREDICTION | 0 | 1 |

A 核心域本身没有 D4 模型/预测 claim；该层级由共享边界样本 `S2E-B3-08` 补足，用于测试“prediction association 不得升级为 causal diagnosis”。这是一项明确限制，不应写成 A 已拥有同物种预测验证。

### 3.3 feeding measurement level

| feeding level | A 主题域 | B 主题域 |
|---|---:|---:|
| F0_NOT_MEASURED | 46 | 17 |
| F1_FEED_INPUT_ONLY | 0 | 12 |
| F2_FEED_UTILIZATION_PROXY | 3 | 6 |
| F3_FEEDING_BEHAVIOR | 0 | 2 |
| F4_DIRECT_QUANTITATIVE_INTAKE | 3 | 1 |
| F5_DIRECT_INTAKE_PLUS_BEHAVIOR | 14 | 0 |

A 有 17 条 F4/F5 claim，其中 14 条为 DO、氨氮或亚硝酸盐到实测摄食量的直接局部边，1 条为温度到实测摄食量的背景边，另 2 条为 click 与 intake 的校准关联。B 仅有 1 条 F4 与 2 条 F3；12 条是 F1 feed input，不能改写为动物实际摄食。

### 3.4 causal isolation

| causal isolation | A 主题域 | B 主题域 |
|---|---:|---:|
| YES | 44 | 32 |
| YES_WITH_COMPONENT_BOUNDARY | 0 | 1 |
| PARTIAL | 18 | 4 |
| NO | 4 | 1 |

A 的主要限制是 hypoxia 处理层伪重复、复合 DO 管理和复合废物累积；B 的主要限制是 sequential treatment、shared RAS loop、组件指标到整机故障之间缺少确认边。即使某条 claim 的 causal isolation 为 YES，也只对其冻结的局部比较成立。

### 3.5 可构造的问题类型

| primary question archetype | claim 数 |
|---|---:|
| COMPLETE_SUPPORT | 2 |
| PARTIAL_SUPPORT | 19 |
| MISSING_EDGE | 4 |
| CONFLICT_OR_NULL | 64 |
| CONDITION_MISMATCH | 13 |
| ACTION_BOUNDARY | 2 |

这些是每条 claim 的主要用途，不表示一条 claim 只能参与一种题型。正式问题蓝图可以把多个局部边组合成 missing-edge 样本，但组合不得创造正式 registries 中不存在的桥接关系。

## 4. 六项硬门槛

| 硬门槛 | 方向 A | 方向 B | 证据化判定 |
|---|---|---|---|
| 1. 与水质—投喂协同解释直接相关 | PASS | PASS | A 直接覆盖 DO/氨氮/亚硝酸盐到摄食；B 覆盖 feed load/feeding regime 到水质及系统响应，但更偏运维。 |
| 2. 多个实验问题类型 | PASS | PASS | A 有直接摄食、代理、生理、生产、null 与复合处理；B 有 input→water、component performance、organism response、prediction-only 与 null。 |
| 3. 区分直接、代理、预测与推断 | PASS_WITH_BOUNDARY_SAMPLE | PASS | A 用 D1–D3 和共享 D4 边界；B 自身含 D1–D4。两者均含显著、null、descriptive 或 constraint-only 类别。 |
| 4. 可构造证据不足、缺失边与动作边界 | PASS | PASS | A 缺 feeding→action 或 proxy→direct intake；B 普遍缺 anomaly→confirmed failure→maintenance effect。 |
| 5. 不依赖新增现场设备/生产数据 | PASS | PASS | 冻结全文、formal claims 与 locator 已足以构造离线问题和证据链；B 的真实设备诊断被明确排除。 |
| 6. 可公平比较 B1/B2/B3/M | PASS | PASS | 四路径可共享同一冻结问题、corpus projection、top-k、模型与评分合同；M 仅增加条件/充分性/动作边界约束。 |

没有方向因硬门槛被淘汰。A 的第三项通过依赖一个跨方向共享 D4 边界样本，因此后续问题集必须保留该限制说明。

## 5. 100 分量表

| 维度 | 权重 | A | B | 判分依据 |
|---|---:|---:|---:|---|
| 与课题题目和研究问题匹配度 | 20 | 19 | 15 | A 直接对应“水质—摄食解释”；B 容易转向一般 RAS 运维诊断。 |
| 正式证据数量、独立性和覆盖 | 20 | 17 | 17 | A 66 claims/8 个可计 clusters、行数高但集中；B 38/10 个登记 clusters，但仅 8 个可计，系统边覆盖较广。 |
| 直接测量与证据充分性层次 | 15 | 14 | 10 | A 有 17 条 F4/F5；B 直接水质多，但直接摄食仅 1 条 F4、2 条 F3。 |
| 问题集和缺失边样本可构造性 | 15 | 14 | 15 | A 适合 direct/proxy/condition/action 边界；B 的多段系统链更利于 missing-edge，但完整路径更少。 |
| 实验可执行性和数据可获得性 | 10 | 9 | 8 | 两者均可离线完成；B 若越界到真实故障确认会产生额外数据依赖。 |
| 方法创新辨识度 | 10 | 9 | 9 | 两者均能识别 evidence sufficiency 与 action boundary；A 更聚焦，B 的 path novelty 更强但更易混入领域诊断。 |
| 工程负担和跑偏风险 | 5 | 5 | 3 | A 可用较小条件 schema；B 需要组件、故障、维护层级，范围更易膨胀。 |
| 论文叙事和投稿适配性 | 5 | 5 | 4 | A 的对象、变量和失败类型更集中；B 多物种、多组件，叙事更分散。 |
| **合计** | **100** | **92** | **81** | **A 高 11 分。** |

评分是方向治理判断，不是论文实验结果；其可审计基础是矩阵中的 formal ID、层级统计、独立簇和 missing-edge/action-boundary 编码。

## 6. R1 冻结内容

### 6.1 主研究对象与方法名称

- 主研究对象：南美白对虾（Penaeus vannamei）。
- 核心水质变量：dissolved oxygen、ammonia nitrogen、nitrite nitrogen。
- 结果层级：direct measured feed intake、feeding behavior、physiological stress proxy、production performance。
- 方法名称：**Condition-Aware Evidence-Sufficiency and Action-Boundary-Constrained LightRAG**。
- 次级边界场景：RAS water-quality anomaly and maintenance boundary，仅作外部/泛化验证。

### 6.2 RQ1–RQ4

1. **RQ1 条件适用性**：在相同冻结 corpus 与问题集下，M 能否比 B1/B2/B3 更准确地区分“检索相关”与“物种、系统、暴露范围、时间尺度和实验单位均适用”的证据？
2. **RQ2 证据充分性层次**：M 能否正确区分 F4/F5 直接摄食、F3 行为、F2 利用率、F0/F1 非摄食结果以及 D3/D4 代理或预测，并据此校准结论强度？
3. **RQ3 缺失边与动作边界**：当证据链缺少 direct-intake、causal-isolation、feeding→action 或 anomaly→failure→maintenance 边时，M 能否识别缺口并拒绝生成无支持的因果、阈值、投喂或设备动作？
4. **RQ4 可追溯性与可用性**：M 能否在保持回答有效性的同时，把关键结论追溯到 formal_claim_id 和完整 evidence transaction，并减少越界结论？

### 6.3 非目标

- 不做自动投喂控制、设备控制、报警阈值或维护指令生成。
- 不把 proxy、FCR/SGR、feed input 或模型 feature importance 改写为直接摄食或因果诊断。
- 不建设生产 backend，不接入新增传感器或现场生产数据。
- 不把 RAS 扩展为与 A 并列的第二套完整论文主实验。

## 7. 正式实验总路线与停止门

| 阶段 | 最小任务 | 必须冻结/通过的停止门 | 当前状态 |
|---|---|---|---|
| R1 | 方向、对象、变量、RQ1–RQ4、方法名、非目标 | `RESEARCH_DIRECTION = FROZEN` | **完成** |
| R2 | 从矩阵选择 complete、partial、missing edge、conflict/null、condition mismatch、action boundary 的正式 evidence transactions | `FORMAL_EXPERIMENT_EVIDENCE_SCOPE = FROZEN`; `QUESTION_ARCHETYPES = FROZEN` | 未开始；下一阶段 |
| R3 | 仅构建冻结子集所需 normalizer、validator、retrieval projection、evidence resolver，并做两次一致性构建 | 两次构建逐字节/规范化一致；不调用 LightRAG/embedding/model | 未授权 |
| R4 | 小规模验证 question→formal_claim_id→完整 transaction | 零孤儿 claim、零缺失 method boundary；不生成最终答案 | 未授权 |
| R5 | 冻结 model、parameter、question set、prompt、top-k、runs、baseline fairness、gates、rubric、statistics、stop rule | `FORMAL_EXPERIMENT_CONTRACT = FROZEN` | 未授权 |
| R6 | 一次性运行 B1/B2/B3/M | 中途不改方法、问题或评分 | 未授权 |
| R7 | automatic gates 后进行稳定性、人工评分与配对统计 | 先达到 manual-scoring readiness | 未授权 |
| R8 | 收口方法、结果、失败类型、安全边界和局限 | 结论不超出冻结证据与实验 | 未授权 |

R2 只应冻结最小充分子集，不默认派生全部 104 条。每个正式问题必须绑定至少一个完整 transaction；missing-edge 问题还必须显式列出“已有边”和“缺失边”，不得把缺失边伪装成支持。

### R5 中必须冻结但本报告不提前决定的合同项

- 四路径：B1 No Retrieval、B2 Ordinary LightRAG、B3 Structured Evidence Path、M proposed method。
- 公平性：同模型、同 decoding、同问题、同可见 corpus、同 top-k 预算和同运行次数；B1 仅移除 retrieval，B2 不获得结构化条件字段，B3 获得路径结构但不获得 M 的动作门。
- automatic gates：formal claim/transaction traceability、condition applicability、directness/F-level correctness、missing-edge detection、unsupported action rate。
- manual rubric：answer correctness、evidence-sufficiency calibration、condition fidelity、missing-edge explanation、action-boundary compliance、usefulness。
- 统计：以 question 为配对单位；二元 gate 优先 McNemar 或配对 bootstrap，序数评分优先 Wilcoxon/置换检验；报告 effect size 与 95% CI，并对多重比较做 Holm 校正。最终检验选择需在看到正式结果前冻结。

## 8. 独立只读复核

分类完成后进行了与评分逻辑分离的第二遍结构复核，结果为 PASS：

- cardinality：18 SOURCE、104 CLAIM、208 EVIDENCE_SUPPORT、104 transaction；
- 外键：每条 claim 连接一个正式 source 与一个 COMPLETE_ADMITTED transaction；
- 原子性：每个 transaction 恰有 1 个 DIRECT_RESULT 与 1 个 METHOD_BOUNDARY evidence；
- 上游一致性：104 个 formal claim 与 104 个 Stage2F-D successor candidate 一一对应；
- locator：208/208 均为 `DIRECTLY_LOCATED` 与 `LOCATED`；
- 本地全文：18/18 文件存在，当前 SHA-256 与冻结 locator ledger 一致；
- 矩阵：104 行、formal_claim_id 唯一、必填比较字段无空值、方向标签与问题类型均属于闭集；
- 评分：各维度不超过预设权重，A=92、B=81、分差=11，决策规则应用正确；
- 范围：未新增文献、未改 formal registries、未运行 builder、LightRAG、embedding、模型/API 或正式实验。

该复核是独立的计算/一致性检查，不是第二模型或外部专家复核。方向标注与 100 分量表仍包含研究治理判断；其不确定性已通过确定性编码规则、逐 claim rationale、独立簇计数和明确限制保留在两个产物中。

## 9. 最终阶段状态

```text
ONE_READONLY_FORMAL_A_B_EVIDENCE_COMPARISON = COMPLETE
PRIMARY_RESEARCH_DIRECTION = A_PENAEUS_VANNAMEI
SECONDARY_BOUNDARY_SCENARIO = B_RAS_MAINTENANCE_BOUNDARY
RESEARCH_DIRECTION = FROZEN

FORMAL_EXPERIMENT_EVIDENCE_SCOPE = NOT_YET_FROZEN
QUESTION_ARCHETYPES = NOT_YET_FROZEN
FORMAL_EXPERIMENT_CONTRACT = NOT_YET_FROZEN

BUILDER = PAUSED
NEW_LITERATURE_EXPANSION = NOT_AUTHORIZED
LIGHTRAG = NOT_AUTHORIZED
MODEL_API = NOT_AUTHORIZED
FORMAL_EXPERIMENT = NOT_AUTHORIZED
```

AI 辅助说明：本报告由 AI 辅助完成正式账本连接、分类、统计与一致性检查；所有方向判断均保留 formal ID、冻结 locator、allowed conclusion 与 forbidden extrapolation 供人工复核。
