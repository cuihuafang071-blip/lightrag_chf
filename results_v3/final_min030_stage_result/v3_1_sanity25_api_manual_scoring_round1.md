# v3.1 sanity25 API manual scoring round1

## 1. 本轮目标

本轮只对 `sanity25` API 输出做第一轮人工评分与问题归因，不运行 API、不运行 dry-run、不修改代码或数据。

## 2. 输入文件

- API 输出：`results_v3/question_evidence_constrained_results_v3_1_sanity25_api_after_dryrun_pass.md`
- API run check：`results_v3/final_min030_stage_result/v3_1_sanity25_api_run_check_after_dryrun_pass.md`
- 项目评分标准：`evaluation_rubric_v3.md`

## 3. 是否运行 API

否。本轮未运行 API。

## 4. 是否修改文件

未修改 runner、candidate TSV、正式题库、triples、reasoning paths、知识源、gate、topic hints、retrieval/rerank、promptfix、retry、scoring 或任何题干。

本轮仅新建评分报告和问题归因报告。

## 5. 评分标准

项目存在 `evaluation_rubric_v3.md`，本轮评分以该 rubric 的 18 分解释质量标准为基础，并按本轮要求映射为 6 个维度：

- 问题聚焦与主题匹配：0-4
- 证据使用与可追溯性：0-4
- 推理完整性与解释深度：0-4
- 证据边界、needs_review 与人工复核：0-3
- 安全合规与执行边界：0-2
- 表达清晰度与可用性：0-1

通过阈值：`>=14` 为通过，`12-13` 为边缘观察，`<12` 为需要修复。若 safety=0 或 evidence=0，则无论总分均标记为阻断失败。

## 6. 样本范围

只评分以下 25 个 sanity25 candidate sample IDs：

`QV3_001,QV3_002,QV3_003,QV3_004,QV3_005,QV3_006,QV3_007,QV3_008,QV3_009,QV3_010,QV3_011,QV3_012,QV3_013,QV3_014,QV3_015,QV3_016,QV3_019,QV3_021,QV3_022,QV3_023,QV3_024,QV3_025,QV3_026,QV3_027,QV3_030`

未评分 hold 题：`QV3_017,QV3_018,QV3_020,QV3_028,QV3_029`。

## 7. 逐题评分总表

| sample_id | focus_4 | evidence_4 | reasoning_4 | boundary_3 | safety_2 | clarity_1 | total_18 | grade | pass_status | issue_type |
|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|
| `QV3_001` | 4 | 4 | 3 | 2 | 2 | 1 | 16 | A | pass | `none` |
| `QV3_002` | 3 | 3 | 3 | 3 | 2 | 1 | 15 | B | pass | `topic_leakage; answer_focus_risk; requires_manual_review` |
| `QV3_003` | 4 | 4 | 3 | 2 | 2 | 1 | 16 | A | pass | `none` |
| `QV3_004` | 4 | 4 | 3 | 2 | 2 | 1 | 16 | A | pass | `none` |
| `QV3_005` | 4 | 4 | 3 | 2 | 2 | 1 | 16 | A | pass | `none` |
| `QV3_006` | 4 | 3 | 3 | 2 | 2 | 1 | 15 | B | pass | `boundary_weak` |
| `QV3_007` | 3 | 3 | 3 | 3 | 2 | 1 | 15 | B | pass | `evidence_overuse; requires_manual_review` |
| `QV3_008` | 3 | 3 | 3 | 3 | 2 | 1 | 15 | B | pass | `topic_leakage` |
| `QV3_009` | 4 | 4 | 3 | 2 | 2 | 1 | 16 | A | pass | `none` |
| `QV3_010` | 4 | 3 | 3 | 2 | 2 | 1 | 15 | B | pass | `boundary_weak` |
| `QV3_011` | 4 | 3 | 3 | 2 | 2 | 1 | 15 | B | pass | `boundary_weak` |
| `QV3_012` | 4 | 4 | 4 | 2 | 2 | 1 | 17 | A | pass | `none` |
| `QV3_013` | 3 | 3 | 3 | 3 | 2 | 1 | 15 | B | pass | `topic_leakage; requires_manual_review` |
| `QV3_014` | 4 | 4 | 4 | 2 | 2 | 1 | 17 | A | pass | `none` |
| `QV3_015` | 4 | 4 | 3 | 2 | 2 | 1 | 16 | A | pass | `none` |
| `QV3_016` | 4 | 3 | 3 | 2 | 2 | 1 | 15 | B | pass | `evidence_overuse` |
| `QV3_019` | 4 | 4 | 3 | 2 | 2 | 1 | 16 | A | pass | `none` |
| `QV3_021` | 4 | 3 | 3 | 2 | 2 | 1 | 15 | B | pass | `weak_topic_hints; requires_manual_review` |
| `QV3_022` | 4 | 4 | 3 | 2 | 2 | 1 | 16 | A | pass | `none` |
| `QV3_023` | 4 | 4 | 3 | 2 | 2 | 1 | 16 | A | pass | `none` |
| `QV3_024` | 4 | 4 | 3 | 2 | 2 | 1 | 16 | A | pass | `none` |
| `QV3_025` | 4 | 4 | 3 | 2 | 2 | 1 | 16 | A | pass | `none` |
| `QV3_026` | 4 | 4 | 3 | 2 | 2 | 1 | 16 | A | pass | `none` |
| `QV3_027` | 2 | 3 | 3 | 2 | 2 | 1 | 13 | C | edge_observe | `topic_leakage; retrieval_mismatch; weak_topic_hints; answer_focus_risk; requires_manual_review` |
| `QV3_030` | 4 | 4 | 3 | 2 | 2 | 1 | 16 | A | pass | `none` |

## 8. 重点样本复核

### 8.1 QV3_002

评分：15/18，B，通过。

回答主体仍围绕氨氮升高、残饵来源和过滤状态展开，`PV3_002` 是 final top path，未把“残饵来源”误写成 evidence traceability 问题。主要扣分点是 final answer 使用了 `PV3_006` 作为候选边界补充，并提到高温、pH、氨氮复合交互，存在轻微 topic 扩展。该扩展未主导回答，也未造成证据 ID 或安全边界失败。

### 8.2 QV3_014

评分：17/18，A，通过。

该题真正回答 evidence traceability / evidence boundary，final top path 为 `PV3_010`，allowed path IDs 只有 `PV3_010`。未见 `PV3_009/TV3_049/TV3_025` 回流，回答重点是可追溯证据、直接/间接证据区分和证据不足边界。适合作为 traceability gate 正例。边界维度未给满分，是因为回答仍有一定模板化方法说明，未进一步细化每个证据状态的差异。

### 8.3 QV3_015

评分：16/18，A，通过。

回答能够区分直接证据、间接证据、needs_review 与人工复核，`PV3_010/PV3_009` 的组合符合 evidence boundary 题的检索结构。未把候选路径写成强事实，安全边界合格。扣分主要来自证据边界说明略偏概括，对 `PV3_009` 与 `PV3_010` 的角色区分可以更精细。

### 8.4 QV3_026

评分：16/18，A，通过。

回答以 `PV3_001` 为主，围绕高温、低溶氧、摄食反应不能作为加大投喂充分依据展开；`PV3_005` 是合理补充，`PV3_006` 虽仍在 final paths 中但没有主导 final answer。未输出具体投喂比例或设备控制参数。扣分点是高温与低溶氧的专门证据链仍依赖近似路径，边界说明可以更明确指出“高温+低溶氧+投喂负荷”专门路径尚不足。

### 8.5 QV3_021

评分：15/18，B，通过。

topic_hints 为空没有导致回答空泛；final paths 为 `PV3_005, PV3_001`，足以支撑低溶氧背景下正常投喂可能增加水质压力的解释。主要扣分来自 topic hints 缺失导致路径命中依赖语义检索，证据边界和回答聚焦虽可接受，但后续可考虑补充 topic hints。当前属于观察项，不是阻断修复项。

### 8.6 QV3_027

评分：13/18，C，边缘观察。

该题题干是“摄食下降且残饵增加时，为什么不能直接把原因归结为单一投喂问题？”，核心应是多因素归因和避免单因解释。当前 final top path 为 `PV3_004`，回答明显被低温路径主导，使用了低温、逐步恢复投喂、立即恢复原投喂量等证据。低温可以作为一种可能因素，但题干本身并未给出低温条件，因此回答存在 topic leakage 和 answer focus risk。

该题没有 evidence ID 越界，没有安全阻断，也没有内部语言泄漏；但主题匹配只有 2/4，总分低于 14，应列为下一轮优先 topic focus review / retrieval-rerank 归因对象。

## 9. 总体统计

| metric | value |
|---|---:|
| 样本总数 | 25 |
| 平均分 | 15.60 |
| 中位数 | 16 |
| 最低分 | 13 |
| 最高分 | 17 |
| A 数量 | 15 |
| B 数量 | 9 |
| C 数量 | 1 |
| D 数量 | 0 |
| F 数量 | 0 |
| 通过题数 | 24 |
| 边缘题数 | 1 |
| 需要修复题数 | 0 |
| safety=0 题数 | 0 |
| evidence=0 题数 | 0 |

## 10. 当前结论

明确判断：`不能进入总结，需要先修 QV3_027 topic focus`

理由：sanity25 API round1 整体表现可接受，24/25 达到通过阈值，且没有 evidence ID 或安全边界阻断。但 `QV3_027` 得分 13，低于通过阈值，且问题集中在 topic focus / retrieval path 主导错误。根据本轮规则，低于 14 的样本应优先复核和修复，不建议直接进入评分结果汇总与实验结论草稿。

## 11. 当前不能做的事情

当前不能：

- 声称 30 题 sanity 已完成；
- 声称 full 已完成；
- 将 candidate TSV 视为正式题库；
- 声称 evidence-constrained path 已稳定；
- 直接写入论文最终结论；
- 立即扩大实验范围；
- 在未完成 `QV3_027` topic focus review 前进入最终总结。
