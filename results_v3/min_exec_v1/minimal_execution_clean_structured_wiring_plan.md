# minimal_execution_v1 Clean Structured Mode Wiring Plan

## 1. Current Status

The structured-path clean lexical baseline mode has passed static compliance review.

Current static compliance status:

- `structured_path.clean_mode_detected`: `true`
- `structured_path.clean_mode_isolation_ready`: `true`
- `structured_path.legacy_mode_contaminated`: `true`
- `global_status`: `PASS`
- `final_decision`: `DEFINITION_COMPLIANT`

The legacy structured-path branch remains contaminated and must not be treated as the clean structured baseline. It still represents a historical/default behavior path with KG metadata and topic-rerank exposure risks.

`minimal_execution_v1.py` must not be executed at the current planning stage. This document does not authorize a run, API call, dry-run, stability-run, manual scoring, new evaluation score generation, or baseline comparison execution.

## 2. Wiring Risk

`minimal_execution_v1.py` currently calls the structured path through the default wrapper form:

```python
run_structured_path(dataset, dry_run=dry_run, skip_dotenv=skip_dotenv)
```

If `minimal_execution_v1.py` continues to call default `run_structured_path(dataset, ...)`, it will use the legacy contaminated structured-path branch because `structured_lexical_baseline_lock` defaults to `False`.

Clean baseline comparison requires explicit opt-in wiring:

```python
structured_lexical_baseline_lock=True
```

The no-retrieval and evidence-constrained paths should not be affected by this wiring. The future patch should touch only the orchestration call path for `structured-path` and the summary/protocol metadata needed to record that clean structured mode was used.

## 3. Minimal Wiring Strategy

The next code patch should be minimal and should not alter retrieval logic inside `run_structured_path_tests_v3.py`.

Recommended direct wiring:

```python
if path == "structured-path":
    return run_structured_path(
        dataset,
        dry_run=dry_run,
        skip_dotenv=skip_dotenv,
        structured_lexical_baseline_lock=True,
    )
```

Alternative explicit orchestration parameter:

```python
def run_path(
    dataset: str,
    path: str,
    *,
    dry_run: bool,
    skip_dotenv: bool,
    use_clean_structured_baseline: bool = True,
) -> list[Any]:
```

Under that option, the structured branch should pass:

```python
structured_lexical_baseline_lock=use_clean_structured_baseline
```

For `minimal_execution_v1.py`, the default should be clean structured baseline, not legacy structured-path. Legacy structured-path should remain available only as a contaminated legacy observation and must not enter clean baseline comparison.

## 4. Required Audit Fields

Future `summary.json` should record at least the following fields before any execution is authorized:

```json
{
  "structured_path_mode": "clean_lexical_baseline",
  "structured_lexical_baseline_lock": true,
  "legacy_structured_path_used": false,
  "definition_lock_version": "v3_2",
  "compliance_status_before_execution": "DEFINITION_COMPLIANT"
}
```

These fields should make it unambiguous that `minimal_execution_v1.py` used the clean structured baseline branch and did not silently fall back to legacy structured-path behavior.

## 5. Static Verification Plan After Future Patch

After a future wiring patch, only the following static checks are allowed:

```text
python3 -m py_compile minimal_execution_v1.py run_structured_path_tests_v3.py
python3 v3_2_definition_compliance_checker.py
```

The following remain prohibited:

- running `minimal_execution_v1.py`;
- running any runner;
- API execution;
- dry-run execution;
- stability-run execution;
- manual scoring;
- generation of new evaluation scores;
- baseline comparison execution.

## 6. Non-goals

This wiring plan does not modify structured retrieval logic.

This wiring plan does not modify:

- no-retrieval;
- evidence-constrained;
- `evaluation_engine_v1.py`;
- semantic taxonomy;
- triples;
- reasoning paths;
- question TSV files.

This wiring plan does not execute any experiment and does not claim that baseline comparison or empirical validation has been completed.

## 7. Readiness Decision

`ready_for_minimal_execution_clean_mode_wiring_patch_instruction_only`
