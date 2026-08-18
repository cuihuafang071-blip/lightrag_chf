# LightRAG Stage C0 protocol structural closure correction v2

## 0. 阶段、范围、效力与优先级

- 当前阶段：`LightRAG_stage_C0_protocol_structural_closure_correction_v2_only`。
- 本文件仅修正 Stage C0 v1 的结构性矛盾：规范 provenance 依赖图、source/excerpt 跨批次顺序、lineage 定义、rights 状态映射和下一阶段门控。
- 本文件不修改或替换 v1 字节。凡本文件明确 supersede 的 v1 条款，以本文件为准；其他 v1 条款全部原样继承。
- 本文件不作 U01–U15 中任何用户未批准的研究选择。v1 中所有推荐仍只是推荐，不能解释为批准。
- 本文件不进入 Stage C1，不创建 candidate/source/excerpt/claim/triple/path/question/package/split/KB 或执行工件，不读取来源或 PDF 正文，不执行任何代码、模型、检索、生成或实验。
- `domain_expert_available=false`、`domain_truth_validity=UNKNOWN` 以及 v1 的全部非专家、研究范围、配额与 no-execution 边界不变。

## 1. 冻结身份表与 entry gate

唯一 correction v2 输出路径在首次写入前不存在。主输入的 raw SHA-256 与 normalized self SHA-256 均精确匹配；主输入 Section 1 列出的十项冻结输入也全部精确匹配。

| 冻结输入 | 精确路径 | 要求值与实测 SHA-256 | Gate |
|---|---|---|---|
| Stage C0 protocol v1 raw | `results_v3/min_exec_v1/min_exec_v1_stage_C0_source_admission_scope_vocabulary_quota_and_provenance_protocol_design_v1.md` | `f544381cb765d50b49733583f898a867d5aac73999a56496f9654324aa94a1f6` | MATCH |
| Stage C0 protocol v1 normalized self | 同上；按 v1 Section 13 的归一化规则 | `cc128b784ef9cae6ac502d95e4ac23096a423aa0e379e314996c740527562abf` | MATCH |
| Correction v3 | `results_v3/min_exec_v1/min_exec_v1_stage_B_dataset_knowledge_base_audit_and_extension_design_correction_v3.md` | `9a61b8d226e6cc7bad5a2844c6236fdab4d1ff8ae6c366ecbd81802b6ee6c103` | MATCH |
| Correction v2 | `results_v3/min_exec_v1/min_exec_v1_stage_B_dataset_knowledge_base_audit_and_extension_design_correction_v2.md` | `869233a89c4655b5d7b3179de0db05b85d4527231f9716f93e606039e89a5c89` | MATCH |
| Stage B v1 | `results_v3/min_exec_v1/min_exec_v1_stage_B_dataset_knowledge_base_audit_and_extension_design_v1.md` | `58d019e6ec097bed7a640b25b056103aa20247e9b24c7206400e8ce3fe18183b` | MATCH |
| Stage A decision | `results_v3/min_exec_v1/min_exec_v1_project_rebaseline_stage_A_infrastructure_blocked_branch_decision_v1.md` | `8a19682453096c2eb4519fa87221c1a78d0cb73d960d15c685b5dec29ae58bb1` | MATCH |
| rebaseline report | `results_v3/min_exec_v1/min_exec_v1_project_rebaseline_state_inventory_and_master_experimental_roadmap_v1.md` | `bd5114bb450956b9a5e33b3ba6a5a25da8faa2b69a7738b6b2ada0f9c2727446` | MATCH |
| triples v3, K05 | `aquaculture_triples_v3.tsv` | `17ec4c418d6be4b2454d378dbd6f8beb9882a366def88fbe8c4bc611517b7644` | MATCH |
| paths v3, K09 | `aquaculture_reasoning_paths_v3.md` | `718934c94db880f80bae9b70543fa249d4a7ebd0d9808a6190ea2e6094700a69` | MATCH |
| source registry, K14 | `references_v3/source_registry.tsv` | `eed52fd2cd7b67b58cd0bfd961601e7500a9f777b1e8888560fcc3d79ca98fea` | MATCH |
| frozen30, D09 | `results_v3/final_min030_stage_result/aquaculture_questions_v3_full_frozen_manifest_runner_compatible.tsv` | `6ccd9701c98a2e4ce49b20b477affabf0f97ceb9d53811a9889bab6a70f3f565` | MATCH |
| hold7, D10 | `results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv` | `0bf7c8358238d4395c1ff257c9b80a9d39a8e50d0be8e51fd374fb92351811bf` | MATCH |

任一冻结身份后续不匹配时立即使用：

`LightRAG_stage_C0_protocol_structural_closure_correction_v2_failed_stop`

## 2. v1 被 supersede 的精确条款

| v1 位置 | 被 supersede 的内容 | correction v2 处置 |
|---|---|---|
| Section 6 开头规范链 | `source → excerpt/claim → triple → path → question → required evidence → gold boundary → split → execution artifact` | 替换为 Section 3 的两支汇合 DAG；新增 `question_core` 与 `question_package`，禁止 question、required evidence、gold boundary 互为 parent |
| Section 6.1 “每一层都必须包含 parent_ids”及 final eligibility 表述 | 未区分规范依赖、下游回指、查询绑定和派生缓存 | 由 Section 3.2–3.6 替换；`parent_ids` 只表达无环规范依赖，其他引用必须使用 `binding_reference_ids` 或独立反向索引 |
| Section 6.2 的 question、required evidence、gold boundary 三行 | question 以 required evidence/gold boundary 为 parent，而 required evidence 又以 question 为 parent，gold boundary 再以二者为 parent，形成规范环 | 由 `question_core → required_evidence_manifest → gold_boundary → question_package` 的单向汇合结构替换 |
| Section 6.2 split 与 execution artifact 两行 | 缺少 `question_package` 的唯一封存节点，split 直接依赖 question | 由 Section 3.3 与 3.4 替换 |
| Section 6.3 parent、hash、final eligibility 条款 | 未显式给出拓扑封存次序，也未区分 authority 字段和方便查询字段 | 由 Section 3.5–3.7 替换 |
| Section 6.4 撤回传播 | 传播对象仍沿用有环 question/required evidence/gold boundary 结构；反向索引未定义为独立 append-only manifest | 由 Section 7 全部替换 |
| Section 2.3 `candidate→admitted`、`admitted→sealed` 两行 | 准入需要 excerpt，但 excerpt 的 final 条件又要求 source sealed；`dependency_index_sha256` 还可能诱使增加下游实体时修改 sealed source | 由 Section 4 的三批顺序、状态视图和 witness/binding 规则替换 |
| Section 2.4 “每个 source 版本至少包含”中的原文证据字段 | 把 excerpt 内容字段放入 source 最小记录，导致 candidate source 似乎必须先有 excerpt | candidate source 最小字段与 excerpt 独立记录，见 Section 4.1–4.3 |
| Section 2.5 “精确 locator 与原文摘录存在”及“来源、摘录及下游依赖 raw SHA 可闭合” | 准入 gate 与下游依赖闭合混在 source 自身 seal 中 | source admission/seal 仅依赖已存在的 verified excerpt witness 与准入 checklist；下游闭合由 DAG、package/split manifest 和独立反向索引负责 |
| Section 8.1 `lineage_group_id` 定义“共同历史来源或派生链” | “共同历史来源”可能把仅共享 source/evidence 的问题误连成 lineage 硬组 | 由 Section 5 的直接派生谱系定义替换；共享证据本身不是 lineage |
| Section 2.4 rights 枚举与 Section 2.5 rights 完整 gate | 有状态名但没有各行为的确定性许可映射 | 由 Section 6 的 fail-closed rights 矩阵替换 |
| Section 9.1–9.3 一般单 mutation surface 批次规则 | 未关闭 source candidate、excerpt verification、source admission/sealing 的跨批次先后关系 | 由 Section 4.4 的三批顺序补充并在冲突处优先 |
| Section 10 末句及 Section 11 的下一阶段建议 | v1 独立审查后可直接建议 C1 plan，未把 U01–U11 用户批准记录和 Stage C0 decision-freeze 设为前置 gate | 由 Section 8 替换；下一动作先是用户决策与 Stage C0 decision-freeze，不能直接进入 C1 |

v1 的 U01–U15 内容、当前状态、配额、scope vocabulary、source tier 推荐、数据起草限制、exposure 字段、批次审计模板及其他不冲突条款保持不变。

## 3. 无环 provenance 规范

### 3.1 冻结 DAG

规范依赖图冻结为：

```text
source
  └──> excerpt
         └──> claim
                ├──> triple
                └──> path
                     ^
                     └── triple(s) may also be parents of path

question_core
  └──> required_evidence_manifest

question_core + required_evidence_manifest
  └──> gold_boundary

question_core + required_evidence_manifest + gold_boundary
  └──> question_package

question_package + isolation_manifest + exposure_manifest
  └──> split_assignment

sealed split_assignment + sealed question_package + sealed KB
+ sealed method + sealed model + sealed execution_contract
  └──> execution_artifact
```

required evidence manifest 还必须以其列为 required 的 exact source/excerpt/claim/triple/path 版本作为规范 parents；这只是 evidence 分支汇入 manifest 的入边，不产生任何回边。path 可直接以 claim 为 parent，或以 triple(s) 为 parent；若使用 triple(s)，其 claim/source lineage 已通过 triple 的 ancestors 闭合。

### 3.2 `parent_ids`、binding 与反向索引

1. `parent_ids` 只能列出当前节点在规范构造、hash closure、final eligibility 和撤回传播上依赖的更早拓扑节点；每个 parent 必须带精确 ID、版本、raw SHA 和 entity type。
2. parent edge 必须满足 `parent.topological_rank < child.topological_rank`。任何等 rank 或向前层回指都是 schema failure。
3. 为方便查询、展示、审计 witness、状态查找或从上游定位下游而保存的非规范引用必须写入 `binding_reference_ids`，并注明 `binding_role`；它不改变 parent gate，不得用于绕过或制造 parent 依赖。
4. 下游回指不得写入上游实体的 `parent_ids`。上游到下游的查询只能通过独立反向依赖索引完成。
5. `supersedes_entity_id` 是版本谱系字段，不是规范 parent；版本链单独检查无环，不能用来替代 DAG parent。
6. question_core、required_evidence_manifest、gold_boundary 之间禁止互为 parent：
   - question_core 不得以 required evidence、gold boundary 或 question_package 为 parent；
   - required_evidence_manifest 不得以 gold boundary 或 question_package 为 parent；
   - gold_boundary 不得以 question_package 为 parent；
   - question_package 不得被任何上述上游节点回指为 parent。

### 3.3 节点、rank、parents、状态与 final 条件

| Rank | 节点与唯一 ID | 规范 `parent_ids` | 允许状态 | final 条件摘要 |
|---:|---|---|---|---|
| 10 | source `SV4_####@v#` | 无 | v1 source 状态机；状态由 append-only transition ledger 解析 | current state=`sealed`；rights、type、scope、version、retraction/correction 与 admission gate 全通过 |
| 20 | excerpt `EV4_######@v#` | exact source record ID/version/hash | `candidate_draft|researcher_verified_against_source|sealed|rejected|withdrawn` | excerpt 已研究者核验；其 parent source current state sealed；locator/hash/rights 全通过 |
| 30 | claim `CV4_######@v#` | exact excerpt；可附 exact source ancestor 作冗余 binding 但不得重复作不同语义 parent | v1 非专家状态 | parent excerpt final eligible；polarity/modality/scope/entailment 已核验 |
| 40 | triple `TV4_####@v#` | exact claim；可有多个 claim parents | v1 非专家 triple 状态 | 所有 claim parents sealed/final eligible；关系、范围与 hash 闭合 |
| 50 | path `PV4_###@v#` | exact claim(s) 或 ordered triple(s)；路径模式必须固定 | v1 非专家 path 状态 | `fully_supported=true`；每条 parent edge sealed/final eligible；顺序闭合 |
| 15 | question_core `QCV4_####@v#` | 无 evidence/gold/package parent；模板或修订谱系只写 lineage 字段 | `candidate_draft|schema_checked|scope_checked|sealed|rejected|withdrawn` | 仅表示题干、场景与 scope 核心已封存；单独永远不能进入 final 执行 |
| 60 | required evidence manifest `REV4_####@v#` | exact question_core + 全部 required source/excerpt/claim/triple/path 节点 | `candidate_draft|evidence_mapping_checked|sealed|withdrawn` | parents 全 sealed/final eligible；required role/directness/scope/hash 全冻结 |
| 70 | gold boundary `GBV4_####@v#` | exact question_core + exact required evidence manifest | v1 gold-boundary 非专家状态 | 研究者逐项对照 sealed evidence；允许/禁止主张、handoff、缺失/冲突边界已 seal；不是领域 gold |
| 80 | question_package `QPKV4_####@v#` | exact question_core + exact required evidence manifest + exact gold boundary | `candidate|package_checked|leakage_checked|sealed|rejected|withdrawn|invalidated` | 三个 parents exact-version/hash 一致且 sealed；package hash、范围、source resolvability 与安全边界闭合 |
| 85 | isolation manifest `IMV4_####@v#` | sealed question packages 及四类硬隔离组的 exact manifests | `candidate|constraint_checked|sealed|invalidated` | lineage/scenario/near-duplicate/paraphrase 边完整且 hash 冻结 |
| 85 | exposure manifest `EMV4_####@v#` | sealed question packages 与 evidence cluster/source exposure records | `candidate|exposure_checked|sealed|invalidated` | v1 Section 8.3/8.4 布尔值、逐 cluster 细节与 UNKNOWN 规则闭合 |
| 90 | split assignment `SPV4_####@v#` | exact sealed question_package(s) + isolation manifest + exposure manifest | `candidate|constraint_checked|sealed|invalidated` | 80/40/80、8/4/8、pond/RAS、hard isolation、final 80/80 source resolvability 全通过 |
| 100 | execution artifact `XAV4_<run>_<unit>@v#` | exact sealed split + question_package + KB + method + model + execution contract | `scheduled|completed|failed|quarantined|invalidated` | 仅未来授权执行可产生；全部 parents 有效且 exact hash 匹配才可进入推断 |

rank 15 的 question_core 可在 evidence 分支构造前独立封存，但只有 rank 80 的 question_package 才是 split 与执行可消费的问题单位。

### 3.4 `question_package` 冻结字段

每个 question package 至少具有：

- `question_package_id=QPKV4_####@v#`、`schema_version`、`package_version`；
- exact-version/hash `question_core_parent_id`、`required_evidence_manifest_parent_id`、`gold_boundary_parent_id`；
- `parent_manifest_sha256`、`package_raw_sha256`、`package_normalized_sha256`；
- `status`、`created_by`、`researcher_verifier_id`、`independent_reviewer_id`、时间字段；
- `source_resolvable_status`、`scope_intersection_status`、`safety_boundary_status`、`provenance_closure_status`、`withdrawal_status`；
- 四类 hard-isolation IDs 作为本 package 的字段；这些组的完整集合与跨题关系由 isolation manifest 管理；
- v1 的 required-evidence exposure/source exposure 汇总仅作绑定字段，authority 在 exposure manifest；
- `final_eligible` 派生结果、派生规则版本与派生时间；
- `change_reason_code`、`supersedes_entity_id`、`withdrawal_event_ids`、`audit_manifest_id`。

question package 的 final 条件必须同时满足：三个规范 parents 均 sealed 且 current；parent ID/version/hash 精确一致；required evidence 全部 source-resolvable；scope 交集非空；gold boundary 与 required evidence manifest 一致；安全边界、非专家状态和 rights gate 通过；无撤回/quarantine；package raw SHA 与 manifest 闭合。任一失败时 `final_eligible=false`。

### 3.5 精确拓扑封存顺序

规范实体的封存顺序固定如下；同 rank 可并行但不得越级：

1. source current state 解析为 sealed；
2. excerpt effective seal；
3. claim seal；
4. triple seal；
5. path seal（仅需 triple/claim 的已选固定模式）；
6. question_core seal；question_core 可更早完成，但在此点前必须存在；
7. required_evidence_manifest seal；
8. gold_boundary seal；
9. question_package seal；
10. isolation manifest 与 exposure manifest seal；
11. split_assignment seal；
12. KB、method、model、execution contract 在各自未来授权阶段独立 seal；
13. execution_artifact 仅在所有 exact parents sealed 后才可调度和创建。

source admission 的程序性 excerpt witness 发生在 source seal 之前，但它是 Section 4 的状态转换 witness，不是 source 的规范 parent。只有 source sealed 后另行创建、且以 sealed source snapshot 为规范 parent 的新 excerpt seal version，才能获得有效的 rank-20 seal；旧 candidate/admitted-source-bound verified excerpt 保持非 final，因此规范 DAG 与操作顺序均无环。

### 3.6 hash 与 `final_eligible` 闭合

- 每个节点的 canonical hash 输入为：自身规范化内容、schema/entity version，以及按稳定顺序排列的 `parent_id@version:parent_raw_sha256`。`binding_reference_ids` 和反向索引不进入 parent closure；如需审计，可在独立 audit hash 中承诺。
- `final_eligible` 必须由当前节点 gate 与所有规范 ancestors 的 current/sealed/not-withdrawn/hash-match 状态递归派生。不得在实体 bytes 中作为可任意编辑的权威布尔值；若缓存，必须标 `derived_cache_non_authoritative=true` 并带规则版本。
- `question_core.final_eligible` 固定为 false-for-execution；只有 sealed question_package 可以成为 split parent。
- 任一 parent hash、版本、状态或 rights 变化，child 的有效性视图立即为 false，直到另行授权新版本重新封存；不得原地改写 child。
- DAG closure manifest 必须记录 topological order、每条 edge、parent hashes、root hashes、leaf hash、规则版本和完整性结果。

### 3.7 独立 append-only 反向依赖索引

反向依赖索引不是 source、excerpt 或其他实体的内嵌字段。它必须作为独立、版本化、append-only manifest 管理，例如 `RDIMV4_####@v#`，至少包含：

- `index_version`、`corpus_id@version`、可选 `split_id@version`；
- 每条 `parent_id@version:hash → child_id@version:hash` 的规范 edge；
- edge type、child topological rank、首次出现事件、撤销/失效事件；
- covered entity types、coverage boundary、previous_index_version、created_at/by、raw SHA；
- completeness status 与 `UNKNOWN` fail-closed 规则。

新增下游实体只追加新 index version/segment，不修改 sealed source 或任何上游实体字节。split seal 时必须绑定一个覆盖当前 corpus 全体规范 edge 的完整 index 版本；撤回时必须使用与当前 corpus/split 精确绑定的该版本或其经验证的 append-only 后继版本。

## 4. source/excerpt 准入顺序闭合

### 4.1 candidate source 的最小要求

candidate source 只需：唯一 candidate source ID/version；最小书目身份（题名、作者/机构、年份如可得、候选类型）；发现渠道；初步可访问性；candidate 创建者/时间；candidate reason；record raw SHA。此时 DOI、正式链接、rights、版本、scope、撤稿/更正、excerpt、locator 和 parseability 可为 `UNKNOWN` 或 pending，但缺失项必须显式列入 gate checklist。

candidate source 不要求已有 excerpt，更不要求 sealed excerpt。candidate 状态永远 `final_eligible=false`，不得成为 final required evidence。

### 4.2 excerpt 与 source 的绑定

- excerpt 可绑定 exact candidate 或 admitted source record ID/version/raw SHA；其规范 parent 是该 exact source record。
- source 尚未 sealed 时，excerpt 最高只能达到 `researcher_verified_against_source`，`final_eligible=false`，不得进入 final required evidence。
- excerpt verification 必须记录原语言摘录、精确 locator、excerpt raw/normalized SHA、研究者 ID/时间、rights basis、差异/脚注/表图依赖和 source binding。
- source 后续状态变为 admitted/sealed，不修改已核验 excerpt 的原始字节。第三批创建新的不可变 admitted/sealed source snapshot/version 与 append-only transition event；旧 candidate source record 保持原样，版本关系只通过 `supersedes_entity_id` 表示。
- candidate/admitted-source-bound 的旧 verified excerpt 永远保持 `final_eligible=false`。source sealed 后，必须在另行授权的 excerpt sealing batch 中创建新的 excerpt seal manifest/version，以 sealed source snapshot 为规范 parent，并以旧 verified excerpt 作为 `binding_reference_ids` 中的 verification witness；不得原地改写旧 excerpt。只有该新版本可按 DAG 派生 final eligibility。

### 4.3 source admitted 与 sealed gate

source 从 candidate 转为 admitted 前必须已有至少一个研究者核验的 excerpt 与精确 locator，且下列项目已完成：正式身份/版本、source type、rights 状态、scope、语言/年代、可解析性、撤稿/更正/替代检查、evidence role、研究者 admission checklist。excerpt witness 以 `binding_reference_ids` 精确绑定 ID/version/hash；它是状态转换 witness，不是 source 的 DAG parent。

source 从 admitted 转为 sealed 前必须：全部 admission gate 无 UNKNOWN 阻断项；新的 admitted/sealed source snapshot 与 append-only admission/seal events hash 完整；至少一个 verified excerpt witness 有效；当前版本未撤回/替代；研究者和 custodian 字段完整；rights 矩阵允许 sealed；snapshot 与 seal event raw SHA 已冻结。创建完整 snapshot 与状态 event 同属一个 `source_state_transition` mutation surface，不是对 candidate bytes 的修改。

later excerpt 不得要求修改 sealed source。它绑定现有 sealed source exact version/hash，自身单独经过 excerpt verification/seal；新的 child edge 只追加到反向依赖索引。若 later excerpt 暴露 source 元数据、rights、版本、撤稿或 scope 错误，则必须触发 source withdrawal/新版本流程，不能补写旧 source。

### 4.4 跨批次顺序与 mutation surface

| 顺序 | 批次 | 唯一主要 mutation surface | 必须已存在的引用对象 | 停止点 |
|---:|---|---|---|---|
| 1 | `source_candidate_batch` | candidate source records 与该批 manifest | 已批准的 Stage C0 decision-freeze、source schema/rights rules；所有引用带 exact version/hash | candidate 清单与 raw SHA 冻结；不读取/保存 excerpt，不做 admission |
| 2 | `excerpt_verification_batch` | excerpt records、locator 与 verification events | exact candidate/admitted source record ID/version/hash；rights 状态允许相应保存行为 | verified/rejected/pending excerpt 全集与 raw SHA 冻结；source 状态不变 |
| 3 | `source_admission_sealing_transition_batch` | 新的不可变 admitted/sealed source snapshot、source admission/seal transition events 与 current-state manifest；共同属于唯一 `source_state_transition` surface | exact candidate source record + verified excerpt/locator witness + admission checklist，全部带 version/hash | admitted/sealed/rejected/pending transition 全集与 raw SHA 冻结；不修改旧 source、不创建或修改 excerpt |
| 4（后续下游批次） | `excerpt_sealing_batch` | 新 excerpt seal manifest/version | exact sealed source snapshot + 旧 verified excerpt witness，全部带 version/hash | sealed/rejected/pending excerpt 全集与 raw SHA 冻结；不修改 source；其后才可考虑 claim 批次 |

前三个必需批次及后续 excerpt sealing batch 各自需要单独授权与独立审查，不能合并为一次“来源准入”。所有引用对象必须先存在并精确绑定版本/hash。第三批只使 source 达到 sealed；旧 verified excerpt 仍不可 final。第四批创建以 sealed source 为规范 parent 的新 excerpt seal version 后，才可按 Section 3 派生 excerpt final eligibility；后续 claim/triple/path 批次仍须另行授权。

每批继续继承 v1 Section 9 的 input manifest、allowed mutation surface、准入/拒绝/隔离清单、人工核验、raw SHA、停止点、回滚与独立审查要求。

## 5. lineage 硬边修正

### 5.1 冻结定义

`lineage_group_id` 只能表示下列可审计谱系之一：

1. 问题或场景存在明确的直接派生祖先/后代关系；
2. 属于同一模板的同一实例族，即同一 template instance 通过槽位替换、翻译、改写或修订生成；
3. 有明确 generation/revision event、输入 ID、输出 ID 与时间/hash 的生成或修订谱系。

lineage 必须有 `lineage_edge_id`、`ancestor_id@version:hash`、`descendant_id@version:hash`、`derivation_type`、`event_manifest_id` 和 reviewer。无法证明直接谱系时不得以“可能相关”创建 lineage 硬边。

### 5.2 与 evidence cluster 一致的判定表

| 两个问题/场景的关系 | lineage hard edge | 其他 hard edge | evidence exposure/cluster | 处置 |
|---|---|---|---|---|
| 明确直接 ancestor/descendant | 是 | 视内容另判 | 可同时记录 | 同 lineage group，不得跨 split |
| 同一模板的同一实例族 | 是 | 通常亦检查 paraphrase/near-duplicate | 可同时记录 | 同 lineage group |
| 有明确生成/修订 manifest | 是 | 视内容另判 | 可同时记录 | 同 lineage group |
| 仅共享 source | 否 | 否，除非另命中 scenario/near-duplicate/paraphrase | 是，记录 source exposure | 不因共享 source 合并 hard component |
| 仅共享 excerpt 或 claim | 否 | 否，除非另命中硬规则 | 是，记录 locator/claim cluster exposure | 不形成 lineage |
| 仅共享 triple 或 path | 否 | 否，除非另命中硬规则 | 是，记录 required-evidence overlap | 不形成 lineage |
| 仅共享宽泛主题 | 否 | 否 | 可作 taxonomy balance；不必形成 evidence cluster | 不形成任何硬边 |
| 仅共享 evidence cluster | 否 | 否 | 是 | 仅平衡、暴露与敏感性分析 |
| 同一核心养殖状态/意图证据链，非派生 | 否 | `scenario_group_id`=是 | 可同时记录 | scenario 硬隔离，不伪装成 lineage |
| 文本/结构达到批准的 near-duplicate 规则，非派生 | 否 | `near_duplicate_cluster_id`=是 | 可同时记录 | near-duplicate 硬隔离 |
| 同一命题/答案边界的表面改写，非派生 | 否 | `question_paraphrase_family_id`=是 | 可同时记录 | paraphrase 硬隔离 |
| 共享 evidence，且同时命中 scenario/near-duplicate/paraphrase | 否，除非另有直接谱系证据 | 对应命中的硬边=是 | 是 | hard isolation 来自命中的硬规则，不来自 evidence |

因此，共享 source/excerpt/claim/triple/path、宽泛主题或 evidence cluster 本身不得形成 lineage 硬边。共享证据只进入 v1 Section 8.2–8.4 的 cluster 平衡、task/source exposure 和敏感性分析。

## 6. rights 状态确定性许可矩阵

### 6.1 状态的项目内语义

本矩阵只定义项目的 fail-closed 操作规则，不判断任何法域下的法律有效性，也不构成法律意见。rights 状态必须由研究者依据可记录的许可、许可条款、机构规则或权利审查结果赋值；Codex/LLM 不得判断或升级 rights。

- `permitted_for_internal_research`：项目记录中已有明确、可审计的依据，允许为内部研究保存本地全文副本和限定摘录；不推断公开再分发权。
- `citation_only`：仅确认可保存书目信息、正式 locator 与引用；全文本地保存不允许。限定原文摘录只有在另有明确、可审计的 excerpt-retention basis 时才允许。
- `restricted`：已知存在限制，当前授权不足以进行协议所需的内容保存/核验；限制细节写入受控字段。
- `UNKNOWN`：权限基础未核清；必须 fail-closed。
- `rejected`：rights gate 已拒绝该来源作为证据；只保留最小拒绝审计元数据。

### 6.2 许可矩阵

矩阵值：`ALLOW`=在该 rights 状态下允许，但仍受其他 gate 约束；`DENY`=禁止；`CONDITIONAL`=只有列明的独立条件先满足才允许，否则等同 DENY。

| rights 状态 | 保存本地全文 | 保存限定原文摘录 | 保存 locator/hash | admitted | sealed | `final_core_eligible` |
|---|---|---|---|---|---|---|
| `permitted_for_internal_research` | ALLOW，仅内部研究，不含再分发 | ALLOW，限定、可定位、按协议保存 | ALLOW | ALLOW，仍须全部 admission gate | ALLOW，仍须 seal gate | ALLOW，仍须 source type/tier/scope/quality 全部 gate |
| `citation_only` | DENY | CONDITIONAL：必须另有 `excerpt_retention_basis=confirmed`、依据 ID/hash 与允许范围；否则 DENY | ALLOW，仅书目/locator 字符串及其 hash，不得以内容 hash 暗示持有全文 | CONDITIONAL：只有允许保存协议所需限定 excerpt 且其他 gate 全通过；否则不得 admitted | CONDITIONAL：同前，且 excerpt/locator 已核验；否则不得 sealed | CONDITIONAL：同前并通过所有 final-core gate；否则 false |
| `restricted` | DENY | DENY，除非用户事先批准独立 rights exception 且有明确依据；当前无例外 | ALLOW 最小审计 locator/hash，不保存受限内容 | DENY | DENY | DENY |
| `UNKNOWN` | DENY | DENY | ALLOW 最小公开书目 locator 字符串及其 hash；不得保存正文/摘录内容 hash | DENY | DENY | DENY |
| `rejected` | DENY | DENY | ALLOW 仅拒绝审计所需最小 locator/hash | DENY | DENY | DENY |

`citation_only` 的 CONDITIONAL 不是自动例外：没有已记录的 excerpt-retention basis 时必须 fail-closed。`restricted` 的任何例外、是否允许某类限定 excerpt、具体保存长度/方式、访问控制和再分发边界均为 `PENDING_USER_APPROVAL`，并需另行 rights exception protocol；不得从来源公开可访问、存在 DOI/URL 或历史文件存在推断许可。

若 rights 状态从允许变为不足、UNKNOWN 或 rejected，必须触发 Section 7 的撤回传播。rights 检查不证明来源科学正确，也不证明法律合规；它只证明项目按照已记录规则作出了保守操作决定。

## 7. 撤回传播修正规则

1. 撤回根可以是 source、excerpt、claim 或更下游实体；创建不可变 `withdrawal_event_id`，保留原字节。
2. 选择与当前 `corpus_id@version`、`split_id@version`（若已存在）精确绑定且 `completeness_status=complete` 的反向依赖索引版本。若索引缺失、coverage 为 UNKNOWN、hash 不匹配或不覆盖当前 split，立即隔离整个可能范围并 failed-stop。
3. 从撤回根沿 index 的规范 parent→child edges 只向下遍历；`binding_reference_ids` 不自动作为传播边。若某 binding 表示独立风险（例如 source seal 的 excerpt verification witness 失效），按明确的 `binding_risk_rule_id` 触发单独 gate 复核，不得把它伪装成 DAG parent。
4. source 撤回的规范传播为：source→excerpt→claim→triple/path→required_evidence_manifest→gold_boundary→question_package→isolation/exposure manifests→split_assignment→execution_artifact。question_core 不因共享 evidence 自动撤回，但其 package 会失效。
5. claim 撤回从 claim 向 triple/path 及所有引用它们的 required evidence manifests 传播；不得反向撤回 source 或无关 claim。
6. 受影响节点的派生 `final_eligible=false`；sealed bytes 不改写。创建 quarantine/invalidation events 和新的 index segment，列出全部直接/间接受影响 ID/version/hash。
7. question package 任一 parent 失效即 package invalidated；split 任一 package/isolation/exposure parent 失效即 split invalidated。若 model-selection/final 已打开或 execution artifact 已产生，立即 failed-stop，不得静默替换、删题或重算后继续。
8. execution artifacts 保留原字节，标为 `invalidated_for_inference`；未来报告必须定位受影响 run/cell/metric numerator/denominator/claim。
9. `propagation_manifest` 必须包含根、索引版本、拓扑遍历顺序、受影响全集、未受影响理由、开始/完成时间、actor、规则版本、raw SHA 与 completeness 结果。
10. 恢复只能在另行授权中创建新版本并按 Section 3.5 重新拓扑封存；旧实体永不原地恢复。

## 8. 未决决策与下一阶段门控

### 8.1 U01–U15 状态保持

v1 Section 10 的 U01–U15 文本与状态全部继承：U01–U08、U10–U15 仍为 `PENDING_USER_APPROVAL`，U09 仍为 `UNKNOWN`。本 correction 不选择推荐或备选，不改变任何配额、鱼类、语言、年代、tier、pond/RAS 比例、task-unseen 数量、审核者、规模、工作量、来源数、阈值或 rights 例外。

### 8.2 强制门控顺序

1. 本 correction v2 必须先以 raw identity 不变通过独立只读审查。
2. 审查通过后的下一动作只能是向用户呈交 U01–U15，至少取得 U01–U11 的明确决定；“推荐”“备选”“建议”“默认”均不等于用户批准。
3. U01–U11 未形成可审计的用户批准记录前，不得批准、编写或建议任何实际 source admission batch plan；尤其不得进入 `source_candidate_batch`。
4. 用户决定必须形成另行授权的 Stage C0 decision-freeze 记录，绑定本 correction、v1、用户决定文本、decision actor/time、每项最终状态、适用范围和 raw SHA。该记录仍不得下载、录入或创建 candidate。
5. Stage C0 decision-freeze 记录也必须通过独立只读审查。若仍有会改变批次内容或许可面的阻断项为 UNKNOWN/PENDING，继续 failed-stop，不得推断解决。
6. 只有完成上述 gate 后，用户才可另行考虑是否授权 `LightRAG_stage_C1_first_bounded_source_admission_batch_plan_only`；这仍只是计划，不是来源下载、candidate 创建、admission 或 sealing。
7. 本 correction 的 readiness 不等于 C1 readiness，也不能直接建议进入 C1。

因此，本 correction v2 通过后的直接下一阶段边界为“用户决策 + Stage C0 decision-freeze record only”，不是 C1。

## 9. no-execution 与非授权声明

本任务未进行并且不授权：网络访问、来源检索、来源/PDF 正文读取、来源下载或录入、candidate/source/excerpt/claim/triple/path/question/package/split/KB 创建或修改、代码/数据/知识库修改、API/provider、模型、retrieval、generation、runner、validator、test、compile、import、manual scoring、环境变量/secret 读取、baseline、hold7、frozen30、full hold、模型选择、自动控制、机器人实验或 Stage C1。

本文件仅建立结构协议。它不建立 admitted/sealed source，不建立 rights 法律结论，不建立 final-eligible evidence，不建立 question package 或 split，不证明 corpus、KB、模型或执行合同已就绪。

## 10. 文件变更清单

本任务只创建：

`results_v3/min_exec_v1/min_exec_v1_stage_C0_source_admission_scope_vocabulary_quota_and_provenance_protocol_design_correction_v2.md`

已有文件修改：无。

已有文件删除、移动、覆盖、补写、替换或修复：无。

v1、十项冻结输入、来源、数据、知识库、代码、candidate、triple、path、question、模型、提示词和历史执行工件变更：无。

## 11. 验证与自身份

本任务仅使用只读文本分析、`shasum`、`stat` 及对唯一精确路径的 Git status/diff/diff-check；唯一写入是创建本 correction 文件。未执行任何被禁止操作。

在同一文件字节中嵌入其最终 raw SHA-256 会形成循环，因此最终 raw SHA-256 在文件冻结后于交付消息中报告。文件内 normalized self SHA 的复现规则为：把 `normalized_self_sha256=` 后紧随的 64 个十六进制字符替换为 64 个 ASCII `0`，保持其余最终 UTF-8 字节不变，再计算 SHA-256。

`normalized_self_sha256=8042feae1e2b1e458d78cddc30cd09fca73a35bf4a4550346460e1006ae0e64f`

`actual_final_raw_sha256=reported_out_of_band_after_final_write`

## 12. Readiness

`ready_for_independent_LightRAG_stage_C0_protocol_structural_closure_correction_v2_review_only`
