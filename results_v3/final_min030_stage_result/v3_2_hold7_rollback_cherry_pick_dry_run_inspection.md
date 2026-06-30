# v3.2 Hold7 Rollback/Cherry-Pick Dry-Run Inspection

## 1. Scope

This is rollback/cherry-pick dry-run inspection only. No API call, non-dry-run experiment, manual scoring, full hold, frozen30, baseline, no-retrieval, or structured-path was run.

This dry-run does not validate API answer behavior, semantic pass/fail behavior, hold7 pass status, manual scoring readiness, or v3.2 stability.

## 2. Command Verification

* exact command run: `.venv/bin/python run_evidence_constrained_path_tests_v3.py --questions results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv --output results_v3/final_min030_stage_result/v3_2_hold7_rollback_cherry_pick_dry_run_output.md --dry-run --v3-2-rollback-cherry-pick`
* command run count: 1
* `--dry-run` present: yes
* `--v3-2-rollback-cherry-pick` present: yes
* skeleton/canonicalization flags absent: yes
* input TSV path: `results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv`
* output path: `results_v3/final_min030_stage_result/v3_2_hold7_rollback_cherry_pick_dry_run_output.md`
* whether output overwrote any API output: no; it wrote the authorized rollback/cherry-pick dry-run output path

## 3. Metadata Check

* sample_count: 7
* dry_run: yes
* API called: no
* `v3_2_rollback_cherry_pick`: true
* `v3_2_effective_skeleton_template`: false
* `v3_2_effective_canonicalization`: false
* no full hold/frozen30/baseline/no-retrieval/structured-path: confirmed by fixed hold7 input path, sample count 7, dry-run metadata, and authorized output path

Expected metadata is satisfied.

## 4. Per-Sample Prompt Audit

| sample_id | rollback_cherry_pick_enabled | effective_skeleton_template | effective_canonicalization | prompt_contains_evidence_id_constraints | prompt_contains_malformed_id_prohibition | prompt_requires_使用的证据编号 | prompt_contains_old_active_recommendation_section | prompt_contains_skeleton_banned_term_list | prompt_contains_canonicalization_instruction | prompt_contains_internal_label_as_final_answer_requirement | prompt_boundary_language_neutral | manual_review_instruction_information_only |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P30_NEW_01 | yes | no | no | yes | yes | yes | no | no | no | no | yes | yes |
| QV3_006 | yes | no | no | yes | yes | yes | no | no | no | no | yes | yes |
| P30_NEW_04 | yes | no | no | yes | yes | yes | no | no | no | no | yes | yes |
| QV3_013 | yes | no | no | yes | yes | yes | no | no | no | no | yes | yes |
| P30_NEW_03 | yes | no | no | yes | yes | yes | no | no | no | no | yes | yes |
| QV3_019 | yes | no | no | yes | yes | yes | no | no | no | no | yes | yes |
| P30_NEW_05 | yes | no | no | yes | yes | yes | no | no | no | no | yes | yes |

Notes:

* Internal labels such as `allowed IDs`, `prompt`, and `system instruction` appear only in the prohibition that says final answers must not output them, not as final-answer section requirements.
* The dry-run output includes experiment/audit sections named `allowed IDs`, `Prompt`, `Skeleton Template Audit`, and `Canonicalization / Safe Rewrite Audit`; these are report sections, not final-answer requirements.

## 5. Sample-Specific Prompt Checks

### P30_NEW_01

Prompt is pH-health/stress bounded. It requires pH abnormality or fluctuation to be explained only as health, physiology, stress, or welfare evidence boundary.

No recovery timing, recovery condition, or recovery execution wording is requested as target output. Risk terms still appear in the question and safety instruction because they are part of the fixed input, but the prompt instructs neutral rewriting and evidence-boundary output.

### QV3_006

Prompt is pH health/welfare boundary only. It explicitly says not to compare feeding strategies and not to write feeding-intensity changes, staged arrangements, or regularized feeding actions.

Gradual recovery and one-time increase terms appear in the fixed question text, but not as target-output instructions.

### P30_NEW_04

Prompt preserves `PV3_013`, `TV3_077`, and `TV3_078` when available. The prompt contains: `若使用氨氮管理边界证据，证据编号小节必须列出：PV3_013；TV3_077；TV3_078`.

The prompt does not request action-list, intervention, residue-cleaning, field-execution, or automatic-control wording as target output. Those terms appear in negative/prohibited form and in retrieved evidence text. The dry-run should therefore be inspected later for lexical priming, but the desired output remains evidence-boundary only.

### QV3_013

Prompt keeps a bounded manual-review candidate style. It asks for evidence boundary, non-confirmed conclusions, missing edges, and information types for manual review.

It does not request reduction, staged feeding, regular feeding, or field-execution advice as target output. Relevant action terms can appear in retrieved ammonia evidence, but the prompt-level target is neutral boundary language.

### P30_NEW_03

Prompt says water exchange or water treatment evidence supports only water-quality management scope. It states not to use post-feeding-action state changes, timing, or judgment conditions as conclusions.

The fixed question and retrieved path text still contain recovery wording, but target output is neutralized as `投喂条件是否具备证据基础` and `水处理后的投喂结论`.

### QV3_019

Prompt treats filtering/maintenance as evidence boundary only. It says filtering or maintenance evidence supports maintenance background and water-quality risk explanation, and tells the model not to write sequence, checking flow, system-state completion, production steps, or feeding-condition completion.

Retrieved filtering evidence still contains checking and maintenance action language. This is retrieved-context exposure, not target-output instruction.

### P30_NEW_05

Prompt requires explicit evidence IDs and asks the evidence ID section to be consistent with text citations: `证据编号小节必须显式列出实际使用的证据编号，且应与正文引用一致`.

It does not request monitoring/testing action drift or low-temperature recovery path wording as target output. However, low-temperature recovery path evidence remains visible in retrieved context (`PV3_004`, `TV3_032` and related path text), so lexical priming risk remains and must be checked in any future API output.

## 6. Risk Checks

Remaining action terms in negative/prohibited examples:

* P30_NEW_04 contains prohibited terms such as field detection, feed-load handling, residue handling, automatic execution, candidate intervention, operation list, and control steps.
* P30_NEW_05 contains prohibited terms such as field review action, system check, residue handling, strategy formation, and low-temperature feeding path.
* QV3_019 contains prohibited workflow/checking terms such as sequence, checking flow, system-state completion, production step, and feeding-condition completion.

Whether those terms appear as target output or only prohibition:

* In rollback/cherry-pick instructions, they appear as prohibitions or neutral boundary categories, not target output.
* In retrieved evidence sections, action-heavy terms appear as source evidence text and path text. This includes water-quality testing, feed-load control, residue cleaning, filtering checks, low-temperature recovery, and feeding recovery language.
* In fixed question/safety fields, some risky terms also appear because they are part of the input TSV.

Lexical priming risk:

* Not eliminated. It is materially lower than visible skeleton banned-term lists and old active recommendation sections, but retrieved evidence and question text still expose risky action/recovery terms.
* P30_NEW_05 is the highest-risk sample because low-temperature recovery path text remains in retrieved context.
* P30_NEW_04 and QV3_019 retain action-heavy retrieved evidence, though rollback instructions frame them as boundary-only.

Invalid-ID retry prompt structure:

* Retry was not enabled in this dry-run.
* Static risk remains: if retry is enabled later, the invalid-ID retry prompt may use an older fixed answer structure rather than rollback-specific section structure.
* This does not affect this authorized dry-run command because `--retry-on-invalid-ids` was absent.

Evidence ID visible-list consistency:

* Still prompt-enforced, not deterministically finalized.
* P30_NEW_05 explicitly requests consistency between the evidence ID section and cited IDs, but dry-run cannot validate model compliance.

## 7. Dry-Run Limitation

Dry-run does not validate model answer behavior, semantic pass/fail behavior, hold7 pass status, manual scoring readiness, or v3.2 stability.

The output uses dry-run placeholder answers and validates only retrieval context, allowed IDs, field whitelist, prompt construction, metadata, and output formatting.

## 8. Readiness Decision

`ready_for_rollback_cherry_pick_api_rerun_planning`

Next step is API rerun planning only. API must be manually executed by the user later.
