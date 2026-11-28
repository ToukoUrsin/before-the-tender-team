# Signal: a dated physical failure notice precedes the tender (infra-failures)

Researcher: infra-failures sub-agent, 28 Nov 2026. Everything below checked today unless marked "not checked".

## Verdict

PARTIAL, strong for one variant: **indoor-air, structural or fire failure of a public building -> temporary or replacement modular premises tender**. 9 Finnish pairs with both URLs and a hard link (plus 2 inferred, 2 misses), lead 36 to 578 days, median 189. Two of them are health buildings (Armila health station, OYS psychiatry). Backward check: of 12 TED temporary-premises procedures caused by a failure, 10 had a public dated signal before the tender. Bridges, water mains, rail and lifts: no usable archive or no pairs in the time box.

## Rule

1. When a Finnish public body publishes (news, city "sisäilmatiedote", condition-survey PDF, board item) that users of a building have to leave it because of indoor air, moisture, microbes or structural failure ("siirrytään väistötiloihin", "tiloista on siirryttävä pois", "väistötiloja etsitään"), predict a **temporary premises tender (modular / siirtokelpoiset tilat / tilaelementit, often rented 3 to 10 years)** from the same buyer within 1 to 9 months (often an urgent VEAT direct award), then a **design and renovation or new-build tender** within 6 to 18 months.
2. If the building is a hospital or health centre (wellbeing county = hyvinvointialue), the same notice also predicts relocation of clinical functions and laboratories: equipment moves, new installs, and lab fit-outs in the temporary space.

Whom to contact: the buyer's premises unit (tilapalvelut / toimitilat / kiinteistöpalvelut of the city or the wellbeing county), and for hospitals the county's medical-technology unit (lääkintätekniikka) and the lab operator (e.g. Nordlab in the Oulu case). Suppliers that gain: modular-building lessors first; then design firms; for hospital cases, medtech and lab-equipment vendors.

## Sources (where the signal is public and how the date is known)

| Source | What | How the date is defended |
|---|---|---|
| Yle news (yle.fi/a/74-…) | Local news on school / building closures | Article publication timestamp on the page (fetched today) |
| Kaleva (kaleva.fi) | Oulu region news | Article timestamp (fetched today) |
| STT Info press releases (sttinfo.fi) | Wellbeing county press releases | Release timestamp |
| City WordPress uploads, e.g. salo.fi/wp-content/uploads/2022/12/2022-12-01-…-sisailmatiedote.pdf, nurmijarvi.fi/wp-content/uploads/2023/05/…kuntotutkimus-27.4.2023… | Indoor-air bulletins and condition surveys | Upload month in the URL path (/YYYY/MM/) = earliest month it was public; document date printed in the PDF and file name; PDF metadata creation date |
| City document sites with dated paths, e.g. turku.fi/sites/default/files/document/varissuon-koulu-tutkimusraportti-…-22.5.2023.pdf, ah.turku.fi/kh/2023/0320007p/… | Survey reports, city board items | Report date in file name; meeting date in path (kh/2023/0320 = city board 20.3.2023) |
| Helsinki KASKO indoor-air working group bulletins (hel.fi/static/kymp/kunnossapito/rakennukset/sisailmaryhma-kasko/kasko-sisailmatyoryhma-kokoustiedote-YYYY-MM-DD.pdf) | Helsinki school indoor-air group | Date in file name (not paired yet) |
| School news pages, e.g. nokia.inschool.fi/Kankaantaan+koulu/news/… | Bulletins to parents | Date in the bulletin (not paired yet) |
| Tender side: TED search API, full-text queries on buyer-country=FIN: "sisäilma" (317), "sisäilmaongelm*" (164), "väistötila*" (300), "tilaelement*" (88) | Contract notices, VEATs | TED publication date |

Automatic discovery: TED tender texts themselves name the failure ("sisäilmaongelmista kärsivän koulurakennuksen", "Pyhäselän terveysasemalla on todettu sisäilmaan liittyviä ongelmia", "aluehallintovirasto … sisäilmaongelmat"). So the pipeline is: crawl city upload folders / news for indoor-air words -> watchlist per building -> match TED/Hilma notices by buyer + building name.

## Measured numbers

- TED, Finland, full text: 317 notices mention "sisäilma", 300 "väistötila*", 88 "tilaelement*" (cached in /bulk2/runs/prompthack-viran/work/infra-failures/ted_cache).
- Pairs with a hard link (tender names the signal, or same buyer + same building): 9. Lead days from the earliest public signal, sorted: 36, 78, 131, 177, 189, 235, 263, 442, 578. Median 189 days. 2 of 9 within 3 months, 4 of 9 within 6 months. Inferred pairs: 2 (Härkämäki 183, Pansio 379).
- Backward sample (all Finnish temporary / modular premises procedures on TED 2023-2026 that I could classify, 22 procedures):

| Class | Count | Procedures (TED) |
|---|---|---|
| Failure-driven, public dated signal before the tender, hard link | 8 | Varissuo 684650-2023, Syrjälä 38863-2024, Salo Torikatu 98046-2024, Armila 333468-2024, Muistola 254194-2025, Hollola Kangas 709269-2025, Turku Kauppahalli 580084-2026, Peltola 746380-2026 |
| Failure-driven, earlier public signal found but link inferred | 2 | Härkämäki daycare 678445-2023 (Turku indoor-air reports 2020-2021, thermal-imaging report 9.5.2023 on turku.fi), Pansio kitchen 93971-2026 |
| Failure named only in the tender text (no earlier public signal found = miss) | 2 | Pyhäselkä health centre VEAT 608926-2023, Pieksämäki fire station VEAT 602062-2025 |
| Planned renovation, no failure (the signal does not apply) | 5 | Malminkartano 272713-2024, Santahamina 41803-2025, Abraham Wetterin tie 95762-2026, Messukylä 270157-2026, Kalevanpuisto (Tammela renovation) 326486-2026 |
| Cause not found | 5 | Uusi-Summa 643263-2023, Piinokankatu 788831-2023, Lapland office modules 530814-2025, Senaatti A203375 604314-2026, Etelä-Pohjanmaa framework 380291-2025 |

  So: 12 of 17 classified procedures were failure-driven; 10 of those 12 (83%) had a public dated failure signal first (8 hard, 2 inferred).
- Forward rate (of N public failure notices, how many got a tender): NOT measured. No single archive; each city publishes its own. Many temporary premises are bought below the EU threshold (Hilma only) or found in existing buildings, so the forward rate onto TED will be well below 100%.
- Viran's dataset: 157 tender documents match failure words (sisäilma, kosteusvauri, mould, RAAC …); spot check of titles found no further pair. Its Hilma subset (2,517 FI notices to 2026-11-26) has no Taipalsaari module notice.

## Cases

| # | Signal date | Signal (URL) | Tender date | Tender (URL) | Days | Link type |
|---|---|---|---|---|---|---|
| 1 | 2025-03-12 | Yle: Muistola school, indoor-air symptoms, "väistötiloja etsitään pikaisesti", modular building likely https://yle.fi/a/74-20149227 | 2025-04-17 | Sastamala, Muistolan koulun väistötilat (rented modular school, 84 months, 330 pupils) https://ted.europa.eu/en/notice/-/detail/254194-2025 | 36 | Tender text names the signal ("sisäilmaongelmista kärsivän koulurakennuksen yhteyteen") + same buyer, same object |
| 2 | 2026-04-22 | Kaleva: microbial growth in OYS psychiatry building PS1, Peltola https://www.kaleva.fi/oysin-psykiatrian-tiloissa-peltolassa-poikkeamia-s/13461683 | 2026-10-28 | Pohde (North Ostrobothnia wellbeing county) VEAT, Peltola psychiatry temporary premises, modular KVR ~950 m2 https://ted.europa.eu/en/notice/-/detail/746380-2026 | 189 | Same buyer, same object; Kaleva 13.10.2026 ties the module to PS1 indoor air https://www.kaleva.fi/pohde-rakentaa-kiireella-vaistotilat-peltolaan/13708053 (EUR 6.7m, 10-year lease) |
| 3 | 2025-01-20 | Yle Svenska: Turku market hall sinking 7-11 mm/yr, wooden piles rotting https://yle.fi/a/7-10071035 ; follow-up 2025-09-17 https://yle.fi/a/74-20183427 | 2026-08-21 | Turku, Kauppahallin väistötilat, tilaelementin hankinta (KVR) https://ted.europa.eu/en/notice/-/detail/580084-2026 | 578 (338 from follow-up) | Same buyer, same object |
| 4 | 2022-12-01 | Salo indoor-air bulletin, Torikatu daycare: wet base floor, microbial damage in insulation, "kartoitetaan eri vaihtoehtoja" https://salo.fi/wp-content/uploads/2022/12/2022-12-01-Torikadun-paivakoti-Torikatu-11-sisailmatiedote.pdf | 2024-02-16 | Salo, Torikadun päiväkodin väistötilojen hankinta (modular temporary daycare, 5 years) https://ted.europa.eu/en/notice/-/detail/98046-2024 | 442 | Same buyer, same object |
| 5 | 2023-05 (upload month; survey dated 27.4.2023) | Nurmijärvi, Syrjäläntie 35 (Syrjälä school) moisture and indoor-air condition survey https://www.nurmijarvi.fi/wp-content/uploads/2023/05/Syrjalantie-35_Klaukkala_kosteus-ja-sisailmatekninen-kuntotutkimus-27.4.2023_liitteet.pdf | 2024-01-19 | Nurmijärvi VEAT, Syrjälän koulun väistötilan hankinta, urgent ("kiireellisenä") https://ted.europa.eu/en/notice/-/detail/38863-2024 | 263 | Same buyer, same object (survey content per search snippet: damage beyond limits; PDF itself not opened) |
| 6 | 2023-03-20 (city board) / 2023-05-22 (survey) | Turku city board item: Varissuo school to temporary premises, modular solution "as quickly as possible" https://ah.turku.fi/kh/2023/0320007p/Images/2207422.pdf ; survey https://www.turku.fi/sites/default/files/document/varissuon-koulu-tutkimusraportti-sisailma-ja-kosteustekninen-kuntotutkimus-22.5.2023.pdf | 2023-11-10 | Turku, Varissuon koulun väistötilat https://ted.europa.eu/en/notice/-/detail/684650-2023 (also 673721-2023, 2023-11-06) | 235 / 172 | Same buyer, same object (board item content from search snippet; ah.turku.fi now redirects, not opened) |
| 7 | 2025-09-25 | Yle: Kristinestad Swedish lower and upper secondary school to temporary premises, moisture and indoor air https://yle.fi/a/74-20184916 | 2026-02-03 | Kristinestad, architect and lead design for the school renovation https://ted.europa.eu/en/notice/-/detail/77978-2026 ; structural design, new-build lower secondary 3,400 m2 https://ted.europa.eu/en/notice/-/detail/241315-2026 (2026-04-09) | 131 / 196 | Same buyer, same object (second-stage tender: design) |
| 8 | 2025-01-27 | Turku, Pansio school condition report https://www.turku.fi/sites/default/files/document/pansion-koulu-raportti-27.1.2025.pdf | 2026-02-10 | Turku, transportable rented kitchen and dining space for Pansio school https://ted.europa.eu/en/notice/-/detail/93971-2026 | 379 | Inferred (report content not opened) |
| 9a | 2023-12-12 | Yle: Armila health station (Lappeenranta) staff symptoms, renovation "not economically sensible", county director "extremely critical" https://yle.fi/a/74-20064613 | 2024-06-06 | Etelä-Karjala wellbeing county, tilaelementtien hankinta on the central-hospital site "Armilan hyvinvointiaseman toimintojen sijoituspaikkana", 4-year lease https://ted.europa.eu/en/notice/-/detail/333468-2024 ; follow-up Yle 2025-02-13 https://yle.fi/a/74-20143511 (emergency reception, memory clinic, psychogeriatric ward move in June 2025; blood sampling point closes) | 177 | Tender text names the building (same buyer, same object) |
| 9b | 2025-08-10 | Yle: Kankaan koulu (Hollola) destroyed by fire overnight, pupils moved https://yle.fi/a/74-20176689 ; Yle 2025-09-30: modular school planned https://yle.fi/a/74-20185874 | 2025-10-27 | Hollolan Tilapalvelu, Kankaan koulun uudisrakennus from tilaelementit, 2,300 m2; text: "tulipalossa tuhoutuneen koulun dokumentteja" https://ted.europa.eu/en/notice/-/detail/709269-2025 | 78 (27 from the Sept article) | Tender text names the signal |
| 9c | 2023-05-09 (and 2020-2021 reports) | Turku, Härkämäki daycare thermal-imaging report https://www.turku.fi/sites/default/files/atoms/files/lampokuvausraportti_harkamaen_paivakoti_kiwa_9.5.2023.pdf | 2023-11-08 | Turku, Härkämäen päiväkodin väistötilat https://ted.europa.eu/en/notice/-/detail/678445-2023 | 183 | Inferred (report content not opened) |
| 9 | not found | (Pyhäselkä health centre, Joensuu) | 2023-10-09 | Siun sote VEAT, modular buildings for Pyhäselkä health centre; text: "sisäilmaan liittyviä ongelmia … tiloista on siirryttävä pois terveydellisistä syistä mahdollisimman pian" https://ted.europa.eu/en/notice/-/detail/608926-2023 | ? | Tender names the failure; no earlier public signal found = a miss |
| 10 | not found (AVI inspection May 2025, per tender text) | (Pieksämäki fire station) | 2025-09-15 | Etelä-Savo wellbeing county VEAT, temporary premises for the fire station https://ted.europa.eu/en/notice/-/detail/602062-2025 | ~110 from the inspection | Tender names the failure; inspection not public = a miss |

## Open predictions (public now, no tender found on TED)

| Signal | Expected tender | Window | Status |
|---|---|---|---|
| Turku market hall: renovation "unavoidable", foundation strengthening EUR 12.8-13.6m, start early 2027 (Yle 2025-01-20, 2025-09-17) | Foundation / renovation works contract, Turku | Dec 2026 to Apr 2027 | TED full text "Kauppahallin" shows only the temporary-premises notice (checked today) |
| Pohde, Oulu: PS1 and PT1 buildings, microbial growth (STT 2026-11-18 https://www.sttinfo.fi/tiedote/72514729/oysin-ps1-rakennuksen-osastoille-on-loytynyt-vaistotilat?lang=fi); PT1 "planned for renovation"; Nordlab lab workroom being prepared in PS2; youth psychiatry ward move to PS3 in February | Renovation design for PT1/PS1; small fit-out and equipment purchases (lab, TMS/neuromodulation moves) | 2027 | Not on TED (checked "Peltola" notices in cache only) |
| Kristinestad: new lower secondary school, design tendered Feb and Apr 2026 | Works tender (new build ~3,400 m2) | 2027 | Not on TED yet (checked today) |
| Taipalsaari, Saimaanharju school (~130 pupils): Yle 14.10.2026 microbial damage and air leaks in exterior walls, ~40 with symptoms https://yle.fi/a/74-20251373 ; Yle 20.10.2026 move decided https://yle.fi/a/74-20252320 ; Yle 25.11.2026 education board decided to get modular units (tilaelementit) "as soon as possible" https://yle.fi/a/74-20258890 | Module rental or purchase (Hilma, or urgent direct award / VEAT); later repair or new-build design | Dec 2026 to Feb 2027 (Muistola took 36 days from news to contract notice; Syrjälä was an urgent VEAT) | No notice yet: TED full text "Taipalsaari" (396 notices) and Viran's Hilma subset to 2026-11-26 show only the Kutila canal (checked today). Same school went into modules once before: Yle 2016-04-05 https://yle.fi/a/3-8788085 |
| Nokia, Kankaantaa school: board 13.4.2026 moved teaching to temporary premises, space placed on Myllyhaka school grounds https://nokia.inschool.fi/Kankaantaan+koulu/news/5864?langid=2 | Temporary premises; then renovation or new-build design | likely already bought below EU threshold | No TED notice (full text "Kankaantaan", "Myllyhaan" checked today) |

Unpaired lead, health: Kemi central hospital, two operating rooms closed after water damage and microbes (Yle 2024-08-30 https://yle.fi/a/74-20108321); no matching TED tender found (full text "leikkaussali*", checked today).

## Other countries (same source type)

- Sweden, Norway, Denmark: municipal news and "inomhusmiljö"/"fukt"/"mögel" reports, "paviljong"/"moduler" tenders (Swedish "evakueringslokaler"). Not checked.
- Germany: "Schadstoffbelastung"/"Schimmel" school closures, "Containeranlage"/"Interimsbau" tenders. Not checked.
- UK: RAAC. DfE published a dated national list of schools with confirmed RAAC (first list 30 Aug 2023, 147 settings; update 19 Sep 2023, 174 settings: https://www.gov.uk/government/news/updated-list-of-education-settings-with-raac ; list at gov.uk/government/publications/reinforced-autoclaved-aerated-concrete-raac-management-information). DfE used 3 national temporary-accommodation suppliers, so many units went through central frameworks, not per-school tenders. Per-school pairs not checked.
- US: state/municipal facility condition assessments; Japan: school seismic/aging notices. Not checked.

## Limits

- No single register of failure notices: each Finnish city publishes on its own site; news covers the bigger ones. Forward rate not measurable today.
- Temporary premises are often below the EU threshold, so they appear only on Hilma (not checked: needs an API key) or as direct awards.
- Medical-device failures (e.g. broken gastroscope and bronchoscope, Mikkeli, VEAT 243308-2026 and 706249-2026) are named only in the VEAT itself: no public lead. Not a usable signal for Viran.
- Bridges: Digitraffic road traffic messages (situationType=WEIGHT_RESTRICTION) return only current messages; inactiveHours did not return history. No archive -> could only be collected forward. Not paired.
- Rail: Digitraffic rail trafficrestriction-notifications has history (2023 IDs returned), but these are mostly planned restrictions; not paired with Väylävirasto tenders in the time box.
- Water mains (VEETI, utility disruption notices): not checked.

## How to rerun

```
cd /home/ubuntu/work/prompthack-viran/hackathon/signals/proof/infra-failures
python3 -I tedq.py 'FT~"sisäilma" AND buyer-country=FIN' 3000
python3 -I tedq.py 'FT~"väistötila*" AND buyer-country=FIN' 3000
python3 -I tedq.py 'FT~"tilaelement*" AND buyer-country=FIN' 3000
python3 -I load.py      # merges the cache into /bulk2/runs/prompthack-viran/work/infra-failures/rows.json
```
Responses are cached by query hash in /bulk2/runs/prompthack-viran/work/infra-failures/ted_cache.
