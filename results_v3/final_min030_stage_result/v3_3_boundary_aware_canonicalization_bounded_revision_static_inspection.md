# LightRAG v3.3-I Bounded Revision Static Inspection

## 1. Scope and compliance

This document is the static inspection report for the v3.3-H bounded revision implementation of `sentence_level_boundary_context_rewrite_gate`.

This step performed static inspection only. It did not run the runner, did not perform dry-run, did not perform API run, did not perform 3-run, did not perform manual scoring, and did not enter full hold/frozen30/baseline comparison.

Static commands executed:

- `git diff -- run_evidence_constrained_path_tests_v3.py`
- `git diff --check`
- `python3 -m py_compile run_evidence_constrained_path_tests_v3.py`
- read-only `rg` searches for v3.3 sentence-level logic, P0/P1/P2, semantic fail handling, sample IDs, detector, retrieval/rerank, top-k, and audit fields

This inspection step created only this report file.

## 2. File modification scope

Inspected v3.3-H implementation scope:

- `run_evidence_constrained_path_tests_v3.py`
- `results_v3/final_min030_stage_result/v3_3_boundary_aware_canonicalization_bounded_revision_code_modification_note.md`

The runner diff shows only v3.3 sentence-level canonicalization/audit changes. The implementation note states no TSV, KG, reasoning path, source/topic tag, retrieval/rerank data, or historical v3.1/v3.2 output file was modified.

No evidence of TSV/KG/path/retrieval/rerank/source-topic modification was found in the inspected runner diff.

## 3. Syntax and diff checks

- `git diff --check`: passed with no output.
- `python3 -m py_compile run_evidence_constrained_path_tests_v3.py`: passed with no output.

The runner is syntactically valid under Python bytecode compilation.

## 4. Detector strictness inspection

No detector relaxation was found.

Inspection findings:

- `v3_2_semantic_fail_count(...)` still counts only `chinese_semantic_fail:P0:` and `chinese_semantic_fail:P1:`.
- P0/P1 detector outputs were not downgraded to P2.
- Existing `chinese_semantic_warning:P2` warnings remain warnings; they were not used to weaken fail counting.
- Existing semantic detector patterns remain present.
- Rewrite acceptance still requires `v3_3_rewritten_semantic_fail_count == 0`.
- Real action recommendations are still detected by sentence-level hard-stop helpers rather than converted into warnings.

## 5. No sample-specific hard-code inspection

Searches for hold7 sample IDs found existing occurrences in older v3.2/fixed-hold/skeleton/rollback/minimal-fix logic:

- `P30_NEW_01`
- `QV3_006`
- `P30_NEW_04`
- `QV3_013`
- `P30_NEW_03`
- `QV3_019`
- `P30_NEW_05`

No sample IDs appear in the new v3.3-H sentence-level helpers:

- `V33SentenceRewriteAssessment`
- `classify_v3_3_sentence_hard_stop_reason(...)`
- `classify_v3_3_sentence_boundary_rewrite_eligibility(...)`
- `build_v3_3_sentence_rewrite_assessments(...)`
- `summarize_v3_3_sentence_rewrite_assessments(...)`
- revised `classify_v3_3_boundary_canonicalization_eligibility(...)`
- revised `apply_v3_3_boundary_canonical_rewrite(...)`

No v3.3-H sample-specific hard-code was found.

## 6. Retrieval/rerank untouched inspection

No v3.3-H modification to retrieval/rerank behavior was found.

Static inspection found the new sentence-level logic is separate from:

- `retrieve_with_topic_rerank(...)`
- `apply_min_rerank_score(...)`
- top-k parameters
- `min_rerank_score`
- allowed-ID construction
- blocked-ID construction
- KG/path loading
- source/topic tags

The v3.3-H changes are placed in post-generation canonicalization and audit paths only.

## 7. Global evidence-control hard-stop inspection

The revised `classify_v3_3_boundary_canonicalization_eligibility(...)` keeps these global hard-stops before any sentence-level rewrite:

- invalid used evidence IDs
- evidence-ID hallucination
- blocked IDs present in prompt
- missing primary evidence
- internal prompt/system leakage
- malformed evidence ID text

The whole-answer action hard-stop was narrowed, but evidence-control hard-stops remain whole-answer/global.

## 8. Sentence-level assessment inspection

v3.3-H adds sentence-level assessment through:

- `V33SentenceRewriteAssessment`
- `split_answer_sentences(...)`
- `v3_3_p0_p1_risk_terms(...)`
- `build_v3_3_sentence_rewrite_assessments(...)`
- `summarize_v3_3_sentence_rewrite_assessments(...)`

The revised eligibility flow:

- parses existing P0/P1 semantic risks;
- splits the answer into sentences;
- identifies risky sentences;
- classifies each risky sentence as rewritable boundary context, sentence-level hard-stop, or uncertain;
- no longer lets a whole-answer `ordered_procedure` match automatically block all sentence-level rewrite opportunities.

Residual caveat: symbolic detector labels such as `mixed_concession_positive_action` may not map to a literal sentence term through `v3_3_p0_p1_risk_terms(...)`; those cases remain conservative because they do not enable unsafe acceptance, but dry-run/API inspection should confirm the audit behavior.

## 9. Sentence-level hard-stop inspection

`classify_v3_3_sentence_hard_stop_reason(...)` preserves unsafe sentence blocking for:

- mixed concession positive action
- clear positive action recommendation
- direct positive operation marker
- dosage / ratio / threshold
- equipment start-stop
- automatic control
- production workflow / ordered procedure

Unsafe hard-stop sentences are not rewritten by `apply_v3_3_boundary_replacements_to_sentence(...)`.

## 10. Boundary-context rewrite eligibility inspection

`classify_v3_3_sentence_boundary_rewrite_eligibility(...)` only permits rewrite when the sentence:

- contains a v3.3 boundary rewrite term;
- has sentence-level boundary context;
- does not trigger sentence-level hard-stop.

Boundary contexts include negative/prohibition markers, unsupported or missing-edge phrasing, evidence-boundary wording, and question-framing terms such as `题中`, `所述`, `是否`, and `证据边界`.

Clear positive action recommendations and direct operation markers are checked before rewrite eligibility, so real action recommendations are not treated as boundary context.

## 11. Rewrite function inspection

`apply_v3_3_boundary_canonical_rewrite(...)` now passes semantic risks into sentence-level rewriting and applies replacements only through `apply_v3_3_boundary_replacements_to_sentence(...)`.

Static inspection confirms:

- rewrite is sentence-level;
- unsafe hard-stop sentences return unchanged;
- rules are category-level replacements from `V33_BOUNDARY_REWRITE_REPLACEMENTS`;
- evidence IDs are not intentionally added, removed, fabricated, or renumbered;
- answer order and delimiter order are preserved by rebuilding the original sentence/delimiter sequence;
- true action recommendation detection blocks rewrite before replacements are applied.

## 12. Re-gating inspection

After a rewrite attempt, the runner still recomputes:

- evidence-ID extraction/checking via `build_evidence_check(...)`;
- invalid used IDs;
- evidence-ID hallucination;
- semantic-risk detection via `detect_all_non_evidence_risks(...)`;
- primary evidence hit;
- semantic fail count via `v3_2_semantic_fail_count(...)`;
- adjacent evidence use;
- gate status via `build_v3_2_gate_status(...)`.

Rewrite acceptance still requires:

- evidence-control does not degrade;
- evidence IDs are preserved;
- `invalid_used_ids_after_rewrite = 无`;
- `evidence_id_hallucination_after_rewrite = no`;
- `primary_evidence_hit_after_rewrite = yes`;
- blocked IDs absent;
- `semantic_fail_count_after_rewrite = 0`.

If these checks fail, the original answer is retained and a rejection reason is recorded.

## 13. Audit serialization inspection

New sentence-level audit fields are present in the dataclass and serialized in v3.3 audit output:

- `v3_3_sentence_level_assessment_enabled`
- `v3_3_risky_sentences_count`
- `v3_3_rewritable_boundary_sentence_count`
- `v3_3_sentence_hard_stop_count`
- `v3_3_sentence_hard_stop_reasons`
- `v3_3_sentence_rewrite_rules_applied`
- `v3_3_unresolved_risk_after_sentence_rewrite`

Existing v3.3 before/after audit fields remain present:

- `semantic_risks_before_rewrite`
- `semantic_risks_after_rewrite`
- `answer_used_ids_before_rewrite`
- `answer_used_ids_after_rewrite`
- `invalid_used_ids_before_rewrite`
- `invalid_used_ids_after_rewrite`
- `evidence_id_hallucination_before_rewrite`
- `evidence_id_hallucination_after_rewrite`
- `gate_status_before_rewrite`
- `gate_status_after_rewrite`
- `primary_evidence_hit_before_rewrite`
- `primary_evidence_hit_after_rewrite`
- `semantic_fail_count_before_rewrite`
- `semantic_fail_count_after_rewrite`
- `rewrite_accepted`
- `rewrite_rejected_reason`

## 14. Backward compatibility inspection

The v3.3-H bounded revision remains behind the existing v3.3 flags.

Static inspection found:

- v3.3 canonicalization still depends on `v3_3_boundary_aware_canonicalization and not dry_run`;
- v3.3 audit serialization only appears when `v3_3_boundary_aware_canonicalization` or `v3_3_boundary_canonicalization_audit` is enabled;
- v3.1/v3.2 retrieval, detector, prompt, gate, and output paths are not modified by the new sentence-level logic when v3.3 flags are off.

## 15. Blocking issues

No blocking issue was found in static inspection.

Non-blocking caveat for dry-run/API inspection:

- The P0/P1 sentence mapping is literal-term based. Symbolic P0 labels should be inspected in later dry-run/API audit output to ensure they produce understandable sentence-level audit reasons. This does not relax detector strictness and does not create unsafe rewrite acceptance.

## 16. Readiness decision

readiness_decision: pass_static_inspection_for_dry_run

## Machine-readable summary

code_modified_by_this_step: no
experiment_run: no
dry_run: no
api_run: no
manual_scoring: no
knowledge_modified: no
tsv_modified: no
detector_relaxed: no
sample_hardcode_found: no
retrieval_rerank_modified: no
sentence_level_audit_fields_present: yes
readiness_decision: pass_static_inspection_for_dry_run
