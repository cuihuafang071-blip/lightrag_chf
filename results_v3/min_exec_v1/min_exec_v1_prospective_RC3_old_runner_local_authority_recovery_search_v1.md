# 1. Stage

```text
prospective_RC3_old_runner_local_authority_recovery_search_only
```

This report records a read-only local search for an already-existing regular file whose unmodified bytes have the frozen old-runner SHA256. No candidate was reconstructed, copied, normalized, formatted, or modified.

# 2. Target identity

```text
target_sha256=960243935e21c2681738633747c72b5d61a28933629c59ff8f17e434998eedb3
identity_rule=exact_raw_byte_sha256_only
```

Textual, AST, semantic, newline-normalized, BOM-normalized, encoding-normalized, or reconstructed equivalence was not accepted.

# 3. Search roots

Present and searched:

```text
/Users/cuihuafang/projects
/Users/cuihuafang/Downloads
/Users/cuihuafang/Desktop
/Users/cuihuafang/Documents
/Users/cuihuafang/.Trash
/Users/cuihuafang/Library/Mobile Documents/com~apple~CloudDocs
/Users/cuihuafang/Library/Application Support/Code/User/History
/Users/cuihuafang/Library/Application Support/Code/Backups
/Users/cuihuafang/Library/Application Support/JetBrains
```

Absent and not searched further:

```text
/Users/cuihuafang/Library/Application Support/Cursor/User/History
/Users/cuihuafang/Library/Application Support/Cursor/Backups
```

The absent roots were recorded without expanding the authorized search scope.

During the all-text fixed-marker pass, `grep` reported permission denial only for ToDesk application cache files under `.Trash` with `mmkv`/`mmap3` names, plus an unsupported-operation diagnostic for a Git fsmonitor socket. These were not source-shaped regular-text candidates and did not prevent the candidate-name/source search from traversing the `.Trash` root. No authorized editor-history root or source-shaped candidate directory was blocked by permissions.

# 4. Search commands

The following read-only command classes were used:

1. `stat` on every authorized root to record present/absent state.
2. `find` for the exact filename `run_evidence_constrained_path_tests_v3.py`, followed immediately by `stat` and `shasum -a 256` for each regular file.
3. `find` for names containing `run_evidence_constrained`, `evidence_constrained_path_tests`, `runner`, `history`, or `backup`; regular text/script candidates were hashed without byte conversion.
4. `grep -rIl`/`grep -q` for the fixed three-source-marker conjunction, with matching content suppressed; matching regular files were inspected with `stat` and hashed with `shasum -a 256`.
5. `file` only to distinguish text/script/source candidates from non-source files.
6. `tmutil listlocalsnapshots /` only to list local snapshots after the ordinary-file search found no exact match.

Explicitly sensitive filenames were excluded. No environment file or credential value was read or emitted. No symlink was followed as a candidate authority.

# 5. Candidate inventory

Layer results:

```text
exact_filename_regular_files=1
additional_high_related_name_files=10
broad_runner_history_backup_text_candidates_hashed=72
fixed_first_marker_text_files=6
triple_signature_regular_file_candidates=2
editor_history_triple_signature_candidates=0
exact_sha256_matches=0
```

The layer counts overlap and therefore are not summed as unique files. The two triple-signature candidates were:

```text
/Users/cuihuafang/projects/LightRAG/run_evidence_constrained_path_tests_v3.py
/Users/cuihuafang/projects/LightRAG/results_v3/min_exec_v1/authority_candidates/run_evidence_constrained_path_tests_v3_wrong_current_runner_copy_20260716.py
```

Both contain post-hook identifiers (`ProviderCallEnvelope`, `ProviderInvokeOnce`, or `provider_call_envelope`) and were classified as post-hook, lower-priority candidates.

# 6. Candidate hashes

High-related filename candidates and their raw-byte SHA256 values:

| Path | Bytes | SHA256 |
|---|---:|---|
| `/Users/cuihuafang/projects/LightRAG/run_evidence_constrained_path_tests_v3.py` | 325676 | `e7029d4883af24eb82d2734fd68d8a37e471985160154c50c502b1cd94f573d2` |
| `/Users/cuihuafang/projects/LightRAG/results_v3/min_exec_v1/authority_candidates/run_evidence_constrained_path_tests_v3_wrong_current_runner_copy_20260716.py` | 325676 | `e7029d4883af24eb82d2734fd68d8a37e471985160154c50c502b1cd94f573d2` |
| `/Users/cuihuafang/projects/LightRAG/run_evidence_constrained_path_tests_v2.py` | 17958 | `a44c66edabba7f7cc3b77995d1d5fcd40f6d9db5384579f523086c8b84f8bb88` |
| `/Users/cuihuafang/projects/LightRAG/run_evidence_constrained_path_tests_v2_strict.py` | 17958 | `a44c66edabba7f7cc3b77995d1d5fcd40f6d9db5384579f523086c8b84f8bb88` |
| `/Users/cuihuafang/projects/LightRAG/run_evidence_constrained_path_tests.py` | 20652 | `24cd1614f501be7973cf060cf0cecdd0684858239a5cba7accd6a45fc22bcd96` |
| `/Users/cuihuafang/projects/LightRAG/results_v3/min_exec_v1/final_method_contract_aligned_hold7_prospective_API_observation_20260710T082430Z/pycache/Users/cuihuafang/projects/LightRAG/run_evidence_constrained_path_tests_v3.cpython-313.pyc` | 285532 | `052c60c0660e5515c85cdcb1e6200c5811d491c34f7c9de37d1e92fb1402280a` |
| `/Users/cuihuafang/projects/LightRAG/__pycache__/run_evidence_constrained_path_tests_v3.cpython-311.pyc` | 243578 | `22a8f5949477cecea1136077ed3a4e9fbaaeceb21c14dbdeeede301dffe89ada` |
| `/Users/cuihuafang/projects/LightRAG/__pycache__/run_evidence_constrained_path_tests_v3.cpython-313.pyc` | 306530 | `4aeebee6a3dfcc9d719651ce71e40f3c22de5c79577b2691a1c6480e8ecdc849` |
| `/Users/cuihuafang/projects/LightRAG/__pycache__/run_evidence_constrained_path_tests_v2_strict.cpython-311.pyc` | 25685 | `b924fa96c32de48f94c8e0a1e62071ce2b1be29d7cdc3a47a424049e40b43a73` |
| `/Users/cuihuafang/projects/LightRAG/__pycache__/run_evidence_constrained_path_tests_v2.cpython-311.pyc` | 25678 | `c655ce4c21f82b8ee7d9abd396c8bf7621315cc991e5431fb085b2ca9c0a4edd` |
| `/Users/cuihuafang/projects/LightRAG/__pycache__/run_evidence_constrained_path_tests.cpython-311.pyc` | 30553 | `ec97a6b09b98b40fbf8a026f9036d61c58abfe9de1e614d09c94745fe7de2a31` |

The remaining broad-name text candidates were each hashed and compared in-process; none matched the target. Their contents and unrelated hashes were not emitted.

# 7. Exact-match decision

```text
exact_match_found=false
exact_match_path=null
exact_match_sha256=null
target_sha256=960243935e21c2681738633747c72b5d61a28933629c59ff8f17e434998eedb3
```

No existing regular file found within the authorized source-recovery scope had the exact target SHA256. Nothing was copied into `authority_candidates`.

# 8. Editor-history findings

The present editor-history roots were searched read-only for the conjunction of:

```text
--final-method-rc3-occurrence-polarity-contract
resolve_occurrence_polarity_contract_version
openai_complete_rc_uncached_no_retry
```

Result:

```text
Code/User/History triple_signature_candidates=0
Code/Backups triple_signature_candidates=0
JetBrains triple_signature_candidates=0
Cursor/User/History=absent
Cursor/Backups=absent
```

No editor-history candidate was available for hashing against the target.

# 9. Snapshot availability

`tmutil listlocalsnapshots /` completed successfully and listed only:

```text
com.apple.os.update-83A9C8F1635E24034B44127D60D2623AD9AA846618329578DD54E151607ECC97CB62CCDAC9DBFFA9F3B2584018A13625
com.apple.os.update-9E3B7EFBB732B00D98BF266D7444FDC8348CC3B2CCEF551FF262CA73E4E23BAE
com.apple.os.update-MSUPrepareUpdate
```

No dated Time Machine local snapshot entry indicating coverage of 2026-07-14 through 2026-07-16 was listed. Snapshot contents were not mounted, inspected, restored, deleted, or modified.

# 10. Files modified

Created only:

```text
results_v3/min_exec_v1/min_exec_v1_prospective_RC3_old_runner_local_authority_recovery_search_v1.md
```

Existing files modified: none. Candidate files copied or modified: none. Current runner modified: no. Git writes: none.

# 11. Operation counts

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
  "replay": 0,
  "prospective_run_directory_created": 0,
  "validation_support_seam_changes": 0
}
```

# 12. Interpretation boundary

This search establishes only that no exact old-runner regular file was found in the authorized, present local roots under the declared name/signature strategy. It does not prove hook equivalence, no-API validation, test readiness, provider readiness, or API readiness. It does not authorize reconstruction from current code, notes, previews, diffs, chat content, bytecode, or snapshots.

The permission warnings were confined to non-source ToDesk cache files in `.Trash`; authorized source-shaped and editor-history search roots remained inspectable. The two absent Cursor roots are absence findings rather than permission failures.

# 13. Readiness decision

```text
old_runner_authority_local_recovery_exhausted_stop
```
