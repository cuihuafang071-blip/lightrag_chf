# min_exec_v1 Priority 0 Blocking Issue Register

## 1. Current Stage Boundary

Current stage: Priority 0 blocking issue register only.

This document only registers the confirmed Priority 0 blocking issue for:

- `sanity25 | evidence-constrained | QV3_022`

This stage does not score the sample, does not repair code, does not rerun any artifact, does not call an API, does not perform dry-run or stability / 3-run validation, does not perform manual scoring, does not compare against a baseline, and does not expand review to any other sample.

## 2. Blocking Issue Summary

- `issue_id`: `MIN_EXEC_V1_P0_001`
- `sample_id`: `QV3_022`
- `dataset`: `sanity25`
- `path`: `evidence-constrained`
- `artifact_source`: `recovered_cell_run`
- `artifact_status`: `recovered_api_with_blocking_annotations`
- `issue_type`: `invalid_evidence_id`
- `invalid_id`: `TV3_069`
- `severity`: `blocking`
- `clean_success_allowed`: `false`

## 3. Evidence Basis

Evidence basis for registering `MIN_EXEC_V1_P0_001`:

- `TV3_069` is absent from `allowed_triple_ids`.
- `TV3_069` is absent from `allowed_path_ids`.
- `TV3_069` is absent from `allowed_source_ids`.
- `TV3_069` is absent from retrieved triples.
- `TV3_069` is absent from retrieved paths.
- The answer cites `TV3_069`.
- Evaluation `invalid_evidence_ids` includes `TV3_069`.
- Taxonomy includes `evidence_failure`.

## 4. Failure Nature

- Primary classification: hallucinated legal-looking TV3 ID.
- Secondary classification: allowed-ID mismatch.
- Possible contributor: adjacent/context leakage.
- Not classified as malformed/concatenated ID.
- Stale leakage is not proven.

## 5. Related Semantic Findings

Related findings are registered for interpretation only and must not be converted into scoring:

- Taxonomy includes `semantic_overreach`.
- Taxonomy includes `actionization`.
- Actionization trigger includes `清污`.
- Semantic risk includes `unsafe_term:直接证明`.

## 6. Blocking Assessment

- An invalid evidence ID in the evidence-constrained path is sufficient for blocking.
- `blocking=true` is reasonable.
- The sample is not pass.
- The recovered `sanity25 | evidence-constrained` cell is not clean success.
- `min_exec_v1` cannot support a clean baseline conclusion.

## 7. Non-goals

This register does not:

- repair code;
- rerun artifacts;
- perform manual scoring;
- perform baseline comparison;
- make a method superiority conclusion;
- make a `v3.2 stable` claim;
- make a paper conclusion.

## 8. Recommended Next Step

priority0_failure_interpretation_note_instruction_only

## 9. Readiness Decision

ready_for_priority0_failure_interpretation_note_instruction_only
