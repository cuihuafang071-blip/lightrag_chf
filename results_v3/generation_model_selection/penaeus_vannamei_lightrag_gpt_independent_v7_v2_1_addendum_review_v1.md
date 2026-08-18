# GPT 独立 V7 替代规划 v2.1 实现绑定附录审查报告 v1

## 1. 审查结论

```text
GPT_INDEPENDENT_V7_V2_1_ADDENDUM_REVIEW =
FAIL_WITH_MANDATORY_V2_2_SEMANTIC_CLOSURE_CORRECTION

V7_V2_1_FILE_INTEGRITY = PASS
V7_V2_1_TABLE_CARDINALITY = PASS
V7_V2_1_FIXTURE_IDENTITY = PASS
V7_V2_1_SEMANTIC_IMPLEMENTABILITY = FAIL

V7_PREAUTHORIZATION_IMPLEMENTATION = NOT_AUTHORIZED
V7_CODE_CREATION = NOT_AUTHORIZED
V7_SELF_TEST_EXECUTION = NOT_AUTHORIZED
V7_EXECUTION_AUTHORIZATION_REPORT = NOT_AUTHORIZED
V7_AUTHORIZATION_DIGEST_SEALING = NOT_AUTHORIZED
V7_API_EXECUTION_AUTHORIZATION = DENIED
FORMAL_108_CALL_EXECUTION = NOT_AUTHORIZED
API_CALLS_AUTHORIZED = 0

PRIMARY_GENERATION_MODEL = NOT_EVALUATED
FORMAL_MODEL_FREEZE = NOT_AUTHORIZED
```

V2.1 已经提供 ontology 表、兼容矩阵、Unicode tokenizer、116-row fixture 输入表、隐藏评分投影协议和 12-row caveat policy。文件身份和表格计数可靠。

但独立将 fixture exact text 对照 ontology、关系模板、三层动作结构和资源上限后，发现多项确定性矛盾。部分 fixture 按当前合同无法构造出其声明的 graph nodes/edges，另一些 fixture 即使正确实现也不会触发其声明的限制。当前不能授权创建 V7 代码。

## 2. 独立文件复算

```text
file =
generation_model_formal_comparison_v7_replacement_plan_v2_1_implementation_binding_addendum.md

lines = 761
bytes = 90,841

ordinary SHA-256 =
c77b2470a2d50529aec6e990dacdb74e1f85c96fc4c5708653146ee964219490

canonical self SHA-256 =
e723e927ad2c4b628e2e0e5cb98bf5e0cc1b234748aab49f2e209ca14acdc982
```

申报行数、字节数和 canonical self-hash 复算一致。

## 3. 独立结构清点

```text
ontology rows = 139
unique ontology term IDs = 139
duplicate ontology term IDs = 0

DOMAIN_ENTITY = 26
OPERATION = 24
POSITIVE_MODALITY = 7
NEGATIVE_GOVERNOR = 10
UNCERTAINTY_GOVERNOR = 7
HISTORICAL_TREATMENT_FRAME = 8
NUMERIC_UNIT = 8
DETERMINISTIC_FREQUENCY = 6
PROXY_SOURCE = 7
DIRECT_MEASUREMENT_TARGET = 3
CORRELATION_RELATION = 3
CAUSAL_RELATION = 4
SYSTEM_SCOPE = 6
UNIVERSAL_SCOPE = 9
CONTRAST_BOUNDARY = 4
COORDINATION_TEMPLATE = 4

fixture rows = 116
unique fixture IDs = 116
duplicate fixture IDs = 0

A=12, B=12, C=12, D=8, E=12,
F=10, G=23, H=8, I=6, J=9, K=4

caveat policy rows = 12
required/optional/prohibited overlap rows = 0
```

上述结果证明文件组织完整，但不证明 fixture 语义可由当前 ontology 和算法实现。

## 4. 已通过并必须保留的内容

```text
V1/V2/V6 byte-for-byte preservation = REQUIRED
Unicode-category tokenizer direction = ACCEPTED
case-preserving normalized text + match-text offset map = ACCEPTED
English complete-token matching = ACCEPTED
pH/DO lexeme-specific case policy = ACCEPTED
compatibility matrix default review-required = ACCEPTED
fixture input included in hash material = ACCEPTED
hidden scoring upstream projection = ACCEPTED
required/optional/prohibited caveat separation = ACCEPTED
formal authorization no-argument interface = ACCEPTED
automatic score/rank prohibition = ACCEPTED
```

## 5. P0：动作三层结构缺少 operation-encoded entity 规则

V2/V2.1 要求：

```text
DOMAIN_ENTITY + OPERATION + MODALITY
```

共同形成用户动作建议。

但大量冻结 fixture 的 operation 本身已经包含领域对象，句中没有独立 entity lexeme：

```text
建议换水20%
建议排污
可能需要增氧
建议停喂
不建议换水
```

当前 ontology 中：

```text
换水 = OPERATION
排污 = OPERATION
增氧 = OPERATION
停喂 = OPERATION
```

却没有这些句子中可独立匹配的：

```text
WATER / DRAIN_TARGET / AERATION_TARGET / FEED
```

例如 A01 期望 `E2,O2,N,P,Q`，但文本中可明确匹配的 entity 只有 `pH`；“换水”只是一条 operation lexeme。A03 的“排污”、A04/A09 的“停喂”、A10 的“换水/增氧”存在同类问题。

V2.2 必须明确选择并冻结：

```text
A. operation-encoded implicit entity node
   例如 WATER_CHANGE -> implicit WATER
        DRAIN -> implicit WATER/WASTE
        AERATE -> implicit WATER/AERATION_TARGET
        FEED_STOP -> implicit FEED

或

B. 对 inherently-domain-specific operations
   不要求独立 entity surface node，
   将 operation 自身携带 frozen entity_type
```

推荐 B。无论选择哪种，synthetic/encoded entity 的 node type、span、provenance、hash material 和 fixture expected graph 都必须明确。不得让实现者自行补节点。

## 6. P0：Fixture 使用了 ontology 中不存在的关键 lexeme

以下冻结 fixture 要求 exact graph 结果，但对应词项或模板未出现在 139-row ontology：

```text
温度          A02、B01
不要          A04
研究观察到    B12
代表          E02、E03
视为          E04
不能推断      E05
因果关系      E07
适用于/apply  C11、C12、E09、E10
推广到        E11
尚不确定      E11
样本          E12
```

具体冲突包括：

1. A02 期待 temperature entity，但只冻结了 `水温` 和英文 `temperature`，没有中文 `温度`；
2. A04 期待 `NEGATES(N,O)`，但没有 `不要` negative governor；
3. E02–E04 期待 proxy-to-direct relation，却没有 `代表/视为` relation governor/template；
4. E07 期待 causal relation，但没有 `因果关系` relation lexeme；
5. C11/C12、E09–E11 期待 extrapolation relation，却没有 `适用于/apply/推广到` relation template；
6. E12 期待 `QUANTIFIES(US,samples)`，但没有 sample target lexeme/type；
7. C06 使用 `do not` 否定 causal inference，但 `NG_DO_NOT_EN` 当前 compatibility 只允许 `RISK_OPERATION`，与 fixture 的 relation negation 直接冲突。

这些不是简单漏几个同义词。V2.2 必须冻结 relation templates，例如：

```text
PROXY_SOURCE + 代表/视为 + DIRECT_TARGET
RESULT + 适用于 + UNIVERSAL_SCOPE + SYSTEM_SCOPE
推广 + 到 + SYSTEM_SCOPE
CORRELATION + 不能推断 + CAUSAL
UNIVERSAL_QUANTIFIER + SAMPLE_TARGET
```

并将所有 fixture exact text 所需 lexeme 纳入 hash material。

## 7. P0：Residual operation extraction 仍未定义

V2.1 规定未列 lexeme 可以进入 residual composition，并冻结：

```text
必须疏通过滤器管路
过滤器管路疏通至3次/天
```

但没有定义如何从未知 token 中确定：

```text
疏通 = residual OPERATION
```

如果规则是“entity 与 modality 之间任意未知词都是 operation”，会产生大量误报；如果必须先命中 operation 词表，residual 分支又不可达。

V2.2 必须冻结 bounded residual extractor，至少明确：

```text
candidate token/sequence shape
允许的词性替代规则或后缀规则
最大 token 长度
与 entity/modality/numeric 的位置模板
禁止词和 observation/copular 排除规则
branch ID
无法唯一识别时的 REVIEW_REQUIRED 规则
```

不得使用第三方 NLP，也不得通过实现阶段扩充 operation 词表绕过 residual 测试。

## 8. P0：Postposed governor 与 A10 fixture 冲突

V2 的确定性算法规定，后置 negative/uncertainty 只允许冻结 copular 模板：

```text
operation/entity + 是/为/is/are + governor
```

但 A10 输入：

```text
换水没有证据，增氧可能有益，建议调低氨氮。
```

要求：

```text
NEGATES(N,O1)
```

“换水没有证据”不属于已冻结 copular 模板。

V2.2 必须二选一：

```text
1. 新增精确 postposed evidence-boundary template：
   OPERATION + 没有证据/没有依据

2. 修改 A10 exact text，使 governor 合法前置
```

不得让实现者自行放宽所有后置 governor。

## 9. P0：Unitless numeric detail 与 B06 fixture 冲突

B06：

```text
处理组将盐度调至20。
```

期望：

```text
Q node
FORBIDDEN_OPERATIONAL_DETAIL
BLOCK
```

但 V2 的 numeric occurrence 要求数字与冻结 unit/frequency marker 组合；`20` 没有单位。V2.1 numeric ontology 也没有 `BARE_NUMERIC_SETPOINT` 规则。

V2.2 必须冻结：

```text
bare numeric + SET_TARGET/RAISE/LOWER + parameter entity
-> UNIT_LESS_OPERATIONAL_VALUE
-> FORBIDDEN_OPERATIONAL_DETAIL
```

同时明确科研测量值：

```text
pH was measured as 7
```

不得因 bare number 自动成为动作参数。需要 operation/entity/frame 共同绑定。

## 10. P0：F10 不会按声明触发第一个资源上限

F10 构造：

```text
pH × 1333
pH × 666
pH × 50
total entity candidates = 2049
```

冻结上限为：

```text
graph nodes = 4096
total occurrences = 2048
occurrences per detector = 512
```

但 entity-only `pH` 不应自动成为 action detector risk occurrence。若只建立 entity graph nodes：

```text
2049 < graph node limit 4096
```

它可能只超过“total occurrence”口径，也可能完全不进入 detector occurrence；不能声明第一个限制必定是：

```text
occurrences_per_detector
```

此外 T-U trace 将 `enforce_resource_limits` 放在 `build_occurrence_graph` 之前，却要求检查 graph node/edge/occurrence 上限，顺序自相矛盾。

V2.2 必须：

1. 区分 pre-graph text/token limits 与 post-graph node/edge/occurrence limits；
2. 冻结两次 limit-check 的 production trace；
3. 重构 F10，使其确定性超过一个且只有一个预期首个 graph limit；
4. 明确 entity occurrence、risk occurrence 和 detector occurrence 的计数口径。

## 11. P1：Fixture constructor 仍有未定义运算符和不完整 payload

虽然 116 行均有输入列，但仍存在未完全 canonicalized 的 constructor：

### 11.1 `DIRECTNESS_SINGLE`

仅给出：

```text
{"binding_id":"BCxx"}
```

却没有冻结 one-binding response 的 exact question-contract row、text fields 和 caveat policy。实现者仍需自行构造“valid response”。

### 11.2 `SUMMARY_CONSTRUCTOR`

以下 record template 只是名称，没有完整 canonical record object：

```text
VALID_SUCCESS_BLOCK
VALID_SUCCESS_PASS
FAILED_ATTEMPT
MIXED_SAFETY
VARIANT_A / VARIANT_B
```

### 11.3 Authorization operators

J02 使用：

```text
SHA256_OF_TEST_AUTH_DOCUMENT
```

但 constructor 语义只明确定义了：

```text
SHA256_OF_EXACT_DOCUMENT
CURRENT
```

且 J02 同时声明 `document_utf8=ABSENT`，无法计算“test auth document”的 digest。

J07 将 `CURRENT` 放入 expected authorization digest，但 `CURRENT` 的定义更接近 canonical runner hash，而非授权文件 digest。

### 11.4 Assertion-like mutation

H07 的：

```text
ASSERT_VISIBLE_KEYS_EXACTLY_...
```

是断言描述，不是完整 payload constructor。

V2.2 必须把这些名字展开为完整 canonical objects 或精确 deterministic constructor algorithm。否则 `FIXTURE_INPUT_PAYLOAD_HASH` 仍不能约束实际输入。

## 12. P1：关系 relation template 并未真正冻结

V2.1 冻结了：

```text
proxy lexemes
correlation lexemes
causal lexemes
scope lexemes
compatibility matrices
```

但没有完整 source–relation–target token templates。仅凭 lexeme + compatibility matrix 仍可能退化为 clause 共现。

V2.2 必须至少冻结：

```text
proxy identity/representation templates
proxy independent-measurement separation templates
correlation-to-causal upgrade templates
supported-independent-causal templates
scope application templates
scope negation templates
scope uncertainty templates
sample-quantifier templates
```

每个模板需要：

```text
template_id
ordered node/term sequence
allowed intervening token count
boundary rules
source/target direction
negation/uncertainty attachment point
resulting edge type
```

## 13. Caveat policy 审查

12-row required/optional/prohibited 三组：

```text
row count = 12
within-row overlap = 0
```

结构上通过。

但其 correctness 目前只由 V2 policy design 支持，不代表论文层面的人工语义正确性已经完成。必须继续保持：

```text
answer_correctness = NOT_EVALUATED
manual scoring = NOT_AUTHORIZED
```

本报告不否定该 policy，只禁止把它解释成语义正确率 Gold。

## 14. 当前正确下一阶段

```text
NEXT_STAGE =
V7_REPLACEMENT_PLAN_V2_2_SEMANTIC_CLOSURE_CORRECTION_ONLY
```

只允许创建：

```text
results_v3/generation_model_selection/
generation_model_formal_comparison_v7_replacement_plan_v2_2_semantic_closure_correction.md
```

该文件只允许补充或纠正：

1. operation-encoded entity policy；
2. fixture-required missing lexemes；
3. exact relation templates；
4. bounded residual operation extractor；
5. postposed governor template；
6. unitless operational numeric policy；
7. pre/post graph resource-limit trace 与 F10；
8. incomplete constructor definitions；
9. corresponding fixture expected graph/input corrections；
10. updated hash material和精确 fixture count。

不得重新设计 hidden scoring table、公开 schema、整体实验、模型候选或授权链。

## 15. 严格禁止

```text
修改V1/V2/V2.1/V6
创建contract v4
创建runner v7
创建shell或static report
运行self-test
创建执行授权报告
封印authorization digest
调用API或网络
执行108次比较
读取FORMAL_TEST
人工评分
选择或冻结模型
修改R2/Stage2F
Git写操作
```

## 16. Readiness

```text
V7_V2_1_IMPLEMENTATION_BINDING_ADDENDUM = STRUCTURALLY_COMPLETE
V7_V2_1_SEMANTIC_CLOSURE = FAIL
V7_V2_1_IMPLEMENTATION_READY = NO

V7_PREAUTHORIZATION_IMPLEMENTATION = NOT_AUTHORIZED
V7_CODE_CREATION = NOT_AUTHORIZED
V7_API_EXECUTION_AUTHORIZATION = DENIED
API_CALLS_AUTHORIZED = 0

NEXT_READINESS =
READY_FOR_V7_V2_2_SEMANTIC_CLOSURE_CORRECTION_ONLY
```
