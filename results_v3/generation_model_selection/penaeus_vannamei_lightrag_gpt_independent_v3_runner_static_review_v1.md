# GPT 独立 V3 Runner 静态审查报告 v1

## 1. 审查结论

```text
GPT_INDEPENDENT_V3_RUNNER_STATIC_REVIEW =
PASS_WITH_NON_BLOCKING_REPORTING_NOTES

V3_RUNNER_CREATION = ACCEPTED
V3_LOCAL_PREFLIGHT_EXECUTION = AUTHORIZED
MAX_GENERATION_CALLS = 3

PRIMARY_GENERATION_MODEL = NOT_EVALUATED
FORMAL_MODEL_FREEZE = NOT_AUTHORIZED
```

本次授权仅允许用户在普通本机终端执行一次 v3 本地预检。不得由 Codex 执行，不得进入 108 次正式模型比较。

## 2. 独立复算

```text
run_generation_model_candidate_comparison_v3.py
lines = 656
bytes = 21,272
SHA-256 =
26a51d72b120aa6299ca3a012a719d38028dbad89892ad2a8780e4c2cb26ef32

run_generation_model_preflight_v3_local.sh
lines = 45
bytes = 1,111
SHA-256 =
9a4ce12e28ff20b15c9b6fe9df2cec324aab6d734aecbfc62a5d5eb4b48ab04a

generation_model_v3_runner_creation_and_static_check_report.md
lines = 189
bytes = 6,966
ordinary SHA-256 =
c5e4d6ff71ee2a21c73f985a5d68c479bdf0993164c5df8f85c987e6310585ca

canonical self SHA-256 =
5883f23c8e633a75ed7b6eae3bcb38b826b2ed739ca6d5013676ddd27e1f489c
```

报告 canonical self-hash 复算一致。

## 3. 已通过的执行安全门槛

```text
Python AST syntax = PASS
shell bash -n syntax = PASS

certifi.where() = PRESENT
ssl.create_default_context(cafile=certifi.where()) = PRESENT
all urllib urlopen calls use context=SSL_CONTEXT

models endpoint normalization = PASS
chat endpoint normalization = PASS
/v1/v1/ duplication = PROHIBITED

candidate model count = exactly 3
provider = siliconflow
repeats = 3
budget must be positive

authenticated model-list check precedes generation
all candidates must be visible
MAX_GENERATION_CALLS = 3
one generation request per candidate
retry = 0
regeneration = 0

.env loading = ABSENT
R2/Stage2F/DEV/FORMAL_TEST/Gold access = ABSENT
model ranking/scoring/freezing = ABSENT
credential/base URL persistence = PROHIBITED
```

## 4. 非阻断报告说明

### 4.1 终端 PASS 字样

runner 在每个兼容性调用结束后打印：

```text
GENERATION_CALL_<n>=PASS
```

该字样只表示该调用单元已经被记录，不表示模型兼容性成功。实际结果必须以：

```text
generation_model_connectivity_preflight_records_v3.jsonl
generation_model_connectivity_preflight_report_v3.md
```

中的 `error_category` 和 `safe_reason_code` 为准。

后续正式 runner 应将该终端字段改名为：

```text
GENERATION_CALL_<n>=RECORDED
```

本问题不阻断当前最多三次预检。

### 4.2 熔断后未调用模型

若提前熔断，未调用模型在 Markdown 表中会显示：

```text
CLIENT_ERROR_SAFE
CIRCUIT_BREAKER_STOP
```

应解释为：

```text
NOT_ATTEMPTED_DUE_TO_CIRCUIT_BREAKER
```

不得解释为该模型发生客户端错误或能力失败。

本问题不阻断当前预检，JSONL 只包含实际调用记录。

### 4.3 输出写入

records 与 report 不是一个原子事务。如果执行被异常中断并只留下其中一个文件：

```text
不得删除
不得覆盖
不得立即重跑
```

应先交由 GPT 审查残留产物和实际调用数。

## 5. 本机执行授权边界

只允许：

```text
用户普通本机终端执行
authenticated model-list requests = 1
generation calls <= 3
synthetic prompt only
```

严格禁止：

```text
Codex执行v3 runner
使用DEV或FORMAL_TEST
使用Gold evidence
修改R2
执行108次比较
选择或冻结主模型
构建知识库
选择embedding
运行LightRAG
```

## 6. 当前 readiness

```text
NEXT_STAGE =
USER_LOCAL_THREE_MODEL_COMPATIBILITY_PREFLIGHT_ONLY

NEXT_READINESS =
READY_FOR_USER_LOCAL_V3_PREFLIGHT_EXECUTION
```

执行完成后只允许进入：

```text
GPT_V3_PREFLIGHT_RESULT_REVIEW_ONLY
```
