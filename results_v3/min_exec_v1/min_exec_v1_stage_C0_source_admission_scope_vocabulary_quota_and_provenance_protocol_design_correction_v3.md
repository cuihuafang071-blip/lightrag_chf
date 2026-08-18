# LightRAG Stage C0 auxiliary manifest closure correction v3

## 0. 阶段、修正闭集与优先级

- 当前阶段：`LightRAG_stage_C0_auxiliary_manifest_closure_correction_v3_only`。
- 本文件只关闭 correction v2 中 `isolation_manifest`、`exposure_manifest` 与反向依赖索引（`RDIM`）的结构缺口。
- 本文件不修改或替换 correction v2、Stage C0 v1 或其他冻结文件字节。本文件明确 supersede 的 correction v2 条款以本文件为准；其他 correction v2 条款全部继承。
- correction v2 已关闭的四类 blocker——source/excerpt 顺序、lineage 定义、rights 映射、下一阶段门控——保持不变。
- U01–U15 的文本与状态全部不变；不作任何研究选择，不进入用户 decision-freeze，不进入 Stage C1。
- 本文件只采用“manifest 内部记录模式”。不把 isolation group/edge 或 exposure record 定义为独立 DAG 实体，也不混用两种模式。

## 1. 冻结身份表与 entry gate

唯一 correction v3 输出路径在首次写入前不存在。主输入 raw SHA-256 与 normalized self SHA-256 精确匹配；其 Section 1 身份表中的全部输入也精确匹配。

| 冻结输入 | 精确路径 | 要求值与实测 SHA-256 | Gate |
|---|---|---|---|
| correction v2 raw | `results_v3/min_exec_v1/min_exec_v1_stage_C0_source_admission_scope_vocabulary_quota_and_provenance_protocol_design_correction_v2.md` | `40c6bd13ecbac34fae6b0d9771e81144cde54c13da35113dbed8fc65a47487ce` | MATCH |
| correction v2 normalized self | 同上；按 correction v2 Section 11 的归一化规则 | `8042feae1e2b1e458d78cddc30cd09fca73a35bf4a4550346460e1006ae0e64f` | MATCH |
| Stage C0 protocol v1 raw | `results_v3/min_exec_v1/min_exec_v1_stage_C0_source_admission_scope_vocabulary_quota_and_provenance_protocol_design_v1.md` | `f544381cb765d50b49733583f898a867d5aac73999a56496f9654324aa94a1f6` | MATCH |
| Stage C0 protocol v1 normalized self | 同上；按 v1 Section 13 的归一化规则 | `cc128b784ef9cae6ac502d95e4ac23096a423aa0e379e314996c740527562abf` | MATCH |
| Stage B Correction v3 | `results_v3/min_exec_v1/min_exec_v1_stage_B_dataset_knowledge_base_audit_and_extension_design_correction_v3.md` | `9a61b8d226e6cc7bad5a2844c6236fdab4d1ff8ae6c366ecbd81802b6ee6c103` | MATCH |
| Stage B Correction v2 | `results_v3/min_exec_v1/min_exec_v1_stage_B_dataset_knowledge_base_audit_and_extension_design_correction_v2.md` | `869233a89c4655b5d7b3179de0db05b85d4527231f9716f93e606039e89a5c89` | MATCH |
| Stage B v1 | `results_v3/min_exec_v1/min_exec_v1_stage_B_dataset_knowledge_base_audit_and_extension_design_v1.md` | `58d019e6ec097bed7a640b25b056103aa20247e9b24c7206400e8ce3fe18183b` | MATCH |
| Stage A decision | `results_v3/min_exec_v1/min_exec_v1_project_rebaseline_stage_A_infrastructure_blocked_branch_decision_v1.md` | `8a19682453096c2eb4519fa87221c1a78d0cb73d960d15c685b5dec29ae58bb1` | MATCH |
| rebaseline report | `results_v3/min_exec_v1/min_exec_v1_project_rebaseline_state_inventory_and_master_experimental_roadmap_v1.md` | `bd5114bb450956b9a5e33b3ba6a5a25da8faa2b69a7738b6b2ada0f9c2727446` | MATCH |
| triples v3, K05 | `aquaculture_triples_v3.tsv` | `17ec4c418d6be4b2454d378dbd6f8beb9882a366def88fbe8c4bc611517b7644` | MATCH |
| paths v3, K09 | `aquaculture_reasoning_paths_v3.md` | `718934c94db880f80bae9b70543fa249d4a7ebd0d9808a6190ea2e6094700a69` | MATCH |
| source registry, K14 | `references_v3/source_registry.tsv` | `eed52fd2cd7b67b58cd0bfd961601e7500a9f777b1e8888560fcc3d79ca98fea` | MATCH |
| frozen30, D09 | `results_v3/final_min030_stage_result/aquaculture_questions_v3_full_frozen_manifest_runner_compatible.tsv` | `6ccd9701c98a2e4ce49b20b477affabf0f97ceb9d53811a9889bab6a70f3f565` | MATCH |
| hold7, D10 | `results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv` | `0bf7c8358238d4395c1ff257c9b80a9d39a8e50d0be8e51fd374fb92351811bf` | MATCH |

任一身份后续不匹配时立即使用：

`LightRAG_stage_C0_auxiliary_manifest_closure_correction_v3_failed_stop`

## 2. correction v2 被 supersede 的精确条款

| correction v2 位置 | 被 supersede 的表述 | correction v3 处置 |
|---|---|---|
| Section 3.1 DAG 的 `question_package + isolation_manifest + exposure_manifest → split_assignment` | DAG 主体保留，但未说明两个 rank-85 manifest 的内部记录不是节点 | 由 Section 3.1–3.3 明确：两个 manifest 是节点，内部 group/edge/exposure rows 不是节点 |
| Section 3.3 isolation manifest 行的 parents | `sealed question packages 及四类硬隔离组的 exact manifests` 引用了未定义的 exact manifests | 删除未定义 parent；规范 parents 只能是 exact sealed question_package |
| Section 3.3 exposure manifest 行的 parents | `sealed question packages 与 evidence cluster/source exposure records` 把未定义 records 混入 parents | 删除 record parents；规范 parents 只能是 exact sealed question_package |
| Section 3.5 第 10–11 步 | 只说两个 rank-85 manifest 后封存 split，未加入 pre-split RDIM 的生成、绑定和 successor 顺序 | 由 Section 5 的精确生命周期与 Section 6 的封存顺序替换 |
| Section 3.6 第一项 | `binding_reference_ids 和反向索引不进入 parent closure；如需审计，可在独立 audit hash 中承诺` 未规定 split 必须把 pre-split RDIM binding 纳入 canonical content/hash | 继续不把 RDIM 作为 parent，但强制其 exact binding fields 进入 split canonical content/hash 与 seal gate |
| Section 3.7 全部 | RDIM 字段和 append-only 原则保留，但 “split seal 时绑定覆盖当前 corpus 全体规范 edge 的完整 index” 可能被解释为需先覆盖尚未创建的 split | 由 Section 5 全部替换为 pre-split、post-split、post-execution 生命周期 |
| Section 7 第 2 项 | 撤回时选择与 current corpus、split（若存在）绑定的完整索引，但未区分 split 创建前后 coverage | 由 Section 7.1–7.3 的阶段化选择规则替换 |
| Section 7 第 4、6、7、9 项 | 传播链把 isolation/exposure records 的语义与 manifest 节点混在一起，且未说明索引 successor 时序 | 由 Section 7.4–7.8 替换；内部 row 不是遍历节点，传播经过 manifest 节点 |

correction v2 Sections 3.2、3.4、4、5、6、8、9、10、11、12 及其他不冲突条款全部继承。

## 3. rank-85 manifest 内部记录闭合

### 3.1 冻结 DAG 片段

rank 80 之后的规范依赖冻结为：

```text
exact sealed question_package(s)
  ├──> isolation_manifest  (rank 85)
  └──> exposure_manifest   (rank 85)

exact sealed question_package(s)
+ exact sealed isolation_manifest
+ exact sealed exposure_manifest
  └──> split_assignment    (rank 90)
```

`isolation_manifest` 与 `exposure_manifest` 均为 rank 85，可在相同的 rank-80 package universe 冻结后并行构造和封存。二者互不为 parent，不得互相引用为规范依赖。二者的规范 `parent_ids` 都只能包含 exact sealed question_package ID/version/raw SHA；不得包含 group、edge、evidence cluster、exposure row、RDIM 或彼此。

### 3.2 isolation manifest 内部记录模式

四类 hard-isolation group/edge 记录——`lineage_group`、`scenario_group`、`near_duplicate_cluster`、`question_paraphrase_family`——都是 `isolation_manifest` 内部的规范化内容行，不是独立 DAG 节点。

每个 `isolation_manifest` 至少包含：

- `isolation_manifest_id=IMV4_####@v#`、schema/version、status、created/verified/sealed actor 与时间；
- `corpus_id@version`、`question_package_universe_id`、按 ID/version/hash 稳定排序的 exact sealed question_package parents；
- 四类内部 group rows 与 edge rows；
- `internal_record_count_by_type`、`internal_record_set_sha256`、`parent_set_sha256`、manifest raw/normalized SHA；
- completeness、duplicate、orphan、cross-type consistency 与 withdrawal status；
- `final_eligible` 派生结果及规则版本。

每条内部记录必须有唯一行 ID 与行 hash：

| 内部记录 | 行 ID | 必备字段 |
|---|---|---|
| group row | `IGRV4_<type>_######@v#` | `isolation_type`、`group_id`、排序后的 member question_package ID/version/hash、member count、group rule/version、decision evidence、reviewer、row raw SHA |
| edge row | `IERV4_<type>_######@v#` | `isolation_type`、排序后的 endpoint question_package ID/version/hash、edge direction=`undirected_for_isolation`、edge rule/version、evidence/reason、reviewer、row raw SHA |

规范化与 hash 规则：

1. 每行先按冻结 schema 规范化并计算 `row_raw_sha256`；不得用自由文本顺序作为 authority。
2. group rows 按 `(isolation_type, group_id, internal_record_id)` 排序；edge rows 先按 endpoint ID 排序，再按 `(isolation_type, endpoint_1, endpoint_2, internal_record_id)` 排序。
3. manifest canonical content 必须包含完整排序后的 parent list、完整排序后的所有内部 rows 及每行 raw SHA；`internal_record_set_sha256` 和 manifest canonical hash 均覆盖全部行。
4. 每个 member/endpoint 必须解析到 manifest 的 exact sealed question_package parent；存在 orphan、未列 parent、hash mismatch 或 UNKNOWN 即 failed-stop。
5. 四类记录全集必须足以重建 hard-isolation connected components；不得引用外部“exact group manifest”补足内容。
6. 修订任一内部行必须创建新的 isolation_manifest 版本；不得把内部行当作可独立就地更新的实体。

### 3.3 exposure manifest 内部记录模式

`evidence_cluster`、`required_evidence_exposure` 和 `source_exposure` 记录都是 `exposure_manifest` 内部的规范化内容行，不是独立 DAG 节点。

每个 `exposure_manifest` 至少包含：

- `exposure_manifest_id=EMV4_####@v#`、schema/version、status、created/verified/sealed actor 与时间；
- 与 isolation manifest 相同语义的 `corpus_id@version`、`question_package_universe_id` 和 exact sealed question_package parent set；
- 完整的 cluster definition、逐 question-package/cluster required-evidence exposure、逐 question-package/source exposure 内部 rows；
- `internal_record_count_by_type`、`internal_record_set_sha256`、`parent_set_sha256`、manifest raw/normalized SHA；
- v1 的 task-seen booleans、source-seen booleans、frozen-KB availability、derived state、runtime exposure UNKNOWN 规则与 completeness；
- withdrawal status、`final_eligible` 派生结果及规则版本。

每条内部记录必须有唯一行 ID 与行 hash：

| 内部记录 | 行 ID | 必备字段 |
|---|---|---|
| evidence-cluster definition | `ECRV4_######@v#` | `evidence_cluster_id`、cluster rule/version、排序后的 evidence binding IDs/version/hash、claim/locator scope、row raw SHA |
| required-evidence exposure | `RERV4_######@v#` | exact question_package ID/version/hash、evidence_cluster_id、required evidence binding IDs/version/hash、两个 task-seen booleans、frozen-KB availability、derived state、row raw SHA |
| source exposure | `SERV4_######@v#` | exact question_package ID/version/hash、source binding IDs/version/hash、两个 source-seen booleans、derived source state、row raw SHA |

这里的 evidence/source IDs 是 manifest 行内的 `binding_reference_ids`，不是 exposure manifest 的 DAG parents。其值和 hash 进入行 canonical content；来源撤回仍先经 required-evidence ancestors 使 question_package 失效，再经 question_package→exposure_manifest 规范边传播，不需要把 evidence/source 设为 exposure manifest 的直接 parent。

规范化与 hash 规则：

1. 每行按冻结 schema 规范化并计算 `row_raw_sha256`。
2. cluster rows 按 `evidence_cluster_id, internal_record_id` 排序；required-evidence rows 按 `question_package_id, evidence_cluster_id, internal_record_id` 排序；source rows 按 `question_package_id, source_id, internal_record_id` 排序。
3. manifest canonical content/hash 必须覆盖完整 parent list、全部排序行、每行 hash、字段定义版本与 UNKNOWN/completeness 状态。
4. 每个 question package 引用必须是 exact manifest parent；cluster/source/evidence binding 必须解析到该 package 已 sealed 的 required evidence ancestry。orphan、hash mismatch、混合 exposure 被单值覆盖、运行时 exposure 被推断或 completeness UNKNOWN 均 failed-stop。
5. 修订任一内部 row 必须创建新的 exposure_manifest 版本；不得独立就地修改 row。

### 3.4 两类 manifest 的平行封存 gate

两个 rank-85 manifest 可以并行封存，当且仅当：

1. 两者分别只以 exact sealed question packages 为规范 parents；
2. 两者的 `corpus_id@version` 与 `question_package_universe_id` 完全一致；
3. 两者 parent set 的 ID/version/hash 集合完全一致，`parent_set_sha256` 相同；
4. 各自内部行全集、排序、row hashes、canonical hash、完整性检查均通过；
5. 两者不互为 parent，也不把内部 rows 或 RDIM 当 parent；
6. 任一为 UNKNOWN、incomplete、invalidated 或 hash mismatch 时，split 不得创建或 seal。

## 4. 闭合后的 parent 表

本表在 correction v2 Section 3.3 基础上冻结辅助节点的最终 parent 定义；未改变的上游行一并列出以便完整审查。

| Rank | 规范节点 | 允许的规范 `parent_ids` | 明确禁止作为 parent |
|---:|---|---|---|
| 10 | source | 无 | excerpt、transition witness、RDIM |
| 15 | question_core | 无 evidence/gold/package parent | required evidence、gold boundary、question package、manifest、RDIM |
| 20 | excerpt | exact sealed source snapshot（final seal version） | verification witness、RDIM |
| 30 | claim | exact sealed excerpt(s) | query bindings、RDIM |
| 40 | triple | exact sealed claim(s) | redundant ancestor bindings、RDIM |
| 50 | path | 固定模式下 exact sealed claim(s) 或 ordered triple(s) | 两种模式混用、RDIM |
| 60 | required_evidence_manifest | exact sealed question_core + 全部 required source/excerpt/claim/triple/path | gold boundary、question package、RDIM |
| 70 | gold_boundary | exact sealed question_core + required_evidence_manifest | question package、RDIM |
| 80 | question_package | exact sealed question_core + required_evidence_manifest + gold_boundary | isolation/exposure manifest、split、RDIM |
| 85 | isolation_manifest | exact sealed question_package(s) only | group rows、edge rows、external group manifests、exposure_manifest、RDIM |
| 85 | exposure_manifest | exact sealed question_package(s) only | cluster rows、exposure rows、evidence/source bindings、isolation_manifest、RDIM |
| 90 | split_assignment | exact sealed question_package(s) + exact sealed isolation_manifest + exact sealed exposure_manifest | pre/post-split RDIM、内部 rows |
| 100 | execution_artifact | exact sealed split + question_package + KB + method + model + execution contract | current/post-execution RDIM |

所有内部记录只进入所属 manifest 的 canonical content/hash。RDIM binding 只进入相应 split/execution 的 canonical content、audit fields 和 gate，不成为 DAG parent。

## 5. RDIM 的独立审计身份与生命周期

### 5.1 RDIM 身份与非 parent 边界

`RDIM` 是独立、版本化、append-only 的审计索引，不是被索引实体的 DAG parent，不参与任何被索引实体的 `parent_ids` 或 ancestor final-eligibility 递归。每个版本至少包含：

- `rdim_id=RDIMV4_####@v#`、`index_version`、`previous_rdim_id/version/raw_sha256`（首版为 `NOT_APPLICABLE`）；
- `corpus_id@version`；如该版本已覆盖 split，则含 exact `split_id@version/raw_sha256`，否则显式 `NOT_YET_CREATED`；
- `coverage_topological_rank`；
- `covered_entity_types`、`covered_edge_types`、`covered_internal_record_types`；
- 每条 exact `parent_id@version:hash → child_id@version:hash` 规范 edge；
- append segment 边界、covered event range、created/verified actor/time；
- `completeness_status=complete|incomplete|UNKNOWN`、coverage reason、raw SHA。

`previous_rdim_*` 是 append-only 审计链承诺，不把 RDIM 纳入研究实体 DAG。任何删边、重写旧 segment、跳过 previous version 或复用 ID 都是 integrity failure。

### 5.2 pre-split RDIM

在两个 rank-85 manifests 均 sealed 后、split 创建前，必须生成并核验 `pre_split_rdim`。它必须具有：

- exact RDIM ID/version/raw SHA；
- exact `corpus_id@version`；
- `coverage_topological_rank=85`；
- `covered_entity_types` 至少覆盖 source、excerpt、claim、triple、path、question_core、required_evidence_manifest、gold_boundary、question_package、isolation_manifest、exposure_manifest；
- `covered_edge_types` 至少覆盖所有规范 parent→child 类型，包括 question_package→isolation_manifest 与 question_package→exposure_manifest；
- `covered_internal_record_types` 列出 isolation group/edge、evidence-cluster、required-evidence exposure、source-exposure rows，但这些 rows 不是 edge nodes；
- `completeness_status=complete`，且 coverage、entity/edge counts 与 rank-85 closure manifests 一致。

pre-split RDIM 不包含、也不得声称覆盖尚未创建的 split_assignment 或 execution_artifact；其 `split_id=NOT_YET_CREATED`，covered rank 只能为 85。

### 5.3 split 对 pre-split RDIM 的 binding

split_assignment canonical content 必须包含以下非 parent binding fields：

- `pre_split_rdim_id`、`pre_split_rdim_version`、`pre_split_rdim_raw_sha256`；
- `pre_split_rdim_corpus_id`、`pre_split_rdim_corpus_version`；
- `pre_split_rdim_coverage_topological_rank=85`；
- `pre_split_rdim_covered_entity_types`、`pre_split_rdim_covered_edge_types` 及其稳定集合 hash；
- `pre_split_rdim_completeness_status=complete`。

这些字段全部进入 split canonical content/hash 和 seal gate，但 `pre_split_rdim` 不进入 split `parent_ids`。split seal 时必须验证其 corpus/version、rank-85 parent universe、entity/edge coverage、raw SHA 和 completeness 精确匹配；任一缺失、UNKNOWN、不完整、hash mismatch 或 coverage mismatch 均 failed-stop。

### 5.4 post-split successor

split 创建并 seal 后，必须创建并核验 append-only `post_split_rdim` successor：

1. 精确承诺 pre-split RDIM ID/version/raw SHA；
2. 保留全部既有边，不重写或删除；
3. 追加 exact question_package/isolation_manifest/exposure_manifest→split_assignment 规范边；
4. 记录 exact split ID/version/raw SHA；
5. 设置 `coverage_topological_rank=90`、更新 covered entity/edge types，并达到 `completeness_status=complete`。

在任何未来 execution 调度前，current RDIM 必须是经核验的 post-split RDIM 或其完整 successor，且覆盖 exact scheduled split。split seal 本身不要求 pre-split RDIM 预先包含 split，因此不存在“索引必须先包含尚未创建节点”的循环。

### 5.5 execution 前后 successor

- execution 调度 gate 必须绑定 exact current RDIM ID/version/raw SHA、corpus、split、`coverage_topological_rank>=90`、covered split ID/hash 与 `completeness_status=complete`。这些是 execution scheduling/execution artifact canonical audit fields，不是 execution DAG parents。
- 若 current RDIM 不覆盖 exact split，或任一 binding 缺失、UNKNOWN、不完整、hash/coverage mismatch，禁止调度并 failed-stop。
- execution_artifact 产生前，current RDIM 不得声称覆盖该尚未创建的 artifact。
- 每个 execution artifact 或冻结 execution batch 产生后，必须创建 append-only `post_execution_rdim` successor，追加 exact sealed split/question_package/KB/method/model/execution contract→execution_artifact 规范边，设置 `coverage_topological_rank=100` 并列出 covered artifact IDs/hashes。
- execution artifact 在对应 post-execution RDIM 达到 `completeness_status=complete` 前，`provenance_index_closure_status=pending`，不得进入推断；完成后由派生 gate 变为 eligible，不修改 artifact 原字节。

### 5.6 RDIM 生命周期表

| 生命周期点 | RDIM 必须覆盖 | 明确不覆盖 | 可解锁的下一步 |
|---|---|---|---|
| `pre_split_rdim` | corpus DAG 全部 rank≤85 entities/edges；两个 rank-85 manifests | 尚未创建的 split、execution artifact | 允许创建/封存 split |
| `post_split_rdim` | pre-split 全部内容 + 通向 exact split 的边；rank≤90 | 尚未创建的 execution artifact | 允许未来 execution scheduling gate 被检查；本任务不执行 |
| `current_pre_execution_rdim` | exact scheduled corpus/split，complete，rank≥90 | 尚未创建的本次 artifact | 仅在未来另行授权下允许调度 |
| `post_execution_rdim` | 既有全部内容 + 通向 exact execution artifact(s) 的边；rank≤100 | 后续尚未创建 artifacts | 对已覆盖 artifact 解锁 provenance index closure |

每个 successor 只能追加新 segment/状态事件；如果旧边失效，追加 invalidation event，不删除旧边。

## 6. 修正后的精确封存顺序

correction v2 Section 3.5 的上游顺序保持不变；rank 80 之后替换为：

1. source seal；
2. excerpt seal；
3. claim seal；
4. triple seal；
5. path seal；
6. question_core seal；
7. required_evidence_manifest seal；
8. gold_boundary seal；
9. question_package seal；
10. isolation_manifest 与 exposure_manifest 以相同 exact sealed question-package universe 并行构造、各自把全部内部 rows 纳入 canonical hash 后 seal；
11. 生成并核验 `pre_split_rdim`，coverage rank=85、complete，不包含 split；
12. split_assignment 把 exact pre-split RDIM binding 纳入自身 canonical content/hash 与 seal gate，并以 question packages + 两个 manifests 为唯一规范 parents，随后 seal；
13. 生成并核验 `post_split_rdim` successor，追加通向 exact split 的边，coverage rank=90、complete；
14. KB、method、model、execution contract 在各自未来授权阶段 seal；
15. 未来 execution 调度前核对 current RDIM 覆盖 exact split；本 Stage C0 不调度；
16. 未来 execution artifact 产生后生成 post-execution RDIM successor；在 successor complete 前 artifact 不得进入推断。

同 rank 85 的两个 manifests 可并行，互不为 parent。RDIM 在不同时间点只索引当时已经存在的节点，并由 successor 追加后来节点的边，故该顺序无环。

## 7. hash、final eligibility 与撤回传播一致性

### 7.1 manifest hash 与 eligibility

- isolation/exposure 内部 rows 不拥有 DAG `final_eligible`；其有效性由所属 manifest 的 row gate、completeness 与 canonical hash统一表达。
- 两个 manifest 的 canonical hash 输入包括自身 metadata、exact sorted question-package parent list及 hashes、全部规范化排序内部 rows、每行 raw SHA、schema/rule versions 与 completeness 状态。
- 任一内部 row 变化产生新 manifest version/hash；旧 manifest 保留，依赖旧 hash 的 split 立即失去 current-parent 匹配，不得就地修补。
- isolation/exposure manifest 的 `final_eligible` 由 exact parents、内部 row 完整性、hash 与 current/not-withdrawn 状态派生；二者互不依赖。
- split 的 canonical hash 还必须包含 Section 5.3 的 pre-split RDIM binding fields；RDIM 仍不是 parent。

### 7.2 撤回时选择 RDIM

- split 尚未创建：使用覆盖当前 corpus、rank≤85 且 complete 的 pre-split RDIM。
- split 已创建但 post-split successor 尚未 complete：该窗口内整个 split 保持 non-executable；发生撤回时 quarantine split 并 failed-stop，不得声称索引已覆盖 split。
- split 已创建且未执行：使用覆盖 exact split、rank≥90、complete 的 current RDIM。
- execution artifact 已创建：只有覆盖 exact artifact、rank=100、complete 的 post-execution/current RDIM 可用于完整传播；若尚未生成对应 successor，artifact 保持 non-inferential，相关 execution batch quarantine 并 failed-stop。

### 7.3 fail-closed 条件

RDIM 缺失、`completeness_status=UNKNOWN|incomplete`、ID/version/raw SHA mismatch、corpus/split mismatch、coverage rank 不足、covered entity/edge types 不全或 artifact coverage 缺失，全部立即 failed-stop。不得用较旧索引、推断边、扫描结果或手工猜测代替当前 complete RDIM。

### 7.4 规范传播路径

source 撤回后的 DAG 传播保持向下：

`source → excerpt → claim → triple/path → required_evidence_manifest → gold_boundary → question_package → isolation_manifest/exposure_manifest → split_assignment → execution_artifact`

说明：

1. question_core 不因共享 evidence 自动撤回，但其依赖该 evidence 的 required_evidence_manifest、gold_boundary 与 question_package 会失效。
2. isolation/exposure 内部 rows 不是传播节点。question_package 失效通过两条规范 parent edge 使两个 rank-85 manifests 失效，再使 split 失效。
3. 若问题来自某条 isolation/exposure 内部 row 本身的错误，而 package parents 未撤回，则创建新的 manifest version 或 invalidation event；旧 manifest invalidated，沿 manifest→split→artifact 传播，不虚构 row node。
4. evidence/source binding row 的内容变化若源自上游 evidence 撤回，首先按 evidence ancestry 传播到 question_package；不得把 row binding 当额外 parent edge。

### 7.5 传播清单

`propagation_manifest` 必须记录：撤回根；所用 exact RDIM ID/version/raw SHA；corpus/split/artifact coverage；topological traversal；受影响 question packages、两个 manifests、split 与 artifacts；内部 row 影响摘要；未受影响理由；invalidation events；actor/time；规则版本；raw SHA；completeness。

sealed bytes 与旧 RDIM segments 均不改写。恢复只能创建新实体/manifest/index versions 并重新按 Section 6 封存。

## 8. 未决状态与下一阶段门控保持

- U01–U08、U10–U15 仍为 `PENDING_USER_APPROVAL`；U09 仍为 `UNKNOWN`。
- correction v2 的 source/excerpt、lineage、rights 与决策门控修正全部保持。
- U01–U11 未形成可审计用户批准记录前，不得批准、编写或建议任何实际 source admission batch plan，也不得进入 `source_candidate_batch`。
- 本 correction v3 通过独立只读审查后的下一动作仍只能是用户决策与另行授权的 Stage C0 decision-freeze record；本任务不进入该动作。
- 推荐、默认、备选或本文件中的结构设计均不等于用户批准。
- 不得直接进入或建议已获准进入 Stage C1。只有未来 decision-freeze 完成且独立审查通过后，用户才可另行考虑是否授权 C1 plan。

## 9. no-execution 与非授权声明

本任务未进行并且不授权：网络访问、来源检索、来源/PDF 正文读取、来源下载或录入、source/candidate/excerpt/claim/triple/path/question/package/split/manifest/RDIM/KB 实例创建或修改、数据/代码修改、API/provider、模型、retrieval、generation、runner、validator、test、compile、import、manual scoring、环境变量/secret 读取、decision-freeze、Stage C1、自动控制或机器人实验。

本文中的 isolation/exposure manifest 与 RDIM 均为未来协议结构，不是已创建工件。本文件不证明 corpus、split、KB、模型、执行合同或 provenance index 已就绪。

## 10. 文件变更清单

本任务只创建：

`results_v3/min_exec_v1/min_exec_v1_stage_C0_source_admission_scope_vocabulary_quota_and_provenance_protocol_design_correction_v3.md`

已有文件修改：无。

已有文件删除、移动、覆盖、补写、替换或修复：无。

correction v2、Stage C0 v1、其余冻结输入、来源、candidate、数据、KB、代码、模型及历史执行工件变更：无。

## 11. 验证与自身份

本任务仅使用只读文本分析、`shasum`、`stat` 及对唯一精确路径的 Git status/diff/diff-check；唯一写入是创建本 correction v3 文件。未执行任何被禁止操作。

在同一文件字节中嵌入其最终 raw SHA-256 会形成循环，因此最终 raw SHA-256 在文件冻结后于交付消息中报告。文件内 normalized self SHA 的复现规则为：把 `normalized_self_sha256=` 后紧随的 64 个十六进制字符替换为 64 个 ASCII `0`，保持其余最终 UTF-8 字节不变，再计算 SHA-256。

`normalized_self_sha256=b96e9e77318244d5b3124ecdd7f9c9c125dda96bb9e2eb6b4681d0d377aa3c4d`

`actual_final_raw_sha256=reported_out_of_band_after_final_write`

## 12. Readiness

`ready_for_independent_LightRAG_stage_C0_auxiliary_manifest_closure_correction_v3_review_only`
