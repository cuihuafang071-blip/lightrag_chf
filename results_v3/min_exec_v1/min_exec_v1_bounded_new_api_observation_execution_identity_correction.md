# min_exec_v1 bounded new API observation execution identity correction

## 1 current stage

`bounded_new_api_observation_execution_identity_correction_only`

## 2 original identity blocker

The prospective observation has not been executed. Its previously planned run
identity was:

`bounded_new_api_observation_qv3_003_005_006_014_022_20260708_v1`

The prospective execution will occur on or after 2026-07-09. Retaining
`20260708` in the run identity could make the run directory and manifest identity
ambiguous relative to the actual `start_timestamp`.

## 3 corrected run identity

Corrected future run identity:

`bounded_new_api_observation_qv3_003_005_006_014_022_20260709_v1`

Only the execution identity date was corrected. The `_v1` revision, sample
identity sequence, execution purpose, and all configuration contracts are
unchanged.

## 4 corrected derived paths

Corrected future run directory:

`results_v3/min_exec_v1/bounded_new_api_observation_qv3_003_005_006_014_022_20260709_v1/`

Derived manifest path:

`results_v3/min_exec_v1/bounded_new_api_observation_qv3_003_005_006_014_022_20260709_v1/execution_manifest.json`

Derived output path:

`results_v3/min_exec_v1/bounded_new_api_observation_qv3_003_005_006_014_022_20260709_v1/evidence_constrained_output.md`

`RUN_DIR`, `MANIFEST`, manifest `output_path`, manifest `argv` output value, and
runner `--output` remain mechanically derived from the corrected `RUN_ID`.

## 5 corrected exact future command

```bash
RUN_ID=bounded_new_api_observation_qv3_003_005_006_014_022_20260709_v1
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

This command is identical to the configuration provenance revision command except
for `RUN_ID` and values derived from `RUN_ID`.

## 6 frozen configuration confirmation

The following remain frozen and unchanged:

- future model: `Qwen/Qwen2.5-14B-Instruct`;
- model selection basis:
  `current frozen main experimental model / approved experimental protocol`;
- sample order:
  `QV3_003 -> QV3_005 -> QV3_006 -> QV3_014 -> QV3_022`;
- exactly one generation per sample and exactly five generations total;
- no retry, regeneration, or replacement;
- all 11 boolean configuration values;
- `top_k_triples=10`;
- `top_k_paths=4`;
- `min_rerank_score=None`;
- `retry_on_invalid_ids=false`;
- `max_id_retry=0`;
- `dry_run=false`;
- `skip_dotenv=true`;
- `disable_validation_layer=true`;
- manifest schema and post-run metadata assertions;
- isolated output and stale-directory rejection contract;
- all per-sample observation contracts.

Only the run identity date and identity-derived paths changed.

## 7 provenance boundary confirmation

Historical bounded alias 5-sample actual model provenance remains:

`unproven`

The future observation remains:

`prospective fixed-configuration bounded new API observation`

It is not a historical same-model rerun or an exact historical reproduction.
This correction does not reopen historical provenance search, detector/scoring
patching, or any historical model attribution. The future model remains selected
from the current frozen main experimental model and approved experimental
protocol, not from a claim of historical runtime matching.

## 8 execution performed

Execution performed:

`no`

This stage created only this correction artifact. It did not modify code, run
Python/import/test/replay/dry-run/API/retrieval/runner execution, read `.env` or
any key/base URL/token/secret/current environment model, alter the future model or
configuration, reopen historical model search or detector/scoring, or enter
hold7/manual scoring/full/frozen/baseline/stability.

## 9 readiness decision

`ready_for_bounded_new_api_observation_execution_only`

Rationale: the prospective run identity now matches the 2026-07-09 execution
stage, while every non-identity execution and provenance contract remains frozen.
