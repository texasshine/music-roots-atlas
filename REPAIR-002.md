# AiAtlas / Music Roots: foundational data repair 002

**Staged 2026-12-24. Data-only revision.** Baseline is the locally recovered Music Roots v2 release (GitHub main commit 5295271afb0c2e68cf0fccb83d897ed6935ca4b7). At the repair checkpoint no application source, UI, assets, media files, or live deployment was changed. For this authorized publication, the static index was rebuilt from the repaired JSON using the unchanged build script; controller/canvas tests passed at 390×844, 844×390 and 1366×800. Repair 001's audit remains an independent validation gate.

## Results

The dataset retains 5,351 mapped records, 4,602 catalogue entries, 26 typed relationships, 11 makers, and 28 listening records. All record IDs and coordinates remain unchanged. There are 701 existing record revisions and 864 logged field changes, including 407 museum chronology anchors, 135 period-index changes, 266 missing genre labels, and four museum accession citations. Museum accessories, documents, toys and reproductions are identified without changing the existing Object date status required by current filters; their narrower evidence subtype is stored separately.

The original date discrepancy count was 424. For 404 records, the imported sorting anchor was outside the institution's structured range but compatible with its published century. Those anchors were moved to the nearest value in the intersection. For 20 more, the museum raw numerical range is absent or conflicts with the published display date. All 20 current public collection descriptions were checked. Three received source-supported contextual anchors; the other 17 retain the published text-derived anchor. The raw contradictory metadata remains in the review queue; the exact object date is not implied. The broad date ranges are navigational evidence envelopes, not object lifetimes or precise events. Mixed BCE/CE date labels are handled as signed ranges.

For the 406 similarity groups (1,291 records), unique source identities or accessions were confirmed; none were merged or removed. The original heuristic validator still emits similarity notices. These are retained for traceability, not duplicates proven to be errors.

All 1,308 Global Jukebox rounded location coordinates and catalog years match the recovered source data. All 255 groups of museum city/country reference points are internally consistent. This is not a claim that every historical origin or workshop location is known. The 43 normalized catalogue homonym groups remain separate; 3,213 MIMO and Hornbostel-Sachs entries were matched against the original vocabulary IDs and preferred names.

All 29 records classified as Recognition after correction were checked against the institutional recognition date, with earlier UNESCO proclamations recorded separately where documented. Bahia note: the Bahia samba tradition is the UNESCO inscription, not Rio. The migration relationship is retained without an invented migration date. The older banjo chronology does not establish a direct Caribbean-to-mainland route and was recategorized as comparison. The Vallenato listing is distinguished as urgent safeguarding. All 11 maker descriptions were corroborated, and 22 of 26 relationship claims were independently checked in this pass. Four remain in the external review queue.

## Files

- `data/world.json`, `chronology.json`, `catalogue.json`, `discovery.json`: compatible replacement data files for the existing release; no new world records.
- `data/interop.json`: regenerated cross-atlas evidence-anchor manifest using the existing unchanged manifest builder.
- `data/evidence-metadata.json`: additive provenance sidecar keyed by stable record ID; original Met accession, original numerical bounds, source text, source classification, geographic role, Global Jukebox source fields, evidence subtypes and documented uncertainty. Listening and relationship evidence are separated from historical subject dates.
- `data/catalogue-identities.json`: additive concept identities; preserves source vocabulary identity, aliases, taxonomy, homonyms, and distinguishes local provisional identifiers from MIMO concept IDs.
- `audit/change-ledger.json`: before/after fields, reasons, source URLs.
- `audit/review-queue.json`: 20 upstream numerical date discrepancies with public display verification and disposition.
- `audit/similarity-reconciliation.json`: all baseline similarity groups and original source identifiers.
- `audit/catalogue-review.json`: homonym and identity checks.
- `audit/external-verification-remaining.json`: remaining independent source/claim checks, geographical precision limits, media record verification limits.
- `audit/validation-summary.json`, `repair-001-regression.json`, `original-validator.txt`, `baseline-checksums.json`, `stage-checksums.json`: validation and provenance.

## Required future listening-data policy

A is actual historical recording; B is a documented reconstruction using replica/period-appropriate instruments or scholarly interpretation; C is a recording on an original surviving instrument; D is modern documentation of a living tradition. The last category must never be passed off as period-correct historical audio. When an original recording is unavailable, seek properly documented period-appropriate recreation instruments or suitable modern iterations and clearly distinguish fidelity, original represented period, actual session date, performer, instrument, source and rights. If evidence or authorized audio access is unavailable, leave silence or a source-page reference. No newly acquired audio, added listening records, or third-party media playback in this repair.

## Validation and remaining work

The existing AiAtlas validator and Repair 001 audit both passed (no structural errors). All original source and release-file hashes remain unchanged. Sidecar data is not consumed by the current UI; it is groundwork for the later architecture phase. The staged repair was subsequently rebuilt for the authorized publication. The simulated controller/canvas tests passed. Full physical-device testing remains outstanding. Archive metadata verification was limited by direct LOC retrieval: five item identities were corroborated from institutional index/metadata, three with contextual corroboration, seven exact items not independently retrieved. The 13 external listening page descriptions were corroborated without downloading or playing audio. Detailed historical source verification for other curated milestones and supplementary catalogue names, four relationship checks, and independent geographic gazetteer validation still remain. Do not proceed to code repairs or publish until these data-level limitations are accepted or resolved.

The original checkpoint layout listed above was packaged in the private repair archive. In the authorized repository revision, the JSON files are at the repository root and the audit files are bundled in repair-002-audit.zip. The sidecars remain additive data only. The original release remains recoverable in Git history.
