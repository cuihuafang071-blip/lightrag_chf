# prospective RC3 hold7 API observation persistence primitives complete static review v2

## 1. Stage and disposition

```text
task=prospective RC3 hold7 persistence primitives complete static review v2
stage=prospective_RC3_hold7_API_observation_persistence_primitives_static_review_only
review_kind=static_source_review_only
source_modified=false
module_imported_or_executed=false
runtime_filesystem_semantics_validated=false
```

This review starts from the authoritative frozen bytes and does not adopt the prior indentation allegation. It found one deterministic blocker. Under the governing first-blocker rule, this report records only that blocker and its directly associated review items; it does not enumerate additional possible defects or convert unreported/unvalidated properties into positive findings.

## 2. Frozen identity and file-scope gate

All seven required frozen inputs matched exactly before substantive review:

| Frozen input | Exact path | Required and observed SHA-256 | Result |
|---|---|---|---|
| persistence module | `results_v3/min_exec_v1/prospective_rc3_hold7_api_observation_persistence_primitives_v1.py` | `833bfb0a23e7bb21576b07746b86b2c9be149bc355e290297951825baf8038ad` | match |
| implementation v2 note | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_implementation_v2_note.md` | `1f03ef4887fe6a6d2b66f00646724de84c577491dff6d08492a20fd67f098564` | match |
| original interface design | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_interface_and_module_boundary_design.md` | `b2a0849f85c27094a93c094378cf54b63b17f397d03323babab962d8c1f81f4c` | match |
| controlling Correction v2 | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_interface_and_module_boundary_design_correction_v2.md` | `57080ea451304e0aa6265d92dc7474721fe3349b066d6e2eeb1f670228a7e33e` | match |
| bounded correction note | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_bounded_source_correction_note.md` | `21aba419ef6f0bb3abb620b9f9ed73869f393ea6b416233a9c536dfe1342936c` | match |
| discrepancy closure | `results_v3/min_exec_v1/min_exec_v1_prospective_RC3_hook_instrumented_v1_hold7_API_observation_v1_persistence_primitives_source_correction_discrepancy_closure.md` | `88d79dd4169f89e92c7715c9da5fbb9d6306305242ce3122b01294e8e546f263` | match |
| runner | `run_evidence_constrained_path_tests_v3.py` | `dacd21cfd36055ae6c3b5d80ae0c30b7df7e2ee5eb062bc2df174d9d8d550c2e` | match |

The similarly named historical script `results_v3/min_exec_v1/execute_prospective_RC3_hold7_API_observation.py` has SHA-256 `79af8229767ffe341717a84793572495eda28ebaf73770aedf6e9cbcd9f6eca5` and was not treated as the frozen runner.

Before creation, this report path was absent. The worktree already contained unrelated modified and untracked files; they were preserved. This stage modified, overwrote, or deleted no existing file and created only this report.

## 3. Permitted static checks performed

- Read the 94,270-byte, 2,725-line frozen module as source text without importing it.
- `ast.parse(source, filename)` succeeded.
- `compile(source, path, "exec")` succeeded; the returned code object was not executed.
- AST/top-level inspection found only the module docstring, standard-library imports, constant/type declarations, class/function definitions, and the literal `__all__`. It found no CLI, `if __name__ == "__main__"` guard, project import, dynamic import, or top-level filesystem/provider/network call.
- The fixed hold7 tuple and declared order SHA are present, and the public API/constants/enums/dataclasses/protocol/callable signatures were statically inventoried before the blocker determination.
- The no-I/O deferred factory path, shared stored callback owner, activation/session state, provider/sink sequencing, raw/snapshot binding, exact snapshot-byte splicing, closed post-controller shapes, and private publisher source were traversed statically. These observations are not runtime filesystem validation and do not override the blocker below.
- No import, `py_compile`, test, pytest, validator, fake callable, failure injection, harness, dry-run, replay, provider/API/network/retrieval/generation operation, or environment/secret read was performed.

## 4. Authoritative `_read_exact_file()` determination

The authoritative raw source at lines 1584–1637 contains the read loop with these exact indentation facts:

```text
while True:                 12 leading ASCII spaces
chunk = os.read(...):       16 leading ASCII spaces
if not chunk:               16 leading ASCII spaces
break:                      20 leading ASCII spaces
chunks.append(chunk):       16 leading ASCII spaces
```

Therefore every nonempty block is appended and only the empty EOF block takes `break`. The former indentation finding is not a defect in module SHA `833bfb0a...`; it is not used as this review's blocker.

## 5. First deterministic blocker

### Classification

```text
finding_type=source_defect
design_ambiguity=false
unvalidated_runtime_property=false
blocking_items=21,22_INVALID_BASE_DIRECTORY,23,24
```

### Contract

Original interface design section 10.1 defines an exact exception-class/code partition:

- `PersistenceIdentityError` allows only `INVALID_FROZEN_RUN_ID`, `INVALID_STAGE`, `INVALID_IDENTITY_HASH`, and `REQUEST_FINGERPRINT_INVALID` (design line 495).
- `PersistenceFreshnessError` is the sole mapped class for `INVALID_BASE_DIRECTORY` (design line 496).

Correction v2 controls only explicit changes. It keeps `plan_fresh_isolated_run_directory` and the other listed public functions unchanged (Correction v2 lines 215–224), and its corrected-error section adds exactly three codes mapped to `PersistenceStateConflictError` (lines 559–571). It does not move `INVALID_BASE_DIRECTORY` into `PersistenceIdentityError` or otherwise supersede the original section-10.1 mapping.

### Authoritative source mismatch

The frozen module constructs `PersistenceIdentityError(code=INVALID_BASE_DIRECTORY, phase=PREFLIGHT)` at all four direct source points:

1. lines 1104–1108: non-`Path` or non-absolute `base_directory`;
2. lines 1109–1113: lexical `..` in `base_directory.parts`;
3. lines 1137–1141: non-exact `Hold7RunLayout` type;
4. lines 1146–1150: deterministic layout mismatch.

For these constructions, `phase=PREFLIGHT` and implicit `commit_state=None` are consistent with the operation point, but the exception class/code pair is not. The required class for `INVALID_BASE_DIRECTORY` is `PersistenceFreshnessError`, not `PersistenceIdentityError`.

`PersistencePrimitiveError.__init__` at lines 153–163 accepts any supplied enum combination and contains no class/code enforcement. The design does not expressly require runtime enforcement in the base constructor, so absence of such enforcement is not independently classified as a blocker here. It does mean the four statically illegal constructions are not rejected internally and remain real source paths. This fails the item-21 requirement that every construction point conform to section 10.1 and Correction v2, and it answers item 23: constructor-level enforcement is absent, while source-level compliance is also absent.

### Direct implementation-note discrepancy

The implementation v2 note says the corrected public surface/errors were implemented exactly and reports no blocker (notably sections 5.5, 10, and 12). Because the authoritative source contains the four invalid class/code constructions above, that note is not fully consistent with the real module for exception mapping. This is a direct item-24 consequence of the same blocker, not a separate blocker.

### Impact

The stable exception taxonomy is part of the public contract. A caller using the exact hierarchy may receive `PersistenceIdentityError` for a code contractually exclusive to `PersistenceFreshnessError`. Syntax success cannot cure that mismatch. The module therefore cannot pass this static review or advance to no-API validator design under the supplied readiness rule.

## 6. Review boundary after blocker

The module and permitted control documents were inspected from the beginning without executing the module. Once the deterministic exception-mapping blocker was established, the first-blocker rule prevented reporting or adjudicating any additional possible blocker. No silence about another checklist item is a pass claim. In particular:

- static review does not prove hard-link, symlink, inode-race, file/directory `fsync`, cleanup, or crash semantics;
- no partial, unknown, visible-final, parent-fsync-confirmed, or callback-unacknowledged state is represented here as complete;
- no harness, provider path, observation run, clean hold7 result, RC3 stability result, or next-stage authorization is claimed.

## 7. Readiness

```text
prospective_RC3_hold7_API_observation_persistence_primitives_complete_static_review_v2_failed_stop
```

Stop immediately after this report. No source correction, validation design, validator, runtime check, or next phase is authorized or entered.
