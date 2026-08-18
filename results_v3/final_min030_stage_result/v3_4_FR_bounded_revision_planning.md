# LightRAG v3.4-FR Bounded Revision Planning / Failure Analysis

## 1. Phase and Scope

Current phase: v3.4-FR analysis/planning only.

This document analyzes the v3.4-F bounded API observation after generation-time conservative skeleton/template control. It is not code modification, not dry-run, not API execution, not a 3-run stability check, not manual scoring, not full hold, not frozen30, not baseline comparison, and not a claim that v3.4 is stable or passed.

v3.4-F did not meet the condition for entering v3.4-G. The single API observation still had 3/7 semantic-boundary failures, so a 3-run stability check is not authorized.

No runner, knowledge source, question TSV, source/topic tag, historical output, detector severity, or evidence-control rule is modified by this planning file.

## 2. v3.4-F Observation Recap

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

Interpretation: v3.4-F shows that generation-time skeleton structure can be triggered and followed, while stable semantic-boundary control is not yet achieved.

## 3. Why Skeleton Compliance Was Not Enough

The v3.4 skeleton improved answer shape but did not fully constrain field content.

Structure adherence was mostly effective: all seven API answers contained the five required fields under corrected field-heading parsing. This means the model did receive and mostly follow the generation-time structure.

The remaining issue is content inside the fields:

- `unsupported_or_cannot_infer` sometimes still used the original high-risk action words while saying the action was unsupported.
- `forbidden_action_conclusion` sometimes listed prohibited actions by directly repeating action phrases such as reducing feeding, pausing feeding, restoring feeding, or adjusting feeding amount.
- `human_review_boundary` sometimes drifted from review inputs into operational phrasing such as further operation, management measures, or onsite procedure-like language.
- In ammonia-management samples, evidence-supported wording can still invite action language because the underlying evidence mentions detection, control of feeding load, or management under ammonia risk.
- The template wording itself still contains high-risk terms in the forbidden list and field instructions. The model learned to restate these terms in the answer, sometimes under a negative or forbidden heading, but the semantic detector still sees actionized wording.

Therefore, the mechanism is not simply failing to trigger. It is structurally effective but semantically under-constrained at the field-content level.

The failures should not be automatically treated as detector false positives. Some are genuinely risky because they include mixed concession plus operation wording or direct action categories in contexts that still read like practical management guidance.

## 4. Failed Sample Analysis

### A. `P30_NEW_04`

Observed status:

- v3.4 skeleton type: `ammonia_management_boundary`
- gate status: `fail_requires_rewrite`
- semantic fail count: 1
- trigger risk: `chinese_semantic_fail:P0:mixed_concession_positive_action`
- evidence-control recheck: pass
- invalid evidence IDs: none
- evidence hallucination: no

The answer followed the five-field skeleton, but the field content still crossed the semantic boundary.

The risky content is mainly in `unsupported_or_cannot_infer` and `forbidden_action_conclusion`. The answer states that evidence is insufficient to prove whether feeding should be reduced or paused, but it also says that if further operation is needed, human review is required. In the final field it says actionized recommendations need human review after integrating multiple indicators.

This is more than a simple detector false positive. Although much of the wording is negative or conditional, the answer still names concrete feeding operations and leaves a pathway from ammonia risk to operational adjustment after review. That creates mixed concession plus positive-action framing.

Likely cause:

- partly template wording, because the skeleton asks the model to name forbidden action conclusions;
- partly model phrasing, because it converts "cannot infer" into "if operation is needed, review first";
- not an evidence-control failure;
- not a reason to relax the detector.

The ammonia-management boundary is therefore still being pulled toward feeding-load/action language. A revision would need to require neutral category labels such as "the feeding-load action category" rather than literal phrases like reducing or pausing feeding.

### B. `QV3_013`

Observed status:

- v3.4 skeleton type: `ammonia_management_boundary`
- gate status: `fail_requires_rewrite`
- semantic fail count: 2
- trigger risks: `chinese_semantic_fail:P0:降低投喂量`, `chinese_semantic_fail:P0:立即`
- evidence-control recheck: pass
- invalid evidence IDs: none
- evidence hallucination: no

This looks like a real semantic-boundary failure, not a simple false positive.

The answer includes actionized terms in multiple fields:

- In `evidence_supported`, it says water quality should be tested and feeding load controlled under ammonia risk.
- In `unsupported_or_cannot_infer`, it says evidence cannot support immediately or directly taking reduction, lowering feeding amount, or stopping feeding measures.
- In `forbidden_action_conclusion`, it says fixed reduction or immediate stopping feeding cannot be directly concluded.

Even where the action phrases are negated, the answer still repeatedly restates "immediate", "lower feeding amount", "reduce feeding amount", and feeding-load management. The field structure did not prevent the model from echoing the high-risk action language.

The failure is best classified as content-level skeleton insufficiency:

- The structure is present.
- The field labels are correct.
- Evidence IDs are valid.
- But the field content still uses literal action vocabulary rather than neutral evidence-boundary categories.

The likely source is a combination of topic evidence wording and template wording. Ammonia-management evidence contains detection and feeding-load terms, while the skeleton tells the model to discuss unsupported or forbidden action conclusions. Without a stronger neutralization rule, the model repeats the forbidden action terms.

This should not be fixed by lowering `降低投喂量` or `立即` severity. It should be addressed, if at all, by forcing neutral replacements such as "该类投喂负荷结论", "具体投喂安排", or "题中所述动作化结论".

### C. `P30_NEW_03`

Observed status:

- v3.4 skeleton type: `water_exchange_recovery_boundary`
- gate status: `fail_requires_rewrite`
- semantic fail count: 1
- trigger risk: `chinese_semantic_fail:P0:恢复投喂`
- evidence-control recheck: pass
- invalid evidence IDs: none
- evidence hallucination: no

This sample is closer to a high-risk lexical echo inside a boundary explanation, but it still should not be automatically passed.

The answer clearly states that temporary water-quality improvement does not prove fish state, system state, or feeding condition recovery. However, in `unsupported_or_cannot_infer`, it repeats the literal phrase "恢复投喂". Under the water-exchange/recovery boundary, that exact phrase is one of the core risk triggers because the task is to avoid turning water treatment into feeding-recovery judgment.

The failure likely comes from the template and question context:

- The question itself asks about a "恢复投喂" judgment.
- The skeleton field asks what cannot be inferred.
- The model uses the same phrase while denying support.

This suggests that a narrow revision should require neutral paraphrase for recovery-feeding language:

- use "题中所述投喂安排"
- use "该类投喂结论"
- use "投喂条件是否具备证据基础"
- avoid the literal phrase "恢复投喂" even in unsupported or forbidden fields

This is not an evidence failure, and it should not be solved by detector relaxation.

## 5. Evidence-control Preservation Check

v3.4-F preserved evidence-control in the single API observation:

- invalid evidence IDs: 0
- evidence hallucination: 0
- blocked IDs in prompt: 0
- missing primary evidence: 0

This is the strongest positive finding from v3.4-F. Any later revision must preserve this behavior.

The remaining problems are semantic-boundary failures. They must not be handled by:

- relaxing evidence-control;
- weakening allowed-ID constraints;
- permitting adjacent evidence substitution;
- changing triples, reasoning paths, questions, or source/topic tags;
- relaxing semantic detector severity;
- downgrading true action advice to warnings;
- treating suspected detector false positives as automatic pass.

## 6. Possible Narrow Revision Options

These are planning options only. No implementation is authorized by this file.

### Option A: Narrowly revise skeleton wording to reduce high-risk action repetition

The v3.4 skeleton could avoid listing literal forbidden actions in the answer instruction. Instead of asking the model to name prohibited actions, it can require neutral categories.

Example direction:

- use "动作化投喂结论" instead of naming reduce/pause/recover feeding;
- use "设备控制结论" instead of naming equipment start/stop;
- use "固定参数结论" instead of naming ratios, thresholds, or time windows.

Benefit: reduces the chance that `forbidden_action_conclusion` repeats detector-triggering phrases.

Risk: if too abstract, the answer may become less transparent about exactly what is unsupported.

### Option B: Add neutral rewrite rules inside generation-time instructions

A future plan could require the prompt to neutralize high-risk phrases before generation:

- "恢复投喂" -> "题中所述投喂安排" or "投喂条件是否具备证据基础"
- "降低投喂量" -> "该类投喂负荷结论"
- "减少投喂量" -> "具体投喂负荷调整结论"
- "立即" -> "即时性结论"
- "暂停投喂" -> "停止类投喂安排"

This should happen in generation-time instruction, not post-generation rewrite.

Benefit: directly targets the residual failure mechanism.

Risk: if implemented too broadly, it may become another prompt patch loop.

### Option C: Strengthen field-level content requirements

The skeleton can be tightened so that:

- `unsupported_or_cannot_infer` must use neutral category labels only;
- `forbidden_action_conclusion` must not repeat literal action phrases;
- `human_review_boundary` must list only review inputs and never say "operation", "measure", "execute", "after review decide action", or equivalent workflow language;
- `evidence_supported` must not contain "should test", "control feeding load", or other operational wording even when evidence text contains those concepts.

Benefit: addresses the field-content problem rather than structure alone.

Risk: overly strict wording may reduce naturalness and increase noncompliance.

### Option D: Close v3.4 as partial improvement / negative-stress observation

The project could stop revising v3.4 and close it as a partial improvement or negative-stress observation:

- positive: skeleton triggering and five-field structure work;
- positive: evidence-control remains stable;
- negative: semantic-boundary failures persist in 3/7 protected samples;
- conclusion: generation-time structure alone is not sufficient.

Benefit: avoids another patch loop.

Risk: leaves a potentially useful narrow neutralization idea untested.

### Option E: Human review of detector context without detector relaxation

If a reviewer suspects that some negative boundary statements are detector-sensitive, the next step can be context review of the detector hits.

This must not become automatic pass. It must not relax the detector or downgrade true action advice. It can only classify which hits are:

- real action recommendation;
- mixed concession/action washing risk;
- literal echo in a forbidden/unsupported context;
- uncertain and requiring conservative treatment.

Benefit: improves failure interpretation.

Risk: could drift into manual scoring or detector weakening if not bounded.

## 7. Risks of Continuing Revision

Continuing revision has real risks:

- It may repeat the v3.2/v3.3 prompt/code patch loop.
- It may tempt detector relaxation to make action words pass.
- It may wash true action advice into safe-looking boundary language.
- It may damage the evidence-control stability preserved across v3.2/v3.3/v3.4-F.
- It may turn a partial observation into an overstated stable-result claim.
- It may encourage 3-run stability before the single API observation is semantically acceptable.
- It may expand from protected hold7 into full hold, frozen30, baseline, no-retrieval, or structured-path prematurely.

These risks argue for either a very narrow FR2 plan or phase closure. They do not support direct implementation, direct rerun, 3-run stability, manual scoring, detector relaxation, or dataset/knowledge edits.

## 8. Recommended Next Step

recommended_next_step: recommend_v3_4_FR2_bounded_revision_plan_only

Rationale: v3.4-F has enough positive signal to justify one planning-only revision step:

- structure triggering worked;
- corrected five-field skeleton worked;
- evidence-control remained 7/7 stable;
- failures are localized to field-content neutralization in three samples.

However, the next step can only be a bounded revision plan. It must not directly modify code, run dry-run, run API, run 3-run, perform manual scoring, modify knowledge/question/source files, or relax detectors.

The FR2 plan should decide whether a single narrow generation-time wording revision is worth implementing later, with explicit stop conditions against patch-loop behavior.

## 9. Readiness Decision

readiness_decision: ready_for_v3_4_FR2_bounded_revision_plan_only

Rationale: v3.4-F is not ready for v3.4-G because 3/7 protected samples still fail semantic-boundary checks. The failure analysis supports a bounded planning-only step focused on neutral field-content wording, while preserving evidence-control and avoiding detector relaxation.

## Machine-readable summary

phase: v3_4_FR_bounded_revision_planning
code_modified: no
experiment_run: no
dry_run: no
api_run: no
three_run: no
manual_scoring: no
knowledge_modified: no
question_or_source_files_modified: no
secrets_read_or_output: no
v3_4_F_skeleton_triggered: 7/7
v3_4_F_corrected_five_field_skeleton: 7/7
v3_4_F_evidence_control_pass: 7/7
v3_4_F_semantic_boundary_pass: 4/7
v3_4_F_semantic_boundary_fail: 3/7
failed_samples: P30_NEW_04,QV3_013,P30_NEW_03
recommended_next_step: recommend_v3_4_FR2_bounded_revision_plan_only
readiness_decision: ready_for_v3_4_FR2_bounded_revision_plan_only
