# 1. Stage

`one_bounded_RC2_DA_target_isolation_fixture_correction_and_full_no_API_validation`

The authorized target-isolation corrections were applied only to the validation harness. Validation restarted at `rc2_tp` and stopped immediately at DA02, the first mismatch in `rc2_da`. No fixture, production, or expected-result change was made after that mismatch.

# 2. Authorized modifications

Modified validation file:

- `results_v3/min_exec_v1/validate_bounded_final_method_controller_contract_alignment.py`

Created report:

- `results_v3/min_exec_v1/min_exec_v1_RC2_DA_target_isolation_fixture_correction_and_full_no_API_validation_report.md`

Production files modified: no.

# 3. Target-isolation fixture corrections applied

| Case | Correction |
|---|---|
| DA02 | Kept the unsupported unit unbound; made `missing_edges` raw-exact with `[P1]`; set trace to `[E1], [P1]`; restricted attachment target/audit assertion to unsupported. |
| DA03 | Made the unsupported unit raw-exact with `[P1]`; retained unbound material human-review unit; set trace to `[E1], [P1]`; restricted attachment target to human review. |
| DA04 | Used DA03 isolation with duplicate expectation keys; checked only the human-review attachment audit's collapsed keys and alias. |
| DA06 | Kept one unbound unsupported unit; replaced missing text with two separate raw-exact missing-edge units, respectively `[P1]` and `[P2]`; set trace to `[E1], [P1], [P2]`. |
| DA07 | Made missing-edge raw-exact `[P1]`; retained only the manually invalid composite unsupported role as unbound/attachment-ineligible. |
| DA09 | Made missing-edge raw-exact `[P1]`; retained two unbound unsupported units competing for `[P1]/unsupported`. |

DA01, DA05, DA08, DA10, DA11, DA12, DA13, and DA14 were not modified.

# 4. Production hash protection

The specified hashes matched before and after the first mismatch:

| File | Before SHA256 | After SHA256 | Match |
|---|---|---|---:|
| `evidence_constrained_explanation_controller_v1.py` | `9fc07b68c1d150a7c628abd50304ce70d3c098496611bcf412c4d868e1f0e93e` | `9fc07b68c1d150a7c628abd50304ce70d3c098496611bcf412c4d868e1f0e93e` | yes |
| `run_evidence_constrained_path_tests_v3.py` | `49eca7c428fec6033bd1f303ab0cfcef0b06e5f72114216b50b43649681c938e` | `49eca7c428fec6033bd1f303ab0cfcef0b06e5f72114216b50b43649681c938e` | yes |
| `semantic_boundary_taxonomy.py` | `63c7f259bd0340d2560f7577a9f006f117c298d58831be274fa5c465202912dc` | `63c7f259bd0340d2560f7577a9f006f117c298d58831be274fa5c465202912dc` | yes |

Harness SHA256 after the authorized target-isolation correction: `869bfbd5b6bd3c41a867c190aefe1e6c1df3d45840253cb167962e86f320adcf`.

# 5. Validation results and stop point

| Stage | Result |
|---|---:|
| `rc2_tp` | 14/14 PASS |
| `rc2_da` | DA01 PASS; DA02 FAIL; stopped (1/14 reached) |
| `rc2_es` | not run |
| `rc2_ap` | not run |
| `rc2_rp` | not run |
| `rc2_h7so` | not run |
| `rc2_pr` | not run |

RC2 cumulative result at the first required stop: **15/77**.

# 6. First mismatch: DA02

## Required assertion

DA02 required the raw exact `[P1]` missing-edge unit to satisfy the missing-edge disclosure role, leaving the unsupported ClaimUnit as the only attachment target. Its required raw blocker set was specified as:

- `typed:untyped_material_disclosure:unsupported_or_cannot_infer:002`
- `typed:active_support_role_omitted:support:[P1]:PV3_001:unsupported`

## Observed

- Raw citation, structured contract, effective scope, relation scope, and action checks passed.
- The missing-edge ClaimUnit was material, clean, raw-exact `[P1]`, and bound by `exact_local_alias_material_binding` to `ao:[P1]:PV3_001`.
- The unsupported ClaimUnit was the only material unbound unit and the only attachment graph/audit node.
- The actual raw stable blocker set was exactly:
  - `typed:untyped_material_disclosure:unsupported_or_cannot_infer:002`
- `support:[P1]:PV3_001` was already listed in `satisfied_expectations`; `omitted_expectations` was empty.
- The plan was `eligible=true`, `attempted=true`, `applied=true`.
- The unsupported ClaimUnit received `[P1]`; candidate trace was de-duplicated to `[E1], [P1]`.
- The selected answer provenance was `deterministic_typed_attachment`; final decision was `accepted_auditable_candidate_explanation`.

The only failing condition was the required additional raw stable blocker `typed:active_support_role_omitted:...:unsupported`, which production did not emit.

## Static authority for the observed behavior

`validate_typed_support_state` treats a partial expectation as satisfied when the set of raw-exact bound roles intersects `{unsupported, missing_edge}`. The raw-exact missing-edge unit therefore satisfies the partial expectation as a whole; RC2 emits no role-by-role omission for the remaining unbound unsupported unit. The unbound unsupported unit still receives its own `typed:untyped_material_disclosure` blocker, which is sufficient to enter the attachment planner and produce the observed accepted candidate.

This mismatch is between the newly required DA02 raw-blocker assertion and the current approved RC2 validation semantics. It does not justify a production change in this stage, and no second fixture or assertion change was made.

# 7. DA07 and DA09 revised assertions

DA07 and DA09 received the authorized target-isolation fixture changes but were not executed because DA02 was the first mismatch.

- DA07: not run; it no longer requires `ambiguous_role` and checks invalid-role exclusion from the graph.
- DA09: not run; it targets `competing_units_same_authority_role` and permits derived `non_unique_global_matching`.

# 8. RC1 compatibility gates

No RC1 compatibility gate was run because RC2 did not reach 77/77.

| Gate | Result |
|---|---:|
| GP | 0/9, not run |
| FA | 0/6, not run |
| IX | 0/10, not run |
| AO | 0/19, not run |
| CP | 0/7, not run |
| PB | 0/8, not run |
| M18 | 0/3, not run |
| targeted | 0/2, not run |
| synthetic | 0/35, not run |
| method | 0/18, not run |
| typed | 0/10, not run |
| regressions | 0/86, not run |
| replay | 0/15, not run |
| manual_replay | 0/8, not run |

# 9. RC1 preservation and prohibited operations

The RC1 artifact was unchanged:

- `results_v3/min_exec_v1/rc1_tagged_hold7_API_observation_d774551a_01/final_method_hold7_api_output.md`
- SHA256: `84a50891078bb1aa4113fc95062dc6e8cae61fc24eb9f0b08e5aa79a92696239`

No API, model, retrieval, dry-run, provider rerun, stored-object replay, or manual scoring was performed. No git write was performed. No dotenv or secret was accessed.

# 10. Stop compliance

- First mismatch stopped the sequence immediately: yes.
- Second fixture correction: no.
- Production modification: no.
- Expected-data modification after mismatch: no.
- Later RC2 stages: not run.
- RC1 compatibility stages: not run.

# 11. Readiness

`blocked_by_RC2_no_API_validation_failure_after_DA_target_isolation_correction`

A future authorization must decide whether DA02 should assert only the actual untyped unsupported blocker (consistent with current whole-expectation partial satisfaction) or whether the RC2 contract is intended to require native role-by-role omission codes. This stage made neither change.
