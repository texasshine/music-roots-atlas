# Music Roots | Historical audit 007
28 December 2026 • Staged from 006 • 5,351 mapped records

## Attribution repairs

The atlas previously described a former attribution, a source and several other roles as maker or artist credits. The [Met double bass](https://www.metmuseum.org/art/collection/search/503176) now identifies Bartolomeo Cristofori as a former attribution. The [guqin](https://www.metmuseum.org/art/collection/search/732581) separates maker Liqun Xiong from calligrapher Meilin Zhang. The [horn](https://www.metmuseum.org/art/collection/search/310967) retains the museum’s question mark on the Mundari attribution.

The evidence now stores ordered credits and medium. Of 1,136 objects with named credits, 136 have a prefix or suffix. These can indicate uncertainty or other context. We revised 1,132 summaries and retained the four hand-written Cupisnique whistle descriptions. See the separate audit archive in audit/changes007.json for each before and after.

## Evidence and limits

All 3,932 museum rows matched the saved [Met Open Access](https://github.com/metmuseum/openaccess) extract by object ID on accession, title, artist display name, date text and classification. This checks transcription. It cannot independently date an object or establish where an instrument originated.

For 189 targeted online catalogue checks, we compared accession, date and named credits under their roles, including qualifiers. Indexed fields matched in 187 cases. Two initial discrepancies cleared on individual page review, the horn and guqin linked above. The remaining 3,743 received extract checks only. See audit/Museum-007.csv for item links and status. The sample favors complex credits and cannot estimate an atlas-wide error rate.

## Duplicate review

The validator flags repeated title, date display and map point. All 3,932 accessions are unique. Retain the 855 museum collisions with distinct accessions. These identifiers distinguish catalogue entries, though multiple entries can describe parts of one object. Compare the other 30 pairs against recording session, performer, take and archive identifiers before merging anything. Run python audit_duplicates.py to regenerate audit/collisions007.csv. No rows merged or removed.

## Release checks

Manifest and static build succeeded. Ten negative tests passed, including changing the former attribution to maker. Simulated canvas and controller tests passed at 390×844, 844×390 and 1366×800. Chromium's executable was missing, so real browser rendering and audio remain untested. Keep the full checkpoint private pending publication and rights review. This report describes the pre-commit checks.
