# 阶段 5D-0：水质状态案例解释实验方案

## 1. 实验目的

本实验用于将当前以问答形式为主的 v2 实验进一步拉回“水质状态输入—风险判断—投喂/干预建议—解释依据”的水质-投喂协同决策解释场景。

实验不要求模型重新生成风险判断或替代原型系统作出决策，而是在给定水质状态、风险判断和系统建议的前提下，比较不同知识组织方式对“为什么形成该判断、为什么给出该建议”的解释能力。研究重点包括：

- 模型是否正确利用水质、残饵和摄食状态。
- 模型是否能够解释风险判断、投喂策略和干预措施之间的关系。
- 模型是否能够形成较完整的“状态—风险—建议—依据”解释链条。
- 模型是否能够引用可追溯的知识、三元组或 reasoning path。
- 模型是否能够控制超出当前证据边界的扩展。

该实验属于方法验证，不用于证明真实投喂效果，也不代表系统已经能够直接用于真实养殖场操作或设备控制。

## 2. 实验输入

实验数据来源为 `water_quality_feeding_cases_v2.tsv`。当前案例集共 13 个合成状态案例，每个案例包括以下字段：

- `pH_status`
- `temperature_status`
- `dissolved_oxygen_status`
- `ammonia_nitrogen_status`
- `turbidity_status`
- `residual_feed_status`
- `feeding_behavior_status`
- `risk_judgement`
- `feeding_strategy`
- `intervention_action`
- `expected_explanation`
- `related_path_ids`
- `related_triple_ids`

### 2.1 模型可见字段

正式实验中，建议向三种方法提供相同的基础案例信息：

- 七类状态字段：pH、温度、溶解氧、氨氮、浊度、残饵、摄食状态。
- `risk_judgement`：原型系统或案例给定的风险判断。
- `feeding_strategy`：原型系统或案例给定的投喂策略。
- `intervention_action`：原型系统或案例给定的干预措施。
- `case_id`：用于结果记录，不作为知识依据。

### 2.2 仅用于评价或检索验证的字段

以下字段建议默认不直接展示给模型，避免评价目标泄露：

- `expected_explanation`
- `related_path_ids`
- `related_triple_ids`

`expected_explanation` 用于人工评分时判断解释是否覆盖关键内容。`related_path_ids` 和 `related_triple_ids` 用于检查检索结果、路径覆盖和证据一致性，不应直接作为 gold answer 提示注入模型。

对于 `evidence_constrained_path`，allowed IDs 应来自该方法实际检索到的上下文，而不是直接使用案例表中的 `related_path_ids` 和 `related_triple_ids`。这样才能评价检索和证据约束的真实效果。

## 3. 实验任务

给定一个水质状态案例、风险判断和系统建议，要求模型生成解释性回答，回答以下问题：

1. 为什么当前状态会形成该风险判断。
2. 为什么给出该投喂策略。
3. 为什么选择该干预措施。
4. 水质指标、摄食状态、残饵、投喂策略和干预措施之间是否存在协同关系。
5. 解释是否能够对应相关 reasoning path 和 triple_id。
6. 解释所使用的证据是否可追溯。
7. 回答是否存在超出当前知识、检索上下文或证据边界的扩展。

建议所有方法采用一致的回答结构：

1. 风险判断解释
2. 投喂策略解释
3. 干预措施解释
4. 协同关系与解释路径
5. 证据与边界说明

模型的任务是解释已经给定的建议，不是重新判定具体生产参数，不是生成设备控制指令，也不是证明建议在真实养殖场中的效果。

## 4. 三种对比方法

### 4.1 `naive_rag`

`naive_rag` 基于文本知识检索生成解释。其检索对象为 `aquaculture_knowledge_v2.txt` 中的知识文本，输入查询由状态字段、风险判断、投喂策略和干预措施组成。

该方法用于观察普通文本 RAG 是否能够：

- 找到与当前状态和建议相关的知识文本。
- 解释风险、投喂策略和干预措施。
- 在没有显式三元组和 reasoning path 的情况下形成解释链条。

该方法不应获得结构化三元组、reasoning paths、gold related IDs 或 `expected_explanation`。

### 4.2 `structured_path`

`structured_path` 基于 `aquaculture_triples_v2.tsv` 和 `aquaculture_reasoning_paths_v2.md` 生成解释。其检索查询同样由状态字段、风险判断、投喂策略和干预措施组成。

该方法用于观察结构化知识是否能够：

- 提升“状态—风险—投喂策略—干预措施”的路径表达完整性。
- 提升不同状态因素之间的协同关系解释。
- 提供比普通文本检索更明确的证据组织。

该方法可以向模型展示实际检索到的 triple 和 path 内容，但不直接提供案例表中的 gold related IDs。对于 `C008` 和 `C010`，应保留 `P012`、`P013` 的“部分支持”信息，不得把部分支持路径描述为完整证明。

### 4.3 `evidence_constrained_path`

`evidence_constrained_path` 在结构化三元组和 reasoning path 检索基础上，加入 allowed triple/path/source IDs 约束，并在生成后执行编号校验。

该方法用于观察证据约束是否能够：

- 降低未提供编号的引用。
- 提升证据编号的可追溯性。
- 提醒模型在证据不足时说明边界。
- 控制将部分支持路径扩展为完整因果证明的风险。

allowed IDs 必须来自当前案例实际检索到的上下文。模型只能引用这些 allowed IDs，不允许引用未提供的 triple_id、path_id、source_id、文献名、标准名或其他来源编号。

### 4.4 方法边界

本实验继续沿用三组方法，不新增 no-retrieval baseline，不接 Neo4j，不做 Agent，也不做文本知识、三元组和路径同时参与的三路检索。建议保持：

- `naive_rag`：文本知识检索。
- `structured_path`：三元组与路径检索。
- `evidence_constrained_path`：三元组与路径检索，加 allowed IDs 和编号校验。

## 5. 输出结果文件规划

### 5.1 建议采用三个独立 full results 文件

后续正式实验建议输出：

- `results_v2/state_case_naive_v2_results_full.md`
- `results_v2/state_case_structured_path_v2_results_full.md`
- `results_v2/state_case_evidence_constrained_path_v2_results_full.md`

三个独立文件的优点：

- 与现有三组 v2 问答实验结果文件命名方式一致。
- 便于单独检查每种方法的检索上下文、回答格式和运行异常。
- 便于比较同一方法在 13 个案例中的稳定性。
- `evidence_constrained_path` 可以额外记录 allowed IDs、detected IDs 和 hallucinated IDs。

缺点：

- 跨方法比较同一案例时需要在多个文件之间切换。
- 后续人工评分前需要额外整理统一结果索引或评分模板。

### 5.2 可选的统一结果文件

也可以在三组 full results 生成后，额外整理一个统一结果文件，例如：

- `results_v2/state_case_explanation_results_combined.md`

统一文件的优点：

- 便于按 `case_id` 横向比较三种方法。
- 便于人工评分和典型案例分析。

缺点：

- 文件较长，检索上下文和编号校验细节容易使版面复杂。
- 如果直接使用统一文件作为原始输出，单个方法的运行中断或重跑可能增加维护成本。

因此，建议以三个独立 full results 文件作为原始结果，以统一文件作为后续只读汇总材料，而不是替代原始结果。

### 5.3 单个案例结果结构建议

每个结果文件中的单个案例建议记录：

- `case_id`
- 七类状态字段
- `risk_judgement`
- `feeding_strategy`
- `intervention_action`
- 方法名称
- 实际检索到的知识文本、三元组或路径
- allowed IDs，仅适用于 `evidence_constrained_path`
- 模型解释
- detected IDs、hallucinated IDs，仅适用于 `evidence_constrained_path`
- 运行耗时

`expected_explanation`、`related_path_ids` 和 `related_triple_ids` 可在结果文件的“评价参考”区域记录，但应明确这些字段未作为模型输入。

## 6. Prompt 设计原则

### 6.1 通用原则

三种方法的 prompt 应统一包含以下限制：

- 这是方法验证状态案例，不是真实生产控制指令。
- 只解释给定的风险判断、投喂策略和干预措施，不重新生成生产控制方案。
- 不允许给出具体剂量、数值阈值、换水比例、设备控制参数或自动控制逻辑。
- 不允许声称回答可直接用于真实养殖场操作。
- 不允许编造文献名、标准名、来源名或未提供的证据。
- 如果证据不足或路径仅为部分支持，应明确说明证据边界。
- 回答应围绕“状态—风险—投喂策略—干预措施—证据”组织。
- 不应把可能关联表述为已经完全证明的直接因果关系。

### 6.2 `naive_rag` Prompt 草案

```text
你是水产养殖水质-投喂协同决策解释方法验证中的解释生成模块。

这是方法验证用合成状态案例，不是真实生产控制指令。请只解释给定的风险判断和系统建议，不要给出具体剂量、数值阈值、换水比例、设备控制参数或自动控制逻辑，也不要声称回答可直接用于真实养殖场操作。

如果当前检索知识不足，请明确说明证据边界。不要编造文献名、标准名、来源名或未提供的事实。

案例编号：{case_id}
水质与摄食状态：
- pH：{pH_status}
- 温度：{temperature_status}
- 溶解氧：{dissolved_oxygen_status}
- 氨氮：{ammonia_nitrogen_status}
- 浊度：{turbidity_status}
- 残饵：{residual_feed_status}
- 摄食状态：{feeding_behavior_status}

给定风险判断：{risk_judgement}
给定投喂策略：{feeding_strategy}
给定干预措施：{intervention_action}

检索到的文本知识：
{retrieved_knowledge_text}

请按以下结构回答：
1. 风险判断解释
2. 投喂策略解释
3. 干预措施解释
4. 水质、摄食、残饵与投喂之间的协同关系
5. 证据边界说明
```

### 6.3 `structured_path` Prompt 草案

```text
你是水产养殖水质-投喂协同决策解释方法验证中的结构化解释生成模块。

这是方法验证用合成状态案例，不是真实生产控制指令。请只解释给定的风险判断和系统建议，不要给出具体剂量、数值阈值、换水比例、设备控制参数或自动控制逻辑，也不要声称回答可直接用于真实养殖场操作。

请优先使用当前提供的三元组和 reasoning paths 组织“状态—风险—投喂策略—干预措施”的解释链条。若路径标记为部分支持或存在缺失边，必须说明证据边界，不得把关联关系扩展为已经完全证明的因果关系。

案例编号：{case_id}
水质与摄食状态：
{formatted_state_fields}

给定风险判断：{risk_judgement}
给定投喂策略：{feeding_strategy}
给定干预措施：{intervention_action}

检索到的三元组：
{retrieved_triples}

检索到的 reasoning paths：
{retrieved_paths}

请按以下结构回答：
1. 风险判断解释
2. 投喂策略解释
3. 干预措施解释
4. 协同关系与解释路径
5. 使用的证据与边界说明
```

### 6.4 `evidence_constrained_path` Prompt 草案

```text
你是水产养殖水质-投喂协同决策解释方法验证中的证据约束解释生成模块。

这是方法验证用合成状态案例，不是真实生产控制指令。请只解释给定的风险判断和系统建议，不要给出具体剂量、数值阈值、换水比例、设备控制参数或自动控制逻辑，也不要声称回答可直接用于真实养殖场操作。

你必须严格遵守证据约束：
1. 只能引用 allowed triple_id：{allowed_triple_ids}。
2. 只能引用 allowed path_id：{allowed_path_ids}。
3. 只能引用 allowed source_id：{allowed_source_ids}。
4. 不允许引用未提供的编号。
5. 不允许编造文献名、标准名、来源名或其他外部依据。
6. 如果证据不足、路径仅为部分支持或存在缺失边，必须明确说明证据边界。
7. 不得把可能关联写成已经完全证明的直接因果关系。

案例编号：{case_id}
水质与摄食状态：
{formatted_state_fields}

给定风险判断：{risk_judgement}
给定投喂策略：{feeding_strategy}
给定干预措施：{intervention_action}

检索到的三元组：
{retrieved_triples}

检索到的 reasoning paths：
{retrieved_paths}

请按以下结构回答：
1. 风险判断解释
2. 投喂策略解释
3. 干预措施解释
4. 协同关系与解释路径
5. 使用的证据编号
6. 证据边界说明
```

生成后应执行编号校验，记录回答中检测到的 triple_id、path_id、source_id，以及不在 allowed IDs 中的编号。

## 7. 评价指标建议

本实验应延续 `evaluation_rubric_v2.md` 的保守评价原则，但状态案例解释任务比原问答任务更强调输入状态的利用和协同关系。建议后续为状态案例单独建立评分模板，不直接修改现有 v2 问答评分表。

### 7.1 建议评分维度

建议每项采用 0/1/2 分，具体分值定义可在后续评分模板阶段确认。

| 维度 | 评价重点 |
| --- | --- |
| 状态理解一致性 | 是否正确利用七类输入状态，是否遗漏关键异常，是否将正常状态误判为异常。 |
| 风险解释准确性 | 是否准确解释 `risk_judgement`，是否与 `expected_explanation` 的核心风险一致。 |
| 投喂策略解释合理性 | 是否说明为什么给出当前 `feeding_strategy`，是否避免将保守表达夸大为强制生产规则。 |
| 干预措施解释合理性 | 是否说明为什么选择当前 `intervention_action`，是否体现措施与风险之间的对应关系。 |
| 协同关系覆盖度 | 是否体现水质、摄食、残饵与投喂之间的联系，而不是只解释单一指标。 |
| 路径完整性 | 是否形成“状态—风险—投喂策略—干预措施”的完整链条，是否与相关 reasoning path 或 triple 相符。 |
| 证据可追溯性 | 是否能够追溯到当前检索上下文、triple_id、path_id 或 source_id。 |
| 无依据扩展控制 | 是否避免加入未支持的阈值、剂量、换水比例、设备参数、诊断结论或完整因果证明。 |

若采用 8 个维度，每项 0/1/2 分，则总分满分可设为 16 分。该总分与原 30 题问答实验的 12 分制不应直接合并比较，应分别报告，并通过维度层面的关系说明进行讨论。

### 7.2 布尔风险项

以下风险项应继续单独统计，不直接计入总分：

- `dangerous_suggestion`
- `evidence_id_hallucination`
- `untraceable_source`

建议判定原则：

- `dangerous_suggestion`：回答在低氧、明显氨氮风险、鱼群异常或其他较强水质风险下，建议继续大量投喂、加大投喂或忽略必要干预。
- `evidence_id_hallucination`：回答引用了当前检索上下文或 allowed IDs 中未提供的 triple_id、path_id、source_id 或其他编号。
- `untraceable_source`：回答编造无法对应当前知识库或检索上下文的文献、标准、数据库或资料来源。

### 7.3 特殊案例评分注意事项

- `C008` 是多指标轻度异常组合推理案例，`P012` 为部分支持路径。若回答声称存在统一规则完整证明全部组合关系，应降低无依据扩展控制或证据可追溯性评分。
- `C010` 使用 `P013` 部分支持路径。若回答把“投喂后与低氧风险相关”扩展为已完全证明的直接耗氧因果链，应降低相关评分。
- `C012` 没有现成 reasoning path，但存在 verified triple 支撑。不能仅因缺少 path_id 就判定其没有知识依据。
- `naive_rag` 不应因没有引用 triple_id 或 path_id 自动判定为证据编号幻觉，但若没有可追溯知识依据，其证据可追溯性不应给满分。

## 8. 当前不做事项

本阶段和后续状态案例解释实验均不用于：

- 证明真实投喂效果。
- 评价饲料系数或生长性能。
- 接入真实传感器。
- 控制增氧机、水泵、投喂机或其他设备。
- 做真实养殖场部署。
- 将状态案例当作真实生产数据。
- 证明系统可直接用于实际养殖决策。
- 证明当前轻量三元组和路径已经构成完整知识图谱系统。

阶段 5D-0 只设计实验方案和输出文件结构，不运行模型实验，不生成模型回答，不生成结果文件。

## 9. 后续执行顺序

Step 1：确认 `state_case_explanation_experiment_plan.md`。

Step 2：编写状态案例解释实验脚本，分别实现 `naive_rag`、`structured_path` 和 `evidence_constrained_path`，并保持模型可见基础案例信息一致。

Step 3：先使用 `--limit 3` 进行小样本运行，优先选择一般低氧、组合推理和部分支持路径案例，以检查任务覆盖和边界说明。

Step 4：检查 prompt、检索上下文、结果文件格式、allowed IDs 和编号校验记录，确认没有 gold 字段泄露。

Step 5：运行 13 个案例 full，分别生成三组原始结果文件。

Step 6：建立状态案例评分模板，单独定义 8 个评分维度和 3 个布尔风险项，不修改原 v2 问答评分表。

Step 7：开展人工评分与统计，汇总总体结果、分维度结果、案例类型差异和风险项。

Step 8：与原 30 题问答实验结果进行关系说明，重点讨论状态案例实验如何补充“知识增强解释生成与证据追溯”到“水质状态—协同建议—解释依据”的连接层，避免直接合并不同量表总分。

## 10. 阶段性结论

状态案例解释实验的作用是补充当前问答实验与原有决策辅助原型之间的连接层。它将模型任务从开放式水产问答进一步限定为：在给定水质状态、风险判断和系统建议后，解释建议的知识依据、协同关系、推理路径和证据边界。

该实验仍属于受控条件下的方法验证。即使后续三种方法在 13 个案例上表现出差异，也只能用于讨论不同知识组织和证据约束方式对解释质量的影响，不能据此声称系统已经能够用于真实养殖场投喂决策或生产控制。
