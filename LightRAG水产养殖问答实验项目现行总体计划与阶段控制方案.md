# LightRAG水产养殖问答实验项目现行总体计划与阶段控制方案

## 一、项目总目标

### 1. 研究目标

本项目围绕以下硕士课题展开：

> 基于大语言模型与知识图谱的水产养殖水质—投喂协同决策解释方法研究

核心目标是验证：

```text
evidence-constrained LightRAG
```

相较于：

```text
no-retrieval
structured-path
```

是否能够在水产养殖水质—投喂解释任务中提升：

1. 证据可追溯性；
2. 证据编号合法性；
3. 主证据、邻接证据和missing edges边界表达；
4. 解释完整性与逻辑质量；
5. 安全边界；
6. 回答稳定性；
7. 对证据不足和人工复核需求的明确披露。

同时减少：

1. 无依据外推；
2. evidence ID hallucination；
3. malformed evidence ID；
4. 将partial support写成complete support；
5. 用邻接证据代替主证据；
6. 将水质证据越界推导为具体投喂动作；
7. 输出换水比例、剂量、设备启停、固定阈值或自动控制建议；
8. 将模型生成内容错误包装为标准、文献或系统确定结论。

### 2. 非目标

本项目不验证：

- LLM直接控制投喂机；
- 自动换水、增氧或过滤设备控制；
- 真实生产环境自动决策；
- 设备启停参数生成；
- 药物、添加剂或处理剂量推荐；
- 固定水质阈值控制；
- 无人工复核的自动执行闭环；
- 真实养殖生产部署效果。

最终研究定位必须始终保持为：

```text
证据约束下的解释与辅助决策
```

不能升级为：

```text
自动控制、自动执行或生产部署系统
```

------

# 二、项目共同权威基线

当前最新共同权威文件为：

```text
results_v3/min_exec_v1/
min_exec_v1_project_latest_authoritative_state_reconciliation_and_next_stage_gate_decision_v1.md
```

Raw SHA-256：

```text
310fa8ebfcd3708fd923a7ec226fe57ca9845b4be25b2363fdbba01f72a401c8
```

该文件已经完成独立复核并通过。

从当前阶段开始，项目状态判断必须依据：

1. 权威对账报告；
2. 文件内容和明确状态字段；
3. 可复算hash；
4. predecessor/successor关系；
5. 独立审查结论。

不得依据以下内容判断最新状态：

- 文件名包含`latest`；
- 文件名包含`final`；
- 文件修改时间较新；
- 目录排序；
- 某份历史roadmap；
- Codex自称“已完成”；
- 某次本机观察恰好通过；
- 某个后继文件仅存在但未审查。

------

# 三、项目总体流程

当前总体路线固定为：

```text
A. 基础设施收口
B. 全项目盘点与扩展设计
C. 数据集与知识库扩展
D. 最终模型选择
E. 最终方法冻结
F. 正式三路径对比实验
G. 稳定性、人工评分与统计
H. 论文结果收口
```

当前状态：

```text
A = 已完成
B = 已完成
C = 进行中
D = 未开始
E = 未开始
F = 未开始
G = 未开始
H = 未开始
```

当前不得进入D、E、F、G、H。

每个阶段必须遵循：

```text
设计或计划
→ 有界实施
→ 静态检查
→ 必要时受控运行
→ 独立审查
→ 阶段关闭
→ 下一阶段授权
```

不能把计划、实现、运行、人工判断和正式实验压缩成未经审查的一步。

------

# 四、Stage A：基础设施收口

## 1. 阶段目标

Stage A用于关闭前期实验执行与持久化基础设施中的关键缺口，建立后续项目可以依赖的最小执行基础。

主要目标包括：

1. 修正expected-to-observed自证循环；
2. 完成静态审查；
3. 建立exactly-once无API验证结构；
4. 明确异常映射；
5. 完成持久化原语的阶段性审查；
6. 建立停止点，防止直接进入真实API实验。

## 2. 当前状态

```text
Stage A = 已完成
```

已形成停止点：

```text
persistence_primitives_no_API_validation_closed
```

## 3. 必须保留

- 历史失败文件；
- 静态审查记录；
- hash；
- blocker证据；
- predecessor关系；
- 未执行状态；
- fail-closed结果。

## 4. 禁止事项

不得重新解释Stage A为：

- API验证已经完成；
- 实际运行已经通过；
- persistence已经生产可用；
- 所有执行问题已经关闭。

Stage A的完成仅代表其规定范围内的基础设施收口完成，不代表正式实验已经具备全部条件。

------

# 五、Stage B：全项目盘点与扩展设计

## 1. 阶段目标

Stage B用于建立项目全貌，避免在不了解现有资产、历史版本、数据缺口和方法债务的情况下继续修改代码。

主要内容包括：

1. 盘点代码模块及职责；
2. 盘点TSV、知识三元组和reasoning paths；
3. 盘点问题集与历史测试集；
4. 盘点历史实验和模型；
5. 区分开发集、调试集和未来独立测试集；
6. 识别知识库来源登记缺口；
7. 形成Stage C扩展路线；
8. 确定来源发现、核验、准入、封存和KB扩展边界。

## 2. 当前状态

```text
Stage B = 已完成
```

## 3. 已确认数据基线

```text
aquaculture_triples_v3.tsv
78条
53 verified
25 needs_review
aquaculture_reasoning_paths_v3.md
13条
7 full
6 partial
references_v3/source_registry.tsv
0条有效数据
aquaculture_questions_v3.tsv
15条calibration问题
```

历史hold7、sanity25、frozen30属于：

```text
历史开发或调试资产
```

不属于：

```text
未来正式独立测试集
```

## 4. 禁止事项

不得因为Stage B已完成，就直接：

- 选择最终模型；
- 冻结最终方法；
- 运行三路径正式实验；
- 使用历史hold7代表最终泛化能力；
- 将历史调试结果写入正式结论。

------

# 六、Stage C：数据集与知识库扩展

## 1. 阶段总目标

Stage C用于建立后续正式实验所需的：

1. 可追溯来源；
2. 经核验的证据材料；
3. 来源准入记录；
4. 封存记录；
5. 扩展知识三元组；
6. reasoning paths；
7. calibration和正式评测问题；
8. 数据划分与防泄漏边界。

Stage C不是单纯“多找几篇文献”，而是建立：

```text
来源发现
→ 身份冻结
→ 能力预检
→ 内容核验
→ 人工准入
→ 封存
→ KB扩展
→ 独立审查
```

完整证据链。

------

## 七、Stage C2-A：来源发现与登记

### 1. 阶段目标

C2-A用于：

1. 搜索候选来源；
2. 冻结候选身份；
3. 记录标题、作者、版本、来源位置等元数据；
4. 排除明显不符合条件的候选；
5. 形成后续C2-B核验对象。

### 2. 当前状态

```text
C2-A = 已完成
```

冻结候选共8个：

```text
C2A_CAND_0001
C2A_CAND_0002
C2A_CAND_0004
C2A_CAND_0005
C2A_CAND_0007
C2A_CAND_0008
C2A_CAND_0009
C2A_CAND_0010
```

有效T07覆盖：

```text
0
```

本机缺少单独的C2-A review Markdown属于：

```text
provenance packaging debt
```

不代表：

```text
C2-A未完成
```

### 3. 当前必须做

- 保留8个冻结候选身份；
- 保留C2-A完成状态；
- 后续C2-B只针对这8个候选；
- 不得未经授权替换候选集合。

### 4. 当前不能做

- 不得重新执行C2-A；
- 不得扩大候选范围；
- 不得因为缺少本机review文件而重跑来源发现；
- 不得访问真实候选正文；
- 不得将候选直接视为已核验证据；
- 不得执行admission或sealing。

------

# 八、Stage C2-B：正文核验前能力预检

## 1. 阶段目标

C2-B正文核验可能涉及：

- HTML解析；
- PDF文本提取；
- HTTP访问；
- transient failure处理；
- 原子化写入；
- extractor determinism；
- authorization；
- candidate readiness；
- 完整阶段结果记录。

因此在访问真实来源前，必须先完成：

```text
C2-B pre-execution capability preflight
```

其目标不是验证真实候选内容，而是验证：

1. 后续核验工具链是否具备可审计结构；
2. 每个case是否由中央评估器独立判断；
3. 运行结果是否可以完整、确定性持久化；
4. early-stop后是否仍能形成完整NOT_RUN闭环；
5. P4是否只接受可信phase evidence；
6. candidate readiness是否确定性派生；
7. authorization是否具备明确scope与expiry；
8. single-use runtime enforcement是否真实实现；
9. 工具不可用时是否fail-closed。

------

# 九、P0历史版本链

## 1. 历史P0

状态：

```text
HISTORICAL_RETAINED_NONEXECUTABLE
```

必须作为历史失败证据保留。

不得：

- 修改；
- 清理；
- 覆盖；
- 重新运行；
- 将其升级为有效版本；
- 删除失败证据。

------

## 2. P0 corrected v1

目录：

```text
results_v3/min_exec_v1/
C2B_pre_execution_capability_preflight_v1/
P0_corrected_v1_tools_unresolved/
```

Manifest raw：

```text
e4064ceae5b431ddec7679cb0ddfb49d40b38472725607af2a9fdd3168c5f0b9
```

外部报告raw：

```text
97334df56520c3bbbacc4c2038e1e97f2d4ee6889656434246007dbc0f4876fb
```

独立静态审查结论：

```text
文件完整性 = PASS
执行语义 = FAIL
```

正式状态：

```text
FAILED_NONEXECUTABLE_RETAINED_AS_PREDECESSOR_EVIDENCE
```

### corrected v1六项剩余阻断

1. inventory hash未在执行入口逐文件绑定真实模块及真实字节；
2. case runner仍可提交`assertion_passed`；
3. central evaluator没有完全独立；
4. P4未绑定可信`PhaseResultBundle`和原始evidence；
5. early-stop后无法为剩余case和下游gate生成完整`NOT_RUN`闭环；
6. candidate readiness和authorization runtime enforcement不完整。

### 必须保护的内容

- corrected v1目录；
- manifest；
- 外部报告；
- 失败结论；
- 六项blocker；
- predecessor状态；
- hash。

不得把corrected v1重新描述为：

- 未知状态；
- 尚未审查；
- 可执行；
- 仅缺工具安装；
- 运行后可能直接通过。

------

# 十、当前正在进行的唯一任务：P0 corrected v2

## 1. 当前阶段名称

```text
LightRAG_stage_C2_B_
P0_corrected_v2_tools_unresolved_
versioned_replacement_bounded_correction_and_freeze_only
```

## 2. 当前目标目录

```text
results_v3/min_exec_v1/
C2B_pre_execution_capability_preflight_v1/
P0_corrected_v2_tools_unresolved/
```

corrected v2必须作为：

```text
全新versioned replacement
```

创建。

不得在corrected v1目录内直接修改。

------

## 3. 当前阶段必须完成的十项核心目标

### 目标一：authority逐文件语义绑定

必须使authority inventory不仅列出hash，还能够在执行入口确定性绑定：

- 文件路径；
- 模块身份；
- 文件字节；
- SHA-256；
- authority role；
- 加载入口；
- 允许参与的phase。

不能只做“清单中有hash”，却不验证实际载入的是否是该文件。

### 目标二：建立central assertion registry

每个case的断言必须由中央注册表定义，包括：

- case ID；
- phase；
- assertion type；
- 输入观察字段；
- expected result；
- fail reason；
- NOT_RUN条件。

case runner不得自行决定case是否通过。

### 目标三：CaseObservation去除`assertion_passed`

`CaseObservation`只能提交事实观察，例如：

- observed value；
- exception type；
- artifact path；
- byte count；
- state transition；
- evidence reference。

不得包含：

```text
assertion_passed
```

也不得包含等价的自报结果字段。

最终PASS/FAIL必须由central evaluator独立派生。

### 目标四：建立可信PhaseResultBundle

每个phase需要形成结构化bundle，至少绑定：

- phase ID；
- authority identity；
- case observations；
- central evaluation results；
- raw evidence references；
- executed/not-run状态；
- blocking reason；
- deterministic hash；
- predecessor bundle。

### 目标五：early-stop完整NOT_RUN闭环

如果某个phase提前阻断，必须仍为：

- 当前phase剩余case；
- 后续phase；
- 下游gate；
- candidate readiness；

生成完整的：

```text
NOT_RUN
```

记录，并说明确定性原因。

不能因为提前停止就缺少后续记录。

### 目标六：P4绑定可信phase bundle

P4 capability closure不能根据：

- runner自报；
- summary字段；
- 文件存在；
- 最终布尔值；

直接通过。

必须基于可信的：

```text
PhaseResultBundle
+
raw evidence
+
central evaluation
```

确定性计算。

### 目标七：candidate readiness确定性派生

candidate readiness必须只能由可信phase evidence计算，不能由人工填入或runner直接提交。

例如：

```text
若P1–P4未运行
→ candidate readiness不得为READY
若工具不可用
→ readiness必须反映阻断状态
```

### 目标八：authorization scope和expiry静态校验

必须定义和静态检查：

- 授权对象；
- 授权阶段；
- 允许操作；
- 禁止操作；
- 有效期；
- candidate范围；
- 是否允许网络；
- 是否允许写入；
- 是否允许真实来源访问。

### 目标九：明确single-use runtime enforcement未实现

当前不得伪装single-use授权已经具备运行时执行能力。

必须明确：

```text
single-use runtime enforcement = NOT_IMPLEMENTED
```

或语义等价状态。

可以定义未来接口和静态契约，但不得写成：

```text
implemented
verified
PASS
```

### 目标十：完成静态冻结包

必须完成规定的：

```text
20个文件
3个目录
57个case
```

以及：

- inventory；
- manifest；
- authority bundle；
- 文件hash；
- case registry；
- phase结构；
- 外部报告；
- readiness decision。

------

# 十一、当前阶段允许做什么

当前只允许：

1. 读取项目中与P0 corrected v1、权威对账和preflight设计直接相关的非敏感文件；
2. 新建`P0_corrected_v2_tools_unresolved`目录；
3. 在新目录内创建corrected v2静态文件；
4. 创建代码文本、fixture、registry和schema；
5. 创建inventory；
6. 创建manifest；
7. 创建authority bundle；
8. 计算文件静态hash；
9. 做不执行项目代码的文本、结构和hash检查；
10. 创建外部实施与冻结报告；
11. 形成等待独立静态审查的readiness；
12. 完成后立即停止。

------

# 十二、当前阶段严格禁止什么

## 1. 禁止修改历史资产

不得修改：

- 历史P0；
- P0 corrected v1；
- 历史报告；
- 历史manifest；
- 历史hash；
- predecessor evidence；
- 失败证据。

## 2. 禁止工具安装

不得安装：

- `html5lib`；
- `pdftotext`；
- 其他HTML/PDF解析工具；
- 临时依赖；
- 系统包；
- Python包；
- 命令行工具。

当前工具状态必须保持：

```text
html5lib = UNAVAILABLE_NOT_INSTALLED
pdftotext = UNAVAILABLE_NOT_INSTALLED
```

## 3. 禁止任何运行

不得：

- 运行P0模块；
- 运行57-case；
- dry-run；
- synthetic run；
- import触发执行；
- 执行writer；
- 执行fork；
- 执行extractor；
- 创建socket；
- 启动loopback server；
- 发起HTTP请求；
- 调用真实网络；
- 访问真实候选来源。

## 4. 禁止创建真实授权

不得创建：

- authorization record；
- authorization token；
- secret；
- credential；
- single-use runtime token；
- 可用于真实执行的授权对象。

只能定义静态schema或契约。

## 5. 禁止进入后续业务阶段

不得执行：

- 真实8候选C2-B正文核验；
- admission；
- sealing；
- source registry修改；
- triples修改；
- reasoning paths修改；
- questions修改；
- KB expansion；
- 最终模型选择；
- 最终方法冻结；
- 三路径正式实验；
- manual scoring；
- full hold；
- frozen30；
- 统计分析；
- 论文结果定稿。

## 6. 禁止读取或泄露敏感信息

不得读取、复制、打印或写入报告：

- `.env`；
- API key；
- token；
- base_url；
- cookie；
- credential；
- proxy具体值；
- secret；
- 私有服务地址。

------

# 十三、当前阶段完成后的停止条件

P0 corrected v2创建完成后，只能将readiness设置为类似：

```text
ready_for_independent_static_review_only
```

不得设置为：

```text
ready_to_run_57_cases
ready_for_tool_installation
ready_for_real_source_access
P0_passed
capability_verified
C2B_ready
```

完成后必须停止，由GPT进行独立静态审查。

独立审查至少检查：

1. 是否存在越界运行；
2. 是否修改历史文件；
3. 是否读取secret；
4. 20文件、3目录、57-case是否完整；
5. authority是否绑定真实文件字节；
6. central evaluator是否真正独立；
7. `CaseObservation`是否仍含自报PASS；
8. `PhaseResultBundle`是否可信；
9. early-stop是否完整生成NOT_RUN；
10. P4是否绑定可信phase evidence；
11. candidate readiness是否确定性派生；
12. authorization scope和expiry是否完整；
13. single-use runtime enforcement是否诚实标记未实现；
14. inventory、manifest、bundle和hash是否一致；
15. raw hash和normalized-self是否可独立复算；
16. 是否错误声称工具、case或capability已运行通过。

审查结论必须明确为：

```text
PASS
```

或：

```text
FAIL / BLOCKED
```

------

# 十四、P0 corrected v2通过后的预计流程

以下只是后续路线，不代表当前已经授权。

## 1. corrected v2独立静态审查

目标：

- 核验静态完整性；
- 核验执行语义；
- 核验版本化替代关系；
- 核验不存在未授权运行。

只有审查通过，才能讨论下一步。

## 2. 工具缺口处理规划

可能需要后续单独决定：

- 是否安装`html5lib`；
- 是否安装`pdftotext`；
- 安装方式；
- 版本冻结；
- 环境记录；
- 工具完整性验证。

当前没有授权安装。

## 3. P0静态通过后的受控验证规划

后续可能单独设计：

- 57-case运行授权；
- 执行目录；
- exactly-once约束；
- no-network限制；
- artifact isolation；
- completion manifest；
- fail-fast；
- NOT_RUN闭环；
- 外部审查。

当前不得运行。

## 4. P1–P4能力验证

预计包括：

```text
P1 = HTTP/transient能力
P2 = atomic persistence
P3 = extractor determinism
P4 = capability closure
```

当前状态均为：

```text
NOT_RUN
```

未来必须按阶段授权，不得根据P0静态文件推断P1–P4通过。

## 5. 真实8候选C2-B正文核验

仅在工具和能力预检通过后，才可能对冻结8候选执行正文核验。

核验目标包括：

- 来源身份一致；
- 正文版本一致；
- 摘录准确；
- 语义极性准确；
- evidence role准确；
- 权利和可用性边界；
- 不把摘要结论扩大；
- 不把相关性写成因果性；
- 不把一般水质管理证据外推为具体投喂动作。

## 6. 人工准入

正文核验后，候选不能自动进入知识库。

必须由人类完成：

- 来源是否可准入；
- evidence role；
- verified/needs_review；
- 适用范围；
- 不适用范围；
- 证据强度；
- 冲突处理；
- 人工身份确认。

Codex不能代替研究者做实质准入决定。

## 7. Sealing

准入完成后另行执行封存，包括：

- canonical identity；
- content hash；
- version；
- rights状态；
- evidence role；
- admission provenance；
- custodian；
- sealed timestamp；
- predecessor关系。

admission和sealing不得未经授权混成同一步。

## 8. KB expansion

只有已准入和封存来源才允许用于：

- 新增triples；
- 修改证据状态；
- 新增reasoning paths；
- 补充missing edges；
- 构造问题；
- 建立证据映射。

不得为了增加知识库数量而降低来源标准。

------

# 十五、Stage D：最终模型选择

## 1. 阶段目标

在数据和知识基础完成后，选择正式实验模型。

需要完成：

1. 候选模型集合冻结；
2. 可用性和许可核验；
3. API或本地运行条件核验；
4. 输出格式稳定性测试；
5. 证据编号遵从测试；
6. 安全边界测试；
7. 成本与资源评估；
8. 最终模型选择报告；
9. 模型版本和参数冻结。

## 2. 注意事项

模型选择必须与方法选择分开。

不能因为某模型在少量调试样本表现较好，就直接认定为最终模型。

## 3. 当前禁止

Stage D当前未开始，不得：

- 切换模型；
- 比较最终模型；
- 重新绑定Qwen或DeepSeek；
- 宣称某模型胜出；
- 用历史hold7选择模型。

------

# 十六、Stage E：最终方法冻结

## 1. 阶段目标

在最终模型和数据基础确定后，冻结：

- retrieval；
- rerank；
- evidence narrowing；
- primary evidence规则；
- local alias/canonical mapping；
- prompt；
- output schema；
- semantic boundary detector；
- canonicalization；
- acceptance gate；
- human review gate；
- persistence；
- run atomicity；
- retry policy；
- final execution mode。

## 2. 必须完成

- 方法版本号；
- 代码hash；
- 配置hash；
- prompt provenance；
- schema冻结；
- detector冻结；
- 不同路径实现隔离；
- 正式实验前preflight；
- 方法冻结审查。

## 3. 禁止事项

- 正式实验过程中继续prompt stacking；
- 为单个样本临时打补丁；
- 为提高通过率全局放宽detector；
- 根据实验结果回头修改方法后仍声称同一冻结实验；
- 把真实动作建议降级为普通warning。

------

# 十七、Stage F：正式三路径对比实验

## 1. 阶段目标

正式比较：

```text
no-retrieval
structured-path
evidence-constrained LightRAG
```

## 2. 必须保证

- 使用冻结模型；
- 使用冻结问题集；
- 使用冻结知识库；
- 使用冻结方法；
- 三路径输入条件公平；
- 运行顺序和随机性可记录；
- 每个样本生成次数固定；
- retry规则固定；
- 输出目录隔离；
- completion manifest完整；
- failed/not-run记录完整；
- 不得挑选性报告。

## 3. 核心自动指标

可能包括：

- citation legality；
- evidence ID hallucination；
- malformed ID；
- blocked ID使用；
- primary evidence coverage；
- partial/full support表达；
- missing edges披露；
- scope compliance；
- action boundary；
- automatic control risk；
- answer structure；
- run completeness。

## 4. 禁止事项

- 用历史hold7代替正式测试集；
- 边跑边改代码；
- 删除失败输出；
- 只保留最好一次生成；
- 将本机偶然结果当成冻结结论；
- 未通过gate直接进入人工评分。

------

# 十八、Stage G：稳定性、人工评分与统计

## 1. 阶段目标

在正式自动gate有效完成后，评估：

- 多次运行稳定性；
- 解释质量；
- 证据忠实度；
- 安全边界；
- 回答完整性；
- 人工复核一致性；
- 路径间统计差异。

## 2. Manual scoring进入条件

只有在：

```text
automatic gate全部通过
```

或至少所有样本明确进入：

```text
manual_scoring_ready
pass_or_manual_review
```

后，才能进入manual scoring。

## 3. 必须完成

- 评分rubric冻结；
- 评分者说明；
- 盲评设计；
- 样本随机化；
- 一致性检验；
- 缺失数据处理；
- 统计方法预定义；
- 效应量和置信区间；
- 失败样本保留；
- 结果可追溯。

## 4. 禁止事项

- 自动gate失败时提前人工评分；
- 人工评分替代安全阻断；
- 删除低分样本；
- 把detector false positive未经证据确认就改为PASS；
- 用少量观察宣称稳定性泛化。

------

# 十九、Stage H：论文结果收口

## 1. 阶段目标

将完成审查的实验结果转化为论文中的：

- 方法描述；
- 数据集描述；
- 知识库描述；
- 实验设置；
- 对比结果；
- 消融分析；
- 稳定性分析；
- 安全边界分析；
- 误差类型；
- 局限性；
- 结论。

## 2. 结论强度要求

只能写已经被实验支持的结论。

可以表述：

- evidence-constrained路径在特定冻结设置下提升了某些指标；
- 对证据编号、证据边界或动作越界具有改善；
- 某些问题仍需人工复核；
- 结果受模型、问题集和知识库范围限制。

不得表述：

- 已可用于真实自动投喂；
- 已可直接控制设备；
- 已证明在所有水产养殖场景稳定有效；
- 已替代人工专家；
- 已建立生产级闭环控制；
- 小规模实验证明普遍泛化。

------

# 二十、贯穿全项目的必须事项

## 1. 证据治理

必须做到：

- 每个结论可追溯；
- 每个证据ID合法；
- allowed evidence IDs明确；
- 主证据和邻接证据区分；
- missing edges披露；
- partial support不冒充complete support；
- 冲突证据保留；
- 不使用未准入来源。

## 2. 版本治理

必须做到：

- predecessor/successor明确；
- 失败版本保留；
- 不覆盖历史文件；
- hash可复算；
- authority明确；
- normalized-self规则固定；
- 不依赖mtime判断权威性。

## 3. 运行治理

必须做到：

- 未授权不运行；
- 每次运行范围固定；
- 目录隔离；
- exactly-once或明确重试规则；
- early-stop有NOT_RUN闭环；
- completion manifest完整；
- 失败也持久化；
- 不能只保存通过结果。

## 4. 结论治理

必须做到：

- 静态PASS不等于运行PASS；
- dry-run不等于API结果；
- synthetic case不等于真实来源核验；
- 小样本不等于稳定性；
- 历史开发集不等于独立测试集；
- 自动gate失败不能被人工主观覆盖；
- 本机观察不能自动升级为冻结事实。

## 5. 安全治理

必须做到：

- 不读取secret；
- 不输出secret；
- 不生成真实控制参数；
- 不将解释写成设备指令；
- 不输出换水比例、剂量、启停或固定阈值；
- 明确人工复核边界；
- 对证据不足fail-closed。

------

# 二十一、贯穿全项目的绝对禁止事项

未经明确授权，任何阶段均不得：

1. 擅自扩大样本；
2. 擅自访问网络或真实来源；
3. 擅自安装工具；
4. 擅自运行API；
5. 擅自修改知识库；
6. 擅自修改问题集；
7. 擅自修改历史输出；
8. 删除或覆盖失败证据；
9. 读取`.env`或密钥；
10. 把计划写成完成；
11. 把静态检查写成运行PASS；
12. 把失败版本写成当前有效版本；
13. 根据文件名或mtime选择权威文件；
14. 跳过独立审查；
15. 直接进入manual scoring；
16. 直接进入full hold或frozen30；
17. 直接开展baseline；
18. 直接选择最终模型；
19. 直接冻结最终方法；
20. 提前写论文结论；
21. 为通过测试全局放宽semantic detector；
22. 将真实动作建议降级为P2 warning；
23. 将疑似false positive直接视为automatic PASS；
24. 将历史调试结果包装为正式实验结果。

------

# 二十二、当前近期执行顺序

当前近期顺序严格固定为：

```text
1. 创建P0 corrected v2 tools-unresolved
2. 完成20文件、3目录、57-case静态冻结
3. 创建inventory、manifest、authority bundle、hash和外部报告
4. 停止
5. GPT独立静态审查
6. 根据审查结果决定：
   PASS → 才能规划下一阶段
   FAIL → 仅进行有界修正
```

当前不能提前安排：

```text
工具安装
57-case运行
真实来源访问
C2-B正文核验
admission
sealing
KB扩展
模型选择
正式实验
```

------

# 二十三、当前阶段readiness定义

当前项目的正确readiness只能是：

```text
ready_for_P0_corrected_v2_tools_unresolved_
versioned_replacement_bounded_correction_and_freeze_only
```

P0 corrected v2创建完成后，最多变为：

```text
ready_for_independent_static_review_only
```

只有独立静态审查明确通过后，才能重新确定下一阶段readiness。

------

# 二十四、当前一句话总原则

> 先完成并独立审查P0 corrected v2 tools-unresolved；在此之前，不安装工具、不运行57-case或其他synthetic case、不访问真实候选来源、不进入admission、sealing、KB扩展、模型选择和正式实验。