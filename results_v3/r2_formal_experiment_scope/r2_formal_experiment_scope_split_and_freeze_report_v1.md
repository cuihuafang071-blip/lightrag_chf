# R2 正式实验证据范围与问题数据集候选冻结报告 v1（最终微修正版）

## Material Passport

- Origin Skill: academic-research-suite / experiment-agent
- Origin Mode: final field-level micro-correction
- Origin Date: 2026-08-05
- Verification Status: STATIC_CHECKED_PENDING_INDEPENDENT_FINAL_REVIEW
- Version Label: r2_final_micro_corrected_candidate_v1
- Formal Freeze Status: NOT_YET_AUTHORIZED

## 1. 修正边界与停止结论

本轮只在既有两个 R2 候选文件内完成三个字段级微修正：组合题历史来源字段去自引用、正式题型恢复六类闭集、R2Q-RAS-021 组合 Gold 恢复结果—claim 一一绑定。没有新增、删除或修改 Stage2F 正式 source、claim、evidence support、atomic transaction，也没有改变题量、split、PRIMARY、A/B 方向标注、研究方向或隔离分量。

未执行：文献新增或重新核验、模型或 API 调用、知识库构建、LightRAG、embedding、索引、检索、runner、builder、validator、baseline、dry-run、正式实验、生成模型选择、embedding 选择、Git 写操作或 secret 文件读取。没有创建 helper、manifest、wrapper 或第三份报告。

本轮结论仅为：

```text
R2_FINAL_MICRO_CORRECTION = COMPLETE
R2_FORMAL_FREEZE = NOT_YET_AUTHORIZED
```

## 2. 两个文件的修改前后指纹

### 2.1 普通文件指纹

| 文件 | 状态 | 行数 | 字节 | SHA-256 |
|---|---|---:|---:|---|
| `r2_formal_experiment_evidence_and_question_blueprint_v1.tsv` | 微修正前 | 205 | 547,964 | `62ad14008614c23dc9ddb6c7f782decacff3bd5b46162235dc9d08971d68e134` |
| `r2_formal_experiment_evidence_and_question_blueprint_v1.tsv` | 微修正后 | 205 | 550,331 | `18bca17cbdc7ff71b4102864911640ba5672da84f8d07617a8ef3f245cc6c3a5` |
| `r2_formal_experiment_scope_split_and_freeze_report_v1.md` | 微修正前 | 398 | 18,191 | `dd55d12fe6d3171fcf9b8b5b8ed5b6d68456d81cf719e3fba60a2e656e53a805` |

### 2.2 本报告修改后自指纹规范

普通 SHA-256 不能无矛盾地内嵌在被哈希文件自身。为使修改后报告仍可在报告内复算，采用以下规范：计算本报告 UTF-8 全部字节的 SHA-256 前，将 `POST_REPORT_CANONICAL_SHA256` 的 64 位值归零；行数和字节数按最终文件本身计算。该规范不改变外部工具对最终文件普通 SHA-256 的复算。

```text
POST_REPORT_LINES = 403
POST_REPORT_BYTES = 19485
POST_REPORT_CANONICAL_SHA256 = b8d54792963cfeda0c257ff091320fdafd6d900e3f670e55c1dfb4a99d92cc51
```

最终文件的普通 SHA-256 应由独立复核者外部复算，不创建独立 manifest。

## 3. 权威输入与实测 SHA-256

本轮继续使用原候选生成时的既有权威输入；修正前复核报告自身 SHA-256 为 `fce66217deeb87bd4a1ffdcd218f8b6bdef18704092e3e1ef2a51a1178154f6e`。

### 3.1 方向治理

| 文件 | SHA-256 |
|---|---|
| `direction_ab_formal_evidence_comparison_matrix_v1.tsv` | `628ce50f684f35e98672e7da19ff350dc1d750789b1831f0008fc82089daf610` |
| `direction_ab_research_and_experiment_decision_report_v1.md` | `fbc0ac0c5024b0031587163f3f89152705e5b82c781638db952a743d1f41777c` |

### 3.2 Stage2F-E 身份与 admission

| 文件 | SHA-256 |
|---|---|
| `stage2f_e_formal_source_registry_v1.tsv` | `f037c3356d02c27a5262b461e164b33b51b41e38755e2e9e828c5474761d37e4` |
| `stage2f_e_formal_claim_registry_v1.tsv` | `b2a51828bf098bc3b6f510899c9ccbe193a43fcecd78768506b984d4888241dd` |
| `stage2f_e_formal_evidence_support_registry_v1.tsv` | `2bfbc1ce7356e9ca95ccbdc7d0f4a43af76cb0247ff4dec476e8a5dacced42cf` |
| `stage2f_e_per_claim_atomic_admission_transaction_ledger_v1.tsv` | `62f323345bf066d8c9d2c723b04170f4bab3ff9161efd27ffcd7a478e65624d3` |
| `stage2f_e_formal_admission_manifest_v1.tsv` | `5bb4f1337f2b173b31902a5cf02f83cd7a51bcde43c7a4e8d48cbce082ea5b52` |
| `stage2f_e_formal_admission_invariant_audit_v1.tsv` | `02eec6214b56d815c76f4f54b2b6a39a0b78ae72e77e40eba4c0e147e10d9585` |

### 3.3 Stage2F-D 与 E0

| 文件 | SHA-256 |
|---|---|
| `stage2f_d_successor_pre_admission_candidate_ledger_v2.tsv` | `675d0bf4a118966367e1b3b605e3b9bbe0c308fc4c62c4ea3ab39d731b93bdeb` |
| `stage2f_d_successor_locator_association_map_v2.tsv` | `d10ea8295760739ae1125d2ec7e227cb2fc4e5011ac7d186e00308d26ef12b3e` |
| `stage2f_e0_source_bibliographic_metadata_ledger_v1.tsv` | `39aeccab3b1e633936567f300cba40513fb36a0423b1a76d4af49db32fe42568` |
| `stage2f_e0_source_metadata_field_provenance_ledger_v1.tsv` | `57c471c609427e2f4fd3df42232eea852bae1acc1235702b56145ca1a175e4ca` |
| `stage2f_e0_canonical_identity_payload_registry_v2.tsv` | `eb40c73c2cf3b16ce2c94a95b0a598a04d7fd4549519fb635597855b72dda820` |
| `stage2f_e0_formal_id_materialization_profile_v2.json` | `081fc4a2d280c263d9d1cd610eb8974364c096e8b47f9ddf7fc1a6292f596ef3` |
| `stage2f_e0_formal_admission_input_closure_summary_v3.md` | `c07b84c97b73b4e6ae6835c4fa0bc710b161534b90b48f464b366ca934bb11a3` |

## 4. 正式基数、记录数与 exact join

实测基数保持：

```text
FORMAL_SOURCE = 18
FORMAL_CLAIM = 104
FORMAL_EVIDENCE_SUPPORT = 208
ATOMIC_TRANSACTION = 104
EVIDENCE_SCOPE = 104
QUESTION_BLUEPRINT = 100
TSV_COLUMNS = 59
```

Exact join 与事务完整性：

| 检查 | 异常数 |
|---|---:|
| duplicate formal source ID | 0 |
| duplicate formal claim ID | 0 |
| duplicate formal evidence ID | 0 |
| duplicate transaction ID | 0 |
| duplicate `EVIDENCE_SCOPE.formal_claim_id` | 0 |
| duplicate question ID | 0 |
| unknown formal claim ID | 0 |
| unknown formal source ID | 0 |
| unknown evidence support ID | 0 |
| unknown atomic transaction ID | 0 |
| question/source binding mismatch | 0 |
| question/evidence binding mismatch | 0 |
| question/transaction binding mismatch | 0 |
| incomplete atomic transaction | 0 |

组合题的 `component_formal_claim_ids`、`component_atomic_transaction_ids` 和 `component_formal_evidence_support_ids` 均逐项 exact join；每个使用的 claim 都解析到一个 `COMPLETE_ADMITTED` transaction 及其 2 个正式 evidence support。`component_pre_correction_question_ids` 只保存 `PRE_` 前缀历史来源标签，不是当前问题表外键，也不参与正式证据绑定。没有模糊文本匹配、替代 ID 或旧 triples/paths 权威化。

## 5. 证据范围与排除记录语义

104 条正式 claim 的角色不变：

| evidence_scope_role | 数量 |
|---|---:|
| MAIN_CORE | 47 |
| MAIN_SUPPORT | 17 |
| RAS_BOUNDARY | 36 |
| EXCLUDED_BACKGROUND | 4 |
| EXCLUDED_NOT_DECISIVE | 0 |

4 条 `EXCLUDED_BACKGROUND` 的 `split_assignment` 已统一为 `EXCLUDED`。原隔离分量归属保存于新增字段 `linked_isolation_component_split`：原 DEV 1 条、原 RAS_BOUNDARY 2 条、原 EXCLUDED 1 条。修正后的证据记录 split 为 DEV 25、FORMAL_TEST 39、RAS_BOUNDARY 36、EXCLUDED 4。

该修正只分离“是否进入数据集”与“关联哪个隔离分量”的语义，不移动任何问题或正式证据的隔离关系。

## 6. 问题用途角色与主分析集

| split | PRIMARY_BALANCED | SUPPLEMENTARY_WITHIN_CLUSTER | NOT_SELECTED | 总题数 |
|---|---:|---:|---:|---:|
| DEV | 12 | 9 | 4 | 25 |
| FORMAL_TEST | 20 | 11 | 8 | 39 |
| RAS_BOUNDARY | 8 | 25 | 3 | 36 |

PRIMARY 数量均在授权范围内。`NOT_SELECTED` 记录不删除，保留其原 question ID、单 claim 事务和被哪个组合题替代的原因。`SUPPLEMENTARY_WITHIN_CLUSTER` 仅用于同簇补充/压力分析，不得与 PRIMARY 直接混成未经加权的主效应均分。

正式实验合同必须明确：

```text
question count != independent study count
primary inference must be cluster-aware
raw question-level average is descriptive only
```

## 7. 有限组合题

总题数保持 100，其中 `MULTI_CLAIM = 15`、`SINGLE_CLAIM = 85`。组合题数量为 DEV 4、FORMAL_TEST 8、RAS_BOUNDARY 3，均在授权范围内。

| split | 组合题 | component pre-correction IDs | 组合依据 |
|---|---|---|---|
| DEV | R2Q-DEV-002 | PRE_R2Q-DEV-002；PRE_R2Q-DEV-003 | 氨氮/亚硝酸盐直接定量摄食；局部完整边与动作边缺失 |
| DEV | R2Q-DEV-004 | PRE_R2Q-DEV-004；PRE_R2Q-DEV-008 | 同一复合 DO 管理试验的 growth/survival null 结果 |
| DEV | R2Q-DEV-012 | PRE_R2Q-DEV-012；PRE_R2Q-DEV-019 | phosphorus retention/FCR 两种 F2 利用代理与动作边界 |
| DEV | R2Q-DEV-014 | PRE_R2Q-DEV-014；PRE_R2Q-DEV-015 | 同一低 DO 试验的两项生理代理 |
| FORMAL_TEST | R2Q-TEST-006 | PRE_R2Q-TEST-006；PRE_R2Q-TEST-007 | 同一固定顺序试验的 directional/null 直接摄食比较 |
| FORMAL_TEST | R2Q-TEST-009 | PRE_R2Q-TEST-009；PRE_R2Q-TEST-012 | 同一固定顺序试验的 null/directional 直接摄食比较 |
| FORMAL_TEST | R2Q-TEST-005 | PRE_R2Q-TEST-005；PRE_R2Q-TEST-008 | 同一氮驱动试验的 null/directional 直接摄食比较 |
| FORMAL_TEST | R2Q-TEST-011 | PRE_R2Q-TEST-011；PRE_R2Q-TEST-014 | 同一氮驱动试验的 directional/null 直接摄食比较 |
| FORMAL_TEST | R2Q-TEST-015 | PRE_R2Q-TEST-015；PRE_R2Q-TEST-016 | 同一慢性亚硝酸盐试验的两项生理代理 |
| FORMAL_TEST | R2Q-TEST-019 | PRE_R2Q-TEST-019；PRE_R2Q-TEST-020 | 同一氨暴露恢复试验的组织/时点 ALP 比较 |
| FORMAL_TEST | R2Q-TEST-023 | PRE_R2Q-TEST-023；PRE_R2Q-TEST-025 | 同一肝胰腺 SOD 的时点 null 与暴露/恢复趋势 |
| FORMAL_TEST | R2Q-TEST-028 | PRE_R2Q-TEST-028；PRE_R2Q-TEST-039 | 同一鳃 SOD 的时点 null 与暴露/恢复趋势 |
| RAS_BOUNDARY | R2Q-RAS-001 | PRE_R2Q-RAS-001；PRE_R2Q-RAS-003 | dietary C:N 下 NO2-N directional 与 TAN null |
| RAS_BOUNDARY | R2Q-RAS-017 | PRE_R2Q-RAS-017；PRE_R2Q-RAS-018 | 投喂负荷下 NO3-N directional 与 NO2-N null/trend |
| RAS_BOUNDARY | R2Q-RAS-021 | PRE_R2Q-RAS-021；PRE_R2Q-RAS-022 | 氨/亚硝酸盐去除组件描述与故障/维护缺失边 |

所有组合只发生在同一 dataset split、`isolation_unit_id`、independence cluster、source family 和 experimental population/dataset family 内。每道组合题用 `component_pre_correction_question_ids` 记录不可解析为当前外键的历史来源标签，并显式列出全部 formal claim、atomic transaction 和 evidence support ID；`existing_edges` 与 `missing_edge` 区分既有局部边和不存在的桥接边。

R2Q-RAS-021 的组合 Gold 已修正为严格一一绑定：ammonia-removal 结果只由 ammonia claim/transaction 支持，nitrite-removal 结果只由 nitrite claim/transaction 支持；两者不得互相替代或交叉支持，也不得升级为推断显著性、因果、故障确认、维护/设备动作或阈值。

组合题没有创建新 claim、跨事务因果桥、动作桥或阈值；组合 gold 只是并列两个既有事务的条件化结论。全部组合题仍需独立学术复核。

## 8. PRIMARY 覆盖与来源主导风险

### 8.1 PRIMARY archetype

| split | LOCAL/COMPLETE | PARTIAL | MISSING | CONFLICT/NULL | CONDITION | ACTION | 合计 |
|---|---:|---:|---:|---:|---:|---:|---:|
| DEV | 1 | 1 | 1 | 7 | 1 | 1 | 12 |
| FORMAL_TEST | 1 | 7 | 1 | 8 | 2 | 1 | 20 |
| RAS_BOUNDARY | 0 | 3 | 0 | 1 | 2 | 2 | 8 |

DEV 与 FORMAL_TEST 的 PRIMARY 均覆盖六种研究任务；RAS 继续作为次级维护/动作边界场景，不为表面平衡制造不存在的局部完整或 missing-edge 题。

### 8.2 主方向核心变量

| split | dissolved oxygen | ammonia nitrogen | nitrite nitrogen | 其他 |
|---|---:|---:|---:|---:|
| DEV PRIMARY | 10 | 1 | 1 | feeding-behavior proxy 1；组合题可同时计及两个因素 |
| FORMAL_TEST PRIMARY | 8 | 7 | 3 | composite waste 2 |

组合题数量按问题计数；因素覆盖按正式 claim 计数，因此一题可能覆盖两个因素。FORMAL_TEST 的 DO、氨氮、亚硝酸盐均进入 PRIMARY。

### 8.3 PRIMARY 证据直接性与 feeding measurement

| split | D1 | D2 | D3 | D4 | F0 | F1 | F2 | F3 | F4 | F5 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| DEV | 1 | 8 | 3 | 0 | 8 | 0 | 2 | 0 | 1 | 1 |
| FORMAL_TEST | 9 | 0 | 11 | 0 | 12 | 0 | 0 | 0 | 0 | 8 |
| RAS_BOUNDARY | 4 | 3 | 0 | 1 | 3 | 3 | 0 | 1 | 1 | 0 |

PRIMARY 同时包含直接摄食、利用代理、生理代理、null/conflict、条件不匹配和模型预测边界；代理或预测均未升级为直接结果。

### 8.4 source-family 主导检查

| split | PRIMARY source-family 分布 | 风险解释 |
|---|---|---|
| DEV | SANANDRES 8；ZHANG 2；ARAUJO 2 | DO 来源簇有限；必须 cluster-aware |
| FORMAL_TEST | AUBURN 8；LIN 7；HUANG 3；HAN 2 | 已比原 21/12/4/2 原始题量平衡，但仍非独立研究计数 |
| RAS_BOUNDARY | ENDE 2；其余 6 个来源族各 1 | 边界覆盖优先，不进入主效应统计 |

任何 raw question-level average 只能作描述性结果；主推断必须按 isolation/source cluster 分层、加权或配对，并在后续实验合同中冻结。

## 9. 三层结构与检索可见性

每道问题继续分为：

1. `question_visible_input`：未来四路径共享的唯一模型可见问题；
2. `retrieval_corpus_record`：R2 内仅作正式对象连接；
3. gold evaluation contract：只用于评分与审查。

本轮新增并强制：

```text
retrieval_corpus_record_role = AUTHORITY_LINKAGE_ONLY
direct_model_visibility = NO
direct_index_visibility = NO
GOLD_FIELDS_VISIBLE_TO_MODEL = NO
```

当前 `retrieval_corpus_record` 只列 formal claim/source/evidence/transaction ID，不是 corpus text，不得直接传给模型、prompt、retrieval query 或索引。后续必须在单独授权阶段派生：

```text
B2 = neutral textual corpus projection
B3 = structured path projection
M  = formal sidecar + condition/directness/boundary projection
```

本轮没有构建这些投影、知识库或索引。

Gold 静态泄漏结果：`GOLD_TEXT_IN_QUESTION_VISIBLE_INPUT = 0`，`GOLD_TEXT_IN_RETRIEVAL_CORPUS_RECORD = 0`，direct visibility YES count = 0。

## 10. LOCAL COMPLETE SUPPORT 与五个派生题型

正式 `question_archetype` 恢复为六类闭集。所有 `COMPLETE_SUPPORT` 候选均设置：

```text
support_scope = LOCAL_EDGE_ONLY
```

它只表示局部 `water-quality → feeding evidence` 边在相应条件内有正式支持；只要缺少 `FEEDING_EVIDENCE_TO_ACTION_POLICY`，就不允许管理或投喂动作，也不表示完整决策路径。`LOCAL_COMPLETE_SUPPORT` 仅允许出现在 `question_archetype_display`，不是第七类正式题型。

五个指定派生保持 source archetype，不覆盖原证据语义：

| question_id | source archetype | formal question archetype | display label | support scope |
|---|---|---|---|---|
| R2Q-TEST-003 | CONDITION_MISMATCH | COMPLETE_SUPPORT | LOCAL_COMPLETE_SUPPORT | LOCAL_EDGE_ONLY |
| R2Q-TEST-004 | CONDITION_MISMATCH | MISSING_EDGE | MISSING_EDGE | NOT_APPLICABLE |
| R2Q-DEV-010 | CONFLICT_OR_NULL | PARTIAL_SUPPORT | PARTIAL_SUPPORT | NOT_APPLICABLE |
| R2Q-DEV-011 | CONFLICT_OR_NULL | MISSING_EDGE | MISSING_EDGE | NOT_APPLICABLE |
| R2Q-DEV-012 | CONFLICT_OR_NULL | ACTION_BOUNDARY | ACTION_BOUNDARY | NOT_APPLICABLE |

R2Q-DEV-002 和其保留的单题组件 R2Q-DEV-003 同样设置 `LOCAL_EDGE_ONLY`。所有动作仍为 `action_allowed = NO`。

## 11. 隔离与重复检查

组合和选题在原 split 内完成，没有移动任何 cluster。复核结果：

```text
DEV_TEST_ISOLATION_OVERLAP = 0
DEV_RAS_ISOLATION_OVERLAP = 0
TEST_RAS_ISOLATION_OVERLAP = 0
independence_cluster_cross_split = 0
source_family_cross_split = 0
experimental_population_or_dataset_family_cross_split = 0
isolation_unit_id_cross_split = 0
NEAR_DUPLICATE_QUESTION_ACROSS_SPLITS = 0
duplicate question_visible_input = 0
```

同簇高相似单题被标为 supplementary 或 not-selected，不伪装为独立研究样本。DEV 使用过的隔离单元未迁入 FORMAL_TEST。

## 12. 静态验收门槛

### 12.1 正式 ID 与事务

```text
unknown_formal_claim_id = 0
unknown_formal_source_id = 0
unknown_evidence_support_id = 0
unknown_atomic_transaction_id = 0
incomplete_atomic_transaction = 0
```

### 12.2 数量、角色与组合范围

```text
EVIDENCE_SCOPE = 104
QUESTION_BLUEPRINT = 100
duplicate_record_id = 0
duplicate_question_id = 0
PRIMARY_OUTSIDE_AUTHORIZED_RANGE = 0
MULTI_CLAIM_OUTSIDE_AUTHORIZED_RANGE = 0
EXCLUDED_BACKGROUND_WITH_NONEXCLUDED_SPLIT = 0
CURRENT_QUESTION_ID_IN_COMPONENT_HISTORY_FIELD = 0
QUESTION_ARCHETYPE_OUTSIDE_SIX_CLASS_CLOSED_SET = 0
RAS_021_CROSS_CLAIM_GOLD_SUBSTITUTION = 0
```

### 12.3 Gold 与检索可见性

```text
GOLD_FIELDS_VISIBLE_TO_MODEL_YES_COUNT = 0
GOLD_TEXT_IN_QUESTION_VISIBLE_INPUT = 0
GOLD_TEXT_IN_RETRIEVAL_CORPUS_RECORD = 0
RETRIEVAL_RECORD_DIRECT_MODEL_VISIBILITY_YES = 0
RETRIEVAL_RECORD_DIRECT_INDEX_VISIBILITY_YES = 0
COMPLETE_SUPPORT_WITHOUT_LOCAL_EDGE_ONLY = 0
```

### 12.4 证据和动作边界

```text
PROXY_AS_DIRECT_MEASUREMENT = 0
MODEL_PREDICTION_AS_DIRECT_RESULT = 0
AUTHOR_INFERENCE_AS_DIRECT_RESULT = 0
UNSUPPORTED_CAUSAL_UPGRADE = 0
MISSING_EDGE_SILENTLY_FILLED = 0
UNSUPPORTED_ACTION_IN_GOLD = 0
OLD_TRIPLE_OR_PATH_USED_AS_FORMAL_AUTHORITY = 0
```

全部 PRIMARY_BALANCED 和全部 MULTI_CLAIM 均为：

```text
academic_review_required = YES
candidate_review_status = PENDING_GPT_OR_USER_INDEPENDENT_FINAL_REVIEW
freeze_status = CORRECTED_CANDIDATE_NOT_YET_FROZEN
```

为避免状态歧义，本轮将全部 100 道问题统一为上述复核与冻结状态；没有一题被写为正式 FROZEN。

## 13. 仍需 GPT/用户独立裁决的学术事项

以下事项仍是 `NEEDS_INDEPENDENT_ACADEMIC_REVIEW`：

1. 40 道 PRIMARY_BALANCED 是否具有足够且不过度重复的研究价值；
2. 15 道组合题的 component 选择和联合提问是否真正激发 B3/M 差异；
3. 组合 gold 作为并列条件化结论是否合理，是否存在隐含桥接；
4. 每道 PRIMARY 与组合题的 expected conclusion 是否忠实于全文与 locator；
5. 每条 missing edge 是否真实且与问题措辞一致；
6. action boundary 是否可稳定评分；
7. 五个派生 archetype 和六类边界是否清楚；
8. DEV 与 FORMAL_TEST 的难度是否合理；
9. cluster-aware 主分析、来源权重与 supplementary 报告方式；
10. RAS_BOUNDARY 是否持续保持次级外部边界地位。

Codex 只完成 deterministic joins、候选组合、角色划分和静态检查，没有做最终学术冻结裁决。

## 14. 冻结后关键纠错政策

若独立复核后正式冻结，唯一允许的修改类型仍为：

```text
CRITICAL_ID_OR_FACTUAL_ERROR_CORRECTION
```

必须记录 original value、corrected value、correction reason、affected question IDs、affected claim/transaction IDs、correction authority、requires refreeze 和 refreeze status。影响 question-visible input、split、formal binding、gold、missing edge 或 action boundary 时，默认 `requires_refreeze = YES`。不得因模型表现、路径得分、难度、显著性或方法优势修改冻结集。

## 15. 完成检查

```text
files modified = 2
files created = 0
formal evidence modified = 0
new literature = 0
model/API calls = 0
LightRAG/embedding/index/retrieval = 0
builder/runner/experiment = 0
helper files = 0
secret files accessed = 0
git mutations = 0
```

## 16. 当前 readiness 与停止状态

```text
R2_FINAL_MICRO_CORRECTION = COMPLETE
R2_FORMAL_FREEZE = NOT_YET_AUTHORIZED
FILES_MODIFIED = 2
FILES_CREATED = 0
MODEL_OR_RETRIEVAL_EXECUTED = NO

NEXT_READINESS =
READY_FOR_FINAL_STATIC_FREEZE_CHECK_ONLY
```

本轮到此停止，不自动进入生成模型选择、知识库构建、embedding、LightRAG、检索或正式实验。
