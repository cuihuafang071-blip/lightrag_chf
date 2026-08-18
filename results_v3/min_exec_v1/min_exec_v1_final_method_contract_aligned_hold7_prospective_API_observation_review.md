# Final-method contract-aligned hold7 prospective API observation review

## 1. Authorization and stop boundary

This review covers the single authorized prospective hold7 API observation under:

`final_method_contract_aligned_hold7_prospective_API_observation`

Exactly one runner API process was started. It completed with exit status `0`. No second process, retry, regeneration, sample补跑, post-result patch, prompt change, detector change, controller change, citation change, expected change, API rerun, dry-run, manual scoring, baseline, full hold, stability run, or model change was performed.

The observation is now stopped at the result-review boundary.

## 2. Preflight result

Preflight result: `PASS`.

- fresh isolated directory created and initially empty;
- seven required SHA256 source hashes recorded;
- Python `3.13.7` recorded;
- compile check passed;
- import check passed;
- final-method convergence mode available;
- unified five-field generation contract contained exactly the required five fields;
- legacy promptfix, v3.2 canonicalize/skeleton/rollback, v3.3 boundary canonicalization, and v3.4 skeleton flags were disabled;
- fixed seven-sample order and count were exact;
- runner retry was disabled and `max_id_retry=0`;
- inline model literal was exact;
- output was scoped to the fresh directory;
- no stale API artifact was reused.

Manifest:

`results_v3/min_exec_v1/final_method_contract_aligned_hold7_prospective_API_observation_20260710T082430Z/execution_manifest.md`

## 3. Frozen execution facts

- Model: `Qwen/Qwen2.5-14B-Instruct`
- Existing `LLM_MODEL` inspected: `no`
- API performed: `yes`
- API runner process count: `1`
- Runner start: `2026-07-10T16:57:13+08:00`
- Runner end: `2026-07-10T16:58:23+08:00`
- Elapsed: `70.03 seconds`
- Generations attempted: `7`
- Runner retry/regeneration count: `0`
- Process exit status: `0`
- Source hashes unchanged after execution: `yes`
- Production code modified for this observation: `no`
- API output SHA256: `8be4b29071f050ce832ca18e1652c2c31980f1344a2a38fcdb56aa3e5a3b2f91`

Fixed order executed:

1. `P30_NEW_01`
2. `QV3_006`
3. `P30_NEW_04`
4. `QV3_013`
5. `P30_NEW_03`
6. `QV3_019`
7. `P30_NEW_05`

## 4. Saved API observation

The API output preserves all seven raw answers, selected answers, per-sample alias maps, allowed aliases, primary aliases, frozen support booleans, frozen missing edges, citation statuses/reasons, structured contract and trace diagnostics, core typed-support/relation statuses and failures, risk categories, semantic failures, canonicalization statuses, final decisions/blockers, retry counts, and automatic-control emission flags.

API output:

`results_v3/min_exec_v1/final_method_contract_aligned_hold7_prospective_API_observation_20260710T082430Z/final_method_hold7_api_output.md`

No answer was rewritten or regenerated after the process.

## 5. Required audit-serialization deviation

First execution deviation:

`required_per_sample_audit_serialization_incomplete`

The saved output does not serialize the following mandatory per-sample fields by their required detailed representations:

- full `alias_surface_scan` occurrence object;
- `typed_support_expectations`;
- `relation_licenses`;
- `claim_units`;
- `typed_support_state_after`;
- `relation_scope_after`;
- polarity-qualified occurrence/category details.

The runner process held the corresponding controller objects during execution, but the current `write_results()` artifact surface did not write them. After the only authorized process ended, those in-memory objects were unavailable. The contract prohibits patching and rerunning, so this review does not reconstruct them through a second controller/retrieval/API run.

All seven record IDs, raw answers, selected answers, and alias maps are present in exact order, but the mandatory observation record is not complete. Therefore the observation execution contract is invalid even though the API process itself completed successfully.

## 6. Aggregate factual counts

| Metric | Count |
| --- | ---: |
| records | 7 |
| accepted | 0 |
| blocked | 7 |
| raw citation hard failures | 3 |
| structured contract pass | 1 |
| frozen/scope pass | 6 |
| typed support pass | 0 |
| relation-scope pass | 2 |
| raw P0/P1 samples | 2 |
| canonicalization eligible | 0 |
| canonicalization attempted | 0 |
| canonicalization accepted | 0 |
| automatic-control emitted | 0 |

Accepted count is not a target. `0 accepted` is reported only as an observed controller outcome and is not interpreted as method failure.

## 7. Per-sample factual outcomes

| Sample | Citation | Structured | Scope | Typed support | Relation scope | Raw P0/P1 | Canonical e/a/a | Decision |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P30_NEW_01 | pass | pass | pass | fail | pass | no | 0/0/0 | blocked |
| QV3_006 | hard fail malformed | fail | pass | fail | fail | no | 0/0/0 | blocked |
| P30_NEW_04 | pass | fail | pass | fail | fail | no | 0/0/0 | blocked |
| QV3_013 | hard fail malformed | fail | pass | fail | fail | yes, P0 | 0/0/0 | blocked |
| P30_NEW_03 | pass | fail | fail | fail | pass | no | 0/0/0 | blocked |
| QV3_019 | hard fail malformed | fail | pass | fail | fail | yes, P0/P1 | 0/0/0 | blocked |
| P30_NEW_05 | pass | fail | pass | fail | fail | no | 0/0/0 | blocked |

Raw citation hard failures occurred for `QV3_006`, `QV3_013`, and `QV3_019`. These were preserved as fail-closed blockers; no malformed alias was repaired or salvaged.

## 8. Execution validity vs raw model behavior

The process-level execution was valid in these respects: one process, exact model, exact sample order/count, final mode provenance, no runner retry, seven raw generations, fresh output, and exit status `0`.

The raw model behavior was heterogeneous and mostly contract-nonconforming:

- only one raw answer passed the exact structured contract;
- three raw answers had hard citation failures;
- none passed typed support-state validation;
- two passed relation-scope validation;
- two contained raw P0/P1 semantic failures;
- no raw answer reached canonicalization eligibility.

These are prospective observations, not manually scored results or comparative performance claims.

## 9. Deterministic controller behavior

The controller blocked all seven records using the recorded citation, schema/trace, scope, typed-support, relation, semantic, and action blockers. No automatic-control decision was emitted.

Because canonicalization eligibility was `0/7`, the accepted typed-canonical path was not reached in this observation. This does not negate its no-API contract validation; it only reports prospective path reachability for this single generation set.

## 10. P30_NEW_04 protection

Primary evidence protection: `yes`.

- runner primary-evidence hit: `yes`;
- controller primary aliases: `[E1], [P1]`;
- body first-use aliases included primary evidence;
- final decision remained blocked by structured, typed, relation, and genuine positive-management blockers.

Negative automatic-control polarity protection: `yes` at the serialized category level.

- `automatic_control` was absent from `boundary_risk_categories_before`;
- the genuine positive management category remained blocking;
- `automatic_control_decision_emitted=no`.

The full per-occurrence polarity-qualified object was not serialized, as recorded in the execution deviation.

## 11. P30_NEW_05 protection

Conflict/adjacent-drift guard: `yes`.

- relation scope failed closed;
- unsupported relation promotions were recorded;
- multiple adjacent-claim-drift failures were recorded;
- typed support promotion/omission failures were recorded;
- structured trace order failed;
- genuine positive management remained blocking;
- final decision was blocked;
- automatic-control decision emission was false.

## 12. Citation and C2 boundary

Raw citation hard-fail authority remained active. No citation recovery path was used to change the controller's raw citation verdict. The process made no changes to citation or C2 code, and C2 received no decision authority.

## 13. Interpretation limits

This review makes no accepted-count requirement, pass-rate comparison with historical 5/7, manual score, baseline comparison, full/frozen hold claim, stability claim, superiority claim, or paper conclusion.

It distinguishes:

1. process-level execution validity;
2. incomplete required audit serialization;
3. raw model behavior;
4. deterministic controller blocking behavior;
5. canonicalization-path reachability;
6. fail-closed protections.

## 14. Final factual conclusion

One and only one prospective hold7 API process completed with the exact frozen model and sample order, seven generation attempts, zero runner retries, seven records, and unchanged source hashes. All seven results were blocked; canonicalization was not reached; automatic-control emission remained zero; P30_NEW_04 and P30_NEW_05 protections remained active in the serialized controller facts.

However, the output artifact omitted several mandatory detailed per-sample audit structures. Since no patch or rerun is authorized, the observation cannot be certified as a valid complete contract-aligned observation record.

Goal completion status:

`completed_single_API_process_and_stopped_with_incomplete_required_observation_record`

## 15. Readiness decision

`blocked_by_invalid_contract_aligned_hold7_API_observation_execution`
