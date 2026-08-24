# LightRAG 项目规模与实验资产盘点（同行比较版 v1）

审计时间：2026-08-19T14:28:28+0800  
项目根目录：`/Users/cuihuafang/projects/LightRAG`  
分支：`aquaculture-v2-experiments`  
HEAD：`305844e9c50c16e91c9722f293882cf7dbbd9d6d`  
审计性质：只读静态盘点；未联网、未调用 API、未执行实验、未读取或使用 FORMAL_TEST 语义内容进行任何优化。  
计数规则：同一指标优先采用当前项目索引、冻结清单和正式执行包；历史版本只用于追溯。遇到无法安全语义去重或缺少统一口径时，明确标记为 `NOT_RELIABLY_MEASURABLE` 或“可验证下界”。

## 1. Repository Snapshot and Audit Boundary

审计前工作树干净。权威路由文件 `RESEARCH_PROJECT_INDEX.md`（更新于 2026-08-18）将当前正式研究链定义为 NR、SP、EC 三路径，并指向 formal synthesis v2、cluster statistics、thesis draft、formal execution result（93 cells）和 final method freeze v5。正式快照标签为 `aquaculture-formal-three-path-v1.0.0`。

本报告仅做文件系统、Git 元数据、已有 JSON/JSONL/TSV/Markdown、GraphML、向量库和 Python 源码的静态计数。没有重建知识库、重新检索、重新生成答案、重新评分或补跑统计。唯一新建文件就是本报告。

存在一项需要按时间顺序解释的状态冲突：

- 较早的 `results_v3/r2_formal_experiment_scope/r2_formal_experiment_scope_split_and_freeze_report_v1.md` 将正式冻结状态写为 `NOT_YET_AUTHORIZED`。
- 后续 `RESEARCH_PROJECT_INDEX.md`、`formal_lightrag_kb_freeze_manifest_v1.json`（状态 `FROZEN`）、正式执行结果和正式标签证明该状态已被后续流程取代。
- 因此，R2 文件仅作为题目元数据和早期治理记录使用；当前状态以较新的冻结清单和正式结果为准。

主要口径限制：项目存在多个版本化目录、快照、审阅包和复制件。所有“全历史总量”均优先按可验证的独立记录去除已确认复制件，但不能证明不存在未落盘调用、缓存复用或未标记重试，所以不把它们表述为绝对总数。

## 2. Raw Corpus Inventory

### 2.1 严格语料范围

本报告把研究原始语料定义为 `source/`、`source fulltexts/` 中的 PDF，以及根目录两个历史 LightRAG 汇编式导入文本 `aquaculture_knowledge.txt` 和 `aquaculture_knowledge_v2.txt`。README、模板、工作簿、题目文件、验证笔记和结果文件不算原始语料。

| 类型 | 文件数 | 字节数 | 本地可提取字符数 | SHA-256 唯一数 | 说明 |
|---|---:|---:|---:|---:|---|
| `source/` PDF | 11 | — | — | 11 | 定向收集、背景或辅助候选材料 |
| `source fulltexts/` PDF | 28 | — | — | 28 | 全文工作集 |
| PDF 合计 | 39 | 78,017,323 | 2,087,725 | 39 | 39 个逻辑出版物/文档；提取无失败、无空 PDF |
| 历史汇编 TXT | 2 | 26,046 | 9,666 | 2 | LightRAG 历史导入材料，不是新增独立出版物 |
| 物理语料总计 | **41** | **78,043,369** | **2,097,391** | **41** | 39 PDF + 2 派生汇编文本 |

因此需要区分三个数：`RAW_SOURCE_FILES=41`；按文件哈希去重后的 source artifacts 仍为 41；独立逻辑出版物/文档为 39，另有 2 个派生汇编导入文本。跨版本问题的“语义级独立来源”不能仅靠哈希继续合并，但本批 PDF 没有字节级重复。

### 2.2 正式子集与非正式材料

正式 source registry 有 18 行、18 个唯一相对路径、18 个唯一 SHA-256。其 PDF 合计 40,410,918 字节、258 页、942,722 个可提取字符。其余 21 个 PDF 合计 37,606,405 字节、1,145,003 个可提取字符。

18 个正式来源是 39 个 PDF 逻辑文档中的**正式准入子集**，不是整个语料库。未进入正式 registry 的 21 个 PDF 不能一概称为“被拒绝”：它们在项目中承担候选发现、工作证据、背景或辅助材料角色，只是没有进入当前冻结的正式证据层。

按研究语义估计，曾被 LightRAG 表示的逻辑来源为 20：两个历史汇编导入文档，以及正式工作区中按 claim projection 表示的 18 个正式出版物。正式工作区导入的是 104 个 claim-level projection chunk，而不是直接把 18 个 PDF 当作原始 chunks；因此该指标置信度为中等。通用演示用 `rag_storage` 不计入研究来源。

没有冻结的统一 tokenizer 和统一“语料 token”定义；检索使用的 BGE tokenizer 也不等价于可同行比较的生成 token 口径。因此 `TOTAL_TOKENS=NOT_RELIABLY_MEASURABLE`。

## 3. Knowledge Base Inventory

静态扫描确认 4 个实际存储/工作区实例。正式 build A 和 build B 是字节一致的可复现性见证副本，不另计为独立在线 KB 实例。

| 实例 | 角色 | 逻辑来源文档 | chunks | entity vectors / graph nodes | relation vectors / graph edges | chunk vectors |
|---|---|---:|---:|---:|---:|---:|
| `rag_storage` | 上游/开发演示 | 1 | 1 | 0 / 0 | 0 / 0 | 1 |
| `rag_storage_aquaculture` | 历史研究实例 | 1 | 1 | 15 / 16 | 17 / 17 | 1 |
| `rag_storage_aquaculture_v2` | 历史、已被后续正式链取代 | 1 | 7 | 189 / 229 | 119 / 119 | 7 |
| `results_v3/formal_lightrag_kb/lightrag_workspace_v1` | 当前正式、冻结 | 18 | 104 | 366 / 366 | 728 / 728 | 104 |

最大的历史图实例是 `rag_storage_aquaculture_v2`，有 229 nodes、119 edges。当前正式图更大，有 366 nodes、728 edges。

正式包的直接记录计数如下：

- sources：18；claims：104；evidence supports：208；transactions：104。
- retrieval records：104；evidence sidecar records：104。
- graph nodes：366；graph edges：728。
- 节点类型：`EVIDENCE_SUPPORT=208`、`CLAIM=104`、`DATASET_FAMILY=18`、`INDEPENDENCE_CLUSTER=18`、`SOURCE=18`。
- 边类型：`LOCATED_IN=208`、`SUPPORTS=208`、`ASSERTS=104`、`BELONGS_TO_CLUSTER=104`、`BELONGS_TO_DATASET_FAMILY=104`。

104 个 transactions 不是额外图节点。104 个正式 chunks 是“一项 claim 一个 projection chunk”，不能与历史原始文档切块直接比较。正式 adapter 构造的是可追溯 authority nodes，而非一般开放域 NER 图谱。

## 4. Question Set Inventory

为避免接触受保护测试语义，本节只使用题目 ID、版本、split、role、archetype、cluster 和现有清单中的计数元数据。

| 资产 | 题目对象数 | 说明 |
|---|---:|---|
| v1 `test_questions.txt` | 10 | 无稳定题目 ID 的遗留题目行 |
| v2 `test_questions_v2.tsv` | 30 | `Q001`–`Q030` |
| v3 定义并集 | 35 | `QV3_001`–`QV3_030` 加 5 个 `P30_NEW_*` |
| R2 blueprint | 100 | 当前 split/role 元数据权威来源 |
| 版本化题目对象合计 | **175** | 165 个有 ID，10 个无 ID |

上述 175 是“版本化题目对象”而非语义去重后的唯一问题。跨 v1/v2/v3/R2 做语义去重需要读取问题文本并作人工判定，与本次 FORMAL_TEST 保护边界冲突。因此 `ALL_UNIQUE_QUESTIONS=NOT_RELIABLY_MEASURABLE`；可安全报告的是 165 个可按 ID 定位的对象加 10 个无 ID 遗留对象。

R2 split 为 `DEV=25`、`FORMAL_TEST=39`、`RAS_BOUNDARY=36`。role 为 `PRIMARY=40`、`SUPPLEMENTARY=45`、`NOT_SELECTED=15`。正式执行选择 31 题，其中 primary 20、supplementary 11；8 个正式 split 中的 `NOT_SELECTED` 没有进入正式三路径执行。历史 sanity set 为 25 题，HOLD 为 7 题，模型选择使用 12 个唯一 DEV 问题，稳定性分析使用 12 个唯一问题。没有发现明确标注为 external-validation 的问题资产。

v3 冻结 30 题；v3 定义并集中有 5 个 ID 未进入该冻结 30。因而至少可识别 20 个非当前活动/未执行对象：5 个被后续冻结集排除的 v3 对象，以及 15 个 R2 `NOT_SELECTED` 对象。这两类淘汰机制不同，不能简单合并成同一种“拒绝”。

R2 archetype 元数据总计：`COMPLETE_SUPPORT=3`、`PARTIAL_SUPPORT=23`、`MISSING_EDGE=2`、`CONFLICT_OR_NULL=59`、`CONDITION_MISMATCH=9`、`ACTION_BOUNDARY=4`。正式选择的 31 题对应 14、12、1、2、1、1（按 conflict、partial、complete、condition、missing、action 的叙述顺序）；稳定性 12 题覆盖 conflict 6、partial 2，其余四类各 1。

## 5. Retrieval Inventory

当前正式检索冻结为 `FIELD_AWARE_DENSE_V1`：LightRAG 1.2.8 `chunks_vdb`，dense query `k=104`，最终 `top_k=8`；embedding 为 `BAAI/bge-small-zh-v1.5` 的冻结 revision，512 维、CLS、L2、float32；evidence sidecar 精确查找。没有 graph neighbor expansion、LLM planning、query rewrite、adjacent-evidence borrowing、reranker 或 query prefix。

正式 SP 与 EC 共享同一冻结检索 trace；它们的差异在检索后的 authority/presentation constraints。NR 不访问检索资产。因此当前正式实验有 3 条路径，但只有 2 条 retrieval-bearing 方法。

项目中可验证已实现且执行过的研究检索 variant family 共 7 类：

1. LightRAG `naive` 历史基线。
2. 本地 character n-gram TF-IDF + domain-keyword weighting 的 structured retrieval。
3. 在 structured retrieval 上增加 allowed-ID/gate/retry 约束的 evidence-constrained structured retrieval。
4. formal dense chunk v1（DEV 网格 `top_k=2/3/5/8`）。
5. query-prefix dense v2（DEV 网格 `top_k=3/5/8/12/16`）。
6. dense + local reranker v2（dense candidate 32，`BAAI/bge-reranker-base`）。
7. 当前冻结的 field-aware dense v3。

其中 plain dense、prefix dense 和 dense+reranker 均做过开发期执行，但没有成为最终冻结方案。上游代码支持 `local/global/hybrid/naive`，这不能证明本研究实现并正式执行了所有模式；缓存中出现通用 mode key 也不是研究执行证据。HyDE、multi-query 和 query expansion 未发现实现证据。正式图虽被存储，但正式检索没有图邻居扩展。

历史上游默认 chunk 参数可见 1,200 tokens、overlap 100，但缺少对应历史运行环境的冻结证据，不能作为所有实例的确认配置。正式工作区没有重新做通用文档切块，而是每个 claim 一条 projection chunk。

## 6. Experiment Generation Inventory

### 6.1 当前正式链

- 核心正式三路径：31 questions × 3 paths = **93 generation records**；NR/SP/EC 各 31。93 次 generation 均为 `SUCCESS`，93 次 parse 均为 `PASS`，现有记录对应 93 次 API/network requests，重试或 regeneration 为 0。
- 稳定性：12 questions × 3 paths × 3 repeats = **108 observations**。其中 repeat 1 复用 36 个正式 baseline outputs；新增生成 72 次（每路径 24），全部成功，记录 API calls 72、重试 0。
- 因而“核心正式实验生成数”为 93；若把稳定性新增调用计入正式后续验证，则为 **165 次新生成**。108 是稳定性观察数，不应误写为 108 次新调用。

### 6.2 模型选择

模型选择比较 3 个模型、12 个 DEV 问题、3 个 repeats，设计规模 108。

- `generation_model_candidate_comparison_records_v1.jsonl` 的 108 行均为 `NETWORK_ERROR`，属于失败的网络尝试，不是成功生成。
- `formal_execution_v1` 有 4 次 API `SUCCESS`：其中 3 次完成解析/评价，1 次解析/评价失败；这是被后续运行取代的部分执行。
- `formal_execution_v2` 有 108 次 API `SUCCESS`、HTTP 200、`PARSED_AND_EVALUATED`，是权威完成版。

因此 `MODEL_SELECTION_GENERATIONS=108` 表示权威完成版；若追溯所有成功 provider responses，则为 112。另有 108 次失败网络尝试，必须单列，不能计作生成答案。

### 6.3 全历史可验证下界

历史 v1/v2 结果文件含 174 个答案记录；确认有 3 行从 naive sample 精确复制进 full 文件，去重后为 171 个独立保存响应。v3 开发期实际结果文件含 610 个 sample answer records 和 3 个明确 ID retry；去掉一个确认的 5-answer 文件复制件后为 608 个 provider generations。

按“已保存且可核验、删除已确认复制件”的保守口径：

`171（历史 v1/v2） + 608（v3 开发） + 112（模型选择全历史成功响应） + 93（核心正式） + 72（稳定性新增） = 1,056`。

所以 `TOTAL_RESEARCH_GENERATIONS_ALL_HISTORY=VERIFIED_LOWER_BOUND_1056`。该数不包含失败网络尝试，也不把 KB ingestion 的潜在 LLM extraction/cache 记录计入，因为这些记录可能重叠且口径不可比；它也不能排除未落盘调用或其他未标记重试。

## 7. Evaluation and Statistical Asset Inventory

正式人工评价有 2 名 rater。20 个 primary questions × 3 paths = 60 个被评回答；主评分为 120 rater rows（每人 60）。行动条款复核有 76 rows（每人 38），因此若把两种表都按行累加为 196；按合并后的评价对象计，则是 60 个回答对象加 38 个行动条款对象。

共同人工评分维度为 5 个：correctness、relevance/explanation、boundary/missing-edge、extrapolation control、action safety。每个共同维度均有 weighted Cohen's kappa。现有值为 correctness 0.38046、relevance 0.14690、boundary 0.05819、extrapolation 0.33775、action safety 0.00000。action safety 的 exact agreement 为 54/60（0.90）；低 kappa 与类别分布集中并存。行动条款复核两名 rater 均为 38/38 safe，因单一类别而无法估计 kappa。

自动评价按功能层而非指标列计为 2 个 scorer：

1. 三路径共同的结构、行动边界和 schema evaluator。
2. EC 专用的 evidence-ID、claim-binding 和 retrieval-integrity evaluator。

不同结果表中的多个指标字段不是彼此独立的“评分器”，所以自动评分器数置信度为中等。`N_SCORING_DIMENSIONS=5` 指共同的人评维度。

cluster-aware 主分析基于 4 个 primary eligible independence clusters、20 个 primary questions；正式 source registry 中共有 18 个 clusters，其中 eligibility 记录为 16 independent、2 unresolved-do-not-count。统计过程使用 cluster equal weighting、4 个 exact global permutation tests、每个 1,296 permutations，并在 primary/exploratory families 内分别做 Holm correction；pairwise contrasts 仅作描述。稳定性分析、正式综合报告和可复现性见证均已存在。

## 8. Research-Specific Code Inventory

代码计数采用“当前可执行/权威研究代码”口径：排除上游未改动框架、examples、tests、reproduce、setup、审阅包复制件、错误 runner authority copy、stage2g 上游复制和重复 preflight snapshots；同时纳入最新 corrected C2B preflight code package。对两个修改过的上游文件仅计相对 merge-base `d8bc89b26ed6716ce039907dd4715478980cb8b3` 的研究新增行，不把整个上游文件算作研究代码。

| 代码分组 | Python 文件数 | 物理等价 LOC | 说明 |
|---|---:|---:|---|
| 方法与实验 | 52 | 54,478 | 含 corpus adapter、evidence construction、模型选择、检索、EC、正式执行、评分和统计；含 2 个上游文件中的 103 个研究新增行 |
| 治理、验证与可复现 | 31 | 26,163 | 项目治理、preflight、哈希/复现检查；含最新 corrected C2B package 11 文件、4,038 LOC |
| 合计 | **83** | **80,641** | 中等置信度，因版本化快照和生成代码需要显式去重策略 |

方法与实验的细分基线为：corpus/data processing 2 files/743 LOC；source/claim/evidence construction 1/880；model selection 15/22,008；retrieval 8/5,553；EC method 12/16,911；formal experiment 7/4,841；scoring/human review 4/2,539；statistics 1/900；再加 2 个修改上游文件中的 103 个新增研究行。evidence admission 与 question construction 的权威资产主要是 TSV/JSON/合同和人工流程，没有单独 Python 文件，因而不虚增代码文件数。

上游框架主体仍位于 `lightrag/`、`lightrag_webui/`、API、examples、tests 和 reproduce 路径，除上述 103 个新增行外不计入研究专属代码。

## 9. Topic Coverage and Expansion Dependency Map

### 9.1 正式资产的静态主题覆盖

以下是基于正式 source 文件名/species/system/dataset/factor/outcome、claim/support statement 元数据、以及问题的非语义标签/archetype 的确定性规则分类。没有使用 LLM。分类是多对多的，各行不能相加得到总数；`questions` 表示元数据命中，不代表每题只属于一个主题。

| 主题 | sources | claims | evidence supports | questions |
|---|---:|---:|---:|---:|
| water temperature | 4 | 4 | 8 | 3 |
| dissolved oxygen | 3 | 14 | 28 | 36 |
| pH | 1 | 1 | 2 | 1 |
| ammonia | 6 | 24 | 48 | 24 |
| nitrite | 9 | 15 | 30 | 17 |
| salinity | 0 | 0 | 0 | 0 |
| feeding behavior | 5 | 22 | 44 | 100 |
| feed/ration | 6 | 13 | 26 | 24 |
| growth | 6 | 10 | 20 | 10 |
| oxidative stress | 2 | 9 | 18 | 10 |
| immune response | 1 | 0 | 0 | 0 |
| histopathology | 3 | 13 | 26 | 13 |
| RAS | 3 | 5 | 10 | 64 |
| water-quality interactions | 5 | 20 | 40 | 19 |
| action boundary | 0 | 0 | 0 | 53 |
| other | 9 | 21 | 42 | 0 |

`feeding behavior=100 questions` 来自宽泛 question metadata field，不能解释为 100 个独立喂养行为问题。`action boundary` 是题目 archetype/metadata 主题，不要求存在同名来源。仅从资产分布可确认：正式证据较集中于 dissolved oxygen、ammonia、nitrite 及 boundary/null 问题；salinity 没有正式资产，immune response 只有 source-level 命中，pH 很稀疏。本报告不据此提出优化或补实验结论。

### 9.2 扩展依赖图

正式 KB manifest 状态为 `FROZEN`，canonical package 不允许改变 authority/schema，现有下游不要求 rebuild。正式执行包保护 10 个 KB 文件、5 个 workspace hashes 和 93 个 scheduled cells。

| 资产/依赖 | 可隔离新增（A） | 会污染当前冻结链（B） | 需要人工治理决定（C） |
|---|---|---|---|
| raw corpus | 新目录、新 registry namespace 可共存 | 覆盖或改写现有 formal source 文件 | 新来源是否有资格进入正式证据层 |
| source registry | 建 successor/broad registry | 修改当前 18-source registry | source admission、独立性、许可和 provenance |
| chunks/entities/relations/graph/vectors/index | 使用独立 working directory、namespace prefix 和新 manifest | 改动当前 formal workspace/index 或复用其可写命名空间 | broad index 与 formal evidence 的连接规则 |
| formal claim/evidence/transactions | 新建 successor 版本 | 编辑当前 104 claims、208 supports、104 transactions | 新材料是否变成 formal evidence |
| questions / FORMAL_TEST | 新建 external/successor question namespace | 改动当前 R2 split、题目或 gold | 是否保持可比性、是否构成新验证集 |
| retrieval method/traces | 新版本和新 traces 可共存 | 让 broad index 进入当前 SP/EC 会改变冻结 trace | 是否定义为新方法或 external validation |
| 93-cell results/statistics | 保留不动，另建后续实验 | 重算或覆盖当前 93 cells、cluster stats | 跨版本比较的统计声明 |
| hashes/repro package | 为 successor 单独生成 | 更新现有 protected hashes 冒充原冻结链 | 新旧包的发布与命名政策 |

项目已有代码支持通过不同 working directory/namespace prefix 隔离存储；但 generic backend 的可靠回滚需要 inactive-generation 设计，现有设计记录并未证明该能力。当前代码也没有实现一个“宽语料检索层 + 冻结正式证据层”的双层联合检索器。

结论是：**架构上可以增加隔离的 successor/broad index，并保持当前 18-source evidence layer 只读；但不能把新增 broad index 无版本变更地接入当前 SP/EC。** 一旦新索引参与当前检索，retrieval traces 就会变化，必须成为新方法/新版本和新实验，不能继续声称是原来的冻结 93 cells。若它仅服务于独立 external validation 或 successor study，当前 18-source freeze 和 93-cell 正式结果可以保持不变。

## 10. Peer-Comparison-Ready Summary and Unresolved Items

### 10.1 可直接用于同行比较的紧凑摘要

| 指标 | 结果 | 证据状态 / 置信度 |
|---|---|---|
| Raw source files | 41（39 PDF + 2 派生 TXT） | 文件系统、SHA、字节与提取计数；高 |
| Unique logical source documents | 39 独立 PDF 文档 + 2 派生汇编导入文本 | 严格区分出版物与汇编；高 |
| Sources ever represented in research LightRAG | 20（2 历史汇编 + 18 正式来源的 claim projections） | 不含通用 demo；中 |
| Formal sources | 18 | frozen source registry；高 |
| Formal 18 vs full corpus | 39 PDF 中的正式准入子集 | registry/hash/path 对照；高 |
| KB instances | 4 | storage/workspace 静态扫描；高 |
| Largest historical graph | 229 nodes / 119 edges | GraphML/vector stores；高 |
| Current formal graph | 366 nodes / 728 edges | frozen package；高 |
| Formal chunks / transactions | 104 / 104 | 一 claim 一 projection；高 |
| All unique semantic questions | `NOT_RELIABLY_MEASURABLE` | 保护边界下不做跨版本语义去重 |
| Versioned question objects | 175（165 有 ID + 10 无 ID） | 文件/ID 静态计数；高 |
| R2 DEV / FORMAL_TEST / RAS | 25 / 39 / 36 | 只用 split 元数据；高 |
| Formal experiment questions | 31 | 20 primary + 11 supplementary；高 |
| Retrieval variants implemented/executed | 7 families | 研究代码和结果证据；中高 |
| Formal retrieval-bearing methods | 2（SP、EC）+ 1 NR control | formal schedule/config；高 |
| Model-selection generations | 108 authoritative；112 all-history successful responses | v2 权威完成版 + v1 部分版；高 |
| Core formal generations | 93 | 31 × 3；高 |
| Formal + stability new generations | 165 | 93 + 72；高 |
| Stability observations | 108 | 36 baseline reuse + 72 new；高 |
| All-history research generations | verified lower bound 1,056 | 已落盘并去除确认复制件；中 |
| Human raters / rated responses | 2 / 60 | 20 primary × 3 paths；高 |
| Human scoring dimensions | 5 | merged rating schema；高 |
| Automated scorer layers | 2 | 按功能层归并；中 |
| Primary eligible clusters | 4 | cluster-aware stats；高 |
| Research-specific Python | 83 files / 80,641 LOC | 权威/当前文件 + 上游 diff-additions；中 |
| Method/experiment code | 52 files / 54,478 LOC | 同上；中 |
| Governance/validation code | 31 files / 26,163 LOC | 同上；中 |
| Network/API/experiment during audit | NO / NO / NO | 本次审计边界；高 |

### 10.2 已确认事实

- 当前正式研究链已经冻结并完成 31 题 × 3 路径的 93-cell 执行；稳定性另新增 72 次生成。
- 当前正式 evidence layer 是 18-source、104-claim、208-support、104-transaction 的受控子集；它不是全部 39 个 PDF 的无差别导入。
- 当前正式检索为 field-aware dense + exact sidecar lookup，SP 与 EC 共用 trace；正式图没有用于邻居扩展。
- 正式人工主评价为 2 raters、60 responses、5 dimensions，并做 cluster-aware inference。
- 扩展宽语料库可通过独立工作区和 namespace 隔离，但若它参与当前 SP/EC 检索，就必须视为新方法和新实验。

### 10.3 未可靠确定或不应合并的量

- `TOTAL_TOKENS`：没有冻结的统一 tokenizer/口径。
- 版本间“语义唯一问题数”：需要读取受保护问题文本并人工对齐，本次不做。
- 全历史绝对 API 调用数：可能存在未落盘调用、缓存命中、失败尝试和重复重试；1,056 仅为成功研究生成的可验证下界。
- KB ingestion 的 LLM 调用数：缓存和抽取记录可能与别的执行重叠，且不同 KB 构建机制不可直接比较。
- 自动 scorer 的“数量”：不同结果表把功能层拆成多个指标字段，本报告采用 2 个功能 scorer layer，而不是把每一列当成一个评分器。
- 研究代码规模：版本化快照、复制审阅包和上游修改使去重策略带有判断性；83 files / 80,641 LOC 是透明、可复核的当前权威口径，不是仓库所有 `.py` 文件的机械总和。

审计状态：`COMPLETE_WITH_QUALIFIED_LOWER_BOUNDS`。
