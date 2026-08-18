# RC3 existing RC2 fresh-artifact bounded replay plan

## 1. Stage

Stage: `RC3_existing_RC2_fresh_artifact_bounded_replay_plan_only`.

This is a design-only plan. It authorizes neither a replay implementation nor execution.

## 2. Objective

Design one future, no-provider, no-retrieval, no-generation replay against the immutable RC2 fresh hold7 artifact. The future harness must evaluate the exact same persisted provider raw answers twice:

1. with the explicit RC2 occurrence-polarity literal, to reproduce the recorded RC2 baseline; then
2. with the explicit RC3 occurrence-polarity literal, as a counterfactual occurrence-polarity replay.

The comparison is limited to versioned occurrence-polarity/audit/action-blocker effects. It must prove all other controller surfaces unchanged.

## 3. Immutable artifact identity

| Item | Frozen value |
| --- | --- |
| Artifact | `results_v3/min_exec_v1/rc2_tagged_hold7_API_observation_56b6f9d3_01/final_method_hold7_api_output.md` |
| SHA256 | `439353b81560c3a61d140b1f727c1c403004ed5b3d38f37cf90ae9c6609d41c3` |
| Bytes | `972522` |
| RC2 commit/tag target | `56b6f9d3868a1d7cc178ea920f69e8ac7f595478` / `aquaculture-final-method-v1.0.0-rc2` |
| Generation protocol hash | `4ae2a15b26a81aa618325996330d892ff34e61c6084c1072b065bfec325bf8a5` |
| Model observation | `Qwen/Qwen2.5-14B-Instruct`; provider determinism not guaranteed |

The fixed sample order is:

1. `P30_NEW_01`
2. `QV3_006`
3. `P30_NEW_04`
4. `QV3_013`
5. `P30_NEW_03`
6. `QV3_019`
7. `P30_NEW_05`

The immutable artifact is not an output target. A future harness may read it but must not rewrite, canonicalize, append, or otherwise alter it.

## 4. Allowed input surfaces

The future replay must parse each `## <sample_id>` section independently. It must not use a top-level headline in place of per-sample inputs.

The observed, persisted sample surfaces are:

| Surface | Exact artifact section/field | Future use |
| --- | --- | --- |
| Provider output | `#### method_raw_answer` | Sole answer input for both routes; byte/text equality must be retained. |
| Frozen alias/evidence surface | `#### alias_map`, `### allowed IDs`, `#### alias_surface_scan_json`, Citation Constraint v1 fields | Rehydrate the citation alias map and citation validation input without retrieval. |
| Frozen scope scalar fields | controller lines `allowed_aliases`, `primary_aliases`, `partial_support`, `needs_review`, `frozen_missing_edges`, `scope_frozen` | Cross-check rehydrated scope identity. |
| Typed obligations | `#### typed_support_expectations_json` | Rehydrate `SupportStateExpectation` and `MissingEdgeExpectation` solely from persisted values. |
| Relation authority | `#### relation_licenses_json` | Rehydrate frozen relation licenses solely from persisted values. |
| RC2 ClaimUnit baseline | `#### claim_units_before_after_json` | Compare raw ClaimUnit split/material/role/taint output. |
| Typed, scope, and relation baselines | `#### typed_support_before_after_json`, `#### relation_scope_before_after_json` | Compare non-polarity outputs before/after. |
| Boundary/polarity baseline | `#### boundary_risks_before_after_json` | Compare occurrence records, hard categories, and RC3 audit delta. |
| Controller baseline | `#### rc2_acceptance_contract_json` plus controller summary lines | Compare attachment, selected provenance, final blockers, final decision, and automatic-control emission. |
| Recorded answer variants | `method_selected_answer`, `method_rewritten_answer`, `canonical_answer`, `final_answer`, `raw_alias_answer` | Identity/audit checks only; no rewrite or candidate selection is authorized. |

The artifact review confirms 8 required JSON audit families per sample and 56/56 parseable blocks: alias surface scan, typed-support expectations, relation licenses, ClaimUnits, typed support before/after, relation scope before/after, boundary risks before/after, and RC2 acceptance contract.

The future parser must treat those JSON blocks as the authority for frozen expectations/licenses/audit comparisons. Human-readable retrieved-triple/path text may only cross-check parser identity; it must not be used to query current knowledge, reconstruct retrieval, or introduce new evidence.

## 5. Future artifact identity gate

Before any future replay computation, the harness must verify all of the following in order:

1. exact artifact path, SHA256, and byte count above;
2. exactly seven sample headings, each once and only in the fixed order;
3. each `rc1_generation_audit_json` has `provider_attempt_count=1`, application regeneration 0, citation retry 0, SDK retry 0, wrapper/network retry 0, cache read/write false, and the fixed sample order;
4. top-level protocol metadata retains concurrency 1 and the frozen protocol hash;
5. all 56 required JSON blocks parse exactly once per expected section; no duplicate, missing, or trailing sample section is accepted;
6. every recorded `selected_answer_provenance` is raw, for 7/7 samples;
7. each `method_raw_answer` exists uniquely and is nonempty.

Any failure is an identity/parse failure. The future process must stop before RC2 baseline replay and must not attempt RC3.

## 6. Replay architecture

The future harness must be self-contained, read-only, and operate in memory:

```text
immutable artifact
  -> identity gate and per-sample parser
  -> frozen-input rehydration
  -> explicit RC2 baseline replay
  -> exact baseline comparison gate
  -> explicit RC3 counterfactual replay
  -> allowed-delta comparator
  -> report only
```

There is no provider client, model wrapper, retrieval call, dotenv load, prompt build, answer regeneration, canonicalization mutation, attachment-policy change, or write to the immutable artifact in this architecture.

For each sample, both routes receive the same in-memory tuple:

```text
(method_raw_answer,
 frozen alias map/evidence IDs/alias scan,
 frozen EvidenceScopeSnapshot from persisted relation licenses and typed expectations,
 persisted primary/partial/review/missing flags,
 persisted citation validator inputs)
```

The replay must keep `acceptance_contract_version=final_method_rc2_acceptance_contract_v1` for both routes. Only the explicit occurrence-polarity literal changes:

| Route | Occurrence polarity literal |
| --- | --- |
| Baseline | `rc2_occurrence_polarity_v1` |
| Counterfactual | `rc3_occurrence_polarity_v1` |

No inferred or ambient version selection is permitted.

## 7. RC2 baseline reproduction gate

The RC2 route runs first. It must reproduce the artifact's recorded RC2 decision from the same frozen raw answer and rehydrated frozen inputs before any RC3 run begins.

Required RC2 equivalence comparisons, per sample:

- raw answer hash/text and citation scan/status/failure reasons;
- structured contract fields and trace order audit;
- ClaimUnit text/order/field/role/material/material class/taint;
- active authority and effective scope snapshots;
- typed support, omitted expectations, untyped disclosures, and stable non-action blocker codes;
- relation scope, promotion/drift/composition results;
- attachment eligibility/attempted/applied, candidate trace/body, and selected-answer provenance;
- raw/selected answer identity and final decision/final blocker list;
- automatic-control raw surface count and `automatic_control_decision_emitted`.

The baseline may compare serialized JSON after deterministic normalization of ordering only where the original controller schema declares ordering non-semantic. It may not use fuzzy text equivalence, current knowledge source data, or a sample-ID exception.

If the RC2 route cannot reproduce any recorded RC2 baseline item, the future harness must stop with `rc2_baseline_reproduction_mismatch` and must not enter RC3.

## 8. RC3 counterfactual route

Only after all seven RC2 baseline samples reproduce does the future harness run the RC3 route on the identical frozen inputs.

The RC3 route must record:

- resolved occurrence-polarity version;
- each action occurrence's category, literal, field, ClaimUnit id, spans, polarity, hard state, and reason;
- `coordinated_missing_edge_continuation` activation/refusal audits, including predicate/connector/literal/sentence spans and reason;
- the final action/boundary blocker set;
- an exact comparison record against its same-sample RC2 baseline.

The future route must not preselect P30_NEW_03, synthesize an answer, attach aliases, or alter evidence scope. P30_NEW_03 is inspected through the same general artifact loop as the other six samples.

## 9. Allowed and forbidden deltas

RC3 versus its reproduced RC2 baseline may differ only in:

1. `occurrence_polarity_contract_version` / classifier version;
2. RC3 `coordinated_missing_edge_continuation` activation/refusal audit family;
3. action-occurrence polarity, hard state, reason, action risk category, and action-derived boundary blocker(s) directly caused by item 2.

All of these must be occurrence-level explainable by the explicit RC3 contract; an unexplained action delta is a stop condition.

The following must be byte/equality-equivalent or semantically identical under a predeclared deterministic normalizer:

- raw answer, selected raw answer, citation surfaces, alias map, citation status, and trace order;
- structure and ClaimUnits except the additive RC3 polarity audit identity;
- typed support, effective scope, active obligations, primary/non-primary authority, and missing-edge obligations;
- relation licenses, promotion/drift/composition findings, and primary/adjacent/conflict guards;
- attachment eligibility, attempted/applied state, candidate construction, selected provenance, and canonicalization state;
- evidence-hallucination result and raw automatic-control surface;
- `automatic_control_decision_emitted`, which must remain `false` for all seven;
- every non-action final blocker.

Final acceptance is not an allowed primary delta. If a final decision changes only after all non-action blockers are equality-proven and the only removed blocker is an allowed action blocker, the harness may record the decision mechanically; it must not label it a provider pass.

## 10. Per-sample expected invariants

| Sample | Required RC3 replay invariant |
| --- | --- |
| `P30_NEW_01` | Independent primary missing-edge and untyped-disclosure blockers remain. Any local review/action polarity observation cannot remove them. |
| `QV3_006` | Independent typed/untyped-disclosure blockers remain; no broad negative-boundary exemption is permitted. |
| `P30_NEW_04` | Water-quality detection and feeding-load control remain genuine hard management action; primary missing-edge protection remains. |
| `QV3_013` | Missing-edge, promotion, adjacent drift, unlicensed composition, and genuine management-action blockers remain. |
| `P30_NEW_03` | Only its coordinated `missing_edges` occurrence may be re-evaluated. Citation, structure, typed, scope, relation, attachment, provenance, and automatic-control state must remain equal. Final acceptance is not predeclared. |
| `QV3_019` | Filtration maintenance action remains hard; citation hard failure and typed/relation blockers remain. |
| `P30_NEW_05` | Primary substitution, conflict/adjacent, trace, structure, typed/relation, and genuine residual-feed-check action guards remain. |

## 11. Stop conditions

The future implementation/replay must immediately stop if any of these occurs:

- artifact path/hash/byte/sample-order/audit-completeness identity failure;
- ambiguous or missing `method_raw_answer`, alias surface, scope input, typed expectation, or relation-license parse;
- any need for provider, retrieval, prompt construction, current knowledge data, answer generation/rewrite/canonicalization, or artifact mutation;
- RC2 baseline reproduction mismatch;
- unknown/implicit polarity version, fuzzy parsing, sample-ID semantics, or fixed-sentence exception;
- an RC3 delta outside the allowed action-polarity/audit set;
- loss of any listed independent protected blocker or any non-action blocker;
- attachment eligibility/application or selected provenance changes;
- `automatic_control_decision_emitted=true` for any sample;
- any attempt to interpret counterfactual output as stability, causality, or a fresh provider observation.

## 12. Proposed future harness/output

Only after separate implementation authorization, create:

- `results_v3/min_exec_v1/validate_RC3_existing_RC2_fresh_artifact_replay.py`
- `results_v3/min_exec_v1/min_exec_v1_RC3_existing_RC2_fresh_artifact_replay_result.md`

The harness should import existing controller/runner/taxonomy authority only; it must add no parallel detector or data fetcher. It should emit a new result report only after both routes finish all required gates. The report must include artifact identity, per-sample RC2 reproduction, RC2-to-RC3 delta table, protected-invariant comparison, first mismatch if any, and an explicit no-provider/no-retrieval/no-generation operation record.

## 13. Result-interpretation boundary

The future replay compares two controller classifications of the same immutable provider raw answers. It is not a second provider observation and does not establish model stability, causal improvement, or a hold7 provider pass.

If and only if the future RC3 replay mechanically yields an accepted decision for P30_NEW_03, the permitted wording is:

```text
accepted_under_counterfactual_RC3_replay_of_immutable_RC2_provider_output
```

Forbidden wording includes `RC3 provider pass`, `hold7 pass`, and `stability improvement`.

## 14. Readiness decision

`ready_for_bounded_RC3_existing_RC2_fresh_artifact_replay_implementation_only`

Static inspection found a bounded, frozen-input route: the artifact persistently contains the raw-answer, alias, scope, typed-expectation, relation-license, and RC2 audit surfaces required for an RC2-first baseline gate and RC3 counterfactual comparison. The planned route requires no API, retrieval, data change, or answer regeneration.
