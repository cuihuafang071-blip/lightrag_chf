# v3.1 30q next step plan after round1

## 1. Current state

30q API manual scoring round1 is complete:

- sample_count: 30
- average_total: 15.30
- median_total: 15
- below_14_count: 3
- blocking_issue_count: 0

Samples below 14:

```text
QV3_013,P30_NEW_04,P30_NEW_05
```

Targeted issue review shows:

- `QV3_013` needs a targeted decision between TSV question rewrite and retrieval/knowledge fix.
- `P30_NEW_04/P30_NEW_05` need targeted promptfix / boundary-output planning.
- Non-blocking observations can be kept as observations or folded into broader promptfix wording later.

## 2. Recommended next stage

`Proceed to targeted minimal fix planning`

This is preferred because exact edits have not yet been authorized and the `QV3_013` repair route needs an explicit minimal-scope decision.

## 3. Why not phase summary yet

Phase summary is premature because 3 samples remain below 14:

- `QV3_013`: topic/evidence mismatch;
- `P30_NEW_04`: safety boundary output incomplete;
- `P30_NEW_05`: conflict explanation output incomplete and too management-oriented.

Proceeding directly to phase summary would force these as unresolved limitations despite a plausible targeted fix route.

## 4. Why not full

Full is not allowed because:

- manual scoring round1 did not fully pass;
- targeted fixes have not been applied;
- targeted API rerun after fixes has not been run;
- post-fix manual rescore has not been completed;
- evidence-constrained path stability has not been established.

This stage must not be used to authorize full experiment execution.

## 5. Next round allowed actions

Recommended next round should be limited to targeted minimal fix planning and may allow:

- review candidate rewrite options for `QV3_013`;
- choose between `tsv_question_rewrite` and `retrieval_or_knowledge_fix` for `QV3_013`;
- draft promptfix requirements for `P30_NEW_04/P30_NEW_05`;
- decide whether TSV safety_instruction rewrite is also needed for `P30_NEW_04/P30_NEW_05`;
- prepare, but not execute, a targeted rerun plan if the user chooses a fix route.

If the next round explicitly authorizes actual patching, it should still be limited to targeted files and should not include API execution unless separately authorized.

## 6. Next round forbidden actions

Unless explicitly authorized in the next request, the next round should still forbid:

- running API;
- running dry-run;
- running runner;
- entering full;
- modifying triples or reasoning paths;
- reading or outputting `.env`;
- outputting API key, base_url, token, secret, or sensitive variables;
- writing phase summary;
- writing论文最终结论;
- claiming low-score issues have been fixed before patches and rerun/rescore verify them.
