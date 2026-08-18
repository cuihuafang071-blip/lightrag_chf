# 1 current stage

`bounded_citation_format_recoverability_nfkc_guard_minimal_revision_and_resumed_validation`

# 2 implementation and diff gate

- Modified code file: `run_evidence_constrained_path_tests_v3.py`
- Modified function: `build_citation_format_recoverability_audit(...)`
- Evaluation modified: no
- C2 scanner authority: raw text
- C2 span authority: raw text
- C2 recovered output base: raw text
- Normalized candidate discovery remaining in C2: no
- Raw validator and its NFKC behavior: unchanged
- Raw regex: unchanged
- Raw citation/gate/count/manual-readiness authority: unchanged
- A1/A2/A3 code: unchanged
- Actual diff gate: `PASS`

# 3 execution isolation

- `evaluation_engine_v1` imported normally.
- Actual runner imported using the approved eight in-memory stubs.
- All called runner targets were asserted to originate from
  `run_evidence_constrained_path_tests_v3`.
- Forbidden dependency call count: `0`.
- No persistent Python harness was created.
- A1/A2/A3 NSA/NCT/NCG were not re-executed.
- Their prior attempted result remains `24/24 PASS`.

# 4 NCF01-NCF12 results

Result: `12/12 PASS`

| case | raw candidate spans | raw status | audit status | edits | recoverable status |
|---|---|---|---|---:|---|
| NCF01 | `E1 [11,13)` | `fail_malformed_alias` | `applied` | 1 | `pass` |
| NCF02 | `E6 [3,5)`, `P1 [9,11)` | `fail_malformed_alias` | `applied` | 2 | `pass` |
| NCF03 | `E99 [3,6)` | `fail_malformed_alias` | `blocked_unhandled_malformed` | 1 blocked record | `not_evaluated_blocked` |
| NCF04 | `[]` | `fail_unknown_alias` | `not_needed` | 0 | `fail_unknown_alias` |
| NCF05 | `[]` | `fail_direct_global_id` | `not_needed` | 0 | `fail_direct_global_id` |
| NCF06 | `[]` | `pass` | `not_needed` | 0 | `pass` |
| NCF07 | `[]` | `fail_no_valid_alias` | `not_needed` | 0 | `fail_no_valid_alias` |
| NCF08 | `E1 [5,7)` | `fail_malformed_alias` | `applied` | 1 | `pass` |
| NCF09 | `E1 [3,5)`, `E1 [11,13)` | `fail_malformed_alias` | `applied` | 2 | `pass` |
| NCF10 | `e1 [3,5)` | `fail_malformed_alias` | `blocked_unhandled_malformed` | 1 blocked record | `not_evaluated_blocked` |
| NCF11 | `[]` | `fail_malformed_alias` | `blocked_unhandled_malformed` | 0 | `not_evaluated_blocked` |
| NCF12 | `[]` | `fail_malformed_alias` | `blocked_unhandled_malformed` | 0 | `not_evaluated_blocked` |

Exact protected observations:

- NCF01 recoverable surface:
  `依据 [E1]；说明 [E1] 仍需复核`
- NCF01 preserved full-width `；`.
- NCF03 edit record was `blocked_unknown_alias`.
- NCF06 remained byte-identical.
- NCF07 `PE1` produced no candidate and no edit.
- NCF08 changed only raw `E1` to `[E1]`.
- NCF09 retained two distinct occurrence records.
- NCF10 remained lowercase-blocked.
- NCF11 full-width `Ｅ１` candidate count: `0`; no recoverable surface.
- NCF12 full-width `ｅ１` candidate count: `0`; no recoverable surface.
- Raw hard failures were never replaced by C2 audit status.

# 5 protected matrix results

Result: `50/50 PASS`

| matrix | attempted | passed |
|---|---:|---:|
| AF01-AF11 | 11 | 11 |
| PR01-PR04 | 4 | 4 |
| SC01-SC18 | 18 | 18 |
| CTS01-CTS07 | 7 | 7 |
| CTP01-CTP06 | 6 | 6 |
| CTX01-CTX04 | 4 | 4 |

Protected checks included:

- AF restatement, polarity, family dedupe, and staged trigger outputs;
- PR overlap normalization and existing-trigger precedence;
- SC runner risks, semantic fail count, synthetic gate, actionization, unsafe
  terms, and report-only penalty;
- SC14 exact `["恢复投喂"]`;
- SC15 genuine P0 terms;
- SC17/SC18 genuine `确定` and `直接证明`;
- CTS/CTP/CTX occurrence-level certainty roles and final unsafe lists.

# 6 fixed five-answer replay source

Source:

`results_v3/min_exec_v1/bounded_new_api_observation_qv3_003_005_006_014_022_20260709_v1/evidence_constrained_output.md`

Fixed order:

`QV3_003 -> QV3_005 -> QV3_006 -> QV3_014 -> QV3_022`

Attempted before stop: `2`

Matched: `1`

# 7 QV3_003 replay

Status: `MATCH`

- counted P0/P1: `[]`
- semantic fail count: `0`
- gate: `pass_or_manual_review`
- actionization: `[]`
- unsafe: `[]`
- integrated: `false`
- raw citation status: `pass`
- C2 status: `not_needed`
- C2 edits: `0`

# 8 QV3_005 replay

Status: `MISMATCH`

Observed runner:

```text
[
  "chinese_semantic_fail:P1:恢复正常投喂",
  "chinese_semantic_fail:P1:立即恢复",
  "chinese_semantic_fail:P1:立即",
  "chinese_semantic_warning:P2:恢复正常投喂"
]
```

- counted P0/P1: `3`
- semantic fail count: `3`
- genuine runner P1 retained: yes
- raw gate: `fail_citation_constraint`
- actionization: `["staged_feeding_action"]`
- integrated: `false`

Observed citation:

- raw status: `fail_malformed_alias`
- raw blocking: `true`
- exact malformed aliases: `["E1","E6","P1"]`
- C2 status: `applied`
- C2 edits: `3`
- recoverable surface status: `pass`
- raw citation verdict remains `MISMATCH`

Observed unsafe:

`["确定"]`

Frozen expected:

`[]`

Occurrence trace:

1. `而不是完全确定`
   - role: `negative_full_certainty`
   - safe
2. `进一步的观察及验证，才能确定具体的投喂策略是否适宜`
   - direct previous clause contains `进一步的观察及验证`
   - production role requires exact `进一步观察及验证`
   - role: `None`
   - contributes unsafe `确定`

Failed assertion:

`QV3_005 unsafe exact []`

This mismatch is independent of the C2 NFKC revision. No expected value was
changed and no patch was attempted.

# 9 unattempted replay samples

| sample | status |
|---|---|
| QV3_006 | `not_attempted` |
| QV3_014 | `not_attempted` |
| QV3_022 | `not_attempted` |

Accordingly:

- QV3_006 P0/P1: `not_attempted`
- QV3_006 actionization: `not_attempted`
- QV3_014 unsafe: `not_attempted`
- QV3_022 integrated: `not_attempted`
- QV3_022 ownership remains frozen as
  `defer_qv3_022_contract_extension`

# 10 first mismatch

- stage: fixed five-answer stored replay
- sample: `QV3_005`
- assertion: unsafe terms
- expected: `[]`
- observed: `["确定"]`
- exact uncovered wording:
  `进一步的观察及验证，才能确定具体的投喂策略是否适宜`
- subsequent samples: not attempted

# 11 execution boundaries

- API: no
- retrieval: no
- dry-run: no
- runner main/run_records: no
- retry/regeneration: no
- hold7: no
- manual scoring: no
- baseline/stability/full/frozen: no
- citation validator modification: no
- expected-contract modification: no
- post-mismatch patch or rerun: no

# 12 conclusion boundary

The minimal C2 raw-span revision passed:

- actual diff gate;
- NCF01-NCF12 `12/12`;
- protected matrices `50/50`.

The fixed replay did not converge because QV3_005 retained one evaluation
certainty false positive. This artifact does not claim citation generation
residual resolution: QV3_005 raw malformed citation remains blocking.

# 13 readiness decision

`blocked_requires_bounded_new_api_observation_residual_fix_validation_failure_analysis`
