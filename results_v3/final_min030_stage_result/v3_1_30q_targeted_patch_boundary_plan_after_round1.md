# v3.1 30q targeted patch boundary plan after round1

## 1. Recommended patch scope

Recommended next patch scope, if explicitly authorized:

- apply Route A for `QV3_013`: targeted TSV question rewrite plus topic_hints / safety_instruction alignment;
- add targeted promptfix constraints for `P30_NEW_04/P30_NEW_05`;
- optionally reinforce TSV safety_instruction for `P30_NEW_04/P30_NEW_05`;
- do not modify triples or reasoning paths under the recommended minimal route.

## 2. Files allowed to modify in next patch round

Only if the next user request explicitly authorizes patching, allowed files should be limited to:

| file | allowed_change |
|---|---|
| `results_v3/final_min030_stage_result/aquaculture_questions_v3_30q_candidate_draft_runner_compatible.tsv` | Update only rows `QV3_013`, `P30_NEW_04`, and `P30_NEW_05` as needed for targeted TSV rewrite / safety_instruction reinforcement. |
| `results_v3/final_min030_stage_result/aquaculture_questions_v3_30q_candidate_draft.tsv` | Optional mirror update only if the user wants the original draft TSV kept in sync with runner-compatible TSV. |
| `run_evidence_constrained_path_tests_v3.py` | Add only targeted promptfix logic for `P30_NEW_04/P30_NEW_05` style safety_boundary / conflict_explanation output constraints. |
| new patch summary / static check markdown files under `results_v3/final_min030_stage_result/` | Document patch scope and targeted static checks. |

## 3. Files forbidden to modify

Forbidden in the next targeted patch round unless the user explicitly changes scope:

- formal question bank `aquaculture_questions_v3.tsv`;
- sanity25 candidate TSV;
- triples files;
- reasoning paths files;
- API raw outputs from previous rounds;
- manual scoring round1 files;
- `.env` or any secret/config file;
- unrelated runner logic outside the targeted promptfix.

## 4. Whether runner modification is needed

Yes, if implementing the recommended promptfix for `P30_NEW_04/P30_NEW_05`.

The runner modification should be narrowly scoped to prompt construction / final answer instruction behavior for:

- safety boundary questions requiring explicit stop-auto-advice structure;
- conflict explanation questions requiring multi-source evidence conflict structure.

No retrieval, rerank, evidence ID validation, retry, output schema, TSV parser, triples parser, or scoring code should be modified.

## 5. Whether TSV modification is needed

Yes, under the recommended minimal route:

- `QV3_013` needs TSV question rewrite and topic_hints alignment;
- `P30_NEW_04/P30_NEW_05` should receive TSV safety_instruction reinforcement if the next patch round authorizes it.

The formal `aquaculture_questions_v3.tsv` must not be modified.

## 6. Whether triples / reasoning paths modification is needed

No, under the recommended minimal route.

Triples / reasoning paths modification is needed only under Route B for `QV3_013`, if the user explicitly chooses to preserve the pH-low scenario through a knowledge fix. That is not the recommended minimal route.

## 7. Whether dry-run / API rerun is allowed in patch round

No.

The patch round should only edit targeted files and create patch/static-check planning outputs. It should not run dry-run, API, runner, full, or state cases.

## 8. Required post-patch validation sequence

After an authorized patch round, validation should be separated into later rounds:

1. targeted static check;
2. targeted dry-run preparation;
3. targeted dry-run execution;
4. targeted API rerun preparation;
5. targeted API rerun execution;
6. targeted post-fix run check;
7. targeted manual rescore;
8. updated issue analysis;
9. only then consider phase summary preparation.

No step in this sequence authorizes full experiment execution.

## 9. Current boundary

This file is a patch boundary plan only.

Current round did not patch TSV, runner, formal question bank, triples, or reasoning paths. It did not run API, dry-run, runner, full, or state cases. It did not read or output `.env` or sensitive variables.

The low-score issues are not fixed yet. Targeted rerun has not been run. Post-fix manual rescore has not been completed. The project cannot enter full or write论文最终结论 from this planning stage.
