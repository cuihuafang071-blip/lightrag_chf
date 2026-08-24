# AquaFeed-Agent Existing-Asset Feasibility Audit v1

审计日期：2026-08-24  
项目根目录：`/Users/cuihuafang/projects/LightRAG`  
Git 分支：`aquaculture-v2-experiments`  
审计 HEAD：`305844e9c50c16e91c9722f293882cf7dbbd9d6d`  
阶段：`AQUAFEED_AGENT_DIRECTION_FEASIBILITY_AND_EXISTING_ASSET_AUDIT_ONLY`

审计边界：本报告只基于仓库静态文件、代码和既有汇总产物；未运行项目代码、训练、推理、dry-run、replay、评分或 GPU 检查，未联网、未调用 API、未安装依赖、未下载数据，未读取 `.env`、凭据、base URL 或受保护 `FORMAL_TEST` 语义内容。正式题目只引用已有汇总计数与 runner 中的静态数量合同。审计开始前已有一个与本报告无关的未跟踪文件 `results_v3/project_scale_and_experimental_asset_inventory_for_peer_comparison_v1.md`；本次未修改它。

## 1. Executive Decision

### 决策

```text
FINAL_READINESS = C. FEASIBLE_BUT_REQUIRES_MAJOR_REBUILD
REUSE_DECISION = RETAIN_RESEARCH_INFRASTRUCTURE; REBUILD_MULTIMODAL_CORE_IN_AN_ISOLATED_MODULE
WORKLOAD_DECISION = HIGH
```

该判断的含义是：**研究方向在单卡、冻结编码器、小头/小 router 的限定方案下具有静态工程可实施性，但这种可实施性不是由当前 LightRAG 多模态资产支撑的。** 当前仓库拥有较成熟的实验冻结、结构化记录、哈希校验、证据边界和统计审计能力；然而 AquaFeed-Agent 的核心——音视频数据接入、预处理、时序编码、分类、预测不确定性、质量与冲突估计、选择性路由、风险—覆盖率和成本评价——均未实现。

因此，从当前项目到 AquaFeed-Agent 的真实距离不是“给 LightRAG 加一个 router”，而是：

1. 新建一条完整的多模态学习与评价链；
2. 选择性移植现有实验治理外壳；
3. 将 LightRAG/KG 降为可选后续解释组件，而非第一篇论文的核心依赖。

按目标系统的功能模块而非仓库 LOC 粗略估计，能直接或小改复用的目标相关工程只约 **15%–25%**。计算依据是本报告“Missing Capability Matrix”的 17 项核心能力中，仅选择性阻断和成本计数存在局部概念基础，其余目标核心均缺失；可复用部分主要位于外围协议、日志、序列化、哈希和统计框架。该比例不是代码行比例，也不是开发工时承诺。

## 2. Repository Facts

### 2.1 当前正式研究链

`RESEARCH_PROJECT_INDEX.md` 将当前项目定义为南美白对虾水质—摄食/投喂文本问答实验，正式比较为：

- `NR`：no retrieval；
- `SP`：structured path；
- `EC`：evidence-constrained LightRAG。

`results_v3/formal_three_path/run_formal_three_path_experiment_v1.py:525-604` 构造固定的 NR/SP/EC 三路径单元，并硬性检查 93 个唯一 cell；该 runner 是文本问题、文本上下文与结构化 JSON 输出链，不是动态多模态策略 runner。

`results_v3/reproducibility_validation/formal_three_path_v1_0_0_reproducibility_validation_report_v1.md` 记录了既有正式链的静态事实：93/93 正式 cells、72 个新增稳定性 cells、108 个稳定性 observations、RC3 44/44、正式 KB 双重重建字节一致、cluster 统计可重复。它证明的是现有**文本研究包的治理和离线可复现性**，不能证明 AquaFeed-Agent 的模型或数据可行性。

### 2.2 当前主要模块与绑定程度

| 模块 | 真实文件/模块 | 当前作用 | 绑定程度 |
|---|---|---|---|
| retrieval | `lightrag/operate.py`、`lightrag/base.py`、`results_v3/formal_lightrag_kb/run_formal_lightrag_dev_retrieval_v3.py` | 文本切块、向量/KG 检索、field-aware dense 排序 | 高度绑定文本与 claim 检索；抽象接口可借鉴 |
| KG/path | `lightrag/kg/`、`aquaculture_triples_v3.tsv`、`aquaculture_reasoning_paths_v3.md`、`results_v3/formal_lightrag_kb/` | 文本实体关系、显式 path、正式 claim/evidence 图 | 高度绑定文本证据语义 |
| generation | `lightrag/llm/`、`lightrag/lightrag.py`、三类 root runner | 文本 LLM 调用、prompt 组织、回答生成 | provider callable 抽象较通用；payload 和任务高度文本化 |
| evidence constraint | `evidence_constrained_explanation_controller_v1.py`、`results_v3/final_method/` | 对引用、support state、missing edge、动作表达进行约束 | 算法不可直接迁移；状态/阻断设计可借鉴 |
| safety/boundary | `semantic_boundary_taxonomy.py`、`v3_2_definition_compliance_checker.py`、最终方法 validators | 中文答案语义边界、动作化与人工复核 gate | 高度绑定文本模式与旧任务风险 |
| evaluation | `evaluation_engine_v1.py`、`results_v3/formal_three_path/run_formal_three_path_cluster_statistical_analysis_v1.py`、人工评分 TSV | 引用/语义/动作安全评分、cluster permutation、人评合并 | 评分语义不复用；统计与记录框架可小改 |
| dataset | 根目录 questions/cases/triples/paths；`results_v3/r2_formal_experiment_scope/` | 静态文本问题、状态案例、证据 ID 与正式 split | 数据内容不适用于音视频学习；schema 治理可借鉴 |
| model adapter | `lightrag/llm/*.py`、`LightRAG.llm_model_func` | 多文本 LLM provider adapter；HF 文本模型接口 | 通用 callable 可借鉴；没有视觉/音频 encoder contract |
| experiment runner | `minimal_execution_v1.py`、`results_v3/formal_three_path/run_formal_three_path_experiment_v1.py` | 固定数据集×路径执行、结果落盘、完整性检查 | orchestration 模式可借鉴；核心循环需重写 |

### 2.3 通用基础设施与文本 RAG 资产边界

可视为通用基础设施的部分：

- `lightrag/utils.py:108-173` 的控制台/轮转文件日志能力；
- `experimental_protocol_v1.py:79-173` 的协议 dataclass、超参数和运行环境记录；
- `experimental_protocol_v1.py:188-329` 的结构化 result-to-record 和 JSON 落盘模式；
- `results_v3/formal_three_path/run_formal_three_path_experiment_v1.py:525-604` 中的 cell identity、输入 hash、retry/regeneration 计数与覆盖完整性思想；
- `results_v3/formal_three_path/run_formal_three_path_cluster_statistical_analysis_v1.py` 的冻结输入校验、exact permutation、Holm 校正和确定性序列化模式；
- 正式 KB builder 的 closed schema、唯一性、hash 和双构建思想：`results_v3/formal_lightrag_kb/build_v1/build_formal_lightrag_kb_v1.py`。

高度绑定文本 RAG 的部分：文本 chunk/entity/relation retrieval、问答 prompt、citation alias、claim/evidence support state、中文动作词检测、missing-edge 文本披露、NR/SP/EC 三路径。

## 3. Current Asset Inventory

### 3.1 问题与案例资产

| 资产 | 静态规模 | 类型/状态 | 证据路径 |
|---|---:|---|---|
| v1 legacy questions | 10 个问题行 | 无稳定 ID 的遗留文本问题 | `test_questions.txt`（11 行含标题/末行口径） |
| v2 questions | 30 | A–F 六类各 5：单指标风险、多指标联动、摄食/残饵、干预优先级、冲突/临界、证据追溯 | `test_questions_v2.tsv`（31 行含表头） |
| root v3 questions | 15 | 全部 `calibration`；六类计数为 3/3/3/2/2/2 | `aquaculture_questions_v3.tsv`（16 行含表头） |
| root v3 state cases | 5 | calibration 状态案例 | `aquaculture_state_cases_v3.tsv`（6 行含表头） |
| historical v3 frozen file | 30 | 历史开发/回归资产，不作为 AquaFeed 音视频样本 | `results_v3/final_min030_stage_result/aquaculture_questions_v3_full_frozen_manifest_runner_compatible.tsv` |
| current formal blueprint metadata | 100 | DEV 25、FORMAL_TEST 39、RAS_BOUNDARY 36；archetype 为 complete/partial/missing/conflict/condition/action boundary | 计数见 `results_v3/project_scale_and_experimental_asset_inventory_for_peer_comparison_v1.md`；未读取受保护题目语义 |
| formal selected execution | 31 questions × 3 paths = 93 cells | primary 20、supplementary 11，另 8 个 formal `NOT_SELECTED` | 静态数量合同见 `results_v3/formal_three_path/run_formal_three_path_experiment_v1.py:269-306,525-604` |

这些都是**文本问题/状态记录**，不存在音视频文件到 feeding label 的样本映射，也不存在鱼、池、摄像机、场次或时间窗口级 split manifest。

### 3.2 knowledge / triples / paths / evidence

- `aquaculture_triples_v3.tsv`：78 条 triple（79 行含表头），其中 `verified=yes` 53、`needs_review` 25；support type 为 inherited 47、expert candidate 16、needs literature 9、approved formal candidate 6。
- `aquaculture_reasoning_paths_v3.md`：13 条显式路径；文件内 6 条标记 partial，故可推得 7 条非 partial/fully supported。它服务 v3 calibration 文本解释。
- `results_v3/stage2f_formal_evidence_admission/stage2f_e_formal_source_registry_v1.tsv`：18 sources。
- `.../stage2f_e_formal_claim_registry_v1.tsv`：104 claims。
- `.../stage2f_e_formal_evidence_support_registry_v1.tsv`：208 evidence supports。
- `.../stage2f_e_per_claim_atomic_admission_transaction_ledger_v1.tsv`：104 transactions。
- `results_v3/formal_lightrag_kb/build_v1/build_A/generation/`：18 source、104 claim、208 support、104 transaction、104 retrieval、104 sidecar、366 graph nodes、728 graph edges；这些 JSONL 行数与上述 registry 数量一致。
- `results_v3/formal_lightrag_kb/lightrag_workspace_v1/`：存在 graph、chunk/entity/relation vectors 和 KV 文本存储；其内容仍是文本 claim/evidence 投影。

### 3.3 多模态与时序资产核查

对仓库排除 `.git`、`.venv`、`.env*` 和 `FORMAL_TEST` 后按扩展名静态扫描：

- 图像：仅 3 个 PNG，分别是 `assets/logo.png`、`lightrag/api/webui/logo.png`、`lightrag_webui/public/logo.png`；均为界面/logo，不是鱼类实验数据。
- 视频：0 个 `mp4/avi/mov/mkv/webm`。
- 音频：0 个 `wav/mp3/flac/m4a/aac/ogg`。
- 特征：0 个 `npy/npz`。
- 数据表头均为静态问题、状态、triple、source/claim/evidence/transaction 字段；未发现帧率、采样率、窗口、clip、waveform、spectrogram 或序列标签字段。
- Python 静态搜索未发现 OpenCV、torchvision、torchaudio、librosa、soundfile、decord、FFmpeg binding、帧提取、声谱图或时序聚合实现。唯一 `FPS` 命中来自图可视化 UI：`lightrag/tools/lightrag_visualizer/graph_visualizer.py`，不属于视频数据处理。

结论：`MULTIMODAL_DATA = ABSENT`，`MULTIMODAL_LOADER = ABSENT`，`TEMPORAL_FEEDING_DATA = ABSENT`，`AUDIO_VISUAL_FEATURE_EXTRACTION = ABSENT`。

### 3.4 依赖事实

根 `requirements.txt` 只有 aiohttp、gensim、pandas、pipmaster、pydantic、python-dotenv、setuptools、tenacity、tiktoken、xlsxwriter 等；没有 torch、torchvision、torchaudio、OpenCV、librosa、soundfile、decord 或专用多模态训练栈。

正式文本检索 runner 在 `results_v3/formal_three_path/run_formal_three_path_experiment_v1.py:353-389` 运行时导入并检查 `torch`/`transformers`，且显式把文本 embedding 模型放在 CPU；这证明存在过文本 Transformer 推理绑定，不等于仓库已经具备 GPU 音视频训练环境。`results_v3/reproducibility_validation/formal_three_path_v1_0_0_environment_freeze.txt` 记录的复现环境也没有 torchvision/torchaudio/OpenCV/librosa。

## 4. AquaFeed-Agent Target Architecture

本报告只给出研究能力边界，不给出实现代码。最小目标链应为：

```text
AV session manifest + leakage-safe split
  -> synchronized audio/video windows
  -> frozen video encoder + video classifier
  -> frozen audio encoder + audio classifier
  -> q_v, q_a, u_v, u_a, d_av state
  -> budget/utility-aware policy
  -> VIDEO_ONLY | AUDIO_ONLY | AUDIO_VIDEO |
     VIDEO_ENHANCE | AUDIO_DENOISE | MORE_FRAMES | ABSTAIN
  -> feeding prediction or abstention
  -> accuracy/calibration/risk-coverage/cost/robustness evaluation
```

为避免“Agent 只是包装 router”，研究对象至少必须明确：

1. 状态是否随工具调用更新；
2. `MORE_FRAMES`、增强或降噪是否产生新的证据而非只换一个函数名；
3. policy 是否在预算约束下优化错误风险与调用成本；
4. `ABSTAIN` 是否有预先定义的效用/风险含义；
5. 是否与 always-fuse、fixed cascade、confidence threshold、oracle policy 等进行公平比较。

Kimi/LLM 若保留，只能位于核心预测之后的可选解释/编排层，不应决定第一篇论文的主要摄食标签，也不应成为 q/u/d 的估计器。

## 5. Asset Reuse Matrix

复用等级严格采用：`可直接复用`、`小改可复用`、`只能借鉴设计`、`不应复用`。

| 当前资产 | 当前作用 | AquaFeed-Agent 对应作用 | 复用等级 | 所需修改 | 是否建议保留 |
|---|---|---|---|---|---|
| `lightrag/lightrag.py` 的 callable/storage 配置 | 注入 text embedding、LLM、KV/vector/graph storage | 统一 encoder/provider 接口的设计参考 | 只能借鉴设计 | 现有 contract 面向文本；另建 audio/video encoder contract | 是，保留旧模块但不作为新核心 |
| `lightrag/llm/*.py` | 文本 LLM/API adapter | 可选高层解释器 | 小改可复用 | 只在可选解释层使用；不得进入主分类闭环 | 有条件保留 |
| `experimental_protocol_v1.py` 协议 dataclass | 冻结模型参数、重试、缓存、并发、环境 | 冻结数据版本、encoder/head/router、seed、cost policy | 小改可复用 | 扩展为多模态与训练协议；去除文本 prompt 专属字段 | 是 |
| `experimental_protocol_v1.py` result serialization | 统一 sample/path/eval/taxonomy JSON | 统一 session/action/state/prediction/cost 记录 | 小改可复用 | 新 schema；保留稳定 ID 和结构化落盘模式 | 是 |
| `lightrag/utils.py` logging | 控制台和轮转文件日志 | 训练/评价日志 | 可直接复用 | 只需命名空间和敏感字段过滤 | 是 |
| formal runner 的 hash/cell identity | 保护输入、hash payload、检查 cell coverage | 冻结 split、corruption、policy、seed、预算单元 | 小改可复用 | 重写 cell 生成器，保留 hash/coverage 思路 | 是 |
| `minimal_execution_v1.py` | 固定 dataset×三路径 orchestration | baseline/router 的 experiment orchestration | 只能借鉴设计 | 当前路径、dataset、evaluation 均硬编码，核心循环需重写 | 是，作为参考 |
| `evaluation_engine_v1.py` | 中文证据 ID、语义安全、动作化评分 | 分类、校准、风险—覆盖率与成本评价 | 不应复用 | 评分语义完全不同；只可参考结构化 breakdown 形式 | 仅归档 |
| cluster exact statistics runner | cluster equal weighting、exact permutation、Holm | session/tank/farm 聚类统计与 paired policy 比较 | 小改可复用 | 重新定义分析单位、指标、缺失/重复测量模型 | 是 |
| evidence controller `SupportState` | full/partial/needs_review 文本证据状态 | 多模态 evidence sufficiency/abstain 状态的概念参考 | 只能借鉴设计 | 不复用 citation/claim 逻辑；重新定义统计状态 | 是，作为设计参考 |
| evidence controller blocking decision | 文本回答被阻断并转人工复核 | `ABSTAIN`/defer | 只能借鉴设计 | 从规则文本 gate 改为校准的选择性预测决策 | 是，作为安全思想 |
| semantic boundary taxonomy | 中文答案动作与过度外推检测 | 预测安全/拒绝规则 | 不应复用 | 与音视频概率输出无同构关系 | 仅供后续解释层参考 |
| `aquaculture_questions_v3.tsv` 等 | 文本 calibration QA | 音视频 feeding labels | 不应复用 | 不具备样本、时间或模态字段 | 保留历史，不作为训练/测试数据 |
| formal claim/evidence registries | 文献证据身份与 provenance | 后续解释的知识来源 | 只能借鉴设计 | 第一篇论文核心不需要；后续独立接口接入 | 是，冻结保留 |
| formal LightRAG graph/vector workspace | 文本 claim dense retrieval/KG | 可选解释检索 | 不应复用为预测核心 | 与音视频 feature space 和决策目标无关 | 冻结保留，核心链不接入 |
| NR/SP/EC 正式结果与人评 | 旧文本方法比较 | 新论文 baseline 结果 | 不应复用 | 任务、数据、指标均不同，不能跨任务继承结论 | 作为历史记录 |
| reproducibility validation workflow | clean clone、双构建、hash、离线复现 | 多模态数据 manifest、feature cache、metric reproducibility | 小改可复用 | 增加硬件、CUDA、encoder snapshot、split/group hash | 是 |

### 指定资产逐项结论

| 指定项 | 结论 | 依据 |
|---|---|---|
| API/model abstraction | 小改可复用（仅可选解释） | `lightrag/lightrag.py:180-223` 是 text embedding/LLM callable；无 AV encoder contract |
| experiment configuration | 小改可复用 | `experimental_protocol_v1.py:79-173` |
| structured output | 小改可复用 | `experimental_protocol_v1.py:188-285` |
| logging | 可直接复用 | `lightrag/utils.py:108-173` |
| result serialization | 小改可复用 | `experimental_protocol_v1.py:288-329`、正式 JSON/JSONL/TSV 资产 |
| reproducibility | 小改可复用 | 正式 KB builder、freeze manifests、reproducibility report |
| evaluator | 不应复用评分逻辑 | `evaluation_engine_v1.py:72-99,1738-1839` 明确评分 citation/semantic/actionization |
| confidence/uncertainty | 不应复用 | 搜索到的 uncertainty 是中文/英文措辞 governor，不是预测分布、entropy、ECE 或 calibration |
| safety/abstention | 只能借鉴设计 | `EvidenceConstrainedDecision.final_decision/final_blocking_reasons` 是文本 gate，不是 selective classifier |
| routing | 不应复用为目标 router | 现有 field routing 是检索排序；正式 runner 固定遍历三路径，不作单样本动作选择 |
| evidence-state | 只能借鉴设计 | `SupportState` 和 missing-edge contract 可启发“证据不足”状态，但语义需重建 |
| LightRAG/KG | 仅后续可选解释复用 | 正式 workspace 是 104 个文本 claim 的检索/图投影，不服务 AV 状态估计 |

## 6. Missing Capability Matrix

状态定义：`EXISTS` 表示已有可用于目标任务的实现；`PARTIAL` 表示只有可迁移的局部机制；`MISSING` 表示未发现目标功能实现。文本领域同名词不自动算存在。

| AquaFeed-Agent 能力 | 状态 | 仓库事实 | 需要新增的能力边界 |
|---|---|---|---|
| AV-FFIA dataset loader | MISSING | 无 AV manifest/loader，且无 AV 文件 | 数据索引、label、session/group split、同步窗口 |
| audio preprocessing | MISSING | 无 waveform/sample rate/spectrogram 代码或依赖 | 解码、重采样、切窗、归一化/增强 |
| video/frame preprocessing | MISSING | 无视频文件、cv2/torchvision/decord/FFmpeg binding | 解码、采帧、resize/crop、clip 采样 |
| pretrained visual encoder | MISSING | 只有文本 `AutoModel` CPU embedding | 视觉 backbone snapshot 与 feature contract |
| pretrained audio encoder | MISSING | 无音频模型或依赖 | 音频 backbone snapshot 与 feature contract |
| temporal aggregation | MISSING | 数据和代码没有 AV sequence/window | clip/audio window 聚合与 mask |
| modality-specific classifier | MISSING | 现有模型输出文本答案 | 视频头、音频头、融合头 |
| confidence/uncertainty estimation | MISSING | 无 softmax entropy、ensemble、MC dropout、conformal 等 | 明确 epistemic/aleatoric 或可操作 proxy |
| calibration | MISSING | 无 ECE/Brier/temperature scaling | 独立 calibration split、calibrator 和指标 |
| modality quality estimator | MISSING | 无 q_v/q_a | 可测质量特征或学习式 estimator |
| cross-modal conflict estimator | MISSING | 无音视频 prediction/embedding | d_av 定义、校准与冲突标签/代理 |
| corruption/degradation generator | MISSING | 无 AV 数据变换 | 视频/音频退化、缺失、不同步和强度 manifest |
| router/policy | MISSING | 现有 runner 固定执行所有路径；field routing 仅检索排序 | 单样本/序列动作选择与训练/规则基线 |
| selective prediction/abstention | PARTIAL | 文本 controller 可 `blocked_requires_human_review` | 需要概率校准、coverage 控制、reject cost；旧规则不可直接用 |
| tool-cost accounting | PARTIAL | 协议记录 API attempt、retry、network、token budget | 需要 encoder/clip/增强/额外帧的统一成本口径与预算 |
| risk-coverage evaluation | MISSING | 无 selective risk/coverage/AURC | coverage-risk curve、AURC、selective accuracy、预算曲线 |
| multimodal experiment runner | MISSING | `minimal_execution_v1.py` 和 formal runner 都是文本路径 | dataset×degradation×policy×seed×budget 的新 runner |

## 7. Data and Multimodal Infrastructure Gap

### 7.1 数据缺口是首要阻塞，不是普通 loader 工作

当前仓库没有可验证的 AV-FFIA 本地资产、下载/许可记录、标签 schema 或拆分方案。因此在正式编码前无法确认：

- 数据是否能合法、稳定取得；
- 原始标签是否正好对应“摄食评估”而不是检测/强度/行为片段；
- 音频与视频是否同步、采样设备是否一致；
- split 应按 fish、tank、farm、camera、session 还是时间分组；
- 是否存在同一场次片段泄漏到 train/test 的风险；
- 是否有足够独立环境支撑 degradation 和 selective prediction 结论。

所以 Phase A 的第一成果应是**只读核验后的数据说明与 split contract**，而不是先写训练代码。此报告未联网，不能替代该核验。

### 7.2 时序与多模态基础设施为零起点

现有 `water_quality_feeding_cases_v2.tsv` 和 `aquaculture_state_cases_v3.tsv` 是静态状态字段，不含时间戳序列；formal source/claim/evidence registries 也是文献证据身份表。仓库中的 timestamp 代码用于运行日志、文档状态或数据库时间，不是生物行为时序。

因此音视频同步、windowing、variable length、padding/mask、frame/audio rate、feature cache、group-aware sampler、clip-level 到 session-level aggregation都必须新建。

### 7.3 退化与质量标签

q_v/q_a 不能只用 synthetic corruption 强度当作真实质量。需要区分：

- 可控合成退化强度；
- 可观测无参考质量指标；
- 真实场景域偏移；
- encoder/classifier 对退化的实际性能敏感性。

否则 router 可能只学习 corruption generator 的标签，而不是一般化的质量感知。

## 8. Evaluation Infrastructure Reuse

### 8.1 原 evaluator 基本无法直接复用

`evaluation_engine_v1.py:72-99` 的输出字段是 evidence score、semantic safety、hallucination penalty、actionization penalty、citation status 等。`evaluate_answer` 在 `:1738-1839` 通过证据 ID overlap、语义风险数量和动作词触发计算分数。这与多模态分类的 accuracy、NLL、Brier、ECE、risk/coverage、cost/utility 无直接关系。

结论：**原 evaluator 的计算逻辑不复用，只复用 dataclass breakdown、JSONL 落盘、输入身份和汇总风格。**

### 8.2 可复用的评价工程

- 每 sample 完整结构化记录；
- 运行/输入/hash/version 绑定；
- 自动评价与人工评价分层；
- cluster/group 作为推断单位的意识；
- exact/paired test 与多重比较校正框架；
- reproducibility report 中对“计算可复现”和“科学推断强度”的区分。

### 8.3 新评价闭环

在 ground-truth feeding label、group-safe split 和 corruption manifest 已冻结时，以下可自动闭环：

- 单模态/融合 accuracy、macro-F1、NLL/Brier/ECE；
- corruption severity 分层鲁棒性；
- coverage、selective risk、AURC；
- 错误成本、abstain 成本、工具成本与总 utility；
- action 频次、额外帧/增强调用率、预算违规；
- policy 相对 fixed/always-fuse/oracle 的差距。

仍不能完全自动闭环的内容包括真实质量标签有效性、分布外泛化、工具是否具备实际解释性，以及面向现场使用的安全性。第一篇论文若只做离线摄食判断，应避免把自动指标表述为生产安全证明。

## 9. LightRAG / KG Retention Decision

### 9.1 哪些 LightRAG 资产值得保留

1. 实验协议、hash、manifest、cell identity 和结果冻结纪律；
2. logging、结构化序列化和 provider callable 的外围接口；
3. 正式 evidence registry 与 provenance，作为未来解释层的只读资产；
4. cluster-aware 统计、人工/自动评价分层和 reproducibility workflow；
5. safety boundary 与“证据不足转人工”的设计经验。

### 9.2 哪些旧文本 RAG 主线不应带入新系统

- text chunk/entity/relation extraction；
- NR/SP/EC 三路径和固定 93-cell runner；
- citation alias、claim binding、missing-edge 文本披露；
- 中文 actionization/semantic regex evaluator；
- 104 claim 的 dense retrieval 与正式 KG workspace，作为主预测输入；
- 旧问题、旧答案、旧人工分数作为新论文实验数据。

### 9.3 KG 是否是第一篇论文必要模块

**不是。** AquaFeed-Agent 第一篇论文的核心因果链应是退化/缺失/冲突 → 状态估计 → 路由/拒绝 → 风险与成本。KG 不提供 q_v、q_a、u_v、u_a 或 d_av，也不解决音视频分类和 calibration。加入 KG 会引入第二条方法主线、额外评价问题和更难解释的收益来源。

### 9.4 evidence-constrained generation 是否应作为核心方法

**不应。** 当前 controller 约 3,330 行，核心对象是 citation、support state、relation scope、中文回答字段和动作边界（见 `evidence_constrained_explanation_controller_v1.py`）。它可以在未来约束解释文本，但不应定义主预测模型或 selective router。

### 9.5 更合理的去留

LightRAG 应作为后续可选解释模块：当 router 已完成预测或 abstain 后，若用户请求“为什么/有哪些养殖证据”，再让只读 KG/RAG 生成有边界解释。第一篇论文主实验默认关闭该层，以免把外部 LLM 成本、随机性和知识质量混入核心结论。

## 10. RTX 4090 Feasibility

### 10.1 静态判断

对以下限定方案，单张 RTX 4090（24 GB 显存）**原则上合理**：

```text
冻结视觉编码器
冻结音频编码器
训练小型分类头
训练小型 router/calibrator
不微调大型 LLM
Kimi 仅承担可选高层解释/工具编排
```

依据不是现有 GPU 代码，而是目标训练参数主要集中在小头/router/calibrator；冻结 encoder 可避免反向传播保存大部分激活/梯度。现有仓库只证明了文本 Transformer 的静态加载方式，而且正式检索 runner 明确 `.to("cpu").eval()`，不能据此声称已有 GPU 训练能力。

### 10.2 主要显存与训练风险

1. **双 encoder 同时驻留**：视觉与音频 backbone 大小时未知；若同时前向、长 clip 和大 batch，24 GB 仍可能不足。
2. **视频维度**：帧数、分辨率、crop 数和 temporal backbone 是显存主因；`MORE_FRAMES` 若在训练时展开多分支会放大峰值。
3. **端到端微调漂移**：一旦解冻两侧 encoder 或加入大型 cross-modal transformer，单卡结论可能失效。
4. **多视图增强**：同一样本同时保留原始/增强/去噪分支会提高 activation 与 I/O 占用。
5. **特征缓存**：冻结 encoder 后预计算 feature 可减显存与时间，但需要磁盘、版本 hash 和严格避免 train/test 污染。
6. **校准数据量**：calibrator/router 参数虽小，但小样本与域偏移可能导致过拟合；这是统计风险而非显存风险。
7. **输入管线**：视频解码、音频读取和同步可能成为 CPU/磁盘瓶颈，GPU 利用率未必是主要问题。

### 10.3 4090 结论边界

`RTX4090_STATIC_FEASIBILITY = REASONABLE_FOR_FROZEN_ENCODERS_AND_SMALL_HEADS`。在数据、具体 encoder、clip 长度、分辨率、batch 和 precision 未冻结前，不能给出 batch size、训练时间或“必定可训练”的承诺。第一阶段应优先冻结 encoder 并缓存单模态 feature；大型 LLM 不应参与训练。

## 11. Phase-by-Phase Workload

| 阶段 | 工作量 | 可继承 | 必须新建 | 判断依据 |
|---|---|---|---|---|
| Phase A：最小数据与单/多模态 baseline | HIGH | manifest/hash/split 纪律、结果 schema、日志 | 数据核验、AV loader、同步预处理、两 encoder、三类 baseline、group-safe split | 核心数据与 AV 栈完全缺失，依赖也未建立 |
| Phase B：quality/uncertainty/conflict | HIGH | support-state/审计思想 | q_v/q_a、u_v/u_a、d_av、calibration、corruption challenge | 现有 uncertainty 只是文本措辞规则；没有预测分布与质量标签 |
| Phase C：selective router 与 abstention | MEDIUM | fixed cell orchestration、阻断/人工复核概念 | router、utility/reject loss、threshold policy、risk-coverage | 在 A/B 稳定后模型可小型化，但研究定义和评价必须新建 |
| Phase D：tool routing + cost-aware evaluation | HIGH | attempt/retry/network 计数模式 | 工具真实代价、state transition、预算、sequential policy、cost curves | 当前路径不是按样本选择；工具效果与成本都没有实证链 |
| Phase E：完整消融、噪声挑战集和论文实验 | HIGH | freeze/reproducibility/statistics workflow | 多 seed、域/强度挑战、消融、baselines、group statistics、外部/真实退化验证 | 实验矩阵大，且 novelty 与数据独立性尚未验证 |

### runner 是否需要重构

需要。建议**不要修改** `minimal_execution_v1.py` 或正式三路径 runner 来承载新系统。它们硬编码文本 dataset、NR/SP/EC path 和旧 evaluator；将其泛化会增加回归风险并污染已冻结研究链。正确方式是在同一仓库中新增独立多模态 runner，并复用 hash、protocol、serialization 的设计模式。

### 是否值得在当前仓库继续开发

可以继续使用当前仓库，但仅在满足以下边界时：

- 旧 `lightrag/`、`results_v3/formal_*` 和正式资产保持只读/冻结；
- 新方向位于独立顶层 namespace 和独立结果目录；
- 新依赖、配置、数据 manifest、tests 与旧文本链分离；
- 不让 LightRAG 成为 baseline/runner 的隐式必需依赖。

如果无法维持这些边界，则新建独立仓库会比改造旧 runner 更安全。

## 12. Major Risks

| 风险 | 严重度 | 事实基础 | 控制建议 |
|---|---|---|---|
| 实际需要重写大部分核心项目 | HIGH | 17 项目标能力中 14 项完全缺失，2 项仅 partial | 把工作表述为“共享治理外壳的新模块”，不表述为 LightRAG 小改 |
| 多模态基础设施完全缺失 | HIGH | 无 AV 数据、loader、依赖、encoder、时序和 feature | Phase A 单独设数据/基础设施 gate |
| 公开数据接入难度未知 | HIGH | 仓库无 AV-FFIA 文件、许可、manifest | 编码前先核验来源、许可、标签、同步与 split unit |
| 原 evaluator 基本无法复用 | HIGH | 评分计算绑定 citation/semantic/actionization | 新建分类/校准/selective/cost evaluator |
| Agent 可能只是包装 router | HIGH | 当前动作空间尚无 state transition 或真实工具收益证据 | 预定义 sequential state update、预算与强 baseline；否则题目降格为 selective routing |
| uncertainty 与已有工作重复 | HIGH | 当前仓库无相关文献/novelty audit | 编码前完成 targeted literature/novelty matrix；本报告未联网，不能判断新颖性 |
| 工具调用可能无方法贡献 | HIGH | enhance/denoise/more frames 尚未定义真实增益与成本 | 工具必须改变证据、可测成本、在条件子集上有因果式消融 |
| 同时加入 RAG/KG 导致范围过大 | HIGH | 旧文本链本身已含大量证据治理和生成约束 | 第一篇论文默认移除 RAG/KG/LLM 主路径 |
| 自动评价无法完全闭环 | MEDIUM-HIGH | 标签/退化可自动评，但真实质量和现场安全不可自动证明 | 论文声明限定为离线判断；必要时增加盲法质量审阅 |
| 数据泄漏 | HIGH | 音视频片段高度相关，当前没有 session/tank split | split 的最小单位先于训练冻结并 hash |
| 合成退化过拟合 | HIGH | q 与 corruption generator 可能同义 | 保留真实退化子集、未见退化类型和跨设备测试 |
| route collapse | MEDIUM-HIGH | 成本/效用权重不当会总选最便宜、总融合或总 abstain | 报告 action distribution、预算曲线和 oracle gap |
| selective metric 被类不平衡误导 | MEDIUM-HIGH | feeding label 分布未知 | macro 指标、per-class risk、coverage 分层与 calibration |
| 旧仓库依赖污染 | MEDIUM | 根 requirements 无多模态栈，部分 provider adapter 会动态装包 | 新模块使用独立、锁定的环境，不依赖 pipmaster 隐式安装 |
| 沉没成本偏见 | HIGH | 正式 KG/EC 投入很大但与 q/u/d 无直接关系 | 以目标功能相关性而非历史 LOC 决定去留 |

最可能造成工作量失控的部分不是小 router 本身，而是：

1. 数据取得、同步、标签解释和 group-safe split；
2. 真实质量/退化定义与 challenge set；
3. uncertainty/calibration 在域偏移下的可靠性；
4. sequential tools 的真实收益与成本定义；
5. 为追求“Agent”标签额外加入 RAG/KG/LLM，导致研究问题失焦。

## 13. Minimal Viable Research Loop

在正式编码前冻结设计后，最小可行技术闭环应止于：

1. **数据合同**：一个有合法来源、同步音视频、feeding label、session/tank/group ID 的 manifest；训练/校准/测试按 group 隔离。
2. **三个非 agent baseline**：冻结视觉 encoder + video head；冻结音频 encoder + audio head；固定 audio-video fusion head。
3. **基础可靠性**：每模态输出 calibrated probability；报告 clean 与预定义 degradation 下 accuracy/F1/NLL/Brier/ECE。
4. **最小状态**：q_v、q_a 用可审计质量特征或 estimator；u_v、u_a 用经 calibration 的不确定性 proxy；d_av 用模态预测差异。
5. **最小 selective policy**：只先支持 `VIDEO_ONLY/AUDIO_ONLY/AUDIO_VIDEO/ABSTAIN`，与 always-video、always-audio、always-fuse、confidence-threshold 比较。
6. **评价闭环**：accuracy/robustness + risk-coverage/AURC + action distribution + 简单统一成本。
7. **停止门槛**：若 selective policy 不能在预先定义的 coverage/cost 区间降低 risk，停止扩展到 enhance/denoise/more frames。

`VIDEO_ENHANCE`、`AUDIO_DENOISE`、`MORE_FRAMES` 应在最小四动作闭环成立后再进入 Phase D。这样可以先判断论文核心究竟是可靠选择性预测，还是仅靠工具堆叠制造复杂度。

## 14. Recommended Repository Architecture

建议在当前仓库内建立**逻辑与依赖隔离的独立 multimodal module**，而不是扩写 `lightrag/`。本报告不创建任何目录或代码；推荐的边界仅为：

```text
existing frozen text research assets    -> remain read-only
independent AquaFeed data/manifests      -> no FORMAL_TEST reuse
independent AV preprocessing/features    -> versioned by source + encoder hash
independent models/state/router          -> no LightRAG import required
independent multimodal runner/evaluator  -> reuse protocol ideas, not old scorer
optional explanation adapter             -> one-way call into frozen LightRAG/KG
independent AquaFeed results              -> never overwrite results_v3/formal_*
```

核心依赖方向必须单向：`AquaFeed prediction -> optional explanation adapter -> LightRAG`。LightRAG 不应反向成为数据 loader、encoder、router 或标签 evaluator 的依赖。

建议继续使用当前仓库作为开发基础的理由：已有成熟的版本冻结、provenance、结果审计和论文实验管理资产；不建议直接 fork/改造现有正式 runner 的理由：当前模块高度文本化且正式链已冻结，修改会把两个研究问题耦合起来。

## 15. Final Readiness Decision

### 15.1 当前项目到 AquaFeed-Agent 的真实距离

**核心能力距离远，外围研究工程距离近。** 目标系统需要新建几乎整条多模态模型链；当前仓库可提供高质量的实验治理与可复现性模板，但不提供可训练的音视频基础。

### 15.2 最有价值的 5 个可复用资产

1. `experimental_protocol_v1.py` 的版本化协议、参数、重试/缓存/并发审计结构；
2. formal runner 的 cell identity、input hash、coverage 和 protected-input 检查；
3. `experimental_protocol_v1.py` 与 JSON/JSONL/TSV 资产的结构化结果序列化；
4. cluster 统计、人工/自动分层评价和 `reproducibility_validation` 工作流；
5. evidence controller 的“证据状态—阻断—人工复核”设计经验，但仅作 selective abstention 的概念参考。

### 15.3 最大的 5 个缺失能力

1. 可核验的同步音视频数据、标签与 group-safe split；
2. 音频/视频预处理、冻结 encoder、时序聚合与模态分类器；
3. 预测 uncertainty 与 calibration；
4. q_v/q_a 和 d_av 的可验证估计；
5. selective/cost-aware router、risk-coverage 与多模态 runner。

### 15.4 最可能造成工作量失控的部分

数据治理与真实退化、uncertainty/calibration 的泛化、工具动作的真实方法价值，以及把 RAG/KG/LLM 同时加入第一篇论文。

### 15.5 是否继续使用当前 LightRAG 仓库

**建议继续使用，但只把它作为共享研究治理容器，并新建独立 multimodal module。** 不建议改写或复用旧正式 runner；若无法保证冻结资产和依赖隔离，则改用新仓库。

### 15.6 推进时的最小可行技术闭环

同步 AV manifest → group-safe split → 冻结双 encoder → video/audio/fusion 三 baseline → calibrated q/u/d → 四动作 selective policy（含 ABSTAIN）→ risk-coverage-cost 评价。该闭环成立后才增加 enhance/denoise/more frames；LightRAG/KG/LLM 不进入主闭环。

### 15.7 正式编码前必须解决的研究设计问题

1. 摄食标签究竟是行为类别、强度等级、摄食率代理还是风险判断；主要终点是什么？
2. AV-FFIA 的许可、标签定义、同步质量、样本量和独立 group 数是否满足研究问题？
3. split 单位是什么，如何防止同一鱼/池/场次/相邻窗口泄漏？
4. q_v/q_a 的 ground truth 或可审计 proxy 是什么；真实质量与合成 corruption 如何分离？
5. u_v/u_a 采用何种定义，校准集如何独立，域偏移时如何评价？
6. d_av 是概率差、类别冲突、embedding 不一致还是条件模型残差；哪一种可解释且可校准？
7. abstain 的代价、错误的代价、工具调用成本和 coverage 目标如何预先定义？
8. enhance/denoise/more frames 是否真的改变证据并产生可重复收益，还是计算包装？
9. router 是规则、监督学习、bandit 还是序列策略；“Agent”命名需要什么最小行为标准？
10. 强 baseline、消融、oracle 上界、统计单位、多 seed 和停止规则是什么？
11. novelty 相对 selective multimodal fusion、dynamic inference、uncertainty routing 和 test-time acquisition 文献是否成立？需要单独文献审计。
12. 第一篇论文是否明确排除 RAG/KG/水质推理和在线控制，以保持单一研究问题？

### 最终结论

```text
FINAL_READINESS = C. FEASIBLE_BUT_REQUIRES_MAJOR_REBUILD
```

该方向可以基于当前项目的实验治理基础继续推进，但不能基于当前资产宣称已具备 AquaFeed-Agent 原型、数据或方法可行性。最安全现实的转向路径是：**冻结旧 LightRAG 主线；先完成独立 AV 数据与四动作 selective prediction 最小闭环；再决定是否扩展工具和可选解释层。**
