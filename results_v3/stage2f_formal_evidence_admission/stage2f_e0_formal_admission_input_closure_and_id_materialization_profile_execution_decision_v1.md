Codex 这次停止是**正确的 fail-closed**，没有执行失败，更没有把半成品硬塞进正式层。当前状态是：

```text
STAGE2F_E_EXECUTION_ATTEMPT = VALID_FAIL_CLOSED

OUTPUT_FILES_CREATED = 0
FORMAL_IDS_ASSIGNED = NO
FORMAL_ADMISSION_PERFORMED = NO

STAGE2F_D_V2 = 仍为当前权威基线
STAGE2F_E = 尚未正式开始
```

同时，这也暴露了我上一条执行指令的两个前置假设没有被权威文件支持，必须先补齐，不能装作哈希会自己领悟人生意义。

# 一、阻断原因确认成立

## 1. 正式 ID 只有模板，没有实例化算法

现有 v2.1 合同确实只冻结了：

```text
SRC-{FROZEN_SOURCE_IDENTITY_TOKEN}
CLM-{SOURCE_TOKEN}-{SOURCE_SCOPED_ATOMIC_CLAIM_TOKEN}
EVR-{SOURCE_TOKEN}-{CLAIM_TOKEN}-{LOCATOR_RESULT_TOKEN}
```

同时只说可使用“确定性截断”，但没有规定：

- 输入字段如何序列化；
- Unicode、空白、大小写如何规范化；
- 使用完整 SHA-256 的哪一段；
- token 截取多少位；
- 十六进制大小写；
- 截断冲突如何处理；
- METHOD_BOUNDARY locator 的 evidence token 如何派生。

因此 Codex 不能自己选择规则。

## 2. Source candidate fingerprint 不等于完整 canonical source 输入

正式 source schema 要求至少具备：

```text
source_identity_basis
title
ordered authors
publication_year
venue
volume_issue_pages
doi
bibliographic_identity_key
fulltext provenance
dataset family
independence cluster
source role
```

而现有 pre-admission 层主要冻结的是 candidate fingerprint、readiness、locator 和 provenance，不代表已经形成可直接准入的完整 bibliographic source ledger。现有审计也明确说明，这些仍是 SHA-256 candidate identities，没有正式 source/claim/evidence ID。

所以不能拿一个 source fingerprint 反向猜作者、题名和 DOI。哈希函数的主要职业就是拒绝这种要求。

# 二、下一步不是重跑 Stage2F-E

需要先插入一个窄前置阶段：

```text
STAGE2F_E0_FORMAL_ADMISSION_INPUT_CLOSURE
_AND_ID_MATERIALIZATION_PROFILE_ONLY
```

这个阶段只解决两个缺口：

1. 冻结正式 ID/token 的确定性生成规范；
2. 为18个 active sources 建立完整、可审查的 bibliographic/source-identity 输入包。

完成并经过 GPT 审查后，再重新执行 Stage2F-E formal admission。

# 三、Stage2F-E0 的建议方案

## 模块A：冻结 ID materialization profile

建议采用以下实现规则。

### 完整 fingerprint

```text
HASH_ALGORITHM = SHA-256
TEXT_ENCODING = UTF-8
UNICODE_NORMALIZATION = NFC
FIELD_ORDER = 显式冻结
SERIALIZATION = length-prefixed canonical field serialization
```

不建议简单使用：

```text
a|b|c
```

因为字段内容本身可能包含分隔符。建议使用长度前缀，例如：

```text
field_name=<UTF8_BYTE_LENGTH>:<value>
```

并按冻结字段顺序逐行连接。

### 可见 token

建议冻结为：

```text
VISIBLE_TOKEN =
FULL_SHA256_HEX 的前24位
并转为大写
```

也就是96-bit可见 token：

```text
A13F8C... 共24个十六进制字符
```

规则：

```text
SRC_TOKEN = source full fingerprint 前24位
CLM_TOKEN = claim full fingerprint 前24位
EVR_TOKEN = evidence-support full fingerprint 前24位
```

正式格式：

```text
SRC-{24HEX}

CLM-{SOURCE_24HEX}-{CLAIM_24HEX}

EVR-{SOURCE_24HEX}-{CLAIM_24HEX}-{EVIDENCE_24HEX}
```

其中 evidence-support fingerprint 应包含：

```text
source full fingerprint
claim full fingerprint
support role
locator fingerprint
locator type
source artifact hash
```

这样 `DIRECT_RESULT` 和 `METHOD_BOUNDARY` 会自然得到不同 EVR，而不是都挤进一个含义模糊的 `LOCATOR_RESULT_TOKEN`。

### 冲突规则

```text
FULL_HASH_COLLISION = FAILED_CLOSED
VISIBLE_TOKEN_COLLISION = FAILED_CLOSED
NO automatic token extension
NO numeric suffix
NO row-order fallback
```

如真发生截断冲突，需要另行授权更新 profile 版本，不能临时加 `_2`。那种方法很适合桌面文件，不适合正式研究身份。

------

## 模块B：18个 source 的 bibliographic input closure

固定 population：

```text
ACTIVE_SOURCE_CANDIDATES = 18
```

允许 Codex 只读使用：

```text
stage2f_pre_admission_source_identity_candidates_v2.tsv
Stage2F-D v2 successor package
Stage2E reconstructed working records
source fulltexts/
现有项目内 bibliographic records
```

只使用本地已有材料：

```text
NO web
NO Crossref
NO Google Scholar
NO CNKI
NO新下载
NO OCR
```

每个 source 至少整理：

```text
source_candidate_fingerprint
exact title
ordered authors
publication year
venue
volume / issue / pages
doi or NOT_REPORTED
source language
source role
species or system
local PDF path
PDF SHA-256
dataset_family_id
independence_cluster
independence_count_eligibility
internal consistency flag
```

### Source identity basis 决定

规则建议冻结为：

```text
DOI
仅当 DOI 能从现有本地全文或冻结上游材料直接确认，
且与题名、作者、年份兼容。

否则：
BIBLIOGRAPHIC_FINGERPRINT
```

不得因为“这篇论文一般应该有 DOI”就填 DOI。

若 basis 为 bibliographic fingerprint，身份输入固定为：

```text
normalized ordered authors
normalized exact title
publication year
normalized venue
```

DOI 以后如被确认，只能作为 alias，不改变 source ID。这与 v2.1 合同一致。

------

## 模块C：prospective token collision preflight

在不生成正式 ID 的前提下，对：

```text
18 source identities
104 claim identities
208 evidence-support identities
```

生成：

```text
prospective_source_token
prospective_claim_token
prospective_evidence_token
```

这些字段必须明确标记：

```text
NOT_FORMAL_ID
PREFLIGHT_ONLY
```

检查：

```text
full fingerprint uniqueness
visible token uniqueness
source-token consistency
claim-token consistency
evidence-token consistency
cross-entity namespace separation
```

只有全部通过，才允许重新进入 Stage2F-E。

# 四、建议输出文件

目录继续使用：

```text
results_v3/stage2f_formal_evidence_admission/
```

Stage2F-E0 建议创建7个文件：

```text
1. stage2f_e0_formal_id_materialization_profile_v1.md

2. stage2f_e0_source_bibliographic_metadata_ledger_v1.tsv

3. stage2f_e0_source_identity_basis_decision_ledger_v1.tsv

4. stage2f_e0_prospective_identity_input_registry_v1.tsv

5. stage2f_e0_prospective_token_collision_preflight_v1.tsv

6. stage2f_e0_input_closure_blocker_register_v1.tsv

7. stage2f_e0_formal_admission_input_closure_summary_v1.md
```

其中：

```text
source metadata rows = 18
source basis decisions = 18
```

prospective registry 可包含：

```text
18 SOURCE
104 CLAIM
208 EVIDENCE_SUPPORT
合计330行
```

但不得出现正式：

```text
SRC-*
CLM-*
EVR-*
```

# 五、停止条件

Stage2F-E0 完成后必须停止在：

```text
FORMAL_ID_PROFILE_FROZEN_PENDING_GPT_REVIEW
SOURCE_INPUT_PACKAGE_COMPLETED_PENDING_GPT_REVIEW

FORMAL_IDS_ASSIGNED = NO
FORMAL_ADMISSION_PERFORMED = NO
```

只有 GPT 独立检查以下事项后：

- 18条 bibliographic metadata 是否可靠；
- DOI basis 是否有直接本地依据；
- bibliographic normalization 是否稳定；
- 330个 prospective tokens 是否无冲突；
- ID profile 是否完全确定；

才重新执行 Stage2F-E。

# 六、当前项目状态更新

```text
Stage2F-D = CLOSED

Stage2F-E =
BLOCKED_BEFORE_EXECUTION
DUE_TO_MISSING_ID_MATERIALIZATION_PROFILE
AND_INCOMPLETE_SOURCE_MATERIALIZATION_INPUT

104 READY_FOR_ADMISSION = 保持不变
0 claims admitted
```

这不是退回 Stage2F-D，也不是104条 readiness 作废，只是准入基础设施还差一块明确规格。

## 建议留档

**文件名：**

```text
stage2f_e0_formal_admission_input_closure_and_id_materialization_profile_execution_decision_v1.md
```

**文件夹：**

```text
results_v3/stage2f_formal_evidence_admission/
```

**完整路径：**

```text
/Users/cuihuafang/projects/LightRAG/results_v3/stage2f_formal_evidence_admission/stage2f_e0_formal_admission_input_closure_and_id_materialization_profile_execution_decision_v1.md
```

这份文件属于 Stage2F-E 前置准入设计，放在 `stage2f_formal_evidence_admission`，不要放进 `stage2f_file_governance`。

确认采用后，回复：

```text
确认Stage2F-E0方案
```