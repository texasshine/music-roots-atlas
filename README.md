# Music Roots 010
Open index.html for the atlas. For source builds extract assets.zip here and create an audit directory. The research tables are archived separately. Use Python 3.10+ and Node 18+ from this directory.

    python3 manifest.py
    python3 test_evidence.py
    python3 build_atlas.py
    node smoke_release.cjs

For real browser tests install Playwright and Chromium and run python3 test_release.py with CHROMIUM_PATH set if necessary. Use a current browser. Edit the JSON sources directly, preserve IDs and update matching evidence. Do not run the legacy release_data.py generator. It overwrites the reviewed data. Keep the audit package private pending rights and publication review.
## Evidence

- [The Met Open Access](https://github.com/metmuseum/openaccess), CC0 object data. Distinct accession numbers can describe similar objects. Country or region anchors are approximate. The displayed date takes priority over the sorting year. Early, mid and late centuries use approximate anchors.
- Wood et al., [Global Jukebox Cantometrics](https://github.com/theglobaljukebox/cantometrics/blob/main/cldf/songs.csv), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Selected and shortened catalog records with rounded coordinates. Look up song_id in the source. Multiple instruments may share a performance. Recording metadata does not grant rights to reuse audio.
- [GeoNames](https://www.geonames.org/), CC BY 4.0, via geonamescache. CountryInfo regional reference coordinates. Locations represent catalog associations and approximate geography.
- [National Jukebox](https://data.labs.loc.gov/jukebox/), Library of Congress. Excerpts from 00:08 through 00:28, faded and re-encoded as MP3. See discovery.json for the existing session references; rights information is available at each source.
- Individual citations accompany the historical notes. Keyboard instruments are grouped by playing interface. Brass includes lip-vibrated instruments regardless of material. Family labels and name grouping are partly automated and subject to correction.

## Instrument catalogue

[Open A–Z](https://texasshine.github.io/music-roots-atlas/#catalogue). The catalogue includes 3,952 name and group entries, 9 parts terms and 641 classification terms. Search also checks multilingual labels. Dates reflect matching atlas records in chronological order. Matches use normalized primary names and can include homonyms. A matching label, a comparative link or a shared classification alone cannot establish descent or influence.

- [MIMO vocabulary files](https://github.com/philharmoniedeparis/mimo) from Philharmonie de Paris, Instrument Keywords and Hornbostel–Sachs. Labels, hierarchy and cross-references are adapted from the published SKOS data.
- Supplemental names and links adapted from [List of musical instruments](https://en.wikipedia.org/wiki/List_of_musical_instruments) by Wikipedia contributors, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The selected, regrouped supplemental list in catalogue.json is available under the same license.
- Additional labels come from mapped records. Each source link identifies the evidence for that entry. Coverage is incomplete. The Needs dates view flags entries with no direct dated matches.

## Recording audit 008

The standard build runs offline. To reproduce the source comparison, download the [pinned Global Jukebox CSV](https://github.com/theglobaljukebox/cantometrics/raw/50f58b0689568e6bd993f4dd7a6a6d06f98bf314/cldf/songs.csv) unchanged and run `python3 recording_audit.py /path/to/songs.csv` before regenerating the manifest and build. This refreshes the evidence, selected summaries and pair table. The script checks the Git blob ID first. The earlier audit_duplicates.py regenerates the historical 007 collision list only. See Music-Roots-Audit-008.md for interpretation. The full audit package remains separate from the public website.

## Geography and rights 009

See Music-Roots-Audit-009.md. The recording audit now writes audit/Recording-pairs-009.csv. Preserve the geography fields, raw catalogue attributions and streaming reviews when editing the metadata. The separate location ledger and before/after log are release snapshots.

## Classification 010

See Music-Roots-Audit-010.md. instrument_index.py derives explicit performance instruments and object subtypes at build time. Edit recognized_instruments in evidence-metadata.json together with the matching world tags. Shared-name assignments live in concept-links.json. Unresolved terms stay out of exact vocabulary matches. The new CSV files are snapshots of this audit.
