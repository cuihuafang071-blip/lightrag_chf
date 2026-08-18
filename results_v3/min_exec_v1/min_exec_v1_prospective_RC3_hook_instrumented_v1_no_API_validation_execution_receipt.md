# RC3 no-API validation exactly-one execution receipt

## Stage and approvals

- stage: `exactly_one_prospective_RC3_hook_instrumented_v1_no_API_validation_execution_only`
- APPROVED_STAGE: `exactly_one_prospective_RC3_hook_instrumented_v1_no_API_validation_execution_only`
- APPROVED_HARNESS_SHA: `5a14cee417d7ecac25d3994c0e1e36bf27c630a8e9c8b6360c5ea847a4336984`
- APPROVED_IMPLEMENTATION_NOTE_SHA: `40071236135a6f18b40b3075d9cd61e6fa2c1f0461db620eeea1ed0b9a87ae09`
- APPROVED_STATIC_REVIEW_V2_SHA: `894666aa5879681f562def8fe3ccd10366e7ef46dd0e2ec1cf464bf0d0af3df1`
- APPROVED_PLAN_SHA: `dd30522acd6173706caeef0539617acbfd855472a8d963ab5d540a61ccb4b8fc`
- APPROVED_SUPPORT_NOTE_SHA: `04d19013e7b7c34cfacc750f9e812bfefb26bd825d9c4792c7dc530ed4803bf1`
- APPROVED_RUNNER_SHA: `5b44b36cd255ef39e683cacee71d36edc4911a65c007f9c2939535e559a120ce`
- FROZEN_RUN_ID: `20260716_prospective_rc3_hook_instrumented_v1_no_api_01`
- MAX_HARNESS_EXECUTIONS: `1`
- RERUN_ALLOWED: `false`
- STOP_AFTER: `one_execution_and_raw_receipt`

## Pre-execution identity and freshness facts

- project root: `/Users/cuihuafang/projects/LightRAG`
- harness path: `results_v3/min_exec_v1/validate_prospective_RC3_hook_instrumented_v1_no_API.py`
- harness SHA-256 observed: `5a14cee417d7ecac25d3994c0e1e36bf27c630a8e9c8b6360c5ea847a4336984`
- implementation note path: `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_no_API_validation_implementation_note.md`
- implementation note SHA-256 observed: `40071236135a6f18b40b3075d9cd61e6fa2c1f0461db620eeea1ed0b9a87ae09`
- static review v2 path: `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_no_API_validation_static_review_v2.md`
- static review v2 SHA-256 observed: `894666aa5879681f562def8fe3ccd10366e7ef46dd0e2ec1cf464bf0d0af3df1`
- plan path: `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_no_API_validation_harness_plan.md`
- plan SHA-256 observed: `dd30522acd6173706caeef0539617acbfd855472a8d963ab5d540a61ccb4b8fc`
- support note path: `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_forward_only_validation_support_implementation_note.md`
- support note SHA-256 observed: `04d19013e7b7c34cfacc750f9e812bfefb26bd825d9c4792c7dc530ed4803bf1`
- runner path: `run_evidence_constrained_path_tests_v3.py`
- runner SHA-256 observed: `5b44b36cd255ef39e683cacee71d36edc4911a65c007f9c2939535e559a120ce`
- all six observed identities matched their approved SHA-256 values: `yes`
- frozen output directory existed before execution: `no`
- frozen output directory was a symlink before execution: `no`
- execution receipt existed before execution: `no`
- execution receipt was a symlink before execution: `no`
- frozen result existed before execution: `no`
- frozen case_state existed before execution: `no`
- frozen `.tmp` artifact existed before execution: `no`
- preflight stop occurred: `no`

## Exact command

```text
PYTHONDONTWRITEBYTECODE=1 .venv/bin/python \
  results_v3/min_exec_v1/validate_prospective_RC3_hook_instrumented_v1_no_API.py \
  --approved-harness-sha256 5a14cee417d7ecac25d3994c0e1e36bf27c630a8e9c8b6360c5ea847a4336984 \
  --approved-implementation-note-sha256 40071236135a6f18b40b3075d9cd61e6fa2c1f0461db620eeea1ed0b9a87ae09 \
  --approved-plan-sha256 dd30522acd6173706caeef0539617acbfd855472a8d963ab5d540a61ccb4b8fc \
  --approved-support-note-sha256 04d19013e7b7c34cfacc750f9e812bfefb26bd825d9c4792c7dc530ed4803bf1 \
  --frozen-validation-run-id 20260716_prospective_rc3_hook_instrumented_v1_no_api_01
```

## Execution facts

- command_started: `yes`
- process count: `1`
- harness execution count: `1`
- exit code: `0`
- rerun count: `0`
- started at: `2026-07-18T08:02:19.437Z` (`2026-07-18T16:02:19.437+08:00`)
- ended at: `2026-07-18T08:02:22.391Z` (`2026-07-18T16:02:22.391+08:00`)
- terminal stdout bytes: `0`
- terminal stderr bytes: `0`
- API count: `0`
- provider count: `0`
- network count: `0`
- retrieval count: `0`
- generation count: `0`
- dry-run count: `0`
- replay count: `0`

## Created files

- `results_v3/min_exec_v1/prospective_RC3_hook_instrumented_v1_no_API_validation_20260716_prospective_rc3_hook_instrumented_v1_no_api_01/ledger_returned.json`: 361 bytes; SHA-256 `e1274be62e568da34691814f763c8a3a64a8db3a7e42a3cda4bb7396a04c7c54`
- `results_v3/min_exec_v1/prospective_RC3_hook_instrumented_v1_no_API_validation_20260716_prospective_rc3_hook_instrumented_v1_no_api_01/ledger_invoking_failure.json`: 359 bytes; SHA-256 `652cfabcd5274c2f72cc1e26e8b27a7a4cd5257199cade44f70dd85499207f5e`
- `results_v3/min_exec_v1/prospective_RC3_hook_instrumented_v1_no_API_validation_20260716_prospective_rc3_hook_instrumented_v1_no_api_01/ledger_terminal_failure_unknown.json`: 361 bytes; SHA-256 `c51e5dc2ef392e4422cbe923e12475e21d9bbe1d87ae9136d485c6f15b7cae7b`
- `results_v3/min_exec_v1/prospective_RC3_hook_instrumented_v1_no_API_validation_20260716_prospective_rc3_hook_instrumented_v1_no_api_01/ledger_unknown.json`: 360 bytes; SHA-256 `d6a64e48a6e7fa328532e0c445a801f9b28c6bae6ff7fea51c79ebfa50b814a4`
- `results_v3/min_exec_v1/prospective_RC3_hook_instrumented_v1_no_API_validation_20260716_prospective_rc3_hook_instrumented_v1_no_api_01/ledger_terminal_failure_returned.json`: 361 bytes; SHA-256 `c51e5dc2ef392e4422cbe923e12475e21d9bbe1d87ae9136d485c6f15b7cae7b`
- `results_v3/min_exec_v1/prospective_RC3_hook_instrumented_v1_no_API_validation_20260716_prospective_rc3_hook_instrumented_v1_no_api_01/ledger_terminal_failure_failed.json`: 361 bytes; SHA-256 `c51e5dc2ef392e4422cbe923e12475e21d9bbe1d87ae9136d485c6f15b7cae7b`
- `results_v3/min_exec_v1/prospective_RC3_hook_instrumented_v1_no_API_validation_20260716_prospective_rc3_hook_instrumented_v1_no_api_01/min_exec_v1_prospective_RC3_hook_instrumented_v1_no_API_validation_result.md`: 131478 bytes; SHA-256 `9026c7c263289df7c8e2951eede6e51691b7424edf5479af2302f55fa8ee1ffa`
- `results_v3/min_exec_v1/prospective_RC3_hook_instrumented_v1_no_API_validation_20260716_prospective_rc3_hook_instrumented_v1_no_api_01/case_state.json`: 93889 bytes; SHA-256 `fea4c78938d7b666708e7e275f96472c00777326bdd7bb0310b83e6a4c557da2`
- `results_v3/min_exec_v1/prospective_RC3_hook_instrumented_v1_no_API_validation_20260716_prospective_rc3_hook_instrumented_v1_no_api_01/ledger_order_rejections.json`: 359 bytes; SHA-256 `652cfabcd5274c2f72cc1e26e8b27a7a4cd5257199cade44f70dd85499207f5e`
- `results_v3/min_exec_v1/prospective_RC3_hook_instrumented_v1_no_API_validation_20260716_prospective_rc3_hook_instrumented_v1_no_api_01/ledger_complete_seven.json`: 1414 bytes; SHA-256 `4730a5703192f92a72eb0cf074787d9ff38fd8347e4b2614861d98b3205c5463`
- `results_v3/min_exec_v1/prospective_RC3_hook_instrumented_v1_no_API_validation_20260716_prospective_rc3_hook_instrumented_v1_no_api_01/ledger_coupled_integration.json`: 1414 bytes; SHA-256 `97d70c6565b048bb392284fd3155dc4f24a1d7006617c14d00b9d6bcc5378129`
- `results_v3/min_exec_v1/prospective_RC3_hook_instrumented_v1_no_API_validation_20260716_prospective_rc3_hook_instrumented_v1_no_api_01/ledger_failed.json`: 359 bytes; SHA-256 `f64580eba0ad66f81b478be9d2934769eb66ed3fb961fb0d381aa5540f6ca47f`
- `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_no_API_validation_execution_receipt.md`: receipt file; byte count and SHA-256 recorded after creation.

## Path status after execution

- output directory exists: `yes`
- result exists: `yes`
- case_state exists: `yes`
- existing files modified by this execution: `none observed`

## Readiness

`ready_for_prospective_RC3_hook_instrumented_v1_no_API_validation_completion_review_only`
