# opencroatia

A catalogue of openly available online resources about Croatia: open data, registries and APIs, geodata and historical maps, digitised libraries, archives and museums, research, law, language resources, civic tech, international sources, and the long tail of enthusiast sites (forums, Topoteke, local history, hiking, weather).

- `reports/Open resources about Croatia.md` — the full research report (2026-12-19)
- `research_notes/` — the per-topic notes behind it, with sources
- `data/resources.json` — the catalogue, one resource per line; **this is the source of truth** (schema: `data/SCHEMA.md`)
- `site/` — the atlas page (map + searchable list); `site/resources.json` is a copy of `data/resources.json`
- `tools/validate.py` — validates `data/resources.json`; `tools/simplify_counties.py` — builds `site/counties.geojson` from geoBoundaries HRV ADM1

After editing the data: `tools/deploy.sh` (validates, copies the data into site/, rsyncs to https://materijali.online/opencroatia/). Republish the claude.ai page separately if wanted.

Page: https://claude.ai/artifact/4sPDX3tDSuq6FSvuyLSDLk (private, artifact slug 1f544ba4-0035-4b18-90e0-a79cfde52dc1)
