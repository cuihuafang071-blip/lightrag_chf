# AquaReason Phase A.5 Gitignore Boundary Hardening and Recheck V1

## 1. Scope

This Phase A.5 task changed only `.gitignore` to close the single engineering blocker identified by the Phase A provenance audit. It did not modify any scientific code, test, manuscript, report authority, runtime, JSON/JSONL asset, Stage8/E2/E3/S1 material, or scientific conclusion. No experiment, API, provider, or model call was run.

## 2. Gitignore Change

The following exact semantics were added under Data & Storage:

```gitignore
/aquareason_stage8_formal_frozen_v1_bundle/*
!/aquareason_stage8_formal_frozen_v1_bundle/formal_case_manifest.json
!/aquareason_stage8_formal_frozen_v1_bundle/formal_static_validation_summary.json
```

The whole top-level Stage8 copied bundle is now denied by default, with only the two previously audited safe metadata files explicitly available to Git. No unrelated ignore rule was changed.

## 3. Rights-Sensitive JSONL Protection Check

| File | Result | Matching rule |
|---|---|---|
| `aquareason_stage8_formal_frozen_v1_bundle/formal_public_cases.jsonl` | `IGNORED` | `.gitignore:49` bundle-wide deny rule |
| `aquareason_stage8_formal_frozen_v1_bundle/formal_hidden_gold.jsonl` | `IGNORED` | `.gitignore:49` bundle-wide deny rule |

Both files remain present locally and unchanged. Their previously recorded SHA-256 identities remain `7db3d6fb4978d24c51897b1252d23ed8ac5e23112996297c3edabc7873a493b4` and `6cb49f7c3e4bd66ff715af6e8589b2a6c07b6afa4ae2f32163c43d49b7acfd5d`, respectively.

## 4. Safe Metadata Availability Check

| File | Result | Git visibility |
|---|---|---|
| `aquareason_stage8_formal_frozen_v1_bundle/formal_case_manifest.json` | `NOT_IGNORED` | appears as an untracked file and remains eligible for exact Phase B allowlisting |
| `aquareason_stage8_formal_frozen_v1_bundle/formal_static_validation_summary.json` | `NOT_IGNORED` | appears as an untracked file and remains eligible for exact Phase B allowlisting |

`git check-ignore -v` reports the matching negation rules for these files; the definitive regression check was `git check-ignore -q` exit status `1` plus presence in `git ls-files --others --exclude-standard` and exact untracked status output.

## 5. Raw FWI / Secret Regression Check

- `git ls-files -- inputs/aquareason_stage2_fwi/Data-Campaign-Data` returned no paths: `RAW_FWI_TRACKED = NO`.
- Root `.env` exists, remains untracked, and remains ignored. Its contents were not read or printed.
- The Phase A tracked-secret result remains `TRACKED_SECRET_RISK_FOUND = NO`; this bounded regression did not expand into a new repository-wide secret audit.
- `git diff --name-only` lists only `.gitignore`; therefore `TRACKED_SCIENTIFIC_MODIFICATIONS = 0`.

## 6. Phase B Readiness

```text
PUBLIC_CASES_JSONL_IGNORED = YES
HIDDEN_GOLD_JSONL_IGNORED = YES
FORMAL_CASE_MANIFEST_NOT_IGNORED = YES
FORMAL_STATIC_VALIDATION_SUMMARY_NOT_IGNORED = YES
RAW_FWI_TRACKED = NO
ENV_FILE_IGNORED = YES
TRACKED_SECRET_RISK_FOUND = NO
TRACKED_SCIENTIFIC_MODIFICATIONS = 0
ONLY_EXPECTED_MODIFICATION = .gitignore
PHASE_B_READY = YES
```

Phase B remains separately authorized work. No Phase B command was executed.

## 7. Final Decision

```text
SCIENTIFIC_STATE = UNCHANGED
STAGE8_JSONL_IGNORE_BOUNDARY = HARDENED
RAW_FWI_BOUNDARY = PASS
SECRET_BOUNDARY = PASS
PHASE_B_READY = YES
GIT_ADD_EXECUTED = NO
GIT_COMMIT_EXECUTED = NO
GIT_TAG_EXECUTED = NO
GIT_PUSH_EXECUTED = NO
STOP_EXPERIMENT_EXPANSION = YES
FINAL_DECISION = PHASE_A5_PASS; SINGLE_GITIGNORE_BLOCKER_RESOLVED; WAIT_FOR_SEPARATE_PHASE_B_AUTHORIZATION
```
