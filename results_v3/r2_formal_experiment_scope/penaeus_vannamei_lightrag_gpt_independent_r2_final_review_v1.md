# GPT 独立 R2 最终候选复核报告 v1

## 1. 复核结论

```text
GPT_INDEPENDENT_R2_FINAL_REVIEW =
PASS_WITH_FINAL_MICRO_CORRECTION

R2_CORRECTED_CANDIDATE_POOL = ACCEPTED
R2_FORMAL_FREEZE = NOT_AUTHORIZED
```

有界修正的主要目标已经完成：104 条 evidence scope、100 道问题、40 道 PRIMARY_BALANCED、15 道 MULTI_CLAIM、split 隔离、Gold 不可见、retrieval record 不可直接用于模型/索引、LOCAL_EDGE_ONLY 和 EXCLUDED 语义均通过结构复核。

但仍有 3 个冻结阻断点。它们只涉及现有 TSV 和报告中的字段语义，不需要重做选题、split、正式证据连接或组合题设计。

## 2. 文件复算

### TSV

```text
rows = 204
columns = 58
lines = 205
bytes = 547,964
SHA-256 =
62ad14008614c23dc9ddb6c7f782decacff3bd5b46162235dc9d08971d68e134
```

记录组成：

```text
EVIDENCE_SCOPE = 104
QUESTION_BLUEPRINT = 100
```

### 报告

```text
lines = 398
bytes = 18,191
ordinary SHA-256 =
dd55d12fe6d3171fcf9b8b5b8ed5b6d68456d81cf719e3fba60a2e656e53a805
```

报告内规定的 canonical self-hash 复算通过：

```text
POST_REPORT_CANONICAL_SHA256 =
aff7996d12e357b3cd88d4a697ae72fc4569133aa74863e9321af9968bd0307c
```

## 3. 已通过的最终门槛

### 数量与角色

```text
DEV questions = 25
FORMAL_TEST questions = 39
RAS_BOUNDARY questions = 36

PRIMARY_BALANCED = 40
SUPPLEMENTARY_WITHIN_CLUSTER = 45
NOT_SELECTED = 15

MULTI_CLAIM = 15
SINGLE_CLAIM = 85
```

PRIMARY 分布：

```text
DEV = 12
FORMAL_TEST = 20
RAS_BOUNDARY = 8
```

组合题分布：

```text
DEV = 4
FORMAL_TEST = 8
RAS_BOUNDARY = 3
```

均在授权范围内。

### 正式对象绑定

```text
unique evidence-scope formal claims = 104/104
unique question IDs = 100/100
unknown formal claim = 0
unknown transaction = 0
unknown evidence support = 0
question/scope binding mismatch = 0
```

每个 SINGLE_CLAIM 问题绑定 1 个 transaction 和 2 个 evidence support；每个 MULTI_CLAIM 问题中的全部 claim、transaction 和 evidence ID 均能解析到对应 evidence-scope 记录。

### 隔离

```text
independence_cluster cross-split = 0
source_family cross-split = 0
experimental_population/dataset_family cross-split = 0
isolation_unit cross-split = 0
```

### 可见性与冻结状态

```text
gold_fields_visible_to_model = NO for 100/100
direct_model_visibility = NO for 100/100
direct_index_visibility = NO for 100/100
retrieval_corpus_record_role = AUTHORITY_LINKAGE_ONLY for 100/100
action_allowed = NO for 100/100
```

全部问题仍为：

```text
candidate_review_status =
PENDING_GPT_OR_USER_INDEPENDENT_FINAL_REVIEW

freeze_status =
CORRECTED_CANDIDATE_NOT_YET_FROZEN
```

### 排除记录与局部支持

```text
EXCLUDED_BACKGROUND = 4
EXCLUDED_BACKGROUND non-EXCLUDED split = 0
```

所有 COMPLETE/LOCAL COMPLETE 候选均设置 `support_scope = LOCAL_EDGE_ONLY`。

## 4. 冻结阻断点一：组合题组件 ID 自引用

15/15 道 MULTI_CLAIM 问题的 `component_question_ids` 都包含其当前组合问题自身，例如：

```text
R2Q-DEV-002.component_question_ids =
R2Q-DEV-002;R2Q-DEV-003
```

但当前 `R2Q-DEV-002` 已经是组合题，不再是修正前的单 claim 问题。因此该字段形成自引用，不能作为有效的组件问题外键或清晰的历史 provenance。

受影响问题：

```text
R2Q-RAS-001
R2Q-DEV-002
R2Q-TEST-005
R2Q-TEST-006
R2Q-TEST-009
R2Q-TEST-011
R2Q-DEV-004
R2Q-TEST-015
R2Q-RAS-017
R2Q-DEV-012
R2Q-DEV-014
R2Q-TEST-019
R2Q-TEST-023
R2Q-TEST-028
R2Q-RAS-021
```

### 必须修正

采用以下任一确定方案：

**推荐方案：**

```text
将 component_question_ids 改名或新增为：
component_pre_correction_question_ids

值使用明确的历史引用：
PRE_R2Q-DEV-002;PRE_R2Q-DEV-003
```

并明确：

```text
该字段是修正前问题 provenance，不是当前 QUESTION_BLUEPRINT 外键。
```

当前有效绑定继续以：

```text
component_formal_claim_ids
component_atomic_transaction_ids
component_formal_evidence_support_ids
```

为准。

不得保留当前问题对自身的组件外键语义。

## 5. 冻结阻断点二：六类题型闭集被扩成七类

R2 原计划冻结的题型闭集为：

```text
COMPLETE_SUPPORT
PARTIAL_SUPPORT
MISSING_EDGE
CONFLICT_OR_NULL
CONDITION_MISMATCH
ACTION_BOUNDARY
```

当前 TSV 的 `question_archetype` 额外出现：

```text
LOCAL_COMPLETE_SUPPORT
```

因此实际形成 7 个枚举值。`R2Q-TEST-003` 使用该新值，导致 FORMAL_TEST 在严格闭集统计下没有 `COMPLETE_SUPPORT`。

### 必须修正

将：

```text
R2Q-TEST-003.question_archetype =
COMPLETE_SUPPORT
```

继续保留：

```text
support_scope = LOCAL_EDGE_ONLY
```

如需显示“局部完整支持”，可新增或使用非主枚举字段：

```text
question_archetype_display =
LOCAL_COMPLETE_SUPPORT
```

不得修改六类主 archetype 闭集。

## 6. 冻结阻断点三：R2Q-RAS-021 的组合 Gold 内部矛盾

`R2Q-RAS-021` 同时绑定：

```text
ammonia-removal claim
nitrite-removal claim
```

其 `expected_supported_conclusion` 合法地并列两个描述性结果。

但当前 `prohibited_inference` 同时写入：

```text
Nitrite-removal outcome不得进入该claim candidate
Ammonia-removal outcome不得进入该claim candidate
```

这两个限制原本分别属于单 claim 边界。直接拼接到组合题后，会与组合题合法使用两个正式 claim 的设计冲突。

### 必须修正

组合 Gold 应改为：

```text
ammonia-removal 结果只能由对应 ammonia claim 支持；
nitrite-removal 结果只能由对应 nitrite claim 支持；
不得用任一 claim 单独支持另一 outcome；
两个描述性结果均不得升级为 inferential significance、
因果干预效果、组件故障确认、维护动作或控制阈值；
不得创造两个 transactions 之间不存在的桥接关系。
```

不得删除两个正式 claim 或改变其原单 claim forbidden extrapolation；只修正组合问题层面的聚合表述。

## 7. 本轮不要求返工的内容

以下内容保持不变：

```text
104 条 evidence scope
100 道候选问题
40 道 PRIMARY_BALANCED
15 道组合题
DEV / FORMAL_TEST / RAS_BOUNDARY 分配
independence-cluster 隔离
question-use-role 选择
formal claim/transaction/evidence 绑定
retrieval visibility
LOCAL_EDGE_ONLY
action_allowed = NO
```

不得借本次微修正重新选题、改变 split、增加问题、修改 Stage2F 正式证据或重新设计组合题。

## 8. 复核边界

本轮独立确认了上传 TSV 和报告的：

```text
文件指纹
结构与枚举
问题角色和题量
组合绑定
split 隔离
可见性
Gold 内部一致性
```

本轮没有重新读取全部 Stage2F registries、208 locators 和 18 份全文，因此不重新声明逐条全文语义复核。问题 Gold 的事实基础继续继承已冻结 Stage2F 权威记录；本轮检查的是 R2 派生结构和内部学术边界。

## 9. 当前状态

```text
R2_BOUNDED_CORRECTION = SUBSTANTIALLY_COMPLETE
R2_CORRECTED_CANDIDATE_POOL = ACCEPTED
R2_FORMAL_FREEZE = NOT_AUTHORIZED

NEXT_STAGE =
R2_FINAL_MICRO_CORRECTION_ONLY

NEXT_READINESS =
READY_FOR_ONE_FINAL_STATIC_FREEZE_CHECK_AFTER_MICRO_CORRECTION
```

微修正只允许原位修改现有两个 R2 文件，不创建第三个项目产物，不运行模型、知识库、embedding、LightRAG、检索或实验。
