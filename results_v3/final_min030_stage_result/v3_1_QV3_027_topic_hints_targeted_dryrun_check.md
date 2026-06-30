# v3.1 QV3_027 topic hints targeted dry-run check

## 1. 本轮目标

本轮目标是通过 targeted dry-run 验证 `QV3_027` topic hints minimal patch 是否生效，并检查真实低温题 `QV3_004` 及相关对照样本是否出现副作用。

## 2. 输入文件

- question TSV：`results_v3/final_min030_stage_result/aquaculture_questions_v3_sanity25_candidate.tsv`
- runner：`run_evidence_constrained_path_tests_v3.py`
- dry-run 输出：`results_v3/question_evidence_constrained_results_v3_1_QV3_027_topic_hints_targeted_dryrun.md`

## 3. 是否运行 API

否。本轮未运行 API。

## 4. 是否运行 dry-run

是。本轮只运行指定 8 个 targeted samples 的 dry-run。

## 5. 是否修改文件

本轮未修改 runner、candidate TSV、正式题库、triples、reasoning paths、知识源、gate、topic hints、retrieval/rerank、promptfix、retry、scoring 或 output schema。

本轮新建文件：

- `results_v3/question_evidence_constrained_results_v3_1_QV3_027_topic_hints_targeted_dryrun.md`
- `results_v3/final_min030_stage_result/v3_1_QV3_027_topic_hints_targeted_dryrun_check.md`

## 6. dry-run 命令

```bash
.venv/bin/python run_evidence_constrained_path_tests_v3.py \
  --questions results_v3/final_min030_stage_result/aquaculture_questions_v3_sanity25_candidate.tsv \
  --sample-ids QV3_027,QV3_004,QV3_007,QV3_008,QV3_013,QV3_021,QV3_002,QV3_026 \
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
  --output results_v3/question_evidence_constrained_results_v3_1_QV3_027_topic_hints_targeted_dryrun.md
```

## 7. 样本范围检查

- 指定 targeted 样本数：8。
- 实际 dry-run 样本数：8。
- 实际输出样本：`QV3_002,QV3_004,QV3_007,QV3_008,QV3_013,QV3_021,QV3_026,QV3_027`。
- 未运行 sanity25 全量。
- 未运行 API。
- 未运行 hold 题：`QV3_017/QV3_018/QV3_020/QV3_028/QV3_029` 未出现。
- 未运行 30 题、full 或 state cases。

说明：runner 按 question TSV 顺序输出样本，因此显示顺序与命令中的 sample IDs 顺序不同，但样本集合完全一致。

## 8. QV3_027 修复效果检查

| item | expected | observed | pass_or_fail | note |
|---|---|---|---|---|
| topic_hints 不含低温 | 不包含 `低温与摄食下降` | `氨氮升高与残饵来源, 过滤维护与清污` | pass | 低温 hint 已移除 |
| 合理非低温 hints | 保留残饵/过滤/氨氮相关 hints | `氨氮升高与残饵来源, 过滤维护与清污` | pass | 保留合理 hints |
| `PV3_004` rerank reason | 不再 `topic_match:+0.15` | `topic_mismatch:-0.10` | pass | 低温路径不再被加分 |
| final top path | 转为 `PV3_008` 或 `PV3_002` | `PV3_008` | pass | 主路径转为残饵/过滤维护 |
| `PV3_004` 是否仍主导 | 不应主导 | rank 3 | pass | 仍保留为背景候选，但不再主导 |
| final paths 非空 | 非空 | `PV3_008, PV3_002, PV3_004` | pass | 结构完整 |
| allowed path IDs 非空 | 非空 | `PV3_002, PV3_004, PV3_008` | pass | 非空 |
| allowed triple IDs 非空 | 非空 | `TV3_009-TV3_018, TV3_026-TV3_034, TV3_058-TV3_064` | pass | 非空 |
| final_invalid_used_ids | `无` | `无` | pass | 无 ID 越界 |
| final_evidence_id_hallucination | `no` | `no` | pass | 无 evidence ID hallucination |

补充：`PV3_004` raw_score 仍最高（0.4457），说明语义重合仍存在；但由于低温 hint 被移除，rerank_score 降至 0.3457，final top path 成功转为 `PV3_008`。

## 9. QV3_004 回归检查

| item | expected | observed | pass_or_fail | note |
|---|---|---|---|---|
| topic_hints 包含低温 | 包含 `低温与摄食下降` | `低温与摄食下降, 氨氮升高与残饵来源, 过滤维护与清污` | pass | 真实低温题未被误伤 |
| final top path | `PV3_004` | `PV3_004` | pass | 低温主路径稳定 |
| `PV3_004` rerank reason | `topic_match:+0.15` | `topic_match:+0.15` | pass | 低温 hint 正常保留 |
| final paths 非空 | 非空 | `PV3_004, PV3_008, PV3_002` | pass | 结构完整 |
| allowed path IDs 非空 | 非空 | `PV3_002, PV3_004, PV3_008` | pass | 非空 |
| allowed triple IDs 非空 | 非空 | `TV3_009-TV3_018, TV3_026-TV3_034, TV3_058-TV3_064` | pass | 非空 |
| final_invalid_used_ids | `无` | `无` | pass | 无 ID 越界 |
| final_evidence_id_hallucination | `no` | `no` | pass | 无 evidence ID hallucination |

## 10. 其他副作用检查

| sample_id | topic_hints | final_top_path | allowed_ids_nonempty | final_invalid_used_ids | final_hallucination | issue |
|---|---|---|---|---|---|---|
| `QV3_007` | `低溶氧与保守投喂, 增氧后少量试投, 氨氮升高与残饵来源, 过滤维护与清污, pH-温度-氨氮交互` | `PV3_001` | yes | 无 | no | 未被低温 patch 误伤；残饵/水质路径仍非空 |
| `QV3_008` | `氨氮升高与残饵来源, 过滤维护与清污, 低溶氧与保守投喂, 增氧后少量试投` | `PV3_001` | yes | 无 | no | 未异常转向低温；`PV3_004` 为 topic_mismatch |
| `QV3_013` | `氨氮升高与残饵来源, 过滤维护与清污, pH-温度-氨氮交互, 多因素复合胁迫, 证据追溯` | `PV3_006` | yes | 无 | no | `PV3_009` 仍 rank 2；未被低温 patch 影响 |
| `QV3_021` | `无` | `PV3_005` | yes | 无 | no | topic_hints 为空观察项仍可接受，paths 非空 |
| `QV3_002` | `氨氮升高与残饵来源, 过滤维护与清污, pH-温度-氨氮交互` | `PV3_002` | yes | 无 | no | gate 不误触发，氨氮/残饵来源结构稳定 |
| `QV3_026` | `低溶氧与保守投喂, 增氧后少量试投` | `PV3_001` | yes | 无 | no | gate 不误触发，高温低溶氧 patch 效果保持 |

## 11. gate 回归检查

| sample_id | expected_gate | observed_gate | pass_or_fail | note |
|---|---|---|---|---|
| `QV3_027` | no | no | pass | 非 traceability 题 |
| `QV3_004` | no | no | pass | 真实低温题，不应触发 gate |
| `QV3_007` | no | no | pass | 残饵/传感器题 |
| `QV3_008` | no | no | pass | 多因素状态题 |
| `QV3_013` | no | no | pass | 多因素轻度异常题 |
| `QV3_021` | no | no | pass | 低氧/投喂负荷题 |
| `QV3_002` | no | no | pass | 氨氮/残饵来源题 |
| `QV3_026` | no | no | pass | 高温低溶氧题 |

## 12. 当前结论

明确判断：`可以进入 QV3_027 targeted API rerun`

理由：targeted dry-run 验证了低温 topic hints minimal patch 的核心预期。`QV3_027` 不再包含 `低温与摄食下降`，`PV3_004` 不再获得 topic_match，final top path 已从 `PV3_004` 转为 `PV3_008`；真实低温题 `QV3_004` 仍保留低温 hint 且 `PV3_004` 主导。8 个 targeted samples 的 final paths、allowed IDs、final invalid IDs 和 final evidence ID hallucination 均通过结构检查。

## 13. 当前不能做的事情

当前不能：

- 声称 `QV3_027` API 已修复；
- 声称 sanity25 已修复；
- 运行 sanity25 全量；
- 运行 30 题 sanity；
- 运行 full；
- 运行 state cases；
- 修改 runner、candidate TSV、正式题库、triples 或 reasoning paths；
- 写入论文最终结论。
