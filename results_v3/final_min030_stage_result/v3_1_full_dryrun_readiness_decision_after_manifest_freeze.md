# v3.1 full dry-run readiness decision after manifest freeze

## 1. Scope

This file records the readiness decision after the v3.1 full dry-run structural check. It does not authorize or execute API.

## 2. Execution boundary

The authorized full dry-run was executed with `--dry-run` and `--skip-dotenv`.

No API, non-dry-run runner execution, full API run, state cases, or manual scoring was run. No `.env`, API key, base_url, token, secret, or sensitive variable was read or output. No runner, official question bank, triples, reasoning paths, knowledge source, or runner-compatible full TSV was modified after input preparation.

## 3. Readiness checks

| check_item | result | pass_or_fail |
|---|---|---|
| dry-run command succeeded | yes | pass |
| `--dry-run` used | yes | pass |
| `--skip-dotenv` used | yes | pass |
| API execution | no | pass |
| sample_count | 30 | pass |
| sample IDs match frozen manifest | yes | pass |
| duplicate IDs | none | pass |
| hold IDs mixed in | none | pass |
| `P30_NEW_02` mixed in | no | pass |
| `P30_NEW_02R` present | yes | pass |
| final paths empty count | 0 | pass |
| allowed IDs empty count | 0 | pass |
| invalid evidence IDs count | 0 | pass |
| evidence hallucination count | 0 | pass |
| retry abnormal count | 0 | pass |
| blocking internal language leakage | none | pass |
| code / TSV / knowledge source modification after input preparation | none | pass |

## 4. Current boundary

This decision only concerns the dry-run structural layer. Dry-run passing does not mean:

- API has passed;
- manual scoring has passed;
- full has passed;
- evidence-constrained path is stable;
- final paper conclusions can be written.

## 5. Decision

`Can proceed to full API command preparation, not API execution.`

## 6. Next allowed step

The next allowed step is full API command preparation, where API command text, output names, cost boundary, retry/rollback policy, and authorization checklist can be drafted.

API execution still requires a separate later user authorization. Full API run, state cases, and manual scoring remain unauthorized.
