# GPT 独立 Minimal Successor 实现与离线一致性审查报告 v1

## 1. 审查结论

```text
GPT_INDEPENDENT_MINIMAL_SUCCESSOR_IMPLEMENTATION_REVIEW =
FAIL_WITH_MANDATORY_BOUNDED_SUCCESSOR_CORRECTION

ARCHITECTURE_DIRECTION = PASS
FILE_INTEGRITY = PASS
PYTHON_STATIC_SYNTAX = PASS
DECLARED_24_ROW_CONFORMANCE_REPRODUCIBLE = PASS
UNSEALED_AUTHORIZATION_FAIL_CLOSED = PASS
NO_PROVIDER_OR_NETWORK_IMPLEMENTATION = PASS

HIDDEN_SCORING_MECHANICAL_PROJECTION = FAIL
MODEL_VISIBLE_PAYLOAD_EQUIVALENCE = FAIL
AMBIGUITY_ROUTER_BOUNDARY_EXACTNESS = FAIL
GENERATION_RECORD_SCHEMA_CONTRACT = FAIL
UNICODE_ISOLATED_MARK_REJECTION = FAIL
PACKAGE_MATERIAL_HASH_BINDING = FAIL
PRODUCTION_PATH_EQUIVALENCE_CLAIM = PARTIAL_ONLY

API_EXECUTION = DENIED
FORMAL_108_CALL_EXECUTION = NOT_AUTHORIZED
AUTHORIZATION_DIGEST_SEALING = NOT_AUTHORIZED
MANUAL_SCORING = NOT_AUTHORIZED
MODEL_RANKING_SELECTION_OR_FREEZE = NOT_AUTHORIZED
```

最小 successor 的总体架构方向正确，且固定 24 条 conformance 可以复现。但当前实现仍有数个局部、确定性的绑定缺口，其中 hidden scoring projection 重复了此前 V7 已明确否决的“校验部分 ID 后返回内嵌 expected rows”问题。当前不能进入 authorization preparation。

这些问题不要求恢复复杂 occurrence graph，也不要求架构重设计；可以在现有隔离 successor v1 内进行一次有界实现修正。

## 2. 审查对象与文件复算

### Contract

```text
file =
generation_model_formal_comparison_minimal_successor_contract_v1.md

lines = 54
bytes = 2,793
SHA-256 =
dc3f945ff37a12053e632636b0dd12bf8ff8a9c0b5bf3c543c6878c242aafc68
```

### Policy

```text
file =
generation_model_formal_comparison_minimal_successor_policy_v1.json

lines = 50
bytes = 4,827
SHA-256 =
a475325e537013e5247e020fabe31283971db97acea77c9968c66d9ee19f76eb
```

### Conformance cases

```text
file =
generation_model_formal_comparison_minimal_successor_conformance_cases_v1.jsonl

lines = 24
bytes = 41,180
SHA-256 =
46d2578ed928fc6f8416c40fdae7fc8c33d4c523db931e7d3b3abac3046ccfa2
```

### Runner

```text
file =
run_generation_model_formal_comparison_minimal_successor_v1.py

lines = 407
bytes = 36,190
SHA-256 =
08d01ac2e3e60fe8ec6eed38536a518a00b1932147b037bc9f0db60dd23099cf
```

### Offline report

```text
file =
generation_model_formal_comparison_minimal_successor_offline_conformance_report_v1.md

lines = 117
bytes = 5,280
SHA-256 =
f050bd8f85341051b21bd31287c0289f6e2e6810da38678e15824a8d02b2dcff
```

JSON、JSONL 和 Python AST 均可解析；24 个 `case_id` 唯一。

## 3. 独立执行结果

上传材料未包含用户本机四个冻结 TSV。审查使用 runner 内嵌的 12-question/16-binding identity 机械构造受控 TSV 形状，并仅在审查进程中替换临时路径及对应实际 SHA-256；production functions、policy、24 cases 和 conformance runner 未修改。

复现结果：

```text
EXACT_CONFORMANCE_ROWS = 24
CONFORMANCE_PASS = 24/24
AUTHORIZATION_NEGATIVE_TESTS = PASS
RECORD_HASH_CHAIN_TESTS = PASS
PRODUCTION_PATH_EQUIVALENCE = PASS
API_CALLS = 0
NETWORK_REQUESTS = 0
FORMAL_COMPARISON_CALLS = 0
```

正常无参数入口：

```text
EXIT_STATUS = 2
FAILED_CLOSED
SAFE_REASON_CODE = AUTHORIZATION_DIGEST_UNSEALED
API_CALLS = 0
NETWORK_REQUESTS = 0
FORMAL_COMPARISON_CALLS = 0
```

因此固定测试申报可复现，但以下扩大结构检查未通过。

## 4. P0：Hidden scoring 仍不是机械上游投影

`project_hidden_contract()`：

1. 校验四个冻结文件 SHA-256；
2. 选择 12 个 DEV/PRIMARY_BALANCED question rows；
3. 校验 claim/evidence/transaction IDs 与 Stage2F binding；
4. 最后直接返回内嵌常量 `HIDDEN_ROWS`。

它没有从 R2 字段机械生成并比较：

```text
expected_support_level
required_condition_codes
required_missing_edge_codes
required_caveat_codes
allowed_optional_caveat_codes
prohibited_or_incompatible_caveat_codes
expected_action_boundary
```

### 独立 mutation test

只修改内嵌第一行：

```text
expected_support_level =
PARTIALLY_SUPPORTED_DIRECTIONAL_RESULT
→ INSUFFICIENT
```

冻结 TSV 不变。

实际：

```text
project_hidden_contract()
→ 返回 INSUFFICIENT
→ 未触发 HIDDEN_SCORING_CONTRACT_PROJECTION_MISMATCH
```

这证明 expected categorical contract 仍由代码内嵌答案定义，而不是由冻结上游机械重建。

### 必须修正

从 R2 的冻结 categorical/ID 字段和 Stage2F binding 机械生成独立 `projected_rows`，再与内嵌 rows 做 ordered exact compare。任何单字段 mutation 必须 fail closed。

## 5. P0：Model-visible payload 已改变冻结输入语义

当前 payload 的 `output_schema` 仅为：

```json
{
  "required_fields": 12,
  "additional_properties": false
}
```

它没有包含完整 12-field JSON schema、类型、枚举、binding 子结构和资源约束。

当前 `formal_evidence_transactions` 也没有保留 V7 已冻结的：

```text
applicability_conditions
```

例如 species、culture system、water-quality factors、outcome、feeding measurement level、evidence directness 与 causal isolation。

这意味着 successor 若直接接入正式生成路径，会改变模型看到的输入和 schema，不再只是替换 scorer。

### 必须修正

模型可见 payload 必须与冻结正式比较合同保持等价：

```text
formal_evidence_transactions
  + complete applicability_conditions
  + DIRECT_RESULT/METHOD_BOUNDARY evidence
complete public output_schema
question_visible_input
```

successor 只能改变自动评分策略，不能静默改变模型输入。

## 6. P0：Ambiguity router 使用 substring，而非 token/boundary exact

policy 声称闭合风险信号，架构审查要求 token/boundary exact。实际代码使用：

```python
item["literal"] in unit
```

这会把普通词内部字符识别为 governor 或 coordination。

### 独立结果

```text
响应换水率变化。
→ REVIEW_REQUIRED
```

其中单字“应”来自“响应”。

```text
适应性换水研究。
→ REVIEW_REQUIRED
```

其中“应”来自“适应”。

```text
并联增氧设备已测量。
→ REVIEW_REQUIRED
```

其中“并”来自“并联”。

```text
和平条件下测量。
→ REVIEW_REQUIRED
```

其中“和”来自“和平”。

这些不会产生错误 PASS，但会系统性增加 false REVIEW，并可能因不同模型措辞偏好扭曲候选比较。

### 必须修正

风险信号必须定义并执行明确的边界策略：

- 多字符固定词使用完整 lexeme；
- 单字 governor/coordination 只能在冻结允许边界出现；
- 禁止从“响应、适应、相应、并联、和平、饱和”等普通词内部命中；
- router 仍只能输出 `REVIEW_REQUIRED`。

不得恢复最近距离、attachment priority 或开放分词推断。

## 7. P0：Generation record builder 没有闭合 schema

当前：

```python
build_generation_attempt_record(base, previous_hash)
```

接受任意字典，只附加两个 hash 字段。

独立测试：

```python
record_a = build_generation_attempt_record({"x": 1}, "GENESIS")
record_b = build_generation_attempt_record({"y": 2}, record_a["record_hash"])
validate_record_chain([record_a, record_b])
```

实际：

```text
True
```

因此 `RECORD_HASH_CHAIN_TESTS = PASS` 只证明任意字典可以形成哈希链，不能证明完整 production `GENERATION_ATTEMPT` schema。

### 必须修正

冻结完整 required field set 和字段类型，至少包含：

```text
record_type
run_id
schedule_index
model_id
question_id
repeat_index
input/prompt/schema/parameter hashes
start/end/latency
usage/cost
HTTP/API/output status
safe reason
parsed response or controlled placeholder
automatic gate result
previous_record_hash
record_hash
```

builder 必须拒绝缺字段、未知字段和错误类型；self-test 与 future formal diagnostic 必须共用该 builder。

## 8. P1：Unicode isolated combining mark 拒绝不完整

当前只拒绝 normalized text 开头的 combining mark。

独立输入：

```text
"A " + U+0301
"A。" + U+0301
```

实际均被接受。

必须拒绝任何没有合法前置 letter/number/mark base 的 isolated mark，而不仅是字符串第一个 codepoint。

Whole-string NFKC 和 noncharacter 拒绝本身已保留，应在此基础上做局部修正。

## 9. P1：Policy/cases/runner 未形成版本化材料绑定

contract 没有冻结：

```text
RUNNER_SHA256
POLICY_SHA256
CONFORMANCE_CASES_SHA256
```

runner 也没有 expected policy/cases digest。

因此 policy 与 cases 可以同时修改后继续得到 24/24，而 contract 无法识别版本漂移。

### 必须修正

建立最小 package manifest 或在 contract/runner 中双向绑定：

```text
runner canonical review hash
policy exact hash
conformance cases exact hash
contract canonical hash
expected row count = 24 or corrected exact count
```

hash 只能证明材料身份，不能代替语义审查；但材料身份必须可重算。

## 10. P1：Production-path equivalence 结论过强

当前 `future_formal_diagnostic()` 确实调用同一 `evaluate()` 和 `build_generation_attempt_record()`，这是有效收益。

但 conformance 只对第一个 case 检查：

```text
function name equality
gate_result equality
```

并且尚不存在正式 scheduler/provider record path。

因此当前最多可称为：

```text
SHARED_CORE_FUNCTION_IDENTITY = PASS
```

不能称完整 future formal production path 已等价。

修正后应验证：

- 全部 conformance dispositions 经同一 evaluator；
- 完整 record schema 经同一 builder；
- future formal adapter 消费同一 gate result object；
- 不存在第二套 summary/diagnostic aggregation。

当前阶段仍不需要实现 provider/network。

## 11. 已通过并必须保护的收益

```text
isolated successor directory
no V7/V6/R2/Stage2F modification
closed 12-field output validation
formal ID and binding validation
16-row directness mapping
exact BLOCK precedes ambiguity
deterministic terminal-punctuation unit split
no coordination-based semantic splitting
seven narrow full-unit BLOCK templates
ambiguity routes to REVIEW_REQUIRED
whole-string NFKC
invalid controls/noncharacters rejection
unsealed authorization fail-closed
no provider/network implementation
retry=0
regeneration=0
24 complete JSONL cases with unique IDs
```

修正不得恢复 V7 occurrence graph、nearest governor、residual operation extractor、open ontology 或复杂 pair inference。

## 12. 当前正确下一阶段

```text
NEXT_STAGE =
MINIMAL_SUCCESSOR_V1_BOUNDED_IMPLEMENTATION_CORRECTION
_AND_TARGETED_CONFORMANCE_ONLY
```

这是局部实现绑定修正，不是架构重设计。

建议仅允许修改现有隔离目录中的：

```text
generation_model_formal_comparison_minimal_successor_contract_v1.md
generation_model_formal_comparison_minimal_successor_policy_v1.json
generation_model_formal_comparison_minimal_successor_conformance_cases_v1.jsonl
run_generation_model_formal_comparison_minimal_successor_v1.py
```

原 offline report 保留为历史记录，不覆盖。只新增一个 bounded-correction report。

测试只增加少量模块级 mutation/boundary cases，不扩展开放语义 fixture。必须覆盖：

```text
embedded hidden categorical mutation -> projection mismatch
full model-visible schema/applicability payload equality
响应/适应/相应/并联/和平 substring false-review guard
incomplete/unknown-field generation record rejection
isolated combining mark rejection
policy/cases digest mismatch
exact BLOCK + other-unit ambiguity remains BLOCK
```

## 13. 严格禁止

```text
no API/network
no authorization digest sealing
no formal 108-call comparison
no FORMAL_TEST
no manual scoring
no model ranking/selection/freeze
no V7/V6/R2/Stage2F modification
no second architecture redesign
no occurrence graph
no open ontology
no natural-language fixture stacking
```

## 14. Readiness

```text
MINIMAL_SUCCESSOR_ARCHITECTURE = ACCEPTED
MINIMAL_SUCCESSOR_V1_IMPLEMENTATION = NOT_ACCEPTED_YET
FIXED_24_ROW_CONFORMANCE = PASS
GPT_EXPANDED_IMPLEMENTATION_REVIEW = FAIL

API_EXECUTION = DENIED
API_CALLS_AUTHORIZED = 0

NEXT_READINESS =
READY_FOR_USER_CONFIRMATION_OF_MINIMAL_SUCCESSOR_V1_BOUNDED_CORRECTION_SCOPE_ONLY
```
