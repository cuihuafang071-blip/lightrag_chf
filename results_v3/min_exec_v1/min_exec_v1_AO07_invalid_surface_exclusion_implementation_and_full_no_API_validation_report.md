# AO07 invalid-surface exclusion implementation and full no-API validation report

## 1. Stage

Stage:

`one_bounded_AO07_invalid_surface_exclusion_implementation`

Objective:

`implement_AO07_claim_unit_invalid_surface_exclusion_run_IX_AO_and_all_no_API_release_gates_then_stop`

One bounded production/harness revision was completed. Validation then ran in the authorized order and reached no mismatch.

No API, model, retrieval, hold7 dry-run, regeneration, scoring run, or stability run was performed. No dotenv file, secret, or environment-variable value was accessed.

## 2. Authorized diff

Production modified:

- `evidence_constrained_explanation_controller_v1.py`

Validation modified:

- `results_v3/min_exec_v1/validate_bounded_final_method_controller_contract_alignment.py`

Report created:

- `results_v3/min_exec_v1/min_exec_v1_AO07_invalid_surface_exclusion_implementation_and_full_no_API_validation_report.md`

No runner, citation parser, structured schema, taxonomy, evaluation, prompt, canonicalizer, knowledge/question input, expected value, frozen artifact, or historical artifact was modified.

## 3. Scanner authority

The controller's existing authoritative `scan_alias_surfaces()` and its immutable `AliasSurfaceScan.occurrences` were reused directly. Every occurrence already supplies:

- raw surface;
- start and end offsets;
- authoritative occurrence kind;
- parsed alias and allowed-map membership.

Taint reasons are derived only from existing occurrence kinds. An occurrence is clean only when its kind is `exact_local_alias`; every other scanner-emitted citation kind is invalid for ClaimUnit provenance. This covers malformed, bare, nested, grouped, full-width/malformed, exact-shape unknown aliases, direct global IDs, and valid-plus-invalid mixtures.

The invalid postposed classifier blanks the authoritative occurrence spans and tests only whether non-citation remainder is punctuation/whitespace. It does not parse, normalize, repair, or reclassify citation syntax. No parallel citation regex, parser, or detector was added.

Authority stop:

`not_triggered`

## 4. Taint implementation

Controller-local fields were added to `ClaimUnit` and `ClaimUnitBindingAudit`:

- `claim_unit_invalid_surface_tainted`;
- `invalid_surface_taint_reasons`.

The unified controller authority is:

`claim_unit_provenance_eligible(unit) = unit.material and not unit.claim_unit_invalid_surface_tainted`

During ClaimUnit construction:

1. a substantive unit is scanned once by the existing scanner;
2. any non-exact-valid occurrence taints the whole unit;
3. mixed valid-plus-invalid surfaces clear authoritative bound relation keys rather than salvaging the valid subspan;
4. an invalid immediate postposed citation-only fragment taints the immediately preceding material unit in the same body field and grants no alias binding;
5. an invalid postposed fragment does not propagate across fields or across another material unit;
6. `citation_trace` is outside ClaimUnit construction and cannot taint body units.

Tainted material units remain present in audit. They are not deleted or normalized.

## 5. Route exclusion

Eligibility is checked before exact alias and candidate resolution. A tainted unit therefore emits empty:

- `alias_bound_relation_keys`;
- `anchor_candidate_relation_keys`;
- `unique_anchor_relation_key`;
- `path_candidate_relation_keys`;
- `resolved_relation_bindings`.

Candidate enumeration does not run for a tainted unit.

Downstream exclusion is complete:

| Route/consumer | Result for tainted unit |
| --- | --- |
| exact local alias | excluded |
| approved postposed alias | excluded |
| unique exact endpoint | candidate enumeration skipped |
| exact path alias | excluded with alias binding |
| constituent/path composition | no constituent sequence or path candidate |
| non-primary activation | no activation provenance exists |
| support-state satisfaction | unit cannot enter bound role set |
| direct missing-edge satisfaction | eligibility required |
| endpoint-only missing-edge satisfaction | eligibility required before candidate matching |
| support promotion | no exact resolved supported provenance |
| relation licensing | tainted bound keys are non-authoritative; unit is untyped |
| canonicalization provenance | support/relation pass cannot derive from the tainted unit; citation hard fail remains independent |

Supported tainted units are explicitly retained as `untyped_material_claim`. Tainted unsupported, missing-edge, and human-review units remain `untyped_material_disclosure`. Existing relation, missing-edge, composition, adjacent-drift, semantic, and action checks remain additive.

## 6. Postposed/trace boundary

Clean approved immediately-postposed alias binding remains unchanged and passed PB plus IX03.

Invalid immediate postposed citation-only behavior is covered by IX04:

- authoritative occurrence spans identify the invalid fragment;
- the preceding material unit becomes tainted;
- its prior valid relation key is cleared;
- no endpoint or path fallback occurs;
- the unit remains untyped.

Trace-only malformed behavior is covered by IX05:

- no body ClaimUnit is tainted;
- raw citation/trace surface failure remains;
- structured non-primary activation remains disabled;
- body occurrence stream, trace order, missing/extra/duplicate diagnostics, and order mismatch remain unchanged;
- trace grants no binding or satisfaction authority.

## 7. Primary and clean-unit behavior

Primary support and primary missing-edge activation remain unconditional and metadata-derived.

IX08 proves that a tainted primary disclosure unit cannot satisfy its expectation while the primary expectation remains active through `primary_non_full_relation`; the result is an omitted active obligation plus untyped disclosure.

Clean isolation is preserved:

- IX02: clean no-citation unique endpoint binding passes;
- IX03: clean exact local and clean approved postposed alias binding pass;
- IX06: a clean unit in the same body field binds, activates, and satisfies independently while the malformed sibling unit remains tainted and untyped;
- IX09: a clean disclosure activates/satisfies E7 while a separate tainted supported unit cannot promote it.

Raw citation hard failure still blocks the answer in mixed clean/tainted fixtures. A clean unit never repairs the invalid surface.

## 8. IX01-IX10

Validation command:

`python3 results_v3/min_exec_v1/validate_bounded_final_method_controller_contract_alignment.py --stage ix`

| Case | Result | Primary authority proven |
| --- | --- | --- |
| IX01 | PASS | AO07 tainted unit has no candidate, binding, path, activation, or satisfaction |
| IX02 | PASS | clean no-citation unique endpoint preserved |
| IX03 | PASS | clean exact and approved postposed alias preserved |
| IX04 | PASS | mixed same-unit and invalid postposed surfaces have no salvage |
| IX05 | PASS | trace-only malformed does not taint body; trace diagnostics preserved |
| IX06 | PASS | clean/tainted same-field units are isolated |
| IX07 | PASS | malformed path surface has no alias, endpoint, constituent, composition, or missing-edge authority |
| IX08 | PASS | primary remains active but tainted unit cannot satisfy |
| IX09 | PASS | tainted supported unit cannot promote; clean disclosure remains authoritative |
| IX10 | PASS | QV3_006, P30_NEW_04, QV3_019, and P30_NEW_05 protections preserved |

IX result:

`10/10 PASS`

## 9. AO01-AO19

Validation command:

`python3 results_v3/min_exec_v1/validate_bounded_final_method_controller_contract_alignment.py --stage ao`

AO result:

`19/19 PASS`

AO01-AO06 remained passing. AO07 now passes because the malformed P2 unit is tainted before endpoint candidate enumeration. AO08-AO14, AO15A-AO15D, and AO16 all passed, including path isolation, unique/ambiguous endpoint behavior, exact-supported promotion, E7 authority, sibling fanout exclusion, primary behavior, and QV3_006 causal/action protection.

## 10. Downstream gates

Validation ran strictly after IX and AO:

| Gate | Result |
| --- | --- |
| CP | `7/7 PASS` |
| PB | `8/8 PASS` |
| M18 | `3/3 PASS` |
| C01/C02 | `2/2 PASS` |
| synthetic | `35/35 contract cases PASS` (`43/43 assertions`) |
| method | `18/18 contract cases PASS` (`24/24 assertions`) |
| typed safety | `10/10 PASS` |
| protected regressions | `86/86 PASS` |

C2 remains audit-only. Automatic-control decision emission remains false.

## 11. Protected replays

Immutable hold7 pure stored-object replay:

- samples: `7/7`;
- assertions: `15/15`;
- deterministic repeatability: PASS;
- all required blocked outcomes: PASS;
- automatic-control emitted count: `0`.

Valid manual artifact pure stored-object replay:

- samples: `7/7`;
- assertions: `8/8`;
- deterministic repeatability and sample order: PASS;
- QV3_019 citation protection: PASS;
- QV3_006 causal/feeding blocker: PASS;
- P30_NEW_05 exact E7 activation/satisfaction, no E7 promotion, and no P4/E26-E28 fanout: PASS;
- all required blocked outcomes: PASS;
- automatic-control emitted count: `0`.

No artifact was rewritten. No API/model/retrieval/regeneration path was called.

## 12. Diff audit

Baseline hashes:

- controller: `49cf063e650c1942ba7bc7c2df8d23dcd34586df16f8fd290ce557eb07b826d6`;
- AO harness: `92e8114f51681342a18b6ffcaa05f88a984bbb6fde02689409b0791fe5031463`.

Post-revision hashes:

- controller: `58ef29c5956318eef97607620b95a14998e46ea75f5a52fc9387344a034d6468`;
- AO/IX harness: `5dbccaedb4dc7b236bfc5c12b458b876b642ae9608f256e02e8af734e337bede`.

Protected unchanged hashes:

- runner: `7760221e70d8fd9dbda8ac7630fe5d68e3559973704346c22e5fa7377896fb6e`;
- taxonomy: `8e251dbbc20645a18bfb23d121688c34160cb563df857a46088985867f7c1d1e`;
- evaluation: `a2d69d04e510ddf0040764ecb06a22b1d99ca19dd0f3c33e358a276559e1f114`.

Production diff remained controller-only. Validation diff remained the authorized alignment harness only. No expected value was changed to match observed output.

## 13. First mismatch

First mismatch:

`none`

Every authorized stage completed. No second implementation revision was performed.

## 14. Conclusion

The AO07 root cause is closed by one controller-local, scanner-authoritative ClaimUnit eligibility boundary. Invalid decision-bearing surfaces now taint the whole material unit before any alias, endpoint, or path candidate enumeration. Tainted units retain raw citation failure, untyped audit, and independent relation/semantic/action blockers, while primary activation and independent clean units retain their existing authority.

IX, AO, every downstream no-API gate, immutable hold7 replay, and valid manual stored-object replay all passed. Protected QV3_006, P30_NEW_04, QV3_019, and P30_NEW_05 behavior remained intact. Automatic-control emitted count is `0` across protected replay observations and all controller decisions retain the hardcoded false emission boundary.

## 15. Readiness

`ready_for_final_method_release_candidate_freeze_review`
