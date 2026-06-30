# v3.1 full dry-run runner parameter analysis

## 1. Scope

This file documents static analysis of `run_evidence_constrained_path_tests_v3.py` for future full dry-run execution. It does not execute the runner.

## 2. No experimental command statement

No API, dry-run, runner, full, state cases, manual scoring, or Python runner command was executed. No code, TSV source, official question bank, triples, reasoning paths, or knowledge source was modified. No `.env`, API key, base_url, token, secret, or sensitive variable was read or output.

## 3. Confirmed runner entry and defaults

| item | observed_state |
|---|---|
| runner path | `run_evidence_constrained_path_tests_v3.py` |
| default questions | `aquaculture_questions_v3.tsv` |
| default triples | `aquaculture_triples_v3.tsv` |
| default paths | `aquaculture_reasoning_paths_v3.md` |
| default output | `results_v3/question_evidence_constrained_results_full.md` |
| async entry | `main()` calls `asyncio.run(async_main())` |

## 4. Confirmed relevant CLI parameters

| parameter | purpose | planned full dry-run use |
|---|---|---|
| `--questions` | question TSV path | use derived full TSV |
| `--triples` | triples TSV path | use `aquaculture_triples_v3.tsv` |
| `--paths` | reasoning paths file | use `aquaculture_reasoning_paths_v3.md` |
| `--output` | output markdown path | use full dry-run output path |
| `--limit` | limit selected rows | not needed because TSV has 30 rows |
| `--start-index` | one-based starting row | default `1` |
| `--dataset-split` | filter by dataset split | not used because derived TSV has no `dataset_split` column |
| `--sample-ids` | comma-separated sample IDs after normal filters | use explicit 30 frozen sample IDs |
| `--top-k-triples` | triple retrieval top-k | default `10`, unless user revises |
| `--top-k-paths` | reasoning path top-k | default `4`, unless user revises |
| `--min-rerank-score` | minimum rerank score after topic rerank | use prior v3.1 value `0.30` |
| `--dry-run` | build retrieval context, allowed IDs, prompts without model API | required |
| `--retry-on-invalid-ids` | retry on invalid evidence IDs | include to match v3.1 prior dry-run command pattern |
| `--max-id-retry` | max ID retry attempts | use `1` |
| `--promptfix-targeted-v3-1` | targeted v3.1 constraints | include to match prior v3.1 dry-run command pattern |
| `--promptfix-micro-v3-1` | v3.1 microfix constraints | include |
| `--promptfix-micro-v3-1-v2` | v3.1 microfix-v2 constraints | include |
| `--promptfix-micro-v3-1-v3` | v3.1 microfix-v3 constraints | include |
| `--evidence-traceability-gate-v3-1` | evidence traceability and boundary-question gate | include |
| `--skip-dotenv` | do not load values from `.env` | include as explicit boundary |

## 5. Dry-run and API behavior

Static runner inspection shows:

- in dry-run mode, the runner sets the answer to a dry-run placeholder and does not call `llm_complete`;
- `load_dotenv()` and `require_env()` are inside `if not args.dry_run`;
- therefore `--dry-run` skips API environment loading and API key requirements;
- `--skip-dotenv` is still included in the draft command to make the no-`.env` boundary explicit.

## 6. Sample ID field mapping

The runner reads TSV rows with `csv.DictReader` through `read_questions()`. It uses:

- `question_id` as the sample ID field;
- `question` as the required visible question text;
- visible optional fields: `question_id`, `dataset_split`, `question_type`, `primary_question_type`, `difficulty`, `question`, `safety_instruction`.

The derived full TSV contains `question_id` and `question`, so it is compatible for dry-run preparation. The command draft does not use `--dataset-split`.

## 7. Topic hints, rerank, promptfix, and gate

| feature | observed_state | draft handling |
|---|---|---|
| topic hints | runner calls `topic_hints_for_record()` and base topic-hint logic | enabled by normal runner flow |
| rerank | runner uses topic rerank and accepts `--min-rerank-score` | draft uses `--min-rerank-score 0.30` |
| promptfix | runner exposes targeted and microfix v3.1 flags | draft includes all prior v3.1 promptfix flags |
| evidence traceability gate | runner exposes `--evidence-traceability-gate-v3-1` | draft includes the gate |
| retry | runner exposes `--retry-on-invalid-ids` and `--max-id-retry` | draft includes retry with max 1 |

## 8. Parameter conclusion

Runner parameters are resolved for a future user-authorization step. The command remains draft-only and must not be executed until the user explicitly authorizes full dry-run execution.
