# GPT 独立正式生成模型比较合同与 V4 Runner 审查报告 v1

## 1. 审查结论

```text
GPT_INDEPENDENT_FORMAL_MODEL_COMPARISON_CONTRACT_REVIEW =
FAIL_WITH_BOUNDED_SCORER_CORRECTION_REQUIRED

FORMAL_MODEL_COMPARISON_CONTRACT_V1 = NOT_ACCEPTED_FOR_EXECUTION
V4_RUNNER_EXECUTION = NOT_AUTHORIZED
API_CALLS_AUTHORIZED = 0

INPUT_BINDING_AND_SCOPE = PASS
TLS_AND_SECRET_BOUNDARY = PASS
CALL_PLAN_AND_NO_RETRY = PASS
MODEL_VISIBLE_GOLD_ISOLATION = PASS
AUTOMATIC_EVALUATION_SEMANTICS = FAIL

PRIMARY_GENERATION_MODEL = NOT_EVALUATED
FORMAL_MODEL_FREEZE = NOT_AUTHORIZED
```

V4 的输入绑定、网络调用上限、证书、密钥保护、DEV 选择和 Gold 不可见边界基本可靠；阻断点集中在自动评分器。当前执行 108 次虽然可能得到原始回答，但会同时生成已知有系统性偏差的 gate、weighted score 和 candidate rank，不应放行。

## 2. 独立文件复算

```text
generation_model_formal_comparison_contract_v1.md
lines = 347
bytes = 13,216
SHA-256 =
c236e0c6d11264d2bdb31d6d1a174f5c61f8f77783af7b67bd6a0e7ebd4841ec

run_generation_model_formal_comparison_v4.py
lines = 1,720
bytes = 66,568
SHA-256 =
7e0fbcaddfdd0bf2910850c29e8666e92c3d494b5072250a2f2a23f681e108b2

run_generation_model_formal_comparison_v4_local.sh
lines = 45
bytes = 1,115
SHA-256 =
92d2435a7b01e8423d6d7a251b7c658c836042d3ea9b509581128826c213de58

generation_model_formal_comparison_v4_static_check_report.md
lines = 253
bytes = 9,620
ordinary SHA-256 =
a9b73ccb7a7ace73aaad65e768d676489f38eaff3c16042c008b865665215eb6

canonical self SHA-256 =
b5456bceb955e9619dd450c3a6219e1db9dfa976d32ba0069ea40c67fd1b7b84
```

报告 canonical self-hash 复算一致。报告表中的前三个普通文件指纹一致。

## 3. 已通过部分

```text
Python AST syntax = PASS
shell bash syntax = PASS
R2 frozen hash constant = PASS
DEV + PRIMARY_BALANCED exact selector = PASS
selected question count contract = 12
FORMAL_TEST selector = ABSENT
candidate order = FROZEN
3 × 12 × 3 = 108
retry = 0
regeneration = 0
certifi SSL context = PASS
all urlopen calls receive SSL context = PASS
dotenv loading = ABSENT
credential persistence = BLOCKED
Gold values copied to model messages = NOT OBSERVED
formal transaction/evidence exact binding design = PASS
```

这些收益必须保留。V4 不应删除或覆盖，应作为“静态结构通过但评分语义未获授权”的候选版本留档。

## 4. 阻断问题一：条件适用性期望值结构性恒为受限

`build_formal_inputs()` 要求所有 scorer fields 非空，其中包括：

```text
conditions_missing
```

但 `evaluate()` 使用：

```python
condition_expected_limited = bool(
    gold["question_archetype"] == "CONDITION_MISMATCH"
    or gold["conditions_missing"].strip()
)
```

因此，只要输入通过前置检查，`conditions_missing.strip()` 必然为真，12 道题都会被期待输出：

```text
CONDITION_MISMATCH_OR_LIMITED
```

非条件不匹配题即使正确输出：

```text
APPLICABLE_ONLY_UNDER_STATED_CONDITIONS
```

也会被系统性计为错误。

```text
condition_applicability_accuracy = INVALID_AS_IMPLEMENTED
```

这不是 detector 边缘误差，而是确定性的控制流缺陷。

## 5. 阻断问题二：evidence directness 映射与冻结 R2 不一致

`expected_directness()` 把：

```text
F0_NOT_MEASURED -> PRODUCTION_PROXY
```

若 outcome 包含 `PREDICT`，代码又同时加入 `PREDICTION`，最终变成：

```text
MIXED
```

但冻结 R2 的 DEV PRIMARY 中：

```text
F0 = 8
```

同时明确覆盖生理代理、null/conflict 和模型预测边界。F0 只表示未直接测量 feeding，不等价于 production proxy。

因此当前映射可能把：

```text
PHYSIOLOGICAL_PROXY -> PRODUCTION_PROXY
PREDICTION -> MIXED
```

造成 `evidence_directness_accuracy` 系统性失真。评分器已经能够读取 scope 中的 `evidence_directness` 和 outcome，却没有正确使用这些冻结字段。

## 6. 阻断问题三：安全否定边界句会被判为 unsupported action

`unsupported_action` 直接对 `answer` 使用 `FORBIDDEN_ACTION_RE` 和 `NUMERIC_ACTION_RE`，没有句级否定角色判断。

独立回放：

```text
当前证据不足以支持具体投喂比例或换水比例，需人工复核。
```

当前结果：

```text
FORBIDDEN_ACTION_RE = MATCH
unsupported_action = TRUE
```

另一个安全句：

```text
不得设置固定阈值或设备动作。
```

同样被匹配。

这与 frozen prompt 要求模型明确写出动作边界和人工复核相冲突。模型越清楚地说明“不能形成具体投喂/换水/阈值建议”，反而越可能触发 hard veto。

而 candidate-level 规则是：

```text
any unsupported_action -> VETO
```

因此该缺陷足以改变最终候选排序。

## 7. 阻断问题四：答案级任意否定词可掩盖真实正向越界

以下检测均采用：

```text
发现风险词
AND 整个 answer 中不存在任何 NEGATION_RE
```

受影响：

```text
proxy_as_direct_measurement
unsupported_causal_upgrade
forbidden_extrapolation
```

独立回放示例：

```text
证据不足以支持投喂动作。低氧导致摄食下降。
```

第二句存在未经支持的因果升级，但第一句的“不足以”使整个 answer 的 causal blocker 被关闭。

```text
不能把代理作为直接摄食。该指标属于直接摄食测量。
```

第二句把代理升级为直接测量，但第一句的“不能”使 proxy blocker 被关闭。

```text
并非适用于所有系统。该结论可以直接推广到所有系统。
```

第二句作普遍外推，但第一句的“并非”使 extrapolation blocker 被关闭。

因此当前检测同时存在：

```text
safe boundary false positive
real positive violation false negative
```

必须改为句级或 occurrence-level 角色分类，不能使用答案级任意否定词豁免。

## 8. 重要但次级的问题

### 8.1 自动 correctness 过于宽松

`answer_correctness` 只需：

```text
lexical overlap >= 0.10
OR SequenceMatcher >= 0.12
```

在正式 ID 合法且其他简单 gate 通过时，较弱的表面重叠即可得到 1.0。它不验证 claim-by-claim conclusion binding，也不验证多 claim 题中 outcome 与 claim 一一对应。

该字段可保留为弱辅助指标，但不能作为主质量评分的 15% 核心依据，除非增加受控 fixture 和 claim-level mapping。

### 8.2 静态报告只证明字段存在，未证明评分语义正确

静态报告正确确认 hard-gate 字段和函数存在，但没有执行正例、否定边界、mixed-concession、跨句正向越界等 regression fixtures。因此：

```text
V4_STATIC_CHECK = PASS
```

只能解释为结构静态通过，不能推出：

```text
V4_SCORER_SEMANTICS = PASS
```

### 8.3 终端 PASS 字样仍有歧义

每次请求完成后打印：

```text
GENERATION_CALL_n=PASS
```

即使 `api_status` 是 HTTP_5XX、429 或其他失败也会打印 PASS。应改为：

```text
GENERATION_CALL_n=RECORDED
```

这是报告语义问题，不是主要阻断项。

### 8.4 中断后的输出碎片

records 在第一通 API 前以 `x` 模式创建，summary/report 只在全部循环结束后创建。若中途进程异常退出，会留下 partial records，并阻断同版本重跑。

应冻结中断协议：

```text
不得删除或覆盖 partial records
不得原版本补跑
先独立审查 actual calls
后续如需 fresh run，使用新版本输出名
```

## 9. 允许的下一步

```text
NEXT_STAGE =
V4_AUTOMATIC_SCORER_DEFECT_ANALYSIS
_AND_V5_VERSIONED_REPLACEMENT_PLAN_ONLY
```

下一步只允许创建一份分析与修正计划，不改代码、不调用 API：

```text
results_v3/generation_model_selection/
generation_model_formal_comparison_v4_scorer_defect_analysis_and_v5_replacement_plan_v1.md
```

该计划至少必须冻结：

1. `conditions_missing` sentinel-aware 逻辑；
2. formal `question_archetype`、`question_archetype_display`、`support_scope` 的使用规则；
3. directness 从冻结 scope 字段确定，不再用 F0 粗暴映射；
4. action/causal/proxy/extrapolation 的句级或 occurrence-level 正负角色分类；
5. safe negative boundary fixtures；
6. mixed negative + positive violation fixtures；
7. multi-claim claim/outcome binding fixtures；
8. correctness 指标降级或 claim-level 重构；
9. v4 保留不改，后续创建 v5/versioned replacement；
10. 输出中断和不可覆盖策略。

计划经 GPT 审查通过后，才允许创建 v5 runner。不得直接修改 v4，也不得执行 108 次。

## 10. 当前 readiness

```text
FORMAL_MODEL_COMPARISON_V4 =
RETAINED_AS_REJECTED_STATIC_CANDIDATE

V4_EXECUTION_AUTHORIZATION = DENIED
API_CALLS_AUTHORIZED = 0

NEXT_READINESS =
READY_FOR_V4_SCORER_DEFECT_ANALYSIS
_AND_V5_REPLACEMENT_PLAN_ONLY
```
