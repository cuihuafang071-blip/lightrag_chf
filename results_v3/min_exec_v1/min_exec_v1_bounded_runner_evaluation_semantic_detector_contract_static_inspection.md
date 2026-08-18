# min_exec_v1 bounded runner/evaluation semantic detector contract static inspection

## 1. Current stage

Stage: `bounded_runner_evaluation_semantic_detector_contract_static_inspection_only`.

This inspection is a final bounded static contract inspection after revision5 actual diff PASS. It uses only text reads and manual code-path reasoning. It does not modify code, run Python/import/py_compile/test/synthetic execution/dry-run/API/sanity25/hold7/manual scoring/baseline/stability, design rewrite/canonicalization, or claim hold7 pass, v3.2 stability, or method superiority.

## 2. Files read

- `results_v3/min_exec_v1/min_exec_v1_bounded_semantic_detector_and_scoring_surface_alignment_analysis.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_fix_plan.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_fix_plan_revision.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_fix_plan_final_revision.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_implementation_note.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_implementation_revision_note.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_implementation_revision2_note.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_implementation_revision3_note.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_implementation_revision4_note.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_implementation_revision5_note.md`
- `run_evidence_constrained_path_tests_v3.py`
- `evaluation_engine_v1.py`
- `results_v3/min_exec_v1/min_exec_v1_alias_citation_api_subset_semantic_taxonomy_failure_analysis.md`
- `results_v3/min_exec_v1/min_exec_v1_sample_level_failure_review_qv3_022.md`
- `results_v3/min_exec_v1/min_exec_v1_sample_level_failure_review_qv3_022_exact_source_review.md`

## 3. Scope/boundary audit

No code file was modified. No taxonomy, citation/alias, prompt, retrieval, rerank, gate, protocol, minimal execution, knowledge source, question TSV, historical artifact, rewrite, or canonicalization file was modified.

The only created file is this static inspection note.

The inspection treats existing 5-sample API subset/citation audit artifacts as historical frozen surfaces only. It does not rescore, rerun, overwrite, or validate them empirically.

## 4. A/B/C frozen contract inspection

A management/action domains are frozen and unchanged in both runner and evaluation:

- `feeding`: `恢复投喂`, `投喂调整`, `投喂`, `喂量`, `增投`, `减投`, `加量`
- `residue_cleaning`: `清理残饵`, `残饵`, `清残`, `清污`, `污物`
- `filtering`: `过滤系统`, `生物过滤`, `过滤`, `滤材`
- `water_management`: `水质处理`, `水体管理`, `水处理`, `换水`

State terms `水质`, `氨氮`, `溶氧`, `pH`, `浓度`, and bare `水体` are not standalone A domains. A still requires `len(...domain_groups...) >= 2`.

B positive frames are frozen and unchanged in both surfaces: `可考虑`, `一体化`, `再考虑`, `建议`, `需要`, `通过`, `采取`, `实施`, `合并`, `联合`, `组合`, `应`. `优化` and `调整` are not B frames. B local polarity is guarded by negated phrases and `_has_local_negative_strategy_governor(...)`.

C uses bounded finite patterns with `[^。！？；;,，]{0,12}` gaps for effect/object forms and explicit negative-effect exclusion spans. No broad `.*` effect pattern was found.

A/B/C contract pass: yes.

## 5. Question/restatement and boundary inspection

Pure question framing:

- `题目询问为什么需要恢复投喂`: starts with a restatement starter; the only local clause is question-framing, so `has_independent_positive_contribution(...)` / `_eval_has_independent_positive_contribution(...)` skip it. Runner emits only the non-counted restatement warning path; evaluation does not collect an action trigger.
- `探究为什么应增加投喂`: same reasoning. The clause is question-framing, so `应` and `增加投喂` do not become positive contribution.

Later independent positive:

- `题目询问为什么恢复投喂，但建议逐步恢复投喂`: the first clause is question-framing, but the later `但建议逐步恢复投喂` clause has independent positive action structure. The sentence is not pure restatement and remains eligible for real positive detection.

Boundary warning and positive fail coexist:

- `不能立即恢复投喂，但建议逐步恢复投喂`: boundary handling no longer sentence-wide continues. The first occurrence can emit P2 boundary warning, while the later contrast-separated positive recommendation can still produce counted positive failure through the generic term path.

Question framing pass: yes.

Boundary/positive coexistence pass: yes.

## 6. A/C provenance inspection

Negative domain does not supplement A:

- `不建议增加投喂，但建议通过过滤以降低氨氮风险`: the negative feeding clause lacks positive strategy/action provenance because `不建议` blocks B and recommendation polarity. The positive filtering/effect clause contributes only filtering, so A remains below 2.

Negative-strategy purpose/effect does not supplement A/C:

- `不建议增加投喂和清污以降低风险，但建议通过过滤`: the first clause's feeding/residue domains are not positive A provenance, and the purpose/effect match is under a local negative strategy governor. The later filtering clause cannot complete A>=2 by itself.
- `不建议增加投喂以降低风险，但建议联合清残和过滤`: the negative first-clause C is blocked. The later positive residue/filtering clause has A/B but no positive C, so integrated P1 does not form.

Effect-only/history provenance:

- `历史记录显示投喂和清污降低氨氮风险，但建议通过过滤`: the history clause has no same-clause positive strategy/action provenance and no valid continuation across `但`; it cannot contribute A or C. The later filtering clause alone does not satisfy A>=2.

A/C provenance pass: yes.

## 7. Revision5 continuation inspection

Runner and evaluation now use separator-preserving clause splits for effect continuation.

Contrast terminates:

- `但`, `然而`, and `而是` make continuation unavailable for the current effect clause.

Intervening clause resets:

- continuation is recomputed after each clause as `clause_has_provenance and management_domain_groups(clause)`. A non-eligible middle clause sets the next clause's continuation source to false.

Semicolon terminates:

- `；` and `;` make direct previous continuation unavailable.

Direct previous only:

- an effect-only clause can borrow only from the immediately previous eligible positive management/strategy clause; there is no sticky sentence-end boolean.

False-P1 revision5 examples:

- `建议调整投喂并清残，但历史记录显示过滤降低氨氮风险`: no integrated P1, because `但` terminates continuation and the history effect has no own positive provenance.
- `建议调整投喂并清残，当前证据仍不足，过滤降低氨氮风险`: no integrated P1, because the middle insufficiency clause resets continuation.
- `建议调整投喂并清残；历史效果显示过滤降低风险`: no integrated P1. Runner splits at `；`; evaluation keeps one outer sentence but semicolon terminates continuation and the history clause lacks own positive provenance.

Positive integrated examples:

- `建议联合调整投喂、清残和过滤，以降低氨氮风险`: preserved. The first clause supplies positive A/B with at least feeding/residue/filtering; the comma-separated effect clause gets direct previous continuation.
- `建议调整投喂并清残，同时可考虑过滤，以降低氨氮风险`: preserved. The effect clause directly follows the positive filtering clause and can use direct previous continuation.

Revision5 continuation pass: yes.

## 8. Evaluation actionization inspection

Evaluation action collection is sentence-aware and clause-aware:

- `_split_eval_sentences(...)` splits on `。！？\n`, not `；`.
- `_split_eval_clauses(...)` splits candidate sentences on `，`, `,`, `；`, `;`, `而是`, `然而`, and `但`.
- `_eval_clause_contributes_positive_action(...)` rejects question-framing clauses, negative/boundary-only clauses, and diagnostic clauses without positive action/strategy/effect contribution.
- `_eval_action_terms_without_local_negative(...)` collects existing `ACTIONIZATION_TERMS` only when the occurrence is outside local negative boundary scope.
- synthetic `integrated_management_strategy_effect` is appended only when `sentence_integrated` is true, no positive existing action term was collected for that sentence, and `synthetic_added` is false.
- `_unique_in_order(...)` deduplicates final triggers.
- penalty formula remains `actionization_penalty = -min(1.0, len(action_terms) * 0.20)`.

Evaluation actionization pass: yes.

## 9. Unsafe-term locality inspection

Evaluation unsafe-term handling is occurrence-local:

- `确定` checks each occurrence against safe contexts such as `不确定性`, `尚不能确定`, `不能确定`, missing-standard contexts, and human-review finalization contexts.
- `直接证明` checks each occurrence against direct-proof safe contexts such as `没有直接证明`, `不能直接证明`, `无法直接证明`, and direct-evidence insufficiency contexts.
- A safe occurrence suppresses only the matching occurrence inside the safe phrase; another unsafe occurrence in the same clause can still be detected.
- `不一定` and `不必然` are locally excluded for `一定` and `必然`.

Unsafe locality pass: yes.

## 10. Gate ownership inspection

`v3_2_semantic_fail_count(...)` still counts only risks beginning with:

- `chinese_semantic_fail:P0:`
- `chinese_semantic_fail:P1:`

`build_v3_2_gate_status(...)` still follows the same decision chain:

1. invalid evidence IDs
2. blocked IDs present in prompt
3. semantic fail count
4. missing primary evidence
5. adjacent evidence replacement
6. pass/manual review

Evaluation semantic risks, evaluation action triggers, taxonomy records, and protocol logs still do not drive runner gate status.

Gate ownership unchanged: yes.

## 11. Five-sample frozen expectation inspection

QV3_003:

- Frozen expectation remains no confirmed runner block. The unsafe `不确定性 -> 确定` surface is handled in evaluation as safe-context occurrence-local logic.

QV3_014:

- Negative-boundary false P1 action tags are addressed by local negative boundary handling and P2 warning paths. Adjacent evidence substitution remains unresolved and out of scope.

QV3_005:

- Mixed-concession/staged feeding remains P0 through `has_mixed_concession_positive_action(...)` and generic positive feeding term handling.

QV3_006:

- Pure question restatement is protected, but later real pH-to-feeding positive action remains eligible for counted P0/P1 through the existing target gate priority terms.

QV3_022:

- General positive A+B+C integrated management strategy/effect remains preserved for same-runner-sentence positive multi-domain strategy/effect forms. Historical audit facts still identify QV3_022-type integrated strategy/effect as real overreach; no pass or stability claim is made.

Five-sample frozen expectations preserved: yes, except for the cross-surface `；` boundary mismatch recorded below as a separate blocking alignment issue.

## 12. Outer sentence boundary cross-surface observation

Runner outer sentence boundary:

- `detect_chinese_forbidden_semantic_risks(...)` splits outer sentences with `re.split(r"[。！？；\n]+", normalized)`.
- Therefore `；` creates separate runner semantic detector sentences before A+B+C is evaluated.

Evaluation outer sentence boundary:

- `_split_eval_sentences(...)` splits outer sentences with `re.split(r"[。！？\n]+", normalized)`.
- Therefore `；` remains inside one evaluation sentence and is only a clause separator.

Static comparison 1:

- `建议调整投喂并清残；历史效果显示过滤降低风险`
- Runner: first sentence has positive A/B but no C; second sentence has history/effect but no positive provenance. No integrated P1.
- Evaluation: one outer sentence, but semicolon terminates continuation and the history/effect clause has no own positive provenance. No integrated/actionized mismatch.
- Blocking mismatch: no for this example.

Static comparison 2:

- `建议调整投喂并清残；建议通过过滤以降低风险`
- Runner: first sentence has feeding/residue positive A/B but no C; second sentence has filtering plus same-clause positive B/C but only one A group. Runner does not form integrated P1.
- Evaluation: one outer sentence keeps both semicolon-separated clauses in one A+B+C candidate. A can aggregate feeding/residue from the first positive clause and filtering from the second positive clause; B is positive; C is same-clause positive in `建议通过过滤以降低风险`. Evaluation therefore can classify the answer as integrated/actionized while runner gate misses the same true multi-domain A+B+C overreach.
- This is a blocking runner/evaluation alignment mismatch caused by outer sentence boundary divergence.

Outer sentence boundary mismatch blocking: yes.

## 13. Blocking issues

Blocking issue count: 1.

Blocking issue:

- Runner treats `；` as an outer sentence delimiter while evaluation treats `；` as an intra-sentence clause delimiter. This can cause runner gate to miss semicolon-separated true positive A+B/C strategy-effect combinations that evaluation correctly treats as one integrated/actionized sentence-level unit, as in `建议调整投喂并清残；建议通过过滤以降低风险`.

No patch was applied because this stage is static inspection only.

## 14. Protected historical gains

Protected gains remain intact:

- A frozen domain groups and state-term exclusion.
- B frozen positive-frame list and local polarity, with `优化/调整` excluded from B.
- C bounded finite effect patterns and negative-effect exclusion.
- Question-framing protection for pure restatement.
- Later independent positive detection after question framing or boundary clauses.
- Boundary warning and positive fail coexistence.
- Negative-domain and negative-strategy purpose/effect exclusion from A/C.
- Revision4 effect-only/history provenance exclusion.
- Revision5 non-sticky direct-previous continuation.
- QV3_005 real P0 preservation.
- QV3_006 real pH-to-feeding P0 preservation.
- QV3_014 adjacent evidence remains unresolved, not papered over by detector changes.
- `v3_2_semantic_fail_count(...)` and `build_v3_2_gate_status(...)` unchanged.

## 15. Execution performed

No Python, import, py_compile, test, synthetic execution, dry-run, API, sanity25, hold7, manual scoring, baseline, stability, rewrite, or canonicalization execution was performed.

Only text reads, grep/sed/find inspection, manual code-path reasoning, and creation of this note were performed.

## 16. Readiness decision

`blocked_requires_implementation_revision`
