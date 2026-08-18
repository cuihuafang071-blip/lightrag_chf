# LightRAG Stage C0 user decisions and decision-freeze record v1

## 0. 阶段、目的与非授权边界

- 当前阶段：`LightRAG_stage_C0_user_decisions_and_decision_freeze_record_only`。
- 本文件只把用户于 2026-07-21 明确批准的 U01–U15 写成版本化、可审计的 Stage C0 decision-freeze record。
- 本文件不创建或规划实际 source candidate，不开展来源检索、下载、正文读取、准入、封存、数据扩充、KB 修改、题目创建或任何实验。
- 本文件通过独立审查前不得进入 Stage C1。即使通过，也最多只能建议 `LightRAG_stage_C1_first_bounded_source_admission_batch_plan_only`；该建议仍不是检索、下载、candidate 创建、来源准入或数据生成授权。
- Stage C0 v1、correction v2、correction v3 的证据边界继续有效：`domain_expert_available=false`、`domain_truth_validity=UNKNOWN`，不得声称专家验证、领域真值、double review、adjudication、inter-rater reliability、生产有效性或自动控制能力。

## 1. 冻结身份表与 entry gate

唯一输出路径在首次写入前不存在。主输入 raw SHA-256 与 normalized self SHA-256 精确匹配；其 Section 1 身份表中的全部输入也精确匹配。

| 冻结输入 | 精确路径 | 要求值与实测 SHA-256 | Gate |
|---|---|---|---|
| correction v3 raw | `results_v3/min_exec_v1/min_exec_v1_stage_C0_source_admission_scope_vocabulary_quota_and_provenance_protocol_design_correction_v3.md` | `fca3a1c28256a09a58eac111ea43ddc9eac2b28f82c4274c4640dcd403bbf9c7` | MATCH |
| correction v3 normalized self | 同上；按 correction v3 Section 11 的归一化规则 | `b96e9e77318244d5b3124ecdd7f9c9c125dda96bb9e2eb6b4681d0d377aa3c4d` | MATCH |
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

任一身份后续不匹配时，本记录失效并立即使用：

`LightRAG_stage_C0_user_decisions_and_decision_freeze_record_v1_failed_stop`

## 2. 用户批准证据

| 字段 | 冻结值 |
|---|---|
| `approval_evidence_id` | `C0-USER-APPROVAL-20260721-001` |
| `approval_source` | `user_explicit_confirmation` |
| `approval_date` | `2026-07-21` |
| `timezone` | `Asia/Singapore` |
| `confirmation_text` | `同意全部推荐方案，U09=无第二位审核者` |
| `approval_time` | `UNKNOWN`；用户未提供具体时分秒，不得编造 |
| `approved_items` | `U01–U15`，按用户本任务中逐项给出的 exact frozen values 解释 |
| `approval_scope` | 仅 Stage C0 协议决定；不授权 Stage C1 或任何来源/数据实施 |

原文：

> 同意全部推荐方案，U09=无第二位审核者

本 evidence ID 被 U01–U15 每条决定共同引用。共同引用只表示同一次明确用户确认，不省略各条的 exact frozen value。

## 3. 决策类型与执行语义

允许的原子 `decision_type` 为：

- `hard`：违反即 fail-closed/failed-stop，除非该决定明确含版本化例外流程；
- `soft`：用于平衡和报告，不能凌驾于来源质量、范围、provenance 或 immutable hard constraints；不足时报告 shortfall，不得制造弱证据；
- `feasibility-dependent`：仅是规划范围或根据未来受控观察再决定的量，不是验收指标；
- `procedural`：冻结操作顺序、审查、披露、保存或变更 gate。

一项 U 决定可包含多个原子控制，因此 `decision_type` 可列出多个值；每个值的适用字段在 exact frozen value 与 enforcement consequence 中明确，不能把整条复合决定错误地升级为 hard quota。

## 4. U01–U15 完整决策矩阵

| Decision ID | U项 | Exact frozen value | Decision type | Applies to | Rationale | Enforcement consequence | Change-control rule | User approval evidence | Status |
|---|---|---|---|---|---|---|---|---|---|
| `C0DF-U01-v1` | U01 | 多物种限定清单为：尼罗罗非鱼、鲤、鲫、草鱼、大口黑鲈。所有证据必须保持原始物种范围，不得跨物种外推；新增物种须另行版本化审批。 | `hard` | source、excerpt、claim、triple、path、question_core、required evidence、gold boundary、question_package、scope checks | 冻结研究对象边界并阻止未获证据支持的跨物种扩展。 | 非清单物种不得进入当前 final-core 范围；物种 scope 不相交或外推即 `final_eligible=false`/failed-stop。 | 新增、删除、合并、改名或层级改变任何物种，均须新的 decision amendment、用户明确批准和独立审查；不得静默使用别名扩范围。 | `C0-USER-APPROVAL-20260721-001` | `APPROVED_AND_FROZEN` |
| `C0DF-U02-v1` | U02 | 中文和英文均允许。final-core 来源以英文 70%、中文 30% 为 soft target，允许在英文 60%–80%、中文 20%–40% 范围内浮动；不得为满足比例降低来源质量。 | `hard`（允许语言）+ `soft`（比例） | source language、excerpt language、final-core source balance、quota reporting | 同时保留中英文证据覆盖，并把语言比例限定为质量优先的平衡目标。 | 非中文/英文来源不在当前允许范围；比例超出浮动区间时报告 shortfall/imbalance，但不得用弱来源补齐，也不得仅因比例不足降低已合格来源等级。 | 允许语言、70/30 目标或浮动区间的修改须 amendment；soft 比例不得无 amendment 升级为 hard quota。 | `C0-USER-APPROVAL-20260721-001` | `APPROVED_AND_FROZEN` |
| `C0DF-U03-v1` | U03 | 一般年代窗口为 2011—2026 年。更早奠基性来源仅能通过带理由的例外记录进入；标准、指南及官方材料必须核对现行版本。 | `hard` + `procedural` | source admission、version/retraction/correction checks、exception records | 冻结一般时效边界，同时保留可审计的早期奠基来源入口。 | 2011 年以前的来源默认不可按一般路径进入；无理由例外记录即拒绝。标准/指南/官方材料未核对现行版本时不得 admitted/sealed/final-core。 | 年代窗口或例外规则变更须 amendment；每个早期来源仍需独立 exception record，不因本决定自动获准。 | `C0-USER-APPROVAL-20260721-001` | `APPROVED_AND_FROZEN` |
| `C0DF-U04-v1` | U04 | 采用 `TIER_1_CORE`、`TIER_2_BOUNDED_CORE`、`TIER_3_BACKGROUND`、`TIER_4_STRESS`、`TIER_X_PROHIBITED`。各 tier 的角色与限制沿用 Stage C0 v1 Section 3.1。 | `hard` | source tier、evidence role、final-core eligibility、required evidence | 冻结单一、可审查的来源层级体系。 | 每个来源必须归入一个受控 tier；TIER_3/4/X 不得被静默当作 unrestricted final core，TIER_X 禁止准入。 | tier 集合、定义、角色或映射变化须 amendment；不得以 `other` 或自由文本绕过。 | `C0-USER-APPROVAL-20260721-001` | `APPROVED_AND_FROZEN` |
| `C0DF-U05-v1` | U05 | official、university extension、textbook/monograph 按 bounded-core 管理，可支持术语、适用范围、成熟机制和安全边界；不得单独闭合精确阈值、剂量、具体行动或因果效果。 | `hard` | source role、claim type、support directness、required evidence、gold boundary | 防止把实务/权威背景材料错误扩展为定量行动或因果证据。 | 对精确阈值、剂量、具体行动或因果效果，若只有这些 bounded-core 来源则 evidence closure 失败；不得进入 final required evidence closure。 | 支持角色扩展或单源例外须 amendment；不能由 source admission actor 自动批准。 | `C0-USER-APPROVAL-20260721-001` | `APPROVED_AND_FROZEN` |
| `C0DF-U06-v1` | U06 | T01–T10、F01–F07 保持 soft balancing targets。除既有冻结的总量 200、development/model-selection/final=`80/40/80`、automatic-control=`8/4/8` 等约束外，不新增 hard taxonomy quota。 | `soft` + `hard`（禁止静默升级） | topic/function balance、quota ledger、candidate planning、split feasibility | 保留主题与功能覆盖导向，同时避免配额驱动弱证据题。 | T/F shortfall 必须报告但不能以弱证据补齐；不得将任何 T/F 行变为 hard。既有 immutable hard constraints 继续强制。 | T/F 目标或 hard/soft 身份变化须 amendment；soft→hard 尤其需要用户明确批准与独立审查。 | `C0-USER-APPROVAL-20260721-001` | `APPROVED_AND_FROZEN` |
| `C0DF-U07-v1` | U07 | 每个 split 内 pond 和 RAS 分别不少于 30%，其余比例由可靠来源可行性决定；不强制 1:1，不得为凑比例制造弱证据题。按冻结 split 大小，pond 与 RAS 各自最低覆盖数为 development 24、model-selection 12、final 24。 | `hard`（30% floor）+ `feasibility-dependent`（其余比例） | question_package culture-system scope、split assignment、quota ledger | 确保两个系统均有实质覆盖，同时给可靠来源可行性留出空间。 | 任一 split 中 pond 或 RAS 低于 30% 即 split freeze failure；超过 floor 的分配不设硬比例。来源不足时不得造弱题，应 failed-stop 或回到获准流程。 | floor、分母、系统定义或其余比例若改变须 amendment；不得把未强制的剩余比例解释为 1:1。 | `C0-USER-APPROVAL-20260721-001` | `APPROVED_AND_FROZEN` |
| `C0DF-U08-v1` | U08 | final 80 中固定 20 题属于 `task_unseen_required_evidence_cluster_subset`。必须继续区分 task-unseen、KB availability、source exposure 与 runtime retrieval exposure。 | `hard` | exposure manifest、split assignment、final subset、reporting vocabulary | 冻结可审查的 task-required-evidence exposure 子集，同时避免泛化/KB-unseen 误称。 | final subset 数量非 20、任一 membership gate 不满足或 exposure 概念混用时 split freeze failure。runtime retrieval 无完整日志时仍为 `UNKNOWN`。 | 数量、membership 或 exposure 语义变化须 amendment；不得将 task-unseen 改称 model-unseen、KB-unseen、OOD 或泛化。 | `C0-USER-APPROVAL-20260721-001` | `APPROVED_AND_FROZEN` |
| `C0DF-U09-v1` | U09 | 无第二位独立非专家审核者。流程为 single-review，不得声称 double review、adjudication、inter-rater reliability 或专家验证；论文和数据文档必须披露该限制。 | `procedural` + `hard`（声明边界） | reviewer fields、admission/sealing records、paper、data card、limitations | 真实记录审核资源，阻止将单人审核误报为独立复核或专家验证。 | `independent_reviewer_id=none`；所有相关工件必须标 single-review limitation。出现被禁止声明即 review failure。 | 未来增加第二审核者须 amendment，记录其独立性/角色并独立审查；不得追溯性改称既有单审为双审。 | `C0-USER-APPROVAL-20260721-001` | `APPROVED_AND_FROZEN` |
| `C0DF-U10-v1` | U10 | `60–100 sources`、`240–320 triples`、`40–60 paths` 仅为 feasibility-dependent planning ranges，不是完成指标或 hard quotas。 | `feasibility-dependent` | resource planning、workload estimate、shortfall reporting | 保留资源尺度估算，同时避免数量替代质量与闭合 gate。 | 落在范围内不自动表示完成；超出或不足不单独构成失败。来源质量、provenance 与 final 80/80 closure 优先。 | 范围或其用途改变须 amendment；不得在 batch/acceptance 中静默作为硬完成阈值。 | `C0-USER-APPROVAL-20260721-001` | `APPROVED_AND_FROZEN` |
| `C0DF-U11-v1` | U11 | 未来首个来源批次只允许规划 10 个 source candidates，并记录人工分钟数、准入率、拒绝率和返工率，再决定后续批量与工作量。本决定不授权当前创建 candidate 或编写实际批次计划。 | `procedural` + `feasibility-dependent` | future first bounded source-batch plan、workload evidence、later batch sizing | 用最小受控计划建立工作量与可行性证据，避免一次性扩张。 | 当前不得创建 candidate 或批次计划。未来如另行授权 C1 plan，首批计划上限/规模为恰好 10 个 candidate slots，并必须预设四项工作量指标；后续批量在观察和再批准前保持未定。 | 首批数量、指标或后续批量规则改变须 amendment；未来观测不得自动修改本记录。 | `C0-USER-APPROVAL-20260721-001` | `APPROVED_AND_FROZEN` |
| `C0DF-U12-v1` | U12 | 关键安全边界、冲突及数值类 claim 原则上至少需要 2 个相互独立的合格核心来源；普通直接事实允许 1 个合格核心来源。来源独立性必须可追踪，不得把同源转述计为独立来源。 | `hard` | claim、triple/path、required evidence、gold boundary、source-independence audit | 对高风险、冲突和定量主张提高独立支持门槛，同时允许普通直接事实保持可行。 | 关键安全/冲突/数值 claim 少于 2 个可追踪独立合格核心来源时不得闭合；普通直接事实至少 1 个。同源转述、同一原始研究的二次叙述或不可追踪关系不计独立。 | 类别、最小数或独立性规则变化须 amendment；任何例外必须另行用户批准并独立审查，不能由 Codex/LLM 决定。 | `C0-USER-APPROVAL-20260721-001` | `APPROVED_AND_FROZEN` |
| `C0DF-U13-v1` | U13 | 采用 Stage C0 完整受控词表结构；当前不冻结物种、阶段、地理等精确数量配额。缺失值严格使用 `UNKNOWN` 或 `NOT_APPLICABLE`，不得推断补齐。 | `procedural` + `hard`（缺失语义） | 全层 scope fields、vocabulary versioning、quota design、missingness | 保持 scope 可追踪并避免用未给出的范围信息制造普适性。 | 未知/不适用必须显式编码并给规则；不得自动补齐。除 U01 清单与其他已冻结 gate 外，不得凭本决定增加精确 scope 数量配额。 | 词表结构、缺失语义或精确数量配额变化须 amendment；别名更新不得扩大 scope。 | `C0-USER-APPROVAL-20260721-001` | `APPROVED_AND_FROZEN` |
| `C0DF-U14-v1` | U14 | 采用确定性的 lineage、scenario、near-duplicate、paraphrase 隔离规则。具体相似度阈值等待未来小规模 pilot 后另行冻结；阈值冻结前不得进行正式 split。 | `procedural` + `feasibility-dependent`（阈值） | isolation rules、pilot、isolation manifest、formal split gate | 冻结可复现的硬隔离类别，同时避免在无 pilot 证据时擅定阈值。 | 可设计确定性字段/规则，但当前相似度阈值仍未冻结；在版本化 threshold decision 通过前，正式 split 必须 blocked。 | pilot 后阈值必须通过新的 versioned amendment、用户明确批准和独立审查；不得依据模型结果调阈值。 | `C0-USER-APPROVAL-20260721-001` | `APPROVED_AND_FROZEN` |
| `C0DF-U15-v1` | U15 | 默认只保存必要原文摘录、精确 locator 及 raw/normalized hash，不默认保存全文；译文与原文必须分离；权限为 `UNKNOWN` 或不足时一律 fail-closed，例外须另行批准。 | `procedural` + `hard`（rights gate） | source/excerpt storage、translation、rights matrix、hash/sealing、exception control | 最小化内容保存并保持来源可定位、翻译可区分和权限风险可控。 | 默认不得保存全文；译文不得替代原文。rights UNKNOWN/不足时禁止相应保存、admission/sealing/final-core；无批准例外不得继续。 | 保存范围、翻译规则、rights 状态或例外须 amendment/独立 exception record、用户批准和独立审查；不得因公开 URL 推断许可。 | `C0-USER-APPROVAL-20260721-001` | `APPROVED_AND_FROZEN` |

## 5. hard、soft、feasibility 与 pilot-pending 分类汇总

### 5.1 已冻结 hard constraints

本 decision record 新冻结或确认的 hard controls：

1. U01 五种允许鱼类与禁止跨物种外推；
2. U02 允许语言仅中文和英文；
3. U03 一般年代窗口 2011—2026、早期来源需例外、标准/指南/官方材料需核对现行版本；
4. U04 五级 source tier；
5. U05 bounded-core 的支持边界；
6. U06 禁止把 T/F soft targets 静默升级为 hard；
7. U07 每个 split 的 pond、RAS 各不少于 30%；
8. U08 final 中 task-unseen required-evidence-cluster subset 恰为 20；
9. U09 single-review 事实与禁止声明；
10. U12 按 claim 类别的核心来源最小数与独立性；
11. U13 UNKNOWN/NOT_APPLICABLE 缺失规则；
12. U14 阈值未冻结前禁止正式 split；
13. U15 最小保存与 rights fail-closed gate。

继续继承的 immutable hard constraints 包括但不限于：总量 200；development/model-selection/final=`80/40/80`；automatic-control=`8/4/8`；pond/RAS 均覆盖；final `80/80=1.000` source-resolvable；lineage/scenario/near-duplicate/paraphrase hard isolation；历史 frozen30/hold7 不得晋升为独立 model-selection/final 证据；Qwen2.5-14B 不是最终模型。

### 5.2 soft balancing targets

- U02 final-core 来源目标为英文 70%、中文 30%，允许英文 60%–80%、中文 20%–40% 浮动；
- U06 T01–T10、F01–F07 全部保持 soft balancing targets；
- Stage C0 v1 中未被本记录明确升级的 source tier mix、物种/阶段/地理/难度/风险平衡仍不是 hard 数量配额。

任何 soft shortfall 都必须报告；不得通过弱证据、重复题、无意义难题或范围外推补齐。

### 5.3 feasibility-dependent ranges

- U07 超过 pond/RAS 30% floor 的剩余比例由可靠来源可行性决定；
- U10 的 60–100 sources、240–320 triples、40–60 paths 仅作规划范围；
- U11 在未来获准首个 10-candidate plan 后，后续批量与总工作量由人工分钟数、准入率、拒绝率、返工率决定；当前仍未确定。

feasibility range 不能成为完成指标、验收阈值或来源质量替代品。

### 5.4 未来 pilot 后才能决定的参数

- U14 的 near-duplicate 等具体相似度阈值；
- U11 首个 10-candidate 计划之后的批量大小与工作量；
- 任何需基于小规模 pilot 才能量化、且本记录未给出 exact value 的实施参数。

这些参数当前不是 `UNKNOWN` 的漏洞，而是有明确 gate 的 deferred decisions。必须形成新的版本化 amendment、用户明确批准并通过独立审查；在此之前不得正式 split 或自动推进。

## 6. 与 Stage C0 v1/correction v2/correction v3 的继承关系

1. Stage C0 v1 是来源准入、source tier、受控词表、配额、provenance、drafting、leakage、批次和 unresolved ledger 的基础协议。
2. correction v2 在冲突处 supersede v1，冻结无环 DAG、question_package、source/excerpt 跨批次状态、严格 lineage、rights 矩阵和 decision-freeze 前置门控。
3. correction v3 在冲突处 supersede correction v2，冻结 isolation/exposure 内部记录模式和 RDIM pre-split/post-split/post-execution 生命周期。
4. 本记录不 supersede 上述结构规则；它只把 v1 U01–U15 的 pending/unknown 决策替换为 Section 4 的 `APPROVED_AND_FROZEN` values。
5. 若本记录的 exact user decision 与 v1 的推荐/备选文字不同，以本记录为 decision authority；结构实现仍须遵守 correction v2/v3。
6. 本记录不改变既有 no-execution、non-expert、domain-truth、自动控制、split role 或 provenance 边界。

继承顺序为：Stage C0 v1 → correction v2（局部结构 supersession）→ correction v3（辅助 manifest/RDIM 局部 supersession）→ 本 decision record（U01–U15 决策值）。

## 7. 变更控制规则

1. 本文件一经独立审查通过即作为 `decision_freeze_record_version=v1`；不得就地修改、覆盖、补写或删除任一 U 项。
2. 任何 U01–U15 的修改都必须创建新的版本化 `decision_amendment_id`，至少记录：被修改 decision ID、旧/新 exact value、decision type 变化、理由、影响面、迁移/失效范围、用户新的明确确认文本、批准日期/时区、raw SHA 和独立审查结论。
3. amendment 必须由用户明确批准；推荐、默认、沉默、Codex 推断、pilot 结果或批次短缺均不构成批准。
4. amendment 通过独立审查前不得生效；旧记录保留，不得静默覆盖。
5. soft target 不得在无 amendment 时升级为 hard quota；feasibility range 不得升级为验收指标；procedural gate 不得被“可行性”绕过。
6. 变更若影响已封存 parent/hash、manifest、split 或执行工件，必须按 correction v2/v3 的版本化、撤回传播和 fail-closed 规则处理；不得原地修补。
7. 新增物种、早期来源例外、rights 例外、第二审核者、相似度阈值、来源角色例外或 claim 最小证据例外，均须使用相应 amendment/exception record 并独立审查。

## 8. Stage C1 门控

1. 本记录必须先以 raw identity 不变通过独立只读审查；审查前不得进入 Stage C1。
2. 本记录 readiness 只表示可进行独立审查，不表示 source/corpus/KB/实验 readiness。
3. 通过独立审查后，只能建议用户另行授权：

   `LightRAG_stage_C1_first_bounded_source_admission_batch_plan_only`

4. 该未来 Stage C1 也只能是首个有限来源准入批次的计划；按 U11 仅规划 10 个 source candidate slots，并预设人工分钟数、准入率、拒绝率、返工率记录。它不得因本文件自动开始。
5. 本记录绝不授权实际来源检索、下载、PDF/正文读取、candidate record 创建、source admission/sealing、registry/KB/triple/path/question 修改或数据生成。
6. 任何把 `APPROVED_AND_FROZEN` 解释为“已执行”“已准入”“已构建”“已验证”或“可直接进入 C1”的行为均为 gate violation 和 failed-stop。

## 9. no-execution 与非授权声明

本任务未进行并且不授权：联网检索、来源下载、来源/PDF 正文读取、source candidate 创建、source registry/triple/path/question/KB/代码/历史文件修改、数据扩充、API/provider、模型、retrieval、generation、runner、validator、test、compile、import、manual scoring、环境变量/secret 读取、模型选择、baseline、hold7、frozen30、full hold、正式 split、automatic control、机器人实验或 Stage C1。

本文件只记录用户决定。它不建立任何 source、excerpt、claim、triple、path、question_core、required evidence、gold boundary、question_package、manifest、RDIM、split、KB 或 execution artifact，也不证明任何来源科学正确、专家验证或生产有效。

## 10. 文件变更清单

本任务只创建：

`results_v3/min_exec_v1/min_exec_v1_stage_C0_user_decisions_and_decision_freeze_record_v1.md`

已有文件修改：无。

已有文件删除、移动、覆盖、补写、替换或修复：无。

correction v3、correction v2、Stage C0 v1、其他冻结输入、来源、candidate、数据、KB、代码、模型与历史执行工件变更：无。

## 11. 验证与自身份

本任务仅使用只读文本检查、`shasum`、`stat` 及对唯一精确路径的 Git status/diff/diff-check；唯一写入是创建本 decision-freeze record。未执行任何被禁止操作。

在同一文件字节中嵌入其最终 raw SHA-256 会形成循环，因此最终 raw SHA-256 在文件冻结后于交付消息中报告。文件内 normalized self SHA 的复现规则为：把 `normalized_self_sha256=` 后紧随的 64 个十六进制字符替换为 64 个 ASCII `0`，保持其余最终 UTF-8 字节不变，再计算 SHA-256。

`normalized_self_sha256=79b6d71d24cd5f950adda3029554359e0ae6dffd9bc84b03406af318022c8b09`

`actual_final_raw_sha256=reported_out_of_band_after_final_write`

## 12. Readiness

`ready_for_independent_LightRAG_stage_C0_user_decisions_and_decision_freeze_record_v1_review_only`
