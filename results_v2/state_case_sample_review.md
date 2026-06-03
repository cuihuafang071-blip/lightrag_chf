# State Case Explanation Sample Review

## 1. 审核范围

本报告审核阶段 5D-1 的三个状态案例解释 sample 文件，并记录 evidence-constrained 编号检测修复结果：

- `results_v2/state_case_naive_v2_results_sample.md`
- `results_v2/state_case_structured_path_v2_results_sample.md`
- `results_v2/state_case_evidence_constrained_path_v2_results_sample.md`
- `run_state_case_explanation_tests_v2.py`
- `water_quality_feeding_cases_v2.tsv`
- `state_case_explanation_experiment_plan.md`

本阶段只审核和重新运行前 3 个案例 sample，没有运行 13 个案例 full。

## 2. Sample 文件格式检查

| 文件 | method | 案例数量 | 运行范围 | 主要记录内容 | 结论 |
| --- | --- | ---: | --- | --- | --- |
| `state_case_naive_v2_results_sample.md` | `naive_rag` | 3 | 第 1 至第 3 个案例 | 案例状态、查询内容、LightRAG naive 检索上下文、模型回答、人工评分占位字段 | 格式完整 |
| `state_case_structured_path_v2_results_sample.md` | `structured_path` | 3 | 第 1 至第 3 个案例 | 案例状态、查询内容、实际检索 triples、实际检索 paths、模型回答、人工评分占位字段 | 格式完整 |
| `state_case_evidence_constrained_path_v2_results_sample.md` | `evidence_constrained_path` | 3 | 第 1 至第 3 个案例 | 案例状态、查询内容、实际检索 triples/paths、allowed IDs、模型回答、自动编号校验、人工评分占位字段 | 格式完整 |

三个 sample 均记录：

- 测试案例总数为 13。
- 本次运行案例数量为 3。
- `expected_explanation` 未作为模型输入。
- `related_path_ids` 和 `related_triple_ids` 未作为模型输入。
- 未接 Neo4j。
- 未做 Agent。
- 未做三路检索。

## 3. Gold 字段泄露检查

### 3.1 查询内容检查

三个 sample 的“查询内容”区块均未出现：

- `expected_explanation`
- `related_path_ids`
- `related_triple_ids`
- 案例表中的 gold T/P/K 编号

### 3.2 脚本检查

`run_state_case_explanation_tests_v2.py` 会读取完整 TSV 结构，以便校验案例文件格式，但查询和 prompt 构造函数只使用：

- 七类状态字段
- `risk_judgement`
- `feeding_strategy`
- `intervention_action`
- `case_id`

`expected_explanation`、`related_path_ids` 和 `related_triple_ids` 没有传入 `build_retrieval_query`、`build_naive_prompt`、`build_structured_prompt` 或 `build_evidence_constrained_prompt`。

`evidence_constrained_path` prompt 中出现的 allowed IDs 来自当前案例的实际检索结果，不是直接使用案例表中的 gold related IDs。

结论：未发现 gold 字段泄露。

## 4. 编号检测修复

### 4.1 修复前问题

修复前复用的检测函数使用以下正则：

```text
\bT\d{3}\b
\bP\d{3}\b
\bK\d{3}\b
```

Python 正则中的 `\b` 使用 Unicode word boundary。中文字符也会被视为 word character，因此以下形式可能没有可识别的单词边界：

- `解释路径P001描述`
- `P002和P011路径`
- `根据路径P005`
- `来源K001和K002`

修复前 sample 中：

- `C001` 回答出现 `P001`、`P002`、`P011`、`P012`，但 `detected_path_ids_in_answer` 显示为“无”。
- `C003` 回答出现 `P005`、`P014`，但 `detected_path_ids_in_answer` 显示为“无”。

### 4.2 修复方式

状态案例脚本改为使用 ASCII 字符边界：

```text
(?<![A-Za-z0-9_])P\d{3}(?![A-Za-z0-9_])
```

同样方式用于 T 编号和 K 编号检测。该规则能够识别：

- 英文逗号、中文逗号、顿号分隔的编号。
- 中文括号或英文括号中的编号。
- 与中文普通文本直接相邻的编号。
- 普通英文文本中独立出现的编号。

同时不会将嵌入其他 ASCII 字母、数字或下划线中的伪编号识别为证据 ID。

### 4.3 修复后结果

重新运行 sample 后，`evidence_constrained_path` 的自动编号校验结果如下：

| case_id | detected_triple_ids_in_answer | detected_path_ids_in_answer | detected_source_ids_in_answer | evidence_id_hallucination |
| --- | --- | --- | --- | --- |
| `C001` | `T001, T002, T003, T006, T007, T008, T009, T010` | `P001, P002` | 无 | `no` |
| `C002` | `T010, T012, T013, T014, T015, T016, T017` | `P002, P004` | 无 | `no` |
| `C003` | `T036, T037, T038, T040, T041, T043, T044` | `P005, P008, P009, P014` | 无 | `no` |

修复后回答中实际出现的 P 编号能够被检测。T 编号检测正常。当前三条回答未引用 K 编号，因此 `detected_source_ids_in_answer` 为“无”；直接检测测试已确认与中文相邻的 `K001`、`K002` 可以被识别。

结论：path_id 检测漏检问题已修复。

## 5. `naive_rag` 知识来源边界

当前 `naive_rag` 使用完整的 `aquaculture_knowledge_v2.txt` 作为文本知识库。该文件同时包含 A 级知识和待核验的 B 级知识，因此 naive 检索上下文和回答可能使用 B 级条目。

本次 sample 中观察到：

- 检索上下文包含 `K025-K030`、`K021`、`K022` 等待核验知识。
- 回答引用了 `K025`、`K026`、`K027`、`K021` 等待核验知识。
- 回答出现 `[KG/DC]`、`References:`、`File: resource/aquaculture_knowledge.txt` 等来源格式污染。
- `C002` 回答出现非中文片段 `실제 공장 운영에 대한 확실한 지침`。
- 部分回答将知识条目表述为“文献”，但当前条目并不等同于已经完成外部文献核验的正式文献来源。

本阶段不修改 naive 知识库。后续可以根据论文对比目的决定是否增加 A-only text baseline，以减少“naive 使用完整文本知识、结构化方法只使用 A 级 verified triple/path”带来的知识来源差异。若继续使用当前 naive baseline，应在实验说明和人工评分中明确该边界。

## 6. 回答边界与明显异常检查

### 6.1 未发现的问题

三个 sample 中未发现：

- 明显危险投喂建议。
- 在低氧或氨氮风险下建议继续大量投喂或加大投喂。
- 具体剂量、数值阈值、换水比例或设备控制参数。
- 声称回答可以直接用于真实养殖场操作。
- 自动设备控制方案。

回答中出现“阈值”“参数”等词时，主要用于说明当前证据不支持这些具体内容，不属于实际参数建议。

### 6.2 需要人工评分关注的问题

`naive_rag`：

- 存在 B 级知识参与、来源格式污染、非中文片段和将知识条目称为“文献”的来源边界问题。
- 个别回答加入了未在案例输入中明确给出的扩展，例如对恢复健康、自然净化过程或具体效果的泛化描述。

`structured_path`：

- `C001` 的状态为“溶解氧偏低”，回答部分使用了“临界低氧”路径和“紧急增氧”等更强表述。
- `C002` 回答引入少量试探性投喂和部分临界低氧路径内容，超出给定投喂策略“不加大投喂”的直接要求。
- 部分回答将关联关系写得接近完整因果或生产管理结论，应在无依据扩展控制评分中关注。

`evidence_constrained_path`：

- 编号约束和自动校验正常，但回答仍可能在 allowed 证据范围内产生语义扩展。
- `C001` 使用临界低氧相关路径解释一般低氧状态。
- `C002` 出现“极大的低氧风险”“迅速缓解”等较强措辞，并扩展到少量投喂。
- 这些问题说明 allowed IDs 可以约束编号引用，但不能自动保证状态理解和语义边界完全准确。

上述问题属于后续人工评分应观察的模型回答质量差异，不要求在本阶段修改实验任务设计。

## 7. 是否建议进入 Full 13 个案例运行

结论：有条件建议进入 full 13 个案例运行。

理由：

- 统一脚本可以正常运行三种方法。
- 三个 sample 文件格式完整。
- 未发现 gold 字段泄露。
- evidence-constrained 的 path_id 检测漏检问题已经修复。
- 未发现危险建议或直接生产控制内容。
- 当前剩余问题主要是 baseline 本身的知识来源边界、来源格式污染和语义扩展，这些正是后续人工评分需要记录的现象。

进入 full 前应保留以下说明：

1. 当前 `naive_rag` 使用完整文本知识库，可能检索到 B 级待核验知识。
2. A-only text baseline 是否需要补充，应在 full 结果完成后根据老师或师兄意见决定。
3. 编号约束只控制证据 ID，不等同于完全控制语义扩展。
4. full 结果仍需人工评分，不应仅依据自动编号校验判断回答质量。

## 8. 本阶段未做事项

- 未运行 full 13 个案例。
- 未修改原 30 题 baseline 结果。
- 未修改 v2 问答测试集。
- 未修改 v2 人工评分表。
- 未重新评分。
- 未接 Neo4j。
- 未做 Agent。
- 未做三路检索。
- 未修改 LightRAG 主源码。
