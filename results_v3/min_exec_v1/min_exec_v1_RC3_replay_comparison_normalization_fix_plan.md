# RC3 replay comparison-normalization fix plan

## 1. Stage

Stage: `RC3_replay_comparison_normalization_fix_plan_only`.

This plan addresses only the artifact-JSON versus runtime-dataclass container representation boundary discovered before RC3 began. It does not modify code, execute a replay, or alter the retained first failed result.

## 2. Failure facts

The first bounded replay reached a passing identity gate for the immutable RC2 artifact, required source hashes, seven-sample order, 56 parsed JSON blocks, and raw selected provenance. It stopped before completing any RC2 sample at:

```text
P30_NEW_01.rc2_baseline.alias_surface_scan_json
```

The stored failure rendered recursively equal JSON arrays on both sides. Static source analysis identifies the comparison boundary: artifact code blocks are restored by `json.loads()` as lists, while the runtime baseline uses `asdict()` on tuple-bearing dataclasses. This is a representation-mismatch hypothesis only; it does not establish that the full RC2 baseline would otherwise reproduce, and RC3 did not start.

## 3. Harness preservation decision

Two alternatives were considered.

| Alternative | Benefit | Risk | Decision |
| --- | --- | --- | --- |
| Modify `validate_RC3_existing_RC2_fresh_artifact_replay.py` | Fewer files. | Erases the exact first-execution harness identity and makes the retained failed result harder to reproduce. | Rejected. |
| Create `validate_RC3_existing_RC2_fresh_artifact_replay_v2.py` | Preserves the first harness/result pair and gives the normalization contract a new frozen identity. | Requires a distinct future result path. | Selected. |

Frozen first-execution identities remain:

```text
first harness:
results_v3/min_exec_v1/validate_RC3_existing_RC2_fresh_artifact_replay.py
SHA256=ee015cbcbc481e929259fa9cf02b4e36244d8cc99b705fb7562c4406286ed9c6

first failed result:
results_v3/min_exec_v1/min_exec_v1_RC3_existing_RC2_fresh_artifact_replay_result.md
SHA256=459074c7aaca99766378794ba91ac580d9cc73b9041a6d5b8859597f26fb9bb9
```

The immutable artifact remains SHA256 `439353b81560c3a61d140b1f727c1c403004ed5b3d38f37cf90ae9c6609d41c3`.

## 4. Normalization contract

A future v2 harness may add one comparison-only recursive function, for example:

```python
_normalize_json_comparison_value(value, path)
```

Its exact contract is:

1. If its input is a dataclass, first obtain `asdict(value)`.
2. Recursively convert a tuple to a list.
3. Recursively visit a list while retaining exactly its original member order and length.
4. Recursively visit a dictionary while retaining every original key and value; no key is removed, renamed, injected, or sorted for comparison.
5. Leave `str`, `int`, `float`, `bool`, and `None` unchanged, including their types.
6. Raise a fail-closed mismatch for `set` or `frozenset`; unordered containers are not JSON-comparison safe.
7. Raise a fail-closed mismatch for any unsupported container or object type rather than coercing it.
8. Never mutate the artifact-parsed object or runtime object.
9. Compare normalized values exactly; there is no fuzzy text, semantic equivalence, prefix, subset, order-insensitive, or field-ignoring path.

The normalizer resolves only persistence representation. It does not assert that runtime tuple is generally interchangeable with a list outside a persisted JSON audit comparison.

## 5. Permitted comparison surfaces

Only the following persisted JSON baseline surfaces may be normalized before exact equality comparison:

```text
alias_surface_scan_json
claim_units_before_after_json
typed_support_before_after_json
relation_scope_before_after_json
boundary_risks_before_after_json
rc2_acceptance_contract_json
```

These are the six artifact JSON audits that the replay's `_stored_projection` compares with runtime `asdict()`-based baseline projections. Normalization applies symmetrically to expected and observed values at those six comparison calls only.

## 6. Forbidden normalization surfaces

The following remain outside the normalizer and retain their current strict checks:

- raw answer and selected answer;
- final decision and final blocker collection contract;
- citation status and other scalar citation checks;
- body/trace aliases and their order;
- scope and canonicalization scalar assertions;
- frozen input parsing and reconstruction of scope, alias map, expectations, and licenses;
- RC3 occurrence/audit allowed-delta comparator;
- protected invariants and automatic-control emission.

There is no field-specific, sample-specific, or complete-sentence exception.

## 7. Recursive mismatch reporting

A v2 comparison helper should return or raise the first deterministic recursive mismatch with:

- full field path from the named baseline surface;
- expected Python type and observed Python type;
- expected raw value and observed raw value;
- expected normalized value and observed normalized value;
- one exact category from the following set:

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

Interpretation rules:

- A list-versus-tuple difference whose normalized recursive values are equal is a `container_representation` observation, not a baseline mismatch.
- A different sequence order, even with identical members, is `sequence_order_or_value` and fails closed.
- Missing/extra keys, type differences for scalars, and unequal scalar values fail closed.
- An unsupported set/frozenset fails closed before any equality relaxation.

The failure record should display raw and normalized representations so a JSON-rendered report cannot mask a Python container mismatch.

## 8. RC2 baseline fail-closed gate

Normalization may remove only a verified container-representation mismatch. It does not lower the RC2 reproduction bar.

Future v2 execution must preserve this sequence:

```text
identity gate
→ frozen input parse/reconstruction
→ explicit RC2 baseline for all seven samples
→ exact normalized comparison of permitted JSON surfaces
→ existing strict scalar/trace/scope/provenance checks
→ RC2 seven-sample completion gate
→ explicit RC3 counterfactual route
```

At the first real field, key, order, scalar, or unsupported-container mismatch, v2 writes its one failed-closed result and stops. It must not enter RC3 unless all seven RC2 baseline samples reproduce under the defined comparison contract.

## 9. Historical result preservation

The first failed result is immutable historical evidence. It must not be deleted, overwritten, renamed, or edited.

The future v2 execution contract must require all of the following before a single manual run:

- first harness and first result hashes match the frozen identities in this plan;
- the new v2 harness SHA256 is calculated and explicitly frozen after implementation;
- the v2 result path is absent;
- the first failed result path remains present and unchanged;
- no provider, retrieval, generation, dry-run, or artifact rewrite is enabled;
- the v2 manual execution occurs once only and stops at its first mismatch.

## 10. Proposed future files

If this plan receives a separate implementation authorization, the allowed new files are exactly:

```text
results_v3/min_exec_v1/validate_RC3_existing_RC2_fresh_artifact_replay_v2.py
results_v3/min_exec_v1/min_exec_v1_RC3_replay_comparison_normalization_fix_implementation_note.md
```

The future v2 result path is exactly:

```text
results_v3/min_exec_v1/min_exec_v1_RC3_existing_RC2_fresh_artifact_replay_result_v2.md
```

It must not exist before the separately authorized single execution. Neither the original harness nor the original result is in the future modification set.

## 11. Stop conditions

Planning or future implementation must stop if any of the following is required:

- modifying production, immutable artifact, first harness, first result, prompt, protocol, data, or a contract harness;
- normalizing list order, deleting keys, coercing scalar values, accepting sets, or using fuzzy comparison;
- a sample-ID, field-name, or full-sentence exception;
- entering RC3 before all RC2 baseline samples pass;
- overwriting either historical or v2 result output;
- API, provider, retrieval, generation, or dry-run access.

## 12. Readiness decision

`ready_for_bounded_replay_comparison_normalization_fix_implementation_only`
