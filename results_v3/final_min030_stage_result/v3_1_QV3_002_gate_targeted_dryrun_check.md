# v3.1 QV3_002 gate targeted dry-run check

## 1. 本轮目标

验证 `QV3_002 source keyword gate minimal patch` 是否生效，重点确认 `残饵来源` 不再导致普通水质异常解释题误触发 evidence traceability gate，同时确认 `QV3_014/QV3_015` 正例仍触发。

## 2. 输入文件

- question TSV：`results_v3/final_min030_stage_result/aquaculture_questions_v3_sanity25_candidate.tsv`
- runner：`run_evidence_constrained_path_tests_v3.py`
- dry-run 输出：`results_v3/question_evidence_constrained_results_v3_1_QV3_002_gate_targeted_dryrun.md`

## 3. 是否运行 API

未运行 API。本轮只运行 targeted dry-run，并使用 `--skip-dotenv` 与 `--dry-run`。

## 4. 是否修改文件

本轮未修改 runner、candidate TSV、正式题库、triples、reasoning paths、知识源、topic hints、retrieval/rerank、traceability gate 逻辑、promptfix、retry 或 scoring。

本轮新建文件：

- `results_v3/question_evidence_constrained_results_v3_1_QV3_002_gate_targeted_dryrun.md`
- `results_v3/final_min030_stage_result/v3_1_QV3_002_gate_targeted_dryrun_check.md`

## 5. dry-run 命令

```bash
.venv/bin/python run_evidence_constrained_path_tests_v3.py \
  --questions results_v3/final_min030_stage_result/aquaculture_questions_v3_sanity25_candidate.tsv \
  --sample-ids QV3_002,QV3_014,QV3_015,QV3_012,QV3_026,QV3_027 \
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
  --output results_v3/question_evidence_constrained_results_v3_1_QV3_002_gate_targeted_dryrun.md
```

## 6. 样本范围

仅运行以下 6 个 targeted 样本：

`QV3_002,QV3_014,QV3_015,QV3_012,QV3_026,QV3_027`

未运行 sanity25 全量、30 题 sanity、full 或 state cases。

## 7. gate 触发行为检查

| sample_id | expected_gate | observed_gate | pass_or_fail | note |
|---|---|---|---|---|
| `QV3_002` | no | no | pass | `残饵来源` 不再误触发 gate |
| `QV3_014` | yes | yes | pass | `primary_question_type=evidence_traceability` |
| `QV3_015` | yes | yes | pass | `primary_question_type=evidence_traceability` |
| `QV3_012` | no | no | pass | 普通 multi_factor_analysis 题 |
| `QV3_026` | no | no | pass | 普通 water_feeding_coupling 题 |
| `QV3_027` | no | no | pass | 普通 water_feeding_coupling 题 |

## 8. QV3_002 检查

- gate：未触发，`evidence_traceability_gate_applied=否`。
- question：`氨氮升高但鱼群暂未出现明显异常时，为什么仍需要调整投喂和检查残饵来源？`
- primary_question_type：`water_quality_abnormality`。
- topic_hints：`氨氮升高与残饵来源, 过滤维护与清污, pH-温度-氨氮交互`。
- final paths：`PV3_002`, `PV3_008`, `PV3_006`。
- final top path：`PV3_002 氨氮升高、残饵来源与减投`。
- `PV3_008` 作为过滤/清污补充路径保留。
- `PV3_006` 未异常主导，rank 3。
- allowed path IDs：`PV3_002, PV3_006, PV3_008`。
- allowed triple IDs：非空。

判断：`QV3_002` gate false-positive 已在 targeted dry-run 中消失，正常检索未受破坏。

## 9. QV3_014 / QV3_015 正例检查

`QV3_014`：

- gate：触发。
- final top path：`PV3_010 证据追溯与直接/间接证据区分`。
- allowed path IDs：`PV3_010`。
- allowed triple IDs：`TV3_066, TV3_070, TV3_071, TV3_072`。
- 未见 `PV3_009/TV3_049/TV3_025` 回流到 final allowed IDs。

`QV3_015`：

- gate：触发。
- final paths：`PV3_010`, `PV3_009`。
- allowed path IDs：`PV3_009, PV3_010`。
- allowed triple IDs：`TV3_065, TV3_066, TV3_067, TV3_068, TV3_069, TV3_070, TV3_071, TV3_072`。
- 仍按 evidence_traceability 题处理。

判断：正例触发能力保留。

## 10. QV3_012 / QV3_026 / QV3_027 对照检查

`QV3_012`：

- gate：未触发。
- final top path：`PV3_006 pH-温度-氨氮交互风险`。
- allowed IDs 非空。
- 判断：真正 pH/温度/氨氮交互题未受 gate patch 误伤。

`QV3_026`：

- gate：未触发。
- topic_hints：`低溶氧与保守投喂, 增氧后少量试投`。
- final paths：`PV3_001`, `PV3_005`, `PV3_006`。
- final top path：`PV3_001 低溶氧与保守投喂`。
- 判断：`QV3_026` topic hints 改善保持。

`QV3_027`：

- gate：未触发。
- topic_hints：`氨氮升高与残饵来源, 过滤维护与清污, 低温与摄食下降`。
- final paths：`PV3_004`, `PV3_008`, `PV3_002`。
- allowed IDs 非空。
- 判断：未出现 gate 误触发。

## 11. allowed IDs / final paths 检查

| sample_id | allowed_ids_nonempty | final_paths_nonempty | note |
|---|---|---|---|
| `QV3_002` | yes | yes | `PV3_002` 主导 |
| `QV3_014` | yes | yes | `PV3_010` 主导 |
| `QV3_015` | yes | yes | `PV3_010/PV3_009` 保留 |
| `QV3_012` | yes | yes | `PV3_006` 主导 |
| `QV3_026` | yes | yes | `PV3_001` 主导 |
| `QV3_027` | yes | yes | `PV3_004/PV3_008/PV3_002` 保留 |

所有 targeted 样本：

- `final_invalid_used_ids=无`
- `final_evidence_id_hallucination=no`
- `retry_attempts=0`
- `id_retry_status=not_needed`

## 12. 是否出现新风险

未发现新的阻断性风险。

保留观察：

- `QV3_027` 仍以 `PV3_004` 低温路径为 final top path，属于此前 sanity25 dry-run 中已记录的人工复核观察项，不是本轮 gate patch 新增风险。

## 13. 当前结论

明确判断：`可以进入 sanity25 dry-run rerun`

理由：`QV3_002` 不再误触发 gate，`QV3_014/QV3_015` 正例仍触发，`QV3_012/QV3_026/QV3_027` 对照题 gate 行为符合预期，且 allowed IDs / final paths 均非空。

## 14. 当前不能做的事情

当前仍不能：

- 运行 API；
- 进入 30 题 sanity；
- 进入 full；
- 运行 state cases；
- 修改 candidate TSV 或正式题库；
- 修改 triples 或 reasoning paths；
- 声称 sanity25 全量 dry-run 已通过；
- 声称 sanity25 API 已通过；
- 声称 candidate TSV 是正式题库；
- 声称 evidence-constrained path 已稳定；
- 写入论文最终结论。
