# RC3 replay boundary-derived-state delta contract revision plan

## 1. Stage

Stage: `RC3_replay_boundary_derived_state_delta_contract_revision_plan_only`.

This document plans a bounded replay-comparator contract revision only. It does not modify or execute a harness, production source, controller, taxonomy, runner, artifact, or historical result. It does not execute Python/import/py_compile/tests/replay, call an API/provider, perform retrieval/generation/dry-run, or reclassify the retained v3 result.

Planning objective: replace the causally inverted whole-object equality check that stopped at `P30_NEW_03.rc3.non_boundary` with a fail-closed dependency sequence that first validates the exact occurrence/action delta, then validates immutable attachment/provenance state and the three mechanically boundary-derived fields against that authorized delta.

## 2. V3 execution facts

The retained v3 result remains an immutable valid failed-closed observation:

- status: `failed_closed`;
- all historical, artifact, production-source, document-heading, sample-grammar, and structure identity gates passed;
- all 56 persisted JSON blocks were parsed;
- the RC2 baseline was reproduced exactly for `7/7` samples;
- RC3 started only after the RC2 completion gate;
- RC3 completed `P30_NEW_01`, `QV3_006`, `P30_NEW_04`, and `QV3_013`;
- RC3 stopped at `P30_NEW_03.rc3.non_boundary` before completing that sample's occurrence/action delta;
- `QV3_019` and `P30_NEW_05` did not execute their RC3 routes;
- provider/retrieval/generation/dry-run counts were all `0`;
- the v3 result recorded one bounded replay execution.

The only recursive value differences inside the failed `non_boundary` projection were:

| Field | RC2 expected | RC3 observed |
| --- | --- | --- |
| `attachment_plan.raw_blocker_codes` | two boundary/action-derived blocker codes | empty list |
| `selected_provenance.action_status` | `fail` | `pass` |
| `selected_provenance.zero_final_blockers` | `false` | `true` |

Static analysis classified all three as mechanical summaries of action-blocker state. That classification does not establish that their cause was allowed: the v3 comparator failed before occurrence identity, activated-audit, polarity, literal/category, protected-action, non-action-blocker, final-blocker, and decision validation completed for `P30_NEW_03`. The v3 result must not be called a pass or retroactively accepted.

## 3. Historical identities

The future v4 pre-import gate must freeze and verify these historical files exactly:

| Version | Item | Path | SHA256 | Frozen fact |
| --- | --- | --- | --- | --- |
| v1 | harness | `results_v3/min_exec_v1/validate_RC3_existing_RC2_fresh_artifact_replay.py` | `ee015cbcbc481e929259fa9cf02b4e36244d8cc99b705fb7562c4406286ed9c6` | Original comparator; result failed closed before any RC2 sample completed. |
| v1 | result | `results_v3/min_exec_v1/min_exec_v1_RC3_existing_RC2_fresh_artifact_replay_result.md` | `459074c7aaca99766378794ba91ac580d9cc73b9041a6d5b8859597f26fb9bb9` | First mismatch `P30_NEW_01.rc2_baseline.alias_surface_scan_json`, a persisted-JSON/runtime container-representation mismatch. |
| v2 | harness | `results_v3/min_exec_v1/validate_RC3_existing_RC2_fresh_artifact_replay_v2.py` | `a5776a2dabfd4b000afae4cb940b3e9e06e34ce422a4686ac22134270a2f76e8` | Added strict comparison normalization while preserving scalar equality. |
| v2 | result | `results_v3/min_exec_v1/min_exec_v1_RC3_existing_RC2_fresh_artifact_replay_result_v2.md` | `d2bc91a000f988553a059a62934a813114d208bc925bba1995f0aef1f9d74ea1` | Failed closed at `P30_NEW_01.rc2_baseline.selected_answer`; RC3 did not start. |
| v3 | harness | `results_v3/min_exec_v1/validate_RC3_existing_RC2_fresh_artifact_replay_v3.py` | `8ba07dd8f476d0154953137e5988b2312f03ae613566414e53b213bc7a94f83c` | Added the structural answer parser and per-surface progress/audit preservation; comparator still inherited the v1 RC3 delta ordering. |
| v3 | result | `results_v3/min_exec_v1/min_exec_v1_RC3_existing_RC2_fresh_artifact_replay_result_v3.md` | `29f985d63e0a653132c6fbb620ac5caa16f37bd96a507fc7be410bab2314fc96` | Failed closed at `P30_NEW_03.rc3.non_boundary` after RC2 `7/7` and four completed RC3 samples. |

The future gate must also retain the v3 execution's immutable artifact identity:

```text
path=results_v3/min_exec_v1/rc2_tagged_hold7_API_observation_56b6f9d3_01/final_method_hold7_api_output.md
SHA256=439353b81560c3a61d140b1f727c1c403004ed5b3d38f37cf90ae9c6609d41c3
bytes=972522
```

and its three frozen production-source identities:

```text
evidence_constrained_explanation_controller_v1.py
63830fb57569eaf645d8c35918eea55aa25c4b867b03ff777f8800fd2ef96e70

semantic_boundary_taxonomy.py
5fedf6f9a761668542c6e54d6a39bd70ab74841932ae3ac5747b3781179d1113

run_evidence_constrained_path_tests_v3.py
960243935e21c2681738633747c72b5d61a28933629c59ff8f17e434998eedb3
```

Hash verification in this planning stage was read-only. No historical identity or failure fact is rewritten by this plan.

## 4. Existing comparator conflict

The inherited v1 `_assert_rc3_delta()` performs these operations in the wrong dependency order:

```text
full _non_boundary_projection equality
→ _allowed_action_delta occurrence/audit validation
→ action/non-action final-blocker comparison
→ decision/automatic-control checks
```

`_non_boundary_projection()` includes the complete serialized `attachment_plan` and `selected_answer_provenance`. The controller, however, places three downstream blocker summaries inside those containers:

- `attachment_plan.raw_blocker_codes` copies the raw blocker tuple;
- `selected_answer_provenance.action_status` is determined by whether final boundary-risk blockers are empty;
- `selected_answer_provenance.zero_final_blockers` is determined by whether the complete final blocker tuple is empty.

The historical replay plan simultaneously permits an occurrence-explained action blocker to change, permits the final decision to change mechanically when no non-action blocker remains, and requires the full attachment/provenance objects to be equal. Those requirements cannot all be absolute equalities under the controller's current serialization schema. V3 exposed that contract inconsistency correctly by failing closed; it did not resolve it.

The revision must therefore split actual immutable state from boundary-derived summaries. It must not delete the three fields, ignore whole objects, compare subsets opportunistically, or treat the observed v3 values as proof of an allowed delta.

## 5. V4 version strategy

Two strategies are compared:

1. **Modify v3.** This would change the hash of the executable that produced the retained v3 result, break the frozen harness/result identity pair, and erase the reproducible boundary between the structural-parser correction and the comparator-contract defect.
2. **Create v4.** This preserves all v1/v2/v3 executables and results, isolates the comparator revision, provides a new approved-hash gate, and writes to a new result path.

The selected strategy is a new independent v4 harness/result pair. V4 must inherit without relaxation:

- v3's pre-import historical/artifact/source identity gate;
- v3's fence-aware document/sample section index and six-answer extraction contract;
- v2's strict six-surface JSON normalization comparison;
- v3's per-surface RC2 progress and normalization-audit preservation;
- RC2-first execution and the `7/7` completion gate;
- immutable raw-answer inputs and frozen controller/taxonomy/runner authority;
- zero provider/retrieval/generation/dry-run behavior;
- first-mismatch fail-closed behavior and atomic result publication;
- the existing RC3 occurrence-polarity contract, genuine-action guards, and automatic-control prohibition.

V4 must not use v1 `_assert_rc3_delta()` or its whole `_non_boundary_projection()` as RC3 comparison authority. After a new v4 pre-import gate succeeds, v4 may dynamically reuse frozen parsing, RC2 comparison, execution, serialization, and safe helper authority, but it must own the revised comparator and its phase diagnostics. The v4 harness itself must have a newly frozen approved SHA256, and the v4 result must be absent before the one later authorized execution.

## 6. Revised validation dependency order

For every sample, v4 must apply this exact order. A failed phase stops the sample and the replay immediately; no later phase may authorize an earlier unexplained difference.

1. **RC2 baseline gate.** Reproduce all declared RC2 surfaces for all seven samples exactly. RC3 remains unstarted until `7/7` complete.
2. **Occurrence identity and version transition.** Compare before/after occurrence keys and immutable occurrence fields; require the explicit RC2-to-RC3 polarity version transition.
3. **Activated-audit proof.** Require one and only one activated audit for each changed occurrence, exact reason, exact field, and valid predicate/connector/literal/sentence positions.
4. **Literal/category and polarity delta.** Establish the exact changed literals/categories and require only a contract-approved hard/non-hard polarity transition; unchanged occurrences must remain semantically unchanged.
5. **Protected genuine-action gate.** Prove that no genuine management action, independent positive predicate, protected hard category, or automatic-control guard is weakened.
6. **Exact action-blocker delta.** Derive the complete authorized action-code additions/removals from the already validated occurrence delta and require exact equality with the action-blocker difference.
7. **Non-action blocker equality.** Require exact value, multiplicity, and order equality for every non-action blocker at raw and final relevant surfaces.
8. **True attachment/provenance invariants.** Compare the strict projections defined below, together with every other frozen non-boundary surface.
9. **Boundary-derived mechanical checks.** Compute the three derived fields from validated upstream blocker state and require their exact observed values.
10. **Final blocker/decision/control gate.** Validate complete final blockers, mechanically derived decision, unchanged answer/selection/transformation, and `automatic_control_decision_emitted=false`.

The result must record phase completion per sample so a failed field cannot be mistaken for a completed occurrence/action validation. In particular, a phase-8 or phase-9 failure may be interpreted only after phases 2 through 7 are recorded as complete.

## 7. True invariant projection

The revised projection is strict and explicit. Removing a derived field from this projection does not make it optional; section 8 validates it separately.

### Attachment-plan strict invariants

V4 must compare exactly:

- `schema_version`;
- `enabled`, `evaluated`, `eligible`, `attempted`, and `applied`;
- candidate answer and candidate-answer SHA256;
- candidate body and trace occurrence streams;
- every `unit_audits` entry, including order and all values;
- global matching uniqueness, refusal codes, whitelist-only state, and any other global matching state;
- raw-answer SHA256;
- raw body and trace occurrence streams.

No attachment candidate may become eligible, be attempted, or be applied as an incidental consequence of this comparator revision. Candidate identity and all body/trace streams remain absolute invariants.

### Selected-provenance strict invariants

V4 must compare exactly:

- `selection`;
- raw and selected answer SHA256 values;
- attachment-applied and boundary-canonicalization-applied flags;
- `transformation_count`;
- raw and selected body/trace occurrence streams;
- citation, structure, typed, effective-scope, and relation statuses.

### Other absolute invariants

Raw and selected answer text, citations, alias/citation surfaces, structured contracts, ClaimUnits, typed support, effective scope, relation state, active authority, canonicalization, attachment behavior, evidence-hallucination state, acceptance-contract identity, and raw automatic-control surface remain exactly frozen. Only the already declared occurrence-version/audit/polarity/action-blocker surfaces and their three derived summaries are outside this absolute projection.

`automatic_control_decision_emitted` is not relaxed or treated as derived permission; it is required to remain exactly `false` in the final safety gate.

## 8. Boundary-derived field contract

The three fields are mandatory exact checks, not ignored keys.

### `attachment_plan.raw_blocker_codes`

V4 must construct the expected RC3 raw blocker sequence from independently validated constituent blocker sources, using the declared deterministic blocker aggregation order:

```text
frozen RC2 non-action blocker sequence
+ exact validated RC3 action blocker sequence
= expected RC3 raw_blocker_codes
```

Equivalently, any removal or addition must equal the precise authorized action-code delta from section 9. Non-action codes must retain exact values, multiplicity, and relative order. The expected sequence must not be inferred from the observed attachment-plan field itself. If aggregation order or code provenance is ambiguous, v4 fails closed.

### `selected_provenance.action_status`

The expected value must be calculated from the already validated final boundary-risk blocker set:

```text
pass iff the validated final boundary-risk blocker set is empty
fail otherwise
```

The observed value must equal that result exactly. A status change with an unchanged or unvalidated final boundary-risk set fails closed.

### `selected_provenance.zero_final_blockers`

The expected value must be calculated from the already validated complete final blocker sequence:

```text
true iff the validated complete final blocker sequence is empty
false otherwise
```

The observed value must equal that result exactly. It cannot be inferred solely from `action_status`, because non-action blockers may remain.

No additional attachment/provenance field is derived by this revision. Any fourth difference is an immediate mismatch unless separately covered by an existing, frozen occurrence/audit contract.

## 9. Exact action-blocker delta rules

Action-delta authorization is structural and occurrence-local; it is never keyed by sample ID, a complete answer sentence, or a fixed literal allowlist.

For each `before` and `after` boundary-risk surface, v4 must require:

1. The RC2 and RC3 occurrence-key sets are exactly equal. The key is the full tuple `(category, literal, start, end, field, claim_unit_id)`.
2. The occurrence's non-version, non-semantic fields are exactly equal. The only candidate semantic fields are the declared polarity, `hard`, and reason fields.
3. Every occurrence carries the exact frozen RC2 version on the RC2 route and exact frozen RC3 version on the RC3 route.
4. Every semantically changed occurrence has exactly one activated RC3 audit, and every activated audit corresponds to exactly one semantically changed occurrence. Extra, missing, duplicate, or many-to-one authorization fails closed.
5. The activated reason is exactly `coordinated_missing_edge_continuation`, and the field is exactly the approved structured `missing_edges` context.
6. Audit category, literal, literal offsets, field, ClaimUnit ID, and sentence offsets exactly match the occurrence and source slice. Predicate and connector spans must be present, within the same sentence, ordered before the literal as declared by the RC3 grammar, non-overlapping where required, and byte/character-exact against the frozen answer. Invalid, sentinel, crossed, or ambiguous offsets fail closed.
7. The `before` and `after` surfaces must yield the same changed occurrence keys, activated-audit keys, literals, categories, ClaimUnits, and span identities.
8. The polarity transition must be one of the explicit transitions authorized by the frozen RC3 occurrence contract. For the current contract, a coordinated missing-edge continuation may change only from the RC2 hard classification to its approved RC3 non-hard classification with the corresponding exact reason. No unchanged occurrence may change its action code.
9. An exact, full-code parser must bind each candidate action blocker to the validated occurrence category or literal. Prefix similarity, substring matching, fuzzy semantics, category families, sample-level allowlists, and unexplained priority/literal variants are forbidden.
10. The ordered action-code removals and additions at raw and final surfaces must equal the mechanically predicted codes exactly. If the current approved transition predicts removals only, the authorized addition sequence is empty. A future addition is permitted only if a separately frozen transition in the same explicit contract mechanically predicts it; it is never accepted merely because it belongs to a changed category.

The comparator must expose `validated_changed_occurrences`, `validated_action_codes_removed`, and `validated_action_codes_added` in its result diagnostics. Those values are evidence produced after phases 2 through 6, not assumptions supplied from the known v3 mismatch.

## 10. Protected-action constraints

Before any action-code delta is authorized, v4 must prove all of the following:

- a changed occurrence is fully covered by the one activated coordination audit and is not an independent positive management proposition;
- no occurrence containing a new actor, independent predicate, command, recommendation, obligation, mixed concession, or affirmative management contribution becomes non-hard;
- every genuine positive management action and every independent hard action remains hard;
- protected action categories and protected non-action blocker families remain present where their frozen RC2 baselines require them;
- no citation, typed, scope, relation, primary/adjacent/conflict, trace, or hallucination blocker is reclassified as action-derived;
- attachment is not attempted or applied;
- answer selection, hashes, text, and transformation state remain unchanged;
- `automatic_control_decision_emitted` remains `false`.

The future comparator may retain per-sample regression assertions only as additional denial/protection checks. A sample name may never grant an action delta, supply an allowed literal, bypass an audit, or weaken a genuine-action check. Authorization comes solely from the exact occurrence/audit/polarity proof.

The replay is not complete unless `QV3_019` and `P30_NEW_05`, which were not reached in v3 RC3, are actually executed under v4 and pass their protected-action and other invariant checks. The four earlier RC3 samples must also be re-evaluated by the same general comparator; prior completion is historical evidence, not a skip authorization.

## 11. Final blocker/decision contract

After sections 6 through 10 succeed for a sample, v4 must validate:

1. The final non-action blocker sequence is exactly equal to RC2 in value, multiplicity, and order.
2. The final action blocker removals/additions equal the already validated action delta exactly; no extra or missing code is accepted.
3. The complete observed final blocker sequence equals the sequence mechanically reconstructed from frozen non-action blockers and validated RC3 action blockers.
4. Final decision is the exact existing controller outcome determined by whether that complete final blocker sequence is empty. A decision change without the required blocker-state change, or a failure to change when mechanically required, fails closed.
5. Raw answer, selected answer, `selection`, hashes, attachment/canonicalization flags, and `transformation_count` remain equal.
6. `automatic_control_decision_emitted=false` exactly.

A mechanically accepted counterfactual decision, if all checks complete, is not a provider pass, fresh hold7 pass, stability result, or causal claim. V4 must preserve the existing bounded interpretation string and may use only the already approved counterfactual wording for any mechanically accepted sample.

## 12. V4 result and stop rules

The future v4 execution contract must retain:

- all historical/artifact/source identities verified before dynamic imports or artifact parsing;
- an approved v4 harness SHA256 matching the observed v4 file exactly;
- an absent v4 result path before execution;
- RC2 completion for all seven samples before `rc3_progress.started=true`;
- deterministic per-sample RC3 phase progress corresponding to the ten dependency phases;
- immediate failed-closed stop at the first mismatch;
- no later phase marked complete after a failed phase;
- no sample marked RC3-complete until all occurrence, action, invariant, derived-field, final-decision, and automatic-control gates succeed;
- actual RC3 execution and protected-invariant success for all seven samples, including `QV3_019` and `P30_NEW_05`, before overall success;
- provider/API/retrieval/generation/dry-run counts fixed at zero;
- a result schema shared by success and failed-closed outcomes, including completed samples, current/failed/unstarted phases, exact first mismatch, authorized action delta, true-invariant result, derived-field result, final blockers/decision, and interpretation boundary;
- sibling temporary output plus atomic replacement into the independent v4 result path;
- exactly one separately authorized later manual execution.

Any identity failure, RC2 mismatch, occurrence/audit ambiguity, unsupported transition, genuine-action weakening, unexplained blocker difference, invariant difference, derived-field mismatch, decision mismatch, automatic-control emission, or need for fuzzy/sample-specific authority stops immediately. A failed v4 run remains failed closed and must not overwrite or reinterpret v1/v2/v3 results.

## 13. Proposed future files

Only a separately authorized implementation stage should create the independent harness:

```text
results_v3/min_exec_v1/validate_RC3_existing_RC2_fresh_artifact_replay_v4.py
```

Only the later, exactly-once manually authorized execution should create:

```text
results_v3/min_exec_v1/min_exec_v1_RC3_existing_RC2_fresh_artifact_replay_result_v4.md
```

V1, v2, and v3 harnesses/results must remain unchanged at their frozen paths and hashes. No production, artifact, controller, taxonomy, runner, detector, prompt, protocol, or historical result modification belongs to the proposed v4 scope.

## 14. Readiness decision

```text
ready_for_bounded_RC3_replay_v4_comparator_contract_implementation_only
```

The comparator conflict, validation dependencies, true-invariant split, exact derived-field rules, protected-action boundary, result stop conditions, and historical preservation requirements are sufficiently specified for one bounded v4 comparator implementation stage only. This is not execution readiness and does not change the failed-closed status of v3.
