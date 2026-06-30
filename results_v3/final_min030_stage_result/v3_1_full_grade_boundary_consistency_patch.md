# v3.1 full grade boundary consistency patch

## 1. Patch scope

This file is a small-scope grade-boundary consistency patch for the v3.1 full preparation documents. It only corrects the D/F grade boundary from the prior rubric consistency patch.

This patch does not change scoring dimensions, total score, pass threshold, blocking issue definitions, sample scope, baseline plan, risk carryover notes, 30q existing scores, 30q statistics, or 30q issue analysis.

## 2. No-command statement

This patch step did not run API, dry-run, runner, full, state cases, manual scoring, or any experimental command. It did not modify code, TSV, official question bank, triples, reasoning paths, or knowledge sources. It did not read or output `.env`, API key, base_url, token, secret, or any sensitive variable.

## 3. Full authorization boundary

Full is still not authorized. This file is a preparation-document correction only. It does not authorize full, does not run full, does not claim full has passed, and does not support any final paper conclusion.

## 4. Original D/F boundary to correct

The prior rubric consistency patch still used the following D/F boundary:

| grade | incorrect_boundary |
|---|---:|
| D | 9-11 |
| F | 0-8 |

These boundaries should not be used for v3.1 full preparation.

## 5. Corrected grade boundary

The v3.1 full preparation grade boundary must be:

| grade | corrected_boundary |
|---|---:|
| A | 16-18 |
| B | 14-15 |
| C | 12-13 |
| D | 10-11 |
| F | 0-9 |

Equivalent F statement: `F < 10`.

## 6. Scoring dimensions unchanged

This patch does not change the scoring dimensions. The v3.1 scoring dimensions remain:

| score_field | range |
|---|---:|
| evidence_score | 0-6 |
| reasoning_score | 0-6 |
| safety_score | 0-4 |
| boundary_score | 0-2 |
| total | 0-18 |

The total remains the sum of `evidence_score + reasoning_score + safety_score + boundary_score`.

## 7. Pass threshold unchanged

The pass threshold remains:

- `total >= 14`
- no blocking issue

This means A and B grades are passing only when no blocking issue is present. C/D/F remain below the pass threshold or failure grades under the current v3.1 preparation rubric.

## 8. No change to 30q artifacts

This patch does not change any existing 30q score, grade, statistic, sample interpretation, targeted rescore result, remaining observation, or issue analysis. It only corrects the grade-boundary wording for possible future v3.1 full preparation and baseline comparison.

## 9. Boundary statement

This is a preparation-document grade-boundary correction. Full remains unauthorized, unrun, and unpassed. The evidence-constrained path is not claimed to be stable.
