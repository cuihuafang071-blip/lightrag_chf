# v3.1 30-question sanity command planning notes

## 1. 当前定位

本文件只记录 30 题 sanity 的命令规划原则，不生成实际 dry-run 或 API 运行命令。

当前阶段仍是前置设计。题库尚未确认，candidate TSV 尚未转正，新增 5 题尚未设计完成，因此不能运行 30 题 sanity。

## 2. 当前不生成正式运行命令

当前不生成正式 dry-run 命令，也不生成正式 API 命令。原因：

- 30 题样本列表尚未确定；
- 正式 question TSV 尚未确定；
- hold 题处理策略尚未完成；
- sanity25 candidate TSV 尚未转正；
- 新增 5 题尚未完成题干与覆盖度审查；
- 输出文件命名尚未确认。

## 3. dry-run 命令生成条件

下一轮如果确认题库，才可以生成 dry-run 命令。生成 dry-run 命令前必须确认：

- 30 题 question TSV 已存在；
- sample IDs 与 question TSV 完全一致；
- hold 题未未经复核直接纳入；
- output 文件不存在；
- runner 语法检查通过；
- `--questions` 指向正式 30 题候选 TSV；
- `--sample-ids` 只包含确认后的 30 个样本；
- 必须带 `--dry-run`；
- 必须带 `--skip-dotenv`；
- 不读取 `.env`；
- 输出文件名必须与 sanity25 区分。

## 4. API 命令生成条件

API 命令必须在 dry-run 通过后再生成。API 命令前置条件：

- dry-run 输出显示 30 题全部读取；
- final paths 非空；
- allowed IDs 非空；
- hold 题范围符合人工确认；
- 无 evidence ID 越界；
- 无 dry-run 结构阻断；
- 无明显 topic leakage 或过度过滤；
- output 文件不存在；
- 环境变量只用 `test -n` 检查 present，不打印值；
- 不读取或输出 `.env`；
- 不输出 API key、base_url、token、secret。

## 5. 参数原则

30 题 sanity 后续命令应沿用 sanity25 已验证的核心参数组合，除非后续设计报告明确说明原因：

- `--questions` 指向 30 题候选 TSV；
- `--sample-ids` 使用确认后的 30 个 sample IDs；
- `--min-rerank-score 0.30`；
- `--retry-on-invalid-ids`；
- `--max-id-retry 1`；
- 已验证的 promptfix flags；
- `--evidence-traceability-gate-v3-1`；
- `--skip-dotenv`；
- dry-run 阶段必须带 `--dry-run`。

本文件不写出完整命令，避免误执行。

## 6. 输出命名原则

输出文件命名必须避免覆盖 sanity25 结果。建议原则：

- 文件名包含 `question30` 或 `30q`;
- dry-run 输出与 API 输出分开；
- check 报告与 raw result 分开；
- 不覆盖 `sanity25`、`question15`、`QV3_027 targeted` 等历史文件；
- 写入前一律 `test ! -e` 检查。

示例命名方向仅作规划，不是命令：

- `...30q...dryrun.md`
- `...30q...api.md`
- `...30q...static_check.md`
- `...30q...manual_scoring.md`

## 7. 安全与边界原则

- 仍需 `--skip-dotenv`；
- 仍需禁止读取 `.env`；
- 不打印 API key、base_url、token、secret；
- 不运行 full；
- 不运行 state cases；
- 不覆盖 sanity25 文件；
- 不把 30 题 sanity 结果写成论文最终结论；
- 不声称 evidence-constrained path 已稳定。

## 8. 下一步建议

下一步不是运行命令，而是先完成：

1. 30 题 question set 设计；
2. 25 题转正候选审查；
3. 新增 5 题设计；
4. hold 题处理策略；
5. 30 题 TSV 静态检查；
6. 30 题 dry-run command preparation。

只有完成以上前置步骤后，才进入 dry-run 命令生成阶段。
