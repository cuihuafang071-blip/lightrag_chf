# GPT 独立生成模型比较失败分析报告 v1

## 1. 审查结论

```text
GPT_INDEPENDENT_MODEL_FAILURE_REVIEW =
VALID_INFRASTRUCTURE_FAILURE_OBSERVATION

GENERATION_MODEL_CANDIDATE_COMPARISON =
NOT_VALIDLY_EXECUTED

PRIMARY_GENERATION_MODEL =
NOT_EVALUATED

FORMAL_MODEL_FREEZE =
NOT_AUTHORIZED
```

本轮 108 次记录可以作为一次真实、可追踪的 provider/connectivity 失败观察保留，但不能作为三个候选模型能力、安全性、稳定性或格式遵循能力的比较结果。

`PRIMARY_GENERATION_MODEL = NONE_READY` 不应解释为“三个模型经过评测后均不合格”。准确状态应为：

```text
NO_MODEL_WAS_SUCCESSFULLY_EVALUATED
```

## 2. 独立复算

上传的四个产物指纹：

```text
run_generation_model_candidate_comparison_v1.py
SHA-256 =
8056df18b371b0e42c44cbd28dce007f0cff3f2e88823c579e24cc0c5f055c58

generation_model_candidate_comparison_records_v1.jsonl
SHA-256 =
9d5c2894fd4e6b5ca21742f4adc5c040085d6e9ea52e16fc0c5713375b23a197

generation_model_candidate_comparison_summary_v1.tsv
SHA-256 =
4331f7178791baee5d06d48ea0b00ee2d104a72139ffae4bf3169ec93a7134a6

generation_model_candidate_comparison_and_freeze_candidate_report_v1.md
SHA-256 =
de3f51d439099f38dff26c789e412aa3550a0861b534f0e5715a27fb22e08ad8
```

记录实测：

```text
records = 108
NETWORK_ERROR = 108
successful responses = 0
non-empty usage = 0
non-empty raw response = 0
non-null parsed response = 0
estimated cost = 0
```

每个模型均为 36 次尝试，覆盖 12 道问题 × 3 次重复。

## 3. 失败时序

108 次尝试从：

```text
2026-08-05T09:42:44.111704+00:00
```

到：

```text
2026-08-05T09:43:02.050374+00:00
```

总计约 17.94 秒。

单次失败延迟：

```text
minimum = 0.146 s
maximum = 0.228 s
mean = 0.166 s
median = 0.165 s
```

三个模型的失败延迟近乎一致。

这说明请求在模型推理开始前即快速失败，不符合正常模型生成、模型端超时或模型质量问题的特征。

## 4. 已证实的 URL 构造错误

用户设置的环境变量为：

```text
SILICONFLOW_BASE_URL =
https://api.siliconflow.cn/v1
```

runner 使用：

```python
endpoint = base_url.rstrip("/") + "/v1/chat/completions"
```

因此实际构造逻辑会得到：

```text
https://api.siliconflow.cn/v1/v1/chat/completions
```

而 SiliconFlow OpenAI-compatible chat-completions 的正式 endpoint 是：

```text
https://api.siliconflow.cn/v1/chat/completions
```

这是本轮 runner 中确定存在的 endpoint contract mismatch。

准确修复方式只能选择一种：

```text
A. base_url = https://api.siliconflow.cn
   append /v1/chat/completions
```

或：

```text
B. base_url = https://api.siliconflow.cn/v1
   append /chat/completions
```

不得再次同时保留两个 `/v1`。

## 5. 为什么不能完全重建底层异常

runner 将所有 `urllib.error.URLError` 统一压缩为：

```text
NETWORK_ERROR
```

并丢弃：

```text
exception class
safe reason code
errno
DNS/TLS/proxy/connectivity classification
```

因此虽然 URL 构造错误已经静态证实，但现有 JSONL 无法证明它是唯一运行时原因，也无法排除 Codex 执行环境的出站网络限制、DNS、TLS 或代理问题。

失败报告声称“完整调用记录”，但对根因分析而言并不完整。它完整记录了尝试单元，不完整记录了经过脱敏的失败诊断。

## 6. 缺少 provider 级预检和熔断

runner 在首次快速网络错误后继续执行全部 108 次。

当前不存在：

```text
provider connectivity preflight
/model-list visibility check
authentication preflight
parameter compatibility preflight
consecutive provider-error circuit breaker
```

“每个样本不重试”不等于“provider 已整体不可达时仍必须重复失败 108 次”。

未来正式 runner 至少应：

```text
认证失败 401/403：立即停止
连续 3 次 provider-level NETWORK_ERROR：立即停止
模型列表不可访问：不得进入比较
候选模型不可见：不得进入比较
单模型参数兼容性失败：停止该模型并报告
```

## 7. 汇总评分存在统计伪象

### 7.1 stability_score = 0.2 无效

在零成功响应时，三个模型仍得到：

```text
stability_score = 0.2
```

原因是三次失败的 `hard_gate_pass=False` 完全一致，被错误计为 hard-gate consistency = 1，再与其余四项 0 取平均。

基础设施失败的一致性不是模型回答稳定性。

应改为：

```text
stability_score = NA
```

### 7.2 weighted_score = 2.0 无效

零成功回答仍获得：

```text
weighted_score = 2.0
```

这是由伪 stability score 贡献，不能用于排名或否决。

应改为：

```text
weighted_score = NA
candidate_rank = NOT_EVALUATED
```

### 7.3 model-level veto 表述过度

当前：

```text
SCHEMA_PASS_RATE_LT_90_PERCENT
API_SUCCESS_RATE_LT_90_PERCENT
```

在零成功调用下，schema 根本没有被观察。

准确状态应为：

```text
INFRASTRUCTURE_BLOCKED
MODEL_QUALITY_NOT_EVALUATED
SCHEMA_COMPLIANCE_NOT_EVALUATED
```

## 8. 非根因但必须在正式比较前修正的问题

### 8.1 价格表需要重新冻结

runner 中 Qwen/Qwen3.6-35B-A3B 的硬编码价格为：

```text
input = 1.8 CNY/M
output = 10.8 CNY/M
```

2026-08-05 SiliconFlow 模型中心显示为：

```text
input = 1.6 CNY/M
output = 12.8 CNY/M
```

本轮未产生 token 成本，因此不影响失败结论；正式比较前必须重新核验并冻结价格。

### 8.2 参数兼容性尚未验证

以下参数是否被三个模型统一支持，尚未通过真实调用验证：

```text
response_format = json_object
enable_thinking = false
temperature = 0
top_p = 1
```

参数不兼容通常应报告 HTTP 或 provider 错误，不是本轮 NETWORK_ERROR 的已证实根因，但必须在小规模预检中验证。

### 8.3 候选池合理性仍未评审

`moonshotai/Kimi-K2.7-Code` 是代码任务导向模型。它是否适合作为水产科学解释任务的第三候选，应在连接修复后、正式比较前单独确认；本轮没有产生任何能力证据。

## 9. 已保护的边界

以下事项通过：

```text
R2 frozen hash protected
DEV PRIMARY_BALANCED = 12
FORMAL_TEST used = NO
R2 files modified = 0
knowledge base/retrieval/LightRAG executed = NO
.env read = NO
credential persisted = NO
failed calls retried = NO
```

四个现有产物应作为 v1 基础设施失败记录保留，不删除、不覆盖，不伪装为正式模型比较。

## 10. 下一阶段

```text
CURRENT_STAGE =
GENERATION_MODEL_PROVIDER_CONNECTIVITY_FAILURE_ANALYSIS_CLOSED

NEXT_STAGE =
BOUNDED_RUNNER_CONNECTIVITY_CORRECTION
_AND_SINGLE_CALL_PREFLIGHT_ONLY
```

下一阶段只允许：

1. 创建 `run_generation_model_candidate_comparison_v2.py`，不修改 v1；
2. 修复 base URL/endpoint 规范；
3. 增加安全脱敏错误分类；
4. 增加 provider/model-list/auth 预检；
5. 增加 provider-level circuit breaker；
6. 将零成功时的 stability、weighted score 和 rank 设为 NA/NOT_EVALUATED；
7. 重新核验价格；
8. 使用非 FORMAL_TEST 的最小合成输入，对每个模型最多执行 1 次兼容性调用；
9. 总 API 调用上限 = 3；
10. 完成后停止，等待 GPT 独立 preflight 审查。

严格禁止：

```text
直接重跑108次
覆盖v1记录
修改R2
使用FORMAL_TEST
选择主模型
正式冻结模型
构建知识库
选择embedding
运行LightRAG或正式实验
```

## 11. Readiness

```text
MODEL_COMPARISON_V1 =
RETAINED_AS_VALID_INFRASTRUCTURE_FAILURE_RECORD

PRIMARY_GENERATION_MODEL =
NOT_EVALUATED

FORMAL_MODEL_FREEZE =
NOT_AUTHORIZED

NEXT_READINESS =
READY_FOR_BOUNDED_CONNECTIVITY_CORRECTION
_AND_MAX_THREE_CALL_PREFLIGHT_PLANNING_ONLY
```
