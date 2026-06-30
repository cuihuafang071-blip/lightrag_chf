# v3.1 full dry-run failure and rollback plan

## 1. Scope

This file defines failure and rollback handling for a possible future full dry-run. It does not run dry-run, API, runner, full, state cases, or manual scoring.

## 2. No-command statement

This preparation step did not run any command. It did not run API, dry-run, runner, full, state cases, manual scoring, Python, or experimental commands. It did not modify code, TSV, official question bank, triples, reasoning paths, or knowledge sources. It did not read or output `.env`, API key, base_url, token, secret, or any sensitive variable.

## 3. Failure handling table

| failure_type | handling_plan |
|---|---|
| runner path missing | Stop preparation/execution; create an issue-analysis note; do not infer another runner; do not enter API. |
| frozen manifest missing | Stop; recreate or locate manifest only under user direction; do not run dry-run. |
| input TSV missing | Stop; request separate authorization to generate or select runner-compatible full TSV; do not create TSV in the failure step. |
| sample count mismatch | Stop; compare manifest and input TSV in a documentation-only issue analysis; do not run API. |
| duplicate IDs | Stop; list duplicate IDs in issue analysis; require user decision before any rerun. |
| hold IDs mixed in | Stop; list mixed hold IDs; restore `exclude_hold` policy; do not continue execution. |
| `P30_NEW_02` mixed in | Stop; record replacement-policy violation; remove only in a separately authorized input correction step. |
| `P30_NEW_02R` missing | Stop; record replacement inclusion failure; require input correction before dry-run. |
| invalid evidence IDs | Stop dry-run validation; create issue analysis; do not proceed to API. |
| evidence hallucination | Treat as blocking dry-run issue; create issue analysis; do not proceed to API. |
| empty final paths | Stop; record affected sample IDs; do not proceed to API. |
| empty allowed IDs | Stop; record affected sample IDs; do not proceed to API. |
| internal language leakage | Record affected samples; decide whether this blocks dry-run readiness before any API authorization. |
| output naming conflict | Stop; do not overwrite old files; choose new names only after user review. |

## 4. Rollback rules

- Do not automatically enter API after any dry-run failure.
- Do not overwrite old files.
- Do not modify code, TSV, official question bank, triples, reasoning paths, or knowledge sources.
- Preserve any future partial diagnostic artifact with a clear partial/invalid label.
- Generate only issue-analysis or readiness-decision files after failure.
- Require user review before rerun, input generation, command revision, or API preparation.

## 5. Boundary

Failure handling is documentation-first. It does not authorize dry-run execution, API execution, full execution, runner execution, state cases, or manual scoring.
