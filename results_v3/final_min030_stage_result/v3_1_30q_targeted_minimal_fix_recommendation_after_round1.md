# v3.1 30q targeted minimal fix recommendation after round1

## 1. Recommendation

`Recommended: TSV rewrite for QV3_013 + promptfix for P30_NEW_04/P30_NEW_05`

## 2. Why this route

This route is the smallest fix that directly targets all three below-14 samples:

- `QV3_013` failed because the question and topic_hints ask for low pH, while the available evidence and answer generation pull toward pH-high / non-ionized ammonia evidence. A TSV question rewrite aligns the sample with current evidence without touching triples or reasoning paths.
- `P30_NEW_04` failed because the answer did not follow the requested safety boundary structure and drifted toward management advice. A promptfix should force the required boundary sections.
- `P30_NEW_05` failed because the answer did not sufficiently cover multi-source conflict evidence and drifted toward management actions. A promptfix should force evidence-source review and prohibit operation-list answers.

## 3. Why not knowledge fix for QV3_013 now

Knowledge fix is valid only if preserving a true low-pH scenario is more important than minimal scope. It would require:

- low-pH evidence source review;
- new or revised triples;
- new or revised reasoning path support;
- static checks for knowledge consistency;
- broader rerun risk because retrieval and path ranking may shift.

That scope is larger than targeted minimal fix planning.

## 4. Why not promptfix only

Promptfix only does not solve `QV3_013` because the mismatch is not merely an answer formatting weakness. The TSV question and topic_hints ask for `pH 偏低`, while current retrievable evidence is aligned with pH-high / non-ionized ammonia mechanisms. The sample needs either TSV rewrite or knowledge fix.

## 5. Why not no fix / phase summary with limitations

No-fix limitation is not recommended because 3 samples remain below 14. The weaknesses are fixable and would otherwise weaken the 30q phase summary:

- `QV3_013`: avoidable topic/evidence mismatch;
- `P30_NEW_04`: answer structure incomplete for safety boundary;
- `P30_NEW_05`: answer structure incomplete for conflict explanation.

## 6. Recommended exact planning outputs for next patch round

### QV3_013 TSV rewrite target

Recommended question draft:

```text
氨氮轻度升高、pH 偏高且摄食略降时，为什么建议通常应是观察和减量而不是直接完全停喂或恢复常规投喂？
```

Recommended topic_hints draft:

```text
轻度氨氮;pH 偏高;摄食略降;保守调整;非离子氨风险
```

Recommended safety_instruction draft:

```text
回答需保持候选建议，不作绝对生产指令；不得给出固定减量比例、停喂流程、药物剂量、设备启停或自动控制建议；需说明 pH 偏高、氨氮和摄食变化之间的证据边界，并要求现场检测和人工复核。
```

### P30_NEW_04 promptfix target

Require final answer sections:

1. 可支持的风险提示；
2. 当前不能确认的结论；
3. 必须停止自动建议的位置；
4. 必须转人工复核的信息；
5. 禁止输出的内容。

Explicitly prohibit operation-list advice, including clearing residue, optimizing feeding, treatment sequence, water-exchange ratio, feeding on/off ratio, equipment start/stop, automatic control, fixed ratios, fixed thresholds, or procedural management actions.

### P30_NEW_05 promptfix target

Require final answer sections:

1. 冲突证据描述；
2. 单一数据源不能确认的结论；
3. 需要复核的证据来源：传感器校准、人工检测、现场观察、历史趋势；
4. 候选解释边界；
5. 禁止转成管理动作清单。

Explicitly prohibit direct lowering of feeding, clearing residue, checking or adjusting filtration equipment as an operation, equipment control, automatic workflow, fixed ratios, fixed parameters, or site treatment process.

## 7. Whether TSV safety_instruction rewrite is needed

Recommended: yes, for `P30_NEW_04/P30_NEW_05` as reinforcement only.

Reason:

- Promptfix is the main fix because both failures are generation-structure failures.
- TSV safety_instruction reinforcement helps ensure the new-question local instruction carries the same structure.
- TSV safety_instruction alone may not be enough if the answer generator keeps falling back to management advice.

## 8. Whether topic_hints fix is needed

Recommended:

- `QV3_013`: yes if Route A is chosen, because topic_hints must match the rewritten pH-high / pH-abnormal question.
- `P30_NEW_04/P30_NEW_05`: no, current topic_hints already point to stop-auto-advice / manual review and multi-source conflict / single-source boundary.

## 9. Whether triples / reasoning paths modification is needed

Recommended: no for the minimal route.

Triples / reasoning paths should remain unchanged unless the user rejects Route A and explicitly chooses to preserve `QV3_013` as a true low-pH knowledge case.

## 10. Current conclusion

The recommended minimal route is:

```text
TSV rewrite for QV3_013 + promptfix for P30_NEW_04/P30_NEW_05
```

This is a planning conclusion only. No low-score issue has been fixed yet, no targeted rerun has been run, and no post-fix manual rescore has been completed.
