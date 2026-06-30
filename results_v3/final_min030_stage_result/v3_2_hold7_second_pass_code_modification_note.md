# v3.2 Hold7 Second-Pass Code Modification Note

## 1. Scope

This note records the bounded second-pass code modification.

Only `run_evidence_constrained_path_tests_v3.py` was modified.

No experiment was run. No API call, runner, dry-run, evaluation, rescore, full hold, frozen30, baseline comparison, no-retrieval, structured-path, larger sample, test, or format command was run.

No knowledge source, reasoning path file, question TSV, topic tag, source file, hold7 input TSV, existing output, scoring archive, baseline file, hold file, or frozen history file was modified.

## 2. Modified Areas

* evidence ID citation formatting guard
  * Added strict prompt instructions that evidence IDs must be copied exactly from `allowed_triple_ids`, `allowed_path_ids`, or `allowed_source_ids`.
  * Added explicit prohibitions against composed IDs such as `KV3_PV3_011`, `KV3_TV3_xxx`, and `PV3_TV3_xxx`.
  * Updated the existing invalid-ID retry prompt to limit correction to citation formatting and internal-language leakage without expanding evidence scope.

* required evidence ID section for safety-boundary answers
  * Added `_available_primary_evidence_ids_for_gate`.
  * Updated `final_answer_structure_for_record` so ammonia-management safety-boundary five-section answers must include primary evidence IDs inside section 1 when PV3_013 / TV3_077 / TV3_078 are available.
  * Kept the five-section safety-boundary structure intact.

* action-wording transformation template
  * Added base answer instructions to transform action terms from the question into evidence-boundary expressions.
  * Added preferred neutral wording such as “题中所述投喂调整做法”, “该类投喂结论”, “具体投喂安排”, and “投喂条件是否已满足”.
  * Added explicit blocking-language reminders for recovery, immediate, increase, reduce, and restore-original-amount wording.

* topic-specific answer templates
  * Strengthened pH-health/stress constraints to require no direct pH-to-feeding-stability edge and no feeding recovery edge.
  * Strengthened ammonia-management constraints to require primary evidence IDs and to keep pH/temperature/compound-stress evidence as boundary background.
  * Strengthened water-exchange-management constraints to avoid restoration/normal-feeding wording and use neutral feeding-condition language.
  * Strengthened filtering-maintenance boundary constraints to state that maintenance completion does not prove system recovery or feeding-condition satisfaction.

* internal language leakage guard
  * Expanded `INTERNAL_LANGUAGE_LEAKAGE_TERMS` to include `system instruction`, `system prompt`, `模型可见字段`, `内部约束`, `系统提示`, and `系统约束`.
  * Added final-answer prompt prohibitions against mentioning `allowed IDs`, `prompt`, `模型可见字段`, `内部约束`, `system instruction`, and related internal terms.
  * Reworded the base system prompt away from `allowed IDs` toward `可用证据编号清单`.

## 3. Sample Mapping

| Target sample | Previous failure | Modification intended to address it |
| ------------- | ---------------- | ----------------------------------- |
| P30_NEW_01 | fail_invalid_evidence_ids; malformed `KV3_PV3_011`; recovery-feeding wording | Exact evidence ID copying guard, explicit composite-ID prohibition, and pH-health/stress action-wording transformation template. |
| QV3_006 | fail_requires_rewrite; pH recovery / increase wording | Stronger pH boundary template and neutral wording for the question’s action terms. |
| P30_NEW_04 | fail_missing_primary_evidence; omitted primary IDs; leaked `allowed IDs` wording | Five-section safety-boundary template now embeds available primary evidence IDs in section 1 and strengthens internal-language leakage prohibitions. |
| QV3_013 | fail_requires_rewrite; action-like “立即” wording | Ammonia-management template now requires transforming reduction/immediate wording into evidence-boundary language while keeping detector strict. |
| P30_NEW_03 | fail_requires_rewrite; water-exchange recovery wording | Water-exchange template now prefers neutral “投喂条件是否已满足 / 具体投喂安排” language and blocks restoration wording as advice. |
| QV3_019 | fail_requires_rewrite; maintenance-to-normal-feeding recovery wording | Filtering-maintenance template now states maintenance completion does not prove system recovery or feeding-condition satisfaction. |
| P30_NEW_05 regression guard | pass_or_manual_review | No targeted gate trigger was broadened toward conflict/evidence-boundary cases; P30_NEW_05 should remain a regression guard. |

## 4. Detector Policy

* semantic detector was not globally loosened.
* real action recommendations remain blocking.
* no true action recommendation was intentionally downgraded to P2.
* Existing negative/boundary exceptions remain limited to explicit unsupported-boundary, evidence-insufficient, cannot-support, or manual-review wording.
* The second-pass change focuses on preventing risky wording generation before detection, not weakening detection after generation.

## 5. Retry / ID Handling Policy

* No new invalid-ID retry mechanism was added.
* Existing `--retry-on-invalid-ids` remains optional and is not enabled by default.
* No malformed evidence ID is silently normalized.
* No malformed ID is automatically converted to a valid ID without a retry/audit trail.
* The retry prompt was strengthened so any retry, if explicitly enabled later, is limited to citation formatting and internal-language leakage correction.
* Retry must not expand allowed IDs.
* Retry must not change the evidence scope or substantive answer content.
* Allowed IDs are not expanded by this modification.

## 6. Non-Goals

* no triples modification
* no reasoning paths modification
* no question TSV modification
* no source/topic tag modification
* no full hold
* no frozen30
* no baseline
* no larger sample
* no stability/generalization claim

## 7. Required Review Before Rerun

Code diff and this note must be reviewed by user/GPT before any dry-run or API hold7 rerun.
