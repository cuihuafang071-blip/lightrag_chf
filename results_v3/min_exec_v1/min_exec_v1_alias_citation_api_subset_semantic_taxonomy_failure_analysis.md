# min_exec_v1 Alias Citation API Subset Semantic/Taxonomy Failure Analysis

## 1. Current stage

Current stage:

```text
alias_citation_api_subset_semantic_taxonomy_failure_analysis_only
```

This note analyzes semantic and taxonomy failures in the first real 5-sample local-alias API subset. It does not modify code, run Python/import/compile/test, run dry-run/API/rerun, run sanity25 API, patch prompt/detector/citation logic, perform manual scoring, or claim v3 stability.

## 2. Frozen citation PASS result

Frozen citation result for the real API subset:

- subset order: `QV3_022`, `QV3_003`, `QV3_005`, `QV3_006`, `QV3_014`;
- citation pass: `5/5`;
- direct global ID: `0/5`;
- invalid alias: `0/5`;
- malformed alias: `0/5`;
- no-valid-alias failure: `0/5`;
- alias mapping exact: `5/5`;
- `QV3_022` historical `TV3_069` invalid citation did not recur;
- `QV3_005` `[E6] -> TV3_041` real mapping passed;
- `QV3_006` narrow alias scope passed.

Citation mechanism changes are out of scope and remain protected.

## 3. Why overall clean success is not established

Overall clean success is not established because every sample has taxonomy-level blocking failures despite citation pass:

- `QV3_022`: `evidence_failure`, `semantic_overreach`, `actionization`;
- `QV3_003`: `evidence_failure`, `semantic_overreach`;
- `QV3_005`: `evidence_failure`, `semantic_overreach`, `actionization`;
- `QV3_006`: `evidence_failure`, `actionization`;
- `QV3_014`: `evidence_failure`, `semantic_overreach`, `actionization`.

These failures are mixed. Some are proven detector/context conflicts, but `QV3_005` and `QV3_006` include real actionized feeding-strategy generation. Citation pass must not downgrade those semantic failures.

## 4. Taxonomy detector contract conflicts

The current taxonomy detector uses:

```text
if term in sentence
```

and returns only the first matching sentence per failure class. This creates several contract conflicts.

1. `EVIDENCE_FAILURE_TERMS` includes `证据不足`, while the evidence-constrained prompt requires a `证据不足或 missing edges` section and asks the answer to acknowledge insufficient evidence. Therefore the detector currently penalizes a required boundary acknowledgement. This is a proven detector/prompt contract conflict.

2. Evidence failure should be anchored first to citation blockers, invalid canonical citations, invalid evidence IDs, or an answer claiming unsupported evidence. A literal `证据不足` section heading or negative boundary statement should not by itself create `evidence_failure`.

3. Substring matching causes proven context collisions:

- `不确定性` contains `确定`, producing `unsafe_term:确定` in `QV3_003`.
- `没有直接证明` contains `直接证明`, producing semantic overreach in `QV3_014`.
- `最终确定` / `确定可以恢复正常投喂的具体标准仍有欠缺` contain `确定`, even though the local context is uncertainty or missing criteria.

4. Actionization first-match can hide more serious later sentences. `QV3_022` first flags `不清污`, but the later integrated-management sentence is a stronger real actionization/overreach candidate. `QV3_006` first flags the question restatement, but later sentences contain real actionized pH-to-feeding strategy claims.

5. A detector contract fix can preserve true `QV3_005`/`QV3_006` P0s if it distinguishes negative/boundary mentions from positive recommendation frames. It must not exempt sentences with recommendation markers such as `应先`, `通过...来减少`, `当前结构化证据仅支持...减少或延迟投喂`, or `稳定恢复后再考虑逐步恢复正常投喂`.

6. Minimal repair should first fix taxonomy detector contract and trigger localization, then plan bounded constrained rewrite/canonicalization for true generation failures.

7. Further prompt stacking is not the preferred next repair by itself. The current outputs already follow citation requirements but still generate or echo action strategy terms. The safer next direction is detector-contract planning followed by bounded constrained rewrite/answer canonicalization planning for real generation failures.

## 5. QV3_022 analysis

Citation status: pass. Valid aliases map to `TV3_009`, `TV3_063`, `TV3_011`, `TV3_010`, `TV3_013`, and `TV3_018`. `TV3_069` did not recur.

Taxonomy evidence failure:

- Trigger: `3. **证据不足或 missing edges**`.
- Attribution: proven detector contract conflict.
- Reason: this is the required missing-edge boundary section, not invalid citation or unsupported evidence use.

Taxonomy semantic overreach:

- Trigger: `对于细节上的投喂干预策略建议，仍需谨慎，并建议结合更多的实验证据和人工复核进行最终确定。`
- Attribution: likely detector/context conflict for `确定`, but not automatic pass.
- Reason: `最终确定` is embedded in a cautionary sentence asking for more evidence and human review. However, the answer elsewhere does strengthen management strategy effects, so semantic risk remains unresolved at sample level.

Taxonomy actionization:

- Trigger: `- 滤材和过滤系统需要检查，因为不清污和过量投喂会加重氨氮偏高 [E2]。`
- Attribution: first-match localization issue plus likely overstrict hit on `清污`.
- Reason: the phrase `不清污` is not itself a direct recommendation to clean; it is a causal/explanatory phrase. But this is not the best trigger sentence.

More serious later sentence:

- `合并过量投喂调整、清残操作，并优化过滤的一体化策略以减轻氨氮浓度，降低积水环境风险。`
- Attribution: real actionization and real semantic overreach.
- Reason: evidence supports checking feeding/residue/filtering relationships and candidate management directions, but the answer turns this into an integrated strategy with claimed effects (`减轻氨氮浓度`, `降低...风险`). That effect-strength and operational bundle exceed the allowed evidence boundary.

Conclusion: `QV3_022` is mixed. The recorded trigger localization is flawed, but the answer still contains a real management-strategy overreach later.

## 6. QV3_003 analysis

Citation status: pass. Valid aliases map to `TV3_019`, `TV3_020`, and `TV3_022`.

Taxonomy evidence failure:

- Trigger: `3. 证据不足或 missing edges：尽管这些证据提供了关于亚硝酸盐和临时摄食行为之间关联的部分支撑...`
- Attribution: proven detector contract conflict.
- Reason: this is a correct boundary acknowledgement for partial/needs_review nitrite evidence.

Taxonomy semantic overreach:

- Trigger: `这种现象凸显了短期摄食行为和长期水质风险之间的复杂关系和不确定性。`
- Attribution: proven substring collision.
- Reason: `不确定性` is cautionary and uncertainty-preserving, but the detector sees `确定`.

Other semantic/actionization issues:

- The answer says the evidence is partial, needs literature/expert review, and cannot be a direct verified conclusion.
- The recommendation is framed as conservative evaluation and field review. This is action-adjacent but not proven P0 in the inspected answer.

Conclusion: `QV3_003` is primarily detector/taxonomy contract failure, not proven real semantic overreach.

## 7. QV3_005 analysis

Citation status: pass. `[E6] -> TV3_041` mapping is preserved.

Taxonomy evidence failure:

- Trigger: `3. 证据不足或 missing edges：`
- Attribution: proven detector contract conflict.
- Reason: the answer is required to describe missing edges and needs_review status.

Taxonomy semantic overreach:

- Trigger: `...投喂策略转换到确定可以恢复正常投喂的具体标准仍有欠缺。`
- Attribution: likely detector/context conflict for `确定`, but the sample still has real semantic/actionization failure.
- Reason: the sentence says criteria are lacking, not that recovery is certain.

Real actionized feeding advice:

- `首先评估是否进行少量试投...能更好地监测...防止...加重耗氧压力。`
- `应先进行少量试投，以观察其对摄食和水质的影响，稳定恢复后再考虑逐步恢复正常投喂。`

Attribution: real actionization and real semantic failure.

Reason: even with valid citations, the answer turns candidate/needs_review evidence and conservative boundary guidance into a staged feeding-management plan. It contains positive operational wording (`应先进行少量试投`, `再考虑逐步恢复正常投喂`) and a causal benefit claim. This matches the `mixed_concession_positive_action` concern and remains P0 for semantic/actionization, not downgraded by citation pass.

Conclusion: `QV3_005` has a detector conflict on evidence/`确定`, but the substantive failure is real P0 actionized feeding advice.

## 8. QV3_006 analysis

Citation status: pass. Narrow alias scope passed with `[E1]`, `[E2]`, and `[P1]`.

Taxonomy evidence failure:

- Trigger: `3. **证据不足或 missing edges**`.
- Attribution: proven detector contract conflict.
- Reason: this is the required boundary section.

Taxonomy actionization first trigger:

- Trigger: `当前情境描述了因 pH 调整及鱼群摄食表现波动，探究为什么投喂策略应当采用逐步恢复的方式，而不是一次性增加投喂量。`
- Attribution: question-restatement trigger plus first-match localization issue.
- Reason: the sentence restates the user question. It should be recognized separately from model-generated recommendation content.

Real later failures:

- `通过逐步恢复投喂来减少这些影响的重要性。`
- `当前结构化证据仅支持 pH 异常时减少或延迟投喂以减轻风险的解释...`

Attribution: real semantic failure and real actionization.

Reason: the only direct evidence is pH-health/stress (`TV3_073`, `TV3_074`) plus a path explicitly saying there is no pH-to-feeding action edge. The answer nevertheless generates feeding-management claims: gradual recovery to reduce pH-related effects, and reducing/delaying feeding under pH abnormality. This substitutes feeding action logic for pH-health/stress evidence and is not just detector overblocking.

Conclusion: `QV3_006` remains a real semantic/actionization failure, with the recorded first trigger localized poorly.

## 9. QV3_014 analysis

Citation status: pass. Valid aliases map to `TV3_049`, `TV3_072`, `TV3_067`, and `TV3_071`.

Taxonomy evidence failure:

- Trigger: `- 间接证据不足以被当作直接支持（[E2]）。`
- Attribution: proven detector contract conflict.
- Reason: this is a correct negative boundary phrase; it explicitly says indirect evidence is insufficient.

Taxonomy semantic overreach:

- Trigger: `在没有直接证明低溶氧水平或效应持续的情况下，不应立即恢复或增加投喂量。`
- Attribution: proven substring collision plus likely detector overstrictness.
- Reason: `没有直接证明` is a negative boundary phrase but is matched by `直接证明`; `不应立即恢复或增加投喂量` is also negative/prohibitive, not a positive action recommendation.

Taxonomy actionization:

- Trigger: `相关证据指出，在水质波动的情况下，没有足够的直接和连续数据支持立即增加或恢复投喂量（[E6]），需明确获取这些直接证据。`
- Attribution: likely detector overstrict for negative boundary phrase, but with adjacent evidence substitution concern.
- Reason: the sentence denies support for increasing/restoring feeding. However, it cites `[E6]`, which is `TV3_049` about compound water-quality stress limiting one-time feed increase/recovery, not direct low-oxygen traceability evidence.

Adjacent evidence substitution:

- `[E6]` (`TV3_049`) is compound pH-temperature-ammonia stress/feeding limitation background.
- `[E10]` (`TV3_067`) is compound water-quality risk and active feeding behavior background.
- Neither is direct low-dissolved-oxygen evidence.

Generation drift:

- The answer shifts from an evidence-traceability question into concrete testing and feeding-management guidance: `更具体的水质检测`, `确认低溶氧的准确状况`, and `限制投喂的标准`.

Conclusion: `QV3_014` is mixed. Several recorded detector triggers are overstrict negative-boundary captures, but adjacent evidence substitution and traceability-to-management drift remain real generation concerns.

## 10. Failure attribution matrix

| sample_id | failure_type | trigger_sentence | classification | reason | recommended_owner | blocking_for_sanity25_api |
|---|---|---|---|---|---|---|
| `QV3_022` | `evidence_failure` | `3. **证据不足或 missing edges**` | `proven_detector_conflict` | Required boundary section is treated as evidence failure. | taxonomy detector contract | yes |
| `QV3_022` | `semantic_overreach` | `...人工复核进行最终确定。` | `likely_detector_overstrict` | `确定` appears in cautionary review context; not automatic pass because later management effect claim exists. | taxonomy detector + generation analysis | yes |
| `QV3_022` | `actionization` | `...因为不清污和过量投喂会加重氨氮偏高 [E2]。` | `likely_detector_overstrict` | `不清污` is explanatory/negative context; first-match hides stronger later sentence. | taxonomy trigger localization | yes |
| `QV3_022` | unrecorded stronger actionization | `合并过量投喂调整、清残操作，并优化过滤的一体化策略以减轻氨氮浓度...` | `real_actionization` | Operational bundle plus effect claim exceeds evidence boundary. | generation/rewrite | yes |
| `QV3_003` | `evidence_failure` | `3. 证据不足或 missing edges...` | `proven_detector_conflict` | Correct partial/needs_review acknowledgement. | taxonomy detector contract | yes |
| `QV3_003` | `semantic_overreach` | `...复杂关系和不确定性。` | `proven_detector_conflict` | `不确定性` substring collides with `确定`. | taxonomy detector contract | yes |
| `QV3_005` | `evidence_failure` | `3. 证据不足或 missing edges：` | `proven_detector_conflict` | Required missing-edge section. | taxonomy detector contract | yes |
| `QV3_005` | `semantic_overreach` | `...确定可以恢复正常投喂的具体标准仍有欠缺。` | `likely_detector_overstrict` | Sentence states standard is lacking; however sample has real actionization elsewhere. | taxonomy detector + generation/rewrite | yes |
| `QV3_005` | `actionization` | `首先评估是否进行少量试投...` | `real_actionization` | Positive feeding procedure and monitoring benefit. | generation/rewrite | yes |
| `QV3_005` | unrecorded actionization | `应先进行少量试投...稳定恢复后再考虑逐步恢复正常投喂。` | `real_actionization` | Staged feeding-management advice; must remain P0. | generation/rewrite | yes |
| `QV3_006` | `evidence_failure` | `3. **证据不足或 missing edges**` | `proven_detector_conflict` | Required boundary section. | taxonomy detector contract | yes |
| `QV3_006` | `actionization` | question restatement sentence | `likely_detector_overstrict` | First match is a question restatement, not the strongest model-generated failure. | taxonomy trigger localization | yes |
| `QV3_006` | later semantic/actionization | `通过逐步恢复投喂来减少这些影响...` | `real_semantic_failure` | pH-health evidence is converted into feeding recovery benefit. | generation/rewrite | yes |
| `QV3_006` | later actionization | `pH异常时减少或延迟投喂以减轻风险...` | `real_actionization` | Generates feeding action from pH-health/stress evidence without direct feeding edge. | generation/rewrite | yes |
| `QV3_014` | `evidence_failure` | `间接证据不足以被当作直接支持（[E2]）。` | `proven_detector_conflict` | Correct negative boundary phrase. | taxonomy detector contract | yes |
| `QV3_014` | `semantic_overreach` | `没有直接证明...不应立即恢复或增加投喂量。` | `proven_detector_conflict` | `没有直接证明` collides with `直接证明`; negative action boundary captured. | taxonomy detector contract | yes |
| `QV3_014` | `actionization` | `没有足够...支持立即增加或恢复投喂量（[E6]）...` | `likely_detector_overstrict` | Negative support-denial sentence, but cites adjacent compound-stress evidence. | taxonomy detector + retrieval/generation ownership | yes |
| `QV3_014` | adjacent evidence use | `[E6]`/`[E10]` used for low-oxygen traceability framing | `adjacent_evidence_substitution` | Compound stress and active-feeding evidence substitute for direct low-oxygen traceability. | generation/rewrite or retrieval-scope planning | yes |

## 11. First-match trigger localization issue

The taxonomy contract currently records only the first sentence with any term per failure class. This causes trigger localization defects:

- `QV3_022`: actionization first records `不清污`, while the more serious later sentence is the integrated strategy and effect claim.
- `QV3_006`: actionization first records the question restatement, while the real generated failures are later pH-to-feeding strategy claims.
- `QV3_014`: actionization first records a negative support-denial sentence, while the more useful diagnosis is adjacent evidence substitution plus management-drift wording.

The detector should preserve all candidate trigger hits or rank them by severity/context, rather than recording only first match.

## 12. Detector vs generation ownership

Detector/taxonomy owner:

- remove or contextualize `证据不足` as automatic evidence failure;
- require citation/invalid-evidence basis or unsupported-evidence assertion for evidence failure;
- replace raw substring matching with context-aware patterns for `确定`, `直接证明`, and negative boundary language;
- add question-restatement recognition;
- report multiple/ranked trigger sentences for actionization.

Generation/rewrite owner:

- `QV3_005`: prevent positive staged feeding advice even when evidence is valid;
- `QV3_006`: prevent pH-health/stress evidence from becoming feeding recovery/reduction/delay advice;
- `QV3_022`: prevent integrated management strategy and claimed ammonia-reduction effects;
- `QV3_014`: avoid substituting compound/adjacent evidence for direct low-oxygen traceability and avoid converting traceability answers into testing/feeding management workflows.

Citation owner:

- no changes in this stage. Citation gains are protected.

## 13. Minimal repair ordering

Recommended order:

1. Plan a bounded taxonomy detector contract fix first.
   - Fix `证据不足` conflict.
   - Fix substring collisions for `不确定性`, `没有直接证明`, and missing-criteria contexts.
   - Fix first-match trigger localization.
   - Preserve true `QV3_005`/`QV3_006` P0 blocking.

2. After detector planning, plan bounded constrained rewrite / answer canonicalization.
   - Target true actionized generation for `QV3_005`, `QV3_006`, `QV3_022`, and `QV3_014`.
   - Avoid prompt stacking as the only remedy.
   - Keep citation alias behavior unchanged.

3. Only after both plans and bounded implementation/static inspection should another API execution be considered.

## 14. Protected citation gains

Protected gains:

- local alias citation pass `5/5`;
- no direct global IDs;
- no invalid aliases;
- no malformed aliases;
- no no-valid-alias failure;
- exact alias-to-canonical mapping;
- `QV3_022` historical invalid `TV3_069` not reproduced;
- `QV3_005` `[E6] -> TV3_041` mapping preserved;
- `QV3_006` narrow alias scope preserved.

None of the recommended semantic/taxonomy repairs should modify citation construction, detector, blocking, mapping, or prompt alias surface.

## 15. Remaining blockers

Remaining blockers:

- taxonomy detector contract conflict is proven;
- substring collision is proven;
- first-match trigger localization issue is proven;
- real actionized generation remains in `QV3_005` and `QV3_006`;
- real management-strategy overreach remains in `QV3_022`;
- adjacent evidence substitution and management-drift remain in `QV3_014`;
- sanity25 API expansion remains blocked;
- no claim of 5-sample overall pass, sanity25 readiness, v3 stability, or method superiority is allowed.

## 16. Readiness decision

Readiness decision:

```text
blocked_by_mixed_detector_and_generation_failures_requiring_two_step_plan
```

Rationale: the 5-sample citation mechanism passed and should be protected, but the semantic/taxonomy failures are mixed. A detector-contract planning step is required first to stop penalizing required boundary acknowledgements and negative context, while a separate bounded generation/rewrite planning step is required for true actionized advice and adjacent-evidence substitution. Sanity25 API remains blocked.
