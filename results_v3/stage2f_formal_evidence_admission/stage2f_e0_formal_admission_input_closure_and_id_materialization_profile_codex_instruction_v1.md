# Stage2F-E0 Codex 正式指令 v1

## 任务名称

```text
STAGE2F_E0_FORMAL_ADMISSION_INPUT_CLOSURE_AND_ID_MATERIALIZATION_PROFILE_FREEZE_ONLY
```

## 项目与输出目录

```text
PROJECT_ROOT:
/Users/cuihuafang/projects/LightRAG

OUTPUT_DIR:
/Users/cuihuafang/projects/LightRAG/results_v3/stage2f_formal_evidence_admission/
```

## 一、任务目的

Stage2F-D v2 已关闭并形成当前权威 pre-admission 基线：

```text
ACTIVE_SUCCESSOR_CANDIDATES = 104
READY_FOR_ADMISSION = 104
BLOCKED_CANDIDATES = 0

ACTIVE_SUCCESSOR_DATASET_FAMILIES = 18
ACTIVE_SUCCESSOR_INDEPENDENCE_CLUSTERS = 18
ACTIVE_SUCCESSOR_COUNT_ELIGIBLE_CLUSTERS = 16
ACTIVE_SUCCESSOR_UNRESOLVED_DO_NOT_COUNT_CLUSTERS = 2

LOCATOR_ASSOCIATIONS = 208
FORMAL_IDS_ASSIGNED = NO
FORMAL_ADMISSION_PERFORMED = NO
```

上一轮 Stage2F-E formal admission 合法 fail-closed，原因是：

1. v2.1 只定义 `SRC/CLM/EVR` 模板，未冻结 token 派生、规范化、序列化、截断和冲突规则；
2. Stage2F-D v2 未提供 canonical source ledger 所需的完整 bibliographic/source-identity materialization 输入。

本任务只关闭这两个前置缺口：

- 冻结可执行、可复算、无歧义的 formal ID materialization profile；
- 为 18 个 active sources 建立完整、逐字段可追溯的 bibliographic/source-identity 输入包；
- 对 18 SOURCE、104 CLAIM、208 EVIDENCE_SUPPORT 共 330 个 prospective identities 做 token 与 collision preflight；
- 不生成正式 ID，不执行 formal admission。

## 二、权威只读输入

### Stage2F-A：冻结架构

```text
results_v3/stage2f_formal_admission_design/
- stage2f_formal_evidence_admission_protocol_v2_1.md
- stage2f_canonical_source_claim_evidence_schema_v2_1.md
- stage2f_formal_identity_and_provenance_contract_v2_1.md
- stage2f_pre_admission_readiness_audit_spec_v2_1.md
- stage2f_architecture_v2_1_cross_document_consistency_matrix.md
- stage2f_gpt_independent_architecture_v2_1_final_freeze_review_v1.md
```

### Stage2F-D：当前权威 v2 package

```text
results_v3/stage2f_atomic_decomposition_materialization_and_reaudit/
- stage2f_d_parent_supersession_ledger_v2.tsv
- stage2f_d_parent_child_materialization_map_v2.tsv
- stage2f_d_successor_pre_admission_candidate_ledger_v2.tsv
- stage2f_d_successor_pre_admission_readiness_ledger_v2.tsv
- stage2f_d_successor_locator_association_map_v2.tsv
- stage2f_d_successor_reverse_map_v2.tsv
- stage2f_d_successor_pre_admission_blocker_register_v2.tsv
- stage2f_d_successor_independence_reconciliation_and_reporting_bounded_correction_summary_v1.md
- stage2f_gpt_independent_materialization_and_successor_reaudit_final_reconciliation_v1.md
```

### 上游 source/bibliographic 辅助输入

```text
results_v3/stage2f_pre_admission_audit/
- stage2f_pre_admission_source_identity_candidates_v2.tsv
- stage2f_pre_admission_locator_candidates_v2.tsv
- stage2f_pre_admission_reverse_map_v2.tsv

results_v3/stage2e_coverage_audit_inputs/
- 00_raw_chat_exports/
- 01_materialized_inputs/

/Users/cuihuafang/projects/LightRAG/source fulltexts/
```

可以递归读取项目中已有的本地 bibliographic records，但不得修改任何输入。

## 三、输入完整性与优先级

执行前必须：

1. 对全部列出的 Stage2F-A、Stage2F-D 权威输入计算 raw SHA-256；
2. 与文件中已冻结或上游 closure 记录中的哈希核对；
3. 确认 active successor population 恰好 104；
4. 确认 distinct active source candidate fingerprints 恰好 18；
5. 确认 locator associations 恰好 208；
6. 确认 13 个 superseded parents 与 6 个 HOLD objects 均未进入 active population。

出现以下任一情况，整轮 `FAILED_CLOSED`：

```text
INPUT_HASH_DRIFT
ACTIVE_POPULATION_NOT_104
ACTIVE_SOURCE_POPULATION_NOT_18
LOCATOR_ASSOCIATIONS_NOT_208
SUPERSEDED_OR_HOLD_RECORD_INCLUDED
READ_ONLY_GUARANTEE_NOT_MET
```

### Bibliographic metadata 证据优先级

仅允许使用本地已有材料。单字段取值必须记录来源和 locator，不得凭印象补全。

优先级：

```text
1. 本地 published-version PDF 的 title/front-matter 或正式 bibliographic section
2. 本地 accepted-manuscript PDF 的明确 front-matter
3. 冻结 Stage2E/Stage2F bibliographic/source record
4. 其他已有本地项目 bibliographic record
```

若不同来源发生实质冲突，不得静默覆盖，记录：

```text
SOURCE_METADATA_CONFLICT
```

并将该 source 标记为 blocked。

严格禁止：

```text
NO web
NO Crossref
NO Google Scholar
NO CNKI
NO publisher-site lookup
NO新下载
NO OCR
```

## 四、固定 source population 与 metadata closure

从 Stage2F-D v2 的 104 条 active successor candidates 中，以 `source_candidate_fingerprint_sha256` 去重得到 exactly 18 个 source candidates。

每个 source 必须建立一行 source metadata ledger，至少包含：

```text
source_candidate_fingerprint_sha256
exact_title_display
ordered_authors_display
ordered_authors_count
publication_year
venue_display
volume
issue
pages_or_article_number
doi_display
canonical_doi
source_language
publication_status
fulltext_version
source_role
species_or_system
local_fulltext_path
local_fulltext_sha256
local_fulltext_page_count
dataset_family_id
independence_cluster
independence_counting_unit
independence_count_eligibility
metadata_completion_status
```

### 必填字段

所有 source 均必须具备：

```text
exact_title_display
ordered_authors_display
publication_year
venue_display
source_role
local_fulltext_path
local_fulltext_sha256
dataset_family_id
independence_cluster
independence_counting_unit
independence_count_eligibility
```

允许以下字段使用 `NOT_REPORTED`：

```text
volume
issue
pages_or_article_number
doi_display
canonical_doi
```

但只有在 DOI 无法从本地权威材料直接确认时，才允许 `NOT_REPORTED`。

### 逐字段 provenance

为每个 source 的每个必填字段及每个非空可选字段建立字段级 provenance：

```text
source_candidate_fingerprint_sha256
field_name
field_value
provenance_source_path
provenance_page_or_locator
provenance_type
extraction_mode
verification_status
conflict_status
notes
```

`extraction_mode` 只能为：

```text
LOCAL_PDF_EMBEDDED_TEXT
FROZEN_UPSTREAM_RECORD
OTHER_LOCAL_BIBLIOGRAPHIC_RECORD
```

不得使用 OCR。

## 五、source identity basis 决策

每个 source 必须得到唯一决策：

```text
source_identity_basis =
DOI
或
BIBLIOGRAPHIC_FINGERPRINT
```

### DOI basis

仅当以下条件全部满足时允许：

- DOI 可从本地 PDF 或冻结上游记录直接确认；
- canonical DOI 通过格式检查；
- DOI 与 title、authors、year、venue 无实质冲突；
- DOI provenance 已记录。

### Bibliographic fingerprint basis

当 DOI 未在本地材料中得到直接确认时，使用：

```text
normalized ordered authors
normalized exact title
publication year
normalized venue
```

作为 source identity basis input。

若 basis 为 bibliographic fingerprint，但 title、ordered authors、year、venue 任一缺失：

```text
BIBLIOGRAPHIC_BASIS_INCOMPLETE
```

该 source blocked。

后续若发现兼容 DOI，只能作为 alias，不得改变首次冻结的 source identity basis 或 future SRC identity。

## 六、冻结 formal ID materialization profile

创建 profile version：

```text
stage2f_e0_id_profile_v1
```

### 6.1 字符编码与文本规范化

```text
TEXT_ENCODING = UTF-8 strict
UNICODE_NORMALIZATION = NFC
LINE_ENDING = LF
BOM = forbidden
```

通用文本规范化 `normalize_text_v1`：

1. UTF-8 strict decode；
2. Unicode NFC；
3. 将所有 Unicode whitespace 连续序列折叠为一个 ASCII space；
4. 去除首尾空白；
5. 不删除或替换标点；
6. display value 与 identity-normalized value 分开保存。

Identity 文本规范化 `normalize_identity_text_v1`：

```text
normalize_text_v1(value).casefold()
```

### 6.2 DOI 规范化

`canonicalize_doi_v1`：

1. 应用 `normalize_text_v1`；
2. casefold；
3. 仅移除以下前缀之一：

```text
doi:
https://doi.org/
http://doi.org/
https://dx.doi.org/
http://dx.doi.org/
```

4. 再次 trim；
5. 不自动删除尾部标点；
6. 必须匹配：

```text
^10\.\d{4,9}/\S+$
```

不匹配则不得采用 DOI basis。

### 6.3 Ordered authors

- 保持作者原始顺序；
- 不按字母排序；
- 不扩展或猜测 initials；
- 不合并同名作者；
- identity 输入使用每位作者 display string 的 `normalize_identity_text_v1`；
- 序列化时记录 `ordered_authors_count` 和逐项索引。

### 6.4 Canonical serialization

所有 identity payload 使用 length-prefixed canonical serialization。

每个字段一行：

```text
<field_name>|<present_flag>|<utf8_byte_length>|<normalized_value>\n
```

规则：

- `field_name` 为冻结 ASCII 名称；
- `present_flag` 只能为 `0` 或 `1`；
- 缺失可选字段使用 `0|0|`，不得使用空字符串冒充已报告值；
- byte length 为 normalized value 的 UTF-8 byte length；
- 字段顺序固定；
- 不允许额外字段、排序变化或平台相关换行。

### 6.5 SOURCE identity payload

共同字段顺序：

```text
profile_version
entity_type
source_identity_basis
source_identity_basis_version
```

固定：

```text
profile_version = stage2f_e0_id_profile_v1
entity_type = SOURCE
```

若 basis = DOI，后续字段仅为：

```text
canonical_doi
```

若 basis = BIBLIOGRAPHIC_FINGERPRINT，后续字段为：

```text
ordered_authors_count
ordered_author_0001
...
ordered_author_N
exact_title_identity
publication_year
venue_identity
```

### 6.6 CLAIM identity payload

字段顺序：

```text
profile_version
entity_type
source_full_fingerprint_sha256
pre_admission_candidate_fingerprint_sha256
```

固定：

```text
entity_type = CLAIM
```

不得根据行号、排序、临时 child ID 或 display wording 重新设计 claim identity。

### 6.7 EVIDENCE_SUPPORT identity payload

字段顺序：

```text
profile_version
entity_type
source_full_fingerprint_sha256
claim_full_fingerprint_sha256
support_role
locator_fingerprint_sha256
locator_type
source_artifact_sha256
```

固定：

```text
entity_type = EVIDENCE_SUPPORT
```

`support_role` 只能为：

```text
DIRECT_RESULT
METHOD_BOUNDARY
```

### 6.8 Hash 与 visible token

```text
HASH_ALGORITHM = SHA-256
FULL_FINGERPRINT = lowercase 64-char hex
VISIBLE_TOKEN = FULL_FINGERPRINT 前24个hex字符并转为大写
VISIBLE_TOKEN_BITS = 96
```

Future formal ID format 冻结为：

```text
SRC-{SOURCE_VISIBLE_TOKEN}

CLM-{SOURCE_VISIBLE_TOKEN}-{CLAIM_VISIBLE_TOKEN}

EVR-{SOURCE_VISIBLE_TOKEN}-{CLAIM_VISIBLE_TOKEN}-{EVIDENCE_VISIBLE_TOKEN}
```

本阶段不得实例化或输出任何正式 `SRC-*`、`CLM-*`、`EVR-*` ID。

### 6.9 Collision 规则

- 同 entity type、同 canonical payload 得到同 full fingerprint：同一 prospective identity；
- 同 entity type、不同 canonical payload 得到相同 full fingerprint：`FULL_HASH_COLLISION`，全局 fail-closed；
- 同 entity type、不同 full fingerprint 得到相同 24-hex visible token：`VISIBLE_TOKEN_COLLISION`，全局 fail-closed；
- 不允许自动延长 token；
- 不允许数字后缀；
- 不允许 row-order fallback；
- 不允许随机盐；
- 不允许人工指定例外 token；
- 不同 entity type 出现相同 token 不构成冲突，因为正式 namespace 前缀不同，但必须在 preflight 中记录为 cross-entity informational reuse。

## 七、prospective identity registry

建立 exactly 330 行 prospective registry：

```text
18 SOURCE
104 CLAIM
208 EVIDENCE_SUPPORT
TOTAL = 330
```

每行至少包括：

```text
entity_type
upstream_primary_key
source_candidate_fingerprint_sha256
pre_admission_candidate_fingerprint_sha256
locator_association_key
support_role
canonical_payload_sha256
full_fingerprint_sha256
visible_token_24hex
profile_version
formal_id_assigned
collision_status
input_completion_status
notes
```

固定：

```text
formal_id_assigned = NO
```

不得输出完整正式 ID 字符串。

## 八、collision 与 cardinality preflight

必须检查：

```text
SOURCE prospective rows = 18
CLAIM prospective rows = 104
EVIDENCE_SUPPORT prospective rows = 208
TOTAL prospective rows = 330

SOURCE full fingerprints unique = 18
CLAIM full fingerprints unique = 104
EVIDENCE full fingerprints unique = 208

SOURCE visible tokens unique = 18
CLAIM visible tokens unique = 104
EVIDENCE visible tokens unique = 208
```

还必须检查：

- 每个 CLAIM 恰好映射一个 SOURCE；
- 每个 CLAIM 恰好有两个 EVIDENCE_SUPPORT；
- 每个 CLAIM 恰好一个 DIRECT_RESULT 和一个 METHOD_BOUNDARY；
- 208 evidence records 均能反向映射到 locator association；
- 104 claims 均能反向映射到 Stage2F-D successor record；
- 18 sources 均至少服务一个 active claim；
- 18 dataset families、18 independence clusters、16 count-eligible clusters、2 unresolved-do-not-count clusters 保持不变；
- `LI_2019_SHARED_LOOP_FLOW` 与 `SEA8_SENEGALESE_SOLE_OPERATIONAL_DATA_FAMILY` 继续 `UNRESOLVED_DO_NOT_COUNT`。

## 九、profile conformance test vectors

创建机器可复算的 test vectors，至少覆盖：

1. DOI URL prefix removal；
2. DOI lowercase normalization；
3. Unicode NFC；
4. Unicode whitespace collapse；
5. ordered-author order preservation；
6. missing optional field presence flag；
7. CLAIM derivation from source fingerprint + pre-admission fingerprint；
8. 同一 claim 的 DIRECT_RESULT 与 METHOD_BOUNDARY 得到不同 evidence fingerprints；
9. LF 与 UTF-8 byte-length stability；
10. visible token 为 full hash 前24位大写。

每个 test vector 必须记录：

```text
test_id
entity_type
raw_inputs
canonical_payload_utf8_hex
expected_full_sha256
expected_visible_token_24hex
actual_full_sha256
actual_visible_token_24hex
test_status
```

所有 test 必须 `PASS`。

## 十、输出文件

仅创建以下 11 个文件：

```text
1. stage2f_e0_formal_id_materialization_profile_v1.md
2. stage2f_e0_formal_id_materialization_profile_v1.json
3. stage2f_e0_id_profile_conformance_test_vectors_v1.tsv
4. stage2f_e0_source_bibliographic_metadata_ledger_v1.tsv
5. stage2f_e0_source_metadata_field_provenance_ledger_v1.tsv
6. stage2f_e0_source_identity_basis_decision_ledger_v1.tsv
7. stage2f_e0_prospective_identity_input_registry_v1.tsv
8. stage2f_e0_prospective_token_collision_preflight_v1.tsv
9. stage2f_e0_input_closure_blocker_register_v1.tsv
10. stage2f_e0_formal_admission_input_closure_manifest_v1.tsv
11. stage2f_e0_formal_admission_input_closure_summary_v1.md
```

### Manifest 要求

Manifest 至少记录：

- 所有权威输入路径与 raw SHA-256；
- 所有新输出路径、大小与 raw SHA-256；
- profile version 与 profile JSON raw SHA-256；
- population/cardinality；
- run timestamp；
- read-only declaration；
- formal ID/admission prohibition declaration。

## 十一、blocker 与审计状态

局部 blocker 类型至少包括：

```text
MISSING_REQUIRED_SOURCE_METADATA
SOURCE_METADATA_CONFLICT
DOI_NOT_LOCALLY_VERIFIED
BIBLIOGRAPHIC_BASIS_INCOMPLETE
SOURCE_TO_ACTIVE_CANDIDATE_MAPPING_INCOMPLETE
CLAIM_IDENTITY_INPUT_INCOMPLETE
EVIDENCE_IDENTITY_INPUT_INCOMPLETE
FIELD_PROVENANCE_INCOMPLETE
PROFILE_CONFORMANCE_TEST_FAILURE
PROSPECTIVE_VISIBLE_TOKEN_COLLISION
PROSPECTIVE_FULL_HASH_COLLISION
```

### 成功

只有同时满足以下条件时：

```text
SOURCE_METADATA_ROWS = 18
SOURCE_BASIS_DECISIONS = 18
SOURCE_INPUTS_COMPLETE = 18
PROSPECTIVE_REGISTRY_ROWS = 330
PROFILE_TESTS_FAILED = 0
TOKEN_COLLISIONS = 0
BLOCKERS = 0
```

才可：

```text
AUDIT_STATUS = COMPLETED
STAGE2F_E0_STATUS = COMPLETED_PENDING_GPT_INDEPENDENT_REVIEW
NEXT_READINESS = READY_FOR_GPT_INDEPENDENT_STAGE2F_E0_INPUT_CLOSURE_AND_ID_PROFILE_REVIEW_ONLY
```

### 局部缺口

如结构完整但存在 metadata/blocker：

```text
AUDIT_STATUS = COMPLETED_WITH_BLOCKERS
STAGE2F_E0_STATUS = COMPLETED_WITH_BLOCKERS
NEXT_READINESS = NOT_READY_FOR_STAGE2F_E_FORMAL_ADMISSION
```

不得绕过 blocker。

### 全局失败

输入漂移、population错误、profile无法唯一解释、读写边界被破坏或意外生成正式 ID 时：

```text
AUDIT_STATUS = FAILED_CLOSED
STAGE2F_E0_STATUS = FAILED_CLOSED
```

## 十二、严格禁止

```text
NO修改Stage2F-A/D权威输入
NO修改104条claim语义
NO新增或删除source/claim/evidence association
NO web/download/OCR
NO正式SRC/CLM/EVR ID
NO formal admission
NO canonical source/claim/evidence ledger materialization
NO KB/path/retrieval substrate
NO model/API/LightRAG/experiment
NO Git add/commit/reset/clean
```

本阶段的 `prospective full fingerprint` 与 `visible token` 仅用于 preflight，不等于正式 ID 或正式 admission。

## 十三、停止点

完成 11 个文件、全量静态复算和 manifest 后立即停止。

最终仅汇报：

```text
ACTIVE_SUCCESSOR_CANDIDATES =
ACTIVE_SOURCE_CANDIDATES =
LOCATOR_ASSOCIATIONS =

SOURCE_METADATA_ROWS =
SOURCE_INPUTS_COMPLETE =
SOURCE_INPUTS_BLOCKED =
DOI_BASIS_SOURCES =
BIBLIOGRAPHIC_BASIS_SOURCES =

PROSPECTIVE_SOURCE_IDENTITIES =
PROSPECTIVE_CLAIM_IDENTITIES =
PROSPECTIVE_EVIDENCE_IDENTITIES =
PROSPECTIVE_REGISTRY_ROWS =

SOURCE_FULL_FINGERPRINTS_UNIQUE =
CLAIM_FULL_FINGERPRINTS_UNIQUE =
EVIDENCE_FULL_FINGERPRINTS_UNIQUE =
SOURCE_VISIBLE_TOKENS_UNIQUE =
CLAIM_VISIBLE_TOKENS_UNIQUE =
EVIDENCE_VISIBLE_TOKENS_UNIQUE =

PROFILE_TESTS_RUN =
PROFILE_TESTS_PASSED =
PROFILE_TESTS_FAILED =
FULL_HASH_COLLISIONS =
VISIBLE_TOKEN_COLLISIONS =

DATASET_FAMILIES =
INDEPENDENCE_CLUSTERS =
COUNT_ELIGIBLE_CLUSTERS =
UNRESOLVED_DO_NOT_COUNT_CLUSTERS =

BLOCKERS =
FILES_CREATED =
FILES_MODIFIED =
FORMAL_IDS_ASSIGNED =
FORMAL_ADMISSION_PERFORMED =
AUDIT_STATUS =
STAGE2F_E0_STATUS =
NEXT_READINESS =
```
