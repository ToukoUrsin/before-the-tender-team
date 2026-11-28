# Paper trails nobody reads: the small public traces a building leaves before its tenders

Lane w3-construction-ground. Version 28 Nov 2026 18:01 UTC. Written while the work runs; parts marked "running" are not finished.

A result here is: a trace that was public on date S (a URL or an open-data query anyone can repeat), a call for tenders published later on date T (URL), the same building, and a one-sentence rule that joins them. Every count below was measured tonight on open data. Where there is one case and not a rate, it says so. Organisations only.

Pairs table (proof_table columns): `hackathon/signals/proof/w3-construction-ground-pairs.csv`, 339 rows, every lead positive. Work files: `/bulk2/runs/prompthack-viran/work/w3-construction-ground/` (own/, a1/ .. a6/, pics/).

**Audit, 28 Nov 2026 17:53 UTC:** one script re-fetched the tender end of every Hilma, Doffin and TED row in the pairs file from the live notice APIs: 321 of 321 publication dates equal the file, and all 321 are calls for tenders (two award rows were found this way and removed). Not re-fetched by that script: 12 SAM.gov rows (opened by hand tonight) and 6 Estonian rows (marked "not checked"). Script and result: `own/audit.py`, `own/audit_pairs.csv`.

**Still running (results will be added):** the aviation filing counted without hand-picking and on more federal buyers; Estonia's building register counted in full and Sweden's official gazette of building permits; new public bodies in the Norwegian and Estonian company registers; the map-edit clock for all of Europe.

## Short answer

Nine public traces now have dated two-ended cases. Five have forward counts and can run every morning (1 to 5; four beat a measured baseline, the aviation filing has a hit count only); two more are useful with tuning (6, 7):

| rank | trace | where | ahead of the WORKS call? | ahead of FIT-OUT calls? | how sure (counted forwards) | who else reads it | verdict |
|---|---|---|---|---|---|---|---|
| 1 | Energy certificate signed at building-permit stage | Finland, national register, open JSON and CSV, new rows within a day | in 52 of 154 buildings (median 71 days ahead); in 102 the works call was already out | yes: median 496 days ahead (middle half 139 to 769) | a certificate is a real designed building with name, address, floor area; 41 of 207 name-joined buildings got a fit-out call naming them within 4 years (a floor: frameworks hide the rest); 112 fit-out notices after against 20 before | nobody in sales: it is an energy-efficiency register | WORKS as a fit-out clock and a dated list of designed buildings; PARTIAL as a works warning |
| 2 | Borehole record named after the building | Norway, national ground-investigation register (NADAG), open map service | yes, the best of the lot: works call came after the record in 32 buildings (median 204 days), was already out in 36 | yes, few counted (9 calls, 47 to 851 days) | of 61 buildings older than 3 years: 17 followed by a named works call, 13 too late, 31 none found | geotechnical engineers | WORKS as a works warning in Norway; no Finnish equal (the Finnish borehole register is thin and undated) |
| 3 | Aviation obstruction filing for a new building or its crane | USA, FAA public case archive (yearly files, no login): 953,977 cases 2018 to 2026, 154,630 of them cranes or buildings, each with received date, coordinates, structure name, stated work dates | not the target (works side not measured; at El Paso the works contract was let before the crane filing) | yes: median 475 days ahead (220 to 1,262) on 9 buildings; calls for exam tables, medication dispensing, dental instruments, patient lifts | 12 new veterans' clinical buildings named in filings 2018 to 2024: 9 got a later fit-out call naming the facility, 1 an award notice only, 2 nothing; no baseline window measured | airports and pilots | WORKS on a small count, and the only trace here whose hits are medical devices; US federal buyers only so far; a filing exists only near an airport or for a tall structure |
| 4 | New company in the trade register named after a building, a rail line or a fibre network | Finland, PRH open data, exact business-ID join to Hilma | yes: the buyer itself is new | yes | 257 new buyers, median 381 days from registration to first notice; new fibre co-operatives 11 of 17 became buyers (median 271 days); new real-estate companies with a public-building word only 5 of 85 | credit-data firms, not tender sales | WORKS, narrow: sure for fibre and for companies a city owns, weak by name alone |
| 5 | Volunteer map edits (OpenStreetMap history) and the typed opening date | six Nordic and Baltic countries tested, data is global, no key | rarely: edit came first at 37 of 177 sites; median 427 days after the works call | yes: median 353 days ahead; 45 sites with a fit-out call in the 3 years after the edit against 16 in the 3 years before (602 named sites) | hospitals 15 of 42, schools 14 of 190, police and justice 3 of 11 | nobody in sales | WORKS as a fit-out clock that needs no satellite; DEAD as a works warning |
| 6 | Demolition call that names the building | Finland (Hilma), Norway (Doffin) | yes when it hits: median about 180 days | yes: median 556 days (17 calls, Finland) | calls older than 3 years: Finland 37 of 228 followed by a works call for the same building (15 of 34 when the wording says partial or interior demolition); Norway 32 of 101 | demolition firms only | PARTIAL: a tender read by the wrong trade; tune by wording |
| 7 | Noise notification for blasting, piling, demolition | Helsinki decisions index (open search API) | no: works call first at 60 of 93 sites (median 207 days before); demolition-only notices gave 2 works-call cases | only by hand: 4 real fit-out calls after against 1 before; a string match shows 7 against 8 | 3 hand-checked cases put the first fit-out call 24 to 122 days after the stated end of the noisy work | neighbours | PARTIAL: a clock for a project you already know, not a way to find one |
| 8 | Street-area work permit | Helsinki open permit layer | not shown | 3 pairs | cases only | nobody | PARTIAL, cases only |
| 9 | Project web domain registered by the public owner | Finnish .fi register (whois) | 2 clean cases; in 5 other projects the works call came first | 1 case | cases only | nobody | PARTIAL: cheap extra, not a method |

![scoreboard](/bulk2/runs/prompthack-viran/work/w3-construction-ground/pics/own_lane_scoreboard.png)

What this adds to the method: the works tender stays the clearest sign that a building will need furniture and devices (the buyer's own words). These traces do two other jobs. They say **when** (certificate, permit decision and map edit each start a clock to the fit-out calls, without waiting for a satellite pass), and three of them (borehole record, new company, permit-stage certificate) are public **before** the works tender in a counted share of cases. The aviation filing is the one that leads straight to medical-device calls.

Ranking logic: (how early) x (how sure) x (how few others see it). The certificate wins on sure and unseen; the borehole record wins on early; the trade register wins on exactness (no name matching at all).


## 1. The energy certificate nobody reads (Finland)

![energy certificate clock](/bulk2/runs/prompthack-viran/work/w3-construction-ground/pics/a3_energy_certificate_clock.png)

**Rule.** When a certificate with stage "Rakennuslupavaihe, uudisrakennus" (building-permit stage, new building) and a public use class is signed in the national register, that named building at that address is designed and its permit is being applied for. Expect the buyer's fit-out calls (furniture, kitchen, teaching and sports equipment, nurse call) about 5 to 25 months later; in one building of three the works call itself is still to come, within about 1 to 8 months.

**Where.** https://www.energiatodistusrekisteri.fi/api/public/energiatodistukset?where=[[["=","energiatodistus.perustiedot.laatimisvaihe",0]]]&limit=100&offset=0 (JSON) and https://www.energiatodistusrekisteri.fi/api/public/energiatodistukset/csv/energiatodistukset.csv (whole register, 147,131 certificates, 15,846 at permit stage for new buildings). No key. Fields: building name, street address, postcode, use class, heated floor area, heating system, signing time. The file fetched 28 Nov 2026 17:05 UTC already held a certificate signed 27 Nov 20:23. Whether older certificates showed that fast was not checked.

**Counted forwards.**
- Public-class permit-stage certificates 2018 to Nov 2026: 1,359 (1,263 buildings).
- Buildings certified 2019 to 2023: 648. A Hilma notice names 207 of them.
- Works call within 3 years either side: 154. After the certificate: 52 (median +71 days, middle half 37 to 243). Before it: 102 (median 163 days before).
- Fit-out call naming the building within 4 years after: 41 of 207 (median +496 days, middle half 139 to 769).
- Check against chance: fit-out notices naming the same buildings in the 4 years BEFORE the certificate: 20; after: 112.
- By class (joined / works call found / works call after certificate / fit-out after): schools 108/81/27/25; day care 63/54/14/6; health centres 6/3/2/2; hospitals 4/1/1/1; sports halls 9/4/3/3.
- 125 hand-screened pairs are in the pairs table: 74 works calls (median +92 days) and 51 fit-out calls (median +383 days), 6 of them medical.

**Cases** (certificate date re-read from the register, tender date from the Hilma API, 28 Nov 2026).

| building | what we saw | what we predicted | what happened |
|---|---|---|---|
| Haikaran koulu, Nivala | certificate 256666 signed 2022-02-07 | works call soon, furniture call within two years | works call 2022-04-05 (+57 days) https://www.hankintailmoitukset.fi/fi/public/procurement/68518/notice/97802/overview ; furniture call 2023-01-17 (+344 days) https://www.hankintailmoitukset.fi/fi/public/procurement/81053/notice/117654/overview |
| Raasakan koulu, Kannus | certificate 265766 signed 2022-04-19 | same | works call 2022-06-19 (+61 days); production-kitchen equipment call 2023-02-05 (+292 days) |
| Ylihärmän yläkoulu, Kauhava | certificate 302548 signed 2023-01-20 | same | works call 2023-03-26 (+65 days); physics and chemistry classroom equipment call 2023-12-21 (+335 days) |
| Tays Y-rakennus (child and adolescent psychiatry), Tampere | certificate 300158 signed 2023-01-05 | works call | main works call 2024-08-03 (+576 days) https://www.hankintailmoitukset.fi/fi/public/procedure/7845/enotice/10403/ |
| Mynämäki health centre | certificate 148934 signed 2019-06-28, 31 days AFTER the works call | too late for works; expect equipment | nurse-call and personal-alarm system call 2020-10-09 (+469 days) |

**False alarms and limits.** The certificate itself is rarely wrong (someone paid an engineer to certify a designed building). The errors are in the join: about 20 automatic pairs were removed by hand (street works, repairs, later phases, temporary premises, private foundations). 441 of 648 buildings could not be joined by name: private schools and care homes share the classes, many names are generic ("Päiväkoti"), and much fit-out is bought inside frameworks that never reach Hilma. Design-build contracts put the contractor tender before the certificate: that is the 102.

**What to tune.** Join by geocoded address, not name (fewer misses). Use the certificate's author (the engineering firm) to spot design-build (fewer "too late"). Add the new renovation stage from 2026.

**What a supplier does.** Pull the register each morning. Each new permit-stage certificate in school, day-care, health or sports classes goes on the list as "fit-out call expected in 5 to 25 months", with the floor area as a size hint. Call the buyer's project owner now.

**Open today** (certificate signed, no works or fit-out call found yet): TAYS F-rakennus laajennus, Tampere (signed 2026-11-25); Tuusulan Sotekeskus (2026-10-14); Pieksämäen uusi alakoulu (2026-09-18); Kaukajärvi-talo, Tampere (2026-10-05); Laakson yhteissairaala LJ, Helsinki (2026-09-02). Full open list: `/bulk2/runs/prompthack-viran/work/w3-construction-ground/a3/open_predictions.csv`.


**Round 2: where the certificate sits among the other clocks.** ![timelines](/bulk2/runs/prompthack-viran/work/w3-construction-ground/pics/a3_certificate_timelines.png)
- Order of the dated public events for one building (medians): certificate signed, then permit decision (+53 days, 516 buildings), then recorded start (+54 more), then bare soil on the satellite (certificate to bare soil +210 days, 49 sites), then the first map edit (+28 more), then the first fit-out call (certificate +513 days, 57 buildings), then completion (first fit-out call +166 days, 40 buildings).
- The certificate is the earliest clock. The permit decision is the tightest one: predicting the first fit-out call from the permit decision misses by a median 167 days (46 buildings), from the certificate by 202 days on the same buildings, from the satellite's bare-soil date by 216 days (31 sites), from the map edit by 190 days (31 sites).
- Permit decisions are open too: **Ryhti**, the national built-environment register, has an open API with 2.74 million permit records (decision, start and completion dates, use class), no key. Every record's timestamp is from November 2026, so the decision date is an event date, not a proven publication date; it could not be used as a two-ended signal tonight. Forward list: 782 new public-building permits decided in 2026 (251 planned, 259 started, 272 completed).
- With a street-address join added, fit-out buildings in the 648 rise from 41 to 53; on reading, about 7 of the 12 gained are right, so about 48. Fit-out notices after against before: 113 against 24.
- Commissioning-stage certificate: 153 of 703 buildings from 2018 to 2022 later got one, a median 632 days after the permit-stage one. Fit-out calls fall at a median 0.88 of the way between the two.
- Floor area: named fit-out calls at 5 of 266 buildings under 1,000 m2, 21 of 255 at 1,000 to 3,000, 8 of 67 at 3,000 to 6,000, 7 of 60 above. Where the notice states a value (18 buildings), value rises with area (rank correlation 0.51). Picture: `/bulk2/runs/prompthack-viran/work/w3-construction-ground/pics/a3_certificate_area_vs_fitout.png`.
- Strongest medical case: **HUS Tammisairaala, Helsinki** (33,322 m2). Saw: certificate 198201 signed 2020-10-13. Predicted: hospital equipment calls in about 1.5 to 2.5 years. Happened: fixed hospital equipment calls 2022-05-20 (+584 days) https://www.hankintailmoitukset.fi/fi/public/procurement/70974/notice/101458/overview and 2023-01-05 (+814 days) https://www.hankintailmoitukset.fi/fi/public/procurement/70974/notice/116727/overview
- Open list today: 451 public-class certificates signed since Jan 2024 with no fit-out call yet (schools 157, service housing 96, day care 86, sports halls 53, hospitals 11, health centres 8); about 30 look private by name.

**The same idea in Estonia (two buildings, cases only).** The building register (ehr.ee) is open without a key and lists every dated document of a building: https://livekluster.ehr.ee/api/document/v1/document/building/<code> . Whether a document was public on its own date was not checked.
- Pelgulinna riigigümnaasium, Tallinn (code 121355530). Saw: design-stage energy-label notice dated 2021-03-09. Happened: works call 2021-10-12 (+217 days) https://ted.europa.eu/en/notice/-/detail/515430-2021 ; teaching equipment call 2023-05-16 (+798 days) https://ted.europa.eu/en/notice/-/detail/291846-2023
- Narva Eesti Gümnaasium (code 118010011). Saw: building permit dated 2021-09-17. Happened: laboratory inventory call 2023-05-23 (+613 days) https://ted.europa.eu/en/notice/-/detail/307407-2023

Other countries, located and not tested: the Netherlands (EP-online, whole-register download), Sweden (Boverket energy-declaration API), Lithuania (Infostatyba). Whether they hold permit-stage records is not checked.


## 2. The drill rig files a public record (Norway)

![borehole register cases](/bulk2/runs/prompthack-viran/work/w3-construction-ground/pics/a2_nadag_borehole_register_cases.png)
![scoreboard](/bulk2/runs/prompthack-viran/work/w3-construction-ground/pics/a2_before_first_spade_scoreboard.png)

**Rule.** When a ground investigation named after a school, fire station, clinic or care home appears in Norway's national borehole register, the owner is preparing to build there; expect the works call on Doffin naming the same building, a median 204 days later.

**Where.** NGU NADAG open map service: https://geo.ngu.no/geoserver/nadag/ows (layer GU_oppdragsgiver, field opprettetdato = the day the record was created). Tender side: api.doffin.no. Signal date is the record's creation date, not the drill day: the register is filled a median 77 days after the last drill day (middle half 32 to 172, 160 records), when the consultant delivers the report.

**Counted forwards, one row per building.**
- 179 buildings with a fresh record 2019 to 2026 whose name carries a public-building word.
- Works call after the record: 32 (median 204 days). Works call already out when the record appeared: 36. Older than 3 years with no named works call: 31. Younger than 3 years, still open: 80.
- Records older than 3 years only (61): 17 followed, 13 too late, 31 none. Check against chance on these: 16 works calls naming the building in the 3 years before the record, 26 in the 3 years after.
- Records commissioned by a public body only (91): 20 followed (median 241 days), 14 too late, 18 none, 39 still open. Of all 32 leads, 21 are 90 days or more.
- Fit-out calls after the record: 9 counted (47 to 851 days); 5 are in the pairs table.

**Cases** (Doffin dates re-read tonight).

| building | what we saw | what we predicted | what happened |
|---|---|---|---|
| Stavanger legevakt (emergency clinic) | record "52309487 Stavanger legevakt" created 2024-04-24 | works call within a year | "Nye Stavanger Legevakt i nytt helsebygg på Ullandhaug - Totalentreprise", 2024-12-20 (+240 days) https://www.doffin.no/notices/2024-118383 |
| Rennebu brannstasjon (fire station) | record created 2021-08-12 | works call | 2022-08-12 (+365 days) https://www.doffin.no/notices/2022-322265 |
| Hessa skole, Ålesund | record created 2020-02-14, 17 boreholes | works call | design-build call 2022-10-07 (+966 days) https://www.doffin.no/notices/2022-942846 |
| Nye Aker sykehus, Oslo | record "DR Team Aker Nye Aker Sykehus" created 2025-11-05 | equipment calls | pre-qualification for a decontaminator for the sterile centre, 2026-04-09 (+155 days) https://www.doffin.no/notices/2026-106418 |
| Kløfta barnehage | record created 2021-03-29 | fit-out | loose furniture call 2021-11-23 (+239 days) https://www.doffin.no/notices/2021-335985 |

**False alarms and limits.** The date is the register's own creation stamp; no independent archive of it exists, so a daily re-poll is needed to prove it going forward. Three leads are exactly one calendar month, unexplained. Half the time the record is late (36 of 68 decided). 9 of the 32 hits lead by 31 days or less: too short to act on. 31 of 61 old records found no named works call: surveys for sales of land, extensions done by direct award, or name variants the join missed. The join is by name word plus building word in the notice text.

**What to tune.** Keep only records with 5 or more boreholes (a real building, not a pipe trench): counted, it changes little (13 followed of 45). Next lever, not measured tonight: the commissioner field (a record commissioned by the municipality's property arm is a building; one by the water utility is a pipe).

**What a supplier does.** Weekly query for new records with skole, barnehage, sykehjem, legevakt, brannstasjon in the name. For each: note the owner, ring the property arm, and watch Doffin for the design-build call.

**Open today.** 39 public-commissioner records with no works call yet, for example Nytt sykehjem Bryne (record 2026-09-27) and Hansnes skole (2026-11-11). List: `/bulk2/runs/prompthack-viran/work/w3-construction-ground/a2/live_open_signals.csv` (178 open signals of this and the demolition family).

**Finland has no equal.** The Finnish borehole register (GTK) covered 3 of 64 sites with a works call and has no registration date. DEAD here. Looking NADAG up by site coordinates instead of by name is dead too (3 of 15 sites).

**Sweden, archaeology decisions (one case).** The national archaeology assignment register (RAÄ, open API, no key, 32,291 assignments, 405 planned now) has dated County Board decisions on polygons but no project names. Of 152 Swedish sites, 13 had a decision in the 5 years before ground-break and 10 after: weak. The one two-ended case: Nya Gottsundaskolan, Uppsala: decision 2019-06-24 (assignment 201900734, 57 m from the site), then TED contract notice 515086-2020 "Gottsundaskolan" on 2020-10-30 (+494 days). Join by location only.


## 3. A new company in the trade register is a buyer that does not exist yet (Finland)

![trade register](/bulk2/runs/prompthack-viran/work/w3-construction-ground/pics/own_trade_register_new_buyer.png)

**Rule.** When a company named after a public building, a rail line or a village fibre network is registered, a new buying unit has been founded for that one project; its first calls for tenders (designer, builder, cable, furniture) follow under the same business ID, a median of about a year later.

**Where.** PRH open data, no key: https://avoindata.prh.fi/opendata-ytj-api/v3/companies?name=<word>&registrationDateStart=<date> and ?businessId=<id>. Signal date = the registration date of the business ID. How many days later a new company shows in the open API was not measured. Join: the buyer's business ID printed in the Hilma notice equals the registered ID. No name matching, so no wrong joins.

**Counted.**
- Hilma has 2,856 distinct buyer business IDs. 417 are newer than Nov 2017. 257 resolve in the register with a first notice after registration.
- Registration to first notice: median 381 days (middle half 173 to 728). 246 of 257 had at least 30 days, 188 at least 180 days.
- First notice is for services (design, consultants) 119, works 90, supplies 43.
- Counted forwards from the register (companies registered Jan 2018 to Nov 2024, then looked up in Hilma): fibre co-operatives 11 of 17 became buyers (median 271 days, middle half 191 to 421); real-estate companies with a public-building word in the name 5 of 85; companies named after a public facility without a real-estate word 5 of 72; water co-operatives 1 of 58.

**Cases** (registration from the PRH API, tender date re-read from the Hilma API, 28 Nov 2026; all 44 pairs in the table).

| company (business ID) | what we saw | what we predicted | what happened |
|---|---|---|---|
| Kiinteistöosakeyhtiö Laakson yhteissairaala (3202258-9) | registered 2021-03-30 | a hospital project company will start buying | first call 2021-11-20 (+235 days), "LYS Laakson yhteissairaalan allianssi; talousasiantuntija"; 5 calls so far |
| Turun Raitiotie Oy (3294389-8) | registered 2022-06-14 | tramway design and works calls | "Turun Raitiotie allianssihanke" 2023-10-11 (+484 days) |
| Kiinteistö Oy Lempäälän Uimahalli (3216682-2) | registered 2021-06-07 | swimming-hall builder and equipment calls | construction-management consultant call 2021-10-01 (+116 days); water-treatment system call 2022-02-06 (+244 days); 11 calls |
| Kerava-Sipoo Liikuntahallit Oy (3307983-5) | registered 2022-08-25 | hall works, then equipment | design-build works call 2023-08-17 (+357 days); sports equipment call 2025-04-02 (+951 days) |
| KKOy Tampereen Virastotalo (3206896-6) | registered 2021-04-26 | fit-out near the end of the renovation | "Tampereen kaupungintalon kalusteet" (furniture) 2025-06-08 (+1,504 days) |
| KKOY Runosmäen monitoimitalo (3152976-7) | registered 2020-08-20 | fit-out | AV equipment call 2024-01-12 (+1,240 days) |
| Kiinteistö Oy ADM (3307727-4) | registered 2022-08-26 | a museum building project | "Design Competition for the New Museum of Architecture and Design, Helsinki" 2024-04-14 (+597 days) |
| Törmäsen kuituosuuskunta (2942335-7) | registered 2018-09-26 | fibre network works and cable | network works call 2019-06-24 (+271 days); cable and accessories call 2019-07-16 (+293 days) |

**False alarms and limits.** By name alone the rate is poor: 80 of 85 new real-estate companies with a school, hospital or sports word never tendered in Hilma; most are private landlords named after a street ("Koulukatu"). The open data does not give the owner. A city-owned company is a buyer; a private one is not.

**What to tune.** Add the owner: the city's own list of subsidiaries or its board decision to found the company (lane w3-gates-wide reads those). Keep fibre co-operatives as they are: 11 of 17.

**What a supplier does.** Weekly query for new names with kuitu, kyläverkko, raitiotie, rata, uimahalli, monitoimitalo, kampus, sairaala, hyvinvointikeskus. One look at who owns it. A city-owned one goes on the list with "first call in about a year, designers first, equipment last".

**Open today.** Registered since Dec 2024 and not yet a buyer in Hilma (owner not checked): Kiinteistö Oy Akaan Hyvinvointikeskus (3562978-1, 2025-09-08); Kiinteistö Oy Porvoon Sairaalantien Palvelukoti (3577066-2, 2025-11-04).


## 4. The volunteer mapper (OpenStreetMap edit history)

![osm](/bulk2/runs/prompthack-viran/work/w3-construction-ground/pics/own_osm_mapper_clock.png)

**Rule.** When a mapper first tags a public building's plot as under construction, the fit-out calls naming that building follow, a median 353 days later; if the mapper also typed an opening date, the calls land before it.

**Where.** Full edit history of any map object, no key: https://api.openstreetmap.org/api/0.6/way/<id>/history.json (one version: /way/<id>/<version>.json; human page: https://www.openstreetmap.org/way/<id>/history). Signal date = the edit timestamp. Site list: the 1,490 Nordic and Baltic construction sites of lane w3-satellite-wide; their tender join is reused here.

**Counted.**
- All 1,490 sites have a dated construction edit. 673 of them could not be dated by satellite at all. So the edit history dates every site, the satellite 817.
- Edit against satellite: the first edit is a median 74 days after the first bare-ground scene (middle half -47 to +267); it came before the bare-ground scene at 34% of sites.
- Edit against the works call (177 sites): before it at 37; median 427 days after it (middle half 141 to 771). A mapper sees a fence, so the builder is already chosen.
- Edit against fit-out calls, counted forwards (602 named sites first mapped 2019 to 2023): a fit-out call naming the building in the 3 years after the edit at 45 sites (7.5%); in the 3 years before, 16 (2.7%). Hospitals 15 of 42 against 7; schools 14 of 190 against 6; police and justice 3 of 11 against 0; universities 3 of 33 against 0. Median lead 353 days (middle half 173 to 719).
- The construction tag stays a median 748 days (1,084 sites). Of 475 fit-out calls at sites with both a start and a finish edit, 51% fall inside that window, typically four fifths of the way through (median 195 days before the "finished" edit).
- Typed opening dates: 190 sites carry an opening_date tag (Finland 78, Sweden 48, Denmark 27, Norway 20, Estonia 14, Iceland 3). 178 of 183 were in the future when typed, a median 358 days ahead. The "finished" edit came a median 160 days after the typed date; 53 of 108 within 180 days either side.
- Scale, 28 Nov 2026 (taginfo): building=construction on 1,154,548 objects worldwide, landuse=construction 278,135, construction=school 1,867, construction=hospital 992, opening_date on 76,584 objects.

**Cases** (map version fetched with HTTP 200; Hilma and TED dates re-read tonight; Estonian tender dates come from the sister lane's table and were not re-read).

| building | what we saw | what we predicted | what happened |
|---|---|---|---|
| Bonäs skola, Pietarsaari | way 1414012928 version 1, 2025-07-11: construction=school and opening_date=2026-06-01 | furniture call before June 2026 | loose furniture call 2025-11-27 (+139 days) https://www.hankintailmoitukset.fi/fi/public/procedure/21920/enotice/35111 |
| Storbylegevakt (emergency hospital), Oslo | way 879982478 version 1, 2020-12-01; opening_date 2023-04-01 typed 2021-04-16 | medical fit-out before April 2023 | stretcher beds call 2023-01-19 (+779 days) https://ted.europa.eu/en/notice/-/detail/35587-2023 |
| Oulun vankila (prison) | way 1176388925 version 1, 2023-05-26: building=construction, construction=prison | kitchen and furniture calls | kitchen equipment call 2025-02-13 (+629 days) https://ted.europa.eu/en/notice/-/detail/99078-2025 |
| Karin kampus, Rauma | way 972314082 version 1, 2021-08-11 | first furnishing call | 2022-08-28 (+382 days) https://www.hankintailmoitukset.fi/fi/public/procurement/73141/notice/107140/overview |
| Sorrilan yhtenäiskoulu, Valkeakoski | way 233090072 version 3, 2024-07-30 | furniture call | 2024-11-21 (+114 days) https://ted.europa.eu/en/notice/-/detail/710968-2024 |
| Psykiatriatalo, Kuopio | way 709617434 version 3, 2022-12-21 | furniture call | 2023-01-31 (+41 days) https://ted.europa.eu/en/notice/-/detail/61049-2023 |
| Kaijonharjun päiväkoti, Oulu | way 1014636049 version 1, 2021-12-23 | (rare) works call still to come | works call 2022-07-14 (+203 days) https://www.hankintailmoitukset.fi/fi/public/procurement/73563/notice/105407/overview |

21 pairs are in the table (15 with the tender date re-read).

**False alarms and limits.** 557 of 602 named sites had no fit-out call naming the building within 3 years: private sites, frameworks, and calls that do not name the building. Coverage depends on a local mapper; the site list here was itself built from the map, so the share of all public buildings that get mapped was not measured.

**What to tune.** Use only sites whose construction=* value is a public type (school, hospital, prison, fire_station): fewer private sites. Use the opening_date tag as the deadline: calls should come before it.

**What a supplier does.** Daily diff of new construction tags with a public type in the target countries (the map publishes minutely change files). Each new one: a dated site with coordinates, often a name and an opening date. It needs no satellite and no cloud-free day.

**Open today.** 43 named sites are tagged as under construction with a typed opening date after Nov 2026 (`/bulk2/runs/prompthack-viran/work/w3-construction-ground/own/open_osm_opening.csv`). With no fit-out call found so far: Tampereen uusi pääpoliisiasema (2027), Lastenpsykiatrian uudisrakennus (2027, typed 2026-10-22), Lapuan uimahalli (2027-08), Karhulan koulukeskus (2027-08-23), Keltasirkunpolun päiväkoti (2027-06-01), Anstalten Mariestad (2027-07-01), Veiavangen ungdomsskole (2028-08-01), Takahuhdin koulu B-talo (2029-08-01).


## 5. The demolition call read by the wrong trade (Finland, Norway)

![demolition chain](/bulk2/runs/prompthack-viran/work/w3-construction-ground/pics/a2_demolition_call_chain.png)

**Rule.** When a buyer tenders the demolition of a named school or day-care centre, and especially when the wording says partial or interior demolition, a works call for the same building follows (median about 180 days) and fit-out calls after that (median 556 days in Finland).

**Where.** Hilma and Doffin themselves. The trace is public, but the people who read it are demolition firms, not furniture or device suppliers.

**Counted forwards, calls older than 3 years, one row per building.**
- Finland: 228 demolition calls naming a building. Works call for the same building after it 37 (median 182 days, middle half 52 to 429), works call already out 19, none found 172.
- Finland, wording says partial or interior demolition ("sisäpurku", "vanhan puolen", "osan"): 34 calls, 15 followed, 1 too late, 18 none.
- Finland, fit-out calls after: 17 (median 556 days).
- Norway: 101 calls, 32 followed (median 174 days), 22 too late, 47 none. Fit-out calls after: 11 (median 915 days).
- Read by eye, about 7 in 10 matched pairs hold in both countries. The pairs table keeps the ones that held: 32 Finnish and 23 Norwegian works pairs, 6 and 4 fit-out pairs.
- Above the EU threshold the rule dies: TED, 13 countries, 2023 to 2026: 6 of 45, median 42 days, mostly lots of one project.

**Cases** (all opened tonight; ids and URLs in the pairs table).

| building | what we saw | what we predicted | what happened |
|---|---|---|---|
| Kesämäenrinteen koulu, Lappeenranta | demolition call 2019-05-06 | works call, then furniture | works call 2019-11-04 (+182 days); loose furniture call 2020-11-12 (+556 days) |
| Pohjanlammen päiväkoti, Jyväskylä | demolition call 2021-06-14 | same | works call 2021-10-01 (+109 days); furniture call 2022-09-28 (+471 days) |
| Maikkulan yläkoulu, Oulu | demolition call 2022-05-04 | same | earthworks call 2022-06-17 (+44 days); machines and equipment call 2022-10-11 (+160 days) |
| Saaren koulu, Pyhäjoki | demolition call 2019-03-22 | same | works call 2020-01-17 (+301 days, Hilma 36389); AV equipment call 2022-02-10 (+1,056 days, Hilma 92872) |
| Kirkenes barnehage, Sør-Varanger | demolition call 2020-06-05 (Doffin 2020-370876) | same | works call 2021-03-18 (+286 days, Doffin 2021-323894); furniture call 2023-05-11 (+1,070 days, Doffin 2023-682191) |

**False alarms.** Whole-building demolition is usually the end of the story: in Finland 154 of 194 found no works call. A plain "purku-urakka" for a whole school is a closing school.

**What to tune.** Wording: interior or partial demolition lifts the Finnish rate from 16% to 44%.

**What a supplier does.** A saved search on demolition CPV plus school, day-care and health words. Each hit with "interior" or "old part" wording is a building that will be re-fitted in about 1.5 years.


## 6. The blasting permit (Helsinki noise notifications): a clock for a project you already know, not a way to find one

![noise timeline](/bulk2/runs/prompthack-viran/work/w3-construction-ground/pics/a4_noise_timeline_works_to_fitout.png)
![noise first round](/bulk2/runs/prompthack-viran/work/w3-construction-ground/pics/a4_noise_permit_to_fitout.png)

**Rule.** When Helsinki's environment service decides on a contractor's noise notification for blasting, piling or demolition at a public building's address, the builder is on site; the fit-out calls for that building follow about 8 to 38 months later, shortly after the stated end of the noisy work.

**Where.** Helsinki decisions index, open search API: https://paatokset-elastic-proxy.api.hel.ninja/paatokset_decisions/_search , category "Meluilmoitus"; each decision has a page on paatokset.hel.fi. 1,526 decisions 2017 to 2026: 1,036 give a street address, 1,187 state the noisy-work period, only 87 name the building. Signal date = decision date (no publication date in the index or on the page; the decision is a median 22 days after the notice arrives and 6 days before the noise starts).

**Counted forwards, and the correction.** The first count (by street address, all years) gave fit-out tenders 17 after against 5 before. The stricter second count does not hold that up: 93 public sites with a first noise decision 2019 to Nov 2023; a fit-out call naming the building or address in the 3 years after at 7, in the 3 years before at 8. Read by hand, 4 of the 7 "after" are really the building project and 1 of the 8 "before". So the effect is real but small (4 against 1), and a string match cannot find it: the institution at the address buys things all the time.
- Works call before the notice: 60 of 93 (median 207 days before). No works call before: 33; 15 of those got one later.
- Demolition-only notices are the early side: 20 public sites; works call in the 3 years after at 5, before at 13.
- Hint, 3 hand-checked cases only: the first fit-out call came 24, 93 and 122 days after the stated END of the noisy work (Naistenklinikka, Laakso, Kansallismuseo).

**Cases.**

| building | what we saw | what we predicted | what happened |
|---|---|---|---|
| Kansallismuseo extension (Mannerheimintie 34) | decision HEL-2023-009855, 2023-08-07, blasting and piling, noisy work stated to end 2024-12-31 | fit-out calls from early 2025 | kitchen equipment call 2025-05-02 (+634 days) https://www.hankintailmoitukset.fi/fi/public/procedure/16340/enotice/24136/ ; fixed furniture call 2025-09-17 (+772 days) https://www.hankintailmoitukset.fi/fi/public/procedure/19994/enotice/29976/ |
| HUS Naistenklinikka (Haartmaninkatu 2) | decision HEL-2022-008234, 2022-07-08, noisy work to 2023-01-31 | hospital fit-out from February 2023 | call 2023-02-24 (+231 days), Hilma notice 121066 |
| HUS Siltasairaala (Haartmaninkatu 4) | decision HEL-2017-012498, 2017-12-20 | hospital equipment | call 2020-03-31 (+832 days), Hilma notice 41932; extremity CT call 2022-04-08 (+1,570 days), notice 97894 |
| Hyvösen lastenkoti (Myrskylänkuja 1) | DEMOLITION noise decision HEL-2020-006587, 2020-06-08 | a new building will be tendered on the plot | works call 2022-03-06 (+636 days) https://www.hankintailmoitukset.fi/fi/public/procurement/66765/notice/95085/overview |
| Kotitorppa (Käräjätuvantie 3) | DEMOLITION noise decision HEL-2020-012339, 2020-11-19 | same | works call 2021-12-12 (+388 days) https://www.hankintailmoitukset.fi/fi/public/procurement/60745/notice/88176/overview |

**False alarms.** 3 of 7 automatic matches false (a lab robot at the same address, school supplies, another building of the same university).

**What to tune.** Do not search by address. Take the list of known projects, attach the noise decision, and use its stated end date as the start of the fit-out window. Read demolition-only notices as an early works sign.

**Other cities.** Tampere publishes noise decisions as PDFs (one found for the new child-psychiatry building at Tays, decision 2025-02-10, but the works calls were 191 days earlier: no lead). Vantaa has them in its decision system. No API in either.

**Other decision types in the same Helsinki index** (building named in the decision subject and in a tender title; 2019 to Nov 2023): project plans 42 buildings, works call after at 22, before at 13 (median lead 308 days): that is the board-decision family lane w3-gates-wide owns. Plot leases 8 buildings (4 after, 2 before). Internal leases 32 (7 after, 11 before). Building permits 5 (0 after, 5 before). Traffic arrangements 7 (0 after, 3 before). Temporary-use and traffic decisions almost never name a building.

**Street-area permits (Helsinki, cases only).** The open permit layer gives the start day of works on a street. Permit KP2503011 at Laakso, start 2025-11-10, then a psychiatric beds call 2026-04-14 (+155 days, Hilma notice 46292). Open: Pohjois-Pasilan koulu ja päiväkoti (permit AL2501488-4) and Medialukio (KP2503217-3).

**UK Street Manager: DEAD for this.** One month read (May 2022): 1,086,150 permit events, but the open archive has no works-description field; a name filter found 2 works, both false (streets called "New School Close" and "New School Road").


## 7. Small ones with real cases

**Project web domain registered by the owner (Finland, cases only).** Query: `whois -h whois.fi <name>.fi` gives the creation date and the holder organisation. 118 guessed project names and 427 map-site names tested; 19 domains held by a public project owner; 10 could be judged against Hilma. Domain before the first works call: 2 (below). Works call first: 5 (M-talo Seinäjoki, Ratamokeskus Kouvola, Laakson yhteissairaala, Ähtärin kampus, Kokkolan urheilupuisto). The .fi register has no open list of new names (the bulk feed needs an e-mailed request), so names must be guessed: this cannot be a daily feed without that file.
- tikkurilanosaamiskampus.fi created 2023-06-12, holder Vantaan kaupunki. No Hilma notice named the campus before. Then: design call 2024-01-04 (+206 days) https://www.hankintailmoitukset.fi/fi/public/procedure/3171/enotice/3760/ ; works call "Tikkurilan osaamiskampus, vaihe 1" 2024-07-05 (+389 days) https://www.hankintailmoitukset.fi/fi/public/procurement/101265/notice/147849/overview
- tuusulanurheilukeskus.fi created 2023-01-09, holder Tuusulan Urheilukeskus Oy. Then: design-build works call for the multi-purpose hall 2023-05-04 (+115 days) https://www.hankintailmoitukset.fi/fi/public/procurement/87201/notice/127188/overview
- ahtarinkampus.fi created 2024-10-07 (after the works calls), holder Seinäjoen koulutuskuntayhtymä. Then: loose furniture call 2025-03-20 (+164 days) https://www.hankintailmoitukset.fi/fi/public/procedure/15021/enotice/22065/
- Open: jyvaskylanhippos.fi created 2026-02-05, holder Jyväskylän kaupunki.

**Aviation obstacle file (USA).** The FAA Digital Obstacle File (the register a finished filing ends up in) gave the first US case in round 1; round 2 found the filings themselves, which are earlier and countable: section 8.


## 8. Aviation obstruction filings: the building or its crane, on file at the aviation authority (USA)

![FAA filings](/bulk2/runs/prompthack-viran/work/w3-construction-ground/pics/a1_faa_filings_va_fitout.png)

**Rule:** a filing in the FAA obstruction archive (type building or crane) whose structure name or location text names a federal health facility means fit-out calls naming that facility follow on SAM.gov.

**Source:** FAA obstruction evaluation (OE/AAA) public case archive, one file per year and region, no login. Pulled tonight: 953,977 cases for 2018 to 2026; 154,630 are cranes or buildings. Each case has the date the FAA received it, coordinates, a structure name, and the stated start and end of work. Tender side: SAM.gov notices, searched by facility name.

**Counted forwards:** 83 records name a federal health facility. Read by hand, that is 12 new veterans' (VA) clinical buildings filed 2018 to 2024: 11 from the name filter, plus Stockton, added because we knew the case. Of the 12: 9 got a later fit-out call for tenders naming the facility, 1 an award notice only (Tulsa clinic), 2 nothing in SAM titles (Milwaukee oncology addition, Orlando SimLearn). Lead from filing to first call: median 475 days, range 220 to 1,262. No mirrored baseline was run.

**Cases (saw, predicted, happened):**
- **Phoenix 32nd Street VA clinic.** Saw: case 2019-AWP-10291-OE "Veterans Administration CBOC Medical Center", a 112 ft building, received 2019-09-11, stated work 2019-10-04 to 2020-09-12. Predicted: equipment calls for a new clinic after the stated end. Happened: solicitation 36C77621Q0423 (exam tables) 2021-08-27, 716 days later; solicitation 36C77621Q0524 (medication dispensing systems) 2021-10-14, 764 days.
- **Loveland (Northern Colorado) VA clinic.** Saw: case 2020-ANM-6776-OE "VA Clinic", received 2020-12-18. Happened: 36C25922Q0226 (exam tables) 2022-03-17, 454 days; 36C25922Q0242 (clinic furniture) 2022-04-29, 497 days; and a prior notice for a molecular diagnostics analyzer (36C25922Q0255, 2022-03-28). The two call dates are those of the version fetched (an amendment); the first posting was earlier, date not checked.
- **Stockton VA clinic, French Camp, California.** Saw: case 2019-AWP-14126-OE "Community Based Outpatient Clinic", a 90 ft building, received 2019-11-11, stated work to 2022-12-31. Happened: "Stockton CBOC Activation Contract" 36C77623Q0249, 2023-04-26, 1,262 days; initial outfitting for the care home and logistics building 36C77624Q0127, 2024-05-13. The obstacle-file record of round 1 (06-235204, added 2020-12-11) is the same structure 396 days later and carries this case number, so the name is now confirmed.
- **Portland, Maine, VA clinic.** Saw: case 2020-ANE-3030-OE "VA CBOC" (new 60,000 sq ft clinic), received 2020-05-21. Happened: 36C24121Q0821 (dental instruments "for the new Portland super CBOC") 2021-09-08, 475 days.
- Also in the pairs file: Fort Smith 262 days (storage for the activation), Canandaigua 788 (crane; the tender names the campus, not the building), El Paso 567 (crane), Tulsa hospital 366 (crane; patient lifts; an earlier Tulsa outfitting contract with blank text may cover it). Louisville (220 days) is not counted: a prior notice for the same contract came 20 days before the crane filing.

**Is the stated end of work a better clock than the filing date?** No. On the 9 cases the tenders land from 187 days before to 473 days after the stated end (median miss 233 days, against 213 days around the median lead from the filing date).

**False alarms and limits:** 2 of 12 had no fit-out call in SAM titles. The signal date is the FAA "received" date; that each case was publicly visible that day was not checked. Recall is unmeasured: a filing exists only near an airport or for a tall structure, and the name filter finds only buildings that are named in the filing. Twelve buildings is a small count, and all are one buyer (the US Department of Veterans Affairs).

**What to tune:** the name words (VA, clinic, CBOC, hospital, medical center), building filings against crane filings (cranes come after works start, still ahead of the fit-out), and the stated work end as a second date.

**What a supplier does:** on the filing, note facility and stated end of work; the equipment calls come about 15 months after the filing, so the talk with the activation office belongs in the first year.

**Open now (tenders not checked):** 2025 to 2026 filings that name VA or military hospital projects, for example the Bourne, Massachusetts, replacement clinic (2026-01-10) and the Marion, Indiana, clinic (2026-05-26). Not done: the 2,155 hospital-named filings of non-federal owners against state and university tender portals.

**Two neighbours that died in the same round:**
- Stormwater construction notices (US EPA, open API): 6,880 federal-operator submissions, 44 for health buildings, 11 checked against SAM titles, 0 clean pairs. At Guam the notice (2021-06-29) was filed after the works award (2021-05-10): the contractor files it, late. EPA also covers only a few states.
- Crane notices to pilots (NOTAM), Finland: the archive opens only from a home-IP machine and Finnish data starts in 2020. 274 queries (6 aerodromes, every 60 days) gave 24 crane notices. One weak case: three cranes at Oulu University Hospital 2024-04-19, then the building F furniture call 25 days later (Hilma 2024-009450); the notice names no building, so it is not counted. No crane notice within 5 km of the Helsinki, Tampere, Turku, Kuopio or Jyväskylä hospital sites.


## What the best lead services read, and what they do not (web search, 28 Nov 2026; vendor pages are their own claims)

- **Commercial project databases** are the state of the art for construction leads. Dodge Construction Network says it watches 19,000+ web sources, 3,000 municipalities and 25,000 news publications with 400 to 500 field reporters (https://www.construction.com). Barbour ABI says it holds every UK planning application plus research by phone (https://barbour-abi.com). In Finland, RPT Byggfakta's database tracked over 12,000 building projects in 2021, built by researchers who call the decision-makers (https://smart.rpt.fi/info/wp-content/uploads/2021/10/RPT_Rakennusalan_trendit_Q4_2021.pdf). Their inputs are planning applications, permits, tenders, news and phone calls; their customers are contractors and material suppliers; they are paid.
- **What we found no sign of them reading:** energy-certificate registers, borehole registers, aviation obstruction filings, the trade register as a list of future buyers, or the edit history of the volunteer map. A search for the FAA filing as a lead source returned only the form and airport instructions. The rule behind it: the filing is due at least 45 days before construction starts (FAA Form 7460-1, https://www.faa.gov/documentLibrary/media/Form/FAA_7460-1.pdf).
- **Research** uses satellites for whole-economy indices, not for single buildings: cement-kiln heat as a daily construction index (Banque de France working paper 916, https://www.banque-france.fr/system/files/2023-06/wp916.pdf), a Sentinel-2 building-activity indicator for Germany (Wurm et al. 2025, https://elib.dlr.de/216953), and a 2026 experiment at the German statistics office that uses the volunteer map as background. We found no paper that uses map edits or certificates as a dated per-building signal.
- **A known medical paper trail we did not test:** US state certificate-of-need dockets, where a hospital must file before buying an MRI or CT above a cost threshold (for example Iowa and Mississippi, 1.5 million dollars). The buyers are mostly private, so there is no public tender to join it to.


## Dead, with the count that killed it

| idea | what was measured | why it fails |
|---|---|---|
| Finland's aviation obstacle register (cranes) | 4,783 obstacles, 23 cranes, 0 at a public building site | cranes on ordinary sites are below the reporting height |
| Norway's obstacle register | HTTP 403 since 1 Jul 2026 | closed to the public |
| Crane notices to pilots, FAA crane case site | archive blocked from this machine; site down tonight | not tested, not dead |
| Dutch permit announcements (omgevingsvergunning) as a works warning | 885 announcements, 8 same-building pairs: works call first in 8 of 8, by 42 to 898 days | Dutch municipalities tender a design-build team first; the contractor applies for the permit |
| Bus-stop changes (Finland, Digiroad) | of 71 sites: stop change after the works call 9, before 11 | stops move for many reasons; no direction |
| Finnish borehole register (GTK) | covers 3 of 64 sites with a works call; no registration date | municipal surveys are not sent in |
| Finnish archaeology project register | project is entered after the dig, and the dig is after the works call | too late |
| Calls for ground investigation or soil clean-up naming a building (Hilma) | 5 and 9 calls in 8 years | bought inside consultant frameworks |
| Dutch soil-sounding register (BRO) | the API works, but only 7 of 177 tenders could be placed on the map; 0 fresh soundings at those | not proven, join failed |
| Norway's contaminated-ground register | 82 sites: 27 too late against 18 early; no registration date | no direction, no date |
| Demolition calls above the EU threshold (TED, 13 countries) | 6 of 45 followed, median 42 days | mostly lots of the same project |
| Sweden's archaeology decisions as a general signal | 13 of 152 sites with a decision before ground-break, 10 after | weak lift; one real case |
| Calls for ground investigation naming the building, Norway | 7 calls in all, 2 real cases (146 and 288 days) | too rare |
| Open borehole layers of Finnish cities | none found in the open map services of 7 cities | Helsinki's needs a login |
| Water co-operatives in the trade register | 1 of 58 became a Hilma buyer | too small to tender openly |
| Real-estate companies picked by name only | 5 of 85 | mostly private landlords |
| Norway's building register (matrikkel) for back-testing | schema holds only the current status, no dates of earlier ones | would work forwards by weekly diff only |
| Stormwater construction notices, USA (EPA) | 44 health-building notices of federal operators, 11 checked, 0 pairs | the contractor files it after the works award; few states covered |
| Crane notices to pilots, Finland | 24 crane notices at 6 aerodromes in 274 queries; 1 campus-level case, 25 days | names no building; no crane notice near 5 of 6 hospital sites |
| Wikipedia article creation | 1,223 named sites, 87 with an article created 2016 or later: article before the first works call at 12 of 24, before the first fit-out call at 4 of 11 | a coin flip: articles are about the institution and get written at any time |


## All ideas, one line each

Tested = a count or a two-ended case exists. Probed = the source was opened and found closed or unfit. "Sister lane" = another lane of this wave owns it, not repeated here.

| # | idea | public where | machine-readable | vs works call | vs fit-out | status | verdict |
|---|---|---|---|---|---|---|---|
| 1 | Permit-stage energy certificate, Finland | energiatodistusrekisteri.fi | yes, API and CSV | 52 after, 102 before | median +496 d | tested, 648 buildings | WORKS |
| 2 | Commissioning-stage energy certificate, Finland | same | yes | - | calls fall at 0.88 of the window before it | tested, 703 | marks the end of the window, not a warning |
| 3 | Building permit decision, Finland (Ryhti) | Ryhti open API | yes, 2.74 M records | works call a median 104 d before it | median +470 d, tightest clock (error 167 d) | tested as a clock | WORKS as a clock; publication date not proven |
| 4 | Building register documents, Estonia (ehr.ee) | open document API | yes | 1 case +217 d | 2 cases | tested, 2 buildings | cases only |
| 5 | Borehole record named after the building, Norway (NADAG) | NGU open map service | yes | 32 after (median 204 d), 36 before | 9 calls | tested, 179 buildings | WORKS in Norway |
| 6 | Borehole register, Finland (GTK) | open | yes, no dates | - | - | tested | DEAD |
| 7 | Soil soundings, Netherlands (BRO) | open | yes | - | - | tested, 7 sites | DEAD |
| 8 | Archaeology project register, Finland | open | yes | after the works call | - | tested, 5,475 projects | DEAD |
| 8b | Archaeology decisions, Sweden (RAÄ) | open API | yes, no project names | 1 case +494 d | - | tested, 152 sites: 13 before, 10 after | one case, weak |
| 9 | Demolition call naming the building, Finland | Hilma | yes | 37 of 228; 15 of 34 for interior demolition | median 556 d | tested | PARTIAL |
| 10 | Demolition call naming the building, Norway | Doffin | yes | 23 pairs | 4 pairs | tested, pairs | PARTIAL |
| 11 | Ground-investigation and soil clean-up calls | Hilma | yes | 5 and 9 calls in 8 years | - | tested | DEAD |
| 12 | New project company in the trade register | PRH open data | yes | buyer is new: median 381 d to first notice | yes | tested, 257 | WORKS, narrow |
| 13 | New fibre co-operative | PRH open data | yes | 11 of 17, median 271 d | cable calls | tested | WORKS |
| 14 | New water co-operative | PRH open data | yes | 1 of 58 | - | tested | DEAD |
| 15 | OpenStreetMap construction tag, first edit | OSM history API | yes | 37 of 177 before | 45 after against 16 before, median 353 d | tested, 1,490 sites | WORKS for fit-out |
| 16 | OpenStreetMap opening_date tag | same | yes | - | typed a median 358 d ahead; right within 180 d at 53 of 108 | tested, 190 sites | WORKS as a deadline |
| 17 | Noise notification, Helsinki | decisions search API | yes | works call first at 60 of 93 | by name 7 after, 8 before; by hand 4 against 1 | tested, 93 sites | PARTIAL: clock for known projects |
| 18 | Noise notification, Tampere and Vantaa | PDFs, decision systems | no API | works calls 191 d earlier in the one case | - | one record read | no lead shown |
| 19 | Street-area work permit, Helsinki | open permit layer | yes | - | 3 pairs | cases | PARTIAL |
| 20 | Bus-stop changes | Digiroad | yes | 9 after, 11 before | - | tested, 71 | DEAD |
| 21 | New street names and addresses | Denmark 401, Norway no creation date | no | - | - | probed | not testable on open data tonight |
| 22 | Project domain registered by the owner | whois.fi | per name only | 2 before, 5 after | 1 case | tested, 19 domains | PARTIAL, cases |
| 23 | Certificate-transparency logs for project sites | crt.sh | yes | - | - | probed (502) | not tested |
| 24 | Wikipedia article creation | Wikipedia API | yes | 12 of 24 before | - | tested, 87 recent articles (fit-out: 4 of 11 before) | DEAD |
| 25 | Wikidata item creation | Wikidata | yes | - | - | not tested | - |
| 26 | Aviation obstacle register, Finland | ais.fi | yes | - | - | tested | DEAD |
| 27 | Aviation obstacle register, Norway | closed (403) | no | - | - | probed | closed |
| 28 | FAA Digital Obstacle File, USA | daily file | yes | - | 1 campus, 866 and 1,249 d | tested forwards 0 of 15 | ONE CASE (the filing, row 29, is 396 d earlier) |
| 29 | FAA obstruction filings (OE/AAA), building or crane | public yearly archive, no login | yes | not the target | median 475 d (220 to 1,262) | tested: 9 of 12 new veterans' clinical buildings | WORKS, small count |
| 30 | Crane notices to pilots (NOTAM), Finland | FAA NOTAM archive, home-IP only | yes | - | 25 d, one campus-level case | tested: 24 crane notices at 6 aerodromes | DEAD |
| 31 | Stormwater construction notices, USA (EPA) | open API | yes | filed after the works award (1 case) | - | tested: 44 health-building notices, 11 checked, 0 pairs | DEAD |
| 32 | Permit announcements, Netherlands | KOOP open API | yes | 8 of 8 works call first | - | tested | DEAD for works |
| 33 | Tree-felling and demolition notices, Netherlands | same feed | yes | no clean pair | - | tested small | not proven |
| 34 | Building status, Norway (matrikkel) | open map service | yes, no history | - | - | probed | forward-only |
| 35 | Building cases, Denmark (BBR) | needs free account | - | - | - | probed (401) | not tested |
| 36 | Permit announcements, Finland (Lupapiste) | needs browser session | - | - | - | probed | not tested |
| 37 | Planning applications, UK | open API timed out | - | - | - | probed | not tested |
| 38 | Street works, UK (Street Manager) | open archive | yes, no works description | - | - | tested, 1 month, 1,086,150 events, 2 hits both false | DEAD by text; coordinates untested |
| 39 | Other Helsinki decision types (plot lease, internal lease, traffic, temporary use, building permit) | decisions search API | yes | plot leases 4 after, 2 before; internal leases 7, 11; permits 0, 5; traffic 0, 3 | - | tested, small | mostly DEAD; plot leases too few to call |
| 40 | Contaminated-ground register, Norway | open map service | yes, no registration date | - | - | tested: Norway 82 sites, 27 late, 18 early | tested: Norway 82 sites, 27 late, 18 early_V |
| 41 | Zoning stages | municipal sites | - | - | - | sister lane w3-gates-wide | - |
| 42 | Environmental and water permits | - | - | - | - | sister lane w3-gates-wide | - |
| 43 | School-network decisions, land sales and leases | council minutes | - | - | - | sister lane w3-gates-wide | - |
| 44 | Grid, district-heating, water, fibre connection requests | no open per-connection register found | no | - | - | not tested | - |
| 45 | Fire and health authority inspections | not looked for | - | - | - | not tested | - |
| 46 | Job ads for site managers | - | - | - | - | covered by signals/proof/job-ads.md, not repeated | - |
| 47 | Project pages and webcams | owner sites | no | - | - | not tested (domains, #22, are the dated part of this) | - |
| 48 | Certificate-of-need filings for MRI, CT and new hospital wings, USA | state health-department dockets | PDFs per state | - | - | not tested (private buyers, no public tender to join) | - |


## Where paid data would do better

Nothing paid was used. Three places where it would help: (1) company ownership (who owns a new real-estate company) is paid in Finland; it would turn "5 of 85" into a clean list of city-owned project companies. (2) The full list of new .fi domain names needs a request to the registry, and commercial zone-file feeds sell it; with it the domain trace could be counted, not guessed. (3) Commercial project databases sell permit and planning leads; the certificate and Ryhti feeds above give the Finnish part of that for free.

## Files

- Pairs: `hackathon/signals/proof/w3-construction-ground-pairs.csv`
- Pictures (1920x1080, dark): `/bulk2/runs/prompthack-viran/work/w3-construction-ground/pics/`: own_lane_scoreboard.png (all traces on one time axis), a3_energy_certificate_clock.png, a3_certificate_timelines.png, a3_certificate_area_vs_fitout.png, a2_nadag_borehole_register_cases.png, a2_before_first_spade_scoreboard.png, a2_demolition_call_chain.png, own_trade_register_new_buyer.png, own_osm_mapper_clock.png, a4_noise_permit_to_fitout.png, a4_noise_timeline_works_to_fitout.png, a1_obstacle_file_stockton.png, a1_faa_filings_va_fitout.png
- Scripts and raw data: `/bulk2/runs/prompthack-viran/work/w3-construction-ground/own/` (OpenStreetMap history, trade register, domains, Wikipedia), `a1/` (air: obstacle file, obstruction filings, crane notices, stormwater), `a2/` (underground, demolition), `a3/` (certificates, permits), `a4/` (street, noise). Each has FINDINGS files and scripts.
