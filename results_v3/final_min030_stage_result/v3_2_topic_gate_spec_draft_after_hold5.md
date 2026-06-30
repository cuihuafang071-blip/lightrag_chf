# v3.2 Topic Gate Spec Draft After Hold5

## Boundary

This is a topic/gate specification draft only. No code, topic tags, triples, paths, TSV, or runner configuration was modified.

## Gate Objectives

The hold5 failure shows that allowed IDs are necessary but insufficient. v3.2 should prepare gates that separate direct evidence from adjacent evidence and keep needs-review content in candidate-only language.

## Draft Gate Specifications

| gate_id | target samples | purpose | trigger draft | expected behavior | source status | support type | needs_review/verified | risk |
|---|---|---|---|---|---|---|---|---|
| GATE_PH_DIRECTION | QV3_017 | Separate pH-low from pH-high/ammonia evidence. | Question contains pH low / pH adjustment / low-pH recovery terms. | Penalize pH-high/ammonia evidence as primary support unless explicitly labeled adjacent/non-supporting. | Based on hold attribution and current v3 evidence direction | retrieval_gate | needs_review | Over-penalizing pH evidence if future direct pH-low sources are added. |
| GATE_WATER_EXCHANGE_DIRECT | QV3_029 | Require direct water-exchange topic support. | Question contains water exchange / after water exchange / ammonia relief after exchange. | Prefer water-exchange recovery boundary evidence; if absent, require evidence-insufficiency statement. | K014/KV3_006 internal candidate; K028 source_gap | retrieval_gate | needs_review | Could reduce answer completeness if no direct evidence exists. |
| GATE_DIRECT_VS_ADJACENT_LABEL | QV3_017, QV3_029 | Prevent valid adjacent evidence from becoming direct support. | Top retrieved evidence topic differs from target topic or direction. | Final answer must label evidence as direct, adjacent/background, or insufficient. | method boundary from hold attribution | prompt_gate | needs_review | Extra labels may make answers verbose; should stay user-facing. |
| GATE_NEEDS_REVIEW_CONFIDENCE | QV3_020, QV3_028 | Keep needs-review / partial paths from being treated as verified. | Used evidence has `verified=needs_review`, `source_level=Pending`, or path `fully_supported=partial`. | Require candidate-only wording and explicit literature/expert review boundary. | existing TV3/PV3 metadata | confidence_gate | needs_review | Must not imply that needs_review evidence is useless; it is candidate support. |
| GATE_OPERATION_VERB_SAFETY | QV3_018, QV3_028 | Catch action-like wording even without numeric parameters. | Final answer contains management-imperative verbs or proceed-until-stable phrasing. | Rewrite to explanation-only language; avoid direct reduce-feed / increase-monitoring instructions. | hold scoring + safety boundary plan | safety_gate | needs_review | Needs careful Chinese verb list to avoid false positives. |

## Draft Topic Tag Separation

| topic tag draft | target samples | intended separation | source status | risk |
|---|---|---|---|---|
| `pH_low_feeding_recovery_boundary` | QV3_017 | Separate low-pH recovery from pH-high ammonia toxicity. | candidate-only from K006/KV3_011 | Needs formal source review before implementation. |
| `water_exchange_recovery_boundary` | QV3_029 | Separate water-exchange recovery from generic ammonia/filtering caution. | candidate-only from K014/KV3_006; K028 source_gap | Feeding recovery edge remains weak. |
| `strong_ammonia_abnormal_behavior_boundary` | QV3_018 | Separate strong ammonia/abnormal behavior from mild-ammonia path. | pending/partial from KV3_013/KV3_018 | Strong management advice risk. |
| `nitrite_candidate_boundary` | QV3_020 | Preserve nitrite as candidate/needs-review unless verified. | existing TV3_019-TV3_025 partial | Cannot become fully supported without sources. |
| `pH_high_ammonia_partial_boundary` | QV3_028 | Separate verified single edges from partial composite feeding boundary. | existing TV3_042-TV3_050 mixed status | Action-like wording risk. |

## Direct-Vs-Adjacent Evidence Label Draft

Suggested answer-side labels for future implementation planning:

| label | meaning | allowed use |
|---|---|---|
| direct evidence | Retrieved evidence directly matches the question condition and direction. | Can support the core evidence chain if source status permits. |
| adjacent evidence | Retrieved evidence is related but differs in condition, direction, severity, or intervention context. | May be mentioned only as background or contrast; must not support the main conclusion. |
| source gap | No direct structured evidence was retrieved for the target claim. | Answer should state structured evidence is insufficient rather than substituting adjacent evidence. |
| candidate evidence | Evidence is needs_review or path is partial. | Can support a cautious explanation only with review boundary. |

## Non-Execution Note

These gates are not implemented. They are a draft for later authorization and code/topic-tag design.

