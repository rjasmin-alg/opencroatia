# resources.json schema

`catalog/resources.json` is one JSON array, one object per resource, one object per line.

| field | type | meaning |
|---|---|---|
| `id` | string | stable kebab-case slug, unique (e.g. `zeljeznice-net-forum`) |
| `name` | string | display name, Croatian name first where one exists |
| `url` | string | main URL (https where it works) |
| `links` | array of {label,url} | optional extra entry points: API, bulk download, OAI-PMH, a specific subforum, Wayback copy |
| `cat` | enum | `gov` open data & registries · `stats` statistics · `geo` geodata & modern maps · `histmap` historical maps · `library` libraries, books, newspapers · `archive` archives & records · `museum` museums, photos, heritage registers · `science` research repositories · `law` legal texts & parliament · `language` language/NLP resources · `edu` education · `transport` transport data & enthusiasts · `history` local history, genealogy, memorials · `nature` nature, outdoors, weather · `culture` film, music, sport, other culture · `civic` civic tech & community · `intl` international/EU sources · `list` existing curated lists |
| `type` | enum | `portal` · `api` · `dataset` · `collection` · `forum` · `wiki` · `site` · `database` · `service` (WMS/WFS etc.) · `list` · `model` |
| `desc` | string | 1–3 sentences: what is there, with concrete sizes/counts and dates |
| `size` | string | optional, e.g. `3,982 datasets`, `141,384 posts (Tramvaji u Zagrebu)` |
| `formats` | string | optional, e.g. `CSV, JSON, API (CKAN)`, `WMS/WFS`, `HTML forum` |
| `license` | string | optional, e.g. `Otvorena dozvola`, `CC BY 4.0`, `public domain mark`, `all rights reserved`, `unknown` |
| `access` | enum | `open` (free download/reuse) · `free-view` (free to read, no reuse/bulk) · `registration` · `on-request` · `paid` |
| `status` | enum | `live` · `unverified` (timeouts/bot-blocked) · `stale` (alive, not updated in years) · `dead` |
| `checked` | string | ISO date last verified, e.g. `2026-12-19` |
| `cov` | enum | geographic coverage: `national` · `international` · `county` · `city` · `point` |
| `counties` | array of string | for `cov: county`: Croatian county names as in `site/counties.geojson` (`Grad Zagreb`, `Istarska`, `Splitsko-dalmatinska`, …) |
| `place` | string | for `city`/`point`: place name (`Zagreb`, `Prelog`, `Vukovar`) |
| `lat`,`lon` | number | for `city`/`point`: WGS84 coordinates, 4 decimals |
| `period` | string | optional time span of the content, e.g. `1789–1945` |
| `tags` | array of string | optional free tags (`ZET`, `tramvaji`, `GTFS`, `Glagolitic`) |
| `agent` | object | optional; present only when an AI agent or script can use the resource programmatically (see below) |

## `agent` (agent-friendly access)

Set on entries with a documented machine interface, a bulk download, or an MCP server. Plain HTML sites, forums and viewers get no `agent`, even if scrapable.

| key | type | meaning |
|---|---|---|
| `api` | enum, optional | main machine interface: `rest` JSON/XML web API · `ckan` CKAN Action API (data.gov.hr, data.zagreb.hr, data.rijeka.hr, and publisher collections on data.gov.hr) · `oai-pmh` repository harvesting · `ogc` WMS/WFS/WMTS/WCS/CSW/INSPIRE ATOM · `sparql` · `graphql` · `iiif` · `gtfs` transit feed · `feed` RSS/Atom/XML feed that is not OGC · `other` |
| `endpoint` | string, optional | base URL or docs of that interface; omitted when no endpoint could be verified |
| `auth` | enum | `none` · `key` (API key/token) · `oauth` · `registration` (free account needed) |
| `bulk` | bool, optional | `true` when a full/bulk download exists (dumps, ZIP, ATOM, dataset files, git repo) |
| `mcp` | array of {name,url,note,generic} | optional; existing MCP (Model Context Protocol) servers covering it. `generic: true` marks a general-purpose server (any CKAN portal, Wikidata, OAI-PMH…), `false` one built for this Croatian source. `note` says official/unofficial, generic or Croatian-specific, hosted URL and auth |
| `note` | string, optional | one short line: verification date/result, rate limits, quirks; says "unverified" when the endpoint was not confirmed live |

Downloadable-only datasets have `bulk: true` and no `api`. Entries whose only machine access is an MCP server have `mcp` and no `api`.
