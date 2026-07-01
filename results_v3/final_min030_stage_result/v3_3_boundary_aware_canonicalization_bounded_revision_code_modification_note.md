# LightRAG v3.3-H Bounded Revision Code Modification Note

## 1. Scope

This note documents the v3.3-H bounded revision code implementation for `sentence_level_boundary_context_rewrite_gate`.

This step is code implementation plus implementation note only. It is not an experiment run, not a dry-run, not an API run, not a 3-run stability analysis, not manual scoring, and not a full hold/frozen30/baseline comparison.

## 2. Modified files

Modified files:

- `run_evidence_constrained_path_tests_v3.py`
- `results_v3/final_min030_stage_result/v3_3_boundary_aware_canonicalization_bounded_revision_code_modification_note.md`

No TSV, knowledge graph, reasoning path, source/topic tag, historical v3.1/v3.2 output, retrieval data, or rerank data file was modified.

## 3. Functions added/changed

Added:

- `V33SentenceRewriteAssessment`
- `v3_3_p0_p1_risk_terms(...)`
- `classify_v3_3_sentence_hard_stop_reason(...)`
- `classify_v3_3_sentence_boundary_rewrite_eligibility(...)`
- `build_v3_3_sentence_rewrite_assessments(...)`
- `summarize_v3_3_sentence_rewrite_assessments(...)`

Changed:

- `V33BoundaryCanonicalizationAudit`
- `detect_v3_3_boundary_hard_stop_reason(...)`
- `classify_v3_3_boundary_canonicalization_eligibility(...)`
- `apply_v3_3_boundary_replacements_to_sentence(...)`
- `apply_v3_3_boundary_canonical_rewrite(...)`
- v3.3 canonicalization branch inside `run_records(...)`
- v3.3 audit serialization inside `write_results(...)`

## 4. Eligibility ordering changes

The v3.3 eligibility order now follows the bounded revision plan:

1. Global evidence-control hard-stops first.
2. Split answer into sentences.
3. Parse P0/P1 risk terms from existing semantic-risk outputs.
4. Classify risky sentences as safely rewritable boundary context, sentence-level hard-stop, or uncertain.
5. Attempt rewrite only when P0/P1 risk sentences are safely rewritable.
6. Keep final acceptance dependent on strict re-gating.

This removes the prior whole-answer action hard-stop blockage that prevented all sentence-level rewrite opportunities.

## 5. Sentence-level hard-stop design

Global hard-stops remain whole-answer level for:

- invalid evidence IDs
- evidence-ID hallucination
- blocked IDs present in prompt
- missing primary evidence
- internal prompt/system leakage
- malformed evidence ID text

Action-related hard-stops are now assessed at sentence level:

- mixed concession positive action
- clear positive action recommendation
- direct positive operation marker
- dosage / ratio / threshold
- equipment start-stop
- automatic control
- production workflow / ordered procedure

Unsafe sentence-level hard-stops are not rewritten.

## 6. Sentence-level rewrite design

The bounded rewrite now applies only to sentences that:

- contain v3.3 boundary rewrite terms; and
- have negative, prohibition, unsupported, missing-edge, or evidence-boundary context; and
- do not trigger sentence-level hard-stop.

The rewrite still uses category-level replacements only. It preserves sentence order, paragraph delimiters, punctuation delimiters, and evidence IDs. It does not add, remove, fabricate, or renumber evidence IDs.

## 7. Audit fields added/changed

Existing v3.3 audit fields were preserved.

Added explicit sentence-level audit fields:

- `v3_3_sentence_level_assessment_enabled`
- `v3_3_risky_sentences_count`
- `v3_3_rewritable_boundary_sentence_count`
- `v3_3_sentence_hard_stop_count`
- `v3_3_sentence_hard_stop_reasons`
- `v3_3_sentence_rewrite_rules_applied`
- `v3_3_unresolved_risk_after_sentence_rewrite`

These fields are serialized when v3.3 canonicalization or v3.3 audit output is enabled.

## 8. Backward compatibility statement

The v3.3 bounded revision remains behind the existing v3.3 flags:

- `--v3-3-boundary-aware-canonicalization`
- `--v3-3-boundary-canonicalization-audit`

With v3.3 flags disabled, existing v3.1/v3.2 behavior should remain unchanged except for already-existing help text from earlier v3.3 work.

## 9. Detector relaxation check

Detector relaxation: no.

The implementation does not modify detector severity, does not remove P0/P1 patterns, does not downgrade P0/P1 to P2, and does not treat real action advice as warning. Existing semantic-risk detection and `v3_2_semantic_fail_count(...)` remain the acceptance authority after rewrite.

## 10. Sample hard-code check

Sample-specific hard-code added: no.

No new branch keyed by `QV3_006`, `QV3_019`, `P30_NEW_05`, or other hold7 sample IDs was added. The new logic is category-level and sentence-level.

## 11. Retrieval/rerank modification check

Retrieval/rerank modified: no.

The implementation does not change retrieval, rerank, top-k, `min_rerank_score`, allowed-ID construction, blocked-ID construction, source/topic tags, triples, or reasoning paths.

## 12. Experiment execution check

Experiment execution: no.

No runner execution, dry-run, API run, 3-run, manual scoring, full hold, frozen30, or baseline comparison was performed. A syntax-only AST parse was performed after editing; it did not import or run the runner and did not create experiment outputs.

## 13. Readiness decision

readiness_decision: ready_for_static_inspection_only

## Machine-readable summary

code_modified: yes
modified_files: run_evidence_constrained_path_tests_v3.py; results_v3/final_min030_stage_result/v3_3_boundary_aware_canonicalization_bounded_revision_code_modification_note.md
experiment_run: no
dry_run: no
api_run: no
manual_scoring: no
knowledge_modified: no
tsv_modified: no
detector_relaxed: no
sample_hardcode: no
retrieval_rerank_modified: no
readiness_decision: ready_for_static_inspection_only
