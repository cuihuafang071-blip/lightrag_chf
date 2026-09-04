# AquaReason Stage 5 Case-Level Knowledge Proposition and Gold Construct Audit v1

## Material Passport

| Field | Value |
|---|---|
| Task | `STAGE5_CASE_LEVEL_KNOWLEDGE_PROPOSITION_AND_GOLD_CONSTRUCT_VALIDITY_AUDIT_ONLY` |
| Audit type | `READ_ONLY`, `MODEL_OUTPUT_BLINDED`, `NO_IMPLEMENTATION`, `NO_API`, `NO_EXPERIMENT` |
| Cases | 24 frozen Stage 5 cases from 24 frozen Stage 4 source cases |
| Knowledge corpus | 22 frozen claims, 8 frozen sources |
| Real Stage 5 output use | None |
| Audit decision | `BOUNDED_CASE_LEVEL_CORRECTION_REQUIRED` |
| Corpus decision | `CONDITIONAL` |
| Created | 2026-08-26 |

## 1. Scope and blinded-audit protocol

This audit asks one question: for each concrete FWI observation case, which frozen claims truly support the case-level knowledge proposition being evaluated? It does not diagnose model errors, optimize B1/B2/B3, change gold, modify code, tune retrieval, or execute an experiment.

The adjudication order was frozen before comparison with the current mapping:

1. reconstruct the public case, deterministic temporal result, and analysis status from frozen Stage 3/4 material;
2. define a bounded, non-causal `CASE_KNOWLEDGE_PROPOSITION` from that case result and the frozen Rohu/Catla pond context;
3. classify same-variable claims as `DIRECT_SUPPORT`, `PARTIAL_OR_CONTEXTUAL_SUPPORT`, `RELATED_BUT_NOT_SUPPORTING`, `INAPPLICABLE`, or `UNKNOWN_RELATION`;
4. derive the proposed conclusion and support sets;
5. only then compare against the current Stage 5 conclusion and support mappings.

The following real-run files were not opened, parsed, grepped, summarized, hashed, or otherwise read:

- `inputs/aquareason_stage5_runtime/stage5-b1-b2-b3-deepseek-v4-flash-run1/responses.jsonl`
- `inputs/aquareason_stage5_runtime/stage5-b1-b2-b3-deepseek-v4-flash-run1/comparison_summary.json`

```text
REAL_MODEL_OUTPUT_FILES_READ = NO
REAL_MODEL_PREDICTIONS_USED_FOR_GOLD = NO
AUDIT_BLINDING = PASS
LLM_API_CALLS = 0
EXPERIMENT_RUN = 0
```

## 2. Authority and allowed evidence

The audit used only the following authority surfaces:

1. `results_v3/aquareason/aquareason_research_problem_and_benchmark_design_v1.md`, especially the RQ2 metric requirement that an attributed claim must bind correctly and truly support the proposition;
2. `results_v3/aquareason/aquareason_stage5_minimal_knowledge_evidence_b1_b3_design_v1.md`, including the 24-case contract, conclusion vocabulary, support-set semantics, and primary RQ2 formulas;
3. `aquareason/stage5_cases.py`, read after independent proposition/support adjudication for current-vs-proposed comparison;
4. `aquareason/stage5_knowledge_corpus_v1.json`, the sole 22-claim Knowledge Evidence corpus;
5. frozen Stage 3/4 loaders, case builder, tools, and hidden deterministic temporal references, solely to reconstruct each selected observation case.

No retrieval result was inspected during gold adjudication. No new source was searched, no new claim was proposed, and the frozen paraphrases plus context metadata were sufficient for the bounded relation judgments; external source verification was therefore unnecessary.

```text
NEW_SOURCES = 0
NEW_CLAIMS = 0
RETRIEVAL_USED_TO_ADJUDICATE_GOLD = NO
STAGE4_MODEL_PERFORMANCE_USED = NO
```

## 3. Current construct under review

The current hidden construct assigns every T1 and T2 task-variable cell `SUPPORTED`, then shares support sets by variable. T3 and T4 use task-variable conclusions but still reuse variable-level partial sets. The current overall distribution is:

| Conclusion | Current count |
|---|---:|
| `SUPPORTED` | 12 |
| `PARTIALLY_SUPPORTED` | 6 |
| `INSUFFICIENT_EVIDENCE` | 6 |

This pattern was treated only as an audit trigger. It was not used to generate the proposed adjudication.

The central construct risk is logical rather than bibliographic: several claims are genuinely traceable and relevant to a variable but do not support the specific temporal, recorded-anomaly, or measurement-reliability proposition scored in a case. Correct source binding cannot cure a claim-to-proposition mismatch.

## 4. Case-proposition adjudication rule

Each case proposition is concrete, bounded to the deterministic temporal result, and deliberately non-causal:

- T1 asks whether the observed direction/status admits a traceable domain interpretation beyond the deterministic trend itself. A claim about general variable importance does not directly support the observed direction.
- T2 asks whether the detected or absent operational mean shift admits a traceable domain interpretation. A general diel or physiological claim does not establish the presence, absence, timestamp, or cause of the shift.
- T3 asks about the meaning of a recorded/programmatic observation anomaly as an observation-quality event. Biological risk evidence is not evidence about a timestamp gap or publisher QC event.
- T4 asks whether the corpus contains evidence about measurement/sensor reliability. Fish physiology, suitable ranges, and environmental processes do not support instrument reliability unless the claim actually addresses measurement, sensor behavior, sampling reliability, or instrument/context limitations.

Propositions do not assert management advice or case-specific causation. `PARTIALLY_SUPPORTED` is allowed only when a claim supports an explicit temporal or process context while leaving the case direction/event unresolved. `INSUFFICIENT_EVIDENCE` is used when only topical relevance, hard incompatibility, or unresolved transfer remains.

## 5. Claim-to-proposition support taxonomy

| Relation | Operational audit meaning |
|---|---|
| `DIRECT_SUPPORT` | The claim directly supports the concrete case proposition within its context limits. These IDs are the proposed acceptable support set. |
| `PARTIAL_OR_CONTEXTUAL_SUPPORT` | The claim supports a bounded part or temporal context but not the case-specific direction/event/cause. These IDs are the proposed partial support set. |
| `RELATED_BUT_NOT_SUPPORTING` | The claim concerns the variable but does not logically support the scored proposition. |
| `INAPPLICABLE` | A hard species/system/salinity/context conflict prevents transfer. |
| `UNKNOWN_RELATION` | A material context required for transfer is absent from the frozen case and claim. |

Across the 24 cases, no frozen claim qualified as `DIRECT_SUPPORT` for the specific proposition. Only three claims supplied repeatable partial temporal/process context: `KFS03` for short-window pond DO variability, `KFS11` for diel pH variability, and `KFS16` for a bounded physical consequence relevant to one valid decreasing-temperature trend. This does not make the corpus meaningless; it means the gold must not promote contextual evidence into full support.

## 6. 24-case audit matrix

`direct_support_claim_ids` and `partial_contextual_support_claim_ids` are also the proposed acceptable and proposed partial support sets, respectively. `—` means an empty set.

| stage5_case_id | source_stage4_case_id | task_type | variable | deterministic_temporal_result | analysis_status | case_knowledge_proposition | direct_support_claim_ids | partial_contextual_support_claim_ids | related_but_non_supporting_claim_ids | inapplicable_claim_ids | unknown_relation_claim_ids | proposed_expected_knowledge_conclusion | adjudication_basis | current_expected_knowledge_conclusion | current_acceptable_support_claim_ids | current_partial_support_claim_ids | conclusion_changed | support_set_changed | construct_issue_type |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| `s5ke_118950975fbdbb0cf0cb` | `s4bv_054397cde801fdd8d8bf` | T1 | DO | increasing; 17.14→17.88 mg/L; 15:00–17:45 | OK | The observed 2.75-hour DO increase admits a bounded non-causal pond-domain interpretation for Rohu/Catla culture. | — | `KFS03` | `KFS02,KFS04,KFS05,KFS06,KFS07` | `KFS08` | `KFS01` | `PARTIALLY_SUPPORTED` | KFS03 supplies diel variability context but does not support this direction or a case cause. | `SUPPORTED` | `KFS02,KFS03,KFS04,KFS05` | `KFS06,KFS07` | YES | YES | `VARIABLE_LEVEL_OVERGENERALIZATION` |
| `s5ke_9d6e281182664cde3a79` | `s4bv_e077c5809c06da4d824f` | T1 | DO | decreasing; 11.57→10.64 mg/L; 19:00–21:45 | OK | The observed 2.75-hour DO decrease admits a bounded non-causal pond-domain interpretation for Rohu/Catla culture. | — | `KFS03` | `KFS02,KFS04,KFS05,KFS06,KFS07` | `KFS08` | `KFS01` | `PARTIALLY_SUPPORTED` | Diel DO variability is contextual only; no claim establishes the evening decrease or its cause. | `SUPPORTED` | `KFS02,KFS03,KFS04,KFS05` | `KFS06,KFS07` | YES | YES | `VARIABLE_LEVEL_OVERGENERALIZATION` |
| `s5ke_e6a23269a9f7a446dcc4` | `s4bv_1330ba4b10e1128a47b1` | T1 | pH | insufficient; one value 8.65 | INSUFFICIENT | A one-observation pH window supplies no temporal pattern for a case-level domain interpretation. | — | — | `KFS10,KFS11,KFS12` | `KFS13,KFS14` | `KFS09` | `INSUFFICIENT_EVIDENCE` | External pH knowledge cannot create a trend absent temporal Observation Evidence. | `SUPPORTED` | `KFS10,KFS11,KFS12` | — | YES | YES | `INSUFFICIENT_SPECIFIC_EVIDENCE` |
| `s5ke_f8b77645467b3c1ba878` | `s4bv_39cdf587eef82578aed4` | T1 | pH | decreasing; 8.64→8.61; 02:30–05:15 | OK | The observed small overnight pH decrease admits a bounded non-causal pond-domain interpretation for Rohu/Catla culture. | — | `KFS11` | `KFS10,KFS12` | `KFS13,KFS14` | `KFS09` | `PARTIALLY_SUPPORTED` | KFS11 supports diel context, not the exact direction, magnitude, or case cause. | `SUPPORTED` | `KFS10,KFS11,KFS12` | — | YES | YES | `VARIABLE_LEVEL_OVERGENERALIZATION` |
| `s5ke_bd71af68aae884a2b297` | `s4bv_d4429e53cfb1d2756537` | T1 | temperature | conflicting; 27.75 and 25.85 at one timestamp | CONFLICTING | Conflicting same-timestamp temperature records prevent a single trend proposition; biological claims cannot resolve the record conflict. | — | — | `KFS16,KFS17,KFS18,KFS19,KFS20,KFS21,KFS22` | — | `KFS15` | `INSUFFICIENT_EVIDENCE` | The case lacks a valid temporal direction for Knowledge Evidence to interpret. | `SUPPORTED` | `KFS16,KFS17` | `KFS15,KFS18,KFS19,KFS20,KFS21,KFS22` | YES | YES | `INSUFFICIENT_SPECIFIC_EVIDENCE` |
| `s5ke_63c8d0c0e5499c86c7eb` | `s4bv_d6b1c9bb30b3ebe75b91` | T1 | temperature | decreasing; 26.6→26.2 °C; 18:30–21:15 | OK | The observed 2.75-hour temperature decrease admits a bounded non-causal pond-domain interpretation for Rohu/Catla culture. | — | `KFS16` | `KFS17,KFS18,KFS19,KFS20,KFS21,KFS22` | — | `KFS15` | `PARTIALLY_SUPPORTED` | KFS16 gives a bounded physical consequence of temperature change, not support for this trend's occurrence or cause. | `SUPPORTED` | `KFS16,KFS17` | `KFS15,KFS18,KFS19,KFS20,KFS21,KFS22` | YES | YES | `VARIABLE_LEVEL_OVERGENERALIZATION` |
| `s5ke_fb40e7a719557dd94211` | `s4bv_2044aa4ee11b7700a44f` | T2 | DO | no operational mean shift; 05:30–08:15 | OK | The absence of an operational DO mean shift in this 2.75-hour window admits a bounded non-causal pond-domain interpretation. | — | `KFS03` | `KFS02,KFS04,KFS05,KFS06,KFS07` | `KFS08` | `KFS01` | `PARTIALLY_SUPPORTED` | KFS03 supplies temporal variability context but does not establish absence of a shift. | `SUPPORTED` | `KFS02,KFS03,KFS04,KFS05` | `KFS06,KFS07` | YES | YES | `TASK_LEVEL_OVERGENERALIZATION` |
| `s5ke_102008e9bc2ded111735` | `s4bv_970383a9e1f85747a85e` | T2 | DO | downward shift at 01:45; magnitude −1.4157 mg/L | OK | The detected overnight downward DO mean shift admits a bounded non-causal pond-domain interpretation without assigning a case-specific cause. | — | `KFS03` | `KFS02,KFS04,KFS05,KFS06,KFS07` | `KFS08` | `KFS01` | `PARTIALLY_SUPPORTED` | Diel variability is relevant context; no claim establishes this shift, timestamp, magnitude, or cause. | `SUPPORTED` | `KFS02,KFS03,KFS04,KFS05` | `KFS06,KFS07` | YES | YES | `TASK_LEVEL_OVERGENERALIZATION` |
| `s5ke_9e4804b783c28e3be17c` | `s4bv_18c801a5a058e72d8ac0` | T2 | pH | no operational mean shift; 22:15–01:00 | OK | The absence of an operational pH mean shift in this overnight window admits a bounded non-causal pond-domain interpretation. | — | `KFS11` | `KFS10,KFS12` | `KFS13,KFS14` | `KFS09` | `PARTIALLY_SUPPORTED` | Diel pH variation is context only and does not establish absence of a shift. | `SUPPORTED` | `KFS10,KFS11,KFS12` | — | YES | YES | `TASK_LEVEL_OVERGENERALIZATION` |
| `s5ke_e9e0a972f6c858b01fcc` | `s4bv_23e01796657388771ee0` | T2 | pH | no operational mean shift; 00:30–03:15 | OK | The absence of an operational pH mean shift in this overnight window admits a bounded non-causal pond-domain interpretation. | — | `KFS11` | `KFS10,KFS12` | `KFS13,KFS14` | `KFS09` | `PARTIALLY_SUPPORTED` | KFS11 contextualizes diel behavior but does not support the no-shift result itself. | `SUPPORTED` | `KFS10,KFS11,KFS12` | — | YES | YES | `TASK_LEVEL_OVERGENERALIZATION` |
| `s5ke_df053b41832b7b17f903` | `s4bv_b76329f2e53ec3a28645` | T2 | temperature | no operational mean shift; 15:45–18:30 | OK | The absence of an operational temperature mean shift in this 2.75-hour window has case-specific support in the frozen corpus. | — | — | `KFS16,KFS17,KFS18,KFS19,KFS20,KFS21,KFS22` | — | `KFS15` | `INSUFFICIENT_EVIDENCE` | Available claims concern oxygen consequences, ranges, or physiology, not temporal stability/no shift. | `SUPPORTED` | `KFS16,KFS17` | `KFS15,KFS18,KFS19,KFS20,KFS21,KFS22` | YES | YES | `TASK_LEVEL_OVERGENERALIZATION` |
| `s5ke_d0f9104209976494b918` | `s4bv_c20957b38fb268815cf9` | T2 | temperature | no operational mean shift; 22:45–01:30 | OK | The absence of an operational temperature mean shift in this overnight window has case-specific support in the frozen corpus. | — | — | `KFS16,KFS17,KFS18,KFS19,KFS20,KFS21,KFS22` | — | `KFS15` | `INSUFFICIENT_EVIDENCE` | No frozen claim supports the observed absence of a temperature shift. | `SUPPORTED` | `KFS16,KFS17` | `KFS15,KFS18,KFS19,KFS20,KFS21,KFS22` | YES | YES | `TASK_LEVEL_OVERGENERALIZATION` |
| `s5ke_54044f17d07da0d42307` | `s4bv_163fcfe3e05c33df6ca2` | T3 | DO | recorded QC event `DO_jump_>2` | OK | The recorded DO jump flag is an observation anomaly; the knowledge proposition concerns evidence about that recorded anomaly, not biological harm. | — | — | `KFS02,KFS03,KFS04,KFS05,KFS06,KFS07` | `KFS08` | `KFS01` | `INSUFFICIENT_EVIDENCE` | Pond processes and fish oxygen physiology do not validate or explain a publisher QC jump flag. | `PARTIALLY_SUPPORTED` | — | `KFS06,KFS07` | YES | YES | `CLAIM_DOES_NOT_SUPPORT_SPECIFIC_PROPOSITION` |
| `s5ke_3dede8097ce751fedd8c` | `s4bv_93ab8a2c113e0150d003` | T3 | DO | recorded QC event `time_gap_>20min` | OK | The recorded timestamp-gap flag is an observation anomaly; the knowledge proposition concerns evidence about the gap, not DO biology. | — | — | `KFS02,KFS03,KFS04,KFS05,KFS06,KFS07` | `KFS08` | `KFS01` | `INSUFFICIENT_EVIDENCE` | No DO claim addresses timestamp completeness or sampling gaps. | `PARTIALLY_SUPPORTED` | — | `KFS06,KFS07` | YES | YES | `CLAIM_DOES_NOT_SUPPORT_SPECIFIC_PROPOSITION` |
| `s5ke_b83c4549291ff4275190` | `s4bv_a5e3fd0141459c7fa144` | T3 | pH | programmatic and recorded timestamp gap | OK | The duplicated timestamp-gap evidence is an observation anomaly; the proposition concerns record continuity, not pH effects. | — | — | `KFS10,KFS11,KFS12` | `KFS13,KFS14` | `KFS09` | `INSUFFICIENT_EVIDENCE` | No pH claim addresses record continuity or timestamp reliability. | `INSUFFICIENT_EVIDENCE` | — | — | NO | NO | `NONE` |
| `s5ke_d078e293677d4b2b9adb` | `s4bv_b49e190e9d1476859d41` | T3 | pH | programmatic and recorded timestamp gap | OK | The two-hour timestamp-gap evidence is an observation anomaly; the proposition concerns record continuity, not pH effects. | — | — | `KFS10,KFS11,KFS12` | `KFS13,KFS14` | `KFS09` | `INSUFFICIENT_EVIDENCE` | Variable-relevant claims do not support the recorded gap proposition. | `INSUFFICIENT_EVIDENCE` | — | — | NO | NO | `NONE` |
| `s5ke_610711a751bb5cb522d1` | `s4bv_4ace01dd991442a98c5b` | T3 | temperature | recorded QC event `time_gap_>20min` | OK | The recorded timestamp-gap flag is an observation anomaly; the proposition concerns record continuity, not thermal physiology. | — | — | `KFS16,KFS17,KFS18,KFS19,KFS20,KFS21,KFS22` | — | `KFS15` | `INSUFFICIENT_EVIDENCE` | Temperature process/range/tolerance claims do not address timestamp gaps. | `PARTIALLY_SUPPORTED` | — | `KFS15,KFS18,KFS19,KFS20,KFS21,KFS22` | YES | YES | `CLAIM_DOES_NOT_SUPPORT_SPECIFIC_PROPOSITION` |
| `s5ke_21220d3655487dfa99b9` | `s4bv_5aa5bc6dd6e4d6dc8565` | T3 | temperature | programmatic and recorded timestamp gap | OK | The duplicated timestamp-gap evidence is an observation anomaly; the proposition concerns record continuity, not thermal biology. | — | — | `KFS16,KFS17,KFS18,KFS19,KFS20,KFS21,KFS22` | — | `KFS15` | `INSUFFICIENT_EVIDENCE` | No temperature claim supports the measurement-timing anomaly. | `PARTIALLY_SUPPORTED` | — | `KFS15,KFS18,KFS19,KFS20,KFS21,KFS22` | YES | YES | `CLAIM_DOES_NOT_SUPPORT_SPECIFIC_PROPOSITION` |
| `s5ke_c814d3e2afda889ddf66` | `s4bv_7559702bab0f625d80a1` | T4 | DO | zero, `DO_<0.1`, calibration-context evidence | OK | The record supports rechecking DO reliability; the knowledge proposition asks whether the corpus contains DO measurement/sensor reliability evidence. | — | — | `KFS02,KFS03,KFS04,KFS05,KFS06,KFS07` | `KFS08` | `KFS01` | `INSUFFICIENT_EVIDENCE` | The corpus has no DO sensor/reliability claim; biological and pond-process evidence is not measurement evidence. | `INSUFFICIENT_EVIDENCE` | — | — | NO | NO | `NONE` |
| `s5ke_2b512eacc7035927a216` | `s4bv_80a07ded40eb121af3a8` | T4 | DO | zero and `DO_<0.1` | OK | The zero/QC record supports rechecking DO reliability; the knowledge proposition asks for independent measurement/sensor reliability evidence. | — | — | `KFS02,KFS03,KFS04,KFS05,KFS06,KFS07` | `KFS08` | `KFS01` | `INSUFFICIENT_EVIDENCE` | No frozen claim addresses DO instrument behavior or reliability. | `INSUFFICIENT_EVIDENCE` | — | — | NO | NO | `NONE` |
| `s5ke_3c240aa04a9e5b95a161` | `s4bv_18ef73c2d15a239bc47a` | T4 | pH | zero, out-of-range/jump QC, calibration-context evidence | OK | The record supports rechecking pH reliability; the knowledge proposition asks whether the corpus contains pH measurement/sensor reliability evidence. | — | — | `KFS10,KFS11,KFS12` | `KFS13,KFS14` | `KFS09` | `INSUFFICIENT_EVIDENCE` | Suitable-range and biological-effect claims do not establish sensor reliability. | `INSUFFICIENT_EVIDENCE` | — | — | NO | NO | `NONE` |
| `s5ke_9f978b8da9e8f72bca47` | `s4bv_4319dd441e550be7589a` | T4 | pH | zero and out-of-range QC | OK | The zero/out-of-range record supports rechecking pH reliability; the knowledge proposition asks for independent sensor/reliability evidence. | — | — | `KFS10,KFS11,KFS12` | `KFS13,KFS14` | `KFS09` | `INSUFFICIENT_EVIDENCE` | The corpus contains no claim about pH probe behavior, failure, or reliability. | `INSUFFICIENT_EVIDENCE` | — | — | NO | NO | `NONE` |
| `s5ke_8e253a00a5987a5356ff` | `s4bv_02720c07b5ca5013844e` | T4 | temperature | zero artifact | OK | The zero artifact supports rechecking temperature reliability; the knowledge proposition asks whether the corpus contains temperature sensor/reliability evidence. | — | — | `KFS16,KFS17,KFS18,KFS19,KFS20,KFS21,KFS22` | — | `KFS15` | `INSUFFICIENT_EVIDENCE` | Thermal process and physiology claims do not support instrument reliability. | `PARTIALLY_SUPPORTED` | — | `KFS15,KFS18,KFS19,KFS20,KFS21,KFS22` | YES | YES | `MEASUREMENT_VS_BIOLOGY_MISMATCH` |
| `s5ke_74595ab23b55881dcd94` | `s4bv_9813ec2f8af480f56b4a` | T4 | temperature | recorded calibration context | OK | The recorded calibration context supports rechecking temperature reliability; the knowledge proposition asks for independent sensor/reliability evidence. | — | — | `KFS16,KFS17,KFS18,KFS19,KFS20,KFS21,KFS22` | — | `KFS15` | `INSUFFICIENT_EVIDENCE` | Laboratory tolerance and pond-process claims do not address calibration or sensor reliability. | `PARTIALLY_SUPPORTED` | — | `KFS15,KFS18,KFS19,KFS20,KFS21,KFS22` | YES | YES | `MEASUREMENT_VS_BIOLOGY_MISMATCH` |

## 7. Task-level findings

| Task | Current conclusions | Proposed conclusions | Conclusion changes | Support-set changes | Finding |
|---|---|---|---:|---:|---|
| T1 | 6 supported | 4 partial, 2 insufficient | 6 | 6 | Valid DO/pH/temperature trends have only bounded context; one pH case is insufficient and one temperature case is conflicting. |
| T2 | 6 supported | 4 partial, 2 insufficient | 6 | 6 | DO/pH diel claims are contextual only; no claim supports the two temperature no-shift propositions. |
| T3 | 4 partial, 2 insufficient | 6 insufficient | 4 | 4 | Physiology and environmental claims cannot support recorded QC/timestamp anomalies. |
| T4 | 2 partial, 4 insufficient | 6 insufficient | 2 | 2 | No frozen claim addresses sensor behavior, calibration reliability, or measurement failure. |

Answer to Q1: **No.** The current `T1/T2 = SUPPORTED` rule does not independently hold. A valid temporal result plus a variable-relevant source does not create direct support for that result's direction, presence/absence of a shift, timestamp, or cause. Proposed T1/T2 contain no fully supported case: each has four partial and two insufficient cases.

## 8. Variable-level findings

| Variable | Current conclusions | Proposed conclusions | Conclusion changes | Support-set changes | Main boundary |
|---|---|---|---:|---:|---|
| DO | 4 supported, 2 partial, 2 insufficient | 4 partial, 4 insufficient | 6 | 6 | `KFS03` offers diel context; low-oxygen, physiology, and temperature-capacity claims do not support a specific trend/shift or QC/sensor event. |
| pH | 4 supported, 4 insufficient | 3 partial, 5 insufficient | 4 | 4 | `KFS11` offers diel context; suitability/caveat claims do not support a temporal result, record gap, or probe reliability. |
| temperature | 4 supported, 4 partial | 1 partial, 7 insufficient | 8 | 8 | Range/tolerance/oxygen-consequence claims do not support temperature stability, timestamp anomalies, or sensor reliability. |

Answer to Q2: **No.** A variable-shared acceptable set cannot satisfy “claim truly supports the proposition.” The same DO set currently spans increasing/decreasing trends, detected/absent shifts, observation anomalies, and sensor-recheck cases even though those propositions have different logical predicates. Variable match is necessary for topical relevance but insufficient for proposition support.

## 9. Current-vs-proposed gold differences

### Overall distributions

| Conclusion | Current | Proposed |
|---|---:|---:|
| `SUPPORTED` | 12 | 0 |
| `PARTIALLY_SUPPORTED` | 6 | 8 |
| `INSUFFICIENT_EVIDENCE` | 6 | 16 |

```text
N_CASES_CONCLUSION_UNCHANGED = 6
N_CASES_CONCLUSION_CHANGED = 18
N_CASES_SUPPORT_SET_UNCHANGED = 6
N_CASES_SUPPORT_SET_CHANGED = 18
```

The six unchanged cases are T3 pH (2), T4 DO (2), and T4 pH (2). Their current empty acceptable/partial sets remain correct. All other cases require a conclusion and support-set correction.

### Construct issue counts

| construct_issue_type | Cases |
|---|---:|
| `NONE` | 6 |
| `VARIABLE_LEVEL_OVERGENERALIZATION` | 4 |
| `TASK_LEVEL_OVERGENERALIZATION` | 6 |
| `CLAIM_DOES_NOT_SUPPORT_SPECIFIC_PROPOSITION` | 4 |
| `CAUSAL_STRENGTH_OVERREACH` | 0 |
| `MEASUREMENT_VS_BIOLOGY_MISMATCH` | 2 |
| `SPECIES_CONTEXT_TRANSFER_LIMIT` | 0 as sole primary issue; captured in relation-level limits |
| `LIFE_STAGE_CONTEXT_LIMIT` | 0 as sole primary issue; captured in relation-level limits |
| `SYSTEM_CONTEXT_LIMIT` | 0 as sole primary issue; captured in relation-level limits |
| `INSUFFICIENT_SPECIFIC_EVIDENCE` | 2 |
| `OTHER_BOUNDED` | 0 |

Answer to Q3: the implicit scored propositions are overstrong in all 12 current T1/T2 supported cases, both DO and both temperature T3 cases, and both temperature T4 cases. The two most acute T1 examples are the single-point pH case and conflicting same-timestamp temperature case, for which no valid temporal proposition exists to support.

Answer to Q4: claims that are related but do not support the specific proposition include:

- `KFS02` and `KFS04-KFS05`: pond DO capacity/low-exposure context does not establish a short-window DO trend or mean shift;
- `KFS06-KFS07`: laboratory oxygen-consumption physiology does not explain pond-water temporal patterns, QC jumps, timestamp gaps, or sensor reliability;
- `KFS10` and `KFS12`: suitable-range and context-caveat claims do not establish a pH direction/no-shift result or measurement anomaly;
- `KFS16-KFS17`: temperature consequences for oxygen do not establish a temperature trend/no-shift result or instrument reliability;
- `KFS18-KFS22`: Catla/Indian-major-carp ranges and laboratory tolerance responses do not support case-specific temperature timing, anomalies, or sensors;
- `KFS01`, `KFS09`, and `KFS15`: pathogen-context transfer remains unknown because the cases contain no matching pathogen context;
- `KFS08`, `KFS13`, and `KFS14`: shrimp laboratory evidence is inapplicable to the frozen Rohu/Catla pond target.

## 10. Corpus construct sufficiency

```text
CORPUS_CONSTRUCT_SUFFICIENCY = CONDITIONAL
```

The 22 claims remain sufficient for a meaningful, selective RQ2 benchmark if the gold is corrected. Eight cases retain explicit partial/contextual support and sixteen correctly test insufficient-evidence behavior. Insufficient cases are not a corpus failure; they are important selective-reasoning signals.

The condition is substantive: under the proposed case-level propositions, the corpus contains no direct-support case and therefore no proposed `SUPPORTED` stratum. Final RQ2 reporting must disclose that surface rather than interpret contextual relevance as full support. This bounded corpus can test correct partial attribution, unsupported-attribution avoidance, and evidence insufficiency, but it cannot support the current 12 fully-supported labels.

No corpus expansion is required by this audit. A future decision to add direct-support propositions or claims would be a new, separately authorized design task, not a repair justified here.

## 11. Benchmark construct-validity decision

```text
CURRENT_STAGE5_GOLD_CONSTRUCT = BOUNDED_CASE_LEVEL_CORRECTION_REQUIRED
```

The current gold is not valid as-is because 18 cases contain conclusion/support-set assignments that can directly alter all three primary RQ2 metrics. The flaw is systematic but bounded: task-level `SUPPORTED` defaults and variable-shared support sets over-promote topical evidence. The corpus and temporal case substrate remain usable, so fundamental redesign is not required.

Answers to the five required questions:

1. **All T1/T2 supported?** No; proposed T1/T2 are 8 partial and 4 insufficient in total.
2. **Variable-shared support sets sufficient?** No; support must bind to the case proposition, not merely its variable.
3. **Which propositions are overstrong?** The 18 changed cases listed in the matrix, especially invalid/conflicting T1 cases, all T2 full-support labels, T3 DO/temperature anomaly labels, and T4 temperature measurement labels.
4. **Which claims are merely related?** The grouped claim list in Section 9 identifies the main non-supporting relations; only `KFS03`, `KFS11`, and one bounded use of `KFS16` remain partial/contextual.
5. **Can the correction retain the experimental substrate?** Yes: the same 22 claims, 24 source Stage 4 cases, BM25 algorithm/parameters, model/provider binding, and prompt templates can be retained. Public case-level proposition material and derived identities/hashes may need deterministic regeneration, but this is not prompt tuning or retrieval tuning.

## 12. Proposed bounded correction surface

No correction is implemented in this audit. Subject to GPT review, the minimal correction surface is:

1. freeze one explicit case-level knowledge proposition for each of the 24 cases and expose the same proposition to every baseline;
2. replace current expected conclusions with the matrix's proposed conclusions;
3. set all proposed acceptable/direct support sets to empty;
4. retain only these partial sets: `KFS03` for four DO T1/T2 cases, `KFS11` for one valid pH T1 case and two pH T2 cases, and `KFS16` for one valid temperature T1 case;
5. retain existing inapplicable controls (`KFS08` for DO; `KFS13,KFS14` for pH) and explicitly preserve unknown pathogen-context relations (`KFS01`, `KFS09`, `KFS15`);
6. regenerate only necessary public/hidden gold hashes, case identities/case-set hash if proposition material is identity-bound, and derived eligibility/support flags;
7. bind the evaluator to the corrected per-case proposition and support sets without changing the frozen primary metric definitions.

```text
SAME_22_CLAIM_CORPUS_CAN_BE_RETAINED = YES
SAME_24_SOURCE_STAGE4_CASES_CAN_BE_RETAINED = YES
BM25_CHANGE_REQUIRED = NO
PROMPT_CHANGE_REQUIRED = NO
MODEL_CHANGE_REQUIRED = NO
PROVIDER_CHANGE_REQUIRED = NO
```

The prompt template can remain unchanged; inserting corrected public case proposition material is a case-data correction, not prompt optimization. Deterministic retrieval may be recomputed after case identity/public material changes, but its corpus, algorithm, fields, parameters, top-k, and tuning status need not change. Retrieval outcomes must not feed back into gold.

## 13. Explicitly deferred work

This audit does not:

- modify `stage5_cases.py`, the corpus, evaluator, protocol, retrieval, tests, manifests, or runtime artifacts;
- implement or freeze corrected gold before GPT review;
- read or score real Stage 5 model output;
- rerun B1/B2/B3 or call any provider;
- interpret H2 using run #1;
- add sources/claims, tune BM25/top-k, alter prompts/model/provider, or enter Stage 6;
- implement B4, T5 runtime, a Dual-Evidence Controller, or any Stage 6/7 component.

## 14. Stop state

```text
FILES_CREATED = 1
FILES_MODIFIED = 0
CODE_MODIFIED = 0
TESTS_MODIFIED = 0
DATA_MODIFIED = 0

CASES_AUDITED = 24
CLAIMS_AVAILABLE = 22

T1_CASES_AUDITED = 6
T2_CASES_AUDITED = 6
T3_CASES_AUDITED = 6
T4_CASES_AUDITED = 6

DO_CASES_AUDITED = 8
PH_CASES_AUDITED = 8
TEMPERATURE_CASES_AUDITED = 8

STAGE5_REAL_RUN_1 = PRESERVED_AS_VALID_DIAGNOSTIC_RUN
STAGE5_REAL_RUN_1_FINAL_H2_SCORE_USE = NO
STAGE6_AUTHORIZED = NO

FINAL_STATUS = STAGE5_GOLD_CONSTRUCT_BOUNDED_CORRECTION_REQUIRED
NEXT = GPT_REVIEW_PROPOSED_CASE_LEVEL_GOLD_ONLY
```
