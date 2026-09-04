# AquaReason Stage 4：B0 vs B2 Bounded LLM Tool-Use Static Preparation v1

```text
ACTIVE_BRANCH = aquareason-v1
CURRENT_STAGE = STAGE4_B0_VS_B2_BOUNDED_LLM_TEMPORAL_TOOL_USE_VALIDATION
STAGE4_CASE_SET = STAGE4_BOUNDED_DEV_LIKE_CASE_SET
VALIDATION_SCOPE = LOCAL_INTERNAL_ONLY
STAGE4_MODEL = NOT_FROZEN
SOURCE_LEVEL_REVIEW = PASS_WITH_2_BOUNDED_CORRECTIONS
M1_COMMON_PUBLIC_TASK_DEFINITION_AND_UNBIASED_SCHEMA = PASS
M2_METRIC_SEMANTICS_AND_PAIRED_SUMMARY = PASS
BOUNDED_CORRECTIONS_APPLIED = 2/2
STAGE4_PROMPT_VERSION = stage4_v1_1
STAGE4_API_EXECUTION_AUTHORIZED = NO
LLM_API_EXECUTED = NO
API_CALLS = 0
STAGE4_CLOSED = NO
STAGE4_STATUS = PROVIDER_MODEL_BINDING_CANDIDATE_PENDING_USER_SMOKE
```

## 1. Scope

本阶段只为 Stage 1 `RQ1/H1` 建立真实 FWI、paired、可自动评价的 `B0 = LLM Only` 与 `B2 = LLM + Temporal Tools` bounded validation harness。没有实现 B1/B3/B4、RAG、Knowledge Evidence、T5、Dual-Evidence Controller、formal benchmark、formal DEV/TEST split、模型比较或统计显著性检验。静态准备不证明 H1，也不把 mock 结果当作模型 observation。

## 2. Stage 3 Entry Preflight

入场与实现后回归均执行：

```text
.venv/bin/python -m unittest discover -s tests/aquareason -p '*_tests.py' -v
.venv/bin/python -m aquareason.run_stage3_validation
```

结果：

```text
STAGE3_LEGACY_TESTS = 49/49 PASS
STAGE3_REAL_FWI_CASES = 8/8 PASS
STAGE3_DETERMINISM = PASS
STAGE3_CASE_IDENTITY_DETERMINISM = PASS
STAGE3_FROZEN_FILES_MODIFIED = 0
```

## 3. Files Created / Modified

新增 Stage 4 实现：

```text
aquareason/stage4_cases.py
aquareason/stage4_protocol.py
aquareason/stage4_provider.py
aquareason/stage4_evaluator.py
aquareason/run_stage4_bounded.py
```

新增 Stage 4 测试：

```text
tests/aquareason/stage4_cases_tests.py
tests/aquareason/stage4_protocol_evaluator_tests.py
tests/aquareason/stage4_runner_tests.py
```

新增正式报告仅为本文件。Stage 3 源码、旧 LightRAG formal assets 与 raw FWI 文件均未修改。本地 dry-run artifacts 位于 ignored `/inputs/aquareason_stage4_runtime/static-preparation-v1/`，未加入 Git。

## 4. Stage 4 Case Set Contract

Builder `stage4_builder_v1` 从冻结快照 `GIT_SNAPSHOT_4cfa138e725db541e7ae14b89170909bef7dafb1` 只读构建 cases。选择使用预定义 strata、canonical hash ordering、单 pond 上限和连续 source-row 排他约束；没有 random choice、unseeded shuffle、手工 cherry-pick 或 synthetic API case。

```text
CASE_SET_VERSION = stage4_bounded_fwi_v1
TARGET_CASES = 32
ACTUAL_CASES = 32
CASE_SET_HASH = 1b1f759e5db1e3bab94f2203a9073039161e1300ae81ecae284d65ff2b1a0bc5
STAGE3_CASE_ID_OVERLAP = EMPTY
STAGE3_SOURCE_ROW_OVERLAP = EMPTY
STAGE4_CONTINUOUS_SOURCE_ROW_OVERLAP = EMPTY
FORMAL_DEV = NO
FORMAL_TEST = NO
FORMAL_BENCHMARK = NO
```

Case identity、source hash、tool/config hash、prompt template hash 和 case-set hash 均进入 immutable manifest；raw FWI values 不进入 Git manifest。

## 5. Case Coverage

| Task | DO | pH | temperature | Total |
|---|---:|---:|---:|---:|
| T1 TREND | 3 | 3 | 2 | 8 |
| T2 CHANGE_POINT | 3 | 3 | 2 | 8 |
| T3 OBSERVATION_ANOMALY | 3 | 3 | 2 | 8 |
| T4 SENSOR_SUSPECT | 3 | 3 | 2 | 8 |
| **Total** | **12** | **12** | **8** | **32** |

```text
DISTINCT_PONDS = 13
MAX_CASES_PER_POND = 4
OBSERVATION_STATE_COVERAGE = VALID 14; ANOMALOUS 8; SENSOR_SUSPECTED 9; INSUFFICIENT 1; CONFLICTING 0
```

一个 Stage 3-disjoint conflicting-duplicate T1 case 已保留，其 tool status/result 为 `CONFLICTING_INPUT/CONFLICTING`。该窗口同时 overlap publisher-recorded uninstall/reinstall day，按冻结 Observation State priority 被标为 `SENSOR_SUSPECTED`，因此没有为凑齐 `CONFLICTING` state 而删除真实 support context、改 state priority、改工具或伪造数据。

## 6. B0 Protocol

B0 获得 question、同一 target-variable observation payload、variable-scoped raw QC、最小 raw support-event context、公共 `task_definition` 和 common final schema。`task_definition` 公开 T1 endpoint-median/min-valid/stable-tolerance/slope、T2 single-mean-shift/min-segment/threshold/tie rule、T3 variable-scoped QC/zero/gap token grammar，以及 T4 evidence vocabulary/state mapping。这些是双方完成题目所需的公开 operational semantics，不是 case-specific hidden gold。B0 看不到 tool names、schemas、outputs、Observation Evidence 或 hidden gold，并以单轮 strict JSON 输出最终结果。

## 7. B2 Tool-Use Protocol

B2 第一轮获得与 B0 完全相同的 common case contract，唯一新增为 strict JSON selection protocol 与四个冻结工具 schema：

```text
stage3_endpoint_median_trend
stage3_single_mean_shift
stage3_qc_anomaly_extract
stage3_sensor_suspect_extract
```

模型可控 arguments 仅为 `window_id` 与 `variable`。tool name、window 或 variable 不合法、`NO_TOOL`、多个 calls 或 JSON failure 均 fail closed，不自动修正、不 retry。合法调用执行 Stage 3 frozen tool/internal args；第二轮仅提供最小 deterministic tool result。每 case 最多一个 primary call，B2 最多两个 method-inherent provider rounds。

## 8. Model-Visible Equality / Fairness

自动测试确认 B0/B2 共享相同 case、question、observation payload、公共 task definition、类型化 final schema、model、temperature、max tokens、stream 与 no-retry policy。final schema 使用 `type`、`enum`、nullable type、required fields、`additionalProperties=false` 和字段条件约束，不再把 `true/null/[]` 示例值作为 schema。B2 第一轮的唯一方法差异为 tool availability/selection protocol。DO 仅暴露 DateTime/DO QC，pH 仅暴露 DateTime/pH QC，temperature 仅暴露 DateTime QC；support event 明确标记为 publisher record 的 date-level overlap，不把所选连续行称为精确 calibration 时点。

## 9. Provider and API Boundary

最小 adapter 使用 OpenAI-compatible `/chat/completions`，base URL/API key 只从：

```text
AQUAREASON_LLM_BASE_URL
AQUAREASON_LLM_API_KEY
```

读取。model 必须显式 `--model`；无默认研究模型。冻结参数为 `temperature=0`、`max_tokens=512`、`stream=false`。Authorization/API key 不进入 request artifacts、logs 或报告。runner 默认 mock/no-network，只有 `--execute` 可启用真实 provider；provider/network failure 与 model reasoning failure 分离并保留 partial invalid run。

### Provider/Model Candidate Binding

```text
PROVIDER_CANDIDATE = DeepSeek Official
MODEL_CANDIDATE = deepseek-v4-flash
DOCUMENTED_MODEL_VERSION = DeepSeek-V4-Flash-0731
INFERENCE_MODE = NON_THINKING
THINKING = {"type":"disabled"}
SMOKE = PENDING_USER_EXECUTION
```

## 10. Automatic Evaluator

Evaluator `stage4_evaluator_v1` 完全 machine-computable，不使用 LLM-as-judge。实现：

```text
STRUCTURED_RESULT_EXACT_ACCURACY
T1_TREND_ACCURACY
T2_CHANGE_DETECTION_ACCURACY
T2_CHANGE_TIMESTAMP_ERROR_SECONDS
T3_ANOMALY_ACCURACY
T4_SENSOR_SUSPECT_RESULT_ACCURACY
ANALYSIS_STATUS_ACCURACY

TOOL_SELECTION_ACCURACY
ARGUMENT_ACCURACY
VALID_TOOL_CALL_RATE
NO_TOOL_WHEN_REQUIRED_RATE
INVALID_TOOL_CALL_RATE
REDUNDANT_TOOL_CALL_RATE
TOOL_OUTPUT_CONSISTENCY
```

`STRUCTURED_RESULT_EXACT_ACCURACY` 要求整条 result 的类别、字段、timestamps 与 numeric values 全部匹配；有限 JSON float 表示差异只允许 absolute tolerance `<= 1e-9`。`T1_TREND_ACCURACY` 只评价 `trend_class` exact match，不再与 start/end/slope fidelity 混合。T2 timestamp error 仅在 reference 与 prediction 都有有效 detected timestamp 时汇总 eligible count、mean absolute error 与 max absolute error。paired summary 对 B0/B2 分别输出 structured exact、T1 trend、T2 detection/timestamp、T3 anomaly、T4 sensor-suspect accuracy；`TOOL_OUTPUT_CONSISTENCY` 保持 B2 专属。`answer` 文本仅作人工 audit field，不进行 significance test 或 H1 判定。

## 11. Hidden-Gold Isolation

Stage 4 public/hidden dataclasses 分离；model payload 由 allowlist 重构。递归 leakage tests 拒绝 ground truth、tool oracle、expected result/state/action/scope 及 nested oracle keys。禁止 serialize whole case。B2 第二轮只见 tool name/version/status/output，不见 hidden interpretation 或 expected state。

## 12. Mock / Negative / Determinism Tests

新增 30 项 Stage 4 tests 全部通过，覆盖 valid B0、valid B2 selection/final、wrong tool、wrong variable、wrong window、NO_TOOL、invalid JSON、multiple calls、tool contradiction、provider failure、hidden injection、numeric fidelity、公共 task definition、无偏类型 schema、T1 class-only accuracy、paired RQ1 summary、schema integrity、fairness、source binding、case/prompt determinism 与 artifact serialization。

```text
LEGACY_STAGE3_TESTS = 49/49 PASS
NEW_STAGE4_TESTS = 30/30 PASS
TOTAL_RELEVANT_TESTS = 79/79 PASS
```

## 13. Full No-API Dry Run

命令：

```text
.venv/bin/python -m aquareason.run_stage4_bounded \
  --model stage4-static-mock \
  --output-dir inputs/aquareason_stage4_runtime/static-preparation-v1
```

结果：

```text
CASES = 32
PAIRED_RECORDS = 64
B0_MOCK_ROUNDS = 32
B2_SELECTION_MOCK_ROUNDS = 32
B2_FINAL_MOCK_ROUNDS = 32
TOTAL_MOCK_ROUNDS = 96
PROVIDER_FAILURES = 0
PARSE_FAILURES = 0
CASE_SET_DETERMINISM = PASS
PROMPT_HASH_DETERMINISM = PASS
ARTIFACT_SERIALIZATION = PASS
API_CALLS = 0
```

Mock B0/B2 的 1.0 scores 只验证 pipeline 与 evaluator 的 positive path，不是 LLM observation，不支持 H1。

## 14. Frozen Execution Command

以下旧 formal-run 模板当前仍未授权，仅保留为 static preparation provenance；必须先由用户完成 synthetic provider smoke，且不得以本节模板替代 smoke：

```bash
cd /Users/cuihuafang/projects/LightRAG
read -s "AQUAREASON_LLM_API_KEY?API key: " && export AQUAREASON_LLM_API_KEY && echo
export AQUAREASON_LLM_BASE_URL='<OPENAI_COMPATIBLE_BASE_URL>'

.venv/bin/python -m aquareason.run_stage4_bounded \
  --execute \
  --model '<EXPLICIT_MODEL_ID>' \
  --output-dir /Users/cuihuafang/projects/LightRAG/inputs/aquareason_stage4_runtime/<RUN_NAME>
```

正式顺序冻结为 `TASK_THEN_HASH_ORDER`，即 builder 先按 `task_type`、再按 task 内 canonical hash 排序；runner 对每个 case 固定执行 `B0 → B2`。规模为 one model × 32 cases × B0/B2 × one independent run；retry/regeneration/auto-repair 均为 0。

## 15. Deferred Items and Stop State

```text
RIGHTS = OPEN; public benchmark/data release 前关闭
DEVICE_MAPPING = OPEN; formal leakage-safe split 前关闭
SPECIES_SYSTEM = OPEN; Stage 5 Knowledge Evidence/T5 前关闭

RAG_IMPLEMENTED = NO
KNOWLEDGE_EVIDENCE_IMPLEMENTED = NO
T5_IMPLEMENTED = NO
B3_IMPLEMENTED = NO
B4_IMPLEMENTED = NO
FORMAL_BENCHMARK_BUILT = NO
FORMAL_SPLIT_CREATED = NO
EXTERNAL_DATASET_DOWNLOADED = NO

STAGE4_CLOSED = NO
STAGE4_STATUS = PROVIDER_MODEL_BINDING_CANDIDATE_PENDING_USER_SMOKE
```

静态协议于此停止，等待用户本机 synthetic provider smoke；正式 32-case bounded API execution 仍未授权。
