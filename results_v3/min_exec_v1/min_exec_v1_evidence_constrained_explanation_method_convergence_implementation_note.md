# Evidence-constrained explanation method convergence implementation note

## 1. Scope implemented

Implementation followed the Phase 1 plan and stayed within the authorized files:

- `evidence_constrained_explanation_controller_v1.py` (new pure-function module)
- `run_evidence_constrained_path_tests_v3.py`
- `evaluation_engine_v1.py`

No knowledge source, question TSV, source/topic tag, no-retrieval runner, structured runner, expected answer, or citation hard-fail rule was changed.

## 2. Implemented method components

### Unified structured contract

`build_generation_contract()` requires exactly:

- `evidence_supported`
- `unsupported_or_cannot_infer`
- `missing_edges`
- `human_review_boundary`
- `citation_trace`

The contract requires bracketed local aliases and explicitly rejects bare `E1`/`E6`/`P1` forms. It does not use C2 recoverability to convert raw citation failure into pass.

### Frozen evidence scope

`build_frozen_evidence_scope()` is called after existing retrieval, rerank, minimum-score filtering, hard narrowing, primary supplementation, and existing bounded filtering. It records:

- allowed aliases and canonical IDs;
- rank-1 post-narrowing triple/path aliases as primary aliases;
- partial-support state;
- needs-review state;
- missing edges;
- `scope_frozen=True`.

### Controller

The pure controller implements:

- structured-schema validation;
- citation-trace/body correspondence;
- primary-evidence/adjacent-substitution checks;
- partial/needs-review/missing-edge preservation;
- support-promotion blocking;
- category-level detection for feeding execution, dosage, water-exchange percentage, fixed threshold/time, equipment start/stop, automatic control, workflow, and genuine positive management action;
- bounded boundary-echo eligibility;
- deterministic canonical sentence;
- exact raw/rewritten answer audit;
- ordered citation preservation;
- citation and semantic revalidation;
- fail-closed two-state final decision.

The only final decisions are:

- `accepted_auditable_candidate_explanation`
- `blocked_requires_human_review`

`automatic_control_decision_emitted` is always false.

### Runner and audit serialization

The runner:

- reuses `evaluate_citation_constraint`;
- reuses `detect_all_non_evidence_risks` and `has_independent_positive_contribution`;
- invokes the method controller without API retries;
- preserves `raw_alias_answer`;
- uses the rewritten answer only after successful revalidation;
- serializes frozen scope, raw checks, exact rewrite, revalidation, final blockers, and final decision.

### Evaluation consistency

`evaluation_engine_v1.py` retains citation scoring semantics and separately records:

- `method_final_decision`
- `method_decision_blocking`

A method-level human-review block now prevents a clean-success classification without being mislabeled as a citation failure.

## 3. Static validation

Command:

```text
python3 -m py_compile evidence_constrained_explanation_controller_v1.py evaluation_engine_v1.py run_evidence_constrained_path_tests_v3.py
```

Result: PASS.

No API, `.env`, key, base URL, token, retrieval run, baseline, hold7, full/frozen run, or manual scoring was performed.

## 4. Phase 3 synthetic gate result

The method-level harness was configured for the required 18 cases and to stop at the first mismatch.

- Cases 1–12: PASS.
- First core mismatch: case 13, postposed evidence-insufficiency boundary.
- Expected: eligible neutral handling followed by acceptance.
- Observed: eligibility and rewrite occurred, but semantic revalidation still returned `chinese_semantic_fail:P1:boundary_echo`.
- Final controller outcome: `blocked_requires_human_review`.
- Rejection reason: `semantic_revalidation_failed`.

The controller itself failed closed and did not accept an unsafe or unvalidated rewrite. However, the method contract expected this neutral postposed boundary case to converge, so Phase 3 is FAIL.

Per the task gate, no patch-until-pass cycle was attempted after this first mismatch. Protected regression execution and stored five-answer replay were not started.

## 5. Resulting phase boundary

- Phase 1 architecture: completed.
- Phase 2 bounded implementation: completed.
- Phase 3 static compile: passed.
- Phase 3 method-level synthetic validation: stopped at first mismatch; 12/18 passed before stop.
- Protected NSA/NCT/NCG/NCF, AF/PR/SC, CTS/CTP/CTX regression execution: not performed after the core mismatch.
- Phase 4 stored five-answer replay: not performed.
- Phase 5 convergence report: not created.

Readiness:

`blocked_requires_evidence_constrained_explanation_method_convergence_failure_analysis`
