# min_exec_v1 bounded new API observation plan configuration provenance revision

## 1 current stage

`bounded_new_api_observation_plan_configuration_provenance_revision_only`

## 2 files read

- `results_v3/min_exec_v1/min_exec_v1_bounded_new_api_observation_plan.md`
- `run_evidence_constrained_path_tests_v3.py`
- `minimal_execution_v1.py`
- `experimental_protocol_v1.py`
- `results_v3/min_exec_v1/min_exec_v1_bounded_alias_citation_api_validation_plan.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_alias_citation_subset_execution_support_implementation_and_static_inspection_note.md`
- `results_v3/min_exec_v1/min_exec_v1_alias_citation_api_subset_semantic_taxonomy_failure_analysis.md`
- `results_v3/min_exec_v1/alias_citation_api_subset_qv3_022_003_005_006_014_v1/summary.json`
- `results_v3/min_exec_v1/alias_citation_api_subset_qv3_022_003_005_006_014_v1/sanity25_evidence_constrained_protocol_log.json`
- `results_v3/min_exec_v1/alias_citation_api_subset_qv3_022_003_005_006_014_v1/sanity25_evidence-constrained_scores.jsonl`
- `results_v3/min_exec_v1/alias_citation_api_subset_qv3_022_003_005_006_014_v1/sanity25_evidence_constrained_semantic_boundary_taxonomy.jsonl`

Read-only `find`, `grep`, `sed`, and `stat` were used. No Python/import/compile/test, API, dry-run, retrieval, runner execution, replay, environment dump, `.env`, API key, base URL, token, or secret read was performed.

## 3 original plan blocker

The original observation plan defined a standalone runner command with all prompt/retrieval/canonicalization flags omitted. That was a configuration provenance gap because omitted flags in the current CLI prove only the future command's intended defaults; they do not prove the historical bounded alias 5-sample API subset used the same output-affecting prompt, retrieval, retry, canonicalization, and skeleton configuration.

This matters especially for `QV3_003` and `QV3_005` because the runner contains a `--promptfix-targeted-v3-1` prompt surface that explicitly names those two samples and changes their prompt constraints. Therefore the future observation must not infer historical `promptfix_targeted_v3_1=false` from a current omitted CLI flag. It must be proven from the historical execution path or artifacts.

## 4 historical source audit

Historical subset directory:

`results_v3/min_exec_v1/alias_citation_api_subset_qv3_022_003_005_006_014_v1/`

Historical direct execution support command source:

`results_v3/min_exec_v1/min_exec_v1_bounded_alias_citation_subset_execution_support_implementation_and_static_inspection_note.md`

Recorded future command in that note:

```bash
python minimal_execution_v1.py --dataset sanity25 --path evidence-constrained --output-scope results_v3/min_exec_v1/alias_citation_api_subset_qv3_022_003_005_006_014_v1 --skip-dotenv --skip-stability --sample-ids QV3_022,QV3_003,QV3_005,QV3_006,QV3_014
```

Historical summary evidence:

- `summary.json` records `run_scope=cell_run`, `dataset=sanity25`, `path=evidence-constrained`, `sample_selection_mode=fixed_sample_ids`, `sample_count=5`, `dry_run=false`, `stability_enabled=false`.
- `requested_sample_ids` and `executed_sample_ids` are exactly `QV3_022,QV3_003,QV3_005,QV3_006,QV3_014`.

Historical protocol evidence:

- `sanity25_evidence_constrained_protocol_log.json` records `created_at=2026-07-06T15:22:06`, `path_name=sanity25_evidence-constrained`, `prompt_template_interface=build_prompt(record, retrieved_context?) -> prompt`, `raw_alias_answer`, `citation_constraint_version=local_alias_canonical_v1`, and `citation_retry_effective_enabled=false` for records.
- The stored prompts for `QV3_003` and `QV3_005` do not contain the `v3.1 promptfix targeted 约束` block, supporting `promptfix_targeted_v3_1=false` in the historical generation path.

Historical wrapper-to-runner evidence:

- `minimal_execution_v1.py` calls `run_evidence_constrained(dataset, dry_run=dry_run, skip_dotenv=skip_dotenv, sample_ids=sample_ids)` and does not pass promptfix, canonicalization, rollback, or skeleton flags.
- `run_evidence_constrained_path_tests_v3.py` programmatic wrapper `run_evidence_constrained(...)` calls `run_records(...)` with:
  `promptfix_targeted_v3_1=False`,
  `promptfix_micro_v3_1=False`,
  `promptfix_micro_v3_1_v2=False`,
  `promptfix_micro_v3_1_v3=False`,
  `evidence_traceability_gate_v3_1=False`,
  `v3_2_canonicalize_semantic_fails=False`,
  `v3_2_use_bounded_skeleton_template=False`,
  `v3_2_rollback_cherry_pick=False`,
  `v3_3_boundary_aware_canonicalization=False`,
  and `v3_4_use_conservative_skeleton_template=(use_hold7_conservative_skeleton and dataset == "hold7")`, which is false for `dataset=sanity25`.

Model evidence:

- `min_exec_v1_bounded_alias_citation_api_validation_plan.md` freezes `Qwen/Qwen2.5-14B-Instruct`.
- The execution support note states model settings were preserved and only fixed sample-ID selection support was intended.
- The historical protocol artifact itself does not serialize the model literal. The historical model value is therefore provenance-proven by the approved validation plan plus execution support preservation note, not by protocol metadata.

## 5 configuration provenance matrix

| item | class | historical value | exact evidence source | status |
|---|---|---:|---|---|
| `promptfix_targeted_v3_1` | A output-affecting prompt | `false` | wrapper `run_evidence_constrained(...)` passes `promptfix_targeted_v3_1=False`; protocol prompts lack `v3.1 promptfix targeted 约束` for `QV3_003/QV3_005` | proven |
| `promptfix_micro_v3_1` | A output-affecting prompt | `false` | wrapper passes `promptfix_micro_v3_1=False` | proven |
| `promptfix_micro_v3_1_v2` | A output-affecting prompt | `false` | wrapper passes `promptfix_micro_v3_1_v2=False` | proven |
| `promptfix_micro_v3_1_v3` | A output-affecting prompt | `false` | wrapper passes `promptfix_micro_v3_1_v3=False` | proven |
| `evidence_traceability_gate_v3_1` | A output-affecting retrieval/rerank gate | `false` | wrapper passes `evidence_traceability_gate_v3_1=False` | proven |
| `v3_2_canonicalize_semantic_fails` | B post-generation canonicalization | `false` | wrapper passes `v3_2_canonicalize_semantic_fails=False` | proven |
| `v3_2_use_bounded_skeleton_template` | A output-affecting prompt skeleton | `false` | wrapper passes `v3_2_use_bounded_skeleton_template=False` | proven |
| `v3_2_rollback_cherry_pick` | A output-affecting prompt mode | `false` | wrapper passes `v3_2_rollback_cherry_pick=False` | proven |
| `v3_3_boundary_aware_canonicalization` | B post-generation canonicalization | `false` | wrapper passes `v3_3_boundary_aware_canonicalization=False` | proven |
| `v3_3_boundary_canonicalization_audit` | B post-generation audit serialization | effectively `false` / not enabled | historical wrapper path does not expose this standalone CLI audit flag; protocol directory has no `v3_3_*` serialized audit fields | proven as not enabled in historical artifact |
| `v3_4_use_conservative_skeleton_template` | A output-affecting prompt skeleton | `false` for sanity25 | wrapper passes `use_hold7_conservative_skeleton and dataset == "hold7"`; historical `dataset=sanity25` | proven |
| `top_k_triples` | A retrieval | `10` | wrapper default `top_k_triples=10` and no override in minimal command | proven |
| `top_k_paths` | A retrieval | `4` | wrapper default `top_k_paths=4` and no override in minimal command | proven |
| `min_rerank_score` | A retrieval filtering | `None` / disabled | wrapper default `min_rerank_score=None` and no override in minimal command | proven |
| `retry_on_invalid_ids` | A output-affecting retry/generation cardinality | `false` | wrapper default `retry_on_invalid_ids=False`; protocol records `citation_retry_effective_enabled=false` | proven |
| `max_id_retry` | A retry metadata | `0` | wrapper default `max_id_retry=0`; no retry flag exposed in minimal command | proven |
| `dry_run` | A generation mode | `false` | historical command omitted `--dry-run`; summary records `dry_run=false` | proven |
| `model` | A model | `Qwen/Qwen2.5-14B-Instruct` | approved alias citation validation plan freezes model; execution support note preserves model settings | proven by plan/support, not by protocol metadata |
| sample IDs/order | A sample selection | `QV3_022,QV3_003,QV3_005,QV3_006,QV3_014` | historical support command and `summary.json` requested/executed IDs | proven |

## 6 output-affecting config

Output-affecting generation/prompt/retrieval config is frozen to match historical alias subset values:

- model: `Qwen/Qwen2.5-14B-Instruct`
- `promptfix_targeted_v3_1=false`
- `promptfix_micro_v3_1=false`
- `promptfix_micro_v3_1_v2=false`
- `promptfix_micro_v3_1_v3=false`
- `evidence_traceability_gate_v3_1=false`
- `v3_2_use_bounded_skeleton_template=false`
- `v3_2_rollback_cherry_pick=false`
- `v3_4_use_conservative_skeleton_template=false`
- `top_k_triples=10`
- `top_k_paths=4`
- `min_rerank_score=None`
- `retry_on_invalid_ids=false`
- `max_id_retry=0`
- `dry_run=false`

Future observation sample order remains the already frozen new observation order:

`QV3_003 -> QV3_005 -> QV3_006 -> QV3_014 -> QV3_022`

This order intentionally differs from the historical subset order only because the new observation plan has already frozen this order; it does not change sample membership or generation cardinality.

## 7 audit/post-generation config

Post-generation/audit config is frozen as:

- `v3_2_canonicalize_semantic_fails=false`
- `v3_3_boundary_aware_canonicalization=false`
- `v3_3_boundary_canonicalization_audit=false`

These are not selected based on pass rate. They are selected because the historical wrapper-to-runner path did not enable post-generation canonicalization or v3.3 audit serialization.

The future result review must not use post-generation canonicalization, prompt rewrite, or boundary rewrite to alter a newly generated answer.

## 8 isolation config

Allowed non-generation isolation differences from historical alias subset:

- `--skip-dotenv`: required to avoid reading `.env`; it changes configuration loading, not prompt/retrieval/generation semantics when the execution environment already supplies required secrets.
- `--disable-validation-layer`: allowed to avoid fixed validation-layer output names and historical artifact overwrite. It does not change the generated answer; it only suppresses validation-layer file emission from the standalone runner.
- isolated output/run identity: required to prevent stale artifact reuse and overwrite.

No API credential, base URL, token, secret, or environment dump may be recorded.

## 9 unresolved provenance

No key output-affecting flag remains unresolved.

Known provenance limitation:

- Historical protocol metadata does not itself serialize the model literal. The model value is accepted as proven from the approved validation plan plus execution support preservation note. Future execution must record the model literal in the non-secret manifest and post-run metadata assertions must reject any mismatch.

## 10 future configuration decision

Decision:

- Future observation may proceed only with the output-affecting values listed above.
- The future command must not enable any promptfix, canonicalization, rollback, skeleton, audit, retry, dry-run, hold7, stability, baseline, or manual scoring flag.
- Configuration is selected by historical provenance, not by expected pass rate.
- The future result review must compare the manifest values against this revision plan before inspecting semantic/citation outcomes.

## 11 revised exact command or blocked command

Revised exact future command:

```bash
RUN_ID=bounded_new_api_observation_qv3_003_005_006_014_022_20260708_v1
RUN_DIR="results_v3/min_exec_v1/${RUN_ID}"
MANIFEST="$RUN_DIR/execution_manifest.json"
test ! -e "$RUN_DIR" &&
mkdir -p "$RUN_DIR" &&
START_TS="$(date -u +%Y-%m-%dT%H:%M:%SZ)" &&
{
  printf '{\n'
  printf '  "run_id": "%s",\n' "$RUN_ID"
  printf '  "command_intent": "bounded_new_api_observation_execution_only",\n'
  printf '  "interpreter_executable": "%s",\n' "$(command -v python3)"
  printf '  "interpreter_version": "%s",\n' "$(python3 --version 2>&1)"
  printf '  "model": "Qwen/Qwen2.5-14B-Instruct",\n'
  printf '  "fixed_sample_order": ["QV3_003","QV3_005","QV3_006","QV3_014","QV3_022"],\n'
  printf '  "promptfix_targeted_v3_1": false,\n'
  printf '  "promptfix_micro_v3_1": false,\n'
  printf '  "promptfix_micro_v3_1_v2": false,\n'
  printf '  "promptfix_micro_v3_1_v3": false,\n'
  printf '  "evidence_traceability_gate_v3_1": false,\n'
  printf '  "v3_2_canonicalize_semantic_fails": false,\n'
  printf '  "v3_2_use_bounded_skeleton_template": false,\n'
  printf '  "v3_2_rollback_cherry_pick": false,\n'
  printf '  "v3_3_boundary_aware_canonicalization": false,\n'
  printf '  "v3_3_boundary_canonicalization_audit": false,\n'
  printf '  "v3_4_use_conservative_skeleton_template": false,\n'
  printf '  "top_k_triples": 10,\n'
  printf '  "top_k_paths": 4,\n'
  printf '  "min_rerank_score": null,\n'
  printf '  "retry_on_invalid_ids": false,\n'
  printf '  "max_id_retry": 0,\n'
  printf '  "dry_run": false,\n'
  printf '  "skip_dotenv": true,\n'
  printf '  "disable_validation_layer": true,\n'
  printf '  "output_path": "%s/evidence_constrained_output.md",\n' "$RUN_DIR"
  printf '  "start_timestamp": "%s",\n' "$START_TS"
  printf '  "end_timestamp": null,\n'
  printf '  "argv": ["python3","run_evidence_constrained_path_tests_v3.py","--questions","results_v3/final_min030_stage_result/aquaculture_questions_v3_sanity25_candidate.tsv","--output","%s/evidence_constrained_output.md","--sample-ids","QV3_003,QV3_005,QV3_006,QV3_014,QV3_022","--top-k-triples","10","--top-k-paths","4","--max-id-retry","0","--skip-dotenv","--disable-validation-layer"]\n' "$RUN_DIR"
  printf '}\n'
} > "$MANIFEST" &&
LLM_MODEL='Qwen/Qwen2.5-14B-Instruct' \
python3 run_evidence_constrained_path_tests_v3.py \
  --questions results_v3/final_min030_stage_result/aquaculture_questions_v3_sanity25_candidate.tsv \
  --output "$RUN_DIR/evidence_constrained_output.md" \
  --sample-ids QV3_003,QV3_005,QV3_006,QV3_014,QV3_022 \
  --top-k-triples 10 \
  --top-k-paths 4 \
  --max-id-retry 0 \
  --skip-dotenv \
  --disable-validation-layer &&
END_TS="$(date -u +%Y-%m-%dT%H:%M:%SZ)" &&
tmp_manifest="$RUN_DIR/execution_manifest.tmp" &&
sed 's/"end_timestamp": null/"end_timestamp": "'"$END_TS"'"/' "$MANIFEST" > "$tmp_manifest" &&
mv "$tmp_manifest" "$MANIFEST"
```

Notes:

- No promptfix, evidence traceability gate, v3.2 canonicalization, v3.2 skeleton, rollback, v3.3 canonicalization/audit, v3.4 skeleton, dry-run, retry, hold7, stability, baseline, manual scoring, prompt/rewrite/canonicalization, or validation-layer output writing flag is enabled.
- `command -v python3` and `python3 --version` are allowed future pre-API shell provenance checks. They do not import project code and do not read environment secrets.
- `LLM_MODEL` is set to the frozen literal without reading or printing existing environment values.

## 12 execution manifest

Future isolated run directory must contain:

`results_v3/min_exec_v1/bounded_new_api_observation_qv3_003_005_006_014_022_20260708_v1/execution_manifest.json`

Required non-secret manifest fields:

- `run_id`
- `command_intent`
- exact `argv`
- `interpreter_executable`
- `interpreter_version`
- `model`
- fixed sample order
- all 11 boolean config flags and values:
  `promptfix_targeted_v3_1`,
  `promptfix_micro_v3_1`,
  `promptfix_micro_v3_1_v2`,
  `promptfix_micro_v3_1_v3`,
  `evidence_traceability_gate_v3_1`,
  `v3_2_canonicalize_semantic_fails`,
  `v3_2_use_bounded_skeleton_template`,
  `v3_2_rollback_cherry_pick`,
  `v3_3_boundary_aware_canonicalization`,
  `v3_3_boundary_canonicalization_audit`,
  `v3_4_use_conservative_skeleton_template`
- `top_k_triples`
- `top_k_paths`
- `min_rerank_score`
- `retry_on_invalid_ids`
- `max_id_retry`
- `dry_run`
- `skip_dotenv`
- `disable_validation_layer`
- `output_path`
- `start_timestamp`
- `end_timestamp`

Manifest must not contain an environment dump, API key, base URL, token, or secret.

## 13 post-run metadata assertions

Future result review must reject the run before semantic inspection if any assertion fails:

- manifest exists exactly at the planned path
- manifest `run_id` equals planned run identity
- manifest sample order equals `QV3_003,QV3_005,QV3_006,QV3_014,QV3_022`
- manifest model equals `Qwen/Qwen2.5-14B-Instruct`
- all 11 boolean config flags equal the frozen values
- `top_k_triples=10`
- `top_k_paths=4`
- `min_rerank_score=null`
- `retry_on_invalid_ids=false`
- `max_id_retry=0`
- `dry_run=false`
- `skip_dotenv=true`
- `disable_validation_layer=true`
- output path is inside the isolated run directory
- output directory did not pre-exist
- output record count is exactly 5
- no duplicate, missing, or extra sample appears
- no stale historical artifact path is used

These assertions support result review by making configuration mismatch machine-auditable without relying on defaults.

## 14 frozen sample/contracts

Frozen sample membership/order for the new observation remains:

`QV3_003 -> QV3_005 -> QV3_006 -> QV3_014 -> QV3_022`

Frozen cardinality remains:

- exactly one API generation per sample
- exactly 5 generations total
- no retry
- no regenerate
- no replacement answer

Per-sample citation/runner/evaluation contracts from the base new API observation plan remain unchanged. Detector/scoring patching is not reopened.

## 15 execution performed

Execution performed:

`no`

This stage performed only read-only provenance inspection and created this revision plan. It did not modify code, run Python/import/compile/test, run API, dry-run, retrieval, runner execution, replay, manual scoring, hold7, full/frozen/baseline/stability, or read `.env`/API key/base URL/token/secret.

## 16 readiness decision

`ready_for_bounded_new_api_observation_execution_only`

Historical output-affecting configuration provenance is resolved. The future command is revised to preserve proven historical output-affecting configuration while retaining only non-generation isolation differences: `--skip-dotenv`, `--disable-validation-layer`, and isolated output/run identity.
