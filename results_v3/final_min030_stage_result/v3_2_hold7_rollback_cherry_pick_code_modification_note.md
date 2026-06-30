# v3.2 Hold7 Rollback/Cherry-Pick Code Modification Note

## 1. Scope

This was bounded rollback/cherry-pick code modification only. No API call, dry-run, experiment, rerun, manual scoring, full hold, frozen30, baseline, no-retrieval, or structured-path run was performed.

This note does not claim hold7 passed and does not claim v3.2 is stable or generalized.

## 2. Files Modified

Modified files:

* `run_evidence_constrained_path_tests_v3.py`

Created files:

* `results_v3/final_min030_stage_result/v3_2_hold7_rollback_cherry_pick_code_modification_note.md`

No triples, reasoning paths, question TSV, source/topic tags, knowledge sources, API configuration, or manual scoring logic were modified.

## 3. Rollback Base

The code now adds a bounded rollback/cherry-pick mode that is conceptually oriented to the after-second-pass behavior, the best known historical state at 5/7 pass_or_manual_review.

When rollback/cherry-pick mode is enabled, the runner:

* keeps the v3.2 evidence gates, hard narrowing, primary evidence checks, blocked-ID checks, and semantic gates.
* forces bounded skeleton prompt stacking off for the run path.
* forces post-generation canonicalization off for the run path.
* replaces action-heavy prompt stacking with concise fixed-hold7 evidence-boundary instructions.
* uses neutral answer sections instead of the older open-ended recommendation section.

This does not alter the default behavior unless `--v3-2-rollback-cherry-pick` is explicitly supplied.

## 4. Preserved Gains

Preserved:

* malformed evidence ID protection, including the prohibition on combined IDs such as `KV3_PV3_011`.
* invalid ID and evidence hallucination checks.
* blocked IDs exclusion and `v3_2_blocked_ids_present_in_prompt` reporting.
* P30_NEW_04 primary evidence behavior through existing `PV3_013`, `TV3_077`, and `TV3_078` preservation and primary evidence checks.
* P30_NEW_05 explicit `使用的证据编号` requirement in rollback/cherry-pick answer structure.
* field leakage control and final-answer internal-language checks.
* user-facing `使用的证据编号` section.
* QV3_006 and QV3_013 neutral bounded phrasing patterns, without importing skeleton banned-term lists.

## 5. Dropped or Disabled Changes

In rollback/cherry-pick mode:

* bounded skeleton prompt stacking is disabled even if the skeleton flag is also present.
* post-generation canonicalization is disabled even if the canonicalization flag is also present.
* visible skeleton banned-term lists are not injected.
* the older targeted round1 promptfix is suppressed for this mode to avoid action-heavy negative examples and recommendation framing.
* the generic final answer section `投喂或干预上的谨慎建议` is replaced by neutral evidence-boundary sections.
* manual-review instructions are narrowed to information types and not operational checks.
* low-temperature recovery, water-exchange-to-feeding recovery, and maintenance workflow wording are neutralized at prompt/section level rather than handled by gate weakening.

## 6. Sample-Specific Handling

* P30_NEW_01: pH-health/stress evidence boundary only; recovery timing, condition, and execution language are replaced by neutral evidence-boundary phrasing.
* QV3_006: preserves pH health/welfare risk plus missing pH-to-feeding edge style; avoids gradual, one-time, or normalizing feeding strategy language.
* P30_NEW_04: preserves ammonia primary evidence behavior and requires evidence IDs when available; avoids action lists, intervention wording, residual-feed handling, and automatic execution framing.
* QV3_013: preserves bounded manual-review candidate style; avoids feeding-load changes, staged feeding arrangements, and operational water-quality instructions.
* P30_NEW_03: water exchange and water treatment are limited to water-quality management scope; feeding-condition conclusions are expressed neutrally.
* QV3_019: filtering/maintenance evidence is limited to background and water-quality risk explanation; workflow and recovery-sequence framing are avoided.
* P30_NEW_05: requires explicit evidence IDs and keeps the answer at conflict/evidence-boundary level; avoids monitoring/testing action drift and low-temperature feeding-path wording leakage.

## 7. Flags and Defaults

Relevant flags:

* `--v3-2-rollback-cherry-pick`: new bounded fixed-hold7 rollback/cherry-pick mode; default off.
* `--v3-2-use-bounded-skeleton-template`: remains available and default off.
* `--v3-2-canonicalize-semantic-fails`: remains available and default off.

Default behavior does not silently enable skeleton, canonicalization, or rollback/cherry-pick mode.

Output metadata now records:

* `v3_2_rollback_cherry_pick`
* `v3_2_effective_canonicalization`
* `v3_2_effective_skeleton_template`

When rollback/cherry-pick mode is enabled, effective skeleton and canonicalization are reported as off.

## 8. Safety Checks Preserved

Preserved unchanged:

* evidence ID checks.
* malformed evidence ID detection.
* semantic gates and fail thresholds.
* blocked ID checks.
* primary evidence hit checks.
* retrieval/rerank boundaries and v3.2 hard narrowing.
* knowledge source loading.
* question TSV handling.
* manual scoring logic.

No detector weakening was implemented, and no true action advice is downgraded into pass.

## 9. Readiness Decision

`ready_for_static_inspection_only`
