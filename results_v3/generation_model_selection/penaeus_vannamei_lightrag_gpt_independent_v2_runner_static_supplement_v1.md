# GPT 独立 V2 Runner 静态补充审查 v1

## 1. 结论

```text
V2_RUNNER_STATIC_REVIEW = PASS_WITH_TWO_REPORTING_CORRECTIONS
TLS_FAILURE_CLASSIFICATION = SUPPORTED_BY_CODE
V2_PREFLIGHT_RESULT = VALID_INFRASTRUCTURE_FAILURE_OBSERVATION
MODEL_CAPABILITY = NOT_EVALUATED
```

## 2. 文件身份

```text
file = run_generation_model_candidate_comparison_v2.py
lines = 744
bytes = 26,450
SHA-256 =
815de86c539e49566e804826593349e1629a2dbad0623d550fe5846453363f6d
syntax_parse = PASS
```

该 SHA-256 与 v2 preflight 报告申报值一致。

## 3. 已确认通过的代码边界

```text
Base URL ending /v1 -> append /chat/completions
Base URL without /v1 -> append /v1/chat/completions
/v1/v1/ static assertion = present
endpoint suffix assertion = present
MAX_GENERATION_CALLS = 3
one call per model = enforced
retry/regeneration = 0
three consecutive network failures -> circuit breaker
no dotenv import
no R2/Stage2F/question/evidence loading
failure raw body not persisted
credential/base URL persistence check present
v1 immutable hash check present
```

## 4. TLS 分类可信性

连接异常分类逻辑仅在底层异常为以下类型时标记 TLS：

```text
ssl.SSLError
ssl.CertificateError
```

当异常被 `urllib.error.URLError` 包装时，runner 检查其 `reason` 对象。

因此本轮三个：

```text
error_category = TLS_ERROR
safe_reason_code = TLS_NEGOTIATION_FAILED
```

有代码路径依据，不是把所有网络错误统一写成 TLS。

不过该安全分类有意合并了证书验证失败、TLS 握手失败及其他 SSL 异常，不能仅凭记录确定更细根因。

## 5. 报告语义修正一

在三次请求均于 TLS 阶段失败、没有收到 HTTP 状态时，报告写成：

```text
authentication_issue = NO
model_availability_issue = NO
parameter_compatibility_issue = NO
```

语义过强。

应解释为：

```text
authentication_issue = NOT_EVALUATED
model_availability_issue = NOT_EVALUATED
parameter_compatibility_issue = NOT_EVALUATED
```

TLS 失败只能支持：

```text
network_or_tls_issue = YES
```

该问题不影响现有失败记录，但后续报告模板应修正。

## 6. 报告语义修正二

runner 顶层 `FailedClosed` 处理固定输出：

```text
API_CALLS = 0
```

若失败发生在 API 调用之后，例如 v1 hash 后验变化或安全持久化检查失败，该数字可能不真实。

后续版本应维护实际调用计数，并输出：

```text
API_CALLS = actual_call_count
```

该问题未在本次正常结束路径触发，不影响本轮三次记录。

## 7. 当前下一步

```text
CURRENT_STAGE =
LOCAL_TLS_AND_PROCESS_ENVIRONMENT_DIAGNOSTIC_ONLY
```

先在启动 Codex 的同一用户终端依次完成：

```text
curl 无认证 TLS/HTTP 检查
Python3 无认证 TLS/HTTP 检查
认证模型列表可见性检查
```

在诊断完成前，不修改模型候选、不重新执行三模型预检、不运行 108 次比较。

## 8. Readiness

```text
V2_RUNNER_CODE = STATICALLY_ACCEPTED
V2_PREFLIGHT = RETAINED_AS_TLS_INFRASTRUCTURE_FAILURE
PRIMARY_GENERATION_MODEL = NOT_EVALUATED
FORMAL_MODEL_FREEZE = NOT_AUTHORIZED

NEXT_READINESS =
READY_FOR_USER_TERMINAL_TLS_DIAGNOSTIC_ONLY
```
