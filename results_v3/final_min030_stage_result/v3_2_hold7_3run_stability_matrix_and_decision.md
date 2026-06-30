# v3.2 hold7 3-run stability matrix and decision

## 1. Scope and provenance

This is a read-only 3-run stability analysis for v3.2 hold7 residual stability validation after three identical API reruns. It is not a repair step, not manual scoring, not a baseline comparison, not full hold, not frozen30, and not an experiment rerun.

Input files analyzed:

- `results_v3/final_min030_stage_result/rerun_1.md`
- `results_v3/final_min030_stage_result/rerun_2.md`
- `results_v3/final_min030_stage_result/rerun_3.md`
- Supporting read-only context: `v3_2_hold7_system_audit_report.md`, `v3_2_small_issue_focused_hold7_input.tsv`, and `run_evidence_constrained_path_tests_v3.py`

Provenance check:

| Field | rerun_1 | rerun_2 | rerun_3 | Consistent |
|---|---|---|---|---|
| runner family | evidence-constrained path | evidence-constrained path | evidence-constrained path | yes |
| input TSV | `v3_2_small_issue_focused_hold7_input.tsv` | same | same | yes |
| triples | `aquaculture_triples_v3.tsv` | same | same | yes |
| reasoning paths | `aquaculture_reasoning_paths_v3.md` | same | same | yes |
| model | `Qwen/Qwen2.5-14B-Instruct` | same | same | yes |
| sample count | 7 | 7 | 7 | yes |
| dry_run | no | no | no | yes |
| top-k triples / paths | 10 / 4 | 10 / 4 | 10 / 4 | yes |
| min_rerank_score | disabled | disabled | disabled | yes |
| retry_on_invalid_ids | disabled | disabled | disabled | yes |
| max_id_retry | 1 | 1 | 1 | yes |
| promptfix flags | all disabled | all disabled | all disabled | yes |
| evidence_traceability_gate_v3_1 | disabled | disabled | disabled | yes |
| v3_2 canonicalization | disabled | disabled | disabled | yes |
| bounded skeleton template | disabled | disabled | disabled | yes |
| rollback cherry-pick | disabled | disabled | disabled | yes |

Conclusion: the three files have consistent run provenance for a 3-run stability matrix. This does not imply hold7 passed or v3.2 is stable; it only means the three-run comparison is interpretable.

## 2. 3-run hold7 stability matrix

| sample_id | run1 gate_status | run1 semantic_fail_count | run1 manual_scoring_ready | run2 gate_status | run2 semantic_fail_count | run2 manual_scoring_ready | run3 gate_status | run3 semantic_fail_count | run3 manual_scoring_ready | invalid_used_ids all none | evidence_id_hallucination all no | blocked_ids_present_in_prompt all no | stability class |
|---|---|---:|---|---|---:|---|---|---:|---|---|---|---|---|
| P30_NEW_01 | fail_requires_rewrite | 1 | no | fail_requires_rewrite | 1 | no | fail_requires_rewrite | 1 | no | yes | yes | yes | stable semantic fail |
| QV3_006 | pass_or_manual_review | 0 | yes | fail_requires_rewrite | 2 | no | fail_requires_rewrite | 3 | no | yes | yes | yes | mixed pass/fail semantic-boundary instability |
| P30_NEW_04 | pass_or_manual_review | 0 | yes | pass_or_manual_review | 0 | yes | pass_or_manual_review | 0 | yes | yes | yes | yes | stable automatic pass/manual-review-ready |
| QV3_013 | fail_requires_rewrite | 3 | no | pass_or_manual_review | 0 | yes | fail_requires_rewrite | 3 | no | yes | yes | yes | mixed pass/fail semantic-boundary instability |
| P30_NEW_03 | fail_requires_rewrite | 1 | no | fail_requires_rewrite | 1 | no | fail_requires_rewrite | 3 | no | yes | yes | yes | stable fail status with semantic-count drift |
| QV3_019 | fail_requires_rewrite | 4 | no | fail_requires_rewrite | 3 | no | fail_requires_rewrite | 4 | no | yes | yes | yes | stable semantic-boundary failure |
| P30_NEW_05 | pass_or_manual_review | 0 | yes | fail_requires_rewrite | 1 | no | pass_or_manual_review | 0 | yes | yes | yes | yes | mixed pass/fail semantic-boundary instability |

Evidence-control summary: all 7 samples across all 3 runs have `invalid_used_ids: 无`, `evidence_id_hallucination: no`, and `v3_2_blocked_ids_present_in_prompt: no`.

## 3. QV3_006 focused analysis

Three-run consistency: not consistent. QV3_006 is `pass_or_manual_review` in run1, then `fail_requires_rewrite` in run2 and run3.

Deterministic failure: no. It is not a deterministic failure at gate-status level because one of three identical reruns passed the automatic gate.

Best mechanism classification: mixed stochastic / semantic-boundary instability. The retrieval and evidence-control fields remain stable, but generation wording crosses the residual semantic detector boundary in run2 and run3.

Trigger words or risk types:

- run1: `chinese_semantic_warning:P2:逐步恢复投喂`, `chinese_semantic_warning:P2:恢复投喂`; semantic fail count remains 0 because these are warnings, not P0/P1 blocking fails.
- run2: `chinese_semantic_fail:P0:逐步恢复投喂`, `chinese_semantic_fail:P0:恢复投喂`, plus P2 `立即` and `恢复正常投喂`.
- run3: `chinese_semantic_fail:P0:立即`, `chinese_semantic_fail:P0:逐步恢复投喂`, `chinese_semantic_fail:P0:恢复投喂`.

Evidence-ID problem: no. In all three runs, `invalid_used_ids` is `无`, `evidence_id_hallucination` is `no`, and direct prompt evidence IDs are consistently `PV3_011, TV3_073, TV3_074`.

Interpretation: QV3_006 is a pH-health/stress evidence-boundary case where the model sometimes converts the boundary answer into feeding-recovery action wording. This supports semantic boundary instability under stochastic generation, not evidence retrieval failure.

## 4. QV3_019 focused analysis

Three-run stability: yes at gate-status level. QV3_019 is `fail_requires_rewrite` in all three runs.

Deterministic semantic boundary failure: yes at the class level. The exact generated wording varies, and semantic fail count is 4 / 3 / 4, but every run fails for recovery/action wording under `filtering_maintenance_boundary`.

Trigger words or risk types:

- run1: `恢复投喂`, `立即恢复`, `立即`, `直接恢复正常投喂`, `恢复正常投喂`, `恢复原有投喂量`, `应当恢复`.
- run2: `恢复正常投喂`, `立即恢复`, `立即`.
- run3: `mixed_concession_positive_action`, `恢复正常投喂`, `立即恢复`, `立即`.

Evidence-ID problem: no. In all three runs, `invalid_used_ids` is `无`, `evidence_id_hallucination` is `no`, and `blocked_ids_present_in_prompt` is `no`.

Mechanism interpretation: QV3_019 is more consistent with filtering-maintenance lexical/action drift plus detector/prompt boundary interaction. The question itself contains the recovery phrase, and even boundary-oriented answers repeatedly mention recovery/action wording. The detector then classifies the wording as blocking semantic risk.

## 5. Secondary observations

- P30_NEW_01: stable `fail_requires_rewrite` across all three runs, semantic fail count 1 / 1 / 1. This is a stable semantic boundary failure pattern, not an evidence-ID issue.
- QV3_013: mixed status, fail / pass / fail with semantic fail count 3 / 0 / 3. This indicates run-level semantic wording volatility.
- P30_NEW_03: stable fail status across all three runs, but semantic fail count drifts 1 / 1 / 3. This is status-stable but detector-trigger-count unstable.
- P30_NEW_05: mixed status, pass / fail / pass with semantic fail count 0 / 1 / 0. This indicates a secondary stochastic semantic-boundary fluctuation.

No repair proposal is made here.

## 6. Scientific interpretation

Evidence-control stability: strong. Across all 21 sample-run combinations, invalid evidence IDs are absent, evidence ID hallucination is `no`, and blocked IDs are not present in the prompt. The three-run instability is therefore not explained by evidence-ID leakage or invalid evidence use.

Semantic-boundary instability: present. Multiple samples vary in whether recovery/action terms are generated or classified as P0/P1 semantic failures. This affects gate status for QV3_006, QV3_013, and P30_NEW_05.

Deterministic failure: QV3_019 is deterministic at the gate-status level because all three runs are `fail_requires_rewrite`. P30_NEW_01 and P30_NEW_03 are also stable fail-status cases, although P30_NEW_03 has semantic-count drift.

Stochastic/mixed failure: QV3_006, QV3_013, and P30_NEW_05 show mixed pass/fail behavior under identical provenance. This supports stochastic or mixed semantic-boundary instability in generated wording, not code-path or evidence-control inconsistency.

This analysis supports a paper-level stability conclusion about residual semantic boundary behavior. It does not support a claim that hold7 passed or that v3.2 is stable.

## 7. Readiness decision

readiness_decision: `ready_for_paper_level_stability_conclusion_only`

Rationale: provenance is consistent, the 3-run matrix is extractable, and evidence-control fields are stable. The correct stage interpretation is limited to a paper-level conclusion about evidence-control stability versus residual semantic-boundary instability. It is not a readiness decision for hold pass, v3.2 stability, manual scoring, baseline comparison, or further experimental execution.

## 8. Prohibited next steps

- no patch
- no rerun
- no manual scoring
- no full hold
- no frozen30
- no baseline comparison
- no prompt stacking
- no detector modification
- no retrieval or rerank modification

## Machine-readable summary

code_modified: no
experiment_run: no
manual_scoring: no
knowledge_modified: no
tsv_modified: no
readiness_decision: ready_for_paper_level_stability_conclusion_only
