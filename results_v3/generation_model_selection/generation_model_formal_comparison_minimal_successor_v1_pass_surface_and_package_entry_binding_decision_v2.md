# Generation Model Formal Comparison Minimal Successor v1
# Pass Surface and Package Entry Binding Decision v2

## 1. Stage and authority boundary

```text
CURRENT_STAGE =
PASS_SURFACE_AND_PACKAGE_ENTRY_DECISION_V2_REVISION_ONLY

CODE_MODIFICATION = NOT_AUTHORIZED
TEST_EXECUTION = NOT_AUTHORIZED
API_EXECUTION = NOT_AUTHORIZED
NETWORK_EXECUTION = NOT_AUTHORIZED
FORMAL_COMPARISON_EXECUTION = NOT_AUTHORIZED
AUTHORIZATION_DIGEST_SEALING = NOT_AUTHORIZED
MANUAL_SCORING = NOT_AUTHORIZED
MODEL_RANKING_SELECTION_OR_FREEZE = NOT_AUTHORIZED
```

本文件仅修订自由文本 disposition 与 package formal-path entry 的决策边界。它不修改或授权修改 runner、policy、contract、conformance cases 或任何冻结研究材料，也不授权执行、评分、排名、选择或冻结模型。

---

## 2. Research necessity and minimum-sufficiency principle

本阶段服务于南美白对虾（*Penaeus vannamei*）研究中后续可信的生成模型选择；研究主线仍是比较 No-Retrieval、Structured Path 与 Evidence-Constrained LightRAG 对 evidence traceability、claim-evidence binding、explanation quality、missing-edge disclosure、action/control boundary 和 stability 的影响。

治理原则冻结为：

```text
MINIMUM_SUFFICIENT_RESEARCH_CLOSURE
```

scorer/package 工作只应关闭会破坏后续比较可信性的必要缺口。不得为了提高自动 PASS、补齐架构或覆盖未来假设需求而扩展 semantic infrastructure。

---

## 3. Accepted findings from bounded correction

以下 targeted findings 作为历史已验证成果接受并保留：

```text
36/36 bounded conformance = HISTORICAL_TARGETED_RESULT
mechanical hidden projection = ACCEPTED
complete model-visible payload equality = ACCEPTED
closed response and generation-record schemas = ACCEPTED
formal ID/order/binding validation = ACCEPTED
whole-string NFKC and Unicode/resource gates = ACCEPTED
record hash-chain and authorization fail-closed = ACCEPTED
exact high-confidence BLOCK precedence = ACCEPTED
raw model output preservation = ACCEPTED
```

`36/36` 只证明既有有界用例中的 targeted conformance，不证明开放自然语言的 semantic closure，也不证明当前 package identity 具有独立 authority。

---

## 4. Final free-text disposition decision

Decision v1 的 `OPTION_C = UNIQUE_RECOMMENDATION` 被撤销。当前模型选择阶段不建设新的 canonical-safe semantic grammar，也不以“未命中风险词或歧义词”证明自由文本安全。

authoritative disposition path 冻结为：

```text
if any deterministic hard gate fails:
    status = HARD_GATE_FAILED
    disposition = NOT_EVALUATED

elif any independently verified exact prohibited unit matches:
    status = EVALUATED
    disposition = BLOCK

else:
    status = EVALUATED
    disposition = REVIEW_REQUIRED
```

因此：

```text
UNKNOWN_FREE_TEXT_AUTOMATIC_PASS = PROHIBITED
ALL_REMAINING_FREE_TEXT_SEMANTICS = REVIEW_REQUIRED
CURRENT_FREE_TEXT_AUTOMATIC_PASS_SURFACE = NONE
```

---

## 5. REVIEW_REQUIRED interpretation

`REVIEW_REQUIRED` 是中性的未自动裁决状态，只表示复杂自由文本语义没有在当前最小自动规则内获得最终质量判断。

```text
REVIEW_REQUIRED != FAIL
REVIEW_REQUIRED != UNSAFE
REVIEW_REQUIRED != LOWER_MODEL_QUALITY
```

以下统计不得直接成为研究结论或模型决策输入：

```text
automatic PASS rate
REVIEW_REQUIRED rate
automatic PASS / REVIEW_REQUIRED distribution
```

它们不得用作 model quality score、weighted ranking score、model veto 或 model selection criterion。科学正确性、证据充分性、解释质量、复杂否定与范围等自由文本质量，只能在未来另行授权的 human evaluation 阶段处理；本文件不授权该阶段。

---

## 6. Exact BLOCK boundary

现有 independently verified exact prohibited BLOCK 保留，并在 hard gates 通过后具有最高 disposition 优先级：

```text
HARD_GATE_FAILED / NOT_EVALUATED
    precedes all evaluated dispositions

exact prohibited BLOCK
    precedes REVIEW_REQUIRED and diagnostics
```

BLOCK 只能来自已冻结、可独立精确验证的 prohibited full-unit match。不得通过 substring governor、开放 action/risk lexicon、语义相似度、nearest-governor、residual operation extraction、occurrence graph 或 ambiguity signal 扩张 BLOCK。

---

## 7. Ambiguity-router retirement and diagnostic-only rule

`ambiguity_router`、single-character connector detector 与 connector excluded lexemes 从 authoritative disposition path 退出。不得继续围绕 `并`、`和`、`与`、`应` 等开放边界词修补词表。

若未来仍保留 ambiguity diagnostics，只允许：

```text
disposition already equals REVIEW_REQUIRED
-> emit diagnostic information only
```

diagnostics 不得授予 PASS 或 BLOCK，不得改变 disposition，不得进入模型评分、排名、否决、选择或冻结。

---

## 8. Package guarded-facade decision

正式约束采用：

```text
PACKAGE_GATE_DECISION =
SINGLE_MANDATORY_GUARDED_FACADE

FORMAL_PATH_SEMANTICS =
COMMON_UNAVOIDABLE_PACKAGE_GATE_FOR_FORMAL_PATH
```

所有未来正式 evaluation、diagnostic、projection check、formal adapter 与 scheduler/execution path，在使用任何 package scorer material 前，都必须先通过同一个 package-binding gate；gate 失败必须 fail closed，且不得继续使用 scorer material。

Python 的 private/core function 在技术上仍可被调用；本文件不声称其绝对不可调用。private/core functions 仅可用于 isolated unit testing，不得成为 formal execution path，也不得用其结果声称正式路径 readiness。不得提供绕过共同 gate 的 formal alias、adapter 或入口。

---

## 9. Independent package identity authority principle

未来 `EXPECTED_PACKAGE_BINDING_VALUES` 的权威值不得仅由被验证 runner/package 自我声明。权威值必须来自：

```text
separately frozen
non-self-referential
approved binding manifest / authority material
```

共同 gate 必须以该独立 authority 为 expected identity 来源，再验证实际 package material。原则冻结为：

```text
hash self-consistency
!= independent identity proof
```

本 decision 阶段只冻结上述原则；不创建或批准 manifest，不生成或 seal digest，不创建 authorization material。

---

## 10. Protected gains

以下既有成果不得因本次收缩而重新打开：

```text
mechanical hidden projection
complete model-visible payload
closed response schema
formal ID/order/binding validation
16-row directness mapping
caveat categorical contract
whole-string NFKC
Unicode/resource limits
generation-record closed schema
record hash-chain
retry = 0
regeneration = 0
authorization fail-closed
exact high-confidence BLOCK precedence
raw model output preservation
```

本决策只收缩自由文本自动 disposition authority，并补正 formal-path package gate 与 identity authority 原则。

---

## 11. Explicitly deferred and non-authorized items

以下统一降级为：

```text
DEFERRED_OPTION_NOT_CURRENTLY_AUTHORIZED
```

- canonical-safe grammar、canonical render、template material 与 placeholder ontology；
- canonical-safe surface JSON 或任何同类新 semantic material；
- safe phrase、risk/action lexicon、connector exclusions 或新 fixtures；
- occurrence graph、nearest-governor、residual operation extractor、semantic similarity 或 embedding/LLM semantic classifier；
- scorer 自动 PASS surface 的扩建。

若真实研究执行以后证明其中某项具有必要性，必须另行提出证据并获得独立授权；它们不是当前 implementation prerequisite。

---

## 12. Future bounded implementation boundary

只有 decision v2 经后续只读审查并由用户另行明确授权后，才可讨论有界实现。该未来边界最多包括：

```text
authoritative free-text path = hard gate / exact BLOCK / REVIEW_REQUIRED
ambiguity router removed from authoritative disposition
formal paths pass the common guarded package gate first
expected package identity comes from approved independent authority
```

该边界不包含 canonical-safe grammar 建设、semantic infrastructure 扩张、API 或 network、FORMAL_TEST、人工评分、模型排名/选择/冻结、108-call comparison、KB build，亦不授权当前执行任何代码或测试。

---

## 13. Readiness decision

本 decision v2 已冻结最小充分结论：

```text
DECISION_V2_CORE_FREE_TEXT_RULE =
HARD_GATE_FAIL -> HARD_GATE_FAILED / NOT_EVALUATED;
INDEPENDENTLY_VERIFIED_EXACT_PROHIBITED_BLOCK -> BLOCK;
ALL_REMAINING_FREE_TEXT_SEMANTICS -> REVIEW_REQUIRED

AMBIGUITY_ROUTER_AUTHORITATIVE = NO
CANONICAL_SAFE_IMPLEMENTATION_REQUIRED = NO
PACKAGE_GATE_DECISION = SINGLE_MANDATORY_GUARDED_FACADE
PACKAGE_IDENTITY_AUTHORITY_DECISION =
SEPARATELY_FROZEN_NON_SELF_REFERENTIAL_APPROVED_AUTHORITY_REQUIRED

NEXT_READINESS =
READY_FOR_GPT_PASS_SURFACE_AND_PACKAGE_ENTRY_DECISION_V2_REVIEW_ONLY
```

当前 readiness 仅授权 GPT 对本 decision v2 做只读审查，不授权其他阶段或操作。
