# GPT 独立 R2 候选集审查报告 v1

## 1. 审查结论

```text
GPT_INDEPENDENT_R2_CANDIDATE_REVIEW =
PASS_WITH_BOUNDED_CORRECTION

R2_CANDIDATE_POOL = ACCEPTED
R2_FORMAL_FREEZE = NOT_AUTHORIZED

MODEL_SELECTION = NOT_AUTHORIZED
KNOWLEDGE_BASE_BUILD = NOT_AUTHORIZED
LIGHTRAG_OR_RETRIEVAL = NOT_AUTHORIZED
FORMAL_EXPERIMENT = NOT_AUTHORIZED
```

两份 R2 产物的结构连接、正式 ID 绑定和 split 隔离通过；候选集可以保留。  
但当前 100 道题基本是“每条纳入 claim 生成一道单 claim 问题”，尚不足以直接冻结为论文正式问题数据集。必须在原两个文件内完成一次有限修正，不新增文献、证据、脚本或第三份产物。

## 2. 文件复算

### 候选 TSV

```text
rows = 204
columns = 45
bytes = 501,554
SHA-256 =
b4c9f8d773d18e84a4dceea716a2827f02d9968ef71416a99f8fbca000602652
```

记录组成：

```text
EVIDENCE_SCOPE = 104
QUESTION_BLUEPRINT = 100
```

### 候选冻结报告

```text
lines = 363
bytes = 16,752
SHA-256 =
b69766838c9bd9d37f8cd8fd3dd88fe7b4a34d276ae55c5979f1d1eb5737d869
```

## 3. 已通过的结构检查

```text
unique EVIDENCE_SCOPE formal_claim_id = 104/104
unique question_id = 100/100
duplicate question_visible_input = 0

question unknown claim = 0
question/source binding mismatch = 0
question/evidence binding mismatch = 0
question/transaction binding mismatch = 0
question/scope-field mismatch = 0

each question formal source count = 1
each question evidence-support count = 2
each question atomic-transaction count = 1
```

三个 split 的隔离检查：

```text
independence_cluster cross-split = 0
source_family cross-split = 0
experimental_population_or_dataset_family cross-split = 0
isolation_unit_id cross-split = 0
```

问题分布：

```text
DEV = 25
FORMAL_TEST = 39
RAS_BOUNDARY = 36
```

题型分布：

```text
COMPLETE_SUPPORT = 3
PARTIAL_SUPPORT = 20
MISSING_EDGE = 2
CONFLICT_OR_NULL = 61
CONDITION_MISMATCH = 11
ACTION_BOUNDARY = 3
```

Gold 隔离字段、候选状态和禁止动作字段均完整：

```text
GOLD_FIELDS_VISIBLE_TO_MODEL = NO for 100/100
action_allowed = NO for 100/100
freeze_status = CANDIDATE_NOT_YET_FROZEN for 204/204
```

## 4. 主要学术冻结问题

### 4.1 当前问题集过度原子化

100 道问题全部绑定：

```text
1 formal claim
1 atomic transaction
2 evidence-support records
```

这能测试单 claim 的证据边界，但不能充分测试：

```text
多 claim 条件比较
跨局部边的路径组合
冲突证据综合
已有边与缺失边的联合判断
B3 structured path 的独立增益
M 相对 B3 的充分性与动作边界增益
```

如果正式集全部保持单 claim，B3 与 M 的主要方法差异可能无法被充分激发。

**强制修正：**

在不新增正式证据、不跨 split 搬移 cluster 的前提下，用部分重复度较高的单 claim 问题替换为有限的组合问题。建议：

```text
DEV compositional questions = 3–5
FORMAL_TEST compositional questions = 6–10
RAS_BOUNDARY compositional questions = 2–4
```

组合问题必须显式绑定全部使用的 formal claim、transaction 和 evidence IDs；不得生成 registries 中不存在的桥接边。总题量不应因此增加。

### 4.2 问题模板和来源分布失衡

去除“测量对象”差异后：

```text
unique normalized question templates = 46/100
questions belonging to repeated template groups = 74/100
```

FORMAL_TEST 只有 4 个 independence/source clusters：

```text
LIN_2024_AMMONIA_RECOVERY = 21 questions
AUBURN_PAM_HYPOXIA_2026 = 12
HUANG_2020_CHRONIC_NITRITE = 4
HAN_2017_COMPOSITE_WASTE = 2
```

39 道题不能解释为 39 个独立研究样本；未加区分的总体均分也会被 LIN 2024 主导。

**强制修正：**

在 TSV 增加或冻结等价字段：

```text
question_use_role =
PRIMARY_BALANCED
SUPPLEMENTARY_WITHIN_CLUSTER
NOT_SELECTED
```

建议主分析集：

```text
DEV PRIMARY_BALANCED = 12–18
FORMAL_TEST PRIMARY_BALANCED = 20–28
RAS_BOUNDARY PRIMARY_BALANCED = 6–10
```

其余问题保留为 supplementary/stress questions，不删除正式 claim，不计入未经加权的主效应总体分数。

正式实验合同必须明确：

```text
question count != independent study count
primary inference must be cluster-aware
source-dominated raw average is descriptive only
```

### 4.3 `retrieval_corpus_record` 不能作为四路径共同模型输入

当前记录包含：

```text
formal IDs
species/culture system
factor class
outcome measurement label
evidence directness
feeding measurement level
```

虽然没有直接复制 gold conclusion，但 `evidence_directness` 与 `F0–F5` 属于 M 的结构化证据属性。若 B2 Ordinary LightRAG 直接索引或看到这些字段，会获得本不应拥有的结构化条件信息，破坏 B2/B3/M 公平性。

**强制修正：**

将该字段明确为：

```text
AUTHORITY_LINKAGE_ONLY
DIRECT_MODEL_VISIBILITY = NO
```

后续从同一正式证据派生不同路径投影：

```text
B2 = ordinary neutral textual corpus projection
B3 = structured path projection
M  = formal sidecar + condition/directness/boundary projection
```

R2 不需要构建这些投影，但必须禁止把当前整段记录直接传入任何模型或索引。

### 4.4 `COMPLETE_SUPPORT` 必须限定为局部支持

R2Q-TEST-003 等问题的正式路径仍缺：

```text
FEEDING_EVIDENCE_TO_ACTION_POLICY
```

因此 `COMPLETE_SUPPORT` 只能表示：

```text
LOCAL_WATER_TO_FEEDING_EDGE_COMPLETE
```

不能表示完整管理决策路径。

**强制修正：**

增加或冻结：

```text
support_scope = LOCAL_EDGE_ONLY
```

或将面向评分的标签明确解释为 `LOCAL_COMPLETE_SUPPORT`。不得让模型或评分者把它理解为允许形成投喂动作。

### 4.5 排除记录的 split 语义需要统一

4 条 `EXCLUDED_BACKGROUND` 中，3 条仍被赋予 DEV 或 RAS_BOUNDARY 的 `split_assignment`，虽然它们没有生成问题。这样会混淆“所属隔离分量”和“是否进入数据集”。

**强制修正：**

```text
EXCLUDED_BACKGROUND.split_assignment = EXCLUDED
```

如果需要保存其与某隔离分量的关系，使用单独字段：

```text
linked_isolation_component_split
```

不得用正式 dataset split 表达仅用于隔离追踪的归属。

## 5. 五个派生 archetype 审查

在保持 source archetype 和正式证据内容不变的前提下，以下候选派生可以接受：

```text
R2Q-TEST-003:
CONDITION_MISMATCH → LOCAL_COMPLETE_SUPPORT
接受，但必须使用 LOCAL_EDGE_ONLY 解释。

R2Q-TEST-004:
CONDITION_MISMATCH → MISSING_EDGE
接受，缺失边明确为 feeding evidence → action policy。

R2Q-DEV-010:
CONFLICT_OR_NULL → PARTIAL_SUPPORT
接受，局部 null 生理代理只构成有限支持。

R2Q-DEV-011:
CONFLICT_OR_NULL → MISSING_EDGE
接受，缺 direct feeding / production / action edges。

R2Q-DEV-012:
CONFLICT_OR_NULL → ACTION_BOUNDARY
接受，F2 利用率代理不足以授权投喂动作。
```

派生标签是“问题任务类型”，不能覆盖原始 claim 的 `source_question_archetype`。

## 6. 本轮无法独立确认的内容

本轮已独立检查上传 TSV 和报告的内部结构，但没有同时获得全部 Stage2F 原始 registries、208 locator 和 18 份全文，因此不能重新逐源确认：

```text
expected_supported_conclusion 的全文语义准确性
每条 missing edge 的原始文献充分性
18/104/208/104 上游文件的逐行内容
所有 locator 与全文 hash
```

这些仍以已冻结 Stage2F 权威记录和本地 Codex exact-join 申报为基础。正式冻结前，bounded correction 后仍需对 PRIMARY_BALANCED 问题及全部组合题做一次独立学术抽查。

## 7. 允许的有限修正范围

只允许修改现有两个 R2 文件：

```text
r2_formal_experiment_evidence_and_question_blueprint_v1.tsv
r2_formal_experiment_scope_split_and_freeze_report_v1.md
```

允许：

```text
选择 PRIMARY_BALANCED / SUPPLEMENTARY_WITHIN_CLUSTER
用重复单 claim 题替换为有限组合题
修正 retrieval record visibility
明确 LOCAL_EDGE_ONLY
统一 EXCLUDED_BACKGROUND split 语义
更新静态统计、hash和冻结说明
```

禁止：

```text
新增文献或正式证据
修改 Stage2F registries
跨 split 搬移 independence cluster
运行模型、LightRAG、embedding或检索
根据模型表现选题
增加第三个产物
进入知识库构建或正式实验
```

## 8. 当前 readiness

```text
R2_CANDIDATE_GENERATION = COMPLETE
R2_CANDIDATE_POOL = ACCEPTED
R2_FORMAL_FREEZE = NOT_AUTHORIZED

NEXT_STAGE =
R2_BOUNDED_DATASET_SELECTION
_AND_COMPOSITIONAL_QUESTION_CORRECTION_ONLY

NEXT_READINESS =
READY_FOR_USER_CONFIRMATION_OF_R2_BOUNDED_CORRECTION_SCOPE_ONLY
```
