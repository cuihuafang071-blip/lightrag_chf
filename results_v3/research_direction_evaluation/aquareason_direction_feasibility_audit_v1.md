# AquaReason 方向可行性审计 v1

- 审计阶段：`AQUAREASON_DIRECTION_FEASIBILITY_AUDIT_ONLY`
- 审计日期：2026-08-24
- 拟议方向：面向水产养殖水质异常诊断的工具增强大语言模型时序推理与证据验证方法（AquaReason-Agent）
- 审计边界：仅核验公开元数据、论文/仓库说明与当前 LightRAG 资产；未下载数据、未运行实验、未调用项目模型/API、未读取环境变量或秘密。

## 1. Executive Decision

**结论：`B. CONDITIONAL_GO_AQUAREASON`。**

这个方向具备形成独立研究问题和自动化基准的基础，但当前还不能无条件进入方法实现。理由如下：

1. **数据不是空白。** Fish Welfare Initiative（FWI）的连续监测数据公开了 15 分钟级 DO、pH、温度以及时间缺口、跳变、异常范围、清洗、跨设备异常和手持仪器对照等 QC 标记，能直接支持趋势、缺测、突变、部分传感器故障代理标签和工具调用评测。Nigeria 多池塘 aquaponics 数据可提供按池塘分组的外部验证候选。
2. **真值仍不完整。** 公开数据中的 QC flag 主要是规则或运维标记，不等于“真实生物/水质异常诊断”金标准。传感器故障、环境变化和养殖风险之间的区分只能在部分有手持对照或运维事件的窗口中自动评测，其余窗口必须标为弱标签或不可判定。
3. **创新空间存在但已被夹击。** 2024–2026 已有 TimeART、TS-Agent 等工具增强时序推理工作，SURE-RAG 等证据充分性/冲突/选择性回答工作，以及水产 IoT + RAG 控制系统。未发现一项工作同时覆盖“水产水质时序 + 自动工具选择 + Observation Evidence + Knowledge Evidence + 证据冲突/充分性 + answer/recheck/retrieve/abstain 自动评测”，因此不是 `HIGH` 碰撞；但单个方法组件均已有直接近邻，综合风险为 `MEDIUM`。
4. **LightRAG 可复用的是基础设施和治理，不是 AquaReason 核心方法。** 日志、provider 抽象、manifest/hash、实验协议序列化、证据注册表思想可复用；当前文本 QA evaluator、投喂/换水语义规则、固定 NR/SP/EC runner 和现有虾类证据内容不能直接充当水质时序推理基准。
5. **进入下一阶段的前置条件明确。** 下一阶段只能做研究问题和 benchmark design，并必须先关闭三项 blocker：主数据许可、文件级 schema/时间覆盖审计、异常/QC/故障标签分层协议。

## 2. Proposed Research Problem

### 2.1 建议的问题定义

给定一个带有池塘/设备身份、时间戳、传感器变量和 QC 元数据的水产养殖观测窗口，以及一个带来源、适用物种/养殖系统/时间语境的知识证据库，AquaReason-Agent 应：

1. 根据问题选择并执行确定性的时序工具；
2. 把工具输入、参数、窗口、输出和数据质量状态固化为 **Observation Evidence**；
3. 检索并绑定适用的 **Knowledge Evidence**；
4. 判断两层证据的充分性、一致性、冲突和适用边界；
5. 输出 `answer`、`recheck`、`retrieve` 或 `abstain`，并使工具选择、证据引用、状态转换和最终决策可自动验证。

### 2.2 必须收窄的科学主张

本方向不应主张“通用水产养殖自动诊断”或“首次将 LLM 用于水质”。可检验的核心主张应收窄为：

> 在公开、多池塘水质时序任务上，显式的双层证据状态与可验证工具轨迹，能否相较无工具、仅工具或仅 RAG 基线，提高异常/QC 问题的工具选择正确率、证据可验证率和选择性回答风险—覆盖表现？

这里的“诊断”必须分成三类，不得混写：

- **观测层异常：** 缺测、突跳、平线、零值、越界、跨传感器不一致；
- **过程层变化：** 趋势、变点、昼夜模式偏离、变量联动；
- **养殖意义解释：** 只有当知识证据适用且观测证据充分时才允许输出，否则应 `retrieve`、`recheck` 或 `abstain`。

## 3. Public Dataset Audit

### D1. FWI Continuous Water Quality Monitoring Data Campaign

| 审计字段 | 记录 |
|---|---|
| `name` | Fish Welfare Initiative Data Campaign—Continuous Water Quality Monitoring Data |
| `url` | [官方说明](https://www.fishwelfareinitiative.org/post/cm-data)；[公开 GitHub 仓库](https://github.com/fish-welfare-initiative/Data-Campaign-Data) |
| `license` | **未在仓库根目录发现明确 LICENSE 或标准许可证声明；需书面澄清。** 公开可访问不等于可无条件再发布或构建派生 benchmark。 |
| `species` | 仓库 README 未逐文件给出；pond ID 可与 FWI ARA 当前发布连接后读取 `Species`。精确物种分布需后续文件级检查。 |
| `culture system` | 印度 Andhra Pradesh、Eluru 周边商业养殖池塘；池塘级连续设备。 |
| `time span` | 整体活动约 2025-11-20 至 2026-01-29；连续设备分批部署至 12 月中旬，故各池塘实际起止不一致。 |
| `sampling interval` | 连续传感器约 15 分钟；ProDSS/氨约每 3–5 天一次。 |
| `variables` | 连续 DO、pH、temperature；手持 ProDSS 对照；人工 ammonia、chlorophyll；QC 与关键事件。 |
| `pond / group identifiers` | 公开 pond 文件/pond ID；官方说明称 16 台连续设备，仓库列出 17 个时序 CSV，设备—文件映射需文件级核对。 |
| `anomaly / event labels` | `time_gap_>20min`、`DO_<0.1`、`DO_jump_>2`、`DO_>10_before_noon`、`pH_out_of_range`、`pH_jump_>1`、flyover、probe cleaned、跨设备 notable/large difference 等；另有设备重装、固件/校准事件说明。 |
| `QC flags` | 有，且是当前候选中最丰富的公开 QC 体系；但大部分是规则型/运维型标签。 |
| `sensor-fault hints` | 精确零值被说明为设备伪影；多日掉线、重装后 pH=0、同步校准/固件更新、探头清洗和手持仪器差异均可构造高置信故障/复核子集。 |
| `missingness / gaps` | 明确的 >20 分钟缺口 flag；实际缺失段长度、每池塘覆盖率需后续读文件统计。 |
| `file format` | 多个 CSV，加 README/QC legend/事件说明。 |
| `access method` | 无登录 GitHub 公开访问；本审计未 clone 或下载。 |
| `split risk` | 同池塘相邻滑窗高度相关；随机行/窗口切分会产生严重泄漏。应按 pond/device 分组，且窗口不得跨 split；ARA 的后续纠正结果也不得泄漏到输入窗口。 |
| `role` | **主数据首选，但有条件。** 最适合趋势、变点、QC、故障代理、Observation Evidence 和工具路由；许可证、物种映射和文件级覆盖须先关闭。 |

### D2. FWI ARA India Farm Data

| 审计字段 | 记录 |
|---|---|
| `name` | FWI Aquaculture Research in Andhra Pradesh (ARA) public data |
| `url` | [2026 数据发布说明](https://www.fishwelfareinitiative.org/post/data-release-2026)；[GitHub](https://github.com/fish-welfare-initiative/fwi-farm-data-india)；[data dictionary](https://github.com/fish-welfare-initiative/fwi-farm-data-india/blob/main/docs/data_dictionary.md) |
| `license` | CC BY 4.0。 |
| `species` | 表中包含 `Species`；具体分布需读取当前发布文件。 |
| `culture system` | Andhra Pradesh 商业养殖池塘、农场访问与管理记录。 |
| `time span` | 2021-06 至 2026-08 的持续项目发布。 |
| `sampling interval` | 多为早/晚现场观测，常规访问可为月度，纠正后约 1–3 天跟踪；不是规则连续时序。 |
| `variables` | DO、pH、turbidity、ammonia、temperature、TDS、alkalinity、hardness、species、feed、纠正措施、随访与改善状态等。 |
| `pond / group identifiers` | pond ID 和 farm context；当前发布 ID 带 `ara2_`，跨版本 ID 曾变化。 |
| `anomaly / event labels` | 纠正措施、随访和是否改善可作为管理事件/结果代理，但不是密集变点标签。 |
| `QC flags` | 有方法和历史数据质量说明，但不具备 D1 那样的逐时点 QC flag。 |
| `sensor-fault hints` | 仪器/方法变更与异常值可提供背景；不足以单独形成传感器故障 benchmark。 |
| `missingness / gaps` | 不规则访问是设计特征，不应当作连续设备缺测；字段缺失需文件级统计。 |
| `file format` | CSV/文档。 |
| `access method` | 无登录 GitHub 公开访问。 |
| `split risk` | 同 pond 多次访问、随访结果和跨版本 ID 可造成实体/未来信息泄漏；需先做 ID 规范化和按 pond 分组。 |
| `role` | **辅助上下文/管理事件和物种映射。** 不推荐作为主时序 benchmark。 |

### D3. Sensor-Based Aquaponics Fish Pond Dataset（Nigeria）

| 审计字段 | 记录 |
|---|---|
| `name` | An Internet of Things Labelled Dataset for Aquaponics Fish Pond Water Quality Monitoring System |
| `url` | [Data in Brief 论文](https://www.sciencedirect.com/science/article/pii/S2352340922005972)；[PubMed](https://pubmed.ncbi.nlm.nih.gov/35799855/)；[Kaggle 数据页](https://www.kaggle.com/datasets/ogbuokiriblessing/sensor-based-aquaponics-fish-pond-datasets/versions/1) |
| `license` | 论文为 CC BY 开放获取；Kaggle 元数据标为 CC BY-SA 4.0。派生发布时应采用更保守的 BY-SA 约束并核验数据文件内声明。 |
| `species` | African catfish（论文场景）。 |
| `culture system` | University of Nigeria, Nsukka 的 aquaponics fish ponds。 |
| `time span` | 论文元数据未为每个 pond 给出统一精确起止；需后续文件级检查。 |
| `sampling interval` | 原始系统说明为高频采集；公开二次使用中出现 5 秒与 5 分钟表述差异，必须以实际文件时间戳复核，不能在本阶段锁定。 |
| `variables` | timestamp/entry、temperature、turbidity、DO、pH、ammonia、nitrate，以及 fish length/weight 等。 |
| `pond / group identifiers` | 论文描述 12 个 pond CSV；当前 Kaggle 列表出现 Pond1–Pond13。版本/文件数差异需固定到可引用版本。 |
| `anomaly / event labels` | 无明确的故障/变点金标准标签；可按协议从数据构造无监督/弱监督窗口。 |
| `QC flags` | 未见逐时点 QC flag。 |
| `sensor-fault hints` | 可由物理越界、平线、跳变、跨变量不一致构造代理；不得声称为真实故障。 |
| `missingness / gaps` | 可由时间戳自动计算；当前元数据不足以报告比例。 |
| `file format` | 多 pond CSV。 |
| `access method` | Kaggle 网页公开，下载通常受 Kaggle 访问流程约束；本审计未下载。 |
| `split risk` | 可按 pond 分组，是其主要优势；不得随机行切分，同一 pond 的相邻窗口必须同组。 |
| `role` | **外部验证首选。** 多池塘、不同国家/物种/系统提供域外检查；标签弱、版本和采样间隔须先审计。 |

### D4. DO Forecasting Tilapia Dataset（Oman）

| 审计字段 | 记录 |
|---|---|
| `name` | DO Forecasting Tilapia Dataset |
| `url` | [公开仓库](https://github.com/AhmedTheNetCoder/DO-Forecasting-Tilapia-Dataset)；[Sensors 论文](https://www.mdpi.com/1424-8220/26/13/4242) |
| `license` | CC BY 4.0。 |
| `species` | Nile tilapia。 |
| `culture system` | Oman 的单一户外混凝土 pond/受控初始试验。 |
| `time span` | 公开初始数据约 2025-03-26 至 2025-04-10；论文另述 47 天扩展集，但公开状态为按请求提供，不计入本次公开可用性结论。 |
| `sampling interval` | 原始约 5–7 秒；提供 5 分钟处理版。 |
| `variables` | timestamp、node_id、temperature、pH、DO、event/validation log。 |
| `pond / group identifiers` | 单 pond/单主要 node，独立 group 很有限。 |
| `anomaly / event labels` | 低 DO 事件、设备掉线和验证/运维日志；公开初始段事件数有限。 |
| `QC flags` | 有事件/验证日志，但不是完整通用 QC taxonomy。 |
| `sensor-fault hints` | 掉线和日志可用于故障/复核测试。 |
| `missingness / gaps` | 可由高频时间戳及 outage 事件计算。 |
| `file format` | CSV/仓库文档。 |
| `access method` | 无登录 GitHub 公开访问。 |
| `split risk` | 单 pond 按时间切分仍会泄漏设备与昼夜模式；不能证明跨 pond 泛化。扩展集按请求提供，不可作为公开 benchmark 的必要组成。 |
| `role` | **次级事件验证。** 适合 DO 工具和 outage case study，不适合作为主数据或唯一外部验证。 |

### D5. RAS Carassius auratus High-Frequency Dataset（Mexico）

| 审计字段 | 记录 |
|---|---|
| `name` | High-frequency water-quality and operational-event dataset for a recirculating aquaculture system with adult *Carassius auratus* |
| `url` | [Zenodo record](https://zenodo.org/records/20277084)；[许可证文件](https://zenodo.org/records/20277084/preview/LICENSE.txt?include_deleted=0) |
| `license` | CC BY 4.0。 |
| `species` | Adult *Carassius auratus*。 |
| `culture system` | Mexico Colima 的单一 RAS。 |
| `time span` | 2025-09-10 至 2025-09-12。 |
| `sampling interval` | 30 秒；7,399 条自动记录，元数据报告 95.7% nominal coverage。 |
| `variables` | temperature、pH、electrical conductivity、ambient humidity；手工 DO 共 17 次。 |
| `pond / group identifiers` | 单系统；无足够独立 pond group。 |
| `anomaly / event labels` | 11 个同步操作事件，包括 calibration、maintenance、firmware reset、dispenser 等。 |
| `QC flags` | 有操作/校准事件，不是逐点综合 QC flag。 |
| `sensor-fault hints` | firmware reset、calibration、maintenance 是明确运维提示。 |
| `missingness / gaps` | 可由 30 秒名义网格和 95.7% 覆盖率计算。 |
| `file format` | CSV/事件日志/说明文件。 |
| `access method` | Zenodo 无登录公开下载。 |
| `split risk` | 三天单系统只允许时间外推测试；随机窗口切分会极度泄漏。 |
| `role` | **高频 QC/操作事件小型验证集。** 不支持跨 pond 或长期生物异常结论。 |

### D6. Water Quality Data from Aquaculture Ponds（Colombia）

| 审计字段 | 记录 |
|---|---|
| `name` | Water Quality Data from Aquaculture Ponds in Montería, Colombia |
| `url` | [Mendeley Data](https://data.mendeley.com/datasets/8s73jfvgr5/1) |
| `license` | CC BY 4.0。 |
| `species` | 元数据未明确。 |
| `culture system` | Colombia Montería aquaculture ponds。 |
| `time span` | 2024；精确起止未知。 |
| `sampling interval` | 元数据未明确。 |
| `variables` | temperature、DO、pH、turbidity、date/time。 |
| `pond / group identifiers` | 元数据未确认文件内是否有稳定 pond/device ID。 |
| `anomaly / event labels` | 未说明。 |
| `QC flags` | 未说明。 |
| `sensor-fault hints` | 未说明。 |
| `missingness / gaps` | 需文件级计算。 |
| `file format` | 数据文件由 Mendeley 托管；具体 schema 需下载后核验。 |
| `access method` | Mendeley 公开页面/下载；本审计未下载。 |
| `split risk` | 如果无 pond/device ID，只能做时间切分且域泄漏风险高。 |
| `role` | **候补外部集。** 只有在后续确认时间密度和 group ID 后才可纳入。 |

### D7. Real-Time Pond Water Dataset（无可验证时间轴）

| 审计字段 | 记录 |
|---|---|
| `name` | Real-Time Dataset of Pond Water for Fish Farming |
| `url` | [Mendeley Data v2](https://data.mendeley.com/datasets/hxd382z2fg/2) |
| `license` | CC BY 4.0。 |
| `species` | 数据说明含 `Fish` 类别。 |
| `culture system` | 5 个 fish ponds。 |
| `time span` | 未给出。 |
| `sampling interval` | 未给出。 |
| `variables` | 页面列出 pH、temperature、turbidity、Fish；40,280 rows。 |
| `pond / group identifiers` | 页面称 5 ponds，但列出的四列未显示 pond ID。 |
| `anomaly / event labels` | 无。 |
| `QC flags` | 无。 |
| `sensor-fault hints` | 无。 |
| `missingness / gaps` | 因未见时间戳，无法定义时序 gap。 |
| `file format` | 托管数据文件；页面只显示四列结构。 |
| `access method` | Mendeley 公开。 |
| `split risk` | 没有可验证的 timestamp/group identity 时，无法设计无泄漏时序 split。 |
| `role` | **拒绝作为 AquaReason 时序 benchmark。** “real-time”标题不能替代可验证时间轴。 |

### 必填字段完整性汇总

下表把上面的逐项证据规范化到本审计要求的固定字段；`未知`不以猜测补齐。

| Dataset | Public URL / DOI | Species | Culture system | Time span | Sampling interval | Number of ponds/sessions/devices | Variables |
|---|---|---|---|---|---|---|---|
| D1 FWI Continuous Campaign | [GitHub](https://github.com/fish-welfare-initiative/Data-Campaign-Data) | README 未逐文件列明；待 ARA 映射 | 印度商业池塘 | 活动约 2025-11-20–2026-01-29；逐池不同 | 约 15 min；手持/氨 3–5 d | 官方 16 devices；仓库 17 pond CSV，待映射 | DO, pH, temperature, ProDSS, ammonia, chlorophyll, QC/events |
| D2 FWI ARA | [GitHub](https://github.com/fish-welfare-initiative/fwi-farm-data-india) | `Species` 字段，分布待检查 | 印度商业池塘/农场访问 | 2021-06–2026-08 | 不规则访问；常规可月度，随访 1–3 d | 323 ponds；13,567 water-quality records（发布说明） | DO, pH, turbidity, ammonia, temperature, TDS, alkalinity, hardness, feed/actions |
| D3 Nigeria Aquaponics | [DOI: 10.1016/j.dib.2022.108400](https://www.sciencedirect.com/science/article/pii/S2352340922005972) | African catfish | aquaponics ponds | 逐 pond 起止未知 | 5 s/5 min 表述冲突，待按时间戳核验 | 论文 12 pond files；页面出现 13 files | timestamp, temperature, turbidity, DO, pH, ammonia, nitrate, fish size |
| D4 Oman Tilapia | [Sensors 26, 4242](https://www.mdpi.com/1424-8220/26/13/4242) | Nile tilapia | 单户外混凝土 pond/受控试验 | 公开初始段约 2025-03-26–2025-04-10 | raw 5–7 s；processed 5 min | 1 main pond/node；扩展集非直接公开 | timestamp, node_id, temperature, pH, DO, events |
| D5 Mexico RAS | [DOI: 10.5281/zenodo.20277084](https://zenodo.org/records/20277084) | *Carassius auratus* | 单 RAS | 2025-09-10–2025-09-12 | 30 s | 1 system；7,399 auto records；17 manual DO | temperature, pH, EC, humidity, manual DO, events |
| D6 Colombia Ponds | [DOI: 10.17632/8s73jfvgr5.1](https://data.mendeley.com/datasets/8s73jfvgr5/1) | 未知 | aquaculture ponds | 2024；精确起止未知 | 未知 | 未知 | temperature, DO, pH, turbidity, date/time |
| D7 Real-Time Pond Water | [DOI: 10.17632/hxd382z2fg.2](https://data.mendeley.com/datasets/hxd382z2fg/2) | `Fish` 类别 | 5 fish ponds | 未给出 | 未给出 | 页面称 5 ponds；40,280 rows | pH, temperature, turbidity, Fish；页面列结构无 timestamp |

| Dataset | QC / fault / event labels | Management records | Temporal continuity | Group IDs available | Leakage-safe split possible | License | Data accessibility | Suitable tasks | Critical limitations |
|---|---|---|---|---|---|---|---|---|---|
| D1 | 丰富 QC、清洗/校准、零值/掉线/跨设备差异 | 有关键事件；连续文件内管理记录有限，可与 D2 连接 | 两个月内连续、分批部署，含明确 gaps | pond ID；device mapping 待核验 | **是，按 pond/device；** 不可随机窗口 | 未明确，须澄清 | GitHub 公开；本审计未下载 | 主数据：trend/change point/QC/fault proxy/tool/evidence | 许可不明；物种未映射；生物异常真值不全 |
| D2 | 非逐时点综合 QC；有纠正/随访结果 | feed、纠正措施、随访、改善状态 | 不规则访问，不是连续传感器序列 | pond/farm context；跨版本 ID 变化 | **是，按 pond；** 需阻断未来随访泄漏 | CC BY 4.0 | GitHub 公开 | 物种/管理上下文、知识适用性 | 不能作为连续时序主集 |
| D3 | 无明确故障/变点金标签 | 有限，元数据未显示同步运维日志 | 需按文件时间戳核验 | pond file IDs | **是，按 pond，条件式** | 论文 CC BY；Kaggle CC BY-SA 4.0，待统一 | Kaggle 访问流程；本审计未下载 | 外部多池塘 trend/anomaly/robustness | `REQUIRES_FUTURE_DATA_INSPECTION`：版本、cadence、license、标签弱 |
| D4 | 低 DO/outage/validation event log | 有事件/验证日志 | 高频连续但公开时间短 | node_id；独立 pond 不足 | **仅时间切分；不支持跨 pond** | CC BY 4.0 | GitHub 公开 | DO/event/outage 补充验证 | 单 pond；公开事件少；扩展集按请求提供 |
| D5 | 11 个校准/维护/固件等事件 | 同步 operational-event log | 30 s、三天、95.7% nominal coverage | 单 system | **仅时间切分；不支持跨 system** | CC BY 4.0 | Zenodo 公开 | 高频 QC/操作事件小型验证 | 单系统三天；DO 仅 17 次手工测量 |
| D6 | 未说明 | 未说明 | 未知 | 未确认 | **未知，取决于 pond/device ID** | CC BY 4.0 | Mendeley 公开；本审计未下载 | 候补外部集 | `REQUIRES_FUTURE_DATA_INSPECTION`：关键 schema/规模/cadence 不明 |
| D7 | 无 | 无 | 无可验证时间轴 | 页面未显示稳定 pond ID | **否，当前元数据下不可设计** | CC BY 4.0 | Mendeley 公开 | 不适合作为时序 benchmark | 标题称 real-time，但列结构无 timestamp/group identity |

### 审计归纳

- **可直接支撑自动任务：** D1 的趋势、缺口、跳变、越界、零值、清洗/校准窗口；D4/D5 的部分设备或运维事件。
- **只能弱监督：** 无专家确认的异常、物理规则构造的 sensor fault、跨变量相关异常。
- **当前不能自动判真：** 鱼类应激原因、疾病、水质异常的生物学因果归因、某一管理动作必然有效。
- **缺失不是不可弥补，但必须诚实标注：** 没有单一公开数据集同时提供长期多池塘、高频多变量、故障真值、养殖结果和完整许可证。可行方案是以 D1 为主、D3 为域外验证，D2/D4/D5 只提供上下文或事件子集。

## 4. Primary Dataset Recommendation

**主数据推荐：D1 FWI Continuous Water Quality Monitoring Data Campaign，条件式采用。**

选择理由：

- 它是候选中唯一同时具备多池塘、高频 DO/pH/temperature、公开 QC flag、探头清洗、手持仪器对照和已说明设备异常的集合；
- pond ID 可与 D2 ARA 数据连接，使物种、管理背景和后续动作有机会进入 Knowledge Evidence 的适用性判断；
- 17 个公开时序文件/16 台设备的规模虽然有限，但足以先设计按 pond 分组的工具调用 benchmark，而不是在单设备上做随机窗口切分。

进入下一阶段前必须完成四项只读/元数据确认：

1. 获得明确的数据再利用与派生 benchmark 许可证或权利人书面许可；
2. 固定不可变数据版本、文件清单、hash、pond—device—species 映射；
3. 统计每个 pond 的实际时间跨度、采样间隔、缺测、QC flag 数量和手持对照覆盖；
4. 把标签分为 `observed_event`、`operator_event`、`rule_qc`、`cross_sensor_disagreement`、`biological_interpretation_unverified`，禁止把弱标签升级为诊断真值。

**外部验证推荐：D3 Nigeria Sensor-Based Aquaponics Fish Pond Dataset，条件式采用。** 它提供不同国家、物种、养殖系统和多个 pond group；但必须先固定 12-pond 论文版本与当前 13-file 页面差异，并从真实时间戳确认采样间隔。D4 和 D5 只作为事件/QC robustness 补充，不作为主要域外泛化证据。

建议的无泄漏设计原则：

- 主 benchmark 以 pond/device 为最小分组单位，滚动窗口及其重叠区只能属于同一 split；
- 时间阈值、标准化参数、异常阈值和工具模板只能在 train/dev 确定；
- test pond 的未来手持观测、纠正措施、随访结果不得进入输入或知识库；
- 外部数据集只做最终锁定评测，不参与 prompt、规则或阈值调整；
- 如果 D1 文件级审计后可用独立 pond 数不足以维持稳定 group holdout，应降级为 leave-one-pond-out 探索性研究，不能宣称强泛化。

## 5. Automatic Evaluation Feasibility

| 评测对象 | 自动化可行性 | 可自动判定的金标准/代理 | 主要限制 |
|---|---|---|---|
| 趋势方向与幅度 | 高 | 固定窗口、确定性 slope/robust slope、起止差、置信阈值 | 趋势定义须在 benchmark 前冻结；昼夜周期可能伪装成趋势。 |
| 缺测与 gap | 高 | 时间戳网格、FWI `time_gap_>20min` | 设备停机与文件边界需区分。 |
| 跳变、越界、零值 | 高 | FWI QC flag + 确定性复算 | 是观测 QC，不等同生物异常。 |
| 变点 | 中—高 | 冻结算法/参数生成可复算 reference；运维事件提供部分锚点 | 算法输出是操作性标签，不是真实世界唯一变点。 |
| 传感器故障 | 中 | 精确零值、outage、firmware reset、清洗/校准、手持对照差异的高置信子集 | 未标窗口只能 weak/unknown；不能用物理规则自证同一规则。 |
| 跨变量相关/一致性 | 中—高 | 确定性 correlation/lag/cross-sensor comparison 工具 | 相关不代表机制或因果。 |
| 工具选择 | 高 | 每道题预注册 required tool set、允许等价工具、参数约束和 distractor；比较 tool name/arguments/order | 人工模板设计可能使路由任务过于容易，需自然问题改写和组合任务。 |
| Observation Evidence | 高 | 校验 `dataset_version + pond_id + window_id + timestamps + tool + args + output + qc_state + hash` | 只能验证是否忠实于数据/工具，不能自动验证生物解释。 |
| Knowledge Evidence | 中—高 | claim/source/locator/version/applicability 绑定；检查检索证据是否覆盖结论 | 当前知识库物种和场景不匹配，必须补 applicability。 |
| 证据充分性/冲突状态 | 中 | 合成或预注册缺证据、冲突、工具失败、知识不适用场景；状态机可确定性评分 | 真实开放式冲突仍需少量专家验证，不能完全由 LLM judge 定义。 |
| `answer/recheck/retrieve/abstain` | 高（受控任务） | 按信息可得性和故障注入生成预注册目标动作 | 必须避免根据目标动作模板泄漏答案。 |
| 最终养殖诊断正确性 | 低—中 | 仅在有手持对照、运维记录或可信结果标签的子集自动评测 | 大部分公开数据没有病理/生理金标准，不能作为主自动指标。 |

因此，**自动评测可行的是“工具—观测—证据—决策轨迹”，不是所有真实养殖诊断。** 建议把主指标设为 tool selection/argument accuracy、Observation Evidence exactness、Knowledge Evidence attribution/applicability、state-decision accuracy、selective risk/coverage；把开放式诊断文本质量降为次要、盲法人工抽查指标。任何 LLM-as-judge 只可用于语言质量，不能替代上述确定性指标。

## 6. 2024–2026 Related-Work Search Method

### 时间与范围

- 时间窗：2024-01-01 至 2026-08-24；早期基础工作仅在解释方法沿革时保留，不进入主要碰撞判定。
- 研究轴：`LLM + time series`、`tool-augmented time-series reasoning`、`agentic anomaly detection`、`aquaculture/water-quality + LLM/RAG/IoT`、`evidence verification/conflict/sufficiency`、`selective generation/abstention`。
- 目标不是证明绝对“首创”，而是寻找会削弱六段组合主张的最近邻工作。

### 查询组合

使用了下列同义词交叉组合：

- `time series reasoning LLM tool agent benchmark anomaly change point`；
- `aquaculture water quality LLM RAG sensor anomaly diagnosis`；
- `fish farming agentic RAG evidence verification`；
- `RAG evidence sufficiency conflict abstention selective answering`；
- `observation evidence tool trace time series agent`；
- 对命中论文再按题名、DOI、作者项目页和代码仓库做精确回查。

### 来源与纳入规则

- 优先级：出版社/会议正式页面、arXiv 原文页、机构项目页、作者代码仓库；搜索摘要只用于发现，不单独承载结论。
- 纳入：至少命中一个核心模块，并能从摘要/正文/项目页确认任务、工具、证据或评测设计。
- 排除：仅做传统预测、仅做普通水质监控、无 LLM 的异常检测、无时序输入的通用 RAG、只有新闻稿而无可核验技术材料。
- 对预印本、workshop、正式期刊/会议分别标明，不把预印本当成已同行评议结论。

### 局限

本审计是公开索引与原始页面的截止日快照，不是系统综述或专利检索。2026 年工作可能继续更新，未公开、未被索引或非英文工作可能遗漏；因此最终使用 `MEDIUM` 风险而非宣称“无碰撞”。

## 7. Novelty Collision Matrix

| Work | Year | Domain | LLM role | Time-series | Tool use | RAG/KG | Evidence verification | Abstention | Automatic benchmark | Collision |
|---|---:|---|---|---|---|---|---|---|---|---|
| [TimeART: Towards Agentic Time Series Reasoning via Tool-Augmentation](https://arxiv.org/abs/2601.13653) | 2026, arXiv | 通用时序 | ReAct 式规划/推理 | 是 | 21 tools | 否 | 工具轨迹/反思，非双证据 | 部分 | TimeToolBench | `MEDIUM` |
| [TS-Agent: An Agentic Framework for Reliable Time-Series Analysis](https://arxiv.org/abs/2510.07432) | 2025, preprint | 通用时序 | 工具规划、自评 | 是 | atomic tools | 否 | evidence log/self-critic | quality gate | 是 | `MEDIUM` |
| [Agentic Anomaly Detection for Shipping](https://mlanthology.org/neuripsw/2024/timms2024neuripsw-agentic/) | 2024, workshop | 航运异常 | 异常解释/严重度推理 | 是 | 外部异常工具 | KG/环境上下文 | 工具结果与上下文 | 无四态控制 | 任务评测 | `MEDIUM` |
| [Argos](https://github.com/microsoft/argos) | 2025/2026, project/preprint | 通用异常检测 | 生成可复现规则 | 是 | 规则执行工具 | 否 | 规则可复算/解释 | 非核心 | KPI/Yahoo 等 | `MEDIUM` |
| [TimeCAP](https://ojs.aaai.org/index.php/AAAI/article/view/33989) | 2025, AAAI | 通用预测 | 多 agent 上下文化/预测 | 是 | agent 协作 | 上下文增强 | 弱 | 否 | 预测任务 | `ADJACENT_ONLY` |
| [An integrating RAG-LLM and deep Q-network framework for intelligent fish control systems](https://www.nature.com/articles/s41598-025-05892-3) | 2025, Scientific Reports | 水产 IoT/控制 | 检索建议与控制解释 | 传感器流 | DQN/执行器链 | 约 900 expert QA | fail-safe/专家覆盖 | 专家/安全覆盖 | 系统性能 | `MEDIUM` |
| [Robust, Domain-Aware Agentic System for Interactive Web-Based Aquaculture Simulation](https://doi.org/10.1016/j.procs.2025.09.629) | 2025, Procedia CS | 水产仿真 | 配置与分析 agent | 仿真序列，非传感器主任务 | 仿真工具 | KAG-RAG/Neo4j | 领域约束 | 非核心 | 仿真任务 | `ADJACENT_ONLY` |
| [FMRAG: multimodal retrieval-augmented generation for fisheries domain](https://www.frontiersin.org/journals/marine-science/articles/10.3389/fmars.2026.1801835/full) | 2026, Frontiers | 渔业多模态 | 检索、生成、幻觉检查 | 非结构化/多模态为主 | 检索组件 | 是 | 图文/证据一致性 | 部分 | 是 | `MEDIUM` |
| [AQUA: A Large Language Model for Aquaculture and Fisheries](https://arxiv.org/abs/2507.20520) | 2025, arXiv | 水产/渔业 | 领域基础模型 | 否 | 否 | 领域知识 | 非核心 | 非核心 | 领域任务 | `LOW` |
| [LLMs and XAI for Water Quality Prediction](https://arxiv.org/abs/2409.10898) | 2024, arXiv | 水质预测 | RAG chatbot/解释 | 预测序列 | 无 agent 工具协议 | 是 | XAI/RAG 解释 | 非核心 | 预测指标 | `ADJACENT_ONLY` |
| [SURE-RAG: Sufficiency and Uncertainty-Aware Evidence Verification for Selective RAG](https://arxiv.org/abs/2605.03534) | 2026, arXiv | 通用 RAG | 检索/证据验证 | 否 | 检索/验证组件 | 是 | coverage/relation/disagreement/conflict/uncertainty | supported/refuted/insufficient | risk-coverage | `MEDIUM` |
| [AgentAbstain](https://agentabstain.github.io/) | 2026, benchmark/preprint | 通用工具环境 | agent 决策 | 否 | 541 tools | 通用证据 | 冲突/工具失败场景 | 是 | 263 paired tasks | `MEDIUM` |
| [MADAM-RAG](https://arxiv.org/abs/2504.13079) | 2025, arXiv | 通用 RAG | 多 agent debate | 否 | debate/retrieval | 是 | 冲突证据 | 部分 | 是 | `LOW` |
| [Don’t Hallucinate, Abstain](https://aclanthology.org/2024.acl-long.786/) | 2024, ACL | 通用问答 | 多 LLM 不确定性判断 | 否 | 多模型协作 | 通用知识 | 不确定性 | 是 | 是 | `ADJACENT_ONLY` |
| [Attribute or Abstain](https://aclanthology.org/2024.emnlp-main.463/) | 2024, EMNLP | 长文问答 | 归因/回答 | 否 | 否 | 长文证据 | attribution | 是 | 是 | `ADJACENT_ONLY` |

**矩阵结论：`NOVELTY_COLLISION_RISK = MEDIUM`。** 没有发现 `HIGH` 级全链条碰撞，但“工具增强时序”“水产 RAG 决策”“证据充分性/冲突”“工具失败下拒答”四个子问题均已有直接近邻。

## 8. Closest Competing Works

1. **TS-Agent**：最接近 Observation Evidence、atomic tool、self-critic 和可追溯结果。AquaReason 必须增加可独立评分的 Knowledge Evidence applicability 与双层冲突状态，不能只把领域数据换成水质数据。
2. **TimeART**：最接近大规模工具增强时序 benchmark。AquaReason 的差异必须来自水产特有 QC/设备—环境歧义、证据适用性和选择性决策，而不是工具数量或 ReAct prompt。
3. **Scientific Reports 2025 水产 RAG-LLM + DQN**：最接近领域端到端系统。AquaReason 应明确研究“诊断证据与何时不回答”，而不是再做一个传感器到建议/执行器的控制系统。
4. **SURE-RAG**：最接近 Knowledge Evidence 的充分性、冲突与 selective answering。AquaReason 必须证明 Observation Evidence 与时序工具轨迹带来独立贡献，并把两层证据之间的冲突显式化。
5. **FMRAG**：最接近渔业领域中的多模态证据 grounding 和 hallucination detection。AquaReason 的独特单元应是结构化水质窗口、确定性工具输出和可复算状态机，而非泛化的“领域 RAG 更可靠”。

## 9. Novelty Gap Assessment

### 仍可成立的空白

公开检索未发现以下要素被同一系统和同一自动 benchmark 同时覆盖：

- 真实公开的多池塘水产水质时序；
- 面向趋势、变点、异常、故障/QC、相关性的显式工具选择与参数验证；
- 可复算的 Observation Evidence；
- 带物种、养殖系统和时间语境 applicability 的 Knowledge Evidence；
- `sufficient / insufficient / conflicting / inapplicable` 双层证据状态；
- `answer / recheck / retrieve / abstain` 的确定性目标与选择性风险—覆盖评测。

### 不能作为创新点的表述

- “首次使用 LLM 分析水产水质”；
- “首次把 RAG 用于鱼类养殖”；
- “首次让 LLM 调用时序工具”；
- “通过引用减少幻觉”；
- “agent 能检测异常并给出建议”。

这些表述已分别受到水产 RAG 系统、TimeART/TS-Agent、FMRAG/SURE-RAG 和通用 agent abstention 工作的直接挑战。

### 建议的最小方法贡献

1. **双层证据状态模型：** Observation 与 Knowledge Evidence 分开建模，任何一层不充分、冲突或不适用时禁止直接生成养殖诊断。
2. **水产时序证据协议：** 工具输出必须绑定 pond/device/window/version/QC/hash，并区分观测异常、设备故障和生物解释未知。
3. **可自动评测的四态动作：** 将故障注入、证据缺失、知识不适用和证据冲突构造成无泄漏任务，比较 answer/recheck/retrieve/abstain。
4. **跨 pond/跨数据集泛化：** 主数据按 pond holdout，外部 aquaponics 数据锁定验证；不以随机窗口结果作为主要证据。

只做“LightRAG + 几个 Python 时序函数 + prompt”不足以形成方法创新。只有上述状态模型、benchmark contract 和无泄漏验证共同成立，才有可辩护的新颖性。

## 10. Existing LightRAG Asset Inventory

当前仓库已经有一条冻结、可复现的文本证据实验链，但其正式研究对象是 *P. vannamei* 水质—投喂文本 QA，比较 NR/SP/EC 三路径；不能把该结论外推为 AquaReason 已具备时序推理。

经只读检查确认的关键资产：

- `lightrag/lightrag.py`：可配置 KV/vector/graph storage、embedding/LLM provider、insert/query 入口；
- `lightrag/operate.py`：文本 chunk、实体/关系抽取和向量/KG 检索；
- `experimental_protocol_v1.py`：模型、prompt、retry、cache、concurrency 协议，hash 和 JSON record；
- `evaluation_engine_v1.py`：文本 QA 的 citation/evidence overlap、semantic safety、actionization、hallucination heuristic；
- `evidence_constrained_explanation_controller_v1.py`：claim/evidence binding、support state、missing edge、human-review boundary、citation trace 和 accepted/blocked 决策；
- `semantic_boundary_taxonomy.py`：投喂、换水等中文动作与极性规则；
- `results_v3/formal_evidence_base/stage2f_e_formal_source_registry_v1.tsv`：18 个正式来源；
- `results_v3/formal_evidence_base/stage2f_e_formal_claim_registry_v1.tsv`：104 个正式 claim；
- `results_v3/formal_evidence_base/stage2f_e_formal_evidence_support_registry_v1.tsv`：208 个 evidence-support 绑定；
- `results_v3/formal_lightrag_kb/formal_lightrag_kb_freeze_manifest_v1.json`：冻结的 10 文件 hash manifest；
- formal LightRAG KB：104 transactions/retrieval/sidecars、366 nodes、728 edges，构建 A/B byte-identical；
- `results_v3/formal_three_path/run_formal_three_path_experiment_v1.py`：固定 `NR/SP/EC`、31×3=93 cells、cell hash、structured payload、retrieval trace；
- `results_v3/formal_three_path/run_formal_three_path_cluster_statistical_analysis_v1.py`：cluster exact permutation、Holm family、确定性序列化；
- `results_v3/reproducibility_validation/formal_three_path_v1_0_0_reproducibility_validation_report_v1.md`：RC3 44/44、KB byte-identical 和统计重算通过；原始 API generations 未重放。

这些资产证明仓库具备证据治理和可复现工程能力，但没有现成的数据 manifest、时序窗口、QC、工具调用、双层证据状态或 AquaReason runner。

## 11. Asset Reuse Matrix

| 当前资产 | 当前用途 | AquaReason 用途 | 复用等级 | 所需扩展 |
|---|---|---|---|---|
| LightRAG KV/vector/graph storage abstraction | 文本/KG 存储 | Knowledge Evidence 存储/检索 | `MINOR_EXTENSION` | 增加 dataset/applicability/temporal metadata；不改动冻结实例。 |
| LightRAG 文本 chunk/entity/relation pipeline | 文本实体关系抽取 | 文献知识建库 | `MINOR_EXTENSION` | 只用于知识侧，不能处理数值时序。 |
| LLM/embedding provider abstraction | 模型与 embedding 接口 | 新 agent 的模型接口 | `MINOR_EXTENSION` | 支持 tool-call trace 和 deterministic replay。 |
| `experimental_protocol_v1.py` 配置 dataclass | 旧实验参数协议 | 新实验版本协议 | `MINOR_EXTENSION` | 增加数据、工具、split 和 evidence-state 版本。 |
| 结构化 JSON record/serialization | 旧 cell 结果持久化 | 新 episode 结果 | `MINOR_EXTENSION` | 新建 AquaReason schema，不复用 NR/SP/EC 字段语义。 |
| 通用 logging | 运行日志 | 工具与状态轨迹日志 | `DIRECT_REUSE` | 无领域逻辑，可直接复用基础设施。 |
| hash/manifest/freeze 机制 | 冻结正式 KB/结果 | 数据、工具、知识、split 冻结 | `MINOR_EXTENSION` | 分别 hash 原始文件、派生窗口和工具版本。 |
| formal source registry schema | 来源身份治理 | Knowledge Evidence 来源身份 | `MINOR_EXTENSION` | 增加 species、culture_system、temporal_context、license。 |
| formal claim registry schema | claim 身份治理 | 可引用知识 claim | `MINOR_EXTENSION` | 增加适用条件、冲突组和有效时间。 |
| formal evidence-support registry schema | claim—source—locator 绑定 | 新知识证据绑定 | `MINOR_EXTENSION` | 加入 applicability verdict 与版本。 |
| 现有 18-source/104-claim/208-support 内容 | 虾类投喂文本 QA | 水质解释知识候选 | `DESIGN_REFERENCE_ONLY` | 逐 claim 重审后才可迁移通用部分。 |
| frozen formal LightRAG KB 实例 | 旧实验复现 | 无 | `DO_NOT_REUSE` | 必须保持冻结，不得改成 AquaReason KB。 |
| EvidenceScopeSnapshot/claim binding | 文本引用 scope | Knowledge Evidence v0 | `DESIGN_REFERENCE_ONLY` | 重写数值窗口与知识 applicability 语义。 |
| support/missing-edge/provenance | 文本证据充分性/缺口 | 双证据缺口记录 | `DESIGN_REFERENCE_ONLY` | 重构为双层证据与四态动作。 |
| accepted/blocked + human-review boundary | 旧回答门控 | abstention 控制先例 | `DESIGN_REFERENCE_ONLY` | 二态扩展为 answer/recheck/retrieve/abstain。 |
| citation trace | 文本引用追踪 | 知识证据可追溯性 | `MINOR_EXTENSION` | 增加 observation trace 和交叉绑定。 |
| `evaluation_engine_v1.py` 文本评分 | citation/overlap/语义安全评分 | 无核心用途 | `DO_NOT_REUSE` | 关键词 heuristic 不能评工具、窗口、QC 或真实异常。 |
| `semantic_boundary_taxonomy.py` | 投喂/换水动作规则 | 无核心用途 | `DO_NOT_REUSE` | 旧中文 regex 会造成任务污染。 |
| 当前问题集/答案/NR-SP-EC 标签 | 旧三路径 benchmark | 无 | `DO_NOT_REUSE` | 任务单位和因变量不同。 |
| formal three-path runner | 固定 NR/SP/EC 的 93 cells | 无 | `DO_NOT_REUSE` | runner 保持冻结；未来独立新建。 |
| cluster statistical runner | 旧 cluster permutation/Holm | pond-cluster 统计设计参考 | `DESIGN_REFERENCE_ONLY` | 重建分析单位、指标和统计计划。 |
| reproducibility validation checklist | 旧正式链重算验收 | 新冻结/重算验收 | `MINOR_EXTENSION` | 加入许可、split leakage、tool determinism、evidence replay。 |
| 现有 retrieval sidecars | 旧检索 provenance | 新 sidecar contract 参考 | `DESIGN_REFERENCE_ONLY` | 不迁移旧任务内容。 |

总体复用结论：**基础设施层为 `MINOR_EXTENSION`，现有正式知识内容和证据控制器为 `DESIGN_REFERENCE_ONLY`，旧 evaluator/语义规则/runner 为 `DO_NOT_REUSE`。没有足够资产把新方向视为“小改”。**

## 12. Evidence-Layer Applicability Gap

### 当前 evidence layer 能做什么

现有 controller 与三类 registry 已经能表达来源身份、claim、locator、support role、support state、provenance、missing edge、citation trace 和人工复核边界。因此，它足以作为 **Knowledge Evidence v0 的治理设计参考**，尤其适合防止检索到的文本与最终回答脱钩。

### 当前缺失的字段与逻辑

| 缺口 | AquaReason 必需扩展 |
|---|---|
| 物种适用性 | `species`, `life_stage`, `species_scope`, `cross_species_transfer_status` |
| 养殖系统 | `culture_system`, `salinity_regime`, `stocking_context`, `management_context` |
| 时间语境 | `valid_time`, `season`, `diurnal_context`, `window_relation`, `evidence_as_of` |
| 传感器语境 | `sensor_type`, `calibration_state`, `qc_state`, `measurement_method`, `unit` |
| 观测证据 | `dataset_version`, `pond_id`, `device_id`, `window_id`, `tool`, `args`, `output`, `source_rows`, `hash` |
| 适用性状态 | 至少 `applicable`, `partially_applicable`, `inapplicable`, `unknown` |
| 双层冲突 | Observation—Observation、Knowledge—Knowledge、Observation—Knowledge 三类冲突分开记录 |
| 决策状态 | `answer`, `recheck`, `retrieve`, `abstain` 及触发原因、待补证据 |

### 物种与场景迁移判断

- 当前正式知识服务 *P. vannamei* 水质—投喂 QA；FWI 主数据的确切物种需通过 ARA 映射确认，D3 为 African catfish，D4 为 Nile tilapia，D5 为 *Carassius auratus*。
- DO、pH、temperature 的测量/QC 定义可能跨物种复用，但“风险阈值—应激—投喂/处置”关系高度依赖物种、阶段、温度、盐度和养殖系统。
- 因此不能把既有 evidence layer 内容直接标为 applicable。每个 claim 必须重新做适用性审计；无法确认时只能进入 `unknown`，并驱动 `retrieve` 或 `abstain`。
- 旧投喂/换水 semantic/action detector **不能迁移到新核心**。它们可以保留在旧项目冻结链中，但不得作为 AquaReason 的标签生成器、诊断规则或安全性 evaluator。

**结论：`EVIDENCE_LAYER_REUSE = MINOR_EXTENSION`。** 该等级仅指 Knowledge Evidence v0 的治理骨架；现有知识内容和控制器代码仍分别是 `DESIGN_REFERENCE_ONLY`，不能直接使用。

## 13. AquaReason Missing Capability Matrix

| 能力 | `STATUS` | 仓库证据与缺口 |
|---|---|---|
| time-series dataset manifest | `MISSING` | 现有 manifest 冻结文本 KB，不记录 pond/device/cadence/license/window。 |
| temporal windowing | `MISSING` | 无按 pond 构造、去重叠和切分的窗口协议。 |
| QC handling | `MISSING` | 无传感器 QC taxonomy、flag 合并或 unknown 状态。 |
| trend tool | `MISSING` | 无冻结趋势工具与参数 contract。 |
| change-point tool | `MISSING` | 无变点算法、版本或可复算输出。 |
| anomaly tool | `MISSING` | 无时序异常检测工具；文本 hallucination evaluator 不等价。 |
| sensor-fault tool | `MISSING` | 无 gap/flatline/zero/drift/calibration/fault 判别。 |
| correlation tool | `MISSING` | 无 lag/correlation/cross-variable 工具。 |
| tool schema | `MISSING` | 无统一 name/input/output/error/provenance schema。 |
| LLM tool router | `MISSING` | LightRAG query 不是时序工具选择器。 |
| observation-evidence schema | `MISSING` | 无 window—tool—result—source-row 绑定。 |
| knowledge-evidence schema | `PARTIAL` | 有 claim/source/locator/provenance，但缺物种/系统/时间/传感器 applicability。 |
| dual-evidence state | `MISSING` | 无两层证据充分性、冲突和不适用状态。 |
| retrieve / recheck / abstain controller | `PARTIAL` | 有 retrieval 与 accepted/blocked/human-review 先例；无四态转移和工具复核。 |
| automatic benchmark | `MISSING` | 当前 93-cell 文本实验不是时序 benchmark。 |
| time-series evaluator | `MISSING` | 无趋势、变点、异常和故障指标。 |
| tool-call evaluator | `MISSING` | 无 tool/args/order/error-recovery exact scoring。 |
| evidence evaluator | `PARTIAL` | 有 citation/evidence overlap 与 binding；缺 Observation Evidence 和 applicability/conflict scoring。 |
| experiment runner | `MISSING` | 旧 runner 固定 NR/SP/EC 且应保持冻结。 |
| provider abstraction | `EXISTS` | 可作为新 runner 的模型/embedding 接口基础。 |
| logging | `EXISTS` | 通用日志基础可直接使用。 |
| reproducibility/hash governance | `EXISTS` | 已有强先例，但需扩展到数据、窗口、工具和 split。 |

## 14. Expected Workload and Main Risks

**新核心工作量：`HIGH`。** 主要工作不是接入 LightRAG，而是定义可辩护的数据标签、工具协议、双层证据状态和无泄漏评测。

| 工作包 | 估计强度 | 说明 |
|---|---|---|
| 数据权利与版本冻结 | 中—高 | D1 许可未明确；D3 有版本/文件数和许可证表述差异。 |
| 文件级数据审计与 pond split | 高 | 需统一 timestamp/unit/device/QC，量化覆盖并验证 group holdout 可行性。 |
| 标签/任务 taxonomy | 高 | 必须区分规则 QC、运维事件、传感器故障、过程变化和生物解释未知。 |
| 确定性时序工具与 schema | 高 | 至少 trend/change-point/anomaly/fault/correlation，加参数、错误和 provenance。 |
| Observation Evidence | 高 | 新建可复算、可 hash、可逐窗口验证的证据层。 |
| Knowledge Evidence applicability | 高 | 对物种、系统、时间、测量方法做 claim 级重审和补库。 |
| 双层状态机与四态决策 | 高 | 是真正的方法核心，需要可执行规范和失败场景。 |
| 自动 benchmark/evaluator | 高 | 需防模板泄漏，支持等价工具、组合任务、故障注入和 risk-coverage。 |
| 新 runner 与统计计划 | 中—高 | 可借鉴现有协议，但不可修改冻结三路径 runner。 |
| 外部验证 | 中—高 | D3 schema 未核验，D4/D5 独立 group 弱。 |

主要风险按优先级：

1. **许可证风险：** D1 是最佳数据，但没有明确标准许可证；未澄清前不能把它作为可再发布 benchmark 的确定基础。
2. **构念效度风险：** QC 规则和自动工具输出可能被误称为真实故障/异常诊断真值，导致“自己定义、自己验证”。
3. **数据规模与泄漏风险：** 两个月、约 16 个设备/17 个文件不足以支持复杂模型训练；随机窗口会严重夸大结果。
4. **创新拼装风险：** 若没有新的双层证据状态与自动 benchmark，工作会被审稿人视为 TimeART/TS-Agent + RAG 的领域应用。
5. **知识迁移风险：** 现有虾类投喂知识对淡水鱼/不同系统并非天然适用，错误迁移会产生高置信但不安全的建议。
6. **评测风险：** LLM judge、正则规则和同一异常工具不能同时充当方法和独立裁判。
7. **外部有效性风险：** D3/D4/D5 的物种、系统、变量和采样率不一致；外部下降可能来自 schema/domain shift，而不只是推理能力。

最大 blocker 是一个组合问题：**主数据许可尚未明确，同时公开标签不足以把大部分窗口自动判定为“真实水质/生物异常”。** 只解决其一仍不足以进入大规模实现。

## 15. Minimal Research Loop

下一阶段只允许把研究问题和 benchmark contract 设计到以下闭环，不展开实现：

```text
public water-quality time series
→ deterministic temporal tools
→ LLM tool selection
→ Observation Evidence
→ LightRAG/evidence retrieval
→ Knowledge Evidence
→ dual-evidence verification
→ ANSWER / RECHECK / RETRIEVE / ABSTAIN
→ automatic evaluation
```

本审计不授权下载或构建数据集、编写工具、修改 runner、调用模型或运行实验。

## 16. GO / NO-GO Decision

`FINAL_READINESS = B. CONDITIONAL_GO_AQUAREASON`

`PRIMARY_DATASET = Fish Welfare Initiative Data Campaign Continuous Water Quality Monitoring Data (conditional on explicit reuse license, pond-species mapping, and file-level audit)`

`EXTERNAL_VALIDATION_DATASET = Udanor et al. Sensor-Based Aquaponics Fish Pond Dataset, Nigeria (paper-version multi-pond release; conditional on version, cadence, and license reconciliation)`

`NOVELTY_COLLISION_RISK = MEDIUM`

`LIGHTRAG_REUSE_LEVEL = MINOR_EXTENSION`

`EVIDENCE_LAYER_REUSE = MINOR_EXTENSION`

`NEW_CORE_WORKLOAD = HIGH`

`BIGGEST_BLOCKER = UNCLEAR_PRIMARY_DATA_LICENSE_AND_NO_COMPLETE_GROUND_TRUTH_FOR_SEPARATING_SENSOR_FAULT_FROM_TRUE_WATER_QUALITY_OR_BIOLOGICAL_ANOMALY`

`NEXT_STAGE = AQUAREASON_RESEARCH_PROBLEM_AND_BENCHMARK_DESIGN_ONLY`

停止条件：在上述下一阶段 gate 关闭前，不进入数据下载/构建、工具实现、模型调用、runner 修改或正式实验。
