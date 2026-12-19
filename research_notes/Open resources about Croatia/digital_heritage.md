# Digitized cultural heritage about Croatia (GLAM digital collections)

Method note: URL status was checked with curl from one Linux host on 2026-12-19, using a browser User-Agent.
- "200" means the URL answered.
- "403" usually means the site blocks bots. It does not mean the site is dead. digitalna.nsk.hr and FamilySearch both return 403 to scripts but are live in a browser.
- "000" means the connection or TLS handshake timed out. Several .hr hosts were flaky: hrcak.srce.hr failed and then returned 200 a minute later. So "000" means "unverified", not "dead".
- "NXDOMAIN" means the hostname does not resolve on public DNS (checked against 1.1.1.1). That is a strong signal that the site is retired.

## 1. NSK (National and University Library in Zagreb): Digitalne zbirke, old newspapers, web archive, manuscripts, maps

### Takeaway
NSK runs the national hub. Digitalne zbirke NSK (digitalna.nsk.hr, Indigo platform, set up in 2016) brings together digitized books, manuscripts, maps, graphics, music and the digital legal deposit. The separate older portals dnc.nsk.hr (Stare hrvatske novine, Stari hrvatski časopisi) and haw.nsk.hr (Croatian Web Archive) still resolve but timed out on our test. NSK is the third-largest Croatian provider to Europeana, with about 21.9k records.

### Cited Findings
- **Digitalne zbirke NSK**, https://digitalna.nsk.hr: an umbrella portal set up in 2016, with thematic sub-portals for digitized books, manuscripts, visual material, music and maps, plus the digital legal deposit. It returns 403 to scripts, so it blocks bots. — [NSK digitalna "about"](https://digitalna.nsk.hr/?ct=&key=about) (search snippet; page 403 to fetch)
- NSK digital repositories, digitalna.nsk.hr included, hold **more than 200 TB** of digital objects. That is a storage figure; no object count was published. — [NSK feasibility study 2024](https://nsk.hr/wp-content/uploads/2025/03/Studija_izvodljivosti_2024.pdf)
- The NSK 2025 annual report says Digitalne zbirke NSK continued development on the Indigo system in 2025. All digitized cartographic material is on the "Digitalna kartografska baština" portal inside Digitalne zbirke NSK. A new portal, **Incunabula Croatica** (Croatian incunabula), was built in 2025. — [NSK Izvješće o radu za 2025.](https://vlada.gov.hr/UserDocsImages/2016/Sjednice/2026/Rujan/209_sjednica_VRH/209%20-%2015%20Izvjesce.pdf)
- A project called "Hrvatska glagoljica: digitalizacija građe i uspostava digitalne zbirke" (Glagolitic material) is listed on the portal as ongoing. — [search result, NSK digitalna](https://digitalna.nsk.hr/?pc=l&filter=28198&c=y&view=list&page=1&facet=n)
- The old "Digitalizirana baština" address http://db.nsk.hr now redirects to digitalna.nsk.hr (verified 2026-12-19). The NSK graphic collection (Grafička zbirka) is at https://digitalna.nsk.hr/pb/?object=list&filter=11689. — [MDC online zbirke list](https://mdc.hr/hr/muzeji/digitalna-muzejska-bastina/online-zbirke/)
- **Stare hrvatske novine** (Old Croatian newspapers), http://dnc.nsk.hr/Newspapers/Default.aspx, was built by NSK with other heritage institutions.
  - Coverage is described inconsistently: one NSK text says "from the beginnings of Croatian journalism to 1900", an older one says 1789–1945.
  - It held 191,100 pages as of August 2017.
  - It includes the *Kroatischer Korrespondent* (1789), the oldest surviving Croatian newspaper.
  - The host resolves (161.53.240.131) but timed out on 2026-12-19.
  - Sources: [Stare hrvatske novine – o projektu](http://dnc.nsk.hr/Newspapers/AboutProject.aspx); [NSK Katalog i izvori](https://nsk.hr/katalog-i-izvori-za-pretrazivanje/)
- **Stari hrvatski časopisi** (Old Croatian journals), http://dnc.nsk.hr/Journals/Default.aspx. — [virtualna.nsk.hr list](http://virtualna.nsk.hr/stari/digitalne-zbirke/)
- Other NSK services in the list:
  - **Hrvatski arhiv weba (HAW)**, http://haw.nsk.hr: resolves, but HTTPS timed out on our test.
  - **Digitalni akademski repozitorij (DAR)**, http://dar.nsk.hr.
  - **Zvuci prošlosti** (historic sound recordings), http://mz.nsk.hr/zbirka78/.
  - Source: [virtualna.nsk.hr list of digital collections](http://virtualna.nsk.hr/stari/digitalne-zbirke/)
- **Virtualne izložbe NSK** (online exhibitions), https://virtualna.nsk.hr: HTTP 200 on 2026-12-19. — [virtualna.nsk.hr](https://virtualna.nsk.hr/)
- In Europeana, "National and University Library in Zagreb" contributes **21,917** records. — [Europeana API, query COUNTRY:croatia, facet DATA_PROVIDER, run 2026-12-19](https://api.europeana.eu/record/v2/search.json?wskey=api2demo&query=*&qf=COUNTRY:croatia&rows=0&profile=facets&facet=DATA_PROVIDER)
- NSK runs the annual "Festival hrvatskih digitalizacijskih projekata" (DFEST). The 14th edition was in 2025. Its papers list new digitization projects nationwide. — [NSK 14. festival](https://nsk.hr/dogadanja/14-festival-hrvatskih-digitalizacijskih-projekata/)

### Inferences
- digitalna.nsk.hr is the strategic platform. The ASP.NET dnc.nsk.hr portals look legacy, and their content may be migrating into Indigo. Check which one holds the newest newspaper scans.
- Indigo-based portals (NSK, HAZU, many smaller libraries) usually expose OAI-PMH, but this was not confirmed. /oai returned 404 on both dizbi.hazu.hr and digitalna.nsk.hr.

### Gaps
- No current object counts per sub-collection (manuscripts, Glagolitic, maps, books) were found.
- The licence and terms of use of digitalna.nsk.hr could not be read because of the 403. Europeana licence data for NSK items was not broken out per provider.
- No IIIF or OAI-PMH endpoint was confirmed for NSK.
- The current status of HAW (haw.nsk.hr), and whether dnc.nsk.hr is still updated, is unverified (timeouts).

## 2. Archives: HDA, ARHiNET/HAIS, regional state archives, parish registers, foreign portals

### Takeaway
The old public ARHiNET/NAIS host (arhinet.arhiv.hr) no longer resolves in DNS. NAIS was retired in June 2020 in favour of HAIS (Hrvatski arhivski informacijski sustav), and HDA's own page still says migration is in progress. HDA publishes digitized material mainly through Europeana, a WWI portal and Monasterium. The Croatian archive provider with the most Europeana records is the State Archives in Zagreb (DAZG), with about 122k records. The largest single open genealogical source is FamilySearch's "Croatia, Church Books 1516–1994" (free account needed).

### Cited Findings
- **HDA Digitalne zbirke**, https://www.arhiv.hr/hr-hr/Istrazite-gradivo/Digitalne-zbirke (200): the graphic collection, the Ivan Standl photo collection, the oldest Croatian charters, and the Laforest family photos. — [HDA Digitalno gradivo](https://www.arhiv.hr/hr-hr/Informacije-za-stvaratelje/Digitalno-gradivo/Digitalno-gradivo-HDA)
- **Prvi svjetski rat portal**, https://prvisvjetskirat.arhiv.hr (200): WWI photos, Croatian short films, Narodno vijeće SHS records, war documents, printed works and a cartographic collection. — [HDA Digitalno gradivo](https://www.arhiv.hr/hr-hr/Informacije-za-stvaratelje/Digitalno-gradivo/Digitalno-gradivo-HDA)
- **HDA on Europeana**: printed works, medieval charters, seals, the graphic collection, the fonds of the Croatian Sabor and family fonds (Lisinski, Drašković, Pejačević), and short films. **HDA on Monasterium.net**, https://www.monasterium.net/mom/HR-HDA/MA/fond: records of three Pauline monasteries and the oldest Croatian charters (999–1089). Archives Portal Europe has HDA finding aids only, no scans. — [HDA Digitalno gradivo](https://www.arhiv.hr/hr-hr/Informacije-za-stvaratelje/Digitalno-gradivo/Digitalno-gradivo-HDA)
- The HDA site footer says that republishing site materials needs HDA's prior written permission, so the licence is restrictive or unclear. — [HDA Digitalno gradivo](https://www.arhiv.hr/hr-hr/Informacije-za-stvaratelje/Digitalno-gradivo/Digitalno-gradivo-HDA)
- **NAIS/ARHiNET** has not been in use since 25 June 2020 ("Od 25. lipnja 2020. NAIS više nije u uporabi"). HAIS is meant to allow searching fonds, creators, finding aids, photos, charters and parish registers (matične knjige), and to show published digital content. HDA counts 2,186 matične knjige. — [HDA HAIS page](http://www.arhiv.hr/Informacije-za-stvaratelje/HAIS); [HDA Istražite gradivo](https://www.arhiv.hr/Istrazite-gradivo)
- The HDA page still links ARHiNET URLs (http://arhinet.arhiv.hr/search.aspx?TableId=1, page.aspx?id=4 "Digitalni arhiv") and says HAIS is "trenutačno u fazi migracije". — [HDA Digitalno gradivo](https://www.arhiv.hr/hr-hr/Informacije-za-stvaratelje/Digitalno-gradivo/Digitalno-gradivo-HDA). **However, arhinet.arhiv.hr returned NXDOMAIN on public DNS on 2026-12-19, so treat it as dead.** That result is our own test, not from a source.
- A recovery-plan (NPOO) project worth **€35.17M** covers HAIS data migration, a digital repository and an "eArhiv" e-service. The naming (HAIS vs eArhiv) is inconsistent across sources. — [search summary citing HRT](https://magazin.hrt.hr/price-iz-hrvatske/velika-novost-u-hrvatskom-drzavnom-arhivu-11484176); [Arhivski vjesnik 2025](https://hrcak.srce.hr/file/493517)
- **Regional archives**:
  - These answered HTTP 200 on 2026-12-19: Državni arhiv u Dubrovniku https://dad.hr, Zadru https://www.dazd.hr, Splitu https://www.dast.hr, Osijeku https://www.dao.hr, Sisku https://www.dask.hr.
  - DA Sisak has an online "Baza matičnih knjiga" (parish-register index): https://www.dask.hr/arhiv/bastina-dask-a/maticne-knjige/baza-maticnih-knjiga-s-podrucja-arhiva.
  - DA Bjelovar's registers are microfilmed and "djelomično digitalizirana" (partly digitized): https://dabj.hr/fondovi-i-zbirke/.
  - Sources: our own URL check; [DASK](https://www.dask.hr/arhiv/bastina-dask-a/maticne-knjige/baza-maticnih-knjiga-s-podrucja-arhiva); [DABJ](https://dabj.hr/fondovi-i-zbirke/)
- **Europeana archive providers** (COUNTRY:croatia): State Archives in Zagreb **122,246** records, by far the largest Croatian provider; Croatian State Archives 35; State archive in Gospić 9. — [Europeana API facet query, 2026-12-19](https://api.europeana.eu/record/v2/search.json?wskey=api2demo&query=*&qf=COUNTRY:croatia&rows=0&profile=facets&facet=DATA_PROVIDER)
- **FamilySearch "Croatia, Church Books, 1516–1994"**, https://www.familysearch.org/search/collection/1986782 (200):
  - Content: baptism, marriage and burial images for Roman Catholic, Greek Catholic, Serbian Orthodox, Jewish and military congregations, partly name-indexed.
  - Access: free account required.
  - A 2013 count was 1,421,560 images; that figure is outdated.
  - Related sets: "Croatia, Delnice Deanery Catholic Church Books 1571/1725–1926", and Zadar State Archives digital records 1564–1937.
  - Sources: [FamilySearch wiki – Croatia Church Books](https://www.familysearch.org/en/wiki/Croatia,_Church_Books_-_FamilySearch_Historical_Records); [Croatia Church Records wiki](https://www.familysearch.org/en/wiki/Croatia_Church_Records); [Delnice collection](https://familysearch.org/search/collection/1875189)
- **Foreign portals**:
  - Hungaricana (https://www.hungaricana.hu/en/) answered 200.
  - Monasterium HR archive pages (e.g. /mom/HR-DAZd/archive) return 403 to scripts.
  - ANNO (Austrian National Library newspapers, https://anno.onb.ac.at) answered 200.
  - MAPIRE (Arcanum historic maps of the Habsburg lands, covering Croatia-Slavonia and Dalmatia military surveys) answered 202.
  - Source: our URL check of [Hungaricana](https://www.hungaricana.hu/en/), [ANNO](https://anno.onb.ac.at/), [MAPIRE](https://mapire.eu/en/)

### Inferences
- With ARHiNET gone and HAIS still not clearly public, the most practical open archival access today is Europeana (DAZG, HDA), FamilySearch, and the institutional portals: the WWI portal and the HDA digital collections.

### Gaps
- No public URL for HAIS was found, and its public launch status at end-2026 is unconfirmed.
- Not researched in depth because of the call budget: the digital offers of DA Dubrovnik, Zadar, Split, Rijeka (www.dari.hr is NXDOMAIN; the correct domain is unknown) and Osijek; the coverage counts for Croatian charters on Monasterium (Zadar, Dubrovnik and others); the Croatia-related volumes in Hungaricana and Arcanum ADT (ADT is paid, Hungaricana is free); and the Venice Archivio di Stato and Vatican holdings.
- Licence terms for FamilySearch images were not confirmed (free view, but downloads are limited by contract per archive).

## 3. Museums and galleries: MDC, eMuzej, museum repositories, Europeana, Wikimedia

### Takeaway
There is no single national museum collections portal. "eMuzej" is a collections-management software, and emuzej.hr does not resolve. MDC (mdc.hr) acts as the directory: its "Online zbirke" page lists 56 museum online collections, many of them only small "izbor iz fundusa" selections. The real open repositories are few: MUO, Muzej grada Koprivnice, Muzej grada Rijeke, Arheološki muzej Zagreb (on Sketchfab). In Europeana, the Ministry of Culture (about 28.8k, mostly heritage photo documentation) and MUO (about 5.6k) lead.

### Cited Findings
- **MDC Online zbirke** directory: 56 institutions, under a general CC BY-NC-ND note for reproductions. — [MDC Online zbirke](https://mdc.hr/hr/muzeji/digitalna-muzejska-bastina/online-zbirke/). Key entries, with our 2026-12-19 status check:
  - MUO Digitalni repozitorij, https://repozitorij.muo.hr (200)
  - Muzej grada Koprivnice repozitorij, https://repozitorij.muzej-koprivnica.hr (200)
  - Muzej grada Rijeke zbirke, http://zbirke.muzej-rijeka.hr (200)
  - Gradski muzej Karlovac online, http://www.online-zbirke.gmk.hr (timeout)
  - Arheološki muzej u Zagrebu 3D models, https://sketchfab.com/arheoloski (200)
  - MMSU Rijeka fundus, http://www.zbirka.mmsu.hr (unverified)
  - Muzej prekinutih veza, https://brokenships.com/explore
  - Dubrovački muzeji collection pages, dumus.hr
  - Arheološki muzej Split, Mimara, Gliptoteka HAZU, Hrvatski muzej naivne umjetnosti, and MSU's Richter collection (richter.mdc.hr)
- **MDC online catalogue** (https://katalog.mdc.hr; timed out on our test): over 50,000 records (posters, photos, slides, video, publications, archives). Reproductions from the poster collection and the Fototeka are CC BY-NC. The MDC photo library holds 16,000+ analogue and 40,000+ digital photographs. **Hrvatski virtualni muzeji** (https://hvm.mdc.hr, 200) is the registry of museums and their collections. — [MDC Digitalne zbirke](https://mdc.hr/hr/mdc/digitalne-zbirke-mdc-a/); [MDC Online Catalogue](https://mdc.hr/en/mdc-en/online-catalogue/)
- **Europeana, Croatia** (API query COUNTRY:croatia, 2026-12-19): **189,876** items in total.
  - By type: TEXT 149,557; IMAGE 40,036; SOUND 137; 3D 113; VIDEO 33.
  - Top providers: State Archives in Zagreb 122,246; Ministry of Culture and Media 28,807; NSK 21,917; Museum of Arts and Crafts (MUO) 5,591; HAZU 4,222; Rijeka City Library 2,499; Juraj Dobrila University of Pula 1,230; Museum of Contemporary Art 1,072; Zadar Research Library 884; Karlovac City Museums 27; Museum of Slavonia 7; City museum Požega 1.
  - Rights: Public Domain Mark 151,130; InC 13,836; InC-EDU 10,760; CC BY-NC-ND 9,109; CC BY-SA 2,599; CC BY-NC 1,304; NoC-NC 1,017; CC BY-NC-SA 120.
  - Source: [Europeana Search API](https://api.europeana.eu/record/v2/search.json?wskey=api2demo&query=*&qf=COUNTRY:croatia&rows=0&profile=facets&facet=DATA_PROVIDER&facet=RIGHTS&facet=TYPE)
- Museum sites answered 200 on 2026-12-19: HPM https://www.hpm.hr, MUO https://www.muo.hr, Etnografski muzej https://emz.hr, AMZ https://www.amz.hr, Moderna galerija https://moderna-galerija.hr, Strossmayerova galerija https://sgallery.hazu.hr. Their HVM collection page for HPM is at https://hvm.mdc.hr/hrvatski-povijesni-muzej,700:ZAG/hr/zbirke/?zbId=1298. — our URL check; [MDC HVM](https://hvm.mdc.hr/hrvatski-povijesni-muzej,700:ZAG/hr/zbirke/?zbId=1298)
- **Wikimedia Commons**: Wiki Loves Monuments in Croatia has yearly categories from 2017 to at least 2023/24. hr.wikisource holds 9,657 content pages (15,814 pages in total) with 12 active users. — [Commons API: Category:Wiki_Loves_Monuments_in_Croatia](https://commons.wikimedia.org/wiki/Category:Wiki_Loves_Monuments_in_Croatia); [hr.wikisource siteinfo API](https://hr.wikisource.org/w/api.php?action=query&meta=siteinfo&siprop=statistics&format=json)

### Inferences
- Because the Ministry contributes about 28.8k Europeana items, the photo documentation (konzervatorska fotodokumentacija) is most easily reached through Europeana.
- About 80% of Croatian Europeana items carry the Public Domain Mark. That makes Europeana the best route for bulk, reusable Croatian heritage, through its free API (key required).

### Gaps
- No public online collection was found for HPM, EMZ, AMZ (beyond Sketchfab), Moderna galerija or Strossmayerova galerija beyond selections on their websites. This was not verified in depth.
- The licence and size of the MUO and Koprivnica repositories were not checked.
- The ministry's Fototeka/negative archive URL (www.fototeka.hr) failed, so the correct address is unknown.
- Total Croatia-related file counts on Wikimedia Commons were not retrieved.

## 4. City, regional and academic library digital collections; HAZU; encyclopedias (LZMK)

### Takeaway
Besides NSK, the significant digital libraries are:
- KGZ's Digitalne zbirke (Zagreb heritage)
- DiZbi.HAZU (about 31.5k records)
- Rijeka City Library's SVeVID (about 2.5k items in Europeana)
- Zadar's DIKAZ (884 in Europeana)
- dozens of small public-library heritage collections, many hosted on ArhivPRO, arhivpro.hr, or on FOI's library.foi.hr

All the LZMK reference works (Hrvatska enciklopedija, HBL, Proleksis, Tehnička enciklopedija, and the enciklopedija.lzmk.hr meta-portal) are free online and were live.

### Cited Findings
- **KGZ Digitalne zbirke**, https://digitalnezbirke.kgz.hr (200; the old kgzdzb.arhivpro.hr redirects here). It carries the "Digitalizirana zagrebačka baština" project: books, photos, postcards, sheet music, sound recordings, journals and manuscripts, browsable by type, collection and virtual exhibition. — [KGZ digitalne zbirke portal](https://digitalnezbirke.kgz.hr/?ct2=portal); [Hrčak article on KGZ collections](https://hrcak.srce.hr/106558)
- **DiZbi.HAZU**, https://dizbi.hazu.hr (200), on the Indigo platform.
  - Size: the live portal shows **31,507 records and 38,700 files**. Older figures: 27,799 objects in 2017, 26,129 of them online.
  - History: started in 2009, with the hybrid-library portal added in 2019. It covers 14 Academy research and museum units plus the HAZU Library.
  - HAZU contributes 4,222 items to Europeana.
  - Sources: [DiZbi.HAZU](https://dizbi.hazu.hr/a/?rph=ednvUDZ7vK&vrr=i); [HAZU knjižnica – digitalna zbirka](https://knjiznica.hazu.hr/digitalna-zbirka-hazu/); [Europeana API](https://api.europeana.eu/record/v2/search.json?wskey=api2demo&query=*&qf=COUNTRY:croatia&rows=0&profile=facets&facet=DATA_PROVIDER)
- **Public-library heritage collections**, as listed by NSK, with our 2026-12-19 status check:
  - GK Rijeka **SVeVID**, http://svevid.gkr.hr (resolves, timed out)
  - GK Karlovac "Digitalizirani karlovački tisak", http://karlovac.arhivpro.hr (200)
  - GK Poreč digitized books and GK Umag *Hrvatski glas* 1947–1953, http://porec.arhivpro.hr (200)
  - GK Krapina *Krapinski vjesnik*, krapina.arhivpro.hr (500 error)
  - GK Varaždin "Warasdiniensia", https://library.foi.hr/zbirke/varazdin/ (200)
  - SK Pula digitized material, https://library.foi.hr/zbirke/pula/ (200)
  - GK Pula VIZZ, https://vizz.gkc-pula.hr/hr/ (200)
  - *Istarske novine online*, http://www.ino.com.hr (200)
  - Also listed but not checked: GK Split "Spalatina" (gkmm.hr), GK Požega "Possegana", GK Koprivnica, GK Ozalj "Gazophylacium", GK Đurđevac press (library.foi.hr/dj), GK Križevci hemeroteka, GK Samobor *Samoborske novine* (digital.arhivpro.hr/samobor), GK Zadar "Opus Ljube Stipišića Delmate", GSK Osijek "Digitalna knjižnica", NK Bjelovar, Institut za filozofiju "Digitalna baština".
  - Source: [virtualna.nsk.hr list](http://virtualna.nsk.hr/stari/digitalne-zbirke/)
- **Znanstvena knjižnica Zadar, DIKAZ** (Digitalna knjižnica Zadar, since 2010): serials, parchments, incunabula, rarities and the graphic collection, partly in Europeana (884 items). A separate "Pisana baština UNIZD" portal (University of Zadar, Indigo) covers written heritage of the Zadar–Šibenik area. — [Culturenet – DIKAZ](https://www.culturenet.hr/dikaz-digitalna-knjiznica-zadar/33604); [ArhivPRO projects](https://www.arhivpro.hr/projects.html); [Vijenac 756](https://www.matica.hr/vijenac/756/digitalizacijom-do-zastite-kulturne-bastine-34341/)
- **SK Split** institutional repository, https://repozitorij.svkst.unist.hr (200). The university library sites SVKRI Rijeka (https://svkri.uniri.hr) and GISKO Osijek (https://www.gskos.unios.hr) answered 200, but no dedicated heritage portal URL was confirmed. — our URL check; [virtualna.nsk.hr list](http://virtualna.nsk.hr/stari/digitalne-zbirke/)
- **LZMK (Miroslav Krleža Institute of Lexicography)**, all free and HTTP 200 on 2026-12-19:
  - Hrvatska enciklopedija, https://www.enciklopedija.hr
  - Hrvatski biografski leksikon, https://hbl.lzmk.hr
  - Proleksis enciklopedija, https://proleksis.lzmk.hr
  - Tehnička enciklopedija, https://tehnika.lzmk.hr
  - the meta-portal https://enciklopedija.lzmk.hr
  - Also live: Istrapedia https://www.istrapedia.hr, and Hrvatski jezični portal https://hjp.znanje.hr (Znanje publisher)
  - Source: our URL check of [enciklopedija.hr](https://www.enciklopedija.hr/), [hbl.lzmk.hr](https://hbl.lzmk.hr/), [proleksis](https://proleksis.lzmk.hr/), [tehnika](https://tehnika.lzmk.hr/), [enciklopedija.lzmk.hr](https://enciklopedija.lzmk.hr/)
- **Hrčak** (https://hrcak.srce.hr), the Croatian journals portal with full-text back-runs of scholarly journals, and **Dabar** (https://dabar.srce.hr), the national repository infrastructure, are both live. — our URL check of [Hrčak](https://hrcak.srce.hr/), [Dabar](https://dabar.srce.hr/)
- **Hrvatska kulturna baština** (kultura.hr), the Ministry of Culture's national digitization programme portal that indexed collections, does **not resolve** on public DNS (NXDOMAIN, 2026-12-19). Treat it as dead; it is still cited in older literature. — our DNS check; it is referenced at [kultura.hr Stare hrvatske novine entry](http://www.kultura.hr/hr)/Zbirke/Stare-hrvatske-novine-Portal-digitaliziranih-novina)

### Inferences
- ArhivPRO (arhivpro.hr) and FOI's library.foi.hr ("Metelwin" / "Metelgrad") host a long tail of small local newspaper and heritage collections. Crawling their project lists would be an efficient way to enumerate them.

### Gaps
- Not verified: the KGZ item count and licence; the current SVeVID status and size; the DIKAZ URL; the Dubrovnik libraries (bibliotekadubrovnik.hr did not resolve to anything useful) and the Dubrovnik library digital collection.
- Licences for LZMK content were not checked; these are likely rights-reserved, free-to-read.

## 5. Croatian books on global platforms; film, audio, photography; ministry registry; diaspora and foreign holdings

### Takeaway
Internet Archive holds about 31k items tagged Croatian, 4.7k of them texts. hr.wikisource is small, about 9.7k pages. Audiovisual heritage is the weakest open area: HAVC and the Croatian Film Association are live, but no open Croatian film-archive streaming portal or public HRT archive URL was confirmed. The Ministry's Registar kulturnih dobara is online.

### Cited Findings
- **Internet Archive**: 31,071 items with language Croatian/hrv/hr, of which 4,732 are texts. — [IA advancedsearch API, 2026-12-19](https://archive.org/advancedsearch.php?q=language%3A%28hrv+OR+Croatian+OR+hr%29&rows=0&output=json)
- **hr.wikisource**: 9,657 articles (15,814 pages), 433 local files, 12 active users. — [hr.wikisource API](https://hr.wikisource.org/w/api.php?action=query&meta=siteinfo&siprop=statistics&format=json)
- **Registar kulturnih dobara RH**, https://registar.kulturnadobra.hr (200, 2026-12-19). The old register.min-kulture.hr does not resolve. — our URL check of [registar.kulturnadobra.hr](https://registar.kulturnadobra.hr/)
- **Film**: HAVC (https://havc.hr), Hrvatski filmski savez (https://www.hfs.hr) and filmoteka.hr all answered 200. filmskiarhiv.havc.hr does not resolve. Europeana holds only 33 Croatian VIDEO items, and HDA has short films in Europeana and on its WWI portal. — our URL check; [Europeana API TYPE facet](https://api.europeana.eu/record/v2/search.json?wskey=api2demo&query=*&qf=COUNTRY:croatia&rows=0&profile=facets&facet=TYPE); [HDA](https://www.arhiv.hr/hr-hr/Informacije-za-stvaratelje/Digitalno-gradivo/Digitalno-gradivo-HDA)
- **Audio**: NSK "Zvuci prošlosti" (mz.nsk.hr/zbirka78) and KGZ sound recordings; Europeana has only 137 Croatian SOUND items. — [virtualna.nsk.hr](http://virtualna.nsk.hr/stari/digitalne-zbirke/); [Europeana API](https://api.europeana.eu/record/v2/search.json?wskey=api2demo&query=*&qf=COUNTRY:croatia&rows=0&profile=facets&facet=TYPE)
- **Historic maps**: the national geoportal https://geoportal.dgu.hr (200) offers historic map layers, and MAPIRE covers the Habsburg military surveys. — our URL check of [geoportal.dgu.hr](https://geoportal.dgu.hr/), [MAPIRE](https://mapire.eu/en/)
- **Slovenian dLib** (https://dlib.si, 200) and **ANNO** hold Croatian-related periodicals from the Habsburg era. — our URL check of [dLib](https://dlib.si/), [ANNO](https://anno.onb.ac.at/)

### Inferences
- For bulk open text in Croatian, the best routes are Europeana (Public Domain Mark), the Internet Archive and Google Books/HathiTrust public-domain scans of 19th-century Zagreb and Vienna imprints. Native Croatian portals mostly offer view-only access without clear licences.

### Gaps
Not researched within the call budget, so these need a follow-up pass:
- HRT archive public access (www.hrt.hr/arhiv returned 404) and the Hrvatski filmski arhiv (HDA's film department) online offer
- Google Books and HathiTrust counts for Croatian-language public-domain titles
- Project Gutenberg Croatian titles (likely only a handful)
- the Vatican Library (DigiVatLib, which holds Glagolitic manuscripts)
- the Archivio di Stato di Venezia
- émigré and diaspora collections
- Croatian material in the Hungarian national library (MEK/EPA) and Arcanum ADT
- No IIIF endpoints were confirmed for any Croatian institution.
