# v3.1 full dry-run command preparation readiness decision

## 1. Scope

This file records the readiness decision after preparing draft full dry-run command materials. It does not execute any command.

## 2. No-command / no-modification check

| check_item | result |
|---|---|
| any command run | no |
| API run | no |
| dry-run run | no |
| runner run | no |
| full run | no |
| state cases run | no |
| manual scoring run | no |
| Python command run | no |
| code modification | none |
| TSV modification | none |
| official question bank modification | none |
| triples modification | none |
| reasoning paths modification | none |
| knowledge source modification | none |
| sensitive variables read/output | none |

## 3. Command preparation completeness

| item | status |
|---|---|
| frozen manifest basis | complete |
| sample_count | 30 |
| hold policy | `exclude_hold` |
| replacement mapping | exclude `P30_NEW_02`; include `P30_NEW_02R` |
| output naming suggestions | complete |
| post-dry-run checks | complete |
| failure and rollback plan | complete |
| command text | draft only with `TO_CONFIRM_ONLY` |

## 4. Unresolved command parameters

Unresolved command parameters remain:

- runner argument schema: `NEEDS_CONFIRMATION`
- dry-run flag: `NEEDS_CONFIRMATION`
- no-API mode flag: `NEEDS_CONFIRMATION`
- input TSV path for frozen full manifest: `NEEDS_CONFIRMATION`
- output path arguments: `NEEDS_CONFIRMATION`
- sample ID field / manifest field mapping: `NEEDS_CONFIRMATION`

## 5. Runner-compatible full TSV requirement

A runner-compatible full TSV may be needed before dry-run execution. This step did not create or modify any TSV. If the frozen manifest must be converted into a runner-compatible full TSV, that must be a separate user-authorized step.

## 6. Readiness decision

Decision: `Not ready for full dry-run execution authorization; unresolved input or command parameters remain.`

Reason: command preparation is documented, but runner arguments and the runner-compatible full TSV input are not yet confirmed.

## 7. Boundary

This decision does not authorize dry-run execution. It does not authorize API, runner execution, full execution, state cases, or manual scoring. Full remains unauthorized.
