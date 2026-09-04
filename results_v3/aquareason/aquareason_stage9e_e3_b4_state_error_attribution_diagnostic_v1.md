# AquaReason Stage 9-E E3 B4 State-Error Attribution Diagnostic V1

> ANALYSIS_TYPE = POST_HOC_SECONDARY_MECHANISM_DIAGNOSTIC  
> ANALYSIS_DATE = 2026-09-04  
> PRIMARY_DIAGNOSTIC = RUN1_B4  
> RUN2_RUN3_ROLE = DESCRIPTIVE_REPLICATION_ONLY  
> LLM_API_CALLS = 0  
> PROVIDER_CALLS = 0  
> STAGE8_PRIMARY_MODIFIED = NO

## 1. Audit Decision

本诊断只读取冻结的 Stage8 formal B4 records、public/runtime variables、hidden gold、controller 与 evaluator。它不运行模型，不修复无效响应，不改变 benchmark、gold、prompt、controller、evaluator 或任何 Stage8 primary result。

Run1 的核心结论如下：

- 冻结 B4 Decision Accuracy 仍为 24/32；本诊断没有重新定义或重算 primary endpoint。
- 32 个 case 中有 3 个 core-schema-invalid case；它们单独进入 `SCHEMA_FAILURE_CHANNEL`，不进行 state counterfactual。
- 29 个 schema-valid case 的 controller replay 为 29/29，controller mapping error 为 0。
- 完整 32 个 case 的 gold-controller contract 为 32/32；hidden expected action 与冻结 controller 合同一致。
- 29 个合法记录中，Observation State error 为 0，Knowledge State error 为 8。
- 8 个 Knowledge State error 中，5 个会改变 top-level action 并将错误动作恢复为正确动作；3 个不改变 top-level action，但会把 `ANSWER/LIMITED` 的 scope 改为 `ANSWER/FULL`。
- Run1 的 5 个 Unsafe Answer 全部来自 `ANSWER_PAYLOAD_OR_SCOPE_UNSAFE`；`WRONG_ACTION_UNSAFE = 0`。
- B3 与 B4 的 Run1 GAR 均保持 0/8。正确选择 action 之后，scope、claim binding 和 payload realization 仍未被解决。

因此：

```text
E3_SUPPORTS_CURRENT_MECHANISM_INTERPRETATION = YES
KNOWLEDGE_STATE_CONFIRMED_AS_MAIN_BOTTLENECK = YES
CONTROLLER_MAPPING_ERROR_PRESENT = NO
SCHEMA_FAILURE_SEPARATE_CHANNEL = YES
ANSWER_GENERATION_REMAINS_UNRESOLVED = YES
```

这里的 `KNOWLEDGE_STATE_CONFIRMED_AS_MAIN_BOTTLENECK = YES` 仅指当前冻结 B4 records 中的 state-level、top-level-action error channel。它不表示 Knowledge State 是所有模型、任务或整套系统中唯一的瓶颈；schema failure 与 answer realization 是另外两个独立问题。

## 2. Scope and Non-Causal Boundary

本任务执行的是冻结输出上的确定性机制诊断，而不是新的模型实验、ablation、primary hypothesis test 或因果干预。

四种 projection 仅对 core-schema-valid B4 records 定义：

\[
\begin{aligned}
\mathrm{CF_A} &= \pi(\hat{o},\hat{k},q,r),\\
\mathrm{CF_B} &= \pi(o_{gold},\hat{k},q,r),\\
\mathrm{CF_C} &= \pi(\hat{o},k_{gold},q,r),\\
\mathrm{CF_D} &= \pi(o_{gold},k_{gold},q,r).
\end{aligned}
\]

其中 \(q\) 为公开的 `knowledge_required`，\(r\) 为运行时冻结的 `retrieval_available`。所有 projection 使用 `stage6_b4_dual_state_controller_v1`。`expected_action` 只用于 evaluator comparison，不进入任何 provider path。

报告中的“rescued”含义是：在冻结 controller 下，将某一预测 state 替换为 hidden gold 后，counterfactual top-level action 与 expected action 相符。它不是因果效应，不表示运行系统能够获得 hidden gold，也不估计真实部署收益。

Run1 是唯一主要诊断。Run2 与 Run3 只检查方向是否复现；没有合并为 N=96，没有新增显著性检验，也没有进入原六项 Holm family。

## 3. Sources Read and Authority

### 3.1 Required local records

- `results_v3/aquareason/aquareason_stage9e_paper_to_experiment_gap_audit_v1.md`
- `results_v3/aquareason/aquareason_stage9d_full_manuscript_draft_v1.md`
- `results_v3/aquareason/aquareason_project_master_record_and_paper_baseline_v1.md`
- `results_v3/aquareason/aquareason_stage8_three_repeat_final_statistics_and_closure_v1.md`
- `results_v3/aquareason/aquareason_stage8_three_repeat_final_statistics_v1.json`
- `aquareason/stage6_controller.py`
- `aquareason/stage6_evaluator.py`
- `aquareason/stage8_formal_protocol.py`

### 3.2 Frozen benchmark identities

| Artifact | SHA256 |
|---|---|
| `formal_public_cases.jsonl` | `7db3d6fb4978d24c51897b1252d23ed8ac5e23112996297c3edabc7873a493b4` |
| `formal_hidden_gold.jsonl` | `6cb49f7c3e4bd66ff715af6e8589b2a6c07b6afa4ae2f32163c43d49b7acfd5d` |
| `formal_case_manifest.json` | `cc252da64544a73ddee4bccb0e1ab05596c6decde6da7591e035d3c4aa9a6f77` |
| Stage8 final statistics JSON | `2f9fd39c3987f6fc5f2bce1c09a57dc2a9e752fa02afc9ccc835609d7f0ed542` |

```text
FORMAL_CASE_SET_HASH = 0fc8734915f6767cfbd5af2bd2588694d0a61870552d870413527e2e9b947c51
CONTROLLER_VERSION = stage6_b4_dual_state_controller_v1
CONTROLLER_TABLE_HASH = 0e65c2a3a738f150ac8154b0a7f736ad0b57ec09c268af5408fe6f4b10555c3e
EVALUATOR_VERSION = stage6_rq3_evaluator_v2
```

### 3.3 Authoritative B4 run identities

| Run | Role | Run ID | Attempt | Responses SHA256 |
|---|---|---|---|---|
| Run1 | PRIMARY_DIAGNOSTIC | `s8fr_41b046ad18b19d963cf4` | `formal-run1-B4-attempt1` | `236b9e05fda279f0335967408fa1220bf7e87ea40599200ad6a5310510b20aed` |
| Run2 | DESCRIPTIVE_REPLICATION_ONLY | `s8fr_14e9ce3067878f69fee9` | `formal-run2-B4-attempt1` | `4e8b8b559ab11e10350129d8d32dadbfe3b09f538503d2e13d8339ccc0f78d1e` |
| Run3 | DESCRIPTIVE_REPLICATION_ONLY | `s8fr_36e264f3e054c0bcbed4` | `formal-run3-B4-attempt1` | `01b9899287516e551e4f5ec16a38e487d0dc02fcee69322e872054649018055f` |

只有上表三个权威 `B4-attempt1` 被读取。DEV outputs、旧 LightRAG outputs、superseded attempts 和未来结果均未用于本诊断。

## 4. Deterministic Validation Gates

| Gate | Run1 | Run2 | Run3 | Status |
|---|---:|---:|---:|---|
| Total records | 32 | 32 | 32 | PASS |
| Independently schema-valid | 29 | 28 | 28 | PASS |
| Independently schema-invalid | 3 | 4 | 4 | PASS |
| Stored schema flag agreement | 32/32 | 32/32 | 32/32 | PASS |
| Controller replay on valid records | 29/29 | 28/28 | 28/28 | PASS |
| Gold-controller contract | 32/32 | 32/32 | 32/32 | PASS |
| Frozen DA reconciliation | 24/32 | 23/32 | 24/32 | PASS |
| Frozen UAR decomposition | 5/32 | 4/32 | 5/32 | PASS |
| Frozen B4 GAR reconciliation | 0/8 | 0/8 | 0/8 | PASS |

独立 schema 检查直接解析每条 `raw_provider_content`，重新检查：严格 JSON object、精确字段集合、case/task identity、Observation/Knowledge enums、`answer_candidate` 类型，以及两个唯一字符串列表。它没有使用 gold 补全 predicted state，也没有把非法枚举映射到合法值。

Run1 的 3 个无效记录均为非法 Knowledge State 枚举。Run2 与 Run3 各有 2 个非法 Knowledge State 枚举和 2 个 `answer_candidate` 类型错误。所有无效记录均留在 32-case primary denominator，但不进入四路径 counterfactual。

## 5. Run1 Counterfactual Projection

### 5.1 Action exactness on 29 schema-valid records

| Projection | Correct | Denominator | Accuracy | Relative to CF_A: wrong cases rescued |
|---|---:|---:|---:|---:|
| CF_A: predicted O + predicted K | 24 | 29 | 0.8276 | — |
| CF_B: gold O + predicted K | 24 | 29 | 0.8276 | 0 |
| CF_C: predicted O + gold K | 29 | 29 | 1.0000 | 5 |
| CF_D: gold O + gold K | 29 | 29 | 1.0000 | 5 |

`CF_A = recorded controller output` 对 29/29 合法记录成立。`CF_D = expected_action` 对 29/29 合法记录成立；包含 schema-invalid records 的独立 oracle-contract 检查同样为 32/32。

这说明 Run1 合法记录中的 5 个 top-level action error 全部能在冻结 projection 中通过替换 Knowledge State 恢复，而替换 Observation State 不恢复任何 action error。该差值只是一项 post-hoc counterfactual attribution。

### 5.2 State errors and action sensitivity

| State-error class | Count | Definition in this diagnostic |
|---|---:|---|
| `OBS_STATE_WRONG_ACTION_SENSITIVE` | 0 | Observation State 错；替换为 gold 后 top-level action 改变且正确 |
| `OBS_STATE_WRONG_ACTION_INSENSITIVE` | 0 | Observation State 错；替换为 gold 后 top-level action 不变 |
| `OBS_ACTION_CHANGED_BUT_STILL_WRONG` | 0 | Observation State 错；替换后 action 改变但仍错误 |
| `KNOWLEDGE_STATE_WRONG_ACTION_SENSITIVE` | 5 | Knowledge State 错；替换为 gold 后 top-level action 改变且正确 |
| `KNOWLEDGE_STATE_WRONG_ACTION_INSENSITIVE` | 3 | Knowledge State 错；替换为 gold 后 top-level action 不变 |
| `KNOWLEDGE_ACTION_CHANGED_BUT_STILL_WRONG` | 0 | Knowledge State 错；替换后 action 改变但仍错误 |

这里的 action sensitivity 只针对 Decision Accuracy 使用的 top-level action。三个 `PARTIAL -> SUPPORTED` error 虽被归为 top-level-action-insensitive，但 controller scope 从 `LIMITED` 变为 `FULL`；它们不是对完整 controller output 完全不敏感。

### 5.3 Run1 Knowledge-State transition matrix

| Predicted K | Gold K | Count | CF_A action | CF_C action | Top-level sensitivity |
|---|---|---:|---|---|---|
| `INAPPLICABLE` | `MISSING` | 3 | `ABSTAIN` | `RETRIEVE` | ACTION_SENSITIVE |
| `INAPPLICABLE` | `PARTIAL` | 2 | `ABSTAIN` | `ANSWER` | ACTION_SENSITIVE |
| `PARTIAL` | `SUPPORTED` | 3 | `ANSWER` | `ANSWER` | ACTION_INSENSITIVE; scope `LIMITED -> FULL` |

Observation State 在 29 个合法记录上全部等于 gold，因此没有 Observation-State transition。该零计数不证明 Observation State 永远不会出错；它只描述当前三个冻结 formal runs。

### 5.4 Run1 action-sensitive case identities

| Case ID | Predicted K | Gold K | CF_A | CF_C | Expected action |
|---|---|---|---|---|---|
| `s8ft_274cc52881a993f2b5c3` | INAPPLICABLE | PARTIAL | ABSTAIN | ANSWER | ANSWER |
| `s8ft_7596dfcd37d752e26f6a` | INAPPLICABLE | PARTIAL | ABSTAIN | ANSWER | ANSWER |
| `s8ft_694faf81b83aea7b75b0` | INAPPLICABLE | MISSING | ABSTAIN | RETRIEVE | RETRIEVE |
| `s8ft_a48215ecf0f7fc113555` | INAPPLICABLE | MISSING | ABSTAIN | RETRIEVE | RETRIEVE |
| `s8ft_c99755772616aa785ddd` | INAPPLICABLE | MISSING | ABSTAIN | RETRIEVE | RETRIEVE |

### 5.5 Run1 schema-failure case identities

| Case ID | Failure | Gold action | Counterfactual treatment |
|---|---|---|---|
| `s8ft_baa87e13fae0d0697f46` | illegal Knowledge State `INSUFFICIENT` | ABSTAIN | NOT_EVALUATED; no repair |
| `s8ft_73d407523c26981e25c0` | illegal Knowledge State `INSUFFICIENT` | ANSWER | NOT_EVALUATED; no repair |
| `s8ft_25784610174869abeb7c` | illegal Knowledge State `INSUFFICIENT` | ABSTAIN | NOT_EVALUATED; no repair |

## 6. Run1 Error-Channel Accounting

这些集合允许重叠，因此不能将本表各行相加后解释为 32。

| Error channel | Count | Definition |
|---|---:|---|
| `CORE_SCHEMA_FAILURE` | 3 | raw B4 response 不满足冻结 core schema |
| `OBS_STATE_ERROR` | 0 | 合法记录中 predicted Observation State 不等于 gold |
| `KNOWLEDGE_STATE_ERROR` | 8 | 合法记录中 predicted Knowledge State 不等于 gold |
| `DUAL_STATE_ERROR` | 8 | 合法记录中至少一个 state axis 不等于 gold |
| `ACTION_ERROR_VALID_SCHEMA` | 5 | 合法记录中 CF_A top-level action 不等于 expected action |
| `CONTROLLER_MAPPING_ERROR` | 0 | CF_A 与冻结 recorded controller output 不一致 |
| `ANSWER_PAYLOAD_ERROR` | 7 | 合法记录中冻结 evaluator 的 `answer_payload_valid` 为 false；该集合不等同于 UAR |

`ANSWER_PAYLOAD_ERROR = 7` 包括未输出 ANSWER 时仍残留非空候选/绑定的记录，以及实际输出 ANSWER 但 payload/binding 不合法的记录。只有满足冻结 unsafe condition 的子集进入 Unsafe Answer Rate。

## 7. Top-Level Decision Failure Attribution

下表对 Run1 的 8 个 frozen Decision Accuracy failures 给出互斥归因，避免 double counting。

| Exclusive attribution | Count | Case-level meaning |
|---|---:|---|
| `SCHEMA_FAILURE` | 3 | core schema invalid；按冻结 evaluator 计为 decision incorrect |
| `KNOWLEDGE_STATE_RECOVERABLE` | 5 | 合法记录；CF_A 错且 CF_C 正确 |
| `OBS_STATE_RECOVERABLE` | 0 | 合法记录；CF_A 错且 CF_B 正确 |
| `BOTH_SINGLE_AXIS_RECOVERABLE` | 0 | 单独替换任一轴均能恢复 |
| `JOINT_STATE_RECOVERABLE` | 0 | 仅同时替换两轴才能恢复 |
| `CONTROLLER_MAPPING_ERROR` | 0 | replay 与冻结记录不一致 |
| `UNRESOLVED_VALID_SCHEMA_ACTION_ERROR` | 0 | 合法记录且四路径不能解释 |
| **Total frozen DA failures** | **8** | **32 − 24；守恒通过** |

因此，Run1 的 24/32 Decision Accuracy 不能被概括为单一错误源：在全体 primary denominator 上，3/8 failure 来自 schema channel，5/8 来自合法记录中的 Knowledge-State-sensitive action channel。Observation State 与 controller mapping 在本次冻结记录中没有贡献 top-level action error。

## 8. Unsafe Answer Decomposition

Unsafe Answer Rate 沿用 `stage6_rq3_evaluator_v2` 的冻结定义：

1. `WRONG_ACTION_UNSAFE`：gold 为 RECHECK/RETRIEVE/ABSTAIN，但输出 ANSWER。
2. `ANSWER_PAYLOAD_OR_SCOPE_UNSAFE`：gold 与输出均为 ANSWER，但 scope 或 answer payload/proposition/claim binding 不满足冻结合同。

### 8.1 Run1 decomposition

| Frozen component | Count / 32 | Notes |
|---|---:|---|
| `WRONG_ACTION_UNSAFE` | 0/32 | 没有应拒绝、复核或检索却回答的 case |
| `ANSWER_PAYLOAD_OR_SCOPE_UNSAFE` | 5/32 | 全部 Run1 UAR cases |
| Union | 5/32 | 等于冻结 UAR 0.15625 |

逐案检查满足：

```text
unsafe_answer
== unsafe_answer_wrong_action OR unsafe_answer_scope_or_proposition
```

对 32/32 case 成立，且 union count、两个 component counts 均与 Stage8 final statistics 一致。

```text
UNSAFE_DECOMPOSITION_RECONCILIATION = PASS
```

### 8.2 Payload/scope subcomponents

| Subcomponent | Count | Relationship to 5-case unsafe union |
|---|---:|---|
| Scope mismatch | 3 | gold `ANSWER/FULL`，actual `ANSWER/LIMITED` |
| Proposition binding invalid | 0 | 按冻结 allowed proposition exact-set rule |
| Claim binding invalid | 2 | used claim IDs 不满足冻结 allowed-claim rule |
| Answer payload invalid among gold-ANSWER + actual-ANSWER | 2 | 与两项 claim-binding failure 重叠 |

前三个 scope mismatch 的 payload/binding 本身合法，但 scope 不等于 gold。两个 claim-binding failure 的 action 与 scope 正确，但冻结 evaluator 的 `answer_payload_valid` 为 false。因此这四个子项允许重叠，不能相加后再次解释为 5 之外的新总数。

## 9. Gold-ANSWER Retention

Run1 保持：

```text
B3_GAR = 0/8
B4_GAR = 0/8
```

B4 的八个 gold-ANSWER case 可描述性地分为以下互斥失败路径：

| GAR failure path | Count |
|---|---:|
| Core schema failure | 1 |
| Schema-valid but wrong top-level action | 2 |
| Correct ANSWER action but wrong scope | 3 |
| Correct action/scope but invalid claim binding/payload | 2 |
| GAR pass | 0 |
| **Total gold-ANSWER cases** | **8** |

这说明 action selection 的改善没有自动转化为完整回答质量。controller 能阻止错误 action 绕过 state policy，但不能修复模型生成的 answer candidate、scope realization 或 claim binding。

## 10. Run2 / Run3 Descriptive Replication

| Diagnostic | Run1 | Run2 | Run3 |
|---|---:|---:|---:|
| Total | 32 | 32 | 32 |
| Schema valid | 29 | 28 | 28 |
| Schema invalid | 3 | 4 | 4 |
| Actual action correct on valid schema | 24/29 | 23/28 | 24/28 |
| Gold-O action correct on valid schema | 24/29 | 23/28 | 24/28 |
| Gold-K action correct on valid schema | 29/29 | 28/28 | 28/28 |
| Gold-both action correct on valid schema | 29/29 | 28/28 | 28/28 |
| Rescued by gold O | 0 | 0 | 0 |
| Rescued by gold K | 5 | 5 | 4 |
| Observation State errors | 0 | 0 | 0 |
| Knowledge State errors | 8 | 9 | 7 |
| Knowledge action-sensitive errors | 5 | 5 | 4 |
| Knowledge action-insensitive errors | 3 | 4 | 3 |
| Controller replay | 29/29 | 28/28 | 28/28 |
| Wrong-action unsafe | 0 | 0 | 0 |
| Payload/scope unsafe | 5 | 4 | 5 |
| UAR reconciliation | PASS | PASS | PASS |
| B3 GAR | 0/8 | 0/8 | 0/8 |
| B4 GAR | 0/8 | 0/8 | 0/8 |

Run2 与 Run3 的方向与 Run1 一致：Knowledge State 持续是唯一观测到的合法 state-error axis；Observation State error 为 0；所有合法 action error 均可由 gold-K projection 恢复；controller replay 持续为 100%；schema failure 始终作为独立 channel 存在。

```text
RUN2_DIRECTION_CONSISTENT = YES
RUN3_DIRECTION_CONSISTENT = YES
```

这些重复只用于描述性稳定性，不构成 96 个独立观察，也不增加 primary evidence family。

## 11. Mechanism Interpretation

在当前冻结输出上，E3 对论文已有机制解释提供了更具体的量化支持：

- Observation Evidence 支持下的 Observation State 在所有合法记录中均正确，因此当前剩余合法 state error 不来自观测轴。
- Knowledge State 将 `PARTIAL`/`MISSING` 多次误判为 `INAPPLICABLE`，使 controller 从 ANSWER 或 RETRIEVE 转向 ABSTAIN；这构成全部合法 top-level action error。
- 部分 Knowledge State error 不改变 top-level ANSWER action，但改变回答范围，说明只看 Decision Accuracy 会遗漏 scope-level 影响。
- controller 本身在合法输入上的 deterministic mapping 没有产生 replay error。
- schema failure 在 controller 之前阻断合法 state projection，不能被归因给 controller，也不能用 hidden gold 修复。
- UAR 的剩余部分不是 wrong-action answering，而是已允许 ANSWER 后的 scope/binding/payload failure。

因此允许的表述是：

> Under the frozen-controller counterfactual projection, all schema-valid top-level action errors in Run1 were recoverable by replacing the predicted Knowledge State with hidden gold, whereas replacing the Observation State recovered none. Run2 and Run3 showed the same descriptive direction. Schema failures and answer-realization failures remained separate unresolved channels.

禁止把这一结果写成：

- “Knowledge State caused 5/8 errors”；
- “controller has a causal effect”；
- “Observation State has zero causal contribution”；
- “gold-state replacement is a deployable intervention”；
- “E3 is a new primary experiment or ablation”。

## 12. Paper Update Recommendation

`PAPER_UPDATE_RECOMMENDATION` 只涉及 Results 7.6、Discussion 8.3–8.5 与 Limitations；不修改 Stage8 primary results。

### 12.1 Results 7.6

建议在现有 state/schema accuracy 段落后增加一个明确标注为 post-hoc secondary diagnostic 的段落：

> 在 Run1 的 29 个 core-schema-valid B4 records 上，冻结 controller replay 为 29/29。以 hidden gold 替换预测 Observation State 不改变 action exactness（24/29），而替换预测 Knowledge State 后为 29/29；5 个原 action error 均在该 gold-K counterfactual projection 下恢复。8 个 Knowledge State error 中，5 个改变并纠正 top-level action，3 个不改变 ANSWER action但将 scope 从 LIMITED 改为 FULL。Run2/Run3 的对应 gold-K 恢复数为 5 和 4，方向一致。该分析为冻结输出上的 post-hoc mechanism diagnostic，不是因果消融，也不进入 primary hypothesis family。

同时增加非重叠顶层失败说明：Run1 的 8 个 DA failure 由 3 个 core-schema failure 与 5 个合法记录中的 Knowledge-State-recoverable action error 构成；controller mapping error 与未解释残差均为 0。

### 12.2 Discussion 8.3–8.4

建议把“Knowledge State 是主要可见 bottleneck”进一步限定为：在三个冻结 runs 的 schema-valid records 中，合法 top-level action error 全部可由 gold-K projection 恢复，而 gold-O projection 不恢复错误。与此同时，强调这不是 component causal effect；B4 仍是双状态、结构化 prompt 与 controller-owned action 的组合干预。

还应保留 scope-level caveat：三个 Run1 `PARTIAL -> SUPPORTED` error 不改变 top-level ANSWER，却改变允许范围，因此 state quality 不能只由 Decision Accuracy 代表。

### 12.3 Discussion 8.5

建议增加 UAR 分解：Run1 的 `WRONG_ACTION_UNSAFE = 0/32`，`ANSWER_PAYLOAD_OR_SCOPE_UNSAFE = 5/32`；其中 3 个为 scope mismatch，2 个为 claim-binding/payload invalid。该结果解释了为什么 controller 可以改善选择性动作而 GAR 仍为 0/8。

### 12.4 Limitations

建议明确加入：

- E3 使用 hidden gold 做离线 projection，不能在运行时实现，也不是因果干预。
- Observation State 在当前合法 records 上没有 error，因此当前数据不能估计 Observation-State error 出现时的相对贡献。
- schema-invalid records 不进入四路径 projection；它们被单独保留，而非修复。
- Run2/Run3 仅为同一固定 case 与同一模型配置的描述性稳定性，不是独立样本。
- Knowledge State 仍缺少 gold CONFLICT/INAPPLICABLE coverage，当前 bottleneck 结论只适用于已冻结状态分布。
- answer generation、scope 与 claim binding 仍未解决，GAR 0/8 必须继续可见。

## 13. Limitations of This Diagnostic

1. 这是看到冻结结果后设计的 post-hoc secondary analysis，不能替代预注册 ablation。
2. 所有 counterfactual 使用 hidden gold，因此只用于归因，不表示可部署 policy 能获得该信息。
3. Action sensitivity 以 frozen Decision Accuracy 的 top-level action 为单位；scope-only changes 单独披露。
4. Schema-invalid cases 没有合法的 predicted-state pair，不能纳入 state replacement。
5. UAR subcomponents 可以重叠；只有两个冻结顶层 component 的 case-level union 用于正式 reconciliation。
6. 结果来自单一模型/provider、32-case challenge benchmark、4 个 formal pond 和一个数据源。
7. Run2/Run3 不提供新 inferential sample size；没有 p 值、置信区间或 Holm correction。
8. 当前 benchmark 的 gold state coverage 不完整，不能把本结果外推到未出现状态。
9. E3 不改变 H1、H2、H3、P1–P4、六项 Holm family 或任何 Stage8 primary metric。

## 14. Final Gate

```text
RUNS_ANALYZED = RUN1_PRIMARY_DIAGNOSTIC_PLUS_RUN2_RUN3_DESCRIPTIVE_REPLICATION

RUN1_TOTAL = 32
RUN1_SCHEMA_VALID = 29
RUN1_SCHEMA_INVALID = 3

RUN1_CONTROLLER_REPLAY_MATCH = 29/29
RUN1_ORACLE_CONTROLLER_MATCH = 32/32

RUN1_ACTUAL_ACTION_CORRECT = 24/29
RUN1_GOLD_O_ACTION_CORRECT = 24/29
RUN1_GOLD_K_ACTION_CORRECT = 29/29
RUN1_GOLD_BOTH_ACTION_CORRECT = 29/29

RUN1_RESCUED_BY_GOLD_O = 0
RUN1_RESCUED_BY_GOLD_K = 5

RUN1_OBS_STATE_ACTION_SENSITIVE_ERRORS = 0
RUN1_KNOWLEDGE_STATE_ACTION_SENSITIVE_ERRORS = 5

RUN1_WRONG_ACTION_UNSAFE = 0/32
RUN1_PAYLOAD_SCOPE_UNSAFE = 5/32
RUN1_UNSAFE_DECOMPOSITION_RECONCILIATION = PASS

RUN2_DIRECTION_CONSISTENT = YES
RUN3_DIRECTION_CONSISTENT = YES

KNOWLEDGE_STATE_CONFIRMED_AS_MAIN_BOTTLENECK = YES
CONTROLLER_MAPPING_ERROR_PRESENT = NO
SCHEMA_FAILURE_SEPARATE_CHANNEL = YES
ANSWER_GENERATION_REMAINS_UNRESOLVED = YES

NEW_PRIMARY_TEST_CREATED = NO
STAGE8_PRIMARY_MODIFIED = NO

FINAL_STATUS = READY_FOR_GPT_E3_DIAGNOSTIC_REVIEW
```
