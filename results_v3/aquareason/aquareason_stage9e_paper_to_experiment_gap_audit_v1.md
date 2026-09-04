# AquaReason Stage 9-E Paper-to-Experiment Gap Audit V1

> AUDIT_MODE = READ / AUDIT / PRIORITIZE / DESIGN OPTIONS
> AUDIT_DATE = 2026-09-04
> PRIMARY_EVIDENCE = STAGE8_FROZEN
> NEW_EXPERIMENT_EXECUTION = PROHIBITED_IN_THIS_AUDIT

## 1. Executive Decision

本审计从“当前完整论文若立即投稿，最可能因哪些实验问题被审稿人拒绝”的角度，评估 E1–E10 的必要性、收益、负担和 post-hoc 风险。判断对象是当前 application AI method/mechanism paper，而不是一个通用 RAG、基础模型或生产控制系统。

当前论文可以继续，不需要重设计核心方法，也不需要重开 primary benchmark。Stage8 的 Run1、H1/H2/H3、六项 primary tests、Holm family 和所有正式结果必须永久保持冻结。任何后续工作只能标记为 SECONDARY、ROBUSTNESS、ABLATION、DIAGNOSTIC 或 EXTERNAL VALIDATION。

当前最主要的可补强缺口有两个。第一，B4 作为组合方法尚缺少利用现有记录完成的状态错误归因，导致“为什么动作改善”主要依赖结构解释而非量化诊断。第二，所有 provider 结果来自 DeepSeek-V4-Flash，B3/B4 方向是否依赖单一模型仍未检验。

审计结论是：

- E3 B4 state-error attribution 应列为 MUST_BEFORE_SUBMISSION。它直接服务核心机制解释，能够使用冻结输出与 hidden gold 完成，不需要新 API，也不改变任何 primary inference。
- E2 secondary-model RQ3-only replication 是收益/成本比最高的新 API 选项，列为 HIGH_VALUE_OPTIONAL，并纳入推荐 polish package。
- E1 full B0–B4 replication 有价值，但相对 E2 增加一倍 provider rounds，主要补充并非核心的 H1/H2 cross-model robustness，不应与 E2 同时执行。
- E4、E5 和 E9 更适合诚实保留为局限；E7、E8 和 E10 不应为当前论文启动。
- E6 只有在可从现有真实记录中形成独立、可审计的缺失状态 case 时才值得作为 supplementary diagnostic；若依赖不自然 synthetic case，应停止。

推荐 MINIMAL_EXPERIMENT_POLISH_PACKAGE = PACKAGE_A，即 E3 + E2。其新 API 预算为一次 secondary model 的 B3/B4 paired replication，共 128 provider rounds；E3 为 0 provider rounds。若资源或模型接入不允许，PACKAGE_C（E3 only + honest limitations）仍是可投稿的最低充分路径，但对 single-model reviewer concern 的防御较弱。

最终 Gate：

CURRENT_PAPER_CAN_CONTINUE = YES
CORE_METHOD_REDESIGN_REQUIRED = NO
PRIMARY_BENCHMARK_REOPEN_REQUIRED = NO
NEW_API_EXPERIMENTS_RECOMMENDED = YES
MINIMAL_EXPERIMENT_POLISH_COUNT = 2
EXPERIMENT_POLISH_BUDGET = MEDIUM

## 2. Current Paper Strength

当前论文已具备五项能够降低实验拒稿风险的基础。

第一，C1 的 Observation Evidence 具有明确的可审计合同。源行、pond/window 身份、工具版本和参数、结构化输出、QC/维护事件以及 source/evidence hash 被绑定，并允许独立 evaluator 复算。这比只展示 tool call 或语言解释更接近可复现的方法证据。

第二，H1 的冻结效果量较大。B0 与 B2 的 Structured Temporal Correctness 为 0.375 与 1.000，RD 为 +0.625，Holm-adjusted p 为 0.000011444091796875。工具路径的选择、参数、执行和结果一致性均通过检查。

第三，H3 的 B3/B4 比较在模型、case、原始观测、工具结果、知识语料、BM25、top-k、动作词表与两轮 budget 上匹配。Decision Accuracy 的 RD 为 +0.4375，Unsafe Answer Rate 的 RD 为 −0.40625，两项均通过冻结 Holm family。

第四，论文没有隐藏不利证据。H2 明确为 NOT_SUPPORTED，三个 RQ2 endpoint 均完整报告；B3 与 B4 的 GAR 均为 0/8；B4 每次运行的 3–4 个 schema failure 也保留在分母中。

第五，统计边界较清楚。Run1 是唯一 primary inference，Run2/Run3 仅用于稳定性；三次运行不合并为 N=96；pond-level bootstrap 与 leave-one-pond-out 仅作描述性稳健性；全部六项 primary p-value 使用同一 Holm FWER family。

这些强项意味着当前论文的主要问题不是“没有任何可信实验”，而是核心组合机制的归因深度和跨模型稳健性仍不足。补强应围绕这两个问题，不应借机改写 H2、修饰 GAR 或扩张方法版本。

## 3. Reviewer-Risk Map

| Risk ID | Likely rejection point | Core claim exposed | Severity | Best response type |
|---|---|---|---|---|
| R1 | 单一 generation model/provider，无法判断 H3 是否依赖特定模型的状态与 schema 行为 | C3、H3 的稳健性 | HIGH | E2 secondary cross-model robustness |
| R2 | B4 是双状态、prompt structure、优先规则和 controller 的组合，缺少状态错误对动作的量化归因 | C2、C3 的机制解释 | HIGH | E3 frozen-output diagnostic |
| R3 | 单一 FWI 数据源、4 个 formal pond、无外部数据验证 | 应用外部效度 | HIGH | 诚实边界；E5 仅作长期可选 |
| R4 | GAR 为 0/8，动作改进没有转化为有效回答 | 回答质量与实际价值 | HIGH | 主文显式限制；不得 post-hoc 修方法 |
| R5 | H1 对比存在一轮 B0 与两轮 B2 的 workflow imbalance | C1/H1 的归因精度 | MEDIUM_HIGH | 诚实表述；E4 仅在自然 control 存在时考虑 |
| R6 | Formal set 缺少 Observation CONFLICTING、Knowledge CONFLICT 和 INAPPLICABLE | C2 状态覆盖 | MEDIUM_HIGH | 条件式 E6 supplementary diagnostic |
| R7 | B4 schema compliance 仅为 29/32、28/32、28/32 | 方法稳健性与可实现性 | MEDIUM | 保留 error analysis；不调 primary prompt |
| R8 | Rights unresolved，妨碍 benchmark 复现与材料公开 | 可复现性与投稿合规 | HIGH | Data Availability + permission inquiry；非实验问题 |
| R9 | H2 使用有界 BM25 top-3 与小 corpus，普通 RAG 结论可能受配置限制 | H2 的解释范围 | MEDIUM | 保持负结果和范围；不做 outcome-driven tuning |
| R10 | 没有 human evaluation | 仅在声称 usefulness/fluency 时影响结论 | LOW | 当前无此 claim，不需要实验 |

R1 与 R2 是当前最适合用小规模补强直接降低的风险。R3、R4 和 R8 虽然严重，但分别受数据重建成本、方法版本边界与法律/许可流程约束，不能通过快速追加实验合理解决。

## 4. Experiment Gap Matrix

| Gap ID | Current manuscript weakness | Claim affected | Reviewer risk | Existing evidence | Proposed experiment | Paper benefit | Cost | Bias/post-hoc risk | Classification |
|---|---|---|---|---|---|---|---|---|---|
| E1 | 仅一个模型/provider，H1–H3 无完整跨模型复制 | 全部 RQ，重点 C3 | HIGH | 三次同模型重复；无跨模型证据 | 第二模型完整运行 B0–B4 一次 | 同时给出 H1/H2/H3 跨模型方向 | HIGH | MEDIUM | HIGH_VALUE_OPTIONAL |
| E2 | H3 可能依赖 DeepSeek-V4-Flash 的状态或 schema 行为 | C2、C3、H3 | HIGH | B3/B4 三次方向稳定，但仅单模型 | 第二模型只运行 B3/B4，32 cases | 以较低成本检验核心 selective-decision 方向 | MEDIUM | MEDIUM | HIGH_VALUE_OPTIONAL |
| E3 | 组合干预缺少状态错误到动作错误的定量分解 | C2、C3 的机制解释 | HIGH | 冻结 predicted states、gold states、controller action 与 schema flags 均存在 | A/B/C/D 四路径 counterfactual diagnostic | 直接解释 Observation、Knowledge、controller 与 schema 的贡献 | LOW | MEDIUM_HIGH | MUST_BEFORE_SUBMISSION |
| E4 | B0 一轮、B2 两轮，H1 不能隔离纯工具效应 | C1、H1 | MEDIUM_HIGH | 当前主文已披露 workflow comparison | B0-MATCHED 两轮无工具 control | 可能区分 extra interaction 与 tool result | MEDIUM | HIGH | LEAVE_AS_HONEST_LIMITATION |
| E5 | 单一 FWI 数据集、4 ponds、单一区域 | 外部效度 | HIGH | pond-disjoint internal formal set 与描述性 cluster robustness | 第二外部数据集验证 | 最大化数据与地域 generalization evidence | VERY_HIGH | MEDIUM | LEAVE_AS_HONEST_LIMITATION |
| E6 | 三个冻结状态在 formal set 中为零样本 | C2 状态覆盖、controller branch coverage | MEDIUM_HIGH | 现有数据有 254 组真实 duplicate conflicts；corpus 有 inapplicable claims，但 package-level gold 未建立 | 独立 supplementary diagnostic set | 检查未覆盖状态和分支，避免宣称全状态有效 | HIGH | HIGH | HIGH_VALUE_OPTIONAL |
| E7 | H2 受 bounded corpus/BM25 限制 | H2、Knowledge Evidence | MEDIUM | H2 是完整、透明的正式负结果 | embedding/reranker/hybrid/graph/扩 corpus/query rewrite | 可能改善 RAG 指标 | VERY_HIGH | VERY_HIGH | DO_NOT_DO |
| E8 | GAR 对 B3/B4 均为 0/8 | 回答质量与实际价值 | HIGH | 负结果已冻结且主文可见 | 调 answer prompt、增加阶段、repair/verifier | 可能形成新的 answer-generation method | VERY_HIGH | VERY_HIGH | DO_NOT_DO |
| E9 | B4 有 3–4 个 schema failure/次 | 实现稳健性 | MEDIUM | 失败类型、case ID 与 fail-closed 结果完整 | secondary schema-constrained generation test | 可减少格式错误，未必改善状态判断 | MEDIUM | HIGH | LEAVE_AS_HONEST_LIMITATION |
| E10 | 无专家/用户评分 | fluency、helpfulness、usefulness | LOW | 论文不主张这些人因端点 | human evaluation | 只对新增人因 claim 有益 | VERY_HIGH | HIGH | DO_NOT_DO |

## 5. E1–E10 Audit

### E1 — SECONDARY_MODEL_FULL_REPLICATION

**设计。** 在完全冻结的 32-case benchmark 上预先选定一个额外 generation model/provider，执行 B0、B1、B2、B3 和 B4 各一次。数据、case 顺序、工具、corpus、BM25、controller、metrics 和 evaluator 均保持不变。

**预算。** B0/B1 各 32 rounds，B2/B3/B4 各 64 rounds，总计 256 provider rounds。结果只能作为 cross-model secondary robustness，不进入原六项 Holm family，也不修改 H1/H2/H3。

**收益。** E1 可同时回答工具增益、RAG 负结果和双状态选择动作是否跨模型保持方向。若论文试图强调完整方法链的 model robustness，E1 的覆盖最完整。

**限制。** H1 与 H2 不是当前论文最脆弱的主张。H1 已有较强确定性工具证据，H2 必须保留为当前模型/协议下的负结果。为二者增加 128 个额外 rounds 的边际收益低于集中检验 H3。

**结论。** HIGH_VALUE_OPTIONAL，但被 E2 在当前投稿目标下支配。不同时执行 E1 与 E2。只有目标期刊明确要求全 baseline 跨模型复制，或作者计划将跨模型完整性升级为主要卖点时，才以 E1 替代 E2。

### E2 — SECONDARY_MODEL_RQ3_ONLY

**设计。** 预先选择一个支持所需 structured output/tool interaction 的第二模型/provider，仅运行 B3 和 B4。两者各为 32 cases × 2 rounds，共 128 provider rounds。

**公平性。** 必须固定同一 case、raw observation、tool trace、Knowledge Evidence、retrieved claim IDs、retrieval_available、controller、action vocabulary 和 evaluator。模型选择、版本、生成参数及停止规则应在看到结果前记录。

**收益。** E2 直接攻击 R1：B4 的动作改善是否只是 DeepSeek-V4-Flash 的特定输出习惯。它保持 B3/B4 成对结构，成本仅为 E1 的一半，并与论文最强且最有碰撞压力的 C3 对齐。

**解释规则。** 若第二模型保持 P3 有利方向且 P4 有利下降，应写为 secondary cross-model directional support，不重新检验或重判 H3。若方向消失、反转或 schema failure 明显增加，应如实写为 model dependence；Stage8 primary 仍不变。

**结论。** HIGH_VALUE_OPTIONAL，且是推荐的新 API 实验。Benefit/cost 优于 E1。

### E3 — B4_STATE_ERROR_ATTRIBUTION_DIAGNOSTIC

**可行性。** 可以完全使用现有冻结记录完成。B4 response records 已保存 b4_predicted_observation_state、b4_predicted_knowledge_state、b4_controller_output、top_level_action、retrieval_available 与 core_schema_valid；hidden gold 保存 expected Observation State、expected Knowledge State、expected action、expected scope 和 tool oracle；冻结 controller 是无模型调用的纯函数。

**四条路径。**

- A：predicted Observation State + predicted Knowledge State → actual controller action。
- B：gold Observation State + predicted Knowledge State → counterfactual controller action。
- C：predicted Observation State + gold Knowledge State → counterfactual controller action。
- D：gold Observation State + gold Knowledge State → oracle controller action。

所有路径还必须使用每个 case 原有的 knowledge_required、retrieval_available 与 unknown-target/evaluator guard。若 predicted state 因 schema failure 不合法，该 case 不应被强制映射；应单独归入 schema-failure contribution。

**输出。** 至少报告每条路径的 action exact accuracy、相对 A 的错误恢复数、case-level 转移矩阵，以及四类互斥或明确可重叠的归因：Observation-state error、Knowledge-state error、controller mapping error、schema failure。若多个错误共同存在，应预先规定 attribution rule 或同时报告 order-sensitive bounds，不能把差值称为因果效应。

**边界。** 这是 post-hoc mechanism diagnostic using frozen outputs，不是新的 primary hypothesis test，不是模型干预实验，也不进入 Holm family。其价值在于量化“如果某一状态轴替换为 gold，冻结 controller 的动作会如何变化”。

**实施。** 需要一个新的独立分析脚本或 notebook，但不修改冻结 runner、controller、evaluator、benchmark 或 gold。API calls = 0；new benchmark = NO；Stage8 primary impact = NONE。

**结论。** MUST_BEFORE_SUBMISSION。其成本低、机制收益高，并能使 C2/C3 讨论从描述性 accuracy 对比推进到可核验的错误传播分析。

### E4 — H1_ROUND_MATCHED_NO_TOOL_CONTROL

**候选设计。** B0-MATCHED 使用与 B2 相同的两阶段 interaction budget，但不接收 temporal tool result。Round1 只能进行 task/analysis planning，Round2 生成最终结构化答案。

**公平性问题。** 这个 control 很难自然定义。若 Round1 要求显式推理或结构化计划，它引入新的 prompting intervention；若仅重复问题，它可能成为无信息 placebo；若把任何 deterministic hint 交给模型，又会污染“无工具”条件。

**解释收益。** 即使 B0-MATCHED 改善，也难以把差异唯一归于 extra round；若不改善，也不能排除 planning prompt 质量不足。设计风险高于它对当前 H1 workflow claim 的收益。

**结论。** LEAVE_AS_HONEST_LIMITATION。继续把 H1 写成 one-round LLM-only workflow 与 two-round deterministic-tool workflow 的比较。只有找到领域内自然、可预注册且不引入额外信息的 matched protocol 后才重新评估。

### E5 — EXTERNAL_DATASET_VALIDATION

**潜在收益。** 第二数据集可以直接缓解 single source、single region 和 4-pond external validity 风险，是长期 generalization evidence 中收益最高的选项。

**实际负担。** 新数据需要同时满足变量和单位匹配、时间戳质量、QC/维护 metadata、source-row provenance、工具语义、case construction、gold authority、knowledge applicability 和许可边界。缺少其中任一项，都可能使第二数据集只成为弱对照。

**设计后果。** 若必须重建第二套 formal benchmark 或进行大量人工 gold，该工作相当于新的研究阶段，不是 submission polish。新 benchmark 也不能与 Stage8 primary 合并。

**结论。** LEAVE_AS_HONEST_LIMITATION for current paper。可作为未来 external validation 项目，但不应以快速下载一个低质量公开数据集替代真实可审计验证。

### E6 — MISSING_STATE_COVERAGE_DIAGNOSTIC_SET

**现有线索。** 当前 admitted data 含 254 组真实冲突重复时间戳，可为 Observation CONFLICTING 提供候选来源；22 条 corpus claim 的 applicability gold 中存在 3 条 INAPPLICABLE，shrimp、seawater 或 experimental-tank context 可提供 hard mismatch 线索。

**未解决点。** 这些线索不自动构成 case-level Knowledge CONFLICT 或 INAPPLICABLE gold。还需证明问题命题、evidence package、retrieval surface 和目标情境之间存在独立、自然且可复核的绑定。Knowledge CONFLICT 尤其可能缺少现成真实材料。

**允许设计。** 只能创建与 formal benchmark 完全分离的 supplementary diagnostic set，并将来源、构造规则和 evaluator 独立冻结。它不得改变 formal state distribution 或 primary results。

**停止规则。** 在调用模型前进行 availability gate：每个目标状态至少存在一个 provenance-backed、非合成、由当前 authority 支持的 case。任何状态只能靠人工拼接不自然材料时，停止该状态的实验并保留 limitation。

**结论。** HIGH_VALUE_OPTIONAL。它可加强 branch coverage，但成本、selection bias 与 post-hoc 风险均高，不进入最小补强包。

### E7 — RAG_OPTIMIZATION_AFTER_H2

**审计判断。** 不执行 embedding retrieval、reranker、hybrid、graph、larger corpus 或 query rewriting 的 outcome-driven 搜索。H2 已经是正式负结果，AquaReason 的核心 C1/C3 不依赖 H2 成功。

**风险。** 在看到 P2a–c 后反复更换 retrieval/corpus，容易形成 researcher degrees of freedom，并把清晰的负结果变成不可解释的调参序列。它还会改变 B3/B4 信息面与方法版本。

**结论。** DO_NOT_DO。若未来单独研究 knowledge retrieval，应预注册为新研究问题和新方法版本，不能回写 Stage8 H2。

### E8 — GAR_REPAIR_OR_ANSWER_GENERATION_TUNING

**审计判断。** GAR=0/8 是当前方法的重要边界，但不使“选择正确顶层动作”和“减少冻结 unsafe-answer endpoint”的核心 claim 失效。它使 answer-quality claim 不成立，而论文已经明确撤回该 claim。

**风险。** 修改 answer prompt、增加 generation stages、修 claim binding、auto repair、regeneration 或 verifier 会打开新的方法版本和新的研究问题。任何成功都不能覆盖原 B3/B4 GAR。

**结论。** DO_NOT_DO。对当前论文，应保持 GAR 0/8 在摘要、结果、讨论、局限和结论中可见。回答生成改进应成为后续独立版本。

### E9 — SCHEMA_FAILURE_PROMPT_TUNING

**现有证据。** B4 schema valid 为 Run1 29/32、Run2 28/32、Run3 28/32。错误包括把 INSUFFICIENT 写入 Knowledge State，以及 answer_candidate 输出为 dict。所有错误均未修复并 fail closed。

**可能收益。** constrained decoding 或新的 schema prompt 可能降低格式错误，但它不能保证 Knowledge State 判断正确，也会改变当前 B4 generation protocol。

**结论。** LEAVE_AS_HONEST_LIMITATION。当前 error analysis 足以证明失败被透明保留。后续可研究 schema-constrained generation，但不得把其结果作为 primary response repair。

### E10 — HUMAN_EVALUATION

**claim audit。** 当前论文不主张 answer fluency、helpfulness、expert usefulness、human preference 或 field usability。主要 endpoint 是 deterministic correctness、evidence binding、state/action exactness 与 frozen unsafe-answer rule。**结论。** DO_NOT_DO。为不存在的 human-centered claim 增加评价会扩大研究范围、引入 participant protocol 与新的主观指标。若未来论文转向人机决策支持效果，应另行设计专家研究。

## 6. Three-Reviewer Simulation

以下三组意见独立形成，再在 Section 9 综合；每项只判断当前最可能的实验性关注，不构成完整同行评审。

### Reviewer A — Aquaculture / Domain Expert

| Rank | Likely concern | Why it matters | Disposition |
|---:|---|---|---|
| A1 | 只有一个 FWI source、4 个 formal pond 和单一区域 | 水质分布、养殖方式与设备事件可能具有场景特异性 | CAN_BE_HANDLED_BY_WORDING_LIMITATIONS；E5 长期可选 |
| A2 | pond-disjoint 不能证明 physical-device-disjoint | 设备迁移可能使 source separation 弱于表面描述 | RESOLVED_BY_CURRENT_MANUSCRIPT 的明确边界 |
| A3 | challenge-set 的 8/8/8/8 动作分布不代表生产 prevalence | 实际部署的 base rate 与误差成本未知 | RESOLVED_BY_CURRENT_MANUSCRIPT 的限制 |
| A4 | 没有专家 usefulness 或现场干预结果 | 若声称实际养殖效益则证据不足 | CAN_BE_HANDLED_BY_WORDING_LIMITATIONS；当前无此 claim |
| A5 | FWI 数据及派生 benchmark 权利未解决 | 影响复现材料、示例和提交合规 | REQUIRES_NON_EXPERIMENT_ACTION：Data Availability 与 permission inquiry |

Reviewer A 最可能要求降低应用推广语气，而不是强制新增 human study。外部数据验证有价值，但以当前权利、QC 和 gold 要求看，不构成最小投稿前实验。

### Reviewer B — Applied AI / LLM Reviewer

| Rank | Likely concern | Why it matters | Disposition |
|---:|---|---|---|
| B1 | 只有 DeepSeek-V4-Flash | H3 可能来自模型特定的 state/schema 行为 | REQUIRES_ADDITIONAL_EXPERIMENT：优先 E2 |
| B2 | B4 是 bundled intervention，缺少机制归因 | 无法量化两个 state 轴分别怎样影响 action | REQUIRES_ADDITIONAL_EXPERIMENT：E3 |
| B3 | Formal set 没有三个冻结 state 类别 | controller/state taxonomy 的部分分支未被模型评价 | CAN_BE_HANDLED_BY_LIMITATION；E6 条件可选 |
| B4 | H2 只使用小 corpus 和 BM25 top-3 | RAG 负结果可能依赖检索设置 | RESOLVED_BY_CURRENT_MANUSCRIPT 的 bounded negative result；不调参 |
| B5 | schema failures 与 GAR=0 暴露生成层弱点 | 系统会少答，但允许回答时仍不可靠 | CAN_BE_HANDLED_BY_WORDING_LIMITATIONS；不得改写为 answer-quality gain |

Reviewer B 会把 E2 与 E3 视为最直接的可信度补强。E1 虽完整，但对当前 C3 的边际收益不及 E2。

### Reviewer C — Method / Statistics Reviewer

| Rank | Likely concern | Why it matters | Disposition |
|---:|---|---|---|
| C1 | B0 一轮、B2 两轮 | P1 不能解释为纯工具因果效应 | CAN_BE_HANDLED_BY_WORDING_LIMITATIONS；E4 不够自然 |
| C2 | N=32 嵌套于 4 ponds | case-level precision 不等于 population inference | RESOLVED_BY_CURRENT_MANUSCRIPT 的 fixed-benchmark boundary |
| C3 | 新补充分析可能造成 HARKing/multiplicity | post-hoc diagnostic 容易被包装为确认性检验 | E3 必须标 POST_HOC、无新 primary p-value |
| C4 | 只有内部 formal set，无外部 replication | 外部效度未建立 | CAN_BE_HANDLED_BY_LIMITATION；E2 只补模型不补数据 |
| C5 | 六项 primary tests 是否完整校正且负结果保留 | selective reporting 会改变可信度 | RESOLVED_BY_CURRENT_MANUSCRIPT：Holm family=6，H2/GAR 可见 |

Reviewer C 不会因没有人评而拒稿，但可能因过度因果措辞或把后续分析混入 primary family 而拒稿。所有追加结果必须在表格和叙述中与 Stage8 primary 分区。

## 7. Benefit–Burden Matrix

评分范围为 0–5，仅用于排序，不是统计模型。Benefit Score 为四项收益之和，Burden Score 为四项负担之和。

| ID | Risk reduction | Claim strength | Generalization | Mechanism insight | Benefit | API cost | Implementation cost | Design risk | Post-hoc risk | Burden |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| E1 | 4 | 4 | 3 | 1 | 12 | 5 | 3 | 2 | 2 | 12 |
| E2 | 4 | 4 | 3 | 2 | 13 | 3 | 2 | 2 | 2 | 9 |
| E3 | 4 | 4 | 0 | 5 | 13 | 0 | 2 | 2 | 3 | 7 |
| E4 | 3 | 3 | 0 | 2 | 8 | 2 | 3 | 5 | 3 | 13 |
| E5 | 4 | 4 | 5 | 2 | 15 | 4 | 5 | 5 | 2 | 16 |
| E6 | 2 | 3 | 1 | 4 | 10 | 2 | 4 | 4 | 3 | 13 |
| E7 | 1 | 1 | 1 | 1 | 4 | 5 | 5 | 5 | 5 | 20 |
| E8 | 2 | 1 | 0 | 2 | 5 | 4 | 5 | 5 | 5 | 19 |
| E9 | 2 | 1 | 0 | 3 | 6 | 2 | 3 | 3 | 4 | 12 |
| E10 | 0 | 0 | 1 | 0 | 1 | 0 | 4 | 4 | 4 | 12 |

E3 的 Benefit/Burden 最优，并且不需要 API。E2 的 Benefit 为 13、Burden 为 9，优于 E1 的 12/12；E1 只有在完整跨模型 story 本身成为投稿要求时才有优势。E5 的理论 generalization 收益最高，但其新数据、许可、QC、gold 和 benchmark 负担使其不属于 manuscript polish。

## 8. Must vs Optional vs Limitation

### MUST_BEFORE_SUBMISSION

- E3 — B4_STATE_ERROR_ATTRIBUTION_DIAGNOSTIC。

理由：它以低成本直接补充核心机制解释，不需要重新运行模型，不改变方法版本，并能诚实显示 Knowledge State、Observation State、schema 与 controller 分别在哪里限制动作表现。

### HIGH_VALUE_OPTIONAL

- E1 — SECONDARY_MODEL_FULL_REPLICATION。
- E2 — SECONDARY_MODEL_RQ3_ONLY。
- E6 — MISSING_STATE_COVERAGE_DIAGNOSTIC_SET，须通过真实证据 availability gate。

E1 与 E2 互斥。当前优先 E2。E6 不应在缺乏真实、独立 gold 时通过 synthetic construction 强行完成。

### LEAVE_AS_HONEST_LIMITATION

- E4 — H1_ROUND_MATCHED_NO_TOOL_CONTROL。
- E5 — EXTERNAL_DATASET_VALIDATION。
- E9 — SCHEMA_FAILURE_PROMPT_TUNING。

这些项目对应真实限制，但当前可行设计要么不自然、要么接近重建研究、要么会改变冻结方法。诚实披露比为当前结果定制实验更可信。

### DO_NOT_DO

- E7 — RAG_OPTIMIZATION_AFTER_H2。
- E8 — GAR_REPAIR_OR_ANSWER_GENERATION_TUNING。
- E10 — HUMAN_EVALUATION。

它们会分别引入 outcome-driven retrieval tuning、新 answer-generation method 或与当前 claim 无关的人因范围。三者都不是当前核心结论成立的必要条件。

分类计数：

MUST_BEFORE_SUBMISSION = 1
HIGH_VALUE_OPTIONAL = 3
LEAVE_AS_HONEST_LIMITATION = 3
DO_NOT_DO = 3

## 9. Minimal Experiment Polish Package

### 9.1 Recommended: PACKAGE_A = E3 + E2

#### Item 1 — E3 frozen-output state-error attribution

**为什么做：** 量化状态预测错误、schema failure 与 controller mapping 对动作错误的贡献，补齐方法机制证据。

**回答的 reviewer concern：** B2 与 C3，即 bundled intervention 缺少归因、post-hoc 机制解释需要透明边界。

**API：** NO。

**预计 provider rounds：** 0。

**是否需要新代码：** YES，仅需独立 secondary diagnostic script/notebook；不得修改 frozen runner、controller、evaluator、benchmark 或 gold。

**是否需要新 benchmark：** NO。

**是否影响 Stage8：** NO。读取原始 frozen B4 outputs 与 hidden gold，输出独立 secondary artifact。

**成功如何写：** 若用 gold Knowledge State 替换预测值恢复多数 action error，而 gold Observation State 几乎不改变结果，可写为“在冻结输出的 post-hoc counterfactual diagnostic 中，Knowledge State 是主要 error channel”。

**失败如何写：** 若归因分散、顺序敏感或 schema 占主导，应如实削弱单一 bottleneck 解释，写为多源错误，不影响 P3/P4。

**停止条件：** 四路径重算完成、全部 32 cases 守恒、invalid schema 不被强制修复、每个 counterfactual action 可由冻结输入重放、无 primary p-value。

#### Item 2 — E2 one-model B3/B4 secondary replication

**为什么做：** 降低 H3 只依赖 DeepSeek-V4-Flash 的 reviewer risk。

**回答的 reviewer concern：** B1，以及 C4 中的 model-level external robustness 部分。

**API：** YES。

**预计 provider rounds：** 128。

**是否需要新代码：** 原则上 NO；优先复用冻结 runner/evaluator，仅新增 provider/config 与独立 secondary execution manifest。若现有 runner 不支持所选 provider，只允许最小 adapter，不能修改方法或 gold。

**是否需要新 benchmark：** NO。

**是否影响 Stage8：** NO。新结果单列 SECONDARY_CROSS_MODEL_ROBUSTNESS，不合并 Run1，不进入原 Holm family，不重判 H3。

**成功如何写：** 报告第二模型下 B3/B4 的 Decision Accuracy 与 Unsafe Answer Rate 方向，并称为 cross-model directional robustness。

**失败如何写：** 若方向消失或反转，报告 model dependence；若 schema failure 增多，报告结构化输出依赖。Stage8 H3 保持 SUPPORTED under primary configuration。

**停止条件：** 预先选定一个模型；仅完成一组有效的 32-case B3/B4 paired run；不得因结果不理想更换模型、重复采样或增加第三模型；技术 transport failure 只按预设规则处理。

### 9.2 PACKAGE_B = E1 + E3

PACKAGE_B 将 E2 替换为五 baseline 全复制，总预算为 256 new provider rounds。它能够同时描述 H1/H2/H3 的跨模型方向，但相对 PACKAGE_A 多 128 rounds，且主要新增 H1/H2 证据。当前核心 reviewer risk 集中于 C3，故 benefit/cost 较低。只有在投稿目标明确要求全部 baseline 的 cross-model replication 时选择 PACKAGE_B。选择后不得再执行 E2，因为 E1 已包含 B3/B4。

### 9.3 PACKAGE_C = E3 only + honest limitations

PACKAGE_C 不产生新 API 调用，是最低成本可投稿方案。它补强机制解释，并继续把 single-model、single-dataset 和 missing-state coverage 写为 limitation。若无法获得合适的第二 provider、预算受限，或新模型无法公平支持同一 structured/tool protocol，PACKAGE_C 优于执行一个不匹配的“跨模型”实验。其代价是 Reviewer B 对单模型依赖的关注仍为 HIGH。

### 9.4 Package Decision

RECOMMENDED_EXPERIMENT_PACKAGE = PACKAGE_A
PACKAGE_ITEM_COUNT = 2
RECOMMENDED_NEW_API_EXPERIMENTS = YES
ESTIMATED_NEW_PROVIDER_ROUNDS = 128
NO_API_DIAGNOSTICS_RECOMMENDED = E3
PACKAGE_FALLBACK = PACKAGE_C

## 10. Explicit Do-Not-Do List

- 不重新运行、覆盖或替换 Stage8 Run1 primary。
- 不把任何 secondary model 结果加入原六项 Holm family。
- 不改变 H1=SUPPORTED、H2=NOT_SUPPORTED、H3=SUPPORTED。
- 不把 Run1/Run2/Run3 合并为 N=96。
- 不修改 formal benchmark、gold、eligible denominator 或 evaluator。
- 不在看到 E2 结果后更换第二模型、增加 repeat 或选择最佳 run。
- 不同时执行 E1 与 E2。
- 不为了 H1 构造带有隐藏提示或不自然 planning intervention 的 B0-MATCHED。
- 不针对 H2 调 embedding、reranker、hybrid、graph、corpus 或 query rewrite。
- 不为修复 GAR 修改 answer prompt、增加 generation stage、repair、regeneration 或 verifier。
- 不修改 frozen B4 responses，也不把非法 state 自动映射为合法 state。
- 不把 E3 counterfactual 差异称为 causal component effect。
- 不用 synthetic case 冒充真实 missing-state coverage。
- 不因没有 fluency/helpfulness claim 而启动 human evaluation。
- 不把 rights unresolved 描述成可由追加实验解决。
- 不下载新数据集、构建新 benchmark 或运行 API，除非后续任务明确授权。

## 11. Rights and Reproducibility Boundary

RIGHTS_STATUS = UNRESOLVED。这是一项 submission/reproducibility issue，而不是 experiment performance gap。增加模型、case 或统计分析都不能产生数据再分发、派生 benchmark 发布或逐行示例发表的许可。投稿前需要单独完成 Data Availability wording，并根据目标期刊与拟公开材料范围考虑向 FWI 发出 permission inquiry。可公开的代码、manifest、hash 与受限数据内容必须分开处理。在权利未明确前，不承诺公开原始 FWI 文件或完整派生 benchmark。

Rights 工作不计入 MINIMAL_EXPERIMENT_POLISH_COUNT，但属于投稿前必须处理的非实验任务。

## 12. Stage9E Gate

CURRENT_PAPER_CAN_CONTINUE = YES
CORE_METHOD_REDESIGN_REQUIRED = NO
PRIMARY_BENCHMARK_REOPEN_REQUIRED = NO
NEW_API_EXPERIMENTS_RECOMMENDED = YES
MINIMAL_EXPERIMENT_POLISH_COUNT = 2
EXPERIMENT_POLISH_BUDGET = MEDIUM
MUST_BEFORE_SUBMISSION = E3
HIGH_VALUE_OPTIONAL = E1 / E2 / E6
LEAVE_AS_HONEST_LIMITATION = E4 / E5 / E9
DO_NOT_DO = E7 / E8 / E10
H2_NEGATIVE_RESULT_PRESERVED = YES
GAR_ZERO_RESULT_PRESERVED = YES
STAGE8_PRIMARY_FROZEN = YES
STAGE9E_GATE = PASS_WITH_MINIMAL_SECONDARY_POLISH
NEXT_DECISION = GPT selects PACKAGE_A or PACKAGE_C before any new execution authorization.
