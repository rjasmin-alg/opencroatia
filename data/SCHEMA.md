# resources.json schema

`data/resources.json` is one JSON array, one object per resource, one object per line.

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
