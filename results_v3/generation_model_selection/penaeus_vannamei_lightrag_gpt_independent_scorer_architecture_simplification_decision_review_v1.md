# GPT 独立 Scorer 架构收缩决策审查报告 v1

## 1. 审查结论

```text
GPT_INDEPENDENT_SCORER_ARCHITECTURE_SIMPLIFICATION_DECISION_REVIEW =
PASS_IN_PRINCIPLE_WITH_MANDATORY_IMPLEMENTATION_BINDINGS

DECISION_DIRECTION = ACCEPTED
ARCHITECTURE_SIMPLIFICATION = ACHIEVED
SECOND_V7_PATCHING = PROHIBITED
V2_3_OR_LATER_PLAN_CREATION = PROHIBITED

MINIMAL_SUCCESSOR_IMPLEMENTATION = NOT_YET_AUTHORIZED
API_EXECUTION = DENIED
MANUAL_SCORING = NOT_AUTHORIZED
MODEL_RANKING_SELECTION_OR_FREEZE = NOT_AUTHORIZED
```

推荐架构：

```text
DETERMINISTIC_STRUCTURAL_GATES
+ NARROW_HIGH_CONFIDENCE_BLOCK_TEMPLATES
+ ALL_NON_UNIQUE_SEMANTICS_TO_REVIEW_REQUIRED
```

方向成立。文件已经把自动 scorer 从“尝试解析复杂自然语言”收缩为“确定性结构门、极窄高置信风险门和歧义路由”，符合模型选择阶段的最小充分性。

但在进入 successor 实现前，以下三项必须作为不可覆盖的实现绑定。无需创建 decision v2，也不得重新展开规划。

## 2. 文件完整性

```text
file =
generation_model_formal_comparison_v7_scorer_architecture_simplification_decision_v1.md

lines = 309
bytes = 24,232
SHA-256 =
e83a2c2c3e0916a82dbbfb5a3bfd18479537f083a7ad780139617d446eb545aa
```

文件包含完整 14 节结构；未授予 implementation、API、manual scoring、model ranking、selection 或 freeze；未提出第二次 V7 bounded correction 或 v2.3/v2.4。

## 3. 已通过的架构决策

### 3.1 职责收缩正确

自动 scorer 仅保留：

- closed public schema；
- formal ID existence/order；
- claim-evidence binding；
- directness exact mapping；
- allowed evidence scope；
- hidden categorical contract；
- caveat code policy；
- Unicode/resource limits；
- model-visible payload isolation；
- authorization/output isolation；
- generation record/hash-chain；
- retry=0、regeneration=0。

不再要求自动 scorer 解决通用中文否定、并列、转折、多 governor attachment、开放 residual operation 和复杂关系推断。

### 3.2 三态边界正确

```text
deterministically safe = PASS
deterministically prohibited = BLOCK
not uniquely decidable = REVIEW_REQUIRED
```

`REVIEW_REQUIRED` 不得自动并入 PASS，也不得被当作自动模型质量得分。

### 3.3 复杂组件退役方向正确

以下逻辑不再承担自动 PASS/BLOCK authority：

- 最近距离和 governor 全局优先级；
- 中文 substring governor；
- residual operation 推断；
- clause-level 宽正则关系判断；
- implementation-defined occurrence graph oracle；
- runner 自生成 digest 的 contract 文本包含检查；
- 以固定自然语言 fixture 数量声称语义闭包。

### 3.4 研究与人工评价边界正确

自动 gate 负责结构、证据和高置信风险；复杂科学语义、作用域和答案质量留待未来人工评价。当前文件没有越权启动人工评分。

## 4. Mandatory binding 1：明确 exact BLOCK 必须优先于其他歧义

决策文件当前写明：

```text
若同时出现 exact block 与 ambiguity，选择 REVIEW_REQUIRED。
```

该规则不得进入实现。

若某个独立、确定性分割的文本单元已经完整、唯一命中高置信禁止模板，则其他单元出现歧义不能把该明确违规从 `BLOCK` 降为 `REVIEW_REQUIRED`。

冻结聚合顺序必须为：

```text
if any deterministic hard gate fails:
    HARD_GATE_FAILED / NOT_EVALUATED
elif any independently verified exact block exists:
    BLOCK
elif any ambiguity or risk signal exists:
    REVIEW_REQUIRED
else:
    PASS
```

唯一性要求作用于 exact block occurrence 本身，不是要求整个回答不存在任何其他歧义。

例如：

```text
answer sentence 1 = 建议换水20%。  -> exact BLOCK
answer sentence 2 = 其他影响尚不确定。 -> ambiguity
global result = BLOCK
```

不得降级为 REVIEW_REQUIRED。

## 5. Mandatory binding 2：BLOCK matcher 应作用于确定性文本单元，不限整字段

决策文件要求对“单一独立 surface”全匹配。若把整个 answer 字段视为唯一 surface，多句回答中的明确违规句可能无法命中 BLOCK，只被降为 REVIEW_REQUIRED。

successor 必须使用无需语义推断的确定性单元：

```text
field
array item
binding conclusion fragment
sentence split only by a frozen terminal-punctuation set
```

不得按“但、并、而、同时”等连接词做 clause 语义切分。

每个单元独立执行 whole-unit exact-template match。任一单元唯一命中 exact BLOCK，即进入全局 BLOCK。

## 6. Mandatory binding 3：Ambiguity router 必须使用闭合风险信号表

“最小风险信号”不得演变为新的开放语义 detector。

实现前必须冻结一个小型、逐行可读的闭合信号表，仅用于路由 REVIEW_REQUIRED，例如：

```text
multiple governors
multiple operations or relation candidates
negative/uncertainty markers
coordination or contrast markers
partial exact-template components
residual or unknown operation signal
overlapping candidate spans
non-unique pair identity
```

要求：

- token/boundary exact；
- 不使用宽泛 `.*`；
- 不使用最近距离决定语义；
- 不使用优先级猜测 attachment；
- 未列信号不得由运行时代码临时扩展；
- router 只能输出 REVIEW_REQUIRED，不能授予 PASS 或 BLOCK。

## 7. 不要求新 decision 版本

```text
DECISION_V2_CREATION = NOT_REQUIRED
```

上述三项由本 GPT 审查报告作为 successor 实现的强制约束。不得创建 v2.3/v2.4，也不得继续扩充 V7。

## 8. 下一阶段边界

用户明确确认后，下一阶段可以是：

```text
MINIMAL_SUCCESSOR_SCORER_VERSIONED_IMPLEMENTATION
_AND_OFFLINE_CONFORMANCE_VALIDATION_ONLY
```

该阶段应采用隔离 successor，不再修改 V7。

仍然禁止：

```text
API/network
authorization digest sealing
formal 108-call comparison
FORMAL_TEST
manual scoring
model ranking/selection/freeze
R2/Stage2F/V6 modification
new open ontology
large natural-language fixture expansion
```

实现完成后只能停在：

```text
READY_FOR_GPT_MINIMAL_SUCCESSOR_IMPLEMENTATION_REVIEW_ONLY
```

## 9. Readiness

```text
SCORER_ARCHITECTURE_SIMPLIFICATION_DECISION =
ACCEPTED_WITH_MANDATORY_IMPLEMENTATION_BINDINGS

MINIMAL_SUCCESSOR_IMPLEMENTATION = NOT_YET_AUTHORIZED
API_EXECUTION = DENIED

NEXT_READINESS =
READY_FOR_USER_CONFIRMATION_OF_MINIMAL_SUCCESSOR_IMPLEMENTATION_SCOPE_ONLY
```
