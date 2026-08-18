# RC3 OP01 duplicate-activated constructor minimal correction note

## 1. Stage

Stage: `RC3_occurrence_polarity_audit_constructor_minimal_correction_only`.

## 2. Root cause

The RC3 successful activation return constructed `CoordinatedMissingEdgeContinuationAudit` with `**scoped` and `activated=True`. The local `scoped` mapping inherits `activated=False` from `empty`, so Python received two values for the same keyword and raised:

```text
TypeError: CoordinatedMissingEdgeContinuationAudit() got multiple values for keyword argument 'activated'
```

## 3. Exact code location

`semantic_boundary_taxonomy.py`, `_rc3_coordinated_missing_edge_continuation`, the sole successful `coordinated_missing_edge_continuation` return branch.

## 4. Exact minimal change

Changed only the successful constructor argument mapping from:

```text
**scoped,
activated=True,
```

to:

```text
**{**scoped, "activated": True},
```

The resulting mapping contains `activated` exactly once. Rejection branches still construct from `empty` or `scoped` with `activated=False`.

## 5. Semantic behavior unchanged

The success reason remains `coordinated_missing_edge_continuation`. Predicate, connector, literal, and sentence spans are unchanged. No dataclass field, polarity activation/refusal condition, marker, connector pattern, scope-stop pattern, classifier ordering, RC1/RC2 route, or test expectation changed.

## 6. Files modified

- Modified: `semantic_boundary_taxonomy.py`.
- Created: this correction note.

No controller, runner, evaluation, harness, expected, prompt, protocol, data, or artifact file was modified.

## 7. Execution performed

None. No Python import, harness, test, dry-run, replay, API, retrieval, model, or provider operation was executed.

## 8. Harness/expected preservation

The RC3 harness SHA256 before and after this correction is unchanged:

`0351b047e09c61788085fb0bcb79f861a07fc7f2e420d53f1544c5cc18c5b1ba`

The controller and runner SHA256 values are unchanged:

- controller: `63830fb57569eaf645d8c35918eea55aa25c4b867b03ff777f8800fd2ef96e70`
- runner: `960243935e21c2681738633747c72b5d61a28933629c59ff8f17e434998eedb3`

## 9. First mismatch

The preceding validation mismatch remains recorded as `C:OP01`, duplicate `activated` constructor input. No new mismatch was sought because this stage prohibits execution.

## 10. Readiness decision

`ready_for_single_RC3_no_API_contract_validation_rerun_only`

This readiness permits one separately authorized no-API validation rerun only. It does not claim validation has passed.
