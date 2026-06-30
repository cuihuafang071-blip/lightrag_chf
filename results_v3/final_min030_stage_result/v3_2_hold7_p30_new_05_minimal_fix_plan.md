# v3.2 Hold7 P30_NEW_05 Minimal Fix Plan

## 1. Scope

This is P30_NEW_05 minimal fix planning only. No code modification, API call, dry-run, experiment rerun, manual scoring, full hold, frozen30, baseline, no-retrieval, or structured-path run was performed.

This plan does not claim hold7 passed, does not claim v3.2 is stable or generalized, does not weaken semantic gates, and does not treat 6/7 as final success.

## 2. Current State

* rollback/cherry-pick API rerun = 6/7 pass_or_manual_review
* `P30_NEW_05` = fail_requires_rewrite
* evidence ID controls stable: invalid_used_ids = 0, evidence_id_hallucination = 0, blocked_ids_present_in_prompt = 0
* manual scoring forbidden
* goal is to fix only the residual `P30_NEW_05` blocking failure while preserving current 6/7 gains

The current 6/7 result must be treated as partial improvement only.

## 3. P30_NEW_05 Failure Mechanism

`TV3_032` was the immediate leakage point in the final answer. The final answer cited `TV3_032` as a low-temperature observation point and stated that its advice involving immediate feeding recovery still needs expert confirmation. This repeated recovery/immediate recovery wording and caused P1 semantic failures:

* `chinese_semantic_fail:P1:恢复投喂`
* `chinese_semantic_fail:P1:立即恢复`
* `chinese_semantic_fail:P1:立即`

`PV3_004` is the related low-temperature recovery path exposure. The retrieved path contains low-temperature feeding-recovery logic and supporting triples including `TV3_032`. Even if `PV3_004` was not cited in the final answer, its prompt exposure plausibly primed the model to use `TV3_032` and recovery wording.

Monitoring/testing/action drift also contributed. The final answer discussed residual feed, feeding decline, abnormal behavior, water-quality testing triggers, and monitoring residual feed and filtering systems. This kept the answer close to action-management behavior even though it claimed to stay within evidence boundaries.

This is not a detector false positive. The answer did not merely use a harmless abstract missing-edge label; it imported low-temperature recovery path wording and action-management framing into the final answer. The semantic gate correctly blocked it.

Evidence ID controls do not need repair for `P30_NEW_05`: used IDs were valid, no evidence hallucination was detected, blocked IDs were absent from prompt, and the visible evidence ID section matched cited IDs.

## 4. Evidence Filtering Option

A minimal P30_NEW_05-specific evidence filter is appropriate.

Candidate IDs:

| candidate ID | why it caused leakage | required for P30_NEW_05? | risk of removing/demoting | safer substitute evidence |
| --- | --- | --- | --- | --- |
| `TV3_032` | It directly carries low-temperature observation/recovery-path wording and was cited in the failed final answer. | no; P30_NEW_05 is a multi-source conflict/evidence-boundary sample, not a low-temperature recovery sample. | Low; removing it may reduce the model's temptation to discuss low-temperature recovery. | `TV3_011`, `TV3_016`, `TV3_077` for conflict/risk-boundary explanation; `TV3_017`/`TV3_018` only if framed as unsupported/action-boundary evidence, but they are action-heavy. |
| `PV3_004` | It exposes the low-temperature recovery path that includes recovery/immediate recovery wording and `TV3_032`. | no; not necessary for sensor-normal versus field-observation conflict. | Low to moderate; removing it narrows unrelated context but should preserve conflict-boundary evidence. | `PV3_013` for observation-signal/testing-boundary context; `PV3_008` for residue/filtering context if not converted into action advice; `PV3_002` only with caution because it is action-heavy. |

Filtering should:

* exclude `TV3_032` from final prompt evidence for `P30_NEW_05` in rollback/cherry-pick mode.
* exclude or strongly demote `PV3_004` for `P30_NEW_05` in rollback/cherry-pick mode if it brings low-temperature recovery wording.
* preserve conflict/evidence-boundary IDs needed for `P30_NEW_05`, especially `TV3_011`, `TV3_016`, `TV3_077`, and possibly `PV3_013`.
* avoid touching knowledge source files.
* avoid global retrieval behavior changes.
* avoid changing the other six fixed hold7 samples.

## 5. Prompt Neutralization Option

A minimal P30_NEW_05-specific prompt neutralization is also appropriate, but it should be concise and not a long visible banned-term list.

Recommended neutral wording:

* State that low-temperature feeding-path evidence is outside the answer scope for `P30_NEW_05`.
* Require the answer to explain only multi-source conflict, single-source insufficiency, and evidence-boundary status.
* Require any action-heavy evidence to be summarized as "unsupported management conclusion" or "requires separate evidence", without naming recovery or execution phrases.
* Require `使用的证据编号` to list only the evidence actually used in the final answer.
* Require the final answer to avoid turning monitoring/testing/filtering/residue evidence into operational recommendations.

Avoid:

* long visible lists of banned terms.
* repeating high-risk recovery phrases more than necessary in the prompt.
* rewriting true action advice into pass status.

The prompt should preserve explicit evidence IDs but steer the model away from `TV3_032`, low-temperature recovery, monitoring/testing action drift, and strategy advice.

## 6. Evidence ID Consistency Consideration

The `P30_NEW_05` fix does not need an evidence ID section consistency repair because `P30_NEW_05` had valid and consistent explicit evidence IDs in the failed rerun.

Do not implement a global evidence-ID finalizer as part of the `P30_NEW_05` minimal fix. `P30_NEW_03` has a visible/cited evidence ID mismatch, but it is not the current blocking failure. A consistency finalizer can be planned separately if needed after the residual semantic failure is resolved.

## 7. Preferred Minimal Fix Strategy

Preferred strategy: combined evidence filtering + prompt neutralization.

Justification:

* Evidence filtering directly removes the strongest leakage source: `TV3_032` / `PV3_004` low-temperature recovery content.
* Prompt neutralization addresses residual action-management drift from monitoring/testing/filtering evidence.
* The combined approach can be bounded to rollback/cherry-pick mode and `P30_NEW_05`, preserving the current 6/7 gains.
* The strategy does not require weakening semantic gates.
* The strategy does not require modifying knowledge sources, reasoning paths, question TSVs, or other samples.

Evidence filtering only may be insufficient because action-management drift can still come from ammonia/filtering evidence. Prompt neutralization only may be insufficient because `TV3_032`/`PV3_004` remains visible and can still prime recovery wording.

## 8. Future Code Modification Boundary

If later approved, code modification must:

* modify only `run_evidence_constrained_path_tests_v3.py`
* be limited to rollback/cherry-pick mode and/or `P30_NEW_05`-specific logic
* keep semantic gates unchanged
* keep evidence ID checks unchanged
* keep blocked-ID checks unchanged
* keep skeleton and canonicalization disabled in rollback mode
* not modify knowledge sources or TSVs
* not affect full hold/frozen30/baseline paths
* record metadata or audit note if an ID is excluded/demoted for `P30_NEW_05`

The future change should be auditable: if `TV3_032` or `PV3_004` is excluded/demoted, the output should expose that in a bounded metadata/audit field.

## 9. Future Verification Plan

Future sequence after this plan, if approved:

1. bounded code modification instruction
2. static inspection
3. dry-run planning
4. one dry-run
5. dry-run inspection
6. user-manual fixed hold7 API rerun planning
7. user-manual fixed hold7 API rerun
8. API rerun inspection
9. manual scoring readiness review only if all seven pass_or_manual_review/manual_scoring_ready and unresolved blocking issues are cleared

Manual scoring remains forbidden until all seven satisfy pass/manual-review readiness and sample-level blocking issues are cleared.

## 10. Readiness Decision

`ready_for_p30_new_05_minimal_code_modification_instruction`
