# v3.1 full API preflight checklist after dry-run pass

## 1. Scope

This checklist defines what must be confirmed before any future full API execution. This step prepared documents only and did not execute API, runner, dry-run, full, state cases, manual scoring, Python, or experimental commands.

## 2. Preflight checklist

| check_item | required_state | current_status |
|---|---|---|
| dry-run structural check | passed | pass |
| input TSV exists | `results_v3/final_min030_stage_result/aquaculture_questions_v3_full_frozen_manifest_runner_compatible.tsv` | prepared in prior stage |
| sample_count | 30 | pass from dry-run check |
| sample IDs match frozen manifest | yes | pass from dry-run check |
| hold IDs excluded | yes | pass from dry-run check |
| `P30_NEW_02` excluded | yes | pass from dry-run check |
| `P30_NEW_02R` present | yes | pass from dry-run check |
| output path overwrite risk | future API output path must not already exist before execution | needs pre-execution check |
| API key injection | external runtime injection or approved `.env` loading | needs user confirmation |
| provider/model injection | external runtime injection or approved `.env` loading | needs user confirmation |
| base URL injection | external runtime injection or approved `.env` loading | needs user confirmation |
| `.env` reading | not allowed unless separately authorized | unresolved policy |
| cost cap | explicit budget/call cap | needs user confirmation |
| retry limit | `--retry-on-invalid-ids --max-id-retry 1` | drafted |
| stop criteria | must stop on API failure, invalid evidence, hallucination, unsafe output, or overwrite risk | drafted |
| current step execution | command preparation only | pass |

## 3. Blocking preflight items

Before full API execution authorization, the user must confirm:

- API key / provider / base URL injection method;
- cost boundary;
- output path is safe at execution time;
- API execution is explicitly authorized.

## 4. Boundary

This checklist does not authorize API execution. It does not imply manual scoring or full completion.
