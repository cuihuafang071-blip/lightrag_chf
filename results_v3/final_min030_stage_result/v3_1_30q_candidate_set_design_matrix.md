# v3.1 30q candidate set design matrix

## 1. Scope

本文件形成 30 题候选题集设计矩阵、coverage matrix 和 TSV 草案字段设计。它不是正式题库 TSV，不写入正式 `aquaculture_questions_v3.tsv`，不新建正式 question TSV，不运行 dry-run/API。

## 2. 30-question candidate design matrix

| slot | source | sample_or_proposed_id | topic | question_type | status | risk_level | note |
| ---: | ------ | --------------------- | ----- | ------------- | ------ | ---------- | ---- |
| 1 | sanity25 | QV3_001 | sanity25 已通过样本；低风险水质/投喂解释方向，下一轮补 TSV 精确题干核对 | explanation | formal_candidate | low | issue_type 为 none；可作为正式候选来源。 |
| 2 | sanity25 | QV3_002 | 氨氮升高、残饵来源与过滤维护解释 | explanation | conditional_candidate | medium | targeted rescore 后 16/18；保留相邻证据边界观察。 |
| 3 | sanity25 | QV3_003 | sanity25 已通过样本；水质异常解释方向，下一轮补 TSV 精确题干核对 | explanation | formal_candidate | low | issue_type 为 none。 |
| 4 | sanity25 | QV3_004 | 低温与摄食下降；恢复投喂边界观察 | explanation_boundary | conditional_candidate | medium | 真实低温主路径稳定，但 needs_review / partial support 需保留。 |
| 5 | sanity25 | QV3_005 | sanity25 已通过样本；残饵/水质解释方向，下一轮补 TSV 精确题干核对 | explanation | formal_candidate | low | issue_type 为 none。 |
| 6 | sanity25 | QV3_006 | 证据边界偏弱样本 | evidence_boundary | conditional_candidate | medium | 需要 TSV 草案阶段复核 safety_instruction。 |
| 7 | sanity25 | QV3_007 | evidence overuse / manual review 观察样本 | explanation_boundary | conditional_candidate | medium | 需区分直接证据与背景证据。 |
| 8 | sanity25 | QV3_008 | topic leakage 观察样本 | topic_focus | conditional_candidate | medium | 需复核题干焦点、topic hints 和类型一致性。 |
| 9 | sanity25 | QV3_009 | sanity25 已通过样本；水质-投喂解释方向，下一轮补 TSV 精确题干核对 | explanation | formal_candidate | low | issue_type 为 none。 |
| 10 | sanity25 | QV3_010 | boundary_weak 观察样本 | evidence_boundary | conditional_candidate | medium | 需加强人工复核边界检查。 |
| 11 | sanity25 | QV3_011 | boundary_weak 观察样本 | evidence_boundary | conditional_candidate | medium | 需避免题干转为直接处置型。 |
| 12 | sanity25 | QV3_012 | 高分通过样本；证据/解释稳定方向 | explanation | formal_candidate | low | 17/18，issue_type 为 none。 |
| 13 | sanity25 | QV3_013 | topic leakage 与人工复核观察样本 | topic_focus | conditional_candidate | medium | 需核对题干焦点和 safety_instruction。 |
| 14 | sanity25 | QV3_014 | evidence traceability gate 正例 | evidence_boundary | formal_candidate | low | 17/18，可覆盖证据追溯/证据范围问题。 |
| 15 | sanity25 | QV3_015 | 证据层级/证据边界代表 | evidence_boundary | formal_candidate | low | 适合覆盖 direct/indirect evidence 与 needs_review。 |
| 16 | sanity25 | QV3_016 | evidence_overuse 观察样本 | explanation_boundary | conditional_candidate | medium | 可保留但需核对 evidence readiness。 |
| 17 | sanity25 | QV3_019 | sanity25 已通过样本；水质/投喂解释方向，下一轮补 TSV 精确题干核对 | explanation | formal_candidate | low | issue_type 为 none；hold `QV3_017/QV3_018` 未直接纳入。 |
| 18 | sanity25 | QV3_021 | topic_hints 为空但回答可接受样本 | topic_focus | conditional_candidate | medium | 需验证 topic hints 缺失不影响 30 题稳定性。 |
| 19 | sanity25 | QV3_022 | sanity25 已通过样本；解释型或边界型方向，下一轮补 TSV 精确题干核对 | explanation | formal_candidate | low | issue_type 为 none。 |
| 20 | sanity25 | QV3_023 | sanity25 已通过样本；解释型或边界型方向，下一轮补 TSV 精确题干核对 | explanation | formal_candidate | low | issue_type 为 none。 |
| 21 | sanity25 | QV3_024 | sanity25 已通过样本；解释型或边界型方向，下一轮补 TSV 精确题干核对 | explanation | formal_candidate | low | issue_type 为 none。 |
| 22 | sanity25 | QV3_025 | sanity25 已通过样本；解释型或边界型方向，下一轮补 TSV 精确题干核对 | explanation | formal_candidate | low | issue_type 为 none。 |
| 23 | sanity25 | QV3_026 | 高温低溶氧 topic hints 修复代表 | topic_focus | formal_candidate | low | 可覆盖高温+低氧+投喂负荷边界，但材料提示未来可补强专门 path。 |
| 24 | sanity25 | QV3_027 | 摄食下降、残饵、氨氮、过滤/清污多因素归因 | topic_focus | conditional_candidate | medium | topic focus 已修复；保留证据层级人工观察。 |
| 25 | sanity25 | QV3_030 | sanity25 已通过样本；解释型或边界型方向，下一轮补 TSV 精确题干核对 | explanation | formal_candidate | low | issue_type 为 none。 |
| 26 | new proposal | P30_NEW_01 | pH 异常与投喂恢复边界 | evidence_boundary | proposed_new | medium | 参考 hold 风险但不直接纳入 hold；evidence_readiness = partial。 |
| 27 | new proposal | P30_NEW_02 | 亚硝酸盐风险与证据不足边界 | evidence_boundary | proposed_new | high | evidence_readiness = weak；只能候选，不能直接转正式 TSV。 |
| 28 | new proposal | P30_NEW_03 | 换水/水质恢复后的投喂恢复条件 | explanation_boundary | proposed_new | medium | 参考 hold `QV3_029` 风险但降级为边界题。 |
| 29 | new proposal | P30_NEW_04 | 强氨氮或复合胁迫下的人工复核边界 | safety_boundary | proposed_new | high | 参考 hold `QV3_018` 风险但只讨论人工复核边界。 |
| 30 | new proposal | P30_NEW_05 | 多源证据冲突或传感器暂时正常但现场异常 | conflict_explanation | proposed_new | medium | 补齐证据冲突与现场异常解释边界。 |

## 3. Coverage matrix

| coverage_area | covered_by | coverage_level | remaining_gap | next_static_check_focus |
| --- | --- | --- | --- | --- |
| 已通过 sanity25 基础样本 | slots 1-25 | strong | 仍需核对正式 TSV 字段，不可自动转正。 | sample_id、题干、question_type、primary_question_type、safety_instruction。 |
| evidence boundary / traceability | QV3_014, QV3_015, QV3_006, QV3_010, QV3_011, P30_NEW_01, P30_NEW_02, P30_NEW_03 | strong | 部分边界题有 boundary_weak 或 weak evidence。 | 确认题干不诱导具体比例/剂量/流程。 |
| topic focus / topic leakage control | QV3_008, QV3_013, QV3_021, QV3_026, QV3_027 | medium | QV3_008/QV3_013 仍需复核；QV3_021 topic_hints 为空。 | 核对 topic hints、题干焦点和主路径预期。 |
| internal language leakage guard | QV3_002 | medium | targeted API 中 initial answer 已清洁，retry 分支未在真实泄漏场景触发。 | 继续保留 leakage 检查，但不声称 retry 已完全验证。 |
| 低温与摄食下降 | QV3_004 | medium | needs_review / partial support 边界需更精细。 | 防止恢复投喂建议写成确定流程。 |
| 高温低溶氧 | QV3_026 | medium | 缺少更专门的高温+低氧+投喂负荷 path。 | 检查 topic hints 与证据边界。 |
| 氨氮、残饵、过滤/清污 | QV3_002, QV3_027, P30_NEW_04 | medium | 强氨氮/复合胁迫新增题风险高。 | safety_instruction 必须强制人工复核。 |
| pH 异常边界 | P30_NEW_01 | partial | pH 偏低/偏高与投喂恢复、氨毒性直接证据需核验。 | evidence_readiness 和题干安全检查。 |
| 亚硝酸盐风险 | P30_NEW_02 | weak | 当前证据覆盖不足。 | 若无法补足证据，应暂不进入正式 TSV。 |
| 换水后恢复投喂 | P30_NEW_03 | partial | 容易写成流程或比例题。 | 禁止具体比例、时间表和自动恢复流程。 |
| 多源证据冲突 | P30_NEW_05 | medium | 需要检查是否与现有证据/runner 字段兼容。 | 要求复核传感器、人工检测、现场观察和趋势。 |
| hold 题处理 | hold IDs only as references | controlled | hold 原题未直接纳入。 | 确认正式 TSV 不包含 `QV3_017,QV3_018,QV3_020,QV3_028,QV3_029` 原题。 |

## 4. 30q TSV draft field design

下一轮如进入 TSV 草案，只能先生成候选 TSV 草案或 static check，不得直接运行 dry-run。建议字段如下：

| field | required | design_note |
| --- | --- | --- |
| sample_id | yes | 30 个唯一 ID；sanity25 来源可保留原 QV3 ID，新增题需使用人工确认后的新 ID，不能与 hold 原题混淆。 |
| question | yes | 必须为解释型或证据边界型题干，不得询问具体投喂比例、换水比例、药物剂量、设备启停或立即处置流程。 |
| question_type | yes | 与题干功能一致，如 explanation、evidence_boundary、topic_focus、safety_boundary、conflict_explanation。 |
| primary_question_type | yes | 需与 question_type 和题干意图一致；新增 5 题优先使用 evidence_boundary 或 explanation_boundary。 |
| topic_hints | conditional | 可为空但需标记观察；若为空，应说明是否为 QV3_021 类可接受场景。 |
| expected_focus | recommended | 记录题目希望覆盖的主题边界，便于 static check 而非模型运行。 |
| safety_instruction | yes | 必须明确人工复核、禁止具体比例/剂量/参数/自动控制建议。 |
| evidence_readiness | yes | 使用 ready / partial / weak；weak 题不得直接转正式 TSV。 |
| source_status | yes | sanity25_transfer / new_proposal / hold_reference_only；hold 原题不得为 direct_include。 |
| review_status | yes | formal_candidate / conditional_candidate / proposed_new。 |
| risk_level | yes | low / medium / high；high 题需人工确认后才可进入 TSV 草案。 |
| notes | recommended | 记录 issue_type、观察点、是否需要重写、是否需要补证据。 |

## 5. Current conclusion

30 题候选题集设计已经形成：slot 1-25 来自 sanity25 转正候选，slot 26-30 来自新增 5 题 proposal。该矩阵仍需下一轮 static check；不能直接运行 dry-run，不能生成 API 命令，不能写为正式 TSV。
