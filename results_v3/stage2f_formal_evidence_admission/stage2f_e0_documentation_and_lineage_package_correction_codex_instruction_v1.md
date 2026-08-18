# Stage2F-E0 Documentation and Lineage Package Correction

项目根目录：

```text
/Users/cuihuafang/projects/LightRAG
```

## 1. 当前阶段

```text
STAGE2F_E0_DOCUMENTATION_AND_LINEAGE_PACKAGE_CORRECTION_ONLY
```

必须保持的权威状态：

```text
Stage2F-D v2 = AUTHORITATIVE

ACTIVE_SOURCE_CANDIDATES = 18
ACTIVE_SUCCESSOR_CANDIDATES = 104
LOCATOR_ASSOCIATIONS = 208
READY_FOR_ADMISSION = 104
ADMITTED = 0

STAGE2F_E0_CLOSED = NO
FORMAL_IDS_ASSIGNED = NO
FORMAL_ADMISSION_PERFORMED = NO
```

只读 lineage audit 已确认：

```text
v1 EVIDENCE_SUPPORT reproduced = 208/208
v2 EVIDENCE_SUPPORT reproduced = 208/208
unresolved rows = 0
```

历史根因：

```text
v1 historical materialization:
locator_type = support_role

v2 materialization:
locator_type is deterministically classified from
Stage2F-D table_or_figure
```

## 2. 任务目标

仅完成 Stage2F-E0 文档与 lineage package 收口：

1. 修正 v2 change ledger 对208个 evidence 指纹变化原因的不完整说明；
2. 正式登记 v1 历史 locator-type materialization defect；
3. 保留 v1 profile semantic underspecification 限定；
4. 将 lineage audit 和 GPT 独立审查结果纳入权威 artifact index；
5. 更新 blocker history 与 resolution；
6. 生成新的 closure summary 和非循环 manifest；
7. 完成后停止，等待 GPT 最终 closure review。

不得修改任何 identity input、canonical payload、fingerprint 或 token。

## 3. 允许只读文件

允许读取：

```text
results_v3/stage2f_formal_evidence_admission/
results_v3/stage2f_atomic_decomposition_materialization_and_reaudit/
```

重点读取：

```text
stage2f_e0_formal_id_materialization_profile_v2.md
stage2f_e0_formal_id_materialization_profile_v2.json
stage2f_e0_id_profile_conformance_test_vectors_v2.tsv
stage2f_e0_canonical_identity_payload_registry_v2.tsv
stage2f_e0_prospective_identity_input_registry_v2.tsv
stage2f_e0_prospective_token_collision_preflight_v2.tsv
stage2f_e0_bounded_correction_change_ledger_v2.tsv
stage2f_e0_input_closure_blocker_register_v2.tsv
stage2f_e0_formal_admission_input_closure_summary_v2.md
stage2f_e0_formal_admission_input_closure_manifest_v2.tsv
```

Lineage audit 文件：

```text
stage2f_e0_evidence_identity_v1_v2_transition_audit_v1.tsv
stage2f_e0_evidence_identity_lineage_root_cause_groups_v1.tsv
stage2f_e0_evidence_identity_lineage_source_trace_v1.tsv
stage2f_e0_evidence_identity_lineage_audit_summary_v1.md
```

GPT 审查文件：

```text
stage2f_gpt_independent_stage2f_e0_v2_review_v1.md
stage2f_gpt_independent_evidence_identity_lineage_audit_review_v1.md
```

必要时只读 Stage2F-D v2 权威 manifest、locator map 和 successor ledger，仅用于核对18/104/208/330及完整 upstream keys，不得重新审计或修改 Stage2F-D。

## 4. 权威根因表述

必须同时写入：

```text
LINEAGE_ROOT_CAUSE_CATEGORY =
B_V1_IMPLEMENTATION_NONCONFORMANT
```

以及限定后的权威描述：

```text
AUTHORITATIVE_ROOT_CAUSE_DESCRIPTION =
HISTORIC_V1_LOCATOR_TYPE_MATERIALIZATION_DEFECT
_WITH_V1_PROFILE_SEMANTIC_UNDERSPECIFICATION
```

必须明确：

```text
v1 serialized locator_type as support_role
for all 208 EVIDENCE_SUPPORT identities.

v1 profile froze the locator_type field position,
but did not freeze its semantic derivation rule.

v2 classifies locator_type deterministically from
the frozen Stage2F-D table_or_figure value.
```

不得声称 v1 违反了一条当时已经明确冻结的 locator-type derivation rule。

## 5. 必须修正的变化说明

新的 change ledger 和 summary 必须将208个 evidence 指纹变化解释为：

```text
1. profile_version changed from v1 to v2;
2. source fingerprint changed transitively;
3. claim fingerprint changed transitively;
4. locator_type changed from historic role-as-type materialization
   to Stage2F-D table_or_figure-based locator classification.
```

必须明确以下内容未变化：

```text
support_role
locator_fingerprint_sha256
source_artifact_sha256
canonical field order
UTF-8 byte-length serialization
LF behavior
claim semantics
locator associations
18/104/208/330 population
```

不得重新计算或替换现有 v2 指纹来“证明”说明成立。

## 6. 允许创建的文件

仅在：

```text
results_v3/stage2f_formal_evidence_admission/
```

创建以下新文件，不得覆盖已有文件：

```text
1. stage2f_e0_documentation_and_lineage_package_correction_note_v1.md

2. stage2f_e0_bounded_correction_change_ledger_v3.tsv

3. stage2f_e0_input_closure_blocker_register_v3.tsv

4. stage2f_e0_authoritative_lineage_artifact_index_v1.tsv

5. stage2f_e0_formal_admission_input_closure_summary_v3.md

6. stage2f_e0_formal_admission_input_closure_manifest_v3.tsv
```

## 7. 文件内容要求

### 7.1 Correction note

说明：

- correction 原因；
- lineage audit 结论；
- v1 profile underspecification；
- v2 identity package 未改变；
- 允许及禁止范围；
- 当前仍未关闭 E0。

### 7.2 Change ledger v3

必须逐项记录：

```text
changed artifact/statement
v2 previous wording
v3 corrected wording
supporting lineage artifact
GPT review support
technical identity changed = NO
semantic claim changed = NO
```

### 7.3 Blocker register v3

至少保留两项历史 blocker：

```text
E0-GPT-01:
evidence fingerprint lineage explanation incomplete

resolution:
208/208 v1 and 208/208 v2 evidence identities reproduced;
locator_type difference identified.

status:
RESOLVED_PENDING_FINAL_GPT_CLOSURE_REVIEW
E0-GPT-02:
root-cause wording could overstate violation
of a frozen v1 locator derivation rule

resolution:
qualified as historic materialization defect
with v1 profile semantic underspecification.

status:
RESOLVED_PENDING_FINAL_GPT_CLOSURE_REVIEW
```

可以报告：

```text
ACTIVE_BLOCKERS = 0
```

但不得删除历史 blocker、证据和 resolution。

### 7.4 Artifact index

至少记录：

```text
artifact_path
artifact_role
version/status
byte_size
raw_sha256
authoritative_or_supporting
included_in_closure
```

必须纳入：

- v2 profile MD/JSON；
- v2 conformance vectors；
- v2 canonical payload registry；
- v2 prospective identity registry；
- v2 collision preflight；
- source metadata/provenance/basis ledgers；
- 208行 transition audit；
- root-cause groups；
- source trace；
- lineage summary；
- 两份 GPT 独立审查报告；
- 本任务新建的非 manifest 文件。

## 8. Manifest closure

必须采用非循环方案：

1. 先冻结全部非 manifest 新文件；
2. summary 不写最终 manifest SHA-256；
3. 对所有纳入文件计算实际 byte size 与 raw SHA-256；
4. 最后生成 manifest；
5. manifest 自身 SHA-256 仅在终端摘要报告；
6. 不回写 summary 或 manifest；
7. 区分：
   - frozen technical artifacts；
   - lineage audit artifacts；
   - GPT review artifacts；
   - new documentation-correction artifacts；
   - manifest self。

## 9. 严格禁止

```text
不得修改任何现有v1/v2文件
不得修改profile v2
不得创建profile v3
不得修改conformance vectors v2
不得修改330行canonical payload
不得修改330个fingerprint/token
不得创建identity registry v3
不得重新分类locator_type
不得改变18/104/208/330
不得修改104条claim
不得修改208条locator association
不得修改Stage2F-D v2
不得分配正式SRC/CLM/EVR ID
不得执行formal admission
不得进入KB、path、模型、API、实验、dry-run或人工评分
不得使用web、Crossref、Scholar、CNKI
不得下载或OCR
```

## 10. Fail-closed 条件

出现任一情况立即停止并登记 blocker：

```text
任何v2 canonical payload或fingerprint发生变化
18/104/208/330数量变化
lineage audit 208行无法完整纳入
完整upstream key缺失或重复
GPT review文件hash无法确认
需要修改Stage2F-D才能继续
manifest记录与实际文件hash不一致
发现正式ID或formal admission
```

## 11. 终端摘要

必须报告：

```text
FILES_CREATED
FILES_MODIFIED
ACTIVE_BLOCKERS
RESOLVED_BLOCKERS
LINEAGE_TRANSITION_ROWS_INCLUDED
EXACT_UPSTREAM_KEYS_INCLUDED
SOURCE/CLAIM/EVIDENCE/TOTAL
V2_CANONICAL_PAYLOAD_CHANGES
V2_FINGERPRINT_CHANGES
UNEXPECTED_SEMANTIC_CHANGES
FORMAL_IDS_ASSIGNED
FORMAL_ADMISSION_PERFORMED
MANIFEST_RAW_SHA256
STAGE2F_E0_DOCUMENTATION_CORRECTION_STATUS
STAGE2F_E0_CLOSED
NEXT_READINESS
```

成功时只能声明：

```text
STAGE2F_E0_DOCUMENTATION_CORRECTION_STATUS =
COMPLETED_PENDING_GPT_FINAL_CLOSURE_REVIEW

STAGE2F_E0_CLOSED = NO

NEXT_READINESS =
READY_FOR_GPT_INDEPENDENT_STAGE2F_E0_FINAL_CLOSURE_REVIEW_ONLY
```

不得自行宣布 Stage2F-E0 PASS 或进入 Stage2F-E formal admission。完成后立即停止。