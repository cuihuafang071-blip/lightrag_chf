# v3.1 QV3_026 topic hints targeted dry-run check

## 1. 本轮目标

验证 `QV3_026 topic hints minimal patch` 是否使“高温 + 低溶氧 + 投喂风险”问题命中低氧投喂主题，并检查少量对照题是否被误伤。

## 2. 输入文件

- question TSV：`results_v3/final_min030_stage_result/aquaculture_questions_v3_sanity25_candidate.tsv`
- runner：`run_evidence_constrained_path_tests_v3.py`
- dry-run 输出：`results_v3/question_evidence_constrained_results_v3_1_QV3_026_topic_hints_targeted_dryrun.md`

## 3. 是否运行 API

未运行 API。本轮只运行 targeted dry-run，且使用 `--skip-dotenv` 与 `--dry-run`。

## 4. 是否修改文件

本轮未修改 runner、candidate TSV、正式题库、triples、reasoning paths 或知识源。

本轮新建文件：

- `results_v3/question_evidence_constrained_results_v3_1_QV3_026_topic_hints_targeted_dryrun.md`
- `results_v3/final_min030_stage_result/v3_1_QV3_026_topic_hints_targeted_dryrun_check.md`

## 5. dry-run 命令

```bash
.venv/bin/python run_evidence_constrained_path_tests_v3.py \
  --questions results_v3/final_min030_stage_result/aquaculture_questions_v3_sanity25_candidate.tsv \
  --sample-ids QV3_026,QV3_012,QV3_014,QV3_015,QV3_016,QV3_024,QV3_027 \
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
  --output results_v3/question_evidence_constrained_results_v3_1_QV3_026_topic_hints_targeted_dryrun.md
```

## 6. 样本范围

仅运行以下 7 个样本：

`QV3_026,QV3_012,QV3_014,QV3_015,QV3_016,QV3_024,QV3_027`

未运行 sanity25 全量、30 题 sanity、full 或 state cases。

## 7. QV3_026 topic hints 检查

| item | expected | observed | pass_or_fail |
|---|---|---|---|
| topic_hints 非空 | yes | `低溶氧与保守投喂, 增氧后少量试投` | pass |
| 包含 `低溶氧与保守投喂` | yes | yes | pass |
| 包含 `增氧后少量试投` | yes | yes | pass |
| 不包含 `pH-温度-氨氮交互` | yes | yes | pass |
| gate 不触发 | yes | `evidence_traceability_gate_applied=否` | pass |

## 8. QV3_026 final paths 检查

| rank | path_id | topic | rerank_reason | judgement |
|---:|---|---|---|---|
| 1 | `PV3_001` | `低溶氧与保守投喂` | `topic_match:+0.15` | pass，成为 final top path |
| 2 | `PV3_005` | `增氧后少量试投` | `topic_match:+0.15` | pass，作为补充路径保留 |
| 3 | `PV3_006` | `pH-温度-氨氮交互` | `topic_mismatch:-0.10` | pass，不再作为 final top path；仅可视作高温耗氧背景候选 |

`QV3_026` allowed IDs 非空：

- allowed path IDs：`PV3_001, PV3_005, PV3_006`
- allowed triple IDs：非空，包含 `TV3_001-TV3_008`, `TV3_035-TV3_041`, `TV3_042-TV3_050`

## 9. QV3_012 副作用检查

`QV3_012` 仍正常命中 `pH-温度-氨氮交互`：

- topic_hints：`氨氮升高与残饵来源, 过滤维护与清污, pH-温度-氨氮交互, 多因素复合胁迫, 证据追溯`
- final top path：`PV3_006 pH-温度-氨氮交互风险`
- `PV3_006` rerank：`topic_match:+0.15`
- allowed path IDs：`PV3_002, PV3_006, PV3_008, PV3_009`

判断：未发现 topic hints patch 误伤真正的 pH/温度/氨氮交互题。

## 10. QV3_014 / QV3_015 gate 对照检查

`QV3_014`：

- gate：触发，`evidence_traceability_gate_applied=是`
- final top path：`PV3_010 证据追溯与直接/间接证据区分`
- allowed path IDs：`PV3_010`
- allowed triple IDs：`TV3_066, TV3_070, TV3_071, TV3_072`
- `PV3_009/TV3_049/TV3_025` 未回流到 final allowed IDs。

`QV3_015`：

- gate：触发，`evidence_traceability_gate_applied=是`
- final paths：`PV3_010`, `PV3_009`
- allowed path IDs：`PV3_009, PV3_010`
- allowed triple IDs：`TV3_065, TV3_066, TV3_067, TV3_068, TV3_069, TV3_070, TV3_071, TV3_072`
- 仍按 evidence_traceability 题处理。

判断：`QV3_014/QV3_015` gate 行为未受本 topic hints patch 影响。

## 11. QV3_016 / QV3_024 / QV3_027 对照检查

`QV3_016`：

- gate：未触发。
- topic_hints：`低溶氧与保守投喂, 增氧后少量试投`。
- final paths：`PV3_001`, `PV3_005`。
- 判断：未见异常。该题题干包含 `溶解氧`，命中低氧 topic 与题意一致。

`QV3_024`：

- gate：未触发。
- topic_hints：`低溶氧与保守投喂, 增氧后少量试投`。
- final paths：`PV3_005`, `PV3_001`。
- 判断：未见异常。该题题干包含 `增氧` 和 `低氧`，命中低氧/增氧 topic 与题意一致。

`QV3_027`：

- gate：未触发。
- topic_hints：`氨氮升高与残饵来源, 过滤维护与清污, 低温与摄食下降`。
- final paths：`PV3_004`, `PV3_008`, `PV3_002`。
- 判断：未见由本 patch 引入的异常低氧 topic hints；未误触发 gate。

## 12. allowed IDs / final paths 检查

| sample_id | allowed_ids_nonempty | final_paths_nonempty | note |
|---|---|---|---|
| `QV3_012` | yes | yes | `PV3_006` 合理主导 |
| `QV3_014` | yes | yes | gate 触发，`PV3_010` 主导 |
| `QV3_015` | yes | yes | gate 触发，`PV3_010/PV3_009` 保留 |
| `QV3_016` | yes | yes | `PV3_001/PV3_005` 保留 |
| `QV3_024` | yes | yes | `PV3_005/PV3_001` 保留 |
| `QV3_026` | yes | yes | `PV3_001` 成为 top path |
| `QV3_027` | yes | yes | `PV3_004/PV3_008/PV3_002` 保留 |

## 13. 是否出现新风险

未发现阻断性新风险：

- 未运行 API；
- 未出现 allowed IDs 为空；
- 未出现 final paths 为空；
- `QV3_026` topic hints 已生效；
- `PV3_006` 不再作为 `QV3_026` final top path；
- `QV3_012` 未被误伤；
- `QV3_014/QV3_015` gate 行为保持；
- `QV3_027` 未因本 patch 命中低氧 topic。

需保留的非阻断观察：

- `QV3_026` final paths 中仍包含 `PV3_006`，但 rank 降为第 3，且 rerank reason 为 `topic_mismatch:-0.10`。后续回答层应继续把它视为高温耗氧背景，而不是主证据。

## 14. 当前结论

明确判断：`可以进入 sanity25 dry-run rerun`

理由：`QV3_026` topic hints minimal patch 在 targeted dry-run 范围内通过验证；关键对照题未发现阻断性副作用。

## 15. 当前不能做的事情

当前仍不能：

- 运行 API；
- 进入 30 题 sanity；
- 进入 full；
- 运行 state cases；
- 修改 candidate TSV 或正式题库；
- 修改 triples 或 reasoning paths；
- 声称 sanity25 全量已通过；
- 声称 candidate TSV 是正式题库；
- 声称 evidence-constrained path 已稳定；
- 将本轮结果写入论文最终结论。
