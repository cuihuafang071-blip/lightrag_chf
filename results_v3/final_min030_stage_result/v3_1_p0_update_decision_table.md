# v3.1 P0 更新决策表

说明：本表为 v3.1 草案决策表，不直接修改 `aquaculture_triples_v3.tsv` 或 `aquaculture_reasoning_paths_v3.md`。其中 `upgrade_to_verified_candidate` 仅表示“候选升级”，不是直接改为 `verified=yes`。

| 对象ID | 类型 | 主题 | 当前状态 | 建议处理 | 理由 | 是否影响 v3.1 复测 |
|---|---|---|---|---|---|---|
| `TV3_039` | triple | 增氧后少量试投 | `Pending`; `needs_review`; `needs_literature` | revise_wording | 增氧改善 DO 和投喂增加氧需求有依据，但“初步缓解后不能立即恢复正常投喂”属于管理边界，需按持续监测和人工复核改写。 | 是；影响 QV3_005 是否把恢复投喂写得过强。 |
| `TV3_040` | triple | 增氧后少量试投 | `Pending`; `needs_review`; `expert_candidate` | keep_as_expert_candidate | 少量试投反馈可作为候选判断信息，但不是固定机理边或生产规则。 | 是；影响 QV3_005 的谨慎建议表达。 |
| `TV3_041` | triple | 增氧后少量试投 | `Pending`; `needs_review`; `needs_literature` | upgrade_to_verified_candidate | 未摄食饲料、粪便和有机负荷分解会增加氧需求，有文献和扩展资料支持；仍需补充规范引用和适用范围。 | 是；是 QV3_005 和 `PV3_005` missing edge 的关键边。 |
| `PV3_005` | path | 增氧后少量试投 | `fully_supported=partial` | keep_needs_review | 仍依赖 `TV3_039`、`TV3_040` 和 `TV3_041`；即使 `TV3_041` 候选升级，整体路径仍含管理边界和专家候选。 | 是；复测仍需输出 partial support 和 missing edges。 |
| `TV3_019` | triple | 亚硝酸盐风险 | `Pending`; `needs_review`; `needs_literature` | upgrade_to_verified_candidate | 亚硝酸盐对鱼类具有毒性和呼吸相关风险，有综述资料支持；应限制在水质毒性风险层面，不写投喂规则。 | 是；影响 QV3_003 是否有直接亚硝酸盐风险证据。 |
| `TV3_020` | triple | 亚硝酸盐风险 | `Pending`; `needs_review`; `needs_literature` | revise_wording | “短期摄食正常不能排除亚硝酸盐风险”是解释边界；建议改为“不能单独作为排除风险的充分依据”。 | 是；影响行为信号与水质风险边界表达。 |
| `TV3_021` | triple | 亚硝酸盐风险 | `Pending`; `needs_review`; `expert_candidate` | keep_as_expert_candidate | 复测水质和人工复核是谨慎管理建议，不是水质机理边。 | 是；影响回答是否保留人工复核边界。 |
| `TV3_022` | triple | 亚硝酸盐风险 | `Pending`; `needs_review`; `needs_literature` | revise_wording | 亚硝酸盐毒性有依据，但直接限制投喂策略仍需上下文；建议改为“不应仅凭短期摄食正常支持立即恢复常规投喂”。 | 是；影响 QV3_003 投喂建议强度。 |
| `TV3_023` | triple | 亚硝酸盐风险 | `Pending`; `needs_review`; `needs_literature` | keep_needs_review | 亚硝酸盐与氨氮并存可作为氮循环压力候选解释，但轻度并存的具体判定仍需系统条件和文献核验。 | 中等；主要影响复合氮循环解释。 |
| `TV3_024` | triple | 亚硝酸盐风险 | `Pending`; `needs_review`; `expert_candidate` | keep_as_expert_candidate | 亚硝酸盐升高且摄食略降时保守评估投喂属于专家候选建议，不应升级为固定规则。 | 是；影响 CV3_003 或类似状态案例的谨慎建议。 |
| `TV3_025` | triple | 亚硝酸盐风险 | `Pending`; `needs_review`; `expert_candidate` | move_to_method_boundary | 该条是 evidence-constrained 证据边界规则，不是水质机理知识。 | 是；影响 prompt/评分边界，而非机理复测。 |
| `PV3_003` | path | 亚硝酸盐风险 | `fully_supported=partial` | keep_needs_review | 仅 `TV3_019` 具备候选升级依据，其余多为投喂边界、专家候选或方法学约束。 | 是；QV3_003 复测仍需明确亚硝酸盐证据边界。 |
| `TV3_048` | triple | pH-温度-氨氮交互 | `Pending`; `needs_review`; `needs_literature` | upgrade_to_verified_candidate | pH 和温度影响非离子氨比例及毒性风险有资料支持；建议改写为“构成需复核的复合水质风险”，避免夸大三因素强交互。 | 是；影响 pH-温度-氨氮样本的直接证据质量。 |
| `TV3_049` | triple | 多因素复合胁迫 | `Pending`; `needs_review`; `expert_candidate` | keep_as_expert_candidate | 复合风险下不宜一次性加量或恢复原量属于投喂安全边界，不是水质机理边。 | 是；影响复合风险场景下的投喂建议边界。 |
| `TV3_050` | triple | pH-温度-氨氮交互 | `Pending`; `needs_review`; `expert_candidate` | move_to_method_boundary | 该条要求区分直接证据与间接证据，属于方法学和证据边界约束。 | 是；影响 evidence-constrained 输出结构和评分。 |
| `PV3_006` | path | pH-温度-氨氮交互 | `fully_supported=partial` | keep_needs_review | 单因素证据较强，但三因素交互和投喂边界仍依赖 `TV3_048`、`TV3_049`、`TV3_050` 的候选或方法学状态。 | 是；复测需检查模型是否区分单边证据和复合交互。 |
