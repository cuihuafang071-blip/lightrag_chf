# Baseline Minimal CLI Safety Patch Implementation Note

## 1. Phase and Scope

Current phase: `minimal CLI safety patch implementation only`.

This file records the completed minimal CLI safety patch for the two baseline runners.

This is not baseline execution, not API execution, not dry-run, not 3-run stability testing, not manual scoring, not full hold, and not frozen30.

## 2. Files Modified

Modified files:

- `run_no_retrieval_tests_v3.py`
- `run_structured_path_tests_v3.py`

No other files were modified for the code patch.

## 3. Patch Summary

`run_no_retrieval_tests_v3.py`:

- `--skip-dotenv` added: yes
- `load_dotenv()` guarded with `if not args.skip_dotenv`: yes
- `require_env()` retained in non-dry-run branch: yes

`run_structured_path_tests_v3.py`:

- `--skip-dotenv` added: yes
- `load_dotenv()` guarded with `if not args.skip_dotenv`: yes
- `require_env()` retained in non-dry-run branch: yes

The default behavior is preserved: without `--skip-dotenv`, both runners still call `load_dotenv()` before `require_env()` in non-dry-run mode.

## 4. Preservation Check

- default behavior unchanged: yes
- dry-run behavior unchanged: yes
- prompt modified: no
- detector modified: no
- evidence-control logic modified: no
- scoring logic modified: no
- triples / reasoning paths / question TSV / source-topic tags modified: no
- baseline outputs created: no
- experiment / dry-run / API / 3-run / manual scoring performed: no
- `.env`, API key, base_url, token, or secret read/output: no

## 5. Next Required Step

recommend_minimal_cli_safety_patch_static_inspection_only

The next step should be a static inspection of this minimal patch. It should review the diff and confirm that only `--skip-dotenv` CLI additions and `load_dotenv()` guards were introduced.

## 6. Readiness Decision

readiness_decision: ready_for_minimal_cli_safety_patch_static_inspection_only
