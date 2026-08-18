# Stage2F-E0 Evidence Identity Lineage Readonly Audit

项目根目录：

```text
/Users/cuihuafang/projects/LightRAG
```

## 1. 当前阶段

```text
STAGE2F_E0_BOUNDED_EVIDENCE_IDENTITY_LINEAGE_AUDIT_ONLY
```

当前权威状态必须保持：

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

Stage2F-E0 v2 已通过 profile 完整性、12 个 normalization tests、330 个 canonical payload 重放、collision preflight 和非循环 manifest closure 检查。

当前唯一未闭合问题：

```text
v1 SOURCE reproduced = 18/18
v1 CLAIM reproduced = 104/104
v1 EVIDENCE_SUPPORT reproduced = 0/208
```

v2 现有说明称 208 个 evidence 指纹变化仅来自 profile version 和 source/claim 指纹传递，但该解释尚未被独立复现。

## 2. 任务目标

仅执行本地只读 lineage audit：

1. 恢复 208 条 v1 EVIDENCE_SUPPORT 指纹的真实生成输入或实现行为；
2. 重建每条 v1 canonical payload；
3. 与对应 v2 evidence identity 逐字段比较；
4. 定位第一个差异字段或实现差异；
5. 判断根因属于 A/B/C/D 或 mixed；
6. 恢复并保留完整 Stage2F-D upstream locator association key；
7. 输出审计文件和下一步 readiness；
8. 完成后立即停止。

本任务不得修改 v1/v2 package，也不得实施 correction。

## 3. 允许只读范围

允许读取：

```text
results_v3/stage2f_formal_evidence_admission/
results_v3/stage2f_atomic_decomposition_materialization_and_reaudit/
results_v3/stage2f_pre_admission_audit/
source fulltexts/
```

重点读取：

- Stage2F-E0 v1/v2 profile、registry、payload registry、preflight、change ledger、summary、manifest；
- 两份 GPT 独立审查报告；
- Stage2F-D v2 successor、locator association、dataset family、independence、source-artifact相关 ledgers；
- `stage2f_pre_admission_source_identity_candidates_v2.tsv`；
- Stage2F-E0 v1 生成代码、脚本、日志、执行记录或临时审计材料；
- 与 v1 evidence fingerprint 生成直接相关的 serialization、locator_type、source_artifact_sha256 实现。

可在项目根目录做关键词搜索，但仅用于定位上述材料，不得扩展为全项目审计。

本地 PDF 原则上不读正文；仅在核对 source artifact 文件或 frozen locator provenance 时允许读取已有文本层。禁止 OCR。

## 4. 必须测试的候选原因

逐条检查：

### A. Profile-only hypothesis

仅替换：

```text
profile_version
source_full_fingerprint
claim_full_fingerprint
```

其余 evidence 输入保持历史 v1 值，检查能否解释 v1→v2 变化。

### B. Locator-type hypothesis

比较：

```text
v1 实际 locator_type
v2 locator_type
Stage2F-D table_or_figure 原始值
v2 deterministic locator_type 分类规则
```

不得用当前 v2 推导值冒充历史 v1 输入。

### C. Source-artifact hypothesis

确认 v1/v2 是否使用相同：

```text
文件
原始文件 SHA-256
PDF hash / 文本 hash / 路径 hash / 其他 hash
```

文件名相同不能视为 hash 输入相同。

### D. Serialization hypothesis

核查 v1 实际实现是否：

- 使用声明字段顺序；
- 使用 UTF-8 byte length；
- 使用 LF；
- 存在不同 trim/casefold；
- 遗漏或新增字段；
- 对空值使用其他 sentinel；
- 使用不同 locator key 表示。

不得通过不断试探输入直到撞中 hash。

## 5. 逐行 transition audit

必须生成恰好 208 行，每行至少包含：

```text
evidence_transition_id
exact_frozen_upstream_locator_association_key
prospective_identity_local_key
claim_key
support_role

v1_source_fingerprint
v1_claim_fingerprint
v1_locator_fingerprint
v1_locator_type
v1_source_artifact_sha256
v1_profile_version
v1_canonical_payload
v1_evidence_fingerprint
v1_reproduced

v2_source_fingerprint
v2_claim_fingerprint
v2_locator_fingerprint
v2_locator_type
v2_source_artifact_sha256
v2_profile_version
v2_canonical_payload
v2_evidence_fingerprint
v2_reproduced

field_level_differences
first_divergence_point
root_cause_category
expected_or_unexpected
supporting_file_or_code_location
resolution_status
```

完整 upstream key 必须保持：

```text
claim_key | support_role | locator_fingerprint_sha256
```

必须明确区分：

```text
frozen_upstream_locator_association_key
prospective_identity_local_key
```

## 6. 根因决策

必须给出唯一总体结论：

```text
LINEAGE_ROOT_CAUSE_DECISION =
A_V1_PROFILE_CONFORMANT_INPUT_CHANGED
或
B_V1_IMPLEMENTATION_NONCONFORMANT
或
C_V2_IDENTITY_INPUT_INCORRECT
或
D_FROZEN_INPUTS_INSUFFICIENT_FAILED_CLOSED
或
MIXED_WITH_EXPLICIT_ROW_GROUPS
```

如为 mixed，所有分组行数之和必须等于 208。

不得把“未找到历史输入”自动判定为 v1 实现错误。

## 7. 允许创建的文件

只能在：

```text
results_v3/stage2f_formal_evidence_admission/
```

创建：

```text
1. stage2f_e0_evidence_identity_v1_v2_transition_audit_v1.tsv
2. stage2f_e0_evidence_identity_lineage_root_cause_groups_v1.tsv
3. stage2f_e0_evidence_identity_lineage_source_trace_v1.tsv
4. stage2f_e0_evidence_identity_lineage_audit_summary_v1.md
```

不得创建 profile v3、registry v3、corrected summary、corrected manifest 或 formal admission 文件。

## 8. 严格禁止

```text
不得修改任何现有文件
不得修改代码
不得重新生成或替换330个v2指纹
不得生成正式SRC/CLM/EVR ID
不得执行formal admission
不得修改Stage2F-D v2
不得改变18/104/208/330
不得改变104 claim语义
不得改变208 locator associations
不得进入KB、path、模型、API、实验、dry-run或人工评分
不得使用web、Crossref、Scholar、CNKI
不得下载或OCR
```

## 9. Fail-closed 停止条件

出现任一情况立即停止并登记：

```text
无法定位v1真实生成实现或输入
208行不能一一映射
upstream locator key缺失或重复
v1/v2 source artifact无法对应
发现v2 canonical payload与Stage2F-D冲突
继续分析需要修改上游文件
发现正式ID或formal admission被执行
```

## 10. 终端摘要

必须报告：

```text
FILES_CREATED
FILES_MODIFIED
TRANSITION_ROWS
EXACT_UPSTREAM_KEYS_RECOVERED
V1_EVIDENCE_REPRODUCED
V1_EVIDENCE_NOT_REPRODUCED
V2_EVIDENCE_REPRODUCED
LOCATOR_TYPE_CHANGED
SOURCE_ARTIFACT_CHANGED
SERIALIZATION_BEHAVIOR_CHANGED
UNRESOLVED_ROWS
ROOT_CAUSE_GROUP_COUNTS
LINEAGE_ROOT_CAUSE_DECISION
FORMAL_IDS_ASSIGNED
FORMAL_ADMISSION_PERFORMED
NEXT_READINESS
```

允许的 readiness 只有：

```text
READY_FOR_STAGE2F_E0_DOCUMENTATION_AND_LINEAGE_PACKAGE_CORRECTION_PLANNING_ONLY
```

或：

```text
READY_FOR_STAGE2F_E0_V2_IDENTITY_INPUT_CORRECTION_PLANNING_ONLY
```

或：

```text
STAGE2F_E0_REMAINS_FAILED_CLOSED_INPUT_RECOVERY_REQUIRED
```

不得声明 Stage2F-E0 PASS，不得进入 Stage2F-E formal admission。完成后立即停止。