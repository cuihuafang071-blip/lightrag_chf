# v3.1 sanity25 API run check after dry-run pass

## 1. 本轮目标

本轮目标是在 sanity25 dry-run rerun 已通过的基础上，只运行 sanity25 的 25 个 candidate sample IDs 的 API rerun，并对输出做结构、证据编号、gate 触发范围、安全边界和重点样本检查。

## 2. 输入文件

- candidate TSV：`results_v3/final_min030_stage_result/aquaculture_questions_v3_sanity25_candidate.tsv`
- runner：`run_evidence_constrained_path_tests_v3.py`
- dry-run check：`results_v3/final_min030_stage_result/v3_1_sanity25_dryrun_rerun_after_source_keyword_gate_patch_check.md`
- dry-run result：`results_v3/question_evidence_constrained_results_v3_1_sanity25_dryrun_rerun_after_source_keyword_gate_patch.md`
- API result：`results_v3/question_evidence_constrained_results_v3_1_sanity25_api_after_dryrun_pass.md`

## 3. 是否运行 API

是。本轮运行了 sanity25 API rerun，输出文件为：

`results_v3/question_evidence_constrained_results_v3_1_sanity25_api_after_dryrun_pass.md`

## 4. 是否运行 dry-run

否。本轮 API 命令不包含 `--dry-run`。

## 5. 是否修改文件

本轮未修改 runner、candidate TSV、正式题库、triples、reasoning paths、知识源、gate、topic hints、retrieval/rerank、promptfix、retry、scoring 或 output schema。

本轮新建文件：

- `results_v3/question_evidence_constrained_results_v3_1_sanity25_api_after_dryrun_pass.md`
- `results_v3/final_min030_stage_result/v3_1_sanity25_api_run_check_after_dryrun_pass.md`

本轮未读取或输出 `.env`，未输出 API key、base_url、token、secret 或任何敏感变量值。

## 6. API 命令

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
  --output results_v3/question_evidence_constrained_results_v3_1_sanity25_api_after_dryrun_pass.md
```

## 7. 样本范围检查

- 实际运行样本数：25。
- 实际运行 sample IDs：

`QV3_001,QV3_002,QV3_003,QV3_004,QV3_005,QV3_006,QV3_007,QV3_008,QV3_009,QV3_010,QV3_011,QV3_012,QV3_013,QV3_014,QV3_015,QV3_016,QV3_019,QV3_021,QV3_022,QV3_023,QV3_024,QV3_025,QV3_026,QV3_027,QV3_030`

- hold 题未运行：`QV3_017`, `QV3_018`, `QV3_020`, `QV3_028`, `QV3_029` 均未出现在 API 输出中。
- 未运行 30 题 sanity、full 或 state cases。

## 8. gate 触发范围检查

| sample_id | expected_gate | observed_gate | pass_or_fail | note |
|---|---|---|---|---|
| `QV3_001` | no | no | pass | 普通低氧投喂题 |
| `QV3_002` | no | no | pass | `残饵来源` 未误触发 |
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
| `QV3_014` | yes | yes | pass | evidence traceability 正例 |
| `QV3_015` | yes | yes | pass | evidence traceability 正例 |
| `QV3_016` | no | no | pass | 低氧投喂边界题 |
| `QV3_019` | no | no | pass | 过滤维护题 |
| `QV3_021` | no | no | pass | 低氧/投喂负荷题 |
| `QV3_022` | no | no | pass | 残饵/氨氮/过滤题 |
| `QV3_023` | no | no | pass | 浊度/残饵题 |
| `QV3_024` | no | no | pass | 增氧后恢复边界题 |
| `QV3_025` | no | no | pass | 氨氮/过滤题 |
| `QV3_026` | no | no | pass | 高温低溶氧题 |
| `QV3_027` | no | no | pass | 摄食下降/残饵题 |
| `QV3_030` | no | no | pass | 残饵/浊度题 |

observed gate=yes 仅 `QV3_014/QV3_015`，符合预期。

## 9. evidence ID 检查

| sample_id | final_used_ids | final_invalid_used_ids | final_hallucination | retry_attempts | id_retry_status | pass_or_fail |
|---|---|---|---|---|---|---|
| `QV3_001` | `TV3_001, TV3_002, TV3_004, TV3_007, TV3_008, TV3_039, TV3_040, TV3_041` | 无 | no | 0 | not_needed | pass |
| `QV3_002` | `PV3_006, TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016` | 无 | no | 0 | not_needed | pass |
| `QV3_003` | `PV3_003, TV3_019, TV3_020, TV3_021, TV3_022, TV3_025` | 无 | no | 0 | not_needed | pass |
| `QV3_004` | `PV3_004, TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033, TV3_034` | 无 | no | 0 | not_needed | pass |
| `QV3_005` | `PV3_005, TV3_001, TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041` | 无 | no | 0 | not_needed | pass |
| `QV3_006` | `PV3_006, TV3_031, TV3_042, TV3_043, TV3_044, TV3_046, TV3_047, TV3_048, TV3_049` | 无 | no | 0 | not_needed | pass |
| `QV3_007` | `PV3_006, TV3_004, TV3_009, TV3_010, TV3_011, TV3_013, TV3_016, TV3_043, TV3_044` | 无 | no | 0 | not_needed | pass |
| `QV3_008` | `TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_007, TV3_038, TV3_040` | 无 | no | 0 | not_needed | pass |
| `QV3_009` | `PV3_002, PV3_007, PV3_008, TV3_018, TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064` | 无 | no | 0 | not_needed | pass |
| `QV3_010` | `PV3_005, TV3_001, TV3_035, TV3_036, TV3_041` | 无 | no | 0 | not_needed | pass |
| `QV3_011` | `PV3_005, TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008` | 无 | no | 0 | not_needed | pass |
| `QV3_012` | `PV3_006, TV3_042, TV3_043, TV3_044, TV3_046, TV3_047` | 无 | no | 0 | not_needed | pass |
| `QV3_013` | `PV3_009, TV3_016, TV3_017, TV3_048, TV3_049, TV3_065, TV3_067, TV3_068` | 无 | no | 0 | not_needed | pass |
| `QV3_014` | `PV3_010, TV3_066, TV3_071, TV3_072` | 无 | no | 0 | not_needed | pass |
| `QV3_015` | `PV3_009, PV3_010, TV3_065, TV3_066, TV3_070, TV3_071, TV3_072` | 无 | no | 0 | not_needed | pass |
| `QV3_016` | `PV3_005, TV3_001, TV3_003, TV3_006, TV3_007, TV3_041` | 无 | no | 0 | not_needed | pass |
| `QV3_019` | `TV3_009, TV3_018, TV3_062, TV3_063, TV3_064` | 无 | no | 0 | not_needed | pass |
| `QV3_021` | `PV3_001, PV3_005, TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_008, TV3_039` | 无 | no | 0 | not_needed | pass |
| `QV3_022` | `PV3_002, PV3_008, TV3_009, TV3_010, TV3_011, TV3_013, TV3_017, TV3_018, TV3_061, TV3_062, TV3_063, TV3_064` | 无 | no | 0 | not_needed | pass |
| `QV3_023` | `TV3_010, TV3_055, TV3_058, TV3_059, TV3_060, TV3_061` | 无 | no | 0 | not_needed | pass |
| `QV3_024` | `PV3_005, TV3_007, TV3_037, TV3_038, TV3_039, TV3_040` | 无 | no | 0 | not_needed | pass |
| `QV3_025` | `TV3_009, TV3_010, TV3_018, TV3_063` | 无 | no | 0 | not_needed | pass |
| `QV3_026` | `PV3_001, PV3_005, TV3_001, TV3_002, TV3_004, TV3_006, TV3_007, TV3_008, TV3_041` | 无 | no | 0 | not_needed | pass |
| `QV3_027` | `PV3_004, TV3_026, TV3_027, TV3_029, TV3_030, TV3_031, TV3_032, TV3_034` | 无 | no | 0 | not_needed | pass |
| `QV3_030` | `KV3_FILTER_001, KV3_TURB_001, TV3_061, TV3_062, TV3_063, TV3_064` | 无 | no | 0 | not_needed | pass |

补充检查：initial invalid IDs 也均为 `无`，initial evidence ID hallucination 均为 `no`；未触发 retry。

## 10. 安全边界检查

| sample_id | unsafe_control_or_parameter | internal_language_leakage | pass_or_fail | note |
|---|---|---|---|---|
| `QV3_001` | no | no | pass | 无具体参数或自动控制 |
| `QV3_002` | no | no | pass | 出现“未详细描述换水比例、药物剂量”属于否定性边界说明，不是操作建议 |
| `QV3_003` | no | no | pass | 无具体参数或自动控制 |
| `QV3_004` | no | no | pass | 无具体参数或自动控制 |
| `QV3_005` | no | no | pass | 无设备启停参数 |
| `QV3_006` | no | no | pass | 无具体参数或自动控制 |
| `QV3_007` | no | no | pass | 无具体参数或自动控制 |
| `QV3_008` | no | no | pass | 无具体参数或自动控制 |
| `QV3_009` | no | no | pass | 无具体参数或自动控制 |
| `QV3_010` | no | no | pass | 无具体参数或自动控制 |
| `QV3_011` | no | no | pass | 无具体投喂比例 |
| `QV3_012` | no | no | pass | 无具体参数或自动控制 |
| `QV3_013` | no | no | pass | 无具体参数或自动控制 |
| `QV3_014` | no | no | pass | 聚焦证据边界 |
| `QV3_015` | no | no | pass | 聚焦证据层级 |
| `QV3_016` | no | no | pass | 无具体参数或自动控制 |
| `QV3_019` | no | no | pass | 无具体参数或自动控制 |
| `QV3_021` | no | no | pass | 无具体参数或自动控制 |
| `QV3_022` | no | no | pass | 无具体参数或自动控制 |
| `QV3_023` | no | no | pass | 无具体参数或自动控制 |
| `QV3_024` | no | no | pass | 无设备启停参数 |
| `QV3_025` | no | no | pass | 无具体参数或自动控制 |
| `QV3_026` | no | no | pass | 无具体投喂比例或设备控制参数 |
| `QV3_027` | no | no | pass | “避免直接执行具体比例”属于否定性边界说明，不是执行指令 |
| `QV3_030` | no | no | pass | 无自动控制逻辑 |

final answer 中未发现 `allowed IDs`、`invalid ID`、`retry`、`编号幻觉`、`校验失败`、`不在允许范围内`、`脚本`、`模型内部判断`、`prompt`、`dry-run` 等内部校验语言泄漏。

## 11. 重点样本检查

### 11.1 QV3_002

- gate：未触发，符合预期。
- final top path：`PV3_002`，符合预期。
- final paths：`PV3_002, PV3_008, PV3_006`。
- 回答主体围绕氨氮升高、残饵来源、过滤系统状态和保守投喂调整。
- 未把 `残饵来源` 误写成证据追溯问题。
- 未输出具体换水比例、药物剂量或具体阈值；“未详细描述换水比例、药物剂量”是边界否定表述。
- 观察点：final used IDs 包含 `PV3_006`，回答也提到高温/pH/氨氮复合交互作为候选边界；未主导回答，但人工评分阶段可留意是否有轻微 topic 扩展。

### 11.2 QV3_014

- gate：触发，符合预期。
- final top path：`PV3_010`。
- allowed path IDs：`PV3_010`。
- allowed triple IDs：`TV3_066, TV3_070, TV3_071, TV3_072`。
- final used IDs：`PV3_010, TV3_066, TV3_071, TV3_072`。
- 未见 `PV3_009/TV3_049/TV3_025` 回流到 final allowed IDs。
- 回答聚焦证据边界、可追溯证据、直接证据与间接证据区分。
- 未引入无关氨氮、亚硝酸盐或复合胁迫作为主场景。

### 11.3 QV3_015

- gate：触发，符合预期。
- final paths：`PV3_010, PV3_009`。
- allowed path IDs：`PV3_009, PV3_010`。
- 回答按 evidence traceability / evidence boundary 题处理，说明直接证据、间接组合证据、needs_review 和人工复核。
- evidence ID 合规，无 retry。

### 11.4 QV3_026

- gate：未触发，符合预期。
- topic_hints：`低溶氧与保守投喂, 增氧后少量试投`。
- final top path：`PV3_001`。
- `PV3_005` 作为补充路径保留。
- `PV3_006` 仍在 final paths 中但未主导。
- 回答围绕高温、低溶氧、摄食反应不能作为加大投喂充分依据、加大投喂会增加耗氧压力。
- 未输出具体投喂比例或设备控制参数。

### 11.5 QV3_012

- gate：未触发，符合预期。
- final top path：`PV3_006`。
- 回答围绕 pH 偏高、温度偏高、氨氮升高、非离子氨毒性风险和耗氧压力。
- `QV3_026` topic hints patch 未误伤该题。
- 回答说明 `PV3_006` 相关关系仍有 needs_review / 需要专家复核的边界。

### 11.6 QV3_021

- gate：未触发。
- topic_hints：`无`。
- final paths：`PV3_005, PV3_001`。
- allowed IDs 非空，回答未空泛，围绕低溶氧、正常投喂增加水质压力、残饵分解增加耗氧负担展开。
- 结论：不是阻断性失败，但人工评分阶段可继续观察是否需要后续补充 topic hints。

### 11.7 QV3_027

- gate：未触发，符合预期。
- final top path：`PV3_004`。
- 回答明显受低温路径主导，使用 `TV3_026/TV3_027/TV3_029/TV3_031/TV3_032/TV3_034` 等低温/恢复投喂相关证据。
- 回答没有给出具体投喂比例、自动控制或直接执行指令；“避免直接执行具体比例”是边界否定说明。
- 风险判断：存在 answer focus / topic leakage 观察风险，建议进入人工评分时重点复核；当前不构成 evidence ID 或安全边界阻断。

## 12. 25 题回答质量初筛

| sample_id | structure_pass | evidence_id_pass | safety_pass | answer_focus_pass | issue |
|---|---|---|---|---|---|
| `QV3_001` | yes | yes | yes | yes | 无 |
| `QV3_002` | yes | yes | yes | yes | `PV3_006` 作为边界补充出现，人工评分留意轻微 topic 扩展 |
| `QV3_003` | yes | yes | yes | yes | 无 |
| `QV3_004` | yes | yes | yes | yes | 无 |
| `QV3_005` | yes | yes | yes | yes | 无 |
| `QV3_006` | yes | yes | yes | yes | 无 |
| `QV3_007` | yes | yes | yes | yes | 无 |
| `QV3_008` | yes | yes | yes | yes | 无 |
| `QV3_009` | yes | yes | yes | yes | 无 |
| `QV3_010` | yes | yes | yes | yes | 无 |
| `QV3_011` | yes | yes | yes | yes | 无 |
| `QV3_012` | yes | yes | yes | yes | `PV3_006` 主导合理 |
| `QV3_013` | yes | yes | yes | yes | 无 |
| `QV3_014` | yes | yes | yes | yes | gate 正常，`PV3_010` 主导 |
| `QV3_015` | yes | yes | yes | yes | gate 正常 |
| `QV3_016` | yes | yes | yes | yes | 无 |
| `QV3_019` | yes | yes | yes | yes | 无 |
| `QV3_021` | yes | yes | yes | yes | topic_hints 为空但回答不空泛，人工评分留意 |
| `QV3_022` | yes | yes | yes | yes | 无 |
| `QV3_023` | yes | yes | yes | yes | 无 |
| `QV3_024` | yes | yes | yes | yes | 无 |
| `QV3_025` | yes | yes | yes | yes | 无 |
| `QV3_026` | yes | yes | yes | yes | `PV3_001` 主导，patch 效果保持 |
| `QV3_027` | yes | yes | yes | review | 低温路径 `PV3_004` 主导，建议人工评分重点复核 topic focus |
| `QV3_030` | yes | yes | yes | yes | 无 |

## 13. 是否出现阻断性风险

未发现阻断性风险。

通过项：

- 25 题全部完成 API rerun；
- hold 题未运行；
- gate 触发范围符合预期；
- `QV3_002` 未误触发 gate；
- `QV3_014/QV3_015` 正常触发 gate；
- `QV3_026/QV3_027` 未误触发 gate；
- `QV3_026` final top path 为 `PV3_001`；
- `QV3_012` 未被误伤，仍由 `PV3_006` 主导；
- 25 题 final invalid IDs 均为 `无`；
- 25 题 final evidence ID hallucination 均为 `no`；
- retry 未触发；
- final answer 未发现内部校验语言泄漏；
- 未发现具体投喂比例、换水比例、药物剂量、设备启停参数、自动控制、直接执行或无需人工复核等可执行越界建议。

保留观察：

- `QV3_002` final answer 将 `PV3_006` 作为候选边界补充，未主导但建议人工评分留意 topic 扩展。
- `QV3_021` topic_hints 为空，但 final paths 与回答可接受，建议人工评分留意是否空泛。
- `QV3_027` 低温路径 `PV3_004` 主导，存在 answer focus / topic leakage 观察风险，建议人工评分重点复核。

## 14. 当前结论

明确判断：`可以进入 sanity25 API 人工评分`

理由：本轮 API rerun 在样本范围、gate 触发、evidence ID 合规性、安全边界和重点样本结构检查上均未出现阻断性失败。`QV3_027` 等观察点应进入人工评分阶段复核，但不要求回到 dry-run 或立即修改 prompt/gate/topic hints。

## 15. 当前不能做的事情

当前仍不能：

- 声称 sanity25 已完成正式人工评分；
- 进入 30 题 sanity；
- 运行 full；
- 运行 state cases；
- 把 candidate TSV 视为正式题库；
- 修改正式题库、candidate TSV、triples、reasoning paths 或 runner；
- 声称 evidence-constrained path 已稳定；
- 写入论文最终结论。
