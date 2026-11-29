# The odds table: every signal by tender sector and country (lane w4-matrix)

Status: final build, 29 Nov 2026 00:55 UTC. 6,457 cells counted, 2,815 not finished when the run was stopped at 00:55 UTC on 29 Nov 2026, 28 failed.

The question for each cell: if this signal is seen, how often does a tender follow, how early, and how does that compare with the same buyers on a random day. Every row is one run of the lab bench (`lab/bench.py`, not changed, same thresholds) on a copy of the signal file cut to the sector or the country. The table for the site is `explorer/data/matrix.json`.

## The answer in short

- 1,514 signals have a complete list of events and are in the table. 6,457 cells have been counted (a cell = one signal in one sector or country, or all of them).
- Verdicts of the counted cells: 634 PROVEN, 4,073 PARTIAL, 1,196 DEAD, 554 too few (under 30 signals the bench could score).
- 301 signals are PROVEN over all sectors and countries.
- Hand check (lead's note of 22:15 UTC): 703 PROVEN cards of this lane were read, 13,734 hits in all. 353 cells that the bench calls PROVEN are shown as PARTIAL or DEAD: 108 from this lane's reading, 245 because the signal's own lane wrote a caveat. Details in the section on the hand check.
- Medical (CPV 33): 354 signals with 30 or more counted, 13 PROVEN. Highest rate, joined by organisation: Portugal: hospital entity listed in a recovery-plan heavy-equipment notice (replace and reinforce old scanners, linear accelerators, angiographs) -> its own tender for that device type (`w4-asset-age-pt-prr-heavy-equipment-list`), 82 of 112 followed by a tender (73.2%), 14.01 times a random day, median lead 170 days; 20 hits read by hand, 1 wrong, 0 a different purchase. Highest rate, joined by code: Czech Republic: a hospital's REACT-EU equipment project is on a public list with its registration number -> the hospital's call for tenders quoting that number (`w4-device-lists-cz-react-eu-health-regno`), 139 of 212 followed by a tender that quotes the code (65.6%), median lead 177 days; 20 hits read by hand, 0 wrong, 0 a different purchase.
- Laboratory (CPV 38): 345 signals with 30 or more counted, 17 PROVEN. Highest rate, joined by organisation: The buyer announces its plan: prior information notice, medical and laboratory (`ted-prior-notices-medical-lab`), 637 of 886 followed by a tender (71.9%), 1.56 times a random day, median lead 33 days; 20 hits read by hand, 0 wrong, 8 a different purchase. Highest rate, joined by code: Serbia: plan lines for medical and laboratory supplies (CPV 33, 38) (`rs-plan-lines-medlab`), 482 of 815 followed by a tender that quotes the code (59.1%), median lead 98 days; 20 hits read by hand, 0 wrong, 0 a different purchase.
- Construction and design (CPV 45, 71): 384 signals with 30 or more counted, 60 PROVEN. Highest rate, joined by organisation: Scotland: prior information and planned-procurement notices on Public Contracts Scotland, then the contract notice for the same object (construction only) (`w4-exhaust-mkt-sco-pcs-pin-construction`), 307 of 669 followed by a tender (45.9%), 7.18 times a random day, median lead 57 days; 20 hits read by hand, 1 wrong, 0 a different purchase. Highest rate, joined by code: Italy: school project on the ministry's funded ranking list -> works lot quoting the same project code (CUP), any procedure (`w4bs-it-school-ranking-works-anylot`), 3,218 of 3,777 followed by a tender that quotes the code (85.2%), median lead 229 days; 20 hits read by hand, 0 wrong, 0 a different purchase.
- IT (CPV 48, 72): 352 signals with 30 or more counted, 12 PROVEN. Highest rate, joined by organisation: Latvia: EIS procurement plan lines, matched by buyer + CPV + title words (not by the exact link) (`lv-plan-eis-line-loose`), 416 of 1,446 followed by a tender (28.8%), 3.18 times a random day, median lead 84 days; 20 hits read by hand, 0 wrong, 0 a different purchase. Highest rate, joined by code: UK: planned procurement notices (Find a Tender UK3), same procurement (`w4-exhaust-mkt-uk3-ocid`), 50 of 86 followed by a tender that quotes the code (58.1%), median lead 48.5 days; 20 hits read by hand, 0 wrong, 0 a different purchase.
- Transport (CPV 34, 60): 348 signals with 30 or more counted, 20 PROVEN. Highest rate, joined by organisation: TED prior notices with a planned date (same 8-digit CPV) (`w4-exhaust-pin-planned-date-all-cpv8`), 1,138 of 1,975 followed by a tender (57.6%), 3.43 times a random day, median lead 45 days; 20 hits read by hand, 1 wrong, 4 a different purchase. Highest rate, joined by code: Croatia: procurement plan lines with a public procedure (EOJN RH) (`hr-plan-lines`), 101 of 150 followed by a tender that quotes the code (67.3%), median lead 69 days; 20 hits read by hand, 0 wrong, 0 a different purchase.
- Energy (CPV 09, 65): 302 signals with 30 or more counted, 16 PROVEN. Highest rate, joined by organisation: TED next-notice field, all sectors and countries, 2021 to 2026 (stated date at most 26 months ahead) (`w4-exhaust-bt95-next-notice-all-horizon-to-26-months`), 1,156 of 2,100 followed by a tender (55.0%), 1.93 times a random day, median lead 359 days; 20 hits read by hand, 3 wrong, 1 a different purchase. Highest rate, joined by code: Serbia: procurement plan lines with a public procedure (Portal javnih nabavki), whole country, plan year 2026 (`rs-plan-lines-2026`), 2,598 of 4,318 followed by a tender that quotes the code (60.2%), median lead 33 days; 20 hits read by hand, 0 wrong, 0 a different purchase.
- Furniture (CPV 39): 297 signals with 30 or more counted, 16 PROVEN. Highest rate, joined by organisation: Norway: advisory notices on Doffin that are also sent to TED (comparison) (`w4-exhaust-portal-no-doffin-advisory-sent-to-ted`), 85 of 93 followed by a tender (91.4%), 1.63 times a random day, median lead 84 days; 20 hits read by hand, 0 wrong, 8 a different purchase. Highest rate, joined by code: Serbia: procurement plan lines with a public procedure (Portal javnih nabavki), whole country (`rs-plan-lines`), 1,239 of 1,841 followed by a tender that quotes the code (67.3%), median lead 67 days; 20 hits read by hand, 0 wrong, 0 a different purchase.
- Services: 312 signals with 30 or more counted, 27 PROVEN. Highest rate, joined by organisation: TED prior notices: planned date less than 60 days ahead (`w4-exhaust-pin-planned-date-under-two-months-ahead`), 4,284 of 5,963 followed by a tender (71.8%), 3.56 times a random day, median lead 34 days; 20 hits read by hand, 0 wrong, 3 a different purchase. Highest rate, joined by code: UK: preliminary market engagement notices (Find a Tender UK2), same procurement (`w4-exhaust-mkt-uk2-ocid`), 1,166 of 2,551 followed by a tender that quotes the code (45.7%), median lead 96 days; 20 hits read by hand, 0 wrong, 0 a different purchase.
- Other goods: 361 signals with 30 or more counted, 29 PROVEN. Highest rate, joined by organisation: Norway: advisory notices on Doffin that are also sent to TED (comparison) (`w4-exhaust-portal-no-doffin-advisory-sent-to-ted`), 331 of 406 followed by a tender (81.5%), 1.88 times a random day, median lead 73 days; 20 hits read by hand, 0 wrong, 9 a different purchase. Highest rate, joined by code: Serbia: plan lines for IT (CPV 48, 72, 30) (`rs-plan-lines-it`), 1,188 of 1,881 followed by a tender that quotes the code (63.2%), median lead 77 days; 20 hits read by hand, 0 wrong, 0 a different purchase.

## How to read a row

- **Signals counted**: signals the bench could score. They lie inside the period of the tender data, they have a link, and their whole waiting window has passed.
- **Followed by a tender**: signals after which a matching tender was published, at the bench's balanced setting. The rate has a 95% interval.
- **Same buyers, after the signal and on a random day**: the share of organisations with a matching tender in the window after the signal, and the share for the same organisations when the day is drawn at random. Same window, same tender filter.
- **Times better**: the first share divided by the second.
- **PROVEN**, for a signal joined to tenders by organisation: at least 30 signals, the lower end of the rate's interval at 10% or more, at least 1.5 times better than a random day and than matched organisations without the signal (lower end of each interval at 1.2 or more), median lead of 30 days or more, at most 10% of links not ahead of the tender, and the rate holds after the cut date. For a signal joined by an identifier (the tender quotes the code) the two times-better tests are replaced by one: at most 10% of the codes seen in tenders were already in a tender before the signal. The times-better figure is then shown for reference only. **DEAD**: the bench rules a useful lift out. **PARTIAL**: everything else.
- **The random-day share is a draw.** The bench draws the random days from the signal's id. A whole file run under its own id repeats the lab card: 20 of 20 such re-runs by this lane gave exactly the lab card's numbers. A sector or country cell is a copy with another id, so it gets another draw; the random-day share can then move by about one point, and a cell that sits right at 1.5 can change verdict between draws.
- **A star (\*) after a times-better figure**: the signal is joined by its code. A tender cannot quote a code before the code exists, so random days before the signal are empty for the tender that is counted; the figure shown compares the buyer's tenders of any kind and is not part of the verdict. Do not quote it as the strength of the signal. For these signals the rate, the lead and the share of codes already in a tender before the signal carry the verdict.
- **A verdict written as PARTIAL (bench: PROVEN; marked down)**: the bench says PROVEN, the hand check of the hits found that the card does not hold. The reason is in the section on the hand check and in `wave4/caveats/`.
- **Median lead**: days from the signal to the tender, over the signals that were followed by one.
- **Too few**: fewer than 30 signals could be scored. No rate is claimed for such a cell.
- **Sector** means the sector of the predicted tender, by CPV division: medical 33; laboratory 38; construction 45 and 71; IT 48 and 72; transport 34 and 60; energy 09 and 65; furniture 39; services 50, 51, 55, 63, 64, 66, 70, 73, 75, 76, 77, 79, 80, 85, 90, 92, 98; other goods 03, 14 to 19, 22, 24, 30, 31, 32, 35, 37, 41 to 44.
- **How a sector cell is cut.** The rule's own tender filter is narrowed to the CPV codes of the sector. If the rule already names CPV codes, only the overlap is kept; with no overlap the cell does not apply. If the signals carry their own CPV code and the rule ties the tender to it, only the signals of that sector are kept. For signals joined by an identifier and without a CPV code, the tender list itself is cut to the sector, so a hit is a tender of that sector that quotes the code.
- **How a country cell is cut.** Only the signals of that country are kept and the rule's scope is set to that country. For each signal the 12 countries with the most signals are run.
- **The all-sectors, all-countries row** is the lab's own card when the lab has one for the same file. Otherwise this lane ran the bench on the whole file.

## Sector by sector: the cells that are PROVEN

### Medical (CPV 33)

378 signals counted: 13 PROVEN, 250 PARTIAL, 91 DEAD, 24 too few.

| Signal | Signals counted | Followed by a tender | Rate (95% interval) | Same buyers: after the signal | on a random day | Times better (interval) | Median lead | Verdict |
|---|---|---|---|---|---|---|---|---|
| Portugal: hospital entity listed in a recovery-plan heavy-equipment notice (replace and reinforce old scanners, linear accelerators, angiographs) -> its own tender for that device type (`w4-asset-age-pt-prr-heavy-equipment-list`) | 112 | 82 | 73.2% (64.3 to 80.5) | 73.2% | 4.8% | 14.01 (6.33 to 30.99) | 170 days | PROVEN |
| Norway: Doffin planning notices for medical and laboratory purchases, matched to a later competition notice by buyer and three title words (`no-doffin-planning-notice-medical-lab-title-three-words`) | 667 | 141 | 21.1% (18.2 to 24.4) | 21.0% | 1.9% | 10.86 (6.21 to 18.99) | 132 days | PROVEN |
| Scotland: prior information and planned-procurement notices on Public Contracts Scotland, then the contract notice for the same object (medical and lab only) (`w4-exhaust-mkt-sco-pcs-pin-medical`) | 120 | 44 | 36.7% (28.6 to 45.6) | 36.7% | 3.7% | 9.04 (3.69 to 22.14) | 127 days | PROVEN |
| Norway: Doffin planning notices for medical and laboratory purchases, matched to a later competition notice by buyer and three object words of the title (`no-doffin-planning-notice-medical-lab-title-three-object-words`) | 443 | 196 | 44.2% (39.7 to 48.9) | 44.2% | 5.1% | 8.51 (5.65 to 12.84) | 106.5 days | PROVEN |
| Poland: hospital on a Ministry of Health list of grants for a named device (linear accelerator, PET scanner, HDR brachytherapy unit, mammography unit, radiotherapy planning system; National Oncology Strategy) -> its own tender for that device (`w4-asset-age-pl-nso-replacement-list`) | 157 | 104 | 66.2% (58.5 to 73.2) | 66.2% | 29.2% | 2.26 (1.73 to 2.94) | 69.5 days | PROVEN |
| Czech Republic: a hospital's REACT-EU equipment project is on a public list with its registration number -> the hospital's call for tenders quoting that number (`w4-device-lists-cz-react-eu-health-regno`) | 212 | 139 | 65.6% (58.9 to 71.6) | 95.2% | 85.2% | 1.12 (1.05 to 1.19) * | 177 days | PROVEN |
| Serbia: procurement plan lines with a public procedure (Portal javnih nabavki), whole country, plan year 2026 (`rs-plan-lines-2026`) | 4,233 | 1,932 | 45.6% (44.1 to 47.1) | 86.0% | 77.8% | 1.11 (1.08 to 1.13) * | 37 days | PROVEN |
| Czech Republic: a hospital's REACT-EU application in the two large-equipment calls (99: oncology, cardiology and other vulnerable patients; 100: laboratories and infectious-disease units) is on the list of registered applications -> the hospital's call for tenders quoting that number (`w4-device-lists-cz-react-eu-health-c99-c100-regno`) | 55 | 40 | 72.7% (59.8 to 82.7) | 100.0% | 95.2% | 1.05 (0.98 to 1.12) * | 270.5 days | PROVEN |
| Poland: medical and laboratory supply lines of the FIRST version of each yearly procurement plan (BZP) (`pl-plan-first-lines-medlab`) | 4,176 | 1,565 | 37.5% (36.0 to 39.0) | 96.0% | 95.1% | 1.01 (1.00 to 1.02) * | 87 days | PROVEN |
| UK: pipeline notices, all sectors (Find a Tender UK1) (`uk-pipeline-notices-all`) | 246 | 37 | 15.0% (11.1 to 20.0) |  |  | not measurable | 209 days | PROVEN |
| UK: pipeline notices for medical and lab contracts (Find a Tender UK1) (`uk-pipeline-notices-medlab`) | 246 | 37 | 15.0% (11.1 to 20.0) |  |  | not measurable | 209 days | PROVEN |
| UK: preliminary market engagement notices (Find a Tender UK2), same procurement (`w4-exhaust-mkt-uk2-ocid`) | 239 | 98 | 41.0% (35.0 to 47.3) |  |  | not measurable | 132 days | PROVEN |
| UK: preliminary market engagement notices (Find a Tender UK2), same procurement (only notices that state a value) (`w4-exhaust-mkt-uk2-ocid-with-value`) | 201 | 95 | 47.3% (40.5 to 54.1) |  |  | not measurable | 132 days | PROVEN |

PARTIAL here with at least 1.5 times the random day (largest first): `cancelled-tenders-same-object` 3,646 of 11,136, 1.94 times, lead 28 days; `cancelled-tenders-same-object-whole-title` 2,261 of 11,136, 2.72 times, lead 27 days; `w4cd-ted-medical-lab-east-south` 2,122 of 4,967, 2.09 times, lead 22.5 days; `w4-exhaust-bt95-stated-month-or-quarter-same-object` 967 of 2,244, 1.55 times, lead 383 days; `w4cd-pl-bzp-cancel` 455 of 1,041, 2.05 times, lead 13 days; `w4-exhaust-portal-no-doffin-advisory-sent-to-ted-same-object` 390 of 3,374, 3.63 times, lead 113 days; `w4cd-ted-no-bids` 363 of 925, 1.75 times, lead 27 days; `w4s-excl-ema-active-buyers-new` 208 of 1,755, 3.33 times, lead 299.5 days.

### Laboratory (CPV 38)

361 signals counted: 17 PROVEN, 236 PARTIAL, 92 DEAD, 16 too few.

| Signal | Signals counted | Followed by a tender | Rate (95% interval) | Same buyers: after the signal | on a random day | Times better (interval) | Median lead | Verdict |
|---|---|---|---|---|---|---|---|---|
| Scotland: prior information and planned-procurement notices on Public Contracts Scotland, then the contract notice for the same object (medical and lab only) (`w4-exhaust-mkt-sco-pcs-pin-medical`) | 120 | 21 | 17.5% (11.7 to 25.3) | 17.5% | 0.6% | 17.20 (2.88 to 102.57) | 83 days | PROVEN |
| TED prior notices: planned date at least 60 days ahead (same title start) (`w4-exhaust-pin-planned-date-two-months-or-more-ahead-same-object`) | 223 | 47 | 21.1% (16.2 to 26.9) | 21.1% | 2.6% | 7.43 (3.32 to 16.63) | 121 days | PROVEN |
| Lithuania: 2023-2024 plan lines, medical and laboratory (CPV 33, 38) (`lt-plan-cvpis-line-medlab`) | 781 | 226 | 28.9% (25.9 to 32.2) | 28.9% | 5.2% | 5.45 (3.98 to 7.48) | 37 days | PROVEN |
| Lithuania: every 2023 and 2024 plan line (international and simplified purchases) (`lt-plan-cvpis-line`) | 781 | 226 | 28.9% (25.9 to 32.2) | 28.9% | 5.5% | 5.22 (3.83 to 7.12) | 37 days | PROVEN |
| Spain: Carlos III Health Institute equipment and infrastructure file numbers (IFEQ, IFCS) (`codes-es-isciii-equipment`) | 126 | 20 | 15.9% (10.5 to 23.2) | 66.7% | 23.9% | 2.70 (1.50 to 4.85) * | 304 days | PROVEN |
| Croatia: plan lines for medical and laboratory supplies (CPV 33, 38) (`hr-plan-lines-medlab`) | 35 | 19 | 54.3% (38.2 to 69.5) | 75.0% | 35.9% | 2.04 (1.20 to 3.45) * | 88 days | PROVEN |
| Croatia: procurement plan lines with a public procedure (EOJN RH) (`hr-plan-lines`) | 35 | 19 | 54.3% (38.2 to 69.5) | 74.2% | 39.7% | 1.84 (1.14 to 2.94) * | 88 days | PROVEN |
| The buyer announces its plan: prior information notice, medical and laboratory (`ted-prior-notices-medical-lab`) | 886 | 637 | 71.9% (68.8 to 74.8) | 71.9% | 46.2% | 1.56 (1.43 to 1.69) | 33 days | PROVEN |
| Serbia: procurement plan lines with a public procedure (Portal javnih nabavki), whole country, plan year 2026 (`rs-plan-lines-2026`) | 616 | 237 | 38.5% (34.7 to 42.4) | 73.7% | 56.3% | 1.31 (1.20 to 1.42) * | 87 days | PROVEN |
| Italy: research ministry recovery-plan project codes (IR, ITEC, PE, PNC) (`codes-it-mur-pnrr`) | 76 | 25 | 32.9% (23.4 to 44.1) | 88.6% | 68.8% | 1.28 (1.02 to 1.61) * | 370 days | PROVEN |
| Scotland: prior information and planned-procurement notices on Public Contracts Scotland, then the contract notice with the same procurement identifier (`w4-exhaust-mkt-sco-pcs-pin-ocid`) | 42 | 14 | 33.3% (21.0 to 48.4) | 81.0% | 64.6% | 1.25 (0.96 to 1.63) * | 91.5 days | PROVEN |
| Serbia: plan lines for medical and laboratory supplies (CPV 33, 38) (`rs-plan-lines-medlab`) | 815 | 482 | 59.1% (55.7 to 62.5) | 92.4% | 75.1% | 1.23 (1.11 to 1.37) * | 98 days | PROVEN |
| Serbia: procurement plan lines with a public procedure (Portal javnih nabavki), whole country (`rs-plan-lines`) | 815 | 482 | 59.1% (55.7 to 62.5) | 92.5% | 77.5% | 1.19 (1.08 to 1.32) * | 98 days | PROVEN |
| Spain: research agency equipment grants (EQC code), lists of 2021, 2024 and 2025, tender on the Spanish platform or TED (`w4f-es-eqc-grants-all`) | 532 | 231 | 43.4% (39.3 to 47.7) | 93.2% | 82.2% | 1.13 (1.08 to 1.19) * | 315 days | PROVEN |
| Czech Republic: a hospital's REACT-EU equipment project is on a public list with its registration number -> the hospital's call for tenders quoting that number (`w4-device-lists-cz-react-eu-health-regno`) | 212 | 54 | 25.5% (20.1 to 31.7) | 70.2% | 64.6% | 1.09 (0.95 to 1.24) * | 232.5 days | PROVEN |
| Czech Republic: a hospital's REACT-EU application is on the programme's list of registered applications (calls 99, 100, 102) with its registration number -> the hospital's call for tenders quoting that number (`w4-device-lists-cz-react-eu-health-reglist-regno`) | 100 | 28 | 28.0% (20.1 to 37.5) | 72.9% | 69.7% | 1.05 (0.87 to 1.25) * | 249 days | PROVEN |
| Italy: purchase programme lines (CUI) for medical and lab equipment (`it-cui-programme-lines`) | 328 | 111 | 33.8% (28.9 to 39.1) | 85.2% | 84.6% | 1.01 (0.94 to 1.08) * | 115 days | PROVEN |

PARTIAL here with at least 1.5 times the random day (largest first): `winners-curse-no-winner` 978 of 3,747, 4.34 times, lead 18 days; `cancelled-tenders-same-object` 768 of 2,231, 5.24 times, lead 23.5 days; `cancelled-tenders-same-object-whole-title` 629 of 2,231, 9.16 times, lead 23 days; `w4cd-pl-bzp-cancel` 188 of 433, 4.53 times, lead 14 days; `w4-exhaust-mkt-es-placsp-consult-same-object` 132 of 1,833, 5.70 times, lead 149 days; `cancelled-tenders` 122 of 167, 1.56 times, lead 19 days; `w4cd-ted-long-lead-countries` 87 of 180, 5.03 times, lead 39 days; `w4cd-ted-no-bids-long-lead` 63 of 175, 2.76 times, lead 21 days.

### Construction and design (CPV 45, 71)

415 signals counted: 60 PROVEN, 262 PARTIAL, 62 DEAD, 31 too few.

| Signal | Signals counted | Followed by a tender | Rate (95% interval) | Same buyers: after the signal | on a random day | Times better (interval) | Median lead | Verdict |
|---|---|---|---|---|---|---|---|---|
| Spain: state water body puts a construction project on public display (BOE) (`w4pi-es-boe-statewater-display`) | 252 | 105 | 41.7% (35.8 to 47.8) | 41.7% | 1.5% | 24.57 (9.51 to 63.47) | 205 days | PROVEN |
| Catalonia: water agency project put on public display in the official gazette (`w4pi-cat-dogc-water-display`) | 100 | 33 | 33.0% (24.6 to 42.7) | 33.0% | 1.4% | 17.81 (4.21 to 75.38) | 406 days | PROVEN |
| Portugal: design review contract for a named project, then the tender (Portal BASE) (`w4-precursors-ptes-review`) | 1,237 | 377 | 30.5% (28.0 to 33.1) | 30.5% | 2.8% | 10.76 (7.68 to 15.07) | 202 days | PROVEN |
| Finland: a planned-procurement entry on Hilma, then the buyer's call for the same object (`w4f-fi-hilma-plan-entries-same-object`) | 95 | 17 | 17.9% (11.5 to 26.8) | 17.9% | 1.4% | 9.38 (2.13 to 41.35) | 42 days | PROVEN |
| Spain: rail project put on public display for land occupation in the official gazette (named project) (`w4pi-es-boe-rail-land-display`) | 437 | 115 | 26.3% (22.4 to 30.6) | 25.6% | 2.8% | 8.67 (4.70 to 16.01) | 253 days | PROVEN |
| Sweden: Trafikverket procurement schedule, services (mostly design and engineering consultancy) marked decided (`se-plan-trafikverket-schedule-services-firm`) | 314 | 107 | 34.1% (29.0 to 39.5) | 34.1% | 4.6% | 7.22 (4.30 to 12.13) | 62 days | PROVEN |
| Scotland: prior information and planned-procurement notices on Public Contracts Scotland, then the contract notice for the same object (construction only) (`w4-exhaust-mkt-sco-pcs-pin-construction`) | 669 | 307 | 45.9% (42.1 to 49.7) | 45.9% | 6.3% | 7.18 (5.31 to 9.70) | 57 days | PROVEN |
| World Bank procurement plans: new works lines, Request for Bids, Open - International (`w4df-wbplan-works-rfb-int`) | 476 | 224 | 47.1% (42.6 to 51.5) | 82.3% | 11.8% | 6.89 (5.37 to 8.84) * | 90 days | PROVEN |
| Scotland: prior information and planned-procurement notices on Public Contracts Scotland, then the contract notice for the same object (`w4-exhaust-mkt-sco-pcs-pin`) | 2,766 | 429 | 15.5% (14.2 to 16.9) | 15.5% | 2.8% | 5.62 (4.43 to 7.13) | 71 days | PROVEN |
| Scotland: prior information and planned-procurement notices on Public Contracts Scotland, then the contract notice for the same object (notices that name no market engagement) (`w4-exhaust-mkt-sco-pcs-pin-no-words`) | 2,294 | 373 | 16.3% (14.8 to 17.8) | 16.3% | 2.9% | 5.57 (4.33 to 7.18) | 62 days | PROVEN |
| Sweden: Trafikverket procurement schedule, works contracts marked decided, 50 million SEK or more (`se-plan-trafikverket-schedule-works-firm`) | 225 | 93 | 41.3% (35.1 to 47.9) | 41.3% | 7.4% | 5.45 (3.37 to 8.82) | 154 days | PROVEN |
| Denmark: market-dialogue and hearing notices on udbud.dk, then the call for the same object (construction only) (`w4-exhaust-mkt-dk-udbud-dialogue-construction`) | 58 | 25 | 43.1% (31.2 to 55.9) | 44.4% | 7.4% | 5.44 (2.14 to 13.84) | 110 days | PROVEN |
| Sweden: Trafikverket procurement schedule, lines marked decided and big enough for TED (`se-plan-trafikverket-schedule-firm`) | 579 | 202 | 34.9% (31.1 to 38.9) | 34.9% | 6.4% | 5.37 (3.87 to 7.46) | 116.5 days | PROVEN |
| Finland: a call for temporary premises for a named school or public building, then the main works call (`w4sa-fi-temp-premises-then-works`) | 76 | 27 | 35.5% (25.7 to 46.7) | 34.4% | 6.4% | 4.87 (1.86 to 12.73) | 170 days | PROVEN |
| Norway: Statens vegvesen list of contracts to be advertised in the year (January press release) (`no-plan-vegvesen-contract-list`) | 37 | 16 | 43.2% (28.7 to 59.1) | 43.2% | 8.0% | 4.79 (1.64 to 13.96) | 148 days | PROVEN |
| Lithuania: 2023-2024 plan lines planned as an international (EU-threshold) procedure (`lt-plan-cvpis-line-intl`) | 4,612 | 755 | 16.4% (15.3 to 17.5) | 16.4% | 3.4% | 4.74 (4.02 to 5.60) | 49 days | PROVEN |
| EBRD: general procurement notice -> first works or goods tender for the same project number (`w4df-ebrd-gpn-works-goods`) | 372 | 137 | 36.8% (32.1 to 41.8) | 83.6% | 17.6% | 4.73 (3.76 to 5.95) * | 56 days | PROVEN |
| Norway: advisory notices on Doffin not sent to TED, same object (construction) (`w4-exhaust-portal-no-doffin-national-advisory-same-object-construction`) | 185 | 45 | 24.3% (18.7 to 31.0) | 24.3% | 5.7% | 4.12 (2.20 to 7.69) | 72 days | PROVEN |
| Norway: Doffin notices of a cancelled competition or no contract concluded, matched to a new competition notice by buyer and three title words (`no-doffin-cancelled-competition-relaunch-title-three-words`) | 1,344 | 226 | 16.8% (14.9 to 18.9) | 16.9% | 4.1% | 4.11 (3.10 to 5.47) | 34 days | PROVEN |
| Portugal: environmental impact public consultation opened for a public body's project (`w4pi-pt-aia-consultation`) | 89 | 22 | 24.7% (16.9 to 34.6) | 24.7% | 6.5% | 3.59 (1.56 to 8.27) | 338.5 days | PROVEN |
| Portugal: favourable environmental impact statement (DIA) for a public body's project (`w4pi-pt-aia-dia`) | 79 | 25 | 31.6% (22.4 to 42.5) | 31.6% | 8.4% | 3.56 (1.65 to 7.67) | 239 days | PROVEN |
| Latvia: EIS procurement plan lines for construction works (CPV 45), matched by buyer + CPV + title words (`lv-plan-eis-line-loose-construction`) | 4,436 | 1,879 | 42.4% (40.9 to 43.8) | 42.3% | 12.9% | 3.29 (3.02 to 3.57) | 48 days | PROVEN |
| Finland (Hilma): same rule without the first-appearance filter (`w4-precursors-fi-hilma-design-works-allnames`) | 955 | 239 | 25.0% (22.4 to 27.9) | 25.0% | 9.0% | 2.77 (2.20 to 3.48) | 326 days | PROVEN |
| Italy: project code (CUP) registered for a works project of EUR 2.16m to 5.404m (design-services tender expected) (`it-cup-works-design`) | 5,762 | 771 | 13.4% (12.5 to 14.3) | 57.1% | 22.1% | 2.58 (2.44 to 2.74) * | 231 days | PROVEN |
| Finland: Yle reports a named school or daycare damaged, closing or moving to temporary premises (`w4sa-fi-yle-school-unusable`) | 147 | 47 | 32.0% (25.0 to 39.9) | 32.0% | 12.3% | 2.55 (1.57 to 4.13) | 125 days | PROVEN |
| Sweden: Trafikverket procurement schedule, works contracts of 50 million SEK or more, any status (`se-plan-trafikverket-schedule-works-big`) | 621 | 128 | 20.6% (17.6 to 24.0) | 20.6% | 8.3% | 2.47 (1.83 to 3.34) | 167 days | PROVEN |
| Finland: Yle first reports indoor-air, mould or moisture damage in a named school or daycare (`w4sa-fi-yle-indoor-air-damage-schools`) | 82 | 25 | 30.5% (21.6 to 41.1) | 30.5% | 12.2% | 2.43 (1.27 to 4.65) | 141 days | PROVEN |
| Italy: project code (CUP) registered for a works project of EUR 5,404,000 or more (`it-cup-works-large`) | 2,901 | 513 | 17.7% (16.3 to 19.1) | 68.5% | 28.7% | 2.39 (2.24 to 2.54) * | 203 days | PROVEN |
| Finland: Yle reports a named public building damaged, closing or moving to temporary premises (`w4sa-fi-yle-building-unusable`) | 249 | 57 | 22.9% (18.1 to 28.5) | 22.9% | 10.0% | 2.26 (1.47 to 3.49) | 126 days | PROVEN |
| ADB: the project administration manual lists works packages planned ahead, then the first works invitation under the project (`w4df-adb-pam-works-project-call`) | 34 | 11 | 32.4% (19.1 to 49.2) | 78.3% | 45.3% | 1.69 (1.04 to 2.76) * | 249 days | PROVEN |
| Serbia: plan lines for construction works (CPV 45) (`rs-plan-lines-construction`) | 5,157 | 3,170 | 61.5% (60.1 to 62.8) | 92.7% | 68.5% | 1.35 (1.31 to 1.41) * | 38 days | PROVEN |
| Serbia: plan lines for construction works (CPV 45), plan year 2026 (`rs-plan-lines-2026-construction`) | 3,387 | 1,618 | 47.8% (46.1 to 49.5) | 74.0% | 59.9% | 1.24 (1.19 to 1.28) * | 42 days | PROVEN |
| Croatia: plan lines for construction works (CPV 45) (`hr-plan-lines-construction`) | 627 | 276 | 44.0% (40.2 to 47.9) | 83.8% | 68.2% | 1.23 (1.15 to 1.31) * | 52 days | PROVEN |
| Scotland: prior information and planned-procurement notices on Public Contracts Scotland, then the contract notice with the same procurement identifier (`w4-exhaust-mkt-sco-pcs-pin-ocid`) | 679 | 163 | 24.0% (20.9 to 27.4) | 87.9% | 78.2% | 1.12 (1.07 to 1.18) * | 52 days | PROVEN |
| Italy: works programme lines planned for the first year and not yet tendered, programme year 2025 (second year of data) (`it-plan-works-lines-2025-not-yet-tendered`) | 36,301 | 5,916 | 16.3% (15.9 to 16.7) | 87.8% | 82.2% | 1.07 (1.06 to 1.08) * | 157 days | PROVEN |
| Italy: school project on the ministry's funded ranking list -> works lot quoting the same project code (CUP) (`w4bs-it-school-ranking-works`) | 3,777 | 2,631 | 69.7% (68.2 to 71.1) | 96.5% | 90.8% | 1.06 (1.05 to 1.08) * | 223 days | PROVEN |
| Italy: design lot for roads, water, land safety, parks or cemeteries -> works lot quoting the same project code (CUP) (`w4bs-it-design-lot-works-infrastructure`) | 30,026 | 8,878 | 29.6% (29.0 to 30.1) | 88.6% | 85.6% | 1.04 (1.03 to 1.04) * | 238 days | PROVEN |
| Poland: works lines public at least 30 days before their planned start (cautious rule, construction) (`pl-plan-early-lines-construction`) | 16,280 | 5,454 | 33.5% (32.8 to 34.2) | 95.2% | 92.2% | 1.03 (1.03 to 1.04) * | 135 days | PROVEN |
| Italy: design lot for a public building -> works lot quoting the same project code (CUP) (`w4bs-it-design-lot-works-buildings`) | 28,538 | 9,796 | 34.3% (33.8 to 34.9) | 90.7% | 88.4% | 1.03 (1.02 to 1.03) * | 177 days | PROVEN |
| Italy: design lot for a school, nursery, canteen or gym -> works lot quoting the same project code (CUP) (`w4bs-it-design-lot-works-schools`) | 19,232 | 7,105 | 36.9% (36.3 to 37.6) | 91.5% | 89.2% | 1.03 (1.02 to 1.03) * | 152 days | PROVEN |

20 more PROVEN cells are in matrix.json.

PARTIAL here with at least 1.5 times the random day (largest first): `w4cd-pl-bzp-cancel` 7,149 of 12,592, 2.95 times, lead 11 days; `winners-curse-no-winner` 5,705 of 22,263, 4.39 times, lead 17 days; `cancelled-tenders-same-object` 5,504 of 19,290, 3.93 times, lead 23 days; `w4cd-pl-bzp-cancel-overbudget` 4,106 of 6,920, 2.95 times, lead 10 days; `w4df-wbplan-works-rfb-all` 2,525 of 5,992, 5.62 times, lead 24 days; `w4cd-czsk-cz-cancel-relaunch` 1,607 of 8,500, 2.94 times, lead 15 days; `w4df-wbplan-works-rfb` 1,399 of 3,744, 5.32 times, lead 33 days; `ted-prior-notices` 1,100 of 1,359, 1.55 times, lead 30 days.

### IT (CPV 48, 72)

370 signals counted: 12 PROVEN, 259 PARTIAL, 81 DEAD, 18 too few.

| Signal | Signals counted | Followed by a tender | Rate (95% interval) | Same buyers: after the signal | on a random day | Times better (interval) | Median lead | Verdict |
|---|---|---|---|---|---|---|---|---|
| Finland: a planned-procurement entry on Hilma, then the buyer's call for the same object (`w4f-fi-hilma-plan-entries-same-object`) | 159 | 28 | 17.6% (12.5 to 24.3) | 17.6% | 0.9% | 15.28 (3.53 to 66.15) | 132 days | PROVEN |
| Norway: advisory notices on Doffin not sent to TED, same object (it) (`w4-exhaust-portal-no-doffin-national-advisory-same-object-it`) | 280 | 65 | 23.2% (18.6 to 28.5) | 23.2% | 2.3% | 9.35 (4.37 to 20.01) | 87 days | PROVEN |
| Scotland: prior information and planned-procurement notices on Public Contracts Scotland, then the contract notice for the same object (it only) (`w4-exhaust-mkt-sco-pcs-pin-it`) | 267 | 58 | 21.7% (17.2 to 27.1) | 21.7% | 2.4% | 8.61 (3.96 to 18.71) | 117 days | PROVEN |
| Latvia: EIS procurement plan lines for IT (CPV 48, 72 and 30), matched by buyer + CPV + title words (`lv-plan-eis-line-loose-it`) | 1,446 | 416 | 28.8% (26.5 to 31.2) | 28.8% | 8.8% | 3.26 (2.71 to 3.92) | 84 days | PROVEN |
| Latvia: EIS procurement plan lines, matched by buyer + CPV + title words (not by the exact link) (`lv-plan-eis-line-loose`) | 1,446 | 416 | 28.8% (26.5 to 31.2) | 28.8% | 9.0% | 3.18 (2.65 to 3.82) | 84 days | PROVEN |
| Croatia: procurement plan lines with a public procedure (EOJN RH) (`hr-plan-lines`) | 126 | 61 | 48.4% (39.9 to 57.1) | 81.5% | 65.0% | 1.25 (1.07 to 1.47) * | 106 days | PROVEN |
| TED prior notice that a later call formally names (`w4-funnel-pin-named-by-call`) | 3,045 | 767 | 25.2% (23.7 to 26.8) | 91.5% | 78.9% | 1.16 (1.14 to 1.18) * | 70 days | PROVEN |
| Latvia: EIS procurement plan lines (seen before any tender is linked) (`lv-plan-eis-line`) | 1,448 | 256 | 17.7% (15.8 to 19.7) | 93.2% | 85.6% | 1.09 (1.06 to 1.12) * | 93.5 days | PROVEN |
| Latvia: EIS procurement plan lines, IT (CPV 30, 48, 72) (`lv-plan-eis-line-it`) | 1,448 | 256 | 17.7% (15.8 to 19.7) | 93.2% | 85.1% | 1.09 (1.07 to 1.12) * | 93.5 days | PROVEN |
| UK: preliminary market engagement notices (Find a Tender UK2), same procurement (`w4-exhaust-mkt-uk2-ocid`) | 717 | 174 | 24.3% (21.3 to 27.5) |  |  | not measurable | 108 days | PROVEN |
| UK: planned procurement notices (Find a Tender UK3), same procurement (`w4-exhaust-mkt-uk3-ocid`) | 86 | 50 | 58.1% (47.6 to 68.0) |  |  | not measurable | 48.5 days | PROVEN |
| UK: planned procurement notices (Find a Tender UK3), same procurement (it only) (`w4-exhaust-mkt-uk3-ocid-it`) | 86 | 50 | 58.1% (47.6 to 68.0) |  |  | not measurable | 48.5 days | PROVEN |

PARTIAL here with at least 1.5 times the random day (largest first): `w4-exhaust-pin-planned-date-all` 2,174 of 3,502, 1.79 times, lead 54 days; `w4-exhaust-pin-planned-date-pin-only` 1,653 of 2,762, 1.86 times, lead 57 days; `winners-curse-no-winner` 1,642 of 7,104, 6.50 times, lead 18 days; `cancelled-tenders-same-object` 1,577 of 6,144, 5.58 times, lead 22 days; `cancelled-tenders-same-object-whole-title` 1,295 of 6,144, 9.04 times, lead 21 days; `w4-exhaust-pin-planned-date-under-two-months-ahead` 1,176 of 1,875, 2.28 times, lead 36 days; `w4cd-pl-bzp-cancel` 505 of 945, 4.50 times, lead 14 days; `contract-end-same-object` 441 of 2,533, 1.51 times, lead 248 days.

### Transport (CPV 34, 60)

372 signals counted: 20 PROVEN, 247 PARTIAL, 81 DEAD, 24 too few.

| Signal | Signals counted | Followed by a tender | Rate (95% interval) | Same buyers: after the signal | on a random day | Times better (interval) | Median lead | Verdict |
|---|---|---|---|---|---|---|---|---|
| TED prior notices with a planned date (same title start) (`w4-exhaust-pin-planned-date-all-same-object`) | 1,952 | 750 | 38.4% (36.3 to 40.6) | 38.4% | 4.0% | 9.64 (7.70 to 12.07) | 36 days | PROVEN |
| Scotland: prior information and planned-procurement notices on Public Contracts Scotland, then the contract notice for the same object (transport only) (`w4-exhaust-mkt-sco-pcs-pin-transport`) | 105 | 52 | 49.5% (40.2 to 58.9) | 49.5% | 5.0% | 9.20 (4.05 to 20.92) | 83.5 days | PROVEN |
| Finland: a prior notice or market consultation on Hilma, then the buyer's call for the same object (`w4f-fi-hilma-prior-notices-same-object`) | 577 | 262 | 45.4% (41.4 to 49.5) | 45.4% | 6.5% | 6.86 (4.99 to 9.44) | 71.5 days | PROVEN |
| Norway: advisory notices on Doffin not sent to TED, same object (transport) (`w4-exhaust-portal-no-doffin-national-advisory-same-object-transport`) | 52 | 14 | 26.9% (16.8 to 40.2) | 26.9% | 5.1% | 4.58 (1.44 to 14.53) | 74 days | PROVEN |
| Denmark: market-dialogue and hearing notices on udbud.dk, then the call for the same object (transport only) (`w4-exhaust-mkt-dk-udbud-dialogue-transport`) | 54 | 26 | 48.1% (35.4 to 61.2) | 48.0% | 11.2% | 4.02 (1.81 to 8.92) | 113 days | PROVEN |
| TED prior notices with a planned date (same 8-digit CPV) (`w4-exhaust-pin-planned-date-all-cpv8`) | 1,975 | 1,138 | 57.6% (55.4 to 59.8) | 57.6% | 16.8% | 3.43 (3.09 to 3.81) | 45 days | PROVEN |
| TED next-notice field, all sectors and countries, 2021 to 2026 (same title start) (`w4-exhaust-bt95-next-notice-all-same-object`) | 1,802 | 375 | 20.8% (19.0 to 22.8) | 20.8% | 8.9% | 2.33 (1.96 to 2.76) | 609 days | PROVEN |
| Netherlands: market consultations on TenderNed (national notices, 2021 to 2026) (same five CPV digits) (`w4-exhaust-mkt-nl-tenderned-consult-cpv5`) | 191 | 78 | 40.8% (34.1 to 47.9) | 40.8% | 18.1% | 2.24 (1.59 to 3.16) | 153 days | PROVEN |
| UK: the tender-notice date stated in a planned procurement notice (UK3), kept or not (`w4-exhaust-mkt-uk3-planned-date`) | 45 | 29 | 64.4% (49.8 to 76.8) | 77.8% | 40.8% | 1.88 (1.29 to 2.75) * | 42 days | PROVEN |
| Contract end date as a date: the same object, close to the stated end (stricter: first 80 characters of the title must match) (`contract-end-same-object-timing-whole-title`) | 5,604 | 657 | 11.7% (10.9 to 12.6) | 11.7% | 6.5% | 1.80 (1.59 to 2.03) | 272 days | PROVEN |
| Croatia: procurement plan lines with a public procedure (EOJN RH) (`hr-plan-lines`) | 150 | 101 | 67.3% (59.5 to 74.3) | 77.0% | 44.5% | 1.72 (1.40 to 2.12) * | 69 days | PROVEN |
| TED market consultation, then a call under the same buyer reference number (`w4-funnel-consultation-same-reference-call`) | 52 | 14 | 26.9% (16.8 to 40.2) | 88.5% | 65.0% | 1.36 (1.09 to 1.70) * | 99 days | PROVEN |
| TED market consultation, then a call that names it or carries the same buyer reference number (`w4-funnel-consultation-linked-call`) | 52 | 14 | 26.9% (16.8 to 40.2) | 88.5% | 66.0% | 1.33 (1.07 to 1.66) * | 99 days | PROVEN |
| Scotland: prior information and planned-procurement notices on Public Contracts Scotland, then the contract notice with the same procurement identifier (`w4-exhaust-mkt-sco-pcs-pin-ocid`) | 106 | 24 | 22.6% (15.7 to 31.5) | 86.7% | 69.3% | 1.25 (1.08 to 1.45) * | 99.5 days | PROVEN |
| TED prior notice that a later call formally names (`w4-funnel-pin-named-by-call`) | 3,172 | 557 | 17.6% (16.3 to 18.9) | 73.1% | 58.9% | 1.24 (1.20 to 1.29) * | 50 days | PROVEN |
| UK: preliminary market engagement notices (Find a Tender UK2), same procurement (`w4-exhaust-mkt-uk2-ocid`) | 231 | 101 | 43.7% (37.5 to 50.2) |  |  | not measurable | 141 days | PROVEN |
| UK: preliminary market engagement notices (Find a Tender UK2), same procurement (transport only) (`w4-exhaust-mkt-uk2-ocid-transport`) | 231 | 101 | 43.7% (37.5 to 50.2) |  |  | not measurable | 141 days | PROVEN |
| UK: preliminary market engagement notices (Find a Tender UK2), same procurement (only notices that state a value) (`w4-exhaust-mkt-uk2-ocid-with-value`) | 161 | 89 | 55.3% (47.6 to 62.7) |  |  | not measurable | 144 days | PROVEN |
| UK: planned procurement notices (Find a Tender UK3), same procurement (`w4-exhaust-mkt-uk3-ocid`) | 35 | 23 | 65.7% (49.1 to 79.2) |  |  | not measurable | 46 days | PROVEN |
| UK: planned procurement notices (Find a Tender UK3), same procurement (transport only) (`w4-exhaust-mkt-uk3-ocid-transport`) | 35 | 23 | 65.7% (49.1 to 79.2) |  |  | not measurable | 46 days | PROVEN |

PARTIAL here with at least 1.5 times the random day (largest first): `winners-curse-no-winner` 2,432 of 10,714, 3.75 times, lead 20 days; `cancelled-tenders-same-object` 2,078 of 7,012, 4.46 times, lead 24 days; `cancelled-tenders-same-object-whole-title` 1,696 of 7,012, 6.35 times, lead 22 days; `w4cd-pl-bzp-cancel` 1,146 of 2,394, 3.24 times, lead 8 days; `contract-end-same-object-timing` 1,108 of 5,604, 1.51 times, lead 263 days; `w4f-fi-hilma-prior-notices` 486 of 590, 1.84 times, lead 66.5 days; `w4cd-pl-bzp-cancel-overbudget` 370 of 732, 3.09 times, lead 7 days; `ted-prior-notices` 344 of 617, 1.93 times, lead 56 days.

### Energy (CPV 09, 65)

334 signals counted: 16 PROVEN, 193 PARTIAL, 93 DEAD, 32 too few.

| Signal | Signals counted | Followed by a tender | Rate (95% interval) | Same buyers: after the signal | on a random day | Times better (interval) | Median lead | Verdict |
|---|---|---|---|---|---|---|---|---|
| Finland: a prior notice or market consultation on Hilma, then the buyer's call for the same object (`w4f-fi-hilma-prior-notices-same-object`) | 62 | 30 | 48.4% (36.4 to 60.6) | 48.4% | 2.9% | 13.12 (3.62 to 47.53) | 80.5 days | PROVEN |
| TED prior notices: planned date at least 180 days ahead (`w4-exhaust-pin-planned-date-six-months-or-more-ahead`) | 37 | 16 | 43.2% (28.7 to 59.1) | 43.2% | 14.8% | 2.76 (1.21 to 6.26) | 250 days | PROVEN |
| TED next-notice field: the buyer names a day, month or quarter (stated date more than 26 months ahead) (`w4-exhaust-bt95-month-or-quarter-horizon-over-26-months`) | 234 | 83 | 35.5% (29.6 to 41.8) | 35.5% | 13.4% | 2.62 (1.82 to 3.78) | 1102 days | PROVEN |
| TED next-notice field: the buyer names a day, month or quarter (same title start) (`w4-exhaust-bt95-stated-month-or-quarter-same-object`) | 1,792 | 770 | 43.0% (40.7 to 45.3) | 43.0% | 17.2% | 2.49 (2.22 to 2.79) | 366 days | PROVEN |
| Contract end date as a date: the same object, close to the stated end (stricter: first 80 characters of the title must match) (`contract-end-same-object-timing-whole-title`) | 2,398 | 878 | 36.6% (34.7 to 38.6) | 36.6% | 14.8% | 2.47 (2.22 to 2.76) | 290 days | PROVEN |
| TED next-notice field, all sectors and countries, 2021 to 2026 (same title start) (`w4-exhaust-bt95-next-notice-all-same-object`) | 2,634 | 949 | 36.0% (34.2 to 37.9) | 36.0% | 14.8% | 2.44 (2.20 to 2.71) | 367 days | PROVEN |
| Norway: advisory notices on Doffin that are also sent to TED (comparison) (`w4-exhaust-portal-no-doffin-advisory-sent-to-ted`) | 31 | 20 | 64.5% (46.9 to 78.9) | 64.5% | 25.7% | 2.42 (1.28 to 4.55) | 148 days | PROVEN |
| TED prior notices: planned date at least 90 days ahead (`w4-exhaust-pin-planned-date-three-months-or-more-ahead`) | 108 | 48 | 44.4% (35.4 to 53.8) | 44.4% | 20.2% | 2.18 (1.42 to 3.33) | 142 days | PROVEN |
| TED next-notice field, all sectors and countries, 2021 to 2026 (stated date more than 26 months ahead) (`w4-exhaust-bt95-next-notice-all-horizon-over-26-months`) | 543 | 144 | 26.5% (23.0 to 30.4) | 26.5% | 12.5% | 2.11 (1.62 to 2.74) | 1150.5 days | PROVEN |
| TED next-notice field, all sectors and countries, 2021 to 2026 (stated date at most 26 months ahead) (`w4-exhaust-bt95-next-notice-all-horizon-to-26-months`) | 2,100 | 1,156 | 55.0% (52.9 to 57.2) | 55.0% | 28.5% | 1.93 (1.79 to 2.09) | 359 days | PROVEN |
| TED next-notice field: the buyer states an interval (in 12 months, every 4 years) (`w4-exhaust-bt95-stated-relative`) | 188 | 84 | 44.7% (37.8 to 51.8) | 44.7% | 23.2% | 1.92 (1.42 to 2.60) | 370.5 days | PROVEN |
| Croatia: procurement plan lines with a public procedure (EOJN RH) (`hr-plan-lines`) | 137 | 53 | 38.7% (30.9 to 47.0) | 45.4% | 25.8% | 1.75 (1.22 to 2.51) * | 110 days | PROVEN |
| Serbia: procurement plan lines with a public procedure (Portal javnih nabavki), whole country, plan year 2026 (`rs-plan-lines-2026`) | 4,318 | 2,598 | 60.2% (58.7 to 61.6) | 66.7% | 40.2% | 1.66 (1.59 to 1.73) * | 33 days | PROVEN |
| UK: preliminary market engagement notices (Find a Tender UK2), same procurement (`w4-exhaust-mkt-uk2-ocid`) | 81 | 33 | 40.7% (30.7 to 51.6) |  |  | not measurable | 158 days | PROVEN |
| UK: preliminary market engagement notices (Find a Tender UK2), same procurement (energy only) (`w4-exhaust-mkt-uk2-ocid-energy`) | 81 | 33 | 40.7% (30.7 to 51.6) |  |  | not measurable | 158 days | PROVEN |
| UK: preliminary market engagement notices (Find a Tender UK2), same procurement (only notices that state a value) (`w4-exhaust-mkt-uk2-ocid-with-value`) | 55 | 27 | 49.1% (36.4 to 61.9) |  |  | not measurable | 183 days | PROVEN |

PARTIAL here with at least 1.5 times the random day (largest first): `contract-end-same-object-timing` 1,143 of 2,398, 2.15 times, lead 291 days; `winners-curse-no-winner` 511 of 2,257, 3.41 times, lead 15 days; `w4f-cancelled-same-object-all` 472 of 1,830, 2.73 times, lead 21 days; `cancelled-tenders-same-object` 450 of 1,709, 2.94 times, lead 20 days; `w4-exhaust-pin-planned-date-under-two-months-ahead` 371 of 489, 4.92 times, lead 22 days; `w4cd-pl-bzp-cancel` 201 of 523, 2.83 times, lead 7 days; `w4-exhaust-bt95-month-or-quarter-horizon-15-to-26-months` 151 of 317, 2.10 times, lead 704 days; `lt-plan-cvpis-line-intl` 82 of 772, 2.37 times, lead 49 days.

### Furniture (CPV 39)

335 signals counted: 16 PROVEN, 211 PARTIAL, 70 DEAD, 38 too few.

| Signal | Signals counted | Followed by a tender | Rate (95% interval) | Same buyers: after the signal | on a random day | Times better (interval) | Median lead | Verdict |
|---|---|---|---|---|---|---|---|---|
| TED prior notices: planned date at least 60 days ahead (same title start) (`w4-exhaust-pin-planned-date-two-months-or-more-ahead-same-object`) | 148 | 29 | 19.6% (14.0 to 26.7) | 19.6% | 3.2% | 5.58 (2.27 to 13.69) | 105 days | PROVEN |
| Netherlands: market consultations on TenderNed (national notices, 2021 to 2026) (same five CPV digits) (`w4-exhaust-mkt-nl-tenderned-consult-cpv5`) | 50 | 21 | 42.0% (29.4 to 55.8) | 42.0% | 8.7% | 4.45 (1.80 to 11.01) | 122 days | PROVEN |
| Lithuania: 2023-2024 plan lines planned as an international (EU-threshold) procedure (`lt-plan-cvpis-line-intl`) | 767 | 216 | 28.2% (25.1 to 31.4) | 28.2% | 9.3% | 3.03 (2.36 to 3.88) | 31 days | PROVEN |
| TED prior notices: planned date at least 90 days ahead (`w4-exhaust-pin-planned-date-three-months-or-more-ahead`) | 101 | 57 | 56.4% (46.7 to 65.7) | 56.4% | 21.1% | 2.64 (1.75 to 3.97) | 136 days | PROVEN |
| TED next-notice field: the buyer names a day, month or quarter (same 5-digit CPV) (`w4-exhaust-bt95-stated-month-or-quarter-cpv5`) | 257 | 66 | 25.7% (20.7 to 31.4) | 25.7% | 10.0% | 2.53 (1.67 to 3.84) | 1325 days | PROVEN |
| TED next-notice field: the buyer names a day, month or quarter (stated date more than 26 months ahead) (`w4-exhaust-bt95-month-or-quarter-horizon-over-26-months`) | 184 | 46 | 25.0% (19.3 to 31.7) | 25.0% | 10.0% | 2.46 (1.50 to 4.03) | 1417.5 days | PROVEN |
| TED next-notice field: the buyer names a day, month or quarter (same 8-digit CPV) (`w4-exhaust-bt95-stated-month-or-quarter-cpv8`) | 257 | 61 | 23.7% (18.9 to 29.3) | 23.7% | 9.9% | 2.38 (1.55 to 3.64) | 1338 days | PROVEN |
| Serbia: procurement plan lines with a public procedure (Portal javnih nabavki), whole country (`rs-plan-lines`) | 1,841 | 1,239 | 67.3% (65.1 to 69.4) | 92.9% | 45.5% | 2.04 (1.81 to 2.29) * | 67 days | PROVEN |
| Croatia: procurement plan lines with a public procedure (EOJN RH) (`hr-plan-lines`) | 88 | 51 | 58.0% (47.5 to 67.7) | 77.1% | 38.6% | 1.98 (1.48 to 2.65) * | 58 days | PROVEN |
| Norway: advisory notices on Doffin that are also sent to TED (comparison) (`w4-exhaust-portal-no-doffin-advisory-sent-to-ted`) | 93 | 85 | 91.4% (83.9 to 95.6) | 91.4% | 55.8% | 1.63 (1.35 to 1.98) | 84 days | PROVEN |
| TED prior notice that a later call formally names (`w4-funnel-pin-named-by-call`) | 507 | 176 | 34.7% (30.7 to 39.0) | 90.1% | 61.4% | 1.47 (1.36 to 1.58) * | 38 days | PROVEN |
| Serbia: procurement plan lines with a public procedure (Portal javnih nabavki), whole country, plan year 2026 (`rs-plan-lines-2026`) | 1,416 | 661 | 46.7% (44.1 to 49.3) | 61.2% | 43.7% | 1.40 (1.30 to 1.50) * | 65 days | PROVEN |
| Scotland: prior information and planned-procurement notices on Public Contracts Scotland, then the contract notice with the same procurement identifier (`w4-exhaust-mkt-sco-pcs-pin-ocid`) | 39 | 13 | 33.3% (20.6 to 49.0) | 89.7% | 67.5% | 1.32 (1.04 to 1.69) * | 63 days | PROVEN |
| UK: preliminary market engagement notices (Find a Tender UK2), same procurement (`w4-exhaust-mkt-uk2-ocid`) | 64 | 35 | 54.7% (42.6 to 66.3) |  |  | not measurable | 123 days | PROVEN |
| UK: preliminary market engagement notices (Find a Tender UK2), same procurement (other only) (`w4-exhaust-mkt-uk2-ocid-other`) | 64 | 35 | 54.7% (42.6 to 66.3) |  |  | not measurable | 123 days | PROVEN |
| UK: preliminary market engagement notices (Find a Tender UK2), same procurement (only notices that state a value) (`w4-exhaust-mkt-uk2-ocid-with-value`) | 37 | 24 | 64.9% (48.8 to 78.2) |  |  | not measurable | 98 days | PROVEN |

PARTIAL here with at least 1.5 times the random day (largest first): `winners-curse-no-winner` 1,135 of 5,087, 4.29 times, lead 18 days; `cancelled-tenders-same-object` 878 of 2,485, 5.42 times, lead 21 days; `cancelled-tenders-same-object-whole-title` 737 of 2,485, 6.88 times, lead 20 days; `w4cd-pl-bzp-cancel` 498 of 991, 2.83 times, lead 10.5 days; `w4bs-it-works-lot-fitout-buildings` 399 of 15,236, 1.78 times, lead 476 days; `w4-exhaust-pin-planned-date-under-two-months-ahead` 377 of 496, 4.44 times, lead 28 days; `w4-exhaust-pin-planned-date-pin-only` 326 of 470, 4.26 times, lead 30 days; `w4bs-it-nursery-furniture-ranking-fitout` 280 of 666, 9.95 times, lead 90 days.

### Services

340 signals counted: 27 PROVEN, 230 PARTIAL, 55 DEAD, 28 too few.

| Signal | Signals counted | Followed by a tender | Rate (95% interval) | Same buyers: after the signal | on a random day | Times better (interval) | Median lead | Verdict |
|---|---|---|---|---|---|---|---|---|
| Norway: advisory notices on Doffin not sent to TED, same object (other) (`w4-exhaust-portal-no-doffin-national-advisory-same-object-other`) | 391 | 72 | 18.4% (14.9 to 22.6) | 18.5% | 1.7% | 9.97 (4.71 to 21.09) | 104 days | PROVEN |
| Scotland: prior information and planned-procurement notices on Public Contracts Scotland, then the contract notice for the same object (notices that name no market engagement) (`w4-exhaust-mkt-sco-pcs-pin-no-words`) | 2,294 | 634 | 27.6% (25.9 to 29.5) | 27.6% | 4.4% | 6.31 (5.16 to 7.73) | 82.5 days | PROVEN |
| Scotland: prior information and planned-procurement notices on Public Contracts Scotland, then the contract notice for the same object (`w4-exhaust-mkt-sco-pcs-pin`) | 2,766 | 723 | 26.1% (24.5 to 27.8) | 26.1% | 4.5% | 5.81 (4.84 to 6.98) | 87 days | PROVEN |
| Denmark: prior notices on udbud.dk that name no dialogue or hearing, then the call for the same object (contrast group) (`w4-exhaust-mkt-dk-udbud-prior-no-words`) | 266 | 47 | 17.7% (13.6 to 22.7) | 19.0% | 3.2% | 5.69 (2.74 to 11.79) | 67 days | PROVEN |
| Scotland: prior information and planned-procurement notices on Public Contracts Scotland, then the contract notice for the same object (notices that name market engagement, a supplier event, an RFI or expressions of interest in title or description) (`w4-exhaust-mkt-sco-pcs-pin-engagement-words`) | 472 | 89 | 18.9% (15.6 to 22.6) | 18.9% | 4.0% | 4.61 (2.87 to 7.41) | 114 days | PROVEN |
| Denmark: market-dialogue and hearing notices on udbud.dk, then the call for the same object (prior notices with the word only in the description) (`w4-exhaust-mkt-dk-udbud-dialogue-descr-only`) | 240 | 60 | 25.0% (19.9 to 30.8) | 23.3% | 4.9% | 4.57 (2.47 to 8.48) | 91.5 days | PROVEN |
| Finland: a row on a buyer's own tender calendar, then the call for the same object (`w4f-fi-buyer-calendars-same-object`) | 1,820 | 231 | 12.7% (11.2 to 14.3) | 12.7% | 2.8% | 4.51 (3.35 to 6.05) | 100 days | PROVEN |
| Finland: a planned-procurement entry on Hilma, then the buyer's call for the same object (`w4f-fi-hilma-plan-entries-same-object`) | 346 | 75 | 21.7% (17.7 to 26.3) | 21.7% | 4.7% | 4.48 (2.70 to 7.44) | 79 days | PROVEN |
| Denmark: market-dialogue and hearing notices on udbud.dk, then the call for the same object (notices with a dialogue word but not hearing in the title, plus the consultation notices) (`w4-exhaust-mkt-dk-udbud-dialogue-dialogue-title`) | 292 | 45 | 15.4% (11.7 to 20.0) | 16.1% | 3.8% | 4.05 (2.14 to 7.66) | 85 days | PROVEN |
| Norway: advisory notices on Doffin also sent to TED, same object (comparison) (`w4-exhaust-portal-no-doffin-advisory-sent-to-ted-same-object`) | 3,374 | 539 | 16.0% (14.8 to 17.2) | 16.0% | 3.9% | 4.04 (3.36 to 4.85) | 100 days | PROVEN |
| TED prior notices: planned date less than 60 days ahead (`w4-exhaust-pin-planned-date-under-two-months-ahead`) | 5,963 | 4,284 | 71.8% (70.7 to 73.0) | 71.8% | 20.2% | 3.56 (3.37 to 3.75) | 34 days | PROVEN |
| Spain: review tribunal upholds an appeal against the tender documents (`frt-es-pliegos-annulled`) | 272 | 78 | 28.7% (23.6 to 34.3) | 28.7% | 8.3% | 3.40 (2.20 to 5.23) | 144 days | PROVEN |
| Review body rules that the call itself was unlawful (four countries pooled) (`frt-review-new-competition-ordered`) | 472 | 102 | 21.6% (18.1 to 25.5) | 21.6% | 8.4% | 2.54 (1.81 to 3.58) | 144 days | PROVEN |
| TED next-notice field: the buyer names a day, month or quarter (same title start) (`w4-exhaust-bt95-stated-month-or-quarter-same-object`) | 8,608 | 3,626 | 42.1% (41.1 to 43.2) | 42.1% | 16.9% | 2.49 (2.36 to 2.62) | 371 days | PROVEN |
| Spain: prior information notice on the national platform, not sent to the EU journal, still without a call after 30 days (`w4-exhaust-portal-es-placsp-prior-notice-standing-30-days`) | 1,459 | 211 | 14.5% (12.8 to 16.4) | 14.5% | 6.1% | 2.36 (1.86 to 2.99) | 72 days | PROVEN |
| Netherlands: a merger law founds a new municipality -> insurance and accountant calls for the new body (`orgchg-nld-herindeling-insurance-accountant`) | 36 | 25 | 69.4% (53.1 to 82.0) | 69.4% | 34.2% | 1.99 (1.22 to 3.26) | 154 days | PROVEN |
| TED BT-95: the buyer states when the next tender comes (next-tender wording) (`recurrence-bt95-next-tender-wording`) | 403 | 266 | 66.0% (61.3 to 70.5) | 66.0% | 36.1% | 1.82 (1.57 to 2.11) | 365 days | PROVEN |
| Italy: interior ministry reception project codes (financing decrees), then a TED competition notice quoting the code (`codes-it-sai-ted`) | 658 | 82 | 12.5% (10.2 to 15.2) | 53.6% | 32.3% | 1.66 (1.39 to 1.97) * | 116.5 days | PROVEN |
| Sweden: requests for information on e-Avrop, then any call of the buyer on TED in the same CPV group (`w4-exhaust-mkt-se-eavrop-rfi-any-call`) | 411 | 254 | 61.8% (57.0 to 66.4) | 61.8% | 38.1% | 1.62 (1.40 to 1.87) | 91 days | PROVEN |
| Netherlands: market consultations on TenderNed (national notices, 2021 to 2026) (same five CPV digits) (`w4-exhaust-mkt-nl-tenderned-consult-cpv5`) | 1,426 | 528 | 37.0% (34.6 to 39.6) | 37.0% | 24.2% | 1.53 (1.36 to 1.71) | 120 days | PROVEN |
| Poland: plan lines that were public at least 30 days before their planned start (cautious rule) (`pl-plan-early-lines`) | 47,886 | 6,777 | 14.1% (13.8 to 14.5) | 85.9% | 82.1% | 1.05 (1.04 to 1.05) * | 251 days | PROVEN |
| Czech Republic: a hospital's REACT-EU application in the two large-equipment calls (99: oncology, cardiology and other vulnerable patients; 100: laboratories and infectious-disease units) is on the list of registered applications -> the hospital's call for tenders quoting that number (`w4-device-lists-cz-react-eu-health-c99-c100-regno`) | 55 | 14 | 25.4% (15.8 to 38.3) | 94.5% | 94.2% | 1.00 (0.91 to 1.11) * | 271 days | PROVEN |
| Poland: lines of the FIRST version of each yearly procurement plan (BZP), all sectors (`pl-plan-first-lines`) | 81,885 | 8,910 | 10.9% (10.7 to 11.1) | 88.8% | 89.5% | 0.99 (0.99 to 1.00) * | 78 days | PROVEN |
| Czech Republic: a hospital's REACT-EU equipment project is on a public list with its registration number -> the hospital's call for tenders quoting that number (`w4-device-lists-cz-react-eu-health-regno`) | 212 | 54 | 25.5% (20.1 to 31.7) | 77.9% | 80.7% | 0.97 (0.87 to 1.07) * | 226.5 days | PROVEN |
| Greece: Public Investment Programme project code (ενάριθμος) in the Finance Ministry collective decisions (`codes-gr-pde`) | 1,385 | 174 | 12.6% (10.9 to 14.4) |  |  | not measurable | 133 days | PROVEN |
| UK: pipeline notices, all sectors (Find a Tender UK1) (`uk-pipeline-notices-all`) | 2,118 | 333 | 15.7% (14.2 to 17.3) |  |  | not measurable | 139 days | PROVEN |
| UK: preliminary market engagement notices (Find a Tender UK2), same procurement (`w4-exhaust-mkt-uk2-ocid`) | 2,551 | 1,166 | 45.7% (43.8 to 47.6) |  |  | not measurable | 96 days | PROVEN |

PARTIAL here with at least 1.5 times the random day (largest first): `winners-curse-no-winner` 7,917 of 34,100, 2.62 times, lead 20 days; `cancelled-tenders-same-object` 6,909 of 23,858, 2.81 times, lead 27 days; `contract-end-same-object-timing` 5,852 of 15,906, 1.62 times, lead 273 days; `w4-exhaust-pin-planned-date-all` 5,662 of 8,374, 3.04 times, lead 41 days; `w4-exhaust-pin-planned-date-pin-only` 4,125 of 6,379, 3.16 times, lead 36 days; `w4cd-pl-bzp-cancel` 2,803 of 5,528, 2.08 times, lead 11 days; `w4-exhaust-pin-planned-date-pin-rtl` 1,537 of 1,995, 2.67 times, lead 44 days; `w4-exhaust-pin-planned-date-two-months-or-more-ahead` 1,378 of 2,411, 2.06 times, lead 109 days.

### Other goods

378 signals counted: 29 PROVEN, 280 PARTIAL, 52 DEAD, 17 too few.

| Signal | Signals counted | Followed by a tender | Rate (95% interval) | Same buyers: after the signal | on a random day | Times better (interval) | Median lead | Verdict |
|---|---|---|---|---|---|---|---|---|
| Finland: a planned-procurement entry on Hilma, then the buyer's call for the same object (`w4f-fi-hilma-plan-entries-same-object`) | 82 | 17 | 20.7% (13.4 to 30.7) | 20.7% | 2.7% | 6.39 (1.86 to 22.03) | 54 days | PROVEN |
| TED prior notices: planned date less than 60 days ahead (`w4-exhaust-pin-planned-date-under-two-months-ahead`) | 2,522 | 1,774 | 70.3% (68.5 to 72.1) | 70.3% | 16.0% | 4.39 (4.00 to 4.81) | 31 days | PROVEN |
| TED prior notices with a planned date (same 8-digit CPV) (`w4-exhaust-pin-planned-date-all-cpv8`) | 3,582 | 2,162 | 60.4% (58.8 to 62.0) | 60.4% | 13.9% | 4.35 (4.00 to 4.74) | 40 days | PROVEN |
| Denmark: market-dialogue and hearing notices on udbud.dk, then the call for the same object (prior notices with the word only in the description) (`w4-exhaust-mkt-dk-udbud-dialogue-descr-only`) | 240 | 40 | 16.7% (12.5 to 21.9) | 15.7% | 3.6% | 4.15 (1.97 to 8.74) | 91.5 days | PROVEN |
| EBRD: general procurement notice -> first works or goods tender for the same project number (`w4df-ebrd-gpn-works-goods`) | 372 | 96 | 25.8% (21.6 to 30.5) | 47.2% | 11.3% | 4.13 (2.89 to 5.90) * | 51.5 days | PROVEN |
| Nobody bid: the result notice says no tenders were received, and the buyer calls again (`w4cd-ted-no-bids`) | 815 | 218 | 26.8% (23.8 to 29.9) | 26.8% | 7.3% | 3.66 (2.79 to 4.78) | 34 days | PROVEN |
| Lithuania: 2023-2024 plan lines marked as international procedure, energy (CPV 09, 31, 65) (`lt-plan-cvpis-line-intl-energy`) | 339 | 69 | 20.3% (16.4 to 25.0) | 20.3% | 6.2% | 3.23 (2.04 to 5.11) | 36 days | PROVEN |
| Netherlands: market consultations on TenderNed (national notices, 2021 to 2026) (same five CPV digits) (`w4-exhaust-mkt-nl-tenderned-consult-cpv5`) | 358 | 140 | 39.1% (34.2 to 44.2) | 39.1% | 12.7% | 3.05 (2.26 to 4.11) | 152 days | PROVEN |
| Nobody bid, in a country where the re-run takes long (Spain, Bulgaria, Poland, Romania, Hungary, Croatia) (`w4cd-ted-no-bids-long-lead`) | 842 | 252 | 29.9% (26.9 to 33.1) | 29.9% | 11.2% | 2.65 (2.14 to 3.29) | 35 days | PROVEN |
| TED next-notice field: the buyer names a day, month or quarter (same title start) (`w4-exhaust-bt95-stated-month-or-quarter-same-object`) | 2,279 | 623 | 27.3% (25.6 to 29.2) | 27.3% | 11.8% | 2.32 (2.03 to 2.64) | 360 days | PROVEN |
| TED next-notice field, all sectors and countries, 2021 to 2026 (same title start) (`w4-exhaust-bt95-next-notice-all-same-object`) | 4,993 | 936 | 18.8% (17.7 to 19.9) | 18.8% | 8.4% | 2.24 (2.01 to 2.49) | 384 days | PROVEN |
| Netherlands: market consultations on TenderNed (national notices, 2021 to 2026) (other only) (`w4-exhaust-mkt-nl-tenderned-consult-other`) | 358 | 161 | 45.0% (39.9 to 50.1) | 45.0% | 21.0% | 2.14 (1.70 to 2.69) | 141 days | PROVEN |
| Netherlands: market consultations on TenderNed (national notices, 2021 to 2026) (`w4-exhaust-mkt-nl-tenderned-consult`) | 358 | 161 | 45.0% (39.9 to 50.1) | 45.0% | 21.5% | 2.08 (1.66 to 2.62) | 141 days | PROVEN |
| Norway: advisory notices on Doffin that are also sent to TED (comparison) (`w4-exhaust-portal-no-doffin-advisory-sent-to-ted`) | 406 | 331 | 81.5% (77.5 to 85.0) | 81.5% | 43.4% | 1.88 (1.66 to 2.11) | 73 days | PROVEN |
| TED next-notice field, all sectors and countries, 2021 to 2026 (stated date more than 26 months ahead) (`w4-exhaust-bt95-next-notice-all-horizon-over-26-months`) | 2,875 | 637 | 22.2% (20.7 to 23.7) | 22.2% | 12.4% | 1.78 (1.59 to 2.01) | 1428 days | PROVEN |
| TED next-notice field: the buyer states an interval (in 12 months, every 4 years) (`w4-exhaust-bt95-stated-relative`) | 608 | 131 | 21.6% (18.5 to 25.0) | 21.6% | 12.2% | 1.77 (1.36 to 2.29) | 1080 days | PROVEN |
| Finland: a planned-procurement entry on Hilma, then the buyer's call (`w4f-fi-hilma-plan-entries`) | 84 | 48 | 57.1% (46.5 to 67.2) | 57.1% | 32.9% | 1.72 (1.21 to 2.45) | 53.5 days | PROVEN |
| TED next-notice field, all sectors and countries, 2021 to 2026 (stated date at most 26 months ahead) (`w4-exhaust-bt95-next-notice-all-horizon-to-26-months`) | 2,185 | 1,093 | 50.0% (47.9 to 52.1) | 50.0% | 31.3% | 1.60 (1.48 to 1.72) | 347 days | PROVEN |
| TED BT-95: any recurrence text that contains a date or period (`recurrence-bt95-any-dated-text`) | 1,614 | 672 | 41.6% (39.2 to 44.1) | 41.6% | 26.9% | 1.55 (1.40 to 1.71) | 349 days | PROVEN |
| Serbia: plan lines for IT (CPV 48, 72, 30) (`rs-plan-lines-it`) | 1,881 | 1,188 | 63.2% (61.0 to 65.3) | 92.4% | 71.4% | 1.29 (1.19 to 1.40) * | 77 days | PROVEN |
| TED prior notice that a later call formally names (`w4-funnel-pin-named-by-call`) | 3,370 | 1,073 | 31.8% (30.3 to 33.4) | 93.2% | 80.9% | 1.15 (1.13 to 1.17) * | 47 days | PROVEN |
| Scotland: prior information and planned-procurement notices on Public Contracts Scotland, then the contract notice with the same procurement identifier (`w4-exhaust-mkt-sco-pcs-pin-ocid`) | 278 | 53 | 19.1% (14.9 to 24.1) | 88.6% | 80.8% | 1.10 (1.02 to 1.18) * | 74 days | PROVEN |
| Italy: research ministry recovery-plan project codes (IR, ITEC, PE, PNC) (`codes-it-mur-pnrr`) | 76 | 18 | 23.7% (15.5 to 34.4) | 90.7% | 90.1% | 1.01 (0.87 to 1.16) * | 407 days | PROVEN |
| Poland: lines of the FIRST version of each yearly procurement plan (BZP), all sectors (`pl-plan-first-lines`) | 81,885 | 8,592 | 10.5% (10.3 to 10.7) | 90.4% | 90.2% | 1.00 (1.00 to 1.01) * | 85 days | PROVEN |
| Czech Republic: a hospital's REACT-EU application is on the programme's list of registered applications (calls 99, 100, 102) with its registration number -> the hospital's call for tenders quoting that number (`w4-device-lists-cz-react-eu-health-reglist-regno`) | 100 | 21 | 21.0% (14.2 to 30.0) | 85.4% | 85.9% | 0.99 (0.88 to 1.12) * | 290 days | PROVEN |
| Czech Republic: a hospital's REACT-EU equipment project is on a public list with its registration number -> the hospital's call for tenders quoting that number (`w4-device-lists-cz-react-eu-health-regno`) | 212 | 56 | 26.4% (20.9 to 32.7) | 82.7% | 84.0% | 0.98 (0.90 to 1.07) * | 266 days | PROVEN |
| UK: pipeline notices, all sectors (Find a Tender UK1) (`uk-pipeline-notices-all`) | 692 | 123 | 17.8% (15.1 to 20.8) |  |  | not measurable | 147 days | PROVEN |
| UK: preliminary market engagement notices (Find a Tender UK2), same procurement (`w4-exhaust-mkt-uk2-ocid`) | 703 | 309 | 44.0% (40.3 to 47.6) |  |  | not measurable | 108 days | PROVEN |
| UK: planned procurement notices (Find a Tender UK3), same procurement (`w4-exhaust-mkt-uk3-ocid`) | 92 | 64 | 69.6% (59.5 to 78.0) |  |  | not measurable | 47 days | PROVEN |

PARTIAL here with at least 1.5 times the random day (largest first): `winners-curse-no-winner` 4,499 of 23,508, 3.10 times, lead 21 days; `cancelled-tenders-same-object` 3,473 of 12,639, 4.11 times, lead 27 days; `contract-end-same-object-timing` 2,984 of 11,757, 1.75 times, lead 263 days; `cancelled-tenders-same-object-whole-title` 2,839 of 12,639, 5.62 times, lead 24 days; `w4-exhaust-pin-planned-date-all` 2,298 of 3,582, 3.58 times, lead 41 days; `w4cd-pl-bzp-cancel` 2,227 of 5,084, 2.87 times, lead 9 days; `w4-exhaust-pin-planned-date-pin-only` 1,726 of 2,735, 4.03 times, lead 35 days; `w4cd-czsk-cz-cancel-relaunch` 1,136 of 8,500, 2.88 times, lead 12 days.

## One real case from the strongest cells

The first example on the bench card of the two strongest PROVEN cells of each sector (at least 50 signals). Organisations only.

| Sector | Signal | Signal seen | Tender published | Lead | Buyer |
|---|---|---|---|---|---|
| Medical (CPV 33) | `w4-asset-age-pt-prr-heavy-equipment-list` | 2024-07-15, https://web.archive.org/web/20240715210013/https://recuperarportugal.gov.pt/wp-content/uploads/2024/02/Aviso_PMTSNS_i010_12.02.2024_final_pdf.pdf | 2024-12-30, https://ted.europa.eu/en/notice/-/detail/798455-2024 | 168 days | Instituto Português de Oncologia do Porto Francisco Gentil, E.P.E. |
| Medical (CPV 33) | `no-doffin-planning-notice-medical-lab-title-three-words` | 2023-09-08, https://doffin.no/notices/2023-345704 | 2023-10-23, https://doffin.no/notices/2023-645969 | 45 days | Oslo kommune v/ Utviklings- og kompetanseetaten |
| Laboratory (CPV 38) | `w4-exhaust-mkt-sco-pcs-pin-medical` | 2023-12-13, https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=DEC494828 | 2024-02-09, https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=FEB498511 | 58 days | University of Strathclyde |
| Laboratory (CPV 38) | `w4-exhaust-pin-planned-date-two-months-or-more-ahead-same-object` | 2024-03-13, https://ted.europa.eu/en/notice/-/detail/153007-2024 | 2024-10-28, https://ted.europa.eu/en/notice/-/detail/652624-2024 | 229 days | STATSBYGG |
| Construction and design (CPV 45, 71) | `w4pi-es-boe-statewater-display` | 2021-09-28, https://www.boe.es/diario_boe/txt.php?id=BOE-B-2021-40196 | 2022-09-16, https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=Bsfu1M%2F3gB2rz3GQd5r6SQ%3D%3D | 353 days | Organismos estatales del agua (España) |
| Construction and design (CPV 45, 71) | `w4pi-cat-dogc-water-display` | 2022-03-31, https://portaldogc.gencat.cat/utilsEADOP/AppJava/PdfProviderServlet?documentId=924242&type=01&language=ca_ES | 2023-05-11, https://contractaciopublica.cat/ca/detall-publicacio/8fd53c0b-ef7a-429f-be68-872796ef331a/200101531 | 406 days | Agència Catalana de l'Aigua |
| IT (CPV 48, 72) | `w4f-fi-hilma-plan-entries-same-object` | 2024-11-21, https://www.hankintailmoitukset.fi/fi/public/plan/407 | 2025-01-12, https://www.hankintailmoitukset.fi/fi/public/procedure/13138/enotice/19014/ | 52 days | Oikeusrekisterikeskus |
| IT (CPV 48, 72) | `w4-exhaust-portal-no-doffin-national-advisory-same-object-it` | 2024-05-17, https://doffin.no/notices/2024-107322 | 2024-06-21, https://doffin.no/notices/2024-109441 | 35 days | IKT Agder IKS |
| Transport (CPV 34, 60) | `w4-exhaust-pin-planned-date-all-same-object` | 2023-12-04, https://ted.europa.eu/en/notice/-/detail/734604-2023 | 2023-12-20, https://ted.europa.eu/en/notice/-/detail/772658-2023 | 16 days | SIA “Jelgavas autobusu parks” |
| Transport (CPV 34, 60) | `w4-exhaust-mkt-sco-pcs-pin-transport` | 2023-07-07, https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=JUL483199 | 2024-01-26, https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=JAN497356 | 203 days | Forestry and Land Scotland |
| Energy (CPV 09, 65) | `w4f-fi-hilma-prior-notices-same-object` | 2022-12-09, https://www.hankintailmoitukset.fi/fi/public/procurement/79288/notice/114813/overview | 2023-05-14, https://www.hankintailmoitukset.fi/fi/public/procurement/79288/notice/128478/overview | 156 days | Hansel Oy |
| Energy (CPV 09, 65) | `w4-exhaust-bt95-month-or-quarter-horizon-over-26-months` | 2021-09-07, https://ted.europa.eu/en/notice/-/detail/450958-2021 | 2024-09-13, https://ted.europa.eu/en/notice/-/detail/551609-2024 | 1102 days | Muzeum Historii Żydów Polskich Polin |
| Furniture (CPV 39) | `w4-exhaust-pin-planned-date-two-months-or-more-ahead-same-object` | 2024-06-12, https://ted.europa.eu/en/notice/-/detail/346445-2024 | 2024-09-25, https://ted.europa.eu/en/notice/-/detail/576885-2024 | 105 days | Region Sjælland |
| Furniture (CPV 39) | `w4-exhaust-mkt-nl-tenderned-consult-cpv5` | 2023-10-26, https://www.tenderned.nl/aankondigingen/overzicht/314844 | 2023-12-06, https://ted.europa.eu/en/notice/-/detail/740529-2023 | 41 days | Rijkswaterstaat Corporate Dienst |
| Services | `w4-exhaust-portal-no-doffin-national-advisory-same-object-other` | 2024-02-08, https://doffin.no/notices/2024-101750 | 2024-05-22, https://doffin.no/notices/2024-107562 | 104 days | Forsvarsbygg |
| Services | `w4-exhaust-mkt-sco-pcs-pin-no-words` | 2022-11-10, https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=NOV463927 | 2023-04-19, https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=APR476701 | 160 days | Aberdeen City Council |
| Other goods | `w4f-fi-hilma-plan-entries-same-object` | 2024-10-11, https://www.hankintailmoitukset.fi/fi/public/plan/359 | 2024-10-18, https://www.hankintailmoitukset.fi/fi/public/procurement/103048/notice/150141/overview | 7 days | Tampereen Infra Oy |
| Other goods | `w4-exhaust-pin-planned-date-under-two-months-ahead` | 2024-06-21, https://ted.europa.eu/en/notice/-/detail/369498-2024 | 2024-07-22, https://ted.europa.eu/en/notice/-/detail/437844-2024 | 31 days | Sabiedrība ar ierobežotu atbildību "Ogres rajona slimnīca" |

## Key signals: every sector and country

### Italy: project code (CUP) registered for a works project of EUR 2.16m to 5.404m (design-services tender expected) (`it-cup-works-design`)

Rule: If a project code for a works project of EUR 2.16m to 5.404m (design-services tender expected) appears in OpenCUP, expect a tender lot under a non-direct procedure (ANAC register) or a TED contract notice quoting the same CUP within 540 days of the code being public.

| Cell | Signals counted | Followed by a tender | Rate (95% interval) | Same buyers: after the signal | on a random day | Times better (interval) | Median lead | Verdict |
|---|---|---|---|---|---|---|---|---|
| All sectors | 5,762 | 809 | 14.0% (13.2 to 15.0) | 75.7% | 33.1% | 2.29 (2.20 to 2.39) * | 231 days | PROVEN |
| Medical (CPV 33) | 5,762 | 2 | 0.0% (0.0 to 0.1) | 10.6% | 10.0% | 1.06 (0.94 to 1.20) * | 100.5 days | PARTIAL |
| Laboratory (CPV 38) | 5,762 | 2 | 0.0% (0.0 to 0.1) | 14.6% | 9.5% | 1.53 (1.36 to 1.71) * | 433.5 days | PARTIAL |
| Construction and design (CPV 45, 71) | 5,762 | 771 | 13.4% (12.5 to 14.3) | 57.1% | 22.1% | 2.58 (2.44 to 2.74) * | 231 days | PROVEN |
| IT (CPV 48, 72) | 5,762 | 4 | 0.1% (0.0 to 0.2) | 31.9% | 16.2% | 1.97 (1.83 to 2.14) * | 343.5 days | PARTIAL |
| Transport (CPV 34, 60) | 5,762 | 1 | 0.0% (0.0 to 0.1) | 33.7% | 27.2% | 1.24 (1.16 to 1.31) * | 275 days | PARTIAL |
| Energy (CPV 09, 65) | 4,269 | 4 | 0.1% (0.0 to 0.2) |  |  | not measurable | 235 days | PARTIAL |
| Furniture (CPV 39) | 5,762 | 1 | 0.0% (0.0 to 0.1) | 18.4% | 11.0% | 1.68 (1.51 to 1.86) * | 409 days | PARTIAL |
| Services | 5,762 | 25 | 0.4% (0.3 to 0.6) | 67.5% | 57.7% | 1.17 (1.13 to 1.21) * | 180 days | PARTIAL |
| Other goods | 5,762 | 13 | 0.2% (0.1 to 0.4) | 43.0% | 32.1% | 1.34 (1.27 to 1.41) * | 169 days | PARTIAL |

### UK: pipeline notices, all sectors (Find a Tender UK1) (`uk-pipeline-notices-all`)

Rule: If a buyer publishes a pipeline notice, expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days.

| Cell | Signals counted | Followed by a tender | Rate (95% interval) | Same buyers: after the signal | on a random day | Times better (interval) | Median lead | Verdict |
|---|---|---|---|---|---|---|---|---|
| All sectors | 5,210 | 739 | 14.2% (13.3 to 15.2) |  |  | not measurable | 142 days | PROVEN |
| Medical (CPV 33) | 246 | 37 | 15.0% (11.1 to 20.0) |  |  | not measurable | 209 days | PROVEN |
| Laboratory (CPV 38) | 40 | 5 | 12.5% (5.5 to 26.1) |  |  | not measurable | 84 days | PARTIAL |
| Construction and design (CPV 45, 71) | 1,126 | 140 | 12.4% (10.6 to 14.5) |  |  | not measurable | 127 days | PROVEN |
| IT (CPV 48, 72) | 450 | 36 | 8.0% (5.8 to 10.9) |  |  | not measurable | 133 days | PARTIAL |
| Transport (CPV 34, 60) | 341 | 42 | 12.3% (9.2 to 16.2) |  |  | not measurable | 160 days | PARTIAL |
| Energy (CPV 09, 65) | 127 | 12 | 9.4% (5.5 to 15.8) |  |  | not measurable | 170.5 days | PARTIAL |
| Furniture (CPV 39) | 70 | 11 | 15.7% (9.0 to 26.0) |  |  | not measurable | 151 days | PARTIAL |
| Services | 2,118 | 333 | 15.7% (14.2 to 17.3) |  |  | not measurable | 139 days | PROVEN |
| Other goods | 692 | 123 | 17.8% (15.1 to 20.8) |  |  | not measurable | 147 days | PROVEN |

### Italy: project code (CUP) registered for a works project of EUR 5,404,000 or more (`it-cup-works-large`)

Rule: If a project code for a works project of EUR 5,404,000 or more appears in OpenCUP, expect a tender lot under a non-direct procedure (ANAC register) or a TED contract notice quoting the same CUP within 540 days of the code being public.

| Cell | Signals counted | Followed by a tender | Rate (95% interval) | Same buyers: after the signal | on a random day | Times better (interval) | Median lead | Verdict |
|---|---|---|---|---|---|---|---|---|
| All sectors | 2,901 | 562 | 19.4% (18.0 to 20.8) | 83.3% | 41.0% | 2.03 (1.94 to 2.13) * | 202 days | PROVEN |
| Medical (CPV 33) | 2,901 | 3 | 0.1% (0.0 to 0.3) | 16.6% | 14.3% | 1.16 (1.02 to 1.32) * | 174 days | PARTIAL |
| Laboratory (CPV 38) | 2,901 | 2 | 0.1% (0.0 to 0.2) | 20.5% | 16.0% | 1.28 (1.14 to 1.44) * | 388 days | PARTIAL |
| Construction and design (CPV 45, 71) | 2,901 | 513 | 17.7% (16.3 to 19.1) | 68.5% | 28.7% | 2.39 (2.24 to 2.54) * | 203 days | PROVEN |
| IT (CPV 48, 72) | 2,901 | 5 | 0.2% (0.1 to 0.4) | 40.3% | 18.6% | 2.17 (1.97 to 2.38) * | 222 days | PARTIAL |
| Transport (CPV 34, 60) | 2,901 | 7 | 0.2% (0.1 to 0.5) | 39.2% | 32.4% | 1.21 (1.12 to 1.30) * | 236 days | PARTIAL |
| Energy (CPV 09, 65) | 2,299 | 3 | 0.1% (0.0 to 0.4) |  |  | not measurable | 57 days | PARTIAL |
| Furniture (CPV 39) | 2,901 | 1 | 0.0% (0.0 to 0.2) | 23.5% | 10.9% | 2.14 (1.88 to 2.44) * | 173 days | PARTIAL |
| Services | 2,901 | 52 | 1.8% (1.4 to 2.3) | 73.6% | 65.9% | 1.12 (1.08 to 1.16) * | 223 days | PARTIAL |
| Other goods | 2,901 | 14 | 0.5% (0.3 to 0.8) | 50.6% | 40.4% | 1.25 (1.18 to 1.33) * | 250 days | PARTIAL |

### Italy: purchase programme lines (CUI) for medical and lab equipment (`it-cui-programme-lines`)

Rule: If a buyer publishes a programme line for medical or lab equipment worth EUR 140,000 or more, expect a tender lot (ANAC register, non-direct procedure, CPV 33 or 38) or TED contract notice quoting the same CUI within 365 days of the programme.

| Cell | Signals counted | Followed by a tender | Rate (95% interval) | Same buyers: after the signal | on a random day | Times better (interval) | Median lead | Verdict |
|---|---|---|---|---|---|---|---|---|
| All sectors | 1,984 | 295 | 14.9% (13.4 to 16.5) | 99.4% | 98.8% | 1.01 (1.00 to 1.01) * | 152 days | PROVEN |
| Medical (CPV 33) | 1,656 | 184 | 11.1% (9.7 to 12.7) | 99.6% | 99.0% | 1.01 (1.00 to 1.01) * | 169 days | PARTIAL |
| Laboratory (CPV 38) | 328 | 111 | 33.8% (28.9 to 39.1) | 85.2% | 84.6% | 1.01 (0.94 to 1.08) * | 115 days | PROVEN |

Does not apply (outside the rule's own CPV filter): construction, it, transport, energy, furniture, services, other.

### TED BT-95: the buyer states when the next tender comes (next-tender wording) (`recurrence-bt95-next-tender-wording`)

Rule: If a buyer's notice states when the next call comes (BT-95), expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.

| Cell | Signals counted | Followed by a tender | Rate (95% interval) | Same buyers: after the signal | on a random day | Times better (interval) | Median lead | Verdict |
|---|---|---|---|---|---|---|---|---|
| All sectors | 835 | 549 | 65.8% (62.5 to 68.9) | 65.8% | 40.6% | 1.62 (1.47 to 1.78) | 357 days | PROVEN |
| Medical (CPV 33) | 152 | 138 | 90.8% (85.1 to 94.4) | 90.8% | 70.2% | 1.29 (1.15 to 1.45) | 356 days | DEAD |
| Laboratory (CPV 38) | 17 | not run |  |  |  |  |  | too few |
| Construction and design (CPV 45, 71) | 19 | 4 | 21.1% (8.5 to 43.3) | 21.1% | 28.2% | 0.77 (0.27 to 2.22) | 210.5 days | too few |
| IT (CPV 48, 72) | 7 | 3 | 42.9% (15.8 to 75.0) | 42.9% | 14.4% | 2.32 (0.45 to 11.97) | 365 days | too few |
| Transport (CPV 34, 60) | 23 | 11 | 47.8% (29.2 to 67.0) | 47.8% | 25.1% | 1.84 (0.83 to 4.05) | 336 days | too few |
| Energy (CPV 09, 65) | 94 | 53 | 56.4% (46.3 to 66.0) | 56.4% | 32.2% | 1.74 (1.24 to 2.45) | 355 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| Furniture (CPV 39) | 14 | 6 | 42.9% (21.4 to 67.4) | 42.9% | 13.0% | 2.79 (0.75 to 10.41) | 354 days | too few |
| Services | 403 | 266 | 66.0% (61.3 to 70.5) | 66.0% | 36.1% | 1.82 (1.57 to 2.11) | 365 days | PROVEN |
| Other goods | 120 | 65 | 54.2% (45.3 to 62.8) | 54.2% | 37.0% | 1.46 (1.10 to 1.94) | 259 days | PARTIAL |
| POL | 538 | 411 | 76.4% (72.6 to 79.8) | 76.4% | 48.3% | 1.58 (1.43 to 1.75) | 357 days | PROVEN |
| DEU | 87 | 38 | 43.7% (33.7 to 54.1) | 43.7% | 20.9% | 2.06 (1.29 to 3.28) | 354.5 days | PROVEN |
| BGR | 75 | 51 | 68.0% (56.8 to 77.5) | 68.0% | 44.6% | 1.52 (1.13 to 2.03) | 299 days | PARTIAL |
| FRA | 68 | 20 | 29.4% (19.9 to 41.1) | 29.4% | 19.4% | 1.50 (0.82 to 2.72) | 535 days | PARTIAL |
| GBR | 21 | not run |  |  |  |  |  | too few |
| NLD | 18 | not run |  |  |  |  |  | too few |
| SWE | 9 | not run |  |  |  |  |  | too few |
| ITA | 6 | not run |  |  |  |  |  | too few |
| AUT | 5 | not run |  |  |  |  |  | too few |
| POL, Medical (CPV 33) | 115 | 106 | 92.2% (85.8 to 95.8) | 92.2% | 74.8% | 1.23 (1.09 to 1.39) | 368 days | DEAD |
| BGR, Medical (CPV 33) | 33 | 29 | 87.9% (72.7 to 95.2) | 87.9% | 56.2% | 1.55 (1.12 to 2.14) | 179 days | PARTIAL |
| DEU, Construction and design (CPV 45, 71) | 9 | 1 | 11.1% (2.0 to 43.5) | 11.1% | 29.6% | 0.47 (0.08 to 2.69) | 37 days | too few |
| FRA, Construction and design (CPV 45, 71) | 3 | 2 | 66.7% (20.8 to 93.8) | 66.7% | 63.2% | 1.04 (0.35 to 3.15) | 210.5 days | too few |
| FRA, IT (CPV 48, 72) | 3 | 0 | 0.0% (0.0 to 56.1) | 0.0% | 5.9% | 0.74 (0.03 to 21.76) |  | too few |
| POL, Transport (CPV 34, 60) | 13 | 9 | 69.2% (42.4 to 87.3) | 69.2% | 36.1% | 1.83 (0.85 to 3.96) | 336 days | too few |
| BGR, Transport (CPV 34, 60) | 3 | 0 | 0.0% (0.0 to 56.1) | 0.0% | 16.6% | 0.50 (0.02 to 11.10) |  | too few |
| DEU, Transport (CPV 34, 60) | 3 | 1 | 33.3% (6.2 to 79.2) | 33.3% | 16.0% | 1.53 (0.18 to 12.92) | 333 days | too few |
| FRA, Transport (CPV 34, 60) | 3 | 0 | 0.0% (0.0 to 56.1) | 0.0% | 0.0% | 1.00 (0.03 to 39.13) |  | too few |
| POL, Energy (CPV 09, 65) | 61 | 37 | 60.7% (48.1 to 71.9) | 60.7% | 40.3% | 1.50 (1.04 to 2.15) | 363 days | PARTIAL |
| DEU, Energy (CPV 09, 65) | 10 | 4 | 40.0% (16.8 to 68.7) | 40.0% | 3.1% | 5.56 (0.61 to 50.95) | 244.5 days | too few |
| FRA, Energy (CPV 09, 65) | 5 | 2 | 40.0% (11.8 to 76.9) | 40.0% | 12.4% | 2.23 (0.33 to 15.17) | 362 days | too few |
| FRA, Furniture (CPV 39) | 6 | 1 | 16.7% (3.0 to 56.4) | 16.7% | 10.3% | 1.34 (0.15 to 12.27) | 370 days | too few |
| POL, Services | 280 | 209 | 74.6% (69.2 to 79.4) | 74.6% | 39.9% | 1.87 (1.59 to 2.19) | 364 days | PROVEN |
| DEU, Services | 40 | 23 | 57.5% (42.2 to 71.5) | 57.5% | 27.2% | 2.06 (1.18 to 3.61) | 372 days | PARTIAL |
| FRA, Services | 30 | 12 | 40.0% (24.6 to 57.7) | 40.0% | 21.6% | 1.79 (0.82 to 3.90) | 606.5 days | PARTIAL |
| BGR, Services | 17 | 7 | 41.2% (21.6 to 64.0) | 41.2% | 33.7% | 1.20 (0.52 to 2.78) | 354 days | too few |
| FIN, Services | 4 | 1 | 25.0% (4.6 to 69.9) | 25.0% | 33.8% | 0.81 (0.14 to 4.72) | 243 days | too few |
| POL, Other goods | 64 | 45 | 70.3% (58.2 to 80.1) | 70.3% | 51.8% | 1.35 (1.02 to 1.80) | 246 days | PARTIAL |
| DEU, Other goods | 18 | 3 | 16.7% (5.8 to 39.2) | 16.7% | 16.1% | 1.03 (0.27 to 3.97) | 290 days | too few |
| FRA, Other goods | 18 | 3 | 16.7% (5.8 to 39.2) | 16.7% | 19.7% | 0.87 (0.24 to 3.12) | 732 days | too few |
| BGR, Other goods | 11 | 9 | 81.8% (52.3 to 94.9) | 81.8% | 32.0% | 2.36 (1.01 to 5.52) | 199 days | too few |

### UK: pipeline notices for medical and lab contracts (Find a Tender UK1) (`uk-pipeline-notices-medlab`)

Rule: If a buyer publishes a pipeline notice, expect a Find a Tender tender notice (UK4) with the same procurement identifier within 365 days.

| Cell | Signals counted | Followed by a tender | Rate (95% interval) | Same buyers: after the signal | on a random day | Times better (interval) | Median lead | Verdict |
|---|---|---|---|---|---|---|---|---|
| All sectors | 324 | 57 | 17.6% (13.8 to 22.1) |  |  | not measurable | 181 days | PROVEN |
| Medical (CPV 33) | 246 | 37 | 15.0% (11.1 to 20.0) |  |  | not measurable | 209 days | PROVEN |
| Laboratory (CPV 38) | 40 | 5 | 12.5% (5.5 to 26.1) |  |  | not measurable | 84 days | PARTIAL |
| Construction and design (CPV 45, 71) | 0 | not run |  |  |  |  |  | too few |
| IT (CPV 48, 72) | 0 | not run |  |  |  |  |  | too few |
| Transport (CPV 34, 60) | 3 | not run |  |  |  |  |  | too few |
| Energy (CPV 09, 65) | 4 | not run |  |  |  |  |  | too few |
| Furniture (CPV 39) | 0 | not run |  |  |  |  |  | too few |
| Services | 0 | not run |  |  |  |  |  | too few |
| Other goods | 35 | 14 | 40.0% (25.6 to 56.4) |  |  | not measurable | 179.5 days | PARTIAL |

### A tender ends with no winner, and the same object comes back (`cancelled-tenders-same-object`)

Rule: If a buyer's result notice reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days.

| Cell | Signals counted | Followed by a tender | Rate (95% interval) | Same buyers: after the signal | on a random day | Times better (interval) | Median lead | Verdict |
|---|---|---|---|---|---|---|---|---|
| All sectors | 86,504 | 25,283 | 29.2% (28.9 to 29.5) | 29.2% | 9.0% | 3.25 (3.17 to 3.33) | 25 days | PARTIAL |
| Medical (CPV 33) | 11,136 | 3,646 | 32.7% (31.9 to 33.6) | 32.7% | 16.9% | 1.94 (1.84 to 2.03) | 28 days | PARTIAL |
| Laboratory (CPV 38) | 2,231 | 768 | 34.4% (32.5 to 36.4) | 34.4% | 6.6% | 5.24 (4.44 to 6.19) | 23.5 days | PARTIAL |
| Construction and design (CPV 45, 71) | 19,290 | 5,504 | 28.5% (27.9 to 29.2) | 28.5% | 7.3% | 3.93 (3.72 to 4.16) | 23 days | PARTIAL |
| IT (CPV 48, 72) | 6,144 | 1,577 | 25.7% (24.6 to 26.8) | 25.7% | 4.6% | 5.58 (4.94 to 6.30) | 22 days | PARTIAL |
| Transport (CPV 34, 60) | 7,012 | 2,078 | 29.6% (28.6 to 30.7) | 29.6% | 6.6% | 4.46 (4.06 to 4.91) | 24 days | PARTIAL |
| Energy (CPV 09, 65) | 1,709 | 450 | 26.3% (24.3 to 28.5) | 26.3% | 8.9% | 2.94 (2.48 to 3.48) | 20 days | PARTIAL |
| Furniture (CPV 39) | 2,485 | 878 | 35.3% (33.5 to 37.2) | 35.3% | 6.5% | 5.42 (4.63 to 6.35) | 21 days | PARTIAL |
| Services | 23,858 | 6,909 | 29.0% (28.4 to 29.5) | 28.9% | 10.3% | 2.81 (2.70 to 2.93) | 27 days | PARTIAL |
| Other goods | 12,639 | 3,473 | 27.5% (26.7 to 28.3) | 27.5% | 6.7% | 4.11 (3.83 to 4.42) | 27 days | PARTIAL |
| GBR | 29 | not run |  |  |  |  |  | too few |
| SRB | 23 | not run |  |  |  |  |  | too few |
| UKR | 11 | not run |  |  |  |  |  | too few |
| LIE | 9 | not run |  |  |  |  |  | too few |
| MNE | 9 | not run |  |  |  |  |  | too few |
| MDA | 8 | not run |  |  |  |  |  | too few |
| BIH | 7 | not run |  |  |  |  |  | too few |
| TUR | 6 | not run |  |  |  |  |  | too few |
| ALB | 5 | not run |  |  |  |  |  | too few |
| GEO | 5 | not run |  |  |  |  |  | too few |
| POL, Medical (CPV 33) | 3,073 | 1,259 | 41.0% (39.2 to 42.7) | 41.0% | 24.4% | 1.68 (1.56 to 1.81) | 22 days | PARTIAL |
| ITA, Medical (CPV 33) | 1,538 | 219 | 14.2% (12.6 to 16.1) | 14.2% | 8.5% | 1.67 (1.36 to 2.04) | 104 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| BGR, Medical (CPV 33) | 1,349 | 595 | 44.1% (41.5 to 46.8) | 44.1% | 35.3% | 1.25 (1.14 to 1.37) | 39 days | PARTIAL |
| CZE, Medical (CPV 33) | 1,044 | 411 | 39.4% (36.4 to 42.4) | 39.4% | 8.2% | 4.75 (3.83 to 5.89) | 19 days | PARTIAL |
| ROU, Medical (CPV 33) | 581 | 231 | 39.8% (35.9 to 43.8) | 39.8% | 18.2% | 2.18 (1.79 to 2.66) | 47 days | PROVEN |
| POL, Laboratory (CPV 38) | 396 | 172 | 43.4% (38.6 to 48.4) | 43.4% | 10.3% | 4.19 (3.07 to 5.72) | 16 days | PARTIAL |
| DEU, Laboratory (CPV 38) | 281 | 46 | 16.4% (12.5 to 21.1) | 16.4% | 1.9% | 7.83 (3.39 to 18.11) | 40.5 days | PROVEN |
| CZE, Laboratory (CPV 38) | 263 | 136 | 51.7% (45.7 to 57.7) | 51.7% | 4.0% | 12.34 (6.85 to 22.22) | 25.5 days | PARTIAL |
| BGR, Laboratory (CPV 38) | 216 | 101 | 46.8% (40.2 to 53.4) | 46.8% | 17.6% | 2.64 (1.91 to 3.63) | 26 days | PARTIAL |
| ROU, Laboratory (CPV 38) | 109 | 47 | 43.1% (34.2 to 52.5) | 43.1% | 6.1% | 6.65 (3.17 to 13.94) | 33 days | PROVEN |
| DEU, Construction and design (CPV 45, 71) | 7,725 | 1,856 | 24.0% (23.1 to 25.0) | 24.0% | 6.9% | 3.49 (3.19 to 3.82) | 24 days | PARTIAL |
| FRA, Construction and design (CPV 45, 71) | 1,270 | 283 | 22.3% (20.1 to 24.6) | 22.3% | 4.9% | 4.50 (3.46 to 5.85) | 25 days | PARTIAL |
| POL, Construction and design (CPV 45, 71) | 1,227 | 659 | 53.7% (50.9 to 56.5) | 53.7% | 15.8% | 3.38 (2.94 to 3.89) | 16 days | PARTIAL |
| BGR, Construction and design (CPV 45, 71) | 998 | 339 | 34.0% (31.1 to 37.0) | 34.0% | 10.1% | 3.34 (2.73 to 4.10) | 30 days | PROVEN |
| CZE, Construction and design (CPV 45, 71) | 672 | 255 | 38.0% (34.4 to 41.7) | 38.0% | 5.2% | 7.23 (5.17 to 10.11) | 23 days | PARTIAL |
| DEU, IT (CPV 48, 72) | 1,006 | 144 | 14.3% (12.3 to 16.6) | 14.3% | 2.4% | 5.86 (3.86 to 8.89) | 28.5 days | PARTIAL |
| POL, IT (CPV 48, 72) | 670 | 264 | 39.4% (35.8 to 43.1) | 39.4% | 5.5% | 7.10 (5.13 to 9.84) | 17.5 days | PARTIAL |
| CZE, IT (CPV 48, 72) | 503 | 174 | 34.6% (30.6 to 38.9) | 34.6% | 3.5% | 9.70 (6.07 to 15.51) | 28 days | PARTIAL |
| PRT, IT (CPV 48, 72) | 438 | 89 | 20.3% (16.8 to 24.3) | 20.3% | 15.8% | 1.28 (0.96 to 1.70) | 22 days | PARTIAL |
| ESP, IT (CPV 48, 72) | 339 | 75 | 22.1% (18.0 to 26.8) | 22.1% | 4.8% | 4.52 (2.72 to 7.51) | 52 days | PROVEN |
| DEU, Transport (CPV 34, 60) | 1,148 | 247 | 21.5% (19.2 to 24.0) | 21.5% | 4.5% | 4.70 (3.53 to 6.26) | 21 days | PARTIAL |
| POL, Transport (CPV 34, 60) | 1,068 | 453 | 42.4% (39.5 to 45.4) | 42.4% | 8.9% | 4.74 (3.87 to 5.81) | 15 days | PARTIAL |
| ITA, Transport (CPV 34, 60) | 583 | 77 | 13.2% (10.7 to 16.2) | 13.2% | 6.3% | 2.09 (1.44 to 3.04) | 50 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| BGR, Transport (CPV 34, 60) | 499 | 167 | 33.5% (29.5 to 37.7) | 33.5% | 9.8% | 3.40 (2.54 to 4.55) | 27 days | PARTIAL |
| ESP, Transport (CPV 34, 60) | 488 | 136 | 27.9% (24.1 to 32.0) | 27.9% | 10.8% | 2.57 (1.92 to 3.44) | 57 days | PROVEN |
| POL, Energy (CPV 09, 65) | 407 | 129 | 31.7% (27.4 to 36.4) | 31.7% | 15.5% | 2.03 (1.56 to 2.65) | 19 days | PARTIAL |
| DEU, Energy (CPV 09, 65) | 188 | 29 | 15.4% (11.0 to 21.3) | 15.4% | 3.5% | 4.19 (1.89 to 9.31) | 12 days | PARTIAL |
| CZE, Energy (CPV 09, 65) | 150 | 57 | 38.0% (30.6 to 46.0) | 38.0% | 5.5% | 6.53 (3.33 to 12.80) | 14 days | PARTIAL |
| BGR, Energy (CPV 09, 65) | 120 | 34 | 28.3% (21.0 to 37.0) | 28.3% | 10.5% | 2.64 (1.47 to 4.73) | 10.5 days | PARTIAL |
| ESP, Energy (CPV 09, 65) | 113 | 31 | 27.4% (20.1 to 36.3) | 27.4% | 7.3% | 3.58 (1.78 to 7.21) | 41 days | PROVEN |
| ROU, Furniture (CPV 39) | 494 | 280 | 56.7% (52.3 to 61.0) | 56.7% | 10.0% | 5.62 (4.27 to 7.39) | 21 days | PARTIAL |
| POL, Furniture (CPV 39) | 360 | 140 | 38.9% (34.0 to 44.0) | 38.9% | 12.1% | 3.20 (2.35 to 4.34) | 16 days | PARTIAL |
| BGR, Furniture (CPV 39) | 244 | 92 | 37.7% (31.9 to 43.9) | 37.7% | 9.6% | 3.88 (2.57 to 5.88) | 23 days | PARTIAL |
| DEU, Furniture (CPV 39) | 231 | 31 | 13.4% (9.6 to 18.4) | 13.4% | 2.2% | 5.74 (2.36 to 13.96) | 19 days | PARTIAL |
| CZE, Furniture (CPV 39) | 219 | 101 | 46.1% (39.6 to 52.7) | 46.1% | 4.8% | 9.15 (5.07 to 16.52) | 18 days | PARTIAL |
| POL, Services | 4,276 | 1,870 | 43.7% (42.2 to 45.2) | 43.7% | 24.5% | 1.78 (1.67 to 1.90) | 29 days | PARTIAL |
| DEU, Services | 2,885 | 591 | 20.5% (19.1 to 22.0) | 20.5% | 7.8% | 2.63 (2.28 to 3.04) | 24 days | PARTIAL |
| ESP, Services | 2,274 | 732 | 32.2% (30.3 to 34.1) | 32.2% | 8.2% | 3.93 (3.38 to 4.57) | 44 days | PROVEN |
| ITA, Services | 2,247 | 305 | 13.6% (12.2 to 15.0) | 13.6% | 7.0% | 1.92 (1.60 to 2.31) | 41 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| FRA, Services | 1,639 | 294 | 17.9% (16.2 to 19.9) | 17.9% | 4.2% | 4.24 (3.29 to 5.46) | 19 days | PARTIAL |
| POL, Other goods | 1,903 | 692 | 36.4% (34.2 to 38.6) | 36.4% | 12.7% | 2.85 (2.50 to 3.25) | 25 days | PARTIAL |
| DEU, Other goods | 1,401 | 241 | 17.2% (15.3 to 19.3) | 17.2% | 3.2% | 5.27 (3.88 to 7.17) | 24 days | PARTIAL |
| CZE, Other goods | 1,219 | 399 | 32.7% (30.2 to 35.4) | 32.7% | 4.5% | 7.24 (5.53 to 9.48) | 24 days | PARTIAL |
| BGR, Other goods | 1,122 | 381 | 34.0% (31.2 to 36.8) | 34.0% | 12.1% | 2.80 (2.35 to 3.35) | 34 days | PROVEN |
| ROU, Other goods | 839 | 351 | 41.8% (38.5 to 45.2) | 41.8% | 6.6% | 6.25 (4.80 to 8.15) | 28 days | PARTIAL |

### Contract end date as a date: the same object, close to the stated end (`contract-end-same-object-timing`)

Rule: If an award notice states the contract's end date and no renewal, expect the same buyer's new call in the same CPV group (first 4 digits) with the same title start between 6 months before and 2 months after that date.

| Cell | Signals counted | Followed by a tender | Rate (95% interval) | Same buyers: after the signal | on a random day | Times better (interval) | Median lead | Verdict |
|---|---|---|---|---|---|---|---|---|
| All sectors | 60,453 | 19,522 | 32.3% (31.9 to 32.7) | 32.3% | 20.9% | 1.55 (1.52 to 1.58) | 267 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| Medical (CPV 33) | 14,184 | 7,042 | 49.6% (48.8 to 50.5) | 49.6% | 34.4% | 1.44 (1.40 to 1.48) | 257 days | PARTIAL |
| Laboratory (CPV 38) | 1,714 | 136 | 7.9% (6.8 to 9.3) | 7.9% | 7.3% | 1.09 (0.86 to 1.38) | 183.5 days | DEAD |
| Construction and design (CPV 45, 71) | 4,761 | 688 | 14.4% (13.5 to 15.5) | 14.4% | 13.7% | 1.05 (0.95 to 1.16) | 226 days | DEAD |
| IT (CPV 48, 72) | 2,718 | 383 | 14.1% (12.8 to 15.4) | 14.1% | 9.2% | 1.53 (1.32 to 1.78) | 277 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| Transport (CPV 34, 60) | 5,604 | 1,108 | 19.8% (18.8 to 20.8) | 19.8% | 13.1% | 1.51 (1.38 to 1.64) | 263 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| Energy (CPV 09, 65) | 2,398 | 1,143 | 47.7% (45.7 to 49.7) | 47.7% | 22.2% | 2.15 (1.97 to 2.34) | 291 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| Furniture (CPV 39) | 1,411 | 186 | 13.2% (11.5 to 15.0) | 13.2% | 7.8% | 1.68 (1.34 to 2.09) | 263 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| Services | 15,906 | 5,852 | 36.8% (36.0 to 37.5) | 36.8% | 22.7% | 1.62 (1.57 to 1.68) | 273 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| Other goods | 11,757 | 2,984 | 25.4% (24.6 to 26.2) | 25.4% | 14.5% | 1.75 (1.66 to 1.85) | 263 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| POL | 22,477 | 11,039 | 49.1% (48.5 to 49.8) | 49.1% | 31.7% | 1.55 (1.51 to 1.58) | 266 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| ROU | 8,281 | 3,123 | 37.7% (36.7 to 38.8) | 37.7% | 21.4% | 1.76 (1.68 to 1.85) | 251 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| DEU | 7,297 | 828 | 11.3% (10.6 to 12.1) | 11.3% | 9.4% | 1.21 (1.10 to 1.33) | 288 days | PARTIAL |
| BGR | 4,717 | 2,117 | 44.9% (43.5 to 46.3) | 44.9% | 31.0% | 1.45 (1.37 to 1.52) | 274 days | PARTIAL |
| CZE | 3,886 | 599 | 15.4% (14.3 to 16.6) | 15.4% | 10.5% | 1.47 (1.31 to 1.66) | 237 days | PARTIAL |
| FRA | 2,378 | 131 | 5.5% (4.7 to 6.5) | 5.5% | 4.9% | 1.13 (0.89 to 1.45) | 230 days | DEAD |
| ESP | 1,993 | 277 | 13.9% (12.4 to 15.5) | 13.9% | 11.6% | 1.20 (1.02 to 1.41) | 273 days | PARTIAL |
| SVN | 1,189 | 285 | 24.0% (21.6 to 26.5) | 24.0% | 11.6% | 2.06 (1.71 to 2.49) | 305 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| HUN | 1,185 | 244 | 20.6% (18.4 to 23.0) | 20.6% | 10.3% | 1.99 (1.62 to 2.43) | 282.5 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| GRC | 986 | 125 | 12.7% (10.7 to 14.9) | 12.7% | 6.4% | 1.97 (1.47 to 2.62) | 254 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| SWE | 942 | 26 | 2.8% (1.9 to 4.0) | 2.8% | 3.5% | 0.80 (0.48 to 1.32) | 215 days | DEAD |
| PRT | 898 | 186 | 20.7% (18.2 to 23.5) | 20.7% | 16.1% | 1.28 (1.05 to 1.56) | 215.5 days | PARTIAL |
| ISL | 21 | not run |  |  |  |  |  | too few |
| MDA | 15 | not run |  |  |  |  |  | too few |
| LUX | 14 | not run |  |  |  |  |  | too few |
| SRB | 11 | not run |  |  |  |  |  | too few |
| BIH | 9 | not run |  |  |  |  |  | too few |
| MNE | 9 | not run |  |  |  |  |  | too few |
| TUN | 7 | not run |  |  |  |  |  | too few |
| IRL | 6 | not run |  |  |  |  |  | too few |
| GBR | 5 | not run |  |  |  |  |  | too few |
| POL, Medical (CPV 33) | 9,066 | 4,923 | 54.3% (53.3 to 55.3) | 54.3% | 37.6% | 1.44 (1.40 to 1.49) | 255 days | PARTIAL |
| ROU, Medical (CPV 33) | 1,682 | 810 | 48.2% (45.8 to 50.5) | 48.2% | 27.9% | 1.73 (1.57 to 1.89) | 273 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| BGR, Medical (CPV 33) | 1,541 | 993 | 64.4% (62.0 to 66.8) | 64.4% | 51.0% | 1.26 (1.19 to 1.34) | 246 days | PARTIAL |
| CZE, Medical (CPV 33) | 304 | 57 | 18.8% (14.8 to 23.5) | 18.8% | 15.2% | 1.23 (0.87 to 1.76) | 535 days | PARTIAL |
| ESP, Medical (CPV 33) | 279 | 37 | 13.3% (9.8 to 17.7) | 13.3% | 14.0% | 0.95 (0.63 to 1.43) | 223 days | DEAD |
| POL, Laboratory (CPV 38) | 343 | 53 | 15.4% (12.0 to 19.7) | 15.4% | 12.3% | 1.26 (0.86 to 1.83) | 242 days | PARTIAL |
| CZE, Laboratory (CPV 38) | 247 | 9 | 3.6% (1.9 to 6.8) | 3.6% | 3.3% | 1.11 (0.45 to 2.74) | 120 days | PARTIAL |
| ROU, Laboratory (CPV 38) | 222 | 26 | 11.7% (8.1 to 16.6) | 11.7% | 6.3% | 1.84 (0.99 to 3.39) | 65.5 days | PARTIAL |
| DEU, Laboratory (CPV 38) | 176 | 3 | 1.7% (0.6 to 4.9) | 1.7% | 3.2% | 0.57 (0.16 to 2.08) | 40 days | DEAD |
| BGR, Laboratory (CPV 38) | 104 | 27 | 26.0% (18.5 to 35.1) | 26.0% | 26.3% | 0.99 (0.63 to 1.55) | 208 days | PARTIAL |
| DEU, Construction and design (CPV 45, 71) | 1,597 | 69 | 4.3% (3.4 to 5.4) | 4.3% | 6.5% | 0.67 (0.50 to 0.90) | 349 days | DEAD |
| POL, Construction and design (CPV 45, 71) | 624 | 210 | 33.7% (30.1 to 37.5) | 33.7% | 31.1% | 1.08 (0.92 to 1.27) | 202.5 days | DEAD |
| BGR, Construction and design (CPV 45, 71) | 532 | 200 | 37.6% (33.6 to 41.8) | 37.6% | 25.3% | 1.48 (1.24 to 1.78) | 197 days | PARTIAL |
| CZE, Construction and design (CPV 45, 71) | 454 | 67 | 14.8% (11.8 to 18.3) | 14.8% | 15.5% | 0.95 (0.70 to 1.30) | 211 days | DEAD |
| FRA, Construction and design (CPV 45, 71) | 349 | 18 | 5.2% (3.3 to 8.0) | 5.2% | 6.2% | 0.84 (0.46 to 1.53) | 237.5 days | PARTIAL |
| POL, IT (CPV 48, 72) | 513 | 120 | 23.4% (19.9 to 27.2) | 23.4% | 11.0% | 2.12 (1.59 to 2.84) | 300 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| ROU, IT (CPV 48, 72) | 381 | 44 | 11.6% (8.7 to 15.2) | 11.6% | 5.5% | 2.09 (1.27 to 3.44) | 266 days | PARTIAL |
| DEU, IT (CPV 48, 72) | 350 | 23 | 6.6% (4.4 to 9.7) | 6.6% | 7.0% | 0.94 (0.54 to 1.61) | 303 days | PARTIAL |
| ESP, IT (CPV 48, 72) | 240 | 11 | 4.6% (2.6 to 8.0) | 4.6% | 5.2% | 0.89 (0.41 to 1.93) | 273 days | PARTIAL |
| CZE, IT (CPV 48, 72) | 229 | 30 | 13.1% (9.3 to 18.1) | 13.1% | 3.9% | 3.23 (1.59 to 6.54) | 177.5 days | PARTIAL |
| POL, Transport (CPV 34, 60) | 1,410 | 377 | 26.7% (24.5 to 29.1) | 26.7% | 17.2% | 1.56 (1.35 to 1.80) | 264 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| DEU, Transport (CPV 34, 60) | 981 | 98 | 10.0% (8.3 to 12.0) | 10.0% | 8.4% | 1.19 (0.90 to 1.57) | 254 days | PARTIAL |
| ROU, Transport (CPV 34, 60) | 776 | 264 | 34.0% (30.8 to 37.4) | 34.0% | 18.7% | 1.81 (1.52 to 2.16) | 267 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| CZE, Transport (CPV 34, 60) | 530 | 98 | 18.5% (15.4 to 22.0) | 18.5% | 13.4% | 1.38 (1.04 to 1.82) | 190 days | PARTIAL |
| BGR, Transport (CPV 34, 60) | 355 | 92 | 25.9% (21.6 to 30.7) | 25.9% | 17.3% | 1.49 (1.12 to 1.98) | 289.5 days | PARTIAL |
| POL, Energy (CPV 09, 65) | 1,138 | 684 | 60.1% (57.2 to 62.9) | 60.1% | 27.0% | 2.23 (2.00 to 2.48) | 291 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| ROU, Energy (CPV 09, 65) | 360 | 156 | 43.3% (38.3 to 48.5) | 43.3% | 22.5% | 1.92 (1.53 to 2.40) | 280 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| BGR, Energy (CPV 09, 65) | 216 | 141 | 65.3% (58.7 to 71.3) | 65.3% | 30.9% | 2.11 (1.69 to 2.63) | 306 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| CZE, Energy (CPV 09, 65) | 127 | 14 | 11.0% (6.7 to 17.7) | 11.0% | 5.0% | 2.13 (0.89 to 5.12) | 279.5 days | PARTIAL |
| DEU, Energy (CPV 09, 65) | 110 | 23 | 20.9% (14.4 to 29.4) | 20.9% | 10.8% | 1.91 (1.01 to 3.60) | 294 days | PARTIAL |
| ROU, Furniture (CPV 39) | 273 | 47 | 17.2% (13.2 to 22.1) | 17.2% | 8.4% | 2.03 (1.27 to 3.24) | 290 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| POL, Furniture (CPV 39) | 248 | 71 | 28.6% (23.4 to 34.5) | 28.6% | 15.7% | 1.81 (1.28 to 2.56) | 274 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| DEU, Furniture (CPV 39) | 171 | 9 | 5.3% (2.8 to 9.7) | 5.3% | 4.4% | 1.19 (0.48 to 2.97) | 279 days | PARTIAL |
| CZE, Furniture (CPV 39) | 151 | 16 | 10.6% (6.6 to 16.5) | 10.6% | 5.8% | 1.78 (0.82 to 3.85) | 199.5 days | PARTIAL |
| BGR, Furniture (CPV 39) | 115 | 20 | 17.4% (11.6 to 25.3) | 17.4% | 12.1% | 1.43 (0.76 to 2.66) | 336 days | PARTIAL |
| POL, Services | 6,276 | 3,511 | 55.9% (54.7 to 57.2) | 55.9% | 33.6% | 1.67 (1.60 to 1.74) | 270 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| DEU, Services | 2,657 | 489 | 18.4% (17.0 to 19.9) | 18.4% | 14.5% | 1.27 (1.13 to 1.44) | 296 days | PARTIAL |
| ROU, Services | 1,734 | 927 | 53.5% (51.1 to 55.8) | 53.5% | 33.1% | 1.61 (1.49 to 1.75) | 236 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| FRA, Services | 992 | 53 | 5.3% (4.1 to 6.9) | 5.3% | 4.7% | 1.14 (0.78 to 1.67) | 232 days | PARTIAL |
| BGR, Services | 767 | 274 | 35.7% (32.4 to 39.2) | 35.7% | 21.1% | 1.69 (1.43 to 2.00) | 309.5 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| POL, Other goods | 2,859 | 1,090 | 38.1% (36.4 to 39.9) | 38.1% | 23.4% | 1.63 (1.50 to 1.77) | 262 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| ROU, Other goods | 2,736 | 824 | 30.1% (28.4 to 31.9) | 30.1% | 15.4% | 1.95 (1.76 to 2.16) | 242 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| CZE, Other goods | 1,247 | 184 | 14.8% (12.9 to 16.8) | 14.8% | 9.3% | 1.58 (1.27 to 1.96) | 232 days | PARTIAL |
| DEU, Other goods | 997 | 89 | 8.9% (7.3 to 10.9) | 8.9% | 5.8% | 1.55 (1.12 to 2.13) | 268 days | PARTIAL |
| BGR, Other goods | 937 | 347 | 37.0% (34.0 to 40.2) | 37.0% | 21.2% | 1.74 (1.50 to 2.02) | 293 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |

### Contract end date, and the same object comes back (`contract-end-same-object`)

Rule: If an award notice states the contract's end date, expect the same buyer's new call in the same CPV group (first 4 digits) with the same title start between 12 months before and 3 months after that date.

| Cell | Signals counted | Followed by a tender | Rate (95% interval) | Same buyers: after the signal | on a random day | Times better (interval) | Median lead | Verdict |
|---|---|---|---|---|---|---|---|---|
| All sectors | 56,455 | 20,494 | 36.3% (35.9 to 36.7) | 36.3% | 27.3% | 1.33 (1.31 to 1.35) | 241 days | PARTIAL |
| Medical (CPV 33) | 13,037 | 7,179 | 55.1% (54.2 to 55.9) | 55.2% | 42.2% | 1.31 (1.28 to 1.34) | 194 days | PARTIAL |
| Laboratory (CPV 38) | 1,633 | 159 | 9.7% (8.4 to 11.3) | 9.7% | 7.6% | 1.29 (1.03 to 1.61) | 120 days | PARTIAL |
| Construction and design (CPV 45, 71) | 4,423 | 771 | 17.4% (16.3 to 18.6) | 17.4% | 14.6% | 1.19 (1.08 to 1.31) | 120 days | PARTIAL |
| IT (CPV 48, 72) | 2,533 | 441 | 17.4% (16.0 to 18.9) | 17.4% | 11.6% | 1.51 (1.31 to 1.73) | 248 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| Transport (CPV 34, 60) | 5,265 | 1,199 | 22.8% (21.7 to 23.9) | 22.7% | 17.0% | 1.34 (1.24 to 1.44) | 239 days | PARTIAL |
| Energy (CPV 09, 65) | 2,273 | 1,209 | 53.2% (51.1 to 55.2) | 53.2% | 37.2% | 1.43 (1.34 to 1.53) | 286 days | PARTIAL |
| Furniture (CPV 39) | 1,312 | 210 | 16.0% (14.1 to 18.1) | 16.0% | 9.9% | 1.61 (1.31 to 1.98) | 204 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| Services | 14,929 | 6,169 | 41.3% (40.5 to 42.1) | 41.2% | 31.0% | 1.33 (1.29 to 1.38) | 259 days | PARTIAL |
| Other goods | 11,050 | 3,157 | 28.6% (27.7 to 29.4) | 28.5% | 20.9% | 1.37 (1.30 to 1.43) | 252 days | PARTIAL |
| POL | 21,258 | 11,394 | 53.6% (52.9 to 54.3) | 53.6% | 40.9% | 1.31 (1.28 to 1.34) | 246 days | PARTIAL |
| ROU | 7,595 | 3,126 | 41.2% (40.1 to 42.3) | 41.2% | 27.7% | 1.48 (1.42 to 1.55) | 212 days | PARTIAL |
| DEU | 6,849 | 1,096 | 16.0% (15.2 to 16.9) | 15.9% | 12.3% | 1.29 (1.19 to 1.40) | 232 days | PARTIAL |
| BGR | 4,329 | 2,215 | 51.2% (49.7 to 52.6) | 51.2% | 40.1% | 1.27 (1.22 to 1.34) | 238 days | PARTIAL |
| CZE | 3,609 | 624 | 17.3% (16.1 to 18.6) | 17.3% | 13.5% | 1.28 (1.15 to 1.43) | 196 days | PARTIAL |
| FRA | 2,215 | 154 | 7.0% (6.0 to 8.1) | 7.0% | 6.3% | 1.10 (0.89 to 1.38) | 199.5 days | DEAD |
| ESP | 1,790 | 319 | 17.8% (16.1 to 19.7) | 17.8% | 13.8% | 1.30 (1.11 to 1.51) | 203 days | PARTIAL |
| HUN | 1,135 | 271 | 23.9% (21.5 to 26.4) | 23.9% | 16.0% | 1.49 (1.26 to 1.77) | 279 days | PARTIAL |
| SVN | 1,086 | 279 | 25.7% (23.2 to 28.4) | 25.7% | 17.1% | 1.50 (1.27 to 1.77) | 289 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| GRC | 913 | 135 | 14.8% (12.6 to 17.2) | 14.8% | 9.6% | 1.53 (1.19 to 1.97) | 252 days | PARTIAL |
| SWE | 882 | 40 | 4.5% (3.4 to 6.1) | 4.5% | 4.8% | 0.94 (0.62 to 1.44) | 209 days | DEAD |
| NLD | 355 | 11 | 3.1% (1.7 to 5.5) | 3.1% | 5.5% | 0.57 (0.28 to 1.16) | 296 days | DEAD |
| LUX | 18 | not run |  |  |  |  |  | too few |
| MDA | 15 | not run |  |  |  |  |  | too few |
| SRB | 11 | not run |  |  |  |  |  | too few |
| BIH | 9 | not run |  |  |  |  |  | too few |
| MNE | 9 | not run |  |  |  |  |  | too few |
| TUN | 7 | not run |  |  |  |  |  | too few |
| GBR | 6 | not run |  |  |  |  |  | too few |
| IRL | 6 | not run |  |  |  |  |  | too few |
| LIE | 6 | not run |  |  |  |  |  | too few |
| POL, Medical (CPV 33) | 8,440 | 4,980 | 59.0% (58.0 to 60.1) | 59.0% | 45.9% | 1.29 (1.25 to 1.32) | 192.5 days | PARTIAL |
| ROU, Medical (CPV 33) | 1,464 | 775 | 52.9% (50.4 to 55.5) | 52.9% | 34.1% | 1.55 (1.42 to 1.69) | 213 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| BGR, Medical (CPV 33) | 1,405 | 991 | 70.5% (68.1 to 72.9) | 70.5% | 62.9% | 1.12 (1.06 to 1.18) | 160 days | PARTIAL |
| CZE, Medical (CPV 33) | 258 | 48 | 18.6% (14.3 to 23.8) | 18.6% | 15.0% | 1.23 (0.84 to 1.81) | 378.5 days | PARTIAL |
| ESP, Medical (CPV 33) | 248 | 41 | 16.5% (12.4 to 21.7) | 16.5% | 15.6% | 1.06 (0.71 to 1.58) | 116 days | PARTIAL |
| POL, Laboratory (CPV 38) | 326 | 55 | 16.9% (13.2 to 21.3) | 16.9% | 12.1% | 1.39 (0.95 to 2.02) | 118 days | PARTIAL |
| CZE, Laboratory (CPV 38) | 235 | 11 | 4.7% (2.6 to 8.2) | 4.7% | 2.4% | 1.87 (0.71 to 4.89) | 132 days | PARTIAL |
| ROU, Laboratory (CPV 38) | 213 | 31 | 14.5% (10.4 to 19.9) | 14.5% | 6.0% | 2.37 (1.29 to 4.38) | 78 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| DEU, Laboratory (CPV 38) | 167 | 6 | 3.6% (1.7 to 7.6) | 3.6% | 2.9% | 1.21 (0.39 to 3.72) | 149.5 days | PARTIAL |
| FRA, Laboratory (CPV 38) | 83 | 2 | 2.4% (0.7 to 8.4) | 2.4% | 5.7% | 0.48 (0.11 to 2.08) | 193 days | PARTIAL |
| DEU, Construction and design (CPV 45, 71) | 1,507 | 86 | 5.7% (4.6 to 7.0) | 5.7% | 7.8% | 0.73 (0.56 to 0.95) | 219.5 days | DEAD |
| POL, Construction and design (CPV 45, 71) | 572 | 231 | 40.4% (36.4 to 44.5) | 40.4% | 33.1% | 1.22 (1.05 to 1.42) | 109 days | PARTIAL |
| BGR, Construction and design (CPV 45, 71) | 495 | 226 | 45.7% (41.3 to 50.1) | 45.7% | 22.7% | 2.00 (1.66 to 2.42) | 93 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| CZE, Construction and design (CPV 45, 71) | 424 | 77 | 18.2% (14.8 to 22.1) | 18.2% | 17.1% | 1.06 (0.80 to 1.42) | 59 days | DEAD |
| FRA, Construction and design (CPV 45, 71) | 312 | 21 | 6.7% (4.4 to 10.1) | 6.7% | 7.4% | 0.91 (0.52 to 1.59) | 148 days | PARTIAL |
| POL, IT (CPV 48, 72) | 476 | 130 | 27.3% (23.5 to 31.5) | 27.3% | 16.2% | 1.69 (1.31 to 2.17) | 288 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| ROU, IT (CPV 48, 72) | 356 | 53 | 14.9% (11.6 to 19.0) | 14.9% | 6.3% | 2.35 (1.47 to 3.74) | 258 days | PARTIAL |
| DEU, IT (CPV 48, 72) | 329 | 31 | 9.4% (6.7 to 13.1) | 9.4% | 10.2% | 0.92 (0.58 to 1.46) | 299 days | DEAD |
| CZE, IT (CPV 48, 72) | 220 | 33 | 15.0% (10.9 to 20.3) | 15.0% | 5.7% | 2.58 (1.40 to 4.76) | 177 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| ESP, IT (CPV 48, 72) | 218 | 13 | 6.0% (3.5 to 9.9) | 6.0% | 6.1% | 0.98 (0.47 to 2.04) | 365 days | PARTIAL |
| POL, Transport (CPV 34, 60) | 1,335 | 406 | 30.4% (28.0 to 32.9) | 30.4% | 21.6% | 1.41 (1.24 to 1.61) | 254 days | PARTIAL |
| DEU, Transport (CPV 34, 60) | 927 | 125 | 13.5% (11.4 to 15.8) | 13.5% | 11.1% | 1.22 (0.96 to 1.56) | 239 days | PARTIAL |
| ROU, Transport (CPV 34, 60) | 743 | 266 | 35.8% (32.4 to 39.3) | 35.8% | 24.8% | 1.44 (1.23 to 1.69) | 223 days | PARTIAL |
| CZE, Transport (CPV 34, 60) | 502 | 102 | 20.3% (17.0 to 24.1) | 20.3% | 16.7% | 1.21 (0.94 to 1.57) | 125.5 days | PARTIAL |
| FRA, Transport (CPV 34, 60) | 225 | 10 | 4.4% (2.4 to 8.0) | 4.4% | 5.2% | 0.87 (0.39 to 1.94) | 172 days | PARTIAL |
| POL, Energy (CPV 09, 65) | 1,099 | 704 | 64.1% (61.2 to 66.8) | 64.1% | 44.0% | 1.46 (1.34 to 1.58) | 286 days | PARTIAL |
| ROU, Energy (CPV 09, 65) | 345 | 167 | 48.4% (43.2 to 53.7) | 48.4% | 35.5% | 1.36 (1.14 to 1.63) | 280 days | PARTIAL |
| BGR, Energy (CPV 09, 65) | 193 | 144 | 74.6% (68.0 to 80.2) | 74.6% | 58.6% | 1.27 (1.10 to 1.47) | 294 days | PARTIAL |
| CZE, Energy (CPV 09, 65) | 105 | 17 | 16.2% (10.4 to 24.4) | 16.2% | 7.8% | 2.01 (0.93 to 4.32) | 228 days | PARTIAL |
| DEU, Energy (CPV 09, 65) | 105 | 31 | 29.5% (21.6 to 38.9) | 29.5% | 15.4% | 1.88 (1.11 to 3.20) | 246 days | PARTIAL |
| ROU, Furniture (CPV 39) | 251 | 43 | 17.1% (13.0 to 22.3) | 17.1% | 8.8% | 1.92 (1.19 to 3.09) | 213 days | PARTIAL |
| POL, Furniture (CPV 39) | 234 | 80 | 34.2% (28.4 to 40.5) | 34.2% | 21.6% | 1.58 (1.17 to 2.13) | 202 days | PARTIAL |
| DEU, Furniture (CPV 39) | 152 | 9 | 5.9% (3.1 to 10.9) | 5.9% | 4.9% | 1.19 (0.48 to 2.96) | 267 days | PARTIAL |
| CZE, Furniture (CPV 39) | 145 | 17 | 11.7% (7.4 to 18.0) | 11.7% | 7.6% | 1.51 (0.75 to 3.06) | 246 days | PARTIAL |
| FRA, Furniture (CPV 39) | 100 | 7 | 7.0% (3.4 to 13.8) | 7.0% | 5.6% | 1.23 (0.44 to 3.47) | 197 days | PARTIAL |
| POL, Services | 6,021 | 3,646 | 60.6% (59.3 to 61.8) | 60.6% | 45.9% | 1.32 (1.28 to 1.37) | 262 days | PARTIAL |
| DEU, Services | 2,486 | 565 | 22.7% (21.1 to 24.4) | 22.7% | 19.8% | 1.15 (1.03 to 1.28) | 255 days | PARTIAL |
| ROU, Services | 1,584 | 940 | 59.3% (56.9 to 61.7) | 59.3% | 41.9% | 1.42 (1.32 to 1.52) | 183 days | PARTIAL |
| FRA, Services | 930 | 67 | 7.2% (5.7 to 9.0) | 7.2% | 6.3% | 1.14 (0.81 to 1.59) | 205 days | PARTIAL |
| ESP, Services | 623 | 96 | 15.4% (12.8 to 18.5) | 15.4% | 11.0% | 1.40 (1.05 to 1.87) | 242.5 days | PARTIAL |
| POL, Other goods | 2,755 | 1,162 | 42.2% (40.4 to 44.0) | 42.2% | 32.4% | 1.30 (1.22 to 1.40) | 253 days | PARTIAL |
| ROU, Other goods | 2,539 | 834 | 32.9% (31.1 to 34.7) | 32.9% | 22.6% | 1.46 (1.33 to 1.59) | 229 days | PARTIAL |
| CZE, Other goods | 1,171 | 202 | 17.2% (15.2 to 19.5) | 17.2% | 12.7% | 1.36 (1.11 to 1.65) | 229.5 days | PARTIAL |
| DEU, Other goods | 935 | 104 | 11.1% (9.3 to 13.3) | 11.1% | 7.8% | 1.43 (1.07 to 1.89) | 259.5 days | PARTIAL |
| FRA, Other goods | 408 | 37 | 9.1% (6.7 to 12.2) | 9.1% | 7.0% | 1.29 (0.81 to 2.05) | 215 days | PARTIAL |

### Italy: project code (CUP) registered for a services project of EUR 216,000 or more (`it-cup-services`)

Rule: If a project code for a services project of EUR 216,000 or more appears in OpenCUP, expect a tender lot under a non-direct procedure (ANAC register) or a TED contract notice quoting the same CUP within 540 days of the code being public.

| Cell | Signals counted | Followed by a tender | Rate (95% interval) | Same buyers: after the signal | on a random day | Times better (interval) | Median lead | Verdict |
|---|---|---|---|---|---|---|---|---|
| All sectors | 21,262 | 1,777 | 8.4% (8.0 to 8.7) | 76.9% | 36.7% | 2.10 (2.05 to 2.14) * | 112 days | PARTIAL |
| Medical (CPV 33) | 21,262 | 39 | 0.2% (0.1 to 0.2) | 26.7% | 22.7% | 1.17 (1.13 to 1.22) * | 302 days | PARTIAL |
| Laboratory (CPV 38) | 21,262 | 66 | 0.3% (0.2 to 0.4) | 24.9% | 20.3% | 1.23 (1.18 to 1.28) * | 233.5 days | PARTIAL |
| Construction and design (CPV 45, 71) | 21,262 | 282 | 1.3% (1.2 to 1.5) | 57.2% | 24.7% | 2.32 (2.26 to 2.39) * | 221 days | PARTIAL |
| IT (CPV 48, 72) | 21,262 | 175 | 0.8% (0.7 to 0.9) | 43.3% | 18.6% | 2.33 (2.25 to 2.42) * | 243 days | PARTIAL |
| Transport (CPV 34, 60) | 21,262 | 62 | 0.3% (0.2 to 0.4) | 34.5% | 26.4% | 1.30 (1.26 to 1.35) * | 53 days | PARTIAL |
| Energy (CPV 09, 65) | 17,683 | 9 | 0.1% (0.0 to 0.1) |  |  | not measurable | 99 days | PARTIAL |
| Furniture (CPV 39) | 21,262 | 15 | 0.1% (0.0 to 0.1) | 27.2% | 20.4% | 1.33 (1.28 to 1.39) * | 183 days | PARTIAL |
| Services | 21,262 | 1,113 | 5.2% (4.9 to 5.5) | 72.6% | 62.5% | 1.16 (1.14 to 1.18) * | 75 days | PARTIAL |
| Other goods | 21,262 | 82 | 0.4% (0.3 to 0.5) | 52.6% | 44.0% | 1.20 (1.17 to 1.22) * | 288.5 days | PARTIAL |

### A medical tender ends with no winner (`cancelled-tenders-medical`)

Rule: If a buyer's medical result notice (CPV 33) reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) within 180 days.

| Cell | Signals counted | Followed by a tender | Rate (95% interval) | Same buyers: after the signal | on a random day | Times better (interval) | Median lead | Verdict |
|---|---|---|---|---|---|---|---|---|
| All sectors | 6,959 | 5,350 | 76.9% (75.9 to 77.8) | 76.9% | 59.9% | 1.28 (1.25 to 1.31) | 17 days | PARTIAL |
| Medical (CPV 33) | 6,959 | 5,350 | 76.9% (75.9 to 77.8) | 76.9% | 59.8% | 1.28 (1.26 to 1.32) | 17 days | PARTIAL |
| Laboratory (CPV 38) | 0 | not run |  |  |  |  |  | too few |
| Construction and design (CPV 45, 71) | 0 | not run |  |  |  |  |  | too few |
| IT (CPV 48, 72) | 0 | not run |  |  |  |  |  | too few |
| Transport (CPV 34, 60) | 0 | not run |  |  |  |  |  | too few |
| Energy (CPV 09, 65) | 0 | not run |  |  |  |  |  | too few |
| Furniture (CPV 39) | 0 | not run |  |  |  |  |  | too few |
| Services | 0 | not run |  |  |  |  |  | too few |
| Other goods | 0 | not run |  |  |  |  |  | too few |
| POL | 1,782 | 1,585 | 88.9% (87.4 to 90.3) | 88.9% | 75.9% | 1.17 (1.14 to 1.21) | 11 days | DEAD |
| ITA | 1,469 | 1,023 | 69.6% (67.2 to 71.9) | 69.6% | 38.0% | 1.83 (1.70 to 1.97) | 25 days | PARTIAL |
| BGR | 851 | 576 | 67.7% (64.5 to 70.7) | 67.7% | 66.2% | 1.02 (0.96 to 1.09) | 24 days | DEAD |
| CZE | 683 | 521 | 76.3% (73.0 to 79.3) | 76.3% | 67.5% | 1.13 (1.06 to 1.21) | 11 days | DEAD |
| ROU | 328 | 234 | 71.3% (66.2 to 76.0) | 71.3% | 56.5% | 1.26 (1.12 to 1.42) | 41 days | PARTIAL |
| LTU | 229 | 186 | 81.2% (75.7 to 85.8) | 81.2% | 55.2% | 1.47 (1.29 to 1.68) | 11 days | PARTIAL |
| ESP | 221 | 151 | 68.3% (61.9 to 74.1) | 68.3% | 56.4% | 1.21 (1.05 to 1.40) | 24 days | PARTIAL |
| AUT | 28 | not run |  |  |  |  |  | too few |
| GRC | 28 | not run |  |  |  |  |  | too few |
| NLD | 27 | not run |  |  |  |  |  | too few |
| CYP | 16 | not run |  |  |  |  |  | too few |
| HRV | 7 | not run |  |  |  |  |  | too few |
| IRL | 7 | not run |  |  |  |  |  | too few |
| POL, Medical (CPV 33) | 1,782 | 1,585 | 88.9% (87.4 to 90.3) | 88.9% | 75.9% | 1.17 (1.14 to 1.21) | 11 days | DEAD |
| ITA, Medical (CPV 33) | 1,469 | 1,023 | 69.6% (67.2 to 71.9) | 69.6% | 37.7% | 1.85 (1.72 to 1.99) | 25 days | PARTIAL |
| BGR, Medical (CPV 33) | 851 | 576 | 67.7% (64.5 to 70.7) | 67.7% | 66.1% | 1.02 (0.96 to 1.09) | 24 days | DEAD |
| CZE, Medical (CPV 33) | 683 | 521 | 76.3% (73.0 to 79.3) | 76.3% | 68.0% | 1.12 (1.05 to 1.20) | 11 days | DEAD |
| ROU, Medical (CPV 33) | 328 | 234 | 71.3% (66.2 to 76.0) | 71.3% | 57.0% | 1.25 (1.11 to 1.40) | 41 days | PARTIAL |

### Hospital building works, then imaging equipment (`hospital-building-works-then-imaging`)

Rule: If a buyer tenders construction of a health building, expect an imaging equipment call (CPV 3311) from the same buyer within 730 days.

| Cell | Signals counted | Followed by a tender | Rate (95% interval) | Same buyers: after the signal | on a random day | Times better (interval) | Median lead | Verdict |
|---|---|---|---|---|---|---|---|---|
| All sectors | 6,155 | 1,936 | 31.4% (30.3 to 32.6) | 31.3% | 28.0% | 1.11 (1.05 to 1.19) | 148 days | PARTIAL |
| Medical (CPV 33) | 6,155 | 1,936 | 31.4% (30.3 to 32.6) | 31.3% | 27.8% | 1.12 (1.06 to 1.20) | 148 days | PARTIAL |
| DEU | 2,555 | 890 | 34.8% (33.0 to 36.7) | 34.0% | 26.4% | 1.29 (1.18 to 1.41) | 238 days | PARTIAL |
| POL | 456 | 325 | 71.3% (67.0 to 75.2) | 71.3% | 69.5% | 1.03 (0.94 to 1.12) | 55 days | DEAD |
| FRA | 381 | 19 | 5.0% (3.2 to 7.7) | 5.2% | 5.4% | 0.96 (0.51 to 1.81) | 330 days | PARTIAL |
| CHE | 370 | 30 | 8.1% (5.7 to 11.3) | 9.0% | 9.0% | 1.00 (0.62 to 1.61) | 318 days | PARTIAL |
| CZE | 289 | 122 | 42.2% (36.7 to 48.0) | 39.4% | 45.2% | 0.87 (0.71 to 1.07) | 54.5 days | DEAD |
| ESP | 228 | 63 | 27.6% (22.2 to 33.8) | 28.6% | 17.8% | 1.60 (1.10 to 2.33) | 121 days | PARTIAL |
| SWE | 209 | 44 | 21.1% (16.1 to 27.1) | 19.7% | 19.7% | 1.00 (0.66 to 1.52) | 137 days | PARTIAL |
| NOR | 191 | 56 | 29.3% (23.3 to 36.1) | 27.9% | 20.4% | 1.36 (0.94 to 1.99) | 79.5 days | PARTIAL |
| ROU | 191 | 42 | 22.0% (16.7 to 28.4) | 21.7% | 19.3% | 1.12 (0.74 to 1.69) | 214 days | PARTIAL |
| IRL | 180 | 86 | 47.8% (40.6 to 55.0) | 48.8% | 49.6% | 0.98 (0.79 to 1.23) | 144 days | DEAD |
| GRC | 20 | not run |  |  |  |  |  | too few |
| TUR | 14 | not run |  |  |  |  |  | too few |
| ISL | 7 | not run |  |  |  |  |  | too few |
| DEU, Medical (CPV 33) | 2,555 | 890 | 34.8% (33.0 to 36.7) | 34.4% | 26.2% | 1.31 (1.20 to 1.44) | 238 days | PARTIAL |
| POL, Medical (CPV 33) | 456 | 325 | 71.3% (67.0 to 75.2) | 72.5% | 68.1% | 1.06 (0.97 to 1.16) | 55 days | DEAD |
| FRA, Medical (CPV 33) | 381 | 19 | 5.0% (3.2 to 7.7) | 4.9% | 4.8% | 1.02 (0.52 to 1.99) | 330 days | PARTIAL |
| CZE, Medical (CPV 33) | 289 | 122 | 42.2% (36.7 to 48.0) | 41.1% | 46.2% | 0.89 (0.74 to 1.08) | 54.5 days | DEAD |
| ROU, Medical (CPV 33) | 191 | 42 | 22.0% (16.7 to 28.4) | 21.6% | 19.8% | 1.09 (0.72 to 1.65) | 214 days | PARTIAL |

Does not apply (outside the rule's own CPV filter): lab, construction, it, transport, energy, furniture, services, other.

### A tender ends with no winner, all sectors (`cancelled-tenders`)

Rule: If a buyer's result notice reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) within 180 days.

| Cell | Signals counted | Followed by a tender | Rate (95% interval) | Same buyers: after the signal | on a random day | Times better (interval) | Median lead | Verdict |
|---|---|---|---|---|---|---|---|---|
| All sectors | 6,000 | 3,485 | 58.1% (56.8 to 59.3) | 58.1% | 33.6% | 1.73 (1.66 to 1.80) | 21 days | PARTIAL |
| Medical (CPV 33) | 860 | 653 | 75.9% (73.0 to 78.7) | 75.9% | 59.9% | 1.27 (1.19 to 1.35) | 16 days | PARTIAL |
| Laboratory (CPV 38) | 167 | 122 | 73.0% (65.9 to 79.2) | 73.0% | 46.7% | 1.56 (1.30 to 1.88) | 19 days | PARTIAL |
| Construction and design (CPV 45, 71) | 1,203 | 773 | 64.3% (61.5 to 66.9) | 64.3% | 37.0% | 1.74 (1.60 to 1.89) | 15 days | PARTIAL |
| IT (CPV 48, 72) | 415 | 249 | 60.0% (55.2 to 64.6) | 60.0% | 30.0% | 2.00 (1.69 to 2.36) | 28 days | PARTIAL |
| Transport (CPV 34, 60) | 536 | 277 | 51.7% (47.4 to 55.9) | 51.7% | 27.3% | 1.89 (1.61 to 2.22) | 23 days | PARTIAL |
| Energy (CPV 09, 65) | 115 | 41 | 35.6% (27.5 to 44.7) | 35.6% | 14.2% | 2.46 (1.49 to 4.07) | 25 days | PARTIAL |
| Furniture (CPV 39) | 168 | 87 | 51.8% (44.3 to 59.2) | 51.8% | 20.9% | 2.46 (1.78 to 3.41) | 20 days | PARTIAL |
| Services | 1,585 | 819 | 51.7% (49.2 to 54.1) | 51.7% | 28.6% | 1.80 (1.65 to 1.98) | 29 days | PARTIAL |
| Other goods | 951 | 464 | 48.8% (45.6 to 52.0) | 48.8% | 22.3% | 2.18 (1.91 to 2.50) | 28 days | PARTIAL |
| POL | 971 | 702 | 72.3% (69.4 to 75.0) | 72.3% | 47.8% | 1.51 (1.40 to 1.63) | 19 days | PARTIAL |
| DEU | 873 | 507 | 58.1% (54.8 to 61.3) | 58.1% | 35.8% | 1.62 (1.46 to 1.80) | 17 days | PARTIAL |
| ITA | 500 | 242 | 48.4% (44.0 to 52.8) | 48.4% | 24.9% | 1.94 (1.63 to 2.32) | 26 days | PARTIAL |
| BGR | 448 | 249 | 55.6% (50.9 to 60.1) | 55.6% | 39.8% | 1.40 (1.21 to 1.61) | 27 days | PARTIAL |
| CZE | 411 | 272 | 66.2% (61.5 to 70.6) | 66.2% | 36.2% | 1.83 (1.58 to 2.11) | 21 days | PARTIAL |
| ESP | 343 | 165 | 48.1% (42.9 to 53.4) | 48.1% | 24.9% | 1.93 (1.56 to 2.38) | 36 days | PROVEN |
| FRA | 248 | 114 | 46.0% (39.9 to 52.2) | 46.0% | 25.9% | 1.77 (1.38 to 2.27) | 25.5 days | PARTIAL |
| ROU | 245 | 158 | 64.5% (58.3 to 70.2) | 64.5% | 33.5% | 1.92 (1.57 to 2.34) | 26 days | PARTIAL |
| SWE | 211 | 115 | 54.5% (47.8 to 61.1) | 54.5% | 28.8% | 1.88 (1.47 to 2.40) | 25 days | PARTIAL |
| CYP | 26 | not run |  |  |  |  |  | too few |
| LUX | 6 | not run |  |  |  |  |  | too few |
| ISL | 5 | not run |  |  |  |  |  | too few |
| MKD | 5 | not run |  |  |  |  |  | too few |
| POL, Medical (CPV 33) | 212 | 190 | 89.6% (84.8 to 93.0) | 89.6% | 74.4% | 1.20 (1.10 to 1.32) | 10 days | DEAD |
| ITA, Medical (CPV 33) | 177 | 125 | 70.6% (63.5 to 76.8) | 70.6% | 38.0% | 1.85 (1.50 to 2.29) | 20 days | PARTIAL |
| BGR, Medical (CPV 33) | 98 | 62 | 63.3% (53.4 to 72.1) | 63.3% | 65.8% | 0.96 (0.78 to 1.18) | 21.5 days | DEAD |
| CZE, Medical (CPV 33) | 80 | 60 | 75.0% (64.5 to 83.2) | 75.0% | 69.4% | 1.08 (0.89 to 1.31) | 15 days | DEAD |
| DEU, Medical (CPV 33) | 37 | 26 | 70.3% (54.2 to 82.5) | 70.3% | 61.4% | 1.14 (0.82 to 1.59) | 11 days | PARTIAL |
| POL, Laboratory (CPV 38) | 39 | 27 | 69.2% (53.6 to 81.4) | 69.2% | 53.7% | 1.28 (0.90 to 1.83) | 19 days | PARTIAL |
| DEU, Construction and design (CPV 45, 71) | 431 | 293 | 68.0% (63.4 to 72.2) | 68.0% | 40.2% | 1.69 (1.48 to 1.93) | 14 days | PARTIAL |
| BGR, Construction and design (CPV 45, 71) | 88 | 51 | 58.0% (47.5 to 67.7) | 58.0% | 35.0% | 1.64 (1.18 to 2.29) | 27 days | PARTIAL |
| POL, Construction and design (CPV 45, 71) | 73 | 60 | 82.2% (71.9 to 89.3) | 82.2% | 44.6% | 1.83 (1.39 to 2.41) | 8 days | PARTIAL |
| FRA, Construction and design (CPV 45, 71) | 65 | 37 | 56.9% (44.8 to 68.2) | 56.9% | 41.6% | 1.36 (0.96 to 1.94) | 20 days | PARTIAL |
| CZE, Construction and design (CPV 45, 71) | 61 | 39 | 63.9% (51.4 to 74.8) | 63.9% | 39.6% | 1.60 (1.12 to 2.29) | 20 days | PARTIAL |
| DEU, IT (CPV 48, 72) | 65 | 37 | 56.9% (44.8 to 68.2) | 56.9% | 36.5% | 1.55 (1.06 to 2.27) | 11 days | PARTIAL |
| POL, IT (CPV 48, 72) | 58 | 44 | 75.9% (63.5 to 85.0) | 75.9% | 34.8% | 2.15 (1.48 to 3.14) | 30 days | PROVEN |
| CZE, IT (CPV 48, 72) | 35 | 22 | 62.9% (46.3 to 76.8) | 62.9% | 21.2% | 2.84 (1.46 to 5.53) | 35 days | PROVEN |
| POL, Transport (CPV 34, 60) | 79 | 54 | 68.3% (57.5 to 77.5) | 68.3% | 33.1% | 2.04 (1.45 to 2.88) | 23 days | PARTIAL |
| DEU, Transport (CPV 34, 60) | 64 | 32 | 50.0% (38.1 to 61.9) | 50.0% | 36.6% | 1.36 (0.91 to 2.03) | 25.5 days | PARTIAL |
| ITA, Transport (CPV 34, 60) | 49 | 22 | 44.9% (31.9 to 58.7) | 44.9% | 25.3% | 1.74 (0.99 to 3.06) | 50.5 days | PARTIAL |
| BGR, Transport (CPV 34, 60) | 48 | 24 | 50.0% (36.4 to 63.6) | 50.0% | 30.4% | 1.62 (0.98 to 2.69) | 21.5 days | PARTIAL |
| ESP, Transport (CPV 34, 60) | 40 | 12 | 30.0% (18.1 to 45.4) | 30.0% | 18.1% | 1.61 (0.74 to 3.54) | 33 days | PARTIAL |
| POL, Services | 320 | 210 | 65.6% (60.3 to 70.6) | 65.6% | 48.4% | 1.36 (1.18 to 1.56) | 32 days | PARTIAL |
| ITA, Services | 183 | 72 | 39.3% (32.6 to 46.6) | 39.3% | 18.2% | 2.14 (1.50 to 3.05) | 40.5 days | PROVEN |
| DEU, Services | 152 | 79 | 52.0% (44.1 to 59.8) | 52.0% | 30.4% | 1.70 (1.28 to 2.26) | 30 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| ESP, Services | 151 | 71 | 47.0% (39.2 to 55.0) | 47.0% | 22.4% | 2.08 (1.48 to 2.92) | 40 days | PROVEN |
| FRA, Services | 87 | 33 | 37.9% (28.4 to 48.4) | 37.9% | 19.3% | 1.94 (1.18 to 3.19) | 22 days | PARTIAL |
| POL, Other goods | 154 | 98 | 63.6% (55.8 to 70.8) | 63.6% | 32.8% | 1.93 (1.50 to 2.49) | 27 days | PARTIAL |
| BGR, Other goods | 100 | 54 | 54.0% (44.3 to 63.4) | 54.0% | 30.9% | 1.74 (1.24 to 2.45) | 40.5 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| DEU, Other goods | 90 | 29 | 32.2% (23.5 to 42.4) | 32.2% | 15.2% | 2.09 (1.19 to 3.67) | 13 days | PARTIAL |
| CZE, Other goods | 83 | 46 | 55.4% (44.7 to 65.6) | 55.4% | 23.8% | 2.30 (1.50 to 3.52) | 29 days | PARTIAL |
| ROU, Other goods | 44 | 29 | 65.9% (51.1 to 78.1) | 65.9% | 29.9% | 2.16 (1.32 to 3.53) | 30 days | PROVEN |

### The buyer announces its plan: prior information notice, all sectors (`ted-prior-notices`)

Rule: If a buyer publishes a prior information notice, expect its call in the same CPV class (first 4 digits) within 365 days.

| Cell | Signals counted | Followed by a tender | Rate (95% interval) | Same buyers: after the signal | on a random day | Times better (interval) | Median lead | Verdict |
|---|---|---|---|---|---|---|---|---|
| All sectors | 6,000 | 4,450 | 74.2% (73.0 to 75.3) | 74.2% | 42.0% | 1.76 (1.71 to 1.82) | 42 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| Medical (CPV 33) | 568 | 491 | 86.4% (83.4 to 89.0) | 86.4% | 69.3% | 1.25 (1.17 to 1.33) | 24 days | DEAD |
| Laboratory (CPV 38) | 150 | 102 | 68.0% (60.2 to 74.9) | 68.0% | 46.7% | 1.45 (1.19 to 1.78) | 35.5 days | PARTIAL |
| Construction and design (CPV 45, 71) | 1,359 | 1,100 | 80.9% (78.8 to 82.9) | 80.9% | 52.3% | 1.55 (1.46 to 1.64) | 30 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| IT (CPV 48, 72) | 604 | 431 | 71.4% (67.6 to 74.8) | 71.4% | 40.9% | 1.74 (1.56 to 1.94) | 57 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| Transport (CPV 34, 60) | 617 | 344 | 55.8% (51.8 to 59.6) | 55.8% | 28.8% | 1.93 (1.67 to 2.23) | 56 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| Energy (CPV 09, 65) | 101 | 76 | 75.2% (66.0 to 82.6) | 75.2% | 37.3% | 2.01 (1.52 to 2.64) | 42.5 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| Furniture (CPV 39) | 116 | 84 | 72.4% (63.7 to 79.7) | 72.4% | 31.4% | 2.29 (1.71 to 3.05) | 61 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| Services | 1,743 | 1,309 | 75.1% (73.0 to 77.1) | 75.1% | 36.5% | 2.06 (1.92 to 2.20) | 49 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| Other goods | 742 | 513 | 69.1% (65.7 to 72.4) | 69.1% | 29.3% | 2.36 (2.09 to 2.66) | 55 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| ESP | 1,365 | 1,016 | 74.4% (72.0 to 76.7) | 74.4% | 38.1% | 1.95 (1.81 to 2.10) | 56 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| LVA | 995 | 905 | 91.0% (89.0 to 92.6) | 91.0% | 48.3% | 1.88 (1.76 to 2.01) | 18 days | PARTIAL |
| DEU | 599 | 396 | 66.1% (62.2 to 69.8) | 66.1% | 39.2% | 1.68 (1.50 to 1.89) | 37 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| POL | 593 | 421 | 71.0% (67.2 to 74.5) | 71.0% | 53.5% | 1.33 (1.21 to 1.45) | 45 days | PARTIAL |
| NOR | 372 | 295 | 79.3% (74.9 to 83.1) | 79.3% | 50.3% | 1.58 (1.41 to 1.77) | 58 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| NLD | 357 | 249 | 69.8% (64.8 to 74.3) | 69.8% | 33.6% | 2.07 (1.76 to 2.43) | 57 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| FIN | 295 | 237 | 80.3% (75.4 to 84.5) | 80.3% | 46.3% | 1.73 (1.51 to 1.98) | 63 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| ITA | 239 | 79 | 33.1% (27.4 to 39.2) | 33.1% | 22.2% | 1.48 (1.10 to 1.99) | 119 days | PARTIAL |
| LTU | 16 | not run |  |  |  |  |  | too few |
| LUX | 14 | not run |  |  |  |  |  | too few |
| ISL | 13 | not run |  |  |  |  |  | too few |
| EST | 11 | not run |  |  |  |  |  | too few |
| SVN | 8 | not run |  |  |  |  |  | too few |
| GRC | 6 | not run |  |  |  |  |  | too few |
| SRB | 5 | not run |  |  |  |  |  | too few |
| LVA, Medical (CPV 33) | 124 | 118 | 95.2% (89.8 to 97.8) | 95.2% | 80.5% | 1.18 (1.07 to 1.30) | 17 days | DEAD |
| ESP, Medical (CPV 33) | 83 | 79 | 95.2% (88.2 to 98.1) | 95.2% | 74.3% | 1.28 (1.12 to 1.46) | 24 days | DEAD |
| NOR, Medical (CPV 33) | 70 | 66 | 94.3% (86.2 to 97.8) | 94.3% | 83.2% | 1.13 (1.00 to 1.28) | 11 days | DEAD |
| ITA, Medical (CPV 33) | 59 | 25 | 42.4% (30.6 to 55.1) | 42.4% | 42.7% | 0.99 (0.66 to 1.50) | 106 days | PARTIAL |
| SWE, Medical (CPV 33) | 51 | 47 | 92.2% (81.5 to 96.9) | 92.2% | 84.1% | 1.09 (0.94 to 1.27) | 30 days | DEAD |
| DEU, Construction and design (CPV 45, 71) | 324 | 248 | 76.5% (71.6 to 80.8) | 76.5% | 39.1% | 1.95 (1.68 to 2.27) | 35.5 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| LVA, Construction and design (CPV 45, 71) | 272 | 260 | 95.6% (92.5 to 97.5) | 95.6% | 58.2% | 1.64 (1.48 to 1.82) | 7 days | PARTIAL |
| ESP, Construction and design (CPV 45, 71) | 213 | 166 | 77.9% (71.9 to 83.0) | 77.9% | 56.0% | 1.39 (1.21 to 1.60) | 48 days | PARTIAL |
| NLD, Construction and design (CPV 45, 71) | 73 | 55 | 75.3% (64.4 to 83.8) | 75.3% | 52.4% | 1.43 (1.11 to 1.85) | 38 days | PARTIAL |
| FRA, Construction and design (CPV 45, 71) | 64 | 48 | 75.0% (63.2 to 84.0) | 75.0% | 56.6% | 1.32 (1.02 to 1.70) | 42 days | PARTIAL |
| ESP, IT (CPV 48, 72) | 127 | 89 | 70.1% (61.6 to 77.4) | 70.1% | 40.8% | 1.71 (1.35 to 2.17) | 75 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| NOR, IT (CPV 48, 72) | 65 | 51 | 78.5% (67.0 to 86.7) | 78.5% | 45.4% | 1.72 (1.28 to 2.30) | 63 days | PARTIAL |
| FIN, IT (CPV 48, 72) | 60 | 51 | 85.0% (73.9 to 91.9) | 85.0% | 59.2% | 1.43 (1.13 to 1.81) | 52 days | PARTIAL |
| LVA, IT (CPV 48, 72) | 51 | 37 | 72.5% (59.1 to 82.9) | 72.5% | 27.1% | 2.62 (1.63 to 4.20) | 27 days | PARTIAL |
| POL, IT (CPV 48, 72) | 47 | 39 | 83.0% (69.9 to 91.1) | 83.0% | 64.5% | 1.28 (1.00 to 1.64) | 31 days | PARTIAL |
| POL, Transport (CPV 34, 60) | 141 | 28 | 19.9% (14.1 to 27.2) | 19.9% | 12.1% | 1.62 (0.94 to 2.81) | 87.5 days | PARTIAL |
| DEU, Transport (CPV 34, 60) | 104 | 62 | 59.6% (50.0 to 68.5) | 59.6% | 48.2% | 1.23 (0.96 to 1.59) | 37.5 days | PARTIAL |
| ESP, Transport (CPV 34, 60) | 86 | 65 | 75.6% (65.5 to 83.4) | 75.6% | 33.3% | 2.25 (1.63 to 3.09) | 47 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| LVA, Transport (CPV 34, 60) | 77 | 64 | 83.1% (73.2 to 89.9) | 83.1% | 33.7% | 2.44 (1.76 to 3.38) | 20.5 days | PARTIAL |
| NOR, Transport (CPV 34, 60) | 34 | 24 | 70.6% (53.8 to 83.2) | 70.6% | 36.1% | 1.92 (1.18 to 3.12) | 105 days | PARTIAL |
| LVA, Energy (CPV 09, 65) | 40 | 37 | 92.5% (80.1 to 97.4) | 92.5% | 33.9% | 2.67 (1.73 to 4.12) | 23 days | PARTIAL |
| LVA, Furniture (CPV 39) | 31 | 29 | 93.5% (79.3 to 98.2) | 93.5% | 40.6% | 2.26 (1.47 to 3.46) | 23 days | PARTIAL |
| ESP, Services | 622 | 457 | 73.5% (69.9 to 76.8) | 73.5% | 31.2% | 2.35 (2.08 to 2.67) | 64 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| LVA, Services | 255 | 232 | 91.0% (86.8 to 93.9) | 91.0% | 41.4% | 2.19 (1.89 to 2.55) | 22 days | PARTIAL |
| POL, Services | 220 | 198 | 90.0% (85.3 to 93.3) | 90.0% | 69.4% | 1.30 (1.18 to 1.43) | 41 days | DEAD |
| NLD, Services | 133 | 94 | 70.7% (62.5 to 77.8) | 70.7% | 27.6% | 2.54 (1.89 to 3.41) | 55 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| NOR, Services | 81 | 59 | 72.8% (62.3 to 81.3) | 72.8% | 32.6% | 2.21 (1.58 to 3.10) | 93 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| ESP, Other goods | 185 | 127 | 68.7% (61.6 to 74.9) | 68.7% | 22.3% | 3.06 (2.30 to 4.06) | 55 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| LVA, Other goods | 124 | 109 | 87.9% (81.0 to 92.5) | 87.9% | 33.2% | 2.63 (2.03 to 3.39) | 23 days | PARTIAL |
| POL, Other goods | 93 | 80 | 86.0% (77.5 to 91.6) | 86.0% | 62.0% | 1.38 (1.16 to 1.66) | 64.5 days | PARTIAL |
| NLD, Other goods | 54 | 28 | 51.8% (38.9 to 64.6) | 51.8% | 18.1% | 2.77 (1.51 to 5.08) | 76.5 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| NOR, Other goods | 40 | 26 | 65.0% (49.5 to 77.9) | 65.0% | 23.8% | 2.65 (1.48 to 4.75) | 75 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |

### The buyer announces its plan: prior information notice, medical and laboratory (`ted-prior-notices-medical-lab`)

Rule: If a buyer publishes a prior information notice for medical or laboratory equipment (CPV 33 or 38), expect its call in the same CPV class (first 4 digits) within 365 days.

| Cell | Signals counted | Followed by a tender | Rate (95% interval) | Same buyers: after the signal | on a random day | Times better (interval) | Median lead | Verdict |
|---|---|---|---|---|---|---|---|---|
| All sectors | 4,459 | 3,747 | 84.0% (82.9 to 85.1) | 84.0% | 65.0% | 1.29 (1.26 to 1.32) | 24 days | PARTIAL |
| Laboratory (CPV 38) | 886 | 637 | 71.9% (68.8 to 74.8) | 71.9% | 46.2% | 1.56 (1.43 to 1.69) | 33 days | PROVEN |
| Construction and design (CPV 45, 71) | 0 | not run |  |  |  |  |  | too few |
| IT (CPV 48, 72) | 0 | not run |  |  |  |  |  | too few |
| Transport (CPV 34, 60) | 0 | not run |  |  |  |  |  | too few |
| Energy (CPV 09, 65) | 0 | not run |  |  |  |  |  | too few |
| Furniture (CPV 39) | 0 | not run |  |  |  |  |  | too few |
| Services | 0 | not run |  |  |  |  |  | too few |
| Other goods | 0 | not run |  |  |  |  |  | too few |
| LVA | 1,035 | 989 | 95.6% (94.1 to 96.7) | 95.6% | 73.6% | 1.30 (1.25 to 1.35) | 18 days | DEAD |
| ESP | 616 | 560 | 90.9% (88.4 to 92.9) | 90.9% | 65.0% | 1.40 (1.31 to 1.49) | 34 days | PARTIAL |
| ITA | 525 | 222 | 42.3% (38.1 to 46.6) | 42.3% | 37.1% | 1.14 (0.98 to 1.32) | 83 days | DEAD |
| NOR | 467 | 439 | 94.0% (91.5 to 95.8) | 94.0% | 84.5% | 1.11 (1.06 to 1.16) | 8 days | DEAD |
| FIN | 344 | 319 | 92.7% (89.5 to 95.0) | 92.7% | 61.3% | 1.51 (1.38 to 1.65) | 14 days | PARTIAL |
| SWE | 321 | 297 | 92.5% (89.1 to 94.9) | 92.5% | 85.0% | 1.09 (1.03 to 1.15) | 27 days | DEAD |
| DNK | 210 | 192 | 91.4% (86.9 to 94.5) | 91.4% | 80.7% | 1.13 (1.05 to 1.22) | 33 days | DEAD |
| SVK | 25 | not run |  |  |  |  |  | too few |
| ISL | 22 | not run |  |  |  |  |  | too few |
| FRA | 12 | not run |  |  |  |  |  | too few |
| IRL | 8 | not run |  |  |  |  |  | too few |
| SRB | 8 | not run |  |  |  |  |  | too few |
| LVA, Medical (CPV 33) | 870 | 832 | 95.6% (94.1 to 96.8) | 95.6% | 75.3% | 1.27 (1.22 to 1.32) | 17 days | DEAD |
| ESP, Medical (CPV 33) | 527 | 489 | 92.8% (90.3 to 94.7) | 92.8% | 71.7% | 1.29 (1.22 to 1.37) | 31 days | DEAD |
| ITA, Medical (CPV 33) | 393 | 181 | 46.1% (41.2 to 51.0) | 46.1% | 43.1% | 1.07 (0.91 to 1.25) | 91 days | DEAD |
| NOR, Medical (CPV 33) | 370 | 352 | 95.1% (92.4 to 96.9) | 95.1% | 86.6% | 1.10 (1.05 to 1.15) | 8 days | DEAD |
| FIN, Medical (CPV 33) | 287 | 279 | 97.2% (94.6 to 98.6) | 97.2% | 65.6% | 1.48 (1.36 to 1.61) | 12 days | PARTIAL |
| LVA, Laboratory (CPV 38) | 165 | 157 | 95.2% (90.7 to 97.5) | 95.2% | 62.1% | 1.53 (1.35 to 1.73) | 21 days | PARTIAL |
| ITA, Laboratory (CPV 38) | 132 | 41 | 31.1% (23.8 to 39.4) | 31.1% | 18.7% | 1.65 (1.07 to 2.54) | 77 days | PARTIAL |
| NOR, Laboratory (CPV 38) | 97 | 87 | 89.7% (82.0 to 94.3) | 89.7% | 77.3% | 1.16 (1.02 to 1.32) | 8 days | DEAD |
| ESP, Laboratory (CPV 38) | 89 | 71 | 79.8% (70.3 to 86.8) | 79.8% | 28.2% | 2.79 (1.98 to 3.94) | 46 days | PROVEN |
| NLD, Laboratory (CPV 38) | 67 | 37 | 55.2% (43.4 to 66.5) | 55.2% | 37.6% | 1.46 (1.01 to 2.12) | 72 days | PARTIAL |

### Italy: project code (CUP) registered for a supplies project of EUR 216,000 or more (`it-cup-supplies`)

Rule: If a project code for a supplies project of EUR 216,000 or more appears in OpenCUP, expect a tender lot under a non-direct procedure (ANAC register) or a TED contract notice quoting the same CUP within 540 days of the code being public.

| Cell | Signals counted | Followed by a tender | Rate (95% interval) | Same buyers: after the signal | on a random day | Times better (interval) | Median lead | Verdict |
|---|---|---|---|---|---|---|---|---|
| All sectors | 3,804 | 785 | 20.6% (19.4 to 21.9) | 78.9% | 32.9% | 2.39 (2.28 to 2.52) * | 58 days | PARTIAL |
| Medical (CPV 33) | 3,804 | 98 | 2.6% (2.1 to 3.1) | 30.9% | 27.7% | 1.11 (1.03 to 1.21) * | 200.5 days | PARTIAL |
| Laboratory (CPV 38) | 3,804 | 45 | 1.2% (0.9 to 1.6) | 16.3% | 15.0% | 1.09 (0.97 to 1.23) * | 184 days | PARTIAL |
| Construction and design (CPV 45, 71) | 3,804 | 45 | 1.2% (0.9 to 1.6) | 49.4% | 19.8% | 2.50 (2.31 to 2.70) * | 214 days | PARTIAL |
| IT (CPV 48, 72) | 3,804 | 30 | 0.8% (0.5 to 1.1) | 34.5% | 16.0% | 2.16 (1.96 to 2.37) * | 176.5 days | PARTIAL |
| Transport (CPV 34, 60) | 3,804 | 143 | 3.8% (3.2 to 4.4) | 39.5% | 26.0% | 1.52 (1.41 to 1.63) * | 163 days | PARTIAL |
| Energy (CPV 09, 65) | 2,630 | 2 | 0.1% (0.0 to 0.3) |  |  | not measurable | 108.5 days | PARTIAL |
| Furniture (CPV 39) | 3,804 | 61 | 1.6% (1.2 to 2.1) | 25.0% | 19.4% | 1.29 (1.17 to 1.42) * | 150 days | PARTIAL |
| Services | 3,804 | 16 | 0.4% (0.3 to 0.7) | 70.0% | 58.5% | 1.20 (1.15 to 1.24) * | 166 days | PARTIAL |
| Other goods | 3,804 | 403 | 10.6% (9.7 to 11.6) | 54.7% | 37.0% | 1.48 (1.40 to 1.56) * | 17 days | PARTIAL |

### Market consultation notice before the tender (`market-consultation-notices`)

Rule: If a buyer publishes a market consultation notice, expect its call in the same CPV group (first 3 digits) within 365 days.

| Cell | Signals counted | Followed by a tender | Rate (95% interval) | Same buyers: after the signal | on a random day | Times better (interval) | Median lead | Verdict |
|---|---|---|---|---|---|---|---|---|
| All sectors | 753 | 492 | 65.3% (61.9 to 68.7) | 65.3% | 40.4% | 1.62 (1.46 to 1.79) | 86.5 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| Medical (CPV 33) | 113 | 74 | 65.5% (56.3 to 73.6) | 65.5% | 57.6% | 1.14 (0.92 to 1.40) | 15 days | DEAD |
| Laboratory (CPV 38) | 30 | 17 | 56.7% (39.2 to 72.6) | 56.7% | 35.3% | 1.58 (0.90 to 2.77) | 96 days | PARTIAL |
| Construction and design (CPV 45, 71) | 84 | 67 | 79.8% (70.0 to 87.0) | 79.8% | 57.8% | 1.38 (1.11 to 1.70) | 56 days | PARTIAL |
| IT (CPV 48, 72) | 150 | 99 | 66.0% (58.1 to 73.1) | 66.0% | 37.6% | 1.75 (1.38 to 2.21) | 109 days | PARTIAL |
| Transport (CPV 34, 60) | 52 | 38 | 73.1% (59.8 to 83.2) | 73.1% | 40.8% | 1.77 (1.23 to 2.55) | 108.5 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| Energy (CPV 09, 65) | 27 | not run |  |  |  |  |  | too few |
| Furniture (CPV 39) | 9 | 5 | 55.6% (26.7 to 81.1) | 55.6% | 39.8% | 1.35 (0.53 to 3.42) | 108 days | too few |
| Services | 231 | 141 | 61.0% (54.6 to 67.1) | 61.0% | 32.9% | 1.85 (1.50 to 2.29) | 94 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| Other goods | 84 | 51 | 60.7% (50.0 to 70.5) | 60.7% | 26.7% | 2.25 (1.52 to 3.32) | 128 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| NLD | 391 | 274 | 70.1% (65.4 to 74.4) | 70.1% | 39.9% | 1.76 (1.53 to 2.01) | 107.5 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| ITA | 129 | 45 | 34.9% (27.2 to 43.4) | 34.9% | 31.0% | 1.12 (0.79 to 1.59) | 20 days | PARTIAL |
| FIN | 114 | 91 | 79.8% (71.5 to 86.2) | 79.8% | 48.3% | 1.65 (1.34 to 2.03) | 70 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| BGR | 17 | not run |  |  |  |  |  | too few |
| AUT | 15 | not run |  |  |  |  |  | too few |
| POL | 14 | not run |  |  |  |  |  | too few |
| FRA | 12 | not run |  |  |  |  |  | too few |
| ISL | 11 | not run |  |  |  |  |  | too few |
| ESP | 9 | not run |  |  |  |  |  | too few |
| DNK | 8 | not run |  |  |  |  |  | too few |
| SWE | 6 | not run |  |  |  |  |  | too few |
| ROU | 5 | not run |  |  |  |  |  | too few |
| ITA, Medical (CPV 33) | 74 | 37 | 50.0% (38.9 to 61.1) | 50.0% | 48.0% | 1.04 (0.75 to 1.44) | 12 days | DEAD |
| NLD, Medical (CPV 33) | 25 | 23 | 92.0% (75.0 to 97.8) | 92.0% | 64.4% | 1.42 (1.03 to 1.94) | 24 days | too few |
| FIN, Medical (CPV 33) | 9 | 9 | 100.0% (70.1 to 100.0) | 100.0% | 90.1% | 1.10 (0.83 to 1.47) | 13 days | too few |
| FIN, Laboratory (CPV 38) | 6 | 5 | 83.3% (43.6 to 97.0) | 83.3% | 75.4% | 1.09 (0.60 to 2.00) | 72 days | too few |
| NLD, Construction and design (CPV 45, 71) | 44 | 38 | 86.4% (73.3 to 93.6) | 86.4% | 71.3% | 1.21 (0.97 to 1.51) | 37 days | DEAD |
| CZE, Construction and design (CPV 45, 71) | 12 | 11 | 91.7% (64.6 to 98.5) | 91.7% | 33.9% | 2.51 (1.17 to 5.40) | 72 days | too few |
| FIN, Construction and design (CPV 45, 71) | 11 | 10 | 90.9% (62.3 to 98.4) | 90.9% | 40.4% | 2.13 (1.05 to 4.32) | 54.5 days | too few |
| DEU, Construction and design (CPV 45, 71) | 5 | 2 | 40.0% (11.8 to 76.9) | 40.0% | 81.9% | 0.54 (0.19 to 1.55) | 49.5 days | too few |
| NLD, IT (CPV 48, 72) | 90 | 64 | 71.1% (61.0 to 79.5) | 71.1% | 37.0% | 1.91 (1.42 to 2.57) | 112.5 days | PARTIAL |
| FIN, IT (CPV 48, 72) | 26 | 21 | 80.8% (62.1 to 91.5) | 80.8% | 53.8% | 1.49 (1.00 to 2.21) | 70 days | too few |
| CZE, IT (CPV 48, 72) | 12 | 9 | 75.0% (46.8 to 91.1) | 75.0% | 44.9% | 1.62 (0.82 to 3.20) | 137 days | too few |
| NLD, Transport (CPV 34, 60) | 27 | 21 | 77.8% (59.2 to 89.4) | 77.8% | 46.0% | 1.66 (1.06 to 2.60) | 92 days | too few |
| FIN, Transport (CPV 34, 60) | 9 | 7 | 77.8% (45.3 to 93.7) | 77.8% | 41.8% | 1.76 (0.79 to 3.93) | 142 days | too few |
| NLD, Services | 142 | 90 | 63.4% (55.2 to 70.9) | 63.4% | 32.8% | 1.93 (1.48 to 2.51) | 118.5 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| FIN, Services | 41 | 30 | 73.2% (58.1 to 84.3) | 73.2% | 43.8% | 1.65 (1.12 to 2.44) | 59 days | PARTIAL |
| ITA, Services | 23 | 3 | 13.0% (4.5 to 32.1) | 13.0% | 6.4% | 1.78 (0.34 to 9.29) | 155 days | too few |
| DEU, Services | 4 | 2 | 50.0% (15.0 to 85.0) | 50.0% | 50.0% | 1.00 (0.29 to 3.45) | 157 days | too few |
| NLD, Other goods | 45 | 27 | 60.0% (45.5 to 73.0) | 60.0% | 25.1% | 2.33 (1.35 to 4.03) | 184 days | PARTIAL (bench: PROVEN; marked down, see the hand check) |
| FIN, Other goods | 10 | 7 | 70.0% (39.7 to 89.2) | 70.0% | 27.8% | 2.29 (0.85 to 6.17) | 90 days | too few |
| ITA, Other goods | 10 | 4 | 40.0% (16.8 to 68.7) | 40.0% | 14.2% | 2.35 (0.54 to 10.19) | 238 days | too few |
| CZE, Other goods | 9 | 9 | 100.0% (70.1 to 100.0) | 100.0% | 44.7% | 2.10 (1.05 to 4.22) | 42 days | too few |

### TED: a works or design notice for a new hospital, clinic or lab building (`facility-pipeline-new-build-notices`)

Rule: If a buyer publishes a works or design notice for a new hospital, clinic or lab building, expect a competition notice from the same buyer for medical, lab or furnishing equipment that mentions the new building within 730 days.

| Cell | Signals counted | Followed by a tender | Rate (95% interval) | Same buyers: after the signal | on a random day | Times better (interval) | Median lead | Verdict |
|---|---|---|---|---|---|---|---|---|
| All sectors | 509 | 88 | 17.3% (14.2 to 20.8) | 17.6% | 16.2% | 1.09 (0.82 to 1.44) | 204.5 days | DEAD |
| Medical (CPV 33) | 509 | 51 | 10.0% (7.7 to 12.9) | 10.7% | 9.8% | 1.08 (0.74 to 1.58) | 346 days | PARTIAL |
| Laboratory (CPV 38) | 509 | 12 | 2.4% (1.4 to 4.1) | 2.6% | 1.9% | 1.32 (0.57 to 3.03) | 362.5 days | DEAD |
| Furniture (CPV 39) | 509 | 51 | 10.0% (7.7 to 12.9) | 10.9% | 9.4% | 1.15 (0.79 to 1.68) | 204 days | PARTIAL |
| Other goods | 509 | 32 | 6.3% (4.5 to 8.7) | 6.3% | 4.9% | 1.28 (0.75 to 2.18) | 224.5 days | PARTIAL |
| DEU | 293 | 53 | 18.1% (14.1 to 22.9) | 18.6% | 17.8% | 1.04 (0.73 to 1.49) | 202 days | DEAD |
| CHE | 24 | not run |  |  |  |  |  | too few |
| AUT | 19 | not run |  |  |  |  |  | too few |
| BEL | 10 | not run |  |  |  |  |  | too few |
| CZE | 10 | not run |  |  |  |  |  | too few |
| FIN | 8 | not run |  |  |  |  |  | too few |
| SWE | 7 | not run |  |  |  |  |  | too few |
| NOR | 5 | not run |  |  |  |  |  | too few |
| DEU, Medical (CPV 33) | 293 | 25 | 8.5% (5.9 to 12.3) | 8.2% | 5.7% | 1.42 (0.77 to 2.65) | 385 days | PARTIAL |
| ITA, Medical (CPV 33) | 47 | 0 | 0.0% (0.0 to 7.6) | 0.0% | 0.0% | 1.00 (0.02 to 49.23) |  | PARTIAL |
| POL, Medical (CPV 33) | 41 | 5 | 12.2% (5.3 to 25.5) | 13.2% | 18.1% | 0.74 (0.27 to 2.05) | 468 days | PARTIAL |
| FRA, Medical (CPV 33) | 26 | 2 | 7.7% (2.1 to 24.1) | 8.3% | 12.8% | 0.70 (0.15 to 3.18) | 123.5 days | too few |
| ESP, Medical (CPV 33) | 25 | 5 | 20.0% (8.9 to 39.1) | 20.0% | 20.0% | 1.00 (0.35 to 2.86) | 273 days | too few |
| DEU, Laboratory (CPV 38) | 293 | 3 | 1.0% (0.4 to 3.0) | 1.1% | 1.5% | 0.78 (0.19 to 3.11) | 664 days | DEAD |
| ITA, Laboratory (CPV 38) | 47 | 0 | 0.0% (0.0 to 7.6) | 0.0% | 0.0% | 1.00 (0.02 to 49.23) |  | PARTIAL |
| POL, Laboratory (CPV 38) | 41 | 0 | 0.0% (0.0 to 8.6) | 0.0% | 0.0% | 1.00 (0.02 to 49.04) |  | PARTIAL |
| FRA, Laboratory (CPV 38) | 26 | 0 | 0.0% (0.0 to 12.9) | 0.0% | 0.0% | 1.00 (0.02 to 48.37) |  | too few |
| ESP, Laboratory (CPV 38) | 25 | 0 | 0.0% (0.0 to 13.3) | 0.0% | 0.0% | 1.00 (0.02 to 48.37) |  | too few |
| DEU, Furniture (CPV 39) | 293 | 32 | 10.9% (7.8 to 15.0) | 12.0% | 9.8% | 1.22 (0.75 to 1.98) | 190 days | PARTIAL |
| ITA, Furniture (CPV 39) | 47 | 1 | 2.1% (0.4 to 11.1) | 2.5% | 0.0% | 3.00 (0.13 to 71.51) | 275 days | PARTIAL |
| POL, Furniture (CPV 39) | 41 | 2 | 4.9% (1.4 to 16.1) | 5.4% | 20.0% | 0.32 (0.08 to 1.22) | 463 days | DEAD |
| FRA, Furniture (CPV 39) | 26 | 1 | 3.9% (0.7 to 18.9) | 0.0% | 0.7% | 0.75 (0.02 to 28.08) | 78 days | too few |
| ESP, Furniture (CPV 39) | 25 | 1 | 4.0% (0.7 to 19.5) | 4.3% | 12.9% | 0.43 (0.07 to 2.69) | 295 days | too few |
| DEU, Other goods | 293 | 24 | 8.2% (5.6 to 11.9) | 7.7% | 5.4% | 1.41 (0.75 to 2.67) | 232.5 days | PARTIAL |
| ITA, Other goods | 47 | 0 | 0.0% (0.0 to 7.6) | 0.0% | 0.0% | 1.00 (0.02 to 49.18) |  | PARTIAL |
| POL, Other goods | 41 | 0 | 0.0% (0.0 to 8.6) | 0.0% | 2.9% | 0.33 (0.01 to 7.91) |  | PARTIAL |
| FRA, Other goods | 26 | 0 | 0.0% (0.0 to 12.9) | 0.0% | 0.0% | 1.00 (0.02 to 48.45) |  | too few |
| ESP, Other goods | 25 | 1 | 4.0% (0.7 to 19.5) | 4.0% | 3.3% | 1.12 (0.12 to 10.87) | 342 days | too few |

Does not apply (outside the rule's own CPV filter): construction, it, transport, energy, services.

### Finland: a works call for a named building, then the calls for what goes inside (`fi-construction-chain-fit-out`)

Rule: If a Finnish buyer publishes a works call for a building it names, expect a call from the same buyer for furniture, equipment, IT or cleaning (CPV 30, 32, 33, 35, 37, 38, 39, 48 or 9091) that names the same building within 36 months.

| Cell | Signals counted | Followed by a tender | Rate (95% interval) | Same buyers: after the signal | on a random day | Times better (interval) | Median lead | Verdict |
|---|---|---|---|---|---|---|---|---|
| All sectors | 459 | 69 | 15.0% (12.0 to 18.6) |  |  | not measurable | 340 days | PARTIAL |
| Medical (CPV 33) | 459 | 15 | 3.3% (2.0 to 5.3) |  |  | not measurable | 61 days | PARTIAL |
| Laboratory (CPV 38) | 459 | 7 | 1.5% (0.7 to 3.1) |  |  | not measurable | 383 days | DEAD |
| IT (CPV 48, 72) | 459 | 7 | 1.5% (0.7 to 3.1) |  |  | not measurable | 453 days | DEAD |
| Furniture (CPV 39) | 459 | 46 | 10.0% (7.6 to 13.1) |  |  | not measurable | 355 days | PARTIAL |
| Services | 459 | 4 | 0.9% (0.3 to 2.2) |  |  | not measurable | 209 days | DEAD |
| Other goods | 459 | 23 | 5.0% (3.4 to 7.4) |  |  | not measurable | 532 days | PARTIAL |

Does not apply (outside the rule's own CPV filter): construction, transport, energy.

## Country by country: PROVEN cells (all sectors)

| Country, signal | Signals counted | Followed by a tender | Rate (95% interval) | Same buyers: after the signal | on a random day | Times better (interval) | Median lead | Verdict |
|---|---|---|---|---|---|---|---|---|
| POL: A tender for construction materials or machinery ends with no winner, and comes back (`w4cd-ted-construction-supplies-nowinner`) | 135 | 49 | 36.3% (28.7 to 44.7) | 36.3% | 15.2% | 2.36 (1.50 to 3.71) | 41 days | PROVEN |
| POL: TED next-notice field: the buyer names a day, month or quarter (same title start) (`w4-exhaust-bt95-stated-month-or-quarter-same-object`) | 8,651 | 4,940 | 57.1% (56.1 to 58.1) | 57.1% | 25.5% | 2.24 (2.15 to 2.34) | 366 days | PROVEN |
| POL: TED next-notice field, all sectors and countries, 2021 to 2026 (same title start) (`w4-exhaust-bt95-next-notice-all-same-object`) | 11,210 | 5,967 | 53.2% (52.3 to 54.1) | 53.2% | 25.3% | 2.10 (2.03 to 2.18) | 368 days | PROVEN |
| POL: Contract end date as a date: the same object, close to the stated end (stricter: first 80 characters of the title must match) (`contract-end-same-object-timing-whole-title`) | 22,477 | 7,627 | 33.9% (33.3 to 34.5) | 33.9% | 18.9% | 1.80 (1.74 to 1.86) | 272 days | PROVEN |
| POL: TED next-notice field: the buyer names a day, month or quarter (stated date more than 26 months ahead) (`w4-exhaust-bt95-month-or-quarter-horizon-over-26-months`) | 685 | 449 | 65.5% (61.9 to 69.0) | 65.5% | 38.1% | 1.72 (1.54 to 1.92) | 1055 days | PROVEN |
| POL: TED next-notice field: the buyer names a day, month or quarter (same 5-digit CPV) (`w4-exhaust-bt95-stated-month-or-quarter-cpv5`) | 8,658 | 6,473 | 74.8% (73.8 to 75.7) | 74.8% | 44.1% | 1.70 (1.65 to 1.74) | 364 days | PROVEN |
| POL: TED BT-95: the buyer states when the next tender comes (next-tender wording) (`recurrence-bt95-next-tender-wording`) | 538 | 411 | 76.4% (72.6 to 79.8) | 76.4% | 48.3% | 1.58 (1.43 to 1.75) | 357 days | PROVEN |
| POL: TED next-notice field, all sectors and countries, 2021 to 2026 (stated date at most 26 months ahead) (`w4-exhaust-bt95-next-notice-all-horizon-to-26-months`) | 10,117 | 7,590 | 75.0% (74.2 to 75.9) | 75.0% | 47.6% | 1.57 (1.54 to 1.61) | 360 days | PROVEN |
| HUN: A tender for construction materials or machinery ends with no winner, and comes back (`w4cd-ted-construction-supplies-nowinner`) | 51 | 20 | 39.2% (27.0 to 52.9) | 39.2% | 3.1% | 9.80 (2.49 to 38.57) | 30 days | PROVEN |
| HUN: TED next-notice field: the buyer names a day, month or quarter (same title start) (`w4-exhaust-bt95-stated-month-or-quarter-same-object`) | 364 | 105 | 28.8% (24.4 to 33.7) | 28.8% | 8.7% | 3.28 (2.27 to 4.73) | 365 days | PROVEN |
| HUN: TED next-notice field, all sectors and countries, 2021 to 2026 (same title start) (`w4-exhaust-bt95-next-notice-all-same-object`) | 540 | 133 | 24.6% (21.2 to 28.4) | 24.6% | 8.8% | 2.79 (2.05 to 3.80) | 375 days | PROVEN |
| HUN: TED next-notice field: the buyer names a day, month or quarter (same 5-digit CPV) (`w4-exhaust-bt95-stated-month-or-quarter-cpv5`) | 366 | 198 | 54.1% (49.0 to 59.1) | 54.1% | 28.8% | 1.87 (1.55 to 2.25) | 373 days | PROVEN |
| HUN: TED next-notice field, all sectors and countries, 2021 to 2026 (stated date at most 26 months ahead) (`w4-exhaust-bt95-next-notice-all-horizon-to-26-months`) | 413 | 220 | 53.3% (48.4 to 58.0) | 53.3% | 29.4% | 1.81 (1.52 to 2.15) | 363 days | PROVEN |
| HUN: TED BT-95: any recurrence text that contains a date or period (`recurrence-bt95-any-dated-text`) | 384 | 223 | 58.1% (53.1 to 62.9) | 58.1% | 35.8% | 1.62 (1.38 to 1.90) | 364 days | PROVEN |
| DEU: TED prior notices with a planned date (same title start) (`w4-exhaust-pin-planned-date-all-same-object`) | 2,710 | 741 | 27.3% (25.7 to 29.0) | 27.3% | 2.3% | 11.76 (9.14 to 15.12) | 41 days | PROVEN |
| DEU: The buyer publishes a change notice saying it intends to cancel a running tender (`w4cd-ted-cancel-intent`) | 38 | 16 | 42.1% (27.9 to 57.8) | 42.1% | 6.0% | 5.97 (1.81 to 19.71) | 39.5 days | PROVEN |
| DEU: TED BT-95: the buyer states when the next tender comes (next-tender wording) (`recurrence-bt95-next-tender-wording`) | 87 | 38 | 43.7% (33.7 to 54.1) | 43.7% | 20.9% | 2.06 (1.29 to 3.28) | 354.5 days | PROVEN |
| DEU: TED next-notice field, eForms only (2023 to 2026) (`w4-exhaust-bt95-next-notice-eforms`) | 85 | 38 | 44.7% (34.6 to 55.3) | 44.7% | 23.7% | 1.87 (1.20 to 2.91) | 360.5 days | PROVEN |
| DEU: TED next-notice field: the buyer names a day, month or quarter (stated date more than 26 months ahead) (`w4-exhaust-bt95-month-or-quarter-horizon-over-26-months`) | 486 | 173 | 35.6% (31.5 to 40.0) | 35.6% | 21.7% | 1.64 (1.33 to 2.01) | 1373 days | PROVEN |
| DEU: TED next-notice field: the buyer names a day, month or quarter (same 5-digit CPV) (`w4-exhaust-bt95-stated-month-or-quarter-cpv5`) | 958 | 382 | 39.9% (36.8 to 43.0) | 39.9% | 25.7% | 1.55 (1.36 to 1.77) | 725 days | PROVEN |
| INT: World Bank: project enters the pipeline, then the first tender of any kind (`wb-pipeline-entry-any-bid`) | 166 | 72 | 43.4% (36.1 to 51.0) | 78.3% | 6.2% | 11.67 (5.42 to 25.14) * | 630.5 days | PROVEN |
| INT: World Bank: appraisal document at board approval, then the first tender (`wb-appraisal-doc-any-bid`) | 113 | 71 | 62.8% (53.6 to 71.2) | 79.8% | 8.7% | 8.67 (4.49 to 16.76) * | 370 days | PROVEN |
| INT: World Bank: appraisal document at board approval, then the first goods tender (`wb-appraisal-doc-goods`) | 113 | 63 | 55.8% (46.6 to 64.6) | 77.8% | 15.4% | 4.89 (2.93 to 8.17) * | 372 days | PROVEN |
| INT: World Bank: appraisal document at board approval, then the first works tender (`wb-appraisal-doc-works`) | 113 | 28 | 24.8% (17.7 to 33.5) | 45.2% | 13.9% | 3.12 (1.62 to 6.03) * | 483.5 days | PROVEN |
| INT: World Bank: project enters the pipeline, then the first works tender (`wb-pipeline-entry-works`) | 166 | 26 | 15.7% (10.9 to 22.0) | 43.3% | 13.9% | 2.99 (1.53 to 5.87) * | 811 days | PROVEN |
| INT: World Bank: any project approved, then the first medical or laboratory goods tender (`wb-appraisal-doc-medlab-goods`) | 102 | 24 | 23.5% (16.4 to 32.6) | 72.7% | 23.4% | 2.98 (1.59 to 5.61) * | 622.5 days | PROVEN |
| ESP: TED prior notices with a planned date (same title start) (`w4-exhaust-pin-planned-date-all-same-object`) | 3,226 | 1,063 | 33.0% (31.4 to 34.6) | 33.0% | 5.9% | 5.60 (4.84 to 6.49) | 60 days | PROVEN |
| ESP: Nobody bid, in a country where the re-run takes long (Spain, Bulgaria, Poland, Romania, Hungary, Croatia) (`w4cd-ted-no-bids-long-lead`) | 1,235 | 388 | 31.4% (28.9 to 34.1) | 31.4% | 9.6% | 3.27 (2.70 to 3.95) | 56 days | PROVEN |
| ESP: A medical or laboratory tender ends with no winner in central, eastern Europe or Spain (`w4cd-ted-medical-lab-east-south`) | 376 | 121 | 32.2% (27.7 to 37.1) | 32.2% | 10.4% | 3.05 (2.20 to 4.24) | 49 days | PROVEN |
| ESP: Nobody bid: the result notice says no tenders were received, and the buyer calls again (`w4cd-ted-no-bids`) | 525 | 151 | 28.8% (25.1 to 32.8) | 28.8% | 10.1% | 2.83 (2.12 to 3.77) | 60 days | PROVEN |
| ESP: A tender ends with no winner, all sectors (`cancelled-tenders`) | 343 | 165 | 48.1% (42.9 to 53.4) | 48.1% | 24.9% | 1.93 (1.56 to 2.38) | 36 days | PROVEN |
| NLD: The buyer announces its plan: a TED prior information notice, then the buyer's call for the same object (`w4f-ted-prior-notices-same-object`) | 3,264 | 1,021 | 31.3% (29.7 to 32.9) | 31.3% | 0.8% | 38.26 (26.14 to 56.02) | 63 days | PROVEN |
| NLD: TED prior notices with a planned date (same title start) (`w4-exhaust-pin-planned-date-all-same-object`) | 2,268 | 653 | 28.8% (27.0 to 30.7) | 28.8% | 0.8% | 35.05 (22.20 to 55.34) | 55 days | PROVEN |
| NLD: A running tender is suspended because of a complaint to the review body (`w4cd-ted-susp-review`) | 104 | 38 | 36.5% (27.9 to 46.1) | 36.5% | 1.9% | 15.29 (4.40 to 53.12) | 35 days | PROVEN |
| NLD: TED prior notice, then a call that names it or carries the same buyer reference number (`w4-funnel-pin-linked-call`) | 1,472 | 306 | 20.8% (18.8 to 22.9) | 98.5% | 93.6% | 1.05 (1.04 to 1.07) * | 58 days | PROVEN |
| NLD: TED prior notice, then a call under the same buyer reference number (`w4-funnel-pin-same-reference-call`) | 1,472 | 274 | 18.6% (16.7 to 20.7) | 98.5% | 93.5% | 1.05 (1.04 to 1.07) * | 57 days | PROVEN |
| BGD: World Bank: project enters the pipeline, then the first tender of any kind (`wb-pipeline-entry-any-bid`) | 54 | 24 | 44.4% (32.0 to 57.6) | 57.1% | 10.6% | 4.96 (2.08 to 11.83) * | 675.5 days | PROVEN |
| BGD: World Bank: appraisal document at board approval, then the first tender (`wb-appraisal-doc-any-bid`) | 49 | 29 | 59.2% (45.2 to 71.8) | 65.9% | 14.3% | 4.35 (2.11 to 8.97) * | 461 days | PROVEN |
| BGD: World Bank: appraisal document at board approval, then the first goods tender (`wb-appraisal-doc-goods`) | 49 | 21 | 42.9% (30.0 to 56.7) | 55.3% | 17.9% | 2.94 (1.44 to 5.99) * | 454 days | PROVEN |
| BGD: World Bank: appraisal document at board approval, then the first works tender (`wb-appraisal-doc-works`) | 49 | 13 | 26.5% (16.2 to 40.3) | 50.0% | 17.1% | 2.72 (1.13 to 6.57) * | 663 days | PROVEN |
| BGD: ADB: project enters the pipeline (first concept-stage document), then the first invitation for bids filed under the project number (`w4df-adb-pipeline-first-call`) | 33 | 7 | 21.2% (10.7 to 37.8) | 58.3% | 33.3% | 1.67 (0.69 to 4.02) * | 201 days | PROVEN |
| IND: ADB: infrastructure project enters the pipeline and its number is not yet on the tender list, then the first invitation for bids filed under the project number (`w4df-adb-pipeline-infra-new-first-call`) | 53 | 19 | 35.9% (24.3 to 49.3) | 94.1% | 5.9% | 11.00 (2.36 to 51.23) * | 82 days | PROVEN |
| IND: World Bank: project enters the pipeline, then the first tender of any kind (`wb-pipeline-entry-any-bid`) | 80 | 44 | 55.0% (44.1 to 65.4) | 78.6% | 12.5% | 5.92 (3.00 to 11.68) * | 381 days | PROVEN |
| IND: World Bank procurement plans: new goods lines under Request for Bids (`w4df-wbplan-goods-rfb`) | 344 | 90 | 26.2% (21.8 to 31.1) | 92.0% | 22.9% | 3.99 (3.22 to 4.95) * | 30 days | PROVEN |
| IND: World Bank: project enters the pipeline, then the first works tender (`wb-pipeline-entry-works`) | 80 | 32 | 40.0% (30.0 to 50.9) | 80.0% | 22.8% | 3.38 (1.90 to 6.01) * | 375 days | PROVEN |
| IND: World Bank: appraisal document at board approval, then the first goods tender (`wb-appraisal-doc-goods`) | 72 | 24 | 33.3% (23.5 to 44.8) | 49.0% | 22.6% | 2.12 (1.19 to 3.79) * | 354.5 days | PROVEN |
| ROU: Nobody bid: the result notice says no tenders were received, and the buyer calls again (`w4cd-ted-no-bids`) | 244 | 144 | 59.0% (52.8 to 65.0) | 59.0% | 11.8% | 4.94 (3.46 to 7.05) | 30.5 days | PROVEN |
| ROU: Nobody bid, in a country where the re-run takes long (Spain, Bulgaria, Poland, Romania, Hungary, Croatia) (`w4cd-ted-no-bids-long-lead`) | 579 | 326 | 56.3% (52.2 to 60.3) | 56.3% | 12.0% | 4.66 (3.70 to 5.87) | 30 days | PROVEN |
| ROU: Contract end date as a date: the same object, close to the stated end (stricter: first 80 characters of the title must match) (`contract-end-same-object-timing-whole-title`) | 8,281 | 1,940 | 23.4% (22.5 to 24.3) | 23.4% | 10.7% | 2.19 (2.03 to 2.35) | 268 days | PROVEN |
| ROU: Interreg 2021-27 cross-border programmes: project number in the programme list of selected projects (13 programmes) (`codes-interreg-2127`) | 259 | 66 | 25.5% (20.6 to 31.1) |  |  | not measurable | 316 days | PROVEN |
| FIN: The buyer announces its plan: a TED prior information notice, then the buyer's call for the same object (`w4f-ted-prior-notices-same-object`) | 2,750 | 914 | 33.2% (31.5 to 35.0) | 33.2% | 2.0% | 16.21 (12.45 to 21.09) | 82 days | PROVEN |
| FIN: A direct award or contract change that gives the buyer's own merger as the reason (`orgchg-eu-merger-bridge-award`) | 45 | 26 | 57.8% (43.3 to 71.0) | 59.0% | 12.8% | 4.27 (1.88 to 9.69) | 256.5 days | PROVEN |
| FIN: TED prior notices: planned date less than 60 days ahead (`w4-exhaust-pin-planned-date-under-two-months-ahead`) | 921 | 713 | 77.4% (74.6 to 80.0) | 77.4% | 36.4% | 2.13 (1.94 to 2.33) | 34 days | PROVEN |
| FIN: TED prior notices: planned date at least 180 days ahead (`w4-exhaust-pin-planned-date-six-months-or-more-ahead`) | 151 | 103 | 68.2% (60.4 to 75.1) | 68.2% | 40.3% | 1.69 (1.35 to 2.11) | 203 days | PROVEN |
| PAK: World Bank: project enters the pipeline, then the first tender of any kind (`wb-pipeline-entry-any-bid`) | 56 | 30 | 53.6% (40.7 to 66.0) | 68.2% | 11.2% | 5.62 (2.49 to 12.70) * | 835 days | PROVEN |
| PAK: World Bank: appraisal document at board approval, then the first tender (`wb-appraisal-doc-any-bid`) | 43 | 29 | 67.4% (52.5 to 79.5) | 72.5% | 14.3% | 4.74 (2.24 to 10.01) * | 432 days | PROVEN |
| PAK: World Bank: appraisal document at board approval, then the first goods tender (`wb-appraisal-doc-goods`) | 43 | 25 | 58.1% (43.3 to 71.6) | 71.4% | 17.6% | 3.82 (1.87 to 7.83) * | 412 days | PROVEN |
| PAK: World Bank: appraisal document at board approval, then the first works tender (`wb-appraisal-doc-works`) | 43 | 10 | 23.3% (13.2 to 37.7) | 38.5% | 17.5% | 2.08 (0.83 to 5.22) * | 483 days | PROVEN |
| TUR: World Bank: project enters the pipeline, then the first tender of any kind (`wb-pipeline-entry-any-bid`) | 47 | 15 | 31.9% (20.4 to 46.2) | 62.5% | 4.2% | 10.31 (2.12 to 50.02) * | 592 days | PROVEN |
| TUR: World Bank: appraisal document at board approval, then the first tender (`wb-appraisal-doc-any-bid`) | 36 | 12 | 33.3% (20.2 to 49.7) | 52.2% | 6.9% | 6.00 (1.55 to 23.19) * | 377 days | PROVEN |
| TUR: World Bank: appraisal document at board approval, then the first goods tender (`wb-appraisal-doc-goods`) | 36 | 9 | 25.0% (13.8 to 41.1) | 56.2% | 8.8% | 4.97 (1.22 to 20.14) * | 375 days | PROVEN |
| TUR: World Bank: general procurement notice, then the first tender (`wb-gpn-first-bid`) | 47 | 11 | 23.4% (13.6 to 37.2) | 37.9% | 7.5% | 4.29 (1.25 to 14.67) * | 281 days | PROVEN |
| BGR: TED next-notice field: the buyer names a day, month or quarter (stated date more than 26 months ahead) (`w4-exhaust-bt95-month-or-quarter-horizon-over-26-months`) | 119 | 54 | 45.4% (36.7 to 54.3) | 45.4% | 25.6% | 1.76 (1.22 to 2.52) | 1091.5 days | PROVEN |
| BGR: Contract end date as a date: the same object, close to the stated end (stricter: first 80 characters of the title must match) (`contract-end-same-object-timing-whole-title`) | 4,717 | 1,419 | 30.1% (28.8 to 31.4) | 30.1% | 18.5% | 1.62 (1.51 to 1.75) | 276 days | PROVEN |
| BGR: TED next-notice field, all sectors and countries, 2021 to 2026 (stated date at most 26 months ahead) (`w4-exhaust-bt95-next-notice-all-horizon-to-26-months`) | 980 | 618 | 63.1% (60.0 to 66.0) | 63.1% | 41.1% | 1.53 (1.40 to 1.68) | 388 days | PROVEN |
| FRA: Nobody bid: the result notice says no tenders were received, and the buyer calls again (`w4cd-ted-no-bids`) | 86 | 15 | 17.4% (10.9 to 26.8) | 17.4% | 4.3% | 3.68 (1.31 to 10.37) | 38 days | PROVEN |
| FRA: TED prior notices with a planned date (same 8-digit CPV) (`w4-exhaust-pin-planned-date-all-cpv8`) | 657 | 453 | 69.0% (65.3 to 72.4) | 69.0% | 32.3% | 2.13 (1.89 to 2.41) | 58 days | PROVEN |
| FRA: TED next-notice field: the buyer names a day, month or quarter (same 5-digit CPV) (`w4-exhaust-bt95-stated-month-or-quarter-cpv5`) | 4,801 | 1,187 | 24.7% (23.5 to 26.0) | 24.7% | 13.9% | 1.78 (1.63 to 1.94) | 1383 days | PROVEN |
| ITA: TED prior notices with a planned date (same 8-digit CPV) (`w4-exhaust-pin-planned-date-all-cpv8`) | 722 | 224 | 31.0% (27.8 to 34.5) | 31.0% | 9.3% | 3.33 (2.59 to 4.28) | 53.5 days | PROVEN |
| ITA: TED prior notices: planned date less than 60 days ahead (`w4-exhaust-pin-planned-date-under-two-months-ahead`) | 490 | 190 | 38.8% (34.6 to 43.2) | 38.8% | 12.5% | 3.08 (2.38 to 3.99) | 48 days | PROVEN |
| ITA: Nobody bid: the result notice says no tenders were received, and the buyer calls again (`w4cd-ted-no-bids`) | 468 | 97 | 20.7% (17.3 to 24.6) | 20.7% | 7.5% | 2.75 (1.92 to 3.96) | 41 days | PROVEN |
| NOR: TED prior notices with a planned date (same title start) (`w4-exhaust-pin-planned-date-all-same-object`) | 2,507 | 363 | 14.5% (13.2 to 15.9) | 14.5% | 0.9% | 15.47 (10.23 to 23.39) | 80 days | PROVEN |
| NOR: TED prior notice, then a call that names it or carries the same buyer reference number (`w4-funnel-pin-linked-call`) | 1,654 | 464 | 28.1% (25.9 to 30.3) | 98.5% | 94.0% | 1.05 (1.03 to 1.06) * | 92.5 days | PROVEN |
| NOR: TED prior notice, then a call under the same buyer reference number (`w4-funnel-pin-same-reference-call`) | 1,654 | 426 | 25.8% (23.7 to 27.9) | 98.5% | 93.9% | 1.05 (1.03 to 1.06) * | 94.5 days | PROVEN |
| ETH: World Bank procurement plans: new goods lines under Request for Bids (`w4df-wbplan-goods-rfb`) | 334 | 150 | 44.9% (39.7 to 50.3) | 93.7% | 15.7% | 5.91 (4.61 to 7.58) * | 73 days | PROVEN |
| ETH: World Bank: general procurement notice, then the first tender (`wb-gpn-first-bid`) | 32 | 19 | 59.4% (42.3 to 74.5) | 65.5% | 13.9% | 4.30 (1.77 to 10.44) * | 175 days | PROVEN |
| ETH: World Bank: general procurement notice, then the first works tender (`wb-gpn-first-works`) | 30 | 8 | 26.7% (14.2 to 44.5) | 86.7% | 41.4% | 2.05 (1.32 to 3.19) * | 336.5 days | PROVEN |
| CHN: World Bank: appraisal document at board approval, then the first tender (`wb-appraisal-doc-any-bid`) | 44 | 16 | 36.4% (23.8 to 51.1) | 55.2% | 12.3% | 4.07 (1.56 to 10.64) * | 507.5 days | PROVEN |
| CHN: World Bank: project enters the pipeline, then the first tender of any kind (`wb-pipeline-entry-any-bid`) | 43 | 12 | 27.9% (16.8 to 42.7) | 63.2% | 15.1% | 3.71 (1.32 to 10.39) * | 984.5 days | PROVEN |
| CHN: World Bank: project enters the pipeline, then the first works tender (`wb-pipeline-entry-works`) | 43 | 10 | 23.3% (13.2 to 37.7) | 58.8% | 21.8% | 2.49 (0.99 to 6.27) * | 1004.5 days | PROVEN |
| CZE: Central Europe (CZ, PL, SK, HU, SI): the review body cancels the whole procedure (`frt-cee-review-cancel-procedure-5`) | 49 | 26 | 53.1% (39.4 to 66.3) | 53.1% | 17.2% | 2.97 (1.55 to 5.68) | 68 days | PROVEN |
| CZE: TED prior notices: planned date less than 60 days ahead (`w4-exhaust-pin-planned-date-under-two-months-ahead`) | 450 | 350 | 77.8% (73.7 to 81.4) | 77.8% | 32.1% | 2.42 (2.10 to 2.79) | 44 days | PROVEN |
| DNK: A tender for construction materials or machinery ends with no winner, and comes back (`w4cd-ted-construction-supplies-nowinner`) | 45 | 19 | 42.2% (29.0 to 56.7) | 42.2% | 1.3% | 18.23 (2.72 to 122.23) | 37 days | PROVEN |
| DNK: TED prior notices: planned date less than 60 days ahead (`w4-exhaust-pin-planned-date-under-two-months-ahead`) | 425 | 332 | 78.1% (73.9 to 81.8) | 78.1% | 27.8% | 2.80 (2.39 to 3.29) | 35 days | PROVEN |
| UKR: EBRD: general procurement notice -> first works or goods tender for the same project number (`w4df-ebrd-gpn-works-goods`) | 42 | 30 | 71.4% (56.4 to 82.8) | 92.9% | 14.3% | 6.07 (2.97 to 12.39) * | 114 days | PROVEN |
| UKR: EBRD: project summary document -> first works or goods tender on ECEPP with the same project number (`w4df-ebrd-psd-works-goods`) | 34 | 14 | 41.2% (26.4 to 57.8) | 63.3% | 46.5% | 1.35 (0.85 to 2.14) * | 365.5 days | PROVEN |
| SRB: EBRD: project summary document -> first consultancy tender on ECEPP with the same project number (`w4df-ebrd-psd-consultancy`) | 30 | 14 | 46.7% (30.2 to 63.9) | 75.0% | 31.0% | 2.34 (1.32 to 4.17) * | 398 days | PROVEN |
| SRB: EBRD: project summary document -> first works tender on ECEPP with the same project number (`w4df-ebrd-psd-works`) | 30 | 9 | 30.0% (16.7 to 47.9) | 75.0% | 34.9% | 2.09 (1.22 to 3.57) * | 304 days | PROVEN |
| BRA: World Bank: project enters the pipeline, then the first tender of any kind (`wb-pipeline-entry-any-bid`) | 45 | 10 | 22.2% (12.5 to 36.3) | 41.7% | 7.6% | 4.51 (1.22 to 16.66) * | 874 days | PROVEN |
| BRA: World Bank: appraisal document at board approval, then the first tender (`wb-appraisal-doc-any-bid`) | 36 | 9 | 25.0% (13.8 to 41.1) | 39.1% | 11.4% | 3.05 (0.97 to 9.59) * | 610 days | PROVEN |
| MOZ: World Bank: project enters the pipeline, then the first tender of any kind (`wb-pipeline-entry-any-bid`) | 41 | 30 | 73.2% (58.1 to 84.3) | 93.8% | 7.9% | 10.08 (3.43 to 29.65) * | 601 days | PROVEN |
| MOZ: World Bank: project enters the pipeline, then the first works tender (`wb-pipeline-entry-works`) | 41 | 15 | 36.6% (23.6 to 51.9) | 71.4% | 5.1% | 9.89 (2.14 to 45.79) * | 915 days | PROVEN |
| ECU: IDB: general procurement notice, then the first works or goods tender of the project (`idb-gpn-first-works-goods`) | 56 | 27 | 48.2% (35.7 to 61.0) | 58.9% | 23.1% | 2.49 (1.49 to 4.17) * | 139 days | PROVEN |
| HTI: IDB: general procurement notice, then the first works or goods tender of the project (`idb-gpn-first-works-goods`) | 32 | 15 | 46.9% (30.9 to 63.5) | 68.8% | 52.5% | 1.30 (0.87 to 1.94) * | 159 days | PROVEN |
| NIC: IDB: general procurement notice, then the first works or goods tender of the project (`idb-gpn-first-works-goods`) | 41 | 19 | 46.3% (32.1 to 61.3) | 65.8% | 34.4% | 1.88 (1.18 to 3.01) * | 121 days | PROVEN |
| PRT: TED next-notice field, all sectors and countries, 2021 to 2026 (stated date at most 26 months ahead) (`w4-exhaust-bt95-next-notice-all-horizon-to-26-months`) | 134 | 69 | 51.5% (43.1 to 59.8) | 51.5% | 30.6% | 1.67 (1.24 to 2.26) | 399 days | PROVEN |
| AUT: EU: first works call for a named building, then the building-systems lot (`w4bs-eu-first-works-systems`) | 64 | 27 | 42.2% (30.9 to 54.4) | 42.2% | 3.1% | 10.97 (3.15 to 38.18) | 84 days | PROVEN |
| EST: A construction tender (works, materials or machinery) ends with no winner in a country where the re-run takes a month or more (`w4cd-ted-construction-long-lead`) | 47 | 15 | 31.9% (20.4 to 46.2) | 31.9% | 4.8% | 5.61 (1.66 to 18.92) | 31 days | PROVEN |
| UZB: ADB: project enters the pipeline (first concept-stage document), then the first invitation for bids filed under the project number (`w4df-adb-pipeline-first-call`) | 42 | 12 | 28.6% (17.2 to 43.6) | 92.3% | 46.2% | 1.92 (1.06 to 3.47) * | 328.5 days | PROVEN |
| LKA: World Bank procurement plans: every new works line under Request for Bids (`w4df-wbplan-works-rfb-all`) | 111 | 37 | 33.3% (25.2 to 42.5) | 92.8% | 30.2% | 3.04 (2.29 to 4.05) * | 101 days | PROVEN |
| TZA: World Bank procurement plans: new works lines, Request for Bids, Open - International (`w4df-wbplan-works-rfb-int`) | 30 | 22 | 73.3% (55.5 to 85.8) | 100.0% | 9.9% | 8.77 (3.25 to 23.63) * | 77 days | PROVEN |
| KGZ: World Bank: general procurement notice, then the first works tender (`wb-gpn-first-works`) | 30 | 7 | 23.3% (11.8 to 40.9) | 76.7% | 44.5% | 1.70 (1.09 to 2.63) * | 221 days | PROVEN |
| AFG: World Bank: project enters the pipeline, then the first works tender (`wb-pipeline-entry-works`) | 46 | 9 | 19.6% (10.7 to 33.2) | 84.8% | 63.2% | 1.34 (1.04 to 1.72) * | 684 days | PROVEN |
| CIV: World Bank: not-yet-launched plan lines under an open market approach, all sectors (joined on the STEP activity number) (`wb-procurement-plan-lines-all-sectors-open-market`) | 123 | 25 | 20.3% (14.2 to 28.3) | 92.7% | 29.9% | 3.07 (2.34 to 4.04) * | 77 days | PROVEN |

Signals whose events all come from one country have no country split; their all-countries row is that country's row (in matrix.json it is repeated under the country, marked `same_as`). Such signals per country: ITA 89, ESP 87, GBR 85, USA 64, FIN 63, DEU 59, FRA 59, NOR 51, POL 49, CZE 41, NLD 40, JPN 31, COL 31, DNK 28, CHN 27, IRL 26, CHL 21, BRA 21, SWE 19, SVK 15, LVA 14, LTU 13, ROU 13, VNM 12, PRT 12, AUS 11, CAN 11, TWN 11, NZL 11, BGR 9, HUN 9, SRB 8, UKR 8, KOR 6, HRV 5, BEL 4, XXX 4, ZAF 4, GTM 3, ZMB 3, AUT 3, GRC 2, SVN 2, PER 1, RWA 1.

## What this changes in earlier claims

Signals of the earlier waves that are PROVEN over all sectors, but not PROVEN when only medical or laboratory tenders count:

| Signal, sector | Signals counted | Followed by a tender | Rate (95% interval) | Same buyers: after the signal | on a random day | Times better (interval) | Median lead | Verdict |
|---|---|---|---|---|---|---|---|---|
| Italy: project code (CUP) registered for a works project of EUR 2.16m to 5.404m (design-services tender expected) (`it-cup-works-design`): Medical (CPV 33) | 5,762 | 2 | 0.0% (0.0 to 0.1) | 10.6% | 10.0% | 1.06 (0.94 to 1.20) * | 100.5 days | PARTIAL |
| Italy: project code (CUP) registered for a works project of EUR 2.16m to 5.404m (design-services tender expected) (`it-cup-works-design`): Laboratory (CPV 38) | 5,762 | 2 | 0.0% (0.0 to 0.1) | 14.6% | 9.5% | 1.53 (1.36 to 1.71) * | 433.5 days | PARTIAL |
| Italy: project code (CUP) registered for a works project of EUR 5,404,000 or more (`it-cup-works-large`): Medical (CPV 33) | 2,901 | 3 | 0.1% (0.0 to 0.3) | 16.6% | 14.3% | 1.16 (1.02 to 1.32) * | 174 days | PARTIAL |
| Italy: project code (CUP) registered for a works project of EUR 5,404,000 or more (`it-cup-works-large`): Laboratory (CPV 38) | 2,901 | 2 | 0.1% (0.0 to 0.2) | 20.5% | 16.0% | 1.28 (1.14 to 1.44) * | 388 days | PARTIAL |
| Italy: purchase programme lines (CUI) for medical and lab equipment (`it-cui-programme-lines`): Medical (CPV 33) | 1,656 | 184 | 11.1% (9.7 to 12.7) | 99.6% | 99.0% | 1.01 (1.00 to 1.01) * | 169 days | PARTIAL |
| TED BT-95: the buyer states when the next tender comes (next-tender wording) (`recurrence-bt95-next-tender-wording`): Medical (CPV 33) | 152 | 138 | 90.8% (85.1 to 94.4) | 90.8% | 70.2% | 1.29 (1.15 to 1.45) | 356 days | DEAD |
| UK: pipeline notices, all sectors (Find a Tender UK1) (`uk-pipeline-notices-all`): Laboratory (CPV 38) | 40 | 5 | 12.5% (5.5 to 26.1) |  |  | not measurable | 84 days | PARTIAL |
| UK: pipeline notices for medical and lab contracts (Find a Tender UK1) (`uk-pipeline-notices-medlab`): Laboratory (CPV 38) | 40 | 5 | 12.5% (5.5 to 26.1) |  |  | not measurable | 84 days | PARTIAL |

Wave-4 signals that are PROVEN over all sectors, counted again with only medical or only laboratory tenders (cells with 30 or more signals): Medical (CPV 33): 10 PROVEN, 34 PARTIAL, 20 DEAD; Laboratory (CPV 38): 9 PROVEN, 36 PARTIAL, 23 DEAD. Most of these signals are about another sector, so a medical or laboratory tender seldom follows them.

Not PROVEN over everything, but PROVEN in one cell (the signal works in a niche):

| Signal, cell | Signals counted | Followed by a tender | Rate (95% interval) | Same buyers: after the signal | on a random day | Times better (interval) | Median lead | Verdict |
|---|---|---|---|---|---|---|---|---|
| A tender for construction materials or machinery ends with no winner, and comes back (`w4cd-ted-construction-supplies-nowinner`): All sectors, DNK (overall PARTIAL) | 45 | 19 | 42.2% (29.0 to 56.7) | 42.2% | 1.3% | 18.23 (2.72 to 122.23) | 37 days | PROVEN |
| A running tender is suspended because of a complaint to the review body (`w4cd-ted-susp-review`): All sectors, NLD (overall DEAD) | 104 | 38 | 36.5% (27.9 to 46.1) | 36.5% | 1.9% | 15.29 (4.40 to 53.12) | 35 days | PROVEN |
| EU: first works call for a named building, then the building-systems lot (`w4bs-eu-first-works-systems`): All sectors, AUT (overall PARTIAL) | 64 | 27 | 42.2% (30.9 to 54.4) | 42.2% | 3.1% | 10.97 (3.15 to 38.18) | 84 days | PROVEN |
| A tender for construction materials or machinery ends with no winner, and comes back (`w4cd-ted-construction-supplies-nowinner`): All sectors, HUN (overall PARTIAL) | 51 | 20 | 39.2% (27.0 to 52.9) | 39.2% | 3.1% | 9.80 (2.49 to 38.57) | 30 days | PROVEN |
| A tender ends with no winner, and the same object comes back (`cancelled-tenders-same-object`): Laboratory (CPV 38), DEU (overall PARTIAL) | 281 | 46 | 16.4% (12.5 to 21.1) | 16.4% | 1.9% | 7.83 (3.39 to 18.11) | 40.5 days | PROVEN |
| A tender ends with no winner, and the same object comes back (`cancelled-tenders-same-object`): Laboratory (CPV 38), ROU (overall PARTIAL) | 109 | 47 | 43.1% (34.2 to 52.5) | 43.1% | 6.1% | 6.65 (3.17 to 13.94) | 33 days | PROVEN |
| The buyer publishes a change notice saying it intends to cancel a running tender (`w4cd-ted-cancel-intent`): All sectors, DEU (overall PARTIAL) | 38 | 16 | 42.1% (27.9 to 57.8) | 42.1% | 6.0% | 5.97 (1.81 to 19.71) | 39.5 days | PROVEN |
| A construction tender (works, materials or machinery) ends with no winner in a country where the re-run takes a month or more (`w4cd-ted-construction-long-lead`): All sectors, EST (overall PARTIAL) | 47 | 15 | 31.9% (20.4 to 46.2) | 31.9% | 4.8% | 5.61 (1.66 to 18.92) | 31 days | PROVEN |
| Nobody bid: the result notice says no tenders were received, and the buyer calls again (`w4cd-ted-no-bids`): All sectors, ROU (overall PARTIAL) | 244 | 144 | 59.0% (52.8 to 65.0) | 59.0% | 11.8% | 4.94 (3.46 to 7.05) | 30.5 days | PROVEN |
| Nobody bid, in a country where the re-run takes long (Spain, Bulgaria, Poland, Romania, Hungary, Croatia) (`w4cd-ted-no-bids-long-lead`): All sectors, ROU (overall PARTIAL) | 579 | 326 | 56.3% (52.2 to 60.3) | 56.3% | 12.0% | 4.66 (3.70 to 5.87) | 30 days | PROVEN |
| A tender ends with no winner, and the same object comes back (`cancelled-tenders-same-object`): IT (CPV 48, 72), ESP (overall PARTIAL) | 339 | 75 | 22.1% (18.0 to 26.8) | 22.1% | 4.8% | 4.52 (2.72 to 7.51) | 52 days | PROVEN |
| Netherlands: market consultations on TenderNed (national notices, 2021 to 2026) (same five CPV digits) (`w4-exhaust-mkt-nl-tenderned-consult-cpv5`): Furniture (CPV 39) (overall PARTIAL) | 50 | 21 | 42.0% (29.4 to 55.8) | 42.0% | 8.7% | 4.45 (1.80 to 11.01) | 122 days | PROVEN |
| World Bank: general procurement notice, then the first tender (`wb-gpn-first-bid`): All sectors, ETH (overall PARTIAL) | 32 | 19 | 59.4% (42.3 to 74.5) | 65.5% | 13.9% | 4.30 (1.77 to 10.44) * | 175 days | PROVEN |
| World Bank: general procurement notice, then the first tender (`wb-gpn-first-bid`): All sectors, TUR (overall PARTIAL) | 47 | 11 | 23.4% (13.6 to 37.2) | 37.9% | 7.5% | 4.29 (1.25 to 14.67) * | 281 days | PROVEN |
| A direct award or contract change that gives the buyer's own merger as the reason (`orgchg-eu-merger-bridge-award`): All sectors, FIN (overall PARTIAL) | 45 | 26 | 57.8% (43.3 to 71.0) | 59.0% | 12.8% | 4.27 (1.88 to 9.69) | 256.5 days | PROVEN |
| Norway: Doffin notices of a cancelled competition or no contract concluded, matched to a new competition notice by buyer and three title words (`no-doffin-cancelled-competition-relaunch-title-three-words`): Construction and design (CPV 45, 71) (overall PARTIAL) | 1,344 | 226 | 16.8% (14.9 to 18.9) | 16.9% | 4.1% | 4.11 (3.10 to 5.47) | 34 days | PROVEN |
| A tender ends with no winner, and the same object comes back (`cancelled-tenders-same-object`): Services, ESP (overall PARTIAL) | 2,274 | 732 | 32.2% (30.3 to 34.1) | 32.2% | 8.2% | 3.93 (3.38 to 4.57) | 44 days | PROVEN |
| Nobody bid: the result notice says no tenders were received, and the buyer calls again (`w4cd-ted-no-bids`): All sectors, FRA (overall PARTIAL) | 86 | 15 | 17.4% (10.9 to 26.8) | 17.4% | 4.3% | 3.68 (1.31 to 10.37) | 38 days | PROVEN |
| Nobody bid: the result notice says no tenders were received, and the buyer calls again (`w4cd-ted-no-bids`): Other goods (overall PARTIAL) | 815 | 218 | 26.8% (23.8 to 29.9) | 26.8% | 7.3% | 3.66 (2.79 to 4.78) | 34 days | PROVEN |
| A tender ends with no winner, and the same object comes back (`cancelled-tenders-same-object`): Energy (CPV 09, 65), ESP (overall PARTIAL) | 113 | 31 | 27.4% (20.1 to 36.3) | 27.4% | 7.3% | 3.58 (1.78 to 7.21) | 41 days | PROVEN |
| A tender ends with no winner, and the same object comes back (`cancelled-tenders-same-object`): Construction and design (CPV 45, 71), BGR (overall PARTIAL) | 998 | 339 | 34.0% (31.1 to 37.0) | 34.0% | 10.1% | 3.34 (2.73 to 4.10) | 30 days | PROVEN |
| Nobody bid, in a country where the re-run takes long (Spain, Bulgaria, Poland, Romania, Hungary, Croatia) (`w4cd-ted-no-bids-long-lead`): All sectors, ESP (overall PARTIAL) | 1,235 | 388 | 31.4% (28.9 to 34.1) | 31.4% | 9.6% | 3.27 (2.70 to 3.95) | 56 days | PROVEN |
| World Bank: not-yet-launched plan lines under an open market approach, all sectors (joined on the STEP activity number) (`wb-procurement-plan-lines-all-sectors-open-market`): All sectors, CIV (overall PARTIAL) | 123 | 25 | 20.3% (14.2 to 28.3) | 92.7% | 29.9% | 3.07 (2.34 to 4.04) * | 77 days | PROVEN |
| Netherlands: market consultations on TenderNed (national notices, 2021 to 2026) (same five CPV digits) (`w4-exhaust-mkt-nl-tenderned-consult-cpv5`): Other goods (overall PARTIAL) | 358 | 140 | 39.1% (34.2 to 44.2) | 39.1% | 12.7% | 3.05 (2.26 to 4.11) | 152 days | PROVEN |
| A medical or laboratory tender ends with no winner in central, eastern Europe or Spain (`w4cd-ted-medical-lab-east-south`): All sectors, ESP (overall PARTIAL) | 376 | 121 | 32.2% (27.7 to 37.1) | 32.2% | 10.4% | 3.05 (2.20 to 4.24) | 49 days | PROVEN |
| World Bank procurement plans: every new works line under Request for Bids (`w4df-wbplan-works-rfb-all`): All sectors, LKA (overall PARTIAL) | 111 | 37 | 33.3% (25.2 to 42.5) | 92.8% | 30.2% | 3.04 (2.29 to 4.05) * | 101 days | PROVEN |
| World Bank: any project approved, then the first medical or laboratory goods tender (`wb-appraisal-doc-medlab-goods`): All sectors, INT (overall PARTIAL) | 102 | 24 | 23.5% (16.4 to 32.6) | 72.7% | 23.4% | 2.98 (1.59 to 5.61) * | 622.5 days | PROVEN |
| A tender ends with no winner, all sectors (`cancelled-tenders`): IT (CPV 48, 72), CZE (overall PARTIAL) | 35 | 22 | 62.9% (46.3 to 76.8) | 62.9% | 21.2% | 2.84 (1.46 to 5.53) | 35 days | PROVEN |
| Nobody bid: the result notice says no tenders were received, and the buyer calls again (`w4cd-ted-no-bids`): All sectors, ESP (overall PARTIAL) | 525 | 151 | 28.8% (25.1 to 32.8) | 28.8% | 10.1% | 2.83 (2.12 to 3.77) | 60 days | PROVEN |
| A tender ends with no winner, and the same object comes back (`cancelled-tenders-same-object`): Other goods, BGR (overall PARTIAL) | 1,122 | 381 | 34.0% (31.2 to 36.8) | 34.0% | 12.1% | 2.80 (2.35 to 3.35) | 34 days | PROVEN |
| The buyer announces its plan: prior information notice, medical and laboratory (`ted-prior-notices-medical-lab`): Laboratory (CPV 38), ESP (overall PARTIAL) | 89 | 71 | 79.8% (70.3 to 86.8) | 79.8% | 28.2% | 2.79 (1.98 to 3.94) | 46 days | PROVEN |
| TED prior notices: planned date at least 180 days ahead (`w4-exhaust-pin-planned-date-six-months-or-more-ahead`): Energy (CPV 09, 65) (overall PARTIAL) | 37 | 16 | 43.2% (28.7 to 59.1) | 43.2% | 14.8% | 2.76 (1.21 to 6.26) | 250 days | PROVEN |
| Nobody bid: the result notice says no tenders were received, and the buyer calls again (`w4cd-ted-no-bids`): All sectors, ITA (overall PARTIAL) | 468 | 97 | 20.7% (17.3 to 24.6) | 20.7% | 7.5% | 2.75 (1.92 to 3.96) | 41 days | PROVEN |
| Nobody bid, in a country where the re-run takes long (Spain, Bulgaria, Poland, Romania, Hungary, Croatia) (`w4cd-ted-no-bids-long-lead`): Other goods (overall PARTIAL) | 842 | 252 | 29.9% (26.9 to 33.1) | 29.9% | 11.2% | 2.65 (2.14 to 3.29) | 35 days | PROVEN |
| TED prior notices: planned date at least 90 days ahead (`w4-exhaust-pin-planned-date-three-months-or-more-ahead`): Furniture (CPV 39) (overall PARTIAL) | 101 | 57 | 56.4% (46.7 to 65.7) | 56.4% | 21.1% | 2.64 (1.75 to 3.97) | 136 days | PROVEN |
| A tender ends with no winner, and the same object comes back (`cancelled-tenders-same-object`): Transport (CPV 34, 60), ESP (overall PARTIAL) | 488 | 136 | 27.9% (24.1 to 32.0) | 27.9% | 10.8% | 2.57 (1.92 to 3.44) | 57 days | PROVEN |
| IDB: general procurement notice, then the first works or goods tender of the project (`idb-gpn-first-works-goods`): All sectors, ECU (overall PARTIAL) | 56 | 27 | 48.2% (35.7 to 61.0) | 58.9% | 23.1% | 2.49 (1.49 to 4.17) * | 139 days | PROVEN |
| A tender for construction materials or machinery ends with no winner, and comes back (`w4cd-ted-construction-supplies-nowinner`): All sectors, POL (overall PARTIAL) | 135 | 49 | 36.3% (28.7 to 44.7) | 36.3% | 15.2% | 2.36 (1.50 to 3.71) | 41 days | PROVEN |
| EBRD: project summary document -> first consultancy tender on ECEPP with the same project number (`w4df-ebrd-psd-consultancy`): All sectors, SRB (overall PARTIAL) | 30 | 14 | 46.7% (30.2 to 63.9) | 75.0% | 31.0% | 2.34 (1.32 to 4.17) * | 398 days | PROVEN |
| Netherlands: market consultations on TenderNed (national notices, 2021 to 2026) (same five CPV digits) (`w4-exhaust-mkt-nl-tenderned-consult-cpv5`): Transport (CPV 34, 60) (overall PARTIAL) | 191 | 78 | 40.8% (34.1 to 47.9) | 40.8% | 18.1% | 2.24 (1.59 to 3.16) | 153 days | PROVEN |
| A tender ends with no winner, and the same object comes back (`cancelled-tenders-same-object`): Medical (CPV 33), ROU (overall PARTIAL) | 581 | 231 | 39.8% (35.9 to 43.8) | 39.8% | 18.2% | 2.18 (1.79 to 2.66) | 47 days | PROVEN |
| TED prior notices: planned date at least 90 days ahead (`w4-exhaust-pin-planned-date-three-months-or-more-ahead`): Energy (CPV 09, 65) (overall PARTIAL) | 108 | 48 | 44.4% (35.4 to 53.8) | 44.4% | 20.2% | 2.18 (1.42 to 3.33) | 142 days | PROVEN |
| A tender ends with no winner, all sectors (`cancelled-tenders`): Other goods, ROU (overall PARTIAL) | 44 | 29 | 65.9% (51.1 to 78.1) | 65.9% | 29.9% | 2.16 (1.32 to 3.53) | 30 days | PROVEN |
| A tender ends with no winner, all sectors (`cancelled-tenders`): IT (CPV 48, 72), POL (overall PARTIAL) | 58 | 44 | 75.9% (63.5 to 85.0) | 75.9% | 34.8% | 2.15 (1.48 to 3.14) | 30 days | PROVEN |
| A tender ends with no winner, all sectors (`cancelled-tenders`): Services, ITA (overall PARTIAL) | 183 | 72 | 39.3% (32.6 to 46.6) | 39.3% | 18.2% | 2.14 (1.50 to 3.05) | 40.5 days | PROVEN |
| Netherlands: market consultations on TenderNed (national notices, 2021 to 2026) (other only) (`w4-exhaust-mkt-nl-tenderned-consult-other`): Other goods (overall PARTIAL) | 358 | 161 | 45.0% (39.9 to 50.1) | 45.0% | 21.0% | 2.14 (1.70 to 2.69) | 141 days | PROVEN |
| EBRD: project summary document -> first works tender on ECEPP with the same project number (`w4df-ebrd-psd-works`): All sectors, SRB (overall PARTIAL) | 30 | 9 | 30.0% (16.7 to 47.9) | 75.0% | 34.9% | 2.09 (1.22 to 3.57) * | 304 days | PROVEN |
| A tender ends with no winner, all sectors (`cancelled-tenders`): Services, ESP (overall PARTIAL) | 151 | 71 | 47.0% (39.2 to 55.0) | 47.0% | 22.4% | 2.08 (1.48 to 2.92) | 40 days | PROVEN |
| Netherlands: market consultations on TenderNed (national notices, 2021 to 2026) (`w4-exhaust-mkt-nl-tenderned-consult`): Other goods (overall PARTIAL) | 358 | 161 | 45.0% (39.9 to 50.1) | 45.0% | 21.5% | 2.08 (1.66 to 2.62) | 141 days | PROVEN |
| World Bank: general procurement notice, then the first works tender (`wb-gpn-first-works`): All sectors, ETH (overall PARTIAL) | 30 | 8 | 26.7% (14.2 to 44.5) | 86.7% | 41.4% | 2.05 (1.32 to 3.19) * | 336.5 days | PROVEN |
| Netherlands: a merger law founds a new municipality -> insurance and accountant calls for the new body (`orgchg-nld-herindeling-insurance-accountant`): Services (overall PARTIAL) | 36 | 25 | 69.4% (53.1 to 82.0) | 69.4% | 34.2% | 1.99 (1.22 to 3.26) | 154 days | PROVEN |
| A tender ends with no winner, all sectors (`cancelled-tenders`): All sectors, ESP (overall PARTIAL) | 343 | 165 | 48.1% (42.9 to 53.4) | 48.1% | 24.9% | 1.93 (1.56 to 2.38) | 36 days | PROVEN |
| TED next-notice field: the buyer states an interval (in 12 months, every 4 years) (`w4-exhaust-bt95-stated-relative`): Energy (CPV 09, 65) (overall PARTIAL) | 188 | 84 | 44.7% (37.8 to 51.8) | 44.7% | 23.2% | 1.92 (1.42 to 2.60) | 370.5 days | PROVEN |
| ADB: project enters the pipeline (first concept-stage document), then the first invitation for bids filed under the project number (`w4df-adb-pipeline-first-call`): All sectors, UZB (overall PARTIAL) | 42 | 12 | 28.6% (17.2 to 43.6) | 92.3% | 46.2% | 1.92 (1.06 to 3.47) * | 328.5 days | PROVEN |
| IDB: general procurement notice, then the first works or goods tender of the project (`idb-gpn-first-works-goods`): All sectors, NIC (overall PARTIAL) | 41 | 19 | 46.3% (32.1 to 61.3) | 65.8% | 34.4% | 1.88 (1.18 to 3.01) * | 121 days | PROVEN |
| UK: the tender-notice date stated in a planned procurement notice (UK3), kept or not (`w4-exhaust-mkt-uk3-planned-date`): Transport (CPV 34, 60) (overall PARTIAL) | 45 | 29 | 64.4% (49.8 to 76.8) | 77.8% | 40.8% | 1.88 (1.29 to 2.75) * | 42 days | PROVEN |
| TED next-notice field: the buyer states an interval (in 12 months, every 4 years) (`w4-exhaust-bt95-stated-relative`): Other goods (overall PARTIAL) | 608 | 131 | 21.6% (18.5 to 25.0) | 21.6% | 12.2% | 1.77 (1.36 to 2.29) | 1080 days | PROVEN |
| Finland: a planned-procurement entry on Hilma, then the buyer's call (`w4f-fi-hilma-plan-entries`): Other goods (overall PARTIAL) | 84 | 48 | 57.1% (46.5 to 67.2) | 57.1% | 32.9% | 1.72 (1.21 to 2.45) | 53.5 days | PROVEN |
| World Bank: general procurement notice, then the first works tender (`wb-gpn-first-works`): All sectors, KGZ (overall PARTIAL) | 30 | 7 | 23.3% (11.8 to 40.9) | 76.7% | 44.5% | 1.70 (1.09 to 2.63) * | 221 days | PROVEN |
| TED prior notices: planned date at least 180 days ahead (`w4-exhaust-pin-planned-date-six-months-or-more-ahead`): All sectors, FIN (overall PARTIAL) | 151 | 103 | 68.2% (60.4 to 75.1) | 68.2% | 40.3% | 1.69 (1.35 to 2.11) | 203 days | PROVEN |

## Finnish tender dates (Hilma): counted again against first publications

The lead's note of 20:50 UTC: Hilma's index dates a corrected call at its correction, not at its first publication, so a lead measured against it can be 5 to 142 days too long. This lane takes no dates of its own; it runs the bench on each lane's signal file with the tender list that file names. Signal files that still name the lab's Hilma list (`lab/corpus_extra/fi-hilma-calls-2021.jsonl`): 1 (at 20:55 UTC there were 11; the other lanes have since pointed their files at first-publication lists of their own). For these the bench was run again with the list of first publications built by lane w4-forecast (70,288 calls, one per procedure; copy in `lab/signals/w4/matrix/_corpus/_firstpub/`). Every cell of these signals in the table is the re-count once it has run: 7 of 7 cells so far. A signal file that already names a first-publication list is run as it is.

| Signal | Index dates: counted, followed, median lead, verdict | First publications: counted, followed, median lead, verdict |
|---|---|---|
| `fi-construction-chain-fit-out` | 458, 57, 340 days, PARTIAL | 459, 69, 340 days, PARTIAL |

The two lists differ in more than dates (the first-publication list has one row per procedure and recovers calls hidden behind a correction), so counts can move as well as leads.

## Flow: which signal family warns about which kind of tender

Each signal that was followed by a tender is counted once, under the sector of the first tender that followed (its first CPV code). In the flow: signals joined by an identifier that are PROVEN or PARTIAL, and signals joined by organisation that are PROVEN. Only the lab's own signals and the wave-4 code registers are in it; the other wave-4 files are variants of signals already counted. A narrower cut of a signal already in the flow is left out, so the same notice is not counted twice.

| Signal family | medical | lab | construction | it | transport | energy | furniture | services | other | unknown | total |
|---|---|---|---|---|---|---|---|---|---|---|---|
| codes | 569 | 534 | 2,301 | 560 | 403 | 95 | 268 | 1,951 | 1,096 | 17,756 | 25,533 |
| plans | 37 | 5 | 140 | 36 | 43 | 12 | 11 | 333 | 123 | 222 | 962 |
| more | 139 | 5 | 4 | 2 | 13 | 53 | 5 | 266 | 62 | 0 | 549 |

"unknown" = the tender record has no CPV code. Signals in the flow: `codes-pe-cui` (13,379), `codes-zm-zppa-plan` (1,987), `it-cup-services` (1,777), `codes-gr-mis` (1,437), `it-cup-works-design` (809), `it-cup-supplies` (785), `uk-pipeline-notices-all` (739), `codes-gt-snip` (687), `codes-us-in-des` (653), `recurrence-bt95-next-tender-wording` (549), `codes-bg-umis-operations` (501), `codes-gr-pde` (497), `it-cui-programme-lines` (295), `codes-us-nc-stip` (273), `codes-us-ca-shopp` (212), `codes-us-fl-fpn` (203), `codes-lt-esinvesticijos` (179), `codes-eu-ft-grant` (178), `codes-bg-umis-ranking` (127), `codes-bg-housing-list` (125), `codes-hr-npoo` (124), `es-eqc-grants-2021` (124), `tw-public-review-of-tender-documents` (114), `codes-rw-umucyo-plan` (113), `codes-interreg-2127` (87), `codes-us-tx-csj` (87), `codes-it-sai-ted` (82), `codes-it-mase-waste` (73), `codes-ro-smis-2014-20` (70), `vn-contractor-selection-plans-medical-equipment` (69), `codes-us-fema-dr` (67), `es-eqc-grants-2024` (65), `codes-ro-smis-health` (57), `shape-esp-mn` (49), `codes-it-flood` (45), `codes-pl-abm` (44), `codes-it-mur-pnrr` (42), `codes-es-isciii` (41), `codes-hu-palyazat-rrf` (40), `codes-it-mit-water` (35), `codes-us-nyc-capital` (31), `codes-bg-mlsp` (28), `codes-pl-ncn` (25), `shape-fin-bc-aa99999` (24), `codes-interreg-ltpl` (21), `wb-procurement-plan-lines-medical` (21), `codes-it-health-research` (19), `us-dhs-acquisition-forecast` (19), `codes-co-bpin` (14), `codes-us-milcon` (14), `codes-cl-bip` (5), `codes-pt-pt2030` (3).

Left out as cuts of a signal already counted: `codes-co-bpin-ctei`, `codes-co-bpin-ctei-any`, `codes-co-bpin-ctei-competitive`, `codes-co-bpin-ctei-late30`, `codes-co-bpin-sgr`, `codes-co-bpin-sgr-late0`, `codes-co-bpin-sgr-late14`, `codes-co-bpin-sgr-late30`, `codes-co-bpin-sgr-late30-paz`, `codes-co-bpin-sgr-paz`, `codes-co-bpin-sgr-regional`, `codes-es-isciii-equipment`, `codes-gt-snip-title`, `codes-it-health-research-purchases`, `codes-it-mit-water-2w`, `codes-it-mit-water-2w-ted`, `codes-it-mit-water-594-ted`, `codes-it-mit-water-funded`, `codes-it-mit-water-funded-ted`, `codes-it-mit-water-ted`, `codes-it-sai-ted-150`, `codes-pl-ncn-agreement`, `codes-us-nc-stip-two-lists`, `codes-zm-zppa-plan-new`, `codes-zm-zppa-plan-open`, `it-cup-works-large`, `uk-pipeline-notices-medlab`.

## Measured in wave 3 outside the bench

Lane w3-cancellations measured, with its own stricter rule (same buyer, same 4-digit CPV, title at least 92% alike, within 365 days), what follows a result notice in which no lot was awarded. Baseline: the same rule after notices where every lot was awarded. These are not bench cards. Source: `signals/proof/w3-cancellations.md`.

| Sector or country | Predictions | New call within 365 days | Rate (95% interval) | Baseline (awarded) | Rate / baseline | Median lead |
|---|---|---|---|---|---|---|
| IT (48, 72, 302) | 4,017 | 1,142 | 28.4% (27.1 to 29.8) | 2.8% | 10.2 | 27 days |
| construction works (45) | 5,948 | 1,699 | 28.6% (27.4 to 29.7) | 5.5% | 5.2 | 25 days |
| design and engineering (71) | 4,213 | 1,130 | 26.8% (25.5 to 28.2) | 2.3% | 11.8 | 23 days |
| health and social services (85) | 913 | 273 | 29.9% (27.0 to 33.0) | 3.3% | 9.1 | 35 days |
| lab and measuring (38) | 1,143 | 437 | 38.2% (35.5 to 41.1) | 2.6% | 14.7 | 28 days |
| medical (CPV 33) | 4,272 | 1,526 | 35.7% (34.3 to 37.2) | 9.6% | 3.7 | 36 days |
| rest | 21,998 | 7,334 | 33.3% (32.7 to 34.0) | 7.0% | 4.8 | 28 days |
| DEU | 6,710 | 1,698 | 25.3% (24.3 to 26.4) | 5.5% | 4.6 | 25 days |
| POL | 5,597 | 2,328 | 41.6% (40.3 to 42.9) | 17.5% | 2.4 | 26 days |
| BGR | 3,228 | 1,153 | 35.7% (34.1 to 37.4) | 8.2% | 4.4 | 42 days |
| CZE | 2,795 | 1,308 | 46.8% (45.0 to 48.6) | 7.0% | 6.7 | 27 days |
| ESP | 2,775 | 839 | 30.2% (28.5 to 32.0) | 3.1% | 9.7 | 51 days |
| FRA | 1,980 | 420 | 21.2% (19.5 to 23.1) | 1.4% | 15.6 | 20 days |
| ROU | 1,933 | 1,059 | 54.8% (52.6 to 57.0) | 10.7% | 5.1 | 31 days |
| SWE | 1,740 | 476 | 27.4% (25.3 to 29.5) | 1.3% | 20.7 | 22 days |
| LTU | 1,547 | 529 | 34.2% (31.9 to 36.6) | 4.3% | 7.9 | 23 days |
| LVA | 1,409 | 667 | 47.3% (44.7 to 50.0) | 12.2% | 3.9 | 22 days |
| NLD | 1,330 | 201 | 15.1% (13.3 to 17.1) | 0.6% | 26.1 | 37 days |
| FIN | 1,265 | 359 | 28.4% (26.0 to 30.9) | 1.6% | 17.3 | 13 days |
| BEL | 1,176 | 231 | 19.6% (17.5 to 22.0) | 1.5% | 13.4 | 25 days |
| ITA | 1,107 | 97 | 8.8% (7.2 to 10.6) | 1.6% | 5.4 | 33 days |
| HUN | 988 | 388 | 39.3% (36.3 to 42.4) | 8.6% | 4.6 | 39 days |
| DNK | 863 | 253 | 29.3% (26.4 to 32.4) | 1.3% | 22.2 | 13 days |
| NOR | 785 | 242 | 30.8% (27.7 to 34.2) | 2.2% | 14.2 | 18 days |
| SVK | 749 | 261 | 34.8% (31.5 to 38.3) | 8.1% | 4.3 | 24 days |
| AUT | 604 | 201 | 33.3% (29.6 to 37.1) | 3.7% | 9.1 | 23 days |
| SVN | 592 | 192 | 32.4% (28.8 to 36.3) | 6.9% | 4.7 | 34.5 days |
| IRL | 576 | 65 | 11.3% (8.9 to 14.1) | 0.4% | 31.3 | 20 days |
| CHE | 571 | 22 | 3.9% (2.6 to 5.8) | 0.6% | 6.9 | 38.5 days |
| EST | 525 | 205 | 39.1% (35.0 to 43.3) | 8.3% | 4.7 | 32 days |
| MLT | 403 | 96 | 23.8% (19.9 to 28.2) |  |  | 40 days |
| PRT | 401 | 48 | 12.0% (9.2 to 15.5) | 5.7% | 2.1 | 66.5 days |
| GRC | 275 | 60 | 21.8% (17.3 to 27.1) | 5.6% | 3.9 | 14 days |

Lane w3-construction-ground (final) counted, for Finnish public buildings from 2018 on, how often a fit-out call that names the building follows a public trace within 3 years. Its list is complete (every building with the trace), so it is shown here; it is not a bench card. Baseline: the same search in the 3 years before the trace. The lane calls the rates a floor, because purchases inside framework contracts never name the building. These rates hold for this slice only. Source: `signals/proof/w3-construction-ground.md`, section 9.

| What was seen | Buildings | Fit-out call within 3 years | Rate (95% interval) | In the 3 years before | Note |
|---|---|---|---|---|---|
| Number of traces: 1 trace | 641 | 70 | 10.9% (8.7 to 13.6) | 8 (1.2%) |  |
| Number of traces: 2 traces | 463 | 74 | 16.0% (12.9 to 19.6) | 12 (2.6%) |  |
| Number of traces: 3 traces | 363 | 61 | 16.8% (13.3 to 21.0) | 10 (2.8%) |  |
| Number of traces: 4 traces | 229 | 47 | 20.5% (15.8 to 26.2) | 11 (4.8%) |  |
| Number of traces: 5 traces | 111 | 33 | 29.7% (22.0 to 38.8) | 7 (6.3%) |  |
| Number of traces: 6 traces | 47 | 13 | 27.7% (16.9 to 41.8) | 4 (8.5%) |  |
| One trace: demolition call | 48 | 15 | 31.2% (20.0 to 45.3) | 1 (2.1%) |  |
| One trace: project-management call | 64 | 16 | 25.0% (16.0 to 36.8) | 0 (0.0%) |  |
| One trace: works call | 353 | 72 | 20.4% (16.5 to 24.9) | 11 (3.1%) |  |
| One trace: map edit | 106 | 21 | 19.8% (13.3 to 28.4) | 3 (2.8%) |  |
| One trace: satellite bare ground | 111 | 20 | 18.0% (12.0 to 26.2) | 4 (3.6%) |  |
| One trace: design call | 127 | 21 | 16.5% (11.1 to 24.0) | 2 (1.6%) |  |
| One trace: permit decision | 318 | 48 | 15.1% (11.6 to 19.4) | 9 (2.8%) |  |
| One trace: recorded start | 273 | 39 | 14.3% (10.6 to 18.9) | 13 (4.8%) |  |
| One trace: energy certificate | 453 | 51 | 11.3% (8.7 to 14.5) | 12 (2.6%) |  |
| Two traces together: design call + satellite bare ground | 22 | 10 |  | 1 (4.5%) | too few (under 30 buildings): counts only |
| Two traces together: design call + map edit | 20 | 9 |  | 2 (10.0%) | too few (under 30 buildings): counts only |
| Two traces together: demolition call + permit | 20 | 8 |  | 1 (5.0%) | too few (under 30 buildings): counts only |
| Two traces together: project-management call + works call | 55 | 19 | 34.5% (23.4 to 47.8) | 1 (1.8%) |  |
| Two traces together: energy certificate + permit | 225 | 28 | 12.4% (8.8 to 17.4) | 5 (2.2%) |  |
| Two traces together: permit + map edit | 98 | 21 | 21.4% (14.5 to 30.6) | 4 (4.1%) |  |

Lane w3-orbit-sota (final): at 10 of 11 hospital buildings the first imaging tender came after the works start was seen from orbit, a median 12 months later. That is 11 buildings, chosen because their tenders are known. It is too few for a rate and not a complete event list, so it is not a row of the table. Source: `signals/proof/w3-orbit-sota.md`.

The code registers of lane w3-codes-wide that have a complete event list were turned into signal files by wave 4 (`codes-*`) and are rows of the main table. Its other registers are measured in `signals/proof/w3-codes-wide.md` and are not repeated here.

## Hand check of the PROVEN cells

The lead's note of 22:15 UTC names three ways a card can say PROVEN wrongly: (a) a tender list with a few rows far earlier than the rest lowers the random-day share; (b) a first-sighting rule, where random days before the first sighting are empty by construction; (c) a join where a hand read finds a different purchase. Each PROVEN card this lane made was checked for these. No card is edited: a card that does not hold gets a file in `wave4/caveats/`, and the tables above show the corrected verdict.

- PROVEN cards made by this lane (a cut by sector or country, or a whole file that this lane ran itself): 971. Read by hand so far: 703 cards, 13,734 hits (20 per card, spread evenly over the leads from shortest to longest, or all hits if fewer). 506 of the hits read are not what the rule promises; 576 more could not be decided from the text.
- How a hit was read: the signal's date, organisation and text against the buyer, title and date of the first tender that followed. A hit is wrong when the buyer is another organisation (a name inside another name) or the tender is plainly not what the rule sentence promises. The readers judged from these texts; they did not open the notices.
- (c) A card is marked down when 2 or more of the hits read are wrong and, with that share taken off, the lower end of the rate falls under 10% or (for a join by organisation) the lift falls under 1.5 or its lower end under 1.2. These are this lane's estimates, not bench runs. Cards marked down for this: 36.
- (c) A different purchase that is right by the rule. Many rules joined by organisation promise only a call of the same CPV class or group from the same buyer. Such a hit is right by the rule and still not the purchase the signal is about. Of the hits read, 826 are of this kind. A card is marked down when half or more of the hits read are a different purchase, or when the rate of the same purchase has a lower end under 10%. Cards marked down for this: 22. Cards with 30% or more different purchases among the hits read: 87 (`cancelled-tenders` all ESP 8 of 20, `cancelled-tenders` it POL 8 of 20, `cancelled-tenders` other BGR 8 of 20, `cancelled-tenders` services DEU 14 of 20, `cancelled-tenders` services ESP 7 of 20, `cancelled-tenders-same-object` medical ITA 11 of 20, `contract-end-no-options` all DEU 17 of 20, `contract-end-same-object` construction BGR 7 of 20, `contract-end-same-object` it 11 of 20, `fi-budget-lines-vehicles-calyear` transport 7 of 20, `frt-es-pliegos-annulled` services 6 of 20, `frt-es-pliegos-inadmitted` all 7 of 20, `market-consultation-notices` all FIN 11 of 20, `market-consultation-notices` all NLD 11 of 20, `market-consultation-notices` other NLD 6 of 20, `market-consultation-notices` other 7 of 20, `market-consultation-notices` services NLD 8 of 20, `market-consultation-notices` services 13 of 20, `recurrence-bt95-next-tender-wording` all DEU 7 of 20, `recurrence-bt95-next-tender-wording` all POL 8 of 20, `recurrence-bt95-next-tender-wording` services 7 of 20, `ted-prior-notices` all DEU 12 of 20, `ted-prior-notices` all ESP 6 of 20, `ted-prior-notices` all FIN 13 of 20, `ted-prior-notices` all NLD 14 of 20, `ted-prior-notices` all NOR 9 of 20, `ted-prior-notices` construction DEU 9 of 20, `ted-prior-notices` construction 8 of 20, `ted-prior-notices` it ESP 8 of 20, `ted-prior-notices` it 8 of 20, `ted-prior-notices` other NLD 7 of 20, `ted-prior-notices` other 6 of 20, `ted-prior-notices` services NLD 8 of 20, `ted-prior-notices` transport ESP 8 of 20, `ted-prior-notices` transport 6 of 20, `ted-prior-notices-medical-lab` lab 8 of 20, `w4-device-lists-pl-kpo-org` all 6 of 20, `w4-exhaust-bt95-month-or-quarter-country-fin` all 10 of 20, `w4-exhaust-bt95-month-or-quarter-country-hun` all 8 of 20, `w4-exhaust-bt95-month-or-quarter-country-pol` all 6 of 20). The lab cards of the same rules over all sectors (prior notices, tenders with no winner, contract ends) were not read by this lane; the same caution applies to them.
- (a) For each card the tenders of the signals' own organisations that pass the rule's filter were counted per month over the whole tender data. The card is marked down when more than 20% of the period of the random days lies before 5% of the tenders have appeared and the lift, scaled to the rest of the period, falls under 1.5 (lower end under 1.2). Only joins by organisation are tested this way; for a join by identifier the bench verdict does not use the lift. Checked: 712 cards. A thin start was found in 78 of them: 66 joined by code (verdict not touched, figure starred) and 12 joined by organisation. Marked down: 2.
- (b) The readers also read each rule and the note on how its signals were collected, and flagged a rule whose signals are a first sighting and whose tenders cannot exist before it. Flagged joins by code: 183 cards. There the bench verdict does not use the times-better figure, so the verdict stands, and the figure is starred in every table and no longer used to rank a signal. Flagged joins by organisation: 19 cards. The rule asks for a tender that carries the same project or job name, which cannot exist before the signal, so the random-day share is near zero by construction and the times-better figure proves nothing. These are shown as PARTIAL; their rate and lead stand. The flag is a reader's judgement from the rule and the collection note. Readers did not flag every rule that looks for one named object: the cells in the next bullet have the same near-zero random-day share and stay PROVEN, and their times-better figure should not be quoted either.
- A caution on large times-better figures. 19 PROVEN cells joined by organisation have a random-day share under 2%. Most are rules that look for one named object, which the buyer tenders once; the figure is then large by arithmetic. Read the rate and the lead of these cells, not the size of the figure: `w4f-ted-prior-notices-same-object` all NLD (0.8% on random days, 38.3 times), `w4-exhaust-pin-planned-date-all-same-object` all NLD (0.8% on random days, 35.0 times), `w4pi-es-boe-statewater-display` construction (1.5% on random days, 24.6 times), `w4pi-es-boe-statewater-display` all (1.7% on random days, 21.6 times), `w4s-excl-es-clean-h2h-market-date` all (0.9% on random days, 21.3 times), `w4cd-ted-construction-supplies-nowinner` all DNK (1.3% on random days, 18.2 times), `w4pi-cat-dogc-water-display` construction (1.4% on random days, 17.8 times), `w4-exhaust-mkt-sco-pcs-pin-medical` lab (0.6% on random days, 17.2 times), `w4-precursors-czsk-admin` all (1.9% on random days, 17.0 times), `w4pi-cat-dogc-water-display` all (1.7% on random days, 15.5 times), `w4-exhaust-pin-planned-date-all-same-object` all NOR (0.9% on random days, 15.5 times), `w4cd-ted-susp-review` all NLD (1.9% on random days, 15.3 times), `w4f-fi-hilma-plan-entries-same-object` it (0.9% on random days, 15.3 times), `no-doffin-planning-notice-medical-lab-title-three-words` medical (1.9% on random days, 10.9 times), `w4-exhaust-portal-no-doffin-national-advisory-same-object-other` services (1.7% on random days, 10.0 times), `w4f-fi-hilma-plan-entries-same-object` construction (1.4% on random days, 9.4 times), `w4-precursors-ptes-design` all (1.8% on random days, 8.8 times), `cancelled-tenders-same-object` lab DEU (1.9% on random days, 7.8 times), `w4s-excl-es-clean-regional-no-osakidetza` all (1.7% on random days, 7.3 times).
- PROVEN cards of this lane not read by hand (the card came in after the last round of reading): 35. They carry no `hand_check` entry in `matrix.json`.
- The all-sectors row of a signal that has a lab card is the lab's card, not this lane's; its own lane checks it. Where a lane wrote a caveat for its signal, every cell of that signal here is shown no better than that caveat: 289 cells of 132 signals.

Cards of this lane that do not hold (108):

| Cell | Bench verdict | Shown as | Why |
|---|---|---|---|
| A tender ends with no winner, all sectors (`cancelled-tenders`): Other goods, BGR | PROVEN | PARTIAL | Card: 54 of 100 (54.0%). read by hand, 2 of 20 hits are not what the rule promises (Hit 10: signal is the Plovdiv district Trakia, the tender buyer is the Plovdiv municipality itself (a different contracting body). Hit 14: signal is the Technical University (Sofia), the tender buyer is the Technical University of Gabrovo.); with that share taken off, 49 of 100 signals are followed by the tender (48.6%, lower end 39.0%) and our estimate of the lift is 1.57 (lower end 1.12). |
| A tender ends with no winner, all sectors (`cancelled-tenders`): Services, DEU | PROVEN | PARTIAL | Card: 79 of 152 (52.0%). read by hand, 14 of 20 hits are a different purchase from the one the signal is about (the rule counts any call of the same class from the same buyer); the same purchase follows about 24 of 152 signals (15.6%, lower end 10.7%). |
| A tender ends with no winner, and the same object comes back (`cancelled-tenders-same-object`): Medical (CPV 33), ITA | PROVEN | PARTIAL | Card: 219 of 1538 (14.2%). read by hand, 11 of 20 hits are not what the rule promises (Same hospital but a plainly different purchase: 3 sterile material then surgery devices, 5 eye devices then an antibiogram system, 7 pain therapy then electrophysiology, 8 dental consumables then immunohaematology, 9 endoscopy then non-sterile devices, 10 blood-count analysers then histology processors, 11-15 anaesthesia devices then paper, electrodes and gel (five signals on one call).); with that share taken off, 99 of 1538 signals are followed by the tender (6.4%, lower end 5.3%) and our estimate of the lift is 0.75 (lower end 0.61). |
| A tender ends with no winner, and the same object comes back (`cancelled-tenders-same-object`): Services, ITA | PROVEN | PARTIAL | Card: 305 of 2247 (13.6%). read by hand, 4 of 20 hits are not what the rule promises (8 insurance for a different municipality (central purchasing body with several clients); 9 and 14 a different waste type; 13 a different company (the buyer name is only contained in the signal name) and a different insurance policy.); with that share taken off, 244 of 2247 signals are followed by the tender (10.9%, lower end 9.6%) and our estimate of the lift is 1.54 (lower end 1.28). |
| A tender ends with no winner, and the same object comes back (`cancelled-tenders-same-object`): Transport (CPV 34, 60), ITA | PROVEN | PARTIAL | Card: 77 of 583 (13.2%). read by hand, 2 of 20 hits are not what the rule promises (10 is school transport for all primary and lower-secondary pupils, then a call only for pupils with disabilities; 20 is three all-wheel-drive trucks for provincial roads, then electric vehicles for a mountain community (a central purchasing body buying for different clients).); with that share taken off, 69 of 583 signals are followed by the tender (11.9%, lower end 9.5%) and our estimate of the lift is 1.88 (lower end 1.30). |
| Contract end date, contracts without option periods (`contract-end-no-options`): All sectors, DEU | PROVEN | PARTIAL | Card: 85 of 100 (85.0%). read by hand, 17 of 20 hits are a different purchase from the one the signal is about (the rule counts any call of the same class from the same buyer); the same purchase follows about 13 of 100 signals (12.8%, lower end 7.6%). |
| Contract end date, and the same object comes back (`contract-end-same-object`): All sectors, SVN | PROVEN | PARTIAL | Card: 279 of 1086 (25.7%). read by hand, 3 of 20 hits are not what the rule promises (Hit 5: cleaning of the Ljubljana premises vs cleaning of the Maribor and Lendava sites. Hit 12: design documents for road deviations at railway crossings vs design documents for road infrastructure in the Rudnik area. Hit 14: protection equipment for substations Lenart and Ljutomer vs Lendava and Ptuj.); with that share taken off, 237 of 1086 signals are followed by the tender (21.8%, lower end 19.5%) and our estimate of the lift is 1.27 (lower end 1.08). |
| Contract end date, and the same object comes back (`contract-end-same-object`): Construction and design (CPV 45, 71), BGR | PROVEN | PARTIAL | Card: 226 of 495 (45.7%). read by hand, 7 of 20 hits are not what the rule promises (Construction-supervision calls share a generic title start but are for other works: hits 3, 12, 17, 18 name a different building or site (school vs lots of other sites, street lighting vs school, sewer vs sports complex); hits 10, 15, 19 do not even share the title start and are for other projects.); with that share taken off, 147 of 495 signals are followed by the tender (29.7%, lower end 25.8%) and our estimate of the lift is 1.30 (lower end 1.08). |
| Contract end date, and the same object comes back (`contract-end-same-object`): Furniture (CPV 39) | PROVEN | PARTIAL | Card: 210 of 1312 (16.0%). read by hand, 2 of 20 hits are not what the rule promises (Hit 6: furniture for a new pavilion vs furniture for a materials depot, another investment object. Hit 16: water heaters and gas boilers vs electrical material and door drives.); with that share taken off, 189 of 1312 signals are followed by the tender (14.4%, lower end 12.6%) and our estimate of the lift is 1.45 (lower end 1.18). |
| Contract end date, and the same object comes back (`contract-end-same-object`): IT (CPV 48, 72), CZE | PROVEN | PARTIAL | Card: 33 of 220 (15.0%). read by hand, 2 of 20 hits are not what the rule promises (Hit 4: same project title start but a different purchase (hardware purchase vs added protection elements). Hit 7: identity management system vs PIM/PAM privileged-account solution, a different system with the same title start.); with that share taken off, 30 of 220 signals are followed by the tender (13.5%, lower end 9.6%) and our estimate of the lift is 2.32 (lower end 1.26). |
| Contract end date, and the same object comes back (`contract-end-same-object`): IT (CPV 48, 72), POL | PROVEN | PARTIAL | Card: 130 of 476 (27.3%). read by hand, 2 of 20 hits are not what the rule promises (Hit 3: support for i2 Analyst's Notebook vs support for Opentext Universal CMDB, a different product. Hit 7: time licences for containerisation software vs for automation software, a different product.); with that share taken off, 117 of 476 signals are followed by the tender (24.6%, lower end 20.9%) and our estimate of the lift is 1.52 (lower end 1.18). |
| Contract end date, and the same object comes back (`contract-end-same-object`): IT (CPV 48, 72) | PROVEN | PARTIAL | Card: 441 of 2533 (17.4%). read by hand, 11 of 20 hits are not what the rule promises (Only a boilerplate title start is shared and the object is another system or service: hits 1, 2, 4, 6, 8, 9 (one shared-services health buyer, a different system each time), 3 (backup array vs AI platform), 5 (dictionary app vs survey app), 7 (two different systems), 11 (Oracle vs VMware warranty), 16 (project coordination vs mobility observatory).); with that share taken off, 198 of 2533 signals are followed by the tender (7.8%, lower end 6.9%) and our estimate of the lift is 0.68 (lower end 0.59). |
| Contract end date, and the same object comes back (`contract-end-same-object`): Laboratory (CPV 38), ROU | PROVEN | PARTIAL | Card: 31 of 213 (14.6%). read by hand, 4 of 20 hits are not what the rule promises (Hits 12, 13, 14, 16 share only the first words of the title and are plainly another object: PD03 digital electronics vs package PD01; generic lab equipment vs construction-lab equipment for a campus project; HPGe detectors vs DSSD detectors and BGO shields; ion chromatograph vs mobile water-quality measuring system.); with that share taken off, 25 of 213 signals are followed by the tender (11.6%, lower end 8.0%) and our estimate of the lift is 1.90 (lower end 1.03). |
| Contract end date, and the same object comes back (`contract-end-same-object`): Medical (CPV 33), ROU | PROVEN | PARTIAL | Card: 775 of 1464 (52.9%). read by hand, 4 of 20 hits are not what the rule promises (Same boilerplate title start but another product: hit 2 antivirals vs antineoplastics, hit 13 dermatology drugs vs anti-inflammatory drugs, hit 16 reagents for COBAS analysers vs for the Atellica analyser, hit 20 diabetes consumables vs laboratory consumables.); with that share taken off, 620 of 1464 signals are followed by the tender (42.3%, lower end 39.8%) and our estimate of the lift is 1.24 (lower end 1.14). |
| Finland: vehicles named in county plans, calendar-year window (sensitivity variant) (`fi-budget-lines-vehicles-calyear`): Transport (CPV 34, 60) | PROVEN | PARTIAL | Card: 50 of 110 (45.5%). read by hand, 7 of 20 hits are not what the rule promises (Buyer and item match in all 20, but in hits 7, 10, 11, 14, 17, 19, 20 the tender is dated after the end of budget year Y (e.g. item for 2024, tender June 2025), which the rule sentence excludes ("inside the budget year Y").); with that share taken off, 32 of 110 signals are followed by the tender (29.5%, lower end 21.8%) and our estimate of the lift is 1.13 (lower end 0.78). |
| Spain: appeal against the tender documents not admitted (control class) (`frt-es-pliegos-inadmitted`): All sectors | PROVEN | PARTIAL | Card: 57 of 305 (18.7%). read by hand, 7 of 20 hits are not what the rule promises (Hit 2: other transport area of the same authority. Hits 11-13: school transport in three provinces joined to one special-needs support service call for Cordoba. Hit 15: technical assistance vs the works contract. Hit 16: library activities vs library access control. Hit 17: visitor service vs exhibition assembly.); with that share taken off, 37 of 305 signals are followed by the tender (12.1%, lower end 8.9%) and our estimate of the lift is 1.91 (lower end 1.18). |
| A direct award bridges the time until the new tender (`frt-ted-bridge-direct-award`): All sectors, DEU | PROVEN | PARTIAL | Card: 31 of 154 (20.1%). read by hand, 3 of 20 hits are not what the rule promises (Hit 5: same charity but transport for a workshop in Dachau vs a school in Rosenheim, another object. Hit 9: Saarbrücken transport association vs Saarpfalz-Kreis, another buyer and line bundle. Hit 14: Bundeswehr service centre Munster vs Münster, another body and another site.); with that share taken off, 26 of 154 signals are followed by the tender (17.1%, lower end 12.0%) and our estimate of the lift is 1.85 (lower end 1.04). |
| Market consultation notice before the tender (`market-consultation-notices`): All sectors, FIN | PROVEN | PARTIAL | Card: 91 of 114 (79.8%). read by hand, 11 of 20 hits are a different purchase from the one the signal is about (the rule counts any call of the same class from the same buyer; of these, 1 wrong by the rule itself: Hit 2: signal from a university of applied sciences in Jyvaskyla, tender from the University of Helsinki, a different organisation.); the same purchase follows about 41 of 114 signals (35.9%, lower end 27.7%). |
| Market consultation notice before the tender (`market-consultation-notices`): All sectors, NLD | PROVEN | PARTIAL | Card: 274 of 391 (70.1%). read by hand, 11 of 20 hits are a different purchase from the one the signal is about (the rule counts any call of the same class from the same buyer); the same purchase follows about 123 of 391 signals (31.5%, lower end 27.1%). |
| Market consultation notice before the tender (`market-consultation-notices`): Services | PROVEN | PARTIAL | Card: 141 of 231 (61.0%). read by hand, 13 of 20 hits are a different purchase from the one the signal is about (the rule counts any call of the same class from the same buyer); the same purchase follows about 49 of 231 signals (21.4%, lower end 16.6%). |
| TED BT-95: the buyer states when the next tender comes (next-tender wording) (`recurrence-bt95-next-tender-wording`): Energy (CPV 09, 65) | PROVEN | PARTIAL | Card: 53 of 94 (56.4%). read by hand, 3 of 20 hits are not what the rule promises (Hits 5 and 6: a hospital in Zgorzelec is matched to a gas tender of the municipality of Ropczyce; hit 8: the municipality of Veliko Tarnovo is matched to a tender of the municipality of Elena. Different buyers.); with that share taken off, 45 of 94 signals are followed by the tender (47.9%, lower end 38.1%) and our estimate of the lift is 1.48 (lower end 1.05). |
| The buyer announces its plan: prior information notice, all sectors (`ted-prior-notices`): All sectors, DEU | PROVEN | PARTIAL | Card: 396 of 599 (66.1%). read by hand, 12 of 20 hits are a different purchase from the one the signal is about (the rule counts any call of the same class from the same buyer); the same purchase follows about 158 of 599 signals (26.4%, lower end 23.1%). |
| The buyer announces its plan: prior information notice, all sectors (`ted-prior-notices`): All sectors, FIN | PROVEN | PARTIAL | Card: 237 of 295 (80.3%). read by hand, 13 of 20 hits are a different purchase from the one the signal is about (the rule counts any call of the same class from the same buyer; of these, 1 wrong by the rule itself: Hit 6: signal is from the city of Jyväskylä (day-care electrical works), the tender buyer is the national transport infrastructure agency with a works contract near Jyväskylä; matched on the place name.); the same purchase follows about 83 of 295 signals (28.1%, lower end 23.3%). |
| The buyer announces its plan: prior information notice, all sectors (`ted-prior-notices`): All sectors, NLD | PROVEN | PARTIAL | Card: 249 of 357 (69.7%). read by hand, 14 of 20 hits are a different purchase from the one the signal is about (the rule counts any call of the same class from the same buyer); the same purchase follows about 75 of 357 signals (20.9%, lower end 17.0%). |
| Poland: hospital on a Ministry of Health ranking list of National Recovery Plan (KPO) health investments -> its own medical-supplies tender naming KPO (`w4-device-lists-pl-kpo-org`): All sectors | PROVEN | PARTIAL | Card: 185 of 494 (37.4%). first-sighting rule: Each signal is the project's first appearance as supported on the ranking list, and a call naming the recovery plan can hardly exist for that hospital before it is supported, so the random-day share (0.0086) is near empty by construction and the lift of 39 is ; random days before the first sighting are empty by construction, so the random-day share (0.9%) is too low and the lift of 39.23 is not shown as proven. |
| Poland: hospital on a KPO health ranking list -> its own medical-supplies tender naming KPO and the list's field (cardiology, oncology, long-term care) (`w4-device-lists-pl-kpo-org-field`): All sectors | PROVEN | PARTIAL | Card: 143 of 494 (28.9%). first-sighting rule: Each signal is the first appearance of the project as supported on a ranking list and the counted tender must name the programme and the field of that list, which a hospital can hardly publish before support is granted; the card shows a random-day share of 0.0; random days before the first sighting are empty by construction, so the random-day share (0.0%) is too low and the lift of 287.0 is not shown as proven. |
| Romania: on a Ministry of Health list of PNRR-funded medical equipment projects -> own tender (any CPV) naming PNRR and the investment (`w4-device-lists-ro-pnrr-health-list-org-anycpv`): All sectors | PROVEN | PARTIAL | Card: 64 of 184 (34.8%). first-sighting rule: Each signal is the first public appearance of the funded project on the approved list, and a call whose text names the programme and that investment can hardly exist before the project is approved, so random days before the signal are near empty by constructio; random days before the first sighting are empty by construction, so the random-day share (7.0%) is too low and the lift of 4.8 is not shown as proven. |
| TED next-notice field (day, month or quarter stated), buyers in FIN (`w4-exhaust-bt95-month-or-quarter-country-fin`): All sectors | PROVEN | PARTIAL | Card: 41 of 82 (50.0%). read by hand, 10 of 20 hits are a different purchase from the one the signal is about (the rule counts any call of the same class from the same buyer; of these, 3 wrong by the rule itself: Different buyer: hits 10 and 12 pair a notice of one municipality with a call of another municipality; hit 20 pairs one waste company with a different waste company.); the same purchase follows about 20 of 82 signals (25.0%, lower end 16.9%). |
| TED next-notice field: the buyer names a day, month or quarter (stated date 15 to 26 months ahead) (`w4-exhaust-bt95-month-or-quarter-horizon-15-to-26-months`): All sectors, BGR | PROVEN | PARTIAL | The card of the whole signal has a caveat (lane w4-matrix): Card: 1853 of 3028 (61.2%). read by hand, 2 of 20 hits are not what the rule promises (Hit 2: one French town hall matched to the cleaning call of another town; hit 4: a sports centre company in one Polish town matched to the electricity call of a municipality elsewhere.); with that share taken off, 1668 of 3028 signals are followed by the tender (55.1%, lower end 53.3%) and our estimate of the lift is 1.39 (lower end 1.31). |
| TED next-notice field: the buyer names a day, month or quarter (stated date 15 to 26 months ahead) (`w4-exhaust-bt95-month-or-quarter-horizon-15-to-26-months`): All sectors | PROVEN | PARTIAL | Card: 1853 of 3028 (61.2%). read by hand, 2 of 20 hits are not what the rule promises (Hit 2: one French town hall matched to the cleaning call of another town; hit 4: a sports centre company in one Polish town matched to the electricity call of a municipality elsewhere.); with that share taken off, 1668 of 3028 signals are followed by the tender (55.1%, lower end 53.3%) and our estimate of the lift is 1.39 (lower end 1.31). |
| TED next-notice field: the buyer names a day, month or quarter (stated date 15 to 26 months ahead) (`w4-exhaust-bt95-month-or-quarter-horizon-15-to-26-months`): Energy (CPV 09, 65) | PROVEN | PARTIAL | The card of the whole signal has a caveat (lane w4-matrix): Card: 1853 of 3028 (61.2%). read by hand, 2 of 20 hits are not what the rule promises (Hit 2: one French town hall matched to the cleaning call of another town; hit 4: a sports centre company in one Polish town matched to the electricity call of a municipality elsewhere.); with that share taken off, 1668 of 3028 signals are followed by the tender (55.1%, lower end 53.3%) and our estimate of the lift is 1.39 (lower end 1.31). |
| TED next-notice field: the buyer names a day, month or quarter (stated date 15 to 26 months ahead) (`w4-exhaust-bt95-month-or-quarter-horizon-15-to-26-months`): Other goods | PROVEN | PARTIAL | The card of the whole signal has a caveat (lane w4-matrix): Card: 1853 of 3028 (61.2%). read by hand, 2 of 20 hits are not what the rule promises (Hit 2: one French town hall matched to the cleaning call of another town; hit 4: a sports centre company in one Polish town matched to the electricity call of a municipality elsewhere.); with that share taken off, 1668 of 3028 signals are followed by the tender (55.1%, lower end 53.3%) and our estimate of the lift is 1.39 (lower end 1.31). |
| TED next-notice field: the buyer names a day, month or quarter (stated date 15 to 26 months ahead) (`w4-exhaust-bt95-month-or-quarter-horizon-15-to-26-months`): Transport (CPV 34, 60) | PROVEN | PARTIAL | The card of the whole signal has a caveat (lane w4-matrix): Card: 1853 of 3028 (61.2%). read by hand, 2 of 20 hits are not what the rule promises (Hit 2: one French town hall matched to the cleaning call of another town; hit 4: a sports centre company in one Polish town matched to the electricity call of a municipality elsewhere.); with that share taken off, 1668 of 3028 signals are followed by the tender (55.1%, lower end 53.3%) and our estimate of the lift is 1.39 (lower end 1.31). |
| TED next-notice field: the buyer names a day, month or quarter (stated date more than 26 months ahead) (`w4-exhaust-bt95-month-or-quarter-horizon-over-26-months`): All sectors, FRA | PROVEN | PARTIAL | Card: 1082 of 3975 (27.2%). read by hand, 2 of 20 hits are not what the rule promises (Different buyer: hit 6 pairs informatique CDC (IT subsidiary) with Caisse des Dépôts et Consignations and the object differs too, hit 8 pairs commune de Sanary-sur-Mer with commune de Six-Fours-les-Plages.); with that share taken off, 974 of 3975 signals are followed by the tender (24.5%, lower end 23.2%) and our estimate of the lift is 1.45 (lower end 1.33). |
| TED next-notice field: the buyer names a day, month or quarter (stated date at most 15 months ahead) (`w4-exhaust-bt95-month-or-quarter-horizon-to-15-months`): All sectors, BGR | PROVEN | PARTIAL | The card of the whole signal has a caveat (lane w4-matrix): Card: 5870 of 8069 (72.7%). read by hand, 2 of 20 hits are not what the rule promises (Hit 3 is a different forest district with a similar name (one name is contained in the other); hit 12 is a municipal utility company in one town vs another town as buyer. Hits 1, 2, 4, 8, 10, 19, 20 are the same buyer but another purchase.); with that share taken off, 5283 of 8069 signals are followed by the tender (65.5%, lower end 64.4%) and our estimate of the lift is 1.49 (lower end 1.46). |
| TED next-notice field: the buyer names a day, month or quarter (stated date at most 15 months ahead) (`w4-exhaust-bt95-month-or-quarter-horizon-to-15-months`): All sectors, FRA | PROVEN | PARTIAL | The card of the whole signal has a caveat (lane w4-matrix): Card: 5870 of 8069 (72.7%). read by hand, 2 of 20 hits are not what the rule promises (Hit 3 is a different forest district with a similar name (one name is contained in the other); hit 12 is a municipal utility company in one town vs another town as buyer. Hits 1, 2, 4, 8, 10, 19, 20 are the same buyer but another purchase.); with that share taken off, 5283 of 8069 signals are followed by the tender (65.5%, lower end 64.4%) and our estimate of the lift is 1.49 (lower end 1.46). |
| TED next-notice field: the buyer names a day, month or quarter (stated date at most 15 months ahead) (`w4-exhaust-bt95-month-or-quarter-horizon-to-15-months`): All sectors, HUN | PROVEN | PARTIAL | The card of the whole signal has a caveat (lane w4-matrix): Card: 5870 of 8069 (72.7%). read by hand, 2 of 20 hits are not what the rule promises (Hit 3 is a different forest district with a similar name (one name is contained in the other); hit 12 is a municipal utility company in one town vs another town as buyer. Hits 1, 2, 4, 8, 10, 19, 20 are the same buyer but another purchase.); with that share taken off, 5283 of 8069 signals are followed by the tender (65.5%, lower end 64.4%) and our estimate of the lift is 1.49 (lower end 1.46). |
| TED next-notice field: the buyer names a day, month or quarter (stated date at most 15 months ahead) (`w4-exhaust-bt95-month-or-quarter-horizon-to-15-months`): All sectors, POL | PROVEN | PARTIAL | The card of the whole signal has a caveat (lane w4-matrix): Card: 5870 of 8069 (72.7%). read by hand, 2 of 20 hits are not what the rule promises (Hit 3 is a different forest district with a similar name (one name is contained in the other); hit 12 is a municipal utility company in one town vs another town as buyer. Hits 1, 2, 4, 8, 10, 19, 20 are the same buyer but another purchase.); with that share taken off, 5283 of 8069 signals are followed by the tender (65.5%, lower end 64.4%) and our estimate of the lift is 1.49 (lower end 1.46). |
| TED next-notice field: the buyer names a day, month or quarter (stated date at most 15 months ahead) (`w4-exhaust-bt95-month-or-quarter-horizon-to-15-months`): All sectors | PROVEN | PARTIAL | Card: 5870 of 8069 (72.7%). read by hand, 2 of 20 hits are not what the rule promises (Hit 3 is a different forest district with a similar name (one name is contained in the other); hit 12 is a municipal utility company in one town vs another town as buyer. Hits 1, 2, 4, 8, 10, 19, 20 are the same buyer but another purchase.); with that share taken off, 5283 of 8069 signals are followed by the tender (65.5%, lower end 64.4%) and our estimate of the lift is 1.49 (lower end 1.46). |
| TED next-notice field: the buyer names a day, month or quarter (stated date at most 15 months ahead) (`w4-exhaust-bt95-month-or-quarter-horizon-to-15-months`): Transport (CPV 34, 60) | PROVEN | PARTIAL | The card of the whole signal has a caveat (lane w4-matrix): Card: 5870 of 8069 (72.7%). read by hand, 2 of 20 hits are not what the rule promises (Hit 3 is a different forest district with a similar name (one name is contained in the other); hit 12 is a municipal utility company in one town vs another town as buyer. Hits 1, 2, 4, 8, 10, 19, 20 are the same buyer but another purchase.); with that share taken off, 5283 of 8069 signals are followed by the tender (65.5%, lower end 64.4%) and our estimate of the lift is 1.49 (lower end 1.46). |
| TED next-notice field, buyers in POL (`w4-exhaust-bt95-next-notice-country-pol`): All sectors | PROVEN | PARTIAL | Card: 8279 of 11228 (73.7%). read by hand, 2 of 20 hits are not what the rule promises (Hit 8 is another municipality (name contained in a longer municipality name); hit 15 pairs an interior-ministry health unit with a generic-named health unit buying for another town. Hits 3, 4, 20 are the same national body but another regional unit and another area; hit 5 has a generic buyer name without town. Hits 1, 16, 19 same buyer, other purchase.); with that share taken off, 7451 of 11228 signals are followed by the tender (66.4%, lower end 65.5%) and our estimate of the lift is 1.42 (lower end 1.40). |
| TED next-notice field, eForms only (2023 to 2026) (`w4-exhaust-bt95-next-notice-eforms`): All sectors, POL | PROVEN | PARTIAL | Card: 416 of 547 (76.1%). read by hand, 2 of 20 hits are not what the rule promises (Different buyer: hit 6 pairs the health care unit in Bełżyce with a like-named unit buying for Głubczyce, hit 15 pairs Gmina Miasta Jaworzno with Oświetlenie Uliczne i Drogowe sp. z o.o. (another purchasing group).); with that share taken off, 374 of 547 signals are followed by the tender (68.4%, lower end 64.4%) and our estimate of the lift is 1.43 (lower end 1.30). |
| TED next-notice field: the buyer names a day, month or quarter (`w4-exhaust-bt95-stated-month-or-quarter`): All sectors, BGR | PROVEN | PARTIAL | The card of the whole signal has a caveat (lane w4-matrix): Card: 9720 of 17162 (56.6%). read by hand, 3 of 20 hits are not what the rule promises (Hits 2, 4 and 8: the tender's buyer is a like-named body in another town (health care unit, county road authority, county hospital), not the organisation that published the notice.); with that share taken off, 8262 of 17162 signals are followed by the tender (48.1%, lower end 47.4%) and our estimate of the lift is 1.37 (lower end 1.33). |
| TED next-notice field: the buyer names a day, month or quarter (`w4-exhaust-bt95-stated-month-or-quarter`): All sectors, FIN | PROVEN | PARTIAL | The card of the whole signal has a caveat (lane w4-matrix): Card: 9720 of 17162 (56.6%). read by hand, 3 of 20 hits are not what the rule promises (Hits 2, 4 and 8: the tender's buyer is a like-named body in another town (health care unit, county road authority, county hospital), not the organisation that published the notice.); with that share taken off, 8262 of 17162 signals are followed by the tender (48.1%, lower end 47.4%) and our estimate of the lift is 1.37 (lower end 1.33). |
| TED next-notice field: the buyer names a day, month or quarter (`w4-exhaust-bt95-stated-month-or-quarter`): All sectors, FRA | PROVEN | PARTIAL | The card of the whole signal has a caveat (lane w4-matrix): Card: 9720 of 17162 (56.6%). read by hand, 3 of 20 hits are not what the rule promises (Hits 2, 4 and 8: the tender's buyer is a like-named body in another town (health care unit, county road authority, county hospital), not the organisation that published the notice.); with that share taken off, 8262 of 17162 signals are followed by the tender (48.1%, lower end 47.4%) and our estimate of the lift is 1.37 (lower end 1.33). |
| TED next-notice field: the buyer names a day, month or quarter (`w4-exhaust-bt95-stated-month-or-quarter`): All sectors, HUN | PROVEN | PARTIAL | The card of the whole signal has a caveat (lane w4-matrix): Card: 9720 of 17162 (56.6%). read by hand, 3 of 20 hits are not what the rule promises (Hits 2, 4 and 8: the tender's buyer is a like-named body in another town (health care unit, county road authority, county hospital), not the organisation that published the notice.); with that share taken off, 8262 of 17162 signals are followed by the tender (48.1%, lower end 47.4%) and our estimate of the lift is 1.37 (lower end 1.33). |
| TED next-notice field: the buyer names a day, month or quarter (`w4-exhaust-bt95-stated-month-or-quarter`): All sectors, POL | PROVEN | PARTIAL | The card of the whole signal has a caveat (lane w4-matrix): Card: 9720 of 17162 (56.6%). read by hand, 3 of 20 hits are not what the rule promises (Hits 2, 4 and 8: the tender's buyer is a like-named body in another town (health care unit, county road authority, county hospital), not the organisation that published the notice.); with that share taken off, 8262 of 17162 signals are followed by the tender (48.1%, lower end 47.4%) and our estimate of the lift is 1.37 (lower end 1.33). |
| TED next-notice field: the buyer names a day, month or quarter (`w4-exhaust-bt95-stated-month-or-quarter`): All sectors | PROVEN | PARTIAL | Card: 9720 of 17162 (56.6%). read by hand, 3 of 20 hits are not what the rule promises (Hits 2, 4 and 8: the tender's buyer is a like-named body in another town (health care unit, county road authority, county hospital), not the organisation that published the notice.); with that share taken off, 8262 of 17162 signals are followed by the tender (48.1%, lower end 47.4%) and our estimate of the lift is 1.37 (lower end 1.33). |
| TED next-notice field: the buyer names a day, month or quarter (`w4-exhaust-bt95-stated-month-or-quarter`): Furniture (CPV 39) | PROVEN | PARTIAL | The card of the whole signal has a caveat (lane w4-matrix): Card: 9720 of 17162 (56.6%). read by hand, 3 of 20 hits are not what the rule promises (Hits 2, 4 and 8: the tender's buyer is a like-named body in another town (health care unit, county road authority, county hospital), not the organisation that published the notice.); with that share taken off, 8262 of 17162 signals are followed by the tender (48.1%, lower end 47.4%) and our estimate of the lift is 1.37 (lower end 1.33). |
| TED next-notice field: the buyer names a day, month or quarter (same 5-digit CPV) (`w4-exhaust-bt95-stated-month-or-quarter-cpv5`): All sectors, BGR | PROVEN | PARTIAL | Card: 615 of 994 (61.9%). read by hand, 2 of 20 hits are not what the rule promises (Different buyer: hit 5 pairs Община Балчик with Община Каварна, hit 10 pairs the water utility of Търговище with the identically named water utility of Русе.); with that share taken off, 554 of 994 signals are followed by the tender (55.7%, lower end 52.6%) and our estimate of the lift is 1.49 (lower end 1.36). |
| TED next-notice field: the buyer names a day, month or quarter (same 5-digit CPV) (`w4-exhaust-bt95-stated-month-or-quarter-cpv5`): All sectors, FIN | PROVEN | PARTIAL | Card: 38 of 82 (46.3%). read by hand, 5 of 20 hits are not what the rule promises (Buyer is a different organisation: hits 10 and 17 pair Jämsän kaupunki with Kuhmoisten kunta, hit 11 pairs Varsinais-Suomen hyvinvointialue with HUS Group, hit 18 pairs Puolustuskiinteistöt with Puolustusvoimien logistiikkalaitos, hit 20 pairs Kymenlaakson Jäte Oy with Rosk n Roll Oy Ab.); with that share taken off, 28 of 82 signals are followed by the tender (34.8%, lower end 25.3%) and our estimate of the lift is 1.42 (lower end 0.92). |
| TED next-notice field: the buyer names a day, month or quarter (same 8-digit CPV) (`w4-exhaust-bt95-stated-month-or-quarter-cpv8`): All sectors, FIN | PROVEN | PARTIAL | Card: 37 of 82 (45.1%). read by hand, 10 of 20 hits are a different purchase from the one the signal is about (the rule counts any call of the same class from the same buyer; of these, 4 wrong by the rule itself: Hits 11, 17, 18 and 20 have a different buyer from the signal (another wellbeing region/hospital district, another municipality, defence logistics instead of defence properties, another waste company). Hits 1, 6, 9, 12, 13, 14 are the same buyer but a plainly different purchase.); the same purchase follows about 18 of 82 signals (22.6%, lower end 14.9%). |
| TED next-notice field: the buyer names a day, month or quarter (same title start) (`w4-exhaust-bt95-stated-month-or-quarter-same-object`): Furniture (CPV 39) | PROVEN | PARTIAL | Card: 37 of 255 (14.5%). read by hand, 2 of 20 hits are a different purchase from the one the signal is about (the rule counts any call of the same class from the same buyer); the same purchase follows about 33 of 255 signals (13.1%, lower end 9.5%). |
| TED next-notice field: the buyer names a day, month or quarter (same title start) (`w4-exhaust-bt95-stated-month-or-quarter-same-object`): Medical (CPV 33) | PROVEN | PARTIAL | Card: 967 of 2244 (43.1%). read by hand, 3 of 20 hits are not what the rule promises (Hits 1, 4, 13: same hospital and the same generic title start, but a different product family (care/auscultation devices vs sterile haemostatics two days later; electrophysiology vs pacing consumables; spine implants vs osteosynthesis implants). Hits 3 and 18 have a generic tender title, unsure.); with that share taken off, 822 of 2244 signals are followed by the tender (36.6%, lower end 34.7%) and our estimate of the lift is 1.32 (lower end 1.22). |
| Spain: preliminary market consultations on PLACSP, then the call for the same object (`w4-exhaust-mkt-es-placsp-consult-same-object`): Services | PROVEN | PARTIAL | Card: 222 of 1833 (12.1%). read by hand, 6 of 20 hits are not what the rule promises (Hits 3, 7, 8 and 19 are plainly another purchase by the same body (microscopy equipment vs guard service, youth training actions vs social economy plan, security service vs vehicle fuel, oceanography systems vs ship insurance); hit 1 is the same service for another region and hit 12 a different service (transport vs mounting) for the same exhibition.); with that share taken off, 155 of 1833 signals are followed by the tender (8.5%, lower end 7.3%) and our estimate of the lift is 1.99 (lower end 1.55). |
| TED prior notices with a planned date: lab, same 8-digit CPV (`w4-exhaust-pin-planned-date-sector-lab-cpv8`): All sectors | PROVEN | PARTIAL | Card: 582 of 906 (64.2%). read by hand, 10 of 20 hits are a different purchase from the one the signal is about (the rule counts any call of the same class from the same buyer); the same purchase follows about 291 of 906 signals (32.1%, lower end 29.2%). |
| TED prior notices: planned date at least 180 days ahead (`w4-exhaust-pin-planned-date-six-months-or-more-ahead`): All sectors, POL | PROVEN | PARTIAL | Card: 103 of 230 (44.8%). read by hand, 10 of 20 hits are a different purchase from the one the signal is about (the rule counts any call of the same class from the same buyer); the same purchase follows about 52 of 230 signals (22.4%, lower end 17.5%). |
| TED prior notices: planned date at least 180 days ahead (`w4-exhaust-pin-planned-date-six-months-or-more-ahead`): Other goods | PROVEN | PARTIAL | Card: 116 of 269 (43.1%). read by hand, 13 of 20 hits are a different purchase from the one the signal is about (the rule counts any call of the same class from the same buyer; of these, 1 wrong by the rule itself: Hit 18: signal is the national police, the tender is from the defence ministry, a different organisation (and a different object).); the same purchase follows about 41 of 269 signals (15.1%, lower end 11.3%). |
| TED prior notices: planned date at least 90 days ahead (`w4-exhaust-pin-planned-date-three-months-or-more-ahead`): All sectors, DNK | PROVEN | PARTIAL | Card: 186 of 304 (61.2%). read by hand, 11 of 20 hits are a different purchase from the one the signal is about (the rule counts any call of the same class from the same buyer; of these, 1 wrong by the rule itself: Hit 9: the signal is from Region Midtjylland, the tender is from Region Nordjylland, a different region; the text does not say it is a joint purchase.); the same purchase follows about 84 of 304 signals (27.5%, lower end 22.8%). |
| TED prior notices: planned date at least 90 days ahead (`w4-exhaust-pin-planned-date-three-months-or-more-ahead`): All sectors, FIN | PROVEN | PARTIAL | Card: 493 of 668 (73.8%). read by hand, 16 of 20 hits are a different purchase from the one the signal is about (the rule counts any call of the same class from the same buyer); the same purchase follows about 99 of 668 signals (14.8%, lower end 12.3%). |
| TED prior notices: planned date at least 90 days ahead (`w4-exhaust-pin-planned-date-three-months-or-more-ahead`): All sectors, LVA | PROVEN | PARTIAL | Card: 153 of 229 (66.8%). read by hand, 10 of 20 hits are a different purchase from the one the signal is about (the rule counts any call of the same class from the same buyer; of these, 1 wrong by the rule itself: Hit 20: the signal is from the state road company (Latvijas Valsts ceļi), the tender is from the foreign ministry (Ārlietu ministrija), a different body.); the same purchase follows about 76 of 229 signals (33.4%, lower end 27.6%). |
| TED prior notices: planned date at least 90 days ahead (`w4-exhaust-pin-planned-date-three-months-or-more-ahead`): All sectors, NLD | PROVEN | PARTIAL | Card: 358 of 668 (53.6%). read by hand, 12 of 20 hits are a different purchase from the one the signal is about (the rule counts any call of the same class from the same buyer; of these, 1 wrong by the rule itself: Hit 20: the signal is from the police (Politie), the tender is from the defence ministry (Ministerie van Defensie), a different body.); the same purchase follows about 143 of 668 signals (21.4%, lower end 18.5%). |
| TED prior notices: planned date at least 90 days ahead (`w4-exhaust-pin-planned-date-three-months-or-more-ahead`): All sectors, POL | PROVEN | PARTIAL | Card: 294 of 505 (58.2%). read by hand, 10 of 20 hits are a different purchase from the one the signal is about (the rule counts any call of the same class from the same buyer); the same purchase follows about 147 of 505 signals (29.1%, lower end 25.3%). |
| TED prior notices: planned date at least 90 days ahead (`w4-exhaust-pin-planned-date-three-months-or-more-ahead`): All sectors, SWE | PROVEN | PARTIAL | Card: 244 of 388 (62.9%). read by hand, 12 of 20 hits are a different purchase from the one the signal is about (the rule counts any call of the same class from the same buyer); the same purchase follows about 98 of 388 signals (25.2%, lower end 21.1%). |
| TED prior notices: planned date at least 60 days ahead, same 8-digit CPV (`w4-exhaust-pin-planned-date-two-months-or-more-ahead-cpv8`): All sectors, DEU | PROVEN | PARTIAL | The card of the whole signal has a caveat (lane w4-matrix): Card: 5429 of 9752 (55.7%). read by hand, 11 of 20 hits are a different purchase from the one the signal is about (the rule counts any call of the same class from the same buyer); the same purchase follows about 2443 of 9752 signals (25.1%, lower end 24.2%). |
| TED prior notices: planned date at least 60 days ahead, same 8-digit CPV (`w4-exhaust-pin-planned-date-two-months-or-more-ahead-cpv8`): All sectors, DNK | PROVEN | PARTIAL | The card of the whole signal has a caveat (lane w4-matrix): Card: 5429 of 9752 (55.7%). read by hand, 11 of 20 hits are a different purchase from the one the signal is about (the rule counts any call of the same class from the same buyer); the same purchase follows about 2443 of 9752 signals (25.1%, lower end 24.2%). |
| TED prior notices: planned date at least 60 days ahead, same 8-digit CPV (`w4-exhaust-pin-planned-date-two-months-or-more-ahead-cpv8`): All sectors, FIN | PROVEN | PARTIAL | The card of the whole signal has a caveat (lane w4-matrix): Card: 5429 of 9752 (55.7%). read by hand, 11 of 20 hits are a different purchase from the one the signal is about (the rule counts any call of the same class from the same buyer); the same purchase follows about 2443 of 9752 signals (25.1%, lower end 24.2%). |
| TED prior notices: planned date at least 60 days ahead, same 8-digit CPV (`w4-exhaust-pin-planned-date-two-months-or-more-ahead-cpv8`): All sectors, FRA | PROVEN | PARTIAL | The card of the whole signal has a caveat (lane w4-matrix): Card: 5429 of 9752 (55.7%). read by hand, 11 of 20 hits are a different purchase from the one the signal is about (the rule counts any call of the same class from the same buyer); the same purchase follows about 2443 of 9752 signals (25.1%, lower end 24.2%). |
| TED prior notices: planned date at least 60 days ahead, same 8-digit CPV (`w4-exhaust-pin-planned-date-two-months-or-more-ahead-cpv8`): All sectors, ITA | PROVEN | PARTIAL | The card of the whole signal has a caveat (lane w4-matrix): Card: 5429 of 9752 (55.7%). read by hand, 11 of 20 hits are a different purchase from the one the signal is about (the rule counts any call of the same class from the same buyer); the same purchase follows about 2443 of 9752 signals (25.1%, lower end 24.2%). |
| TED prior notices: planned date at least 60 days ahead, same 8-digit CPV (`w4-exhaust-pin-planned-date-two-months-or-more-ahead-cpv8`): All sectors, LVA | PROVEN | PARTIAL | The card of the whole signal has a caveat (lane w4-matrix): Card: 5429 of 9752 (55.7%). read by hand, 11 of 20 hits are a different purchase from the one the signal is about (the rule counts any call of the same class from the same buyer); the same purchase follows about 2443 of 9752 signals (25.1%, lower end 24.2%). |
| TED prior notices: planned date at least 60 days ahead, same 8-digit CPV (`w4-exhaust-pin-planned-date-two-months-or-more-ahead-cpv8`): All sectors, NLD | PROVEN | PARTIAL | The card of the whole signal has a caveat (lane w4-matrix): Card: 5429 of 9752 (55.7%). read by hand, 11 of 20 hits are a different purchase from the one the signal is about (the rule counts any call of the same class from the same buyer); the same purchase follows about 2443 of 9752 signals (25.1%, lower end 24.2%). |
| TED prior notices: planned date at least 60 days ahead, same 8-digit CPV (`w4-exhaust-pin-planned-date-two-months-or-more-ahead-cpv8`): All sectors, NOR | PROVEN | PARTIAL | The card of the whole signal has a caveat (lane w4-matrix): Card: 5429 of 9752 (55.7%). read by hand, 11 of 20 hits are a different purchase from the one the signal is about (the rule counts any call of the same class from the same buyer); the same purchase follows about 2443 of 9752 signals (25.1%, lower end 24.2%). |
| TED prior notices: planned date at least 60 days ahead, same 8-digit CPV (`w4-exhaust-pin-planned-date-two-months-or-more-ahead-cpv8`): All sectors, POL | PROVEN | PARTIAL | The card of the whole signal has a caveat (lane w4-matrix): Card: 5429 of 9752 (55.7%). read by hand, 11 of 20 hits are a different purchase from the one the signal is about (the rule counts any call of the same class from the same buyer); the same purchase follows about 2443 of 9752 signals (25.1%, lower end 24.2%). |
| TED prior notices: planned date at least 60 days ahead, same 8-digit CPV (`w4-exhaust-pin-planned-date-two-months-or-more-ahead-cpv8`): All sectors, SWE | PROVEN | PARTIAL | The card of the whole signal has a caveat (lane w4-matrix): Card: 5429 of 9752 (55.7%). read by hand, 11 of 20 hits are a different purchase from the one the signal is about (the rule counts any call of the same class from the same buyer); the same purchase follows about 2443 of 9752 signals (25.1%, lower end 24.2%). |
| TED prior notices: planned date at least 60 days ahead, same 8-digit CPV (`w4-exhaust-pin-planned-date-two-months-or-more-ahead-cpv8`): All sectors | PROVEN | PARTIAL | Card: 5429 of 9752 (55.7%). read by hand, 11 of 20 hits are a different purchase from the one the signal is about (the rule counts any call of the same class from the same buyer); the same purchase follows about 2443 of 9752 signals (25.1%, lower end 24.2%). |
| TED prior notices: planned date at least 60 days ahead, same 8-digit CPV (`w4-exhaust-pin-planned-date-two-months-or-more-ahead-cpv8`): Energy (CPV 09, 65) | PROVEN | PARTIAL | The card of the whole signal has a caveat (lane w4-matrix): Card: 5429 of 9752 (55.7%). read by hand, 11 of 20 hits are a different purchase from the one the signal is about (the rule counts any call of the same class from the same buyer); the same purchase follows about 2443 of 9752 signals (25.1%, lower end 24.2%). |
| TED prior notices: planned date at least 60 days ahead, same 8-digit CPV (`w4-exhaust-pin-planned-date-two-months-or-more-ahead-cpv8`): Furniture (CPV 39) | PROVEN | PARTIAL | The card of the whole signal has a caveat (lane w4-matrix): Card: 5429 of 9752 (55.7%). read by hand, 11 of 20 hits are a different purchase from the one the signal is about (the rule counts any call of the same class from the same buyer); the same purchase follows about 2443 of 9752 signals (25.1%, lower end 24.2%). |
| TED prior notices: planned date less than 60 days ahead (`w4-exhaust-pin-planned-date-under-two-months-ahead`): IT (CPV 48, 72) | PROVEN | PARTIAL | Card: 1176 of 1875 (62.7%). read by hand, 10 of 20 hits are a different purchase from the one the signal is about (the rule counts any call of the same class from the same buyer); the same purchase follows about 588 of 1875 signals (31.4%, lower end 29.3%). |
| Norway: advisory notices on Doffin also sent to TED, same object (comparison) (`w4-exhaust-portal-no-doffin-advisory-sent-to-ted-same-object`): Medical (CPV 33) | PROVEN | PARTIAL | Card: 390 of 3374 (11.6%). read by hand, 4 of 20 hits are not what the rule promises (Hit 1: PET/CT dialogue vs ceiling columns call-off; hit 18: furniture framework vs institutional beds; hits 9 and 15: same product type but the call is for a different health region or hospital than the advisory notice (central purchasing body buys for many). Hit 20 unsure (AGV carts vs carts for a named hospital project).); with that share taken off, 312 of 3374 signals are followed by the tender (9.2%, lower end 8.3%) and our estimate of the lift is 2.90 (lower end 2.35). |
| Norway: advisory notices on Doffin also sent to TED, same object (comparison) (`w4-exhaust-portal-no-doffin-advisory-sent-to-ted-same-object`): Other goods | PROVEN | PARTIAL | Card: 411 of 3374 (12.2%). read by hand, 4 of 20 hits are not what the rule promises (Hit 2: EEG framework vs video glasses; 15: shell-building dialogue vs lifts contract in the same hospital project; 16: electrical/plumbing consumables vs an electronic witness system for a fertility clinic; 18: ERP/HRM vs network and security framework.); with that share taken off, 329 of 3374 signals are followed by the tender (9.7%, lower end 8.8%) and our estimate of the lift is 3.31 (lower end 2.67). |
| Norway: advisory notices on Doffin not sent to TED, same object (medical) (`w4-exhaust-portal-no-doffin-national-advisory-same-object-medical`): Medical (CPV 33) | PROVEN | PARTIAL | Card: 15 of 64 (23.4%). read by hand, 4 of 15 hits are not what the rule promises (Rule promises the same object, but 1 (OCT vs blood-type analyser), 5 (microbiology equipment vs radiotherapy fixation) and 8 (CTG vs electronic linen cabinet) share only the hospital-project name, and 14 is a heart ultrasound for another hospital (Ålesund vs Østfold).); with that share taken off, 11 of 64 signals are followed by the tender (17.2%, lower end 9.9%) and our estimate of the lift is 2.61 (lower end 0.95). |
| Finland (Hilma, EU and national notices): a design or study contract names a project, then the works tender (`w4-precursors-fi-hilma-design-works`): All sectors | PROVEN | PARTIAL | Card: 164 of 846 (19.4%). first-sighting rule: Signals are by construction the first time a project name appears with no earlier works notice of that name from the buyer, so the counted tenders cannot exist on earlier days.; random days before the first sighting are empty by construction, so the random-day share (3.0%) is too low and the lift of 6.38 is not shown as proven. |
| Finland (Hilma, EU and national notices): a design or study contract names a project, then the works tender (`w4-precursors-fi-hilma-design-works`): Construction and design (CPV 45, 71) | PROVEN | PARTIAL | The card of the whole signal has a caveat (lane w4-matrix): Card: 164 of 846 (19.4%). first-sighting rule: Signals are by construction the first time a project name appears with no earlier works notice of that name from the buyer, so the counted tenders cannot exist on earlier days.; random days before the first sighting are empty by construction, so the random-day share (3.0%) is too low and the lift of 6.38 is not shown as proven. |
| EU (TED): an adviser or study contract found by key words names a project, then the main tender (`w4-precursors-ted-adviser-keywords`): All sectors, DNK | PROVEN | PARTIAL | Card: 10 of 42 (23.8%). first-sighting rule: Signals are by construction the first time a project name appears with no earlier non-advisory tender of that name from the buyer, so the counted tenders cannot exist on earlier days.; random days before the first sighting are empty by construction, so the random-day share (2.5%) is too low and the lift of 7.0 is not shown as proven. |
| France: design contest for a school, hospital, care home, sports hall, library or housing block, then the works call 18 to 36 months later (`w4bs-eu-design-contest-works-fra-kind-m18-36`): All sectors | PROVEN | PARTIAL | Card: 84 of 579 (14.5%). read by hand, 4 of 20 hits are not what the rule promises (Hits 9 and 13 are not works on the building at all (road materials programme; heat network design service), hit 3 is a housing block at another address and hit 14 is boiler works at a different school in the same town.); with that share taken off, 67 of 579 signals are followed by the tender (11.6%, lower end 9.2%) and our estimate of the lift is 1.44 (lower end 0.99). |
| France: design contest for a named building, then the works call 18 to 36 months later (`w4bs-eu-design-contest-works-fra-m18-36`): All sectors | PROVEN | PARTIAL | Card: 115 of 863 (13.3%). read by hand, 3 of 20 hits are not what the rule promises (Hit 2 is road surfacing by the same department, hit 18 a sewage plant in the same town, hit 15 a different residence (senior housing and creche) in the same development zone; none is the contest's building.); with that share taken off, 98 of 863 signals are followed by the tender (11.3%, lower end 9.4%) and our estimate of the lift is 1.44 (lower end 1.05). |
| EU: first works call for a named building, then the interior-finishing lot (`w4bs-eu-first-works-finishing`): All sectors, AUT | PROVEN | PARTIAL | Card: 22 of 64 (34.4%). first-sighting rule: Signal is by construction the first works call naming the building, so no works call of CPV 45x naming it can exist before that day.; random days before the first sighting are empty by construction, so the random-day share (4.1%) is too low and the lift of 7.17 is not shown as proven. |
| A tender for construction materials or machinery ends with no winner, and comes back (`w4cd-ted-construction-supplies-nowinner`): All sectors, ESP | PROVEN | PARTIAL | Card: 26 of 92 (28.3%). read by hand, 5 of 20 hits are not what the rule promises (Hits 11, 14, 15, 17, 20: same large state company, but the new call is for a different material and a different works site (concrete vs cement for another site, cement vs precast for an irrigation project, concrete vs aggregates, steel spools vs boiler-work parts, site cabins vs bus shelters); only the generic title start matches.); with that share taken off, 20 of 92 signals are followed by the tender (21.2%, lower end 14.1%) and our estimate of the lift is 1.73 (lower end 0.92). |
| Nobody bid: the result notice says no tenders were received, and the buyer calls again (`w4cd-ted-no-bids`): All sectors, BGR | PROVEN | PARTIAL | Card: 154 of 502 (30.7%). read by hand, 2 of 20 hits are not what the rule promises (Hits 5 and 9 share only the title start and are different purchases: VMware support versus IBM Informix database support (5), food for social services versus food for kindergartens (9).); with that share taken off, 139 of 502 signals are followed by the tender (27.6%, lower end 23.9%) and our estimate of the lift is 1.35 (lower end 1.09). |
| A construction works tender ends with no winner, and the same works come back (`w4cd-ted-works-nowinner`): All sectors, CHE | PROVEN | PARTIAL | Card: 62 of 227 (27.3%). read by hand, 9 of 20 hits are not what the rule promises (Rule promises the same works coming back, but hits 8, 13, 14, 15, 16, 17, 18, 19, 20 are a different trade package of the same building project (e.g. interior doors vs lamps, heating vs waterproofing); only the project-name prefix of the title matches.); with that share taken off, 34 of 227 signals are followed by the tender (15.0%, lower end 11.0%) and our estimate of the lift is 1.59 (lower end 1.01). |
| World Bank procurement plans: a works line is cancelled after its notice was published, then comes back under a new number (`w4df-wbplan-cancelled-then-back-works`): Construction and design (CPV 45, 71) | PROVEN | PARTIAL | Card: 128 of 866 (14.8%). read by hand, 4 of 20 hits are not what the rule promises (Hits 8, 13, 15: the cancelled line is onshore facilities at 8 locations in Bihar, the tender is the package for West Bengal; hit 20: cancelled road package in Mungiakami block, tender is the Karbook block package. Sibling packages, not the same line.); with that share taken off, 102 of 866 signals are followed by the tender (11.8%, lower end 9.8%). |
| Catalonia: water agency project approved (notice in the official gazette) (`w4pi-cat-dogc-water-approval`): All sectors | PROVEN | PARTIAL | Card: 29 of 95 (30.5%). first-sighting rule: Each signal is the first approval notice of one project key and the rule counts only the works tender of that same project, which cannot be called before the project is approved, so random days before the signal are empty (card shows 0.0 and lift 59).; random days before the first sighting are empty by construction, so the random-day share (0.0%) is too low and the lift of 59.0 is not shown as proven. |
| Catalonia: water agency project approved (notice in the official gazette) (`w4pi-cat-dogc-water-approval`): Construction and design (CPV 45, 71) | PROVEN | PARTIAL | The card of the whole signal has a caveat (lane w4-matrix): Card: 29 of 95 (30.5%). first-sighting rule: Each signal is the first approval notice of one project key and the rule counts only the works tender of that same project, which cannot be called before the project is approved, so random days before the signal are empty (card shows 0.0 and lift 59).; random days before the first sighting are empty by construction, so the random-day share (0.0%) is too low and the lift of 59.0 is not shown as proven. |
| Spain: state water project approved after public display (BOE notice) (`w4pi-es-boe-statewater-approval`): All sectors | PROVEN | PARTIAL | Card: 15 of 45 (33.3%). the tender list is thin at its start: 50% of the period of the random days lies before 2020-09, when 5% of the tenders had appeared, so the random-day share is too low; with that part left out our estimate of the lift is 12.02 (lower end 1.03) against 24.11 on the card. |
| Spain: state water project approved after public display (BOE notice) (`w4pi-es-boe-statewater-approval`): Construction and design (CPV 45, 71) | PROVEN | PARTIAL | Card: 15 of 45 (33.3%). the tender list is thin at its start: 50% of the period of the random days lies before 2020-09, when 5% of the tenders had appeared, so the random-day share is too low; with that part left out our estimate of the lift is 9.01 (lower end 1.07) against 18.07 on the card. |
| Japan: survey/design order forecast (発注の見通し（業務）) on PPI, notice planned within 4 months -> tender notice (`w4pw-jp-ppi-design-forecast`): All sectors | PROVEN | PARTIAL | Card: 1561 of 3038 (51.4%). first-sighting rule: Each signal is the first forecast edition that lists a one-off named job, and the counted notice must carry that same job name from the same office, which in practice does not exist on days before the forecast, so the random-day share is near zero by construct; random days before the first sighting are empty by construction, so the random-day share (0.8%) is too low and the lift of 63.89 is not shown as proven. |
| Japan: survey/design order forecast, notice planned within 4 months -> tender notice (building jobs) (`w4pw-jp-ppi-design-forecast-building`): All sectors | PROVEN | PARTIAL | Card: 70 of 187 (37.4%). first-sighting rule: Each signal is the first forecast edition listing the job as not yet noticed, and the tender notice with that job name cannot precede its own forecast, which is why the random-day share is 0.0.; random days before the first sighting are empty by construction, so the random-day share (0.0%) is too low and the lift of 141.0 is not shown as proven. |
| Japan: survey/design order forecast, notice planned within 4 months -> tender notice (civil jobs) (`w4pw-jp-ppi-design-forecast-civil`): All sectors | PROVEN | PARTIAL | Card: 1007 of 1911 (52.7%). first-sighting rule: Each signal is the first forecast edition that lists a one-off named job, and the counted notice must carry that same job name from the same office, which in practice does not exist on days before the forecast, so the random-day share is near zero by construct; random days before the first sighting are empty by construction, so the random-day share (0.7%) is too low and the lift of 74.66 is not shown as proven. |
| Japan: survey/design order forecast, notice planned within 4 months -> tender notice (compensation jobs) (`w4pw-jp-ppi-design-forecast-compensation`): All sectors | PROVEN | PARTIAL | Card: 144 of 306 (47.1%). first-sighting rule: Each signal is the first forecast edition that lists a one-off named job, and the counted notice must carry that same job name from the same office, which in practice does not exist on days before the forecast, so the random-day share is near zero by construct; random days before the first sighting are empty by construction, so the random-day share (0.4%) is too low and the lift of 79.18 is not shown as proven. |
| Japan: survey/design order forecast, notice planned within 4 months -> tender notice (geology jobs) (`w4pw-jp-ppi-design-forecast-geology`): All sectors | PROVEN | PARTIAL | Card: 136 of 232 (58.6%). first-sighting rule: Each signal is the first forecast edition that lists a one-off named job, and the counted notice must carry that same job name from the same office, which in practice does not exist on days before the forecast, so the random-day share is near zero by construct; random days before the first sighting are empty by construction, so the random-day share (0.5%) is too low and the lift of 80.17 is not shown as proven. |
| Japan: survey/design order forecast with planned notice month -> tender notice around that month (`w4pw-jp-ppi-design-forecast-planned`): All sectors | PROVEN | PARTIAL | Card: 1430 of 3185 (44.9%). first-sighting rule: Same collection and rule as the other order-forecast cuts (one event per office and job name at its first edition; the notice must carry the same job name), flagged there by the readers; random days before the first sighting are empty by construction, so the random-day share (0.8%) is too low and the lift of 57.44 is not shown as proven. |
| Japan: survey/design order forecast, notice planned within 4 months -> tender notice (survey jobs) (`w4pw-jp-ppi-design-forecast-survey`): All sectors | PROVEN | PARTIAL | Card: 204 of 402 (50.7%). first-sighting rule: Each signal is the first forecast edition that lists a one-off named job, and the counted notice must carry that same job name from the same office, which in practice does not exist on days before the forecast, so the random-day share is near zero by construct; random days before the first sighting are empty by construction, so the random-day share (2.1%) is too low and the lift of 22.97 is not shown as proven. |
| Japan: works order forecast (発注の見通し) on PPI, notice planned within 4 months -> works tender notice (`w4pw-jp-ppi-works-forecast`): All sectors | PROVEN | PARTIAL | Card: 1366 of 2336 (58.5%). first-sighting rule: Same collection and rule as the other order-forecast cuts (one event per office and job name at its first edition; the notice must carry the same job name), flagged there by the readers; random days before the first sighting are empty by construction, so the random-day share (0.5%) is too low and the lift of 106.49 is not shown as proven. |
| Japan: works order forecast, notice planned within 4 months -> tender notice (construction works) (`w4pw-jp-ppi-works-forecast-construction`): All sectors | PROVEN | PARTIAL | Card: 850 of 1432 (59.4%). first-sighting rule: Each signal is the first forecast edition that lists a one-off named works job, and the counted notice must carry that same job name from the same office, which in practice does not exist on days before the forecast, so the random-day share is near zero by con; random days before the first sighting are empty by construction, so the random-day share (0.6%) is too low and the lift of 93.53 is not shown as proven. |
| Japan: works order forecast, notice planned within 4 months -> tender notice (energy works) (`w4pw-jp-ppi-works-forecast-energy`): All sectors | PROVEN | PARTIAL | Card: 59 of 103 (57.3%). first-sighting rule: Each signal is the first forecast edition of a named works job and the counted tender must carry that same works name from the same office, which does not exist before the job is forecast, so the random-day share is 0.0 by construction and the lift of 119 is n; random days before the first sighting are empty by construction, so the random-day share (0.0%) is too low and the lift of 119.0 is not shown as proven. |
| Japan: works order forecast, notice planned within 4 months -> tender notice (it works) (`w4pw-jp-ppi-works-forecast-it`): All sectors | PROVEN | PARTIAL | Card: 60 of 106 (56.6%). first-sighting rule: Each signal is the first forecast edition of a named works job and the counted tender must carry that same works name from the same office, which does not exist before the job is forecast, so the random-day share is 0.0 by construction and the lift of 121 is n; random days before the first sighting are empty by construction, so the random-day share (0.0%) is too low and the lift of 121.0 is not shown as proven. |
| Japan: works order forecast with planned notice month -> tender notice around that month (`w4pw-jp-ppi-works-forecast-planned`): All sectors | PROVEN | PARTIAL | Card: 1282 of 2511 (51.1%). first-sighting rule: Each signal is the first forecast edition that lists a works name for an office and the counted notice must carry the same works name from the same office, so it can hardly exist before the forecast; the random-day share (0.007) reflects that name join.; random days before the first sighting are empty by construction, so the random-day share (0.7%) is too low and the lift of 71.42 is not shown as proven. |
| TED: a lot closes with no winner -> same buyer relaunches the same object (`winners-curse-no-winner`): Medical (CPV 33), ITA | PROVEN | PARTIAL | Card: 285 of 2287 (12.5%). read by hand, 8 of 20 hits are not what the rule promises (Same hospital but a plainly different purchase: 6 haemodynamics then containers, 7 gastroenterology then eye devices, 11 pain therapy then electrophysiology, 12-13 dressings then diagnostic systems, 14 dental then immunohaematology, 15 endoscopy then non-sterile devices; 20 a mass spectrometer from a buyer shown only as a placeholder code.); with that share taken off, 171 of 2287 signals are followed by the tender (7.5%, lower end 6.5%) and our estimate of the lift is 0.98 (lower end 0.82). |

Whole-file cards that the signal's own lane also made (same file, same numbers) and that this lane's reading does not support: 28. This lane's caveat for them is filed under this lane's own cell id (`mx-<signal>--all--all`) and changes only this table. The caveat under the signal's own id is for the signal's lane to write: `frt-es-pliegos-inadmitted`, `w4-device-lists-pl-kpo-org`, `w4-device-lists-pl-kpo-org-field`, `w4-device-lists-ro-pnrr-health-list-org-anycpv`, `w4-exhaust-bt95-month-or-quarter-country-fin`, `w4-exhaust-bt95-month-or-quarter-horizon-15-to-26-months`, `w4-exhaust-bt95-month-or-quarter-horizon-to-15-months`, `w4-exhaust-bt95-next-notice-country-pol`, `w4-exhaust-bt95-stated-month-or-quarter`, `w4-exhaust-pin-planned-date-sector-lab-cpv8`, `w4-exhaust-pin-planned-date-two-months-or-more-ahead-cpv8`, `w4-precursors-fi-hilma-design-works`, `w4bs-eu-design-contest-works-fra-kind-m18-36`, `w4bs-eu-design-contest-works-fra-m18-36`, `w4pi-cat-dogc-water-approval`, `w4pi-es-boe-statewater-approval`, `w4pw-jp-ppi-design-forecast`, `w4pw-jp-ppi-design-forecast-building`, `w4pw-jp-ppi-design-forecast-civil`, `w4pw-jp-ppi-design-forecast-compensation`, `w4pw-jp-ppi-design-forecast-geology`, `w4pw-jp-ppi-design-forecast-planned`, `w4pw-jp-ppi-design-forecast-survey`, `w4pw-jp-ppi-works-forecast`, `w4pw-jp-ppi-works-forecast-construction`, `w4pw-jp-ppi-works-forecast-energy`, `w4pw-jp-ppi-works-forecast-it`, `w4pw-jp-ppi-works-forecast-planned`.

Signals with a caveat from their own lane (applied to their cells here): `au-austender-planned-procurement-title-three-words`, `ca-canadabuys-cancelled-call-same-solicitation-root-new-portal`, `ca-canadabuys-rfi-title-three-words-new-portal`, `codes-co-bpin-ctei`, `codes-co-bpin-ctei-any`, `codes-co-bpin-ctei-late30`, `codes-gt-snip`, `codes-gt-snip-title`, `codes-it-mit-water-2w-ted`, `contract-end-same-object-timing`, `frt-pl-bzp-works-not-performed-4m`, `hu-plan-lines`, `idb-approval-first-goods`, `idb-approval-health-science-first-medlab-goods`, `idb-design-consultant-first-works`, `idb-gpn-no-prior-call-first-works-goods`, `idb-pipeline-entry-first-works-goods`, `law-de-wpg-deadline-100k`, `law-fi-ryhti-permits`, `law-uk-food-waste`, `lt-plan-cvpis-line-design`, `lt-plan-cvpis-line-intl-construction`, `market-consultation-notices`, `no-framsikt-budget-lines-min-amount`, `no-framsikt-budget-lines-vehicles-min-1m-365d`, `orgchg-gbr-unitary-order`, `ted-prior-notices`, `ua-plan-ahead30-construction`, `uk-nhs-capital-plan-lines-any-notice`, `us-dhs-acquisition-forecast-title-three-words-other-components`, `w4-asset-age-it-fleet-renewal-cup-municipal-anylot-holdout2024`, `w4-device-lists-pl-npchuk-applicants`, `w4-device-lists-pl-npchuk-applicants-narrow`, `w4-exhaust-bt95-month-or-quarter-country-deu-same-object`, `w4-exhaust-jpkr-kr-fspec`, `w4-exhaust-jpkr-kr-orderplan-goods-ahead`, `w4-exhaust-mkt-es-placsp-consult-cpv5`, `w4-exhaust-mkt-es-placsp-consult-cpv5-other`, `w4-exhaust-mkt-nl-tenderned-consult-transport`, `w4-exhaust-mkt-uk2-planned-date`, `w4-exhaust-pin-planned-date-all`, `w4-exhaust-pin-planned-date-country-deu`, `w4-exhaust-pin-planned-date-country-dnk`, `w4-exhaust-pin-planned-date-country-esp`, `w4-exhaust-pin-planned-date-country-fin`, `w4-exhaust-pin-planned-date-country-fra`, `w4-exhaust-pin-planned-date-country-ita`, `w4-exhaust-pin-planned-date-country-nld`, `w4-exhaust-pin-planned-date-country-nor`, `w4-exhaust-pin-planned-date-country-pol`, `w4-exhaust-pin-planned-date-country-swe`, `w4-exhaust-pin-planned-date-pin-only`, `w4-exhaust-pin-planned-date-pin-rtl`, `w4-exhaust-pin-planned-date-sector-furniture`, `w4-exhaust-pin-planned-date-sector-it`, `w4-exhaust-pin-planned-date-sector-other`, `w4-exhaust-pin-planned-date-sector-services`, `w4-exhaust-pin-planned-date-sector-transport`, `w4-exhaust-pin-planned-date-two-months-or-more-ahead`, `w4-exhaust-portal-es-placsp-national-prior-notice-same-object`.

## Too few, left out, not run

- Too few: 5,962 cells have fewer than 30 signals (554 of them were run and scored fewer than 30; the others have fewer than 30 signals in the file and were not run).
- Left out, no complete event list (the file holds matched pairs only, so a hit rate would be invented): 36 signals: `bridge-extension-modification-notices`, `calendar-opening-dates`, `care-queues-pairs`, `citation-census-pairs`, `citation-waves-pairs`, `codes-hu-palyazat`, `contract-end-date-award-notices`, `council-audio-pairs`, `cyber-shocks-attacked-bodies`, `cz-device-commission-positive`, `de-saxony-anhalt-device-grant-releases`, `device-age-recalls-pairs`, `donor-funded-equipment-pairs`, `fi-board-council-decisions-pairs`, `fi-county-investment-plans`, `frt-sk-uvo-reference-unsatisfactory`, `hta-coverage-pairs`, `inhouse-10pct-pairs`, `inhouse-loss-pairs`, `installed-base-press-pairs`, `jp-hospital-budget-lines-wide-ex-chiba`, `medtech-planners-pairs`, `nl-plan-prorail-aanbestedingskalender`, `orgchg-dnk-merger-extensions`, `pl-plan-reliable-buyer-lines`, `portal-lag-exhaust-pairs`, `radiation-regulator-pairs`, `satellite-groundworks-hospitals`, `stock-releases-pairs`, `w4-exhaust-portal-se-eavrop-planned-list-same-object`, `w4dt-it-direct-award-control`, `w4pi-fr-ae-national-works`, `w4pi-se-trafikverket-plan-display`, `w4pi-se-trafikverket-plan-final`, `w4sa-recalls-tender-quotes-recall`, `w4us-wi-airport-letting-schedule`.
- No sector split, the tender list of the signal has no CPV codes: 441 signals. Where the rule itself is about one sector, the row is shown under that sector too.
- Does not apply: 3,084 signal-sector cells lie outside the rule's own CPV filter.
- Not finished when the run was stopped at 00:55 UTC: 2,815 cells (other signals, everything: 168, key signals by country: 54, other signals by sector: 1135, other signals by country: 423, 8: 592, 9: 437, 10: 6).
- Failed, no row (28 cells): out of memory on a 64 GB machine, also when run alone: `winners-curse-no-winner` all all, `ted-prior-notices-medical-lab` medical all, `w4-precursors-czsk-design` all all, `lv-plan-eis-line-loose` all all, `codes-gr-pde` construction all, `codes-gr-pde` other all; the tender list the signal names has lines that are not valid JSON (the list belongs to another lane and was left as it is): `infra-failures-fi-buildings-hilma` construction all, `infra-failures-fi-buildings-hilma` energy all, `infra-failures-fi-buildings-hilma` furniture all, `infra-failures-fi-buildings-hilma` it all, `infra-failures-fi-buildings-hilma` lab all, `infra-failures-fi-buildings-hilma` medical all, `infra-failures-fi-buildings-hilma` other all, `infra-failures-fi-buildings-hilma` services all, `infra-failures-fi-buildings-hilma` transport all, `market-court-annulments-hilma` construction all, `market-court-annulments-hilma` energy all, `market-court-annulments-hilma` furniture all, `market-court-annulments-hilma` it all, `market-court-annulments-hilma` lab all, `market-court-annulments-hilma` medical all, `market-court-annulments-hilma` other all, `market-court-annulments-hilma` services all, `market-court-annulments-hilma` transport all, `incumbent-distress-bankruptcy-hilma` transport all, `incumbent-distress-bankruptcy-hilma` other all, `incumbent-distress-bankruptcy-hilma` construction all, `incumbent-distress-bankruptcy-hilma` services all.

## Pairs and evidence bundles

This lane counts; it does not find new cases. `w4-matrix-pairs.csv` has the header only. It wrote no evidence bundles. The cases behind each row are in the lab card of the signal (`lab/cards/`) and in the bundles of the lane that owns the signal.

## Files

- Table for the site: `hackathon/explorer/data/matrix.json` (rows, flow, cells that do not apply, wave-3 rows, left-out signals).
- Slice files, one per cell: `hackathon/lab/signals/w4/matrix/` (the name is `mx-<signal>--<sector>--<country>.json`; `_corpus/` holds the code lists cut by sector).
- Cards of every run, with the bench's full output: `/bulk2/runs/prompthack-viran/work/w4-matrix/cards/`; sectors of the hit tenders: `flows/` there.
- Scripts: `/bulk2/runs/prompthack-viran/work/w4-matrix/scripts/` (`make_jobs.py` plans the cells, `common.py` cuts a slice, `matrix_run.py` runs the unchanged bench on one slice, `fly_pool.py` sends batches to Fly machines, `build_matrix.py` and `report.py` write the table and this file).
