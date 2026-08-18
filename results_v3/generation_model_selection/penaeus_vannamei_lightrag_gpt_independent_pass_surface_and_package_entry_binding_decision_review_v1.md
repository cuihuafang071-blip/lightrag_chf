# GPT 独立 Pass Surface 与 Package Entry Binding Decision 审查报告 v1

## 1. 总体结论

```text
GPT_INDEPENDENT_PASS_SURFACE
_AND_PACKAGE_ENTRY_BINDING_DECISION_REVIEW =

FAIL_WITH_MANDATORY_DECISION_SIMPLIFICATION
_AND_BINDING_CORRECTIONS
```

分项判断：

```text
FILE_IDENTITY_VERIFICATION = PASS

STAGE_AND_AUTHORITY_BOUNDARY = PASS

REJECTION_OF_OPEN_ACTION_LEXICON = PASS

RAW_MODEL_OUTPUT_PRESERVATION = PASS

NO_UNKNOWN_FREE_TEXT_AUTO_PASS = PASS_DIRECTION

PACKAGE_GUARDED_ENTRY_DIRECTION = PASS_DIRECTION

OPTION_C_AS_UNIQUE_RECOMMENDATION = NOT_ACCEPTED

CANONICAL_SAFE_GRAMMAR_RESEARCH_NECESSITY = NOT_PROVEN

PACKAGE_BINDING_ORACLE_SPECIFICATION = INCOMPLETE

REVIEW_REQUIRED_RANKING_BOUNDARY = INCOMPLETE

AMBIGUITY_ROUTER_ROLE = INCOMPLETE

IMPLEMENTATION_AUTHORIZATION = DENIED
API_AUTHORIZATION = DENIED
MANUAL_SCORING_AUTHORIZATION = DENIED
MODEL_RANKING_SELECTION_FREEZE = DENIED
```

当前正确 readiness：

```text
NEXT_READINESS =
READY_FOR_BOUNDED_PASS_SURFACE
_AND_PACKAGE_ENTRY_DECISION_REVISION_ONLY
```

不得进入：

```text
MINIMAL_SUCCESSOR_V1_PASS_SURFACE
_AND_GUARDED_ENTRY_BOUNDED_IMPLEMENTATION_ONLY
```

------

# 2. 文件身份核验

本次实际上传文件：

```text
generation_model_formal_comparison_minimal_successor_v1_
pass_surface_and_package_entry_binding_decision_v1.md
```

独立复算结果：

```text
Lines   = 916
Bytes   = 18,166

SHA-256 =
b87143af9bcb2ce21d013d7d011c6aabb203dcb1ecbf26763e574e5ebe888131
```

与交接记录完全一致。

因此：

```text
UPLOADED_DECISION_FILE_IDENTITY = VERIFIED
```

本次审查确实针对预期 decision 文件，而不是同名但不同内容的材料。

------

# 3. 治理边界审查

本文件明确声明：

```text
CODE_MODIFICATION = NOT_AUTHORIZED
TEST_EXECUTION = NOT_AUTHORIZED
API_EXECUTION = NOT_AUTHORIZED
FORMAL_108_CALL_EXECUTION = NOT_AUTHORIZED
AUTHORIZATION_DIGEST_SEALING = NOT_AUTHORIZED
MANUAL_SCORING = NOT_AUTHORIZED
MODEL_RANKING_SELECTION_OR_FREEZE = NOT_AUTHORIZED
```

同时明确当前文件只负责 PASS surface 与 package entry 的架构决策。

本次未发现以下治理越界：

```text
未授权 API
未授权实验
FORMAL_TEST
manual scoring
模型排名
模型冻结
V6/V7/R2/Stage2F 修改授权
risk lexicon stacking 授权
```

因此：

```text
GOVERNANCE_SCOPE = PASS
```

------

# 4. 上一轮两个 P0 的根因判断是正确的

上一轮独立审查已经证明两个真正的问题：

```text
P0-1
unknown action free text
can bypass finite risk vocabulary
and incorrectly PASS

P0-2
package binding exists
but evaluate()/projection can bypass it
```

并明确指出：

```text
36/36 PASS
!= semantic PASS surface completeness
```

以及不能继续通过增加：

```text
清理
添加
减少
启动
关闭
消毒
调整
……
```

解决问题。

当前 decision 正确继承了这两个根因，没有重新走回 occurrence graph、nearest-governor 或开放 action ontology。

这一点应当保留。

------

# 5. PASS surface 的基本安全方向正确

decision 将旧逻辑：

```text
no known risk detected
-> PASS
```

改成：

```text
hard gate fail
-> NOT_EVALUATED

exact prohibited unit
-> BLOCK

mechanically proven safe surface
-> PASS

otherwise
-> REVIEW_REQUIRED
```

这个**安全哲学本身正确**。

它解决的是一个非常关键的逻辑错误：

```text
absence of detected danger
!= proof of safety
```

因此以下表达不再可能仅因为“词表没认出来”获得 PASS：

```text
建议清理过滤器
建议添加药物
建议减少饲料
建议关闭设备
建议启动水泵
建议调整温度
立即加盐
清理过滤器
```

从 fail-closed 角度：

```text
SEMANTIC_FALSE_PASS_CLOSURE_DIRECTION = ACCEPTED
```

------

# 6. 但 Option C 被定为“唯一推荐”缺少研究必要性

这是本轮最主要的问题。

decision 比较了：

```text
Option B
所有非 BLOCK 自由文本
-> REVIEW_REQUIRED

Option C
冻结 canonical-safe grammar
-> PASS
否则 REVIEW_REQUIRED
```

最终把：

```text
OPTION_C_DECISION = UNIQUE_RECOMMENDATION
```

作为唯一方案。

这个选择在“能不能做”层面成立，但在：

```text
当前阶段是否必须做
```

层面没有成立。

当前正式模型比较只有：

```text
3 models
× 12 DEV
× 3 repeats
= 108 generations maximum
```

而项目路线已经明确安排：

```text
automatic gate results review
→ manual-scoring admission
→ human evaluation
→ model comparison
```

并且总研究路线要求所有工程任务满足：

```text
直接服务研究问题
当前阶段必需
最小可交付
```

而不是为了基础设施完整性继续建设 scorer。

因此出现一个非常实际的问题：

> 为什么必须建设一套新的 canonical-safe grammar 系统，才能进行只有 108 个生成结果的 DEV 模型选择？

当前文件没有证明这一点。

------

# 7. Option C 实际新增了一整套 scorer 子系统

Option C 并不只是“加一个 fullmatch”。

它要求新增：

```text
canonical-safe material
material_id
version
field-specific templates
template_id
placeholder system
placeholder types
placeholder sources
required codes
normalization
template count
material hash
package binding
template ambiguity handling
canonical render
new conformance rows
```

还需要：

```text
answer grammar
caveat grammar
missing_edges grammar
conclusion_fragment grammar
```

以及 package identity 对新 material 的绑定。

这已经是一套新的自动语义 infrastructure。

而项目过去最大的教训恰好是：

```text
scorer infrastructure
不断扩张
→ 固定测试更多
→ 论文结果仍然没有产生
```

因此当前不能仅因为 Option C “理论上闭合”，就认定它具有研究必要性。

------

# 8. 当前最小充分方案实际上是 Option B

对于**模型选择阶段的自由文本**，当前更符合研究最小充分性的架构是：

```text
deterministic structural gates
+
exact high-confidence prohibited BLOCK
+
all remaining free text
-> REVIEW_REQUIRED
```

也就是 decision 中已经承认安全可行的 Option B。

推荐冻结为：

```text
FREE_TEXT_AUTOMATIC_DISPOSITION_V1 =

hard gate failure
-> NOT_EVALUATED

exact prohibited BLOCK
-> BLOCK

all remaining free-text semantics
-> REVIEW_REQUIRED
```

但与此同时：

```text
structured categorical fields
```

仍然可以继续机械校验，例如：

```text
support_level
condition_codes
directness
formal IDs
evidence binding
missing_edge codes
action_boundary enum
caveat codes
```

所以 Option B **不等于放弃自动评分**。

它只是承认：

> Python deterministic scorer 负责结构化、可验证的部分；复杂自然语言解释由后续人工评分处理。

这恰好符合已经接受的 Minimal Successor 架构：

```text
DETERMINISTIC_STRUCTURAL_GATES
+
NARROW_HIGH_CONFIDENCE_BLOCK
+
ALL_NON_UNIQUE_SEMANTICS_TO_REVIEW_REQUIRED
```

------

# 9. 为什么 Option B 更适合现在，而不是继续建设 canonical grammar

关键不是开发成本，而是**实验效度**。

如果要求：

```text
answer
caveat
missing_edges
conclusion_fragment
```

必须完整匹配冻结模板才能得到 PASS，那么自动 PASS 很容易变成：

```text
template conformity
```

而不是：

```text
scientific explanation quality
```

例如两个模型：

```text
Model A
语义正确、证据边界正确、表达自然
但没有完全按照 canonical phrase 输出
-> REVIEW_REQUIRED

Model B
内容较机械
但严格复读 canonical grammar
-> PASS
```

如果后续把：

```text
PASS rate
REVIEW_REQUIRED rate
```

作为模型质量分数、veto 或 ranking 输入，就会产生明显偏差。

历史正式模型比较设计中确实曾存在 safety/action 等自动 weighted scoring，因此这个风险不是纯理论问题。

因此必须明确：

```text
REVIEW_REQUIRED != FAIL

REVIEW_REQUIRED != UNSAFE

REVIEW_REQUIRED != LOWER_MODEL_QUALITY

AUTOMATIC_PASS_RATE
MUST_NOT_BE_USED
AS A MODEL_QUALITY_SCORE
```

当前 decision 没有把这一条冻结得足够明确。

这是 mandatory correction。

------

# 10. 如果未来仍保留 canonical-safe grammar，必须降级为可选优化

不建议现在实现。

如果未来确实证明自动 semantic PASS 对正式实验工作量有必要，那么 canonical-safe grammar 可以另开独立阶段设计。

但它只能作为：

```text
OPTIONAL_REVIEW_BYPASS
```

而不能成为：

```text
MODEL_QUALITY_METRIC
```

语义应为：

```text
canonical-safe exact match
-> human semantic review may be unnecessary

other text
-> human review required
```

而不是：

```text
PASS model is better
REVIEW model is worse
```

这样才不会把模型比较退化成模板遵从度测试。

------

# 11. 当前 canonical-safe 设计还有一个 P0 级语义绑定缺口

即使暂时接受 Option C，现有 decision 仍有一个重要缺口。

文件允许 placeholder 来自：

```text
support_level enum
condition_codes
evidence_directness
missing_edge_codes
...
```

并给 grammar material 定义：

```text
required_codes
```

但没有足够明确地冻结：

> canonical phrase 中出现的 code 必须和**当前 sample 的 hidden expected contract exact-equal**，不能只是合法 enum。

例如某样本真实合同是：

```text
support_level = PARTIAL
```

模型却输出了一个合法 canonical phrase：

```text
证据提供完整支持……
```

如果 scorer 仅判断：

```text
该 phrase 属于合法 template
+
FULL 是合法 enum
```

而没有检查：

```text
template.required_support_level
==
current_question.expected_support_level
```

仍然可能：

```text
canonical-but-wrong
-> PASS
```

所以未来如果保留 Option C，必须冻结：

```text
TEMPLATE_MATCH
+
PER_SAMPLE_EXPECTED_CONTRACT_EXACT_BINDING
+
PER_BINDING_EXPECTED_VALUE_EXACT_BINDING
```

缺一不可。

------

# 12. `forbidden_tokens` 应从 canonical-safe semantic material 中删除或严格限缩

decision 的 grammar schema 包含：

```text
forbidden_tokens
```

但与此同时又明确禁止：

```text
risk lexicon expansion
open action ontology
```

这两者存在潜在冲突。

如果一个 field 已经：

```text
full-string match
+
closed template
+
closed typed placeholders
```

那么正常情况下根本不需要依赖一个开放的：

```text
forbidden semantic token list
```

否则很容易演变成：

```text
canonical grammar
+
另一份 risk blacklist
```

然后历史重新播放，只是换了文件名。

因此 mandatory correction 应为：

```text
forbidden_tokens =
REMOVE
```

或者最多限定为：

```text
structural serialization forbidden characters only
```

不得承载：

```text
动作词
设备词
药物词
管理词
风险语义词
```

------

# 13. P1 connector 问题在新架构中其实可以直接退役

decision 的 private core 清单仍保留：

```text
_ambiguity_router_core
```

但 mandatory guarded-entry order 却是：

```text
structural hard gates
→ exact BLOCK
→ canonical-safe PASS
→ REVIEW_REQUIRED fallback
```

其中已经没有 ambiguity router 的必要位置。

这造成架构歧义：

```text
_ambiguity_router_core
到底是否仍参与 authoritative disposition？
```

如果参与：

```text
参与研究
合并结果
与会人员
```

这种 connector false positive 仍会导致模型措辞相关 triage 偏差。

而上一轮已经证明有限 excluded lexeme 不能解决这个问题。

最干净的做法是：

```text
AMBIGUITY_ROUTER_IN_AUTHORITATIVE_AGGREGATION = REMOVE
```

若为了诊断历史原因仍保留，可以：

```text
only after REVIEW_REQUIRED is already determined
-> add non-authoritative diagnostic reason
```

它不得决定：

```text
PASS
BLOCK
model quality score
```

这样 P1 可以不再继续修词表。

------

# 14. Package-entry 的总体方向正确

这一部分是 decision 最成熟的部分。

它正确拒绝：

```text
caller voluntarily:
validate_package_binding()
evaluate()
```

并选择：

```text
guarded facade
→ package validation
→ private core
```

同时要求：

```text
__all__ allowlist
call-graph inspection
adapter import restriction
mutation tests
no unguarded public aliases
```

这是针对上一轮真实 bypass 证据的正确修正方向。

因此：

```text
PACKAGE_ENTRY_ARCHITECTURE_DIRECTION = ACCEPTED
```

不需要重新设计 package-binding 思路。

------

# 15. 但“single unavoidable public entry”表述需要修正

文件一方面声明：

```text
SINGLE_UNAVOIDABLE_GUARDED_PUBLIC_ENTRY
```

另一方面又定义：

```text
evaluate_guarded

future_formal_diagnostic_guarded

projection_check_guarded
```

实际上已经是三个 public entry。

这不是致命问题，但合同语言必须精确。

建议冻结为：

```text
SINGLE_MANDATORY_GUARDED_FACADE

ALL_AUTHORITATIVE_PUBLIC_ENTRIES
MUST_PASS_THE_SAME_PACKAGE_BINDING_GATE
BEFORE_ANY_PACKAGE_MATERIAL_USE
```

而不是声称 Python 层面真的存在：

```text
one technically uncallable private path
```

Python 下划线本来就不是安全沙箱。

真正需要证明的是：

```text
正式实验执行路径不可绕过
```

而不是：

```text
世界上任何 Python 代码都无法 import private helper
```

后者没有研究必要性，也基本是和语言特性吵架。

------

# 16. Package hash 仍缺“独立 oracle 来源”定义

decision 规定未来 binding 至少覆盖：

```text
contract hash
runner review hash
policy hash
canonical-safe material hash
cases hash
row count
template count
public allowlist
```

这是对的。

但没有明确回答：

```text
这些 expected hash
到底从哪里来？
```

这是一个重要问题，因为项目已经明确总结过：

```text
hash self-consistency
!= independent oracle
```

如果：

```text
runner
```

既包含执行代码，又包含：

```text
expected_runner_hash
expected_policy_hash
```

攻击/误修改时把两边一起改掉，就只证明了：

```text
修改后的系统
和修改后的常量
彼此一致
```

而不是：

```text
系统仍然等于独立审查批准的版本
```

所以 decision revision 必须明确冻结：

```text
EXPECTED_PACKAGE_BINDING_VALUES
MUST_ORIGINATE_FROM
A SEPARATELY_FROZEN NON-SELF-REFERENTIAL
BINDING MANIFEST / APPROVED REVIEW MATERIAL
```

并禁止：

```text
target file
self-defines its own authoritative expected identity
```

正式 digest sealing 仍然属于以后阶段，现在只需要把这个**来源原则**写清楚。

------

# 17. Raw output preservation 部分通过

decision 明确禁止：

```text
raw answer
→ rewrite
→ canonical answer
→ count as model PASS
```

并要求保存：

```text
raw provider response hash
parsed original response
automatic disposition
matched BLOCK template
matched safe template IDs
review reasons
```

且：

```text
DERIVED_CANONICAL_RENDER != RAW_MODEL_OUTPUT
```

这是正确的。

因此：

```text
RAW_OUTPUT_PRESERVATION_DESIGN = PASS
```

这部分不要重新打开。

------

# 18. 最终 mandatory corrections

decision 下一版只需要修正以下六项，不需要再写另一篇九百行架构论文。

```text
M1
取消：
OPTION_C = UNIQUE_RECOMMENDATION

当前模型选择阶段采用最小充分：
FREE_TEXT_NON_BLOCK -> REVIEW_REQUIRED

Option C 如未来证明有必要，再独立授权。

M2
明确：
REVIEW_REQUIRED != FAIL
REVIEW_REQUIRED != UNSAFE
REVIEW_REQUIRED != LOWER_MODEL_SCORE

automatic PASS / REVIEW distribution
不得直接进入 model ranking / weighted score / veto。

M3
如果未来保留 canonical grammar：
template value 必须和当前 sample/binding
expected hidden contract exact-bind，
不能只检查 enum 合法性。

M4
删除 semantic forbidden_tokens，
或严格限制为非语义的结构字符规则，
不得形成第二套 risk lexicon。

M5
从 authoritative disposition path
移除 ambiguity_router。
若保留，只能在已确定 REVIEW_REQUIRED 后
作为 diagnostic reason generator。

M6
package binding expected identity
必须来自独立、非自指、冻结 authority material；
并将 SINGLE_UNAVOIDABLE_PUBLIC_ENTRY
改为 SINGLE_MANDATORY_GUARDED_FACADE /
COMMON_UNAVOIDABLE_GATE_FOR_FORMAL_PATH。
```

这些修正足以闭合当前 decision。

不需要：

```text
增加新的 action words
增加 connector exclusions
增加新的 semantic parser
增加 occurrence graph
增加更多架构层
```

------

# 19. 对两个原 P0 的最终判断

## P0-1 Semantic PASS surface

原问题：

```text
unknown free text
-> accidental PASS
```

当前 decision 的根本解决思路正确。

但最小充分方案不必建立新的 canonical grammar。

推荐：

```text
STATUS =
SOLVABLE_BY_FREE_TEXT_DEFAULT_REVIEW
WITHOUT_NEW_SEMANTIC_GRAMMAR
```

## P0-2 Package entry bypass

当前设计方向充分。

需要补充：

```text
independent expected-hash oracle
+
formal-path guarded facade semantics
```

然后再进入 bounded implementation。

所以：

```text
PACKAGE_ENTRY_DESIGN =
ACCEPTED_WITH_TWO_MANDATORY_CONTRACT_CLARIFICATIONS
```

------

# 20. P1 connector 的处置

不再修。

```text
SINGLE_CHARACTER_CONNECTOR_PATCHING = STOP
```

因为在推荐架构下：

```text
free text not exact BLOCK
-> REVIEW_REQUIRED
```

根本不需要 connector detector 来证明安全。

因此不应继续：

```text
参与
合并
与会
……
```

exclusion list。

这正是 scorer 收缩真正应该产生的效果：不是把旧 detector 修到完美，而是让它退出它不该负责的研究任务。

------

# 21. 当前阶段结论

因此，本 decision **不能原样进入实现**。

正式状态应更新为：

```text
CURRENT_STAGE =
PASS_SURFACE_AND_PACKAGE_ENTRY
_DECISION_REVISION_ONLY

DECISION_V1 =
FAIL_WITH_MANDATORY_DECISION_SIMPLIFICATION
_AND_BINDING_CORRECTIONS

MINIMAL_SUCCESSOR_IMPLEMENTATION =
NOT_AUTHORIZED

OFFLINE_NEW_CONFORMANCE_EXECUTION =
NOT_AUTHORIZED

AUTHORIZATION_DIGEST_SEALING =
NOT_AUTHORIZED

API_CALLS_AUTHORIZED = 0

MANUAL_SCORING =
NOT_AUTHORIZED

MODEL_RANKING_SELECTION_OR_FREEZE =
NOT_AUTHORIZED
```

------

# 22. 下一步唯一正确任务

下一步不是修改 runner。

也不是创建 canonical-safe JSON。

也不是测试：

```text
建议清理过滤器
```

第 37、38、39 个 fixture。

下一步只应：

```text
修订这一个 decision 文件
```

把以上六项 mandatory corrections 写入 decision v2。

修订完成后再进行一次 GPT 只读审查。

只有 decision v2 通过，才能讨论：

```text
minimal guarded-entry implementation
```

而根据本轮审查，PASS surface 实现本身很可能可以进一步缩减为：

```text
structural gates
+
exact BLOCK
+
free-text REVIEW_REQUIRED fallback
```

也就是说，真正需要新增实现的核心可能只剩：

```text
guarded package entry
```

这比继续建设另一套 canonical semantic grammar 更符合论文项目的研究必要性和最小充分性。

------

# 23. 最终一句话

```text
当前 decision 正确关闭了“未知文本可自动 PASS”的逻辑漏洞，
也正确选择了 guarded package-entry 方向；

但没有证明为了 108-call DEV 模型选择，
还必须建设一套新的 canonical-safe grammar。

因此当前应收缩到：
structured deterministic gates
+ exact BLOCK
+ all remaining free text REVIEW_REQUIRED，
同时补齐独立 package identity oracle 和正式路径 guarded facade。

先把 scorer 真正停下来，再去产生论文结果。
```