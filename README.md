# Music Roots Atlas · Discovery release 2 / Data repair 002

[Explore the globe](https://texasshine.github.io/music-roots-atlas/)

Choose Instruments, then a family, name or evidence type. Select a row to open that record or Map to isolate the results. The arrows move in chronological order. Drag the year scale to reveal records cumulatively. Use the X beside Filtered to restore the globe.

This development release preserves 5,351 entries, the 4,602-entry instrument catalogue, and 15 existing archival audio excerpts. It adds 13 institution-hosted listening references (28 total), 26 typed historical relationships, 18 guided journeys, 11 maker records, chronological comparison and an experimental cross-atlas export. No new sound files were downloaded or embedded. An entry can be a dated object, a performance, a documentary reference or a design milestone. Multiple examples can share a place, date or name. None of those facts alone establishes the first invention or cultural transmission. The catalog is selective and geographically uneven.


## Foundational data repair 002

The 2026-12-24 repair retains all 5,351 record IDs and coordinates, all 4,602 catalogue entries, 26 relationships, 11 makers, and 28 listening references. It includes 864 logged field changes across 701 existing records, including chronology, indexing, citation and evidence corrections. Read [REPAIR-002.md](REPAIR-002.md) for scope, provenance, verification limits, and remaining work; [repair-002-audit.zip](repair-002-audit.zip) contains the full machine-readable ledger and validation results. No application code or new media changed.

## Discovery release

- **Discover** opens focused journeys, an evidence-based relationship explorer, makers and simultaneous history. Journeys reveal visited evidence only. Geographic links appear only where a migration relationship is documented; all route geometry is schematic. The year slider still displays approximate evidence anchors.
- **Listen** opens Time Travel Radio. Filter by the represented period, recording evidence class and text; compare two entries, or map the matching historical records. A: archival clip, B: reconstruction, C: surviving period instrument played later, D: contemporary living tradition/interpretation.
- New media references link to the source institution. They do not embed or fetch external audio. Some source pages present documentaries or research about recordings rather than a standalone track. Publication or copyright dates are labeled as such, not assumed to be recording dates. The supplied archival clips are unchanged.
- **Historical connections** includes an earlier/later network and individual citations, not a claim that all similar instruments descend from one another. The selective relationship seed is derived from the prior atlas's cited evidence, not an independent peer review of every source.
- **Simultaneous history** maps evidence within a chosen year window. Geographic bands are approximate longitude/latitude groups, not political or cultural boundaries. Evidence anchors cannot establish simultaneous use of all of the instruments.
- **The makers** centers the people, communities, mechanisms, materials and workshops behind instrument history.

## Build and verification

The archive is a self-contained source package. From its root:

    python3 -m zipfile -e assets.zip .
    python3 manifest.py
    python3 build_atlas.py
    node smoke_release.cjs

Then open index.html. The development build was checked against the existing live catalogue count, and simulated controller/canvas tests passed at three viewport sizes. The local Chromium binary was missing, so real-browser rendering of this updated build and mobile/desktop interaction tests remain pending. With Playwright and a Chromium browser installed, run:

    python3 test_release.py

Or set CHROMIUM_PATH to the executable. The existing historical data was retained without deduplicating flagged records. Do not treat potential duplicate warnings as confirmed duplicate identities.

## Shared AiAtlas architecture

The `interop.json` export uses permanent namespaced IDs, WGS84 coordinates, signed BCE/CE sorting years (no year zero), explicit date semantics and evidence sources. Relationships carry a typed assertion and their own citations. This is a versioned migration bridge, not a live multi-atlas overlay. Other atlases must implement the same identity and chronological contracts and resolve common entities before cross-world exploration is reliable.


## Evidence

- [The Met Open Access](https://github.com/metmuseum/openaccess), CC0 object data. Distinct accession numbers can describe similar objects. Country or region anchors are approximate. The displayed date takes priority over the sorting year. Early, mid and late centuries use approximate anchors.
- Wood et al., [Global Jukebox Cantometrics](https://github.com/theglobaljukebox/cantometrics/blob/main/cldf/songs.csv), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Selected and shortened catalog records with rounded coordinates. Look up song_id in the source. Multiple instruments may share a performance. Recording metadata does not grant rights to reuse audio.
- [GeoNames](https://www.geonames.org/), CC BY 4.0, via geonamescache. CountryInfo regional reference coordinates. Locations represent catalog associations and approximate geography.
- [National Jukebox](https://data.labs.loc.gov/jukebox/), Library of Congress. Excerpts from 00:08 through 00:28, faded and re-encoded as MP3. See discovery.json for the existing session references; rights information is available at each source.
- Individual citations accompany the historical notes. Keyboard instruments are grouped by playing interface. Brass includes lip-vibrated instruments regardless of material. Family labels and name grouping are partly automated and subject to correction.

## Build

Download the repository. Run the following from its root with Python 3.10 or later.

    python3 -m zipfile -e assets.zip .
    python3 build_atlas.py

Open index.html in a browser. Sources open online. The globe and audio work locally. Keep world.json and chronology.json synchronized by ID. Instrument records use their family as layer and their instrument name as the first tag. Edit layout.js and layout.css for the responsive panel, timeline and directory. Edit trail.js for guided listening. Engine files and license notices are inside assets.zip.

## Instrument catalogue

[Open A–Z](https://texasshine.github.io/music-roots-atlas/#catalogue). The catalogue includes 3,952 name and group entries, 9 parts terms and 641 classification terms. Search also checks multilingual labels. Dates reflect matching atlas records in chronological order. Matches use normalized primary names and can include homonyms. A matching label, a comparative link or a shared classification alone cannot establish descent or influence.

- [MIMO vocabulary files](https://github.com/philharmoniedeparis/mimo) from Philharmonie de Paris, Instrument Keywords and Hornbostel–Sachs. Labels, hierarchy and cross-references are adapted from the published SKOS data.
- Supplemental names and links adapted from [List of musical instruments](https://en.wikipedia.org/wiki/List_of_musical_instruments) by Wikipedia contributors, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The selected, regrouped supplemental list in catalogue.json is available under the same license.
- Additional labels come from mapped records. Each source link identifies the evidence for that entry. Coverage is incomplete. The Needs dates view flags entries with no direct dated matches.
