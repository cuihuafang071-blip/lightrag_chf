# AquaReason Stage 2：FWI 数据集 Admission + Freeze 审计 v1

```text
AUDIT_DATE = 2026-08-24
ACTIVE_BRANCH = aquareason-v1
PRE_AQUAREASON_FREEZE_COMMIT = 7d86e12e2ad1cce920bd00d4ccbfae6223352d79
PRE_AQUAREASON_FREEZE_TAG = pre-aquareason-freeze-20260824
CURRENT_STAGE = STAGE2_DATASET_ADMISSION_AND_FREEZE_ONLY
DATASET_ADMISSION = CONDITIONAL_ADMIT
STAGE2_STATUS = READY_FOR_GPT_STAGE2_REVIEW
```

## 1. Audit Scope and Authority

本报告只审计 FWI 主数据候选的权利、身份、真实文件、schema、时序、实体、变量、QC/event、ground-truth 来源和 split 可行性。未实现 temporal tools、benchmark builder、正式 split、AquaReason schema/controller，未调用 LLM API，未运行实验，未下载 external validation 数据。

权威顺序如下：

1. `results_v3/aquareason/aquareason_research_problem_and_benchmark_design_v1.md`（Stage 1 frozen contract）；
2. `results_v3/research_direction_evaluation/aquareason_direction_feasibility_audit_v1.md`；
3. FWI 官方 landing page、FWI 官方 GitHub 仓库与下载包内 README/数据文件；
4. 本次对冻结 commit `4cfa138e725db541e7ae14b89170909bef7dafb1` 的一次性本地统计。

Stage 1 contract 优先。feasibility audit 中关于 FWI 的描述只有在本报告重新核验后才作为事实。旧 LightRAG registry、KB manifest、runner、evaluator 和 controller 仅为冻结治理资产；本次未修改或迁移。

审计口径：CSV 为程序化统计主表；XLSX 为原始格式与 sheet/条件格式权威。17 个 pond CSV 的前四列与对应 XLSX sheet 逐行复核为 `17/17` 数据行和数值完全一致；CSV 额外显式化了 XLSX 条件格式产生的 QC 文本列。

## 2. Official Source, Version and License / Rights

### 2.1 官方身份

| Field | Frozen fact | Evidence status |
|---|---|---|
| Owner / publisher | Fish Welfare Initiative (FWI) | `EXPLICIT_METADATA` |
| Canonical name | Continuous Water Quality Monitoring Data — Fish Welfare Initiative | `EXPLICIT_METADATA` |
| Official landing page | https://www.fishwelfareinitiative.org/post/cm-data | 官方；访问 2026-08-24 |
| Official repository | https://github.com/fish-welfare-initiative/Data-Campaign-Data | FWI 官方组织仓库；访问 2026-08-24 |
| Official repository metadata | https://api.github.com/repos/fish-welfare-initiative/Data-Campaign-Data | `license: null`, size 2,234 KiB, default branch `main`；访问 2026-08-24 |
| Frozen source commit | `4cfa138e725db541e7ae14b89170909bef7dafb1` | 本地 clone 与官方 `main` HEAD 一致 |
| Frozen commit permalink | https://github.com/fish-welfare-initiative/Data-Campaign-Data/tree/4cfa138e725db541e7ae14b89170909bef7dafb1 | 不随 `main` 漂移 |
| Commit date / subject | 2026-08-07；`Continuous water quality monitoring data (Nov 2025 - Jan 2026)` | Git commit metadata |
| Release / tag / DOI | `ABSENT` | 官方仓库无 tag、release 或 DOI |
| Dataset version | `GIT_SNAPSHOT_4cfa138e725db541e7ae14b89170909bef7dafb1` | 本报告定义的可复现 snapshot ID；不是 publisher-issued semantic version |

官方 landing page 明示：在 Eluru, Andhra Pradesh, India 的 fish farms 部署 16 台 continuous monitors；handheld 数据自 2025-11-20 开始，monitors 分批安装至 12 月中旬，活动持续至 2026-01-29；continuous monitors 每 15 分钟采集，4 个 pond 只有 handheld 数据。真实 continuous CSV 则延伸至 2026-01-30 23:45:39 IST，故报告分别冻结“官方活动日期”和“文件内实际时间范围”，不把二者混同。

### 2.2 License / rights 判定

官方仓库没有 `LICENSE` 文件；GitHub repository metadata 的 `license` 为 `null`。README 的唯一 rights 文字是将数据公开用于支持 research，并要求使用者引用 FWI。它说明研究目的与 attribution 意图，但没有命名标准许可证，也没有授予 derivative works、benchmark labels、publication excerpts、commercial use、share-alike 或 raw redistribution 的明确权利。

```text
LICENSE = CUSTOM README NOTICE ONLY; NO STANDARD LICENSE
RIGHTS_STATUS = UNRESOLVED
PUBLICLY_ACCESSIBLE = YES
LICENSED_FOR_REUSE = NOT ESTABLISHED
ATTRIBUTION_REQUIREMENT = CITE_FISH_WELFARE_INITIATIVE
COMMERCIAL_RESTRICTIONS = UNKNOWN
SHARE_ALIKE_REQUIREMENT = UNKNOWN
DATA_USE_RESTRICTIONS = UNKNOWN
```

| Question | Audit answer |
|---|---|
| 1. 能否用于学术研究？ | `LIMITED_YES_FOR_AUDIT/RESEARCH_USE`: README 明示 research-support 目的并要求引用；但这不是完整许可证。 |
| 2. 能否分析和程序化变换？ | `UNRESOLVED_AS_A_LEGAL_GRANT`: 本次内部统计与核验符合明示研究目的；正式变换权未写明。 |
| 3. 能否生成 benchmark case / derived labels？ | `UNRESOLVED`; 没有 derivative benchmark 权利条款。 |
| 4. 能否在论文发表统计结果和示例？ | `UNRESOLVED`; 统计性研究输出符合发布意图，但示例、逐行数据和发表权没有明确授权。 |
| 5. 原始数据能否随代码重新分发？ | `NO_PERMISSION_FOUND`; 在获得明确许可前不得重新分发。 |
| 6. 若不再分发原始数据，能否只发布 builder / manifest / hashes？ | `TECHNICALLY_FEASIBLE_AND_CONSERVATIVE`; builder 可从官方 commit 获取，manifest/hash 不打包原始数据。公开 derived labels 仍须先关闭 derivative-rights 问题。 |

因此 rights gate 不得写成 pass。公开可下载不等于可再利用或再发布；该项触发 Stage 2 license 硬停止规则，并直接阻止 `ADMIT_AS_PRIMARY_DATASET`。

## 3. Local Dataset Identity and File Manifest

```text
DATASET_ALREADY_LOCAL = NO
DATASET_DOWNLOADED = YES
LOCAL_DATASET_PATH = /Users/cuihuafang/projects/LightRAG/inputs/aquareason_stage2_fwi/Data-Campaign-Data
LOCAL_STORAGE_POLICY = GIT_IGNORED_BY_EXISTING /inputs/ RULE
FORMAL_DATA_FILES = 25 (3 XLSX + 22 CSV)
FORMAL_DATA_BYTES = 4,902,194
ALL_NON_GIT_FILES = 27 (formal data + README.md + .gitignore)
ALL_NON_GIT_BYTES = 4,908,837
```

未使用 ZIP，因此无 ZIP hash。仓库 clone 的 `.git/` 仅用于来源 commit 验证，不计入 formal data bytes。

### 3.1 XLSX 与支持 CSV manifest

`Rows` 为文件中的数据记录数；多行 header/标题不计入。XLSX 的逐 sheet 行列见下一表。

| File | Bytes | Rows / shape | SHA-256 |
|---|---:|---|---|
| `Analysis ProDSS vs Continuous Monitors.xlsx` | 12,883 | 1 sheet | `9107cc6b99fce0cf94323e6c030a00a82011d30070b20496c07667c7d6e1148a` |
| `Comparison ProDSS vs Continuous Monitors.xlsx` | 10,775 | 1 sheet | `235d35922bdb7000fd38df77488ad9ab49aa8da94ec365d7f972dc1586aa9c8f` |
| `Data Campaign Data.xlsx` | 1,901,653 | 20 sheets | `f0eb128bcc48efd2ae9b5f0ac6a09dea1ef039dce92e8d11f346cd9190a18094` |
| `csv/Continuous_Monitor_vs_ProDSS_Comparison.csv` | 3,532 | 49 rows; 13 columns with two-row header | `3bd7c665bc2f9a1cdc00590c4db256b76a5b56ff5e7b9e238aeb92532552e5f7` |
| `csv/Key_Events.csv` | 2,105 | 21 rows; 5 columns after title/header | `9f39301daef6697639872f55777b684bc8dd021dc52c65d5d5546b20b387324e` |
| `csv/ProDSS_and_Photometer.csv` | 11,659 | 287 rows; 9 columns | `265d91722024ce17d8653d5bb268b2bab52eb6863cd85a2c9d733e8c4166c7b1` |
| `csv/ProDSS_vs_Continuous_Monitors_Comparison.csv` | 6,917 | 29 rows; 24 columns after four-row header | `7653b3558558739d14df4ded6b92a31a927b2d56383f5285282ba8c77a17fbf9` |
| `csv/QC_Flags.csv` | 2,094 | 9 logical rows after header; 3 columns | `0385494f85c04e9c0df866ed92e5fc8591d63d00d23f01d767b4491960af3b31` |

Administrative identity files: `README.md` is 6,452 bytes, SHA-256 `a799ff086738a5771ca98806e0b40533d50943459525b8a156cc0abde161c0f7`; `.gitignore` is 191 bytes, SHA-256 `fd146acf70a62098ae90debf05be9d68695547561280a5e300d8f379735a14a8`.

### 3.2 Pond CSV manifest

所有文件均为 7 列；`Rows` 不含 header。

| File | Bytes | Rows | SHA-256 |
|---|---:|---:|---|
| `csv/ara2_0677080b.csv` | 121,285 | 3,042 | `e69a7dc69382dfa667145d6c1b7df83d4321466f5952edc858e167e8f3815d12` |
| `csv/ara2_0f143c64.csv` | 182,347 | 4,470 | `7b9f7e1665b61da56cd0642867f7eecbd9bf699cb59247baecf3a115b13fbdb7` |
| `csv/ara2_148f1633.csv` | 94,838 | 2,298 | `cd555a71f0f8fa29b48ab75cd80843146360e6dd7fc99524ac67fb937bf2bf99` |
| `csv/ara2_176528d3.csv` | 168,038 | 4,149 | `8eba754832eadd72da88c98d00eddf077a3c04322856f5c510a688be6a1407a9` |
| `csv/ara2_29660d32.csv` | 223,333 | 5,592 | `8d6269575efa48f356215654c9eec6ee73c5f50acbbb79cf9b9277f75f2afca4` |
| `csv/ara2_3b2f3973.csv` | 204,582 | 4,930 | `d22ef53090f710fac8b44701d95dbac056207c30c60b5e420f3446752451a2c2` |
| `csv/ara2_3eab831e.csv` | 227,932 | 5,584 | `4b4877713f8b90fce73d16f8dcd29c7feb7ef05c4181707a3a851e1910659a7c` |
| `csv/ara2_3ed4df8e.csv` | 188,465 | 4,665 | `35f18e11cb25a2e6158cdf6fd376d2b03e0387d4b57e536ec2fcdbde16520c13` |
| `csv/ara2_45e1cde5.csv` | 178,369 | 4,414 | `24ae63279d940069a4c04fd633e6864ea25ce6289460edfa1244abfc76628539` |
| `csv/ara2_4f79fc8d.csv` | 177,750 | 4,436 | `2042ce218795c7c87a1c78916789ace760217f458d6df05ccf60ec7514d774cd` |
| `csv/ara2_573a2826.csv` | 183,105 | 4,480 | `ff5e6f179005cae545bd0d76281f7a1d025a1b4ef4286f6ff6bc10b9f6486dda` |
| `csv/ara2_6ca69422.csv` | 155,416 | 3,776 | `7b53eae09f8e38893c432aced38e02d4592d6651b878a633b9bbe63d7c7e0a43` |
| `csv/ara2_858b914c.csv` | 92,786 | 2,338 | `1e0cfb075cf85607061b873a0948533ac1d9955a9777f29800a3dbcfaba1d45e` |
| `csv/ara2_b3d128ac.csv` | 177,314 | 4,435 | `38a25bb701103222037891d47e79881df712cd47cec748d52e16726f1aad9f55` |
| `csv/ara2_c9cdacda.csv` | 220,288 | 5,477 | `e9284db18fe004fb36b679b76a7f561b6e501c9e185a833bb587da8ef3240d3a` |
| `csv/ara2_ca187575.csv` | 175,796 | 4,206 | `099a3296f51239033999ea129ca4644d959a6a98f751f6ca01aefcfabcb68f4e` |
| `csv/ara2_d52ddb31.csv` | 178,932 | 4,458 | `507091226aa25c1d03c6cdb925fa7658013d0c2ec8d89bdb50d386e1b6af2085` |

### 3.3 XLSX sheet manifest

| Workbook / sheet | Non-empty rows | Columns | Notes |
|---|---:|---:|---|
| `Analysis...xlsx / Comparison of WQPs` | 33 | 23 | 4 header/context rows + 29 comparison records |
| `Comparison...xlsx / Sheet1` | 51 | 12 | 2 header rows + 49 records |
| `Data Campaign Data.xlsx / Key_Events` | 23 | 5 | title + header + 21 pond rows |
| `Data Campaign Data.xlsx / QC_Flags` | 9 | 23 formatted extent | 7 named rules plus title/note; formatting inflates worksheet extent to 998 rows |
| `Data Campaign Data.xlsx / ProDSS & Photometer` | 288 | 8 | header + 287 records |
| `Data Campaign Data.xlsx / ara2_0677080b` | 3,043 | 4 | header + 3,042 records |
| `... / ara2_0f143c64` | 4,471 | 4 | header + 4,470 records |
| `... / ara2_148f1633` | 2,299 | 4 | header + 2,298 records |
| `... / ara2_176528d3` | 4,150 | 4 | header + 4,149 records |
| `... / ara2_29660d32` | 5,593 | 4 | header + 5,592 records |
| `... / ara2_3b2f3973` | 4,931 | 4 | header + 4,930 records |
| `... / ara2_3eab831e` | 5,585 | 4 | header + 5,584 records |
| `... / ara2_3ed4df8e` | 4,666 | 4 | header + 4,665 records |
| `... / ara2_45e1cde5` | 4,415 | 4 | header + 4,414 records |
| `... / ara2_4f79fc8d` | 4,437 | 4 | header + 4,436 records |
| `... / ara2_573a2826` | 4,481 | 4 | header + 4,480 records |
| `... / ara2_6ca69422` | 3,777 | 4 | header + 3,776 records |
| `... / ara2_858b914c` | 2,339 | 4 | header + 2,338 records |
| `... / ara2_b3d128ac` | 4,436 | 4 | header + 4,435 records |
| `... / ara2_c9cdacda` | 5,478 | 4 | header + 5,477 records |
| `... / ara2_ca187575` | 4,207 | 4 | header + 4,206 records |
| `... / ara2_d52ddb31` | 4,459 | 4 | header + 4,458 records |

## 4. File-Level Schema and Units

### 4.1 Continuous pond tables

17 个 CSV 的 schema 完全一致：

| Column | Type observed | Unit / semantics | Status |
|---|---|---|---|
| `Date/Time (IST)` | timestamp string, second precision | timezone label `IST`; numeric UTC offset absent | `EXPLICIT_METADATA` |
| `DO (mg/L)` | numeric | mg/L | `EXPLICIT_METADATA` |
| `pH` | numeric | dimensionless; validation table writes `pH (-)` | `EXPLICIT_METADATA` |
| `Temperature (°C)` | numeric | degrees Celsius | `EXPLICIT_METADATA` |
| `QC_Flag_DateTime` | nullable text, semicolon-separated | gap/flyover flags | `EXPLICIT_METADATA` |
| `QC_Flag_DO` | nullable text, semicolon-separated | DO QC flags | `EXPLICIT_METADATA` |
| `QC_Flag_pH` | nullable text, semicolon-separated | pH QC flags | `EXPLICIT_METADATA` |

Pond ID 来自文件名，未在表内重复。没有 species、culture-system subtype、hardware device ID/serial、sensor model、session ID 或 formal event-group ID。

### 4.2 Support tables

- `Key_Events.csv`: `Device IDs`, `Installation Date`, `Sensors Calibration`, `Important Activities During Campaign`, `Cleaning Days`。第一列实际值是 README 所定义的 `ara2_...` pond IDs；表头却称 Device IDs，因此硬件身份语义为 `AMBIGUOUS`。
- `ProDSS_and_Photometer.csv`: pond/date/time、ammonia、chlorophyll-a、ProDSS DO/pH/temperature、QC flag。`Pond ID` 使用 Excel merged-cell style：287 行中 266 行为空，需只读 forward-fill 才能恢复所属 pond；原始值未修改。
- `Continuous_Monitor_vs_ProDSS_Comparison.csv`: 49 个 pond/date/time 对照，含 DO/pH/temperature 的 ProDSS、monitor 和 absolute difference，以及 QC flag。
- `ProDSS_vs_Continuous_Monitors_Comparison.csv`: 29 个早期 validation-study 记录，多行 header，包含 ProDSS、两家 monitor、pH pen、cloud cover、cleaning 与 free-text context；缺少 pond/device stable ID。
- `QC_Flags.csv`: 7 个 QC 规则的颜色、名称和说明，并有 zero-value equipment-artifact note。

### 4.3 Metadata presence classification

| Required item | Status | Finding |
|---|---|---|
| Timestamp | `EXPLICIT_METADATA` | `Date/Time (IST)` / date + time fields |
| Timezone | `EXPLICIT_METADATA` | `IST` label；UTC offset 未写入值 |
| Pond identifier | `EXPLICIT_METADATA` | 21 unique pond IDs dataset-wide；17 continuous + 4 handheld-only |
| Hardware device identifier | `ABSENT / AMBIGUOUS` | 16 monitors reported，未给 stable serial/mapping；17 pond files |
| Species | `ABSENT` | 该 repository 内无 species 字段或 pond→species mapping |
| Culture system | `PARTIAL_EXPLICIT_METADATA` | 官方说明为 fish farms / pond aquaculture；具体 system subtype 不存在 |
| Variable units | `PARTIAL` | DO、temperature、chlorophyll-a 明确；pH dimensionless；ammonia unit `UNKNOWN` |
| QC columns | `EXPLICIT_METADATA` | 3 个 continuous QC columns + support-table flags |
| Maintenance/event columns | `EXPLICIT_METADATA` | Key Events 与 validation comparison 中存在 |
| Handheld comparison | `EXPLICIT_METADATA` | 49 个 main-campaign paired records；另 29 个 validation-study records |
| Missing encoding | `EXPLICIT_FROM_FILES` | blank、`NA`/`N/A`；validation table 另有 `?`, `Select`, approximate time `~...` |
| Sentinel values | `EXPLICIT_METADATA` | continuous table 的 exact zero 被 README/QC note 定义为 equipment artifact |

## 5. Temporal Coverage and Cadence

连续数据共 `72,750` 行。所有 17 个 pond 的 cadence mode 均为 15 分钟；按每 pond 排序并在计算间隔前折叠 exact duplicate timestamps 后，共 72,475 个正时间间隔：

```text
EXACT_15_MIN_INTERVALS = 70,220 / 72,475 = 96.8886%
WITHIN_14_TO_16_MIN = 70,827 / 72,475 = 97.7261%
P50 = 15 min
P95 = 15 min
P99 = 30 min
MIN_POSITIVE_INTERVAL = 1 sec
MAX_INTERVAL = 14,025 min (233 h 45 min)
ACTUAL_GAPS_GT_20_MIN = 1,645
ESTIMATED_MISSING_15_MIN_SLOTS_ACROSS_GT20_GAPS = 6,499
NULL_TIMESTAMPS = 0
NONMONOTONIC_STEPS_IN_FILE_ORDER = 0
```

`6,499` 是按 `round(gap/15 min)-1` 的审计估计，不是正式缺测算法。间隔分布为：`>20–60 min: 1,501`，`>60 min–6 h: 117`，`>6–24 h: 21`，`>24 h: 6`。没有 `>16–20 min` 的正间隔。

| Pond | Rows | Start (IST) | End (IST) | Exact duplicate extra rows | Gaps >20 min | Gaps >60 min |
|---|---:|---|---|---:|---:|---:|
| ara2_0677080b | 3,042 | 2025-12-14 02:15:00 | 2026-01-30 23:45:00 | 0 | 63 | 7 |
| ara2_0f143c64 | 4,470 | 2025-12-13 23:30:00 | 2026-01-30 23:45:00 | 0 | 94 | 3 |
| ara2_148f1633 | 2,298 | 2026-01-04 08:15:00 | 2026-01-30 23:45:12 | 0 | 98 | 21 |
| ara2_176528d3 | 4,149 | 2025-12-14 02:15:00 | 2026-01-30 23:45:00 | 0 | 158 | 27 |
| ara2_29660d32 | 5,592 | 2025-11-28 21:30:00 | 2026-01-30 23:45:00 | 0 | 138 | 8 |
| ara2_3b2f3973 | 4,930 | 2025-11-30 05:00:02 | 2026-01-30 23:45:00 | 0 | 40 | 5 |
| ara2_3eab831e | 5,584 | 2025-11-29 16:15:01 | 2026-01-30 23:45:39 | 0 | 209 | 26 |
| ara2_3ed4df8e | 4,665 | 2025-12-13 16:30:05 | 2026-01-30 23:45:00 | 224 | 61 | 5 |
| ara2_45e1cde5 | 4,414 | 2025-12-14 01:30:00 | 2026-01-30 23:45:00 | 0 | 134 | 4 |
| ara2_4f79fc8d | 4,436 | 2025-12-14 01:30:00 | 2026-01-30 23:45:00 | 0 | 106 | 5 |
| ara2_573a2826 | 4,480 | 2025-12-14 00:00:00 | 2026-01-30 23:45:00 | 0 | 67 | 7 |
| ara2_6ca69422 | 3,776 | 2025-12-17 05:30:00 | 2026-01-30 23:45:00 | 34 | 73 | 5 |
| ara2_858b914c | 2,338 | 2025-11-28 22:00:01 | 2025-12-24 16:00:09 | 0 | 31 | 7 |
| ara2_b3d128ac | 4,435 | 2025-12-14 01:15:00 | 2026-01-30 23:45:00 | 0 | 118 | 2 |
| ara2_c9cdacda | 5,477 | 2025-12-03 13:01:00 | 2026-01-30 23:45:23 | 0 | 70 | 6 |
| ara2_ca187575 | 4,206 | 2025-12-13 23:45:00 | 2026-01-30 23:45:00 | 0 | 92 | 3 |
| ara2_d52ddb31 | 4,458 | 2025-12-14 01:15:00 | 2026-01-30 23:45:00 | 0 | 93 | 3 |

“approximately 15-minute data”对所有 17 个 continuous pond 文件成立，但不是完整规则网格：存在秒级 jitter、1,645 个 >20 min gaps 和少量极长 outage。

重复时间戳不是简单同值重复：`ara2_3ed4df8e` 有 220 组（216×2、4×3；444 rows，224 extra），`ara2_6ca69422` 有 34 组（68 rows，34 extra）；合计 254 组、512 involved rows、258 extra rows，所有组均至少有一个数值或 QC 字段冲突。正式 builder 前必须有不使用 TEST 信息的 provenance/消歧规则。

`IST` 在 header 中明确；文件不含 UTC offset。没有发现文件内 DST 字段或 DST transition。不得在本阶段替换为 UTC 或猜测时区转换规则。

## 6. Pond / Device / Species / System Coverage

```text
PONDS = 21 dataset-wide unique IDs
CONTINUOUS_PONDS = 17
HANDHELD_ONLY_PONDS = 4
CONTINUOUS_MONITOR_DEVICES = 16 reported; stable device IDs/mapping ABSENT
SPECIES = UNKNOWN (0 explicit species categories)
CULTURE_SYSTEMS = UNKNOWN as a count; broad pond/fish-farm context only
```

真实映射能力：

| Mapping | Audit result |
|---|---|
| pond → continuous series | 17 个 `ara2_...` file/sheet，可明确映射 |
| pond → device | `UNKNOWN`; 16 devices 对 17 continuous pond files，且 Key Events 记录至少一次设备卸载后移至另一 pond，但没有 stable hardware ID |
| pond → species | `ABSENT` |
| pond → culture system | 只能映射到 broad fish-farm/pond context；具体类别 `UNKNOWN` |
| device → variables | Hardware ID 不存在；measurement-method 层面 continuous monitor = DO/pH/temperature，ProDSS = DO/pH/temperature/chlorophyll-a，photometer = ammonia |
| variable → unit | DO mg/L；pH dimensionless；temperature °C；chlorophyll-a µg/L；ammonia unit `UNKNOWN` |

17 continuous IDs 全部出现在 49-row main-campaign ProDSS comparison。21 个 pond IDs 全部出现在 ammonia table；4 个额外 IDs 只在 handheld/Key Events 中出现。

## 7. Variable Coverage and Missingness

### 7.1 Continuous monitor variables

Raw missingness 只表示空单元；publisher 明确 zero 是 equipment artifact，因此同时给出 zero sentinel。

| Variable | Presence / pond coverage | Non-missing | Raw missing rate | Zero sentinel | Raw range | Non-zero range | Time coverage |
|---|---|---:|---:|---:|---|---|---|
| DO | 17/17 | 72,750 | 0% | 131 (12 ponds) | 0–25.56 mg/L | 0.01–25.56 mg/L | 2025-11-28 21:30–2026-01-30 23:45:39 IST |
| pH | 17/17 | 72,750 | 0% | 516 (14 ponds) | 0–9.24 | 5.30–9.24 | same per corresponding pond series |
| Temperature | 17/17 | 72,750 | 0% | 111 (12 ponds) | 0–36.0 °C | 20.6–36.0 °C | same per corresponding pond series |

至少一个 zero 的 row 共 631（0.8674%）。其中 `ara2_3ed4df8e` 的 DO/temperature zero 主要覆盖 2026-01-05 至 2026-01-08；`ara2_ca187575` 有 495 个连续 pH=0，覆盖 2026-01-25 18:15 至 2026-01-30 23:45。README/QC note 明确这些 zero 不是真实水质值；本报告不据此实现过滤算法。

### 7.2 Handheld / photometer variables

以下 missing rate 以 287 个 `ProDSS_and_Photometer.csv` schedule rows 为分母：

| Variable | Unit | Pond coverage | Non-missing | Missing rate | Range | Time coverage |
|---|---|---:|---:|---:|---|---|
| Ammonia (TAN NH3-N) | `UNKNOWN` | 21 | 287 | 0% | 0.01–1.88 | 2025-11-20–2026-01-29 |
| Chlorophyll-a | µg/L | 20 | 134 | 53.31% | 10.05–172.85 | 2025-11-20–2026-01-29 |
| DO (ProDSS) | mg/L | 8 | 87 | 69.69% | 1.70–18.36 | 2025-11-20–2026-01-29 |
| pH (ProDSS/Pen) | dimensionless | 10 | 90 | 68.64% | 7.88–10.48 | 2025-11-20–2026-01-29 |
| Temperature (ProDSS) | °C | 9 | 88 | 69.34% | 24.5–28.6 | 2025-11-20–2026-01-29 |

主 campaign comparison 另有 49 个 paired rows、17 ponds、2025-12-15 至 2026-01-29：ProDSS 三变量均 49/49；monitor DO/temperature 48/49，monitor pH 47/49。它是 T4 最有价值的独立 measurement-method asset，但不是完整传感器故障金标准。

## 8. QC / Maintenance / Event Asset Audit

| Asset / claim | Status | File-level evidence and boundary |
|---|---|---|
| QC flags exist | `CONFIRMED_EXPLICIT_RECORD` | 17 pond CSV 有三类 QC columns；7 个规则在 `QC_Flags.csv` 定义 |
| Timestamp gaps | `CONFIRMED_EXPLICIT_RECORD` + `CONFIRMED_DERIVABLE` | 3,116 `time_gap_>20min` flagged measurements；timestamp 实算 1,645 个 >20 min adjacent gaps。flag count 不是独立 gap count |
| DO jumps | `CONFIRMED_EXPLICIT_RECORD` | 3,338 `DO_jump_>2` flag cells，17/17 ponds；只确认规则触发，不确认 fault 原因 |
| pH jumps | `CONFIRMED_EXPLICIT_RECORD` | 75 `pH_jump_>1` flag cells，14/17 ponds；只确认规则触发 |
| DO near zero | `CONFIRMED_EXPLICIT_RECORD` | 272 `DO_<0.1` flag cells，14/17 ponds |
| DO >10 before noon | `CONFIRMED_EXPLICIT_RECORD` | 1,193 flag cells，16/17 ponds |
| pH out of range | `CONFIRMED_EXPLICIT_RECORD` | 541 flag cells，14/17 ponds；其中包含 publisher-defined pH=0 artifacts |
| Exact zero values | `CONFIRMED_EXPLICIT_RECORD` | 631 rows 有至少一个 zero；README/QC note 明示为 equipment artifact，但个别 cause 不得统一外推 |
| Probe cleaning | `CONFIRMED_EXPLICIT_RECORD` | Key Events 给出 campaign cleaning schedule；validation comparison 有 7 个 `probes_cleaned` rows。后者缺 pond/device stable ID，不能自动绑定全部 17 series |
| Calibration | `CONFIRMED_EXPLICIT_RECORD` | 16/17 continuous pond rows有 calibration date：12 on Jan 8、4 on Jan 9；1 missing |
| Reset | `AMBIGUOUS` | README 将 zero 的常见原因列为 reset/initialization/outage，并称 Jan 8 likely coordinated calibration/firmware event；无逐设备明确 reset record |
| Outage / stopped reporting | `CONFIRMED_EXPLICIT_RECORD` | Key Events 明示 `ara2_0677080b` Jan 18–25 stopped pushing；README/QC note另指 `ara2_3ed4df8e` multi-day zero outage 和 `ara2_ca187575` reinstall 后 pH=0 |
| Hardware damage | `CONFIRMED_EXPLICIT_RECORD` | `ara2_29660d32` pH bulb damaged during cleaning on 2025-12-29 |
| Uninstall / reinstall | `CONFIRMED_EXPLICIT_RECORD` | 4 Key Events row summaries（含 harvest/device movement）；不能据此重建完整 physical-device mapping |
| Handheld comparison | `CONFIRMED_EXPLICIT_RECORD` | 49 main-campaign paired rows；3 notable + 1 large DO-difference flags；另有 29-row validation study |
| Flyover flags | `CONFIRMED_EXPLICIT_RECORD` | 769 continuous flag cells；validation study 3 `satellite_flyover_date` tokens |

Key Events 有 17 个 continuous pond summaries：16 个明确 calibration entries、8 个非 `No Major Activity` summaries、9 个 `No Major Activity`。validation comparison 的 9 个 event-flag rows 含 7 cleaning 与 3 flyover tokens（一行可同时命中）。这些是 source-record counts，存在重叠；数据包没有 canonical `event_group_id`，故不伪造正式 event-group 数。

QC rule 或波形只能支持“官方 flag/规则触发”或 operational label；不得自动升级为真实设备故障、真实环境异常或 biological truth。

## 9. Ground-Truth Source Inventory for T1–T5

### 9.1 Hard / Operational / Weak / Unknown inventory

```text
HARD_GROUND_TRUTH_SOURCES =
  timestamp/value/file facts;
  publisher-recorded QC flag presence;
  Key Events installation/calibration/uninstall/reinstall/outage/damage records;
  explicit cleaning/flyover event rows;
  paired ProDSS/monitor measurements and their recorded comparison flags;
  publisher-recorded zero-artifact fact.

OPERATIONAL_GROUND_TRUTH_SOURCES =
  future pre-frozen trend definition;
  future pre-frozen change-point reference;
  programmatic anomaly/window-sufficiency definitions;
  any future controlled injection manifest.

WEAK_LABEL_SOURCES =
  natural jumps, extreme values, flat/zero-like waveforms or cross-method differences
  interpreted as sensor fault without an independently time-bound event;
  likely algae/biofouling effects without per-window confirmation.

UNKNOWN_TARGETS =
  fish stress/disease, biological causality, management-effect causality,
  true fault state for unlabeled windows, species-specific applicability,
  detailed culture-system applicability.
```

“QC flag exists”可以是 hard recorded fact；“flag 证明真实异常/故障”不可以。数学 trend/change point 即使可复算，仍只能是 operational truth。

### 9.2 Task Feasibility Matrix

| Task | Supported? | Truth Source | Highest Truth Level | Primary-Eval Eligible? | Notes |
|---|---|---|---|---|---|
| TREND | YES | 17 个真实连续 series + future frozen definition | `OPERATIONAL_GROUND_TRUTH` | YES | 72,750 rows、全 pond 15-min mode；不证明生态长期趋势 |
| CHANGE_POINT | YES | future frozen reference；maintenance/outage/calibration 作为独立 anchor | `OPERATIONAL_GROUND_TRUTH`; event fact 可 hard | YES, stratified | 算法定位不得称 hard real-world unique change point |
| OBSERVATION_ANOMALY | YES | explicit QC/event records、zero artifacts、future frozen programmatic definition | `HARD_GROUND_TRUTH` for recorded event/flag; otherwise operational | YES, stratified | fault/biological interpretation仍 weak/unknown |
| SENSOR_SUSPECT | PARTIAL | calibration/cleaning/outage/damage、zero note、paired handheld comparison | `HARD_GROUND_TRUTH` for event/measurement fact; suspicion often operational/weak | CONDITIONAL, limited anchor subset | 不能将所有 jump/zero 自动标成真实 fault |
| KNOWLEDGE_APPLICABILITY | PARTIAL | pond/time/location/method context + future Knowledge Evidence scope metadata | `UNKNOWN` from FWI alone; future adjudication operational | NO as FWI-only primary task; component diagnostic later | species absent、system subtype absent；不因此否决 T1–T4 dataset |

## 10. Split / Leakage Feasibility

### 10.1 Available grouping

```text
N_INDEPENDENT_POND_IDS = 17 continuous (21 dataset-wide)
N_REPORTED_CONTINUOUS_DEVICES = 16
N_STABLE_DEVICE_GROUPS = UNKNOWN
N_CANONICAL_EVENT_GROUPS = UNKNOWN
```

`CONTINUOUS_SESSIONS` 只作审计敏感性。按每 pond 的 sorted unique timestamps，在 gap 后开新 session：

| Provisional threshold | Total sessions |
|---|---:|
| gap >30 min | 404 |
| gap >60 min | 161 |
| gap >180 min | 55 |

以上全部为 `PROVISIONAL_AUDIT_ONLY`；`>60 min → 161` 可作为审计参考，不是 Stage 3 formal rule。`FINAL_GAP_THRESHOLD = DEFERRED_TO_STAGE3_PREIMPLEMENTATION_FREEZE`。

### 10.2 Feasibility judgment

- Random row/window split 明确不可行。
- Pond-level holdout 在数量上可行：17 个 continuous pond IDs 足以形成 held-out ponds 或 leave-one-pond-out 评估。
- 但 16 devices 对 17 pond files、明确 device movement、以及 stable hardware ID 缺失，意味着 pond 与 device 可能形成 connected groups；当前不能证明 naive pond holdout 已阻断 device identity。
- 两个 pond 文件的冲突 duplicate timestamps 必须在 split/window 之前处理；同一 duplicate/event 的所有派生 cases 必须同组。
- 同 pond/device/session/event 的重叠或相邻 windows、所有问题改写和同一 raw event 派生必须同 split；正式 embargo 未冻结。
- 若无法获得 physical-device deployment mapping，最低可行方案是对已知/可能 connected ponds 做保守合并，再做 pond-group holdout；如仍不能形成足够独立 groups，则降级为 leave-one-group/leave-one-pond-out 或 temporal holdout，并收窄跨 pond claim。

```text
SPLIT_FEASIBILITY = CONDITIONAL_YES
FINAL_SPLIT_CREATED = NO
DEV_TEST_RATIO = NOT_YET_FROZEN
BENCHMARK_SIZE = NOT_YET_FROZEN
```

## 11. Dataset Admission Gate

| Gate | Result | Basis |
|---|---|---|
| G1 Rights | `FAIL_UNRESOLVED` | 无标准 license；derivative/publication/redistribution 权利不明确 |
| G2 Identity | `PASS_WITH_GIT_SNAPSHOT` | commit、25 files、bytes、SHA-256 可冻结；无 publisher release/tag/DOI |
| G3 Temporal Structure | `PASS` | 17 pond series、72,750 rows、全 pond 15-min mode；gaps/duplicates已量化 |
| G4 Benchmark Support | `PASS` | T1–T3 明确可用；T4 有有限 hard/operational anchors；不要求 T5 由 FWI 单独完成 |
| G5 Hard / Operational Anchors | `PASS_WITH_LIMITS` | 直接 QC/maintenance/comparison assets 存在；与 operational/weak truth 已分层 |
| G6 Split Feasibility | `CONDITIONAL_PASS` | pond holdout 数量可行；physical-device connected groups 与 duplicates 必须关闭 |
| G7 Context | `CONDITIONAL_PASS` | pond/time/location/method 存在；species 与 system subtype 缺失 |

```text
DATASET_ADMISSION = CONDITIONAL_ADMIT
```

数据确实足以支撑最小 T1–T4 时序/证据研究，但不能无条件成为可公开再发布、可直接构造 final benchmark 的 primary dataset。

### Mandatory conditions

1. **Rights**：取得 FWI 明确标准许可证或书面授权，至少覆盖研究分析、程序化变换、derived benchmark/labels 与论文统计/示例发表；若 raw redistribution 不允许，冻结为 `builder + official commit URL + manifest + hashes` 发布模式，绝不打包原始数据。
2. **Identity / leakage**：取得或权威确认 16 physical devices → 17 continuous ponds 的 deployment/transfer mapping；若无法取得，建立保守 connected groups，并在 development groups 内冻结冲突 duplicate timestamp 的 provenance/消歧规则。未完成前不得声称 leakage-safe cross-pond evaluation。
3. **Context / claims**：取得权威 pond→species 和更具体 culture-system mapping；若无法取得，T5 species/system-dependent items 必须为 `UNKNOWN` 或被排除，RQ2/RQ3 知识主张必须收窄到数据实际支持的 measurement/location context。

缺少 ammonia unit、无 canonical event-group ID、少数 support-table sentinel/拼写问题属于需记录但不单独阻止 admission 的限制，不扩大为额外 mandatory conditions。

## 12. Frozen Facts, Limitations and Deferred Items

```text
DATASET_CANONICAL_NAME = Continuous Water Quality Monitoring Data — Fish Welfare Initiative
DATASET_OFFICIAL_SOURCE = https://github.com/fish-welfare-initiative/Data-Campaign-Data
DATASET_LANDING_PAGE = https://www.fishwelfareinitiative.org/post/cm-data
DATASET_VERSION = GIT_SNAPSHOT_4cfa138e725db541e7ae14b89170909bef7dafb1
LICENSE = CUSTOM README NOTICE ONLY; NO STANDARD LICENSE
RIGHTS_STATUS = UNRESOLVED

LOCAL_DATASET_PATH = /Users/cuihuafang/projects/LightRAG/inputs/aquareason_stage2_fwi/Data-Campaign-Data
FILES = 25 formal data files (3 XLSX + 22 CSV)
TOTAL_BYTES = 4,902,194

PONDS = 21 total; 17 continuous; 4 handheld-only
DEVICES = 16 continuous monitors reported; stable hardware IDs/mapping absent
SPECIES = UNKNOWN
CULTURE_SYSTEMS = UNKNOWN count; broad fish-farm/pond context only

VARIABLES = DO, pH, temperature, ammonia (TAN NH3-N), chlorophyll-a

TIME_START = 2025-11-20 handheld; 2025-11-28 21:30:00 IST continuous
TIME_END = 2026-01-30 23:45:39 IST continuous; official campaign/handheld through 2026-01-29
NOMINAL_CADENCE = 15 min for all 17 continuous ponds
CADENCE_VARIATION = 96.8886% exact 15 min; 97.7261% within 14–16 min; 1,645 gaps >20 min

QC_RECORDS = CONFIRMED_EXPLICIT_RECORD
MAINTENANCE_EVENTS = CONFIRMED_EXPLICIT_RECORD, but incomplete stable device binding
HANDHELD_COMPARISON = CONFIRMED_EXPLICIT_RECORD; 49 main-campaign paired rows across 17 ponds

BENCHMARK_SIZE = NOT_YET_FROZEN
DEV_TEST_RATIO = NOT_YET_FROZEN
FINAL_TEMPORAL_TOOL_PARAMETERS = DEFERRED
FINAL_SESSION_RULE = DEFERRED
FINAL_EVENT_GROUP_RULE = DEFERRED
FINAL_SPLIT = NOT_CREATED
```

主要限制：rights 未解决；设备身份缺失；species/system subtype 缺失；ammonia unit 缺失；2 个 pond 有冲突 duplicate timestamps；QC flags 多为规则型记录而非真实故障/生物真值；continuous window 仅约两个月且 pond 起止不齐；handheld 对照稀疏；event assets 没有统一 canonical group ID。

本报告在 admission decision 后停止，不授权 Stage 3。

```text
TEMPORAL_TOOLS_IMPLEMENTED = NO
BENCHMARK_BUILT = NO
FORMAL_SPLIT_CREATED = NO
LLM_API_CALLS = 0
EXPERIMENT_RUN = NO
EXTERNAL_DATASET_DOWNLOADED = NO
OLD_FORMAL_ASSETS_MODIFIED = NO
STAGE3_STARTED = NO
STAGE2_CLOSED = NO
STAGE3_AUTHORIZED = NO
STAGE2_STATUS = READY_FOR_GPT_STAGE2_REVIEW
```
