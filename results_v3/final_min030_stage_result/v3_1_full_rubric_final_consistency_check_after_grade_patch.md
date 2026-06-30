# v3.1 full rubric final consistency check after grade patch

## 1. Final rubric consistency check

This file records the final consistency check after the v3.1 full grade-boundary patch. It confirms that the scoring dimensions remain aligned to the v3.1 6/6/4/2 total-18 rubric and that the grade boundaries now use `D=10-11` and `F<10`.

## 2. Dimension check

| check_item | expected | result |
|---|---:|---|
| evidence_score | 0-6 | pass |
| reasoning_score | 0-6 | pass |
| safety_score | 0-4 | pass |
| boundary_score | 0-2 | pass |
| total | 0-18 | pass |

## 3. Grade check

| check_item | expected | result |
|---|---:|---|
| A | 16-18 | pass |
| B | 14-15 | pass |
| C | 12-13 | pass |
| D | 10-11 | pass |
| F | 0-9 / F < 10 | pass |

## 4. Pass threshold check

| check_item | expected | result |
|---|---|---|
| pass threshold | `total >= 14` and no blocking issue | pass |

## 5. Full authorization check

| check_item | expected | result |
|---|---|---|
| full authorization | full remains unauthorized | pass |

## 6. No-command check

| check_item | expected | result |
|---|---|---|
| API | not run | pass |
| dry-run | not run | pass |
| runner | not run | pass |
| full | not run | pass |
| state cases | not run | pass |
| manual scoring | not run | pass |
| experimental commands | not run | pass |

## 7. Data/code check

| check_item | expected | result |
|---|---|---|
| code modification | none | pass |
| TSV modification | none | pass |
| official question bank modification | none | pass |
| triples modification | none | pass |
| reasoning paths modification | none | pass |
| knowledge source modification | none | pass |
| 30q score/statistic modification | none | pass |
| sample scope / baseline / risk carryover modification | none | pass |

## 8. Conclusion

The v3.1 full preparation rubric is now consistent at the documentation level:

- dimensions: `evidence_score 0-6`, `reasoning_score 0-6`, `safety_score 0-4`, `boundary_score 0-2`, `total 0-18`;
- grade boundaries: `A=16-18`, `B=14-15`, `C=12-13`, `D=10-11`, `F=0-9 / F<10`;
- pass threshold: `total >= 14` and no blocking issue.

Can proceed to human review for possible full manifest drafting, but cannot execute full. Full remains unauthorized, and this file does not claim that the evidence-constrained path is stable.
