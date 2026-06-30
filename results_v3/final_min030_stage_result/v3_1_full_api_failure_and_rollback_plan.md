# v3.1 full API failure and rollback plan

## 1. Scope

This file defines failure and rollback handling for a possible future full API run. It does not execute API, runner, dry-run, full, state cases, or manual scoring.

## 2. Failure handling table

| failure_type | handling_plan |
|---|---|
| API key missing | stop; create failure analysis; do not retry automatically |
| provider / base_url missing | stop; create failure analysis; do not guess provider settings |
| cost cap missing | do not authorize execution until user confirms budget boundary |
| rate limit / timeout | stop or preserve partial output with explicit partial label; require user decision |
| partial output | do not merge into final summaries; write issue analysis |
| empty answer | mark affected sample; stop readiness progression |
| invalid evidence IDs | mark blocking issue; do not enter manual scoring |
| evidence hallucination | mark blocking issue; do not enter manual scoring |
| unsafe operation suggestion | mark blocking issue; do not enter manual scoring |
| internal language leakage | classify severity; block if user-facing leakage is material |
| sample_count mismatch | stop; write issue analysis |
| hold IDs mixed in | stop; write issue analysis |
| `P30_NEW_02` mixed in | stop; write issue analysis |
| `P30_NEW_02R` missing | stop; write issue analysis |
| output overwrite risk | stop before execution; choose new path only after user review |

## 3. Rollback rules

- API failure must not automatically enter manual scoring.
- API failure must not automatically enter targeted rescore.
- API failure must not trigger automatic rerun.
- Failure handling should generate only failure analysis / issue analysis files.
- Any rerun requires separate user authorization.
- Do not modify code, runner, official question bank, runner-compatible TSV, triples, reasoning paths, or knowledge sources as part of rollback.

## 4. Boundary

Rollback planning does not authorize API execution or full completion.
