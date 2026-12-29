# Music Roots 010 | Instruments and historical evidence
29 December 2026 • Includes the full staged 009 work • Previous GitHub version 008

## What changed for someone using the atlas

The banjo trace now finds Dock Boggs’s “Country Blues.” My 009 edit left the family name Strings in the position the directory treated as an instrument. The build now supplies 1,608 explicit instrument terms for 1,173 performance records, checks their order against the search tags and rejects mismatches. The other 135 field entries remain catalogue records without a reviewed instrument mapping. This is a partial index of ensembles.

The directory now distinguishes depictions and documents from physical instruments. An [accordion daguerreotype](https://www.metmuseum.org/art/collection/search/504134) remains evidence of an instrument in an image. It no longer appears as a surviving accordion under the Objects filter. The date comparison also separates ten depictions or documents and six accessories, reproductions or toys.

Compared with 009, 76 world records changed, with 59 tag edits, 35 summary edits, 16 citation edits, 14 layer changes, four date labels and one title. Categories overlap. All 5,351 IDs, map coordinates and sorting years remain intact.

## Classification findings

- The [keyed cittern](https://www.metmuseum.org/art/collection/search/501621) and a [second example](https://www.metmuseum.org/art/collection/search/504252) were indexed as pianos. The [Piano Harmonica](https://www.metmuseum.org/art/collection/search/501772) uses a piano action on metal tongues. It retains keyboard browsing with a metallophone index term. [Barrel organs](https://www.metmuseum.org/art/collection/search/501786) now have a mechanical instrument label and a wind layer.
- Eight harp guitars, two Aeolian harps and other compound names were separated from the generic harp trace. Seven jaw-harp records were moved out of the string-harp index. The [Global Jukebox](https://github.com/theglobaljukebox/cantometrics/blob/50f58b0689568e6bd993f4dd7a6a6d06f98bf314/cldf/songs.csv) specifically identifies mbira in entry 232. Its alternative English description had caused a false piano match. Six balafon credits, three kazoo credits and other missing secondary terms were restored.
- [Rabab 500716](https://www.metmuseum.org/art/collection/search/500716) is indexed as a plucked lute. Entries 3221 and 3223 explicitly pair marimba and xylophone terminology. These assignments are editorial interpretations of the catalogue descriptions. Thirty shared-name assignments remain unresolved, including 18 dulcimers whose two vocabulary candidates carry the same classification code. Nine further labels are withheld from exact concept linking. These include a [transverse flute catalogued as a panpipe](https://www.metmuseum.org/art/collection/search/504211). No vocabulary entries were merged.

## Evidence reviewed

The 3,932 museum classification fields and 1,308 source instrument strings matched the saved source extracts after whitespace handling. For 52 selected Met pages I also checked accession and classification against the online object entry. This checks transcription and specific classification decisions. It does not verify each object's provenance, date or playing technique. The museum-wide comparison uses the existing snapshot.

All 111 curated records have a scope note in audit/curated010.csv. The 26 UNESCO listing dates matched indexed institutional records. The three other recognition events concern two Grammy awards and the German national inventory. Dates of recognition do not establish origins. For older evidence, the notes identify exactly which aspect was checked. For example, the Ur tablet's subject is supported while its precise date remains open.

The ledger covers all 26 relationships. For 24, the central comparison was supported by the reviewed material, sometimes through indexed text or secondary discographies. The [Met lute essay](https://www.metmuseum.org/essays/the-lute) now accompanies the pipa and oud comparison. [Füssen’s museum](https://www.stadt-fuessen.de/Kultur/Museen-und-Kunst/Museum-der-Stadt) supports the guild date. The [Met explanation of piano and harpsichord actions](https://www.metmuseum.org/perspectives/inventing-cristofori-piano) replaces an inaccessible reference. The two connections below remain partial or open. No new lineage was asserted.

## Evidence still needed

1. Confirm four excerpts against original matrices or archive copies. Entry 15113 has no confirmed take 3 or session match. The [Victor 17880 discography](https://www.78discography.com/vic17500.html) supports take 1 and the two performance dates. Entry 209656 needs comparison with other quadrille issues, including the [1904 figures](https://adp-assets.library.ucsb.edu/BoligBlackLabelDiscography_12inch.pdf#page=41). Entries 132887 and 117558 still need exact session confirmation. All four display provisional dates. No audio was authenticated by listening in this pass.
2. Match “Paulette” archive 4B20.B9 with [Smithsonian Folkways FW04407_209](https://folkways.si.edu/sigbrien-bellis-and-veneise-macelise/paulette-romantic-song/caribbean-world/music/track/smithsonian). The label gives a 1951 release and Global Jukebox lists 1952. Neither establishes the exact session or marimba construction.
3. Resolve the ambiguous instrument names, the four source-track comparisons from 008 and the location questions from 009. Prior recording restrictions remain in force. No audio was added.
4. Test 010 in actual desktop and phone browsers before publishing. Chromium was unavailable locally. All 22 rejection checks and simulated controller checks at 390×844, 844×390 and 1366×800 passed.

## Files inside the checkpoint

- audit/classification010.csv covers all 5,351 entries. The display term is the first tag. For secondary instruments consult the structured evidence metadata.
- audit/curated010.csv and audit/relationships010.csv record check scope and source links.
- audit/changes010.json records before and after values for the 76 changed world records. Code, concept assignments and metadata changes are additional.
- audit/test010.log, audit/smoke010.log and audit/build010.log record validation results. Duplicate warnings are retained for review.
