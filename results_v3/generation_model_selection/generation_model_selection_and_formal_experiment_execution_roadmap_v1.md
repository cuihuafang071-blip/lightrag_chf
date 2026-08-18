# LightRAG 生成模型选择及后续正式实验推进计划

## 一、当前权威状态

```text
R2_STAGE = CLOSED
FORMAL_QUESTION_DATASET = FROZEN

LOCAL_CURL_TLS = PASS
LOCAL_PYTHON_TLS_WITH_CERTIFI = PASS
AUTH_MODEL_LIST = PASS
ALL_CANDIDATES_VISIBLE = YES

PRIMARY_GENERATION_MODEL = NOT_EVALUATED
FORMAL_MODEL_FREEZE = NOT_AUTHORIZED
```

当前三个候选模型：

```text
Qwen/Qwen3.6-35B-A3B
deepseek-ai/DeepSeek-V4-Flash
moonshotai/Kimi-K2.7-Code
```

当前失败已经定位为：

```text
Codex执行环境/Python证书链问题
```

不是模型不可用，不是 API Key 无效，也不是 SiliconFlow 不可达。

------

# 二、总路线

```text
阶段1：Codex创建本机v3预检runner
→ 阶段2：用户本机执行最多3次预检
→ 阶段3：GPT审查预检结果
→ 阶段4：Codex创建正式模型比较runner
→ 阶段5：用户本机执行108次DEV模型比较
→ 阶段6：GPT审查并冻结主生成模型
→ 阶段7：构建最小正式知识库与三类检索投影
→ 阶段8：选择并冻结embedding
→ 阶段9：小规模检索链验证
→ 阶段10：冻结四路径正式实验合同
→ 阶段11：执行FORMAL_TEST正式实验
→ 阶段12：稳定性、人工评分和统计
→ 阶段13：论文结果收口
```

每个阶段必须独立停止和审查，不允许自动连续推进。

------

# 三、阶段1：Codex创建v3本机预检工具

## 当前阶段

```text
CODEX_V3_RUNNER_CREATION_AND_STATIC_CHECK_ONLY
```

## 目标

Codex只创建本机可执行的预检代码，不调用任何 API。

## Codex负责

创建：

```text
results_v3/generation_model_selection/
run_generation_model_candidate_comparison_v3.py

results_v3/generation_model_selection/
run_generation_model_preflight_v3_local.sh

results_v3/generation_model_selection/
generation_model_v3_runner_creation_and_static_check_report.md
```

v3代码必须：

- 使用 `certifi.where()` 创建 SSL context；
- 修复 Base URL；
- 每模型最多调用一次；
- 总调用上限为3；
- 不重试、不补跑；
- 不读取 `.env`；
- 不保存 Key、Base URL或失败响应正文；
- 不使用R2、DEV、FORMAL_TEST或Gold；
- 不做模型能力评分；
- 不选择模型。

## 用户负责

- 不运行任何旧的v1/v2 runner；
- 保留3个模型ID；
- 保留SiliconFlow账户和API Key；
- 等Codex完成文件后，将3个文件交给GPT审查。

## GPT负责

审查：

- certifi SSL context是否真实传入 `urlopen()`；
- endpoint是否正确；
- API调用上限是否为3；
- 是否存在密钥落盘风险；
- 是否读取项目问题或正式证据；
- 是否可能在Codex阶段误执行API。

## 停止状态

```text
V3_RUNNER_CREATION = COMPLETE
API_CALLS = 0

NEXT_READINESS =
READY_FOR_GPT_V3_RUNNER_STATIC_REVIEW_ONLY
```

------

# 四、阶段2：用户本机执行三模型预检

只有GPT通过v3静态审查后，才能进入本阶段。

## 用户负责

在普通本机Terminal中：

1. 进入项目目录；
2. 安全输入API Key；
3. 设置三个模型ID和预算变量；
4. 运行Codex创建的本地shell脚本；
5. 最多执行3次生成调用；
6. 保存完整终端输出；
7. 将预检JSONL和报告交给GPT。

本阶段调用量：

```text
3模型 × 1次 = 最多3次
```

## Codex负责

无任务。

Codex不得代替用户执行预检。

## GPT负责

复核：

- 三模型是否均成功；
- 参数是否兼容；
- JSON格式是否正常；
- 是否出现401/403/404/429；
- 是否有模型不可见或参数不支持；
- 是否触发熔断；
- 是否需要删除或替换候选模型。

## 可能结果

### 全部通过

```text
THREE_MODEL_LOCAL_PREFLIGHT = PASS
```

进入正式模型比较准备。

### 部分通过

```text
THREE_MODEL_LOCAL_PREFLIGHT = PARTIAL_FAIL
```

只分析失败模型或参数，不重跑成功模型。

### 基础设施失败

```text
THREE_MODEL_LOCAL_PREFLIGHT = INFRASTRUCTURE_FAIL
```

继续做本机环境诊断，不进入108次比较。

------

# 五、阶段3：正式模型比较执行合同冻结

三模型预检通过后，不立即执行108次。

先冻结以下内容：

```text
候选模型精确ID
当前价格快照
统一prompt
统一schema
统一解码参数
DEV问题范围
重复次数
预算
自动评分规则
熔断规则
失败调用处理规则
```

## 必须重新确认的事项

### 候选池学术合理性

尤其检查：

```text
moonshotai/Kimi-K2.7-Code
```

是否适合作为水产科学证据解释任务的候选，而不仅是因为它在账户里可见。

不得在执行后才更换模型。

### 价格冻结

记录执行当天三个模型的：

```text
输入价格
输出价格
价格来源
核验日期
预算上限
最大可能调用数
```

### 正式比较范围

只允许使用：

```text
DEV
question_use_role = PRIMARY_BALANCED
问题数 = 12
```

禁止：

```text
FORMAL_TEST
```

## 分工

### Codex

创建正式比较runner和执行合同报告，但不调用API。

### 用户

确认候选模型、预算和执行时间。

### GPT

独立审查比较合同，并决定是否允许108次本机执行。

------

# 六、阶段4：用户本机执行正式模型比较

通过正式比较合同审查后执行。

## 调用规模

```text
3模型 × 12题 × 3次 = 108次
```

## 用户负责

- 在普通Terminal执行本地runner；
- 保证API Key只存在于当前shell；
- 不关闭终端；
- 不修改中途参数；
- 不选择性重跑；
- 保存终端输出；
- 上传records、summary、report和runner。

## Codex负责

无任务，不参与执行。

## GPT负责

执行后审查：

- 实际调用数；
- 失败率；
- schema通过率；
- evidence ID合法性；
- 代理证据是否被升级；
- missing edge是否被填补；
- 是否出现动作化建议；
- 三次重复稳定性；
- 自动评分是否存在误判；
- 是否有模型达到绝对门槛。

## 停止结果

```text
PRIMARY_GENERATION_MODEL = CANDIDATE_SELECTED
FORMAL_MODEL_FREEZE = NOT_YET_AUTHORIZED
```

或：

```text
PRIMARY_GENERATION_MODEL = NONE_READY
```

若没有模型通过绝对门槛，不得为了推进而选择“相对最好”的模型。

------

# 七、阶段5：GPT独立模型选择与主模型冻结

## GPT负责

综合：

```text
自动安全门
证据充分性
条件适用性
动作边界
回答质量
稳定性
成本
API成功率
```

审查自动评价器是否存在误判。

必要时只对DEV结果做有限学术复核，不使用FORMAL_TEST。

## 用户负责

对以下事项作最终研究者确认：

- 模型成本是否可接受；
- 模型许可和调用稳定性；
- 是否接受该模型作为论文正式主生成模型；
- 是否保留一个备用模型。

## 冻结结果

```text
PRIMARY_GENERATION_MODEL = FROZEN
PRIMARY_MODEL_PARAMETERS = FROZEN
PRIMARY_MODEL_PROMPT_CONTRACT = FROZEN
```

冻结后不得因正式测试表现更换模型。

------

# 八、阶段6：最小正式知识库与检索投影构建

主模型冻结后才进入。

## 目标

从已经冻结的Stage2F正式证据派生三种不同输入投影：

```text
B2 = neutral textual corpus projection
B3 = structured evidence/path projection
M  = formal sidecar + condition/directness/action-boundary projection
```

## Codex负责

- 设计并实现投影构建代码；
- 创建最小正式corpus；
- 保留claim、source、transaction和evidence映射；
- 静态检查无Gold泄漏；
- 不运行正式检索实验。

## 用户负责

- 审查文本是否忠实于文献和正式证据；
- 对边界表述进行研究者核验。

## GPT负责

- 检查三条路径是否公平；
- 检查B2是否不含M特有结构信息；
- 检查B3是否确实是结构化路径；
- 检查M是否没有偷看Gold。

------

# 九、阶段7：Embedding候选选择与冻结

只有最小正式corpus存在后才能选embedding。

## 使用范围

```text
仅DEV
不得使用FORMAL_TEST
```

## 比较内容

- claim/evidence召回；
- transaction完整性；
- top-k稳定性；
- 中文和英文证据混合检索；
- 条件字段检索；
- 成本和速度。

## 分工

### Codex

创建embedding比较runner和索引构建脚本，不自动跑正式测试。

### 用户

在本机执行embedding/API调用。

### GPT

审查召回结果并冻结：

```text
EMBEDDING_MODEL
DIMENSION
CHUNKING
TOP_K
INDEX_CONFIG
```

------

# 十、阶段8：小规模检索链验证

使用DEV做受控验证：

```text
B2检索是否返回正确文本
B3是否返回正确结构路径
M是否返回正确formal sidecar
ID映射是否稳定
无证据幻觉
无Gold泄漏
```

本阶段只验证链路，不比较论文结果。

通过后冻结检索基础设施。

------

# 十一、阶段9：四路径正式实验合同冻结

正式路径：

```text
B1 = no retrieval
B2 = ordinary LightRAG/text retrieval baseline
B3 = structured evidence/path baseline
M  = proposed evidence-constrained LightRAG
```

必须冻结：

- 相同生成模型；
- 相同问题；
- 相同输出schema；
- 相同token上限；
- 相同重复次数；
- 公平的检索预算；
- 各路径可见信息边界；
- 自动评价规则；
- 人工评分rubric；
- 失败处理；
- 统计方法。

不得为M单独使用更强模型或更长输出预算。

------

# 十二、阶段10：FORMAL_TEST正式实验

只有前面全部冻结后执行。

## 使用范围

```text
FORMAL_TEST = 39题
```

不得再调：

```text
模型
prompt
embedding
top-k
检索投影
自动gate
Gold
题目
```

## 执行分工

### Codex

提前创建正式runner、manifest、输出结构和完整性检查，不执行网络。

### 用户

在本机终端执行正式实验。

### GPT

审查：

- 运行完整性；
- 路径公平性；
- 输出数量；
- 调用失败；
- 数据污染；
- 是否满足统计分析条件。

------

# 十三、阶段11：稳定性、人工评分和统计

只有自动gate完整且正式实验输出闭合后允许。

## 内容

- 多次运行稳定性；
- 路径间配对比较；
- cluster-aware统计；
- bootstrap或适当非参数检验；
- 效应量和置信区间；
- 人工评分一致性；
- 错误类型分析。

## 重要规则

```text
question count != independent study count
raw question-level average = descriptive only
primary inference = cluster-aware
RAS_BOUNDARY = secondary external-boundary analysis
```

不得把39道题当作39个独立研究。

------

# 十四、阶段12：论文结果收口

最终允许形成：

- 方法描述；
- 数据集与证据流程；
- 四路径实验设计；
- 自动评价结果；
- 人工评分结果；
- 稳定性；
- 典型案例；
- 错误分析；
- 安全边界；
- 局限性；
- 论文结论。

禁止得出：

```text
可直接自动控制投喂
可生成生产阈值
可替代人工决策
可直接部署养殖设备
```

------

# 十五、长期分工总表

| 角色  | 核心职责                                    | 明确禁止                                  |
| ----- | ------------------------------------------- | ----------------------------------------- |
| 用户  | 设置本机环境、保管Key、本地执行、研究者裁决 | 不手工乱改runner，不把Key写入项目         |
| Codex | 创建代码、静态检查、生成报告和哈希          | 不执行API，不读取密钥，不自动进入下一阶段 |
| GPT   | 设计任务、审查代码和结果、阶段放行          | 不把失败包装成进步，不越过冻结门槛        |

------

# 十六、当前立即执行的下一步

```text
NEXT_TASK =
CODEX_V3_RUNNER_CREATION_AND_STATIC_CHECK_ONLY
```

当前只让Codex创建v3预检runner和本地启动脚本。

Codex完成后：

```text
用户不立即运行
→ 先交给GPT静态审查
→ GPT通过
→ 用户本机运行最多3次预检
```

当前绝对禁止：

```text
直接执行108次
修改R2
使用FORMAL_TEST
选择主模型
构建知识库
选择embedding
运行LightRAG
```