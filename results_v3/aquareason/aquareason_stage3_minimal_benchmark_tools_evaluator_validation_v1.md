# AquaReason Stage 3：Minimal Benchmark + Tools + Evaluator Validation v1

```text
ACTIVE_BRANCH = aquareason-v1
CURRENT_STAGE = STAGE3_MINIMAL_BENCHMARK_TOOLS_EVALUATOR
DATASET_VERSION = GIT_SNAPSHOT_4cfa138e725db541e7ae14b89170909bef7dafb1
VALIDATION_SCOPE = INTERNAL_RESEARCH_ONLY
LLM_USED = NO
STAGE3_CLOSED = NO
STAGE4_AUTHORIZED = NO
STAGE3_STATUS = READY_FOR_GPT_STAGE3_REVIEW
```

## 1. Stage 3 Scope

本阶段只验证以下无 LLM 技术闭环：

```text
frozen FWI source rows
→ read-only canonical dataset layer
→ bounded Stage 3 internal-validation case
→ deterministic observation-side tool
→ hash-bound Observation Evidence
→ independently recomputing evaluator
→ machine-readable PASS / FAIL
```

未调用 LLM API，未实现 Knowledge Evidence、T5 runtime、Dual-Evidence Controller、B0–B4、prompt、RAG、正式 benchmark 或正式 DEV/TEST split。FWI rights 仍未关闭，因此实现与 derived validation artifact 仅供内部研究，不构成公开发布授权。

## 2. Files Created / Modified

新增 7 个独立模块文件：

```text
aquareason/__init__.py
aquareason/data.py
aquareason/tools.py
aquareason/evidence.py
aquareason/benchmark.py
aquareason/evaluator.py
aquareason/run_stage3_validation.py
```

新增 5 个测试文件：

```text
tests/aquareason/__init__.py
tests/aquareason/helpers.py
tests/aquareason/data_and_tools_tests.py
tests/aquareason/evidence_benchmark_evaluator_tests.py
tests/aquareason/stage3_pipeline_tests.py
```

新增 1 个小型 machine-readable validation artifact：

```text
results_v3/aquareason/aquareason_stage3_validation_summary_v1.json
```

该 artifact 为 4,994 bytes，SHA-256 为：

```text
53150341378bd3c6f687c8b4476b0039f1db14c64885763e6a85bacf9c8667f5
```

除本报告外没有创建其他正式报告。未修改已有 AquaReason Stage 1/Stage 2 文件、旧 formal experiment chain 或冻结 FWI 文件。

## 3. AquaReason Module Layout

| File | Minimal responsibility |
|---|---|
| `data.py` | 冻结文件 hash 验证、17 pond CSV loader、support-record loader、canonical rows/windows、duplicate/gap/source resolution |
| `tools.py` | T1 trend、T2 single change point、T3 QC/anomaly、T4 sensor-suspect evidence extraction |
| `evidence.py` | canonical JSON、SHA-256、Observation State priority、Observation Evidence |
| `benchmark.py` | 8-case bounded natural-data builder、public/runtime/hidden surfaces、独立 reference-generation surface |
| `evaluator.py` | source/hash/schema/tool/state 的独立复算与 machine-readable checks |
| `run_stage3_validation.py` | 无 LLM end-to-end runner 与 deterministic summary |

没有 service layer、registry framework、agent framework、workflow engine 或第三方时序依赖。

## 4. Frozen Dataset Interface

Canonical loader 默认逐文件验证 17 个 continuous CSV 及实际进入 T4 provenance 的 2 个 support CSV 的 Stage 2 SHA-256。加载结果为：

```text
CONTINUOUS_PONDS_LOADED = 17
CONTINUOUS_ROWS_LOADED = 72,750
VARIABLES = DO, pH, temperature
DEVICE_ID = UNKNOWN_PHYSICAL_DEVICE
```

每个 continuous row 保留：

```text
dataset_id
dataset_version
pond_id
source_file
source_row (physical CSV row number; header is row 1)
timestamp_original
timestamp_parsed
DO / pH / temperature raw values
three raw QC fields
duplicate_conflict
```

`timestamp_original` 不变；`timestamp_parsed` 使用 header 明示的 IST 本地时间语义，按 `%Y-%m-%d %H:%M:%S` 严格解析。没有猜测 UTC offset、没有转换 UTC、没有重采样、没有写回 CSV。window 起止为 inclusive boundaries。

## 5. Duplicate / Zero / Gap Handling

### Duplicate conflict

同 pond、同 timestamp 的 rows 若 variable values 或 QC projection 不同，则全部标记 `duplicate_conflict = true`，所有 source rows 均保留。实测保持 Stage 2 事实：254 conflicting groups、512 involved rows、2 ponds。T1/T2 对涉及该冲突的 window 返回 `CONFLICTING_INPUT`，不会取首条、末条、平均或随机消歧。

Observation State 仍严格遵守 Stage 1 优先级。若一个 conflict window 同时缺少完成当前任务所需的有效点，state 为更高优先级 `INSUFFICIENT`；tool status 仍保留 `CONFLICTING_INPUT` 供审计。Stage 3 的真实 conflict case 有足够点，因此 expected state 为 `CONFLICTING`。

### Zero artifact

DO、pH、temperature exact zero 始终保留在 raw value、source row、QC 和 hash projection 中，但不进入 T1/T2 的正常数值统计。zero 触发：

```text
PROGRAMMATIC_ANOMALY:ZERO_ARTIFACT
PUBLISHER_ZERO_ARTIFACT
evidence_authority = HARD_RECORDED
recommended_observation_state = SENSOR_SUSPECTED
```

这里的 hard authority 只指 publisher 已记录“zero 是 equipment artifact”这一事实，不把个别 row 外推为 confirmed physical sensor failure，也不解释成真实缺氧、pH=0 或 temperature=0。

### Gap / continuity

冻结的 operational rule 为：

```text
STAGE3_V1_OPERATIONAL_WINDOW_CONTINUITY_RULE =
adjacent sorted unique timestamps must be <= 20 minutes

SESSION_RULE = OPERATIONAL_FOR_STAGE3_V1
SESSION_RULE_IS_BIOLOGICAL_TRUTH = NO
```

T1/T2 builder 不跨 `>20 min` gap；直接请求此类分析 window 会 fail closed。T3 为验证真实 timestamp-gap anomaly，可以显式构造只读 gap diagnostic window；这不是连续 trend/change window，也不声称形成真实生态 session。

## 6. Deterministic Temporal Tool Contracts

### T1 — `stage3_endpoint_median_trend`, version `stage3_v1`

- 最少 6 个非 zero valid points；起点/终点统计分别为前/后 3 点 median。
- `slope_per_hour = (end_median - start_median) / valid_time_span_hours`。
- `STABLE` 按 endpoint delta 的冻结 tolerance 判定：DO `0.10 mg/L`、pH `0.02`、temperature `0.10 °C`。
- 其余按 delta 符号为 `INCREASING` / `DECREASING`。
- 输出包含 start/end、slope、class、`n_valid`、span 和 status。
- 这些阈值属于 `OPERATIONAL_GROUND_TRUTH`，未根据 LLM 表现调整。

### T2 — `stage3_single_mean_shift`, version `stage3_v1`

- 只实现一个 deterministic method：枚举满足两侧最少 4 点的 split，选择左右 mean absolute difference 最大者；tie 选择最早 split。
- 总 valid points 最少 8。
- change magnitude threshold：DO `1.0 mg/L`、pH `0.25`、temperature `1.0 °C`。
- 输出包含 detected、timestamp、index、signed magnitude、absolute score、`n_valid` 和 status。
- 自然 FWI validation case 检出一个 operational mean shift；该结果不是“真实世界唯一变化点”或 biological change point。

### T3 — `stage3_qc_anomaly_extract`, version `stage3_v1`

整合 publisher QC flags、`>20 min` timestamp gap 和 publisher-defined zero artifact。输出将 publisher flag 表示为 `RECORDED_QC_EVENT:*`，将程序复算信号表示为 `PROGRAMMATIC_ANOMALY:*`，并给出 affected source rows。两者不会统一改称 `REAL_SENSOR_FAILURE`。

### T4 — `stage3_sensor_suspect_extract`, version `stage3_v1`

提取 zero note、calibration、outage、hardware damage、uninstall/reinstall、conflicting duplicate、49-row handheld-comparison QC flag 和 explicit publisher QC。authority 只使用 `HARD_RECORDED / OPERATIONAL / WEAK`；recommended state 只使用 Stage 1 的五种 Observation State。generic publisher QC 单独命中时为 weak anomalous evidence，不自动升级为 confirmed fault。

```text
T5 = NOT_IMPLEMENTED_IN_STAGE3
```

## 7. Observation Evidence Implementation

正式结构精确包含 Stage 1 要求的 19 个字段：identity、dataset/version、pond/device/window、variable/unit、bounds、tool/version/args/status/output、`qc_state`、source rows、source hash 和 evidence hash。

`source_rows` 使用：

```text
file + physical row_number + timestamp_original
```

可由 evaluator 回查 continuous raw record 或 support raw record。`source_hash` 对所有参与证据的完整 canonical row projections 计算；`evidence_hash` 对除自身外的全部 Evidence 字段计算。

Canonical serialization 冻结为：UTF-8 JSON、lexicographic key ordering、compact separators、禁止 NaN/Infinity、finite IEEE-754 binary64 使用 Python 3.11 JSON shortest round-trip decimal、`-0.0` canonicalized to `0.0`、timestamp 使用 `YYYY-MM-DD HH:MM:SS`。任一受保护字段、source ref 或 tool output mutation 均改变 hash 或被 evaluator 拒绝。

## 8. Benchmark Case Visibility Contract

Case 在类型层面拆为三个独立 dataclass：

```text
PublicCase
RuntimeProtocol
HiddenGold
```

`model_visible_payload()` 和 `runtime_payload()` 均通过显式 allowlist 重新构造，不序列化完整 case。递归 leakage guard 禁止所有 Stage 1 hidden gold names，包括 nested `tool_oracle` members 和 `UNKNOWN-target`。

Stage 3 builder 生成 8 个 natural FWI internal-validation cases：normal trend、operational change point、recorded QC、natural gap、zero artifact、calibration anchor、insufficient window、conflicting duplicate。没有 signal injection；synthetic vectors 只存在于 implementation tests。

```text
BENCHMARK_STATUS = STAGE3_INTERNAL_VALIDATION_ONLY
FORMAL_BENCHMARK_BUILT = NO
FORMAL_SPLIT_CREATED = NO
```

这些 cases 不得在 Stage 4/8 自动继承为正式 DEV 或 TEST。

## 9. Independent Evaluator

三种 surface 已分离：

1. `benchmark.py` 生成 sealed operational/hard-record reference；
2. `tools.py` 是未来 agent-callable execution surface；
3. `evaluator.py` 使用独立本地实现重新解析 source refs，并重新计算 tool args/status/output、anomaly/sensor evidence、Observation State 和 hashes。

Evaluator 不调用 `tools.py` 的被测函数，也不把 tool 返回直接当 gold。它同时比较独立 recomputation 与 benchmark reference，输出 per-check booleans、error list 和 case-level PASS/FAIL。T1/T2 labels 明确保持 `OPERATIONAL_GROUND_TRUTH`；golden vectors 进一步交叉核验三个 surface 的基本数学行为。

## 10. Golden / Negative / Determinism Tests

测试命令：

```text
.venv/bin/python -m unittest discover -s tests/aquareason -p '*_tests.py' -v
```

结果：

```text
TOTAL_TESTS = 40
TESTS_PASSED = 40
TESTS_FAILED = 0
```

Golden vectors 覆盖 strictly increasing、strictly decreasing、flat、single obvious shift、no shift、insufficient points 和 conflicting duplicate。人工向量只验证实现，不是 FWI benchmark case。

Negative tests 覆盖 missing source、unknown pond、unknown variable、unknown tool、invalid args、insufficient values、conflicting duplicate、hash/tool-output mutation、source-row mutation、hidden-gold leakage attempt。全部 fail closed。

Determinism tests 重建 builder 和完整 pipeline 至少两次，核验相同 case/window IDs、canonical outputs、source hashes、evidence hashes 与 summary。Python dictionary insertion order、filesystem order和 timezone conversion 均不参与身份漂移。

Raw-source tests 复核进入 loader/provenance 的冻结 file hashes，并验证 FWI 内层 Git worktree clean。

## 11. End-to-End Validation Results

执行命令：

```text
.venv/bin/python -m aquareason.run_stage3_validation \
  --output results_v3/aquareason/aquareason_stage3_validation_summary_v1.json
```

结果：

```text
REAL_FWI_INTERNAL_CASES = 8
CASES_PASSED = 8
CASES_FAILED = 0
DETERMINISM_PASSED = YES
CASE_IDENTITY_DETERMINISM_PASSED = YES
```

Observation State coverage：

```text
VALID = 2
ANOMALOUS = 2
SENSOR_SUSPECTED = 2
INSUFFICIENT = 1
CONFLICTING = 1
```

Tool coverage：

```text
T1 trend = 3
T2 change point = 1
T3 anomaly = 2
T4 sensor-suspect evidence = 2
```

因此真实 FWI source rows → canonical window → deterministic tool → Observation Evidence → independent evaluator 的最小无 LLM 闭环可稳定复算并 machine-validate。

## 12. Known Limitations and Deferred Items

- Rights 仍为 `UNRESOLVED`；不得公开 raw data 或 derived benchmark。
- Stable physical device mapping 仍缺失；`device_id` 固定为 `UNKNOWN_PHYSICAL_DEVICE`，未建立 leakage-safe split。
- Species 与具体 culture system 仍未知；T5、Knowledge Evidence 与 species/system claims 均未实现。
- `>20 min` 只是 Stage 3 V1 window operational rule，不是 biological session truth。
- Trend/change point definitions 只验证冻结工具 contract，不证明 biological trend、唯一真实 change point 或 causality。
- Sensor-suspect evidence 表示应复核，不等于 confirmed physical sensor failure。
- 8-case set 只用于 pipeline contract closure，不支持统计泛化结论。
- 没有 formal event grouping、formal DEV/TEST、external validation、ARA join、LLM、RAG、controller 或 B0–B4 experiment。

## 13. Stage 3 Gate Decision

Gate checklist 全部通过：canonical loader、raw immutability、duplicate preservation、zero policy、T1–T4 tools、Observation Evidence、source traceability、two hashes、visibility separation、hidden-gold leakage defense、independent evaluator、determinism 和 full no-LLM pipeline。

```text
STAGE3_GATE = PASS_FOR_INDEPENDENT_REVIEW
STAGE3_STATUS = READY_FOR_GPT_STAGE3_REVIEW
STAGE3_CLOSED = NO
STAGE4_STARTED = NO
STAGE4_AUTHORIZED = NO
```

本报告不自行关闭 Stage 3；实现于此停止，等待 GPT 独立审查。
