# v3.1 Hold5 Row Recovery Audit After Missing Source

## Stage Boundary

Static row-recovery audit after the previous hold5 preflight found that `aquaculture_questions_v3.tsv` did not contain the requested hold IDs.

- No API command was run in this audit step.
- No frozen30, baseline, evidence rerun, targeted rerun, targeted rescore, larger sample run, or v3.2 modification was run.
- No code, official question TSV, frozen30 TSV, triples, reasoning paths, knowledge source, sealed frozen30 result, or baseline result was modified.
- No `.env`, API key, base URL, token, or secret value was read or reported.
- This audit does not create new questions and does not write final conclusions.

## Requested Hold IDs

```text
QV3_017,QV3_018,QV3_020,QV3_028,QV3_029
```

## Search Result

| hold_id | row found | source file | row type | conflict status |
|---|---|---|---|---|
| `QV3_017` | yes | `results_v3/final_min030_stage_result/v3_1_QV3_016_QV3_030_candidate_question_bank_design.md` | candidate question-bank design row | no conflicting runnable row found |
| `QV3_018` | yes | `results_v3/final_min030_stage_result/v3_1_QV3_016_QV3_030_candidate_question_bank_design.md` | candidate question-bank design row | no conflicting runnable row found |
| `QV3_020` | yes | `results_v3/final_min030_stage_result/v3_1_QV3_016_QV3_030_candidate_question_bank_design.md` | candidate question-bank design row | no conflicting runnable row found |
| `QV3_028` | yes | `results_v3/final_min030_stage_result/v3_1_QV3_016_QV3_030_candidate_question_bank_design.md` | candidate question-bank design row | no conflicting runnable row found |
| `QV3_029` | yes | `results_v3/final_min030_stage_result/v3_1_QV3_016_QV3_030_candidate_question_bank_design.md` | candidate question-bank design row | no conflicting runnable row found |

## Non-Row References Found

Several files mention the hold IDs but do not provide an alternate runnable row definition:

- `v3_1_QV3_016_QV3_030_candidate_screening_report.md`: screening and hold labels only.
- `v3_1_30q_hold_question_handling_plan.md`: risk handling and rewrite policy only.
- `v3_1_sanity25_candidate_tsv_generation_summary.md`: exclusion summary only.
- frozen30 manifest and static checks: exclusion references only.
- knowledge migration/source verification files: slot and evidence-need references only.

These files do not conflict with the candidate question-bank design rows because they do not provide alternate TSV-compatible question rows.

## Field Compatibility

The candidate design rows contain:

```text
question_id,dataset_split,question_type,primary_question_type,difficulty,draft_question,safety_instruction,expected_key_points,evidence_readiness,source_boundary
```

The evidence-constrained runner uses visible fields:

```text
question_id,dataset_split,question_type,primary_question_type,difficulty,question,safety_instruction
```

Compatibility decision:

- `draft_question` can be mapped directly to runner field `question`;
- `expected_key_points` is not required for the runner and will not be exposed as a visible field;
- `evidence_readiness` and `source_boundary` can be retained as non-visible audit/source-status fields;
- no evidence IDs are invented.

## Recovery Decision

All five hold rows were found in one source with no conflicting runnable row source. A hold-only runner-compatible TSV can be created.

Proceed condition: **allow hold-only TSV creation**.
