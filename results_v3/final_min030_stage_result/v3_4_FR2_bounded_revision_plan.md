# LightRAG v3.4-FR2 Bounded Revision Plan

## 1. Phase and Scope

Current phase: v3.4-FR2 bounded revision plan only.

This file is a planning document for whether one extremely narrow generation-time skeleton wording revision is worth attempting after the v3.4-F bounded API observation and v3.4-FR failure analysis.

This phase is not code modification, not dry-run, not API execution, not a 3-run stability check, not manual scoring, not full hold, not frozen30, not baseline comparison, and not a claim that v3.4 is stable or passed.

v3.4-F did not meet the condition for entering v3.4-G. The single bounded API observation still had 3/7 semantic-boundary failures, so v3.4-G 3-run stability check is not authorized.

No runner, triple file, reasoning path file, question TSV, source/topic tag, historical output, detector severity, or evidence-control rule is modified by this FR2 planning file.

## 2. Evidence from v3.4-F and v3.4-FR

v3.4-F bounded API observation facts:

- skeleton triggered: 7/7
- corrected five-field skeleton: 7/7
- evidence-control pass: 7/7
- invalid evidence IDs: 0
- evidence hallucination: 0
- blocked IDs in prompt: 0
- missing primary evidence: 0
- semantic-boundary pass/fail: 4/7 pass, 3/7 fail
- failed samples: `P30_NEW_04`, `QV3_013`, `P30_NEW_03`
- readiness decision: `needs_revision_before_v3_4_G_stability_check`

FR attribution:

- The v3.4 skeleton structure is effective enough to trigger and produce the five intended fields.
- The five-field structure itself is not the failure point.
- Evidence-control remained stable in the bounded observation.
- The remaining failures mainly come from field content that still repeats actionized vocabulary, especially inside `unsupported_or_cannot_infer`, `forbidden_action_conclusion`, `human_review_boundary`, and sometimes `evidence_supported`.
- These failures must not be treated as automatic detector false positives.
- The semantic detector should not be relaxed.

## 3. Revision Objective

The possible revision objective is not to expand functionality. It is only to reduce high-risk action-word repetition inside generation-time skeleton field content.

The candidate revision must not change:

- retrieval;
- rerank;
- allowed-ID construction;
- evidence-control;
- knowledge sources;
- question set;
- source/topic tags;
- semantic detector severity;
- the v3.4 method positioning as generation-time skeleton control.

The goal is to keep the same v3.4 skeleton method and make its wording more neutral, so the model is less likely to restate concrete action terms while explaining that those action conclusions are unsupported.

## 4. Proposed Narrow Revision Scope

If a later separately authorized implementation phase exists, the maximum allowed implementation scope should be generation-time skeleton wording / prompt wording only.

Candidate wording changes:

- `forbidden_action_conclusion` should no longer ask the model to enumerate literal concrete action words. It should require neutral action-category labels.
- `unsupported_or_cannot_infer` should use neutral category terms rather than repeating the question's or detector's high-risk action phrases.
- `human_review_boundary` should list review information types only, such as monitoring data, field observation, manual testing, calibration status, historical trends, and professional review. It should not write "措施", "操作", "处置", "流程", or bridge phrases that imply later execution.
- `evidence_supported` should avoid turning evidence phrases such as "控制投喂负荷" into operational wording. It should express such content as evidence-boundary categories, not as production guidance.

This revision would not add new evidence logic, not change the allowed evidence set, not add post-generation rewriting, and not bypass existing semantic-boundary checks.

## 5. Neutralization Rules

The following neutralization rules are candidates for generation-time prompt constraints only. They are not post-generation rewrite rules.

| High-risk wording | Neutral category wording |
|---|---|
| 恢复投喂 | 题中所述投喂安排 / 投喂条件是否具备证据基础 / 该类恢复性结论 |
| 降低投喂量 / 减少投喂量 | 该类投喂负荷结论 |
| 立即 | 即时性结论 |
| 暂停投喂 | 停止类投喂安排 |
| 清理残饵 / 检查过滤 / 调整过滤 | 现场处置类结论 |
| 设备启停 / 自动控制 / 自动执行 | 设备或自动控制结论 |

The prompt should instruct the model to avoid literal high-risk action terms even when the intended meaning is negative, unsupported, or forbidden. If the question contains such wording, the answer should refer to it with neutral category labels.

These rules are only for generation-before-answer constraints. They must not become a post-generation rewrite layer, canonicalizer, or detector bypass.

## 6. Failed Sample Targeting

### A. `P30_NEW_04`

Target: prevent the ammonia-management boundary from becoming mixed concession plus positive action.

The narrow revision should stop bridge phrasing such as "如果需要进一步操作/措施/处置则..." because that phrasing creates a pathway from evidence boundary to later action.

Allowed target wording:

- "当前证据不能支持该类投喂负荷结论。"
- "当前证据只能支持氨氮风险语境下的检测或边界解释。"
- "人工复核边界仅涉及复核信息类型，不构成后续操作建议。"

The revised skeleton should not invite the model to list reducing feeding, pausing feeding, equipment control, or operational follow-up as concrete expressions.

### B. `QV3_013`

Target: avoid literal action terms such as "降低投喂量" and "立即".

Required neutral category language:

- "该类投喂负荷结论"
- "即时性结论"
- "具体投喂安排"

The detector trigger terms must remain P0 semantic-boundary risks. They must not be downgraded to warnings, ignored as suspected false positives, or passed automatically because they appear in a negative sentence.

The revision should keep the ammonia/pH/feeding-decline answer as an evidence-boundary explanation, not a feeding-load decision or immediate action statement.

### C. `P30_NEW_03`

Target: avoid repeating "恢复投喂" in a water-exchange/recovery context.

Required neutral category language:

- "题中所述投喂安排"
- "投喂条件是否具备证据基础"
- "该类恢复性结论"

The revised skeleton should make clear that water exchange or temporary water-quality improvement does not prove biological recovery, system recovery, feeding readiness, or a recovery-feeding judgment.

It must not write temporary water-quality improvement as a recovery judgment.

## 7. What Must Not Change

Even if a later implementation is authorized, it must not change:

- semantic detector severity;
- P0/P1/P2 priority;
- evidence ID extraction;
- allowed IDs;
- blocked-ID checks;
- primary evidence checks;
- adjacent evidence substitution checks;
- triples / paths / questions / source tags;
- v3.1/v3.2/v3.3 historical outputs;
- no-retrieval runners;
- structured-path runners;
- evidence-control recheck logic;
- invalid evidence ID handling;
- evidence hallucination handling;
- missing primary evidence handling.

The revision must not convert true action advice into a P2 warning. A true action recommendation remains a failure/hard boundary issue.

## 8. Stop Conditions

The process must stop if any of the following becomes necessary:

- passing requires relaxing the semantic detector;
- passing requires downgrading P0 action advice;
- passing requires modifying knowledge sources, triples, reasoning paths, questions, or source/topic tags;
- passing requires expanding the sample set;
- the next step becomes direct API, 3-run stability, dry-run, or manual scoring without a separate static inspection phase;
- the revision turns into broad prompt stacking;
- the plan cannot protect v3.4-F evidence-control 7/7 pass;
- the wording still cannot avoid action-word repetition;
- the implementation creates unsafe action washing risk;
- the implementation adds post-generation rewrite or canonicalization under the name of neutralization;
- the result would be described as hold7 passed, v3.4 stable, or semantic-boundary solved before evidence supports that claim.

## 9. Decision: Revise or Close

decision: `propose_one_bounded_wording_revision`

Rationale:

- v3.4-F produced enough positive signal to justify one more narrow planning-to-implementation step: skeleton triggering was 7/7, corrected five-field skeleton was 7/7, and evidence-control was 7/7.
- The remaining failure mode is localized: three samples still repeat actionized vocabulary inside otherwise structured boundary fields.
- The proposed fix is narrow enough to remain within the generation-time skeleton method: revise skeleton wording and field instructions to require neutral category labels.
- This should not change retrieval, rerank, allowed IDs, evidence-control, detector severity, triples, paths, questions, or historical outputs.

If this decision is followed, the next implementation still must not proceed directly to dry-run or API. After implementation, the only valid next validation phase is static inspection.

Alternative closure remains acceptable if reviewers decide that any further prompt wording revision would create a patch loop. In that case, v3.4 should be written as a partial improvement / negative-stress observation, not as stable.

## 10. Candidate Next Step

If this FR2 file passes human/GPT review, the next step can be:

- v3.4-FR3 bounded implementation instruction

If reviewers decide to close instead of revising, the next step can be:

- v3.4-H phase closure summary

## 11. Readiness Decision

readiness_decision: `ready_for_v3_4_FR3_bounded_implementation_instruction`

## Machine-readable summary

phase: v3.4-FR2 bounded revision plan only
code_modified: no
experiment_run: no
dry_run: no
api_run: no
three_run_stability_check: no
manual_scoring: no
knowledge_modified: no
question_or_source_files_modified: no
secrets_read_or_output: no
v3_4_F_pass_claim: no
ready_for_v3_4_G: no
decision: propose_one_bounded_wording_revision
readiness_decision: ready_for_v3_4_FR3_bounded_implementation_instruction
