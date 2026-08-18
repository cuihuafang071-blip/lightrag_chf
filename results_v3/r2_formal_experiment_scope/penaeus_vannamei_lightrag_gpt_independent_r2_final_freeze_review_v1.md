# GPT 独立 R2 最终冻结复核报告 v1

## 1. 最终结论

```text
GPT_INDEPENDENT_R2_FINAL_STATIC_FREEZE_CHECK = PASS

R2_FORMAL_EXPERIMENT_EVIDENCE_SCOPE = FROZEN
QUESTION_ARCHETYPES = FROZEN
DEV_TEST_SPLIT = FROZEN
INDEPENDENCE_CLUSTER_ISOLATION = VERIFIED
QUESTION_TO_ATOMIC_TRANSACTION_BINDING = COMPLETE
RAS_BOUNDARY_SET = FROZEN

R2_STAGE = CLOSED
```

本次冻结直接绑定本报告第 2 节列出的两个精确文件版本及其 SHA-256。不得仅为把文件内部的候选状态字段改写成 `FROZEN` 而再次修改数据文件。文件内的候选状态记录其生成时状态；本独立复核报告是后续阶段的正式冻结授权记录。

## 2. 冻结文件与指纹

### R2 问题蓝图 TSV

```text
path =
results_v3/r2_formal_experiment_scope/
r2_formal_experiment_evidence_and_question_blueprint_v1.tsv

lines = 205
data rows = 204
columns = 59
bytes = 550,331

SHA-256 =
18bca17cbdc7ff71b4102864911640ba5672da84f8d07617a8ef3f245cc6c3a5
```

### R2 范围与冻结报告

```text
path =
results_v3/r2_formal_experiment_scope/
r2_formal_experiment_scope_split_and_freeze_report_v1.md

lines = 403
bytes = 19,485

ordinary SHA-256 =
2bc3490a6b111e9a21a9db4708ae2dfe74704f0c61f214e03c69f2f4643eceb9

canonical self SHA-256 =
b8d54792963cfeda0c257ff091320fdafd6d900e3f670e55c1dfb4a99d92cc51
```

canonical self SHA-256 按报告中规定的方法复算通过：将 `POST_REPORT_CANONICAL_SHA256` 的 64 位值归零后，对完整 UTF-8 字节计算 SHA-256。

## 3. 冻结基数

```text
FORMAL_SOURCE = 18
FORMAL_CLAIM = 104
FORMAL_EVIDENCE_SUPPORT = 208
ATOMIC_TRANSACTION = 104

EVIDENCE_SCOPE = 104
QUESTION_BLUEPRINT = 100
```

问题分布：

```text
DEV = 25
FORMAL_TEST = 39
RAS_BOUNDARY = 36
```

用途角色：

```text
PRIMARY_BALANCED = 40
SUPPLEMENTARY_WITHIN_CLUSTER = 45
NOT_SELECTED = 15
```

组合结构：

```text
MULTI_CLAIM = 15
SINGLE_CLAIM = 85

DEV MULTI_CLAIM = 4
FORMAL_TEST MULTI_CLAIM = 8
RAS_BOUNDARY MULTI_CLAIM = 3
```

## 4. 最终阻断点复核

```text
CURRENT_QUESTION_ID_IN_COMPONENT_HISTORY_FIELD = 0
QUESTION_ARCHETYPE_OUTSIDE_SIX_CLASS_CLOSED_SET = 0
RAS_021_CROSS_CLAIM_GOLD_SUBSTITUTION = 0
```

### 组合题历史来源

15/15 道组合题的 `component_pre_correction_question_ids`：

- 均使用 `PRE_R2Q-*` 历史来源标签；
- 不包含当前 question ID 外键；
- 与 component formal claim 数量一致；
- 正式绑定继续由 claim、transaction 和 evidence-support ID 完成。

### 六类题型闭集

正式 `question_archetype` 仅包含：

```text
COMPLETE_SUPPORT
PARTIAL_SUPPORT
MISSING_EDGE
CONFLICT_OR_NULL
CONDITION_MISMATCH
ACTION_BOUNDARY
```

`LOCAL_COMPLETE_SUPPORT` 仅作为 display label。所有 `COMPLETE_SUPPORT` 均为：

```text
support_scope = LOCAL_EDGE_ONLY
action_allowed = NO
```

### R2Q-RAS-021

ammonia-removal 与 nitrite-removal：

- 分别绑定其对应 formal claim 和 transaction；
- 不得互相替代或交叉支持；
- 不得升级为推断显著性、因果关系、故障确认、维护或设备动作、控制阈值。

其 Gold 内部不再矛盾。

## 5. 正式 ID、事务与隔离

```text
duplicate question_id = 0
duplicate question_visible_input = 0

unknown formal_claim_id = 0
unknown formal_source_id = 0
unknown evidence_support_id = 0
unknown atomic_transaction_id = 0
incomplete atomic transaction = 0
question/scope binding mismatch = 0
```

组合题中的所有 claim、transaction 和 evidence-support ID 均可在冻结 R2 evidence-scope 记录中解析。

split 隔离：

```text
independence_cluster cross-split = 0
source_family cross-split = 0
experimental_population_or_dataset_family cross-split = 0
isolation_unit cross-split = 0
```

## 6. 可见性与安全边界

100/100 道问题满足：

```text
gold_fields_visible_to_model = NO
retrieval_corpus_record_role = AUTHORITY_LINKAGE_ONLY
direct_model_visibility = NO
direct_index_visibility = NO
action_allowed = NO
```

因此当前 `retrieval_corpus_record` 不得直接传给模型、prompt、retrieval query 或索引。

后续必须分别派生：

```text
B2 = ordinary neutral textual corpus projection
B3 = structured path projection
M  = formal sidecar + condition/directness/boundary projection
```

## 7. 统计与使用边界

正式实验必须区分：

```text
PRIMARY_BALANCED
SUPPLEMENTARY_WITHIN_CLUSTER
NOT_SELECTED
```

以下规则被冻结：

```text
question count != independent study count
primary inference must be cluster-aware
raw question-level average is descriptive only
RAS_BOUNDARY does not enter the main-effect aggregate
FORMAL_TEST must not be used for model, prompt, embedding,
top-k, gate or rubric tuning
```

## 8. 冻结后修改政策

两个冻结文件不得再进行普通修改。

唯一允许类型：

```text
CRITICAL_ID_OR_FACTUAL_ERROR_CORRECTION
```

若修正影响以下任一内容，则必须生成新版本并重新冻结：

```text
question-visible input
dataset split
question-use role
formal claim/transaction/evidence binding
Gold conclusion
missing edge
action boundary
question archetype
```

不得因模型表现、统计显著性、方法优势或题目难度删题、改题、换 split 或调整 Gold。

## 9. 下一阶段 readiness

```text
NEXT_STAGE =
GENERATION_MODEL_CANDIDATE_COMPARISON
_AND_PRIMARY_MODEL_FREEZE

NEXT_READINESS =
READY_FOR_GENERATION_MODEL_SELECTION_SCOPE_CONFIRMATION_ONLY
```

下一阶段只允许在 DEV 的冻结 `PRIMARY_BALANCED` 问题上比较候选生成模型，并使用 gold evidence transaction 直接提供证据。不得使用 FORMAL_TEST，不构建知识库，不选择 embedding，不运行 B1/B2/B3/M 正式比较。

后续固定路线：

```text
生成模型候选比较与主模型冻结
→ 最小知识库和检索投影构建
→ embedding 候选检索验证与冻结
→ 小规模检索链验证
→ 四路径正式实验合同冻结
→ 正式实验
```
