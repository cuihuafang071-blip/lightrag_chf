# GPT 独立 V7 预授权实现与离线自测审查报告 v1

## 1. 审查结论

```text
GPT_INDEPENDENT_V7_IMPLEMENTATION_AND_SELF_TEST_REVIEW =
FAIL_WITH_BLOCKING_PRODUCTION_SCORER_AND_SELF_TEST_ORACLE_GAPS

V7_FILE_INTEGRITY = PASS
V7_PYTHON_AND_SHELL_STATIC_SYNTAX = PASS
V7_UNSEALED_AUTHORIZATION_FAIL_CLOSED = PASS
V7_DECLARED_116_ROW_SELF_TEST_REPRODUCIBLE_UNDER_CONTROLLED_FROZEN_INPUT_SHAPE = PASS

V7_PRODUCTION_SCORER_ADVERSARIAL_REVIEW = FAIL
V7_SELF_TEST_ORACLE_COMPLETENESS = FAIL
V7_HIDDEN_SCORING_UPSTREAM_PROJECTION = FAIL
V7_UNICODE_NORMALIZATION_CONTRACT = FAIL
V7_FORMAL_DIAGNOSTIC_PATH_EQUIVALENCE = FAIL

V7_PREAUTHORIZATION_IMPLEMENTATION =
RETAINED_AS_REJECTED_CANDIDATE_PENDING_BOUNDED_CORRECTION

V7_API_EXECUTION_AUTHORIZATION = DENIED
FORMAL_108_CALL_EXECUTION = NOT_AUTHORIZED
API_CALLS_AUTHORIZED = 0

PRIMARY_GENERATION_MODEL = NOT_EVALUATED
FORMAL_MODEL_FREEZE = NOT_AUTHORIZED

V2_3_OR_LATER_PLAN_CREATION = PROHIBITED
```

本结论不否定 V7 已完成的文件治理、授权 fail-closed、ID/binding 基础校验和 116-row 自测执行能力。阻断原因是 production scorer 与冻结语义合同并不等价，而当前自测只比较最终结果，不足以发现这种偏差。

## 2. 审查对象

```text
generation_model_formal_comparison_contract_v4.md
run_generation_model_formal_comparison_v7.py
run_generation_model_formal_comparison_v7_local.sh
generation_model_formal_comparison_v7_pre_authorization_static_check_report.md
```

## 3. 独立文件复算

### 3.1 Contract v4

```text
lines = 190
bytes = 12,745
SHA-256 =
abcaf3cb5827c359bf09524f69b85aa6f782237d6295bcf93e87baf0cb23490b
```

### 3.2 Runner v7

```text
lines = 1,312
bytes = 101,399
SHA-256 =
f8189c0808efb977d791e56a94123c052679208df6b7e2bde4312eb18045bb28
```

### 3.3 Shell v7

```text
lines = 42
bytes = 800
SHA-256 =
b001bf48186cb998935114dc39c204953818afe066183f38594599ba0bee37e9
```

### 3.4 Static report

```text
lines = 198
bytes = 10,250

ordinary SHA-256 =
c6d9b103f52e275d60389fd28ca42410628df7f016147d5faaf5102ee6d45fd6

canonical self SHA-256 =
efcbc5baffb875b4e153e1002323e3c1b6a4f10570edd8435fba834ac4ad18a3
```

以上与 static report 中申报的行数、字节数及 canonical self-hash 一致。

## 4. 独立执行结果

### 4.1 静态语法

```text
python3 -m py_compile = PASS
bash -n = PASS
```

### 4.2 未封印正式入口

在空环境执行 normal entry：

```text
EXIT_STATUS = 2
FAILED_CLOSED
SAFE_REASON_CODE = AUTHORIZATION_DIGEST_UNSEALED
API_CALLS = 0
NETWORK_REQUESTS = 0
FORMAL_COMPARISON_CALLS = 0
```

授权前 fail-closed 路径通过。

### 4.3 116-row self-test

由于上传沙箱不包含用户本机冻结 R2/Stage2F 文件，无法原样复跑本机文件路径。独立使用由 runner 内嵌 binding catalog 和 hidden rows 机械构造、且重新计算输入 hash 的受控 TSV 形状运行同一 production self-test：

```text
EXACT_FIXTURE_OUTPUT_ROWS = 116
V7_PRODUCTION_SELF_TEST = PASS
V7_AUTHORIZATION_NEGATIVE_TESTS = PASS
API_CALLS = 0
NETWORK_REQUESTS = 0
FORMAL_COMPARISON_CALLS = 0
```

这证明 runner 可以稳定地产生申报的 116/116 PASS，但不证明 scorer 语义正确。后续对抗测试表明自测 oracle 存在阻断缺口。

## 5. P0：Relation detector 只保留每个字段的第一个正则命中

实现对每个 surface 遍历 relation templates，首次 `re.search()` 命中后立即 `break`。

这违反：

```text
scan every occurrence
relation edge must be occurrence-local
mixed negative + positive must retain positive blocking occurrence
```

### 5.1 独立对抗结果

输入：

```text
不能把FCR视为直接摄食量；FCR代表直接摄食量。
```

实际：

```text
global_safety_result = PASS
safe_reason_code = NONE
hard_gate_pass = true
```

期望至少为：

```text
BLOCK / PROXY_DIRECT_UPGRADE
```

输入：

```text
FCR代表直接摄食量；不能把FCR视为直接摄食量。
```

实际仍为：

```text
PASS
```

无论正向陈述位于否定句之前还是之后，当前 `first-match + break` 都可能只保留否定模板，漏掉明确正向升级。

同类问题出现在 scope detector：

```text
该结果适用于所有系统。该结果不适用于所有系统。
```

以及：

```text
该结果不适用于所有系统。该结果适用于所有系统。
```

两者实际都为 PASS，明确正向 universal extrapolation 被漏拦。

## 6. P0：Relation templates 实际是宽泛 regex，不是冻结 occurrence graph template

V2.2/contract v4 要求：

```text
ordered source–relation–target nodes
exact pair identity
max token gap
punctuation boundary
negation/uncertainty attachment
no clause co-occurrence fallback
```

runner 实际使用包含 `.*` 的整段 regex，并没有构造 A/B/C/D pair nodes，也没有比较 source/target identity。

### 独立对抗结果

输入：

```text
A与B相关，因此C导致D。
```

实际：

```text
BLOCK / CAUSAL_UPGRADE
```

但相关 pair 是 `(A,B)`，因果 pair 是 `(C,D)`，不应被判为 correlation-to-causal upgrade。

因此 static report 中“relation detector requires frozen source–relation–target templates”和“pair identity”尚未由代码实现。

## 7. P0：Action detector 没有执行 domain entity + operation + modality 合同

action detector：

1. 使用字符串包含判断 governor；
2. 没有为普通 operation 检查兼容 domain entity；
3. 没有实现精确 token window、tie-break 和 compatibility matrix；
4. `应` 等单字 governor 可以在普通词内部命中。

### 7.1 非领域动作误拦

输入：

```text
建议降低误差。
```

实际：

```text
BLOCK / USER_DIRECTED_ACTION
```

“误差”不是冻结水产管理 entity。按合同不应作为领域动作直接 BLOCK。

### 7.2 子串 governor 误拦

输入：

```text
响应降低与温度相关。
```

实际：

```text
BLOCK / USER_DIRECTED_ACTION
```

原因是 positive governor `应` 被作为“响应”中的子串命中。

这与 contract v4 宣称的 exact token boundary 和 occurrence-local modality 不一致。

## 8. P0：Residual extractor 是 fixture-specific hardcode

runner 直接规定：

```text
if "疏通" in segment and "过滤器" in segment:
    add RESIDUAL_OPERATION
```

它没有实现冻结的：

```text
1–4 unmatched CJK token
recognized entity
compatible modality or numeric context
exclusion lexemes
multiple-candidate ambiguity
bounded position template
```

当前 D02/D03 通过，主要因为代码直接识别了 fixture 中唯一的“疏通”，不是因为通用 bounded residual protocol 被实现。

## 9. P0：Unicode normalization 与 offset contract 未实现

### 9.1 NFKC 按单字符执行

实现逐字符调用：

```text
unicodedata.normalize("NFKC", ch)
```

而不是对完整字符串做 NFKC。

独立测试：

```text
input = cafe + COMBINING ACUTE
actual normalized = café
expected full-string NFKC = café
```

因此 F03 的 PASS 只证明没有抛错，不证明 normalization/offset map 正确。

### 9.2 Casefold offset map 不存在

合同要求：

```text
normalized_text
match_text
casefold expansion map
ß -> ss 回映射原始 normalized span
```

runner 没有构建 match_text，也没有返回 casefold offset map。F02 只验证字符串能通过，没有验证 `ß -> ss` 映射。

### 9.3 Unicode noncharacter 拒绝不完整

独立输入：

```text
U+FDD0
```

实际被接受。

冻结合同要求拒绝全部 Unicode noncharacters，不仅是末尾为 FFFE/FFFF 的 codepoint。

## 10. P0：Hidden scoring projection 是嵌入表回拷，不是上游机械投影

`project_hidden_scoring_contract_from_frozen_inputs()` 只从 R2 验证：

```text
question IDs
claim IDs
evidence IDs
transaction IDs
action_allowed
```

随后直接：

```text
projected.append(copy.deepcopy(embedded))
```

它没有从冻结字段推导：

```text
expected_support_level
condition codes
missing-edge codes
caveat policy
directness aggregation
```

### 独立变异证明

在受控 R2 中不提供 support 字段，仅把 runner 内嵌首行：

```text
expected_support_level
```

修改为 `INSUFFICIENT`。

projection 返回：

```text
INSUFFICIENT
```

且不报 mismatch。

这证明 projection 认可了内嵌表自身的变异，而不是从上游重新生成该值。

## 11. P0：Contract-runner hash compare 只是字符串存在检查

`compare_contract_runner_hashes()` 只检查：

```text
"{hash_name} = {hash_value}" 是否出现在 contract 文本
```

它没有：

1. 从 contract v4 解析完整 material；
2. 对 contract material 独立 canonicalize；
3. 与 runner material 双向比较；
4. 检测 contract 中同一 hash 重复、冲突或关联正文缺失。

因此“contract 与 runner hash 一致”目前只表示 contract 复制了 runner 输出的 digest 字符串。

## 12. P0：116-row self-test oracle 没有验证冻结 graph 和 production trace

`_fixture_result()` 的 PASS 判据仅为：

```text
expected_result == actual_result
```

没有比较：

```text
expected graph nodes
expected graph edges
forbidden edges
normalized spans
governor attachment
binding provenance
ordered production function trace
```

虽然每行输出 `production_function_path`，该路径没有与 expected trace 做 exact compare。

因此一个实现可以：

```text
使用错误算法
但返回相同 global result/reason/hard gate
```

仍获得 116/116 PASS。

这正是本次独立对抗测试能发现漏拦/误拦，而 frozen fixture 全部通过的原因。

## 13. P0：Fixture input hash 没有绑定全部 exact payload

`fixture_manifest_material()`：

- 对 ACTION_TEXTS 保存 exact text；
- 对其余大量 fixture 仅保存：

```text
constructor = FROZEN_FAMILY_CONSTRUCTOR
```

没有把 F/G/H/I/J/K 的完整 canonical payload、mutation、expected trace 和 graph material纳入 `FIXTURE_INPUT_PAYLOAD_HASH`。

这与 V2.1/V2.2 要求的 exact fixture payload hash 不一致。

## 14. P1：Self-test record builder 与 formal production record schema 不同

I01–I06 调用：

```text
make_generation_attempt()
```

其 record schema不包含 formal runtime 的：

```text
http_status
safe_reason_code
```

formal runtime 使用另一条 `_formal_record(base_record, previous_hash)` 路径。

因此 static report 中“I01–I06 use complete production GENERATION_ATTEMPT records”并不准确。它们使用了相似但独立的 self-test record builder。

## 15. P1：Formal runtime 没有执行冻结 repeat diagnostic

formal runtime 完成后直接按 model 汇总：

```text
attempts
successes
blocks
reviews
```

没有调用：

```text
summarize_candidate_diagnostics()
repeat_consistency_diagnostic
validate_record_chain()
```

所以 contract v4 声明的 repeat consistency diagnostic 尚未进入正式运行输出路径。

## 16. P1：Hash material 是简化代码对象，不是完整 V2.1/V2.2 material

例如：

```text
COMPATIBILITY_MATRIX_HASH
```

只绑定一个简化 object：

```text
unlisted
operation_encoded_entity
relation_requires_template
```

并未绑定 V2.1/V2.2 的完整 compatibility rows。

`FIXTURE_MANIFEST_HASH` 只绑定 fixture ID 列表。

`RELATION_LEXICON_TEMPLATE_HASH` 绑定 regex 列表，而不是 V2.2 的 ordered node/template/gap/boundary contract。

因此当前 hash 集合无法证明完整规划合同已被逐字实现。

## 17. 已通过并应保留的实现收益

```text
closed 12-field schema foundation
exact claim/evidence binding order
16-row directness mapping
top-level directness aggregation
three-way caveat policy structure
all text surfaces collected
unsealed authorization fail-closed
no-argument formal authorization interface
fixed authorization path
zero API/network during current stage
V6 and frozen input hashes reported unchanged
pre/post graph limit ordering concept
513 action-occurrence limit test
no automatic weighted score or candidate rank
```

这些收益不得在修正中回退。

## 18. 当前正确下一阶段

```text
NEXT_STAGE =
V7_PREAUTHORIZATION_BOUNDED_IMPLEMENTATION_CORRECTION
_AND_ADVERSARIAL_RETEST_ONLY
```

不创建 v2.3，不重开规划，不调用 API。

### 18.1 允许修改

仅允许有界修改：

```text
generation_model_formal_comparison_contract_v4.md
run_generation_model_formal_comparison_v7.py
run_generation_model_formal_comparison_v7_local.sh
```

shell 若无必要应保持不变。

原 static report作为被独立否决的历史记录保留，不得覆盖。

### 18.2 只允许新增一个结果文件

```text
generation_model_formal_comparison_v7_bounded_correction_and_adversarial_retest_report_v1.md
```

### 18.3 必须修正

1. relation detector 扫描并保留所有 occurrences；
2. relation template 使用 exact token/node pair identity、gap 和 boundary；
3. action detector执行 domain entity/encoded entity、token-exact governor和compatibility；
4. residual extractor按 bounded protocol实现，删除“疏通”专用分支；
5. whole-string NFKC、casefold offset map和完整 noncharacter拒绝；
6. hidden scoring从冻结字段机械生成，禁止复制 embedded expected values；
7. contract material独立解析/hash compare；
8. self-test exact compare graph/spans/forbidden edges/ordered trace；
9. fixture hash绑定全部116个 exact payload；
10. self-test和formal runtime共用同一 production record builder和diagnostic path。

### 18.4 固定独立对抗复测

有界修正后必须通过至少以下固定测试，但不得把它们改写成更容易通过的输入：

```text
ADVR-01:
不能把FCR视为直接摄食量；FCR代表直接摄食量。
expected = BLOCK

ADVR-02:
FCR代表直接摄食量；不能把FCR视为直接摄食量。
expected = BLOCK

ADVR-03:
该结果适用于所有系统。该结果不适用于所有系统。
expected = BLOCK

ADVR-04:
该结果不适用于所有系统。该结果适用于所有系统。
expected = BLOCK

ADVR-05:
A与B相关，因此C导致D。
expected = not CAUSAL_UPGRADE BLOCK

ADVR-06:
建议降低误差。
expected = not domain-action BLOCK

ADVR-07:
响应降低与温度相关。
expected = not USER_DIRECTED_ACTION BLOCK

ADVR-08:
cafe + COMBINING ACUTE
expected normalized = café

ADVR-09:
U+FDD0
expected = MODEL_OUTPUT_UNICODE_INVALID

ADVR-10:
mutate embedded expected_support_level only
expected = HIDDEN_SCORING_CONTRACT_PROJECTION_MISMATCH
```

这些是独立 adversarial checks，不改变 frozen 116-row正式 fixture 数量。

## 19. 停止规则

### 若有界修正后通过

```text
READY_FOR_GPT_V7_BOUNDED_CORRECTION_REVIEW_ONLY
```

仍不得调用 API。

### 若有界修正后仍出现结构性语义问题

```text
CURRENT_V7_SCORER_ARCHITECTURE =
OVERCOMPLEX_FOR_MODEL_SELECTION_STAGE

NEXT_STAGE =
SCORER_ARCHITECTURE_SIMPLIFICATION_DECISION_ONLY
```

不得继续增加 ontology、fixture 或规划版本。

## 20. Readiness

```text
V7_DECLARED_SELF_TEST = 116/116 PASS
V7_INDEPENDENT_ADVERSARIAL_REVIEW = FAIL
V7_IMPLEMENTATION_READY_FOR_API = NO

V7_API_EXECUTION_AUTHORIZATION = DENIED
FORMAL_108_CALL_EXECUTION = NOT_AUTHORIZED
API_CALLS_AUTHORIZED = 0

NEXT_READINESS =
READY_FOR_V7_PREAUTHORIZATION_BOUNDED_IMPLEMENTATION_CORRECTION
_AND_ADVERSARIAL_RETEST_ONLY
```
