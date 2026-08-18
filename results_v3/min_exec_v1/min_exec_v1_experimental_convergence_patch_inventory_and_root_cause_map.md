# min_exec_v1 Experimental Convergence Patch Inventory and Root-Cause Map

## 1. Current Stage Boundary

Current stage:

```text
experimental convergence patch inventory and root-cause mapping only
```

This document is an analysis and planning artifact only.

No code was modified. No runner was executed. No API call, dry-run, stability run, 3-run validation, manual scoring, baseline comparison, dataset expansion, triples/path/source/topic-tag modification, or protected-data modification was performed.

This document does not claim:

- baseline completion;
- v3.2 stability;
- method superiority;
- empirical validation;
- clean recovered-cell success;
- hold7 pass;
- sanity25 pass;
- production-control readiness.

This document must be read as a convergence inventory: it maps current execution and mechanism gaps into bounded patch classes before any future modification plan.

## 2. Execution Root-Cause Map

The failed full API-run status was recorded as:

```text
python3 minimal_execution_v1.py --skip-stability
exit status: 130
failed point: sanity25 | evidence-constrained
```

The available artifact analysis also records repeated async client cleanup errors around or after the interruption. These cleanup errors are important execution fragility evidence, but they are not sufficient by themselves to prove the primary root cause of `exit_130`.

| Candidate class | Code evidence | Artifact evidence | Support level | Cannot confirm |
|---|---|---|---|---|
| external/manual interruption | `exit_130` conventionally maps to SIGINT / interrupted process. `minimal_execution_v1.py` does not define an internal `130` exit path. | Quarantine note records `exit status: 130` and says interrupted during `sanity25 | evidence-constrained`. | High for interruption status. | Cannot confirm who/what sent the interrupt, or whether it was user, terminal, parent process, timeout wrapper, or OS signal. |
| API timeout/retry | Runner LLM calls use `openai_complete_if_cache(...)`; no explicit timeout/retry/backoff is visible in the runner-level protocol. | Failure happened in the API phase, not dry-run. No artifact proves timeout as the direct trigger. | Low to medium. | Cannot confirm timeout, rate limit, server hang, retry exhaustion, or provider-side failure without deeper logs. |
| async lifecycle | Runners call async LLM functions through `_run_sync(asyncio.run(...))`. They issue sequential awaits inside records. | Quarantine note records repeated async client cleanup errors. | Medium as fragility contributor. | Cannot confirm async lifecycle caused the interruption; cleanup errors may occur after SIGINT during object finalization. |
| event-loop/client cleanup | `_run_sync` refuses active event loops and uses `asyncio.run`. Client ownership is delegated to `openai_complete_if_cache`; runner code does not explicitly close client/session objects. | Cleanup errors were observed around/after interruption. | Medium as secondary-symptom candidate. | Cannot confirm root cause because cleanup stack traces are not sufficient evidence that cleanup failure happened before the interrupt. |
| resource accumulation | Full run executes many sequential API calls across 6 cells in one process. There is no per-cell subprocess isolation or completion manifest. | Run progressed through several cells before failing at the last missing cell. | Medium as blast-radius and resilience issue. | Cannot confirm memory/file-descriptor/session accumulation without resource telemetry. |
| runner orchestration | `run_all` writes outputs per cell but writes final `summary.json` only at end. A failed last cell leaves stale dry-run summary and mixed artifacts. | Quarantine note identifies stale `summary.json`, stale main `sanity25 evidence-constrained` dry-run output, and partial API artifacts. | High for artifact fragmentation. | Runner orchestration explains provenance failure, not necessarily why the process was interrupted. |
| unknown | Multiple plausible contributors remain unproven. | Existing notes explicitly quarantine the run and avoid quality inference from cleanup errors. | High as final root-cause category. | Direct primary cause remains unknown without bounded deeper execution log review. |

Root-cause conclusion:

```text
exit_130 primary cause: external/manual interruption or signal-level interruption is the strongest supported classification.
async cleanup/client lifecycle errors: possible secondary symptom or fragility signal, not proven primary root cause.
runner orchestration: proven cause of artifact fragmentation after interruption.
```

The cleanup errors should therefore be treated as execution-risk evidence, not as proof that async cleanup caused the failed run.

## 3. Execution Convergence Patch Inventory

These are convergence patches for execution integrity, not method-performance patches.

| Priority | Patch class | Current gap | Must fix? | Minimal change location | Overreach risk |
|---|---|---|---:|---|---|
| P0 | run/cell atomicity | `run_all` runs all cells in one process and only writes final summary after all cells complete. A late interruption leaves mixed partial artifacts. | Yes | `minimal_execution_v1.py`: cell-level transaction boundary around each dataset/path run. | Turning atomization into new experimental condition or changing prompt/model behavior. |
| P0 | completion manifest | No authoritative manifest records each cell state as `not_started/running/completed/failed/quarantined/recovered`. | Yes | `minimal_execution_v1.py`: write a machine-readable per-cell manifest independent of final summary. | Treating manifest as scoring or baseline result. |
| P0 | output-scope isolation | Main output directory can contain stale dry-run, partial API, and recovered cell artifacts. | Yes | `minimal_execution_v1.py`: require fresh run scope for full API-run; keep recovered cell scopes separate. | Accidentally moving/deleting existing artifacts or rewriting history. |
| P0 | stale artifact rejection | Existing `summary.json` can remain stale after failed full run. Downstream readers must know it is stale. | Yes | `minimal_execution_v1.py` and later aggregation script: reject summaries/artifacts whose provenance does not match current run ID/scope/dry_run flag. | Silently excluding valid artifacts without recording why. |
| P0 | atomic summary write | Final `summary.json` is written only after successful full run; stale summary survives failure. | Yes | `minimal_execution_v1.py`: write to temp file then atomic rename; include `run_id`, `run_scope`, `completed=false/true`. | Claiming incomplete summary is completion evidence. |
| P0 | fail-fast/stop-safe | Failure in a cell does not produce a clean stop-safe state manifest; downstream recovery was manual. | Yes | `minimal_execution_v1.py`: catch cell exceptions/interruption, mark failed cell, stop without overwriting valid artifacts. | Swallowing real exceptions and continuing as if success. |

Minimum convergence principle:

```text
Do not make full-run validity depend on human memory of which files are stale.
Every artifact must carry run scope, dry_run/API status, cell identity, and completion status.
```

## 4. LLM Protocol Freeze Inventory

The current protocol is not fully frozen at publication-grade level.

| Protocol item | Status | Evidence / note | Convergence need |
|---|---|---|---|
| model | explicit at environment level, not artifact-frozen enough | Runners read `LLM_MODEL` from environment; result artifacts may not fully freeze provider/model string per sample. | Record exact model name in manifest/protocol per run and per cell. |
| provider/base URL | implicit/secret-bearing environment | Runners require `SILICONFLOW_BASE_URL`; should not be printed if secret-sensitive. | Record provider class or redacted endpoint label, not secret URL. |
| API key/token | secret | Required by env; must never be logged. | Keep absent from artifacts. |
| temperature | absent/unknown | Runner-level `openai_complete_if_cache` calls do not pass explicit temperature. | Freeze explicitly if supported by wrapper. |
| seed | absent for API generation | Stability controller sets Python seed, but remote LLM generation seed is not controlled. | Mark generation seed unavailable or pass provider-supported seed if available. |
| max_tokens | absent/unknown | Runner-level calls do not pass explicit max completion tokens. | Freeze max completion budget if supported. |
| timeout | absent/unknown | Runner-level calls do not show explicit timeout. | Add bounded timeout in future plan if wrapper supports it. |
| retry | absent/unknown | Runner-level calls do not show explicit API retry/backoff; evidence ID retry exists but defaults off in min_exec. | Separate transport retry from citation repair retry; freeze both policies. |
| backoff | absent/unknown | No runner-level backoff policy visible. | Specify explicit no-retry or bounded retry/backoff. |
| cache | implicit/unknown | Function name includes `if_cache`, but runner protocol does not freeze cache mode/key behavior. | Record cache enabled/disabled and cache namespace in manifest. |
| client lifecycle | implicit/unknown | Client/session management is hidden inside LLM wrapper. | Add lifecycle policy in execution protocol; do not infer root cause without deeper wrapper review. |
| prompt templates | explicit but path-specific | Three runners have different prompt contracts; evidence path has extensive gates/skeleton. | Freeze prompt version/hash per path/cell. |
| output schema | partially explicit | Protocol layer records schema; actual answers are free-form text. | Add deterministic citation field if citation alias option is adopted. |

Publication-grade protocol requires the above to be explicit, or explicitly documented as unavailable/unknown.

## 5. QV3_022 Mechanism Gap

### 5.1 How allowed IDs are constructed

In the evidence-constrained runner, allowed IDs are constructed after retrieval:

1. selected retrieved triples contribute their `triple_id` and `source_id`;
2. selected retrieved paths contribute their `path_id`;
3. each selected path's `supporting_triple_ids` is expanded into allowed triple IDs;
4. source IDs for those supporting triples are added when available;
5. answer text is scanned for evidence-like IDs;
6. IDs in the answer but absent from the allowed set are recorded as invalid.

This design is auditable and correctly detected `TV3_069` in `QV3_022`.

### 5.2 Why the model can still generate legal-looking TV3 IDs

The current constraint is prompt-level plus post-hoc audit. The model receives natural-language instructions not to cite non-allowed IDs, but decoding is still free-form. It can still emit a syntactically legal `TV3_###` token sequence from learned pattern, nearby context memory, or adjacent evidence exposure across prior prompts/runs.

The system checks the result after generation, but it does not constrain decoding to a citation vocabulary.

### 5.3 Post-hoc audit vs generation constraint

Current invalid-ID detection is:

```text
post-hoc audit
```

It is not:

```text
hard generation constraint
```

The audit can identify and block clean-success claims, but it cannot prevent the first invalid answer from being generated.

### 5.4 Single-sample bug or mechanism gap?

Conservative judgment:

```text
QV3_022 / TV3_069 is one confirmed blocking sample and must not be generalized into whole-system failure.
It does expose a mechanism gap: prompt-only citation control cannot guarantee legal-ID generation.
```

It is not enough to say evidence-constrained RAG failed globally. It is enough to reject a clean evidence-constrained success claim for the recovered cell.

## 6. Citation Constraint Options

| Option | Evidence traceability | Reproducibility | Selection bias risk | Implementation scope | Research value | Assessment |
|---|---|---|---|---|---|---|
| A. post-hoc hard fail | Strong for detection; does not prevent bad answer. | Good if manifest preserves failure. | Low if failures are retained. | Small. | Useful as audit baseline. | Necessary but insufficient. |
| B. constrained rewrite | Can repair invalid IDs after detection. | Medium; rewrite adds another stochastic step unless deterministic. | Medium to high if only failed samples are rewritten and successes are not comparable. | Medium. | Useful if framed as repair policy, not original method result. | Not recommended as default primary path. |
| C. local evidence aliases + deterministic canonical mapping | Strong: model cites local aliases like `[E1]`, then system maps `[E1] -> TV3_xxx/PV3_xxx`. Prevents free-form legal-looking global IDs in answer surface. | High if alias table is deterministic and logged. | Low to medium; depends on stable retrieval and alias order. | Medium. | High: converts citation from prompt obedience to constrained local reference protocol. | Recommended. |
| D. free-form generation + regex retry | Better than single pass but still stochastic. | Medium to low; retry behavior can vary. | High if retries alter style/content and only occur on failure. | Small to medium. | Limited; looks like engineering patch. | Accept only as safety fallback, not primary convergence design. |

Recommended citation constraint option:

```text
C. local evidence aliases + deterministic canonical mapping
```

Recommended design direction:

- Prompt exposes local aliases only, e.g. `[E1]`, `[E2]`, `[P1]`;
- answer is required to cite only local aliases;
- post-processor deterministically maps aliases to global evidence IDs;
- final artifact stores both raw alias answer and canonical mapped citation table;
- any global `TV3/PV3/KV3` emitted directly by the model is a hard fail or stripped from final user-facing answer depending on protocol, but never silently accepted.

This avoids continuing prompt stacking as the default citation-control method.

## 7. Semantic Boundary Convergence

Historical v3.2 regression pattern:

```text
after-second-pass: 5/7 improved
after-residual: 2/7 retained / regression observed
```

This pattern indicates prompt stacking is not converging reliably. Adding more natural-language constraints can improve a bounded sample temporarily, but it also shifts failures across samples and creates fragile interactions:

- longer prompts increase instruction conflict risk;
- negative examples can cause high-risk phrase echo;
- sample-specific gates can overfit hold7;
- semantic detectors remain keyword-sensitive;
- action-like wording migrates rather than disappears.

Prompt stacking should not be the default next step.

More suitable convergence directions:

| Direction | Fit | Reason |
|---|---|---|
| constrained rewrite | Partial | Useful only if deterministic and applied uniformly, with raw output preserved. |
| section canonicalization | Stronger | Fixed sections can limit where action content may appear, but must avoid washing true failures. |
| semantic act control | Strongest design direction | Classify sentence acts: evidence statement, unsupported boundary, human-review boundary, forbidden action conclusion. Then constrain allowed acts per section. |

Recommended semantic convergence:

```text
Move from natural-language prompt stacking to explicit semantic-act protocol:
evidence_supported / unsupported_or_cannot_infer / missing_edges / human_review_boundary / forbidden_action_conclusion,
with deterministic checks on which action classes are allowed in each section.
```

The current v3.4 skeleton is a partial step in this direction, but it still lets the model write free-form action-like text inside sections. The next convergence should control semantic acts, not merely add more prompt clauses.

## 8. P0/P1/P2/P3 Convergence Backlog

| Priority | Issue | Evidence | Proposed minimal action | Protected benefit | Regression risk | Prerequisite |
|---|---|---|---|---|---|---|
| P0 | Full-run artifact fragmentation | Stale dry-run summary, failed partial API artifacts, recovered cell artifact. | Add run/cell manifest, output-scope isolation, stale artifact rejection, atomic summary write. | Prevents false completion claims. | Manifest bugs could reject valid artifacts. | Bounded modification plan. |
| P0 | Invalid global evidence ID in evidence-constrained output | `QV3_022` cited `TV3_069` outside allowed IDs. | Adopt local citation alias design or at minimum hard-fail global invalid IDs with preserved raw output. | Protects traceability claim. | Alias mapping bugs could mis-map citations. | Citation constraint design plan. |
| P0 | Incomplete failure-safe state after interruption | `exit_130` left mixed directory state. | Stop-safe cell status and failure manifest on interruption. | Recovery becomes deterministic. | Over-catching signals may hide real failures. | Execution root-cause deeper review or bounded plan. |
| P1 | LLM generation parameters not frozen | temperature/seed/max_tokens/timeout/retry/cache mostly absent or unknown. | Add protocol freeze inventory to manifest; pass explicit params when supported. | Reproducibility and auditability. | Provider incompatibility. | Wrapper capability review. |
| P1 | Async/client lifecycle not specified | Cleanup errors observed; lifecycle hidden. | Document lifecycle policy; consider bounded wrapper review before execution patches. | Reduces unproven root-cause speculation. | Overengineering if wrapper already handles lifecycle. | Deeper review of LLM wrapper only if allowed. |
| P1 | Prompt/template version not hashed | Path-specific prompts evolve across v3.2-v3.4. | Store prompt version/hash per cell. | Reproducible comparisons. | Hash churn can make reports noisy. | Protocol manifest design. |
| P2 | Prompt stacking regression | v3.2 after-second-pass to after-residual regression; v3.4 failure migration. | Stop default prompt stacking; design semantic-act constraints. | Method convergence instead of sample chasing. | Too rigid schema may reduce answer quality. | Citation/semantic design plan. |
| P2 | Taxonomy keyword false positives | Terms like `证据不足`, `直接证明`, `立即` can trigger inside negation/boundary sections. | Add section-aware and negation-aware classification in a future plan. | Cleaner failure analysis. | Detector relaxation could hide true risks. | Manual calibration protocol. |
| P2 | Failure-aware review table not scoring | 96 rows mostly need manual review. | Keep as inventory; do not convert to result table until annotation protocol exists. | Prevents premature claims. | Slower path to publication tables. | Manual scoring plan later. |
| P3 | 3-run stability missing | `stability_path` absent. | After P0/P1 fixes, run frozen 3-run protocol in fresh scope. | Supports stability claims. | API cost and stochastic variance. | Full protocol freeze and clean run. |
| P3 | Dataset expansion not gated | User explicitly prohibits expansion now. | Define expansion gate only. | Prevents unstable system from scaling errors. | Delays benchmark claims. | Clean hold7/sanity25 convergence first. |

## 9. Dataset Expansion Gate

Current dataset roles:

| Dataset | Role | Current use |
|---|---|---|
| hold7 | Protected pressure-test set | Exposes semantic-boundary regressions and actionization failures. |
| sanity25 | Broader sanity/calibration set | Exposes recovered-cell invalid ID and wider semantic/actionization risks. |

Expansion must not occur now.

Dataset expansion is allowed only after all gate conditions hold:

1. fresh full API-run in isolated output scope completes all 6 cells;
2. no stale dry-run or recovered-cell mixing is needed for completion;
3. P0 citation constraint is in place or invalid-ID hard-fail policy is accepted;
4. LLM protocol freeze records model, temperature, max tokens, timeout/retry/cache policy, prompt hash, and run ID;
5. at least one clean 3-run stability pass is completed under frozen protocol;
6. manual annotation/scoring protocol is defined before converting outputs into claims;
7. failure taxonomy calibration plan exists.

Future expansion plan, not to be executed now:

- `frozen60`: protected frozen evaluation set after convergence, no prompt/code tuning on this set;
- `benchmark60`: broader comparison benchmark for no-retrieval / structured / evidence-constrained after protocol freeze;
- expansion must be created in a separate planning stage and must not modify current hold7/sanity25 artifacts.

## 10. Recommended Next Step

Recommended next step:

```text
citation_constraint_design_plan_only
```

Rationale:

- execution fragmentation P0 is clear, but the most method-critical convergence issue is that prompt-only evidence citation control cannot prevent a legal-looking invalid global ID;
- local aliases plus deterministic canonical mapping directly addresses the mechanism gap without prompt stacking;
- this plan can be designed without running experiments or changing protected data.

Acceptable alternative if the next owner prioritizes execution provenance first:

```text
bounded_convergence_modification_plan_only
```

Not recommended as the immediate next step:

```text
execution_root_cause_deeper_review_only
```

because current evidence already supports treating cleanup errors as possible secondary symptoms and runner orchestration as the proven artifact-fragmentation issue.

## 11. Readiness Decision

```text
ready_for_citation_constraint_design_plan_only
```

