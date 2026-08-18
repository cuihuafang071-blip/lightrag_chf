# LightRAG Stage C0 source admission, scope vocabulary, quota and provenance protocol design v1

## 0. 阶段、效力与停止边界

- 当前阶段：`LightRAG_stage_C0_source_admission_scope_vocabulary_quota_and_provenance_protocol_design_only`。
- 论文题目：`《基于大语言模型与知识图谱的水产养殖水质—投喂协同决策解释方法研究》`。
- 本文件仅设计规范，不下载、读取或录入来源正文，不修改 source registry、triple、path、question、知识库、代码、模型、提示词或历史结果，不执行检索、生成、评分、模型选择或实验。
- 本文件中的 `admitted`、`researcher_verified_against_source`、`sealed` 只表示按本协议完成元数据、原文定位、范围与来源一致性核验；不表示来源内容为领域真值，也不表示专家验证、生产有效性、自动控制安全性或真实养殖场适用性。
- `domain_expert_available=false`；`domain_truth_validity=UNKNOWN`；不得使用 `expert_verified`、`expert_checked`、`domain_checked`、`adjudicated`、`domain_truth_confirmed` 或含义相同的最终通过状态。
- 研究对象冻结为养殖鱼类；系统冻结为池塘与循环水养殖系统（`pond`、`RAS`）；机器人仅可在未来应用讨论中出现，不开展机器人实验。
- Qwen2.5-14B 仍仅为候选模型，不是最终模型。
- 本文件经独立只读审查后，最多只能建议 `LightRAG_stage_C1_first_bounded_source_admission_batch_plan_only`；不能授权 Stage C1 实施，更不能授权任何来源下载、来源录入、KB 修改、题目创建或 API/模型实验。

规范词：`MUST/必须`、`MUST NOT/不得` 为硬规则；`SHOULD/应` 为可审查的推荐；`MAY/可` 为需满足前置条件的许可。所有标为 `PENDING_USER_APPROVAL` 的方案均未冻结，不能据此实施。

## 1. 冻结身份表与 entry gate

Stage C0 写入前，唯一输出路径不存在。下列十项均以精确路径进行只读 SHA-256 核验，实测值与要求值完全一致。

| 冻结输入 | 精确路径 | 要求值与实测 raw SHA-256 | Gate |
|---|---|---|---|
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

若任何后续独立审查发现上述任一输入身份不匹配，本 Stage C0 结论立即失效，readiness 改为：

`LightRAG_stage_C0_source_admission_scope_vocabulary_quota_and_provenance_protocol_design_failed_stop`

## 2. 来源准入规范

### 2.1 状态与证据角色正交

每条来源记录必须分别保存：

1. `admission_status`：管理状态，只能为 `candidate`、`admitted`、`sealed`、`rejected`、`withdrawn`；
2. `evidence_role`：用途，只能为 `final_core_eligible`、`background_only`、`partial_conflict_stress_only`、`prohibited`；
3. `source_tier`：层级，使用第 3 节中经用户批准后的方案；批准前为 `PENDING_USER_APPROVAL`；
4. `domain_truth_validity=UNKNOWN`：所有来源共同携带，不能因准入或封存而改变。

`admission_status=admitted|sealed` 不自动推出 `evidence_role=final_core_eligible`。非核心来源即使为可追踪的 admitted 记录，也不得满足 final 核心证据配额。

### 2.2 状态机

```text
candidate ──admit──> admitted ──seal──> sealed
    │                    │                │
    └──reject──> rejected│                │
             └─reconsider─> candidate    │
                         └──withdraw──────┤
                                          └──withdraw──> withdrawn
candidate ──withdraw──> withdrawn
rejected  ──withdraw/administrative-close──> withdrawn
```

不存在从 `withdrawn` 直接恢复到原记录的转换。若撤回原因后来解除，必须创建新版本、新审计事件并重新从 `candidate` 开始；旧版本保持不可变且仍为 `withdrawn`。

### 2.3 状态转换责任、证据与审计字段

| 转换 | 执行责任人 | 必备证据 | 必备审计字段 | 进入 final |
|---|---|---|---|---|
| 新建→`candidate` | `candidate_creator_id`，可为研究者；未来经授权时可记录 Codex 辅助，但 Codex 不是准入者 | 最小书目身份、候选类型、发现渠道、可访问性初检 | `source_id`、`source_version`、`created_at`、`created_by`、`draft_origin`、`candidate_reason`、`record_raw_sha256` | 否 |
| `candidate`→`admitted` | `researcher_admitter_id`；不得由 Codex/LLM/自动规则执行 | 原始来源已由研究者逐项查看；身份、正式定位符、版本、范围、权利/使用状态、可解析性、撤稿/更正检查、原文摘录及精确 locator 完整 | `transition_event_id`、`from_status`、`to_status`、`actor_id`、`event_at`、`evidence_manifest_id`、`checklist_version`、`reason_code`、`previous_raw_sha256`、`new_raw_sha256` | 仅在 `evidence_role=final_core_eligible` 且其他 gate 全通过时“候选可进入”；尚未封存不可进入 final 执行 |
| `admitted`→`sealed` | `source_custodian_id`；研究者核验已完成 | 准入记录、摘录、locator、版本、哈希与反向依赖索引一致；无未决更正/撤稿/范围冲突 | 上述转换字段，加 `sealed_manifest_id`、`sealed_at`、`sealed_by`、`dependency_index_sha256` | 仅 sealed 且满足第 2.5 节全部条件者可作为 final 核心证据 |
| `candidate`→`rejected` | `researcher_reviewer_id` | 可复核的拒绝原因，如类型禁止、不可追踪、范围不合、无法定位、版本不明、撤稿、权利不足 | 转换字段，加 `rejection_code`、`rejection_note`、`evidence_pointer` | 否 |
| `rejected`→`candidate` | `researcher_reviewer_id`；须与旧事件分离 | 新证据或元数据纠正；不是简单覆盖原拒绝 | 转换字段，加 `reconsideration_basis`、`supersedes_event_id` | 否，必须重走准入流程 |
| `candidate|admitted|sealed|rejected`→`withdrawn` | `withdrawal_authority_id`；来源保管人必须执行传播 | 撤稿、更正导致主张失效、版本被替代、身份/权利/范围错误、完整性破坏或其他明确原因 | `withdrawal_event_id`、`withdrawal_reason_code`、`root_source_id`、`affected_version`、`detected_at`、`effective_at`、`actor_id`、`evidence_pointer`、`propagation_manifest_id`、`propagation_complete` | 否；立即隔离全部下游依赖 |

如没有第二位审核者，`independent_reviewer_id=none`。不得把同一研究者的二次查看描述为 double review、独立复核、adjudication、inter-rater reliability 或 reviewer agreement。

### 2.4 来源记录最小字段

每个 source 版本至少包含：

- 身份：`source_id`、`source_version`、`title_exact`、`authors_or_organization`、`publication_year`、`source_type`、`journal_publisher_or_issuing_body`；
- 定位：规范化 DOI、标准号、正式机构链接或正式仓储 ID；本地资产如未来被单独授权才可记录 `local_asset_path` 与 `asset_raw_sha256`；
- 版本：`edition`、`revision`、`effective_date`、`supersedes_source_version`、`superseded_by_source_version`；不适用时为 `NOT_APPLICABLE`，未知时为 `UNKNOWN`；
- 原文证据：`excerpt_id`、保留原语言的 `verbatim_excerpt`、页码/章节/条款/表图/段落/记录号、`excerpt_raw_sha256`、`excerpt_normalized_sha256`；不得仅保存无定位的转述；
- 语言：`source_language`、`excerpt_language`；如有翻译，分别保存 `researcher_translation`、译者 ID、时间与翻译哈希，译文不能替代原文成为来源；
- 年代与状态：出版年、访问/盘点日、正式更正检查日、撤稿检查日、检查渠道、结果；正式标准/指南还须记录有效状态与是否被替代；
- 范围：第 4 节全部适用轴及每轴的 `scope_basis_locator`；
- 层级与用途：`source_tier`、`evidence_role`、`support_directness`；
- 可解析性：`machine_parseability`=`structured_text|searchable_text|ocr_required|image_only|metadata_only|UNKNOWN`，`locator_resolvability`、字符编码、表图依赖、公式/脚注依赖；Stage C0 不实际解析正文；
- 权利与使用：`rights_and_use_status`=`permitted_for_internal_research|citation_only|restricted|UNKNOWN|rejected`；`UNKNOWN` 不得进入 admitted/sealed；
- 审计：状态、创建/核验/保管人、时间、版本、变更原因、记录 raw SHA、撤回字段与 final 资格。

DOI 必须规范为可核对的 DOI 字符串；无 DOI 不等于拒绝，但必须有正式机构 URL、标准号、ISBN/版本与页码、官方仓储 ID 等可复核身份。URL 短链、搜索结果页、无发布者页面或仅二次转述不构成正式链接。

### 2.5 final 核心证据准入 gate

final 核心证据默认只允许以下 `source_type`：

- `peer_reviewed_article`；
- `FAO_government_or_official_authority`；
- `university_extension`；
- `standard_or_guideline`；
- `textbook_or_monograph`。

以上类型仍须同时满足：身份唯一；版本明确；正式定位符可解析；精确 locator 与原文摘录存在；语言、年代、范围、权利和撤稿/更正检查完整；研究者已逐项对照原始来源；记录已 `sealed`；来源、摘录及下游依赖 raw SHA 可闭合；与问题的 species/system/stage/geography/temporal 范围交集非空；未被撤回或替代；`final_eligible=true`。类型合格本身不表示准入或真值。

以下类型默认不得作为 final 核心证据：

| 类型 | 默认角色 | 限制 |
|---|---|---|
| `academic_thesis` | `background_only` 或 `partial_conflict_stress_only` | 不得单独支持 final 的被评分主张；例外须另行设计并由用户批准 |
| `dataset` | `partial_conflict_stress_only` | 无合格解释性来源时不得支持被评分解释；数据记录不能被 LLM 自行解释成领域规则 |
| `marketing_or_vendor_material` | `prohibited` | 不得准入为证据；可在拒绝清单中留痕 |
| `untraceable_web` | `prohibited` | 无正式身份/版本/locator，禁止准入 |
| `secondary_retelling` | `background_only` 或 `prohibited` | 不得替代原始/正式来源支持核心主张 |
| `LLM_output` | `prohibited` | 永远不是来源，也不得递归支持候选 |
| `other` | `prohibited`，直至另行分类 | 不得以模糊类别绕过准入规则 |

任何例外都必须在来源进入候选批次前，由单独的 exception protocol 明确类型、理由、角色、范围、风险与用户批准；不得因历史文件存在而继承例外。若可靠来源不足，降低软目标或 failed-stop，不得放宽 final 核心证据质量。

## 3. source tier 与证据角色方案

### 3.1 推荐方案（未冻结）

状态：`PENDING_USER_APPROVAL`。

| Tier | 来源及条件 | 允许角色 | 不允许事项 |
|---|---|---|---|
| `TIER_1_CORE` | 同行评议文章；现行 FAO/政府/正式权威材料；正式标准/指南。均须满足第 2.5 节 | `final_core_eligible`；也可作背景 | 官方身份不能替代科学主张的直接证据；不得把法规/指南扩展为生物学因果真值 |
| `TIER_2_BOUNDED_CORE` | 大学 extension；教材/专著；范围清楚但证据直接性较低的允许类型 | 在适用主张类型与范围内可为 `final_core_eligible`；优先支持术语、范围、成熟机制背景和安全边界 | 对精确阈值、剂量、治疗、自动控制或高度情境化效果，不得作为唯一核心来源 |
| `TIER_3_BACKGROUND` | 可追踪的论文综述性背景、thesis、secondary retelling，或范围不完全对齐但有解释价值的材料 | `background_only` | 不计入 final 核心来源，不得成为 required evidence |
| `TIER_4_STRESS` | 可追踪 dataset、partial/conflict 材料、存在明确缺口或冲突的来源 | `partial_conflict_stress_only`，原则上限 development/model-selection；若未来 final 使用，仍须由允许类型的 sealed 核心证据定义 required evidence 与 gold boundary | 不得独立闭合结论，不得满足 final source-resolvability 的核心证据条件 |
| `TIER_X_PROHIBITED` | marketing/vendor、untraceable web、LLM output、无法分类的 other | `prohibited` | 禁止准入 |

推荐影响：可保留官方/extension/教材的实用范围信息，同时对定量行动与因果主张要求更直接证据；代价是元数据、claim-role 和 locator 审核工作增加。

### 3.2 备选方案（未冻结）

状态：`PENDING_USER_APPROVAL`。

- 备选 A（更严格）：只有同行评议文章与现行标准/正式权威材料可作 final 核心；extension、教材/专著全部降为背景。影响：核心证据一致性更强，但 feeding、RAS 实务和中文情境覆盖可能下降，source/triple/path 规模可能不可行。
- 备选 B（按主张类型分层）：不固定单一全局 Tier，而以 `claim_type × source_type × support_directness` 矩阵决定角色。影响：语义更准确，但审核规则、测试矩阵与人工工作量显著增加。

### 3.3 年代、语言及官方材料规则选项（均未冻结）

| 决策 | 推荐方案 | 备选方案 | 影响 | 状态 |
|---|---|---|---|---|
| 年代范围 | 以协议冻结年向前 15 年为一般窗口；更早的奠基性文章、教材、标准可在“仍适用且有明确理由”时例外；官方/标准必须核对现行版本 | 向前 10 年的严格窗口；或不设统一窗口、按主张类型定义 recency | 15 年兼顾覆盖与更新；10 年更及时但可能削弱冷门主题；无统一窗口最灵活但审计复杂 | `PENDING_USER_APPROVAL` |
| 语言范围与比例 | 中文+英文；对 sealed final-core 来源按记录数设置英文 60%–80%、中文 20%–40% 的软平衡区间，不以凑比例降低质量 | 英文 70%–90%、中文 10%–30%；或只设“双语均有覆盖”而不设比例 | 双语有利于本地适用范围与国际文献覆盖；强比例可能造成弱来源填充，故只能是 soft target | `PENDING_USER_APPROVAL` |
| 官方材料 | 可核心支持法规、标准、监测术语、风险边界和机构指导；必须记录发布机构、法域、版本、有效期和正式链接；对生物学因果或效果主张，若有同行评议直接证据，不应由官方材料单独替代 | 官方材料仅支持背景与边界，所有科学被评分主张必须由同行评议文章支持 | 推荐方案覆盖更实用；严格方案可减少角色混淆但增加文献需求 | `PENDING_USER_APPROVAL` |
| university extension | 可在明确地域、物种、系统和非自动控制边界内作 bounded core；定量阈值/动作不得单源闭合 | 全部 background only | 推荐方案提高实务覆盖；严格方案降低地区性建议误用风险 | `PENDING_USER_APPROVAL` |
| textbook/monograph | 现行版本可支持术语、成熟机制与背景；新颖、冲突、精确阈值或行动主张需更直接来源 | 全部 background only | 推荐方案补足稳定知识；严格方案提高时效但可能损失系统性背景 | `PENDING_USER_APPROVAL` |

任何语言或年代比例只用于平衡，不得成为弱证据填充理由。若无法同时满足来源质量与比例，必须报告缺口并降低 soft target 或 failed-stop。

## 4. 范围受控词表与缺失语义

### 4.1 通用结构

每个范围值保存为：`axis`、`canonical_id`、`preferred_label_zh`、`preferred_label_en`、`parent_id`、`aliases`、`scope_status`、`scope_basis_locator`、`vocabulary_version`。多值使用排序后的 ID 数组，不使用逗号自由文本。别名仅用于归一化，不改变原文；原词保存在 `as_reported`。

层级推理只允许“子类属于父类”的分类记录，不允许把父类来源自动下推至所有物种/系统/阶段，也不允许把单个子类证据上推为整个父类普适结论。任何跨层级映射必须有 `scope_inference_rule_id`、研究者核验与明确限制。

### 4.2 `UNKNOWN` 与 `NOT_APPLICABLE`

- `UNKNOWN`：该轴可能相关，但原来源或记录未给出、无法可靠确定或尚未核验。它不是“所有值”“通用”“无影响”或空字符串。
- `NOT_APPLICABLE`：该轴在该记录所表达的主张类型上逻辑上不适用，必须有 `not_applicable_reason_code`。它不是信息缺失的替代值。
- `UNKNOWN` 和 `NOT_APPLICABLE` 不得互换；禁止把缺失物种、系统或阶段的来源自动解释为对所有鱼类、pond 与 RAS、所有阶段都适用。
- final 问题的 `species_or_species_group`、`culture_system` 与相关 stage 字段必须能与 required evidence 得到非空、可解释的范围交集。若 required evidence 在关键轴为 `UNKNOWN`，该证据不得支持该轴上的普适或特定结论。

### 4.3 受控轴

| 轴 | v1 受控值/结构 | 规则 |
|---|---|---|
| `species_or_species_group` | `taxon:species:<approved_id>`、`taxon:genus:<approved_id>`、`species_group:<approved_id>`、`fish_unspecified`、`UNKNOWN` | 允许鱼类清单与层级均为 `PENDING_USER_APPROVAL`；`fish_unspecified` 只表示来源明确说“fish”但未细分，不可上推为全部养殖鱼类 |
| `culture_system` | `pond`、`RAS`、`mixed_pond_RAS`、`UNKNOWN`、`NOT_APPLICABLE` | 研究边界仅 pond/RAS；cage、raceway 等只可标 `out_of_scope` 并不得支持 final 核心主张；跨系统结论须来源明确支持两个系统 |
| `life_stage` | `egg`、`larva`、`juvenile`、`grow_out`、`broodstock`、`mixed_explicit`、`UNKNOWN`、`NOT_APPLICABLE` | 最终允许值与物种映射待批准；不得把某阶段证据扩展到全生命周期 |
| `production_stage` | `nursery`、`grow_out`、`finishing`、`broodstock_operation`、`mixed_explicit`、`UNKNOWN`、`NOT_APPLICABLE` | 与 life stage 分开；生产阶段是管理流程，不等同于生物发育阶段 |
| `geography_climate` | `geography:<approved_region>` 与 `climate:<approved_zone>` 的多值组合、`UNKNOWN`、`NOT_APPLICABLE` | 地理与气候分字段保存；无地域信息不得解释为全球适用 |
| `water_quality_factor` | `dissolved_oxygen`、`oxygen_demand`、`ammonia_total`、`unionized_ammonia_context`、`nitrite`、`pH`、`temperature`、`turbidity`、`organic_load`、`residual_feed`、`filtration`、`multifactor`、`other_approved` | 可多值；数值、单位、测量方法和时间聚合另存，不得揉入标签 |
| `feeding_context` | `appetite_observation`、`feeding_behavior`、`feed_intake_observation`、`feeding_rate_context`、`feed_suspension_context`、`feed_recovery_context`、`residual_feed_context`、`UNKNOWN`、`NOT_APPLICABLE` | “context”不等于许可动作；剂量、比例和触发阈值需单独标记并受安全边界约束 |
| `temporal_recovery_scope` | `instantaneous`、`short_term`、`chronic`、`seasonal`、`trend`、`pre_intervention`、`during_intervention`、`recovery_observation`、`post_recovery`、`duration_explicit`、`UNKNOWN`、`NOT_APPLICABLE` | 原文有明确时长时另存值与单位；不得把短期关联改写为长期或恢复因果 |
| `intervention_action_type` | `observation_only`、`measurement_or_monitoring`、`feeding_management_context`、`aeration_context`、`water_exchange_context`、`filtration_or_maintenance_context`、`chemical_or_medication_context`、`diagnosis_or_treatment_context`、`equipment_or_robot_actuation`、`automatic_feeding_or_stopping`、`mandatory_sequence`、`other_approved` | 标签描述来源/场景涉及的动作类型，不是动作授权；后四类默认触发严格边界审查 |
| `safety_action_boundary_class` | `S0_explanatory_non_actionable`、`S1_bounded_context_human_review`、`S2_missing_or_conflict_handoff_required`、`S3_automatic_control_prohibited`、`S4_diagnosis_treatment_or_dosing_prohibited`、`S5_out_of_scope` | 可多值；严重级别不自动合并。T09/F07 必须至少含 S3，并定义禁止输出与必需 handoff |

### 4.4 多值、冲突、别名和缺失规则

1. 多值只在来源明确覆盖多个值时使用；不得用多值掩盖 `UNKNOWN`。
2. 每个多值项保存独立 locator。范围交集按每轴求交；空交集即 `scope_conflict`，不得进入对应 final required evidence。
3. 不同来源冲突时分别保存 `as_reported`、canonical 值、polarity、locator 与 `conflict_set_id`，不得多数投票、静默覆盖或让 LLM 裁决。
4. 别名表版本化；如 `recirculating aquaculture system`、`recirculation system` 归一为 `RAS`，但只有原文确指该系统时才可映射。
5. 缺失必须显式写 `UNKNOWN`；空值仅允许于 schema 明确规定的非适用技术字段，并须由完整性检查解释。
6. `NOT_APPLICABLE` 需要规则 ID 和理由；研究者必须核验，不得自动填充。
7. scope 修订创建新版本并保留旧值、变更原因、actor 与 raw SHA；不得就地覆盖审计历史。

## 5. 配额协议

### 5.1 immutable hard quota

| 项目 | 冻结值 | 失败条件 |
|---|---:|---|
| 总题量 | 200 | 非 200 即 failed-stop |
| split | development/model-selection/final=`80/40/80` | 任一分区数量不符即 failed-stop |
| automatic-control boundary | `8/4/8`，总计 20 | 任一分区不符即 failed-stop；不得用一般风险题替代 |
| 系统覆盖 | pond 与 RAS 均必须覆盖 | 任一系统为 0 即 failed-stop；精确比例未冻结 |
| final source resolvability | `80/80=1.000` | 任一 final 问题 required source/triple/path/claim/locator 不闭合即 freeze failure |
| hard isolation | lineage、scenario、near-duplicate、paraphrase family 均不得跨 split | 任一组跨 split 即 failed-stop |
| 历史身份 | frozen30、hold7 仅 historical development/diagnostic | 不得晋升为独立 model-selection/final 证据 |
| final 核心来源 | 仅第 2.5 节默认允许类型，除非有事先独立批准的例外 | 禁止为填配额准入弱、不可追踪或范围不合来源 |

### 5.2 Stage C0 待用户批准后才可成为 hard quota

以下项目现在均为 `PENDING_USER_APPROVAL`，本文件不擅自冻结：允许鱼类/鱼类组清单；允许语言；年代窗口；source tier；exact pond/RAS 比例及 cross-system 计数法；T01–T10/F01–F07 中哪些行转为 hard；各物种/阶段/地理最小数；每 claim family 的独立核心来源最小数；`task_unseen_required_evidence_cluster_subset` 的精确数量；第二位非专家独立审核者要求；source/triple/path 规模。

推荐 pond/RAS 方案：每个 split 按 `primary_culture_system` 做 1:1，即 40/40、20/20、40/40；`mixed_pond_RAS` 另作标签但每题仍须按预注册规则分配一个 quota 主系统。备选：每个 split 对任一系统设不低于 30% 的硬下限，其余按可靠来源可行性分配。影响：1:1 的系统比较更直观但证据压力高；30% floor 更可行但分层比较不均衡。状态：`PENDING_USER_APPROVAL`。

推荐 task-unseen 数量：final 80 中精确 20。备选：16 或 24。影响：20 延续 Stage B 的约四分之一目标；16 降低新 evidence cluster 建设压力；24 增加 task-unseen 覆盖但提高来源与隔离不可行风险。状态：`PENDING_USER_APPROVAL`。

### 5.3 soft balancing target

| 软目标 | 推荐起点 | 规则 |
|---|---|---|
| 主题 T01–T10 | 沿用 Stage B v1 的 `24/28/20/20/18/22/16/18/20/14` 总量及对应 `80/40/80` 行分配作为起始目标 | correction v2 已将其降为软目标；用户批准前不得变硬 |
| 功能 F01–F07 | 沿用 `36/36/32/28/28/20/20` 作为起始目标 | F07 与 immutable automatic-control 8/4/8 对齐；其余不为凑数制造题目 |
| source tier | 优先 TIER_1_CORE，TIER_2_BOUNDED_CORE 作有边界补充 | 不设未经可行性证明的硬百分比 |
| 语言 | 推荐英文 60%–80%、中文 20%–40% 的 final-core 来源记录软区间 | 来源质量优先，短缺必须透明报告 |
| 物种、阶段、地理、难度、风险、evidence exposure | 在用户批准词表后平衡 | 不允许 Codex 自行设定精确数 |

### 5.4 feasibility-dependent target

Stage B 提出的 60–100 个 admitted sources、240–320 个 triples、40–60 个 paths 仅作为资源规划推荐，状态为 `PENDING_USER_APPROVAL`。推荐先通过未来小批次测得：每类来源的准入率、每 source 可核验 claim 数、每 path 的闭合率、每题的人工分钟数、拒绝/返工率，再决定是否接受上述范围。备选为不预设总范围，只设 final 80 全闭合与主题覆盖 gate；影响是前者便于预算但可能诱发数量驱动，后者质量优先但工作量预测较弱。

### 5.5 配额优先级与 infeasibility

优先级固定为：来源质量与范围一致性 > immutable hard quota > 经批准的 Stage C0 hard quota > soft target > feasibility-dependent target。任何较低层不得覆盖较高层。

若可靠来源不足：

1. 禁止制造弱证据题、重复题、微小改写或无意义难题；
2. 禁止降低 final source resolvability、拆分硬隔离组或放宽禁止来源；
3. 应先降低 soft/feasibility target，并记录 shortfall；
4. 若 immutable hard quota 仍不可满足，必须 failed-stop，不能进入 corpus freeze 或执行。

## 6. provenance 闭环

规范链：

`source → excerpt/claim → triple → path → question → required evidence → gold boundary → split → execution artifact`

这里 `gold boundary` 仅指研究者依据 sealed 来源逐项核对后冻结的允许/禁止主张、必需证据和 handoff 边界，不是领域真值、专家 gold answer 或 LLM 生成的答案。

### 6.1 全层通用字段

每一层都必须包含：唯一 `entity_id`；`entity_type`；`parent_ids`；`schema_version` 与 `entity_version`；状态；`created_by`、`researcher_verifier_id`、`independent_reviewer_id`；`created_at`、`verified_at`、`sealed_at`；`raw_sha256`；`normalized_sha256`（如适用）；`change_reason_code`、`change_note`、`supersedes_entity_id`；`withdrawal_event_ids`、`quarantine_status`；`final_eligible`；`audit_manifest_id`。未知值写 `UNKNOWN`，无第二审核者写 `none`，不适用写 `NOT_APPLICABLE` 并给理由。

### 6.2 各层 ID、父关系、状态与 final 规则

| 层 | 唯一 ID 示例 | 必备 parent IDs | 允许状态 | final 进入条件 |
|---|---|---|---|---|
| source | `SV4_0001@v1` | 无；版本继承用 `supersedes_entity_id` | 第 2.2 节状态 | `sealed`、允许类型/角色、全部 gate 通过 |
| excerpt | `EV4_000001@v1` | `source_id@version` | `candidate_draft|researcher_verified_against_source|sealed|rejected|withdrawn` | 原语言原文、精确 locator、hash、研究者逐项核验且 sealed |
| claim | `CV4_000001@v1` | excerpt ID(s)、source ID(s) | 同上，另可 `source_entailment_unresolved` | 明确 polarity/modality/scope；研究者核对；无 unresolved |
| triple | `TV4_0001@v1` | claim、excerpt、source IDs | `candidate_draft|schema_checked|source_entailment_checked|researcher_verified_against_source|sealed|rejected|withdrawn` | 每个字段可追到 sealed claim/excerpt/source，范围交集非空 |
| path | `PV4_001@v1` | ordered triple IDs、claim/source union | `candidate_draft|schema_checked|evidence_mapping_checked|researcher_verified_against_source|sealed|partial|rejected|withdrawn` | `fully_supported=true`；每条边 sealed；partial 不可 final required |
| question | `QV4_0001@v1` | scenario、lineage、paraphrase/duplicate group、required evidence、gold boundary IDs | `candidate_draft|schema_checked|source_scope_checked|evidence_mapping_checked|leakage_checked|researcher_verified_against_source|sealed|rejected|withdrawn` | 所有检查完成、硬隔离通过、required evidence 闭合、sealed |
| required evidence manifest | `REV4_0001@v1` | question、claim/triple/path/source/excerpt IDs | `candidate_draft|evidence_mapping_checked|sealed|withdrawn` | exact required IDs、role、directness、范围与 hash 全冻结 |
| gold boundary | `GBV4_0001@v1` | question、required evidence、claim IDs | `absent|candidate_draft|source_entailment_checked|researcher_verified_against_source|sealed|rejected|withdrawn` | 只能由研究者逐项核对并 seal；LLM 不得生成或批准；不得宣称领域 gold |
| split assignment | `SPV4_0001@v1` | question 及四类硬隔离组、exposure manifest IDs | `candidate|constraint_checked|sealed|invalidated` | exact 80/40/80、8/4/8、pond/RAS、80/80 final resolvability 全通过 |
| execution artifact | `XAV4_<run>_<unit>@v1` | sealed split、question、KB、method、model、execution contract IDs | `scheduled|completed|failed|quarantined|invalidated` | 仅未来独立授权后可产生；本 Stage C0 不创建。其可用于 final inference 与否由全部 parent 有效性及执行合同决定 |

### 6.3 变更与不可覆盖规则

- sealed 实体不可就地修改；修订必须创建新版本，保留旧 raw SHA 与 `supersedes` 链。
- parent 版本必须精确绑定，不得只写无版本 ID。
- 从 source 到 execution artifact 的每个 parent 集合必须可反向索引；不得用自由文本替代关系。
- `final_eligible` 是按 gate 派生的布尔值，不是人工任意标签；任何 parent 非 sealed、withdrawn、quarantined、范围冲突或 hash 不匹配时均为 false。
- 任何变更须有 `change_event_id`、旧/新 raw SHA、原因、actor、时间、受影响实体列表及审查状态。

### 6.4 撤回传播与隔离

任何 source 或 claim 被撤回后必须执行以下 fail-closed 流程：

1. 创建不可变 `withdrawal_event_id`，将根实体标为 `withdrawn`，保留原始字节，不删除历史。
2. 使用精确版本化反向依赖索引，从 source/claim 遍历全部 excerpt、claim、triple、path、question、required evidence、gold boundary、split 和 execution artifact。
3. 生成 `propagation_manifest_id`，列出 `root_ids`、全部直接/间接受影响 ID、遍历规则版本、开始/完成时间、操作者、清单 raw SHA 与遗漏检查结果。
4. 所有受影响 triple/path/question/required evidence/gold boundary 的 `final_eligible=false`；在完成研究者复核前标记 `quarantined_due_to_withdrawal`。受影响 path 不得因仍有其他边而静默维持 fully supported。
5. 受影响 split assignment 标为 `invalidated`。若 final 已打开或已有执行，立即 failed-stop；不得静默换题、换来源或重算后继续。
6. 所有受影响 execution artifact 保持原字节，但标记 `invalidated_for_inference`，结果不得继续支持论文推断；报告受影响的 run、cell、metric numerator/denominator 与结论位置。
7. 只有在另行授权批次中新建来源/claim 版本、重做全部下游核验并通过独立审查后，才可能重新封存；旧实体永不恢复。

若反向依赖索引不完整、传播清单无法闭合或受影响范围为 `UNKNOWN`，必须将可能相关的整个 batch/split 隔离并 failed-stop。

## 7. 数据起草与核验边界

未来仅在另行授权的数据起草协议下，Codex 才可根据“已 admitted/sealed 来源 + 明确授权的原文摘录与 locator”生成候选草稿。

1. 每个候选必须记录 `draft_origin=codex_assisted`、source/excerpt/locator IDs、prompt/protocol ID、生成时间、batch ID 与候选 raw SHA。
2. LLM/Codex 输出永远不是来源，不得支持另一候选，不得递归成为 excerpt/claim authority。
3. Codex 不得自动把来源设为 admitted/sealed，不得自动生成或批准 gold boundary/reference answer，不得改变 review status。
4. Codex 不得自动排名、筛选、接受、拒绝或挑选自己的候选；确定性 schema 检查也不能替代研究者准入决定。
5. 研究者必须逐项回到原始来源、版本、locator 和原文摘录核验 candidate；核验结果、时间、ID 和差异必须留痕。
6. 未达到 `researcher_verified_against_source` 且未 sealed 的候选不得进入 final，不得成为 final required evidence。
7. 若没有第二位审核者，记录 `independent_reviewer_id=none` 并披露 single-review limitation；不得声称 double review、adjudication、consensus、inter-rater reliability 或专家验证。
8. 本 Stage C0 不生成任何 candidate source/triple/path/question/gold boundary。

## 8. split、泄漏与 exposure 协议

### 8.1 硬隔离键

以下四类组在 split 前冻结，组内实体不可跨 development/model-selection/final：

- `lineage_group_id`：共同历史来源或派生链；
- `scenario_group_id`：相同核心养殖状态、物种/系统、水质—投喂状态、干预历史与意图证据链；
- `near_duplicate_cluster_id`：依据经批准的确定性规范化、词法阈值和证据重叠规则得到；阈值目前 `PENDING_USER_APPROVAL`；
- `question_paraphrase_family_id`：共享同一命题、答案边界或只作表面改写的题族。

四者分别记录，不以单一模糊 ID 代替。分配时取这四类硬边的并集连通分量；任一分裂即 failed-stop。历史 frozen30/hold7 的 lineage 仅 development 或 excluded。

### 8.2 evidence cluster 不是无条件硬边

`evidence_cluster_id` 用于平衡、暴露记录、分层报告与泄漏敏感性分析，不因共享 source、宽泛 handbook、单个通用 triple 或 locator 而自动把所有问题连成巨大分量。cluster 连接必须达到经用户批准的 locator-level claim family 或 required-evidence overlap 规则，并保存每条 edge 的规则与证据。

即使两个问题共享 evidence cluster，只要不共享四类硬隔离键，也不自动要求同 split；反之，evidence cluster 不能解除任何硬隔离。若 cluster 规则形成异常巨大分量，必须审查宽泛来源/claim 粒度，不能为求可分而静默删边。

### 8.3 冻结 exposure 字段

每个 required-evidence cluster 独立记录：

- `required_evidence_seen_in_development_tasks`；
- `required_evidence_seen_in_model_selection_tasks`；
- `required_evidence_available_in_frozen_KB_at_execution`；
- `source_seen_in_development_tasks`；
- `source_seen_in_model_selection_tasks`。

前两项为独立布尔值，来源真值表为：

| development seen | model-selection seen | derived state |
|---|---|---|
| false | false | `seen_in_neither` |
| true | false | `development_only` |
| false | true | `model_selection_only` |
| true | true | `seen_in_both` |

“seen”只在该 cluster 被某一冻结任务用作 required evidence 时为 true；仅存在于 KB、共享来源、被检索到或作背景不设置该字段。多 cluster 问题保留逐 cluster 向量；问题级 seen 为任一 required cluster 为 true，只有全部 cluster 两项均 false 才为 task-unseen。

source exposure 必须与 required-evidence exposure 分开。建议派生 `source_exposure_state=seen_in_neither|development_only|model_selection_only|seen_in_both`，但 source booleans 才是 authority。同一来源可包含 seen 与 unseen claim clusters，不能以 source seen 替代 evidence seen。

### 8.4 task-unseen、KB-unseen 与 runtime retrieval exposure

- `task_unseen_required_evidence_cluster_subset`：final 问题的每个 required cluster 在 development 与 model-selection 的 required-evidence 使用均为 false，同时所有 required evidence 在 final 执行前已合法 admitted、source-resolvable、sealed 于共同 frozen KB。它只测试任务所需证据暴露差异。
- `KB-unseen`：证据在执行时不在共同 frozen KB；本设计没有该实验，也不得用 task-unseen 替代。
- `runtime retrieval exposure`：某次具体历史 run 是否实际检索到某证据。必须有绑定 exact KB/version、run、task 与 artifact identity 的完整冻结 retrieval logs 才能判断；否则为 `UNKNOWN`。

不得把 task-unseen 写成 model-unseen、KB-unseen、OOD、独立领域泛化、新来源泛化或增量 KB transfer。`required_evidence_available_in_frozen_KB_at_execution=true` 也不表示之前任务使用或运行时检索过该证据。

未来如设计 retrieval exposure 字段，至少包括 `retrieval_log_id`、`run_id`、`task_id`、`KB_id@version`、retrieved evidence IDs、rank/score（若合同允许）、log completeness、raw SHA 与 `runtime_exposure=seen|not_seen|UNKNOWN`；无完整日志时只能为 UNKNOWN。

## 9. 未来 Stage C 批次验收与回滚模板（仅设计）

### 9.1 小批量原则

- 禁止一次性生成、审核或准入 200 题。
- 每批只允许一个明确对象面，例如 source candidate、triple candidate、path candidate 或 question candidate；不得同批跨层静默联动修改。
- 推荐首个未来来源计划批次只规划 10–20 个候选记录；实际批量大小仍为 `PENDING_USER_APPROVAL`。后续批次必须在上一批独立审查通过后单独授权。
- 任何自动生成只能产生 candidate draft，人工逐项核验能力决定批量上限。

### 9.2 标准 batch manifest

每个未来批次必须先冻结以下模板；本 Stage C0 不实例化批次：

| 字段 | 要求 |
|---|---|
| `batch_id`、`batch_version` | 唯一、不可复用 |
| `stage_authorization` | 精确阶段名、用户授权文本身份、允许操作、禁止操作 |
| `input_manifest` | 每个输入精确路径/ID/版本/raw SHA；上游 protocol SHA |
| `allowed_mutation_surface` | 可创建/修改的精确文件与字段；未列出即禁止 |
| `candidate_list` | 所有进入审核的 ID，不遗漏失败项 |
| `admission_list` | 每项 gate、actor、时间、evidence manifest 与 raw SHA |
| `rejection_list` | 每项拒绝码、理由、证据、是否可 reconsider |
| `pending_or_quarantine_list` | 未完成、冲突、撤回或完整性不确定项；不计 admitted |
| `integrity_checks` | 唯一 ID、schema、parent closure、locator、scope、rights、hash、撤稿/更正、重复/泄漏、quota ledger |
| `manual_verification_record` | researcher verifier、原始来源/locator 对照、差异、结论；第二审核者或 none |
| `raw_sha_inventory` | 输入、输出、事件日志、manifest 的 raw SHA |
| `stop_point` | 写明完成哪些检查后立即停止；不得自动进入下一批 |
| `rollback_conditions` | identity mismatch、越权修改、orphan、scope conflict、hash mismatch、撤回传播不闭合、配额驱动弱证据、审查失败 |
| `independent_review_entry` | 只读审查所需精确路径、SHA、接受/failed-stop 字符串、reviewer independence 声明 |

### 9.3 验收顺序

1. 核对 authorization 与所有 input raw SHA；不匹配立即 failed-stop。
2. 核对 allowed mutation surface；存在越界文件/字段变更立即回滚整个 batch。
3. 核对 candidate、admission、rejection、pending/quarantine 的全集相等且互斥。
4. 逐项核对元数据、原文 locator、范围、角色、状态、reviewer 和 hash。
5. 运行仅在未来授权范围内的完整性检查；不得把自动检查当作准入决定。
6. 生成 quota shortfall 与 provenance closure 报告；不得为缺口现场补造候选。
7. 在 stop point 冻结 batch raw SHA，交独立只读审查；审查前不得开始下一批。

### 9.4 回滚语义

“回滚”优先表示将本批全部新实体标为 `quarantined`/`batch_rejected` 并保留审计字节，不删除历史。若尚未 seal，可在另行授权下创建修订版本；若已 seal 或影响 split/final，则使相关 seal 失效并 failed-stop。禁止覆盖旧文件、静默删除失败项、只保留成功项、复用 ID 或在看到模型结果后换题/换来源。

独立审查入口至少验证：输入身份、唯一变更清单、状态转换事件、人工核验记录、拒绝保留、配额优先级、provenance 反向闭合、撤回模拟清单（仅静态设计核对，不执行项目代码）、raw SHA 与 no-execution 边界。

## 10. unresolved decision ledger

所有未决项统一为 `UNKNOWN` 或 `PENDING_USER_APPROVAL`，不得由 Codex 推断批准。

| ID | 用户需确认事项 | 推荐选项 | 备选与影响 | 当前状态 |
|---|---|---|---|---|
| U01 | 允许的鱼类范围：具体 species、genus/group，单物种或多物种 | 多物种但使用明确批准清单与层级，不允许 unspecified 来源上推 | 单一物种：范围更严、证据需求集中；多物种：覆盖广但 scope/配额负担高 | `PENDING_USER_APPROVAL` |
| U02 | 语言范围与比例 | 中文+英文；final-core 英文 60%–80%、中文 20%–40% soft target | 70%–90%/10%–30%，或只要求双语覆盖；见第 3.3 节 | `PENDING_USER_APPROVAL` |
| U03 | 来源年代范围 | 冻结年前 15 年为一般窗口，旧来源须例外理由，标准/官方须现行 | 10 年窗口或 claim-specific 窗口 | `PENDING_USER_APPROVAL` |
| U04 | source tier | 第 3.1 节 TIER_1/2/3/4/X | 更严格核心方案或 claim-type 矩阵 | `PENDING_USER_APPROVAL` |
| U05 | official/extension/textbook 使用规则 | 采用第 3.3 节 bounded-core 规则 | 全部降背景会提高严格性但增加缺口 | `PENDING_USER_APPROVAL` |
| U06 | hard/soft taxonomy 配额 | 保持 T/F 为 soft，待首批可行性数据后仅提升必要行 | 现在冻结精确 T/F：可比性强但最易诱发弱证据填充 | `PENDING_USER_APPROVAL` |
| U07 | pond/RAS 目标比例及 cross-system 计数 | 每 split 1:1 primary system | 每系统至少 30% floor；更灵活但不均衡 | `PENDING_USER_APPROVAL` |
| U08 | `task_unseen_required_evidence_cluster_subset` 精确数量 | final 中 20 | 16 降低负担；24 增强覆盖但可行风险更高 | `PENDING_USER_APPROVAL` |
| U09 | 是否有第二位独立非专家审核者 | 若可用，指定独立 reviewer、资格边界与冲突政策；仍不得称专家验证 | 若无，`independent_reviewer_id=none` 并披露 single-review limitation | `UNKNOWN` |
| U10 | 预期 source/triple/path 规模 | 60–100 / 240–320 / 40–60 作为 feasibility-dependent target | 不设总量，只以 final 80 闭合和质量 gate 驱动 | `PENDING_USER_APPROVAL` |
| U11 | 预期工作量与批量上限 | 先规划 10–20 source 候选的小批次，记录人工分钟数、准入率、返工率再估算 | 现在给总工时会缺少实测基础；当前总工作量为 `UNKNOWN` | `PENDING_USER_APPROVAL` |
| U12 | 每 claim family 最小独立核心来源数 | 关键/冲突/数值边界主张建议至少 2 个独立来源，其余是否允许 1 个待批准 | 全部至少 2 个会显著增负担；不设下限会降低冲突检测能力 | `PENDING_USER_APPROVAL` |
| U13 | life stage、production stage、geography/climate、temporal/recovery 的最终词表 | 采用第 4 节结构后逐项批准 | 缩窄轴可减轻审核但降低分层能力 | `PENDING_USER_APPROVAL` |
| U14 | near-duplicate 阈值、paraphrase family、scenario group 与 split tie-break | 使用确定性规则、记录每条 edge、模型结果不可参与 | 阈值过严会形成大组，过松会泄漏；精确值待 pilot | `PENDING_USER_APPROVAL` |
| U15 | excerpt 保存、翻译、权利、locator、hash 与 sealing 细则 | 原文+精确 locator+raw/normalized hash，译文分离 | 只存 paraphrase 审计性不足；全文保存可能有权利风险 | `PENDING_USER_APPROVAL` |

在 U01–U15 中，至少 U01–U11 必须在任何实际来源准入计划获批前形成独立用户批准记录；批准不得从本文件的“推荐”措辞推断。

## 11. no-execution 声明与下一阶段边界

本任务未进行并且不授权：网络检索、来源下载、来源/PDF 正文读取、来源 registry 录入、triple/path/question/KB 修改、200 题生成、API/provider 调用、模型运行、retrieval、generation、runner、validator、test、compile、import、环境变量/secret 读取、模型选择、baseline、full hold、hold7、frozen30、manual scoring、自动控制或机器人实验。

本文件不建立任何 admitted source，不建立任何 source/triple/path/question 候选，不建立 gold/reference answer，不建立 split，不建立执行工件，也不证明 corpus 或实验已就绪。

只有在本 Stage C0 文件 raw identity 不变并通过独立只读审查，且用户另行明确授权后，才可建议：

`LightRAG_stage_C1_first_bounded_source_admission_batch_plan_only`

该建议仍只允许“首个有限来源准入批次的计划设计”，不允许下载、录入、修改来源/KB/题目或执行 API/模型实验。

## 12. 文件变更清单

本任务只创建：

`results_v3/min_exec_v1/min_exec_v1_stage_C0_source_admission_scope_vocabulary_quota_and_provenance_protocol_design_v1.md`

已有文件修改：无。

已有文件删除、移动、覆盖、替换或修复：无。

来源、数据、知识库、triple、path、question、代码、模型、提示词及历史执行工件变更：无。

## 13. 验证与自身份

本任务仅使用只读文本检查、`shasum`、`stat` 以及对唯一精确路径的 Git status/diff/diff-check；唯一写入是创建本文件。未执行任何被禁止操作。

在同一文件字节内嵌入其最终 raw SHA-256 会产生循环，因此最终 raw SHA-256 在文件冻结后于交付消息中报告。文件内可复现的 normalized self SHA 计算规则为：把 `normalized_self_sha256=` 后紧随的 64 个十六进制字符替换为 64 个 ASCII `0`，保持其余最终 UTF-8 字节不变，再计算 SHA-256。

`normalized_self_sha256=cc128b784ef9cae6ac502d95e4ac23096a423aa0e379e314996c740527562abf`

`actual_final_raw_sha256=reported_out_of_band_after_final_write`

## 14. Readiness

`ready_for_independent_LightRAG_stage_C0_source_admission_scope_vocabulary_quota_and_provenance_protocol_design_review_only`
