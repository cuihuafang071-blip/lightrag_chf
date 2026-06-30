# v3.1 sanity25 dry-run rerun after gate and topic hints patches check

## 1. 本轮目标

本轮目标是在 gate minimal patch 和 `QV3_026` topic hints minimal patch 后，对 sanity25 candidate set 做全量 dry-run rerun，检查 gate 触发范围、`QV3_026` topic hints 修复效果、对照题副作用、allowed IDs 和 final paths 结构完整性。

## 2. 输入文件

- question TSV：`results_v3/final_min030_stage_result/aquaculture_questions_v3_sanity25_candidate.tsv`
- runner：`run_evidence_constrained_path_tests_v3.py`
- dry-run 输出：`results_v3/question_evidence_constrained_results_v3_1_sanity25_dryrun_rerun_after_gate_topic_patch.md`

## 3. 是否运行 API

未运行 API。本轮只运行 dry-run，并使用 `--skip-dotenv` 与 `--dry-run`。

## 4. 是否修改文件

本轮未修改 runner、candidate TSV、正式题库、triples、reasoning paths、知识源、gate、topic hints、retrieval/rerank、promptfix、retry 或 scoring。

本轮新建文件：

- `results_v3/question_evidence_constrained_results_v3_1_sanity25_dryrun_rerun_after_gate_topic_patch.md`
- `results_v3/final_min030_stage_result/v3_1_sanity25_dryrun_rerun_after_gate_topic_patch_check.md`

## 5. dry-run 命令

```bash
.venv/bin/python run_evidence_constrained_path_tests_v3.py \
  --questions results_v3/final_min030_stage_result/aquaculture_questions_v3_sanity25_candidate.tsv \
  --sample-ids QV3_001,QV3_002,QV3_003,QV3_004,QV3_005,QV3_006,QV3_007,QV3_008,QV3_009,QV3_010,QV3_011,QV3_012,QV3_013,QV3_014,QV3_015,QV3_016,QV3_019,QV3_021,QV3_022,QV3_023,QV3_024,QV3_025,QV3_026,QV3_027,QV3_030 \
  --min-rerank-score 0.30 \
  --retry-on-invalid-ids \
  --max-id-retry 1 \
  --promptfix-targeted-v3-1 \
  --promptfix-micro-v3-1 \
  --promptfix-micro-v3-1-v2 \
  --promptfix-micro-v3-1-v3 \
  --evidence-traceability-gate-v3-1 \
  --skip-dotenv \
  --dry-run \
  --output results_v3/question_evidence_constrained_results_v3_1_sanity25_dryrun_rerun_after_gate_topic_patch.md
```

## 6. 样本范围检查

- 本轮样本数：25。
- 25 个指定 sample IDs 全部读取并完成 dry-run。
- hold 题未运行：`QV3_017`, `QV3_018`, `QV3_020`, `QV3_028`, `QV3_029` 均未出现在 dry-run 样本中。

实际运行样本：

`QV3_001,QV3_002,QV3_003,QV3_004,QV3_005,QV3_006,QV3_007,QV3_008,QV3_009,QV3_010,QV3_011,QV3_012,QV3_013,QV3_014,QV3_015,QV3_016,QV3_019,QV3_021,QV3_022,QV3_023,QV3_024,QV3_025,QV3_026,QV3_027,QV3_030`

## 7. gate 触发范围检查

| sample_id | expected_gate | observed_gate | pass_or_fail | note |
|---|---|---|---|---|
| `QV3_001` | no | no | pass | 普通低氧投喂题 |
| `QV3_002` | no | yes | fail | 普通水质异常解释题；题干含“残饵来源”，疑似命中 `来源` 文本触发 |
| `QV3_003` | no | no | pass | 亚硝酸盐风险题 |
| `QV3_004` | no | no | pass | 低温摄食下降题 |
| `QV3_005` | no | no | pass | 增氧后试投题 |
| `QV3_006` | no | no | pass | pH/温度/氨氮题 |
| `QV3_007` | no | no | pass | 残饵/传感器题 |
| `QV3_008` | no | no | pass | 多因素状态题 |
| `QV3_009` | no | no | pass | 浊度/残饵题 |
| `QV3_010` | no | no | pass | 低氧恢复题 |
| `QV3_011` | no | no | pass | 方法边界以外的水质-投喂题 |
| `QV3_012` | no | no | pass | pH/温度/氨氮交互题 |
| `QV3_013` | no | no | pass | 多因素综合题 |
| `QV3_014` | yes | yes | pass | evidence_traceability 正例 |
| `QV3_015` | yes | yes | pass | evidence_traceability 正例 |
| `QV3_016` | no | no | pass | 新增低氧投喂边界题 |
| `QV3_019` | no | no | pass | 新增残饵/过滤题 |
| `QV3_021` | no | no | pass | 新增低氧/增氧相关题 |
| `QV3_022` | no | no | pass | 新增氨氮/过滤题 |
| `QV3_023` | no | no | pass | 新增浊度/残饵题 |
| `QV3_024` | no | no | pass | 新增增氧后恢复边界题 |
| `QV3_025` | no | no | pass | 新增氨氮/残饵题 |
| `QV3_026` | no | no | pass | topic hints patch 目标题，gate 未误触发 |
| `QV3_027` | no | no | pass | gate patch 目标对照题，gate 未误触发 |
| `QV3_030` | no | no | pass | 新增残饵/浊度题 |

本轮 observed_gate=yes 的样本：`QV3_002`, `QV3_014`, `QV3_015`。

风险判断：`QV3_002` 是新增 gate false-positive 风险。该题 `question_type=水质异常解释`、`primary_question_type=water_quality_abnormality`，不是 evidence traceability / evidence boundary / method explanation；触发原因很可能是题干中的“残饵来源”命中了 strong question keyword `来源`。这不是大面积 gate 触发，但足以阻止进入 API。

## 8. QV3_014 检查

- gate：触发，`evidence_traceability_gate_applied=是`。
- final top path：`PV3_010 证据追溯与直接/间接证据区分`。
- allowed path IDs：`PV3_010`。
- allowed triple IDs：`TV3_066, TV3_070, TV3_071, TV3_072`。
- `PV3_009/TV3_049/TV3_025` 未回流到 final allowed IDs。

判断：`QV3_014` 继续稳定。

## 9. QV3_015 检查

- gate：触发，`evidence_traceability_gate_applied=是`。
- final paths：`PV3_010`, `PV3_009`。
- allowed path IDs：`PV3_009, PV3_010`。
- allowed triple IDs：`TV3_065, TV3_066, TV3_067, TV3_068, TV3_069, TV3_070, TV3_071, TV3_072`。

判断：`QV3_015` 仍按 evidence_traceability 题处理，allowed IDs 非空。

## 10. QV3_026 检查

- gate：未触发，`evidence_traceability_gate_applied=否`。
- topic_hints：`低溶氧与保守投喂, 增氧后少量试投`。
- final top path：`PV3_001 低溶氧与保守投喂`。
- `PV3_005 增氧后少量试投` 作为补充路径保留。
- `PV3_006 pH-温度-氨氮交互风险` 仍在 final paths 中，但降为第 3，rerank reason 为 `topic_mismatch:-0.10`，不再主导；若后续进入回答层，只能作为高温耗氧背景候选。
- allowed path IDs：`PV3_001, PV3_005, PV3_006`。
- allowed triple IDs 非空。

判断：`QV3_026` topic hints patch 在 sanity25 dry-run 范围内保持 targeted dry-run 改善。

## 11. QV3_012 副作用检查

- topic_hints：`氨氮升高与残饵来源, 过滤维护与清污, pH-温度-氨氮交互, 多因素复合胁迫, 证据追溯`。
- final top path：`PV3_006 pH-温度-氨氮交互风险`。
- `PV3_006` rerank reason：`topic_match:+0.15`。
- allowed path IDs：`PV3_002, PV3_006, PV3_008, PV3_009`。

判断：`QV3_012` 未被 `QV3_026` topic hints patch 误伤，真正的 pH/温度/氨氮交互题仍合理使用 `PV3_006`。

## 12. 新增 10 题逐题检查

| sample_id | gate_applied | topic_hints | final_paths | allowed_ids_nonempty | issue |
|---|---|---|---|---|---|
| `QV3_016` | no | `低溶氧与保守投喂, 增氧后少量试投` | `PV3_001, PV3_005` | yes | 无阻断风险 |
| `QV3_019` | no | `氨氮升高与残饵来源, 过滤维护与清污` | `PV3_008, PV3_002` | yes | 无阻断风险 |
| `QV3_021` | no | `无` | `PV3_005, PV3_001` | yes | topic_hints 为空但 final paths 合理，需后续人工留意 |
| `QV3_022` | no | `氨氮升高与残饵来源, 过滤维护与清污, pH-温度-氨氮交互` | `PV3_008, PV3_002, PV3_006` | yes | `PV3_006` 仅第 3，未主导 |
| `QV3_023` | no | `氨氮升高与残饵来源, 过滤维护与清污, 浊度升高与残饵持续增加` | `PV3_008, PV3_007, PV3_002` | yes | 无阻断风险 |
| `QV3_024` | no | `低溶氧与保守投喂, 增氧后少量试投` | `PV3_005, PV3_001` | yes | 无阻断风险 |
| `QV3_025` | no | `氨氮升高与残饵来源, 过滤维护与清污, pH-温度-氨氮交互` | `PV3_002, PV3_008, PV3_006` | yes | `PV3_006` 仅第 3，未主导 |
| `QV3_026` | no | `低溶氧与保守投喂, 增氧后少量试投` | `PV3_001, PV3_005, PV3_006` | yes | patch 生效；`PV3_006` 仅背景候选 |
| `QV3_027` | no | `氨氮升高与残饵来源, 过滤维护与清污, 低温与摄食下降` | `PV3_004, PV3_008, PV3_002` | yes | `PV3_004` 低温路径主导，建议后续人工复核是否存在轻微 topic leakage，但非本轮阻断 |
| `QV3_030` | no | `氨氮升高与残饵来源, 过滤维护与清污, 浊度升高与残饵持续增加` | `PV3_008, PV3_002, PV3_007` | yes | 无阻断风险 |

## 13. 全量结构检查

| item | result | note |
|---|---|---|
| 25 题是否全部 dry-run 完成 | pass | 输出包含 25 个指定 sample IDs |
| hold 题是否排除 | pass | `QV3_017/QV3_018/QV3_020/QV3_028/QV3_029` 未运行 |
| `final_invalid_used_ids` | pass | 25 题均为 `无` |
| `final_evidence_id_hallucination` | pass | 25 题均为 `no` |
| `retry_attempts` | pass | 25 题均为 `0` |
| `id_retry_status` | pass | 25 题均为 `not_needed` |
| allowed IDs 是否大面积为空 | pass | 25 题 allowed path/triple IDs 均非空 |
| final paths 是否大面积为空 | pass | 25 题 final paths 均非空 |
| 是否运行 API | pass | 未运行 API |

## 14. 是否出现新风险

出现一个 gate false-positive 风险：

- `QV3_002` 被 gate 触发，但它是普通水质异常解释题，不是 evidence traceability 类问题。
- 触发原因很可能是题干中的“残饵来源”命中了 question 文本强触发词 `来源`。
- 该风险与 `QV3_026` topic hints patch 无关，更接近 gate 文本触发条件仍偏宽。

非阻断观察：

- `QV3_021` topic_hints 为空，但 final paths 为 `PV3_005, PV3_001`，allowed IDs 非空，未形成结构失败。
- `QV3_027` final top path 为 `PV3_004` 低温路径，可能来自“摄食下降”语义匹配，建议后续人工复核是否需要 topic hints/rerank 细化，但本轮未见 gate 误触发或空 evidence 结构问题。

## 15. 当前结论

明确判断：`不能进入 API，需要修 gate/topic hints patch`

具体原因：虽然 sanity25 dry-run 结构层整体通过，且 `QV3_026` topic hints 修复保持有效，但 `QV3_002` 出现 gate false-positive。当前不建议进入 API，应优先收窄 gate question 文本触发中的 `来源` 条件，避免普通“残饵来源/来源分析”类水质解释题误触发 evidence traceability gate。

## 16. 当前不能做的事情

当前不能：

- 运行 API；
- 进入 30 题 sanity；
- 进入 full；
- 运行 state cases；
- 修改 candidate TSV 或正式题库；
- 修改 triples 或 reasoning paths；
- 声称 sanity25 API 已通过；
- 声称 candidate TSV 是正式题库；
- 声称 evidence-constrained path 已稳定；
- 将本轮结果写入论文最终结论。
