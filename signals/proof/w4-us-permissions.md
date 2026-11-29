# United States: permission and money registers before the tender (wave 4)

Lane w4-us-permissions, 28 Nov 2026. Every number below was counted today from files on disk. Organisations only.

**The idea in one line.** Before a US public body may buy or build, somebody must say yes or pay: the state health department (permit), the capital plan (budget line), the voters or a bond commission (debt), a school construction authority (grant step), a federal transport agency (grant). Each yes is printed in an open register with a date. We take the complete register, join it to the buyer's complete tender list, and measure how often and how early the tender follows.

This report does not repeat wave 3 (`w3-us-patient-zero.md`). It takes what that report left thin: the bench verdicts with complete lists, more states and more registers, and openable evidence for every case.

Pairs: `w4-us-permissions-pairs.csv`. Bench files: `lab/signals/w4/w4us-*.json`, cards `lab/cards/w4/w4us-*.md`. Evidence bundles: `/bulk3/runs/prompthack-viran/evidence/w4us-*/`. Work files: `/bulk2/runs/prompthack-viran/work/w4-us-permissions/`.

## The result in short

**A permission register predicts the tender where the yes is given on estimates, names the object, and the buyer must advertise in one gazette. It predicts nothing where the yes is given on bids already in hand.** 43 signal files were scored on the bench with complete lists on both ends: 19 PROVEN, 22 PARTIAL, 2 DEAD. 1,297 strict pairs; evidence bundles: 1,265 hits, 646 misses, 208 open predictions. No Finnish (Hilma) dates are used in this lane.

**Hand read of every PROVEN card (wave lead's rule of 22:15 UTC).** 457 hits read across 23 cards (20 per card, or all where fewer): 423 the same purchase, 30 related but another phase or not shown to be the same, 4 wrong (removed from bundles and pairs). Four cards do not hold as scored and carry a caveat file in `hackathon/wave4/caveats/`; they are shown as PARTIAL here: Connecticut priority list (tender list thin before April 2021; cut there 19 of 35, lift 2.32, lower end 1.17), Delaware bond act (rule tuned after the first count and the same thin early list; cut 14 of 26), New York transit grants (5 of 19 hits related; the object was advertised just before the grant in 47% of cases), Texas hospital renovations (size band chosen after seeing one buyer). The other 19 hold. Audit tables: `<sub-lane>/audit/<signal_id>.csv` in the work folder.

**If you spot it: how likely is the tender, and how early** (bench cards; "random days" = the same buyers on days without the signal):

| What you see in the register | Tender that follows | How likely | Random days | How early (median) | Verdict |
|---|---|---|---|---|---|
| Massachusetts school authority invites a school into a feasibility study | the district's request for a project manager or designer for that school | 133 of 143 (93%) | 3.5% | 70 days | PROVEN |
| the same authority invites the school into the eligibility period (the step before) | same | 141 of 168 (84%) | 7.4% | 441 days | PROVEN |
| it approves scope and budget | prequalification or main bid for the named school | 97 of 130 (75%) | 4.5% | 293 days | PROVEN |
| it approves the preferred schematic design | same | 90 of 125 (72%) | 5.3% | 469 days | PROVEN |
| it funds a named roof, boiler or window repair | the repair bid for that school | 179 of 285 (63%) | 2.6% | 119 days | PROVEN |
| it invites a school into the accelerated repair programme (the step before the funding) | same | 192 of 311 (62%); 58% when the 10 hits that rest only on a bid before the funding vote are taken out | 15% | 430 days | PROVEN |
| a Massachusetts town votes to borrow for one named building | the construction notice for that building | 197 of 433 (46%); after a LOST vote 8 of 45 (18%) | 9.1% | 231 days | PROVEN |
| Connecticut puts a school project of USD 5m or more on its priority list | the town's construction bid | 28 of 48 (58%) | 28% | 340 days | PARTIAL (card: PROVEN; lane caveat) |
| Texas airport funding hearing list names an airport and an engineering job | the state's request for an engineer for that airport | 85 of 140 (61%) | 7.1% | 108 days | PROVEN |
| the same list names construction work | the state's notice to bidders for that airport | 58 of 123 (47%) | 8.8% | 110 days | PROVEN |
| Illinois yearly airport programme lists a works row (dated by first archive copy) | the state letting for that airport | 71 of 231 (31%) | 13% | 193 days | PROVEN |
| Illinois rejects all bids on an airport contract (status scored 45 days late) | the same contract number advertised again | 33 of 65 (51%); 27 of the 65 came back inside the 45-day dating margin and count as misses | 4.9% | 88 days | PROVEN |
| Texas yearly airport capital programme lists a first-year row | the state's notice for that airport | 56 of 210 (27%) | 10% | 218 days | PROVEN |
| Virginia road department's 24-month advertisement schedule lists a project number due within 12 months | the advertisement quoting that number | 190 of 253 (75%) | exact number (22 of 267 already advertised) | 151 days | PROVEN |
| North Carolina road department's 12-month letting list | the invitation quoting that number | 626 of 1,080 (58%); counted once per contract 224 of 472 (47%) | exact number (80 of 1,508 already advertised) | 150 days | PROVEN |
| Georgia university system's capital request gives a building its first design money | the design or construction solicitation for that building | 81 of 145 (56%) | exact number (2 of 118 already advertised) | 304 days | PROVEN |
| **Medical.** A New York City public hospital files a Certificate of Need application for a named unit or machine | a tender from that hospital naming the unit or machine | 23 of 67 (34%) | 8.0% | 240 days | PROVEN |
| **Medical.** A Texas public academic or state hospital registers a renovation of USD 0.5m to 5m with the state building register | its construction tender naming the same room | 15 of 70 (21%) | 0.6% | 88 days | PARTIAL (card: PROVEN; lane caveat) (band chosen after seeing one buyer; the other six buyers alone: 7 of 24 against 0 of 21 backwards) |
| A New York transit authority gets a federal transit grant naming a facility or track job | its ad naming that object | 19 of 34 (56%) | 23% (window just before: 47%) | 288 days | PARTIAL (card: PROVEN; lane caveat) |

**What is dead, with the count that killed it.**
- The capital plan line by itself. Virginia six-year programme: 200 of 3,001 (6.7%) advertised within a year, and 1,579 of 2,114 project numbers were already in a notice before the plan edition. New York City project dashboard: 19 of 445 (4.3%). A plan lists a project for years, before and after its tender; the usable part is the schedule or the status change (Virginia "Underway": 78 of 270 (29%), PARTIAL).
- Debt approvals that come after the bids. North Carolina Local Government Commission: 178 of 208 financings where the text says had bids, a guaranteed price or contracts in hand at approval.
- Federal airport grants (FAA Airport Improvement Program): 36 of 41 grants were obligated after the advertisement (Texas 14 of 15, Wisconsin 22 of 26). The grant confirms; it does not warn.
- Federal transit grants for vehicles: no better than chance; buses are ordered from standing contracts.
- Connecticut State Bond Commission line items: 10 of 127 (7.9%), lift 1.3.
- Construction and equipment lines of the Georgia capital request (the later phases): 16 of 117 (14%), the number is already in notices.
- Massachusetts scope-and-budget vote as a signal for the construction-manager request: 9 of 130 (6.9%); that request is out before the vote.

**Four questions that decide whether a permission register is early** (use them before harvesting one in any country):
1. Is the yes given on an estimate or on bids in hand? School construction authorities, voters and state airport boards approve on estimates: the tender is ahead. Lenders, debt commissions and federal grant offices approve on bids: the tender is behind.
2. Does the register name the object (school, airport, room, project number)? Without it the join is "same buyer", and that fails the random-day baseline for busy buyers (New York state university hospitals: 61 of 101 (60%) against 48% on random days).
3. Does the buyer advertise in one complete gazette? Massachusetts (Central Register), Texas airports (state bid board) and state road departments do. Hospital districts with their own portals do not, and the measure stays a hand table.
4. Is the row a status change or a standing list? Schedules and votes work; standing plan lines do not.

**Medical and laboratory, stated plainly.** Most of what this lane proved is construction (schools, airports, roads, university buildings). Medical results: New York Certificate of Need (PROVEN for New York City public hospitals, PARTIAL elsewhere, heavy equipment alone PARTIAL at 39 of 68 (57%) against 38%); the Texas building register (one narrow rule: PARTIAL (card: PROVEN; lane caveat), because the size band was chosen after seeing data; machine rooms alone 5 of 128 (3.9%), PARTIAL); a hand table for the Houston public hospital district (imaging and treatment rooms: 28 of 37 registrations followed by a tender naming the room, 0 of 39 backwards, but only 3 posting dates read); California state hospital building permits, which carry the owner's project number (17 strict pairs, 10 of them medical; for the two university health systems counted in both directions 52 project numbers are on both lists: 12 filed first with both dates read, median 281 days; 3 more filed before trade-package bids; 16 tendered first; 21 undated; neither tender list is complete, so this is a hand table, not benched). Georgia capital lines for medical buildings 5 of 7, science and laboratory buildings 20 of 30. In all of them the tender that follows is the building work around the machine; the machine itself is usually bought on a group contract, so for a device maker the register row is a sales lead with a date, not a tender forecast.

**Where this agrees with and differs from wave 3 (w3-us-patient-zero.md).**
- Certificate of Need, New York: agrees. Wave 3: proven on history with small N. Bench on complete lists since 2012: 23 of 67 (34%), lift 4.01 (1.73 to 9.30); the other public operators stay PARTIAL, as in wave 3.
- Bond votes: differs in scope, not in fact. Wave 3 killed the bond vote as a buyer-level timer in Texas (passed 18 of 39, failed 3 of 10). Here the Massachusetts ballot question names one building and the join is on that building: won votes 197 of 433 (46%), lost votes 8 of 45 (18%). This matches wave 3's narrow "tender names the bond project" result.
- Capital plans: agrees and sharpens. Wave 3 found the New York City plan ID a median 579 days ahead; a one-year timer on the same city's dashboard fails (19 of 445 (4.3%)). Advertisement schedules of road departments pass in two states.
- Georgia university capital request: agrees (wave 3: 79 of 124; bench card: 81 of 145 (56%)).
- Federal grants: agrees. Wave 3: grant numbers are not printed in tenders. Here: joined on the named object instead, FAA grants come after the bid; transit facility grants pass in New York only.
- North Carolina: wave 3 found the health permit dead there for lack of tenders; the debt approval register is tender-first.

**Cautions on dates (each stated again in its section).** Virginia: the live schedule file is dated by the server's Last-Modified day (14 Oct 2026); dated by our fetch day the card was PARTIAL by a hair (29 of 266 against a limit of 10%). Illinois: file-name dates are not public days, so the card to quote uses the first archive copy; the rejected-bid card is scored 45 days late and 27 of 65 items came back inside that margin (counted as misses). Massachusetts: the signal date is the day of the public board meeting. New York permits: dataset posted daily, scored 7 days late. Texas minute orders: 9 of 39 file dates were lost in a site move and are estimated.

**Two cases to open first.**
- Medical: on 7 May 2025 UT Southwestern Medical Center registered "WA1.722 UTSW MRI Replacement", USD 1.4m ([register](https://www.tdlr.texas.gov/TABS/Search/Project/TABS2025018500)); on 2 Sep 2025, 118 days later, it advertised "WA1.722 3T MRI Replacement" ([tender](https://www.txsmartbuy.gov/esbd/FY2025-RFP-HC-00175)). Bundle W4UC0003.
- Construction: on 28 Feb 2024 the Massachusetts school authority invited Barry Elementary School, Chicopee, into a feasibility study ([meeting page](https://www.massschoolbuildings.org/events-meetings/board-meetings/2-28-2024/)); on 1 May 2024, 63 days later, the City of Chicopee advertised for the project team ([Central Register](https://archives.lib.state.ma.us/server/api/core/bitstreams/0f58e5da-8f5d-4cde-864e-b57de42b1b8f/content#page=8)). Bundle W4UB0045.

## Summary table (bench verdicts; one row per signal file, cards in `lab/cards/w4/`)

| Signal | Verdict | Signals scored | Tender followed | Same buyers, random days | Same buyers, window just before | Lift | Median lead | Bundles (hit / miss / open) |
|---|---|---|---|---|---|---|---|---|
| USA, Georgia: project line in the Board of Regents capital budget request before the design and construction solicitations for that university building (`w4us-ga-usg-capital-request`) | **PROVEN** | 145 | 81 of 145 (56%) | exact project number; already in a notice before the signal: 2 of 118 | n/a | n/a (exact number) | 304 d | 33 / 11 / 4 |
| USA, Georgia: design-team solicitation for a University System of Georgia building (J-number) before the construction solicitation for the same J-number (`w4us-ga-usg-design-to-construction`) | **PROVEN** | 114 | 82 of 114 (72%) | exact project number; already in a notice before the signal: 0 of 110 | n/a | n/a (exact number) | 44 d | 30 / 10 / 2 |
| Illinois: IDOT's yearly Proposed Airport Improvement Program, dated by its first archive copy -> IDOT's letting item for the same airport work (`w4us-il-airport-programme-archive`) | **PROVEN** | 231 | 71 of 231 (31%) | 13% | 17% | 2.42 | 193 d | 48 / 16 / 30 |
| Illinois: airport item with all bids rejected -> the same contract number in a later IDOT Notice of Letting (`w4us-il-airport-rejected-relet`) | **PROVEN** | 65 | 33 of 65 (51%) | 4.9% | 52% | 9.03 | 88 d | 35 / 36 / 5 |
| Massachusetts: voters approve the debt for a named public building, then the main construction notice for it is advertised (`w4us-ma-debt-exclusion-construction`) | **PROVEN** | 433 | 197 of 433 (46%) | 9.1% | 16% | 4.95 | 231 d | 84 / 35 / 6 |
| Massachusetts: school authority invites a school into the eligibility period, then the district advertises for project manager and designer (`w4us-msba-eligibility-design-team`) | **PROVEN** | 168 | 141 of 168 (84%) | 7.4% | 12% | 10.95 | 441 d | 81 / 13 / 9 |
| Massachusetts: school authority invites a district into a feasibility study, then the district advertises for its project manager and designer (`w4us-msba-fs-invite-design-team`) | **PROVEN** | 143 | 133 of 143 (93%) | 3.5% | 4.0% | 24.20 | 70 d | 149 / 10 / 7 |
| Massachusetts: school authority approves the preferred schematic design, then trade prequalification and the main bid for the named school are advertised (`w4us-msba-preferred-schematic-construction`) | **PROVEN** | 125 | 90 of 125 (72%) | 5.3% | 3.4% | 12.78 | 469 d | 50 / 18 / 13 |
| Massachusetts: school authority authorises the funding agreement for a named school repair (roof, windows, boilers), then the bid for that work is advertised (`w4us-msba-repair-funding-construction`) | **PROVEN** | 285 | 179 of 285 (63%) | 2.6% | 3.9% | 22.44 | 119 d | 65 / 36 / 11 |
| Massachusetts: school authority invites a school into the accelerated repair programme (roof, windows, boilers), then the repair bid is advertised (`w4us-msba-repair-invite-construction`) | **PROVEN** | 311 | 192 of 311 (62%) | 15% | 17% | 4.19 | 430 d | 55 / 27 / 19 |
| Massachusetts: school authority approves project scope and budget, then trade prequalification and the main bid for the named school are advertised (`w4us-msba-scope-budget-construction`) | **PROVEN** | 130 | 97 of 130 (75%) | 4.5% | 6.8% | 15.25 | 293 d | 51 / 17 / 10 |
| USA, North Carolina: row in the 12 Month Tentative Letting List before the Invitation to Bid for the same highway contract (`w4us-ncdot-12m-letlist`) | **PROVEN** | 1080 | 626 of 1080 (58%) | exact project number; already in a notice before the signal: 80 of 1508 | n/a | n/a (exact number) | 149 d | 30 / 10 / 2 |
| United States (New York): Certificate of Need application, then the public hospital's tender (`w4us-ny-con-application-hh`) | **PROVEN** | 67 | 23 of 67 (34%) | 8.0% | 10% | 4.01 | 240 d | 28 / 42 / 11 |
| Texas: hearing project list -> TxDOT Aviation Notice to Consultants (RFQ for engineering services) (airport as buyer) (`w4us-tx-airport-hearing-design`) | **PROVEN** | 140 | 85 of 140 (61%) | 7.1% | 10% | 8.21 | 108 d | 33 / 12 / 8 |
| Texas: hearing project list -> TxDOT Aviation Notice to Bidders (construction) (airport as buyer) (`w4us-tx-airport-hearing-works`) | **PROVEN** | 123 | 58 of 123 (47%) | 8.8% | 13% | 5.15 | 109 d | 32 / 12 / 5 |
| Texas: commission minute order -> TxDOT Aviation Notice to Consultants (RFQ for engineering services) (airport as buyer) (`w4us-tx-airport-orderdate-design`) | **PROVEN** | 136 | 78 of 136 (57%) | 5.5% | 16% | 9.83 | 71 d | 32 / 12 / 0 |
| Texas: commission minute order -> TxDOT Aviation Notice to Bidders (construction) (airport as buyer) (`w4us-tx-airport-orderdate-works`) | **PROVEN** | 122 | 48 of 122 (39%) | 6.8% | 16% | 5.55 | 100 d | 29 / 12 / 0 |
| Texas: yearly Aviation Capital Improvement Programme -> TxDOT Aviation notice for the airport in the programmed year (`w4us-tx-airport-programme`) | **PROVEN** | 210 | 56 of 210 (27%) | 10% | 8.1% | 2.58 | 218 d | 33 / 14 / 0 |
| USA, Virginia: 24-month construction advertisement schedule (UPC and target month) before the Notice of Advertisement (`w4us-vdot-24m-adschedule`) | **PROVEN** | 253 | 190 of 253 (75%) | exact project number; already in a notice before the signal: 22 of 267 | n/a | n/a (exact number) | 151 d | 34 / 12 / 6 |
| Control: Connecticut State Bond Commission items that say the bids were already received (`w4us-ct-bond-commission-bids-received-control`) | **PARTIAL** | 12 | 1 of 12 (8.3%) | 10% | 100% | 0.87 | 63 d | 1 / 11 / 0 |
| Connecticut: the State Bond Commission funds a named building and kind of work in an item cost table, then a state buyer advertises that job (`w4us-ct-bond-commission-line-item-solicitation`) | **PARTIAL** | 127 | 10 of 127 (7.9%) | 6.0% | 3.3% | 1.30 | 441 d | 7 / 16 / 6 |
| Connecticut: the State Bond Commission allocates money to a numbered state building project (no bids yet), then the state construction office advertises it (`w4us-ct-bond-commission-project-solicitation`) | **PARTIAL** | 20 | 5 of 20 (25%) | 9.8% | 21% | 2.24 | 119 d | 8 / 15 / 2 |
| Connecticut: a named school is put on the state school construction priority list, then the town advertises the construction bids (`w4us-ct-priority-list-construction`) | **PARTIAL** | 63 | 33 of 63 (52%) | 29% | 21% | 1.80 | 321 d | 34 / 30 / 5 |
| Connecticut: a named school is put on the state school construction priority list, then the furniture, equipment and technology bids follow (`w4us-ct-priority-list-fitout`) | **PARTIAL** | 44 | 15 of 44 (34%) | n/a | n/a | n/a | 702 d | 0 / 0 / 0 |
| Connecticut: a school project of 5 million dollars or more is put on the state school construction priority list, then the town advertises the construction bids (`w4us-ct-priority-list-major-construction`) | **PARTIAL** (card: PROVEN; lane caveat) | 48 | 28 of 48 (58%) | 28% | 14% | 2.06 | 340 d | 29 / 20 / 5 |
| Delaware: a school is named in the yearly bond act, then the district advertises work at that school on the state bid portal (`w4us-de-bond-bill-school-bid`) | **PARTIAL** | 36 | 12 of 36 (33%) | 18% | 36% | 1.84 | 235 d | 13 / 24 / 8 |
| Delaware: a school is named in the yearly bond act, then the district advertises renovation or construction work at that school (filter and window chosen after the first count) (`w4us-de-bond-bill-school-renovation-bid`) | **PARTIAL** (card: PROVEN; lane caveat) | 36 | 19 of 36 (53%) | 6.3% | 14% | 7.06 | 606 d | 19 / 17 / 9 |
| USA, Georgia: Equipment line for a university building in the Board of Regents capital request before the institution's own instrument tender (`w4us-ga-usg-equipment-line-instrument`) | **PARTIAL** | 16 | 9 of 16 (56%) | 31% | 56% | 1.76 | 420 d | 4 / 4 / 0 |
| Massachusetts (control, expected weak): voters REJECT the debt for a named public building, then a main construction notice for it (`w4us-ma-debt-exclusion-lost-control`) | **PARTIAL** | 45 | 8 of 45 (18%) | 12% | 22% | 1.48 | 272 d | 0 / 0 / 0 |
| Massachusetts (control, expected dead): school authority approves project scope and budget, then a construction-manager request for the named school (`w4us-msba-scope-budget-cm-request`) | **PARTIAL** | 130 | 9 of 130 (6.9%) | 2.2% | 19% | 2.86 | 196 d | 0 / 0 / 0 |
| United States (New York): Certificate of Need application for imaging, radiotherapy or other heavy equipment, then the public hospital's tender (`w4us-ny-con-application-imaging-equipment`) | **PARTIAL** | 68 | 39 of 68 (57%) | 38% | 41% | 1.50 | 175 d | 0 / 0 / 0 |
| United States (New York): Certificate of Need application, then the tender of state and county hospitals outside New York City (`w4us-ny-con-application-other-public-hospitals`) | **PARTIAL** | 101 | 61 of 101 (60%) | 48% | 50% | 1.27 | 160 d | 38 / 37 / 5 |
| New York: FTA grant that names a facility or track job -> the transit authority's solicitation for it (`w4us-ny-fta-grant-named-object`) | **PARTIAL** (card: PROVEN; lane caveat) | 34 | 19 of 34 (56%) | 23% | 47% | 2.33 | 288 d | 18 / 15 / 12 |
| USA, New York City: capital project in the Design phase on the Capital Projects Dashboard before the City Record solicitation quoting its project ID (`w4us-nyc-dashboard-phase`) | **PARTIAL** | 445 | 19 of 445 (4.3%) | exact project number; already in a notice before the signal: 83 of 169 | n/a | n/a (exact number) | 149 d | 6 / 4 / 0 |
| USA, New York City: capital project in the Design phase on the Capital Projects Dashboard before the City Record solicitation quoting its project ID (730-day window) (`w4us-nyc-dashboard-phase-730d`) | **PARTIAL** | 231 | 27 of 231 (12%) | exact project number; already in a notice before the signal: 83 of 169 | n/a | n/a (exact number) | 485 d | 0 / 0 / 0 |
| United States (Texas): state building-work registration of USD 500,000 or more by a public academic or state health buyer, then its tender (`w4us-tx-tabs-health-building-500k`) | **PARTIAL** | 239 | 19 of 239 (8.0%) | 2.5% | 5.5% | 2.96 | 70 d | 3 / 17 / 0 |
| United States (Texas): state building-work registration naming a machine room or laboratory (MRI, CT, PET, linear accelerator, catheter lab, imaging, operating room, lab) by a public academic or state health buyer, then its tender (`w4us-tx-tabs-health-machine-rooms`) | **PARTIAL** | 128 | 5 of 128 (3.9%) | 2.1% | 4.7% | 1.71 | 99 d | 5 / 15 / 0 |
| United States (Texas): state registration of a renovation job of USD 500,000 to 5 million by a public academic or state health buyer that tenders its building work on the state bid board, then its tender (`w4us-tx-tabs-health-renovation-500k-5m`) | **PARTIAL** (card: PROVEN; lane caveat) | 70 | 15 of 70 (21%) | 0.6% | 2.2% | 16.32 | 88 d | 11 / 10 / 0 |
| USA, Virginia: Six-Year Improvement Program line with the construction phase marked "Underway" before the highway construction advertisement (`w4us-vdot-syip-cn-underway`) | **PARTIAL** | 270 | 78 of 270 (29%) | exact project number; already in a notice before the signal: 31 of 158 | n/a | n/a (exact number) | 244 d | 32 / 12 / 0 |
| USA, Virginia: Six-Year Improvement Program line whose construction phase newly reads "Underway" before the highway construction advertisement (`w4us-vdot-syip-newly-underway`) | **PARTIAL** | 49 | 15 of 49 (31%) | exact project number; already in a notice before the signal: 9 of 74 | n/a | n/a (exact number) | 200 d | 23 / 10 / 3 |
| Wisconsin: the Bureau of Aeronautics' tentative letting schedule -> its bid advertisement for the same airport project (`w4us-wi-airport-letting-schedule`) | **PARTIAL** | 94 | 67 of 94 (71%) | 6.9% | 7.4% | 9.68 | 59 d | 45 / 16 / 0 |
| USA, Georgia: later-year line (construction or equipment money) in the Board of Regents capital budget request before a solicitation for that university building (`w4us-ga-usg-capital-request-later-phase`) | **DEAD** | 117 | 16 of 117 (14%) | exact project number; already in a notice before the signal: 106 of 115 | n/a | n/a (exact number) | 18 d | 3 / 6 / 0 |
| USA, Virginia: Six-Year Improvement Program line (project number UPC) before the highway construction advertisement (`w4us-vdot-syip-upc`) | **DEAD** | 3001 | 200 of 3001 (6.7%) | exact project number; already in a notice before the signal: 1579 of 2114 | n/a | n/a (exact number) | 200 d | 34 / 12 / 5 |

**Lane caveats (the card is not edited; the lane does not trust it as scored):**
- `w4us-ct-priority-list-major-construction`: card PROVEN, shown as PARTIAL. The card says 58% (28 of 48, lift 2.06), but the tender list is thin before April 2021: cut at 1 April 2021 the re-score is PARTIAL (54%, 19 of 35, lift 2.32 with interval 1.17 to 4.59), and cut at 2022 only 28 rows can be scored. Hand read of 20 hits: 18 the same purchase, 2 related, 0 wrong; the USD 5 million cut was also chosen after the first card.
- `w4us-de-bond-bill-school-renovation-bid`: card PROVEN, shown as PARTIAL. The card says 53% (19 of 36, lift 7.06), but the word filter and the 730-day window were chosen after the first count and the tender list is thin before 2021: cut at 1 January 2021 the re-score is PARTIAL (54%, 14 of 26, lift 2.90 with interval 1.18 to 7.16; 26 rows, 30 needed). Hand read of all 19 hits: 17 the same purchase, 2 related, 0 wrong.
- `w4us-ny-fta-grant-named-object`: card PROVEN, shown as PARTIAL. The card counts 19 of 34 grants (56%) followed by a solicitation for the named object within two years, but for 47% of the same grants that object had already been advertised in the two years before (own count: 23 of 38 after, 17 of 38 before, 11 of 38 a first sign), and of the 19 hits read by hand 14 are the same purchase and 5 a related one. The same test in Massachusetts gave 21 of 57 after against 22 of 57 before: the grant confirms a live project more often than it warns of a new one.
- `w4us-tx-tabs-health-renovation-500k-5m`: card PROVEN, shown as PARTIAL. The hand read holds (15 of 15 hits are the same purchase), but the size band and the renovation filter were chosen after seeing UT Southwestern, which supplies 47 of the 71 hand-scored signals (8 followed; the card scores 70). The part never used for that choice is 24 signals from six other buyers: 7 followed against 0 of 21 time-reversed, fewer than the 30 signals the bench needs for PROVEN.

**Cards in the folder that are checks or withdrawn, not signals of their own:** `w4us-ct-priority-list-major-construction-cut202104` (PARTIAL, 19 of 35), `w4us-ct-priority-list-major-construction-cut2022` (PARTIAL, 16 of 28), `w4us-de-bond-bill-school-renovation-bid-cut2021` (PARTIAL, 14 of 26), `w4us-il-airport-programme` (PROVEN, 70 of 231), `w4us-tx-airport-order-design` (PARTIAL, 81 of 162), `w4us-tx-airport-order-works` (PARTIAL, 51 of 154), `w4us-tx-tabs-registration-hospital-works` (PARTIAL, 5 of 62).

A card that says PARTIAL or DEAD names the check it failed in its first lines. Pairs that pass the strict two-ended test: see the pairs file.

## A. The hospital permit before the scanner (New York Certificate of Need), now on the bench

**If this is spotted: for a New York City public hospital a tender naming the same unit or machine follows in 1 case in 3 within two years (1 in 2 for applications since 2019), a median 8 months after the application. On a random day the same hospital publishes such a tender 8% of the time.**

- **Where it is public.** New York State Department of Health, Certificate of Need register, open data: `https://health.data.ny.gov/resource/h343-jwie.json` (31,836 applications, posted daily, no key, public-domain state data). One row per application: `...?con_project_number=231383`.
- **Rule (one sentence).** If a New York public hospital files a Certificate of Need application (at least USD 100,000) for a named clinical unit or machine, expect a tender from the same hospital naming that unit or machine within 730 days.
- **Signal date.** The day the application was received. The register is posted daily; the bench scores every signal 7 days later to be safe.
- **Complete lists on both ends.** Signals: all 80 qualifying applications of NYC Health + Hospitals since 2014 and all 113 of seven other public operators. Tenders: every NYC Health + Hospitals solicitation in the City Record since 2012 (1,082) and every State Contract Reporter ad of the seven operators since 2012 (17,001; 7,707 are not service, supply or sole-source ads).
- **Join.** Same hospital (the facility named in the tender title or PIN prefix) and the tender title names the same unit or machine (word list: MRI, CT, PET, linear accelerator, cath lab, operating room, dialysis, pharmacy, emergency department, psychiatric unit and so on). The bench uses this automatic rule; wave 3 hand-checked the pairs (18 of 22 "exactly the same project").

**Numbers from the bench (the card is the verdict).**

| | New York City public hospitals | Seven other public operators | Heavy equipment only, all eight |
|---|---|---|---|
| Signals in the file / scored | 80 / 67 | 113 / 101 | 74 / 68 |
| Tender followed inside 730 days | 23 of 67 (34%) | 61 of 101 (60%) | 39 of 68 (57%) |
| Same hospitals, random days | 8.0% | 48% | 38% |
| Same hospitals, the 730 days before the signal | 10% | 50% | 41% |
| Matched hospitals without the signal | 1.8% | 0.2% | 1.8% |
| Lift over random days (95% interval) | 4.01 (1.73 to 9.30) | 1.27 (0.98 to 1.64) | 1.50 (1.05 to 2.16) |
| Median lead (share at 30+ days) | 240 d (96%) | 160 d (88%) | 175 d (90%) |
| Holds after the cut date | yes (21% before Feb 2023, 65% after) | yes (65% before 2021, 50% after) | yes (62% before, 48% after) |
| Verdict | PROVEN | PARTIAL | PARTIAL |

**Hand read of the PROVEN card (28 Nov 2026, 22:10 UTC).** All 24 matched applications read against the tender title (23 in closed windows): 20 the same purchase, 4 related but not shown to be the same purchase (a re-bid, an anti-ligature job in the same unit, a pharmacy job on the same floor, operating rooms without the word "robotic"), 0 wrong. With the 4 taken out the rate is 19 of 67 (28%) against 8.0% on random days. In one hit the earliest word match is another purchase and the right tender came later (CPEP: 684 days, not 236), so the median lead is roughly right, not exact. Tender list rows per year: 158 in 2012, 30 to 146 in every later year; no thin early tail. The signal is a filing with its own date, not a first sighting. Table: `nycon/audit/w4us-ny-con-application-hh.csv`. The card holds; no caveat file.

**The knob: how long we wait (New York City card).**

| Setting | Window | Predictions | Came true | Lift |
|---|---|---|---|---|
| cautious | 365 d | 74 | 14 (19%) | 3.61 |
| balanced | 730 d | 67 | 23 (34%) | 4.01 |
| wide | 1,095 d | 60 | 23 (38%) | 2.87 |

A second knob (not on the card): the period. Applications since 2019 only: 21 of 41 (51%) against 16% on random days, lift 3.12, median lead 298 days. Before 2019 this buyer sent most renovation work to standing job-order contracts and no separate tender appeared.

**Why the second group is only PARTIAL.** The state university hospitals advertise imaging and renovation work all the time (48% of random two-year windows contain an ad that names the same kind of unit). The permit still doubles nothing there on a word rule; it needs the hand check or a project number. Heavy equipment alone sits exactly on the line (lift 1.50, lower end 1.05).

**Coverage (misses), from the cards.** The permit catches few of all tenders: 25 of 352 in-scope New York City hospital tenders (7.1%) and 178 of 6,543 for the other operators (2.7%). Most hospital tenders are supplies, services and like-for-like replacements that need no permit. The permit is a signal for new or moved capacity, not for the daily flow.

**Worked cases (all openable in the bundles; three that wave 3 did not show).**
- Saw: application 171062, received 26 Jan 2017, Roswell Park Comprehensive Cancer Center, "Install a third MRI scanner and perform requisite renovations" ([register](https://health.data.ny.gov/resource/h343-jwie.json?con_project_number=171062)). Predicted: an MRI tender from the cancer center. Happened: "State-of-the-art 3T MRI" advertised 12 Jun 2017, 137 days later ([ad](https://www.nyscr.ny.gov/Ads/Search?Status=Archived&DateFilter=All&Keyword=2034225)). Bundle PZH0144.
- Saw: application 162595, received 30 Dec 2016, Westchester County Health Care Corporation, "Replace an existing nuclear medicine gamma camera and perform requisite renovations" ([register](https://health.data.ny.gov/resource/h343-jwie.json?con_project_number=162595)). Happened: "Nuclear Medicine Camera Replacement Project" advertised 25 May 2017, 146 days later ([ad](https://www.nyscr.ny.gov/Ads/Search?Status=Archived&DateFilter=All&Keyword=2033761)). Bundle PZH0200.
- Saw: application 231084, received 16 Feb 2023, Queens Hospital Center, "Perform renovations to expand an interventional radiology suite" ([register](https://health.data.ny.gov/resource/h343-jwie.json?con_project_number=231084)). Happened: "QUEENS - ANGIO I.R. SUITE RENOVATION" published 16 Aug 2023, 181 days later ([notice](https://a856-cityrecord.nyc.gov/RequestDetail/20230816118)). Bundle PZH0021.
- A miss, for honesty: 42 New York City applications had no matching tender inside two years (bundles W4UNM001 to W4UNM042), most of them before 2019.
- Live predictions: 15 applications whose window is still open (bundles W4UNO001 to 010 and W4UOO001 to 005).

**What a supplier does with it.** Watch the register daily. An application that names a machine tells the modality, the hospital, the budget and usually whether it is a replacement or an addition, eight months before the tender. For private hospitals (95% of New York applications) there is no public tender: the same row is a direct sales lead.

**What to tune.** Fewer false alarms: applications of USD 1m and more, not withdrawn, since 2019; for the state university hospitals add a hand check or the buyer's project number. Fewer misses: nothing in this register helps; like-for-like replacements need no permit, so pair it with equipment age and contract end dates.

**Who else can see it.** The register is open and trade newsletters report large approvals, but no tender service we know joins applications to solicitations.

**Carries over.** Countries that license heavy equipment or hospital capacity: France (regional health agency authorisations for MRI, CT, PET), Germany (state hospital plans), Portugal, Japan. Not measured here.

**Limits.** One state. The hit rule on the card is automatic (same hospital, same unit word); the bundles show the hand-checked pairs. The public date is proven for the dataset (daily posting), not row by row.

Files: `nycon/scripts/build_hh.py`, `build_nyscr.py`, `build_equip.py`, `bundles_hh.py`, `bundles_nyscr.py` under the lane's work folder; tender lists `lab/corpus_extra/w4us-ny-*.jsonl`.

## B. Health permits in other states

(Sub-lane report, kept current by the sub-lane; work folder `/bulk2/runs/prompthack-viran/work/w4-us-permissions/con/`.)

## w4-us-permissions / con: state "permission" registers for hospital machine rooms and building work (Texas and California)

Final, 28 Nov 2026. Organisations only. Every number is from a file in /bulk2/runs/prompthack-viran/work/w4-us-permissions/con/ or from a bench card.

| Signal id | Card verdict | Signals scored | Followed | Same buyers, random days | Median lead | Bundles hit / miss / open |
|---|---|---|---|---|---|---|
| w4us-tx-tabs-health-renovation-500k-5m | PROVEN (own caveat filed: show as PARTIAL) | 70 | 15 (21.4%) | 0.64% | 88 days | 11 / 10 / 0 |
| w4us-tx-tabs-health-building-500k | PARTIAL | 239 | 19 (7.9%) | 2.55% | 70 days | 3 / 17 / 0 |
| w4us-tx-tabs-health-machine-rooms | PARTIAL | 128 | 5 (3.9%) | 2.12% | 99 days | 5 / 15 / 0 |
| w4us-tx-tabs-hospital-district (hand table, no card) | none | 37 Harris Health machine-room registrations older than 180 days | 28 (76%) by tender closing date; posting date read for 3 | not measured; 0 of 39 time-reversed by closing date | 42 and 46 days (the 2 machine rooms read) | 3 / 9 / 0 |
| w4us-ca-hcai-public-hospital (hand table, no card) | none | 52 owner project numbers on both lists (UC Davis Health 36, UCSF Health 16) | 12 filed first with both dates read, 9 of them within 365 days; 3 more filed before trade-package bids | project number; 16 of the 52 numbers were tendered before the filing | 281 days (12 pairs) | 15 / 0 / 0 |
| w4us-tx-tabs-registration-hospital-works | PARTIAL, **withdrawn** (superseded by the three files above) | 62 | 5 (8.1%) | 0.33% | 120 days | moved out |

Cards: /home/ubuntu/work/prompthack-viran/hackathon/lab/cards/w4/ , scored in one batched bench_fly.sh call at 21:26 UTC on the final signal files (unchanged since 21:24). The withdrawn signal file now lies in con/withdrawn/; its card stays in the cards folder and must be read as withdrawn.

**Audit of the one PROVEN card (w4us-tx-tabs-health-renovation-500k-5m):** hand read 15 of 15 hits: 15 the same purchase, 0 related, 0 wrong (con/audit/w4us-tx-tabs-health-renovation-500k-5m.csv). (a) Tender list rows per year for its buyers: 172 (Sep to Dec 2022), 749, 893, 725, 698: no thin early tail, no cut, no re-score. (b) The signal is an event with its own date (registration date printed on the state's project page), not a first sighting. Caveat file written all the same, show as PARTIAL, because the rule was chosen after seeing data (next block).

### 1. w4us-tx-tabs-health-renovation-500k-5m (Texas, building work, 2 of 15 hits are machine rooms)

**Caveat filed (hackathon/wave4/caveats/w4us-tx-tabs-health-renovation-500k-5m.json): show as PARTIAL. The size band and the "renovation" filter were chosen after seeing data.** Stage 1 had shown, on UT Southwestern alone, that USD 1 million to 5 million works and new buildings do not; the buyer set was cut to seven after the pooled table was on screen; there is no held-out period.
**Lead check: UT Southwestern, the buyer the band was found on: 8 of 47 (17%) followed within 365 days against 2 of 53 (4%) time-reversed. The other six buyers pooled, the part not used for the choice: 7 of 24 (29%) against 0 of 21.** The other buyers do carry it, but 24 signals are fewer than the 30 the bench needs. (Hand counts: 15 of 71 against 2 of 74; the card scores 15 of 70.)

- **If this is spotted:** about 1 in 5 such registrations gets its own construction tender on the state bid board, typically 1.5 to 4 months later.
- **Verdict:** PROVEN on the card (15 of 70, interval 13.4% to 32.4%; lift 16.3 over random days, interval 2.1 to 126; matched buyers without the signal 0%; window before the signal 1 of 45; after the cut date 2 Dec 2024: 7 of 21, before: 8 of 49). My own reading is PARTIAL, for the reason in the first lines.
  Hand read: 15 hits read, 15 the same purchase, 0 related, 0 wrong. (a) No thin early tail: the tender list starts 1 Sep 2022 at its normal rate and signals before it are not scored (70 of 119 scoreable). (b) Event with its own date. A key-word search of the tender list found no earlier posting of any of the 15 jobs.
- **Where public:** Texas Department of Licensing and Regulation, building-work register "TABS", open search with no login: https://www.tdlr.texas.gov/TABS/Search . Texas law makes the owner register every building job of USD 50,000 or more before work starts. No licence text seen on the page. Tender side: Texas state bid board, https://www.txsmartbuy.gov/esbd , open.
- **Rule:** if one of seven Texas public health buyers that tender building work on the state bid board registers a renovation of USD 500,000 to under 5 million, expect its construction tender naming the same room, unit or project number within 365 days. Join: same buyer (or its university system office) and the tender title names the same room code, unit or project number; every match read by hand.
- **Numbers:** 119 registrations issued (Sep 2021 to Nov 2026), 70 scored, 15 followed (21.4%); same buyers on random days 0.64%; median lead 88 days, middle half 52 to 119, 14 of 15 at 30 days or more.
- **Knob (how long we wait):** 180 days 14 of 79 (17.7%); 365 days 15 of 70 (21.4%); 540 days 13 of 60 (21.7%). Almost everything that comes, comes within six months.
- **Breakdown:** all Texas. By buyer (hand, forward against time-reversed): UT Southwestern 8 of 47 against 2 of 53; state hospitals and living centres 4 of 9 against 0 of 5; Texas A&M Health 2 of 7 against 0 of 6; UT Health Tyler 1 of 1; Texas Tech health sciences 0 of 6 against 0 of 7; Central Health 0 of 1. By object of the 15 hits: 2 medical machine rooms (an MRI replacement, an imaging suite), 2 research labs, 11 other building work (clinics, offices, state hospital units, plant).
- **Worked cases:**
  1. Medical. Saw 7 May 2025: registration "WA1.722 UTSW MRI Replacement", USD 1,400,000 (https://www.tdlr.texas.gov/TABS/Search/Project/TABS2025018500). Predicted: a construction tender naming WA1.722 by May 2026. Happened 2 Sep 2025: "WA1.722 3T MRI Replacement" (https://www.txsmartbuy.gov/esbd/FY2025-RFP-HC-00175). Lead 118 days. Bundle W4UC0003 (stored under the machine-room signal).
  2. Not medical. Saw 9 Apr 2025: registration "KSH MSU Fencing & Courtyard Improvements", Kerrville State Hospital, USD 630,000 (https://www.tdlr.texas.gov/TABS/Search/Project/TABS2025016287). Happened 18 Jun 2025: "Project 25-001-KSH - Maximum Security Unit Fencing & Courtyard Improvements at Kerrville State Hospital" (https://www.txsmartbuy.gov/esbd/HHS0016170). Lead 70 days. Bundle W4UC0015.
  3. Lab. Saw 22 Sep 2023: registration "Biomedical Research Facility - B Wing", UT Health Tyler, USD 2,400,000 (https://www.tdlr.texas.gov/TABS/Search/Project/TABS2024001549). Happened 6 Nov 2023: "Biomedical Research 'B' Wing Renovations-Phase 1" (https://www.txsmartbuy.gov/esbd/UTHSCT2024-0001). Lead 45 days. Bundle W4UC0004.
- **What a supplier does:** a builder of clinical rooms, a shielding, medical-gas or cleanroom installer, or an imaging vendor's site-planning team reads each day's new registrations of the seven buyers, keeps renovations of USD 500,000 to 5 million, and has one to four months to see the site and line up partners. The page names the design firm, which says who writes the specification.
- **What to tune:** fewer false alarms: keep only buyers with a history of room-level tenders on the board (seven posting buyers 19 of 109; the three others 0 of 131), keep the ceiling at USD 5 million. Fewer misses: nothing found; 4 in 5 registrations go to standing job-order contractors and never get a tender of their own.
- **Who else sees it:** anyone; the register is open and searchable by date, and Texas construction lead services resell it. What is not sold is the join to each buyer's tender list with a measured rate.
- **What carries over:** the register covers every Texas public body; the join works wherever the buyer posts room-level tenders on a list that can be read completely (block 4).
- **Limits:** chosen after the fact; 15 hits, 8 at one hospital; the tender is for the building work around a machine, not the machine; buyers are assigned by name or campus address, so a registration naming only a building is missed; coverage is tiny (15 of the 3,237 postings of these buyers).

### 2. w4us-tx-tabs-health-building-500k (Texas, building work, not medical)

- **If this is spotted:** 1 in 13 gets its own tender within a year, barely above chance.
- **Verdict:** PARTIAL. Fails the hit-rate floor (7.9%, interval 5.1% to 12.1%; the lower end must reach 10%).
- **Where public:** as block 1.
- **Rule:** the same for any registration of USD 500,000 or more by any of ten Texas public academic and state health buyers.
- **Numbers:** 371 issued, 239 scored, 19 followed (7.9%); random days 2.55% (lift 2.96, interval 1.25 to 7.03); hand count time-reversed 11 of 239 (4.6%); median lead 70 days.
- **Knob:** 180 days 18 of 269 (6.7%); 365 days 19 of 239 (7.9%); 540 days 17 of 205 (8.3%).
- **Breakdown:** all Texas, building work. By size (forward against time-reversed): under USD 1 million 6 of 67 against 0 of 69; USD 1 to 5 million 10 of 107 against 3 of 109; USD 5 million and more 3 of 66 against 8 of 61. Renovation 17 of 197 against 8 of 200; new construction 2 of 40 against 3 of 35. MD Anderson, UT Medical Branch and UT Health San Antonio: 0 of 131.
- **Tender first, plainly:** of the 38 registered projects with any tender of their own on the board, 19 were registered first and 19 tendered first. Above USD 5 million the designer and the construction manager are tendered one to two years before the drawings that trigger the registration.
- **Worked cases:** (1) Saw 20 Dec 2024: registration "Alamo Hall MSU Renovations", San Antonio State Hospital, USD 13,197,000 (https://www.tdlr.texas.gov/TABS/Search/Project/TABS2025008314). Happened 4 Feb 2025: "Project 24-207-SAH, Alamo Hall Geriatric MSU Renovations, San Antonio, TX" (https://www.txsmartbuy.gov/esbd/HHS0015184). Lead 46 days. Bundle W4UC0012. (2) The other direction: design tender for the new hospital in Wichita Falls posted 17 Aug 2023 (https://www.txsmartbuy.gov/esbd/HHS0013586); the USD 360 million building was registered 23 Apr 2025, 615 days later (https://www.tdlr.texas.gov/TABS/Search/Project/TABS2025017351). Bundle W4UC0057 (filed as a miss).
- **Supplier / tune / who else / carries over:** as block 1; above USD 5 million read the register the other way (the registration dates the start of fit-out, after the design and builder tenders).
- **Limits:** as block 1.

### 3. w4us-tx-tabs-health-machine-rooms (Texas, medical machine rooms and labs)

- **If this is spotted:** on the state bid board, almost never: 1 in 26, the same as chance.
- **Verdict:** PARTIAL. Fails hit rate (5 of 128, 3.9%), both baselines (lift 1.71, interval 0.44 to 6.63) and the cut-date check (4 of 89 before, 1 of 39 after).
- **Where public:** as block 1.
- **Rule:** the same for any registration whose name or scope names a machine room or laboratory (MRI, CT, PET, linear accelerator, catheter lab, imaging, operating room, lab fit-out), any cost.
- **Numbers:** 204 issued, 128 scored, 5 followed; random days 2.12%; hand count time-reversed 6 of 129; median lead 99 days. One of the five (a PET-CT room, 17 days) is only "related" by hand: the register gives one building, the tender title another; it is not in pairs.csv.
- **Knob:** 180 days 5 of 143; 365 days 5 of 128; 540 days 5 of 114.
- **Breakdown:** all Texas, medical and lab. By machine (registrations / forward / time-reversed): MRI 20 / 2 of 10 / 0 of 12; CT 21 / 1 of 13 / 0 of 16; PET or nuclear 3 / 0 of 2 / 0 of 2; linear accelerator 14 / 0 of 10 / 0 of 10; catheter lab 8 / 0 of 6 / 0 of 3; other imaging 20 / 0 of 9 / 1 of 13; operating room 15 / 0 of 12 / 0 of 7; lab fit-out 103 / 2 of 67 / 5 of 66. Clinical rooms without labs: 3 of 62; at the seven posting buyers 3 of 18, all three at UT Southwestern.
- **Why it fails:** the largest machine-room owner (MD Anderson, 89 of the 204) never tenders a room on the state board, and labs in new buildings are registered after their tenders.
- **Worked case:** Saw 2 Mar 2023: registration "UTSW MMC - Imaging Suite", USD 2,400,000, fit-out for MRI, CT, X-ray and ultrasound (https://www.tdlr.texas.gov/TABS/Search/Project/TABS2023013106). Happened 9 Jun 2023: "Moncrief MT Imaging Expansion" (https://www.txsmartbuy.gov/esbd/FY2023-RFP-HC-00021). Lead 99 days. Bundle W4UC0001.
- **Supplier / tune:** use the machine words only at buyers that post each room (UT Southwestern on the state board; the hospital districts in block 4).
- **Limits:** across Texas about 9 in 10 machine-room registrations are private hospitals (170 MRI room jobs in the first harvest, 21 at a public system): a sales lead, not a tender forecast.

### 4. Harris Health machine rooms (w4us-tx-tabs-hospital-district): hand table, not benched

**Stage 3 result: the bench was not possible. A posting date could be read for exactly 3 of the 42 distinct Harris Health tenders in the table (2 of them machine rooms). No signal file was written.** Routes tried without touching the bot check: Internet Archive copies of the portal (5 captures, none of our tenders); the portal's open list data (10 fields per tender, closing date only); the county purchasing site (4 pages, no dated list); 43 web searches for the 39 undated tenders (only the 3 known tender documents came back); the newspaper legal-notice host (does not resolve); wave 3's state bid board harvest (35,633 postings, none from Harris Health).

- **If this is spotted:** a Harris Health registration naming an imaging or treatment room of USD 150,000 or more is followed by a construction tender for that room in about 5 of 6 cases (26 of 31), most likely two to six weeks later. Soft: the order is read for 2.
- **Verdict:** no card. Own reading: strongest medical version of the Texas signal, not proven, lead short.
- **Where public:** signal as block 1. Tenders: Harris County Purchasing's open portal list, https://harriscountytx.bonfirehub.com/portal/?tab=openOpportunities (2,293 postings since May 2021; title, reference and closing date are open; each tender page answers a script with a bot check, which was not circumvented).
- **Rule:** if Harris Health registers a job naming an imaging or treatment machine, expect the county's construction tender naming the same room.
- **Numbers:** 39 registrations (Sep 2021 to Aug 2026); 29 have a tender naming the same room and every one closed after the registration; of the 37 older than 180 days, 28 (76%). Time-reversed by closing date: 0 of 39. The other way round: 27 of the 28 imaging-room tenders in the portal list had a registration before they closed. Posting date read for 2 of the 29: 46 and 42 days after the registration; a cardiac care unit: 11 days. By closing date the median tender closed 85 days after the registration.
- **Knob (by closing date):** closed within 90 days 17 of 37; within 120 days 23 of 37; within 180 days 28 of 37.
- **Order, the weak point (29 pairs):** posting date read 2; tender closed 75 or more days after the registration (longer than the longest documented open period, 73 days) 18; closed 45 to 74 days after 8; under 45 days 1; before the registration 0.
- **Breakdown:** Texas, medical. By registered cost: under USD 150,000: 2 of 6; USD 150,000 to 500,000: 16 of 21; USD 500,000 and more: 10 of 10. Whole table, three districts: 58 pairs (Harris Health 45, University Health in San Antonio 6, University Medical Center of El Paso 7), 34 of them machine rooms; no rate for the two smaller districts.
- **Worked cases (posting date read in the buyer's own tender document, section 1.0; the documents were read as copies on a bid aggregator's file server):**
  1. Saw 16 Mar 2026: registration "Harris Health: Ben Taub Nuclear Medicine Gamma Camera & SPECT/CT", USD 3,692,053 (https://www.tdlr.texas.gov/TABS/Search/Project/TABS2026015097). Predicted: a construction tender for that department within months. Happened 1 May 2026: "Nuclear Medicine Renovation & Systems Upgrade at Ben Taub Hospital", job 26/0138 (https://harriscountytx.bonfirehub.com/opportunities/233431). Lead 46 days. Bundle W4UC0062.
  2. Saw 19 Sep 2025: registration "Scan Sys/CT/Axial/Full-Body", Lyndon B. Johnson Hospital, USD 549,479, replace the CT machine and remodel the control room (https://www.tdlr.texas.gov/TABS/Search/Project/TABS2026001384). Happened 31 Oct 2025: "Renovation of Imaging and Radiology Space at Lyndon B. Johnson Hospital (Estimated Budget - $550,000)", job 25/0337 (https://harriscountytx.bonfirehub.com/opportunities/207901). Lead 42 days. Likely the same job (budget within USD 521); the tender text does not name the scanner. Bundle W4UC0064.
  3. Not a machine. Saw 23 Feb 2026: registration "HH BTH Level 6 CCU Renovation", USD 3,600,000 (https://www.tdlr.texas.gov/TABS/Search/Project/TABS2026013283). Happened 6 Mar 2026: "Cardiac Care Unit (CCU) & Acute Care Unit Renovation at Ben Taub Hospital", job 26/0074 (https://harriscountytx.bonfirehub.com/opportunities/223611). Lead 11 days. Bundle W4UC0063.
- **What a supplier does:** watches the register for the district's hospital and clinic names with a machine word; the tender for the room work is weeks away, and the machine purchase behind it has already been decided.
- **What to tune:** fewer false alarms: USD 150,000 or more. Fewer misses: none found; the 9 misses are small swaps (USD 50,000 to 300,000; bundles W4UC0065 to W4UC0073).
- **Who else sees it / carries over:** as block 1; any Texas district with an open portal list.
- **Limits:** closing dates, not posting dates; room names and budgets read by hand (in 15 of 39 cases another room at the same site had a tender in the window before); the machine itself is not traced. Table: con/districts_candidates.csv (58 rows).

### 5. California hospital building filings (w4us-ca-hcai-public-hospital): hand table, not benched

**Stage 3 result, UC Davis Health by project number in both directions.** Complete filing list of its medical centre (state facility number 10619): 201 new-project applications from January 2021 to 28 Nov 2026 (28, 49, 46, 42, 25, 11 a year); 176 carry an owner project number, 105 distinct numbers. Tender side: the owner's two pages (out to bid, awarded contracts) today and in 21 Internet Archive copies from April 2023 on: 85 distinct numbers. **36 numbers are on both lists:**

| Class (con/ucdh_hand_table.csv) | Numbers | Of them machine rooms |
|---|---|---|
| Filed first, both dates read (tender 47, 133, 154, 201, 254, 308, 315, 352, 859, 1,028 days after the filing) | 10 | 3 |
| Filed before the bid call, but an earlier prequalification call could not be found | 1 | 1 |
| Tendered first (certain: the call or the contract start is before the filing) | 10 | 4 |
| Filed before the contract start, call date not read (awarded list only) | 12 | 0 |
| Many packages, order open | 3 | 0 |

69 filed numbers were never on the tender pages (small jobs under standing contracts, or tendered before April 2023); 49 tendered numbers have no filing (other buildings, or design-build jobs not filed yet). No bench: the tender list is a set of page copies with a 14-month hole (Oct 2023 to Dec 2024), and only 10 pairs have a read date.

**Stage 4, the other public owners with a printed number.** In the harvest period the owner's number is printed in 72 of 83 UC San Diego Health filings, 66 of 78 UCSF Health, 3 of 64 UCLA Health, 0 of 76 UC Irvine Health and 0 of 83 County of Santa Clara filings (con/ca4_stats.json). UC San Diego's tender list is a plan room whose robots.txt sets "ai-input=no" as a condition of access: not read. UCSF's site answers scripts with a bot check, which was not circumvented; its bid, bid-summary and awarded pages were read in 24 Internet Archive copies (bid page: 8 copies, 30 Jul 2023 to 9 Aug 2026; a call posted and removed between two copies is not seen) plus 8 archived tender documents. Complete filing lists of its three hospitals (facility numbers 12476, 12443, 18181) from January 2021: 262 filings, 221 with a number, 178 distinct numbers; 98 numbers on the tender pages; **16 on both lists** (con/ucsf_hand_table.csv):

| Class, UCSF Health | Numbers | Machine rooms and laboratories |
|---|---|---|
| Filed first, the owner's own bid call read (132 and 555 days after the first filing) | 2 | 1 |
| Filed before the trade-package bids (359, 233, 157 days; one not dated), prime call date not read | 4 | 2 |
| Prime contract tendered first (call, award or agreement dated before the filing; one agreement a day after it) | 6 | 2 |
| Filed before the award or the first page sighting, call date not read | 4 | 1 |

162 filed numbers were never on a page copy and 82 tendered numbers have no filing. UCSF buys its machine rooms through prequalified construction-manager contracts that are called before the filing (CT expansion: contract dated 13 May 2024, filed 27 Jan 2025; emergency X-ray room: awarded 6 May 2026, filed 28 Sep 2026); three more rooms are tendered and not filed yet, three filed ones were never on a page copy. The filing leads for small lump-sum jobs (pathology tissue processor, 132 days) and for the trade packages bid under an earlier prime contract.

**Pool of both owners:** 52 numbers on both lists: 12 filed first with both dates read (9 within 365 days), 3 filed before dated trade-package bids, 16 tendered first, 21 undated. That is under 30 scoreable filings and neither tender list is complete, so no signal file was written and nothing was benched.

- **If this is spotted:** at these owners, a filing with a project number is more often behind its tender than ahead of it (12 filed first against 16 tendered first; UC Davis 10 against 10, UCSF 2 against 6). When the job is design-bid-build the filing comes first and the tender follows 5 to 12 months later; design-build and early-prequalified jobs run the other way.
- **Verdict:** no card. Own reading: a clean join with a long lead, but direction depends on the delivery method; not proven.
- **Where public:** California Department of Health Care Access and Information, eServices portal, public "Search Projects" form with no login (date range, project type, facility number): https://esp.hcai.ca.gov/CitizenAccess/Cap/CapHome.aspx?module=Permits&TabName=Permits . No licence text seen. The state's report centre and dashboard refuse our addresses; the open-data files hold county totals only. Tender side: the owner's own pages, https://health.ucdavis.edu/facilities/work-with-us/contractors/out-to-bid and .../awarded-contracts .
- **Rule:** if a California public hospital files a new-project application whose name carries the owner's own project number, expect the owner's construction tender under the same number within 365 days. Join: the identical project number on both ends; four of the ten UC Davis tender documents also print the state filing number. At UCSF the count of leading zeros differs (PRO-063 in the filing, PRO-000063 in the tender); those four bundles are marked organisation+object.
- **Numbers:** harvest of the whole state: 6,212 filings (every week from 29 Jul 2024 to 28 Nov 2026: 5,872, median 43 a week), 408 naming a machine room by key word (6.6%), 30 of those at public owners by hand read. UC Davis: table above; of the 10 read pairs, 8 within 365 days; median 281 days. UCSF: 2 read pairs (132 and 555 days) and 3 trade-package pairs. Codes already seen before the signal: 16 of 52 (10 of 36 and 6 of 16).
- **Knob (window, the 12 read pairs of both owners):** 180 days 4; 365 days 9; three years 12.
- **Breakdown:** California. Medical machine rooms, UC Davis: filed first 3 (two CT rooms 201 and 308 days, an intensive-care equipment-boom job 154 days); filed before the bid call with the prequalification date unknown 2 (catheter-lab X-ray equipment 234 days; a nuclear medicine remodel 253 days, matched by name, its filing carries no number); tendered first 4 (operating rooms, imaging suites, a catheter lab and a pathology lab, at least three of them design-build). UCSF: filed first 1 (pathology tissue processor, 132 days), filed before trade-package bids 2 (emergency CT room, 359 days; neuro interventional room, not dated), tendered first 2, undated 1 (nuclear medicine hot lab). Santa Clara County, O'Connor Hospital: 67 filings since 2021, 7 naming a machine room, a county tender found for 3, one read.
- **Worked cases:**
  1. Medical. Saw 28 Jul 2023: filing S231068-34-00 "9557220 SESP 1st Floor Rad Reconfigure Space for New Scanners" (search form above, filing day 07/28/2023). Predicted: a tender under number 9557220 by July 2024. Happened 31 May 2024: UC Davis Health advertisement for bids, Project No. 9557220, CT room rebuilt for a replacement scanner, which prints the filing number (https://health.ucdavis.edu/media-resources/facilities/documents/pdfs/9557220/advertisement.pdf). Lead 308 days. Bundle W4UC0078.
  2. Laboratory, UCSF. Saw 1 Sep 2023: filing S231256-38-00 "(PRO-063) MZ B Bldg. 2nd Floor". Happened 11 Jan 2024: UCSF Medical Center advertisement for bids, Project No. PRO-000063, contract LF0220, pathology tissue processor installation, estimate USD 600,000, read from the Internet Archive copy (https://web.archive.org/web/20240202103051/https://realestate.ucsf.edu/sites/g/files/tkssra6491/f/Advertisement_LF0220_PRO-000063_Final_1-10-24_Addendum%231.pdf). Lead 132 days. Bundle W4UC0086.
  3. Medical, second owner. Saw 20 Nov 2023: filing S231661-43-00 "263-CP23006-1 - ... O'Connor Hospital: Catheterization Lab 2 (Room 2364) equipment replacement and renovation". Happened 25 Sep 2024: County of Santa Clara invitation to bid 263-CP23006-3, same room, estimate USD 3.2 million. Lead 310 days. **The tender document was read from an aggregator copy** (https://media.governmentnavigator.com/media/bid/1727465561_2024-9-27_ITB-FY25-263-CP23006-3.pdf); the county's own portal page was not opened. Bundle W4UC0077.
- **What a supplier does:** searches the portal weekly for the project-number prefixes of public owners; a filing naming a scanner room gives five to twelve months before the room contractor is called, enough to reach the owner about the machine and the room work.
- **What to tune:** fewer false alarms: drop numbers already on the owner's tender page (design-build), and keep the capital numbers (prefix 95: 50 filed, 26 on the tender pages, 9 filed first with a read date, 10 tendered first) over the small-job numbers (prefix M0: 55 filed, 10 on the tender pages, 1 with a read date). Fewer misses: read the owner's capital plan, which names the same rooms years earlier.
- **Who else sees it:** anyone can search; no reseller seen. **What carries over:** the other University of California medical centres and county hospitals use the same number-in-the-name habit (San Francisco counted above; San Diego prints it but its tender list could not be read; Santa Clara, UCLA and UC Irvine print it rarely or not at all in 2024 to 2026).
- **Limits:** two owners counted; the UCSF tender end is read from Internet Archive copies only, and its trade-package pairs (W4UC0087 to W4UC0090) are subcontract calls under a prime contract whose own call may be earlier; the filing date is the date in the list, same-day visibility not verified; the tender date is the day the owner's document says the papers become available; two of the ten pairs have leads over two years and are in pairs.csv only (W4UC0083, W4UC0084), outside the rule's window.

### Dead ends (the count that killed each)

- **Harris Health as a benched signal:** 3 posting dates readable of 42 tenders; 30 were needed.
- **Three state-board buyers that never tender a room (MD Anderson, UT Medical Branch, UT Health San Antonio):** 0 of 131 registrations followed.
- **Private machine rooms statewide:** about 9 in 10 registrations are private hospitals; no tender exists.
- **North Carolina certificate of need:** the university hospital posted 3 solicitations on the state portal since January 2023.
- **Hawaii certificate of need:** 509 applications are public, about 35 from public operators; 0 readable procurement lists.
- **Michigan, Kentucky, Connecticut certificates of need; Florida plan review; South Carolina, Mississippi and Virginia bid portals:** 0 pages opened from our addresses (403, timeout or bot wall).
- **Washington certificate of need:** covers beds and facilities; 0 machine filings. **Georgia:** almost no hospital buyers on the state bid register.
- **UTHealth Houston, UNT Health Science Center:** 0 postings on the state board. **JPS Health Network, Parkland:** tender lists not readable (timeout; registration wall).
- **California report centre and open-data files:** 79,344 rows of county totals, 0 projects; replaced by the eServices search.
- **Our own register list:** the first harvest had lost 8,909 of 133,890 registrations (6.7%, every 15th and last day of a month); refetched, pool 437 to 438, all numbers recomputed before the final bench.

### Agrees / differs with wave 3 (w3-us-patient-zero, state permit for hospital equipment and building work)

- **Agrees.** Same join (same hospital, tender names the same unit, read by hand) and small numbers on both sides. The permit is late for big buildings: wave 3 saw designer tenders 811 and 587 days before the request in Virginia; here 19 of 38 linked Texas projects were tendered first, and 16 of 28 decided California numbers (UC Davis 10 of 20, UCSF 6 of 8). Most filers are private (95% of New York applications; about 9 in 10 Texas machine-room registrations). The tender side decides: no readable tender list, no signal.
- **Agrees on timing in California.** A plan-review filing leads by months, like New York's certificate of need (wave 3 median 305.5 days; UC Davis median 281 days, Santa Clara 310).
- **Differs.** (1) Wave 3's largest miss was like-for-like equipment replacement, which needs no certificate of need. The Texas registration and the California filing do not have that hole: room work around a replacement machine must be filed (Harris Health: 27 of 28 imaging-room tenders had a registration first; UC Davis: two CT replacements filed 201 and 308 days ahead). (2) The Texas signal sits much later: weeks to four months, because it is filed when the drawings are ready. (3) Wave 3's permit did not beat its placebo in the forward year (4 of 17 against 3 of 17); the narrow Texas rule holds after its cut date (7 of 21) but was chosen after seeing data. (4) In California the join is an identical number, not a hand-read unit name. (5) Nothing here re-tests a route wave 3 closed.

### Files

- con/RESULT.md, IDEAS.md, pairs.csv (38 strict pairs: 18 Texas state board, 3 Harris Health, 17 California), audit/, withdrawn/.
- Evidence: /bulk3/runs/prompthack-viran/evidence/ w4us-tx-tabs-health-renovation-500k-5m (21), -building-500k (20), -machine-rooms (20), w4us-tx-tabs-hospital-district (12), w4us-ca-hcai-public-hospital (15): 88 bundles, all valid.
- Numbers: con/stats_pool.json, tx_signals_pool.jsonl, districts_candidates.csv, ucdh_hand_table.csv, ucdh_stats.json, ucdh_tenders.json, ucsf_hand_table.csv, ucsf_tenders.json, ca4_stats.json.
- Bench: hackathon/lab/signals/w4/w4us-tx-tabs-health-*.json (3), lab/corpus_extra/w4us-tx-esbd-health-pool.jsonl (3,391 postings), lab/cards/w4/.
- Scripts and raw pages: con/scripts/, con/raw/, con/drun_*/ .

## C. Capital plans and state transport programmes

(Sub-lane report, kept current by the sub-lane; work folder `/bulk2/runs/prompthack-viran/work/w4-us-permissions/plans/`.)

## RESULT: sub-lane "plans" (W4UP): capital plans and schedules before the solicitation

Final text, 2026-11-28. Four buyers: Board of Regents of the University System of Georgia (university, laboratory and health buildings), North Carolina Department of Transportation (NCDOT), Virginia Department of Transportation (VDOT), New York City Department of Design and Construction. Every signal is measured on complete lists: every line of every plan edition we could get, hits and misses, against the buyer's full list of solicitations. All eleven signal files were scored in one bench batch at 22:16 UTC on their final form. No file was abandoned; no caveat file was written (reasons under each PROVEN verdict).

| Signal id | Card | Signals scored | Followed | Before the signal | Median lead | Bundles hit/miss/open |
|---|---|---|---|---|---|---|
| w4us-vdot-24m-adschedule | PROVEN | 253 | 190 (75%) | exact number; 22 of 267 already in a notice | 151 days | 34/12/6 |
| w4us-ncdot-12m-letlist | PROVEN | 1,080 | 626 (58%) | exact number; 80 of 1,508 | 149.5 days | 30/10/2 |
| w4us-ga-usg-capital-request | PROVEN | 145 | 81 (56%) | exact number; 2 of 118 | 304 days | 33/11/4 |
| w4us-ga-usg-design-to-construction | PROVEN | 114 | 82 (72%) | exact number; 0 of 110 | 44 days | 30/10/2 |
| w4us-vdot-syip-newly-underway | PARTIAL | 49 | 15 (31%) | exact number; 9 of 74 | 200 days | 23/10/3 |
| w4us-vdot-syip-cn-underway | PARTIAL | 270 | 78 (29%) | exact number; 31 of 158 | 244.5 days | 32/12/0 |
| w4us-ga-usg-equipment-line-instrument | PARTIAL | 16 | 9 (56%) | same buyers, random days: 31% | 420 days | 4/4/0 |
| w4us-nyc-dashboard-phase | PARTIAL | 445 | 19 (4.3%) | exact number; 83 of 169 | 149 days | 6/4/0 |
| w4us-nyc-dashboard-phase-730d | PARTIAL | 231 | 27 (12%) | exact number; 83 of 169 | 485 days | same bundles as the row above |
| w4us-vdot-syip-upc | DEAD | 3,001 | 200 (6.7%) | exact number; 1,579 of 2,114 | 200 days | 34/12/5 |
| w4us-ga-usg-capital-request-later-phase | DEAD | 117 | 16 (14%) | exact number; 106 of 115 | 18.5 days | 3/6/0 |

"Exact number": the tender must quote the same project or contract number, so there is no random-day rate; the column counts the numbers already in a notice on or before the signal date.

What the cards say together: (1) a buyer's own schedule of planned advertisements is the strongest signal, in two states, five months ahead; (2) a capital budget line predicts a tender only when it says the money is for the first phase (Georgia 56%, 87% under "Design"; later-phase lines 14%); (3) a plan line or a phase label alone does not time a tender (Virginia 6.7%, New York City 4.3%); (4) medical and laboratory buildings behave like the rest or better, but the step from building to instrument is not shown.

### 1. w4us-vdot-24m-adschedule: Virginia 24-month advertisement schedule

**If this is spotted:** a row with a target date inside 12 months is advertised within a year in 3 of 4 cases, typically 2 to 7 months after the row was public.

**Verdict: PROVEN** (card). It passes every fixed threshold.

Dating note. The first bench run gave PARTIAL: 29 of 266 project numbers were already in a notice on or before the signal date (10.9%; limit 10%), because we had dated the live file by our fetch day, 2026-11-28. Its web server sends "Last-Modified: Wed, 14 Oct 2026" and the file's own property says the same day; eight of its rows were advertised on 2026-11-10. Re-dated to 2026-10-14: 22 of 267 (8.2%), PROVEN, with the same hit rate. The verdict does not hang on that date: the three archived editions alone give 12 of 249 rows (4.8%; own count, `plans/scripts/s3_va_nolive.py`). First card: `plans/card_24m_first_run_live_dated_by_fetch.md`.

Hand read: 20 hits read, 20 the same purchase, 0 related, 0 wrong (`plans/audit/w4us-vdot-24m-adschedule.csv`): 17 carry the same project number (UPC) and state project number; in 3 the UPC is one of two to four in a bundled advertisement. (a) Tender list rows per year: 356, 352, 377, 309 (2023 to 2026); no thin early tail. (b) A first sighting in the editions we got (three Internet Archive copies and the live file), one signal per edition and row. No random-day baseline exists for an exact number. Rows stay on the schedule after their advertisement, so "already in a notice" is not empty by construction; capture dates are late, so leads are understated; counted once per UPC the result is 153 of 195 (78%).

**Where public.** An Excel file on VDOT's Advertisements page, always at the same address: https://www.vdot.virginia.gov/media/vdotvirginiagov/doing-business/business-opportunities/highway-contractors/advertisements/VDOT24MthADSched_acc.xlsx . No login, no API, no licence statement seen. VDOT overwrites it about monthly; old editions are Internet Archive copies of the same address (2025-02-03, 2025-03-06, 2025-10-10). Tender side: the monthly Notice of Advertisement PDFs on the same page.

**Rule.** If the schedule lists project number (UPC) X with a target advertisement date within the next 12 months, expect a VDOT Notice of Advertisement quoting UPC X within 365 days.

**Numbers (card).** 563 signals (72 + 68 + 269 archived, 154 live and open); 253 scoreable. Followed: 190 of 253 (75%; 95% interval 69% to 80%). Lead: median 151 days, middle half 60 to 217, 89% at 30 days or more; 15 hits inside 7 days. Not ahead: 6.7%. Orders caught: 163 of 674 (24%). After the cut date 2025-03-06: 139 of 163 (85%); before: 51 of 90 (57%).

| Knob: how near the target date is | Predictions | Came true | Orders caught |
|---|---|---|---|
| cautious: target within 6 months | 148 | 118 (80%) | 114 of 674 |
| balanced: target within 12 months | 253 | 190 (75%) | 163 of 674 |
| wide: every row | 409 | 206 (50%) | 172 of 674 |

**By sector and state.** Highway and bridge construction, Virginia. Medical or laboratory: none. Coverage by order type (own count): project orders 159 of 302 were on an earlier edition; paving schedules 13 of 277.

**Worked cases.**
- Saw 2025-10-10: row "07/2026 | 120611 | Rte 460 & Alt Route 220 Intersection Improvements | 23,055,265". Predicted: an advertisement quoting UPC 120611 before 2026-10-10. Happened 2026-05-12: Order No A17, "UPC: 120611, 122110, Value: $31,579,000". Lead 214 days. Signal: https://web.archive.org/web/20251010235804/https://www.vdot.virginia.gov/media/vdotvirginiagov/doing-business/business-opportunities/highway-contractors/advertisements/VDOT24MthADSched_acc.xlsx . Tender: https://www.vdot.virginia.gov/media/vdotvirginiagov/doing-business/business-opportunities/highway-contractors/advertisements/0526FIRST_acc.pdf (page 17). Bundle W4UP5097.
- Miss. Saw 2025-02-03: UPC 111666, "#SMART18 - ROUTE 7/ROUTE 690 INTERCHANGE", USD 45.7 million, target 2025-08-26. No advertisement quotes it up to 2026-11-10. Bundle W4UP5157.

**What a supplier does.** Reads the file each month; for each row inside 12 months notes district, estimate and target month, and lines up subcontractors, plant, bonding and products. New rows and moved target months are the news.

**What to tune.** Fewer false alarms: target within 6 months (80%). Fewer misses: every row (172 orders caught, but half the rows do not follow within a year). Paving schedules are almost never on it.

**Who else sees it.** Everyone; the file sits where contractors fetch the advertisements. Whether commercial lead services carry these rows was not checked.

**What carries over.** Any buyer's own list of planned advertisements with project numbers and target months; where the file is overwritten, the Internet Archive gives dated editions. Found, not measured: Finland, Väylävirasto "Investointien toteutuksen hankintaohjelma" (about 100 contract rows with a procurement start date, no contract number); Sweden, Trafikverket "Planerade upphandlingar", and United Kingdom, National Highways contracts pipeline (both seen in a search only).

**Limits.** Three archived editions and one open one. The 2024 notices were partly rebuilt from per-order files (214 orders, lead project number only). All 52 bundles carry the UPC inside the signal quote.

### 2. w4us-ncdot-12m-letlist: North Carolina 12 Month Let List

**If this is spotted:** a row whose letting is 35 to 250 days away gets its Invitation to Bid within a year in about 6 of 10 cases (about 1 in 2 when each contract is counted once), typically 3 to 7 months later.

**Verdict: PROVEN** (card). It passes every fixed threshold. It repeats signal 1 in a second state.

Hand read: 20 hits read, 20 the same purchase, 0 related, 0 wrong (`plans/audit/w4us-ncdot-12m-letlist.csv`): the same contract or WBS number in all, both numbers in 16; 2 are combined contracts whose invitation prints the partner project's WBS number. (a) Tender list rows per year: 198, 76, 78, 157, 132, 102, 115, 134, 118 (2018 to 2026); no thin early tail. (b) A first sighting in the editions we got (18 Internet Archive copies and the live file; 1,981 of 2,055 signals dated by the capture day), one signal per edition and row: the 2,055 rows are 794 distinct contracts. Counted once per contract at its first eligible row: 224 of 472 (47%; own count, `plans/scripts/s3_distinct.py`). No random-day baseline exists for an exact number; rows stay listed after the invitation, so "already in a notice" is not empty by construction.

**Where public.** https://connect.ncdot.gov/letting/Pages/Letting-List.aspx : a monthly PDF "12 Month Let List" with contract number, WBS number, county, description, estimate and tentative letting date. No login; no licence statement seen. Only the current file is kept; older editions are Internet Archive copies (2019-02-26 to 2026-03-09). Tender side: the monthly "Invitation to Bid" PDF in the public Central Letting library of the same site (174 documents, 2018 to 2026-11-19), posted a median 28 days before the letting.

**Rule.** If the 12 Month Let List shows a project (contract number or WBS number) with a tentative letting date 35 to 250 days ahead, expect an NCDOT Invitation to Bid naming that contract or WBS number within 365 days.

**Numbers (card).** 2,055 signals; 1,080 scoreable. Followed: 626 of 1,080 (58%; 95% interval 55% to 61%). Lead: median 149.5 days, middle half 81.8 to 221, 90% at 30 days or more; no hit inside 7 days. Not ahead: 2.8%. Contracts caught: 335 of 883 (38%). After the cut date 2025-02-08: 182 of 248 (73%); before: 444 of 832 (53%). Matched organisations without the signal: 23%.

| Knob: how near the tentative letting is | Predictions | Came true | Contracts caught |
|---|---|---|---|
| cautious: within 125 days | 467 | 295 (63%) | 205 of 883 |
| balanced: within 250 days | 1,080 | 626 (58%) | 335 of 883 |
| wide: every row | 1,797 | 800 (45%) | 374 of 883 |

**By sector and state.** Highway and bridge construction, North Carolina. Medical or laboratory: none. Own count: by edition 34% (2019-02) to 79% (2021-01); of 450 misses, 274 were advertised later than 365 days.

**Worked cases.**
- Saw 2025-02-08: row "B-5716, Rockingham County, bridge 140 over Dan River", contract C204829, WBS 45672.3.1, USD 12.3 million, tentative letting 2025-06-17. Predicted: an invitation naming C204829 before 2026-02-08. Happened 2025-07-22: Invitation to Bid for the letting of 2025-08-19, "CONTRACT ID : C204829 45672.3.1". Lead 164 days. Signal: https://web.archive.org/web/20250208175457/https://connect.ncdot.gov/letting/12%20Month%20Tentative%20Letting%20Library/12%20MONTH%20LET%20LIST%20(FEBRUARY%202025%20-%20FEBRUARY%202026).pdf (page 12). Tender: https://connect.ncdot.gov/letting/Central%20Letting/08-19-2025%20Central%20Letting/August%20Invite.pdf (page 17). Bundle W4UP9174.
- Miss. Saw 2019-09-18: row "U-5302, Wake County, US 401", contract C204512, tentative letting 2020-03-17. The invitation came on 2026-02-17, more than six years later. Bundle W4UP9387.

**What a supplier does.** Reads the list each month, keeps rows 1 to 8 months from letting, and prepares for the invitation about four weeks before the letting date.

**What to tune.** Fewer false alarms: letting within 125 days (63%). Fewer misses: every row (45%, 374 contracts).

**Who else sees it.** Everyone; contractors read it.

**What carries over.** As signal 1. The test to copy: keep every edition, join by contract number, require the planned date to be 1 to 8 months ahead, count each contract once.

**Limits.** Editions survive for 19 of about 93 months, none for 2023 and 2024. Signal date is the capture day. 123 design-build rows and 117 rows under 35 days from letting are left out by rule.

### 3. w4us-ga-usg-capital-request: Georgia university capital request, lines with first money

**If this is spotted:** a line under "Design" gets a design or construction solicitation within a year in almost 9 of 10 cases, 9 to 10 months later; any first-money line in about 1 of 2.

**Verdict: PROVEN** (card). It passes every fixed threshold.

Wave 3 already measured this register: PROVEN, 79 of 124 request lines followed, lead 311 days. What the bench adds: (1) all 279 lines of 12 yearly requests against one complete tender list, split by the request's own category: first-money lines hold (this file), later-phase lines are DEAD (signal 10); all lines in one file scored PARTIAL (`plans/card_ga_capital_request_all_lines_first_run.md`); (2) the knob: "Design" lines 47 of 54; (3) the check after a cut date: 18 of 30; (4) the medical and laboratory split; (5) the institutions' own postings in the tender list, which turns the lower bound of 79 of 145 (`plans/card_ga_capital_request_board_list_only.md`) into 81 of 145; (6) the next step of the chain (signal 4).

Hand read: 20 hits read, 20 the same purchase, 0 related, 0 wrong (`plans/audit/w4us-ga-usg-capital-request.csv`): each notice title names the same institution and project as the request line and carries the J-number. The 2 hits joined by project name were read as well: same building, same phase. (a) Tender list rows per year: 44 in 2014 (from April), then 15 to 40 a year; no thin early tail. (b) The signal has its own date: the board meeting that votes on the request. The line carries no number; the J-number is given later and matched by name, so "already in a notice" (2 of 118) is close to empty by construction. The control that is not empty: the same request's later-phase lines, 106 of 115 already in a notice and 14% followed.

**Where public.** Board meeting agendas (PDF) at https://www.usg.edu/regents/meetings , appendix "Fiscal Year 20XX Capital Request": every project by institution and name under Design, Construction, Equipment, Design and Construction, Small Capital Projects. No login; no licence statement seen. Tender side: Georgia Procurement Registry, https://ssl.doas.state.ga.us/gpr/ , no login; its search returns every posted event of an agency with its posting date.

**Rule.** If the capital request lists a building project of a University System of Georgia institution under a category that includes design money, expect a design or construction solicitation for the same institution and project (carrying its J-number, or posted by the institution under the same project name) in the registry within 365 days.

**Numbers (card).** 154 lines in 12 requests (2015-09-15 to 2026-08-13); 145 scoreable. Followed: 81 of 145 (56%; 95% interval 48% to 64%). Lead: median 304 days, middle half 271 to 338, all at 30 days or more. Not ahead: 0.8%. Solicitations caught: 162 of 329 (49%). After the cut date 2023-09-08: 18 of 30; before: 63 of 115. Matched organisations without the signal: 22%.

| Knob: the request category | Predictions | Came true | Solicitations caught |
|---|---|---|---|
| cautious: "Design" only | 54 | 47 (87%) | 115 of 329 |
| balanced and wide: every category with design money | 145 | 81 (56%) | 162 of 329 |

Own count: Small Capital Projects 29 of 83 (35%), the weak part. By request year: 19 of 19 in 2015 to 2017; 21 of 64 in 2018 to 2021; 41 of 62 in 2022 to 2025. Of the 64 misses, 36 were tendered later than 365 days and 28 have no solicitation we could find.

**The tender list.** 364 notices of the Board and the state construction commission that carry a J-number, plus 20 postings the institutions made themselves: 8 with a J-number in the event number and 12 found by project name among the 4,845 competitive postings of the 26 institutions (list in `plans/scripts/ga_inst_extra.py`). Added only when the posting names the same project and scope and is a design or construction solicitation, whether it came after or before the request (one came before, J-329); goods purchases were not added.

**By sector and state.** Georgia only. Medical and laboratory, own count:

| Building type | Balanced | "Design" only | Lead, median |
|---|---|---|---|
| medical and health (nursing, dental, health science, translational research) | 5 of 7 | 5 of 5 | 269 days |
| science, laboratory, research, engineering | 21 of 30 | 15 of 17 | 296 days |
| other university buildings | 55 of 108 | 27 of 32 | 308 days |

Seven closed medical lines is a small group; its two misses are a dental hygiene teaching lab (design request at 400 days) and a nursing simulation center (only a goods request). These are buildings, not instruments.

**Worked cases.**
- Saw 2024-08-14: category Design, "Augusta University - Translational Research Building (Health Sciences)", USD 13.3 million requested of 146.2 million. Predicted: a design or construction solicitation before 2025-08-14. Happened 2025-04-15: "AU J-442-PM Translational Research Building". Lead 244 days. Signal: https://pxl-usgedu.terminalfour.net/prod01/channel_4/media/usg/regents/board-meetings/Board_of_Regents__August_14,_2024_Agenda_(p).pdf (page 33). Tender: https://ssl.doas.state.ga.us/gpr/eventDetails?eSourceNumber=PE-47200-RFQ-2025-000000082&sourceSystemType=gpr20 . Bundle W4UP8062.
- Saw 2019-09-10: Small Capital Projects, "University of Georgia - Driftmier Engineering Center Renovations - Phase III", USD 5.0 million. Happened 2020-09-03: the university's own posting "RFQ/P CMAR Driftmier Renovation Phase III". Lead 359 days; joined by name and phase. Signal: https://pxl-usgedu.terminalfour.net/prod01/channel_4/media/usg/regents/board-meetings/agenda_2019_09.pdf . Tender: https://ssl.doas.state.ga.us/gpr/eventDetails?eSourceNumber=2151800UGA-BORCMR-2021-330&sourceSystemType=doas . Bundle W4UP8101.
- Miss. Saw 2024-08-14: "Georgia College & State University - Nursing Simulation Center", USD 5.0 million. No design or construction solicitation up to 2026-11-25. Bundle W4UP8135.

**What a supplier does.** Reads the appendix each September and notes institution, building and cost of each Design line. Design teams and construction managers prepare for the solicitation 9 to 10 months later; laboratory and medical suppliers learn of the building years before fit-out.

**What to tune.** Fewer false alarms: "Design" lines only (87%). Fewer misses: a longer window; 36 of the 64 misses are late, not absent.

**Who else sees it.** Everyone; the agenda is public. The registry notifies suppliers only once a solicitation exists.

**What carries over.** Any owner that publishes a yearly capital request by phase (state university systems, building authorities, public property companies): keep only the lines whose money is for the first phase.

**Limits.** One buyer. The join from request line to J-number is by institution and project name (228 of 279 lines matched: 191 by an automatic name score, 37 by hand); a reader of the agenda has to do the same. The Governor's budget adds projects that were never in the request (J-419 and J-420, both medical).

### 4. w4us-ga-usg-design-to-construction: Georgia, first design-team notice before the construction notice

**If this is spotted:** 7 of 10 projects get their construction solicitation within a year, typically six weeks after the design-team notice.

**Verdict: PROVEN** (card). Own reading: the count holds, but the signal is itself a solicitation on the same portal: a step inside the procurement with a short lead, not an early outside signal.

Hand read: 20 hits read, 20 the same project (same J-number and building; signal = design-team notice, tender = construction notice), 0 related, 0 wrong (`plans/audit/w4us-ga-usg-design-to-construction.csv`); 8 of the 20 came less than 30 days after the signal. (a) Tender list rows per year: 20 in 2014 (from June), then 5 to 17 a year; no thin early tail. (b) The signal has its own posting date, but it is defined as the first design-team notice of a project, so the days before it are empty by construction: "0 of 110 already in a notice" proves nothing and no random-day baseline was protected. What is measured is the order and the delay. No caveat file: the hits are the right purchases.

**Where public.** Georgia Procurement Registry, https://ssl.doas.state.ga.us/gpr/ , no login. **Rule.** If the registry posts a program manager or design professional solicitation for Board of Regents project J-xxx, expect a construction manager, design-build or bid solicitation quoting J-xxx within 365 days.

**Numbers (card).** 136 signals, 114 scoreable. Followed: 82 of 114 (72%; 95% interval 63% to 79%). Lead: median 44 days, middle half 29 to 72.5, 73% at 30 days or more. Construction solicitations caught: 94 of 144. After the cut date 2022-09-06: 29 of 34; before: 53 of 80. Knob: cautious (first notice is for a program manager) 43 of 45 (96%); balanced and wide (any first design-team notice) 82 of 114. Georgia; university buildings of all kinds (11 of the 20 hits read are science, laboratory or health buildings).

**Worked cases.** Saw 2024-05-22: "UNG J-425 PM Science, Technology, Engineering and Mathematics (STEM) Building". Predicted: a construction solicitation for J-425 before 2025-05-22. Happened 2024-07-01: "J-425-CM Construction Management - University of North Georgia's STEM Building". Lead 40 days. Signal: https://ssl.doas.state.ga.us/gpr/eventDetails?eSourceNumber=PE-47200-RFQ-2024-000000032&sourceSystemType=gpr20 . Tender: https://ssl.doas.state.ga.us/gpr/eventDetails?eSourceNumber=PE-40900-RFQC-2025-000000078&sourceSystemType=gpr20 . Bundle W4UP8274. Miss: 2014-05-07, "Renovation of Hightower Library" (J-241), no construction solicitation within 365 days (bundle W4UP8295).

**Supplier, tuning, others, carry-over, limits.** A construction manager or subcontractor prepares for the construction notice in the weeks after the design-team notice. Fewer false alarms: program-manager notices only (96%); fewer misses: none found. Every registered supplier sees it. Carries over wherever design and construction are bought separately under one project number. One buyer; short lead.

### 5. w4us-vdot-syip-newly-underway: Virginia plan line newly marked "Underway"

**If this is spotted:** about 3 of 10 are advertised within a year, typically 6 to 7 months later.

**Verdict: PARTIAL** (card). Passes hit rate and lead; fails "already in a notice" (9 of 74; limit 10%), "really ahead" (12% not ahead; limit 10%) and the check after the cut date (5 scoreable signals, 1 followed).

**Where public.** Six-Year Improvement Program, https://syip.virginiadot.org/Pages/allProjects.aspx , no login; old editions stay selectable and each line has a page per edition with a construction-phase field. Editions carry no date; each is dated by the first Internet Archive capture that lists it. **Rule.** If a new edition newly marks the construction phase of UPC X as "Underway" and gives it money in year 1, expect a Notice of Advertisement quoting UPC X within 365 days.

**Numbers (card).** Five editions (2024-06-26 to 2026-06-18), 283 signals, 49 scoreable. Followed: 15 of 49 (31%; 95% interval 20% to 45%); lead median 200 days; orders caught 23 of 615. Knob: cautious (also USD 1 million or more) 14 of 39; balanced 15 of 49; wide (every newly "Underway" line) 21 of 113. Highway construction, Virginia; medical: none.

**Worked case.** Saw 2025-04-26: "UPC 111739 Project #SMART22 - ROUTE 600/618 INTERSECTION IMPROVEMENTS", construction newly "Underway". Predicted: an advertisement before 2026-04-26. Happened 2026-03-10: Order No A07, "UPC: 118863,111739, Value: $11,463,000". Lead 318 days. Signal: https://syip.virginiadot.org/Pages/lineitemDetails.aspx?syp_scenario_id=309&line_item_id=1490644 . Tender: https://www.vdot.virginia.gov/media/vdotvirginiagov/doing-business/business-opportunities/highway-contractors/advertisements/0326FIRST_acc.pdf . Bundle W4UP7501.

**Supplier, tuning, others, carry-over, limits.** A fallback where no advertisement schedule exists. Fewer false alarms: USD 1 million or more; fewer misses: every newly "Underway" line. Public to everyone. Carries over as a warning: a phase field in a capital plan gives 30%, not 75%. Small sample.

### 6. w4us-vdot-syip-cn-underway: Virginia plan line marked "Underway", one edition

**If this is spotted:** about 3 of 10 within a year, typically 8 months later.

**Verdict: PARTIAL** (card). Passes hit rate and lead; fails "already in a notice" (31 of 158; limit 10%) and "really ahead" (19% not ahead); one edition, so nothing after a cut date.

**Where public / rule.** Same source as signal 5. If an edition marks the construction phase of UPC X as "Underway" and gives it money in year 1, expect a Notice of Advertisement quoting UPC X within 365 days.

**Numbers (card).** Edition FY26 FINAL (public 2025-07-26): 78 of 270 (29%; 95% interval 24% to 35%); lead median 244.5 days; orders caught 76 of 560. Knob: cautious (USD 1 million or more) 77 of 223; balanced 78 of 270; wide (every "Underway" line) 113 of 576. Own count by the phase field: "Underway" 113 of 576, "Complete" 38 of 1,784, a future fiscal year 12 of 675. Highway construction, Virginia; medical: none.

**Worked case.** Saw 2025-07-26: UPC 113535, "#SGR19VB - RT 17/50/522 MILLWOOD PIKE BRIDGE OVER I-81", "Underway". Predicted: an advertisement before 2026-07-26. Happened 2026-04-14: Order No A11, "UPC: 113535, 115717, 116867". Lead 262 days. Signal: https://syip.virginiadot.org/Pages/lineitemDetails.aspx?syp_scenario_id=310&line_item_id=1576196 . Tender: https://www.vdot.virginia.gov/media/vdotvirginiagov/doing-business/business-opportunities/highway-contractors/advertisements/0426FIRST_acc.pdf (page 15). Bundle W4UP7006.

**Supplier, tuning, others, carry-over, limits.** As signal 5. "Underway" marks a pool in or near the advertisement stage, not a date: one line in five of the pool is advertised each year.

### 7. w4us-ga-usg-equipment-line-instrument: Georgia, Equipment line, then the institution's own instrument request

**If this is spotted:** about 1 of 2 such institutions post a competitive instrument request within two years, but just as often in the two years before. A hint to call the institution, not a timer.

**Verdict: PARTIAL** (card): 16 scoreable lines, 30 needed; the lift is not secured.

**Where public.** The same agenda appendix, category "Equipment". Tender side: all 9,670 registry events of the 26 institutions since 2014 (4,845 competitive, 3,941 sole-source notices); instrument purchases found by a fixed word list in the title: 108 competitive, 201 sole-source. **Rule.** If the request has an Equipment line for a science, laboratory or health building of institution Y, expect a competitive request for a scientific or medical instrument from institution Y within 730 days.

**Numbers (card).** Organisation-level join; nothing in the tender names the building, so no case is in pairs.csv. Followed: 9 of 16 (56%; 95% interval 33% to 77%). Same institutions on random days: 31% (lift 1.76; interval 0.78 to 3.98); in the 730 days before: 56%; matched organisations: 19%. Lead: median 420 days. Knob: cautious (USD 2 million or more of equipment money) 6 of 12; balanced 9 of 16; wide (every Equipment line) 18 of 47. Medical and health: 2 scoreable lines (1 hit, 1 miss); science and laboratory: 8 of 14. Georgia only. Of the 320 instrument purchases whose registry page we opened, 0 name the building of a request line.

**Worked case.** Saw 2019-09-10: Equipment line "Georgia College and State University - Integrated Science Complex", USD 2.1 million. Predicted: an instrument request from the institution before 2021-09-09. Happened 2021-08-10: "Furnish, Deliver & Install Agilent 5977B Series Gas Chromatograph/Mass Selective Detector". Lead 700 days. Signal: https://pxl-usgedu.terminalfour.net/prod01/channel_4/media/usg/regents/board-meetings/agenda_2019_09.pdf (page 27). Tender: https://ssl.doas.state.ga.us/gpr/eventDetails?eSourceNumber=53600-eRFQ-000000054-2022&sourceSystemType=jag . Bundle W4UP8604.

**Supplier, tuning, others, carry-over, limits.** An instrument supplier calls the institution when the line appears. Fewer false alarms: lines of USD 2 million or more; fewer misses: count sole-source notices too (not scored). Every registered supplier sees the request when posted. Many university systems have such a line; it names the building and the year, not the instruments. Limits: many instruments are bought sole source or through state contracts, and the opening of the building, not the request, is likely what times the purchase (not measured).

### 8. w4us-nyc-dashboard-phase and w4us-nyc-dashboard-phase-730d: New York City, project in the Design phase

**If this is spotted:** about 1 of 20 projects in Design has a notice quoting its ID within a year, about 1 of 8 within two years. Not usable as a timer.

**Verdict: PARTIAL** (both cards); both fail the hit-rate check. 365 days: 19 of 445 (4.3%; interval 2.8% to 6.6%; the lower end must reach 10%); 83 of 169 project IDs already in a notice; 47% not ahead; lead median 149 days. 730 days, one edition: 27 of 231 (12%; interval 8.2% to 16%); lead median 485 days; 20 of the 27 hits fall in the second year.

**Where public.** NYC Open Data, "Capital Projects Dashboard - Citywide Budget and Schedule", https://data.cityofnewyork.us/d/fb86-vt7u (open API; three reporting periods a year, dated from Internet Archive copies of the metadata). Tender side: City Record Online, https://data.cityofnewyork.us/d/dg92-zbpx . **Rule.** If the dashboard shows a Department of Design and Construction project in Design, expect a City Record solicitation quoting the same project ID within 365 (or 730) days.

**Numbers.** Knob, 365 days: cautious (forecast phase end within 180 days) 18 of 251; balanced 19 of 445; wide (adding Construction Procurement) 20 of 627. 730 days: 23 of 146, 27 of 231, 28 of 325. By sponsor (own count): Homeless Services 5 of 20, Cultural Affairs 3 of 26, Transportation 6 of 214; health agencies 0 of 6: no medical subset.

**Worked case.** Saw 2024-09-18: "HH112BVFA, Brownsville Women's Center: 357 Saratoga Fire Alarm", phase Design. Predicted: a notice quoting HH112BVFA before 2025-09-18. Happened 2025-02-14: City Record notice 20250210024. Lead 149 days. Signal: https://web.archive.org/web/20241009122947/https://data.cityofnewyork.us/api/views/fb86-vt7u/rows.csv?accessType=DOWNLOAD . Tender: https://a856-cityrecord.nyc.gov/RequestDetail/20250210024 . Bundle W4UP9601.

**Supplier, tuning, others, carry-over, limits.** Nothing to act on within a year. Public to everyone. A phase label on a city dashboard is too coarse; a planned advertisement month is what times a tender. Two dated periods with closed windows; contracts bid from pre-qualified lists may not print the ID (share not measured).

### Dead signals

**9. w4us-vdot-syip-upc (DEAD).** Virginia six-year plan line with money in year 1; expect an advertisement quoting its UPC within 365 days.
Killed by: 200 of 3,001 followed (6.7%), and 1,579 of 2,114 project numbers were already in a notice on or before the edition (73% not ahead).
Lesson: a project sits in the plan a median 1,210 days before its advertisement. "First listed in this edition" is weaker still: 12 of 497 and 14 of 248.

**10. w4us-ga-usg-capital-request-later-phase (DEAD).** The same Georgia request, Construction and Equipment lines.
Killed by: 16 of 117 followed (14%), and 106 of 115 project numbers were already in a notice before the request (86% not ahead; lead 18.5 days).
Lesson: later-phase money means the design team and construction manager were already solicited; Equipment lines 2 of 54.

### Agrees / differs with wave 3 (hackathon/signals/proof/w3-us-patient-zero.md)

- **Georgia capital request: agrees.** Wave 3: PROVEN, 79 of 124, lead 311 days. Here: PROVEN, 81 of 145 first-money lines, lead 304 days; same join by name to the J-number. New here: see signal 3.
- **Road letting schedules: extends.** Wave 3: Texas letting schedule PARTIAL (434 of 465 let, but one archived copy, measured lead 6 days). Here: two states with archived editions and a five-month lead, both PROVEN.
- **New York City: agrees on the join, differs on timing.** Wave 3: PROVEN on the older milestone data, 122 of 725 flagged project IDs, median 579 days. Here, on the successor dataset: 19 of 445 within 365 days, 27 of 231 within 730 days. Read together: the ID reaches the notice, but mostly in the second year.
- **Plan alone: agrees.** Wave 3's four federal forecasts are DEAD because they match earlier tenders as often as later ones; our Virginia plan line is DEAD for the same reason.
- **Design before construction: same direction.** Wave 3 (federal Veterans Affairs): 212 of 571 (37%), 876 days. Here (Georgia): 82 of 114 (72%), 44 days.

### Files

- pairs.csv: 196 strict pairs (signal public before the tender, same purchase, both URLs answered 200). 26 Georgia capital-request pairs are left out because wave 3 already has them (same request date and tender URL); 47 others share the tender with a wave-3 pair but start from a different signal document.
- Evidence: 342 bundles in 10 folders under /bulk3/runs/prompthack-viran/evidence/w4us-*, all valid (each folder checked on its own).
- Hand-read tables: `plans/audit/<signal_id>.csv`. Open predictions: `plans/open_predictions.csv` (158 rows: Georgia 9, North Carolina 57, Virginia 92).
- Cards replaced by a later run are in the work folder (`plans/card_*.md`), not in lab/cards. No signal file was withdrawn; no caveat file was written.

## D. School construction authority steps and bond approvals

(Sub-lane report, kept current by the sub-lane; work folder `/bulk2/runs/prompthack-viran/work/w4-us-permissions/bonds/`.)

## Bond money and school construction authority approvals before the tender (USA), sub-lane "bonds"

Final text, 28 Nov 2026. Thirteen rules scored two-ended in three states. Seven cards are PROVEN and held in the hand audit (all Massachusetts: six school authority votes at 62% to 93%, town debt votes at 46%). Two are "card PROVEN, shown as PARTIAL" (Connecticut major construction; the Delaware tuned variant, whose word filter and window were chosen after the first count). Four are PARTIAL. Dead: debt approvals that need bids in hand, tender-first kinds, cost-table lines. Numbers are from the bench cards; "own count" = counted by the scripts here.

| Signal id | Card verdict | Signals scored | Followed | Same buyers, random days | Median lead | Bundles hit / miss / open |
|---|---|---|---|---|---|---|
| w4us-msba-fs-invite-design-team | PROVEN | 143 of 166 | 133 (93%) | 3.5% | 70 days | 149 / 10 / 7 |
| w4us-msba-eligibility-design-team | PROVEN | 168 of 206 | 141 (84%) | 7.4% | 441 days | 81 / 13 / 9 |
| w4us-msba-scope-budget-construction | PROVEN | 130 of 157 | 97 (75%) | 4.5% | 293 days | 51 / 17 / 10 |
| w4us-msba-preferred-schematic-construction | PROVEN | 125 of 162 | 90 (72%) | 5.3% | 469 days | 50 / 18 / 13 |
| w4us-msba-repair-funding-construction | PROVEN | 285 of 339 | 179 (63%) | 2.6% | 119 days | 65 / 36 / 11 |
| w4us-msba-repair-invite-construction | PROVEN | 311 of 406 | 192 (62%); 58% strict (own count) | 15% | 430.5 days | 55 / 27 / 19 |
| w4us-ma-debt-exclusion-construction | PROVEN | 433 of 524 | 197 (46%) | 9.1% | 231 days | 84 / 35 / 6 |
| w4us-ct-priority-list-major-construction | card PROVEN, shown as PARTIAL | 48 of 54 | 28 (58%) | 28% | 340.5 days | 29 / 20 / 5 |
| w4us-ct-priority-list-construction | PARTIAL | 63 of 69 | 33 (52%) | 29% | 321 days | 34 / 30 / 5 |
| w4us-ct-priority-list-fitout | PARTIAL | 44 of 69 | 15 (34%) | not computable; matched buyers 1.4% | 702 days | none built |
| w4us-ct-bond-commission-project-solicitation | PARTIAL | 20 of 25 | 5 (25%) | 9.8% | 119 days (n=5) | 8 / 15 / 2 |
| w4us-de-bond-bill-school-renovation-bid | card PROVEN, shown as PARTIAL | 36 of 45 | 19 (53%) | 6.3% (17% with the thin years cut) | 606 days | 19 / 17 / 9 |
| w4us-de-bond-bill-school-bid | PARTIAL | 36 of 45 | 12 (33%) | 18% | 235.5 days (n=12) | 13 / 24 / 8 |

Four more cards (three controls, one dead rule) and one dead rule without a card are under "Dead signals", with their bundle counts. No signal file was abandoned and no card is withdrawn. One hand sample has bundles but no card (w4us-ct-bond-commission-health-handsample, 7 / 5 / 2). Open predictions on file: 98.

**Massachusetts sources (said once).** Signal: Massachusetts School Building Authority, board meeting pages with vote tables (https://www.massschoolbuildings.org/events-meetings/board-meetings/; open pages, no login; licence not seen): 92 meetings, 27 Jul 2011 to 28 Oct 2026, 2,951 vote rows. The day is the meeting day or the authority's press release; dates without a release are scored 14 days late. Tender list: the Central Register, the weekly state gazette of designer requests and construction bids, as PDF at the State Library (https://archives.lib.state.ma.us; open, licence not seen): 569 issues, 6 Jan 2016 to 25 Nov 2026, 67,640 notices. Join: same town or district, and the notice names the school.

### 1. w4us-msba-fs-invite-design-team

- **If this is spotted:** a project-manager or designer request for the named school follows in about 9 of 10 cases, half of them within 70 days.
- **Verdict:** PROVEN. Hand read: 20 hits read, 20 the same purchase, 0 related, 0 wrong. (a) The tender list is full in every year 2016 to 2026. (b) A dated board vote, not a first sighting.
- **Where public:** board meeting page, table "Invitation to Feasibility Study"; same-day press release for 149 of 181 votes.
- **Rule:** if the board invites a named school into feasibility study, expect a Central Register designer-services notice (owner's project manager or designer) from the same town or district naming that school within 365 days.
- **Numbers:** 166 issued, 143 scored, 133 followed (93%); random days 3.5%, same time just before 4.0%; lift 24.2; median lead 70 days (middle half 49 to 112).
- **Knob (days waited; the scored count changes with the window, see the card):** 182: 82%. 365: 93%. 547: 93%.
- **Breakdown:** school design services; Massachusetts; not medical. One vote announces two purchases: project-manager request (median 63 days), designer request (median 181.5 days).
- **Worked case:** saw 28 Feb 2024, Barry Elementary School, Chicopee, invited (https://www.massschoolbuildings.org/events-meetings/board-meetings/2-28-2024/). Predicted a request by 27 Feb 2025. Happened 1 May 2024, 63 days later (https://archives.lib.state.ma.us/server/api/core/bitstreams/0f58e5da-8f5d-4cde-864e-b57de42b1b8f/content#page=8). Bundle W4UB0045.
- **Supplier:** project-management and architecture firms start on the district on the day of the vote.
- **Tune:** fewer false alarms: none needed (10 of 143 did not follow). Fewer misses: add the names under which regional districts and building committees advertise.
- **Who else sees it:** public page, local press within days. Paid lead databases are behind logins and were not opened.
- **Carries over:** any programme where a central funder names the school before the local body may buy (UK School Rebuilding Programme, other US state school authorities, Nordic municipal investment decisions); measured only for Connecticut and Delaware.
- **Limits:** exact buyer-name join; 7 of 166 dates are estimates. Bundles come from the own count, the rate from the card (149 hit bundles, 133 card hits).

### 2. w4us-msba-eligibility-design-team

- **If this is spotted:** the same design-team requests come in about 5 of 6 cases, typically 12 to 18 months later.
- **Verdict:** PROVEN. Hand read: 20 hits read, 20 the same purchase, 0 related, 0 wrong. (a) Tender list full every year. (b) A dated board vote (34 of 206 dates are estimates).
- **Where public:** as signal 1, table "Invitation to Eligibility Period".
- **Rule:** if the board invites a named school into the eligibility period, expect the project-manager or designer request for that school within 730 days.
- **Numbers:** 206 issued, 168 scored, 141 followed (84%); random days 7.4%, just before 12%; lift 10.95; median lead 441 days (350 to 539).
- **Knob (days waited):** 365: 25%. 730: 84%. 1,095: 86%.
- **Breakdown:** school design services; Massachusetts; not medical.
- **Worked case:** saw 13 Dec 2023, Burncoat Senior High School, Worcester, invited (https://www.massschoolbuildings.org/events-meetings/board-meetings/12-13-2023/). Predicted a request by 12 Dec 2025. Happened 24 Sep 2025, 651 days later (https://archives.lib.state.ma.us/server/api/core/bitstreams/ce6e1100-e697-4402-a08f-93caf64ddbe9/content#page=8). Bundle W4UB0158.
- **Supplier:** the earliest public date in the chain; signal 1 then sharpens it to weeks. **Tune:** fewer false alarms: wait for signal 1. Fewer misses: 1,095 days adds two points only.
- **Who else, carries over, limits:** as signal 1.

### 3. w4us-msba-scope-budget-construction

- **If this is spotted:** the trade prequalification or main bid for the named school follows in 3 of 4 cases, typically 7 to 12 months later.
- **Verdict:** PROVEN. Hand read: 20 hits read, 18 the same purchase, 2 related (a demolition contract; a purchase of modular classrooms), 0 wrong. (a) Tender list full every year. (b) A dated board vote.
- **Where public:** as signal 1, table "Project Scope and Budget"; the vote text carries the approved budget.
- **Rule:** if the board approves the scope and budget of a named school, expect a general-contracts notice from the same town naming the school within 730 days that is a prequalification request, a trade or general contractor notice, or a bid estimated at USD 1 million or more.
- **Numbers:** 157 issued, 130 scored, 97 followed (75%); random days 4.5%, just before 6.8%; lift 15.25; median lead 293 days (203 to 350).
- **Knob (days waited):** 365: 56%. 730: 75%. 1,095: 75%.
- **Breakdown:** school construction; Massachusetts; not medical. Own count: high schools 33 of 36, elementary 40 of 58. First notice by kind (104 votes): prequalification 56 after, 0 before; small bids 11 after, 11 before.
- **Worked case:** saw 15 Nov 2016 (press release; meeting 9 Nov), Cabot Elementary School, Newton (https://www.massschoolbuildings.org/events-meetings/board-meetings/11-9-16/). Predicted by 15 Nov 2018. Happened 12 Jul 2017, 239 days later, trade contractor prequalification (https://archives.lib.state.ma.us/server/api/core/bitstreams/54c140c9-3a40-4abd-88d6-2934fcba3763/content#page=25). Bundle W4UB0573.
- **Supplier:** trade contractors and their suppliers get 7 to 12 months of notice with the budget known.
- **Tune:** fewer false alarms: keep only the three kinds of notice (with any construction notice, 35 of 104 votes already had one before). Fewer misses: none gained after 730 days.
- **Who else, carries over:** as signal 1. **Limits:** small enabling jobs of the same project can count as the hit.

### 4. w4us-msba-preferred-schematic-construction

- **If this is spotted:** the same construction notices follow in 7 of 10 cases, about 15 months later; one step earlier than signal 3.
- **Verdict:** PROVEN. Hand read: 20 hits read, 19 the same purchase, 1 related (a lease of modular classrooms), 0 wrong. (a) Tender list full every year. (b) A dated board vote.
- **Where public:** as signal 1, table "Preferred Schematic". **Rule:** if the board approves the preferred schematic of a named school, expect the notices of rule 3 within 900 days.
- **Numbers:** 162 issued, 125 scored, 90 followed (72%); random days 5.3%, just before 3.4%; lift 12.78; median lead 469 days (358.5 to 553).
- **Knob (days waited):** 450: 32%. 900: 72%. 1,350: 74%.
- **Breakdown:** school construction; Massachusetts; not medical. Own count by kind: prequalification 46 after, 0 before; construction-manager request 18 after, 8 before.
- **Worked case:** saw 22 Jun 2022, Wakefield Memorial High School (https://www.massschoolbuildings.org/events-meetings/board-meetings/6-22-2022/). Predicted by 8 Dec 2024. Happened 6 Dec 2023, 532 days later, request for qualifications for trade contractors (https://archives.lib.state.ma.us/server/api/core/bitstreams/a0b58bf8-2564-4908-9539-ec3ddbd0d67f/content#page=41). Bundle W4UB0296.
- **Supplier:** the first date at which size and kind of the building are fixed. **Tune:** fewer false alarms: wait for signal 3. Fewer misses: 1,350 days adds two points.
- **Who else, carries over, limits:** as signals 1 and 3.

### 5. w4us-msba-repair-funding-construction

- **If this is spotted:** a roof, boiler or window bid for the named school follows in about 6 of 10 cases, typically 2 to 6 months later.
- **Verdict:** PROVEN. Hand read: 20 hits read, 19 the same purchase, 0 related, 1 wrong (a kitchen programme at 11 schools that lists the school; removed). (a) Tender list full every year. (b) A dated board vote. Own count on all hits: 176 of 180 first matching bids name a repair kind of the programme.
- **Where public:** as signal 1, accelerated repair tables (funding approval).
- **Rule:** if the board approves repair funding for a named school, expect a bid notice from the same town naming the school and the kind of work (roof, boiler or heating, windows or doors) within 365 days.
- **Numbers:** 339 issued, 285 scored, 179 followed (63%); random days 2.6%, just before 3.9%; lift 22.44; median lead 119 days (70 to 188.5).
- **Knob (days waited):** 182: 45%. 365: 63%. 547: 64%.
- **Breakdown:** school repairs; Massachusetts; not medical.
- **Worked case:** saw 16 Feb 2017 (meeting 15 Feb), Halifax Elementary School (https://www.massschoolbuildings.org/events-meetings/board-meetings/2-15-17/). Predicted by 16 Feb 2018. Happened 6 Dec 2017, 293 days later, repair and replacement of doors, windows and siding (https://archives.lib.state.ma.us/server/api/core/bitstreams/9eaf893c-eb2d-415c-a5a7-680a923781a9/content#page=18). Bundle W4UB0653.
- **Supplier:** roofing, boiler and window contractors know the school and the kind of work months ahead.
- **Tune:** fewer false alarms: require the kind of work in the notice (done). Fewer misses: nothing gained after 365 days.
- **Who else, carries over:** as signal 1. **Limits:** low coverage by design; most roof and boiler bids are paid locally without the programme.

### 6. w4us-msba-repair-invite-construction

- **If this is spotted:** the repair bid follows within two years in 62% of cases on the card, 58% when the 10 hits that rest only on a bid before the funding vote are taken out; about 14 months ahead.
- **Verdict:** PROVEN. Hand read: 20 hits read, 16 the same purchase, 4 related (2 bids of an earlier invitation of the same school, 2 small other jobs before the funding vote), 0 wrong. (a) Tender list full every year. (b) A dated board vote; a school can be invited in two rounds. Own count on all hits: 20 of 192 have their first matching bid before the funding vote of that round, 10 of them with no later bid in the window: 182 of 315 (58%).
- **Where public:** as signal 1, accelerated repair tables (invitation). **Rule:** if the board invites a named school into the repair programme, expect the bid notice of rule 5 within 730 days.
- **Numbers:** 406 issued, 311 scored, 192 followed (62%); random days 15%, just before 17%; lift 4.19; median lead 430.5 days (307.5 to 517).
- **Knob (days waited):** 365: 18%. 730: 62%. 1,095: 67%.
- **Breakdown:** school repairs; Massachusetts; not medical. 37 of the 192 hits are for schools invited in an earlier round as well.
- **Worked case:** saw 26 May 2016, Balliet Middle School, Springfield, invited (https://www.massschoolbuildings.org/events-meetings/board-meetings/5-25-16/). Predicted by 26 May 2018. Happened 11 Oct 2017, 503 days later, window and door replacements (https://archives.lib.state.ma.us/server/api/core/bitstreams/2f36e076-408a-41ca-914b-62c13db247dc/content#page=34). Bundle W4UB0759.
- **Supplier:** an early list of schools and kinds of work for the year after next. **Tune:** fewer false alarms: count only bids after the funding vote (the 58% reading). Fewer misses: 1,095 days adds five points.
- **Who else, carries over:** as signal 1. **Limits:** the same buildings get other small jobs all the time (random days 15%); the lift was not re-computed for the strict count.

### 7. w4us-ma-debt-exclusion-construction

- **If this is spotted:** after a won town vote the main construction notice for that building follows within two years in a little under half the cases, typically 5 to 13 months later.
- **Verdict:** PROVEN. Hand read: 20 hits read, 19 the same purchase, 0 related, 1 wrong (a vote for the town share of a regional technical school matched a library renovation at the town high school; removed). (a) Tender list full every year. (b) A dated town vote.
- **Where public:** Massachusetts Division of Local Services, register of debt exclusion votes with day and ballot text (https://dlsgateway.dor.state.ma.us/reports/rdPage.aspx?rdReport=Votes.Prop2_5.DebtExclusionVotes; open report, licence not seen). Since 6 Jan 2016: 597 votes name a building of one of 13 kinds; 524 won, 73 lost.
- **Rule:** if a town's voters approve debt for a named building, expect a main construction notice from the same town (prequalification, trade or general contractor notice, or bid of USD 1 million or more) whose project line names that building or that kind of building within 730 days.
- **Numbers:** 524 issued, 433 scored, 197 followed (46%); random days 9.1%, just before 16%, matched buyers 5.4%; lift 4.95; median lead 231 days from the late date (146 to 384).
- **Knob (days waited):** 365: 34%. 730: 46%. 1,095: 50%.
- **Breakdown:** public buildings; Massachusetts; not medical. Own count, won votes: elementary school 42 of 64; police station 15 of 28; fire station 22 of 51; high school 21 of 66; public works facility 9 of 32.
- **Worked case:** saw 6 Nov 2018, Shrewsbury approves bonds for a new elementary school at 214 Lake St. (register row, URL above). Predicted by 5 Nov 2020. Happened 14 Aug 2019, 281 days later, new 142,113 square foot elementary school (https://archives.lib.state.ma.us/server/api/core/bitstreams/04eaffa5-11be-4cd2-8066-39dceabfd36b/content#page=43). Bundle W4UB0912. Second case (public safety building, 645 days): bundle W4UB0909.
- **Supplier:** contractors get a dated list of funded buildings by town, wider than schools. **Tune:** fewer false alarms: drop high school votes (many fund the study only). Fewer misses: 1,095 days adds four points.
- **Who else sees it:** local papers report every ballot question. **Carries over:** any place where voters or a council approve borrowing for one named building before it is bid (US bond referendums, Nordic council decisions); not measured.
- **Limits:** the register row appears after election night, so all dates are scored 30 days late. Most votes join on the kind of building, not a name.

### 8. w4us-ct-priority-list-major-construction

- **If this is spotted (card PROVEN, shown as PARTIAL):** for a listed school project of USD 5 million or more a construction bid naming the school follows on the state portal within 18 months in 28 of 48 cases, typically 5 to 14 months after the list; that this beats random days is not proven.
- **Verdict:** card PROVEN, shown as PARTIAL (caveat file in hackathon/wave4/caveats/). Hand read: 20 hits read, 18 the same purchase, 2 related (a fire alarm panel at the listed school; stage three of five of a job already being bid), 0 wrong. (a) The bid board is thin at the start: 34 rows from September 2020 to January 2021, then 160 to 260 a month from April 2021. Cut at 1 April 2021 the rule scores PARTIAL: 54% (19 of 35), random days 22%, lift 2.32 (1.17 to 4.59). (b) A dated yearly list of new applications. The USD 5 million cut was also set after the first card.
- **Where public:** Connecticut Department of Administrative Services, School Building Project Priority List, one PDF each December (https://portal.ct.gov/das/grants/priority-list ; open, licence not seen): six lists, 2021 to 2026, 69 rows with district, school, type, cost. Tender list: the CTsource public bid board (https://portal.ct.gov/das/ctsource/bidboard ; open search): 16,027 solicitations, 16 Sep 2020 to 26 Nov 2026.
- **Rule:** if a school project of USD 5 million or more is on the priority list, expect a construction invitation to bid naming that school from the town or district on CTsource within 547 days.
- **Numbers:** 54 issued, 48 scored, 28 followed (58%); random days 28%, just before 14%, matched buyers 1.2%; lift 2.06 (1.24 to 3.42); median lead 340.5 days (148 to 436).
- **Knob (days waited):** 365: 31% (15 of 48). 547: 58% (28 of 48). 730: 55% (24 of 44).
- **Breakdown:** school construction; Connecticut; not medical. Own count, all 63 rows: new schools 12 of 20, renovations 21 of 39. Hartford 0 of 9: its construction bids came 1,211 to 1,325 days after the list.
- **Worked case:** saw the list of 15 Dec 2021 (file stamp 16 Dec, used as the day), Farmington High School, new, USD 131.7 million (https://portal.ct.gov/-/media/DAS/Office-of-Grants-Administration/Task-191---School-Construction-Property-List-Projects/2021-12-15-School-Construction-Priority-List---Governor.pdf). Predicted a construction bid by 15 Jun 2023. Happened 26 Apr 2022, 131 days later, "Site Enabling Work - Farmington High School" (https://webprocure.proactiscloud.com/wp-web-public/en/#/bidboard/bid/100830?customerid=51). Bundle W4UB1089. Second case (new elementary school, Norwalk, 427 days): bundle W4UB1077.
- **Supplier:** take the December list as the yearly pipeline; expect trade bids in 5 to 14 months.
- **Tune:** fewer false alarms: none found (dropping schools already being built gives 27 of 54, own count). Fewer misses: a longer window for city-run programmes.
- **Who else sees it:** a public PDF, in local news each December; lead services not checked. **Carries over:** as signal 1.
- **Limits:** 48 rows; two of six list dates are estimates; a bid that names the school only in an attachment is missed.

### 9. w4us-ct-priority-list-construction

- **If this is spotted:** for any listed school a construction bid naming it follows within 18 months in about half the cases, but the same towns show such a bid in 29% of random 18-month windows.
- **Verdict:** PARTIAL (one check fails: lift over random days 1.80, interval 1.15 to 2.81; the lower end must be above 1.2).
- **Where public, rule:** as signal 8, all 69 rows, no cost cut.
- **Numbers:** 69 issued, 63 scored, 33 followed (52%); random days 29%, just before 21%, matched buyers 2.2%; median lead 321 days (115 to 443).
- **Knob (days waited):** 365: 29% (18 of 63). 547: 52% (33 of 63). 730: 53% (29 of 55).
- **Breakdown:** school construction; Connecticut; not medical. Own count: USD 5 million or more 28 of 50; under USD 5 million 5 of 13, with no order (4 before against 3 after, of 9).
- **Worked cases:** the two of signal 8 (here bundles W4UB1005 and W4UB0991). Hand read of the 34 hit bundles: 30 the listed project, 1 not, 3 small packages at the same school.
- **Supplier, who else, carries over:** as signal 8. **Tune:** fewer false alarms: the cost cut of signal 8. **Limits:** a school project is bid in packages over two to three years, hence the high random-days rate.

### 10. w4us-ct-priority-list-fitout

- **If this is spotted:** a furniture, equipment or technology bid naming the school follows in a third of cases, about two years after the list.
- **Verdict:** PARTIAL (no random-days rate can be computed: the window is half the length of the tender list).
- **Where public:** as signal 8. **Rule:** if a school is on the priority list, expect a furniture, equipment or technology solicitation naming it within 1,095 days.
- **Numbers:** 69 issued, 44 scored, 15 followed (34%); matched buyers 1.4%, lift over matched buyers 14.09 (2.13 to 93.21); median lead 702 days (598 to 850).
- **Knob (days waited):** 730: 16% (9 of 55). 1,095: 34% (15 of 44). 1,280: 41% (18 of 44).
- **Breakdown:** school furniture, equipment, technology; Connecticut; not medical. **One case (no bundle built):** Farmington High School, list of 15 Dec 2021; furniture and technology bids on 16 and 30 Nov 2023, 700 and 714 days later.
- **Supplier:** a two-year horizon by school. **Tune:** fewer misses: wait 1,280 days. **Who else, carries over:** as signal 8. **Limits:** 15 hits; the tender list is too short for the standard baseline.

### 11. w4us-ct-bond-commission-project-solicitation

- **If this is spotted:** one in four got a solicitation under the same project number within a year, median 119 days later; too few rows to say it beats random days.
- **Verdict:** PARTIAL (20 rows scored, 30 needed; lift 2.24, interval 0.57 to 8.88).
- **Where public:** Connecticut State Bond Commission agendas, one PDF per meeting (https://portal.ct.gov/OPM/Bud-Capital-Budget/Archive/SBC_Archived_Agenda_Homepage ; open, licence not seen): 21 agendas, 29 Sep 2020 to 29 May 2026, 900 items; 37 project-meetings print a state project number. Tender list: the 209 solicitations of the state construction office on CTsource.
- **Rule:** if the commission allocates funds to a numbered state building project and the item does not say bids were received, expect a solicitation carrying that number from the state construction office within 365 days.
- **Numbers:** 25 issued, 20 scored, 5 followed (25%); random days 9.8%, just before 21%; median lead 119 days (109 to 137).
- **Knob (days waited):** 182: 27% (6 of 22). 365: 25% (5 of 20). 547: 26% (5 of 19).
- **Breakdown:** state buildings; Connecticut; partly medical. Own count: items for mental health, medical examiner, children's hospital or a state laboratory 3 of 9 followed (0 of 9 before). Hand sample of 20 works at state health facilities (no card): 8 advertised after the vote (median 89 days), 3 before, 5 no notice, 3 open, 1 not joinable.
- **Worked case:** saw 31 Mar 2022, item 1, planning and design study for a new Whiting Forensic Hospital, project BI-MH-146 (https://portal.ct.gov/opm/-/media/opm/bud-capital-budget/agendas/cy-2022/agenda_mar31_2022-revised.pdf?rev=19a5176841c146daa53f07776f135e5c&hash=61D0992C7FDB512F7057C83832AAC531). Predicted a solicitation with that number by 31 Mar 2023. Happened 18 Jul 2022, 109 days later, request for qualifications BI-MH-146-ARC (https://webprocure.proactiscloud.com/wp-web-public/en/#/bidboard/bid/102902?customerid=51). Bundle W4UB1138. Second case (a state laboratory, 139 days): bundle W4UB1160.
- **Supplier:** read each agenda on the day; an item that funds design or works and does not say "bids received" is worth a call to the agency.
- **Tune:** fewer false alarms: drop items that say bids were received (done). Fewer misses: none found (15 of 25 got no solicitation under their number).
- **Who else sees it:** the state press on the day; lead services not checked. **Carries over:** any body that releases money per named project; not measured. **Limits:** 20 rows; about one more year of meetings is needed to reach 30.

### 12. w4us-de-bond-bill-school-renovation-bid

- **If this is spotted (card PROVEN, shown as PARTIAL; the tuned rule was chosen after the first count):** about half of the schools newly named in the yearly bond act get a renovation or construction bid from their district within two years (19 of 36), typically 18 to 22 months after the act; that this beats random days is not proven.
- **Verdict:** card PROVEN, shown as PARTIAL (caveat file in hackathon/wave4/caveats/). Two reasons: the word filter and the 730-day window were chosen after the first count (signal 13), and the tender list is thin before 2021 (35 rows in 2017 to 2020, then 87 to 147 a year). Cut at 1 January 2021 the rule scores PARTIAL: 54% (14 of 26), random days 17%, lift 2.90 (1.18 to 7.16). Hand read: 19 hits read (all), 17 the same purchase, 2 related (later bid packs of jobs first bid 11 and 45 days before the act), 0 wrong. (b) A dated yearly act with a first-naming rule.
- **Where public:** Delaware Bond and Capital Improvements Act, capital project schedule, free PDF on the General Assembly site (legis.delaware.gov; licence not seen): seven acts, fiscal years 2020 to 2026, 128 school lines, 45 first namings. Tender list: the state bid portal (mmp.delaware.gov, open): 703 rows of the 19 districts, 17 Oct 2017 to 12 Nov 2026.
- **Rule:** if a Delaware school is named for the first time in the school lines of the act, expect a bid from that district naming the school and a renovation or construction word within 730 days.
- **Numbers:** 45 issued, 36 scored, 19 followed (53%); random days 6.3%, just before 14%; lift 7.06 (2.18 to 22.84); median lead 606 days (521.5 to 647).
- **Knob (days waited):** 547: 19% (7 of 36). 730: 53% (19 of 36). 912: 55% (11 of 20).
- **Breakdown:** school construction; Delaware; not medical. Own count: Red Clay 9 of 10, Christina 5 of 5, Colonial 0 of 4, the other twelve districts 5 of 17. Eight of the 19 hits are one programme. The 17 misses: 3 late, 3 with a bid lacking the chosen words, 11 with no bid naming the school.
- **Worked cases:** (1) saw 1 Jul 2024, act for fiscal year 2025, line "Red Clay, Heritage ES Renovations", USD 3,418,310 (https://legis.delaware.gov/json/BillDetail/GetPdfDocument?fileAttachmentId=644284). Predicted a bid by 1 Jul 2026. Happened 22 Dec 2025, 539 days later, "Heritage Elementary Renovations" (https://mmp.delaware.gov/Contracts/Details/7551). Bundle W4UB1264. (2) A miss: same act, a school of the Colonial district; its renovation bid came 794 days after the act (https://mmp.delaware.gov/Bids/Details/9306). Bundle W4UB1270.
- **Supplier:** in July read the school lines of the new act; expect the renovation bid 18 to 22 months later, not in the same year.
- **Tune:** fewer false alarms: keep the kind-of-work words. Fewer misses: add roof and abatement words (3 misses) and wait 912 days (3 late bids).
- **Who else sees it:** a public law and an open portal; lead services not checked. **Carries over:** as signal 1. **Limits:** 36 rows; the advertising day of an awarded contract is the server stamp of its first bid document. The 9 schools first named in the act of 1 July 2025 are the clean forward test (windows close 1 July 2027).

### 13. w4us-de-bond-bill-school-bid

- **If this is spotted:** any bid of the district naming the school follows within 18 months in a third of cases; not better than the same time just before (36%).
- **Verdict:** PARTIAL (lift 1.84, interval 0.81 to 4.15). The rule as first written; signal 12 is its tuned variant.
- **Where public:** as signal 12. **Rule:** if a school is named for the first time in the act, expect a bid from that district naming the school within 547 days.
- **Numbers:** 45 issued, 36 scored, 12 followed (33%); random days 18%, just before 36%; median lead 235.5 days (197.5 to 318.5).
- **Knob (days waited):** 365: 20% (9 of 45). 547: 33% (12 of 36). 730: 61% (22 of 36).
- **Breakdown:** school works of any kind; Delaware; not medical.
- **Worked case:** saw 1 Jul 2024, line "Polytech, Polytech HS Roof Replacement", USD 2,499,224 (same act PDF as in signal 12). Predicted by 30 Dec 2025. Happened 20 Mar 2025, 262 days later (https://mmp.delaware.gov/Contracts/Details/7053). Bundle W4UB1229.
- **Supplier, who else, carries over:** as signal 12. **Tune:** fewer false alarms: the filter of signal 12. **Limits:** a school name alone also catches small unrelated jobs (pavement, cabling), before and after the act alike.

### Checks (re-scores with the tender list cut; not signals of their own)

- w4us-ct-priority-list-major-construction-cut202104 (list from 1 April 2021): PARTIAL, 54% (19 of 35), random days 22%, lift 2.32 (1.17 to 4.59), median lead 321 days.
- w4us-ct-priority-list-major-construction-cut2022 (from 1 January 2022): PARTIAL, 57% (16 of 28), random days 18%, lift 3.12 (1.37 to 7.08), median lead 346 days; fails only on the count (30 needed).
- w4us-de-bond-bill-school-renovation-bid-cut2021 (from 1 January 2021): PARTIAL, 54% (14 of 26), random days 17%, lift 2.90 (1.18 to 7.16), median lead 609 days; 30 rows needed.
- In both states the hit rate stays; what goes is the low baseline and the row count.

### Dead signals

- **North Carolina debt approvals before the construction bid (Local Government Commission agendas; no card, 12 bundles).** Killed by: 178 of the 208 works financings with a stated cost basis already had bids or a contracted price; all 32 stated bid dates are before the approval, median 61.5 days. The lender wants bids in hand; health buildings the same (9 of 9). Bundles 0 / 12 / 0.
- **Massachusetts scope and budget vote before the construction-manager request (w4us-msba-scope-budget-cm-request, card PARTIAL, 130 of 157 scored).** Killed by: 6.9% followed (9 of 130) against 19% in the same time just before; own count 8 after, 20 before.
- **Connecticut Bond Commission items that say bids were received (w4us-ct-bond-commission-bids-received-control, card PARTIAL, bundles 1 / 11 / 0).** Killed by: 1 of 12 followed (random days 10%); own count 9 of 9 had a solicitation under the number 113 to 297 days before the vote.
- **Connecticut Bond Commission cost-table lines, building plus kind of work (w4us-ct-bond-commission-line-item-solicitation, card PARTIAL, bundles 7 / 16 / 6).** Killed by: 7.9% followed (10 of 127) against 6.0% on random days, lift 1.30 (0.54 to 3.14); of 13 rule hits read by hand, 5 are another job or place.
- **Massachusetts lost debt votes (w4us-ma-debt-exclusion-lost-control, card PARTIAL, 45 of 73 scored).** Killed by: 18% followed (8 of 45) against 12% on random days and 22% just before. The control for signal 7; it fails as it should.
- **Furniture and equipment after a Massachusetts scope and budget vote, on the Central Register (own count, no card).** Killed by: 3 of 131 within 730 days.
- **Design and construction-manager requests after the Connecticut priority list (own count, no card).** Killed by: design requests 10 before the list against 6 after; construction-manager requests 9 before, 11 after.

### Agrees / differs with wave 3

- **Bond votes.** Wave 3 (Texas, Georgia): dead as a buyer-level timer; works narrowly when the tender names the bond project (62 of 188, median 1,129 days; failed bonds 0). Ours: Massachusetts debt votes joined on the named building, 46% against 9.1%, median 231 days; lost votes 18%. Agrees: only the named-project join works; the failed vote is a clean control. Differs: our lead is five times shorter.
- **Bodies that approve only at award.** Wave 3: dead. Ours: North Carolina debt approvals and the Connecticut "bids received" items, dead the same way. Agrees.
- **Exact project number.** Wave 3: PROVEN where the tender ID repeats the board's number (47 of 85). Ours: Connecticut Bond Commission number, PARTIAL, 5 of 20. Differs: few agenda items print a number.
- **State approval that names the project before the local advert.** Wave 3: Georgia capital request, 79 of 124. Ours: Massachusetts school authority votes 62% to 93% on six PROVEN cards; Connecticut 52% to 58%; Delaware 53% to 54%. Agrees.
- **Order inside the chain.** Wave 3: design contract before building contract. Ours: designer request before the scope and budget vote (72 of 104 votes), trade prequalification after (56 after, 0 before). Agrees.
- **Equipment.** Ours: no early signal for medical equipment (2 rows, none answered); school fit-out follows the Connecticut list in 34% of cases. Agrees.
- **New in wave 4.** A tender list that is thin in its first years gives a baseline that is too low; two PROVEN cards fell to PARTIAL on that check.

### Files

- pairs.csv: 591 same-purchase pairs (no overlap with the wave-3 pair files by tender URL). related.csv: 12 rows moved out (9 from the hand read, 3 repair bids dated before the funding vote of their round). open_predictions.csv: 98 rows.
- Signal files and cards: hackathon/lab/signals/w4/ and hackathon/lab/cards/w4/, 20 files (w4us-msba-*, w4us-ma-debt-*, w4us-ct-priority-*, w4us-ct-bond-commission-*, w4us-de-bond-bill-*; 3 are the checks above).
- Bundles: /bulk3/runs/prompthack-viran/evidence/, 16 folders, 1,071 bundles, all valid; the outcome in a bundle follows the bench rule.
- Audit tables: audit/. Scripts: scripts/. Ideas: IDEAS.md.

## E. Federal and state transport grants (airports, buses)

(Sub-lane report, kept current by the sub-lane; work folder `/bulk2/runs/prompthack-viran/work/w4-us-permissions/transit/`.)

## transit (W4UT): state and federal transport money that names the purchase, before the tender

Does a public grant or programme decision that names an airport or transit purchase come before the tender, and by how much? Where the STATE lets the airport contract itself, its own short-range list is an early warning that holds (Texas hearing list: about half of the rows get the notice within a year, 3.5 months ahead; Wisconsin letting schedule: 7 in 10, 2 months). The yearly programme is early but weak (3 in 10). FEDERAL grant dates (FAA, FTA) mostly come after or in the middle of the buying. Nothing here is medical: airport construction, airport engineering services, transit facilities.

| Signal id | Card verdict | Signals scored | Followed | Same buyers, random days | Median lead | Bundles hit / miss / open |
|---|---|---|---|---|---|---|
| w4us-tx-airport-hearing-works | PROVEN | 123 | 58 (47%) | 8.8% | 109.5 d | 32 / 12 / 5 |
| w4us-tx-airport-hearing-design | PROVEN | 140 | 85 (61%) | 7.1% | 108 d | 33 / 12 / 8 |
| w4us-tx-airport-orderdate-works | PROVEN | 122 | 48 (39%) | 6.8% | 100.5 d | 29 / 12 / 0 |
| w4us-tx-airport-orderdate-design | PROVEN | 136 | 78 (57%) | 5.5% | 71 d | 32 / 12 / 0 |
| w4us-tx-airport-programme | PROVEN | 210 | 56 (27%) | 10% | 218 d | 33 / 14 / 0 |
| w4us-ny-fta-grant-named-object | PROVEN; our caveat file shows it as PARTIAL | 34 | 19 (56%) | 23% | 288 d | 18 / 15 / 12 |
| w4us-wi-airport-letting-schedule | PARTIAL | 94 | 67 (71%) | 6.9% | 59 d | 45 / 16 / 0 |
| w4us-il-airport-programme-archive | PROVEN | 231 | 71 (31%) | 13% | 193 d | 48 / 16 / 30 |
| w4us-il-airport-rejected-relet | PROVEN | 65 | 33 (51%) | 4.9% | 88 d | 35 / 36 / 5 |
| w4us-tx-faa-aip-grant-works (dead, no card) | none | 41 grants | 5 before the notice, 36 after | not scored | none | 0 / 10 / 0 |

All cards were scored by bench_fly.sh on the final files in one call at 22:07 UTC (hackathon/lab/cards/w4/). The Texas files are the typed versions: a weather-station row counts only with a weather-station notice, a plan row only with a plan notice, an engineering row only with an engineering notice.

**Hand read of the eight PROVEN cards (wave lead, 22:15 UTC).** For each card 20 hits were drawn at random from the card's own hits (all 19 for New York); the saved signal text and the tender text were read (for Texas the work list in the official advertisement PDF of the notice). Result per card in its block, tables in audit/<signal_id>.csv. No card has a third or more of its hits on another purchase (worst: New York, 5 of 19 related). One caveat file was written (New York, shown as PARTIAL). Every case read as not the same purchase was taken out of pairs.csv and its hit bundle moved out (25 pairs, 15 bundles; list in audit/removed_cases.csv). Beyond the samples, all 149 Texas construction pairs were compared with the work list in the advertisement: 15 (10%) were another job at the same airport and are among the 25 removed.

### 1. Texas: hearing project list, then the Notice to Bidders (w4us-tx-airport-hearing-works)

**If this is spotted:** about 5 in 10 that TxDOT Aviation advertises construction at that airport within a year, typically 3.5 months later; about 1 in 10 of those notices is another job at the same airport.
**Verdict: PROVEN** (card). Own stricter count, with airports TxDOT never advertises for counted as failures: 40 of 112 (36%) against 10 of 112 in the year before, lead 138 days.
**Hand read:** 20 hits read, 18 the same purchase, 2 related (a terminal building row and a small road row matched to pavement notices), 0 wrong. (a) The tender list is the state register from its first day, 1 Sep 2022; 1,007 TxDOT postings in its first four months against about 3,000 in a full year; construction notices of the signal airports per year 5 (four months), 15, 14, 33, 26: no thin early tail, no cut. (b) The signal is an event with its own date: each hearing has one project list, posted once; it is not a first sighting in archive copies.
**Where public:** project lists in the open file folders https://ftp.txdot.gov/pub/txdot/get-involved/avn/MMDDYY/ (PDF, no login; no licence text seen); tenders on the Texas ESBD, https://www.txsmartbuy.gov/esbd (open, agency 601).
**Rule:** when the project list of a TxDOT Aviation public hearing names construction-type improvements at a general-aviation airport, expect TxDOT Aviation's Notice to Bidders for that airport on the ESBD within 365 days.
**Numbers:** 189 rows issued (42 hearing folders and 39 minute orders, Jul 2022 to Sep 2026; 154 dated by the hearing list, the rest by the order), 123 scoreable, 58 followed (47%, interval 39 to 56%); same airports on random days 8.8% (lift 5.15, 2.87 to 9.25); matched airports without a row 7.8% (11 controls); same length of time just before 13%; median lead 109.5 days (middle half 45.5 to 191), 88% at 30 days or more; 72 of 93 notices in scope caught (77%); after the cut date 1 Nov 2024: 54% (19 of 35) against 44% before.
**Knob, days waited (180 / 365 / 540):** 36% (48 of 134) / 47% (58 of 123) / 54% (61 of 113).
**Breakdown:** sector airport construction, not medical; one state. By kind of work (minute-order dates, own count, followed within a year / in the year before): pavement 24 of 55 / 13; weather stations 10 of 33 / 2; fencing 3 of 6; electrical 2 of 9; hangar and terminal 2 of 5; fuel 1 of 3. By amount: under USD 0.5M 13 of 37; 0.5M to 2M 7 of 19; 2M and over 18 of 36.
**Cases.** Saw 9 Dec 2025: list for the hearing of 29 Dec 2025 names Wharton Regional, pavement improvements, USD 5.2M (https://ftp.txdot.gov/pub/txdot/get-involved/avn/122925/122925-funding.pdf). Happened 27 Mar 2026, 108 days later: NTB2513WHRTN00024, overlay of runway 14/32 and taxiways (https://www.txsmartbuy.gov/esbd/NTB2513WHRTN00024). Bundle W4UT1049. Miss: 16 Sep 2022, Zapata County, fuel farm replacement (https://ftp.txdot.gov/pub/txdot/get-involved/avn/093022/093022-funding.pdf): no notice within a year. Bundle W4UT9302.
**What a supplier does:** paving, electrical and fencing contractors and weather-station makers read one short PDF a month (3 to 30 rows) and get airport, kind of work and budget about three months before the advertisement.
**What to tune:** fewer false alarms: drop the airports TxDOT has never advertised for (39 rows) and wait 180 days only; fewer misses: wait 540 days.
**Who else sees it:** the folder is public but not advertised; aggregators carry the ESBD notice, not this list (not checked).
**What carries over:** any state that lets airport contracts itself and publishes a dated short-range list (Wisconsin, signal 7).
**Limits:** the list names the work in two or three general words and the notice record only the airport, so the bench join is airport plus notice type; the hand read is the check on that. 9 dates are estimates. 13 open predictions from the hearing of 13 Nov 2026 are bundles W4UT8001 to W4UT8013 (here and in the engineering folder).

### 2. Texas: hearing project list, then the Notice to Consultants (w4us-tx-airport-hearing-design)

**If this is spotted:** about 6 in 10 that TxDOT Aviation asks for engineering qualifications for that airport within a year, typically 3.5 months later.
**Verdict: PROVEN** (card). Own stricter count: 66 of 127 (52%) against 11 of 127 before, lead 114 days.
**Hand read:** 20 read, 19 the same purchase, 1 related (an obstruction-survey row matched to a layout-plan notice), 0 wrong; in 6 of the 20 the row says only "Engineering/Design", so "same" means the engineering selection for that airport that followed, read in the advertisement. (a) and (b) as for signal 1 (engineering notices of the signal airports per year: 9, 14, 49, 24, 22).
**Where public, who else, carries over:** as signal 1.
**Rule:** when the hearing project list names engineering, design or a plan for an airport, expect TxDOT Aviation's Request for Qualifications for that airport within 365 days (a plan row only with a plan notice).
**Numbers:** 211 rows issued, 140 scoreable, 85 followed (61%, 52 to 68%); random days 7.1% (lift 8.21, 4.51 to 14.94); matched airports 16% (7 controls); just before 10%; median lead 108 days (73 to 170), 98% at 30 days or more; 110 of 118 notices caught (93%); after 10 Sep 2024: 67% (28 of 42) against 58%.
**Knob (180 / 365 / 540 days):** 46% (69 of 149) / 61% (85 of 140) / 61% (77 of 126).
**Breakdown:** sector engineering services for airports, not medical; Texas. Own count on minute-order dates: engineering rows 35 of 52 followed (6 before), plan and study rows 31 of 55 (10 before).
**Case.** Saw 27 Oct 2022: list for the hearing of 16 Nov 2022 names Hawthorne Field, Kountze/Silsbee, engineering and design (https://ftp.txdot.gov/pub/txdot/get-involved/avn/111622/111622-funding-rev.pdf). Happened 20 Dec 2022, 54 days later: RFQ2320KNTZE00064 (https://www.txsmartbuy.gov/esbd/RFQ2320KNTZE00064). Bundle W4UT2012. The construction notice for the same airport came on 30 Dec 2024.
**What a supplier does:** airport engineering firms prepare the qualification statement before the request is out; contractors note the airport, since construction follows the engineering selection.
**What to tune:** fewer false alarms: 180 days; fewer misses: nothing to gain beyond 365 days.
**Limits:** as signal 1; the row gives no scope for plain engineering rows.

### 3. Texas: commission minute order, then the Notice to Bidders (w4us-tx-airport-orderdate-works)

**If this is spotted:** about 4 in 10 within a year, typically 3 months later. The same rows as signal 1, dated by the vote instead of the hearing list (the list is public a median 47 days earlier).
**Verdict: PROVEN** (card). Own stricter count 39 of 125 against 15 before.
**Hand read:** 20 read, 17 the same purchase, 3 related (hangar, fire truck and road rows matched to pavement notices), 0 wrong. (a) as signal 1. (b) an event with its own date, the vote; 49 of 189 dates are estimates (meeting day plus 12 days), scored 7 days later.
**Where public:** signed minute orders at https://www.txdot.gov/about/leadership/texas-transportation-commission/meeting-dates-agendas.html (PDF, open).
**Rule:** when a Texas Transportation Commission aviation minute order (Exhibit A) funds construction-type improvements at an airport, expect the Notice to Bidders within 365 days.
**Numbers:** 189 rows, 122 scoreable, 48 followed (39%, 31 to 48%); random days 6.8% (lift 5.55, 2.82 to 10.90); matched airports 5.2% (11 controls); just before 16%; median lead 100.5 days (50.8 to 204), 83% at 30 days or more; 60 of 93 notices caught; after 19 Nov 2024: 51% (19 of 37) against 34%.
**Knob (180 / 365 / 540):** 31% (41 of 134) / 39% (48 of 122) / 44% (46 of 104).
**Breakdown, supplier, tuning, who else, carries over:** as signal 1. Not medical.
**Case.** Saw 2 Feb 2026: minute order of 29 Jan 2026 funds pavement improvements at Panola County, Carthage, USD 6.0M (https://www.txdot.gov/content/dam/docs/commission/2026/0129/6.pdf). Happened 25 Mar 2026, 51 days later: NTB2619CARTH00022 (https://www.txsmartbuy.gov/esbd/NTB2619CARTH00022). Bundle W4UT0055.
**Limits:** 29 hit bundles, one under the floor of 30, after 2 misjoined cases were moved out. Use signal 1 when the hearing list is available; this form is the fallback.

### 4. Texas: commission minute order, then the Notice to Consultants (w4us-tx-airport-orderdate-design)

**If this is spotted:** about 6 in 10 within a year, typically 10 weeks later.
**Verdict: PROVEN** (card). Own stricter count 68 of 138 against 18 before.
**Hand read:** 20 read, 18 the same purchase, 2 related (a pavement study and an obstruction survey matched to other engineering notices), 0 wrong. (a), (b) as signal 3; 58 of 211 dates are estimates.
**Rule:** as signal 3, for engineering, design and plan rows and the Request for Qualifications.
**Numbers:** 211 rows, 136 scoreable, 78 followed (57%, 49 to 65%); random days 5.5% (lift 9.83, 4.94 to 19.58); matched airports 16% (7 controls); just before 16%; median lead 71 days (50 to 142), 83% at 30 days or more; 102 of 118 notices caught; after 15 Oct 2024: 63% (24 of 38) against 55%.
**Knob (180 / 365 / 540):** 48% (69 of 145) / 57% (78 of 136) / 56% (70 of 124).
**Case.** Saw 5 Mar 2024 (estimated public day): minute order of 22 Feb 2024 funds engineering and design at Levelland Municipal (https://www.txdot.gov/content/dam/docs/commission/2024/0222/6.pdf). Happened 13 Aug 2024, 161 days later: RFQ2405LVLND00075, design of runway lights, vault and signs (https://www.txsmartbuy.gov/esbd/RFQ2405LVLND00075). Bundle W4UT0098.
**Other fields:** as signals 2 and 3. Not medical.

### 5. Texas: yearly Aviation Capital Improvement Programme (w4us-tx-airport-programme)

**If this is spotted:** 2 to 3 in 10 that the notice for that airport comes in the programmed year, about 7 months after adoption: a watch list, not a trigger.
**Verdict: PROVEN** (card), weak.
**Hand read:** 20 read, 18 the same purchase, 1 related (terminal building row, pavement notice), 1 wrong (a terminal row matched to another airport's taxiway re-bid); in 3 of the 20 the same job stands in two yearly programmes, so one notice confirms two rows. (a) as signal 1. (b) an event with its own date, the yearly adoption; 130 of 568 dates are estimates.
**Where public:** adopted at the August commission meeting, an item PDF on the same page as the minute orders (open; URLs in the cases).
**Rule:** when the adopted programme lists a project at an airport for a fiscal year, expect a TxDOT Aviation notice of the matching kind for that airport within 365 days of the start of that year.
**Numbers:** 568 rows in four programmes (2022 to 2025), 210 scoreable, 56 followed (27%, 21 to 33%); random days 10% (lift 2.58, 1.64 to 4.06); matched airports 4.4% (14 controls); just before 8.1%; median lead 218 days (144 to 339.5), 96% at 30 days or more; 66 of 201 notices caught (33%); after 10 Sep 2024: 44% (11 of 25) against 24%. Own count, first-year construction rows: 29 of 119 against 7 of 91 before.
**Knob, programme years used (first / first and second / all three):** 31% (44 of 141) / 27% (56 of 210) / 26% (60 of 230).
**Breakdown:** construction and engineering at airports, not medical; Texas.
**Cases.** Saw 3 Sep 2024: programme adopted 22 Aug 2024 lists wildlife fencing at Liberty Municipal (https://www.txdot.gov/content/dam/docs/commission/2024/0822/9a.pdf). Happened 13 Feb 2025, 163 days later: NTB2520LBRTY00024 (https://www.txsmartbuy.gov/esbd/NTB2520LBRTY00024). Bundle W4UT3040. Miss: programme adopted 21 Aug 2025 (https://www.txdot.gov/content/dam/docs/commission/2025/0821/8a.pdf), Addison, design of the taxiway B expansion: no notice so far. Bundle W4UT9514.
**What a supplier does:** builds next year's list of airports to watch; the hearing list (signal 1) then gives the date.
**What to tune:** fewer false alarms: first-year rows only; fewer misses: add later years (little gain).
**Who else sees it:** one public PDF a year, known to Texas airport consultants. **Carries over:** to Illinois at the same strength (signal 8).
**Limits:** the join is airport plus notice kind plus programmed year; 3 hit bundles were moved out after the hand read.

### 6. New York: FTA grant that names a facility or track job (w4us-ny-fta-grant-named-object)

**The card says PROVEN; our caveat file (hackathon/wave4/caveats/w4us-ny-fta-grant-named-object.json) shows it as PARTIAL, and the 5 hits read as a related purchase were removed from the bundles and pairs.csv.**
**If this is spotted:** about 6 in 10 that the authority advertises that object within two years, typically 9 months later, but only 3 in 10 that this is the first advertisement for the project.
**Verdict: PROVEN** (card). Our reading is weaker: the grant is often made in the middle of a project. The card's own line "same length of time just before the signal" is 47% against 56% after; own count on the same objects: 23 of 38 after, 17 of 38 before, 11 of 38 a first sign.
**Hand read:** all 19 hits read, 14 the same purchase, 5 related (the grant is for a bus line in general or names no building, the advertisement is one package), 0 wrong. (a) No thin tail (658 ads of these authorities in 2004, about 2,000 a year from 2007 to 2015, 361 in 2026), but the list starts 12 years before the first grant and a named object can hardly match in those years, so the 23% on random days is too low; the 47% just before is the fairer comparison. Not re-scored: the caveat already shows the card as PARTIAL. (b) An event with its own date, the obligation, scored 30 days later.
**Where public:** grants on https://www.usaspending.gov (open federal data; assistance listings 20.500, 20.507, 20.525, 20.526, 20.532); solicitations on the New York State Contract Reporter, https://www.nyscr.ny.gov (archived ads searchable without login).
**Rule:** when an FTA grant obligated to a New York transit authority names a facility, station, charging or track job, expect that authority's solicitation naming the same object within 24 months.
**Numbers:** 504 grants to five authorities since 2016, 50 named objects, 34 scoreable, 19 followed (56%, 39 to 71%); random days 23% (lift 2.33, 1.20 to 4.52); matched organisations 0% (5 controls); median lead 288 days (140 to 534), 90% at 30 days or more; 25 of 7,330 solicitations caught (0.3%): a narrow signal.
**Knob (365 / 730 / 1,095 days):** 32% (14 of 44) / 56% (19 of 34) / 58% (14 of 24).
**Breakdown:** transit facilities and track, not medical; New York. Own count by authority: Capital District 9 of 12, Rochester-Genesee 7 of 11, Niagara Frontier 5 of 8, Metropolitan Transportation Authority 2 of 6, Central New York 0 of 1.
**Cases.** Saw 5 Aug 2018: grant NY-2018-027 names the Uncle Sam Transit Center (https://www.usaspending.gov/award/ASST_NON_NY-2018-027_069). Happened 12 Mar 2019, 219 days later: "Improvements for Uncle Sam Transit Center", CR# 2052793 (https://www.nyscr.ny.gov/Ads/Search?Status=Archived&DateFilter=All&Keyword=2052793). Bundle W4UT4002. Miss: grant NY-2019-014 of 23 Jul 2019 names the Times Square Shuttle reconstruction; its construction ad had run 414 days earlier. Bundle W4UT4902.
**What a supplier does:** treats the grant as confirmation that a named job is funded and looks for its next package; does not wait for the grant.
**What to tune:** fewer false alarms: act only when no earlier ad for the object exists; fewer misses: wait three years.
**Who else sees it:** USAspending is open, but the object sits in long free text; FTA announcements come earlier. **Carries over:** not to Massachusetts (dead signals below).
**Limits:** 23 hit bundles is all there is (23 objects were followed in all); 5 of them were moved out as related, 18 remain, with 15 misses and 12 open. Hand-set word rule per object. The signal date is an obligation date, not a publication date.

### 7. Wisconsin: tentative letting schedule (w4us-wi-airport-letting-schedule)

**If this is spotted:** about 7 in 10 that the Bureau of Aeronautics advertises that project within 8 months, typically 2 to 3 months later (6 of 16 in the one revision after 2021).
**Verdict: PARTIAL** (card): the signal list is five archived revisions, not every revision issued, and after the cut date 19 Mar 2021 the rate falls from 78% (61 of 78) to 38% (6 of 16).
**Where public:** the schedule PDF (wisconsindot.gov/Documents/doing-bus/aeronautics/airports/letsc-majorq.pdf) and the Bureau's bid advertisement pages, both read through Internet Archive copies (open; URLs in the case).
**Rule:** when a revision of the schedule lists an airport project with a future opening day, expect the Bureau's advertisement for the same airport and project within 240 days.
**Numbers:** 100 rows in five revisions (2016, two in 2019, 2021, 2024), 94 scoreable, 67 followed (71%, 61 to 79%); random days 6.9% (lift 9.68, 4.68 to 19.99); matched airports 1.9% (38 controls); just before 7.4%; median lead 59 days (39 to 120), 87% at 30 days or more; 69 of 359 lettings caught (19%). Own project-level count: 68 of 100 against 11 of 100 before, lead 82 days.
**Knob (120 / 240 / 365 days):** 53% / 71% / 74%.
**Breakdown:** airport construction, not medical; Wisconsin. Pavement 39 of 53; buildings 11 of 17; lighting and fencing 7 of 13; snow equipment 4 of 6.
**Cases.** Saw 2 Feb 2016: row for a terminal building at Prairie du Chien, opening 23 Jun 2016 (https://web.archive.org/web/20160501054849/https://wisconsindot.gov/Documents/doing-bus/aeronautics/airports/letsc-majorq.pdf). Happened about 30 May 2016, 118 days later: "AIP-10 Construct 2,264 SF terminal building" (https://web.archive.org/web/20160623124330/https://wisconsindot.gov/Pages/doing-bus/aeronautics/airports/bidads.aspx). Bundle W4UT5015. Miss: same revision, Rusk County, replace airfield electrical, aimed at 17 Mar 2016: no advertisement within 240 days. Bundle W4UT5901 (16 miss bundles, W4UT5901 to W4UT5916).
**What a supplier does:** the row gives quantities and the target opening day: a paving supplier can price before the advertisement.
**What to tune:** fewer false alarms: 120 days; fewer misses: 365 days.
**Who else sees it:** every Wisconsin airport contractor; it is the letting agency's own list. **Carries over:** confirms the Texas result in a second state from another document.
**Limits:** five revisions, tender dates estimated from the opening day; since 2025 the Bureau publishes only the calendar of opening days, so the live signal is weaker.

### 8. Illinois: yearly Proposed Airport Improvement Program, dated by its first archive copy (w4us-il-airport-programme-archive)

**If this is spotted:** about 3 in 10 works rows reach an IDOT letting within 18 months, about 6 months after the list is proven public; airfield lighting, electrical and fencing rows are the best bet (22 of 49 followed, 4 advertised before).
**Verdict: PROVEN** (card).
**Hand read:** 20 read, 18 the same purchase, 1 related (phase 4 row matched to the phase 3 item), 1 wrong (a road row matched to an apron item). With a stricter word join the own count is 64 of 270 after against 27 before. (a) Airport items per Bulletin year 2020 to 2026: 38, 35, 40, 69, 55, 53, 29 (to September): no thin tail, no cut. (b) This IS a first sighting: each yearly list is dated by its first Internet Archive copy, 109 to 345 days after the date in its file name. The random-day baseline is protected: the tender list is IDOT's own complete letting list from January 2020, 21 months before the first signal date and independent of the archive, so days before a capture are not empty (17% of signals had a matching item in the 540 days before). The late dating works against the signal.
**Where public:** https://idot.illinois.gov/programs-and-projects/aviation-projects/annual-proposed-airport-improvement-program.html (PDF, open; no licence text seen); lettings in IDOT's Transportation Bulletin, https://webapps1.dot.illinois.gov/WCTB/ (open).
**Rule:** when IDOT's yearly programme lists works or equipment at an airport, expect an IDOT letting item for the same airport and the same work within 540 days of the day the list is proven public.
**Numbers:** 270 works and equipment rows in the programmes for fiscal years 2022 to 2025, 231 scoreable, 71 followed (31%, 25 to 37%); random days 13% (lift 2.42, 1.64 to 3.57); matched airports 0.6% (11 controls); just before 17%; median lead 193 days (99 to 284), all at 30 days or more; 87 of 258 items caught (34%); after 10 Jun 2024: 26% (17 of 66) against 33% (54 of 165). Own count: 71 of 270 after, 39 before.
**Knob (365 / 540 / 730 days):** 27% (62 of 231) / 31% (71 of 231) / 39% (64 of 165).
**Breakdown:** airport construction, not medical; Illinois. Followed / advertised before, by kind: pavement 36 of 123 / 25; airfield lighting 14 of 31 / 2; electrical and fencing 8 of 18 / 2; buildings 12 of 63 / 10 (no signal); equipment 0 of 18.
**Cases.** Saw by 25 Oct 2021: the programme for fiscal year 2022 lists runway 18/36 and taxiway rehabilitation at Lansing (http://web.archive.org/web/20211025132614/https://idot.illinois.gov/Assets/uploads/files/Transportation-System/Reports/OP&P/AIP/FY-2022%20Airport%20Improvement%20Program%205-13-2021.pdf). Happened 24 Jun 2022 (Bulletin day), 242 days later: item 08A-LA045 (https://webapps1.dot.illinois.gov/WCTB/LbLettingDetail/Index/55c239bc-6048-4504-810a-bfb61558bc45). Bundle W4UT6202. Miss: by 25 Oct 2021, Decatur, replace runway 6-24 lighting and circuits: no item within 540 days. Bundle W4UT6956.
**What a supplier does:** lighting and electrical contractors mark their rows and watch the Bulletin from month 3 to month 10.
**What to tune:** fewer false alarms: lighting, electrical and fencing rows only; fewer misses: wait 730 days.
**Who else sees it:** every Illinois airport contractor can read the PDF. **Carries over:** the Texas programme repeats in a second state at the same strength.
**Limits:** the true first public day of each list lies somewhere in a bracket of 109 to 345 days; the card takes the late end. For fiscal year 2022 the archive copy is the draft (75 of 80 rows in both). Tender day is the letting day less 42 days (archive copies: 36 to 59). 30 open predictions are bundles W4UT6801 to W4UT6830 (2026 programme and 2027 draft); of the 2026 programme 2 of 63 rows were followed in its first 135 days.

### 9. Illinois: all bids rejected, then the same contract number again (w4us-il-airport-rejected-relet)

**27 of 65 items were re-advertised inside the 45-day dating margin and are counted as misses;** 60 of 65 came back within a year in all.
**If this is spotted:** about 9 in 10 that the item comes back under the same contract number within a year; when the rejection shows on the page, about half of the returns are still more than six weeks away (median 3 months).
**Verdict: PROVEN** (card).
**Hand read:** 20 read, 20 the same purchase (same contract number; in 3 the title or scope wording changed), 0 related, 0 wrong. (a) Airport items of these airports per year 2020 to 2026: 26, 26, 33, 57, 46, 40, 20: no thin tail. (b) An event with its own printed date, but IDOT back-dates it: of 9 archive copies, 6 still showed "Active" 3 to 22 days after the printed status date (one item 41 days after), so every date is scored 45 days later. The 4.9% on random days is low by the nature of a contract-number join; the control that matters: 0 of 170 executed items were advertised again.
**Where public:** item status on the Notice of Letting pages of the Transportation Bulletin, https://webapps1.dot.illinois.gov/WCTB/ (open).
**Rule:** when an airport item in an IDOT letting gets the status Rejected, expect the same contract number in a later Notice of Letting within 365 days.
**Numbers:** 76 rejected items at 42 airports since 2020, 65 scoreable, 33 followed after the margin (51%, 39 to 63%); random days 4.9% (lift 9.03, 3.27 to 24.97); matched airports 0% (19 controls); just before 52% (the first letting of the same item); median lead 88 days from the shifted date (33 to 186), 76% at 30 days or more, 3 hits inside 7 days; after 18 May 2024: 55% (11 of 20) against 49% (22 of 45). With other margins, followed of 65: no margin 57, 7 days 55, 21 days 44, 30 days 40, 45 days 33, 60 days 29.
**Knob (180 / 365 / 540 days):** 35% (24 of 68) / 51% (33 of 65) / 54% (32 of 59).
**Breakdown:** airport construction, re-tender demand, not medical; Illinois.
**Cases.** Saw: item SC071, terminal apron expansion at MidAmerica St. Louis Airport, letting of 16 Jun 2023, shown as Rejected in the archive copy of 29 Sep 2023 (status page https://webapps1.dot.illinois.gov/WCTB/LbLettingDetail/Index/0d9df85b-899d-48cc-9aaf-7d839de01043). Happened 15 Mar 2024, 168 days after that copy: item 02A-SC071 (https://webapps1.dot.illinois.gov/WCTB/LbLettingDetail/Index/d0438961-bc6d-484b-8110-d1e7df4e6150). Bundle W4UT7016, pair W4UT7101. Miss by the margin: item 03A-WI060, access road at Veterans Airport of Southern Illinois, status date 7 Jul 2023, back in the Bulletin about 35 days later. Bundle W4UT7919.
**What a supplier does:** a firm that did not bid the first time gets a second chance with the plans already public.
**What to tune:** fewer false alarms: none needed (9 in 10 return); fewer misses: capture the pages weekly so the true rejection day is known.
**Who else sees it:** the first-round bidders. **Carries over:** any state letting by item number that shows a "rejected" status; check the status date against archive copies first.
**Limits:** all 76 dates are estimates; only 3 pairs with an archive-proven signal day are in pairs.csv; 5 open predictions (W4UT7801 to W4UT7805). One state, airports only.

### Dead signals

- **FAA Airport Improvement Program grant, then the bid notice for the same works: DEAD.** 36 of 41 construction grants were obligated AFTER the bid notice (Texas 14 of 15, median 154 days after; Wisconsin 22 of 26, median 82 days after). The grant is issued on bids already opened. 10 miss bundles in w4us-tx-faa-aip-grant-works.
- **FTA vehicle grants, then a vehicle solicitation: DEAD.** 14 of 30 followed within two years against 11 of 30 in the two years before (four New York authorities). The maker is named in 13 of 311 grant texts (New York, Massachusetts, Georgia); in Texas 0 vehicle solicitations on the state register for 42 grants.
- **FTA named facility grants in Massachusetts: DEAD.** 21 of 57 followed within two years against 22 of 57 advertised in the two years before (Central Register). No bench file was made.
- **Illinois programme dated by its file name (card w4us-il-airport-programme): WITHDRAWN.** The file for fiscal year 2026 was not on the page on 28 Feb 2026 although its name carries 17 Jul 2025. Replaced by signal 8.

### Agrees / differs with wave 3

- Grant number in the grantee's tender. Wave 3: dead (1 of 80,522 notices quotes a federal award number). Agrees; where the state lets the contract the number is printed (Wisconsin: 30 of 34 lettings resolved to the exact grant), but 22 of 26 grants came after the advertisement.
- Federal airport and transit grants by rule. Wave 3: not tried. Ours: FAA dead (36 of 41 after the notice); FTA New York 19 of 34 but 47% advertised just before (shown as PARTIAL); Massachusetts 21 against 22 of 57.
- Forward list of a state transport department. Wave 3: Texas road letting schedule PARTIAL (434 of 465 let, lead 6 days from the one archived copy). Agrees on the mechanism and adds the lead: Texas aviation hearing list 58 of 123 and 85 of 140, lead 110 and 108 days; Wisconsin 67 of 94, 59 days, held back like wave 3's by too few archived copies.
- Plans and forecasts joined by title. Wave 3: four federal forecasts dead (11 against 12 of 80; 250 against 197 of 2,115; 15 against 17 of 232; 24 against 31 of 280). Differs for state airport programmes: Texas 56 of 210 against 10% on random days, Illinois 71 of 231 against 13%. The programme names one airport and one job, and the agency that writes it also lets the contract.
- Board vote that authorises the purchase. Wave 3: PROVEN where the council authorises the bid (Madison 126 of 175, San Diego County 46 of 85). Agrees: the commission minute order funds the project before the notice (48 of 122 and 78 of 136).
- Cancelled tender, then a new one. Wave 3: 968 of 3,613 cancelled federal solicitations came back within a year (26.8% against 12.7%; median warning 35 days). Ours is stronger: 60 of 65 rejected Illinois airport items came back, 33 of 65 more than 45 days after the status date, median 88 days: a state letting holds funded, designed jobs.

### Withdrawn cards, files, limits

- Withdrawn cards (left in lab/cards/w4; signal files moved to withdrawn_signals/ in the work folder, evidence to /bulk3/runs/prompthack-viran/w4-us-permissions/transit/withdrawn_evidence/): w4us-tx-airport-order-works, w4us-tx-airport-order-design (first form; replaced by signals 1 to 4), w4us-il-airport-programme (file-name dates). The first run of the rejected-bids card (7-day margin, 55 of 65) is replaced by the 45-day run.
- pairs.csv: 472 strict pairs on 283 distinct tenders (signal public before the tender, same purchase, both URLs open), none shared with wave 3 (checked against 161 wave-3 pair files by tender id and URL). A Texas notice can stand in up to three rows (programme, hearing list, minute order).
- Work folder /bulk2/runs/prompthack-viran/work/w4-us-permissions/transit/ (RESULT.md, IDEAS.md, pairs.csv, audit/, scripts/, measurement json). Evidence: /bulk3/runs/prompthack-viran/evidence/<signal id>/, every folder valid.
- Limits common to all: four states; Texas engineering pairs outside the two samples of 20 were not read; leads are from the scored date (estimated dates shifted late).
- Slip, disclosed: at 21:54 UTC validate.py was run once on the whole evidence root by mistake and rewrote validate.json files in other lanes' folders (alphabetically up to dk-defence-acquisition-plan) before it stopped; no bundle content was changed.

