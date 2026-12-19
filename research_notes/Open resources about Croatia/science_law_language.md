# Open Croatian scientific repositories, legal texts and language resources (as of December 2026)

Research note scope: science/research infrastructure, legal and official texts, language resources and NLP, and education. Every entry below the "Cited Findings" headings carries a source. Resources I know of but did not verify this session are listed under **Gaps** as candidates. Do not cite them as verified.

## 1. Science and research: repositories, bibliographies, research data

### Takeaway
SRCE (University Computing Centre, Zagreb) runs the core national open-science infrastructure. **Hrčak** holds open-access journals (about 500 journals). **Dabar** is the repository platform: 191 repositories and about 370k objects, 61.5% open access, with OAI-PMH. It also hosts ZIR, the national theses repository. **CroRIS** is the research information system, and CROSBI (the bibliography) has been part of it since July 2023. It has an API. Research-data infrastructure is younger: Dabar-based data repositories such as FULIR Data, a "Puh" service, and FAIR data-management plans required by HRZZ. DZS confidential microdata is restricted; only three public-use files are open.

### Cited Findings
**Hrčak: Portal hrvatskih znanstvenih i stručnih časopisa** (https://hrcak.srce.hr)
- Publisher: SRCE. Contents: Croatian scholarly and professional journals, open access. Figure given: 504 journals (392 active) as of June 2021. An older paper gave about 290 journals. — [Hrčak search summary / SRCE presentation](https://hrcak.srce.hr/interoperabilnost); [SRCE: About HRČAK](https://srce.unizg.hr/en/hrcak)
- OAI-PMH has been available since 2006. Metadata is in Dublin Core and MODS. — [Hrčak interoperabilnost](https://hrcak.srce.hr/interoperabilnost)
- Licence: metadata may be reused in any medium without permission if the source ("HRČAK – Portal hrvatskih znanstvenih i stručnih časopisa") is credited and a link to the record is given. Full texts follow each journal's own licence; there is no portal-wide CC licence. — [Hrčak metadata & data policies](https://hrcak.srce.hr/en/politike)
- Status: live. The homepage timed out during a fetch in Dec 2026, but hrcak.srce.hr/file/... PDFs appear throughout current search results, so the outage looks transient.

**Dabar: Digitalni akademski arhivi i repozitoriji** (https://dabar.srce.hr)
- Publisher: SRCE. Homepage stats (Dec 2026): **191 repositories, 370,280 published objects, "Open Access 61.5"**, most likely a percentage. — [dabar.srce.hr/en](https://dabar.srce.hr/en)
- Production began on 17 Aug 2015. By March 2017 there were 109 repositories, so the platform has grown steadily. — [SRCE paper via Hrčak](https://hrcak.srce.hr/file/303904)
- Every Dabar record is exposed via OAI-PMH. — [Vjesnik bibliotekara Hrvatske 2018 paper](https://hrcak.srce.hr/file/303904)
- A new Dabar version has re-established its reporting system and offers virtual collections. Documentation is on the SRCE wiki. — [dabar.srce.hr/en](https://dabar.srce.hr/en)
- Dabar repository policies — [dabar.srce.hr/en/politike-repozitorija](https://dabar.srce.hr/en/politike-repozitorija)
- Member repositories use the Islandora platform, for example repozitorij.ffzg.unizg.hr, repozitorij.pmf.unizg.hr, repozitorij.hrstud.unizg.hr and repository.pfri.uniri.hr. Each has object URLs of the form `/islandora/object/<inst>:<id>/datastream/PDF`. — e.g. [FFZG repozitorij](https://repozitorij.ffzg.unizg.hr/islandora/object/ffzg:3263/datastream/PDF/view); [PMF repozitorij](https://repozitorij.pmf.unizg.hr/islandora/object/pmf:11340/datastream/PDF/view)

**ZIR: Nacionalni repozitorij završnih i diplomskih radova** (theses, built on Dabar)
- A 2018 Vjesnik bibliotekara Hrvatske study counted stored and available theses in ZIR. Those figures are out of date, and no current count was found. — [hrcak.srce.hr/file/303904](https://hrcak.srce.hr/file/303904)

**CROSBI: Hrvatska znanstvena bibliografija** (https://www.bib.irb.hr) **and CroRIS** (https://www.croris.hr)
- In July 2023 CROSBI was migrated into CroRIS (Croatian Research Information System) as a module. — [EOSC: CroRIS](https://eosc.eu/eosc-practice/croatian-research-information-system-croris); [IRB poster 2025](https://fulir.irb.hr/11872/1/Poster_PISA_11%2C_Konjevic_et_al%2C_2025.pdf)
- CroRIS metadata is available through an API. Most data is open; only GDPR-protected fields are excluded. Earlier CroRIS slides list API groups for institutions, researchers, projects ("Projekti API") and publications. — [IRB poster](https://fulir.irb.hr/11863/1/054-konjevic-en-poster.pdf); [IRB library news](https://www.lib.irb.hr/web/hr/vijesti/item/download/405_08b6e1552a3d84f64bddfb4bcc544dde.html)
- CROSBI is registered in the EOSC catalogue. — [EOSC: CROSBI](https://eosc.eu/?p=2829)
- The legacy bib.irb.hr record URLs still resolve, e.g. https://www.bib.irb.hr/1050873. — [bib.irb.hr](https://www.bib.irb.hr/1050873)

**HRZZ (Hrvatska zaklada za znanost): project data and OA/RDM policy**
- In 2022 HRZZ funded 696 projects and 1,026 young researchers. — [HRZZ annual report EN](https://hrzz.hr/wp-content/uploads/HRZZ-GI_EN_FINAL-.pdf)
- HRZZ project data was imported into the earlier CROSBI project-activities database. CroRIS now has a projects API. — [IRB CIC projects](https://www.irb.hr/eng/Scientific-Support-Centres/Centre-for-Informatics-and-Computing/Projects); [CroRIS slides](https://www.lib.irb.hr/web/hr/vijesti/item/download/405_08b6e1552a3d84f64bddfb4bcc544dde.html)
- HRZZ announced a mandatory FAIR-aligned research Data Management Plan for project applications. — [SRCE research-data handbook](https://50.srce.hr/assets/pdf/istrazivacki-podaci-prirucnik.pdf)

**Open research data / open-science policy**
- The **Hrvatski plan za otvorenu znanost** was published by the Ministry of Science, Education and Youth (MZOM) in May 2025; a 2023 draft preceded it. It lists national services, including **"Puh – sustav za pohranu i razmjenu istraživačkih podataka tijekom istraživanja"** (an active-data storage and sharing system) and Dabar. — [Plan, May 2025](https://vvg.hr/app/uploads/sites/17/2025/09/Hrvatski-plan-za-otvorenu-znanost-svibanj-2025-MZOM.pdf); [Plan, 2023 draft (SRCE HR-OOZ)](https://marun.srce.hr/sites/default/files/srce/usluge/hr-ooz/Hrvatski_plan_za_otvorenu_znanost-12_travnja_2023_lekt_20230424v3.pdf)
- IRB runs **FULIR** (https://fulir.irb.hr, its institutional repository) and a **data repository on Dabar (FULIR Data)**, which is listed in re3data. — [SRCE handbook / IRB source](https://hrcak.srce.hr/file/451410)
- SRCE published a handbook on research data management ("Istraživački podaci – priručnik"). — [50.srce.hr](https://50.srce.hr/assets/pdf/istrazivacki-podaci-prirucnik.pdf)

**DZS (Državni zavod za statistike): microdata for researchers**
- Confidential microdata for scientific purposes falls under a 2013 ordinance (NN 137/2013). Eligible applicants are research entities and independent researchers. Access requires a contract and confidentiality statements, and the requester pays the costs. Access is through a secure room, remote access, or encoded data on portable media. — [DZS: Data for scientific purposes](https://dzs.gov.hr/data-for-scientific-purposes/768); [Conditions (PDF)](https://dzs.gov.hr/UserDocsImages/dokumenti%20EN/Legals/Conditions%20and%20Terms%20of%20Access%20and%20Use%20of%20Confidential%20Statistical%20Data%20for%20Scientific%20Purposes.pdf)
- **Public-use microdata files** (registration required, free) cover the Census 2011, the Tourist Activity of the Population 2016 survey, and the Adult Education Survey 2016. DZS says these are not suitable for scientific inference and are meant for teaching and code development. No licence is stated. — [podaci.dzs.hr public microdata](https://podaci.dzs.hr/en/pages/dzs/public-microdata/)

**Aggregators**
- Hrčak is in OpenDOAR (repository 951). — [OpenDOAR](https://opendoar.ac.uk/repository/951)
- CORE (core.ac.uk) harvests Croatian repository PDFs, e.g. [core.ac.uk/download/197905256.pdf](https://core.ac.uk/download/197905256.pdf) and [core.ac.uk/download/299375322.pdf](https://core.ac.uk/download/299375322.pdf).

### Inferences
- Dabar has about 370k objects at about 61.5% OA, which suggests roughly 225k openly downloadable objects. Most are theses (ZIR), plus institutional papers. Dabar plus Hrčak is the largest single body of open Croatian-language academic full text.
- The ZNANJE corpus on Hugging Face (see section 3) already harvests Dabar publications. That shows the OAI-PMH bulk-harvest path works in practice.
- Standard OAI-PMH endpoint patterns, e.g. `https://hrcak.srce.hr/oai/` and `https://dabar.srce.hr/oai`, are likely, but I did not confirm them this session.

### Gaps
- Current article and full-text counts for Hrčak: the homepage timed out. Current ZIR thesis count.
- The exact OAI-PMH base URLs for Hrčak and Dabar, and the CroRIS API documentation URL, auth requirements and licence. I found no public spec. The poster gives the contact podrska@croris.hr.
- Whether a national "Hrvatski repozitorij istraživačkih podataka" exists as a distinct service. I found only FULIR Data, Dabar data repositories and Puh. I found no Zenodo "Croatia" community confirmation.
- The HRZZ open-access policy text and URL were not fetched. Whether the HRZZ DMP requirement is now in force was not confirmed.
- Not verified this session: OpenAIRE/BASE counts for Croatian content; the SRCE services list (e.g. Repozitorij Srce, Puh URL); and the open-science portal "HR-OOZ" (Hrvatska znanstvena i obrazovna oblak / HR-ZOO is a separate SRCE cloud).

## 2. Legal texts and official publications

### Takeaway
**Narodne novine** (the official gazette) is the strongest open legal source. It has HTML from 1990, full PDFs from 2023, ELI identifiers with RDF/XML and JSON-LD metadata, and a keyless JSON API (3 req/s). There are also XLSX/CSV yearly regulation lists and per-edition sitemaps. There is no single bulk dump and no explicit open licence. **Supreme Court case law** (sudskapraksa.csp.vsrh.hr) is openly searchable and mostly in PDF, with no documented API. Sabor data is weak: an API was promised under OGP but only partly delivered. The best machine-readable parliamentary source is **ParlaMint-HR** on CLARIN.SI.

### Cited Findings
**Narodne novine** (https://narodne-novine.nn.hr). Publisher: Narodne novine d.d.
- Coverage: HTML for most documents from **1990** onward. From **2023**, all documents in the official and international parts are also available as PDF, along with complete edition PDFs. Earlier PDFs exist only for some large documents, such as the budget. — [NN data access](https://narodne-novine.nn.hr/data_access.aspx)
- ELI URLs follow the pattern `/eli/sluzbeni/2023/40/721`. Each page embeds RDFa, and appending `/rdf` or `/json-ld` returns RDF/XML or JSON-LD. ELI vocabularies can be downloaded in RDF/XML. — [NN data access](https://narodne-novine.nn.hr/data_access.aspx); [NN ELI implementation](https://narodne-novine.nn.hr/nn_eli_implementation.aspx); [About ELI](https://narodne-novine.nn.hr/about_eli.aspx)
- **NN API** (https://narodne-novine.nn.hr/nn_api.aspx): no authentication; limit 3 requests per second.
  - `GET /api/index` lists the years that have ELI metadata.
  - `POST /api/editions` takes `{part: SL|MU, year}`.
  - `POST /api/acts` takes `{part, year, number}`.
  - `POST /api/act` takes `{part, year, number, act_num, format: JSON-LD|RDF/XML}` and returns type, dates, issuing institution, Eurovoc and NN subject terms, and HTML/PDF links.
  - The ads part (OG) is not covered.
  - Source: [NN API](https://narodne-novine.nn.hr/nn_api.aspx)
- Bulk options: per-year **XLSX/CSV lists of all regulations**; a cascading `sitemap.xml` with one file per edition, listing both NN and ELI URLs; and full-edition PDFs from 2023. There is no single archive download. — [NN data access](https://narodne-novine.nn.hr/data_access.aspx)
- Licence: access is "free, anonymous, open to all". The terms state that content is copyright-protected and usable "under conditions set by law", and no open licence is named. — [NN data access](https://narodne-novine.nn.hr/data_access.aspx)
- A third-party **MCP server for NN ELI** exists on PyPI as `hr-eli-mcp`. — [PyPI hr-eli-mcp](https://pypi.org/project/hr-eli-mcp)
- NN is listed in EU N-Lex as the Croatian national-law source. — [N-Lex HR](https://n-lex.europa.eu/n-lex/legis_hr/nn_hr_form?lang=hr)
- The national open-data policy (May 2025) from the Ministry of Justice, Public Administration and Digital Transformation (MPUDT) covers the national portal (data.gov.hr). — [Politika otvorenih podataka 2025](https://mpudt.gov.hr/UserDocsImages/dokumenti/Portal%20otvorenih%20podataka,%20svibanj%202025/Politika%20otvorenih%20podataka%20svibanj%202025.pdf)

**Sudska praksa: Portal sudske prakse Vrhovnog suda RH** (https://sudskapraksa.csp.vsrh.hr)
- Run by the Supreme Court's Centre for Case Law. It has a user manual, and most decisions are stored as PDF. — [User manual](https://sudskapraksa.vsrh.hr/static/pdfs/hr/Priru%C4%8Dnik%20za%20korisnike.pdf); [Older instructions](https://www.vsrh.hr/CustomPages/Static/HRV/Files/Upute%20Sudska%20praksa.pdf)
- EU e-Justice lists it as Croatia's national case-law database. Croatia's ECLI implementation is described on e-Justice. — [e-Justice national case law HR](https://e-justice.europa.eu/topics/legislation-and-case-law/national-case-law/hr_hr); [e-Justice ECLI](https://e-justice.europa.eu/topics/legislation-and-case-law/european-case-law-identifier-ecli/hr_hr)
- I found no API or bulk download. A Council of Europe analysis covers case-law harmonisation mechanisms. — [CoE analysis](https://rm.coe.int/analiza-mehanizama-za-harmonizaciju-sudske-prakse/1680adc935)

**Ustavni sud RH** (https://www.usud.hr)
- Under its rules of procedure the Court publishes its case law on its website. Significant decisions are also published in Narodne novine and so become reachable via the NN API and ELI. — [Poslovnik (usud.hr PDF)](https://usud.hr/sites/default/files/dokumenti/Poslovnik_Ustavnog_suda_Republike_Hrvatske_-_procisceni_tekst_Narodne_novine_br._83-14.pdf)
- Third-party mirrors: informator.hr has a Constitutional Court filter, and zakon.hr indexes the Court's decisions published in NN. — [informator.hr USUD](https://informator.hr/sudske-odluke?courts%5B%5D=USUD); [zakon.hr example](https://www.zakon.hr/c/sudska-praksa/52603/)

**Zakon.hr** (https://www.zakon.hr), a private consolidated-law service
- It offers free-to-read consolidated texts ("pročišćeni tekst") and mirrors Supreme Court, Constitutional Court, CJEU and ECtHR decisions. Its banner shows "Baza je ažurirana 08.11.2026. zaključno sa NN 128/26", so it was active as of Nov 2026. — [zakon.hr Ustavni zakon o USRH](https://www.zakon.hr/z/137/ustavni-zakon-o-ustavnom-sudu-republike-hrvatske); [zakon.hr podzakonski](https://www.zakon.hr/c/podzakonski-propis/671452/)
- It is a commercial site, offers no open licence, and has no API, so it is readable but not reusable.

**Hrvatski sabor (parliament)**
- OGP commitment HR0032 (parliamentary transparency) reports that the technical preconditions for an API exist, but the API was "yet to be realized". API access covered only archive data from the former website, and voting data covered plenary sessions only. The OGP page is undated and the situation may have changed. — [OGP HR0032](https://opengovpartnership.org/members/croatia/commitments/HR0032)
- A 2023 GONG/CDT regional "open institutions" report ranks the Sabor's open data below several regional peers. — [Otvorene institucije 2023 HR parliament](https://www.otvoreneinstitucije.cdtmn.org/2023/assets/docs/hrv_parl23.pdf)
- Member data is available via OpenSanctions (`hr_sabor`), IPU Parline, and Wikipedia. — [OpenSanctions hr_sabor](https://www.opensanctions.org/datasets/hr_sabor/); [IPU data](https://data.ipu.org/parliament/HR)
- **ParlaMint-HR**, part of ParlaMint 4.1: transcripts of Sabor debates covering 29 parliaments, mostly 2015 to mid-2022. It ships as TEI, linguistically annotated TEI (ParlaMint.ana, [hdl 11356/1911](https://clarin.si/repository/xmlui/handle/11356/1911)), CoNLL-U, TSV speech metadata, and vertical files. A plain version is at [hdl 11356/1912](https://www.clarin.si/repository/xmlui/handle/11356/1912). Statistics are on GitHub at clarin-eric/ParlaMint `v4.1/Build/Metadata`. It is browsable in LINDAT TEITOK. — [CLARIN.SI 1911](https://clarin.si/repository/xmlui/handle/11356/1911?show=full); [INZ](https://inz.si/en/objava/multilingual-comparable-corpora-of-parliamentary-debates-parlamint-4-1/); [LINDAT TEITOK](https://lindat.mff.cuni.cz/services/teitok/parlamint-41)
- **ParlaSpeech-HR 2.0** (speech plus aligned transcripts from the Sabor, for ASR): [hdl 11356/1914](https://clarin.si/repository/xmlui/handle/11356/1914?show=full), also on Hugging Face as `classla/ParlaSpeech-HR`. An earlier version is at [hdl 11356/1494](https://www.clarin.si/repository/xmlui/handle/11356/1494?show=full). ParlaSpeech 3.0 is the multilingual collection. — [B2FIND ParlaSpeech 3.0](https://b2find.eudat.eu/dataset/a9eb8283-346d-539a-916d-428ceba77e82); [ParlaClarin 2022 paper](https://aclanthology.org/2022.parlaclarin-1.16.pdf); [arXiv 2409.15397](https://arxiv.org/pdf/2409.15397)
- **yu1Parl** (Yugoslav-era parliamentary corpus) is listed on CLARIN.SI concordancers. — [CLARIN.SI FAQ for Croatian](https://www.clarin.si/info/k-centre/faq4croatian/)

### Inferences
- Croatian copyright law generally excludes official legislative and judicial texts from protection, which would make NN and case-law content reusable despite NN's "copyright" wording. This is not verified here and should be confirmed against Zakon o autorskom pravu (NN 111/21), Art. 8 or similar.
- For a complete harvest of Croatian legislation, the best pipeline is: NN sitemap → ELI `/json-ld` per act → HTML text. The API alone only covers editions that have ELI metadata.

### Gaps
- The number of decisions on the Supreme Court portal; whether usud.hr has a searchable decisions database (its own "Odluke i rješenja" pages were not fetched); and any API for either.
- **e-Savjetovanja** (https://esavjetovanja.gov.hr): no search results on open data and export features. It is a known live public-consultation portal, not verified here.
- Sabor current state: whether **e-Doc Sabor** (edoc.sabor.hr), vote records or transcripts ("Fonogrami") are exportable. Not verified.
- City and county gazettes ("Službeni glasnik" / "Službeni glasnik Grada Zagreba", county "Službeni vjesnik"): not researched in this pass.
- "Registar propisa" and "DIP" (Državno izborno povjerenstvo, election results open data): not verified this pass. DIP results are known to be published at izbori.hr, also unverified.
- The ParlaMint-HR token and speech counts and its CC licence: ParlaMint is generally CC BY 4.0, but this was not confirmed here.

## 3. Language resources and NLP

### Takeaway
Croatian is unusually well served. CLARIN.SI, the Slovenian CLARIN node, which also acts as a K-centre for South Slavic, hosts most downloadable corpora, lexicons and models. Highlights:
- **CLASSLA-web.hr**: 2.7 billion tokens.
- **MaCoCu-hr**: 2.4 billion words.
- **hrWaC**: 1.4 billion tokens, CC BY-SA.
- **hr500k**: gold-standard annotated corpus.
- **hrLex**: 186k lexemes.
- **BERTić** model and the CLASSLA-Stanza pipeline.
- **ParlaMint/ParlaSpeech**.

IHJJ runs many free online (read-only) dictionaries: Struna, Mrežnik, pravopis.hr, rjecnik.hr and others, plus Riznica (100M tokens). Historical dictionaries are on CroDiP (ffzg). On Hugging Face, YugoGPT (7B, Mistral-based) and community datasets (Croguana, ZNANJE) are available.

### Cited Findings
**CLARIN.SI Croatian resources** (repository https://www.clarin.si/repository; FAQ for Croatian https://www.clarin.si/info/k-centre/faq4croatian/). All entries in this block come from the [CLARIN.SI FAQ for Croatian](https://www.clarin.si/info/k-centre/faq4croatian/) unless another source is given; `hdl` = http://hdl.handle.net/11356/NNNN.
- Concordancers (free; some need login): noSketch Engine (clarin.si/ske, /noske), KonText (clarin.si/kontext).
- General corpora:
  - **CLASSLA-web.hr**: 2.7 billion tokens.
  - **hrWaC**: 1.4 billion tokens. The 2.1 release is deduplicated, diacritic-restored and annotated, under **CC BY-SA 4.0** ([B2FIND](https://b2find.eudat.eu/dataset/96101676-5343-5181-8035-089ed5655748)). The Hugging Face card says CC BY-SA 3.0, which conflicts ([HF hrwac](https://huggingface.co/datasets/hrwac/blob/main/README.md)).
  - **Riznica** (IHJJ): 100 million tokens; also at https://riznica.ihjj.hr.
  - **Croatian National Corpus (HNK)**, Institute of Linguistics, FFZG: filip.ffzg.hr.
- **MaCoCu-hr** ([hdl 1806](http://hdl.handle.net/11356/1806)): 2.4 billion words, the largest Croatian corpus, crawled from .hr in 2021–2022 ([B2FIND 2.0](https://b2find.eudat.eu/dataset/b9661745-d824-5a23-83f2-8f259570b492)). Also MaCoCu-hr-en parallel ([hdl 1814](http://hdl.handle.net/11356/1814)) and MaCoCu-Genre ([hdl 1969](http://hdl.handle.net/11356/1969)).
- Annotated corpora:
  - **hr500k 2.0**: about 500k manually annotated tokens covering tokenisation, morphosyntax, lemmas and NER; about half also has UD dependencies ([hdl 1792](http://hdl.handle.net/11356/1792); [B2FIND](https://b2find.eudat.eu/dataset/35627c8f-528e-5e6f-8bdb-daff1e505bce)).
  - **ReLDI-NormTagNER-hr** ([hdl 1793](http://hdl.handle.net/11356/1793)).
  - **UD_Croatian-SET** treebank (github.com/UniversalDependencies/UD_Croatian-SET).
  - Raput (clinical/typical speakers).
- Lexicons:
  - **hrLex** ([hdl 1232](http://hdl.handle.net/11356/1232)): 186,743 lexemes and 6,428,577 entries.
  - hrMWELex ([1177](http://hdl.handle.net/11356/1177)), HyperVerb ([1683](http://hdl.handle.net/11356/1683)), WeSoSlaV ([1846](http://hdl.handle.net/11356/1846)), LiLaH emotion lexicon ([1318](http://hdl.handle.net/11356/1318)).
- Datasets:
  - Sentiment news ([1342](http://hdl.handle.net/11356/1342)), FRENK offensive language ([1462](http://hdl.handle.net/11356/1462)), COPA-HR ([1404](http://hdl.handle.net/11356/1404)), DIALECT-COPA Chakavian ([1766](http://hdl.handle.net/11356/1766)), ParlaSent ([1868](http://hdl.handle.net/11356/1868)).
  - 24sata article archive ([1410](http://hdl.handle.net/11356/1410)) and 24sata comments ([1399](http://hdl.handle.net/11356/1399)).
  - EMMediaTopic ([1991](http://hdl.handle.net/11356/1991)), Twitter corpus ([1054](http://hdl.handle.net/11356/1054)), Twitter-HBS ([1482](http://hdl.handle.net/11356/1482)), SETimes.HBS ([1461](http://hdl.handle.net/11356/1461)).
  - hrenWaC parallel ([1058](http://hdl.handle.net/11356/1058)), Tourism parallel ([1049](http://hdl.handle.net/11356/1049)), BERTić-data ([1426](http://hdl.handle.net/11356/1426)).
  - Mići Princ Chakavian ([1765](http://hdl.handle.net/11356/1765)), CLASSLAWiki-hr, ENGRI news, Tweet-hr.
- Tools and models:
  - **CLASSLA-Stanza** (github.com/clarinsi/classla), reldi-tokeniser, REDI diacritic restorer, CSMTiser, janes-ner.
  - The CLASSLA web annotator (clarin.si/oznacevalnik/eng).
  - Lemmatiser, tagger, parser and NER models (hdl 1829, 1827, 1832, 1826, 1836, 1322, 1340).
  - CLARIN.SI-embed.hr embeddings (hdl 1790); fastText hr vectors.
- Other: CroLTeC learner corpus (TEITOK); TalkBank resources (HrAL spoken corpus, Kovačević, CHILDES-hr); MetaShare items CroSentilex, CROVALLEX, SETimes; **CroWN** Croatian WordNet (metashare.ilsp.gr, croatian-wordnet-v10).
- University of Rijeka Faculty of Maritime Studies repository: English–Croatian word lists and CROWD-5e affective norms (pfri:2518, 2495, 2614).
- Psycholinguistic databases: megahr.ffzg.unizg.hr and the HLB database (polin-hlb.erf.hr); CroDeriV (verb morphology, FFZG); CongraCNet (emocnet.uniri.hr).

**Online dictionaries and portals (free to read; mostly no bulk download).** All entries come from the [CLARIN.SI FAQ for Croatian](https://www.clarin.si/info/k-centre/faq4croatian/) unless another source is given.
- **Hrvatski jezični portal** (hjp.znanje.hr): search over the Novi Liber dictionary database.
- **IHJJ** (ihjj.hr) runs these:
  - Pravopis (pravopis.hr)
  - Školski rječnik (rjecnik.hr)
  - Frazemi (frazemi.ihjj.hr)
  - Valencije (valencije.ihjj.hr)
  - Kolokacije (ihjj.hr/kolokacije/)
  - Osobna imena (osobno-ime.hr)
  - MetaNet.HR (metanet.hr)
  - AirFrame (airframe.jezik.hr)
  - Dublete (dublete.jezik.hr)
  - RetroGram, pre-Illyrian grammars (retrogram.jezik.hr)
  - Terminology portal (nazivlje.hr)
- **Struna**, the Hrvatsko strukovno nazivlje terminology database (http://struna.ihjj.hr). IHJJ has run it since 2008. It holds several tens of thousands of terms across about 10 fields, and is publicly open to read. — [Hrčak article](https://hrcak.srce.hr/file/282453); [Struna project report](https://www.fkit.unizg.hr/images/50010168/STRUNA_FKIT-web_20032012.pdf)
- **Mrežnik**, Hrvatski mrežni rječnik (IHJJ). It was an HRZZ project from 1 Mar 2017 to 31 Jul 2021 and continues as an internal IHJJ project. — [Hrčak](https://hrcak.srce.hr/file/449144)
- **LZMK** (Leksikografski zavod Miroslav Krleža, lzmk.hr): online encyclopedias and lexicons, including the Dictionary of Croatian Exonyms (egzonimi.lzmk.hr).
- Other online lexical resources:
  - Croatian idiom dictionary on Lexonomy
  - kontekst.io/hrvatski
  - Termania
  - Wječnik (hr.wiktionary.org)

**Historical dictionaries and Old Croatian / Glagolitic**
- **CroDiP**, the Croatian Old Dictionary Portal (crodip.ffzg.hr): digitised dictionaries from the 16th to 19th centuries. — [CLARIN.SI FAQ](https://www.clarin.si/info/k-centre/faq4croatian/)
- The Boras & Mikelić project on older Croatian dictionaries in digital form covers Vrančić, Mikalja, Habdelić, Belostenec and others. The source is a 2003 poster, and a later Libellarium article covers the same topic. — [Libellarium: Digitization of older Croatian dictionaries](https://morepress.unizd.hr/journals/index.php/libellarium/article/view/3829)
- IHJJ put online a digitised edition of the historical **Rječnik hrvatskoga kajkavskog književnog jezika**, which is related to Belostenec's Gazophylacium of 1740. — [Croatia Week](https://www.croatiaweek.com/?p=102741)
- **Staroslavenski institut** (stin.hr):
  - It has worked on an online dictionary of the Croatian redaction of Church Slavonic ([Slovo 74, 2024 via Hrčak](https://hrcak.srce.hr/file/470872)). An e-version of the *Rječnik crkvenoslavenskoga jezika hrvatske redakcije* is planned ([Hrčak 2025](https://hrcak.srce.hr/file/502868)).
  - It also runs the Croatian Cyrillic Heritage project, CroCyrHe ([stin.hr](https://stin.hr/?p=11749)).
  - Its journal *Slovo* is on Hrčak.

**Hugging Face and LLMs**
- **BERTić** (`classla/bcms-bertic`, plus a generator variant): ELECTRA-style, trained on about 8 billion tokens of HR/BS/SR/ME web text, freely available. — [arXiv 2104.09243](https://arxiv.org/pdf/2104.09243); [HF](https://www.huggingface.co/classla/bcms-bertic-generator)
- Further BCMS encoders were built by additional pretraining. — [arXiv 2404.05428](https://arxiv.org/pdf/2404.05428)
- **YugoGPT** (`gordicaleksa/YugoGPT`): a 7B base model for BCS based on Mistral 7B, trained on "tens of billions" of BCS tokens, with no instruction tuning. A GGUF quantisation exists as `alkibijad/YugoGPT-GGUF`, whose card says Apache-2.0. — [HF YugoGPT](https://huggingface.co/gordicaleksa/YugoGPT); [HF GGUF](https://huggingface.co/alkibijad/YugoGPT-GGUF/blob/main/README.en.md)
- **Croguana** (HF org) publishes Croatian datasets: hr-curated-text, hr-arithmetic, hr-wiki-instruct, hr-bible, NER and synthetic chats. — [HF croguana](https://huggingface.co/croguana/collections)
- **ZNANJE** (`procesaur/ZNANJE`): a scientific corpus that includes Croatian publications from Dabar. — [CLARIN.SI FAQ](https://www.clarin.si/info/k-centre/faq4croatian/)
- Speech and ASR:
  - **NVIDIA FastConformer** Croatian ASR model (`nvidia/stt_hr_fastconformer_hybrid_large_pc`). — [HF](https://huggingface.co/nvidia/stt_hr_fastconformer_hybrid_large_pc)
  - **ParlaSpeech-HR** ASR dataset (see section 2).
  - An MFA (Montreal Forced Aligner) corpus and model built on ParlaSpeech. — [MFA docs](https://mfa-models.readthedocs.io/en/latest/corpus/Croatian/ParlaSpeech.html)
  - A dialect-adaptation LLM paper uses Chakavian data. — [arXiv 2404.08092](https://arxiv.org/pdf/2404.08092)
- **Common Voice Croatian**: Mozilla distributes Common Voice through the Mozilla Data Collective. The Croatian *Spontaneous Speech 3.0* release is tiny: 4 clips, 0.01 h, 0 h validated. — [Mozilla Data Collective](https://prod.datacollective.mozillafoundation.org/datasets/cmmy9phqr0064nz07v3w1pfww)
- An older LDC resource exists, *West Point Croatian Speech* (LDC2005S28); it is paid, not open. — [LDC](https://catalog.ldc.upenn.edu/LDC2005S28)

### Inferences
- For bulk open text, the best sources are MaCoCu-hr (2.4B words), CLASSLA-web.hr (2.7B tokens) and hrWaC (1.4B). All are downloadable from CLARIN.SI, mostly under CC BY-SA. The IHJJ dictionaries are read-only web services with no stated open licence or export.
- Common Voice is a weak Croatian speech source. ParlaSpeech-HR is the main open Croatian ASR dataset.

### Gaps
- Licences for each CLARIN.SI item were not checked one by one; MaCoCu is typically CC0, but that is unconfirmed. Sizes are missing for many datasets.
- Not verified this session:
  - Croatian Wikipedia dumps (https://dumps.wikimedia.org/hrwiki/)
  - The main Common Voice Croatian hours, as opposed to Spontaneous Speech
  - Croatian HF LLMs beyond YugoGPT: e.g. GaMS/Gemma-based BCMS models, "Hrvatski LLaMA", OpenEuroLLM/EuroLLM coverage of hr
  - The URL and digitisation status of the Rječnik JAZU (Rječnik hrvatskoga ili srpskoga jezika)
  - Whether a Mikalja *Blago* (1649) scan is online
  - The current status of the CroWN download
- The HNK (filip.ffzg.hr) access terms and current status (online or defunct) were not checked.

## 4. Education (open educational resources)

### Takeaway
CARNET's **Edutorij** hosts the e-Škole digital educational content (DOS) and teacher-made materials, open with no login. The DOS are CC-licensed, but sources disagree on the exact variant: the 2021 slides say BY-NC-SA 3.0 HR.

### Cited Findings
- e-Škole DOS: 90 DOS across 22 subjects for grades 5–8, plus 8 interdisciplinary DOS. 47 are modular lessons and 43 are interactive video lessons. They are on Edutorij and need no login. — [gov.hr: Digitalni obrazovni sadržaji](https://gov.hr/hr/digitalni-obrazovni-sadrzaji-kao-pomoc-u-ucenju/1096); [CARNET e-Škole DOS](https://www.carnet.hr/en/?p=8596); [CARNET webinar PDF](https://www.carnet.hr/wp-content/uploads/2021/09/Pouci-na-digitalni-nacin-uz-e-Skole-sadrzaje.pdf)
- Licence: a 2017 CARNET call describes the DOS as OER under a CC licence allowing use, adaptation and sharing. 2021 CARNET material names **CC BY-NC-SA 3.0 HR**. — [CARNET 2017 call](https://os-tujevic-krivodol.skole.hr/wp-content/uploads/sites/1403/2024/02/CARNet-DOS-i-Edutorij-poziv-uciteljima-2017.pdf); [CARNET 2021 webinar](https://www.carnet.hr/wp-content/uploads/2021/09/Pouci-na-digitalni-nacin-uz-e-Skole-sadrzaje.pdf)
- Edutorij is the repository for both e-Škole content and teacher-created content. — [CARNET](https://www.carnet.hr/en/?p=778)
- More than 100 DOS modules were published during the e-Škole pilot. — [dnevnik.hr](https://dnevnik.hr/vijesti/tech/objavljeno-vise-od-100-modula-digitalnih-obrazovnih-sadrzaja-kroz-pilot-projekt-e-skole---509750.html)

### Inferences
- The NC licence means Edutorij content can be read and reused non-commercially, but cannot be included in commercial datasets.

### Gaps
- Not verified this session:
  - The Edutorij URL (edutorij.e-skole.hr) and its current object count
  - Loomen (CARNET Moodle; content mostly closed)
  - Croatian MOOCs
  - Školska knjiga / Profil Klett open materials (generally closed, publisher-licensed)
  - The Croatian Digital Educational Content for secondary schools from later e-Škole phases
  - Whether Hrčak, Dabar and Edutorij are federated in a national OER search
