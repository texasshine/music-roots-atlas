# Music Roots Atlas

[Explore the globe](https://texasshine.github.io/music-roots-atlas/)

Choose Instruments, then a family, name or evidence type. Select a row to open that record or Map to isolate the results. The arrows move in chronological order. Drag the year scale to reveal records cumulatively. Use the X beside Filtered to restore the globe.

The atlas contains 5,351 entries, including 15 archival audio excerpts. An entry can be a dated object, a performance, a documentary reference or a design milestone. Multiple examples can share a place, date or name. None of those facts alone establishes the first invention or cultural transmission. The catalog is selective and geographically uneven.

## Evidence

- [The Met Open Access](https://github.com/metmuseum/openaccess), CC0 object data. Distinct accession numbers can describe similar objects. Country or region anchors are approximate. The displayed date takes priority over the sorting year. Early, mid and late centuries use approximate anchors.
- Wood et al., [Global Jukebox Cantometrics](https://github.com/theglobaljukebox/cantometrics/blob/main/cldf/songs.csv), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Selected and shortened catalog records with rounded coordinates. Look up song_id in the source. Multiple instruments may share a performance. Recording metadata does not grant rights to reuse audio.
- [GeoNames](https://www.geonames.org/), CC BY 4.0, via geonamescache. CountryInfo regional reference coordinates. Locations represent catalog associations and approximate geography.
- [National Jukebox](https://data.labs.loc.gov/jukebox/), Library of Congress. Excerpts from 00:08 through 00:28, faded and re-encoded as MP3. See audio-sources.tsv.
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
