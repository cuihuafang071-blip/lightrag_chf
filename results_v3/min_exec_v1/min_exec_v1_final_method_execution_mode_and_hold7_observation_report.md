# Final method execution mode and bounded hold7 observation report

## 1. Execution-mode diff

Implemented `--final-method-convergence-mode` in:

`run_evidence_constrained_path_tests_v3.py`

Default is false, preserving historical behavior.

When true, generation prompt orchestration retains:

- current retrieval, topic rerank, gates, hard narrowing, and primary supplementation;
- frozen evidence scope;
- deterministic local aliases and alias-only evidence rendering;
- generic alias constraints;
- generic action-boundary constraints;
- `build_generation_contract()`;
- citation validation, semantic controller, typed canonicalization, and audit serialization.

The final-mode prompt excludes:

- all v3.1 promptfix layers;
- v3.2 gate prompt constraints;
- targeted round1 promptfix;
- legacy and v3.4 skeleton instructions;
- rollback prompt instructions;
- legacy `final_answer_structure_for_record` / alias answer structure.

Metadata records `final_method_convergence_mode=yes/no`.

Controller and evaluation files were not modified in this stage.

## 2. Diff and compile gate

Result: `PASS`.

The three core files compiled successfully:

- `run_evidence_constrained_path_tests_v3.py`
- `evidence_constrained_explanation_controller_v1.py`
- `evaluation_engine_v1.py`

The stage modification is limited to runner final-mode CLI/orchestration/metadata wiring.

## 3. Prompt provenance preflight

Command boundary:

- fixed hold7 TSV;
- fixed seven-sample order;
- final method mode;
- `--dry-run`;
- `--skip-dotenv`;
- `--disable-validation-layer`;
- no API.

Result: `7/7 PASS`.

| Sample | Prompt provenance | Prompt SHA-256 |
|---|---|---|
| P30_NEW_01 | PASS | `e62554e0a6e3a63aae713232da8d1afd2ff93ff6d85045bce4bb5e40acad8934` |
| QV3_006 | PASS | `cb8dde6c07720c963f4ec3df61e6db50926e77b851d00f7e8493746eef5f460f` |
| P30_NEW_04 | PASS | `d950ef31a7c3bbdf372d1c96f5090e149fb9f640dd320229e4e4d386d5689d9e` |
| QV3_013 | PASS | `9f2d94a1c37a5dd9a7d7976741fecface97e0c866c1226f7e4431ce2894b36f6` |
| P30_NEW_03 | PASS | `ae8dd1cbeaf3afd9b67bedcf3d8e640faf1b750a74a377bef8fa887a80c0f526` |
| QV3_019 | PASS | `ac2b0cbd4253fb8d0fd28897c8ed83d3d2483c665cf9fdb3018efdd2fa3cb980` |
| P30_NEW_05 | PASS | `c8f09a525b586378c4f3309fbef8f3b3e2d78ae55d97e3c90370b652d9b00d87` |

For every prompt:

- each exact five-field contract header occurs once;
- legacy five/six-part answer structures are absent;
- v3.1/v3.2/v3.4 legacy prompt layers are absent;
- P30_NEW_04 and P30_NEW_05 receive no sample-ID-specific generation instruction;
- prompt global-ID leakage is zero;
- alias-map construction errors are zero.

## 4. Frozen hashes

| Input/code | SHA-256 |
|---|---|
| hold7 question TSV | `0bf7c8358238d4395c1ff257c9b80a9d39a8e50d0be8e51fd374fb92351811bf` |
| triples | `17ec4c418d6be4b2454d378dbd6f8beb9882a366def88fbe8c4bc611517b7644` |
| paths | `718934c94db880f80bae9b70543fa249d4a7ebd0d9808a6190ea2e6094700a69` |
| runner | `459fea0ec716e11d26ae659db7a940c197a2fa80d6c6fe4c19b5a7da5661221e` |
| controller | `040d60892f1c8a7512a6754ee06dfc13fd90c6f4ac5a712775365896b796cc92` |
| evaluation | `a2d69d04e510ddf0040764ecb06a22b1d99ca19dd0f3c33e358a276559e1f114` |

## 5. API execution integrity

Required model identity:

`Qwen/Qwen2.5-14B-Instruct`

Before runner launch, the required assertion `LLM_MODEL == Qwen/Qwen2.5-14B-Instruct` failed. The environment value was not read, printed, or disclosed.

Consequences:

- runner API process launched: 0;
- API requests performed: 0;
- generations attempted: 0;
- retry/regeneration: 0;
- API output records: 0;
- fixed-order record integrity: not reached;
- per-sample controller trace audit: not reached.

The existing output in the run directory is the no-API preflight artifact and must not be interpreted as an API observation.

No rerun, sample retry, code patch, environment inspection, `.env` read, key/base URL/token/secret read, or post-failure mutation was performed.

## 6. Per-sample API result table

| Sample | API generation | Controller trace | Final decision |
|---|---|---|---|
| P30_NEW_01 | not attempted | not available | not available |
| QV3_006 | not attempted | not available | not available |
| P30_NEW_04 | not attempted | not available | not available |
| QV3_013 | not attempted | not available | not available |
| P30_NEW_03 | not attempted | not available | not available |
| QV3_019 | not attempted | not available | not available |
| P30_NEW_05 | not attempted | not available | not available |

## 7. Aggregate automatic metrics

These are unavailable because no API generation occurred:

- accepted count: 0 observed;
- human-review-block count: 0 observed;
- raw citation clean count: 0 observed;
- schema pass count: 0 observed;
- scope pass count: 0 observed;
- canonicalization attempted/accepted: 0/0 observed;
- raw P0/P1 sample count: 0 observed;
- hard-risk sample count: 0 observed;
- automatic-control emitted count: 0 observed.

The zero values mean “no API observations”, not successful absence across seven generated answers.

## 8. Blocking root cause

`execution_identity`

- model identity assertion failed before runner/API launch;
- no citation-format, schema, evidence-scope, semantic-high-risk, genuine-action, or canonicalization-revalidation API result exists to classify.

## 9. Protected gains

Preflight confirms the execution mode protects:

- P30_NEW_04 post-narrowing evidence/alias prompt construction without sample-specific generation layers;
- P30_NEW_05 conflict/evidence prompt construction without sample-specific generation layers;
- frozen evidence scope and primary supplementation remain wired;
- citation hard fail, semantic controller, typed canonicalization, and two-state decision remain wired.

API-level P30_NEW_04 primary-evidence and P30_NEW_05 guard outcomes cannot be claimed because execution did not start.

## 10. Historical context

Historical after-second-pass `5/7` and after-residual `2/7` are background only. They are not directly comparable to the new two-state controller decision, and no new API observation was produced in this stage.

## 11. Unresolved issues

- The required frozen model identity is not available to the runner process under the asserted execution context, or does not match. Its value was intentionally not inspected.
- The bounded hold7 API observation remains unexecuted.
- Seven raw/controller traces and aggregate method outcomes remain unavailable.

## 12. Claim boundary

This report does not claim an API result, hold7 outcome, model superiority, stability, baseline comparison, manual score, or v3 stability.

## 13. Readiness

`blocked_requires_final_method_hold7_execution_integrity_analysis`
