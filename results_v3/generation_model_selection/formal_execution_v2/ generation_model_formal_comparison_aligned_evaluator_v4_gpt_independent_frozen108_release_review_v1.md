这份 **v4 frozen108 release 通过最终独立审查**。到这里，authorization chain 才真正闭合。之前那些 candidate、attestation、seal 看起来都很像许可证，但实际上都只是许可证申请表的不同变体。现在这份 release 才是 exactly-one offline pass 的正式执行授权。

## 独立审查结论

```text
GPT_ALIGNED_EVALUATOR_V4_FROZEN108_RELEASE_INDEPENDENT_REVIEW = PASS

RELEASE_STATUS = ACCEPTED
EXACTLY_ONE_FROZEN108_OFFLINE_PASS = AUTHORIZED

API_CALLS_AUTHORIZED = NO
NETWORK_AUTHORIZED = NO
RETRY_AUTHORIZED = NO
MANUAL_SCORING_AUTHORIZED = NO
MODEL_RANKING_AUTHORIZED = NO
MODEL_SELECTION_AUTHORIZED = NO
```

### 1. 两个新文件 SHA 独立复算一致

我直接重新计算上传文件：

```text
SEAL_REVIEW_SHA256 =
460b3ff8d9e71b330f04a4bc051d3c7c7ad63099e67bc2e9398828b24786f8f0

RELEASE_SHA256 =
22a45a4b80e346270a182e5924c90a254ea1bda9c854969ffe0dbae58f7bdc2e
```

与 Codex 申报完全一致。

而 release 中：

```text
release_decision_sha256 =
460b3ff8d9e71b330f04a4bc051d3c7c7ad63099e67bc2e9398828b24786f8f0
```

恰好绑定刚刚归档的 seal independent review raw bytes。

------

## 2. Release authority schema：PASS

当前 artifact 明确：

```text
record_type =
ALIGNED_EVALUATOR_FROZEN108_RELEASE

release_status =
AUTHORIZED

release_scope =
EXACTLY_ONE_FROZEN108_OFFLINE_PASS_ONLY

release_reviewer_role =
GPT_FROZEN108_RELEASE_REVIEWER
```

并且不存在多余的自由执行字段。

最重要的是执行约束已经全部固定：

```text
record_count = 108
offline_pass_count = 1

retry = 0
resume = false
selective_reevaluation = false

network_allowed = false
api_allowed = false

manual_scoring_allowed = false
model_ranking_allowed = false
model_selection_allowed = false
```



这意味着下一步不是“再跑一次模型”，而只是**离线读取已经冻结的 108 条历史生成结果进行一次 evaluator pass**。

------

## 3. Candidate → Seal → Release source binding：PASS

我把 release 与已批准 seal 对照。

正式 `core_v2_source_identity` 完全一致：

```text
execution_package
1871ee3c...09bd8

generation_records
52097220...e0f57

raw_index
e68c8745...ed16

completion_status
2f538aac...e32

source_run_id
ce3d43e6-38ba-40b2-a1fa-1ec2595017dc

schedule_count = 108
schedule_sha256 =
2e7caad9...ae640

source_record_count = 108

first =
fdd03ba6...c7ee

last =
70c0adb2...84ca

raw_index_count = 108
raw_index_mapping_sha256 =
55135f2b...b9fa
```

Seal 中冻结的值与 release 逐字段相同。

而 v4 runner 正式要求：

```text
release.core_v2_source_identity
==
seal.core_v2_source_identity
==
candidate.core_v2_source_identity
```

否则直接 `RELEASE_SOURCE_BINDING_INVALID`。

所以之前专门修的 P0-1 没有在最后一公里复活。

------

## 4. Supplemental source binding：PASS

以下五个同样和 seal exact equality：

```text
run_manifest
672bc1d4...14ab

r2_tsv
18bca17c...c3a5

ledger_tsv
62f32334...24d3

registry_tsv
2bfbc1ce...42cf

locator_tsv
d10ea829...b3e
```



因此 diagnostic reference 的 provenance chain 没有被换源。

------

## 5. Output contract 合法

唯一目标目录被冻结为：

```text
/Users/cuihuafang/projects/LightRAG/
results_v3/generation_model_selection/
formal_frozen108_aligned_evaluation_v4_20260811
```

仅允许生成：

```text
aligned_evaluation_derived_records_v1.jsonl
aligned_evaluation_derived_summary_v1.json
```

release claim：

```text
.aligned_evaluator_v4_frozen108_release_v1.claim.json
```

并要求：

```text
output_directory_must_not_exist = true
atomic_same_filesystem_required = true
```



这个目标与 `aligned_evaluator_v4/`、`formal_execution_v2/` 和 source artifacts 是隔离的，符合 runner 的 output-scope guard。

### 一个必须区分的事实

我**无法从上传的 release 文件独立观察你本机此刻的 filesystem 状态**，所以：

```text
OUTPUT_TARGET_PREEXISTED = NO
RELEASE_CLAIM_PREEXISTED = NO
```

这是 Codex 在 release 创建阶段的本机检查结果，不是我从附件重新证明的。

但这不是 blocker，因为正式 runner 在执行前会重新检查：

```text
claim exists -> RELEASE_ALREADY_CONSUMED
target exists -> OUTPUT_CONTRACT_INVALID
```

也就是说，执行时 filesystem 状态发生任何变化都会 fail closed，而不是“既然昨天看过没文件今天就不管了”。

------

# 6. 整个 authority chain 现在正式闭合

现在链条是：

```text
V4 candidate
    ✅ immutable
       ↓
V4 implementation
    ✅ 32/32 + 19/19
       ↓
GPT implementation review
    ✅
       ↓
Independent attestation
    ✅
       ↓
GPT attestation review
    ✅
       ↓
Preauthorization seal
    ✅
       ↓
GPT seal review
    ✅
       ↓
Frozen108 release
    ✅
       ↓
GPT release independent review
    ✅  ← 当前
       ↓
EXACTLY ONE OFFLINE PASS
```

这次终于不是继续设计 evaluator。

------

# 当前正式状态

```text
ALIGNED_EVALUATOR_V4 =
FROZEN_AND_APPROVED

CANDIDATE =
APPROVED

ATTESTATION =
APPROVED

PREAUTHORIZATION_SEAL =
APPROVED

FROZEN108_RELEASE =
APPROVED

RELEASE_SHA256 =
22a45a4b80e346270a182e5924c90a254ea1bda9c854969ffe0dbae58f7bdc2e

EXACTLY_ONE_FROZEN108_OFFLINE_PASS =
AUTHORIZED

API =
PROHIBITED

NETWORK =
PROHIBITED

RETRY =
PROHIBITED

RESUME =
PROHIBITED

SELECTIVE_REEVALUATION =
PROHIBITED

MANUAL_SCORING =
NOT_AUTHORIZED

MODEL_RANKING =
NOT_AUTHORIZED

MODEL_SELECTION =
NOT_AUTHORIZED
```

## 下一阶段

现在第一次可以进入：

```text
CURRENT_STAGE =
ALIGNED_EVALUATOR_V4_EXACTLY_ONE_FROZEN108_OFFLINE_EXECUTION_ONLY
```

下一步只有一件事：

```text
run_frozen108_offline_guarded()
```

对冻结 V2 的 **108 条现有输出执行 exactly one offline pass**。

不调用 API，不生成新答案，不 retry，不 rerun，不人工评分。

执行成功后只能得到：

```text
108 derived evaluation records
+
1 derived summary
```

然后必须停在：

```text
READY_FOR_GPT_FROZEN108_DERIVED_RESULT_INDEPENDENT_REVIEW_ONLY
```

**不能看到 summary 后顺手开始比较三个模型。**

另外，这份 release review 已经属于执行授权链的权威记录，正式执行前应归档到：

```text
/Users/cuihuafang/projects/LightRAG/results_v3/generation_model_selection/formal_execution_v2/
generation_model_formal_comparison_aligned_evaluator_v4_gpt_independent_frozen108_release_review_v1.md
```

下一条指令就可以是那一次、也是唯一一次 frozen108 offline execution。