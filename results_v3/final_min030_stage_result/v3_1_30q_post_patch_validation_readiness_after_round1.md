# v3.1 30q post-patch validation readiness after round1

## 1. Current state

targeted minimal patch 已应用：

- 新建 patched TSV：`results_v3/final_min030_stage_result/aquaculture_questions_v3_30q_candidate_draft_runner_compatible_after_round1_patch.tsv`
- runner 新增 targeted promptfix：`P30_NEW_04` safety boundary 输出结构与 `P30_NEW_05` conflict explanation 输出结构
- 未修改正式题库、triples 或 reasoning paths
- 未运行 API、dry-run、runner 或 full

## 2. Whether targeted static check passed

targeted patch static check passed.

关键结果：

- patched TSV 31 行、12 列；
- 30 个 question_id 唯一；
- question_id 顺序未变化；
- 只修改 `QV3_013/P30_NEW_04/P30_NEW_05` 三行；
- 其他 27 行保持不变；
- runner patch 仅为 targeted promptfix helper 和 prompt append；
- 未运行 API、dry-run 或 runner。

## 3. Whether can proceed to targeted dry-run preparation

`Can proceed to targeted dry-run preparation`

注意：这里是 dry-run preparation，不是 dry-run execution。下一轮仍需由用户明确授权后才能准备 targeted dry-run command。

## 4. Targeted validation sample IDs

Recommended minimal targeted dry-run sample IDs:

```text
QV3_013,P30_NEW_04,P30_NEW_05
```

Optional observation samples for later expanded validation, not recommended for first minimal dry-run:

```text
P30_NEW_03,QV3_030,QV3_014,QV3_011,QV3_021,QV3_008,QV3_027,QV3_025
```

## 5. Next round allowed actions

Recommended next round should only prepare targeted dry-run validation:

- read patched TSV;
- read patch static check;
- prepare targeted dry-run preflight checklist;
- prepare targeted dry-run command plan for `QV3_013,P30_NEW_04,P30_NEW_05`;
- prepare targeted dry-run output/check plan;
- do not execute dry-run unless explicitly authorized in that round.

## 6. Next round forbidden actions

Next round should still forbid unless explicitly authorized:

- running API;
- running dry-run;
- running runner;
- entering full;
- modifying TSV, runner, triples, reasoning paths, or formal question bank;
- reading or outputting `.env`;
- outputting API key, base_url, token, secret, or sensitive variables;
- claiming low-score samples are fixed;
- writing phase summary;
- writing论文最终结论.

## 7. Current boundary

本轮只能说明 targeted minimal patch 已应用并完成静态检查。

不能声称 targeted dry-run 已通过，不能声称 targeted API rerun 已通过，不能声称低分样本已经升分，不能声称 30 题实验最终通过，不能声称 evidence-constrained path 已稳定，不能进入 full，不能写论文最终结论。
