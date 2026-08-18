# GPT Independent Review of Stage2G-A Bounded-Correction Instruction v1

## 1. Review decision

```text
GPT_INDEPENDENT_C1_INSTRUCTION_REVIEW_STATUS =
PASS_ON_SCOPE_AND_BLOCKER_COVERAGE
_BUT_FAILED_CLOSED_FOR_C2_EXECUTION

C2_EXECUTION_AUTHORIZED = NO

NEXT_READINESS =
READY_FOR_STAGE2G_A_C1_INSTRUCTION
_BOUNDED_CORRECTION_ONLY
```

The instruction correctly targets the three Stage2G-A review blocker groups and
does not authorize Stage2G-B, Stage2G-C, graph materialization, LightRAG writes,
embeddings, indexes, models, APIs, or experiments.

However, C2 should not yet be authorized because the executable instruction has
governance and deterministic-contract gaps that can be corrected without
redesigning Stage2G-A.

## 2. File verification

```text
line count = 955
byte size = 25,729
UTF-8 final LF = YES

raw SHA-256 =
8dfacef6adccf3a7fca22864c3020724180c41512e5e646121e839956e3ac69f
```

These values match the submitted handoff.

## 3. Confirmed strengths

### 3.1 Batch and output accounting

```text
C1 created files = 1

C2 correction-package files = 9
C2 review-evidence copies = 9
C2 total created files = 18
C2 created directories = 1
```

The count is internally consistent:

- eight non-manifest correction artifacts;
- one correction manifest;
- nine byte-exact review copies.

The C1 instruction is correctly treated as a frozen governance input rather than
a C2 output.

### 3.2 Scope boundary

The instruction correctly keeps all of the following prohibited:

```text
graph or edge creation
KB creation or modification
LightRAG write calls
adapter prototypes
embeddings
retrieval or vector indexes
models and APIs
experiments
Stage2F-D/E0/E modification
Stage2G-A v1 modification
Stage2G-B or Stage2G-C entry
```

### 3.3 Review blocker coverage

The instruction addresses:

1. complete evidence-lineage mappings;
2. a complete atomic-transaction table;
3. record-local retrieval metadata and label-level mappings;
4. node, edge, and retrieval identity/serialization profiles;
5. conformance vectors;
6. invariant-matrix finalization;
7. nine byte-exact review-evidence copies;
8. a non-circular correction manifest;
9. dirty-worktree and create-only protections.

### 3.4 Review evidence

The original-to-copy bindings are explicit, and every copy is required to match
the original in both raw SHA-256 and byte size. Copies remain explicitly
non-authoritative.

### 3.5 Failure handling

Preflight failures create nothing. Failures after creation starts must preserve
and report the exact partial state rather than overwrite, delete, or conceal it.
This is appropriate fail-closed behavior.

## 4. Mandatory correction 1:
## Executable instruction length violates frozen governance preference

The instruction is 955 lines and 25,729 bytes. This materially exceeds the
project's long-standing preference that formal Codex instructions remain around
4,000 characters or less.

The problem is not merely cosmetic. A very long executable instruction:

- makes priority and stop conditions harder to identify;
- increases the chance that Codex follows a later detail while missing an earlier
  governing rule;
- mixes execution authorization with a technical specification;
- makes future instruction-diff review needlessly difficult.

### Required correction

Do not overwrite this v1 file. Preserve it as the detailed frozen execution
specification.

Create a concise v2 executable wrapper, preferably under 4,000 characters, that:

1. identifies the current stage and exact C2 authorization boundary;
2. references this v1 specification by exact path, byte size, and SHA-256;
3. references the independent instruction-review decision;
4. states the 18-file allowlist and create-only stop rule;
5. states the strict prohibitions;
6. requires exact compliance with the frozen v1 specification;
7. stops pending GPT review.

The detailed v1 file and concise v2 wrapper should both become frozen governance
inputs to C2. This changes no C2 output count.

## 5. Mandatory correction 2:
## Derived schema and generation governance are not fully frozen

The retrieval record and retrieval fingerprint require:

```text
derived_generation_id
derived_schema_version
```

But the instruction does not require an exact fixed schema-version literal or a
complete validation/authority contract for the generation ID.

### Required correction

The profile must freeze:

```text
derived_schema_version =
stage2g_a_formal_derived_schema_v1
```

or another exact reviewed literal.

For `derived_generation_id`, Stage2G-A should not invent a future generation
value. It must freeze the field contract instead:

```text
authority =
future Stage2G-B frozen build plan

required =
YES at materialization time

validation =
non-empty UTF-8, NFC, no control characters,
versioned format explicitly frozen by Stage2G-B

current Stage2G-A conformance vectors =
use a fixed test literal only
```

The profile must distinguish a profile rule from a future execution value.

## 6. Mandatory correction 3:
## Retrieval fingerprint does not bind the complete mandatory boundary bundle

The instruction requires each retrieval record to contain a machine-readable
`boundary_bundle`, but the listed canonical retrieval payload does not include
that bundle or all of its frozen components.

The accepted Stage2G-A policy requires retention of:

```text
support_statement_type
experimental_unit_structure
causal_confounding_boundary
critical_conditions
allowed_conclusion
forbidden_extrapolation
inferential_status
inferential_null_claim_allowed
```

`retrieval_text` is not a sufficient substitute for cryptographically binding
record-local machine metadata.

### Required correction

The retrieval canonical payload must include either:

1. every boundary field as a separately ordered field; or
2. a separately canonicalized `boundary_bundle` with its exact component order,
   framing, missing-value policy, and hash contribution frozen.

The mapping matrix, profile MD/JSON, and conformance vectors must agree.

## 7. Mandatory correction 4:
## Duplicate derived-edge handling is too permissive

The instruction currently says:

```text
duplicate canonical edge payload =
deterministic duplicate, deduplicate exactly once
```

For the current accepted schema, all 728 expected typed edge triples are unique.
A duplicate emitted by distinct mapping rows would indicate a mapping or build
defect. Silently deduplicating it could conceal that defect.

### Required correction

Freeze:

```text
same canonical edge emitted more than once
within one generation build =
FAILED_CLOSED
```

Idempotent replay may reuse or reject a complete generation by exact manifest
identity. That is different from silently deduplicating duplicate rows during a
build.

## 8. Mandatory correction 5:
## Retrieval visible-token behavior is optional in one section but required elsewhere

The profile section says visible-token rules apply “if one is used,” while the
test-vector schema requires `expected_visible_token` and a visible-token replay
test.

### Required correction

Choose one rule. The cleaner option is:

```text
retrieval full fingerprint =
lowercase SHA-256 hex

retrieval visible token =
first 24 hex, uppercase
```

The token must remain a derived retrieval identifier and must never replace the
formal claim ID.

## 9. Non-blocking observations

1. Requiring exact UTF-8/NFC and uppercase percent encoding for typed family and
   cluster IDs is deterministic and acceptable.
2. Keeping review copies inside a dedicated non-authority directory is
   acceptable.
3. The non-circular `8 correction artifacts + 9 copies -> manifest last` design
   is sound.
4. Conformance replay inside C2 is implementation self-checking, not the final
   independent review. The instruction already preserves C3 as the actual
   independent review, so this wording is not blocking.
5. No repository execution, modification, materialization, model, or API activity
   was performed in this review.

## 10. Current authority and stop point

```text
Stage2F-D v2 = AUTHORITATIVE
Stage2F-E0 = CLOSED_AND_FROZEN
Stage2F-E = CLOSED_AND_FROZEN
Stage2G-A = NOT_YET_CLOSED_OR_FROZEN

C2 correction execution = NOT AUTHORIZED
Stage2G-B = NOT AUTHORIZED
Stage2G-C = NOT AUTHORIZED
```

No Stage2G-A design file, authority file, or review-evidence original should be
modified.

The next task should be limited to creating a concise corrected C1 executable
wrapper and freezing the five contract clarifications above. Only after that
instruction-level review passes should C2 be separately authorized.
