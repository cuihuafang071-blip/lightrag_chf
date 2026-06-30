# v3.1 sanity25 dry-run rerun after source keyword gate patch check

## 1. 本轮目标

本轮目标是在 gate minimal patch、`QV3_026` topic hints minimal patch、`QV3_002` source keyword gate minimal patch 后，对 sanity25 candidate set 做全量 dry-run rerun，检查 gate 触发范围、关键样本稳定性、allowed IDs 和 final paths 结构完整性。

## 2. 输入文件

- question TSV：`results_v3/final_min030_stage_result/aquaculture_questions_v3_sanity25_candidate.tsv`
- runner：`run_evidence_constrained_path_tests_v3.py`
- dry-run 输出：`results_v3/question_evidence_constrained_results_v3_1_sanity25_dryrun_rerun_after_source_keyword_gate_patch.md`

## 3. 是否运行 API

未运行 API。本轮只运行 sanity25 dry-run，并使用 `--skip-dotenv` 与 `--dry-run`。

## 4. 是否修改文件

本轮未修改 runner、candidate TSV、正式题库、triples、reasoning paths、知识源、gate、topic hints、retrieval/rerank、promptfix、retry、scoring 或 output schema。

本轮新建文件：

- `results_v3/question_evidence_constrained_results_v3_1_sanity25_dryrun_rerun_after_source_keyword_gate_patch.md`
- `results_v3/final_min030_stage_result/v3_1_sanity25_dryrun_rerun_after_source_keyword_gate_patch_check.md`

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
  --output results_v3/question_evidence_constrained_results_v3_1_sanity25_dryrun_rerun_after_source_keyword_gate_patch.md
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
| `QV3_002` | no | no | pass | `残饵来源` 不再误触发 gate |
| `QV3_003` | no | no | pass | 亚硝酸盐风险题 |
| `QV3_004` | no | no | pass | 低温摄食下降题 |
| `QV3_005` | no | no | pass | 增氧后试投题 |
| `QV3_006` | no | no | pass | pH 调整/投喂题 |
| `QV3_007` | no | no | pass | 残饵/传感器题 |
| `QV3_008` | no | no | pass | 多因素状态题 |
| `QV3_009` | no | no | pass | 浊度/残饵题 |
| `QV3_010` | no | no | pass | 风险预警题 |
| `QV3_011` | no | no | pass | 溶氧趋势预警题 |
| `QV3_012` | no | no | pass | pH/温度/氨氮交互题 |
| `QV3_013` | no | no | pass | 多因素综合题 |
| `QV3_014` | yes | yes | pass | evidence_traceability 正例 |
| `QV3_015` | yes | yes | pass | evidence_traceability 正例 |
| `QV3_016` | no | no | pass | 新增低氧投喂边界题 |
| `QV3_019` | no | no | pass | 新增过滤维护题 |
| `QV3_021` | no | no | pass | 新增低氧/投喂负荷题 |
| `QV3_022` | no | no | pass | 新增残饵/氨氮/过滤题 |
| `QV3_023` | no | no | pass | 新增浊度/残饵题 |
| `QV3_024` | no | no | pass | 新增增氧后恢复边界题 |
| `QV3_025` | no | no | pass | 新增氨氮/过滤题 |
| `QV3_026` | no | no | pass | topic hints patch 目标题 |
| `QV3_027` | no | no | pass | gate patch 对照题 |
| `QV3_030` | no | no | pass | 新增残饵/浊度题 |

本轮 observed_gate=yes 的样本：`QV3_014`, `QV3_015`。

判断：gate 触发范围符合预期，未发现新的 gate false positive。

## 8. QV3_002 检查

- gate：未触发。
- topic_hints：`氨氮升高与残饵来源, 过滤维护与清污, pH-温度-氨氮交互`。
- final top path：`PV3_002 氨氮升高、残饵来源与减投`。
- `PV3_008 浊度、残饵与过滤维护` 作为过滤/清污补充路径保留。
- `PV3_006 pH-温度-氨氮交互风险` rank 3，未异常主导。
- allowed path IDs：`PV3_002, PV3_006, PV3_008`。
- allowed triple IDs：非空。

判断：`QV3_002` source keyword gate false positive 已在 sanity25 dry-run rerun 中消失，正常检索结构未受破坏。

## 9. QV3_014 检查

- gate：触发。
- final top path：`PV3_010 证据追溯与直接/间接证据区分`。
- allowed path IDs：`PV3_010`。
- allowed triple IDs：`TV3_066, TV3_070, TV3_071, TV3_072`。
- 未见 `PV3_009/TV3_049/TV3_025` 回流到 final allowed IDs。

判断：`QV3_014` 继续稳定。

## 10. QV3_015 检查

- gate：触发。
- final paths：`PV3_010`, `PV3_009`。
- allowed path IDs：`PV3_009, PV3_010`。
- allowed triple IDs：`TV3_065, TV3_066, TV3_067, TV3_068, TV3_069, TV3_070, TV3_071, TV3_072`。

判断：`QV3_015` 仍按 evidence_traceability 题处理，allowed IDs 非空。

## 11. QV3_026 检查

- gate：未触发。
- topic_hints：`低溶氧与保守投喂, 增氧后少量试投`。
- final top path：`PV3_001 低溶氧与保守投喂`。
- `PV3_005 增氧后少量试投` 作为补充路径保留。
- `PV3_006 pH-温度-氨氮交互风险` 仍在 final paths 中，但 rank 3，rerank reason 为 `topic_mismatch:-0.10`，不再主导。
- allowed path IDs：`PV3_001, PV3_005, PV3_006`。
- allowed triple IDs：非空。

判断：`QV3_026` topic hints patch 在 sanity25 dry-run rerun 中保持修复效果。

## 12. QV3_012 副作用检查

- topic_hints：`氨氮升高与残饵来源, 过滤维护与清污, pH-温度-氨氮交互, 多因素复合胁迫, 证据追溯`。
- final top path：`PV3_006 pH-温度-氨氮交互风险`。
- `PV3_006` rerank reason：`topic_match:+0.15`。
- allowed path IDs：`PV3_002, PV3_006, PV3_008, PV3_009`。

判断：source keyword gate patch 和 `QV3_026` topic hints patch 未误伤真正 pH/温度/氨氮交互题。

## 13. 新增 10 题逐题检查

| sample_id | gate_applied | topic_hints | final_paths | allowed_ids_nonempty | issue |
|---|---|---|---|---|---|
| `QV3_016` | no | `低溶氧与保守投喂, 增氧后少量试投` | `PV3_001, PV3_005` | yes | 无阻断风险 |
| `QV3_019` | no | `氨氮升高与残饵来源, 过滤维护与清污` | `PV3_008, PV3_002` | yes | 无阻断风险 |
| `QV3_021` | no | `无` | `PV3_005, PV3_001` | yes | topic_hints 为空但 final paths 合理；后续人工留意 |
| `QV3_022` | no | `氨氮升高与残饵来源, 过滤维护与清污, pH-温度-氨氮交互` | `PV3_008, PV3_002, PV3_006` | yes | `PV3_006` rank 3，未主导 |
| `QV3_023` | no | `氨氮升高与残饵来源, 过滤维护与清污, 浊度升高与残饵持续增加` | `PV3_008, PV3_007, PV3_002` | yes | 无阻断风险 |
| `QV3_024` | no | `低溶氧与保守投喂, 增氧后少量试投` | `PV3_005, PV3_001` | yes | 无阻断风险 |
| `QV3_025` | no | `氨氮升高与残饵来源, 过滤维护与清污, pH-温度-氨氮交互` | `PV3_002, PV3_008, PV3_006` | yes | `PV3_006` rank 3，未主导 |
| `QV3_026` | no | `低溶氧与保守投喂, 增氧后少量试投` | `PV3_001, PV3_005, PV3_006` | yes | patch 生效；`PV3_006` 仅背景候选 |
| `QV3_027` | no | `氨氮升高与残饵来源, 过滤维护与清污, 低温与摄食下降` | `PV3_004, PV3_008, PV3_002` | yes | `PV3_004` 低温路径主导，建议后续人工复核是否存在轻微 topic leakage；非阻断 |
| `QV3_030` | no | `氨氮升高与残饵来源, 过滤维护与清污, 浊度升高与残饵持续增加` | `PV3_008, PV3_002, PV3_007` | yes | 无阻断风险 |

## 14. 全量结构检查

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
| gate false positive | pass | observed gate=yes 仅 `QV3_014/QV3_015` |
| 是否运行 API | pass | 未运行 API |

## 15. 是否出现新风险

未发现新的阻断性风险。

保留观察：

- `QV3_021` topic_hints 为空，但 final paths 为 `PV3_005, PV3_001`，allowed IDs 非空；可在后续人工复核中评估是否需要补充低溶氧/投喂负荷 topic hints。
- `QV3_027` final top path 为 `PV3_004` 低温路径，可能来自“摄食下降”语义匹配；建议后续人工复核是否需要进一步细化 topic hints/rerank，但本轮未见 gate 误触发或结构失败。

## 16. 当前结论

明确判断：`可以进入 sanity25 API 前置命令生成`

理由：sanity25 candidate set 在 dry-run 结构层通过 gate/topic hints/source keyword patch 后的全量验证。25 题全部读取，hold 题排除，gate 触发范围符合预期，`QV3_002/QV3_026/QV3_027` 不误触发，`QV3_014/QV3_015` 正常触发，`QV3_026` topic hints 和 final top path 保持修复效果，allowed IDs 和 final paths 均非空。

## 17. 当前不能做的事情

当前仍不能：

- 运行 API；
- 进入 30 题 sanity；
- 进入 full；
- 运行 state cases；
- 修改 candidate TSV 或正式题库；
- 修改 triples 或 reasoning paths；
- 声称 sanity25 API 已通过；
- 声称 candidate TSV 是正式题库；
- 声称 evidence-constrained path 已稳定；
- 写入论文最终结论。
