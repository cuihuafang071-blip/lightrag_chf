# RC3 version-gate plumbing and occurrence-polarity implementation note

## 1. Stage

Stage: `RC3_version_gate_plumbing_and_occurrence_polarity_bounded_implementation_only`.

This implementation was limited to explicit polarity-version routing, RC3-only occurrence classification, and RC3-only audit serialization. No program, test, import, harness, dry-run, replay, API, retrieval, model, or manual scoring operation was run.

## 2. Files inspected and modified

Inspected:

- `results_v3/min_exec_v1/min_exec_v1_RC3_explicit_contract_routing_and_version_gate_design_plan.md`
- `results_v3/min_exec_v1/min_exec_v1_RC3_occurrence_polarity_bounded_design_plan.md`
- `results_v3/min_exec_v1/min_exec_v1_RC3_occurrence_polarity_contract_implementation_note.md`
- `semantic_boundary_taxonomy.py`
- `evidence_constrained_explanation_controller_v1.py`
- `run_evidence_constrained_path_tests_v3.py`
- `evaluation_engine_v1.py` (read-only)

Modified only:

- `semantic_boundary_taxonomy.py`
- `evidence_constrained_explanation_controller_v1.py`
- `run_evidence_constrained_path_tests_v3.py`

## 3. First-mismatch precheck

Precheck result: passed by static inspection.

- The RC3 CLI compatibility check is resolved immediately after argument parsing, before sample selection, question reading, provider setup, output creation, or record processing.
- One resolved polarity literal is forwarded to the runner whole-answer RC2 risk classifier and to controller raw and candidate ClaimUnit action classification.
- RC3 scope audit is held outside the existing serialized boundary-risk and occurrence dataclasses. It is emitted only in an RC3-only audit family, so RC1 and default/explicit RC2 serialized keys remain unchanged.

## 4. Exact constants and CLI flag

Added immutable taxonomy constants:

```text
RC2_OCCURRENCE_POLARITY_CONTRACT_VERSION = "rc2_occurrence_polarity_v1"
RC3_OCCURRENCE_POLARITY_CONTRACT_VERSION = "rc3_occurrence_polarity_v1"
```

Added runner CLI flag:

```text
--final-method-rc3-occurrence-polarity-contract
```

No environment variable, global mutable state, sample ID, or answer-text inference selects the version.

## 5. Version resolution table

| Route | Supplied polarity literal | Resolved result |
| --- | --- | --- |
| RC1/default | none | no polarity route; existing RC1 behavior |
| RC1/default | any literal | `ValueError` |
| RC2 omitted | none | frozen `rc2_occurrence_polarity_v1` |
| RC2 explicit | RC2 literal | frozen RC2 route |
| RC2 plus RC3 CLI flag | RC3 literal | explicit RC3-only route |
| RC3 CLI flag without RC2 acceptance flag | n/a | `ValueError` before record processing |
| unknown, empty, or incompatible literal | supplied value | `ValueError`; no fallback |

The controller independently validates the same RC1/RC2 compatibility matrix. This prevents a direct caller from bypassing runner preflight.

## 6. Taxonomy contract implementation

`classify_action_occurrences` now accepts the explicit `occurrence_polarity_contract_version` argument and rejects an unsupported literal. The existing RC2 branch keeps its previous order, categories, reasons, and behavior when the resolved literal is RC2.

Only the RC3 literal evaluates the internal `coordinated_missing_edge_continuation` helper. That helper is deliberately conservative:

- exact field `missing_edges` only;
- existing action literal category limited to concrete feeding execution;
- existing authoritative absence markers in the immediately preceding same-sentence clause;
- a comma-bounded, recognized `以及`/`和`/`或`/`并` continuation;
- preceding and continuation clauses must both end as missing-evidence/association objects;
- the continuation must be an association object containing the literal, not a standalone action assertion;
- punctuation, cross-sentence scope, contrast/concession, recommendation/obligation, management, new-agent, or additional independent action-literal conditions refuse activation.

The helper returns a structured audit for both activation and refusal. It does not remove an occurrence, rewrite raw text, change citation trace, or alter provenance.

## 7. Controller propagation

The public `assess_boundary_risks_rc2` surface remains frozen and uses the RC2 literal. A new private version-aware assessment helper forwards the literal to every ClaimUnit action classification and returns existing boundary risks plus separate RC3 scope audits.

The RC2 controller path resolves only RC2 or RC3 literals, passes the same resolved literal to raw and candidate revalidation, and records RC3 scope audit only when the selected literal is RC3. No change was made to blocker aggregation, typed/citation/relation/scope validation, attachment whitelist, candidate selection, final acceptance, or automatic-control emission.

## 8. Runner propagation and preflight

The runner resolves the flag before record processing. `run_records` independently validates direct-call inputs, then passes the same resolved literal to:

1. `detect_all_non_evidence_risks_rc2` for whole-answer risk filtering; and
2. `run_evidence_constrained_controller`, whose raw/candidate ClaimUnit classifier calls receive that literal.

The RC3 flag requires the existing RC2 acceptance flag. Runner retrieval, prompt construction, generation, retry, cache, output selection, model selection, and execution count were not changed.

## 9. RC1/RC2 serialization compatibility

RC1 output remains on its existing legacy route. Default RC2 and explicit RC2 continue to serialize their existing audit families and keys, including the unchanged value `rc2_occurrence_polarity_v1` for `polarity_classifier_version`.

No new field was added to the already serialized `DecisionOccurrenceAudit` or `BoundaryRiskAssessment` payloads. The internal RC3 audit fields on the controller decision are not rendered in RC1/default RC2 payloads. The runner appends a new `rc3_occurrence_polarity_contract_json` family and a human-readable polarity-contract line only when the final classifier identity is the explicit RC3 literal.

## 10. RC3 audit additions

The RC3-only audit contains:

- field and ClaimUnit identity;
- category and literal;
- predicate span;
- connector span;
- literal span;
- sentence span;
- `activated` boolean; and
- activation/refusal reason.

The existing action occurrence audit remains present with schema/classifier identity `rc3_occurrence_polarity_v1` on the explicit RC3 route. The RC3 audit is additive and does not alter trace, binding, selected-answer provenance, or existing RC2 serialization.

## 11. Protected blocker invariants

- P30_NEW_04 genuine water-quality/feeding-load management action remains hard.
- QV3_013 independent missing-edge, promotion, adjacent-drift, unlicensed-composition, and genuine action blockers remain outside the RC3 activation shape.
- QV3_019 genuine filtration adjustment/check action and independent citation/typed/relation blockers remain hard/active.
- P30_NEW_05 primary-substitution, trace, adjacent/conflict, and genuine-action guards remain unchanged.
- P30_NEW_01 and QV3_006 retain independent typed, missing-edge, or disclosure blockers.
- Citation, structure, typed provenance, relation, scope, attachment, acceptance, hallucination, and automatic-control policies were not modified.
- P30_NEW_03 is not declared pass or accepted.

## 12. Static inspection findings

- All supported polarity literals are fixed constants in taxonomy and unknown values fail closed.
- The runner preflight appears before record processing and the controller independently rejects incompatible direct-call versions.
- Raw and candidate controller revalidation call the same private version-aware boundary assessment with the same resolved literal.
- The runner whole-answer RC2 classifier receives that same literal; because it has no `missing_edges` field context, the RC3 field-specific activation cannot occur there.
- The RC3 helper uses the existing action patterns, missing/negative marker authority, and semantic-clause segmentation; it adds no parallel classifier and no sample-specific rule.
- Existing serialized RC1/default RC2 audit payload construction has no new key path; the new payload is conditional on explicit RC3 identity.

## 13. Unexecuted validation obligations

No validation was executed. A separately authorized static/validation stage must cover:

- RC1 omission/default behavior and serialized payload preservation;
- default RC2 and explicit RC2 equivalence;
- RC3 explicit routing and audit identity;
- unknown/incompatible version failure;
- runner/controller raw/candidate propagation consistency;
- OP01--OP14 polarity matrix;
- protected P30_NEW_04, QV3_013, QV3_019, and P30_NEW_05 hard-block regression; and
- P30_NEW_01/QV3_006 independent-blocker regression.

No API or provider observation is part of those obligations.

## 14. First mismatch

None found during the required static implementation precheck or post-edit textual inspection.

## 15. Readiness decision

`ready_for_RC3_version_gate_and_occurrence_polarity_static_inspection_only`

This readiness authorizes only a future static inspection stage. It does not claim the implementation is validated, does not authorize a harness/API/replay/dry-run, and does not alter RC1/RC2 frozen identity.
