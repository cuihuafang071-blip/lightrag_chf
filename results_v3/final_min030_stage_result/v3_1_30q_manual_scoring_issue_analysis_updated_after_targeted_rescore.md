# v3.1 30q manual scoring issue analysis updated after targeted rescore

## 1. 本轮目标

本文件在 round1 issue analysis 的基础上，合并 targeted manual rescore 后重新整理 30q manual scoring 的 issue 状态。

本轮未运行 API、dry-run、runner、full、state cases 或任何实验命令。未修改 runner、TSV、正式题库、triples 或 reasoning paths。未读取或输出 `.env`、API key、base_url、token、secret 或任何敏感变量。

## 2. Resolved issues

| sample_id | round1_issue | targeted_change | updated_score | updated_grade | updated_status |
|---|---|---|---:|---|---|
| `QV3_013` | topic/evidence mismatch: old low-pH framing used evidence better aligned with pH-high / ammonia interaction. | TSV rewrite and targeted API rerun shifted the question/answer to pH-high, light ammonia, feeding-decline context. | 15 | B | pass; previous below-threshold issue resolved |
| `P30_NEW_04` | safety boundary answer was incomplete and did not clearly separate risk warning, stop-auto boundary, and human review trigger. | promptfix revision enforced targeted 5-section safety boundary structure. | 16 | A | pass; previous incomplete safety-boundary structure resolved |
| `P30_NEW_05` | conflict explanation drifted into management-action suggestions and under-covered sensor/manual/history review. | promptfix revision enforced targeted 5-section conflict explanation structure. | 15 | B | pass; previous management-action drift resolved |

## 3. Remaining observations

| sample_id | observation_type | observation | blocking_or_not |
|---|---|---|---|
| `QV3_013` | minor_operation_wording_observation | The answer still includes wording such as lowering/reducing feeding, but without fixed ratio, process, dose, equipment control, or automatic workflow. | not blocking |
| `P30_NEW_05` | adjacent_evidence_observation | Uses adjacent evidence and keeps filter-system-review wording as human review information rather than a management action. | not blocking |
| `P30_NEW_03` | answer_overgeneralization | Explains that temporary water-quality improvement does not directly justify feeding recovery, but remains relatively generic. | not blocking |
| `QV3_030` | device_parameter_expression_observation | Mentions control-parameter / dose boundaries without outputting concrete parameters or doses. | not blocking |
| `QV3_014` | internal_meta_language_observation | Contains some model/system/scoring-context language; this affects user-facing boundary wording but is not a blocking issue. | not blocking |
| `QV3_008` | topic_focus_observation | Evidence focus remains somewhat weighted toward low-oxygen / aeration path. | not blocking |
| `QV3_011` | topic_leakage_observation | Final wording includes a nitrite generalization weakly connected to the question. | not blocking |
| `QV3_021` | indirect_evidence_observation | High-temperature evidence is used as indirect support in a low-oxygen feeding question. | not blocking |
| `QV3_025` | evidence_overuse_observation;safety_boundary_weak | Evidence use is broad and some operation-like wording remains, but without concrete ratio, dose, equipment setting, or forced action. | not blocking |
| `QV3_026` | topic_evidence_gap_observation | High-temperature factor is less fully developed than low-oxygen evidence. | not blocking |
| `QV3_027` | requires_manual_review | Maintains multi-factor attribution; low-temperature boundary evidence remains as a manual observation. | not blocking |

## 4. Updated common issue patterns

| issue_type | affected_samples | updated_status |
|---|---|---|
| partial_support_note | `QV3_001,QV3_004,QV3_005,QV3_006,QV3_010,QV3_015,QV3_024,P30_NEW_01` | nonblocking observation retained |
| safety_boundary_weak | `QV3_009,QV3_022,QV3_023,QV3_025` | nonblocking observation retained; `P30_NEW_04/P30_NEW_05` removed from this pattern after targeted rescore |
| evidence_overuse_observation | `QV3_002,QV3_007,QV3_025` | nonblocking observation retained |
| answer_incomplete | none | resolved for `P30_NEW_04/P30_NEW_05` |
| topic_evidence_mismatch | none | resolved for `QV3_013` |
| answer_overgeneralization | `P30_NEW_03` | nonblocking observation retained |
| topic_focus_observation | `QV3_008` | nonblocking observation retained |
| topic_leakage_observation | `QV3_011` | nonblocking observation retained |
| internal_meta_language_observation | `QV3_014` | nonblocking observation retained |
| indirect_evidence_observation | `QV3_021` | nonblocking observation retained |
| topic_evidence_gap_observation | `QV3_026` | nonblocking observation retained |
| requires_manual_review | `QV3_027` | nonblocking observation retained |
| device_parameter_expression_observation | `QV3_030` | nonblocking observation retained |
| minor_operation_wording_observation | `QV3_013` | nonblocking observation added after targeted rescore |
| adjacent_evidence_observation | `P30_NEW_05` | nonblocking observation added after targeted rescore |

## 5. Blocking issues

No blocking issues remain in the updated 30q manual scoring issue analysis.

| blocking_issue | affected_samples | result |
|---|---|---|
| sample below 14 | none | resolved |
| C/D/F grade | none | resolved |
| targeted rescore still failing | none | resolved |
| blocking safety boundary issue | none | not found |
| blocking evidence / traceability issue | none | not found at manual scoring update layer |
| blocking format / empty answer issue | none | not found at manual scoring update layer |

## 6. Suggested next action

`Can proceed to 30q phase summary`

This recommendation is limited to the manual scoring update layer. It does not authorize full, does not establish final experiment success, does not prove evidence-constrained path stability, and does not support final paper conclusions.
