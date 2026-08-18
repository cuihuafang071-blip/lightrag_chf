# Baseline Minimal CLI Safety Patch Plan

## 1. Phase and Scope

Current phase: `minimal CLI safety patch planning only`.

This file plans the minimum CLI safety patch needed before a strict no-`.env` bounded baseline comparison can be considered.

This is not code modification, not baseline execution, not API execution, not dry-run, not runner execution, not manual scoring, not full hold, not frozen30, and not sample/KG modification.

This document only plans a future patch. It does not implement it.

## 2. Blocking Reason

The patch plan is needed because:

- `run_no_retrieval_tests_v3.py` lacks `--skip-dotenv`;
- `run_no_retrieval_tests_v3.py` calls `load_dotenv()` in non-dry-run before `require_env()`;
- `run_structured_path_tests_v3.py` lacks `--skip-dotenv`;
- `run_structured_path_tests_v3.py` calls `load_dotenv()` in non-dry-run before `require_env()`;
- four of six future baseline commands depend on these two runners;
- under strict no-`.env` policy, those commands cannot be executed safely;
- executing only evidence-constrained commands would not be a fair baseline comparison.

Therefore, a minimal CLI safety patch is required before creating a revised execution instruction under strict no-`.env` policy.

## 3. Patch Goal

The future patch goal is strictly limited to:

- add `--skip-dotenv` to `run_no_retrieval_tests_v3.py`;
- add `--skip-dotenv` to `run_structured_path_tests_v3.py`;
- when `--skip-dotenv` is provided, skip `load_dotenv()`;
- keep `require_env()` behavior so required environment variables must still be supplied through an approved non-secret-printing mechanism;
- keep default behavior unchanged when `--skip-dotenv` is not provided;
- do not change prompts;
- do not change detector behavior;
- do not change evaluation logic;
- do not change evidence-control logic;
- do not change sample scope;
- do not change output format unless adding a non-secret safety metadata field is explicitly approved later.

## 4. Allowed Future Code Changes

Only the following future changes may be planned:

1. In `run_no_retrieval_tests_v3.py`:
   - add an argparse flag:
     `--skip-dotenv`
   - guard dotenv loading:
     `if not args.skip_dotenv: load_dotenv()`
   - keep `require_env()` after the guard.

2. In `run_structured_path_tests_v3.py`:
   - add an argparse flag:
     `--skip-dotenv`
   - guard dotenv loading:
     `if not args.skip_dotenv: load_dotenv()`
   - keep `require_env()` after the guard.

3. Optional only if later explicitly approved:
   - add non-secret output metadata such as `skip_dotenv_used: yes/no`.

No other logic should change.

## 5. Forbidden Future Code Changes

Future patch implementation must not:

- modify prompts;
- modify semantic detector;
- modify P0/P1/P2 severity or priority;
- modify triples;
- modify reasoning paths;
- modify question TSVs;
- modify source/topic tags;
- modify sample scope;
- modify scoring logic;
- modify API client semantics beyond skipping dotenv loading;
- print, log, copy, or expose any API key, base_url, token, secret, or `.env` content;
- execute no-retrieval, structured path, evidence-constrained path, dry-run, API, 3-run, or manual scoring;
- create baseline outputs;
- enter full hold or frozen30;
- claim baseline superiority.

## 6. Future Static Inspection Requirements

After future patch implementation, the next required step must be static inspection only.

The inspection must check:

- `git diff` contains only the intended CLI safety changes;
- `run_no_retrieval_tests_v3.py` has `--skip-dotenv`;
- `run_structured_path_tests_v3.py` has `--skip-dotenv`;
- both runners guard `load_dotenv()` with `if not args.skip_dotenv`;
- `require_env()` remains active;
- no prompt text changed;
- no detector logic changed;
- no evidence-control logic changed;
- no data/KG/question files changed;
- no experiment was run;
- no secret was read or output.

If inspection finds unrelated changes, stop and revise before any further planning.

## 7. Future Dry-run / API Boundary

This patch plan does not authorize dry-run or API execution.

Required future sequence:

1. Create a minimal CLI safety patch implementation instruction.
2. Implement the minimal patch only after explicit instruction.
3. Perform static inspection.
4. Revise bounded baseline comparison instruction to include `--skip-dotenv` for all three runners.
5. Obtain explicit user authorization.
6. Only then consider bounded execution.

No baseline execution may occur immediately after the patch without a revised instruction and user approval.

## 8. Recommended Next Step

recommend_minimal_cli_safety_patch_implementation_instruction_only

The next step should be an implementation instruction for the minimal CLI safety patch only. It must not execute baseline or call any API.

## 9. Readiness Decision

readiness_decision: ready_for_minimal_cli_safety_patch_implementation_instruction_only
