# Open geodata and maps of Croatia (modern and historical)

Research date: 2026-12-19. "Live" means the URL returned HTTP 200 to a scripted check on that date. "403" means the site blocks scripts but is very likely up in a browser. "000" means no connection from the research host; the site may still work in a browser. Status legend used below: **OPEN** = free download or service with an open licence; **FREE-VIEW** = free to view or stream (WMS), but no bulk download or licence is unclear; **ON-REQUEST** = free, but you must submit a request; **PAID** = costs money.

## 1. DGU (Državna geodetska uprava): Geoportal, NIPP/INSPIRE, open data, cadastre

### Takeaway
DGU now publishes a real open-data package under the Croatian **Otvorena dozvola** (Open Licence): INSPIRE ATOM bulk downloads (addresses, buildings, administrative units, hydrography, elevation, land use and land cover, transport, sea regions, sheet grids, geographic names), the whole digital cadastral plan per cadastral municipality, and a cadastral-parcel WFS with "Fees: NONE". DOF orthophoto and TK25/TK100/TK200 topographic maps are free to stream through anonymous WMS, but full-resolution orthophoto (WCS) needs registration. The nationwide LiDAR is free but only on request.

### Cited Findings
**Licence and policy**
- DGU's open-data page says the data are available "bez ograničenja i za slobodnu uporabu uz Otvorenu dozvolu". Suggested attribution: "Sadrži informacije tijela javne vlasti u skladu s Otvorenom dozvolom". Data not offered as a service can be requested through a re-use request, and DGU "neće prilagođavati i obrađivati te neće izdvajati dijelove podataka". The legal basis is the Pravilnik in NN 56/2023, amended by NN 106/25 — [DGU Otvoreni podaci](https://dgu.gov.hr/otvoreni-podaci/6596); [NN 56/2023 Pravilnik](https://narodne-novine.nn.hr/clanci/sluzbeni/2023_05_56_970.html); [NN 106/2025](https://narodne-novine.nn.hr/clanci/sluzbeni/2025_07_106_1500.html)
- DGU names three access channels: the Geoportal (geoportal.dgu.hr) for viewing and download services, the open-data network services that need no request, and Uređena zemlja (oss.uredjenazemlja.hr) for cadastre and land registry. Anything else goes through a formal request (dgu.gov.hr/podnesite-zahtjev-91/91) — [DGU: Kako doći do prostornih podataka](https://dgu.gov.hr/proizvodi-i-usluge/kako-doci-do-prostornih-podataka/6764)
- A 2019 OSM talk-hr thread quotes older Geoportal terms that banned copying and redistribution. It also mentions a later carve-out for public network services. These terms are superseded by the 2023 Pravilnik and the Otvorena dozvola open-data page — [talk-hr 2019](https://lists.openstreetmap.org/pipermail/talk-hr/2019-June/002656.html)

**OPEN: DGU INSPIRE ATOM bulk download (anonymous, Otvorena dozvola).** The master feed at https://geoportal.dgu.hr/services/atom/xml was live on 2026-12-19 and lists Adrese, Zgrade, Korištenje zemljišta, Pokrov zemljišta, Morske regije, Prometne mreže, Hidrografija, Visine, Sustavi geografskih mreža and Upravne jedinice. Each has its own sub-feed, for example /services/atom/ad/xml, /au/xml, /bu-core2d/xml, /hy-p/xml, /el-cov/xml, /elu/xml, /lcv/xml, /sr/xml, /tn/xml and /gg/xml — [ATOM feed (live)](https://geoportal.dgu.hr/services/atom/xml); [DGU Otvoreni podaci](https://dgu.gov.hr/otvoreni-podaci/6596)
- Direct zip and GML URLs include INSPIRE_Addresses_(AD).zip, INSPIRE_Administrative_Units_(AU).zip, INSPIRE_Building_(BU-CORE2D).zip, INSPIRE_Elevation_Grid_Coverage_(EL-COV).gml, INSPIRE_Existing_Land_Use_(ELU).zip, INSPIRE_Land_Cover_Vector_(LCV).zip, INSPIRE_Hydro_Physical_Waters_(HY-P).zip, INSPIRE_Sea_Regions_(SR).zip, INSPIRE_{Air,Cable,Railway,Road,Water}_Transport_Network_(TN-x).zip and podjele_na_listove.zip (sheet grids), all under https://geoportal.dgu.hr/services/atom/. The data come in ETRS89/LAEA (EPSG:3035) GML. The source recommends reprojecting to HTRS96/TM (EPSG:3765) and converting to GPKG. It also says the INSPIRE WFS services need authorisation — [T. Jogun, LinkedIn, 29 Jan 2024](https://www.linkedin.com/pulse/besplatno-preuzimanje-slu%C5%BEbenih-podataka-dr%C5%BEavne-geodetske-jogun-mgtnf)
- data.gov.hr mirrors these as "DGU usluga preuzimanja – ATOM INSPIRE" under the Otvorena dozvola (OD), with national coverage, dated 2023 — [data.gov.hr Adrese](https://data.gov.hr/ckan/en/dataset/adrese/resource/77377517-08dc-4ee8-81fa-0a07a3354c16); [data.gov.hr Morske regije](https://data.gov.hr/ckan/en/dataset/morske-regije-inspire/resource/32d4f448-1c22-408a-b159-78295d6ad3eb)

**OPEN: Cadastre (Uređena zemlja / OSS)**
- The ATOM download of the digital cadastral plan (DKP) per cadastral municipality is at https://oss.uredjenazemlja.hr/oss/public/atom/atom_feed.xml (live). Example file: .../atom/ko-327891.zip — [DGU Otvoreni podaci](https://dgu.gov.hr/otvoreni-podaci/6596); [Jogun 2024](https://www.linkedin.com/pulse/besplatno-preuzimanje-slu%C5%BEbenih-podataka-dr%C5%BEavne-geodetske-jogun-mgtnf)
- The INSPIRE cadastral parcels and municipalities WFS is at https://api.uredjenazemlja.hr/services/inspire/cp/wfs, and the buildings WFS at .../inspire/bu/wfs. On 2026-12-19 the GetCapabilities response (GeoServer) reported `Fees: NONE` and `AccessConstraints: NONE` — [DGU Otvoreni podaci](https://dgu.gov.hr/otvoreni-podaci/6596); verified live at api.uredjenazemlja.hr
- The OSS public portal at https://oss.uredjenazemlja.hr/ (live) offers free lookup of cadastral parcels and land-registry (zemljišne knjige) extracts. Official certified documents go through e-Građani — [DGU: Kako doći](https://dgu.gov.hr/proizvodi-i-usluge/kako-doci-do-prostornih-podataka/6764)
- Infrastructure cadastre (Sustav katastra infrastrukture) ATOM: https://ski.dgu.hr/inspire/atom/xml (live) — [DGU Otvoreni podaci](https://dgu.gov.hr/otvoreni-podaci/6596)

**FREE-VIEW: Anonymous DGU WMS (live 2026-12-19)**
- https://geoportal.dgu.hr/wms has layers DOF (current orthophoto), HOK (Hrvatska osnovna karta 1:5000), TK25, and sheet indexes listovi_dof, listovi_hok and listovi_tk25 — verified GetCapabilities, [geoportal.dgu.hr/wms](https://geoportal.dgu.hr/wms?request=GetCapabilities&service=WMS)
- https://geoportal.dgu.hr/services/tk/wms has layers TK25, TK25_NOVI, TK100, TK200 and their sheet indexes — verified, [TK WMS](https://geoportal.dgu.hr/services/tk/wms?request=GetCapabilities&service=WMS)
- https://geoportal.dgu.hr/services/inspire/orthophoto_2023/wms is "Digitalni ortofoto 2023. – WMS za anonimne korisnike", layer OI.OrthoimageCoverage (DOF 1:5000, 2023) — verified; [data.gov.hr record](https://data.gov.hr/ckan/en/dataset/9f31b656-bc34-48f0-ae98-3f22e77d3d49/resource/a2bdd601-d426-41b3-9566-2cd2dc856dd4)
- Other orthophoto vintages are catalogued as anonymous WMS: DOF 2019/20 (INSPIRE WMS) and DOF 2022 — [data.gov.hr DOF 2019/20](https://data.gov.hr/ckan/en/dataset/digitalni-ortofoto-2020-godina/resource/90dc982d-c96f-457f-91a7-8a6c8d24fd6e); [INSPIRE DOF 2022 WMS](https://inspire-geoportal.ec.europa.eu/srv/api/records/d4ffb43e-6713-459a-80f5-b04d44be6879)
- DGU publishes separate endpoints for anonymous, registered and agreement users, for example "Topografske karte – WMS (registrirani korisnici)" — [data.gov.hr TK registered](https://data.gov.hr/ckan/en/dataset/7059bd97-69ef-4e74-af69-eb1f7aafc8c3/resource/8d5002c9-45f8-4ccd-9e2d-3cb4250ffdba); [data.gov.hr TK WMS](https://data.gov.hr/ckan/en/dataset/3105cbd9-0009-4972-8c1e-84b27df39b97/resource/ea8adb1e-f5e6-4e81-a211-bed54a5b90ac)
- **Registered users only:** full-resolution DOF 2019/20 by WCS at https://geoportal.dgu.hr/services/auth/inspire/orthophoto_2019_2020/wcs, which requires an authKey — [DGU Otvoreni podaci](https://dgu.gov.hr/otvoreni-podaci/6596)

**ON-REQUEST (free): LiDAR, DMR, DMP**
- Nationwide airborne LiDAR from the "Multisenzorsko snimanje iz zraka" project was made public in May 2024. It is free: you submit the form "Ponovna upotreba LiDAR podataka" (from dgu.gov.hr/proizvodi-i-usluge/podnesite-zahtjev-91/91) to izdavanje.podataka@dgu.hr and select sheets on the DOF2 1:2000 grid using podjele_na_listove.zip. DGU delivers by download link or in person at Gruška 20, Zagreb (bring a drive) — [mjestoivrijeme.hr, May 2024](https://www.mjestoivrijeme.hr/napokon-javno-dostupan-lidar-snimak-rh)
- Point clouds come as *.laz and the DMR/DMP as *.tif. Download is free via the form. DMR GeoTIFF tiles are organised per cadastral municipality — [summary of hrcak/ResearchGate papers via search](https://www.researchgate.net/publication/397497421_Analiza_visinskog_prikaza_terena_dobivenog_zracnim_snimanjem_LiDAR-om); [DGU LiDAR product specification](https://dgu.gov.hr/UserDocsImages/dokumenti/Istaknute%20teme/Multisenzorno%20snimanje/LiDAR%20snimanje%20iz%20zraka.pdf)
- The DGU Data Catalogue (Katalog podataka, PDF) lists all products and the request routes — [Katalog podataka](https://dgu.gov.hr/UserDocsImages/dokumenti/Pristup%20informacijama/Zakoni%20i%20ostali%20propisi/Ostalo/Katalog%20podataka.pdf)

**NIPP / INSPIRE infrastructure**
- The NIPP Geoportal and metadata catalogue (GeoNetwork) are at https://geoportal.nipp.hr/ (live), and the national register of spatial-data sources and subjects at https://registri.nipp.hr/ (live). Each source has a printable record (e.g. registri.nipp.hr/tcpdf/print/izvor_javno.php?id=N) with endpoint and access conditions. transformiraj.nipp.hr hosts harmonised INSPIRE services, for example the Registar geografskih imena ATOM — verified live; [DGU Otvoreni podaci](https://dgu.gov.hr/otvoreni-podaci/6596)
- The EU INSPIRE Geoportal (inspire-geoportal.ec.europa.eu) indexes all Croatian INSPIRE records — e.g. [record](https://inspire-geoportal.ec.europa.eu/srv/api/records/d024937e-ad3b-404b-82ed-c9878258666c)
- data.gov.hr (CKAN) mirrors many NIPP services. On 2026-12-19 the CKAN API search `q=wms` returned 105 datasets — verified via https://data.gov.hr/ckan/api/3/action/package_search?q=wms

### Inferences
- For a "start here" bulk geodata pack, the DGU ATOM feeds plus the OSS DKP ATOM give national vector coverage (addresses, buildings, cadastral parcels, admin units, hydro, transport, names) under an open licence. This was a major change in 2023–2024.
- DOF and TK can be used as WMS backgrounds anonymously. Whether WMS imagery may be used for derived products such as OSM tracing is not stated explicitly. The Otvorena dozvola text on the open-data page covers the listed services, and it is not clear it extends to the DOF WMS.

### Gaps
- The Registar prostornih jedinica (RPJ) appears in the Pravilnik but not as an open service on the open-data page. Upravne jedinice INSPIRE ATOM covers administrative boundaries; whether it includes settlement (naselje) and census-district polygons was not verified.
- No bulk orthophoto download for anonymous users was found.
- ZIS (Zajednički informacijski sustav zemljišnih knjiga i katastra) is the back-end of OSS. No separate public API documentation was found.

## 2. Other national thematic spatial data

### Takeaway
Most ministries and agencies publish free WMS, and some publish WFS/ATOM, discoverable through registri.nipp.hr and data.gov.hr. Strongest open items: Bioportal (nature protection), Hrvatske vode flood maps, ISPU spatial plans, the forestry geoportal, and the DZS census grid. Geology (HGI) is weak: mostly paper or PDF, on request or paid.

### Cited Findings
**Nature protection: Bioportal (Ministarstvo zaštite okoliša i zelene tranzicije / Zavod za zaštitu okoliša i prirode). FREE-VIEW/OPEN**
- WMS https://services.bioportal.hr/wms (live) is titled "Zaštićena područja u RH; Ekološka mreža Natura 2000; Karta staništa RH". Layers seen on 2026-12-19 include species sensitivity maps (birds, bats, large carnivores, for solar and wind), alpinism, attractions, cycling, detailed bathymetry 2023, "Baza prepreka RH 2026", biogeographic regions, illegal dumps in caves, and reporting-system points 2014–2021 — verified GetCapabilities
- The NIPP register lists a WFS for protected areas on services.bioportal.hr with "Nema uvjeta za pristup i korištenje" — [registri.nipp.hr 1657](https://registri.nipp.hr/tcpdf/print/izvor_javno.php?id=1657); [1658](https://registri.nipp.hr/api/izvori/1658/pdf/)
- Natura 2000 WFS (INSPIRE harmonised): 743 POVS polygons (species and habitats) and 38 POP (birds). Boundaries follow NN 80/19, 119/23, 87/25 and 123/25 — [data.gov.hr Natura 2000 WFS](https://data.gov.hr/ckan/en/dataset/6de3abd0-44ae-4def-bc2f-d765c67d0fa7); [Natura 2000 resources](https://data.gov.hr/ckan/en/dataset/ekoloka-mrea-natura-2000-republike-hrvatske-inspire/resource/f7e65c49-9cf8-47b6-a3f8-c4a4b5bf8938)
- Protected areas WFS (INSPIRE) — [data.gov.hr](https://data.gov.hr/ckan/en/dataset/5d2a6231-765d-49ca-84b1-9c945d17195e); [INSPIRE dataset](https://data.gov.hr/ckan/en/dataset/e42c2038-b7b8-4229-9118-f907a3c515a6)
- Web viewer: https://www.bioportal.hr/gis/ (live)
- Environment portal ENVI (AZO): https://envi.azo.hr/ (live). Content was not inspected.

**Water: Hrvatske vode. FREE-VIEW**
- WMS https://servisi.voda.hr/wms (live), "Prostorne usluge Hrvatskih voda". Layers: areas of potentially significant flood risk (PPZRP), flood hazard for low, medium and high probability (2019 rasters and three scenarios), flood risk maps 2019, land use in flood zones, drinking-water abstraction areas, groundwater bodies, and more — verified GetCapabilities
- Further endpoints: servisi.voda.hr/poplave_rizici/wms, a WMTS at servisi.voda.hr/gwc/service/wmts, and the older (2015) poplave_opasnosti/wms with Shapefile listed as format. Maps are at 1:25,000 — [registri.nipp.hr flood records](https://registri.nipp.hr/tcpdf/print/izvor_javno.php?id=170); [id=936](https://registri.nipp.hr/tcpdf/print/izvor_javno.php?id=936); [data.gov.hr Karte opasnosti od poplava](https://dev-data.gov.hr/ckan/en/dataset/karte-opasnosti-od-poplava)
- Web GIS viewer: https://voda.giscloud.com/ (live)

**Spatial planning: ISPU (Ministarstvo prostornoga uređenja, graditeljstva i državne imovine). FREE-VIEW**
- ISPU portal https://ispu.mgipu.hr/ (live) shows all adopted spatial plans: state, county, and local (PPUO/G, GUP, UPU).
- WMS per county and the City of Zagreb are served from gis1–gis4.mgipu.hr, in EPSG:3765, not INSPIRE-conformant, with "no conditions for access and use". Separate data.gov.hr entries exist for state-level plans and for each county (Istarska, Splitsko-dalmatinska, Ličko-senjska, Sisačko-moslavačka, Požeško-slavonska, Bjelovarsko-bilogorska, Zagrebačka, Vukovarsko-srijemska, Dubrovačko-neretvanska, Osječko-baranjska, Virovitičko-podravska, Zadarska, ...). Contact: ISPU-help@mpgi.hr — [WMS prostorni planovi Grad Zagreb](https://data.gov.hr/ckan/en/dataset/wms-prostorni-planovi-grad-zagreb); [državna razina](https://data.gov.hr/ckan/en/dataset/wms-prostorni-planovi-dravne-razine); [Istarska](https://data.gov.hr/ckan/en/dataset/57dbb06a-2157-44bb-8811-8ff31b562846)

**Forestry. FREE-VIEW**
- Forestry geoportal WMS https://gis.hrsume.hr/hrsume/wms (live), "WMS servis geoportala šumarstva RH". Layers: gospodarska jedinica, odjel, odsjek, šumarija — verified GetCapabilities
- Private forests: gis.hrsume.hr/privsume. For state forests, the register says that beyond viewing you must contact the Hrvatske šume information officer. The Ministry of Agriculture WMS also carries hunting grounds and fishing zones with no conditions — [registri.nipp.hr 1730](https://registri.nipp.hr/api/izvori/1730/pdf/); [Gospodarska podjela državnih šuma WMS](https://data.gov.hr/ckan/en/dataset/7fc6cfe3-2474-4934-96a0-df91c0491822/resource/68044baf-d7f2-4de3-baf5-e28833b2975c); [Gospodarska podjela šuma šumoposjednika](https://data.gov.hr/ckan/en/dataset/feb0ff49-3c57-4bdd-88b9-2ae1db420772)

**Geology: HGI (Hrvatski geološki institut). Mostly ON-REQUEST/PAID**
- The HGI map page lists OGK 1:100 000, OGK 1:50 000, the Geološka karta RH 1:300 000, hydrogeological and engineering-geological 1:100 000 maps, the mineral resources map 1:200 000, a geological potential map, the Geokemijski atlas RH (free PDF) and the Geokemijski atlas Siska (free PDF, uploaded October 2026). It also links to the Ministry's mineral-resources viewer JISMS (https://jisms.gospodarstvo.gov.hr/#/maps, live) and to historical Austro-Hungarian maps. The "Karte na zahtjev" app is "privremeno izvan funkcije", so sheets are obtained by emailing jmartinjak@hgi-cgs.hr, and there is a purchase page — [HGI Geološke karte](https://www.hgi-cgs.hr/geoloske-karte/); [HGI OGK 100](https://www.hgi-cgs.hr/osnovna-geoloska-karta-republike-hrvatske-1100-000/)
- The Geološka karta RH 1:300 000 is available as INSPIRE GML (record created 2023-10-16, NIPP pp/1487). The map was compiled from 74 OGK 1:100 000 sheets and printed in 2009. Catalogues disagree on the publisher (DGU vs HGI) — [INSPIRE record](https://inspire-geoportal.ec.europa.eu/srv/api/records/4afd7848-dd3c-4b3f-9666-2716be227974); [data.gov.hr INSPIRE](https://data.gov.hr/ckan/en/dataset/geoloka-karta-rh-m-1-300-000-inspire); [data.gov.hr 1:300000](https://data.gov.hr/ckan/en/dataset/geoloska-karta-rh-m-1-300000)
- OGK 1:100 000 was completed in 1985. NIPP lists it with a metadata record only — [registri.nipp.hr 47](https://registri.nipp.hr/api/izvori/47/pdf/); [id=50](https://registri.nipp.hr/tcpdf/print/izvor_javno.php?id=50)

**Seismology**
- The Croatian Seismological Survey (Geofizički odsjek PMF, Zagreb) archives earthquake data; contact seiszag@gfz.hr. No open download portal was found for the full Croatian Earthquake Catalogue (CEC, last updated 2024) — [PMF Seismological Survey](https://www.pmf.unizg.hr/geof/en/seismological_survey)
- OPEN: the CroFMS focal-mechanism catalogue (CroFMS_2024.xlsx, data to 30 June 2024, by M. Herak) is a free supplement in Geofizika — [Geofizika article 33228](https://ojs.srce.hr/index.php/geofizika/article/view/33228); [hrcak](https://hrcak.srce.hr/clanak/476220)

**Nautical: HHI (Hrvatski hidrografski institut). PAID/RESTRICTED**
- Official ENCs are distributed through PRIMAR RENC and authorised distributors. The ENC WMS (PRIMAR-hosted) requires an application and a distribution contract and is "not intended for navigation" — [registri.nipp.hr 457](https://registri.nipp.hr/api/izvori/457/pdf/); [HHI news: new sources in NSDI catalogue](https://hhi.hr/en/news/new-hhi-sources-and-services-in-the-nsdi-catalogue); [IHO MBSHC24 Croatia report 2024](https://iho.int/uploads/user/Inter-Regional%20Coordination/RHC/MBSHC/MBSHC24/MBSHC24_2024_06.2.2d_EN_Croatian%20National%20report_MBSHC24_2.pdf)
- The HHI marine geoportal GeoAdriatic is at https://geoadriatic.hhi.hr/en (live) — [GeoAdriatic](https://geoadriatic.hhi.hr/en)

**Statistics: DZS census grid. OPEN (services)**
- The 2021 census 1 km grid (population, sex, age; also activity and education) is served as WMS, WFS and ATOM on geostat.gov.hr (live). "Podaci su javni i dostupni za preuzimanje do razine naselja." NIPP says download is available for all levels "osim mreže 1000m" — [INSPIRE record](https://inspire-geoportal.ec.europa.eu/srv/api/records/005ef965-6254-4ef3-82ba-ad918021ef88); [registri.nipp.hr 1750](https://registri.nipp.hr/api/izvori/1750/pdf/); [DZS metodološke upute 78](https://podaci.dzs.hr/media/sm4e4chy/metod_78.pdf)
- The same grid is in Eurostat GISCO GEOSTAT (EU 1 km² grid, open) — [Eurostat population grids](https://ec.europa.eu/eurostat/en/web/gisco/geodata/population-distribution/population-grids); [GISCO grids](https://ec.europa.eu/eurostat/web/gisco/geodata/grids)
- A WMS of georeferenced census data (Popis stanovništva – georeferencirani podaci) is on data.gov.hr — [data.gov.hr](https://data.gov.hr/ckan/en/dataset/b049b19c-2168-4387-9152-1afc1c4ead85)

### Inferences
- registri.nipp.hr is the most complete index of Croatian government spatial services. Every record gives an endpoint plus access conditions. A crawler over registri.nipp.hr/api/izvori/{id}/pdf/ (ids from 1 to more than 1900) could enumerate all services.
- Soil maps: no dedicated open soil service was found in this research. See Gaps.

### Gaps
- Soil map of Croatia (Pedološka karta 1:50 000 / 1:300 000; ESDAC European soil data): not researched successfully.
- Copernicus coverage: https://dataspace.copernicus.eu/ is live. Sentinel data are free and open EU-wide, but this was not specifically documented in this session. Same for Copernicus Land Monitoring Service (CORINE, Urban Atlas for Croatian cities).
- HHI: no free charts found. Older paper charts and pilot books are sold.

## 3. Community / global datasets (OSM, boundaries, gazetteers, postal codes)

### Takeaway
OpenStreetMap is the main fully open (ODbL) vector map of Croatia, with Geofabrik daily extracts and an active Croatian community (osm-hr.org, talk-hr). For admin boundaries the choices are DGU's open INSPIRE AU (official), geoBoundaries (CC BY-SA 2.0, OSM-derived) and GADM (non-commercial). Official toponyms come from the DGU Registar geografskih imena, which has WFS, WMS and ATOM.

### Cited Findings
- Geofabrik Croatia extract: https://download.geofabrik.de/europe/croatia.html (live)
- OSM wiki: https://wiki.openstreetmap.org/wiki/WikiProject_Croatia (live). The community uses the talk-hr mailing list and sites my-notes.osm-hr.org and data.osm-hr.org (archives, daily extracts, Garmin and OsmAnd maps). Tracing is allowed only from sources on the Croatia/Podloge page — [WikiProject Croatia](https://wiki.openstreetmap.org/wiki/WikiProject_Croatia); osm-hr.org and data.osm-hr.org verified live
- Permitted OSM imagery (page flagged possibly outdated): Bing, MapBox Satellite, U.S. DMA topo maps (TMS tms.osm-hr.org/ustopo), OrbView3, Knin 2007 city orthophoto, Mapstor topo WMS at osm.geoinfo.geof.hr. It points to osm-hr.org/tag/dof/ for DGU DOF status and to the mapproxy-hr GitHub repo — [OSM Croatia/Podloge](https://wiki.openstreetmap.org/wiki/Croatia/Podloge)
- geoBoundaries HRV ADM2: 560 units ("Municipalities and Towns"), licence "Creative Commons Attribution-ShareAlike 2.0", source OpenStreetMap, boundary year 2021, build date Nov 02 2026 — [geoBoundaries API](https://www.geoboundaries.org/api/current/gbOpen/HRV/ADM2/) (verified)
- GADM 4.1 Croatia files are live at geodata.ucdavis.edu — [GADM HRV level 0 JSON](https://geodata.ucdavis.edu/gadm/gadm4.1/json/gadm41_HRV_0.json)
- Registar geografskih imena (DGU) holds more than 120,000 names (2020 figure), built from 1:300k–1:25k topographic maps. Services: WFS https://rgi.dgu.hr/geoserver/wfshr/wfs (live 2026-12-19), WMS, and an INSPIRE ATOM via transformiraj.nipp.hr listed as a high-value open dataset. The old viewer URL rgi.dgu.hr/rgiapp/ returned 404 — [data.gov.hr RGI WFS INSPIRE](https://data.gov.hr/ckan/en/dataset/5df75aa3-38db-442d-b762-395cf6d958a7); [RGI WMS](https://data.gov.hr/ckan/en/dataset/registar-geografskih-imena-wms); [RGI ATOM](https://data.gov.hr/ckan/en/dataset/0b94482c-4e8e-4c36-aeb9-9855ccb9e00c/resource/6be5a867-f683-43e3-be30-00d553da7c44); [DGU specification](https://dgu.gov.hr/UserDocsImages/dokumenti/Pristup%20informacijama/Zakoni%20i%20ostali%20propisi/Specifikacije/Specifikacija%20registra%20geografskih%20imena.pdf); [DGU Otvoreni podaci](https://dgu.gov.hr/otvoreni-podaci/6596)
- NIPP published a register of minority-language geographic names (PDF) — [Registar geografskih imena nacionalnih manjina RH](https://www.nipp.hr/UserDocsImages/dokumenti/publikacije/Registar-geografska-imena-nacionalnih-manjina-RH.pdf)
- DGU published naming standardisation recommendations — [Preporuke za standardizaciju geografskih imena](https://dgu.gov.hr/UserDocsImages//dokumenti/Pristup%20informacijama/Zakoni%20i%20ostali%20propisi/Ostalo//Preporuke%20za%20standardizaciju%20geografskih%20imena%20u%20Republici%20Hrvatskoj%20-%20imenovanje%20naselja,%20ulica%20i%20trgova.pdf)

### Inferences
- Addresses: the DGU INSPIRE Adrese ATOM (open) is the authoritative national address point set, which makes it the address source to use.

### Gaps
- Postal codes: posta.hr is live, but no machine-readable postcode file or licence was verified. GeoNames also covers HR postcodes; not verified.
- GADM licence: GADM data are generally free for academic and non-commercial use only. Not re-verified this session.
- openstreetmap.hr and forum.openstreetmap.hr did not connect from the research host.

## 4. City GIS portals

### Takeaway
Zagreb has the richest city geoportal (anonymous WMS for topographic base 2018, plans, green cadastre, orthophoto). Rijeka publishes GIS WMS under CC BY. Osijek has a GIS portal. Split's GIS was not confirmed.

### Cited Findings
- Zagreb Geoportal https://geoportal.zagreb.hr/ (live). Public WMS: TopoOsnovna2018_Public (topographic base 2018, live), StratPlan_PlanNamj2020_Public (planned land use), KatastarZelenila_Public (green-space cadastre, with access restrictions), DSM 2012, land use and cover 2020, and orthophoto 2012 and 2018 (on data.gov.hr) — [INSPIRE record Zagreb Topo](https://inspire-geoportal.ec.europa.eu/srv/api/records/f65c1530-bdb3-459f-96a5-474dd1016d6d); [DOF 2018 WMS](https://data.gov.hr/ckan/en/dataset/digitalna-ortofoto-podloga-2018-wms); [DOF 2012 WMS](https://data.gov.hr/ckan/en/dataset/digitalna-ortofoto-podloga-2012-wms). The Zagreb open data portal https://data.zagreb.hr/ is live.
- Rijeka: "GIS Grad Rijeka" WMS on data.gov.hr is licensed CC BY, updated April 2023. Per a 2016 community post, it includes street names, house numbers, local-district and city boundaries and an orthophoto archive — [data.gov.hr GIS Grad Rijeka](https://data.gov.hr/ckan/en/dataset/gis-grad-rijeka/resource/01284990-9de6-44fd-bb3b-7c0f491c97b1); [talk-hr Imena ulica](https://lists.openstreetmap.org/pipermail/talk-hr/2018-March/002556.html)
- Šibenik: "GIS Grad Šibenik" on data.gov.hr — [data.gov.hr](https://data.gov.hr/ckan/en/dataset/gis-grad-sibenik/resource/3fc887ae-9dce-4c9a-b27a-3652c9b1b3a6)
- Osijek: GIS at https://gis.osijek.hr/gis (live) — [registri.nipp.hr 1972](https://registri.nipp.hr/tcpdf/print/izvor_javno.php?id=1972)
- Primorsko-goranska county planning institute hosts a WMS for local plans — [data.gov.hr ISPU search results](https://data.gov.hr/ckan/en/dataset/wms-prostorni-planovi-dravne-razine)

### Gaps
- Split: no city GIS viewer URL was confirmed. gis.split.hr did not connect.
- Other cities (Zadar, Pula, Varaždin, Dubrovnik) were not researched. Search data.gov.hr for "GIS Grad".

## 5. Historical maps

### Takeaway
Free, high-value historical cartography of Croatia is scattered. MAPIRE/Arcanum is free to view only; downloads and WMTS are paid. The Croatian History Museum's e-catalogue of Vienna and Belgrade Military-Geographic-Institute maps is free to view. David Rumsey (CC BY-NC-SA) and Wikimedia Commons (mostly public domain) have the most reusable files. NSK, HAZU DiZbi and HDA hold digitised maps, but the map subsets are poorly exposed.

### Cited Findings
- **MAPIRE / Arcanum (FREE-VIEW, PAID download).** Covers the 1st (1763–87), 2nd (1806–69) and 3rd (1869–87) Habsburg military surveys and 19th-century cadastral maps (Franciscean/stable cadastre). Partners include the Croatian State Archives. The 1st survey "Provinz Kroatien (1783–1784)" is a dedicated layer. Civil Croatia, Slavonia and the Military Border were surveyed in 1774–85. Viewing is free. High-resolution single sheets cost €9.99, full raw-scan download needs a subscription, and the WMTS is priced — [Arcanum Provinz Kroatien](https://maps.arcanum.com/en/map/firstsurvey-croatia/); [Arcanum cadastral](https://maps.arcanum.com/en/map/cadastral/); [MAPIRE WMTS pricing](https://mapire.eu/en/wmts/); [Arcanum historical maps](https://www.arcanum.com/en/technology/historical-maps/); [hrcak review](https://hrcak.srce.hr/file/219552). mapire.eu returned 403 to scripts.
- **Croatian History Museum e-catalogue "Karte vojnogeografskih instituta" (FREE-VIEW).** Digitised topographic and thematic maps, plans and atlases from the k.u.k. Militärgeographisches Institut (Vienna) and the VGI Belgrade, including FNRJ 1:100 000 sections and Austro-Hungarian overview sheets. Catalogue of Museum Collections No. 51 (2021); copyright held by the museum — [kartevgi.hismus.hr](https://kartevgi.hismus.hr/en/); [impressum](https://kartevgi.hismus.hr/en/impressum/); [FNRJ 1:100 000](https://kartevgi.hismus.hr/en/karte/sekcije-topografskih-karata-federativne-narodne-republike-jugoslavije-u-mjerilu-1-100-000/); [HPM map collection](https://www.hismus.hr/en/collections/selection-from-museum-collections/map-collection)
- **HGI links to historical maps:** "Arhivske karte Austro-Ugarske monarhije" (https://www.hgi-cgs.hr/arhivske-karte-austrougarske/, live) and the 1:200 000 Austro-Hungarian topographic maps (1910) hosted free by ELTE Lazarus (http://lazarus.elte.hu/hun/digkonyv/topo/3felmeres.htm) — [HGI Geološke karte](https://www.hgi-cgs.hr/geoloske-karte/)
- **David Rumsey Map Collection (OPEN, CC BY-NC-SA 3.0).** Search "where: Croatia" or Dalmatia, e.g. J. J. Pauliny 1877 "Br. No. 2 Dalmacija" 1:256,000 (Zagreb). Credit "David Rumsey Map Collection, David Rumsey Map Center, Stanford Libraries". Commercial use needs permission. Some Stanford-held items are public domain and searchable via geodata.lib.berkeley.edu — [Rumsey Dalmacija](https://www.davidrumsey.com/luna/servlet/detail/RUMSEY~8~1~320511~90089634:Br--No--2--Dalmacija); [Rumsey Croatia separate maps](https://www.davidrumsey.com/luna/servlet/view/all/what/Separate%2BMap/where/Croatia/); [About/licence](https://www.davidrumsey.com/about); [Stanford item](https://geodata.lib.berkeley.edu/catalog/stanford-mn935gz1714)
- **Wikimedia Commons (OPEN, mostly PD):** Category:Old maps of Croatia (live), Category:17th-century maps of Croatia, and the Atlas of Croatia page — [Commons Atlas of Croatia](https://commons.wikimedia.org/wiki/Atlas_of_Croatia); [17th-century maps](https://commons.wikimedia.org/wiki/Category:17th-century_maps_of_Croatia)
- **OldMapsOnline (search aggregator, FREE-VIEW):** e.g. "Maps of Dalmatia" from Charles University (cuni) — [OldMapsOnline Dalmatia](https://www.oldmapsonline.org/map/cuni/836076). Returned 403 to scripts.
- **NSK (National and University Library) Zbirka zemljovida i atlasa:** the most significant historical map collection in Croatia. Digitised items appear on digitalna.nsk.hr (403 to scripts) and via Europeana. No count of digitised maps was found — [NSK Map Collection](https://nsk.hr/en/nsk-collections/nsk-map-collection/); [NSK digital collections](https://nsk.hr/en/nsk-holdings/nsk-digital-collections/)
- **HAZU DiZbi (dizbi.hazu.hr):** digital collection of more than 40 HAZU units. Formats include architectural plans, but maps are not listed as a format, and licences are not stated per item (contact dizbi@hazu.hr). A HAZU digitisation plan for 2024–2028 exists — [ROAR DiZbi](https://roar.eprints.org/11887); [HAZU plan digitalizacije 2024–2028](https://info.hazu.hr/wp-content/uploads/2025/01/Plan-digitalizacije-jednica-M-G-Z-HAZU_2024-2028.pdf)
- **HDA / eArhiv:** the national archival portal (earhiv.gov.hr, live) says many materials are digitised and viewable online. Its cartographic collection has more than 4,000 units (per article) — [eArhiv About](https://earhiv.gov.hr/en/about-portal)
- **Franciscean cadastre (Istria):** the original Istrian cadastral plans are in the State Archive in Split (fonds 152–154; 2002 source). Copies from the Trieste archive are at DAPA Pazin (HR-DAPA-862). The Austrian Kulturpool hosts parcel protocols of the Franciscan cadastre (1817–1861) — [Zupanc 2019, Franciskanski katastar Istre](https://www.bib.irb.hr:8443/1033468/download/1033468.Franciskanski_katastar_s_posebnim_osvrtom_na_Istru_Zupanc_2019_MZ.pdf); [Kulturpool Franciscan cadastre](https://kulturpool.at/en/content/franciscan-cadastre)
- **"Bulwark of Europe" (FFZG):** interactive maps of the Croatian and Slavonian Military Frontier, 1550–1570 and 1570–1578, built from payroll records. No licence stated — [vojnakrajina.ffzg.unizg.hr/en/karte](https://vojnakrajina.ffzg.unizg.hr/en/karte/)
- **Library of Congress:** Croatia items, e.g. [LoC item 2010588135](https://www.loc.gov/item/2010588135) (LoC items are generally PD; not verified per item).

### Inferences
- For reusable historical rasters, the practical path is David Rumsey (NC), Wikimedia Commons (PD), ELTE Lazarus 1:200k, and LoC/Princeton. MAPIRE is excellent for viewing and georeferencing reference but is not open.
- Hrvatski povijesni atlas: no online open edition was found (hrvatski-povijesni-atlas.hr did not connect). Treat it as a print publication.

### Gaps
- Whether HDA's Kartografska zbirka and the Croatian Franciscean cadastre sheets are online on eArhiv or digitalna.arhiv.hr was not confirmed.
- The NSK map subset on digitalna.nsk.hr (count, licence) could not be checked because of 403.
- Venetian maps of Dalmatia (Archivio di Stato di Venezia, Marciana) were not researched.
- Princeton Digital Maps (maps.princeton.edu) has Croatia items, e.g. princeton-xp68kh62g (seen in search, not opened).
