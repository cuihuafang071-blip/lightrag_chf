# RC3 explicit contract routing and version-gate design plan

## 1. Stage and immutable RC1/RC2 identity

Stage: `RC3_explicit_contract_routing_and_version_gate_design_plan_only`.

This is a static design only. It does not modify source, run tests or a provider observation, change frozen artifacts, or create a Git object.

Frozen identities remain unchanged:

- RC1 commit/tag target: `d774551a438679acb136c4bac41868eeab4de448`, `aquaculture-final-method-v1.0.0-rc1`.
- RC2 commit/tag target: `56b6f9d3868a1d7cc178ea920f69e8ac7f595478`, `aquaculture-final-method-v1.0.0-rc2`.
- RC2 acceptance contract: `final_method_rc2_acceptance_contract_v1`.
- RC2 polarity classifier literal: `rc2_occurrence_polarity_v1`.

RC3 is a prospective, explicit polarity-only choice. It does not change the RC1 or RC2 acceptance contract, retrieve evidence, change generation, or precommit a pass result for P30_NEW_03.

## 2. Confirmed version-gate mismatch

The prior implementation-stage mismatch is confirmed:

`version_gate_not_available_without_cross_surface_change`

`classify_action_occurrences` currently accepts only `text`, `field`, and `claim_unit_id`. The controller selects only RC1 versus RC2 through `acceptance_contract_version`, and its RC2 path invokes the classifier without a polarity version. The runner has an RC2 flag and routes both its risk detector and controller to RC2, but has no independent occurrence-polarity literal.

Consequently, a taxonomy-only RC3 behavior change would silently alter the frozen RC2 path. The routing boundary must be explicitly plumbed through the three authorized future files, not inferred from sample text, an environment variable, or mutable global state.

## 3. Current call graph and all classifier call sites

The statically inspected action-classifier graph is:

1. Runner CLI parses `--final-method-rc2-acceptance-contract` and passes the corresponding boolean to `run_records`.
2. `run_records` selects `detect_all_non_evidence_risks_rc2` when that boolean is true. This function calls `classify_action_occurrences(answer)` on the whole answer with no field context, then retains or downgrades legacy semantic-risk entries according to the returned hard/non-hard literals.
3. `run_records` calls `run_evidence_constrained_controller` with RC2 acceptance-contract literal when the same boolean is true.
4. `run_evidence_constrained_controller` selects `_run_evidence_constrained_controller_rc2` for that acceptance contract.
5. `_run_evidence_constrained_controller_rc2` calls `assess_boundary_risks_rc2` for raw and candidate answers.
6. `assess_boundary_risks_rc2` iterates ClaimUnits and calls `classify_action_occurrences(unit.text, field=unit.field, claim_unit_id=unit_id)`. This is the field-aware action classification that can reach `missing_edges`.
7. Taxonomy returns `ActionPolarityAssessment`; controller aggregates only its existing hard categories and occurrence audit into `BoundaryRiskAssessment`; runner serializes that controller audit.

No further action-classifier call site appears in the permitted source set. `evaluation_engine_v1.py` does not consume this version or add a parallel action-polarity detector. Relation classification is separate and remains outside RC3.

## 4. Routing design alternatives

### A. Independent polarity version parameter

Add an immutable literal parameter named `occurrence_polarity_contract_version`. The runner explicitly resolves and passes it; the controller verifies compatibility with its already selected acceptance contract and forwards it; taxonomy dispatches the one shared classifier by that literal.

Advantages: the scope of change matches the sole new behavior; RC2 acceptance remains `final_method_rc2_acceptance_contract_v1`; the literal is visible in occurrence audit; direct callers can retain a frozen RC2 default; unknown values can fail closed at every boundary.

Risk: it requires small plumbing changes in runner and controller. This is acceptable because those changes only propagate/select/audit a literal and fit the permitted future three-file surface.

### B. New controller acceptance contract

Create a new `final_method_rc3_acceptance_contract_v1` and route RC3 through a third controller branch.

Not selected. The proposed change is only action-occurrence polarity inside a bounded `missing_edges` scope. A new acceptance contract would misleadingly suggest changes to citation, typed provenance, relation, scope, attachment, final acceptance, or controller aggregation. It expands the authority boundary and makes RC2-compatible audit consumers harder to reason about.

### C. Taxonomy wrapper or implicit dispatch

Create a second classifier wrapper, a global taxonomy mode, or a wrapper selected by text/field heuristics.

Not selected. A wrapper risks duplicate classifier authority; a global mutable mode is non-auditable; text selection could become sample-specific or implicit. A default that silently chooses RC3 also violates fail-closed versioning.

## 5. Selected minimal routing contract

Select option A: an independent, explicit `occurrence_polarity_contract_version`.

Future immutable literals:

```text
rc2_occurrence_polarity_v1
rc3_occurrence_polarity_v1
```

Rules:

- RC1 has no occurrence-polarity contract and must not receive a polarity literal.
- RC2 explicitly or by backward-compatible omission resolves only to `rc2_occurrence_polarity_v1`.
- RC3 requires both the existing explicit RC2 acceptance-contract flag and a new explicit RC3 polarity flag. It resolves only to `rc3_occurrence_polarity_v1`; it does not create an RC3 acceptance contract.
- The CLI must reject the RC3 polarity flag without the explicit RC2 acceptance-contract flag.
- Unknown, empty, or incompatible explicit versions raise a deterministic error before classification. No component guesses RC3.
- The same resolved literal is passed to the runner whole-answer risk classifier and to all raw/candidate ClaimUnit action classifications in the controller.

The RC3 taxonomy branch alone may add `coordinated_missing_edge_continuation`. It is subject to the approved field, sentence, connector, predicate, independent-predicate, and refusal constraints. Its action occurrence remains in the audit and it does not alter any other contract surface.

## 6. Exact future function signatures

The following are proposed future signatures, not implemented here.

In `semantic_boundary_taxonomy.py`:

```text
RC2_OCCURRENCE_POLARITY_CONTRACT_VERSION = "rc2_occurrence_polarity_v1"
RC3_OCCURRENCE_POLARITY_CONTRACT_VERSION = "rc3_occurrence_polarity_v1"

def classify_action_occurrences(
    text: str,
    *,
    field: str = "",
    claim_unit_id: str = "",
    occurrence_polarity_contract_version: str = RC2_OCCURRENCE_POLARITY_CONTRACT_VERSION,
) -> ActionPolarityAssessment:
    ...
```

The function must validate the literal against a fixed supported-version set and raise `ValueError` for unknown values. RC2 keeps its current branch byte-for-byte in behavior; RC3 calls a single private, responsibility-limited coordination-scope helper only after the existing authoritative action, missing-predicate, and segmentation mechanisms have identified the occurrence.

In `evidence_constrained_explanation_controller_v1.py`:

```text
def assess_boundary_risks_rc2(
    representation: AnswerDisclosureRepresentation,
    raw_semantic_risks: list[str] | tuple[str, ...],
    *,
    occurrence_polarity_contract_version: str,
) -> BoundaryRiskAssessment:
    ...

def _run_evidence_constrained_controller_rc2(
    *,
    ...,
    occurrence_polarity_contract_version: str,
) -> EvidenceConstrainedDecision:
    ...

def run_evidence_constrained_controller(
    *,
    ...,
    acceptance_contract_version: str = RC1_ACCEPTANCE_CONTRACT_VERSION,
    occurrence_polarity_contract_version: str | None = None,
) -> EvidenceConstrainedDecision:
    ...
```

The public controller resolver is exact:

- RC1 with `None` preserves its current route; RC1 with any polarity literal fails closed as incompatible.
- RC2 with `None` resolves to `rc2_occurrence_polarity_v1` for backward compatibility only.
- RC2 with the RC2 or RC3 literal forwards that literal; any other literal fails closed.

Both raw and candidate calls to `assess_boundary_risks_rc2` receive the same resolved literal. No blocker aggregation, attachment whitelist, or acceptance condition is changed.

In `run_evidence_constrained_path_tests_v3.py`:

```text
def detect_all_non_evidence_risks_rc2(
    answer: str,
    gate_context: list[str],
    dry_run: bool,
    *,
    occurrence_polarity_contract_version: str = RC2_OCCURRENCE_POLARITY_CONTRACT_VERSION,
) -> list[str]:
    ...

def run_records(
    ...,
    final_method_rc2_acceptance_contract: bool = False,
    occurrence_polarity_contract_version: str | None = None,
) -> list[EvidenceQuestionResult]:
    ...
```

Add a literal CLI switch such as `--final-method-rc3-occurrence-polarity-contract`. A small resolver/preflight helper may return `None`, RC2 literal, or RC3 literal from the explicit flags. It must reject RC3 without RC2 before record execution. `run_records` forwards the resolved literal to both the RC2 risk detector and controller; it does not otherwise alter retrieval, prompt construction, model invocation, retries, cache, atomic output, or result selection.

## 7. Exact future file/function modification surface

Only these future production files are required:

| File | Future limited changes |
| --- | --- |
| `semantic_boundary_taxonomy.py` | Supported polarity-version literals; classifier version validation/dispatch; one RC3-only bounded coordination helper; additive occurrence/assessment version and scope-audit data. |
| `evidence_constrained_explanation_controller_v1.py` | Resolve/validate independent polarity literal against RC1/RC2 acceptance routing; forward it to raw/candidate RC2 boundary assessments; serialize returned version without changing aggregation. |
| `run_evidence_constrained_path_tests_v3.py` | Add explicit RC3 flag and preflight; resolve/forward the literal to existing RC2 risk/controller calls; serialize the literal in existing RC2 audit payload. |

No change is proposed for `evaluation_engine_v1.py`, prompt, protocol, wrapper, citation parser, data, questions, paths, expected results, attachment policy, or generated/historical artifacts.

## 8. Default and unsupported-version behavior

Defaults must be narrow and deterministic:

| Caller state | Acceptance route | Polarity route | Result |
| --- | --- | --- | --- |
| Existing RC1 call, no polarity literal | RC1 | none | Current RC1 behavior unchanged. |
| Existing RC2 controller/runner call, omitted polarity literal | RC2 | frozen RC2 literal | Current RC2 behavior unchanged. |
| Explicit RC2 literal | RC2 | RC2 | Current RC2 behavior unchanged. |
| Explicit RC3 flag plus explicit RC2 flag | RC2 | RC3 | Only RC3 coordination assessment can be selected. |
| RC3 literal without RC2 acceptance | invalid | invalid | Fail closed before execution. |
| Unknown/empty/incompatible literal | invalid | invalid | `ValueError`; no fallback. |

The backward-compatible RC2 default is not an implicit RC3 selection. RC3 is reachable only by its explicit CLI literal and propagated value.

## 9. RC1/RC2 compatibility invariants

- RC1 does not import or select RC3 behavior; omission preserves its legacy route and audit rendering.
- RC2's default literal remains `rc2_occurrence_polarity_v1`; no existing flag, sample text, field text, or environment state selects RC3.
- Taxonomy remains the sole action-polarity authority. Runner and controller only pass/record its literal and consume its existing assessment shape.
- Controller hard blocker aggregation, attachment pre-enumeration stop, typed/citation/relation/scope checks, selected-answer provenance, final decision rules, and automatic-control emission remain unchanged.
- P30_NEW_04, QV3_013, QV3_019, and P30_NEW_05 genuine action occurrences stay hard under both RC2 and RC3.
- P30_NEW_01 and QV3_006 independent typed, missing-edge, or disclosure blockers remain untouched.
- P30_NEW_03 is not declared accepted by this route; the polarity result is only one input to existing aggregation.

## 10. RC3 provenance and audit serialization

The audit must identify both contracts separately:

```text
acceptance_contract_version = final_method_rc2_acceptance_contract_v1
occurrence_polarity_contract_version = rc3_occurrence_polarity_v1
polarity_classifier_version = rc3_occurrence_polarity_v1
```

For additive compatibility, retain the existing `polarity_classifier_version` field and add an explicit `occurrence_polarity_contract_version` field to `ActionPolarityAssessment` and `BoundaryRiskAssessment`, defaulted to the frozen RC2 literal for legacy RC2 construction. Action `DecisionOccurrenceAudit` records the actual selected polarity literal. The RC3 coordination assessment also records, for each evaluated occurrence, predicate start/end, connector start/end, literal start/end, sentence start/end, and an activation or refusal reason. Existing relation audit need not be given a new detector or altered semantics.

Runner serialization must include the explicit field in the existing RC2-contract JSON/audit surface whenever the RC2 acceptance route is active. This makes the RC3 choice inspectable without changing raw answer, citation trace, provenance bindings, or output selection.

## 11. Combined implementation feasibility

The combined future implementation is feasible within exactly:

```text
semantic_boundary_taxonomy.py
evidence_constrained_explanation_controller_v1.py
run_evidence_constrained_path_tests_v3.py
```

The controller and runner changes are limited to literal parsing, compatibility validation, propagation to both existing classifier call paths, and audit serialization. Taxonomy remains the unique classifier and owns the only behavioral branch. This does not require prompt, generation flow, retrieval, provider, protocol, cache, evaluation, data, attachment whitelist, or acceptance-policy change.

## 12. Static/synthetic validation design, not executed

Future no-execution design obligations:

1. RC1 omission/default route: prove no polarity literal is accepted or selected and existing output/audit behavior remains legacy-compatible.
2. RC2 explicit and omitted routes: prove both resolve to the frozen RC2 literal and produce the same RC2 occurrence outcome.
3. RC3 explicit route: prove both runner whole-answer classifier invocation and controller ClaimUnit invocation receive the same RC3 literal.
4. Unknown or RC3-without-RC2 route: prove deterministic pre-execution failure with no fallback.
5. Audit consistency: prove action assessment, boundary-risk audit, serialized controller audit, and runner result payload show the same chosen literal.
6. OP01 through OP14: execute the already designed coordination positive, punctuation, contrast, recommendation, review, new-agent, genuine-management, and protected-sample synthetic matrix only in a separately authorized validation stage.
7. Frozen regression: prove RC1/RC2 default classifier outputs and protected blockers remain unchanged.

No API, provider observation, replay, dry-run, or evaluation-layer parallel detector is part of this matrix.

## 13. First-mismatch stop conditions

Stop a future implementation at the first finding that:

- requires a new acceptance contract instead of the independent polarity literal;
- requires prompt, generation-flow, protocol, wrapper, data, question, path, citation, typed, relation, scope, attachment-whitelist, automatic-control, or evaluation-detector modification;
- cannot propagate the same literal to runner and controller raw/candidate classifications;
- allows a missing/unknown value to choose RC3;
- requires a global mutable taxonomy state, sample ID, fixed sentence, fuzzy semantic equivalence, or a second classifier;
- makes any P30_NEW_04, QV3_013, QV3_019, or P30_NEW_05 real action non-hard; or
- changes the RC1 or default RC2 result.

The confirmed initial mismatch is `version_gate_not_available_without_cross_surface_change`. No additional design mismatch was found: explicit plumbing through the three listed files resolves it without expanding into a prohibited surface.

## 14. Readiness decision

`ready_for_bounded_RC3_version_gate_plumbing_and_occurrence_polarity_implementation_only`

This authorizes only a future bounded implementation of the described explicit version plumbing and the already approved occurrence-local RC3 rule. It does not authorize execution, validation, provider observation, rerun, manual scoring, or any widening of the contract.
