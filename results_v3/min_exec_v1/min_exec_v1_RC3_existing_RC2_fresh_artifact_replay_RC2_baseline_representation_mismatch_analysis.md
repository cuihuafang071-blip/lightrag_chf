# RC3 existing RC2 fresh-artifact replay: RC2 baseline representation mismatch analysis

## 1. Stage

Stage: `RC3_existing_RC2_fresh_artifact_replay_RC2_baseline_representation_mismatch_analysis_only`.

This is a read-only analysis of the first bounded manual replay result. It does not modify the harness, production sources, immutable artifact, result, or prior implementation note, and it does not authorize a rerun.

## 2. Execution facts

The retained result is a valid failed-closed first observation, not evidence of a provider, retrieval, generation, or RC3 semantic failure.

- Immutable artifact identity gate: `pass`.
- Artifact identity: SHA256 `439353b81560c3a61d140b1f727c1c403004ed5b3d38f37cf90ae9c6609d41c3`; bytes `972522`.
- Parsed audit JSON blocks: `56` (seven samples times eight required blocks).
- Fixed seven-sample order: present and correct.
- Persisted selected provenance: `raw` for `7/7` samples.
- Completed RC2 baseline samples: `0`.
- RC3 counterfactual route: not started.
- Operation counts recorded by the failed-closed result: provider `0`, retrieval `0`, generation `0`, dry-run `0`, replay `1`.

## 3. First mismatch

The first mismatch is exactly:

```text
P30_NEW_01.rc2_baseline.alias_surface_scan_json
```

The result report renders expected and observed with the same field values, occurrence order, alias strings, spans, booleans, and scanner version. In particular, both render `stable_unique_valid_aliases` as `["[E1]", "[E2]"]`, and both render the same four ordered alias-surface occurrences.

No citation content difference, RC2 contract difference, source hash mismatch, or artifact identity failure is present in the retained result.

## 4. Expected/observed structural comparison

### Artifact expected value

The replay harness extracts each `#### alias_surface_scan_json` code block by `_json_block`, whose explicit implementation is `json.loads(...)`. JSON arrays therefore become Python `list` objects, including the top-level occurrence sequence and each alias collection.

### Runtime observed value

The baseline projection builds the observed value with:

```python
asdict(citation.alias_surface_scan)
```

`AliasSurfaceScan` is a frozen dataclass whose sequence fields are all declared as tuples:

```text
occurrences
valid_occurrence_stream
stable_unique_valid_aliases
malformed_occurrences
invalid_aliases
direct_global_ids
hard_failure_reasons
```

The nested `AliasSurfaceOccurrence` objects are also dataclasses. Standard `dataclasses.asdict()` recursively turns dataclasses into dictionaries while preserving container kind; tuple fields remain tuples and nested tuple sequences remain tuples of dictionaries. It does not JSON-serialize its result.

### Result-rendering explanation

The failure report itself serializes its expected and observed payload to JSON. JSON has arrays but no tuple type, so both Python values render as visually identical arrays. That rendering cannot establish Python equality. The direct `_fail(expected, observed)` used before report writing compares Python objects, for which a list and a tuple are unequal even when ordered contents are equal:

```python
["[E1]", "[E2]"] != ("[E1]", "[E2]")
```

Static conclusion: the first mismatch is strongly classified as a JSON-list versus runtime-dataclass-tuple representation mismatch. It is not a demonstrated citation-content, alias-order, RC2 semantic, production-source, or immutable-artifact change. This remains a representation diagnosis, not a claim that the entire RC2 baseline will reproduce after any future comparison fix.

## 5. Runtime type hypothesis

The hypothesis is supported by all three relevant static boundaries:

1. The artifact was originally emitted using `asdict(...)` audit payloads and JSON encoding; JSON encoding writes tuple sequences as arrays.
2. The replay parser uses `json.loads(...)`, which restores those arrays as lists.
3. The replay baseline re-runs existing authority and compares its direct `asdict(...)` output, which preserves tuple fields from the controller/taxonomy dataclasses.

The failed field is the earliest baseline surface containing the `AliasSurfaceScan` tuple schema. The report's equal JSON rendering with an immediate Python equality failure is consistent with, and not contradicted by, this type-path analysis.

## 6. Potential affected surfaces

The issue can recur wherever a persisted JSON audit is compared directly to an `asdict()` runtime projection containing tuple fields. It must be evaluated surface by surface; this analysis does not assume every subsequent field is representation-only.

| Baseline surface | Static tuple-bearing risk | Required future treatment |
| --- | --- | --- |
| `alias_surface_scan_json` | Confirmed: `AliasSurfaceScan` tuple fields and tuple occurrence stream. | JSON-compatible recursive comparison, preserving order. |
| `claim_units_before_after_json` | High: `AnswerDisclosureRepresentation`, `ClaimUnit`, binding audits, and relation-binding collections use tuples. | Recursive container normalization; retain all nested values and list order. |
| `typed_support_before_after_json` | High: support validation, active-obligation resolution, promotion audits, blocker collections, and expectation keys use tuples. | Recursive container normalization plus exact field/value comparison. |
| `relation_scope_before_after_json` | High: licensed/unlicensed/drift collections and occurrence polarity use tuples. | Recursive container normalization plus exact ordered comparison. |
| `boundary_risks_before_after_json` | High: semantic/risk/hard-category collections, qualifications, and occurrence polarity use tuples. | Recursive container normalization plus exact ordered comparison. |
| `rc2_acceptance_contract_json` | Mixed: manual outer lists coexist with nested `asdict()` authority/effective-scope/attachment/provenance structures containing tuples. | Normalize only the JSON-audit projection, retain all keys and values. |
| Direct trace, scope, canonicalization, provenance, and blocker scalar assertions | Mixed: some harness paths already compare tuple-to-tuple or list-to-list deliberately. | Keep their existing strict type comparison unless a separately documented persisted-JSON boundary is involved. |
| Frozen typed expectations and relation licenses | Parsed JSON is rehydrated into runtime tuple-bearing scope objects rather than directly baseline-compared. | Keep strict reconstruction checks; do not normalize input reconstruction. |

Four categories must remain distinct in a later review:

1. **Pure container representation difference:** equal recursive content and order, differing only `list` versus `tuple` at a JSON persistence boundary.
2. **Order-semantic difference:** equal members but a different list/tuple order; this is a failure, not normalizable.
3. **Schema/field difference:** missing, additional, or renamed key; this is a failure.
4. **Content difference:** unequal string, span, number, boolean, null, or nested value; this is a failure.

## 7. Safe normalization boundary

A future, separately approved replay-comparison change may use one recursive JSON-compatible normalizer only at the boundary between artifact JSON blocks and runtime `asdict()` baseline projections. Its safe contract would be:

1. Dataclass inputs are first converted through `asdict()`.
2. Tuples are recursively converted to lists.
3. Lists remain lists in their original order; they are never sorted or deduplicated.
4. Dictionaries retain every key and recursively normalized value; no key is removed.
5. Strings, numbers, booleans, and `None` remain unchanged.
6. Sets are rejected rather than silently converted, because their unordered semantics cannot be represented safely here.
7. Equality remains exact after normalization; no fuzzy text, prefix, subset, coercion, or field omission is permitted.
8. The normalizer applies only to comparison values; it does not mutate artifact inputs or runtime controller objects.

Appropriate scope: the six JSON-shaped RC2 baseline projection families compared in `_assert_rc2_baseline`. Inappropriate scope: raw-answer strings, parsed scope reconstruction, direct tuple-to-tuple trace assertions, final-decision strings, booleans, blocker semantics, or the RC3 allowed-delta logic. Those retain their original strict contracts or require a separate explicit projection.

## 8. Unsafe normalization patterns

The following are not safe and must not be introduced:

- converting or sorting ordered lists/tuples to sets;
- normalizing away missing/extra dictionary keys;
- coercing strings, numeric values, booleans, or `None`;
- accepting list/tuple order changes;
- recursively converting unknown unordered containers such as sets;
- substring, semantic, or sample-specific comparison;
- an exception for `alias_surface_scan_json`, P30_NEW_01, or any individual field;
- applying normalization to controller inputs, artifact content, or production output.

## 9. Failure-report improvements

A future approved comparison change should improve `ReplayMismatch` reporting without weakening equality. For the first recursive mismatch it should record:

- recursive path (for example, `stable_unique_valid_aliases`);
- expected Python type and observed Python type;
- normalized expected and normalized observed values;
- mismatch category: `container_representation`, `order`, `missing_key`, `extra_key`, `scalar_value`, or `unsupported_container`.

This would make a JSON-rendering-equal but Python-unequal failure diagnosable without relying on visual inspection. It must not report normalized equality as a pass unless the entire bounded projection satisfies the normalizer's exact contract.

## 10. Minimal future modification scope

The smallest plausible future correction is strictly limited to:

```text
results_v3/min_exec_v1/validate_RC3_existing_RC2_fresh_artifact_replay.py
```

It would introduce a generic replay-comparison normalizer and recursive first-difference reporter, then apply them only to persisted JSON baseline surfaces. It must not modify production, controller policy, immutable artifact, RC2/RC3 contract harnesses, prompt, data, or a single field/sample exception.

## 11. Preservation of the first failed result

The existing `min_exec_v1_RC3_existing_RC2_fresh_artifact_replay_result.md` is the legitimate first failed-closed observation and must remain unchanged. It must not be deleted, overwritten, or reclassified as a successful replay.

If a later separately authorized manual replay is permitted, it must use a new result path or explicit version suffix, freeze the new harness SHA256 before execution, retain this result, execute once only, and stop again at its first mismatch. A representation-normalized RC2 baseline must pass in full before any RC3 route is entered.

## 12. Readiness decision

`ready_for_bounded_replay_comparison_normalization_fix_planning_only`
