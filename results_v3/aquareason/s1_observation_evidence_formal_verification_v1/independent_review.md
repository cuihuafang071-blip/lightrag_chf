# S1 Observation Evidence 独立软件审查

审查日期：2026-09-06。审查结论：**PASS — bounded executable contract verification**。

本审查由独立上下文中的同模型软件审查者完成；不是外部人类审稿、跨模型评审或独立实验室复现。审查者独立读取实现、测试和历史报告，独立运行既有49项Stage3测试，并核对冻结S1报告与证据导出。未修改实验模块、测试、冻结输入或旧报告，未调用网络/API或新增性能实验。

## 冻结对象

本结论绑定本目录 `artifact_manifest.json` 的 SHA-256：

```text
3604cdfabfcaa195e74f8836f4bd3e6b2ed7f89504ab51665856043dd79878f0
```

最终核对该manifest的13个成员文件，逐文件实测SHA全部匹配，包括 `formal_verification_report.md`、导出器、测试清单、逐case证据、逐trace记录与保护输入身份表。本独立审查文件不属于上述技术manifest，避免自引用。后续修改技术包需重新确认绑定。

## 实际审查与结果

- 独立阅读全文：`aquareason/data.py`、`tools.py`、`evidence.py`、`benchmark.py`、`evaluator.py`，三个限定Stage3测试模块，以及Stage3和Stage4准备/闭环报告；检查S1导出器及Stage8 trace重放函数的调用边界。
- 独立运行三个限定测试模块：**49 tests，0 failure/error，OK**。组成是9个loader、17个golden-vector/tool、18个evidence/benchmark/evaluator、5个pipeline方法。没有将如今包含后续阶段的广泛discover命令当作Stage3分母。
- 独立通过Git读取最早已存Stage3测试快照 `9bfa3a23`，AST计数为26+18+5=49。现有证据不能恢复历史40项清单或证明某9项的确切新增顺序。
- 实测现存历史summary为4994 bytes、SHA `0192781459bda17801577c5f9dd59921809a95fc960fcd1d5609718d355bd77e`；与S1重算summary逐字节一致。Stage3文字报告中的 `531503...` 对应版本未恢复，应继续标注出处限制。
- 独立将8个导出evidence交给现有evaluator复算，与导出的逐项evaluation一致。每case实际为**22个evaluator checks**，总计176个检查布尔值；source-ref roundtrip是额外检查，不能写成23个evaluator checks再加roundtrip。
- 额外直接读取导出ref指向的物理CSV行，核对其timestamp文本：71次引用、46个唯一ref均可回到对应行。这只是所覆盖ref的核对，不是另一个独立数据集或完整独立loader验证。

## 七维覆盖判断

| 维度 | 判断 | 限定分母与依据 |
|---|---|---|
| Source-row trace | PASS | 同8个内部case的ref解析、roundtrip、source binding及sealed列表比较 |
| Source hash | PASS | 同8个case按冻结source projection和canonical规则复算 |
| Evidence hash | PASS | 同8个case全部受保护字段的hash复算；独立审查亦用标准JSON/hashlib核对导出evidence hash |
| Tool recomputation | PASS | 同8个case的工具契约、status/output、本地evaluator与sealed reference比较 |
| QC reconstruction | PASS | 同8个case完整qc_state与derived/expected state比较 |
| Case-window binding | PASS | 同8个case的身份、变量、单位、起止、evidence ID及精确源列表约束 |
| Mutation detection | PASS | 既有8个测试方法/9条定向场景；包含一个方法中的subset与superset两路径 |

8个mutation方法中，越界continuous row和其他pond support row两项直接测试loader拒绝；其余6个方法核对evaluator的指定失败项。不是每个case、字段或攻击类型的穷举变异测试。hidden-gold leakage测试另计入49项总数。

Stage8导出分母为32固定case × B2/B3/B4 × 3 repeats = **288条历史trace记录**。审查确认 `_trace_for_record` 对保存选择调用冻结工具，并要求整个canonical trace相等后才通过。该补充项是既有执行记录重放一致性；不能升级为288个独立样本或288次Stage3独立evaluator验证。此次审查的独立Stage3复算与该历史trace重放分开表述。

## 独立性与非阻断限制

Evaluator不调用被测工具执行函数，具备单独的确定性复算实现；但共享FWIDataset/CanonicalWindow的解析、zero过滤、duplicate/continuity及support处理，并共享canonical/hash helpers。benchmark与evaluator数学逻辑接近，共同概念错误仍可能存在。允许称 separate deterministic recomputation surface，不能称完全独立loader/hash实现、外部金标准或数学形式证明。

`exact_source_set` 实际比较排序JSON列表，保留重复项，属于精确多重集约束。哈希和契约通过只支持当前冻结来源、操作性工具定义下的可核验一致性；不保证测量物理正确、真实传感器故障、生物学阈值、任意篡改检测、跨数据集泛化或traceability的因果性能收益。

历史40项清单缺失与历史文字summary hash差异属于明确披露的provenance限制。当前49项执行结果、8case复算及现存summary再现不依赖恢复上述旧版本，因此不构成本次bounded S1阻断项。保护输入前后身份一致的记录属于技术包，导出器检查范围与报告描述相符；本审查不将Git HEAD单独当作整个工作区身份保证。

审查中指出的22-check计数问题已在最终冻结报告正确表述。最终报告对mutation分母、共享组件、Stage8重放性质及禁止泛化均作了准确限定。**未发现需要修改实验实现、补充模型调用或扩展实验的阻断问题。**

```text
S1_INDEPENDENT_REVIEW = PASS
REVIEW_KIND = SAME_MODEL_SEPARATE_CONTEXT_SOFTWARE_REVIEW
SCOPE = BOUNDED_EXECUTABLE_CONTRACT_VERIFICATION
BLOCKING_FINDINGS = 0
HISTORICAL_PROVENANCE_LIMITATIONS = DISCLOSED_NON_BLOCKING
ADDITIONAL_EXPERIMENT_REQUIRED = NO
STOP_EXPERIMENT_EXPANSION = YES
```

按用户已指定的停止门，S1技术验证与本独立审查均PASS后应停止实验扩展，转入既有论文材料的整理交接；本结论不授权新增实验或扩大科学主张。
