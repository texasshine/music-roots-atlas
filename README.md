# Music Roots Atlas

How did music move, mix and change across cultures and time?

Download index.html and open it in a browser. The globe, 405 records, 13 guided journeys and 15 archival excerpts work offline. Citations open online.

## Rebuild

With Python 3.10 or later, run these commands from the repository root.

    python3 -m zipfile -e assets.zip .
    python3 build_atlas.py

Edit world.json for records and trail.js for journeys. The asset archive holds engine files, licenses and the clips. Update the embedded count labels if the number of tours or recordings changes. The evidence ledger stays outside this repository.

## Sources and scope

Dates may indicate the age of an object, a session, documentation or recognition. Map anchors can be approximate. Comparison does not establish descent. Coverage is selective.

- Wood et al., [Global Jukebox Cantometrics](https://github.com/theglobaljukebox/cantometrics), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Selected records, adapted labels and rounded coordinates.
- [The Met Open Access](https://github.com/metmuseum/openaccess), CC0. Country markers represent catalog geography.
- [National Jukebox](https://data.labs.loc.gov/jukebox/), Library of Congress. Excerpts from 00:08 to 00:28, faded and encoded as MP3. See audio-sources.tsv. Review territorial rights before public distribution.
- Natural Earth and WebGL Earth terrain. Font and software notices in the engine folder.

## Globe and timeline

The slider shows cumulative evidence through the selected year. The scale gives more space to recent centuries. Arrow keys move by one year, play advances by evidence dates, and tapping the year restores 2026. Approximate dates and ranges use a representative year or approximate start for filtering. Maintain chronology.json by record ID when editing world.json. Layout controls and styles live in layout.js and layout.css. A record link opens the information panel. Drag its handle to resize or close with X.
