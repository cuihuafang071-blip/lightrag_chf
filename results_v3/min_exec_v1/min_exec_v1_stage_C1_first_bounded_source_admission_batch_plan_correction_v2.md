# LightRAG Stage C1 first bounded source admission batch plan correction v2

## 0. 阶段、修正闭集与非执行边界

- 当前阶段：`LightRAG_stage_C1_first_bounded_source_admission_batch_plan_correction_v2_only`。
- 本文件只关闭 Stage C1 plan v1 的 A-stage 状态/计数/no-backfill 缺口与 species-scope 决策缺口；不改变 U01/U13，不新增研究选择。
- 本文件不执行 candidate discovery/registration，不进入 A/B/C，不创建真实 candidate、source、excerpt、claim 或任何下游对象。
- Stage C1 plan v1 除 Section 2 所列精确条款外全部继承；冲突时以本 correction v2 为准。
- 恰好 10 个抽象 slots、未来同一 A 授权最多 10 个 candidate identities、A/B/C 独立授权与独立审查、no-backfill、soft targets、rights/provenance fail-closed、single-review、excerpt final-eligibility 边界及无自动后续均继续有效。

## 1. 冻结身份表与 entry gate

唯一输出路径在首次写入前不存在。主输入、decision-freeze v1、correction v3 及其冻结身份链全部只读核验并精确匹配。

| 冻结输入 | 精确路径 | 要求值与实测 SHA-256 | Gate |
|---|---|---|---|
| Stage C1 plan v1 raw | `results_v3/min_exec_v1/min_exec_v1_stage_C1_first_bounded_source_admission_batch_plan_v1.md` | `b0576444c1b31f53737ecd2d2a176faea32607d1dc5a91c1e4fac10c8cc4692a` | MATCH |
| Stage C1 plan v1 normalized self | 同上；按其 Section 13 归一化规则 | `fd04d7579c9dc25f54193c3b7577925d9d442fe6f934adf4dee45c778d0ec33d` | MATCH |
| Stage C0 decision-freeze raw | `results_v3/min_exec_v1/min_exec_v1_stage_C0_user_decisions_and_decision_freeze_record_v1.md` | `b3b3bf1dbcd894e47cb085e4a48c2ec1e6c881447ff1c73271bd846053645cf7` | MATCH |
| Stage C0 decision-freeze normalized self | 同上；按其 Section 11 归一化规则 | `79b6d71d24cd5f950adda3029554359e0ae6dffd9bc84b03406af318022c8b09` | MATCH |
| correction v3 raw | `results_v3/min_exec_v1/min_exec_v1_stage_C0_source_admission_scope_vocabulary_quota_and_provenance_protocol_design_correction_v3.md` | `fca3a1c28256a09a58eac111ea43ddc9eac2b28f82c4274c4640dcd403bbf9c7` | MATCH |
| correction v3 normalized self | 同上；按其 Section 11 归一化规则 | `b96e9e77318244d5b3124ecdd7f9c9c125dda96bb9e2eb6b4681d0d377aa3c4d` | MATCH |
| correction v2 raw | `results_v3/min_exec_v1/min_exec_v1_stage_C0_source_admission_scope_vocabulary_quota_and_provenance_protocol_design_correction_v2.md` | `40c6bd13ecbac34fae6b0d9771e81144cde54c13da35113dbed8fc65a47487ce` | MATCH |
| correction v2 normalized self | 同上；按其 Section 11 归一化规则 | `8042feae1e2b1e458d78cddc30cd09fca73a35bf4a4550346460e1006ae0e64f` | MATCH |
| Stage C0 protocol v1 raw | `results_v3/min_exec_v1/min_exec_v1_stage_C0_source_admission_scope_vocabulary_quota_and_provenance_protocol_design_v1.md` | `f544381cb765d50b49733583f898a867d5aac73999a56496f9654324aa94a1f6` | MATCH |
| Stage C0 protocol v1 normalized self | 同上；按其 Section 13 归一化规则 | `cc128b784ef9cae6ac502d95e4ac23096a423aa0e379e314996c740527562abf` | MATCH |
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

任一身份后续缺失或不匹配，立即使用：

`LightRAG_stage_C1_first_bounded_source_admission_batch_plan_correction_v2_failed_stop`

不得创建替代输入、替代决定或绕过 gate。

## 2. v1 被 supersede 的精确条款

下表仅替换所列语义；其余 v1 条款继续有效。

| v1 位置 | 被 supersede 的语义 | correction v2 的规范替代 |
|---|---|---|
| Section 2，U01/U13 行 | 只给出允许物种与 UNKNOWN 原则，未闭合 mixed/general/external/UNKNOWN/new-species 六类处置 | 以本文件 Section 5 的互斥决策表为唯一规范 |
| Section 3.1 | `registered/unfilled/CLOSED_NO_BACKFILL` 未形成穷尽 A 终态，且未区分有无 candidate identity | 以 Section 3 的五种 A 终态、identity-consumption 与 freeze 规则替代 |
| Section 3.2 | 通用 fallback 未精确定义 candidate identity 冻结点及 unfilled freeze 后处理 | 以 Sections 3.2、3.5 的 permanent slot consumption/no-backfill 规则替代 |
| Section 4，Slots 08–10 | `general` 可能混淆 system-general 与 species-general；Slot 09 的草鱼 scope 与 official/standard bounded role 未完全闭合 | 以 Section 6 的逐 slot 限定替代；topic/language/system soft preference不变 |
| Sections 5.1–5.2 | A 只有 `REGISTERED_CANDIDATE/UNFILLED`，拒绝、pending、withdrawn 与 B gate 不闭合 | 以 Sections 3–4 的状态机、A manifest 与 B input gate 替代 |
| Sections 6.1、6.3、6.4 | rejection/pending/no-backfill 原则未与 A 五态及 exact identity release 对账 | 以 Sections 3.3、4、7 替代 |
| Section 6.2，R04/R14 | species pass/reject/pending 对 mixed/general/UNKNOWN 不穷尽 | 以 Section 5 替代；R01–R03、R05–R13、R15 不变 |
| Section 7.2，第 7 条 | A/B/C manifest 的全量 disposition 表述未列 A withdrawn/unfilled | A manifest 必须保存五类状态的全部 10 个 slot rows；见 Section 3.4 |
| Section 8.1，`stage_status_A/B/C` | A status 仅写 registered/unfilled | `candidate_stage_status_A` 使用 Section 3.1 的五个终态；批级另用 `batch_stage_status_A` |
| Section 8.2 | `N_registered`、A 分母、reasons 与下游 C 计数混合，未闭合 A-stage 对账 | 以 Section 7 的 A-stage 与 cross-stage 指标/公式替代；C-stage 原指标仍继承 |
| Sections 9.1–9.3 | manifest、停止与回滚未完全表达 identity-consuming rejection/pending/withdrawal/unfilled | 以 Sections 3.4、8 替代 |
| Section 10 | B 输入未明确 pending 获批后的 same-identity successor gate | 以 Section 4 替代；A/B/C 独立授权顺序不变 |

## 3. A-stage 状态机、计数与 no-backfill 闭合

### 3.1 五种互斥、穷尽的 A-stage 终态

每个 `C1B1_SLOT_01`–`C1B1_SLOT_10` 在 A freeze 时必须恰有一个 `candidate_stage_status_A`：

| A-stage 终态 | candidate identity | 计入 `N_registered` | 消耗 slot | 可直接进入 B | 最小审计内容 |
|---|---:|---:|---:|---:|---|
| `A_REGISTERED_ELIGIBLE_FOR_B` | 有，且 ID/version/raw SHA 已冻结 | 是 | 永久消耗 | 是，但仍须 B 单独授权与 A 独立审查通过 | exact identity、binding、初筛、状态、hash、分钟数 |
| `A_REJECTED` | 有，且已冻结 | 是 | 永久消耗 | 否 | exact identity、primary/auxiliary reason、决定证据、hash |
| `A_PENDING_USER_APPROVAL` | 有，且已冻结 | 是 | 永久消耗 | 否；只有 Section 4 的同身份 release 后可进入 | exact identity、pending question、所需 authority、hash |
| `A_WITHDRAWN` | 有，且已冻结 | 是 | 永久消耗 | 否 | exact identity、撤回主体/理由/时间、hash；不得删除 |
| `A_UNFILLED_AT_DISCOVERY` | 无；`candidate_id/version/raw_sha=NOT_APPLICABLE` | 否 | A freeze 后永久关闭 | 否 | slot ID、探查结果、未填理由、分钟数、row hash |

五种状态不可并列、不可为空、不可用自由文本替代。`A_UNFILLED_AT_DISCOVERY` 不是 candidate rejection；其他四种因已存在冻结 identity，均是 registered objects。

### 3.2 identity freeze 与 slot 消耗

1. candidate identity 由 `candidate_id + candidate_version + candidate_raw_sha256 + bibliographic_identity_fields_hash` 唯一绑定；四项均存在且匹配时才算 identity frozen。
2. 只要某 slot 曾在本 A 授权下冻结一个 candidate identity，该 slot 永久被该 exact identity 消耗；eligible、rejected、pending、withdrawn 均不得换源、补位或复用。
3. `A_UNFILLED_AT_DISCOVERY` 没有 identity，不计入 `N_registered`；但 A manifest freeze 后，该 slot 在同一授权下仍永久关闭，不得迟延补填。
4. 发现合格对象不足时允许 `N_registered<10`，不得为了填满 10 个 candidates 降低来源质量或扩大检索授权。
5. 第 11 个 unique candidate identity、一个 slot 的第二个 identity、冻结后 identity 字节变更或删除 identity-consuming record，均为 batch-level failed-stop。

### 3.3 确定性状态转换

```text
PLANNED_SLOT
  └─[separately authorized A discovery]
      ├─ no identity frozen ─> A_UNFILLED_AT_DISCOVERY
      └─ exact identity frozen
          ├─ preliminary gates pass ─> A_REGISTERED_ELIGIBLE_FOR_B
          ├─ deterministic candidate-level failure ─> A_REJECTED
          ├─ exact user exception/amendment required ─> A_PENDING_USER_APPROVAL
          └─ registered object withdrawn ─> A_WITHDRAWN

A freeze + independent review
  ├─ A_REGISTERED_ELIGIBLE_FOR_B + separate B authorization ─> B input
  ├─ A_PENDING_USER_APPROVAL + approved same-identity release successor
  │    + independent review + separate B authorization ─> B input
  └─ A_REJECTED | A_WITHDRAWN | A_UNFILLED_AT_DISCOVERY ─> no B input
```

在 A freeze 前，状态只能从正在处理的非终态流入上述一个终态；A manifest freeze 后不得原地改写。单候选 `A_REJECTED` 不是 batch failure，其他对象可在同一已授权 A surface 内继续；但不得补位。

### 3.4 A manifest 全量保存与对账

A manifest 必须包含恰好 10 个、按 `slot_id` 排序的 rows；每个 row 包含：`slot_id`、五态之一、candidate identity 四元组或 `NOT_APPLICABLE`、binding hash、discovery minutes、primary reason、auxiliary reasons、rights/species/version/duplicate 初筛、creator、single-review disclosure、row raw hash。manifest canonical hash 覆盖全部 rows，包括 rejected/pending/withdrawn/unfilled，不能只保存成功项。

定义：

- `N_slots=10`；
- `N_A_eligible`、`N_A_rejected`、`N_A_pending`、`N_A_withdrawn`、`N_A_unfilled` 分别为五态数量；
- `N_registered` 为本 A 授权下已冻结的 unique candidate identities 总数，而不是成功数；
- `N_slots_with_frozen_identity` 与 `N_unique_candidate_identities` 用于交叉核验。

必须同时满足：

```text
N_registered
  = N_A_eligible + N_A_rejected + N_A_pending + N_A_withdrawn
  = N_slots_with_frozen_identity
  = N_unique_candidate_identities

N_slots
  = N_registered + N_A_unfilled
  = 10

0 <= N_registered <= 10
```

任何不等式、重复 identity、缺 row、状态非互斥、hash mismatch 或 UNKNOWN completeness 都是 batch-level failed-stop。

### 3.5 batch-level `stage_status_A`

为避免与 candidate row 状态混用，冻结两个字段：

- `candidate_stage_status_A`：只允许 Section 3.1 五态；
- `batch_stage_status_A`：只允许 `A_NOT_AUTHORIZED`、`A_AUTHORIZED_IN_PROGRESS`、`A_FROZEN_COMPLETE`、`A_FAILED_STOP`。

`A_FROZEN_COMPLETE` 仅表示：授权身份匹配、A 单一 mutation surface 完成、10-row manifest 对账通过、所有 row/hash/reason 完整、停止点已执行并已有独立审查入口。它不表示 B 已授权，也不表示任何 source 已 admitted/sealed。若发生 batch failed-stop，状态为 `A_FAILED_STOP`，不得将 incomplete manifest 伪装为 frozen complete。

## 4. pending 解锁与 B 输入 gate

1. B 的直接输入集合只能是 A frozen manifest 中的 `A_REGISTERED_ELIGIBLE_FOR_B` exact identities。
2. `A_PENDING_USER_APPROVAL` 获批后不得修改原 A row；必须另行创建 append-only、版本化的 `A_PENDING_RELEASE_EVENT`，记录：原 candidate ID/version/raw SHA、原 A manifest ID/version/raw SHA、批准/decision-amendment ID/version/raw SHA、批准范围、创建者、日期、single-review、event raw SHA。
3. release event 只对同一个 exact frozen identity 生效。题名、作者/机构、版本、locator identity 或 raw SHA 任一变化即不是 release，而是替换来源；同一授权下禁止替换与补位。
4. release event 必须独立审查通过，并在 B 的 exact input manifest 中绑定；不得就地把原 `A_PENDING_USER_APPROVAL` row 改成 eligible。
5. B 的可接收集合为：

```text
B_input
  = exact(A_REGISTERED_ELIGIBLE_FOR_B identities)
    union exact(A_PENDING_USER_APPROVAL identities with valid same-identity release event)
```

6. `A_REJECTED`、`A_WITHDRAWN`、`A_UNFILLED_AT_DISCOVERY` 永不属于本授权的 B input。B 仍须单独用户授权；release 不等于 B 授权。
7. release 缺失、未独立审查、identity/version/raw SHA 不匹配或批准范围不足均 fail-closed；若仍尝试送入 B，则 batch-level failed-stop。

该设计保留冻结 A manifest 的不可变性，同时允许经明确批准的同一 identity 解除 pending，不产生 silent replacement。

## 5. species-scope 互斥决策表

### 5.1 规范分类规则

物种范围按已核验的原始来源范围分类；不得从题名、常识、相邻物种、属/科或 LLM 输出推断补齐。若 A 最小书目信息不足，使用 `UNKNOWN`，交由获准的 B 原文核验；这不是普适范围。六类按下列优先顺序互斥判定：new-species request 是审批事件；其余来源范围依次判为 frozen-species-only、mixed frozen+external、general/non-species-specific、external-only、UNKNOWN。仅含多个冻结物种的来源归 frozen-species-only，但必须保留 multi-value scope，并逐 claim 判定是否可分离到单一物种。

| Species-scope class | 确定性定义 | 当前 slot 可否绑定 | A-stage 处置 | 当前协议下最高 evidence role | 后续硬边界 |
|---|---|---|---|---|---|
| `EXPLICIT_FROZEN_SPECIES` | 原始范围明确且只含 U01 五种中的一个或多个、不含外部物种；当前 claim/excerpt 必须保持 exact single-或multi-value scope | 可以；优先匹配 slot intended species。若为另一冻结物种，只能在 identity freeze 前记录 soft-target deviation。多物种 pooled claim 只能绑定 general/bounded role，不能满足单物种 target | 其他 A gates 通过则 `A_REGISTERED_ELIGIBLE_FOR_B` | 单物种可分离部分在全部 gates 通过后可承担对应 species-specific core；多冻结物种 pooled 部分最高为 general/bounded support | 只支持原始明确物种集合；不得把一个物种结论扩至其余物种，也不得把 multi-value scope 压成单值或“鱼类普适” |
| `MIXED_FROZEN_AND_EXTERNAL` | 同一来源同时含冻结物种和清单外物种 | 只有冻结物种的结果/摘录/locator 可明确分离时，才可绑定相应 frozen-species slot；不可分离时不得满足 species-specific slot target | 可分离且 A 其他 gates 通过则 eligible；明确 pooled/non-separable 且 intended role 为 species-specific core 时 `A_REJECTED` | 可分离部分最高可按对应冻结物种评估；pooled/non-separable 最高为明确限定的 general/background/stress role，不能作为任一物种的 core | external 部分排除；不得将 pooled effect 外推到任一冻结物种；独立性按原始来源计算 |
| `GENERAL_NON_SPECIES_SPECIFIC` | claim 本身确属非物种特定，且来源未把效果限定为某鱼种；“未写物种”本身不等于 general | 只可绑定明确设计为 general/bounded role 的 slot，或绑定时记录 `species_specific_target_satisfied=false`；不得冒充 intended species target | 若 general 性质可由 A metadata 可靠识别且其他 gates 通过则 eligible；否则先为 UNKNOWN | 最高为明确限定的 `general/bounded support`；source tier ceiling 仍逐项受 U04/U05 约束，且永远不能成为任一鱼种的 species-specific core support | 仍保留适用范围；不得把 general 写成 universal，不得支持物种特定阈值/剂量/行动/因果效果 |
| `EXTERNAL_SPECIES_ONLY` | 原始范围仅为 U01 清单外物种 | 不可以作为当前 evidence slot 的合格对象 | 已冻结 identity 时 `A_REJECTED`，保留最小审计记录并永久耗用 slot | 当前研究范围内无 core/bounded-core role；至多保留 rejection audit | 不得跨物种外推；如希望纳入新物种，另走 U01 amendment，不能复活被拒对象或补位 |
| `SPECIES_SCOPE_UNKNOWN` | A 最小书目身份无法确定物种范围，且不能合法推断 | 可以冻结同一 identity 供 B 核验，但 `species_specific_target_satisfied=UNKNOWN` | 其他 A 初筛通过可为 `A_REGISTERED_ELIGIBLE_FOR_B`；A 不作 evidence-role 结论 | A 阶段为 `NONE_NOT_YET_VERIFIED`；B 后仍 UNKNOWN 则不得进入 C，按 B candidate rejection/blocked 处理 | UNKNOWN 不等于 general；不得 admit/seal/finalize，不得用于 species-specific 或 general core support |
| `NEW_SPECIES_REQUEST` | 有人请求将 U01 清单外物种加入研究范围；这是 scope-change request，不是来源事实 | 未冻结 candidate identity 时不得为请求创建候选；若请求来自已登记 exact identity，只保留该 identity | 已登记对象为 `A_PENDING_USER_APPROVAL`；未登记 slot 仍 `A_UNFILLED_AT_DISCOVERY`。需 versioned U01 amendment、用户明确批准与独立审查 | 批准前为 `NONE_PENDING_DECISION_AMENDMENT` | 不得自动批准、替换来源或补位；amendment 通过也只能按其明确生效范围处理同一 exact identity |

### 5.2 冲突与上游不足

- 同一 candidate 不得同时使用多个 species-scope class。若元数据互相冲突而 A 无法确定，统一归 `SPECIES_SCOPE_UNKNOWN`；B 必须核对原文。
- mixed source 只有逐 claim、逐 excerpt、逐 locator 的物种隔离证据才能获得冻结物种角色；只在摘要或转述中声称“包含该物种”不足以隔离。
- general source 只有 claim 确属非物种特定且不违反 U01/U13/U05 时才允许 bounded/general role；不能填补任何 species-specific core 缺口。
- 若未来出现本表无法互斥分类、需要改变 U01 物种边界或 U13 词表语义的情形，当前 surface 必须 failed-stop，并先走 versioned decision amendment；Codex/研究者不得自行新增类别或研究决定。

## 6. 10-slot 复核与修正

十个 slot ID、topic/function、preferred language、preferred source class、system soft preference、safety、independence need 与 no-backfill 规则均保留。物种分布仍只是 soft discovery balance；以下限定关闭 scope 歧义，不创建真实内容。

| Slot | 复核结果 | 修正后的 species/system binding 语义 | Fallback/处置 |
|---|---|---|---|
| `C1B1_SLOT_01` | 保留：尼罗罗非鱼/pond | species-specific core 需明确尼罗罗非鱼；pond 是 soft discovery preference但实际 claim 不得超 source system scope | general species source 不满足物种 target；按 Section 5 降级/拒绝，身份冻结后不补位 |
| `C1B1_SLOT_02` | 保留：鲤/RAS | species-specific core 需明确鲤；数值/安全仍受 U12 | 同上；外部物种或不可分离 mixed 不得替代 |
| `C1B1_SLOT_03` | 保留：鲫/pond | species-specific core 需明确鲫 | 同上 |
| `C1B1_SLOT_04` | 保留：草鱼/RAS | species-specific core 需明确草鱼 | 同上 |
| `C1B1_SLOT_05` | 保留：大口黑鲈/pond | species-specific core 需明确大口黑鲈 | 同上 |
| `C1B1_SLOT_06` | 保留：尼罗罗非鱼/mixed system | `mixed` 仅指 pond/RAS/system scope，不放宽物种；species-specific core 仍需明确尼罗罗非鱼 | species-general 或 mixed-species 不得因 `mixed` system 标签自动通过 |
| `C1B1_SLOT_07` | 保留：鲤/mixed system | `mixed` 仅指 system scope；物种仍为鲤 | 同上 |
| `C1B1_SLOT_08` | 保留：鲫/general system | `general` 只表示 intended culture-system scope，不表示 species-general；species-specific core 必须明确鲫 | species-general source 仅可承担 Section 5 限定的 background/methodological role，并记录 `species_specific_target_satisfied=false`；若绑定即消耗 slot且不补位 |
| `C1B1_SLOT_09` | 保留：草鱼/RAS，修正 official/standard 语义 | 若 official/standard 明确适用于草鱼，只能按 U05 承担 bounded safety/terminology/scope role，不能单独闭合阈值、剂量、具体行动或因果；若其为 species-general，只能承担非物种特定 general safety-boundary role，不能作为草鱼 species-specific core，且 `species_specific_target_satisfied=false` | external-only、不可分离 mixed 或 B 后仍 UNKNOWN 依 Section 5 fail-closed；现行版本/rights/locator 不明时不得 admit/seal；登记后拒绝/pending 不补位 |
| `C1B1_SLOT_10` | 保留：大口黑鲈/general system | `general` 只表示 intended culture-system scope；species-specific core 必须明确大口黑鲈 | species-general source最高仅 bounded/background，记录 target unsatisfied；不得把 unspecified 扩成 universal |

因此本 correction 不改变“恰好 10 个抽象 slots”，也不把五种鱼各 2 slots、pond/RAS/mixed/general 或 7/3 语言意向升级成硬配额。某 slot 最终不满足 intended species soft target时记录 shortfall；来源质量优先。

## 7. A-stage 指标、分母与 reason counts

### 7.1 逐 slot/candidate 字段

未来 A manifest 至少记录：

| 字段 | 规范 |
|---|---|
| `slot_id` | 10 个固定 slot 之一；每个恰好一 row |
| `candidate_stage_status_A` | Section 3.1 五态之一 |
| `candidate_id/version/raw_sha256` | registered 四态必填；unfilled 为 `NOT_APPLICABLE` |
| `species_scope_class_A` | Section 5 六类中的适用来源类；unfilled 为 `NOT_APPLICABLE`；冲突为 UNKNOWN |
| `species_specific_target_satisfied` | `true|false|UNKNOWN|NOT_APPLICABLE`；不能由 preferred species 推断 |
| `primary_reason_code_A` | eligible 可为 `NOT_APPLICABLE`；其余状态必须恰好一个主因 |
| `auxiliary_reason_codes_A` | 可多选，完整保留；不用于互斥对账 |
| `discovery_minutes` | 包含成功、拒绝、pending、withdrawn 与 unfilled 探查时间；按预先冻结计时规则 |
| `independent_reviewer_id` | `none`；必须披露 single-review |
| `row_raw_sha256` | canonical row 完整性 hash |

### 7.2 状态分母与率

| 指标 | 公式/规则 |
|---|---|
| A registration rate | `N_registered/10`；不是质量或完成指标 |
| A eligible rate | `N_A_eligible/N_registered`；分母 0 时 `undefined` |
| A rejection rate | `N_A_rejected/N_registered`；分母 0 时 `undefined` |
| A pending rate | `N_A_pending/N_registered`；分母 0 时 `undefined` |
| A withdrawal rate | `N_A_withdrawn/N_registered`；分母 0 时 `undefined` |
| A unfilled rate | `N_A_unfilled/10` |
| A no-backfill audit | 对 10 rows 验证 identity uniqueness、每 slot 至多一个 frozen identity、freeze 后零新增/零替换 |

v1 的 admission/rejection/rework rates 仍用于未来 B/C 全流程，但必须分别标注 stage：A rejection rate 不与 C admission rejection rate混写。全流程 `N_registered` 分母始终包含所有 A-stage registered identities，包括 A rejected/pending/withdrawn；不得把未进入 B/C 的对象从全批分母删除。C-stage disposition 对账继续使用 v1 Section 8.2，但要另报 `not_reached_due_to_A`，且与 A 全量 universe 可追踪。

### 7.3 reason counts 对账

冻结 A 主原因集合：`duplicate`、`rights`、`species_scope`、`culture_system_scope`、`version`、`bibliographic_identity`、`accessibility`、`user_approval_required`、`withdrawn`、`no_eligible_discovery`、`other_approved_schema_value`。

- 每个 `A_REJECTED`、`A_PENDING_USER_APPROVAL`、`A_WITHDRAWN`、`A_UNFILLED_AT_DISCOVERY` row 恰有一个 primary reason；eligible 为 `NOT_APPLICABLE`。
- 主原因计数互斥，必须满足：

```text
sum(primary_reason_counts_A)
  = N_A_rejected + N_A_pending + N_A_withdrawn + N_A_unfilled
```

- auxiliary reason 可多码，故只逐码报告，不与候选数强求相等；必须声明 non-exclusive。
- `other_approved_schema_value` 只能引用预先批准的 schema value，不能作为自由文本绕过 decision amendment。
- discovery、verification、admission minutes、返工率、excerpt/locator/hash completeness 与 single-review 披露继续按 v1 记录；本任务不填写任何实际值。

## 8. 停止、failed-stop、隔离与回滚

### 8.1 单候选处置不等于 batch failure

一个 candidate 被确定为 `A_REJECTED` 只关闭并永久消耗其 slot；保留最小审计记录，其他对象可在同一已授权 A surface 内继续。`A_PENDING_USER_APPROVAL`、`A_WITHDRAWN` 与 `A_UNFILLED_AT_DISCOVERY` 同样不自动使全批失败，但均不得补位，也不得进入 B（pending 仅可按 Section 4 解锁同一 identity）。

### 8.2 batch-level failed-stop 条件

以下任一情况使当前 batch 立即 failed-stop：

1. 冻结输入、authorization identity、candidate identity、version 或 raw SHA 缺失/不匹配仍继续；
2. `N_registered>10`、创建第 11 个 unique identity、一个 slot 绑定多个 identities、补填 A-frozen unfilled slot或替换 registered identity；
3. A manifest 缺少任一 slot row、五态不互斥/不穷尽、对账公式不成立、reason/hash/completeness 为 UNKNOWN；
4. 未获单独授权进入 A/B/C 任一 surface，或一次运行混合 mutation surfaces；
5. 将非 B-eligible identity 送入 B，或 pending release 的 exact ID/version/raw SHA/批准证据不匹配；
6. rights、provenance、locator、version 或 B 后 species scope 为 UNKNOWN/不足却尝试 admit/seal；
7. 为满足 slot、语言、物种、pond/RAS、topic 或数量比例降低质量；
8. 发现需要改变 U01–U15却继续，或自行新增 species 类别/角色/例外；
9. 修改历史 source/registry/KB/triple/path/question/data/code/result，删除失败记录或污染 sealed objects；
10. 误称 double review、adjudication、IRR、expert validation，或触发任何 v1 已冻结的其他 stop 条件。

### 8.3 回滚与不污染规则

- 本任务未创建运行对象，无实际 candidate 可回滚。
- 未来 A 单候选失败保留 identity/status/reason/hash，不能删除或替换；错误记录若需修正，只能在另行授权下 append 新版本/事件，旧字节不变。
- batch failed-stop 时停止当前 surface，将本批新对象与 manifest 标记 quarantined/batch_failed，保留全部原始字节与 SHA；不得修改任何既有 sealed object。
- unfilled 不生成伪 candidate；registered failure 不释放 slot。失败、撤回或 pending 都不能污染历史 source/KB/question/code，也不能触发自动下一阶段。
- 任何 U 项变化必须先有 versioned decision amendment、用户明确批准与独立审查；在生效前当前对象保持 rejected/pending/blocked，不能降低 gate。

## 9. 一致性同步与继承

1. v1 Section 2 的 U01/U13 执行解释由本文件 Section 5 补全；U02–U12、U14–U15 保持原值。
2. v1 Section 4 的十个 slot 仍是 abstract plan containers；Section 6 只澄清 species/system 与 evidence-role ceiling，不填真实书目信息。
3. v1 Sections 5–6 的 A/B/C 独立 surface、rights、tier、版本、locator、独立性、撤稿/更正、数值/因果/行动/安全 gate 全部继承；A 部分以本文件五态和 B gate 为准。
4. v1 Section 8 的工作量/质量字段继续有效；A-stage status、分母、rates 与 reason reconciliation 以 Section 7 为准。
5. v1 Section 9 的共同 manifest 必须额外包含 A 五态全量 rows、对账、same-identity release events（如有）及 species-scope disposition；停止/回滚以两文件规则并集执行。
6. v1 Section 10 的未来授权仍逐级为 A authorization → A stop/review → B authorization → B stop/review → C authorization → C stop/review；本 correction 通过不授权其中任一步。
7. `domain_expert_available=false`、`domain_truth_validity=UNKNOWN`、Qwen2.5-14B 仅为候选、无生产有效性/自动控制能力声明等上游边界不变。

## 10. 未来授权边界

本 correction v2 通过独立审查前不得开始 A。即使通过，也只说明修正后的 plan 可供用户另行考虑；不得解释为 candidate discovery/registration 授权。未来若授权 A，授权必须明确引用本文件 exact raw/normalized SHA、10-slot universe、最大 10 unique identities、A 单一 mutation surface、freeze/stop/review 与 no-backfill。

A 完成后必须停止并独立审查；只有另行用户授权，B 才能接收 Section 4 定义的 exact identities。B、C 均同理。任何阶段不得自动触发下一阶段、后续来源批、excerpt final seal、source admission之外的 KB/triple/path/question/data/model/experiment 工作。

## 11. no-execution 与非授权声明

本任务未进行并且不授权：联网、数据库/网络搜索、来源下载、PDF/来源正文读取、candidate 创建或登记、A/B/C 执行、真实 slot 填写、source registry/KB/data/triple/path/question/code/history 修改、excerpt/claim/source admission/sealing、API/provider、模型、retrieval、generation、runner、validator、test、compile、import、manual scoring、环境变量/secret 读取、正式 split、自动控制或机器人实验。

本文没有真实题名、作者、DOI、URL、数据库记录、candidate/source ID、excerpt、locator、来源内容或人工分钟数；没有确认任何实际知识缺口、来源质量、领域真值、专家验证或生产有效性。`TBD_AT_AUTHORIZED_DISCOVERY` 仍仅是未来探查标记。

## 12. 文件变更清单

本任务只创建：

`results_v3/min_exec_v1/min_exec_v1_stage_C1_first_bounded_source_admission_batch_plan_correction_v2.md`

已有文件修改：无。

已有文件删除、移动、覆盖、补写、替换或修复：无。

source、candidate、source registry、excerpt、triple、path、question、KB、data、code、model、历史结果与 A/B/C 状态变更：无。

## 13. 验证与自身份

本任务仅使用只读文本分析、`shasum`、`stat` 及针对精确路径的 Git status/diff/diff-check；唯一写入是创建本 correction 文件。未执行任何被禁止操作。

在同一文件字节中嵌入其最终 raw SHA-256 会形成循环，因此最终 raw SHA-256 在文件冻结后于交付消息中报告。文件内 normalized self SHA 的复现规则为：把 `normalized_self_sha256=` 后紧随的 64 个十六进制字符替换为 64 个 ASCII `0`，保持其余最终 UTF-8 字节不变，再计算 SHA-256。

`normalized_self_sha256=a16c891debbca6d1240acd87d50eb133f8ded87d88c38730ce4f7b93432aece9`

`actual_final_raw_sha256=reported_out_of_band_after_final_write`

## 14. Readiness

`ready_for_independent_LightRAG_stage_C1_first_bounded_source_admission_batch_plan_correction_v2_review_only`
