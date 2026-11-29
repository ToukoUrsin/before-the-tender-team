# Paper trails nobody reads: the small public traces a building leaves before its tenders

Lane w3-construction-ground. Version 28 Nov 2026 20:08 UTC. All sub-lanes have reported; nothing is running.

A result here is: a trace that was public on date S (a URL or an open-data query anyone can repeat), a call for tenders published later on date T (URL), the same building, and a one-sentence rule that joins them. Every count below was measured tonight on open data. Where there is one case and not a rate, it says so. Organisations only.

Pairs table (proof_table columns): `hackathon/signals/proof/w3-construction-ground-pairs.csv`, 912 rows, every lead positive. Work files: `/bulk2/runs/prompthack-viran/work/w3-construction-ground/` (own/, a1/ .. a8/, pics/).

**Audit, 28 Nov 2026 20:07 UTC:** one script re-fetched the tender end of every Hilma, Doffin and TED row in the pairs file from the live notice APIs: 582 of 582 publication dates equal the file, and all are calls for tenders (two award rows were found this way earlier and removed). Not re-fetched by that script (330 rows): 253 whose tender end is in Estonia's national tender register (247 read tonight from the register's open monthly files, 6 marked "not checked"), 31 BOAMP rows (France), 23 SAM.gov rows and 23 UK rows; these were opened tonight by the sub-lanes through the official APIs. Script and result: `own/audit.py`, `own/audit_pairs.csv`.



## Short answer

**The method in one line:** stack the traces per building and use the count as a dial. In Finland a named public building with one trace gets a fit-out call naming it within 3 years in 11% of cases, with five traces in 30% (chance: 1% to 6%); a call from another trade plus one physical sign gives 40 to 45% (20 to 22 buildings per rule). From the tender side, 122 of 183 fit-out calls had a trace public 90 or more days earlier (section 9).

Ten public traces now have dated two-ended cases. Six have forward counts that beat their own baseline and can run every morning (1 to 6; the aviation filing on a small sample); two more are useful with tuning (7, 8):

| rank | trace | where | ahead of the WORKS call? | ahead of FIT-OUT calls? | how sure (counted forwards) | who else reads it | verdict |
|---|---|---|---|---|---|---|---|
| 1 | Energy certificate (Finland) and energy label notice (Estonia) made at building-permit stage | Finland, national register, open JSON and CSV, new rows within a day; Estonia: building register document API, no key | in 52 of 154 buildings (median 71 days ahead); in 102 the works call was already out; Estonia: before the works call in 122 of 148 buildings | yes: median 496 days ahead (middle half 139 to 769); Estonia median 585 days (397 to 825), n=86 | a certificate is a real designed building with name, address, floor area; 41 of 207 name-joined buildings got a fit-out call naming them within 4 years (a floor: frameworks hide the rest); 112 fit-out notices after against 20 before; Estonia: 50 fit-out notices after against 6 before | nobody in sales: it is an energy-efficiency register | WORKS as a fit-out clock and a dated list of designed buildings; PARTIAL as a works warning |
| 2 | Borehole record named after the building | Norway, national ground-investigation register (NADAG), open map service | yes, the best of the lot: works call came after the record in 32 buildings (median 204 days), was already out in 36 | yes, few counted (9 calls, 47 to 851 days) | of 61 buildings older than 3 years: 17 followed by a named works call, 13 too late, 31 none found | geotechnical engineers | WORKS as a works warning in Norway; no Finnish equal (the Finnish borehole register is thin and undated) |
| 3 | Building-start notice in the national building register | Estonia, building register document API, no key (the permit chain also exists in open files in Lithuania and Latvia: cases only; France: counted, 15 named fit-out calls from 1,375 permits, section 1d) | no: works call first at 179 of 206 | yes, and the tightest clock found: median 227 days (middle half 122 to 361), miss 108 days against 225 for the permit | 112 fit-out notices in the 3 years after against 24 before; counted from 176 map buildings with a permit: 39 got a fit-out call naming the address within 4 years (31 of 114 with a start notice, 8 of 62 without) | builders and inspectors | WORKS as the fit-out clock; as a watch list the best class hits 17% in 2 years against 2% off the list |
| 4 | Aviation obstruction filing for a new building or its crane | USA, FAA public case archive (yearly files, no login): 953,977 cases 2018 to 2026, 154,630 of them cranes or buildings; public within about 3 days of receipt | not the target | yes: median 417 days (middle half 281 to 774); equipment calls naming the city go from 40 in the 4 years before to 90 after | 15 sites whose filing names the veterans' health department (mechanical filter): 9 got an outfitting call within 4 years after, 1 in the mirrored 4 years before; control sites next to such hospitals 6 of 29; military and laboratories 0 of 10 | airports and pilots | WORKS where a filing exists, and its hits are medical devices; but only 5 of 60 new facilities had a filing first (8%): most new clinics are low-rise and leased |
| 5 | New entity in the company register that the register itself marks as public | Estonia and Norway (register number on every notice), Finland (PRH open data to Hilma) | yes, but the works call can follow within weeks | yes: Estonia furniture and equipment calls 500 to 620 days after registration | Estonia new state agencies 14 of 18 and building-named municipal companies 7 of 12; Norway public legal forms 24 of 50 (median 308 days); Finland 257 new buyers (median 381 days), fibre co-operatives 11 of 17, real-estate names only 5 of 85 | credit-data firms, not tender sales | WORKS where the register says "public" (legal form, owner); weak by name alone in all three countries |
| 6 | Volunteer map edits (OpenStreetMap history) and the typed opening date | six Nordic and Baltic countries, then 14 more in Europe; data is global, no key | rarely: edit came first at 37 of 177 sites; median 427 days after the works call | yes: median 353 days ahead; 45 sites with a fit-out call in the 3 years after the edit against 16 in the 3 years before (602 named sites) | Nordic: hospitals 15 of 42, schools 14 of 190. Rest of Europe, one fair test: 21 project-named sites with a fit-out call after against 10 before (115 sites); universities 19 against 11, hospitals 2 against 3 | nobody in sales | WORKS as a fit-out clock that needs no satellite (universities and research buildings abroad; hospitals only in the Nordics); DEAD as a works warning |
| 7 | Demolition call that names the building | Finland (Hilma), Norway (Doffin) | yes when it hits: median about 180 days | yes: median 556 days (17 calls, Finland) | calls older than 3 years: Finland 37 of 228 followed by a works call for the same building (15 of 34 when the wording says partial or interior demolition); Norway 32 of 101 | demolition firms only | PARTIAL: a tender read by the wrong trade; tune by wording |
| 8 | Noise notification for blasting, piling, demolition | Helsinki decisions index (open search API) | no: works call first at 60 of 93 sites (median 207 days before); demolition-only notices gave 2 works-call cases | only by hand: 4 real fit-out calls after against 1 before; a string match shows 7 against 8 | 3 hand-checked cases put the first fit-out call 24 to 122 days after the stated end of the noisy work | neighbours | PARTIAL: a clock for a project you already know, not a way to find one |
| 9 | Street-area work permit | Helsinki open permit layer | not shown | 3 pairs | cases only | nobody | PARTIAL, cases only |
| 10 | Project web domain registered by the public owner | Finnish .fi register (whois) | 2 clean cases; in 5 other projects the works call came first | 1 case | cases only | nobody | PARTIAL: cheap extra, not a method |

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


## 1c. Estonia: the building register's whole document chain, counted

![Estonia document clocks](/bulk2/runs/prompthack-viran/work/w3-construction-ground/pics/a3_estonia_document_clocks.png)

**Rule:** a building-start notice in the open building register for a public building means the first fit-out call naming that address comes about 230 days later; the design-stage energy label notice is the earliest paper and comes before the works call.

**Source:** Estonian building register document API, no key: `https://livekluster.ehr.ee/api/document/v1/document/building/<code>`. Tender side: the procurement register's open-data notices 2018-01 to 2026-11 (riigihanked.riik.ee) and TED. Joined by street address.

**Two cohorts.** (a) 407 public buildings with a permit 2019 to 2023 whose address some call names (171 schools, 105 kindergartens, 49 culture or sport, 26 hospitals, 22 health centres, 22 state or rescue, 11 care homes, 1 university): good for clocks, biased upward for hit rates. (b) 597 public buildings taken from the map, not from tenders, 206 with a permit: the honest hit rate.

| Document | Have it | Works call after / before it | Fit-out notices in the 3 years after against before | Days to first fit-out call, median (middle half) | Miss when used as a clock (leave-one-out) |
|---|---|---|---|---|---|
| Design conditions | 14 | 7 / 3 | too few | too few | too few |
| Permit application | 399 | 159 / 117 | 106 against 24 | 502 (301 to 790), n=122 | 233 days |
| Design-stage energy label notice | 208 | 122 / 26 | 50 against 6 | 585 (397 to 825), n=86 | 204 days |
| Building permit | 407 | 152 / 130 | 113 against 24 | 481 (257 to 744), n=127 | 225 days |
| Building-start notice | 283 | 27 / 179 | 112 against 24 | 227 (122 to 361), n=107 | 108 days |
| Use-permit application | 328 | 17 / 225 | 38 against 132 | 155 days AFTER the call | too late |
| Use permit | 324 | 16 / 223 | 33 against 124 | 190 days AFTER the call | too late |

- **Earliest paper:** the energy label notice, a median 129 days before the permit (n=208) and before the works call in 122 of 148 buildings. This repeats Finland's certificate result in a second country, and here it beats the works call more often.
- **Tightest clock:** the building-start notice. On the same 90 buildings its miss is 101 days against 179 for the permit; trained on notices to 2020 and tested on 2021 to 2023 it is 115 days (n=61) against 215 (n=55). The start notice comes before the first fit-out call in 93 of 98 buildings.
- **Too late:** the use-permit application comes before the first fit-out call in only 22 of 108 buildings. It marks the end of the window.
- **Order of the papers (medians):** energy label, 129 days, permit, 146 days, start notice, 284 days, use-permit application, 21 days, use permit.
- **Hospitals and health centres alone:** 14 to 15 buildings, misses of 337 to 457 days. Too few and too noisy to use alone.

**Counted from the buildings (map list, no look-ahead).** ![funnel](/bulk2/runs/prompthack-viran/work/w3-construction-ground/pics/a3_estonia_building_first_funnel.png) 597 public buildings on the map; 206 got a permit 2019 to 2023; 176 by 28 Nov 2022 (four full years to follow); 114 filed a start notice; 70 had a works call naming the address; **39 (22%) had a fit-out call naming the address within 4 years**: 31 of 114 with a start notice against 8 of 62 without. By type: hospitals 7 of 14, colleges 5 of 6, schools 14 of 70, kindergartens 10 of 63, clinics 2 of 15, universities 1 of 8. Mirror: 25 fit-out calls in the 3 years after the permit against 4 before. Ownership was not checked (some clinics and schools are private).

**The watch list tested on three past dates.** ![backtest](/bulk2/runs/prompthack-viran/work/w3-construction-ground/pics/a3_estonia_watchlist_backtest.png) List rule run as of 28 Nov 2022, 2023 and 2024 with only what was dated up to then; a hit is a fit-out call naming the address within 2 years. Best class (start notice plus an earlier works call): 5 of 29 (17%) in the map cohort, against 20 of 1,067 (2%) for buildings off the list. Permit only: 3 of 103. The list ranks buildings; it does not predict a call. The address join also sees a minority of calls: 14% of hospital buyers' and 20% of municipal buyers' fit-out calls name a street address that could be resolved.

**Five cases: every hospital and health-centre building in the sample with a furnishing-titled call, not picked for fit.** ![cases](/bulk2/runs/prompthack-viran/work/w3-construction-ground/pics/a3_estonia_health_cases.png) Prediction = start notice + 232 days, band +133 to +363.

| Building (buyer), register code | Saw | Predicted | Happened |
|---|---|---|---|
| Kadrina health centre (Kadrina Vallavalitsus), 121266998 | energy label 2018-12-05, permit 2019-02-05, start notice 2019-07-09 | 2020-02-27 (2019-11-18 to 2020-07-08) | furnishing call 2020-02-21, procurement 1650000: 6 days early |
| Saku health centre (Saku Vallavalitsus), 121275066 | permit 2019-05-10, works call 2019-11-18, start notice 2020-03-10 | 2020-10-29 (2020-07-20 to 2021-03-10) | furnishing call 2020-09-29, procurement 2329852: 30 days early |
| Rakvere hospital rehabilitation complex (Aktsiaselts Rakvere Haigla), 108010926 | works call 2020-04-09, start notice 2020-07-20 | 2021-03-09 (2020-11-30 to 2021-07-17) | fittings call 2021-03-02, procurement 2921452: 8 days early |
| Alatskivi health centre (Peipsiääre Vallavalitsus), 121318399 | permit 2020-02-07, design-and-build call 2020-03-28, start notice 2021-03-31 | 2021-11-18 (2021-08-10 to 2022-03-22) | furnishing call 2022-08-04, procurement 4841940: 259 days late |
| Viljandi hospital and health centre Tervikum (Riigi Kinnisvara Aktsiaselts), 121337199 | permit 2020-11-09, works call 2021-01-05, start notice 2021-05-27 | 2022-01-11 (2021-10-04 to 2022-04-30) | furnishing call 2024-06-14, procurement 7497924, TED 358896-2024: 884 days late |

Tender pages: `https://riigihanked.riik.ee/rhr-web/#/procurement/<id>/general-info`. The Rakvere register code carries several permits; that start notice is linked to the complex by timing and address only.

**Open now** (`a3/open_estonia.csv`, 214 rows, 101 still live; the backtest says roughly 5 to 10 of them will show a call within 2 years). Best class, start notice plus a works call: Narva hospital, Haigla tn 5 (121445789), start notice 2026-08-31, window 2027-01-11 to 2027-08-28; Rapla hospital, Alu tee 1 (109022306), start notice 2026-05-27, window open now to 2027-05-24; Tartu University, Näituse tn 13a (104025095), start notice 2026-11-10, window 2027-03-23 to 2027-11-07. Hospital rows are weak proof of "no call yet": Kuressaare hospital had two equipment calls in July 2026 that do not name the address.

**What a supplier does:** take the energy label notice as the first sight of a designed public building (name the buyer, start the talk); take the start notice as the clock (first fit-out call in 4 to 12 months); stop when the use-permit application appears.

**Limits:** register dates are document dates (documents dated 27 and 28 Nov 2026 were served on 28 Nov, so new ones appear within a day; older ones not proven). The tender end of 145 rows was read in the register's open-data dump, not on the notice page (the live API answered 500); prior notices and awards are not in that dump, so they are not flagged. Fit-out bought inside the works contract, through frameworks or below the threshold is invisible.

**Lithuania and Latvia: the same chain exists in open files; cases, not a count.** ![LT LV](/bulk2/runs/prompthack-viran/work/w3-construction-ground/pics/a3_lithuania_latvia_cases.png)
- Vilnius, Santaros clinics, new paediatrics block: special architectural requirements 2019-02-07 (SARD-01-190207-00066), permit 2020-03-25 (LSNS-01-200325-00309), then laboratory furniture call 2021-09-10 (TED 456646-2021): 946 and 534 days.
- Vilnius, Academy of Music and Theatre campus: requirements 2019-08-20, permit 2020-10-09, works call 2021-02-22 (TED 89032-2021; 552 and 136 days), campus furniture call 2024-06-04 (TED 328316-2024; 1,334 days after the permit).
- Riga, children's hospital new block: construction case BIS-BL-382666-36519 opened 2021-03-04, then a specialised-workplaces call 2024-01-11 (TED 18454-2024), 1,043 days. The Latvian open file has no permit date.
- Measured in the Lithuanian file (81 health or education addresses with a new-building permit 2019 to 2023): requirements come a median 258 days before the permit (n=26). Only 7 of 105 permit addresses appear in a TED fit-out call: the national tender register would be needed.
- **Sweden:** the official gazette that announces every granted building permit (poit.bolagsverket.se) answers every path with a bot check and a CAPTCHA. Not read; we did not go around it.


### 1d. France: the permit file carries the buyer's company number, and the result is mostly negative (measured 28 Nov 2026, 18:47 to 19:34 UTC)

![france](/bulk2/runs/prompthack-viran/work/w3-construction-ground/pics/a3_france_mirror_and_funnel.png)

**Short answer.** The exact join works, but French public buyers almost never publish a fit-out call that names the new building: 15 of 1,375 permits in 4 years. Hospitals show no lift at all. Good as a clock for the few that do; DEAD as a way to find medical-device calls.

**The file.** Sitadel, the national file of building permits, non-residential part (open API of the ministry's statistics service, no key; edition 2026-11: 802,474 permits 2013 to Oct 2026). Each permit gives the applicant as a legal person with its company number (SIREN), the address, floor area by use, and three dates: authorisation, declared start of works, declared completion. One permit: https://data.statistiques.developpement-durable.gouv.fr/dido/api/v1/datafiles/f8f0700f-806c-40a7-83b1-f21cf507e7c4/json?millesime=2026-11&NUM_DAU=eq:&lt;permit number&gt;

- How late a record appears: a permit a median 51 days after authorisation, a declared start a median 81 days after it happened (a quarter take more than 198 days). The signal date used here is the day the monthly edition carrying the record came out (end of the month after the month the record was taken into account), not the authorisation date. Older editions are not served, so first appearance in 2018 to 2023 is inferred, not observed.
- Cohort: 1,886 health and teaching permits of 1,284 public bodies (hospitals 278, universities 84, regions 145, departments 219, communes 782), authorised 2018 to 2023, new building of 500 m² or more or a large extension. Declared start filled for 79%.
- Tender side: BOAMP (441,933 works and supply calls 2015 to 2026) and TED. The buyer's number is in the notice for 83 to 94% of these buyers' calls from 2022 and for 9 to 16% before; earlier years use the buyer name learned from the numbered notices (27 of 30 sampled name links right).

**Counted** (1,155 permits public Jan 2020 to Nov 2023; calls in the 3 years after against the 3 years before the permit became public):

| Calls of the same buyer | After | Before |
|---|---|---|
| All fit-out calls (baseline) | 6,141 | 4,937 |
| Fit-out calls that name the site commune | 653 | 597 |
| Fit-out calls that name the building (strict) | 20 | 3 |
| Works calls that name the building (strict) | 385 | 338 |
| Hospital applicants, all fit-out calls | 406 | 422 |
| Hospital applicants, calls with medical-equipment words | 101 | 111 |

- Hit rate within 4 years, strict rule: 15 of 1,375 permits (12 right when read). Regions (new lycées) 6 of 118, hospitals 3 of 200, communes 3 of 532, universities 0 of 68.
- In all of BOAMP 2015 to 2026 only 72 supply calls name a new health building, against 2,351 public health and care permits of 500 m² or more.
- Works calls come first: the first works call precedes the public authorisation for 322 of 489 permits (median 81 days before) and the declared start for 339 of 371.
- The clock, where a call exists: first fit-out call a median 331 days after the start became public (middle half 257 to 461, 14 buildings); leave-one-out miss 108.5 days from the public start against 158.5 from the public authorisation on the same 14 buildings. Same direction as Estonia (108 against 225), on a small count; with looser join rules the start was not tighter. Eleven further health buildings found by hand: median 334 days, 4 of 11 inside the window.
- Hand-read precision: 18 of 24 automatic strict joins right or probably right.
- None of the French calls found is for medical devices: furniture, kitchen, laundry, teaching equipment.

**Cases** (prediction = the day the start became public plus 331 days, window 257 to 461 days)

![france cases](/bulk2/runs/prompthack-viran/work/w3-construction-ground/pics/a3_france_cases.png)

| Building | What we saw | What we predicted | What happened |
|---|---|---|---|
| CH Saint-Malo, mental-health unit, 6,196 m² (permit 03528819A0037) | permit public 2019-06-30; start public 2020-03-31 | fit-out call 2020-12-13 to 2021-07-05 | furniture and appliances call for the new unit 2021-03-27 (BOAMP 21-40030), 361 days after the start became public. Joined by name and hand-read |
| CH de la région de Saint-Omer, new nursing home and long-stay unit, 7,081 m² (permit 0621392000008) | permit public 2021-02-28; start public 2021-07-31 | 2022-04-14 to 2022-11-04 | call 2022-06-30 (BOAMP 22-90497), 334 days after; published by CH Dunkerque, the group's lead hospital. Not confirmed that the permit is exactly that unit |
| CHU Rouen, emergency-service building, 2,008 m² (permit 0765401850103) | permit public 2018-12-31; start public 2020-07-31 | 2021-04-14 to 2021-11-04 | furniture call 2021-03-28 (BOAMP 21-41196), 17 days before the window (this building is inside the sample the window was fitted on) |
| Région Provence-Alpes-Côte d'Azur, Cité Scolaire Internationale, Marseille, 15,723 m² (permit 0130552100440) | permit public 2022-02-28; start public 2022-05-31 | 2023-02 to 2023-09 | first furniture and teaching equipment call 2024-01-28 (BOAMP 24-9500), 607 days after: late |
| CHU Caen, reconstruction, 22,543 m² (permit 01411820R0004) | permit public 2020-11-30; start public 2021-03-31 | 2021-12-13 to 2022-07-05 | nothing named to 28 Nov 2026. A miss |

**Why it fails for hospitals** (seen in cases, not measured): hospital groups tender through the lead hospital, so the number on the call is not the applicant's; central purchasing bodies were not checked; fit-out is often a lot inside the works call.

**Forward list, 28 Nov 2026.** 207 public health and university permits with a declared start in 2025 or 2026 and no named fit-out call yet, 997,384 m² (`/bulk2/runs/prompthack-viran/work/w3-construction-ground/a3/open_france.csv`). Window open now for 68: AP-HP Saint-Ouen (144,942 m², start 2026-02-05, window 2026-11-12 to 2027-06-04), GH Bretagne Sud Quimperlé (20,565 m²), CHU Saint-Étienne (15,137 m²), Université de Limoges (12,003 m²). By the count above, expect roughly 1 to 5 in 100 to produce a named call.

**What a supplier does.** Use the file as a free dated list of public buildings under construction with the owner's number and the floor area, and call the owner; do not wait for a named call. Full report: `/bulk2/runs/prompthack-viran/work/w3-construction-ground/a3/FINDINGS4.txt`.


### 1e. UK and Ireland: the planning application that names the machine (measured 28 Nov 2026, 18:47 to 20:00 UTC)

![uk planning](/bulk2/runs/prompthack-viran/work/w3-construction-ground/pics/a7_planning_names_the_machine.png)

**Short answer.** PARTIAL, close to dead as a predictor of open calls. A hospital's planning application that names a device room ("linear accelerator facility", "extension for an additional MRI scanner") is public the day it is validated, but the device is then mostly bought with no open call. It is a dated list of device rooms being built, not a tender forecast.

**Source.** Council planning registers through the free PlanIt API (https://www.planit.org.uk/api/applics/json?search=...): 1,684 applications 2018 to 2026 naming a device room, 650 at public hospital sites (205 planning authorities, 304 sites). Tenders: Contracts Finder, Find a Tender and TED, 41,316 notices of health buyers. Join: the tender text names the same hospital and the title the same room family.

**Counted forwards** (first application per hospital and room, validated 2018 to 2022; 3 years after against the mirrored 3 years before):

| Room named in the application | Applications | Open call after | Open call before | Award only after | Nothing found by name |
|---|---|---|---|---|---|
| Linear accelerator, PET, MRI, CT, cath lab | 111 | 6 | 4 | 14 | 91 |
| All 11 room families (with theatres, laboratories, wards, endoscopy) | 306 | 21 | 17 | 28 | 257 |

- Any notice, call or award: big devices 20 after against 10 before; all rooms 49 against 31. The lift is in direct awards and framework call-offs: the application says "this trust is buying now", but there is usually nothing open to win.
- When a call follows (21): median 546 days after validation (162 to 825). Works calls 19 after against 14 before; device calls 5 after against 7 before.
- Wording: only "extension" shows a lift (14 against 7, of 118). "Modular" 3 against 3 (of 83), "replacement" 1 against 1 (of 29): modular and replacement rooms are bought without a call.

**Cases** (both ends opened tonight)

| Hospital | What we saw | What we predicted | What happened |
|---|---|---|---|
| Western General Hospital, Edinburgh (NHS Lothian) | application 19/03375/FUL validated 2019-07-15: "two storey new build Linear Accelerator Treatment Facility" https://www.planit.org.uk/planapplic/Edinburgh/19/03375/FUL/ | a linear accelerator purchase for this site | open call for a 6MV radiotherapy machine 2021-11-02 (+841 days) https://www.find-tender.service.gov.uk/Notice/027461-2021 |
| Royal Hallamshire Hospital, Sheffield (buyer: University of Sheffield) | application 18/00811/FUL validated 2018-02-27: extension for a PET-MRI facility | equipment and fit-out calls | shielded cabinets call 2019-08-16 (+535) https://www.contractsfinder.service.gov.uk/Notice/e02a496d-ce55-4ef0-9f35-894076a82421 ; ground-floor fit-out call 2020-03-26 (+758) |
| Royal Surrey County Hospital, Guildford | application 20/P/01021 validated 2020-06-24: extension for an additional MRI scanner | works call for the MRI extension | "MRI (Haste) Development - Pre Tender" 2021-05-10 (+320) https://www.contractsfinder.service.gov.uk/Notice/38c180c6-55ce-4c02-bfb5-63576660d46b |
| University Hospital Limerick (Ireland, Health Service Executive) | application 23383 received 2023-07-19: extension to the radiology department and the MRI building https://eplanning.ie/LimerickCCC/AppFileRefDetails/23383/0 | works call for the extension | works call 2025-04-22 (+643) whose text repeats the application almost word for word https://ted.europa.eu/en/notice/-/detail/259448-2025 . One case, no count |
| Milton Keynes Hospital (the usual outcome) | application 21/00124/FUL validated 2021-01-15: two modular buildings for MRI scanners | - | award without a prior call 2021-04-16 (Find a Tender 008118-2021), 91 days later. Not in the pairs file |

**False alarms seen.** A "cath lab roof" job that was general roofing; an abbreviation shared by two hospitals; at Queen Elizabeth Hospital Birmingham the enabling-works call for PET came before the application.

**What a supplier does.** Do not wait for the tender: for 91 of 111 big-device applications nothing by name ever appeared. Call the trust and the framework holder in the months after validation. For linear accelerator bunkers and PET or MRI extensions the device follows the building by 1.5 to 2.5 years (three cases); room-fitting suppliers (shielding, cabinets, air handling) get 9 to 18 months.

**Forward list, 28 Nov 2026.** 53 applications validated 2025 to 2026 at public hospital sites, no call found yet: MRI 14, endoscopy 8, diagnostic centre 7, theatre 7, PET 5, CT 3, cath lab 3, linear accelerator 2 (`/bulk2/runs/prompthack-viran/work/w3-construction-ground/a7/forward_list_2026-11-28.csv`). A calling list.

**Limits.** PlanIt's search returns only part of the national register. Find a Tender publication dates were re-read for 5 records only (the API rate-limited); the 14 rows in the pairs file are the ones opened tonight. Framework purchases are invisible to a name join. Not tested: Finnish and Estonian permit texts for device-room words, Scottish and Welsh portals read directly, Irish eTenders. Full report: `/bulk2/runs/prompthack-viran/work/w3-construction-ground/a7/FINDINGS.txt`.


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


### 3b. The same idea abroad: Norway and Estonia do it better than Finland (measured 28 Nov 2026, 17:43 to 18:53 UTC)

![new public bodies](/bulk2/runs/prompthack-viran/work/w3-construction-ground/pics/a5_estonia_fitout.png)

**Short answer.** A new entity becomes a buyer when the register itself says it is public. A public-sounding name is not enough anywhere.

**Counted forwards** (every new entity of the kind, registered 2017/18 to 2023, followed to its first call for tenders under the same register number; exact join, no name matching):

| Country and kind of new entity | New entities | Became a buyer | Median days to first call |
|---|---|---|---|
| Estonia: new state agency | 18 | 14 (78%) | 347 |
| Estonia: company majority-owned by a municipality, building word in the name | 12 | 7 (58%), all seven with a works call | 477 |
| Norway: legal form is public (inter-municipal company, municipal enterprise, health trust) | 50 | 24 (48%), 19 within two years | 308 |
| Estonia: company majority-owned by a municipality, any name | 25 | 7 (28%) | 477 |
| Estonia: foundation with a building or facility word in the name | 31 | 13 (42%) | - |
| Estonia: foundation, any (public and private mixed) | 152 | 17 (11%) | 610 |
| Norway: company coded as municipally owned, all | 866 | 94 (11%); water and waste 9 of 21, energy 37 of 148 | 1,537 |
| Norway: municipally owned real-estate company | 294 | 16 (5%) | 1,014 |
| Finland: real-estate company with a public-building word (section 3) | 85 | 5 (6%) | - |
| Baseline, old bodies with a new number: merged Norwegian municipalities | 40 | 40 (100%) | 454 |

- Out of sample (registered 2024 to 2025, short follow-up): Norway public forms 2 of 9 so far, both inter-municipal companies; Estonia municipal companies 2 of 5. In Estonia the building-word rule did not carry: the two new hits are named "management" and "services".
- Works can come at once, fit-out late: several Estonian project bodies published their works call 8 to 49 days after registration and their furniture and equipment calls 500 to 620 days after. So this trace is a fit-out clock and a new name for the watch list, not a works warning.
- Norway, first works call: median 454 days (9 bodies); first supplies call: median 643 days (17 bodies).
- TED alone would miss the Estonian cases: it carries the buyer code only from 2023, and most of these first calls are below the EU threshold. The national register's open monthly files carry the code on all 108,916 notices 2018 to 2026.

**The tax entry as a selector (found late, read with care).** Estonia's register dump shows whether an entity has a VAT number today: municipal companies with one 6 of 8 became buyers, without 1 of 17; foundations 15 of 42 against 2 of 110; registered 2024 to 2025: 4 of 14 against 0 of 24. It is today's status with no date, so the order in time is not shown. Finland: the record of a new real-estate company shows a landlord's VAT entry; with it and an address filter (not care-of a private fund manager, no street number in the name) the weak spot goes from 5 of 85 to 4 of 13. Fitted on 10 hits in the same sample; the re-test failed because the trade-register API stopped answering. Norway: the same flag gives 8% against 4%.

**Cases**

| New entity | What we saw | What we predicted | What happened |
|---|---|---|---|
| Sihtasutus Märjamaa Valla Spordikeskus (Estonia, 90014388), a foundation for one sports hall | entered in the register 2018-07-19 | works call soon, equipment calls in one to two years | works call 2018-09-06 (2018-047165, +49 days); gym equipment call 2020-01-20 (2020-075815, +550); scoreboards and screen 2020-02-06 (+567) |
| Osaühing Lääneranna Haldus (Estonia, 17018560), municipal | entered 2024-07-01 | fit-out calls for the new Lihula school | furniture call 2024-12-20 (+172) https://ted.europa.eu/en/notice/-/detail/785407-2024 ; hall AV equipment 2025-07-02 (+366) |
| OÜ Oru Kultuurisaal (Estonia, 14766527), municipal | entered 2019-07-23 | hall fit-out after the works | works 2019-07-31 (+8); stage curtains and rigging 2021-04-07 (2021-103716, +624); sound and lighting 2023-08-29 (+1,498) |
| Østfold Avfallssortering IKS (Norway, 924961821) | registered 2020-07-04 | "will tender a sorting plant" | consultant call 2021-11-11 (2021-344948, +495); sorting line 2022-10-10 (2022-938299, +828); building works 2024-05-07 (2024-106686, +1,403) |
| Valdres brann- og redningstjeneste IKS (Norway, 920213820) | registered 2018-01-26 | vehicles, then a station | fire engines 2019-01-25 (2019-330570, +364); fire station works 2020-06-29 (2020-308062, +885) |
| BOP4 AS (Norway, 923617019), municipal project company | registered 2019-10-16 | a building call under this number | prequalification for the new children's hospice 2020-11-30 (2020-308096, +411) |
| Luftambulansetjenesten HF (Norway, 818711832), health trust | registered 2017-05-08 | medical device calls | ventilators 2018-02-22 (2018-929511, +290). A conversion of an earlier company: old body, new number |

![norway](/bulk2/runs/prompthack-viran/work/w3-construction-ground/pics/a5_norway_new_buyer.png)

**False alarms.** Norway: 26 of the 50 never tendered under their own number (five swimming-hall enterprises: the municipality tenders for them). Estonia: 18 of 25 municipal companies (inherited shells, family-doctor practices, sport clubs) and 135 of 152 foundations (most are private).

**New facility records: too late for works, a coin flip for fit-out.** A new school record in Finland's national education register (key-less API, planned schools carry a status and a future start date) is created a median 89 days before opening; Norway registers a new sub-unit a median 8 days after its start date. Works calls came a median 508 to 519 days earlier. Fit-out calls naming the school: Finland 6 schools after the record against 7 only before (of 50); Norway 9 against 7 (of 105). Keeping only records made 150 or more days before opening looked good in the same sample (7 after, 1 before, of 20) but did not hold on Finnish day-care units (1 against 1, of 125) or on Norway 2024 to 2026. What does come after the record: science, sports, workshop and gym equipment, not the main furniture lot. Picture: `/bulk2/runs/prompthack-viran/work/w3-construction-ground/pics/a5_new_school_record.png`.

**UK and Sweden.** UK looked backwards only (Find a Tender buyers with a company number issued since 2018: 116, median 1,226 days from incorporation to first notice, biased late); a forward count needs a free Companies House key. Sweden: about three new public-form bodies a year, 9 of 17 found as EU-level buyers, none a building project.

**Open today, checkable later.** Estonia: Aktsiaselts Tallinna Haigla (17317209, the new city hospital company, entered 2025-09-02; first call 2026-01-29, no works or equipment call yet); OÜ Vinni Tervisemaja (17209833, a health-centre building, entered 2025-04-01, no call in 606 days: due by about April 2027 or a false alarm); Hiiumaa gümnaasium ja rakenduslik kolledž (77002251, new state school, entered 2026-01-30: first call due by early 2027). Norway: Drammensfjorden Avløpsselskap IKS (937978626, registered 2026-08-18, "build, own and run treatment plants"); Østre Agder Interkommunale Helsebygg IKS (931652354, a health-building company, registered 2023-10-26, no own call yet). Finland, planned school records with no call naming them: Postipuiston peruskoulu and Hermannin peruskoulu, Helsinki (record 2026-08-18, start 2027-08-01).

**What a supplier does.** Estonia: download the two register dumps daily (about 53 MB), keep new state and municipal agencies and companies whose shareholder is a municipality. Norway: weekly query for new inter-municipal companies, municipal enterprises and health trusts (about 7 a year) and municipally owned water, waste and energy companies. Call in the first year, before the first framework is set.

**Limits.** Estonia's shareholder file shows today's owner (entries start Sept 2023). Estonian tender dates come from the national register's open monthly files; its notice pages were not opened. Small counts everywhere: 7 to 24 hits per rule.


## 4. The volunteer mapper (OpenStreetMap edit history)

![osm](/bulk2/runs/prompthack-viran/work/w3-construction-ground/pics/own_osm_mapper_clock.png)

**Rule.** When a mapper first tags a public building's plot as under construction, the fit-out calls naming that building follow, a median 353 days later. A typed opening date is a second clock: in the two Nordic cases below the call came before it, but across Europe calls came after the typed date more often than before (4 before, 21 after; section 4b), so read it as "not before".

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

**What to tune.** Use only sites whose construction=* value is a public type (school, hospital, prison, fire_station): fewer private sites. Use the opening_date tag as a second clock and re-read it weekly: the dates slip (section 4b), and each revision is itself news.

**What a supplier does.** Daily diff of new construction tags with a public type in the target countries (the map publishes minutely change files). Each new one: a dated site with coordinates, often a name and an opening date. It needs no satellite and no cloud-free day.

**Open today.** 43 named sites are tagged as under construction with a typed opening date after Nov 2026 (`/bulk2/runs/prompthack-viran/work/w3-construction-ground/own/open_osm_opening.csv`). With no fit-out call found so far: Tampereen uusi pääpoliisiasema (2027), Lastenpsykiatrian uudisrakennus (2027, typed 2026-10-22), Lapuan uimahalli (2027-08), Karhulan koulukeskus (2027-08-23), Keltasirkunpolun päiväkoti (2027-06-01), Anstalten Mariestad (2027-07-01), Veiavangen ungdomsskole (2028-08-01), Takahuhdin koulu B-talo (2029-08-01).


### 4b. The same clock in the rest of Europe (measured 28 Nov 2026, 17:45 to 18:48 UTC)

![osm europe](/bulk2/runs/prompthack-viran/work/w3-construction-ground/pics/a6_fair_test_before_after.png)

**Short answer.** The clock carries over for university and research buildings, not for hospitals, and so far in one fair test. It stays dead as a works warning.

**The fair test.** 153 named hospital and university sites first tagged "under construction" in 2018 or 2019 in 14 countries (Germany 53, UK 24, France 23, Poland 16, Italy 10, Spain 7 and seven more). Same TED full-text query on both sides (three distinctive name words plus the town, calls only), 3 years before the edit against 3 years after.

| Group | Sites | Fit-out call in the 3 years after | In the 3 years before |
|---|---|---|---|
| Sites named after the project | 115 | 21 | 10 (16 after only, 5 before only; sign test p = 0.03) |
| University buildings | 70 | 19 | 11 |
| Hospitals | 44 | 2 | 3 |
| Sites named after the whole institution (a built-in control) | 38 | 5 | 5 |
| Works calls, all sites | 153 | 19 sites, 109 calls | 24 sites, 217 calls |

- First fit-out call: 189 / 376 / 499 days after the edit (quartiles, 21 sites; the Nordic median was 353).
- Read by hand at title and buyer level: about 14 of the 21 "after" sites and 3 of the 10 "before" sites are the same building. One cohort and a loose text join: supported, not proven.
- Where it does not show: sites tagged 2024 to 2025 with 1 to 1.5 years each side (4 against 3; 2 against 1), and a strict "name in the call title" rule (TED titles before 2023 do not carry names). UK on Contracts Finder: 8 sites after, 8 before, no lift.
- Hand-read precision of the name join: 22 of 30 true (73%), 1 weak, 7 false. Main cause: the mapped site carries the name of the whole institution, so every call of that buyer matches.

**Opening date typed by the mapper.** 238 current European sites carry a readable date; 226 were in the future when typed, a median 494 days ahead (295 to 841). 25 were revised at least once; 59 show a date already passed while still tagged as a site. On finished sites the "finished" edit came a median 101 to 114 days after the typed date. At sites with a strict join, 4 fit-out calls came before the typed date and 21 after it: projects slip.

**Who is mapped.** Named public sites tagged as under construction today, per million people: Finland 4.8, Germany 4.4 (369 sites), France 1.8, Italy and Spain 1.1, UK 0.8. Of 543 hospital works projects on TED 2023 to 2025 in 13 countries, 81 (15%) had a mapped hospital site in the same town by 6 months after the call, 108 (20%) at any time (town-level match, a floor). Volunteers cover about one hospital project in five to seven.

**Cases** (47 verified pairs, 40 buildings, 19 countries, 21 for medical devices or instruments; leads 26 to 2,104 days, picked cases, not a sample; every map version and tender date re-read tonight).

![osm europe cases](/bulk2/runs/prompthack-viran/work/w3-construction-ground/pics/a6_mapper_clock_europe.png)

| Building | What we saw | What we predicted | What happened |
|---|---|---|---|
| Nuovo Ospedale San Cataldo, Taranto (Italy) | way 1167422365 version 1, 2023-04-29: a named hospital building site https://api.openstreetmap.org/api/0.6/way/1167422365/1.json | equipment calls for this hospital within about a year | X-ray devices call 2024-07-01 (+429 days) https://ted.europa.eu/en/notice/-/detail/390413-2024 ; signage (+356) and videolaparoscopy (+488) calls too |
| Nouvel Hôpital Trousseau, CHRU de Tours (France) | way 1230854745 version 1, 2023-12-13, opening date 2026 typed the same day (since moved to 2029) | medical fit-out calls from 2025 | sterilisers and washer-disinfectors call 2026-07-07 (+937 days) https://ted.europa.eu/en/notice/-/detail/466541-2026 |
| Amphitrite dental school, Malmö universitet (Sweden) | way 250374842 version 5, 2025-07-30; opening 2027 typed 2025-10-09 | dental equipment call before 2027 | dental units call 2026-03-30 (+243 days) https://ted.europa.eu/en/notice/-/detail/215924-2026 |
| T-sairaalan lisäosa, Turku (Finland) | relation 18356615 version 1, 2024-12-01 | medical equipment calls within a year | dialysis machines call 2025-05-26 (+176 days) https://ted.europa.eu/en/notice/-/detail/335896-2025 |
| Haus Adeline Favre, health sciences, Winterthur (Switzerland) | way 644627931 version 1, 2018-11-15, landuse=construction with the name | furniture calls about a year later | seats and school furniture call 2019-11-26 (+376 days) https://ted.europa.eu/en/notice/-/detail/561072-2019 |
| Institute of Chemical Epigenetics, LMU Munich (Germany) | way 636809714 version 1, 2018-10-22 | furniture, then laboratory equipment | furniture call 2020-03-04 (+499) https://ted.europa.eu/en/notice/-/detail/106074-2020 ; laboratory equipment 2020-08-14 (+662) https://ted.europa.eu/en/notice/-/detail/381418-2020 |
| Hospital Universitario de Cuenca (Spain) | way 784872706 version 1, 2020-03-26 | "this hospital will need everything" | two linear accelerators call 2024-06-06 (+1,533) https://ted.europa.eu/en/notice/-/detail/334966-2024 ; MRI 1.5 T call 2024-07-18 (+1,575). Too long a lead to time anything |

**Forward list, dated 28 Nov 2026.** 116 European public sites tagged as under construction with a future opening date (`/bulk2/runs/prompthack-viran/work/w3-construction-ground/a6/forward_opening_calendar.csv`); 34 are medical or university, 30 of those with no fit-out call naming them on TED 2023 to 2026 (national portals not checked). Among them: Nouvel Hôpital d'Argenteuil east phase (2027), National Children's Hospital, Dublin (2027), Ospedale della Sibaritide (2027), Institut de Cancérologie CHU Caen (2027-05), Unidad de Protonterapia San Sebastián (2027-09), Zentralbau II Klinikum St. Georg Leipzig (2028), Uni Basel Neubau Biomedizin (2029), Nye Aker sykehus Oslo (2031). All 292 medical and university sites tagged today: `/bulk2/runs/prompthack-viran/work/w3-construction-ground/a6/europe_medical_university_sites_now.csv`.

**Daily run.** One query on the public QLever copy of the map (https://qlever.dev/api/osm-planet, no key, 6 to 15 seconds for the whole world) lists everything tagged as under construction with a public type: 4,618 objects worldwide today, 1,467 medical or university. Diff against yesterday, then pull the history of each new one.

**Limits.** No full-history server answered tonight (ohsome 503, Overpass attic 502/504), so past sites are only objects that still exist: deleted site outlines are missing and first-edit dates are biased late. About 1 first edit in 19 cites a planning paper or press release in its changeset comment (88 of 1,635): an earlier source for free, not yet joined to tenders. Free full-history extracts (Geofabrik, needs a free map login) would let all of Europe be counted in one pass.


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

![FAA measured](/bulk2/runs/prompthack-viran/work/w3-construction-ground/pics/a1_faa_measured_method.png)

**Rule:** a filing in the FAA obstruction archive (structure type building or crane) whose text names the Department of Veterans Affairs (VA) means an activation or outfitting call for that place follows on SAM.gov.

**Source:** FAA obstruction evaluation (OE/AAA) public case archive, one file per year and region, no login. Pulled tonight: 953,977 cases for 2018 to 2026; 154,630 are cranes or buildings. Each case has the date the FAA received it, coordinates, a structure name, and the stated start and end of work. Tender side: the SAM.gov contract-opportunities bulk archive from fiscal year 2014, each call counted at its first posting.

**Counted forwards, mechanically (round 3).** Filter: type building or crane, received 2018 to 2023, structure name, proposal or location text contains a VA word (VAMC, CBOC, "veterans affairs", "VA medical / clinic / hospital"); maintenance filings dropped by a word list; filings within 1 km merged. One site dropped by hand (a private research centre that cites a VA hospital as a landmark). A hit is a solicitation with an activation, outfitting or FF&E word and the city in its title, within 4 years after the filing.

| Group | Sites | Call after | Call in the mirrored 4 years before | Days to first call: lower quartile / median / upper |
|---|---|---|---|---|
| Filing names VA | 15 | 9 | 1 | 281 / 417 / 774 |
| The same, furniture and casework calls added | 15 | 11 | 4 | 297 / 678 / 869 |
| Control: crane or building within 0.5 km of a VA hospital, VA not named | 29 | 6 | 0 | - |
| Military, NIH/CDC, federal laboratories | 10 | 0 | - | - |

- On reading, 8 of the 9 hits are the same building (the Washington DC filing is a parking structure; its call is a fit-out elsewhere on the campus).
- **Equipment calls double.** ![event study](/bulk2/runs/prompthack-viran/work/w3-construction-ground/pics/a1_faa_event_study.png) VA calls for medical equipment, instruments or furniture whose title names the city: 40 in the 4 years before the filing, 90 in the 4 years after (2.2 times); at the control sites 226 and 287 (1.3 times). Without the two busiest sites (Tulsa, Phoenix): 32 and 53.
- **Not proven against the control:** named against control gives p = 0.068 (Fisher) and 0.14 (permutation). VA posted more calls every year after 2019, which flatters any before-and-after count. Fifteen sites is a small sample.
- **Coverage is low, and this is the honest limit.** Of 60 VA facilities with an outfitting call 2020 to 2026, 5 had a VA-named filing for the same building beforehand (8%). Most new VA clinics are leased and low-rise, so no aviation notice is due. At Lecanto, Killeen and Tampa the outfitting call came before the filing.
- **A better-covered neighbour found on the way (a tender, not a paper trail):** a VA lease notice naming the city precedes the outfitting call at 38 of the 60 facilities, by a median 537 days (middle half 430 to 654, n=33).

**Cases (saw, predicted, happened).** ![cases](/bulk2/runs/prompthack-viran/work/w3-construction-ground/pics/a1_faa_filings_va_fitout.png) Twelve buildings read by hand, first posting of each call: 65, 184, 262, 314, 417, 449, 470, 547, 707, 774, 1,043 and 1,242 days (median 460).
- **Phoenix 32nd Street VA clinic.** Saw: case 2019-AWP-10291-OE "Veterans Administration CBOC Medical Center", a 112 ft building, received 2019-09-11, stated work to 2020-09-12. Predicted: equipment calls for a new clinic after the stated end. Happened: solicitation 36C77621Q0423 (exam tables) first posted 2021-08-18, 707 days; 36C77621Q0524 (medication dispensing) 2021-10-04. 18 equipment calls name Phoenix in the 4 years after, 6 before.
- **New Tulsa VA hospital.** ![Tulsa](/bulk2/runs/prompthack-viran/work/w3-construction-ground/pics/a1_faa_tulsa_trace.png) Saw: case 2023-ASW-13538-OE, a 250 ft crane, "Veterans Hospital In Tulsa", received 2023-09-05. Happened: ceiling patient lifts "for new Tulsa hospital" 36C25924Q0272, 2024-03-07, 184 days; then 18 equipment calls naming Tulsa in the 3.2 years after against 2 in the 3.2 years before: pathology grossing station, osmometer, ultrasound tables, vascular ultrasound scanner, tissue processor, MRI metal detection, pharmacy automation, defibrillators.
- **Loveland (Northern Colorado) VA clinic.** Saw: case 2020-ANM-6776-OE "VA Clinic", received 2020-12-18. Happened: 36C25922Q0170 (audiology booths) 2022-02-08, 417 days; exam tables 36C25922Q0226 2022-03-17; clinic furniture 36C25922Q0242 2022-04-21.
- **Stockton VA clinic, French Camp, California.** Saw: case 2019-AWP-14126-OE "Community Based Outpatient Clinic", a 90 ft building, received 2019-11-11. Happened: "Stockton CBOC Activation Contract" 36C77623Q0249 first posted 2023-04-06, 1,242 days; eye-examination equipment "for Stockton CBOC" 36C26123Q1120, 2023-08-18. The obstacle-file record of round 1 is the same structure 396 days later.
- Also in the pairs file: Portland, Maine (dental instruments, 470 days), Lenexa, Kansas (eye examination lanes, 449), Tulsa clinic (surgical booms, 314), Fort Smith (262), Canandaigua (774), San Diego Kearny Mesa (1,071), El Paso (547). Louisville is not counted: a prior notice came 13 days before the crane filing.

**Building filing or crane filing? Stated end of work?** Neither is reliably first: where a site has both (123 sites in 1,629 hospital-worded filings) the building came first at 58, the crane at 45. The stated end of work centres the call (median 3 days before it in the 12 read cases) but is no tighter a clock: spread 474 days against 423 for the filing date.

**Is the filing public on the day it is received?** Within about 3 days: the regional file downloaded on Saturday 28 Nov 2026 holds cases received up to Wednesday 25 Nov, almost all still under study; the determination follows a median 41 days later (n=149,939). The FAA's own page says proposed cases are listed while they are being processed. Same-day publication is not proven.

**Open now.** ![forward](/bulk2/runs/prompthack-viran/work/w3-construction-ground/pics/a1_faa_forward_list.png) `a1/open_faa_predictions.csv`, 10 filings from 2024 to 2026 with no fit-out call on SAM tonight; expected window = received date plus 281 to 774 days. VA rows: Tomah, Wisconsin, building 404 addition (2025-AGL-7904-OE, received 2025-05-13, window to 2027-06-26); Bourne, Massachusetts, clinic (2026-ANE-119-OE, 2026-01-10); West Los Angeles (2026-AWP-4336-OE, 2026-03-05); Dallas hospital addition (2025-ASW-9739-OE, 2025-08-05); Minneapolis (2026-AGL-14929-OE, 2026-09-18). Already resolved: El Paso, filed 2024-08-06, call 2026-02-04, inside its window. A miss so far: Togus, Maine. The military and laboratory rows borrow the VA window and have no measured rate behind them.

**What to tune:** the VA word list (a bare "VA" needs hand drops: building-code "Type VA" hotels), dropping parking structures (6 of 10 instead of 9 of 15, median 365), and the hit definition (strict activation words against any furniture call).

**What a supplier does:** on a VA-named filing, expect the activation contract and the first equipment calls 9 to 25 months later, most of them in year 2; talk to the activation office in year 1. For the nine in ten VA projects with no filing, the lease notice is the earlier public sign.

**Elsewhere:** no equal public case register was found in Canada, the UK, Australia or Germany (one search pass); there the public trace is the crane notice to pilots. Non-federal hospital towers: 0 of 4 gave a dated public call (the new LBJ hospital tower in Houston, filed 2024-05-23, shows a board award for CT, MRI and image-guided therapy systems on 2026-03-05, 651 days later, with no open call).

**Two neighbours that died in the same lane:**
- Stormwater construction notices (US EPA, open API): 6,880 federal-operator submissions, 44 for health buildings, 11 checked against SAM titles, 0 clean pairs. At Guam the notice (2021-06-29) was filed after the works award (2021-05-10): the contractor files it, late. EPA also covers only a few states.
- Crane notices to pilots (NOTAM), Finland: the archive opens only from a home-IP machine and Finnish data starts in 2020. 274 queries (6 aerodromes, every 60 days) gave 24 crane notices. One weak case: three cranes at Oulu University Hospital 2024-04-19, then the building F furniture call 25 days later (Hilma 2024-009450); the notice names no building, so it is not counted. No crane notice within 5 km of the Helsinki, Tampere, Turku, Kuopio or Jyväskylä hospital sites.


## 9. All traces stacked into one dial (Finland, measured 28 Nov 2026, 18:52 to 19:13 UTC)

![stack dial](/bulk2/runs/prompthack-viran/work/w3-construction-ground/pics/a8_tuning_curve.png)

**Rule.** Count the different public traces a building has. More traces: fewer false alarms and fewer buildings. The best two-key rule is one call from another trade that names the building plus one physical sign that work began.

**The table.** One row per Finnish public building 2018 to Nov 2026 with the first date of every trace: energy certificate, permit decision, recorded start, satellite bare ground, map edit and typed opening date, and the earlier calls in Hilma that name it (demolition, design, project management, ground investigation, works). 1,507 buildings; 819 are public, have a searchable name and a known municipality (`/bulk2/runs/prompthack-viran/work/w3-construction-ground/a8/stack_table_fi.csv`). Registers are joined by address within 150 m; tenders by the building's name next to a building-type word, in the same municipality.

**The dial** (the day the k-th different trace fired, on or before 28 Nov 2023; a fit-out call naming the building within 3 years after, against the same search 3 years before):

| Traces seen (k) | Buildings | Fit-out call within 3 years after | In the 3 years before |
|---|---|---|---|
| 1 | 641 | 70 (11%) | 8 (1%) |
| 2 | 463 | 74 (16%) | 12 (3%) |
| 3 | 363 | 61 (17%) | 10 (3%) |
| 4 | 229 | 47 (21%) | 11 (5%) |
| 5 | 111 | 33 (30%) | 7 (6%) |
| 6 | 47 | 13 (28%) | 4 (9%) |

This is a floor: purchases inside framework contracts never name the building.

**Single traces, same test** (after | before): demolition call 15 of 48 (31%) | 1; project-management call 16 of 64 (25%) | 0; works call 72 of 353 (20%) | 11; map edit 21 of 106 (20%) | 3; satellite bare ground 20 of 111 (18%) | 4; design call 21 of 127 (17%) | 2; permit decision 48 of 318 (15%) | 9; recorded start 39 of 273 (14%) | 13; certificate 51 of 453 (11%) | 12.

**Two keys** (both seen, at least 15 buildings): design call + satellite bare ground 10 of 22 (45%) | 1 before; design call + map edit 9 of 20 (45%) | 2; demolition call + permit 8 of 20 (40%) | 1; project-management call + works call 19 of 55 (35%) | 1. Two registers alone do not lift it: certificate + permit 28 of 225 (12%) | 5; permit + map edit 21 of 98 (21%) | 4.

**From the tender side: how many fit-out calls could have been seen coming?**

![recall](/bulk2/runs/prompthack-viran/work/w3-construction-ground/pics/a8_tender_recall.png)

All 183 Hilma fit-out calls 2023 to 2026 that name a new, extended or renovated school, day-care, hospital, health centre, campus or station (`/bulk2/runs/prompthack-viran/work/w3-construction-ground/a8/tender_side_recall.csv`):

- At least one trace public 90 or more days earlier: 122 of 183 (67%); two or more: 87 (48%). First trace a median 1,050 days ahead (621 to 1,613).
- Which trace came first: works call 64, design call 36, certificate 8, project-management call 8, demolition call 3, others 3.
- Without the works call: 96 (52%). Registers only (certificate, permit, start, map edit, satellite): 49 (27%).
- By purchase (calls / with a trace): furniture 81 / 63, kitchen 23 / 20, AV 16 / 10, other equipment 18 / 12, medical 36 / 15, laboratory 9 / 2. Medical and laboratory calls are the hard ones: hospitals name the department or the device, not the building.
- Read by hand, 22 calls with a trace: 18 the same building, 4 wrong. So the true share is nearer 55 to 60% than 67%.

**What did not work.**

- A plain count on a fixed day barely beats its mirror (one or more traces by 28 Nov 2023: 38 buildings with a call after, 31 before). It mixes furnished buildings with ones about to be. With "latest trace under 2 years old and no fit-out call in the last 3 years" it runs from 25 of 266 (9%) at one trace to 12 of 54 (22%) at five.
- The order of traces does not sharpen the date much: predicting from the latest trace seen misses by a median 176 days against 214 for the permit alone on the same 55 buildings. The map edit alone is tighter where it exists (128 days, 25 buildings). The caveat: the test used only traces dated before the call, which a live user cannot know.
- Too thin to join: ground-investigation calls (191 in all of Hilma, 3 joined), Helsinki noise notices (3), project companies (5, no hits).
- 591 of 1,507 register names are too generic to search ("Päiväkoti", "Liikuntahalli").
- Hand-read join, 24 building rows: 21 name the same building or campus, 15 clearly the same construction project, 3 wrong.

**Cases**

![ladder](/bulk2/runs/prompthack-viran/work/w3-construction-ground/pics/a8_stack_ladder.png)

| Building | What we saw | What we predicted | What happened |
|---|---|---|---|
| Salon sairaalan uudisrakennus, Salo (hospital) | demolition call 2020-04-24 https://www.hankintailmoitukset.fi/fi/public/procurement/34947/notice/44844/overview ; design call 2021-06-18; certificate 267908 on 2022-05-04; bare ground 2022-08-03; permit decided 2022-11-14; start recorded 2023-05-15; map edit 2023-08-02 | the certificate alone gave a window 21 months wide (2022-09 to 2024-06); the recorded start gave 2023-11-02 to 2024-09-26 | nurse-call system call 2024-01-25 https://www.hankintailmoitukset.fi/fi/public/procedure/3789/enotice/4636/ , 255 days after the start. Two calls for the existing hospital (dishwashing line, patient lifts) came in spring 2023, before the start |
| Alakylän koulu, Seinäjoki (school), three weeks old | design call 2025-02-04; certificate 885339 on 2025-06-23; permit decided 2025-12-19; works call 2026-01-15 https://www.hankintailmoitukset.fi/fi/public/procedure/25499/enotice/38231/ ; start recorded 2026-05-19 | furniture call between 2026-11-06 and 2027-09-30 | loose-furniture call 2026-11-06 https://www.hankintailmoitukset.fi/fi/public/procedure/39822/enotice/61411/ , the first day of the window |
| Haikaran koulu, Nivala (school) | certificate 256666 on 2022-02-07; works call 2022-04-05; permit decided 2022-06-07; start recorded 2022-06-28 | furniture call between 2022-12-16 and 2023-11-09 | furniture call 2023-01-17 https://www.hankintailmoitukset.fi/fi/public/procurement/81053/notice/117654/overview , 203 days after the start |

A miss: Karin kampus, Rauma: the AV call came 85 days after the predicted window closed (the first-time furniture call was inside it).

**Today's list, 28 Nov 2026.** 231 public buildings with two or more traces, the latest since June 2024, and no fit-out call naming them yet (`/bulk2/runs/prompthack-viran/work/w3-construction-ground/a8/today_list_2026-11-28.csv`: building, municipality, owner, traces with dates and URLs, expected window, what to sell). Window open now 91, ahead 88, overdue 52 (likely bought inside a framework). 13 are medical or laboratory: Peijaksen sairaala, Vantaa (window 2027-02-08 to 2027-11-02); Kuumasairaala, Pori (start recorded 2026-11-26; 2027-05-16 to 2028-04-08); EKHVA uusi sotekeskus M-rakennus, Lappeenranta (2027-03-26 to 2028-02-17); Kuhmon sote-asema (2026-12-12 to 2027-10-26); TAYS C-rakennus, Tampere (2027-02-07 to 2028-02-14); Sotekeskus Rauma D-rakennus (2027-04-09 to 2028-02-21); OYS Rakennus C, Oulu (open: 2026-09-21 to 2027-09-28). Windows are the middle half of past lags, so about half of real calls fall outside them.

**What a supplier does.** Run the table every morning. A building enters the list at its second trace. It moves to "call now" when a call from another trade (design, demolition, project management) and a physical sign (permit, bare ground, map edit) are both present. Expect the first fit-out call 5 to 17 months after the latest trace (median 332 days, middle half 162 to 520).

**Limits.** Name joins: one fit-out call in three has no trace under the name it uses (aliases such as Ahveniston sairaala / Assi); an alias table and an address join are the first fixes. Permit and start dates are event dates; the day they became public is not proven. For 25 of 51 fit-out notices checked, the live Hilma API shows a later date than the index because the notice was later corrected; the earlier index date is used (shorter leads) and only rows whose date the live API confirms are in the pairs file. Estonia was not stacked.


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
| LEI and the Finnish e-invoice directory as signs of a new buyer | LEI: 5 of 157 Finnish candidates, 20 of 294 Norwegian; Peppol: 5 of 157 Finnish candidates, 0 of the 10 that became buyers | coverage too thin |
| New real-estate company picked by name, Norway (owner known to be a municipality) | 16 of 294 became buyers; the owner named the site in a later call for 29 companies against 22 before the company existed | knowing the owner does not rescue the name rule |
| New school or care-home record as a works warning (Finland, Norway) | works calls came a median 508 to 519 days before the record | the record is made at opening, not at the decision |
| Map edit as a clock for hospital equipment outside the Nordics | 44 hospital sites: 2 with a fit-out call after the edit, 3 before | hospital outlines are drawn late and equipment is bought under the hospital's name, not the building's |
| Ground-investigation call naming the building, Finland | 191 such calls in all of Hilma, 3 joined to a building | Finnish owners rarely tender ground investigation by building name (Norway's borehole register does this job) |
| Counting traces on a fixed day without a freshness rule | 38 buildings with a fit-out call after, 31 before | old finished buildings pollute the list |
| French permit file as a finder of hospital equipment calls | 200 hospital permits: 3 named fit-out calls in 4 years; buyer-level fit-out calls 406 after against 422 before | hospital groups buy through the lead hospital and central purchasing bodies; calls do not name the building |
| UK planning application naming MRI, CT or a modular unit, as a predictor of an OPEN device call | 111 big-device applications: 6 open calls after, 4 before, 14 award only, 91 nothing by name | these are bought by direct award or framework call-off |
| Wikipedia article creation | 1,223 named sites, 87 with an article created 2016 or later: article before the first works call at 12 of 24, before the first fit-out call at 4 of 11 | a coin flip: articles are about the institution and get written at any time |


## All ideas, one line each

Tested = a count or a two-ended case exists. Probed = the source was opened and found closed or unfit. "Sister lane" = another lane of this wave owns it, not repeated here.

| # | idea | public where | machine-readable | vs works call | vs fit-out | status | verdict |
|---|---|---|---|---|---|---|---|
| 1 | Permit-stage energy certificate, Finland | energiatodistusrekisteri.fi | yes, API and CSV | 52 after, 102 before | median +496 d | tested, 648 buildings | WORKS |
| 2 | Commissioning-stage energy certificate, Finland | same | yes | - | calls fall at 0.88 of the window before it | tested, 703 | marks the end of the window, not a warning |
| 3 | Building permit decision, Finland (Ryhti) | Ryhti open API | yes, 2.74 M records | works call a median 104 d before it | median +470 d, tightest clock (error 167 d) | tested as a clock | WORKS as a clock; publication date not proven |
| 4 | Building register documents, Estonia (ehr.ee): energy label notice, permit | open document API | yes | label notice before the works call in 122 of 148 | median 585 d (label), 481 d (permit) | tested, 407 buildings and 597 map buildings | WORKS |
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
| 15 | OpenStreetMap construction tag, first edit | OSM history API | yes | 37 of 177 before | 45 after against 16 before, median 353 d | tested, 1,490 Nordic sites; 153 sites in 14 more countries (21 against 10 project-named, hospitals 2 against 3) | WORKS for fit-out; abroad for universities only |
| 16 | OpenStreetMap opening_date tag | same | yes | - | typed a median 358 d ahead; right within 180 d at 53 of 108 | tested, 190 Nordic sites + 238 in the rest of Europe (median 494 d ahead; calls 4 before, 21 after the typed date) | WORKS as a "not before" date; slips |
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
| 29 | FAA obstruction filings (OE/AAA), building or crane | public yearly archive, no login | yes | not the target | median 417 d (281 to 774) | tested: 9 of 15 sites after, 1 before; control 6 of 29; coverage 5 of 60 | WORKS where it exists; low coverage |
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
| 49 | Building-start notice, Estonia | same register | yes | works call first at 179 of 206 | median 227 d, miss 108 d; 112 after against 24 before | tested, 283 notices | WORKS: tightest clock |
| 50 | Use-permit application and use permit, Estonia | same register | yes | - | 155 and 190 d after the first fit-out call | tested, 328 and 324 | too late: marks the end of the window |
| 51 | Official gazette of granted building permits, Sweden | poit.bolagsverket.se | no: bot check with CAPTCHA on every path | - | - | probed | closed to machines |
| 52 | Special architectural requirements and permits, Lithuania (Infostatyba) | open file | yes | 1 case, 552 and 136 d | 2 cases, 534 to 1,334 d | cases; 7 of 105 permit addresses in a TED fit-out call | cases only (needs the national tender register) |
| 53 | Construction case opened, Latvia (BIS) | open file, no permit date | yes | - | 1 case, 1,043 d | one case | one case |
| 54 | Lease notice of the veterans' health department naming the city, USA | SAM.gov | yes | - | median 537 d before the outfitting call | 38 of 60 facilities (looked backwards only) | promising; a tender, not a paper trail; not counted forwards |
| 55 | Crane or obstacle registers in Canada, UK, Australia, Germany | none public found | no | - | - | one search pass | not available |
| 56 | New entity with a public legal form, Norway (inter-municipal company, municipal enterprise, health trust) | data.brreg.no + Doffin, same organisation number | yes, no key | first works call median 454 d (9 bodies) | first supplies call median 643 d (17 bodies) | tested forwards, 50 entities | WORKS: 24 of 50, median 308 d |
| 57 | New company coded municipally owned, Norway | same | yes | median 1,547 d | median 1,695 d | tested forwards, 866 | PARTIAL: 11%; water and waste 9 of 21, real estate 16 of 294 |
| 58 | New state agency or municipally owned company, Estonia | e-Business Register dumps + national tender register open files | yes, bulk, no key | works call 8 to 49 d after in three cases; median 477 d | 500 to 620 d | tested forwards, 18 + 25 + 152 | WORKS: state agencies 14 of 18; municipal companies with a building word 7 of 12 |
| 59 | VAT entry of a new entity as a selector (Estonia, Finland, Norway) | same registers | yes | selector, not a date | - | tested: Estonia 6 of 8 against 1 of 17; Finland 4 of 13 (same sample); Norway 8% against 4% | PARTIAL: strong in Estonia, order in time not shown |
| 60 | New school record in the national education register, Finland | virkailija.opintopolku.fi organisation service, no key | yes | none: works calls a median 508 d earlier | 37 to 309 d in the good cases | tested forwards, 50 schools: 6 after, 7 before | PARTIAL: science, sports and workshop kit only |
| 61 | New sub-unit (school, care home) under a municipality, Norway | data.brreg.no sub-units | yes | none: 519 d earlier | 14 to 133 d | tested forwards, 105: 9 after, 7 before | PARTIAL, a coin flip |
| 62 | Peppol directory: new e-invoice receiver | directory.peppol.eu | yes | - | never before the entity registration (median 114 d after) | tested, 200 Norwegian buyers; Finland 5 of 157 listed | negative filter in Norway; DEAD in Finland |
| 63 | LEI (GLEIF) issued to a new public company | api.gleif.org | yes | - | - | tested: Finland 5 of 157, Norway 20 of 294 | DEAD: coverage too thin |
| 64 | Company incorporation to first notice, UK | Find a Tender bulk + Companies House pages | partly | - | - | looked backwards only: 116 buyers, median 1,226 d | cases only; forward count needs a free key |
| 65 | New state authority or joint municipal authority, Sweden | Statistics Sweden bulk file + TED | yes | - | - | tested, 17 entities: 9 buyers | thin: about 3 a year, none a building |
| 66 | Planned school unit, Sweden | api.skolverket.se school-unit register | yes, no creation date | - | - | probed: 92 planned units tonight | needs weekly snapshots |
| 67 | Map-edit changeset comments citing a planning paper or press release | OpenStreetMap changeset API | yes | same day as the edit | - | counted: 88 of 1,635 first edits cite a URL | not joined to tenders |
| 68 | Company register, Denmark (CVR) | cvrapi.dk, virk.dk | not without a free account | - | - | probed | closed under tonight's rules |
| 69 | Count of different traces per building as one dial | all sources above, Finland | yes | - | k-th trace to first fit-out call: median 332 d | tested, 819 buildings | WORKS: 11% at one trace, 30% at five; chance 1 to 6% |
| 70 | Two-key rule: a call from another trade + one physical sign | Hilma + permit, satellite or map edit | yes | - | 6 to 17 months | tested, 20 to 22 buildings per rule | WORKS, small counts: 40 to 45% |
| 71 | Project-management or supervision call naming the building | Hilma | yes | - | - | tested: 16 of 64 after, 0 before | WORKS: a tender read by another trade |
| 72 | Order of traces as a clock | same | yes | - | miss 176 d against 214 d for the permit alone | tested, 55 buildings | PARTIAL: a fifth better, not more |
| 73 | Tender-side recall: was a trace public 90+ days before the fit-out call? | Hilma + registers | yes | - | first trace a median 1,050 d ahead | tested, 183 calls | 67% with a trace (55 to 60% after hand-reading); registers alone 27% |
| 74 | Building permit and declared start in the national permit file, France (Sitadel), joined by company number | ministry statistics API, no key | yes | no: works call first at 322 of 489 | median 331 d after the public start (14 buildings) | tested forwards, 1,375 permits: 15 with a named fit-out call; hospitals 3 of 200; mirror 20 against 3 | exact join works, yield 1%; a clock and a free site list, not a finder |
| 75 | Planning application that names a device room, UK | council registers through the PlanIt API, no key | yes | works calls 19 after, 14 before | when a call follows: median 546 d | tested forwards, 306 applications: 21 open calls after, 17 before; big devices 6 against 4, award only 14 | PARTIAL: a dated list of device rooms; the purchase is mostly a direct award or framework call-off |
| 76 | Planning application that names a device room, Ireland | national planning layer (ArcGIS, on data.gov.ie) | yes | 1 case, 643 d | - | one case (Limerick), 6 sites checked by hand | one case |


## Where paid data would do better

Nothing paid was used. Three places where it would help: (1) company ownership (who owns a new real-estate company) is paid in Finland; it would turn "5 of 85" into a clean list of city-owned project companies. (2) The full list of new .fi domain names needs a request to the registry, and commercial zone-file feeds sell it; with it the domain trace could be counted, not guessed. (3) Commercial project databases sell permit and planning leads; the certificate and Ryhti feeds above give the Finnish part of that for free.

## Files

- Pairs: `hackathon/signals/proof/w3-construction-ground-pairs.csv`
- Pictures (1920x1080, dark): `/bulk2/runs/prompthack-viran/work/w3-construction-ground/pics/`: own_lane_scoreboard.png (all traces on one time axis), a8_tuning_curve.png, a8_tender_recall.png, a8_stack_ladder.png, a3_energy_certificate_clock.png, a3_certificate_timelines.png, a3_certificate_area_vs_fitout.png, a3_estonia_document_clocks.png, a3_estonia_health_cases.png, a3_estonia_building_first_funnel.png, a3_estonia_watchlist_backtest.png, a3_lithuania_latvia_cases.png, a3_france_mirror_and_funnel.png, a3_france_cases.png, a3_france_file_and_number.png, a7_planning_names_the_machine.png, a2_nadag_borehole_register_cases.png, a2_before_first_spade_scoreboard.png, a2_demolition_call_chain.png, own_trade_register_new_buyer.png, a5_norway_new_buyer.png, a5_estonia_fitout.png, a5_new_school_record.png, own_osm_mapper_clock.png, a6_fair_test_before_after.png, a6_mapper_clock_europe.png, a4_noise_permit_to_fitout.png, a4_noise_timeline_works_to_fitout.png, a1_obstacle_file_stockton.png, a1_faa_filings_va_fitout.png, a1_faa_measured_method.png, a1_faa_event_study.png, a1_faa_tulsa_trace.png, a1_faa_forward_list.png
- Scripts and raw data: `/bulk2/runs/prompthack-viran/work/w3-construction-ground/own/` (OpenStreetMap history, trade register, domains, Wikipedia), `a1/` (air: obstacle file, obstruction filings, crane notices, stormwater), `a2/` (underground, demolition), `a3/` (certificates, permits), `a4/` (street, noise), `a5/` (new public bodies in the Norwegian, Estonian, UK and Swedish registers; school records), `a6/` (map edits Europe-wide, forward opening calendar), `a7/` (UK and Irish planning applications naming a device room), `a8/` (the stack: one table of all traces for Finland, tender-side recall, today's list). Each has FINDINGS files and scripts.
