# GPT 独立项目状态复核报告 v1

## 1. 复核结论

```text
GPT_INDEPENDENT_PROJECT_STATE_REVIEW = PASS_WITH_ONE_ROUTE_CORRECTION

PROJECT_STATE_BASELINE = ACCEPTED
PROJECT_SCAN = CLOSED
RESEARCH_DIRECTION = FROZEN
FORMAL_EVIDENCE_AUTHORITY = READY
PUBLICATION_EXPERIMENT_READINESS = NOT_READY
```

两份盘点产物可以作为后续项目推进的当前状态基线。无需重做项目扫描，也无需创建 correction package。

## 2. 文件复算

### 文件级盘点表

```text
rows = 83
columns = 14
bytes = 23,748
duplicate relative_path = 0
blank required cells = 0

SHA-256 =
5a14f86ccb16b0a9ee0e5a3d45111eeaf5acad766a75b6f87b865eb6efb1bb60
```

规定的 14 个字段全部存在：

```text
relative_path
file_type
size_bytes
modified_time
research_role
current_status
authority_level
related_stage
related_method_path
reusable_for_final_experiment
requires_revision
obsolete_or_historical
reason
recommended_action
```

分类分布：

```text
AUTHORITATIVE = 23
REUSABLE = 16
REQUIRES_REVISION = 11
HISTORICAL_ONLY = 30
DUPLICATE_OR_SUPERSEDED = 2
OBSOLETE = 1
```

未发现：

```text
AUTHORITATIVE同时标为历史/过时
AUTHORITATIVE要求修订
OBSOLETE仍标为可直接复用
重复或被取代文件仍标为可直接复用
敏感文件路径进入盘点表
```

### 项目状态与实验缺口报告

```text
lines = 253
bytes = 20,993

SHA-256 =
33dbc77b721e181d595f87fef154091230be8a8a49a7221a99a18a9d5449e3e0
```

报告引用的所有具体文件名均能在盘点表中找到对应记录。

## 3. 通过的核心判断

以下结论有清晰文件级依据，且报告没有把设计、旧索引或历史运行误写为正式实验成果：

```text
FORMAL_SOURCE = 18
FORMAL_CLAIM = 104
FORMAL_EVIDENCE_SUPPORT = 208
ATOMIC_TRANSACTION = 104

FORMAL_QUESTION_DATASET = NOT_FROZEN
DEV_TEST_SPLIT = NOT_FROZEN
CURRENT_FORMAL_KNOWLEDGE_BASE = NOT_BUILT
CURRENT_VALID_LIGHTRAG_INDEX = NOT_AVAILABLE
FINAL_GENERATION_MODEL = NOT_SELECTED
EMBEDDING_MODEL = NOT_SELECTED
FOUR_PATH_CONTRACT = NOT_FROZEN
FORMAL_EXPERIMENT = NOT_RUN
PUBLICATION_SUPPORTING_FORMAL_RESULTS = NO
```

报告正确区分：

1. Stage2F-D/E0/E 正式权威证据；
2. Stage2G-A/B0 设计规格；
3. 旧 triples、paths 和 LightRAG storage；
4. 历史 frozen30、hold7、v3.x 与 min_exec_v1 开发结果；
5. 需要重绑定的 B1、B2、B3、M 代码基础；
6. 尚未完成的正式论文实验。

## 4. 四路径判断

```text
B1 = runner骨架存在，需绑定R2问题集和统一合同
B2 = 仅有历史Ordinary LightRAG实现，当前正式路径缺失
B3 = 历史structured-path骨架存在，需改用正式证据投影
M  = 技术储备较多，但仍绑定旧triples/paths和历史问题
```

因此：

```text
FOUR_PATHS_EXECUTABLE_UNDER_ONE_FROZEN_CONTRACT = NO
```

该判断成立。

## 5. 唯一路线修正

报告将后续路线写为：

```text
R2
→ 模型与embedding选择
→ 最小知识库和实验输入构建
→ 小规模检索链验证
```

其中生成模型可以在 R2 开发集和 gold evidence transaction 上先行选择；但 embedding 的最终选择需要可检索的正式语料投影和最小索引，不能在这些资产存在之前完成。

后续应采用：

```text
R2 问题数据集与证据范围冻结
→ 生成模型候选比较与主模型冻结
→ 最小知识库/检索投影构建
→ embedding候选检索验证与冻结
→ 小规模端到端检索链验证
→ 四路径实验合同冻结
```

也可以把生成模型选择与最小知识库构建设为两个互不写入正式测试集的并行准备任务，但 embedding 必须在正式检索投影之后冻结。

该修正不影响当前唯一下一阶段仍为 R2，也不要求修改现有盘点文件。

## 6. 复核边界

本轮能够独立确认：

```text
上传文件的bytes与SHA-256
盘点表结构、唯一性和交叉字段一致性
报告与盘点表之间的文件引用一致性
项目状态分类逻辑
当前readiness与阶段边界
```

本轮没有完整项目目录挂载，因此无法独立确认：

```text
仓库实际总文件数
未列入盘点表的全部文件
Git工作树实际状态
扫描过程中是否确实零修改
18/104/208/104原始registries的逐行内容
旧LightRAG索引是否可加载
```

这些属于 Codex 本地扫描所申报的执行事实。本报告只确认两份产物没有内部矛盾，且其结论与既有冻结项目基线一致。

## 7. 当前权威状态

```text
PROJECT_STATE =
FORMAL_EVIDENCE_READY_BUT_PUBLICATION_EXPERIMENT_NOT_READY

R1_RESEARCH_DIRECTION_FREEZE = COMPLETE
PROJECT_STATE_RECONCILIATION = COMPLETE

BUILDER = PAUSED
LIGHTRAG = NOT_AUTHORIZED
MODEL_API = NOT_AUTHORIZED
FORMAL_EXPERIMENT = NOT_AUTHORIZED
```

## 8. 唯一下一阶段

```text
NEXT_STAGE =
R2_FORMAL_EXPERIMENT_EVIDENCE_SCOPE
_AND_QUESTION_DATASET_FREEZE

NEXT_READINESS =
READY_FOR_R2_TASK_SCOPE_CONFIRMATION_ONLY
```

R2 只负责冻结：

```text
主方向正式证据子集
问题类型与问题蓝图
开发集/正式测试集/RAS边界集
independence-cluster隔离
question到formal transaction的绑定
```

R2 不运行模型，不构建知识库，不执行检索，不进入正式实验。
