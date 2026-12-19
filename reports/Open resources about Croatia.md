# Mapping Croatia's scattered open knowledge commons

**No maintained, comprehensive catalogue of open resources about Croatia exists. The materials themselves are plentiful, but they sit in a few hundred separate places.** The backbone is official. The national CKAN portal data.gov.hr holds **3,982 datasets from 393 publishers**. Only two cities run their own portals: data.zagreb.hr (204 datasets) and data.rijeka.hr (184). data.europa.eu harvests **4,591 Croatian datasets**. Since 2023 the State Geodetic Administration (DGU) has published national open bulk geodata (addresses, buildings, cadastral parcels, boundaries) under the national "Otvorena dozvola" licence. Heritage is held by the national library (NSK, over 200 TB of digital objects), the academy's DiZbi.HAZU (31,507 records) and dozens of small library and museum portals. Europeana is the most reusable route in: about **190k Croatian items, roughly 80% marked public domain**. Research output sits in Dabar (370,280 objects in 191 repositories) and Hrčak (about 500 journals). Croatian is one of the best-resourced small languages for NLP, with corpora of up to 2.7 billion tokens on CLARIN.SI. A long tail of enthusiast sources adds detail no institution holds. Examples are zeljeznice.net (141,384 posts on Zagreb trams and ZET buses alone), autobusi.org (380,614 posts), more than 30 geotagged Topoteka local-history archives, and crometeo.hr's 900+ volunteer weather stations. The closest existing lists are Code for Croatia's `open-data` repo, `awesome-croatia` and the NLP resource pages, and each covers only one slice. This report is therefore the first cross-domain inventory. Every entry gives URL, contents, formats/API, licence or access, geographic coverage and status, as checked on **19 December 2026**.

**How to read status.** "Live" means the URL answered HTTP 200 to a scripted check on 2026-12-19 from a Croatian/EU host. "Blocks bots" means a 403, 429, 202 challenge or Cloudflare/mod_security page: the site is presumably up in a browser but its content was not confirmed. "Timeout" means no answer from the test host. Several .hr hosts were flaky (Hrčak failed, then answered a minute later), so a timeout means "unverified", not "dead". "NXDOMAIN/no DNS" means the hostname does not resolve. That strongly suggests retirement, though some failures may be wrong guesses at the hostname. Coordinates are given where the notes supplied them, for the planned map.

## No existing list covers more than one slice

Nobody has built what this project is building. The searches found only partial lists, each limited to one domain or abandoned. They are useful as seeds to harvest, not as substitutes.

| Existing list / directory | URL | What it covers | Licence | Status Dec 2026 |
|---|---|---|---|---|
| Code for Croatia `open-data` ("Open Data HR") | github.com/codeforcroatia/open-data | About 34 Frictionless Data Package folders: `adm_granice_gradovi_opcine`, `djecji_vrtici`, `skole`, `financiranje_izbora`, `redovno_financiranje_stranaka`, `politicke_funkcije`, `registar_drzavne_imovine`, `stvarni_vlasnici`, `strukturni_fondovi_projekti`, `trziste_nekretnina_rh`, `registar_farmi`, `tijela_javne_vlasti`, `potpora_ocuvanje_radnih_mjesta_covid-19`, `kvaliteta_goriva`, `turisticke_zajednice`. The README's "Other open data resources" lists only 4 links (a box.com folder, a Socrata "code-for-croatia" catalogue, data.zagreb.hr, data.gov.hr) ([contents](https://api.github.com/repos/codeforcroatia/open-data/contents); [README](https://github.com/codeforcroatia/open-data/blob/master/README.md)) | Unlicense; 14 stars | Last push 2026-12-01. The only activity is an automated monthly "tjv csv snapshot" (2026-10-01, 11-01, 12-01) ([commits](https://api.github.com/repos/codeforcroatia/open-data/commits)) |
| Code for Croatia JKAN portal | data.codeforcroatia.org | JKAN data catalogue | MIT (code) | Returns 200, but login depends on a Heroku gatekeeper. Repo last pushed 2024-05-13 ([GitHub](https://api.github.com/repos/codeforcroatia/jkan)) |
| `vblazenka/awesome-croatia` | github.com/vblazenka/awesome-croatia | "Things that show the awesome side of Croatia": videos, articles, meetups, workshops. No datasets | No licence; 37 stars | Last push 2026-04-02. GitHub Pages URL returns 404 ([GitHub API](https://api.github.com/repos/vblazenka/awesome-croatia)) |
| Look-alikes | `bluebluuiza/croatia` (2026 copy, 0 stars); `favicode/awesome-croatia` (last push 2019); `awelist/awesome-croatia-travel` (travel only, 2026-12-07, 1 star); `thak123/awesome-sentiment-croatian` (last push 2023) | — | — | Small or stale ([GitHub search](https://api.github.com/search/repositories?q=awesome+croatia)) |
| GitHub topics `croatia` / `croatian` | github.com/topics/croatia | Uncurated mix: Home Assistant integrations, transit apps and similar. `croatian` has about 31 repos ([topic](https://www.Github.com/topics/croatian)) | — | Live |
| ACL Wiki "Resources for Croatian" | aclweb.org/aclwiki/Resources_for_Croatian | Corpora, tools, institutions (e.g. IHJJ) ([ACL Wiki](https://www.aclweb.org/aclwiki/Resources_for_Croatian)) | — | Live |
| CLARIN.SI K-centre FAQ for Croatian | clarin.si/info/k-centre/faq4croatian/ | The most complete Croatian language-resource list. It names CLARIN.SI as "the main point for archiving and downloading Croatian language resources" ([FAQ](https://www.clarin.si/info/k-centre/faq4croatian/)) | — | Live |
| FFZG "računalni resursi"; LangNet (Uni Rijeka) | ffzg.unizg.hr/zzl/racunalni_resursi_e.html; langnet.uniri.hr/resources.html | NLP resource pages ([FFZG](https://www.ffzg.unizg.hr/zzl/racunalni_resursi_e.html); [LangNet](https://langnet.uniri.hr/resources.html)) | — | Live |
| re3data (country HRV) | re3data.org | Only **5** repositories: FULIR Data, CROSSDA (Croatian Social Science Data Archive), DABAR, PMF repository, MatDat.com ([re3data API](https://www.re3data.org/api/beta/repositories?countries[]=HRV)) | — | Live; badly under-registered |
| Sherpa/OpenDOAR "Croatia" | v2.sherpa.ac.uk/view/repository_by_country/Croatia.html | A search snippet showed "Number of items: 182" (unverified, 403). A 2025 LIBER Quarterly study gives Dabar as 182 repositories and 249,000+ objects ([Sherpa](https://v2.sherpa.ac.uk/view/repository_by_country/Croatia.html); [LIBER feed](https://tagteam.harvard.edu/hub_feeds/119/feed_items/15947012/about)) | — | Blocks bots |
| data.europa.eu country material | data.europa.eu | 2025 Open Data Maturity factsheet, "country insights" page (403), news piece "Open data portals across Europe: Croatia promotes transparency and innovation", older EDP list of Croatian open-data apps ([factsheet](https://data.europa.eu/sites/default/files/2025-12/2025_odm_factsheet_croatia.pdf); [news](https://data.europa.eu/en/news-events/news/open-data-portals-across-europe-croatia-promotes-transparency-and-innovation); [apps](https://www.europeandataportal.eu/en/news/croatian-open-data-based-applications)) | — | Live |
| MDC "Online zbirke" | mdc.hr/hr/muzeji/digitalna-muzejska-bastina/online-zbirke/ | Directory of **56** museum online collections ([MDC](https://mdc.hr/hr/muzeji/digitalna-muzejska-bastina/online-zbirke/)) | General CC BY-NC-ND note on reproductions | Live |
| NSK list of digital collections | virtualna.nsk.hr/stari/digitalne-zbirke/ | Library digital collections across Croatia, including small public-library projects ([NSK list](http://virtualna.nsk.hr/stari/digitalne-zbirke/)) | — | Live (old page) |
| Interoperable Europe / OSOR Croatia 2025 report | interoperable-europe.ec.europa.eu | Croatian open-source ecosystem: Code for Croatia, OpenCode.HR (SRCE's code-sharing platform) ([report](https://interoperable-europe.ec.europa.eu/sites/default/files/inline-files/Croatia%202025%20-%20Country%20Intelligence%20Report_1.pdf); [OpenCode.HR](https://www.srce.unizg.hr/en/opencodehr)) | — | Live |
| ExYuGenealogy links page | exyugenealogy.net/linkovi/ | Genealogy research-tool links ([links](https://exyugenealogy.net/linkovi/)) | — | Rate-limited (429), alive |
| HPS "Planinarski webovi" | hps.hr/info/poveznice/ | Hiking-related sites ([HPS](https://www.hps.hr/info/poveznice/)) | — | Live |
| Topothek index | topothek.at/en/ | Index and map of all Topoteka instances, including the Croatian ones ([topothek.at](https://www.topothek.at/en/)) | — | Live |

The pattern matters. The registry gap is large: re3data lists 5 Croatian repositories while Dabar alone runs about 180–190. The NLP lists are good but say nothing of archives. The civic lists stopped being curated around 2020–2022. A cross-domain list could also feed corrections back to re3data. No Global Open Data Index entry was checked; the Index has been inactive since about 2016/17. No OKF Croatia chapter, Wikidata list of Croatian digital libraries or library LibGuide was found. www.crodata.hr did not respond.

## Government data runs through one hub and two city portals

### National portal and harvesters

**data.gov.hr is the single most important entry point**, though its breadth outruns its machine-readability. On 19 Dec 2026 the CKAN `status_show` call reported **CKAN 2.9.9**, locale `hr`, with extensions harvest, ckan_harvester, dcat, dcat_json_interface, dcat_rdf_harvester, csw_harvester, spatial_metadata, spatial_query, datastore, xloader, geo_view and comments. The API base is `https://data.gov.hr/ckan/api/3/action/` ([status_show](https://data.gov.hr/ckan/api/3/action/status_show)). Datasets that day numbered **3,982**, and the newest updates were "Registar zaklada RH", "Evidencija pravnih osoba Katoličke Crkve u RH" and "Službene granične crte" ([package_search](https://data.gov.hr/ckan/api/3/action/package_search?rows=0)).

Formats by dataset count: XLSX 1,022, **PDF 960**, CSV 824, HTML 556, XLS 478, DOCX 230, JSON 191, XML 181, GeoJSON 108, SHP 102, WMS 87, KML 79, WFS 57 ([format facets](https://data.gov.hr/ckan/api/3/action/package_search?rows=0&facet.field=%5B%22res_format%22%5D)). Licences: Otvorena dozvola 3,110; CC BY 4.0 312; Public Domain 25; Other (Open) 18; not specified 9; CC BY-SA 4.0 5; Other (Not Open) 1; ODC-By 1 ([licence facets](https://data.gov.hr/ckan/api/3/action/package_search?rows=0&facet.field=%5B%22license_id%22%5D)). The licence text is at data.gov.hr/otvorena-dozvola, with an English version at /open-licence-republic-croatia. A query on `hvd_category:*` returns **88 high-value datasets** ([API](https://data.gov.hr/ckan/api/3/action/package_search?rows=0&fq=hvd_category:*)).

In 2025 the portal got better search and categorisation, usage visualisations, DCAT-AP 2.0 and an HVD section under Regulation (EU) 2023/138. MPUDT added court statistics and public-sector employment data ([ODM 2025 factsheet](https://data.europa.eu/sites/default/files/2025-12/2025_odm_factsheet_croatia.pdf)). The portal dates from 2015 and is run by the digital-transformation ministry, formerly SDURDD and now MPUDT. The open-data policy is dated May 2025 ([MPUDT policy PDF](https://mpudt.gov.hr/UserDocsImages/dokumenti/Portal%20otvorenih%20podataka,%20svibanj%202025/Politika%20otvorenih%20podataka%20svibanj%202025.pdf)).

Two caveats apply. Hundreds of datasets show `metadata_modified` dated 15–17 April 2026, which looks like a bulk re-index rather than real refreshes. Many municipal "datasets" are simply links to PDF budgets on the municipality's own site, for example `https-www-opcina-tompojevci-hr-transparentnost-rada-proracun`.

Publishers by dataset count ([organisation facet](https://data.gov.hr/ckan/api/3/action/package_search?rows=0&facet.field=%5B%22organization%22%5D&facet.limit=400)):

| Group | Publishers (dataset count) |
|---|---|
| Largest overall | Grad Zagreb 210, Grad Rijeka 181, MUP 114, DZS 105, Državna geodetska uprava 87, Grad Rovinj 74 |
| State bodies | Ministarstvo zaštite okoliša i energetike 61 (NEAKTIVAN), Ministarstvo poljoprivrede 52, Državni inspektorat 42, MPUDT 41, HAOP 36 (NEAKTIVAN), HANFA 23, Carinska uprava 22, HNB 20, DSV 20, Porezna uprava 19, NSK 13, HZZO 11, Ministarstvo financija 10, Hrvatske vode 10, DKOM 9, DIP 7, Povjerenik za informiranje 6, HZZ 4, HERA 4, FINA 4, HZMO 3, DHMZ 3, Sukob interesa 2, HŽPP 1, HZJZ 1, HTZ 1 |
| Counties | Međimurska 40, Primorsko-goranska 37, Bjelovarsko-bilogorska 37, Koprivničko-križevačka 33, Brodsko-posavska 19, Osječko-baranjska 14, Zagrebačka 10, Varaždinska 8, Sisačko-moslavačka 8, Krapinsko-zagorska 7, Dubrovačko-neretvanska 7, Vukovarsko-srijemska 6, Ličko-senjska 5, Požeško-slavonska 4, Istarska 3, Karlovačka 1. Not present as publishers: Splitsko-dalmatinska, Zadarska, Šibensko-kninska, Virovitičko-podravska |
| Cities and towns | Ivanec 57, Ljubešćica 34, Slatina 34, Osijek 31, Šibenik 23, Karlovac 20, Pula 15, Varaždin 14, Dubrovnik 9, Koprivnica 9, Split 3. Zadar is absent. Several hundred općine and courts publish a few datasets each |
| Orphaned ("NEAKTIVAN") | MZOE 61, HAOP 36, MGIPU Zavod za prostorni razvoj 20, SDURDD 10, former Uredi državne uprave and others. The datasets remain but are no longer maintained |

**data.europa.eu** returns **4,591 Croatian datasets**, 89 of them flagged HVD. By source catalogue: "Portal otvorenih podataka Hrvatska" 3,977, "NIPP Geoportal Hrvatska" 409, "DATA – Grad Zagreb" 204, "National Single Information Point Croatia" 1 ([hub search API](https://data.europa.eu/api/hub/search/search?filter=dataset&limit=0&facets=%7B%22country%22%3A%5B%22hr%22%5D%7D)). That makes it the best single machine-readable entry point to Croatian official data.

### City and county portals

The 2020 claim that Varaždin and Koprivnica ran their own portals no longer holds ([Pristupinfo 2020 PDF](https://pristupinfo.hr/wp-content/uploads/2020/10/otvoreni-podaci-za-mlade.pdf)). **Only Zagreb and Rijeka operate live CKAN instances.**

| Portal | URL | Holds | Formats / API | Licence | Coverage | Status Dec 2026 |
|---|---|---|---|---|---|---|
| data.zagreb.hr | https://data.zagreb.hr | **204 datasets**, all by Grad Zagreb. Examples: dimnjačarske koncesije, registar službenih vozila gradske uprave, geoportal kvaliteta zraka, registar sportskih djelatnosti, "Bajs Zagreb" bike-share (updated 2026-12-19) ([API](https://data.zagreb.hr/api/3/action/package_search?rows=1)) | CKAN API `/api/3/action/`; CSV 163, XLSX 112, GeoJSON 111, SHP 101, KML 79, GDB/FGDB | 202 under Otvorena dozvola | City of Zagreb (45.813, 15.978) | Live, updated daily |
| GeoPortal Zagreb (ZIPP) | https://geoportal.zagreb.hr | City geoportal, see the geodata section | WMS | Varies | Zagreb | Live |
| iTransparentnost | https://transparentnost.zagreb.hr | City budget-spending transparency | Web | — | Zagreb | Live |
| data.rijeka.hr | https://data.rijeka.hr | **184 datasets**. Publishers: Grad Rijeka 128, KD Vodovod i kanalizacija 10, Energo 10, KD Čistoća 9, Gradsko kazalište lutaka 8, KD Autotrolej 6, Poslovni sustavi 5, Muzej Grada Rijeke 3, HNK Ivana pl. Zajca 2, KD Kozala 2 ([API](https://data.rijeka.hr/api/3/action/package_search?rows=1)) | CKAN 2.9.2; XLS 132, CSV 81, PDF 41 | All CC BY | Rijeka (45.327, 14.442) | Live, last update 2026-12-11. 181 Rijeka datasets also appear on data.gov.hr, with heavy overlap |
| Osijek "Otvoreni podaci" | https://www.osijek.hr/otvoreni-podaci/ | A page linking to the Otvorena dozvola; 31 datasets on data.gov.hr ([Osijek](https://www.osijek.hr/otvoreni-podaci/)) | — | OD | Osijek (45.554, 18.695) | Live. data.osijek.hr and data.gradosijek.hr have no DNS |
| Virovitica "Otvoreni podaci" | https://www.virovitica.hr/otvoreni-podaci | City open-data page, published 2022-03-30, modified 2026-04-16 ([Virovitica](https://www.virovitica.hr/otvoreni-podaci)) | — | — | Virovitica | Live |
| GIS Grada Varaždina | https://gis.varazdin.hr | City GIS; 14 datasets on data.gov.hr ([gis.varazdin.hr](https://gis.varazdin.hr)) | Web GIS | — | Varaždin | Live. data.varazdin.hr has no DNS; /otvoreni-podaci returns 404 |
| Koprivnica | — | 9 datasets on data.gov.hr | — | — | Koprivnica | Former own portal gone: /otvoreni-podaci 404; data./opendata. have no DNS |
| Split, Pula, Zadar, Karlovac, Dubrovnik, Šibenik | — | Datasets on data.gov.hr only: Šibenik 23, Karlovac 20, Pula 15, Dubrovnik 9, Split 3, Zadar none | — | — | — | No standalone portal. split.hr/otvoreni-podaci redirects to the homepage. The Pula, Zadar and Karlovac pages return 404. Dubrovnik's page returns 200 but reads "Stranica nije pronađena" |
| proracun.hr | https://proracun.hr | Search portal for local-government budgets (proračuni JLS), e.g. `proracuni.php?kid=173` for Martinska Ves ([proracun.hr](https://proracun.hr)) | Web | — | All JLS | Live |

The ODM 2025 factsheet says a "majority" of local and regional bodies run open-data initiatives ([ODM 2025](https://data.europa.eu/sites/default/files/2025-12/2025_odm_factsheet_croatia.pdf)). In practice most of that activity is uploads to the national hub.

### Legal framework and maturity

Open data rests on the **Zakon o pravu na pristup informacijama (ZPPI)**, NN 25/13, 85/15 and 69/22. The 2022 amendment was adopted 10 June, published 17 June and in force from 25 June 2022. It transposed Directive (EU) 2019/1024, added a legal definition of open data and made the Information Commissioner's decisions binding ([NN 69/2022](https://narodne-novine.nn.hr/clanci/sluzbeni/2022_06_69_1025.html); [consolidated text](https://sudovi.hr/sites/default/files/dokumenti/2023-12/ZPPI-2022-procisceni-tekst_0.pdf); [zakon.hr](https://www.zakon.hr/z/126/zakon-o-pravu-na-pristup-informacijama)). The Povjerenik za informiranje oversees it and reports annually to the Sabor ([pristupinfo.hr](https://pristupinfo.hr); [2022 report](https://www.sabor.hr/sites/default/files/uploads/sabor/2023-04-03/151105/IZVJ_PROVEDBA_ZPPI_2022.pdf)).

Croatia lags the EU on maturity. ODM 2024 scored it **68% overall against an EU27 average of 83%** (policy 87%, portal 71%, impact 49%, quality 67%) ([2024 factsheet](https://data.europa.eu/sites/default/files/country-factsheet_croatia_2024.pdf)). In 2025 the overall score fell 8 pp, because "created impact" dropped 14 pp after Croatia reported having no up-to-date social-impact information. Croatia and Sweden were the only countries whose impact scores fell. The factsheet also records no action plan and no process for monitoring reuse ([ODM 2025](https://data.europa.eu/hr/open-data-maturity/2025?page=0%2C0%2C1)). A 2025 score near 60% is an inference: the exact figure sits in a chart image that could not be extracted. A multisectoral "Koordinacija za provedbu politike otvorenih podataka" was set up in 2025 ([datos.gob.es](https://datos.gob.es/en/etiquetas/dataeuropaeu-0)).

## Registries and APIs: strong on companies and money, weak on people

The best machine-readable state sources are four: the court-register API, the HNB exchange-rate API, DZS PX-Web and the MPUDT registers. Several of the most-requested registers are deliberately search-only or closed.

### Business, legal entities and public bodies

| Resource | URL | Holds | Formats / API | Access | Coverage | Status |
|---|---|---|---|---|---|---|
| **Sudski registar public API** | https://sudreg-data.gov.hr | Court register of companies. OpenAPI "Sudski registar api – javni" **v3.0.4, 39 paths**, including `/subjekti`, `/detalji_subjekta`, `/tvrtke`, `/sjedista`, `/email_adrese`, `/pravni_oblici`, `/pretezite_djelatnosti`, `/predmeti_poslovanja`, `/temeljni_kapitali`, `/podruznice`, `/statusni_postupci`, `/objave_priopcenja`, **`/gfi`** (annual financial statement filings), `/promjene` (change feed), `/snapshots`, `/counts`, and code lists `/sudovi`, `/nacionalna_klasifikacija_djelatnosti`, `/bris_registri`, `/valute` ([OpenAPI](https://sudreg-data.gov.hr/api/javni/dokumentacija/open_api)) | REST JSON; OAuth2 client credentials (token URL `/api/oauth/token`); test environment sudreg-data-test.gov.hr; developer guide PDF "upute-za-razvojne-inzenjere-v3.0.0.pdf" ([sudreg_ex README](https://readme.hex.pm/sudreg_ex/0.1.0)) | Free registration with e-mail verification | All of Croatia | Live. The root redirects to an Oracle APEX app. Third-party clients exist: an Apify actor ([Apify](https://apify.com/studio-amba/sudreg-scraper.md)), commercial resellers such as Topograph ([infoproff](https://www.infoproff.com/en/open-data/croatia/170/business-register-in-croatia)), and the provjera-hr MCP server |
| Sudski registar search (human) | https://sudreg.pravosudje.hr/ords/r/esudreg/public/1?clear=APP | Same register, interactive. Uses OIB as identifier ([e-Justice](https://e-justice.europa.eu/topics/registers-business-insolvency-land/business-registers-eu-countries/hr_en); [org-id HR-OIB](https://org-id.guide/list/HR-OIB); [HR-MBS](https://org-id.guide/list/HR-MBS)) | HTML | Free | All HR | Live |
| Obrtni registar search | https://pretrazivac-obrta.gov.hr | Craft and trade register ([site](https://pretrazivac-obrta.gov.hr)) | Search only, no bulk | Free | All HR | WAF blocks scripts ("Request Rejected"). Only Sisačko-moslavačka ž. lists an HTML link on data.gov.hr |
| FINA RGFI public annual accounts | https://rgfi.fina.hr/JavnaObjava-web/ | Published financial statements ([RGFI](https://rgfi.fina.hr/JavnaObjava-web/)) | Web | Free registration and login; not open bulk | All HR | Live behind login; root returns 404. Metadata is also exposed via sudreg `/gfi` |
| FINA concessions | data.gov.hr | "Informacije o ugovorenim koncesijama" (CSV), among FINA's 4 datasets ([search](https://data.gov.hr/ckan/api/3/action/package_search?q=koncesij)) | CSV | OD | All HR | Live; the closest thing to an open concessions register |
| Registar udruga RH / Registar stranih udruga | https://data.gov.hr/ckan/dataset/registar-udruga | Associations register and foreign associations ([dataset](https://data.gov.hr/ckan/dataset/registar-udruga)) | CSV/JSON/XML/HTML | OD | All HR | Live, updated 2026-12-18. The interactive registri.uprava.hr did not resolve |
| Registar zaklada / stranih zaklada | data.gov.hr | Foundations ([search](https://data.gov.hr/ckan/api/3/action/package_search?q=zaklada)) | CSV/JSON/XML/HTML | OD | All HR | Live, updated 2026-12-19 |
| Evidencija pravnih osoba Katoličke Crkve u RH | data.gov.hr | Catholic Church legal entities ([sorted search](https://data.gov.hr/ckan/api/3/action/package_search?rows=3&sort=metadata_modified%20desc)) | — | OD | All HR | Updated 2026-12-19 |
| Registar neprofitnih organizacija (MFIN) | MFIN pages | Non-profit register, public by law; printout serves as proof of registration; CSV per DZS ([gov.hr](https://gov.hr/hr/racunovodstvo-udruga/590?lang=hr); [Pravilnik NN 31/2015](https://narodne-novine.nn.hr/clanci/sluzbeni/2015_03_31_626.html)) | CSV (per DZS) | Public | All HR | Old app banovac.mfin.hr/rnoprt/ has no DNS. Related: "Registar proračunskih i izvanproračunskih korisnika" (HTML/XLSX, 2026-07-27) ([search](https://data.gov.hr/ckan/api/3/action/package_search?q=neprofitnih%20organizacija)) |
| Registar stvarnih vlasnika (FINA) | https://www.fina.hr/javne-usluge-za-poslovne-subjekte/registri/registar-stvarnih-vlasnika | Beneficial ownership ([FINA](https://www.fina.hr/javne-usluge-za-poslovne-subjekte/registri/registar-stvarnih-vlasnika)) | — | **Not public** after CJEU C-37/20 & C-601/20 (22 Nov 2022). EU BORIS "currently cannot provide public access" ([CJEU](https://curia.europa.eu/jcms/upload/docs/application/pdf/2022-11/cp220188hr.pdf); [e-Justice](https://webgate.ec.europa.eu/e-justice/38576/HR/beneficial_ownership_registers__search_for_beneficial_ownership_information)) | All HR | Info page live; rsv.fina.hr has no DNS |
| Središnji registar državne imovine | data.gov.hr | 4 datasets: nekretnine, pokretnine, prava, financijska imovina ([search](https://data.gov.hr/ckan/api/3/action/package_search?q=registar%20dr%C5%BEavne%20imovine)) | CSV/JSON/PDF plus "api" resource | OD | All HR | Updated Oct 2026. imovina.gov.hr redirects to mpgi.gov.hr |
| Popis javnopravnih tijela / TJV | data.gov.hr; https://tjv.pristupinfo.hr | Register of public-law bodies, API "Dohvat javnopravnog tijela na temelju oznake" ([dataset](https://data.gov.hr/ckan/en/dataset/popis-javnopravnih-tijela/resource/1f2c5ddd-c764-4017-8dfc-c889fd7968de); [TJV](https://tjv.pristupinfo.hr)) | API, CSV | OD | All HR | Live. Snapshotted monthly to GitHub by Code for Croatia |
| Interoperability catalogue / GSB | https://ssi.gov.hr/en/interoperability/ | Registries and services on the Government Service Bus ([ssi.gov.hr](https://ssi.gov.hr/en/interoperability/)) | — | Public bodies only | — | Live |
| RegZap (public-sector employees) | — | Register not published; only aggregate employment statistics (ODM 2025) ([search](https://data.gov.hr/ckan/api/3/action/package_search?q=registar%20zaposlenih)) | — | Closed | — | rszp.gov.hr has no DNS |
| OIB lookup | — | No open public lookup found | — | — | — | Gap |

### Procurement, elections, integrity, budget, courts

| Resource | URL | Holds | Formats / API | Access | Status |
|---|---|---|---|---|---|
| EOJN RH (e-Oglasnik javne nabave) | https://eojn.hr | Public procurement notices; documentation links point to an Azure DevOps repository ([eojn.hr](https://eojn.hr)) | Web; no open-data/API link found | Free | Live (new platform); old eojn.nn.hr has no DNS. "Javna nabava" gives 85 data.gov.hr hits, mostly municipal procurement plans ([search](https://data.gov.hr/ckan/api/3/action/package_search?q=javna%20nabava)) |
| DKOM | data.gov.hr | Procurement review body, 9 datasets | — | OD | Live |
| javna-nabava.info | — | Non-government procurement aggregator | — | — | **Dead**: suspended-hosting page |
| DIP election archive | https://www.izbori.hr/arhiva-izbora/ | All elections; 7 datasets on data.gov.hr (presidential CSV/ZIP, parliamentary ZIP, local ZIP, minority councils, by-elections e.g. Pazin CSV) ([archive](https://www.izbori.hr/arhiva-izbora/); [search](https://data.gov.hr/ckan/api/3/action/package_search?q=izbori%20rezultati)) | CSV, ZIP | OD | Live |
| Povjerenstvo za sukob interesa | https://www.sukobinteresa.hr | Conflict-of-interest commission, 2 datasets. Officials' asset declarations have been removed from and restored to the web over time; rules in Pravilnik NN 8/2022 ([Dnevnik.hr](https://dnevnik.hr/vijesti/hrvatska/zbog-objave-imovinskih-karica-sdp-ide-u-izmjene-zakona---383837.html); [Pravilnik](https://www.zakon.hr/c/podzakonski-propis/51196/nn-8-2022-%2819.1.2022.%29%2C-pravilnik-o-imovinskoj-kartici-obveznika-zakona-o-sprje%C4%8Davanju-sukoba-interesa)) | HTML | Public status unconfirmed | 403 to plain curl; loads with a browser User-Agent |
| Imovinske kartice sudaca (DSV) | imovinske-kartice.pravosudje.hr/javno | Judges' asset declarations ([search](https://data.gov.hr/ckan/api/3/action/package_search?q=imovinske%20kartice)) | HTML | Public | Listed |
| State budget (MFIN) | https://mfin.gov.hr | 10 MFIN datasets. "Proračun" gives 437 hits, mostly local budgets as PDF/DOCX/XLSX ([search](https://data.gov.hr/ckan/api/3/action/package_search?q=prora%C4%8Dun)) | PDF/XLSX | OD | Live. Guessed subdomains otvoreni.proracun.zagreb.hr, proracun.rijeka.hr and otvoreni.proracun.split.hr did not resolve (possibly wrong guesses) |
| Porezna uprava | https://www.porezna-uprava.hr | 19 datasets. The tax-debtor list ("porezni dužnici") is published on the PU site only, not as open data | — | — | Live |
| e-Oglasna ploča sudova; e-Predmet | https://e-oglasna.pravosudje.hr; https://e-predmet.pravosudje.hr | Court notices and case tracking. "Podaci s e-Oglasne ploče" has an MPUDT open-data description ([PDF](https://mpudt.gov.hr/UserDocsImages/dokumenti/Otvoreni%20podaci/Podaci%20s%20e-Oglasne%20ploce.pdf)) | Web | Free | Live |
| e-Savjetovanja | https://esavjetovanja.gov.hr | Public consultations on draft laws | Web; export features unverified | Free | Live |
| OSS Uređena zemlja | https://oss.uredjenazemlja.hr | Land-registry and cadastre lookup (bulk cadastre is in the geodata section) | Web | Free | Live |

### Statistics, finance and social data

| Resource | URL | Holds | Formats / API | Access | Status |
|---|---|---|---|---|---|
| **DZS PX-Web** | https://web.dzs.hr/PxWeb/pxweb/hr/ | **21 PC-Axis databases**: Cijene, Energija, Građevinarstvo, Industrija, BDP i nacionalni računi, Naselja i stanovništvo RH, Okoliš, Osobna potrošnja i siromaštvo, Poljoprivreda/lov/šumarstvo/ribarstvo, Popis poljoprivrede 2003, Popis poljoprivrede 2020, Pravosuđe, Robna razmjena s inozemstvom, Stanovništvo, Strukturne poslovne statistike, Subnacionalne statistike, Transport i komunikacije, Trgovina na malo, Tržište rada, Turizam, Znanost/tehnologija/informacijsko društvo ([PX-Web](https://web.dzs.hr/PxWeb/pxweb/hr/)) | PX-Web (PC-Axis, API) | Free | Live |
| DZS main site and datasets | https://podaci.dzs.hr | 105 datasets on data.gov.hr, e.g. "Statistika u nizu" and Census 2021 XLSX (54 hits) ([search](https://data.gov.hr/ckan/api/3/action/package_search?q=popis%20stanovni%C5%A1tva%202021)) | XLSX | OD | Live; data.dzs.hr has no DNS |
| DZS public-use microdata | https://podaci.dzs.hr/en/pages/dzs/public-microdata/ | Census 2011, Tourist Activity 2016, Adult Education Survey 2016. Meant for teaching and code development; no licence stated ([DZS](https://podaci.dzs.hr/en/pages/dzs/public-microdata/)) | Files | Free registration | Live |
| DZS confidential microdata | https://dzs.gov.hr/data-for-scientific-purposes/768 | Research access under NN 137/2013: contract, confidentiality statements, costs paid by requester; secure room, remote access or encoded media ([DZS](https://dzs.gov.hr/data-for-scientific-purposes/768); [conditions](https://dzs.gov.hr/UserDocsImages/dokumenti%20EN/Legals/Conditions%20and%20Terms%20of%20Access%20and%20Use%20of%20Confidential%20Statistical%20Data%20for%20Scientific%20Purposes.pdf)) | — | Restricted | Live |
| **HNB exchange-rate API** | https://api.hnb.hr | Daily tečajnica, rates per EUR. A sample call returned list no. 249 for 2026-12-21, USD middle rate 1.070400 ([sample](https://api.hnb.hr/tecajn-eur/v3?valuta=USD)) | JSON, no key | Open | Live |
| HNB statistics | https://www.hnb.hr/statistika/statisticki-podaci | Monetary and financial statistics; 20 datasets on data.gov.hr | XLSX | Open | Live |
| HANFA | data.gov.hr | Financial-services regulator, 23 datasets | — | OD | Live |
| HZZ Statistika On-Line | https://statistika.hzz.hr | Unemployment statistics; 4 datasets | Web | Free | Live |
| HZMO statistics | https://www.mirovinsko.hr/hr/statistika/538 | Pension statistics; 3 datasets. REGOS (register of insured persons) has 7 | Web/XLS | Free | Live |
| HZZO drug lists | https://www.hzzo.hr/zdravstvena-zastita/objavljene-liste-lijekova | Reimbursed medicine lists; 11 datasets | XLS/PDF | Free | Live |
| HALMED | data.gov.hr | 10 datasets: medicine database, maximum prices, shortages, revoked authorisations ([search](https://data.gov.hr/ckan/api/3/action/package_search?q=lijekovi)) | — | OD | Live |
| CVH (vehicle centre) | data.gov.hr | 8 datasets: vehicle age, new vs used M1 registrations ([search](https://data.gov.hr/ckan/api/3/action/package_search?q=vozila)) | CSV/ZIP | OD | Live |
| MUP | data.gov.hr | 114 datasets, including road-safety bulletins: 2021 as XLSX, 2019–2020 as PDF ([search](https://data.gov.hr/ckan/api/3/action/package_search?q=prometne%20nesre%C4%87e)) | XLSX/PDF | OD | Live |
| HZJZ statistics | https://www.hzjz.hr/statisticki-podaci/ | Health yearbooks; only 1 dataset on data.gov.hr | PDF/XLS | Free | Live |

### Environment, transport and energy

| Resource | URL | Holds | Formats / API | Licence/access | Coverage | Status |
|---|---|---|---|---|---|---|
| Kvaliteta zraka (ISZZ) | https://iszz.azo.hr/iskzl/ | Air-quality measurements. INSPIRE WMS/WFS versions are on data.gov.hr; Zagreb publishes "Geoportal Kvaliteta zraka" (CSV/GeoJSON/KML/SHP); Rijeka publishes its stations ([search](https://data.gov.hr/ckan/api/3/action/package_search?q=kvaliteta%20zraka)) | Web; /iskzl/api/ returns 404 | Free | All HR | Live |
| ENVI portal okoliša | https://envi-portal.azo.hr (also envi.azo.hr) | National environment and nature information portal | Web | Free | All HR | Live |
| HAOP | https://www.haop.hr/hr | Former environment agency, 36 orphaned datasets. Includes "Kvaliteta goriva na benzinskim postajama" (HTML/XLS/XML) | — | OD | All HR | Live (agency merged into the ministry) |
| **DHMZ current weather XML** | https://vrijeme.hr/hrvatska_n.xml | Hourly station observations. A sample showed 19.12.2026, 10h, station RC Bilogora with lat/lon, temperature, humidity and pressure ([XML](https://vrijeme.hr/hrvatska_n.xml)) | XML | Free | All HR stations (geolocated) | Live, hourly. Also [meteo.hr](https://meteo.hr), hydrology at [hidro.dhz.hr](https://hidro.dhz.hr), 3 datasets |
| Hrvatske vode | https://www.voda.hr/hr | Water management; 10 datasets (WMS in the geodata section) | — | OD | All HR | Live; guessed "vodni registar" path returned 404 |
| promet-info.hr (NAP) | https://www.promet-info.hr/en | "NPT – Croatian National Access Point" for transport data under the ITS Directive | Various | — | All HR | Live |
| HAK stanje na cestama | https://www.hak.hr/info/stanje-na-cestama/ | Road conditions | HTML only | Free | All HR | Live |
| **HŽPP GTFS** | https://www.hzpp.hr/GTFS_files.zip | National rail plus replacement buses. Mobility Database mdb-3043 lists 140 routes; April 2026 validation found 0 errors and 3 warnings ([MDB](https://mobilitydatabase.org/feeds/gtfs/mdb-3043)) | GTFS zip | OD (data.gov.hr "Vozni red HŽ Putničkog Prijevoza u GTFS obliku") | All HR rail | Live. gtfs.hzpp.hr has no DNS |
| **ZET GTFS** | https://www.zet.hr/odredbe/datoteke-u-gtfs-formatu/669 | Zagreb trams and buses ("Datoteke u GTFS formatu"); GTFS-RT is used by community apps | GTFS (+RT) | OD | Zagreb | Live; the most-reused Croatian dataset on GitHub |
| Autotrolej GTFS | https://www.transit.land/feeds/f-u243-autotrolej | Rijeka buses; Autotrolej also has 6 datasets on data.rijeka.hr | GTFS | — | Rijeka | Last fetched by Transitland 2026-07-02 |
| Promet Split, GPP Osijek, Pulapromet, Liburnija Zadar, Libertas Dubrovnik | — | No GTFS found ([OSM Javni prijevoz](https://wiki.openstreetmap.org/wiki/Croatia/Javni_prijevoz)) | — | — | — | Gap |
| Other transport publishers | data.gov.hr | Hrvatske ceste 8, HKZP (air navigation) 10, Hrvatske autoceste 2, Lučka uprava Rijeka 2, Plovput 1, HŽ Infrastruktura 1, Ministarstvo mora/prometa 12 | — | OD | — | Live |
| Energy operators | https://www.hops.hr; https://www.hrote.hr; https://www.hep.hr/ods/; https://www.hera.hr/hr/html/index.html | HOPS (transmission), HROTE (market operator), HEP ODS (distribution), HERA (regulator, 4 datasets). Energetski institut Hrvoje Požar has 5 datasets | Web/XLS | Free | All HR | All live; data sits on operator sites, not portals |

## Geodata turned genuinely open in 2023–2024

### DGU: bulk national vectors under an open licence

The State Geodetic Administration now offers its data "bez ograničenja i za slobodnu uporabu uz Otvorenu dozvolu". The suggested attribution is "Sadrži informacije tijela javne vlasti u skladu s Otvorenom dozvolom". The legal basis is the Pravilnik NN 56/2023, amended by NN 106/25 ([DGU Otvoreni podaci](https://dgu.gov.hr/otvoreni-podaci/6596); [NN 56/2023](https://narodne-novine.nn.hr/clanci/sluzbeni/2023_05_56_970.html); [NN 106/2025](https://narodne-novine.nn.hr/clanci/sluzbeni/2025_07_106_1500.html)). Anything not offered as a service goes through a re-use request, and DGU "neće prilagođavati i obrađivati" data ([DGU: Kako doći do prostornih podataka](https://dgu.gov.hr/proizvodi-i-usluge/kako-doci-do-prostornih-podataka/6764)). Older Geoportal terms quoted on talk-hr in 2019 banned redistribution; they are superseded ([talk-hr 2019](https://lists.openstreetmap.org/pipermail/talk-hr/2019-June/002656.html)).

| Resource | URL | Holds | Formats / API | Licence / access | Status |
|---|---|---|---|---|---|
| **DGU INSPIRE ATOM master feed** | https://geoportal.dgu.hr/services/atom/xml | Adrese, Zgrade, Korištenje zemljišta, Pokrov zemljišta, Morske regije, Prometne mreže, Hidrografija, Visine, Sustavi geografskih mreža, Upravne jedinice. Sub-feeds /ad/, /au/, /bu-core2d/, /hy-p/, /el-cov/, /elu/, /lcv/, /sr/, /tn/, /gg/ ([feed](https://geoportal.dgu.hr/services/atom/xml)) | ATOM → zip/GML, ETRS89/LAEA (EPSG:3035). Files: INSPIRE_Addresses_(AD).zip, _Administrative_Units_(AU).zip, _Building_(BU-CORE2D).zip, _Elevation_Grid_Coverage_(EL-COV).gml, _Existing_Land_Use_(ELU).zip, _Land_Cover_Vector_(LCV).zip, _Hydro_Physical_Waters_(HY-P).zip, _Sea_Regions_(SR).zip, _{Air,Cable,Railway,Road,Water}_Transport_Network_(TN-x).zip, podjele_na_listove.zip. Recommended: reproject to HTRS96/TM (EPSG:3765) and convert to GPKG. INSPIRE WFS needs authorisation ([Jogun 2024](https://www.linkedin.com/pulse/besplatno-preuzimanje-slu%C5%BEbenih-podataka-dr%C5%BEavne-geodetske-jogun-mgtnf)) | **OPEN**, Otvorena dozvola, anonymous. Mirrored on data.gov.hr as "DGU usluga preuzimanja – ATOM INSPIRE" (2023) ([Adrese](https://data.gov.hr/ckan/en/dataset/adrese/resource/77377517-08dc-4ee8-81fa-0a07a3354c16); [Morske regije](https://data.gov.hr/ckan/en/dataset/morske-regije-inspire/resource/32d4f448-1c22-408a-b159-78295d6ad3eb)) | Live. The Adrese set is the authoritative national address points |
| **Digital cadastral plan (DKP) ATOM** | https://oss.uredjenazemlja.hr/oss/public/atom/atom_feed.xml | Whole cadastral plan per cadastral municipality, e.g. .../atom/ko-327891.zip | ATOM/zip | OPEN | Live |
| Cadastral parcels and buildings WFS | https://api.uredjenazemlja.hr/services/inspire/cp/wfs; .../inspire/bu/wfs | INSPIRE cadastral parcels, municipalities, buildings | WFS (GeoServer); GetCapabilities shows `Fees: NONE`, `AccessConstraints: NONE` | OPEN | Live |
| OSS public portal | https://oss.uredjenazemlja.hr/ | Free lookup of parcels and land-registry extracts; certified documents via e-Građani | Web | Free | Live |
| Infrastructure cadastre ATOM | https://ski.dgu.hr/inspire/atom/xml | Sustav katastra infrastrukture | ATOM | OPEN | Live |
| DGU anonymous WMS | https://geoportal.dgu.hr/wms | DOF (current orthophoto), HOK (Hrvatska osnovna karta 1:5000), TK25, sheet indexes listovi_dof/hok/tk25 ([GetCapabilities](https://geoportal.dgu.hr/wms?request=GetCapabilities&service=WMS)) | WMS | FREE-VIEW | Live |
| DGU topographic WMS | https://geoportal.dgu.hr/services/tk/wms | TK25, TK25_NOVI, TK100, TK200 and indexes ([GetCapabilities](https://geoportal.dgu.hr/services/tk/wms?request=GetCapabilities&service=WMS)) | WMS | FREE-VIEW; separate endpoints for registered and agreement users ([registered](https://data.gov.hr/ckan/en/dataset/7059bd97-69ef-4e74-af69-eb1f7aafc8c3/resource/8d5002c9-45f8-4ccd-9e2d-3cb4250ffdba); [TK WMS](https://data.gov.hr/ckan/en/dataset/3105cbd9-0009-4972-8c1e-84b27df39b97/resource/ea8adb1e-f5e6-4e81-a211-bed54a5b90ac)) | Live |
| DOF 2023 WMS | https://geoportal.dgu.hr/services/inspire/orthophoto_2023/wms | "Digitalni ortofoto 2023. – WMS za anonimne korisnike", layer OI.OrthoimageCoverage, 1:5000 ([data.gov.hr](https://data.gov.hr/ckan/en/dataset/9f31b656-bc34-48f0-ae98-3f22e77d3d49/resource/a2bdd601-d426-41b3-9566-2cd2dc856dd4)) | WMS | FREE-VIEW | Live |
| DOF 2019/20 and 2022 WMS | data.gov.hr; INSPIRE geoportal | Older orthophoto vintages ([DOF 2019/20](https://data.gov.hr/ckan/en/dataset/digitalni-ortofoto-2020-godina/resource/90dc982d-c96f-457f-91a7-8a6c8d24fd6e); [DOF 2022](https://inspire-geoportal.ec.europa.eu/srv/api/records/d4ffb43e-6713-459a-80f5-b04d44be6879)) | WMS | FREE-VIEW | Live |
| DOF 2019/20 full resolution | https://geoportal.dgu.hr/services/auth/inspire/orthophoto_2019_2020/wcs | Full-resolution orthophoto | WCS with authKey | Registered users only | Live. No anonymous bulk orthophoto exists. Whether WMS imagery may be traced (e.g. for OSM) is not stated |
| **National LiDAR, DMR, DMP** | Request via dgu.gov.hr/proizvodi-i-usluge/podnesite-zahtjev-91/91 → izdavanje.podataka@dgu.hr | "Multisenzorsko snimanje iz zraka", public since May 2024. Select sheets on the DOF2 1:2000 grid using podjele_na_listove.zip; delivered by link or in person at Gruška 20, Zagreb (bring a drive) ([mjestoivrijeme.hr](https://www.mjestoivrijeme.hr/napokon-javno-dostupan-lidar-snimak-rh); [spec PDF](https://dgu.gov.hr/UserDocsImages/dokumenti/Istaknute%20teme/Multisenzorno%20snimanje/LiDAR%20snimanje%20iz%20zraka.pdf); [ResearchGate](https://www.researchgate.net/publication/397497421_Analiza_visinskog_prikaza_terena_dobivenog_zracnim_snimanjem_LiDAR-om)) | .laz point clouds; DMR/DMP GeoTIFF tiles per cadastral municipality | **ON-REQUEST, free** | Active |
| DGU Katalog podataka | [PDF](https://dgu.gov.hr/UserDocsImages/dokumenti/Pristup%20informacijama/Zakoni%20i%20ostali%20propisi/Ostalo/Katalog%20podataka.pdf) | All DGU products and request routes | PDF | — | Live |
| **Registar geografskih imena** | https://rgi.dgu.hr/geoserver/wfshr/wfs | More than 120,000 names (2020), built from 1:300k–1:25k maps. WMS and INSPIRE ATOM (via transformiraj.nipp.hr) listed as high-value ([WFS INSPIRE](https://data.gov.hr/ckan/en/dataset/5df75aa3-38db-442d-b762-395cf6d958a7); [WMS](https://data.gov.hr/ckan/en/dataset/registar-geografskih-imena-wms); [ATOM](https://data.gov.hr/ckan/en/dataset/0b94482c-4e8e-4c36-aeb9-9855ccb9e00c/resource/6be5a867-f683-43e3-be30-00d553da7c44); [spec](https://dgu.gov.hr/UserDocsImages/dokumenti/Pristup%20informacijama/Zakoni%20i%20ostali%20propisi/Specifikacije/Specifikacija%20registra%20geografskih%20imena.pdf)) | WFS/WMS/ATOM | OPEN | Live; old viewer rgi.dgu.hr/rgiapp/ returns 404 |
| Minority-language place names | [NIPP PDF](https://www.nipp.hr/UserDocsImages/dokumenti/publikacije/Registar-geografska-imena-nacionalnih-manjina-RH.pdf) | Registar geografskih imena nacionalnih manjina RH. DGU also publishes naming recommendations ([PDF](https://dgu.gov.hr/UserDocsImages//dokumenti/Pristup%20informacijama/Zakoni%20i%20ostali%20propisi/Ostalo//Preporuke%20za%20standardizaciju%20geografskih%20imena%20u%20Republici%20Hrvatskoj%20-%20imenovanje%20naselja,%20ulica%20i%20trgova.pdf)) | PDF | Free | Live |

Two points were not verified: whether the open Upravne jedinice set includes settlement and census-district polygons, and whether the Registar prostornih jedinica (RPJ) is openly served. ZIS, the land-registry and cadastre back-end, has no public API documentation.

### NIPP: the index of every government spatial service

**registri.nipp.hr is the most complete register of Croatian government spatial services.** Each source has a printable record (`registri.nipp.hr/tcpdf/print/izvor_javno.php?id=N` or `/api/izvori/{id}/pdf/`, ids from 1 to more than 1,900) giving endpoint and access conditions. The other NIPP pieces are the GeoNetwork catalogue at https://geoportal.nipp.hr/, harmonised services on transformiraj.nipp.hr, and the info site https://www.nipp.hr. All are live, and 409 NIPP records are harvested into data.europa.eu. The EU INSPIRE Geoportal indexes all Croatian INSPIRE records ([example](https://inspire-geoportal.ec.europa.eu/srv/api/records/d024937e-ad3b-404b-82ed-c9878258666c)). On data.gov.hr, `q=wms` returns 105 datasets ([search](https://data.gov.hr/ckan/api/3/action/package_search?q=wms)).

### Thematic national geodata

| Resource | URL | Holds | Formats | Access | Status |
|---|---|---|---|---|---|
| **Bioportal WMS** | https://services.bioportal.hr/wms; viewer https://www.bioportal.hr/gis/ | "Zaštićena područja u RH; Ekološka mreža Natura 2000; Karta staništa RH". Layers include species sensitivity maps (birds, bats, large carnivores, for solar and wind), alpinism, attractions, cycling, detailed bathymetry 2023, "Baza prepreka RH 2026", biogeographic regions, illegal dumps in caves, reporting-system points 2014–2021. Protected-areas WFS has "Nema uvjeta za pristup i korištenje" ([NIPP 1657](https://registri.nipp.hr/tcpdf/print/izvor_javno.php?id=1657); [1658](https://registri.nipp.hr/api/izvori/1658/pdf/)) | WMS/WFS | FREE-VIEW/OPEN | Live |
| Natura 2000 WFS | data.gov.hr | 743 POVS polygons (species and habitats) and 38 POP (birds); boundaries per NN 80/19, 119/23, 87/25, 123/25 ([WFS](https://data.gov.hr/ckan/en/dataset/6de3abd0-44ae-4def-bc2f-d765c67d0fa7); [resources](https://data.gov.hr/ckan/en/dataset/ekoloka-mrea-natura-2000-republike-hrvatske-inspire/resource/f7e65c49-9cf8-47b6-a3f8-c4a4b5bf8938)) | WFS (INSPIRE) | OPEN | Live |
| Protected areas WFS | data.gov.hr ([1](https://data.gov.hr/ckan/en/dataset/5d2a6231-765d-49ca-84b1-9c945d17195e); [2](https://data.gov.hr/ckan/en/dataset/e42c2038-b7b8-4229-9118-f907a3c515a6)) | Protected areas | WFS | OPEN | Live |
| **Hrvatske vode WMS** | https://servisi.voda.hr/wms; WMTS servisi.voda.hr/gwc/service/wmts; servisi.voda.hr/poplave_rizici/wms; older poplave_opasnosti/wms (2015, Shapefile listed); viewer https://voda.giscloud.com/ | "Prostorne usluge Hrvatskih voda": areas of potentially significant flood risk (PPZRP), flood hazard for low/medium/high probability (2019 rasters, three scenarios), flood risk maps 2019, land use in flood zones, drinking-water abstraction areas, groundwater bodies. Scale 1:25,000 ([NIPP 170](https://registri.nipp.hr/tcpdf/print/izvor_javno.php?id=170); [936](https://registri.nipp.hr/tcpdf/print/izvor_javno.php?id=936); [data.gov.hr](https://dev-data.gov.hr/ckan/en/dataset/karte-opasnosti-od-poplava)) | WMS/WMTS | FREE-VIEW | Live |
| **ISPU spatial plans** | https://ispu.mgipu.hr/ | All adopted spatial plans: state, county, local (PPUO/G, GUP, UPU). WMS per county and Zagreb from gis1–gis4.mgipu.hr in EPSG:3765, not INSPIRE-conformant. Separate data.gov.hr entries for state level and for Istarska, Splitsko-dalmatinska, Ličko-senjska, Sisačko-moslavačka, Požeško-slavonska, Bjelovarsko-bilogorska, Zagrebačka, Vukovarsko-srijemska, Dubrovačko-neretvanska, Osječko-baranjska, Virovitičko-podravska, Zadarska and others. Contact ISPU-help@mpgi.hr ([Zagreb](https://data.gov.hr/ckan/en/dataset/wms-prostorni-planovi-grad-zagreb); [state](https://data.gov.hr/ckan/en/dataset/wms-prostorni-planovi-dravne-razine); [Istarska](https://data.gov.hr/ckan/en/dataset/57dbb06a-2157-44bb-8811-8ff31b562846)) | WMS | FREE-VIEW, "no conditions" | Live |
| Forestry geoportal | https://gis.hrsume.hr/hrsume/wms; private forests gis.hrsume.hr/privsume | "WMS servis geoportala šumarstva RH": gospodarska jedinica, odjel, odsjek, šumarija. Ministry of Agriculture WMS adds hunting grounds and fishing zones with no conditions ([NIPP 1730](https://registri.nipp.hr/api/izvori/1730/pdf/); [state forests](https://data.gov.hr/ckan/en/dataset/7fc6cfe3-2474-4934-96a0-df91c0491822/resource/68044baf-d7f2-4de3-baf5-e28833b2975c); [private](https://data.gov.hr/ckan/en/dataset/feb0ff49-3c57-4bdd-88b9-2ae1db420772)) | WMS | FREE-VIEW. Beyond viewing, contact the Hrvatske šume information officer | Live |
| HGI geological maps | https://www.hgi-cgs.hr/geoloske-karte/ | OGK 1:100 000 (completed 1985), OGK 1:50 000, Geološka karta RH 1:300 000, hydrogeological and engineering-geological 1:100 000, mineral resources 1:200 000, geological potential. **Free PDFs**: Geokemijski atlas RH and Geokemijski atlas Siska (uploaded Oct 2026). "Karte na zahtjev" app is "privremeno izvan funkcije"; sheets by e-mail to jmartinjak@hgi-cgs.hr or purchase ([HGI](https://www.hgi-cgs.hr/geoloske-karte/); [OGK 100](https://www.hgi-cgs.hr/osnovna-geoloska-karta-republike-hrvatske-1100-000/); [NIPP 47](https://registri.nipp.hr/api/izvori/47/pdf/); [50](https://registri.nipp.hr/tcpdf/print/izvor_javno.php?id=50)) | Paper/PDF | Mostly ON-REQUEST/PAID | Live |
| Geološka karta RH 1:300 000 (INSPIRE) | data.gov.hr | Compiled from 74 OGK sheets, printed 2009; INSPIRE GML record 2023-10-16 (NIPP pp/1487). Publisher given as DGU in one catalogue and HGI in another ([INSPIRE](https://inspire-geoportal.ec.europa.eu/srv/api/records/4afd7848-dd3c-4b3f-9666-2716be227974); [data.gov.hr](https://data.gov.hr/ckan/en/dataset/geoloka-karta-rh-m-1-300-000-inspire); [1:300000](https://data.gov.hr/ckan/en/dataset/geoloska-karta-rh-m-1-300000)) | GML | Open | Live |
| JISMS mineral resources | https://jisms.gospodarstvo.gov.hr/#/maps | Ministry mineral-resources viewer | Web | Free | Live |
| CroFMS focal mechanisms | [Geofizika 33228](https://ojs.srce.hr/index.php/geofizika/article/view/33228); [Hrčak](https://hrcak.srce.hr/clanak/476220) | CroFMS_2024.xlsx, focal mechanisms to 30 June 2024 (M. Herak) | XLSX | OPEN | Live. The full Croatian Earthquake Catalogue (updated 2024) has no open download; contact seiszag@gfz.hr ([PMF](https://www.pmf.unizg.hr/geof/en/seismological_survey)) |
| HHI nautical | https://geoadriatic.hhi.hr/en | GeoAdriatic marine geoportal. Official ENCs only via PRIMAR RENC and distributors; the ENC WMS needs a contract and is "not intended for navigation" ([NIPP 457](https://registri.nipp.hr/api/izvori/457/pdf/); [HHI news](https://hhi.hr/en/news/new-hhi-sources-and-services-in-the-nsdi-catalogue); [IHO 2024](https://iho.int/uploads/user/Inter-Regional%20Coordination/RHC/MBSHC/MBSHC24/MBSHC24_2024_06.2.2d_EN_Croatian%20National%20report_MBSHC24_2.pdf)) | Web; ENC | PAID/RESTRICTED | Live |
| **DZS census grid 2021** | geostat.gov.hr | 1 km grid of population, sex, age, activity and education. "Podaci su javni i dostupni za preuzimanje do razine naselja"; NIPP says downloads cover all levels "osim mreže 1000m" ([INSPIRE](https://inspire-geoportal.ec.europa.eu/srv/api/records/005ef965-6254-4ef3-82ba-ad918021ef88); [NIPP 1750](https://registri.nipp.hr/api/izvori/1750/pdf/); [DZS upute 78](https://podaci.dzs.hr/media/sm4e4chy/metod_78.pdf)). Also a WMS "Popis stanovništva – georeferencirani podaci" ([data.gov.hr](https://data.gov.hr/ckan/en/dataset/b049b19c-2168-4387-9152-1afc1c4ead85)) and Eurostat GISCO GEOSTAT ([grids](https://ec.europa.eu/eurostat/en/web/gisco/geodata/population-distribution/population-grids)) | WMS/WFS/ATOM | OPEN | Live |
| Copernicus Data Space | https://dataspace.copernicus.eu/ | Sentinel imagery and CLMS products (CORINE, Urban Atlas) covering Croatia | Various | Free and open EU-wide | Live (not documented in detail) |

No open soil map (Pedološka karta 1:50 000 / 1:300 000, ESDAC) was found.

### Community and global geodata; city GIS

| Resource | URL | Holds | Licence | Coverage | Status |
|---|---|---|---|---|---|
| **OpenStreetMap Croatia (Geofabrik)** | https://download.geofabrik.de/europe/croatia.html | Daily OSM extracts | ODbL | All HR | Live |
| OSM Croatian community | https://wiki.openstreetmap.org/wiki/WikiProject_Croatia; https://wiki.openstreetmap.org/wiki/Croatia; osm-hr.org; data.osm-hr.org; my-notes.osm-hr.org | Community hub, imports, archives, daily extracts, Garmin and OsmAnd maps; talk-hr mailing list archive (e.g. 2015 threads on HPS hut data and KML of huts) ([talk-hr](https://lists.openstreetmap.org/pipermail/talk-hr/2015-January/002344.html)) | ODbL | All HR | Live. openstreetmap.hr and forum.openstreetmap.hr did not connect |
| OSM permitted imagery list | https://wiki.openstreetmap.org/wiki/Croatia/Podloge | Bing, MapBox Satellite, U.S. DMA topo maps (TMS tms.osm-hr.org/ustopo), OrbView3, Knin 2007 city orthophoto, Mapstor topo WMS at osm.geoinfo.geof.hr; points to osm-hr.org/tag/dof/ and the mapproxy-hr GitHub repo | — | — | Page flagged possibly outdated |
| geoBoundaries HRV | https://www.geoboundaries.org/api/current/gbOpen/HRV/ADM2/ | ADM2: 560 "Municipalities and Towns", boundary year 2021, OSM-derived, build date Nov 02 2026 | CC BY-SA 2.0 | All HR | Live |
| GADM 4.1 | https://geodata.ucdavis.edu/gadm/gadm4.1/json/gadm41_HRV_0.json | Admin boundaries | Non-commercial (generally; not re-verified) | All HR | Live |
| Postcodes | posta.hr | No machine-readable postcode file or licence verified; GeoNames also covers HR postcodes | — | — | Gap |
| **Zagreb Geoportal** | https://geoportal.zagreb.hr/ | Public WMS: TopoOsnovna2018_Public, StratPlan_PlanNamj2020_Public, KatastarZelenila_Public (green cadastre, restricted), DSM 2012, land use and cover 2020, orthophoto 2012 and 2018 ([INSPIRE Topo](https://inspire-geoportal.ec.europa.eu/srv/api/records/f65c1530-bdb3-459f-96a5-474dd1016d6d); [DOF 2018](https://data.gov.hr/ckan/en/dataset/digitalna-ortofoto-podloga-2018-wms); [DOF 2012](https://data.gov.hr/ckan/en/dataset/digitalna-ortofoto-podloga-2012-wms)) | FREE-VIEW | Zagreb | Live |
| GIS Grad Rijeka | data.gov.hr | WMS with street names, house numbers, local-district and city boundaries, orthophoto archive (per a 2016 community post), updated April 2023 ([data.gov.hr](https://data.gov.hr/ckan/en/dataset/gis-grad-rijeka/resource/01284990-9de6-44fd-bb3b-7c0f491c97b1); [talk-hr](https://lists.openstreetmap.org/pipermail/talk-hr/2018-March/002556.html)) | CC BY | Rijeka | Live |
| GIS Grad Šibenik | [data.gov.hr](https://data.gov.hr/ckan/en/dataset/gis-grad-sibenik/resource/3fc887ae-9dce-4c9a-b27a-3652c9b1b3a6) | City GIS | — | Šibenik | Listed |
| GIS Osijek | https://gis.osijek.hr/gis | City GIS ([NIPP 1972](https://registri.nipp.hr/tcpdf/print/izvor_javno.php?id=1972)) | — | Osijek | Live |
| Primorsko-goranska planning institute | [data.gov.hr](https://data.gov.hr/ckan/en/dataset/wms-prostorni-planovi-dravne-razine) | WMS for local plans | — | PGŽ | Listed |
| Split GIS | — | gis.split.hr did not connect | — | Split | Unconfirmed. Zadar, Pula, Varaždin and Dubrovnik GIS were not researched |

## Historical maps are viewable everywhere but reusable in few places

| Resource | URL | Holds | Access / licence | Coverage | Status |
|---|---|---|---|---|---|
| **MAPIRE / Arcanum** | https://maps.arcanum.com/en/map/firstsurvey-croatia/; https://maps.arcanum.com/en/map/cadastral/; mapire.eu | Habsburg 1st (1763–87), 2nd (1806–69) and 3rd (1869–87) military surveys; dedicated layer "Provinz Kroatien (1783–1784)"; Civil Croatia, Slavonia and the Military Border surveyed 1774–85; 19th-century Franciscean cadastre. Partners include the Croatian State Archives ([technology](https://www.arcanum.com/en/technology/historical-maps/); [Hrčak review](https://hrcak.srce.hr/file/219552)) | **FREE-VIEW**. High-res sheet €9.99; raw scans need a subscription; WMTS is priced ([WMTS](https://mapire.eu/en/wmts/)) | Croatia-Slavonia, Military Frontier, Dalmatia | Live (403/202 to scripts) |
| **HPM "Karte vojnogeografskih instituta"** | https://kartevgi.hismus.hr/en/ | Croatian History Museum e-catalogue of maps, plans and atlases from the k.u.k. Militärgeographisches Institut (Vienna) and VGI Belgrade, incl. FNRJ 1:100 000 sections ([FNRJ](https://kartevgi.hismus.hr/en/karte/sekcije-topografskih-karata-federativne-narodne-republike-jugoslavije-u-mjerilu-1-100-000/)) and Austro-Hungarian overview sheets. Catalogue of Museum Collections No. 51 (2021) ([impressum](https://kartevgi.hismus.hr/en/impressum/); [HPM map collection](https://www.hismus.hr/en/collections/selection-from-museum-collections/map-collection)) | FREE-VIEW; museum copyright | All HR / Yugoslavia | Live |
| HGI "Arhivske karte Austro-Ugarske" | https://www.hgi-cgs.hr/arhivske-karte-austrougarske/ | Links to archival Austro-Hungarian maps | Free | HR | Live |
| ELTE Lazarus 1:200 000 | http://lazarus.elte.hu/hun/digkonyv/topo/3felmeres.htm | Austro-Hungarian 1:200 000 topographic maps (1910) | Free download | Whole monarchy incl. HR | Live |
| **David Rumsey Map Collection** | [Croatia separate maps](https://www.davidrumsey.com/luna/servlet/view/all/what/Separate%2BMap/where/Croatia/) | Search "where: Croatia" or Dalmatia, e.g. J. J. Pauliny 1877 "Br. No. 2 Dalmacija" 1:256,000 ([item](https://www.davidrumsey.com/luna/servlet/detail/RUMSEY~8~1~320511~90089634:Br--No--2--Dalmacija)). Some Stanford-held items are public domain via geodata.lib.berkeley.edu ([Stanford item](https://geodata.lib.berkeley.edu/catalog/stanford-mn935gz1714)) | **CC BY-NC-SA 3.0**; commercial use needs permission ([about](https://www.davidrumsey.com/about)) | HR | Live |
| **Wikimedia Commons** | [Atlas of Croatia](https://commons.wikimedia.org/wiki/Atlas_of_Croatia); [17th-century maps](https://commons.wikimedia.org/wiki/Category:17th-century_maps_of_Croatia); Category:Old maps of Croatia | Old maps | Mostly public domain | HR | Live |
| OldMapsOnline | [Dalmatia example](https://www.oldmapsonline.org/map/cuni/836076) | Search aggregator, e.g. "Maps of Dalmatia" from Charles University | FREE-VIEW | HR | 403 to scripts |
| NSK Zbirka zemljovida i atlasa / "Digitalna kartografska baština" | https://nsk.hr/en/nsk-collections/nsk-map-collection/ | The most significant historical map collection in Croatia; all digitised cartography is on the "Digitalna kartografska baština" portal inside digitalna.nsk.hr and partly in Europeana ([NSK digital collections](https://nsk.hr/en/nsk-holdings/nsk-digital-collections/)) | View; licence unknown | HR | Live (403 to scripts); no item count |
| HDA cartographic collection | https://earhiv.gov.hr/en/about-portal | More than 4,000 cartographic units; many materials digitised and viewable on eArhiv. WWI portal has a cartographic collection | View | HR | eArhiv live; whether the Kartografska zbirka is online is unconfirmed |
| Franciscean cadastre, Istria | — | Original Istrian plans in the State Archive in Split (fonds 152–154; 2002 source); copies from Trieste at DAPA Pazin (HR-DAPA-862) ([Zupanc 2019](https://www.bib.irb.hr:8443/1033468/download/1033468.Franciskanski_katastar_s_posebnim_osvrtom_na_Istru_Zupanc_2019_MZ.pdf)); Austrian Kulturpool hosts Franciscan cadastre parcel protocols 1817–1861 ([Kulturpool](https://kulturpool.at/en/content/franciscan-cadastre)) | View | Istria (≈45.2, 13.9) | Kulturpool live |
| "Bulwark of Europe" (FFZG) | https://vojnakrajina.ffzg.unizg.hr/en/karte/ | Interactive maps of the Croatian and Slavonian Military Frontier 1550–1570 and 1570–1578, built from payroll records | Free view; no licence stated | Military Frontier | Live |
| HAZU DiZbi | https://dizbi.hazu.hr | Architectural plans and more; maps not listed as a format; contact dizbi@hazu.hr; digitisation plan 2024–2028 ([ROAR](https://roar.eprints.org/11887); [plan](https://info.hazu.hr/wp-content/uploads/2025/01/Plan-digitalizacije-jednica-M-G-Z-HAZU_2024-2028.pdf)) | Per-item licence not stated | HR | Live |
| Library of Congress; Princeton | [LoC 2010588135](https://www.loc.gov/item/2010588135); maps.princeton.edu (e.g. princeton-xp68kh62g) | Croatia map items | LoC generally PD (not verified per item) | HR | Live |

**Hrvatski povijesni atlas** has no online open edition; hrvatski-povijesni-atlas.hr did not connect. Venetian maps of Dalmatia (Archivio di Stato di Venezia, Marciana) were not researched. For reusable rasters the practical sources are Rumsey (non-commercial), Commons (PD), ELTE Lazarus and LoC/Princeton. MAPIRE is the best georeferenced viewer but is not open.

## Heritage: one national hub, a long tail, and Europeana as the reusable route

### NSK and national-library services

| Resource | URL | Holds | Formats / licence | Coverage | Status |
|---|---|---|---|---|---|
| **Digitalne zbirke NSK** | https://digitalna.nsk.hr | Umbrella portal set up in 2016 on the Indigo platform. Thematic sub-portals for digitised books, manuscripts, visual material, music and maps, plus the digital legal deposit. NSK repositories hold **more than 200 TB** ([feasibility study 2024](https://nsk.hr/wp-content/uploads/2025/03/Studija_izvodljivosti_2024.pdf)). Includes "Digitalna kartografska baština" (all digitised cartography), new portal **Incunabula Croatica** (2025) ([NSK 2025 report](https://vlada.gov.hr/UserDocsImages/2016/Sjednice/2026/Rujan/209_sjednica_VRH/209%20-%2015%20Izvjesce.pdf)), ongoing project "Hrvatska glagoljica: digitalizacija građe i uspostava digitalne zbirke" ([search](https://digitalna.nsk.hr/?pc=l&filter=28198&c=y&view=list&page=1&facet=n)), Grafička zbirka at /pb/?object=list&filter=11689. Old db.nsk.hr redirects here ([MDC list](https://mdc.hr/hr/muzeji/digitalna-muzejska-bastina/online-zbirke/)) | View; licence unreadable (403); no OAI-PMH/IIIF confirmed (/oai 404) | All HR | Live in browser, 403 to scripts |
| **Stare hrvatske novine** | http://dnc.nsk.hr/Newspapers/Default.aspx | Old Croatian newspapers. Coverage described both as "beginnings to 1900" and as 1789–1945. **191,100 pages** (Aug 2017). Includes *Kroatischer Korrespondent* (1789), the oldest surviving Croatian newspaper ([about](http://dnc.nsk.hr/Newspapers/AboutProject.aspx); [NSK](https://nsk.hr/katalog-i-izvori-za-pretrazivanje/)) | View | All HR | Host resolves (161.53.240.131), timed out 2026-12-19; possibly legacy, migrating to Indigo |
| Stari hrvatski časopisi | http://dnc.nsk.hr/Journals/Default.aspx | Old Croatian journals ([NSK list](http://virtualna.nsk.hr/stari/digitalne-zbirke/)) | View | All HR | Same host; timed out |
| Hrvatski arhiv weba (HAW) | http://haw.nsk.hr | Croatian web archive | View | .hr web | Resolves; HTTPS timed out |
| Digitalni akademski repozitorij (DAR) | http://dar.nsk.hr | NSK academic repository | — | — | Listed |
| Zvuci prošlosti | http://mz.nsk.hr/zbirka78/ | Historic sound recordings (78s) | Audio | — | Listed |
| Virtualne izložbe NSK | https://virtualna.nsk.hr | Online exhibitions | Web | — | Live |
| DFEST | [14th festival](https://nsk.hr/dogadanja/14-festival-hrvatskih-digitalizacijskih-projekata/) | Annual "Festival hrvatskih digitalizacijskih projekata" (14th edition 2025); its papers list new digitisation projects nationwide, a good discovery source | — | — | Annual |

### Other digital libraries, local heritage collections and encyclopedias

| Resource | URL | Holds | Licence | Coverage | Status |
|---|---|---|---|---|---|
| **KGZ Digitalne zbirke** | https://digitalnezbirke.kgz.hr | "Digitalizirana zagrebačka baština": books, photos, postcards, sheet music, sound recordings, journals, manuscripts; browsable by type, collection, virtual exhibition ([portal](https://digitalnezbirke.kgz.hr/?ct2=portal); [Hrčak](https://hrcak.srce.hr/106558)) | Not checked | Zagreb | Live; old kgzdzb.arhivpro.hr redirects |
| **DiZbi.HAZU** | https://dizbi.hazu.hr | **31,507 records, 38,700 files** (live portal); 27,799 objects in 2017. Since 2009, hybrid-library portal 2019; 14 Academy research and museum units plus HAZU Library; 4,222 items in Europeana ([DiZbi](https://dizbi.hazu.hr/a/?rph=ednvUDZ7vK&vrr=i); [HAZU knjižnica](https://knjiznica.hazu.hr/digitalna-zbirka-hazu/)) | Per item not stated | All HR | Live |
| GK Rijeka SVeVID | http://svevid.gkr.hr | Rijeka heritage; about 2.5k items (2,499) in Europeana | — | Rijeka | Resolves, timed out |
| GK Karlovac "Digitalizirani karlovački tisak" | http://karlovac.arhivpro.hr | Karlovac press | — | Karlovac | Live |
| GK Poreč digitised books; GK Umag *Hrvatski glas* 1947–1953 | http://porec.arhivpro.hr | Local books and newspaper | — | Poreč, Umag | Live |
| GK Krapina *Krapinski vjesnik* | krapina.arhivpro.hr | Local newspaper | — | Krapina | HTTP 500 |
| GK Varaždin "Warasdiniensia" | https://library.foi.hr/zbirke/varazdin/ | Varaždin heritage | — | Varaždin | Live |
| SK Pula digitised material | https://library.foi.hr/zbirke/pula/ | Pula heritage | — | Pula | Live |
| GK Pula VIZZ | https://vizz.gkc-pula.hr/hr/ | Digital collection | — | Pula | Live |
| *Istarske novine online* | http://www.ino.com.hr | Istrian newspapers | — | Istria | Live |
| Listed by NSK, not checked | — | GK Split "Spalatina" (gkmm.hr); GK Požega "Possegana"; GK Koprivnica; GK Ozalj "Gazophylacium"; GK Đurđevac press (library.foi.hr/dj); GK Križevci hemeroteka; GK Samobor *Samoborske novine* (digital.arhivpro.hr/samobor); GK Zadar "Opus Ljube Stipišića Delmate"; GSK Osijek "Digitalna knjižnica"; NK Bjelovar; Institut za filozofiju "Digitalna baština" ([NSK list](http://virtualna.nsk.hr/stari/digitalne-zbirke/)) | — | Respective towns | Unverified |
| **DIKAZ** (Znanstvena knjižnica Zadar) | — | Since 2010: serials, parchments, incunabula, rarities, graphic collection; 884 items in Europeana ([Culturenet](https://www.culturenet.hr/dikaz-digitalna-knjiznica-zadar/33604); [ArhivPRO](https://www.arhivpro.hr/projects.html)) | — | Zadar | URL unverified |
| Pisana baština UNIZD | — | University of Zadar written heritage of the Zadar–Šibenik area (Indigo) ([Vijenac 756](https://www.matica.hr/vijenac/756/digitalizacijom-do-zastite-kulturne-bastine-34341/)) | — | Zadar–Šibenik | Listed |
| SK Split repository | https://repozitorij.svkst.unist.hr | Institutional repository. SVKRI Rijeka (svkri.uniri.hr) and GISKO Osijek (gskos.unios.hr) are live, but no heritage portal was confirmed | — | Split | Live |
| ArhivPRO; library.foi.hr | https://www.arhivpro.hr; https://library.foi.hr | Platforms hosting the long tail of local newspaper and heritage collections; crawling their project lists would enumerate them | — | Many towns | Live |
| **LZMK encyclopedias** | https://www.enciklopedija.hr; https://hbl.lzmk.hr; https://proleksis.lzmk.hr; https://tehnika.lzmk.hr; https://enciklopedija.lzmk.hr | Hrvatska enciklopedija, Hrvatski biografski leksikon, Proleksis, Tehnička enciklopedija, meta-portal; also Dictionary of Croatian Exonyms (egzonimi.lzmk.hr) | Free to read; licence not checked | All HR | All live |
| Istrapedia | https://www.istrapedia.hr/hr/ | "Istarska internetska enciklopedija": society, history periods, military, protected heritage, geography, galleries; new entries 30.11.2026 | Free | Istria | Live, active |
| Hrvatski jezični portal | https://hjp.znanje.hr | Dictionary (Novi Liber database) | Free to read | — | Live |
| Hrvatska kulturna baština (kultura.hr) | — | Former Ministry national digitisation portal, still cited in older literature | — | — | **Dead (NXDOMAIN)** |

### Archives and genealogy

| Resource | URL | Holds | Access | Coverage | Status |
|---|---|---|---|---|---|
| HDA Digitalne zbirke | https://www.arhiv.hr/hr-hr/Istrazite-gradivo/Digitalne-zbirke | Graphic collection, Ivan Standl photo collection, oldest Croatian charters, Laforest family photos ([HDA](https://www.arhiv.hr/hr-hr/Informacije-za-stvaratelje/Digitalno-gradivo/Digitalno-gradivo-HDA)) | View; republishing needs prior written permission | All HR | Live |
| **Prvi svjetski rat portal** | https://prvisvjetskirat.arhiv.hr | WWI photos, Croatian short films, Narodno vijeće SHS records, war documents, printed works, cartographic collection | View | All HR | Live |
| HDA on Europeana | — | Printed works, medieval charters, seals, graphic collection, Sabor fonds, family fonds (Lisinski, Drašković, Pejačević), short films. Only 35 items counted under "Croatian State Archives" | Varies | All HR | Live |
| **HDA on Monasterium** | https://www.monasterium.net/mom/HR-HDA/MA/fond | Records of three Pauline monasteries and the oldest Croatian charters (999–1089). Other Croatian archives (e.g. /mom/HR-DAZd/archive) are also there | Free view | HR | 403 to scripts |
| Archives Portal Europe | — | HDA finding aids only, no scans | Free | HR | Live |
| eArhiv | https://earhiv.gov.hr/en/about-portal | National archival portal; many materials digitised and viewable | Free view | All HR | Live |
| ARHiNET / NAIS | arhinet.arhiv.hr | Former archival information system; "Od 25. lipnja 2020. NAIS više nije u uporabi". HDA still links it and says HAIS is "trenutačno u fazi migracije" ([HAIS](http://www.arhiv.hr/Informacije-za-stvaratelje/HAIS)) | — | — | **Dead (NXDOMAIN)**. Replacement HAIS has no confirmed public URL. An NPOO project worth **€35.17M** covers HAIS migration, a digital repository and eArhiv ([HRT via search](https://magazin.hrt.hr/price-iz-hrvatske/velika-novost-u-hrvatskom-drzavnom-arhivu-11484176); [Arhivski vjesnik 2025](https://hrcak.srce.hr/file/493517)). HDA counts 2,186 matične knjige ([HDA](https://www.arhiv.hr/Istrazite-gradivo)) |
| **State Archives in Zagreb (DAZG) via Europeana** | europeana.eu | **122,246 records**, by far the largest Croatian Europeana provider. State archive in Gospić adds 9 | Mostly PD | Zagreb | Live |
| Regional state archives | https://dad.hr (Dubrovnik); https://www.dazd.hr (Zadar); https://www.dast.hr (Split); https://www.dao.hr (Osijek); https://www.dask.hr (Sisak) | Institutional sites | — | Respective regions | All live. www.dari.hr (Rijeka) is NXDOMAIN; correct domain unknown |
| DA Sisak "Baza matičnih knjiga" | https://www.dask.hr/arhiv/bastina-dask-a/maticne-knjige/baza-maticnih-knjiga-s-podrucja-arhiva | Online parish-register index | Free | Sisak area | Live |
| DA Bjelovar fondovi | https://dabj.hr/fondovi-i-zbirke/ | Registers microfilmed and "djelomično digitalizirana" | — | Bjelovar area | Live |
| **FamilySearch "Croatia, Church Books, 1516–1994"** | https://www.familysearch.org/search/collection/1986782 | Baptism, marriage and burial images for Roman Catholic, Greek Catholic, Serbian Orthodox, Jewish and military congregations, partly indexed; 1,421,560 images in 2013 (outdated count). Related: "Croatia, Delnice Deanery Catholic Church Books 1571/1725–1926" ([collection](https://familysearch.org/search/collection/1875189)), Zadar State Archives digital records 1564–1937 ([wiki](https://www.familysearch.org/en/wiki/Croatia,_Church_Books_-_FamilySearch_Historical_Records); [church records wiki](https://www.familysearch.org/en/wiki/Croatia_Church_Records)) | Free account; downloads limited per archive contract | All HR | Live (403 to scripts) |
| Hungaricana | https://www.hungaricana.hu/en/ | Hungarian archives and libraries, with Croatia-Slavonia material | Free | Croatia-Slavonia | Live |
| ANNO (ÖNB) | https://anno.onb.ac.at | Austrian newspapers, Habsburg-era Croatian periodicals, Austrian WWI Verlustlisten | Free | Habsburg lands | Live |
| Slovenian dLib | https://dlib.si | Croatian-related Habsburg-era periodicals | Free | — | Live |

Not researched: the digital holdings of DA Dubrovnik, Zadar, Split, Rijeka and Osijek; Croatian charter counts on Monasterium; Arcanum ADT (paid); the Venice Archivio di Stato; the Vatican (DigiVatLib, Glagolitic manuscripts); MEK/EPA; émigré collections; HathiTrust and Google Books counts; Project Gutenberg.

### Museums, Europeana and global platforms

There is no national museum collections portal: eMuzej is collection-management software, and emuzej.hr does not resolve.

| Resource | URL | Holds | Licence | Coverage | Status |
|---|---|---|---|---|---|
| MUO Digitalni repozitorij | https://repozitorij.muo.hr | Museum of Arts and Crafts; 5,591 items in Europeana | Not checked | Zagreb | Live |
| Muzej grada Koprivnice repozitorij | https://repozitorij.muzej-koprivnica.hr | City museum repository | Not checked | Koprivnica (46.163, 16.833) | Live |
| Muzej grada Rijeke zbirke | http://zbirke.muzej-rijeka.hr | Collections | — | Rijeka | Live |
| Gradski muzej Karlovac online | http://www.online-zbirke.gmk.hr | Collections; 27 items in Europeana | — | Karlovac | Timeout |
| Arheološki muzej u Zagrebu 3D | https://sketchfab.com/arheoloski | 3D models | Sketchfab | Zagreb | Live |
| MMSU Rijeka fundus | http://www.zbirka.mmsu.hr | Modern art collection | — | Rijeka | Unverified |
| Muzej prekinutih veza | https://brokenships.com/explore | Museum of Broken Relationships collection | — | Zagreb | Listed |
| Others in MDC list | dumus.hr; richter.mdc.hr | Dubrovački muzeji; Arheološki muzej Split; Mimara; Gliptoteka HAZU; Hrvatski muzej naivne umjetnosti; MSU Richter collection (MSU has 1,072 items in Europeana) | — | — | Listed |
| **MDC online catalogue** | https://katalog.mdc.hr | Over 50,000 records (posters, photos, slides, video, publications, archives); MDC photo library 16,000+ analogue and 40,000+ digital photographs ([MDC](https://mdc.hr/hr/mdc/digitalne-zbirke-mdc-a/); [EN](https://mdc.hr/en/mdc-en/online-catalogue/)) | Poster and Fototeka reproductions CC BY-NC | All HR | Timeout |
| Hrvatski virtualni muzeji | https://hvm.mdc.hr | Registry of museums and their collections, e.g. [HPM](https://hvm.mdc.hr/hrvatski-povijesni-muzej,700:ZAG/hr/zbirke/?zbId=1298) | — | All HR | Live |
| Museum sites | https://www.hpm.hr; https://www.muo.hr; https://emz.hr; https://www.amz.hr; https://moderna-galerija.hr; https://sgallery.hazu.hr | Only small selections online | — | Zagreb | All live |
| **Europeana, Croatia** | [API query](https://api.europeana.eu/record/v2/search.json?wskey=api2demo&query=*&qf=COUNTRY:croatia&rows=0&profile=facets&facet=DATA_PROVIDER&facet=RIGHTS&facet=TYPE) | **189,876 items**. By type: TEXT 149,557; IMAGE 40,036; SOUND 137; 3D 113; VIDEO 33. Providers: DAZG 122,246; Ministry of Culture and Media 28,807 (mostly heritage photo documentation); NSK 21,917; MUO 5,591; HAZU 4,222; Rijeka City Library 2,499; Juraj Dobrila University of Pula 1,230; MSU 1,072; Zadar Research Library 884; Karlovac City Museums 27; Museum of Slavonia 7; City Museum Požega 1 | Public Domain Mark **151,130**; InC 13,836; InC-EDU 10,760; CC BY-NC-ND 9,109; CC BY-SA 2,599; CC BY-NC 1,304; NoC-NC 1,017; CC BY-NC-SA 120. Free API with key | All HR | Live |
| Registar kulturnih dobara RH | https://registar.kulturnadobra.hr | Official register of protected cultural goods | — | All HR (geolocatable) | Live; old register.min-kulture.hr has no DNS |
| **Internet Archive** | [advancedsearch](https://archive.org/advancedsearch.php?q=language%3A%28hrv+OR+Croatian+OR+hr%29&rows=0&output=json) | **31,071 items** in Croatian, 4,732 of them texts | Varies | — | Live |
| hr.wikisource (Wikizvor) | https://hr.wikisource.org | 9,657 content pages (15,814 total), 433 local files, 12 active users ([API](https://hr.wikisource.org/w/api.php?action=query&meta=siteinfo&siprop=statistics&format=json)) | CC BY-SA / PD | — | Live |
| Wikimedia Commons, Wiki Loves Monuments Croatia | [category](https://commons.wikimedia.org/wiki/Category:Wiki_Loves_Monuments_in_Croatia) | Yearly categories 2017 to at least 2023/24 | CC | All HR (geotagged) | Live |
| Film and audio | https://havc.hr; https://www.hfs.hr; filmoteka.hr | HAVC, Hrvatski filmski savez; Europeana has only 33 Croatian videos and 137 sounds | — | — | Live. filmskiarhiv.havc.hr has no DNS; www.hrt.hr/arhiv returns 404; www.fototeka.hr failed |

Audiovisual heritage is the weakest open area. No public HRT archive or open film-archive streaming portal was confirmed.

## Science, law and language form an unusually rich open layer

### Research repositories and data

| Resource | URL | Holds | Formats / API | Licence | Status |
|---|---|---|---|---|---|
| **Hrčak** | https://hrcak.srce.hr | Croatian scholarly and professional journals, full-text back-runs; 504 journals (392 active) as of June 2021 ([SRCE](https://srce.unizg.hr/en/hrcak)). Listed in OpenDOAR (951) ([OpenDOAR](https://opendoar.ac.uk/repository/951)) | OAI-PMH since 2006, Dublin Core and MODS ([interoperabilnost](https://hrcak.srce.hr/interoperabilnost)) | Metadata reusable with attribution and a link; full texts follow each journal's licence ([policies](https://hrcak.srce.hr/en/politike)) | Live (flaky) |
| **Dabar** | https://dabar.srce.hr | **191 repositories, 370,280 objects, 61.5% open access** (roughly 225k open objects) ([dabar](https://dabar.srce.hr/en)). In production since 17 Aug 2015; 109 repositories by March 2017 ([SRCE paper](https://hrcak.srce.hr/file/303904)). Members run Islandora, e.g. repozitorij.ffzg.unizg.hr, repozitorij.pmf.unizg.hr, repozitorij.hrstud.unizg.hr, repository.pfri.uniri.hr, with `/islandora/object/<inst>:<id>/datastream/PDF` URLs ([FFZG](https://repozitorij.ffzg.unizg.hr/islandora/object/ffzg:3263/datastream/PDF/view)) | OAI-PMH for every record; virtual collections; policies at [politike-repozitorija](https://dabar.srce.hr/en/politike-repozitorija) | Per repository | Live |
| ZIR (theses) | on Dabar | National repository of final and master's theses; no current count | OAI-PMH | Mostly OA | Live |
| **CroRIS / CROSBI** | https://www.croris.hr; https://www.bib.irb.hr | Research information system; CROSBI bibliography migrated into it in July 2023 ([EOSC](https://eosc.eu/eosc-practice/croatian-research-information-system-croris); [IRB poster](https://fulir.irb.hr/11872/1/Poster_PISA_11%2C_Konjevic_et_al%2C_2025.pdf)). Legacy URLs such as bib.irb.hr/1050873 still resolve | API for institutions, researchers, projects and publications; GDPR fields excluded ([poster](https://fulir.irb.hr/11863/1/054-konjevic-en-poster.pdf); [slides](https://www.lib.irb.hr/web/hr/vijesti/item/download/405_08b6e1552a3d84f64bddfb4bcc544dde.html)); contact podrska@croris.hr | Mostly open | Live |
| FULIR / FULIR Data | https://fulir.irb.hr | IRB institutional repository and data repository on Dabar (in re3data) ([source](https://hrcak.srce.hr/file/451410)) | — | — | Live |
| CROSSDA; MatDat | re3data | Social-science data archive; materials data | — | — | Listed |
| Puh | — | Active-data storage and sharing service named in the **Hrvatski plan za otvorenu znanost** (MZOM, May 2025) ([plan](https://vvg.hr/app/uploads/sites/17/2025/09/Hrvatski-plan-za-otvorenu-znanost-svibanj-2025-MZOM.pdf); [2023 draft](https://marun.srce.hr/sites/default/files/srce/usluge/hr-ooz/Hrvatski_plan_za_otvorenu_znanost-12_travnja_2023_lekt_20230424v3.pdf)) | — | — | URL unverified |
| HRZZ | https://hrzz.hr | Science foundation: 696 projects and 1,026 young researchers funded in 2022 ([annual report](https://hrzz.hr/wp-content/uploads/HRZZ-GI_EN_FINAL-.pdf)); FAIR data-management plans announced ([SRCE handbook](https://50.srce.hr/assets/pdf/istrazivacki-podaci-prirucnik.pdf)); project data in CroRIS | — | — | Live |
| CORE | core.ac.uk | Harvests Croatian repository PDFs | — | — | Live |
| Šumarski list archive | https://www.sumari.hr/biblio/pdf/14040.pdf; [HŠD sumlist](https://sites.google.com/sumari.hr/hsd/sumlist) | Older forestry-journal PDFs; the sumari.hr root now redirects to Google Sites | PDF | — | Live |
| MemorabiLika | [issue](https://morepress.unizd.hr/journals/index.php/memorabilika/hr/issue/download/401/77) | Annual Gospić journal on Lika local history, archaeology and language; full issues open | PDF | OA | Live |
| Historiografija.hr | https://historiografija.hr/ | Croatian historiography portal: books, journals, reviews, "Knjige – otvoreni pristup", podcast | Web/PDF | — | Live, active |

### Legal texts and parliament

| Resource | URL | Holds | Formats / API | Licence | Status |
|---|---|---|---|---|---|
| **Narodne novine** | https://narodne-novine.nn.hr | Official gazette: HTML from **1990**; from **2023** all official and international documents as PDF plus full-edition PDFs ([data access](https://narodne-novine.nn.hr/data_access.aspx)) | ELI URLs `/eli/sluzbeni/2023/40/721` with RDFa; `/rdf` and `/json-ld` suffixes ([ELI](https://narodne-novine.nn.hr/nn_eli_implementation.aspx); [about](https://narodne-novine.nn.hr/about_eli.aspx)). **Keyless JSON API**, 3 req/s: `GET /api/index`, `POST /api/editions {part: SL\|MU, year}`, `/api/acts`, `/api/act {…, format: JSON-LD\|RDF/XML}`, returning type, dates, institution, Eurovoc and NN terms, links; ads part (OG) not covered ([API](https://narodne-novine.nn.hr/nn_api.aspx)). Per-year XLSX/CSV regulation lists; cascading sitemap.xml | "Free, anonymous, open to all", but terms say copyright-protected; no open licence (official texts are probably excluded from copyright, unverified) | Live; `/api/` root returns 404. Third-party MCP server `hr-eli-mcp` ([PyPI](https://pypi.org/project/hr-eli-mcp)); in EU N-Lex ([N-Lex](https://n-lex.europa.eu/n-lex/legis_hr/nn_hr_form?lang=hr)) |
| **Portal sudske prakse VSRH** | https://sudskapraksa.csp.vsrh.hr | Supreme Court case law, mostly PDF ([manual](https://sudskapraksa.vsrh.hr/static/pdfs/hr/Priru%C4%8Dnik%20za%20korisnike.pdf); [older instructions](https://www.vsrh.hr/CustomPages/Static/HRV/Files/Upute%20Sudska%20praksa.pdf)); national case-law DB per e-Justice ([e-Justice](https://e-justice.europa.eu/topics/legislation-and-case-law/national-case-law/hr_hr); [ECLI](https://e-justice.europa.eu/topics/legislation-and-case-law/european-case-law-identifier-ecli/hr_hr)) | Search; no API or bulk | Free | Live. Guessed sudska-praksa.csp.vsrh.hr has no DNS |
| Ustavni sud | https://www.usud.hr | Case law on the site; significant decisions also in NN ([Poslovnik](https://usud.hr/sites/default/files/dokumenti/Poslovnik_Ustavnog_suda_Republike_Hrvatske_-_procisceni_tekst_Narodne_novine_br._83-14.pdf)); mirrors at [informator.hr](https://informator.hr/sudske-odluke?courts%5B%5D=USUD) and [zakon.hr](https://www.zakon.hr/c/sudska-praksa/52603/) | Web | — | Live |
| Zakon.hr | https://www.zakon.hr | Private consolidated laws ("pročišćeni tekst"), mirrors of VSRH, USUD, CJEU and ECtHR decisions; "Baza je ažurirana 08.11.2026. zaključno sa NN 128/26" ([example](https://www.zakon.hr/z/137/ustavni-zakon-o-ustavnom-sudu-republike-hrvatske)) | Web, no API | Commercial; read-only | Live |
| Sabor | — | OGP commitment HR0032: API "yet to be realized"; archive data only, plenary votes only ([OGP](https://opengovpartnership.org/members/croatia/commitments/HR0032)). Ranked below regional peers in GONG/CDT 2023 ([report](https://www.otvoreneinstitucije.cdtmn.org/2023/assets/docs/hrv_parl23.pdf)). Members via [OpenSanctions hr_sabor](https://www.opensanctions.org/datasets/hr_sabor/), [IPU Parline](https://data.ipu.org/parliament/HR), Wikipedia | — | — | e-Doc Sabor and Fonogrami export unverified |
| **ParlaMint-HR (4.1)** | [hdl 11356/1911](https://clarin.si/repository/xmlui/handle/11356/1911?show=full) (annotated); [11356/1912](https://www.clarin.si/repository/xmlui/handle/11356/1912) (plain) | Sabor debate transcripts, mostly 2015 to mid-2022, part of a 29-parliament collection; browsable in [LINDAT TEITOK](https://lindat.mff.cuni.cz/services/teitok/parlamint-41) ([INZ](https://inz.si/en/objava/multilingual-comparable-corpora-of-parliamentary-debates-parlamint-4-1/)) | TEI, TEI.ana, CoNLL-U, TSV metadata, vertical | Generally CC BY 4.0 (unconfirmed) | Live |
| ParlaSpeech-HR 2.0 | [hdl 11356/1914](https://clarin.si/repository/xmlui/handle/11356/1914?show=full); HF `classla/ParlaSpeech-HR`; earlier [1494](https://www.clarin.si/repository/xmlui/handle/11356/1494?show=full) | Sabor speech with aligned transcripts for ASR; ParlaSpeech 3.0 multilingual ([B2FIND](https://b2find.eudat.eu/dataset/a9eb8283-346d-539a-916d-428ceba77e82); [paper](https://aclanthology.org/2022.parlaclarin-1.16.pdf); [arXiv](https://arxiv.org/pdf/2409.15397)) | Audio + text | Open | Live |
| yu1Parl | CLARIN.SI concordancers | Yugoslav-era parliamentary corpus | — | — | Listed |

Not researched: city and county gazettes (Službeni glasnik Grada Zagreba, county "Službeni vjesnik").

### Language resources and NLP

The [CLARIN.SI FAQ for Croatian](https://www.clarin.si/info/k-centre/faq4croatian/) is the source for this section unless another link is given. Handles resolve at `http://hdl.handle.net/11356/NNNN`.

| Category | Resources (size, handle, licence where known) |
|---|---|
| Concordancers | noSketch Engine (clarin.si/ske, /noske), KonText (clarin.si/kontext), free, some need login |
| Big web corpora | **CLASSLA-web.hr** 2.7 billion tokens; **MaCoCu-hr** 2.4 billion words, crawled from .hr in 2021–2022 ([hdl 1806](http://hdl.handle.net/11356/1806); [B2FIND](https://b2find.eudat.eu/dataset/b9661745-d824-5a23-83f2-8f259570b492)), plus MaCoCu-hr-en ([1814](http://hdl.handle.net/11356/1814)) and MaCoCu-Genre ([1969](http://hdl.handle.net/11356/1969)); **hrWaC** 1.4 billion tokens, v2.1 deduplicated and annotated, CC BY-SA 4.0 ([B2FIND](https://b2find.eudat.eu/dataset/96101676-5343-5181-8035-089ed5655748); the HF card says CC BY-SA 3.0 ([HF](https://huggingface.co/datasets/hrwac/blob/main/README.md))) |
| Reference corpora | **Riznica** (IHJJ) 100 million tokens, https://riznica.ihjj.hr; Croatian National Corpus (HNK), filip.ffzg.hr (status unchecked) |
| Annotated | **hr500k 2.0**, about 500k tokens with morphosyntax, lemmas, NER, half with UD ([1792](http://hdl.handle.net/11356/1792); [B2FIND](https://b2find.eudat.eu/dataset/35627c8f-528e-5e6f-8bdb-daff1e505bce)); ReLDI-NormTagNER-hr ([1793](http://hdl.handle.net/11356/1793)); UD_Croatian-SET (github.com/UniversalDependencies/UD_Croatian-SET); SETimes.HR+ treebank (`ffnlp/sethr`, last push 2016) ([GitHub](https://github.com/ffnlp/sethr)); Raput |
| Lexicons | **hrLex** 186,743 lexemes and 6,428,577 entries ([1232](http://hdl.handle.net/11356/1232)); hrMWELex ([1177](http://hdl.handle.net/11356/1177)); HyperVerb ([1683](http://hdl.handle.net/11356/1683)); WeSoSlaV ([1846](http://hdl.handle.net/11356/1846)); LiLaH emotion lexicon ([1318](http://hdl.handle.net/11356/1318)); **CroWN** WordNet (metashare.ilsp.gr, croatian-wordnet-v10); MetaShare CroSentilex, CROVALLEX, SETimes |
| Datasets | Sentiment news ([1342](http://hdl.handle.net/11356/1342)); FRENK offensive ([1462](http://hdl.handle.net/11356/1462)); COPA-HR ([1404](http://hdl.handle.net/11356/1404)); DIALECT-COPA Chakavian ([1766](http://hdl.handle.net/11356/1766)); ParlaSent ([1868](http://hdl.handle.net/11356/1868)); 24sata articles ([1410](http://hdl.handle.net/11356/1410)) and comments ([1399](http://hdl.handle.net/11356/1399)); EMMediaTopic ([1991](http://hdl.handle.net/11356/1991)); Twitter ([1054](http://hdl.handle.net/11356/1054)); Twitter-HBS ([1482](http://hdl.handle.net/11356/1482)); SETimes.HBS ([1461](http://hdl.handle.net/11356/1461)); hrenWaC ([1058](http://hdl.handle.net/11356/1058)); Tourism parallel ([1049](http://hdl.handle.net/11356/1049)); BERTić-data ([1426](http://hdl.handle.net/11356/1426)); Mići Princ Chakavian ([1765](http://hdl.handle.net/11356/1765)); CLASSLAWiki-hr; ENGRI news; Tweet-hr |
| Tools and models | **CLASSLA-Stanza** (github.com/clarinsi/classla), reldi-tokeniser, REDI diacritic restorer, CSMTiser, janes-ner; web annotator clarin.si/oznacevalnik/eng; models hdl 1829, 1827, 1832, 1826, 1836, 1322, 1340; CLARIN.SI-embed.hr ([1790](http://hdl.handle.net/11356/1790)); fastText hr; Stanza HR ([HF](https://huggingface.co/stanfordnlp/stanza-hr)); Wikilangs ([HF](https://huggingface.co/wikilangs/hr)) |
| Learner, child, speech, psycholinguistic | CroLTeC (TEITOK); TalkBank HrAL, Kovačević, CHILDES-hr; megahr.ffzg.unizg.hr; HLB database (polin-hlb.erf.hr); CroDeriV (FFZG); CongraCNet (emocnet.uniri.hr); Uni Rijeka Maritime Faculty English–Croatian word lists and CROWD-5e norms (pfri:2518, 2495, 2614) |
| LLMs and HF | **BERTić** (`classla/bcms-bertic`), ELECTRA on about 8 billion BCMS tokens ([arXiv](https://arxiv.org/pdf/2104.09243); [HF](https://www.huggingface.co/classla/bcms-bertic-generator)); further BCMS encoders ([arXiv](https://arxiv.org/pdf/2404.05428)); **YugoGPT** 7B, Mistral-based, no instruction tuning ([HF](https://huggingface.co/gordicaleksa/YugoGPT)), GGUF Apache-2.0 ([HF](https://huggingface.co/alkibijad/YugoGPT-GGUF/blob/main/README.en.md)); **Croguana** org: hr-curated-text, hr-arithmetic, hr-wiki-instruct, hr-bible, NER, synthetic chats ([HF](https://huggingface.co/croguana/collections)); **ZNANJE** (`procesaur/ZNANJE`, includes Dabar publications); HF `classla` org ([HF](https://huggingface.co/classla)) |
| Speech | NVIDIA FastConformer HR ASR ([HF](https://huggingface.co/nvidia/stt_hr_fastconformer_hybrid_large_pc)); MFA ParlaSpeech model ([docs](https://mfa-models.readthedocs.io/en/latest/corpus/Croatian/ParlaSpeech.html)); Chakavian dialect-LLM paper ([arXiv](https://arxiv.org/pdf/2404.08092)); BCS deepfake-voice dataset (`amilakukic/bcs-deepfake-voice-detection`, 2026-12-16). **Common Voice HR is effectively empty**: 0.1 recorded h, 0 validated, 4 speakers, 1,820 of 2,000 target sentences (Serbian 15 h, Slovenian 23 h) ([stats API](https://commonvoice.mozilla.org/api/v1/stats/languages)); Spontaneous Speech 3.0 has 4 clips, 0.01 h ([MDC](https://prod.datacollective.mozillafoundation.org/datasets/cmmy9phqr0064nz07v3w1pfww)). West Point Croatian Speech (LDC2005S28) is paid ([LDC](https://catalog.ldc.upenn.edu/LDC2005S28)) |
| IHJJ online dictionaries (read-only, no bulk) | Pravopis (pravopis.hr), Školski rječnik (rjecnik.hr), Frazemi (frazemi.ihjj.hr), Valencije (valencije.ihjj.hr), Kolokacije (ihjj.hr/kolokacije/), Osobna imena (osobno-ime.hr), MetaNet.HR (metanet.hr), AirFrame (airframe.jezik.hr), Dublete (dublete.jezik.hr), RetroGram pre-Illyrian grammars (retrogram.jezik.hr), terminology portal (nazivlje.hr); **Struna** terminology, since 2008, several tens of thousands of terms in about 10 fields (http://struna.ihjj.hr) ([Hrčak](https://hrcak.srce.hr/file/282453); [report](https://www.fkit.unizg.hr/images/50010168/STRUNA_FKIT-web_20032012.pdf)); **Mrežnik** (HRZZ 2017–2021, continuing) ([Hrčak](https://hrcak.srce.hr/file/449144)) |
| Other online dictionaries | Croatian idiom dictionary on Lexonomy; kontekst.io/hrvatski; Termania; Wječnik (hr.wiktionary.org) |
| Historical / Old Croatian | **CroDiP** (crodip.ffzg.hr), dictionaries from the 16th to 19th centuries; Boras & Mikelić digitised older dictionaries: Vrančić, Mikalja, Habdelić, Belostenec ([Libellarium](https://morepress.unizd.hr/journals/index.php/libellarium/article/view/3829)); IHJJ digital *Rječnik hrvatskoga kajkavskog književnog jezika* ([Croatia Week](https://www.croatiaweek.com/?p=102741)); **Staroslavenski institut** (stin.hr): online Church Slavonic dictionary work ([Slovo 74](https://hrcak.srce.hr/file/470872); [2025](https://hrcak.srce.hr/file/502868)), CroCyrHe Cyrillic heritage ([stin.hr](https://stin.hr/?p=11749)), journal *Slovo* on Hrčak |

### Education

**Edutorij** (CARNET) hosts the e-Škole digital educational content (DOS) and teacher-made materials, with no login. There are 90 DOS across 22 subjects for grades 5–8, plus 8 interdisciplinary ones; 47 are modular lessons and 43 interactive video lessons ([gov.hr](https://gov.hr/hr/digitalni-obrazovni-sadrzaji-kao-pomoc-u-ucenju/1096); [CARNET](https://www.carnet.hr/en/?p=8596)). More than 100 modules came out of the pilot ([dnevnik.hr](https://dnevnik.hr/vijesti/tech/objavljeno-vise-od-100-modula-digitalnih-obrazovnih-sadrzaja-kroz-pilot-projekt-e-skole---509750.html)). The licence is **CC BY-NC-SA 3.0 HR** per 2021 CARNET material, and a 2017 call describes them as CC-licensed OER ([2021 webinar](https://www.carnet.hr/wp-content/uploads/2021/09/Pouci-na-digitalni-nacin-uz-e-Skole-sadrzaje.pdf); [2017 call](https://os-tujevic-krivodol.skole.hr/wp-content/uploads/sites/1403/2024/02/CARNet-DOS-i-Edutorij-poziv-uciteljima-2017.pdf); [Edutorij](https://www.carnet.hr/en/?p=778)). The Edutorij URL and object count were not verified.

## Civic tech has thinned to Gong's platforms and solo developers

| Resource | URL | Holds | Licence | Status Dec 2026 |
|---|---|---|---|---|
| Code for Croatia (Kodiraj za Hrvatsku) | https://odd.codeforcroatia.org | NGO founded 2015, "affiliated to civil society organisation Gong"; runs Open Data Day Zagreb ([about](https://odd.codeforcroatia.org/about/); [CodeAcross 2015](https://odd.codeforcroatia.org/blog/2015/02/20/codeacross-2015-conference-report)) | — | Active in 2026: `open-data`, `popravi.to` (2026-05-30), `imamopravoznati-theme` (2026-02-10). Dormant: `jkan` (2024-05), `imamopravoznati` (2023-03). Data repos last touched about 2022: `imamopravoznati-tjv`, `PredizborniProgrami`, `open-register-status` ("Status otvaranja registara – 2017"), `putni-troskovi` (ministers' travel), `hbor-krediti` (HBOR loans), `naknade-saborskih-zastupnika` (MPs' pay since 2012), `opendataday`. `tools_for_civic_hackers` dead since 2015-02-19 ([org repos](https://api.github.com/orgs/codeforcroatia/repos?per_page=100&sort=pushed)) |
| **Imamo pravo znati** | https://imamopravoznati.org | Alaveteli FOI platform launched 2015; **4,000+ requests**, with published replies forming an open corpus of public-authority answers; paid "Pro" tier ([mySociety](https://www.mysociety.org/2017/10/10/croatia-gets-creative-with-alaveteli/); [about](https://imamopravoznati.org/help/about?locale=en); [Pro](https://imamopravoznati.org/pro?locale=en)) | — | Live |
| **Popravi.to** | https://popravi.to | FixMyStreet-style local problem reports, launched 2021 ([mySociety](https://www.mysociety.org/2021/11/09/now-croatians-can-pop-a-report-on-popravi/)) | — | Live; geolocated reports, all HR |
| Faktograf.hr | https://faktograf.hr | Gong fact-checking and government-promise tracking ([CredCatalog](https://credibilitycoalition.org/credcatalog/project/faktograf-hr)) | — | 403 to scripts |
| Gong / OGP | [OGP Results 2022–2024](https://www.opengovpartnership.org/wp-content/uploads/2025/05/Croatia_Results-Report_2022-2024_EN.pdf); [Action Plan](https://www.opengovpartnership.org/wp-content/uploads/2022/07/Croatia_Action-Plan_2022-2024_June_EN.pdf); [udruge.gov.hr](https://udruge.gov.hr/news/partnership-for-open-government-in-croatia-news-and-next-steps/6254) | Civil-society partner in OGP; OGP HR0027 fiscal transparency with Open Spending ([HR0027](https://opengovpartnership.org/members/croatia/commitments/HR0027)) | — | Live |
| Budget transparency | [IJF osvrt 125](https://www.ijf.hr/upload/files/file/osvrti/125.pdf); [CROSBI](https://www.bib.irb.hr/1203061); [IBP OBS 2023](https://internationalbudget.org/sites/default/files/country-surveys-pdfs/2023/open-budget-survey-croatia-2023-en.pdf) | IJF transparency rankings of counties, cities and municipalities (e.g. Nov 2021–Apr 2022). Croatia scored 64 and ranked 25th in OBS 2021, down 4 points. Hrvatska zajednica županija "Otvoreni proračun" county map ([TCN](https://total-croatia-news.com/destinations/destination-zagreb/zagreb-blog/find-out-how-your-county-spends-money-in-a-click/)); Marko Rakar state-budget treemap ([dnevnik.hr](https://dnevnik.hr/vijesti/hrvatska/hrvatska-napokon-ima-prikaz-proracuna-prilagodzen-gradzanima.html)) | — | Reports live |

Independent GitHub projects show which open data people actually reuse. **ZET GTFS leads** ([GitHub search](https://api.github.com/search/repositories?q=zet+gtfs)):

| Repo | What | Last push |
|---|---|---|
| vekejsn/zetRt | Realtime ZET Zagreb map with logging | 2026-12-16 |
| MatijaNovosel/zet-web | Live ZET vehicle tracking | 2026-12-10 |
| tramko/timetable | ZET GTFS timetable mirror ("Izvor: ZET d.o.o., Otvorena dozvola") | 2026-12-18 |
| BrunoAFK/zagreb_transit; knork-fork/zet-gtfs-backend; terdelic/GTFSRT_ZET_ARTICLE; Konzumik/zet; turbinica/zet-gtfs | ZET GTFS/GTFS-RT tools | Dec 2026 |
| provjeraHR/provjera-hr-mcp | MCP server for company data (Sudski registar, FINA RGFI, udruge, court notices) | 2026-10-27 |
| matijarma/havc-explorer | "Sredstva": HAVC funding-decision explorer | 2026-09-08 |
| shaxxx/dhmz-sea-temperature; Scallywer/ha-meteo-hr | Home Assistant DHMZ integrations | 2026 |
| vladimyr/peludna-prognoza | Pollen data CLI for Croatian cities | 2026-12-18 |
| FabioMandic/datathon_projekt | "Dobro mjesto": environment data per address (datathon, 2nd place) | 2026-11-23 |
| Nidzoki/geo-hr | Open-data analysis of Croatian cities | 2026-08-19 |
| viborccom/data | Data behind viborc.com data-journalism articles | 2021-06-22 (stale) |
| shaxxx/croatian-fiscalization-spec | Extracted fiscalisation specs | 2026-01-22 |
| api-evangelist/data-gov-hr, data-zagreb-hr | API profiles of both portals | 2026-10-29 |

The koronavirus.hr JSON API did not respond and is probably discontinued.

## International datasets add a Croatia filter to global collections

| Resource | URL | Croatian content | Licence | Status |
|---|---|---|---|---|
| data.europa.eu | [country=hr](https://data.europa.eu/api/hub/search/search?filter=dataset&facets=%7B%22country%22%3A%5B%22hr%22%5D%7D&limit=0) | 4,591 datasets | Per dataset | Live |
| Europeana | europeana.eu | 189,876 items | 80% PD | Live |
| **GBIF** | [API](https://api.gbif.org/v1/occurrence/search?country=HR&limit=0) | **1,698,799** occurrence records with country=HR | CC0 / CC BY / CC BY-NC per dataset | Live |
| **IRMCT Unified Court Records** | https://ucr.irmct.org; legacy https://icty.org | Since 1 Sep 2020: public ICTY/ICTR/Mechanism indictments, transcripts, decisions, judgements, evidence, hearing audio-video, e.g. Gotovina et al. (IT-06-90, Operation Storm); replaces ICR and JRAD ([launch](https://irmct.org/rw/node/8763); [guide](https://ucr.irmct.org/manuals/UCR_User_Guide.pdf); [Storm](https://www.irmct.org/fr/node/9540)) | Public | Live |
| OpenSanctions | https://www.opensanctions.org/countries/hr/ | Croatian PEPs, EveryPolitician-derived page, `hr_sabor` | Free non-commercial; commercial licence | Live |
| Kohesio | https://kohesio.ec.europa.eu/ | EU cohesion projects and beneficiaries in Croatia | Open | Live |
| Eurostat GISCO grids | [grids](https://ec.europa.eu/eurostat/web/gisco/geodata/grids) | 1 km population grid | Open | Live |
| EU INSPIRE Geoportal | inspire-geoportal.ec.europa.eu | All Croatian INSPIRE records | — | Live |
| Copernicus | dataspace.copernicus.eu | Sentinel, CLMS | Open | Live |
| IBP; OGP | see civic section | Budget surveys, action plans | — | Live |
| International transport databases | Transitland; Mobility Database | HŽPP, Autotrolej feeds | — | Live |

Listed but **not verified** in this research: Eurostat, World Bank (403 to curl), IMF, OECD, UNdata, ECB, ESS, EU-SILC, Eurobarometer, CORDIS, TED, strukturnifondovi.hr, EEA, Our World in Data, Kaggle and Wikidata. OpenCorporates coverage of Croatia is unconfirmed.

## The long tail: forums, Topoteke and hobbyist databases hold the fine grain

These are community and hobbyist sources, which are where details like ZET fleet histories live. Tags: **[V]** content read on 2026-12-19; **[L]** live and title matched, content not read in depth; **[B]** blocked to bots; **[D]** dead or repurposed.

### Transport: zeljeznice.net and autobusi.org are the ZET knowledge bases

**zeljeznice.net** [V] (https://www.zeljeznice.net/forum/) is an Invision forum online since 2005. It calls itself "najaktivnija stranica željezničke tematike u jugoistočnoj Europi". It is free to read, but registration unlocks "some hidden subforums which are extremely popular". When checked it had **428 users online in the last 24 h** ([forum](https://www.zeljeznice.net/forum/)). Its navigation also offers **"Signal"** (train positions, delays, passenger reports) and the tools "Mapper", "Peron" and "OVR". An English/German section needs no registration. It covers all of Croatia and ex-YU from the 1860s to today.

Post counts per section on 2026-12-19:

| Section | Posts |
|---|---|
| **Tramvaji u Zagrebu** (tram vehicles, infrastructure, operations, and **Autobusi ZET-a**), Zagreb 45.813, 15.978 | **141,384** |
| Infrastruktura | 78,891 |
| Putopisi (trip reports) | 66,217 |
| Razno / Kupnja-prodaja | 66,179 |
| Fotografija i galerije | 62,772 |
| Lokomotive HŽ (JŽ): diesel, electric, steam | 55,843 |
| Putovanje hrvatskim željeznicama | 41,562 |
| Motorni vlakovi | 35,073 |
| Željeznice izvan Hrvatske incl. BiH | 28,098 |
| Uskotračne željeznice (HR, BiH, ME, MK, SI, RS) | 25,041 |
| Crna kronika (accidents) | 24,507 |
| Vagoni | 16,040 |
| Modelarstvo | 15,276 |
| **Tramvaji u Osijeku** (45.554, 18.695) | 13,975 |
| Priče i zanimljivosti iz davne i nedavne prošlosti | 13,657 |
| Simulatori | 12,570 |
| Cestovni promet | 12,049 |
| Tračnički gradski prijevoz u inozemstvu | 10,150 |
| Tramvaji u ostalim gradovima HR/ex-YU | 6,993 |
| Žičare i uspinjače (incl. Zagreb Uspinjača, Sljeme cable car) | 5,824 |
| Filmovi | 5,571 |
| Pomorski i riječni promet | 4,979 |
| Zračni promet | 3,897 |
| Integrirani prijevoz putnika | 332 |

**autobusi.org** [V] (https://autobusi.org/forum/index.php) is an SMF forum on buses and urban transport with **380,614 posts in 6,184 topics by 3,727 members**, active on the day of checking and free to read ([forum](https://autobusi.org/forum/index.php)). Its boards: **ZET, Zagreb 73,606 posts** (sub-boards Tramvaji-ZET, a photo archive and **Vozni park** fleet lists); Autotrolej Rijeka 35,479 (45.327, 14.442); Promet Split 23,951 (43.508, 16.440); Libertas Dubrovnik 5,395 (42.650, 18.094); other cities 7,008 (Pulapromet, JGP Šibenik, GPP Osijek, Liburnija Zadar); **"Retro kutak"** with old bus photos and data from Croatia and ex-YU; and manufacturer sections. For ZET the two forums complement each other: zeljeznice.net for trams, infrastructure and history, autobusi.org for the bus fleet and line changes.

| Resource | URL | Holds | Coverage | Status |
|---|---|---|---|---|
| Topoteka Hrvatski željeznički muzej [L] | https://crorailways.topoteka.net/ | Crowd-sourced railway-history photos and documents | All HR | Live |
| Transphoto [V] | https://transphoto.org/city/70/ (Zagreb = city 70) | Vehicle-by-vehicle tram database and photos, e.g. a Končar TMK 2200 built 2009, Dubrava depot, line 4 in Aug 2025 ([vehicle 198358](https://transphoto.org/vehicle/198358/)) | Zagreb; Osijek page ID not found | Live |
| UrbanRail.net Zagreb [V] | https://www.urbanrail.net/eu/hr/zagreb/zagreb.htm | Tram network map and history | Zagreb | Live |
| RailPictures.Net; Bahnbilder.de; Drehscheibe-Online [L] | [RailPictures 213825](https://www.railpictures.net/photo/213825) (ZET TMK 2200 #2252); https://www.bahnbilder.de/; https://www.drehscheibe-online.de/startindex2.php | ZET and HŽ photos; German forum | HR | Live |
| Railfaneurope.net Croatia [B/D?] | http://www.railfaneurope.net/list/croatia.html | Links and fleet lists ([Wayback 2026-06-08](http://web.archive.org/web/20260608023559/http://www.railfaneurope.net/list/croatia.html)) | HR | No response |
| Parenzana [L] | https://www.parenzana.net/ | Former Trieste–Koper–Poreč narrow-gauge line (1902–1935), now a trail | Trieste (45.65, 13.78) to Poreč (45.227, 13.595) | Live |
| Croatian Aviation [V] | https://croatianaviation.com/ | Enthusiast aviation news with sections per airport (Brač, Dubrovnik, Osijek, Pula, Rijeka, Split, Zadar, Zagreb) and airline, "Analize", "AvGeek vodič", trip reports | HR airports | Active |
| EX-YU Aviation News [V] | https://www.exyuaviation.com/ | Ex-YU aviation news; "EX-YU Vintage" (e.g. JAT B707, 1983) | Ex-YU | Active |
| Pomorac.net [B] | https://www.pomorac.net/ | "Forum za Pomorce" (seafarers) ([Wayback 2026-11-13](http://web.archive.org/web/20261113184136/http://www.pomorac.net/)) | — | HTTP 503; probably alive but unreliable |
| Ferry Site; Fakta om Fartyg [L] | https://www.ferry-site.dk/; https://www.faktaomfartyg.se/ | Ship-by-ship histories of Jadrolinija, Lošinjska plovidba and others. Jadrolinija's own figures: 58 ships today, peak of 65 ships on 101 lines in 1958 ([Jadrolinija](https://www.jadrolinija.hr/hr/tvrtka)) | Adriatic | Live |
| PALUBA [V] | https://www.paluba.info/smf/ | Ex-YU military and naval forum (mostly Serbian): "Destroyer Split" (July 2026), "Tenk M-84" (22,121 posts in its armoured board), "Sastav JNA do 1988" | Ex-YU | Active |
| ADRIREEF [L] | [ESSD 13, 1905](https://essd.copernicus.org/articles/13/1905/2021/) | Interreg database of 285 natural reefs, artificial reefs and wrecks, with WebGIS | Adriatic | Published 2021 |
| Dive-wreck lists | [dalmatia.hr](https://www.dalmatia.hr/diving/); [istra.hr](https://www.istra.hr/index.php/en/experience/sports-and-outdoor/diving/shipwrecks) | Baron Gautsch, Coriolanus, Vassilios and others | Dalmatia, Istria | Live. wrecksite.eu returned 404 |

No community archive of old timetables was found. The following do not exist (no DNS): tramvaji.hr, vozni-red.com, kolodvori.hr, lujzijana.hr, aviacija.hr, croatiarail.net, hzm.hr. No site covers the old roads Lujzijana, Karolina or Jozefina.

### Local history: the Topoteka network is the natural map layer

**At least 32 Croatian Topoteke are live.** Each is a free, volunteer-contributed, geotagged archive of old photos, documents and postcards for one town or theme. All are indexed with a map on [topothek.at](https://www.topothek.at/en/). Prelog's, for example, aims to "breathe life into old photographs, documents, postcards…" and is paired with the Facebook group "Stare fotografije Preloga" ([Prelog](https://prelog.topoteka.net/); [news](https://www.topothek.at/en/2020/09/hr-prelog-br-topotheque-online/); [Ivanić-Grad](https://www.topothek.at/en/2025/04/hr-ivanic-gradbrtopotheque-online/)). Item counts per Topoteka were not extracted.

| Subdomain (https://X.topoteka.net) | Title / scope | Location |
|---|---|---|
| prelog | Topoteka Prelog | 46.335, 16.615 |
| ivanic | Ivanić-Grad | 45.708, 16.396 |
| bjelovar | Bjelovar | 45.898, 16.842 |
| cazma | Svakodnevica čazmanskog kraja | 45.749, 16.614 |
| dubrovnik | Dubrovnik | 42.650, 18.094 |
| rijeka | Rijeka | 45.327, 14.442 |
| vukovar | Vukovar | 45.351, 19.002 |
| ilok | Ilok | 45.222, 19.377 |
| lika | Lika | Gospić area, 44.546, 15.374 |
| podravina | Podravina | Koprivnica area, 46.163, 16.833 |
| medjimurje | Međimurje | Čakovec area, 46.384, 16.433 |
| zagrebcentar | Zagreb povijesni centar | 45.813, 15.978 |
| podsused | Podsused, Zagreb | 45.81, 15.83 |
| marijabistrica | Marija Bistrica | 45.98, 16.11 |
| krapinsketoplice | Krapinske Toplice | 46.093, 15.840 |
| svkz | Sveti Križ Začretje | 46.08, 15.91 |
| lekenik | Lekenik | 45.583, 16.212 |
| starigrad | Starigrad | Ambiguous: Starigrad-Paklenica or Stari Grad (Hvar) |
| osijek-tvrdja | Osijek – Tvrđa | 45.560, 18.700 |
| split-vatra-voda | Split – vatra – voda | 43.508, 16.440 |
| dolinaneretve | Dolina Neretve | 43.05, 17.65 |
| vinkovacke-jeseni | Vinkovačke jeseni (festival) | 45.288, 18.805 |
| elektroslavonija | Elektroslavonija (power-utility history) | Osijek |
| kulturna-bastina-istocne-hrvatske | Kulturna baština Istočne Hrvatske | Slavonia |
| hrvatskoproljece | Hrvatsko proljeće (1971 movement) | Thematic |
| crorailways | Hrvatski željeznički muzej | Thematic, all HR |
| unizg / unizd / unizd-sms | University of Zagreb, University of Zadar | Thematic |
| they-live-zagreb / they-live-rijeka | Student-life history | Zagreb, Rijeka |
| hrvatiubih | Društvo za DTKB (Croats in BiH) | BiH |
| hrvatisrbija | Intangible heritage of Croats in Vojvodina | Serbia |

| Resource | URL | Holds | Location | Status |
|---|---|---|---|---|
| Društvo prijatelja vrgorske starine [V] | https://vrgorskestarine.hr/ | Association founded 2018: "Vrgorska povijest", "Baština i starina", "Izdanja"; collects pre-1945 photos and postcards ([postcard project](https://vrgorskestarine.hr/2025/10/31/u-potrazi-za-starim-razglednicama-vrgorca/)) | Vrgorac 43.205, 17.372 | Active (Oct 2025) |
| Istria on the Internet [B] | https://www.istrianet.org/istria/ | Large diaspora compendium on Istrian history, people, places, genealogy | Istria ≈45.2, 13.9 | mod_security blocks bots |
| Istrapedia [V] | https://www.istrapedia.hr/hr/ | See encyclopedias (semi-community) | Istria | Active |
| The Gomirje Chronicle [V] | https://sites.google.com/site/thegomirjechronicle/home | Gomirje and its Serbian Orthodox community: documents of 1538, 1551, 1604; 400-year-old monastery; names list; ancestry guide; gallery | 45.36, 15.13 | Live |
| Moslavačka gora [V] | https://sites.google.com/site/moslavackagora/pocetna | Maps, chapels, springs, lakes, streams, geological sites, mountain hut; linked from HPS | ≈45.62, 16.65 | Live |
| Società di Studi Fiumani [L] | https://www.fiume-rijeka.it/ | Rome-based Fiuman exile society and archive-museum (Italian) | Rijeka | Live |
| Tragom hrvatske baštine [V] | https://bastina.hr/ | Folklore, customs, local heritage, focused on Bakar, Matulji, Novi Vinodolski, Opatija, Rijeka, Viškovo | Primorje-Gorski Kotar | Active (14 Dec 2026) |
| Šćitaroci library [L] | https://scitaroci.hr/ | Full PDF monographs: "Dvorci i perivoji Krapinsko-zagorske županije" (2007, 343 pp.) ([PDF](https://scitaroci.hr/wp-content/uploads/2017/04/4-1_Dvorci_i_perivoji_Krapinsko-zagorske_zupanije_2007.pdf)); encyclopedia of the castles of Hrvatsko zagorje (2017) ([PDF](https://scitaroci.hr/wp-content/uploads/2018/03/dvorci_encikl.hrv_.zagorja_scitaroci_2017.pdf)) | Hrvatsko zagorje | Live |
| GCatholic Croatia [L] | https://gcatholic.org/dioceses/country/HR.htm | Every Catholic diocese, cathedrals, basilicas, shrines, churches, many with coordinates | All HR | Live |
| Pula fortifications | [unipu thesis](https://repozitorij.unipu.hr/islandora/object/unipu:4051/datastream/PDF); [pulainfo](https://pulainfo.hr/where/pulas-fortifications-impressive-sights-waiting-to-be-discovered/) | More than 300 Austro-Hungarian forts in three rings, documented in open theses | Pula | No community site |
| ZagrebNet + blog (Muzej grada Zagreba) | https://zagrebnet.mgz.hr/; [blog: Vlaška](https://blog.zagrebnet.mgz.hr/?p=1705) | Digitised photos and postcards; street-history posts (Vlaška, Cesarčeva) | Zagreb | Live |
| Croatian History (Žubrinić) [V] | https://www.croatianhistory.net/ | Single-author site since 1995: Glagolitic script, Latinists, Dubrovnik, Croats in BiH, inventors (Penkala, cravat, parachute, dactyloscopy), Bošković | All HR | Updated Dec 2025 |
| CROWN [L] | https://croatia.org/ | Diaspora portal with a long article archive | — | Live |
| Hrvatski povijesni portal; Povijest.hr [L] | https://povijest.net/hpp/; https://povijest.hr/ | History-learning e-journal; popular history | — | Live |

Dead or empty: dvorci.hr (only a default "Hello world" post), burgovi.com (no DNS, no Wayback), and kastela.org (now redirects to portal.hr; [Wayback 2026-06-23](http://web.archive.org/web/20260623182831/https://www.kastela.org/)). Russ Rowlett's lighthouse directory (ibiblio.org/lighthouse/hrv.htm) returns 404, as does the old unc.edu path; lighthousedirectory.com is parked; lightphotos.net is bot-blocked. Village "stare fotografije" work lives mainly in closed Facebook groups, e.g. Split kroz povijest and Stare fotografije Janjine ([TCN](https://total-croatia-news.com/destinations/destination-split/split-blog/tell-me-something-about-split/split-in-history-a-walk-down-memory-lane/); [dnevnik.hr](https://dnevnik.hr/vijesti/hrvatska/novi-fenomen-na-facebooku---275845.html)). The same goes for urbex: Avantouristi and Croatia Infiltration are on Instagram and Facebook, and abandonedin360.com's map is paywalled ([Novi list](https://www.novilist.hr/?p=1424537)).

### Genealogy, war victims and memorial databases

| Resource | URL | Holds | Location | Status |
|---|---|---|---|---|
| Acta Croatica [V] | https://www.actacroatica.com/hr/ | "Millions of mentions of people in historical documents": "Pronađi pretka", "Istraži prezime i ime", "Sačuvaj sjećanje"; partners with Mondonomo. More than 200,000 surname descriptions per a third-party summary ([vectree](https://vectree.io/pdf/c/acta-croatica)) | All HR | Live |
| prezime.net [D] | — | Formerly a database of 90,000+ surnames ([genealogylinks](https://www.genealogylinks.net/europe/croatia/index.html)); now redirects to mondonomo.ai/names/HR ([Wayback 2021-03-12](http://web.archive.org/web/20210312235617/http://www.prezime.net/)) | — | Dead |
| imehrvatsko.net [D?] | — | Cloudflare "DNS points to prohibited IP" ([Wayback 2016-12-09](http://web.archive.org/web/20161209081349/http://www.imehrvatsko.net:80/)) | — | Dead |
| Hrvatsko rodoslovno društvo "Pavao Ritter Vitezović" [L] | https://www.rodoslovlje.hr/ | Genealogical society | — | Live |
| ExYuGenealogy [B] | https://exyugenealogy.net/ | Ex-Yu genealogy community and links | — | 429 |
| **JUSP Jasenovac name list** [V] | https://www.jusp-jasenovac.hr/Default.aspx?sid=6284 (search sid=7618) | "Poimenični popis žrtava KL Jasenovac 1941–1945", searchable, with breakdowns: Serbs 47,627 (12,683 children), Roma 16,173, Jews 13,xxx (truncated in extract) | 45.267, 16.913 | Live |
| HMDCDR | https://centardomovinskograta.hr/ | Croatian Homeland War memorial-documentation centre; hmdcdr.hr has no DNS | — | Live |
| MCDRVU | https://mcdrvu.hr/ | Memorijalni centar Domovinskog rata Vukovar | Vukovar | Live |
| **Documenta "Ljudski gubici u Hrvatskoj 1991–1995"** [B] | https://documenta.hr/ | Named list of war victims; reported total 22,211 ([RSE](https://www.slobodnaevropa.org/a/hrvatska-ljutski-gubici/28976312.html)); county PDFs, e.g. Dubrovnik-Neretva 2023 ([PDF](https://documenta.hr/wp-content/uploads/2023/12/documenta_dubrovnik_2023_fin.pdf)) and Karlovac 2024 ([PDF](https://documenta.hr/wp-content/uploads/2024/06/documenta_kz_zrtve_2024-1.pdf)) | Per county | 403 to bots |
| domovinskirat.hr [V] | https://domovinskirat.hr/ | Individual blog: heroes, battles, units, crimes, RSK drones and improvised weapons; "MEMBERSHIP" section | — | Active |
| **Znaci.org** [V] | https://znaci.org/ | Volunteer WWII library: Biblioteka, Dokumenti, Nemački dokumenti, Odrednice, Fotogalerija, NOB poetry, "Na današnji dan"; full books such as Strugar's "Jugoslavija 1941–1945" and the NOB chronology | All Yugoslavia | Live |
| Vojska.net [V] | http://www.vojska.net/ | WWI and WWII, armed forces, biographies, units in Yugoslavia 1941–45 (e.g. "German army battalions in Yugoslavia"); EN/HR/SR/BS | — | Static since 2013-09-08; HTTPS certificate broken, use http |
| Axis History Forum [B] | https://forum.axishistory.com/ | NDH and Yugoslavia subforum | — | Cloudflare |

No Croatian-language genealogy discussion forum, WWI casualty database (beyond ANNO's Verlustlisten) or Bleiburg victim database (pbv.hr has no DNS) was found. croatiangenealogy.com does not resolve, and the Ancestry Croatia board returned 403.

### Nature, outdoors, weather and science hobbies

| Resource | URL | Holds | Access | Status |
|---|---|---|---|---|
| **HPS** [V] | https://www.hps.hr/ | Interaktivna planinarska karta (/karta/); Registar putova i markacista (info.hps.hr/putovi/); hut list (/info/planinarske-kuce/); badge circuits (/info/planinarske-obilaznice/popis/) incl. Hrvatska planinarska obilaznica, Velebitski planinarski put, Planinarska obilaznica Dinara; E6 and E12 paths; Planinarski leksikon; **Hrvatski planinar** all issues since 1898 (/hrvatski-planinar/svi-brojevi/) with a bibliography of more than 25,000 records ([DFest PDF](https://dfest.nsk.hr/2021/wp-content/uploads/2021/05/5_Caplar_Alan.pdf)) | Free | Live |
| Hribi.net [L] | https://hr.hribi.net/ | Slovenian peaks and routes database with Croatian summits | Free | Live; sigurnestaze.hr also linked by HPS |
| Plezanje.net [L] | https://www.plezanje.net/ | Climbing topos incl. Croatian crags | Free | Live. TheCrag is bot-blocked |
| speleologija.hr [V] | https://speleologija.hr/ | "Hrvatski speleološki poslužitelj": history, publications, "Popis najvećih špilja", club directory | Free | Live |
| speleo.hr | https://www.speleo.hr/ | Hrvatski speleološki savez | — | Live. The national Katastar speleoloških objekata is not public; excerpts are on Bioportal; about 3,400 objects reported versus up to 10,000 explored ([HAOP brochure](https://www.haop.hr/sites/default/files/uploads/publications/2021-12/Brosura%20-%20Skriveno%20bogatstvo%20Hrvatske_1.pdf)) |
| **Crometeo** [V] | https://crometeo.hr/ | **900+ volunteer and partner stations** (temperature, humidity, pressure, wind, gusts, rain every 5–15 min), radar, forecasts, webcams; all geolocated | **Public read-only JSON API**, OpenAPI at /api/openapi.json, rate-limited. Bulk download, reuse and commercial use need written permission; no AI training ([llms.txt](https://crometeo.hr/llms.txt)) | Live; link, don't mirror |
| Pljusak.com [V] | https://www.pljusak.com/ | Amateur station map with regional maps (Zagreb, Slavonia, Istria/Kvarner, Rijeka, Zadar, Šibenik, Split, Dubrovnik, Lika/Gorski kotar), radar, lightning, ships, "Dodaj svoju postaju" | Free | Live |
| Meteoadriatic [L] | https://www.meteoadriatic.net/ | High-resolution Adriatic forecasts | Free | Live |
| Meteo-info.hr forum [B] | — | Weather forum | — | Cloudflare |
| zvjezdarnica.com [D, temporary] | — | National astronomy portal: "novi web u izradi" ([Wayback 2026-04-01](http://web.archive.org/web/20260401210827/https://www.zvjezdarnica.com/)) | — | HTTP 503 |
| Zvjezdarnica Višnjan [V] | https://astro.hr/ | 50-year non-profit, asteroid and NEO astrometry | — | Live; 45.276, 13.722 |
| **cromushrooms.eu** [V] | https://www.cromushrooms.eu/ | **2,866 species**, taxonomy, filter-based ID, genus keys, articles, PDF Red Book of Croatian fungi ([PDF](https://www.cromushrooms.eu/files/crvenaknjigagljiva.pdf)) | Free | Live |
| Flora Croatica Database [L] | https://hirc.botanic.hr/fcd/ | National flora database | Free | Live |
| Udruga BIOM | https://www.biom.hr/ | Bird conservation NGO | — | Live. ptice.hr is empty; observation.org and iNaturalist are bot-blocked |

Not found: a Croatian birding database, a fungi forum (gljive.hr and mikoloskodrustvo.hr do not resolve), an amateur earthquake site, and a dive-site database (ronjenje.hr is dead since 2013; diving.hr does not resolve).

### Urban, monuments, cemeteries

| Resource | URL | Holds | Status |
|---|---|---|---|
| **Spomenik Database** [V] | https://www.spomenikdatabase.org/ | "The Monumental History of Yugoslavia": interactive map with condition notes ([map](https://www.spomenikdatabase.org/map-directory)); digital library including *Putovima Revolucije – Hrvatska* (1979) and a catalogue of destroyed anti-fascist monuments in Croatia 1990–2000 ([photobooks](https://www.spomenikdatabase.org/photobooks)). About 3,000 partisan monuments were destroyed in the 1990s ([Novi list](https://www.novilist.hr/?p=65439)) | Live |
| KD Kozala [V] | https://kd-kozala.hr/ | "Tražilica pokojnika" and "Raspored sahrana" for Kozala, Trsat, Zamet, Drenova and other Rijeka cemeteries | Live |
| Gradska groblja Zagreb [V] | https://www.gradskagroblja.hr/ | Mirogoj, Miroševac, Markovo polje, crematorium, funeral schedule; no deceased search found (/trazilica-pokojnika returns 404) | Live |
| Lovrinac (Split) | https://lovrinac.hr/ | Company site; no search confirmed | Live |
| Find a Grave [L] | https://www.findagrave.com/ | Includes Croatian cemeteries; BillionGraves is Cloudflare-blocked | Live |
| SkyscraperCity Hrvatska [B] | https://www.skyscrapercity.com/forums/hrvatska.1036/ | Main urban-development community | Bot challenge (202) |
| DAZ Zagreb architecture guide | [PDF](https://www.d-a-z.hr/files/file/Novosti/_2017/DAZ-vodic-eng-2017_web.pdf) | Free English pocket guide to 20th-century Zagreb architecture | Live |
| Architectuul [L] | https://architectuul.com/ | Crowd-sourced architecture database with Yugoslav modernism | Live |

No community street-name history site for Zagreb was found: mojzagreb.info is a news portal, and stari-zagreb.com does not resolve.

### Technology, music, film, sport, elections, collecting

| Resource | URL | Holds | Status |
|---|---|---|---|
| Peek&Poke [L] | https://www.peekpoke.hr/ | Rijeka volunteer computer museum since 2007: 7,000+ items incl. the Orao school computer (built in Varaždin), Digitron calculators, 60+ Apple machines ([Index.hr](https://www.index.hr/magazin/clanak/hrvatski-muzej-koji-je-odusevio-i-apple-slavi-deset-godina/995564.aspx)) | Live |
| HRS (hamradio.hr) [V] | https://www.hamradio.hr/ | Amateur radio: documents, QSL service, *RadioHRS*, camps | Live |
| terapija.net [V] | http://www.terapija.net/ | Music and film webzine since the early 2000s, large review and interview archive ("povijest bolesti") | Active; HTTP only |
| Ziher.hr [L] | https://www.ziher.hr/ | Music and culture portal | Live |
| Hrvatska e-diskografija (IEF DISKOGRAF) | [IEF announcement](https://www.ief.hr/en/news-diskograf/croatian-e-discography-database-published/) | 78-rpm shellac records by Zagreb labels Edison Bell Penkala, Elektroton, Jugoton, 1927 to the late 1950s | Database URL unresolved; diskograf.ief.hr has no DNS |
| Yugopapir [L] | https://www.yugopapir.com/ | Serbian blog scanning ex-YU magazines, much Croatian pop culture | Live |
| **hrfilm.hr** [V] | https://hrfilm.hr/ | "Baza HR kinematografije – igrani film": Croatian feature films with cast and crew, browsable by director, producer, cinematographer; English version; run by HFS / Kino Tuškanac | Live |
| NumizmatikaNET [V] | https://numizmatika.net/ | Coins, banknotes, orders, insignia; **"Besplatna knjižnica"**, forum, classifieds, "Slavonski banovci", Compendium Numismaticum | Live; Hrvatsko numizmatičko društvo at https://hnd.hr/ |
| **Electoral Geography 2.0** [V] | https://www.electoralgeography.com/new/en/countries/c/croatia | Maps of Croatian elections and referendums from the 1990s to the 2024–25 presidential, incl. the 2012 EU referendum | Live |
| Psephos [B] | [Wayback 2026-08-17](http://web.archive.org/web/20260817082745/http://psephos.adam-carr.net/countries/c/croatia/) | Adam Carr's election archive | No response |
| hrnogomet.com [D] | [Wayback 2025-12-13](http://web.archive.org/web/20251213073634/http://hrnogomet.com/) | The main Croatian football statistics site, **offline in 2026** (DNS fails); eu-football.info is the international alternative ([eu-football.info](https://eu-football.info/)) | Dead |

No active retro-computing forum (retro.hr last archived 2021), stamp community (filatelija.hr is a shop) or RSSSF Croatia page (kroa-hist.html returns 404) was found.

### General forums and wikis

| Resource | URL | Status |
|---|---|---|
| forum.hr [B] | https://www.forum.hr/ | Alive behind Cloudflare; subforums (history, traffic/ZET, cities) need manual browsing |
| forum.index.hr [D] | [Wayback 2012-08-25](http://web.archive.org/web/20120825130203/http://www.forum.index.hr:80/) | No DNS |
| HercegBosna.org forum [B] | https://www.hercegbosna.org/forum/ | Cloudflare |
| osijek031.com | — | News portal with an unexplored "Arhiva Foruma" |
| Wikivoyage hr | [Incubator Wy/hr](https://incubator.wikimedia.org/wiki/Wy/hr?goto=mainpage) | Not a live project |
| Wikizvor; OSM wiki Croatia | hr.wikisource.org; wiki.openstreetmap.org/wiki/Croatia | Live |

Candidates checked and rejected, so they need not be re-researched: brodovi.hr (boat shop), samoborcek.hr (bus company), mojzagreb.info, zagrebancija.com and osijek031.com (news portals), jugoslavija.hr (empty WordPress), numizmatika.hr (dealer), krilo.hr (ferry operator), fortifikacije.hr (Šibenik fortress operator), arhitektura.hr (firm), galaksija.hr (magazine, not the Galaksija computer) and zone-2000.net (hijacked by spam, formerly linked from HPS). No DNS on 2026-12-19: planinarenje.hr, likaonline.hr, forum.pljusak.com, forum.meteoadriatic.net, pulaforts.com, utvrde.hr.

## Dead, moved and unreachable addresses

Recording failures prevents the catalogue from repeating stale links found in older literature.

| Type | Addresses |
|---|---|
| No DNS / timeout, city data subdomains | data.osijek.hr, data.gradosijek.hr, data.split.hr, data.pula.hr, opendata.pula.hr, data.zadar.hr, data.varazdin.hr, data.karlovac.hr, data.dubrovnik.hr, data.sibenik.hr, data.koprivnica.hr, data.virovitica.hr, otvorenipodaci.rijeka.hr |
| No DNS, national (some may be wrong guesses, esp. registri.uprava.hr and rsv.fina.hr) | eojn.nn.hr, registri.uprava.hr, banovac.mfin.hr/rnoprt, rszp.gov.hr, rsv.fina.hr, registar-koncesija hosts, data.dzs.hr, gtfs.hzpp.hr, sudska-praksa.csp.vsrh.hr, otvoreni.proracun.zagreb.hr, proracun.rijeka.hr, otvoreni.proracun.split.hr |
| NXDOMAIN, heritage | arhinet.arhiv.hr (ARHiNET), kultura.hr (Hrvatska kulturna baština), emuzej.hr, register.min-kulture.hr, filmskiarhiv.havc.hr, www.dari.hr, hmdcdr.hr (moved), hrvatski-povijesni-atlas.hr (no connection) |
| 404 | rijeka.hr open-data page, varazdin.hr/otvoreni-podaci, koprivnica.hr/otvoreni-podaci, pula.hr/zadar.hr/karlovac.hr otvoreni-podaci, dubrovnik.hr/otvoreni-podaci (200 but "Stranica nije pronađena"), rgfi.fina.hr root, iszz.azo.hr/iskzl/api/, narodne-novine.nn.hr/api/, rgi.dgu.hr/rgiapp/, www.hrt.hr/arhiv, ibiblio lighthouse page |
| Suspended / repurposed | javna-nabava.info, prezime.net → mondonomo.ai, kastela.org → portal.hr, sumari.hr → Google Sites, dvorci.hr (empty), ptice.hr (empty), zvjezdarnica.com (rebuild), hrnogomet.com (gone) |
| Orphaned publishers on data.gov.hr | MZOE 61, HAOP 36, MGIPU Zavod za prostorni razvoj 20, SDURDD 10, former Uredi državne uprave |

## Conclusion

The question was whether a list already exists. It does not, and the reason is structural rather than accidental. Croatia's open resources split along institutional lines that no single body crosses. MPUDT's portal does not track heritage. NSK's lists stopped around 2017 and never covered geodata. The NLP community curates superbly for itself. The enthusiasts who know ZET's fleet history live on forums that no official catalogue would link. The data that would most benefit from a cross-domain index is also the data that changed most recently: DGU's open bulk geodata (2023–24), free LiDAR (May 2024), the HVD section (2025) and the ARHiNET-to-HAIS gap since 2020. Lists built before 2023 now steer users wrongly. This project should treat **status and date as first-class fields**, because dozens of the addresses checked had moved, died or blocked bots.

For the planned map, the strongest geolocatable layers come from different worlds and should be shown as distinct strata rather than blended. Official polygons come from DGU (admin units, cadastral municipalities, the census grid). Institutional points come from data.gov.hr publishers, regional archives and museums. City portals cover Zagreb and Rijeka. Community points come from 32+ Topoteke, crometeo stations, Popravi reports, GCatholic churches and Spomenik monuments. The ZET and HŽ forums are best placed as city- and network-level pins carrying post counts. Three blind spots deserve flagging on the page as invitations rather than omissions: audiovisual archives (HRT, film), Dalmatia's thin open-data presence (Split 3 datasets, Zadar none, Splitsko-dalmatinska absent), and Croatian speech data (Common Voice is effectively empty). Several bot-blocked giants (forum.hr, SkyscraperCity, digitalna.nsk.hr licence terms) still need a manual browser pass before their entries can be completed.
