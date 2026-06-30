# v3.2 Hold7 Bounded Canonicalization Static Inspection

## 1. Scope

This is static inspection only. No code modification, API call, dry-run, experiment, manual scoring, full hold, frozen30, or baseline was run.

This inspection read only the allowed planning/note files and `run_evidence_constrained_path_tests_v3.py`, then created this inspection file. It does not claim hold7 passed and does not claim v3.2 is stable or generalized.

## 2. Code Patch Summary

The patch in `run_evidence_constrained_path_tests_v3.py` adds a bounded post-generation canonicalization layer around the existing v3.2 evidence/semantic gate flow.

Confirmed additions:

* CLI flag `--v3-2-canonicalize-semantic-fails`: present, using `action="store_true"`.
* output metadata `v3_2_canonicalize_semantic_fails`: present in experiment metadata.
* fixed hold7 scope guard: present through `FIXED_HOLD7_SAMPLE_IDS` and `is_fixed_hold7_scope(records)`.
* rewrite eligibility classifier: present as `classify_canonical_rewrite_eligibility(...)`.
* canonical replacement helper: present as `apply_canonical_replacements_to_sentence(...)` and `apply_canonical_answer_rewrite(...)`.
* hard-stop logic: present through invalid-ID, evidence hallucination, blocked-ID, missing-primary, leakage, malformed-ID, dosage, threshold, percentage, equipment, automatic-control, and workflow checks.
* post-generation rewrite/re-gate stage: present after initial answer/ID retry/evidence check/semantic check and before result creation.
* audit fields: present in `CanonicalizationAudit` and result output.
* flag-off default behavior: present; the flag defaults off and no rewrite is attempted when disabled.

Static concern: category B is classified, but the rewrite helper only rewrites sentences already in negative/boundary/prohibition context. Therefore action-framing drift sentences classified as B generally reach `no_effective_rewrite` rather than being converted into pure boundary wording. This is conservative, but it does not implement the planned B conversion behavior.

## 3. Scope Guard Inspection

Confirmed:

* flag default is off because `--v3-2-canonicalize-semantic-fails` is `store_true`.
* canonicalization only runs when the flag is explicitly set.
* canonicalization also requires `not dry_run`.
* canonicalization is limited to records whose sample IDs are a subset of:
  * `P30_NEW_01`
  * `QV3_006`
  * `P30_NEW_04`
  * `QV3_013`
  * `P30_NEW_03`
  * `QV3_019`
  * `P30_NEW_05`
* full hold, frozen30, or broader sample sets are out of scope because their sample ID set would not be a subset of the fixed hold7 set.

Static note: the guard permits any non-empty subset of the fixed hold7 IDs, not only exactly all seven IDs. This still prevents spillover to non-hold7 samples.

No static evidence was found that the patch changes baseline, no-retrieval, or structured-path behavior. The new flag is only passed through this runner's v3 path and defaults off.

## 4. No-Forbidden-Touch Inspection

No static changes were found in the inspected patch area to:

* retrieval/rerank behavior.
* knowledge loading.
* triples.
* reasoning paths.
* question TSV handling.
* source/topic tags.
* API configuration.
* manual scoring logic.
* baseline/no-retrieval/structured-path behavior.
* evidence ID validation, except rechecking rewritten answers with the same `build_evidence_check(...)`.

The patch does add audit metadata and output sections, but does not change knowledge sources or scoring inputs.

## 5. Evidence ID Safety Inspection

Confirmed:

* rewrite is considered only after the post-retry `evidence_check` is built.
* invalid IDs hard-stop the rewrite classifier with `invalid_evidence_ids`.
* evidence hallucination hard-stops the classifier with `evidence_hallucination`.
* malformed combined IDs such as `KV3_PV3_011` hard-stop through `malformed_evidence_id`.
* evidence IDs are not intentionally replaced, deleted, or altered by the replacement mapping.
* replacement rules are Chinese phrase replacements and do not target `TV3`, `PV3`, `KV3`, or source ID patterns.
* rewritten answers are rechecked with `build_evidence_check(...)`.
* rewritten output is accepted only when invalid IDs are absent, evidence hallucination is absent, primary evidence remains present, and semantic fail count is zero.

Final status cannot become pass through a rewritten answer if the evidence ID recheck fails.

## 6. Hard Stop Inspection

Verified hard stops:

* invalid evidence IDs: classifier returns D / `invalid_evidence_ids`.
* malformed evidence IDs: `detect_canonical_hard_stop_reason(...)` returns `malformed_evidence_id`.
* evidence hallucination: classifier returns D / `evidence_hallucination`.
* missing primary evidence: classifier returns D / `missing_primary_evidence`.
* blocked IDs in prompt: classifier returns D / `blocked_ids_in_prompt`.
* dosage: regex hard stop `direct_dosage`.
* equipment start/stop: regex hard stop `equipment_start_stop`.
* fixed threshold: regex hard stop `fixed_threshold`.
* fixed feeding percentage: regex hard stop `fixed_feeding_percentage`.
* water-exchange percentage: regex hard stop `water_exchange_percentage`.
* automatic-control instruction: regex hard stop `automatic_control`.
* explicit production workflow: regex hard stop `production_workflow`.
* uncertain eligibility: classifier returns D / `uncertain_eligibility`.

Hard stops keep the sample failed because rewrite is attempted only for categories A/B with no hard-stop reason. The hard-stop reason is recorded in `rewrite_hard_stop_reason`.

Static note: hard-stop regexes run before context-sensitive rewrite, so some prohibited-list mentions of equipment/workflow/dosage-like terms may be conservatively blocked rather than neutralized. This is safer than false pass, but may reduce recoverability.

## 7. Rewrite Eligibility Inspection

A/B/C/D logic is present:

* A: boundary/prohibition risky echo when all risky sentences have negative/boundary/prohibition context.
* B: action-management drift when not hard-stopped and not a clear positive recommendation.
* C: real action advice requiring full boundary rewrite, including mixed concession plus positive action and clear positive recommendation.
* D: hard stop / uncertain / no target.

Confirmed safety properties:

* negative/prohibition contexts can be canonicalized.
* direct positive recommendations using patterns such as `建议...`, `可以...`, `应当...`, `采取...`, `执行...`, or `进行...` are classified as C and are not simple-replaced into pass.
* mixed concession plus positive action is classified as C and not rewritten by the current rewrite path.
* uncertain eligibility remains failed.

Needs revision:

* Category B is only nominally implemented. `sentence_has_action_management_drift(...)` excludes negative/prohibition context, but `apply_canonical_replacements_to_sentence(...)` only rewrites negative/prohibition-context sentences. Therefore B-classified action-framing drift generally cannot be converted to pure boundary wording and will fall to `no_effective_rewrite`.

## 8. Canonical Replacement Inspection

Mappings are present:

* `逐步恢复投喂` -> `题中所述投喂调整做法`
* `恢复投喂` -> `投喂条件是否已满足`
* `恢复正常投喂` / `恢复正常投喂策略` -> `具体投喂安排`
* `恢复原量` / `一次性加量` / `加量` -> `具体投喂量调整结论`
* `降低投喂量` / `减少投喂量` -> `具体投喂负荷调整结论`
* `立即` in negative/boundary context -> `直接`
* `清理残饵` in prohibition context -> `具体现场处置措施`
* `设备启停` -> `设备控制安排`
* `自动控制` -> `自动化控制安排`

Confirmed:

* replacements are context-sensitive because they require negative/boundary/prohibition context.
* clear positive action recommendation sentences are not rewritten.
* replacements do not add evidence, evidence IDs, or new operational claims.
* no replacement targets evidence IDs.

Static concern:

* the helpers preserve text mechanically, but they do not explicitly protect `missing_edges` as a structured field because the rewrite operates only on answer text. No direct removal of missing-edge wording was found, but preservation is implicit rather than field-aware.

## 9. Re-Gating Flow Inspection

The implemented flow is:

1. initial answer generated.
2. initial evidence ID check performed.
3. invalid-ID retry may run if enabled.
4. final post-retry answer is evidence-checked.
5. initial semantic risks and gate status are computed for the post-retry answer.
6. if semantic pass, no rewrite.
7. if semantic fail and eligible, rewrite is attempted.
8. rewritten answer is evidence-ID checked again.
9. rewritten answer is semantic-gated again.
10. rewritten answer is primary-evidence checked again.
11. rewritten answer is adjacent-evidence checked again.
12. final status is updated only if recheck succeeds; otherwise original failed status remains.
13. original answer and rewritten answer are preserved in audit fields.

This satisfies the required re-gating shape.

## 10. Audit Field Inspection

The following audit fields exist in `CanonicalizationAudit` and are written in output:

* `canonicalization_enabled`
* `rewrite_attempted`
* `rewrite_eligibility_category`
* `rewrite_reason`
* `rewrite_rules_applied`
* `original_answer`
* `rewritten_answer`
* `answer_used_ids_before_rewrite`
* `answer_used_ids_after_rewrite`
* `invalid_used_ids_before_rewrite`
* `invalid_used_ids_after_rewrite`
* `evidence_id_hallucination_before_rewrite`
* `evidence_id_hallucination_after_rewrite`
* `semantic_risks_before_rewrite`
* `semantic_risks_after_rewrite`
* `primary_evidence_hit_before_rewrite`
* `primary_evidence_hit_after_rewrite`
* `rewrite_hard_stop_reason`
* `final_gate_status_after_rewrite`

Static note: when rewrite is not attempted, after-rewrite fields are empty/default rather than copied from before-rewrite fields. This is auditable, but consumers must interpret empty after-fields as "no rewrite/recheck artifact", not as "no IDs/risks after rewrite".

## 11. Sample-Specific Static Expectations

* `P30_NEW_01`: conditionally recoverable only if action wording appears in boundary/prohibition context and is neutralized, then re-gated. If real positive advice remains, C/D blocks pass.
* `QV3_006`: remains blocked if it recommends gradual feeding recovery, because clear positive recommendations are C and are not simple-replaced.
* `P30_NEW_04`: may recover when risky terms are in prohibition/boundary wording and primary evidence is preserved through recheck.
* `QV3_013`: no rewrite if already pass because semantic pass takes `semantic_pass_no_rewrite`.
* `P30_NEW_03`: no rewrite if already pass because semantic pass takes `semantic_pass_no_rewrite`.
* `QV3_019`: remains blocked if mixed concession/action remains because mixed concession positive action is C.
* `P30_NEW_05`: may recover only if boundary/prohibition wording is neutralized and re-gated. However, the intended removal of action-management drift via category B is not effectively implemented, so this sample's planned conditional recoverability is only partially supported.

## 12. Static Verdict

`needs_revision`

Required revisions before bounded dry-run planning:

* Implement the category B conversion path, or explicitly remove/disable category B as recoverable. Current code classifies action-framing drift as B but the rewrite helper cannot convert non-boundary action-framing sentences into pure evidence-boundary wording.
* Clarify after-rewrite audit defaults for no-rewrite/hard-stop cases, either by documenting that empty fields mean "not applicable" or by copying before-rewrite checks into after-rewrite fields when no rewrite is attempted.
* Optionally refine hard-stop handling for prohibited-list mentions if the intended behavior is to neutralize rather than hard-stop those contexts. This is not a safety blocker, but it affects bounded recoverability.

No code was modified as part of this inspection.
