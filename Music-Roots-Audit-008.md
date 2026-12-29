# Music Roots | Recording audit 008

28 December 2026 • Staged after [commit fd44514](https://github.com/texasshine/music-roots-atlas/commit/fd44514455e9bc71fe14eeb30490c4dc5ea1de1b)

## What changed

The [public atlas](https://texasshine.github.io/music-roots-atlas/) loaded 5,351 records in Chrome. Searching Cristofori and opening the Florence double bass showed the corrected former attribution from 007. This checks the live feature, not every deployed byte. These live checks preceded publication of 008.

All 1,308 Global Jukebox entries matched the [source catalogue](https://github.com/theglobaljukebox/cantometrics/blob/50f58b0689568e6bd993f4dd7a6a6d06f98bf314/cldf/songs.csv) by song ID on title, catalogue year, genre, instrument text, community label, society ID and region after whitespace normalization. Wood et al., Global Jukebox Cantometrics, CC BY 4.0. Adaptations include shortened summaries and structured references. These comparisons verify transcription. They cannot establish the accuracy of fieldwork, cultural labels, instrument identification or dates of origin.

All 1,308 citations now point to a fixed revision. The evidence stores archive references, supplied duration text, validated durations and audio reference types. The 63 revised cards identify entries by number and distinguish related catalogue material. No recordings were added, removed or merged.

## Findings

The 30 original warnings compared each later entry with the first in its group. Comparing every pair produced 35 same-display pairs. Splitting archive references at semicolons and comparing exact trimmed components found four overlaps, one already among those 35. The 38 unique pairs appear in the separate audit archive under audit/Recording-pairs-008.csv. Missing metadata is marked unknown. The table compares text, not sound.

| Outcome | Pairs | Interpretation |
|---|---:|---|
| Separate catalogue entries | 32 | No sufficient basis for a merge. Different tracks can still document one event. |
| Continuation | 1 | Song for a Rich Man 3605 explicitly continues 3606. Preserve sequence and both IDs. |
| Shared collection | 1 | Kabe 458 and Kano 459 have separate B7 and B8 track references. |
| Priority comparison | 4 | Resolve from source audio or archival documentation before asserting performance identity. |

## Priority comparisons

| Entries | Evidence | Next check |
|---|---|---|
| 2700 / 9222 | Different titles share 4A65.B1. The catalogue flags possible filing errors. | Compare WFS1B.26B and WFS1B.26A with the original coding sheets. |
| 2254 / 9231 | Lakuala and Lakukuala share T1493.4. Vocal descriptions disagree. | Compare WFS3.35 with T1493.4 and verify personnel. |
| 755 / 8005 | Both cite 2C18.A1. Durations are 2:58 and 1:01. | Check whether WFS8.10 excerpts the longer track. |
| 2686 / 9113 | Same named performer and song notes, different archive references. Durations are 1:33 and 1:30. | Compare 4A63.B5 against 4A13.A13 for repeat issue or separate take. |

Entry 30077, Timonia, illustrates the reverse problem. Its notes describe simultaneous recording of different parts on two machines. A file count cannot stand in for a performance count.

## Gaps and safeguards

55 entries lack an archive reference. The audio field contains 1,138 identifier-like values, 136 pending markers, 27 missing values, six embed snippets and one other URL. No snippet was executed or inserted into the site. Identifiers confer no playback or reuse rights. Entries 365 and 1549 lack both an archive reference and an audio field value. Seventeen durations are blank. Entry 2648 retains the ambiguous value 0:01:46:00 without assigning a playback length.

The rebuild checks identity, citations, duration handling, audio placeholders and displayed archive details. All 15 negative tests and three simulated viewport checks passed. Repeating the import reproduced identical world data, evidence metadata and pair table. Audio comparison, independent session dating and browser testing of the staged version remain open.
