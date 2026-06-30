# v3 下一轮知识源核验清单

本清单基于以下 v3 知识源和阶段分析文件整理：

- `aquaculture_triples_v3.tsv`
- `aquaculture_reasoning_paths_v3.md`
- `aquaculture_knowledge_v3_stats.md`
- `v3_knowledge_gap_report.md`
- `results_v3/final_min030_stage_result/v3_stage_experiment_results_analysis_with_retry.md`

本轮关键词：**先核验知识源，再复测，不直接扩实验。**

## 1. 总体状态

v3 知识源当前共有：

| 项目 | 数量 |
|---|---:|
| triples 总数 | 72 |
| `verified=yes` triples | 47 |
| `verified=needs_review` triples | 25 |
| `source_level=Pending` triples | 25 |
| reasoning paths 总数 | 10 |
| `fully_supported=yes` paths | 4 |
| `fully_supported=partial` paths | 6 |

当前 25 条 `needs_review` triples 全部也是 `source_level=Pending`。因此下一轮核验重点可以统一理解为：**先处理 Pending / needs_review triples，再处理依赖这些 triples 的 partial paths。**

## 2. 核验优先级原则

优先级按以下标准划分：

| 优先级 | 含义 | 处理建议 |
|---|---|---|
| P0 | 已在 v3 calibration 小样本或当前写作结论中直接影响解释边界、评分或编号问题 | 复测前优先核验 |
| P1 | 对后续 v3 问题、状态案例或复合场景解释有明显影响 | 完成 P0 后核验 |
| P2 | 方法学、评分或安全边界约束，主要用于 prompt 与人工复核边界 | 可与实验规范文档同步确认 |

核验目标不是把所有条目都强行改成 `verified=yes`。对于证据不足、专家候选或方法学边界条目，可以继续保留 `needs_review`，但需要明确其用途、证据来源和在回答中的表述边界。

## 3. P0：复测前优先核验

### 3.1 亚硝酸盐风险直接证据

关联 path：`PV3_003`  
当前状态：`fully_supported=partial`  
主要风险：QV3_003 依赖该主题；若不核验，模型只能把亚硝酸盐风险表述为候选解释，不能写成 verified 知识。

| triple_id | source_id | support_type | 待核验边 |
|---|---|---|---|
| `TV3_019` | `KV3_NO2_001` | `needs_literature` | 亚硝酸盐风险升高 -[触发]-> 潜在水质毒性风险 |
| `TV3_020` | `KV3_NO2_001` | `needs_literature` | 短期摄食正常 -[不能排除]-> 亚硝酸盐风险 |
| `TV3_021` | `KV3_NO2_001` | `expert_candidate` | 亚硝酸盐风险升高 -[建议操作]-> 复测水质并人工复核 |
| `TV3_022` | `KV3_NO2_001` | `needs_literature` | 亚硝酸盐风险升高 -[限制投喂]-> 立即恢复常规投喂 |
| `TV3_023` | `KV3_NO2_002` | `needs_literature` | 亚硝酸盐风险与氨氮轻度升高并存 -[风险关联]-> 氮循环压力 |
| `TV3_024` | `KV3_NO2_002` | `expert_candidate` | 亚硝酸盐风险升高且摄食略降 -[建议操作]-> 保守评估投喂 |
| `TV3_025` | `KV3_NO2_002` | `expert_candidate` | 亚硝酸盐直接证据不足 -[要求说明]-> 证据边界 |

核验动作：

- 查找亚硝酸盐风险、鱼类摄食行为和投喂安全边界相关文献。
- 区分“水质毒性风险”与“投喂策略建议”两类证据。
- 判断 `TV3_019`、`TV3_020`、`TV3_022`、`TV3_023` 是否可由文献支持。
- 判断 `TV3_021`、`TV3_024`、`TV3_025` 是否更适合作为专家候选或实验边界条目，而不是 verified 机理边。

复测前判定标准：

- 若直接文献证据充分，可将对应条目升级为 `verified=yes`，并补充来源说明。
- 若证据仍不足，应继续保留 `needs_review`，但在 path 和 prompt 中明确“候选解释 / 需复核”。
- 不应输出具体药物剂量、处理阈值、换水比例或生产控制命令。

### 3.2 增氧后少量试投与耗氧 missing edge

关联 path：`PV3_005`  
当前状态：`fully_supported=partial`  
主要风险：QV3_005 是当前 min030 阶段重点样本；`TV3_041` 是补足 v2 missing edge 的关键条目，同时该样本曾暴露 evidence ID 越界问题。

| triple_id | source_id | support_type | 待核验边 |
|---|---|---|---|
| `TV3_039` | `KV3_AER_002` | `needs_literature` | 增氧后初步缓解 -[不能单独支持]-> 立即恢复正常投喂 |
| `TV3_040` | `KV3_AER_002` | `expert_candidate` | 少量试投反馈 -[用于判断]-> 恢复投喂节奏 |
| `TV3_041` | `KV3_AER_002` | `needs_literature` | 投喂后饲料残留分解 -[加重]-> 耗氧压力 |

核验动作：

- 优先核验 `TV3_041`，因为它直接对应原 v2 path 中暴露的 missing edge。
- 查找投喂后残饵分解、有机负荷、耗氧压力之间的水质机制证据。
- 核验“增氧后初步缓解不能直接支持立即恢复正常投喂”是否有经验规范或文献支持。
- 明确 `TV3_040` 是否应保持专家候选，而不是 verified 机理边。

复测前判定标准：

- `TV3_041` 若有直接支持，可优先升级或补充文献说明。
- 若 `TV3_039`、`TV3_040` 仍保持 `needs_review`，复测时必须继续要求模型输出 partial support 和人工复核边界。
- QV3_005 复测仍需检查 allowed IDs、`TV3_041` needs_review 表达和是否再次出现未 allowed 编号。

### 3.3 pH-温度-氨氮交互与复合风险

关联 path：`PV3_006`  
当前状态：`fully_supported=partial`  
主要风险：单边基础证据较多，但三因素交互强度和投喂恢复节奏仍为待核验边。

| triple_id | source_id | support_type | 待核验边 |
|---|---|---|---|
| `TV3_048` | `KV3_PH_TEMP_003` | `needs_literature` | pH 偏高且温度偏高且氨氮升高 -[风险关联]-> 复合水质胁迫 |
| `TV3_050` | `KV3_PH_TEMP_003` | `expert_candidate` | pH-温度-氨氮交互解释 -[要求说明]-> 直接证据与间接证据差异 |

相关跨主题条目：

| triple_id | topic | support_type | 待核验边 |
|---|---|---|---|
| `TV3_049` | 多因素复合胁迫 | `expert_candidate` | 复合水质胁迫 -[限制投喂]-> 一次性加量或恢复原量 |

核验动作：

- 区分 pH、温度、氨氮单因素已验证边与三因素交互边。
- 查找非离子氨、温度、pH 与养殖鱼类胁迫相关文献。
- 判断 `TV3_048` 是否可升级为 verified，或只能保留为 candidate。
- 判断 `TV3_049` 是否更适合作为安全边界/专家候选，而非机理 verified。

复测前判定标准：

- `PV3_006` 若仍为 partial，复测回答必须说明“单边证据较强，复合交互直接证据仍需核验”。
- 不得将三因素交互写成已充分验证的强机制。

## 4. P1：第二批核验

### 4.1 低温摄食下降与恢复投喂边界

关联 path：`PV3_004`  
当前状态：`fully_supported=partial`  
主要风险：低温基础机制已有 verified 支持，但恢复投喂节奏和残饵增加边仍是候选。

| triple_id | source_id | support_type | 待核验边 |
|---|---|---|---|
| `TV3_031` | `KV3_TEMP_LOW_002` | `expert_candidate` | 低温摄食下降并有少量残饵 -[建议操作]-> 逐步恢复投喂 |
| `TV3_032` | `KV3_TEMP_LOW_002` | `expert_candidate` | 低温摄食下降并有少量残饵 -[建议操作]-> 观察摄食和残饵变化 |
| `TV3_033` | `KV3_TEMP_LOW_002` | `needs_literature` | 立即恢复原投喂量 -[风险关联]-> 残饵增加 |
| `TV3_034` | `KV3_TEMP_LOW_002` | `expert_candidate` | 低温投喂调整 -[要求说明]-> 候选建议边界 |

核验动作：

- 查找低温、摄食下降、饲料利用率和残饵风险相关文献。
- 优先核验 `TV3_033`，因为它是“立即恢复原投喂量 -> 残饵增加”的直接风险边。
- 明确 `TV3_031`、`TV3_032` 是可验证建议，还是只能作为专家候选操作边。

复测前判定标准：

- 若恢复节奏边仍为 `needs_review`，复测回答应继续使用“候选建议”“需观察反馈”“人工复核”表述。
- 不输出具体投喂比例、恢复天数或自动控制阈值。

### 4.2 多因素复合胁迫与证据边界

关联 path：`PV3_009`  
当前状态：`fully_supported=partial`  
主要风险：服务于多个后续 v3 问题和状态案例；直接证据与间接组合证据容易被混写。

| triple_id | source_id | support_type | 待核验边 |
|---|---|---|---|
| `TV3_065` | `KV3_MULTI_001` | `expert_candidate` | 多因素轻度异常 -[建议操作]-> 保守投喂和增加观察 |
| `TV3_066` | `KV3_MULTI_001` | `expert_candidate` | 多因素复合胁迫 -[要求说明]-> 证据边界 |
| `TV3_067` | `KV3_MULTI_001` | `needs_literature` | 摄食积极 -[不能单独排除]-> 复合水质风险 |
| `TV3_068` | `KV3_MULTI_001` | `expert_candidate` | 摄食略降 -[提示]-> 需要排查水质和环境原因 |
| `TV3_069` | `KV3_MULTI_002` | `expert_candidate` | 人工巡检和现场检测 -[用于确认]-> 模型候选解释 |
| `TV3_070` | `KV3_MULTI_002` | `expert_candidate` | 模型候选解释 -[不能替代]-> 生产控制指令 |

核验动作：

- 区分可查文献支持的生理/水质风险边与实验安全边界条目。
- 优先核验 `TV3_067`，因为它涉及“摄食积极不能排除复合风险”的直接解释。
- 对 `TV3_069`、`TV3_070` 做人工确认即可，不应升级为生产机理知识。

复测前判定标准：

- `PV3_009` 可以继续作为候选解释和边界约束路径。
- 复测回答必须区分直接证据、间接组合证据和人工复核。
- 不把多因素复合胁迫路径写成完整 verified 生产规则。

## 5. P2：方法学与评分边界确认

### 5.1 证据追溯与直接/间接证据区分

关联 path：`PV3_010`  
当前状态：`fully_supported=partial`  
主要风险：该路径不是水质机理路径，而是 evidence-constrained 和人工评分边界约束。

| triple_id | source_id | support_type | 待确认边 |
|---|---|---|---|
| `TV3_071` | `KV3_TRACE_001` | `expert_candidate` | 没有可追溯证据 -[要求说明]-> 当前结构化证据不足 |
| `TV3_072` | `KV3_TRACE_001` | `expert_candidate` | 间接证据 -[不能写成]-> 直接证据 |

核验动作：

- 人工确认这些条目是否继续放在 triples 中，还是拆到评分规则或 prompt 约束文档。
- 若保留在 triples 中，应明确 `topic=证据追溯`，并禁止将其写成水质机理结论。

复测前判定标准：

- 可继续保留为 `needs_review` 或标记为方法学约束。
- 不应作为生产知识或水质机理 evidence 使用。

## 6. partial paths 核验清单

| path_id | topic | supporting needs_review IDs | missing_edges / 核验重点 | 优先级 |
|---|---|---|---|---|
| `PV3_003` | 亚硝酸盐风险 | `TV3_019`-`TV3_025` | 所有亚硝酸盐相关边均为新增 needs_review；缺少已文献核验的亚硝酸盐-摄食行为-投喂安全直接证据 | P0 |
| `PV3_005` | 增氧后少量试投 | `TV3_039`-`TV3_041` | 投喂后饲料残留分解加重耗氧压力为 v2 missing edge 的补充，仍需核验 | P0 |
| `PV3_006` | pH-温度-氨氮交互 | `TV3_048`, `TV3_049`, `TV3_050` | 三因素交互强度、对投喂恢复节奏的直接影响仍为 needs_review | P0 |
| `PV3_004` | 低温与摄食下降 | `TV3_031`-`TV3_034` | 低温基础机制 verified，但恢复节奏和残饵增加边仍需核验 | P1 |
| `PV3_009` | 多因素复合胁迫 | `TV3_065`-`TV3_070` | 复合胁迫与具体投喂恢复节奏之间缺少 verified 直接边 | P1 |
| `PV3_010` | 证据追溯 | `TV3_066`, `TV3_070`-`TV3_072` | 方法学和评分边界约束，不是水质机理 verified 路径 | P2 |

## 7. Pending source 汇总

所有 `source_level=Pending` 条目如下。下一轮核验时建议先按 P0/P1/P2 分组处理，而不是按编号顺序机械处理。

| priority | IDs | topic | 建议处理方式 |
|---|---|---|---|
| P0 | `TV3_019`-`TV3_025` | 亚硝酸盐风险 | 文献核验为主，专家确认边界为辅 |
| P0 | `TV3_039`-`TV3_041` | 增氧后少量试投 | 优先核验 `TV3_041` missing edge |
| P0 | `TV3_048`, `TV3_050` | pH-温度-氨氮交互 | 区分单边证据和复合交互证据 |
| P0 | `TV3_049` | 多因素复合胁迫 | 作为 pH-温度-氨氮交互的投喂边界一并核验 |
| P1 | `TV3_031`-`TV3_034` | 低温与摄食下降 | 核验恢复投喂节奏和残饵增加边 |
| P1 | `TV3_065`-`TV3_070` | 多因素复合胁迫 | 专家核验候选解释与安全边界 |
| P2 | `TV3_071`-`TV3_072` | 证据追溯 | 人工确认评分/prompt 约束用途 |

## 8. 复测前完成标准

进入下一轮复测前，建议至少完成以下检查：

- [ ] P0 triples 已逐条确认文献证据、专家候选或方法学边界属性。
- [ ] P0 partial paths 的 `missing_edges` 已根据核验结果更新或确认保留。
- [ ] `PV3_003` 是否仍为 `partial` 已明确；若仍为 `partial`，复测 prompt 必须要求说明亚硝酸盐证据边界。
- [ ] `PV3_005` 中 `TV3_041` 的状态已确认；复测 QV3_005 时仍需检查 `TV3_041` 的 needs_review 表达。
- [ ] `PV3_006` 中三因素交互与单边证据差异已写清楚。
- [ ] `PV3_009` 和 `PV3_010` 是否作为方法学/评分边界路径保留已确认。
- [ ] 不新增具体阈值、药物剂量、换水比例、设备参数或自动控制逻辑。
- [ ] 不将 `needs_review` 或 `partial` 强行写成 verified/complete support。

## 9. 下一轮复测建议

完成 P0 核验并更新知识源后，再进行小样本复测。建议顺序为：

1. 先做知识源一致性检查：triples、paths、supporting IDs、source IDs、verification notes 是否一致。
2. 再做 dry-run：只检查检索、allowed IDs、partial/missing_edges 是否进入 prompt。
3. 再做 limit=5 小样本复测：优先复查 QV3_003、QV3_004、QV3_005。
4. 继续保留 `--retry-on-invalid-ids` 为显式可选后处理配置。
5. 暂时不直接扩展 full 实验，不把小样本结果外推为生产自动控制能力。

## 10. 不应在下一轮做的事

- 不在完成知识源核验前直接扩大样本。
- 不把 `needs_review` triples 当作已验证事实。
- 不把 `partial` paths 当作完整证据链。
- 不把方法学边界条目写成水质机理知识。
- 不输出具体控制阈值、剂量、换水比例、设备启停参数或自动控制逻辑。
- 不把 retry 机制的合成测试结果夸大为大量真实样本验证。
