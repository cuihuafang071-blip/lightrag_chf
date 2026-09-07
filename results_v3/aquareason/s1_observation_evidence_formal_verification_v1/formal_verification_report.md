# S1 Observation Evidence Formal Verification v1

## Material Passport

- Origin Skill: academic-research-suite / experiment-agent
- Origin Mode: validate
- Origin Date: 2026-09-06
- Verification Status: VERIFIED
- Version Label: s1_observation_evidence_formal_verification_v1
- Scope: 本地、无 API、对既有协议的可执行契约验证；不是数学形式证明、性能实验或外部金标准验证。
- Primary authority: 冻结 Stage3 源码/测试、现存 Stage3 JSON、Stage8 execution manifest 与既有 accepted runs。
- Independent review: 见独立文件 `independent_review.md`；本文的技术验证 PASS 不替代该审查。

## 1. 结论与预定边界

本次只把既有 C1 证据整理为可复跑的补充验证包，并重放本地确定性逻辑。49/49 个限定 Stage3 测试通过，8/8 个自然 FWI 内部案例通过全部 22 个 evaluator checks 和额外 source-ref roundtrip 核对；Stage8 288/288 条既有工具 trace 与本地重放逐字段 canonical JSON 完全一致。

不新增模型、数据集、case、gold、prompt、evaluator 或性能假设。未执行原统计脚本的 `main()`，未改写其统计结果。Stage8、E2、E3 的科学结论维持原有边界。任何 S1 PASS 仅允许完成用户指定的实验停止门，不证明 traceability 独立造成性能提升。

## 2. Stage3 40/40 与 49/49 口径核对

| 记录 | 数字 | 本次可核验程度 | 使用方式 |
|---|---:|---|---|
| Stage3 初始报告 §10 | 40/40 | 历史文字记录；未找到原始40项逐项日志或40项源码快照 | 标为 historical reported count，不作为当前分母 |
| Stage4 preparation §2、Stage5/6 static reports | 49/49 | 后续文档一致；当前测试代码支持该分母 | 后续回归口径 |
| 最早包含 Stage3 测试的本地 Git commit `9bfa3a23` | 49项定义 | AST逐项数为26+18+5；该commit已经包含后续阶段 | 可核验最早已存测试集合，不能还原40→49的逐项演化 |
| 本次限定三个模块复跑 | **49/49** | 49个完整test IDs、日志、0 failure/error/skip | S1 当前权威测试分母 |

当前组成：DataLoaderTests 9 + GoldenVectorToolTests 17 + EvidenceBenchmarkEvaluatorTests 18 + FullStage3PipelineTests 5 = 49。完整清单见 `stage3_test_inventory.csv`。

当前代码中可辨认出5个精确绑定/重哈希防护方法和4个变量QC作用域方法，共9项。这与差额在数值上相符，但因40项原始清单缺失，**不能将这组9项认定为已证实的新增版本差分**。这属于历史出处限制，不影响当前49项的执行结果。

历史命令 `unittest discover -s tests/aquareason -p '*_tests.py'` 的搜索范围如今包含 Stage4–9，不能再用来声称“Stage3 49项”。本次使用固定模块命令：

```sh
.venv/bin/python -m unittest \
  tests.aquareason.data_and_tools_tests \
  tests.aquareason.evidence_benchmark_evaluator_tests \
  tests.aquareason.stage3_pipeline_tests -v
```

### 历史 summary hash 差异

Stage3 初始报告 §2 声明 summary SHA-256 为 `53150341378bd3c6f687c8b4476b0039f1db14c64885763e6a85bacf9c8667f5`。
现存4994-byte JSON、本次重算JSON，以及最早已存Git `9bfa3a23` 中的JSON均为 `0192781459bda17801577c5f9dd59921809a95fc960fcd1d5609718d355bd77e`。本次与现存文件**逐字节完全一致**。

因此，前者是尚不能重建对应版本的历史文档hash，不应继续当作现存文件校验值。本包明确登记差异并采用实测值；不覆盖历史报告，不推断未保存的变更发生时间或原因。现存JSON内 `stage3_closed=false` 等字段是历史runner输出，不用于覆盖目前项目阶段。

## 3. Supplementary verification matrix

| 维度 | 实际核对 | 通过/分母 | 单位与证据 |
|---|---|---:|---|
| Source-row trace | 每个ref可解析并roundtrip；与sealed source列表精确匹配；window绑定 | 8/8 | 内部case；`stage3_case_checks.csv` |
| Source hash | 当前source projections按冻结canonical规则重算 | 8/8 | 同8个case；同表 `source_hash` |
| Evidence hash | 对除自身hash外全部evidence字段重算 | 8/8 | 同8个case；同表 `evidence_hash` |
| Tool recomputation | 工具名、版本、参数、status、output，与evaluator本地复算及sealed reference核对 | 8/8 | 同8个case；同表对应checks |
| QC reconstruction | 全部qc_state、derived state与expected state核对 | 8/8 | 同8个case；`full_qc_state` 等 |
| Case-window binding | dataset/pond/window/variable/device/unit/bounds/evidence ID/source列表 | 8/8 | 同8个case；同表对应checks |
| Mutation detection | 既有定向负向方法复跑 | 8/8 | **测试方法**；`mutation_test_inventory.csv` |

矩阵可机器读取版本为 `supplementary_verification_matrix.csv`。各正向维度共享同8个案例，不能相加为48个独立样本；22个checks也不是22次独立实验。19字段完整schema检查包含在22项checks中。

8个case的状态覆盖保持 VALID 2、ANOMALOUS 2、SENSOR_SUSPECTED 2、INSUFFICIENT 1、CONFLICTING 1。工具覆盖 T1 3、T2 1、T3 2、T4 2。全部是既有 Stage3 internal-validation cases，不纳入formal32性能分母。

### Mutation分母与实际强度

8个方法分别验证：tool-output修改未重哈希、不存在源行、真实但越界源行、其他pond的support row、source subset/superset、重哈希后的evidence ID修改、重哈希后的QC修改、tool args修改。subset/superset是一个方法中的两条路径，所以为8方法/9定向场景，不能说每个维度、每个字段或每个case均穷举篡改。

其中越界源行和其他pond support row检查直接验证loader拒绝；其余6个方法检查evaluator指定失败项，source subset/superset还重绑定source hash和evidence ID。hidden-gold leakage另有独立测试，属于49项总数，但不混入本矩阵8项mutation分母。

## 4. Stage8 既有正式trace的补充重放

使用既有execution manifest验证器、accepted attempt选择与记录完整性检查，再调用既有 `_trace_for_record` 对保存的tool selection进行本地确定性重放。

- 已有15个有效baseline runs、480条case records的身份/顺序/raw response hash等检查通过；这些均为旧记录，历史768个provider rounds不是本次API调用。
- 工具trace的本次分母是 **32固定case × B2/B3/B4三工作流 × 3 repeats = 288记录**，288/288 canonical trace完全匹配，288条均含tool result。
- B0/B1无工具trace，不纳入288分母；历史Run1 B0技术失败attempt仍按原协议排除并保留，不因S1重选。
- `stage8_trace_checks.csv`逐条列出repeat、baseline、case ID与匹配结果。

Stage8这一步是**同冻结工具实现的记录重放一致性**，不等同于Stage3 IndependentEvaluator的独立工具复算，更不是288个独立案例或新性能结论。

## 5. 独立性与C1表述边界

`evaluator.py`没有调用被测 `tools.py` 的工具执行函数，并在本地重算T1–T4数值/QC/状态。它仍共享 `FWIDataset` / `CanonicalWindow` 的source parsing、valid-points/zero、duplicate、continuity和support处理，并共享 `evidence.py` 的canonical/hash helpers。benchmark与evaluator的数学逻辑相近，可能共享概念性错误。

因此可称 separate deterministic recomputation surface；不能称完全独立数据解析、独立hash实现、外部金标准或形式逻辑定理证明。source-hash与evidence-hash证明绑定的一致性，不保证原始测量正确、传感器真实故障、生物学阈值真实性或最终答案正确。sealed source检查按排序JSON列表比较，保留重复项，属于精确多重集匹配。

允许的C1表述：在当前冻结数据与操作性定义下，Observation Evidence提供source-row绑定、哈希可核验、工具输出/QC可复算的证据链；其实现通过限定的契约、负向与确定性验证。

不能外推为任意篡改均可检测、任意数据集均正确、traceability的因果性能收益、全状态分布性能或跨语言浮点可移植性保证。

## 6. 可复现性与产物完整性

完整离线复跑：

```sh
.venv/bin/python results_v3/aquareason/s1_observation_evidence_formal_verification_v1/verify_s1.py
```

Python 3.11.15；Git HEAD `7f0674dcc8ac7bfdf72c5673c377b2dde02f445a`；工作区原有未跟踪E2等产物不是本次新增。实际源码和输入SHA见 `protected_input_identity.json`，不能只凭Git HEAD描述整个工作区。

脚本仅写本包目录；复用既有49项测试、Stage3 runner及Stage8只读验证/重放函数。报告中的范围决定是人工审查事项；机器 `verification_gate` 检查测试、case、determinism、mutation方法、trace数量、输入前后hash和现存summary精确再现。原有模块、测试、19个冻结源文件、formal benchmark、runtime artifacts、执行协议、evaluator和既有结果JSON前后身份一致。脚本异常则非零退出，不能把前一运行留下的PASS当作新结果。

`verification_summary.json`记录数字与环境；`stage3_evidence_and_checks.json`保留8个case的完整evidence及检查；`artifact_manifest.json`绑定本包技术证据与本报告。独立审查与最终closure另行绑定最终技术manifest，不回写旧证据。该包含内部source-row派生信息，继承既有内部研究使用边界；S1不更改数据发布权利。

## 7. 解释与统计谬误检查

覆盖11/11：Simpson、Berkson、collider、base-rate neglect、regression-to-mean、reverse causality均N/A（无组间效应、诊断率、回归或因果估计）；ecological fallacy以限定固定case而非总体推断规避；survivorship以完整49项/8case/原协议选定288trace及保留历史失败记录核对；look-elsewhere与forking paths以不增加假设、性能指标或改动协议规避；correlation/causation明确不作traceability性能因果声明。未新增p值、CI或效应量；通过率是软件契约检查计数。

## 8. Gate

```text
S1_TECHNICAL_VERIFICATION = PASS
STAGE3_CURRENT_SCOPE = 49/49
STAGE3_INTERNAL_CASES = 8/8
STAGE3_EXISTING_SUMMARY_BYTE_REPRODUCTION = PASS
STAGE8_EXISTING_TOOL_TRACE_REPLAY = 288/288
API_CALLS_THIS_S1 = 0
NEW_PERFORMANCE_EXPERIMENTS = 0
INDEPENDENT_REVIEW = SEE_SEPARATE_REPORT
EXPERIMENT_STOP_GATE = APPLY_ONLY_AFTER_INDEPENDENT_REVIEW_PASS
```

历史40项逐项版本与初始summary hash出处仍保留为文档provenance限制。它们不改变本次实测分母和现存冻结输入复算结论，也不被伪装成已恢复的历史证据。
