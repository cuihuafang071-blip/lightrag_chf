# v3.2 Source-to-Claim Mapping After Source Folder Review

Scope: mapping against `source/claim_targets_v3_2.xlsx`.

Support types used:
- `direct`: source explicitly supports the claim substance.
- `adjacent`: source supports a narrower, broader, or logically related boundary but does not directly state the implementation claim.
- `background`: source supports general context only.
- `insufficient`: current source folder does not support the claim well enough for candidate use.

Candidate status values used:
- `verified_candidate`: text was readable and the source is suitable for human approval consideration.
- `needs_review`: readable but metadata, source authority, date, or seed mismatch requires human review before approval.
- `source_gap`: expected direct source is missing or no source adequately supports the claim.
- `reject`: control/system file or non-evidence item.
- `pending_text_verification`: reserved for actual CAJ files. No actual CAJ file was found in this folder.

## Claim Mapping Table

| claim_id | target_sample | claim_text | support_type | supporting_sources | candidate_status | implementation_boundary |
|---|---|---|---|---|---|---|
| CLAIM_PH_001 | QV3_017 | 不适宜 pH / 低 pH 会影响鱼类健康和生理状态 | direct | SRC_PH_001; SRC_WQ_001; SRC_STRESS_001 | verified_candidate | Candidate can mention abnormal/low pH as fish-health and physiological-risk context after human approval. Do not write species-specific pH thresholds unless the approved source states them for the target species/system. |
| CLAIM_PH_002 | QV3_017 | 不良 pH 是鱼类应激源 | direct | SRC_PH_001; SRC_WQ_001; SRC_STRESS_001 | verified_candidate | Candidate can map undesirable pH or pH changes to stress/welfare risk after human approval. Do not convert this into a scored intervention rule. |
| CLAIM_PH_003 | QV3_017 | pH 异常可能影响鱼类食欲或摄食稳定 | adjacent | SRC_WQ_001; SRC_STRESS_001; SRC_MM_002; SRC_PENDING_001_ACTUAL | needs_review | Formal sources support pH/water-quality stress and welfare; feeding-perception source notes water-quality parameters including pH can affect appetite, but it is background and citation-dependent. Treat as adjacent only. |
| CLAIM_PH_004 | QV3_017 | pH 波动后恢复投喂应以观察鱼群状态为前提 | adjacent | SRC_WQ_001; SRC_RAS_001; SRC_RAS_OLD | source_gap for direct support | Sources support stable pH, monitoring fish behavior/condition, and daily behavior/water-quality observation. They do not directly define a post-pH-fluctuation feeding-resume rule. Candidate boundary only: human approval may allow a conservative "observe fish condition and water-quality parameters before resuming" note, not automatic implementation. |
| CLAIM_WX_001 | QV3_029 | 水质参数相互关联，水质突变会影响鱼类福利或应激状态 | direct | SRC_WQ_001; SRC_PH_001; SRC_RAS_001; SRC_STRESS_001 | verified_candidate | Candidate can state that water-quality parameters are interrelated and sudden changes affect welfare/stress. Do not infer recovery timing. |
| CLAIM_WX_002 | QV3_029 | 水流、水体交换和水处理应保证适宜水质 | direct | SRC_WQ_001; SRC_RAS_001; SRC_RAS_OLD | verified_candidate | Candidate can use water flow, water exchange and treatment as water-quality management mechanisms after approval. Do not write "exchange means recovered". |
| CLAIM_WX_003 | QV3_029 | 换水或水处理只能作为水质管理手段，不能直接等同系统完全恢复 | adjacent | SRC_WQ_001; SRC_RAS_001; SRC_NH3_001; SRC_PENDING_001_ACTUAL | needs_review | Sources directly support exchange/treatment as management and monitoring, but the negative equivalence boundary is an inferred safety boundary. Human approval required before any candidate wording. |
| CLAIM_WX_004 | QV3_029 | 换水后恢复投喂不能作为立即或唯一结论 | adjacent | SRC_RAS_001; SRC_WQ_001; SRC_NH3_001 | source_gap for direct support | Sources support observing fish behavior/water quality and reducing or stopping feeding during ammonia stress. No direct source states a post-water-exchange feeding recovery rule. Keep as source_gap for implementation. |
| CLAIM_NH3_001 | QV3_018 | 氨氮异常与 pH、温度、投喂和摄食减少有关 | direct | SRC_NH3_001; SRC_WQ_001; SRC_RAS_001 | verified_candidate | Candidate can link ammonia risk to pH, temperature, feeding load, reduced feeding, and testing after human approval. |
| CLAIM_NH3_002 | QV3_018 | 氨氮问题出现时应检测水质并控制投喂负荷 | direct | SRC_NH3_001; SRC_WQ_001; SRC_RAS_001 | verified_candidate | Candidate can support water-quality testing and short-term feed reduction/stop when ammonia is present, after human approval. Do not generalize to all water-quality anomalies. |
| CLAIM_MM_001 | background | 视觉、水质、声音等多模态特征可用于摄食行为识别 | direct | SRC_MM_002; SRC_MM_001_ACTUAL | verified_candidate plus needs_review | Use as background only. SRC_MM_002 is approval-ready; SRC_MM_001_ACTUAL needs seed-name review. Do not use these sources to justify water-quality intervention rules. |
| CLAIM_MM_002 | background | 鱼群空间位置、聚集度、活跃度可用于摄食状态监测 | direct | SRC_POND_001; SRC_FEED_001; SRC_MM_001_ACTUAL | verified_candidate plus needs_review | Use as background only for perception/monitoring. Do not use as evidence for pH, ammonia, or water-exchange management. |

## Evidence Notes by Key Claim

### QV3_017: pH / pH fluctuation / fish health / stress / feeding stability

Direct support:
- `SRC_PH_001`: Low pH and harmful water-quality variation are discussed in the fish health context; the source also states that fish are stressed when natural limits and rates of change are exceeded.
- `SRC_WQ_001`: pH is a water-quality parameter; pH should be kept stable where possible, and pH changes may harm fish.
- `SRC_STRESS_001`: Poor water quality including undesirable pH is listed as a stress condition in aquaculture.

Adjacent support:
- `SRC_MM_002` states, in a feeding-recognition context, that water-quality variables such as temperature, dissolved oxygen, pH and ammonia can affect appetite. This is background/adjacent and should not become formal pH operation guidance by itself.
- `SRC_PENDING_001_ACTUAL` mentions pond water-quality deterioration causing stress and appetite decline, but remains needs_review due seed mismatch and lower authority.

Gap:
- No current verified formal source directly defines a post-pH-fluctuation feeding-resume protocol.

### QV3_029: water exchange / water treatment / fluctuation / stable water quality / recovery boundary

Direct support:
- `SRC_WQ_001`: Water-quality parameters are interrelated; sudden changes should be minimized; water flow, exchange and treatment should ensure appropriate quality and velocity for fish.
- `SRC_RAS_001`: Stable water conditions reduce stress and improve growth; RAS operation requires frequent observation of water quality, flow and fish behavior.

Adjacent support:
- `SRC_NH3_001`: When ammonia is present, reduce or stop feeding, test water-quality parameters, and avoid adding uneaten feed load.
- `SRC_PENDING_001_ACTUAL`: Describes pond exchange method as a water-quality adjustment method, but is not approval-ready.

Gap:
- No current verified source directly says "after water exchange, feeding recovery must not be immediate or the only conclusion." The conservative boundary is inferential and must stay out of implementation until human approval.

### QV3_018: ammonia / pH / temperature / reduced feeding / water-quality testing

Direct support:
- `SRC_NH3_001`: Un-ionized ammonia proportion is affected primarily by pH and temperature; ammonia should be tested routinely and when fish appearance/behavior changes, including reduced feeding; when ammonia is present, reduce or stop feeding because fish may not eat during ammonia stress and uneaten feed worsens the problem.
- `SRC_WQ_001`: Ammonia and nitrite are toxic; ammonia/nitrite accumulation can be avoided through measures including increased flow rate, reduced feeding, biofiltration, reduced density or temperature.
- `SRC_RAS_001`: RAS management requires observing fish behavior, water quality and flow; nitrogen compound fluctuations can become unfavorable or toxic depending on species, temperature and pH.

### Background: visual-water-quality fusion / sound-vision fusion / sonar monitoring / motion-texture quantification

Direct background support:
- `SRC_MM_001_ACTUAL`: Visual and water-quality features are fused for feeding behavior recognition, including dissolved oxygen, temperature and pH features.
- `SRC_MM_002`: Water-quality, sound and vision features are fused for feeding-intensity recognition.
- `SRC_POND_001`: Sonar echo analysis uses vertical position, aggregation density and activity level to recognize strong, weak or no feeding state.
- `SRC_FEED_001`: Motion features and image texture features are used to recognize and quantify feeding behavior.

Boundary:
- These background sources can support perception framing only. They cannot support intervention claims for pH, ammonia, water exchange, or feeding-resume operations.

## Candidate Implementation Boundary

Allowed candidate wording after human approval:
- Add conservative explanatory statements that abnormal pH, ammonia, unstable water quality and sudden parameter changes can affect fish welfare/stress/health.
- Add ammonia-specific boundary language: if ammonia is present or behavior changes including reduced feeding, water quality should be tested and feed load controlled.
- Add background perception statements that multimodal visual/water-quality/sound/sonar/motion-texture features can help identify feeding states.

Not allowed from this source folder:
- No immediate feed-resume rule after water exchange.
- No automatic "water treatment equals recovery" rule.
- No post-pH-fluctuation feeding-resume rule beyond a conservative observation boundary.
- No species-specific numeric thresholds unless separately approved for the target species and culture system.
- No implementation into triples, paths, TSVs, topic tags, or sealed scoring.
