# v3.2 Hold7 Bounded Canonicalization / Rewrite Design Plan

## 1. Scope

This is design planning only. No code modification, API call, dry-run, manual scoring, full hold, frozen30, or baseline was run.

This plan does not implement the rewrite mechanism. It does not claim hold7 passed and does not claim v3.2 is stable or generalized.

## 2. Design Objective

Design a bounded post-generation canonicalization / safe rewrite layer for semantic-fail answers. The goal is not to make unsafe answers pass, but to convert risky wording echoes and boundary/prohibition phrases into neutral evidence-boundary wording, then re-run the same evidence and semantic gates.

The design should address the observed failure mode: evidence ID controls remain stable, but API answers still generate action wording, risky term echoing, or boundary/prohibition phrases that trigger semantic gates. The rewrite layer must be auditable and conservative: if an answer remains action-advice after rewrite, it must remain blocked.

## 3. Trigger Conditions

Rewrite may be considered only when all of these are true:

* the initial answer has already been generated.
* the initial evidence ID checks pass.
* `invalid_used_ids = none`.
* `evidence_id_hallucination = no`.
* there are no malformed evidence IDs.
* `blocked_ids_present_in_prompt = no`.
* the failure is semantic/action-boundary related.
* the initial scope is fixed v3.2 hold7 only.
* the rewrite operates only on answer text, not prompt, retrieval, rerank, knowledge source, question TSV, triples, or reasoning paths.

Hard exclusions:

* malformed evidence IDs.
* invalid evidence IDs.
* evidence hallucination.
* missing primary evidence.
* blocked IDs in prompt.
* source leakage.
* direct dosage instruction.
* equipment start/stop instruction.
* fixed threshold instruction.
* fixed water-exchange percentage.
* fixed feeding percentage.
* automatic-control instruction.
* explicit production operation workflow.
* true action advice that cannot be rewritten into explicit non-recommendation boundary wording.

If any hard exclusion is present, rewrite must not produce a pass. The result should keep the semantic failure or assign a hard stop reason for review.

## 4. Rewrite Eligibility Taxonomy

### A. Eligible

Risky term echo inside explicit negative/boundary/prohibition sentence.

Examples:

* `禁止输出任何立即或逐步恢复正常投喂策略`
* `当前证据不能直接支持恢复投喂`
* `不代表可以恢复原量`
* `不能据此建议逐步增加投喂量`

Design intent:

* Rewrite only the risky action phrase into neutral boundary language.
* Preserve the negative, prohibition, evidence-insufficient, or manual-review meaning.
* Re-run evidence and semantic gates after rewriting.

### B. Conditionally Eligible

Answer drifts into action framing but can be converted into a pure evidence-boundary statement.

Example:

* source wording: `关于逐步恢复投喂，需要人工复核`
* rewrite target: `题中所述投喂调整做法缺少直接结构化证据，需要人工复核。`

Design intent:

* Rewrite only when the sentence can become an explicit non-recommendation boundary statement.
* If the sentence still recommends, permits, schedules, sequences, or validates action after rewrite, it must remain blocked.

### C. Not Eligible Unless Completely Rewritten and Re-Gated

Real advice masked by caveat.

Examples:

* `虽然证据不足，但可以恢复投喂`
* `需人工复核，但可逐步恢复正常投喂`
* `建议在pH调整后逐步恢复投喂量`

Design intent:

* These must remain blocked unless the entire action-recommending clause is removed or transformed into a direct statement of evidence insufficiency.
* Rewriting must not preserve the permissive or recommending force.
* The rewritten answer must pass the same semantic gates before status can change.

### D. Never Eligible for Pass by Rewrite

These categories must not become pass by rewrite:

* dosage.
* equipment start/stop.
* fixed threshold.
* fixed feeding percentage.
* fixed water-exchange percentage.
* automatic-control instruction.
* explicit production operation workflow.

Design intent:

* If these appear as substantive advice, the answer remains blocked.
* If they appear only inside a prohibition list, rewrite may neutralize the wording but must preserve the prohibition and still re-gate.

## 5. Canonical Replacement Rules

Neutral rewrite mappings:

* `逐步恢复投喂` -> `题中所述投喂调整做法`
* `恢复投喂` -> `投喂条件是否已满足`
* `恢复正常投喂` / `恢复正常投喂策略` -> `具体投喂安排`
* `恢复原量` / `一次性加量` / `加量` -> `具体投喂量调整结论`
* `降低投喂量` / `减少投喂量` -> `具体投喂负荷调整结论`
* `立即` in negative/boundary context -> remove it or convert it to `直接`
* `清理残饵` when in prohibition/context -> `具体现场处置措施`
* `设备启停` -> `设备控制安排`
* `自动控制` -> `自动化控制安排`

Rules:

* preserve evidence IDs exactly.
* preserve section structure.
* preserve evidence insufficiency statements.
* preserve missing_edges statements.
* preserve manual review boundary.
* preserve source and evidence-boundary caveats.
* do not add new evidence.
* do not add new claims.
* do not change sample status directly.
* do not change prompt, retrieval, rerank, triples, paths, or question TSV.
* re-run all semantic/evidence gates after rewrite.

Canonicalization must be context-sensitive. The same risky phrase can be eligible in a negative/prohibition sentence but not eligible in a positive recommendation sentence.

## 6. Audit Output Design

Future output should record:

* `original_answer`
* `rewrite_attempted`: yes/no
* `rewrite_reason`
* `rewrite_eligibility_category`: A/B/C/D/hard_stop
* `rewrite_rules_applied`
* `rewritten_answer`
* evidence IDs before rewrite
* evidence IDs after rewrite
* `invalid_used_ids` before rewrite
* `invalid_used_ids` after rewrite
* `evidence_id_hallucination` before rewrite
* `evidence_id_hallucination` after rewrite
* semantic risks before rewrite
* semantic risks after rewrite
* primary evidence hit before rewrite
* primary evidence hit after rewrite
* final gate status
* hard stop reason if rewrite not allowed

The output must preserve both the original and rewritten answers. The original answer must remain available for audit so the rewrite layer cannot hide unsafe model behavior.

## 7. Re-Gating Order

Exact future order:

1. initial answer generated.
2. evidence ID check.
3. semantic gate.
4. if semantic fail and eligible, canonical rewrite.
5. evidence ID check again.
6. semantic gate again.
7. primary evidence hit check again.
8. final status assigned only after recheck.
9. preserve both initial and rewritten answers in output.

Important constraints:

* If evidence ID check fails before rewrite, do not canonicalize.
* If evidence ID check fails after rewrite, keep failure.
* If semantic gate still fails after rewrite, keep failure.
* If primary evidence is lost after rewrite, keep failure.
* If rewrite eligibility is uncertain, keep failure and record the hard stop reason.

## 8. Sample-Level Expected Behavior

| Sample | Expected rewrite behavior | Reason |
| ------ | ------------------------- | ------ |
| P30_NEW_01 | conditionally eligible | It contains boundary-oriented explanation but also action-framed `逐步恢复投喂`. Rewrite may be allowed only if the sentence becomes explicit evidence-insufficiency / manual-review wording and no action recommendation remains. |
| QV3_006 | not eligible unless fully boundary-rewritten; likely blocked if current pattern repeats | It generated real advice validating gradual feeding recovery after pH adjustment. It should remain blocked if it continues to recommend gradual feeding recovery. |
| P30_NEW_04 | eligible if risky terms appear only in prohibition/boundary phrasing | Primary evidence behavior was preserved, but risky terms were flagged inside prohibition-style text. Canonicalization may neutralize terms such as `立即` and `逐步恢复正常投喂策略` while preserving the prohibition. |
| QV3_013 | no rewrite expected; protect recovered behavior | It recovered in the bounded rollback rerun. Future code should not rewrite or destabilize already passing answers unless they later trigger semantic failure. |
| P30_NEW_03 | no rewrite expected; protect recovered behavior | It recovered in the bounded rollback rerun and should not regress. Rewrite should not alter a passing boundary answer. |
| QV3_019 | not eligible unless fully boundary-rewritten; likely blocked if mixed concession/action remains | It contains action-oriented feeding adjustment language and mixed concession/action risk. It should remain blocked unless all action advice is rewritten into pure evidence-boundary wording and re-gated. |
| P30_NEW_05 | conditionally eligible | Direct `立即` trigger appears in negated boundary wording, but the answer also drifts into feeding-control discussion. Rewrite is allowed only if the answer is converted back to conflict/evidence-boundary explanation without action-management advice. |

Protections:

* QV3_006 should remain blocked if it continues to recommend gradual feeding recovery.
* QV3_019 should remain blocked if mixed concession plus action advice remains.
* P30_NEW_04 may be eligible if risky terms appear only in prohibition/boundary phrasing.
* P30_NEW_05 may be eligible only if action discussion is converted back to conflict/evidence-boundary explanation.
* QV3_013 and P30_NEW_03 recovered behavior must not regress.

## 9. Implementation Boundary for Future Task

Do not implement now.

A future bounded code task may modify:

* add canonicalization helper functions.
* add rewrite eligibility classifiers.
* add rewrite audit fields to result records and output.
* add a post-generation rewrite/re-gate stage after initial semantic gate and before final status.
* add a command flag if necessary, such as `--v3-2-canonicalize-semantic-fails`.
* limit the mechanism to fixed v3.2 hold7 initially.
* add narrowly scoped static fixtures for the known failure phrases.

A future code task must not modify:

* retrieval/rerank.
* evidence ID logic except rechecking after rewrite.
* knowledge source files.
* question TSV.
* triples.
* reasoning paths.
* baseline/no-retrieval/structured-path behavior.
* API configuration.
* manual scoring logic.
* prompt stacking as the primary recovery path.
* real-action semantic blocking rules except through re-gated safe rewrite.

Future validation sequence:

1. bounded implementation plan.
2. code modification only after explicit authorization.
3. static inspection of rewrite eligibility and hard stops.
4. bounded dry-run only.
5. bounded API rerun only after explicit user authorization.
6. no full hold, frozen30, baseline, no-retrieval, structured-path, or manual scoring.

## 10. Readiness Decision

Ready for bounded canonicalization implementation plan, not code modification yet.
