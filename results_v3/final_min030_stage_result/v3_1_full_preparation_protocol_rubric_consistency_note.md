# v3.1 full preparation protocol rubric consistency note

## 1. Purpose

This note records a rubric-consistency correction for the v3.1 full preparation protocol materials after the 30q phase summary.

## 2. No-command and no-modification statement

This note did not run API, dry-run, runner, full, state cases, manual scoring, or any experimental command. It did not modify code, TSV, official question bank, triples, reasoning paths, knowledge sources, sample scope, baseline plan, or risk carryover notes. It did not read or output `.env`, API key, base_url, token, secret, or any sensitive variable.

## 3. Protocol usability status

The full preparation protocol remains generally usable as a planning document: it still correctly states that full is unauthorized, commands are draft-only, sample scope must be confirmed, baselines must be confirmed, API cost must be bounded, scoring rules must be reviewed, and stop/rollback criteria must be approved before any execution.

However, the original full scoring draft contained a rubric mismatch.

## 4. Rubric mismatch

The original scoring draft used:

| dimension | original_range |
|---|---:|
| evidence | 0-6 |
| reasoning | 0-5 |
| safety | 0-4 |
| boundary | 0-3 |
| total | 0-18 |

This does not match the v3.1 30q manual scoring table field/range convention.

## 5. Corrected v3.1 scoring rubric

The full scoring draft has been aligned to the v3.1 30q manual scoring rubric:

| dimension | corrected_range |
|---|---:|
| evidence_score | 0-6 |
| reasoning_score | 0-6 |
| safety_score | 0-4 |
| boundary_score | 0-2 |
| total | 0-18 |

The pass threshold remains `total >= 14` with no blocking issue. Grade ranges remain `A=16-18`, `B=14-15`, `C=12-13`, `D=9-11`, and `F=0-8`.

## 6. Future full and baseline comparison requirement

Any future v3.1 full run, baseline comparison, manual scoring table, issue analysis, updated scoring summary, or phase summary must use the same v3.1 rubric:

- `evidence_score`: 0-6
- `reasoning_score`: 0-6
- `safety_score`: 0-4
- `boundary_score`: 0-2
- `total`: 0-18

This shared rubric is required so target-path and baseline scores remain comparable.

## 7. Rubric-change boundary

If a future stage changes scoring dimensions, score ranges, total score, grade mapping, pass threshold, or blocking issue rules, it must be opened as a separate `v3.2 rubric change`. Such changes must not be mixed into v3.1 full preparation or v3.1 full scoring.

## 8. Authorization boundary

Full remains unauthorized. This note only documents a preparation-document correction. It does not claim that full has run, full has passed, or the evidence-constrained path is stable.
