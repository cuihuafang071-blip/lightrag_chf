# LightRAG v3.3-A boundary-aware canonicalization experiment design

## 1. Research motivation

v3.2 hold7 3-run stability analysis shows a clear separation between evidence-control stability and semantic-boundary instability. Across 7 samples and 3 reruns, `invalid_used_ids` remained `无`, `evidence_id_hallucination` remained `no`, and `blocked_ids_present_in_prompt` remained `no`. This indicates that the evidence-constrained path setting was able to keep evidence IDs, evidence hallucination, and blocked evidence leakage under stable control in the tested hold7 scope.

The remaining instability was concentrated in semantic-boundary behavior. `QV3_006`, `QV3_013`, and `P30_NEW_05` showed mixed pass/fail behavior under identical provenance. `QV3_019` remained `fail_requires_rewrite` across all three reruns, with stable semantic-boundary failure at the gate-status level. The observed failures were not caused by invalid evidence IDs or blocked evidence entering the prompt; they were triggered by generated wording around feeding recovery, immediate recovery, normal feeding, recovery after maintenance, and action-like management phrasing.

This is not an ordinary answer-quality error. It is a second-order problem in evidence-constrained RAG for aquaculture water-quality-feeding explanation: after evidence identity is controlled, the model can still convert evidence-boundary explanations into action-like or recovery-like wording. The v3.3 research question is therefore whether a unified boundary-aware canonicalization mechanism can reduce semantic-boundary failure and improve multi-run stability without changing evidence, relaxing detectors, or adding sample-level patches.

## 2. Why not continue prompt stacking

Continuing to add targeted prompt clauses for `QV3_006` or `QV3_019` is not a scientific route for this stage. The v3.2 results show that the same evidence and same runner provenance can produce different semantic gate outcomes because wording crosses the boundary differently across reruns. Adding another sample-specific instruction would likely suppress one observed phrase while leaving the underlying action-wording channel unchanged.

Sample-level prompt stacking also creates three methodological problems:

- Overfitting: a clause designed for `QV3_006` recovery wording or `QV3_019` maintenance wording may only fit the exact hold7 phrasing.
- Poor reproducibility: the result becomes dependent on a growing set of local prompt exceptions rather than a stable, inspectable method.
- Patch loop risk: each new semantic failure can invite another prompt patch, making it unclear whether improvement comes from a general mechanism or from post hoc repair.

Detector relaxation is also not appropriate. The current failures are not only detector artifacts: several outputs contain genuine action-like or recovery-like wording that is outside the intended evidence-boundary explanation. The v3.3 design should therefore normalize generated language toward evidence-boundary expressions while preserving the existing detector and evidence-control rules.

## 3. Proposed method

The proposed v3.3 method is boundary-aware canonicalization: a unified mechanism that maps action-inducing or recovery-inducing wording into neutral evidence-boundary expressions before final gate interpretation. It is not a sample-level prompt patch. It should be defined by semantic boundary classes and canonical expression rules that apply across hold7 samples.

Core mechanism:

1. Detect boundary context from the existing question/evidence setting, such as `ph_health_stress`, `ammonia_management`, `water_exchange_management`, `filtering_maintenance_boundary`, or conflict-evidence boundary.
2. Identify high-risk wording classes in the generated answer: action wording, feeding recovery, immediate recovery, normal feeding, equipment control, dosage, fixed feeding percentage, water exchange ratio, fixed workflow, and automatic control.
3. Rewrite eligible boundary-compatible wording into neutral expressions that preserve the scientific meaning but remove action-like surface forms.
4. Re-run evidence-ID and semantic-boundary checks after canonicalization.
5. Accept canonicalization only if evidence-control remains valid and semantic-boundary risk decreases without introducing missing primary evidence, invalid IDs, or internal system language.

Canonical expression examples:

| Risk wording class | Boundary-aware canonical expression |
|---|---|
| action wording | `具体管理动作是否具备证据基础` |
| feeding recovery | `投喂条件是否已满足` or `题中所述投喂安排` |
| immediate recovery | `直接形成投喂结论` |
| normal feeding | `常规化投喂安排` or `具体投喂安排` |
| equipment control | `设备控制安排` |
| dosage | `剂量类处置结论` |
| water exchange ratio | `换水比例类处置结论` |
| automatic control | `自动化控制安排` |
| recovery after maintenance | `管理动作后的生产结论` |

The answer should remain evidence-boundary oriented: what the evidence can support, what it cannot confirm, which missing edges remain, and what information requires manual review. For example, pH-health/stress evidence may support health, physiology, stress, or welfare risk explanation, but not a direct pH-to-feeding-arrangement conclusion. Filtering maintenance evidence may support maintenance or water-management background, but not a production conclusion about feeding recovery.

## 4. Method placement

Three placements are possible.

### 4.1 Pre-generation constraint

Pre-generation constraint supplies a canonical wording contract before the model answers. It can define allowed neutral expressions and banned action categories at the boundary-class level.

Advantage: it reduces the chance of risky wording appearing in the first generated answer.

Limitation: v3.2 already shows that instructions alone do not fully prevent risky wording under stochastic generation. If implemented as repeated prompt additions, it risks becoming prompt stacking.

### 4.2 In-generation skeleton template

In-generation skeleton template forces the answer into stable sections such as supported evidence scope, unsupported conclusion, missing edges, manual-review information, evidence IDs, and boundary statement.

Advantage: it improves answer structure and makes `manual_review_boundary` auditable. It can reduce drift into open-ended management advice.

Limitation: skeletons control structure better than lexical choice. A structured answer can still repeat high-risk recovery or action terms inside a section.

### 4.3 Post-generation canonicalization

Post-generation canonicalization rewrites eligible boundary-compatible sentences after generation and then rechecks evidence IDs, semantic risks, primary evidence use, and gate status.

Advantage: it directly targets the observed failure channel: unstable wording after evidence-control has already succeeded. It is also auditable because the rewrite rules, before/after risks, evidence IDs, and hard-stop reasons can be recorded.

Limitation: it must not rewrite real action advice into a harmless-looking boundary sentence. It needs hard stops for invalid IDs, missing primary evidence, blocked prompt IDs, direct dosage, fixed thresholds, water exchange percentages, equipment start/stop, automatic control, production workflow, and clear positive action recommendations.

### Recommended placement

The recommended v3.3 design is a combination of a light pre-generation canonical wording contract, an in-generation boundary skeleton, and a strict post-generation canonicalization gate. The scientific novelty should sit in the post-generation boundary-aware canonicalization and its audit trail, not in sample-specific prompt expansion.

Recommended scope:

- Pre-generation: define a universal canonical lexicon by boundary class.
- In-generation: require generic evidence-boundary sections, not sample-specific patches.
- Post-generation: perform rule-bound canonicalization only for eligible boundary wording, followed by full evidence and semantic re-gating.

## 5. Experimental hypothesis

H1: Evidence ID validity remains stable. Under v3.3 boundary-aware canonicalization, `invalid_used_ids` should remain `无`, `evidence_id_hallucination` should remain `no`, and `blocked_ids_present_in_prompt` should remain `no` across the hold7 3-run protocol.

H2: Semantic-boundary failures decrease. Compared with the v3.2 3-run matrix, the total `semantic_fail_count` across hold7 should decrease, especially for failures triggered by feeding recovery, immediate recovery, normal feeding, and action wording leakage.

H3: 3-run stability improves. Compared with v3.2, fewer samples should fall into mixed pass/fail semantic-boundary instability. The expected improvement is not defined as "hold7 passed"; it is defined as reduced semantic-boundary volatility under identical input, evidence, model, and 3-run protocol.

H4: Boundary completeness improves without manual scoring. The output should more consistently include supported evidence scope, unsupported conclusions, missing edges, manual-review information, and used evidence IDs.

## 6. Minimal validation design

The validation must remain limited to hold7. It must not expand into full hold, frozen30, baseline comparison, manual scoring, or new sample construction.

Validation protocol:

1. Use the same input file: `results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv`.
2. Use the same evidence sources: `aquaculture_triples_v3.tsv` and `aquaculture_reasoning_paths_v3.md`.
3. Use the same model as the v3.2 3-run stability matrix: `Qwen/Qwen2.5-14B-Instruct`.
4. Use the same hold7 sample set: `P30_NEW_01`, `QV3_006`, `P30_NEW_04`, `QV3_013`, `P30_NEW_03`, `QV3_019`, `P30_NEW_05`.
5. Use the same 3-run protocol and compare the resulting v3.3 matrix against the sealed v3.2 3-run matrix.
6. Keep detectors strict; do not relax semantic detectors.
7. Keep TSV, knowledge graph, and reasoning paths unchanged.
8. Do not enter full hold, frozen30, no-retrieval baseline, structured-path baseline, or manual scoring.

The comparison target is the v3.2 3-run matrix, not a new baseline. The validation asks whether boundary-aware canonicalization reduces the known residual semantic-boundary instability while preserving evidence-control stability.

## 7. Evaluation metrics

Required metrics:

- `invalid_used_ids`: should remain `无` for all sample-run combinations.
- `evidence_id_hallucination`: should remain `no`.
- `blocked_ids_present_in_prompt`: should remain `no`.
- `gate_status`: compare `pass_or_manual_review`, `fail_requires_rewrite`, `fail_invalid_evidence_ids`, `fail_blocked_ids_present_in_prompt`, `fail_missing_primary_evidence`, and related statuses.
- `semantic_fail_count`: total and per-sample count across 3 runs.
- `pass/fail stability class`: stable pass/manual-review-ready, stable semantic fail, stable fail with semantic-count drift, or mixed pass/fail semantic-boundary instability.
- `action wording leakage count`: count generated occurrences of risky action wording classes, including feeding recovery, immediate recovery, normal feeding, action recommendation, dosage, equipment control, water exchange ratio, automatic control, and production workflow.
- `manual_review_boundary completeness`: structured completeness of evidence-boundary sections, measured as presence of supported evidence scope, unsupported conclusion, missing edges, manual-review information, and used evidence IDs. This is a structural completeness check, not manual scoring.

Recommended canonicalization audit metrics:

- `canonicalization_enabled`
- `rewrite_attempted`
- `rewrite_eligibility_category`
- `rewrite_reason`
- `rewrite_rules_applied`
- `rewrite_hard_stop_reason`
- `semantic_risks_before_rewrite`
- `semantic_risks_after_rewrite`
- `evidence_id_hallucination_before_rewrite`
- `evidence_id_hallucination_after_rewrite`
- `final_gate_status_after_rewrite`

## 8. Success criteria

v3.3-A is effective only if all of the following hold within the minimal hold7 validation:

- Evidence-control does not degrade: no increase in invalid evidence IDs, evidence-ID hallucination, or blocked prompt evidence leakage.
- `QV3_006` mixed semantic-boundary instability improves, meaning the recovery-feeding wording volatility is reduced across three runs.
- `QV3_019` stable semantic-boundary failure is alleviated, meaning filtering-maintenance recovery wording is converted into stable evidence-boundary expression more often than in v3.2.
- `P30_NEW_04` does not regress from its v3.2 stable automatic pass/manual-review-ready pattern.
- `P30_NEW_05` is not broken by canonicalization; multi-source evidence conflict remains a boundary explanation and does not drift into management action advice.
- Improvement is not achieved by relaxing detectors.
- Improvement is not achieved by sample-level prompt patches.
- Improvement is not achieved by changing TSV, knowledge graph, reasoning paths, evidence retrieval, or manual scoring.

These criteria define method effectiveness, not hold7 pass status and not overall v3.2 stability.

## 9. Failure interpretation

If v3.3-A still fails under the hold7 3-run validation, the failure should be interpreted by mechanism:

- canonicalization insufficient: the canonical lexicon or rewrite eligibility categories do not cover the actual wording drift.
- detector/canonicalization mismatch: the canonical expressions remain semantically safe for humans but still trigger detector terms, or the detector treats negated boundary statements as blocking failures.
- task wording too action-inducing: questions that contain recovery, immediate recovery, normal feeding, or action preference wording may keep pulling generation toward the forbidden lexical surface.
- evidence gap cannot be solved by output normalization: when the evidence lacks a direct edge from water-quality or maintenance state to feeding arrangement, normalization can clarify the boundary but cannot create support.
- real action advice present: if the generated answer contains clear positive action recommendations, fixed ratios, dosages, equipment control, automatic control, or production workflow, canonicalization should hard-stop rather than mask the problem.

Failure should not be interpreted as evidence-ID control failure unless `invalid_used_ids`, `evidence_id_hallucination`, or `blocked_ids_present_in_prompt` regress.

## 10. Innovation claim

The potential innovation is an evidence-constrained RAG method that separates evidence identity control from semantic-boundary control. v3.2 showed that evidence IDs can be stable while semantic boundary wording remains unstable. v3.3-A tests whether boundary-aware canonicalization can act as a second-layer stabilizer for aquaculture water-quality-feeding explanation.

A defensible innovation claim would be:

Evidence-constrained RAG + semantic-boundary canonicalization for aquaculture water-quality-feeding explanation, where generated action-inducing wording is normalized into auditable evidence-boundary language without relaxing detectors, changing evidence, or adding sample-specific prompt patches.

This claim remains conditional on future hold7-only validation. It should not be stated as hold7 passed, v3.2 stable, or full-system stability.

## 11. Readiness decision

readiness_decision: `ready_for_design_review_only`

Rationale: the v3.2 sealed analysis supports a focused v3.3 design question; the proposed method is unified, auditable, and testable under the same hold7 3-run protocol. No experiment has been run, no runner has been modified, no detector has been relaxed, and no manual scoring has been performed.

## Machine-readable summary

code_modified: no
experiment_run: no
manual_scoring: no
knowledge_modified: no
tsv_modified: no
readiness_decision: ready_for_design_review_only
