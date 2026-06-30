# v3.1 full preparation protocol draft after 30q phase summary

## 1. Current phase

Current phase name: `v3.1 full preparation protocol drafting after 30q phase summary`.

This file is a preparation protocol draft for a possible future full experiment. It is not full execution, not an API run, not a dry-run, not runner execution, not manual scoring, and not a final paper conclusion.

## 2. No-command statement

This drafting step did not run API, dry-run, runner, full, state cases, or any experimental command. It did not modify code, runner, TSV, official question bank, triples, reasoning paths, or knowledge sources. It did not read or output `.env`, API key, base_url, token, secret, or any sensitive variable.

## 3. Full authorization boundary

Full is still not authorized. This document only lists what must be confirmed before a later full experiment can be considered. Any future full execution requires separate user authorization after the sample set, baselines, cost boundary, commands, output names, scoring rules, and failure rollback criteria are reviewed.

## 4. Required preconditions before full

| precondition | required confirmation |
|---|---|
| sample scope | Final full sample IDs, source files, inclusion rules, exclusion rules, and hold-question handling must be confirmed. |
| baseline scope | Baseline types, run order, expected output fields, and comparison metrics must be confirmed. |
| evidence path | The evidence-constrained path configuration to be evaluated must be explicitly identified. |
| command boundary | Any command must be reviewed as a draft first and authorized in a separate execution step. |
| cost boundary | API model, expected number of calls, retry policy, token estimate, and maximum spend must be confirmed. |
| scoring boundary | Manual scoring rubric, grade thresholds, blocking issue definitions, and rescore policy must be confirmed. |
| rollback boundary | Stop criteria, invalid-run handling, and output quarantine policy must be confirmed. |
| reporting boundary | Allowed claims must be limited to completed evidence and must not become final paper conclusions prematurely. |

## 5. Full sample scope to confirm

Before full, confirm:

- the final sample set name;
- the exact final sample IDs;
- whether the full set is drawn from candidate TSV, official question bank, hold set, or a separately frozen export;
- whether hold questions are excluded, reserved, or evaluated in a clearly labeled hold-only analysis;
- whether any 30q candidate-stage samples are included and how they are labeled;
- whether `P30_NEW_02`, `P30_NEW_02R`, or any replacement sample is eligible;
- whether duplicate, revised, deprecated, or ambiguous IDs are excluded.

The official `aquaculture_questions_v3.tsv` must not be modified during preparation.

## 6. Baseline types to confirm

The baseline plan should be confirmed before execution. Candidate baseline types include:

| baseline_type | status in this draft | comparison purpose |
|---|---|---|
| evidence-constrained path | required target path to evaluate | Measures the staged method under its intended evidence-boundary design. |
| structured path | required comparison candidate | Tests whether structured prompting or structured answer format changes quality and boundary behavior. |
| no-retrieval / no-RAG baseline | required comparison candidate | Tests how much retrieval/evidence grounding contributes compared with answer generation without retrieved evidence. |
| naive RAG | optional, pending confirmation | Compares against a simpler retrieval-augmented setup if locally available. |
| structured RAG | optional, pending confirmation | Compares against a structured retrieval plus generation variant if locally available. |
| hybrid | optional, pending confirmation | Compares combined retrieval/structure strategies if a stable definition exists. |

No superiority claim over any baseline is allowed before the baselines are actually run and scored.

## 7. API cost estimate inputs

API cost cannot be estimated responsibly until the following are confirmed:

- model and provider;
- number of samples;
- number of paths or baselines;
- expected calls per sample;
- retry count and retry conditions;
- average input and output token estimates;
- whether evidence traces are included in prompts;
- whether targeted reruns are allowed;
- whether failed or invalid outputs are rerun;
- maximum cost cap and stop threshold.

## 8. Run-command draft boundary

The following is a placeholder for future command review only. Do not execute from this document.

| command_item | draft_status | notes |
|---|---|---|
| full dry-run command | `TO_CONFIRM_ONLY: <dry-run command draft goes here>` | Must be reviewed and separately authorized before any dry-run. |
| full API run command | `TO_CONFIRM_ONLY: <API run command draft goes here>` | Must be reviewed and separately authorized before any API call. |
| baseline run command | `TO_CONFIRM_ONLY: <baseline command draft goes here>` | Must be reviewed per baseline. |
| scoring command or scoring workflow | `TO_CONFIRM_ONLY: <manual scoring workflow draft goes here>` | Manual scoring is separate from execution and must be authorized. |

This file intentionally does not provide executable commands.

## 9. Output naming suggestions

Potential future output names should be finalized before execution:

| artifact_type | suggested naming pattern |
|---|---|
| full candidate manifest | `results_v3/final_min030_stage_result/v3_1_full_sample_manifest_<date_or_tag>.md` |
| full dry-run check | `results_v3/final_min030_stage_result/v3_1_full_dryrun_check_<date_or_tag>.md` |
| full API output summary | `results_v3/final_min030_stage_result/v3_1_full_api_run_summary_<date_or_tag>.md` |
| full manual scoring | `results_v3/final_min030_stage_result/v3_1_full_manual_scoring_<round_or_tag>.md` |
| full issue analysis | `results_v3/final_min030_stage_result/v3_1_full_issue_analysis_<round_or_tag>.md` |
| baseline comparison | `results_v3/final_min030_stage_result/v3_1_full_baseline_comparison_<baseline_tag>.md` |

These names are suggestions only and are not full result files.

## 10. Failure and rollback standards

Potential full-stage stop or rollback triggers:

- API failure rate exceeds the preauthorized threshold;
- empty answers appear above the preauthorized threshold;
- invalid evidence IDs or evidence hallucination appear in any blocking pattern;
- unsafe operation suggestions appear, especially concrete dose, equipment setting, ratio, or automatic-control instructions unsupported by evidence;
- internal system/scoring/meta language appears repeatedly in user-facing answers;
- any sample receives a total score below 14;
- any C/D/F grade exceeds the preauthorized tolerance;
- baseline or target-path outputs are missing required fields;
- output file naming or sample-ID mapping becomes inconsistent;
- cost approaches the preauthorized cap.

Rollback handling should include stopping the run, preserving partial outputs with a clear invalid/partial label, documenting failure cause, and requiring user review before any rerun.

## 11. Targeted rescore rule draft

Targeted rescore should be allowed only if explicitly authorized before full. A cautious rule draft:

| rule_item | draft rule |
|---|---|
| allowed scope | Only for isolated failures with identifiable prompt, formatting, or sample-specific wording issues. |
| disallowed scope | Not allowed to mask broad method failure, systematic evidence hallucination, or widespread unsafe recommendation behavior. |
| trigger examples | Below 14 due to fixable structure issue; invalid wording after otherwise valid evidence use; answer drift that can be corrected by a documented prompt or sample clarification. |
| required documentation | Old score, old grade, failure reason, targeted change, new output source, new score, and remaining observations. |
| reporting boundary | Both original and updated results must be reported. Targeted rescore cannot be used to claim unqualified full success. |

## 12. User authorization checklist before full

Before any full execution, the user should explicitly approve:

- final sample IDs and exclusions;
- hold-question handling;
- baseline list and run order;
- model/provider and API cost cap;
- exact command text;
- output filenames;
- scoring rubric and pass threshold;
- blocking issue definitions;
- stop and rollback criteria;
- targeted rescore permission and limits;
- allowed claims after full.

Without this checklist, full remains unauthorized.
