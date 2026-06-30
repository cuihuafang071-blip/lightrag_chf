# v3.1 full API execution parameter and cost boundary finalized

## 1. Current phase

Current phase name: `v3.1 full API execution readiness finalization`.

This file finalizes API parameter injection and cost boundaries for possible future user-authorized full API execution. It does not execute API, runner, dry-run, full, state cases, manual scoring, Python, or any experimental command.

## 2. API injection strategy

| item | finalized_strategy |
|---|---|
| API injection method | external runtime env injection |
| `.env` handling | keep `--skip-dotenv`; Codex does not read `.env` |
| secret handling | Codex does not output API key, base_url, token, secret, or sensitive variable |
| API key / provider / base_url | preconfigured by user in the external runtime environment before execution |
| command status | draft only until user authorizes API execution |

## 3. Cost and execution boundary

| boundary_item | finalized_value |
|---|---|
| sample_count | 30 |
| sample scope | frozen manifest only |
| retry policy | `--retry-on-invalid-ids --max-id-retry 1` |
| extra automatic rerun | not allowed |
| automatic targeted rescore | not allowed |
| API failure handling | issue analysis only |
| manual scoring after API | not authorized |
| full completion claim | not allowed |

## 4. Failure boundary

If API execution fails, the next output should be a failure analysis or issue analysis file. The workflow must not automatically enter manual scoring, targeted rescore, rerun, state cases, or full completion claims.
