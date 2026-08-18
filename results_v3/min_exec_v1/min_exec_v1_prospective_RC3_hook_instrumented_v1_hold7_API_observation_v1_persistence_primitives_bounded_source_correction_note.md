# Prospective RC3 hold7 persistence primitives bounded source correction note

## 1. Stage

- Sole stage: `prospective_RC3_hold7_API_observation_persistence_primitives_bounded_source_correction_only`.
- Requested scope: correct only a claimed indentation defect in `_read_exact_file()` and stop before validation or static review.
- Actual stop point: fail-closed without changing the module because the frozen module already contains the required loop and no permitted source delta exists.

## 2. Frozen input SHA checks

All required inputs matched before any write:

| Input | Required and observed SHA-256 |
|---|---|
| current persistence module | `833bfb0a23e7bb21576b07746b86b2c9be149bc355e290297951825baf8038ad` |
| implementation v2 note | `1f03ef4887fe6a6d2b66f00646724de84c577491dff6d08492a20fd67f098564` |
| controlling Correction v2 | `57080ea451304e0aa6265d92dc7474721fe3349b066d6e2eeb1f670228a7e33e` |
| runner | `dacd21cfd36055ae6c3b5d80ae0c30b7df7e2ee5eb062bc2df174d9d8d550c2e` |

The correction-note target was absent before this note was created.

## 3. Defect finding and root cause

The stated defect—`_read_exact_file()` discarding nonempty read blocks because `chunks.append(chunk)` is incorrectly indented—is not present in the frozen module bytes.

Read-only line and byte inspection showed:

- `if not chunk:` has 16 leading ASCII spaces;
- `break` has 20 leading ASCII spaces;
- `chunks.append(chunk)` has 16 leading ASCII spaces.

Therefore `chunks.append(chunk)` is outside the empty-chunk branch and runs only when `chunk` is nonempty. The current code is already exactly equivalent to the required loop. Applying any indentation change would introduce a new defect or alter logic outside the uniquely authorized correction.

## 4. Exact before and requested after code

Observed frozen code before correction:

```python
while True:
    chunk = os.read(fd, 1024 * 1024)
    if not chunk:
        break
    chunks.append(chunk)
```

Required after code:

```python
while True:
    chunk = os.read(fd, 1024 * 1024)
    if not chunk:
        break
    chunks.append(chunk)
```

The two blocks are identical. The source delta is empty.

## 5. File change list

- Not modified: `results_v3/min_exec_v1/prospective_rc3_hold7_api_observation_persistence_primitives_v1.py`.
- Created: `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_bounded_source_correction_note.md`.
- No other file was modified, overwritten, deleted, or created.

## 6. Module SHA after bounded inspection

Because no legal source change was applicable, the module remains byte-for-byte unchanged:

`833bfb0a23e7bb21576b07746b86b2c9be149bc355e290297951825baf8038ad`

There is no distinct corrected-module SHA to report.

## 7. Reverse reconstruction of the old SHA

There is no nonempty minimal source edit to reverse. Reversing the empty in-memory delta leaves the original bytes unchanged and reconstructs:

`833bfb0a23e7bb21576b07746b86b2c9be149bc355e290297951825baf8038ad`

This equals the frozen old-module SHA. It cannot provide the requested proof of reversing an actual correction because the asserted incorrect pre-change form does not exist in the frozen input.

## 8. Items not executed

- The persistence module was not imported or executed.
- No AST, `compile`, `py_compile`, test, validator, fake callable, or failure injection was run.
- No harness, dry-run, replay, provider/API/network/retrieval/generation operation was run.
- No run directory, observation artifact, receipt, or manifest was created.
- No environment value, secret, credential, endpoint, or provider configuration was read.
- The runner, implementation v2 note, Correction v2 design, and all other files were not modified.
- No static review or next-stage activity was performed.

Checks were limited to exact-path SHA/stat/status, exact target-line text display, and read-only byte inspection.

## 9. Blocking findings

Blocking finding: the frozen module SHA matches, but its target loop is already in the required corrected form. The uniquely authorized nonempty source modification therefore cannot be made without violating the bounded-change instruction. The stage stops fail-closed.

## 10. Readiness

`prospective_RC3_hold7_API_observation_persistence_primitives_bounded_source_correction_failed_stop`
