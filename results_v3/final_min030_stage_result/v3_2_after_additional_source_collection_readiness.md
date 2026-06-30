# v3.2 After Additional Source Collection Readiness

## Boundary

Readiness decision after additional local source collection for P0 gaps.

- No API, runner, dry-run, rerun/rescore, hold, frozen30, baseline, or larger sample was run.
- No code, TSV, triples, paths, topic tags, knowledge source, `source_registry`, sealed/baseline result, or hold scoring file was modified.
- No literature was added or fabricated.
- No candidate was written as verified.
- No secrets were read or reported.

## Readiness Decision

Can proceed to external/manual source collection, not implementation.

## Reason

Additional local source collection found no formal direct source for the P0 gaps:

- QV3_017 low-pH feeding recovery remains source_gap.
- QV3_029 post-water-exchange feeding recovery remains source_gap.
- Existing local reference notes are source clues or pending verification notes with blank supported scope and blank verification result.
- `references_v3/source_registry.tsv` remains empty except for its header.

## What Can Proceed

| next activity | allowed? | boundary |
|---|---|---|
| external/manual source collection | yes | collect and register real sources in a separately authorized step |
| human review of source-gap packet | yes | review search priorities and candidate mapping |
| method/gate boundary discussion | yes | only as needs_review design discussion |
| v3.2 implementation | no | source grounding remains insufficient |
| rerun/rescore | no | not authorized |

## Next Step

Proceed to external/manual source collection using the unresolved gap list and claim-level mapping. Do not modify the knowledge base or execute v3.2 until formal sources are collected, mapped, and separately approved.

