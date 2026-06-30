# v3.2 Hold7 Issue-Focused Code Modification Note

## 1. Scope

This note records a bounded code modification for the hold7 issue-focused failures.

Only `run_evidence_constrained_path_tests_v3.py` was modified.

No experiment was run. No runner, dry-run, evaluation, rescore, hold, frozen30, baseline, no-retrieval, structured-path, larger sample, test, or format command was run.

No knowledge source, question TSV, topic tag, source file, hold7 input TSV, existing output, scoring archive, baseline file, hold file, or frozen history file was modified.

## 2. Modified Areas

* pH/feed recovery boundary gate
  * Expanded pH-health/stress trigger coverage for pH abnormal fluctuation, pH adjustment, feeding decline/feeding fluctuation, feeding recovery, one-time increase, evidence-insufficient, and manual-review wording.
  * Added a compound-context guard so pH-temperature-ammonia compound evidence is not used as the primary path unless ammonia, temperature, high temperature, compound stress, or non-ionized ammonia is explicitly present.

* semantic detector boundary exception
  * Added explicit action terms such as suggested recovery feeding, gradual/stepwise feed increase, reduce feeding amount, fixed-ratio recovery, automatic recovery, and direct normal feeding recovery.
  * Added negative/boundary phrases for evidence-insufficient, cannot-support, cannot infer recovery, maintenance-not-equal-recovery, and manual-review wording so these can remain non-blocking boundary warnings.
  * Kept positive/action recommendation detection in place; the change does not remove keyword detection.

* primary evidence use enforcement
  * Strengthened the ammonia-management prompt constraints to require primary evidence ID citation when PV3_013 / TV3_077 / TV3_078 are available.
  * Did not loosen `v3_2_primary_evidence_hit`; omitted primary evidence IDs should still fail the automatic gate.

* filtering maintenance / water-management recovery boundary
  * Added `filtering_maintenance_boundary` gate context for filtering maintenance, completed maintenance, cleaning/maintenance, and immediate/normal feeding recovery questions.
  * Added rerank support for filtering-maintenance evidence and hard narrowing against ammonia/pH-compound evidence that should not replace the maintenance boundary.
  * Added prompt constraints stating that completed management action does not equal system recovery or feeding recovery.

## 3. Sample Mapping

| Target sample | Previous failure | Modification intended to address it |
| ------------- | ---------------- | ----------------------------------- |
| P30_NEW_01 | fail_requires_rewrite; pH/feed recovery action wording and adjacent pH-temperature-ammonia evidence overuse | Expanded pH/feed recovery boundary trigger and narrowed non-explicit compound pH-temperature-ammonia evidence. |
| QV3_006 | fail_requires_rewrite; pH adjustment produced recovery / immediate / increase wording | Expanded pH adjustment trigger and stricter pH-health/stress prompt boundary against recovery rhythm and one-time increase wording. |
| P30_NEW_04 | fail_missing_primary_evidence; ammonia primary evidence was prompted but not cited in final answer | Strengthened ammonia-management prompt requirement to cite PV3_013 / TV3_077 / TV3_078 when available, while keeping primary evidence hit strict. |
| QV3_013 | fail_requires_rewrite; reduce-feeding action wording | Expanded ammonia trigger for light ammonia elevation and feeding decline; added reduce-feeding terms to semantic detector action checks. |
| P30_NEW_03 | fail_requires_rewrite; water-exchange recovery wording flagged | Expanded negative/boundary semantic exceptions for cannot-support, evidence-insufficient, and manual-review recovery wording without removing action recommendation blocks. |
| QV3_019 | fail_requires_rewrite; filtering-maintenance-to-feeding-recovery action wording | Added filtering-maintenance / water-management recovery gate and semantic boundary handling for completed maintenance not equal to feeding recovery. |
| P30_NEW_05 regression guard | pass_or_manual_review | No conflict/evidence-boundary trigger was broadened toward P30_NEW_05; current pass-oriented behavior should be preserved for later review. |

## 4. Non-Goals

* no triples modification
* no reasoning paths modification
* no question TSV modification
* no source/topic tag modification
* no full hold
* no frozen30
* no baseline
* no stability/generalization claim

## 5. Required Review Before Rerun

Code diff must be reviewed by user/GPT before any hold7 rerun.
