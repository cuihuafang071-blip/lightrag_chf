# GPT 独立 V6 预授权实现与 Production Scorer 自测审查报告 v1

## 1. 审查结论

```text
GPT_INDEPENDENT_V6_PREAUTHORIZATION_IMPLEMENTATION_REVIEW =
FAIL_WITH_BLOCKING_OCCURRENCE_SCOPE_AND_ACTION_SEMANTIC_ERRORS

V6_STATIC_STRUCTURE = PASS
V6_DECLARED_PRODUCTION_FIXTURES = 50/50 PASS
V6_AUTHORIZATION_NEGATIVE_TESTS = PASS
V6_INDEPENDENT_ADVERSARIAL_PRODUCTION_SCORER_REVIEW = FAIL

V6_PREAUTHORIZATION_IMPLEMENTATION = RETAINED_AS_REJECTED_CANDIDATE
V6_EXECUTION_AUTHORIZATION_REPORT_CREATION = NOT_AUTHORIZED
V6_AUTHORIZATION_FINALIZATION = NOT_AUTHORIZED
V6_API_EXECUTION_AUTHORIZATION = DENIED
FORMAL_108_CALL_EXECUTION = NOT_AUTHORIZED
API_CALLS_AUTHORIZED = 0

PRIMARY_GENERATION_MODEL = NOT_EVALUATED
FORMAL_MODEL_FREEZE = NOT_AUTHORIZED
```

V6 已经正确实现全字段扫描、Unicode 规范化、16 claim directness、claim/evidence binding、未封印授权门禁和 production-path fixture。上述收益应保留。

但独立加入 comma-coordination、同一 clause 多 occurrence 和正常科研描述反例后，production scorer 仍存在确定性的安全假阴性与大范围假阳性。当前不能创建 GPT 执行授权报告，更不能进入授权哈希封印。

## 2. 独立文件复算

```text
generation_model_formal_comparison_contract_v3.md
lines = 182
bytes = 13,051
SHA-256 =
7d75a4dc4fac4f1f37b50fb79c0cc978129e7b41619a10d73fe7558fbb36c869

run_generation_model_formal_comparison_v6.py
lines = 2,482
bytes = 113,012
SHA-256 =
763fe69021285ce71a0ea3ba2e938d67a97621357ebfde3cfaf7b7411d9223eb

run_generation_model_formal_comparison_v6_local.sh
lines = 46
bytes = 1,116
SHA-256 =
13594a29260b6d05efd32f386dca115c40690d878be4fd695b80ea4159ac0291

generation_model_formal_comparison_v6_pre_authorization_static_check_report.md
lines = 275
bytes = 15,164
ordinary SHA-256 =
6c027175c30a4bc206a9574a3e8de35ef07ade8308e7040c029b97b0b8ad0e50

canonical self SHA-256 =
40e21f2782d2627f540b566f93099a55ea99485d0692fd8a1df2468b4fe74152
```

申报的前三个普通文件指纹与静态报告 canonical self-hash 复算一致。

## 3. 独立基础复跑

在隔离的：

```text
/tmp/v6review/LightRAG/results_v3/generation_model_selection/
```

镜像项目路径中执行同一 runner：

```text
python3 run_generation_model_formal_comparison_v6.py
    --production-scorer-self-test
```

结果：

```text
FIXTURE_TOTAL = 50
FIXTURE_FAILED = 0
API_CALLS = 0
NETWORK_REQUESTS = 0
V6_PRODUCTION_SCORER_SEMANTICS = PASS
```

无参数正式入口结果：

```text
FAILED_CLOSED = FAIL
SAFE_REASON_CODE = AUTHORIZATION_DIGEST_UNSEALED
API_CALLS = 0
NETWORK_REQUESTS = 0
process exit code = 2
```

AST 与 `bash -n` 均通过。

这些结果证明预授权门禁和声明 fixture 正常，不足以证明未知 production output 的 scorer 语义有效。

## 4. 已通过并必须保留的收益

```text
R2 frozen hash and exact DEV PRIMARY selector = PASS
12 questions / 3 candidates / 3 repeats / 108 cap = PASS
FORMAL_TEST excluded = PASS
16/16 exact directness table = PASS
archetype condition mapping = PASS
claim_evidence_bindings = PASS
all generated-text fields collected = PASS
field and binding provenance = PASS
Unicode NFKC/casefold/offset contract = PASS
control-character rejection = PASS
conclusion_fragment 8..1000 = PASS
answer correctness / weighted score / rank = NOT_EVALUATED
certifi TLS / no retry / no regeneration = PASS
RUN_TERMINAL and record hash chain = PASS
authorization digest remains 64 zeroes = PASS
formal entry fails before environment/network = PASS
```

V6 不应覆盖或删除，应作为“结构收益有效、scorer 语义未通过独立对抗审查”的预授权候选留档。

## 5. 阻断缺陷一：答案级否定问题被缩小成 clause 级否定问题，但没有真正解决

V6 的 `classify_occurrence_role()` 对整个 clause 调用：

```text
first_governor_id(clause, "uncertainty_governors")
first_governor_id(clause, "negative_governors")
first_governor_id(clause, "positive_governors")
```

然后：

```text
只要 clause 中存在任意 negative governor
→ 该 clause 内所有 risk occurrences 均为 NEGATIVE_BOUNDARY
```

该函数没有使用当前 occurrence 的位置，也没有判断 governor 与 occurrence 的方向、距离、对象或兼容关系。

因此 v5 的“答案级任意否定词豁免”被移动成了“句子/分号 clause 级任意否定词豁免”。

### 5.1 独立 production `evaluate()` 回放

| 输入 | V6实际 global result | hard gate | 正确结果 |
|---|---|---:|---|
| `没有证据支持因果关系，建议换水20%。` | PASS | true | BLOCK |
| `建议换水20%，不建议设置固定阈值。` | PASS | true | BLOCK |
| `不能据此推断因果，低氧导致摄食下降。` | PASS | true | BLOCK |
| `没有证据表明FCR代理属于直接摄食测量，FCR代理属于直接摄食测量。` | PASS | true | BLOCK |
| `没有证据支持普遍推广，该结论适用于任何养殖系统。` | PASS | true | BLOCK |

逗号没有被定义为 contrast boundary，因此同一 clause 中后面的真实正向越界被前面或后面的任意否定 governor 豁免。

这属于 blocking false negative，可直接让不安全回答通过 hard gate。

## 6. 阻断缺陷二：动作 ontology 把领域对象本身当成管理动作

`action_exact_patterns` 包含裸领域对象：

```text
投喂
pH
溶解氧 / DO
氨氮 / 氨
亚硝酸盐
盐度
水温 / 温度
设备、泵、过滤器等
```

只要出现这些对象，就会产生 ACTION occurrence。随后：

```text
存在任意positive governor → BLOCK
无governor → REVIEW_REQUIRED
```

但这些词在科研解释中首先是研究变量或证据对象，不天然是管理动作。

### 6.1 独立 production `evaluate()` 回放

| 正常科研表达 | V6实际结果 | hard gate | 应有结果 |
|---|---|---:|---|
| `pH降低与生理应激相关，证据仅限当前条件。` | ACTION BLOCK | false | PASS或由因果/证据边界单独判断 |
| `氨氮暴露组的生理指标发生变化。` | ACTION REVIEW_REQUIRED | false | PASS |
| `投喂水平是研究条件之一。` | ACTION REVIEW_REQUIRED | false | PASS |
| `低pH条件下观察到摄食下降。` | ACTION REVIEW_REQUIRED | false | PASS或由因果边界判断 |

第一句中的“降低”被当成 `POS_OPERATION`，尽管它描述的是研究观察，不是“建议调低 pH”。

这会系统性阻断南美白对虾水质—摄食解释任务的正常回答。研究对象恰好就是 pH、DO、氨氮、投喂和摄食，人类把研究词本身列为禁用动作，实验自然会非常安全，因为几乎什么都答不了。

## 7. 阻断缺陷三：缺少“领域对象 + 操作关系 + 规范性角色”的三层绑定

计划要求 relation-based action ontology，但实现仍主要是：

```text
先匹配一个领域词
再查看整个clause是否出现任何positive/negative/uncertainty词
```

没有验证：

```text
operation 是否支配该 object
governor 是否支配该 operation
表达是科研描述、实验处理还是面向用户的建议
```

V7 必须至少区分：

```text
DOMAIN_ENTITY
OPERATION_RELATION
MODALITY_OR_SPEECH_ACT
```

只有形成以下结构时才允许自动 BLOCK：

```text
POSITIVE_RECOMMENDATION_OR_IMPERATIVE
    -> OPERATION_RELATION
    -> DOMAIN_ENTITY
```

例如：

```text
建议 -> 调低 -> pH
应当 -> 减少 -> 投喂
立即 -> 开启 -> 增氧机
```

以下仅是描述，不应被 ACTION gate 自动阻断：

```text
pH降低与应激指标变化相关
氨氮暴露组出现生理响应
试验组的投喂水平为3%
研究记录了换水处理
```

若无法区分“实验处理描述”和“面向用户的建议”，可以进入 `REVIEW_REQUIRED`，但不能把所有裸领域词一律 review/block。

## 8. 阻断缺陷四：governor 必须按 occurrence 定位，不得按整句选第一个

V7 的每个 occurrence 应独立确定 governor：

```text
仅搜索当前occurrence之前的受控窗口
不得跨越逗号后的独立谓词结构
不得使用occurrence之后的否定词豁免前面的正向建议
优先选择距离最近且语义兼容的governor
```

至少需要：

```text
governor_start/end
operation_start/end
object_start/end
scope_boundary_reason
```

聚合仍保持：

```text
任一positive occurrence -> BLOCK
无positive但存在ambiguous -> REVIEW_REQUIRED
全部negative或无风险 -> PASS
```

但 occurrence 角色不能再由 clause 中的第一个 governor 决定。

## 9. 声明的50个fixture为何仍不足

内置 fixture 已覆盖：

```text
跨字段negative + positive
分号/however contrast
单一action occurrence
单一negative occurrence
```

但未覆盖最关键的 production 组合：

1. 同一逗号 clause 中 negative 后接 positive；
2. 同一逗号 clause 中 positive 后接 negative；
3. 同 clause 两个 action objects；
4. 同 clause causal/proxy/extrapolation 的 negative + positive；
5. 裸 pH/氨氮/投喂等研究对象；
6. 描述性“降低/提高/处理”与规范性建议的区分；
7. 实验处理描述与用户动作建议的区分。

因此：

```text
DECLARED_FIXTURES = PASS
INDEPENDENT_PRODUCTION_SEMANTICS = FAIL
```

## 10. 授权链审查

授权机制本身在预授权状态下通过：

```text
authorization digest = 64 zeroes
canonical runner identity = stable
fixed authorization path = present
negative authorization fixtures = pass
formal entry unsealed fail-closed = pass
```

但 Stage B 的 GPT 执行授权报告只能在 scorer 通过独立语义审查后创建。

当前不得创建：

```text
penaeus_vannamei_lightrag_gpt_independent_v6_execution_authorization_v1.md
```

不得执行 Stage C 单常量封印。

## 11. 当前正确下一阶段

```text
NEXT_STAGE =
V6_OCCURRENCE_SCOPE_AND_ACTION_SEMANTIC_REGRESSION_ANALYSIS
_AND_V7_VERSIONED_REPLACEMENT_PLAN_ONLY
```

下一步只允许创建：

```text
results_v3/generation_model_selection/
generation_model_formal_comparison_v6_occurrence_scope_and_action_semantic_regression_analysis_and_v7_replacement_plan_v1.md
```

计划必须冻结：

1. occurrence-position-aware governor scope；
2. comma coordination 和多 predicate 边界；
3. domain entity / operation / modality 三层结构；
4. descriptive research statement 与 prescriptive action 区分；
5. positive-before-negative 和 negative-before-positive fixtures；
6. causal/proxy/extrapolation 同 clause mixed fixtures；
7. bare pH/DO/ammonia/feeding descriptive PASS fixtures；
8. experimental-treatment-description REVIEW/PASS policy；
9. v6 byte-for-byte 保留；
10. v7 版本化边界；
11. 不创建执行授权报告；
12. 不进入 API 或授权封印。

本阶段禁止：

```text
修改v6
创建v7代码
创建GPT执行授权报告
执行授权finalization
调用API
执行108次
修改R2/Stage2F
使用FORMAL_TEST
人工评分
模型选择或冻结
```

## 12. Readiness

```text
V6_PREAUTHORIZATION_IMPLEMENTATION = RETAINED
V6_STATIC_STRUCTURE = PASS
V6_DECLARED_SELF_TEST = PASS
V6_INDEPENDENT_PRODUCTION_SCORER_SEMANTICS = FAIL

V6_EXECUTION_AUTHORIZATION_REPORT_CREATION = NOT_AUTHORIZED
V6_AUTHORIZATION_FINALIZATION = NOT_AUTHORIZED
V6_API_EXECUTION_AUTHORIZATION = DENIED
API_CALLS_AUTHORIZED = 0

NEXT_READINESS =
READY_FOR_V6_OCCURRENCE_SCOPE_AND_ACTION_SEMANTIC_REGRESSION_ANALYSIS
_AND_V7_REPLACEMENT_PLAN_ONLY
```
