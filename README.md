# opencroatia

A catalogue of openly available online resources about Croatia: open data portals, registries and APIs, geodata and historical maps, digitised libraries, archives and museums, research repositories, law, language resources, civic tech, international sources, and the long tail of enthusiast sites (railway and bus forums, Topoteke, local history, hiking, weather).

**Browse it: https://materijali.online/opencroatia/** — a searchable list next to a county map of what each resource covers, in English and Croatian (`#en` / `#hr`; resource descriptions are in English for now).

As of 2026-12-21: 1,038 resources, 227 tied to a specific place, 153 global platforms with Croatian coverage (OpenInfraMap, ENTSO-E, RIPEstat, Copernicus…), 455 usable by scripts and AI agents (machine API, bulk download or MCP server), 22 recorded as dead. 262 entries were taken from the [Hrvatska u izvorima](https://zagreb.lol/izvori-podataka/) catalogue at zagreb.lol (tagged `via zagreb.lol`).

## Files

- `catalog/resources.json` — the catalogue, one resource per line. **This is the source of truth.** Schema: `catalog/SCHEMA.md`.
- `reports/Open resources about Croatia.md` — the research report behind it, with sources.
- `research_notes/` — the per-topic research notes.
- `site/` — the atlas page (map + list, plain HTML + Leaflet). `site/resources.json` is a copy of the catalogue.
- `tools/validate.py` — checks the catalogue. `tools/simplify_counties.py` builds `site/counties.geojson` from geoBoundaries HRV ADM1. `tools/deploy.sh` validates, copies the catalogue into `site/` and rsyncs it to the web server. `tools/merge_entries.py` merges new entries from JSONL files, skipping duplicate ids and URLs.

## For agents and scripts

Fetch `https://materijali.online/opencroatia/resources.json` (or `catalog/resources.json` here) and filter on the `agent` field:

- `agent.api` — `ckan`, `rest`, `ogc`, `oai-pmh`, `gtfs`, `feed`, `sparql`… with `agent.endpoint` and `agent.auth`
- `agent.bulk` — a full download exists
- `agent.mcp` — known MCP servers; `generic: false` marks servers built for that Croatian source (e.g. Narodne novine, Sudski registar, HNB, DZS, ZET, cadastre)

```sh
jq -c '.[] | select(any(.agent.mcp[]?; .generic == false)) | {name, url, mcp: [.agent.mcp[] | select(.generic|not) | .url]}' catalog/resources.json
```

Every entry also records `access`, `license` and `status`; check a source's own terms before reusing it.

## Contributing

Add or fix entries in `catalog/resources.json` (keep one object per line), run `python3 -I tools/validate.py`, and open a pull request.

## License

Catalogue, report and notes: CC BY 4.0. Code: MIT. County outlines: ODbL (geoBoundaries). See `LICENSE`. The listed resources carry their own terms.
