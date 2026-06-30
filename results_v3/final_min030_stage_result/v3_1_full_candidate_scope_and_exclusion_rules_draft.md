# v3.1 full candidate scope and exclusion rules draft

## 1. Purpose

This file drafts the sample-scope rules required before any possible v3.1 full experiment. It does not authorize full execution and does not modify any TSV, official question bank, triples, reasoning paths, or knowledge source.

## 2. Possible full sample set sources

Potential sources must be confirmed before execution:

| possible_source | draft use | confirmation needed |
|---|---|---|
| 30q candidate set | Prior candidate-stage reference and possible overlap subset. | Confirm whether these IDs are included, excluded, or used only as calibration references. |
| candidate TSV or candidate export | Possible source for expanded sample selection. | Confirm path, version, freeze date, and whether it is read-only. |
| official question bank | Possible source for formal full sample IDs. | Confirm exact file, version, and no-modification rule. |
| hold set | Possible reserved set for separate evaluation. | Confirm whether hold questions remain excluded or are used in a separately labeled hold analysis. |
| manually curated additions | Possible expansion set. | Confirm IDs, rationale, and whether they are candidate-only or formal full samples. |

## 3. Inclusion rules draft

Potential inclusion rules:

- include only samples with stable, unique sample IDs;
- include only samples with confirmed question text and scenario labels;
- include only samples with available evidence or a clearly defined no-retrieval baseline condition;
- include only samples whose source is traceable to a confirmed read-only artifact;
- include only samples that have not been deprecated or superseded by a replacement ID;
- include replacement IDs only when the replaced ID is explicitly excluded;
- include hold questions only if the user separately authorizes a hold-labeled evaluation.

## 4. Exclusion rules draft

Potential exclusion rules:

- exclude duplicate sample IDs;
- exclude deprecated samples or replaced samples when the replacement is used;
- exclude ambiguous samples with unresolved wording or source mismatch;
- exclude samples whose evidence source cannot be traced;
- exclude samples that would require changing the official question bank to run;
- exclude hold questions unless a separate hold-set protocol is authorized;
- exclude samples with unclear baseline applicability until the baseline protocol is clarified.

## 5. Hold-question handling principle

Hold questions should not be silently mixed into the full sample set. They should be handled by one of these explicitly selected policies:

| hold_policy | meaning |
|---|---|
| exclude_hold | Hold questions remain reserved and are not used in full. |
| separate_hold_eval | Hold questions are evaluated in a separately named and reported hold-stage analysis. |
| include_with_label | Hold questions are included only with explicit labels and user authorization. |

The default draft recommendation is `exclude_hold` unless the user explicitly chooses otherwise.

## 6. Candidate TSV vs official question bank

| item | candidate TSV or candidate export | official question bank |
|---|---|---|
| role | Working or staging source for candidate selection. | Formal source for official sample definitions if selected. |
| stability | May include drafts, replacements, or candidate-only rows. | Should remain stable and read-only during preparation. |
| edit rule | Do not modify during this preparation step. | Do not modify `aquaculture_questions_v3.tsv`. |
| reporting label | Must be clearly labeled as candidate-derived if used. | Must be versioned and cited if used for full. |

Reminder: do not modify the official `aquaculture_questions_v3.tsv` during full preparation.

## 7. Required final sample-ID confirmation

Before full can be authorized, create and review a final manifest containing:

- final sample ID list;
- source file or source artifact for each ID;
- scenario type or topic label;
- inclusion reason;
- exclusion list with reason;
- hold-set handling decision;
- replacement mapping such as old ID to revised ID where applicable;
- total sample count;
- checksum or freeze note if available.

No full experiment should proceed until the final sample IDs are explicitly confirmed by the user.
