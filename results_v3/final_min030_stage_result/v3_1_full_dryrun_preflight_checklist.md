# v3.1 full dry-run preflight checklist

## 1. Scope

This checklist defines what must be verified before any future full dry-run execution. It does not execute dry-run and does not authorize any command.

## 2. No-command statement

This preparation step did not run any command. It did not run API, dry-run, runner, full, state cases, manual scoring, Python, or experimental commands. It did not modify code, TSV, official question bank, triples, reasoning paths, or knowledge sources. It did not read or output `.env`, API key, base_url, token, secret, or any sensitive variable.

## 3. Manifest preflight checks

| check_item | required_state | current_preparation_status |
|---|---|---|
| frozen manifest exists | `results_v3/final_min030_stage_result/v3_1_full_sample_manifest_frozen.md` | `NEEDS_CONFIRMATION before execution` |
| sample_count | 30 | confirmed from frozen manifest materials |
| duplicate IDs | none | confirmed from freeze check materials |
| hold IDs excluded | `QV3_017,QV3_018,QV3_020,QV3_028,QV3_029` absent | confirmed from frozen policy materials |
| `P30_NEW_02` excluded | yes | confirmed from frozen policy materials |
| `P30_NEW_02R` included and replacement-labeled | yes | confirmed from frozen policy materials |
| candidate-only / candidate-derived labels retained | yes | confirmed from frozen manifest materials |
| official-overlap labels retained | yes | confirmed from frozen manifest materials |
| risk carryover tags retained | yes | confirmed from frozen manifest materials |

## 4. Runner and input checks

| check_item | required_state | current_preparation_status |
|---|---|---|
| runner path exists | `run_evidence_constrained_path_tests_v3.py` exists and intended arguments are known | `NEEDS_CONFIRMATION`; no command was run in this step |
| required input TSV exists | a runner-compatible full TSV matching the frozen 30-row manifest exists | `NEEDS_CONFIRMATION`; may require separate authorized TSV generation |
| existing 30q candidate TSV | candidate TSV may be used only if explicitly approved as the runner input | `NEEDS_CONFIRMATION`; do not assume it is the full TSV |
| manifest-to-runner-compatible input | if needed, generated in a separate authorized step | `NEEDS_SEPARATE_AUTHORIZATION` |

## 5. Execution authorization checks

| check_item | required_state |
|---|---|
| dry-run execution | requires separate user authorization |
| API | must not be run during dry-run preparation |
| full | must not be run during dry-run preparation |
| runner | must not be run during dry-run preparation |
| state cases | must not be run during dry-run preparation |
| manual scoring | must not be run during dry-run preparation |
| `.env` | must not be read |
| command draft | must not be executed |

## 6. Preflight conclusion

The frozen manifest side is prepared for review, but runner arguments and runner-compatible full TSV input remain `NEEDS_CONFIRMATION`. This checklist supports command preparation only and does not authorize execution.
