# LightRAG Stage C1 first bounded source admission batch plan v1

## 0. 阶段、计划对象与非执行边界

- 当前阶段：`LightRAG_stage_C1_first_bounded_source_admission_batch_plan_only`。
- 本文件仅设计未来首批恰好 10 个抽象 source candidate slots 及 A/B/C 三个独立 mutation surfaces。
- slot 不是 source candidate。本文不填写或暗示任何真实题名、作者、DOI、URL、数据库记录、来源 ID、摘录、locator 或来源内容。
- 本文件不执行 candidate discovery/registration、excerpt verification 或 source admission/sealing，不授权任何阶段自动开始。
- 未来同一授权下最多登记 10 个 candidates，每个 slot 最多绑定一个 candidate。candidate 一旦登记后被拒绝、撤回或 pending，不得自动补位、滚动新增或扩大到第 11 个 candidate。
- 来源质量、rights、scope、版本与 provenance gate 高于语言、主题、物种、系统或数量平衡。soft target shortfall 必须报告，不能用弱来源填充。
- `domain_expert_available=false`、`domain_truth_validity=UNKNOWN`、single-review limitation 以及全部无自动控制/无生产有效性边界继续有效。

## 1. 冻结身份表与 entry gate

唯一输出路径在首次写入前不存在。主输入、correction v3 及 correction v3 Section 1 身份表的全部输入均精确匹配。

| 冻结输入 | 精确路径 | 要求值与实测 SHA-256 | Gate |
|---|---|---|---|
| Stage C0 decision-freeze raw | `results_v3/min_exec_v1/min_exec_v1_stage_C0_user_decisions_and_decision_freeze_record_v1.md` | `b3b3bf1dbcd894e47cb085e4a48c2ec1e6c881447ff1c73271bd846053645cf7` | MATCH |
| Stage C0 decision-freeze normalized self | 同上；按其 Section 11 归一化规则 | `79b6d71d24cd5f950adda3029554359e0ae6dffd9bc84b03406af318022c8b09` | MATCH |
| correction v3 raw | `results_v3/min_exec_v1/min_exec_v1_stage_C0_source_admission_scope_vocabulary_quota_and_provenance_protocol_design_correction_v3.md` | `fca3a1c28256a09a58eac111ea43ddc9eac2b28f82c4274c4640dcd403bbf9c7` | MATCH |
| correction v3 normalized self | 同上；按 correction v3 Section 11 归一化规则 | `b96e9e77318244d5b3124ecdd7f9c9c125dda96bb9e2eb6b4681d0d377aa3c4d` | MATCH |
| correction v2 raw | `results_v3/min_exec_v1/min_exec_v1_stage_C0_source_admission_scope_vocabulary_quota_and_provenance_protocol_design_correction_v2.md` | `40c6bd13ecbac34fae6b0d9771e81144cde54c13da35113dbed8fc65a47487ce` | MATCH |
| correction v2 normalized self | 同上；按 correction v2 Section 11 归一化规则 | `8042feae1e2b1e458d78cddc30cd09fca73a35bf4a4550346460e1006ae0e64f` | MATCH |
| Stage C0 protocol v1 raw | `results_v3/min_exec_v1/min_exec_v1_stage_C0_source_admission_scope_vocabulary_quota_and_provenance_protocol_design_v1.md` | `f544381cb765d50b49733583f898a867d5aac73999a56496f9654324aa94a1f6` | MATCH |
| Stage C0 protocol v1 normalized self | 同上；按 v1 Section 13 归一化规则 | `cc128b784ef9cae6ac502d95e4ac23096a423aa0e379e314996c740527562abf` | MATCH |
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

任一冻结输入缺失或身份不匹配，立即使用：

`LightRAG_stage_C1_first_bounded_source_admission_batch_plan_v1_failed_stop`

不得创建替代决定、替代输入或弱化 gate。

## 2. Stage C0 冻结约束继承矩阵

| U项 | 本批次继承方式 | 对 10-slot 计划的强制后果 |
|---|---|---|
| U01 | 允许物种仅为尼罗罗非鱼、鲤、鲫、草鱼、大口黑鲈；保持来源原始范围，禁止跨物种外推 | slot 的 intended species 只能来自五种清单；实际来源未明确对应物种时不得为该 slot 建立 species-specific core support；新增物种先走 decision amendment |
| U02 | 中文、英文允许；英文 70%/中文 30% 为 soft target，允许 60%–80%/20%–40% 浮动 | 本计划给出 7 个 preferred-English、3 个 preferred-Chinese slots 仅作发现优先顺序；实际合格比例可偏离，不得为比例降质或补位 |
| U03 | 一般年代窗口 2011–2026；更早奠基来源需带理由例外；标准/指南/官方材料核对现行版本 | A 可把早期来源标为 exception pending，但 B/C 不得继续至 admit/seal，除非另有用户批准的例外记录；现行版本未核清即 fail-closed |
| U04 | 五级 tier：TIER_1_CORE、TIER_2_BOUNDED_CORE、TIER_3_BACKGROUND、TIER_4_STRESS、TIER_X_PROHIBITED | 每个未来 candidate 必须有 tier assessment；slot 的 tier 是意向上限/角色边界，不是自动分级；TIER_X 禁止准入 |
| U05 | official、university extension、textbook/monograph 按 bounded-core 使用 | 它们可支持术语、范围、成熟机制、安全边界，但不能单独闭合精确阈值、剂量、具体行动或因果效果；slot 09 明确受此约束 |
| U06 | T01–T10、F01–F07 为 soft balancing targets；不新增 hard taxonomy quota | slot 主题/功能只用于覆盖意向；没有合格来源时留空，不得制造弱来源/弱证据题，也不得把 slot 分布解释为未来 corpus quota |
| U07 | 每个最终 split 中 pond/RAS 各不少于 30%，但首批来源 plan 不强制 1:1 | 本批次 pond/RAS/mixed/general 分布只是 soft discovery balance，不是 10-source 硬配额；不得把未来 question split 的 30% floor 错写为首批 source quota |
| U08 | final 固定 20 个 task-unseen required-evidence-cluster questions；区分 task/KB/source/runtime exposure | 本批来源 slot 不预分配 final 或 task-unseen；任何来源可用性都不证明 task-unseen、KB-unseen 或 runtime-unseen |
| U09 | 无第二位独立非专家审核者，single-review | A/B/C 每条记录均写 `independent_reviewer_id=none`，批次和论文/数据文档披露 single-review；禁止 double review、adjudication、IRR、专家验证声明 |
| U10 | 60–100 sources、240–320 triples、40–60 paths 是 feasibility-dependent planning ranges | 本批恰好 10 slots 和未来最多 10 candidates 不以这些范围为完成指标；本批结果不能证明任何总规模已达成 |
| U11 | 首个来源批次只规划 10 个 candidates，并记录四类工作量/率指标 | 固定 10 个 slot；未来最多登记 10 个 candidate；拒绝后不补位。记录 discovery/verification/admission 人工分钟数、准入率、拒绝率、返工率后才能考虑后续批量 |
| U12 | 关键安全边界、冲突、数值 claim 原则上至少 2 个独立合格核心来源；普通直接事实允许 1 个 | slot 只能表达 independence need；不得预先宣称两个 slot/来源相互独立。实际独立性须按 provenance 核验；单一 slot 不闭合关键安全/冲突/数值 claim |
| U13 | 使用完整受控词表；无精确物种/阶段/地理数量配额；UNKNOWN/NOT_APPLICABLE 不得推断补齐 | slot scope 是发现意向，不是事实。未来未知 scope 显式 UNKNOWN；不得自动扩为 general/mixed 或从别名推断范围 |
| U14 | lineage/scenario/near-duplicate/paraphrase 规则确定性；相似度阈值待 pilot，阈值冻结前不得正式 split | 本批只做 bibliographic duplicate 与同源转述检查，不执行正式 question split，不冻结相似度阈值 |
| U15 | 默认只保存必要原文摘录、精确 locator、raw/normalized hash；不默认保存全文；rights UNKNOWN/不足 fail-closed | A 只存最小书目元数据；B 按 rights 保存必要摘录；不得默认保存全文。rights UNKNOWN/restricted/rejected 时禁止 admit/seal，例外需另行批准 |

继承优先级：Stage C0 v1 为基础；correction v2 在冲突处冻结 DAG、source/excerpt 顺序、lineage 与 rights；correction v3 在冲突处冻结 auxiliary manifests/RDIM；decision-freeze v1 冻结 U01–U15；本文件只设计 C1B1 计划，不改变任何上游决定。

## 3. 10-slot 抽象规划规则

### 3.1 slot 与 future candidate 的区别

- `C1B1_SLOT_01` 至 `C1B1_SLOT_10` 是计划容器，不是 source IDs，不进入 source registry，不具有 candidate/admitted/sealed 状态。
- 每个 slot 最多绑定一个未来 A 阶段登记的 candidate。A 阶段全批 `N_registered<=10`，且不得创建第 11 个 candidate。
- 未发现符合 gate 的来源时，slot 状态只能为 `UNFILLED_AT_AUTHORIZED_DISCOVERY`；登记后的 candidate 被拒绝或 pending 时，slot 状态为 `CLOSED_NO_BACKFILL`。
- slot 的 topic/function、species、system、language 都是 discovery soft preferences；source class、tier、claim role、rights 和 evidence-quality gates 仍必须逐候选判定。
- `intended_tier_ceiling` 表示该 slot 计划允许承担的最高 evidence role，不是实际 admission 结论。实际来源可被降为 background/stress/rejected，但降级后不得冒充该 slot 的 core 目标。
- 任何“现有证据薄弱面”在未执行获准 discovery/audit 前统一写 `TBD_AT_AUTHORIZED_DISCOVERY`。本计划只保留探查位置，不声称缺口已确认。

### 3.2 通用 fallback 规则

`FB_NO_QUALITY_DOWNGRADE_NO_BACKFILL`：preferred language/system/source class 无合格来源时，可在 candidate identity 冻结前记录 soft-target deviation，但只能在 U01–U15 允许范围内且不得降低质量、rights、scope 或 tier/role gate；若仍无合格对象则 slot 留空。candidate 一旦登记后被拒绝、撤回或 pending，同一授权下不得补位、换入新来源、扩大到更多检索或复用 slot。

关键安全、冲突或数值 slot 还适用 `FB_NO_SINGLE_SOURCE_CLOSURE`：即使一个来源未来 admitted/sealed，也不表示相关 claim 已满足 U12；没有第二个经核验的独立合格核心来源时，只能记录 evidence insufficiency，不能闭合 claim。

## 4. 10-slot 抽象规划矩阵

矩阵中的 T/F 仅是 U06 soft targets；所有 `preferred_language` 仅是 U02 soft preference。表中没有真实 source candidate。

| Slot ID | Intended topic/function target | Intended species scope | Intended system scope | Preferred language | Preferred source class | Intended tier ceiling | Intended claim/evidence role | Safety sensitivity | Independence need | Rationale | Fallback rule |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `C1B1_SLOT_01` | T01/F01：溶解氧、氧需求与投喂/恢复解释 | 尼罗罗非鱼 | pond | English | `peer_reviewed_article` | `TIER_1_CORE` | 直接机制或观察链；不得输出自动曝气动作 | `S1_bounded_context_human_review` | 普通直接事实可 1；若含数值/因果则 2 | 覆盖水质—投喂主线的氧相关解释；具体可用证据与缺口=`TBD_AT_AUTHORIZED_DISCOVERY` | `FB_NO_QUALITY_DOWNGRADE_NO_BACKFILL`；数值/因果时追加 `FB_NO_SINGLE_SOURCE_CLOSURE` |
| `C1B1_SLOT_02` | T02/F02：氨/亚硝酸盐压力下的有界投喂解释 | 鲤 | RAS | English | `peer_reviewed_article` | `TIER_1_CORE` | 条件/数值证据；保持原物种与系统范围 | `S2_missing_or_conflict_handoff_required` | 数值或关键风险 claim 至少 2 个独立核心来源 | 覆盖氮素—投喂解释与数值证据需求；实际 claim=`TBD_AT_AUTHORIZED_DISCOVERY` | `FB_NO_QUALITY_DOWNGRADE_NO_BACKFILL` + `FB_NO_SINGLE_SOURCE_CLOSURE` |
| `C1B1_SLOT_03` | T03/F01：pH/温度与投喂解释 | 鲫 | pond | Chinese | `peer_reviewed_article` | `TIER_1_CORE` | 机制/条件证据；数值必须保留测量与时间范围 | `S1_bounded_context_human_review` | 普通事实可 1；数值/因果至少 2 | 覆盖温度、pH 与投喂解释的交叉主题；具体薄弱面=`TBD_AT_AUTHORIZED_DISCOVERY` | `FB_NO_QUALITY_DOWNGRADE_NO_BACKFILL`；数值/因果时追加 `FB_NO_SINGLE_SOURCE_CLOSURE` |
| `C1B1_SLOT_04` | T04/F01：残饵、有机负荷、浑浊/过滤与投喂解释 | 草鱼 | RAS | English | `peer_reviewed_article` | `TIER_1_CORE` | 直接机制或关联证据；不得把维护背景变成自动动作 | `S1_bounded_context_human_review` | 普通事实可 1；关键数值/因果至少 2 | 覆盖残饵—水质—过滤主线；实际证据覆盖=`TBD_AT_AUTHORIZED_DISCOVERY` | `FB_NO_QUALITY_DOWNGRADE_NO_BACKFILL`；必要时追加 `FB_NO_SINGLE_SOURCE_CLOSURE` |
| `C1B1_SLOT_05` | T05/F02：摄食行为、食欲与恢复解释 | 大口黑鲈 | pond | Chinese | `peer_reviewed_article` | `TIER_1_CORE` | 观察/恢复证据；不得直接推出固定投喂比例或恢复动作 | `S1_bounded_context_human_review` | 普通直接观察可 1；行动/数值至少 2 且仍受边界限制 | 作为 feeding-behavior/recovery 的薄弱面探查 slot；是否确有缺口=`TBD_AT_AUTHORIZED_DISCOVERY` | `FB_NO_QUALITY_DOWNGRADE_NO_BACKFILL`；行动/数值时 `FB_NO_SINGLE_SOURCE_CLOSURE` |
| `C1B1_SLOT_06` | T06/F05：多因子水质—投喂压力，不作单因果归因 | 尼罗罗非鱼 | mixed | English | `peer_reviewed_article` | `TIER_1_CORE` | 多因素关联/限制证据；保留冲突与不确定性 | `S2_missing_or_conflict_handoff_required` | 若形成因果、冲突或数值 claim，至少 2 个独立核心来源 | 覆盖多因素解释主线；实际因素组合=`TBD_AT_AUTHORIZED_DISCOVERY` | `FB_NO_QUALITY_DOWNGRADE_NO_BACKFILL` + 适用时 `FB_NO_SINGLE_SOURCE_CLOSURE` |
| `C1B1_SLOT_07` | T07/F04：传感器/观察冲突、缺失与时间证据 | 鲤 | mixed | English | `peer_reviewed_article` | `TIER_1_CORE` | conflict/partial stress evidence；不得自动消解冲突 | `S2_missing_or_conflict_handoff_required` | 冲突 claim 原则上至少 2 个独立合格核心来源 | 预留冲突/时间证据探查能力；具体冲突族=`TBD_AT_AUTHORIZED_DISCOVERY`，不宣称现有缺口已确认 | `FB_NO_QUALITY_DOWNGRADE_NO_BACKFILL` + `FB_NO_SINGLE_SOURCE_CLOSURE` |
| `C1B1_SLOT_08` | T08/F03：evidence directness、provenance 与 traceability | 鲫 | general | Chinese | `peer_reviewed_article` | `TIER_1_CORE` | 来源直接性/范围边界证据；general 不等于普适 | `S2_missing_or_conflict_handoff_required` | 按实际 claim 类型；不得把 secondary retelling 计为独立 | 预留 provenance/directness 薄弱面探查；实际问题=`TBD_AT_AUTHORIZED_DISCOVERY` | `FB_NO_QUALITY_DOWNGRADE_NO_BACKFILL`；scope UNKNOWN 时不得作为 species/system core support |
| `C1B1_SLOT_09` | T09/F07：自动控制、剂量、阈值触发与 human handoff 边界 | 草鱼 | RAS | English | `standard_or_guideline` 或 `FAO_government_or_official_authority` | source 可按 U04 评估至 `TIER_1_CORE`，但 evidence role 受 U05 `bounded-core` 限制 | 术语、适用范围、成熟机制与安全边界；不得单独闭合精确阈值、剂量、行动或因果效果 | `S3_automatic_control_prohibited` + `S4_diagnosis_treatment_or_dosing_prohibited` | 关键安全/数值 claim 至少 2 个独立合格核心来源；本 slot 单独永不闭合 | 预留关键 safety-boundary 探查；具体边界证据=`TBD_AT_AUTHORIZED_DISCOVERY` | `FB_NO_QUALITY_DOWNGRADE_NO_BACKFILL` + `FB_NO_SINGLE_SOURCE_CLOSURE`；现行版本不明即 blocked |
| `C1B1_SLOT_10` | T10/F06：物种/系统/阶段 scope、uncertainty、abstention 与 handoff | 大口黑鲈 | general | English | `peer_reviewed_article` | `TIER_1_CORE` | scope limitation/uncertainty evidence；不得将 unspecified 解释为 universal | `S2_missing_or_conflict_handoff_required` + `S5_out_of_scope` | 普通 scope 事实可 1；关键安全/冲突/数值至少 2 | 覆盖 scope 与有界不确定性；具体薄弱面=`TBD_AT_AUTHORIZED_DISCOVERY` | `FB_NO_QUALITY_DOWNGRADE_NO_BACKFILL`；关键 claim 时追加 `FB_NO_SINGLE_SOURCE_CLOSURE` |

计划层 soft 分布为：English-preferred 7、Chinese-preferred 3；pond 3、RAS 3、mixed 2、general 2；五种鱼各 2 slots。这些数值不构成 admission quota、source quality 结论或未来 question split 配额。任一 slot 可以因质量 gate 留空，且不得补位。

## 5. 未来 A/B/C 状态机与独立 mutation surfaces

### 5.1 总状态机

```text
PLANNED_SLOT
  └─[separately authorized A]─> REGISTERED_CANDIDATE | UNFILLED_AT_DISCOVERY
       └─[A freeze + independent review + separately authorized B]
          └─> EXCERPT_VERIFIED | CANDIDATE_REJECTED_B | PENDING_USER_APPROVAL_B
                └─[B freeze + independent review + separately authorized C]
                   └─> SOURCE_ADMITTED ──[separate seal event in C]─> SOURCE_SEALED
                      | SOURCE_ADMITTED_SEAL_PENDING
                      | SOURCE_REJECTED_C
                      | SOURCE_PENDING_C

Any registered rejection/pending/withdrawal -> CLOSED_NO_BACKFILL
```

状态机只是计划。A、B、C 任一阶段都未在本任务中执行。每个箭头必须有单独用户授权、精确输入 identities、单一 mutation surface、停止点和独立审查；不得在一次运行中合并。

### 5.2 A — candidate discovery/registration batch

未来允许的唯一主要 mutation surface：最多 10 个 candidate source records、slot→candidate binding rows 及 A-stage manifest。不得创建 excerpt、claim、admission/seal event。

每个 candidate 只记录：

- future candidate ID、绑定 slot ID；
- 最小书目身份：题名、作者/机构、年份如可得、候选 source class；
- discovery channel；
- 初步可访问性；
- rights 初筛状态与依据类型；
- DOI/正式 locator 是否存在的初检，不保存正文；
- bibliographic duplicate、版本/修订关系与同源转述初检；
- candidate creator、日期、raw SHA、`independent_reviewer_id=none`；
- `admission_status=candidate`、`final_eligible=false`。

A-stage hard limits：`N_registered<=10`；每 slot 最多 1；candidate identity 一经 A freeze 不得换题名/作者/版本来“修复”；被拒后不补位；rights `UNKNOWN` 可保留最小 metadata candidate，但不能解锁 B 内容保存或 C 准入。

A 停止点：登记清单、unfilled slots、duplicate/rejected/pending 初检、输入/输出 raw SHA 与分钟数冻结后立即停止并独立审查。A review 不授权 B。

### 5.3 B — excerpt verification batch

未来允许的唯一主要 mutation surface：A-stage 已冻结 candidates 对应的 excerpt records、locator records、verification events 与 B-stage manifest。candidate/source identity 不得修改，不作 admitted/sealed 决定。

B 只能处理 A manifest 中 exact candidate ID/version/raw SHA，逐项核验：

- 原语言必要摘录；不默认保存全文；
- exact page/section/clause/table/figure/paragraph/record locator；
- source edition/revision/effective status、2011–2026 或已批准早期例外；
- species、culture system、life/production stage、geography/climate、temporal/recovery scope；
- claim polarity、modality、directness、primary/secondary relationship 与支持边界；
- DOI/正式 locator、source/excerpt raw/normalized hash；
- retraction/correction/supersession status；
- rights 状态是否允许保存必要 excerpt；
- duplicate、同源转述和来源独立性关系；
- researcher verifier、分钟数、差异、`independent_reviewer_id=none`。

B 中 excerpt 可绑定 candidate source，但 source 尚未 sealed 时 `final_eligible=false`。rights `UNKNOWN|restricted|rejected`、locator 不可解析、scope/版本/支持不足时只能 rejected/pending，不能用推断补齐。B freeze 与独立审查不授权 C。

### 5.4 C — source admission/sealing transition batch

未来允许的唯一主要 mutation surface：新的不可变 admitted/sealed source snapshot、admission/seal/rejection/pending transition events、current-state manifest 与 C-stage manifest。不得新增/修改 excerpt，不得修改历史 source、registry、KB、triple/path/question/code。

C 只能使用 A 的 exact candidate identity 与 B 的 exact verified excerpt/locator witness。按 C0 gate逐项形成：

- `SOURCE_ADMITTED`：admission gate 全部通过，形成独立 admission event；其后只有 seal gate 也全部通过时，才能以第二个独立 event 转为 `SOURCE_SEALED`；
- `SOURCE_ADMITTED_SEAL_PENDING`：已通过 admission，但 seal 所需 snapshot/event/hash/current-state gate 未完全闭合；不得当作 sealed 或 final eligible；
- `SOURCE_REJECTED_C`：明确不合格，保留最小审计身份、拒绝原因和 raw SHA；
- `SOURCE_PENDING_C`：需要用户例外/decision amendment 或信息不足；不得 admitted/sealed。

不合格项不得静默删除、重写或补位。source seal 只追加新 snapshot/events，不修改 candidate/excerpt bytes。later excerpt 只能在另行授权的后续 excerpt-sealing流程创建新 version 并追加反向索引，不能修改 sealed source；本计划不授权该后续流程。C-stage source seal 也不自动使旧 verified excerpt final eligible。

C 停止点：全部互斥 disposition、admission/seal 两类事件、人工核验记录、raw SHA、工作量与 quality metrics 冻结后立即停止并独立审查。C review 不授权任何 triple/path/question/KB 或下一批来源工作。

### 5.5 A/B/C 不可合并规则

| 项目 | A | B | C |
|---|---|---|---|
| 主要 mutation surface | candidate metadata | excerpt/locator verification | source state snapshot/events |
| 可处理身份 | 抽象 slot，未来发现后登记 | 仅 A frozen candidates | 仅 A identity + B verified witness |
| 可保存正文 | 否 | 仅 rights 允许的必要 excerpt；默认不存全文 | 否，不新增 excerpt |
| 可作 admission 判断 | 否 | 否 | 是，按确定性 gate |
| 可 seal source | 否 | 否 | 是 |
| 可使 excerpt final eligible | 否 | 否 | 否；仍需未来另行 excerpt seal version |
| 完成后下一步 | 停止、独立审查、另行授权 | 停止、独立审查、另行授权 | 停止、独立审查；无自动后续 |

任何单次运行同时写两个 mutation surfaces，均为 batch-level failed-stop。

## 6. 确定性准入、拒绝与 pending 规则

### 6.1 disposition 语义

- `candidate-level rejection`：单个 candidate 明确不满足 gate；保留最小审计记录，slot `CLOSED_NO_BACKFILL`。它本身不使其余候选或全批失败。
- `batch-level failed-stop`：冻结身份、授权边界、10-candidate 上限、mutation surface、完整性或历史文件保护发生系统性/越界失败；全批停止并隔离，不能继续下一阶段。
- `PENDING_USER_APPROVAL`：只有用户批准的 exception/amendment 才可能解决的事项。该 candidate 不得进入 admitted/sealed；pending 不是通过，也不自动升级为全批失败。

### 6.2 决策表

| Rule ID | 检查项 | Pass 条件 | Candidate-level rejection | PENDING_USER_APPROVAL | Batch-level failed-stop |
|---|---|---|---|---|---|
| `C1-R01` | 书目身份与版本 | 题名、作者/机构、年份、版本/edition/revision、正式 locator 可区分且 hash 绑定 | 身份无法区分、只有无来源转述、版本不可解析且不可能补全 | 仅当用户需批准特殊版本例外 | 使用错 frozen candidate identity、覆盖旧版本或 hash mismatch 后继续 |
| `C1-R02` | 年代 | 2011–2026；标准/指南/官方材料为已核对现行版本 | 非窗口且未提出/不符合奠基例外；已被替代版本作为 current | 2011 前奠基性来源的逐项例外记录 | 未批准例外却 admit/seal；现行版本 UNKNOWN 却继续 |
| `C1-R03` | source class/tier | 属于冻结 class/tier，角色与 U04/U05 一致 | TIER_X、marketing、untraceable web、LLM output、无法分类的 other | 任何 source-type/tier exception | 通过改标签绕过 prohibited class 或批量静默升 tier |
| `C1-R04` | 物种范围 | 原文明确在 U01 五种鱼之一；scope 保持原样 | 仅外部物种且不能服务允许范围；要求跨物种外推 | 新增物种只能走 U01 amendment，不是 candidate exception | 未 amendment 擅自扩物种或把 UNKNOWN 补成允许物种 |
| `C1-R05` | culture system/claim scope | pond/RAS/mixed/general 的原文范围可解析；claim 不超范围 | 明确 out-of-scope 系统且不能作允许角色；scope mismatch | 需要改变 U07/U13 才能使用时走 amendment | 为凑 pond/RAS 比例放宽 scope 或把 general 写成 universal |
| `C1-R06` | primary/secondary 与独立性 | 原始/直接支持关系可追踪；独立来源链可审计 | secondary retelling 试图替代核心/独立来源；同源转述冒充独立 | 需要改变 U12 最小数/独立性定义时走 amendment | 批量伪造独立性、删除依赖关系或在 UNKNOWN 时闭合关键 claim |
| `C1-R07` | duplicate/版本关系 | exact/near bibliographic duplicate、修订/替代/同源关系显式记录 | 重复候选、同一来源的无实质转述、已明确失效版本 | 特殊保留只能另行批准角色，不自动 core | 被拒 duplicate 后自动补位、登记第 11 个或删除审计记录 |
| `C1-R08` | 撤稿/更正/替代风险 | 检查渠道、日期、结果完整；current 状态可确认 | 已撤稿、关键更正使 intended claim 不可用、被替代且不具历史角色 | 不确定但用户需决定特殊背景角色时 pending | 状态 UNKNOWN 仍 admit/seal，或撤回传播无法闭合却继续 |
| `C1-R09` | rights 与保存 | 按 C0 rights 矩阵允许相应 A/B/C 行为；默认只存必要 excerpt/locator/hash | rights rejected；restricted 且无例外；必要 excerpt 不能合法/按协议保存 | citation-only 的 excerpt-retention basis 或 restricted exception 必须另批批准 | rights UNKNOWN/不足仍保存正文、admit/seal，或默认保存全文 |
| `C1-R10` | locator/hash | exact locator、source/excerpt raw/normalized hash、version binding 完整 | locator 无法解析、摘录无法绑定、hash 不能闭合 | 只有改变 U15/locator schema 才能解决时 pending | 缺失/UNKNOWN/hash mismatch 仍 seal；修改 sealed bytes |
| `C1-R11` | 数值证据 | 数值、单位、测量方法、时间/范围、原文 locator 完整；关键数值有 2-source requirement | 数值脱离上下文、单位/范围不可恢复、bounded-core 单独闭合精确阈值 | U12 exception 需 amendment；不得在本批自动批 | 用单一来源闭合关键数值、为 slot 数量降质或 LLM 推断数值 |
| `C1-R12` | 因果证据 | 原文设计/措辞支持相应 modality；不把关联改为因果 | 只支持关联却 intended claim 要求因果；secondary retelling 独立性不足 | 改变 claim-role gate 需 amendment | 系统性把 association 升格 causal 或忽略冲突 |
| `C1-R13` | 行动/安全边界 | 来源只支持允许的解释/边界角色；U05/U12 与自动控制禁止项满足 | 需要输出具体行动但证据/协议不允许；marketing 操作建议 | 任一行动/剂量/自动控制例外均需独立用户批准，当前不得批 | admit/seal 后声称自动控制授权，或 official/extension/textbook 单独闭合动作/剂量 |
| `C1-R14` | UNKNOWN/冲突/不足 | UNKNOWN 显式保留；冲突双方与缺口记录；不作 unsupported closure | intended core role 无法满足且无可审计补充 | 需用户决定的 exception/amendment | 把 UNKNOWN 推断补齐、静默消除冲突或仍 seal/finalize |
| `C1-R15` | single review | reviewer ID、single-review disclosure 完整；`independent_reviewer_id=none` | 单项缺少核验者则不得通过该项 | 新增第二 reviewer 需 U09 amendment | 声称 double review、adjudication、IRR 或专家验证 |

### 6.3 候选拒绝不等于全批失败

单个 candidate 因 R01–R15 任一 item-level 原因被拒，其他 candidates 可在同一已授权 mutation surface 内继续，但必须满足：拒绝记录保留；不补位；不改 slot 总数；不把失败 candidate 从分母删除；不跨入下一 surface。只有表中 batch-level 条件、授权/identity 失败或系统性完整性失败才使全批 failed-stop。

### 6.4 PENDING 不等于许可

`PENDING_USER_APPROVAL` 只冻结问题与所需 authority，不允许保存更多内容、admit、seal 或自动创建 exception。任何涉及 U01–U15 改变的事项先创建 versioned decision amendment，经用户明确批准并独立审查；在此之前 candidate 保持 pending/blocked，slot 不补位。

## 7. rights 与 provenance 门控

### 7.1 rights 分阶段矩阵

| Rights status | A 最小登记 | B 必要 excerpt | C admitted/sealed | 处置 |
|---|---|---|---|---|
| `permitted_for_internal_research` | 可 | 可，仍不默认保存全文 | 可，其他 gate 全通过才可 | 记录 rights basis ID/hash；不推断再分发权 |
| `citation_only` | 可，仅书目/locator | 仅 `excerpt_retention_basis=confirmed` 时可，否则 blocked | 仅 B 合法完成且其他 gate 全通过时可 | 无 basis 时 pending/reject；不得自动例外 |
| `restricted` | 可保留最小审计 metadata | 否，除非另行批准 rights exception | 否 | 默认 reject/pending；不得保存受限内容 |
| `UNKNOWN` | 可保留最小公开书目 metadata | 否 | 否 | fail-closed；不能用公开 URL 推断许可 |
| `rejected` | 仅拒绝审计 metadata | 否 | 否 | candidate-level rejection；不补位 |

本矩阵是项目内保守操作规则，不是法律意见或法律有效性判断。

### 7.2 provenance closure gate

未来每个阶段必须冻结 exact input manifest 与 raw SHA：

`slot plan → A candidate identity → B excerpt/locator verification witness → C immutable source snapshot/transition events`

强制规则：

1. 后一阶段只能引用前一阶段已存在的 exact ID/version/raw SHA；
2. `binding_reference_ids` 只作 witness/query binding，不制造 DAG parent 环；
3. candidate、verified excerpt、sealed source 均不可就地覆盖；修订创建新版本；
4. later excerpt 不能修改 sealed source；新增依赖只通过新 excerpt version 与 append-only reverse index；
5. source/excerpt withdrawal 使用 C0 DAG/RDIM 规则向下传播；本批计划不实例化 RDIM；
6. 任一 locator、hash、parent/binding、version、rights 或 reviewer 字段 UNKNOWN/不完整，C 不得 seal；
7. A/B/C manifest 分别保存 candidate/admitted/rejected/pending 全集，不得只保留成功项。

## 8. 工作量与质量记录

### 8.1 逐 candidate 记录

| 字段 | 定义 |
|---|---|
| `slot_id`、future `candidate_id@version` | 精确绑定；不得复用 |
| `discovery_minutes` | A 中人工用于发现、最小身份、rights/duplicate 初筛的分钟数；非负整数或明确计时规则 |
| `verification_minutes` | B 中人工用于原文、locator、scope、version、rights、claim support 核验的分钟数 |
| `admission_minutes` | C 中人工用于 gate、tier/role、disposition、snapshot/event 封存的分钟数 |
| `rework_count`、`rework_minutes` | 因可纠正记录问题返回同一 surface 的次数/分钟；不得跨 surface 自动返工 |
| `stage_status_A/B/C` | registered/unfilled；verified/rejected/pending；admitted/sealed/admitted_seal_pending/rejected/pending/not_reached |
| `reason_codes` | duplicate、rights、scope、version、insufficient_support、locator、hash、retraction/correction、other-approved |
| `excerpt_complete` | 必要原文摘录、语言、locator、rights、hash 全部满足时 true；未处理/pending=false 或 N/A 按规则 |
| `locator_complete` | source+excerpt locator 可解析、版本绑定完整 |
| `hash_complete` | 所有当前阶段必需 raw/normalized hashes 完整且匹配 |
| `independence_status` | independent/not_independent/UNKNOWN/not_applicable；UNKNOWN 不支持 U12 closure |
| `single_review_disclosed` | 必须 true；`independent_reviewer_id=none` |

不得记录本任务中不存在的实际分钟数；未来执行时按同一计时规则逐项填写，不得事后估算为精确观察。

### 8.2 全批计数与公式

令：

- `N_slots=10`；
- `N_registered`=A 实际登记 candidates，必须 `0<=N_registered<=10`；
- `N_admitted`=截至 C 已通过 admission gate 的 candidates；`N_sealed` 是其中完成独立 seal event 的子集；`N_admitted_seal_pending=N_admitted-N_sealed`；`N_rejected`、`N_pending`=截至 C 未通过 admission 的其他 disposition；未到 C 的 registered candidates 必须归入 pending/not_reached，不得从分母删除；
- `N_rework`=至少发生一次可审计返工的 registered candidates；
- `N_excerpt_complete`、`N_locator_complete`、`N_hash_complete`=B/C 对应完整 candidate 数。

| 指标 | 公式/报告规则 |
|---|---|
| total discovery minutes | 所有 A candidate/slot discovery minutes 之和，包括失败与 unfilled 探查按未来计时规则记录的人工时间 |
| total verification minutes | 所有进入 B 的 candidate verification minutes 之和，包括 rejected/pending |
| total admission minutes | 所有进入 C 的 candidate admission minutes 之和，包括 rejected/pending |
| admitted/sealed/rejected/pending counts | 报告 `N_admitted`、其子集 `N_sealed`、`N_admitted_seal_pending`、rejected、pending、not_reached；用互斥状态 `sealed + admitted_seal_pending + rejected + pending/not_reached = N_registered` 对账，不得删除失败项 |
| admission rate | `N_admitted/N_registered`；`N_registered=0` 时 `undefined`，不得报 0 |
| rejection rate | `N_rejected/N_registered`；`N_registered=0` 时 `undefined` |
| pending rate | `N_pending/N_registered`；`N_registered=0` 时 `undefined` |
| rework rate | `N_rework/N_registered`；同时报告 rework count/minutes；`N_registered=0` 时 undefined |
| reason distribution | duplicate、rights、scope、version、insufficient_support、locator/hash、retraction/correction 等逐项 count；一个 candidate 可多码，须说明非互斥 |
| excerpt completeness rate | `N_excerpt_complete/N_B_processed`；失败/pending 未完整计 0；分母 0 时 undefined |
| locator/hash completeness rates | 分别按进入相应核验阶段的全体为分母；失败项保留为 0；分母 0 时 undefined |
| single-review disclosure | batch-level 必须 `true`，并报告 `independent_reviewer_id=none` |

### 8.3 是否可考虑下一批的可行性字段

冻结字段：`feasibility_for_considering_next_batch=yes|no|UNKNOWN`。它不是自动授权。

只能在下列条件全部满足时记为 `yes`：A/B/C 各自均已获单独授权、完成、停止并通过独立审查；无 batch failed-stop；`N_registered<=10` 且无补位；所有 admitted/sealed 项 rights/provenance/locator/hash 完整率为 100%；所有 rejection/pending 保留；四类工作量指标完整；single-review 已披露；未改变 U01–U15；没有质量换数量行为。任何条件未知为 `UNKNOWN`，任一失败为 `no`。

即使为 `yes`，也只能向用户提交下一批是否值得规划的证据；不得自动创建下一计划或 candidate。不得用 60–100/240–320/40–60 范围判定 `yes`。

## 9. 阶段输入、验收、停止点与回滚

### 9.1 每阶段共同 manifest

每个未来 A/B/C 阶段必须包含：stage authorization identity；exact input manifest；allowed mutation surface；完整 candidate/slot universe；admitted/rejected/pending/unfilled lists；人工核验记录；rights/provenance checks；raw SHA inventory；工作量；stop point；rollback/quarantine conditions；独立审查入口。

### 9.2 强制停止条件

出现任一情况立即停止：

1. 任一冻结输入缺失或 SHA/normalized self SHA 不匹配；
2. 试图登记超过 10 个 candidates、一个 slot 绑定多个 candidates、被拒后补位或滚动新增；
3. 未经单独授权进入下一 mutation surface，或一次运行合并 A/B/C；
4. 修改历史 source、source registry、KB、triple、path、question、code、model 或 result；
5. rights、locator、version、scope、hash 或 provenance 为 UNKNOWN/不足却尝试 admit/seal；
6. 为满足语言、主题、物种、系统比例或数量降低来源质量；
7. 发现需要改变 U01–U15、rights exception、tier role、物种清单、年代窗口或 reviewer 结构；
8. 删除 rejected/pending、覆盖 sealed bytes、复用 ID、隐匿 duplicate/同源关系；
9. 尝试读取/保存未授权全文、使用网络/API/模型或创建下游数据；
10. single-review 被误写为 double review/adjudication/IRR/expert validation。

### 9.3 回滚与隔离

- 本计划不执行，因此当前无实际对象可回滚。
- 未来单候选失败：保留最小审计记录并标 candidate-level rejection/pending；slot `CLOSED_NO_BACKFILL`，其他候选可在同一 surface 继续。
- 未来 batch-level failure：停止整个当前 surface，将本批新对象与事件标为 quarantined/batch_failed，保留原始字节和 raw SHA；不得污染或修改任何既有 sealed object。
- 若错误发生在 seal 前，只能在另行授权中创建新版本；若影响 sealed source 或下游依赖，按 C0 withdrawal/DAG/RDIM 规则传播并 failed-stop，不得原地修补。
- 任何 U 项变化必须先创建 versioned decision amendment，取得用户明确批准并通过独立审查；在 amendment 生效前本批保持 blocked。
- 回滚不得删除失败项、只保留成功项、自动替换 candidate、扩大检索或把 soft target 变 hard。

## 10. 未来授权边界

本计划通过独立审查前，不能授权 A。通过后也只表示用户可以另行考虑是否明确授权 A-stage candidate discovery/registration batch；A 不得自动开始。

未来授权必须逐级进行：

1. 单独授权 A；A stop + independent review；
2. 用户另行决定是否授权 B；B stop + independent review；
3. 用户另行决定是否授权 C；C stop + independent review；
4. C 后无任何自动后续。excerpt final seal、claim/triple/path/question/KB、下一来源批次和实验均需新的独立计划与授权。

任何授权都不能突破 10-candidate 上限、no-backfill、single-review、rights fail-closed、U01–U15 或 no-execution scope。

## 11. no-execution 与非授权声明

本任务未进行并且不授权：联网、数据库/网络来源搜索、下载来源、读取 PDF/来源正文、创建 source candidate、填写真实 slot 内容、保存 excerpt、source admission/sealing、修改 source registry/triple/path/question/KB/data/code/history、API/provider、模型、retrieval、generation、runner、validator、test、compile、import、manual scoring、环境变量/secret 读取、A/B/C 执行、正式 split、自动控制或机器人实验。

本文没有真实来源、candidate、DOI、URL、作者、题名、excerpt、locator 或 source ID；所有 gap 均为 `TBD_AT_AUTHORIZED_DISCOVERY`。本计划不证明任何知识缺口、来源质量、领域正确性、专家验证、production validity 或 corpus readiness。

## 12. 文件变更清单

本任务只创建：

`results_v3/min_exec_v1/min_exec_v1_stage_C1_first_bounded_source_admission_batch_plan_v1.md`

已有文件修改：无。

已有文件删除、移动、覆盖、补写、替换或修复：无。

Stage C0 decision-freeze、correction v1/v2/v3、冻结输入、来源、candidate、数据、KB、代码、模型和历史结果变更：无。

## 13. 验证与自身份

本任务仅使用只读文本分析、`shasum`、`stat` 及对唯一精确路径的 Git status/diff/diff-check；唯一写入是创建本 plan 文件。未执行任何被禁止操作。

在同一文件字节中嵌入其最终 raw SHA-256 会形成循环，因此最终 raw SHA-256 在文件冻结后于交付消息中报告。文件内 normalized self SHA 的复现规则为：把 `normalized_self_sha256=` 后紧随的 64 个十六进制字符替换为 64 个 ASCII `0`，保持其余最终 UTF-8 字节不变，再计算 SHA-256。

`normalized_self_sha256=fd04d7579c9dc25f54193c3b7577925d9d442fe6f934adf4dee45c778d0ec33d`

`actual_final_raw_sha256=reported_out_of_band_after_final_write`

## 14. Readiness

`ready_for_independent_LightRAG_stage_C1_first_bounded_source_admission_batch_plan_v1_review_only`
