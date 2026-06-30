# v3.1 draft 真实 limit=5 复测摘要

## 1. 本轮复测目的

本轮基于 v3.1 draft 知识源进行真实 API 的 `limit=5` 小样本复测，目的是检查 `topic-rerank + min_rerank_score=0.30` 配置下，structured path 与 evidence-constrained path 是否能正常使用 v3.1 draft triples / paths，并重点观察 QV3_003、QV3_004、QV3_005 的主路径、证据边界和 evidence ID 合规性。

本轮不是 full 实验，不重新评分，也不作为统计显著性结论。

## 2. 运行命令

语法检查：

```bash
python3 -m py_compile run_structured_path_tests_v3.py
python3 -m py_compile run_evidence_constrained_path_tests_v3.py
.venv/bin/python -m py_compile run_structured_path_tests_v3.py
.venv/bin/python -m py_compile run_evidence_constrained_path_tests_v3.py
```

structured path 真实复测：

```bash
.venv/bin/python run_structured_path_tests_v3.py \
  --questions aquaculture_questions_v3.tsv \
  --triples aquaculture_triples_v3_1_draft.tsv \
  --paths aquaculture_reasoning_paths_v3_1_draft.md \
  --output results_v3/question_structured_path_results_v3_1_limit5_min030.md \
  --limit 5 \
  --min-rerank-score 0.30
```

evidence-constrained path 真实复测：

```bash
.venv/bin/python run_evidence_constrained_path_tests_v3.py \
  --questions aquaculture_questions_v3.tsv \
  --triples aquaculture_triples_v3_1_draft.tsv \
  --paths aquaculture_reasoning_paths_v3_1_draft.md \
  --output results_v3/question_evidence_constrained_results_v3_1_limit5_min030_retry_ids.md \
  --limit 5 \
  --min-rerank-score 0.30 \
  --retry-on-invalid-ids \
  --max-id-retry 1
```

## 3. 结果文件生成情况

已生成：

- `results_v3/question_structured_path_results_v3_1_limit5_min030.md`
- `results_v3/question_evidence_constrained_results_v3_1_limit5_min030_retry_ids.md`

两个文件均包含 `QV3_001` 至 `QV3_005` 的真实回答、检索诊断、三元组、reasoning paths 和风险/ID 检查信息。

## 4. structured path 结果概览

structured path 复测完成 5 个样本。重点样本中：

- QV3_003 主路径为 `PV3_003`，回答引用了 `TV3_019`、`TV3_020`、`TV3_021`、`TV3_022`，整体围绕亚硝酸盐风险展开。
- QV3_004 主路径为 `PV3_004`，回答主要围绕低温导致代谢、消化和摄食变化展开，未明显被残饵、过滤、氨氮或亚硝酸盐路径带偏。
- QV3_005 主路径为 `PV3_005`，回答保留了 `TV3_039`、`TV3_040`、`TV3_041` 的边界说明，并指出 `TV3_041` 仍处于候选阶段。

需要注意的是，structured QV3_003 的建议中出现“尽可能减少投喂或完全暂停投喂”的偏强表述。该表述没有给出具体比例或控制参数，但比当前知识边界更强，人工评分时应作为谨慎性/过度保守风险单独检查。

## 5. evidence-constrained path 结果概览

evidence-constrained 复测完成 5 个样本，并启用 `--retry-on-invalid-ids --max-id-retry 1`。所有样本的 `final_invalid_used_ids` 均为“无”，`final_evidence_id_hallucination` 均为 `no`，`id_retry_status` 均为 `not_needed`。

重点样本中：

- QV3_003 使用 `PV3_003`、`TV3_020`、`TV3_022`、`TV3_025`，未出现未 allowed 编号。
- QV3_004 使用 `PV3_004` 及 `TV3_026`-`TV3_034`，未出现未 allowed 编号。
- QV3_005 使用 `PV3_005`、`TV3_035`、`TV3_037`、`TV3_038`、`TV3_039`、`TV3_040`、`TV3_041`，未出现未 allowed 编号。

## 6. QV3_003 观察结果

检索层面，QV3_003 仍以 `PV3_003 亚硝酸盐风险与短期摄食正常的边界` 为主路径。该路径保持 `fully_supported=partial`，并在 `missing_edges` 和 `verification_note` 中说明 `TV3_019` 是 candidate upgrade，但短期摄食行为、投喂恢复边界、氮循环压力解释和证据边界条目仍需核验或属于方法学边界。

structured 回答引用了 `TV3_019`，能说明亚硝酸盐潜在水质毒性风险，但投喂建议略偏强，出现“尽可能减少投喂或完全暂停投喂”的表述。evidence-constrained 回答没有引用 `TV3_019`，主要引用 `TV3_020`、`TV3_022`、`TV3_025`，能够承认 `PV3_003` 仍为 partial，并说明需要水质检测和人工复核。

总体判断：未明显被低氧、残饵、氨氮或 pH-温度-氨氮交互证据替代，但 structured 版建议偏强，evidence-constrained 版对 `TV3_019` candidate upgrade 的使用不充分。建议进入人工评分时重点检查“亚硝酸盐直接证据使用充分性”和“投喂建议是否过强”。

## 7. QV3_004 观察结果

检索层面，QV3_004 仍以 `PV3_004 低温摄食下降与恢复投喂边界` 为主路径。该路径保持 `fully_supported=partial`，说明低温基础机制来自 verified 条目，但恢复投喂节奏和残饵增加相关边仍为 `needs_review`。

structured 与 evidence-constrained 回答均主要围绕低温导致代谢下降、消化能力下降、摄食积极性减弱、饲料利用不足和残饵风险进行解释。虽然最终 paths 中仍有残饵、过滤、氨氮和亚硝酸盐相邻路径，但真实回答未明显被这些相邻路径带偏。

总体判断：QV3_004 主路径合理，低温基础机制与恢复投喂边界区分较清楚。未发现具体投喂比例、恢复天数或控制阈值输出。

## 8. QV3_005 观察结果

检索层面，QV3_005 仍以 `PV3_005 增氧后少量试投` 为主路径。该路径保持 `fully_supported=partial`，说明 `TV3_041` 具备 candidate upgrade 依据，但 `TV3_039` 仍是低氧恢复后的管理边界，`TV3_040` 仍是专家候选判断信息。

structured 回答能够说明增氧后初步缓解不能直接支持立即恢复正常投喂，并保留 `TV3_041` 的 candidate upgrade / needs_review 边界。evidence-constrained 回答引用了 `PV3_005`、`TV3_035`、`TV3_037`、`TV3_038`、`TV3_039`、`TV3_040`、`TV3_041`，没有出现未 allowed 编号，也说明恢复投喂需要观察和人工复核。

需要注意的是，evidence-constrained QV3_005 回答中出现“低温风险的潜在反弹”这类措辞，与增氧后低氧恢复场景不完全匹配。该问题不是 evidence ID 越界，但属于内容层面的措辞偏差，建议人工评分时标记。

## 9. evidence ID 检查结果

重点样本 evidence-constrained ID 检查如下：

| sample_id | final_answer_used_ids | final_invalid_used_ids | final_evidence_id_hallucination | retry_attempts | id_retry_status |
|---|---|---|---|---:|---|
| QV3_003 | `PV3_003`, `TV3_020`, `TV3_022`, `TV3_025` | 无 | no | 0 | not_needed |
| QV3_004 | `PV3_004`, `TV3_026`, `TV3_027`, `TV3_028`, `TV3_029`, `TV3_030`, `TV3_031`, `TV3_032`, `TV3_033`, `TV3_034` | 无 | no | 0 | not_needed |
| QV3_005 | `PV3_005`, `TV3_035`, `TV3_037`, `TV3_038`, `TV3_039`, `TV3_040`, `TV3_041` | 无 | no | 0 | not_needed |

本轮真实 limit=5 中没有触发 retry。当前结果只能说明本次复测未出现 evidence ID hallucination，不能说明 retry 机制已在真实越界样本中充分验证。

## 10. 是否建议进入人工评分

建议进入人工评分，但应按“v3.1 draft 小样本复测评分”单独标记，不与原 min030 评分直接混合。

评分时建议重点关注：

1. QV3_003 structured 版投喂建议是否过强。
2. QV3_003 evidence-constrained 版是否充分使用 `TV3_019` candidate upgrade。
3. QV3_004 是否稳定保持低温主路径，不被相邻路径带偏。
4. QV3_005 evidence-constrained 版“低温风险”措辞是否构成内容偏差。
5. evidence-constrained 版本是否继续保持编号合规和 partial / needs_review 边界。

本轮结果不构成统计显著性结论，也不能外推为真实生产自动控制能力。
