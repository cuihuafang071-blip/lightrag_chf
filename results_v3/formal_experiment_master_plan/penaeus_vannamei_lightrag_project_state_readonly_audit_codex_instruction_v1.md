你现在位于项目：

```text
/Users/cuihuafang/projects/LightRAG
```

# 当前阶段

```text
CURRENT_STAGE =
PROJECT_STATE_RECONCILIATION
_AGAINST_FROZEN_RESEARCH_DIRECTION_ONLY

PRIMARY_RESEARCH_DIRECTION =
PENAEUS_VANNAMEI_WATER_QUALITY_FEEDING_EXPLANATION

SECONDARY_BOUNDARY_SCENARIO =
RAS_MAINTENANCE_AND_ACTION_BOUNDARY

RESEARCH_DIRECTION = FROZEN
```

主研究目标是：

> 构建并验证面向南美白对虾水质—摄食解释的条件化证据充分性与动作边界约束 LightRAG 方法。

核心变量为溶解氧、氨氮、亚硝酸盐；研究重点为证据条件适用性、直接摄食与代理证据区分、missing-edge 识别、证据可追溯性和动作边界控制。

# 唯一任务

对当前项目进行一次全面但有边界的本地只读扫描，整理项目代码、数据集、知识库、问题集、模型配置、历史实验和正式证据资产，判断：

1. 现有项目真实完成了什么；
2. 哪些文件是正式权威输入；
3. 哪些成果可直接复用于最终论文实验；
4. 哪些内容属于历史版本、旧方向、废弃路线或重复实现；
5. 数据集、知识库、模型选择和四路径实验分别完成到什么程度；
6. 距离可支撑论文发表的完整实验还缺哪些必要工作；
7. 下一步最短、最高效的执行路线是什么。

不得重新进行 A/B 方向比较，也不得重新设计研究方向。

# 允许读取

只读扫描与研究有关的：

```text
Python代码
TSV / CSV / JSON / JSONL
Markdown报告
问题集及问题蓝图
知识三元组、reasoning paths和正式证据registries
Stage2C–Stage2G正式产物
results_v3历史实验结果
manifest及hash记录
requirements和环境说明
LightRAG相关本地代码
```

重点核对：

```text
run_evidence_constrained_path_tests_v3.py
aquaculture_triples_v3.tsv
aquaculture_reasoning_paths_v3.md
现有question TSV
Stage2F-D / E0 / E正式文件
A/B正式比较矩阵与决策报告
Stage2G-A和Stage2G-B0设计
历史hold7、frozen30、v3.x、min_exec_v1结果
```

# 严格禁止

```text
不得修改任何现有文件
不得运行任何Python脚本、builder、validator或dry-run
不得运行LightRAG、embedding、索引或检索
不得调用模型、API或外部服务
不得执行baseline或正式实验
不得重新提取文献或新增证据
不得修改正式source、claim、evidence或transaction
不得重新选择A/B方向
不得读取、输出或泄露.env、API key、token、secret、base_url
不得执行Git add/reset/clean/checkout/commit/branch/push
不得移动、删除、重命名或归档项目文件
不得生成下一阶段执行指令
```

# 只允许创建两个文件

创建目录：

```text
results_v3/project_state_reconciliation/
```

如果目录或目标文件已存在，写入前 `FAILED_CLOSED`，不得覆盖。

## 文件1：文件级盘点表

```text
results_v3/project_state_reconciliation/
penaeus_vannamei_lightrag_current_project_file_inventory_v1.tsv
```

每行至少包含：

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

状态必须从明确闭集中选择，例如：

```text
AUTHORITATIVE
REUSABLE
REQUIRES_REVISION
HISTORICAL_ONLY
OBSOLETE
DUPLICATE_OR_SUPERSEDED
UNKNOWN_REQUIRES_REVIEW
```

不要仅按文件名判断，必须结合文件内容、阶段状态和上游关系判断。

## 文件2：项目状态与论文实验缺口报告

```text
results_v3/project_state_reconciliation/
penaeus_vannamei_lightrag_current_project_state_and_publication_experiment_gap_analysis_v1.md
```

报告必须包括：

1. 冻结研究目标、研究问题和非目标；
2. 项目目录及核心代码结构；
3. 当前数据集现状；
4. 当前知识库和正式证据现状；
5. 当前问题集及开发集/测试集现状；
6. 当前模型、embedding和调用链现状；
7. 历史实验及其当前证据效力；
8. B1 No Retrieval、B2 Ordinary LightRAG、B3 Structured Evidence Path、M Proposed Method 的现有基础；
9. 可直接复用、需要修订、仅作历史记录和不再使用的内容；
10. 当前是否存在已构建可检索知识库，还是仅存在 triples、paths、registries和设计；
11. 模型选择是否真正完成；
12. 距离完整论文实验的必要缺口；
13. 按依赖关系排序的最短后续路线；
14. 当前 readiness 和停止结论。

# 必须独立核对的事实

至少确认并给出具体文件来源：

```text
FORMAL_SOURCE是否为18
FORMAL_CLAIM是否为104
FORMAL_EVIDENCE_SUPPORT是否为208
ATOMIC_TRANSACTION是否为104
```

同时回答：

```text
正式问题数据集是否已经冻结
开发集/测试集是否已经划分
知识库是否已经实际构建
LightRAG索引是否存在且有效
最终生成模型是否已选择
embedding模型是否已选择
四路径是否均有可执行实现
正式实验合同是否已冻结
是否存在可支持论文结论的正式实验结果
```

不得把设计文件、历史运行或局部测试误写成“已经完成正式实验”。

# 后续路线要求

后续计划只保留论文必需阶段，原则上应围绕：

```text
R2 问题数据集和证据范围冻结
→ 模型与embedding选择
→ 最小知识库和实验输入构建
→ 小规模检索链验证
→ 四路径实验合同冻结
→ 正式实验
→ 自动评价
→ 人工评分与统计
→ 论文结果收口
```

如现有项目情况表明顺序需要调整，可以提出，但必须说明依赖依据，不得新增生产级backend、在线事务或与论文无关的工程阶段。

# 完成检查

完成前确认：

```text
created files = 2
existing files modified = 0
code execution = 0
builder / LightRAG / model / API / experiment = 0
protected data modified = 0
secret files accessed = 0
```

# 成功状态

完成两个文件后立即停止，只能报告：

```text
PROJECT_SCAN = COMPLETE
FILES_CREATED = 2
FILES_MODIFIED = 0
CODE_OR_EXPERIMENT_EXECUTED = NO

NEXT_READINESS =
READY_FOR_GPT_INDEPENDENT_PROJECT_STATE_REVIEW_ONLY
```

不得自动进入 R2、模型选择、知识库构建或任何代码修改。