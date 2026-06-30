# v3.2 External Source Claim Mapping After Manual Collection

## Boundary

This mapping uses only traceable local files found during the manual-collection inventory. It does not update source registry, triples, paths, topic tags, or knowledge files.

Status values:

- `verified_candidate`: formal direct source support found and mapped.
- `needs_review`: only method/status boundary support is available.
- `source_gap`: no adequate traceable source was found.
- `reject`: candidate should be rejected in current form.

## P0 Claim Mapping

| P0 claim | user-supplemented source file | title / author / year or identifiable info | support type | source quality | candidate status | mapping decision |
|---|---|---|---|---|---|---|
| low pH affects fish physiology / feeding stability | none found | none | none | no traceable source | source_gap | No direct support. |
| pH adjustment or pH fluctuation feeding recovery boundary | none found | none | none | no traceable source | source_gap | No direct support. |
| observation-first rather than one-time increase after pH-low instability | none found | none | none | no traceable source | source_gap | No direct support. |
| water exchange as partial relief, not complete system recovery | none found | none | none | no traceable source | source_gap | No direct support. |
| water exchange environmental fluctuation / stress | none found | none | none | no traceable source | source_gap | No direct support. |
| post-water-exchange feeding recovery should not be immediate or unique | none found | none | none | no traceable source | source_gap | No direct support. |

## Existing Non-External Internal Clues

| internal clue | related claim | direct / adjacent | source quality | candidate status |
|---|---|---|---|---|
| `aquaculture_knowledge.txt` item 6 / `aquaculture_knowledge_v2.txt` K006 / KV3_011 | pH-low physiology, feeding stability, gradual recovery | direct internal only | internal draft; no formal source identity | source_gap for verified use |
| `aquaculture_knowledge.txt` item 14 / K014 / KV3_006 | water exchange partial relief and fluctuation boundary | direct internal only | internal draft; no formal source identity | source_gap for verified use |
| K028 internal note | post-water-exchange feeding caution | direct internal only | internal/manual extension; literature verification needed | source_gap |
| current v3 pH-high / ammonia metadata | pH-high is not pH-low; partial-support separation | direct method/status support | metadata and failure analysis | needs_review only |

## Claim Mapping Conclusion

No P0 claim gained direct external-source support in this pass. No candidate status can move to `verified_candidate`.

