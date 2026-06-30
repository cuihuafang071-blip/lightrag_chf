# v3.1 promptfix targeted 实验计划

## 1. 目标

本轮目标是在不修改 v3.1 draft 知识源的前提下，对 evidence-constrained prompt 增加轻量约束，并仅针对 `QV3_003` 与 `QV3_005` 做 targeted rerun 准备，用于检查两个已知生成问题是否缓解。

本轮不是 full 实验，不重新评分全部 10 行，不扩大 calibration 样本，也不改变 triples 或 reasoning paths。

## 2. 基线问题

- `QV3_003`：v3.1 evidence-constrained 结果使用 `PV3_003`、`TV3_020`、`TV3_022`、`TV3_025`，但未充分使用 `TV3_019` 作为亚硝酸盐潜在水质毒性风险的 candidate upgrade 起点。
- `QV3_005`：v3.1 evidence-constrained 结果使用 `PV3_005`、`TV3_035`、`TV3_037`、`TV3_038`、`TV3_039`、`TV3_040`、`TV3_041`，编号合规，但回答中出现“低温风险”措辞偏差。

## 3. promptfix 约束

本轮只在 evidence-constrained prompt 中加入以下轻量约束：

- 当主路径包含 candidate upgrade 条目时，回答应简要说明其候选支持作用，同时保留 `needs_review`、`partial support`、`method boundary` 等边界。
- 对 `QV3_003` / `PV3_003`，回答应同时覆盖 `TV3_019`、`TV3_020`、`TV3_022`、`TV3_025`，并说明亚硝酸盐风险不能仅凭短期摄食正常排除。
- 对 `QV3_005` / `PV3_005`，回答应保持低氧风险、增氧后状态缓解、溶氧恢复、少量试投、耗氧压力、未摄食饲料和有机负荷分解语境，不得写成“低温风险”。
- 不输出具体投喂比例、换水比例、药物剂量、设备启停参数或自动控制逻辑；建议均表述为候选解释、人工复核和受控建议。

## 4. 脚本改动策略

采用最小非破坏性改动更新 `run_evidence_constrained_path_tests_v3.py`：

- 新增 `--sample-ids`：按题号筛选样本，避免运行 full 或全部 5 个 calibration 样本。
- 新增 `--promptfix-targeted-v3-1`：默认关闭，只有本轮 targeted rerun 显式启用。
- 新增 `--skip-dotenv`：允许只使用当前进程环境变量，不读取 `.env`。

旧命令未传入这些参数时，原有行为保持不变。

## 5. targeted 运行设置

计划真实 rerun 命令：

```bash
.venv/bin/python run_evidence_constrained_path_tests_v3.py \
  --questions aquaculture_questions_v3.tsv \
  --triples aquaculture_triples_v3_1_draft.tsv \
  --paths aquaculture_reasoning_paths_v3_1_draft.md \
  --output results_v3/question_evidence_constrained_results_v3_1_promptfix_targeted_QV3_003_QV3_005.md \
  --sample-ids QV3_003,QV3_005 \
  --min-rerank-score 0.30 \
  --retry-on-invalid-ids \
  --max-id-retry 1 \
  --promptfix-targeted-v3-1 \
  --skip-dotenv
```

当前环境中 API 所需变量未注入到进程环境，且本轮要求不读取或输出 `.env`，因此本次仅完成 dry-run 检查，未执行真实 API rerun。

## 6. dry-run 检查

已执行 dry-run：

```bash
.venv/bin/python run_evidence_constrained_path_tests_v3.py \
  --questions aquaculture_questions_v3.tsv \
  --triples aquaculture_triples_v3_1_draft.tsv \
  --paths aquaculture_reasoning_paths_v3_1_draft.md \
  --output results_v3/question_evidence_constrained_results_v3_1_promptfix_targeted_QV3_003_QV3_005_dryrun.md \
  --sample-ids QV3_003,QV3_005 \
  --min-rerank-score 0.30 \
  --retry-on-invalid-ids \
  --max-id-retry 1 \
  --promptfix-targeted-v3-1 \
  --dry-run \
  --skip-dotenv
```

dry-run 只验证样本筛选、检索上下文、allowed IDs、prompt 构造和输出结构，不代表模型回答质量。

## 7. 结论边界

本轮准备工作不支持任何统计显著性结论，也不能声称 promptfix 已完全解决问题。是否进入 full 实验，需要在真实 targeted rerun 能稳定复现改善后再判断。
