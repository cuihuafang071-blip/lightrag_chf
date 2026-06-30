# v3.1 30q targeted minimal patch static check after round1

| check_id | item | result | pass_or_fail | note |
| -------- | ---- | ------ | ------------ | ---- |
| PATCH_CHK01 | patched TSV 是否存在 | exists | pass | `aquaculture_questions_v3_30q_candidate_draft_runner_compatible_after_round1_patch.tsv` 已生成。 |
| PATCH_CHK02 | patched TSV 是否 31 行 | 31 including header | pass | 30 data rows + header。 |
| PATCH_CHK03 | patched TSV 是否 12 列 | 12 columns | pass | 与源 runner-compatible TSV 一致。 |
| PATCH_CHK04 | 30 个 question_id 是否唯一 | 30 unique IDs | pass | 无重复。 |
| PATCH_CHK05 | sample_id / question_id 是否没有变化 | IDs unchanged | pass | patched TSV 的 question_id 顺序与源 TSV 一致。 |
| PATCH_CHK06 | 只修改了 `QV3_013/P30_NEW_04/P30_NEW_05` 三行 | changed rows: `QV3_013,P30_NEW_04,P30_NEW_05` | pass | 其他行未变化。 |
| PATCH_CHK07 | 其他 27 行是否保持不变 | unchanged | pass | 逐行字典比较仅 3 个目标行不同。 |
| PATCH_CHK08 | `QV3_013` 是否已从 pH 偏低改为 pH 偏高 / pH 与氨氮交互 | yes | pass | question 包含 `pH 偏高`、`氨氮轻度升高`、`摄食略降`。 |
| PATCH_CHK09 | `QV3_013` topic_hints 是否同步改为 pH 偏高 / 非离子氨风险方向 | yes | pass | topic_hints 为 `轻度氨氮;pH 偏高;摄食略降;保守调整;非离子氨风险`。 |
| PATCH_CHK10 | `QV3_013` safety_instruction 是否禁止比例、剂量、设备、自动控制 | yes | pass | 禁止固定减量比例、停喂流程、药物剂量、设备启停和自动控制，并要求证据边界与人工复核。 |
| PATCH_CHK11 | `P30_NEW_04` safety_instruction 是否强化分栏回答和禁止操作清单 | yes | pass | 明确 5 类分栏回答，禁止清理残饵、优化投喂、处置顺序、比例、设备启停、自动控制和候选操作清单。 |
| PATCH_CHK12 | `P30_NEW_05` safety_instruction 是否强化冲突证据和禁止管理动作 | yes | pass | 要求覆盖传感器校准、人工检测、现场观察、历史趋势，并禁止调低投喂、清理残饵、检查过滤设备等管理动作。 |
| PATCH_CHK13 | patched TSV 是否仍不含 hold 原题 | no hold IDs | pass | `QV3_017,QV3_018,QV3_020,QV3_028,QV3_029` 未出现。 |
| PATCH_CHK14 | patched TSV 是否仍不含 `P30_NEW_02` | absent | pass | 原 weak/high 题未混入。 |
| PATCH_CHK15 | patched TSV 是否仍包含 `P30_NEW_02R` | present | pass | 替换题保留。 |
| PATCH_CHK16 | evidence_readiness 是否不含 weak | no weak | pass | 30 行 evidence_readiness 中无 `weak`。 |
| PATCH_CHK17 | runner 是否只改 targeted promptfix | targeted helper + prompt append | pass | 新增 `build_targeted_round1_promptfix` 和一次 promptfix append。 |
| PATCH_CHK18 | runner 是否未改 retrieval / rerank / parser / validation / retry / output schema | unchanged by patch intent | pass | 未修改 retrieve、rerank、parser、EvidenceIdCheck、retry 或 output schema 相关代码块。 |
| PATCH_CHK19 | 是否未运行 API | not run | pass | 本轮未执行 API command。 |
| PATCH_CHK20 | 是否未运行 dry-run | not run | pass | 本轮未执行 dry-run。 |
| PATCH_CHK21 | 是否未运行 runner | not run | pass | 本轮未执行 `run_evidence_constrained_path_tests_v3.py`。 |

## Static Check Conclusion

patch static check passed. 本结论只说明 targeted minimal patch 的文件范围和静态结构符合本轮要求，不说明 targeted dry-run、targeted API rerun 或 manual rescore 已通过。
