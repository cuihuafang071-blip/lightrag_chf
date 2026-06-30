# v3.1 full dry-run execution authorization readiness decision

## 1. Scope

This file decides whether current preparation can move to user authorization for full dry-run execution. It does not execute dry-run.

## 2. No experimental command statement

No API, dry-run, runner, full, state cases, manual scoring, or Python runner command was executed. No code, official question bank, triples, reasoning paths, or knowledge source was modified. No `.env`, API key, base_url, token, secret, or sensitive variable was read or output.

## 3. Prepared inputs

| item | status |
|---|---|
| frozen manifest | prepared |
| runner-compatible full TSV | prepared: `results_v3/final_min030_stage_result/aquaculture_questions_v3_full_frozen_manifest_runner_compatible.tsv` |
| sample_count | 30 |
| duplicate IDs | none |
| hold IDs | excluded as sample IDs |
| `P30_NEW_02` | excluded |
| `P30_NEW_02R` | included and replacement-labeled |
| official-overlap reporting labels | 15 retained |
| candidate-only / candidate-derived reporting labels | 15 retained |
| risk carryover tags | retained in manifest/check documentation |

## 4. Runner parameters

| parameter_area | status |
|---|---|
| runner path | resolved: `run_evidence_constrained_path_tests_v3.py` |
| dry-run flag | resolved: `--dry-run` |
| input TSV parameter | resolved: `--questions` |
| output path parameter | resolved: `--output` |
| sample ID field | resolved: `question_id` |
| sample ID filter | resolved: `--sample-ids` with 30 frozen IDs |
| no-API / no-dotenv boundary | resolved: `--dry-run --skip-dotenv` |
| evidence traceability gate | resolved: `--evidence-traceability-gate-v3-1` |
| topic hints | handled by runner topic-hint flow |
| rerank | resolved: `--min-rerank-score 0.30` |
| promptfix | resolved: `--promptfix-targeted-v3-1`, `--promptfix-micro-v3-1`, `--promptfix-micro-v3-1-v2`, `--promptfix-micro-v3-1-v3` |
| retry | resolved: `--retry-on-invalid-ids --max-id-retry 1` |

## 5. Remaining unresolved items

No unresolved input or command parameters remain for the dry-run execution authorization decision.

The next step still requires user authorization before any command can be executed.

## 6. Readiness decision

Decision: `Can proceed to user authorization for full dry-run execution, not API/full execution.`

This means the project can ask the user to authorize the dry-run command execution in a separate step. It does not mean the dry-run has run, passed, or produced output.

## 7. Still forbidden until separately authorized

- Do not run API.
- Do not run full.
- Do not run state cases.
- Do not run manual scoring.
- Do not claim full is authorized, run, or passed.
- Do not claim the evidence-constrained path is stable.
- Do not write final paper conclusions.

## 8. Boundary

Even if the user later authorizes dry-run execution, that authorization should cover dry-run execution only. API execution, full execution, and manual scoring require separate later stages.
