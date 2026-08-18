# RC3 replay v4 comparator contract implementation note

## 1. Stage

Stage: `RC3_replay_v4_comparator_contract_implementation_and_static_inspection_only`.

This stage created one independent v4 replay harness and this implementation note. It performed text-only static inspection. It did not execute Python, import a harness or production module, run py_compile/tests/replay, call an API/provider, perform retrieval/generation/dry-run, modify any existing file, or create the v4 result.

## 2. Files created

Created exactly:

```text
results_v3/min_exec_v1/validate_RC3_existing_RC2_fresh_artifact_replay_v4.py
results_v3/min_exec_v1/min_exec_v1_RC3_replay_v4_comparator_contract_implementation_note.md
```

No existing harness, result, production source, controller, taxonomy, runner, artifact, plan, or report was modified.

The future result remains absent:

```text
results_v3/min_exec_v1/min_exec_v1_RC3_existing_RC2_fresh_artifact_replay_result_v4.md
```

## 3. Historical identities

The v4 harness freezes these pre-import identities:

| Item | SHA256 |
| --- | --- |
| v1 harness | `ee015cbcbc481e929259fa9cf02b4e36244d8cc99b705fb7562c4406286ed9c6` |
| v1 result | `459074c7aaca99766378794ba91ac580d9cc73b9041a6d5b8859597f26fb9bb9` |
| v2 harness | `a5776a2dabfd4b000afae4cb940b3e9e06e34ce422a4686ac22134270a2f76e8` |
| v2 result | `d2bc91a000f988553a059a62934a813114d208bc925bba1995f0aef1f9d74ea1` |
| v3 harness | `8ba07dd8f476d0154953137e5988b2312f03ae613566414e53b213bc7a94f83c` |
| v3 result | `29f985d63e0a653132c6fbb620ac5caa16f37bd96a507fc7be410bab2314fc96` |

Read-only SHA256 calculation during static inspection confirmed all six current files still match those values.

The immutable artifact gate remains:

```text
SHA256=439353b81560c3a61d140b1f727c1c403004ed5b3d38f37cf90ae9c6609d41c3
bytes=972522
```

The frozen production-source hashes remain:

```text
evidence_constrained_explanation_controller_v1.py
63830fb57569eaf645d8c35918eea55aa25c4b867b03ff777f8800fd2ef96e70

semantic_boundary_taxonomy.py
5fedf6f9a761668542c6e54d6a39bd70ab74841932ae3ac5747b3781179d1113

run_evidence_constrained_path_tests_v3.py
960243935e21c2681738633747c72b5d61a28933629c59ff8f17e434998eedb3
```

## 4. Pre-import gate

The v4 module has only standard-library imports at module load. `main()` completes all of these checks before `_load_authorities()` can dynamically import v3, v1, v2, controller, taxonomy, or runner authority:

1. validate the required approved-v4 hash argument as exactly 64 lowercase hexadecimal characters;
2. hash the current v4 file and require exact equality with that argument;
3. verify the six v1/v2/v3 historical harness/result paths and SHA256 values;
4. verify immutable artifact path, SHA256, and byte count;
5. verify all three production-source hashes;
6. require the independent v4 result path to be absent.

After the gate, dynamic loading additionally verifies the loaded v3 path/hash, v3 sample order, RC2 surface order, artifact path, and v3's loaded v1/v2/production authorities.

No call to v1 `_assert_rc3_delta()` or `_non_boundary_projection()` exists in v4.

## 5. V4 self-hash CLI

The CLI requires:

```text
--approved-v4-sha256 <64-lowercase-hex-sha256>
```

The observed harness hash must match the argument before historical or production authority is imported. An absent, uppercase, malformed, stale, or nonmatching value fails closed.

## 6. RC2 inheritance

V4 dynamically reuses v3 only after the pre-import gate for:

- the exact document-level and seven-sample heading grammar;
- fence-aware six-answer extraction;
- `FrozenSampleV3` construction;
- immutable artifact parsing and identity diagnostics;
- v2's six strict JSON normalization comparisons;
- per-surface RC2 completion and representation-normalization audit preservation;
- RC2 execution on frozen inputs;
- the RC2 `7/7` completion gate.

V4 copies the deterministic RC2 surface order locally so PASS and pre-import/parse/RC2 failed-closed results have the same per-sample progress shape. It verifies that local order against v3 after dynamic import. RC3 cannot start until every RC2 sample is complete.

## 7. Revised phase order

Each of the seven RC3 samples receives an independent deterministic progress record with:

```text
completed_phases
failed_phase
unstarted_phases
validated_changed_occurrences
validated_action_codes_removed
validated_action_codes_added
phase_records
```

The implemented phase order is:

```text
1. occurrence_version
2. activated_audit
3. polarity_protected_action
4. action_blocker_removal
5. non_action_blockers
6. true_invariants
7. derived_fields
8. final_state
```

Phase 3 performs polarity validation before protected-action assertions. A phase is appended to `completed_phases` only after it returns successfully. On the first exception, that phase becomes `failed_phase`, later phases remain in `unstarted_phases`, and the replay stops failed closed.

## 8. Occurrence/audit validator

For both `boundary_risks_before` and `boundary_risks_after`, v4:

- keys occurrences by exact `(category, literal, start, end, field, claim_unit_id)`;
- requires exact key set and order identity;
- requires the assessment and occurrence versions to transition exactly from frozen RC2 to frozen RC3;
- freezes all occurrence fields except version and the declared `polarity`, `hard`, and `reason` semantic fields;
- requires the changed occurrence sets to be identical across before/after surfaces;
- requires exactly one activated audit per changed occurrence and no extra activated audit;
- requires `reason=coordinated_missing_edge_continuation` and `field=missing_edges`;
- requires exact category, literal, offsets, ClaimUnit ID, sentence, predicate, and connector identity;
- validates ordered in-range spans against the exact ClaimUnit source text and records predicate/connector/sentence hashes;
- requires the activated audit and source identity to be equal across before/after surfaces.

Only an exact hard-to-non-hard transition with RC3 polarity/reason `coordinated_missing_edge_continuation` is allowed. Unchanged occurrences must retain their complete semantic state.

## 9. Removal-only blocker contract

The action-blocker phase is removal-only:

```text
validated_action_codes_added == []
```

For each boundary surface, v4 derives an ordered removal list only when the RC3 sequence can be reconstructed by deleting exact entries from the RC2 sequence. It never sorts, deduplicates, appends, or builds `non_action + action`.

Every removed code must bind exactly once to one validated changed occurrence:

- a boundary code uses complete equality with `boundary:<exact changed category>`;
- a semantic code must match the full frozen semantic-failure grammar and its complete literal must equal the changed occurrence literal.

No `startswith`, substring containment, fuzzy classification, complete-sentence match, literal allowlist, or sample-ID authorization is used. Ambiguous or zero code bindings fail closed. The same exact ordered removal list must explain both before/after boundary-risk stable codes, attachment raw blockers, and complete final blockers.

## 10. True invariant projection

Attachment comparison covers every field except the separately checked `raw_blocker_codes`:

```text
schema_version
enabled/evaluated/eligible/attempted/applied
candidate_answer and candidate_answer_sha256
candidate body/trace occurrence streams
unit_audits
global_matching_unique/global_refusal_codes/whitelist_only
raw_answer_sha256
raw body/trace occurrence streams
```

Selected provenance comparison covers every field except the separately checked `action_status` and `zero_final_blockers`:

```text
selection
raw/selected answer hashes
attachment/canonicalization flags
transformation_count
raw/selected body/trace streams
citation/structure/typed/effective-scope/relation status
```

Exact field-set coverage checks make an unknown fourth attachment/provenance field fail closed rather than disappear from comparison.

The decision-level true projection also freezes controller/audit/acceptance identities, evidence scope, raw and selected answers, citation surfaces, structured contracts, ClaimUnits, typed support, relation state, scope, authority snapshots, and canonicalization.

## 11. Derived-field calculations

V4 does not ignore the three boundary-derived fields:

1. `attachment_plan.raw_blocker_codes` must equal the RC2 raw sequence with the exact validated removal codes deleted in original order.
2. `selected_provenance.action_status` must be `pass` exactly when the validated final `boundary_risks_after.stable_blocker_codes` sequence is empty, otherwise `fail`.
3. `selected_provenance.zero_final_blockers` must be true exactly when the validated complete final blocker sequence is empty.

The result records the validated upstream blocker sequence and expected/observed derived value for each field. Field coverage plus true-invariant comparison makes any fourth attachment/provenance difference fail closed.

## 12. Protected actions

V4 requires every changed occurrence to be non-genuine and non-independent before authorizing removal. It refuses changes to `genuine_positive_management_action` and `automatic_control`, freezes the independent-positive-action assessment, and validates feeding-boundary echo mechanically from occurrence state.

It then calls the frozen v1 per-sample protection assertions only as additional denial/regression checks. Those assertions cannot grant a delta, provide a literal, or bypass occurrence/audit/code binding.

All seven samples traverse the same comparator. Overall success requires actual RC3 completion of `QV3_019` and `P30_NEW_05` as well as the five earlier samples. Genuine action, typed/relation/scope/citation blockers, answer identity, attachment behavior, and `automatic_control_decision_emitted=false` remain protected.

## 13. Result schema/writer

PASS and failed-closed payloads share the same top-level schema and contain:

- v1/v2/v3 historical identities and v4 approved/observed identity;
- artifact and production-source identities;
- document/sample structure identity;
- operation counts;
- completed samples and per-sample RC2 surface progress;
- per-sample RC3 phase progress and occurrence/audit evidence;
- exact removed/added code records and code bindings;
- true-invariant results;
- derived-field expected/observed calculations;
- complete final blockers, decision, answer/selection/transformation identity, and automatic-control result;
- first mismatch and bounded counterfactual interpretation.

The writer targets only the v4 result path, creates a sibling temporary file, and publishes with `os.replace`. It refuses to overwrite an existing v4 result.

## 14. Static inspection

Text-only inspection used read-only shell display/search and SHA256 calculation. It confirmed:

- module-level imports are standard library only;
- authority import calls are located after `_pre_import_gate()` in `main()`;
- all six historical hashes are embedded and still match their files;
- artifact hash/bytes and three production hashes are embedded;
- the v4 result-absence gate is present and the result is still absent;
- v1 `_assert_rc3_delta()` and `_non_boundary_projection()` are not comparator authorities;
- the eight phase names occur once in the declared deterministic order;
- `validated_action_codes_added` is initialized and emitted only as an empty list;
- exact deletion preserves RC2 order and prohibits additions/reordering;
- attachment/provenance field coverage, three derived calculations, final decision, and automatic-control checks are present;
- all seven samples use the same loop, including `QV3_019` and `P30_NEW_05`;
- the only write target is the independent atomic v4 result writer.

No Python parser, import, py_compile, test, harness, or replay was executed, so this inspection is intentionally textual rather than runtime validation.

## 15. Execution counts

For this implementation/static-inspection stage:

```text
Python/import/py_compile/test/harness/replay = 0/0/0/0/0/0
API/provider/retrieval/generation/dry-run = 0/0/0/0/0
```

The v4 result created count is `0`.

## 16. Future manual command

Recorded only; not executed:

```bash
PYTHONDONTWRITEBYTECODE=1 .venv/bin/python \
  results_v3/min_exec_v1/validate_RC3_existing_RC2_fresh_artifact_replay_v4.py \
  --approved-v4-sha256 de529d9e87cd0e3fa818094e7f2b7a38d0836eaeb5f88dcdfa0f77745dbca13d
```

Only one separately authorized bounded manual execution may use this command.

## 17. V4 harness SHA256

```text
de529d9e87cd0e3fa818094e7f2b7a38d0836eaeb5f88dcdfa0f77745dbca13d
```

This hash was calculated read-only after the final harness edit and before this note was created. The note does not alter the harness.

## 18. Readiness

```text
ready_for_user_manual_single_bounded_RC3_existing_RC2_fresh_artifact_replay_v4_execution_only
```

Readiness is limited to one future user-run bounded v4 execution with the exact approved hash above. It does not authorize any code change, provider/retrieval/generation/dry-run activity, historical overwrite, or broader replay.
