# LightRAG v3.3-C boundary-aware canonicalization code modification note

## Scope

This note records the minimal v3.3-C code implementation for boundary-aware canonicalization. It is not an experiment report, not a dry-run report, not an API run report, and not manual scoring.

## Modified files

- `run_evidence_constrained_path_tests_v3.py`
- `results_v3/final_min030_stage_result/v3_3_boundary_aware_canonicalization_code_modification_note.md`

## Functions and structures added or changed

Added:

- `V33BoundaryCanonicalizationAudit`
- `V33_BOUNDARY_REWRITE_REPLACEMENTS`
- `V33_BOUNDARY_REWRITE_TERMS`
- `V33_HARD_STOP_PATTERNS`
- `V33_BOUNDARY_CONTEXT_TERMS`
- `split_answer_sentences`
- `detect_v3_3_boundary_hard_stop_reason`
- `sentence_has_v3_3_boundary_rewrite_term`
- `sentence_has_v3_3_boundary_context`
- `sentence_has_v3_3_action_framing_drift`
- `classify_v3_3_boundary_canonicalization_eligibility`
- `apply_v3_3_boundary_replacements_to_sentence`
- `apply_v3_3_boundary_canonical_rewrite`
- `build_empty_v3_3_boundary_canonicalization_audit`

Changed:

- `EvidenceQuestionResult`: added v3.3 audit storage.
- `parse_args`: added default-off v3.3 CLI flags.
- `run_records`: added post-generation v3.3 canonicalization and re-gating branch.
- `write_results`: added conditional v3.3 metadata and audit serialization.
- `async_main`: threaded v3.3 flags through runner and writer.

## CLI flags added

- `--v3-3-boundary-aware-canonicalization`
- `--v3-3-boundary-canonicalization-audit`

Both flags default to off. Without these flags, existing v3.1/v3.2 execution behavior is intended to remain unchanged except for `--help` text.

## Implementation summary

The v3.3 branch runs only after an initial answer has been generated and after the existing evidence-ID, semantic-risk, primary-evidence, adjacent-evidence, and gate-status checks have been computed.

The rewrite eligibility logic hard-stops on invalid evidence IDs, hallucinated evidence IDs, missing primary evidence, blocked prompt IDs, direct dosage/ratio/threshold/equipment start-stop/automatic control, clear positive action recommendation, production workflow instruction, internal prompt/system leakage, and uncertain eligibility.

The rewrite rules are category-level only. They normalize feeding recovery, immediate recovery, normal feeding, equipment control, dosage wording, water exchange ratio wording, maintenance recovery, automatic control, production workflow wording, and feeding-load adjustment wording into evidence-boundary expressions. They do not add, remove, fabricate, or renumber evidence IDs.

After rewrite, the runner reuses existing evidence-ID extraction/checking, semantic-risk detection, primary-evidence check, adjacent-evidence check, and gate-status logic. The rewritten answer is accepted only when evidence-control does not regress and P0/P1 semantic fail count becomes zero; otherwise, the original answer is retained and the rejection reason is recorded.

## Static check

- `python3 -m py_compile run_evidence_constrained_path_tests_v3.py` passed.
- No experiment command was run.
- No runner dry-run was run.
- No API call was made.

## Constraint status

- detector relaxation: no
- sample-specific hard-code: no new v3.3 sample-specific hard-code
- retrieval/rerank modified: no
- TSV/KG/path modified: no
- experiment/dry-run/API performed: no
- manual scoring performed: no

## Readiness decision

readiness_decision: `ready_for_static_inspection_only`

Rationale: the code implementation is limited to the allowed runner plus this note, keeps v3.3 behavior behind default-off flags, preserves detector strictness and evidence-control gates, and records before/after audit fields for static inspection.

## Machine-readable summary

code_modified: yes
modified_files: run_evidence_constrained_path_tests_v3.py; results_v3/final_min030_stage_result/v3_3_boundary_aware_canonicalization_code_modification_note.md
experiment_run: no
dry_run: no
api_run: no
manual_scoring: no
knowledge_modified: no
tsv_modified: no
detector_relaxed: no
sample_hardcode: no
readiness_decision: ready_for_static_inspection_only
