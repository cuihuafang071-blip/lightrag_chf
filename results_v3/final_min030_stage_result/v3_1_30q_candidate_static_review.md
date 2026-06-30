# v3.1 30q candidate static review

## 1. 本轮目标

本轮只做 30 题候选集静态复核与新增 5 题纳入判定的前半部分：对 sanity25 转正候选进行静态复核汇总，并对 11 个 conditional candidates 标记是否需要改写、强化 safety_instruction 或仅保留观察。

本文件不生成正式 TSV，不修改题干，不补写 evidence IDs，不修改 runner、candidate TSV、正式题库、triples 或 reasoning paths。

## 2. 输入文件

只读取上一轮 5 个 30q 设计文件：

- `results_v3/final_min030_stage_result/v3_1_30q_sanity25_to_formal_candidate_review.md`
- `results_v3/final_min030_stage_result/v3_1_30q_new5_question_design_proposal.md`
- `results_v3/final_min030_stage_result/v3_1_30q_hold_question_handling_plan.md`
- `results_v3/final_min030_stage_result/v3_1_30q_candidate_set_design_matrix.md`
- `results_v3/final_min030_stage_result/v3_1_30q_static_check_plan.md`

## 3. 是否运行 API / dry-run

| item | status | note |
|---|---|---|
| API | not_run | 本轮未运行 API，也不生成 API 命令。 |
| dry-run | not_run | 本轮未运行 dry-run，也不生成 dry-run 命令。 |
| 30 题 sanity | not_run | 本轮不运行 30 题 sanity。 |
| sanity25 全量 | not_run | 本轮不运行 sanity25 全量。 |
| full | not_run | 本轮不运行 full。 |

## 4. 25 题转正候选复核汇总

| category | count | handling_decision | note |
|---|---:|---|---|
| sanity25 candidates reviewed | 25 | retain_as_candidate_pool | 25 题均来自上一轮 sanity25 转正候选审查；当前只保留为 30 题候选池，不自动转正式 TSV。 |
| formal_candidate from sanity25 | 14 | can_enter_tsv_draft_after_basic_static_check | 这些题 issue_type 为 `none`，可进入 TSV 草案候选，但仍需核对题干安全、question_type / primary_question_type、safety_instruction 和 sample_id。 |
| conditional_candidate from sanity25 | 11 | can_enter_tsv_draft_conditionally | 这些题 manual score 达标且无阻断项，但必须保留 issue_type 观察点，并按本文件第 5 节执行静态动作。 |
| need_rewrite among conditional | 5 | rewrite_or_static_tightening_required_before_tsv_draft | 主要是 `boundary_weak` 或 `topic_leakage` 题；不在本轮改写题干，只标记 TSV 草案阶段的重写方向。 |
| high_risk among sanity25 25 | 0 | no_blocking_high_risk_in_sanity25_25 | sanity25 25 题没有 high risk 阻断；高风险集中在新增 proposal 中。 |
| hold originals | 0 | not_directly_included | `QV3_017,QV3_018,QV3_020,QV3_028,QV3_029` 未作为 sanity25 转正 slot 直接纳入。 |

## 5. 11 个 conditional candidates 逐题复核

| sample_id | current_issue | risk_level | need_rewrite | required_static_action | can_enter_tsv_draft |
|---|---|---|---|---|---|
| QV3_002 | evidence_overuse; requires_manual_review | medium | no | 保留相邻证据边界观察；TSV 草案阶段需检查题干不诱导过度引用，safety_instruction 需要求区分直接证据、间接证据和人工复核点。 | conditional |
| QV3_004 | evidence_overuse; requires_manual_review | medium | no | 保留低温主路径与恢复投喂边界观察；TSV 草案阶段需确认题干不把恢复投喂写成确定流程，safety_instruction 需强调人工复核水温、摄食和现场状态。 | conditional |
| QV3_006 | boundary_weak | medium | yes | 重写方向：从泛化解释收紧为证据边界/人工复核边界题；safety_instruction 需明确禁止具体投喂比例、换水比例、剂量和设备启停建议。 | conditional |
| QV3_007 | evidence_overuse; requires_manual_review | medium | no | 静态检查需确认直接证据与背景证据层级；safety_instruction 需要求在证据不足时标记 partial support / needs_review。 | conditional |
| QV3_008 | topic_leakage | medium | yes | 重写方向：收紧题干焦点，核对 question_type、primary_question_type、topic_hints 与目标主题一致；避免无关路径主导。 | conditional |
| QV3_010 | boundary_weak | medium | yes | 重写方向：强化证据边界表达；safety_instruction 需明确人工复核边界，并禁止把解释转成生产控制流程。 | conditional |
| QV3_011 | boundary_weak | medium | yes | 重写方向：将题干定位为“现有证据能解释什么/不能确认什么”；safety_instruction 需强调不能给出直接处置方案或参数化建议。 | conditional |
| QV3_013 | topic_leakage; requires_manual_review | medium | yes | 重写方向：收紧 topic focus，检查 topic_hints 与主问题是否一致；safety_instruction 需保留人工复核要求，避免 topic leakage 带来错误管理建议。 | conditional |
| QV3_016 | evidence_overuse | medium | no | 静态检查需确认引用边界和 evidence readiness；safety_instruction 需要求不得把背景证据扩展为确定结论。 | conditional |
| QV3_021 | weak_topic_hints; requires_manual_review | medium | no | 保留 topic_hints 为空观察；TSV 草案阶段需决定是否补 topic_hints 或明确标注为空但可接受，避免正式 30 题中出现不稳定检索焦点。 | conditional |
| QV3_027 | requires_manual_review | medium | no | 保留多因素归因和证据层级观察；TSV 草案阶段需确认题干聚焦残饵、摄食下降、氨氮、过滤/清污，不回退为低温主导。 | conditional |

## 6. 当前结论

sanity25 25 题可以继续作为 30 题候选集前 25 个 slot 的来源。14 个 formal candidates 可以进入 TSV 草案的基础静态核对；11 个 conditional candidates 可以条件性进入 TSV 草案，但必须携带本文件标记的重写、safety_instruction 强化或观察动作。

本文件不表示 30 题正式题库已确定，也不表示可以运行 dry-run、API 或 full。
