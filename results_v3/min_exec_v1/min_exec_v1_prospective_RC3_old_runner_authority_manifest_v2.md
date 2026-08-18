# 1. Stage

```text
prospective_RC3_exact_old_runner_authority_candidate_hash_review_retry_after_manual_acquisition_only
```

This manifest records a read-only, exact-byte identity review of the manually acquired old-runner authority candidate. The review failed closed at the SHA256 gate.

# 2. Availability gate

Exact candidate path:

```text
results_v3/min_exec_v1/authority_candidates/run_evidence_constrained_path_tests_v3_pre_hook_candidate_20260714.py
```

Observed state:

```text
candidate_path_exists=true
candidate_is_regular_file=true
candidate_is_symlink=false
```

The path existed, so creation of this v2 manifest was permitted.

# 3. File identity

```text
file_type=Python script text executable, Unicode text, UTF-8 text
candidate_bytes=325676
candidate_mode=-rw-r--r--
candidate_mtime=Jul 16 15:25:55 2026
observed_sha256=e7029d4883af24eb82d2734fd68d8a37e471985160154c50c502b1cd94f573d2
target_sha256=960243935e21c2681738633747c72b5d61a28933629c59ff8f17e434998eedb3
```

The byte count and hash were computed from the file as stored. No BOM, newline, encoding, trailing-byte, or other normalization was applied. Modification metadata is auxiliary only.

# 4. Exact hash decision

Mandatory comparison:

```text
observed_sha256 == target_sha256
e7029d4883af24eb82d2734fd68d8a37e471985160154c50c502b1cd94f573d2
!=
960243935e21c2681738633747c72b5d61a28933629c59ff8f17e434998eedb3
```

Decision:

```text
exact_target_match=false
```

The candidate is not the exact old-runner source authority identified by the frozen target SHA256. Text similarity, AST similarity, semantic equivalence, or acquisition provenance cannot replace this failed byte-identity gate.

# 5. Auxiliary source-shape audit

Not performed. The auxiliary audit was conditional on an exact SHA256 match, and that prerequisite failed.

```text
RC1_RC2_RC3_flags=not_inspected
resolve_occurrence_polarity_contract_version=not_inspected
direct_no_retry_wrapper_call=not_inspected
ProviderCallEnvelope_absence=not_inspected
ProviderInvokeOnce_absence=not_inspected
run_records_provider_envelope_absence=not_inspected
validation_fake_seam_absence=not_inspected
```

No source-shape or equivalence claim is made.

# 6. Identity separation

```text
old_candidate_target_sha256=960243935e21c2681738633747c72b5d61a28933629c59ff8f17e434998eedb3
candidate_observed_sha256=e7029d4883af24eb82d2734fd68d8a37e471985160154c50c502b1cd94f573d2
current_runner_sha256=e7029d4883af24eb82d2734fd68d8a37e471985160154c50c502b1cd94f573d2
candidate_matches_current_runner=true
candidate_matches_old_target=false
```

The candidate's observed SHA256 is identical to the current runner's observed SHA256, not the frozen old-runner SHA256. The current runner and candidate were not modified, rewritten, normalized, or rolled back.

# 7. Files modified

Created only:

```text
results_v3/min_exec_v1/min_exec_v1_prospective_RC3_old_runner_authority_manifest_v2.md
```

Existing files modified: none. The v1 manifest was not overwritten. The candidate and current runner were preserved byte-for-byte.

# 8. Operation counts

```json
{
  "python": 0,
  "import": 0,
  "ast": 0,
  "py_compile": 0,
  "test": 0,
  "api": 0,
  "provider": 0,
  "retrieval": 0,
  "generation": 0,
  "dry_run": 0,
  "replay": 0
}
```

Only permitted read-only `stat`, `file`, and `shasum` checks were used before creating this manifest. No Git write operation was performed, no validation-support seam was implemented, and no secret was read.

# 9. Interpretation boundary

This review establishes only that the available candidate does not match the frozen old-runner SHA256 and instead has the same SHA256 as the current runner. It does not restore old-runner source authority, prove hook equivalence, validate the hook or ledger, authorize validation execution, or authorize any API/provider execution.

# 10. Readiness decision

```text
old_runner_authority_candidate_hash_mismatch_stop
```
