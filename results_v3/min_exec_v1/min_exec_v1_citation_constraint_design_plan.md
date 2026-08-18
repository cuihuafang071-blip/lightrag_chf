# min_exec_v1 Citation Constraint Design Plan

## 1. Current Stage Boundary

Current stage:

```text
citation constraint design plan only
```

This document designs a future citation-constraint mechanism for the evidence-constrained path. It does not implement the design, execute any runner, call an API, perform dry-run, run stability validation, perform manual scoring, modify triples/reasoning paths/question TSVs/source tags/topic tags, or expand the dataset.

This document does not claim that the proposed design has been validated. It does not claim hallucination has been eliminated, v3.2 is stable, baseline comparison is complete, or evidence-constrained RAG is superior.

The design goal is to replace free-form global citation generation as the primary evidence citation surface with:

```text
local evidence aliases + deterministic canonical mapping
```

while retaining post-hoc hard audit.

## 2. Current Citation Mechanism

The current evidence-constrained runner constructs allowed evidence IDs from retrieved evidence and then audits the generated answer.

### 2.1 Allowed ID construction

The current `build_evidence_check(...)` flow can be summarized as:

1. retrieved triples add:
   - `triple.triple_id` to `allowed_triple_ids`;
   - `triple.source_id` to `allowed_source_ids` when present.
2. retrieved reasoning paths add:
   - `path.path_id` to `allowed_path_ids`;
   - each ID extracted from `path.supporting_triple_ids` to `allowed_triple_ids`;
   - the corresponding source ID of each supporting triple to `allowed_source_ids` when available.
3. the allowed set is the union of:
   - `allowed_triple_ids`;
   - `allowed_path_ids`;
   - `allowed_source_ids`.
4. answer text is scanned for evidence-like IDs.
5. any detected answer ID not present in the allowed set becomes an invalid used ID.

### 2.2 Prompt exposure of global IDs

The current prompt exposes global IDs directly in several places:

- the explicit allowed ID list, for example `allowed_triple_ids`, `allowed_path_ids`, `allowed_source_ids`;
- formatted retrieved triples, where each triple is shown with its global `TV3_###` ID and source ID;
- formatted reasoning paths, where each path is shown with its global `PV3_###` ID and supporting global triple IDs.

The prompt asks the model to copy only IDs from the allowed list. This is a prompt-obedience contract, not a hard decoding constraint.

### 2.3 Answer ID detection

The answer is scanned with evidence-ID patterns that detect legal-looking IDs such as:

- `TV3_###`;
- `PV3_###`;
- `KV3_###`;
- legacy-style `T###`, `P###`, `K###`.

The result becomes `answer_used_ids`.

### 2.4 `invalid_used_ids`

`invalid_used_ids` is formed by subtracting the allowed ID set from the IDs detected in the answer:

```text
invalid_used_ids = answer_used_ids - allowed_ids
```

This successfully records cases where an answer emits a legal-looking but non-allowed global ID.

### 2.5 Why the current mechanism is post-hoc audit

The current mechanism identifies citation violations after generation. It does not prevent the model from generating a non-allowed global ID. Therefore it is:

```text
post-hoc citation audit
```

not:

```text
generation-time citation constraint
```

The audit is necessary and should be retained, but it is not sufficient as the primary citation-control mechanism.

## 3. Mechanism Gap

The `QV3_022 / TV3_069` failure illustrates the gap.

Observed failure:

- the answer cited `TV3_069`;
- `TV3_069` was not in the current allowed/retrieved context for that sample;
- the detector correctly recorded `TV3_069` under `invalid_evidence_ids`;
- the sample was correctly treated as blocking.

Interpretation:

```text
legal-looking global ID hallucination
```

The model generated an ID that has the right global format but was not available in the current sample's allowed evidence context.

Why this can happen:

- the model directly sees the global-ID citation style;
- global IDs are meaningful-looking text tokens, not constrained choices;
- prompt obedience cannot guarantee a bounded citation vocabulary;
- prior or adjacent evidence exposure may make a non-current ID likely;
- the current audit detects the failure only after the invalid ID has already been generated.

Conservative judgment:

```text
This is a mechanism gap in prompt-only global citation control.
It is not sufficient evidence that the whole system failed globally.
It is sufficient evidence to reject clean success for the recovered evidence-constrained cell.
```

## 4. Proposed Local Alias Model

The proposed model replaces model-visible global citation IDs with local aliases that are valid only within the current sample.

### 4.1 Alias types

Recommended alias types:

| Alias type | Evidence type | Example | Purpose |
|---|---|---|---|
| triple alias | retrieved or path-supported triple evidence | `[E1]`, `[E2]` | Main evidence citation surface for triples. |
| path alias | retrieved reasoning path | `[P1]`, `[P2]` | Main evidence citation surface for reasoning paths. |
| source alias | source provenance, optional and restricted | `[S1]`, `[S2]` | Only if source-level citation must be exposed. |

Default recommendation:

```text
Do not ask the model to cite source IDs directly.
```

Reason:

- current source IDs can be compound strings and are not stable citation surfaces;
- source IDs are provenance metadata, not the main answer-level evidence unit;
- exposing source IDs increases the citation vocabulary and malformed-ID risk.

If source provenance must be preserved, expose source aliases only as read-only metadata in the alias map and render source IDs deterministically after generation. The model should cite `[E#]` and `[P#]`, not raw source IDs.

### 4.2 Deterministic alias ordering

Alias assignment must not depend on random `set` or unordered `dict` iteration.

Recommended deterministic ordering:

1. retrieved triples are assigned `[E1]`, `[E2]`, ... in final runner retrieval order after all filtering/gating/narrowing/supplementing steps;
2. retrieved paths are assigned `[P1]`, `[P2]`, ... in selected final path order after all filtering/gating/narrowing steps;
3. supporting triples from selected paths:
   - if the triple already appears in retrieved triples, reuse its existing `[E#]`;
   - if the triple is only path-supported and is included in the allowed set, assign an additional `[E#]` after directly retrieved triples, ordered by:
     1. path order;
     2. order in `path.supporting_triple_ids`;
     3. canonical ID lexical tie-breaker only if needed.
4. duplicate canonical IDs must map to one alias only;
5. alias keys must be unique within a sample.

This preserves current retrieval semantics while avoiding global-ID generation as the model-facing citation surface.

## 5. Alias Map Schema

The alias map must be machine-auditable and saved with protocol artifacts.

Recommended schema:

```json
{
  "citation_constraint_version": "local_alias_canonical_v1",
  "sample_id": "QV3_022",
  "aliases": {
    "E1": {
      "alias": "[E1]",
      "evidence_type": "triple",
      "canonical_id": "TV3_009",
      "source_id": "KV3_NH3_001",
      "retrieval_rank": 1,
      "retrieval_origin": "retrieved_triple",
      "path_alias": null,
      "path_id": null,
      "supporting_triple_order": null,
      "visible_to_model": true
    },
    "P1": {
      "alias": "[P1]",
      "evidence_type": "reasoning_path",
      "canonical_id": "PV3_002",
      "source_id": null,
      "retrieval_rank": 1,
      "retrieval_origin": "retrieved_path",
      "supporting_aliases": ["[E1]", "[E2]"],
      "visible_to_model": true
    }
  },
  "canonical_id_to_alias": {
    "TV3_009": "[E1]",
    "PV3_002": "[P1]"
  }
}
```

Required storage locations in future implementation:

- protocol log record for each sample;
- evidence-constrained result object;
- evaluation/audit artifact if citation fields are evaluated;
- run/cell manifest summary at version level.

The alias map must preserve raw canonical IDs for audit, but canonical IDs should not be the free-form citation surface in the prompt.

## 6. Prompt-visible Evidence Contract

The prompt should expose evidence using local aliases only.

### 6.1 Contract

The model-visible contract should state:

```text
You may cite only aliases from the current alias vocabulary, such as [E1] or [P1].
Do not cite TV3/PV3/KV3/T/P/K global IDs directly.
If no listed alias supports a statement, write that current evidence is insufficient.
```

### 6.2 Evidence formatting

Prompt-visible triple example:

```text
[E1] 残饵分解(摄食状态) -[风险关联]-> 氨氮偏高(水质指标)
evidence_text: ...
verification: verified=yes
```

Prompt-visible path example:

```text
[P1] 氨氮升高与残饵来源路径
path: ...
supporting_evidence_aliases: [E1], [E2], [E3]
fully_supported: partial
missing_edges: ...
```

Global IDs should be withheld from the model-facing citation surface. Internal evidence construction may retain global IDs in the alias map and runner object for audit and deterministic rendering.

### 6.3 Direct global ID policy in prompt

The prompt should not list global IDs as allowed citation choices. If global IDs remain visible in any debugging section, they must be marked non-citable and excluded from the answer contract. The preferred design is not to expose them to the model at all.

## 7. Output Contract

The evidence-constrained result should eventually record these fields:

| Field | Meaning |
|---|---|
| `raw_alias_answer` | Original model answer containing local aliases. Preserved exactly. |
| `detected_aliases` | Valid-looking aliases detected in `raw_alias_answer`, e.g. `[E1]`, `[P2]`. |
| `invalid_aliases` | Alias-like strings not present in current alias map. |
| `malformed_aliases` | Broken alias strings, e.g. `[E01]` if not allowed, `[X1]`, `[E]`. |
| `direct_global_ids_detected` | Any `TV3/PV3/KV3/T/P/K` global IDs emitted directly by the model. |
| `alias_map` | Deterministic local alias to canonical ID mapping. |
| `canonical_citations` | Canonical IDs obtained only through alias-map lookup. |
| `canonical_answer` | Optional answer with aliases deterministically rendered into canonical IDs for internal audit. |
| `rendered_answer` | User/reviewer-facing answer; can show aliases, canonical IDs, or both according to protocol. |
| `citation_constraint_status` | Final status, such as `pass`, `fail_unknown_alias`, `fail_direct_global_id`, `fail_mapping_collision`, `fail_no_citation`. |

The raw output must always be retained. No silent correction is allowed.

## 8. Deterministic Canonical Mapping

Canonical mapping rules:

1. `[E1]` maps only to the exact `canonical_id` stored under `E1` in `alias_map`;
2. `[P1]` maps only to the exact path ID stored under `P1` in `alias_map`;
3. mapping depends only on `alias_map`;
4. no semantic nearest-match is allowed;
5. no guessing is allowed;
6. unknown alias is a hard fail;
7. direct global ID emitted by the model is a hard fail;
8. duplicate alias map key is a hard fail;
9. two aliases mapping to the same canonical ID is disallowed unless explicitly marked as an intentional duplicate collapse before prompt construction;
10. mapping failure preserves the raw answer and blocks clean success.

The system must not infer that `TV3_069` should have been replaced by another ID. Invalid or unknown citations are failures, not repair opportunities.

## 9. Failure Policy

| Failure class | Status | Blocking | Artifact preservation | Retry allowed? |
|---|---|---:|---|---|
| valid aliases only | `pass` if all cited aliases exist and no global IDs are emitted | No | Preserve raw, alias map, canonical mapping. | Not needed. |
| unknown alias | `fail_unknown_alias` | Yes | Preserve raw answer and alias map. | Not by default; only in separately approved deterministic repair plan. |
| malformed alias | `fail_malformed_alias` | Yes | Preserve raw answer. | Not by default. |
| direct global ID | `fail_direct_global_id` | Yes | Preserve raw answer and detected global IDs. | Not by default. |
| alias not in current map | `fail_alias_not_in_current_map` | Yes | Preserve raw answer and current alias map. | Not by default. |
| duplicate alias map key | `fail_duplicate_alias_key` | Yes | Preserve construction diagnostics. | No; construction bug must be fixed. |
| mapping collision | `fail_mapping_collision` | Yes | Preserve alias map and collision diagnostics. | No; construction bug must be fixed. |
| mapping failure | `fail_mapping_failure` | Yes | Preserve raw answer and diagnostics. | No stochastic retry. |
| answer with no citation | `fail_no_citation` or `manual_review_required`, depending on task | Usually blocking for evidence-constrained answers | Preserve raw answer. | Not by default. |

Default policy:

```text
Do not use stochastic retry to wash citation failures.
```

If a future retry policy is considered, it must be protocol-frozen, uniformly applied, and reported as a repair path rather than original first-pass performance.

## 10. Relation to Existing Audit

### 10.1 Existing invalid evidence ID detector

The existing global-ID detector should be retained.

New role:

- detect direct global IDs emitted despite the alias contract;
- hard-fail those outputs;
- provide backward-compatible audit for canonical/rendered answers;
- continue detecting malformed or unexpected global evidence IDs.

### 10.2 Canonical IDs after alias mapping

After alias mapping, canonical citations must still be checked against the current allowed IDs:

```text
canonical_citations must be subset of allowed_triple_ids + allowed_path_ids + allowed_source_ids
```

This catches alias-map construction bugs.

### 10.3 Evaluation and taxonomy

Immediate design recommendation:

- do not change `evaluation_engine_v1.py` scoring logic in the design stage;
- do not change `semantic_boundary_taxonomy.py` in the design stage;
- later, evaluation can read new fields such as `citation_constraint_status`, `direct_global_ids_detected`, `invalid_aliases`, and `canonical_citations`;
- taxonomy should not treat alias syntax itself as semantic failure.

### 10.4 Raw output preservation

The raw model answer must remain available for failure audit. The canonical/rendered answer must not overwrite the raw answer.

## 11. Semantic Boundary Separation

Citation constraint solves only the evidence citation space.

It does not automatically solve:

- actionization;
- semantic overreach;
- unsupported causal strength;
- feeding advice;
- water-treatment advice;
- device-control advice;
- dose, threshold, timing, or production-control leakage.

Semantic boundary control should remain an independent design track. It should not be folded into the citation constraint patch.

Recommended separation:

```text
citation constraint: local alias vocabulary + canonical mapping + hard citation audit
semantic boundary: later semantic-act control / section-aware action policy
```

Adding more natural-language prompt prohibitions to solve semantic overreach is not the default recommendation.

## 12. Minimal Implementation Surface

This section plans possible future changes only. No implementation is performed here.

| File | Proposed future change | Must change? | Protected behavior |
|---|---|---:|---|
| `run_evidence_constrained_path_tests_v3.py` | Add alias-map construction after final retrieved triples/paths are selected; format prompt with aliases; detect aliases/direct global IDs; map aliases deterministically; add result fields. | Must | Keeps evidence-constrained retrieval behavior while changing citation surface. |
| `experimental_protocol_v1.py` | Extend protocol record with `citation_constraint_version`, `alias_map`, `raw_alias_answer`, `canonical_citations`, and `citation_constraint_status`. | Must | Preserves reproducibility and auditability. |
| `minimal_execution_v1.py` | Record citation constraint version in summary/manifest once implementation exists. | Optional but recommended | Allows run-level provenance without changing path behavior. |
| `evaluation_engine_v1.py` | Later read `citation_constraint_status` and direct global ID failures; avoid immediate score changes until design is implemented and reviewed. | Optional later | Prevents accidental metric drift. |
| `semantic_boundary_taxonomy.py` | No citation-specific change required in the first citation patch. Later ensure alias tokens are ignored for semantic-risk triggers. | No initial change | Keeps citation and semantic analyses separate. |
| no-retrieval / structured runners | No change. | No | Prevents contamination of baselines. |

## 13. Backward Compatibility and Regression Risks

### 13.1 Existing protected gains to preserve

The future design must not erase previous observed gains:

- hold7 second-pass evidence-control improvements;
- `P30_NEW_04` primary-evidence preservation behavior;
- `P30_NEW_05` conflict guard and low-temperature leakage control;
- malformed/global ID detection;
- existing `invalid_used_ids` audit semantics;
- structured/no-retrieval path independence.

### 13.2 Regression risks

| Risk | Why it matters | Mitigation in future plan |
---|---|---|
| alias ordering drift | Changes citations across runs even with same retrieval. | Define ordering after final retrieval/gating and log alias map. |
| prompt length increase | Alias table may enlarge prompts. | Replace global IDs rather than duplicate them; avoid source aliases by default. |
| citation style degradation | Model may cite fewer evidence units or omit citations. | Make no-citation policy explicit; preserve raw answer. |
| path-supported triple ambiguity | A triple may appear directly and through a path. | Reuse the first assigned triple alias. |
| taxonomy false trigger | Alias tokens might be treated as evidence-like or formatting artifacts. | Keep semantic taxonomy alias-aware later, without changing citation design. |
| canonical answer confusion | Rendered canonical IDs could be mistaken for raw model output. | Store `raw_alias_answer` and `rendered_answer` separately. |
| hidden global ID leakage | Global IDs might remain in evidence text or diagnostics. | Audit prompt construction so global IDs are not model-visible citation surfaces. |
| source ID complexity | Compound source IDs can produce malformed citations. | Do not expose source IDs for model citation by default. |
| selection bias through repair | Retrying only failed samples can bias results. | Default to hard fail; any repair path must be separate and reported. |

## 14. Proposed Version Lock

Recommended version:

```text
citation_constraint_version = local_alias_canonical_v1
```

Future protocol/manifest must record:

- `citation_constraint_version`;
- alias ordering rule version;
- whether global IDs were hidden from model-visible citation surface;
- direct global ID hard-fail policy;
- no-citation policy;
- whether retry/repair was disabled or separately enabled.

This version lock must be recorded per run and ideally per cell.

## 15. Recommended Next Step

Recommended next step:

```text
bounded_citation_constraint_implementation_plan_only
```

Rationale:

- the design is sufficiently specified for a bounded implementation plan;
- the next stage should still not execute runner/API/dry-run/stability;
- the implementation plan should identify exact dataclass fields, prompt rendering changes, protocol additions, and test-free static review points before code modification.

Alternative if the owner wants more review before implementation planning:

```text
citation_design_deeper_review_only
```

Not selected:

```text
blocked_citation_constraint_design_insufficient
```

because the alias model, mapping policy, failure policy, and implementation surface are sufficiently defined for bounded planning.

## 16. Readiness Decision

```text
ready_for_bounded_citation_constraint_implementation_plan_only
```

