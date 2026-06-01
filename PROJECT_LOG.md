# PROJECT LOG

本日志记录当前 LightRAG 水产养殖水质-投喂协同决策解释实验的阶段性工作。日志仅整理已经完成的环境检查、baseline 实验和结构化知识验证，不代表系统已经适合真实生产决策。

## 2026-05-31：LightRAG v1.2.8 环境与 SiliconFlow Demo

### 环境状态

- 项目目录：`/Users/cuihuafang/projects/LightRAG`
- LightRAG 版本：`1.2.8`
- Python 环境：`.venv`，Python `3.11.15`
- 已确认 `.env` 存在，并配置了：
  - `SILICONFLOW_API_KEY`
  - `SILICONFLOW_BASE_URL`
  - `LLM_MODEL`
  - `EMBEDDING_MODEL`
- 未打印 API Key。

### 已检查文件

- `demo_siliconflow.py`
- `lightrag/lightrag.py`
- `lightrag/__init__.py`

### 重要状态

- `demo_siliconflow.py` 已能通过 SiliconFlow API 跑通 LightRAG naive 查询。
- `lightrag/__init__.py` 中版本为 `1.2.8`。
- `lightrag/lightrag.py` 中已存在 `pipeline_status["history_messages"]` KeyError 修复：
  - 若不存在 `history_messages`，先初始化为空列表。
  - 若存在，则清空原列表。
- 未继续修复 hybrid。

### 运行命令

```bash
cd /Users/cuihuafang/projects/LightRAG
source .venv/bin/activate
python demo_siliconflow.py
```

### demo_siliconflow.py 运行结果

- LightRAG naive 模式成功返回回答。
- 示例问题为：`LightRAG 的核心思想是什么？`
- 回答能引用插入的 LightRAG 示例文本。

## 2026-05-31：第一阶段 Naive RAG Baseline

### 目标

构建水产养殖水质-投喂知识的最小 naive RAG baseline，验证小型知识库在 LightRAG naive 模式下是否能支持水质风险、投喂建议、干预措施和依据性解释。

### 新增/修改文件

- `aquaculture_knowledge.txt`
  - 新增 16 条水产养殖水质与投喂相关自然语言知识。
  - 覆盖溶解氧、温度、pH、氨氮、浊度、残饵、摄食状态、增氧、换水、过滤、减少投喂、暂停投喂、延迟投喂等主题。
- `demo_aquaculture_rag.py`
  - 单问题 naive RAG demo。
  - 读取 `aquaculture_knowledge.txt`。
  - 使用独立存储目录 `rag_storage_aquaculture/`。
  - 查询问题：`溶解氧偏低时为什么不宜正常投喂？`
  - 保存结果到 `results/aquaculture_demo_result.md`。
- `test_questions.txt`
  - 改为 TSV 格式。
  - 表头：`类别代码	类别名称	问题`
  - 包含 10 个测试问题。
  - 类别包括：
    - A 单指标风险问题
    - B 多指标联动问题
    - C 摄食/残饵问题
    - D 冲突或临界问题
- `run_aquaculture_tests.py`
  - 批量 naive baseline 脚本。
  - 读取 `aquaculture_knowledge.txt` 和 `test_questions.txt`。
  - 使用 `QueryParam(mode="naive")`。
  - 支持 `--clear-storage`。
  - 输出 `results/aquaculture_baseline_results.md`。
- `phase1_baseline_report.md`
  - 第一阶段 baseline 报告模板与人工评价。

### 实验设置

- LightRAG 版本：`1.2.8`
- LLM：`Qwen/Qwen2.5-14B-Instruct`
- Embedding：`BAAI/bge-m3`
- 检索模式：`naive`
- 知识库文件：`aquaculture_knowledge.txt`
- 知识条数：16
- 问题数量：10
- 存储目录：`rag_storage_aquaculture/`
- 是否清空存储目录：是

### 运行命令

```bash
cd /Users/cuihuafang/projects/LightRAG
source .venv/bin/activate
python demo_aquaculture_rag.py
python -m py_compile run_aquaculture_tests.py
python run_aquaculture_tests.py --clear-storage
```

### 结果文件

- `results/aquaculture_demo_result.md`
- `results/aquaculture_baseline_results.md`
- `phase1_baseline_report.md`

### 主要发现

- naive baseline 能在 10 个问题上生成水产水质-投喂相关回答。
- 多数回答能覆盖基本结构：
  - 水质风险解释
  - 投喂调整建议
  - 干预措施
- 未观察到明显鼓励继续大量投喂的危险建议。
- 存在无依据扩展或不可追溯来源问题：
  - 例如生成 `file_path`、`document_chunks.txt`、泛化资料名等。
  - 部分回答补充了知识库未明确支持的内容。
- naive 检索不能显式表达“指标 -> 风险 -> 投喂策略 -> 干预措施”的结构化路径。

### 明确未做事项

- 未修 hybrid。
- 未接 Neo4j。
- 未做 Agent。
- 未复现 PPE/IEU。
- 未做三路检索。
- 未大规模修改 LightRAG 主源码。

## 2026-06-01：第二阶段前置结构化知识验证

### 目标

在不接 Neo4j、不做 Agent、不修改 LightRAG 主源码的前提下，将第一阶段知识整理为本体、路径和三元组草稿，用于分析 naive baseline 暴露的可追溯性和解释链条问题。

### 新增文件

- `aquaculture_ontology_design.md`
  - 设计水产养殖水质-投喂协同决策初步本体。
  - 实体类型包括：
    - 水质指标
    - 风险状态
    - 摄食状态
    - 投喂策略
    - 干预措施
    - 历史案例
    - 养殖对象
    - 环境条件
  - 关系类型包括：
    - 导致
    - 加重
    - 缓解
    - 触发
    - 限制投喂
    - 建议操作
    - 优先处理
    - 适宜范围
    - 风险关联
- `aquaculture_reasoning_paths.md`
  - 整理 10 条“水质-风险-投喂-干预”结构化路径样例。
  - 用于后续判断图检索或结构化检索是否能显式召回解释链条。
- `aquaculture_triples_draft.tsv`
  - 从 `aquaculture_knowledge.txt` 手工整理三元组草稿。
  - 字段：
    - `source_id`
    - `head_entity`
    - `head_type`
    - `relation`
    - `tail_entity`
    - `tail_type`
    - `evidence_text`
  - 共 86 条三元组。
  - 每条均包含 `evidence_text`。
- `aquaculture_path_alignment.md`
  - 将 10 条路径样例与三元组草稿对齐。
  - 标记每条路径中哪些边可对齐、哪些边缺失。
- `phase2_structured_knowledge_plan.md`
  - 总结第二阶段结构化知识验证计划。
  - 明确当前暂时不需要 Neo4j。
  - 建议先做手工三元组，再考虑自动抽取。

### 校验结果

- `aquaculture_triples_draft.tsv`：
  - 表头正确。
  - 数据行数：86。
  - 每行 7 列。
  - 缺失 evidence：0。
  - 非法实体类型：0。
  - 非法关系类型：0。
- `aquaculture_reasoning_paths.md`：
  - 路径样例：10 条。
- `aquaculture_path_alignment.md`：
  - 覆盖路径对齐章节：10 条。

### 主要发现

- 手工三元组能显式保留来源证据，有助于缓解 naive baseline 中的不可追溯来源问题。
- 结构化路径能把部分解释链条表达为：
  - 水质指标
  - 风险状态
  - 投喂限制
  - 干预措施
- 仍存在本体关系不足：
  - 条件
  - 前置条件
  - 恢复条件
- 当前不需要 Neo4j；TSV 和 Markdown 足以完成前置验证。

## 2026-06-01：结构化路径检索 Baseline

### 目标

实现一个轻量级结构化路径检索 baseline，用于观察“结构化三元组 + 路径样例”是否可能比 naive 文本检索更适合组织决策解释。

该实验仍然不接 Neo4j、不做 Agent、不做三路检索、不修改 LightRAG 主源码。

### 新增/修改文件

- `run_structured_path_tests.py`
  - 新增结构化路径检索 baseline 脚本。
  - 读取：
    - `test_questions.txt`
    - `aquaculture_triples_draft.tsv`
    - `aquaculture_reasoning_paths.md`
  - 使用本地字符 n-gram TF-IDF + 领域关键词加权检索三元组和路径。
  - 将检索到的三元组和路径作为结构化上下文输入 LLM。
  - 输出到 `results/structured_path_baseline_results.md`。
- `results/structured_path_baseline_results.md`
  - 结构化路径 baseline 的逐题结果。
  - 包含每题检索到的三元组、路径、模型回答和人工评价字段。
  - 已补充人工评价：
    - 是否包含可追溯依据
    - 是否显式表达结构化路径
    - 是否减少无依据扩展
    - 是否给出安全建议
    - 是否表达处理优先级
    - 是否存在证据编号幻觉
    - 简短备注
- `results/structured_path_baseline_report.md`
  - 结构化路径 baseline 报告。
  - 包含与 naive baseline 的初步对比。
  - 明确不夸大结论。

### 实验设置

- LLM：`Qwen/Qwen2.5-14B-Instruct`
- 问题数量：10
- 三元组数量：86
- 路径数量：10
- 检索方式：本地字符 n-gram TF-IDF + 领域关键词加权
- 每题三元组 Top-K：8
- 每题路径 Top-K：3

### 运行命令

```bash
cd /Users/cuihuafang/projects/LightRAG
source .venv/bin/activate
python -m py_compile run_structured_path_tests.py
python run_structured_path_tests.py
```

### 结果文件

- `results/structured_path_baseline_results.md`
- `results/structured_path_baseline_report.md`

### 主要发现

- 结构化路径检索可能改善解释链条和依据组织：
  - 更容易出现明确的 K 编号和路径编号。
  - 多数问题能显式表达“指标 -> 风险 -> 投喂策略 -> 干预措施”。
  - 处理优先级更容易表达，例如先增氧、再观察、再少量试投。
- 结构化路径检索不能自动保证生成回答严格使用检索上下文。
- 出现了证据编号幻觉：
  - 问题 2、3、7、8 中，模型引用了当前问题检索上下文里未出现的 K 编号或路径编号。
- C 类摄食/残饵问题中，无依据扩展仍较明显。

### 明确未做事项

- 未接 Neo4j。
- 未做 Agent。
- 未做三路检索。
- 未修 hybrid。
- 未复现 PPE/IEU。
- 未修改 LightRAG 主源码。

## 当前建议

- 当前最值得优先处理的问题不是接入 Neo4j，而是控制证据编号幻觉。
- 下一步若继续，应优先考虑：
  - 在 prompt 中列出允许引用的 K 编号和路径编号。
  - 增加生成后校验，检查回答中的 K 编号和路径编号是否来自当前检索上下文。
  - 继续使用 TSV/Markdown 做本地验证，再决定是否需要图数据库。

## 2026-06-01：证据约束结构化路径生成实验

### 目标

在结构化路径 baseline 的基础上，针对“模型可能引用未检索到的 K 编号或路径编号”这一问题，新增证据约束生成实验。实验仍然不接 Neo4j、不做 Agent、不做三路检索、不修改 LightRAG 主源码。

### 新增/修改文件

- `run_evidence_constrained_path_tests.py`
  - 新增证据约束结构化路径生成脚本。
  - 复用：
    - `test_questions.txt`
    - `aquaculture_triples_draft.tsv`
    - `aquaculture_reasoning_paths.md`
  - 沿用本地字符 n-gram TF-IDF + 领域关键词加权检索。
  - 对每个问题构造：
    - `allowed_evidence_ids`
    - `allowed_path_ids`
  - Prompt 明确约束：
    - 只能引用当前上下文中出现的 K 编号和路径编号。
    - 不允许引用未提供编号。
    - 不允许编造资料名、文件名、文献名。
    - 证据不足时必须说明“当前证据不足，不能确定”。
  - 生成后自动校验回答中的 K 编号和路径编号是否合法。
- `results/evidence_constrained_path_results.md`
  - 证据约束实验逐题结果。
  - 每题包含检索三元组、检索路径、allowed IDs、模型回答、自动编号校验结果和人工评价字段。
- `results/evidence_constrained_path_report.md`
  - 证据约束实验报告。
  - 对比：
    - LightRAG naive baseline
    - structured path baseline
    - evidence-constrained structured path baseline
  - 统计口径修正为从 `phase1_baseline_report.md` 读取 naive baseline 的人工评价。

### 运行命令

```bash
cd /Users/cuihuafang/projects/LightRAG
source .venv/bin/activate
python -m py_compile run_evidence_constrained_path_tests.py
python run_evidence_constrained_path_tests.py
```

### 结果文件

- `results/evidence_constrained_path_results.md`
- `results/evidence_constrained_path_report.md`

### 主要发现

- evidence-constrained baseline 自动检测的证据编号幻觉问题数为 0。
- structured path baseline 中人工标记的证据编号幻觉问题数为 4。
- phase1 报告中人工标记“无依据扩展：是”的问题数为 5。
- 证据约束可能减少编号层面的幻觉，但不能自动消除未编号的无依据扩展或过度推断。
- 报告明确保持保守结论：该实验只能说明证据约束可能改善依据引用和解释组织，不能证明其适合真实水产决策。

### 明确未做事项

- 未接 Neo4j。
- 未做 Agent。
- 未做三路检索。
- 未修 hybrid。
- 未复现 PPE/IEU。
- 未修改 LightRAG 主源码。

## 2026-06-01：三组实验阶段性对比报告

### 目标

在不新增功能、不接 Neo4j、不做 Agent、不做三路检索、不修改 LightRAG 主源码的前提下，整理三组已完成实验的阶段性对比：

1. LightRAG naive baseline
2. structured path baseline
3. evidence-constrained structured path baseline

### 新增文件

- `results/experiment_comparison_report.md`
  - 对比三组方法的知识来源形式、结构化路径表达、证据编号支持、证据编号幻觉、无依据扩展风险、多指标联动支持、是否修改源码、是否接入 Neo4j/Agent。
  - 记录关键统计：
    - phase1 naive baseline 中人工标记“无依据扩展：是”的问题数为 5。
    - structured path baseline 中人工标记证据编号幻觉的问题数为 4。
    - evidence-constrained structured path baseline 自动检测证据编号幻觉问题数为 0/10。
  - 选取 3 个典型问题进行对比：
    - 高温、溶氧接近下限、历史投喂偏多时应如何处理？
    - 低氧但鱼群摄食积极，是否应该继续投喂？
    - 氨氮轻度升高但溶氧正常，应如何调整投喂？

### 主要结论

- 结构化路径和证据编号约束可能改善解释链条和依据组织。
- evidence-constrained 方法减少的是编号层面的证据幻觉，不能自动消除所有未编号的无依据扩展。
- 当前仍不能声称方法已经适合真实水产养殖决策。

### 明确未做事项

- 未接 Neo4j。
- 未做 Agent。
- 未做三路检索。
- 未新增实验功能。
- 未修改 LightRAG 主源码。
