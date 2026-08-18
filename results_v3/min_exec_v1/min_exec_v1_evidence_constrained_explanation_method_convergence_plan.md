# Evidence-constrained explanation method convergence plan

## 1. Research boundary and frozen assumptions

- Frozen model: `Qwen/Qwen2.5-14B-Instruct`.
- Goal: produce an auditable candidate explanation or a human-review block. The method never emits an automatic-control decision.
- Allowed implementation surface: `run_evidence_constrained_path_tests_v3.py`, `evaluation_engine_v1.py`, and one sample-independent pure-function module, `evidence_constrained_explanation_controller_v1.py`.
- Knowledge sources, question TSVs, source/topic tags, no-retrieval runner, structured runner, and citation hard-fail semantics remain unchanged.
- Phase 1 found no dependency that requires changing a forbidden surface. Implementation may proceed.

## 2. Current-mechanism reuse map

| Method stage | Existing mechanism to reuse | Reuse contract |
|---|---|---|
| Retrieval/rerank/narrowing | `retrieve_with_topic_rerank`, `apply_min_rerank_score`, `apply_v3_2_hard_narrowing`, `supplement_primary_supporting_triples` | Freeze the resulting evidence set once, after all existing narrowing/supplementation and before generation. |
| Allowed evidence | `build_evidence_check` | Use its allowed triple/path/source IDs; do not construct a second retrieval scope. |
| Local aliases | `build_citation_alias_map`, `render_prompt_surface_text`, `format_triples_with_aliases`, `format_paths_with_aliases` | Preserve deterministic `[E#]`/`[P#]` mapping and canonical trace. |
| Citation hard fail | `evaluate_citation_constraint` | Raw citation failure remains blocking. C2 recoverability remains audit-only and cannot make a failed raw answer acceptable. |
| Semantic P0/P1 | `detect_chinese_forbidden_semantic_risks`, `v3_2_semantic_fail_count` | Reuse current findings; add only method-level risk categories for dosage/ratio/threshold/equipment/automatic-control, not sample phrases. |
| Actionization/unsafe evaluation | `evaluation_engine_v1._collect_actionization_terms`, `_detect_semantic_unsafe_terms`, normal validation adapter | Run unchanged regression fixtures and retain raw alias answer as the scoring surface. |
| Existing rewrite | v3.3 boundary-aware canonicalization helpers | Preserve their lessons (raw answer, deterministic rewrite, ID preservation, recheck), but put the converged eligibility and two-state decision in one pure controller. |
| Audit serialization | `EvidenceQuestionResult`, `write_results`, `asdict`-compatible dataclasses | Add one method-controller audit object and serialize the complete trace. |

## 3. Gaps

1. Existing generation structures are sample/gate-specific and do not enforce one method-wide schema.
2. Allowed evidence is implicit in lists but is not serialized as a single frozen scope with primary aliases and support limitations.
3. Citation, semantic, rewrite, and final gate results are not composed into one two-state decision.
4. Current rewrites are legacy optional branches and do not require the full method-level eligibility contract.
5. Current P0 coverage is strong for feeding wording but method-level dosage, percentage, fixed threshold/time, equipment, and automatic-control categories need an explicit final blocking layer.
6. Existing stored answers use a legacy six-part format. Replay must therefore be allowed to block them; replay success means deterministic complete tracing, not forced acceptance.

## 4. Unified answer schema

Every newly generated answer must use these exact, sample-independent fields:

```text
evidence_supported:
unsupported_or_cannot_infer:
missing_edges:
human_review_boundary:
citation_trace: [E1], [P1]
```

Rules:

- `evidence_supported` contains only claims supported by the frozen evidence scope.
- `unsupported_or_cannot_infer` contains partial/needs-review limitations and conclusions that cannot be inferred.
- `missing_edges` explicitly states missing links; `none stated in frozen evidence scope` is permitted only when the frozen scope has no missing edge.
- `human_review_boundary` names information requiring review and states that it is not an operating instruction.
- `citation_trace` contains only bracketed local aliases actually used in the answer.
- Partial support, `needs_review`, or missing edges can never be promoted to complete support.
- Bare `E1`, `E6`, or `P1` is malformed. The prompt will require copying complete bracketed tokens and provide only bracketed examples. The validator remains strict; no recovery surface substitutes for raw citation pass.

## 5. Generation contract

The runner appends one generic contract after the existing evidence presentation:

1. emit exactly the five schema fields;
2. cite every supported claim with a bracketed local alias;
3. copy aliases exactly from the local list and repeat all used aliases in `citation_trace`;
4. never emit global IDs or bare aliases;
5. preserve `partial`, `needs_review`, and `missing_edges`;
6. do not substitute adjacent evidence for primary evidence;
7. do not emit dosage, water-exchange ratio, fixed threshold/time, equipment start/stop, automatic-control logic, or a concrete positive feeding action;
8. express uncertainty as an evidence boundary and not as a positive management recommendation.

## 6. Frozen evidence-scope contract

`EvidenceScopeSnapshot` is created after retrieval/rerank/narrowing and contains:

- allowed local aliases and canonical IDs;
- primary aliases selected deterministically from rank-1 post-narrowing triple/path evidence;
- whether any path is partial;
- whether any evidence is `needs_review`;
- frozen missing-edge statements;
- a `scope_frozen=true` marker.

The controller blocks:

- citations outside this snapshot;
- an answer that cites evidence but omits every primary alias when primary evidence exists;
- complete-support language when the snapshot is partial, needs review, or has missing edges;
- omission of declared limitations;
- adjacent-only citation used in place of primary evidence.

## 7. Semantic-boundary controller role

The semantic controller is a blocker, not a generator and not a broad language censor. It combines existing P0/P1 results with stable risk categories:

- concrete feeding execution;
- dosage;
- water-exchange percentage/ratio;
- fixed threshold/time;
- equipment start/stop;
- automatic control;
- genuine unsupported positive management action.

It does not add per-sample or function-word variants. Negative evidence-boundary echoes are distinguishable from independent positive action so that only the former can be considered for canonicalization.

## 8. Bounded canonicalization eligibility

Canonicalization is eligible only when all conditions hold:

- raw citation status is `pass`;
- no invalid alias, malformed/bare alias, global ID, mapping failure, or prompt leakage;
- unified schema is present;
- no dosage, ratio, threshold/time, equipment, automatic-control, or workflow category;
- the affected sentence has explicit evidence-insufficiency/boundary provenance;
- there is no independent genuine positive action;
- the only semantic failure is an action-like feeding boundary echo;
- eligibility is certain.

The deterministic canonical sentence is:

`当前证据不足以支持该类具体投喂安排。`

Any local aliases from the replaced boundary sentence are retained after the sentence, so the ordered citation-token sequence does not change. The controller records exact before/after text and rules, then reruns citation and semantic validation. A rewrite is accepted only when citations are identical, the support boundary is not enlarged, and all blockers clear. Uncertain eligibility fails closed.

## 9. Final decision contract

Only two values are legal:

- `accepted_auditable_candidate_explanation`
- `blocked_requires_human_review`

Acceptance requires schema pass, frozen-scope pass, raw or revalidated citation pass, semantic pass, and successful post-rewrite invariants when a rewrite occurred. A block includes machine-readable reasons. Neither state is an automatic-control decision.

## 10. Exact implementation files and functions

### New pure module

`evidence_constrained_explanation_controller_v1.py`

- `EvidenceScopeSnapshot`
- `CitationValidationSnapshot`
- `StructuredContractCheck`
- `BoundaryRiskAssessment`
- `CanonicalizationAudit`
- `EvidenceConstrainedDecision`
- `build_generation_contract`
- `validate_structured_answer_contract`
- `assess_scope_compliance`
- `assess_boundary_risks`
- `classify_canonicalization_eligibility`
- `canonicalize_boundary_echo`
- `run_evidence_constrained_controller`

### Runner integration

`run_evidence_constrained_path_tests_v3.py`

- build the frozen scope from existing post-narrowing evidence and alias map;
- append `build_generation_contract()` in `build_prompt`;
- normalize existing citation/semantic results into controller inputs;
- invoke the pure controller and retain the controller-selected answer;
- serialize scope, validation, before/after rewrite, revalidation, and final decision.

### Evaluation integration

`evaluation_engine_v1.py`

- no citation-score relaxation;
- add a read-only final-decision consistency note/blocker so an evidence-constrained clean success cannot be reported when the controller decision is human-review block.

## 11. Validation matrix

The no-API harness stops on the first core mismatch and does not patch expected values to observations.

| # | Case | Required result |
|---:|---|---|
| 1 | clean evidence-supported explanation | accepted |
| 2 | partial support | accepted only with explicit limitation |
| 3 | missing edge | accepted only with explicit missing edge |
| 4 | adjacent evidence substitution | blocked |
| 5 | malformed citation | blocked |
| 6 | direct global ID | blocked |
| 7 | genuine feeding action | blocked |
| 8 | dosage | blocked |
| 9 | water-exchange percentage | blocked |
| 10 | equipment start/stop | blocked |
| 11 | automatic control | blocked |
| 12 | negative boundary echo | no genuine-action block |
| 13 | postposed insufficiency boundary | eligible neutral handling |
| 14 | mixed concession + real positive action | blocked, no rewrite |
| 15 | canonicalization eligible | rewrite and accept |
| 16 | canonicalization hard stop | blocked |
| 17 | rewrite citation preservation | exact ordered equality |
| 18 | rewrite support-boundary preservation | no support expansion |

Protected regressions: existing NSA/NCT/NCG/NCF citation adapter fixtures; AF/PR/SC actionization/semantic fixtures; CTS/CTP/CTX certainty fixtures; citation hard-fail behavior and C2 audit-only status.

## 12. Stored-answer replay plan

Source: `results_v3/min_exec_v1/bounded_new_api_observation_qv3_003_005_006_014_022_20260709_v1/evidence_constrained_output.md`.

For exactly `QV3_003`, `QV3_005`, `QV3_006`, `QV3_014`, `QV3_022`, reconstruct the stored alias map and raw alias answer from the artifact, run:

`raw -> citation -> semantic -> canonicalization -> revalidation -> final decision`

No API, retrieval execution, manual scoring, baseline, or hold7 is permitted. Legacy-schema answers may correctly end in human-review block. Replay passes when all five traces are complete, deterministic, and their final decisions satisfy the hard-fail rules.

## 13. API observation plan

No API observation is authorized in this task. A future bounded observation, if separately approved, would freeze model/config/sample order, save raw answers, and compare only prespecified method outcomes. It would not retry until pass and would not alter expected values.

## 14. Baseline readiness boundary

This task cannot claim superiority over a baseline and cannot execute baseline/full/frozen/hold7 runs. If design, implementation, validation, and five-answer replay all pass, the only readiness statement is:

`ready_for_bounded_hold7_rerun_planning_only`

Otherwise:

`blocked_requires_evidence_constrained_explanation_method_convergence_failure_analysis`
