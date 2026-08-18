# Formal Three-Path v1.0.0 Clean-Clone Reproducibility Validation Report

## Material Passport

- Origin Skill: `academic-research-suite/experiment-agent`
- Origin Mode: `validate`
- Origin Date: `2026-08-18`
- Verification Status: `VERIFIED`
- Version Label: `formal_three_path_v1_0_0_reproducibility_validation_report_v1`

## 1. Validation verdict

```text
COMPUTATIONAL_REPRODUCIBILITY = REPRODUCIBLE
OVERALL_COMPUTATIONAL_CONFIDENCE = SOLID
SCIENTIFIC_INFERENCE_CONFIDENCE = CAUTION
MODEL_API_CALLS_DURING_REPRODUCTION = 0
```

The frozen GitHub tag was independently cloned into a new temporary directory. The RC3 contract suite passed 44/44; the formal KB was rebuilt twice and matched both frozen witnesses byte-for-byte; and the cluster statistical JSON, TSV, and Markdown outputs were regenerated exactly. Ten read-only integrity groups passed 10/10.

This verdict establishes deterministic computational reproducibility for the validated offline components. It does not reproduce the original 93 formal model calls or 72 stability model calls, because those are external, non-deterministic API observations. Their stored artifacts and integrity counters were verified instead.

## 2. Frozen source identity

| Field | Value | Status |
|---|---|---|
| Repository | `https://github.com/cuihuafang071-blip/lightrag_chf` | VERIFIED |
| Frozen tag | `aquaculture-formal-three-path-v1.0.0` | VERIFIED |
| Frozen commit | `3532240c9b836145a8c49ab064d197962e45c27c` | VERIFIED |
| Release | `https://github.com/cuihuafang071-blip/lightrag_chf/releases/tag/aquaculture-formal-three-path-v1.0.0` | VERIFIED |
| Checkout state before validation | Clean detached HEAD at exact tag | PASS |
| Public-upload forbidden tracked files | 0 | PASS |

The authority checkout remained clean after validation. Regenerated outputs were created only in a second temporary worktree.

## 3. Reproduction environment

| Component | Observed version |
|---|---|
| Operating system | macOS 15.6.1 |
| Architecture | arm64 |
| Python | 3.11.15 |
| pip | 26.2.1 |
| LightRAG package | 1.2.8 editable at frozen commit |
| Environment location | Temporary venv outside the authority checkout |

The full resolved environment is recorded in `formal_three_path_v1_0_0_environment_freeze.txt`.

Environment setup used package-index network access. All experiment validation commands explicitly removed `SILICONFLOW_API_KEY` and `SILICONFLOW_BASE_URL`; no model provider request, generation, embedding, retrieval rerun, or paid API call was executed.

## 4. Commands and isolation procedure

### 4.1 Tag checkout and environment

```bash
git clone --branch aquaculture-formal-three-path-v1.0.0 --single-branch \
  https://github.com/cuihuafang071-blip/lightrag_chf.git <temporary-checkout>

/opt/homebrew/bin/python3.11 -m venv <temporary-venv>
<temporary-venv>/bin/python -m pip install --upgrade pip
<temporary-venv>/bin/python -m pip install -e .
<temporary-venv>/bin/python -m pip install openai nano-vectordb
```

### 4.2 RC3 contract validation

```bash
env -u SILICONFLOW_API_KEY -u SILICONFLOW_BASE_URL \
  PYTHONDONTWRITEBYTECODE=1 <temporary-venv>/bin/python \
  results_v3/min_exec_v1/validate_RC3_occurrence_polarity_contract.py \
  --phase all
```

### 4.3 Formal KB deterministic rebuild

In the temporary rerun worktree, the committed `build_A` and `build_B` directories were preserved under `build_A_frozen` and `build_B_frozen`. The original builder was then executed twice:

```bash
<temporary-venv>/bin/python \
  results_v3/formal_lightrag_kb/build_v1/build_formal_lightrag_kb_v1.py \
  --run-dir results_v3/formal_lightrag_kb/build_v1/build_A

<temporary-venv>/bin/python \
  results_v3/formal_lightrag_kb/build_v1/build_formal_lightrag_kb_v1.py \
  --run-dir results_v3/formal_lightrag_kb/build_v1/build_B
```

### 4.4 Cluster statistical re-execution

The three committed outputs were preserved with `.frozen` suffixes in the temporary rerun worktree. The original no-API runner was then executed:

```bash
<temporary-venv>/bin/python \
  results_v3/formal_three_path/run_formal_three_path_cluster_statistical_analysis_v1.py
```

All regenerated artifacts were compared using recursive `diff` or byte-level `cmp`. Timing was not used as a reproducibility metric.

## 5. Validation results

| Validation group | Result | Evidence |
|---|---|---|
| Tag and commit identity | PASS | Exact tag resolved to `3532240c...` |
| Public-upload boundary | PASS | 0 forbidden tracked paths |
| Python syntax | PASS | 8 core/formal Python files compiled in memory |
| RC3 occurrence-polarity contract | PASS | 44/44, first mismatch `null` |
| Formal KB freeze manifest | PASS | 10 package files, 0 hash mismatches |
| Final method v5 | PASS | `COMPLETE_AND_FROZEN`, hard gate 12/12 |
| Formal three-path execution integrity | PASS | 93/93 cells, retry 0, regeneration 0 |
| Automatic aggregation integrity | PASS | `COMPLETE`, source cells 93, rerun API calls 0 |
| Stability chain integrity | PASS | 72/72 new cells, 108 observations, aggregation complete |
| Human scoring integrity | PASS | 60 items, 20 questions, NR/SP/EC each 20 |
| Cluster analysis integrity | PASS | 4/4 enumerations, 4 eligible clusters, API calls 0 |

Read-only consolidated integrity assertions: **10/10 PASS**.

## 6. Deterministic artifact comparison

### 6.1 Formal KB

| Comparison | Result |
|---|---|
| Rerun `build_A` vs rerun `build_B` | EXACT |
| Rerun `build_A` vs frozen `build_A` | EXACT |
| Rerun `build_B` vs frozen `build_B` | EXACT |
| Package files compared | 10 |
| Generation SHA-256 | `e14203d39bed42176dfe577359a2a36ab1c81e955f02f67c0a3dfc527c428a82` |

The rebuilt record counts were: 18 sources, 104 claims, 208 evidence supports, 104 transactions, 104 retrieval records, 104 evidence-sidecar records, 366 graph nodes, and 728 graph edges.

### 6.2 Cluster statistical outputs

| Output | SHA-256 | Frozen comparison |
|---|---|---|
| `formal_three_path_cluster_statistical_analysis_result_v1.json` | `f7727c369bbe3653c12275e9cb114c27b3131dc487d42de2e622c48df5e6cc5f` | EXACT |
| `formal_three_path_cluster_statistical_analysis_cluster_contrasts_v1.tsv` | `bd820bfb118f1795cd8940894499925e230ce5937f46feaa78bf40ee3aa495b5` | EXACT |
| `formal_three_path_cluster_statistical_analysis_report_v1.md` | `47770d4cbb86e34f8bafaf150a8fd7b488b0d3a80769ff98eb57c851aeb9a159` | EXACT |

The runner reported `API_CALLS = 0`, `NETWORK_REQUESTS = 0`, `SCORES_MODIFIED = 0`, `GLOBAL_ENUMERATIONS_COMPLETE = 4/4`, and `PAIRWISE_INFERENTIAL_TESTS = 0`.

## 7. Stored external-observation integrity

The original external model observations were not regenerated. Their stored execution records were checked as follows:

| Chain | Stored status |
|---|---|
| Formal NR/SP/EC execution | 93 expected, attempted, completed and parsed cells; 93 API calls; retry 0; regeneration 0 |
| Stability execution | 72 expected, attempted, completed and parsed new cells; 108 total observations; retry 0; regeneration 0 |
| Formal execution protected-state declarations | All mutation/persistence flags `NO` |
| Stability aggregation | `COMPLETE`; independent recomputation match `true` |

These checks verify integrity and internal consistency of stored observations. They do not establish that a future provider invocation will return identical language-model responses.

## 8. Statistical findings

The deterministic cluster runner reproduced the following exact global permutation results:

| Dimension | Observed T | Raw exact p | Holm-adjusted p | Confidence |
|---|---:|---:|---:|---|
| Correctness | 0.09460144735 | 0.074074074074 | 0.148148148148 | CAUTION |
| Extrapolation control | 0.063009687382 | 0.712962962963 | 0.712962962963 | CAUTION |
| Relevance/explanation | 0.098428347033 | 0.148148148148 | 0.296296296296 | CAUTION; exploratory |
| Boundary/missing edge | 0.026007712113 | 0.518518518519 | 0.518518518519 | CAUTION; exploratory |

No standardized effect size or confidence interval was computed because the frozen plan explicitly prohibited them and only four eligible clusters were available. These p-values do not provide strong evidence against path equality under the specified finite permutation test; they also do not prove equivalence or absence of practically important differences.

## 9. Statistical fallacy scan

- Coverage: **11/11 checked**

| Fallacy | Severity | Assessment |
|---|---|---|
| Simpson's paradox | NOTE | Cluster-specific values are retained and clusters are equally weighted; no reversal claim was made, but K=4 limits broad subgroup diagnostics. |
| Ecological fallacy | CAUTION | The inferential unit is the cluster. Cluster-level results must not be presented as individual-question, animal, farm, or population effects. |
| Berkson's paradox | NOTE | No selected-sample correlation claim was tested. The admitted evidence and question set are selected, so generalizability remains bounded. |
| Collider bias | NOTE | No covariate-adjusted regression or control-variable model was executed; this fallacy is not directly applicable to the frozen analysis. |
| Base-rate neglect | NOTE | No sensitivity, specificity, PPV, NPV, or diagnostic prevalence claim was made. |
| Regression to the mean | NOTE | There is no extreme-score-selected pre/post intervention comparison. |
| Survivorship bias | CAUTION | The analysis uses frozen admitted evidence and selected PRIMARY questions; excluded evidence/questions are documented, but external validity must remain limited to this frame. |
| Look-elsewhere effect | CAUTION | Four global tests were executed and split into two Holm families. Correction is present, but the analysis plan was post-unblinding and pre-inferential rather than prospectively preregistered. |
| Garden of forking paths | CAUTION | The frozen deterministic runner removes flexibility after plan freeze; residual pre-freeze analytical flexibility cannot be ruled out because the plan was post-unblinding. |
| Correlation does not imply causation | CAUTION | The result artifact explicitly sets causal interpretation to `NOT_AUTHORIZED`; no production-control or causal-effect claim is supported. |
| Reverse causality | CAUTION | No temporal causal direction was established; directional biological or management claims require separate evidence. |

## 10. Anomalies and limitations

1. The initial RC3 validator import triggered LightRAG's `pipmaster` dynamic dependency resolution for `openai`. That process performed package-environment setup only and did not produce the validation result. After confirming that no provider credential was present, the required import dependencies were installed explicitly and the validator completed 44/44.
2. The repository requirements are broad rather than fully pinned. This run therefore records the actually resolved environment in a separate freeze file. Future reproduction should use that freeze as a constraints reference.
3. Exact reproducibility was established for deterministic offline components only. External language-model generations are inherently provider- and time-sensitive and were not called again.
4. Statistical inference remains limited by four eligible clusters with unequal question counts `2/8/3/7`; the analysis uses equal cluster weighting but cannot support strong generalization.
5. Human scoring contains dimensions with low inter-rater agreement. Reproduction confirms the stored calculations, not the substantive validity of every rating dimension.

## 11. Final reproducibility assessment

| Component | Verdict |
|---|---|
| Frozen Git identity | REPRODUCIBLE |
| RC3 contract behavior | REPRODUCIBLE |
| Formal KB construction | REPRODUCIBLE, byte-identical |
| Cluster statistical analysis | REPRODUCIBLE, byte-identical |
| Stored formal/stability execution integrity | VERIFIED FROM FROZEN ARTIFACTS |
| Future model-provider response identity | CANNOT VERIFY without new non-deterministic API execution |
| Overall computational verdict | **REPRODUCIBLE** |

The mandatory reproducibility gate for the frozen v1.0.0 offline research package is passed. The next research gate is claim-to-evidence manuscript consolidation, while retaining the K=4, inter-rater reliability, non-causal, and no-production-control boundaries.
