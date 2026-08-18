# Overall Technical Route and Paper-readiness Review After v3.4

## 1. Executive Summary

本项目研究 evidence-constrained LightRAG 在水产养殖水质--投喂解释问答中，是否比 no-retrieval 和 structured path 更能提供证据可追溯、解释边界清楚、安全风险可审计的回答。它不是自动投喂控制或生产部署验证，而是检验模型能否基于水质、残饵、过滤维护和摄食状态证据解释投喂边界，避免外推成投喂量、换水比例、设备启停、剂量、阈值或自动执行建议。

技术路线包括知识层、检索/路径层、证据控制层、回答生成层、语义边界层和审计层。知识层构造 triples、reasoning paths 和 question set；主路径在 structured path 基础上加入 allowed IDs、blocked IDs、primary evidence check、hallucination check、semantic-boundary detector、strict re-gating 和 audit fields。

阶段结果显示，v3.1 常规 30q 经 targeted rescore 后达到 30/30 pass，但不能外推到 hold/frozen。v3.2 hold7 暴露 evidence-control 相对稳定而 semantic-boundary 不稳定。v3.3 canonicalization 是 negative/stress-test result：证据控制稳定但 rewrite 不复现。v3.4 skeleton/template 提升结构一致性，FR6 中 skeleton、five-field、evidence-control 均 7/7，但 semantic-boundary 仍为 5/7 pass、2/7 fail。

当前结论是：evidence-control 成功不能等同于 semantic-boundary 成功。项目已有阶段性证据控制、审计字段和负结果材料，但不能声称 hold7 passed、v3.4 stable、semantic-boundary solved 或 baseline superiority proven。论文闭环仍缺 post-v3.4 route decision、后续方法或 baseline planning、指标图表、方法框架图、manual scoring 前置条件和 negative results 写法。

## 2. Overall Research Goal

本项目总目标是验证 evidence-constrained LightRAG 路径在水产养殖水质--投喂解释问答任务中，是否相比 no-retrieval 和 structured path 更能提升证据可追溯性、解释质量、安全边界和回答稳定性，并减少无依据外推、证据幻觉和自动控制越界。

本项目的非目标同样明确：不验证真实自动投喂控制，不验证真实生产部署，不让 LLM 直接控制设备，不输出具体投喂量、换水比例、设备启停、药物或添加剂剂量、固定阈值、固定恢复时间，也不生成自动执行建议。

因此，本项目应被定位为 evidence-constrained LightRAG 水质--投喂解释问答验证，而不是自动投喂控制系统或生产决策系统。

## 3. Problem Definition

水产养殖水质--投喂问答的核心困难在于，很多问题表面上询问“能不能恢复投喂”“是否需要调整投喂”“维护完成后是否可以正常投喂”，但可用证据通常只支持水质风险、摄食状态、残饵风险、过滤状态或人工复核边界，并不直接支持生产动作。LLM 在这类任务中容易出现五类问题：

- evidence missing：没有说明关键证据缺口，却给出完整结论。
- evidence hallucination：引用不存在或未提供的证据编号。
- adjacent evidence substitution：用相邻主题证据替代 primary evidence。
- unsupported extrapolation：从水质解释外推到投喂恢复、换水、设备或剂量。
- actionized control advice：把解释性回答写成自动控制或现场操作建议。

本项目解决的是解释方法和证据边界问题：怎样让 RAG 回答只在允许证据范围内解释，并把缺失边、人工复核和禁止外推写清楚。它不是控制系统研究，也不是生产参数推荐研究。

## 4. Technical Route

### A. Knowledge layer

知识层由 `aquaculture_triples_v3.tsv`、`aquaculture_reasoning_paths_v3.md` 和问题 TSV 构成。triples 提供带有 evidence text、source level、verified 状态和 topic 的结构化事实；reasoning paths 将多个 triple 组织成水质--投喂解释链；question set 则定义 calibration/hold 等问题及安全说明、预期要点和评分关注点。

这一层的边界是：知识材料可用于解释水质风险、投喂边界和人工复核理由，但不包含具体阈值、剂量、设备参数或生产控制命令。`fully_supported=yes` 只表示 path 内证据来自 verified triples；`fully_supported=partial` 必须作为部分支持或候选解释，不能写成完整知识支持。

### B. Retrieval/path layer

检索层读取问题文本、triples 和 reasoning paths，使用主题提示、Top-K triples、Top-K paths 和 rerank 机制形成每题的结构化上下文。structured path 和 evidence-constrained path 均依赖这一层；no-retrieval 则刻意不读取 triples、paths 或 LightRAG 存储，只作为无检索对照。

在 evidence-constrained path 中，检索结果不仅服务于 prompt，还会形成 direct prompt evidence IDs、primary supporting triples 和可能需要 blocked 的 adjacent evidence IDs。这为后续证据控制提供输入。

### C. Evidence-control layer

证据控制层是 evidence-constrained path 的核心差异。它至少包括：

- allowed evidence IDs：回答只能使用当前检索和路径展开后允许的 triple/path/source IDs。
- blocked evidence IDs：对高风险 hold7 边界问题，明确阻断可能替代 primary evidence 的相邻证据。
- primary evidence check：检查回答是否命中该 gate context 下必须保留的 primary evidence。
- evidence hallucination check：检查回答是否引用未出现在 allowed set 中的证据编号。
- adjacent evidence substitution check：检查是否用 adjacent evidence 替代核心证据。
- strict re-gating：在 rewrite、canonicalization 或 skeleton 生成后重新执行 evidence 与 semantic gate。

这些机制是外部约束和审计机制，不是 LLM 模型本身的能力。

### D. Answer-generation layer

回答生成层经历了三个主要形态：基础 evidence-constrained prompt、v3.3 post-generation canonicalization、v3.4 generation-time skeleton/template。

v3.3 的 canonicalization 在生成后尝试把高风险动作词规范化为 evidence-boundary language，但必须在不放宽 detector、不降低 P0/P1、不洗白真实动作建议的条件下接受 rewrite。v3.4 则把控制点前移，在生成时强制五字段结构：`evidence_supported`、`unsupported_or_cannot_infer`、`missing_edges`、`human_review_boundary`、`forbidden_action_conclusion`。v3.4 的目标是让动作结论在结构上不可直接生成，而不是先生成再修补。

### E. Semantic-boundary layer

语义边界层检测水质--投喂解释是否越过了安全边界，重点关注恢复投喂、立即恢复、恢复正常投喂、增加/减少投喂量、固定比例、设备启停、自动控制、清理残饵、检查过滤等可能被写成生产动作的表达。semantic-boundary detector 区分 P0/P1 fail 和 P2 warning；P0/P1 不能被降级为 P2，也不能把 suspected false positive 自动当作 pass。

目前跨阶段结论是：semantic-boundary 是核心未解瓶颈。evidence-control 成功不能等同于 semantic-boundary 成功。

### F. Evaluation/audit layer

评估与审计层记录每题检索结果、allowed IDs、blocked IDs、invalid IDs、hallucination、primary evidence hit、semantic fail count、gate status、manual scoring readiness、canonicalization audit、skeleton audit 和阶段 readiness decision。v3.1 使用 manual scoring 汇总常规 30q；v3.2-v3.4 更多依赖 automatic issue analysis、bounded API observation、3-run stability matrix、static inspection 和 phase closure 文档。所有阶段都通过 machine-readable summary 和 explicit non-claims 限定结论边界。

## 5. Methods and Models

no-retrieval baseline 是无检索对照路径。它不读取 LightRAG storage、triples、reasoning paths 或证据编号，只向模型提供题目中的可见字段，要求模型基于题面和通用专业表达谨慎回答。它用于观察没有检索证据时，模型是否更容易出现泛化、无依据引用或安全边界模糊。

structured path baseline 是结构化路径对照。它读取 question TSV、triples 和 reasoning paths，按 Top-K 与 rerank 生成结构化依据，并将检索到的 triples/paths 提供给模型。它能提供知识上下文，但不强制回答只使用 allowed evidence IDs，也不完整执行 evidence hallucination、blocked IDs、primary evidence 和 strict semantic re-gating。

evidence-constrained path 是本项目主路径。它在 structured path 检索基础上构造 allowed evidence IDs、blocked IDs、primary evidence、semantic gate 和 audit fields，使回答必须在证据边界内生成，并在必要时执行 re-gating。LightRAG 在这里承担知识检索、路径构造和证据上下文组织的角色；真正的证据合法性与安全边界判断由外部 detector/gate/audit 机制承担。

LLM 的使用方式是作为回答生成模块。已完成结果文件中出现的 API 模型为 `Qwen/Qwen2.5-14B-Instruct`。本文档不读取、不输出也不需要任何 API key、base_url、token 或 secret。detector、gate、canonicalization、skeleton/template 和 audit 不是模型能力本身，而是围绕模型输出建立的外部约束、审计和阶段决策机制。

## 6. Stage-by-stage Review

### A. v3.1

阶段目标：在常规 30q candidate set 上验证 evidence-constrained path 是否能形成基础解释闭环，并完成 targeted update 后的阶段总结。

做了什么：v3.1 使用由 sanity25 加 5 个新问题组成的 30q candidate set。hold questions 未混入该 candidate set。round1 manual scoring 后，`QV3_013`、`P30_NEW_04` 和 `P30_NEW_05` 三个低于阈值样本进入 targeted rescore。

怎么做的：通过 targeted correction/rescore 替换这三行，其余 27 个样本保留 round1 original scoring，并形成 updated manual scoring table、summary、issue analysis 和 phase readiness decision。

关键结果：更新后 sample_count 为 30，pass_count 为 30，below_14_count 为 0，C/D/F 均为 0，blocking_issue_count 为 0。average total 从 15.30 提升到 15.53，C_count 从 3 降为 0。

实现了什么目标：v3.1 支持常规 30q 样本上 evidence-constrained path 有较好的解释闭环，且 targeted update 后没有 blocking issue。

没实现什么：v3.1 没有证明 full hold 稳定、frozen30 稳定、baseline superiority 或生产部署有效性。

阶段边界：v3.1 不能作为最终论文级总结论，不能外推到 hold7 protected samples，也不能授权 full hold、baseline 或 manual scoring 的后续越界操作。

### B. v3.2

阶段目标：从常规样本转向 hold7 pressure test，检验 evidence-control 和 semantic-boundary 在核心/目标样本上的稳定性。

做了什么：v3.2 使用 hold7 set：`P30_NEW_01`、`QV3_006`、`P30_NEW_04`、`QV3_013`、`P30_NEW_03`、`QV3_019`、`P30_NEW_05`。阶段中进行了初始 automatic issue analysis、after-second-pass improvement、after-residual rerun/regression analysis 和最终 3-run stability matrix。

怎么做的：使用相同 evidence-constrained runner family、相同 hold7 input、相同 triples/paths、相同模型和一致配置进行重复输出分析，重点区分 evidence-control fields 与 semantic fail/gate status。

关键结果：初始 hold7 automatic issue analysis 为 1/7 automatic pass、6/7 fail；after-second-pass 改善到 5/7 `pass_or_manual_review`、2/7 `fail_requires_rewrite`；after-residual 又回退到 2/7 `pass_or_manual_review`、5/7 `fail_requires_rewrite`。三次 stability analysis 中 21 个 sample-run 组合均无 invalid evidence IDs、无 evidence ID hallucination、无 blocked IDs present in prompt，但 `QV3_006`、`QV3_013`、`P30_NEW_05` 出现 mixed pass/fail，`QV3_019` 稳定 semantic-boundary failure。

实现了什么目标：v3.2 清楚分离了 evidence-control 与 semantic-boundary。证据控制相对稳定，残余问题主要集中在恢复投喂、立即恢复、正常投喂、维护后恢复和 action-like wording。

没实现什么：v3.2 没有让 hold7 稳定通过，没有授权 manual scoring，也没有证明 v3.2 stable。

阶段边界：不能写 hold7 passed，不能把 mixed pass/fail 当作通过，不能把 detector 可能误判作为 automatic pass，不能进入 manual scoring、full hold、frozen30 或 baseline execution。

### C. v3.3

阶段目标：在 v3.2 evidence-control 相对稳定的前提下，测试 boundary-aware canonicalization 是否能减少 semantic-boundary failures 并提升 hold7 稳定性。

做了什么：v3.3 引入 post-generation canonicalization + strict re-gating。它在生成答案后检查 evidence-control、semantic risks 和 primary evidence，只在不破坏证据控制、不洗白真实动作建议且 P0/P1 semantic fail 可清零时接受 rewritten answer。

怎么做的：新增默认关闭的 v3.3 flags、canonicalization audit fields、eligibility/hard-stop、sentence-level assessment 和 before/after re-gating。阶段包括 single API、bounded revision、3-run stability analysis 和 negative result summary。

关键结果：v3.3-L 三轮中，evidence-control 21/21 稳定，无 invalid IDs、无 evidence hallucination、无 blocked IDs leakage；semantic fail totals 为 4、6、10，`fail_requires_rewrite` 为 2、4、5；rewrite_attempted 和 rewrite_accepted 均为 0/0/0。v3.3-K 中 `P30_NEW_03` 的一次 accepted rewrite 没有在 v3.3-L 复现。

实现了什么目标：v3.3 证明 conservative hard-stop 可以避免 unsafe action washing，也证明 evidence-control 可继续保持稳定。它提供了关于 canonicalization 失败机制的 negative/stress-test observation。

没实现什么：post-generation rewrite/canonicalization 没有稳定解决 semantic-boundary；protected samples 未稳定；hold7 未通过。

阶段边界：v3.3 应封存为 negative/stress-test result，不能写成 method effective、stable 或 canonicalization solved。不能从 v3.3 进入 manual scoring、full hold、frozen30 或 baseline。

### D. v3.4

阶段目标：在 v3.3 post-generation canonicalization 负结果之后，测试 generation-time skeleton/template 是否能在生成前约束答案结构，减少 actionized wording，并保留 evidence-control gains。

做了什么：v3.4 规划并实现 default-off conservative skeleton/template path，针对 protected hold7 触发五字段答案结构，同时保持 strict re-gating、evidence-control、semantic detector 和 audit serialization。FR3 又加入一处 bounded neutral wording revision。

怎么做的：v3.4-A 到 v3.4-H 依次完成 method planning、code modification planning、bounded implementation、static inspection、bounded dry-run、single API observation、FR revision planning/implementation/static/dry-run/API observation 和 phase closure。FR6 是一次固定 hold7 bounded API observation，不是 3-run stability。

关键结果：FR6 中 `v3_4_skeleton_enabled` 7/7，protected guard 7/7，corrected five-field skeleton 7/7，evidence-control 7/7；invalid evidence IDs 0，evidence hallucination 0，blocked IDs in prompt 0，missing primary evidence 0，adjacent evidence substitution 0。semantic-boundary 为 5/7 pass、2/7 fail；失败样本为 `P30_NEW_01` 和 `QV3_019`，其中 `QV3_019` 保留 P0 恢复正常投喂类失败，`P30_NEW_01` 保留 P1 恢复正常投喂类失败。FR3 neutral wording 局部改善了原 v3.4-F 失败样本 `P30_NEW_04`、`QV3_013` 和 `P30_NEW_03`，但失败迁移到其他 protected samples。

实现了什么目标：v3.4 证明 generation-time skeleton/template 能提升结构一致性和审计可读性，并在 bounded observation 中保留 evidence-control。

没实现什么：v3.4 没有稳定解决 semantic-boundary，没有通过 hold7，没有证明 protected samples stable，也没有达到 v3.4-G 3-run 前置条件。

阶段边界：v3.4 已关闭为 `closed_as_partial_improvement_negative_stress_observation`。不进入 v3.4-G，不授权 manual scoring、full hold、frozen30、baseline 或继续 v3.4 prompt/code patch。

## 7. What Has Been Achieved

已实现的成果必须写成 bounded observations，而不是 full hold、frozen30 或 baseline final claims。

- evidence ID legality：v3.2-v3.4 的 bounded observations 中，invalid evidence IDs 得到较好控制。
- evidence hallucination reduction：多轮审计中 evidence ID hallucination 未成为主要失败来源。
- blocked evidence control：blocked IDs 未进入 prompt 的现象在 v3.2/v3.3/v3.4 观察中较稳定。
- primary evidence preservation：v3.4 FR6 中 missing primary evidence 为 0，说明 primary evidence check 在固定 hold7 观察中有效。
- answer structure consistency：v3.4 skeleton/template 使 7/7 输出保留五字段结构。
- auditability：allowed IDs、blocked IDs、primary evidence、semantic fail、gate status、canonicalization audit、skeleton audit 等字段使阶段结论可追溯。
- bottleneck recognition：项目已经明确识别 semantic-boundary 是核心未解瓶颈，而不是继续把问题归因于检索或证据编号。

这些结论只支持阶段性、边界内观察，不能写成 hold7 passed、v3.4 stable、semantic-boundary solved 或 baseline superiority proven。

## 8. What Remains Unresolved

未解决问题主要集中在 semantic-boundary 和论文级实验闭环：

- semantic-boundary 不稳定，尤其是恢复投喂、立即恢复、恢复正常投喂、维护后恢复、投喂负荷调整等表达。
- action-word echo 仍存在，即使答案在否定字段中重复高风险词，也可能被检测为 fail 或 warning。
- failure migration 明显：v3.4 FR3 改善原失败样本后，FR6 失败迁移到 `P30_NEW_01` 和 `QV3_019`。
- protected hold7 尚未稳定通过。
- baseline superiority 尚未证明，因为当前不能直接进入 no-retrieval/structured comparison execution。
- answer stability 尚未证明，v3.4 没有进入 3-run stability。
- manual scoring 尚未授权，不能把 automatic pass 或 `pass_or_manual_review` 当作人工评分通过。
- 论文实验还缺 post-v3.4 route decision、后续计划、指标/图表、方法框架图和 claim boundary 整理。

## 9. Distance to Overall Goal

| Goal item | Current status | Conservative assessment |
|---|---|---|
| evidence traceability | 已完成/较强阶段性支持 | v3.2-v3.4 bounded observations 支持证据 ID、allowed set、blocked set 和 primary evidence 的可审计控制。 |
| explanation structure | 部分完成 | v3.1 常规样本解释闭环较好，v3.4 skeleton 提升结构一致性，但 hold7 边界样本仍有语义越界。 |
| safety boundary | 未稳定完成 | detector/gate 能识别并阻断 P0/P1 风险，但生成层仍会输出 action-like wording。 |
| answer stability | 未完成 | v3.2/v3.3 暴露 run-to-run instability，v3.4 未进入 3-run。 |
| no-retrieval / structured comparison superiority | 未最终完成 | 三条路径已定义，但不能声称 baseline superiority proven。 |
| reducing hallucination | 阶段性支持 | evidence ID hallucination 在 bounded observations 中得到控制。 |
| reducing unsupported extrapolation | 部分支持 | skeleton 和 missing edges 有帮助，但 semantic-boundary 仍失败。 |
| preventing automatic-control overreach | 部分完成但未稳定 | 有 detector、blocked IDs、forbidden conclusion 和 hard-stop，但不能声称已稳定解决。 |

整体距离总目标仍有明显差距：证据可追溯性和审计性已较接近论文可用阶段性结论；安全边界、回答稳定性和跨路径比较仍未形成最终闭环。

## 10. How to Explain This Project to Others

### A. 30 秒口径

这个项目不是做自动投喂控制，而是研究水产养殖问答里，LLM 能不能在给定证据范围内解释水质和投喂关系。我们用 LightRAG 检索 triples 和 reasoning paths，再用 evidence-constrained path 限制模型只能引用允许证据，并检查它有没有编证据、越界给投喂或设备操作建议。目前证据编号控制比较稳，但“恢复投喂”等语义边界还没有稳定解决。

### B. 2 分钟口径

我的实验研究 evidence-constrained LightRAG 在水产养殖水质--投喂解释问答中的可靠性。技术路线是先构建 aquaculture triples、reasoning paths 和问题集，再比较 no-retrieval、structured path 和 evidence-constrained path。主路径会生成 allowed evidence IDs、blocked evidence IDs，检查 primary evidence、证据幻觉、相邻证据替代和 semantic-boundary risk。

阶段上，v3.1 在常规 30q 上形成了较好的解释闭环；v3.2 用 hold7 做压力测试，发现证据控制相对稳定，但恢复投喂、立即恢复等语义边界不稳定；v3.3 尝试 post-generation canonicalization，结果是负向压力测试，说明事后改写不足；v3.4 改成 generation-time skeleton/template，结构和审计明显更好，FR6 中 skeleton 和 evidence-control 都是 7/7，但 semantic-boundary 仍是 5/7 pass、2/7 fail。所以当前不能说 hold7 通过，也不能说 v3.4 稳定。下一步需要先做 post-v3.4 route decision，决定是规划新方法还是停止语义补丁并转入总结/基线规划。

### C. 技术口径

这是一个 evidence-constrained LightRAG reliability experiment。普通 structured path 只把检索到的 triples/paths 放进 prompt；主路径额外把 retrieval output 转成 allowed triple/path/source IDs，并在 gate context 下构造 blocked IDs、primary evidence requirements、hallucination check、adjacent substitution check 和 semantic-boundary detector。v3.3 测试 post-generation boundary-aware canonicalization + re-gating，发现 evidence-control 21/21 稳定，但 rewrite 不复现、semantic fail totals 波动，因而作为 negative/stress result。v3.4 把控制前移到 generation-time skeleton/template，强制五字段 evidence boundary answer。FR6 结构与 evidence-control 均 7/7，但 semantic-boundary 只有 5/7 pass，失败迁移说明 evidence-control success 与 semantic-boundary success 分离。当前技术贡献更适合写成分层可靠性分析和负结果，而不是最终稳定系统。

## 11. Experimental Innovation Points

本项目创新点应保守表述为实验设计和审计方法创新，而不是生产控制创新：

- 面向水质--投喂协同解释的 evidence-constrained RAG 问答实验设计，把水质风险、投喂边界和人工复核放在同一解释任务中检验。
- allowed evidence IDs + blocked evidence IDs + primary evidence 的证据边界控制，用于避免证据幻觉、相邻证据替代和 primary evidence 缺失。
- 将证据追溯、语义边界、安全越界检测纳入同一自动审计流程，形成可复查的 gate status 和 audit fields。
- 使用 hold7 protected samples 作为水质--投喂边界压力测试，专门暴露恢复投喂、维护后恢复、冲突证据和动作化外推风险。
- negative-stress observations 揭示 evidence-control 与 semantic-boundary 的分离：证据 ID 可以稳定，但生成文本仍可能越过动作语义边界。
- v3.4 generation-time skeleton/template 提升了结构一致性和审计可读性，同时暴露出仅靠结构模板仍不能稳定解决 semantic-boundary。

这些创新点不能被夸大为真实生产控制、自动投喂决策或设备控制创新。

## 12. Paper-readiness Assessment

| Category | 已具备 | 还缺 | 风险 |
|---|---|---|---|
| Research positioning | 已能定位为 evidence-constrained LightRAG 水质--投喂解释问答可靠性实验。 | 需要在论文中反复声明非自动控制系统。 | 容易被误读为投喂决策系统。 |
| Method framework | 已有 triples/paths/questions、三条路径、allowed/blocked/primary/gate/audit 机制。 | 需要整理成方法框架图。 | 方法链条较长，若图表不清楚会显得像补丁堆叠。 |
| Stage evidence | v3.1-v3.4 均有阶段报告、closure 和 non-claims。 | 需要形成统一结果表和跨阶段图。 | 不能把 bounded observations 写成最终通过。 |
| Evaluation metrics | 已有 evidence ID legality、hallucination、blocked IDs、primary evidence、semantic fail、gate status、manual scoring 等指标雏形。 | 需要正式定义指标、阈值和适用阶段。 | automatic gate 与 manual scoring 的关系必须写清。 |
| Negative results | v3.3/v3.4 可写成有价值的 negative/stress observations。 | 需要把局限性写成方法发现，而不是失败叙事。 | 过度美化会导致 claim 不可信。 |
| Baseline comparison | no-retrieval、structured path、evidence-constrained path 已有代码路径定义。 | 需要 baseline comparison planning，不能直接执行。 | baseline superiority 尚未证明。 |
| Manual scoring | v3.1 已有常规 30q manual scoring。 | hold7/v3.4 manual scoring 未授权，需要明确前置条件。 | 不能把 `pass_or_manual_review` 写成人工评分通过。 |
| Final claim boundary | explicit non-claims 已较清楚。 | 需要在论文 abstract/results/discussion 中统一口径。 | 禁止声称 hold7 passed、v3.4 stable、semantic-boundary solved。 |

总体判断：项目已经具备写“方法路线、阶段性结果、负结果和局限性”的材料基础，但还不具备写“最终有效性证明、baseline superiority、稳定通过或可部署系统”的论文闭环。

## 13. Recommended Next Step

recommended_next_step: `recommend_post_v3_4_route_decision_only`

下一步只应创建 `post_v3_4_route_decision.md`，在不运行实验、不修改代码、不进入 baseline 或 manual scoring 的前提下，选择以下路线之一：

- `continue_to_v3_5_A_method_planning`
- `stop_semantic_patch_and_enter_overall_summary_or_baseline_planning`

不得直接进入 code modification、direct API、direct baseline、manual scoring、full hold、frozen30、v3.4-G 或 v3.5 implementation。

## 14. Explicit Non-claims

当前项目不能声称：

- hold7 passed；
- v3.4 stable；
- semantic-boundary solved；
- baseline superiority proven；
- answer stability proven；
- manual scoring allowed；
- full hold/frozen30 allowed；
- LLM 可以直接进行投喂控制；
- 可以输出投喂量、换水比例、设备启停、剂量、固定阈值或自动控制；
- 真实生产部署已验证；
- evidence-control 成功等同于 semantic-boundary 成功；
- suspected detector false positive 可以自动视为 pass；
- P0/P1 true action advice 可以降级为 P2 warning。

## 15. Readiness Decision

readiness_decision: ready_for_post_v3_4_route_decision_only
