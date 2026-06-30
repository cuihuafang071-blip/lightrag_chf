# v3.1 30q post-promptfix validation readiness after API rerun

## 1. Current state

上一轮 targeted API rerun 结论为 `Cannot proceed, targeted promptfix ineffective`。本轮已完成 failure analysis，并在 runner prompt assembly 层做了最小 promptfix revision patch。

## 2. Whether promptfix revision was applied

Yes. Revision applied in `run_evidence_constrained_path_tests_v3.py` by adding targeted final answer structure selection and replacing the fixed generic final structure in `build_prompt()`.

## 3. Whether can proceed to targeted dry-run preparation

`Can proceed to targeted dry-run preparation after promptfix revision`

该判断只表示可以进入下一轮 targeted dry-run preparation，不表示 targeted dry-run 已通过，也不表示 API rerun 已通过。

## 4. Targeted validation sample IDs

```text
P30_NEW_04,P30_NEW_05
```

`QV3_013` 上一轮已基本通过结构/主题检查，本轮 patch 只影响 targeted structure override，不把 `QV3_013` 纳入下一轮最小 validation，除非下一轮审查认为需要观察通用结构兼容性。

## 5. Next round allowed actions

- 读取本轮 failure analysis / revision plan / patch summary / static check / readiness files。
- 准备 targeted dry-run command plan。
- 目标样本优先限定为 `P30_NEW_04,P30_NEW_05`。
- 下一轮如只是 preparation，则不得执行 dry-run。
- 如后续获得明确执行授权，必须先做输出文件不存在检查和 runner 语法检查。

## 6. Next round forbidden actions

- 不得直接运行 API。
- 不得进入 targeted manual rescore。
- 不得进入 phase summary。
- 不得进入 full。
- 不得修改 TSV、正式题库、triples 或 reasoning paths。
- 不得读取或输出 `.env` 或敏感变量。
- 不得声称低分问题已修复或升分。

## 7. Current boundary

本轮只说明 targeted promptfix revision 已规划并完成代码层最小 patch。不能声称 targeted dry-run 已通过，不能声称 targeted API rerun 已通过，不能声称 `P30_NEW_04/P30_NEW_05` 已升分，不能声称 manual rescore 已完成，不能声称 evidence-constrained path 已稳定，不能进入 full，不能写论文最终结论。
