# 人工执行说明

## 所有权与边界

- 本次 API 执行所有者是用户本人。
- Codex 只完成了执行包和静态 preflight，没有调用 API、模型或 retrieval runner。
- 本包只授权一次、单进程、固定 7 样本执行；不授权 retry、regeneration、补跑或第二进程。
- 不得修改冻结模型、输入路径、sample IDs、flags 或输出路径。

## 执行前

1. 阅读同目录 `execution_manifest.md`，确认七个源文件 SHA256、Python 路径、模型 literal、样本顺序和 preflight decision。
2. 确认 planned output 仍不存在；如已存在，停止，不要覆盖，也不要改用另一输出路径。
3. 在本人的 shell 中私下准备运行所需 API 环境变量。不要打印、复制到报告、发给 Codex或写入本目录。命令启用了 `--skip-dotenv`，不会加载 `.env`。
4. 不添加 `--dry-run`、retry、legacy promptfix、v3.2/v3.3/v3.4 或 stability flags。

## 唯一执行步骤

仅复制并执行 `execution_manifest.md` 的“Exact frozen command”代码块一次。该命令使用绝对路径，不需要另行改写工作目录或文件路径。

不要在失败后自动重试，不要按 sample 补跑，不要启动第二个 runner 进程。

## 执行后

1. 保留原始 stdout/stderr 与生成的 `final_method_hold7_api_output.md`，不得回填旧 observation。
2. 不要把 prior invalid API artifact 重命名或重新解释为 valid。
3. 停止执行；后续只进入独立的 observation review，不在本包内继续 API、重试或方法调整。

