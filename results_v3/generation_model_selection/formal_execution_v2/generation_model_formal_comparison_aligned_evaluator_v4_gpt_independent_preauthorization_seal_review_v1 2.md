这份 **v4 preauthorization seal 通过独立审查**。它完成了“package 已批准、source 已冻结、但仍不允许执行 frozen108”的职责，没有越权。

## 独立审查结论

```text
GPT_ALIGNED_EVALUATOR_V4_PREAUTHORIZATION_SEAL_INDEPENDENT_REVIEW = PASS

SEAL_STATUS = ACCEPTED
PACKAGE_PREAUTHORIZATION = VALID

FROZEN108_RELEASE = NOT_YET_CREATED
FROZEN108_REEVALUATION = NOT_AUTHORIZED
```

### 1. Seal raw SHA 独立复算一致

我直接对上传文件重新计算：

```text
SEAL_SHA256 =
0ade32a0b640fd4c344911915554cde01f48b3b5053a3dca010d7d3212359948
```

与 Codex 申报完全一致。

Seal 的 closed schema 也正确：

```text
record_type =
ALIGNED_EVALUATOR_PREAUTHORIZATION_SEAL

seal_status =
PREAUTHORIZED

seal_scope =
PACKAGE_PREAUTHORIZATION_ONLY

package_approved = true
offline_reevaluation_authorized = false
```



### 2. Candidate / attestation / implementation report 绑定正确

Seal 精确绑定：

```text
candidate =
6f1de58dedd02ec1eb6892337e5fcfe80a8c63af88ec3a2acf888a6cf635a10f

implementation report =
9ffe690f5a21df09144a1c7049a6b1f055bfab62fa40551bab1dcf4a1537a393

approved attestation =
b168f54ae4cf9ed30dc5bec0938614e5f8a93daf6f3188b7068032077109bb10
```

其中 attestation 本身的 scope 仍然只是：

```text
SUCCESSOR_PACKAGE_IMPLEMENTATION_AND_GUARDED_CONFORMANCE_ONLY
```

并保持：

```text
offline_reevaluation_authorized = false
```



所以不存在 seal 把 attestation 的权限偷偷升级的问题。

### 3. 32/32 与 19/19 identity 没漂移

Seal 中 core / offline conformance identities 与已批准 attestation **完全一致**：

```text
CORE:
32 / 32
result =
490a96e7b0deecd4c07b62fe1072c01bb00a0a69e7f215e3d0a30fa197b2ded4

OFFLINE:
19 / 19
result =
4715c82bfe03651bc4ddd3fb317a573818d4b0a76f087e7e60fe09dd84db67ae
```



没有出现“seal 阶段再换一个合法 SHA”的问题。

------

## 4. Candidate → Seal 的正式 V2 source binding：PASS

我独立按 candidate 已冻结的 `core_v2_source_identity` 对 seal 逐字段比较，结果：

```text
CORE_V2_SOURCE_IDENTITY_EXACT_EQUALITY = PASS
```

包括：

```text
execution_package
generation_records
raw_index
completion_status

source_run_id
schedule_count / schedule_sha256
source_record_count
first / last record hash
raw_index_count
raw_index_mapping_sha256
```

全部与 candidate 冻结值一致。

这意味着前面专门修掉的 source substitution 漏洞没有重新出现。

### 5. Supplemental sources 也正确

Seal 独立绑定：

```text
run_manifest
R2 TSV
transaction ledger
evidence registry
locator map
```

并且它们仍然作为 `supplemental_source_materials` 存在，没有替换四个 core V2 source。

------

## 6. 三个 redundant witnesses 自洽

Seal 中：

```text
schedule_identity
source_chain_identity
raw_index_identity
```

都与 `core_v2_source_identity` 对应：

```text
schedule = 108
generation records = 108
raw index = 108
```

并且 first/last record hashes、raw file hashes、canonical mapping SHA 全部一致。

因此：

```text
CANDIDATE_SEAL_SOURCE_BINDING = PASS
```

可以正式接受。

------

# 当前状态

```text
V4_IMPLEMENTATION = APPROVED
V4_INDEPENDENT_ATTESTATION = APPROVED
V4_PREAUTHORIZATION_SEAL = APPROVED

SEAL_SHA256 =
0ade32a0b640fd4c344911915554cde01f48b3b5053a3dca010d7d3212359948

PACKAGE_APPROVED = YES

OFFLINE_REEVALUATION_AUTHORIZED = NO

FROZEN108_RELEASE = NOT_CREATED
RELEASE_CLAIM = NOT_CREATED
FROZEN108_EVALUATED = NO

MANUAL_SCORING = NOT_AUTHORIZED
MODEL_RANKING = NOT_AUTHORIZED
MODEL_SELECTION = NOT_AUTHORIZED
```

## 下一阶段

现在才可以进入：

```text
CURRENT_STAGE =
ALIGNED_EVALUATOR_V4_FROZEN108_RELEASE_DECISION_AND_RELEASE_CREATION_ONLY
```

下一步仍然**不能执行 108 条**。

应先把本次 seal 独立审查正式落盘，建议：

```text
/Users/cuihuafang/projects/LightRAG/results_v3/generation_model_selection/formal_execution_v2/
generation_model_formal_comparison_aligned_evaluator_v4_gpt_independent_preauthorization_seal_review_v1.md
```

然后创建唯一一份：

```text
aligned_evaluator_v4_frozen108_release.json
```

并把：

```text
release_decision_sha256
```

精确绑定到上面这份 GPT seal review 文件的最终 raw SHA。这样可以避免 release 里的 `release_decision_sha256` 沦为“随便填个64位十六进制也很正式”的装饰品。

**Release 创建完成后仍必须再次独立审查；只有 release review 通过，才允许 exactly one frozen108 offline pass。**