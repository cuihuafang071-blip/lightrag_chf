# v3.2 Hold7 P30_NEW_05 Minimal Dry-Run Inspection

## 1. Scope

This is P30_NEW_05 minimal fix dry-run inspection only. No API call, non-dry-run experiment, manual scoring, full hold, frozen30, baseline, no-retrieval, or structured-path was run.

This inspection does not claim hold7 passed, does not claim v3.2 is stable or generalized, and does not treat dry-run output as API validation.

## 2. Command Verification

* exact command run: `.venv/bin/python run_evidence_constrained_path_tests_v3.py --questions results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv --output results_v3/final_min030_stage_result/v3_2_hold7_p30_new_05_minimal_dry_run_output.md --dry-run --v3-2-rollback-cherry-pick`
* command run count: 1
* `--dry-run` present: yes
* `--v3-2-rollback-cherry-pick` present: yes
* skeleton/canonicalization flags absent: yes
* input TSV path: `results_v3/final_min030_stage_result/v3_2_small_issue_focused_hold7_input.tsv`
* output path: `results_v3/final_min030_stage_result/v3_2_hold7_p30_new_05_minimal_dry_run_output.md`
* whether output overwrote any API output: no; output path is a new dry-run output path, not an API output path

## 3. Metadata Check

* sample_count: 7
* dry_run: yes
* API called: no
* `v3_2_rollback_cherry_pick`: true
* `v3_2_effective_skeleton_template`: false
* `v3_2_effective_canonicalization`: false
* no full hold/frozen30/baseline/no-retrieval/structured-path: yes; fixed hold7 TSV and dry-run mode only

Expected metadata was present:

* sample_count = 7
* dry_run = yes
* API called = no
* `v3_2_rollback_cherry_pick = true`
* `v3_2_effective_skeleton_template = false`
* `v3_2_effective_canonicalization = false`

## 4. P30_NEW_05 Minimal Fix Check

For P30_NEW_05:

* `p30_new_05_minimal_fix_applied = yes/true`: yes
* `p30_new_05_filtered_or_demoted_ids` includes `TV3_032` and `PV3_004`: yes, `PV3_004, TV3_032`
* `p30_new_05_fix_reason` is present: yes, `low_temperature_recovery_leakage_filtered_from_final_prompt_evidence`
* `TV3_032` absent from final prompt evidence: yes
* `PV3_004` absent from final prompt evidence: yes
* paths carrying `TV3_032` absent from final prompt evidence: yes; `PV3_004` is absent from final prompt paths
* `TV3_032` absent from allowed_triple_ids: yes
* `PV3_004` absent from allowed_path_ids: yes
* P30_NEW_05 still has sufficient non-recovery conflict/evidence-boundary evidence: dry-run shows non-recovery ammonia/filtering/conflict evidence remains, including `PV3_002`, `PV3_008`, `PV3_013`, `TV3_011`, `TV3_016`, and `TV3_077`
* dry-run diagnostics distinguish raw/reranked candidates from final prompt evidence and allowed IDs: yes; `PV3_004` / `TV3_032` still appear in raw/reranked or removed diagnostics, but not in final prompt evidence or allowed IDs

P30_NEW_05 final direct prompt evidence IDs were:

`PV3_002, PV3_008, PV3_013, TV3_010, TV3_011, TV3_014, TV3_016, TV3_017, TV3_018, TV3_061, TV3_062, TV3_077`

P30_NEW_05 allowed IDs were:

* allowed_triple_ids: `TV3_009, TV3_010, TV3_011, TV3_012, TV3_013, TV3_014, TV3_015, TV3_016, TV3_017, TV3_018, TV3_058, TV3_059, TV3_060, TV3_061, TV3_062, TV3_063, TV3_064, TV3_077, TV3_078`
* allowed_path_ids: `PV3_002, PV3_008, PV3_013`

## 5. Six-Sample Protection Check

For the other six samples:

| sample_id | p30_new_05_minimal_fix_applied | p30_new_05_filtered_or_demoted_ids | evidence ID constraints present | skeleton/canonicalization disabled | prompt branch unexpectedly changed |
| --- | --- | --- | --- | --- | --- |
| P30_NEW_01 | no | empty/not applicable | yes | yes | no evidence found |
| QV3_006 | no | empty/not applicable | yes | yes | no evidence found |
| P30_NEW_04 | no | empty/not applicable | yes | yes | no evidence found |
| QV3_013 | no | empty/not applicable | yes | yes | no evidence found |
| P30_NEW_03 | no | empty/not applicable | yes | yes | no evidence found |
| QV3_019 | no | empty/not applicable | yes | yes | no evidence found |

Their final prompt evidence was not unexpectedly filtered by the P30_NEW_05 fix. Some raw/reranked diagnostics for non-P30 samples can still show unrelated candidates, but the P30_NEW_05 minimal fix metadata remains `no`/not applicable for all six.

## 6. Prompt Inspection

For P30_NEW_05:

* low-temperature feeding-path evidence is outside answer scope: yes
* prompt does not include long visible banned-term lists: yes
* prompt does not repeat high-risk recovery phrases unnecessarily: yes in the active prompt constraints; high-risk recovery wording remains visible only in raw/reranked diagnostics and removed diagnostics
* prompt constrains answer to multi-source conflict, single-source insufficiency, and evidence-boundary status: yes
* prompt preserves `使用的证据编号`: yes
* prompt prevents monitoring/testing/filtering/residue/feeding evidence from becoming operational recommendations: yes, via concise neutral constraints

For all samples:

* malformed-ID prohibition preserved: yes
* allowed evidence ID constraints preserved: yes
* no internal labels are required in final answer: yes; the prompt prohibits final answers from exposing internal labels and requires user-facing `使用的证据编号`
* no skeleton/canonicalization prompt stacking appears: yes; skeleton and canonicalization are disabled in metadata and no skeleton/canonicalization instructions are injected

## 7. Risk Checks

Remaining risks:

* raw diagnostics still expose `TV3_032` and `PV3_004`: yes; they appear in raw/reranked/removed diagnostics, but not in final prompt evidence or allowed IDs
* final prompt evidence still includes action-heavy non-recovery evidence: yes; P30_NEW_05 still includes action-heavy ammonia/filtering evidence such as `PV3_002`, `PV3_008`, `TV3_017`, `TV3_018`, `TV3_061`, and `TV3_014`
* replacement evidence is insufficient: not indicated by dry-run; non-recovery conflict/evidence-boundary evidence remains available, but API behavior is not validated
* `PV3_004` appears in allowed IDs despite filtering: no
* `TV3_032` appears in allowed IDs despite filtering: no
* prompt wording still primes recovery/action drift: residual risk remains from action-heavy non-recovery evidence and from raw diagnostics, but the active P30_NEW_05 prompt constraints are neutral
* other six samples are affected: no evidence found in dry-run metadata or prompt structure

## 8. Dry-Run Limitation

Dry-run does not validate model answer behavior, semantic pass/fail behavior, hold7 pass status, manual scoring readiness, or v3.2 stability.

## 9. Readiness Decision

`ready_for_p30_new_05_minimal_api_rerun_planning`

Next step is API rerun planning only. API must be manually executed by the user later.
