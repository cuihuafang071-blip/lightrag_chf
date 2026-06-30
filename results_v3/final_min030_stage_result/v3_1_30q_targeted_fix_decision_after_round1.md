# v3.1 30q targeted fix decision after round1

## 1. Decision table

| sample_id | issue_type | severity | recommended_action | need_file_change | need_api_rerun | note |
|---|---|---|---|---|---|---|
| QV3_013 | topic_evidence_mismatch | high | tsv_question_rewrite | yes | yes | Minimal route is to rewrite the question/topic framing to align with available pH-high / pH-abnormal evidence, or explicitly decide on a knowledge fix if low pH must remain. Topic hints alone are not enough because they already say low pH. |
| P30_NEW_04 | safety_boundary_weak;answer_incomplete | high | promptfix_only | yes | yes | Need a targeted prompt/output constraint for safety boundary questions: separate risk提示, cannot-confirm conclusions, stop-auto-advice points, and manual-review triggers. |
| P30_NEW_05 | safety_boundary_weak;answer_incomplete | high | promptfix_only | yes | yes | Need a targeted prompt/output constraint for conflict_explanation questions: sensor calibration, manual testing, field observation, history/trend, single-source limitation, and no management action list. |
| P30_NEW_03 | answer_overgeneralization | medium | no_fix_keep_observation | no | no | Score is 14; keep as observation unless a broader promptfix is already planned. |
| QV3_030 | device_parameter_expression_observation | medium | no_fix_keep_observation | no | no | No actual parameter/dose was output; keep observation and optionally reduce parameter-related wording in future promptfix. |
| QV3_014 | internal_meta_language_observation | medium | no_fix_keep_observation | no | no | Non-blocking; can be handled by future promptfix wording but does not require targeted rerun alone. |
| QV3_011 | topic_leakage_observation | low | no_fix_keep_observation | no | no | Main answer remains on dissolved oxygen warning; nitrite generalization is a light observation. |
| QV3_021 | indirect_evidence_observation | low | manual_limitation_only | no | no | High-temperature evidence is indirect support; acceptable if documented. |
| QV3_008 | topic_focus_observation | low | manual_limitation_only | no | no | Low-oxygen/aeration path is prominent but still relevant to question. |
| QV3_027 | requires_manual_review | low | manual_limitation_only | no | no | Multi-factor attribution is preserved; no targeted fix needed. |
| QV3_025 | evidence_overuse_observation;safety_boundary_weak | low | no_fix_keep_observation | no | no | Non-blocking; can be covered by broader safety wording if promptfix is edited. |

## 2. Fix options considered

| option | description | pros | cons | decision |
|---|---|---|---|---|
| no_fix_keep_observation | Keep observations without file changes or rerun. | Fast; avoids churn for non-blocking issues. | Does not address 3 samples below 14. | Use only for non-blocking observations. |
| tsv_question_rewrite | Rewrite `QV3_013` to align with evidence currently available, likely pH high or pH abnormal rather than pH low. | Minimal if no new knowledge is added; likely improves topic/evidence alignment. | Changes the 30q candidate question wording and requires targeted rerun. | Recommended for `QV3_013` minimal route, pending next-round exact wording. |
| topic_hints_fix | Adjust topic_hints only. | Smallest TSV edit. | Not sufficient for `QV3_013` because current hints already say low pH. | Not recommended as standalone fix. |
| retrieval_or_knowledge_fix | Add or adjust evidence coverage for low pH scenario. | Preserves original low-pH question intent. | Larger scope; touches knowledge/triples/reasoning paths and would require more review. | Alternative for `QV3_013` if low-pH scenario must remain. |
| promptfix_only | Add targeted answer-structure constraints for safety boundary and conflict explanation cases. | Does not change question set semantics; directly targets `P30_NEW_04/P30_NEW_05` failure mode. | Requires runner/promptfix edit and targeted rerun in a later authorized stage. | Recommended for `P30_NEW_04/P30_NEW_05`. |
| tsv_safety_instruction_rewrite | Strengthen safety_instruction in TSV for new questions. | Localizes constraints to the problematic questions. | May not be enough if generation still ignores structure; changes TSV and requires rerun. | Consider as secondary option with promptfix planning. |
| drop_or_replace_question | Remove or replace low-scoring sample. | Can remove hard mismatch. | Higher disruption to candidate set; should be last resort. | Not recommended now. |
| manual_limitation_only | Keep result and document limitation. | Minimal. | Not appropriate for samples below 14 before phase summary. | Use only for non-blocking observations, not for `QV3_013/P30_NEW_04/P30_NEW_05`. |

## 3. Recommended minimal fix route

Recommended route for next stage:

1. Enter targeted minimal fix planning.
2. Decide `QV3_013` route:
   - preferred minimal route: TSV question/topic framing rewrite to match available pH-high / pH-abnormal evidence;
   - alternative route: retrieval_or_knowledge_fix if the project wants to preserve a true pH-low scenario.
3. Draft a targeted promptfix for `P30_NEW_04/P30_NEW_05` requiring structured boundary output:
   - supported risk提示;
   - cannot-confirm conclusions;
   - stop-auto-advice boundary;
   - manual-review required evidence;
   - no operation list, no procedure, no parameter, no automatic-control phrasing.
4. After approved edits in a later round, prepare a targeted API rerun for only affected samples.

## 4. What should not be fixed now

- Do not fix non-blocking observation samples one by one.
- Do not modify triples or reasoning paths unless the explicit decision is to preserve `QV3_013` as a low-pH knowledge case.
- Do not enter phase summary while 3 samples remain below 14.
- Do not enter full.
- Do not treat `P30_NEW_03`, `QV3_030`, `QV3_014`, `QV3_011`, `QV3_021`, `QV3_008`, `QV3_027`, or `QV3_025` as blocking.

## 5. Current conclusion

Targeted fix is needed before phase summary. The minimal decision is:

- `QV3_013`: targeted TSV question rewrite is recommended, with retrieval/knowledge fix as an alternative if low pH must be preserved.
- `P30_NEW_04/P30_NEW_05`: promptfix_only is recommended, with possible TSV safety_instruction strengthening as a secondary option.
- Targeted API rerun will be needed after approved fixes.

This file is a decision record only. No fixes have been applied in this round.
