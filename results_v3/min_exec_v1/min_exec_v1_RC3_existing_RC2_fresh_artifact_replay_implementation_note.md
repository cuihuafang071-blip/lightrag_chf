# RC3 existing RC2 fresh-artifact bounded replay implementation note

## 1. Stage

Stage: `RC3_existing_RC2_fresh_artifact_bounded_replay_implementation_and_static_inspection_only`.

## 2. Files created/modified

- Created: `results_v3/min_exec_v1/validate_RC3_existing_RC2_fresh_artifact_replay.py`.
- Created: this implementation note.
- Modified existing files: none.
- Created result report: none. The result path is deliberately absent until a future authorized manual execution.

## 3. Harness architecture

The harness fixes one immutable artifact path, artifact hash/byte identity, the seven sample order, and the three production source hashes. Its future execution order is:

```text
identity gate
→ strict per-sample frozen-input parser
→ explicit RC2 baseline loop
→ exact RC2 comparison gate
→ explicit RC3 counterfactual loop
→ allowed-delta and protected-invariant gate
→ atomic result write
```

The RC3 loop is structurally after the complete RC2 loop. A baseline mismatch raises `ReplayMismatch`, enters the fail-closed report path, and prevents RC3 execution.

## 4. Artifact parser

The parser accepts only the seven exact `## <sample_id>` sections in frozen order. It requires exactly one nonempty `method_raw_answer`, one exact alias map, frozen controller scope scalar fields, and each of these JSON blocks exactly once per sample:

- `alias_surface_scan_json`
- `typed_support_expectations_json`
- `relation_licenses_json`
- `claim_units_before_after_json`
- `typed_support_before_after_json`
- `relation_scope_before_after_json`
- `boundary_risks_before_after_json`
- `rc2_acceptance_contract_json`

It rehydrates aliases, evidence IDs, relation licenses, support expectations, missing-edge expectations, and `EvidenceScopeSnapshot` only from artifact-persisted fields. It does not read a knowledge source, perform retrieval, build a prompt, or generate/rewrite an answer.

## 5. RC2 reproduction gate

Both routes use `final_method_rc2_acceptance_contract_v1`. The baseline explicitly supplies `rc2_occurrence_polarity_v1` and must exactly reproduce, for every sample, raw/selected answer, citation scan/status, structured/trace audit, ClaimUnits, typed support, relation scope, boundary audit, active/effective authority, attachment plan, selected provenance, canonicalization state, final blockers/decision, and automatic-control emission.

The comparison uses persisted JSON payloads plus explicit scalar projection fields. It has no fuzzy equivalence path. A mismatch reports the first field path with expected and observed values and never enters RC3.

## 6. RC3 route

The counterfactual route receives the identical frozen raw answer, alias map, citation surface, and scope. The only route parameter changed is the explicit literal `rc3_occurrence_polarity_v1`. It does not alter the RC2 acceptance contract, evidence scope, citation input, typed expectations, relation licenses, attachment policy, answer text, or selected-answer source.

## 7. Allowed-delta comparator

The comparator first equality-checks all non-boundary controller surfaces. It then permits only action-occurrence changes whose identity tuple remains equal and whose changed fields are limited to polarity/hard/reason-related fields. Any RC3 continuation audit must bind to an existing action occurrence by category, literal, field, ClaimUnit id, and span.

Only `boundary:<changed action category>` and matching action semantic terms may differ in final blockers. All non-action blockers must remain equal. A final decision can differ only when no non-action blocker remains. `automatic_control_decision_emitted` is required to remain false.

## 8. Protected invariants

The harness uses a declarative post-classification invariant map; it does not use a sample ID to select classification behavior. It verifies retained typed/missing-edge, relation, primary-substitution/adjacent, and genuine-management-action protections for the seven required protected samples. P30_NEW_03 has no predeclared acceptance outcome; if a future replay mechanically returns accepted, the harness uses only the approved counterfactual wording.

## 9. Stop conditions

The implementation fails closed for artifact/source identity failure, missing/duplicate/unparseable fields, unknown scope reconstruction, RC2 baseline mismatch, action-identity drift, non-action RC3 delta, protected-invariant loss, automatic-control emission, or a pre-existing result path. It does not call provider, retrieval, dotenv, prompt-build, model, dry-run, or legacy runner execution surfaces.

## 10. Result writer

Future execution writes only `results_v3/min_exec_v1/min_exec_v1_RC3_existing_RC2_fresh_artifact_replay_result.md`. It refuses an existing result path, writes a sibling temporary file, and uses `os.replace` for atomic publication. Both PASS and first-mismatch paths construct a single report payload; no immutable artifact is written.

## 11. Static inspection

Text-level inspection confirmed:

- imports are standard library plus existing controller/runner/taxonomy authority only;
- no OpenAI/provider client, dotenv, retrieval, prompt-builder, `run_records`, or `async_main` call is present;
- the only write primitive is the future result writer's sibling-temp `os.replace` path;
- RC2 calls precede every RC3 call;
- both polarity literals are explicit;
- no parallel detector, fuzzy comparison, complete-sentence exception, or sample-ID classification branch exists;
- production hashes remain the frozen values; the pre-targeted-correction harness SHA256 was `212395f39cc7547dbc20eadaafbef4a0fe7949e651600ed715990bae136e17e8`.

## 12. Execution/API/retrieval/replay counts

| Activity | Count |
| --- | --- |
| Python/import/harness execution | 0 |
| API/model/provider | 0 |
| retrieval | 0 |
| dry-run | 0 |
| replay | 0 |
| Git write | 0 |

## 13. Manual command

This command is recorded for a future separately authorized manual execution and was not run in this stage:

```bash
cd /Users/cuihuafang/projects/LightRAG
PYTHONDONTWRITEBYTECODE=1 .venv/bin/python \
  results_v3/min_exec_v1/validate_RC3_existing_RC2_fresh_artifact_replay.py
```

## 14. Known limitations

The harness has not been imported, syntax-checked by execution, or run. Its strict parser and baseline equivalence projections are intentionally subject to the future one bounded manual replay gate. A future mismatch is evidence to record, not authorization to patch or rerun.

## 15. Readiness decision

Superseded by the targeted static corrections below.

## 16. Targeted correction stage

Stage: `RC3_existing_RC2_fresh_artifact_replay_harness_targeted_correction_only`.

Three static blockers were corrected only in the replay harness and this note:

1. The whole-answer detector previously received an empty gate context and relied on its default occurrence-polarity version.
2. The persisted per-sample `v3_2_gate_context` was not represented in `FrozenSample` and therefore was not replayed.
3. The occurrence delta allowed changes to negative/override/independent-positive fields and used substring matching when filtering semantic final blockers.

No harness or Python execution was performed as part of these corrections.

## 17. Frozen gate-context and citation-leakage inputs

`FrozenSample` now stores two artifact-derived immutable tuples:

- `gate_context`, parsed strictly from each sample's `v3_2_gate_context` line using the existing deterministic comma-list parser; `无` becomes `()`.
- `prompt_global_id_leakage_terms`, parsed from each sample's persisted line using the same rule.

The current immutable artifact records `无` for prompt-global-ID leakage terms in all seven sections. The future identity gate now explicitly checks that complete seven-sample mapping before replay and then reuses the resulting empty tuples. It does not manufacture an empty list without first validating the frozen artifact input.

Both raw and candidate citation validation receive `list(sample.prompt_global_id_leakage_terms)`. Both the RC2 baseline and RC3 counterfactual detector calls receive the same `list(sample.gate_context)` for a given frozen sample.

## 18. Explicit version propagation

The harness's `_run(sample, polarity_version)` now calls the existing authoritative runner detector with the exact explicit keyword:

```python
runner.detect_all_non_evidence_risks_rc2(
    value,
    list(sample.gate_context),
    False,
    occurrence_polarity_contract_version=polarity_version,
)
```

The controller receives the identical `polarity_version`. Thus the RC2 baseline explicitly uses `rc2_occurrence_polarity_v1`, while the RC3 counterfactual route explicitly uses `rc3_occurrence_polarity_v1`; neither route relies on a detector default.

## 19. Tightened occurrence and blocker delta contract

An occurrence identity remains exactly `(category, literal, start, end, field, claim_unit_id)`. The only allowed changed fields are now exactly:

```text
schema_version
polarity
hard
reason
```

Negative governance, question/quotation echo, positive override, independent positive contribution, and every identity field must remain unchanged. Each changed occurrence must have exactly one matching RC3 audit with identical category, literal, field, ClaimUnit id, and literal span; that audit must be `activated=true` with reason `coordinated_missing_edge_continuation`. Refusal audits cannot justify an occurrence change. Activated-audit identities must equal the changed-occurrence identity set.

The former `term in literal or literal in term` semantic-blocker matching was removed. A semantic blocker may differ only when its terminal term exactly equals a changed literal. Boundary blocker filtering remains exact on `boundary:<changed category>`.

## 20. Static inspection after targeted correction

Text-level inspection confirmed:

- RC2 and RC3 whole-answer detector calls both receive explicit polarity literals and artifact-derived gate contexts;
- raw and candidate citation calls share the same persisted prompt-leakage tuple;
- the RC2 baseline loop remains structurally before RC3, so a baseline failure cannot enter RC3;
- the result writer remains the sole future write path and still uses a sibling temporary file followed by `os.replace`;
- no sample-ID classification branch, full-sentence exception, provider/retrieval/dotenv call, or fuzzy substring comparator remains in the modified surfaces;
- production and immutable artifact files were not modified.

Harness SHA256 before targeted correction: `212395f39cc7547dbc20eadaafbef4a0fe7949e651600ed715990bae136e17e8`.

Harness SHA256 after targeted correction: `e2e945629cfa2998c49763ea2dfe85af5efe16b2b0c4373fe06dbc0ef87e37ce`.

## 21. Schema-version versus semantic-delta correction

Stage: `RC3_replay_harness_schema_version_vs_semantic_delta_correction_only`.

### Root cause

The earlier strict comparator correctly rejected non-approved occurrence fields, but it treated every `schema_version` transition as an action-semantic change. RC2-to-RC3 changes the persisted occurrence schema identity for every same-identity occurrence, including refusal-audited and otherwise semantically unchanged occurrences. Requiring an activated continuation audit for all such version-only transitions was therefore mechanically incorrect.

### Corrected split

For every exact same-identity occurrence, the harness now asserts the explicit transition:

```text
before.schema_version = rc2_occurrence_polarity_v1
after.schema_version  = rc3_occurrence_polarity_v1
```

These complete the `version_transition_occurrence_keys` set and do not require an activated audit. All fields other than `schema_version`, `polarity`, `hard`, and `reason` must remain exactly equal; this preserves negative governance, question/quotation echo, positive override, independent positive contribution, and every identity field.

`semantic_changed_occurrence_keys` is a separate set. An occurrence enters it only when at least one of the following exact fields differs:

```text
polarity
hard
reason
```

### Activated-audit and blocker binding

Only each key in `semantic_changed_occurrence_keys` requires exactly one matching activated RC3 audit with reason `coordinated_missing_edge_continuation` and exact category, literal, field, ClaimUnit id, and literal span. The set of activated-audit keys must exactly equal the semantic-change set. Version-only transitions may retain refusal audits and never use them as an explanation for semantic change.

`changed_literals` and `changed_categories`, which gate the only permitted action-blocker delta, are now derived solely from `semantic_changed_occurrence_keys`. If that set is empty, both are empty; all action blockers remain in the exact non-action comparison and a final-decision change is rejected.

The artifact identity gate, persisted gate-context and prompt-leakage inputs, explicit RC2/RC3 propagation, RC2-first execution order, exact blocker matching, protected invariants, atomic single-result writer, and fail-closed behavior are unchanged.

Harness SHA256 before schema/semantic correction: `e2e945629cfa2998c49763ea2dfe85af5efe16b2b0c4373fe06dbc0ef87e37ce`.

Harness SHA256 after schema/semantic correction: `1d0dc36396361028297d373be51f1a72bc1a6b84615a91110e50507e95fc6108`.

No Python/import/harness/replay/API/retrieval/dry-run/Git execution occurred in this correction stage. Production and immutable artifact files were not modified.

## 22. Before/after and decision-delta finalization

Stage: `RC3_replay_harness_before_after_and_decision_delta_finalization_only`.

### Root cause

The previous comparator verified only `boundary_risks_after`. That left the raw/before occurrence audit surface unbounded and did not explicitly lock final blockers and decision when every apparent difference was only the mandatory RC2-to-RC3 schema identity transition.

### Dual-surface occurrence delta

The generic `_surface_action_delta` now independently compares these two surfaces:

```text
before: rc2.boundary_risks_before / rc3.boundary_risks_before /
        rc3.rc3_occurrence_polarity_audit_before
after:  rc2.boundary_risks_after  / rc3.boundary_risks_after  /
        rc3.rc3_occurrence_polarity_audit_after
```

Each surface enforces exact occurrence identity, explicit RC2-to-RC3 schema transition, invariant non-semantic fields, semantic changes limited to `polarity`, `hard`, and `reason`, and one-to-one activated continuation-audit binding for semantic changes only. The serialized replay delta now records `before_delta` and `after_delta` separately.

Because this artifact has raw selected provenance, the harness additionally requires before and after to have identical semantic-change identities, changed literals/categories, and activated-continuation identities. It does not allow a hidden raw/candidate divergence; a future canonicalization case would require a separate bounded analysis stage.

### Final blocker and decision lock

Only `after_delta.semantic_changed_occurrence_keys` produces the exact allowed action categories and literals used to filter possible action-blocker differences.

- When the semantic set is empty, the harness explicitly requires final blocker tuples and final decision to be exactly equal, and asserts an empty action-blocker allowlist.
- When the semantic set is nonempty, all remaining non-action blockers must be exactly equal. A final-decision change is rejected unless there is an actual allowed action-blocker difference. Boundary categories and semantic tails remain exact-match only, and automatic-control emission remains false.

Artifact identity, frozen input parsing, explicit RC2/RC3 detector propagation, RC2-first execution, protected invariants, atomic result publication, and first-mismatch fail-closed handling are unchanged.

Harness SHA256 before before/after finalization: `1d0dc36396361028297d373be51f1a72bc1a6b84615a91110e50507e95fc6108`.

Harness SHA256 after before/after finalization: `ee015cbcbc481e929259fa9cf02b4e36244d8cc99b705fb7562c4406286ed9c6`.

No Python/import/harness/replay/API/retrieval/dry-run/Git execution occurred in this finalization stage. Production and immutable artifact files were not modified.

## 23. Correction execution counts and readiness

| Activity | Count |
| --- | --- |
| Python/import/harness execution | 0 |
| API/model/provider | 0 |
| retrieval | 0 |
| dry-run | 0 |
| replay | 0 |
| Git write | 0 |

First mismatch: none during the required static scope checks.

`ready_for_user_manual_single_bounded_RC3_existing_RC2_fresh_artifact_replay_execution_only`
