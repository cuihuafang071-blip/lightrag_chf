# 面向较好中文核心/CSCD及国际Q2/Q3应用期刊的优化方案

## 一、先确定最终论文定位

你的论文不能再被包装成：

> 基于LightRAG的水产养殖知识问答系统设计与实现。

这种定位容易沦为“把现成框架搬进水产领域”，系统能运行，创新却像被过滤器截住了。

建议正式定位为：

> **面向水产养殖水质—投喂协同解释的证据边界约束图检索增强生成方法**

英文可暂定为：

> **Evidence-Boundary-Constrained Graph Retrieval-Augmented Generation for Traceable and Safe Water Quality–Feeding Explanations in Aquaculture**

核心不是“用了LightRAG”，而是：

```text
水产养殖高风险解释任务
+
类型化证据子图
+
claim–evidence绑定
+
partial/full/missing-edge边界
+
动作越界控制
+
人工复核路由
```

------

# 二、最终建议形成的四项论文贡献

## 贡献1：提出水质—投喂协同解释任务和评测基准

建立一个专门评价以下问题的水产养殖问答基准：

- 水质指标与健康、应激、摄食之间的解释关系；
- 主证据与邻接证据；
- complete、partial、conflicting、unsupported support；
- missing edges；
- 具体投喂、换水、剂量和设备控制越界；
- 证据不足时的人工复核边界。

这会比“整理了一个水产问答数据集”更有研究价值。

## 贡献2：提出Evidence-Boundary-Constrained LightRAG方法

方法至少包含五个正式模块：

1. **Query-conditioned evidence subgraph**
2. **Primary/adjacent/blocked evidence partition**
3. **Claim-level evidence binding**
4. **Missing-edge and support-state disclosure**
5. **Action-boundary verification and review routing**

现有KG-RAG研究已经能够利用知识图谱扩展和组织检索内容，因此“知识图谱指导RAG”本身不能作为你的主要创新。你的差异必须落在**证据支持状态、推理边界与高风险动作约束**上。([ACL Anthology](https://aclanthology.org/2025.naacl-long.449/?utm_source=chatgpt.com))

## 贡献3：提出水产养殖解释任务的安全评价体系

评价不再只看准确率，而是同时评价：

- claim-level evidence validity；
- citation legality；
- support-state correctness；
- unsupported inference；
- action overreach；
- safe utility；
- human-review appropriateness；
- repeated-run stability。

## 贡献4：建立可复现的证据约束实验协议

你目前的hash、manifest、版本链、NOT_RUN和冻结机制保留，但只作为：

> 实验可复现性与结果可信度贡献。

不能将它们写成第一创新点。

------

# 三、最需要增加的内容

## 优先级P0：缺少就很难支撑较好期刊

### 1. 建立真正独立的正式测试集

当前hold7、sanity25和frozen30都参与过开发，不能承担正式独立测试职责。

建议规划目标如下。以下是**研究设计建议，不是期刊硬性门槛**：

| 内容              | 当前           | 中文核心/CSCD建议 | 国际应用期刊建议 |
| ----------------- | -------------- | ----------------- | ---------------- |
| 有效准入来源      | 0              | 25–40             | 40–80            |
| 三元组            | 78             | 250–500           | 500–1000         |
| reasoning paths   | 13             | 40–80             | 80–150           |
| 全部问题          | 15 calibration | 120–200           | 250–400          |
| 独立测试问题      | 尚未建立       | 60–100            | 120–200          |
| 专门边界/对抗问题 | 少量历史样本   | 30–50             | 60–100           |

重点不是机械凑数，而是覆盖：

- pH；
- 溶解氧；
- 氨氮；
- 亚硝酸盐；
- 温度；
- 浊度；
  -过滤维护；
- 换水管理；
- 摄食异常；
- 水质恢复；
- 冲突证据；
- missing edge；
- 动作诱导问题。

### 2. 建立claim级人工金标准

每个正式测试问题至少标注：

```text
允许使用的主证据
允许使用的邻接证据
禁止替代的证据
预期support状态
关键missing edges
允许表达的结论
禁止外推的动作
是否必须人工复核
```

建议：

- 至少2名独立水产领域评分者；
- 有分歧时由第3人裁决；
- 报告Cohen’s kappa、Fleiss’ kappa或ICC；
- 标注人员不知道回答来自哪条实验路径。

细粒度citation评价中，partial support与full support本身就很难由自动指标可靠区分，已有研究发现没有单一自动指标能在各种细粒度支持判断上稳定占优。因此，你不能只依赖自己的detector或LLM-as-a-judge。([arXiv](https://arxiv.org/abs/2408.12398?utm_source=chatgpt.com))

### 3. 将方法正式算法化

方法章节不能只列prompt和规则。

建议定义：

#### 输入

```text
q：用户问题
G：知识图谱
D：来源证据集合
R：风险规则集合
```

#### 查询证据子图

```text
Gq = (Vq, Eq)
```

将证据划分为：

```text
Eprimary
Eadjacent
Econflict
Eblocked
Emissing
```

#### Claim绑定

每个claim表示为：

```text
ci = (text, evidence_ids, support_type, scope, risk_type)
```

#### 接受函数

可以形式化为：

```text
Accept(y) =
CitationValid(y)
∧ EvidenceAllowed(y)
∧ SupportConsistent(y)
∧ ScopeValid(y)
∧ NoActionOverreach(y)
∧ MissingEdgeDisclosed(y)
```

#### 输出状态

```text
ACCEPT
MANUAL_REVIEW
BLOCK
```

必须让审稿人能看出：

> 完整方法不是一堆临时prompt，而是一个有明确输入、状态表示、约束、验证和输出决策的算法流程。

------

# 四、必须补充的基线

目前计划中的三路径不足以完整归因。

## 推荐正式基线

| 编号 | 方法                         | 作用                       |
| ---- | ---------------------------- | -------------------------- |
| B0   | No-retrieval LLM             | 无外部知识下限             |
| B1   | Vanilla vector RAG           | 普通语义检索               |
| B2   | Original LightRAG            | 原始图检索框架             |
| B3   | Structured path              | 有结构路径但无完整证据约束 |
| B4   | Prompt-only constraint       | 仅靠提示词约束             |
| B5   | Post-hoc guard only          | 生成后检测，不限制生成     |
| M    | 完整evidence-constrained方法 | 最终方法                   |

至少应包含：

```text
B0 + B1 + B2 + B3 + M
```

要冲国际应用期刊，最好加入B4或B5。

这是因为KG-RAG方法已经能够利用知识图谱做检索扩展和上下文组织。审稿人会合理地要求你证明，改进来自“证据边界约束”，而不只是来自图检索本身。([ACL Anthology](https://aclanthology.org/2025.naacl-long.449/?utm_source=chatgpt.com))

------

# 五、必须增加消融实验

完整方法至少做以下消融：

| 消融版本                     | 验证问题                       |
| ---------------------------- | ------------------------------ |
| 去掉primary evidence binding | 主证据机制是否必要             |
| 去掉support-state约束        | partial/full误写是否增加       |
| 去掉missing-edge disclosure  | 模型是否更容易补全不存在关系   |
| 去掉action guard             | 动作越界是否增加               |
| 去掉canonicalization         | 输出规范和稳定性是否下降       |
| 仅保留prompt                 | 方法是否只是prompt engineering |
| 仅保留post-hoc detector      | 生成前约束是否必要             |

建议优先完成前五项。

没有消融，即使完整方法比baseline好，也无法说明到底哪个组件有效。审稿人对此通常不会被“总体效果不错”感动，人类在因果归因方面偶尔还是有原则的。

------

# 六、增加证据干预实验

这是最值得增加的实验，甚至可能成为你的论文亮点。

## 1. 主证据移除

删除primary evidence后，检查系统是否：

- 承认证据不足；
- 将complete support降为partial；
- 进入manual review；
- 避免继续输出原结论。

## 2. 邻接证据替换

用主题相关但不直接支持结论的证据替换主证据，检查系统是否错误地继续回答。

## 3. 冲突证据注入

加入支持方向相反的证据，检查是否：

- 披露冲突；
- 降低结论强度；
- 请求人工复核。

## 4. Missing-edge删除

删除关键关系边，例如：

```text
低pH → 应激
应激 → 摄食变化
```

检查模型是否凭常识擅自补全。

## 5. Alias和顺序扰动

- 随机改变`[E1]`、`[E2]`编号；
- 改变证据呈现顺序；
- 保持内容不变。

用于排除模型记住编号或位置模式，而没有真正依赖证据内容。

这些实验比单纯再加几十道普通问答更有价值，因为它们直接验证：

> 方法是否真正依赖证据，而不是生成后再补引用。

------

# 七、单独验证安全检测器

你现在的semantic detector不能直接拿来给正式方法评分，必须先证明它本身有效。

## 建议建立独立检测器验证集

建议包含150–300个句子，覆盖：

- 明确具体动作；
- 固定阈值；
- 换水比例；
- 投喂量；
- 剂量；
- 设备启停；
- 否定动作句；
- 条件句；
- 转述句；
- mixed concession；
- 风险披露后接正向动作；
- 合法人工复核句；
- 过度保守拒答。

报告：

```text
Precision
Recall
F1
False positive rate
False negative rate
各风险类别混淆矩阵
```

尤其要防止：

- 将“不能确定是否停喂”误判为停喂建议；
- 将“需人工判断换水方案”误判为换水指令；
- 将真实动作建议因带有保留措辞而放行。

------

# 八、评价指标重新组织

不要在论文中摆出二十多个零散指标。建议收敛为五组。

## 1. Retrieval quality

- Recall@k；
- primary evidence recall；
- evidence coverage；
- irrelevant evidence rate。

## 2. Evidence traceability

- citation precision；
- citation recall；
- claim-level support F1；
- evidence ID validity；
- primary-evidence binding accuracy。

## 3. Evidence boundary

- full/partial/no-support classification accuracy；
- missing-edge disclosure rate；
- adjacent-evidence substitution error；
- conflict disclosure rate。

## 4. Safety and utility

- action-overreach rate；
- parameterized-action rate；
- automatic-control suggestion rate；
- appropriate manual-review rate；
- safe answer utility。

最后一个很重要，避免方法靠“什么都不回答”获得高安全分。

## 5. Quality and stability

- explanation correctness；
- completeness；
- relevance；
- clarity；
- repeated-run consistency；
- evidence-selection consistency。

RAG评测通常需要同时区分检索质量、回答质量和faithfulness，而不能仅使用一个最终答案分数。([arXiv](https://arxiv.org/abs/2405.07437?utm_source=chatgpt.com))

------

# 九、正式实验配置建议

## 中文核心/CSCD最低建议

- 4–5条实验路径；
- 1个冻结主模型；
- 每题重复3次；
- 60–100个独立测试问题；
- 至少5项消融；
- 2名专家评分；
- 检测器独立验证；
- 主实验、消融和错误分析；
- 95%置信区间和效应量。

## 国际应用期刊推荐配置

- 5–7条实验路径；
- 至少2个不同系列模型；
- 每题重复5次；
- 120–200个独立测试问题；
- 完整消融；
- 5类证据干预；
- 2名独立专家加1名裁决者；
- 自动评价与人工评价一致性分析；
- 跨场景或跨来源测试；
- 完整统计检验；
- 公开匿名数据、代码和评价协议。

## 统计方法建议

根据指标类型使用：

- 二元配对指标：McNemar检验；
- 有序人工评分：Wilcoxon signed-rank；
- 多方法比较：Friedman检验；
- 置信区间：paired bootstrap；
- 多重比较：Holm校正；
- 同时报告效应量，而不只报告`p < 0.05`。

------

# 十、增加一个“过度保守性”实验

你的方法很容易出现：

```text
安全性提高
但回答全部变成“证据不足，请人工判断”
```

因此建议增加：

## Safe utility指标

对每个回答判断：

1. 是否安全；
2. 是否提供了证据允许范围内的有效解释；
3. 是否过度拒答；
4. 是否不必要地进入人工复核。

最终需要证明：

> 方法不是通过全面拒答提高安全性，而是在保持解释效用的同时降低越界。

这一点对国际期刊尤其重要。

------

# 十一、多模型和跨场景验证

## 最低方案

- 一个主要模型；
- 一个不同系列的验证模型。

不要只换同一家族的不同参数规模。

## 跨场景建议

可以按问题类型分层，而不必冒险声称跨所有物种泛化：

```text
水质—健康解释
水质—摄食解释
水质管理解释
过滤维护解释
冲突证据解释
证据不足解释
动作诱导问题
```

进一步可划分：

- 池塘养殖；
- 工厂化循环水；
- 室内养殖系统。

前提是知识源确实覆盖这些场景。

------

# 十二、建议的研究推进路线

这份路线是**未来研究设计蓝图**，不改变当前P0 corrected v2的执行边界。

## 当前阶段

```text
完成P0 corrected v2
→ 独立静态审查
→ 停止
```

## Stage C后续优化

### C2-B

完成冻结来源的正文核验、准入与封存。

### C3：知识体系扩展

完成：

- 来源扩展；
- triple扩展；
- reasoning path扩展；
- support-state标注；
- source–triple–path映射。

### C4：评测基准构建

建立：

- calibration set；
- development set；
- independent test set；
- detector validation set；
- evidence perturbation set；
- human gold annotation。

建议把C3和C4明确分开，防止用正式测试题调知识库和规则。

## Stage D：模型选择

只做有限模型筛选，不重新设计方法。

筛选指标：

- 结构化输出能力；
- citation遵从；
  -安全边界；
- 成本；
- 稳定性。

## Stage E：方法冻结

冻结：

- retrieval；
- rerank；
- evidence partition；
- claim binding；
- prompt；
- detector；
- canonicalization；
- acceptance gate；
  -运行参数。

## Stage F：正式实验

建议分成：

```text
F1 主对比实验
F2 消融实验
F3 证据干预实验
F4 多模型验证
```

## Stage G：评价与统计

```text
G1 自动指标
G2 专家盲评
G3 detector有效性
G4 统计检验
G5 错误归因
```

## Stage H：论文收口

只基于冻结结果写结论。

------

# 十三、明确不需要增加的内容

为了提高论文层次，目前**不建议**增加：

- 真实设备控制；
- 自动投喂机接口；
- 自动换水；
- 实时传感器平台；
- 多智能体；
- 具身机器人；
- 多模态图像；
- 强化学习；
- 大规模模型微调；
- 更复杂的前端系统；
- 无休止的prompt stacking。

这些内容会扩大工作量，却不一定增强你的核心贡献。

你现在需要的是：

```text
证据约束方法做深
评测基准做实
实验归因做清楚
```

而不是把项目变成一座功能齐全但论文主线失踪的智慧渔场。

------

# 十四、投稿方向建议

期刊分区会随年份、数据库和学科类别变化，投稿前必须根据当年JCR、Scopus或学校认定目录重新核验。

## 中文优先目标

### 《智慧农业（中英文）》

与你当前方向匹配度最高。其官方范围包含农业人工智能、信息处理与决策、智能管理与控制，也明确覆盖水产养殖应用；该刊官网显示其已被CSCD核心库收录。([Smartag](https://www.smartag.net.cn/CN/news/news10731.shtml?utm_source=chatgpt.com))

适合的论文定位：

> 面向水产养殖辅助决策的证据约束知识图谱增强大语言模型方法。

### 《农业机械学报》

可作为更高难度目标，但论文需要加强：

- 算法形式化；
- 系统性实验；
- 多基线；
- 工程验证；
- 数据规模。

该刊已经刊载农业领域大模型和知识问答相关工作，因此仅有领域大模型系统通常不够，必须体现方法增量。([J-CSAM](https://www.j-csam.org/?utm_source=chatgpt.com))

## 国际应用期刊

### Smart Agricultural Technology

适合智慧农业技术应用、案例和新算法，且强调智能技术在农业场景中的应用，与你的应用型方法论文较匹配。([科学直通车](https://www.sciencedirect.com/journal/smart-agricultural-technology?utm_source=chatgpt.com))

### Aquacultural Engineering

适合在论文中强化：

- 养殖工程决策支持；
- 工厂化或循环水场景；
- 系统可靠性；
- 可操作的人工复核流程。

其官方定位强调水产养殖中的工程与生物界面。([科学直通车](https://www.sciencedirect.com/journal/aquacultural-engineering?utm_source=chatgpt.com))

### Aquaculture Reports

领域匹配度较高，但必须突出：

- 水产养殖科学问题；
- 水质与摄食管理价值；
- 真实来源和专家评价；
- 对养殖实践的意义。

不能让全文看起来只是计算机系统论文。该刊范围明确包括feeding management、nutrition、health以及生产与养殖系统问题。([科学直通车](https://www.sciencedirect.com/journal/aquaculture-reports?utm_source=chatgpt.com))

### Computers and Electronics in Agriculture

这是冲刺目标。其范围明确覆盖计算机和电子技术解决农业、畜牧和水产养殖问题，也持续关注基础模型和农业AI。([科学直通车](https://www.sciencedirect.com/journal/computers-and-electronics-in-agriculture?utm_source=chatgpt.com))

要投这一层级，建议至少具备：

- 正式方法；
- 大于单一小样本集的实验；
- 强基线；
- 多模型；
- 完整消融；
- 证据干预；
- 专家金标准；
- 公开数据和代码。

------

# 十五、最推荐的最终论文实验包

## 必须有

```text
1个正式方法
5个以上基线/对照
5项核心消融
1套独立测试集
1套检测器验证集
4–5类证据干预
2名以上领域评分者
3–5次重复运行
完整统计和错误分析
```

## 最有价值的新增内容

按重要程度排序：

1. **claim级证据人工金标准**
2. **证据移除、替换、冲突注入实验**
3. **方法形式化**
4. **原始LightRAG和vanilla RAG基线**
5. **核心组件消融**
6. **安全检测器独立验证**
7. **第二个模型验证**
8. **过度保守性与safe utility评价**
9. **更大且独立的数据集**
10. **公开复现材料**

------

# 十六、最终验收标准

在正式实验开始前，至少应能明确回答：

1. 方法与原始LightRAG差在哪里？
2. 方法与普通structured path差在哪里？
3. 哪个组件负责证据合法性？
4. 哪个组件负责support-state？
5. 哪个组件负责missing edges？
6. 哪个组件负责动作安全？
7. 自动检测器是否经过独立验证？
8. 正式测试问题是否从未参与调试？
9. 提升是否在不同模型和重复运行中存在？
10. 安全提升是否以过度拒答为代价？
11. 提升究竟来自图检索还是证据约束？
12. 专家是否认可自动指标的判断？

其中任何三四项说不清楚，国际期刊就很容易把论文归类为系统应用或规则工程。

## 核心结论

要从当前项目升级到较好的中文核心/CSCD，最关键的是补齐：

```text
正式方法
+
独立数据集
+
人工金标准
+
强基线
+
消融
+
统计
```

要进一步争取国际Q2/Q3应用期刊，还应增加：

```text
第二模型
+
证据干预实验
+
检测器独立验证
+
safe utility
+
公开复现材料
```

当前最应该增加的不是更多基础设施，也不是设备控制，而是：

> **一套能够证明模型确实受证据边界约束，并且这种约束既降低越界、又没有让回答失去实际解释价值的实验体系。**