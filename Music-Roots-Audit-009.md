# Music Roots 009 | What the map point means

29 December 2026 • Prepared from release 008 • 5,351 entries retained

## Scope

Checked 5,240 records against catalogue data. The remaining 111 curated entries were outside this comparison. All markers and sorting years stayed in place. The 121 revised cards comprise 49 museum objects and 72 recording records. No audio was added.

For 3,932 Met objects, country, city, region and cultural label agreed with the saved [Met Open Access](https://github.com/metmuseum/openaccess) extract after trimming whitespace. A literal question mark in 49 cultural labels now triggers a visible caution. This rule misses other expressions of uncertainty. A museum label cannot establish a community’s own preferred name or an object's origin.

For 1,308 [Global Jukebox entries](https://github.com/theglobaljukebox/cantometrics/blob/50f58b0689568e6bd993f4dd7a6a6d06f98bf314/cldf/songs.csv), the locality strings matched and the map points reproduced the source local coordinates rounded to one decimal place. This checks transcription, not geographic accuracy. The three supplied homeland coordinate pairs remain separate in the evidence. The export distinguishes the marker role, locality and reported session where supplied. Session information is available for 69 entries, including 68 with an explicit location in brackets and one additional festival record.

## Findings

- **Brooklyn and Reggio Calabria.** Entries 2825 and 2826 map to Brooklyn. Both now describe the performers’ connection to Reggio Calabria separately. Neither point establishes where the music originated.
- **Rarotonga.** Eleven 1992 festival records now use the spelling in the [University of Hawaiʻi festival record](https://hawaii.edu/oceanic/film/filmdb/2923.html). The source wording is retained in metadata. That reference corroborates the festival location, not each individual performance.
- **Country Blues.** Entry 605 gives Kentucky and catalogue year 1928. [UCSB’s Brunswick discography](https://adp.library.ucsb.edu/index.php/matrix/refer/2000223276) places Dock Boggs’s session in New York on March 10, 1927. The card flags the conflict. The original marker represents neither proposed session. The performance credit names vocals and banjo, so the guitar tag was removed. Verify archive copy 6A60.A73 against Brunswick 131 before changing the timeline.
- **Deer Dance.** Separating session text from the date surfaced two additional comparisons involving entry 3026 and entries 898 and 899. The references, personnel descriptions and durations differ. Retain all three. The review table now covers 40 pairs including the four unresolved comparisons from 008.
- **Streaming.** Metadata notes explicitly deny streaming for the 11 festival records and two Cameroon entries. None were in the player. The build rejects player links to those 13 record IDs. The other 1,295 source entries have unverified permission. This guard cannot identify copies attached under unrelated IDs.

## Verification and next work

All 20 rejection tests and three simulated viewport checks passed. The first import exposed the two additional comparisons. After updating the review table, repeating the import left the world data, metadata and pair table byte-identical. See audit/locations009.csv, audit/changes009.json and audit/Recording-pairs-009.csv. Keep 008 tables as historical snapshots. The private checkpoint includes the updated scripts, source data and rebuilt site. Version 009 was staged for publication with 010.

Next priorities are independent place checks for ambiguous markers, review of cultural terms beyond question marks and resolution of the recording-copy conflicts.
