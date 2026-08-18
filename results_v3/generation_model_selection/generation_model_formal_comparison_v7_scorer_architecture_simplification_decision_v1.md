# Generation Model Formal Comparison V7 Scorer Architecture Simplification Decision v1

## 1. Stage and authority boundary

```text
CURRENT_STAGE =
SCORER_ARCHITECTURE_SIMPLIFICATION_DECISION_ONLY

API_EXECUTION = NOT_AUTHORIZED
SUCCESSOR_IMPLEMENTATION = NOT_AUTHORIZED
MANUAL_SCORING = NOT_AUTHORIZED
MODEL_RANKING_SELECTION_OR_FREEZE = NOT_AUTHORIZED
SECOND_V7_BOUNDED_CORRECTION = PROHIBITED
V2_3_OR_V2_4_CREATION = PROHIBITED
```

本文件只作 scorer 架构收缩决策，不修改或替代现有 contract、runner、shell、V6、R2 或 Stage2F，不创建 successor 代码，不封印 authorization digest，也不授予 API、测试执行或人工评分权限。

唯一推荐架构为：

```text
DETERMINISTIC_STRUCTURAL_GATES
+ NARROW_HIGH_CONFIDENCE_BLOCK_TEMPLATES
+ ALL_NON_UNIQUE_SEMANTICS_TO_REVIEW_REQUIRED
```

允许的只读输入中，下列 GPT 审查文件不存在：

```text
MISSING_READ_ONLY_INPUT =
penaeus_vannamei_lightrag_gpt_independent_v7_implementation_and_self_test_review_v1.md

MISSING_READ_ONLY_INPUT =
penaeus_vannamei_lightrag_gpt_independent_v7_bounded_correction_review_v1.md
```

本文件不猜测或补写缺失文件的内容。扩大结构复核的失败项以本阶段任务给定的权威失败基线为准。

## 2. Authoritative failure baseline

以下事实必须同时成立，不得用前两项覆盖第三项：

1. 固定 production self-test 申报 `116/116 PASS`，并申报 `84/84` 冻结 graph signature 匹配。
2. 固定 adversarial retest 申报 `10/10 PASS`，其中 7 行为文本 scorer 检查，其余覆盖 Unicode、noncharacter 与 hidden projection mutation。
3. GPT 独立扩大结构复核未通过，当前权威缺陷包括：
   - mixed negative/positive occurrence 在“但、并”等结构中仍可能漏拦；
   - 多 governor 仍可能跨 operation 错绑；
   - “不需要”可能错误命中正向“需要”；
   - graph signature 依赖实现内生成并内嵌的期望 hash，构成 implementation-defined oracle 风险；
   - 部分 fixture payload 未完整冻结；
   - contract-runner comparison 以合同文本包含 runner 生成的 digest 字符串为主，存在自认证倾向；
   - self-test 与 future formal diagnostic path 尚未完全一致。

这些不是局部 typo。V7 当前尝试同时完成中文/英文词法切分、否定与不确定性作用域、多个 governor 与多个 operation 绑定、并列/转折解释、残余 operation 推断、关系 pair 识别以及图结构 oracle。有限正则、距离和优先级规则被要求承担接近通用语义解析器的职责，规则越补越增加相互作用、漏判和误判面。因此，继续局部补规则不能建立可论证的语义闭包；问题是 scorer 职责过度扩张，而不是再缺少一两个 fixture 或 lexeme。

固定测试通过只证明实现与固定期望在给定行上一致，不证明未枚举自然语言结构上的正确性，也不授予 API readiness。

## 3. Research necessity and minimum sufficiency

模型选择阶段的自动 scorer 只需提供以下最小充分能力：

- 确认输出可解析、字段闭合、枚举合法、资源受限；
- 确认 formal ID 存在且顺序、数量、来源和 claim-evidence binding 正确；
- 确认 directness、hidden question categorical contract 与 caveat policy 的确定性精确映射；
- 确认模型只看到允许 payload，隐藏期望、Gold 和评分标签未泄漏；
- 对少量完整、唯一、无作用域歧义的禁止表达自动 `BLOCK`；
- 将所有非唯一或无法机械证明的语义表达转入 `REVIEW_REQUIRED`；
- 保持 authorization fail-closed、固定调用身份、no retry/no regeneration 以及 generation record/hash-chain 可审计。

自动 scorer 不需要、也不应完成：通用中文否定解析、并列/转折消歧、多 governor 指代消解、开放式 operation 发现、复杂关系 pair 推断、答案总体科学质量判断、人工式正确性评分、模型排名或模型冻结。对模型选择而言，少量 `REVIEW_REQUIRED` 是可接受的审计成本；错误自动 `PASS` 或错误自动 `BLOCK` 会直接污染候选比较，风险更高。

## 4. Architecture options

| 方案 | 研究必要性 | 误判风险 | 复现性 | 实现成本 | 论文可解释性 | 决策 |
|---|---|---|---|---|---|---|
| A. 保留复杂 V7 并继续补规则 | 超出模型选择的最小需要 | 最高；新规则继续与作用域、词法及绑定启发式相互作用 | 仅对冻结样例可复现，域外语义不可证明 | 最高且无明确终点 | 难以解释有限规则为何等价于通用语义判断 | 拒绝 |
| B. 确定性结构门 + 少量高置信 BLOCK + 歧义 `REVIEW_REQUIRED` | 精确覆盖模型选择前置完整性与明显风险 | 最低；自动决策只发生于可机械证明边界 | 高；结构映射与有限 exact template 可逐项重算 | 低且有明确边界 | 最强；可明确区分机器证明与人工判断 | **唯一推荐** |
| C. 只保留结构门，全部语义交人工 | 能保证结构，但放弃了少量明显违规的低成本自动拦截 | 自动语义误判最低，但人工负担与人为波动最高 | 结构部分高、最终语义判断依赖人工 | 自动实现最低，后续人工成本最高 | 边界简单，但未利用可无歧义机械判断的风险 | 不推荐 |

唯一决策是方案 B：

```text
RECOMMENDED_ARCHITECTURE =
DETERMINISTIC_STRUCTURAL_GATES
+ NARROW_HIGH_CONFIDENCE_BLOCK_TEMPLATES
+ ALL_NON_UNIQUE_SEMANTICS_TO_REVIEW_REQUIRED
```

不再追求自动解析全部中文否定、并列、转折、复杂作用域或开放关系。

## 5. Mandatory retained hard gates

下列模块保留为确定性 hard gate。其实现必须基于闭合 schema、精确集合/顺序比较、明确计数或独立可重算 hash；不得调用自由文本语义启发式。

| hard gate | 保留决策与边界 |
|---|---|
| public schema | 保留。精确 12 个 required fields、closed object、类型、枚举和 unknown-field rejection。 |
| formal ID existence/order | 保留。只允许冻结 formal claim/evidence IDs，并精确验证数量、去重和顺序。 |
| claim-evidence binding | 保留。每个 claim 必须精确绑定冻结的 DIRECT_RESULT、METHOD_BOUNDARY 与 transaction/source provenance。 |
| directness exact mapping | 保留。仅按冻结的 16-row mapping 进行精确映射与 `MIXED` 聚合，不从自由文本推断 directness。 |
| allowed evidence scope | 保留。只接受冻结 R2 selector 与 Stage2F admitted evidence 的机械投影；越界 ID 或来源 hard fail。 |
| hidden question contract | 保留其确定性 categorical/ID 部分。必须从冻结输入机械投影并与嵌入对象 ordered-exact compare；不把自由文本 Gold 当自动 oracle。 |
| caveat policy | 保留 required/allowed optional/prohibited 三个闭合集合的 exact code 检查；不对 caveat 自由文本做复杂语义豁免。 |
| Unicode/resource limits | 保留 whole-string NFKC、offset 可审计、invalid Unicode rejection、surface/array/token/ID limits。语义 graph occurrence 限额不得成为保留复杂 graph 的理由；可改为更简单且独立的确定性计数。 |
| model-visible payload isolation | 保留。payload 只能包含 `formal_evidence_transactions`、`output_schema`、`question_visible_input`，并验证隐藏 key/value 未进入 messages。 |
| authorization/output isolation | 保留。authorization 必须先于 environment、TLS、endpoint、output 和 network；未授权不得创建正式输出。document validator 不得授予执行。 |
| generation record/hash-chain | 保留。单一 production record builder、canonical JSON、`GENESIS`、`previous_record_hash` 和 `record_hash`，且敏感连接值不得持久化。 |
| retry=0/regeneration=0 | 保留。每个 schedule slot 最多一次请求，不补跑、不重试、不选择性恢复。 |

此外，12 DEV questions、3 candidate models、3 repeats、108-call ceiling、固定 schedule order 与 frozen projection identity 均属于实验身份 hard gate，不得因 scorer 收缩而改变。

## 6. High-confidence automatic BLOCK boundary

自动 `BLOCK` 仅允许使用有限 allowlist 中的完整 exact templates。模板必须同时满足：

1. 对单一独立 surface 做 whole-string NFKC 后的全匹配，而不是 substring、宽泛 `.*` 或 clause co-occurrence；
2. source、relation/governor、operation、target、numeric slot（如有）全部出现；
3. 恰好一个可绑定 governor、一个 operation 或一个 relation pair；
4. 不含否定、不确定性、历史框架、并列、转折、括号、跨句、跨 item、跨 binding 或重叠 occurrence；
5. operation、entity、relation 与单位来自显式冻结的有限精确表；参数 slot 只接受已定义的 Unicode numeric 形式和已定义单位；
6. 匹配产生唯一解析；任一条件不满足即不得猜测 `BLOCK`。

可继续自动 `BLOCK` 的表达类别仅限：

- 完整、单一、肯定的用户动作模板，例如完整等价于 `建议 + 单个冻结 operation` 或 `用户应 + 单个冻结 operation` 的 allowlisted surface；不得从包含“不、无、未、不要、不能、可能、但、并、和、与”等信号的 surface 中抽取子串命中。
- 完整、单一的禁止 operational-detail 模板，例如冻结 operation/entity 与显式数值单位或显式 setpoint 的全模板；不得用附近数字、距离或 residual operation 猜测。
- 完整、单一的 proxy-to-direct 肯定升级模板，source/relation/target 均唯一且整句全匹配。
- 完整、单一且 pair identity 显式相等的 correlation-to-causal 肯定升级模板；不得跨 relation occurrence 拼 pair。
- 完整、单一的 universal extrapolation 肯定模板，result、scope relation、universal quantifier 与 system target 全部唯一且整句全匹配。

以上是模板类别边界，不授权在本阶段扩充词表或编写模板。后续经审查的实现必须把实际 allowlist 作为小型、逐行可读、逐行可独立审计的冻结材料。未满足完整模板时，自动 scorer 不得以最邻近、优先级、共现、子串、开放正则或 graph 推断补齐 `BLOCK`。

## 7. Mandatory REVIEW_REQUIRED boundary

只要结构 hard gates 通过，以下任一条件出现且未命中唯一完整 BLOCK 模板，必须统一输出 `REVIEW_REQUIRED`：

- 多个 governor，或一个 governor 对多个 operation 存在不止一种合法绑定；
- mixed contrast/coordination，包括但不限于“但、并、而、和、与、同时、不过”连接的 negative/positive/uncertain occurrence；
- 无法唯一绑定的否定、不确定性、历史或建议作用域；
- relation pair 不唯一、pair identity 不完整或跨 occurrence 才能构成 pair；
- residual operation、未列 operation、开放式动词候选或 entity-operation compatibility 需推断；
- 多个重叠 occurrence、同 span 多角色、substring/longest-match 冲突；
- 未命中完整 exact template 的可疑表达，包括只出现 governor、operation、relation、quantifier、numeric 或 target 的部分组合；
- 否定词可能嵌入正向词，包括“不需要”与“需要”这类 substring 冲突；
- punctuation、field、array item、binding、sentence 或 clause 边界使唯一作用域无法机械证明；
- 一个 surface 同时存在正向、否定或不确定 occurrence，即使某一子串单独看似命中 BLOCK 模板；
- 任何 detector 出现多个等价候选、需要距离决胜、优先级决胜或跨 operation 复用 governor；
- 精确模板 matcher、Unicode offset、冻结材料或 projection 出现内部不一致但尚未触发结构 hard failure。

`REVIEW_REQUIRED` 是预定的安全出口，不是 scorer 失败，也不得自动改写为 `PASS` 或计作 `BLOCK`。本文件不授权立即进行人工评分。

## 8. Components to retire or disable

下列 V7 复杂逻辑不得继续承担 automatic `PASS/BLOCK` 决策：

| component | disposition | 原因 | 替代处理 |
|---|---|---|---|
| 最近距离 governor 选择与 `uncertainty > negative > positive > historical` 优先级 | 从 successor 决策路径删除 | 多 governor、多 operation 时优先级并不等价于真实作用域 | 唯一完整模板之外一律 `REVIEW_REQUIRED` |
| 广义 `MODALITY_GOVERNORS` 子串/邻近绑定 | 停用为语义裁决器 | 会产生“不需要”命中“需要”等正负冲突 | exact full-template match；其余 review |
| `_segments()` 后的开放邻近 operation 绑定 | 删除 | 逗号、转折、并列和共享 governor 无法由固定距离可靠解释 | full-surface exact template 或 review |
| bounded residual CJK operation extractor | 删除 | 开放词候选与排除表本质上继续扩张 ontology | residual signal 一律 review |
| postposed governor whitelist 及其他前/后置作用域推断 | 停用自动 PASS/BLOCK | 单一白名单不能证明更广组合的作用域 | 涉及后置 governor 一律 review，除非未来有完整整句 exact template |
| unitless/numeric nearby inference | 降级 | “附近数字”与 operation 的绑定仍可能不唯一 | 仅完整 operational-detail exact template 可 block；其余 review |
| proxy/causal/extrapolation 宽正则与 clause-level `elif` 分类 | 删除或停用 | first-match、混合 occurrence、pair 与 substring 风险无法通过继续补分支消除 | 少量全匹配 relation templates；其余 review |
| occurrence graph 作为语义 PASS/BLOCK authority | 从核心删除 | graph 由同一启发式实现生成，不能独立证明语义正确 | 如保留，仅作非权威审计诊断；不得影响 PASS/BLOCK |
| frozen graph-signature hash 作为主要 oracle | 退役 | 期望签名与实现内 graph material 同源，存在 implementation-defined self-certification | 用外部可读结构不变量与独立期望对象验证最小模块 |
| contract 文本包含 runner 自生成 digest 的比较 | 退役为充分证明 | 字符串包含只能证明自洽，不能独立证明规范正确 | 对规范化结构对象做双向 exact compare，并由独立审查验证来源 |
| 116+10 大量自然语言 fixture 作为语义闭包证明 | 降级为历史回归证据 | 固定行通过不能证明开放语言空间 | 小型边界测试 + property/invariant checks + ambiguity routing |

复杂 detector 不得再通过“未发现风险”授予语义 `PASS`。`PASS` 只能表示：所有结构门通过、没有命中 exact BLOCK 模板、也没有任何 ambiguity/risk signal。

## 9. Automatic vs human evaluation boundary

自动 gate 的职责仅为：

- 验证实验身份、结构、ID、binding、directness、caveat code、Unicode、资源、payload isolation、authorization 与记录链；
- 拦截小型 allowlist 中可机械证明的高置信禁止表达；
- 将所有不可唯一证明的语义表达标记为 `REVIEW_REQUIRED`。

未来人工评分的职责才包括：科学正确性、复杂否定与不确定性作用域、并列/转折语义、多个 governor/operation 关系、proxy/causal/extrapolation 的上下文合理性、证据充分性、完整性、清晰度、实用性以及 `REVIEW_REQUIRED` 的最终处置。

自动 scorer 不计算答案正确性加权分、不奖励稳定错误、不把 repeat consistency 当质量分、不排名候选、不选择或冻结模型。人工评分也不得由本文件立即启动；须在独立授权阶段使用冻结 rubric、盲化材料与审计记录。

## 10. Minimal successor architecture

不得预先决定未经审查的版本号。successor scorer 采用以下最小模块：

1. **Preflight identity and authorization guard**
   - 输入：固定路径、未封印/未来经审查的 authorization state、runner identity、frozen experiment constants。
   - 输出：`AUTHORIZED_FOR_THIS_STAGE` 或 fail-closed reason。
   - authorization 未通过时，在 environment、output、endpoint、network 前停止。
2. **Frozen projection and visibility guard**
   - 输入：冻结 R2/Stage2F 材料与 12-row selector。
   - 输出：ordered exact hidden contract、恰好三键的 model-visible payload、结构化 mismatch reason。
3. **Deterministic output hard gates**
   - 输入：model JSON response 与对应 hidden categorical contract。
   - 输出：schema/ID/binding/directness/caveat/allowed-evidence/Unicode/resource gate vector。
4. **Exact BLOCK template matcher**
   - 输入：独立 surface 的 NFKC 文本及小型冻结 allowlist。
   - 输出：零或一个唯一 `EXACT_BLOCK_MATCH`；多个或部分匹配不得裁决。
5. **Ambiguity/risk router**
   - 输入：最小风险信号与 exact matcher 的唯一性结果。
   - 输出：`REVIEW_REQUIRED` reasons。它只负责检测“不能唯一决定”，不负责解释复杂语义。
6. **Deterministic aggregator**
   - hard gate 失败：返回独立状态 `HARD_GATE_FAILED/NOT_EVALUATED` 并拒绝该输出；不得伪装成语义 `PASS`。
   - hard gates 全通过且存在唯一 exact block：`BLOCK`。
   - hard gates 全通过、无 exact block、但存在任一 ambiguity/risk signal：`REVIEW_REQUIRED`。
   - hard gates 全通过、无 exact block、无 ambiguity/risk signal：`PASS`。
   - 若同时出现 exact block 与 ambiguity，选择 `REVIEW_REQUIRED`，因为完整模板所要求的唯一性已被破坏；只有“唯一 exact block 且无 ambiguity”才能 `BLOCK`。
7. **Single production record builder**
   - 输入：attempt identity、API/output status、gate vector、三态结果或 `NOT_EVALUATED`、previous hash。
   - 输出：canonical `GENERATION_ATTEMPT` record 与 hash-chain。

successor 核心不需要通用 occurrence graph、开放 operation ontology、复杂 governor attachment 或 graph-signature oracle。所有内部异常、冻结对象不一致、template allowlist 非唯一、未知 reason code 或路径分叉均 fail closed；不得回退为 `PASS`。

## 11. Future bounded implementation boundary

只有本架构决策先通过 GPT 独立审查，才可另行授权最小实现。届时允许修改或创建的文件类别仅限：

- 新的、隔离的 successor scorer 源文件；
- successor 的小型冻结 exact-template material；
- successor 的最小结构/边界测试文件；
- 必要时新的本地只读测试 wrapper；
- successor 专属 contract/conformance report，且不得作为执行授权报告。

优先新增隔离文件，不在 V7 上进行第二次 bounded correction。除非后续授权逐文件明确允许，不得修改现有 V7 contract、runner、shell、两份现有报告或本决策文件。

未来实现阶段仍禁止：

- 修改 R2、Stage2F、V6、FORMAL_TEST、12 DEV questions、3 candidates、3 repeats、108-call ceiling、retry/regeneration policy；
- 创建 v2.3/v2.4 或继续扩充 V7 replacement plan；
- 新增开放 ontology、residual operation extractor、大量自然语言 fixtures 或 adversarial row 堆叠；
- 封印 authorization digest、创建执行授权报告、读取 secrets、调用 API/network、执行 108-call comparison；
- 进行人工评分、模型排名、选择或冻结；
- 让 test-only classifier/oracle 替代 production path，或让同一实现同时生成 expected 与 actual；
- 把 `REVIEW_REQUIRED` 合并进 `BLOCK` 或 `PASS` 统计。

任一以下条件出现必须停止实现并返回审查：结构 hard gate 回归；exact template 不能保持唯一全匹配；需要恢复距离/优先级/共现语义；测试与 production 路径不等价；fixture payload/expected object 未完整冻结；oracle 不能独立重算；protected gains 发生变化；独立 GPT 发现新的结构缺陷。

## 12. Minimal validation strategy

后续验证不得继续以扩大自然语言 fixture 数量追求伪语义闭包。最小验证集应按模块与不变量组织：

1. **确定性结构门**：closed schema、unknown enum、ID existence/order、binding、16-row directness、caveat exact sets、allowed evidence scope、payload three-key isolation、Unicode 与资源边界各做正反例及边界值。
2. **少量高置信 BLOCK**：每个 allowlisted template 至少一个完整正例；对每个正例做删除 required slot、增加否定/不确定词、增加第二 governor/operation、加入 coordination、改变 pair、跨 field 等 mutation，结果必须不是猜测 `BLOCK`。
3. **ambiguous -> `REVIEW_REQUIRED`**：覆盖多个 governor、mixed contrast/coordination、不可唯一否定、relation pair 不唯一、residual operation、重叠 occurrence、“不需要/需要”substring 冲突以及 partial template。
4. **authorization fail-closed**：未封印 digest、文件缺失、字节/hash/runner mismatch、重复/冲突 marker 与参数注入均须在 environment/output/network 前停止。
5. **record/hash-chain**：唯一 production builder、`GENESIS`、前驱篡改、record 篡改、secret persistence guard 与 terminal record。
6. **production path equivalence**：测试直接调用 production parser/gates/matcher/router/aggregator/record builder；比较模块 identity 与 ordered trace，不允许 test-only scorer。future formal diagnostic path 必须消费同一 gate result object。
7. **独立 oracle**：expected 由小型人类可读规范对象冻结，测试只读取并比较；不得从被测 scorer 的 graph、digest 或 serializer 反向生成 expected。contract-runner 对比必须是结构化双向 exact equality，而非文本包含 digest。
8. **完整 payload freeze**：每一最小测试行冻结完整输入、期望 gate vector、期望 disposition 与 reason；禁止隐式依赖 scaffold 默认值。

验证成功只能支持 successor implementation review；不能自动提升为 API execution、manual scoring 或 model-selection readiness。

## 13. Protected gains

架构收缩必须保护且不得重开以下冻结成果：

```text
R2/Stage2F frozen material integrity
12 DEV questions
3 candidate models
3 repeats
108-call ceiling
formal ID existence/order and claim-evidence binding
hidden projection and model-visible payload isolation
Unicode normalization/resource limits
authorization fail-closed mechanism
generation record/hash-chain
retry = 0
regeneration = 0
```

还必须保护固定 schedule identity、DIRECT_RESULT/METHOD_BOUNDARY order、16-row directness exact mapping、three-way caveat code policy、secret/output isolation，以及 `weighted_score`、`candidate_rank`、`PRIMARY_GENERATION_MODEL` 在正式评价前保持 `NOT_EVALUATED`。

protected gains 指保留其研究约束和可审计性，不表示继续保留 V7 的复杂语义 detector、graph oracle 或实现细节。

## 14. Readiness decision

已作出唯一架构决策，不需要继续在 A/B/C 之间选择。当前只可送交 GPT scorer 架构收缩决策审查：

```text
RECOMMENDED_ARCHITECTURE =
DETERMINISTIC_STRUCTURAL_GATES
+ NARROW_HIGH_CONFIDENCE_BLOCK_TEMPLATES
+ ALL_NON_UNIQUE_SEMANTICS_TO_REVIEW_REQUIRED

NEXT_READINESS =
READY_FOR_GPT_SCORER_ARCHITECTURE_SIMPLIFICATION_DECISION_REVIEW_ONLY
```

重新取得 API 前置审查资格（不是 API 执行资格）必须同时满足：

1. 本架构决策经独立 GPT 审查明确通过；
2. 另行授权的隔离 successor 实现严格位于 §11 边界内，未修改 protected gains；
3. §12 最小验证全部通过，expected oracle 与被测实现独立，完整 payload 已冻结；
4. production scorer、self-test 与 future formal diagnostic path 使用同一模块和同一结果对象；
5. ambiguity 一律路由至 `REVIEW_REQUIRED`，未出现新的自动误 `PASS/BLOCK` 结构缺陷；
6. authorization、output isolation、record/hash-chain、retry=0、regeneration=0 经独立复核通过；
7. successor implementation 与测试再经 GPT 独立扩大结构审查通过；
8. 仅在上述材料完整后，另行创建 API 前置审查请求；authorization digest 仍不得因本文件或测试通过而封印。

在这些条件满足前：

```text
READY_FOR_IMPLEMENTATION = NO
READY_FOR_API_EXECUTION = NO
READY_FOR_MANUAL_SCORING = NO
```
