# Stage2F-E0 bounded profile and package integrity correction

你当前位于：

```text
STAGE2F_E0_BOUNDED_PROFILE_AND_PACKAGE_INTEGRITY_CORRECTION_ONLY
```

项目根目录：

```text
/Users/cuihuafang/projects/LightRAG
```

## 一、当前权威状态

必须保持：

```text
Stage2F-D v2 = AUTHORITATIVE
ACTIVE_SOURCE_CANDIDATES = 18
ACTIVE_SUCCESSOR_CANDIDATES = 104
LOCATOR_ASSOCIATIONS = 208
READY_FOR_ADMISSION = 104
ADMITTED = 0
FORMAL_IDS_ASSIGNED = NO
FORMAL_ADMISSION_PERFORMED = NO
```

Stage2F-E0 首轮产物经 GPT 独立审查后未关闭，原因仅限：

1. profile 不够自包含；
2. normalization vectors 未真正从 raw input 测试转换；
3. 330 个 prospective identities 不能完全无推断重放；
4. manifest 与 summary 存在循环哈希/封包不自洽；
5. deliverable 与 governance input 计数边界不清。

不得据此否定 Stage2F-D v2、104 READY、18/104/208/330 映射或既有语义。

## 二、任务目标

在不执行 formal admission、不生成正式 ID、不修改 Stage2F-D 语义的前提下，一次性完成最大安全合并版 bounded correction：

1. 冻结完整、无歧义、可独立实现的 ID materialization profile v2；
2. 创建真正覆盖 raw-input normalization 的 conformance vectors v2；
3. 使 18 SOURCE、104 CLAIM、208 EVIDENCE_SUPPORT 共 330 个 prospective identities 可独立重放；
4. 重算 full SHA-256 与 24HEX visible tokens；
5. 修复 manifest-summary closure 机制；
6. 输出 change ledger、blocker register、manifest 和 summary；
7. 完成后停止，等待 GPT 独立审查。

## 三、允许只读文件

允许读取：

```text
results_v3/stage2f_formal_evidence_admission/
results_v3/stage2f_atomic_decomposition_materialization_and_reaudit/
results_v3/stage2f_pre_admission_audit/
source fulltexts/
```

重点包括：

```text
Stage2F-E0 v1 的11个文件
stage2f_gpt_independent_stage2f_e0_input_closure_and_id_profile_review_v1.md
Stage2F-E0 已确认指令和执行决策
Stage2F-D v2 authoritative package
stage2f_pre_admission_source_identity_candidates_v2.tsv
被 provenance ledger 明确引用的冻结文件
```

本地 PDF 仅允许读取已有文本层，用于核对已经登记的 bibliographic metadata。禁止 OCR。

## 四、严格禁止

```text
禁止使用 web、Crossref、Scholar、CNKI 或下载材料
禁止 OCR
禁止生成正式 SRC-* / CLM-* / EVR-* ID
禁止 formal admission
禁止写入 KB、reasoning path 或正式 evidence tables
禁止运行模型、API、实验、dry-run、baseline 或人工评分
禁止修改 Stage2F-D v2 权威文件
禁止修改 claim 语义、support role、locator association
禁止新增、删除、合并或拆分104个 claim
禁止改变18/104/208/330 population
禁止改变18 families、18 clusters、16 eligible、2 unresolved-do-not-count
禁止覆盖任何 v1 文件
禁止用随机盐、后缀、行号、token extension 或人工例外解决碰撞
```

若发现上游值冲突、指纹无法解释变化、population 变化或 provenance 不足，必须 fail-closed，只登记 blocker，不得顺手修上游。

## 五、必须冻结的 profile v2 内容

MD 与 JSON 必须逐项一致，并明确写出：

```text
profile_version
encoding = UTF-8 strict
Unicode normalization = NFC
line ending = LF
BOM = forbidden
hash = SHA-256
visible token = full hash前24 hex并转大写
source_identity_basis_version 的固定值
```

必须定义确定性处理顺序：

```text
strict UTF-8 decode
→ NFC
→ 字段专属 normalization
→ whitespace collapse
→ trim
→ 指定字段 casefold
→ UTF-8 byte length
→ length-prefixed serialization
→ SHA-256
```

还必须冻结：

1. DOI URL、`doi:` 前缀去除、trim、lowercase 和合法性规则；
2. 哪些字段 casefold，哪些字段保持大小写；
3. ordered authors 的拆分、顺序、空白和作者数量规则；
4. title、venue、year 的 normalization；
5. missing/null/empty/`NOT_REPORTED` 与 `present_flag` 规则；
6. `locator_type`、`support_role` 的来源和合法组合；
7. canonical serialization 的字段顺序与换行规则；
8. exact future templates：

```text
SRC-{SOURCE_24HEX}
CLM-{SOURCE_24HEX}-{CLAIM_24HEX}
EVR-{SOURCE_24HEX}-{CLAIM_24HEX}-{EVIDENCE_24HEX}
```

E0 中只允许 prospective fingerprint/token，禁止实例化上述正式 ID。

## 六、conformance vectors v2

必须从真实 raw input 开始，至少覆盖：

```text
DOI URL prefix
doi: prefix
DOI mixed case
Unicode decomposed → NFC
连续/跨行空白压缩
首尾 trim
casefold
ordered authors
UTF-8 多字节长度
missing field / present_flag
非法 UTF-8 或歧义输入 fail-closed
```

每条向量至少包含：

```text
test_id
raw_inputs
expected_normalized_fields
expected_ordered_fields
expected_canonical_payload
expected_payload_hex
expected_sha256
expected_visible_token
expected_result
actual_result
pass_fail
```

不得把已经规范化的值冒充 raw input。

## 七、prospective identity 可重放要求

创建 authoritative canonical payload registry。每个 prospective identity 必须包含：

```text
entity_type
upstream_key
source/claim/evidence关联键
ordered normalized fields
canonical payload escaped text
canonical payload UTF-8 hex
full SHA-256
visible 24HEX token
formal_id_assigned = NO
```

330 行必须可仅凭该 registry 独立重算，不得依赖逆向猜测或未记录默认值。

重算后检查：

```text
SOURCE = 18
CLAIM = 104
EVIDENCE_SUPPORT = 208
TOTAL = 330
full-hash collisions = 0
visible-token collisions = 0
```

每个 claim 必须仍恰好关联：

```text
1 source
1 DIRECT_RESULT
1 METHOD_BOUNDARY
```

## 八、允许创建的文件

仅在以下目录创建新文件：

```text
results_v3/stage2f_formal_evidence_admission/
```

创建且不得覆盖 v1：

```text
1. stage2f_e0_formal_id_materialization_profile_v2.md
2. stage2f_e0_formal_id_materialization_profile_v2.json
3. stage2f_e0_id_profile_conformance_test_vectors_v2.tsv
4. stage2f_e0_canonical_identity_payload_registry_v2.tsv
5. stage2f_e0_prospective_identity_input_registry_v2.tsv
6. stage2f_e0_prospective_token_collision_preflight_v2.tsv
7. stage2f_e0_input_closure_blocker_register_v2.tsv
8. stage2f_e0_bounded_correction_change_ledger_v2.tsv
9. stage2f_e0_formal_admission_input_closure_manifest_v2.tsv
10. stage2f_e0_formal_admission_input_closure_summary_v2.md
```

原 source metadata、field provenance、identity basis ledger 作为冻结输入引用，不复制、不覆盖、不修改。若发现其内容必须变化，立即 fail-closed。

## 九、manifest closure 规则

采用非循环方案：

1. 先冻结除 manifest 外的全部新产物；
2. summary 不得写入最终 manifest SHA-256；
3. 计算各文件 hash 后生成 manifest；
4. manifest 自身 SHA-256 仅在终端摘要报告，不回写 summary 或 manifest；
5. manifest 必须区分：
   - frozen/read-only governance inputs；
   - newly created v2 deliverables；
   - manifest self-entry。

## 十、停止条件与 readiness

出现以下任一情况立即停止并登记 blocker：

```text
18/104/208/330 数量变化
claim/evidence映射变化
非预期 fingerprint 变化无法解释
任何 collision
metadata/provenance 冲突
正式 ID 被实例化
formal admission 被触发
需要修改 Stage2F-D v2
```

成功完成后只能声明：

```text
STAGE2F_E0_CORRECTION_STATUS =
COMPLETED_PENDING_GPT_INDEPENDENT_REVIEW

NEXT_READINESS =
READY_FOR_GPT_INDEPENDENT_STAGE2F_E0_V2_REVIEW_ONLY
```

不得声明 Stage2F-E0 已最终 PASS，不得进入 Stage2F-E formal admission。

## 十一、终端摘要

必须报告：

```text
FILES_CREATED
FILES_MODIFIED
SOURCE/CLAIM/EVIDENCE/TOTAL counts
PROFILE_TESTS_RUN/PASSED/FAILED
FULL_HASH_COLLISIONS
VISIBLE_TOKEN_COLLISIONS
V1_V2_FINGERPRINT_CHANGE_COUNTS
UNEXPECTED_SEMANTIC_CHANGES
BLOCKERS
FORMAL_IDS_ASSIGNED
FORMAL_ADMISSION_PERFORMED
MANIFEST_RAW_SHA256
STAGE2F_E0_CORRECTION_STATUS
NEXT_READINESS
```

完成后立即停止。