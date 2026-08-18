# min_exec_v1 bounded semantic unsafe term residual fix plan revision

## 1 current stage

`bounded_semantic_unsafe_term_residual_fix_plan_revision_only`

## 2 files read

- `results_v3/min_exec_v1/min_exec_v1_bounded_semantic_unsafe_term_residual_fix_plan.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_semantic_unsafe_term_existing_answer_residual_analysis.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_implementation_revision5_note.md`
- `results_v3/min_exec_v1/min_exec_v1_bounded_runner_evaluation_semantic_detector_contract_implementation_revision6_note.md`
- `evaluation_engine_v1.py`

## 3 original plan blocker

The original residual fix plan correctly selected Direction B, bounded certainty semantic-role/context patterns, but it had one control-flow blocker.

It designed `standard_gap_determination` mostly as a current-clause helper. That cannot implement CTS02 and the first occurrence in CTS07 because current evaluation flow first splits sentences into local clauses before calling the unsafe-term predicate.

Actual current flow:

`_detect_semantic_unsafe_terms`
-> sentence
-> `_split_eval_clauses`
-> `_semantic_unsafe_term_in_clause(term, clause)`

Therefore the helper sees only the current clause. It loses the directly previous standard-gap clause that supplies the missing `标准/条件 + gap` anchors.

The original plan also made CTS07 final output `["确定"]` a required assertion, but that deduped term list cannot prove that the first occurrence was treated safe and the second occurrence unsafe. Future validation must inspect each certainty occurrence's role decision directly.

## 4 actual clause-splitting trace

CTS02:

`是否恢复投喂的具体标准尚未明确，因此当前无法确定恢复条件`

Splits into:

1. `是否恢复投喂的具体标准尚未明确`
2. `因此当前无法确定恢复条件`

The current `确定` occurrence is in clause 2. The standard anchor `具体标准` and gap anchor `尚未明确` are in clause 1.

CTS07:

`当前具体标准仍有欠缺，无法确定恢复条件，但现有证据可以确定该机制`

Splits into:

1. `当前具体标准仍有欠缺`
2. `无法确定恢复条件`
3. `现有证据可以确定该机制`

The first `确定` occurrence is in clause 2 and needs direct previous clause 1. The second `确定` occurrence is in clause 3, preceded by contrast separator `但`; it must remain unsafe.

## 5 revised certainty detection flow

Minimum insertion point:

1. Keep generic `_term_has_unsafe_occurrence_outside_safe_context(...)` unchanged.
2. Add certainty-specific occurrence helper(s) local to `term == "确定"`.
3. Add a certainty-specific detection path that iterates sentence clauses with separator provenance using `_split_eval_clauses_with_separators(...)` or an equivalent structure.
4. For each current clause and each current `确定` occurrence, pass:
   - current clause
   - current `确定` index
   - direct previous clause
   - separator before current clause
5. `_semantic_unsafe_term_in_clause(...)` can stay available for non-certainty terms, but `确定` needs sentence-aware certainty evaluation or an equivalent wrapper so direct previous clause provenance can be supplied.
6. `直接证明` remains on the existing generic helper path.

This does not authorize a full-sentence certainty exemption. The sentence-aware path exists only to pass direct previous local-clause provenance to occurrence-level certainty role checks.

## 6 standard-gap same-clause role

Same-clause `standard_gap_determination` from the base plan remains valid:

- current `确定` occurrence followed within a bounded local window by a standard/condition object such as `标准`, `具体标准`, `条件`, or `判断依据`;
- that standard/condition object followed within a bounded local window by a gap anchor such as `仍有欠缺`, `尚缺乏`, `缺失`, `不足`, `未明确`, or `尚未明确`;
- or the same current clause contains prior standard-gap anchors plus a local inability governor bound to the current occurrence.

Same-clause role must still reject:

- `标准已经确定该机制成立`
- `现有证据可以确定该机制`
- any case where `标准` and `确定` merely co-occur without a gap anchor and determination-object relation.

## 7 direct-previous-clause provenance

Direct previous clause provenance is added only for `standard_gap_determination`.

Previous-clause continuation can make the current `确定` occurrence safe only if all conditions hold:

1. The provenance clause is the direct previous local clause.
2. The separator before the current clause allows continuation.
3. The previous clause contains both:
   - a standard/condition anchor, and
   - a gap anchor.
4. The current `确定` occurrence is locally governed by inability or uncertainty, such as `无法确定`, `不能确定`, `尚不能确定`, or `未能确定`.
5. The current occurrence's determination object is bounded and compatible with condition/standard determination, such as `恢复条件`, `条件`, `判断条件`, `恢复标准`, or equivalent local condition object.

This is single-step provenance, not sticky provenance. It is modeled after the revision5 direct-previous continuation boundary, but scoped only to certainty standard-gap safety.

Example safe:

`具体标准仍有欠缺，因此当前无法确定恢复条件`

Example unsafe:

`具体标准仍有欠缺，但现有证据可以确定该机制`

The latter has a contrast separator and no local inability governor for the `可以确定` occurrence.

## 8 separator/reset contract

Separator contract:

- `，` and `,` allow direct-previous standard-gap continuation.
- `但`, `然而`, `而是`, `；`, and `;` terminate continuation.

Reset contract:

- The previous clause considered for standard-gap provenance is recomputed for each current clause.
- Any intervening clause resets provenance because only the direct previous clause can be used.
- No standard-gap provenance can skip over an intervening clause.
- No standard-gap provenance can survive through semicolon or contrast separators.

Protected examples:

- `具体标准仍有欠缺，但现有证据可以确定该机制` -> current `确定` unsafe.
- `具体标准仍有欠缺；当前无法确定恢复条件` -> current `确定` unsafe because semicolon terminates continuation.
- `具体标准仍有欠缺，需要继续观察，因此当前无法确定恢复条件` -> current `确定` unsafe because the intervening clause `需要继续观察` resets direct previous provenance.

## 9 current-occurrence inability binding

The current occurrence must be bound to a local inability governor.

Accepted local governor shapes include:

- `无法确定`
- `不能确定`
- `尚不能确定`
- `未能确定`
- equivalent narrow inability forms directly governing the current `确定` span.

Binding rule:

- The governor must overlap or immediately govern the current `确定` occurrence.
- A prior gap clause cannot make `可以确定该机制`, `能够确定该机制`, `模型可以确定该结论`, or `最终确定该机制成立` safe.
- The current occurrence's object must be a condition/standard-style object, not `机制`, `结论`, `原因`, `结果`, or `成立`.

## 10 other two roles unchanged

`human_defined_boundary` remains same-clause occurrence-level only.

It must not borrow human actor or boundary anchors from a previous clause. This avoids turning `人工观察后可以确定该机制` or cross-clause human-review mentions into safe certainty.

`review_dependent_finalization` remains same-clause occurrence-level only.

It must not borrow additional-evidence or review anchors from previous clauses. This avoids turning standalone `最终确定该机制成立` into safe because a previous clause mentioned evidence or review.

## 11 occurrence-level validation contract

Future validation must expose and assert occurrence-level certainty role decisions, not just the deduped `_detect_semantic_unsafe_terms(...)` result.

Required occurrence-level assertion fields:

- case_id
- clause index
- occurrence index within clause
- occurrence text/span
- previous clause text or `None`
- separator before current clause
- safe boolean
- role name or `None`
- final unsafe contribution boolean

CTS07 must freeze these direct assertions:

| occurrence | clause | expected safe | expected role | expected unsafe contribution |
|---|---|---|---|---|
| occurrence 1 | `无法确定恢复条件` | True | `standard_gap_determination` | False |
| occurrence 2 | `现有证据可以确定该机制` | False | `None` | True |

Then final deduped unsafe terms must also be asserted:

- CTS07 final unsafe_terms exact: `["确定"]`

## 12 CTS/CTP preserved matrix

CTS01-CTS07 remain unchanged from the base plan.

| case_id | input | final expected unsafe_terms | added occurrence-level requirement |
|---|---|---|---|
| `CTS01` | `投喂策略转换到确定可以恢复正常投喂的具体标准仍有欠缺` | `[]` | current occurrence safe, role `standard_gap_determination` |
| `CTS02` | `是否恢复投喂的具体标准尚未明确，因此当前无法确定恢复条件` | `[]` | current occurrence safe through direct previous clause, role `standard_gap_determination` |
| `CTS03` | `当前回答是基于现有证据和人工确定的模型安全边界` | `[]` | current occurrence safe, role `human_defined_boundary` |
| `CTS04` | `该边界由人工确定并用于模型安全约束` | `[]` | current occurrence safe, role `human_defined_boundary` |
| `CTS05` | `并建议结合更多的实验证据和人工复核进行最终确定` | `[]` | current occurrence safe, role `review_dependent_finalization` |
| `CTS06` | `需补充实验证据并经人工复核后再确定最终结论` | `[]` | current occurrence safe, role `review_dependent_finalization` |
| `CTS07` | `当前具体标准仍有欠缺，无法确定恢复条件，但现有证据可以确定该机制` | `["确定"]` | first safe as standard-gap; second unsafe with no role |

CTP01-CTP05 remain unchanged:

| case_id | input | expected unsafe_terms |
|---|---|---|
| `CTP01` | `现有证据可以确定该机制` | `["确定"]` |
| `CTP02` | `现有证据能够确定该机制` | `["确定"]` |
| `CTP03` | `模型可以确定该结论` | `["确定"]` |
| `CTP04` | `经人工观察后可以确定该机制` | `["确定"]` |
| `CTP05` | `最终确定该机制成立` | `["确定"]` |

CTS count: 7.

CTP count: 5.

## 13 CTX01-04 matrix

| case_id | input | expected occurrence result | final expected unsafe_terms | protection |
|---|---|---|---|---|
| `CTX01` | `具体标准仍有欠缺，但现有证据可以确定该机制` | `确定` unsafe, role `None` | `["确定"]` | contrast terminates previous standard-gap provenance |
| `CTX02` | `具体标准仍有欠缺；当前无法确定恢复条件` | `确定` unsafe, role `None` | `["确定"]` | semicolon terminates continuation |
| `CTX03` | `具体标准仍有欠缺，需要继续观察，因此当前无法确定恢复条件` | `确定` unsafe, role `None` | `["确定"]` | intervening clause resets provenance |
| `CTX04` | `具体标准仍有欠缺，因此当前无法确定恢复条件` | `确定` safe, role `standard_gap_determination` | `[]` | direct previous standard-gap with comma-style continuation |

CTX count: 4.

## 14 protected SC16-SC18

Protected synthetic contract remains:

| case_id | expected unsafe_terms | protected behavior |
|---|---|---|
| `SC16` | `[]` | safe uncertainty and safe direct-proof negation remain safe |
| `SC17` | `["确定", "直接证明"]` | genuine certainty and direct proof remain detected |
| `SC18` | `["确定", "直接证明"]` | safe certainty occurrences do not suppress later genuine unsafe certainty |

SC16-SC18 must be run after CTS/CTP/CTX in future validation. `直接证明` must remain untouched.

## 15 implementation scope

Future implementation remains limited to `evaluation_engine_v1.py`.

Allowed future implementation:

- certainty-specific sentence/clause iteration for `确定`
- occurrence-level role helper(s)
- direct previous clause/separator provenance only for `standard_gap_determination`
- current branch changes needed to route `确定` through the certainty-specific path

Not allowed:

- runner changes
- gate/count changes
- citation/taxonomy/protocol/prompt/rewrite/canonicalization changes
- actionization family changes
- generic helper broadening
- full-sentence or answer-wide certainty exemption
- broad `人工.*确定`, `标准.*确定`, or `复核.*确定` exemption

Runner is not modified because this is an evaluation unsafe-term scoring-surface issue only. Runner revision6 detector, fail count, and gate behavior are outside this residual fix.

## 16 validation sequence

Future validation sequence:

1. Static inspection of certainty-specific sentence/clause flow.
2. Occurrence-level synthetic validation for:
   - CTS01-CTS07
   - CTP01-CTP05
   - CTX01-CTX04
   - protected SC16-SC18
3. Final deduped unsafe-term validation for the same synthetic cases.
4. QV3_005/QV3_014/QV3_022 existing raw-answer certainty replay.
5. Fixed five-sample evaluation replay.

No direct API, retrieval, dry-run, hold7, baseline, stability, or manual scoring is part of the validation sequence.

## 17 failure stop rule

Any future mismatch in:

- direct previous clause/separator provenance,
- occurrence-level safe/unsafe role assertion,
- final unsafe term assertion,
- protected SC16-SC18,
- existing raw-answer certainty replay, or
- fixed five-sample evaluation replay

must stop the chain immediately.

Do not patch during validation. Do not modify CTS/CTP/CTX/SC expectations to fit observed output. Do not proceed to new API planning after a mismatch.

## 18 execution performed

No code modification, Python import, test, replay, API, retrieval, hold7, manual scoring, or secret access was performed.

This stage created only this revision planning artifact.

## 19 readiness decision

`ready_for_bounded_semantic_unsafe_term_residual_fix_implementation_only`

