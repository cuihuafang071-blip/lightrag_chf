# v3.1 draft 知识源更新日志

## 1. 更新目的

本次更新基于 P0 知识边核验草案，生成 v3.1 draft 知识源，用于后续人工确认、知识源一致性检查和 dry-run 准备。本轮产物不是正式 v3.1 知识源。

## 2. 本轮未修改内容

- 未修改 `aquaculture_triples_v3.tsv`。
- 未修改 `aquaculture_reasoning_paths_v3.md`。
- 未修改任何 v2 文件或脚本。
- 未删除任何 triple 或 path。
- 未改变任何 `triple_id`、`path_id` 或 `source_id`。
- 未改变 TSV 表头字段结构。
- 未直接将任何 P0 条目升级为 `verified=yes`。

## 3. P0 条目修改摘要

- `TV3_041`、`TV3_019`、`TV3_048`：作为 candidate upgrade 写入 `verification_note`，但仍保持 `source_level=Pending` 和 `verified=needs_review`。
- `TV3_039`、`TV3_020`、`TV3_022`、`TV3_049`：进行谨慎改写，强调不能单独支持强投喂结论或恢复常规投喂。
- `TV3_040`、`TV3_021`、`TV3_024`：保留专家候选属性，说明其是候选判断或谨慎管理建议。
- `TV3_023`：继续保留 `needs_review`，说明氮循环压力解释仍需系统条件和文献核验。
- `TV3_025`、`TV3_050`：仅在 `evidence_text` / `verification_note` 标记为 method boundary，不新增字段或 support_type 枚举。

## 4. triples 修改清单

| triple_id | 建议状态 | draft 修改重点 |
|---|---|---|
| `TV3_019` | candidate upgrade | v3.1 draft candidate upgrade：已有综述资料支持亚硝酸盐对鱼类具有毒性和呼吸相关风险；候选升级依据，仍需规范引用或专家确认，不能写成具体处理阈值或投喂规则。 |
| `TV3_020` | needs_literature | v3.1 draft revise_wording：该边属于行为信号与水质指标之间的解释边界；仍保留 needs_review，需文献或专家确认。 |
| `TV3_021` | expert_candidate | v3.1 draft keep_as_expert_candidate：复测和人工复核属于谨慎管理建议，不是水质机理 verified 边。 |
| `TV3_022` | needs_literature | v3.1 draft revise_wording：亚硝酸盐毒性风险有机理依据，但具体投喂恢复判断仍需上下文、检测结果和专家复核。 |
| `TV3_023` | needs_literature | v3.1 draft keep_needs_review：氮循环压力解释合理但仍需系统条件和文献核验，暂不候选升级。 |
| `TV3_024` | expert_candidate | v3.1 draft keep_as_expert_candidate：保守评估投喂属于专家候选建议，不是固定生产规则。 |
| `TV3_025` | method boundary | v3.1 draft move_to_method_boundary：该条是 evidence-constrained 证据边界规则，不是水质机理知识；保留在 draft 中用于方法约束和评分边界。 |
| `TV3_039` | needs_literature | v3.1 draft revise_wording：该边属于低氧恢复后的管理边界；仍需文献或专家确认，不作为 verified 生产规则。 |
| `TV3_040` | expert_candidate | v3.1 draft keep_as_expert_candidate：少量试投反馈用于候选判断和人工复核，不输出具体投喂比例、恢复时间或自动控制逻辑。 |
| `TV3_041` | candidate upgrade | v3.1 draft candidate upgrade：已有资料支持未摄食饲料、粪便和有机负荷分解会增加氧需求；候选升级依据，仍需规范引用或专家确认，暂不直接改为 verified=yes。 |
| `TV3_048` | candidate upgrade | v3.1 draft candidate upgrade：pH 和温度影响非离子氨比例及毒性风险有资料支持；候选升级依据，仍需规范引用或专家确认，复合交互强度仍需核验。 |
| `TV3_049` | expert_candidate | v3.1 draft keep_as_expert_candidate：该条属于投喂安全边界，不是水质机理 verified 边；不提供具体加量比例或控制指令。 |
| `TV3_050` | method boundary | v3.1 draft move_to_method_boundary：该条是 evidence-constrained 的方法学边界，用于区分直接证据与间接证据，不是水质机理知识。 |

## 5. reasoning paths 修改清单

| path_id | draft 处理 |
|---|---|
| `PV3_003` | 仍保持 `fully_supported=partial`；说明仅 `TV3_019` 为候选升级，其余仍为 expert_candidate、needs_review 或 method boundary。 |
| `PV3_005` | 仍保持 `fully_supported=partial`；说明即使 `TV3_041` 候选升级，整体 path 仍包含管理边界和专家候选。 |
| `PV3_006` | 仍保持 `fully_supported=partial`；说明单因素证据较强，但三因素交互、投喂边界和 method boundary 仍需核验。 |

## 6. 保持 partial / needs_review 的原因

- P0 条目中同时包含水质机理边、投喂管理边界、专家候选建议和方法学约束，不能统一升级为 verified。
- `TV3_041`、`TV3_019`、`TV3_048` 具备候选升级依据，但仍需规范引用或专家确认。
- `TV3_025`、`TV3_050` 是方法学边界，不应作为水质机理知识。
- `PV3_005`、`PV3_003`、`PV3_006` 仍依赖 needs_review、expert_candidate 或 method boundary 条目，因此继续保持 partial。

## 7. 对下一轮 dry-run 的影响

- 下一步应先做人工确认和知识源一致性检查。
- 人工确认后可进入 v3.1 dry-run，重点检查 allowed IDs、partial/missing_edges 和 P0 边界是否进入 prompt。
- 不应直接进入 full 实验。
- 不应把 v3.1 draft 结果外推为真实生产自动控制能力。
