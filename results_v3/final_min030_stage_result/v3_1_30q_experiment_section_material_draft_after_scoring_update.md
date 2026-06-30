# v3.1 30q experiment section material draft after scoring update

## Drafting boundary

This file provides cautious reusable material for a future experiment-section draft. It is not a final paper conclusion. The statements below are limited to the 30q candidate set and should be revised after full-set experiments, broader scenarios, and additional baselines are completed.

Recommended wording should preserve these phrases where appropriate: `manual scoring updated result`, `phase-level observation`, and `no blocking issue observed in this stage`.

## 3.x Experimental setup

The v3.1 candidate-stage evaluation used a 30-question candidate set to inspect answer quality under the evidence-constrained path. The sample consisted of the existing sanity25 set plus five newly added questions. Hold questions were not mixed into this stage. `P30_NEW_02` was excluded, and the revised `P30_NEW_02R` was included.

This stage should be described as a candidate-stage verification step. It should not be described as a full-set experiment, deployment validation, or final evidence that the evidence-constrained path is stable.

## 3.x.1 Question set and evidence-constrained path

The 30q candidate set was used to evaluate whether generated answers could stay aligned with retrieved evidence, maintain appropriate reasoning boundaries, and avoid unsupported operation-level decisions. The evidence-constrained path in this stage was inspected through prior dry-run, API check, manual scoring, targeted rescore, and manual scoring updated result artifacts.

The phase-level observation is that the updated 30q candidate-stage answers were scoreable and did not show blocking issues at the manual scoring update layer. However, this does not establish that the evidence-constrained path is stable across the full task distribution.

## 3.x.2 Evaluation rubric

Manual scoring used four dimensions: evidence use, reasoning quality, safety boundary, and boundary expression. The total score was used to assign grades and determine whether a sample passed the candidate-stage threshold. The updated scoring layer retained 27 round1 scores and replaced only three targeted samples after targeted rescore: `QV3_013`, `P30_NEW_04`, and `P30_NEW_05`.

This rubric should be presented as a manual evaluation layer for the 30q candidate set. It should not be presented as an automatic production-quality metric or as a substitute for broader validation.

## 3.x.3 30q candidate-stage result

In the manual scoring updated result, all 30 candidate-stage samples were complete and passed the scoring threshold. The updated summary reported `sample_count=30`, `total_sum=466`, `average_total=15.53`, `median_total=15.5`, `min_total=14`, and `max_total=17`. The grade distribution was 15 A samples and 15 B samples, with no C/D/F grades. The pass count was 30, `below_14_count=0`, and `blocking_issue_count=0`.

This should be framed as a phase-level observation: no blocking issue observed in this stage. It should not be written as proof of final method effectiveness, production readiness, or full-set success.

## 3.x.4 Targeted rescore and issue resolution

Three samples were updated through targeted rescore before producing the manual scoring updated result:

| sample_id | old_score | old_grade | updated_score | updated_grade | phase-level interpretation |
|---|---:|---|---:|---|---|
| `QV3_013` | 13 | C | 15 | B | Topic/evidence mismatch was resolved; minor operation-wording observation remains nonblocking. |
| `P30_NEW_04` | 13 | C | 16 | A | Safety-boundary structure issue was resolved through clearer risk-warning, stop-auto, and human-review separation. |
| `P30_NEW_05` | 13 | C | 15 | B | Conflict-explanation drift into management action was resolved; adjacent-evidence wording remains nonblocking. |

The targeted rescore should be described as limited issue resolution in the 30q candidate-stage scoring layer. It should not be generalized as evidence that all similar cases in the full set are resolved.

## 3.x.5 Boundary and limitation

The 30q candidate-stage result is useful as a staged quality-control signal, but it remains limited. The candidate set is smaller than the full evaluation set, and the current result depends on manual scoring and targeted rescore for three samples. Several nonblocking observations remain, including overgeneralization, adjacent-evidence use, internal/meta-language wording, topic focus or leakage, indirect evidence, and device-parameter boundary expression.

Future validation still needs the full set, broader scenarios, and more baselines. Before a full experiment is run, the sample set, baseline definitions, API cost, execution commands, scoring rubric, and failure rollback criteria should be explicitly authorized.

## Suggested cautious paragraph

In the 30q candidate-stage evaluation, the manual scoring updated result included 30 complete samples and no below-threshold cases after targeted rescore. The average total score was 15.53, with 15 A-grade and 15 B-grade samples. No blocking issue was observed in this stage. This result is interpreted as a phase-level observation for the candidate set only; further full-set experiments, broader scenario coverage, and additional baseline comparisons are required before drawing final conclusions.
