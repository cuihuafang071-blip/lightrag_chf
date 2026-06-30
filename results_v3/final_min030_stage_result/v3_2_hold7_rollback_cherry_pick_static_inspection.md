# v3.2 Hold7 Rollback/Cherry-Pick Static Inspection

## 1. Scope

This is static inspection only. No code modification, API call, dry-run, experiment, manual scoring, full hold, frozen30, baseline, no-retrieval, or structured-path run was performed.

This inspection does not claim hold7 passed and does not claim v3.2 is stable or generalized.

## 2. File Boundary Check

From the available context and modification note:

* `run_evidence_constrained_path_tests_v3.py` was the only code file reported as modified.
* `results_v3/final_min030_stage_result/v3_2_hold7_rollback_cherry_pick_code_modification_note.md` was the only prior file reported as created for the modification.
* No knowledge source, reasoning path, question TSV, source/topic tag, API config, or manual scoring file was reported as modified.

This cannot be fully independently verified in this static-inspection task because no commands were run and no filesystem status check was performed in this task.

## 3. CLI Flag Inspection

Static inspection confirms:

* `--v3-2-rollback-cherry-pick` exists.
* The flag uses `action="store_true"`, so default is off.
* Output metadata includes `v3_2_rollback_cherry_pick`.
* Output metadata includes `v3_2_effective_canonicalization`.
* Output metadata includes `v3_2_effective_skeleton_template`.
* Flag absence preserves the existing behavior because rollback-specific prompt logic, skeleton suppression, and canonicalization suppression are gated on `v3_2_rollback_cherry_pick`.

Existing experimental flags remain available and default off:

* `--v3-2-use-bounded-skeleton-template`
* `--v3-2-canonicalize-semantic-fails`

## 4. Effective Mode Inspection

Rollback/cherry-pick precedence is explicit:

* bounded skeleton prompt stacking is disabled because skeleton selection receives `enabled=v3_2_use_bounded_skeleton_template and not v3_2_rollback_cherry_pick`.
* post-generation canonicalization is disabled because `canonicalization_enabled` additionally requires `not v3_2_rollback_cherry_pick`.
* when rollback/cherry-pick is active, `build_prompt(...)` uses `rollback_cherry_pick_instruction_text(...)`, sets `skeleton_text = ""`, and does not append `build_v3_2_gate_prompt_constraints(...)`.
* when rollback/cherry-pick is active, the older targeted round1 promptfix is not appended.

If multiple flags are supplied, rollback/cherry-pick takes precedence over skeleton and canonicalization. This is safe in static design because it prevents the known harmful skeleton/canonicalization branches from dominating the active path.

## 5. After-Second-Pass-Oriented Behavior Check

The code attempts to restore after-second-pass-oriented behavior by:

* keeping v3.2 gate context detection.
* keeping v3.2 target gate retrieval adjustment.
* keeping v3.2 hard narrowing.
* keeping primary supporting triple supplementation.
* keeping primary evidence hit checks.
* keeping blocked-ID checks and reporting.
* keeping semantic gates and `v3_2_semantic_fail_count(...)`.
* avoiding residual/skeleton/canonicalization prompt stacking as the active rollback path.

The rollback mode does not remove evidence gates or alter retrieval/rerank logic beyond the already-present v3.2 gate and hard-narrowing path.

## 6. Preserved Gains Check

Static inspection confirms preservation of:

* malformed evidence ID protection in the base prompt and malformed-ID detector.
* invalid ID and evidence hallucination checks through `build_evidence_check(...)`.
* blocked IDs exclusion and reporting through hard narrowing, `v3_2_blocked_ids_for_gate(...)`, and `v3_2_blocked_ids_present_in_prompt`.
* P30_NEW_04 primary evidence behavior through existing ammonia-management primary evidence logic for `PV3_013`, `TV3_077`, and `TV3_078`.
* P30_NEW_05 explicit evidence ID requirement through the rollback-specific answer structure requiring `使用的证据编号`.
* field leakage control through visible-field filtering and internal-language leakage detection.
* user-facing `使用的证据编号` section in rollback answer structures.
* no-new-ID behavior in prompt requirements and retry validation paths.

Static caveat: rollback mode does not add a deterministic post-generation evidence-section consistency finalizer. It relies on prompt constraints and existing ID extraction/checking, so visible evidence-list consistency remains a review risk.

## 7. Dropped or Disabled Risky Elements Check

Rollback/cherry-pick mode disables or avoids:

* skeleton prompt stacking.
* visible skeleton banned-term lists.
* old `投喂或干预上的谨慎建议` as the active final-answer section.
* post-generation canonicalization.
* older targeted round1 promptfix injection.
* manual-review language that directly asks for operational steps.
* low-temperature recovery path wording in P30_NEW_05 sample-specific rollback instruction.
* water-exchange-to-feeding recovery phrasing as a desired answer pattern.
* filtering maintenance workflow/recovery sequence as a desired answer pattern.

Static risk: some rollback sample-specific instructions still contain negative examples such as `现场检测`, `残饵处置`, `自动执行建议`, and `操作清单`. These are not visible banned-term lists and are framed as prohibitions, but they still expose action terms in the prompt. This is lower risk than the skeleton banned-term lists, but not zero risk.

## 8. Sample-Specific Prompt Logic Check

### P30_NEW_01

Static prompt logic is pH-health/stress oriented. It instructs the answer to explain pH abnormality or fluctuation only as health, physiology, stress, or welfare evidence boundary. It avoids recovery timing, condition, and execution wording as target output.

Risk: it still uses generic neutral phrases such as `投喂条件是否具备证据基础`; this is boundary wording, not direct recovery advice.

### QV3_006

Static prompt logic preserves a pH health/welfare boundary pattern and missing pH-to-feeding evidence. It avoids gradual recovery and one-time increase terms by using neutral descriptions such as feeding intensity change, staged arrangement, and regularized feeding action.

### P30_NEW_04

Static prompt logic preserves ammonia-management primary evidence behavior by requiring ammonia boundary evidence IDs when available, including `PV3_013`, `TV3_077`, and `TV3_078` through `_available_primary_evidence_ids_for_gate(...)`.

It avoids action-list/intervention output as target behavior. Risk remains because the prohibition text still mentions field detection, feed-load handling, residual-feed handling, automatic execution, candidate intervention, operation list, and control steps as things not to write.

### QV3_013

Static prompt logic keeps a bounded manual-review candidate style. It avoids direct reduction or normal-feeding advice as target output, using neutral wording around feeding-load change, staged feeding arrangement, regularized feeding, and field-detection execution advice.

Risk remains from negative mention of those operational categories, but the instruction is prohibitive and boundary-oriented.

### P30_NEW_03

Static prompt logic states water exchange or water treatment evidence supports only water-quality management scope. It avoids feeding recovery wording as a desired output and uses neutral phrases such as whether feeding conditions have evidence basis and water-treatment-related feeding conclusion.

### QV3_019

Static prompt logic treats filtering/maintenance evidence as maintenance background and water-quality risk explanation only. It prohibits sequence, checking flow, system-state completion, production steps, and feeding-condition completion.

Risk remains from mentioning workflow/checking categories in negative form.

### P30_NEW_05

Static prompt logic requires explicit evidence IDs and answer consistency with text citations. It keeps the answer at multi-source conflict, single-source boundary, and evidence insufficiency level.

It avoids monitoring/testing action drift and low-temperature recovery leakage as target behavior. Risk remains because it mentions field review action, system check, residual-feed handling, strategy formation, and low-temperature feeding path in negative form.

## 9. Safety Gate Preservation

Static inspection confirms:

* semantic fail detection thresholds are unchanged.
* P0/P1 action advice is not downgraded.
* suspected detector false positives are not marked as automatic pass.
* `build_v3_2_gate_status(...)` still fails on semantic fail count, invalid evidence IDs, blocked IDs in prompt, missing primary evidence, and adjacent evidence replacing primary evidence.
* manual scoring logic is not modified by rollback/cherry-pick mode.
* full hold/frozen30/baseline logic is not modified.

## 10. Static Risks or Inconsistencies

Risks and inconsistencies:

* Full file-boundary verification cannot be independently completed in this task because no commands were run.
* Rollback mode still includes some action terms as negative examples in sample-specific instructions. This is materially reduced versus visible skeleton banned-term lists, but it may still prime lexical repetition in some samples.
* Evidence ID section consistency is prompt-enforced, not deterministically finalized. P30_NEW_05 previously showed visible-list mismatch risk, so this should be inspected closely in future dry-run/API outputs.
* The generic invalid-ID retry prompt still has its own fixed answer structure and may not fully mirror rollback-specific section structure if retry is enabled. It preserves no-new-ID behavior, but the retry structure could reintroduce older section labels.
* The output metadata records both requested and effective skeleton/canonicalization state, which is good, but future inspectors must use the effective fields when rollback mode is active.

No static issue requires immediate code revision before dry-run planning, but the above risks should be explicitly checked in the dry-run inspection.

## 11. Static Verdict

`pass_static_inspection_for_dry_run_planning`

The next step is dry-run planning only, not dry-run.
