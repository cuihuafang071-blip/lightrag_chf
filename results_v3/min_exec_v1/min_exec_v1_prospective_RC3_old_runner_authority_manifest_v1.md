# 1. Stage

```text
prospective_RC3_exact_old_runner_authority_candidate_hash_and_freeze_review_only
```

This is a read-only, byte-identity-first authority review. The review failed closed before source-shape inspection because the exact candidate path was absent.

# 2. Candidate source path

Required exact path:

```text
results_v3/min_exec_v1/authority_candidates/run_evidence_constrained_path_tests_v3_pre_hook_candidate_20260714.py
```

Observed filesystem state:

```text
candidate_path_exists=false
authority_candidates_directory_exists=false
```

The exact candidate file therefore was not available for byte-level review.

# 3. Acquisition boundary

The candidate was described as a manual download from the ChatGPT File Library. This review did not use preview text, Markdown, an implementation note, the current runner, hook-code deletion, or any other reconstruction source. No substitute candidate was selected. The stated acquisition provenance cannot compensate for absence of the exact filesystem object.

# 4. Byte count and SHA256

```text
file_type=unavailable
candidate_bytes=unavailable
modification_metadata=unavailable
observed_sha256=unavailable
target_sha256=960243935e21c2681738633747c72b5d61a28933629c59ff8f17e434998eedb3
```

Modification metadata is auxiliary only. Because the exact file did not exist, neither byte count nor SHA256 could be observed.

# 5. Exact hash decision

The mandatory decision was:

```text
observed_sha256 == 960243935e21c2681738633747c72b5d61a28933629c59ff8f17e434998eedb3
```

Result:

```text
exact_target_match=false
decision_reason=candidate_path_absent_observed_sha256_unavailable
```

An unavailable observed hash cannot satisfy exact byte identity. The review therefore stops fail-closed and makes no semantic, AST, textual-similarity, or source-equivalence claim.

# 6. Source-shape auxiliary audit

Not performed. The required SHA gate did not pass, so continuing to auxiliary source-shape checks was prohibited.

```text
final_method_flags=not_inspected
resolve_occurrence_polarity_contract_version=not_inspected
direct_no_retry_wrapper_call=not_inspected
run_records_provider_call_envelope_absence=not_inspected
ProviderCallEnvelope_absence=not_inspected
ProviderInvokeOnce_absence=not_inspected
validation_fake_seam_absence=not_inspected
hook_implementation_absence=not_inspected
```

These checks remain auxiliary and could never replace an exact SHA256 match.

# 7. Historical identity linkage

The historical old-runner identity under review remains:

```text
old_authority_target_sha256=960243935e21c2681738633747c72b5d61a28933629c59ff8f17e434998eedb3
```

No available candidate bytes were linked to that identity. Consequently, this manifest does not establish that the exact old source authority has been recovered.

# 8. Current-runner separation

The current runner was observed read-only at:

```text
run_evidence_constrained_path_tests_v3.py
current_runner_sha256=e7029d4883af24eb82d2734fd68d8a37e471985160154c50c502b1cd94f573d2
```

The current runner was not modified, formatted, rewritten, rolled back, or used to reconstruct the missing candidate. The target old-runner identity and current-runner identity remain separate.

# 9. Files modified

Created only:

```text
results_v3/min_exec_v1/min_exec_v1_prospective_RC3_old_runner_authority_manifest_v1.md
```

Existing files modified: none. Candidate files modified: none. Current runner modified: no.

# 10. Operation counts

```json
{
  "python": 0,
  "import": 0,
  "ast": 0,
  "py_compile": 0,
  "test": 0,
  "harness": 0,
  "api": 0,
  "provider": 0,
  "retrieval": 0,
  "generation": 0,
  "dry_run": 0,
  "replay": 0
}
```

Only read-only filesystem metadata, file identity commands, and directory enumeration were used before creating this manifest. No Git write operation was performed, and no secret was read.

# 11. Interpretation boundary

This result means only that the required candidate object was unavailable at its exact path and therefore could not pass exact SHA256 verification. It does not prove that the old source authority has been restored. It does not prove hook equivalence, no-API validation success, test readiness, provider readiness, or API readiness. It authorizes no validation execution and no API operation.

# 12. Readiness decision

```text
old_runner_authority_candidate_hash_mismatch_stop
```
