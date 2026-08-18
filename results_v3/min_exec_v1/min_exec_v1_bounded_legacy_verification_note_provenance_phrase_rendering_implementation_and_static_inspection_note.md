# min_exec_v1 Bounded Legacy Verification-note Provenance Phrase Rendering Implementation and Static Inspection Note

## 1. Current stage

Current stage:

```text
bounded_legacy_verification_note_provenance_phrase_rendering_implementation_and_static_inspection
```

Main model remains frozen for future execution:

```text
Qwen/Qwen2.5-14B-Instruct
```

This stage performed artifact inspection, a bounded prompt-facing runner revision, and static inspection only. No Python/import/compile/test, runner, dry-run, API call, stability run, manual scoring, baseline/full/frozen execution, or formal data modification was performed.

## 2. Dry-run v2 blocker facts

Source artifact:

```text
results_v3/min_exec_v1/citation_adapter_dry_run_sanity25_evidence_constrained_v2/
```

Observed v2 facts:

```text
25 records complete
22/25 fail_prompt_global_id_leakage
3/25 not_evaluated_dry_run
alias_map construction_errors = 0/25
TV3_041 leakage = 0
```

The current confirmed blocker is prompt-visible legacy provenance IDs in `verification_note`, mainly `T###` plus residual `P013`.

## 3. Blocking/non-blocking sample inventory

Blocking samples:

```text
QV3_001
QV3_002
QV3_004
QV3_005
QV3_007
QV3_008
QV3_009
QV3_010
QV3_011
QV3_012
QV3_013
QV3_015
QV3_016
QV3_019
QV3_021
QV3_022
QV3_023
QV3_024
QV3_025
QV3_026
QV3_027
QV3_030
```

Non-blocking dry-run samples:

```text
QV3_003
QV3_006
QV3_014
```

## 4. Leakage term frequency

Term frequency from `prompt_global_id_leakage_terms` across the 22 blocking samples:

```text
T008 10
T001 10
T037 9
T036 9
T099 8
T098 8
T046 8
T004 8
T100 7
T011 7
T002 7
T066 6
T065 6
T003 6
P013 6
T097 5
T096 5
T093 5
T041 5
T038 5
T007 5
T095 4
T049 4
T048 4
T014 4
T013 4
T006 4
T102 3
T089 3
T067 3
T064 3
T063 3
T062 3
T059 3
T045 3
T026 2
T024 2
T103 1
T044 1
T042 1
T039 1
T023 1
T022 1
T021 1
T020 1
T019 1
T018 1
T012 1
```

## 5. Exact source-field proof

Static extraction split each protocol prompt into the structured-triple block and the reasoning-path block.

Result:

```text
triple.verification_note: all observed T### and P013 leakage rows
path.verification_note: no observed global-ID-shaped leakage rows in v2 artifact
non-verification fields containing T###/P013 in current v2 artifact: none
```

Therefore the v2 blocker is fully explained by `triple.verification_note` in the artifact. The implementation is still scoped to `triple.verification_note` and `path.verification_note` phrase spans only, so the same exact provenance handling applies if the same note surface appears in path notes later.

## 6. Actual phrase-family inventory

Observed exact phrase families:

1. Single legacy verified entry, e.g.

```text
继承自 v2 verified 条目 T001；重新编号用于 v3。
```

Observed with multiple actual IDs, including `T001`, `T002`, `T003`, `T004`, `T006`, `T007`, `T008`, `T011`, `T012`, `T013`, `T014`, `T018`, `T019`, `T020`, `T022`, `T023`, `T024`, `T026`, `T036`, `T037`, `T038`, `T039`, `T041`, `T042`, `T044`, `T045`, `T046`, `T059`, `T064`, `T067`, `T089`, `T093`, `T095`, `T100`, `T102`, `T103`.

2. Chinese enumeration merge, e.g.

```text
继承自 v2 verified 条目 T098、T099；合并为 v3 解释型边。
```

Observed pairs include `T062、T063`, `T065、T066`, `T096、T097`, and `T098、T099`.

3. `和` connector merge:

```text
继承自 v2 verified 条目 T048 和 T049；合并为 v3 解释型边。
```

4. Conservative-feeding meaning inheritance:

```text
继承自 v2 verified 条目 T021 的保守投喂含义；重新编号用于 v3。
```

5. Residual missing-edge provenance:

```text
v2 P013 明确缺失该边；v3 临时补充为待核验。
```

No broader historical grammar was added.

## 7. Rendering helper/revision contract

Modified only:

```text
run_evidence_constrained_path_tests_v3.py
```

Created only this note:

```text
results_v3/min_exec_v1/min_exec_v1_bounded_legacy_verification_note_provenance_phrase_rendering_implementation_and_static_inspection_note.md
```

The revision extends `_neutralize_historical_prompt_refs(...)` with a local matched-span helper. It is prompt-facing only:

```text
render_prompt_surface_text(...)
  -> _neutralize_historical_prompt_refs(...)
  -> exact current canonical alias lookup
  -> unmapped_global_ids = extract_evidence_ids(rendered)
```

Raw triple/path objects and formal TSV/source data are not mutated.

## 8. Legacy T### handling

Legacy `T###` is handled only inside these full provenance spans in `triple.verification_note` or `path.verification_note`:

```text
继承自 v2 verified 条目 T###；重新编号用于 v3。
继承自 v2 verified 条目 T###、T###；合并为 v3 解释型边。
继承自 v2 verified 条目 T### 和 T###；合并为 v3 解释型边。
继承自 v2 verified 条目 T### 的保守投喂含义；重新编号用于 v3。
```

Rendered meanings:

```text
继承自历史版本已核验条目；重新编号用于当前版本。
继承自历史版本已核验条目；合并为当前版本解释型边。
继承自历史版本已核验条目的保守投喂含义；重新编号用于当前版本。
```

The legacy IDs are not mapped to current aliases.

## 9. Residual P013 handling

Residual `P013` is handled only inside the confirmed missing-edge provenance span:

```text
v2 P013 明确缺失该边；v3 临时补充为待核验。
```

Rendered prompt-facing text:

```text
历史版本已明确缺失该边；当前版本临时补充为待核验。
```

This preserves historical missing-edge provenance, current temporary supplementation, and `needs_review` meaning. `P013` is not guessed or mapped to a current `[P#]`.

The older exact `triple.evidence_text` rendering for `v2 P013 的 missing edge` remains field/context-specific and was not broadened; the v2 artifact inspected here no longer shows that as the current blocking source.

## 10. Mixed phrase + unknown-ID fail-closed case

Static case:

```text
继承自 v2 verified 条目 T001；重新编号用于 v3。另需复核 TV3_999。
```

Expected prompt-facing rendering:

```text
继承自历史版本已核验条目；重新编号用于当前版本。另需复核 TV3_999。
```

Reason:

```text
neutralize_span(...) replaces only the matched legacy provenance phrase
TV3_999 is outside the matched span
TV3_999 is not in alias_map.canonical_id_to_alias
unmapped_global_ids = extract_evidence_ids(rendered) retains TV3_999
detect_prompt_global_id_leakage(final_prompt) still hard-fails
```

## 11. Current canonical alias preservation

Current canonical ID rendering remains exact sample-local alias lookup:

```text
alias_map.canonical_id_to_alias
```

The implementation did not hard-code aliases and did not alter alias-map construction. `TV3_041` remains protected by the existing exact canonical alias rendering path and did not reappear in v2 leakage.

## 12. Static inspection checklist

Static inspection result:

```text
pass_static_inspection_for_bounded_legacy_verification_note_provenance_phrase_rendering_contract
```

Checklist:

1. Only runner plus this note modified by this stage. Confirmed.
2. Actual phrase-family inventory came from dry-run v2 artifact. Confirmed.
3. No entire `verification_note` deletion. Confirmed.
4. No broad historical-marker neutralizer. Confirmed.
5. No generic all-ID regex deletion. Confirmed.
6. Legacy `T###` handled only inside matched provenance spans. Confirmed.
7. `P013` handled only inside confirmed provenance context. Confirmed.
8. Legacy IDs not mapped to current aliases. Confirmed.
9. Current canonical IDs still use exact alias-map lookup. Confirmed.
10. `TV3_041` rendering path preserved. Confirmed.
11. Mixed phrase plus `TV3_999` leaves `TV3_999` visible. Confirmed by static control flow.
12. `unmapped_global_ids = extract_evidence_ids(rendered)` retained. Confirmed.
13. Final leakage detector unchanged. Confirmed.
14. Hard fail unchanged: prompt leakage still yields `fail_prompt_global_id_leakage`, `citation_constraint_blocking=true`, and no model call. Confirmed.
15. Raw source objects not mutated. Confirmed.
16. Validation/taxonomy/scoring/protocol/min_exec untouched. Confirmed.
17. Retrieval/gate/semantic prompt rules untouched. Confirmed.
18. `QV3_022` does not introduce or map `TV3_069`: v2 artifact terms for `QV3_022` do not include `TV3_069`, and static alias-map extraction returned no `TV3_069` entry. Confirmed.
19. No execution performed. Confirmed.

## 13. Boundary statement

This note does not claim citation validation, `QV3_022` API citation resolution, v3 stability, method superiority, or readiness for API execution. The next validation step must be explicitly authorized as a separate bounded dry-run/static review stage.
