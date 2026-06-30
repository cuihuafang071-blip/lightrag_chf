# v3.1 draft 一致性检查报告

本报告只进行本地文本和结构一致性检查，未运行 API，未运行 dry-run，未运行 full 实验。

## 1. 检查结论

- 总体状态：通过
- 错误数量：0
- 警告数量：0

## 2. 检查项目

| 检查项 | 结果 | 说明 |
|---|---|---|
| TSV 是否能正常读取 | 通过 | 已用 csv.DictReader 读取 draft TSV。 |
| TSV 表头是否与原 v3 完全一致 | 通过 | 字段顺序保持原表头。 |
| triple_id 是否唯一 | 通过 | 72/72 unique |
| source_id 是否存在 | 通过 | 全部非空。 |
| path_id 是否唯一 | 通过 | 10/10 unique |
| supporting_triple_ids 是否都能找到 | 通过 | 全部 supporting IDs 存在。 |
| PV3_003/PV3_005/PV3_006 是否仍为 partial | 通过 | 三者均保持 partial。 |
| P0 条目是否误改 verified=yes | 通过 | P0 条目均保持 needs_review。 |
| 是否删除原始 triple | 通过 | triple ID 集合与行数保持一致。 |
| 是否删除原始 path | 通过 | path ID 集合与数量保持一致。 |
| allowed IDs 所需 ID 格式是否保留 | 通过 | TV3_xxx / PV3_xxx 格式保持。 |
| 禁止类真实参数表达检查 | 通过 | 未发现真实参数类表达；边界声明单独列出。 |

## 3. 禁止类表达检查

本轮检查区分“边界声明”和“真实参数”。包含“不要/不能/不应/不提供/边界/method boundary”等否定或边界语境的句子视为允许的边界声明；具体数值阈值、百分比换水、药物剂量、设备启停设定或自动控制步骤视为真实参数风险。

- 真实参数类表达：0 条
- 边界声明类表达：6 条

### 边界声明类表达示例

- line 22: TV3_021	KV3_NO2_001	亚硝酸盐风险升高	水质指标	建议操作	复测水质并人工复核	干预措施	亚硝酸盐风险提示升高时，可将复测水质、现场检测和人工复核作为谨慎管理建议；该边不提供具体药物剂量、处理阈值或控制指令。	Pending	needs_review	v3.1 draft keep_as_expert_candidate：复测和人工复核属于谨慎管理建议，不是水质机理 verified 边。	expert_candidate	亚硝酸盐风险
- line 36: TV3_035	KV3_AER_001	增氧	干预措施	缓解	低氧风险	风险状态	增氧可作为低氧风险的优先处理方向之一，但解释中不应给出设备启停参数。	A	yes	继承自 v2 verified 条目 T089；重新编号用于 v3。	inherited_v2_verified	增氧后少量试投
- line 41: TV3_040	KV3_AER_002	少量试投反馈	观察结果	用于判断	恢复投喂节奏	投喂策略	少量试投后的摄食、残饵和水质反馈可作为恢复投喂节奏的候选判断信息，但不是固定机理边或生产控制规则。	Pending	needs_review	v3.1 draft keep_as_expert_candidate：少量试投反馈用于候选判断和人工复核，不输出具体投喂比例、恢复时间或自动控制逻辑。	expert_candidate	增氧后少量试投
- line 71: TV3_070	KV3_MULTI_002	模型候选解释	回答边界	不能替代	生产控制指令	评价要求	当前实验生成的是解释和候选建议，不应输出生产控制命令、具体设备参数或剂量。	Pending	needs_review	实验安全边界条目；需人工确认评分用途。	expert_candidate	多因素复合胁迫
- line 86: - 本文件不包含具体阈值、药物剂量、设备参数或生产控制命令。
- line 182: - verification_note：全部由继承自 v2 verified 的条目支持；不涉及过滤设备参数。

## 4. P0 状态检查

| 对象 | 检查结果 |
|---|---|
| `TV3_019` | verified=`needs_review`; source_level=`Pending`; support_type=`needs_literature` |
| `TV3_020` | verified=`needs_review`; source_level=`Pending`; support_type=`needs_literature` |
| `TV3_021` | verified=`needs_review`; source_level=`Pending`; support_type=`expert_candidate` |
| `TV3_022` | verified=`needs_review`; source_level=`Pending`; support_type=`needs_literature` |
| `TV3_023` | verified=`needs_review`; source_level=`Pending`; support_type=`needs_literature` |
| `TV3_024` | verified=`needs_review`; source_level=`Pending`; support_type=`expert_candidate` |
| `TV3_025` | verified=`needs_review`; source_level=`Pending`; support_type=`expert_candidate` |
| `TV3_039` | verified=`needs_review`; source_level=`Pending`; support_type=`needs_literature` |
| `TV3_040` | verified=`needs_review`; source_level=`Pending`; support_type=`expert_candidate` |
| `TV3_041` | verified=`needs_review`; source_level=`Pending`; support_type=`needs_literature` |
| `TV3_048` | verified=`needs_review`; source_level=`Pending`; support_type=`needs_literature` |
| `TV3_049` | verified=`needs_review`; source_level=`Pending`; support_type=`expert_candidate` |
| `TV3_050` | verified=`needs_review`; source_level=`Pending`; support_type=`expert_candidate` |

## 5. 需要人工确认的点

- `TV3_041`、`TV3_019`、`TV3_048` 是否按 candidate upgrade 进入后续 v3.1 正式草案。
- `TV3_025`、`TV3_050` 是否继续留在 triples draft 中，或后续拆到 prompt / scoring method boundary 文档。
- `PV3_003`、`PV3_005`、`PV3_006` 的 updated `missing_edges` 和 `verification_note` 是否满足复测说明需求。

## 6. 错误与警告

- 未发现阻断性错误。

## 7. 下一步

等待人工确认。确认后才进入 v3.1 dry-run；本轮不进入 dry-run，不运行 full 实验。
