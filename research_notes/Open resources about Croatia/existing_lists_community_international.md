# Existing curated lists, Croatian civic-tech/community projects, and international datasets covering Croatia

Research date: 2026-12-19. Activity dates for GitHub repos come from the anonymous GitHub REST API (`pushed_at` / commit log) on that date. HTTP status checks (curl, following redirects) were also run that day. "200" means the site answered; it does not mean the site is actively maintained.

## Does a curated list of open resources about Croatia already exist, and is it complete and current?

### Takeaway
No comprehensive, maintained "awesome list" of Croatian open data, digital libraries and documents turned up. The nearest candidates cover only part of the field:
- Code for Croatia's `open-data` repo: a dataset dump that one scraper still updates each month, with a short "other resources" list.
- `vblazenka/awesome-croatia`: covers culture, meetups and tech, not data.
- Domain lists for NLP: ACL Wiki and the CLARIN.SI K-centre FAQ.
- Registry views such as re3data (only 5 HR entries), OpenDOAR/Sherpa and the data.europa.eu country factsheet.

The gap is real, so starting fresh is justified. These lists are worth harvesting as seeds.

### Cited Findings
**General "awesome" lists**
- `vblazenka/awesome-croatia`: "A curated list of things that show the awesome side of Croatia". 37 stars, no license, last push 2026-04-02. Covers videos, articles, meetups and workshops, not datasets. Its GitHub Pages URL vblazenka.github.io/awesome-croatia returns 404. — [GitHub API](https://api.github.com/repos/vblazenka/awesome-croatia); [ecosyste.ms summary](https://awesome.ecosyste.ms/projects/github.com%2Fvblazenka%2Fawesome-croatia)
- Forks and look-alikes are all small or stale:
  - `bluebluuiza/croatia` is a 2026 copy of the same list with 0 stars.
  - `favicode/awesome-croatia` was last pushed in 2019.
  - `awelist/awesome-croatia-travel` (2026-12-07, 1 star) is travel only.
  - `thak123/awesome-sentiment-croatian` was last pushed in 2023.
  — [GitHub search API "awesome croatia"](https://api.github.com/search/repositories?q=awesome+croatia)
- The GitHub topic `croatia` exists. It mixes Home Assistant integrations, transit apps and so on, and is not curated. — [github.com/topics/croatia](https://www.github.com/topics/croatia)

**Code for Croatia open-data repo (the closest thing to a community data catalogue)**
- `codeforcroatia/open-data`: "Croatia open data repository (Open Data HR)". Unlicense, 14 stars, last push 2026-12-01. Recent commits are automated monthly snapshots of the "tjv" list (tijela javne vlasti, i.e. public authorities): "Adding tjv csv snapshot" on 2026-10-01, 2026-11-01 and 2026-12-01. — [GitHub API commits](https://api.github.com/repos/codeforcroatia/open-data/commits)
- The repo holds about 34 dataset folders in the Frictionless Data Package format, including:
  - `adm_granice_gradovi_opcine`, `djecji_vrtici`, `skole`
  - `financiranje_izbora`, `redovno_financiranje_stranaka`, `politicke_funkcije`
  - `registar_drzavne_imovine`, `stvarni_vlasnici`, `strukturni_fondovi_projekti`
  - `trziste_nekretnina_rh`, `registar_farmi`, `tijela_javne_vlasti`
  - `potpora_ocuvanje_radnih_mjesta_covid-19`, `kvaliteta_goriva`, `turisticke_zajednice`
  — [GitHub API contents](https://api.github.com/repos/codeforcroatia/open-data/contents)
- Its README "Other open data resources" section lists only 4 links: a box.com folder, a Socrata "code-for-croatia" catalog, data.zagreb.hr and data.gov.hr. It points to a JKAN portal at data.codeforcroatia.org. — [README](https://github.com/codeforcroatia/open-data/blob/master/README.md)
- The JKAN portal (`codeforcroatia/jkan`, MIT) was last pushed 2024-05-13. data.codeforcroatia.org still returns 200, but its login depends on a Heroku gatekeeper (gatekeeper-cfc.herokuapp.com). — [GitHub API](https://api.github.com/repos/codeforcroatia/jkan); [data.codeforcroatia.org/datasets](https://data.codeforcroatia.org/datasets/)

**Domain-specific lists (NLP and language resources)**
- ACL Wiki "Resources for Croatian" lists corpora, tools and institutions (e.g. IHJJ). — [ACL Wiki](https://www.aclweb.org/aclwiki/Resources_for_Croatian)
- The CLARIN.SI K-centre FAQ for Croatian says "The main point for archiving and downloading Croatian language resources is the repository of CLARIN.SI". — [CLARIN.SI FAQ4Croatian](https://www.clarin.si/info/k-centre/faq4croatian/)
- More resource pages:
  - FF Zagreb's "računalni resursi" page. — [FFZG ZZL](https://www.ffzg.unizg.hr/zzl/racunalni_resursi_e.html)
  - The LangNet (Uni Rijeka) resources page. — [langnet.uniri.hr](https://langnet.uniri.hr/resources.html)
- I found no maintained GitHub "awesome Croatian NLP" list. The GitHub topic `croatian` has about 31 repos. — [GitHub topic croatian](https://www.Github.com/topics/croatian)

**Registries and directories**
- re3data lists only **5** repositories with country HRV: FULIR Data, Croatian Social Science Data Archive (CROSSDA), DABAR, Repository of the Faculty of Science (PMF), and MatDat.com. — [re3data API](https://www.re3data.org/api/beta/repositories?countries[]=HRV)
- Sherpa/OpenDOAR has a by-country view for Croatia. A search snippet showed "Number of items: 182", but I couldn't fetch the page (403), so that number is unverified. A 2025 LIBER Quarterly study says DABAR "currently comprises 182 repositories and hosts over 249,000 digital objects". — [Sherpa Croatia](https://v2.sherpa.ac.uk/view/repository_by_country/Croatia.html); [tagteam/LIBER feed](https://tagteam.harvard.edu/hub_feeds/119/feed_items/15947012/about)
- HRČAK (portal of Croatian scientific journals) is listed in OpenDOAR as an aggregating repository. — [OpenAIRE blog on DABAR](https://www.openaire.eu/community/blogs/croatian-national-repository-system-dabar-openaire-1)
- The data.europa.eu 2025 Open Data Maturity factsheet for Croatia says:
  - data.gov.hr was upgraded with better search, categorisation and usage visualisations, plus DCAT-AP 2.0 and a dedicated High-Value Datasets section.
  - New datasets came from the Ministry of Justice and Public Administration (court statistics, public-sector employment).
  - There is no action plan in the national open data policy.
  — [2025 ODM factsheet Croatia (PDF)](https://data.europa.eu/sites/default/files/2025-12/2025_odm_factsheet_croatia.pdf)
- The ODM 2025 report says "Croatia's 8 pp drop in overall score stems from a 14 pp decrease in the 'created impact' indicator", partly because Croatia reported having no up-to-date information on social impact. The exact overall score and rank weren't extractable from the PDF text (they are in charts). — [ODM 2025 search snippet / factsheet](https://data.europa.eu/sites/default/files/2025-12/2025_odm_factsheet_croatia.pdf)
- data.europa.eu also has a Croatia "country insights" page and a news piece, "Open data portals across Europe: Croatia promotes transparency and innovation". The country page returned 403 to the fetcher. — [country insights](https://data.europa.eu/mt/publications/country-insights/croatia); [news](https://data.europa.eu/en/news-events/news/open-data-portals-across-europe-croatia-promotes-transparency-and-innovation)
- An older EDP article lists Croatian open-data-based apps. — [europeandataportal.eu](https://www.europeandataportal.eu/en/news/croatian-open-data-based-applications)
- The EU Interoperable Europe/OSOR Croatia country intelligence report (2025) and factsheets describe the Croatian OSS ecosystem, Code for Croatia, and OpenCode.HR (SRCE's platform for sharing open-source code). — [Croatia 2025 Country Intelligence Report](https://interoperable-europe.ec.europa.eu/sites/default/files/inline-files/Croatia%202025%20-%20Country%20Intelligence%20Report_1.pdf); [SRCE OpenCode.HR](https://www.srce.unizg.hr/en/opencodehr)

### Inferences
- No existing list covers data portals, digital libraries, archives, old maps and books, and civic tools together. Building fresh is justified.
- Seed sources to harvest:
  - The codeforcroatia/open-data folder list.
  - re3data plus the OpenDOAR/DABAR repository list (about 180 institutional repositories).
  - CLARIN.SI and ACL Wiki for NLP.
  - vblazenka/awesome-croatia for community and meetup links.
- re3data lists far fewer Croatian repositories than OpenDOAR/DABAR (5 vs ~182). That kind of under-registration suggests other international registries (Global Open Data Index, Europeana country pages) are also patchy for Croatia.
- A new list could fill that gap. It could also feed corrections back to re3data.

### Gaps
- Global Open Data Index (OKF) for Croatia: I didn't check it. The Index has been inactive since about 2016/17, so any entry would be stale.
- I found no OKF Croatia chapter.
- I didn't find NSK or university LibGuides listing Croatian e-resources (not searched due to tool budget). The NSK and digital-library research thread should cover them.
- I found no Wikipedia/Wikidata list page specifically for "Croatian digital libraries" (not searched).
- The exact ODM 2025 overall score and rank for Croatia were not extracted, because they are rendered as charts in the PDF.
- I found no "CroData" project. www.crodata.hr didn't respond (connection failed).

## Croatian civic-tech and community open-data projects

### Takeaway
The community scene centres on Code for Croatia and Gong. Their flagship tools are:
- **Imamo pravo znati**: an FOI platform on Alaveteli, launched in 2015, with 4,000+ requests.
- **Popravi.to**: a FixMyStreet-style local problem-reporting site.

Both are alive in 2026. Many smaller Code for Croatia data repos went dormant around 2022.

A vibrant layer of individual developers' GitHub projects consumes official open data, especially:
- ZET GTFS and GTFS-RT transit data
- DHMZ weather data
- Sudreg/FINA company data
- HAVC film funding data

Mozilla Common Voice Croatian is effectively empty.

### Cited Findings
**Code for Croatia (Kodiraj za Hrvatsku)**
- It is a non-profit, non-government initiative that is "affiliated to civil society organisation Gong". The EU OSS Country Intelligence Report 2025 describes it as an NGO founded in 2015. — [odd.codeforcroatia.org/about](https://odd.codeforcroatia.org/about/); [Interoperable Europe 2025 report](https://interoperable-europe.ec.europa.eu/sites/default/files/inline-files/Croatia%202025%20-%20Country%20Intelligence%20Report_1.pdf)
- GitHub org activity, by last push:
  - Active in 2026: `open-data` (2026-12-01), `popravi.to` (2026-05-30), `imamopravoznati-theme` (2026-02-10).
  - Dormant: `jkan` (2024-05), `imamopravoznati` (2023-03).
  - Data repos last touched around 2022: `imamopravoznati-tjv` (TJV parser, a scraper of the public-authorities register), `PredizborniProgrami`, `open-register-status` ("Status otvaranja registara – 2017"), `putni-troskovi` (government members' travel expenses), `hbor-krediti` (HBOR loans), `naknade-saborskih-zastupnika` (MPs' compensation since 2012, 7th Sabor term), `opendataday`.
  — [GitHub API org repos](https://api.github.com/orgs/codeforcroatia/repos?per_page=100&sort=pushed)
- `tools_for_civic_hackers` was last pushed 2015-02-19 (dead). — [GitHub API](https://api.github.com/repos/codeforcroatia/tools_for_civic_hackers)
- It runs Open Data Day Zagreb. — [odd.codeforcroatia.org](https://odd.codeforcroatia.org/about/); [CodeAcross 2015 report](https://odd.codeforcroatia.org/blog/2015/02/20/codeacross-2015-conference-report)

**Gong, Imamo pravo znati and Popravi**
- Imamo pravo znati (imamopravoznati.org) was launched in 2015 on mySociety's Alaveteli and has handled 4,000+ requests. It is run by Gong and Code for Croatia, and there is a paid "Pro" tier for journalists and researchers. Live (200) on 2026-12-19. — [mySociety: Croatia gets creative with Alaveteli](https://www.mysociety.org/2017/10/10/croatia-gets-creative-with-alaveteli/); [IPZ about](https://imamopravoznati.org/help/about?locale=en); [IPZ Pro](https://imamopravoznati.org/pro?locale=en)
- The published FOI responses form an open document corpus of public-authority replies.
- Popravi (popravi.to) is a FixMyStreet-based local issue reporting platform by Gong and Code for Croatia members, launched in 2021. Live (200). — [mySociety: Now Croatians can pop a report on Popravi](https://www.mysociety.org/2021/11/09/now-croatians-can-pop-a-report-on-popravi/)
- Gong is named as a civil-society partner in Croatia's Open Government Partnership process (civil society and use of open data). — [OGP Croatia Results Report 2022–2024](https://www.opengovpartnership.org/wp-content/uploads/2025/05/Croatia_Results-Report_2022-2024_EN.pdf); [udruge.gov.hr OGP news](https://udruge.gov.hr/news/partnership-for-open-government-in-croatia-news-and-next-steps/6254)
- Faktograf.hr is described as "the project of Gong, the biggest watchdog NGO in Croatia", doing fact-checking and tracking of government promises. The site returned 403 to automated curl, which is likely bot protection. — [CredCatalog: faktograf.hr](https://credibilitycoalition.org/credcatalog/project/faktograf-hr)

**Budget transparency**
- Institut za javne financije (IJF) publishes budget-transparency research on Croatian counties, cities and municipalities (e.g. the Nov 2021–Apr 2022 round). Croatia scored 64 and ranked 25th in IBP's Open Budget Survey 2021, down 4 points from the previous round. — [CROSBI 311546](https://www.bib.irb.hr/1203061); [IJF osvrt 125](https://www.ijf.hr/upload/files/file/osvrti/125.pdf)
- The 2023 Open Budget Survey has a Croatia country PDF. — [IBP OBS Croatia 2023](https://internationalbudget.org/sites/default/files/country-surveys-pdfs/2023/open-budget-survey-croatia-2023-en.pdf)
- "Otvoreni proračun": the National Association of Counties (Hrvatska zajednica županija) published county budgets on an interactive map. — [Total Croatia News](https://total-croatia-news.com/destinations/destination-zagreb/zagreb-blog/find-out-how-your-county-spends-money-in-a-click/)
- Marko Rakar made a treemap visualisation of the state budget. — [dnevnik.hr](https://dnevnik.hr/vijesti/hrvatska/hrvatska-napokon-ima-prikaz-proracuna-prilagodzen-gradzanima.html)
- The OGP commitment HR0027 (Fiscal Transparency) refers to budget data visualisation built with the Open Spending team. — [OGP HR0027](https://opengovpartnership.org/members/croatia/commitments/HR0027)

**Independent open-source projects on GitHub that use Croatian open data** (pushed in 2026 unless noted) — source for all rows: [GitHub search API](https://api.github.com/search/repositories?q=zet+gtfs) and related queries
| Repo | What | Last push |
|---|---|---|
| vekejsn/zetRt | Realtime ZET Zagreb map with logging | 2026-12-16 |
| MatijaNovosel/zet-web | Live ZET vehicle tracking | 2026-12-10 |
| tramko/timetable | ZET GTFS timetable mirror ("Izvor: ZET d.o.o., Otvorena dozvola") | 2026-12-18 |
| BrunoAFK/zagreb_transit; knork-fork/zet-gtfs-backend; terdelic/GTFSRT_ZET_ARTICLE; Konzumik/zet; turbinica/zet-gtfs | ZET GTFS and GTFS-RT tools | Dec 2026 |
| provjeraHR/provjera-hr-mcp | MCP server for Croatian company data (Sudski registar, FINA RGFI, udruge, court notices) | 2026-10-27 |
| matijarma/havc-explorer | "Sredstva": explorer of funding decisions by the Croatian Audiovisual Centre (HAVC) | 2026-09-08 |
| shaxxx/dhmz-sea-temperature; Scallywer/ha-meteo-hr | Home Assistant integrations for DHMZ (meteo.hr) data | 2026 |
| vladimyr/peludna-prognoza | CLI for pollen data for Croatian cities | 2026-12-18 |
| FabioMandic/datathon_projekt | "Dobro mjesto": environment data per address in Croatia (datathon, 2nd place) | 2026-11-23 |
| Nidzoki/geo-hr | Open-data analysis of Croatian cities | 2026-08-19 |
| viborccom/data | Data behind viborc.com data journalism articles | 2021-06-22 (stale) |
| shaxxx/croatian-fiscalization-spec | Extracted technical fiscalization specs | 2026-01-22 |
| api-evangelist/data-gov-hr, data-zagreb-hr | Third-party API profiles of the two portals | 2026-10-29 |

**Language and voice community resources**
- Mozilla Common Voice Croatian (hr): 0.1 recorded hours, 0 validated hours, 4 speakers, 1,820 of 2,000 target sentences. For comparison, Serbian has 15 h and Slovenian 23 h. — [Common Voice stats API](https://commonvoice.mozilla.org/api/v1/stats/languages); [commonvoice.mozilla.org/hr](https://commonvoice.mozilla.org/hr)
- Croatian NLP resources with open licences:
  - The SETimes.HR+ treebank (`ffnlp/sethr`, last push 2016), from the NLP group at FF Zagreb.
  - hr500k and CLASSLA models (Hugging Face `classla`, live).
  - The Stanza Croatian model.
  - Wikilangs models trained on Croatian Wikipedia.
  — [ffnlp/sethr](https://github.com/ffnlp/sethr); [HF classla](https://huggingface.co/classla); [stanza-hr](https://huggingface.co/stanfordnlp/stanza-hr); [wikilangs/hr](https://huggingface.co/wikilangs/hr)
- A BCS deepfake-voice dataset (`amilakukic/bcs-deepfake-voice-detection`, 2026-12-16). — [GitHub search](https://api.github.com/search/repositories?q=croatian+dataset)
- OpenStreetMap Croatia: Geofabrik provides daily extracts for Croatia (live). — [Geofabrik Croatia](https://download.geofabrik.de/europe/croatia.html)

### Inferences
- **Highest-value civic assets for the catalogue:**
  - Imamo pravo znati: an FOI corpus, plus a monthly-updated public-authorities register on GitHub.
  - Popravi.
  - The Code for Croatia datapackages: historic, many probably not refreshed since around 2020–2022.
- **The community is now mostly individual developers rather than organised groups.** ZET GTFS is the most-reused Croatian open dataset on GitHub, judging by the number of active repos in December 2026.
- **Common Voice HR is practically non-existent.** That is a gap worth flagging, or an opportunity.

### Gaps
- Not verified: Radiona, Razmjena vještina, Lupiga, Bird, Telegram/Index data desks, Sabor-tracking tools, and the "Gdje idu naši novci" and proracun.hr budget visualisations. I didn't search for them separately.
- The koronavirus.hr JSON API didn't respond (connection failed), so it is likely discontinued. Its current status is unconfirmed.
- GitHub searches for "sudreg", "narodne novine" and "izbori hrvatska" were blocked by the anonymous API rate limit. Scrapers of those sources weren't catalogued.
- OSM Croatia community and the Wikimedia Croatia/Wikidata projects weren't researched beyond the Geofabrik extract.

## International and EU datasets that cover Croatia

### Takeaway
Croatia is well covered by EU and international sources. Measured counts on 2026-12-19:
- **data.europa.eu:** 4,591 Croatian national datasets harvested. data.gov.hr itself reports 3,982 datasets.
- **Europeana:** about 190k objects with COUNTRY = Croatia.
- **GBIF:** about 1.70M occurrence records in Croatia.

The UN IRMCT Unified Court Records hold ICTY trial records, e.g. the Gotovina et al. case. OpenSanctions has Croatian PEP data.

### Cited Findings
- **data.gov.hr**: national CKAN portal, 3,982 datasets (`package_search` count). — [data.gov.hr CKAN API](https://data.gov.hr/ckan/api/3/action/package_search?rows=0)
- **data.zagreb.hr**: City of Zagreb CKAN portal, 204 datasets. — [data.zagreb.hr API](https://data.zagreb.hr/api/3/action/package_search?rows=0)
- **data.europa.eu**: 4,591 datasets with country = hr, all in the "National Data" scope. — [data.europa.eu search API](https://data.europa.eu/api/hub/search/search?filter=dataset&facets=%7B%22country%22%3A%5B%22hr%22%5D%7D&limit=0)
- **Europeana**: 189,876 records with COUNTRY:croatia (providing country). — [Europeana Search API](https://api.europeana.eu/record/v2/search.json?wskey=api2demo&query=*&qf=COUNTRY:croatia&rows=0)
- **GBIF**: 1,698,799 occurrence records with country=HR. The data is CC0, CC BY or CC BY-NC depending on the dataset (GBIF standard). — [GBIF occurrence API](https://api.gbif.org/v1/occurrence/search?country=HR&limit=0)
- **IRMCT Unified Court Records (ucr.irmct.org)**: launched 1 Sep 2020. It gives public access to ICTY, ICTR and Mechanism indictments, transcripts, motions, decisions, judgements, public evidence and hearing audio-video. It replaces the older ICR and JRAD databases. Relevant cases include Gotovina et al. (IT-06-90, Operation Storm), and the legacy ICTY site (icty.org) remains. Live (200). — [IRMCT launch news](https://irmct.org/rw/node/8763); [UCR user guide](https://ucr.irmct.org/manuals/UCR_User_Guide.pdf); [IRMCT Operation Storm](https://www.irmct.org/fr/node/9540); [icty.org](https://icty.org/)
- **OpenSanctions**: has a Croatia country page with PEP data (political office-holders and close associates) and an EveryPolitician-derived page for Croatia. Free for non-commercial use, licensed commercially. — [OpenSanctions HR](https://www.opensanctions.org/countries/hr/)
- **Croatian court register (Sudski registar)**: public and free to search at sudreg.pravosudje.hr. It is run by the commercial courts and uses the OIB as identifier. Commercial API resellers exist, e.g. Topograph. — [e-Justice HR business registers](https://e-justice.europa.eu/topics/registers-business-insolvency-land/business-registers-eu-countries/hr_en); [infoproff](https://www.infoproff.com/en/open-data/croatia/170/business-register-in-croatia); [org-id.guide HR-OIB](https://org-id.guide/list/HR-OIB); [HR-MBS](https://org-id.guide/list/HR-MBS)
- **Kohesio** (EU cohesion projects and beneficiaries, includes Croatia): live (200). — [kohesio.ec.europa.eu](https://kohesio.ec.europa.eu/)
- **International Budget Partnership Open Budget Survey**: Croatia 2023 country survey. — [IBP PDF](https://internationalbudget.org/sites/default/files/country-surveys-pdfs/2023/open-budget-survey-croatia-2023-en.pdf)
- **OGP Croatia**: action plans and results reports (2022–2024). — [OGP Results Report 2022–2024](https://www.opengovpartnership.org/wp-content/uploads/2025/05/Croatia_Results-Report_2022-2024_EN.pdf); [Action Plan 2022–2024](https://www.opengovpartnership.org/wp-content/uploads/2022/07/Croatia_Action-Plan_2022-2024_June_EN.pdf)
- **Croatian scholarly infrastructure visible internationally**: DABAR (dabar.srce.hr) and HRČAK (hrcak.srce.hr) are both live (200), and CROSSDA is listed in re3data. — [re3data API](https://www.re3data.org/api/beta/repositories?countries[]=HRV)

### Inferences
- data.europa.eu holds slightly more Croatian datasets than data.gov.hr (4,591 vs 3,982). It probably also harvests sub-national portals such as data.zagreb.hr (204) and others. So data.europa.eu filtered by country=hr is the best single machine-readable entry point to Croatian official data.
- For a catalogue, international sources can each be one entry with a Croatia filter URL, rather than enumerated datasets. Examples: Eurostat, World Bank, OECD, IMF, ECB, EEA/Copernicus, Our World in Data, TED, CORDIS.

### Gaps
- **Not verified in this pass** (well-known and stable, but no URL check, licence or Croatia-specific detail is recorded here):
  - Eurostat, World Bank (data.worldbank.org returned 403 to curl), IMF, OECD (Croatia's OECD accession status in late 2026 not confirmed), UNdata, ECB.
  - European Social Survey, EU-SILC microdata access, Eurobarometer.
  - CORDIS, TED, strukturnifondovi.hr, Copernicus/EEA, Our World in Data, Kaggle Croatia datasets.
- **OpenCorporates**: its registers page didn't clearly show a Croatian register with data. Croatia coverage is unconfirmed, possibly not covered.
- **Wikidata**: count of Croatia-related items not measured.
