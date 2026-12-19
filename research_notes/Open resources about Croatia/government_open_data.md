# Croatian public-sector open data: portals, registries and APIs (national, county, city)

Method note: on 2026-12-19 every URL below was probed with `curl` from the research host (Croatia/EU IP). "Live (verified)" means HTTP 200 and the expected page title or JSON. "No DNS/timeout" (curl code 000) means the host did not answer from the test machine. That usually means the host is gone or was never real. It does not prove the service is dead under another URL. Dataset counts come from live CKAN API calls made the same day, unless another source is named.

## 1. National portal: data.gov.hr (Portal otvorenih podataka)

### Takeaway
data.gov.hr is a live CKAN 2.9.9 portal with **3,982 datasets from 393 publisher organisations** (19 Dec 2026). It has a full CKAN API, DCAT harvesting, and a high-value-datasets (HVD) section of about 88 datasets. About 78% of datasets use the national "Otvorena dozvola" licence. data.europa.eu harvests it (3,977 records), together with the NIPP geoportal (409) and data.zagreb.hr (204), for **4,591 Croatian datasets on data.europa.eu**, 89 of them flagged HVD.

### Cited Findings
- **CKAN version and extensions:** the `status_show` API reports CKAN 2.9.9, default locale `hr`, and these extensions: harvest, ckan_harvester, dcat, dcat_json_interface, dcat_rdf_harvester, csw_harvester, spatial_metadata, spatial_query, datastore, xloader, geo_view, comments. API base: `https://data.gov.hr/ckan/api/3/action/` — [data.gov.hr status_show](https://data.gov.hr/ckan/api/3/action/status_show)
- **Dataset count:** `package_search` returns **3,982 datasets**. The newest updates on 19 Dec 2026 were "Registar zaklada RH", "Evidencija pravnih osoba Katoličke Crkve u RH" and "Službene granične crte", so the portal is actively updated. — [package_search API](https://data.gov.hr/ckan/api/3/action/package_search?rows=0)
- **Resource formats (dataset counts):** XLSX 1022, PDF 960, CSV 824, HTML 556, XLS 478, DOCX 230, JSON 191, XML 181, GeoJSON 108, SHP 102, WMS 87, KML 79, WFS 57. Many "datasets" are therefore PDFs or HTML links, not machine-readable data. — [package_search facets](https://data.gov.hr/ckan/api/3/action/package_search?rows=0&facet.field=%5B%22res_format%22%5D)
- **Licences:** Otvorena dozvola (OD) 3,110; CC BY 4.0 312; Public Domain 25; Other (Open) 18; not specified 9; CC BY-SA 4.0 5; Other (Not Open) 1; ODC-By 1. The Open Licence text is at data.gov.hr/otvorena-dozvola (English: /open-licence-republic-croatia). — [package_search facets](https://data.gov.hr/ckan/api/3/action/package_search?rows=0&facet.field=%5B%22license_id%22%5D); [Osijek page linking to the licence](https://www.osijek.hr/otvoreni-podaci/)
- **High-value datasets:** a query with `fq=hvd_category:*` returns 88 datasets. — [API](https://data.gov.hr/ckan/api/3/action/package_search?rows=0&fq=hvd_category:*)
- **Largest publishers (dataset counts):** Grad Zagreb 210, Grad Rijeka 181, MUP 114, DZS 105, Državna geodetska uprava 87, Grad Rovinj 74, Ministarstvo zaštite okoliša i energetike (marked NEAKTIVAN) 61, Grad Ivanec 57, Ministarstvo poljoprivrede 52, Državni inspektorat 42, MPUDT (Ministry of Justice, Public Administration and Digital Transformation) 41, Međimurska ž. 40, Primorsko-goranska ž. 37, Bjelovarsko-bilogorska ž. 37, HAOP (NEAKTIVAN) 36, Grad Osijek 31, Grad Šibenik 23, HANFA 23, Carinska uprava 22, HNB 20, Grad Karlovac 20, DSV 20, Porezna uprava 19, Grad Pula 15, Grad Varaždin 14, NSK 13, HZZO 11, Ministarstvo financija 10, Hrvatske vode 10, Grad Dubrovnik 9, DKOM 9, DIP 7, Povjerenik za informiranje 6, HZZ 4, HERA 4, FINA 4, HZMO 3, Grad Split 3, DHMZ 3, Sukob interesa 2, HŽPP 1, HZJZ 1, HTZ 1. Several hundred općine (municipalities) and courts publish small numbers of datasets. Many organisations are labelled "(NEAKTIVAN)" because they were abolished or merged and their datasets were left orphaned. — [organization facet](https://data.gov.hr/ckan/api/3/action/package_search?rows=0&facet.field=%5B%22organization%22%5D&facet.limit=400)
- **Harvest into data.europa.eu:** the data.europa.eu search API, filtered on country=hr, returns **4,591 datasets**. By catalogue: "Portal otvorenih podataka Hrvatska" 3,977, "NIPP Geoportal Hrvatska" 409, "DATA – Grad Zagreb" 204, "National Single Information Point Croatia" 1. 89 are flagged HVD. — [data.europa.eu hub search API](https://data.europa.eu/api/hub/search/search?filter=dataset&limit=0&facets=%7B%22country%22%3A%5B%22hr%22%5D%7D)
- **2025 portal changes:** the portal got enhanced search, better categorisation and usage-statistics visualisations. DCAT-AP 2.0 was implemented and a dedicated HVD section was added under Implementing Regulation (EU) 2023/138. MPUDT added court statistics and public-sector employment datasets. — [ODM 2025 factsheet Croatia](https://data.europa.eu/sites/default/files/2025-12/2025_odm_factsheet_croatia.pdf)
- **History:** the portal was established in 2015 and is run by the ministry responsible for digital transformation (formerly SDURDD, now MPUDT). The open data policy document is dated May 2025. — [MPUDT Politika otvorenih podataka, svibanj 2025 (PDF)](https://mpudt.gov.hr/UserDocsImages/dokumenti/Portal%20otvorenih%20podataka,%20svibanj%202025/Politika%20otvorenih%20podataka%20svibanj%202025.pdf)

### Inferences
- Hundreds of datasets show `metadata_modified` = 2026-04-15/16/17. This looks like a bulk re-index or migration (probably the 2025–26 portal upgrade), not real data refreshes. Treat "last modified" dates with caution.
- Many municipal entries are links to PDF budgets on the municipality's own website (for example, `https-www-opcina-tompojevci-hr-transparentnost-rada-proracun`). Breadth is high but machine-readability is uneven.

### Gaps
- No official usage or download statistics were retrieved. Group/theme counts were not returned (`group_list` gave an empty result).

## 2. City and county portals

### Takeaway
Only **two cities run their own live CKAN portals: Zagreb (data.zagreb.hr, 204 datasets) and Rijeka (data.rijeka.hr, 184 datasets)**. Every other city (Osijek, Split, Pula, Zadar, Varaždin, Karlovac, Dubrovnik, Šibenik, Koprivnica, Virovitica) either publishes on data.gov.hr as an organisation or has a simple "Otvoreni podaci" web page. None of the guessed `data.<city>.hr` subdomains resolved.

### Cited Findings
- **data.zagreb.hr:** live. CKAN API at `https://data.zagreb.hr/api/3/action/`. **204 datasets**, all published by Grad Zagreb, 202 under Otvorena dozvola. Formats: CSV 163, XLSX 112, GeoJSON 111, SHP 101, KML 79, plus file geodatabases (GDB/FGDB). The latest update on 2026-12-19 was "Bajs Zagreb" (bike-share). Example datasets: dimnjačarske koncesije, registar službenih vozila gradske uprave, geoportal kvaliteta zraka, registar sportskih djelatnosti. — [data.zagreb.hr API](https://data.zagreb.hr/api/3/action/package_search?rows=1); [national catalogue search](https://data.gov.hr/ckan/api/3/action/package_search?q=koncesij)
- **Related Zagreb resources:** GeoPortal Zagreb (ZIPP, live) — [geoportal.zagreb.hr](https://geoportal.zagreb.hr). iTransparentnost, a budget-spending transparency portal (live) — [transparentnost.zagreb.hr](https://transparentnost.zagreb.hr).
- **data.rijeka.hr:** live, CKAN 2.9.2, **184 datasets**. Publishers: Grad Rijeka 128, KD Vodovod i kanalizacija 10, Energo 10, KD Čistoća 9, Gradsko kazalište lutaka 8, KD Autotrolej 6, Poslovni sustavi 5, Muzej Grada Rijeke 3, HNK Ivana pl. Zajca 2, KD Kozala 2. All CC BY. Formats: XLS 132, CSV 81, PDF 41. Latest update 2026-12-11. — [data.rijeka.hr API](https://data.rijeka.hr/api/3/action/package_search?rows=1)
- **Rijeka on data.gov.hr:** a further 181 Rijeka datasets appear on the national portal. These overlap heavily with data.rijeka.hr. — [org facet](https://data.gov.hr/ckan/api/3/action/package_search?rows=0&facet.field=%5B%22organization%22%5D&facet.limit=400)
- **Osijek:** www.osijek.hr/otvoreni-podaci/ is live. It is a page on the city site that links to the national Otvorena dozvola, not a separate portal. Osijek has 31 datasets on data.gov.hr. data.osijek.hr and data.gradosijek.hr do not resolve. — [Osijek Otvoreni podaci](https://www.osijek.hr/otvoreni-podaci/)
- **Virovitica:** the "OTVORENI PODACI – Grad Virovitica" page is live. It was published 2022-03-30 and modified 2026-04-16. — [virovitica.hr/otvoreni-podaci](https://www.virovitica.hr/otvoreni-podaci)
- **Varaždin:** a 2020 source listed it among cities with their own portals (with Zagreb, Rijeka and Koprivnica). In 2026, data.varazdin.hr does not resolve and varazdin.hr/otvoreni-podaci returns 404. "GIS Grada Varaždina" at gis.varazdin.hr is live. Varaždin has 14 datasets on data.gov.hr. — [Pristupinfo "Otvoreni podaci za mlade" 2020 (PDF)](https://pristupinfo.hr/wp-content/uploads/2020/10/otvoreni-podaci-za-mlade.pdf); [gis.varazdin.hr](https://gis.varazdin.hr)
- **Koprivnica:** listed as having its own portal in 2020 (same source). koprivnica.hr/otvoreni-podaci/ now returns 404, and data. and opendata.koprivnica.hr do not resolve. Grad Koprivnica has 9 datasets on data.gov.hr. — [Pristupinfo 2020 PDF](https://pristupinfo.hr/wp-content/uploads/2020/10/otvoreni-podaci-za-mlade.pdf)
- **Split, Pula, Zadar, Karlovac, Dubrovnik, Šibenik:** no standalone portal. The guessed `data.<city>.hr` hosts did not resolve; split.hr/otvoreni-podaci redirects to the homepage; the Pula, Zadar, Karlovac and Dubrovnik "otvoreni-podaci" pages return 404. Datasets on data.gov.hr: Šibenik 23, Karlovac 20, Pula 15, Dubrovnik 9, Split 3; Zadar does not appear among the 393 organisations. — [org facet](https://data.gov.hr/ckan/api/3/action/package_search?rows=0&facet.field=%5B%22organization%22%5D&facet.limit=400)
- **Counties on data.gov.hr:** Međimurska 40, Primorsko-goranska 37, Bjelovarsko-bilogorska 37, Koprivničko-križevačka 33, Brodsko-posavska 19, Osječko-baranjska 14, Zagrebačka 10, Varaždinska 8, Sisačko-moslavačka 8, Krapinsko-zagorska 7, Dubrovačko-neretvanska 7, Vukovarsko-srijemska 6, Ličko-senjska 5, Požeško-slavonska 4, Istarska 3, Karlovačka 1. Splitsko-dalmatinska, Zadarska, Šibensko-kninska and Virovitičko-podravska do not appear as publishers. — same source
- **Small-town standouts on data.gov.hr:** Rovinj-Rovigno 74, Ivanec 57, Ljubešćica 34, Slatina 34. — same source
- **ODM 2025:** says the "majority" of local and regional bodies conduct open data initiatives. — [ODM 2025 factsheet](https://data.europa.eu/sites/default/files/2025-12/2025_odm_factsheet_croatia.pdf)
- **proracun.hr:** live. It is a search portal for local-government budgets (proračuni JLS). data.gov.hr entries link to it, e.g. `proracun.hr/proracuni.php?kid=173` for Martinska Ves. — [proracun.hr](https://proracun.hr)

### Inferences
- In practice Croatia has a hub model: a national CKAN plus two city CKANs (Zagreb and Rijeka, both harvested or mirrored). The "own portals" listed in 2020 for Varaždin and Koprivnica appear to be defunct.
- Most budget-transparency subdomains we guessed (otvoreni.proracun.zagreb.hr, proracun.rijeka.hr, otvoreni.proracun.split.hr) did not resolve. Our guesses may simply have been wrong, so treat their status as unconfirmed rather than dead.

### Gaps
- We could not identify which earlier city portals existed (e.g. Pula, Osijek) and when they shut down. No archival source was found.

## 3. Key registries and APIs

### Takeaway
The strongest machine-readable sources are:
- the Sudski registar REST API (free registration, OAuth2, 39 endpoints, includes GFI financial statements);
- HNB's open exchange-rate API;
- DZS PX-Web (PC-Axis databases);
- the MPUDT registries on data.gov.hr (associations, foundations, state property) with CSV/JSON/XML/API.

Several high-interest registers are search-only or restricted: Obrtni registar, Registar stvarnih vlasnika, FINA RGFI, and asset declarations.

### Cited Findings
**Business and legal entities**
- **Sudski registar public API (sudreg-data.gov.hr):** live. The root redirects to an Oracle APEX app (`/ords/r/srn_rep/vanjski-srn-rep/home`). The OpenAPI spec "Sudski registar api – javni" **v3.0.4** has **39 paths**: `/subjekti`, `/detalji_subjekta`, `/tvrtke`, `/sjedista`, `/email_adrese`, `/pravni_oblici`, `/pretezite_djelatnosti`, `/predmeti_poslovanja`, `/temeljni_kapitali`, `/podruznice`…, `/statusni_postupci`, `/objave_priopcenja`, **`/gfi`** (annual financial statement filings), `/promjene` (change feed), `/snapshots`, `/counts`, plus code lists (`/sudovi`, `/nacionalna_klasifikacija_djelatnosti`, `/bris_registri`, `/valute`…). Authentication is OAuth2 client-credentials with token URL `https://sudreg-data.gov.hr/api/oauth/token`. — [OpenAPI spec](https://sudreg-data.gov.hr/api/javni/dokumentacija/open_api)
- **sudreg API access details (third-party):** registration is free with e-mail verification and yields a client ID/secret. A test environment runs at sudreg-data-test.gov.hr. The developer guide is the PDF "upute-za-razvojne-inzenjere-v3.0.0.pdf". Not verified against official docs. — [sudreg_ex Elixir client README](https://readme.hex.pm/sudreg_ex/0.1.0)
- **Scrapers and clients for sudreg:** an Apify actor exists. — [Apify sudreg-scraper](https://apify.com/studio-amba/sudreg-scraper.md)
- **Human-facing Sudski registar search:** live — [sudreg.pravosudje.hr](https://sudreg.pravosudje.hr/ords/r/esudreg/public/1?clear=APP). data.gov.hr lists it as an HTML dataset — [dataset](https://data.gov.hr/ckan/api/3/action/package_search?q=sudski%20registar)
- **Obrtni registar (craft register) search:** pretrazivac-obrta.gov.hr returns HTTP 200, but the page title is "Request Rejected", meaning a WAF blocks automated clients. It is search-only, with no bulk download found. Only Sisačko-moslavačka ž. lists an "Obrtni registar" HTML link on data.gov.hr. — [pretrazivac-obrta.gov.hr](https://pretrazivac-obrta.gov.hr); [catalogue search](https://data.gov.hr/ckan/api/3/action/package_search?q=obrtni%20registar)
- **FINA RGFI (public annual financial statements):** the public application `rgfi.fina.hr/JavnaObjava-web/` is live but redirects to a user login page (`prijavaKorisnika.jsp`). It requires free registration and is not open bulk data. The rgfi.fina.hr root returns 404. GFI document metadata is also exposed through the sudreg API `/gfi`. — [RGFI JavnaObjava](https://rgfi.fina.hr/JavnaObjava-web/); [sudreg OpenAPI](https://sudreg-data.gov.hr/api/javni/dokumentacija/open_api)
- **FINA on data.gov.hr:** 4 datasets, including "Informacije o ugovorenim koncesijama" (CSV). This is the closest thing to an open concessions register. Separate registar-koncesija hosts did not resolve. — [catalogue search "koncesij"](https://data.gov.hr/ckan/api/3/action/package_search?q=koncesij)
- **Registar udruga RH (associations):** an open dataset published by MPUDT in CSV/JSON/XML/HTML, updated 2026-12-18. "Registar stranih udruga" (foreign associations) is available in the same formats. The interactive registri.uprava.hr did not resolve from the test host. — [registar-udruga on data.gov.hr](https://data.gov.hr/ckan/dataset/registar-udruga)
- **Registar zaklada / Registar stranih zaklada (foundations):** open CSV/JSON/XML/HTML from MPUDT, updated 2026-12-19. — [catalogue search "zaklada"](https://data.gov.hr/ckan/api/3/action/package_search?q=zaklada)
- **Evidencija pravnih osoba Katoličke Crkve u RH:** a dataset updated 2026-12-19. — [package_search sorted by modified](https://data.gov.hr/ckan/api/3/action/package_search?rows=3&sort=metadata_modified%20desc)
- **Registar neprofitnih organizacija (RNO, Ministarstvo financija):**
  - The data are public under the access-to-information law and published on MFIN pages.
  - The register-page printout serves as proof of registration.
  - A DZS quality report says the data are available as CSV.
  - The old app URL banovac.mfin.hr/rnoprt/ did not resolve from the test host.
  - Related open dataset: "Registar proračunskih i izvanproračunskih korisnika" (MFIN, HTML/XLSX, updated 2026-07-27).
  - Sources: [gov.hr Računovodstvo udruga](https://gov.hr/hr/racunovodstvo-udruga/590?lang=hr); [Pravilnik NN 31/2015](https://narodne-novine.nn.hr/clanci/sluzbeni/2015_03_31_626.html); [catalogue](https://data.gov.hr/ckan/api/3/action/package_search?q=neprofitnih%20organizacija)
- **Registar stvarnih vlasnika (beneficial ownership, FINA):** FINA's information page is live. The e-Justice portal names FINA's register as Croatia's BO register. After CJEU joined cases C-37/20 & C-601/20 (22 Nov 2022) held that unrestricted public access is a serious interference with privacy, the EU BORIS interconnection "currently cannot provide public access". The rsv.fina.hr host did not resolve from the test host. — [FINA RSV page](https://www.fina.hr/javne-usluge-za-poslovne-subjekte/registri/registar-stvarnih-vlasnika); [CJEU press release HR](https://curia.europa.eu/jcms/upload/docs/application/pdf/2022-11/cp220188hr.pdf); [e-Justice BO registers](https://webgate.ec.europa.eu/e-justice/38576/HR/beneficial_ownership_registers__search_for_beneficial_ownership_information)
- **OIB:** no open public OIB lookup service was found. Treat OIB as available only indirectly, through sudreg API fields and registry datasets. (No source found; listed under Gaps.)
- **Registar zaposlenih u javnom sektoru (RegZap):** a catalogue search for "registar zaposlenih" returns 0 datasets. The ODM 2025 factsheet says MPUDT published new "public sector employment data", but these are aggregate statistics, not the register itself. rszp.gov.hr did not resolve. — [catalogue](https://data.gov.hr/ckan/api/3/action/package_search?q=registar%20zaposlenih); [ODM 2025](https://data.europa.eu/sites/default/files/2025-12/2025_odm_factsheet_croatia.pdf)
- **Središnji registar državne imovine (central state property register):** 4 open datasets from MPUDT — nekretnine (real estate), pokretnine (movables), prava (rights), financijska imovina (financial assets). Formats CSV/JSON/PDF plus an "api" resource, updated Oct 2026. imovina.gov.hr now redirects to mpgi.gov.hr. — [catalogue "registar državne imovine"](https://data.gov.hr/ckan/api/3/action/package_search?q=registar%20dr%C5%BEavne%20imovine)
- **Popis javnopravnih tijela (register of public-law bodies):** published by Povjerenik za informiranje on data.gov.hr, with an API resource "Dohvat javnopravnog tijela na temelju oznake". The TJV (tijela javne vlasti) directory is live. — [data.gov.hr dataset](https://data.gov.hr/ckan/en/dataset/popis-javnopravnih-tijela/resource/1f2c5ddd-c764-4017-8dfc-c889fd7968de); [tjv.pristupinfo.hr](https://tjv.pristupinfo.hr)
- **Interoperability catalogue / Government Service Bus (GSB):** ssi.gov.hr (live) catalogues registries and services available via GSB. This channel is for public bodies, not the public. — [ssi.gov.hr](https://ssi.gov.hr/en/interoperability/)

**Procurement, elections, integrity, budget**
- **EOJN RH (e-Oglasnik javne nabave):** live at eojn.hr (new platform). The old eojn.nn.hr does not resolve. No open-data or API link was found on the homepage; links point to an Azure DevOps documentation repository. DKOM (Državna komisija za kontrolu postupaka javne nabave, the procurement review body) has 9 datasets on data.gov.hr. "Javna nabava" (public procurement) returns 85 catalogue hits, mostly municipal procurement plans. — [eojn.hr](https://eojn.hr); [catalogue](https://data.gov.hr/ckan/api/3/action/package_search?q=javna%20nabava)
- **DIP (Državno izborno povjerenstvo, State Electoral Commission):**
  - The election archive at izbori.hr/arhiva-izbora/ is live.
  - 7 datasets on data.gov.hr: results of presidential (CSV/ZIP), parliamentary (ZIP), local (ZIP) and national-minority council elections, plus by-elections such as Pazin (CSV).
  - Sources: [izbori.hr arhiva](https://www.izbori.hr/arhiva-izbora/); [catalogue "izbori rezultati"](https://data.gov.hr/ckan/api/3/action/package_search?q=izbori%20rezultati)
- **Povjerenstvo za odlučivanje o sukobu interesa (Conflict of Interest Commission):**
  - sukobinteresa.hr is live but returned 403 to plain curl; its title loads with a browser User-Agent.
  - It publishes 2 datasets on data.gov.hr.
  - Public availability of officials' asset declarations (imovinske kartice) has fluctuated: media reported the Commission removed declarations from the web, and a legal fix was later proposed. Rules are in Pravilnik NN 8/2022.
  - Judges' asset declarations are published separately by DSV: "Imovinske kartice sudaca" (imovinske-kartice.pravosudje.hr/javno).
  - Sources: [sukobinteresa.hr](https://www.sukobinteresa.hr); [Dnevnik.hr](https://dnevnik.hr/vijesti/hrvatska/zbog-objave-imovinskih-karica-sdp-ide-u-izmjene-zakona---383837.html); [Pravilnik NN 8/2022](https://www.zakon.hr/c/podzakonski-propis/51196/nn-8-2022-%2819.1.2022.%29%2C-pravilnik-o-imovinskoj-kartici-obveznika-zakona-o-sprje%C4%8Davanju-sukoba-interesa); [catalogue](https://data.gov.hr/ckan/api/3/action/package_search?q=imovinske%20kartice)
- **State budget:** mfin.gov.hr is live. MFIN has 10 datasets on data.gov.hr, and "proračun" (budget) returns 437 catalogue hits, mostly local budgets as PDF/DOCX/XLSX. — [mfin.gov.hr](https://mfin.gov.hr); [catalogue "proračun"](https://data.gov.hr/ckan/api/3/action/package_search?q=prora%C4%8Dun)
- **Porezna uprava (Tax Administration):** porezna-uprava.hr is live, with 19 datasets on data.gov.hr. "Porezni dužnici" (tax debtors list) returned 0 catalogue hits; that list is published on the PU site, not as open data. — [porezna-uprava.hr](https://www.porezna-uprava.hr); [org facet](https://data.gov.hr/ckan/api/3/action/package_search?rows=0&facet.field=%5B%22organization%22%5D&facet.limit=400)
- **Courts:** e-Oglasna ploča sudova (live) and e-Predmet (live) are case-tracking systems. "Podaci s e-Oglasne ploče" has an MPUDT open-data description. Many individual courts publish small datasets. — [e-oglasna](https://e-oglasna.pravosudje.hr); [e-predmet](https://e-predmet.pravosudje.hr); [MPUDT PDF](https://mpudt.gov.hr/UserDocsImages/dokumenti/Otvoreni%20podaci/Podaci%20s%20e-Oglasne%20ploce.pdf)
- **Narodne novine (Official Gazette):** live at narodne-novine.nn.hr. The `/api/` path returns 404. — [narodne-novine.nn.hr](https://narodne-novine.nn.hr)
- **e-Savjetovanja (public consultations):** live — [esavjetovanja.gov.hr](https://esavjetovanja.gov.hr)
- **Land registry and cadastre:** OSS, the joint land-book/cadastre public application, is live. It is a lookup service, not bulk data. — [oss.uredjenazemlja.hr](https://oss.uredjenazemlja.hr)
- **Geodata:**
  - DGU (Državna geodetska uprava, State Geodetic Administration) Geoportal is live, and DGU publishes 87 datasets (WMS/WFS) on data.gov.hr.
  - NIPP (Nacionalna infrastruktura prostornih podataka, the national spatial data infrastructure) is live, and its geoportal catalogue (409 records) is harvested by data.europa.eu.
  - Sources: [geoportal.dgu.hr](https://geoportal.dgu.hr); [nipp.hr](https://www.nipp.hr); [data.europa.eu API](https://data.europa.eu/api/hub/search/search?filter=dataset&limit=0&facets=%7B%22country%22%3A%5B%22hr%22%5D%7D)

**Statistics and finance**
- **DZS (Državni zavod za statistiku, the national statistics office):**
  - The PX-Web "PC-Axis baze podataka" at web.dzs.hr/PxWeb/pxweb/hr/ is live. It has 21 databases: Cijene, Energija, Građevinarstvo, Industrija, BDP i nacionalni računi, Naselja i stanovništvo RH, Okoliš, Osobna potrošnja i siromaštvo, Poljoprivreda/lov/šumarstvo/ribarstvo, Popis poljoprivrede 2003, Popis poljoprivrede 2020, Pravosuđe, Robna razmjena s inozemstvom, Stanovništvo, Strukturne poslovne statistike, Subnacionalne statistike, Transport i komunikacije, Trgovina na malo, Tržište rada, Turizam, Znanost/tehnologija/informacijsko društvo.
  - The main site is podaci.dzs.hr (live). DZS publishes 105 datasets on data.gov.hr, e.g. the "Statistika u nizu" series and Census 2021 XLSX (54 hits for "popis stanovništva 2021").
  - Sources: [DZS PX-Web](https://web.dzs.hr/PxWeb/pxweb/hr/); [podaci.dzs.hr](https://podaci.dzs.hr); [catalogue](https://data.gov.hr/ckan/api/3/action/package_search?q=popis%20stanovni%C5%A1tva%202021)
- **HNB (Hrvatska narodna banka, the central bank):**
  - The exchange-rate API is live and needs no key. Example: `https://api.hnb.hr/tecajn-eur/v3?valuta=USD` returned JSON for tečajnica (rate list) no. 249, applicable 2026-12-21, with a USD middle rate of 1.070400. Rates are expressed per EUR since euro adoption.
  - The statistics pages are live, and HNB has 20 datasets on data.gov.hr.
  - Sources: [HNB API](https://api.hnb.hr); [sample call](https://api.hnb.hr/tecajn-eur/v3?valuta=USD); [HNB statistički podaci](https://www.hnb.hr/statistika/statisticki-podaci)
- **HANFA (Hrvatska agencija za nadzor financijskih usluga, the financial services regulator):** 23 datasets on data.gov.hr. — [org facet](https://data.gov.hr/ckan/api/3/action/package_search?rows=0&facet.field=%5B%22organization%22%5D&facet.limit=400)
- **HZZ (Hrvatski zavod za zapošljavanje, the employment service):** "Statistika On-Line" is live, plus 4 datasets on data.gov.hr. — [statistika.hzz.hr](https://statistika.hzz.hr)
- **HZMO (Hrvatski zavod za mirovinsko osiguranje, the pension insurance institute):** the statistics page is live, plus 3 datasets. REGOS, the central register of insured persons, has 7 datasets. — [mirovinsko.hr statistika](https://www.mirovinsko.hr/hr/statistika/538)
- **HZZO (Hrvatski zavod za zdravstveno osiguranje, the health insurance fund):** the published drug lists are live, plus 11 datasets on data.gov.hr. — [hzzo.hr liste lijekova](https://www.hzzo.hr/zdravstvena-zastita/objavljene-liste-lijekova)
- **HALMED (the medicines agency):** 10 datasets — medicine database, maximum prices, shortages, revoked authorisations. — [catalogue "lijekovi"](https://data.gov.hr/ckan/api/3/action/package_search?q=lijekovi)
- **CVH (Centar za vozila Hrvatske, the vehicle centre):** 8 datasets, including vehicle-age statistics and new vs. used M1 registrations as CSV/ZIP. — [catalogue "vozila"](https://data.gov.hr/ckan/api/3/action/package_search?q=vozila)
- **MUP (Ministry of the Interior):** 114 datasets, including road-safety bulletins (Bilten o sigurnosti cestovnog prometa; 2021 is XLSX, 2019–2020 are PDF). — [catalogue "prometne nesreće"](https://data.gov.hr/ckan/api/3/action/package_search?q=prometne%20nesre%C4%87e)

## 4. Environment, health, transport and energy data

### Takeaway
Environmental and meteorological data are well exposed. The air-quality portal and DHMZ XML feeds are live and machine-readable. Transport has an official National Access Point and GTFS feeds for HŽPP (national rail), ZET (Zagreb) and Autotrolej (Rijeka). Health statistics are mostly PDF/XLS reports. Energy data sit on operator sites (HOPS, HROTE, HEP ODS) rather than open-data portals.

### Cited Findings
- **Air quality (Kvaliteta zraka u RH):** the ISZZ portal at iszz.azo.hr/iskzl/ is live; /iskzl/api/ returns 404, so no documented public API was found. INSPIRE WMS/WFS versions are on data.gov.hr (DGU and MZOE datasets). Zagreb publishes a "Geoportal Kvaliteta zraka" dataset (CSV/GeoJSON/KML/SHP); Rijeka publishes measurement stations. — [iszz.azo.hr](https://iszz.azo.hr/iskzl/); [catalogue "kvaliteta zraka"](https://data.gov.hr/ckan/api/3/action/package_search?q=kvaliteta%20zraka)
- **ENVI portal okoliša** (the national environment and nature information portal) is live. HAOP (Hrvatska agencija za okoliš i prirodu, the former environment agency) has 36 datasets on data.gov.hr, now marked NEAKTIVAN after its merger into the ministry; haop.hr is still live. Bioportal (nature-protection GIS) is live. — [envi-portal.azo.hr](https://envi-portal.azo.hr); [bioportal.hr/gis](https://bioportal.hr/gis/); [haop.hr](https://www.haop.hr/hr)
- **DHMZ (Državni hidrometeorološki zavod, the met and hydrology service):**
  - Current-weather XML for Croatia at `https://vrijeme.hr/hrvatska_n.xml` is live and updates hourly. The sample showed 19.12.2026, term 10h, station RC Bilogora with lat/lon, temperature, humidity and pressure.
  - The hydrology sector site is live.
  - DHMZ has 3 datasets on data.gov.hr.
  - Sources: [vrijeme.hr XML](https://vrijeme.hr/hrvatska_n.xml); [hidro.dhz.hr](https://hidro.dhz.hr); [meteo.hr](https://meteo.hr)
- **Hrvatske vode (the water management agency):** voda.hr is live and Hrvatske vode has 10 datasets on data.gov.hr. The "vodni registar" path we guessed returned 404. — [voda.hr](https://www.voda.hr/hr)
- **HZJZ (Hrvatski zavod za javno zdravstvo, the public health institute):** the statistics page is live. HZJZ has only 1 dataset on data.gov.hr, so most health statistics are yearbook PDFs and XLS files on its own site. — [hzjz.hr/statisticki-podaci](https://www.hzjz.hr/statisticki-podaci/)
- **Transport NAP:** promet-info.hr is the "NPT – Croatian National Access Point" for transport data under the ITS Directive. It is live. — [promet-info.hr](https://www.promet-info.hr/en)
- **HAK road conditions:** live, HTML only. — [hak.hr stanje na cestama](https://www.hak.hr/info/stanje-na-cestama/)
- **HŽPP GTFS (rail plus replacement bus):**
  - `https://www.hzpp.hr/GTFS_files.zip` is live and serves application/zip. It is listed on data.gov.hr as "Vozni red HŽ Putničkog Prijevoza u GTFS obliku".
  - The Mobility Database lists 140 routes; its April 2026 validation found no errors and 3 warnings.
  - Sources: [HŽPP GTFS zip](https://www.hzpp.hr/GTFS_files.zip); [catalogue "GTFS"](https://data.gov.hr/ckan/api/3/action/package_search?q=GTFS); [Mobility Database mdb-3043](https://mobilitydatabase.org/feeds/gtfs/mdb-3043)
- **ZET Zagreb GTFS:** the page "Datoteke u GTFS formatu" is live, with a download link at /preuzimanja/odredbe/datoteke-u-gtfs-formatu/669. — [zet.hr GTFS](https://www.zet.hr/odredbe/datoteke-u-gtfs-formatu/669)
- **Autotrolej Rijeka GTFS:** Transitland lists feed f-u243-autotrolej (last fetched 2026-07-02). Autotrolej also has 6 datasets on data.rijeka.hr. — [Transitland](https://www.transit.land/feeds/f-u243-autotrolej); [data.rijeka.hr](https://data.rijeka.hr/api/3/action/package_search?rows=1)
- **Promet Split:** no GTFS feed was found. — [OSM Croatia/Javni prijevoz](https://wiki.openstreetmap.org/wiki/Croatia/Javni_prijevoz)
- **Other transport publishers on data.gov.hr:** Hrvatske ceste 8, HKZP (air navigation) 10, Hrvatske autoceste 2, Lučka uprava Rijeka 2, Plovput 1, HŽ Infrastruktura 1, Ministarstvo mora/prometa 12. — [org facet](https://data.gov.hr/ckan/api/3/action/package_search?rows=0&facet.field=%5B%22organization%22%5D&facet.limit=400)
- **Energy:**
  - HOPS (the transmission system operator) is live; [hops.hr](https://www.hops.hr)
  - HROTE (the energy market operator) is live; [hrote.hr](https://www.hrote.hr)
  - HEP ODS (the distribution system operator) is live; [hep.hr/ods](https://www.hep.hr/ods/)
  - HERA (the energy regulator) is live, with 4 datasets on data.gov.hr; [hera.hr](https://www.hera.hr/hr/html/index.html)
  - Energetski institut Hrvoje Požar has 5 datasets on data.gov.hr.
  - HAOP's "Kvaliteta goriva na benzinskim postajama" (fuel quality at petrol stations) is in HTML/XLS/XML.

## 5. Legal framework and EU Open Data Maturity rank

### Takeaway
The legal basis is the Zakon o pravu na pristup informacijama (ZPPI), NN 25/13, 85/15 and 69/22. The 2022 amendment transposed the Open Data Directive (EU) 2019/1024 and added an "otvoreni podaci" (open data) definition and duties. In the Open Data Maturity assessment Croatia is a below-average "follower". In 2024 its overall score was 68% against an EU27 average of 83%, and in 2025 its overall score fell by 8 percentage points, driven by the impact dimension.

### Cited Findings
- **The 2022 amendment:** ZPPI amendment NN 69/2022 was adopted 10 June 2022, published 17 June 2022 and in force 25 June 2022. It transposes Directive (EU) 2019/1024. It adds a definition of open data, retitles the heading above Art. 27 to include "i otvoreni podaci", and makes the Information Commissioner's access decisions binding and enforceable. — [NN 69/2022](https://narodne-novine.nn.hr/clanci/sluzbeni/2022_06_69_1025.html); [consolidated text (sudovi.hr)](https://sudovi.hr/sites/default/files/dokumenti/2023-12/ZPPI-2022-procisceni-tekst_0.pdf); [zakon.hr ZPPI](https://www.zakon.hr/z/126/zakon-o-pravu-na-pristup-informacijama)
- **Oversight:** the Povjerenik za informiranje (Information Commissioner) oversees the law and reports annually to the Sabor (e.g. the implementation report for 2022). — [pristupinfo.hr](https://pristupinfo.hr); [Sabor report 2022](https://www.sabor.hr/sites/default/files/uploads/sabor/2023-04-03/151105/IZVJ_PROVEDBA_ZPPI_2022.pdf)
- **ODM 2024 scores:** policy 87%, portal 71%, impact 49%, quality 67%; overall 68% vs EU27 83%. The rank history in the factsheet (#18, #18, #31, #22, #28 for 2020–2024) is ambiguous because of the layout. — [ODM 2024 factsheet Croatia](https://data.europa.eu/sites/default/files/country-factsheet_croatia_2024.pdf) (via search summary; not opened directly)
- **ODM 2025:** Croatia and Sweden were the only countries whose impact scores decreased. Croatia's overall score fell 8 pp, because "created impact" dropped 14 pp after Croatia reported it had no up-to-date information on social impact. Factsheet answers: there is no action plan in the national open data policy; "majority" of local/regional bodies run open data initiatives; portal traffic is monitored; metadata quality is monitored; there is no process to monitor reuse. — [ODM 2025 report](https://data.europa.eu/hr/open-data-maturity/2025?page=0%2C0%2C1); [ODM 2025 factsheet](https://data.europa.eu/sites/default/files/2025-12/2025_odm_factsheet_croatia.pdf)
- **Governance:** in 2025 Croatia set up a multisectoral "Koordinacija za provedbu politike otvorenih podataka" (Coordination for the Implementation of the Open Data Policy). — [datos.gob.es](https://datos.gob.es/en/etiquetas/dataeuropaeu-0) (secondary)

### Inferences
- If 2024 was 68% and 2025 fell 8 pp, the 2025 overall score is about 60%. That would place Croatia near the bottom of the EU27. This is inferred, not read from the factsheet: pdftotext did not extract the chart numbers.

### Gaps
- The exact 2025 overall score and rank could not be extracted, because the chart values are images in the PDF.

## Dead, defunct or unreachable endpoints (19 Dec 2026, from research host)
- **No DNS or timeout:**
  - City subdomains: data.osijek.hr, data.gradosijek.hr, data.split.hr, data.pula.hr, opendata.pula.hr, data.zadar.hr, data.varazdin.hr, data.karlovac.hr, data.dubrovnik.hr, data.sibenik.hr, data.koprivnica.hr, data.virovitica.hr, otvorenipodaci.rijeka.hr.
  - Old or guessed national hosts: eojn.nn.hr (old procurement platform, replaced by eojn.hr), registri.uprava.hr, banovac.mfin.hr/rnoprt, rszp.gov.hr, rsv.fina.hr, registar-koncesija hosts, data.dzs.hr, gtfs.hzpp.hr, sudska-praksa.csp.vsrh.hr.
  - Budget subdomains: otvoreni.proracun.zagreb.hr, proracun.rijeka.hr, otvoreni.proracun.split.hr.
  - Some of these may be wrong guesses rather than dead services, especially registri.uprava.hr and rsv.fina.hr, which are documented elsewhere. They may also block non-browser clients.
- **404s:**
  - City pages: rijeka.hr open-data page, varazdin.hr/otvoreni-podaci, koprivnica.hr/otvoreni-podaci, pula.hr, zadar.hr and karlovac.hr otvoreni-podaci, dubrovnik.hr/otvoreni-podaci (returns a 200 status but titled "Stranica nije pronađena", i.e. page not found).
  - National paths: rgfi.fina.hr root, iszz.azo.hr/iskzl/api/, narodne-novine.nn.hr/api/.
- **Suspended:** javna-nabava.info, a non-government procurement aggregator, now serves a suspended-hosting page.
- **Orphaned national publishers:** data.gov.hr organisations marked "(NEAKTIVAN)" — MZOE (61 datasets), HAOP (36), MGIPU Zavod za prostorni razvoj (20), SDURDD (10), former Uredi državne uprave and others. Their datasets remain but are no longer maintained.

### Gaps (overall)
- We found no official documentation of a public API for air quality, EOJN, Narodne novine or the Obrtni registar.
- The current public-access status of the RSV (beneficial ownership) register and of officials' asset declarations on sukobinteresa.hr could not be confirmed from primary pages.
- No reliable source was found for an open OIB lookup.
- GTFS for cities other than Zagreb and Rijeka (Split, Osijek GPP, Pula Pulapromet, Zadar Liburnija, Dubrovnik Libertas) was not found.
