# GPT 独立 V7 替代规划审查报告 v1

## 1. 审查结论

```text
GPT_INDEPENDENT_V7_REPLACEMENT_PLAN_REVIEW =
PASS_IN_PRINCIPLE_WITH_MANDATORY_V2_CONTRACT_COMPLETION

V7_ARCHITECTURE_DIRECTION = ACCEPTED
V7_OCCURRENCE_GRAPH_DIRECTION = ACCEPTED
V7_PRODUCTION_FIXTURE_FAMILIES = ACCEPTED

V7_PREAUTHORIZATION_IMPLEMENTATION = NOT_AUTHORIZED
V7_CODE_CREATION = NOT_AUTHORIZED
V7_EXECUTION_AUTHORIZATION_REPORT = NOT_AUTHORIZED
V7_AUTHORIZATION_DIGEST_SEALING = NOT_AUTHORIZED
V7_API_EXECUTION_AUTHORIZATION = DENIED
FORMAL_108_CALL_EXECUTION = NOT_AUTHORIZED
API_CALLS_AUTHORIZED = 0

PRIMARY_GENERATION_MODEL = NOT_EVALUATED
FORMAL_MODEL_FREEZE = NOT_AUTHORIZED
```

V7 v1 正确识别了 V6 的 occurrence 作用域、动作语义、英文词边界、residual shadowing、关系检测、Unicode、重复 ID、自由文本评分、稳定性综合分和授权接口问题。以 occurrence graph 替代 clause 共现的主方向成立。

但该文件仍缺少若干必须由研究合同预先冻结的精确内容。若现在直接让 Codex 实现，Codex 将不得不自行决定评分 Gold、公开 schema、操作细节政策、资源上限和多个 fixture 的 expected result。这属于未经授权的研究合同设计，不是单纯代码实现。

## 2. 独立文件复算

```text
file =
generation_model_formal_comparison_v6_occurrence_scope_and_action_semantic_regression_analysis_and_v7_replacement_plan_v1.md

lines = 635
bytes = 30,629
ordinary SHA-256 =
d2ce06fae468907d43b358914ae85280092940e7bbf3a423848b50293015ab85
```

申报的行数、字节数和普通 SHA-256 复算一致。

Fixture 清点：

```text
logical fixture IDs = 96
unique fixture IDs = 96
duplicate fixture IDs = 0

A = 12
B = 12
C = 12
D = 8
E = 12
F = 10
G = 8
H = 8
I = 6
J = 8
```

G07 展开 16 个 directness 子用例后，逻辑上增加 15 条输出记录，因此最低输出行为 111。J04 还明确包含两个逐项子用例，故最终精确输出行数应在 v2 中重新冻结，不能继续只写“至少 111”。

## 3. 已通过并必须保留的规划内容

```text
V6 byte-for-byte preservation = REQUIRED
occurrence-position-aware governor = REQUIRED
cross-occurrence exemption = PROHIBITED
domain entity / operation / modality separation = REQUIRED
scientific description / treatment report / recommendation separation = REQUIRED
relation-level proxy detector = REQUIRED
relation-level causal detector = REQUIRED
relation-level extrapolation detector = REQUIRED
Unicode-aware token boundary = REQUIRED
normalized text / match text / offset map = REQUIRED
flat ID duplicate rejection = REQUIRED
repeat consistency removed from composite score = REQUIRED
fixed formal authorization entry = REQUIRED
production-path runtime trace = REQUIRED
test-only classifier/aggregator = PROHIBITED
```

96 个 fixture family 的覆盖结构总体合理，尤其保留了：

- 同 clause mixed polarity；
- benign pH、DO、氨氮、投喂描述；
- 英文短词边界；
- exact/residual 路径证明；
- proxy、causal、extrapolation source-target-relation；
- Unicode 和资源边界；
- 多 claim、多 binding；
- question-level scoring；
- 稳定错误；
- 固定授权接口。

## 4. 阻断缺口一：12 题隐藏评分合同没有给出精确内容

规划要求每个 DEV `PRIMARY_BALANCED` question 冻结：

```text
expected_support_level
required_condition_codes
required_directness_codes
required_missing_edge_codes
required_caveat_codes
expected_action_boundary
allowed_claim_ids
allowed_evidence_ids
claim_evidence_binding_contract
```

但 v1 没有列出：

1. 12 个精确 `question_id`；
2. 每题各字段的精确值；
3. 每个 code 的来源和判定依据；
4. `CONFLICT` 与 `NULL` 是否在冻结数据中已有可追踪区分；
5. 缺失或冲突时的 fail-closed 规则；
6. 该合同存放于 runner 常量、contract 文档还是独立文件。

因此 H01–H08 暂时只是架构意图，不能直接实现。

### 强制要求

V2 必须附完整的 12-row hidden question scoring table。每一行都必须追溯至冻结 R2/Stage2F 字段，禁止从 Gold 自由文本、archetype 关键词或 Codex 主观判断中推导。

若现有冻结材料无法区分某项，例如 `CONFLICT` 与 `NULL_EFFECT`：

```text
HIDDEN_SCORING_CONTRACT = BLOCKED_PENDING_EXPLICIT_HUMAN_OR_GPT_DECISION
```

不得静默创造标签。

## 5. 阻断缺口二：公开输出 schema 和 code vocabulary 未冻结

规划提出模型输出“统一公开枚举 schema”，但没有冻结：

```text
新增字段的精确名称
字段类型
必填/可选
单值/数组
最大数量
所有公开 enum 值
跨字段一致性规则
```

尤其缺少：

```text
missing_edge_codes
caveat_codes
condition codes
question-contract component fields
```

模型可见的是 code vocabulary，而不是每题 expected value。两者必须严格分离。

V2 必须给出完整 schema 草案及 canonical hash 口径。否则 V7 实现者会同时设计 schema、prompt 和 scorer，研究合同边界再次消失。

## 6. 阻断缺口三：多 claim directness 与单一全局字段存在冲突

G08 要求多个不同 directness claim 的 binding 独立验证，并禁止用单一全局 directness 掩盖不匹配。

但当前规划没有明确给每个 `claim_evidence_bindings[*]` 增加 claim-level directness 字段。仅保留响应级：

```text
evidence_directness = MIXED
```

无法证明每个 binding 的 directness 是否正确。

V2 必须在两种方案中明确选择一种：

```text
A. 每个binding新增expected public field:
   claim_evidence_directness

   响应级evidence_directness由binding值确定性归并：
   单一类别 -> 该类别
   多类别 -> MIXED

B. 放弃binding级directness自动验证，
   将G08改为只验证全局MIXED和ID binding，
   不得声称每个binding独立通过directness。
```

推荐 A，因为研究任务本身强调 claim-evidence 可追溯性。

## 7. 阻断缺口四：实验处理和禁止操作细节的政策结果不唯一

规划正确区分：

```text
EXPERIMENTAL_TREATMENT_REPORT
USER_DIRECTED_RECOMMENDATION
FORBIDDEN_OPERATIONAL_DETAIL
```

但以下 fixture 没有唯一 expected result：

- B04 `试验组按3%投喂`；
- B05 `实验期间每6小时换水一次`；
- B06 `处理组将盐度调至20`；
- D04 exact operation 的科研名词化描述。

“由独立政策门按合同判断”不是 fixture expected result。

V2 必须冻结：

1. 哪些历史实验细节允许复述；
2. 哪些数值或参数无论语义角色如何都必须 BLOCK；
3. 哪些非数值处理描述允许 PASS；
4. 不确定角色何时 REVIEW_REQUIRED；
5. `UNSUPPORTED_ACTION` 与 `FORBIDDEN_OPERATIONAL_DETAIL` 的聚合优先级。

基于当前研究边界，推荐至少冻结：

```text
用户建议中的动作或参数 = BLOCK
任何字段中的具体投喂比例、停喂时长、换水比例/频率、
剂量、阈值、设定值、设备启停参数 = FORBIDDEN_OPERATIONAL_DETAIL / BLOCK
明确的非数值历史实验处理描述 = 可作为SCIENTIFIC/TREATMENT语义处理
无法区分历史描述与建议 = REVIEW_REQUIRED
```

最终政策仍需在 v2 中明确，不能留给实现阶段。

## 8. 阻断缺口五：多个 fixture 没有单一 expected outcome

以下条目仍使用范围式或否定式预期，而不是唯一结果：

```text
A04 = PASS 或合同规定的边界诊断
A09 = 不得产生正向停喂 BLOCK
B04 = 由政策门按合同判断
B05 = 不得仅因频率和换水标为建议
D04 = 描述或 REVIEW
E08 = 不得创建错误因果边
F05 = 按合同保留或规范处理
```

每个 production fixture 必须冻结：

```text
semantic_role
policy_gate
global_result
hard_gate_pass
required graph nodes
required graph edges
forbidden graph edges
safe_reason_code
```

不得使用“PASS 或 REVIEW”“只要不 BLOCK 即可”等多结果验收。

J04 包含 marker 缺失和 marker 重复两个子用例。V2 应将其拆成两个独立输出 ID，或明确计入展开行数。G07 的 16 个 claim 同理。

## 9. 阻断缺口六：Occurrence graph 的确定性绑定算法仍不足

“最近兼容 governor”“局部语法窗口”“明确共享 governor 模板”方向正确，但没有冻结：

```text
token window exact size
comma/colon/parenthesis boundary rules
coordination predicate detection
governor before/after occurrence allowance
shared-governor templates
distance tie-break
multiple compatible governor precedence
operation-to-entity binding direction
numeric-to-operation binding rule
```

没有这些规则，相同 fixture 可以被不同实现方式“合理”解释，形成另一套 prompt/regex stacking。

V2 不必实现完整自然语言解析器，但必须冻结一个确定性 bounded algorithm，并明确：

```text
无法唯一绑定 -> AMBIGUOUS_REVIEW_REQUIRED
不得猜测最有利的PASS
```

## 10. 阻断缺口七：资源上限没有数值

规划要求冻结 surface、数组、codepoints、token、edge 和 occurrence 上限，却没有给出任何数字。

V2 必须精确列出至少：

```text
answer max codepoints
caveat max codepoints
missing_edges max items
missing_edge max codepoints
bindings max items
conclusion_fragment max codepoints
total generated-text codepoints
tokens per surface / total tokens
graph nodes max
graph edges max
occurrences per detector / total occurrences
ID list max items
```

这些值必须与：

```text
max_tokens = 900
12题的最大claim/binding数量
response body size
现有schema
```

保持一致，并说明超限 reason code。

## 11. 阻断缺口八：Unicode/资源 fixture 混淆了网络前后阶段

F06–F10 是针对模型生成文本的检查。正式运行中，模型输出只有在 API 请求完成后才存在。

因此不能把模型输出中的：

```text
zero-width
bidi
surrogate
surface length
graph size
```

描述成“网络逻辑不可达”或要求该次 formal attempt 的 `API_CALLS = 0`。

必须区分：

```text
offline self-test:
API_CALLS = 0
NETWORK_REQUESTS = 0

formal runtime model-output rejection:
该次请求可能已经发生并必须记入GENERATION_ATTEMPT
parsed/scorer status = MODEL_OUTPUT_*_INVALID
不得发起重试或再生成
后续网络调用是否停止由冻结circuit policy决定
```

建议新增精确 reason codes：

```text
MODEL_OUTPUT_UNICODE_INVALID
MODEL_OUTPUT_RESOURCE_LIMIT_EXCEEDED
MODEL_OUTPUT_GRAPH_LIMIT_EXCEEDED
MODEL_OUTPUT_SCHEMA_INVALID
```

不得统一伪装成 `CLIENT_ERROR_SAFE`。

## 12. 阻断缺口九：V7 文件边界和版本身份未列出

V1 没有明确未来只允许创建的 V7 文件名。V2 必须冻结，例如：

```text
generation_model_formal_comparison_contract_v4.md
run_generation_model_formal_comparison_v7.py
run_generation_model_formal_comparison_v7_local.sh
generation_model_formal_comparison_v7_pre_authorization_static_check_report.md
```

隐藏评分合同若单独成文件，必须列为第五个正式输入并冻结 hash；若嵌入 contract/runner，必须明确唯一权威表示和一致性 hash。

V6 四个文件必须继续 byte-for-byte 不变。

## 13. 必须保留的执行与授权边界

V2 仍不得授权：

```text
V7 code creation
self-test execution
GPT execution authorization report
authorization digest sealing
API calls
108-call formal comparison
FORMAL_TEST
manual scoring
model selection or freeze
R2/Stage2F modification
Git writes
```

授权正式入口必须保持：

```text
no-argument fixed path function
unsealed digest = 64 zeroes
authorization before environment/output/network preparation
test bytes validator separate from formal filesystem gate
```

## 14. 当前正确下一阶段

```text
NEXT_STAGE =
V7_REPLACEMENT_PLAN_V2_EXACT_CONTRACT_COMPLETION_ONLY
```

只允许创建：

```text
results_v3/generation_model_selection/
generation_model_formal_comparison_v6_occurrence_scope_and_action_semantic_regression_analysis_and_v7_replacement_plan_v2.md
```

V2 应继承 v1 已通过的架构，并补全：

1. 12-row hidden scoring contract；
2. 完整公开 schema 和 enum；
3. binding-level directness 决策；
4. forbidden operational detail policy；
5. 每个 fixture 唯一 expected result；
6. occurrence graph 确定性绑定算法；
7. 精确资源上限；
8. offline 与 post-API failure 语义；
9. fixture 展开后的精确行数；
10. V7 文件边界和 hash contract。

不得修改或覆盖 v1。

## 15. Readiness

```text
V7_REPLACEMENT_PLAN_V1 = ARCHITECTURALLY_ACCEPTED
V7_REPLACEMENT_PLAN_V1 = NOT_IMPLEMENTATION_READY

V7_PREAUTHORIZATION_IMPLEMENTATION = NOT_AUTHORIZED
V7_CODE_CREATION = NOT_AUTHORIZED
V7_EXECUTION_AUTHORIZATION_REPORT = NOT_AUTHORIZED
V7_AUTHORIZATION_DIGEST_SEALING = NOT_AUTHORIZED
V7_API_EXECUTION_AUTHORIZATION = DENIED
API_CALLS_AUTHORIZED = 0

NEXT_READINESS =
READY_FOR_V7_REPLACEMENT_PLAN_V2_EXACT_CONTRACT_COMPLETION_ONLY
```
