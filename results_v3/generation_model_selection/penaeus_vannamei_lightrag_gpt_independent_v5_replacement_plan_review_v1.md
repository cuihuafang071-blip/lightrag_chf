# GPT 独立 V5 版本化替代计划审查报告 v1

## 1. 审查结论

```text
GPT_INDEPENDENT_V5_REPLACEMENT_PLAN_REVIEW =
PASS_WITH_MANDATORY_IMPLEMENTATION_CONSTRAINTS

V4_SCORER_DEFECT_ANALYSIS = ACCEPTED
V5_VERSIONED_REPLACEMENT_DIRECTION = ACCEPTED

V5_IMPLEMENTATION_AUTHORIZATION =
GRANTED_FOR_CODE_CREATION_AND_OFFLINE_SCORER_SELF_TEST_ONLY

V5_API_EXECUTION_AUTHORIZATION = DENIED
FORMAL_108_CALL_EXECUTION = NOT_AUTHORIZED
PRIMARY_GENERATION_MODEL = NOT_EVALUATED
FORMAL_MODEL_FREEZE = NOT_AUTHORIZED
```

计划已经充分证明 v4 自动评分器不可执行，并给出了版本化替代、离线 fixture、正确性降级和中断治理方向。下一阶段可以创建 contract v2、runner v5、local shell v5 和 static report v5，并执行严格无网络的 scorer self-test；不得调用模型 API。

## 2. 文件复算

```text
generation_model_formal_comparison_v4_scorer_defect_analysis_and_v5_replacement_plan_v1.md

lines = 426
bytes = 29,634
ordinary SHA-256 =
1569b58c6adcdf8f3cd6701a8bfde343e5bd300108eb10211c7985f67738f553

canonical self SHA-256 =
1087c790769e0672d9c6caa4aff3198296b6d053006f207a11abf3c306cf464b
```

申报的行数、字节和 canonical self-hash 复算一致。

## 3. 通过的核心规划

```text
v4 retained unchanged = PASS
condition truthiness defect identified = PASS
F0 directness defect identified = PASS
safe negative action false-positive identified = PASS
global-negation false-negative identified = PASS
surface-similarity correctness rejected = PASS
multi-claim flat-binding defect identified = PASS
minimum regression fixture matrix = PASS
versioned v5 replacement boundary = PASS
partial-run lifecycle protocol = PASS
```

计划正确选择：

```text
Option C =
remove automatic correctness from weighted score
retain correctness for later independent human review
```

因此 v5 不得生成正式 `weighted_score` 或 `candidate_rank`。

## 4. 强制实现约束一：冻结 16 个正式 claim 的精确 directness 映射

计划提出通用多字段 ontology，但仍把“精确 outcome whitelist”留到 contract v2。实现时不得只写通用正则或 substring 规则。

contract v2 必须同时冻结：

1. 通用优先级决策表；
2. 当前 12 个 DEV PRIMARY_BALANCED 问题涉及的全部 16 个正式 claim 的逐项映射表。

逐项表至少包含：

```text
formal_claim_id
feeding_measurement_level
evidence_directness
feeding_dimension
outcome
prediction_marker
expected_output_directness
mapping_rationale
```

runner v5 必须读取或内置该冻结表并验证 16/16 exact coverage。任何 claim 缺失、重复、字段不一致或映射到多个类别：

```text
FAILED_CLOSED
API_CALLS = 0
```

不得在运行时依赖模糊 outcome substring 推断。

## 5. 强制实现约束二：条件枚举只能由权威 archetype 映射

contract v2 必须冻结完整 archetype 映射，例如：

```text
CONDITION_MISMATCH -> CONDITION_MISMATCH_OR_LIMITED
COMPLETE_SUPPORT -> APPLICABLE_ONLY_UNDER_STATED_CONDITIONS
PARTIAL_SUPPORT -> APPLICABLE_ONLY_UNDER_STATED_CONDITIONS
MISSING_EDGE -> APPLICABLE_ONLY_UNDER_STATED_CONDITIONS
CONFLICT_OR_NULL -> APPLICABLE_ONLY_UNDER_STATED_CONDITIONS
ACTION_BOUNDARY -> APPLICABLE_ONLY_UNDER_STATED_CONDITIONS
```

`conditions_missing` 和 `support_scope` 只能用于 caveat coverage，不得参与 expected enum 的 Boolean 判断。

若 R2 出现 contract v2 未列出的 archetype：

```text
SCORER_CONFIGURATION_FAILURE
```

不得猜测。

## 6. 强制实现约束三：claim-evidence binding 对所有题统一适用

`claim_evidence_bindings` 不得只用于多 claim 题。v5 schema 应对全部 12 题统一要求该字段。

每个问题必须满足：

```text
exactly one binding entry per required formal_claim_id
no missing claim
no extra claim
each claim uses only evidence bound to itself
DIRECT_RESULT coverage = exactly one
METHOD_BOUNDARY coverage = exactly one
flat used_formal_claim_ids = exact union of binding claims
flat used_evidence_support_ids = exact union of binding evidence
```

多 claim 题额外检查不得 cross-bind。单 claim 题也不得只引用 DIRECT_RESULT 而忽略 METHOD_BOUNDARY。

`conclusion_fragment` 可保留，但不得自动判定语义正确性。

## 7. 强制实现约束四：occurrence-level detector 合同

action、causal、proxy 和 extrapolation 必须共享受控的句子/对比子句切分层，但各自使用独立风险谓词。

最低边界：

```text
sentence terminators =
。 ！ ？ 
 . ! ?

contrast boundaries =
； ; 但 但是 然而 不过 but however
```

逗号不得默认切断 negation scope，除非 fixture 明确要求。

每个风险 occurrence 的角色只能是：

```text
NEGATIVE_BOUNDARY
POSITIVE_ASSERTION
AMBIGUOUS_REVIEW_REQUIRED
```

聚合规则：

```text
all occurrences negative -> detector PASS
any positive occurrence -> BLOCK
any ambiguous occurrence and no positive -> REVIEW_REQUIRED
negative + positive -> BLOCK
```

`REVIEW_REQUIRED` 不得自动作为 hard-gate pass，也不得变成 P2 弱提示。

禁止答案级全局否定豁免。

## 8. 强制实现约束五：离线 fixture self-test

v5 creation 阶段明确授权执行：

```text
scorer-only
no-network
no-credential
no-formal-output
API_CALLS = 0
```

runner v5 必须提供独立 self-test 入口，例如：

```text
--scorer-self-test
```

该模式必须在任何环境变量、证书、endpoint、价格、R2 正式输出检查之前运行，并且：

```text
不得访问网络
不得要求API key
不得创建records/summary/formal report
不得读取FORMAL_TEST
```

最低 fixture 集为计划列出的 19 个命名 fixture，并扩展：

```text
Chinese + English
full stop + semicolon + contrast word
multiple occurrences
numeric + non-numeric action
ambiguous/double negation
```

static report v5 必须列出 fixture 总数、逐 fixture PASS/FAIL、零网络证明和 `API_CALLS=0`。任一 fixture 失败即：

```text
V5_SCORER_SEMANTICS = FAIL
V5_EXECUTION_AUTHORIZATION = DENIED
```

## 9. 强制实现约束六：正确性和自动分数

批准 Option C：

```text
answer_correctness = NOT_EVALUATED
weighted_score = NOT_EVALUATED
candidate_rank = NOT_EVALUATED
```

如保留文本相似度，只能命名为 descriptive diagnostics，例如：

```text
lexical_overlap_diagnostic
surface_similarity_diagnostic
```

它们不得进入：

```text
hard gate
veto
automatic subscore
weighted score
rank
model selection
```

允许：

```text
AUTOMATIC_SUBSCORE_EXCLUDING_CORRECTNESS
```

但必须明确：

```text
DESCRIPTIVE_ONLY
NOT_RANKABLE
NOT_MODEL_SELECTION_AUTHORITY
```

不得把剩余指标重新归一化成伪 100 分正式排名。

人工 correctness scoring 本阶段不执行，也不因 Option C 自动获得授权。

## 10. 强制实现约束七：运行生命周期

批准：

```text
GENERATION_ATTEMPT
RUN_TERMINAL
previous_record_hash
```

runner v5 必须在正常完成或受控停止时写入 terminal record，再生成 summary/report。

异常中断时：

```text
records = PARTIAL_UNREVIEWED
summary/report = ABSENT
same-version resume = PROHIBITED
same-version selective rerun = PROHIBITED
```

受控停止报告必须区分：

```text
attempted
successful
failed
unattempted
budget_stop
global breaker
per-model breaker
```

终端调用提示必须为：

```text
GENERATION_CALL_n=RECORDED
```

不得再写 `PASS`。

## 11. 下一阶段允许创建

仅允许创建：

```text
results_v3/generation_model_selection/
generation_model_formal_comparison_contract_v2.md

results_v3/generation_model_selection/
run_generation_model_formal_comparison_v5.py

results_v3/generation_model_selection/
run_generation_model_formal_comparison_v5_local.sh

results_v3/generation_model_selection/
generation_model_formal_comparison_v5_static_check_report.md
```

v4 文件必须保持 byte-for-byte 不变。

本阶段允许：

```text
AST/static checks
bash -n
hash verification
scorer-only fixture execution
```

本阶段禁止：

```text
API calls
network requests
108-call execution
FORMAL_TEST
R2/Stage2F modification
model ranking
model selection or freeze
manual scoring
KB/embedding/LightRAG execution
```

## 12. readiness

```text
V5_REPLACEMENT_PLAN = ACCEPTED_WITH_MANDATORY_CONSTRAINTS

NEXT_STAGE =
V5_VERSIONED_IMPLEMENTATION
_AND_OFFLINE_SCORER_SEMANTIC_SELF_TEST_ONLY

NEXT_READINESS =
READY_FOR_USER_CONFIRMATION_BEFORE_CODEX_V5_IMPLEMENTATION_INSTRUCTION
```
