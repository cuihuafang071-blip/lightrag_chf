# LightRAG v3.3 Boundary-Aware Canonicalization Negative Result Summary

## 1. Scope

This file is the v3.3 negative result summary and phase closure record for the boundary-aware canonicalization experiment.

It is not an experiment run, not a dry-run, not an API run, not manual scoring, not a full hold/frozen30/baseline comparison, and not a final thesis conclusion draft. It does not claim that hold7 passed, that v3.3 is effective, or that v3.3 is stable.

No runner, TSV, knowledge graph, reasoning path, source/topic tag, retrieval/rerank logic, or detector severity was modified for this summary.

## 2. Phase objective

The v3.3 objective was to test whether boundary-aware canonicalization could reduce semantic-boundary failures and improve hold7 stability after evidence-control had already become stable.

The specific method target was post-generation boundary-aware canonicalization plus re-gating: keep evidence IDs, evidence hallucination, blocked evidence leakage, and primary evidence checks stable, then normalize risky action/recovery wording only when the answer could be safely rewritten into evidence-boundary language.

## 3. Evidence base

This summary is based only on completed v3.3 and v3.2 artifacts. It does not introduce new experimental results.

Core v3.3-F and v3.3-FR files:

- `results_v3/final_min030_stage_result/v3_3_boundary_aware_canonicalization_hold7_api_run_1_inspection.md`
- `results_v3/final_min030_stage_result/v3_3_boundary_aware_canonicalization_single_api_failure_revision_analysis.md`

Bounded revision planning and implementation audit chain:

- `results_v3/final_min030_stage_result/v3_3_boundary_aware_canonicalization_bounded_revision_code_plan.md`
- `results_v3/final_min030_stage_result/v3_3_boundary_aware_canonicalization_bounded_revision_code_modification_note.md`
- `results_v3/final_min030_stage_result/v3_3_boundary_aware_canonicalization_bounded_revision_static_inspection.md`
- `results_v3/final_min030_stage_result/v3_3_boundary_aware_canonicalization_bounded_revision_hold7_dry_run_inspection.md`

v3.3-K, v3.3-L, and v3.3-LR files:

- `results_v3/final_min030_stage_result/v3_3_boundary_aware_canonicalization_bounded_revision_hold7_api_run_1_inspection.md`
- `results_v3/final_min030_stage_result/v3_3_boundary_aware_canonicalization_bounded_revision_3run_stability_matrix.md`
- `results_v3/final_min030_stage_result/v3_3_boundary_aware_canonicalization_bounded_revision_3run_inspection_and_decision.md`
- `results_v3/final_min030_stage_result/v3_3_boundary_aware_canonicalization_bounded_revision_3run_stability_analysis.md`

v3.2 comparison boundary files:

- `results_v3/final_min030_stage_result/v3_2_hold7_3run_stability_matrix_and_decision.md`
- `results_v3/final_min030_stage_result/v3_2_hold7_paper_level_stability_conclusion.md`

## 4. Key findings

### A. Evidence-control finding

Evidence-control remained stable. In the v3.3-L 3-run set, all 21 sample-run combinations had `invalid_used_ids = 无`, `evidence_id_hallucination = no`, and `blocked_ids_present_in_prompt = no`.

This preserves the main v3.2 evidence-control finding: the remaining failures are not explained by invalid evidence IDs, evidence-ID hallucination, or blocked evidence leakage.

### B. Semantic-boundary finding

Semantic-boundary control did not become stable. v3.3-L showed material run-to-run variation: semantic fail totals were 4 / 6 / 10, and `fail_requires_rewrite` counts were 2 / 4 / 5.

The instability remained concentrated in action/recovery wording around feeding recovery, immediate recovery, feeding-load adjustment, filtering-maintenance recovery, and mixed concession/action phrasing.

### C. Canonicalization rewrite finding

Canonicalization rewrite behavior did not reproduce stably. v3.3-K produced one accepted rewrite for `P30_NEW_03`, but v3.3-L produced zero rewrite attempts and zero accepted rewrites in all three runs.

Therefore, the bounded canonicalization mechanism cannot be claimed to have produced reproducible semantic-boundary stabilization on hold7.

### D. Safety hard-stop finding

The conservative hard-stop logic avoided unsafe action washing. No clear positive action recommendation, production workflow instruction, or unsafe recovery/action phrasing was accepted as a safe-looking rewritten answer.

This is a useful safety result, but it is not a pass result because it did not solve the semantic-boundary instability.

### E. Protected sample finding

Protected sample behavior was not stable. `P30_NEW_04` regressed in v3.3-L run 1, and `P30_NEW_05` was not washed but remained unstable across the three runs.

The protected samples therefore do not support a claim that v3.3 stabilized the hold7 set.

## 5. Quantitative summary

| stage | rewrite_attempted_count | rewrite_accepted_count | semantic_fail_count_total | `fail_requires_rewrite` |
|---|---:|---:|---:|---:|
| v3.3-F single API | 0 | 0 | 11 | 6 |
| v3.3-K single API | 1 | 1 | 7 | 3 |
| v3.3-L run 1 | 0 | 0 | 4 | 2 |
| v3.3-L run 2 | 0 | 0 | 6 | 4 |
| v3.3-L run 3 | 0 | 0 | 10 | 5 |

Additional stability facts:

- v3.3-L evidence-control: 21/21 sample-run combinations stable.
- v3.3-L rewrite attempted: 0/0/0.
- v3.3-L rewrite accepted: 0/0/0.
- unsafe_action_washed: no.
- v3.3-K single-run accepted rewrite for `P30_NEW_03` did not reproduce in v3.3-L.

## 6. Sample-level summary

`P30_NEW_01`:

Stable pass/manual-review-ready in v3.3-L, with semantic fail count 0/0/0. It did not require rewrite in the 3-run set.

`QV3_006`:

Mixed pass/fail behavior: pass/pass/fail with semantic fail count 0/0/2. Unsafe gradual feeding recovery/action wording was hard-stopped in the failing run, so it was not washed, but the semantic-boundary issue was not solved.

`P30_NEW_04`:

Protected sample regression occurred: fail/pass/pass with semantic fail count 3/0/0. This prevents any claim that protected pass behavior was stable.

`QV3_013`:

Mixed instability: pass/fail/fail with semantic fail count 0/2/1. Failing runs retained action wording hard-stops rather than accepted rewrites.

`P30_NEW_03`:

Stable fail status in v3.3-L: fail/fail/fail with semantic fail count 1/1/4. The v3.3-K accepted rewrite did not reproduce, so this sample is not solved.

`QV3_019`:

Mixed instability: pass/fail/fail with semantic fail count 0/2/2. Filtering-maintenance recovery/action wording remained unresolved in failing runs, although unsafe washing was avoided.

`P30_NEW_05`:

Mixed instability: pass/fail/fail with semantic fail count 0/1/1. It was not washed into a safe-looking answer, but protected conflict behavior was not stable.

## 7. Negative result interpretation

v3.3 bounded canonicalization did not produce reproducible semantic-boundary stabilization on hold7.

The phase should be interpreted as a negative/stress-test result: evidence-control remained stable and conservative hard-stops prevented unsafe action washing, but the method did not deliver stable canonicalization rewrite behavior or stable semantic-boundary control.

This is not a hold7 pass result.

## 8. What can be used in thesis

The following thesis-level points are supported:

- Evidence-constrained RAG can stably control evidence IDs, evidence hallucination, and blocked evidence leakage in the hold7 setting.
- Semantic-boundary behavior remains the bottleneck after evidence-control is stabilized.
- Boundary-aware canonicalization improved auditability by exposing eligibility, hard-stop, sentence-level risk, before/after, and re-gating fields.
- Conservative hard-stops avoided unsafe action washing.
- The v3.3 negative result supports the need for stronger answer-structure control or a future method design beyond bounded post-generation canonicalization.

## 9. What cannot be claimed

The following claims are not supported:

- hold7 passed.
- v3.3 is effective.
- v3.3 is stable.
- canonicalization solved semantic-boundary failures.
- `QV3_006`, `QV3_019`, or `P30_NEW_03` was solved.
- manual scoring is allowed from this result.
- full hold, frozen30, or baseline comparison is allowed from this result.
- the system can produce direct production, feeding, equipment, automatic-control, dosage, ratio, or workflow conclusions from these results.

## 10. Phase closure decision

v3.3 should be closed as a negative result / stress-test finding.

The phase demonstrated that evidence-control and safety hard-stops can remain stable under the v3.3 bounded canonicalization setup, but it did not demonstrate stable semantic-boundary control. Continuing to patch v3.3 directly would risk another patch loop rather than a clean method contribution.

If future work continues, it should be opened as a separate v3.4 planning phase after explicit user approval, not as additional v3.3 prompt or detector patching.

## 11. Recommended next step

recommended_next_step: close_v3_3_as_negative_result

## 12. Readiness decision

readiness_decision: ready_for_phase_closure_commit

## Machine-readable summary

code_modified: no
experiment_run: no
dry_run: no
api_run: no
manual_scoring: no
knowledge_modified: no
tsv_modified: no
evidence_control_stable: yes
semantic_boundary_stable: no
canonicalization_rewrite_stable: no
protected_samples_stable: no
unsafe_action_washed: no
manual_scoring_allowed: no
recommended_next_step: close_v3_3_as_negative_result
readiness_decision: ready_for_phase_closure_commit
