# RC3 replay comparison-normalization fix implementation note

## 1. Stage

Stage: `RC3_replay_comparison_normalization_fix_implementation_and_static_inspection_only`.

This stage created a new v2 replay harness only. No Python/import/harness/replay/API/retrieval/dry-run execution occurred.

## 2. Historical identities

The v2 harness freezes and verifies these unchanged historical inputs before it can enter the existing artifact identity gate:

```text
results_v3/min_exec_v1/validate_RC3_existing_RC2_fresh_artifact_replay.py
SHA256=ee015cbcbc481e929259fa9cf02b4e36244d8cc99b705fb7562c4406286ed9c6

results_v3/min_exec_v1/min_exec_v1_RC3_existing_RC2_fresh_artifact_replay_result.md
SHA256=459074c7aaca99766378794ba91ac580d9cc73b9041a6d5b8859597f26fb9bb9

immutable artifact
SHA256=439353b81560c3a61d140b1f727c1c403004ed5b3d38f37cf90ae9c6609d41c3
bytes=972522
```

It also requires the v2 result path to be absent. A mismatch is fail-closed before RC2 processing.

## 3. Files created/modified

- Created: `results_v3/min_exec_v1/validate_RC3_existing_RC2_fresh_artifact_replay_v2.py`.
- Created: this implementation note.
- Modified existing files: none.
- Created v2 result: none.
- Modified production, original harness, original result, or immutable artifact: none.

## 4. V2 architecture

The v2 harness reuses the frozen original harness as its authority for artifact parsing, identity/source gates, explicit RC2 and RC3 routes, RC3 before/after allowed-delta comparator, protected invariants, and fail-closed report structure. It replaces only the six persisted JSON baseline comparisons and the result target.

Future execution order remains:

```text
historical identity gate
→ existing artifact/source identity gate
→ frozen input parsing
→ explicit RC2 baseline for all seven samples
→ v2 exact JSON-comparison layer
→ RC2 completion gate
→ explicit RC3 counterfactual route
→ existing allowed-delta/protected-invariant gate
→ atomic v2 result publication
```

## 5. Normalization contract

`_normalize_json_comparison_value` is a comparison-only recursive normalizer:

- dataclasses are first converted with `asdict()`;
- tuples recursively become lists and add a `container_representation` audit entry;
- lists retain order and length;
- dictionaries retain every key and recursively processed value;
- strings, integers, floats, booleans, and `None` remain uncoerced;
- sets, frozensets, and unsupported objects fail closed;
- no input object is mutated, sorted, deduplicated, or stripped.

## 6. Exact recursive comparator

`_compare_persisted_json_projection` normalizes both inputs and then recursively compares them. It requires identical dictionary key sets, exact sequence lengths and positions, and exact scalar values. It reports the first mismatch via `ReplayMismatch` with full recursive path, category, Python type, raw value, and normalized value for both sides.

The supported categories are:

```text
container_representation
missing_key
extra_key
sequence_length
sequence_order_or_value
scalar_type
scalar_value
unsupported_container
```

Container representation is recorded only when tuple-to-list normalization succeeds; it does not hide an order, key, scalar, or value mismatch.

## 7. Scalar type protection

After recursive container handling, scalar comparison explicitly requires:

```python
type(expected) is type(observed)
```

before value equality. Consequently `True` versus `1`, or `1` versus `1.0`, cannot be accepted by Python's ordinary equality behavior.

## 8. Six permitted surfaces

The v2 normalizer/comparator is called only for these persisted JSON baseline surfaces:

```text
alias_surface_scan_json
claim_units_before_after_json
typed_support_before_after_json
relation_scope_before_after_json
boundary_risks_before_after_json
rc2_acceptance_contract_json
```

## 9. Forbidden surfaces

Raw/selected answers, final blockers/decision, citation status, trace order, scope/canonicalization scalars, frozen input reconstruction, RC3 before/after allowed-delta logic, protected invariants, and automatic-control emission retain the original strict comparison paths. No P30_NEW_01, field-specific, sample-specific, or fuzzy exception exists.

## 10. Diagnostic categories

The v2 result payload includes `representation_normalizations` by sample. A future mismatch contains the parent baseline surface as its path and carries the expected/observed type, raw value, normalized value, and one exact mismatch category. Sets/frozensets are never converted to lists.

## 11. Historical-result preservation

The original harness and its failed-closed result remain read-only historical evidence. The v2 harness validates their paths and hashes, never writes to either path, and writes only the new result target:

```text
results_v3/min_exec_v1/min_exec_v1_RC3_existing_RC2_fresh_artifact_replay_result_v2.md
```

That path must not exist before a separately authorized manual v2 execution.

## 12. Atomic v2 result writer

The v2 writer rejects a pre-existing v2 result, writes one sibling temporary file, and publishes with `os.replace`. Both PASS and first-mismatch paths build one result payload. It does not modify the immutable artifact.

## 13. Static inspection

Text-level inspection confirmed:

- original harness/result fixed hashes are constants and are checked before `v1._identity_gate()`;
- v2 uses the comparison helper only from the six approved JSON baseline surface loop;
- the original `v1._assert_rc3_delta` and `v1._assert_protected` are reused unchanged;
- RC3 remains structurally after the seven-sample RC2 baseline loop;
- the only future write target is the distinct v2 result path, via sibling temporary file then `os.replace`;
- the v2 source contains no provider, retrieval, prompt-builder, dotenv, `run_records`, or `async_main` call;
- this stage did not run the new source, import it, syntax-check it by execution, or create a v2 result.

## 14. Execution counts

| Activity | Count |
| --- | --- |
| Python/import/harness execution | 0 |
| API/model/provider | 0 |
| retrieval | 0 |
| generation | 0 |
| dry-run | 0 |
| replay | 0 |
| Git write | 0 |

## 15. Manual command

Recorded only for a separately authorized one-time manual execution; not run in this stage:

```bash
cd /Users/cuihuafang/projects/LightRAG
PYTHONDONTWRITEBYTECODE=1 .venv/bin/python \
  results_v3/min_exec_v1/validate_RC3_existing_RC2_fresh_artifact_replay_v2.py
```

## 16. Harness SHA256

`a5776a2dabfd4b000afae4cb940b3e9e06e34ce422a4686ac22134270a2f76e8`

## 17. Readiness

`ready_for_user_manual_single_bounded_RC3_existing_RC2_fresh_artifact_replay_v2_execution_only`
