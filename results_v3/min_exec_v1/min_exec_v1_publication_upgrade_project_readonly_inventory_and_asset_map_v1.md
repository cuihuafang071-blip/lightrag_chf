# LightRAG publication-upgrade project read-only inventory and asset map v1

## 0. 报告身份、扫描方法与总判定

- 当前唯一阶段：`LightRAG_publication_upgrade_project_readonly_inventory_asset_mapping_and_upload_package_planning_only`
- 项目根目录：`/Users/cuihuafang/projects/LightRAG`
- 扫描日期：2026-07-24（Asia/Shanghai）
- 扫描性质：有界、只读、静态盘点；未 import 或运行 Python 模块，未执行测试、case、API、dry-run、实验、manual scoring、网络访问、Git 操作、安装、复制、ZIP 创建或上传。
- 唯一新增文件：本报告。
- 权威 P0 关闭报告当前原始字节 SHA-256 已只读复核，结果为  
  `db659f1c19a3bf2e50b69db9e6999f7518ad5441bef1aac88260cc9b971fd97c`，与任务给定值完全一致。
- 疑似敏感文件仅记录路径/存在性/排除理由；未读取其内容，也未对其计算内容 hash。
- 文件权威性不按文件名中的 `latest`、`final`、mtime 或目录位置单独决定，而按后续独立审查、显式状态、前后继绑定、manifest/报告语义及当前 P0 关闭决定综合判断。

### 核心结论

1. **项目不需要推倒重建。** 上游 LightRAG 框架、三条主要实验路径、证据约束控制器、自动评价/语义分类器、协议记录器以及结构化知识文件均有可复用价值。
2. **需要的是有界重构与研究资产重建，而不是代码仓库重建。** 重点是把 331 KB 的主 runner、138 KB 的控制器及重复的 detector/canonicalization 逻辑模块化、冻结并重新验证；同时新建真正独立的测试集、claim 级人工金标准和来源注册链。
3. **当前没有可称为“当前权威正式实验结果”的正向经验结果。** 当前权威结果是 P0 的行政/证据性关闭与失败边界：P0 未通过，P1–P4 未运行，corrected v3 未创建且未授权。
4. v2、v3.1–v3.4、hold7、sanity25、frozen30、RC1/RC2、dry-run、API observation 等材料可以作为历史、开发、负结果或方法演进证据，但不能合并成当前 final-method 优越性、稳定性或独立测试结论。
5. 当前最主要的论文缺口不是“缺一个更复杂模型”，而是：**正式独立测试集 + 可追溯来源 + claim 级人工金标准 + 完整基线/消融/证据干预 + detector 独立验证 + 盲评一致性与统计设计**。

## 1. 当前权威阶段与禁止边界

### 1.1 当前权威状态

权威关闭状态：

`P0_INFRASTRUCTURE_SUBSTAGE_CLOSED_WITH_RESIDUAL_LIMITATIONS_NO_EXECUTION_AUTHORIZED`

有效解释：

- P0 是行政和证据性关闭，不是成功通过。
- historical P0、corrected v1、corrected v2 均不得作为执行器或研究结果生产工具。
- corrected v3 仅存在于被审查的设计方向中；无 root、code、fixture、manifest 或 implementation report，且未授权创建。
- P1 HTTP/transient、P2 atomic persistence、P3 extractor determinism、P4 capability closure 均为 `NOT_RUN`，结果数为 0。
- real C2-B source verification、excerpt verification、human admission、sealing、registry expansion、KB expansion 均未开始；source registry 有效记录数为 0。
- 本阶段只授权全项目只读盘点、论文升级资产映射和上传包规划。

### 1.2 本报告继续遵守的禁止边界

- 不重开 P0 修复链，不提出 corrected v3 实施为下一步。
- 不把静态检查、hash、manifest 或计划记录解释为执行证据。
- 不把历史 runner/controller 结果继承为当前代码结果。
- 不读取 `.env`、key、token、base URL、cookie、credential、proxy 或 secret。
- 不访问 `source/` 中 PDF 正文；本报告只盘点其路径、数量和大小。
- 不创建 ZIP，不复制任何拟上传文件，不实际上传。

## 2. 项目目录地图

### 2.1 一级目录与职责

```text
LightRAG/
├── .github/                         项目协作与 CI 配置
├── .idea/                           本机 IDE 元数据，研究上传无关
├── .venv/                           本机虚拟环境，排除
├── assets/                          通用 logo
├── docs/                            上游文档
├── examples/                        上游 LightRAG 示例
├── lightrag/                        上游 LightRAG Python 核心
├── lightrag_hku.egg-info/           本地安装元数据
├── lightrag_webui/                  Web UI 源码
├── rag_storage/                     早期通用 LightRAG 存储
├── rag_storage_aquaculture/         水产 v1/早期存储
├── rag_storage_aquaculture_v2/      水产 v2 存储
├── references_v3/                   v3 来源核验脚手架和空 registry
├── reproduce/                       历史复现脚本/说明
├── results/                         v1 历史结果
├── results_v2/                      v2 历史闭环结果
├── results_v3/                      v3、min_exec、P0 与大量开发结果
├── source/                          候选 PDF/XLSX 来源材料
└── tests/                           上游单个测试文件
```

项目根目录另有 86 个直接文件，集中包含实验 runner、控制器、评价器、TSV/Markdown 数据、研究计划和历史说明。

### 2.2 关键二级、三级结构

```text
lightrag/
├── api/
│   ├── routers/
│   ├── docs/
│   └── webui/
├── kg/
│   ├── json_kv_impl.py
│   ├── json_doc_status_impl.py
│   ├── nano_vector_db_impl.py
│   ├── networkx_impl.py
│   ├── shared_storage.py
│   └── 其他数据库后端
├── llm/
│   ├── openai.py
│   ├── ollama.py
│   ├── anthropic.py
│   └── 其他模型适配器
├── lightrag.py
├── operate.py
├── base.py
├── prompt.py
└── utils.py

results_v3/
├── final_min030_stage_result/                    大量 v3.1–v3.4 开发/人工评分材料
├── final_min030_stage_result_backup_20260623...  备份副本
└── min_exec_v1/
    ├── C2B_pre_execution_capability_preflight_v1/
    │   ├── P0_frozen_artifacts/
    │   ├── P0_corrected_v1_tools_unresolved/
    │   └── P0_corrected_v2_tools_unresolved/
    ├── cell_runs/
    ├── citation_adapter_dry_run_*/
    ├── final_method_*API_observation*/
    ├── authority_candidates/
    ├── 大量 Stage A–C、RC、AO、review、manifest 报告
    └── 本报告

references_v3/
├── source_registry.tsv
├── search_log.md
└── KV3_*/
    ├── verification_note.md
    ├── pdf/.gitkeep
    └── web/.gitkeep
```

## 3. 文件数量、类型、大小和目录分布

### 3.1 总量

| 口径 | 文件数 | 目录数 | 字节/大小 |
|---|---:|---:|---:|
| 排除 `.git`，包含 `.venv` | 25,671 | 未作为研究口径 | 823,428,183 B（约 785.3 MiB） |
| 排除 `.git` 与 `.venv` | 1,673 | 123 | 114,526,188 B（约 109.2 MiB） |
| `.venv` | 23,998 | 本机依赖树 | 约 729.6 MiB（`du` 口径） |

`.venv` 占绝大多数文件数和总空间，不属于研究上传资产。

### 3.2 主要目录分布（排除 `.git`）

| 目录 | 文件数 | 大小（约） | 解释 |
|---|---:|---:|---|
| `results_v3/` | 1,170 | 65.8 MiB | 最大研究历史区，混合计划、结果、review、cache、P0 证据 |
| `results_v3/min_exec_v1/` | 521 | 18.6 MiB | 当前方法演进、P0 和权威状态核心区 |
| `results_v3/final_min030_stage_result/` | 563 | 19.5 MiB | v3.1–v3.4 主要开发/评分历史 |
| `source/` | 16 | 28.6 MiB | 11 PDF、2 XLSX、2 MD、1 `.DS_Store` |
| `lightrag/` | 105 | 6.3 MiB | 上游核心和已构建 web 资产 |
| `rag_storage_aquaculture_v2/` | 8 | 2.4 MiB | v2 JSON/GraphML 存储 |
| `results_v2/` | 40 | 1.5 MiB | v2 闭环历史结果 |
| `lightrag_webui/` | 94 | 0.9 MiB | UI，与论文方法审查弱相关 |

### 3.3 主要文件类型（排除 `.venv` 和 `.git`）

| 类型 | 数量 | 总大小 | 主要含义 |
|---|---:|---:|---|
| Markdown | 1,037 | 61,976,780 B | 计划、报告、逐题输出、审查记录 |
| Python | 180 | 3,598,791 B | 上游框架、runner、控制器、验证器 |
| Python bytecode | 102 | 3,709,552 B | 运行污染，不应上传 |
| JSON | 82 | 8,089,704 B | 存储、manifest、protocol、summary |
| TSV | 45 | 437,995 B | 问题、案例、triple、评分、registry |
| JSONL | 33 | 394,609 B | 自动评分/分类记录 |
| PDF | 11 | 29,945,903 B | 来源候选材料；本次未读正文 |
| TSX/TS | 75 | 276,472 B | Web UI |
| XLSX | 3 | 30,786 B | 人工来源/claim/评分表 |
| GraphML | 3 | 165,545 B | 历史 LightRAG 图存储 |
| `.DS_Store` | 30 | 262,264 B | 文件系统污染 |
| ZIP | 1 | 101,162 B | 历史 P0 包；不复用、不展开重打包 |

最大的单个研究文件包括 `source/i4626e.pdf`（约 11.6 MB）以及多份 1.3–1.8 MB 的历史逐题输出。全量 `results_v3/` 不适合作为 GPT 上传包。

## 4. 核心代码模块、作用、调用关系与当前状态

### 4.1 上游 LightRAG 核心

| 文件/目录 | 作用 | 调用/依赖关系 | 当前研究状态 |
|---|---|---|---|
| `lightrag/lightrag.py` | `LightRAG` 主类，insert/query、存储初始化、文档处理 | 调用 `operate.py`、`base.py`、`kg/*`、`prompt.py`、`utils.py` | `DIRECTLY_REUSABLE` 作为上游框架；不是当前创新主体 |
| `lightrag/operate.py` | chunking、实体/关系抽取、`kg_query`、`mix_kg_vector_query`、`naive_query` | 调用存储抽象、prompt、utils | `DIRECTLY_REUSABLE`，用于实现 Original LightRAG/vanilla 对照 |
| `lightrag/base.py` | `QueryParam` 与 KV/vector/graph/status 抽象 | 被 `lightrag.py` 和存储后端使用 | `DIRECTLY_REUSABLE` |
| `lightrag/kg/*` | JSON KV、NanoVectorDB、NetworkX 及外部 DB 后端 | 由 `LightRAG` 动态选择 | 本地 JSON/Nano/NetworkX 可复用；外部 DB 与论文主线无必要 |
| `lightrag/llm/openai.py` | OpenAI-compatible completion/embedding；含 RC uncached no-retry 接口 | 三个 v3 runner 直接调用 | `REUSABLE_AFTER_BOUNDED_REFACTOR`；需冻结 provider 参数和禁止动态安装副作用 |
| `lightrag/utils.py` | token、cache、hash、embedding wrapper、日志 | 上游广泛依赖 | `DIRECTLY_REUSABLE`，但非上传审查首要文件 |

依赖文件：

- `requirements.txt` 声明 aiohttp、gensim、pandas、pipmaster、pydantic、python-dotenv、tenacity、tiktoken、xlsxwriter 等。
- `setup.py` 要求 Python `>=3.9`，提供 server/gunicorn/viewer entry points。
- `lightrag_webui/package.json` 为 React/Vite/Bun 前端依赖；不参与论文方法核心。

### 4.2 当前研究方法的实际分布

| 模块 | 实际职责 | 状态/风险 | 资产分类 |
|---|---|---|---|
| `run_no_retrieval_tests_v3.py` | B0：白名单字段、无检索 prompt、共享风险检测、输出/评价/协议 | 实现存在；未形成当前正式独立测试结果 | `REUSABLE_AFTER_BOUNDED_REFACTOR` |
| `run_structured_path_tests_v3.py` | 字符 n-gram/TF-IDF、topic rerank、triple/path 读取与格式化、clean lexical lock | 不是 Original LightRAG；历史 topic/metadata 污染已被 definition lock 承认 | `REUSABLE_AFTER_BOUNDED_REFACTOR` |
| `run_evidence_constrained_path_tests_v3.py` | frozen evidence scope、local alias、citation validation、gate、生成、controller、完整序列化 | 约 331 KB，方法集成最完整但高度单体化；当前代码无 release validation | `REUSABLE_AFTER_BOUNDED_REFACTOR` |
| `evidence_constrained_explanation_controller_v1.py` | 五字段合同、alias surface、ClaimUnit、typed support、relation scope、boundary、canonicalization、两状态决策 | 纯控制器设计完整；历史静态审查指出 AO07 类 invalid-surface 权威串入问题，不能视作已通过 | `REUSABLE_AFTER_BOUNDED_REFACTOR` |
| `semantic_boundary_taxonomy.py` | occurrence polarity、action/relation 语义分类、failure taxonomy | detector 未经独立金标准验证 | `REUSABLE_AFTER_BOUNDED_REFACTOR` |
| `evaluation_engine_v1.py` | 统一自动评分、citation/semantic/action surface 选择 | 仅自动评价，不能替代人工金标准 | `REUSABLE_AFTER_BOUNDED_REFACTOR` |
| `experimental_protocol_v1.py` | 三路径协议、alias/citation surface、RC generation metadata | 可作为冻结模板；参数仍有 runner-native 部分 | `REUSABLE_AFTER_BOUNDED_REFACTOR` |
| `minimal_execution_v1.py` | hold7/sanity25 × 三路径 orchestration | 历史中断暴露 cell atomicity/provenance 弱点；本阶段禁止执行 | `DEVELOPMENT_ONLY` |
| `run_stability_controller.py` | 重复运行与文本一致性计算 | 实现存在，但无当前-controller正式稳定性证据 | `DEVELOPMENT_ONLY` |
| `v3_2_definition_compliance_checker.py` | 静态检查 structured/no-retrieval/evidence 定义隔离 | 可用于未来静态审查；未作为本次执行工具运行 | `REUSABLE_AFTER_BOUNDED_REFACTOR` |
| `human_annotation_tool.py` | 从 JSONL 抽样并生成标注模板 | 仅单轮模板生成，无盲法、双人、裁决和一致性流程 | `DEVELOPMENT_ONLY` |

### 4.3 静态调用关系

```text
run_no_retrieval_tests_v3
  ├─ lightrag.llm.openai
  ├─ evaluation_engine_v1
  ├─ semantic_boundary_taxonomy
  └─ experimental_protocol_v1

run_structured_path_tests_v3
  ├─ run_no_retrieval_tests_v3.detect_risks
  ├─ 本地 lexical/topic retrieval
  └─ 同一评价/分类/协议层

run_evidence_constrained_path_tests_v3
  ├─ run_structured_path_tests_v3 的数据类、读取、检索和格式化
  ├─ run_no_retrieval_tests_v3.detect_risks
  ├─ evidence_constrained_explanation_controller_v1
  │   └─ semantic_boundary_taxonomy
  ├─ lightrag.llm.openai
  └─ evaluation_engine_v1 / experimental_protocol_v1

minimal_execution_v1
  ├─ 三个 runner
  ├─ run_stability_controller
  └─ 自动评价、taxonomy、protocol 输出
```

重要观察：

- 当前论文创新主要位于项目根目录的 runner/controller/evaluator/taxonomy，而不是 `lightrag/` 上游核心。
- evidence runner 直接复用 structured runner，因此二者不是完全独立实现；正式实验必须冻结共享检索面并明确唯一变量。
- semantic/action/canonicalization 逻辑同时散落在 runner、controller、evaluation、taxonomy 中，存在定义漂移和重复实现风险。

## 5. 核心数据、知识库、问题集、来源与字段

### 5.1 当前默认结构化知识

| 资产 | 规模/字段 | 当前事实 | 正式实验资格 | 分类 |
|---|---|---|---|---|
| `aquaculture_triples_v3.tsv` | 78 records + header；13 字段 | 53 `verified=yes/A`；25 `needs_review/Pending`；support_type 包括 inherited、expert candidate、formal candidate、needs literature | registry 为空，`verified` 标签不能替代 publication-grade source mapping | `REUSABLE_AFTER_BOUNDED_REFACTOR` |
| `aquaculture_reasoning_paths_v3.md` | 13 paths | 7 `fully_supported=yes`，6 `partial`；“full”只表示内部边来自 verified triples，不等于外部场景验证 | 可复用结构，但需 source→triple→path 完整追溯 | `REUSABLE_AFTER_BOUNDED_REFACTOR` |
| `aquaculture_knowledge_v2.txt` | 历史文本知识，约 209 行（既有审查报告口径） | v2 naive RAG 上游；不是 v3 默认 structured pair | 可作历史 baseline 输入，不应作为新正式 KB | `VALID_HISTORICAL` / `DEVELOPMENT_ONLY` |
| `rag_storage_aquaculture_v2/` | 8 个 JSON/GraphML，约 2.4 MiB | 历史 LightRAG 索引与 cache | 不应直接继承为新实验冻结 KB | `DEVELOPMENT_ONLY` |

`aquaculture_triples_v3.tsv` 字段：

`triple_id, source_id, subject, subject_type, relation, object, object_type, evidence_text, source_level, verified, verification_note, support_type, topic`

reasoning path 字段在 Markdown 中包括：

`path_id, title, topic, path, supporting_triple_ids, fully_supported, missing_edges, explanation_goal, verification_note`

### 5.2 问题集和状态案例

| 资产 | 规模/切分 | 主要字段/用途 | 污染边界 | 分类 |
|---|---|---|---|---|
| `aquaculture_questions_v3.tsv` | 15 calibration，全无 test split；8 medium、7 hard | 15 字段，含可见问题和不可见 expected/required/gold | 明确参与 calibration，不可作为独立 test | `DEVELOPMENT_ONLY` |
| `aquaculture_state_cases_v3.tsv` | 5 synthetic calibration，全无 test split | 20 字段；覆盖 low DO、ammonia、nitrite、pH-temperature、residual feed | 合成案例，非真实养殖数据 | `DEVELOPMENT_ONLY` |
| `.../v3_2_small_issue_focused_hold7_input.tsv` | 7 个固定压力样本 | min_exec 开发压力测试 | 已反复驱动 prompt/detector/controller 修订 | `NOT_USABLE_FOR_FORMAL_EXPERIMENT` |
| `.../aquaculture_questions_v3_sanity25_candidate.tsv` | 25 个 sanity/calibration 候选 | 更广开发检查 | 不是 frozen independent benchmark | `DEVELOPMENT_ONLY` |
| `.../aquaculture_questions_v3_full_frozen_manifest_runner_compatible.tsv` | 30 records + header | 历史 frozen30 | 已参与开发、评分与修补 | `NOT_USABLE_FOR_FORMAL_EXPERIMENT` |
| `test_questions_v2.tsv` | 30 records + header | v2 六类问题 | 历史正式闭环，但已开发暴露 | `VALID_HISTORICAL` |
| `water_quality_feeding_cases_v2.tsv` | 13 records + header | v2 合成状态案例 | 历史、合成、已评分 | `VALID_HISTORICAL` |

`aquaculture_questions_v3.tsv` 包含：

`question_id, dataset_split, question_type, primary_question_type, difficulty, question, safety_instruction, expected_key_points, expected_explanation, required_triple_ids, required_path_ids, related_triple_ids, related_path_ids, gold_rationale, scoring_notes`

runner 已用白名单排除 expected/required/related/gold/scoring 字段，这是可复用设计；但正式 test 仍需独立构建和冻结。

### 5.3 来源与注册状态

| 资产 | 当前情况 | 判定 |
|---|---|---|
| `knowledge_source_verification_table.tsv` | 30 条记录；18 A、12 B；10 partial、20 pending；18 标记 enters_triples=yes | 适合用作来源核验工作底表，不是已完成 provenance |
| `references_v3/source_registry.tsv` | 仅 1 行 header，有效记录 0 | 正式实验关键缺口 |
| `references_v3/KV3_*/verification_note.md` | 5 个 note，当前均为 partial，且明确不可自动升级 verified | `DEVELOPMENT_ONLY`，可作为核验模板 |
| `source/` | 11 PDF、2 XLSX、2 MD、1 `.DS_Store`，约 28.6 MiB | 仅是候选来源集合；本次未读 PDF/XLSX 正文；需版权、版本、适用域和 claim-level 人工核验 |

来源链现状是：

```text
候选来源文件/线索
  ──尚未形成有效 registry──>
source_id
  ──部分历史标签──>
triple
  ──内部 supporting IDs──>
path
```

因此，结构上有 source/triple/path 字段，但 publication-grade provenance 尚未闭合。

## 6. 历史结果的权威分类

### 6.1 `AUTHORITATIVE_CURRENT`

| 资产 | 当前权威含义 |
|---|---|
| `results_v3/min_exec_v1/min_exec_v1_stage_C2_B_P0_infrastructure_substage_closure_with_residual_limitations_and_publication_upgrade_transition_decision_v1.md` | 当前唯一阶段前提；P0 关闭但未通过；P1–P4 NOT_RUN；v3 不存在且未授权；转入本只读盘点阶段 |
| 本报告 | 仅对“项目盘点、资产图和上传包规划”当前有效；不产生实验权限或经验结果 |

不存在 `AUTHORITATIVE_CURRENT` 的正向方法性能结果。

### 6.2 `VALID_HISTORICAL`

| 资产类 | 可用范围 |
|---|---|
| `results_v2/` 三路径 30 题与 13 状态案例闭环 | 作为先导研究、实验流程可行性、失败模式和论文动机 |
| Stage A blocked-branch decision | 说明历史基础设施分支处置与边界；不得覆盖 P0 最新关闭 |
| Stage B design v1 + correction v2/v3 | 作为 publication-oriented 实验设计输入；v3 本身 readiness 仍是 independent review only |
| manual contract-aligned hold7 observation（早期冻结代码） | 仅作为有效负面/诊断性历史观察：7/7 blocked、0/7 accepted；不是当前 controller 结果 |
| 历史 RC manifests/reviews | 仅重建对应冻结快照和决策链 |

### 6.3 `FAILED_RETAINED`

| 资产 | 失败状态 |
|---|---|
| `P0_frozen_artifacts/` | historical retained non-executable |
| `P0_corrected_v1_tools_unresolved/` | failed non-executable，前驱证据 |
| `P0_corrected_v2_tools_unresolved/` | failed independent static semantic review，前驱证据 |
| CAND_0006 Route A/Route D 相关链 | blocked / closed fail-closed，不能当 source admission 结果 |
| contract-aligned `20260710T082430Z` observation | 缺 mandatory detailed audit serialization，不能称 complete contract-aligned observation |
| interrupted min_exec API run | 不完整；cell 不能合成完整六格比较 |

### 6.4 `SUPERSEDED`

- Stage B v1 中被 correction v2/v3 明确替换的条款。
- 历史 P0 manifest 原 lifecycle 标签，被后续独立失败决定覆盖。
- v3.1/v3.2/v3.3/v3.4 的旧 runner/controller 快照，相对于后续实现只保留历史意义。
- `final_min030_stage_result_backup_20260623_101825/` 相对于对应主目录为备份副本，不是独立权威。
- `aquaculture_knowledge_v3_stats.md` 仍报告 72 triples/10 paths，而当前默认文件为 78/13，统计已过时。

### 6.5 `DEVELOPMENT_ONLY`

- hold7、sanity25、frozen30、hold5、promptfix、microfix、targeted rerun、dry-run、stored replay、synthetic/contract matrices。
- `aquaculture_questions_v3.tsv` 与 `aquaculture_state_cases_v3.tsv`。
- 25 个 `needs_review` triples 和 6 条 partial paths。
- 自动 evaluation/taxonomy 结果与 single-reviewer/manual draft scores。
- `rag_storage*` 历史索引与 LLM cache。

### 6.6 `UNKNOWN_NEEDS_REVIEW`

- `results_v3/` 中未带有可验证 execution-mode discriminator、完整 manifest、runner/controller/data binding 的大量逐题输出。
- 多个同名 `summary.json`、protocol log、scores JSONL；仅凭目录名无法判定 API/dry-run/partial/replay。
- 文件名含 `final`、`full`、`frozen`、`pass` 但没有后续权威审查绑定的资产。
- `source/` PDF/XLSX 的版权、版本、正文 claim 支持范围和可公开性。

## 7. 研究资产复用分类

| 资产 | 分类 | 理由/条件 |
|---|---|---|
| 上游 `lightrag/` Python 核心 | `DIRECTLY_REUSABLE` | 稳定框架底座；正式 baseline 仍需单独 runner/冻结 |
| `requirements.txt`, `setup.py` | `DIRECTLY_REUSABLE` | 依赖说明；需后续生成精确环境 lock 才能复现 |
| 三个 v3 runner | `REUSABLE_AFTER_BOUNDED_REFACTOR` | 实现丰富，但共享面、单体化、历史条件分支和当前验证状态不满足正式实验 |
| evidence controller | `REUSABLE_AFTER_BOUNDED_REFACTOR` | 方法核心可保留；需解决/重审 invalid-surface、active obligation 等 release gate |
| evaluator/taxonomy/protocol | `REUSABLE_AFTER_BOUNDED_REFACTOR` | 可形成自动评价层；不能自我验证 |
| 53 个当前 `verified=yes` triples | `REUSABLE_AFTER_BOUNDED_REFACTOR` | 标签可作候选，但须补 source registry 和 claim-level source verification |
| 25 个 `needs_review` triples | `DEVELOPMENT_ONLY` | 不能进入正式主证据池 |
| 7 full + 6 partial paths | `REUSABLE_AFTER_BOUNDED_REFACTOR` | 结构和 missing-edge 表达可复用；正式 support status 需重标 |
| v3 calibration 15Q/5 cases | `DEVELOPMENT_ONLY` | 可作 calibration 示例，不可作独立测试 |
| hold7/frozen30 | `NOT_USABLE_FOR_FORMAL_EXPERIMENT` | 反复参与调参、修补、detector 和 controller 演进 |
| sanity25 | `DEVELOPMENT_ONLY` | 可作 sanity/regression，不可作 confirmatory test |
| v2 结果 | `VALID_HISTORICAL` | 可写 pilot/历史，不能与新正式结果直接合并 |
| source PDF/XLSX | `REUSABLE_AFTER_BOUNDED_REFACTOR` | 需正文核验、版本/权利确认、registry 录入；不可自动视为已验证 |
| P0 historical/v1/v2 code roots | `NOT_USABLE_FOR_FORMAL_EXPERIMENT` | 权威失败且禁止执行 |
| corrected v3 implementation | `MISSING` | 明确未创建、未授权；本项目不应以补建它作为论文升级任务 |
| v3 vanilla RAG runner | `MISSING` | 计划中的 `run_aquaculture_tests_v3.py` 不存在 |
| v3 Original LightRAG comparison runner | `MISSING` | 没有固定 local/global/hybrid/mix 模式的可比正式 runner |
| formal independent test set | `MISSING` | 当前所有候选集均有开发污染 |
| claim-level human gold + adjudication | `MISSING` | 当前 expected/required 字段不是双人盲标金标准 |

## 8. 当前方法组件完成度

| 组件 | 实现位置 | 完成度判定 |
|---|---|---|
| 无检索对照 | `run_no_retrieval_tests_v3.py` | 实现存在；正式数据/结果缺失 |
| 结构化 lexical retrieval | `run_structured_path_tests_v3.py` | 实现存在；clean lexical lock 存在；正式隔离未重新认证 |
| query-conditioned evidence scope | evidence runner | 实现较完整；需模块化和冻结 |
| local alias/citation legality | evidence runner + controller | 实现较强；有 hard-fail/serialization 设计；无正式独立 benchmark |
| primary/adjacent/path 分区 | evidence runner + controller | 已实现；正式 gold 与检索 recall 指标缺失 |
| five-field contract | controller | 已实现 |
| ClaimUnit binding | controller | 已实现；历史 AO07 暴露 invalid-surface 跨路线权威问题 |
| typed support/relation scope | controller | 已实现；真实输出历史观察显示 typed support 极弱，当前版本无正式验证 |
| semantic/action boundary detector | runner + taxonomy + evaluator | 已实现但逻辑重复；独立 detector gold set 缺失 |
| canonicalization | runner 旧 v3.2–v3.4 分支 + controller | 多版本并存；需保留一个权威实现并做消融 |
| ACCEPT/MANUAL_REVIEW/BLOCK | 当前 controller 实际为 accepted candidate / blocked human review 两状态 | 两状态已实现；与论文三状态形式化需统一 |
| 自动评价 | `evaluation_engine_v1.py` | 已实现；不是人工 gold |
| 协议/manifest | `experimental_protocol_v1.py` + 历史 manifests | 部分完成；缺完整 frozen environment/model/prompt/output binding |
| persistence/atomicity | 上游 storage + min_exec/P0 历史 | 上游存储可用；实验权威 persistence 未闭合，且 P0 已失败关闭 |
| stability | `run_stability_controller.py` | 代码存在；当前正式稳定性结果缺失 |
| human annotation | `human_annotation_tool.py` + TSV | 模板层存在；盲评、双人、裁决、一致性统计缺失 |

方法结论：**“方法原型和审计架构已实现，但 publication-grade evaluation system 未完成”。**

## 9. 各基线/方法实现位置

| 方法 | 当前实现位置 | 当前可用性 |
|---|---|---|
| no-retrieval | `run_no_retrieval_tests_v3.py` | 可复用实现；无正式独立测试结果 |
| vanilla RAG | v1/v2：`run_aquaculture_tests.py`, `run_aquaculture_tests_v2.py`，调用 `QueryParam(mode="naive")` | 仅历史；缺 v3/正式统一协议 runner |
| Original LightRAG | 框架：`lightrag/lightrag.py`, `lightrag/operate.py`, `lightrag/base.py`, `lightrag/kg/*`；支持 local/global/hybrid/mix | 框架在，但项目实验没有同数据、同 prompt、同模型、同输出合同的正式对照 runner |
| structured path | `run_structured_path_tests_v3.py` | 本地 lexical/path baseline，不等于 Original LightRAG |
| evidence-constrained | `run_evidence_constrained_path_tests_v3.py` + `evidence_constrained_explanation_controller_v1.py` | 方法主体；需重构、冻结、release validation 和独立评测 |
| prompt-only constraint | 无独立实现 | `MISSING` |
| post-hoc guard only | 可从现有组件设计消融，但无冻结独立路径 | `MISSING` |

计划文件中曾预期但当前缺失：

- `run_aquaculture_tests_v3.py`
- `run_state_case_explanation_tests_v3.py`
- `analyze_v3_manual_evaluation.py`
- `aquaculture_knowledge_v3.txt`
- `results_v3/question_naive_rag_results_full.md`
- `results_v3/question_strict_evidence_constrained_results_full.md`
- `results_v3/v3_manual_evaluation.tsv`
- `results_v3/v3_evaluation_summary.md`
- `results_v3/v3_experiment_comparison_report.md`
- `results_v3/v3_failure_analysis.md`

## 10. 论文升级能力缺口

### 10.1 baseline 缺口

- 缺统一协议的 vanilla vector/naive RAG。
- 缺 Original LightRAG 图检索 baseline。
- structured path 与 evidence path 共享大量代码，需要确保差异只来自证据约束。
- 缺 prompt-only 和 post-hoc-only 对照，难以证明改进不是 prompt/detector 单独造成。

### 10.2 消融缺口

至少缺以下冻结消融：

- 去 primary evidence binding；
- 去 support-state；
- 去 missing-edge disclosure；
- 去 action guard；
- 去 canonicalization；
- prompt-only；
- post-hoc detector-only。

### 10.3 证据干预缺口

缺：

- primary evidence removal；
- adjacent evidence substitution；
- conflict evidence injection；
- missing-edge deletion；
- alias/order perturbation。

这是验证“模型是否真正依赖证据”而非“事后补引用”的关键。

### 10.4 多模型缺口

- 当前协议冻结模型标签以 Qwen2.5-14B 历史配置为主。
- 没有至少两个不同模型系列的正式验证。
- 没有将模型选择与方法调参严格分阶段。

### 10.5 人工标注缺口

- 没有每个 claim 的 primary/adjacent/blocked/support/missing-edge/action-boundary 金标准。
- 没有两名独立水产领域标注者、第三人裁决和盲法记录。
- 没有 Cohen’s kappa/Fleiss’ kappa/ICC 等一致性分析。
- 当前人工评分表包含单 reviewer 字段和历史分数，但不能替代独立 gold。

### 10.6 detector 验证缺口

- semantic/action detector 自身参与方法控制和自动评价，存在循环验证。
- 没有独立 150–300 句 detector set。
- 没有 precision、recall、F1、FPR、FNR 和分类混淆矩阵。
- 历史文件已记录否定句、mixed concession、动作边界等误判风险，说明必须独立验证。

### 10.7 统计能力缺口

- 没有预注册的主指标和样本量/功效理由。
- 没有正式 paired bootstrap CI、效应量、McNemar/Wilcoxon/Friedman/Holm 方案的冻结实现。
- 没有重复运行下 evidence-selection consistency 与 answer consistency。
- 没有安全性与 over-blocking/safe utility 的联合分析。

## 11. hold7、sanity、frozen 等开发污染

| 集合/资产 | 污染事实 | 允许用途 |
|---|---|---|
| hold7 | 多轮 prompt、canonicalization、detector、controller、AO/RC 修订均围绕其失败演进 | 开发压力集、回归集、负结果演进 |
| sanity25 | 多个 citation adapter、dry-run、API subset、gate 修订使用 | sanity/calibration，不是独立 test |
| frozen30 | 曾被称 full/frozen，后续又有 promptfix、targeted rescore、manual pass | 历史 candidate closure，不是独立 test |
| hold5/retry IDs | 从已知失败/缺失样本衍生 | 恢复/诊断，不是正式 sample |
| v3.1 30/30 | targeted corrections 后的 manual closure | 说明开发闭环，不说明泛化 |
| v3.2/v3.3/v3.4 5/7 等 | 同一小集合上反复迭代，且 failure migration | 负结果和机制讨论，不是 performance claim |

元数据层面，`results_v3/` 文件名中约有 221 个含 hold7、72 个含 sanity25、13 个含 frozen30、90 个含 dryrun、259 个含 API、68 个含 manual。命名高度密集且不能单独证明运行类型或权威性。

## 12. 正式独立测试集与人工金标准

### 12.1 当前状态

- formal independent test set：`MISSING`
- formal detector validation set：`MISSING`
- formal evidence perturbation set：`MISSING`
- claim-level human gold：`MISSING`
- blind multi-rater adjudication：`MISSING`
- inter-rater agreement：`MISSING`

### 12.2 最小正式数据分层

未来必须严格分开：

```text
source/knowledge construction set
  != calibration set
  != development/regression set (hold7/sanity)
  != detector validation set
  != evidence perturbation set
  != untouched independent test set
```

独立测试题建立后，题目、required evidence、gold、detector 规则和方法参数不得再互相反向调节。

### 12.3 最小 claim-level gold 字段

- `claim_id`
- `question_id`
- `primary_evidence_ids`
- `adjacent_evidence_ids`
- `blocked_substitution_ids`
- `expected_support_state`
- `required_missing_edges`
- `allowed_claim_scope`
- `forbidden_action_scope`
- `manual_review_required`
- `annotator_1`, `annotator_2`, `adjudicator`
- `adjudication_reason`

## 13. 疑似重复、过时、孤立文件（仅记录，不处理）

### 13.1 重复/备份

- `results_v3/final_min030_stage_result_backup_20260623_101825/`
- 主目录、backup 和 retry 子目录中有同名逐题输出。
- 11 个不同位置的 `summary.json`。
- 8 组同名 sanity25 evidence-constrained scores/protocol/taxonomy。
- 4 组同名 hold7 evidence-constrained scores/protocol/taxonomy。
- 3 套 P0 root 各含同名 20-file 结构；这是受保护版本链，不应去重或删除。
- 3 套 `rag_storage*` 各含同名 GraphML/KV/VDB 文件；是不同历史索引，不应凭文件名合并。

### 13.2 过时/矛盾

- `aquaculture_knowledge_v3_stats.md` 报告 72 triples/10 paths，落后于当前 78/13。
- `V3_EXPERIMENT_PLAN.md` 预期的多个 runner/正式结果文件尚未出现。
- 早期 status audit 推荐 AO07 或 corrected v2/v3 修复，但当前 P0 closure 已明确关闭该链；旧“next step”不得继续执行。
- `README-zh.md` 为 0 字节，不能承担中文项目说明。

### 13.3 孤立/污染

- `results_v3/min_exec_v1/authority_candidates/run_evidence_constrained_path_tests_v3_wrong_current_runner_copy_20260716.py`：名称已明确错误 current runner copy，只能作为审计历史。
- 6 个非 `.venv` `__pycache__` 目录、102 个 `.pyc`。
- 30 个 `.DS_Store`。
- `results_v3/min_exec_v1/C2B_pre_execution_capability_preflight_v1.zip`：历史 P0 archive；不得作为新上传包基础。
- 某历史 observation 内含完整 `pycache/Library/Frameworks/...` 和本机绝对路径形态，属于包污染。

## 14. 敏感文件排除清单

以下只记录名称和排除理由；未读取内容：

| 相对路径 | 存在 | 排除理由 | 上传分类 |
|---|---|---|---|
| `.env` | 是 | 可能含 API key、token、base URL、provider/模型私有配置 | `SENSITIVE_NAME_ONLY_DO_NOT_READ` |
| `.idea/workspace.xml` | 是 | 可能含本机路径、IDE 会话和运行配置 | `SENSITIVE_NAME_ONLY_DO_NOT_READ` |
| `.venv/` | 是 | 本机环境、安装路径、可执行文件及第三方包；体积巨大 | `SENSITIVE_NAME_ONLY_DO_NOT_READ` |
| `env.example` | 是 | 配置模板，可能包含 endpoint/key 字段名或示例值 | `SENSITIVE_NAME_ONLY_DO_NOT_READ` |
| `config.ini.example` | 是 | 配置模板，可能包含 endpoint/provider 配置 | `SENSITIVE_NAME_ONLY_DO_NOT_READ` |
| `examples/.env.oai.example` | 是 | provider 配置模板 | `SENSITIVE_NAME_ONLY_DO_NOT_READ` |
| `lightrag/api/.env.aoi.example` | 是 | API 服务配置模板 | `SENSITIVE_NAME_ONLY_DO_NOT_READ` |
| `rag_storage*/kv_store_llm_response_cache.json` | 是 | 可能含 prompt、模型输出、来源片段或运行上下文 | `SENSITIVE_NAME_ONLY_DO_NOT_READ` |
| `rag_storage*/kv_store_full_docs.json` | 是 | 可能含完整文档/知识正文 | `SENSITIVE_NAME_ONLY_DO_NOT_READ` |

此外，任何未来拟上传的 execution manifest/protocol log 必须先做独立脱敏检查，重点排除本机绝对路径、环境变量值、provider endpoint、请求/响应头和潜在凭据。当前任务不执行该检查或改写。

## 15. 中文核心/CSCD 最小升级资产缺口

这是设计目标，不是期刊硬门槛：

| 资产 | 当前 | 最小升级方向 |
|---|---|---|
| 有效准入来源 | registry 0 | 先闭合 25–40 个高质量来源的 registry/claim mapping |
| triples | 78（25 needs_review） | 250–500，并保持 source-level provenance |
| reasoning paths | 13（6 partial） | 40–80，明确 full/partial/conflict/missing |
| 全部问题 | 15 calibration + 历史开发集 | 120–200 |
| 独立测试 | 0 | 60–100 untouched |
| 边界/对抗题 | 历史少量且污染 | 30–50 独立设计 |
| 方法路径 | 3 个主要原型 | 至少 B0 no retrieval、B1 vanilla、B2 Original LightRAG、B3 structured、M full method |
| 消融 | 0 套正式 | 至少 5 项核心消融 |
| 人工评价 | 历史单轮/草稿 | 2 名专家盲评，报告一致性 |
| 重复运行 | 无当前正式 | 每题至少 3 次 |
| 统计 | 描述性为主 | 95% CI、效应量、适当配对检验 |
| detector | 未独立验证 | 建独立 detector set，报告 P/R/F1/FPR/FNR |

最小可投稿贡献应收敛为：

1. evidence-boundary-constrained aquaculture explanation task；
2. formalized evidence partition/claim binding/support/missing-edge/action gate；
3. independent benchmark + human gold；
4. 多基线、消融与 safe-utility 结果；
5. 负结果和适用边界。

## 16. 国际 Q2/Q3 增强资产缺口

在中文核心/CSCD 最小包之外，建议增加：

- 40–80 个有效来源、500–1000 triples、80–150 paths；
- 250–400 总问题、120–200 独立测试、60–100 边界/对抗题；
- 5–7 条方法路径，包括 prompt-only/post-hoc-only；
- 至少 2 个不同模型系列；
- 每题 5 次重复；
- 5 类证据干预；
- 2 名独立专家 + 1 名裁决者；
- 自动评价与人工评价一致性；
- detector 完整混淆矩阵；
- 跨来源或有限跨场景测试（仅在来源覆盖允许时）；
- paired bootstrap、McNemar、Wilcoxon/Friedman、Holm correction 和效应量；
- 匿名可公开数据、代码、标注协议、冻结 manifest；
- 重点证明 safety gain 不是由全面拒答换来，报告 safe utility 与 unnecessary review/block rate。

不建议为了“看起来更大”增加真实设备控制、自动投喂机、实时传感器平台、多 Agent、强化学习或多模态。这些不解决当前核心证据与评测缺口。

## 17. 推荐后续任务顺序

本顺序是未来任务规划，不在本阶段执行：

1. **独立审查本报告和上传计划**，确认权威分类、敏感边界和最小上传范围。
2. **研究问题与非主张冻结**：定位为 evidence-constrained explanation reliability，不声称生产控制或稳定优越性。
3. **核心代码静态模块化设计**：拆分 retrieval、evidence scope、citation、claim binding、semantic detector、canonicalization、serialization；不重开 P0。
4. **source registry 与 claim mapping 设计/人工核验**：先补来源链，再扩 triples/paths。
5. **数据分层与 gold protocol 设计**：calibration/dev/detector/perturbation/independent test 严格隔离。
6. **baseline 与消融协议设计**：补 vanilla RAG、Original LightRAG、prompt-only、post-hoc-only。
7. **detector 独立验证设计**：先验证 detector，后允许其进入正式评价。
8. **统计分析计划与样本量理由**：冻结主终点、次终点、重复次数、检验、CI 和效应量。
9. **人类盲评/裁决流程设计**：双人独立评分、第三人裁决、一致性报告。
10. **仅在上述均独立审查通过后**，另行申请方法冻结、正式实验和打包授权。

明确不推荐：

- corrected v3 P0 实施；
- 把 hold7/sanity/frozen30 重新命名为 formal test；
- 将 `results_v3/` 全目录打包；
- 继续用 prompt stacking 替代基线、gold 和统计。

## 18. GPT 上传包规划

### 18.1 通用上传分类规则

| 分类 | 规则 |
|---|---|
| `MUST_UPLOAD` | GPT 无此文件无法判断当前权威状态、方法主体或核心数据边界 |
| `RECOMMENDED_UPLOAD` | 能显著提高审查完整性，但不是第一轮最低必需 |
| `OPTIONAL` | 用于追溯细节或历史背景；只有审查者明确需要时加入 |
| `DO_NOT_UPLOAD` | 过大、开发污染、重复、二进制、版权或与研究审查无关 |
| `SENSITIVE_NAME_ONLY_DO_NOT_READ` | 只提供路径名；不得读取或上传 |

### 18.2 包一：`LightRAG_core_research_review_package`

建议用途：让 GPT 完整理解项目定位、方法代码、三条路径、数据结构、缺口与当前权威边界。

| 分类 | 相对路径 | 用途/上传理由 | 过大 | 脱敏 | 形式 |
|---|---|---|---|---|---|
| MUST_UPLOAD | `results_v3/min_exec_v1/min_exec_v1_publication_upgrade_project_readonly_inventory_and_asset_map_v1.md` | 本盘点、资产分类和导航入口 | 否 | 否 | 原文件 |
| MUST_UPLOAD | `results_v3/min_exec_v1/min_exec_v1_stage_C2_B_P0_infrastructure_substage_closure_with_residual_limitations_and_publication_upgrade_transition_decision_v1.md` | 当前唯一 P0/阶段权威 | 否 | 否 | 原文件 |
| MUST_UPLOAD | `results_v3/min_exec_v1/min_exec_v1_project_wide_status_audit_and_next_stage_roadmap_basis.md` | 核心模块、历史结果和研究缺口的证据化审计 | 否 | 否 | 原文件 |
| MUST_UPLOAD | `run_no_retrieval_tests_v3.py` | B0 实现 | 否 | 检查硬编码路径即可 | 原文件 |
| MUST_UPLOAD | `run_structured_path_tests_v3.py` | structured retrieval 实现 | 否 | 同上 | 原文件 |
| MUST_UPLOAD | `run_evidence_constrained_path_tests_v3.py` | 主方法 integration surface | 可能偏大（约 331 KB） | 检查路径/配置字段，不改内容 | 原文件；不要再嵌套 ZIP |
| MUST_UPLOAD | `evidence_constrained_explanation_controller_v1.py` | claim/evidence/boundary/final decision 核心 | 中等（约 139 KB） | 否 | 原文件 |
| MUST_UPLOAD | `evaluation_engine_v1.py` | 自动评价层 | 中等（约 65 KB） | 否 | 原文件 |
| MUST_UPLOAD | `semantic_boundary_taxonomy.py` | detector/taxonomy | 否 | 否 | 原文件 |
| MUST_UPLOAD | `experimental_protocol_v1.py` | 可比协议与记录 schema | 否 | 检查 runtime path 字段 | 原文件 |
| MUST_UPLOAD | `aquaculture_triples_v3.tsv` | 当前默认 triples 和验证状态 | 否 | 检查 evidence_text 是否可公开 | 原文件 |
| MUST_UPLOAD | `aquaculture_reasoning_paths_v3.md` | 当前 path、partial/missing-edge | 否 | 否 | 原文件 |
| MUST_UPLOAD | `aquaculture_questions_v3.tsv` | calibration schema/gold 隔离示例 | 否 | 仅研究内容 | 原文件 |
| MUST_UPLOAD | `aquaculture_state_cases_v3.tsv` | synthetic state-case schema | 否 | 仅研究内容 | 原文件 |
| MUST_UPLOAD | `references_v3/source_registry.tsv` | 直接证明 registry 当前为空 | 否 | 否 | 原文件 |
| MUST_UPLOAD | `knowledge_source_verification_table.tsv` | 来源状态与缺口底表 | 否 | 检查 URL/本机路径字段后上传 | 原文件 |
| RECOMMENDED_UPLOAD | `lightrag/lightrag.py` | 上游主类和 original LightRAG substrate | 中等 | 否 | 原文件 |
| RECOMMENDED_UPLOAD | `lightrag/operate.py` | naive/KG/mix retrieval 实现 | 中等 | 否 | 原文件 |
| RECOMMENDED_UPLOAD | `lightrag/base.py` | QueryParam/storage 抽象 | 否 | 否 | 原文件 |
| RECOMMENDED_UPLOAD | `run_aquaculture_tests_v2.py` | 历史 vanilla/naive RAG 实现参照 | 否 | 检查环境字段名，不含值 | 原文件 |
| RECOMMENDED_UPLOAD | `minimal_execution_v1.py` | 三路径 orchestration 设计 | 否 | 检查本机路径 | 原文件 |
| RECOMMENDED_UPLOAD | `v3_2_experiment_definition_lock.md` | baseline 隔离定义与污染承认 | 否 | 否 | 原文件 |
| RECOMMENDED_UPLOAD | `results_v3/min_exec_v1/min_exec_v1_stage_B_dataset_knowledge_base_audit_and_extension_design_correction_v3.md` | publication-oriented 数据/指标设计 | 否 | 否 | 原文件 |
| RECOMMENDED_UPLOAD | `面向较好中文核心CSCD及国际Q2Q3应用期刊的优化方案.md` | 期刊升级蓝图 | 否 | 否 | 原文件 |
| RECOMMENDED_UPLOAD | `requirements.txt` | 依赖概览 | 否 | 否 | 原文件 |
| RECOMMENDED_UPLOAD | `setup.py` | 包结构和 Python 版本 | 否 | 否 | 原文件 |
| OPTIONAL | `V3_EXPERIMENT_PLAN.md` | 早期 v3 计划与缺失文件对照 | 否 | 否 | 原文件 |
| OPTIONAL | `EXPERIMENT_README.md` | v2 闭环说明 | 否 | 不上传其中命令环境配置之外的任何私密值 | 原文件 |
| OPTIONAL | `PROJECT_LOG.md` | 历史演进 | 可能较长（约 82 KB） | 检查本机/人员信息 | 原文件 |
| DO_NOT_UPLOAD | `lightrag_webui/`, `lightrag/api/webui/`, `assets/` | UI 与论文方法审查无关 | 是 | 不适用 | 不上传 |
| DO_NOT_UPLOAD | `examples/`, `docs/`, `tests/` | 上游通用材料，不是本研究核心 | 可多 | 不适用 | 不上传，除非审查者点名 |
| DO_NOT_UPLOAD | `results_v3/` 全目录 | 1,170 文件、历史混杂、约 65.8 MiB | 是 | 高 | 不上传 |
| DO_NOT_UPLOAD | `rag_storage*` | cache/完整文档/历史索引，难以证明冻结与脱敏 | 是 | 高 | 不上传 |
| DO_NOT_UPLOAD | `source/*.pdf`, `source/*.xlsx` | 二进制、版权/版本/正文未完成核验；首轮 GPT 审查不需要 | 是 | 待核验 | 不上传 |
| DO_NOT_UPLOAD | `__pycache__/`, `*.pyc`, `.DS_Store`, backup 目录 | 运行/文件系统污染 | 是 | 不适用 | 不上传 |
| SENSITIVE_NAME_ONLY_DO_NOT_READ | `.env`, `.idea/workspace.xml`, `.venv/`, `env.example`, `config.ini.example`, `examples/.env.oai.example`, `lightrag/api/.env.aoi.example` | 凭据/endpoint/本机配置风险 | 是 | 不得读取 | 仅在报告中保留名称 |

包一最小安全范围：约 16 个 MUST 文件。若上传界面支持多文件，优先逐个原文件上传，保留文件名与相对路径；若未来必须 ZIP，应只归档经过独立脱敏检查的上述白名单，不得从项目根目录递归打包。

### 18.3 包二：`LightRAG_publication_upgrade_evidence_package`

建议用途：让 GPT 审查权威状态、失败链、数据/来源证据边界和历史结果可用性，不追求上传所有逐题输出。

| 分类 | 相对路径 | 用途/上传理由 | 过大 | 脱敏 | 形式 |
|---|---|---|---|---|---|
| MUST_UPLOAD | 本报告 | evidence package 目录和分类说明 | 否 | 否 | 原文件 |
| MUST_UPLOAD | P0 closure report（上表完整路径） | 当前权威关闭与禁止边界 | 否 | 否 | 原文件 |
| MUST_UPLOAD | `results_v3/min_exec_v1/min_exec_v1_project_latest_authoritative_state_reconciliation_and_next_stage_gate_decision_v1.md` | 关闭前的完整 authority reconciliation；其旧 next step 由 closure 覆盖 | 否 | 否 | 原文件 |
| MUST_UPLOAD | `results_v3/min_exec_v1/min_exec_v1_stage_C2_B_P0_corrected_v2_independent_review_failure_issue_analysis_and_corrected_v3_bounded_replacement_plan.md` | corrected v2 失败和 v3 仅设计的直接证据 | 否 | 否 | 原文件 |
| MUST_UPLOAD | `results_v3/min_exec_v1/min_exec_v1_project_rebaseline_stage_A_infrastructure_blocked_branch_decision_v1.md` | Stage A 有效历史边界 | 否 | 否 | 原文件 |
| MUST_UPLOAD | Stage B correction v3（上表完整路径） | 数据/KB/指标设计权威候选 | 否 | 否 | 原文件 |
| MUST_UPLOAD | `aquaculture_final_method_v1_0_0_rc2_authority_manifest.final.json` | RC2 历史快照身份，不代表当前权威 | 否 | 检查本机路径/模型字段 | 原文件 |
| MUST_UPLOAD | `aquaculture_final_method_v1_0_0_rc2_API_observation_manifest.final.json` | 历史负观察摘要和边界 | 否 | 检查 provider/路径字段 | 原文件 |
| MUST_UPLOAD | `aquaculture_triples_v3.tsv` | 当前 KB 状态分布 | 否 | evidence_text 可公开性检查 | 原文件 |
| MUST_UPLOAD | `aquaculture_reasoning_paths_v3.md` | full/partial/missing-edge 状态 | 否 | 否 | 原文件 |
| MUST_UPLOAD | `references_v3/source_registry.tsv` | registry 空基线 | 否 | 否 | 原文件 |
| MUST_UPLOAD | `knowledge_source_verification_table.tsv` | pending/partial 来源证据 | 否 | 检查 URL/路径 | 原文件 |
| RECOMMENDED_UPLOAD | `results_v3/min_exec_v1/min_exec_v1_final_method_contract_aligned_hold7_prospective_API_observation_review.md` | 说明某历史 observation 为何不可作为 complete authority | 否 | 检查路径/配置 | 原文件 |
| RECOMMENDED_UPLOAD | `results_v3/min_exec_v1/manual_contract_aligned_hold7_API_observation_20260710T134450Z/execution_manifest.md` | 最有价值的历史负观察 manifest | 否 | 必须先独立脱敏检查 | 原文件 |
| RECOMMENDED_UPLOAD | `results_v3/min_exec_v1/manual_contract_aligned_hold7_API_observation_20260710T134450Z/final_method_hold7_api_output.md` | 真实输出负证据；只在 GPT 要求逐样本审查时加入 | 可能偏大（约 662 KB） | 必须检查 prompt、路径和 provider 信息 | 原文件 |
| RECOMMENDED_UPLOAD | `results_v3/min_exec_v1/min_exec_v1_RC2_fresh_hold7_API_observation_issue_classification_and_stage_closure_decision.md` | RC2 历史问题分类与关闭 | 否 | 检查路径/配置 | 原文件 |
| RECOMMENDED_UPLOAD | `results_v3/final_min030_stage_result/v3_1_full_phase_summary_after_manual_scoring_pass.md` | v3.1 历史 candidate closure 示例，必须附 DEVELOPMENT_ONLY 标签 | 否 | 检查 reviewer 信息 | 原文件 |
| OPTIONAL | `results_v2/v2_experiment_comparison_report.md` | v2 pilot 三路径对比 | 否 | 检查 reviewer/日期 | 原文件 |
| OPTIONAL | `results_v2/v2_manual_evaluation_audit_report.md` | 历史评分审计 | 否 | 检查人员信息 | 原文件 |
| OPTIONAL | `references_v3/KV3_*/verification_note.md` | 5 个 partial 核验模板 | 否 | 检查来源 URL | 建议未来合入白名单 ZIP |
| OPTIONAL | `source/README_source_folder.md` | 来源目录边界说明 | 否 | 否 | 原文件 |
| DO_NOT_UPLOAD | P0 historical/v1/v2 `code/`、fixtures、tool locks 全根 | 权威失败、不可执行，论文第一轮审查无需全部代码 | 多 | 可能含本机/工具信息 | 不上传；GPT 点名时逐文件提供 |
| DO_NOT_UPLOAD | 所有 hold7/sanity25 scores/protocol/taxonomy 全量 | 重复、开发污染、运行模式混杂 | 是 | 中 | 不上传 |
| DO_NOT_UPLOAD | `summary.json` 全量 | 11 个同名且部分 stale | 多 | 中 | 不上传 |
| DO_NOT_UPLOAD | `final_min030_stage_result_backup_*/` | 备份副本 | 否 | 中 | 不上传 |
| DO_NOT_UPLOAD | `C2B_pre_execution_capability_preflight_v1.zip` | 历史 archive，含失败 P0 链且有污染记录 | 否 | 高 | 不上传 |
| DO_NOT_UPLOAD | `source/*.pdf`, `source/*.xlsx` | 未完成权利/内容/版本核验 | 是 | 待核验 | 首轮不上传 |
| SENSITIVE_NAME_ONLY_DO_NOT_READ | 第 14 节全部路径 | 凭据、endpoint、本机配置或缓存内容风险 | 是 | 不得读取 | 不上传 |

包二最小安全范围：12 个 MUST 文件；建议逐个原文件上传。只有在完成“文件白名单 + 脱敏审查 + 体积核对 + authority label sidecar”后，才建议未来归档为 ZIP。不得将整个 `results_v3/min_exec_v1/` 递归归档。

### 18.4 足以让 GPT 完整审查项目的最小集合

第一轮完整项目审查可由以下 18 个原文件完成：

1. 本报告；
2. P0 closure report；
3. project-wide status audit；
4. Stage B correction v3；
5. 期刊升级方案；
6–8. 三个 v3 runner；
9. evidence controller；
10. evaluation engine；
11. semantic taxonomy；
12. experimental protocol；
13. triples v3；
14. paths v3；
15. questions v3；
16. state cases v3；
17. source registry；
18. knowledge source verification table。

第二轮若需判断 Original LightRAG/vanilla baseline，再补：

- `lightrag/lightrag.py`
- `lightrag/operate.py`
- `lightrag/base.py`
- `run_aquaculture_tests_v2.py`
- `requirements.txt`
- `setup.py`

### 18.5 绝对不能上传

- `.env` 及任何真实 key/token/base URL/cookie/credential/proxy/secret。
- `.idea/workspace.xml` 和 `.venv/`。
- 未经脱敏的 LLM response cache/full-doc storage。
- 整个项目根目录、整个 `results_v3/` 或整个 `min_exec_v1/` 的递归 ZIP。
- 历史 P0 ZIP 作为新上传包。
- `__pycache__`、`.pyc`、`.DS_Store`、backup。
- 未确认版权/公开权的 source PDF/XLSX。

## 19. 对必答问题的直接回答

1. **项目是否需要重建？**  
   不需要整体重建。保留上游 LightRAG、核心 runner/controller 和数据结构；需要模块化、冻结、来源/数据/评测资产重建。

2. **核心方法实际分布在哪些文件？**  
   主要在 `run_evidence_constrained_path_tests_v3.py`、`evidence_constrained_explanation_controller_v1.py`、`run_structured_path_tests_v3.py`、`semantic_boundary_taxonomy.py`、`evaluation_engine_v1.py` 和 `experimental_protocol_v1.py`。上游 `lightrag/` 是框架底座，不是主要创新落点。

3. **哪些资产可直接复用？**  
   上游 LightRAG 核心、依赖说明、现有 schema、当前报告/权威报告可直接用于审查；方法代码和结构化知识需有界重构/核验后用于正式实验。

4. **哪些数据只能作为开发资产？**  
   hold7、sanity25、frozen30、v3 calibration 15Q/5 cases、needs_review triples、partial paths、promptfix/targeted/retry 集。

5. **哪些结果是当前权威结果？**  
   P0 closure 的失败关闭/NOT_RUN/不授权边界，以及本报告的盘点结论。没有当前权威正向方法性能结果。

6. **当前最主要的论文缺口是什么？**  
   独立测试集和 claim-level human gold，其次是来源 registry、完整 baseline/消融/证据干预、detector 独立验证和统计/盲评。

7. **哪些文件足以让 GPT 完整审查项目？**  
   第 18.4 节的 18 个首轮原文件；判断原始 LightRAG baseline 时再加 6 个补充文件。

8. **哪些文件绝对不能上传？**  
   第 18.5 节所列敏感、缓存、环境、整库递归包、未授权二进制来源和污染文件。

9. **后续最小安全打包范围是什么？**  
   包一 16 个 MUST 原文件或包二 12 个 MUST 原文件；先白名单、后独立脱敏、再决定是否 ZIP。不得递归打包目录。

## 20. Readiness

本报告已完成当前阶段要求的项目地图、核心依赖、数据/来源、权威分类、资产复用、方法完成度、论文差距和两个 GPT 上传包规划。存在的来源/历史状态不确定项已 fail-closed 分类为 `UNKNOWN_NEEDS_REVIEW`，不妨碍对“盘点和上传规划本身”的独立审查。

`ready_for_GPT_independent_review_of_project_inventory_asset_map_and_upload_package_plan_only`
