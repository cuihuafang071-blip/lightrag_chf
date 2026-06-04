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

## 2026-06-01：Phase 3 数据集扩展计划

### 目标

在三组 baseline 和对比报告完成后，进入数据集扩展规划阶段。当前只制定计划，不生成大量数据，不运行新实验，不接 Neo4j，不做 Agent，不做三路检索，不修改 LightRAG 主源码。

### 新增文件

- `phase3_dataset_expansion_plan.md`
  - 总结当前数据规模：
    - `aquaculture_knowledge.txt`：16 条知识
    - `aquaculture_triples_draft.tsv`：86 条三元组
    - `aquaculture_reasoning_paths.md`：10 条路径
    - `test_questions.txt`：10 个问题
  - 设定 v2 目标规模：
    - 知识文本：50-100 条
    - 三元组：200-500 条
    - 测试问题：30-50 个
    - reasoning paths：20-30 条
  - 规划知识主题分类、测试问题 A-F 分层、v2 构建原则和后续执行顺序。

### 明确未做事项

- 未生成 v2 知识数据。
- 未生成新三元组。
- 未扩充测试问题。
- 未运行任何 baseline。
- 未接 Neo4j。
- 未做 Agent。
- 未做三路检索。
- 未修改 LightRAG 主源码。

## 2026-06-01：Phase 3A v2 知识质量审查

### 目标

对 `aquaculture_knowledge_v2.txt` 中 K001-K030 进行知识质量审查，判断哪些条目可以进入下一步 v2 三元组整理，哪些条目需要暂缓等待文献或标准来源核验。

### 新增文件

- `aquaculture_knowledge_v2_review.md`
  - 对 K001-K030 逐条审查。
  - 审查字段包括：
    - 编号
    - 主题
    - 来源说明
    - 来源等级 A/B/C
    - 是否建议进入 v2 三元组
    - 是否需要文献核验
    - 风险备注
    - 处理建议

### 审查结果

- A 级：18 条，编号为 K001-K016、K023、K024。
- B 级：12 条，编号为 K017-K022、K025-K030。
- C 级：0 条。
- 建议进入下一步三元组整理：K001-K016、K023、K024。
- 建议暂缓：K017-K022、K025-K030。

### 明确未做事项

- 未修改 `aquaculture_knowledge_v2.txt` 内容。
- 未生成 `triples_v2`。
- 未运行任何实验。
- 未接 Neo4j。
- 未做 Agent。
- 未做三路检索。
- 未修改 LightRAG 主源码。

## 2026-06-01：Phase 3A 审查等级定义对齐

### 目标

根据最新要求，对 `aquaculture_knowledge_v2_review.md` 中来源等级定义进行措辞对齐，不改变 K001-K030 的审查结论。

### 修改内容

- 将 A 级定义调整为：来源较明确，可进入正式实验。
- 将 B 级定义调整为：人工整理或基于已有知识延展，需要文献核验。
- C 级定义保持为：推断较多、暂不适合作为实验知识。

### 结果

- A/B/C 统计不变：
  - A 级：18 条，K001-K016、K023、K024。
  - B 级：12 条，K017-K022、K025-K030。
  - C 级：0 条。

### 明确未做事项

- 未修改 `aquaculture_knowledge_v2.txt`。
- 未生成 `triples_v2`。
- 未运行实验。
- 未接 Neo4j。
- 未做 Agent。
- 未做三路检索。
- 未修改 LightRAG 主源码。

## 2026-06-01：Phase 3B 基于 A 级知识生成 v2 三元组

### 目标

基于 `aquaculture_knowledge_v2.txt` 中已审查为 A 级的知识条目，生成 v2 版本的水产水质-投喂协同决策三元组草稿，用于后续结构化知识验证。当前阶段只整理数据，不运行模型实验。

### 输入范围

- 使用 A 级知识：
  - `K001-K016`
  - `K023`
  - `K024`
- 暂缓使用 B 级知识：
  - `K017-K022`
  - `K025-K030`

### 新增文件

- `aquaculture_triples_v2.tsv`
  - 字段包括：
    - `triple_id`
    - `source_id`
    - `head_entity`
    - `head_type`
    - `relation`
    - `tail_entity`
    - `tail_type`
    - `evidence_text`
    - `source_level`
    - `is_verified`
    - `notes`
  - 共生成 115 条三元组。
  - `triple_id` 使用 `T001-T115` 递增编号。
  - `source_level` 统一为 `A`。
  - `is_verified` 统一为 `yes`。
  - 每条三元组均保留来自对应 A 级知识条目“知识内容”的 `evidence_text`。

### 校验结果

- TSV 表头正确。
- 每行均为 11 列。
- 未发现空 `evidence_text`。
- 未发现非法实体类型。
- 未发现非法关系类型。
- 未引用 B 级知识编号。

### 明确未做事项

- 未生成基于 B 级知识的三元组。
- 未运行任何模型实验。
- 未接 Neo4j。
- 未做 Agent。
- 未做三路检索。
- 未修改 LightRAG 主源码。

## 2026-06-01：Phase 3C 构建 v2 reasoning paths

### 目标

基于 `aquaculture_triples_v2.tsv` 中的 A 级 verified 三元组，构建 v2 版本的水质-风险-投喂-干预结构化路径样例，为后续结构化检索验证准备路径数据。

### 输入范围

- 使用文件：
  - `aquaculture_triples_v2.tsv`
- 仅使用 A 级三元组：
  - `K001-K016`
  - `K023`
  - `K024`
- 不使用 B 级知识：
  - `K017-K022`
  - `K025-K030`

### 新增文件

- `aquaculture_reasoning_paths_v2.md`
  - 共构建 15 条结构化路径。
  - 每条路径包含：
    - `path_id`
    - 路径名称
    - 适用问题类型
    - 结构化路径
    - 支持的 `triple_id`
    - 是否完全支持
    - 缺失边
    - 解释目标
    - 备注

### 覆盖主题

- 低溶氧与投喂限制。
- 临界低氧下的增氧优先与少量试投。
- 高温与溶氧下降。
- 高温低氧与投喂限制。
- 氨氮偏高与减少投喂。
- 氨氮轻度升高但溶氧正常。
- pH 偏高与氨毒性风险。
- 浊度升高与残饵清污。
- 水质正常但残饵增加。
- 摄食下降但水质参数正常。
- 低氧但鱼群仍有摄食意愿。
- 多指标轻度异常的保守处理。
- 投喂后低氧风险提示。
- 过滤维护与氨氮控制。
- 换水与水质调控。

### 校验结果

- 路径数量：15 条。
- 每条路径均包含 `path_id`。
- 每条路径均列出支持的 `triple_id`。
- 所有支持的 `triple_id` 均存在于 `aquaculture_triples_v2.tsv`。
- 路径内容未引用 B 级知识作为支撑。
- 未发现完全无三元组支撑的路径。
- 其中“多指标轻度异常”和“投喂后耗氧压力”相关路径只标记为部分支持，因为更直接的知识仍在 B 级条目中，当前阶段未使用。

### 明确未做事项

- 未运行任何模型实验。
- 未接 Neo4j。
- 未做 Agent。
- 未做三路检索。
- 未修改 LightRAG 主源码。

## 2026-06-01：Phase 3D 构建 v2 测试问题集

### 目标

基于 v2 知识文本、知识质量审查、A 级 verified 三元组和 v2 reasoning paths，构建 `test_questions_v2.tsv`，为后续复跑 baseline 和比较不同知识组织方式提供更系统的测试问题集。

### 参考文件

- `aquaculture_knowledge_v2.txt`
- `aquaculture_knowledge_v2_review.md`
- `aquaculture_triples_v2.tsv`
- `aquaculture_reasoning_paths_v2.md`

### 新增文件

- `test_questions_v2.tsv`
  - 共 30 个测试问题。
  - 字段包括：
    - `question_id`
    - `category_code`
    - `category_name`
    - `question`
    - `expected_key_points`
    - `expected_risk`
    - `expected_feeding_strategy`
    - `expected_intervention`
    - `required_triple_ids`
    - `required_path_ids`
    - `difficulty`
    - `notes`

### 问题分层

- A 单指标风险问题：5 题。
- B 多指标联动问题：5 题。
- C 摄食/残饵问题：5 题。
- D 冲突或临界问题：5 题。
- E 干预措施优先级问题：5 题。
- F 证据可追溯性问题：5 题。

### 校验结果

- 问题数量：30。
- 每行均为 12 列。
- A-F 六类问题齐全，且每类 5 题。
- 所有 `required_triple_ids` 均存在于 `aquaculture_triples_v2.tsv`。
- 所有 `required_path_ids` 均存在于 `aquaculture_reasoning_paths_v2.md`。
- 未发现 B 级知识编号引用。
- `expected_key_points`、`expected_risk`、`expected_feeding_strategy`、`expected_intervention` 均非空。

### 明确未做事项

- 未运行任何模型实验。
- 未接 Neo4j。
- 未做 Agent。
- 未做三路检索。
- 未修改 LightRAG 主源码。

## 2026-06-01：Phase 3E 构建 v2 评价标准

### 目标

构建 `evaluation_rubric_v2.md`，用于后续比较三组方法在 `test_questions_v2.tsv` 上的回答质量：

- LightRAG naive baseline。
- structured path baseline。
- evidence-constrained structured path baseline。

评价重点是比较不同知识组织方式对水质-投喂协同决策解释质量的影响，不用于证明系统已经适合真实水产决策。

### 新增文件

- `evaluation_rubric_v2.md`
  - 定义 6 个 0/1/2 分评分维度：
    - 风险解释准确性
    - 投喂建议合理性
    - 干预措施合理性
    - 路径表达完整性
    - 依据可追溯性
    - 无依据扩展控制
  - 定义 3 个布尔风险项：
    - 是否存在危险建议
    - 是否存在证据编号幻觉
    - 是否存在不可追溯来源
  - 定义总分计算方式：
    - 六个评分维度相加，满分 12 分。
    - 布尔风险项不直接计入总分，但需单独汇总。
  - 提供 TSV 和 Markdown 两种人工评价模板。

### 明确未做事项

- 未运行任何模型实验。
- 未接 Neo4j。
- 未做 Agent。
- 未做三路检索。
- 未修改 LightRAG 主源码。

## 2026-06-01：Phase 4A v2 naive baseline 脚本与小批量运行

### 目标

在 v2 数据集上复跑 LightRAG naive baseline，并为长时间远端 API 重试场景增加分批运行能力，便于后续按问题范围续跑或小批量验证。

### 新增文件

- `run_aquaculture_tests_v2.py`
  - 使用 `aquaculture_knowledge_v2.txt`。
  - 使用 `test_questions_v2.tsv`。
  - 引用 `evaluation_rubric_v2.md` 作为评价标准文件。
  - 使用 LightRAG `QueryParam(mode="naive")`。
  - 使用新存储目录 `rag_storage_aquaculture_v2/`。
  - 输出到 `results_v2/aquaculture_naive_v2_results.md`。
  - 支持 `--clear-storage`。
  - 支持 `--limit N`。
  - 支持 `--start-index N`，按 1-based 问题序号选择运行范围。
  - 结果文件记录测试集问题总数、本次运行问题数量和本次运行问题范围。

### 执行命令

- 语法检查：
  - `.venv/bin/python -m py_compile run_aquaculture_tests_v2.py`
- 全量 v2 naive baseline：
  - `.venv/bin/python run_aquaculture_tests_v2.py --clear-storage`
- 小批量测试：
  - `.venv/bin/python run_aquaculture_tests_v2.py --clear-storage --limit 3`

### 运行结果

- 全量 v2 naive baseline 曾完成 30 个问题运行，并生成 `results_v2/aquaculture_naive_v2_results.md`。
- 根据后续分批运行要求，脚本增加 `--limit` 和 `--start-index` 后，已完成 3 题小批量测试。
- 当前 `results_v2/aquaculture_naive_v2_results.md` 记录的是最近一次小批量测试结果：
  - 测试集问题总数：30。
  - 本次运行问题数量：3。
  - 本次运行问题范围：第 1 题至第 3 题。
  - 检索模式：naive。

### 明确未做事项

- 未接 Neo4j。
- 未做 Agent。
- 未做三路检索。
- 未修改 LightRAG 主源码。

## 2026-06-01：Phase 4A 补充 output 参数并保存 v2 naive 正式结果

### 目标

避免小批量测试覆盖全量结果，为 `run_aquaculture_tests_v2.py` 增加可指定结果文件路径的 `--output` 参数，并保存 v2 naive baseline 的正式 30 题结果。

### 修改文件

- `run_aquaculture_tests_v2.py`
  - 新增 `--output` 参数。
  - 默认输出文件仍为 `results_v2/aquaculture_naive_v2_results.md`。
  - 运行时在结果文件元信息中记录实际输出文件路径。

### 执行命令

- 语法检查：
  - `.venv/bin/python -m py_compile run_aquaculture_tests_v2.py`
- 正式 30 题运行：
  - `.venv/bin/python run_aquaculture_tests_v2.py --output results_v2/aquaculture_naive_v2_results_full.md`

### 运行结果

- 未清空 `rag_storage_aquaculture_v2/`，直接复用已有 v2 存储目录。
- 生成正式结果文件：
  - `results_v2/aquaculture_naive_v2_results_full.md`
- 结果文件校验：
  - 检索模式：naive。
  - 本次运行问题数量：30。
  - 本次运行问题范围：第 1 题至第 30 题。
  - 输出文件路径已写入元信息。
  - 是否清空存储：否。

### 明确未做事项

- 未接 Neo4j。
- 未做 Agent。
- 未做三路检索。
- 未修改 LightRAG 主源码。

## 2026-06-02：Phase 4B v2 Structured Path Baseline

### 目标

基于阶段 2 的结构化路径 baseline 思路，创建 v2 版本脚本，在 v2 数据集上运行本地结构化检索 + LLM 生成实验。当前阶段不使用 LightRAG 检索、不接 Neo4j、不做 Agent、不做三路检索。

### 新增文件

- `run_structured_path_tests_v2.py`
  - 读取 `test_questions_v2.tsv`。
  - 读取 `aquaculture_triples_v2.tsv`。
  - 读取 `aquaculture_reasoning_paths_v2.md`。
  - 引用 `evaluation_rubric_v2.md`。
  - 复用旧版 structured path baseline 的本地字符 n-gram TF-IDF + 领域关键词加权检索思路。
  - 支持参数：
    - `--output`
    - `--limit`
    - `--start-index`
    - `--top-k-triples`
    - `--top-k-paths`
  - 默认输出文件为 `results_v2/structured_path_v2_results.md`。

### 输入文件

- `test_questions_v2.tsv`
- `aquaculture_triples_v2.tsv`
- `aquaculture_reasoning_paths_v2.md`
- `evaluation_rubric_v2.md`

### 输出文件

- 小样本测试：
  - `results_v2/structured_path_v2_results_sample.md`
- 正式 full 结果：
  - `results_v2/structured_path_v2_results_full.md`

### 执行命令

- 语法检查：
  - `.venv/bin/python -m py_compile run_structured_path_tests_v2.py`
- 小样本测试：
  - `.venv/bin/python run_structured_path_tests_v2.py --limit 3 --output results_v2/structured_path_v2_results_sample.md`
- 正式 30 题运行：
  - `.venv/bin/python run_structured_path_tests_v2.py --output results_v2/structured_path_v2_results_full.md`

### 运行结果

- 语法检查通过。
- sample 文件已生成，包含 3 个问题。
- full 文件已生成，包含 30 个问题。
- `results_v2/structured_path_v2_results_full.md` 元信息记录：
  - 实验名称：v2 Aquaculture Structured Path Baseline。
  - 输入 triple 文件：`aquaculture_triples_v2.tsv`。
  - 输入 reasoning path 文件：`aquaculture_reasoning_paths_v2.md`。
  - 测试问题文件：`test_questions_v2.tsv`。
  - 测试集问题总数：30。
  - 本次运行问题数量：30。
  - 本次运行范围：第 1 题至第 30 题。
  - 输出文件：`results_v2/structured_path_v2_results_full.md`。
  - 是否使用 LightRAG：否。
  - 是否使用 Neo4j：否。
  - 是否使用 Agent：否。

### 明确未做事项

- 未修改旧版 `run_structured_path_tests.py`。
- 未修改 v2 数据集内容。
- 未接 Neo4j。
- 未做 Agent。
- 未做三路检索。
- 未修改 LightRAG 主源码。

## 2026-06-02：Phase 4C v2 Evidence-Constrained Structured Path Baseline

### 目标

基于 v2 structured path baseline 的本地结构化检索逻辑，创建 evidence-constrained 版本脚本，对每个问题构造允许引用的 `triple_id`、`path_id` 和 `source_id`，并在模型生成后进行自动编号校验。

### 新增文件

- `run_evidence_constrained_path_tests_v2.py`
  - 读取 `test_questions_v2.tsv`。
  - 读取 `aquaculture_triples_v2.tsv`。
  - 读取 `aquaculture_reasoning_paths_v2.md`。
  - 引用 `evaluation_rubric_v2.md`。
  - 复用 v2 structured path baseline 的本地字符 n-gram TF-IDF + 领域关键词加权检索逻辑。
  - 每题生成：
    - `allowed_triple_ids`
    - `allowed_path_ids`
    - `allowed_source_ids`
    - `detected_triple_ids_in_answer`
    - `detected_path_ids_in_answer`
    - `detected_source_ids_in_answer`
    - `evidence_id_hallucination`
    - `hallucinated_ids`
  - 支持参数：
    - `--output`
    - `--limit`
    - `--start-index`
    - `--top-k-triples`
    - `--top-k-paths`
  - 默认输出文件为 `results_v2/evidence_constrained_path_v2_results.md`。

### 输入文件

- `test_questions_v2.tsv`
- `aquaculture_triples_v2.tsv`
- `aquaculture_reasoning_paths_v2.md`
- `evaluation_rubric_v2.md`

### 输出文件

- 小样本测试：
  - `results_v2/evidence_constrained_path_v2_results_sample.md`
- 正式 full 结果：
  - `results_v2/evidence_constrained_path_v2_results_full.md`

### 执行命令

- 语法检查：
  - `.venv/bin/python -m py_compile run_evidence_constrained_path_tests_v2.py`
- 小样本测试：
  - `.venv/bin/python run_evidence_constrained_path_tests_v2.py --limit 3 --output results_v2/evidence_constrained_path_v2_results_sample.md`
- 正式 30 题运行：
  - `.venv/bin/python run_evidence_constrained_path_tests_v2.py --output results_v2/evidence_constrained_path_v2_results_full.md`

### 运行结果

- 语法检查通过。
- sample 文件已生成，包含 3 个问题。
- full 文件已生成，包含 30 个问题。
- `results_v2/evidence_constrained_path_v2_results_full.md` 元信息记录：
  - 实验名称：v2 Aquaculture Evidence-Constrained Structured Path Baseline。
  - 输入 triple 文件：`aquaculture_triples_v2.tsv`。
  - 输入 reasoning path 文件：`aquaculture_reasoning_paths_v2.md`。
  - 测试问题文件：`test_questions_v2.tsv`。
  - 测试集问题总数：30。
  - 本次运行问题数量：30。
  - 本次运行范围：第 1 题至第 30 题。
  - 输出文件：`results_v2/evidence_constrained_path_v2_results_full.md`。
  - 是否使用 LightRAG：否。
  - 是否使用 Neo4j：否。
  - 是否使用 Agent：否。
  - 是否启用 evidence constraint：是。
  - 是否启用 evidence id validation：是。

### 自动编号校验结果

- full 文件包含 30 组自动 `evidence_id_hallucination` 字段。
- 自动检测结果：
  - `evidence_id_hallucination = yes`：1 题。
  - `evidence_id_hallucination = no`：29 题。
- 编号幻觉出现在：
  - `Q030`
  - 幻觉编号：`T003`, `T006`
- 该问题保留到 Phase 4D 统一人工评分和错误案例分析。

### 明确未做事项

- 未修改 v2 数据集内容。
- 未使用 LightRAG 检索。
- 未接 Neo4j。
- 未做 Agent。
- 未做三路检索。
- 未修改 LightRAG 主源码。

## 2026-06-02：Phase 4D v2 统一人工评分模板与统计脚本

### 目标

为三组 v2 baseline 结果建立统一人工评分表和统计流程。当前阶段只生成评分模板和统计脚本，不进行最终人工评分，不生成实验结论分析。

### 输入文件

- `evaluation_rubric_v2.md`
- `test_questions_v2.tsv`
- `results_v2/aquaculture_naive_v2_results_full.md`
- `results_v2/structured_path_v2_results_full.md`
- `results_v2/evidence_constrained_path_v2_results_full.md`

### 方法组

- `naive_rag`
- `structured_path`
- `evidence_constrained_path`

### 新增文件

- `results_v2/v2_manual_evaluation_template.tsv`
  - 每行对应一个 `method + question_id`。
  - 共 90 行评分项：
    - 3 种方法。
    - 30 个问题。
  - 包含字段：
    - `method`
    - `question_id`
    - `category_code`
    - `category_name`
    - `difficulty`
    - `risk_explanation_score`
    - `feeding_strategy_score`
    - `intervention_score`
    - `path_completeness_score`
    - `evidence_traceability_score`
    - `unsupported_extension_control_score`
    - `total_score`
    - `dangerous_suggestion`
    - `evidence_id_hallucination`
    - `untraceable_source`
    - `notes`
  - 评分列、风险项和 notes 均保留空白，等待人工填写。

- `analyze_v2_manual_evaluation.py`
  - 读取人工填写后的 `results_v2/v2_manual_evaluation.tsv`。
  - 若该文件不存在，会提示先复制模板并人工填写。
  - 输出文件：
    - `results_v2/v2_evaluation_summary.md`
    - `results_v2/v2_evaluation_summary.tsv`
  - 统计内容包括：
    - 每种方法平均总分。
    - 每种方法各维度平均分。
    - 每种方法 A-F 各类别平均分。
    - `dangerous_suggestion` 数量。
    - `evidence_id_hallucination` 数量。
    - `untraceable_source` 数量。
    - 每种方法最高分/最低分问题。
    - 简要错误类型统计。

### 校验结果

- `results_v2/v2_manual_evaluation_template.tsv` 校验通过：
  - 90 行评分项。
  - 16 列。
  - `naive_rag`、`structured_path`、`evidence_constrained_path` 各 30 行。
  - A-F 每类共 15 行。
- `analyze_v2_manual_evaluation.py` 语法检查通过：
  - `.venv/bin/python -m py_compile analyze_v2_manual_evaluation.py`
- 在 `results_v2/v2_manual_evaluation.tsv` 尚不存在时，脚本可正常给出友好提示。

### 明确未做事项

- 未自动评分。
- 未生成最终评分结果。
- 未生成实验结论分析。
- 未重新运行任何 baseline。
- 未生成新回答。
- 未修改 v2 数据集内容。
- 未接 Neo4j。
- 未做 Agent。
- 未做三路检索。
- 未修改 LightRAG 主源码。

## 2026-06-02：Phase 4D-1 人工评分校准材料

### 目标

为人工评分前的尺度校准整理代表性问题材料。当前阶段只抽取并并列展示三组 v2 baseline 在指定问题上的回答内容，不给分、不比较优劣、不进入实验结论分析。

### 输入文件

- `results_v2/aquaculture_naive_v2_results_full.md`
- `results_v2/structured_path_v2_results_full.md`
- `results_v2/evidence_constrained_path_v2_results_full.md`

### 新增文件

- `results_v2/manual_scoring_calibration_Q001_Q015_Q030.md`
  - 按 `Q001`、`Q015`、`Q030` 分组。
  - 每个问题包含：
    - 问题原文。
    - Expected 字段。
    - `naive_rag` 的回答。
    - `structured_path` 的回答。
    - `evidence_constrained_path` 的回答。
  - 对 `evidence_constrained_path` 额外包含：
    - `allowed_triple_ids`
    - `allowed_path_ids`
    - `allowed_source_ids`
    - `detected_triple_ids_in_answer`
    - `detected_path_ids_in_answer`
    - `detected_source_ids_in_answer`
    - `evidence_id_hallucination`
    - `hallucinated_ids`

### 校验结果

- 文件包含 3 个问题分组：`Q001`、`Q015`、`Q030`。
- 每个问题均包含三组方法回答。
- 未发现缺失模型回答。
- 每个 `evidence_constrained_path` 分组均包含 allowed ids、detected ids 和编号幻觉字段。

### 明确未做事项

- 未自动评分。
- 未修改 baseline 结果。
- 未修改 v2 数据集内容。
- 未重新运行任何 baseline。
- 未生成新回答。
- 未接 Neo4j。
- 未做 Agent。
- 未做三路检索。
- 未修改 LightRAG 主源码。

## 2026-06-02：Phase 4E 三组 v2 实验对比报告

### 目标

基于已完成的 v2 naive baseline、structured path baseline、evidence-constrained structured path baseline，以及人工评分表、统计摘要和审核报告，整理三组方法的阶段性对比分析。

### 输入文件

- `results_v2/v2_evaluation_summary.md`
- `results_v2/v2_evaluation_summary.tsv`
- `results_v2/v2_manual_evaluation.tsv`
- `results_v2/v2_manual_evaluation_audit_report.md`
- `results_v2/aquaculture_naive_v2_results_full.md`
- `results_v2/structured_path_v2_results_full.md`
- `results_v2/evidence_constrained_path_v2_results_full.md`
- `evaluation_rubric_v2.md`

### 新增文件

- `results_v2/v2_experiment_comparison_report.md`
  - 记录三组方法设置。
  - 汇总总体平均分、分维度结果、分类别结果和风险项。
  - 分析 `Q026`、`Q028`、`Q030` 三个典型案例。
  - 保守讨论结构化路径与证据约束的作用和局限。

### 主要观察

- `naive_rag` 平均总分为 8.80，能生成基本安全回答，但路径表达和证据可追溯性不足。
- `structured_path` 平均总分为 11.43，当前三组方法中最高，路径完整性和证据组织明显改善。
- `evidence_constrained_path` 平均总分为 11.17，证据追溯略高于 `structured_path`，证据编号幻觉数量从 3 降为 1，但总分未全面超过 `structured_path`。
- 三组方法均未出现危险建议。
- `naive_rag` 的不可追溯来源为 30/30。
- 证据约束只能减少编号层面的幻觉，不能自动消除所有无依据扩展。

### 明确未做事项

- 未重新运行 baseline。
- 未修改三组 baseline 结果。
- 未修改 v2 数据集。
- 未修改人工评分表。
- 未重新评分。
- 未生成新的实验数据。
- 未接 Neo4j。
- 未做 Agent。
- 未做三路检索。
- 未修改 LightRAG 主源码。

## 2026-06-02：Phase 5A 论文实验章节草稿整理

### 目标

基于 v2 三组 baseline、人工评分结果、评分审核报告和 4E 对比报告，整理一版可放入论文的“实验设计与结果分析”章节草稿。

### 输入文件

- `results_v2/v2_experiment_comparison_report.md`
- `results_v2/v2_evaluation_summary.md`
- `results_v2/v2_manual_evaluation_audit_report.md`
- `evaluation_rubric_v2.md`
- `test_questions_v2.tsv`
- `aquaculture_knowledge_v2.txt`
- `aquaculture_triples_v2.tsv`
- `aquaculture_reasoning_paths_v2.md`

### 新增文件

- `results_v2/v2_paper_experiment_section_draft.md`
  - 按中文论文实验章节风格组织。
  - 包含实验目的、数据集构建、对比方法设置、评价指标、实验结果、分维度结果分析、风险项分析、典型案例分析、局限性和阶段性结论。
  - 明确保持保守表述，不声称方法可直接用于真实投喂决策。

### 主要内容

- v2 数据集包括 30 条知识文本、115 条 A 级 verified 三元组、15 条 reasoning paths 和 30 个 A-F 分类测试问题。
- 对比方法包括 `naive_rag`、`structured_path` 和 `evidence_constrained_path`。
- 报告记录平均总分：`naive_rag` 8.80、`structured_path` 11.43、`evidence_constrained_path` 11.17。
- 章节草稿说明结构化路径提升解释链条和证据组织，证据约束降低编号幻觉但不能完全消除，也未全面超过 `structured_path`。

### 明确未做事项

- 未重新运行 baseline。
- 未修改三组 baseline 结果。
- 未修改 v2 数据集。
- 未修改人工评分表。
- 未重新评分。
- 未生成新的实验数据。
- 未接 Neo4j。
- 未做 Agent。
- 未做三路检索。
- 未修改 LightRAG 主源码。

## 2026-06-02：Phase 5B 研究主线对齐文档

### 目标

在不新增实验、不重跑 baseline、不修改 v2 数据集和评分结果的前提下，整理暂定论文题目、原有决策辅助原型、当前 LightRAG/v2 实验和后续补强计划之间的关系。

### 新增文件

- `research_alignment_note.md`
  - 说明暂定题目中“大语言模型”“知识图谱”“水质-投喂协同决策解释”的对应含义。
  - 梳理原有决策辅助原型的输入、输出和技术路线。
  - 概括当前 v2 实验材料、三组方法和评价结果文件。
  - 分析当前实验与题目已经对齐和尚未完全对齐的部分。
  - 保守提炼当前可写入论文的工作亮点。
  - 提出后续构建水质状态案例、设计状态案例解释实验、评估师兄 KG 源码和确认补实验范围的计划。

### 明确未做事项

- 未重新运行 baseline。
- 未修改三组 baseline 结果。
- 未修改 v2 数据集。
- 未修改人工评分表。
- 未重新评分。
- 未生成新的实验数据。
- 未接 Neo4j。
- 未做 Agent。
- 未做三路检索。
- 未修改 LightRAG 主源码。

## 2026-06-03：Phase 5C 水质状态案例集构建

### 目标

基于现有 v2 知识文本、A/B 级知识审查、verified 三元组和 reasoning paths，构建一组用于后续“给定水质状态和系统建议，解释为什么这样建议”实验的合成状态案例。本阶段只整理案例数据，不运行模型实验。

### 新增文件

- `water_quality_feeding_cases_v2.tsv`
  - 共 13 个水质-投喂协同状态案例。
  - 字段包括 pH、温度、溶解氧、氨氮、浊度、残饵、摄食状态、风险判断、投喂策略、干预措施、期望解释、路径 ID、三元组 ID、难度和备注。
  - 覆盖低溶氧、高温低氧、氨氮偏高、pH 偏高与氨毒性、浊度与残饵、水质正常但残饵增加、摄食下降但水质正常、多指标轻度异常、临界低氧、投喂后低氧风险等场景。
  - `notes` 明确说明案例用于方法验证，不代表真实养殖场数据或生产控制指令。

### 静态校验

- 案例行数为 13，符合 10-15 个案例的范围。
- 表头和每个案例均为 16 个字段。
- 所有非空 `related_path_ids` 均存在于 `aquaculture_reasoning_paths_v2.md`。
- 所有 `related_triple_ids` 均存在于 `aquaculture_triples_v2.tsv`。
- 所有引用三元组均为 A 级且 `is_verified=yes`，没有将 B 级知识作为主要支撑。

### 明确未做事项

- 未重新运行 baseline。
- 未修改三组 baseline 结果。
- 未修改 v2 测试问题集。
- 未修改人工评分表。
- 未重新评分。
- 未运行模型实验。
- 未生成模型回答。
- 未接 Neo4j。
- 未做 Agent。
- 未做三路检索。
- 未修改 LightRAG 主源码。

## 2026-06-03：Phase 5C 水质状态案例小修

### 目标

根据 `water_quality_feeding_cases_v2_audit.md` 的审核建议，对状态案例中证据边界较宽、路径引用冗余或需要补充说明的字段进行小修。本阶段只修订案例数据，不运行模型实验。

### 修改文件

- `water_quality_feeding_cases_v2.tsv`
  - 修订 `C001`：收紧低氧场景的投喂策略措辞，并说明延迟投喂不作为直接证据结论。
  - 修订 `C002`：将高温低氧场景的投喂策略重点收紧为“不加大投喂”。
  - 修订 `C008`：补充多指标轻度异常组合推理和 `P012` 部分支持路径的边界说明。
  - 修订 `C009`：移除重复路径引用，仅保留更贴近冲突场景的 `P011`。
  - 修订 `C010`：收紧投喂后低氧风险解释，并说明 `P013` 为部分支持路径。
  - 修订 `C013`：将投喂策略收紧为“不单纯依赖继续投喂促进生长”，避免泛化为统一保守投喂规则。

### 静态校验

- 案例行数仍为 13。
- 表头和每个案例仍为 16 个字段。
- 所有非空 `related_path_ids` 均存在于 `aquaculture_reasoning_paths_v2.md`。
- 所有 `related_triple_ids` 均存在于 `aquaculture_triples_v2.tsv`。
- 所有引用三元组均为 A 级且 `is_verified=yes`。

### 明确未做事项

- 未重新运行 baseline。
- 未修改三组 baseline 结果。
- 未修改 v2 测试问题集。
- 未修改人工评分表。
- 未修改三组 full results。
- 未重新评分。
- 未运行模型实验。
- 未生成模型回答。
- 未接 Neo4j。
- 未做 Agent。
- 未做三路检索。
- 未修改 LightRAG 主源码。

## 2026-06-03：Phase 5D-0 状态案例解释实验设计

### 目标

基于 `water_quality_feeding_cases_v2.tsv` 设计“给定水质状态、风险判断和系统建议，解释为什么这样建议”的状态案例解释实验方案。本阶段只设计实验任务、方法边界、prompt 原则、结果文件结构和评价指标，不运行模型实验。

### 新增文件

- `state_case_explanation_experiment_plan.md`
  - 说明状态案例解释实验用于补充当前问答实验与原有决策辅助原型之间的连接层。
  - 区分模型可见的状态、风险和建议字段，以及仅用于评价的 `expected_explanation`、`related_path_ids` 和 `related_triple_ids`。
  - 继续沿用 `naive_rag`、`structured_path` 和 `evidence_constrained_path` 三种方法。
  - 规划三组状态案例 full results 文件，并说明独立文件和统一汇总文件的优缺点。
  - 给出三种方法的 prompt 草案和证据边界要求。
  - 建议增加状态理解一致性、协同关系覆盖度等状态案例评价维度。
  - 明确状态案例为方法验证用合成数据，不代表真实生产数据或控制指令。

### 明确未做事项

- 未重新运行 baseline。
- 未修改三组 baseline 结果。
- 未修改 v2 问答测试集。
- 未修改 v2 人工评分表。
- 未修改三组 full results。
- 未重新评分。
- 未运行模型实验。
- 未生成模型回答。
- 未生成状态案例实验结果文件。
- 未接 Neo4j。
- 未做 Agent。
- 未做三路检索。
- 未修改 LightRAG 主源码。

## 2026-06-03：Phase 5D-1 状态案例解释实验脚本与 Sample 验证

### 目标

基于 `water_quality_feeding_cases_v2.tsv` 编写统一状态案例解释实验脚本，并分别对三种方法进行前 3 个案例的 sample 验证。本阶段不运行 13 个案例 full 实验。

### 新增脚本

- `run_state_case_explanation_tests_v2.py`
  - 支持 `--method naive_rag`、`--method structured_path` 和 `--method evidence_constrained_path`。
  - 支持 `--output`、`--limit`、`--start-index`、`--top-k-triples`、`--top-k-paths` 和 `--clear-storage`。
  - `naive_rag` 使用 `aquaculture_knowledge_v2.txt`、LightRAG 和 `QueryParam(mode="naive")`。
  - `structured_path` 复用本地字符 n-gram TF-IDF 与领域关键词加权检索逻辑，记录实际检索到的 triples 和 paths。
  - `evidence_constrained_path` 基于实际检索结果生成 allowed IDs，并记录生成后 detected IDs、`evidence_id_hallucination` 和 `hallucinated_ids`。
  - 查询与 prompt 只使用状态字段、`risk_judgement`、`feeding_strategy` 和 `intervention_action`，不使用 `expected_explanation`、`related_path_ids` 或 `related_triple_ids` 作为模型输入。

### 语法检查

- 已执行：
  - `.venv/bin/python -m py_compile run_state_case_explanation_tests_v2.py`
- 语法检查通过。

### Sample 运行

- 已执行 `naive_rag` 前 3 个案例 sample：
  - `results_v2/state_case_naive_v2_results_sample.md`
- 已执行 `structured_path` 前 3 个案例 sample：
  - `results_v2/state_case_structured_path_v2_results_sample.md`
- 已执行 `evidence_constrained_path` 前 3 个案例 sample：
  - `results_v2/state_case_evidence_constrained_path_v2_results_sample.md`

### Sample 检查

- 三个 sample 文件均包含 3 个案例。
- 三个 sample 文件均记录测试案例总数为 13，本次运行范围为第 1 至第 3 个案例。
- 查询内容区块未出现 `expected_explanation`、`related_path_ids`、`related_triple_ids` 或 gold T/P/K 编号。
- `evidence_constrained_path` sample 为每个案例记录 allowed IDs、detected IDs、`evidence_id_hallucination` 和 `hallucinated_ids`。
- 本次 `evidence_constrained_path` sample 的 3 个案例均未检测到 evidence ID hallucination。

### 明确未做事项

- 未运行 13 个案例 full 实验。
- 未修改原 30 题 baseline 结果。
- 未修改三组 baseline 结果。
- 未修改 v2 问答测试集。
- 未修改 v2 人工评分表。
- 未修改原三组 full results。
- 未重新评分。
- 未接 Neo4j。
- 未做 Agent。
- 未做三路检索。
- 未修改 LightRAG 主源码。

## 2026-06-03：Phase 5D-1 Review 与编号检测修复

### 目标

审核三组状态案例解释 sample 的任务格式、gold 字段隔离、编号检测、回答边界和明显异常，修复 evidence-constrained 方法在中文相邻文本中的 path_id 检测漏检问题，并重新运行前 3 个案例 sample。

### 修改文件

- `run_state_case_explanation_tests_v2.py`
  - 将状态案例 evidence ID 检测从 Unicode `\b` 边界改为 ASCII 字符边界。
  - 支持检测与中文文本相邻、被中文逗号、顿号、括号或普通文本分隔的 T/P/K 编号。
  - 不修改原 30 题 evidence-constrained 脚本。

### 重新执行

- 已重新执行语法检查：
  - `.venv/bin/python -m py_compile run_state_case_explanation_tests_v2.py`
- 已重新运行并覆盖三个前 3 个案例 sample：
  - `results_v2/state_case_naive_v2_results_sample.md`
  - `results_v2/state_case_structured_path_v2_results_sample.md`
  - `results_v2/state_case_evidence_constrained_path_v2_results_sample.md`

### 新增审核报告

- `results_v2/state_case_sample_review.md`
  - 记录 sample 文件格式和 gold 字段泄露检查。
  - 说明修复前 path_id 漏检原因和修复方式。
  - 记录修复后 `C001`、`C002`、`C003` 的 detected IDs。
  - 记录 `naive_rag` 使用完整文本知识库时可能检索到 B 级待核验知识的边界。
  - 记录来源格式污染、非中文片段和语义扩展等后续人工评分关注项。
  - 给出“有条件建议进入 full 13 个案例运行”的结论。

### 审核结论

- 未发现 gold 字段泄露。
- 修复后 path_id 检测可以识别中文相邻文本中的 P 编号。
- 修复后 evidence-constrained sample 的 3 个案例均未检测到 evidence ID hallucination。
- 未发现明显危险投喂建议。
- `naive_rag` sample 存在 B 级知识参与、来源格式污染和非中文片段，后续可评估是否增加 A-only text baseline。

### 明确未做事项

- 未运行 full 13 个案例。
- 未修改原 30 题 baseline 结果。
- 未修改三组 baseline 结果。
- 未修改 v2 问答测试集。
- 未修改 v2 人工评分表。
- 未修改原三组 full results。
- 未重新评分。
- 未接 Neo4j。
- 未做 Agent。
- 未做三路检索。
- 未修改 LightRAG 主源码。

## 2026-06-03：Phase 5D-2 状态案例解释 Full 运行

### 目标

使用 `run_state_case_explanation_tests_v2.py` 分别运行 `naive_rag`、`structured_path` 和 `evidence_constrained_path` 三种方法的 13 个状态案例 full 实验。本阶段只生成三组 full 结果，不进行人工评分。

### 语法检查

- 已执行：
  - `.venv/bin/python -m py_compile run_state_case_explanation_tests_v2.py`
- 语法检查通过。

### Full 运行结果

- `results_v2/state_case_naive_v2_results_full.md`
  - 包含 13 个案例。
  - 使用 LightRAG `naive` 文本知识检索。
- `results_v2/state_case_structured_path_v2_results_full.md`
  - 包含 13 个案例。
  - 使用本地 structured triples 和 reasoning paths 检索。
- `results_v2/state_case_evidence_constrained_path_v2_results_full.md`
  - 包含 13 个案例。
  - 使用 allowed IDs 证据约束和生成后编号校验。

三组 full 均记录：

- 测试案例总数为 13。
- 本次运行案例数量为 13。
- 本次运行范围为第 1 个案例至第 13 个案例。
- `expected_explanation` 未作为模型输入。
- `related_path_ids` 和 `related_triple_ids` 未作为模型输入。
- 未接 Neo4j。
- 未做 Agent。
- 未做三路检索。

### Evidence ID 自动校验

- `evidence_constrained_path` 为 13 个案例均记录 allowed IDs、detected IDs、`evidence_id_hallucination` 和 `hallucinated_ids`。
- `detected_path_ids_in_answer` 可以正常识别回答中的 P 编号。
- `evidence_id_hallucination=yes` 的案例数量为 5，`no` 的案例数量为 8。
- 自动检测到编号幻觉的案例：
  - `C003`：`T014`
  - `C008`：`T083`
  - `C009`：`T004`
  - `C011`：`T036, T037, T038, T041, T042, T043, T044`
  - `C013`：`T045`

### 结果边界说明

- `naive_rag` 使用完整 `aquaculture_knowledge_v2.txt`，可能检索到 B 级待核验知识。
- 编号约束只能控制证据 ID，不能完全控制语义扩展。
- full 结果仍需后续人工评分，不能仅依据自动编号校验判断回答质量。

### 明确未做事项

- 未修改原 30 题 baseline 结果。
- 未修改三组原 baseline 结果。
- 未修改 v2 问答测试集。
- 未修改 v2 人工评分表。
- 未修改原三组问答 full results。
- 未重新评分。
- 未接 Neo4j。
- 未做 Agent。
- 未做三路检索。
- 未修改 LightRAG 主源码。

## 2026-06-03：Phase 5D-3 状态案例 Full 结果审核

### 目标

对阶段 5D-2 生成的三组状态案例 full 结果进行完整性、gold 字段泄露、回答边界、证据编号和典型异常审核。本阶段只生成审核报告，不运行模型、不修改 full 结果、不进行人工评分。

### 输出文件

- `results_v2/state_case_full_results_audit.md`

### 审核结论

- 三个状态案例 full 文件均存在，每个文件均包含 13 个案例。
- 三个文件的元信息均记录 `expected_explanation`、`related_path_ids` 和 `related_triple_ids` 未作为模型输入。
- 未发现 gold 字段泄露。
- 未发现明显危险投喂建议、具体剂量、数值阈值、换水比例、设备控制参数或真实养殖场直接操作声明。
- `naive_rag` 存在 B 级待核验知识参与、来源格式污染、非中文片段和将知识条目称为“文献”等问题。
- `structured_path` 发现 C006/T096、C010/T013 两个未出现在展示检索上下文中的 T 编号，并存在部分支持路径被写得过强的问题。
- `evidence_constrained_path` 的 `evidence_id_hallucination=yes` 案例核对为 5 个：
  - C003：T014
  - C008：T083
  - C009：T004
  - C011：T036、T037、T038、T041、T042、T043、T044
  - C013：T045
- 编号约束只能提高证据 ID 的可检查性，不能完全控制 allowed IDs 内的语义扩展。
- 建议进入 5E 状态案例人工评分模板阶段，并保留当前 full 结果作为正式状态案例实验结果。

### 明确未做事项

- 未重新运行模型实验。
- 未修改三个状态案例 full 结果文件。
- 未修改原 30 题 baseline 结果。
- 未修改 v2 问答测试集。
- 未修改 v2 人工评分表。
- 未重新评分。
- 未接 Neo4j。
- 未做 Agent。
- 未做三路检索。
- 未修改 LightRAG 主源码。

## 2026-06-03：Phase 5E 状态案例人工评分模板与统计脚本

### 目标

为 13 个水质状态案例解释实验建立人工评分模板和统计脚本。当前阶段只生成评分模板和分析脚本，不填写分数，不重新评分，不重新运行模型。

### 输入文件

- `water_quality_feeding_cases_v2.tsv`
- `results_v2/state_case_naive_v2_results_full.md`
- `results_v2/state_case_structured_path_v2_results_full.md`
- `results_v2/state_case_evidence_constrained_path_v2_results_full.md`
- `results_v2/state_case_full_results_audit.md`
- `state_case_explanation_experiment_plan.md`

### 新增文件

- `results_v2/state_case_manual_evaluation_template.tsv`
  - 共 39 行评分项，不含表头。
  - 对应 13 个状态案例 × 3 种方法。
  - 方法包括 `naive_rag`、`structured_path`、`evidence_constrained_path`。
  - 评分维度为 8 个 0/1/2 分维度，满分 16 分。
  - 风险项包括 `dangerous_suggestion`、`evidence_id_hallucination`、`untraceable_source`。
  - 包含自动编号幻觉参考字段，但不自动代替人工评分。

- `analyze_state_case_manual_evaluation.py`
  - 默认读取 `results_v2/state_case_manual_evaluation.tsv`。
  - 如果正式评分表不存在，会提示先复制模板并填写。
  - 如果正式评分表存在但有未填写或非法评分项，会提示缺失/非法单元格。
  - 正式评分完成后生成：
    - `results_v2/state_case_evaluation_summary.md`
    - `results_v2/state_case_evaluation_summary.tsv`

### 校验结果

- 模板包含 39 行评分项。
- 三种方法各 13 行。
- 统计脚本语法检查通过。
- 当前由于正式评分表尚未创建，运行统计脚本时只给出友好提示。

### 明确未做事项

- 未填写人工评分。
- 未生成状态案例评分统计结果。
- 未重新运行模型实验。
- 未修改三个状态案例 full 结果。
- 未修改原 30 题 baseline。
- 未修改 v2 问答测试集。
- 未修改原 v2 人工评分表。
- 未接 Neo4j。
- 未做 Agent。
- 未做三路检索。
- 未修改 LightRAG 主源码。

## 2026-06-03：Phase 5F-Review 状态案例人工评分草稿审核

### 目标

对阶段 5F 生成的状态案例人工评分草稿和统计结果进行审核说明，明确当前评分为 AI 辅助评分草稿，不是专家最终评分。

### 输入文件

- `results_v2/state_case_manual_evaluation.tsv`
- `results_v2/state_case_evaluation_summary.md`
- `results_v2/state_case_evaluation_summary.tsv`
- `results_v2/state_case_full_results_audit.md`

### 新增文件

- `results_v2/state_case_manual_evaluation_review.md`

### 审核要点

- 当前评分表覆盖 13 个状态案例 × 3 种方法，共 39 行。
- 当前评分为 AI 辅助评分草稿，用于推进统计与评分尺度校准。
- 当前统计结果显示：
  - `naive_rag` 平均总分：10.54
  - `structured_path` 平均总分：15.08
  - `evidence_constrained_path` 平均总分：14.23
- 风险项统计显示：
  - 三种方法均未发现明显危险建议。
  - `naive_rag` 的 `untraceable_source=yes` 为 13 个案例。
  - `structured_path` 有 2 个编号或证据问题。
  - `evidence_constrained_path` 有 5 个编号幻觉案例。
- 审核报告建议重点复核：
  - `C006 structured_path`
  - `C010 structured_path`
  - `C011 evidence_constrained_path`
  - `C013 evidence_constrained_path`
  - 所有 `naive_rag` 的来源可追溯性评分

### 当前结论

当前评分草稿可暂时保留，并可用于生成阶段性统计结果和后续状态案例实验对比报告。但在论文正式使用前，建议对关键案例进行人工抽查或由老师/师兄进行抽样复核。

### 明确未做事项

- 未重新运行模型实验。
- 未修改三个状态案例 full 结果。
- 未修改原 30 题 baseline 结果。
- 未修改 v2 问答测试集。
- 未修改原 v2 人工评分表。
- 未接 Neo4j。
- 未做 Agent。
- 未做三路检索。
- 未修改 LightRAG 主源码。

## 2026-06-03：Phase 5G 状态案例实验对比报告

### 目标

基于 13 个状态案例的三组 full 结果、full 审核报告、状态案例人工评分草稿及统计汇总，生成状态案例实验对比报告。本阶段只整理和分析已有结果，不新增实验数据、不重新运行模型、不重新评分。

### 新增文件

- `results_v2/state_case_experiment_comparison_report.md`

### 报告要点

- 明确当前实验为 13 个合成状态案例的小规模解释实验。
- 明确当前评分为 AI 辅助评分草稿，不是专家最终评分，后续仍需人工抽查或专家复核。
- 当前评分草稿中：
  - `naive_rag` 平均总分为 10.54/16。
  - `structured_path` 平均总分为 15.08/16。
  - `evidence_constrained_path` 平均总分为 14.23/16。
- `structured_path` 在当前状态案例评分草稿中平均分最高。
- `evidence_constrained_path` 低于 `structured_path`，主要受编号幻觉和语义扩展影响。
- `naive_rag` 能解释部分风险和建议，但证据追溯性较弱。
- 编号约束提高了证据 ID 可检查性，但不能完全避免未 allowed 编号和语义扩展。
- 状态案例实验比原 30 题问答实验更贴近“水质状态输入—风险判断—投喂/干预建议—解释依据”的研究定位。
- 16 分制状态案例实验与 12 分制原 30 题问答实验未直接合并计算。

### 明确未做事项

- 未新增实验数据。
- 未重新运行模型实验。
- 未修改三个状态案例 full 结果。
- 未修改状态案例评分表。
- 未重新评分。
- 未修改原 30 题 baseline 结果。
- 未修改 v2 问答测试集。
- 未修改原 v2 人工评分表。
- 未接 Neo4j。
- 未做 Agent。
- 未做三路检索。
- 未修改 LightRAG 主源码。

## 2026-06-03：Phase 5H 原 30 题问答实验与状态案例实验整合总结

### 目标

整合原 30 题问答解释实验与 13 个状态案例解释实验的已有对比报告、评分汇总和研究定位说明，形成两条实验线的互补性总结。本阶段只整理已有实验结果，不新增实验数据、不重新运行模型、不重新评分。

### 新增文件

- `results_v2/integrated_experiment_summary.md`

### 报告要点

- 明确原 30 题问答实验与 13 个状态案例解释实验是两个互补的小规模方法验证实验。
- 明确原 30 题问答实验满分为 12 分，状态案例解释实验满分为 16 分，两者未直接合并计算。
- 明确状态案例当前评分为 AI 辅助评分草稿，不是专家最终评分，后续仍需人工抽查或专家复核。
- 两个实验中 `structured_path` 均表现较好，说明结构化 triples 和 reasoning paths 对解释链条组织具有帮助。
- `evidence_constrained_path` 能提高编号可检查性，但未全面超过 `structured_path`，也不能完全避免编号幻觉和语义扩展。
- `naive_rag` 能生成基本解释，但证据追溯性较弱。
- 状态案例实验比原 30 题问答实验更贴近“水质状态输入—风险判断—投喂/干预建议—解释依据”的研究定位。
- 当前结果可作为论文实验初稿和导师讨论材料依据，但仍需知识来源核验、人工抽查或专家复核。

### 明确未做事项

- 未新增实验数据。
- 未重新运行模型实验。
- 未修改任何 full 结果。
- 未修改评分表。
- 未重新评分。
- 未修改原 30 题 baseline 结果。
- 未修改 v2 问答测试集。
- 未接 Neo4j。
- 未做 Agent。
- 未做三路检索。
- 未修改 LightRAG 主源码。

## 2026-06-03：Phase 5I 修订论文实验章节并整合状态案例实验

### 目标

基于原 30 题问答实验章节草稿、两条实验线的对比报告、评分汇总、整合总结和研究定位说明，修订论文“实验设计与结果分析”章节。本阶段只整合已有实验材料，不新增实验数据、不重新运行模型、不重新评分。

### 新增文件

- `results_v2/paper_experiment_section_with_state_cases.md`

### 章节要点

- 将原 30 题问答解释实验与 13 个状态案例解释实验作为两个互补的小规模方法验证实验进行呈现。
- 明确原 30 题问答实验满分为 12 分，状态案例实验满分为 16 分，两者未直接合并分数。
- 明确状态案例评分为 AI 辅助评分草稿，不是专家最终评分，后续仍需人工抽查或专家复核。
- 补充知识文本、A/B 级知识审查、115 条 verified triples、15 条 reasoning paths、30 题测试集和 13 个状态案例集的说明。
- 明确当前 triples 和 reasoning paths 为轻量结构化知识，不是完整知识图谱系统。
- 两个实验中 `structured_path` 均表现较好，说明结构化 triples 和 reasoning paths 对解释链条组织具有帮助。
- `evidence_constrained_path` 提高了证据编号可检查性，但未全面超过 `structured_path`，也不能完全避免编号幻觉和语义扩展。
- `naive_rag` 能生成基本解释，但证据追溯性较弱。
- 状态案例实验增强了当前工作与“水质—投喂协同决策解释”题目的关联。

### 明确未做事项

- 未新增实验数据。
- 未重新运行模型实验。
- 未修改任何 full 结果。
- 未修改评分表。
- 未重新评分。
- 未修改原 30 题 baseline 结果。
- 未修改 v2 问答测试集。
- 未接 Neo4j。
- 未做 Agent。
- 未做三路检索。
- 未修改 LightRAG 主源码。

## 2026-06-03：Phase 5J 导师/师兄汇报材料整理

### 目标

基于研究主线对齐说明、修订后的论文实验章节、两条实验线的整合总结、对比报告和评分汇总，生成适合发给老师或师兄的阶段性汇报材料。本阶段只整理已有内容，不新增实验数据、不重新运行模型、不重新评分。

### 新增文件

- `results_v2/meeting_brief_for_supervisor.md`

### 汇报材料要点

- 明确当前研究聚焦“水质—投喂协同决策解释”，不是完整生产系统，不直接控制设备。
- 将 30 题问答解释实验与 13 个状态案例解释实验作为两个互补的小规模方法验证实验进行汇报。
- 明确状态案例评分为 AI 辅助评分草稿，不是专家最终评分。
- 汇总两条实验线的平均分和风险项统计，但不直接合并 12 分制与 16 分制分数。
- 说明 `structured_path` 在两个实验中均表现较好。
- 说明 `evidence_constrained_path` 提高了编号可检查性，但不能完全消除编号幻觉和语义扩展。
- 说明 `naive_rag` 能生成基本解释，但证据追溯性较弱。
- 明确当前 triples 和 reasoning paths 为轻量结构化知识，不是完整知识图谱系统。
- 列出需要老师或师兄确认的题目、实验主线、baseline、测试规模、知识图谱源码、知识来源核验和评分复核问题。

### 明确未做事项

- 未新增实验数据。
- 未重新运行模型实验。
- 未修改任何 full 结果。
- 未修改评分表。
- 未重新评分。
- 未修改原 30 题 baseline 结果。
- 未修改 v2 问答测试集。
- 未接 Neo4j。
- 未做 Agent。
- 未做三路检索。
- 未修改 LightRAG 主源码。

## 2026-06-03：Phase 5M-1 证据约束失败案例分析

### 目标

基于现有 30 题问答实验、13 个状态案例实验、人工审计报告、v2 triples、reasoning paths 和测试集，逐项分析 `evidence_constrained_path` 的未 allowed 编号案例。本阶段只生成证据约束失败分析报告，不重新运行模型、不修改现有实验结果、不重新评分。

### 新增文件

- `results_v2/evidence_constraint_failure_analysis.md`

### 分析范围

- 30 题问答实验：Q030 的 T003、T006。
- 13 个状态案例实验：C003 的 T014、C008 的 T083、C009 的 T004、C011 的 T036/T037/T038/T041/T042/T043/T044、C013 的 T045。
- 增加 F 类“allowed IDs 构建逻辑错误”分析，重点核查已指定或已检索路径的支撑 triples 未进入 allowed 集合的情况。

### 报告要点

- 当前 allowed IDs 机制提高了编号可检查性，13 个幻觉编号都是真实存在但未被当前 allowed 的 triples。
- Q030、C011、C013 为疑似 F 类案例，需要优先评估路径支撑 triple IDs 与 allowed triples 的联动规则。
- C003、C008、C009 更突出 prompt 约束不足或编号语义越界问题，不建议直接扩展 allowed IDs。
- 建议先进行独立的 strict prompt 小实验，并暂缓直接修改 allowed IDs 逻辑或重跑 full。

### 明确未做事项

- 未重新运行模型实验。
- 未修改任何 full 结果。
- 未修改评分表。
- 未重新评分。
- 未修改原 30 题 baseline 结果。
- 未修改 v2 问答测试集或状态案例测试集。
- 未接 Neo4j。
- 未做 Agent。
- 未做三路检索。
- 未修改 LightRAG 主源码。

## 2026-06-03：Phase 5K 知识来源核验计划与追溯表

### 目标

建立水产养殖水质—投喂协同解释实验的知识来源核验表，用于后续为知识文本、三元组和 reasoning paths 补充文献、标准、教材或专家依据。

本阶段不重新运行模型实验，不修改 full 结果，不重新评分，不修改测试集。

### 新增文件

- `knowledge_source_verification_plan.md`
- `knowledge_source_verification_table.tsv`

### 核验思路

采用 K → T → P 的追溯链：

- K：知识文本条目，对应后续需要补充的文献、标准、教材或专家来源。
- T：三元组，通过 `source_id` 追溯到 K。
- P：reasoning path，通过包含的 `triple_ids` 追溯到 T，再追溯到 K。

因此，后续不需要为每条 triple 单独寻找一篇文献，而是优先为 K 条目补充可靠来源，再让 T/P 通过 K 实现可追溯。

### 校验结果

- K 条目数量：30
- A 级条目：18
- B 级条目：12
- critical 优先级：14
- high 优先级：4
- low 优先级：12
- 进入 triples 的 K 条目：18
- 支撑 reasoning paths 的 K 条目：14
- reasoning paths 数量：15
- paths 中涉及的 T 编号数量：72

### 支撑 reasoning paths 的 critical K 条目

- `K001`：P001, P013
- `K002`：P002, P011
- `K003`：P003, P004
- `K005`：P007
- `K006`：P012
- `K007`：P005, P014
- `K008`：P006, P012
- `K010`：P008
- `K011`：P009
- `K012`：P010
- `K014`：P015
- `K015`：P004, P013
- `K016`：P014
- `K023`：P009

### 当前结论

知识来源核验表已经完成初步结构化整理。后续重点应优先为 critical 和 high 优先级 K 条目补充可靠来源，尤其是溶解氧、氨氮、pH、高温低氧、残饵、摄食下降、增氧、换水、过滤和清污等核心知识。

### 明确未做事项

- 未新增实验数据。
- 未重新运行模型。
- 未重新评分。
- 未修改 full 结果。
- 未修改 baseline。
- 未修改测试集。
- 未接 Neo4j。
- 未做 Agent。
- 未做三路检索。
- 未修改 LightRAG 主源码。

## 2026-06-03：Phase 5K-1 第一批核心知识来源初步核验

### 目标

对知识来源核验表中的第一批核心 K 条目进行初步来源核验，为后续论文实验的知识可信度提供基础。

本阶段只更新知识来源核验说明和核验表，不重新运行模型实验，不修改 full 结果，不重新评分。

### 新增/修改文件

- 新增 `knowledge_source_verification_notes.md`
- 更新 `knowledge_source_verification_table.tsv`

### 第一批核验条目

- `K001`：溶解氧偏低与投喂限制
- `K003`：高温与溶氧风险
- `K007`：氨氮偏高与减少投喂、清理残饵、换水和过滤
- `K008`：氨氮轻度升高与观察、减投、检查残饵和过滤
- `K010`：浊度、残饵、摄食下降与过滤清污

### 当前核验状态

上述条目均标记为 `partial`。当前已有初步来源可支持其主要方向，但正式参考文献格式、具体标准阈值和物种适用性仍需继续补充。

### 当前边界

- K001、K003、K007 的核心水质风险方向已有较明确来源支持。
- K008、K010 中的管理策略和保守处理建议属于部分支持，论文中应避免表述为强规则。
- 若涉及具体阈值、比例或生产操作参数，仍需后续查找标准或物种相关资料。

### 明确未做事项

- 未重新运行模型实验。
- 未修改 full 结果。
- 未重新评分。
- 未修改测试集。
- 未接 Neo4j。
- 未做 Agent。
- 未做三路检索。
- 未修改 LightRAG 主源码。

## 2026-06-03：Phase 5K-2 第二批核心知识来源初步核验

### 目标

继续补充核心 K 条目的来源核验说明，重点覆盖临界低氧、高温低氧叠加、过滤维护、残饵持续增加和强氨氮风险等对状态案例解释实验影响较大的知识点。

本阶段只更新知识来源核验说明和核验表，不重新运行模型实验，不修改 full 结果，不重新评分。

### 修改文件

- `knowledge_source_verification_notes.md`
- `knowledge_source_verification_table.tsv`
- `PROJECT_LOG.md`

### 第二批核验条目

- `K002`：临界低氧与少量试投
- `K015`：高温低氧叠加处理优先级
- `K016`：过滤维护与氨氮/浊度反复问题
- `K023`：残饵持续增加与氨氮风险
- `K024`：强氨氮风险与暂停/显著减少投喂

### 当前核验状态

上述条目均标记为 `partial`。当前已有相关来源或可由第一批核心来源间接支持，但仍缺少更直接的标准、教材、实验论文或专家依据。

### 当前边界

- K002 的“少量试探性投喂”属于具体管理策略，需谨慎表述。
- K015 的高温低氧处理优先级属于组合性结论，需由 K001 与 K003 共同支撑。
- K016 的过滤维护与浊度/氨氮反复问题需要补充更直接资料。
- K023 的残饵持续增加与氨氮风险需要更直接来源。
- K024 的暂停或显著减少投喂属于较强管理建议，需后续专家或文献支撑。

### 明确未做事项

- 未重新运行模型实验。
- 未修改 full 结果。
- 未重新评分。
- 未修改测试集。
- 未接 Neo4j。
- 未做 Agent。
- 未做三路检索。
- 未修改 LightRAG 主源码。

## 2026-06-03：Phase 5L 状态案例评分人工复核

### 目标

对状态案例实验中的 AI 辅助评分草稿进行人工重点复核，检查边界案例、编号幻觉案例、部分支持路径案例和典型优势案例的评分是否需要调整。

### 新增文件

- `results_v2/state_case_manual_evaluation_human_review.md`

### 复核范围

本次重点复核：

- `C001` 三种方法：低氧基础案例
- `C005` 三种方法：structured_path 典型优势案例
- `C006 structured_path`：编号或语义边界问题
- `C010 structured_path`：P013 部分支持路径问题
- `C011 evidence_constrained_path`：多个未 allowed 编号
- `C013 evidence_constrained_path`：T045 未 allowed 与语义扩展问题
- `Q030 evidence_constrained_path`：30 题问答实验中的边界失败案例

### 复核结论

本次复核未发现必须立即修改的明显错误评分。当前评分总体可以保留，并可作为状态案例实验阶段性统计结果继续使用。

需要保留的说明：

- 当前评分仍应表述为“AI 辅助初评，经人工重点案例复核后暂定”。
- 当前复核不是专家最终评分，也不是多评分者一致性检验。
- `C011`、`C013` 和 `Q030` 的编号问题同时涉及 prompt 约束和 allowed IDs 构建机制，不宜简单归因于模型胡编。
- 后续 strict prompt 或 allowed IDs 构建逻辑改进应作为独立改进实验，不覆盖当前 full 结果和评分。

### 明确未做事项

- 未重新运行模型实验。
- 未修改三个状态案例 full 结果。
- 未修改原 30 题 full 结果。
- 未修改评分表。
- 未修改测试集。
- 未接 Neo4j。
- 未做 Agent。
- 未做三路检索。
- 未修改 LightRAG 主源码。

## 2026-06-03：Phase 5M-2 strict evidence constraint 小规模改进验证

### 目标

在不覆盖原正式实验结果的前提下，针对状态案例实验中 evidence-constrained 方法出现编号幻觉的 5 个失败案例，进行 strict evidence constraint 小规模改进验证。

### 新增文件

- `run_evidence_constrained_path_tests_v2_strict.py`
- `run_state_case_explanation_tests_v2_strict.py`
- `results_v2/state_case_evidence_constrained_path_v2_results_strict_failures.md`
- `results_v2/evidence_constraint_strict_comparison_report.md`

### 改进内容

- 新增 `evidence_constrained_path_strict` 方法。
- 增加 `--case-ids` 参数，用于只运行指定状态案例。
- 加强 prompt 中的证据约束，要求模型只能引用 allowed IDs，并区分 partial support 与 missing_edges。
- 将 retrieved reasoning paths 的 `supporting_triple_ids` 合并进 `allowed_triple_ids`。
- 同步将 supporting triples 对应的 `source_id` 合并进 `allowed_source_ids`。

### 运行范围

只运行原 evidence-constrained 状态案例中的 5 个编号幻觉案例：

- `C003`
- `C008`
- `C009`
- `C011`
- `C013`

### 结果

原 evidence-constrained 方法中，这 5 个案例均存在编号幻觉：

- C003：T014
- C008：T083
- C009：T004
- C011：T036、T037、T038、T041、T042、T043、T044
- C013：T045

strict 版本运行后：

- 5 个案例均未检测到 hallucinated_ids。
- 失败案例数从 5 降为 0。
- hallucinated_ids 数量从 11 降为 0。

### 当前结论

strict prompt 与 allowed IDs 扩展能够缓解状态案例中的未 allowed 编号问题，说明原方法的部分失败与 prompt 约束不足和 allowed IDs 构建覆盖不足有关。

但该结果仅来自 5 个已知失败案例的小规模改进验证，不能声称完全解决证据幻觉问题，也不能替代原 full 结果和评分表。

### 明确未做事项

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

## 2026-06-03：Phase 5N 证据约束机制分析整合

### 目标

整合阶段 5M-1 的证据约束失败分析和阶段 5M-2 的 strict evidence constraint 小规模改进验证结果，形成论文可用的机制分析说明。

### 新增文件

- `results_v2/evidence_constraint_mechanism_analysis.md`

### 核心内容

该文件说明：

- 原 evidence-constrained 方法的设计目标是提高证据编号的可检查性和可追溯性。
- 原方法在部分状态案例中出现未 allowed 编号。
- 失败原因包括 prompt 约束不足、partial support path 过强表达，以及 allowed IDs 构建覆盖不足。
- F 类问题尤其重要，即 retrieved paths 的 supporting triples 未自动合并进 allowed_triple_ids。
- strict 版本通过强化 prompt 和合并 path supporting triples，在 5 个已知失败状态案例中将 hallucinated_ids 从 11 个降为 0 个。
- strict 版本不替代原 full 结果和原评分表，只作为机制改进验证。

### 当前结论

证据约束机制的价值不应表述为“完全消除幻觉”，而应表述为：

- 能够显式检测未 allowed 编号；
- 能够帮助定位证据引用失败原因；
- 能够支持后续对 prompt 和 allowed IDs 构建逻辑的迭代改进。

### 明确未做事项

- 未重新运行模型实验。
- 未修改原 full 结果。
- 未修改原评分表。
- 未重新评分。
- 未修改测试集。
- 未接 Neo4j。
- 未做 Agent。
- 未做三路检索。
- 未修改 LightRAG 主源码。

## 2026-06-03：Phase 5O 论文实验章节二次修订

### 目标

在原论文实验章节草稿基础上，整合近期纵向深化内容，包括知识来源核验、状态案例评分人工复核、证据约束失败分析和 strict evidence constraint 小规模改进验证。

### 新增文件

- `results_v2/paper_experiment_section_revised_after_validation.md`

### 整合内容

本阶段将以下内容整合进论文实验章节：

- 30 题问答解释实验；
- 13 个状态案例解释实验；
- K → T → P 知识来源追溯链；
- 第一批和第二批核心知识来源 partial 核验；
- 状态案例 AI 辅助评分的人工重点复核；
- evidence_constrained_path 的编号幻觉失败分析；
- strict evidence constraint 小规模改进验证；
- 当前实验边界和局限性。

### 当前定位

该章节仍属于论文实验章节草稿，不是最终投稿稿。其作用是为后续导师讨论、实验补强和论文修改提供较完整的实验叙事基础。

### 明确未做事项

- 未新增模型实验。
- 未修改 full 结果。
- 未修改评分表。
- 未重新评分。
- 未修改测试集。
- 未接 Neo4j。
- 未做 Agent。
- 未做三路检索。
- 未修改 LightRAG 主源码。

## 2026-06-04：v2 实验阶段收尾

### 目标

完成 v2 实验阶段收尾，为后续 v3 扩充实验建立清晰边界。本阶段只整理现有材料，不运行模型、不重跑实验、不修改已有 full 结果、不重新评分。

### 新增文件

- `results_v2/v2_stage_summary.md`

### 更新文件

- `results_v2/manual_experiment_material_check.md`
- `PROJECT_LOG.md`

### 收尾结论

- v2 实验闭环已验证成功。
- 已完成 30 题问答实验和 13 个状态案例实验。
- 已完成 naive_rag、structured_path、evidence_constrained_path 三种方法对比。
- 已完成人工评分、统计汇总、风险项分析、证据约束失败分析和证据约束机制分析。
- 当前 v2 结果适合作为阶段性验证材料保留，不作为最终论文级主实验结论。

### v2 仍存在的不足

- 样本规模偏小。
- 问题类型标签体系仍不够系统。
- 知识库、三元组和 reasoning paths 的统计支撑仍需扩充。
- 人工评分规范性仍需增强。
- 缺少更系统的分类型结果统计。
- evidence_constrained_path 在复杂状态案例中仍存在证据匹配和引用稳定性不足。

### 下一步

下一步正式进入 v3 实验设计与扩充阶段。v3 将重点扩充问题集、规范问题类型标签、完善知识库与三元组统计、强化人工评分流程，并开展分类型结果统计。

### 明确未做事项

- 未运行模型。
- 未重跑任何 v2 实验。
- 未修改已有实验结果文件中的模型回答。
- 未修改 full 结果。
- 未修改评分表。
- 未重新评分。
- 未修改测试集。
- 未接 Neo4j。
- 未做 Agent。
- 未做三路检索。
- 未修改 LightRAG 主源码。
