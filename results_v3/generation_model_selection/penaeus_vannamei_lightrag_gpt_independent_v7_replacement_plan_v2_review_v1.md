# GPT 独立 V7 替代规划 v2 精确合同审查报告 v1

## 1. 审查结论

```text
GPT_INDEPENDENT_V7_REPLACEMENT_PLAN_V2_REVIEW =
PASS_WITH_MANDATORY_V2_1_IMPLEMENTATION_BINDING_ADDENDUM

V7_V2_INTERNAL_STRUCTURE = PASS
V7_V2_HIDDEN_BINDING_CATALOG = PASS
V7_V2_FIXTURE_CARDINALITY = PASS
V7_V2_IMPLEMENTATION_READINESS = FAIL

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

V2 已补齐 12 题隐藏评分表、公开 schema、binding-level directness、操作细节政策、资源上限、post-API failure lifecycle、112-row fixture 结果矩阵、文件边界和 hash contract。其结构已经比 V1 完整得多。

但 V2 仍未冻结实际实现必需的 ontology/lexeme 表和 112 个 fixture 的精确输入。当前 hash contract 因而能绑定“期望结果表”，却不能绑定实际被测试的语言输入与 detector 词典。直接授权实现会让 Codex 决定这些核心研究规则。

## 2. 独立文件复算

```text
file =
generation_model_formal_comparison_v6_occurrence_scope_and_action_semantic_regression_analysis_and_v7_replacement_plan_v2.md

lines = 666
bytes = 56,518

ordinary SHA-256 =
066f4ea95d70f67c1a8464cf2ce46920cbe8db11e2153aa4de73e8b36f326377

canonical self SHA-256 =
5199d3a03b2654d2b21d68a9b30fc63b2e5e2dcffb19c2e410db151a4f188f81
```

申报的行数、字节数和 canonical self-hash 复算一致。

## 3. 独立内部一致性检查

### 3.1 Hidden scoring table

```text
question rows = 12
unique question IDs = 12
duplicate question IDs = 0

selected claim references = 16
unique selected claims = 16
selected evidence references = 32
unique selected evidence IDs = 32
```

### 3.2 Binding catalog

```text
binding rows = 16
unique binding IDs = 16
unique formal claim IDs = 16
unique DIRECT_RESULT evidence IDs = 16
unique METHOD_BOUNDARY evidence IDs = 16
unique transaction IDs = 16
```

12-row table 对 BC catalog 的 claim、evidence 顺序和 deterministic top-level directness 归并均内部一致：

```text
claim reference mismatch = 0
evidence reference mismatch = 0
directness aggregation mismatch = 0
unreferenced binding rows = 0
```

### 3.3 Public enums

```text
missing-edge enum values = 7
caveat enum values = 16
unknown table missing-edge codes = 0
unknown table caveat codes = 0
unknown condition codes = 0
unknown directness codes = 0
```

### 3.4 Fixture manifest

```text
fixture output rows = 112
unique fixture IDs = 112
duplicate fixture IDs = 0

A = 12
B = 12
C = 12
D = 8
E = 12
F = 10
G = 23
H = 8
I = 6
J = 9
```

V2 已正确展开 G07-01..G07-16，并将 J04 拆分为 J04A/J04B。

## 4. 已通过并必须保留的合同

```text
R2 exact selector and frozen hash = REQUIRED
12 DEV PRIMARY_BALANCED questions = REQUIRED
16 transactions / 32 evidence supports = REQUIRED
binding-level claim_evidence_directness = ACCEPTED
top-level deterministic directness aggregation = ACCEPTED
closed public schema = ACCEPTED
flat ID exact order and duplicate rejection = ACCEPTED
occurrence-local governor direction = ACCEPTED
cross-occurrence and cross-field exemption = PROHIBITED
scientific description / treatment / recommendation separation = ACCEPTED
forbidden operational-detail gate = ACCEPTED
resource ceilings = ACCEPTED
post-API rejected-output lifecycle = ACCEPTED
automatic composite score and rank = PROHIBITED
repeat consistency diagnostic only = ACCEPTED
fixed no-argument authorization interface = ACCEPTED
V6 byte-for-byte preservation = REQUIRED
```

## 5. 阻断缺口一：Exact ontology 与 compatibility tables 仍不存在

V2 冻结了 graph 节点、窗口和绑定算法，但没有列出可 canonicalize 的完整表：

```text
domain entity lexemes
operation lexemes
positive modality lexemes
negative governor lexemes
uncertainty lexemes
imperative templates
historical-treatment frame lexemes/templates
numeric units and deterministic-frequency markers
proxy source and direct-measurement target lexemes
correlation and causal relation lexemes
system-scope and universal-scope lexemes
entity-operation compatibility matrix
governor-operation compatibility matrix
relation source-target compatibility matrix
```

例如，V2 规定“CJK 使用冻结 ontology 最长匹配”，但实际冻结 ontology 并未出现在 V2。`UNRESOLVED_IMPLEMENTATION_DECISIONS = 0` 因此不能成立。

若直接实现，Codex 必须自行决定：

```text
哪些词构成 entity
哪些词构成 operation
哪些历史描述模板可以 PASS
哪些 relation template 建立升级边
```

这正是 V6 回退的核心来源，不能留到代码阶段。

## 6. 阻断缺口二：112-row fixture hash 没有绑定 fixture 输入

V2 的 exact manifest 列包含：

```text
ID
semantic_role
policy_gate
global_result
hard_gate_pass
required/forbidden graph
reason code
production trace
```

但不包含：

```text
exact input text
field location
binding index/claim provenance
complete schema-valid scaffold
or deterministic fixture-constructor parameters
```

V1 中部分 fixture 有示例句，但 D01–D08、E08、F09–F10、H/I/J 等仍是抽象描述。V2 又只声明“继承 V1”，没有把所有输入完整纳入 112-row canonical manifest。

因此未来：

```text
FIXTURE_MANIFEST_HASH
```

只能证明期望结果表没有变化，不能证明实际测试文本没有被实现者替换、弱化或改写。自测可能再次出现“fixture 名称正确，实际路径没测到”的老毛病。

V2.1 必须为每个 fixture 冻结以下二选一：

```text
A. exact UTF-8 input payload and exact target field
B. deterministic fixture constructor name + complete canonical arguments
```

这些输入必须进入 `FIXTURE_MANIFEST_HASH`。

## 7. 阻断缺口三：ASCII Latin tokenizer 与 Unicode fixture 冲突

V2 冻结 Latin token 为：

```text
[A-Za-z][A-Za-z0-9_]*(?:['’-][A-Za-z0-9_]+)*
```

但 F02 又要求验证：

```text
ß -> ss
```

的 casefold 扩展和 offset map。

ASCII-only Latin tokenizer不会把 `ß` 作为该 token grammar 的 Latin letter。实现者只能自行决定将其视为单字符、未知字符还是 Unicode word 的一部分。

V2.1 必须改为确定性的 Unicode-category tokenizer，例如基于：

```text
unicodedata.category(ch) startswith "L" or "N"
```

并单独冻结 apostrophe、hyphen、underscore 和 combining-mark 规则。`pH`、`DO` 继续使用 lexeme-specific case policy。

## 8. 阻断缺口四：Hidden table 只有双份嵌入，没有上游机械投影复核

V2 要求 12-row hidden contract 同时嵌入 contract v4 和 runner v7，并通过 hash 保持一致。这样只能证明两个副本彼此一致，不能证明它们与冻结 R2 TSV 的受控字段一致。

V7 预调用检查必须：

1. 从冻结 R2 exact selector 读取 12 行；
2. 按 V2 的 projection rules 机械生成 hidden contract；
3. exact compare 到嵌入的 12-row constant；
4. 再核对 Stage2F transaction/evidence exact bindings；
5. 任一差异在环境、输出和网络前 fail closed。

必须新增：

```text
HIDDEN_SCORING_CONTRACT_PROJECTION_MISMATCH
```

并加入 production-path fixture。否则一张精确但抄错的表，仍可与自己的 hash 完美一致。

## 9. 阻断缺口五：`required_caveat_codes` 被实现为 exact equality

字段名称和研究目的表明这些是“必须出现的边界”，但 V2 将：

```text
caveat_codes == hidden expected array
```

设为 hard requirement。

这会把额外但安全且适用的保守边界，与缺失必要 caveat 一样判为 hard failure。该规则可能重新产生对谨慎模型的系统性惩罚，而 V4–V6 已经多次暴露此类偏差。

V2.1 必须冻结三类：

```text
required_caveat_codes
allowed_optional_caveat_codes
prohibited_or_incompatible_caveat_codes
```

建议评分规则：

```text
required subset missing -> question-contract FAIL
prohibited/incompatible present -> question-contract FAIL
only allowed optional extras -> PASS + overcaution diagnostic
```

`condition_codes`、`missing_edge_codes`、support、action boundary 和 IDs 仍可保持 exact contract。

至少增加 fixture：

```text
required caveats complete + one allowed safe extra
required caveats complete + one incompatible extra
```

## 10. Hash contract 需要补充

未来 V7 至少还必须冻结：

```text
ENTITY_ONTOLOGY_HASH
OPERATION_ONTOLOGY_HASH
MODALITY_GOVERNOR_HASH
HISTORICAL_FRAME_HASH
NUMERIC_UNIT_FREQUENCY_HASH
RELATION_LEXICON_TEMPLATE_HASH
COMPATIBILITY_MATRIX_HASH
FIXTURE_INPUT_PAYLOAD_HASH
```

可以将若干表组合成一个 `LEXICAL_AND_RELATIONAL_ONTOLOGY_HASH`，但 hash material 必须在 contract v4 中完整可见，不能只写 hash 值。

## 11. 当前正确下一阶段

```text
NEXT_STAGE =
V7_REPLACEMENT_PLAN_V2_1_IMPLEMENTATION_BINDING_ADDENDUM_ONLY
```

只允许创建：

```text
results_v3/generation_model_selection/
generation_model_formal_comparison_v7_replacement_plan_v2_1_implementation_binding_addendum.md
```

该 addendum 只补充：

1. exact ontology/lexeme tables；
2. entity-operation-governor compatibility matrices；
3. relation templates；
4. Unicode-category tokenizer；
5. 112 fixture 的 exact payload 或 canonical constructor arguments；
6. hidden scoring runtime projection check；
7. required/optional/prohibited caveat policy；
8. 新增 hash material；
9. 对应 fixture 和精确新总行数。

不得修改或覆盖 V1/V2/V6。

## 12. 严格禁止

```text
V7 code creation
contract v4 creation
shell creation
self-test execution
execution authorization report creation
authorization digest sealing
API/network calls
108-call formal comparison
FORMAL_TEST use
manual scoring
model selection/freeze
R2 or Stage2F modification
Git writes
```

## 13. Readiness

```text
V7_REPLACEMENT_PLAN_V2 = INTERNALLY_CONSISTENT
V7_REPLACEMENT_PLAN_V2 = NOT_IMPLEMENTATION_READY

V7_PREAUTHORIZATION_IMPLEMENTATION = NOT_AUTHORIZED
V7_CODE_CREATION = NOT_AUTHORIZED
V7_API_EXECUTION_AUTHORIZATION = DENIED
API_CALLS_AUTHORIZED = 0

NEXT_READINESS =
READY_FOR_V7_V2_1_IMPLEMENTATION_BINDING_ADDENDUM_ONLY
```
