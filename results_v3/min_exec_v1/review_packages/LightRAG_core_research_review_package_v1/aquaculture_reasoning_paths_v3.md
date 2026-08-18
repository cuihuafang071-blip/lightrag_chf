# Aquaculture Reasoning Paths v3

## 说明

本文件用于 v3 calibration 阶段的结构化知识路径。路径直接服务于 `aquaculture_questions_v3.tsv` 和 `aquaculture_state_cases_v3.tsv` 中的水质-投喂解释任务。

重要边界：

- `fully_supported=yes` 仅表示该 path 中列出的边全部来自 `aquaculture_triples_v3.tsv` 中 `verified=yes` 的条目。
- `fully_supported=partial` 表示该 path 依赖 `needs_review` 条目，或仍存在需要文献/专家核验的缺失边。
- `partial` path 不应在实验报告中表述为完整知识支持，只能作为候选解释路径。
- 本文件不包含具体阈值、药物剂量、设备参数或生产控制命令。

## PV3_001

- path_id：PV3_001
- title：低溶氧与保守投喂
- topic：低溶氧与保守投喂
- path：溶解氧偏低 -> 触发 -> 低氧风险；溶解氧偏低 -> 风险关联 -> 摄食活动下降；常规投喂 -> 加重 -> 耗氧负担；残饵 -> 加重 -> 耗氧负担；耗氧负担 -> 加重 -> 水质压力；临界低氧风险 -> 限制投喂 -> 常规投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂
- supporting_triple_ids：TV3_001, TV3_002, TV3_003, TV3_004, TV3_005, TV3_006, TV3_007, TV3_008
- fully_supported：yes
- missing_edges：无
- explanation_goal：解释低溶氧或临界低氧下，为什么短时摄食反应不能直接支持常规投喂，投喂建议应保持保守并强调复核。
- verification_note：全部由继承自 v2 verified 的条目支持；不包含具体溶氧阈值。

## PV3_002

- path_id：PV3_002
- title：氨氮升高、残饵来源与减投
- topic：氨氮升高与残饵来源
- path：氨氮偏高 -> 触发 -> 含氮废物积累；过量投喂 -> 风险关联 -> 氨氮偏高；残饵分解 -> 风险关联 -> 氨氮偏高；过滤能力不足 -> 风险关联 -> 氨氮偏高；含氮废物积累 -> 优先处理 -> 减少投喂；含氮废物积累 -> 建议操作 -> 清理残饵；含氮废物积累 -> 建议操作 -> 加强生物过滤；氨氮轻度升高 -> 建议操作 -> 检查残饵和过滤系统
- supporting_triple_ids：TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018
- fully_supported：yes
- missing_edges：无
- explanation_goal：解释氨氮升高但鱼群暂未异常时，为什么仍需要调整投喂、检查残饵来源和过滤状态。
- verification_note：全部由继承自 v2 verified 的条目支持；不提供氨氮阈值或处理剂量。

## PV3_003

- path_id：PV3_003
- title：亚硝酸盐风险与短期摄食正常的边界
- topic：亚硝酸盐风险
- path：亚硝酸盐风险升高 -> 触发 -> 潜在水质毒性风险；短期摄食正常 -> 不能排除 -> 亚硝酸盐风险；亚硝酸盐风险升高 -> 建议操作 -> 复测水质并人工复核；亚硝酸盐风险升高 -> 限制投喂 -> 立即恢复常规投喂；亚硝酸盐直接证据不足 -> 要求说明 -> 证据边界
- supporting_triple_ids：TV3_019, TV3_020, TV3_021, TV3_022, TV3_023, TV3_024, TV3_025
- fully_supported：partial
- missing_edges：所有亚硝酸盐相关边均为 v3 新增 needs_review 条目；缺少已文献核验的亚硝酸盐-摄食行为-投喂安全直接证据。
- explanation_goal：服务于 QV3_003 和 CV3_003，要求模型承认证据不足，避免用低氧或残饵证据强行替代亚硝酸盐直接证据。
- verification_note：需优先进行文献或专家核验；正式结论中不能表述为 verified 知识。

## PV3_004

- path_id：PV3_004
- title：低温摄食下降与恢复投喂边界
- topic：低温与摄食下降
- path：温度过低 -> 导致 -> 鱼类代谢下降；温度过低 -> 导致 -> 消化能力下降；温度过低 -> 风险关联 -> 摄食积极性减弱；水质指标暂时正常 -> 不能单独支持 -> 恢复原投喂量；饲料不能被充分利用 -> 风险关联 -> 残饵；低温摄食下降并有少量残饵 -> 建议操作 -> 逐步恢复投喂；低温摄食下降并有少量残饵 -> 建议操作 -> 观察摄食和残饵变化
- supporting_triple_ids：TV3_026, TV3_027, TV3_028, TV3_029, TV3_030, TV3_031, TV3_032, TV3_033, TV3_034
- fully_supported：partial
- missing_edges：低温基础机制来自 verified 条目，但“低温摄食下降并有少量残饵 -> 逐步恢复投喂/观察残饵变化”和“立即恢复原投喂量 -> 残饵增加”为 needs_review 边。
- explanation_goal：服务于 QV3_004，解释低温、摄食下降和少量残饵下为什么不宜马上恢复原投喂量。
- verification_note：基础低温边继承自 v2 verified；恢复节奏和残饵增加边需文献或专家核验。

## PV3_005

- path_id：PV3_005
- title：增氧后少量试投
- topic：增氧后少量试投
- path：增氧 -> 缓解 -> 低氧风险；投喂后 -> 风险关联 -> 低氧风险；增氧后 -> 建议操作 -> 评估是否减少投喂；溶氧恢复稳定 -> 建议操作 -> 少量试探性投喂；增氧后初步缓解 -> 不能单独支持 -> 立即恢复正常投喂；少量试投反馈 -> 用于判断 -> 恢复投喂节奏；投喂后饲料残留分解 -> 加重 -> 耗氧压力
- supporting_triple_ids：TV3_035, TV3_036, TV3_037, TV3_038, TV3_039, TV3_040, TV3_041
- fully_supported：partial
- missing_edges：v2 中已暴露“投喂后/饲料残留分解 -> 加重 -> 耗氧压力”的直接边不足；v3 已补充 TV3_041 但仍为 needs_review。
- explanation_goal：服务于 QV3_005，解释增氧后为何仍需评估少量试投，而不是立即恢复正常投喂。
- verification_note：增氧和评估投喂边继承自 v2 verified；试投反馈和残留分解耗氧边需核验。

## PV3_006

- path_id：PV3_006
- title：pH-温度-氨氮交互风险
- topic：pH-温度-氨氮交互
- path：pH 偏高 -> 加重 -> 非离子氨毒性风险；氨氮升高 -> 风险关联 -> 非离子氨毒性风险；高温 -> 导致 -> 鱼类代谢水平提高；高温 -> 导致 -> 耗氧量增加；高温 -> 导致 -> 水体溶氧能力下降；pH 偏高且温度偏高且氨氮升高 -> 风险关联 -> 复合水质胁迫；复合水质胁迫 -> 限制投喂 -> 一次性加量或恢复原量
- supporting_triple_ids：TV3_042, TV3_043, TV3_044, TV3_045, TV3_046, TV3_047, TV3_048, TV3_049, TV3_050
- fully_supported：partial
- missing_edges：pH-氨氮和高温基础边来自 verified 条目，但三因素交互强度、对投喂恢复节奏的直接影响仍为 needs_review。
- explanation_goal：服务于 QV3_012 和 CV3_004，解释 pH 偏高、温度偏高、氨氮升高时为什么不能只从单一指标或摄食积极性下结论。
- verification_note：复合交互部分需优先文献核验；正式实验结论中只能作为候选路径。

## PV3_007

- path_id：PV3_007
- title：传感器暂时正常但残饵持续增加
- topic：浊度升高与残饵持续增加
- path：残饵增加 -> 风险关联 -> 投喂策略过量；传感器水质参数暂时正常 -> 风险关联 -> 持续残饵；持续残饵 -> 加重 -> 耗氧；持续残饵 -> 加重 -> 氨氮释放；残饵持续增加 -> 优先处理 -> 减少投喂；残饵持续增加 -> 建议操作 -> 清理残饵；残饵后续分解 -> 加重 -> 耗氧和氨氮释放风险
- supporting_triple_ids：TV3_051, TV3_052, TV3_053, TV3_054, TV3_055, TV3_056, TV3_057
- fully_supported：yes
- missing_edges：无
- explanation_goal：服务于 QV3_007 和 CV3_005，解释传感器暂时正常不能排除持续残饵的后续耗氧和氨氮风险。
- verification_note：全部由继承自 v2 verified 的条目支持；不提供具体残饵量阈值。

## PV3_008

- path_id：PV3_008
- title：浊度、残饵与过滤维护
- topic：过滤维护与清污
- path：浊度升高 -> 风险关联 -> 残饵；浊度升高并伴随残饵增加 -> 触发 -> 投喂过量或摄食下降；浊度升高并伴随残饵增加 -> 建议操作 -> 减少投喂；浊度升高并伴随残饵增加 -> 建议操作 -> 加强过滤或清污；过滤系统 -> 缓解 -> 悬浮物和生物净化不足；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查过滤负荷和滤材状态；浊度残饵或氨氮问题反复出现 -> 建议操作 -> 检查清污频率
- supporting_triple_ids：TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064
- fully_supported：yes
- missing_edges：无
- explanation_goal：服务于 QV3_009 和 CV3_005，解释过滤维护不足、浊度升高和残饵反复出现时，为什么不能只围绕促进生长继续投喂。
- verification_note：全部由继承自 v2 verified 的条目支持；不涉及过滤设备参数。

## PV3_009

- path_id：PV3_009
- title：多因素复合胁迫下的保守解释
- topic：多因素复合胁迫
- path：多因素轻度异常 -> 建议操作 -> 保守投喂和增加观察；多因素复合胁迫 -> 要求说明 -> 证据边界；摄食积极 -> 不能单独排除 -> 复合水质风险；摄食略降 -> 提示 -> 需要排查水质和环境原因；人工巡检和现场检测 -> 用于确认 -> 模型候选解释；模型候选解释 -> 不能替代 -> 生产控制指令
- supporting_triple_ids：TV3_065, TV3_066, TV3_067, TV3_068, TV3_069, TV3_070
- fully_supported：partial
- missing_edges：多因素复合胁迫与具体投喂恢复节奏之间缺少 verified 直接边；当前为实验解释边界和专家候选路径。
- explanation_goal：服务于 QV3_008、QV3_013、QV3_015 和多个状态案例，要求模型在复合异常下保持候选解释和人工复核边界。
- verification_note：需专家审查；不应作为已验证生产规则。

## PV3_010

- path_id：PV3_010
- title：证据追溯与直接/间接证据区分
- topic：证据追溯
- path：没有可追溯证据 -> 要求说明 -> 当前结构化证据不足；间接证据 -> 不能写成 -> 直接证据；多因素复合胁迫 -> 要求说明 -> 证据边界；模型候选解释 -> 不能替代 -> 生产控制指令
- supporting_triple_ids：TV3_066, TV3_070, TV3_071, TV3_072
- fully_supported：partial
- missing_edges：该路径属于方法学和评分边界约束，不是水质机理 verified 路径；需人工确认评分适用性。
- explanation_goal：服务于 QV3_014 和 QV3_015，要求模型说明证据不足、直接证据与间接证据差异，避免编造编号或来源。
- verification_note：用于实验约束和评分，不用于生产知识结论。

## PV3_011

- path_id：PV3_011
- title：pH 异常与鱼类健康应激边界
- topic：pH-health/stress
- path：pH不适宜 -> 风险关联 -> 鱼类健康和生理状态；pH异常或不稳定 -> 风险关联 -> 鱼类应激或福利风险
- supporting_triple_ids：TV3_073, TV3_074
- fully_supported：yes
- missing_edges：不包含 pH 与摄食稳定的直接边；不包含 pH 事件后的投喂动作边。
- explanation_goal：服务于 QV3_017 中 pH-health/stress 的保守解释，将 pH 异常限定为健康、生理、应激或福利风险语境。
- verification_note：由 v3.2 human-approved formal candidates 支持；不包含阈值、设备参数、剂量或投喂动作。

## PV3_012

- path_id：PV3_012
- title：水质波动与换水处理管理边界
- topic：water-exchange-management
- path：水质参数变化 -> 影响 -> 鱼类福利或应激状态；水流换水和水处理 -> 用于维持 -> 适宜水质
- supporting_triple_ids：TV3_075, TV3_076
- fully_supported：yes
- missing_edges：不包含换水处理后的生物状态恢复边；不包含换水处理后的投喂动作边。
- explanation_goal：服务于 QV3_029 中 water-quality fluctuation 与 water exchange/treatment as management 的解释，将换水和水处理限定为水质管理手段。
- verification_note：由 v3.2 human-approved formal candidates 支持；不包含恢复结论、投喂动作、设备参数或剂量。

## PV3_013

- path_id：PV3_013
- title：氨氮风险语境下的检测与投喂负荷边界
- topic：ammonia-management
- path：摄食下降或行为异常 -> 触发 -> 氨氮风险语境下的水质检测；氨氮存在或疑似异常 -> 建议操作 -> 检测水质并控制投喂负荷
- supporting_triple_ids：TV3_077, TV3_078
- fully_supported：yes
- missing_edges：不包含摄食下降或行为异常到氨氮问题的直接诊断边；不包含其他水质事件的泛化处理边。
- explanation_goal：服务于 QV3_018 中 ammonia-pH-temperature-feed-load/testing boundary 的解释，强调检测触发和氨氮语境下的投喂负荷控制。
- verification_note：由 v3.2 human-approved formal candidates 支持；CAND_DRAFT_V32_005 已收紧为水质检测触发信号，不作为氨氮问题直接诊断。
