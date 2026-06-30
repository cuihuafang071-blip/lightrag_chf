# v3.1 draft dry-run 检查摘要

## 1. 本轮检查目的

本轮检查目的为验证 v3.1 draft 知识源在 `limit=5`、`min_rerank_score=0.30` 配置下能否被 structured path 与 evidence-constrained path 脚本正常读取，并检查重点样本的检索路径、partial / missing_edges 边界、allowed IDs 和 dry-run 输出结构。

本轮仅执行 dry-run，不调用真实 API，不进行模型效果评价，不运行 full 实验。

## 2. 运行命令

语法检查：

```bash
python3 -m py_compile run_structured_path_tests_v3.py
python3 -m py_compile run_evidence_constrained_path_tests_v3.py
.venv/bin/python -m py_compile run_structured_path_tests_v3.py
.venv/bin/python -m py_compile run_evidence_constrained_path_tests_v3.py
```

structured path dry-run：

```bash
.venv/bin/python run_structured_path_tests_v3.py \
  --questions aquaculture_questions_v3.tsv \
  --triples aquaculture_triples_v3_1_draft.tsv \
  --paths aquaculture_reasoning_paths_v3_1_draft.md \
  --output results_v3/question_structured_path_results_v3_1_dryrun_limit5_min030.md \
  --limit 5 \
  --min-rerank-score 0.30 \
  --dry-run
```

evidence-constrained path dry-run：

```bash
.venv/bin/python run_evidence_constrained_path_tests_v3.py \
  --questions aquaculture_questions_v3.tsv \
  --triples aquaculture_triples_v3_1_draft.tsv \
  --paths aquaculture_reasoning_paths_v3_1_draft.md \
  --output results_v3/question_evidence_constrained_results_v3_1_dryrun_limit5_min030_retry_ids.md \
  --limit 5 \
  --min-rerank-score 0.30 \
  --retry-on-invalid-ids \
  --max-id-retry 1 \
  --dry-run
```

## 3. dry-run 文件生成情况

已生成：

- `results_v3/question_structured_path_results_v3_1_dryrun_limit5_min030.md`
- `results_v3/question_evidence_constrained_results_v3_1_dryrun_limit5_min030_retry_ids.md`

两个 dry-run 均完成 `QV3_001` 至 `QV3_005` 的检索、prompt 构造和输出结构检查。由于使用 `--dry-run`，回答内容为 dry-run 占位文本，不代表模型真实回答质量。

## 4. QV3_003 检索与边界检查

`QV3_003` 的主路径仍为：

- `PV3_003 亚硝酸盐风险与短期摄食正常的边界`

该路径在 structured 与 evidence-constrained dry-run 中均以最高 rerank score 进入最终 reasoning paths，且保持：

- `fully_supported: partial`
- `missing_edges` 中说明 `TV3_019` 具备候选升级依据，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍包含 `needs_review`、`expert_candidate` 或 `method boundary`
- `verification_note` 中说明 `PV3_003` 继续保持 partial，不能表述为完整 verified 知识

需要注意的是，`PV3_006 pH-温度-氨氮交互风险` 也因 rerank score 高于 0.30 进入最终 paths。它不是低氧或残饵路径，但包含氨氮与复合风险信息。真实复测时应重点观察模型是否仍以 `PV3_003` 为主，而不是用氨氮或复合交互证据替代亚硝酸盐直接证据。

## 5. QV3_004 检索与边界检查

`QV3_004` 的主路径仍为：

- `PV3_004 低温摄食下降与恢复投喂边界`

该路径在 structured 与 evidence-constrained dry-run 中均以最高 rerank score 进入最终 reasoning paths，且保持：

- `fully_supported: partial`
- `missing_edges` 中说明低温基础机制来自 verified 条目，但恢复投喂节奏和残饵增加相关边仍为 `needs_review`
- `verification_note` 中说明基础低温边继承自 verified 条目，恢复节奏和残饵增加边仍需文献或专家核验

最终 paths 中还保留了 `PV3_008`、`PV3_002` 和 `PV3_003` 等相邻路径。它们与残饵、过滤、氨氮或亚硝酸盐边界有关。真实复测时应检查模型是否围绕 `PV3_004` 解释低温基础机制与恢复投喂边界，而不是被相邻路径带偏。

## 6. QV3_005 检索与边界检查

`QV3_005` 的主路径仍为：

- `PV3_005 增氧后少量试投`

该路径在 structured 与 evidence-constrained dry-run 中均以最高 rerank score 进入最终 reasoning paths，且保持：

- `fully_supported: partial`
- `missing_edges` 中说明 `TV3_041` 具备候选升级依据，可支持有机负荷分解增加氧需求的机理说明，但 `TV3_039` 仍是低氧恢复后的管理边界，`TV3_040` 仍是专家候选判断信息
- `verification_note` 中说明即使 `TV3_041` 进入 candidate upgrade，`PV3_005` 仍包含管理边界和 expert_candidate 条目，因此继续保持 partial

evidence-constrained dry-run 中 `QV3_005` 的 allowed IDs 包括 `PV3_001`、`PV3_005` 以及 `TV3_001`-`TV3_008`、`TV3_035`-`TV3_041`。dry-run 占位回答未出现未 allowed 编号，`final_invalid_used_ids` 为“无”，`final_evidence_id_hallucination` 为 `no`，`id_retry_status` 为 `not_needed`。

## 7. allowed IDs 与 hidden/gold 字段检查

evidence-constrained dry-run 已输出每题 allowed IDs，并在 `QV3_003`、`QV3_004`、`QV3_005` 中完成 initial/final ID 校验字段写入。三个重点样本的 dry-run 占位回答均未出现 invalid IDs：

| sample_id | final_invalid_used_ids | final_evidence_id_hallucination | id_retry_status |
|---|---|---|---|
| QV3_003 | 无 | no | not_needed |
| QV3_004 | 无 | no | not_needed |
| QV3_005 | 无 | no | not_needed |

dry-run 输出仍包含字段泄露控制说明：模型可见字段限定为脚本定义的 visible fields，expected、required、related、gold、scoring、score、rationale、reference、answer_key 等 hidden/gold 字段不进入 prompt。

## 8. 是否可以进入真实 limit=5 复测

从 dry-run 角度看，v3.1 draft 知识源可以进入真实 `limit=5` 复测前的人工确认阶段：

- 两个脚本语法检查通过。
- structured 与 evidence-constrained dry-run 均生成结果文件。
- `QV3_003`、`QV3_004`、`QV3_005` 的主路径均合理。
- P0 draft 边界信息已进入 path 的 `missing_edges` / `verification_note`。
- evidence-constrained allowed IDs 与 retry 字段可以正常输出。

但建议在进入真实 API 复测前先人工确认两个点：

1. `QV3_003` 最终 paths 中仍保留 `PV3_006`，真实回答需观察是否会被氨氮/复合交互证据带偏。
2. `QV3_004` 最终 paths 中保留残饵、过滤、氨氮和亚硝酸盐相邻路径，真实回答需观察是否仍以低温边界为主。

确认后，可以进入真实 `limit=5` 小样本复测；不建议直接进入 full 实验。
