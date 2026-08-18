# RC2 Acceptance-Path Contract Implementation and No-API Validation Report

## 1. Stage

- Stage: `one_bounded_RC2_acceptance_path_contract_implementation`.
- Approved design and plan were used as the implementation authority.
- The one-revision rule was honored: all code and validation changes were completed before the first formal matrix invocation.
- The first formal mismatch occurred in TP and all further work stopped. No second code revision or expected-value change was made.

## 2. Authorized diff

Modified production files:

1. `evidence_constrained_explanation_controller_v1.py`
2. `run_evidence_constrained_path_tests_v3.py`
3. `semantic_boundary_taxonomy.py`

Modified validation file:

4. `results_v3/min_exec_v1/validate_bounded_final_method_controller_contract_alignment.py`

Created report:

5. `results_v3/min_exec_v1/min_exec_v1_RC2_acceptance_path_contract_implementation_and_no_API_validation_report.md`

No other file was modified. Pre-existing untracked files were left untouched.

Diff before this report: 4 files, 1,805 insertions, 6 deletions.

## 3. RC2 activation and RC1 isolation

- Added explicit CLI entry: `--final-method-rc2-acceptance-contract`.
- Added explicit controller parameter and version: `final_method_rc2_acceptance_contract_v1`.
- Default dispatch remains the existing RC1 controller path.
- RC1 generation protocol does not implicitly enable RC2; the RC2 flag/parameter must be explicitly supplied.
- No sample text or sample ID selects RC2.
- RC2 audit records acceptance-contract and polarity-classifier versions.
- Static import/signature checks passed.
- Full RC1 compatibility behavior is not proven because the required compatibility gates were not reached after the TP mismatch.

## 4. Implemented production surface

The bounded diff includes:

- frozen/effective scope fields and immutable active/effective authority snapshots;
- raw active-authority freeze before attachment;
- closed governance-only material classes;
- native stable RC2 blocker codes;
- deterministic attachment plan, refusal codes, and global matching audits;
- in-memory candidate construction and deterministic trace reconstruction;
- complete candidate revalidation with non-primary activation freeze;
- mutual exclusion between typed attachment and boundary canonicalization;
- shared taxonomy-owned occurrence action/relation polarity;
- selected-answer provenance;
- additive RC2 audit serialization with legacy RC1 payload filtering;
- explicit runner activation and RC2-only semantic-risk adapter.

No prompt, protocol, wrapper, evaluation, structured/no-retrieval runner, data, question, path, expected, or artifact file was modified.

## 5. Static checks before formal validation

- AST parse: 4/4 authorized source/validation files passed.
- Import and signature check: passed.
- Explicit RC2 CLI flag present: yes.
- Explicit controller acceptance-contract parameter present: yes.
- RC2 contract version and polarity classifier version importable: yes.

These checks did not execute a harness, provider, retrieval, replay, or dry-run.

## 6. Planned RC2 matrix implementation

All 77 cases were added to the validation harness:

- TP 14
- DA 14
- ES 10
- AP 12
- RP 10
- H7SO 7
- PR 10

H7SO is marked as RC2 counterfactual stored-object evaluation and checks the immutable RC1 artifact hash and frozen 0/7 accepted conclusion.

## 7. Formal validation result

The required sequence began with TP.

- TP01–TP07: PASS.
- TP08: first mismatch.
- TP result at stop: 7/14 passed.
- Total RC2 result at stop: 7/77 passed.
- DA, ES, AP, RP, H7SO, PR: not run.

Exact mismatch:

- Stage: `rc2_TP_typed_provenance`
- Case: `TP08`
- Expected: domain-bearing generic review remains an untyped material disclosure.
- Observed: `support_state_before.stable_blocker_codes == []`.

Static cause analysis after stopping: the TP08 fixture text contains both exact endpoint concepts of the sole E1 authority (`水质风险` and `健康风险`). The existing exact unique-endpoint route therefore provides typed provenance. This means the fixture did not represent the intended “generic review without unique authority” condition. Per authorization, neither fixture nor expected assertion was revised.

## 8. RC1 compatibility gates

Not run because TP08 was the first mismatch:

- GP 0/9 run
- FA 0/6 run
- IX 0/10 run
- AO 0/19 run
- CP 0/7 run
- PB 0/8 run
- M18 0/3 run
- C01/C02 0/2 run
- synthetic 0/35 run
- method 0/18 run
- typed 0/10 run
- regressions 0/86 run
- replay 0/15 run
- manual replay 0/8 run

No expected file was modified.

## 9. Protected invariants

The implementation contains explicit no-salvage, primary, activation, trace, action, and adjacent guards, but the protection matrices were not reached. Therefore complete validation cannot be claimed for:

- malformed/invalid/grouped/direct-ID no-salvage;
- P30_NEW_04 primary P1 guard;
- P30_NEW_05 conflict/adjacent guard;
- QV3_019 citation hard fail;
- genuine/mixed positive action hard block;
- non-primary exact activation only.

RC1 repository identity and artifact identity were independently rechecked and remained unchanged.

## 10. Identity and hashes

- Current HEAD: `d774551a438679acb136c4bac41868eeab4de448`.
- RC1 tag target: `d774551a438679acb136c4bac41868eeab4de448`.
- RC1 artifact SHA256: `84a50891078bb1aa4113fc95062dc6e8cae61fc24eb9f0b08e5aa79a92696239` (unchanged).

New source hashes before this report:

- controller: `9fc07b68c1d150a7c628abd50304ce70d3c098496611bcf412c4d868e1f0e93e`
- evidence runner: `49eca7c428fec6033bd1f303ab0cfcef0b06e5f72114216b50b43649681c938e`
- taxonomy: `63c7f259bd0340d2560f7577a9f006f117c298d58831be274fa5c465202912dc`
- validation harness: `56cd475191e488b8dbb6212e3b80201b09399376a1280400355a767d98065a74`

## 11. Prohibited operations audit

- API performed: no.
- Model performed: no.
- Retrieval performed: no.
- Dry-run performed: no.
- Replay performed: no.
- Manual scoring performed: no.
- Git add/commit/tag performed: no.
- Secret or `.env` accessed: no.
- RC1 artifact modified: no.

## 12. First mismatch and stop

First mismatch: `TP08` — intended generic-review fixture resolved through the existing unique exact endpoint binding, leaving no stable typed blocker.

The implementation and remaining gates are unvalidated and must not be treated as an RC2 release candidate. No second revision was attempted.

## 13. Readiness

Readiness decision: `blocked_by_RC2_implementation_or_no_API_validation_failure`
