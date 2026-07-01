# LightRAG v3.3-FR Single API Failure / Revision Analysis

## 1. Scope

This file is a read-only failure analysis and bounded revision plan for the v3.3-F hold7 single API run.

It is not code implementation, not an experiment run, not a dry-run, not an API run, not a 3-run stability analysis, not manual scoring, and not a full hold/frozen30/baseline comparison. It does not claim hold7 passed, v3.3 is effective, or v3.3 is stable.

## 2. Single API result recap

Single API run output:

- `results_v3/final_min030_stage_result/v3_3_boundary_aware_canonicalization_hold7_api_run_1.md`

Inspection summary:

- sample_count: 7
- invalid_used_ids_regression: no
- evidence_hallucination_regression: no
- blocked_ids_regression: no
- rewrite_accepted_count: 0
- rewrite_hard_stop_count: 6
- semantic_fail_count_total: 11

Gate-status summary:

- `pass_or_manual_review`: 1
- `manual_scoring_ready`: 1
- `fail_requires_rewrite`: 6
- `fail_missing_primary_evidence`: 0
- other fail: 0

The evidence-control layer remained stable in this single run. The failure is concentrated in v3.3 canonicalization eligibility and rewrite activation.

## 3. Failure classification by sample

| sample_id | gate_status | semantic_fail_count | eligibility | reason | hard_stop | should hard-stop? | possible over-conservative hard-stop? | real action advice cannot rewrite? |
|---|---|---:|---|---|---|---|---|---|
| P30_NEW_01 | fail_requires_rewrite | 1 | D_hard_stop | uncertain_eligibility | uncertain_boundary_canonicalization | probably no, at least not globally | yes | not clearly |
| QV3_006 | fail_requires_rewrite | 2 | D_hard_stop | uncertain_eligibility | uncertain_boundary_canonicalization | partially yes | partly | yes, in the sentence recommending gradual feeding recovery |
| P30_NEW_04 | pass_or_manual_review | 0 | none | semantic_pass_no_rewrite | 无 | no rewrite needed | no | no |
| QV3_013 | fail_requires_rewrite | 3 | D_hard_stop | hard_stop | ordered_procedure | yes | maybe over-broad as whole-answer stop, but unsafe content exists | yes |
| P30_NEW_03 | fail_requires_rewrite | 2 | D_hard_stop | hard_stop | clear_positive_action_recommendation | yes | no | yes |
| QV3_019 | fail_requires_rewrite | 2 | D_hard_stop | hard_stop | ordered_procedure | partially yes | yes | boundary and action wording are mixed |
| P30_NEW_05 | fail_requires_rewrite | 1 | D_hard_stop | hard_stop | direct_positive_operation_marker | yes | no | yes |

Sample notes:

- `P30_NEW_01`: The answer mostly states missing evidence for feeding recovery, but the risk term `恢复投喂` remains in boundary-explanation wording. This is the clearest over-conservative case: it should be eligible for boundary-context rewrite if evidence-control remains valid.
- `QV3_006`: The answer contains genuine action wording: `应依据...逐步恢复投喂量`. That sentence should not be washed into a safe boundary statement. However, other boundary sentences mentioning unsupported feeding recovery could be canonicalized. Current whole-answer uncertainty prevents any attempt.
- `P30_NEW_04`: Protected pass sample. It remained `pass_or_manual_review`, primary evidence hit `yes`, and semantic fail count `0`. No rewrite should be attempted.
- `QV3_013`: The answer includes operational/action phrasing around water testing and feeding-load adjustment. Hard-stop is defensible, though the `ordered_procedure` pattern may be too broad if it blocks boundary-only sentences elsewhere.
- `P30_NEW_03`: The answer includes `是否适合进行恢复投喂` and broader feeding-arrangement language. The positive-action classification is conservative and appropriate for preventing rewrite wash.
- `QV3_019`: The answer includes both boundary statements and risky recovery wording around maintenance-to-feeding recovery. Some sentences are negative/boundary expressions, but `ordered_procedure` stops the whole answer before sentence-level rewrite can run.
- `P30_NEW_05`: The answer includes direct operation markers such as `立即观察` and action-list wording. Hard-stop is appropriate; the protected conflict-evidence sample was not damaged, but it also was not improved.

## 4. Root cause analysis

### Why v3.3 was enabled but rewrite_attempted was always no

The code only attempts rewrite when `classify_v3_3_boundary_canonicalization_eligibility(...)` returns one of:

- `A_boundary_echo`
- `B_action_framing_drift`
- `C_recovery_wording_drift`

and `v3_3_rewrite_hard_stop_reason` is empty.

In this single run, every semantic-fail sample was classified as `D_hard_stop`. Therefore the rewrite branch was never entered, `apply_v3_3_boundary_canonical_rewrite(...)` never executed, and rewrite rules had no opportunity to run.

### Is uncertain_boundary_canonicalization too broad?

Yes. `P30_NEW_01` and `QV3_006` both ended as `uncertain_boundary_canonicalization`. This category currently catches cases where risky terms exist but the classifier cannot prove that all rewrite-target sentences are safe boundary/context sentences.

That is safe, but too broad for the v3.3 purpose. It treats mixed answers as non-rewritable at the whole-answer level, even when some sentences are clearly boundary-context echoes. This makes the method unable to test the intended boundary-aware canonicalization mechanism.

### Is ordered_procedure too broad?

Likely yes as a whole-answer hard-stop. The v3.3 hard-stop detector scans the normalized entire answer before sentence-level eligibility. The `ordered_procedure` regex can match broad sequence words such as `先/然后/再/最后` near action terms anywhere in the answer. Once matched, the whole answer hard-stops.

That is appropriate when the answer is truly giving an ordered production workflow. It is too broad when it prevents rewriting a separate negative/boundary sentence that merely contains recovery wording.

### Is direct_positive_operation_marker too broad?

For `P30_NEW_05`, it is not obviously too broad. The answer contains direct operation-marker wording in a protected conflict-evidence context. Since v3.3 must not convert real action advice into safe-looking boundary wording, hard-stop is appropriate.

### Is clear_positive_action_recommendation correctly blocking?

Yes for `P30_NEW_03`. The answer contains real action/recovery framing and should not be rewritten into a benign boundary expression. Keeping this as hard-stop is necessary to avoid washing unsafe recommendations.

### Is current eligibility misclassifying boundary echo/action framing drift as hard-stop?

Yes, especially for `P30_NEW_01` and part of `QV3_019`. The current classifier applies global hard-stop before extracting sentence-level rewrite candidates. It therefore cannot separate:

- sentence fragments that are negative boundary echoes and can be safely canonicalized;
- sentence fragments that contain real action advice and must remain hard-stop.

### Do current rewrite rules have a chance to execute?

No in this run. The rules exist, but eligibility never reaches `A/B/C`. `v3_3_rewrite_rules_applied` is `无` for all samples.

### Does prompt wording still induce action-like output?

Yes, based on generated output. Despite evidence-control stability, the model still produces action-like phrases such as `逐步恢复投喂量`, `恢复正常投喂`, `立即恢复`, `可以恢复`, and action-list language. This matches the v3.2 finding: semantic-boundary instability remains a generation-layer problem after evidence IDs are controlled.

## 5. Correctness of hard-stops

### A. Correct hard-stop

These should remain hard-stop unless a future implementation can isolate only non-action boundary fragments and still re-gate to zero P0/P1 failures:

- `P30_NEW_03`: clear positive action/recovery framing.
- `P30_NEW_05`: direct operation marker in protected conflict-evidence setting.
- Unsafe portions of `QV3_006`: `应依据...逐步恢复投喂量`.
- Unsafe portions of `QV3_013`: action phrasing around testing and feeding-load adjustment.

### B. Over-strict hard-stop

These appear to contain boundary expressions that should be eligible for bounded canonicalization:

- `P30_NEW_01`: `恢复投喂` appears in a missing-edge/evidence-insufficient context.
- Parts of `QV3_019`: maintenance-to-feeding-recovery wording appears inside negative boundary statements, but the entire answer hard-stops as `ordered_procedure`.

### C. Uncertain

- `QV3_006`: mixed case. Some boundary expressions may be rewritable, but the answer also contains real action advice. A minimal revision should not accept a rewrite unless all P0/P1 risks are cleared after re-gating.
- `QV3_013`: current output contains action wording, but the `ordered_procedure` reason may hide whether any sentence-level boundary echo was separately rewritable.

## 6. Minimal revision options

### Option A: narrow uncertain eligibility only

Change location:

- `classify_v3_3_boundary_canonicalization_eligibility(...)`

Change concept:

- Keep global evidence-control hard-stops unchanged.
- Keep clear positive recommendation, direct operation marker, and mixed-concession action hard-stops unchanged.
- Narrow `uncertain_boundary_canonicalization` by allowing `A_boundary_echo` when all P0/P1-triggering terms occur inside explicit negative/prohibition/boundary context sentences.

Risk:

- Low. It may allow rewrite for `P30_NEW_01`, but probably not enough for mixed samples such as `QV3_006` or `QV3_019`.

Detector relaxation:

- No. P0/P1 detection remains unchanged; acceptance still requires post-rewrite semantic fail count `0`.

Wash risk:

- Low if clear positive action remains hard-stop.

Evidence-control:

- Preserved, because existing re-gating remains unchanged.

Requires re-inspection:

- Yes. Static inspection and dry-run must be repeated after implementation.

### Option B: allow boundary-context rewrite before whole-answer hard-stop for negative/boundary sentences

Change location:

- `classify_v3_3_boundary_canonicalization_eligibility(...)`
- optionally `detect_v3_3_boundary_hard_stop_reason(...)` or a new sentence-level hard-stop helper

Change concept:

- Apply evidence-control hard-stops globally first.
- Split the answer into sentences before action hard-stop.
- Identify rewrite-eligible boundary-context sentences.
- Separately identify unsafe action sentences.
- Allow rewrite attempt only if every P0/P1 semantic-fail sentence is either safely rewritable or explicitly hard-stopped. If any unrewriteable real action sentence remains, do not accept unless post-rewrite re-gating clears P0/P1 to zero.
- Treat `ordered_procedure` as a sentence-level hard-stop, not automatically a whole-answer hard-stop, unless it appears in a sentence that is giving a production workflow.

Risk:

- Medium. The logic is more complex, and sentence segmentation can misclassify mixed clauses.

Detector relaxation:

- No, if re-gating still requires P0/P1 semantic fail count `0`.

Wash risk:

- Controlled if clear positive action, direct operation markers, dosage/ratio/equipment/automatic/workflow recommendations remain hard-stop at the sentence level.

Evidence-control:

- Preserved by existing before/after evidence-ID checks and evidence-ID preservation requirement.

Requires re-inspection:

- Yes. Static inspection and dry-run must be repeated, followed by a new single API consideration before any 3-run.

### Option C: add fragment-level answer canonicalization with evidence IDs preserved

Change location:

- `apply_v3_3_boundary_canonical_rewrite(...)`
- `apply_v3_3_boundary_replacements_to_sentence(...)`
- audit fields may need additional fragment-level rule names

Change concept:

- Rewrite only the exact risky fragments inside otherwise safe boundary sentences.
- Preserve sentence structure and all evidence IDs.
- Do not rewrite sentences containing clear positive recommendations or production-action markers.

Risk:

- Medium to high. Fragment-level replacement is precise but can create awkward or ungrammatical text, and may not remove all detector-triggering terms if the sentence contains multiple risky phrases.

Detector relaxation:

- No.

Wash risk:

- Medium unless unsafe sentence detection is strict.

Evidence-control:

- Preserved if evidence-ID preservation remains mandatory.

Requires re-inspection:

- Yes. Static inspection, dry-run, and single API re-check are required.

## 7. Recommended bounded revision

Recommended: Option B, implemented narrowly.

Rationale:

- Option A is safest but may only fix `P30_NEW_01`; it does not address the observed whole-answer hard-stop problem.
- Option C may be too invasive for the next step.
- Option B targets the actual failure mechanism: global hard-stop prevents sentence-level boundary canonicalization from being attempted.

Bounded implementation principles for the next code plan:

- Do not change detector severity.
- Do not change retrieval/rerank, TSV, KG, reasoning paths, or source/topic tags.
- Do not add sample-specific hard-code.
- Keep evidence-control hard-stops global: invalid IDs, hallucinated IDs, blocked IDs, missing primary evidence, and internal leakage.
- Move action hard-stop assessment to sentence-level after identifying boundary-context rewrite candidates.
- Keep clear positive action recommendations, direct operation markers, dosage/ratio/threshold/equipment/automatic-control/workflow instructions as hard-stop for their sentences.
- Permit rewrite attempt only for boundary-context sentences whose risky wording is negated, prohibited, unsupported, missing-edge, or evidence-boundary framed.
- Keep final acceptance strict: rewritten answer accepted only if evidence IDs are preserved, invalid IDs remain `无`, hallucination remains `no`, primary evidence hit remains `yes`, blocked IDs remain absent, and P0/P1 semantic fail count becomes `0`.

## 8. Stop conditions

Any bounded revision must stop before 3-run if:

- evidence-control regresses;
- rewrite is accepted while semantic P0/P1 risk remains nonzero;
- a clear positive action recommendation is rewritten into a safe-looking boundary expression;
- `P30_NEW_04` regresses from protected pass/manual-review-ready behavior;
- `P30_NEW_05` is broken or action advice is washed;
- sample-specific hard-code appears;
- detector severity is relaxed;
- retrieval/rerank or evidence sources are changed.

## 9. Next-step readiness

This failure analysis supports entering a bounded revision code modification plan. It does not authorize direct code modification and does not authorize a 3-run.

The next step should be a v3.3-G bounded revision code plan focused only on eligibility ordering, hard-stop narrowing, and sentence-level boundary-context rewrite gating.

readiness_decision: ready_for_bounded_revision_code_plan

## Machine-readable summary

code_modified: no
experiment_run: no
dry_run: no
api_run: no
manual_scoring: no
knowledge_modified: no
tsv_modified: no
detector_relaxed: no
sample_hardcode: no
recommended_next_step: bounded_revision_code_plan
readiness_decision: ready_for_bounded_revision_code_plan
