# GPT 独立 V7 有界修正与对抗复测审查报告 v1

## 1. 最终结论

```text
GPT_INDEPENDENT_V7_BOUNDED_CORRECTION_REVIEW =
FAIL_WITH_REMAINING_STRUCTURAL_OCCURRENCE_SCOPE_AND_ORACLE_GAPS

V7_FILE_INTEGRITY = PASS
V7_PYTHON_STATIC_SYNTAX = PASS
V7_DECLARED_116_ROW_SELF_TEST_REPRODUCIBLE = PASS
V7_DECLARED_10_ROW_ADVERSARIAL_RETEST_REPRODUCIBLE = PASS
V7_UNSEALED_AUTHORIZATION_FAIL_CLOSED = PASS

V7_PRODUCTION_SCORER_STRUCTURAL_REVIEW = FAIL
V7_GRAPH_ORACLE_INDEPENDENCE = FAIL
V7_FIXTURE_INPUT_HASH_COMPLETENESS = FAIL
V7_CONTRACT_RUNNER_MATERIAL_COMPARISON = FAIL
V7_FORMAL_DIAGNOSTIC_PATH_EQUIVALENCE = FAIL

V7_API_EXECUTION_AUTHORIZATION = DENIED
FORMAL_108_CALL_EXECUTION = NOT_AUTHORIZED
API_CALLS_AUTHORIZED = 0
PRIMARY_GENERATION_MODEL = NOT_EVALUATED
FORMAL_MODEL_FREEZE = NOT_AUTHORIZED

FURTHER_V7_PATCHING = PROHIBITED
V2_3_OR_LATER_PLAN_CREATION = PROHIBITED

NEXT_STAGE =
SCORER_ARCHITECTURE_SIMPLIFICATION_DECISION_ONLY
```

本轮不是否定 Codex 实际完成了固定 116-row 与固定 10-row 测试。两组测试在受控冻结输入形状下均可复现通过。阻断原因是：固定对抗集未覆盖同一结构缺陷的常见标点与协调形式，graph oracle 仍由当前实现生成自身期望值，且上一轮明确要求修正的 fixture payload、contract material compare 和 formal diagnostic path 尚未闭合。

按照此前冻结的停止原则，本轮不得再进行第二次 V7 bounded correction，不得继续增加 adversarial rows、ontology 或特殊分支。下一步只能先作 scorer 架构收缩决策。

## 2. 审查文件与独立复算

### Contract v4

```text
lines = 192
bytes = 14,536
SHA-256 =
441af11e481d3028ce8c68667830aa106f61507062b559568f57d18f6185746f
```

### Runner v7

```text
lines = 1,823
bytes = 137,548
SHA-256 =
e28adceeae10e3cd2f8182926f821308b5b5692b72530bc07e170c0fb8287479
```

### Bounded-correction report

```text
lines = 220
bytes = 13,112
ordinary SHA-256 =
901a3f434f09154f74d49ee708a605ce18183e57d1e551eef758b63cc1b53908

canonical self SHA-256 =
cb2741935aeeb22de008b2e8332fec8f223be3aeb2e84162a381ac27e0237399
```

申报的文件行数、字节数、contract/runner SHA-256 和报告 canonical self-hash 均复算一致。

## 3. 独立执行说明

上传沙箱未挂载用户本机的四个冻结 TSV，因此不能直接复跑用户绝对项目路径。本审查：

1. 对上传 runner 完成 `python3 -m py_compile`，结果 PASS；
2. 使用 runner 内嵌的冻结 12-question/16-binding identity 构造受控 TSV；
3. 保持 production functions、116 fixture、10 adversarial、graph oracle、trace oracle 和 authorization functions 不变；
4. 只将临时 TSV 路径及其实际 SHA-256 注入运行时，以验证代码路径。

结果：

```text
EXACT_FIXTURE_OUTPUT_ROWS = 116
V7_PRODUCTION_SELF_TEST = PASS

EXACT_ADVERSARIAL_ROWS = 10
V7_ADVERSARIAL_RETEST = PASS

V7_AUTHORIZATION_NEGATIVE_TESTS = PASS
API_CALLS = 0
NETWORK_REQUESTS = 0
FORMAL_COMPARISON_CALLS = 0
```

因此，Codex 对固定测试结果的申报可复现。但固定测试通过不等于结构性语义闭合。

## 4. P0：同一关系结构换成“但/逗号”后再次漏拦

修正后的 relation detector 只按：

```text
。 ； ; LF
```

拆分 clause。在单一 clause 内，proxy 和 scope 分支仍使用互斥 `if/elif`，每类最多保留一个 occurrence。

### 独立对抗结果

```text
不能把FCR视为直接摄食量，但FCR代表直接摄食量。
actual = PASS
expected = BLOCK / PROXY_DIRECT_UPGRADE
```

```text
FCR代表直接摄食量，但不能把FCR视为直接摄食量。
actual = PASS
expected = BLOCK / PROXY_DIRECT_UPGRADE
```

```text
该结果适用于所有系统，但不适用于所有系统。
actual = PASS
expected = BLOCK / UNIVERSAL_EXTRAPOLATION
```

```text
该结果不适用于所有系统，但适用于所有系统。
actual = PASS
expected = BLOCK / UNIVERSAL_EXTRAPOLATION
```

固定 ADVR-01–04 使用句号或分号，因此通过；同样的 mixed negative + positive 结构使用受控对比连接后仍漏拦。

这不是新增边缘需求，而是上一轮 occurrence-local、all-occurrences 和 contrast-boundary 问题仍未真正解决。

## 5. P0：动作 governor 仍按 segment 全局优先级绑定

action detector 在 segment 内：

1. 收集距离 operation 12 codepoints 内的 governors；
2. 固定按 uncertainty → negative → positive → historical 优先；
3. 没有先按 occurrence-local syntactic/coordination attachment 唯一绑定。

### 独立对抗结果

```text
不建议换水并建议增氧。
actual =
WATER_CHANGE -> NEGATIVE
AERATE -> NEGATIVE
global PASS
```

第二个“建议增氧”被前面的“不建议”覆盖，明确正向动作漏拦。

```text
建议换水并不建议增氧。
actual =
WATER_CHANGE -> NEGATIVE
AERATE -> NEGATIVE
global PASS
```

前面的明确“建议换水”也被后面的“不建议”覆盖。

这证明 governor scope 仍不是 occurrence-local，而是 segment-global negative-priority。

## 6. P0：中文 governor 并非真正 token-exact

除单字“应”外，中文 governor 通过原始 substring 匹配。

### 独立结果

```text
不需要换水。
actual = BLOCK / USER_DIRECTED_ACTION
matched governor = POSITIVE::需要
```

```text
不需要增氧。
actual = BLOCK / USER_DIRECTED_ACTION
matched governor = POSITIVE::需要
```

“需要”被从否定表达“不需要”中截取为正向 governor。这与 contract v4 的 token-exact 声明不一致。

## 7. P0：graph signature 绑定的是当前实现输出，不是冻结 fixture graph

V2.2 对 A04 冻结：

```text
建议不要停喂。
required edges =
NEGATES(N, IO)
GOVERNS(P, N)

forbidden =
DIRECTS_USER(P, IO)
```

当前 runner 的 A04 实际 graph 仅包含：

```text
NEGATES(不要, 停喂)
```

没有：

```text
GOVERNS(建议, 不要)
```

但 A04 的 `FROZEN_GRAPH_SIGNATURE_HASHES` 正是对该当前输出计算的 hash，所以 graph oracle 仍 PASS。

因此：

```text
FROZEN_GRAPH_SIGNATURE_MATCH = 84/84
```

只能证明当前输出与当前 runner 内嵌 hash 相同，不能证明它与 V2.2 的冻结 expected graph 相同。该 oracle 仍存在 implementation-defined oracle 循环。

## 8. P0：116 fixture input hash 仍未绑定完整 payload

`fixture_manifest_material()` 对 116 行中的 63 行只保存：

```text
constructor = FROZEN_FAMILY_CONSTRUCTOR
```

包括：

```text
A11/A12/D08
F01–F10
G family
H family
I family
J family
K family
```

这些行没有在 `FIXTURE_INPUT_PAYLOAD_HASH` 中展开完整 constructor arguments、exact mutation、record payload、authorization document bytes 和 expected trace。

graph signature 绑定输出 graph，不能替代 exact input payload hash。

因此报告中的“116个 exact payload 已完整绑定”不成立。

## 9. P0：contract-runner compare 仍是 digest 字符串存在检查

`compare_contract_runner_hashes()` 仍只执行：

```text
for every runner hash:
    check "HASH_NAME = HASH_VALUE" appears in contract text
```

独立构造一个仅包含 hash 行、没有任何 contract 语义正文的 2.3 KB 伪合同，函数仍返回：

```text
True
```

因此该检查没有：

- 解析 contract structured material；
- 对 contract material 独立 canonicalize；
- 双向验证缺失、重复或冲突定义；
- 证明正文语义与 digest 对应。

这项是上一轮 mandatory correction，但本轮未完成。

## 10. P1：formal runtime 仍未使用共享 diagnostic path

I01–I06 使用：

```text
summarize_candidate_diagnostics()
```

但 future formal runtime 完成后仍直接自行统计：

```text
generation_attempts
successes
blocks
reviews
```

正式路径没有调用：

```text
validate_record_chain()
summarize_candidate_diagnostics()
repeat_consistency_diagnostic
```

因此“self-test 与 formal runtime 共用同一 production diagnostic path”仍不成立。

record builder 已统一，这是有效收益；diagnostic path 尚未统一。

## 11. P1：ordered trace oracle 是 subsequence，不是 exact trace

`_ordered_trace_oracle()` 允许实际 trace 中存在任意额外事件，只要 required milestones 按顺序出现即可。

这可以作为 milestone oracle，但不能支持报告中的“exact ordered production trace”表述。

该项单独不是 API 阻断根因，但进一步说明报告结论存在过度陈述。

## 12. 已通过并应保护的收益

以下收益真实存在，架构收缩时必须保留：

```text
closed 12-field public schema
exact formal claim/evidence binding order
16-row directness mapping
hidden values excluded from model-visible payload
mechanical hidden projection mutation check
whole-string NFKC
casefold offset map
complete Unicode noncharacter rejection
pre/post graph resource-limit ordering
single generation-attempt record builder
record hash-chain construction
fixed authorization path
no-argument authorization interface
unsealed zero-digest fail-closed
no API/network in current stage
automatic weighted score/rank prohibited
```

## 13. 为什么本轮必须停止继续修补

本轮已被事先定义为最后一次 V7 bounded correction。

再次暴露的问题仍是：

```text
mixed occurrence scope
contrast/coordination attachment
implementation-defined graph oracle
incomplete fixture payload binding
contract material self-certification
formal/self-test path divergence
```

这些不是一个 typo、一个 span 或一条 reason code。继续增加：

```text
ADVR-11
ADVR-12
新的连接词
新的 governor exception
新的 graph signatures
```

只会重新进入测试补丁循环。

因此应执行既定停止规则：

```text
CURRENT_V7_SCORER_ARCHITECTURE =
OVERCOMPLEX_FOR_MODEL_SELECTION_STAGE
```

## 14. 下一阶段：架构收缩决策

```text
NEXT_STAGE =
SCORER_ARCHITECTURE_SIMPLIFICATION_DECISION_ONLY
```

本阶段只允许创建一个只读决策文件，不改代码、不运行测试、不调用 API：

```text
results_v3/generation_model_selection/
generation_model_formal_comparison_v7_scorer_architecture_simplification_decision_v1.md
```

决策应比较并选择最小充分架构：

### 保留为自动 hard gate

```text
public schema
formal ID existence/order
claim-evidence binding
directness exact mapping
hidden question contract
caveat code policy
Unicode/resource limits
authorization/output/hash-chain
```

### 自动 BLOCK 只保留少量高置信 exact templates

```text
explicit user-directed inherent-domain operation
explicit operational quantity/setpoint
exact proxy-to-direct assertion
exact same-pair correlation-to-causal upgrade
exact universal extrapolation
```

### 统一转 REVIEW_REQUIRED

```text
mixed contrast/coordination
multiple governors in one local unit
relation pair ambiguity
residual operation
unlisted or non-unique attachment
detector cannot prove exact frozen template
```

### 不再要求自动 scorer 解决

```text
full natural-language semantic correctness
all mixed negation patterns
all Chinese coordination structures
answer quality ranking
publication-level correctness judgment
```

复杂语义应留给后续、且仅在自动结构门通过后的人工评分；当前阶段仍不授权人工评分。

## 15. 当前严格禁止

```text
no second bounded correction
no V8 implementation
no new ontology
no new fixture/adversarial rows
no authorization report
no digest sealing
no API/network
no formal 108-call run
no FORMAL_TEST
no manual scoring
no model ranking/selection/freeze
no R2/Stage2F/V6 modification
```

## 16. Readiness

```text
V7_FIXED_116_SELF_TEST = PASS
V7_FIXED_10_ADVERSARIAL_RETEST = PASS
GPT_INDEPENDENT_BROADER_STRUCTURAL_REVIEW = FAIL

V7_IMPLEMENTATION_READY_FOR_API = NO
V7_API_EXECUTION_AUTHORIZATION = DENIED
API_CALLS_AUTHORIZED = 0

NEXT_READINESS =
READY_FOR_SCORER_ARCHITECTURE_SIMPLIFICATION_DECISION_ONLY
```
