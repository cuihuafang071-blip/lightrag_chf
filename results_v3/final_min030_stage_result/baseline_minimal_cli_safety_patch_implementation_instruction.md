# Baseline Minimal CLI Safety Patch Implementation Instruction

## 1. Phase and Scope

Current phase: `baseline minimal CLI safety patch implementation instruction only`.

This file is an implementation instruction for a future minimal CLI safety patch. It is not the patch itself.

This instruction does not modify code, does not run no-retrieval, does not run structured path, does not run evidence-constrained path, does not run API, does not run dry-run, does not run manual scoring, and does not execute baseline.

The only future code targets are:

- `run_no_retrieval_tests_v3.py`
- `run_structured_path_tests_v3.py`

## 2. Implementation Goal

The future patch goal is strictly limited to allowing both baseline runners to avoid reading `.env` when explicitly requested.

Allowed future behavior:

- default behavior remains unchanged;
- when `--skip-dotenv` is absent, the runner may continue to call `load_dotenv()` as before;
- when `--skip-dotenv` is present, the runner must skip `load_dotenv()`;
- `require_env()` must still run so required environment variables must already be available through an approved non-secret-printing mechanism.

## 3. Allowed Future Code Changes

Only these changes are allowed.

### `run_no_retrieval_tests_v3.py`

1. Add an argparse flag:

```python
parser.add_argument(
    "--skip-dotenv",
    action="store_true",
    help="Do not load .env before checking required environment variables.",
)
```

2. Replace the non-dry-run dotenv block with:

```python
if not args.dry_run:
    if not args.skip_dotenv:
        load_dotenv()
    require_env()
```

3. Do not change any other logic.

### `run_structured_path_tests_v3.py`

1. Add an argparse flag:

```python
parser.add_argument(
    "--skip-dotenv",
    action="store_true",
    help="Do not load .env before checking required environment variables.",
)
```

2. Replace the non-dry-run dotenv block with:

```python
if not args.dry_run:
    if not args.skip_dotenv:
        load_dotenv()
    require_env()
```

3. Do not change any other logic.

## 4. Required Preservation

The future patch must preserve:

- existing default behavior when `--skip-dotenv` is not supplied;
- `require_env()` behavior;
- existing prompt text;
- existing input parsing;
- existing output format;
- existing API client semantics except for optional `.env` loading;
- existing safety wording;
- existing scoring/risk detection behavior;
- existing sample scope behavior.

## 5. Forbidden Changes

The future patch must not:

- execute baseline;
- call API;
- run dry-run;
- run no-retrieval;
- run structured path;
- run evidence-constrained path;
- run manual scoring;
- modify prompts;
- modify detector logic;
- modify evidence-control logic;
- modify triples, reasoning paths, question TSVs, source tags, or topic tags;
- modify P0/P1/P2 severity or priority;
- modify sample scope;
- modify scoring logic;
- output API key, base_url, token, secret, or `.env` content;
- read or print `.env` contents;
- create baseline output files.

## 6. Future Static Inspection After Patch

After a future implementation, the next step must be static inspection only.

The static inspection must verify:

- `run_no_retrieval_tests_v3.py` has `--skip-dotenv`;
- `run_structured_path_tests_v3.py` has `--skip-dotenv`;
- both runners guard `load_dotenv()` with `if not args.skip_dotenv`;
- both runners keep `require_env()` after the guard;
- no prompt text changed;
- no detector logic changed;
- no evidence-control logic changed;
- no triples, paths, TSVs, source tags, or topic tags changed;
- no baseline output files were created;
- no API/dry-run/manual scoring was performed;
- no secret was read or output.

## 7. Future Sequence Boundary

The allowed future sequence is:

1. Implement only the minimal CLI safety patch described here.
2. Create a static inspection report.
3. Revise `bounded_baseline_comparison_instruction.md` so all relevant future commands use `--skip-dotenv`.
4. Obtain explicit user authorization before any baseline execution.

The patch must not be followed automatically by baseline execution.

## 8. Recommended Next Step

recommend_minimal_cli_safety_patch_implementation_only

The next step may implement only the two-runner CLI safety patch described in this instruction. It must not execute baseline, API, dry-run, manual scoring, full hold, or frozen30.

## 9. Readiness Decision

readiness_decision: ready_for_minimal_cli_safety_patch_implementation_only
