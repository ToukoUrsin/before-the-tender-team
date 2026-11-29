# Route B, wider: who must say yes before the purchase (wave 3)

Status: FINAL for this wave, written 23:30 UTC, 28 Nov 2026. Every number below was counted. Web search stopped at 20:37 UTC (the budget ran out); everything after that used direct fetches of known official addresses. Pairs file: w3-gates-wide-pairs.csv (same columns as the proof table), 3285 pairs.

## The result in six lines

1. 117 gates measured the same way, in 9 countries and 10 sectors. 3,285 verified pairs (a signal with its date and link, a later tender with its link); every tender end was re-checked live on 28 Nov 2026 (2,493 pairs on TED, 784 other tender addresses).
2. Early and well above baseline: a yes for ONE named project or item. Parliament's budget line for a Finnish road or rail project (20 of 37 followed by a tender within 12 months, 30 of 37 so far; 5 of 37 in the 12 months before; median 204 days). A funder's dated grant decision for one item (Bavarian fire vehicles: 60 of 84 within 12 months, 3 of 84 before, median 153.5 days; German electric-bus grant list: 71 of 151 within 9 months, 19 of 151 before, median 125 days). The buyer's own tender calendar with a case number (Rijkswaterstaat: 58 of 224 within 12 months, 6 of 224 before, median 210 days).
3. Nearly certain but only days ahead: the decision that starts the procurement (Helsinki: 53 of 70, median 9 days).
4. Not early: the last yes in a chain (final permit, payment list, "may start construction"), lists dated only by a printed start date, and forecasts that can be joined by name only.
5. The same gate has to be tested funder by funder: the fire-vehicle grant works in Hessen (22 of 58 after, 4 of 58 before) and Bavaria, not in Rheinland-Pfalz (9 of 22 after, 9 of 22 before).
6. 90 of the gates in one picture, after against before: /bulk2/runs/prompthack-viran/work/w3-gates-wide/img/gates_after_vs_before.png. Every dead trace is under "Dead or weak, and why".

## The idea in one paragraph

Many purchases carry no shared identifier before the tender. But almost every purchase needs somebody's yes first: parliament authorises the spending, a board approves the project plan or the procurement terms, the government puts the project on a list, a regulator grants the permit. Where that yes is published, it is a dated public record that names the buyer and the object before the tender exists. We list these gates across sectors and countries and measure each one the same way: how often a tender follows (with counts), how early (median days), and what the same search finds in the mirrored window BEFORE the yes (the baseline; if tenders are as common before as after, the yes tells a supplier nothing new).

## What we learned (short)

1. The best gates are the ones parliament or the government takes for ONE NAMED PROJECT: Finnish state budget authorisation lines (30 of 37 followed by a tender so far, 20 of 37 within 12 months, against 5 of 37 in the 12 months before; median 204 days early), Danish construction acts (12 of 13, median 171 days), Norwegian Storting road votes (7 of 7, median 121 days), the Pentagon construction budget list (39 of 132 within 24 months against 5 of 132 before, median 338 days).
2. The yes that sits closest to the tender ("start the procurement", "approve the tender terms") is nearly certain but short: median 9 days in Helsinki (53 of 70 followed), 15 days in 18 other Finnish decision systems (23 of 67). It is a last-fortnight alarm, not an early signal. In 62 smaller municipal systems the same item title is NOT early (16 of 216 after against 37 of 256 before).
3. The early municipal gate is the needs assessment or project plan: measured twice on two sets of decision systems (16 and 62 systems; one municipality is in both), 35 of 210 and 39 of 318 works tenders within two years (17% and 12%) against 9% and 4% before, median 261 and 193 days.
4. Several gates that look perfect on paper come AFTER the tender in practice, because buyers tender "subject to approval": Helsinki building project plans (as many works tenders before the approval as after), Danish Finance Committee documents (tender first in 12 of 46), the Swedish "may start construction" list (9 of 25 before, 9 of 25 after). The earlier step in the same chain is the real signal (needs assessment, "may prepare" list, budget line).
5. The same pattern holds abroad at municipal level, but coverage is low when only EU-level tenders can be seen: German council decisions on need, planning or construction are followed by an EU tender in 7% of cases (3% for other papers), median 4 to 6 months early; Dutch council credits in 3%.
6. IT is the hardest sector for this route: the Dutch state ICT review board publishes every advice, but the tender is usually already out (7 of 47) or never appears under the project name (2 of 48 followed).
7. A funder's list is the cleanest gate found in this wave: the German federal list of grant recipients for electric buses names 151 operators with bus counts; 71 (47%) tendered those buses within nine months, median 125 days after the list, against 19 (13%) in the nine months before. Grant rules force even private operators to tender publicly.
8. The regulator's yes works where the applicant is itself a public buyer: Finnish road and rail plan approvals are followed by a works tender in 27% of cases within two years (10% on other dates), median 7 months ahead. Water permits are followed in only 6% of cases because most applicants are private, but that is 20 times the baseline.
9. Health has a very early gate in the United States: a veterans hospital project that reaches the budget-year list is tendered under the same name three times as often as one left on the future-year list (9.5% against 3.2%), a median of almost three years later. In 15 of 24 maintenance pairs the tender's project number carries the budget year of the list.
10. Funder lists work in Finland too, and the EARLIER list beats the later one: the sports-facility financing plan is followed by a tender for 23 of 63 projects within two years (4% for the same facility in another municipality), while the grant list a year or two later arrives after the tender (tender first for 25 of 34). Street projects on the transport agency's walking and cycling grant list: 25 of 78 within two years against 1 of 234.
11. Energy has a usable gate in Denmark: when the state grid company's project list moves a line to "under establishment", a named cable or works tender follows for 10 of 78 lines within two years (0 of 82 for "possible projects"), median 14 months. Norway's and Sweden's grid companies buy inside qualification systems, so no project-level tender exists to wait for.
12. IT stays the hardest sector: three more reviewer or funder gates measured (Denmark's IT council report, Norway's co-financing awards, Finnish county plans) and only the county plan's device and system rows show a lift (15 of 68 against 5 of 33 before).
13. In the United States a federal lease above the rent threshold needs a resolution of two committees of Congress, and the resolution is public the day it is adopted. For veterans clinics a request for lease proposals followed 13 of 38 approvals within a year and 18 of 34 within two (3 of 38 in the year before), stating the prospectus's square footage to the foot. In the normal 2024 batch the vote came about 200 days before the first advert of any kind.
14. The funder-list gate holds in Germany at scale, and it shows where the early list sits: the Bundestag budget committee's project lists (sports halls, pools, youth and culture buildings) are followed by a tender naming the same facility for 119 of 216 projects so far (55%), a median of 12 to 16 months later; inside the first 437 days it is 56 of 216 approved projects against 4 of 68 not yet approved. Lists published when the building is already under way (Baden-Württemberg school grants, Bavarian hospital programme) show as many tenders before as after. In Bavarian broadband the grant decision is last (after the tender in 658 of 658), but the funder's register shows an earlier compulsory step, the market consultation, 556 days ahead of the network tender.
15. A yearly plan of multi-year projects is an account list, not a clock. The Army Corps of Engineers work plan names every funded water project, but a tender naming the project is as likely in the year before the list as in the year after (35 against 36 of 109). Timing sits only in the lines that announce a contract ("Award a construction contract for Phase 2 dredging"): 12 of 43 got their first advert afterwards, a median of 223 days later, while 5 were already advertised, among them the three largest dam contracts.
16. Defence is not closed: the Danish defence purchasing agency publishes each January one line per planned purchase with the tender year and a value band. Of 360 lines in the 2024 and 2025 plans, 80 were followed by a tender naming the same purchase (46 within 12 months, median 312 days), against 22 with such a tender in the year before; the plan had named 46 of the agency's 117 new tender procedures of the following 12 months. There is no shared number, so the join is by name, read by hand.
17. Watch the display step, not the final approval, also outside Finland. On complete lists for German rail, Dutch water boards and German power lines the final decision comes when the tender is often already out (German grid: 2 of 34 followed, 16 of 34 already out), while the earlier step, when the draft goes on public display, leads: German power-line sections 13 of 29 followed within 12 months against 75 of 484 for other sections (median 127 days), Dutch water board draft plans 12 of 116 against 26 of 580 (median 122 days).
18. "Start the procurement" is not always only days ahead: it depends on the body. In Finland that board item came 5 to 18 days before the notice. In the City of Stockholm traffic committee 37 of 43 such decisions were followed by the named tender within 12 months, a median 117 days ahead (1 of 42 had it in the year before); in Region Stockholm's transport committee 20 of 31, 56 days. In Stockholm's social, elderly-care and labour-market committees the same item is followed within about a week. So the lead is a property of the committee, and it has to be measured per committee.
19. The owner's board says yes before the parliament pays. For Norwegian hospital buildings the regional health authority's approval of the concept report was followed by a named tender in 5 of 9 projects within 12 months and 9 of 9 within 24 (0 of 8 in the year before, median 306 days); the state budget loan line for the same projects came when the tender was already out in 4 of 10. Licences are a different matter: of 150 grid licences to Norwegian regional grid companies none was followed by a named tender within 12 months.
20. Where the buyer announces the date itself, the date can be checked. The US Department of Homeland Security forecast gave a planned solicitation date for every planned contract. For Coast Guard cutter repairs, 105 of 274 forecast lines were followed by the solicitation naming the same cutter, repair type and fiscal year (18 were already out), a median 186 days after the line was first seen; the real date was a median 27 days after the announced one and within 90 days in 79 of 105. For the other 3,174 lines only 101 could be tied to a solicitation by title, and those came a median 103 days late: orders on existing contracts are never advertised.
21. The lender says yes late. The European Investment Bank publishes each project the day its appraisal starts, with the buyer and the object. Of 22 projects of public buyers that name an object, 12 had the tender for it out or awarded before that day and only 4 got their first tender after it (median 257 days); two of those four tenders came out at or before the loan signature. A lender page is a good description of a project and a poor early warning.
22. The planner's yes is the best all-round lead where it is published with a number. Five buyer calendars were dated by old copies and joined to the later notice: Rijkswaterstaat 58 of 224 lines within 12 months (6 before), Dutch state buildings 38 of 133 (5 before), Trafikverket 216 of 1,384 (71 before), Norwegian medicine tenders 18 of 23 (0 before), Norwegian road contracts 10 of 25 (1 before); leads of 190 to 315 days. The buyer's own certainty label is the filter: Trafikverket "Decided" lines 133 of 516 against 15 of 400 for "Very preliminary"; Dutch building lines marked sure 20 of 36. Dates slip late, not early: a median 16 days (Trafikverket) to 69 days past the quarter (Dutch buildings).
23. A grant list is early only where the project cannot start without the money. The EU's lists of transport projects selected for a grant name beneficiary, object and amount. Of 53 projects of public buyers in three lists, 23 had a new tender naming the object in the 12 months after the list and 21 in the 12 months before: no lift. The list was the first public trace for 10 (median 210.5 days ahead): study and planning grants (5 of 7) and small ports' shore power. For the works grants of the national rail builders it was never first (0 of 17); the buyer applies for a purchase it has already started.
24. A buyer's forecast is a lead under two conditions: its date is still ahead, and the line carries a code the tender repeats. Six more United States agency forecasts were dated by archived copies. Federal-lands road projects carry a project code: 17 of 35 forward lines got their solicitation within 12 months (median 108 days, a median 4 days after the announced quarter), against 17 of 177 stale lines. Without a code the same department's other lines tie to a tender by name in fewer than 2 of 100 cases, NASA in 19 of 439, State in 6 of 834, Education in 2 of 307. The Energy list is no forecast at all: it lists running contracts, and 94 of its lines already had their solicitation out against 19 followed.
25. In the United States the environmental review brackets a federal building project with two dated notices in the Federal Register, and only the first is early. The notice that the review starts: of 35 such notices of federal builders (October 2018 to mid 2024), 18 were followed by a first solicitation naming the facility, a median 631.5 days later; 12 had one within 24 months after against 2 in the 24 months before. The record of decision that ends the review is no lead: of 27 decisions, 12 projects were already under tender before it, a new tender came within 12 months after 8 and within 12 months before 9. Of 14 projects with both notices and a tender, 9 were tendered before the decision. The buyer tenders while the review is still running. A first measurement on a tender extract that was thin before October 2022 had read 14 of 25 and none before; the full archive corrected it.
26. A list is a signal only from the day it is public. The member states' lists of EU-funded projects print a project start date, and counted from that date they look early (North Rhine-Westphalia municipalities: 22 of 125 after, 5 before). Counted from the day the line was provably public they lag: Sachsen-Anhalt 6 of 303 after and 16 before, Portugal 67 of 1,968 after and 60 before; the printed start is a median 277 and 219 days before the line appears. What holds up is the funder's dated decision notice (one Finnish regional council: 7 of 73 within 24 months, 2 before, median 289 days) and Portuguese water and waste utilities (15 of 82 after, 7 before). The 385 pairs dated only by a printed start date are kept out of the pairs file.
27. An outside reviewer's yes is public late. Norway makes every large state project pass an external quality assurance (KS2) before parliament votes the money, and one public list carries all reports with their upload dates. But the public, redacted report is released months after it is written, and by then the client's advisers are often already bought: of 17 projects, 7 had a tender naming the project within 12 months after the upload, 5 had one before it; for projects from 2024 on it is 5 of 10 after against 3 of 10 before. Where it does lead is state road projects: the works tender came 24 and 46 days after the report was public, with nothing before. The concept review years earlier (KS1) names the project 1 to 2 years ahead but only 3 of 19 concepts have reached a tender so far.
28. A funder's yes for one building phase is no signal when the buyer never stops building. Bavaria publishes which hospital building phases its cabinet admits (1 to 5 years ahead) and which enter the yearly programme. Measured per hospital site, tenders are as common before as after: programme entry 18 of 32 after and 15 of 32 before, cabinet list 10 of 20 after and 12 of 20 before. Trade notices do not name the phase, and the design team is bought before the cabinet decides. The same kind of list works where the buyer buys once (electric buses, school broadband), not where it runs a permanent building site.
29. A grant that must come before the order is a clean signal for vehicles. German budget law forbids a municipality to start a subsidised purchase before the grant is decided. Hessen publishes each fire-vehicle grant the day it is handed over, with the vehicle type: 22 of 58 releases were followed within 12 months by a tender for that type from that municipality, 4 of 58 had one before; of the 2024 releases 16 of 26 are followed so far and none was tendered before. The same ministry's complete yearly list comes out after the grant year and is late (12 of 55 and 18 of 62 already tendered). For fire stations the same grant is no signal: the design is bought years earlier.
30. The fire-vehicle grant holds in a second state, and breaks where the funder stops publishing. Two Bavarian district governments (Unterfranken, Niederbayern) published one release per grant: 60 of 84 were followed within 12 months by a tender for that vehicle type from that municipality (median 153.5 days), 3 of 84 had one before; for engines above the EU threshold 58 of 73. Three releases on one day became one tender for three engines four months later. The releases of 2021 and 2022 give the same picture under a looser rule (any fire-vehicle tender of that municipality): 122 of 205 after, 24 of 205 before. But the releases end in mid-2024 and five of seven district governments never published them. The same kind of funder's road grants run the other way: Oberfranken announces them when building has begun (20 of 69 releases say so themselves).
31. A third state does not confirm it, so the grant gate has to be tested funder by funder. Rheinland-Pfalz also published one release per fire-vehicle grant (2020 and 2021): 9 of 22 grantees tendered a fire vehicle in the 12 months after, 9 of 22 in the 12 months before. 18 of the 22 grants were handed over in two December weeks. The same ministry's grants for named buildings run the same way (9 of 38 after, 8 of 38 before). The budget rule is national; the moment the funder goes public is not.
32. A planner's list can come from a third party that wants buyers to buy together. To pool fire-vehicle purchases, the Thüringen interior ministry publishes a table of which municipality, county or state office wants to tender which vehicle in which year. Of the 38 rows public by September 2024, 13 were followed within 24 months by a tender for that vehicle type from that body (median 323 days), 5 had one in the 12 months before. For rows planned for 2024 or 2025 it is 6 of 14 within 12 months against 2 of 14 before, and the state's own purchases (15 crew vans, 2 dive-unit vehicles, 22 crew vans, command vehicles) each came in the year the table gave. Small sample (38 rows), and the page keeps no history: the dates come from archived captures.
33. A funder's yes can sit between the tender and the award. In Bavaria a municipality may not award a school building contract before the grant is decided unless the district government consents to an early start; the Oberpfalz district government publishes each consent. Of the 8 projects above the EU works threshold, 7 had a tender naming the building within 12 months after the consent (median 112 days), but 5 already had one out before it: the main works are tendered first and the consent is fetched in time for the award. The signal is early only for the later trades (roofing, windows, lifts, sports floors, equipment), which followed in every one of the 7. Small sample (25 projects; the 17 below the threshold never reach TED).

## Four worked examples, both ends linked

1. A chain of yeses for one road (Finland, transport). Highway 12 between Uusikylä and Tillola.
   - 2024-06-26: the transport agency approves the road plan. https://vayliensuunnittelu.fi/s/mmv6/hyvaksymispaatos
   - 2024-09-23: the Government's budget proposal gives the agency the right to sign contracts for "Vt 12 Mankala–Tillola". https://budjetti.vm.fi/indox/sisalto.jsp?year=2025&lang=fi&maindoc=/2025/tae/hallituksenEsitys/hallituksenEsitys.xml&id=/2025/tae/hallituksenEsitys/YksityiskohtaisetPerustelut/31/10/77/77.html
   - 2025-02-25: first tender, construction management, 155 days after the budget line. https://ted.europa.eu/en/notice/-/detail/125737-2025
   - 2025-07-24: the works tender, 304 days after the budget line and 393 days after the plan approval. https://ted.europa.eu/en/notice/-/detail/483381-2025
2. A funder's list (Germany, vehicles). On 2026-02-24 the federal transport ministry published the list of 151 bus operators that get a grant for electric buses; the row for Rheinbahn says 75 buses. https://www.bmv.de/SharedDocs/DE/Anlage/K/presse/zuwendungsempfaenger-busse-und-infrastruktur-2025.pdf?__blob=publicationFile → 31 days later Rheinbahn published the tender "40 articulated and 35 solo battery buses" (40 + 35 = 75). https://ted.europa.eu/en/notice/-/detail/212909-2026
3. A regulator's approval (Finland, construction). On 2024-01-31 the transport agency approved the plan to rebuild road 92 at the Karigasniemi bridge. https://vayliensuunnittelu.fi/s/tm3b/hyvaksymispaatos → the works tender came 603 days later, on 2025-09-25. https://ted.europa.eu/en/notice/-/detail/626846-2025
4. A ministry's budget-year list (United States, health). By 2023-04-06 the Veterans Affairs budget volume listed "Correct Reusable Medical Equipment Storage", Columbia, Missouri, as number 13 of the maintenance projects approved for the 2024 budget year. http://web.archive.org/web/20230406032246/https://www.va.gov/budget/docs/summary/fy2024-va-budget-volume-iv-construction-long-range-capital-plan-and-appendix.pdf → the tender under the same name, with project number 589A4-24-101, came 806 days later, on 2025-06-20. https://sam.gov/opp/827d18b498b14982afee3cbb3b54454f/view

Pictures: img/gates_after_vs_before.png (all gates on one page), img/cases_timeline.png (seven verified cases on one time line, from the yes to the tender), img/de-ebus-grant-list-2025-page1-1.png (the bus grant list), img/us-va-fy2024-budget-year-maintenance-list-page-235.png (the Veterans Affairs list), img/us-milcon-c1-fy2025-page-mountain-home-cdc-211.png (the Pentagon list), all under /bulk2/runs/prompthack-viran/work/w3-gates-wide/.

## One verified pair in each of the ten sectors

Each row is one pair from the pairs file; both links were fetched live. The last column is the measured rate of that gate against its baseline (full row in the table below).

| Sector | Gate | The published yes | Date | Tender | Date | Days early | Gate: after; baseline |
|---|---|---|---|---|---|---|---|
| transport | 29 | Finland: the transport agency approves the road plan for Highway 12, Uusikylä to Tillola. https://vayliensuunnittelu.fi/s/mmv6/hyvaksymispaatos | 2024-06-26 | works tender for the same stretch, TED 483381-2025. https://ted.europa.eu/en/notice/-/detail/483381-2025 | 2025-07-24 | 393 | 25 of 174 within 12 months; other dates 29 of 518 |
| vehicles | 111 | Germany (Bavaria): the district government releases the grant for a rescue fire engine to Gädheim. https://www.regierung.unterfranken.bayern.de/presse/pressemitteilungen/archiv/2023/099/index.html | 2023-05-30 | one tender for three engines, with two neighbours that got the same grant the same day, TED 580796-2023. https://ted.europa.eu/en/notice/-/detail/580796-2023 | 2023-09-27 | 120 | 60 of 84 within 12 months; 3 of 84 before |
| construction | 50 | Germany: the Bundestag budget committee list names the sports hall in Warberg (Samtgemeinde Nord-Elm). https://web.archive.org/web/20221219091553/https://www.bmwsb.bund.de/SharedDocs/downloads/Webs/BMWSB/DE/veroeffentlichungen/pm-kurzmeldung/projektliste-sjk-2022.pdf | 2022-12-16 | tender for the design of the replacement hall, TED 494548-2023. https://ted.europa.eu/en/notice/-/detail/494548-2023 | 2023-08-14 | 241 | 2022 round 81 of 148 so far; 2023 round 21 of 68 within 437 days against 4 of 68 before |
| health | 76 | Norway: the regional health authority board approves the concept for the emergency building at Sørlandet Hospital. https://www.helse-sorost.no/4ac408/siteassets/documents/styret/styremoter/2023/1122/134-2023-sorlandet-sykehus-hf---konseptfase-for-akuttbygg-kristiansand.pdf | 2023-11-22 | turnkey contract for that building, TED 518494-2024. https://ted.europa.eu/en/notice/-/detail/518494-2024 | 2024-08-29 | 281 | 5 of 9 within 12 months, 9 of 9 within 24; 0 of 8 before |
| IT | 53 | Germany (Bavaria): the broadband funding register shows the market consultation of Neuhof a.d. Zenn. http://web.archive.org/web/20231002021502/https://www.schnelles-internet.bayern.de/ext_data/BBZ_Veroff_Links_GigabitTable.html | 2023-10-02 | tender for the network operator, TED 256586-2024. https://ted.europa.eu/en/notice/-/detail/256586-2024 | 2024-04-30 | 211 | 250 of 619 so far; 147 of 762 without a fresh consultation |
| energy | 43 | Denmark: the state grid company's project list moves the 132 kV line Lolland and South Zealand phase 2 to "under establishment". https://www.energinet.dk/media/oa2n0acw/lup22-appendiks-h-projektliste-el-842392411.pdf | 2022-05-24 | tender for the submarine and land cable of that line, TED 509782-2023. https://ted.europa.eu/en/notice/-/detail/509782-2023 | 2023-08-23 | 456 | 10 of 78 within 24 months; "possible projects" 0 of 82 |
| defence | 12 | United States: the Pentagon budget list names the Parachute Survival Training Facility at Joint Base Lewis-McChord. https://web.archive.org/web/20240311210124/https://comptroller.defense.gov/Portals/45/Documents/defbudget/FY2025/FY2025_c1.pdf | 2024-03-11 | pre-solicitation notice under the same name, SAM.gov. https://sam.gov/opp/f8adfaa47300484ba690ef2a1584e7e3/view | 2024-07-19 | 130 | 26 of 132 within 12 months; 5 of 132 before |
| water | 31 | Finland: the regional state agency grants the permit for a fishway at the Saarikoski dam, Iisalmi. https://ytietopalvelu.lvv.fi/fi-FI/lupa/asia/2241251 | 2023-02-08 | works tender for the fishway, Hilma. https://www.hankintailmoitukset.fi/fi/public/procurement/93412/notice/138788/overview | 2023-10-20 | 254 | 12 of 393 within 12 months; 3 of 1,965 on other dates |
| education | 4 | Finland: the Rovaniemi board approves the needs assessment for the Neljäntuuli school. https://rovaniemi.cloudnc.fi/fi-FI/content/199476/23430 | 2023-06-15 | design-and-build tender for the school, TED 39673-2024. https://ted.europa.eu/en/notice/-/detail/39673-2024 | 2024-01-19 | 218 | 35 of 210 within 730 days; 18 of 204 before |
| other | 25 | Estonia: the state shared service centre's plan for 2026 lists fish stock surveys of Lake Peipus for 2027 to 2029. https://pilv.rtk.ee/s/8aSQfM5F9ZC2Pji | 2026-03-10 | tender with the same title, TED 571769-2026. https://ted.europa.eu/en/notice/-/detail/571769-2026 | 2026-08-18 | 161 | above the EU threshold 17 of 127; 8 of 127 before |

## All gates measured

| # | Gate (who says yes) | Country | Sector | Signals | Followed by a tender | Median lead | Baseline (same search before the yes) | Verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | Parliament budget line authorising one named road, rail or fairway project | Finland | transport, construction | 37 projects | 30 of 37 so far (81%); 20 of 37 within 365 days | 204 days to first tender; 393 days to first works tender (n=21) | 5 of 37 | WORKS |
| 2 | City board approves "procurement principles and terms" | Finland (Helsinki) | health, social, IT, vehicles, all | 70 approvals | 53 of 70 (76%) within 365 days, floor; 12 by exact case number | 9 days | 9 of 75 (12%) | WORKS, short |
| 3 | Board decides to start a procurement or approves the tender request | Finland (18 municipal and county systems) | health, social, construction, vehicles | 67 decisions | 23 of 67 (34%) within 365 days, floor | 15 days | 7 of 79 (9%) | WORKS, short |
| 4 | Board approves a building's needs assessment or project plan | Finland (16 municipal and county systems outside Helsinki) | construction, education, health | 210 decisions | 35 of 210 (17%) works tender within 730 days, floor | 261 days | 18 of 204 (9%) | WEAK but early |
| 5 | City board or council approves a building project plan | Finland (Helsinki) | construction, education | 126 approvals | 24 of 126 (19%) works tender within 365 days | 147.5 days | 23 of 135 (17%) | NOT EARLY: tender as often before as after |
| 6 | Construction act for one named project (Folketing) | Denmark | transport, construction, energy | 13 projects | 12 of 13 so far; 10 of 13 within 12 months | 171 days any call; 453 days first works call (n=8) | 4 of 13 any call (all surveys or consultancy); works 0 of 13 | WORKS |
| 7 | Government list "may be prepared for construction start" | Sweden | transport | 11 objects | works call 4 of 11 so far; 1 of 11 within 12 months | 539 days (n=4) | 0 of 11 | WORKS, slow |
| 8 | Government list "may start construction" | Sweden | transport | 25 objects | works call 9 of 25 | 232.5 days (n=8) | 9 of 25 | NOT EARLY |
| 9 | Storting vote on one named state road project | Norway | transport | 7 projects | 7 of 7 any call; works 6 of 7 | 121 days | 1 of 7 | WORKS, short lead |
| 10 | Finance Committee spending document (aktstykke) | Denmark | defence, IT, construction, education | 46 | 3 of 46 | 272 days (n=3) | 7 of 46, plus 5 already bought | MOSTLY DEAD |
| 11 | Regional committee decision before a bus-traffic tender | Sweden | vehicles, transport | 7 contract areas | forward rate not measured | 68 days (n=4) | decision came after the tender in 3 of 7 | WEAK, short |
| 12 | Pentagon budget list (C-1) names a construction project at a named base | United States | defence, construction, energy | 132 projects (FY2025 list) | 26 of 132 (20%) within 12 months; 39 of 132 (30%) within 24 months | 338 days | 5 of 132 (4%) in the 12 months before; 2 more had been tendered 13 and 23 months before the list and were removed after a recheck on the full archive; wrong-base placebo 3 of 132 | WORKS |
| 13 | Congress adds a construction project the Pentagon did not request (defence act table) | United States | defence, construction | 71 projects | 9 of 71 (13%) within 12 months; 13 of 71 (18%) within 24 months | 278 days (n=14) | 1 of 71 before; placebo 0 of 71 | WORKS, weaker |
| 14 | Congress adds design money only | United States | defence | 72 projects | 5 of 72 (7%) within 24 months | 938 days (n=6) | placebo 4 of 72 | DEAD inside 2 years |
| 15 | Interior Department repair-fund project list sent to Congress | United States | water, transport, construction | 137 projects | 15 of 137 (11%) within 24 months | 540 days | 3 of 137 before; 1 more was a bridge first tendered in 2020, removed after a recheck on the full archive; placebo 0 of 137 | WORKS, slow, low coverage |
| 16 | County court approves "scheduled for advertisement" (Harris County, Texas) | United States | all | 438 job numbers | 434 of 438 (99%) by exact job number | 18 days to bid closing | not applicable (exact number) | DEAD as early warning: same fortnight |
| 17 | City budget office gives a capital project its ID (New York City capital plan) | United States | water, transport, construction | 495 new IDs (three agencies that print the ID) | 62 of 495 (13%) within 24 months; water and sewer 32 of 154 (21%) | 392 days | 38 of 1,087 (3%) for IDs already years in the plan | WORKS, exact ID |
| 18 | Board approves a needs assessment, project plan or street plan (replication in 62 more decision systems) | Finland (Espoo, Kuopio, Salo, Sipoo and 58 others) | construction, education, water | 318 decisions | 39 of 318 (12%) works tender within 730 days, read by hand | 193 days | 18 of 491 (4%) | WORKS, same size as gate 4 |
| 19 | Board item that starts a tendering (same 62 systems, mostly small municipalities) | Finland | all | 216 items | 16 of 216 (7%) within 365 days | 35.5 days | 37 of 256 (14%) | NOT EARLY: the item is usually the award |
| 20 | Transport authority board starts a numbered bus tender round | Finland (Helsinki region) | vehicles | 9 decisions | 8 of 9; 4 by exact round number | 4.5 days | 0 of 9 | WORKS, days only |
| 21 | Water utility board approves a water or sewer project plan | Finland (Helsinki region) | water | 36 plans | 5 of 36 so far; 2 of 20 within 365 days | 147 days (n=5) | tender first for 2 of 36 | WEAK: most works go into city street contracts |
| 22 | City council decision paper approves the need, the planning or the construction of a named project | Germany (Cologne, Münster, Bochum) | construction, education, transport | 406 papers | 29 of 406 (7%) EU tender within 365 days, read by hand (45 by script); Cologne 18 of 214, Münster 7 of 108, Bochum 4 of 84 | 185, 142 and 115 days | other decision papers of the same councils: 118 of 4,190 (3%) by script | WORKS, low coverage (EU-level tenders only) |
| 23 | Council or water board votes a credit for a named project | Netherlands | construction, education, water, vehicles | 1,409 decisions | 41 of 1,409 (3%) within 365 days, read by hand | 149 days | on the 904 from 2024 on: 32 with a tender after, 26 with one in the year before | WEAK: almost as often after the tender. Preparation and investment credits lead; execution credits follow |
| 24 | Defence investment centre's own procurement plan, rows marked "upcoming" | Estonia | defence | 93 rows | 11 of 93 (12%) within 365 days | 115 days | the same rows matched in the year before: 9 of 93 | WEAK: barely above baseline, many rows are yearly buys |
| 25 | State shared service centre's procurement plan for 2026 | Estonia | IT, education, other | 357 rows | 25 of 357 (7%) in 8.5 months; rows above the EU threshold 17 of 127 (13%) | 66 days | 15 of 357 before; above threshold 8 of 127 | WORKS for large rows; signal date weak (file time) |
| 26 | Defence ministry letter to parliament on a project phase | Netherlands | defence | about 44 projects | 4 (9%) | 158 to 403 days | not measured | MOSTLY DEAD: bought government to government |
| 27 | State ICT review board publishes its advice on a large ICT project | Netherlands | IT | 48 advices | 2 of 48 (4%) within 365 days | 31 and 193 days | tender already out in the year before for 7 of 47 | DEAD: the review comes after the tender, or the buy goes through frameworks |
| 28 | Federal ministry publishes the list of bus operators that get a grant for electric or hydrogen buses | Germany | vehicles, energy | 151 recipients (1,887 buses) | 71 of 151 (47%) tender for such buses within 276 days; 33 with the same bus count in the title | 125 days | 19 of 151 (13%) in the 276 days before; other German bus buyers 75 of 322 after, 46 before | WORKS: a dated list of named buyers with quantity and budget |
| 29 | Transport agency approves a road or rail plan (the plan becomes legally buildable) | Finland | construction | 174 approvals (12 months), 97 (24 months) | 25 of 174 (14%) works tender within 12 months; 26 of 97 (27%) within 24 months; kept after reading 15 of 25 and 18 of 26 | 160 days (12 months), 224 days (24 months) | same search on other dates: 29 of 518 (6%) and 30 of 289 (10%); tender already out before for 9 of 118 | WORKS: the regulator's yes is 5 to 7 months ahead of the works tender |
| 30 | Road or rail plan put on public display | Finland | construction | 188 (12 months), 114 (24 months) | 18 of 188 (10%); 22 of 114 (19%) within 24 months | 231 days (24 months) | 30 of 564 (5%); 38 of 342 (11%) | WORKS, weaker than the approval |
| 31 | Regional state agency grants a water permit (bridge, dredging, pipeline, water intake) | Finland | water, construction | 393 permits (12 months), 252 (24 months) | 12 of 393 (3%); 14 of 252 (6%) within 24 months | 167 and 210 days | 3 of 1,965 and 3 of 1,260 (0.2%); tender already out before for 5 of 256 | WORKS but rare: most permits go to private applicants; floor |
| 32 | Regional state agency grants an environmental permit (treatment plant, waste site) | Finland | water, energy | 156 permits (24 months) | 9 of 156 (6%); only 3 of 9 kept after reading | not measured on the cleaned 3 | 1 of 780 | WEAK |
| 33 | Veterans Affairs investment board puts a hospital project on the budget-year list sent to Congress | United States | health | 486 projects (budgets 2023 and 2024) | 46 of 486 (9.5%) tendered under the same name so far; 38 kept after reading; 14 within 24 months | 1,034 days | projects only on the future-year list: 82 of 2,553 (3.2%); rows on the list without money: 2 of 111 | WORKS but slow: a three-year watchlist; floor |
| 34 | Ministry of Education and Culture puts a municipal sports hall or pool into its four-year financing plan | Finland | education, construction | 63 municipal projects (plans of Dec 2022 and Dec 2023) | 17 of 63 (27%) within 12 months; 23 of 63 (37%) within 24 months | 113 days (12 months), 217 days (24 months) | 3 of 29 in the year before; same facility words in another municipality 8 of 189 (4%) | WORKS: the plan comes before design and works; floor |
| 35 | Same ministry's yearly list of grants paid for sports facilities | Finland | education, construction | 52 grants | 14 of 52 within 12 months | 107 days | 15 of 31 in the year before; the tender came first for 25 of 34 matched grants | DEAD: the grant arrives after the tender |
| 36 | Wellbeing-county council adopts its investment plan: named devices, vehicles and IT systems | Finland | health, vehicles, IT | 68 plan rows (5 counties) | 15 of 68 (22%) same-class tender by the same county within 12 months; 18 of 54 within 24 months | 116 days (12 months), 340 days (24 months) | 5 of 33 (15%) in the year before; other counties 31 of 340 (9%) | WORKS, small lift; names the exact device a year ahead |
| 37 | Same plan, named buildings | Finland | health, construction | 38 rows (24 months) | 6 of 38 (16%) within 24 months; 2 of 53 within 12 months | 516 days | 2 of 26 before | SLOW: 1.5 to 2.5 years to the works tender |
| 38 | Government Finance Committee approves a lease for a state building to be built or renovated | Finland | construction | 52 decisions | 12 of 52 (23%) within 12 months | 121 days | 9 of 28 (32%) in the year before; tender first for 22 of 33 matched | NOT EARLY in most cases: the state landlord tenders subject to the committee's yes |
| 39 | Government Finance Committee approves a defence purchase | Finland | defence | 39 decisions | 0 of 39 announce a competition still to come | none | not applicable | DEAD: the supplier is already chosen |
| 40 | Government Finance Committee commits energy-investment aid to a public utility | Finland | energy | 6 commitments to buyers that must tender (of 28) | 3 of 6 within 12 months; 4 of 6 within 24 months | 50 days | not measured | WORKS but tiny: 22 of 28 go to private firms |
| 41 | Transport agency grants state aid to a named municipal street project (walking and cycling programme) | Finland | construction, transport | 78 street projects (3 rounds) | 16 of 78 (21%) within 12 months; 25 of 78 (32%) within 24 months; 21 of 25 kept after reading | 173 days (12 months), 215 days (24 months) | 3 of 21 in the year before; same street name in another municipality 1 of 234 | WORKS: a dated funder list of named streets |
| 42 | Transport infrastructure agency lists a road project in its eight-year investment programme | Finland | construction, transport | 127 road projects | 14 of 127 within 12 months; 28 of 127 (22%) within 24 months | 359 days (24 months) | 9 of 75 (12%) in the 24 months before; other road number 1 of 381 | SLOW and weak: design first, works 2 to 3.5 years later |
| 43 | State grid company's project list moves a line or station to "under establishment" (final approval obtained) | Denmark | energy | 78 list lines (list of May 2022) | 10 of 78 within 24 months; 14 of 78 so far (12 projects) | 425 days | "possible projects" on the same list: 0 of 82 within 24 months | WORKS for the large projects; small ones go through frameworks; floor |
| 44 | Minister reports a grid project above DKK 1 billion to the parliament committee | Denmark | energy | 12 projects | 5 of 12 within 12 months; 3 of 8 within 24 months (older cohort) | 235 days (8 projects) | no placebo built; 0 of 2 withdrawn or paused applications had a tender; tender already out for 1 of 8 | WORKS, small numbers |
| 45 | State IT council status report lists a project for the first time | Denmark | IT | 41 projects | 2 of 41 within 12 months; 6 of 41 so far | 452 days | 5 of 41 had the tender in the year BEFORE | DEAD: the report lags the purchase |
| 46 | Digitalisation agency awards co-financing to a state IT project | Norway | IT | 25 projects | 2 of 25 within 12 months | 67 and 166 days | not measured; tender before the page date for 2 of 25 | WEAK: most are built in-house or through frameworks |
| 47 | Technology Modernization Fund board grants money to a federal agency IT project | United States | IT | 46 investments | 1 of 46, by subject match only; 4 more had only market-research notices | 245 days (one case) | not measured; 0 of 46 tenders before | DEAD: no tender notice names the fund or the investment |
| 48 | State fire protection fund grants money for public warning sirens to a county rescue service | Finland | other (civil protection) | 26 grants (3 rounds) | 10 of 26 (38%) siren tender within 12 months; 9 kept after reading | 111 days | 4 of 23 in the year before; rescue services without a grant 2 of 19 | WORKS, small niche: 17 siren tenders in the whole country in five years |
| 49 | Two committees of Congress approve a lease prospectus (veterans clinics; federal offices) | United States | health, other | 38 clinic leases; 32 office leases | clinics: 13 of 38 (34%) request for lease proposals within 12 months, 18 of 34 (53%) within 24 months; offices: 7 of 32 found (floor) | clinics 197 days; offices 349 days | clinics: 3 of 38 in the 12 months before; the square-footage join matched another state for 0 of 53 projects | WORKS for clinic leases; in the 2023 batch the department's own advert was earlier for 10 of 15 |
| 50 | Bundestag budget committee list of sports, youth and culture buildings to renovate (two rounds) | Germany | construction | 148 projects (2022 round); 68 (2023 round) | 81 of 148 (55%) and 38 of 68 (56%) so far, read by hand; 2023 round: 21 of 68 within 437 days | 473 and 353 days | 4 of 68 in the 437 days before; projects not yet approved 4 of 68 against 35 of 148 approved | WORKS: grants of EUR 1 million or more 116 of 193; under EUR 1 million 3 of 23 (below the EU threshold) |
| 51 | Same committee, sports facility list of 2026 | Germany | construction | 314 projects, list 218 days old | 14 of 314 (4%) | 98 days | 4 of 314 in the 218 days before | WEAK so far: 232 of 314 grants are under EUR 1 million; too young |
| 52 | Same committee, climate adaptation list (parks, streams, squares) | Germany | construction, water | 53 projects | 11 of 53 (21%) so far; 4 of 53 within 521 days | 532 days | 2 of 53 in the 521 days before | WORKS, slow and thin |
| 53 | Bavarian broadband funding register shows a municipality's market consultation (the step the funder requires before a subsidised network tender) | Germany | IT (telecom networks) | 695 municipalities | 266 of 695 (38%) so far; 2023 signals 250 of 619 (40%); within 365 days 44 of 619 | 556 days from the first archived copy of the register (612 from the stated date) | municipalities in the register without a fresh consultation 147 of 762 (19%); tender first for 13 of 695 | WORKS, slow. The grant decision step comes after the tender in 658 of 658 |
| 54 | State education ministry's yearly school building grant list | Germany (Baden-Württemberg) | education | 128 projects (2024 list); 199 (2025 list) | 28 of 128; 42 of 199 (automatic rule) | 150 days | 31 of 128 before; 45 of 199 before | DEAD as timing: the state pays when the school is already being built |
| 55 | Bavarian cabinet admits a hospital building project to the yearly programme | Germany (Bavaria) | health | 33 projects | 10 of 33 in the mirrored window | 184 days | 12 of 33 before | DEAD as timing: planners are hired before the list |
| 56 | Environment agency climate investment grants to public bodies (SEK 1 million or more) | Sweden | energy | 21 grants | 3 of 21 | not measured (3 cases) | 2 of 21 before | DEAD on TED: grants small, large ones go to private firms, list public months after the decision |
| 57 | Army Corps of Engineers yearly work plan: a line says a contract will be awarded or construction started | United States | water | 43 such lines in three yearly lists (255 lines in all) | 12 of 43 first advert after the list (8 of 43 within 12 months); by project name 36 of 109 within 12 months | 223 days (12 cases) | 5 of 43 advert already out; by project name 35 of 109 in the 12 months before | WEAK: good account list; as timing only line by line, and the largest contracts are advertised before the list |
| 58 | Defence purchasing agency's yearly acquisition plan names the purchase and the tender year | Denmark | defence | 360 lines in two yearly plans (188 and 172) | 80 of 360 followed by a named tender (46 within 12 months); lines planned for the plan year 40 of 226 within 12 months, later years 6 of 134 | 312 days (80 cases); 174.5 days for the 46 within 12 months | 22 of 360 had the tender in the 12 months before | WORKS: twice as often after as before, and it names 46 of the agency's 117 new tenders of the next 12 months; one tender in three comes a year or more later than the plan said |
| 59 | Railway authority (Eisenbahn-Bundesamt) plan approval decision for a named rail project | Germany | transport | 916 decisions (12-month cohort) | 34 of 916 followed by the rail company's works tender for the same project (24 months: 25 of 591) | 171.5 days | 46 of 916 had the tender out before the decision; automatic rule 64 of 916 against 282 of 4,580 for another project on the same date | WEAK: not a leading signal, the tender is out before the decision at least as often as after |
| 60 | Same authority, public display notice (the step before the decision) | Germany | transport | 133 notices (12 months), 104 (24 months) | 5 of 133 within 12 months; 11 of 104 within 24 months | 81 days (12 months); 485 days (24 months) | 1 of 133 tender already out; automatic rule 14 of 104 against 76 of 520 for another project | EARLY but thin: almost never late, but not above baseline, and the list thins out after 2024 |
| 61 | Water board puts a draft project plan on public display | Netherlands | water | 116 draft plans | 11 of 116 followed by the board's works tender within 12 months (11 of 103 within 24) | 122 days | 2 of 116 tender already out; automatic rule 12 of 116 against 26 of 580 for another plan of the same board | WORKS for regional water works (pumping stations, stream re-profiling); fails for the big dike programmes |
| 62 | Water board adopts the project plan | Netherlands | water | 314 adopted plans | 7 of 314 within 12 months (7 of 297 within 24) | 97 days | 7 of 314 tender already out; automatic rule 19 of 297 against 83 of 1,485 | LATE: as many tenders before as after |
| 63 | Grid regulator (Bundesnetzagentur) puts the plan documents of a power-line section on public display | Germany | energy | 29 sections | 13 of 29 followed within 12 months by a tender of the grid operator naming the section (14 of 26 within 24) | 127 days | 8 of 29 tender already out; 75 of 484 for the other sections of the same operator | WORKS for TenneT and 50Hertz, three times the baseline; mostly site services, line works only at 50Hertz; nothing joinable at TransnetBW and Amprion |
| 64 | Grid regulator's plan approval decision for the section | Germany | energy | 34 sections | 2 of 34 within 12 months (2 of 16 within 24) | 70.5 days | 16 of 34 tender already out; 68 of 569 for other sections | DEAD as a leading signal: the tender is out before the decision eight times as often as after |
| 65 | State route decision published in the government gazette | Netherlands | transport | 6 decisions | 1 of 6 | 39 days (one case) | 1 of 6 tender already out; baseline not measured | TOO FEW: about two a year; a watch list, not a rate |
| 66 | Federal motorway office plan approvals and screening findings | Germany | transport | 4 plan approval decisions (34 procedures on the list) | works tender 0 of 4; design tender 1 of 4; 2 screening findings followed by the works tender | 286 days (decision, one case); 266 and 339 days (screening) | 1 tender seen before the decision; baseline not measured | TOO SMALL AND YOUNG: the office took over in 2021 |
| 67 | Committee decides to start a named procurement ("Upphandling" item) in a body that buys works and transport | Sweden (City of Stockholm traffic committee; Region Stockholm transport committee) | transport, construction | 62 and 31 decisions | 37 of 43 and 20 of 31 followed within 12 months by the tender naming the same contract | 117 and 56 days | 1 of 42 and 0 of 17 had the tender in the 12 months before | WORKS: the same step that gives only days in Finland gives two to four months here; the tender came first in 1 of 51 and 0 of 21 matched cases |
| 68 | Same item in other City of Stockholm bodies | Sweden | education, water, other | schools 16, culture 19, water and waste company boards 16; social, elderly-care and labour-market committees 25, 15 and 9 | schools 8 of 11, culture 9 of 13, water and waste 9 of 16; social 11 of 20, elderly care 7 of 14, labour market 4 of 6 | 106, 41 and 158 days; social 7.5, elderly care 7.5, labour market 4.5 days | 1 of 11, 1 of 16, 3 of 11; eight service committees together 5 of 69 | WORKS for schools and water (months ahead); in the service committees true but NO LEAD, about a week. Lead depends on the body, so measure per committee |
| 69 | Committee direction decision and implementation decision for one named building or sports facility | Sweden (City of Stockholm property and sports committees) | construction | 58 direction decisions (property committee) | direction 5 of 41 within 12 months (7 of 23 within 24); implementation 8 of 39; sports committee, both steps, 5 of 39 | 231, 121 and 197 days | 0 of 41; 2 of 51; 1 of 56 | WEAK but early: a long-range watch list. Land development (0 of 47), street investments (2 of 33) and the school building company (0 of 20) are dead |
| 70 | Region's decisions on a hospital building (three steps) | Sweden (Region Stockholm) | health | 23 decisions | 8 of 21 within 12 months | 242 days | 4 of 17 in the 12 months before; the tender came first in 5 of 17 matched cases | WEAK: twice the baseline, one case in three already tendered |
| 71 | County committee item that starts a procurement, read from the national public-records portal (eInnsyn) | Norway (Vestland county) | transport | 17 items | 8 of 11 within 12 months | 80 days | 2 of 8 before; the tender came first in 3 of 10 matched cases | WORKS, small sample |
| 72 | Municipal council sets the cost frame of a building project | Norway (Fredrikstad) | construction | 16 decisions | 4 of 9 within 12 months | 200 days | 2 of 16 before | WEAK, small sample. The earlier steps are dead: "forprosjekt" 1 of 53, "konseptvalg" 1 of 43 |
| 73 | City committee item "Udbud af ..." (tendering of ...) | Denmark (Copenhagen) | other | 13 items | 3 of 4 within 12 months | 112 days | 0 of 10 before | WORKS, very small sample; "Projektforslag" street projects 1 of 9 |
| 74 | Grid operator files the plan documents of a power-line section with the regulator (the step just before the public display of row 63) | Germany | energy | 18 sections | 7 of 18 followed within 12 months by a tender naming the section; 10 of 18 later | 227 days (10 cases) | same sections, equal window before: 0 of 15, against 5 of 15 after | WORKS for TenneT and 50Hertz: a second, independent count of gate 63, about seven weeks earlier. The application step is too early (4 of 50), the corridor decision about four years early (0 of 6) |
| 75 | Grid regulator approves the hydrogen core network: 110 named pipeline measures of seven operators (22 October 2024) | Germany | energy | 110 measures | 8 of 110 named tender within 12 months, 14 of 110 within 24; new-build lines due by 2028: 9 of 18 | 309 days (14 cases) | 5 of 110 in the 12 months before | WORKS only for new-build lines due soon; four of the operators have no notices in the mirror |
| 76 | Regional health authority board approves the concept report of a hospital building | Norway | health | 9 projects | 5 of 9 named tender within 12 months, 9 of 9 within 24 | 306 days | 0 of 8 in the 12 months before; an earlier design tender in 2 of 9 | WORKS, small numbers: every approved project was tendered within two years |
| 77 | State budget loan line for the same hospital projects | Norway | health | 10 loan lines | 4 of 10 followed within 12 months | 148 days (5 cases) | 4 of 10 tender already out | DEAD as an early signal: the owner's board (row 76) says yes before the parliament pays |
| 78 | Energy regulator grants a grid licence to a regional grid company | Norway | energy | 150 licences | 0 of 150 followed by a named tender within 12 months; 2 of 150 later | 624 days (8 cases, counted from the tender side) | not built: no named tender in either window | DEAD in bulk: regional grid companies do not name the licensed line in TED notices |
| 79 | The department's own forecast of planned contracts names a Coast Guard cutter repair (dry dock or dockside) with the planned solicitation date | United States | defence | 274 forecast lines (cutter, repair type, fiscal year) in six archived copies, April 2023 to June 2025 | 105 of 274 followed by the solicitation naming the same cutter, type and year (104 within 12 months); lines whose announced date was still ahead: 99 of 223 | 186 days | 18 of 274 solicitation already out; the neighbouring fiscal year that was not forecast: 21 of 281 against 112 of 238 | WORKS: the forecast had named 113 of the 207 cutter repair solicitations of the period; the real date is a median 27 days after the announced one, 79 of 105 within 90 days |
| 80 | Same forecast, all other lines (IT, construction, services, aircraft and boat parts) | United States | IT, construction, defence, other | 3,174 lines | 101 followed by a solicitation naming the same requirement, after reading all 133 automatic matches by hand (85 within 12 months); new contracts of their own 78 of 1,235, orders on existing contract vehicles 23 of 1,939 | 149 days | automatic rule, not read by hand: 68 of 3,174 had the solicitation in the 12 months before (133 after); announced date still ahead: 77 after against 21 before of 1,614 | WEAK by title: orders on existing contract vehicles are never advertised and titles change; real date a median 103 days after the announced one. Use the forecast line itself as the lead |
| 81 | Lender: project put under appraisal on the European Investment Bank project list | Germany, Finland, Sweden, Denmark, Estonia, Netherlands | transport, vehicles, energy, education, health, water | 35 projects of identifiable public buyers; 22 name an object | 4 of 22 followed by the first tender for the named object (3 within 12 months) | 257 days (4 pairs) | 12 of 22 had the tender for the named object out or awarded before the release; 6 of 22 none in the mirror; 13 programme loans not measurable | NOT EARLY for most: the lender is asked when the project is mature. Leads only for a later named part (third campus, works after design). The signature is no lead: 2 of 4 tenders came at or before it |
| 82 | Buyer's tender calendar: Rijkswaterstaat purchasing plan, joined by the 8-digit case number | Netherlands | transport, water | 224 lines in 3 dated editions | 58 of 224 within 12 months (75 so far); lines marked European procedure 55 of 143 | 210 days | 6 of 224 had the notice in the 12 months before | WORKS, exact number: 33 of 74 inside the announced quarter, the late ones a median 68 days past it |
| 83 | Buyer's tender calendar: Dutch state property agency building plan (incl. defence estates), joined by project number and stage | Netherlands | construction, defence | 133 lines in 4 editions | 38 of 133 within 12 months (64 so far); lines labelled "sure" or "fairly sure" 20 of 36 | 315 days | 5 of 133 before | WORKS, exact number; treat the quarter as "not before" (35 of 58 later, median 69 days) |
| 84 | Buyer's tender calendar: Trafikverket procurement time plan, joined by near-identical title read by hand | Sweden | transport | 1,384 lines in 4 archived copies | 216 of 1,384 within 12 months (290 so far); status "Decided" 133 of 516, "Preliminary" 52 of 407, "Very preliminary" 15 of 400 | 190.5 days | automatic rule: 71 lines had the notice in the 12 months before (259 after) | WORKS for "Decided" lines: the notice comes a median 16 days after the announced month |
| 85 | Buyer's tender calendar: Norwegian hospital purchasing body's plan for medicine tenders, joined by tender number | Norway | health | 23 lines with the date still ahead (one edition) | 18 of 23 within 12 months (19 so far) | 195 days | 0 of 23 before | WORKS, the most exact calendar measured: 11 of 19 within 7 days of the announced date. One edition only |
| 86 | Buyer's tender calendar: Norwegian road administration's yearly list of contracts to be advertised | Norway | transport | 25 lines (2025 list) and 9 (2024 list) | 10 of 25 and 5 of 9 within 12 months; contracts of NOK 100 million or more 7 of 10 | 260 days | 1 of 25 and 0 of 9 before | WORKS for the large contracts; the announced month is not reliable |
| 87 | Funder: EU list of transport projects selected for a grant (Connecting Europe Facility, three lists 2023 to 2024) | Finland, Estonia, Germany, Netherlands, Denmark, Sweden | transport, energy, construction | 53 projects of public buyers in three lists | 23 of 53 with a new tender naming the object within 12 months; the list is the first trace for 10 of 53 (8 within 12 months) | 210.5 days (10 projects) | 21 of 53 in the 12 months before; 24 of 53 had a tender or award naming the object before the list; 19 of 53 none in the mirror | NOT EARLY as a general gate: big builders tender before the answer. WORKS for study and planning grants (5 of 7 first tendered after) and small ports; 0 of 17 for works grants of the national rail builders |
| 88 | Transportation department's forecast of planned contracts: a federal-lands road or bridge project, joined by the project code | United States | construction, transport | 244 coded lines in 13 archived copies (March 2023 to May 2025); 35 on the 2023 copies whose announced quarter was still ahead | 17 of 35 within 12 months (23 of 35 ever); all coded lines 39 of 244 within 12 months | 108 days | lines whose announced quarter was already over: 17 of 177 within 12 months and 48 already out; forward lines 2 of 35 already out | WORKS, exact code: one in two within a year, real date a median 4 days after the end of the announced quarter. The forecast had named 26 of the 65 coded road tenders of the following year |
| 89 | Same forecast, all other lines (aviation, highway headquarters, road safety, transit), joined by name | United States | transport, IT, other | 1,087 lines | 18 followed after reading by hand (14 within 12 months); announced quarter still ahead: 7 of 197 within 12 months | 162 days | 19 of 1,087 already out | WEAK by title: fewer than 2 in 100 lines can be tied to a later solicitation by name |
| 90 | NASA acquisition forecast, joined by name and contract acronym | United States | other, IT | 439 lines in two archived copies (2024, 2025) | 19 followed after reading (13 within 12 months); acronym lines with the quarter still ahead 4 of 42 within 12 months | 158 days | 37 of 439 already out; acronym lines with the quarter over 5 of 64 within 12 months | WEAK, mostly late: a line is news only while its quarter is ahead; real date a median 129 days after the announced quarter |
| 91 | Energy department acquisition forecast, joined by name | United States | energy | 3,024 lines in 10 editions (June 2023 to May 2025) | 19 followed after reading (11 within 12 months) | 329 days | 94 of 3,024 already out | DEAD as a forecast: it is a list of running contracts with their end dates. The new solicitation comes a median 102 days before the listed contract ends |
| 92 | State department procurement forecast, joined by name | United States | other, vehicles | 834 lines (two yearly sheets) | 6 followed after reading (5 within 12 months) | 117.5 days | 4 of 834 already out | NEAR DEAD by name: 6 of 834; all six came after the announced quarter (median 87.5 days late) |
| 93 | Education department forecast, joined by name | United States | education | 307 lines (one sheet, January 2024) | 2 followed after reading | 111 days | 24 of 307 already out (23 match one solicitation of December 2023) | NEAR DEAD: only the two open tender lines (2 of 67) were followed |
| 94 | Regulator: the environmental review of a federal building project starts (notice of intent in the Federal Register) | United States | defence, construction | 35 notices of federal builders naming a facility at a site, October 2018 to July 2024 | first solicitation naming the facility after the notice for 18 of 35 (5 within 12 months, 11 within 24 months); any such solicitation within 24 months after: 12 of 35 | 631.5 days | 2 of 35 had such a solicitation in the 24 months before (1 of 35 in the 12 months before, against 6 of 35 after) | WORKS, long lead. Measured on the full SAM.gov archive from October 2017; a market sounding under the same number comes a median 78 days before the solicitation in 7 of the 18 |
| 95 | Regulator: the environmental review ends (record of decision in the Federal Register) | United States | defence, construction, health | 27 decisions of federal buyers naming a facility or purchase, July 2022 to September 2025 | first solicitation after the decision for 5 of 27; any new solicitation within 12 months after: 8 of 27 | 266 days (5 first solicitations) | 9 of 27 had a solicitation in the 12 months before; 12 of 27 were already under tender before the decision; 10 of 27 none found | NOT EARLY: the buyer tenders while the review runs. Of 14 projects with both notices and a tender, 9 were tendered before the decision |
| 96 | Funder with EU money: dated funding notice of a Finnish regional council (meeting notice of the cooperation group) | Finland | construction, transport | 73 projects named in dated notices of one regional council | 4 of 73 within 12 months, 7 of 73 within 24 months | 247.5 days (289 at 24 months) | 2 of 73 had the tender before the notice | WORKS but thin: the only EU-money signal in Finland with a proven public date; municipal infrastructure is tendered 7 to 10 months later |
| 97 | Funder with EU money: Finnish national list of EU-funded projects (EURA 2021), dated by the printed project start | Finland | construction, education, IT | 2,098 projects of public bodies | 66 of 2,098 within 12 months; municipalities 37 of 371 | 158.5 days from the printed start | 2 of 2,098 before the printed start | UPPER BOUND, not counted as pairs: the day the line became public is not proven |
| 98 | Funder with EU money: Estonian list of supported projects, tender quotes the exact project number | Estonia | construction, IT, transport | 719 projects of public bodies | 12 of 719 within 12 months; projects of EUR 5 million and more 6 of 55 | 222 days from the printed start | none possible for an exact number; 2 of the 12 were tendered before the start | UPPER BOUND, not counted as pairs: no dated edition of the list exists |
| 99 | Funder with EU money: Estonian list of supported projects, joined by rule | Estonia | construction, transport | 704 projects of buyers on TED | 13 of 704 within 12 months | 49 days from the printed start | 5 of 704 before | WEAK and undated: large road and rail tenders often come before the start date |
| 100 | Funder with EU money: North Rhine-Westphalia list of EU-funded projects, dated by the printed project start | Germany | construction, energy | 593 projects of buyers on TED | 33 of 593 within 12 months; municipalities 22 of 125; projects of EUR 2 to 10 million 20 of 58 | 129 days from the printed start | 7 of 593 before (municipalities 5 of 125) | UPPER BOUND, not counted as pairs: only one edition of the list exists (August 2026), later than most of these tenders |
| 101 | Funder with EU money: Portugal 2030 list of approved operations, dated by the upload of the edition that first shows the line | Portugal | water, construction, vehicles | 1,968 operations of buyers on TED | 67 of 1,968 within 12 months; water, waste and environment bodies 15 of 82 | 132 days | 60 of 1,968 in the 12 months before; water, waste and environment bodies 7 of 82 | NOT EARLY overall (3.4% after, 3.0% before). WORKS for water, waste and environment bodies (median 146 days) |
| 102 | Funder with EU money: Sachsen-Anhalt list of EU-funded projects, seven dated editions | Germany | water, construction, education | 303 operations of buyers on TED | 6 of 303 within 12 months | 104.5 days | 16 of 303 in the 12 months before | DEAD as a lead: the tender is more than twice as likely before the line appears as after. The printed start date is a median 277 days before the line is public |
| 103 | Funder with EU money: Danish list of supported projects | Denmark | construction | 51 projects of buyers on TED | 0 of 51 within 12 months; 2 of 20 within 24 months | 455 days (24 months) | 1 of 51 before | DEAD: too thin |
| 104 | Independent reviewer: external quality assurance report before parliament votes the money (KS2), dated by the upload of the public report | Norway | transport, construction, IT, education | 17 named state projects | 7 of 17 within 12 months; a first tender (none before) 6 of 17 at any distance | 59.5 days (first tenders) | projects uploaded from 2024 on: 5 of 10 after against 3 of 10 before | WEAK: small numbers and a thin edge. Works at short notice for state road projects (works tender 24 and 46 days after, nothing before); for state buildings the client's advisers are bought before the report is public |
| 105 | Independent reviewer: concept review years ahead (KS1), same list | Norway | transport, IT, construction, education | 19 named concepts | 1 of 19 within 12 months; 3 of 19 at any distance (319, 392, 569 days) | 392 days | 0 of 19 before | TOO EARLY for a 12-month window and thin: a 1 to 2 year watch signal |
| 106 | Funder: Bavaria's yearly hospital building programme in the official gazette, projects marked as new entry | Germany | health, construction | 32 building phases (programmes 2023 to 2025) | 18 of 32 hospital sites with a works or design tender within 12 months | 50.5 days | 15 of 32 in the 12 months before; on the 16 entries with a full year on both sides 9 after, 8 before | NOT EARLY: a hospital that gets a new phase paid is already building, and trade notices do not name the phase |
| 107 | Funder: Bavarian cabinet list that admits hospital projects to future programme years (1 to 5 years ahead); second measurement of gate 55 with a per-site rule on the 2024 and 2025 lists | Germany | health, construction | 20 building phases (lists of July 2024 and July 2025) | 10 of 20 hospital sites within 12 months | 32.5 days | 12 of 20 in the 12 months before | NOT EARLY per site: design teams are bought before the cabinet decides. Where a tender names the phase the lead is long (184 and 696 days), but only 2 such cases so far |
| 108 | Funder: the state hands a municipality the grant decision for a named fire vehicle and publishes it the same day | Germany (Hessen) | vehicles | 58 press releases (Jan 2024 to Nov 2025) | 22 of 58 within 12 months (38%); 28 of 58 so far; releases of 2024: 16 of 26 so far | 142 days | 4 of 58 in the 12 months before; 0 of 26 for the 2024 releases | WORKS: the purchase may not start before the grant, and the release names the vehicle type the tender asks for |
| 109 | Funder: yearly list of all fire-protection grants, published after the grant year | Germany (Hessen) | vehicles | 117 heavy vehicles (lists of 2024 and 2025 grants) | 24 of 55 within 12 months of the first list; 17 of 62 in the 262 days since the second | 203 days (first list) | 12 of 55 and 18 of 62 in the 12 months before | LATE: complete, but a third of the vehicles are out to tender before the list appears |
| 110 | Funder: grant decision for building or extending a fire station (same press releases) | Germany (Hessen) | construction | 41 press releases | works tender 4 of 41 within 12 months; design tender 4 of 41 | too few | works 6 of 41 before; design 12 of 41 at any time before | NOT EARLY: the application needs a finished design, and the works are mostly below the EU threshold |
| 111 | Funder: district government's grant decision for a named fire vehicle (one press release per grant) | Germany (Bavaria: Unterfranken, Niederbayern) | vehicles | 84 press releases, 5 Jan 2023 to 15 May 2024 | 60 of 84 (71%) within 12 months; vehicles above the EU threshold 58 of 73 (79%) | 153.5 days (middle half 97 to 239) | 3 of 84 before by the same rule; at most 9 of 84 counting every 2022 fire-vehicle tender of the same buyer | WORKS: a second state confirms gate 108 and is stronger; but the per-grant releases stop in mid-2024 and five of seven district governments publish none |
| 112 | Funder: district government's road and bridge grant (one press release per grant) | Germany (Bavaria: Oberfranken) | transport | 69 press releases, 31 Mar 2023 to 2 Nov 2026 | not on TED (works below the EU threshold); loose rule in the federal notice service 2 of 25 | none | 20 of 69 releases say themselves that the works have begun or are finished; 5 of 69 announce a start; 1 of 25 tendered before by the loose rule | NOT EARLY: the road grant is announced when building has begun |
| 113 | Same gate as 111 on the releases of 2021 and 2022, looser rule (any fire-vehicle tender of the municipality, because TED shows no vehicle type before 2023) | Germany (Bavaria: Unterfranken, Niederbayern) | vehicles | 205 press releases, 11 Jan 2021 to 23 Dec 2022 | 122 of 205 (60%) within 12 months; vehicles above the EU threshold 102 of 132 (77%) | 107.5 days (middle half 49 to 174) | 24 of 205 (12%) before; above the threshold 15 of 132 (11%) | WORKS: four years of releases, 289 in all, same picture |
| 114 | Grant release for a named fire vehicle, third state, looser rule of gate 113 | Germany (Rheinland-Pfalz) | vehicles | 22 grantees in 18 press releases, 15 Dec 2020 to 14 Dec 2021 | 9 of 22 (41%) within 12 months | 102 days | 9 of 22 (41%) before | NOT EARLY: the ministry hands the grants over in year-end rounds, as often after the tender as before; per-grant releases ended in 2021, lump sum since 2025 |
| 115 | Grant release for a named municipal building (Investitionsstock, sports facilities, flood reconstruction), at least 500,000 euros | Germany (Rheinland-Pfalz) | construction | 38 press releases, 1 Dec 2023 to 27 Nov 2025 | 9 of 38 (24%) within 12 months; at least 1 million euros 8 of 20 | 38 days to the first tender | 8 of 38 (21%) before; at least 1 million euros 6 of 20 | NOT EARLY: the design team is tendered before the grant; 25 of 38 never reach TED; 5 grants with a tender only after (20 to 133 days) |
| 116 | Ministry table of planned fire-vehicle tenders: which body wants to tender which vehicle in which year | Germany (Thüringen) | vehicles | 38 rows public by 17 Sep 2024 (Internet Archive capture; page dated 11 Sep 2024) | 13 of 38 (34%) within 24 months, 8 of 38 within 12 months; rows planned for 2024 or 2025: 6 of 14 within 12 months, 9 of 14 within 24 | 323 days (24 months); 180.5 days (12 months) | 5 of 38 (13%) in the 12 months before; rows planned for 2024 or 2025: 2 of 14 | EARLY for rows with a near year, SMALL SAMPLE: the state's own rows came in the year the list gave (4 of 5 due by 2026); 3 matches are below the EU threshold and were found in the federal notice service |
| 117 | Funder's consent to start a named school building before the grant decision (one press release per consent) | Germany (Bavaria: Oberpfalz) | education, construction | 28 releases on 25 school projects, 22 Mar 2023 to 14 Jun 2024; 8 projects above the EU works threshold | above the threshold 7 of 8 with a tender naming the building within 12 months after; all projects 7 of 25 | 112 days to the first tender after (6 to 293) | above the threshold 5 of 8 already had a tender for the building out in the 12 months before (4 works, 1 design); all projects 5 of 25; notice texts before January 2023 not read | NOT EARLY for the main works, EARLY for the later trades, SMALL SAMPLE: the consent is needed before the first contract is awarded, not before the tender; 17 smaller projects never reach TED and cannot be measured |

"Floor" means the join is by title words only, so tenders bought through a central purchasing body or under another title are missed and the true share is higher.

## Gate 1. Finland: the state budget line that authorises one named transport project. WORKS

- What it is: the Finnish Transport Infrastructure Agency (Väylävirasto) may not sign contracts for a new road, rail or fairway project until the budget gives it an authorisation for that project by name ("Väylävirasto oikeutetaan tekemään sopimuksia hankkeeseen ..."), with a euro ceiling.
- Who says yes: the Government proposes, Parliament approves. The proposal is public the day it goes to Parliament.
- Where it is public: budjetti.vm.fi, budget line 31.10.77 "Väyläverkon kehittäminen", in each budget proposal and each supplementary budget proposal. Example: https://budjetti.vm.fi/indox/sisalto.jsp?year=2025&lang=fi&maindoc=/2025/tae/hallituksenEsitys/hallituksenEsitys.xml&id=/2025/tae/hallituksenEsitys/YksityiskohtaisetPerustelut/31/10/77/77.html
- How it is dated: the day the Government gave the proposal to Parliament, read from the Ministry of Finance press release (2023-02-02, 2023-09-21, 2023-10-09, 2024-05-23, 2024-09-23, 2025-05-28, 2025-09-22; all fetched, 200).
- Join rule: buyer is Väylävirasto (or the regional road authority) and the tender title names the same road number and place, or the same line.
- Cohort: every NEW named authorisation in 7 proposals from February 2023 to September 2025: 37 projects. Tender side: all Finnish TED competition notices 2023 to 2026-11 plus national Hilma notices.
- Result: 30 of 37 projects have a tender naming the project after the proposal (81%); 20 of 37 within 365 days. Median 204 days from proposal to first tender (middle half 150 to 373). The first tender is usually the client's consultant or the design; the first WORKS tender came for 21 projects, median 393 days.
- Baseline: a tender naming the same project in the 365 days before the proposal: 5 of 37 (design or survey work for a later phase; the Digirata programme was already buying).
- Not followed (7): Koverhar fairway, Rantarata Karjaa–Kauklahti, Karjala line, European gauge planning, Digirata implementation phase (bought before), Main line passing places, Savo line implementation (bought before).
- Too young to count: the 4 new authorisations in the 2027 proposal of 2026-09-21 (no tender yet after 67 days).
- Examples:
  - Vt 11 Koivisto and Pikkuhaara bridges: supplementary budget proposal 2024-05-23 → works tender 2024-09-02, 102 days. https://ted.europa.eu/en/notice/-/detail/525079-2024
  - Vt 12 Mankala–Tillola: budget proposal 2024-09-23 → client consultant tender 2025-02-25 (155 days) https://ted.europa.eu/en/notice/-/detail/125737-2025 → works tender 2025-07-24 (304 days) https://ted.europa.eu/en/notice/-/detail/483381-2025
  - Tampere passenger rail yard: budget proposal 2023-10-09 → alliance tender 2024-01-29, 112 days. https://ted.europa.eu/en/notice/-/detail/57408-2024
- Supplier rule: when a road or rail project is named for the first time on line 31.10.77, expect the consultant tender in about 5 to 7 months and the works tender in about a year.

## Gates 2 and 3. Finland: the board decision that starts the procurement. WORKS, but short

- What it is: for larger purchases a board must approve the procurement before the notice goes out. In Helsinki this is "hankinnan keskeiset periaatteet ja ehdot" (principles and terms). In other municipalities and wellbeing counties it is "hankinnan käynnistäminen", "käynnistämispäätös", "kilpailutuksen käynnistäminen" or "tarjouspyynnön hyväksyminen".
- Where it is public: Helsinki decision register https://paatokset.hel.fi (open search API, 148,830 decisions). Elsewhere the municipal decision systems; we crawled the 18 that run on cloudnc.fi (75,292 agenda items since 2023), for example https://pohde.cloudnc.fi and https://pirha.cloudnc.fi. Agendas are published about a week before the meeting, so the item is visible even earlier than the decision date used here.
- Join rule: same buyer, and the tender title carries the object named in the decision (for Helsinki also the exact case number HEL 20YY-NNNNNN where the tender cites it: 12 of the 53).
- Helsinki: 70 approvals from 2023 to November 2025; 53 followed by the tender within 365 days (76%, floor); median 9 days (middle half 6 to 20.5). Baseline, same search in the 365 days before: 9 of 75 (12%). With a 180-day window: 66 of 85 (78%) against 5 of 84 (6%).
- 18 other systems: 67 start decisions; 23 followed within 365 days (34%, floor); median 15 days (middle half 4 to 81). Baseline 7 of 79 (9%). With a 180-day window: 24 of 87 (28%) against 6 of 89 (7%).
- Reading: a real and nearly certain signal, sector-neutral (home care, physician services, ice resurfacers, rescue vehicles, patient information system, street maintenance), but it gives days, not months. Its value is as a last alarm and as a labelled list of what a buyer calls things.
- Examples:
  - Helsinki ice resurfacers: board approval 2023-03-28 → tender 2023-04-19 (TED 233083-2023), 22 days.
  - Pirkanmaa wellbeing county "Digiklinikka": start decision 2023-06-12 → request to participate 2023-09-01, 81 days.
  - Vantaa and Kerava wellbeing county, rescue vehicles: principles decided 2023-01-18 → tender 2023-02-17, 30 days.
  (links for all pairs are in the pairs file)

## Gates 4 and 5. Finland: the board approval of a building's needs assessment or project plan. EARLY but weak; in Helsinki not early at all

- What it is: before a municipality builds or renovates a school, daycare, health centre or sports hall, a board approves first a needs assessment ("tarveselvitys") and then a project plan ("hankesuunnitelma") with a cost ceiling.
- Outside Helsinki (16 systems, mostly Tampere, Tuusula, Jyväskylä, Rovaniemi): 210 approvals old enough to have 730 days of follow-up; a works tender naming the same building or street followed for 35 (17%, floor); median 261 days (middle half 36 to 462). Baseline: 18 of 204 (9%). With a 365-day window the gap almost closes: 28 of 308 (9%) against 24 of 309 (8%), so the value of this gate is in the second year. Any tender (design included) within 730 days: 41 of 210 (20%) against 22 of 205 (11%), median 218 days.
- Helsinki: 126 project plan approvals; a works tender naming the same building within 365 days after: 24 (19%), median 147.5 days. But the same search in the 365 days BEFORE the approval finds 23 of 135 (17%). With 730 days: 24 of 81 (30%) after against 20 of 82 (24%) before. Helsinki often publishes the works tender first and takes the plan to the board with the bids in hand. Verdict for Helsinki: NOT EARLY.
- Our first pass on this gate (TED only, looser word match) gave 27% against 12%; the stricter proper-name match and the national notices removed that gap. We report the stricter number.
- Examples (outside Helsinki):
  - Rovaniemi, Häkinvaara daycare: project plan 2023-05-25 → design-and-build tender 2023-09-21, 119 days.
  - Tampere, Harju school buildings A, B, C: needs assessment 2023-06-14 → works tender 2025-02-24, 621 days.
  - Tampere, art museum: project plan 2024-09-02 → works tender 2026-01-29, 514 days.
- Supplier rule: outside Helsinki, a needs assessment naming a building is a one-to-two-year warning for about one building in six by name; in Helsinki watch the needs assessment and the building programme, not the project plan approval.

## The gate map: who must say yes, by kind

Row numbers refer to the table above. "Not measured" means nobody in this lane counted it; it is a candidate, not a finding.

| Who says yes | What is published | Sectors | Measured here | Verdict in one line | Not measured (candidates) |
|---|---|---|---|---|---|
| Parliament or Congress, for one named project | budget line, construction act, vote, committee report | transport, defence, construction, energy | Finland 1, 38, 39; Denmark 6, 10; Norway 9, 77; United States 12, 13, 14, 49 | The strongest kind: 53% to 100% followed, 4 to 11 months early. Committee papers on spending (Denmark 10) and design-only money (United States 14) are dead | Sweden and Germany budget committee decisions on named projects; Netherlands infrastructure programme decisions |
| Government or ministry, by list | "may be prepared" list, repair-fund list, budget-year project list | transport, construction, health | Sweden 7, 8; United States 15, 33, 57 | Early lists work (36% in Sweden, 9% to 12% in the United States, 1.5 to 3 years early); the late list "may start" does not | Norway and Denmark state building programmes; Estonia state investment plan |
| Funder, by list of grant recipients | dated list with recipient, object and amount | vehicles, energy, education, health, transport | Germany 28, 50, 51, 52, 54, 55 and the funder's step register 53; Finland 34, 35, 40, 41, 48; Norway 46; United States 47; Sweden 56; European Union transport grants 87; lists of EU-funded projects 96 to 103 (Finland, Estonia, Germany, Portugal, Denmark); Germany (Hessen) 108, 109, 110; Germany (Bavaria) 111, 112 and the consent to start early 117; Germany (Rheinland-Pfalz) 114, 115 | The cleanest kind of the wave: 47% within nine months (German buses), 32% to 37% within two years (Finnish streets and sports halls). The first list (plan) works; the later payment list lags the tender. EU transport grant lists: no lift overall (23 of 53 after, 21 of 53 before), early only for study and planning grants and small ports. Member states' lists of EU-funded projects lag once dated by their real publication (Sachsen-Anhalt 6 of 303 after, 16 before); the funder's dated decision notice is the signal. Cleanest where the law forbids ordering before the grant and the funder publishes each grant the same day: Hessen fire vehicles 22 of 58 after, 4 of 58 before; the complete yearly list of the same grants is late. Bavaria confirms it (60 of 84 after, 3 of 84 before) for as long as the district governments published each grant; their road grants are announced after building starts | United States federal transit and school-bus grants (no single tender source for the recipients) |
| Lender | project list with release date, board approval and signature (European Investment Bank) | transport, vehicles, energy, education, water | Germany, Finland, Sweden, Denmark, Estonia, Netherlands 81 | Late: 12 of 22 named objects already tendered, 4 after (median 257 days) | Nordic Investment Bank and Council of Europe Development Bank loan lists; KfW and Kommuninvest green-loan project lists; United States state revolving fund intended-use plans (water) |
| Regulator or permit authority | plan approval, public display, water permit, environmental permit | construction, water, energy | Finland 29, 30, 31, 32; Denmark 43, 44; Germany 59, 60, 63, 64, 66, 74, 75; Netherlands 61, 62, 65; Norway 78; United States 94, 95 | Works where the applicant is a public buyer (27% for road and rail plans); rare where applicants are mostly private (6%); impact assessments are dead. Outside Finland the public display step leads (German power lines 45% within 12 months, Dutch water boards 10%) and the final decision is late. United States: the start of the environmental review leads (18 of 35, median 631.5 days; 12 within 24 months after against 2 before), its final decision does not (8 of 27 after, 9 before) | Building permits, expropriation permits; Swedish grid concessions (about six named tenders in four years, no list built) |
| Municipal or regional board, early step | needs assessment, project plan, credit for preparation | education, health, construction, water, IT | Finland 4, 5, 18, 21; Germany 22; Netherlands 23; Sweden 69, 70; Norway 72, 76 | 12% to 17% within two years in Finland, 7% in Germany, 3% in the Netherlands; 5 to 9 months early. Fails where buyers tender "subject to approval" (Helsinki buildings) | Estonia council decisions; the other Swedish regions and Norwegian counties |
| Municipal or regional board, last step | "start the procurement", "approve the terms", court approval to advertise | all | Finland 2, 3, 19, 20; United States 16; Sweden 67, 68; Norway 71; Denmark 73 | Nearly certain (76% to 99%) but only 5 to 18 days ahead in Finland; in small municipalities not early at all. In Stockholm the same step is two to four months early in the traffic, transport, school and water bodies (37 of 43, 20 of 31) and a week in the service committees | |
| The buyer's own approved plan | procurement plan, capital plan | defence, IT, education, water, construction | Estonia 24, 25; United States 17, 79, 80, 88 to 93; Finland 36, 37, 42; Denmark 58; Netherlands 82, 83; Sweden 84; Norway 85, 86; Germany (Thüringen, a ministry table of what municipalities plan to tender) 116 | Works for large rows (13% in 8.5 months, Estonia; 13% in two years, New York); yearly repeat buys add noise. Tender calendars with a case or tender number are the cleanest: 26% to 78% within 12 months against 0% to 5% before, 190 to 315 days early, and the buyer's own certainty label sorts them. United States forecasts work where the line carries a code (road projects 17 of 35 within a year, cutter repairs 99 of 223) and fail by name (under 2 in 100) | Device rows in the other 16 Finnish wellbeing-county plans (most give one lump sum); the Swedish defence purchasing agency's plan (only the 2026 edition is online, no older copy); United States forecasts with no dated archive copy: Health and Human Services, the General Services Administration multi-agency forecast, Environmental Protection Agency, Labor |
| Independent reviewer | ICT review advice, letters to parliament on project phases | IT, defence | Netherlands 26, 27; Denmark 45; Norway 104, 105 | Dead in the Netherlands and Denmark: the review comes after the tender or the buy goes through frameworks or government-to-government deals. Weak in Norway: the public report comes 24 to 46 days before the works tender of state road projects, but for buildings the advisers are already bought | |

## Running now
- Nothing. All sub-lanes have finished.

## Dead or weak, and why
- Helsinki project plan approval as an early signal: as many works tenders before as after (23 of 135 before, 24 of 126 after).
- Danish Finance Committee documents (aktstykker): tender came first in 12 of 46; the ones that do come first are confidential until after the contract.
- Swedish "may start construction" list on its own: 9 of 25 after, 9 of 25 before.
- Norwegian city toll packages: 0 of 5 could be joined to a tender.
- Norwegian energy licences to Statnett tenders: no licence API and no per-project works calls.
- Finnish national notices that exist only as a corrected version (5,264) could not be dated and are left out; this lowers every Finnish hit rate a little.
- United States, county court approval to advertise (Harris County): 99% reliable but a median 18 days before bids CLOSE; 76 of 434 closed on or before the court date.
- United States, Congress adding design money only: 5 of 72 within 24 months against a placebo of 4 of 72.
- United States, New York City capital plan forecast bid dates: the real tender came a median 1,334 days after the forecast.
- Finland, "start the tendering" board items in 62 smaller Dynasty systems: 16 of 216 after against 37 of 256 before. The start gate works only where a board really approves before the notice (Helsinki, Tampere, wellbeing counties, the regional transport authority).
- Finland, regional water utility project plans: only 5 of 36 show up as the utility's own tender.
- Netherlands, state ICT review board advice: 2 of 48 followed within a year, against 7 of 47 where the tender was already out before the advice.
- Netherlands, council credit decisions as a direction signal: 32 tenders after against 26 before (904 decisions from 2024 on); execution credits 1 of 117.
- Netherlands, defence letters to parliament: 4 of about 44 projects reach an EU tender.
- Estonia, defence procurement plan rows: 11 of 93 after against 9 of 93 before.
- Germany, Cologne "release of funds" papers: 0 of 10. Estonia, structural-fund project list: no decision date, so no signal date can be proven.
- Finland, environmental impact assessments (regulator's reasoned conclusion): 2 of 286 followed against 7 of 1,427 on other dates. The assessment is years ahead and the project is renamed or built by a private owner.
- Finland, grid operator press releases on a line investment: 5 of 14 against 16 of 67, and the tender was already out for 3 of 8. None of the grid operator's 169 tenders names a line.
- Finland, notice that road planning starts → the design tender: the design tender was already out for 14 of 119. The notice comes after the designer is hired.
- Not measured in Finland: Energy Authority project permits (no public list), Government expropriation permits, energy aid, water-supply grants.
- Finland, Ministry of Finance statement on a large state IT change (required by law before the change): the gate exists, but the statements are not published as a list, so it cannot be used. Checked on the ministry's page for the procedure on 28 Nov 2026.
- United States, Army Corps of Engineers yearly work plan (named water projects): not measured; the agency's site answers 403 to this machine and the archived page carries no file links.
- Germany, fire-service grant lists of the Baden-Württemberg regional governments: the published lists give totals per county, and vehicle rows only for the few cities and counties paid directly, so the cohort is too small to measure.
- Finland, yearly grant list for sports facilities: the tender came first for 25 of 34 matched grants. Use the financing plan one step earlier.
- Finland, Government Finance Committee: defence purchases 0 of 39 (supplier already chosen); defence estate leases 3 of 56; state building leases mostly late (tender first for 22 of 33).
- Finland, ministry approval of a county investment plan: names no project; the county's own plan is the signal.
- Finland, walking and cycling grants for bike parking and signage: 3 of 60; purchases below the publication threshold.
- Denmark, state IT council status report: 5 of 41 main tenders in the year before the first listing against 2 of 41 in the year after.
- Norway, digitalisation co-financing awards: 2 of 25.
- Norway, state grid company: 0 of its 73 calls name a line or substation (qualification systems and frameworks), so a licence cannot be joined to a tender. Sweden, state grid company: about 6 of 59 calls name a project; no signal list built.
- United States, Technology Modernization Fund investments: 1 of 46 followed by a tender on the same subject; no tender-type notice names the fund.
- Finland, fire protection fund grants for fire stations: 3 of 17 followed, but 2 of 6 rejected applicants tendered anyway; too small to call. Vehicle grants: no longer given to county rescue services from 2023.
- Germany, Baden-Württemberg school building grant list: 28 of 128 named in a building tender after the list, 31 of 128 before (2025 list: 42 against 45 of 199). The state pays its share when the school is already being built.
- Germany, Bavarian hospital construction programme (cabinet list): 10 of 33 after, 12 of 33 before in the mirrored window. Good account list, not an early warning.
- Germany, Bavarian broadband "grant decision" step: after the tender in 658 of 658 procedures.
- Sweden, climate investment grants (Klimatklivet): 3 of 21 larger grants to public bodies followed by a tender, 2 of 21 tendered before; the list is replaced only about twice a year, so the first public date of a row cannot be proven. No pairs written.
- United States, lease prospectus: the prospectus itself is sent to Congress months before the vote, but its publication date cannot be proven (the library carries no dates, the archive captures are from 2024 to 2026). Repair and construction prospectuses not measured.
- Germany, railway authority plan approval decision as a timer: 34 of 916 followed, 46 of 916 already tendered. Amendments and waivers: 0 of 157 and 0 of 75 followed by a named works tender within 12 months. Screening decisions: the file names carry no project name, so no join without reading every PDF.
- Germany, grid regulator's plan approval decision: 2 of 34 followed against 16 of 34 tendered before. Use the display step (gate 63). Amprion has 2 contract notices on TED in four years and no TransnetBW notice names a plan section (0 of 9 sections joined). Power lines approved by federal states carry only quarters, no days: not measured.
- Netherlands, adopted water board plan: 7 of 314 followed, 7 already out. Big dike programmes and river restoration bundles: the alliance or design-and-build contract is tendered 246 to 819 days before the draft decision (four cases). Dutch tenders below the EU threshold are not in the mirror, so the Dutch rates are lower bounds.
- Netherlands state route decisions (6 in the cohort, 1 followed) and the German federal motorway office (4 decisions, 0 followed by a works tender): too few for a rate.
- Sweden, road and rail plan approval: no consolidated dated list found. Norway, quality assurance step: the list was found and is measured as gates 104 and 105; the council that reviews smaller state IT projects (Digitaliseringsrådet) could not be fetched and is not measured. Germany, the federal participation portal where railway hearings moved in 2024: the project list needs a login. Not measured.
- Sweden and Norway defence purchasing plans: Sweden publishes only the current edition (April 2026) and the archive has no older copy; Norway's yearly outlook could not be fetched. Not measured.
- Sweden, City of Stockholm: land-development committee decisions (0 of 47 followed), street investment decisions (2 of 33, 3 of 80 before), school building company direction decisions (0 of 20), water company project decisions (0 of 23). Housing company boards: the tender came first in 15 of 27 matched cases (8 of 50 after against 10 of 60 before). Council readings of investment projects: the tender came first in 8 of 11 revised decisions.
- Sweden, Region Stockholm transport committee planning, direction and renewed decisions: 1 of 10, 0 of 5 and 0 of 21 followed.
- Norway, municipal "forprosjekt" (1 of 53) and "konseptvalg" (1 of 43) items in the public-records portal; Stavanger, Oslo districts and small Agder municipalities gave nothing to count. Denmark, Copenhagen "Projektforslag": 1 of 9. Aarhus sits behind a login: not measured.
- Norway, grid licences from the energy regulator to regional grid companies: 0 of 150 followed by a named tender within 12 months, 2 of 150 later. Norway, state budget loan line for a hospital building: 4 of 10 followed, 4 of 10 already tendered.
- Germany, power-line plan approval decision, second count on 56 sections: 4 followed within 12 months; in the mirrored window 15 of 53 had the tender before against 4 of 53 after. Same verdict as gate 64. Hydrogen core network: no notices in the mirror for four of the seven operators. German heat-network grants: no dated list of funded networks found, not measured. Dutch final decisions for national energy projects: 6 of 10 project-named tenders came before the decision.
- Lender's project page (European Investment Bank): 12 of 22 named objects were tendered before the page appeared, 4 after; 13 programme loans not measurable. Loan signature: 2 of 4 tenders at or before it.
- Buyer calendars with no dated old copy, so nothing to count: Banedanmark (live app only), Rijkswaterstaat June 2023 and all 2024 editions (files removed, never archived), Norwegian medicine plan editions before June 2025, Vejdirektoratet, SKI, ProRail, Statsbygg, Hansel, avropa.se (no dated copy found today; not proven absent). Norwegian hospital purchasing plan for non-medicine purchases: the page has said "being worked on" since 2023. Polish plan register: refused automated access, not measured.
- EU transport grant list (Connecting Europe Facility) as a general gate: 23 of 53 projects had a new tender naming the object within 12 months after the list, 21 of 53 in the 12 months before; 24 of 53 were already under tender or awarded before the list. Works grants of the national rail builders: 0 of 17 first tendered after the list. The 2021-call list is older than the tender mirror; the 2023-call list could be parsed only in part (83 rows).
- United States agency forecasts: the Energy department forecast is a list of expiring contracts (94 of 3,024 lines already out, 19 followed); State 6 of 834 and Education 2 of 307 followed by name; the incumbent contract number never joins a forecast line to the new solicitation (Transportation 1 of 244 lines, NASA 2 of 85, State 0 of 145, Energy 8 false hits of 3,024). No dated archive copies exist for the Health and Human Services, General Services Administration multi-agency, Environmental Protection Agency and Labor forecasts, so they could not be measured.
- United States record of decision (end of the environmental review of a federal project): first solicitation after the decision for 5 of 27; 12 of 27 already under tender before it; within 12 months 8 of 27 after against 9 of 27 before. Dead as a lead; the notice that the review starts is the signal (gate 94).
- EU lists of operations (the lists of all projects that got cohesion money): Sachsen-Anhalt lags (6 of 303 after, 16 before, on the proven publication date); Portugal overall is a coin flip (67 against 60 of 1,968); Estonia has no dated edition, so nothing can be shown public before the tender; Denmark 0 of 51 within 12 months. The Finnish, Estonian and North Rhine-Westphalian figures rest on a printed start date and are upper bounds. Not measured: the EU-wide Kohesio database (answers 403 from this box, home route not tried), Sweden (no export found), the Netherlands and Saxony (no single list found).
- Bavarian road and bridge grants (gate 112, Oberfranken district government): NOT EARLY. 20 of 69 releases say themselves that the works have begun or are finished, 5 announce a start, 44 give no date; the works are below the EU threshold and not on TED. Bavarian fire-station grants: 1 of 30 releases has any fire-station building notice on TED, so not measurable there.
- Rheinland-Pfalz ministry grants (gates 114, 115): NOT EARLY. Fire vehicles 9 of 22 after against 9 of 22 before; named buildings 9 of 38 against 8 of 38. County-road grants there: 27 releases, all from 2026 and none of 24 road numbers found in the notice service, so not measurable.
- Bavarian consent to start a school building early (gate 117, Oberpfalz district government): NOT EARLY for the main works. 5 of the 8 projects above the EU threshold already had a tender for the building out before the consent (4 of them a works tender, 67 to 135 days before); the consent is needed for the award, not for the tender. It is early only for the later trades (7 of 8 projects, median 112 days). The 17 smaller projects are on no source we hold; the 9 releases of 2022 were not measured.

## Files
- Pairs: w3-gates-wide-pairs.csv (this folder). Every row has the signal link, the tender link, both dates, the one-sentence join rule and what the live fetch of the signal page showed.
- Work folder: /bulk2/runs/prompthack-viran/work/w3-gates-wide/ (fi/ Finnish tender table, decision crawls and scripts; nordic/, denlee/, us/, fiperm/ sub-lane data; img/ pictures).
- Finnish tender table: fi/fi_tenders.json, 48,025 tenders since 2023 (22,512 EU procedures from the TED mirror by first notice, 25,513 national notices from the Hilma API).
- Scripts: fi/scripts/figates.py (matcher and the after-versus-before count), vayla.py and vayla2.py (budget line), build_fi_pairs.py (pairs and live check of signal links), merge_pairs.py.

- Picture of all gates, after against before, with median lead: /bulk2/runs/prompthack-viran/work/w3-gates-wide/img/gates_after_vs_before.png (and .svg; drawn by img/make_gates_chart.py from img/gates_rows.json).
- Live check of the tender ends: on 28 Nov 2026 every TED tender number in the pairs file was looked up in the TED search API (fi/scripts/ted_live_check_all.py and ted_live_check_delta.py): 2,493 of 2,493 pairs exist with the same publication date (last run 23:25 UTC). Of the first 1,135: 1,126 are contract notices (one of them a design contest notice), 7 are prior information notices used as the call for competition and 2 are qualification-system notices of a utility (Danish hydrogen network); of the 351 added next, 350 are contract notices (3 of them design contests, 3 for social and other specific services) and 1 is a prior information notice used as the call for competition. The two archived Danish defence plan PDFs of gate 58 answered 200 at 18:22 UTC. The 39 Veterans Affairs tender ends were fetched from the SAM.gov interface: 31 show the same title, 8 could not be fetched and rest on the public extract. The 25 lease tender ends of gate 49 were fetched the same way at 17:54 UTC: 25 of 25 show the same title, and all 25 committee resolution PDFs answer 200. The 15 Army Corps tender ends of gate 57 were fetched the same way at 18:10 UTC: 15 of 15 show the same title (one posting date differs by a day from the extract), and the three archived work plan PDFs answer 200. The 45 Finnish national notices of the funder sub-lane were looked up one by one in the national notice interface at 17:30 UTC: 45 of 45 exist with the same publication date and title.
- Live re-check of the other tender ends: on 28 Nov 2026 between 22:51 and 23:04 UTC every tender address that is not on TED (784 addresses: SAM.gov 531, the Finnish notice service Hilma 167, the New York City Record 88, the German federal notice service 2) was fetched again through each source's own data address, one request at a time per host (tendcheck/chk.py, live.json). All 784 answered 200. 772 show the publication date in the pairs file; 12 SAM.gov notices show the next calendar day (the source gives the time in UTC, the notice was posted in the US evening), so the file's lead is one day shorter for them, not longer.
- Live re-check of the signal ends: on 28 Nov 2026 every distinct signal address in the pairs file (1,354 addresses on 121 hosts) was fetched again, one request at a time per host (sigcheck/chk.py, sig_live.json, sig_live_home.json, arch/). 1,223 answered 200 from a cloud machine (22:09 to 22:17 UTC). 36 more answered 200 through a home connection (the Finnish government, transport agency and ministry sites, the Doria archive and a Danish agency refuse cloud addresses). All 71 Internet Archive captures answered 200 (three after their address in the pairs file was corrected). 24 did not answer: the Cologne council system (21 addresses) and the Pohde decision system (3) returned an error page for every address at 22:29, 22:43 and 23:07 UTC, from the cloud and through a home connection; both were read with 200 earlier the same day. The Internet Archive holds a copy of 14 of the 21 Cologne addresses (capture dates in sigcheck/down/cdx.json). The 7 signal addresses of gate 117 were added after this pass and fetched at 23:25 UTC: all 200.

- Live check of the signal ends by the lane lead: 109 signal addresses (up to 3 per gate, picked at random) were fetched on 28 Nov 2026 at 17:10 UTC (fi/scripts/signal_url_check.py): 100 answered 200. 6 Internet Archive addresses timed out then and answered 200 on a second try at 17:18 UTC. 3 Cologne council addresses answered 404: from 17:10 UTC the whole Cologne council system, start page included, answered 404 from this machine and from a second network (a site outage, not a block); the same pages answered 200 when the pairs were made earlier today.
- The 206 tender ends of the homeland security forecast pairs (gates 79 and 80) were fetched live from the SAM.gov interface on 28 Nov 2026 at 18:42 UTC: 206 of 206 show the same title and a posted date within one day. The six archived forecast copies answered 200 at 18:43 UTC. Picture: /bulk2/runs/prompthack-viran/work/w3-gates-wide/img/us-dhs-forecast-cutter-announced-vs-real-date.png (announced against real solicitation date).
- Lender gate (81): the 4 lender project pages answered 200 with the release date shown, fetched 28 Nov 2026 at 18:57 UTC; the 4 TED ends were confirmed live at 18:59 UTC.
- Tender calendars (gates 82 to 86): all 465 TED ends confirmed live at 19:07 UTC. Pictures: /bulk2/runs/prompthack-viran/work/w3-gates-wide/img/pipes_tender_calendars_followed_within_12_months_vs_before.png (calendar line against baseline), /bulk2/runs/prompthack-viran/work/w3-gates-wide/img/pipes_tender_calendars_announced_date_vs_real_date.png (announced against real date), /bulk2/runs/prompthack-viran/work/w3-gates-wide/img/pipes_nl-rvb-inkoopplanning-oct-2024-page-4.png (what a calendar page looks like).
- EU transport grant lists: cef/job/ (three list PDFs and parsed rows), cef/map.json, cef/scripts/, cef/pairs.csv; the three list PDFs and three news pages answered 200 on 28 Nov 2026 at 19:15 UTC.
- Other United States forecasts (gates 88 to 93): usfc2/pairs.csv (115 pairs), usfc2/stats.json, usfc2/sam_verify.json and sam_history.json; every tender end was fetched live from the SAM.gov interface on 28 Nov 2026 and the true first notice of each solicitation was taken from its notice history (23 of 124 first dates moved earlier, 7 lines reclassified as already out); the 19 archived forecast copies answered 200. Picture: /bulk2/runs/prompthack-viran/work/w3-gates-wide/img/usfc2_forecast_lines_outcome.png.
- Federal Register gates 94 and 95: all 30 SAM.gov tender ends and all 23 Federal Register notices were fetched live through their open interfaces at 19:47 UTC (usfr/vjob/v/); title and publication date match, posted dates match (one by a day: the interface gives the date in UTC).
- SAM.gov coverage: the extract used by the United States gates 20, 49, 57, 79, 80 and 88 to 93 is complete only from 1 October 2022, so for signals dated before October 2023 their "tender already out before" counts are lower bounds. Gates 94 and 95 use the full archive (3,449,404 notices from October 2017, usfr/sam_full_slim.parquet, built from the public yearly archive files).
- Recheck of every United States pair against the full archive (usfr/scripts/us_recheck.py, 19:52 UTC): of the 536 pairs whose tender is on SAM.gov, 522 solicitation numbers were found in the archive and none has a tender notice dated before its signal. For 15 pairs an earlier notice of the same solicitation number existed after the signal (a presolicitation 14 to 292 days before the notice first recorded); their tender date, link and lead were moved to that first notice, each fetched live (usfr/tender_first_fix.json). 7 more differ by one day (the interface dates in UTC). 14 road-forecast pairs carry no solicitation number and could not be rechecked.
- Same recheck by project name (usfr/scripts/us_prior.py, read by hand, 19:56 UTC): for the 185 pairs of the budget, lease and work-plan gates the full archive was searched for an earlier tender of the same project under another solicitation number. 5 pairs were removed because the project had been tendered before the signal (usfr/drop_prior.json: Dam Neck radar support facilities 2021, the test and training center at Joint Base Elmendorf-Richardson January 2023, the Vertical Skills facility at Joint Base McGuire-Dix-Lakehurst March 2022, Ghiglione Bridge in Denali 2020, Lower Cape May Meadows February 2024). Gates 12 and 15 were recounted (26 of 132, was 28; 15 of 137, was 16). The design contracts of two veterans hospital projects were tendered before the list; their construction tenders stay as pairs.
- Lists of EU-funded projects (gates 96 to 103): 178 pairs with a proven public signal date are in the pairs file (TED ends in the mirror, 17 Finnish national tender ends fetched live from the Hilma interface by the sub-lane). 385 further pairs dated only by a printed project start are in eufunds/pairs_start_date_only.csv and are not counted. Picture of start date against proven public date: /bulk2/runs/prompthack-viran/work/w3-gates-wide/img/eufunds_start_date_vs_proven_public_date_after_before.png
- Norway, quality assurance reports (gates 104 and 105): 19 pairs; the 11 report files were fetched live from the NTNU server on 28 Nov 2026 at 20:05 UTC (all 200, PDF, Last-Modified equal to the upload date used as signal date); the 19 TED ends answered live with the same dates at 20:18 UTC. Scripts and the hand-read candidate list: /bulk2/runs/prompthack-viran/work/w3-gates-wide/noks/
- Bavarian hospital programme (gates 106 and 107): 6 pairs; gazette issues and ministry press releases fetched live on 28 Nov 2026 between 20:10 and 20:15 UTC (all 200; issue dates and project lines seen); the 6 TED ends answered live at 20:18 UTC. Extract of 23,562 German hospital tender notices, scripts and the per-site counts: /bulk2/runs/prompthack-viran/work/w3-gates-wide/byhosp/ and /bulk2/runs/prompthack-viran/work/w3-gates-wide/defhosp/
- Hessen fire-service grants (gates 108 to 110): 56 pairs; the ministry's press archive (1,474 releases, 589 opened) was crawled live on 28 Nov 2026 at 20:28 UTC from a cloud machine, the two yearly lists and the Karlsruhe annex at 20:23 UTC (all 200); the 56 TED ends answered live with the same dates at 20:35 UTC. Extracts of 16,668 German fire-vehicle notices and 6,073 fire-station building notices, the crawl and the join scripts: /bulk2/runs/prompthack-viran/work/w3-gates-wide/fwgrant/
- Bavarian district-government grants (gates 111 to 113): 154 pairs; the press archives of the seven district governments were crawled live on 28 Nov 2026 from 20:42 to 20:45 UTC from a cloud machine (all release pages 200), the Niederbayern release dates re-read at 20:47 UTC; 11,661 German TED notices of 2020 to 2022 with fire-vehicle codes came from the TED search API at 20:47 UTC, 57,753 notices of Bavarian buyers from the federal notice service (oeffentlichevergabe.de) at 20:44 UTC. Crawl, signals with every match and scripts: /bulk2/runs/prompthack-viran/work/w3-gates-wide/bygrant/
- Rheinland-Pfalz ministry grants (gates 114, 115): 5 pairs; the interior ministry's press archive (4,481 releases, 1,370 opened) was crawled live on 28 Nov 2026 from 21:03 to 21:48 UTC from a cloud machine, one request at a time (all 200); 10,778 notices of Rheinland-Pfalz buyers from the federal notice service at 21:05 UTC; tenders from the TED mirror. Crawl, signals with every match and scripts: /bulk2/runs/prompthack-viran/work/w3-gates-wide/rlpgrant/
- Thüringen list of planned fire-vehicle tenders (gate 116): 13 pairs; the ministry page was read live on 28 Nov 2026 at 21:58 UTC through a home connection (200; cloud addresses get a captcha), its five Internet Archive captures at 21:59 UTC; tenders from the TED mirror (232 vehicle notices of the listed bodies) and the federal notice service (976 vehicle notices of Thüringen buyers, pulled 22:04 to 22:06 UTC; the 2 below-threshold tender ends fetched live as notice XML at 22:07 UTC, both 200). Captures, signals with every match and scripts: /bulk2/runs/prompthack-viran/work/w3-gates-wide/thplan/
- Oberpfalz consents to start a school building early (gate 117): 7 pairs; press archive crawled on 28 Nov 2026 at 20:43 UTC, the seven releases fetched again at 23:25 UTC (all 200); tenders from the TED mirror (4,138 notices of the buyers, with descriptions), the TED search API (1,037 notices, 23:21 UTC) and the federal notice service (949 notices, pulled 23:12 to 23:19 UTC). Files under opfgrant/.

---

## Detail: Denmark, Sweden, Norway

Lane "nordic" of the w3-gates-wide wave. Written 2026-11-28. Every number below was counted from files in this folder; where something was not counted it says "not measured".

### What a gate is here

A gate is a dated, public "yes" from whoever must approve a project (parliament, a parliamentary committee, the government, a regional committee) that appears before the buyer publishes the call for competition. For each gate I counted three things:

- How often the "yes" is followed by a tender that names the same project (hit rate, with counts).
- How many days pass between the "yes" and the tender (lead).
- A baseline: the same search in the mirrored 12 months BEFORE the "yes". If tenders are as common before as after, the "yes" tells a supplier nothing new.

Tender side: the TED mirror, cut down to Denmark, Norway and Sweden (`dl/ted/nordic.parquet`, 91,377 calls for competition, 2023 to 2026-11). Only notices of kind "competition" count. Prior information notices and market dialogues are not counted as tenders. The join is always: same buyer (the body the decision is addressed to) and the tender title names the approved project. Each match was read by hand; an automatic word-overlap join was tried first and was too noisy.

Limits that apply to everything:
- The mirror starts in 2023, so earlier tenders are invisible.
- Tender notices were checked in the TED mirror, not fetched live from ted.europa.eu.
- The join is by project name, so tenders that carry only an internal project number are missed.

### Results at a glance

| Gate | Signals (objects) | Followed by a tender within 12 months | Same test in the 12 months BEFORE (baseline) | Median lead to first tender | Verdict | Pairs written |
|---|---|---|---|---|---|---|
| DK construction act (anlægslov) | 13 | 10 of 13 any call; works call 2 of 13 (8 of 13 at any time so far) | 4 of 13 any call (all surveys or consultancy); works 0 of 13 | 171 days any call (n=12); 453 days first works call (n=8) | WORKS | 34 |
| SE government "may prepare for construction start" list | 11 | works call 1 of 11 within 12 months; 4 of 11 so far (cohort 21 to 34 months old) | works 0 of 11 | 539 days first works call (n=4) | WORKS, slow | 5 |
| SE government "may start construction" list | 25 | works call 9 of 25 | works call 9 of 25 | 232.5 days first works call (n=8) | NOT EARLY on its own (baseline equal) | 21 |
| NO Storting vote on a named state road project | 7 | 7 of 7 any call; works call 6 of 7 | 1 of 7 | 121 days any call (n=7); 124.5 days first works call (n=6) | WORKS, short lead | 13 |
| DK Finance Committee aktstykke | 46 | 3 of 46 | 7 of 46 (plus 5 more where the purchase had already run) | 272 days (n=3) | MOSTLY DEAD | 9 |
| SE regional committee decision before a bus-traffic tender | 7 | forward hit rate not measured (cohort built from the tender side) | decision came AFTER the tender in 3 of 7 | 68 days (n=4: 3, 64, 72, 85) | WEAK, short | 5 |

Total pairs in `pairs.csv`: 87 (transport 68, construction 7, vehicles 5, energy 3, other 2, defence 1, education 1). No medtech or instrument pairs were found in this lane. Picture: `../img/nordic_gates_after_vs_before.svg`.

---

### Gate 1. Denmark: construction acts (anlægslove). WORKS

**What it is.** A large Danish state building project (motorway, bridge, tunnel, energy island, a museum building at a castle) cannot be built until the Folketing passes a construction act for that one project. The act names the project and the state builder.

**Who says yes.** The Folketing (third reading); the act then gets a law number and date.

**Where it is public.** Folketinget open data, OData API, no key: `https://oda.ft.dk/api/Sag?$filter=typeid eq 3 and substringof('anlæg',titel)`. One record per bill: `https://oda.ft.dk/api/Sag(<id>)?$format=json`. Fields used: `titel`, `nummer` (L number), `periodeid` (session), `lovnummer`, `lovnummerdato`. The human pages on ft.dk answer 403 to scripts (Cloudflare); the API answers 200.

**How it is dated.** Signal date = `lovnummerdato` (the day the act is enacted). The bill itself is public earlier, when it is introduced; that earlier date was not measured, so real lead is longer than shown.

**How it is joined.** Same state builder (Vejdirektoratet, A/S Øresund, Slots- og Kulturstyrelsen, Energinet) and the tender title names the project of the act. One exception is flagged in pairs.csv: the Odense tender carries only the project number in its title and names the project in its description.

**Numbers.** 13 projects from 10 acts enacted 2023-12-12 to 2025-12-16. The Energy Island act of 2021 is too old for the before/after test because the mirror starts in 2023; it is in pairs.csv only.

- Any call naming the project within 12 months after the act: 10 of 13. At any time after so far: 12 of 13 (missing: tunnel under Marselis Boulevard, 17 months old, only a prior notice so far).
- Works call within 12 months after: 2 of 13. Works call at any time after so far: 8 of 13.
- Baseline, same search in the 12 months before the act: 4 of 13 had a call. All four are surveys or consultancy:
  - Third Limfjord Link pre-investigations, 337 days before.
  - Route 11 total consultancy, 68 days before.
  - Nyborg Slot construction management, 55 days before.
  - Marselis client consultancy, 133 days before.
- Works calls before the act: 0 of 13.
- Lag share: the first call naming the project came before the act in 4 of 13.
- Median lead from act to first call of any kind: 171 days (n=12, range 38 to 687). Median lead to first works call: 453 days (n=8, range 196 to 889).

**The usual order.** Act, then a design or total-consultancy tender after 3 to 8 months, then works tenders after 6 to 30 months. Contractors get the longest warning; consultants get a short one and sometimes none.

**Worked examples.**

1. Øresund motorway widening. Act L 139 enacted 2024-06-11: https://oda.ft.dk/api/Sag(97924)?$format=json . Main works contract (earth, road, drainage) published by A/S Øresund 2025-05-05: https://ted.europa.eu/en/notice/-/detail/285829-2025 . Lead 328 days.
2. Kalundborg motorway, third stage. Act L 17 enacted 2023-12-12: https://oda.ft.dk/api/Sag(96035)?$format=json . First works call 2024-06-25: https://ted.europa.eu/en/notice/-/detail/374443-2024 (196 days). Main road-and-bridge lots followed at 533, 666, 835 and 919 days, for example https://ted.europa.eu/en/notice/-/detail/345894-2025 .
3. Amager motorway widening. Act L 113 enacted 2024-06-11: https://oda.ft.dk/api/Sag(97636)?$format=json . Total-consultancy call 2024-11-21: https://ted.europa.eu/en/notice/-/detail/710960-2024 (163 days). First works call 2026-11-17: https://ted.europa.eu/en/notice/-/detail/798635-2026 (889 days).

**Supplier rule.** When a Danish construction act for one named project is enacted, expect the design tender from the named state builder within about six months and the works tenders from about six months to two and a half years later.

---

### Gate 2. Sweden: government decisions on construction starts (byggstartsbeslut). The "prepare" list WORKS; the "start" list is NOT early

**What it is.** Trafikverket (and Sjöfartsverket for fairways) may not start a named large investment until the Government has put it on a list. Each decision has two lists: objects that "may start construction" in the next three years, and objects that "may be prepared for construction start" (years 4 to 6).

**Who says yes.** The Swedish Government.

**Where it is public.** regeringen.se, as a press release or a "regeringsuppdrag" page with the object lists; no API. Pages fetched (all 200, lists and dates seen):

- 2024-01-18 decision, published 2024-01-19: https://www.regeringen.se/pressmeddelanden/2024/01/regeringen-har-beslutat-att-tio-storre-investeringsobjekt-far-byggstartas/
- 2024-07-04 decision (three "prepare" objects, despite the headline), published 2024-07-04: https://www.regeringen.se/pressmeddelanden/2024/07/regeringen-har-beslutat-att-tre-storre-investeringsobjekt-far-byggstartas/
- 2025-02-06 decision, published 2025-02-11: https://www.regeringen.se/pressmeddelanden/2025/02/regeringen-beslutar-om-byggstarter-for-viktiga-projekt-inom-vag--och-jarnvag/
- 2025-05-28 decision (LI2025/00450), published 2025-05-28: https://www.regeringen.se/regeringsuppdrag/2025/05/beslut-om-byggstarter
- 2026-04-24 decision, page dated 2026-04-24: https://www.regeringen.se/pressmeddelanden/2026/04/regeringen-ger-gront-ljus-till-flera-storre-infrastrukturprojekt/

**How it is dated.** In pairs.csv the signal date is the publication date printed on the page. The before/after windows below were counted from the decision date (0 to 5 days earlier).

**How it is joined.** Buyer is Trafikverket or Sjöfartsverket and the tender title names the listed object.

**Numbers, "may start" list.** 25 objects (10 from 2024-01, 12 from 2025-02, 3 from 2025-05).

- Works call naming the object within 12 months after: 9 of 25.
- Baseline, works call naming the object in the 12 months before: 9 of 25. Four objects are in both groups (a first contract before the decision, another after).
- So: works call only after 5 of 25; only before 5 of 25; both 4 of 25; none within 12 months either side 11 of 25. One more object (Järnvågen) had its works call 419 days before.
- Median lead to the first works call after the decision: 232.5 days (n=8, range 30 to 336). The Norrbotniabanan programme is left out of the median because its hits are programme-wide, not stage-verified.
- Reading: Trafikverket often tenders the works first and signs after the Government's yes. The "start" decision is as often late as early.

**Numbers, "may prepare" list.** 11 objects (2 from 2024-01, 3 from 2024-07, 6 from 2025-02).

- Works call within 12 months after: 1 of 11. Works call at any time after so far: 4 of 11 (cohort is 21 to 34 months old).
- Baseline, works call in the 12 months before: 0 of 11.
- Median lead to the first works call: 539 days (n=4: 356, 469, 609, 791).
- Three of these four moved to the "start" list in 2026-04. For two of them (Malmö godsbangård, Blekinge kustbana) the works call was published before that "start" decision. The "prepare" list is the real early signal.
- For 4 of the 11, a design-consultancy call appeared in the 12 months before the "prepare" decision, so for designers this list is late.

**2026-04-24 round (12 objects, 218 days old, too young for a rate).** Works call after so far: 4 of 12. Works call in the 12 months before: 3 of 12.

**Worked examples.**

1. Malmö godsbangård, track 58. On the "prepare" list published 2025-02-11 (URL above). Works call 2026-02-02: https://ted.europa.eu/en/notice/-/detail/74733-2026 . Lead 356 days. The Government's "start" decision came only on 2026-04-24, after the tender.
2. Blekinge kustbana, passing tracks and higher speed. On the "prepare" list published 2024-01-19 (URL above). Works call 2026-03-20: https://ted.europa.eu/en/notice/-/detail/195933-2026 . Lead 791 days.
3. E4 Gumboda–Grimsmark. On the "start" list published 2024-01-19 (URL above). Works call 2024-12-20: https://ted.europa.eu/en/notice/-/detail/783916-2024 . Lead 336 days.

**Supplier rule.** Watch the "may be prepared for construction start" list, not the "may start" list: an object named there gets its works tender one to two years later, while about a third of the "may start" objects have already been tendered.

---

### Gate 3. Norway: Storting vote on a named state road project. WORKS, short lead

**What it is.** Each large Norwegian state road project needs a Storting decision on building and financing (toll) or on its cost frame. The Government sends a proposition (Prop. S, "Utbygging og finansiering av ..." or "kostnadsramme for ..."), the transport committee reports, the Storting votes.

**Who says yes.** The Storting.

**Where it is public.** Storting open data, no key:
- Case lists: `https://data.stortinget.no/eksport/saker?sesjonid=2024-2025&format=json`
- One case: `https://data.stortinget.no/eksport/sak?sakid=<id>&format=json`
- Votes: `https://data.stortinget.no/eksport/voteringer?sakid=<id>&format=json`
- Human page: `https://www.stortinget.no/no/Saker-og-publikasjoner/Saker/Sak/?p=<id>` (200, shows the proposition number and the committee report date).

**How it is dated.** Signal date = `votering_tid` from the votes API. The proposition is public earlier (see below).

**How it is joined.** Buyer is Statens vegvesen or Nye Veier and the tender title names the road project of the proposition.

**Numbers.** 13 propositions from 2022 to 2026 were listed; 7 named state road projects were voted between 2023-05-23 and 2025-06-03.

- Call naming the project within 12 months after the vote: 7 of 7. Works call: 6 of 7 (the seventh, Oslofjord connection stage 2, has only a services call so far).
- Baseline, call naming the project in the 12 months before the vote: 1 of 7 (Arna–Stanghelle: a consultancy framework and a site-barracks contract).
- Median lead from vote to first call: 121 days (n=7, range 14 to 316). Median to first works call: 124.5 days (n=6, range 18 to 205).
- Earlier signal, NOT verified live: the dates the propositions were presented (2023-03-31, 2024-01-26, 2024-04-05, 2025-04-04) were seen only in search-result snippets of stortinget.no and regjeringen.no; regjeringen.no answered 403 to a direct fetch. If those dates hold, the lead to the first call would be 74 to 376 days, median 181 (n=7). Treat this as unverified.

**What failed inside this gate.** City and regional toll packages (Nedre Glomma, Kristiansandsregionen, Haugesund, Tønsberg-regionen, Kristiansund): 0 of 5 could be joined to a tender, because a package is many small measures and tender titles do not name the package. Two cases from 2022 are older than the mirror, and two from 2025-12 and 2026-06 are too young.

**Worked examples.**

1. E6 Megården–Sommerset. Storting vote on Prop. 44 S (2023-2024) on 2024-04-11: https://www.stortinget.no/no/Saker-og-publikasjoner/Saker/Sak/?p=97342 . Works call 2024-04-29: https://ted.europa.eu/en/notice/-/detail/253454-2024 . Lead 18 days.
2. Rv. 13 Lovraeidet–Rødsliane. Vote on Prop. 88 S (2023-2024) on 2024-06-04: https://www.stortinget.no/no/Saker-og-publikasjoner/Saker/Sak/?p=98332 . Turnkey call 2024-11-07: https://ted.europa.eu/en/notice/-/detail/679294-2024 . Lead 156 days.
3. E39 Kristiansand vest–Røyskår. Vote on Prop. 89 S (2022-2023) on 2023-05-23: https://www.stortinget.no/no/Saker-og-publikasjoner/Saker/Sak/?p=93733 . Nye Veier works call "E39 Mandal–Blørstad" 2023-12-14: https://ted.europa.eu/en/notice/-/detail/757463-2023 . Lead 205 days.

**Supplier rule.** When a Prop. S for one named state road project reaches the Storting, the works tender follows within about four months of the vote, so start preparing when the proposition is tabled, not when it is voted.

---

### Gate 4. Denmark: Finance Committee aktstykker. MOSTLY DEAD

**What it is.** A Danish ministry that wants to spend outside the Finance Act asks the Folketing's Finance Committee in an "aktstykke". It looked like the ideal gate: one document per project with budget and date.

**Where it is public.** Same API: `https://oda.ft.dk/api/Sag?$filter=typeid eq 8`. Fields: `titel`, `nummer`, `periodeid`, `afgørelsesdato` (decision date, used as signal date), `afgørelsesresultatkode`, `paragraf` (ministry).

**Numbers.** 1,967 aktstykker pulled (records updated since 2021-06). 331 match procurement keywords. Of these, 93 are marked "tidligere fortroligt" (confidential when approved, published later) and 57 are information-only. A hand cohort of 46 public aktstykker that name one object, decided 2022-12-21 to 2025-11-27, was matched to TED:

- Call naming the object within 12 months after approval: 3 of 46 (training ship Danmark, army facilities MHMM phase III, Roskilde Tekniske Skole). The Roskilde call is a re-tender; the first call was 344 days before the approval. At any time after so far: 6 of 46.
- Baseline, call naming the object in the 12 months before approval: 7 of 46. In 5 more the purchase had already run (call more than 12 months before, a direct-award notice, or only an award notice). So the tender came first in 12 of 46.
- No TED match: about 30 of 46, mostly IT projects (exact count not measured).
- Median lead for the three forward cases: 272 days.
- Reading: Danish state buyers tender "subject to appropriation" and go to the committee when the price is known. The aktstykke usually confirms a tender; it does not announce one.

**Worked examples.**

1. Army facilities MHMM phase III. Approved 2023-06-29: https://oda.ft.dk/api/Sag(95521)?$format=json . Works call by Forsvarsministeriets Ejendomsstyrelse 2024-05-02: https://ted.europa.eu/en/notice/-/detail/259824-2024 . Lead 308 days.
2. Training ship Danmark renovation. Approved 2023-05-04: https://oda.ft.dk/api/Sag(94983)?$format=json . Calls 2024-01-31 and 2024-02-27: https://ted.europa.eu/en/notice/-/detail/64618-2024 and https://ted.europa.eu/en/notice/-/detail/118852-2024 . Lead 272 and 299 days.
3. Counter-example (lag). Crash tenders for air bases: aktstykke approved 2024-02-29, call https://ted.europa.eu/en/notice/-/detail/286809-2023 published 2023-05-15, 290 days before the approval.

**Supplier rule.** Do not wait for the aktstykke; it is useful only for building projects of self-governing schools and universities and for items that explicitly ask to start a project.

---

### Gate 5. Sweden: regional committee decision before a bus-traffic tender. WEAK, short

**What it is.** Under the Swedish public transport act (2010:1065) a regional public transport authority must decide on a public service obligation ("allmän trafikplikt") for a traffic area before it awards the contract. Some regions also take a separate decision to start the procurement or approve the tender documents.

**Who says yes.** The region's public transport committee.

**Where it is public.** Each region's own site; no common register or API. Pages fetched (200, dates and objects seen):

- Region Värmland decision list: https://www.regionvarmland.se/regionvarmland/resor--trafik/kollektivtrafikmyndighet/allman-trafikplikt and its meeting news pages.
- Västra Götalandsregionen decision list: https://www.vgregion.se/kollektivtrafik/oppet-marknadstilltrade-i-kollektivtrafiken/trafikpliktsbeslut/
- Region Jönköpings län meeting news: https://www.rjl.se/nyheter/nyheter-och-pressmeddelanden/beslut-i-korthet-fran-namnderna-9-10-december-488221/
- Region Sörmland meeting news: https://regionsormland.se/nyheter/nyhetslista/regionala-utvecklingsnamnden-i-korthet-18-juni-2026/

**How it is dated.** Publication date of the meeting news page. For Jönköping only an update stamp is shown and was used.

**How it is joined.** Same region or its traffic company, and the decision names the traffic area in the tender title.

**Numbers.** The cohort was built backwards from bus-traffic tenders 2024 to 2026 (71 such calls in the mirror), so a forward hit rate is not measured. A dated decision was found for 7 contract areas in 4 regions.

- Decision before the tender: 4 of 7 (Värmland twice, Jönköping, Sörmland). Leads 3, 64, 72 and 85 days; median 68.
- Tender before the decision: 3 of 7, all Västra Götaland:
  - Borås city traffic: call 603968-2024, 122 days before the decision.
  - Mellersta Bohuslän: call 140261-2025, 106 days before.
  - Lerum: call 535248-2025, 88 days before.
- Not found or not readable: Region Stockholm (no decision page found); Region Skåne (committee documents answered 403).
- Reading: the law requires the decision before the award, not before the notice, so some regions decide after publishing.

**Worked examples.**

1. Jönköping regional buses 2029–2040. Obligation decided at the meeting of 9–10 December 2025, page stamped 2025-12-15 (URL above). Call for applications 2026-03-10: https://ted.europa.eu/en/notice/-/detail/166344-2026 . Lead 85 days.
2. Värmland buses 2027–2029. Obligation decided 2025-03-03: https://www.regionvarmland.se/regionvarmland/nyhetsarkiv/press/2025-03-03-kollektivtrafiknamnden-i-korthet-3-mars-2025 . Call 2025-05-14: https://ted.europa.eu/en/notice/-/detail/310890-2025 . Lead 72 days.
3. Sörmland west and south 2029. Decision to initiate procurement at the meeting of 2026-06-18, published 2026-06-22 (URL above). Calls 2026-08-25: https://ted.europa.eu/en/notice/-/detail/585078-2026 and https://ted.europa.eu/en/notice/-/detail/586591-2026 . Lead 64 days.

**Supplier rule.** A regional decision on public service obligation or "start procurement" for a bus area means the tender is at most about three months away, and in Västra Götaland it is already out.

---

### DEAD, and why

- **DK confidential aktstykker.** The approvals that do come before the tender (start of a tender with a budget) are sealed until after the contract. Example: the NemKonto replacement was approved 2023-02-02 and tendered 2023-10-20 (https://ted.europa.eu/en/notice/-/detail/635189-2023); the aktstykke became public only about 2025-10. Publication dates here are inferred from neighbouring aktstykke numbers, not read from a field.
- **DK aktstykker as a general early signal.** Tender before approval in 12 of 46, tender after in 3 of 46.
- **SE "may start construction" list on its own.** 9 of 25 after, 9 of 25 before.
- **NO city and regional toll packages.** 0 of 5 joinable to a named tender.
- **NO energy licences (NVE) to Statnett tenders.** api.nve.no has no licence-case endpoint (the case list is a script-rendered page). Of 34 Statnett notices 2023 to 2026 that mention kV, station or line, none is a per-project works call; Statnett buys through qualification systems. No join possible.

### Not measured

- Forward hit rate for Swedish bus decisions; Region Stockholm and Region Skåne decisions.
- Norwegian state-budget start grants for Statsbygg and Forsvarsbygg building projects (tender lists pulled, signal side not fetched), KS2 quality assurance, defence investment propositions, eInnsyn.
- Swedish regional investment decisions.
- Danish bill-introduction dates and Norwegian proposition dates as the earlier signal (gates 1 and 3).
- IT as a sector: the Danish aktstykke cohort contains many IT projects, almost none of which could be joined to a TED call.

### Files

- `pairs.csv`: 87 verified pairs. Tender end verified in the TED mirror (kind = competition, date and title read). Signal end fetched live; status recorded per row.
- `scripts/pairs_def.json` and `scripts/build_pairs.py`: the pair list and the script that checks each tender in the mirror and computes lead days.
- `scripts/win.py` with `dk_lov.json`, `se_items.json`, `se26_items.json`, `no_items_dated.json`, `dk_items.json`: the before/after window counts. Outputs are in `dl/ted/win_*.txt`. The regex hits in those outputs were read by hand; unrelated hits (same place name, other object) are not counted in the numbers above.
- `dl/oda/`, `dl/storting/`, `dl/ted/`: downloaded registers and the Nordic TED extract.
- `../img/nordic_gates_after_vs_before.svg`: after-versus-before bars per gate.

---

## Detail: Germany, Netherlands, Estonia

Written 28 Nov 2026 by the sub-lane; saved by the lane lead from its returned text.

### Summary

Seven approval steps in Germany, the Netherlands and Estonia were tested against the TED mirror. Each one does come before real tenders, typically by 2 to 9 months. None is a reliable predictor on its own: between 3% and 17% of signals are followed by a matching EU-level tender within a year. The council gates and the RTK plan beat their baselines. The RKIK plan and the Dutch credit decisions barely beat a "same thing, the year before" check. Why most approved projects never show up on TED (below EU threshold, national platform, different wording) was not measured.

Method for every gate:
- **Tender side:** first call-for-competition notice per procedure in the TED mirror, same buyer.
- **Match:** shared rare title words, then read by eye.
- **Cohort:** signals dated 2023-01-02 to 2025-11-27 unless stated, so each has a full year to be followed.

### Gate 1: German city council decision papers (Köln, Münster, Bochum)

- **What:** the council or a committee approves the need, the planning or the construction of a named project (Bedarfsfeststellung, Planungsbeschluss, Baubeschluss, Errichtungsbeschluss, Grundsatzbeschluss, Realisierungsbeschluss).
- **Who says yes:** city council, its committees or district councils.
- **Where public:** OParl APIs, paged by month with `created_since` / `created_until`:
  - Köln: https://ratsinformation.stadt-koeln.de/oparl/bodies/stadtverwaltung_koeln/papers
  - Münster: https://oparl.stadt-muenster.de/bodies/0001/papers
  - Bochum: https://bochum.ratsinfomanagement.net/webservice/oparl/v1.1/body/1/paper
- **Fields and dating:** `reference`, `name`, `paperType`, `date`, `created`. Signal date is the later of `date` and `created`; `date` is often weeks after `created`, so leads are conservative.
- **Join:** same city as TED buyer and the same named project in both titles.

| | Köln | Münster | Bochum |
|---|---|---|---|
| Papers harvested (2022-07 to 2026-11) | 18,451 | 3,657 | 13,158 |
| Gate papers | 302 | 163 | 130 |
| City TED procedures | 587 | 806 | 540 |
| Cohort signals | 214 | 108 | 84 |
| Auto hit within 365 d | 21 (10%) | 18 (17%) | 6 (7%) |
| Eye-checked hit within 365 d | 18 (8%) | 7 (6%) | 4 (5%) |
| Median lead | 185 d (auto) | 142 d (eye) | 115 d (auto) |
| Baseline: other decision papers (auto) | 57/1717 (3%) | 30/1284 (2%) | 31/1189 (3%) |
| Baseline: other paper types (auto) | 12/995 (1%) | 23/827 (3%) | 15/985 (2%) |
| Signals from 2024 on: tender after / tender in year before | 13 / 10 of 134 | 12 / 4 of 70 | 4 / 1 of 68 |

- **Köln detail:** 20 of the 21 auto hits lead by 30 days or more. Within 730 days, 21 are true by eye. The second baseline row for Köln is a sample of Mitteilungen.
- **Köln by paper type (auto):** Bedarfsfeststellung 8/58 (all 8 true by eye, median 187.5 d), Planungsbeschluss 5/35, Baubeschluss 6/93, Beschaffung 1/8, Vergabe/Ausschreibung 1/10, Mittelfreigabe 0/10.
- **Münster detail:** 9 are true within 730 days. Two months (2023-05, 2025-03) still have a failed page.
- **Bochum detail:** in one of the 4 eye-checked hits the main works tender was published 23 days before the decision. Bochum titles rarely carry decision words, so the gate there is "decision paper with Neubau / Sanierung / Erweiterung or a decision word". Five months have a failed page.
- **Baselines were not eye-checked.** They are auto matches only.

Worked examples:
- **Köln 3722/2024, general refurbishment of the Tunisstraße tunnel:** 2025-04-09 https://ratsinformation.stadt-koeln.de/vo0050.asp?__kvonr=124663 → 2026-02-18 https://ted.europa.eu/en/notice/-/detail/113966-2026 (315 d).
- **Köln 2001/2023, firefighter protective clothing:** 2023-09-15 https://ratsinformation.stadt-koeln.de/vo0050.asp?__kvonr=115971 → 2023-11-15 https://ted.europa.eu/en/notice/-/detail/694441-2023 (61 d).
- **Münster V/0099/2023, new refugee reception building:** 2023-04-12 https://www.stadt-muenster.de/sessionnet/sessionnetbi/vo0050.php?__kvonr=2004052457 → 2023-11-17 https://ted.europa.eu/en/notice/-/detail/700610-2023 (219 d).
- **Münster V/0115/2023, school furniture framework:** 2023-02-17 https://www.stadt-muenster.de/sessionnet/sessionnetbi/vo0050.php?__kvonr=2004052478 → 2023-04-28 https://ted.europa.eu/en/notice/-/detail/253644-2023 (70 d).
- **Bochum 20232340, Stadtpark refurbishment:** 2023-09-28 https://bochum.ratsinfomanagement.net/webservice/oparl/v1.1/body/1/paper/78617 → 2024-08-05 https://ted.europa.eu/en/notice/-/detail/468261-2024 (312 d). The Bochum human-readable page returns 403 to scripts, so the OParl record is the signal URL.

**Supplier rule:** when a Köln committee passes a "Bedarfsfeststellungsbeschluss" or a Münster committee a "Baubeschluss" for a named school, bridge or system, expect the city's EU tender for it about 5 to 6 months later in roughly one case in twelve to sixteen.

### Gate 2: Dutch council and water-board credit decisions

- **What:** a council, provincial assembly or water-board assembly votes a credit for a named project (voorbereidingskrediet, investeringskrediet, kredietaanvraag, kredietvoorstel, uitvoeringskrediet).
- **Where public:** https://openbesluitvorming.nl/api/search?query=<term>&dateFrom=&dateTo=&limit=100&offset=&entityType=Document
  - Fields: `entityId`, `organization`, `sortDate`, `title`, `downloadUrl`.
  - https://openbesluitvorming.nl/api/entities/<id> gives `sourceUrl` at the body's own meeting system.
  - Rate limit is 60 requests a minute. The old api.openraadsinformatie.nl host times out.
- **Dating:** signal date is `sortDate`, the meeting date the document is filed under. Papers are normally published some days earlier, so leads are slightly conservative.
- **Join:** same municipality, province or water board as TED buyer, and the same project name.

Numbers:
- **Harvest:** 4,981 documents with "krediet" in the title, 2023-01 to 2026-06; 1,814 unique body+project signals; 1,636 with a TED buyer.
- **Cohort (1,409 signals):** auto hit within 365 d 51 (3.6%); eye-checked 41 (2.9%); median lead 149 d (eye); 34 of 41 lead by 30 days or more.
- **Shuffle baseline:** the same titles assigned to another municipality give 0/1409, so the match is specific.
- **Direction check:** on the 904 signals from 2024 on, 32 had a matching tender in the year after and 26 in the year before (24 only before). The credit document is tied to the project, but it is almost as often after the tender as before it.
- **By word (eye-checked hits / cohort):** investeringskrediet 9/143, kredietvoorstel 3/69, kredietaanvraag 10/320, voorbereidingskrediet 12/420, uitvoeringskrediet 1/117.
- **Lag examples (tender first):**
  - Amsterdam zero-emission refuse trucks: tender 2024-09-09, credit decision 2024-11-13.
  - Heerenveen Bernesintrum: preparation credit 2025-01-07, tender 2025-10-21, execution credit 2025-10-28.

Worked examples:
- **Nijmegen, school and library Hof van Holland, release of remaining credit:** 2025-04-08 https://api1.ibabs.eu/publicdownload.aspx?site=Nijmegen&id=f97a279e-0d84-4793-bdee-a06fd07ed9ac → construction tender 2025-09-09 https://ted.europa.eu/en/notice/-/detail/587490-2025 (154 d).
- **Papendrecht, greener vehicle fleet for the neighbourhood maintenance team:** 2023-09-28 https://raad.papendrecht.nl/api/v1/meetings/654/documents/11341 → 2024-06-28 https://ted.europa.eu/en/notice/-/detail/386040-2024 (274 d).
- **Utrecht, mobility hub Papendorp:** preparation credit 2023-02-09 https://api1.ibabs.eu/publicdownload.aspx?site=Utrecht&id=08219b40-2f31-4aea-a30a-467e918c9d80 → design-team tender 2023-04-03 https://ted.europa.eu/en/notice/-/detail/198034-2023 (53 d).

**Supplier rule:** watch for "voorbereidingskrediet" or "investeringskrediet" for a named building; the design-team or works tender follows in about 5 months when it comes. Ignore "uitvoeringskrediet", which usually comes after the tender.

### Gate 3: RKIK (Estonian Centre for Defence Investments) procurement plan

- **What:** the buyer's own published plan; rows with status "Tulekul" (upcoming) and no procurement number yet.
- **Where public:** https://www.kaitseinvesteeringud.ee/hankeplaan/ (columns: project name, status, field, publication quarter, expected value, procurement number).
- **Dating:** the first Wayback capture in which the row appears. 16 usable captures from 2024-11-02 to 2026-06-06. Rows may have been public earlier, so leads are minimums.
- **Join:** same buyer and the row title equals or nearly equals the TED title.

Numbers:
- **Rows:** 371 distinct, 159 upcoming at first sight, 235 RKIK procedures on TED.
- **Cohort (first seen up to 2025-11-27, 93 rows):** true TED call afterwards 12 (13%), within 365 d 11 (12%); median lead 115 d.
- **Baseline:** the same rows matched in the 365 days before, 9/93 (10%). The gate barely beats it; many rows are recurring buys.
- **On-page confirmation:** 13 of the 93 later received a procurement number on the page itself.
- **All upcoming rows:** 17 true pairs, median 133 d.

Worked examples:
- **Measuring and test instruments (EUR 5M):** 2025-02-09 https://web.archive.org/web/20250209133036/https://www.kaitseinvesteeringud.ee/hankeplaan/ → 2025-06-18 https://ted.europa.eu/en/notice/-/detail/392381-2025 (129 d).
- **Ballistic body protection for the Rescue Board:** 2026-04-16 https://web.archive.org/web/20260416120135/https://www.kaitseinvesteeringud.ee/hankeplaan/ → 2026-10-08 https://ted.europa.eu/en/notice/-/detail/695675-2026 (175 d).
- **Tallinn national defence building (EUR 10M):** 2024-11-02 https://web.archive.org/web/20241102215430/https://www.kaitseinvesteeringud.ee/hankeplaan/ → 2025-01-28 https://ted.europa.eu/en/notice/-/detail/57102-2025 (87 d).

**Supplier rule:** an RKIK plan row marked upcoming turns into a TED tender with the same title in about one case in eight, roughly 4 months later; treat it as a watch list, not a forecast.

### Gate 4: RTK (Estonian State Shared Service Centre) central procurement plan 2026

- **What:** RTK's plan of procurements it will run for ministries and agencies.
- **Where public:** https://pilv.rtk.ee/s/8aSQfM5F9ZC2Pji (Hankeplaan_2026.xlsx; agency, title, value, contract date).
- **Dating:** file modification time in the share, 2026-03-10. This is weak, with no archived copy to confirm it.
- **Join:** buyer is RTK or the named agency, and the title matches.

Numbers:
- **Hit rate:** 25 of 357 rows (7%) followed by a TED call after 2026-03-10; all 25 eye-checked.
- **Lead:** median 66 d; 21 of 25 lead by 30 days or more.
- **Baseline:** same rows matched in the 262 days before, 15/357 (4%).
- **By value:** rows of EUR 143,000 or more, 17/127 (13%) against 8/127 before; smaller or no value, 8/230.
- **Cohort age:** only about 8.5 months old, not a full year.

Worked examples (signal URL is the share above, 2026-03-10):
- **Tax accounting service development (EUR 10M, row 216):** → 2026-05-15 https://ted.europa.eu/en/notice/-/detail/334387-2026 (66 d).
- **State unified finance software as SaaS (EUR 5M, row 226):** → 2026-05-19 https://ted.europa.eu/en/notice/-/detail/341539-2026 (70 d).
- **Heritage meadow restoration 2026-2029 (EUR 4M, row 98):** → 2026-05-15 https://ted.europa.eu/en/notice/-/detail/333988-2026 (66 d).

**Supplier rule:** an RTK plan row above the EU threshold appears on TED under nearly the same title about 2 months after the plan in roughly one case in eight.

### Gate 5: Dutch defence letters to parliament (dossier 27830) — mostly DEAD

- **What:** the ministry tells parliament a project passes its need or study phase (A-, B- or D-letter).
- **Where public:** https://gegevensmagazijn.tweedekamer.nl/OData/v4/2.0/Document (dossier 27830, field `Datum`); text at https://zoek.officielebekendmakingen.nl/kst-27830-<n>.html.
- **Numbers:** 168 documents from 2022-06 to 2026-11. 57 project letters up to 2025-11-27 cover about 44 projects. A TED call naming the same project was found for 4 (9%), with leads of 158, 215, 257 and 403 d. Baseline not measured.
- **Why dead:** most projects are bought government-to-government, by foreign military sales or single source. Award-only notices exist for the transport aircraft, trucks and a simulator, and one counter-drone letter states a single-source procedure.

Worked examples:
- **Initial flight training capacity:** https://zoek.officielebekendmakingen.nl/kst-27830-384.html (2023-01-26) → https://ted.europa.eu/en/notice/-/detail/521246-2023 (2023-08-29, 215 d).
- **Landing craft replacement:** https://zoek.officielebekendmakingen.nl/kst-27830-390.html (2023-03-22) → https://ted.europa.eu/en/notice/-/detail/733647-2023 (2023-12-04, 257 d).
- **Operational training infrastructure:** https://zoek.officielebekendmakingen.nl/kst-27830-459.html (2025-02-03) → https://ted.europa.eu/en/notice/-/detail/453266-2025 (2025-07-11, 158 d).

### DEAD or not attempted

- **Estonia, structural-fund supported projects list (pilv.rtk.ee, 23,355 projects):** the export has no decision or publication date, so a signal date cannot be proven.
- **Estonia, KIK project export:** URL returns 404.
- **Köln "Mittelfreigabe" papers:** 0/10. Köln "Vergabe von / Ausschreibung" papers: 1/10.
- **Dutch "uitvoeringskrediet":** 1/117 eye-checked, and it tends to follow the tender.
- **Not attempted:** German e-bus funding notices, Bundestag large-procurement approvals, gigabit broadband funding, Dutch MIRT / Tracébesluit, Estonian government orders, RKAS procurement plan.
- **Sector coverage gaps:** no broadband gate. Vehicles has only 3 pairs and defence only 8.

### Pairs file

- **Path:** /bulk2/runs/prompthack-viran/work/w3-gates-wide/denlee/pairs.csv — 133 rows.
- **By gate:** Köln 21, Münster 9, Bochum 5, Dutch credit 52, RKIK 17, RTK 25, Dutch defence letters 4.
- **By sector:** construction 43, other 27, education 19, IT 11, transport 11, water 10, defence 8, vehicles 3, health 1.
- **Leads:** median 142 d; 120 lead by 30 days or more, 82 by 90 days or more.
- **Signal URLs:** all fetched live. The one exception class is noted in the status column: for 9 Dutch documents the original link returned 403 and the openbesluitvorming.nl copy returned 200.
- **Plausible-only links:** 7 pairs are marked "link plausible, not certain" in the note column.
- **Scripts and data:** /bulk2/runs/prompthack-viran/work/w3-gates-wide/denlee/scripts and /bulk2/runs/prompthack-viran/work/w3-gates-wide/denlee/dl.

---

## Detail: Germany, federal electric-bus grant list

Written 28 Nov 2026 by the lane lead. Everything was fetched and counted today.

### What the gate is
- Who says yes: the funder. A German bus operator that wants federal money for electric or hydrogen buses must first be selected in a funding call of the federal transport ministry. The grant rules oblige the recipient to buy by public tender, so even small private bus companies appear as buyers on TED.
- Where public: the ministry publishes the list of recipients of each call as a PDF with the company name, the grant amount, the number of buses and whether charging infrastructure is included. Call of 2025: https://www.bmv.de/SharedDocs/DE/Anlage/K/presse/zuwendungsempfaenger-busse-und-infrastruktur-2025.pdf?__blob=publicationFile (151 recipients, 1,887 buses, EUR 417 million; the totals in the PDF equal the totals in the press release).
- Signal date: 24 February 2026. The PDF says "as of 24.02.2026" and is linked from press release 015/2026 of that day (https://www.bmv.de/SharedDocs/DE/Pressemitteilungen/2026/015-schnieder-foerderung-elektrobusse.html), which the Internet Archive captured on 2026-02-24 (http://web.archive.org/web/20260224180452/https://www.bmv.de/SharedDocs/DE/Pressemitteilungen/2026/015-schnieder-foerderung-elektrobusse.html).
- Tender side: all German bus tenders in the TED mirror from 2024 to 27 Nov 2026 (743 procedures with a bus product code, first notice per procedure). Join rule: the tender buyer is the grant recipient named in the list and the tender is for buses with electric or hydrogen drive. The matches were read by hand; 12 buyer-name confusions and all diesel or plant-oil bus tenders were removed.

### Numbers
- Followed: 71 of 151 recipients (47%) published a tender for electric or hydrogen buses in the 276 days after the list (to 27 Nov 2026). Recipients of 10 buses or more: 28 of 60.
- How early: median 125 days after the list (middle half 97 to 128 days); 66 of 71 by 30 days or more, 56 of 71 by 90 days or more. More tenders will still come: the cohort is only nine months old.
- Near-exact join: for 33 of the 71 the tender title carries the same number of buses as the grant row (for example Rheinbahn: 75 buses in the list, "40 articulated and 35 solo battery buses" in the tender).
- Baseline, the same search in the 276 days BEFORE the list: 19 of 151 (13%), not hand-cleaned. These are mostly recipients who had their grant notice before the public list (for example Ruhrbahn: tender for 52 fuel-cell buses 42 days before the list that shows 52 buses).
- Control group, the 322 other German bus buyers on TED: 75 with an electric or hydrogen bus tender after the date, 46 before. So tenders rose 1.6 times in general and 3.7 times among the listed recipients.
- 86 pairs in the pairs file (some recipients published several procedures).

### Examples
- Rheinbahn (Düsseldorf), 75 buses in the list of 2026-02-24 → tender "40 articulated and 35 solo battery buses" 2026-03-27, https://ted.europa.eu/en/notice/-/detail/212909-2026, 31 days.
- Neunkircher Verkehrs GmbH, 21 buses → tender "21 solo battery buses" 2026-07-01, https://ted.europa.eu/en/notice/-/detail/450891-2026, 127 days.
- Behles Bus (private operator), 10 buses → tender "10 low-floor solo buses with electric drive" 2026-07-01, https://ted.europa.eu/en/notice/-/detail/450675-2026, 127 days.

### What a supplier can do with it
- On the day the list appears, each row is a named buyer with a number of buses and a budget; about half tender within nine months, most of them four months later. A bus maker, a charger supplier or a depot contractor can call all 151 that week.
- The earlier lists (six calls since 2021, 334 companies) are published only as one merged table without dates, so the older calls could not be measured the same way.

### Limits
- One call, one date. The measurement window is 276 days, not a full year.
- The list of 24 February is later than the individual grant notices; 13% had already tendered.

### Files
- debus/dl/z2025.pdf and .txt (the list), debus/recipients2025.json, debus/de_bus_notices.json, debus/measure.py, before.py, build.py, debus/stats.json, debus/pairs.csv (86 rows). Picture of the list: img/de-ebus-grant-list-2025-page1-1.png.

---

## Detail: United States

**Correction of 28 Nov 2026, 19:56 UTC (lane lead).** The SAM.gov extract used below is complete only from 1 October 2022. All pairs of this lane were rechecked against the full archive from October 2017 (usfr/sam_full_slim.parquet). Four projects had been tendered before their list under another solicitation number and are no longer pairs: G/ATOR support facilities at Dam Neck (first solicitation 2021-07-02), Joint Integrated Test and Training Center at JBER (2023-01-31), Vertical Skills facility at Joint Base McGuire-Dix-Lakehurst (2022-03-31) and Ghiglione Bridge in Denali (2020-08-06). The FY2025 C-1 result becomes 26 of 132 within 12 months and 39 of 132 within 24 months (was 28 and 41); the FY2024 C-1 result 18 of 143 within 12 months and 26 within 24 months (was 19 and 27); the Interior list 15 of 137 within 24 months (was 16). The numbers in the text below are the first measurement.


Written 2026-11-28 (UTC). Everything below was fetched and computed today. Organisations only.

- Scripts: `/bulk2/runs/prompthack-viran/work/w3-gates-wide/us/scripts/`
- Downloads: `/bulk2/runs/prompthack-viran/work/w3-gates-wide/us/dl/`
- Intermediate results: `/bulk2/runs/prompthack-viran/work/w3-gates-wide/us/out/`
- Pairs: `/bulk2/runs/prompthack-viran/work/w3-gates-wide/us/pairs.csv` (194 rows)
- Picture: `/bulk2/runs/prompthack-viran/work/w3-gates-wide/img/us-milcon-c1-fy2025-page-mountain-home-cdc-211.png`

### Summary

| Gate (who says yes) | Signals (n) | Followed by a tender | Median lead | Baseline | Tender before signal | Verdict |
|---|---|---|---|---|---|---|
| 1. DoD budget "C-1" list: Pentagon and White House put a named construction project at a named base into the President's Budget | FY2025: 132 matchable (FY2024: 143, FY2026: 139) | FY2025: 28 of 132 (21%) in 12 months, 41 of 132 (31%) in 24 months by exact name; 56 of 132 (42%) with a looser rule | 338 days (IQR 230–450); 401 days to the solicitation itself | 12 months before: 5 of 132 (4%). Random other base: 3 of 132 (2%) | 5 of 132 | PROVEN |
| 2. Congress adds a project the Pentagon did not request (NDAA conference table) | 71 matchable construction adds, FY2024 | 9 of 71 (13%) in 12 months, 13 of 71 (18%) in 24 months | 278 days (IQR 159–671), n=14 | 12 months before: 1 of 71. Random other base: 0 of 71 | 1 of 71 | PROVEN, weaker |
| 2b. Congress adds design money only ("P&D") | 72 matchable | 5 of 72 (7%) in 24 months, 9 of 72 (13%) ever | 938 days (n=6) | Random other base: 4 of 72 (6%) | 4 of 72 | DEAD inside 2 years |
| 3. Interior Legacy Restoration Fund list (Great American Outdoors Act) | 137 projects (FY2024: 56, FY2025: 81) | FY2024: 8 of 56 (14%) in 24 months, 12 of 56 ever, 10 right on reading. FY2025: 8 of 81 (10%) in 24 months, 10 ever, 8 right | 540 days (range 155–1,339) | 12 months before: 1 of 56 and 2 of 81. Random other park: 0 of 137 | 1 of 56, 2 of 81 | PARTIAL: very early, clean, low coverage |
| 4. Harris County, Texas, Commissioners Court approves "project scheduled for advertisement" | 438 job numbers, Jul 2022–May 2026 | 434 of 438 (99%) on the county portal under the same job number | 18 days from court date to bid CLOSING (IQR 6–27) | Exact identifier. Coverage: 465 of 1,534 portal tenders (30%) had a court item | publication date not measured (bot check) | DEAD as early warning |
| 5. New York City capital plan: first appearance of a project ID | 2,024 new IDs, editions 2021–2023; 495 managed by the three agencies whose tenders carry the ID | All: 63 of 2,024 (3%) in 24 months. Three agencies: 36 of 495 (7%) in 12 months, 62 of 495 (13%) in 24 months. Water and sewer: 32 of 154 (21%) | 392 days (IQR 258–530), n=57 | Projects already 3 years in the plan: 38 of 1,087 (3%) in 24 months | 2 of 495 | PARTIAL: exact ID, real lead, water/sewer/streets only; open dataset stopped Oct 2023 |

Sectors in pairs.csv: defence 69, transport 53, water 48, construction 11, education 6, energy 4, IT 2, health 1.

**One rule a supplier can act on:** when a construction project at a named base appears in the Pentagon's C-1 budget list, put it on a watchlist for the Corps of Engineers district or NAVFAC command serving that base. About one in three (31–42%) gets a presolicitation on SAM.gov within two years, typically 8 to 15 months after the list, against 4% in the year before the list.

### Gate 1: DoD Construction Programs (C-1)

**What it is.** No military construction project above the minor-construction limit can be tendered until Congress has authorised and funded it by name. The first public yes is the Pentagon's: the C-1 exhibit of the President's Budget lists every requested project with state, service, installation, project name and amount.

**Where it is public.** `https://comptroller.defense.gov/Portals/45/Documents/defbudget/FY<year>/FY<year>_c1.pdf`. The site answers HTTP 403 to this box, so Internet Archive copies were used; they also prove the date. Signal date S = first archive capture.
- FY2024: 2023-03-14, https://web.archive.org/web/20230314202143/https://comptroller.defense.gov/Portals/45/Documents/defbudget/FY2024/FY2024_c1.pdf
- FY2025: 2024-03-11, https://web.archive.org/web/20240311210124/https://comptroller.defense.gov/Portals/45/Documents/defbudget/FY2025/FY2025_c1.pdf
- FY2026: 2025-07-05, https://web.archive.org/web/20250705125016/https://comptroller.defense.gov/Portals/45/Documents/defbudget/FY2026/FY2026_c1.pdf
- Parsed from the "as Requested" section with `scripts/parse_c1.py`.

**Tender side.** SAM.gov Contract Opportunities public extracts: 1,549,295 notices, of which 71,486 are Department of Defense construction notices. "Tender" = Presolicitation, Solicitation or Combined Synopsis/Solicitation. Sources Sought is not counted. Postings from 2023 are about 82% complete and 2022 is thin, so the FY2024 cohort and any "before" window reaching into 2022 are under-counted.

**Join rule.** Same installation (one of the two rarest words of its name appears in the notice) and every significant word of the project name appears in the notice title or the first 3,000 characters of the description, at least two in the title (`scripts/milcon_match.py`). Planning and design lines, minor construction, family housing, cost-to-complete lines and unspecified locations are excluded first.

| Cohort (S) | Matchable | ≤12 months | ≤24 months | Ever | 12 months before S | Wrong-base placebo, 24 months | Median lead | Sources Sought after S |
|---|---|---|---|---|---|---|---|---|
| FY2024 (2023-03-14) | 143 | 19 (13%) | 27 (19%) | 37 (26%) | 3 (under-counted) | 1 | 395 d (IQR 261–897), n=35 | 25 |
| FY2025 (2024-03-11) | 132 | 28 (21%) | 41 (31%) | 43 (33%) | 5 (4%) | 3 (2%) | 338 d (IQR 230–450), n=38 | 30 |
| FY2026 (2025-07-05) | 139 | 23 (17%) | cohort 17 months old | 25 | 7 (5%) | 0 | 230 d (IQR 171–280), n=22 | 15 |

- **Lead to the solicitation proper:** median 464 d (FY2024, n=32), 401 d (FY2025, n=32), 271 d (FY2026, n=20).
- **Looser rule** (two thirds of the project words, `scripts/milcon_match_relaxed.py`):
  - FY2025: 38 of 132 (29%) in 12 months and 56 of 132 (42%) in 24 months; before-window 9 (7%); placebo 5 (4%).
  - FY2024: 45 of 143 (31%) in 24 months.
  - FY2026: 33 of 139 (24%) in 12 months against 13 (9%) before.
  - Of the 17 extra FY2025 matches read, about 15 are the right project and 2 are a sister project.
- **Precision of the strict rule:** all 96 strict matches with no earlier tender were read; 8 are wrong or doubtful, 88 right (92%). The 8 are left out of pairs.csv. The hit rates above are not corrected for this.
- **Tender before the signal:** 5 of 132 (FY2025), 10 of 139 (FY2026). These are mostly later increments ("Inc 2", "Inc 3") of a project tendered when increment 1 was funded. Skip lines marked "Inc" above 1.
- **Why not 100%:** Navy notices often carry only the P-number, Air Force projects are renamed, and some projects are ordered under existing multiple-award contracts. Recall against a hand-built truth set: not measured.

**Worked examples.**
- **Child Development Center @ Mountain Home AFB ($40.0M):** signal 2024-03-11, https://web.archive.org/web/20240311210124/https://comptroller.defense.gov/Portals/45/Documents/defbudget/FY2025/FY2025_c1.pdf (page picture in img/) → Presolicitation 2025-04-17 (402 days), W912DW-25-R-1002, https://sam.gov/opp/6f20d76a1fc34580b5d6734fdd16c959/view. This is a hand match: the automatic rule cannot match this base name, so it is not in the hit counts.
- **Cybersecurity Operations Facility @ Fort Meade:** signal 2023-03-14, https://web.archive.org/web/20230314202143/https://comptroller.defense.gov/Portals/45/Documents/defbudget/FY2024/FY2024_c1.pdf → Presolicitation 2024-12-26 (653 days), https://sam.gov/opp/4c22fbfea71d46d58167bad4d2e2f97c/view
- **Ambulatory Care Center INC 1 @ Guantanamo Bay Naval Station:** signal 2023-03-14 (same FY2024 URL) → Presolicitation 2023-10-25 (225 days), "P9837 AMBULATORY CARE CENTER", https://sam.gov/opp/5c78499466604d6da52124d9296f267d/view
- **Fuel Pier @ Beaufort:** signal 2024-03-11 (FY2025 URL above) → Presolicitation 2025-02-27 (353 days), "P502 Replace Fuel Pier, Marine Corps Air Station Beaufort", https://sam.gov/opp/561f143d42304b53be9f79df25dca66d/view

**Rule.** A project line in the C-1 (not marked "Inc 2+") → expect a presolicitation 8–15 months later; 31% (exact name) to 42% (loose name) within 24 months against 4–7% in the year before. A Sources Sought notice often comes first (30 of 132 FY2025 projects) and is the moment to respond.

### Gate 2: Congress adds a military construction project

**What it is.** The NDAA conference report prints, per project, the budget request and the conference agreement. A row with request 0 and agreement above 0 exists only because Congress said yes.

**Where it is public.** H. Rept. 118-301, "ordered to be printed" 2023-12-06 (date printed in the document; the act was signed 2023-12-22): https://www.govinfo.gov/content/pkg/CRPT-118hrpt301/html/CRPT-118hrpt301.htm. Table "SEC. 4601. MILITARY CONSTRUCTION", parsed with `scripts/parse_ndaa.py`: 493 rows, 251 with request 0 and agreement above 0. Of those, 104 are construction projects and 85 are "(P&D)" design-only lines; the rest are cost-to-complete. S = 2023-12-06.

**Join rule.** Same as gate 1.

**Numbers, construction adds.** 78 after exclusions, 71 matchable.
- Tender within 12 months: 9 of 71 (13%). Within 24 months: 13 of 71 (18%). Ever: 15 (21%).
- 12 months before S: 1 of 71. Wrong-base placebo: 0 of 71.
- Median lead 278 days (IQR 159–671, n=14). Sources Sought after S: 10.

**Numbers, design-money adds.** 77, 72 matchable. Tender within 24 months 5 of 72 (7%), ever 9 (13%); placebo 4 of 72 (6%); 4 had a tender before S. Median lead of the 6 clean ones is 938 days. DEAD inside two years: the hit rate equals the placebo. The 6 rows are in pairs.csv as `us-ndaa-milcon-design-add`.

**Not measured:** FY2025 and FY2026 adds.

**Worked examples** (signal URL is the govinfo link above, 2023-12-06).
- **Microgrid and Backup Power @ Naval Base San Diego** → Solicitation 2024-03-15 (100 days), "P1301 MICROGRID AND BACKUP POWER (ERCIP)", https://sam.gov/opp/10f28d78849b4e209f548f381194660b/view
- **Network Enterprise Center @ Fort Hunter Liggett** → Presolicitation 2024-05-02 (148 days), https://sam.gov/opp/957875eda39048918e12b76ccbc01984/view
- **Redundant Electrical Supply @ Buckley Space Force Base** → Presolicitation 2024-06-24 (201 days), https://sam.gov/opp/8bcc951bcc3d4d9593bef876fde442b8/view
- **Child Development Center @ Fort Liberty** → Presolicitation 2024-11-08 (338 days), https://sam.gov/opp/fd37fa36dda74185bea605d70529e4d1/view

**Rule.** A construction row with request 0 in the NDAA conference table → tendered 5–22 months later in about one case in five. These projects are in no forecast and no budget book, so the table is the first public trace.

### Gate 3: Interior Legacy Restoration Fund project list

**What it is.** Large repair projects in national parks, refuges, public lands and Indian schools are paid from the Legacy Restoration Fund. Interior must put each project by name on a yearly list that goes to Congress with the budget.

**Where it is public.**
- FY2024 list, first archive capture 2023-03-14 (S): https://web.archive.org/web/20230314023922/https://www.doi.gov/sites/doi.gov/files/fy2024-bib-apx-d-national-parks-and-public-land-lrf-from-2024-bib-508.pdf
- FY2025 list: https://www.doi.gov/sites/default/files/documents/2024-03/fy2025-508-bib-apx-d-national-parks-and-public-land-lrf-2025-bib.pdf. No archive capture was found, so S is set to 2024-03-31, the last day of the upload month in the URL.
- Parsed with `scripts/parse_bib.py`: 137 projects (FY2024: 27 NPS, 16 BLM, 11 FWS, 2 BIE; FY2025: 56 NPS, 19 BLM, 4 FWS, 2 BIE).

**Tender side.** 58,730 SAM.gov notices of Interior and of Transportation (park roads are tendered by the Federal Highway Administration).

**Join rule.** Same park or district (or same state with at least three project words) and at least three quarters of the significant title words in the notice, two of them in the notice title (`scripts/gaoa_match_relaxed.py`). The exact-name rule finds 6 of 56 and 5 of 81.

**Numbers.**
- FY2024 list: within 12 months 2 of 56, within 24 months 8 of 56 (14%), ever 12 of 56 (21%). On reading, 10 are right and 2 wrong (a toilet-cleaning service, a hangar lease). Median lead 540 days (range 155–1,339).
- FY2025 list: within 12 months 1 of 81, within 24 months 8 of 81 (10%), ever 10 of 81 (12%); 8 right. Median lead 549 days.
- Baseline, 12 months before S: 1 of 56 and 2 of 81. Random other park in another state: 0 of 137.
- Share of projects never tendered: not measured.

**Worked examples.**
- **El Portal Wastewater Treatment Facility @ Yosemite:** FY2024 URL above, 2023-03-14 → Presolicitation 2024-09-16 (552 days), https://sam.gov/opp/b7cd7a0184734258820a72b56ae0e8a1/view
- **Power distribution line, Kettle Falls Hotel @ Voyageurs:** 2023-03-14 → Presolicitation 2024-08-19 (524 days), https://sam.gov/opp/a5522378dbf64dab935f31e7c9619aae/view
- **Ghiglione Bridge @ Denali:** FY2025 URL above, 2024-03-31 → Presolicitation 2025-08-20 (507 days), https://sam.gov/opp/5165d402cd2843e3ac04c7a9ffa136db/view
- **Main water distribution system @ Carlsbad Caverns:** 2024-03-31 → Presolicitation 2025-09-29 (547 days), https://sam.gov/opp/1c3372d48e68485ba73377e3e77c917d/view

**Rule.** A named park project on the list → a presolicitation 1.5 to 2.5 years later. Use it as a long-range pipeline for water, wastewater, road and historic-building contractors, not as a timing signal: we find the tender within two years in only 10–14% of cases.

### Gate 4: Harris County (Houston), Texas — DEAD as early warning

**What it is.** The county Purchasing Agent asks the Commissioners Court to approve each "project scheduled for advertisement" with its job number.

**Where it is public.** Legistar web API, no key: `https://webapi.legistar.com/v1/harriscountytx/matters`, filter `MatterTypeName eq 'Proposals/Bids'`. The title ends in a six-digit job number, e.g. (250034) = job 25/0034; the court date is MatterAgendaDate. 814 matters since June 2022, 503 advertisement requests, 498 job numbers.

**Tender side.** https://harriscountytx.bonfirehub.com/PublicPortal/getPastPublicOpportunitiesSectionData (2,252 past tenders; ReferenceID = job number; closing date only). The tender pages sit behind a "verify you are human" check, which was not bypassed, so the publication date was not measured.

**Join.** Exact job number.

**Numbers.**
- 438 job numbers with court dates 2022-07-01 to 2026-05-31; 434 (99%) are on the portal (2022: 41 of 43, 2023: 106 of 107, 2024: 122 of 122, 2025: 109 of 110, 2026: 56 of 56).
- Court date to bid closing: median 18 days (IQR 6–27). 224 close 14 or more days after, 95 close 28 or more days after, 76 close on or before the court date.
- From the date the item was filed: median 31 days.
- Coverage the other way: 465 of 1,534 portal tenders (30%) had a court item.

**Verdict.** The approval is certain but simultaneous with the tender. Example: court file 25-1357 on 2025-03-05, job 25/0034, renovation of buildings at the Seabrook Youth Village (estimated $9.6M), closing 2025-04-21, https://harriscountytx.bonfirehub.com/opportunities/172956. No rows in pairs.csv.

**Other Legistar clients probed, not measured:** Monterey, Santa Barbara and Fresno counties ("authorize advertising for bids"), Phoenix ("Request to Issue"), LA Metro (board authorisations to solicit rail vehicles and EV charging).

### Gate 5: New York City capital plan, first appearance of a project ID — PARTIAL

**What it is.** Three times a year the Mayor's Office of Management and Budget publishes the Capital Commitment Plan. Until October 2023 it also published every project's schedule as open data ("Capital Project Detail Data - Milestones": 14 editions, 2019-04-25 to 2023-10-26, about 5,300 project IDs each).

**Who says yes.** The budget office, which gives the project an ID and money in the plan.

**Signal.** A project ID that is in an edition and in no earlier one. Signal date = the edition's pub_date field. The portal shows the last edition (2023-10-26) was loaded on 2023-10-27; load dates of earlier editions were not measured. Signal URL pattern: `https://data.cityofnewyork.us/resource/s7yh-frbm.json?project_id=<ID>&pub_date=<YYYYMMDD>`.

**Tender side.** City Record Online, the city's official journal, as open data (`dg92-zbpx`): 6,114 procurement notices of type Solicitation since 2021-01-01. Notice page: `https://a856-cityrecord.nyc.gov/RequestDetail/<request_id>`; its "Publication Date" is the tender date.

**Join.** Exact identifier: a token of the notice title or PIN equals the project ID (5+ characters, letters and digits). No name matching.

**Numbers** (new IDs in the eight editions 2021-01-14 to 2023-10-26, all at least 36 months old).

| Cohort | New IDs | ≤12 months | ≤24 months | ≤36 months | Ever | Tender before signal | Median lead |
|---|---|---|---|---|---|---|---|
| All agencies | 2,024 | 36 (2%) | 63 (3%) | 66 | 77 (4%) | 3 | 429 d (IQR 300–623, n=61) |
| Environmental Protection, Transportation or Design and Construction | 495 | 36 (7%) | 62 (13%) | 65 | 72 (15%) | 2 | 392 d (IQR 258–530, n=57) |
| Environmental Protection only (water, sewers) | 154 | 15 (10%) | 32 (21%) | 34 | 39 (25%) | 0 | 516 d (IQR 327–623, n=28) |
| Transportation only (streets, bridges) | 233 | 9 | 16 (7%) | 17 | 17 | 0 | 429 d (n=15) |
| Parks | 797 | 0 | 1 | 1 | 2 | 1 | not meaningful |

The median lead for all agencies leaves out 15 projects (14 of them in the three-agency group) whose first visible notice is a bid extension; the original call was earlier and its date was not measured.

**Baseline.** Projects already in the plan in April 2019 and still there in March 2022, same join, counted from 2022-03-09:
- Three agencies together: 24 of 1,087 (2%) in 12 months, 38 of 1,087 (3%) in 24 months.
- Environmental Protection alone: 4 of 199 (2%) in 24 months.
- So a new water or sewer project ID is about ten times more likely to be tendered within two years than an old one (21% against 2%).

**What did not work.**
- The plan's own forecast bid dates are useless: the real solicitation came a median 1,334 days after the forecast date.
- The join works only where the tendering agency prints the plan ID. Parks and most other agencies do not, so their real hit rate is not measured. In one 12-month window, 47 of 74 Design and Construction solicitations (64%) carried a plan ID.
- The open dataset stopped in October 2023 and was replaced by the Capital Projects Dashboard of the Mayor's Office of Operations. The same test on the dashboard data was not done.

**Worked examples** (88 pairs written; both ends fetched live today). 29 of the 88 come from the 2019–2020 editions, where a call before 2021 cannot be excluded; this is flagged in the note column.
1. **Green infrastructure in CI-005 Phase 3A (GKCI05-3A):** first in the edition of 2022-03-09, https://data.cityofnewyork.us/resource/s7yh-frbm.json?project_id=GKCI05-3A&pub_date=20220309 → solicitation 2023-01-03 (300 days), Design and Construction, PIN 85023B0020, https://a856-cityrecord.nyc.gov/RequestDetail/20221223106
2. **Reconstruction of Existing Sewers, South Brooklyn (EC-SEKS23):** edition 2021-11-22, https://data.cityofnewyork.us/resource/s7yh-frbm.json?project_id=EC-SEKS23&pub_date=20211122 → solicitation 2022-09-23 (305 days), PIN 85022B0100, https://a856-cityrecord.nyc.gov/RequestDetail/20220919113
3. **Prior Notice Sidewalk, Brooklyn (HWS2021K):** edition 2021-11-22, https://data.cityofnewyork.us/resource/s7yh-frbm.json?project_id=HWS2021K&pub_date=20211122 → solicitation 2022-06-17 (207 days), PIN 85022B0085, https://a856-cityrecord.nyc.gov/RequestDetail/20220610136

**Rule.** A new water, sewer or street project ID in the city capital plan → a Design and Construction solicitation carrying the same ID about 9 to 17 months later in 13–21% of cases, against 2–3% for IDs that have been in the plan for years.

### Dead or not done, and why

- **Harris County court approval to advertise:** DEAD for lead. 99% reliable, median 18 days before bid closing, often after publication.
- **Congress adds design money (P&D):** DEAD inside two years. 5 of 72 against a placebo of 4 of 72.
- **NYC plan forecast bid dates:** DEAD. The real tender comes a median 1,334 days after the forecast.
- **NYC first-appearance gate outside water, sewer and streets:** not measurable with this join (Parks: 2 of 797).
- **Tender publication dates on the Harris County portal:** behind a human-verification check, not bypassed, not measured.
- **comptroller.defense.gov direct download:** HTTP 403 from this box; solved with Internet Archive copies.
- **FTA Low-No, FAA airport grants, EPA Clean School Bus, FEMA, State Revolving Fund lists, BEAD, school bond elections, state DOT letting lists:** not measured. The signal lists exist and are dated, but no single open local tender register could be joined at scale in the time.
- **Legacy Restoration Fund per-project data sheets:** 340 sheets parsed but not used, because the file is cumulative and re-issued, so first-public dates cannot be proven.
- **FY2025 and FY2026 congressional adds:** not measured.

### Method notes

- A SAM.gov "tender" is a Presolicitation, Solicitation or Combined Synopsis/Solicitation. Sources Sought notices and industry days are market consultation and are not counted.
- Every SAM tender in pairs.csv was re-fetched live from `https://sam.gov/api/prod/opps/v2/opportunities/<NoticeId>` (title and posting date seen). Every NYC tender page was fetched live (project ID, publication date and notice type "Solicitation" seen), as was every NYC signal row.
- Pairs are written only where no matching tender notice existed before the signal date. Federal pairs were also read by hand. NYC pairs exclude bid-extension and rebid notices and leads under 14 days.
- All hit rates are "found by the rule", not "happened": they are lower bounds, and for gate 1 they include a measured 8% of wrong matches (8 of 96).
- NYC intermediate results: `/bulk2/runs/prompthack-viran/work/w3-gates-wide/us/out/nyc_gate_stats.json` and `/bulk2/runs/prompthack-viran/work/w3-gates-wide/us/out/nyc_pairs_detail.json`. The NYC join was computed in the session and has no script file in `scripts/`.

---

## Detail: Finland, permits and regulators

Written 28 Nov 2026 by the sub-lane; saved by the lane lead from its returned text.

### Summary of the gates
1. **Road/rail plan approval (Traficom decision, vayla.fi notices) → works tender by Väylävirasto or an ELY centre.** 12 months: 25 of 174 (14.4%), median lead 160 d, placebo 29 of 518 (5.6%), tender before approval 9 of 118 (7.6%). 24 months: 26 of 97 (26.8%), median 223.5 d, placebo 30 of 289 (10.4%). Kept after reading: 15 of the 25 and 18 of the 26. 44 pairs.
2. **Road/rail plan on public display → works tender.** 12 months: 18 of 188 (9.6%), placebo 30 of 564 (5.3%), tender before 4 of 142 (2.8%). 24 months: 22 of 114 (19.3%), median 231 d, placebo 38 of 342 (11.1%). 8 pairs.
3. **Water permit decision (AVI/LVV) → works or equipment tender by the applicant.** 12 months: 12 of 393 (3.1%), median 166.5 d, placebo 3 of 1,965 (0.15%), tender before 5 of 256 (2.0%). 24 months: 14 of 252 (5.6%), median 210 d, placebo 3 of 1,260 (0.24%); 12 of the 14 kept after reading. 19 pairs.
4. **Environmental permit decision → works or equipment tender.** 24 months: 9 of 156 (5.8%), median 210 d, placebo 1 of 780 (0.13%), but only 3 of the 9 kept after reading. Tender before, 12 months: 3 of 198 (1.5%). 9 pairs.
5. **DEAD or weak:**
   - Environmental impact assessments (YVA): 2 of 286 (0.7%) against placebo 7 of 1,427 (0.49%).
   - Fingrid press releases: 5 of 14 (35.7%) against placebo 16 of 67 (23.9%), tender before in 3 of 8; 5 anecdotal pairs kept.
   - Fingrid named line tenders: none of 169 Fingrid tenders names a line; line works go through qualification systems.
   - Planning-start notice → design tender: 18 of 188 (9.6%) against 4.4%, design tender already out in 14 of 119 (11.8%).
   - Not measured: Energiavirasto hankelupa (no public list found), Government lunastuslupa, TEM/Business Finland energy aid, vesihuoltoavustus.

**Best three pairs:**
- **Mt 92 Karigasniemi bridge:** approval 2024-01-31 https://vayliensuunnittelu.fi/s/tm3b/hyvaksymispaatos → tender 2025-09-25 https://ted.europa.eu/en/notice/-/detail/626846-2025 (603 d).
- **Hernesaari dredging, City of Helsinki:** permit decision 2023-12-13 https://ytietopalvelu.lvv.fi/fi-FI/lupa/asia/2358536 → tender 2024-10-18 https://www.hankintailmoitukset.fi/fi/public/procurement/103100/notice/150206/overview (310 d).
- **Patola heat pump plant, Helen:** permit decision 2023-02-21 https://ytietopalvelu.lvv.fi/fi-FI/lupa/asia/2298527 → tender 2024-01-05 https://ted.europa.eu/en/notice/-/detail/7410-2024 (318 d).

Files are in `/bulk2/runs/prompthack-viran/work/w3-gates-wide/`:
- `fiperm/pairs.csv`
- `fiperm/gates_results.json`
- `img/fi_permit_and_plan_gates_hit_rate_vs_placebo.png` (and `.svg`)
- `fiperm/scripts/`


### How everything was measured
- **Tenders:** TED competition notices 2023-01-02 to 2026-11-27 plus national-only Hilma contract notices 2022 to 2026 (48,025 rows in `fi/fi_tenders.json`).
- **Cohorts:** signals dated from 2023-01-02 with a full 12- or 24-month window before 2026-11-27.
- **Tender-before share:** counted only on signals with a full window on both sides.
- **Pairs:** 85, median lead 174 d. 38 tender ends checked in the TED mirror, all competition notices; 47 fetched live from Hilma's keyless JSON endpoints (`https://www.hankintailmoitukset.fi/web/api/notices/<id>` and `.../web/api/public/procedure/<p>/enotice/<n>`).
- **Sectors:** transport 52, water 17, energy 9, construction 3, other 4.

### Gate 1: road and rail plan approval
- **What and who:** a road or rail plan must be approved before the state can build; Traficom decides, and Väylävirasto or the ELY centre publishes the notice.
- **Where:** https://vayla.fi/tietoa-meista/ajankohtaista/kuulutukset — 2,040 notices from 2020-02-06 to 2026-11-27, each with a publication date and a title prefix giving the phase. Most link to vayliensuunnittelu.fi, a JavaScript page; its GraphQL API needs a key I did not obtain.
- **Join:** same road number plus two place names (or one rare place name) in the notice title and in a later tender title from Väylävirasto or an ELY centre.
- **Numbers:** as in line 1 above. The placebo uses other real projects at the same date, which often share a road number, so it is high.
- **Approval → design or construction-management tender:** 14 of 174 (8.0%) against 4.2% placebo at 12 months.
- **Signal check caveat:** for 41 pairs the signal page returns only a 200 shell; date and title were seen on the vayla.fi list page fetched today.
- **Examples:**
  - Mt 92 Karigasniemi bridge (above).
  - Vt 15 Rantahaka–Kouvola: 2024-04-22 https://vayliensuunnittelu.fi/s/p7u2/hyvaksymispaatos → 2025-11-19 https://ted.europa.eu/en/notice/-/detail/766123-2025 (576 d).
  - Vt 13 Puukallio underpass: 2024-02-01 https://vayliensuunnittelu.fi/s/4ecb/hyvaksymispaatos → 2024-03-28 https://www.hankintailmoitukset.fi/fi/public/procurement/98468/notice/144375/overview (56 d).
- **Supplier rule:** when an approval notice appears for a named road section, expect the works tender from the same ELY centre or Väylävirasto in about 5 to 8 months, in roughly one case in five within two years.

### Gate 2: plan on public display
- Same source and join; the notice prefix is "nähtäville asettamisesta".
- **Numbers:** as in line 2 above. It is earlier than approval but weaker.
- Display → design tender shows no signal: 7 of 188 (3.7%) against placebo 5.9%.

### Gate 3: water permits
- **What and who:** dredging, harbours, bridges over water, fish passes and dams need a water permit. The regional state administrative agency (AVI) decided to 2025; the new permit authority (LVV) decides from 2026.
- **Where:** https://ytietopalvelu.lvv.fi, with an undocumented JSON API:
  - `POST /api/v1/cases/search` — the `tehtavanumerot` field is required or the result is empty.
  - `GET /api/v1/cases/actions/<id>` — gives documents with publication dates.
- **Coverage:** 4,104 cases filed 2022 to 2026; 1,425 have an applicant that is also a tender buyer; 971 have a published decision.
- **Signal date:** publication date of the decision document. Filing date is not public for most cases: the first document appears a median 152 days after filing.
- **Join:** tender buyer equals permit applicant, and the tender title contains the place or facility name from the case title.
- **Numbers:** as in line 3 above. Granted permits only, 24 months: 14 of 221 (6.3%).
- **Examples:**
  - Hernesaari dredging (above).
  - Saarikoski fish pass, Pohjois-Savo ELY centre: 2023-02-08 https://ytietopalvelu.lvv.fi/fi-FI/lupa/asia/2241251 → 2023-10-20 https://www.hankintailmoitukset.fi/fi/public/procurement/93412/notice/138788/overview (254 d).
  - Ohrasaari bridge, Sysmä: 2022-10-13 https://ytietopalvelu.lvv.fi/fi-FI/lupa/asia/2171208 → 2023-07-24 https://www.hankintailmoitukset.fi/fi/public/procurement/91051/notice/133392/overview (284 d).
- **Supplier rule:** a granted water permit for a municipality's named harbour, dredging site or bridge means a works tender in about 7 months in roughly one case in 17; rare, but almost never a false alarm.

### Gate 4: environmental permits
- Same service and join as water permits.
- **Numbers:** as in line 4 above. Most script hits are service contracts at the same plant, not the permitted investment.
- New-facility permits: 1 of 82 at 12 months.
- **Examples:**
  - Patola heat pump plant (above).
  - Topinpuisto sorting station, Lounais-Suomen Jätehuolto: 2023-04-20 https://ytietopalvelu.lvv.fi/fi-FI/lupa/asia/2310032 → 2023-11-16 https://ted.europa.eu/en/notice/-/detail/695518-2023 (210 d).
  - Saarilampi wastewater plant, Saarijärvi: 2023-03-01 https://ytietopalvelu.lvv.fi/fi-FI/lupa/asia/2409178 → 2024-09-10 https://www.hankintailmoitukset.fi/fi/public/procurement/102166/notice/149021/overview (559 d).
- **Verdict:** weak; use only for new plants, by hand.

### DEAD or not measured
- **Environmental impact assessments (YVA):** the ymparisto.fi register has 1,366 projects, 396 of them dated and naming a public buyer. 2 of 286 followed against placebo 7 of 1,427. Too early and mostly private developers.
- **Fingrid power lines:** of 169 Fingrid tenders, 19 are line-related and all are qualification or maintenance frameworks, so no permit can be joined to a named line tender. 36 tenders name a substation.
- **Fingrid press releases → substation tender:** not above placebo, as in line 5; n is tiny. Example: 2024-01-23 https://www.fingrid.fi/ajankohtaista/tiedotteet/2024/fingrid-investoi-rovaniemella-sijaitsevaan-sahkoasemaan-kayttovarmuuden-yllapitamiseksi/ → 2024-10-25 https://ted.europa.eu/en/notice/-/detail/648940-2024 (276 d).
- **Planning-start notice:** the design tender usually comes first.
- **Not measured:** Energiavirasto hankelupa (no public decision list found), Government lunastuslupa, TEM/Business Finland energy aid (press releases only), vesihuoltoavustus, permit cases before 2022 (the old service was unreachable).

---

## Detail: Finland, funders and planners

Working file, updated as results arrive. Last update: 2026-11-28 17:27 UTC. Everything below was fetched and computed today.
Tender side for all gates: `/bulk2/runs/prompthack-viran/work/w3-gates-wide/fi/fi_tenders.json` (48,025 Finnish calls for competition: TED first notice per procedure 2023-01-02..2026-11-27, plus national-only Hilma contract notices 2022-01..2026-11).
Scripts: `fifund/scripts/`. Downloads: `fifund/dl/`.

### Summary (all numbers measured today; nothing estimated)

| Gate | Signals | Followed by a tender | Median lead | Baseline (before / placebo) | Pairs written | Verdict |
|---|---|---|---|---|---|---|
| A. OKM sports-facility financing plan | 63 municipal projects | 17 of 63 in 12 mo; 23 of 63 in 24 mo | 113 d; 217 d | 3 of 29 before; placebo 8 of 189 | 16 | ALIVE |
| B. OKM yearly sports grant list | 52 | 14 of 52 in 12 mo | 107 d | 15 of 31 before; 25 of 34 matched had tender first | 0 | DEAD (lags) |
| C. County investment plan, devices/vehicles/ICT | 68 | 15 of 68 in 12 mo; 18 of 54 in 24 mo | 116 d; 340 d | 5 of 33 before; placebo 31 of 340 | 14 | ALIVE (small lift) |
| C. County investment plan, buildings | 38 (24 mo) | 6 of 38 in 24 mo | 516 d | 2 of 26 before | 9 | SLOW |
| D. Finance Committee lease approval, state buildings | 52 | 12 of 52 in 12 mo | 121 d | 9 of 28 before; 22 of 33 matched had tender first | 13 | MIXED (mostly late) |
| D. same, defence estates | 56 | 3 of 56 | not measured | 1 of 49 before | 0 | DEAD |
| E. Finance Committee defence procurement decisions | 39 | 0 of 39 pre-tender | - | - | 0 | DEAD (supplier already chosen) |
| F. Energy-aid commitment to a public utility | 6 | 3 of 6 in 12 mo; 4 of 6 in 24 mo | 50 d | not measured | 4 | ALIVE, tiny |
| G. Traficom walking/cycling grants, street projects | 78 | 16 of 78 in 12 mo; 25 of 78 in 24 mo | 173 d; 215 d | 3 of 21 before (7 of 78 with 2022); placebo 1 of 234 | 22 | ALIVE |
| G. same, bike parking and signage | 60 | 3 of 60 | not measured | 5 of 60 before | 0 | DEAD |
| H. Vayla investment programme, road projects | 127 | 14 of 127 in 12 mo; 28 of 127 in 24 mo | 72.5 d; 358.5 d | 9 of 75 before (24 mo); placebo 1 of 381 | 22 | SLOW, weak |
| I. Fire Protection Fund grants, public warning sirens | 26 | 10 of 26 in 12 mo | 110.5 d | 4 of 23 before; rescue services without a grant 2 of 19 | 9 | ALIVE, small |
| I. same, municipal fire stations | 17 | 3 of 17 in 12 mo; 4 of 16 in 24 mo | 72 d; 108 d | 0 of 5 before; rejected applicants 2 of 6 | 3 | TOO SMALL to call |
| I. same, rescue vehicles (2022 round only) | 29 | 5 of 29 automatic, 2 after hand check | 123 d (automatic) | not measured; rejected applicants 0 of 10 | 2 | DEAD from 2023 (no longer granted to counties) |

pairs.csv holds 114 pairs: 69 with the tender end verified in the TED mirror, 45 national Hilma notices marked "not checked" (present in the lead's Hilma API dump). Every signal URL was fetched today and returned 200 with the object seen. Sectors: education/sport 16, health devices 9 (medtech), vehicles 6, IT 1, construction 25, energy 4, transport 44, other 9 (civil-protection sirens). No defence pair exists: both defence gates are dead.

### Gate A. Ministry of Education and Culture: sports-facility financing plan (liikuntapaikkojen rahoitussuunnitelma) - ALIVE

- **What / who says yes.** Each December the Ministry of Education and Culture (OKM) confirmed a four-year financing plan naming every large sports-facility project (swimming halls, ice rinks, sports halls, school gyms; cost above about 1.2 M EUR) it intends to co-fund, with applicant and funding year. A municipality cannot count on the state share before it is in the plan.
- **Where public.** PDF on okm.fi. Plan 2023-2026: decision dated 13.12.2022, file timestamp 2022-12-14 (the `t=` parameter of the okm.fi document URL is the upload time in ms), still retrievable from the live URL and from Wayback. Plan 2024-2027: decision dated 15.12.2023, press release 2023-12-19 (datePublished in page). The plan for 2025-2028 was NOT confirmed (OKM press release), so the list ends there: two plan vintages only.
- **Signal date used.** 2022-12-14 and 2023-12-19 (first appearance of the project in a plan).
- **Join.** Same municipality (buyer name contains the municipality name from the applicant column, or the applicant itself) and the tender title names the same facility: at least 75% of the IDF-weighted distinctive words of the project name appear in the tender title or lot titles (Finnish inflection handled by prefix match). Script `okm_measure.py`.
- **Numbers (municipal applicants, 63 projects at first appearance; 10 more projects of companies/foundations had 0 hits and are excluded from the rate).**
  - Followed by a matching tender within 12 months: **17 of 63 (27%)**, median lead **113 days** (IQR 67-284). Within 24 months: **23 of 63 (36.5%)**, median 217 days.
  - Works or design tenders only (CPV 45 or 71): 15 of 63 (24%) in 12 months, 21 of 63 (33%) in 24 months. Works only (CPV 45): 9 of 63 (14%) in 12 months, 16 of 63 (25%) in 24 months, median 325 days.
  - Baseline 1, mirrored window (a matching tender in the ~12 months BEFORE the plan; only the Dec 2023 vintage has a look-back in our tender table, 351 days): 3 of 29 (10%).
  - Baseline 2, placebo (same facility words, a random other municipality of the cohort, 3 draws each): 8 of 189 (4.2%) in 12 months, 12 of 189 (6.3%) in 24 months.
  - Lag: of the 33 projects with any matching tender in the table, 7 had their first matching tender before the plan date.
- **Rule for a supplier.** When a municipality's sports hall or pool appears in the OKM financing plan, expect a design tender in about 4 months and the works tender within 1 to 2 years; one in three does so, against 4-10% by chance.

Worked examples (all rows in pairs.csv):
1. Raahe, Koivuluoto Areena: plan 2023-12-19 -> works tender 2024-02-29 (72 days).
2. Lappeenranta, Sisäliikuntahalli: plan 2023-12-19 -> "Lappeenrannan sisäliikuntahalli, KVR-urakka" 2024-03-20 (92 days).
3. Kouvola, Urheilupuiston uimahallin perusparannus ja laajennus: plan 2023-12-19 -> works tender 2024-10-24 (310 days).

### Gate B. OKM yearly grant list for sports-facility construction (myönnetyt valtionavustukset) - DEAD as an early signal (it lags)

- **What.** The yearly list of granted state aid per named facility (2023: 2023-03-24, 2024: 2024-05-22, 2025: 2025-05-07; dates = okm.fi file timestamp, equal to the press-release date for 2024 and 2025).
- **Numbers (52 municipal grants 2023-2025).** Followed by a matching tender within 12 months: 14 of 52 (27%), median 107 days. BUT a matching tender in the 12 months BEFORE the grant: 15 of 31 (48%); and of the 34 grants with any matching tender, **25 had the first tender before the grant**. For works (CPV 45): 19 of 31 matched grants had the works tender first.
- **Verdict.** DEAD for design and main works: the grant decision arrives after the tender in three cases out of four. What still follows the grant is fit-out (gym equipment, furniture) and side contracts. The earlier step (Gate A, the plan) is the usable one.

### Gate C. Wellbeing-county investment plans (hyvinvointialueen investointisuunnitelma) - PARTLY ALIVE (devices and vehicles yes, buildings slow)

- **What / who says yes.** Each of the 21 wellbeing services counties must adopt a four-year investment plan every year; the county council adopts it (usually December, some in June), then the Ministry of Social Affairs and Health and the Ministry of the Interior approve it. A project that is not in an approved plan may not be started. The plan lists named buildings and, in the better plans, single devices (MRI, CT, linear accelerator, angiography, autoclaves), vehicle classes (ambulances, fire engines) and ICT systems with euro amounts per year.
- **Where public.** County decision systems (cloudnc.fi and others): agenda item page with the meeting date, plan attached as PDF. Six plans vintages from five counties were downloaded and parsed (Pirkanmaa 2024-27, 2025-28, 2026-29; Vantaa-Kerava 2025-28, 2026-29; Ita-Uusimaa 2025-28, 2026-29; Satakunta 2026-29; Kainuu 2026-29). Signal date = meeting date on the agenda page (first plan vintage, among those downloaded, in which the row appears).
- **The ministry step is not usable on its own.** The ministries approve each plan as a whole. Their decisions (16 of them pass through the Government Finance Committee list, e.g. sessions 22.1.2026, 29.1.2026, 26.11.2026) carry no project list; the attached decision PDF for Helsinki 2026 names no project. The project names live only in the county document, which is public months earlier. So the signal is the county plan; the ministry approval only confirms it.
- **Join.** Devices, vehicles, ICT: same county (or its purchasing company) as buyer and same device class (30 regex classes, e.g. MRI, CT, LINAC, ANGIO, AUTOCLAVE, FIRETRUCK, HR/ERP; maintenance and consumables tenders excluded). Buildings: buyer located in the county area, CPV 45 or 71, tender title contains the same facility type and the same place name. Script inv_class.py. A plain word-overlap matcher failed (11 of 145, 7.6%) because plan rows are short internal names ("Magneetti 1,5T paivystys") while tenders use formal names ("Magneettikuvauslaitteisto (1,5 T)").
- **Numbers, devices / vehicles / ICT (68 plan rows with 12 months of follow-up).**
  - Followed by a same-class tender of the same county within 12 months: **15 of 68 (22.1%)**, median lead **116 days** (IQR 56-281). Within 24 months: **18 of 54 (33.3%)**, median 340 days.
  - Baseline 1, mirrored window (same-class tender in the 12 months before the plan): 5 of 33 (15.2%); 24 months: 7 of 33 (21.2%).
  - Baseline 2, placebo (same class, the other counties as buyer): 31 of 340 (9.1%) in 12 months; 40 of 270 (14.8%) in 24 months.
  - Lag: of 29 rows with any same-class tender, 13 had one before the plan date (recurring classes: ambulances, CT, angiography).
  - Pirkanmaa alone (the only plan that lists single devices): 8 of 44 (18.2%), median 82.5 days; mirror 2 of 19 (10.5%); placebo 19 of 220 (8.6%).
- **Numbers, buildings (53 rows with 12 months, 38 with 24 months).** 12 months: 2 of 53 (3.8%), mirror 1 of 26 (3.8%): no signal. 24 months: **6 of 38 (15.8%)**, median lead **516 days**, mirror 2 of 26 (7.7%). Buildings take 1.5 to 2.5 years from plan to works tender, so most of the 2023 and 2024 plan rows are still open.
- **Verdict.** The lift over baseline is real but small for devices (22% against 15% and 9%) and the cohort is short. Its value is that the row names the exact device and the year of money 1-2 years ahead: every large imaging purchase of Pirkanmaa in 2025-2026 that we checked was a plan row first.
- **Rule for a supplier.** Read each county's investment plan in December: a named device row with money in year N+1 is tendered by that county within about 4-15 months; a named building row reaches the works tender in about 1.5-2.5 years.

Worked examples (in pairs.csv, family fi-hva-investplan):
1. Pirkanmaa plan 2025-2028 (meeting 2023-12-04, https://pirha.cloudnc.fi/fi-FI/content/14593/13090), row "Magneetti 1,5T paivystys" -> TED 146582-2025 "Magneettikuvauslaitteisto (1,5 T) HAN/1247/25", 2025-03-06 (458 days), https://ted.europa.eu/en/notice/-/detail/146582-2025
2. Same plan, row "Sadehoitolaitteisto varusteineen" -> TED 39768-2025 "Lineaarikiihdytin (Sade 5) varusteineen", 2025-01-20 (413 days), https://ted.europa.eu/en/notice/-/detail/39768-2025
3. Vantaa-Kerava plan 2026-2029 (meeting 2024-12-09, https://vakehyva.cloudnc.fi/fi-FI/content/18281/13103), row "Neuvolatoiminnan ultraaanilaitteet" -> TED 143785-2025 "Ultraaanilaitteiden hankinta neuvolakayttoon", 2025-03-05 (86 days), https://ted.europa.eu/en/notice/-/detail/143785-2025
Building example: Pirkanmaa plan 2025-2028, row "Tays Lasten- ja nuorisopsykiatria" -> TED 469426-2024 main works, 2024-08-05 (245 days).

### Gate D. Government Finance Committee (raha-asiainvaliokunta): lease and construction approvals for state buildings - MIXED, more often late than early

- **What / who says yes.** A state agency may not sign a large lease (new building, renovation) with the state landlord Senaatti-kiinteistot or the defence landlord Puolustuskiinteistot before the Government Finance Committee has agreed. The decision names the building, the place, usually the cost and the construction schedule.
- **Where public.** https://valtioneuvosto.fi/paatokset/raha-asiainvaliokunta : every session since 2021 with all items; each decision has its own page (type, ministry, title, text "Asia", decision, attachments). No API, but the list pages are plain HTML: 961 decisions in 241 sessions (2021-01-07 .. 2026-11-26) crawled today (scripts vn_crawl.py, vn_fetch.py; data dl/vn_rav_full.json). Signal date = session date.
- **Join.** Tender of Senaatti-kiinteistot or Puolustuskiinteistot with CPV 45 or 71 whose title shares a place or proper name and a building type (police, prison, court, border guard, customs, hospital, school, office ...) with the decision title or the first 700 characters of its text. Script vn_gate.py.
- **Numbers (automatic rule).** 151 lease or premises decisions since 2022.
  - Senaatti decisions that speak of building or renovating (61; 52 with 12 months of follow-up): followed by a matching tender within 12 months **12 of 52 (23.1%)**, median lead **121 days** (IQR 76-207). BUT a matching tender in the 12 months BEFORE the decision: **9 of 28 (32.1%)**; of 33 decisions with any match, **22 had the first matching tender before the decision**. Placebo (another decision's place names): 6 of 156 (3.8%). 24 months: 13 of 41 (31.7%), mirror 11 of 28 (39.3%).
  - Puolustuskiinteistot (defence) leases: 63 decisions; 3 of 56 (5.4%) followed, mirror 1 of 49 (2.0%), placebo 3 of 168 (1.8%). **DEAD**: defence construction is rarely published as a named open tender.
  - Senaatti leases without construction wording (renewals, shared offices): 1 of 26 (3.8%); mirror 6 of 19 (31.6%). DEAD.
- **Hand review** of the Senaatti building decisions for which the same building could be found on the tender side (36 buildings): in **13** the first tender came after the decision (lead 22-484 days, median 123), in **23** the works or alliance tender was already published (Jyvaskyla court house -17 days, Vantaa court house -23, Turku prison -62, Tornio customs -148, Rovaniemi police headquarters -330, GTK Outokumpu -253 ...).
- **Verdict.** The committee's yes is the last step before the lease is signed. Senaatti usually publishes the works tender first, conditional on that yes. It is early only when the decision is taken at design stage. Caveat: the 2022 tender side holds national Hilma notices only, so some 2022 "after" cases may hide an earlier EU tender.
- **Rule for a supplier.** When a Finance Committee decision says a state building "will be built" and Senaatti has no tender for it yet, expect the design or works tender within about 4 months; if a tender exists already, the decision tells you only that the contract will be signed.

Worked examples (in pairs.csv, family fi-vn-finance-committee-lease):
1. Vantaa detention centre: decision 2026-02-26 https://valtioneuvosto.fi/paatokset/paatos?decisionId=5742 (address Siltaniitynkuja 1b) -> TED 238898-2026 main works, 2026-04-08 (41 days), same address in the notice, https://ted.europa.eu/en/notice/-/detail/238898-2026
2. Rovaniemi court house renovation: decision 2024-12-05 https://valtioneuvosto.fi/paatokset/paatos?decisionId=2720 -> TED 247611-2025 design, 2025-04-16 (132 days); works tender 2026-05-15.
3. Luke Minkio research barn: decision 2024-02-01 https://valtioneuvosto.fi/paatokset/paatos?decisionId=655 -> TED 324239-2024 design-and-build contract, 2024-06-03 (123 days).

### Gate E. Government Finance Committee: defence and other procurement decisions (hankintapaatos) - DEAD

- 39 defence procurement items 2021-12 .. 2026-11 (Ministry of Defence). Every one approves an order from an already named source: US government FMS (AMRAAM, GBU-53, JDAM, MLRS upgrade, ER GMLRS), NSPA (Spike), strategic partners (Patria Aviation yearly work programmes, Nammo Lapua), named products or option exercises (K9 howitzers, David's Sling, XA-300 / Patria 6x6, CV9035, Bolide, NLAW), call-offs from Hansel framework agreements (trucks, fuel), one named satellite supplier. **0 of 39** announce a competition still to be published. The yes comes after the supplier is chosen.
- 10 non-defence items with "hankinta" in the title: 3 are yearly tax decrees (noise), 4 are in-house or extension purchases, and for the remaining 3 (rescue-services prevention IT system 2022-06-30, built-environment information system 2022-12-15, occupational health for ministries 2025-09-18) no later matching tender was found in the tender table (0 of 3).
- STM "poikkeuslupa" (exemption permits for health construction, the regime that preceded Gate C): 21 items, 19 of them in 2021, the last 2022-02. Not measured: the tender table starts 2022 (national) / 2023 (TED), so the follow-up window is not covered.

### Gate F. Government Finance Committee: commitments to pay large energy-investment aid (TEM) - ALIVE but tiny (public utilities only)

- **What / who says yes.** Energy-investment aid above the ministry's own limit needs a commitment approved by the Government Finance Committee ("Sitoumuksen antaminen valtionavustuksen maksamiseen ..."), prepared by the Ministry of Economic Affairs and Employment. The decision page names the company; the attached memo (PDF) names the plant, the technology, the cost and the schedule.
- **Where public.** Same register as Gate D (valtioneuvosto.fi/paatokset, one page per decision, memo under /delegate/file/<id>). Signal date = session date.
- **Numbers.** 28 such commitments 2021-09 .. 2026-09. 22 go to private companies that do not publish tenders (not usable). **6 go to buyers that must tender** (Helen x2, Vantaan Energia x2, Fingrid, Westenergy). Of these 6, a tender of the same utility naming the plant of the memo followed within 12 months in **3 of 6** (22, 50 and 179 days) and within 24 months in **4 of 6** (the fourth at 672 days). No tender found for 2 (Vantaan Energia renewable-methane plant 2022-09-29; Westenergy CO2 capture 2023-12-14, buyer has no notice in the tender table). Baseline: not measured (n too small). Lag: 0 of 4 had an earlier tender naming the plant, but the tender table has no EU notices for 2022.
- **Rule for a supplier.** When the Finance Committee commits energy aid to a municipal or state-owned utility, read the memo: the plant it names is tendered by that utility within weeks to months (transformers, civil works, EPCM).

Worked examples (in pairs.csv, family fi-vn-energy-aid-commitment):
1. Fingrid, Hepokorpi substation: decision 2022-12-08 https://valtioneuvosto.fi/paatokset/paatos?decisionId=0900908f807f74a7 -> TED 53912-2023 "Hepokorven sahkoaseman rakennustekniset tyot", 2023-01-27 (50 days), https://ted.europa.eu/en/notice/-/detail/53912-2023
2. Helen, Patola heat pump plant: decision 2023-12-14 https://valtioneuvosto.fi/paatokset/paatos?decisionId=293 -> TED 7410-2024, 2024-01-05 (22 days), https://ted.europa.eu/en/notice/-/detail/7410-2024
3. Helen, Eiranranta heat pump plant: decision 2022-12-08 https://valtioneuvosto.fi/paatokset/paatos?decisionId=0900908f807f7902 -> TED 331719-2023 transformers, 2023-06-05 (179 days), https://ted.europa.eu/en/notice/-/detail/331719-2023

### Gate G. Traficom: walking and cycling investment programme grants (kavelyn ja pyorailyn investointiohjelma) - ALIVE for street works, DEAD for bike parking and signage

- **What / who says yes.** The Finnish Transport and Communications Agency (Traficom) grants state aid (up to half of the cost) to named municipal street projects: cycle paths, pavements, cycle streets, underpasses, bike parking, signage. Works may not start before the application; the municipality tenders the works once the money is granted.
- **Where public.** One PDF list per application round on traficom.fi (municipality, project name, euro amount), announced by a press release: round 2022 (61 projects, release 2023-02-15), round 2023 (46 projects, release 2023-11-28), round 2024 (31 projects, release 2024-09-13). URL pattern https://www.traficom.fi/sites/default/files/media/file/Avustetut_hankkeet_<year>_KPinvestointiohjelma.pdf . No list was found under this pattern for 2021, 2025 or 2026. Signal date = press-release date (the PDFs were uploaded 1-14 days earlier according to the server's Last-Modified header, so the date is conservative).
- **Join.** Same municipality as buyer, tender with CPV 45 or 71 (works or design), not a building tender, and the tender title contains the first street or place name of the project title (prefix match for Finnish case endings). Scripts traf_parse.py, traf_measure.py.
- **Numbers, street and route projects (78 of the 138 rows; all have 24 months of follow-up).**
  - Followed by a matching tender within 12 months: **16 of 78 (20.5%)**, median lead **173 days** (IQR 57-215). Within 24 months: **25 of 78 (32.1%)**, median **215 days** (IQR 146-434).
  - Baseline 1, mirrored window (matching tender in the 12 months BEFORE the release): 3 of 21 (14.3%) for the 2024 round, the only one with a full look-back in both tender sources; 7 of 78 (9.0%) if the look-back may reach into 2022, where the table holds national notices only (street works are almost always national notices).
  - Baseline 2, placebo (same street name, another municipality of the list, 3 draws each): 1 of 234 (0.4%) in 12 months, 2 of 234 (0.9%) in 24 months.
  - Lag: of 32 projects with any matching tender, 7 had the first one before the release (e.g. Espoo Lansibaana -110 days, Lahti Radiomaenkatu -11, Lahti Mytajainen -7).
  - Per round, 12 months: 6 of 34, 5 of 23, 5 of 21.
  - Hand check of the 25 automatic 24-month matches: 21 are clearly the same project, 3 are uncertain (same area, other section), 1 is wrong (a bridge in the same district).
- **Numbers, bike parking and signage (60 rows).** 3 of 60 followed (5%), 5 of 60 had a match before, and 34 of 60 have no place name to join on. **DEAD**: these are small purchases below the publication threshold.
- **Rule for a supplier.** When a named street appears in Traficom's grant list, the municipality publishes the works tender for that street within about 2-14 months in one case out of three; almost no such tender exists before the grant.

Worked examples (in pairs.csv, family fi-traficom-walkcycle-grant; list PDFs as above):
1. Oulu, Nallibaana phase 1: list round 2023 (release 2023-11-28) -> Hilma 2024-141236 "Nallibaanan rakentaminen", 2024-01-22 (55 days), https://www.hankintailmoitukset.fi/fi/public/procurement/96004/notice/141236/overview
2. Helsinki, Pohjoisbaana Kapylan asema - Oulunkylan asema: list round 2024 (release 2024-09-13) -> TED 218084-2026 "Pohjoisbaana valilla Kapylan asema - Tulvaniitynpolku", 2026-03-30 (563 days), https://ted.europa.eu/en/notice/-/detail/218084-2026
3. Kirkkonummi, Sarvvikinportti: list round 2022 (release 2023-02-15) -> TED 26029-2024 "Sarvvikinportin katujen ja kunnallistekniikan rakentaminen", 2024-01-15 (334 days), https://ted.europa.eu/en/notice/-/detail/26029-2024

### Gate H. Vayla (Finnish Transport Infrastructure Agency): multi-year investment programme - ALIVE but slow and weak (22% in 24 months against 12%)

- **What / who says yes.** Each year the transport agency publishes an eight-year investment programme for the state network: named road, rail and waterway projects sorted into baskets (1A, 1B) plus a list of small improvement projects per region. It is the agency's own proposal; money still needs a line in the state budget (the lead's gate 31.10.77). So this is the step BEFORE the budget gate.
- **Where public.** PDF in the Doria repository, one record per vintage with dc.date.issued: 2022-2029 (2022-01-26), 2023-2030 (2022-06-16), 2024-2031 (2023-04-13), 2025-2032 (2024-03-20), 2027-2034 (2026-05-22), e.g. https://www.doria.fi/handle/10024/188738 . The 2026-2033 vintage was not found in Doria. Signal date = issue date of the first vintage that lists the project.
- **What was parsed.** Road project rows only (lines starting with a road number: Vt, Kt, St, Mt, E18). The table layout of the 2022-2029 vintage did not parse (0 rows), so "first appearance" is relative to the vintages 2023-2030 onwards; rail and waterway rows were not parsed. 168 distinct road projects; 127 first seen in the vintages 2023-2030, 2024-2031 or 2025-2032.
- **Join.** Buyer is Vayla or a regional ELY centre (2,000 tenders), and the tender title contains the same road number and the first place name of the project row. Script vayla_measure.py.
- **Numbers (127 road projects).**
  - Followed by a matching tender within 12 months: 14 of 127 (11.0%), median lead 72.5 days (IQR 33-223). Within 24 months: **28 of 127 (22.0%)**, median **358.5 days** (IQR 61-572).
  - Baseline 1, mirrored window (2025-2032 vintage, the only one with a full look-back): 6 of 75 (8.0%) in the 12 months before, 9 of 75 (12.0%) in the 24 months before. Allowing the look-back to reach into 2022 (national notices only): 9 of 95 (9.5%).
  - Baseline 2, placebo (the project's place name with another project's road number, 3 draws): 1 of 381 (0.3%).
  - Lag: of 44 projects with any matching tender, 13 had the first one before the programme (design and ground-investigation tenders, and projects that already had budget money).
- **Verdict.** Real but slow. The first tender after the programme is usually design, ground investigation or construction management; the main works tender for the large basket-1A projects came 2-3.5 years later (Vt 9 Tampere-Orivesi 1,259 days, Vt 4 Keha I-Keha III 1,232 days). The 12-month rate is no better than the look-back.
- **Rule for a supplier.** A road project that newly enters basket 1A of the investment programme gets its design or construction-management tender within about 1-2 years and its works tender in 2-3.5 years; watch the budget gate for the exact year.

Worked examples (in pairs.csv, family fi-vayla-investment-programme):
1. Vt 3 Moreeni interchange: programme 2025-2032 (2024-03-20, https://www.doria.fi/handle/10024/188738) -> TED 597741-2024 construction-management services, 2024-10-04 (198 days), https://ted.europa.eu/en/notice/-/detail/597741-2024 ; works TED 48226-2025, 2025-01-23.
2. Vt 21 Ailakkalahti-Kilpisjarvi: programme 2024-2031 (2023-04-13, https://www.doria.fi/handle/10024/186942) -> Hilma 2024-149276 works, 2024-09-19 (525 days).
3. Vt 9 Tampere-Orivesi phase 1: programme 2024-2031 (2023-04-13) -> TED 654170-2026 works, 2026-09-23 (1,259 days), https://ted.europa.eu/en/notice/-/detail/654170-2026

### Gate I. Fire Protection Fund (Palosuojelurahasto, state fund under the Ministry of the Interior): grants for sirens, fire stations and vehicles - ALIVE for sirens (small), too small for fire stations, DEAD for vehicles

- **What / who says yes.** The board of the Fire Protection Fund decides once a year on special grants: equipment grants in May (vehicles until 2022, public warning sirens for the county rescue services since then) and building grants for fire stations in April. The table says for every application: applicant, object and station, total cost, grant, and the decision with reasons, including the rejected ones.
- **Where public.** A news item per board meeting on palosuojelurahasto.fi with the decision table attached as PDF, e.g. https://www.palosuojelurahasto.fi/palosuojelurahaston-paatokset-24-5-2024/ -> https://www.palosuojelurahasto.fi/wp-content/uploads/Liite-1-Kalustohankepaatokset-2024.pdf . All news items are listed with dates by the site's WordPress API (https://www.palosuojelurahasto.fi/wp-json/wp/v2/posts?search=päätökset). Signal date = publication time of the news item in the page metadata (article:published_time): 2022-04-12, 2022-05-23 (table replaced 2022-05-27, the later date is used), 2023-04-20, 2024-04-16, 2024-05-24, 2025-05-26; for the 2025 building round the item is dated three days before the meeting, so the meeting date 2025-04-11 is used.
- **What was parsed.** 171 rows from seven tables (building 2022-2025, equipment 2022, 2024, 2025). 96 rows have a public applicant (municipality, rescue department, wellbeing county); the other 75 are volunteer fire brigades, which do not publish tenders. The 2023 equipment table has only volunteer brigades. Scripts psr_parse.py, psr_measure.py.
- **Join.** Sirens: the rescue service that got the grant is the buyer or is named in the title, and the title is about public warning sirens. Fire stations: same municipality and the station name in a works or design tender. Vehicles: same rescue service and same vehicle class.
- **Numbers, sirens (26 granted rows: 3 in 2022, 13 in 2024, 10 in 2025).**
  - Followed by a siren tender within 12 months: **10 of 26 (38%)**, median lead **110.5 days** (IQR 67-301; leads 10, 27, 80, 105, 109, 112, 146, 296, 315, 326).
  - Baseline 1, mirrored window (rounds 2024 and 2025): 4 of 23 (17%) had a siren tender in the 12 months before; all four are in the 2025 round and are the purchases that followed the 2024 grants.
  - Baseline 2, control group: rescue services WITHOUT a siren grant in the round (21 services in the country): 2 of 19 (11%) published a siren tender in the 12 months after the round.
  - Lag: of 17 rows with any matching tender, 9 had an earlier one; these are repeat buyers (a siren batch every year or two), not the same batch.
  - Hand check of the 10 automatic matches: 9 written to pairs.csv; 1 left out as uncertain (a 2026-2028 loudspeaker framework against a grant for the 2025 expansion). One of the nine came 10 days after the list, so that tender was prepared before the decision.
  - The whole tender table holds only 17 siren tenders in 2022-2026: a narrow niche. One of them (2025-11-03, published by an in-house procurement company, no county in the title) could not be assigned to a rescue service and is counted on neither side.
- **Numbers, municipal fire stations (17 granted rows 2022-2025).** 3 of 17 followed within 12 months (31, 72 and 144 days), 4 of 16 within 24 months; 0 of 5 had a tender in the 12 months before. But 2 of the 6 REJECTED municipal applications of 2022 were tendered anyway within 12 months (2 and 50 days after the decision), so the grant is not what releases the tender. Many granted projects are repairs far below the national publication threshold. **Too small to call**; 3 pairs written.
- **Numbers, rescue vehicles (2022 round, 29 granted rows).** Automatic join (rescue service + vehicle class): 5 of 29 within 12 months, median 123 days; hand check: 1 names the same town, 1 matches on class and buyer only, 3 name another town. Rejected applications: 0 of 10. Baseline not measured: the tender table has no notices before 2022-01 and no TED notices before 2023-01-02, so EU-level vehicle tenders in the seven months after the decision are missing. From 2023 on the tables hold no vehicle grants to the county rescue services (2023: volunteer brigades only; 2024 and 2025: every county row is a siren project). **DEAD going forward**; 2 pairs written (sector vehicles).
- **Rule for a supplier.** When a county rescue service appears with a siren grant in the Fund's May decision table, expect its siren tender within about 1-10 months in four cases out of ten; a county without a grant rarely buys sirens that year (2 of 19).

Worked examples (in pairs.csv, family fi-psr-fire-fund-grant):
1. Lapland wellbeing county, renewal of 6 sirens in Rovaniemi: table 2024 (news item 2024-05-24, https://www.palosuojelurahasto.fi/wp-content/uploads/Liite-1-Kalustohankepaatokset-2024.pdf) -> TED 219828-2025 "Väestöhälyttimien hankinta", 2025-04-04 (315 days), https://ted.europa.eu/en/notice/-/detail/219828-2025
2. South Karelia wellbeing county, two sirens in Imatra: table 2025 (news item 2025-05-26, https://www.palosuojelurahasto.fi/wp-content/uploads/Liite-1-Kalustohankkeet-2025.pdf) -> TED 533182-2025 "Väestövaroitushälyttimet ja niiden huolto", 2025-08-14 (80 days), https://ted.europa.eu/en/notice/-/detail/533182-2025
3. Parikkala municipality, renovation of Saari fire station: table 2023 (news item 2023-04-20, https://www.palosuojelurahasto.fi/wp-content/uploads/Rakennushankehaku-paatos-avustuksittain-2023.pdf) -> Hilma 2023-136303 "Saaren paloaseman peruskorjaus", 2023-09-11 (144 days), https://www.hankintailmoitukset.fi/fi/public/procurement/92627/notice/136303/overview (title repeats the grant row word for word)

### Checked and dropped (DEAD or not measurable)

- **Ministry approval of county investment plans (STM, SM, VM).** DEAD as a separate signal: approvals name no project (see Gate C). Use the county plan itself.
- **Device rows in more county plans.** Only Pirkanmaa lists single devices. Pohjois-Pohjanmaa 2026-2029 and Lappi 2025-2028 were also opened today: devices are one lump sum ("Laite- ja kalustohankinnat"), no rows to join. Vantaa-Kerava, Ita-Uusimaa, Satakunta and Kainuu give device classes at best.
- **Ministry of Finance statements on large ICT changes (information management act, section 9).** No public dated list of statements was found on vm.fi (the page https://vm.fi/tiedonhallintalain-lausuntomenettely carries guidance only). Not measured.
- **ARA / Varke housing investment grants, STEA grants, MAL agreement projects, school and library construction grants.** No dated project list was located in the time available. Not measured.
- **Finance Committee grant decisions for a named construction project.** None exist in 2022-2026 (grant items are yearly general grants: forestry centre, VTT, development aid).
- **Hilma live verification.** The national notice pages are a JavaScript shell and the API needs a key this lane does not hold; the 45 national-notice pairs are marked "not checked" and were confirmed only against the lead's API dump (fi/hilma.jsonl).

### Pictures

In /bulk2/runs/prompthack-viran/work/w3-gates-wide/img/ :
- fifund_fi_funder_gates_hit_rate_vs_baseline.png (and .svg): all gates of this lane, share followed against baseline, median lead.
- fifund_okm_sports_facility_financing_plan_2024_2027_page-1.png: what Gate A looks like at source.
- fifund_pirkanmaa_county_investment_plan_2025_2028_device_rows_page-09.png: the device rows of Gate C.
- fifund_traficom_walk_cycle_grant_list_2024_page-1.png: the grant list of Gate G.
- fifund_fire_protection_fund_equipment_grant_table_2024_page-01.png: the decision table of Gate I (siren rows of the southern region).

---

## Detail: Finland, other decision systems

Written 28 Nov 2026 by the lane lead. Everything was fetched and counted today.

### What was done
- Many Finnish municipalities, joint authorities and one wellbeing county publish agendas and minutes in the Dynasty system on oncloudos.com. We probed 2,933 candidate host names and found 95 live systems (for example https://espoo.oncloudos.com, https://kuopio.oncloudos.com, https://pshva.oncloudos.com, https://hsy10.oncloudos.com, https://hslfi.oncloudos.com).
- We read every meeting since January 2023: 222,099 agenda items, 98,301 after removing repeats. Each item has a meeting date, a title and a stable link of the form https://<host>/cgi/DREQUEST.PHP?page=meetingitem&id=<id>.
- Tender side: the same Finnish tender table as for the other Finnish gates (48,025 tenders since 2023). Join rule: same buyer and the tender title names the object of the agenda item. Baseline: the same search in the mirrored window before the meeting.

### Result 1. Needs assessments and project plans: the early gate holds in 62 more systems
- 843 agenda items approve a needs assessment, project plan, street plan or building decision (most in Espoo 183, Sipoo 51, the regional water utility 47, Kuopio 45, Nurmijärvi 38, Ylöjärvi 36, Salo 32).
- Works tender naming the same building or street within 730 days: 45 of 318 by the script, 39 of 318 (12%) after reading every match by hand; median 193 days (middle half 79 to 475). Baseline, 730 days before: 18 of 491 (4%), not hand-cleaned, so it is generous to the baseline.
- Within 365 days: 45 of 582 (8%) after reading, median 130 days, against 18 of 673 (3%) before.
- Any tender (design included) within 730 days: 46 of 320 (14%) after reading, median 212.5 days, against 22 of 497 (4%).
- Precision of the title match: 64 matched tenders read, 49 right (77%). The 15 wrong ones are left out of the pairs file.
- Examples:
  - Raahe, Koivuluoto Areena: project plan approved 2023-06-28 → works tender 2024-02-29 (TED 124383-2024), 246 days.
  - Espoo, Vallipuisto daycare: project plan approved 2023-08-28 → works tender 2025-06-17 (TED 385246-2025), 658 days.
  - Siilinjärvi, Suininlahti school: needs assessment 2025-05-20 → design-and-build tender 2026-02-09 (TED 92109-2026), 265 days.

### Result 2. "Start the tendering" items in these smaller systems: NOT EARLY
- 312 agenda items start a procurement or carry the bare title "... kilpailutus".
- Tender within 365 days after: 16 of 216 (7%) after reading (18 by the script). Tender in the 365 days BEFORE: 37 of 256 (14%).
- With strict start wording only ("käynnistäminen", "tarjouspyynnön hyväksyminen", "hankintavaltuus"): 6 of 68 after against 10 of 77 before.
- Reading: in small municipalities the board item named after the tender is usually the award, or the notice is already out. The start gate that works in Helsinki and in the large systems (Tampere, wellbeing counties) does not carry over. 17 clean forward pairs are kept in the pairs file.

### Result 3. Helsinki region transport authority: bus tender rounds, exact number, 1 to 8 days
- The board starts each bus tender round by number ("Bussiliikenteen kilpailukierroksen 61/2025 käynnistäminen") and each replacement-bus tender.
- 9 start decisions from August 2025 to September 2026 (the system holds minutes since December 2024). 8 were followed by the tender; the ninth (a rail competition started 2025-04-08) has no tender yet.
- Lead to the first tender: 1, 1, 2, 3, 6, 8, 17 and 40 days; median 4.5 days. Four are joined by the exact round number.
- No tender of the same round existed before the decision (0 of 9).
- Reading: certain and exact, but the notice follows within days. The earlier trace for bus rounds is the multi-year tendering programme, not this decision.
- Example: round 62/2025 started 2025-09-16 (https://hslfi.oncloudos.com/cgi/DREQUEST.PHP?page=meetingitem&id=2025275-5) → tender 2025-09-17 (https://ted.europa.eu/en/notice/-/detail/606332-2025).

### Result 4. Helsinki region water utility: board approval of water and sewer project plans. WEAK
- The board approves a project plan for each larger water or sewer project: 36 such plans from December 2024 to November 2026.
- A tender of the utility naming the project followed for 5 so far: after 10, 130, 147, 290 and 388 days (median 147).
- Of the 20 plans with a full year of follow-up, 2 were followed within 365 days and 1 more after 388 days.
- For 2 plans the tender came first (office floors of the Ilmala water tower; the update of the Pitkäkoski plant plan).
- Why so few: most pipe renewals are built inside the member cities' street contracts or ordered under frame agreements, so no separate notice names them.
- Example: Eteläinen Ruskeasuo sewer separation and network renewal, plan approved 2025-01-31 (https://hsy10.oncloudos.com/cgi/DREQUEST.PHP?page=meetingitem&id=2025179-3) → works tender 2025-11-17 (https://ted.europa.eu/en/notice/-/detail/761512-2025), 290 days.

### Files
- Host list: fisys/dyn_hosts.json. Crawl: fisys/dyn/<host>.jsonl. Scripts: fisys/dyn_probe.py, dyn_crawl.py, dyngates.py, build_dyn_pairs.py. Results: fisys/dyngates_out.json, dyn_clean.json. Pairs: fisys/pairs.csv (81 rows; 78 signal pages confirmed live with date and object, 3 with the page seen but the object words not matched by the script).

---

## Detail: Netherlands, state ICT review

Written 28 Nov 2026 by the lane lead. Everything was fetched and counted today.

### What the gate is
- Large ICT projects of Dutch ministries and state agencies are reviewed by the ICT review board (Adviescollege ICT-toetsing) before they go ahead. Each advice is published with the ministry, the project name, a description and a date.
- Where public: https://www.adviescollegeicttoetsing.nl/onderzoeken/afgeronde-onderzoeken-2025-en-eerder and .../afgeronde-onderzoeken-2026 (one table row per advice, linking to the advice document page). Reviews still running are listed at .../lopende-onderzoeken.
- Signal date: the latest of the advice date in the table, the publication date on the document page and the page's "available from" date, so the date is never too early.
- Tender side: all 84,991 Dutch notices in the TED mirror (2023 to Nov 2026). Join rule: same ministry or agency and the tender title names the project. Candidates were listed by script (project name, acronym, agency) and by a second search on the agency's IT tenders, then every candidate was read by hand.

### Numbers
- 69 advices from February 2023 to November 2026. Left out: 4 postscripts to earlier advices and 2 that are not about one project. 
- Followed by a tender naming the project within 365 days: 2 of 48 (4%) advices old enough (the truck toll: 31 and 115 days; the prison service patient record system: 193 days, a re-tender).
- Tender for the same project ALREADY published in the 365 days before the advice: 7 of 47 (15%) advices that have a full year of earlier tender data (police finance suite, tax office contact centre, tax office VAT system, health ministry personal health environment, prison service patient record, social insurance bank infrastructure sourcing, the Van Brienenoord bridge).
- Market consultations (not tenders) followed 3 more advices (digital identity wallet 93 days, vaccination register 299 days, storm-surge barrier control system 81 days).
- Verdict: DEAD as an early signal. The review is asked for when the buying is already under way, and much of the rest is bought through existing framework contracts, so no tender ever names the project. The list of reviews still running is the better watch list, but it carries no date and could not be measured.

### Examples
- Truck toll (Vrachtwagenheffing): advice published 2023-05-12 (https://www.adviescollegeicttoetsing.nl/documenten/2023/05/12/bit-advies-programma-vrachtwagenheffing) → concession tender for the main service provider 2023-09-04 (https://ted.europa.eu/en/notice/-/detail/532792-2023), 115 days. A support-services tender for the same programme was already out 17 days before the advice.
- Prison service patient record (EPD): advice 2024-12-02 (https://www.adviescollegeicttoetsing.nl/documenten/2024/12/02/advies-elektronisch-patientendossier-epd-vernieuwing) → tender for the general-practice information system 2025-06-13 (https://ted.europa.eu/en/notice/-/detail/383645-2025), 193 days. The same system had already been tendered on 2024-04-08.
- The reverse order, police finance suite (FMS+): tenders 2023-12-18, 2024-03-29 and 2025-03-20 (https://ted.europa.eu/en/notice/-/detail/182458-2025); advice published 2025-11-23.

### Files
- it/acict.json (the 69 advices with dates and links), it/nl_notices.json (Dutch notices), it/ac_cand.py, ac_grep.py, ac_grep2.py (candidate lists), it/pairs.csv (3 pairs).

---

## Detail: energy grid and state IT gates

Written 28 Nov 2026 (UTC). Tender end: TED mirror (notices 2 Jan 2023 to 27 Nov 2026), kind = competition, first notice per procedure.
Signal ends were fetched live on 28 Nov 2026. All counts below are measured; where something was not measured it says so.

### Summary

| Gate | Signals | Followed by a named tender | Median lead (first tender) | Baseline / placebo | Tender came before the signal | Pairs written |
|---|---|---|---|---|---|---|
| 1. DK Energinet project list, phase "under establishment" (dk-energinet-lup) | 78 list lines (2022 list) | 14 of 78 lines so far (12 projects); 10 of 78 within 24 months | 425 days (12 projects) | "possible projects" on the same list: 0 of 82 within 24 months, 1 of 82 so far | 2022 list: not observable. 2024 list: 7 of 140 lines had a tender in the 12 months before (automatic rule) | 46 |
| 1b. same list, phase "in maturation" | 122 list lines | 10 of 122 so far; 0 of 122 within 24 months | 1,410 days (10 projects) | same placebo | not observable | (in the 46) |
| 2. DK Energinet Act section 4, notice to the Folketing committee (dk-energinet-par4-committee) | 12 projects (May 2022 to Sep 2025) | 5 of 12 within 12 months; 3 of 8 within 24 months (older cohort) | 235 days (8 projects with a tender) | withdrawn or paused applications: 0 of 2 had a tender; no proper placebo built | 1 of 8 (where the year before is observable) | 15 |
| 3. DK Statens It-raad status report, first listing of a project (dk-itraad-status) | 41 new projects (Sep 2022 to Jun 2025 editions) | 6 of 41 so far; 2 of 41 within 12 months | 452 days (6 projects) | the 12 months BEFORE the listing: 5 of 41 had their tender then | 5 of 41 (more than after) -> DEAD as an early signal | 8 |
| 4. NO Digdir co-financing awards (no-digdir-medfinansiering) | 25 projects (2023 to 2025 awards) | 2 of 25 within 12 months | 67 and 166 days (two cases only) | not measured | 2 of 25 (against the page date, see text) | 3 |
| 5. US Technology Modernization Fund investments (us-tmf-investment) | 46 investments (start 06/2022 to 06/2025) | 1 of 46 (subject match only); 4 more had only market research notices | 245 days (single case) | not measured | 0 of 46 | 0 -> DEAD |

Total: 72 rows in pairs.csv (58 different tenders; 14 tenders appear under both Energinet gates because both signals point at the same project). Sectors: energy 61, IT 11.

Picture: /bulk2/runs/prompthack-viran/work/w3-gates-wide/img/engrid_dk_energinet_project_list_phase_vs_days_to_first_tender.png

---

### Gate 1. Denmark: Energinet's long-term development plan project list (dk-energinet-lup)

**What the gate is.** Energinet (the Danish state grid company) may not build a line or station without approval under section 4 of the Energinet Act. Every two years it publishes its long-term development plan (LUP) with a project list. The list sorts every project into three phases: "Projekter under etablering" (final approval obtained, being built), "Projekter i modning" (being prepared, approval not yet final) and "Mulige projekter" (possible, no decision). So the phase column is the published result of the approval step.

**Who says yes.** Energinet's own board for small projects; the climate and energy minister for projects above DKK 150 million (after a recommendation from the Danish Energy Agency); above DKK 1 billion the minister must also present the case to the Folketing committee (gate 2).

**Where it is public.**
- LUP 2022 project list (appendix H, electricity), 294 project lines, data as of 1 March 2022: https://www.energinet.dk/media/oa2n0acw/lup22-appendiks-h-projektliste-el-842392411.pdf (PDF, 32 pages, fetched 200). Public date 24 May 2022 = date of Energinet's news item that links the appendix: https://www.energinet.dk/Om-nyheder/Nyheder/2022/05/24/LUP/
- LUP 2024 geographic project list (hearing version, dated 13 May 2024 on the cover), 487 lines: https://www.energinet.dk/media/2isdq5tl/lup24-hoering-geografisk-projektliste-eltransmission.pdf
- Fields per line: project name (voltage, station or line, type code REI = reinvestment, NUP = new build), expected commissioning year, phase, type. No API; PDF tables parsed with pdftotext (script scripts/lup_parse.py, output out/lup_projects.json).

**How it is joined.** One sentence: a list line is matched to an Energinet call for competition on TED when the notice title or description names the same station, line or Energinet project code (for example HAT-RYT, ORH-VONØ, REV-LAG, SLF01). An automatic version of the rule exists (scripts/lup_match_strict.py: place name from the list line must be in the notice title, or two place names in title plus description; gas and hydrogen notices, framework agreements and qualification systems left out; relay-protection lines left out). Every pair in pairs.csv was then read by hand, and nine automatic matches were thrown out (same station, different project).

**Numbers, LUP 2022 (signal 24 May 2022, followed for 4.5 years).**
- "Under establishment": 89 lines, 78 without the relay-protection lines. 12 projects covering 14 lines got at least one named tender. First tender after 230, 253, 255, 293, 385, 393, 456, 692, 1,133, 1,409, 1,437 and 1,455 days: median 425 days. Within 24 months: 8 of the 12 projects (10 of 78 lines).
- "In maturation": 122 lines without relay lines. 10 got a named tender, after 835 to 1,641 days: median 1,410 days. Within 24 months: 0 of 122.
- "Possible projects" (the placebo): 82 lines. 1 got a named tender (station Hørning, 764 days). Within 24 months: 0 of 82.
- Automatic rule without hand corrections, same list: under establishment 9 of 70 within 24 months and 16 of 70 so far; in maturation 0 of 114 and 9 of 114; possible 0 of 77 and 1 of 77. (Denominators are the lines that carry a place name.)
- Tenders before the signal: not observable for this list. The TED mirror starts on 2 Jan 2023, 223 days after the list came out, so tenders in the first 223 days are also missing. The hit rates are therefore lower bounds and no lead can be shorter than 223 days.

**Numbers, LUP 2024 (signal 13 May 2024, followed for 2.5 years, automatic rule, read but not fully hand-corrected).**
- "Under establishment": 140 lines with a place name. 20 followed by a tender (13 within 24 months). 7 had a tender in the 12 months BEFORE the list (on reading, 5 of the 7 are real: Revsing-Landerupgård, Hatting-Ryttergård, the Copenhagen KBH05 cable, Orehoved, Endrup-Idomlund). So for part of this phase the list confirms work that is already being bought.
- "In maturation": 78 lines, 0 followed by the automatic rule (1 by hand: Grønt Net stage 2, 287 days).
- "Possible": 231 lines, 1 followed.

**Why the hit rate is low.** Most lines are small reinvestments. Energinet buys those through framework agreements and qualification systems (cables, transformers, station works), which do not name the project on TED. The named tenders are the large ones: submarine cables, new stations, civil works, project insurance.

**Three worked examples.**
1. 150 kV Hatting-Ryttergård cable, listed "under establishment" on 24 May 2022 (https://www.energinet.dk/media/oa2n0acw/lup22-appendiks-h-projektliste-el-842392411.pdf) -> "Purchase of 150 kV AC submarine cable - HAT-RYT", 22 Feb 2023, https://ted.europa.eu/en/notice/-/detail/111417-2023. Lead 274 days. Five more calls for the same project followed up to Oct 2025.
2. 132 kV Lolland og Sydsjælland phase 2 (Vordingborg Nord, Orehoved, Nørre Radsted), listed "under establishment" on 24 May 2022 (same PDF) -> "Purchase of Submarine & Landcable ORH-VONØ", 23 Aug 2023, https://ted.europa.eu/en/notice/-/detail/509782-2023. Lead 456 days. The offshore works followed after 937 days (https://ted.europa.eu/en/notice/-/detail/767774-2024) and the three stations after 1,473 days (https://ted.europa.eu/en/notice/-/detail/387763-2026).
3. 400 kV Øresund System 2 cable, listed "in maturation" on 24 May 2022 (same PDF) -> "400 kV-kabel onshore kabelinstallation og ilandføring", 5 Sep 2024, https://ted.europa.eu/en/notice/-/detail/534227-2024. Lead 835 days, the shortest of the maturation group.

**Rule a supplier can act on.** When a line or station moves into "Projekter under etablering" on Energinet's project list, the first named cable, civil-works or insurance tender for the large projects comes about 8 to 24 months later (median 14 months); a line that is only "i modning" is three to four and a half years away, and a "mulig" line can be ignored for two years.

---

### Gate 2. Denmark: section 4 application reported to the Folketing committee (dk-energinet-par4-committee)

**What the gate is.** For Energinet projects above DKK 1 billion the minister must inform the Folketing Climate, Energy and Utilities Committee: first that an application has been received, then the presentation of the case, then the approval. Each step is a dated committee document.

**Who says yes.** The climate, energy and utilities minister, after the committee has seen the case.

**Where it is public.** Folketinget open data (OData API, no key): https://oda.ft.dk/api/Dokument?$filter=substringof('Energinet',titel) . Fields used: id, titel, dato, typeid. 1,050 documents have "Energinet" in the title; the section 4 ones were picked by reading the titles (out/oda_verify.json holds the ones used, fetched live with status 200). The signal date is the field dato. The human pages and PDFs on ft.dk sit behind a Cloudflare check (403 from this box, from a home connection and from the fetch tool), so the API record is the signal URL, in the form https://oda.ft.dk/api/Dokument(<id>)?$format=json .

**How it is joined.** One sentence: the project named in the committee document is matched to Energinet calls for competition whose title or description names that project, its station or its project code; read by hand.

**The 12 signals (first committee document naming the project) and what followed.**
1. Midt- og Vestjylland grid reinforcement, 17 May 2022 (doc 990289) -> first named tender after 400 days.
2. Energy Island Bornholm grid, 22 Jun 2022 (doc 998442) -> 264 days.
3. Hydrogen backbone, maturation application, 22 Jun 2023 (doc 1047766) -> only a qualification-system notice after 636 days (177552-2025) and a framework call after 810 days.
4. Grid structure in North-West Zealand, 23 Nov 2023 (doc 1070951) -> no named tender found.
5. Grid extension for Kriegers Flak II, 16 Jan 2024 (doc 1080654) -> none; application put on hold in Oct 2025.
6. East Jutland grid reinforcement, 16 Jan 2024 (doc 1080653) -> none; application withdrawn in Jun 2024.
7. Kassø station reinvestment and extension, 22 Feb 2024 (doc 1087522) -> 572 days.
8. New grid structure for North Jutland, 4 Jun 2024 (doc 1108076) -> no named tender verified.
9. New grid between Aarhus and Aabenraa, 20 Dec 2024 (doc 1140020) -> 144 days.
10. Bornholm AC station Lindehøj (supplement), 31 Jan 2025 (doc 1145313) -> 206 days.
11. New grid for South Zealand and Lolland-Falster, 14 Feb 2025 (doc 1147591) -> 10 days. A cable call for the same project was already out 254 days BEFORE (331712-2024).
12. Hydrogen pipeline Esbjerg to Germany, approval of two applications, 2 Sep 2025 (doc 1180554) -> a framework call 7 days later; a qualification-system notice was out 167 days before.

**Numbers.**
- Followed within 12 months: 5 of 12 (numbers 2, 9, 10, 11, 12). For numbers 1 and 2 the first 7 months after the signal are outside the tender data.
- Older cohort with a full 24 months (numbers 1 to 8): 3 of 8 (numbers 1, 2, 7); 4 of 8 if the hydrogen qualification-system notice is counted.
- Median lead to the first named tender: 235 days over the 8 projects that have pairs in pairs.csv (10, 144, 158, 206, 264, 400, 572, 810 days; the 158 is the supplementary decision of 13 Nov 2025 for Lolland og Sydsjælland phase 3+4, which is too young for the 12-month count).
- Baseline: no proper placebo built. The nearest thing: the two applications that were withdrawn or put on hold (numbers 5 and 6) had 0 tenders. The placebo of gate 1 (possible projects, 0 of 82 in 24 months) describes the same buyer.
- Tender before the signal: observable for the 8 signals from 2024 on; 1 of 8 had a real call in the 12 months before (number 11), 2 of 8 if the hydrogen qualification system is counted.
- Too young to count: Konti-Skan Connect reinvestment (application 19 Jan 2026; a tender was out before, 791606-2025) and station Tjele (17 Jun 2026; nothing yet).
- Earlier notifications from 2019 to 2021 exist, but their follow-up window lies before the tender data starts.

**Three worked examples.**
1. Midt- og Vestjylland: presentation to the committee on 17 May 2022, https://oda.ft.dk/api/Dokument(990289)?$format=json -> "Graveentreprise for projekt Revsing-Landerupgaard (REV-LAG) og Projekt Midt- og Vestjylland (MVJ)", 21 Jun 2023, https://ted.europa.eu/en/notice/-/detail/370515-2023. Lead 400 days.
2. Kassø station: application reported on 22 Feb 2024, https://oda.ft.dk/api/Dokument(1087522)?$format=json -> "Bygge- og anlægsarbejder for Etape 1 ved Kassø Station", 20 Nov 2025, https://ted.europa.eu/en/notice/-/detail/770737-2025. Lead 637 days (first smaller call after 572 days, https://ted.europa.eu/en/notice/-/detail/603705-2025).
3. Bornholm AC station Lindehøj: reported on 31 Jan 2025, https://oda.ft.dk/api/Dokument(1145313)?$format=json -> "Energinet, CAR Insurance, AC Lindehøj", 25 Aug 2025, https://ted.europa.eu/en/notice/-/detail/552535-2025. Lead 206 days.

**Rule a supplier can act on.** When the minister tells the Folketing committee that Energinet has applied under section 4 for a named grid project, expect the first named tender within 5 to 20 months in about half the cases; if the application is withdrawn or paused, nothing is bought.

---

### Gate 3. Denmark: Statens It-raad half-yearly status report (dk-itraad-status): measured, DEAD as an early signal

**What the gate is.** State IT projects above DKK 15 million must be risk-assessed by the national IT council (Statens It-raad) before they start. The council's assessments are not published one by one with a date. What is public is the half-yearly status report from the Agency for Public Finance and Management (Økonomistyrelsen), which lists every project that has passed the assessment and is running, with a traffic light.

**Where it is public.** Index: https://oes.dk/it-og-oekonomistyring/statens-it-raad/statusrapporter/ . Eight PDFs were used (second half 2021 to first half 2025), all fetched with status 200 and read with pdftotext. Example: https://oes.dk/media/nzyhepya/statusrapportering-1-halvaar-2022.pdf . The reports appear 6 to 13 months after the half-year they describe. Signal date = the PDF creation date in the file (publication cannot be earlier; the web archive has no capture before January 2025, so the true publication day was not confirmed).

**How it is joined.** One sentence: a project is dated by the first report that lists it, and matched to a TED call for competition by the same authority that names the same system or programme in the title. 79 project names were listed by hand from the eight reports (out/itraad_master.json); the 41 that first appear in the reports of Sep 2022 to Jun 2025 form the cohort (projects in the very first report could have been listed earlier, and the 13 new ones in the Feb 2026 report are too young).

**Numbers.**
- Followed by a named tender after the first listing: 6 of 41 so far (Nyt SIS 455 days, STAR business systems 223, SB/SKS 1,469, Arbejdstilsynet 974, KOT-optagelse 448, NemKonto re-tender 265). Median 452 days. Within 12 months: 2 of 41.
- Tender in the 12 months BEFORE the first listing: 5 of 41 (AU student system 196 days before, TUS3 165, NemKonto 53, SupTech 336, new driving-licence register 237). In the Feb 2026 report 2 more of 13 (ODIN2 266 days before, GloBE 308).
- So the year before the listing holds more of the main tenders (5) than the year after (2). That comparison is the baseline: the report lags the purchase.
- The six that follow are follow-on contracts (consultants, maintenance, operation), not the main system purchase.
- The year before is not observable for the Sep 2022 report (tender data starts Jan 2023).

**Three worked examples.**
1. Nyt SIS (student system programme, DTU), first listed in the report created 21 Sep 2022, https://oes.dk/media/nzyhepya/statusrapportering-1-halvaar-2022.pdf -> "It-konsulentydelser til Programmet Nyt SIS", 20 Dec 2023, https://ted.europa.eu/en/notice/-/detail/772545-2023. Lead 455 days.
2. KOT-optagelse (admission system), first listed in the report created 8 Jan 2025, https://oes.dk/media/i3zoyy2b/statusrapportering-for-statslige-it-projekter-1-halvaar-2024-1.pdf -> "Kontrakt vedrørende vedligeholdelse og videreudvikling af KOT-optagelse", 1 Apr 2026, https://ted.europa.eu/en/notice/-/detail/223000-2026. Lead 448 days.
3. Counter-example: SupTech (financial supervisor) was first listed in that same Jan 2025 report, but its tender was published on 7 Feb 2024, https://ted.europa.eu/en/notice/-/detail/81160-2024, 336 days earlier.

**Verdict.** DEAD as a way to see the main contract coming: a project is on the list because it is already running, and its supplier is often already named in the annex. Weak use only: a listed project tends to produce a follow-on tender one to four years later.

**Rule a supplier can act on.** Do not wait for the It-raad status report; in Denmark the earlier public trace of a state IT purchase is the market-dialogue notice on TED (seen for SupTech, TUS3, the driving-licence register and GloBE 4 to 12 months before the tender).

---

### Gate 4. Norway: Digdir co-financing scheme (no-digdir-medfinansiering): measured, weak

**What the gate is.** The Norwegian Digitalisation Agency (Digdir) co-finances state digitalisation projects (medfinansieringsordningen). An agency applies; Digdir commits up to half of the project cost. The list of supported projects is public.

**Where it is public.** https://www.digdir.no/finansiering/prosjekt-med-stotte-fra-medfinansieringsordningen/884 : 111 projects with agency, title and amount; a year filter (2016 to 2026) gives the award year (2022: 8, 2023: 8, 2024: 7, 2025: 10, 2026: 5). The site answers 502 to plain curl from this box; the pages were read through the fetch tool. Dating is the weak point: the 2023 awards have a dated news item (4 May 2023, https://www.digdir.no/medfinansieringsordningen/1325-mill-kroner-til-atte-digitaliseringstiltak/4519 ); for 2024 and 2025 no dated award announcement was found, so the signal date is the creation date of the project page (23 Oct 2024 and 20 Oct 2025), which is later than the real commitment.

**How it is joined.** One sentence: agency plus system named in the award is matched to a TED call for competition by the same agency for that system (all Norwegian TED notices 2023 to 2026 searched by agency name, then read).

**Numbers (25 projects awarded 2023 to 2025).**
- Followed by a matching tender within 12 months: 2 of 25 (Kulturdirektoratet's new case-handling system, 67 days; Norsk Akkreditering's NAFS, 166 days).
- Tender before the dated signal: 2 of 25 (Finanstilsynet's EU reporting hub, tender 5 Jul 2024, 110 days before the page date; STAMI's EXPO database, tender 7 May 2025, 166 days before the page date). Both may in truth have come after the commitment; the commitment dates were not found.
- 2022 awards (8 projects): not counted, most of the follow-up window is before the tender data starts. 2026 awards (5 projects, news item 15 Jun 2026): too young; none followed yet.
- Baseline: not measured.

**Worked examples.**
1. Kulturdirektoratet, "Ny systemstøtte (NYSS)", commitment published 4 May 2023 (URL above) -> "Cloud case management system - qualification phase", 10 Jul 2023, https://ted.europa.eu/en/notice/-/detail/416052-2023. Lead 67 days (the notice does not name NYSS; match is agency plus object).
2. Same award -> "New System support for management - Qualification phase", 19 Nov 2024, https://ted.europa.eu/en/notice/-/detail/704264-2024. Lead 565 days.
3. Norsk Akkreditering, "Fagsystem NAFS", project page created 23 Oct 2024, https://www.digdir.no/medfinansieringsordningen/norsk-akkreditering-norsk-akkreditering-fagsystem-nafs/6320 -> "Procurement of a trade system" (description names NAFS), 7 Apr 2025, https://ted.europa.eu/en/notice/-/detail/221776-2025. Lead 166 days.

**Verdict.** Weak. Most supported projects are built in-house or bought through existing framework agreements and never show up as a named tender on TED. Useful only for small agencies without their own developers (the two hits are both such agencies).

**Rule a supplier can act on.** When a small Norwegian agency without its own development staff gets Digdir co-financing for a new case-handling system, a tender for that system follows within about six months; for large agencies the award predicts nothing on TED.

---

### What failed, and why

- **Norway, Statnett licence (NVE anleggskonsesjon) -> tender: DEAD by construction.** Statnett published 73 calls for competition on TED in 2023 to 2026; 0 of 73 are for a named line or substation. They are qualification systems, framework agreements, IT and services. Grid works are bought inside the qualification system and stay invisible. The NVE licence list was not downloaded; hit rate not measured.
- **Sweden, Svenska kraftnät concession or investment decision -> tender: thin, not measured.** 59 calls on TED in 2023 to 2026, mostly qualification systems ("Kvalificeringssystem för Byggnation av 220 och 400 kV luftledningar") and frameworks; about six name a project (for example 246970-2025 Vattjom-Njutånger, 336581-2025 Njutånger-Mehedeby, 340756-2025 Anneberg-Skanstull). No signal list was built.
- **Finland, Fingrid investment decisions: not repeated.** Lane ../fiperm measured Fingrid releases and the Energy Authority permits; see /bulk2/runs/prompthack-viran/work/w3-gates-wide/fiperm/.
- **Denmark, hydrogen backbone:** the section 4 approvals are followed only by qualification-system notices and one framework call, so there is no project-level tender to wait for.
- **Denmark, It-raad status report:** DEAD as an early signal (gate 3).
- **United States, Technology Modernization Fund -> SAM.gov (us-tmf-investment): DEAD as a tender signal (measured).**
  - What it is: the Technology Modernization Fund board (at the General Services Administration) grants money to federal agency IT projects. Where public: https://tmf.cio.gov/investments/ listed 73 investments on 28 Nov 2026; each detail page shows "Investment start: MM/YYYY", the amount and a status. All 73 detail pages were fetched live. Signal date used = last day of the start month (month precision only; the day the page first appeared was not measured).
  - Cohort: 46 investments starting 06/2022 to 06/2025 (22 earlier ones fall before usable SAM.gov data, 5 later ones are too young).
  - Join tried: same agency (department / sub-tier in SAM.gov) plus project keywords in title or description, then read by hand. Tender = Presolicitation, Solicitation or Combined Synopsis/Solicitation in /bulk2/runs/prompthack-viran/work/w3-gates-wide/us/out/sam_all_slim.parquet (1,549,295 notices to 27 Nov 2026).
  - Result: **1 of 46** had a tender-type notice on the same subject after the start month: NIST "Improving AI evaluations" (start 07/2024, https://tmf.cio.gov/investment/establishing-standards-to-help-federal-agencies-safely-and-responsibly-deploy-ai-in-ways-that-benefit-the-american-public/) -> presolicitation 1333ND25QNB100143 posted 2025-04-02, https://sam.gov/opp/6540b0192a394024b35af15ae5e5d0b7/view, 245 days after 2024-07-31. The notice does not mention the fund, so this is a subject match only and it is NOT written to pairs.csv.
  - 4 more of the 46 were followed only by market research notices (request for information, sources sought, industry day), which do not count as tenders: DHS HSIN (2023-08-10), USAGM zero trust (2023-05-12), NTSB docket management (2024-03-25), Selective Service defense readiness system (2026-02-27). Selective Service also posted a website modernization solicitation on 2026-06-01; not counted, because the fund page does not mention the website.
  - Tender before the signal: 0 of 46 found on reading the keyword hits (one Social Security forms request for information on 2023-11-08, 11 months before the 10/2024 start, is market research). Median lead: single case, 245 days. Baseline: not measured.
  - Identifier check: a search of all SAM.gov notices since 2021 for "Technology Modernization Fund" or the acronym found 17 notices; 16 use the acronym for something else and 1 is an award notice for a task order (Veterans Affairs, 2024-07-03). No tender-type notice names the fund.
  - Why dead: the fund pages give no solicitation number, contract or vendor, and the money is mostly spent through task orders on existing contracts, which are not posted as open SAM.gov notices. Caveat: the SAM.gov file is thin for 2022 and about 82% complete for 2023 (see ../us/REPORT.md), so the 2022 starts are under-observed. The five SAM.gov notices named above were re-fetched live from https://sam.gov/api/prod/opps/v2/opportunities/<NoticeId> (all HTTP 200, dates and titles as stated).
- **ft.dk pages and PDFs:** blocked by a Cloudflare check from every route tried; the open-data API was used instead, so the committee documents were verified by title and date, not by reading the PDF text.
- **TED mirror start (2 Jan 2023):** cuts off the first 7 months after the 2022 signals and all "tender before" checks for 2022.

### Files

- Report: /bulk2/runs/prompthack-viran/work/w3-gates-wide/engrid/REPORT.md
- Pairs: /bulk2/runs/prompthack-viran/work/w3-gates-wide/engrid/pairs.csv (72 rows)
- Picture: /bulk2/runs/prompthack-viran/work/w3-gates-wide/img/engrid_dk_energinet_project_list_phase_vs_days_to_first_tender.png
- Downloads: engrid/dl/ (dk_lup, dk_ft, dk_it, no_digdir, us_tmf). Scripts: engrid/scripts/. Intermediate tables: engrid/out/ (lup_projects.json, lup_matches_strict.json, pair_map.json, pair_checked.json, oda_verify.json, itraad_master.json, itraad_cands.json, digdir_projects.json, tmf_cohort.json, tmf_sam_cands.json, grid_ted.json, ted_dnk.json, ted_nor.json).

---

## Detail: funder lists in other sectors and countries

Last updated: 2026-11-28 17:54 UTC. Pairs file: /bulk2/runs/prompthack-viran/work/w3-gates-wide/funders/pairs.csv (316 verified pairs: de-bund-klimaanpassung-2024 11, de-bund-sjk-2022 81, de-bund-sjk-2023 38, de-bund-sks-2026 14, de-bw-schulbau-2024 5, de-by-gigabit-register 158, de-by-krankenhausbau 9).

The idea: a ministry, a parliament committee or a cabinet publishes a dated list of named projects that get money. The recipient is a public body, so it must then tender the work. If the list comes first, a supplier who reads it knows the buyer, the object and the budget before any tender exists.

All tender counts come from the TED mirror (EU-wide notices, 2023-01-02 to 2026-11-27). "Tender" means the first competition notice of a procedure; prior information notices are not counted. Tenders below the EU thresholds are not on TED, so every hit rate here is a floor, not the true rate.

### Summary table

| Gate | Signals (n) | Followed by a named tender (hand-cleaned) | Median lead | Baseline | Tendered BEFORE the signal | Verdict |
|---|---|---|---|---|---|---|
| German federal SJK list, round 2022 | 148 projects | 81/148 (55%) in 1442 days | 473 days | no before-window in the mirror; see placebo below | not measurable (mirror starts 17 days after the list) | WORKS |
| German federal SJK list, round 2023 | 68 projects | 38/68 (56%) in 988 days; 21/68 in the first 437 days | 352.5 days | 4/68 in the 437 days before the list | 4/68 | WORKS |
| German federal SKS list, round 1 (2026) | 314 projects | 14/314 (4%) in 218 days | 98.0 days | 4/314 in the 218 days before the list | 4/314 in the window, 9/314 since 2023 | WEAK on TED (grants too small, cohort too young) |
| German federal climate adaptation list, round 2023 (public 2024-06-06) | 53 projects | 11/53 (21%) in 904 days; 4/53 in the first 521 days | 532 days | 2/53 in the 521 days before the list | 2/53 | WORKS, but slow and thin |
| Baden-Wuerttemberg school building list 2024 (ministry list) | 128 projects | 28/128 in 704 days (automatic rule, not hand-cleaned) | 150 days | 31/128 in the 704 days before | 31/128 | DEAD as a timing signal |
| Swedish Klimatklivet grants of SEK 1 million or more to public bodies, decided 2023 to 2025 | 21 rows | 3/21 (hand-read) | not measured (3 cases) | 2/21 before the decision | 2/21 | DEAD on TED |
| Bavarian hospital construction programme (cabinet list) | 33 projects (cohorts 2023 to 2025) | 10/33 inside the mirrored window, 13/33 to the end of the mirror | 184 days | 12/33 in the mirrored window before | 12/33 | DEAD as a timing signal |
| Bavarian broadband funding register, step "market consultation published" (signals 2023 to 2025) | 695 municipalities | 266/695 (38%) to the end of the mirror; signals of 2023: 250/619 (40%) | 612 days from the stated date, 556 days from the first archived copy | control group (municipalities in the register without a notice since 2023): 147/762 (19%) | 13/695 since 2023-01-02 | WORKS, slow |

### Gate 1: German federal list "Sanierung kommunaler Einrichtungen in den Bereichen Sport, Jugend und Kultur" (SJK) and its successor "Sanierung kommunaler Sportstaetten" (SKS)

What it is. The federal building ministry (BMWSB) pays municipalities to renovate or replace sports halls, swimming pools, youth centres and culture buildings. Municipalities apply; the ministry proposes; the budget committee of the Bundestag decides which projects get money.

Who says yes. The budget committee of the Bundestag (Haushaltsausschuss). The ministry publishes the full list the next day.

Where it is public. A PDF on bmwsb.bund.de with three columns: applicant (municipality), project (one line that names the facility), federal grant in euro. The date comes from the ministry press release that links the list.
- Round 2022: 148 projects, list public 2022-12-16. Live ministry URL is gone (404); Wayback copy: https://web.archive.org/web/20221219091553/https://www.bmwsb.bund.de/SharedDocs/downloads/Webs/BMWSB/DE/veroeffentlichungen/pm-kurzmeldung/projektliste-sjk-2022.pdf ; date: https://www.sport-jugend-kultur.de/aktuelles/news/148-kommunale-projekte-erhalten-unterstuetzung-bei-der-energetischen-sanierung
- Round 2023: 68 projects, list public 2024-03-14: https://www.bmwsb.bund.de/SharedDocs/downloads/DE/veroeffentlichungen/stadtentwicklung/projektliste-sjk-2023.pdf?__blob=publicationFile&v=1 ; date: https://www.bmwsb.bund.de/SharedDocs/pressemitteilungen/DE/2024/03/sjk.html
- SKS round 1: 314 projects, list public 2026-04-23: https://www.bmwsb.bund.de/SharedDocs/downloads/DE/veroeffentlichungen/pm-kurzmeldung/sks-liste.pdf?__blob=publicationFile&v=2 ; date: https://www.bmwsb.bund.de/SharedDocs/pressemitteilungen/DE/2026/04/sks.html
- SKS swimming pool round: 195 projects, press release 2026-09-24: https://www.bmwsb.bund.de/SharedDocs/pressemitteilungen/DE/2026/09/SKS_Schwimmbaeder.html . Only 64 days old: not measured.
- Round 2019/2020 (186 projects): before the TED mirror starts: not measured.

Why a tender must follow. Under German grant law the recipient may not start the project before the grant notice, and must follow public procurement law when spending the grant. The list is the selection; the formal grant notice comes months later; planning services are tendered first, building works after that.

The join. Cohort = every row of the list (whole list, no picking). A tender counts when (1) the buyer is in the same municipality (the town itself, its utility, its pool company, the county acting for it) and (2) the tender title or description names the same facility as the grant row (pool, hall, stadium, by name or by type plus place). "Raw" = the automatic rule. "Clean" = after I read every matched tender by hand and threw out wrong ones (other building in the same town, cleaning or operating contracts, a new building that is not the funded one).

### Numbers

Round 2023 (list public 2024-03-14, 68 projects, 988 days old):
- Followed by a tender that names the facility: clean 38/68 (56%); raw 42/68 (62%).
- Median lead from list to first tender: clean 352.5 days (middle half 202 to 557 days); raw 331.5 days. 38 of 38 leads are 30 days or more, 32 are 90 days or more.
- Baseline, mirrored window of 437 days: clean 21/68 projects have a named tender in the 437 days AFTER the list, 4/68 in the 437 days BEFORE it (4 of those also tender after). Raw: 24/68 after, 9/68 before.
- Lag share (the list came too late): 4/68 projects had already tendered the same facility before the list.
- By grant size (clean, to the end of the mirror): under EUR 1 million 2/9; EUR 1 to 2.5 million 12/25; EUR 2.5 million and more 24/34.
- What the first tender is (clean): ser 34, wor 4 (ser = services, mostly architect and engineer planning; wor = works; sup = supplies).

Round 2022 (list public 2022-12-16, 148 projects, 1442 days old):
- Followed by a tender that names the facility: clean 81/148 (55%); raw 96/148 (65%).
- Median lead: clean 473 days (middle half 213 to 720 days); raw 372.0 days. 81 of 81 leads are 30 days or more, 76 are 90 days or more.
- How fast (clean, share of all 148 projects with a first named tender): within 218 days 22; within 437 days 35; within 730 days 61; within 1,095 days 77; to the end of the mirror 81.
- Baseline: the mirror starts 17 days after this list, so there is no before-window for this round: not measured directly. Placebo from the next round: projects that were NOT yet approved (round 2023, in the 437 days before their own list) show 4/68 with a named tender; the 2022 round shows 35/148 in its first 437 days after approval.
- Tenders before the signal: not measurable (the mirror does not reach back).
- By grant size (clean): under EUR 1 million 1/14; EUR 1 to 2.5 million 25/54; EUR 2.5 million and more 55/80.
- First tender kind (clean): ser 65, sup 1, wor 15.

SKS round 1 (list public 2026-04-23, 314 projects, only 218 days old):
- Followed by a named tender: clean 14/314 (4%); raw 36/314 (11%). Median lead (clean) 98.0 days.
- Baseline, mirrored 218 days: clean 14/314 after against 4/314 before; raw 36/314 after against 20/314 before.
- Lag: 9/314 projects had tendered the same facility at some point before the list (since 2023), 4 of them inside the 218-day window.
- By grant size (clean): under EUR 1 million 5/232; EUR 1 to 2.5 million 7/57; EUR 2.5 million and more 2/25.
- Why so low: 232 of 314 grants are under EUR 1 million. Those jobs stay below the EU thresholds and are tendered on national portals, which the TED mirror does not hold. The direction is the same as in the SJK rounds, the size is not comparable yet. Re-measure in 2027.

Placebo across cohorts (same matcher, same hand rule). Share of projects with a named tender in a 437-day window: approved 2022 round, after: 35/148; approved 2023 round, after: 21/68; NOT yet approved (2023 round, before its list): 4/68; NOT yet approved (SKS 2026 round, the 437 days before its list): 7/314.

Private bodies. A few recipients are not municipalities (a church school authority, a swimming club, a non-profit operator). They show up on TED only because the grant forces them to tender. They are marked in the note column of pairs.csv.

### Three worked examples

- Bremerhaven — "Sanierung der Walter-Kolb-Sporthalle in Bremerhaven" (grant EUR 5,625,000). List public 2024-03-14: https://www.bmwsb.bund.de/SharedDocs/downloads/DE/veroeffentlichungen/stadtentwicklung/projektliste-sjk-2023.pdf?__blob=publicationFile&v=1 . Tender 457673-2024 on 2024-07-30 (+138 days), buyer Magistrat der Stadt Bremerhaven vertreten durch den Wirtschaftsbetrieb Seestadt Immobilien: "Sanierung der Walter-Kolb-Sporthalle in Bremerhaven - Planungsleistungen" https://ted.europa.eu/en/notice/-/detail/457673-2024
- Chemnitz — "Sanierung der Schwimmhalle Am Südring in Chemnitz" (grant EUR 5,767,500). List public 2024-03-14: https://www.bmwsb.bund.de/SharedDocs/downloads/DE/veroeffentlichungen/stadtentwicklung/projektliste-sjk-2023.pdf?__blob=publicationFile&v=1 . Tender 850919-2025 on 2025-12-22 (+648 days), buyer Stadt Chemnitz: "Schwimmhalle am Südring / Fachplanung Technische Ausrüstung HLS (Anlagengruppen 1 - 3), Leistungsphasen 2, 3 u" https://ted.europa.eu/en/notice/-/detail/850919-2025
- Emden — "Sanierung und Ersatzneubau der Nordseehalle in Emden" (grant EUR 6,000,000). List public 2024-03-14: https://www.bmwsb.bund.de/SharedDocs/downloads/DE/veroeffentlichungen/stadtentwicklung/projektliste-sjk-2023.pdf?__blob=publicationFile&v=1 . Tender 58547-2025 on 2025-01-28 (+320 days), buyer Gebäudemanagement Emden: "Projektsteuerungsleistungen für die Sanierung und den Ersatzneubau der Nordseehalle in Emden" https://ted.europa.eu/en/notice/-/detail/58547-2025
- Bad Breisig — "Sanierung des Hallenbades "Römer-Therme" in Bad Breisig" (grant EUR 5,674,229). List public 2022-12-16: https://web.archive.org/web/20221219091553/https://www.bmwsb.bund.de/SharedDocs/downloads/Webs/BMWSB/DE/veroeffentlichungen/pm-kurzmeldung/projektliste-sjk-2022.pdf . Tender 106419-2023 on 2023-02-20 (+66 days), buyer Eigenbetrieb Kurbetriebe der Stadt Bad Breisig: "Sanierung des Hallenbades "Römer-Therme" in Bad Breisig" https://ted.europa.eu/en/notice/-/detail/106419-2023
- Berlin — "Ersatzneubau eines Jugendzentrums im Mellowpark in Berlin-Oberschöneweide" (grant EUR 3,825,000). List public 2022-12-16: https://web.archive.org/web/20221219091553/https://www.bmwsb.bund.de/SharedDocs/downloads/Webs/BMWSB/DE/veroeffentlichungen/pm-kurzmeldung/projektliste-sjk-2022.pdf . Tender 72262-2025 on 2025-02-03 (+780 days), buyer Bezirksamt Treptow-Köpenick von Berlin: "Architektenleistungen für den Neubau der Jugendfreizeiteinrichtung Mellowpark, An der Wuhlheide 256, 12555 Ber" https://ted.europa.eu/en/notice/-/detail/72262-2025
- Dortmund — "Sanierung des Freibades Stockheide in Dortmund" (grant EUR 2,422,000). List public 2022-12-16: https://web.archive.org/web/20221219091553/https://www.bmwsb.bund.de/SharedDocs/downloads/Webs/BMWSB/DE/veroeffentlichungen/pm-kurzmeldung/projektliste-sjk-2022.pdf . Tender 250844-2024 on 2024-04-26 (+497 days), buyer Vergabe und Beschaffungszentrum Dortmund: "Projektsteuerungsleistungen Sanierung Freibad Stockheide" https://ted.europa.eu/en/notice/-/detail/250844-2024

### Rule for a supplier

When the Bundestag budget committee list comes out, take every row with a grant of EUR 1 million or more: in 36 of 59 (round 2023) and 80 of 134 (round 2022) such rows the named municipality tendered that facility on TED, planning first and works later, with a median wait of 12 to 16 months after the list; rows under EUR 1 million go to national portals instead.

### Gate 2: German federal climate adaptation list ("Anpassung urbaner und laendlicher Raeume an den Klimawandel")

What it is. The same ministry (BMWSB) pays municipalities to rebuild parks, squares, streams and green corridors so that they cope with heat and heavy rain. Grants of EUR 0.5 to 6 million.

Who says yes. The budget committee of the Bundestag picks the projects; the ministry publishes the list.

Where it is public. PDF with applicant, project title and federal grant: https://www.bmwsb.bund.de/SharedDocs/downloads/DE/veroeffentlichungen/pm-kurzmeldung/Urbane-Raeume-2023.pdf?__blob=publicationFile (fetched live, 200; 53 projects, EUR 104 million). The committee decided on 2024-06-05; the list PDF was last changed on 2024-06-05 and the trade press reported it on 2024-06-06 (https://www.architekturblatt.de/bund-foerdert-53-projekte-fuer-klimaanpassung-haushaltsausschuss-bewilligt-100-millionen-euro/), so S = 2024-06-06. An earlier round (64 projects, ministry press release of 2023-03-01, https://www.bmwsb.bund.de/SharedDocs/pressemitteilungen/DE/2023/03/Projekte-urbane-raeume.html) was not measured: the official list link is dead and the mirror gives only 59 days before it.

The join. Same rule as gate 1: buyer is the listed municipality (or its company) and the tender names the project (park, stream or square by name, or the project title itself). Project titles are slogans ("Schwammstadt", "Klimagipfel"), so the automatic rule is noisy; every match was read by hand.

Numbers (list public 2024-06-06, 53 projects, 904 days old):
- Followed by a tender that names the project: clean 11/53 (21%); raw 25/53 (47%) (the raw rule matches many unrelated tenders, so only the clean count means something here).
- Median lead: clean 532 days (middle half 419 to 700 days). 11 of 11 leads are 90 days or more.
- Baseline, mirrored 521 days: clean 4/53 after against 2/53 before (1 both). Raw 18/53 after against 18/53 before.
- Lag: 2/53 projects had tendered the same object before the list (planning for the garden show park in Hamm 321 days before; pond dredging in Langen 76 days before).
- By grant size (clean): under EUR 1 million 1/20; EUR 1 to 2.5 million 3/18; EUR 2.5 million and more 7/15.
- First tender kind (clean): ser 9, wor 2.

Reading. The direction is right (almost nothing before, tenders start about a year after the list and keep coming), but only one project in five is on TED after two and a half years, and seven of the eleven first tenders came later than the 521-day window. The numbers are small. Landscape planning contracts are often below the EU threshold.

### Three worked examples

- Bad Schussenried — "Klimaökologische Aufwertung der Schussen" (grant EUR 6,000,000). List public 2024-06-06: https://www.bmwsb.bund.de/SharedDocs/downloads/DE/veroeffentlichungen/pm-kurzmeldung/Urbane-Raeume-2023.pdf?__blob=publicationFile . Tender 496799-2025 on 2025-07-30 (+419 days), buyer Stadt Bad Schussenried: "„Klimaökologische Aufwertung der Schussen“ Stadt Bad Schussenried Vergabe von Planungsleistungen in 2 Einzello" https://ted.europa.eu/en/notice/-/detail/496799-2025
- Bielefeld — "Teiloffenlegung der Weser-Lutter" (grant EUR 4,911,750). List public 2024-06-06: https://www.bmwsb.bund.de/SharedDocs/downloads/DE/veroeffentlichungen/pm-kurzmeldung/Urbane-Raeume-2023.pdf?__blob=publicationFile . Tender 589881-2025 on 2025-09-10 (+461 days), buyer Stadt Bielefeld - Amt für Zentrale Leistungen: "Teiloffenlegung der Weser-Lutter 3. BA - Objektplanungen Freianlagen und Ingenieurbauwerke" https://ted.europa.eu/en/notice/-/detail/589881-2025
- Wuppertal — "Wuppertaler Klimagipfel – es geht steil bergauf" (grant EUR 2,737,500). List public 2024-06-06: https://www.bmwsb.bund.de/SharedDocs/downloads/DE/veroeffentlichungen/pm-kurzmeldung/Urbane-Raeume-2023.pdf?__blob=publicationFile . Tender 499006-2026 on 2026-07-20 (+774 days), buyer Stadt Wuppertal: "Freiraumplanerische Planungsleistung Wuppertaler Klimagipfel" https://ted.europa.eu/en/notice/-/detail/499006-2026

### Rule for a supplier

Landscape architects and civil engineers: take the rows of EUR 2.5 million and more; about half of them tender planning on TED, typically 14 to 24 months after the list.

### Gate 3: Baden-Wuerttemberg school building grants (Schulbaufoerderung): DEAD as a timing signal

What it is. Once a year the state ministry of education publishes every school building project that gets a state grant (new build and extension, renovation, all-day rooms): school authority (town or county), school and measure, grant in euro. The grant is 33 percent of the eligible building cost.

Who says yes. The state ministry of education (Kultusministerium) of Baden-Wuerttemberg.

Where it is public. Ministry press release with three tables. List of 2024-12-06 (128 projects, EUR 142.6 million): https://km.baden-wuerttemberg.de/de/service/pressemitteilung/pid/142-millionen-euro-fuer-bau-und-sanierung-von-schulen (fetched live, 200, date on the page). List of 2025-12-10 (199 projects, EUR 467.8 million): https://km.baden-wuerttemberg.de/de/service/pressemitteilung/pid/468-millionen-euro-fuer-bau-und-sanierung-von-schulen-1 (200, date on the page).

The join. Buyer is the listed school authority and a building-related tender (works, or planning and building words in the title) names the school. Automatic rule only; I read about 30 matched projects, enough to see that most matches are the right schools, but the counts below are NOT hand-cleaned.

Numbers, list of 2024-12-06 (128 projects, 102 with a usable school name, window 704 days each way):
- School named in a building tender AFTER the list: 28/128. BEFORE the list: 31/128. Both: 19.
- Works tenders only: 21/128 after, 21/128 before.
- Looser rule (any building tender for a school in that town): 41/128 after, 45/128 before (29 both).
- Median lead of the "after" cases: 150 days.
- Second cohort, list of 2025-12-10 (199 projects, window 352 days): school named in a building tender AFTER the list: 42/199; BEFORE: 45/199 (33 both). Any building tender for a school of that town: 53 after, 53 before.

Why it fails. The state pays its share when the school is already being built. Typical row: the new primary school in Tamm was tendering trades 255 days before the list and still 242 days after it. The list is a list of running building sites, good for selling furniture and equipment, useless for the building contract.

Still, a few rows are early. Five hand-checked pairs where nothing was tendered before the list are in pairs.csv (for example the primary school extension in Beuren: list 2024-12-06, architect tender 627144-2026 at +644 days).

### Gate 4: Bavarian hospital construction programme (Krankenhausbauprogramm): DEAD as a timing signal

What it is. Once a year, in July, the Bavarian cabinet (Ministerrat) admits new hospital building projects to the yearly hospital construction programme and publishes a press release that lists every hospital, the project and the cost.

Who says yes. The Bavarian cabinet, on a proposal by the health and finance ministries.

Where it is public. Press releases on bayern.de and stmgp.bayern.de, dated, with the full list in the text. Cohorts read: 2022-07-12 (17 projects), 2023-07-04 (13), 2024-07-16 (11), 2025-07-08 (9), 2026-07-21 (13). URLs are in pairs.csv.

The join. Tender buyer is the listed hospital or its owner, and the tender title, lots or description name the listed project (for example "Bauabschnitt 5", "Funktionsbau", "Eltern-Kind-Zentrum"). The project patterns were written by hand per project; the matched tenders were not all read one by one, so these counts are "automatic plus hand rule", not fully hand-cleaned.

Numbers (cohorts 2023, 2024, 2025 together, 33 projects, each with its own mirrored window):
- Building tender that names the project AFTER the cabinet list, inside the window: 10/33. BEFORE the list, same window: 12/33 (6 projects both).
- Works tenders only: 7/33 after, 7/33 before.
- Any works tender by the same hospital: 18/33 after, 22/33 before.
- To the end of the mirror: 13/33 followed, median lead 184 days.
- Per cohort (after against before): 2023: 3 against 4 of 13 (window 183 days); 2024: 3 against 4 of 11 (561 days); 2025: 4 against 4 of 9 (507 days). 2026: 2 against 1 of 13 (129 days, too young). 2022: 9/17 followed to the end of the mirror, median 605 days, no before-window.

Why it fails. A project is admitted to the yearly programme when it is ready to build and the state has checked the plans. Planning and often the first works were tendered before that. The cabinet list confirms money for a project that suppliers could already see in tenders. It still names the hospital, the project and the cost, so it is a good account list, not an early warning.

Three examples where a tender naming the project did come after the list (all in pairs.csv): children's hospital in Passau, list 2023-07-04, works tender 486023-2024 at +406 days (but a planning tender for the same project came 132 days before the list); district hospital Freyung, list 2024-07-16, tender 30027-2025 at +184 days; orthopaedic clinic Wuerzburg, list 2023-07-04, tender 39967-2024 at +199 days.

Rule for a supplier: do not wait for the Bavarian cabinet list; by then the planners are hired. Use it only to confirm budget and to sell equipment for the fit-out phase.

### Gate 5: Swedish climate investment grants (Klimatklivet): DEAD on TED

What it is. The Swedish Environmental Protection Agency (Naturvardsverket) grants money for local climate investments: charging points, boiler conversions, biogas plants, waste sorting plants, gas destruction units.

Who says yes. Naturvardsverket, case by case, with a decision date per application.

Where it is public. One Excel file with every approved application since 2015 (33,311 rows to 30 June 2026): https://www.naturvardsverket.se/globalassets/amnen/klimatomstallning/klimatklivet/dokument/beviljade-ansokningar-till-klimatklivet-260701.xlsx (fetched live, 200). Fields: case number, organisation, title of the measure, category, county, municipality, grant in SEK, decision date, status. The page that links it was last reviewed on 6 July 2026.

How the signal date is known, and the problem with it. The file gives the decision date, not a publication date. The file is replaced only about twice a year: a Wayback capture of the results page from 16 June 2024 still linked the version "to 2 January 2024". So a decision becomes public in bulk up to six months or more after it is taken. The exact first-public date per row could not be established (Wayback index was down): not measured. The numbers below therefore use the DECISION date, which is the best case for this gate.

The join. Recipient name equals the name of a Swedish buyer on TED (after removing "AB" and punctuation); tender by that buyer whose title, lots or description contain the category key word (for example "ladd" for charging) or a distinctive word of the grant title. Every match for the larger grants was read by hand.

Numbers:
- Rows decided since 2023-01-01 (without information campaigns): 16,045. Rows whose recipient is a TED buyer: 701 (244 organisations).
- 672 of those 701 rows are charging-point grants. Rows with a grant of SEK 1 million or more: 51, of which 21 were decided before 2026. Rows of SEK 5 million or more: 9.
- Municipalities and regions themselves (name contains "kommun", "stad" or "Region"): 278 rows since 2023, median grant SEK 105,000, 11 rows of SEK 1 million or more, none of SEK 5 million or more.
- The 21 rows of SEK 1 million or more decided 2023 to 2025, each with its own mirrored window around the decision date: raw rule 10 rows with a matching tender after, 12 before. After reading by hand: 3 measures with a tender that really is the funded object after the decision (waste sorting plant of the Umea energy company: tender 274048-2026 at +495 days; nitrous oxide destruction units of Region Halland, two grant rows, one tender 777466-2024 at +41 days; charging stations framework of the state airport company: tender 342168-2025 at +46 days) against 2 where the object was tendered before the decision (boiler plant Tjurko in Karlskrona: tenders 687855-2023 and 163446-2024, 290 and 163 days before; charging infrastructure of the Vasteras housing company: 563156-2023, 421 days before).
- Median lead: not measured (3 cases).

Why it fails. Almost all grants to public bodies are small charging-point grants far below the EU thresholds, the large grants go to private companies that do not tender publicly, the object is sometimes tendered before the decision, and the public list comes out months after the decisions. No pairs written for this gate, because the first-public date of the rows could not be proven to be earlier than the tenders.


### Gate 6: Bavarian broadband funding register (step "market consultation published"): WORKS, slow

What it is. Not a grant list but the funder's step register. A municipality that wants subsidy for a gigabit network must first publish a market consultation (it asks network operators whether they will build without subsidy). Only if nobody will, the municipality may tender the subsidised roll-out to a network operator. The Bavarian broadband centre (state agency) shows every municipality and the date of each step in one public table.

Who says yes. The funder's rules: no subsidised operator tender without a published and closed market consultation. The grant decision itself is useless as a signal here: in the register it comes after the tender in 658 of 658 procedures that show both dates (median 340 days after the selection notice).

Where it is public. https://www.schnelles-internet.bayern.de/ext_data/BBZ_Veroff_Links_GigabitTable.html (fetched live, 200). One row per municipality (1457 rows), columns: district, municipality, start of stock-taking, market consultation notice, market consultation result, selection procedure notice, selection result, grant decision, cooperation contract. Each cell holds one date per procedure of that municipality.

How the signal date is known. The register states the date of the consultation notice. To prove when the row was public, 13 archived copies of the register (Internet Archive, January 2023 to January 2026) were downloaded: every one of the 761 consultation dates from 2023 on is found in an archived copy, never before its stated date, in the median 66 days after it (longest 261 days; this is the gap between copies, not a publication delay). Leads below are given from the stated date and, more strictly, from the first archived copy that shows the row. The pairs use the strict date.

The join. Tender on TED by a buyer whose name is the municipality name (after removing "Gemeinde", "Markt", "Stadt" and normalising "a.d.", "i." and the like), whose title or description contains a broadband operator word (gigabit, Breitband, Wirtschaftlichkeitsluecke, Netzbetreiber, NGA-Netz, Glasfasernetz, Betreibermodell). Buyers that are districts or special-purpose associations are left out. First such tender after the signal counts. The TED mirror has no region code, so a place of the same name in another state could match: 169 of the 266 first tenders carry a Bavarian municipality code or postcode in the buyer id field, 68 carry a placeholder id of the procurement adviser, the rest another form. Pairs were written only for tenders with the Bavarian code and a municipality name that exists once in the register.

Numbers (cohort = every municipality whose first consultation notice since 2023-01-02 is dated up to 2025-11-27; mirror ends 2026-11-27):
- Signals: 695 municipalities (619 in 2023, 56 in 2024, 20 in 2025).
- Followed by an operator tender on TED after the stated date: raw rule 267 of 695 (38%); after reading every distinct tender title by hand (one planning-services tender rejected) 266 of 695 (38%). Signals of 2023 only (at least 1,061 days old): 250 of 619 (40%); within 365 days 44, within 730 days 145, within 1,050 days 209.
- Median lead from the stated date: 612 days (middle half 407 to 910); 264 of 266 leads are 90 days or longer. From the first archived copy: median 556 days (middle half 332 to 870).
- Control group: the 762 municipalities in the same register with no consultation notice since 2023-01-02 (all had theirs earlier; 363 already hold a grant decision). Counted from the median signal date of the 2023 cohort (2023-06-16): 147 of 762 (19%) with an operator tender, within 730 days 80 of 762. So a fresh consultation notice about doubles the chance of a tender (40% against 19%); it does not make it certain. The control tenders were not read by hand.
- Mirrored window before and after: not informative for 2023 signals, because the mirror starts on 2023-01-02 and the window is then only a few months while the tender comes after one to three years (2023 signals: 3 after, 5 before inside those short windows). Signals of 2024 (windows of one to two years): 10 of 56 with a tender after, 2 of 56 before.
- Tenders before the signal (operator tender by the same municipality between 2023-01-02 and the stated date): 13 of 695.
- Which programme the tender belongs to: 228 of the 266 first tenders name the federal gigabit programme 2.0 in title or description. The register's own later steps cover only part of them: it shows a selection notice after the consultation for 112 of 764 procedures (median 139 days later). So TED, not the register, is the place to see the tender.
- All tenders are service concessions or service contracts for building and running the network (sector IT/telecom). All buyers are municipalities; no private bodies.
- Pairs written: 158 (one per municipality: first operator tender after the archived copy; 3 municipalities left out because they already had an operator tender on TED before that copy; median lead from the archived copy 517 days, shortest 32 days).

Three worked examples (both ends fetched):
- Markt Titting: the register states a consultation notice dated 2023-05-23; the archived register copy of 2023-06-04 shows it ( http://web.archive.org/web/20230604113838/https://www.schnelles-internet.bayern.de/ext_data/BBZ_Veroff_Links_GigabitTable.html ). Tender 283349-2024 "Vergabe einer Dienstleistungskonzession für den öffentlich geförderten Aufbau und Betrieb eines Gigabitnetzes" published 2024-05-14 ( https://ted.europa.eu/en/notice/-/detail/283349-2024 ), 345 days after the archived copy.
- Gemeinde Deining: the register states a consultation notice dated 2023-05-10; the archived register copy of 2023-06-04 shows it ( http://web.archive.org/web/20230604113838/https://www.schnelles-internet.bayern.de/ext_data/BBZ_Veroff_Links_GigabitTable.html ). Tender 518334-2024 "Vergabe einer Dienstleistungskonzession für den öffentlich geförderten Aufbau und Betrieb eines Gigabitnetzes" published 2024-08-29 ( https://ted.europa.eu/en/notice/-/detail/518334-2024 ), 452 days after the archived copy.
- Stadt Münchberg: the register states a consultation notice dated 2024-07-11; the archived register copy of 2024-07-22 shows it ( http://web.archive.org/web/20240722053337/https://www.schnelles-internet.bayern.de/ext_data/BBZ_Veroff_Links_GigabitTable.html ). Tender 586454-2026 "Stadt Münchberg - Vergabe Breitband" published 2026-08-25 ( https://ted.europa.eu/en/notice/-/detail/586454-2026 ), 764 days after the archived copy.

What failed. The grant decision step as a signal (comes after the tender, see above). The register's own "selection notice" column as outcome (covers the Bavarian programme only). A clean never-signalled control group does not exist: every municipality in the register has had a consultation at some time.

Rule for a network operator or planner: watch the register for a new consultation date; four in ten of these municipalities publish the operator tender on TED within about three years, most often between one and two and a half years later.

### What separates the lists that work from the lists that do not

- Works: lists where projects are picked at the idea stage in a competition and the recipient may not start before the grant notice (federal SJK, SKS, climate adaptation). Before the list there is almost nothing on TED; after it the planning tender comes first, the works later.
- Dead: lists that admit projects that are ready to build or already running (Bavarian hospital programme, Baden-Wuerttemberg school grants). As many tenders before as after.
- Dead on TED: programmes with many small grants (Klimatklivet charging points; SKS grants under EUR 1 million).
- A different kind that works: a funder's step register, where the funder forces a public step before the tender (Bavarian broadband register: market consultation first, operator tender one to three years later). In that scheme the grant decision comes after the tender, so the grant list is useless and the earlier step is the signal.

### Pictures

- /bulk2/runs/prompthack-viran/work/w3-gates-wide/funders/../img/funder-lists-before-vs-after-the-list.png : per gate, share of listed projects with a named tender in the same-length window before and after the list.
- /bulk2/runs/prompthack-viran/work/w3-gates-wide/funders/../img/de-bavaria-gigabit-register-tender-after-consultation-notice.png : Bavarian broadband register, cumulative share of municipalities with an operator tender on TED after the consultation notice, against the control group.
- /bulk2/runs/prompthack-viran/work/w3-gates-wide/funders/../img/de-sjk-2023-budget-committee-project-list-page1-1.png : first page of the SJK 2023 list (what the signal looks like).


### What failed or was not measured

- Bavarian hospital construction programme: DEAD as a timing signal (as many named tenders before the list as after).
- Baden-Wuerttemberg school building grants: DEAD as a timing signal (2024 list: 28 after against 31 before of 128; 2025 list: 42 after against 45 before of 199).
- Federal climate adaptation round of March 2023 (64 projects): not measured (official list link dead, no before-window).
- SKS 2026 round on TED: weak. Only 14 of 314 projects are visible on TED after 218 days, because three quarters of the grants are under EUR 1 million. Not dead, but TED is the wrong place to measure it; national portals would be needed.
- SJK round 2019/2020 and the first SJK round of 2021: before the TED mirror: not measured.
- SKS swimming pool round (2026-09-24): too young: not measured.
- Swedish Klimatklivet: DEAD on TED (see gate 5).
- Bavarian broadband register, step "grant decision": DEAD as a signal (the grant decision comes after the operator tender in every procedure that shows both dates, see gate 6).
- German federal broadband (gigabit) funding decisions as a list of the federal funder: not measured (the Bavarian state register in Gate 6 was measured instead; other states' registers not measured). "Nationale Projekte des Staedtebaus" (only one round of 17 projects inside the mirror), Swedish Trafikverket city environment agreements, Denmark, the Netherlands, Norway, Estonia, United States: not measured in this lane (time).

### Method notes

- Mirrored window: for a list published on day S, W = the smaller of (days from S to the end of the mirror) and (days from the start of the mirror to S). "After" = projects with a named tender in (S, S+W]; "before" = projects with a named tender in [S-W, S].
- One tender = the first competition notice of a procedure. Lead = publication date of that notice minus S.
- Hit rates are floors: only tenders on TED are seen.
- Scripts: /bulk2/runs/prompthack-viran/work/w3-gates-wide/funders/scripts (parse_lists.py, match.py, verdict.py, bykh_match.py, bybb.py, bb_ted.py, bybb_wb.py, bybb_final.py, bybb_report.py, build_outputs.py). Hand verdicts: /bulk2/runs/prompthack-viran/work/w3-gates-wide/funders/data/*_keep.json and *_reject.json. Candidates: /bulk2/runs/prompthack-viran/work/w3-gates-wide/funders/data/*_cands.json.

---

## Detail: United States, Veterans Affairs budget-year project list

Written 28 Nov 2026 by the lane lead. Everything was fetched and counted today.

### What the gate is
- Who says yes: the department's own investment board. Every year each veterans hospital, cemetery and office proposes building projects; a central board scores them and only the top-ranked ones go on the "budget-year list" that is sent to Congress with the budget. Everything else stays on a "future-year list" in the same volume. A project on the budget-year list may be designed and then tendered; one on the future-year list may not.
- Where public: Volume 4 of the department's yearly budget submission, a PDF. Budget-year lists: Table 5-1 (construction, with the money requested that year) and Table 5-4 (large maintenance and renovation projects, called NRM). Future-year list: Table 3-2. Each row has the city, the state, a short project name and the cost.
  - 2023 budget: https://web.archive.org/web/20220708062327/https://www.va.gov/budget/docs/summary/fy2023-va-budget-volume-iv-construction-long-range-capital-plan-and-appendix.pdf
  - 2024 budget: http://web.archive.org/web/20230406032246/https://www.va.gov/budget/docs/summary/fy2024-va-budget-volume-iv-construction-long-range-capital-plan-and-appendix.pdf (the same file is live on va.gov)
- Signal date: the Internet Archive capture of the file that was read: 8 July 2022 for the 2023 budget (the file was first captured on 30 March 2022 and re-issued on 20 April 2022; the later date is used) and 6 April 2023 for the 2024 budget (first capture; the PDF itself is dated 15 March 2023). Both dates are later than the real publication, so the leads are slightly understated.
- Tender side: 25,498 construction notices of the department in the SAM.gov public extracts. "Tender" = Presolicitation, Solicitation or Combined Synopsis/Solicitation; Sources Sought does not count. Notices from 2022 are thin in the extract, so tenders before 2023 are missed.
- Join rule: same city, every significant word of the listed project name appears in the notice title or the first 3,000 characters of its text, at least two of them in the title, and every building number in the title. The department does not print the project number in the list, so the join is by name; this is a floor.

### Numbers
| Group | Listed | Tender found so far (by rule) | Kept after reading | Within 24 months |
|---|---|---|---|---|
| 2024 budget-year list: construction with money requested | 76 | 10 | 8 | 4 |
| 2024 budget-year list: large maintenance projects | 212 | 22 | 16 | 6 |
| 2023 budget-year list: construction with money requested | 80 | 6 | 6 | 2 |
| 2023 budget-year list: large maintenance projects | 118 | 8 | 8 | 2 |
| **Both budget-year lists** | **486** | **46 (9.5%)** | **38 (7.8%)** | **14 (2.9%)** |
| Control: future-year lists, same kinds of project, same rule (not read) | 2,553 | 82 (3.2%) | not read | 31 (1.2%) |
| On the construction list but no money requested that year | 111 | 2 | 1 | 1 |

- How often right: 46 of 486 budget-year projects (9.5%) have a tender under the same name so far, against 82 of 2,553 (3.2%) of the projects that were only on the future-year list. Within the construction list, rows with money requested are followed 16 of 156 times, rows without money 2 of 111 times: the money line is the yes.
- How early: very. The median lead of the 39 pairs is 1,034 days (almost three years); 33 of 39 are a year or more ahead. The list is followed by design first; the construction tender comes two to three years later.
- Tender before the list: 1 of 288 in the 2024 cohort (2022 data are too thin to count this for the 2023 cohort).
- Check of the join: in 11 of the 16 maintenance pairs of the 2024 list the tender title carries a project number with "-24-" in it (for example 589A4-24-101), and in 4 of the 8 of the 2023 list "-23-": the hospital numbered the project in the budget year in which the list approved it.
- 39 pairs in the pairs file; 31 of the 39 tender ends were fetched live from the SAM.gov interface today and show the same title, the other 8 come from the public extract.

### Examples
- Columbia, Missouri: "Correct Reusable Medical Equipment Storage", rank 13 on the 2024 maintenance list (public by 2023-04-06) → presolicitation "Correct Reusable Medical Equipment Storage PN: 589A4-24-101" on 2025-06-20, https://sam.gov/opp/827d18b498b14982afee3cbb3b54454f/view, 806 days.
- Cleveland, Ohio: "Renovate 3rd Floor Amb Care for Specialty Care Clinic" on the 2023 maintenance list (public by 2022-07-08) → solicitation "RENOVATE 3RD FLOOR AMB CARE FOR SPECIALTY CARE CLINIC - 541-23-101" on 2024-12-30, https://sam.gov/opp/d9696deba5d04bc5ab97301f7a08b8b7/view, 906 days.
- Fort Gibson National Cemetery, Oklahoma: "Gravesite Expansion" on the 2024 construction list with USD 1.96 million requested → presolicitation "Ft Gibson National Cemetery Gravesite Expansion 844CM2025" on 2023-07-26, https://sam.gov/opp/e541776c90714af5b0fa2cf67e3fdd0c/view, 111 days.

### What a supplier can do with it
- A hospital builder or a supplier of air handling units, elevators, chillers or sterile-processing equipment gets a named site, a scope and a cost about three years before the construction tender. One in ten is found under the same name; the true share is higher because many projects are tendered under a changed title or inside a regional framework contract.

### What failed and limits
- Low share by name: 7.8% after reading. 8 of 46 automatic matches were wrong or doubtful (same site, similar words, other building) and are left out of the pairs.
- The control group was not read by hand, so compare 9.5% with 3.2% (rule against rule), not 7.8% with 3.2%.
- The 2025 and 2026 budget volumes were not measured: their files could not be found at a stable address today.
- Major projects (new hospitals) are bought through the Army Corps of Engineers and do not appear under the department's own notices: 0 of 69 and 2 of 80 in the control lists.

### Files
- usva/dl/fy23.pdf, fy24.pdf and .txt; usva/fy23_lists.json, fy24_lists.json (parsed lists); usva/scripts/parse_va.py, measure_va.py, build_va.py; usva/fy23_results.json, fy24_results.json, stats.json; usva/pairs.csv (39 rows). Picture of the list page: img/us-va-fy2024-budget-year-maintenance-list-page-235.png.

---

## Detail: the regulator's plan approval outside Finland

Last updated 2026-11-28 18:25 UTC. Scope: a regulator, agency or board publishes a dated decision that a named project of a public buyer may be built, and the buyer then has to tender the works. Finland is covered by the lane fiperm and is not repeated here.

How to read the numbers. A "signal" is one published decision or notice. "Followed" means a works tender (call for competition in TED, first notice of the procedure) of the same buyer for the same project appeared after the signal inside the window; for the power grid gate (DE-3, DE-4) it means any tender of the grid operator that names the plan section, works or services, and the note column of pairs.csv says which. "Tender before" means that tender was already out before the signal, so the signal was late. The cohort is every signal on the list that is old enough for the full window; signals before 2023-01-02 are not in the cohort because the TED mirror starts there (it ends 2026-11-27). "Raw" is the automatic rule; "hand-cleaned" is after reading every automatic match and keeping only the ones that are the same project. Nothing here is estimated: where something was not measured it says so.

### Summary

| Gate | Signals in cohort | Followed by a works tender (hand-cleaned) | Median lead | Tender already out before the signal | Baseline | Verdict | Pairs in pairs.csv |
|---|---|---|---|---|---|---|---|
| DE-1 Germany, railway authority (EBA) plan approval decision -> DB works tender | 916 (12 months), 591 (24 months) | 12 m: 34 of 916 (3.7%); 24 m: 25 of 591 (4.2%) | 12 m: 171.5 days; 24 m: 210 days | 12 m: 46 of 916; 24 m: 37 of 591 | automatic rule 12 m: real 64 of 916 (7.0%) vs other-project-same-date 282 of 4580 (6.2%) | WEAK: not a leading signal, the tender is out before the decision at least as often as after | 48 |
| DE-2 Germany, EBA public display notice (the step before the decision) -> DB works tender | 133 (12 m), 104 (24 m) | 12 m: 5 of 133 (3.8%); 24 m: 11 of 104 (10.6%) | 12 m: 81 days; 24 m: 485 days | 12 m: 1 of 133; 24 m: 1 of 104 | automatic rule 24 m: real 14 of 104 (13.5%) vs other-project-same-date 76 of 520 (14.6%) | EARLY but thin: almost never late, hit rate not above baseline, list thins out after 2024 | 13 |
| NL-1 Netherlands, water board DRAFT project plan on public display -> the board's works tender | 116 (12 m), 103 (24 m) | 12 m: 11 of 116 (9.5%); 24 m: 11 of 103 (10.7%) | 12 m: 122 days; 24 m: 167 days | 12 m: 2 of 116; 24 m: 0 of 103 | automatic rule 12 m: real 12 of 116 (10.3%) vs other plan of the same board, same date 26 of 580 (4.5%) | WORKS for regional water works: best gate of the lane; fails for the big dike programmes | 19 |
| NL-2 Netherlands, water board ADOPTED project plan -> works tender | 314 (12 m), 297 (24 m) | 12 m: 7 of 314 (2.2%); 24 m: 7 of 297 (2.4%) | 12 m: 97 days; 24 m: 329 days | 12 m: 7 of 314; 24 m: 5 of 297 | automatic rule 24 m: real 19 of 297 (6.4%) vs other plan of the same board, same date 83 of 1485 (5.6%) | LATE: as many tenders before as after | 10 |
| DE-3 Germany, grid regulator (Bundesnetzagentur): plan documents of a power-line section go on PUBLIC DISPLAY -> section-named tender of the grid operator (TenneT, 50Hertz, TransnetBW) | 29 (12 m), 26 (24 m) | 12 m: 13 of 29 (44.8%); 24 m: 14 of 26 (53.8%) | 12 m: 127 days; 24 m: 141 days | 12 m: 8 of 29; 24 m: 8 of 26 | same section and date, tender list of every other section of the same operator: 75 of 484 (15.5%) | WORKS for TenneT and 50Hertz: highest hit rate of the lane, three times the baseline; the tenders are mostly site services (supervision, surveying), line works only at 50Hertz; nothing joinable at TransnetBW and Amprion | 11 |
| DE-4 Germany, grid regulator: PLAN APPROVAL DECISION for the section -> section-named tender | 34 (12 m), 16 (24 m) | 12 m: 2 of 34 (5.9%); 24 m: 2 of 16 (12.5%) | 12 m: 70.5 days; 24 m: 623.5 days | 12 m: 16 of 34; 24 m: 4 of 16 | same baseline: 68 of 569 (12.0%) | DEAD as a leading signal: the tender is out before the decision eight times as often as after | 2 |
| NL-3 Netherlands, state route decision (tracebesluit) published in the Staatscourant -> works tender of Rijkswaterstaat or ProRail (hand count, small) | 6 (12 m) | 12 m: 1 of 6 | 39 days (one case) | 1 of 6 | not measured (hand join only) | TOO FEW: about two route decisions a year; useful as a watch list, not as a rate | 3 |
| DE-5 Germany, federal motorway office (FBA) plan approvals and screening findings -> Autobahn GmbH or DEGES tender (hand count, small) | 34 procedures on the list, 4 plan approval decisions | works tender: 0 of 4 decisions; design services tender: 1 of 4; plus 2 screening findings followed by the works tender | 286 days (decision, one case); 266 and 339 days (screening, two cases) | 1 seen (A 43) | not measured | TOO SMALL AND YOUNG: the office took over in 2021, the list is 34 procedures | 3 |

Pairs written: 110 in total (de-eba-plan-approval 48, de-eba-public-display 13, nl-waterboard-adopted-plan 10, nl-waterboard-draft-plan 19, de-grid-public-display 11, de-grid-plan-approval 2, de-fba-motorway-screening 2, de-fba-motorway-plan-approval 1, nl-state-route-decision 3, nl-state-draft-project-decision 1). Every pair has the tender end checked in the TED mirror (kind = competition; works contracts, except the grid pairs and one motorway pair where the note column states services or works) and the signal end fetched (status per row in pairs.csv).

The one finding that matters most: **in all three chains measured in depth (German rail, Dutch water boards, German power grid) the final approval is the wrong step to watch. The step that leads the tender is the earlier one, when the draft goes on public display.** In Germany the railway authority's decision comes when DB has often already tendered (hand-cleaned, 12-month both-sides cohort: 24 followed, 41 tender-before, of 629). In the Netherlands the adopted water plan shows the same (5 followed, 5 before, of 72), while the draft plan leads (5 followed, 2 before, of 20). For German power lines the same holds on a complete official list of line sections: the public display step has 4 followed and 1 tender-before of 13, the plan approval decision 2 followed and 13 tender-before of 25 (both-sides 12-month cohorts, section-named tenders).

### Best pairs

- Ontwerp van het projectplan Nieuwbouw Gemaal P. van der Sterr Waardpolder ter inzage. Signal 2023-03-07: https://zoek.officielebekendmakingen.nl/wsb-2023-2642.html . Tender 563502-2024, 2024-09-19 (Hoogheemraadschap Hollands Noorderkwartier): https://ted.europa.eu/en/notice/-/detail/563502-2024 . Lead 562 days. Draft plan for a new pumping station, tender for the same station 18 months later.
- Ontwerp-projectplan Waterwet ‘herinrichting Berkel tussen Almen en Lochem’. Signal 2023-10-04: https://zoek.officielebekendmakingen.nl/wsb-2023-12081.html . Tender 27188-2025, 2025-01-15 (Waterschap Rijn en IJssel): https://ted.europa.eu/en/notice/-/detail/27188-2025 . Lead 469 days. Draft plan for re-profiling a river reach; the works tender names the same reach.
- Aenderung EUe ueber B215 in Verden. Signal 2023-01-17: https://web.archive.org/web/20230312140922/https://www.eba.bund.de/SharedDocs/Downloads/DE/PF/Anhoerung/Niedersachsen/2023/Aenderung_EUe_ueber_B215_in_Verden/0117_BMAuslegung_Aenderung_EUe_ueber_B215_in_Verden.pdf%3Bjsessionid%3D8D34F9563107BB6F422C69FE118BBB48.live21304?__blob=publicationFile&v=1 . Tender 288553-2024, 2024-05-16 (DB InfraGO AG – Geschäftsbereich Fahrweg (Bukr 16)): https://ted.europa.eu/en/notice/-/detail/288553-2024 . Lead 485 days. Display notice for a railway bridge renewal; DB tendered the bridge 16 months later.
- Schraplau/Obhausen - Wolkramshausen - Vieselbach, section Nord. Signal 2024-11-13: https://www.netzausbau.de/Vorhaben/ansicht/abschnitt.html?nummer=44&gruppe=bbplg&status=pfv&abschnitt=Abschnitt+Nord . Tender 95177-2025, 2025-02-12 (50Hertz Transmission GmbH): https://ted.europa.eu/en/notice/-/detail/95177-2025 . Lead 91 days. Power line: plan documents on display in November 2024, the line construction (three construction lots, about 71 km, plus two dismantling lots) was tendered three months later, five months before the plan approval decision of 2025-07-17.

### Method, the same for every gate

- Tender side: the TED mirror at /bulk2/runs/prompthack-viran/ted/notices (2023-01-02 to 2026-11-27), queried once per country into a small local file (data/ted_DEU.parquet and so on). A tender is the first competition notice of a procedure, works contracts only. Planning notices and market consultations are not counted.
- Join: automatic first (shared rare place or object words between the signal title and the tender title plus lot titles, same buyer group), then every automatic match was read by hand and kept only when it is clearly the same project. The keep lists are in scripts/de_final.py, scripts/de_anh_pairs.py and data/nl_keep.json.
- Hit rate: followed / all signals in the cohort. The cohort is the whole list in the period, not a sample.
- Lag: for every signal the nearest matching tender BEFORE the signal was looked for with the same rule and read by hand in the same way. The fair comparison of after against before uses the "both-sides" cohort, signals that have the full window of TED data on both sides.
- Baseline (placebo): the signal keeps its date but gets the title of another project (another federal state in Germany, another plan of the same board in the Netherlands), five draws per signal, same automatic rule. If the real rate is not above this, the date of the signal says nothing about when the tender comes. The baseline exists for the automatic rule only; hand-reading a placebo was not done.
- Limits that apply everywhere: TED only shows tenders above the EU threshold (works about 5.4 to 5.5 million euro, lower for utilities under their own rules). Smaller works go to national portals that are not in the mirror, so the true follow rate is higher than the TED rate; how much higher was not measured.

### Gate DE-1. Germany: railway plan approval decision (Planfeststellungsbeschluss, Plangenehmigung) of the Eisenbahn-Bundesamt

**What it is.** Any change to federal railway infrastructure (new halt, bridge renewal, level-crossing removal, electrification, interlocking) needs plan approval by the Eisenbahn-Bundesamt (EBA), the federal railway authority. The applicant is nearly always a DB company (DB InfraGO, before 2024 DB Netz and DB Station&Service), a public buyer that tenders works in TED. The chain is: application -> public display of the plans (Auslegung, only for the full procedure) -> decision.

**Where it is public.** https://www.eba.bund.de/DE/Themen/Planfeststellung/Beschluesse/beschluesse_node.html lists the decisions per federal state; each decision is one PDF with a fixed file name: /SharedDocs/Downloads/DE/PF/Beschluesse/<state>/<year>/<MMDD>_<type>_<project>_Strecke_<line number>.pdf . The date and the project are in the file name. Types: PF = full plan approval decision, PG = simplified approval, PAE = amendment of an earlier decision, PV = waiver. No API. From this box (and through all three home-IP proxies) eba.bund.de answers every request with a captcha page, so the list was rebuilt from the Internet Archive index of those file names (web.archive.org/cdx/search/cdx?url=eba.bund.de/SharedDocs/Downloads/DE/PF/Beschluesse/*). That gives 1,794 documents, 1,499 dated 2021 to 2026 (2021 136, 2022 302, 2023 289, 2024 333, 2025 309, 2026 130; PG 837, PF 259, PAE 254, PV 109, provisional orders 19), 1360 after removing duplicates from 2022 on.

**How it is dated.** Signal date = the decision date in the file name. How soon it is public: the first archived copy is a median 6 days after the decision date (quartiles 2 and 13 days; 1,153 of 1,499 within 14 days). This is an upper bound of the publication delay, the archive may simply have come by later.

**Join.** Tender buyer starts with "DB" or contains "Deutsche Bahn" (2,339 works procedures 2023 to 2026). The tender title plus lot titles must share with the EBA file name (a) the kind of structure (bridge, level crossing, station, interlocking, track, tunnel, noise wall and so on), (b) at least one rare word that is not a generic railway word (in practice the place name), and (c) no conflict in line numbers when both sides give one. Then read by hand.

**Numbers.**

| | 12-month window | 24-month window |
|---|---|---|
| Signals in cohort | 916 | 591 |
| Automatic rule: followed | 64 of 916 (7.0%), median 132 days | 59 of 591 (10.0%), median 231 days |
| Baseline (other project, same date): followed | 282 of 4580 (6.2%) | 319 of 2955 (10.8%) |
| Hand-cleaned: followed | 34 of 916 (3.7%), median 171.5 days (quartiles 76.75 and 254.5) | 25 of 591 (4.2%), median 210 days |
| Hand-cleaned: tender already out before the decision | 46 of 916 | 37 of 591 |
| Hand-cleaned, both-sides cohort (629 signals): followed / tender before | 24 / 41 | not measurable (the mirror is under four years long) |

By type, hand-cleaned:

| Type | 12 m followed | 12 m median lead | 12 m tender before | 24 m followed | 24 m median lead | 24 m tender before |
|---|---|---|---|---|---|---|
| PF full decision | 10 of 161 (6.2%) | 214 days | 10 of 161 | 10 of 90 (11.1%) | 295 days | 9 of 90 |
| PG simplified approval | 21 of 499 (4.2%) | 176 days | 21 of 499 | 12 of 318 (3.8%) | 172 days | 15 of 318 |
| PAE amendment | 0 of 157 (0.0%) | no cases | 11 of 157 | 0 of 102 (0.0%) | no cases | 9 of 102 |
| PV waiver | 0 of 75 (0.0%) | no cases | 0 of 75 | 0 of 60 (0.0%) | no cases | 0 of 60 |

Across all dates the hand-cleaning kept 52 forward pairs and 85 cases where the matching tender was out before the decision. Hand-reading removed about half of the automatic forward matches (64 automatic, 34 kept in the 12-month cohort).

**Reading.** The decision is not a gate that precedes the tender. DB runs design, approval and procurement in parallel and regularly tenders the works while the approval is still pending, so a tender before the decision is as common as a tender after it. Amendments (PAE) and waivers (PV) never preceded a tender in the cohort. The only sub-group with some lead is the full PF decision over 24 months (10 of 90 (11.1%), median 295 days), and even there 9 of 90 tenders were out first. The follow rate in TED is low mainly because most approved measures are small and are tendered below the EU threshold or inside framework contracts whose title does not name the place (not measured).

**Worked examples (decision before tender).**

- barrierefreier Ausbau Verkehrsstation Bf Dillingen. Signal 2023-04-26: https://web.archive.org/web/20260510043548/https://www.eba.bund.de/SharedDocs/Downloads/DE/PF/Beschluesse/Bayern/2023/0426_PF_barrierefreier_Ausbau_Verkehrsstation_Bf_Dillingen_Strecke_5381.pdf?__blob=publicationFile&amp;v=2 . Tender 185122-2024, 2024-03-28 (DB InfraGO AG – Geschäftsbereich Personenbahnhöfe (Bukr 11)): https://ted.europa.eu/en/notice/-/detail/185122-2024 . Lead 337 days.
- (pair 679111-2023 not in pairs.csv)
- Beseitigung BUE Grosshelfendorf Neubau Strassenueberfuehrung und Verschiebung Haltepunkt. Signal 2025-04-02: https://web.archive.org/web/20250902102736/https://www.eba.bund.de/SharedDocs/Downloads/DE/PF/Beschluesse/Bayern/2025/0402_PF_Beseitigung_BUE_Grosshelfendorf_Neubau_Strassenueberfuehrung_und_Verschiebung_Haltepunkt_Strecke_5552.pdf?__blob=publicationFile&v=2 . Tender 525839-2025, 2025-08-11 (DB InfraGO AG – Geschäftsbereich Fahrweg (Bukr 16)): https://ted.europa.eu/en/notice/-/detail/525839-2025 . Lead 131 days.

Examples of the opposite order (tender first, hand-read, not in pairs.csv): Kirchenlaibach, tender 411744-2024 on 2024-07-10, approval 2024-08-06 (27 days later); Abensberg, tender 418440-2024, approval 2024-10-18 (98 days later); railway bridge Schanzenstrasse Hamburg, tender 676384-2023, full decision 2024-01-09 (63 days later).

**Supplier rule.** Do not wait for the EBA decision: when it appears, check TED first, because for DB the works tender is as likely to be out already as still to come.

### Gate DE-2. Germany: EBA public display notice (Bekanntmachung der Auslegung), the step before the decision

**What it is.** In the full procedure the plans are laid open for objections. The EBA publishes a notice per project. It is the first moment the project, its place and its scope are officially public, and it comes long before the decision.

**Where it is public.** Same site, /SharedDocs/Downloads/DE/PF/Anhoerung/<state>/<year>/<project>/<date>_BMAuslegung_<project>.pdf , again rebuilt from the Internet Archive index. 158 display notices dated 2022 to 2025. Since 2024 the EBA runs hearings on the federal participation portal (beteiligung.bund.de); its project list needs a login, so the public list gets thin: this is the weak point of the gate.

**How it is dated.** Date in the file name of the notice. The first archived copy is a median 43 days later (only 26 of 163 within 14 days), so for this step the archive is a poor witness of the publication day; pairs with no archived copy before the tender date were left out of pairs.csv (2 of 15).

**Join.** Same rule as DE-1.

**Numbers.**

| | 12-month window | 24-month window |
|---|---|---|
| Signals in cohort | 133 | 104 |
| Automatic rule: followed | 7 of 133 (5.3%), median 163 days | 14 of 104 (13.5%), median 412 days |
| Baseline (other project, same date): followed | 62 of 665 (9.3%) | 76 of 520 (14.6%) |
| Hand-cleaned: followed | 5 of 133 (3.8%), median 81 days | 11 of 104 (10.6%), median 485 days (quartiles 81 and 556) |
| Hand-cleaned: tender already out before the notice | 1 of 133 | 1 of 104 |
| Hand-cleaned, both-sides 12-month cohort (67 signals): followed / tender before | 0 / 1 (too small to read) | not measurable |

Across all dates: 15 hand-cleaned forward pairs, median lead 433 days.

**Reading.** The display notice is early (median lead above a year) and almost never late (1 tender-before case). But the hit rate is not above the baseline of another project on the same date, so the notice tells you THAT a named project is coming and roughly what it is, not WHEN the tender comes. Useful as an early watch list, not as a timer.

**Worked examples.**

- Aenderung EUe ueber B215 in Verden. Signal 2023-01-17: https://web.archive.org/web/20230312140922/https://www.eba.bund.de/SharedDocs/Downloads/DE/PF/Anhoerung/Niedersachsen/2023/Aenderung_EUe_ueber_B215_in_Verden/0117_BMAuslegung_Aenderung_EUe_ueber_B215_in_Verden.pdf%3Bjsessionid%3D8D34F9563107BB6F422C69FE118BBB48.live21304?__blob=publicationFile&v=1 . Tender 288553-2024, 2024-05-16 (DB InfraGO AG – Geschäftsbereich Fahrweg (Bukr 16)): https://ted.europa.eu/en/notice/-/detail/288553-2024 . Lead 485 days.
- Rheine EUe Dortmund Ems Kanal. Signal 2024-01-17: https://web.archive.org/web/20250724123001/https://www.eba.bund.de/SharedDocs/Downloads/DE/PF/Anhoerung/Nordrhein_W/2024/Rheine_EUe_Dortmund_Ems_Kanal/20240117_BM_Auslegung_DEK.pdf;jsessionid=FA3E9E1B6998C1FE4843FEF8531079AA.live21324?__blob=publicationFile&v=2 . Tender 574325-2025, 2025-09-03 (DB InfraGO AG – Geschäftsbereich Fahrweg (Bukr 16)): https://ted.europa.eu/en/notice/-/detail/574325-2025 . Lead 595 days.
- Schorndorf Erneuerung Verkehrsstation. Signal 2024-04-15: https://web.archive.org/web/20240409194035/https://www.eba.bund.de/SharedDocs/Downloads/DE/PF/Anhoerung/Baden_W/2024/Schorndorf_Erneuerung_Verkehrsstation/0415_BMAuslegung_Schorndorf_Erneuerung_Verkehrsstation_Gemeinde_Schorndorf.pdf?__blob=publicationFile&v=1 . Tender 695915-2025, 2025-10-22 (DB InfraGO AG – Geschäftsbereich Personenbahnhöfe (Bukr 11)): https://ted.europa.eu/en/notice/-/detail/695915-2025 . Lead 555 days.

**Supplier rule.** When the EBA puts a full plan approval on public display, put the project on a watch list for DB works tenders over the next two years; do not expect the date to tell you the month.

### Gates NL-1 and NL-2. Netherlands: water board project plan (projectplan Waterwet, since 2024 projectbesluit under the Omgevingswet)

**What it is.** A water board (waterschap, hoogheemraadschap) that wants to build or change a water work (dike or quay strengthening, pumping station, stream restoration, sluice) must adopt a project plan. Until the end of 2023 that was the "projectplan Waterwet"; since 1 January 2024 it is the "projectbesluit" of the Omgevingswet. The board's executive adopts it; for primary flood defences the province must approve it. The chain is: draft on public display for six weeks (ontwerp) -> adopted plan (vastgesteld, definitief) -> for dikes approval by the province. The water board is itself the public buyer of the works.

**Where it is public.** Every notice is published in the Waterschapsblad, part of the official gazettes at officielebekendmakingen.nl. Machine-readable through the open SRU interface, no key: https://repository.overheid.nl/sru?operation=searchRetrieve&version=2.0&maximumRecords=200&query=c.product-area==officielepublicaties AND w.publicatienaam==Waterschapsblad AND dt.title any "projectplan projectbesluit" AND dt.date>=2021-06-01 . Fields used: dcterms:identifier (for example wsb-2023-2642), dcterms:title, dcterms:creator (the board), dcterms:date (publication date), gzd:preferredUrl (https://zoek.officielebekendmakingen.nl/<id>.html). Script: scripts/nl_sru.py.

**How it is dated.** The gazette publication date. The notice is public that day by law, so no archive is needed.

**The list.** 1122 notices from 2021-06-01 to 2026-11. After dropping 24 rectifications and withdrawals, 24 pre-notices and 99 later notices of the same plan at the same step: 975 signals, 278 draft and 697 adopted. The step comes from the title (the word "ontwerp" = draft) plus, for 2024 onward, the gazette's own marker line "Dit document is een ontwerpbesluit" on the page (all 118 pages from 2024 on without "ontwerp" in the title were fetched) and five corrections made by hand after reading the page. Volume by year falls sharply in 2024 (draft notices: 2021 62 from June, 2022 81, 2023 96, 2024 9, 2025 11, 2026 19), because under the new law only larger works need a project decision.

**Join.** Tender buyer is a water board (176 works procedures in TED 2023 to 2026: 2023 32, 2024 47, 2025 57, 2026 40). The tender must come from the same board, and its title plus lot titles must share a rare project or place word with the plan title. Then read by hand; matches that only shared a town name were thrown out.

**Numbers.**

| | Draft plan (NL-1), 12 m | Draft plan, 24 m | Adopted plan (NL-2), 12 m | Adopted plan, 24 m |
|---|---|---|---|---|
| Signals in cohort | 116 | 103 | 314 | 297 |
| Automatic rule: followed | 12 of 116 (10.3%) | 14 of 103 (13.6%) | 20 of 314 (6.4%) | 19 of 297 (6.4%) |
| Baseline (other plan of the same board, same date) | 26 of 580 (4.5%) | 61 of 515 (11.8%) | 58 of 1570 (3.7%) | 83 of 1485 (5.6%) |
| Hand-cleaned: followed | 11 of 116 (9.5%) | 11 of 103 (10.7%) | 7 of 314 (2.2%) | 7 of 297 (2.4%) |
| Hand-cleaned: median lead | 122 days (quartiles 106 and 193) | 167 days | 97 days | 329 days |
| Hand-cleaned: tender already out before the signal | 2 of 116 | 0 of 103 | 7 of 314 | 5 of 297 |
| Hand-cleaned, both-sides 12-month cohort: followed / before / signals | 5 / 2 / 20 | not measurable | 5 / 5 / 72 | not measurable |

Across all dates: draft plan 19 forward pairs (median lead 167 days) and 6 tender-before cases; adopted plan 10 forward pairs (median 337.0 days) and 10 tender-before cases. Of the 176 water-board works tenders in TED, 25 could be tied by hand to a plan notice on this list, 19 of them with a plan notice before the tender.

**Reading.**

- The draft plan is the usable step: about one in ten draft plans is followed by a named works tender in TED within a year, typically four to six months later, and only 2 of 116 were late. The adopted plan is late: the works tender is as often out before it as after it, and when it follows it follows within days or weeks (the board adopts the plan and starts the tender together).
- The automatic rule alone is not enough here. Over 24 months it is no better than the baseline, because many matches rest on a town name only. The hand-cleaned numbers are the ones to use; a production rule needs the project name, not the place.
- The follow rate is low because most plans are small works (one weir, one culvert) far below the EU threshold. Those are tendered on TenderNed only, which is not in the mirror: not measured.
- The gate fails for the large dike programmes (Hoogwaterbeschermingsprogramma). There the board hires the contractor early, in a two-phase or alliance contract, and the contractor helps write the project decision. All tender-before cases of the draft step are of this kind, for example IJsselmeerdijk (tender 183271-2024, draft decision 246 days later), dike Thorn-Wessem (338872-2024, 515 days later), dike Streefkerk-Ameide-Fort Everdingen (64138-2024, 819 days later), dike Cuijk-Ravenstein (136505-2025, 252 days later). For those, the signal to watch is an earlier one (programme decision, preferred alternative), which this lane did not measure.

**Worked examples, draft plan (NL-1).**

- Ontwerp van het projectplan Nieuwbouw Gemaal P. van der Sterr Waardpolder ter inzage. Signal 2023-03-07: https://zoek.officielebekendmakingen.nl/wsb-2023-2642.html . Tender 563502-2024, 2024-09-19 (Hoogheemraadschap Hollands Noorderkwartier): https://ted.europa.eu/en/notice/-/detail/563502-2024 . Lead 562 days.
- Ontwerp-projectplan Waterwet ‘herinrichting Berkel tussen Almen en Lochem’. Signal 2023-10-04: https://zoek.officielebekendmakingen.nl/wsb-2023-12081.html . Tender 27188-2025, 2025-01-15 (Waterschap Rijn en IJssel): https://ted.europa.eu/en/notice/-/detail/27188-2025 . Lead 469 days.
- Kennisgeving ontwerp waterwet projectplan ‘Watersysteem Nieuw Schoonebeek fase1’. Signal 2023-06-29: https://zoek.officielebekendmakingen.nl/wsb-2023-7846.html . Tender 548823-2024, 2024-09-12 (Waterschap Vechtstromen): https://ted.europa.eu/en/notice/-/detail/548823-2024 . Lead 441 days.
- Projectbesluit Dijkversterking Ternaard - Peazens-Moddergat. Signal 2025-10-17: https://zoek.officielebekendmakingen.nl/wsb-2025-25420.html . Tender 107924-2026, 2026-02-16 (Wetterskip Fryslân): https://ted.europa.eu/en/notice/-/detail/107924-2026 . Lead 122 days.

**Worked examples, adopted plan (NL-2).**

- Vaststelling projectplan Waterwet voor uitvoering van de kadeversterking Peursumsche Vliet van Waterschap Rivierenland. Signal 2024-02-08: https://zoek.officielebekendmakingen.nl/wsb-2024-2003.html . Tender 286914-2024, 2024-05-15 (Waterschap Rivierenland): https://ted.europa.eu/en/notice/-/detail/286914-2024 . Lead 97 days.
- Bekendmaking definitief projectplan Klimaatrobuust Beekdal Sint-Oedenrode. Signal 2022-03-11: https://zoek.officielebekendmakingen.nl/wsb-2022-2793.html . Tender 703342-2023, 2023-11-20 (Waterschap De Dommel): https://ted.europa.eu/en/notice/-/detail/703342-2023 . Lead 619 days.
- Projectbesluit Kadeverbetering Kade Kortland (definitief). Signal 2025-08-18: https://zoek.officielebekendmakingen.nl/wsb-2025-19975.html . Tender 725525-2025, 2025-11-03 (Waterschap Rivierenland): https://ted.europa.eu/en/notice/-/detail/725525-2025 . Lead 77 days.

**Supplier rule.** Watch the Waterschapsblad for DRAFT project plans and decisions ("ontwerp-projectplan", "ontwerp-projectbesluit") of regional works such as pumping stations, quays and stream restoration: the same board's works tender follows in roughly four to six months in about one case in ten above the EU threshold; ignore the adopted plan, and for the big dike programmes look earlier.

### DE-3 and DE-4. Germany, power grid: Bundesnetzagentur plan approval for line sections

**What the gate is.** The big power lines of the federal grid plan (BBPlG, for example SuedLink and SuedOstLink) are approved section by section by the federal grid regulator, the Bundesnetzagentur. The grid operator (TenneT, 50Hertz, TransnetBW, Amprion) applies; the regulator fixes the scope, the operator hands in the full plan, the regulator confirms it is complete and puts it on public display for objections, holds a hearing and finally issues the plan approval decision (Planfeststellungsbeschluss, section 24 NABEG). The operators are sector buyers and tender in TED.

**Where it is public.** netzausbau.de has one page per line project (133 project pages read: 109 of the federal requirements plan BBPlG, 24 of the older EnLAG list; pattern https://www.netzausbau.de/Vorhaben/ansicht/de.html?nummer=44&gruppe=bbplg ); each project page links one page per section, for example https://www.netzausbau.de/Vorhaben/ansicht/abschnitt.html?nummer=44&gruppe=bbplg&status=pfv&abschnitt=Abschnitt+Nord . The section page gives every step with its exact date in plain text (application, scoping, documents handed in, completeness confirmed, display period from-to, hearing, decision, later amendments). No API, plain HTML, no login, no block from this box. 132 section pages were downloaded and parsed (scripts/bnetza_sec_all.py, bnetza_sec_parse.py). Lines approved by a federal state instead of the regulator show only quarters on the project page, not days; those were not used.

**Join.** By hand: the tender title or a lot title names the line and the section ("SuedLink - Oertliche Bauueberwachung Baulos 4 / PFA A4", "Netzanbindung Suedharz Abschnitt Nord (Schraplau/Obhausen - Wolkramshausen)"). All 736 competition notices of the four operators in TED since 2023 were listed; 21 of them name a section and were mapped to 18 of the 54 distinct sections of TenneT, 50Hertz and TransnetBW (the same physical section listed under two project numbers is counted once). The count of competition notices includes the offshore subsidiaries; Amprion has 2 of them and is left out.

**Numbers.** Three steps of the same chain were measured on the same sections:

| Step used as signal | Cohort | Followed by a section-named tender | Median lead | Tender already out before | Both-sides 12-month cohort |
|---|---|---|---|---|---|
| Application for plan approval (section 19) | 15 (12 m), 10 (24 m) | 12 m: 0 of 15 (0.0%); 24 m: 1 of 10 (10.0%) | 12 m: no case; 24 m: 624 (days) | 12 m: 0 of 15 | 0 followed, 0 tender in the 12 months before, of 9 |
| Plan documents on public display (section 22) | 29 (12 m), 26 (24 m) | 12 m: 13 of 29 (44.8%); 24 m: 14 of 26 (53.8%) | 12 m: 127; 24 m: 141 (days) | 12 m: 8 of 29 | 4 followed, 1 tender in the 12 months before, of 13 |
| Plan approval decision (section 24) | 34 (12 m), 16 (24 m) | 12 m: 2 of 34 (5.9%); 24 m: 2 of 16 (12.5%) | 12 m: 70.5; 24 m: 623.5 (days) | 12 m: 16 of 34 | 2 followed, 13 tender in the 12 months before, of 25 |

- Baseline (the section keeps its date, its tender list is swapped for that of every other section of the same operator, all combinations): display step 75 of 484 (15.5%), decision step 68 of 569 (12.0%).
- By operator, display step, 12 months: TenneT 10 of 14, 50Hertz 3 of 6, TransnetBW 0 of 9. No TransnetBW competition notice names one of its SuedLink plan sections (its SuedLink notices are programme-wide: expert reports, cable ducts, stations), so nothing joins.
- All dates: 16 display-step pairs (median lead 162 days) from 11 distinct tenders (works 4, services 12); 6 of the pairs had an even earlier section-named tender, those are not in pairs.csv except one works tender. The application step is far too early: 18 pairs, median 1138 days.
- What the tenders are: at TenneT site supervision, surveying, archaeology and species protection per construction lot (services); no section-named competition notice for the cable civil works themselves was found. At 50Hertz the line construction itself (works, several lots).
- Why the decision comes late relative to the tenders: not investigated. Only 1 of the 132 section pages mentions a permit for an early start of construction, so that is not the visible reason.

**Worked examples.**

- Schraplau/Obhausen - Wolkramshausen - Vieselbach, section Nord. Signal 2024-11-13: https://www.netzausbau.de/Vorhaben/ansicht/abschnitt.html?nummer=44&gruppe=bbplg&status=pfv&abschnitt=Abschnitt+Nord . Tender 95177-2025, 2025-02-12 (50Hertz Transmission GmbH): https://ted.europa.eu/en/notice/-/detail/95177-2025 . Lead 91 days. Works, three construction lots and two dismantling lots. Plan approval decision came on 2025-07-17, after the tender.
- SuedLink, section A4. Signal 2023-02-20: https://www.netzausbau.de/Vorhaben/ansicht/abschnitt.html?nummer=3&gruppe=bbplg&status=pfv&abschnitt=Abschnitt+A4 . Tender 482809-2023, 2023-08-08 (TenneT TSO GmbH): https://ted.europa.eu/en/notice/-/detail/482809-2023 . Lead 169 days. Site supervision for the construction lot. Plan approval decision came on 2024-03-15, after the tender.
- Schraplau/Obhausen - Wolkramshausen - Vieselbach, section Süd. Signal 2024-02-14: https://www.netzausbau.de/Vorhaben/ansicht/abschnitt.html?nummer=44&gruppe=bbplg&status=pfv&abschnitt=Abschnitt+S%C3%BCd . Tender 171035-2024, 2024-03-21 (50Hertz Transmission GmbH): https://ted.europa.eu/en/notice/-/detail/171035-2024 . Lead 36 days. Works. Plan approval decision came on 2025-03-17, a year after the tender.

**What failed.** The decision step (DE-4): 2 of 34 (5.9%) followed inside 12 months against 16 of 34 with the tender already out. The application step: too early to act on. TransnetBW and Amprion: no section-named notices. Lines approved by a federal state authority (for example the 50Hertz lines in Mecklenburg-Vorpommern): only quarters are published on netzausbau.de; not measured.

**Supplier rule.** When the Bundesnetzagentur section page of a TenneT or 50Hertz line shows the plan documents going on public display, expect the section-named tenders next (site supervision and surveying at TenneT, line construction at 50Hertz): in 13 of 29 cases one followed within 12 months, median 127 days; do not wait for the plan approval decision, by then the tender was already out in 16 of 34 cases.


### NL-3. Netherlands, state route decisions and project decisions (Staatscourant)

**What the gate is.** For national roads and railways the Minister of Infrastructure and Water Management adopts a route decision (tracebesluit; since 2024 a project decision, projectbesluit) and publishes it in the state gazette, the Staatscourant. Rijkswaterstaat (roads, water) and ProRail (rail) then build.

**Where it is public.** Same search API as the water boards (https://repository.overheid.nl/sru, publication name Staatscourant, title words tracebesluit or projectbesluit); page per notice at https://zoek.officielebekendmakingen.nl/<id>.html with the publication date. 151 notices from mid-2021 to November 2026 were listed and read (scripts/nl_stcrt.py); 50 carry the word tracebesluit, but 40 of those are follow-up permit notices, leaving 10 publications of a route decision or its amendment.

**Numbers (hand count, every notice read against the 151 works procedures of Rijkswaterstaat and ProRail in TED).** Route decisions published 2023-01-02 to 2025-11-27: 6. Followed by a works tender naming the project inside 12 months: 1 of 6 (Zuidasdok, 39 days). Works already tendered before: 1 of 6 (PHS Meteren - Boxtel amendment of 2023; the Vught contract went out on 2023-05-05). No named tender: 4 of 6. Baseline: not measured. Two older decisions (2022) also led a tender and are in pairs.csv marked as older than the cohort.

Water projects of Rijkswaterstaat (KRW river restoration): 8 draft project decisions were published up to 2025-11-27. One was followed by a tender that names the same sites, 7 days later (Sliedrechtse Biesbosch; the adopted decision came 151 days AFTER the tender). For the other 7 no tender naming the same measures was found: Rijkswaterstaat tenders such measures in bundle contracts (KRW 6, KRW 7, KRW Oost-Nederland) whose notices do not name the single measures; the bundle KRW Oost-Nederland was tendered on 2025-04-03 and its draft decisions followed in 2026, and the Wamel-Dreumel works were tendered on 2024-12-04, 637 days before their draft decision. Verdict: DEAD for these, the contract is tendered before the draft decision is published.

**Worked examples.**

- Route decision Zuidasdok (amendment 2023). Signal 2023-06-22: https://zoek.officielebekendmakingen.nl/stcrt-2023-15958.html . Tender 462902-2023, 2023-07-31 (Rijkswaterstaat Grote Projecten en Onderhoud): https://ted.europa.eu/en/notice/-/detail/462902-2023 . Lead 39 days.
- Route decision (tracebesluit) PHS Nijmegen en westentree. Signal 2022-05-18: https://zoek.officielebekendmakingen.nl/stcrt-2022-13471.html . Tender 44315-2023, 2023-01-23 (ProRail B.V.): https://ted.europa.eu/en/notice/-/detail/44315-2023 . Lead 250 days. Decision older than the cohort.
- Draft project decision KRW Sliedrechtse Biesbosch (Hel- en Zuilespolder, Gors en de Aanwas, Avelingen, Wantij). Signal 2025-01-24: https://zoek.officielebekendmakingen.nl/stcrt-2025-3685.html . Tender 69924-2025, 2025-01-31 (Rijkswaterstaat Programma's, Projecten en Onderhoud): https://ted.europa.eu/en/notice/-/detail/69924-2025 . Lead 7 days. Only 7 days: in practice the same week.

**Supplier rule.** Keep the handful of open route decisions as a watch list (about two a year), but do not expect a rate; for river restoration the decision is not a leading signal, the bundle contract is tendered first.

### DE-5. Germany, federal motorway office (Fernstrassen-Bundesamt)

**What the gate is.** Since 2021 the Fernstrassen-Bundesamt approves plans for federal motorways in the federal states that handed the task over; Die Autobahn GmbH des Bundes then tenders the works. **Where:** one list page, https://fba.bund.de/planfeststellung/verfahren-und-entscheidungen (34 procedures on 2026-11-25), one page per procedure with PDF notices; no API, dates only inside the texts and PDFs.

**Numbers (hand count; all 34 procedure pages read, against 1,235 works procedures of Autobahn GmbH and DEGES in TED).** Most entries are amendments and screening findings. Plan approval decisions on the list: 4 (rest area Hoesel, decided 2024-12-19, document dated 2025-02-11; rest area Hunsrueck Ost 2024-02-28; noise barriers on the A 9 2025-03-31; rest area Stinderhof, notice of the decision without a date in the page text). Followed by a WORKS tender naming the project: 0 of 4. Followed by a named services tender: 1 of 4 (Hoesel, detailed design tendered by DEGES 286 days after the decision document; in pairs.csv). Display notices for the large new builds (Berlin Funkturm and Rudolf-Wissell bridge, A 39 sections 3 and 4, Cologne Heumar, A 59 Duisburg): no named main works tender yet. Two screening findings for A 45 bridge replacements were followed by the bridge tender (266 and 339 days, both in pairs.csv). One tender-before case: A 43 Bochum-Riemke to Herne, works tender 237897-2024 on 2024-04-22, finding on the 5th amendment 2024-06-28. Hit rate, median and baseline: not measured, the list is too small and too young.

**Worked examples.**

- A 45, replacement of the Talbruecke Bueschergrund. Signal 2022-08-17: https://fba.bund.de/fileadmin/user_upload/PDFs/Planfeststellung/20220817_Bueschergrund.pdf . Tender 276528-2023, 2023-05-10 (Die Autobahn GmbH des Bundes, Niederlassung Westfalen): https://ted.europa.eu/en/notice/-/detail/276528-2023 . Lead 266 days.
- A 45, replacement of the Talbruecke Ottfingen. Signal 2024-01-02: https://fba.bund.de/fileadmin/user_upload/PDFs/Planfeststellung/P4_02_01_04_01_00089_Talbruecke_Ottfingen.pdf . Tender 748706-2024, 2024-12-06 (Die Autobahn GmbH des Bundes - NL Westfalen): https://ted.europa.eu/en/notice/-/detail/748706-2024 . Lead 339 days.
- A 3, conversion and extension of the rest area Hoesel. Signal 2025-02-11: https://fba.bund.de/planfeststellung/verfahren-und-entscheidungen/a-3-um-und-ausbau-der-rastanlage-hoesel . Tender 778055-2025, 2025-11-24 (DEGES Deutsche Einheit Fernstrassenplanungs- und -bau GmbH): https://ted.europa.eu/en/notice/-/detail/778055-2025 . Lead 286 days. Services (detailed design), not works.

**Supplier rule.** For motorway bridge replacements the screening notice of the Fernstrassen-Bundesamt names the bridge roughly 9 to 11 months before the works tender in the two cases seen; treat it as a hint, not as a measured rate.

### DEAD, weak and not measured

- Germany, railway authority decision as a timer (DE-1): WEAK, see above. Tender-before is at least as common as tender-after.
- Germany, railway amendments (PAE) and waivers (PV): DEAD. 0 of 157 and 0 of 75 were followed by a named works tender within 12 months.
- Germany, railway environmental screening decisions (UVP-Vorpruefung): DEAD as a list. The file names carry no project name, so no join without reading every PDF.
- Germany, participation portal beteiligung.bund.de (where railway hearings moved from 2024): the project list needs a login. Not measured.
- Germany, grid plan approval decision (DE-4): DEAD as a leading signal, 2 of 34 (5.9%) followed against 16 of 34 tendered before. Use the display step (DE-3).
- Germany, grid operators Amprion and TransnetBW: DEAD for the join. Amprion has 2 competition notices in TED 2023 to 2026; no TransnetBW notice names a plan section (0 of 9 sections joined).
- Germany, power lines approved by federal states: only quarters, no days, on netzausbau.de. Not measured.
- Germany, federal motorway office (DE-5): too small and too young for a rate (4 decisions, 0 followed by a works tender, 1 by a design services tender).
- Netherlands, big dike programmes (HWBP) and Rijkswaterstaat river restoration bundles: DEAD. The alliance or design-and-build contract is tendered first (246 to 819 days before the draft decision in the four dike cases listed under NL-1).
- Netherlands, state route decisions (NL-3): too few for a rate (6 in the cohort, 1 followed).
- Netherlands, tenders below the EU threshold (TenderNed only): not measured, the TED mirror does not hold them. Small water-board works may be missed, so the Dutch hit rates are lower bounds for "any tender".
- Sweden, Trafikverket plan approval (faststallelse): no consolidated dated list found; notices go to the official gazette Post- och Inrikes Tidningar one by one and the guessed agency list URLs answered 404. Not measured.
- Norway, KS2 quality assurance and licence decisions: no open list or API found in the time available (guessed licence API endpoint answered 404). Not measured.
- Estonia, Denmark: not attempted.

### Files

- Report: /bulk2/runs/prompthack-viran/work/w3-gates-wide/planabroad/REPORT.md ; pairs: /bulk2/runs/prompthack-viran/work/w3-gates-wide/planabroad/pairs.csv
- Scripts: /bulk2/runs/prompthack-viran/work/w3-gates-wide/planabroad/scripts (gate.py matcher; de_eba1.py, de_eba4.py, de_final.py, de_anh.py, de_anh_pairs.py Germany; nl_sru.py, nl_final.py Netherlands; build_pairs.py, build_report.py outputs)
- Data: /bulk2/runs/prompthack-viran/work/w3-gates-wide/planabroad/data (TED extracts per country, signal lists, stats JSON, hand keep lists); downloads: /bulk2/runs/prompthack-viran/work/w3-gates-wide/planabroad/dl
- Grid gate: scripts/bnetza_fetch.py, bnetza_sec_all.py, bnetza_sec_parse.py, bnetza_final.py; data/bnetza_secdates.json (every section with its step dates), data/bnetza_stats.json, data/bnetza_pairs.json. Extra gates text and pairs: scripts/build_extra.py.
- Picture (SVG, no PNG made here): /bulk2/runs/prompthack-viran/work/w3-gates-wide/img/planabroad_display_step_leads_final_approval_lags.svg , written by scripts/make_svg.py. It shows, per chain and step, the share of signals followed by a tender within 12 months against the share where the tender was already out.

---

## Detail: municipal and regional boards in Sweden, Norway and Denmark

Last updated 2026-11-28T18:35 UTC. All numbers below were counted from crawled meeting records and the TED mirror. Nothing is estimated. Where something was not counted it says "not measured".

### Bottom line

- The decision that works is the plain "start the procurement" item on a committee agenda. In the City of Stockholm traffic committee 37 of 43 such decisions were followed by the matching tender within 12 months (1 of 42 had the same thing tendered in the 12 months before), median 117 days ahead. In Region Stockholm's transport committee it was 20 of 31 (0 of 17 before), median 56 days. Copenhagen's "Udbud af ..." items: 3 of 4 (0 of 10 before), median 112 days, small sample. Vestland county (Norway): 8 of 11 (2 of 8 before), median 80 days.
- Investment-stage decisions on one named building (direction decision, implementation decision) are earlier but hit far less often on TED: Stockholm property committee direction decisions 5 of 41 within 12 months and 7 of 23 within 24 months (0 of 41 before), median 231 days; Region Stockholm hospital-building decisions 8 of 21 within 12 months (4 of 17 before), median 242 days.
- The same "Upphandling" item in the City's social, elderly-care and labour-market committees is true but gives no lead: the notice follows about a week after the meeting (eight service committees together: 38 of 68 followed, 5 of 69 before, median 8 days). Lead depends on the body, so measure it per committee.
- Repeat readings of the same project in the city council or the executive board are not early: the tender is often already out (Stockholm council implementation decisions: 5 of 13 matched projects had the tender first).
- Dead on TED: Stockholm land-development committee, Stockholm water company investment decisions, Stockholm housing company boards (the tender is usually out first), Stockholm school-building company direction decisions, Norwegian "forprosjekt" and "konseptvalg" items, Oslo district items, small Agder municipalities, Copenhagen "Projektforslag" street projects.
- 275 verified pairs are in pairs.csv (DNK 6, NOR 26, SWE 243). Sectors: construction 94, transport 71, other 56, IT 23, water 10, education 9, health 8, energy 2, vehicles 2.

### How it was measured

1. Signal = one agenda item of a named council, board or committee, with the meeting date and a public URL. The whole list of items of one decision type was taken, not a sample of the ones that worked.
2. Tender = the first call-for-competition notice of a procedure in the TED mirror (2023-01-02 to 2026-11-27) from the same buyer group. Prior information notices are not counted.
3. Join = same buyer group and the tender title names the same contract, project or building as the agenda item. A script proposes candidates by rare shared title words inside the buyer group; every candidate within two years either side was read by hand (1,950 candidate pairs judged). Tenders the script missed because the wording differs were added by hand after reading the buyer's full tender list. The tables give both the script count and the hand-checked count.
4. Hit rate after: decisions old enough to follow (taken 2023-01-02 to 2025-11-27 for 12 months, to 2024-11-27 for 24 months) with a true tender 1 to 365 (or 730) days after.
5. Baseline before: decisions taken from 2024-01-02 on (so that a full year of TED lies before them) with a true tender of the same object in the 365 days before or on the decision day. "Same decisions, after vs before" uses only decisions that have a full year on both sides.
6. Lag: among decisions with any true tender within two years either side, how many had the first tender before the decision.
7. Lead = days from decision to the first true tender after it, only for decisions with no true tender before. Pairs where a true tender came first are not written to pairs.csv.
8. Signal date = meeting date (the day the body said yes). Agendas are normally posted some days before the meeting; that extra lead was not measured. For Norway the date is the later of meeting date and eInnsyn publication date.

Limits that matter: TED only (national-only notices below EU thresholds are missing, which lowers every hit rate); the 2026 decisions are too young for the 12-month test and only add pairs; committee classes overlap when the same project is read in a committee, then the executive board, then the council, so read the tables per body.

### Gate 1. Sweden: committee decision to start a procurement ("Upphandling", "Beslut om inledande av upphandling")

What it is: before a larger procurement is advertised, the responsible committee approves starting it (often also the tender documents). The item title names the contract.

Who says yes: City of Stockholm committees and company boards (31 bodies with decision items; Trafiknämnden, Utbildningsnämnden, Kulturnämnden, Socialnämnden, Kommunstyrelsen, Stockholm Vatten AB and others); Region Stockholm's Trafiknämnden (public transport, SL) and Regionstyrelsen (regional executive).

Where it is public:
- City of Stockholm, Trafiknämnden and Exploateringsnämnden: Insyn Sverige, https://insynsverige.se/stockholm-trafiknamnden/sammantrade?date=YYYY-MM-DD#agenda-N (one page per meeting, agenda items with number and title; date in the URL and heading).
- City of Stockholm, all other bodies: https://meetingspublic.stockholm.se/committees/<body>/mote-YYYY-MM-DD (agenda list per meeting; item anchor #id_...).
- Region Stockholm: https://www.regionstockholm.se/demokrati-politik/protokoll-och-handlingar/hitta-politiska-sammantradeshandlingar/arkiv---leta-bland-aldre-handlingar/ (one archive per body; folders year -> meeting date -> agenda item; the item title carries the case number, e.g. "TN 2023-0889"). Archive holds 2023 to 2025; the current-year pages were not crawled.
- No API in any of the three; plain HTML, crawled one request at a time.

Join: same city group or same region (org. no. 232100-0016, or Locum AB) and the tender title names the same contract.

| Gate (body, step) | Decisions found | Followed by tender within 12 months (hand-checked; script count) | Within 24 months | Baseline: same object tendered in the 12 months BEFORE the decision | Same decisions, after vs before | Decisions with any true tender / of those the tender came first | Median lead days (quartiles; n) | Verdict |
|---|---|---|---|---|---|---|---|---|
| City of Stockholm, Trafiknämnden (streets, lighting, parking) | 62 | 37/43 (script 32) | 24/27 | 1/42 | 24 vs 0 of 28 | 51 / 1 | 117 (60–176; n=50) | USABLE |
| City of Stockholm, Utbildningsnämnden (schools) | 16 | 8/11 (script 9) | 6/9 | 1/11 | 4 vs 0 of 6 | 13 / 2 | 106 (77–133; n=11) | USABLE |
| City of Stockholm, Kommunstyrelsen (central frameworks) | 20 | 6/13 (script 7) | 3/9 | 1/12 | 4 vs 1 of 8 | 10 / 1 | 50 (40–106; n=9) | usable, short lead |
| City of Stockholm, Kommunfullmäktige | 9 | 3/6 (script 3) | 1/3 | 0/5 | 2 vs 0 of 4 | 5 / 0 | 28 (24–80; n=5) | too few, short lead |
| Micasa Fastigheter board (care housing) | 6 | 3/6 (script 3) | 0/2 | 0/5 | 3 vs 0 of 5 | 3 / 0 | 209 (32–280; n=3) | too few |
| City of Stockholm, Fastighetsnämnden (bundled framework plans) | 14 | 1/9 (script 4) | 1/7 | 1/10 | 1 vs 1 of 8 | 3 / 1 | 85.5 (52–119; n=2) | DEAD |
| Stockholms Hamn board ("Anmälan om upphandling") | 3 | 0/1 (script 0) | 0/0 | 2/3 | 0 vs 0 of 1 | 2 / 2 | no lead pair | DEAD, lagging |
| Stockholm Vatten AB and Stockholm Avfall AB boards ("Upphandlingsärende - ...") | 16 | 9/16 (script 12) | 8/15 | 3/11 | 6 vs 3 of 11 | 13 / 4 | 158 (26–267; n=9) | usable, but 4 of 13 lag |
| City of Stockholm, Kulturnämnden (libraries, culture) | 19 | 9/13 (script 10) | 5/9 | 1/16 | 7 vs 1 of 10 | 11 / 1 | 41 (6–69; n=10) | USABLE, short lead |
| City of Stockholm, Idrottsnämnden (sports) | 10 | 3/6 (script 3) | 1/3 | 0/10 | 3 vs 0 of 6 | 4 / 0 | 165 (146–297; n=4) | usable, few |
| City of Stockholm, Socialnämnden | 25 | 11/20 (script 15) | 5/12 | 1/18 | 7 vs 1 of 13 | 15 / 1 | 7.5 (6–14; n=14) | true but NO LEAD (about a week) |
| City of Stockholm, Äldrenämnden (elderly care) | 15 | 7/14 (script 8) | 4/9 | 3/10 | 4 vs 3 of 9 | 9 / 3 | 7.5 (6–9; n=6) | true but NO LEAD (about a week) |
| City of Stockholm, Arbetsmarknadsnämnden | 9 | 4/6 (script 4) | 3/4 | 0/7 | 3 vs 0 of 5 | 6 / 0 | 4.5 (3–6; n=6) | true but NO LEAD (days) |
| City of Stockholm, eight service committees together (social, elderly, culture, labour market, environment, sports, service, Järva district) | 88 | 38/68 (script 45) | 22/41 | 5/69 | 26 vs 5 of 50 | 49 / 5 | 8 (6–51; n=44) | hits, median lead 8 days |
| Housing company boards (Stockholmshem, Svenska Bostäder, Familjebostäder) | 9 | 1/8 (script 4) | 1/6 | 3/9 | 1 vs 3 of 8 | 4 / 3 | 133 (133–133; n=1) | DEAD, lagging |
| Stockholm Vatten och Avfall parent board | 1 | 0/1 (script 0) | 0/0 | 0/1 | 0 vs 0 of 1 | 0 / 0 | no lead pair | DEAD |
| City of Stockholm, every body crawled | 246 | 106/184 (script 119) | 66/121 | 17/180 | 71 vs 13 of 132 | 153 / 19 | 68.5 (13–146; n=134) | usable; lead depends on the body |
| City of Stockholm, all bodies except Trafiknämnden | 184 | 69/141 (script 87) | 42/94 | 16/138 | 47 vs 13 of 104 | 102 / 18 | 41.5 (7–126; n=84) | usable |
| Region Stockholm, Trafiknämnden (public transport) | 31 | 20/31 (script 15) | 15/22 | 0/17 | 10 vs 0 of 17 | 21 / 0 | 56 (7–162; n=21) | USABLE |
| Region Stockholm, Regionstyrelsen (central IT and services) | 15 | 9/15 (script 6) | 7/12 | 2/9 | 5 vs 2 of 9 | 14 / 7 | 6 (2–79; n=7) | mixed: half are later readings |
| Region Stockholm, Fastighets- och servicenämnden | 2 | 0/2 (script 0) | 0/2 | not observable | not observable | 0 / 0 | no lead pair | too few |

Reading the table: in the City traffic committee the script counted 32 hits and the hand check 37 (wrong candidates removed, tenders with different wording added). Twelve script "before" matches were all different contracts with similar words (hand-cleaned to 1). 43 of the 50 measured leads are 30 days or more. In Region Stockholm's transport committee the lead splits in two: frameworks and systems are advertised 1 to 6 months later, while the large traffic contracts (E46, E47, E48, E49) were advertised 2 days after the decision, so there the decision is the last formality and gives no lead. Items titled "utan föregående annonsering", "direktupphandling", "tilldelningsbeslut" or "avbrytande" were left out of the cohort because they cannot lead to a call for competition. Regionstyrelsen reads the same large IT procurements two or three times (invitation to apply, then tender documents): 7 of its 14 matched decisions came after the first notice.

The service committees behave differently from the traffic committee. In Socialnämnden, Äldrenämnden and Arbetsmarknadsnämnden the item is passed together with the finished tender documents and the notice is on TED a few days later: 11 of 20, 7 of 14 and 4 of 6 followed within 12 months, but the median lead is 7.5, 7.5 and 4.5 days. That confirms a tender, it does not warn of one. Kulturnämnden (median 41 days), Idrottsnämnden (median 165 days, 4 leads) and the Stockholm Vatten AB board (median 158 days, but 4 of 13 matched items had the tender first) give real lead. The script's "before" count in these committees (32 of 69) is almost all other contracts with shared words such as "lokalvård"; hand-cleaned it is 5 of 69.

Worked examples (signal, then tender):
- 2023-03-23, trafiknamnden: "Årsavtal för vinterväghållning och gaturenhållning av Farsta och Skarpnäck. Upphandling" https://insynsverige.se/stockholm-trafiknamnden/sammantrade?date=2023-03-23#agenda-19
  then 2023-08-16, Stockholms stad, Trafikkontoret: "Farsta och Skarpnäck, Stockholms Stad, barmarksrenhållning och vinterväghållning i stadsdelarna." (TED 498159-2023) https://ted.europa.eu/en/notice/-/detail/498159-2023 — 146 days later.
- 2025-02-13, trafiknamnden: "Drift och underhåll av offentlig belysning Innerstaden 2026-2032. Upphandling" https://insynsverige.se/stockholm-trafiknamnden/sammantrade?date=2025-02-13#agenda-14
  then 2025-10-23, Stockholms stad, Trafikkontoret: "Drift och underhåll av offentlig belysning innerstaden 2026-2032" (TED 699745-2025) https://ted.europa.eu/en/notice/-/detail/699745-2025 — 252 days later.
- 2024-01-25, utbildningsnamnden: "Upphandling av undervisningsmateriel för NO-undervisning" https://meetingspublic.stockholm.se/committees/utbildningsnamnden/mote-2024-01-25
  then 2024-11-22, Stockholms stad, Utbildningsförvaltningen: "Upphandling av undervisningsmateriel för NO - undervisning, Stockholms stads grund - och gymnasieskolor" (TED 714741-2024) https://ted.europa.eu/en/notice/-/detail/714741-2024 — 302 days later.
- 2023-10-03, kulturnamnden: "Upphandling av nytt verksamhetssystem för böcker, låntagare och boklogistik vid Stockholms stadsbibliotek" https://meetingspublic.stockholm.se/committees/kulturnamnden/mote-2023-10-03#id_68573
  then 2024-01-22, Stockholms stad, Kulturförvaltningen: "Bibliotekssystem" (TED 43175-2024) https://ted.europa.eu/en/notice/-/detail/43175-2024 — 111 days later.
- 2023-12-07, stockholm-vatten-ab: "Upphandlingsärende - Ramavtal för inköp av Polymer" https://meetingspublic.stockholm.se/committees/stockholm-vatten-ab/mote-2023-12-07#id_75546
  then 2024-08-30, Stockholm Vatten AB: "Flytande polymer" (TED 520906-2024) https://ted.europa.eu/en/notice/-/detail/520906-2024 — 267 days later.
- 2024-03-07, stockholm-vatten-ab: "Upphandlingsärende - Ramavtal projektledning" https://meetingspublic.stockholm.se/committees/stockholm-vatten-ab/mote-2024-03-07#id_62839
  then 2024-06-07, Stockholm Vatten AB: "Ramavtal för projektledare" (TED 336867-2024) https://ted.europa.eu/en/notice/-/detail/336867-2024 — 92 days later.
- 2023-04-25, Region Stockholm, Trafiknämnden: "Beslut om affärsinriktning samt att inleda upphandling av nytt biljettkontrollavtal" https://www.regionstockholm.se/demokrati-politik/protokoll-och-handlingar/hitta-politiska-sammantradeshandlingar/arkiv---leta-bland-aldre-handlingar/trafiknamndens-arkiv-for-moteshandlingar/?path=9198636bb0f94257881-2572a460f4fa6431948-7940b071b4d95079706-34b74e2713255556398
  then 2023-10-24, Region Stockholm, Trafiknämnden: "Ramavtal biljettkontrolltjänster" (TED 645252-2023) https://ted.europa.eu/en/notice/-/detail/645252-2023 — 182 days later.
- 2023-10-24, Region Stockholm, Trafiknämnden: "Beslut om inledande av upphandling avseende ärendehanteringssystem för kundtjänst" https://www.regionstockholm.se/demokrati-politik/protokoll-och-handlingar/hitta-politiska-sammantradeshandlingar/arkiv---leta-bland-aldre-handlingar/trafiknamndens-arkiv-for-moteshandlingar/?path=9198636bb0f94257881-2572a460f4fa6431948-cdf2506a0b895079721-90dcf7d2bf036107519
  then 2024-02-13, Region Stockholm, Trafiknämnden: "Ärendehanteringssystem för kundtjänst" (TED 90368-2024) https://ted.europa.eu/en/notice/-/detail/90368-2024 — 112 days later.
- 2024-09-17, Region Stockholm, Regionstyrelsen: "Centralt samordnad upphandling av läkemedelsbeställningssystem" https://www.regionstockholm.se/demokrati-politik/protokoll-och-handlingar/hitta-politiska-sammantradeshandlingar/arkiv---leta-bland-aldre-handlingar/regionstyrelsens-arkiv-for-moteshandlingar/?path=37fff5e1ae144286316-9ea8b5a3f42c7730781-349182a37a0a7730844-a1abe129c19b7252467
  then 2025-08-29, Region Stockholm - Fastighets- och servicenämnden/Serviceförvaltningen: "Regiongemensamt beställningssystem för läkemedel" (TED 565748-2025) https://ted.europa.eu/en/notice/-/detail/565748-2025 — 346 days later.

What failed: the port company only reports procurements already started ("Anmälan om upphandling": 2 of 2 matched ones had the tender first). The parent water and waste company board (Stockholm Vatten och Avfall AB) carries almost no single-contract items (1 procurement item, no match); the contract-level items sit one level down, in the boards of Stockholm Vatten AB and Stockholm Avfall AB, and those were measured (table row above). Housing company boards mostly pass the procurement item after the notice is out (3 of 4 matched). 44 housekeeping items were removed from the cohorts before counting because they name no contract (delegation rules, half-yearly reports of decisions already taken, revised standard terms, "Nya ramavtalsupphandlingar" lists); they are listed in data/sthlm_signals_excluded_housekeeping.json. The property committee's "upphandling" items are yearly framework plans, not single contracts.

Supplier rule: when a Stockholm city committee or Region Stockholm's transport committee lists "Upphandling" or "Beslut om inledande av upphandling" for a contract you can deliver, expect the tender on TED within about two to six months (median 117 days City traffic committee, 56 days Region transport committee) and start bid preparation that day; for the big traffic contracts the notice comes the same week. In the social, elderly-care and labour-market committees the item only confirms a notice that follows within days; for lead use the traffic, education, culture, sports and water-company items.

### Gate 2. Sweden: staged investment decisions on one named project

What it is: Swedish cities and regions decide investments in steps. City of Stockholm: utredningsbeslut (investigate), inriktningsbeslut (direction), genomförandebeslut (implement). Region Stockholm: inriktningsbeslut, planeringsbeslut, genomförandebeslut. Each is a dated agenda item naming one building or facility.

Who says yes: the owning committee first (City: Fastighetsnämnden, Idrottsnämnden, Trafiknämnden, Exploateringsnämnden, company boards; Region: Fastighets- och servicenämnden for hospital buildings run by Locum AB, Trafiknämnden for depots and rail), then for large amounts the executive board and the council.

Where public: same three sources as gate 1.

Join: same buyer group and the tender title names the same building, property name or project.

| Gate (body, step) | Decisions found | Followed by tender within 12 months (hand-checked; script count) | Within 24 months | Baseline: same object tendered in the 12 months BEFORE the decision | Same decisions, after vs before | Decisions with any true tender / of those the tender came first | Median lead days (quartiles; n) | Verdict |
|---|---|---|---|---|---|---|---|---|
| City FSN (property committee), utredningsbeslut | 48 | 0/40 (script 3) | 2/35 | 0/21 | 0 vs 0 of 14 | 3 / 1 | 520 (520–520; n=2) | too early for TED: 0 in 12 months |
| City FSN, inriktningsbeslut | 58 | 5/41 (script 10) | 7/23 | 0/41 | 4 vs 0 of 26 | 11 / 0 | 231 (120–379; n=11) | USABLE as long-range watch |
| City FSN, genomförandebeslut | 69 | 8/39 (script 12) | 4/19 | 2/51 | 7 vs 2 of 27 | 14 / 3 | 121 (34–237; n=11) | usable, some lag |
| City FSN, revised decisions | 22 | 6/13 (script 7) | 5/10 | 0/13 | 3 vs 0 of 7 | 7 / 1 | 184.5 (132–237; n=6) | usable |
| City Trafiknämnden, inriktningsbeslut | 41 | 2/33 (script 3) | 1/28 | 0/27 | 2 vs 0 of 22 | 5 / 0 | 391 (288–424; n=5) | DEAD |
| City Trafiknämnden, genomförandebeslut | 108 | 3/80 (script 12) | 2/51 | 0/67 | 2 vs 0 of 50 | 7 / 0 | 151 (15–218; n=7) | DEAD |
| City Exploateringsnämnden, inriktningsbeslut | 78 | 0/47 (script 4) | 0/37 | 0/44 | 0 vs 0 of 26 | 0 / 0 | no lead pair | DEAD |
| City Exploateringsnämnden, genomförandebeslut | 63 | 2/36 (script 12) | 3/26 | 0/43 | 1 vs 0 of 20 | 4 / 0 | 161 (92–546; n=4) | DEAD |
| SISAB (school buildings) board, inriktningsbeslut | 28 | 0/20 (script 3) | 0/12 | 0/21 | 0 vs 0 of 15 | 0 / 0 | no lead pair | DEAD |
| SISAB board, genomförandebeslut | 55 | 2/35 (script 3) | 1/16 | 0/38 | 1 vs 0 of 24 | 4 / 0 | 339.5 (308–440; n=4) | DEAD |
| SISAB board, revised decisions | 17 | 5/15 (script 5) | 5/12 | 1/7 | 0 vs 1 of 6 | 8 / 1 | 213 (49–468; n=7) | weak |
| Micasa board, genomförandebeslut | 12 | 0/7 (script 1) | 0/4 | 0/12 | 0 vs 0 of 7 | 2 / 2 | no lead pair | DEAD, lagging |
| City Idrottsnämnden (sports facilities), inriktningsbeslut | 27 | 1/19 (script 4) | 3/7 | 0/25 | 1 vs 0 of 17 | 6 / 0 | 249.5 (31–379; n=6) | usable as long-range watch |
| City Idrottsnämnden, genomförandebeslut | 32 | 4/20 (script 4) | 2/6 | 1/31 | 4 vs 1 of 19 | 7 / 2 | 197 (197–272; n=5) | usable |
| City Idrottsnämnden, both steps together | 59 | 5/39 (script 8) | 5/13 | 1/56 | 5 vs 1 of 36 | 13 / 2 | 197 (31–379; n=11) | USABLE as watch |
| City executive board finance committee, "samråd inför inriktningsbeslut" (consultation before the direction decision) | 43 | 4/33 (script 8) | 5/24 | 0/29 | 2 vs 0 of 19 | 7 / 1 | 314 (134–488; n=6) | usable as long-range watch, low hit rate |
| Housing company boards (Stockholmshem, Svenska Bostäder, Familjebostäder), inriktningsbeslut | 30 | 4/24 (script 4) | 1/5 | 6/27 | 4 vs 6 of 23 | 10 / 6 | 41 (41–41; n=4) | DEAD, lagging |
| Housing company boards, genomförandebeslut | 41 | 4/26 (script 4) | 3/13 | 4/33 | 2 vs 1 of 18 | 17 / 9 | 63 (62–517; n=8) | DEAD, lagging |
| Housing company boards, both steps together | 71 | 8/50 (script 8) | 4/18 | 10/60 | 6 vs 7 of 41 | 27 / 15 | 51.5 (41–302; n=12) | DEAD: before beats after |
| Stockholm Vatten AB board, inriktningsbeslut (pipes, plants) | 31 | 0/23 (script 1) | 0/13 | 0/30 | 0 vs 0 of 22 | 0 / 0 | no lead pair | DEAD |
| Stockholm Vatten AB board, genomförandebeslut | 31 | 0/22 (script 3) | 0/10 | 1/29 | 0 vs 0 of 20 | 1 / 1 | no lead pair | DEAD |
| Stockholm Vatten AB board, revised decisions | 27 | 0/19 (script 3) | 0/14 | 0/23 | 0 vs 0 of 15 | 2 / 1 | 115 (115–115; n=1) | DEAD |
| Stockholms Stadshus AB (group parent) board, inriktningsbeslut for subsidiaries | 24 | 2/15 (script 2) | 2/8 | 1/17 | 1 vs 1 of 11 | 3 / 1 | 98 (59–137; n=2) | weak |
| Stockholms Stadshus AB board, genomförandebeslut for subsidiaries | 17 | 0/11 (script 1) | 1/7 | 1/13 | 0 vs 0 of 8 | 3 / 1 | 387.5 (247–528; n=2) | DEAD |
| City executive board, genomförandebeslut (second reading) | 56 | 6/28 (script 7) | 3/12 | 4/52 | 6 vs 2 of 25 | 14 / 5 | 154 (41–196; n=9) | late reading |
| City council, inriktningsbeslut (third reading) | 37 | 4/22 (script 5) | 2/11 | 3/28 | 4 vs 1 of 15 | 7 / 3 | 70.5 (46–205; n=4) | late reading |
| City council, genomförandebeslut (third reading) | 54 | 6/27 (script 7) | 2/10 | 4/50 | 6 vs 2 of 24 | 13 / 5 | 144.5 (100–189; n=8) | late reading |
| City council, revised decisions | 55 | 3/37 (script 4) | 2/29 | 5/42 | 2 vs 2 of 27 | 11 / 8 | 109 (91–266; n=3) | DEAD, lagging |
| Region FSN (hospital buildings), inriktningsbeslut | 8 | 2/7 (script 2) | 2/2 | 1/7 | 1 vs 1 of 6 | 5 / 1 | 433.5 (336–593; n=4) | usable, small |
| Region FSN, planeringsbeslut | 6 | 2/5 (script 2) | 0/2 | 1/5 | 2 vs 1 of 4 | 4 / 1 | 61 (35–148; n=3) | usable, small |
| Region FSN, genomförandebeslut | 9 | 4/9 (script 3) | 4/5 | 2/5 | 2 vs 2 of 5 | 8 / 3 | 350 (17–440; n=5) | mixed: 3 of 8 lag |
| Region FSN, the three steps together | 23 | 8/21 (script 7) | 6/9 | 4/17 | 5 vs 4 of 15 | 17 / 5 | 242 (61–490; n=12) | USABLE as watch |
| Region Trafiknämnden, planeringsfas | 10 | 1/10 (script 0) | 1/6 | 0/5 | 0 vs 0 of 5 | 1 / 0 | 210 (210–210; n=1) | DEAD |
| Region Trafiknämnden, inriktningsfas | 5 | 0/5 (script 0) | 0/1 | 0/4 | 0 vs 0 of 4 | 0 / 0 | no lead pair | DEAD |
| Region Trafiknämnden, genomförandefas | 28 | 7/28 (script 4) | 7/19 | 0/16 | 3 vs 0 of 16 | 7 / 0 | 126 (126–197; n=7) | weak |
| Region Trafiknämnden, renewed decisions | 25 | 0/21 (script 1) | 0/13 | 0/17 | 0 vs 0 of 13 | 1 / 1 | no lead pair | DEAD |
| Regionstyrelsen, genomförandebeslut (second reading) | 9 | 1/8 (script 0) | 1/5 | 1/7 | 1 vs 0 of 6 | 2 / 1 | 114 (114–114; n=1) | DEAD |

Which step is usable: for city-owned buildings (sports halls, pools, office conversions) the property committee's direction decision is the earliest step that reliably names the later contract: all 11 matched decisions were ahead of the tender, by 120 to 379 days in the middle half. The implementation decision is closer (median 121 days) but in 3 of 14 matched cases the tender was already out. The investigation decision is too early for the 12-month window (0 of 40) and shows up only at 24 months (2 of 35). One project seen through all steps, Hagsätra ice and sports hall: investigation decision 2023-01-31, direction decision 2023-12-12, implementation decision 2024-06-18, works tender on TED 2024-07-04 (520, 205 and 16 days), and by the time the council voted on 2024-10-02 the tender was 90 days old.
For Region Stockholm's hospital buildings the same pattern holds on a small sample: direction decisions 4 leads of 106 to 593 days and 1 lag; planning decisions lead by 35 to 148 days; at the implementation decision consultants and partnering contractors have often already been procured (3 of 8).
The sports committee (Idrottsnämnden) orders the halls and pools that the property office then tenders, and its decisions behave like the property committee's: 5 of 39 followed within 12 months and 5 of 13 within 24, against 1 of 56 before; 2 of 13 matched decisions had the tender first; median lead 197 days. The executive board's finance committee logs a "consultation before the direction decision" for the largest projects; 7 of 43 such items could be tied to a tender, 1 of them lagging, median lead 314 days: early, but rare.
The three municipal housing companies are the opposite case. Their boards pass direction and implementation decisions for named properties (pipe replacement, rebuilds, new blocks), the tenders do carry the property name, and yet the tender usually comes first: 15 of 27 matched decisions had the works tender out before the board decision, and the baseline beats the gate (10 of 60 tendered in the 12 months before, 8 of 50 in the 12 months after). These companies procure first and take the board decision when the bids are in.
The Stockholm Vatten AB board passes many project decisions ("Projekt 410898 Utloppsledning ...") but none could be tied to a later TED tender by project name within 12 months (0 of 23 direction, 0 of 22 implementation decisions): pipe works are called off from frameworks or run by the land-development office.
Street, land-development and school-company projects do not show on TED by project name: works are called off from framework agreements or built by private developers, so the tender title never carries the project name.

Worked examples:
- 2023-12-12, fastighetsnamnden: "Uppförande av Hagsätra is- och idrottshall på Hagsätra IP, del av Älvsjö 1:1. Inriktningsbeslut" https://meetingspublic.stockholm.se/committees/fastighetsnamnden/mote-2023-12-12#id_66416
  then 2024-07-04, Stockholms stad, Fastighetskontoret: "Totalentreprenad Hagsätra IP- Nybyggnation av ishall och idrottshall" (TED 400237-2024) https://ted.europa.eu/en/notice/-/detail/400237-2024 — 205 days later.
- 2024-11-26, fastighetsnamnden: "Ny idrottshall Akallahallen, del av Mariehamn 3. Inriktningsbeslut" https://meetingspublic.stockholm.se/committees/fastighetsnamnden/mote-2024-11-26#id_14225
  then 2025-12-10, Stockholms stad, Fastighetskontoret: "Akallahallen, entreprenad för nybyggnad av idrottshall samt utveckling av Stenhagens bollplan" (TED 820945-2025) https://ted.europa.eu/en/notice/-/detail/820945-2025 — 379 days later.
- 2025-04-22, fastighetsnamnden: "Teknisk upprustning av Klamparen 11. Genomförandebeslut" https://meetingspublic.stockholm.se/committees/fastighetsnamnden/mote-2025-04-22#id_277608
  then 2025-07-15, Stockholms stad, Fastighetskontoret: "Ombyggnation och kontorsanpassning av fastigheten Klamparen 11 H9" (TED 459645-2025) https://ted.europa.eu/en/notice/-/detail/459645-2025 — 84 days later.
- 2024-04-29, Region Stockholm, Fastighets- och servicenämnden: "Inriktningsbeslut avseende byggnad L9 vid Karolinska Universitetssjukhuset i Solna" https://www.regionstockholm.se/demokrati-politik/protokoll-och-handlingar/hitta-politiska-sammantradeshandlingar/arkiv---leta-bland-aldre-handlingar/fastighets--och-servicenamndens-arkiv/?path=55afb2f5d2fb5009846-a5023deeaebb7831305-2715dfb49c336411890-5de10cc5bf5d6874683
  then 2025-03-31, Locum AB: "Samverkansentreprenad för uppförande av ny byggnad L9 på Solna sjukhusområde." (TED 205004-2025) https://ted.europa.eu/en/notice/-/detail/205004-2025 — 336 days later.
- 2023-10-24, Region Stockholm, Fastighets- och servicenämnden: "Genomförandebeslut avseende Södersjukhuset teknisk upprustning byggnad 01" https://www.regionstockholm.se/demokrati-politik/protokoll-och-handlingar/hitta-politiska-sammantradeshandlingar/arkiv---leta-bland-aldre-handlingar/fastighets--och-servicenamndens-arkiv/?path=55afb2f5d2fb5009846-7f120fb49ab36431852-32273743d72d5078131-3ed2a1224cbf6106634
  then 2024-10-08, Locum AB: "Teknisk upprustning av By01 Södersjukhuset - AB04" (TED 606555-2024) https://ted.europa.eu/en/notice/-/detail/606555-2024 — 350 days later.
- 2025-12-10, Region Stockholm, Fastighets- och servicenämnden: "Planeringsbeslut och förberedande arbeten avseende nybyggnation av Handens sjukhus" https://www.regionstockholm.se/demokrati-politik/protokoll-och-handlingar/hitta-politiska-sammantradeshandlingar/arkiv---leta-bland-aldre-handlingar/fastighets--och-servicenamndens-arkiv/?path=55afb2f5d2fb5009846-91f8b57dcbce9082484-112ea66788807725426-649f330e64fc8968307
  then 2026-01-14, Locum AB: "Konsultorganisation för projekteringsledning och arbetsmiljösamordning Handens sjukhus" (TED 23592-2026) https://ted.europa.eu/en/notice/-/detail/23592-2026 — 35 days later.

Supplier rule: watch the owning committee, not the council; when the City of Stockholm property committee or Region Stockholm's property committee passes a direction or planning decision for a named building, put the project in the pipeline for a works or consultant tender roughly 4 to 12 months out, and treat the implementation decision as "tender within weeks or already out".

### Gate 3. Norway: meeting items in eInnsyn (county and municipal committees)

What it is: Norwegian counties and municipalities publish political meeting items (møtesak) in the national records portal eInnsyn. Three kinds of item were tested: procurement start ("Utlysing av ...", "Konkurransegrunnlag ... kunngjeringsmandat", "anskaffelse av ..."), budget frame or investment decision for one project ("godkjenning av kostnadsramme", "investeringsbeslutning", "byggeprogram"), and early studies ("forprosjekt", "konseptvalg").

Who says yes: county committees (Vestland: Hovudutval for samferdsel og mobilitet, fylkesutval), municipal executive boards and councils (Fredrikstad, Stavanger, Bodø, Agder municipalities), Akershus/Viken county for upper-secondary schools.

Where public: API https://api.einnsyn.no/search?query=<words>&entity=Moetesak&limit=100 (paged with "next"; record at https://api.einnsyn.no/moetesak/<id> with fields offentligTittel, publisertDato, moetemappe; meeting date in https://api.einnsyn.no/moetemappe/<id> field moetedato). The human site einnsyn.no is a single-page app and cannot be fetched as a document, so the API record is the signal URL. The API rate-limits (HTTP 429) after a few quick requests.

How dated: later of meeting date and eInnsyn publication date. 69 of 403 items were loaded into eInnsyn more than 30 days after their meeting (back-filled archives) and were dropped, because they were not public on the meeting day.

Cohort caveat: this is not a complete decision register. It is every item returned by title searches for the gate words in the publishers that had any TED buyer match, 267 items after cleaning out grant calls, job postings and hearings. Norwegian tender titles in the TED mirror are mostly in English, so the script finds only proper names; most joins were made by hand from the buyer's tender list (for Vestland procurement-start items the script counted 3 hits, the hand check 8).

| Gate (body, step) | Decisions found | Followed by tender within 12 months (hand-checked; script count) | Within 24 months | Baseline: same object tendered in the 12 months BEFORE the decision | Same decisions, after vs before | Decisions with any true tender / of those the tender came first | Median lead days (quartiles; n) | Verdict |
|---|---|---|---|---|---|---|---|---|
| Vestland county, procurement-start items (road operation, bus and boat contracts, audit) | 17 | 8/11 (script 3) | 7/9 | 2/8 | 4 vs 2 of 5 | 10 / 3 | 80 (56–237; n=7) | USABLE |
| Vestland county, "godkjenning av kostnadsramme" (road projects) | 13 | 2/3 (script 1) | 1/2 | 4/8 | 2 vs 1 of 3 | 10 / 4 | 113.5 (38–274; n=6) | mixed: 4 of 10 lag |
| Fredrikstad municipality, "investeringsbeslutning" | 16 | 4/9 (script 3) | 2/4 | 2/16 | 4 vs 1 of 9 | 7 / 2 | 200 (90–202; n=5) | usable, small |
| Viken/Akershus county schools, cost frame and building programme | 13 | 4/10 (script 4) | 4/7 | 1/10 | 3 vs 0 of 7 | 7 / 2 | 43 (42–51; n=5) | usable, small |
| All publishers, procurement-start items | 65 | 8/46 (script 5) | 7/35 | 2/38 | 4 vs 2 of 27 | 11 / 3 | 77 (63–237; n=8) | weak outside Vestland |
| All publishers, cost frame / investment decision | 63 | 10/39 (script 11) | 6/25 | 7/49 | 9 vs 3 of 33 | 22 / 7 | 108 (38–202; n=15) | weak: 10 after vs 7 before |
| All publishers, "forprosjekt" | 80 | 1/53 (script 2) | 2/39 | 3/58 | 1 vs 0 of 39 | 8 / 4 | 137.5 (43–401; n=4) | DEAD |
| All publishers, "konseptvalg" / feasibility | 59 | 1/43 (script 2) | 0/23 | 1/40 | 1 vs 1 of 29 | 5 / 1 | 462 (462–517; n=4) | DEAD inside 24 months |
| Stavanger, concept items | 20 | 1/15 (script 2) | 0/9 | 1/12 | 1 vs 1 of 9 | 2 / 1 | 129 (129–129; n=1) | DEAD |
| Stavanger, forprosjekt | 23 | 0/16 (script 0) | 0/13 | 1/11 | 0 vs 0 of 10 | 1 / 1 | no lead pair | DEAD |
| Oslo (district and council items found) | 33 | 0/22 (script 2) | 0/15 | 0/22 | 0 vs 0 of 15 | 0 / 0 | no lead pair | DEAD |
| Ten small Agder municipalities | 63 | 1/46 (script 3) | 1/32 | 1/37 | 1 vs 1 of 28 | 4 / 1 | 127 (30–232; n=3) | DEAD |

Which step is usable: the county's procurement-start item (the committee approves the tender basis for a road operation contract or a bus or boat tender) and the single-project investment decision in a municipality that uses that exact word (Fredrikstad). "Kostnadsramme" items are a mix of first approvals (lead) and later increases after bids came in (lag): 4 of 10 matched Vestland items had the tender first. Forprosjekt and konseptvalg items are too early and too vaguely titled: 1 of 53 and 1 of 43 within 12 months; the 4 konseptvalg leads have a median of 462 days.

Worked examples:
- 2023-01-17, Vestland fylkeskommune: "Konkurransegrunnlag for båtrutene mellom Bergen, Nordfjord og Sogn/Flåm - kunngjeringsmandat" https://api.einnsyn.no/moetesak/ms_01j76y153ve34vr2kzkrbt5ny0
  then 2023-04-07, Skyss: "Operation of the boat routes between Bergen, Nordfjord, Sogn/Flåm." (TED 210237-2023) https://ted.europa.eu/en/notice/-/detail/210237-2023 — 80 days later.
- 2024-01-16, Vestland fylkeskommune: "Førebuing av nye busskontraktar i Sunnfjord, Sogn og Sunnhordland (Bussanbod 2026) - Føringar for vidare arbeid med konkurransegrunnlag" https://api.einnsyn.no/moetesak/ms_01j76y33a8fnkrrjn6v2xmfngp
  then 2024-09-09, Skyss: "Competition for the operation of bus and transport services in Sunnfjord, Sogn og Sunnhordland" (TED 540398-2024) https://ted.europa.eu/en/notice/-/detail/540398-2024 — 237 days later.
- 2024-06-06, Fredrikstad kommune: "Arena Fredrikstad - investeringsbeslutning" https://api.einnsyn.no/moetesak/ms_01j76y44b1f09tssv1w0t6vjka
  then 2024-09-04, Fredrikstad kommune: "Arena Fredrikstad - Partnering Contract - Stage 1: Prequalification" (TED 530507-2024) https://ted.europa.eu/en/notice/-/detail/530507-2024 — 90 days later.
- 2025-05-21, Vestland fylkeskommune, Hovudutval for samferdsel og mobilitet: "Ferjeavløysing Atløysambandet - godkjenning av kostnadsramme og byggestart" https://api.einnsyn.no/moetesak/ms_01jv7jpdqkesarnpdpdb4prz27
  then 2025-09-17, Vestland fylkeskommune: "Ferry cancellation Atløysambandet - Turnkey contract" (TED 607419-2025) https://ted.europa.eu/en/notice/-/detail/607419-2025 — 119 days later.
- 2024-03-07, Akershus fylkesråd: "Skedsmo videregående skole (pnr 30042) - Oppjustering av kostnadsramme" https://api.einnsyn.no/moetesak/ms_01j76y4acpfx1s4fjj0k99vq7w
  then 2024-04-18, Akershus fylkeskommune: "Skedsmo VGS Expansion" (TED 229757-2024) https://ted.europa.eu/en/notice/-/detail/229757-2024 — 42 days later.
- 2025-11-19, Fredrikstad kommune, Oppvekstutvalget: "Investeringsbeslutning - Bjørneklova barnehage samt erstatningslokaler ved Nabbetorp skole" https://api.einnsyn.no/moetesak/ms_01k9sg0bpqear9dxn3v5b56zw8
  then 2026-06-09, Fredrikstad kommune: "Bjørneklova nursery - Turnkey contract" (TED 393597-2026) https://ted.europa.eu/en/notice/-/detail/393597-2026 — 202 days later.

Supplier rule: in Norway follow the county transport committee's "utlysing / konkurransegrunnlag" items and a municipality's "investeringsbeslutning" for a named building; expect the tender in about 2 to 8 months, and ignore "forprosjekt" and "konseptvalg" items as tender timing signals.

### Gate 4. Denmark: City of Copenhagen committee items

What it is: two item types in Copenhagen's minutes. "Udbud af X", "udbudsmateriale", "udbudsstrategi": the committee approves the terms or strategy of one tender. "Projektforslag for X": the committee approves the design of a street, park or cloudburst project and releases the construction money.

Who says yes: the standing committee (Teknik- og Miljøudvalget and others), then Økonomiudvalget, then Borgerrepræsentationen.

Where public: https://www.kk.dk/dagsordener-og-referater/<body>/møde-DDMMYYYY/referat/punkt-N (HTML, one page per item, date in the URL). 7,365 items were crawled from Borgerrepræsentationen, Økonomiudvalget and the standing committees.

How dated: meeting date in the URL. Caveat: the 2022 to 2025 meetings of Teknik- og Miljøudvalget were not in the crawl, so for its items the date used is the later Økonomiudvalget reading. The true first reading is earlier, so the leads here are understated.

| Gate (body, step) | Decisions found | Followed by tender within 12 months (hand-checked; script count) | Within 24 months | Baseline: same object tendered in the 12 months BEFORE the decision | Same decisions, after vs before | Decisions with any true tender / of those the tender came first | Median lead days (quartiles; n) | Verdict |
|---|---|---|---|---|---|---|---|---|
| Copenhagen, "Udbud af ..." / udbudsmateriale / udbudsstrategi | 13 | 3/4 (script 4) | 2/2 | 0/10 | 3 vs 0 of 4 | 5 / 0 | 112 (35–131; n=5) | USABLE, small sample |
| Copenhagen, "Projektforslag for ..." | 16 | 1/9 (script 3) | 0/4 | 1/13 | 1 vs 1 of 8 | 2 / 1 | 318 (318–318; n=1) | DEAD |

Worked examples:
- 2024-04-09, Københavns Kommune, Økonomiudvalget: "Krav i udbud af behandlingen af tekstilaffald" https://www.kk.dk/dagsordener-og-referater/%C3%98konomiudvalget/m%C3%B8de-09042024/referat/punkt-21
  then 2024-07-30, Københavns Kommune: "Udbud af behandling af tekstilaffald - København og Frederiksberg" (TED 458155-2024) https://ted.europa.eu/en/notice/-/detail/458155-2024 — 112 days later.
- 2024-06-11, Københavns Kommune, Økonomiudvalget: "Udbud af restaffald (forbrændingsegnet affald)" https://www.kk.dk/dagsordener-og-referater/%C3%98konomiudvalget/m%C3%B8de-11062024/referat/punkt-22
  then 2024-12-18, Københavns Kommune, Teknik- og Miljøforvaltningen: "NY  Udbud af forbrænding af restaffald fra Dragør, Frederiksberg, Hvidovre, Københavns og Tårnby kommuner" (TED 775444-2024) https://ted.europa.eu/en/notice/-/detail/775444-2024 — 190 days later.
- 2025-04-08, Københavns Kommune, Økonomiudvalget: "Udkast til udbudsmateriale vedr. rammeaftale om juridisk bistand (advokatydelser) (FORTROLIG)" https://www.kk.dk/dagsordener-og-referater/%C3%98konomiudvalget/m%C3%B8de-08042025/referat/punkt-11
  then 2025-05-13, Københavns Kommune - Økonomiforvaltningen: "Udbud af Juridisk bistand" (TED 306593-2025) https://ted.europa.eu/en/notice/-/detail/306593-2025 — 35 days later.

What failed: "Projektforslag" street and climate projects: 1 of 9 within 12 months (the script counted 3; the hand check kept 1), and one of the two matched projects was tendered 7 days before the Økonomiudvalget date. Copenhagen has only 42 works tenders in the mirror for four years; street works go through framework contractors. The omnibus items "Bevillingsmæssige ændringer og anlægsbevillinger" bundle many projects in one item and cannot be joined by title. Aarhus could not be measured: its agenda portal redirects anonymous visitors to a login. Danish regions were not measured.

Supplier rule: when a Copenhagen committee agenda carries "Udbud af <service>" or an "udbudsstrategi", expect the TED notice in about 1 to 6 months; do not use "Projektforslag" items to time works tenders.

### DEAD list, with the reason

- Stockholm Exploateringsnämnden (land development), direction and implementation decisions: 0 of 47 and 2 of 36 within 12 months. The script proposed 13 hits for implementation decisions; 11 were other contracts in the same district. Housing is built by private developers and street works are called off from frameworks.
- Stockholm Trafiknämnden investment decisions (street rebuilds): 2 of 33 and 3 of 80. Same reason: framework call-offs.
- SISAB (school buildings company) direction decisions: 0 of 20. Works are bought through strategic partnering frameworks, not per-school tenders.
- Stockholm Vatten och Avfall parent board: 0 matches in any step (18 project items). Stockholm Vatten AB board investment decisions: 0 of 23 direction and 0 of 22 implementation decisions followed by a tender naming the project.
- Stockholm housing company boards (Stockholmshem, Svenska Bostäder, Familjebostäder), investment decisions: 15 of 27 matched decisions came after the tender; before 10 of 60, after 8 of 50. Their "upphandling" items: 1 of 8 after, 3 of 9 before.
- Stockholm social, elderly-care and labour-market committees "Upphandling" items: not dead as a join (the tender follows) but dead as a warning: median lead 7.5, 7.5 and 4.5 days.
- Stockholms Hamn "Anmälan om upphandling": reports after the fact.
- Stockholm council and executive board readings of investment projects: not early. Council implementation decisions 6 of 27 after against 4 of 50 before, and 5 of 13 matched projects had the tender first; council revised decisions 8 of 11 matched had the tender first.
- Region Stockholm Trafiknämnden planning, direction and renewed implementation decisions (depots, rail vehicles, signalling): 1 of 10, 0 of 5, 0 of 21. Vehicles and signalling are bought on options and negotiated procedures; few of these projects appear in the TED mirror under the committee's name.
- Norway forprosjekt, konseptvalg, Stavanger, Oslo district items, small Agder municipalities: see gate 3.
- Copenhagen Projektforslag and omnibus appropriation items: see gate 4.
- eInnsyn human site and Insyn Sverige for most Stockholm bodies: not fetchable as documents (single-page app / archive only); the API and MeetingPlus were used instead.

### Not measured

- Göteborg, Malmö, Västra Götaland, Skåne; Danish regions; Aarhus (login wall); Oslo city council cases outside eInnsyn title search.
- City of Stockholm district committees other than Järva (the crawl was stopped part-way through Södermalm), and seven smaller bodies that were crawled but had no decision items of these types (planning committee, Stokab, housing agency, Kapellskär port, Kulturhuset Stadsteatern, Mässfastigheter, Globe Arena properties).
- How many days before the meeting each agenda is posted.
- National below-threshold notices (not in the TED mirror).
- Karolinska University Hospital board: archive lists only "Protokoll / Handlingar" documents, no item titles, so no medical-equipment gate could be built. Medtech pairs written: 1 (regional imaging IT system).

### Files

- /bulk2/runs/prompthack-viran/work/w3-gates-wide/nordmuni/pairs.csv (275 verified pairs; tender end from the TED mirror; signal URLs fetched live, status per row)
- /bulk2/runs/prompthack-viran/work/w3-gates-wide/nordmuni/data/ (signals, candidate matches, hand verdicts verdict.json, manual joins manual*.json, evaluation output *_eval.json)
- /bulk2/runs/prompthack-viran/work/w3-gates-wide/nordmuni/scripts/ (crawlers, matcher match.py, evaluator evalgate.py)
- /bulk2/runs/prompthack-viran/work/w3-gates-wide/img/nordmuni_gates.svg (after vs before per gate)

---

## Detail: United States, lease prospectuses approved by committees of Congress

Written 28 Nov 2026 by the lane lead. Everything was fetched and counted today.

### What the gate is
- Who says yes: two committees of Congress. A federal lease above a yearly rent threshold cannot be signed until the General Services Administration has sent a "prospectus" (two to four pages: tenant agency, town, square feet, yearly cost) to the House Committee on Transportation and Infrastructure and the Senate Committee on Environment and Public Works, and each has adopted a resolution approving it. Since 2022 the large outpatient clinic leases of the Department of Veterans Affairs go the same way.
- Where public: the administration's prospectus library, one page per budget year, with the prospectus and both resolutions as PDFs: https://www.gsa.gov/real-estate/capital-investment-and-leasing-prospectus-library/2024-prospectus (247 rows for 2022 to 2027, 608 PDFs read). Each resolution prints its adoption date.
- Signal date: the first of the two committee resolutions. The date is proven outside the library: for the Senate by the Congressional Record Daily Digest of that day, which lists the committee meeting and the number of resolutions (for example 26 July 2023, "16 General Services Administration resolutions": https://www.govinfo.gov/content/pkg/CREC-2023-07-26/pdf/CREC-2023-07-26-dailydigest.pdf); for the House by the committee's own markup file of that day (for example https://transportation.house.gov/UploadedFiles/06-26-2024_FINAL_GSA_Resolutions_Combined.pdf). The library itself is not proof of the date: the Internet Archive first captured its PDFs in 2024 to 2026.
- Tender side: 12,404 lease notices of the two bodies in the SAM.gov public extracts. "Tender" = the request for lease proposals (veterans clinics: Combined Synopsis/Solicitation) or the advertisement "seeks to lease" (General Services Administration: Presolicitation or Solicitation). An earlier "expressions of interest" advert is counted separately.
- Join rule: the notice cites the prospectus number, or it is in the same town and states the prospectus's square footage to the foot (clinics: net usable square feet × 1.2, the figure the department advertises). Three clinic pairs where the notice text carries no figure were joined by town and clinic name and read by hand (Killeen, Gainesville; Beaufort only as "tender already out").

### Numbers
79 different lease projects in the library for budget years 2022 to 2026; 70 have a first resolution dated 2022-04-07 to 2025-07-15 (the three 2026 clinic leases, approved 15 Sep 2026, are too recent; four have no resolution on file; two are repeats).

| Group | Approved leases | Request for proposals AFTER the yes | Within 12 months | Within 24 months (leases with 24 months of follow-up) | Median lead | Request already out BEFORE the yes |
|---|---|---|---|---|---|---|
| Veterans clinics, all | 38 | 18 | 13 of 38 (34%) | 18 of 34 (53%) | 197 days (103 inside the 12-month window) | 6 (3 of them in the 12 months before: the baseline is 3 of 38 against 13 of 38) |
| of which 2023 batch (approved 26 and 27 Jul 2023) | 15 | 12 | 10 of 15 | 12 of 15 | 102 days | 3 |
| of which 2024 batch (approved 26 Jun 2024) | 10 | 4 | 3 of 10 | 4 of 10 | 341 days | 0 |
| of which 2025 batch (approved 20 Nov 2024 and 11 Jun 2025) | 12 | 2 | 0 of 12 | 2 of 8 | 716 days | 3, all after-the-fact approvals |
| Offices, laboratories, warehouses (General Services Administration) | 32 | 7 found | 4 of 32 | 4 of 31 | 349 days | 2 |

- Placebo for the join: for the 53 projects with a non-round square footage, the same figure appears in a notice from another state in 0 cases. Round figures (115,000; 125,000; 130,000) do repeat elsewhere, so they only count with the town in the title.
- Is the resolution the FIRST public sign? Not in the 2023 batch: these were the clinics of the 2022 veterans health law, and the department had already advertised for expressions of interest for 10 of the 15 before the committees voted. In the 2024 batch it is: for 5 of the 6 clinics with any advert so far, the resolution came first, a median of 202 days before the first advert and about 340 days before the request for proposals. Four clinics of that batch (Sussex County, Southern New Jersey, Cumberland County, Charleston) have no advert yet, 29 months after the yes: these are open predictions.
- The three "already out" cases of the 2025 batch (Baton Rouge, Allentown, Beaufort) are after-the-fact approvals: each prospectus says the lease "was projected to be below the prospectus threshold" and rose above it "due to market conditions"; the requests for proposals date from 2023.
- The office row is a floor, not a rate. Only 16 of 61 large lease advertisements of the administration since June 2022 cite a prospectus number, and most state a usable-area range instead of the prospectus figure, so 22 approved leases could not be matched either way. Many of those are extensions in place, which need no competition.
- Leases with no resolution on file: 4; one of them (FBI, Washington, prospectus PDC-04-WA23) was advertised anyway on 2024-03-08.

### Three worked examples
1. Veterans clinic, Katy, Texas (health). House committee resolution adopted 2024-06-26: https://www.gsa.gov/system/files/FY%202024%20Katy%20TX%20Dept%20of%20Veterans%20Affairs%20OPC%20Lease%20House%20RES.pdf (146,088 net usable square feet; × 1.2 = 175,306). Expressions-of-interest advert 2025-01-10 "Katy OPC 175,306 ANSI/BOMA". Request for lease proposals 2025-06-05, "KATY TX OPC 175,306 ANSI/BOMA 197,219 RSF": https://sam.gov/opp/e8f56db5a2f445e6af2510deecf8e634/view. Lead 344 days; both figures are the prospectus's own.
2. Department of Justice offices, Washington (other). House committee resolution adopted 2023-02-28: https://www.gsa.gov/system/files/FY%202023%20Washington%20DC%20Department%20of%20Justice%20Lease%20House%20RES.pdf. Advertisement 2023-11-08 citing prospectus number PDC-05-WA23: https://sam.gov/opp/f3b9b42ff4b64fbdbad9f7f215197171/view. Lead 253 days.
3. Veterans clinic, Franklin County, Ohio (health). Senate committee resolution adopted 2024-11-20: https://www.gsa.gov/system/files/FY2025-Franklin-County-OH-Departent-of-Veterans-Affairs-Lease-Senate-RES.pdf (84,739 net usable; × 1.2 = 101,687). First advert 2025-09-22 with 101,687. Request for lease proposals 2026-11-09: https://sam.gov/opp/83a6995d3acf462987da47b9b1684e0e/view. Lead 719 days.

### What failed or was not measured
- The prospectus itself (sent to Congress months before the vote) would be an earlier signal, but its publication date cannot be proven: the library carries no dates and the archive captures are late.
- Repair and construction prospectuses (courthouses, border stations, federal buildings) were parsed but not measured: the join would be by building name against a building that also has maintenance tenders every year, so the baseline would swamp it.
- Who can use it: property developers and their builders (the clinics are build-to-suit: the winner builds and leases a 100,000 to 260,000 square foot clinic), not equipment suppliers.

### Files
- /bulk2/runs/prompthack-viran/work/w3-gates-wide/usgsa/pairs.csv (25 pairs: 18 clinics, 7 offices; all 25 tender ends fetched live from the SAM.gov interface today, all 25 resolution PDFs answer 200)
- /bulk2/runs/prompthack-viran/work/w3-gates-wide/usgsa/stats.json, lease_projects2.json (every project with its matched notices), scripts/build_gsa.py (the keep list is in the script)

---

## Detail: United States, Army Corps of Engineers work plan (water)

### What it is
Each spring the United States Army Corps of Engineers publishes its civil works "work plan": a list of every funded project (ports, locks, levees, dams, beach nourishment, municipal water and sewer works) with the money and one line saying what the money will be used for. Some lines announce a purchase in plain words: "Award a construction contract for Phase 2 dredging", "Initiate and complete beach nourishment".

### Where it is public
- The Corps' budget page links one PDF per account; the Construction list is 4 to 5 pages: FY 2023 (113 lines), FY 2024 (116 lines), FY 2025 (26 lines).
- The Corps' own sites refuse automated readers (403 from this machine and from three home connections), so both the reading and the date proof use the Internet Archive copy of each PDF. Signal date = first archive capture: 2023-03-25, 2024-05-18, 2025-05-16 (the PDFs were created 2023-02-27, 2024-05-10 and 2025-05-15, so the true lead is a few days longer).
- Links: http://web.archive.org/web/20230325060136/https://usace.contentdm.oclc.org/utils/getfile/collection/p16021coll6/id/2303 , http://web.archive.org/web/20240518120930/https://usace.contentdm.oclc.org/utils/getfile/collection/p16021coll6/id/2487 , http://web.archive.org/web/20250516023305/https://usace.contentdm.oclc.org/utils/getfile/collection/p16021coll6/id/2548
- Picture of a page: /bulk2/runs/prompthack-viran/work/w3-gates-wide/img/us-army-corps-fy2025-work-plan-construction-page-1.png

### How joined
Tender side: the 57,814 notices of Corps offices in the public SAM.gov extract; a tender is a presolicitation, solicitation or combined notice, counted once per solicitation number at its first notice (15,612 tenders). Sources-sought notices do not count.
- Automatic rule: the tender title contains the project's name as written in the plan (the words before the first comma, or the name in brackets).
- Hand rule for the lines that announce a purchase: the tender names the project and the work that the line says will be awarded or started.

### Numbers
1. Project level, automatic rule. Lines with a usable project name and a full year of tender data on both sides: FY 2024 list 83, FY 2025 list 26.
   - A new tender naming the project in the 12 months after the list: 23 of 83 and 13 of 26, together 36 of 109 (33%).
   - In the 12 months before the list: 22 of 83 and 13 of 26, together 35 of 109 (32%).
   - So the list does not change the odds: these are multi-year projects that buy something every year. NOT EARLY at project level. (FY 2023 list: 29 of 88 after, 13 of 88 before, but the tender extract is thin before 2023, so that before-count is too low to use.)
2. Line level, read by hand. 43 lines in the three lists say a contract will be awarded or construction started (words "award", "initiate construction", "initiate and complete", "new start", "construct").
   - First tender advert for that work after the list: 12 of 43 (28%); 8 of 43 within 12 months, 11 of 43 within 24 months. Leads: 37, 51, 108, 130, 208, 216, 229, 335, 369, 550, 655 and 1,130 days; median 223 days.
   - Advert already out before the list: 5 of 43 (Prado Dam spillway 192 days before, Rough River dam 274, Mount St. Helens crest raise 283, Brunswick Harbor 16, Freeport Harbor 36). These are the largest contracts: the Corps advertises them while the money is still being arranged.
   - No tender by design: 6 of 43 (options on a running contract at Soo, Montgomery and Chickamauga locks; one task order).
   - No tender found under the project's name: 20 of 43 (small municipal water works run by the town, work not yet advertised, or a title the name search misses).
   - Of the 17 lines where a tender was found, 12 came after the list and 5 before.
3. Baseline for the line level: none that is fair. The project-level comparison above is the nearest (33% after against 32% before).

### Verdict
WEAK. As a list of accounts it is good (every funded Corps project with the amount). As timing it works only line by line: a line that names a contract to be awarded was followed by the first advert 12 times and preceded by it 5 times, and the big dam contracts are in the second group.

### Worked examples
- Murrieta Creek, California. Plan line (FY 2024, public 2024-05-18): "Award Construction contract for Phase 2B", $39,334,000. http://web.archive.org/web/20240518120930/https://usace.contentdm.oclc.org/utils/getfile/collection/p16021coll6/id/2487 → presolicitation "Murrieta Creek, Phase 2B: Buried Riprap Bank Protection and Ecosystem Restoration" 2025-04-18, 335 days later. https://sam.gov/opp/e20eddae61244be6bdf60e31c6849b3a/view
- Port of Nome, Alaska. Plan line (FY 2025, public 2025-05-16): "Award a construction contract for Phase 2 dredging", $25,000,000. http://web.archive.org/web/20250516023305/https://usace.contentdm.oclc.org/utils/getfile/collection/p16021coll6/id/2548 → presolicitation "Port of Nome Modification - Phase 2" 2026-11-17, 550 days later. https://sam.gov/opp/b4f0352db0c84e299a293f5562672335/view
- Fort Pierce Beach, Florida. Plan line (FY 2024, public 2024-05-18): "Initiate and complete beach nourishment", $8,367,000 (same FY 2024 link) → presolicitation "Fort Pierce Beach Renourishment 2025, St. Lucie County, Florida" 2024-12-06, 202 days later. https://sam.gov/opp/22e038c04f224c38be3aa13e3a7d09d0/view
- The other way round: Rough River dam, Kentucky. Plan line (FY 2025, public 2025-05-16): "Award Rough River Dam Safety Modification Construction Contract", $283,719,000 → the presolicitation was already out on 2024-08-15, 274 days before the list. Not a pair.

### Pairs and checks
15 pairs written (usace/pairs.csv): the 12 counted lines and 3 further cases outside the count (Lower Cape May Meadows 45 days, James Island 137 days, Absecon Island outfalls 234 days). Correction of 28 Nov 2026, 19:56 UTC, from the full SAM.gov archive: Lower Cape May Meadows had a presolicitation on 2024-02-26, 82 days before the work plan, so it is not a pair and is left out of the merged pairs file (14 kept). All 15 tender ends were fetched from the SAM.gov interface at 18:10 UTC on 28 Nov 2026: 15 of 15 show the same title and posting date (one differs by a day between the extract and the live page). The three archive links answer 200.

### What failed or was not done
- Other accounts of the work plan (operation and maintenance, investigations, Mississippi River) not measured.
- The 20 "not found" lines were searched by project name and by words from the line; they were not searched outside the Corps' own offices, so a tender run by the local sponsor is missed.
- The Corps' own pages could not be read directly (403), so the publication day is the archive capture, not the press release.

### Rule a supplier can act on
Read the Construction work plan the week it comes out and keep only the lines that say "award" or "initiate": about one in four gets its first advert afterwards, typically 7 months later; check SAM.gov at once, because for the largest contracts the advert is already there.

---

## Detail: Denmark, defence purchasing agency's yearly acquisition plan (defence)

### What it is
Every January or February the Danish defence purchasing agency (Forsvarsministeriets Materiel- og Indkøbsstyrelse, FMI) publishes its "Anskaffelsesplan": one line per planned purchase with a project number, the year the tender is planned, the year the contract is planned, one sentence on what will be bought, the product category and a value band (1 to 25 million kroner up to above 1,000 million). The 2024 plan also states the planned procedure (open tender, negotiated, direct award, not decided). The plan says it leaves out purchases whose tender is already running.

### Where it is public
- The agency's own site; the file address changes each year and the old files are gone (404 today), so the reading and the date proof use the Internet Archive copies. Signal date = first archive capture: 2024-02-08 (PDF created 2024-02-07) and 2025-01-23 (PDF created 2025-01-21). Both links answered 200 at 18:22 UTC on 28 Nov 2026.
- 2024 plan (23 pages, 188 lines): http://web.archive.org/web/20240208101145/https://www.fmi.dk/globalassets/fmi/dokumenter/2024/fsv-anskaffelsesplan.pdf
- 2025 plan (19 pages, 172 lines): http://web.archive.org/web/20250123032303/https://www.fmi.dk/globalassets/fmi/dokumenter/2025/fsv-anskaffelsesplan.pdf
- Picture of a page: /bulk2/runs/prompthack-viran/work/w3-gates-wide/img/dk-defence-acquisition-plan-2025-page-06.png

### How joined
Tender side: the agency's 1,193 notices in the TED mirror, of which 273 are contract notices; the first contract notice of each procedure counts. No notice quotes a plan project number (0 of 1,193), so the join is the rule "the agency's first contract notice whose title names the same purchase as the plan line", read by hand line by line (360 plan lines against every contract notice of the agency from February 2023 to November 2026). Doubtful matches were left out (for example a battery-charger line against a tender for soldier battery chargers, a "health services" line against a psychologist tender). Where two plan lines point to one tender the tender is counted once, except the 2025 fuel tender, whose separate lots match two lines.

### Numbers
| | 2024 plan (public 8 Feb 2024) | 2025 plan (public 23 Jan 2025) | Both |
|---|---|---|---|
| Lines | 188 | 172 | 360 |
| Followed by a named tender, none in the year before | 43 (20 within 12 months, 34 within 24) | 37 (26 within 12 months; only 22 months have passed) | 80 (46 within 12 months) |
| Median lead | 428 days | 298 days | 312 days (174.5 days for the 46 within 12 months) |
| Baseline: named tender already out in the 12 months before the plan | 6 | 16 | 22 |
| Lines planned for the plan year | 31 of 107 followed (17 within 12 months) | 31 of 119 (23 within 12 months) | 62 of 226 |
| Lines planned for later years | 12 of 81 (3 within 12 months) | 6 of 53 (3 within 12 months) | 18 of 134 |
| Tender came in the year the plan said | 23 of 43 (16 later, 4 earlier) | 23 of 35 with a year (8 later, 4 earlier) | 46 of 78 |
| Share of the agency's new tender procedures in the next 12 months that the plan had named | 20 of 67 | 26 of 50 | 46 of 117 |

- 2024 plan by stated procedure: lines marked open, restricted, negotiated or mini tender 33 of 117 followed; lines marked direct award, not decided or bought through NATO or another government 10 of 71.
- By part of the plan (both years): land 52 of 207, air 15 of 72, maritime 11 of 71, IT 2 of 10.
- Reading: within 12 months a plan line is followed by a named tender twice as often as it was preceded by one (46 against 22 of 360), and lines planned for the plan year convert four times as often as lines planned for later years (40 of 226 against 6 of 134 within 12 months). A line that never shows up is not proof the purchase was dropped: the plan itself marks direct awards and purchases through NATO's agency or another government, and those lines convert half as often (10 of 71 against 33 of 117). The matched tenders are equipment, clothing, fuel, machines, services and software, not weapon systems.
- The plan names the purchase but slips: one tender in three comes a year or more after the planned year.

### Three worked examples
1. Chaff and flares. 2024 plan, page 12, line DO-M-LU-0597 "RA – Chaff og Flares", tender planned 2024, 50 to 100 million kroner. Public 2024-02-08: http://web.archive.org/web/20240208101145/https://www.fmi.dk/globalassets/fmi/dokumenter/2024/fsv-anskaffelsesplan.pdf . Tender "Chaff & Flares for the Royal Danish Air Force", 2024-06-18: https://ted.europa.eu/en/notice/-/detail/359660-2024 . Lead 131 days.
2. Fuel. 2025 plan, page 5, line XX-M-LA-1622 "Bulk Fuel F54 og F75", 500 to 1,000 million kroner, tender planned 2026. Public 2025-01-23: http://web.archive.org/web/20250123032303/https://www.fmi.dk/globalassets/fmi/dokumenter/2025/fsv-anskaffelsesplan.pdf . Tender "Acquisition of F-35 Jet Fuel, F-54 Automotive Diesel Fuel and F-75/F-76 Naval Fuel", 2025-06-30: https://ted.europa.eu/en/notice/-/detail/419977-2025 . Lead 158 days, a year earlier than the plan said.
3. Protective eyewear. 2025 plan, page 6, line DO-M-LA-1187 "Ballistiske beskyttelsesbriller/fragmentationsbriller", 100 to 500 million kroner, tender planned 2025. Public 2025-01-23 (same file). Tender "Framework Agreement regarding procurement of 5 (five) categories of Operational Eyewear", 2025-12-19: https://ted.europa.eu/en/notice/-/detail/846144-2025 . Lead 330 days.

### What failed or is weak
- No shared number: the plan's project number never appears in a notice, so the join needs a reader (or a model) and cannot be an exact key.
- The 2024 plan line for icebreaking in Smålandsfarvandet looked like a match to a 2024 icebreaking tender; the notice says that water is not part of that tender, and the line's own tender had come out four months before the plan. Not counted.
- 6 lines of the 2024 plan and 16 of the 2025 plan had a matching tender in the year before the plan (re-tenders after a cancelled round, or the next round of a framework): the plan's claim that it leaves out running tenders does not hold for those.
- Sweden's defence purchasing agency publishes the same kind of plan, but only the current edition (April 2026) is online and the archive has no older copy, so it cannot be measured yet. Norway's yearly defence acquisition outlook could not be fetched (the government site refuses this machine and the archive holds only the 2022 pages).

### Files
defplan/dl/dk2024.pdf, dk2025.pdf (archive copies); defplan/dkplans.json (parsed lines); defplan/fmi_notices.json (agency notices from the TED mirror); defplan/scripts/dkplan2.py (parser), build_dk.py (hand matches, counts, pairs); defplan/stats.json; defplan/pairs.csv (63 pairs: each matched line once, at the first plan that named it).

---

## Detail: energy networks (German power lines and hydrogen network, Norwegian grid licences) and Norwegian hospital approvals

All numbers are measured from the files named. Tender side everywhere: TED mirror 2023-01-02 to 2026-11-27, first notice per procedure, kind = competition. A prior information notice does not count as the tender. `pairs.csv` holds 89 pairs (77 different tenders): 72 energy, 17 health; Germany 61, Norway 24, Netherlands 4.

### Summary

| Gate | Signals (n) | Followed by a named tender | Median lead | Baseline | Tender before signal | Verdict |
|---|---|---|---|---|---|---|
| DE power lines: plan documents filed (section 21 NABEG) | 18 | 7 of 18 in 12 months; 10 of 18 later | 227 d (n=10) | equal window before: 0 of 15; after: 5 of 15 | 0 of 18 | Works for TenneT and 50Hertz |
| DE power lines: plan approval decision | 56 | 4 of 56 in 12 months; 8 later | 316 d (n=8) | before: 15 of 53; after: 4 of 53 | 17 of 58 | DEAD as early signal |
| DE power lines: plan approval applied for | 50 | 4 of 50 in 12 months; 8 later | 450 d (n=8) | before: 2 of 49; after: 5 of 49 | 3 of 58 | Too early, thin |
| DE power lines: corridor decision | 6 | 0 of 6 in 12 months | 1,467 d over all years (n=15) | 0 of 6 before | 0 of 8 | Not usable |
| DE hydrogen core network approval | 110 measures | 8 of 110 in 12 months; 14 of 110 in 24 | 309 d (n=14) | 12 months before: 5 of 110 | 5 of 110 | Works for new-build lines of five operators |
| NO hospitals: board approves concept report | 9 | 5 of 9 in 12 months; 9 of 9 in 24 | 306 d | 12 months before: 0 of 8 | earlier design tender in 2 of 9 | Works |
| NO hospitals: state budget loan line | 10 | 4 of 10 in 12 months | 148 d (n=5) | 12 months before: 4 of 10 | 4 of 10 | DEAD as early signal |
| NO grid: NVE licence to regional grid company | 150 | 0 of 150 in 12 months; 2 of 150 later | 624 d (n=8, tender view) | not built: no tender in either window | 3 of 14 named tenders | DEAD in bulk |
| NL: final decisions, national energy projects | hit rate not measured | 4 of 10 checked notices came after | 198 to 610 d (n=4) | not measured | 6 of 10 | Thin, mostly DEAD |
| DE heat networks (BEW funding) | none found | not measured | not measured | not measured | not measured | DEAD on the signal side |

### Gate 1. Germany: Bundesnetzagentur steps per power line section

**What the gate is.** A new extra-high-voltage line is written into federal law as a numbered project. For lines crossing state borders the Bundesnetzagentur says yes twice per section: to a corridor, then to the exact route (plan approval). In between, the grid company files the application (section 19 NABEG) and later the full plan documents (section 21 NABEG).

**Where it is public.**
- The list of projects is at https://www.netzausbau.de/Vorhaben/uebersicht/liste/liste.html; each project has its own page.
- Each page has a table of sections with the quarter of every step, and a dated news list tagged per section and step.
- There is no API; it is plain HTML. I parsed 135 pages: 300 sections on 87 pages and 1,047 news items (806 different).
- Day dates come from the news list on the project page; the item page shows the text but no date.
- State-run sections only have the quarter; I used the last day of the quarter and marked those rows.

**Join.** The contract notice title or lot title names the same line and the same approval section. 32 notices were matched by hand after an automatic sweep; they cover 34 of 164 sections of TenneT, 50Hertz and TransnetBW (47 notice-section links).

**How much buying is visible per project.**
- There are 614 competition procedures: TenneT 357, 50Hertz 207, TransnetBW 48, Amprion 2.
- 82 are qualification systems and 82 more have "framework" in the title. The big cable, converter and civil works packages go through those.
- 143 of 614 (23%) name a line or project (automatic tag, not cleaned by hand).
- Only 32 of 614 (5%) name a specific section: TenneT 22, 50Hertz 10, TransnetBW 0, Amprion 0.
- These 32 buy site supervision, surveying, archaeology, species protection, landscaping, and for 50Hertz the line erection works.

**Numbers** (cohort: 164 sections of the three companies).

| Step | Signals in mirror | With 12 months follow-up | Hit in 12 months | Hit later | Tender already out before | Median lead |
|---|---|---|---|---|---|---|
| Plan documents filed | 18 | 18 | 7 (39%) | 10 | 0 of 18 | 227 d (n=10) |
| Plan approval decision | 58 | 56 | 4 (7%) | 8 | 17 of 58 | 316 d (n=8) |
| Plan approval applied for | 58 | 50 | 4 (8%) | 8 | 3 of 58 | 450 d (n=8) |
| Corridor decision | 8 | 6 | 0 | 1 | 0 of 8 | 1,467 d over all years (n=15) |

Baseline, same sections, equal window before and after the signal (6 to 12 months):
- **Documents filed:** 15 signals; after 5, before 0. By company: TenneT 3 of 5, 50Hertz 2 of 3, TransnetBW 0 of 7.
- **Plan approval:** 53 signals; after 4, before 15. Exact-day decisions only: 23 signals; after 2, before 11.
- **Application:** 49 signals; after 5, before 2.
- **Corridor:** 6 signals; 0 and 0.

Seen from the tender (47 links):
- The documents had been filed before the tender in 24 of 24 cases with a filing date (median 330 days earlier).
- The plan approval came after the tender in 25 of 36 cases with a decision date.

**Reading.** The yes itself is late. TenneT and 50Hertz tender a section's supervision, survey and erection contracts while the regulator is still examining the documents. The step that leads is the filing of the complete plan documents.

**Worked examples.**
1. SuedLink section B2 (TenneT). Documents filed, dated 2023-09-29: https://www.netzausbau.de/SharedDocs/Textbausteine/DE/RSS/2023/V0304-84_21erUnterlagen_B2.html. Site supervision tender, 2024-01-12: https://ted.europa.eu/en/notice/-/detail/23651-2024. Lead 105 days. Plan approval came 2025-02-26, 411 days after the tender.
2. Netzanbindung Südharz, section South (50Hertz). Documents filed, listed 2023-12-31: https://www.netzausbau.de/SharedDocs/Textbausteine/DE/RSS/2024/V44-17-21erUnterlagen_Sued.html. The item sits in the 2024 folder, so it may have gone online a few days later. Line erection tender, 2024-03-21: https://ted.europa.eu/en/notice/-/detail/171035-2024. Lead 81 days. Approval came 2025-03-18.
3. SuedOstLink section D1 (TenneT), the rarer case where the approval leads. Approval notice, 2025-07-25: https://www.netzausbau.de/SharedDocs/Textbausteine/DE/RSS/2025/V0505a-82-D1_PFabgeschlossen.html. Species protection tender, 2025-11-07: https://ted.europa.eu/en/notice/-/detail/741199-2025. Lead 105 days.

**What failed.**
- Plan approval as an early signal: DEAD. The tender comes first about four times as often (15 against 4).
- Corridor decision: not usable, about four years early.
- Amprion: DEAD. 113 sections on netzausbau.de, 2 competition notices in almost four years.
- TransnetBW at section level: DEAD. Its notices name SuedLink only as a whole, or are qualification systems.

**Rule.** When the Bundesnetzagentur posts that the plan documents for a TenneT or 50Hertz section are filed, expect that section's supervision, survey, archaeology or line erection tender in about 3 to 9 months. Do not wait for the plan approval.

### Gate 2. Germany: Bundesnetzagentur approval of the hydrogen core network

**What the gate is.** The gas transmission operators applied jointly for a national hydrogen pipeline network. The Bundesnetzagentur approved it on 2024-10-22: 9,040 km, 18.9 billion euro, each line a numbered measure with a responsible operator.

**Where it is public.**
- Page: https://www.bundesnetzagentur.de/DE/Fachthemen/ElektrizitaetundGas/Wasserstoff/Kernnetz/start.html (200, approval date stated).
- Approval PDF with all measure IDs, dated 22.10.2024: https://www.bundesnetzagentur.de/DE/Fachthemen/ElektrizitaetundGas/Wasserstoff/_DL/Genehmigung.pdf?__blob=publicationFile.
- Excel annexes on the same page give ID, name, operator, start and end place, length and planned commissioning date. I used new-build lines (annex 3), conversions (annex 4) and third-party lines (annex 2).
- The draft list was already public on 2023-11-15 and the application on 2024-07-22. The approval is the yes; the list is an earlier hint.

**Join.** The notice names the line by both end places of an approved measure of the same operator, or cites the measure ID. Three notices cite the ID outright, for example "Antrags-ID KLN008-01". The map was checked by hand: 14 measures, 24 notices after the approval. Three joins are weaker and flagged in the note column: Achim–Lehringen against measure Achim–Luttum, and two H2@Hochrhein notices.

**Cohort.** 304 listed measures. 112 belong to the seven operators that publish notices: GASCADE, ONTRAS, Gasunie Deutschland, bayernets, terranets bw, Creos, badenovaNETZE. Two of those were rejected in the approval, leaving 110. All have 25 months of follow-up.

**Numbers.**
- Named tender within 12 months: 8 of 110 (7%). Within 24 months: 14 of 110 (13%); 13 without the weak Achim join.
- New-build lines: 6 of 33 within 12 months, 12 of 33 within 24.
- New-build lines planned in service by 2028: 9 of 18.
- Conversions of existing gas pipes: 2 of 77.
- Median lead to the first named tender: 309 days (n=14; range 237 to 555).
- First tenders are planning-approval documents, geotechnical surveys and expert services. Main construction lots came at 470 to 616 days.
- Baseline: 5 of 110 had a named tender in the 12 months before the approval. Three of those are the terranets gas pipeline SEL, built first for gas. Without them: 2 before, 8 after.
- Per operator within 24 months: Creos 4 of 5, GASCADE 3 of 23, ONTRAS 3 of 31, Gasunie Deutschland 2 of 32, bayernets 1 of 13, badenovaNETZE 1 of 2, terranets bw 0 of 4.

**Caveat.** Matching used the title, the first 600 characters of the description and a full-text search for measure IDs. Some named tenders may be missed.

**Worked examples.**
1. Measure KLN008-01 Rostock–Wrangelsburg (GASCADE), approved 2024-10-22 (PDF above). Geotechnical survey, 2025-07-10: https://ted.europa.eu/en/notice/-/detail/448630-2025 (+261 days). Pipeline construction lot 1, 2026-06-30: https://ted.europa.eu/en/notice/-/detail/446050-2026 (+616 days).
2. Measure KLN063-01 Salzgitter–Wefensleben (ONTRAS). Expert services, 2025-11-05: https://ted.europa.eu/en/notice/-/detail/731007-2025 (+379 days). Civil and pipeline works, 2026-06-01: https://ted.europa.eu/en/notice/-/detail/374364-2026 (+587 days).
3. Measure KLN023-01 Peine–Hallendorf (Gasunie Deutschland). General contractor works, 2026-04-30: https://ted.europa.eu/en/notice/-/detail/299439-2026 (+555 days).

**What failed.**
- Open Grid Europe, Thyssengas, Nowega, GTG Nord, Ferngas and Fluxys: DEAD. They have no notices in the mirror, so 192 of 304 measures cannot be followed. This includes 60 measures with no named operator and the city gas networks, which were not searched.
- Conversions: DEAD (2 of 77).

**Rule.** Take the approved list, keep new-build lines of GASCADE, ONTRAS, Gasunie Deutschland, bayernets and Creos due by 2028, and expect survey and planning tenders about 8 to 13 months after approval and pipe and construction lots at 16 to 20 months.

### Gate 3. Norway: hospital buildings, board approval against the state budget loan line

**What the gates are.** A health trust's building project needs two yeses. First the regional health authority board approves the concept report and asks the ministry for a loan. Then the state budget carries a loan line for the named project. The buyer is Sykehusbygg HF, sometimes Sykehusinnkjøp HF or the trust.

**Where it is public.**
- Board papers are PDFs on helse-sorost.no, helse-vest.no, helse-nord.no and helse-midt.no, with case number and meeting date on page 1. There is no API.
- Helse Sør-Øst also publishes a four-monthly report on regional building projects that lists them by phase.
- Loan lines are in the health ministry's budget proposal and the parliamentary committee report (PDF on stortinget.no). regjeringen.no returned 403, so the dated pages used are health authority, trust and broadcaster news items.
- Loan promises are often announced days or weeks before budget day.

**Join.** The notice title names the same hospital building project.

**Board step (n=9 projects, first named competition notice after the approval).**

| Project | Board date | First named tender | Lead |
|---|---|---|---|
| Akuttbygg Kristiansand | 2023-11-22 | 518494-2024 | +281 |
| Kalnes radiation and somatic building | 2024-12-19 | 154209-2025 (turnkey 589761-2025 at +265) | +81 |
| Ahus cancer and somatic building | 2024-12-19 | 585245-2025 | +263 |
| Sunnaas stage 3 | 2024-06-21 | 69121-2026 | +588 |
| Mjøssykehuset | 2025-04-10 (news date) | 688251-2026 | +544 |
| Årstadhuset | 2024-01-10 | 816419-2025 | +699 |
| Nye SUS stage 2, first phase | 2024-01-10 | 683543-2024 | +306 |
| Nye UNN Åsgård | 2022-12-14 | 762102-2024 | +729 |
| Senter for psykisk helse Øya | 2025-11-21 (news date) | 51433-2026 | +63 |

- Within 12 months: 5 of 9. Within 24 months: 9 of 9. Median 306 days.
- Baseline: 0 of 8 had a named tender in the 12 months before the approval. Åsgård's window predates the mirror.
- Earlier named design tenders existed in 2 of 9 (Kalnes 2023, Øya 2023 from a paused round).
- The cohort is hand-built from the last three budgets' loan lines, not a full register. Younger approvals without a tender yet are not in it, so the hit rate is an upper reading.
- The Åsgård 2022 date was not fetched live (56 MB file). The pair written for it uses the board's 2024-11-27 go-ahead for the pre-project instead (+15 days).

**Loan line (n=10 in three budgets).**
- Turnkey tender already out before the promise: 4 of 10. Kristiansand 34 days, Kalnes 35, Ahus 37, Åsgård 239.
- First named tender within 12 months after: 4 of 10 (Nye SUS +41, Sunnaas +107, Ålesund +148, Mjøssykehuset +356). The Ålesund one is only a moving-services framework; without it 3 of 10.
- Later: 1 (Årstadhuset +428). None: 1 (Ila).
- Median of the five positive leads: 148 days.
- Baseline: 4 of 10 had the named tender in the 12 months before and 4 of 10 after, so no lift.
- Budget days 2023-10-06 and 2024-10-07 were not fetched live; those rows are not in the pairs.

**Reading.** The board's concept approval is the early gate. Sykehusbygg publishes the turnkey tender with a funding reservation between the board decision and the loan line.

**Worked examples.**
1. Kalnes: board case 143-2024, 2024-12-19 (PDF in summary item 9) → turnkey tender 2025-09-10, https://ted.europa.eu/en/notice/-/detail/589761-2025. Lead 265 days; loan line 2025-10-15.
2. Kristiansand: board case 134-2023, 2023-11-22, https://www.helse-sorost.no/4ac408/siteassets/documents/styret/styremoter/2023/1122/134-2023-sorlandet-sykehus-hf---konseptfase-for-akuttbygg-kristiansand.pdf → turnkey tender 2024-08-29, https://ted.europa.eu/en/notice/-/detail/518494-2024. Lead 281 days; loan promise 2024-10-02.
3. Sunnaas, where the loan line does lead: budget news 2025-10-15, https://www.helse-sorost.no/nyheter/fire-nye-byggeprosjekter-i-helse-sor-ost--pa-statsbudsjettet/ → turnkey tender 2026-01-30, https://ted.europa.eu/en/notice/-/detail/69121-2026. Lead 107 days; 588 days from the board step of 2024-06-21.

**Rule.** When a regional health authority board approves a concept report and asks for a loan, expect the design or turnkey tender from Sykehusbygg HF within 3 to 10 months for Helse Sør-Øst projects and within two years elsewhere. Do not wait for the budget.

### Gate 4. Norway: NVE licence to regional grid companies

**What and where.** NVE grants the licence for every regional grid line and station. NVE has an open JSON list: https://www.nve.no/umbraco/api/license/getall?filterText=&type=A-1&pageNumber=1&pageSize=20000.
- It returns 1,678 grid cases with title, applicant, municipality, stage and date; 1,237 are "licence granted".
- Case pages are at https://www.nve.no/konsesjon/konsesjonssaker/konsesjonssak?id=<id>&type=A-1.
- NVE also runs a dated licence news list at https://www.nve.no/nytt-fra-nve/nyheter-konsesjon/, but it covers only a selection.
- The list's date is the latest decision. An amended licence overwrites the first date: the Tysse case shows 2026-04-28 though the licence dates from 2023-07-10.

**Tender side.**
- There are 90 first-notice competition procedures from 15 regional grid companies.
- 15 name a grid project: Fagne 9, BKK 4, Indre Hordaland Kraftnett 1, Elinett 1 (not checked against NVE).
- Elvia, Lnett, Arva and Tensio publish only frameworks, IT, vehicles and insurance. Glitre Nett, Lede, Linja and Mellom have no competition notices at all.

**Numbers.**
- 150 licences went to 25 regional grid companies between 2023-01-02 and 2025-11-27 (Elvia 60, Glitre Nett 13, Arva 11, Lnett 11 and others).
- Followed by a project-named competition notice within 12 months: 0 of 150. Later: 2 of 150 (BKK Øygarden, Indre Hordaland Kraftnett Ulvik).
- For the three companies that publish project notices: 11 licences, 0 within 12 months, 2 later.
- Seen from the 14 checked notices: licence before the tender in 8, tender before the licence in 3, no licence case found in 3.
- Leads where the licence came first: 54 to 1,574 days, median 624 (n=8).
- Baseline: not built, because no licence had a named tender within 12 months on either side.

**Worked examples.**
1. BKK Øygarden: NVE news 2024-09-30, https://www.nve.no/nytt-fra-nve/nyheter-konsesjon/statnett-faar-loeyve-til-aa-byggje-oeygarden-transformatorstasjon-utanfor-bergen/ → turnkey tender 2026-06-30, https://ted.europa.eu/en/notice/-/detail/448421-2026. Lead 638 days.
2. Ulvik transformer station: licence 2024-05-13, https://www.nve.no/konsesjon/konsesjonssaker/konsesjonssak?id=11915&type=A-1 → transformer tender 2025-10-16, https://ted.europa.eu/en/notice/-/detail/679781-2025. Lead 521 days.
3. Counter-example, Fagne Fitjar–Tysnes: prequalification 2026-02-03, https://ted.europa.eu/en/notice/-/detail/77161-2026, came 98 days before the licence of 2026-05-12, https://www.nve.no/konsesjon/konsesjonssaker/konsesjonssak?id=20419&type=A-1.

**Verdict.** DEAD as a bulk gate. Most regional grid companies publish nothing per project, and where they do the lead is one and a half to four years or the tender comes first. For BKK Øygarden the detail plan approval (2025-07-07) sat about 11 months before the tenders; that step was not measured in bulk.

**Rule.** Only for Fagne and BKK: read the licence as "this project will be bought in the next one to three years", nothing sharper.

### Gate 5. Netherlands: final decisions for national energy projects

**What and where.** For national energy projects the ministry coordinates the siting plan and all permits. Each project has a page with a dated history at https://energietransitie.nl/energieprojecten/overzicht (204 project links, no API). The dates were read from the page history, written after the fact; the official gazette notices were not fetched.

**Tender side.**
- TenneT TSO B.V. and Gasunie have 240 first-notice competition procedures; 29 are qualification systems.
- 24 (10%) name a project.
- Line and station works run through qualification systems (line stringing, civil works for large line projects, substations, cables, 2GW converter stations), so the works are not visible per project.

**Numbers.** Ten project-named notices were checked against their project page.
- Four came after the final decision:
  - Zuid-West 380 kV Oost logistics, +610 days from the siting plan of 2022-07-12.
  - Zuid-West 380 kV Oost insulators, +198 days from the implementation decisions on display from 2024-06-01.
  - Zuid-West 380 kV Oost road plates, +306 days from the same decisions.
  - Nederwiek 2 land station site preparation, +509 days from the final decisions of 2024-05-02.
- Six came before any final decision: two ordnance surveys, Veerse Meer monitoring, Krimpen–Beverwijk logistics, Nederwiek 3 land station site preparation, Hystock construction.
- Hit rate per signal: not measured. The other 14 named notices were not checked.

**Worked examples.**
1. https://energietransitie.nl/energieprojecten/hoogspanningsverbinding-380-kv-zuid-west-oost (decisions on display from 2024-06-01) → https://ted.europa.eu/en/notice/-/detail/768796-2024 (2024-12-16, +198).
2. Same page (siting plan 2022-07-12) → https://ted.europa.eu/en/notice/-/detail/151887-2024 (2024-03-13, +610).
3. https://energietransitie.nl/energieprojecten/net-op-zee-nederwiek-2 (final decisions 2024-05-02) → https://ted.europa.eu/en/notice/-/detail/621072-2025 (2025-09-23, +509).

**Verdict.** Thin and mostly DEAD on the tender side. Gasunie and Hynetwork were not measured per project.

### Gate 6. Germany: heat network funding (BEW)

DEAD on the signal side as far as checked. The BAFA programme page (fetched 2026-11-28, 200) offers only forms and calculation tools, and one web search found no dated list of funded networks. Hit rate, lead and baseline: not measured. The hydrogen core network (Gate 2) is the part of this candidate that has a public dated list.

### Notes on method

- A pair is a signal page fetched live (HTTP 200) with the date and object seen, and a first competition notice in the TED mirror on a later date. How each signal date is known is in the `signal_url_status` and `note` columns.
- German power line pairs keep leads up to 1,095 days.
- Pairs exist for the plan approval and application steps even though those gates are weak: they are the minority of sections where the signal did come first.
- Some pairs share a tender: one tender can follow both the board step and the loan line, and one notice can cover several hydrogen measures (one row per notice).

---

## Detail: United States, homeland security forecast of planned contracts

Last updated 2026-11-28 18:50 UTC. Every number below is counted by usfc/scripts/match2.py and build_usfc.py; nothing is estimated.

### What the gate is
Federal law makes every large agency publish a forecast of the contracts it plans to offer. The Department of Homeland Security kept its forecast in one open system: one line per planned contract with the component (Coast Guard, Customs and Border Protection, the emergency management agency and so on), a title, a description, the industry code, a value band, the contract type, and the date on which the solicitation is planned. The planner inside the agency has said "we will buy this, about then". A supplier who reads the line knows the purchase months before the solicitation exists.

### Where it is public and how it is dated
- The live system answered at https://apfs-cloud.dhs.gov/api/forecast/ (open JSON, no key). It was retired on 5 November 2026 and now shows a notice, so the measurement uses six copies kept by the Internet Archive: 2023-04-22, 2023-08-07, 2024-05-30, 2024-07-26, 2025-05-23 and 2025-06-11, for example http://web.archive.org/web/20240530010339/https://apfs-cloud.dhs.gov/api/forecast/ . All six answered 200 at 18:43 UTC.
- 3,817 different forecast lines (by forecast number) are in the six copies. Contact fields were dropped on loading and are in no output.
- Signal date = the date of the first archived copy that shows the line. This is conservative: the line's own "published" date is a median 40 days earlier, but only the archive proves what the public could see.

### Tender side
SAM.gov public extract of contract opportunities (table us/out/sam_all_slim.parquet), notices of the Department of Homeland Security, types Presolicitation, Solicitation and Combined Synopsis/Solicitation, first notice per solicitation number. All 206 tender ends of the pairs were fetched live from SAM.gov on 2026-11-28 (title and posted date seen, date within one day).

### Gate A. Coast Guard cutter repairs (dry dock and dockside availabilities)
Join, one sentence: same Coast Guard cutter name, same availability type (dry dock or dockside) and same fiscal year in the forecast line and in the Coast Guard solicitation title. Example: forecast "USCGC William Flores FY25 Dry Dock", solicitation "DRYDOCK: USCGC WILLIAM FLORES DRYDOCK FY25". The same repair often appears under several forecast numbers, so lines are counted once per cutter, type and year.

| Measure | Count |
|---|---|
| Forecast lines (cutter, type, fiscal year) | 274 |
| Followed by the solicitation after the signal date | 105 (104 within 12 months) |
| Solicitation already out on the signal date | 18 |
| No solicitation with that cutter, type and year | 151 |
| Median lead, signal date to solicitation | 186 days |
| Lines whose announced date was still ahead on the signal date | 223: 99 followed, 6 already out |
| Lines whose announced date had already passed | 51: 6 followed, 12 already out |
| By fiscal year (lines: followed / already out) | FY23 35: 5 / 6; FY24 104: 43 / 3; FY25 57: 24 / 8; FY26 77: 33 / 1 |
| Real date minus announced date | median +27 days; 77 of 105 later than announced; 41 of 105 within 30 days; 79 of 105 within 90 days |
| Value bands of the 105 | USD 1 to 2 million 49; 0.5 to 1 million 24; 2 to 5 million 18; 0.25 to 0.5 million 8; 5 to 10 million 4; larger 2 |

Baselines.
- Already out: 18 of 274 against 105 of 274 after. For lines with a future announced date 6 of 223 against 99 of 223.
- Placebo year: take the same cutter and repair type but the neighbouring fiscal year that the forecast did not list. A solicitation with that year exists for 21 of 281 such placebo keys, against 112 of 238 for the forecast years (FY24 to FY26). The forecast line, not the mere existence of the cutter, predicts the solicitation.
- Coverage from the tender side: of 207 Coast Guard cutter repair solicitations with a cutter, type and year in the title (May 2023 to June 2026), 113 had been named in an earlier archived forecast copy.
- Of the 151 lines with no solicitation, 21 have a solicitation of the same cutter and type near the announced date whose title omits the year (3 more were already out). They are not counted and not in the pairs file.

Why 151 lines have no match: the fiscal year 2023 lines were mostly already tendered or dropped when the first copy was taken (35 lines, 5 followed); the archive has only six copies, so a line can appear and be tendered between two copies; titles without a year; and repairs that were cancelled or moved to another year (not measured which).

Verdict: WORKS. A ship repair yard that reads the forecast knows four in ten of these jobs about six months ahead, with the date right to within three months in 79 of 105 cases.

Picture: /bulk2/runs/prompthack-viran/work/w3-gates-wide/img/us-dhs-forecast-cutter-announced-vs-real-date.png (how far the real solicitation date was from the announced one).

### Gate B. All other forecast lines (IT, construction, services, aircraft and boat parts)
Join: same component of the department, and the solicitation title names the same requirement as the forecast line. A script proposes matches (at least two shared title words including a rare one, most of both titles covered, and two rare words or the same industry code); every proposed match after the signal date was read by hand.

| Measure | Count |
|---|---|
| Forecast lines (unique component and title, cutter repairs excluded) | 3,174 |
| Automatic rule: solicitation within 24 months after / within 12 months before / none | 133 / 68 / 2,973 |
| The 133 read by hand | 101 kept; 24 dropped as wrong or doubtful; 7 dropped as the same requirement forecast twice; 1 dropped because two lines pointed at one solicitation |
| Kept, within 12 months | 85 of 101 |
| Median lead (101) | 149 days |
| Real date minus announced date (101) | median +103 days; 92 of 101 later than announced; 45 of 101 within 90 days |
| Lines whose announced date was still ahead (1,614) | automatic: 77 after, 21 before; kept after hand reading: 60 |
| Lines for a new contract of its own (1,235) | 78 kept; automatic "before" 49 |
| Lines that are orders on an existing contract vehicle (1,939) | 23 kept; automatic "before" 19 |
| Kept, by component | Coast Guard 62, Customs and Border Protection 10, headquarters 9, emergency management 7, immigration enforcement 4, transportation security 3, Secret Service 3, training centers 2, citizenship services 1 |

The 68 "before" matches were not read by hand, so 68 is an upper bound for the baseline; the after count fell from 133 to 101 on reading.

What was dropped by hand, as examples: "IT Market Place Order #14" matched to "Order #31" (a different order); a roof replacement matched to a fibre installation at the same centre; guard services matched to another state; construction inspection services matched to the construction solicitation itself; matches to a request for information, a draft solicitation or an option notice (not a tender).

Verdict: WEAK by title. The forecast is real and early (median 149 days), but only 101 of 3,174 lines can be tied to a SAM.gov solicitation by title: orders on existing contract vehicles are not advertised on SAM.gov at all (23 of 1,939), and titles change between forecast and solicitation. Dates slip more than for ship repairs (median 103 days late). The forecast line is better used directly as the lead than as a predictor of a SAM.gov notice.

### Three worked examples, both ends linked
1. Cutter William Flores, dry dock, fiscal year 2025, USD 2 to 5 million. Forecast line F2024066033 seen in the copy of 2024-07-26, announced solicitation date 2025-01-16: http://web.archive.org/web/20240726154739/https://apfs-cloud.dhs.gov/api/forecast/ → solicitation "DRYDOCK: USCGC WILLIAM FLORES DRYDOCK FY25" posted 2025-01-21, 179 days later and 5 days after the announced date: https://sam.gov/opp/e8d4ad3ee9c54449ac1e2c0ba540a88e/view
2. Cutter Isaac Mayo, dockside, fiscal year 2024. Forecast line F2023061602 seen in the copy of 2023-04-22, announced date 2024-04-25: http://web.archive.org/web/20230422123109/https://apfs-cloud.dhs.gov/api/forecast/ → solicitation "USCGC ISAAC MAYO DOCKSIDE REPAIR FY24" posted 2024-05-16, 390 days later and 21 days after the announced date: https://sam.gov/opp/3436a2761dcd4ef685f02396b167dbd1/view
3. A new boat class, USD 50 to 100 million. Forecast line "Special Purpose Craft - Heavy Weather II (SPC-HWX II)" seen in the copy of 2024-05-30, announced date 2024-10-07: http://web.archive.org/web/20240530010339/https://apfs-cloud.dhs.gov/api/forecast/ → solicitation "Special Purpose Craft - Heavy Weather 2nd Generation (SPC-HWX II)" posted 2024-12-10, 194 days later: https://sam.gov/opp/20b9db431d4148a4b7d012732c8bf972/view
Also: FEMA "Accessible Travel Trailers" (USD 50 to 100 million), copy of 2024-07-26 → solicitation 2024-09-12, 48 days: https://sam.gov/opp/ce87ae5855294f2c865d47200b56b069/view ; "Card Personalization System Technology Refreshment" (citizenship services, IT), copy of 2023-08-07 → 2024-09-17, 407 days: https://sam.gov/opp/2f1c1fe7032145d7836fc3e4e012c600/view

### What failed
- A first matcher on shared title words alone matched generic words ("dry dock", "spare parts", "FY") and was thrown away.
- Orders on existing contract vehicles: 1,939 of the 3,174 other lines. They never become a SAM.gov solicitation, so on SAM.gov the gate is blind to them.
- The live forecast was retired on 5 November 2026, so the gate now lives in the department's replacement system (not examined) and in the forecasts of other agencies (measured by a sister lane).
- The archive kept only six copies in three years, so signal dates are late by up to several months and lines that came and went between copies are missing.

### Rule a supplier can act on
Read the agency's forecast every week and keep each line with its announced solicitation date. For repeating, named work (a named ship, a named building) expect the solicitation within about a month of the announced date; for everything else expect it about three months late.

### Files
usfc/dl/ (six archived copies), usfc/apfs_records.json (3,817 lines, no contact fields), usfc/cutter.json, usfc/general.json, usfc/hand_drops.json (the hand reading), usfc/stats.json, usfc/live_cache.json (SAM.gov live answers: date and title only), usfc/pairs.csv (206 pairs: 105 cutter repairs, 101 other requirements; sectors defence 139, other 43, IT 10, construction 7, education 3, vehicles 3, water 1), scripts in usfc/scripts/.

---

## Detail: the lender's project list (European Investment Bank)

**What the trace is.** Before a public body can sign a large loan, the European Investment Bank publishes the project on its project list on the day the appraisal starts ("release date"), then the date of the board approval and of the signature. The page names the promoter (the buyer), the object, the cost and says whether EU tender rules apply.

**Where it is public.** https://www.eib.org/en/projects/all/<project number>. The list behind it was read on 28 Nov 2026: 2,719 projects released 2021 to 2026, of which 538 in Finland, Sweden, Denmark, Estonia, Germany, the Netherlands and Norway. 99 of the 538 have a procurement note that points at the EU tender directives (Germany 50, Finland 20, Netherlands 12, Estonia 8, Sweden 7, Norway 1, Denmark 1).

**How joined.** One sentence: the tender is the first contract notice of the promoter named on the lender page whose title names the object the page says the loan pays for. 35 of the 99 projects have a promoter that is one identifiable buyer in the TED mirror (2023 onwards) and a release date from October 2022; every candidate notice of those buyers was read by hand.

**Numbers.**
- 13 of the 35 are programme loans with no named object (a city's schools, a water company's four-year plan). The buyer tenders every month before and after, so nothing can be counted: NOT MEASURABLE.
- 22 of the 35 name an object. First works or supply tender for that object:
  - after the release date, none before: **4 of 22** (158, 161, 353 and 515 days; median 257 days; 3 of the 4 within 12 months);
  - already advertised or awarded before the release date: **12 of 22** (Hannover electric bus depots, Hamburg underground trains, Schleswig-Holstein trains, Bavarian tilting-train network, Berlin bus depots, Frankfurt airport terminal 3, Cologne Rhine culvert, Esbjerg channel deepening, Helsinki Laakso hospital, Helsinki Crown Bridges, Stockholm sewage plant, Helsinki vocational campus Roihupelto);
  - no tender naming the object in the mirror at all: **6 of 22** (trains and trams ordered before 2023, or works not yet tendered).
- The three steps compared on the 4 pairs: tender 158, 161, 353, 515 days after the release; 54, 79, 252, 418 days after the board approval; -3, 0, 183, 409 days after the signature. Two of the four tenders came out at or before the signature, so the signature is not a lead at all.

**Verdict: NOT EARLY for most.** The lender is asked when the project is mature: in 12 of 22 projects the tender was already out. Where it does lead, it is for a later part of a project that the page names in advance (the third school campus of three, the works after the design, the quay after the fairway).

**Worked examples (both ends fetched on 28 Nov 2026).**
1. Baden-Württemberg battery trains: released 2023-07-06, https://www.eib.org/en/projects/all/20220670 → contract notice of the state rolling stock body for the supply of battery electric trainsets, 2023-12-11, https://ted.europa.eu/en/notice/-/detail/749100-2023 (158 days; 3 days before the loan was signed).
2. Port of Gothenburg, Skandiaporten quay: released 2025-06-12, https://www.eib.org/en/projects/all/20240169 → "Skandiaporten – muddring vid kaj", 2025-11-20, https://ted.europa.eu/en/notice/-/detail/772240-2025 (161 days; the day the loan was signed). The state maritime agency had advertised the fairway dredging of the same project on 2024-11-25, before the release.
3. Tuusula school campuses: released 2024-06-03, https://www.eib.org/en/projects/all/20230578 → Lahela school, day-care and youth centre, 2025-05-22, https://ted.europa.eu/en/notice/-/detail/330358-2025 (353 days). The other two campuses on the page (Riihikallio, Rykmentinpuisto) were awarded before the release.
4. Kiel district heating: released 2024-09-05, https://www.eib.org/en/projects/all/20230887 → building the large heat pump, 2026-02-02, https://ted.europa.eu/en/notice/-/detail/74344-2026 (515 days). The design tender for the heat pumps was out 405 days before the release.

**What failed.** Programme loans (13 of 35) cannot be measured. Rolling stock is bought before the lender is asked (Cologne suburban trains: the buyer's own loan competition was on TED 130 days before the lender page; Hamburg, Schleswig-Holstein, Bavaria the same). Big single works (hospital, bridge tramway, airport terminal, sewage plant) were under contract. The mirror starts in January 2023, so "before" is undercounted for 2023 releases.

**Files.** lender/eib_list.json, lender/eib_projects.json, lender/cand.json (candidates per project), lender/kw.json (object-name search over all buyers), lender/scripts/, lender/pairs.csv (4 pairs).

---

## Detail: buyers' own tender calendars (Rijkswaterstaat, Dutch state buildings, Trafikverket, Norwegian medicines and roads)

**What this step is.** Before a tender, the buyer's own procurement planners put the purchase on a published calendar with a planned date. The "yes" is the planning department's. A line counts from the first dated copy that shows it. The tender side is the buyer's first contract notice on TED (mirror covers 2023-01-02 to 2026-11-27). Purchases below the EU threshold never reach TED, so every hit rate is a lower bound.

### Gate 1. Netherlands, Rijkswaterstaat "Inkoopplanning" (roads and water)

- **Where and how dated:** edition pages on open.rijkswaterstaat.nl, each with six PDFs and one xlsx. Signal date is the HTTP Last-Modified of the xlsx: 2023-12-21, 2025-03-20, 2025-07-03 (and 2025-12-01, too young). The June 2023 and 2024 editions are gone, so leads are a lower bound.
- **Join:** the 8-digit case number ("Zaak ID") in the line starts the title of the contract notice. All 91 matches were read; none dropped.
- **Hit rate:** 224 lines with a case number; 75 followed ever, 58 within 12 months; 6 already tendered in the 12 months before.
- **Lead:** median 210 days (183 for those within 12 months).
- **By edition (followed ever / within 12 months / tendered before):**

| Edition | Lines | Ever | Within 12 m | Before |
|---|---|---|---|---|
| Dec 2023 | 97 | 34 | 22 | 1 |
| Mar 2025 (new lines) | 84 | 31 | 29 | 3 |
| Jun 2025 (new lines) | 43 | 10 | 7 | 2 |

- **By procedure:** European 143 → 55 within 12 months (70 ever). Private or direct 19 → 0. Framework call-off or blank 61 → 5 ever.
- **By the buyer's certainty label (within 12 months):** "fairly sure" 29 of 72; "likely" 21 of 67; "unsure" 5 of 41; "sure" 3 of 30.
- **Date accuracy (74 followed lines with a quarter):** 33 inside the announced quarter, 38 later, 3 earlier. The late ones are a median 68 days past quarter end.
- **Coverage:** the calendar had named 23 of 109, 38 of 98 and 34 of 89 of the buyer's new contract-notice procedures in the following 12 months.
- **Not measured:** sheets without case numbers (operations, knowledge).
- **Examples:**
  - Gerrit Krolbrug, case 31164072, planned Q3 2024: https://open.rijkswaterstaat.nl/overige-publicaties/2023/inkoopplanning-rijkswaterstaat-december/ (2023-12-21) → https://ted.europa.eu/en/notice/-/detail/625702-2025 (2025-09-24), 643 days.
  - Road salt logistics, case 31179710, planned Q2 2024: same edition → https://ted.europa.eu/en/notice/-/detail/421522-2024 (2024-07-15), 207 days, 15 days after the quarter.
  - Van Brienenoordbrug contract 1, case 31205558, planned Q2 2025: https://open.rijkswaterstaat.nl/overige-publicaties/2025/inkoopplanning-rijkswaterstaat-maart/ (2025-03-20) → https://ted.europa.eu/en/notice/-/detail/556934-2025 (2025-08-26), 159 days.
- **Supplier rule:** when a line shows a European procedure and the label "fairly sure" or "likely", watch for the same case number at the start of a TED title, in the announced quarter or about two months after.

### Gate 2. Netherlands, Rijksvastgoedbedrijf "Inkoopplanning" (state buildings, incl. defence estates)

- **Where and how dated:** half-yearly PDF on rijksvastgoedbedrijf.nl. Signal date is the HTTP Last-Modified of the PDF: 2023-10-16, 2024-03-25, 2024-11-15, 2025-03-26. The March 2023 edition has no project numbers and was not measured.
- **Join:** the project number in the line starts the title of the contract notice. Every title was read to confirm the same stage (works, design or supervision).
- **Hand reading:** the automatic rule gave 66 lines with a later notice. Reading moved 8 out (the notice was for another stage) and added 6 by name (notice carried no or another number).
- **Hit rate:** 133 lines (project number plus stage); 64 followed ever, 38 within 12 months; 5 same purchase tendered in the 12 months before. Raw rule, any stage: 42 after vs 12 before.
- **Lead:** median 315 days (109 for those within 12 months).
- **Already out:** 16 further lines in the Oct 2023 edition were printed with a past publication date.
- **By edition:**

| Edition | Lines | Ever | Within 12 m | Before |
|---|---|---|---|---|
| Oct 2023 | 52 | 28 | 9 | 0 |
| Mar 2024 | 32 | 18 | 15 | 3 |
| Oct 2024 | 17 | 6 | 4 | 2 |
| Mar 2025 | 32 | 12 | 10 | 0 |

- **By procedure:** European 85 → 30 within 12 months (50 ever). National 34 → 5 (9 ever).
- **By user:** Ministry of Defence 53 → 13 (21 ever). Civil 80 → 25 (43 ever).
- **By certainty label** (printed only from Oct 2024; lines as printed in those two editions): "sure" or "fairly sure" 20 of 36 within 12 months; "likely" or "unsure" 11 of 57.
- **Date accuracy (58 followed lines with a quarter):** 19 inside the quarter, 35 later, 4 earlier. Median 69 days after quarter end; the late ones a median 246 days.
- **Coverage:** 14 of 53, 29 of 59, 25 of 67 and 35 of 62 of the buyer's new contract-notice procedures in the following 12 months carried a project number the edition had listed.
- **Examples:**
  - Technology Center Land, Leusden (defence), project 22620, planned 2024 Q4: https://www.rijksvastgoedbedrijf.nl/site/binaries/site-content/collections/documents/2024/03/25/inkoopplanning-maart-2024/Inkoopplaninng_mrt_2024_TG_PDFA.pdf (2024-03-25) → https://ted.europa.eu/en/notice/-/detail/738993-2024 (2024-12-04), 254 days.
  - Rijkskantoor Universe, The Hague, project 35130, planned 2023 Q4: https://www.rijksvastgoedbedrijf.nl/site/binaries/site-content/collections/documents/2023/10/16/inkoopplanning-oktober-2023/Inkoopplaninng_okt_2023_TG_PDFA.pdf (2023-10-16) → https://ted.europa.eu/en/notice/-/detail/675924-2023 (2023-11-07), 22 days.
  - Kamp Nieuw-Milligen (defence), project 23600, planned 2023 Q4: same Oct 2023 PDF → https://ted.europa.eu/en/notice/-/detail/631856-2025 (2025-09-26), 711 days, 635 days after the announced quarter.
- **Supplier rule:** the project number is a reliable watch key, but treat the quarter as "not before". Only lines labelled "sure" or "fairly sure" are tendered within a year more often than not (20 of 36).

### Gate 3. Sweden, Trafikverket "Inköpstidsplan" (roads and rail)

- **Where and how dated:** monthly xlsx of about 900 lines on bransch.trafikverket.se. Signal date is the Internet Archive capture of the file: 2023-04-03, 2024-05-03, 2024-06-13, 2025-05-28.
- **Join:** same buyer and a contract-notice title near-identical to the line name. 225 identical titles were kept automatically; every non-identical one was read. 297 kept, 55 dropped (wrong region, design vs production, contractor vs consultant).
- **Hit rate:** 1,384 lines first seen in the four copies; 290 followed ever, 216 within 12 months. Raw rule: 259 lines with a notice in the 12 months after vs 71 in the 12 months before.
- **Lead:** median 190.5 days (145 for those within 12 months).
- **By the buyer's status field (within 12 months):** "Decided" 133 of 516; "Preliminary" 52 of 407; "Very preliminary" 15 of 400.
- **By type (within 12 months):** services 108 of 423; works 82 of 842; goods 10 of 58.
- **Date accuracy (290):** 64 in the announced month, 178 later, 48 earlier. Median 16 days late; 135 within 31 days either way.
- **Coverage (raw rule):** 81 of 455, 125 of 601 and 181 of 793 of the buyer's new contract-notice procedures in the following 12 months.
- **Examples:**
  - Road maintenance Malung (line 10934, Decided, planned 2023-10): http://web.archive.org/web/20230403041333/https://bransch.trafikverket.se/contentassets/8f649f1f5a0e4ebfa2c5add9b63ed9a3/the_swedish_administration_procurement_plan_20230301.xlsx (2023-04-03) → https://ted.europa.eu/en/notice/-/detail/627518-2023 (2023-10-17), 197 days, in the announced month.
  - Road maintenance Landvetter (line 10153, planned 2023-11): same copy → https://ted.europa.eu/en/notice/-/detail/631839-2023 (2023-10-18), 198 days.
  - Road maintenance Västra Södertörn (line 11260, planned 2024-11): same copy → https://ted.europa.eu/en/notice/-/detail/646525-2024 (2024-10-24), 570 days.
- **Supplier rule:** act on "Decided" lines and expect the notice about two weeks after the announced month. "Very preliminary" lines are noise for a 12-month horizon.

### Gate 4. Norway, Sykehusinnkjøp plan for hospital medicines tenders (health)

- **Where and how dated:** xlsx and PDF on sykehusinnkjop.no/anskaffelsesplaner/anskaffelser-legemidler/, with a tender number and an estimated announcement date per line. Only one old-enough edition is archived: "updated 6 June 2025", captured 2025-07-16 (the signal date).
- **Privacy:** the file also carries staff names; they are not used anywhere in the outputs.
- **Join:** the tender number in the line starts the TED title. One line was renumbered (2599r → 2699r) and joined by indication; one appears as lot 2624b.
- **Hit rate:** 23 lines with the announcement still ahead; 19 followed, 18 within 12 months; 0 with the same number in the 12 months before.
- **Join check:** the 10 lines whose announcement date had already passed all have their notice, 14 days early to 4 days late.
- **Lead:** median 195 days.
- **Date accuracy (19):** 11 within 7 days of the announced date, 6 later, 2 earlier; median 2 days late.
- **Coverage:** 23 of 30 numbered medicine procedures in the following 12 months were on the plan.
- **Examples** (signal for all three: http://web.archive.org/web/20250716015703/https://www.sykehusinnkjop.no/49c578/siteassets/dokumenter/legemidler/anskaffelsesplan/06-06-2025-anskaffelser-legemidler.xlsx):
  - 2667 hepatitis B vaccine, estimated 2025-10-24 → https://ted.europa.eu/en/notice/-/detail/703838-2025 (2025-10-24), 100 days.
  - 2612 blood coagulation factors, estimated 2025-12-08 → https://ted.europa.eu/en/notice/-/detail/813769-2025 (2025-12-08), 145 days.
  - 2704 tube feeding, estimated 2025-10-20 → https://ted.europa.eu/en/notice/-/detail/262254-2026 (2026-04-17), 275 days, 179 days late.
- **Weakness:** one edition, 23 lines.
- **Supplier rule:** this is the most exact calendar measured; a line with a tender number and a date is a tender on about that date.

### Gate 5. Norway, Statens vegvesen yearly contract list (roads)

- **Where and how dated:**
  - 2025 list: the buyer's press release of 2025-01-14, 25 printed lines: https://kommunikasjon.ntb.no/pressemelding/18385158/her-er-kontraktene-vegvesenet-lyser-ut-i-2025?publisherId=17847490&lang=no
  - 2024 list: only a trade press report of the market day, 2024-01-16, 9 named contracts (the official list was not found): https://www.tu.no/samferdsel/vegvesenet-lyser-ut-disse-nye-veikontraktene-i-ar-relativt-labert-na/2175070
- **Join:** same buyer and the TED title names the same road project; read by hand.
- **2025 list:** 25 lines; 11 followed, 10 within 12 months; 1 already out 11 days before. Of the 10 lines of 100 million NOK or more, 8 followed (7 within 12 months). Median lead 260 days.
- **2024 list:** 9 lines; 6 followed, 5 within 12 months; 0 before.
- **Not measured:** national Doffin notices for the smaller contracts.
- **Examples:**
  - E10 Evenes airport junction: 2025 press release → https://ted.europa.eu/en/notice/-/detail/856743-2025 (2025-12-23), 343 days.
  - E134 Oslofjord connection stage 2, announced for June 2024: 2024 report → https://ted.europa.eu/en/notice/-/detail/502178-2024 (2024-08-21), 218 days.
  - Rv80 Sandvika–Sagelva, announced for April 2024: 2024 report → https://ted.europa.eu/en/notice/-/detail/294113-2025 (2025-05-07), 477 days, a year late.
- **Supplier rule:** the January list is a fair guide for contracts of 100 million NOK or more; the month given is not reliable.

### DEAD or not measured

- **Rijkswaterstaat** June 2023 and March, June, November 2024 editions: files removed and never archived.
- **Rijksvastgoedbedrijf** March 2023 edition: no project numbers; not measured.
- **Sykehusinnkjøp** plan for national non-medicine purchases: the page has said since April 2023 that a view is "being worked on". DEAD.
- **Sykehusinnkjøp** medicines editions of March 2023, November 2023, January 2024 and September 2024: linked from archived pages, files now 404 and not archived.
- **Banedanmark** purchasing plan: live app only, no dated copy. DEAD.
- **Polish plan register** (ezamowienia.gov.pl): its firewall refused automated access from this box; not measured and no workaround tried.
- **Vejdirektoratet, SKI, ProRail, Statsbygg, Hansel, avropa.se:** no dated copy found; archive lookups were unreliable today, so not proven absent.
- **Amgros:** no forward calendar found.
- **Statens vegvesen 2026 list:** 10.5 months old, not measured.

### Files

Everything is in `/bulk2/runs/prompthack-viran/work/w3-gates-wide/`:
- `pipes/pairs.csv` (465 rows: 91 Rijkswaterstaat, 62 Rijksvastgoedbedrijf, 277 Trafikverket, 19 Sykehusinnkjøp, 16 Statens vegvesen; sectors transport 331, construction 48, water 38, defence 21, health 19, IT 3, vehicles 3, energy 1, education 1)
- `pipes/gate_stats.json`
- `pipes/rvb_units.json`
- `pipes/shi_result.json`
- `pipes/tv_stats.json`
- `pipes/rws_res.json`
- `img/pipes_tender_calendars_followed_within_12_months_vs_before.png`
- `img/pipes_tender_calendars_announced_date_vs_real_date.png`
- `img/pipes_nl-rvb-inkoopplanning-oct-2024-page-4.png`

---

## Detail: the EU funder's transport grant lists (Connecting Europe Facility)

**What the trace is.** A road, rail or port body that wants EU transport money applies to the EU agency CINEA. After each call the agency publishes one list of every selected project: beneficiary, title, grant and a three-line description of what is paid for.

**Where it is public.** The list is a PDF linked from the agency's news page of the day. Three lists fall inside the tender mirror (2023 onwards) and were fetched live on 28 Nov 2026 (all 200):
- 2022 call, published 22 Jun 2023: https://cinea.ec.europa.eu/system/files/2023-06/Overview%20Selected%20Proposals_FINAL.pdf (news page https://cinea.ec.europa.eu/news-events/news/transport-infrastructure-european-commission-accelerates-shift-sustainable-and-smart-mobility-ten-t-2023-06-22_en)
- military mobility 2023 call, published 24 Jan 2024: https://cinea.ec.europa.eu/document/download/5327e152-c3ba-4607-a935-e4db6f892fe5_en?filename=List%20of%20selected%20proposals_FINAL.pdf (news page https://cinea.ec.europa.eu/news-events/news/military-mobility-eu-supports-strategic-investments-dual-use-transport-infrastructure-eu807-million-2024-01-24_en)
- 2023 call, published 17 Jul 2024: https://cinea.ec.europa.eu/document/download/ce7b409a-595c-48ce-92ed-3e71b4ef971e_en?filename=List%20of%20selected%20projects_FINAL.pdf (news page https://cinea.ec.europa.eu/news-events/news/eu-invests-record-eu7-billion-sustainable-safe-and-smart-transport-infrastructure-2024-07-17_en)

**How joined.** One sentence: the tender is a contract notice of the beneficiary named in the list (or of the body that builds for it) whose title names the object the list says the grant pays for. 53 projects were read from the three lists whose beneficiary is a public buyer in Finland, Sweden, Denmark, Estonia, Germany or the Netherlands (the 2023-call list was read only in part: 83 of its rows could be parsed, the news page speaks of 134 projects). Every candidate notice of those buyers was read by hand.

**Numbers.**
- A new tender naming the funded object within 12 months after the list: **23 of 53**. In the 12 months before the list: **21 of 53**. No lift. (For the 22 projects of the 2022 call the "before" window is only 171 days long because the mirror starts on 2 Jan 2023, so the true "before" count is higher, not lower.)
- Is the list the first public trace? For **10 of 53** the first tender naming the object came after the list and nothing named it before: leads 7, 30, 126, 155, 156, 265, 270, 362, 525 and 853 days, **median 210.5 days**, 8 of the 10 within 12 months. For **24 of 53** a tender or an award naming the object was already out before the list. For **19 of 53** no tender names the object in the mirror (signalling and air-traffic systems bought under older frameworks, small works below the EU threshold, or not tendered yet).
- By kind of grant, read from the list text: grants for a study or for planning 5 of 7 first tendered after the list; works grants of the national rail builders (German, Swedish, Finnish, Dutch and Danish rail, the two Danish fixed-link companies) 0 of 17 (13 already under tender, 4 none); port works and shore power 3 first after, 4 before.
- One case shows why: Sweden's new icebreaker (grant EUR 30,000,000 in the June 2023 list) had its shipyard procurement open before the list; that procedure was closed in April 2024 and a new one came out 407 days after the list. The buyer applies for the grant for a purchase it has already started.

**Verdict: NOT EARLY as a general gate; WORKS for study and planning grants and for small ports.** The application is filed about nine months before the list and big builders do not wait for the answer. The list is early only where the project cannot start without the money: a study, a plan, a small port's shore power.

**Three worked examples.**
1. Port of Pori, grant "Power2Quays" (shore-side electricity and a solar plant, EUR 1,885,200), in the list of 17 Jul 2024: https://cinea.ec.europa.eu/document/download/ce7b409a-595c-48ce-92ed-3e71b4ef971e_en?filename=List%20of%20selected%20projects_FINAL.pdf . Tender "Power2Quays-hanke Aurinkovoimalaurakka" (solar plant works, the grant's own name in the title) on 8 Apr 2025: https://ted.europa.eu/en/notice/-/detail/225895-2025 . Lead 265 days.
2. Estonian Transport Administration, grant for the E67 road from Päädeva to Konuvere (EUR 41,000,000, military mobility call), in the list of 24 Jan 2024: https://cinea.ec.europa.eu/document/download/5327e152-c3ba-4607-a935-e4db6f892fe5_en?filename=List%20of%20selected%20proposals_FINAL.pdf . Design tender for km 62.2-70.2 on 7 Mar 2024, 43 days later: https://ted.europa.eu/en/notice/-/detail/140144-2024 ; construction tender for km 70.2-78.8 on 18 Jun 2025, 511 days later: https://ted.europa.eu/en/notice/-/detail/393089-2025 .
3. Port of Amsterdam, grant for preparatory studies for the offshore-wind port "Energiehaven IJmond" (EUR 2,037,610), in the list of 22 Jun 2023: https://cinea.ec.europa.eu/system/files/2023-06/Overview%20Selected%20Proposals_FINAL.pdf . Tender "Ingenieursdiensten Energiehaven Velsen-Noord" on 24 Nov 2023: https://ted.europa.eu/en/notice/-/detail/716048-2023 . Lead 155 days.

**What failed.**
- Works grants of the large rail builders: the funded line was under tender before and after the list at the same rate (for example the German lines to Stettin, Emmerich-Oberhausen and Karlsruhe-Basel, the Swedish Olskroken junction, the Finnish Helsinki-Riihimäki and Oulu-Laurila lines). Nothing to gain.
- Already tendered before the list: Pori heavy ramp (78 days before), Aarhus shore power (120 days before), Kånna-Ljungby motorway (292 days before), Koria road section, Andernach quay wall (1 day before), Oulu port road, Kalvebod passing tracks (ground survey 6 days before; design and works tenders 163 to 800 days after).
- 19 projects with no tender naming the object in the mirror, among them the Kalliosalmi bridge, the 740 metre freight-train sidings in the Netherlands, Danish signalling roll-outs and the German air-traffic projects.
- The list of the 2021 call (published 29 Jun 2022) is older than the mirror and was not counted. The EU funding portal's project search gave no usable list by machine; the PDFs were used.
- The 2023-call list was parsed only in part, so its count of projects is a floor.

**Files.** cef/job/ (the three PDFs and parsed rows), cef/map.json (53 projects with buyer and object words), cef/scripts/cand_cef.py and kw_cef.py (candidate notices), cef/pairs.csv (23 pairs: 10 projects where the list came first, plus the Straubing works tender, whose planning contract was older than the list).

---

## Detail: United States, six more agency forecasts of planned contracts

### Method

- **Signal:** a forecast line in a dated copy. The signal date S is the first dated copy that shows the line.
- **Tender:** the first Presolicitation, Solicitation or Combined Synopsis/Solicitation notice of a solicitation on SAM.gov.
- **Classes:** "followed" means the first matching tender is after S; "already out" means a matching tender exists before S.
- **Limits of the tender data:** the SAM bulk extract is thin for 2022 and about 82% complete for 2023, so "already out" is a floor.
- **Notice-history check:** every followed line was checked against the live SAM notice history. That moved 23 of 124 first-notice dates earlier. Seven fell on or before the signal date and were reclassified as already out; the other 16 pairs now carry the true first notice.
- **One pair left out of the file:** its true first notice (2023-08-02) returns 404, so it stays in the counts but not in `pairs.csv`.
- **Name-rule counts are floors of the join**, not the forecast's reliability. All name matches were read by hand.

### Gate 1: DOT forecast, Federal Lands Highway road projects (alive)

- **Who says yes:** the Federal Highway Administration's Eastern, Central and Western Federal Lands Highway Divisions, which list each planned road or bridge contract with a project code.
- **Where public:** the DOT procurement forecast RSS export, `https://www.transportation.gov/osdbu/procurement-forecast.xml`, in 13 Internet Archive copies from 2023-03-31 to 2025-05-07.
- **How dated:** S is the capture date. Each line also prints its own creation date. Only the 2023-07-01 copies hold the full list (1,149 lines); later copies hold 100 to 166 lines, so "first seen" is late for those.
- **Join:** the same project code (for example "NV FLAP 400(1)", normalised to letters, digits and brackets) appears in the forecast line and in the solicitation title or text.
- **Lines:** 1,478 different DOT lines over all copies; 373 are Federal Lands Highway lines, 323 carry a code, 244 codes are unique.

| Cohort | n | Followed | Within 12 m | Within 24 m | Already out | Median lead | Median slip vs announced quarter end |
|---|---|---|---|---|---|---|---|
| All coded lines | 244 | 55 | 39 | 52 | 67 | 181 d (IQR 62 to 416) | +158 d (43 later, 12 not) |
| 2023 copies | 212 | 48 | 34 | 45 | 50 | 136.5 d | +154.5 d |
| 2023 copies, quarter still ahead | 35 | 23 | 17 | 21 | 2 | 108 d | +4 d (12 later, 11 not) |
| 2023 copies, quarter already over (baseline) | 177 | 25 | 17 | 24 | 48 | 174 d | +279 d (25 later, 0 not) |
| First seen 2024-02 to 2025-05 | 32 | 7 | 5 | 7 | 17 | 219 d | +253 d |
| All copies, quarter still ahead | 45 | 26 | 19 | 24 | 6 | 169 d | +5 d |
| Lines created 2023 or later, lead from creation date | 49 | 29 | 23 | 29 | 5 | 151 d | −18 d (13 later, 16 not) |

- **Baseline reading:** 49% of lines with the quarter still ahead were followed within 12 months, against 10% of stale lines. In the forward cohort 23 solicitations came after the copy and 2 before.
- **By division:** Eastern 23 followed and 2 already out of 65; Central 23 and 31 of 103; Western 9 and 34 of 76. Eastern puts the code in the notice text and the park name in the title.
- **Coverage, whole department:** of 563 DOT solicitations in the 12 months after 2023-07-01, 44 were named by a kept pair.
- **Coverage, coded road tenders:** 26 of 65 in 2023-07-02 to 2024-07-01 were named in an earlier copy, and 45 of 192 through 2026-06-30. These two figures were computed before the notice-history correction and not recomputed.
- **New contract versus order:** not stated in the list. One line pair maps to seed projects of a multiple-award road contract.

Worked examples:
- MI NP PIRO 11(2), line created 25 Apr 2023, announced FY2024 Q1. Signal 2023-07-01: `http://web.archive.org/web/20230701043609/https://www.transportation.gov/osdbu/procurement-forecast.xml?combine&field_date_value_1&field_bil_opportunity_value=All&order=field_competition_type&sort=asc`. Tender 2024-01-04, 187 days, "Pictured Rocks National Lakeshore", code in text: https://sam.gov/opp/03619d60535b4eeeb7027101f783aa0f/view
- NP DEWA 10(6), 218(2), announced FY2024 Q1. Same signal URL, 2023-07-01. Tender 2024-05-29, 333 days: https://sam.gov/opp/eed814bf11f14a1285ce2432ba19fb2a/view
- WY NPS GRTE 2020(1) Moose Wilson Road Phase 2, $10 to 20 million. Signal 2024-02-23: `http://web.archive.org/web/20240223162041/https://www.transportation.gov/osdbu/procurement-forecast.xml?combine`. Tender 2024-09-16, 206 days, code in title: https://sam.gov/opp/dde2c36095be429e830c760bc9b89519/view

**Supplier rule:** when a Federal Lands Highway forecast line shows a solicitation quarter that has not yet ended, expect the solicitation under the same project code about three to four months after first sight, roughly one time in two within a year.

### Gate 2: DOT forecast, all other lines (weak)

- **Who:** the other DOT operating administrations (FAA, FHWA headquarters, NHTSA, FTA, FMCSA and others).
- **Join:** same operating administration and the solicitation title repeats the rare words of the forecast title, read by hand.
- **Numbers:** 1,087 lines. 21 followed by rule, 18 after reading (14 within 12 months), 19 already out, median lead 162 days, median slip +221 days (12 later, 6 not).
- **Forward cohort:** with the quarter still ahead, 8 of 197 followed (7 within 12 months), 1 already out, median lead 136 days, median slip −51 days.
- **Dead join:** 244 lines carry an incumbent contract number; it was found in a tender text for 1.

Worked examples (signal URL as the 2023-07-01 copy above):
- NHTSA National Communications, Marketing, and Media Support, over $100 million. Tender 2024-01-24, 207 days: https://sam.gov/opp/0cbad17ad10744d9bc49a8690c2a276d/view
- FHWA Technical Support for Pavement Programs. Tender 2024-06-12, 347 days: https://sam.gov/opp/264c7164ae25449f9ca762b56de660c4/view
- FAA Dedicated Network Telecommunications System. Tender 2023-11-08, 130 days: https://sam.gov/opp/9d4f923c8ca844d0ab0da7c8bfd291e3/view

**Supplier rule:** treat a non-road DOT line as a lead to verify by hand, because fewer than 2 in 100 could be tied to a later solicitation by name.

### Gate 3: NASA acquisition forecast (weak, mostly late)

- **Who:** the NASA centres.
- **Where public:** two spreadsheet copies. The first has 286 lines, was modified 2024-04-29 and captured 2024-07-01. The second has 153 new lines, was modified 2025-04-01 and captured 2025-05-26.
- **Join:** the name rule, plus the same contract acronym in both titles; all read by hand.
- **Numbers:** 439 lines. 19 followed after reading (13 within 12 months), 37 already out by rule (not read), median lead 158 days, median slip against the solicitation quarter end +129 days (16 later, 3 not).
- **By copy:** 2024 copy 17 followed (13 within 12 months), 21 already out; 2025 copy 2 followed (0 within 12 months), 16 already out.
- **Acronym cohort (119 lines, read):** 13 followed (9 within 12 months), 24 already out.
- **Baseline:** acronym lines with the quarter still ahead, 7 of 42 followed (4 within 12 months), 2 already out. With the quarter over, 6 of 64 followed, 21 already out.
- **New contract versus order:** new contract of its own 2 followed, 14 already out, 74 nothing; order on an existing vehicle 0, 2, 48; not stated 17, 21, 261.
- **Coverage:** 13 of 664 NASA solicitations in the following 12 months.
- **Dead join:** contract number, 85 lines and 2 hits (an extension and a justification).

Worked examples (signal 2024-07-01: http://web.archive.org/web/20240701003608/https://www.hq.nasa.gov/office/procurement/forecast/Agencyforecast.xlsx):
- Mission Technical Integration Contract, over $100 million, quarter end 2024-12-31. Tender 2025-01-13, 196 days: https://sam.gov/opp/d3436e9df10045eba3fc5ba3202eb6a7/view
- NASA Open Innovation Services 3. Tender 2024-09-30, 91 days: https://sam.gov/opp/ec0f84a0c6454da2ba555e3da25c3c85/view
- Agency-Wide MSC Software Renewal (IT). Tender 2025-03-19, 261 days: https://sam.gov/opp/4612885e5b6b459cb152c664ddc58ee0/view

**Supplier rule:** a NASA line is news only when its solicitation quarter is still ahead; otherwise check SAM first, because the notice is more often already out.

### Gate 4: Department of Energy acquisition forecast (DEAD as a forecast)

- **What it is:** a list of running contracts with their performance end date, in 10 editions from June 2023 to May 2025.
- **How dated:** by the forecast page capture that links each file. The June 2023 file exists in the archive only as a 2026-04-24 capture, so its date rests on the 2023-06-08 page capture; this affects 11 pairs and is flagged in their `signal_url_status`.
- **Numbers:** 3,024 lines. 30 followed by rule, 19 after reading (11 within 12 months), 94 already out (mostly the solicitation that created the listed contract), median lead 329 days.
- **Timing against contract end:** the solicitation came a median 102 days before the incumbent contract end (13 before, 6 after).
- **By current contract type:** Contract 11 followed, 17 already out, 714 nothing; Purchase Order 6, 67, 821; Task Order 2, 6, 1,267; BPA 0 followed.
- **Coverage:** 7 of 1,247.
- **Dead join:** contract number, 8 hits of 3,024, all false or sole-source notices.

Worked examples:
- Paducah Infrastructure Support Services. Signal 2024-02-04: http://web.archive.org/web/20240204212331/https://www.energy.gov/sites/default/files/2024-02/OSDBU%20Acquisition%20Forecast_February%202024.xlsx. Tender 2024-07-24, 171 days: https://sam.gov/opp/05476be5602442358709af95c57afa09/view
- BUILDER cost data support. Signal 2023-10-10: http://web.archive.org/web/20231010042238/https://www.energy.gov/sites/default/files/2023-10/OSDBU%20Acquisition%20Forecast_October%202023.xlsx. Tender 2024-02-14, 127 days: https://sam.gov/opp/a5461d6ee04640118acd483ffe3a7f20/view
- Management and operation of Fermi National Accelerator Laboratory. Signal 2023-06-08: http://web.archive.org/web/20230608220126/https://www.energy.gov/sites/default/files/2023-06/OSDBU%20Acquisition%20Forecast_June%202023.xlsx. Tender 2024-01-03, 209 days: https://sam.gov/opp/94c15bb2362e465181c6fb28a5428320/view

**Supplier rule:** use the Energy list only as a calendar of large stand-alone contracts ending, and look for the recompete notice about three months before the end date.

### Gate 5: Department of State forecast (near-DEAD by name)

- **Where public:** the FY2023 sheet dated 2023-01-09 (398 lines, S 2023-02-05) and the FY2024 sheet dated 2023-11-02 (436 new lines, S 2023-12-01).
- **Numbers:** 834 lines. 6 followed after reading (5 within 12 months), 4 already out, median lead 117.5 days.
- **Slip:** all 6 came after the target award quarter end, median +87.5 days.
- **Split:** 5 of the followed lines were "New", 1 "Recompete".
- **Coverage:** 3 of 1,087.
- **Dead join:** contract number, 145 lines and 0 hits.

Worked examples:
- Pick-up trucks (vehicles). Signal 2023-12-01: http://web.archive.org/web/20250208024705/https://www.state.gov/wp-content/uploads/2023/11/FY24-Department-of-State-Procurement-Forecast-11-2-2023.xlsx. Tender 2024-03-01, 91 days: https://sam.gov/opp/ca2374d23a224ceb9faefd1c6aa5cd9e/view
- Gas chromatographs (instrument). Signal 2023-02-05: http://web.archive.org/web/20230801201118/https://www.state.gov/wp-content/uploads/2023/01/FY2023Forecast_StateDept_2023-01-09.xlsx. Tender 2023-02-23, 18 days: https://sam.gov/opp/a6e65e3b36494c3bb86b2e6dd3869e8d/view
- AERONet communication tower. FY2024 sheet as above, 2023-12-01. Tender 2024-01-22, 52 days: https://sam.gov/opp/815f434c337c40f7b087f264800ed50c/view

### Gate 6: Department of Education forecast (near-DEAD)

- **Where public:** one spreadsheet, list dated 2024-01-16, captured 2024-01-27: http://web.archive.org/web/20240127011228/https://www2.ed.gov/about/offices/list/ofo/oaga/forecast.xlsx
- **Numbers:** 307 lines. 2 followed after reading, 24 already out (23 are small-business research lines matching one solicitation of 2023-12-20), median lead 111 days.
- **Slip:** both solicitations came before the target award date, median −80 days.
- **By type:** both are RFP lines (2 of 67); task orders and schedule awards 0.
- **Coverage:** 2 of 36.

Worked examples:
- Evaluating career pathways programmes. Tender 2024-05-31, 125 days: https://sam.gov/opp/fdf03aee932147e1b87afee7f5f24000/view
- Standards-in-Action resources. Tender 2024-05-03, 97 days: https://sam.gov/opp/a72b1361b7e54a1793a34c29f51c6f92/view

### DEAD and not tested

- **No usable dated copies in the archive:** the HHS forecast site (single-page app, no captures since 2022), the GSA multi-agency forecast (only the first API page and 27 detail records of 2023-09-18), the EPA forecast database (session URLs, redirects only), and the Labor forecast page.
- **Consequence:** health is represented by 1 pair, and water and defence by none.
- **Dead join everywhere:** the incumbent contract number.
- **Not tested:** VA vendor portal, Treasury, Commerce, SSA, USDA, Justice, Interior.

### Pairs file

- **Count:** 115 pairs: road projects 53, NASA 19, Energy 18, DOT other 17, State 6, Education 2.
- **Sectors:** construction 62, energy 18, other 14, transport 10, education 5, IT 4, health 1, vehicles 1. Energy means the buyer's sector; some of those lines are services for a power administration.
- **Instrument flag:** 2 pairs.
- **Privacy:** no personal names or e-mails in any field (checked for "@").

Files are in `/bulk2/runs/prompthack-viran/work/w3-gates-wide/usfc2/`:
- pairs.csv
- stats.json
- sam_verify.json
- sam_history.json
- overrides.json
- signal_status.json
- scripts/final.py
- scripts/write_pairs.py

Picture: `/bulk2/runs/prompthack-viran/work/w3-gates-wide/img/usfc2_forecast_lines_outcome.png`

---

## Detail: member states' lists of EU-funded projects (Finland, Estonia, Germany, Portugal, Denmark)

Note from the lane owner: only the 178 pairs whose signal date is proven public (Portugal 104, Sachsen-Anhalt 55, Finnish dated notices 17, Denmark archive copy 2) are in the main pairs file. The 385 pairs dated only by a printed project start date are kept in eufunds/pairs_start_date_only.csv and are not counted, because the list was not shown to be public on that date. Where the text below says "pairs.csv, 563 rows", that file is now eufunds/pairs_all.csv.


All numbers were computed on 2026-11-28 from the files named; nothing is estimated. "Not measured" means exactly that.

### What the gate is

Every member state must publish a "list of operations" for its cohesion programmes (Article 49, Regulation 2021/1060). It has one line per funded project: beneficiary, project name, money, start and end date. A public body that gets such a grant for an investment has to buy the works, equipment or services. The question is whether the line comes before the call for tenders, how often, and by how many days.

Two joins were used:
- **Exact:** the contract notice quotes the project number of the operation.
- **By rule:** the beneficiary is a public buyer, and a later contract notice of the same buyer has a title that names the funded project itself or its specific site or object.

For the by-rule join, a word-overlap script proposed candidates and every candidate was read by hand. A candidate was kept only if the title clearly names the same project, site or object; ambiguous ones were rejected.

Definitions:
- **Tender:** first call for competition of a procedure. Prior information notices and market consultations do not count.
- **Within 12 months:** measured on operations whose signal date is on or before 2025-11-27 (24 months: 2024-11-27).
- **Baseline:** the same rule applied to the mirrored window before the signal date.
- **Lag:** a matching tender on or before the signal date.

### The main finding: start date versus proven public date

Most lists print only the project start date. They print neither the decision date nor the date the line first appeared. Where both could be measured, the start date flatters the list.

| List | Signal = printed start date (after vs before) | Signal = proven public date (after vs before) | Start precedes first publication by |
|---|---|---|---|
| Sachsen-Anhalt | 31 of 424 (7.3%) vs 4 | 6 of 303 (2.0%) vs 16 (5.3%) | median 277 d (98% of 1,675 operations) |
| Portugal | not run as a cohort | 67 of 1,968 (3.4%) vs 60 (3.0%) | median 219 d (93% of operations) |
| Finland, one regional council | 6 of 73 vs 1 | 4 of 73 vs 2 | notice is a median 11 d before start (43 of 75 before) |

- In Sachsen-Anhalt, of 116 true pairs after the printed start, only 52 are after the first dated edition (operations: 46 down to 20).
- In Portugal, of 190 true pairs after the printed start, only 101 are after the line became public (operations: 73 of 114).
- The Article 49 list itself is a late publication. The real public "yes" is the earlier dated decision notice of the funder; the Finnish regional-council notices are the one case where that was measured.
- The start-date figures for Finland (EURA), Estonia, North Rhine-Westphalia and Denmark are therefore upper bounds.

Picture: /bulk2/runs/prompthack-viran/work/w3-gates-wide/img/eufunds_start_date_vs_proven_public_date_after_before.png

### Gate 1. Finland: EURA 2021 project list (ERDF and JTF)

- **What:** the national list of all projects of the programme "Innovation and skills in Finland 2021-2027".
- **Who says yes:** the regional councils, the ELY centres and ministries acting as intermediate bodies.
- **Where:** https://eura2021.fi/hanketietopalvelu, with one page per project (for example https://eura2021.fi/hanketietopalvelu?koodi=A80345). The page is a Power BI report; its embed token is handed out openly at https://eura2021.fi/reporting/tiepa/api/reports?language=fi&Hanketiedot and the whole table comes back in one query (9,022 projects).
- **Fields:** code, name, start and end date, beneficiary name and business ID, organisation type, fund, planned total and public funding, funding authority.
- **Signal date:** the printed project start date. It is not a decision date, and the first public date is not proven (no dated editions).
- **Kept:** 3,132 ERDF/JTF projects of public bodies. Dropped: 2,165 ESF+ (staff and training), 3,207 company grants, about 518 non-public beneficiaries.
- **Tender side:** 48,025 Finnish calls for competition 2022-2026, covering TED and national Hilma notices.
- **Join:** by rule, buyer matched on normalised name. 184 operations had candidates, 318 pairs were read, 152 were kept as true.

Operations starting 2023-01-02 or later:

| Cohort | Operations | Followed by a tender | Median lead | Same rule before start | Any true tender before start |
|---|---|---|---|---|---|
| 12 months | 2,098 | 66 (3.1%) | 158.5 d | 2 (0.1%) | 3 |
| 24 months | 1,429 | 65 (4.5%) | 201 d | 1 | not measured |

By beneficiary type:

| Beneficiary | 12 months | 24 months |
|---|---|---|
| Municipality | 37 of 371 (10.0%), median 158 d | 37 of 254 (14.6%), median 185 d |
| Vocational school | 8 of 119 | 8 of 83 |
| Joint municipal authority | 6 of 81 | 4 of 58 |
| State agency | 4 of 55 | 2 of 46 |
| University of applied sciences | 5 of 814 | 6 of 532 |
| University | 2 of 471 | 4 of 329 |
| Research institute | 1 of 115 | 2 of 85 |

- **By fund:** ERDF 35 of 1,429 (12 mo) and 26 of 868 (24 mo); JTF 31 of 669 and 39 of 561 (7.0%, median 232 d).
- **By size (start 2024-01-02 or later, 12 mo):** under EUR 0.5M 24 of 1,103; EUR 0.5-2M 10 of 139; EUR 2-10M 2 of 7.
- **Best filter:** municipality, joint authority, vocational school or state agency, or "invest" in the name. That gives 56 of 788 (7.1%), median 158 d, 2 before; at 24 months 56 of 559 (10.0%), median 196 d. The rest give 10 of 1,310 (0.8%).
- **Checks:** TED tender ends are in the mirror. 108 of 109 Hilma tender ends were fetched live through the official Hilma API; 1 is marked "not checked".

Worked examples:
1. Municipality of Ii, "Pentinkankaan yritysalueen kehittäminen" (A80345), start 2023-08-01, https://eura2021.fi/hanketietopalvelu?koodi=A80345 → works tender 2023-12-15, https://www.hankintailmoitukset.fi/fi/public/procurement/95289/notice/140354/overview. 136 d from start (206 d from the dated notice, see Gate 2).
2. City of Savonlinna, fibre laboratory extension at the Noheva technology park (J11070, EUR 6.63M), start 2024-02-16, https://eura2021.fi/hanketietopalvelu?koodi=J11070 → building contract 2025-06-11, https://ted.europa.eu/en/notice/-/detail/374274-2025. 481 d from start.
3. Oulu University of Applied Sciences, gas analyser (A81792), start 2025-08-01, https://eura2021.fi/hanketietopalvelu?koodi=A81792 → 2026-02-17, https://www.hankintailmoitukset.fi/fi/public/procedure/27620/enotice/41418/. 200 d (instrument).

**Supplier rule:** watch new Finnish ERDF/JTF lines whose beneficiary is a municipality, joint municipal authority or vocational school; about one in ten leads to a named tender 5 to 7 months after the printed start, mostly on Hilma rather than TED.

### Gate 2. Finland: dated funding notices of a regional council (the proven "yes")

- **What:** meeting notices of the regional cooperation group (MYR) and its secretariat at Pohjois-Pohjanmaan liitto. They list projects recommended or approved for ERDF/JTF.
- **Where:** https://www.pohjois-pohjanmaa.fi/tiedotteet/... ; 101 notices from 2020-2026 were crawled. Each carries a publication date in the page metadata, so the date is proven.
- **Join:** project name in the notice equals the project name in EURA (exact name only; variants not matched), then the Gate 1 tender join.
- **Coverage:** 339 operations of this funder; 75 are named in a dated notice.
- **Notice versus start:** the notice precedes the printed start for 43 of 75; median 11 d before start, range from 234 d before to 313 d after.

| Signal used | 12 months | 24 months |
|---|---|---|
| Notice date | 4 of 73 (5.5%), median 247.5 d, 2 before | 7 of 73, median 289 d, 2 before |
| Printed start (same 73) | 6 of 73, median 205 d, 1 before | 8 of 73, median 264 d |

- Of the 21 operations of this funder with a true pair, 8 have a dated notice. 7 keep a tender after the notice; 1 flips (Ylivieska industrial park: tender 2023-06-07, notice 2023-06-22).
- 17 pair rows carry a proven notice date.
- **Verdict:** small n, but this is the only properly dated Finnish signal, and it holds up.

Worked examples:
1. Ii, Pentinkankaan business area: notice 2023-05-23, https://www.pohjois-pohjanmaa.fi/tiedotteet/maakunnan-yhteistyoryhman-sihteeriston-kokoustiedote-23-5-2023/ → Hilma 2023-140354, 2023-12-15, https://www.hankintailmoitukset.fi/fi/public/procurement/95289/notice/140354/overview. +206 d.
2. Kuusamo, "Mäntyselän tieyhteys" (A80027): notice 2023-01-31 (secretariat decisions notice on the same site, URL in pairs.csv) → HILMA-2024-146610, 2024-05-27. +482 d.
3. Savonlinna, Noheva fibre laboratory (J11070): news item of the Etelä-Savo regional council dated 2024-06-25, which is 130 d after the printed start, https://www.esavo.fi/ajankohtaista/miljoonapotti-eu-rahoitusta-teknologiapuisto-nohevan-laajennukseen-ja-puumalan-viljakansaarentien-parantamiseen → https://ted.europa.eu/en/notice/-/detail/374274-2025, 2025-06-11. +351 d.

**Supplier rule:** read the regional councils' MYR and secretariat meeting notices; a municipal infrastructure project named there is tendered 7 to 10 months later.

### Gate 3. Estonia: RTK list of supported projects

- **What:** the list of all supported projects (cohesion funds, JTF, RRF), kept by the State Shared Service Centre (RTK). The implementing units give the yes.
- **Where:** https://www.rtk.ee/toetatud-projektid links to an xlsx; edition used 31.08.2026, 23,352 rows.
- **Fields:** fund, measure, project number, name, beneficiary, registry code, expected start and end, status, budget.
- **Signal date:** "expected project start date". No dated earlier edition of the file content exists in the Internet Archive, so survival against an archived copy is not measurable.

**3a. Exact project number in the notice**
- 449 Estonian competition notices quote a number; 80 distinct numbers, 73 found in the list.
- 12 months (start 2023-01-02 to 2025-11-27): all operations 12 of 6,508 (0.2%); public bodies 12 of 719 (1.7%); EUR 1M+ 12 of 174 (6.9%); EUR 5M+ 6 of 55 (10.9%, median 205 d). Median lead 222 d; 2 of the 12 were tendered before start.
- 24 months: public bodies 16 of 417 (3.8%), median 257.5 d; EUR 1M+ 14 of 129; EUR 5M+ 8 of 49 (16.3%), median 222 d.
- Over all 73 numbers the median from start to first notice is 500 d.
- No baseline is possible for an exact code. 66 pair rows.

**3b. By rule (registry code = TED buyer id, hand-read)**
- 873 of 8,344 operations have a beneficiary that is a TED buyer. National below-threshold tenders were not loaded, which caps the hit rate.
- 228 pairs read, 51 true.
- 12 months (start 2022-01-01 or later): 13 of 704 (1.8%), median 49 d; before 5 (0.7%).
- 24 months: 16 of 444 (3.6%), median 241.5 d; before 3.
- By size (start 2024-01-02 or later): under EUR 0.5M 1 of 348; 0.5-2M 1 of 87; 2-10M 3 of 44 (2 before); 10M+ 3 of 4 (1 before).
- Big road and rail tenders often precede the start date. 36 pair rows.

Worked examples (signal page https://www.rtk.ee/toetatud-projektid):
1. Tori municipality, Tammiste school and community centre (2021-2027.5.01.24-0100), start 2024-04-01 → works 2025-04-28, https://ted.europa.eu/en/notice/-/detail/272208-2025. 392 d.
2. Ida-Viru Investment Agency, Jõhvi creative-industry incubator (JTF, EUR 10.99M), start 2024-03-01 → design-and-build 2024-11-14, https://ted.europa.eu/en/notice/-/detail/694417-2024. 258 d.
3. Police and Border Guard Board, sea-rescue capability (Cohesion Fund), start 2023-10-23 → 2023-12-07, https://ted.europa.eu/en/notice/-/detail/742702-2023. 45 d.

**Verdict:** weak and undated. Alive as a join, DEAD as a dated signal.
**Supplier rule:** for Estonian operations of EUR 5M+ with a public beneficiary, search new TED notices for the project number; expect the first notice 7 to 8 months after the printed start.

### Gate 4. Portugal: Portugal 2030 list of approved operations, dated editions

- **What:** the country-wide list of approved operations, an xlsx replaced every few months.
- **Dating:** the upload date (HTTP Last-Modified) of the first edition that shows the operation. It is proven public. Editions: 2024-02-29, 2024-05-23, 2024-08-14, 2024-11-26, 2025-02-20, 2025-09-19, and four in 2026.
- **Hand-reading:** done for editions up to 2025-09-19; the 2026 editions were not hand-read.
- **Kept:** 9,411 ERDF/Cohesion Fund/JTF operations of 22,075. Dropped: 8,341 ESF+, 4,265 fisheries, 58 technical assistance.
- **Join:** 3,279 have a beneficiary whose tax number is a TED buyer id (exact buyer join); 224 true pairs.

Numbers:
- **12 months** (first shown 2024-01-02 to 2025-11-27): 67 of 1,968 (3.4%), median 132 d. Baseline before: 60 (3.0%). Any before: 76. Hits with no earlier match: 50.
- **24 months:** 10 of 68 (14.7%), median 270.5 d; before 2.

| Split (12 months) | After | Before |
|---|---|---|
| Under EUR 0.5M | 16 of 1,180 | 12 |
| EUR 0.5-2M | 13 of 477 | 10 |
| EUR 2-10M | 18 of 247 | 20 |
| EUR 10M+ | 20 of 64 (31.2%) | 18 |
| Water/waste/environment bodies | 15 of 82 (18.3%), median 146 d | 7 |
| Cohesion Fund | 20 of 75 (26.7%), median 139 d | 11 |
| Municipality | 17 of 902 | 21 |
| Transport/port | 9 of 36 | 11 |
| Fire brigade associations | 7 of 24 | 5 |
| Health units | 3 of 38 | 0 |

104 pair rows.

Worked examples (signal: https://lisboa.portugal2030.pt/wp-content/uploads/sites/14/2025/09/Lisboa2030-Lista-Operacoes-a-Publicar_31-_agosto-2025.xlsx, uploaded 2025-09-19):
1. Águas do Algarve, Paderne treatment plant → design-build tender 2026-03-05, https://ted.europa.eu/en/notice/-/detail/155911-2026. +167 d.
2. Águas de Paços de Ferreira, Arreigada treatment plant → supervision tender 2025-12-08, https://ted.europa.eu/en/notice/-/detail/814439-2025 (+80 d), then works 2026-01-05, https://ted.europa.eu/en/notice/-/detail/1883-2026 (+108 d).
3. Municipality of Terras de Bouro, separate biowaste collection → electric refuse truck 2026-04-21, https://ted.europa.eu/en/notice/-/detail/271888-2026. +214 d (vehicles).

**Verdict:** a coin flip overall (3.4% after vs 3.0% before); DEAD as a general signal.
**Supplier rule:** act only on new lines of water, waste and environment utilities or Cohesion Fund lines; about one in five is tendered within a year, typically 4 to 5 months after the edition.

### Gate 5. Germany, North Rhine-Westphalia: EFRE/JTF.NRW "Liste der Vorhaben"

- **Where:** https://www.efre.nrw/erleben/alle-projekte; csv https://www.efre.nrw/sites/default/files/media/document/file/liste_der_vorhaben_1.csv. Last-Modified 2026-08-18; it is the only edition found and no archived earlier file exists.
- **Signal date:** "Datum des Beginns des Vorhabens" (start date). Not proven public.
- **Prior work:** the sister lane w3-codes-wide tested only exact codes (7 notices, too thin); this is the by-rule measurement.
- **Kept:** 3,636 operations (320 "Natürliche Person" rows dropped); 926 have a TED-buyer name match.
- **Join:** by rule, buyer by normalised name. 127 operations had candidates, 316 pairs plus extras were read, 192 were true (26 at or before start).

Numbers (start 2023-01-02 to 2025-11-27):
- **12 months:** 33 of 593 (5.6%), median 129 d. Before: 7 (1.2%). Any before: 11.
- **24 months:** 10 of 304 (3.3%), median 132.5 d. Before: 4.

| Split (12 months) | After | Before |
|---|---|---|
| Municipality | 22 of 125 (17.6%), median 134 d | 5 (4.0%) |
| University | 1 of 260 | not broken out |
| Under EUR 0.5M | 0 of 240 | not broken out |
| EUR 0.5-2M | 6 of 216 | 1 |
| EUR 2-10M | 20 of 58 (34.5%), median 149.5 d | 3 |
| EUR 10M+ | 5 of 13, median 89 d | 2 |
| Priority 3 | 18 of 101 (17.8%) | 3 |
| Priority 5 | 8 of 67 | 1 |
| JTF | 6 of 14, median 70 d | 3 |
| Priority 1 (research) | 1 of 327 | not broken out |

- Municipalities at 24 months: 6 of 51, 3 before. Size splits use the cohort starting 2024-01-02 or later.
- **What is tendered first:** planning or engineering services (CPV 71) in 38 of 57 operations, works (CPV 45) in 12. The typical case is the energy refurbishment of a municipal sports hall, school or pool.
- 164 pair rows. Only 28 pairs (17 operations) have a tender later than the one dated edition (2026-08-18).

Worked examples (signal: the csv above):
1. Gemeinde Lippetal, energy refurbishment of the Lippborg teaching pool (EFRE-20200003), start 2025-07-01 → 2025-08-14, https://ted.europa.eu/en/notice/-/detail/534747-2025. +44 d.
2. Kreis Düren, new vocational college building (EFRE-20400026, JTF, EUR 81M), start 2023-12-15 → project management 2023-12-26, https://ted.europa.eu/en/notice/-/detail/787673-2023 (+11 d); general contractor 2024-01-26, 55277-2024 (+42 d).
3. Stadt Kierspe, schoolyard unsealing (EFRE-20200125), start 2026-01-01 → 2026-01-07, https://ted.europa.eu/en/notice/-/detail/5797-2026. +6 d.

**Verdict:** the strongest hit rate on paper for municipal projects of EUR 2M+, but on a start date only. The Sachsen-Anhalt calibration says the list itself probably appears after many of these tenders.
**Supplier rule:** a municipal energy-refurbishment or JTF building project of EUR 2M+ in NRW is followed by a planning-services tender about 4 months after its start; you must learn of the grant from the dated decision or press notice, not from the list.

### Gate 6. Germany, Sachsen-Anhalt: EFRE/JTF "Liste der Vorhaben", seven dated editions — DEAD as a lead signal

- **Where:** https://eufonds.sachsen-anhalt.de/efre-und-jtf/informationen-fuer-interessierte. Seven xlsx editions are still live under .../EFRE_JTF/Liste_der_Vorhaben/.
- **Dating:** Last-Modified of each edition (2024-05-03, 2024-10-04, 2025-06-04, 2025-09-29, 2026-01-14, 2026-05-15, 2026-09-10). Signal = first edition showing the line; proven.
- **Kept:** 1,675 operations; 523 with a TED-buyer name match.
- **Join:** 77 operations had candidates, 258 pairs plus extras were read, 130 were true.

Numbers:
- **12 months** (first shown 2024-05-03 to 2025-11-27): 6 of 303 (2.0%), median 104.5 d. Baseline before: 16 (5.3%). Any before: 20.
- **24 months:** 0 of 101; before 10 (9.9%).

| Split (12 months) | After | Before |
|---|---|---|
| Municipality | 2 of 89 | 11 |
| University | 3 of 174 | 0 |
| Other | 1 of 40 | 5 |
| JTF | 2 of 15 | 1 |

- University hits are instrument purchases (cryo electron microscope +69 d, treadmill +27 d).
- First edition (n=44): 0 after vs 9 before. These are LEADER management contracts tendered about 240-280 d before the line appeared.
- 55 pair rows: 32 water (flood-protection dykes, follow-on lots), 16 construction.

Worked examples:
1. Martin-Luther-Universität Halle-Wittenberg, 300-kV cryo electron microscope, edition 25_06_03_Liste_der_Vorhaben_EFRE_JTF_30.04.2025.xlsx (uploaded 2025-06-04, full URL in the summary above) → 2025-08-12, https://ted.europa.eu/en/notice/-/detail/526859-2025. +69 d.
2. State flood-protection agency, dyke section Wahrenberg-Pollitz, edition https://eufonds.sachsen-anhalt.de/fileadmin/Bibliothek/Politik_und_Verwaltung/MF/EU_Fonds/EU-Fonds_2021-2027/EFRE_JTF/Liste_der_Vorhaben/26_01_13_Liste_der_Vorhaben_EFRE_JTF_31.12.2025.xlsx (uploaded 2026-01-14) → six notices 2026-01-19, for example https://ted.europa.eu/en/notice/-/detail/36359-2026. +5 d.
3. Landkreis Harz, special-needs school in Halberstadt, same edition → 2026-02-20, https://ted.europa.eu/en/notice/-/detail/120906-2026. +37 d.

**Verdict:** DEAD as a lead signal. A matching tender is more than twice as likely in the year before the line appears as in the year after.
**Supplier rule:** do not wait for this list; the only residual use is university instrument grants (3 of 174 after, 0 before).

### Gate 7. Denmark: Erhvervsstyrelsen "Støttede projekter 2021-2027" — too thin

- **Where:** https://udviklingidanmark.erhvervsstyrelsen.dk/stoettede-projekter-2021-2027; csv https://udviklingidanmark.erhvervsstyrelsen.dk/projekt-eksport.csv?Vispaa=2021-2027.
- **Signal date:** operation start date. Join: CVR number = TED buyer id.
- **Kept:** 158 ERDF/JTF rows of 519 (297 national-fund rows and 64 ESF+ dropped); 55 with a TED-buyer beneficiary. 8 pairs read, 4 true.
- **12 months:** 0 of 51; 1 before (Aabenraa, tender 185 d before start).
- **24 months:** 2 of 20, median 455 d; 0 before.
- **Archive check:** one Internet Archive capture of the csv (2024-06-12) contains 14 of 15 operations with a start on or before that date. All 3 pairs survive; 2 use the archive date as the signal.
- 3 pair rows.

Worked examples:
1. Lemvig Kommune, "Thyborøn 2.0": archive capture 2024-06-12, http://web.archive.org/web/20240612194409/https://udviklingidanmark.erhvervsstyrelsen.dk/projekt-eksport.csv?Vispaa=2021-2027 → 2024-09-23, https://ted.europa.eu/en/notice/-/detail/570821-2024. +103 d.
2. Lolland Kommune, "Fra Havn til Strand": same capture → 2025-09-05, https://ted.europa.eu/en/notice/-/detail/580800-2025. +450 d.
3. Ringkøbing-Skjern Kommune: start 2024-08-14 (live csv) → 2025-10-08, https://ted.europa.eu/en/notice/-/detail/659687-2025. +420 d.

**Supplier rule:** a Danish municipal tourism-infrastructure grant reaches a design-team tender 14 to 28 months after start. The n is too small to rely on.

### Not measured, and why

- **Kohesio:** every URL returns 403 from this box. The home-IP route was not tried.
- **Sweden:** the Tillväxtverket projektbank (https://projektbank.tillvaxtverket.se/projektbanken2020) is a portal with no export or API found.
- **Netherlands:** no single list found in the time box; there are four programme sites.
- **Saxony:** the list was not located. Sachsen-Anhalt was measured instead.
- **Thüringen:** already measured by w3-codes-wide, not repeated.
- **Estonia, archived editions:** no archived file contents exist.

### pairs.csv

- **Path:** /bulk2/runs/prompthack-viran/work/w3-gates-wide/eufunds/pairs.csv; 563 rows, the 18 columns as specified, tender ids unique, all leads positive.
- **Countries:** DEU 219, FIN 135, PRT 104, EST 102, DNK 3.
- **Sectors:** construction 313, other 114, education 33, vehicles 32, water 32, IT 26, health 7, energy 5, transport 1.
- **Medtech or instrument:** 49 rows.
- **Tender end:** 454 in the TED mirror, 108 fetched live from Hilma, 1 not checked.
- **Signal date proven public (178 rows):** Portugal 104, Sachsen-Anhalt 55, Finnish dated notices 17, Denmark archive 2.
- **Signal date is a printed start date (385 rows):** these are the `fi-eura2021-erdf-jtf-project-list`, both `ee-rtk-project-list-...`, `de-nrw-efre-jtf-list-of-operations` families and 1 Danish row. Each says so in `signal_source` or `signal_url_status`.
- **Names:** no personal names or e-mails. One research-group surname was removed from an operation title.
- **Supporting files:** scripts in eufunds/scripts/, hand labels and intermediate data in eufunds/out/, downloads in eufunds/dl/.

---

## Detail: United States, environmental review notices in the Federal Register

All numbers computed on 2026-11-28 from the Federal Register API and the full SAM.gov archive (3,449,404 notices, complete from 1 October 2017 to 2026-11-27; built from the public yearly archive files, usfr/sam_full_slim.parquet). Nothing is estimated.

A first version of this lane was measured on an extract that is complete only from 1 October 2022. It missed tenders of 2018 to 2022 and so overstated the gate (it read 14 of 25 with none before, and counted a laboratory re-tender as a first tender). The numbers below replace it.

### What the gate is

A federal agency cannot build a large facility before its environmental review is done. The review leaves two dated notices in the Federal Register (federalregister.gov, open API):
- the **notice of intent** to prepare an environmental impact statement: the review starts, the agency names the project and the site;
- the **record of decision**: the review ends, the agency says yes.

Join rule: the same federal project, the solicitation title on SAM.gov names the facility or programme at the site named in the notice; every candidate was read by hand. A tender is a presolicitation, solicitation or combined synopsis; market soundings (sources sought) and award notices are counted separately.

### Gate A. Notice of intent (the review starts): WORKS, long lead

- Cohort: all 35 notices of intent published 2018-10-01 to 2024-07-03 by federal builders (Air Force, Navy, Missile Defense Agency, General Services Administration, Geological Survey, Food and Drug Administration) that name a facility to be built at a named site. Left out: airspace, training-range, land-disposal and fisheries reviews, grants, energy-department sites run by contractors, Postal Service vehicles (not bought on SAM.gov), and the 8 notices before October 2018 (their 12 months before are not fully in the data).
- First solicitation naming the facility came after the notice, none before: **18 of 35**. Median lead **631.5 days** (21 to 1,804); 5 within 12 months, 11 within 24 months.
- Already under tender before the notice: 2 of 35 (Hartford courthouse design, 359 days before; Sentinel missile programme facility, 394 days before).
- Nothing found by title: 15 of 35 (Columbus and the wildlife health center: only a market sounding; State Street Chicago; Eglin childcare; two Andersen reviews; Norton; Maui telescope; Vance; Kingsley; Sheppard; Old Town San Diego; Pearl Harbor dry dock; Muirkirk campus; Air National Guard beddowns without a named site).
- Baseline, the same windows mirrored: a solicitation naming the facility in the 12 months before the notice **1 of 35**, against 6 of 35 in the 12 months after; in the 24 months before **2 of 35**, against 12 of 35 after.
- A market sounding (sources sought) under the same solicitation number came first in 7 of the 18: a median 636 days after the notice and 78 days before the solicitation.
- Two awards came before the notice without a tender in the data: construction-management services for Grand Portage (45 days before) and a radar for the Guam defense system (249 days before).
- One of the 18 is weak: the only named purchase for the 492nd Special Operations Wing move is furniture (816 days).
- Pairs: 25 (the 18 first solicitations and 7 later ones of the same projects).

### Gate B. Record of decision (the review ends): NOT EARLY

- Cohort: 27 records of decision of federal buyers, 2022-07-05 to 2025-09-30, that name a facility or a purchase.
- First solicitation after the decision, none before: **5 of 27** (March 2 days, ex-Enterprise 246, Alcan 266, Lynden 294, Ebbing 617; median 266).
- Already under tender before the decision: **12 of 27** (T-7A training facility at Randolph 60 days before, MacDill hangars 69, International Falls 70, Laughlin 80, Dyess 158, Bridge of the Americas 284, Guam 334, CDC Roybal laboratory 336 and first in 2018, Tinian 430, Grand Portage 641, Hartford design 1,115, Sentinel).
- Nothing found by title: 10 of 27.
- Any new solicitation within 12 months after: 8 of 27. Within 12 months before: 9 of 27. No lift.
- Of the 14 projects that have both notices and a tender, 9 were tendered before the record of decision. The buyer tenders while the review is still running.
- Pairs: 5, all later tenders of projects after their decision (Ebbing training center, MacDill apron, Hartford design-build, second ex-Enterprise solicitation, Randolph shelters). The first tenders after a decision are already in gate A; each tender appears once.

### Worked examples (both ends fetched live on 2026-11-28, 19:47 UTC)

1. Air Force, F-35A wing at Tyndall. Notice of intent 2019-11-25, https://www.federalregister.gov/documents/2019/11/25/2019-25537/notice-of-intent-to-prepare-an-environmental-impact-statement-for-f-35a-wing-beddown-and-mq-9-wing → solicitation "Zone 1, F-35 Flightline Facilities, Tyndall" 2020-08-13, https://sam.gov/opp/f1554b3378a64a5b8a46e050fd118554/view. 262 days.
2. Air Force, B-21 main operating base (Ellsworth). Notice of intent 2020-03-06, https://www.federalregister.gov/documents/2020/03/06/2020-04593/notice-of-intent-to-prepare-an-environmental-impact-statement-for-the-b-21-main-operating-base-1-mob → presolicitation for the low-observable restoration facility 2021-02-03, https://sam.gov/opp/bc84b5310873427a8912876d82197a1b/view. 334 days; three more B-21 facility tenders followed at 495, 501 and 553 days.
3. General Services Administration, Bridge of the Americas land port of entry, El Paso. Notice of intent 2023-11-13, https://www.federalregister.gov/documents/2023/11/13/2023-24927/notice-of-intent-to-prepare-an-environmental-impact-statement-and-notice-of-public-scoping-meeting → design-build contract 2024-07-22, https://sam.gov/opp/d48f1e1b61004fb18dcb8fac3a3b61c8/view. 252 days, and 284 days before the record of decision.
4. General Services Administration, Alcan land port of entry, Alaska. Notice of intent 2023-04-07, https://www.federalregister.gov/documents/2023/04/07/2023-07304/notice-of-intent-to-prepare-an-environmental-impact-statement-and-public-scoping-meeting-and-request → design-build solicitation 2025-07-11, https://sam.gov/opp/f45d0e8e28bf449283ba9a186d4103f7/view. 826 days.
5. Why the decision is late: Air Force, KC-46A sixth main operating base. Notice of intent 2022-04-14, https://www.federalregister.gov/documents/2022/04/14/2022-08030/notice-of-intent-to-prepare-an-environmental-impact-statement-addressing-the-kc-46a-main-operating → hangars 1, 4 and 5 at MacDill 2024-01-19, https://sam.gov/opp/a185bcdb53cc4124a493e5078a5297f7/view, 645 days after the notice and 69 days before the record of decision of 2024-03-28 (https://www.federalregister.gov/documents/2024/03/28/2024-06660/record-of-decision-for-the-kc-46a-sixth-main-operating-base-beddown). Only the apron tender came after it (2024-06-12, https://sam.gov/opp/b2e619e107bd44e4878d5e085f5e74e1/view, 76 days).

### What failed

- The record of decision as a lead (above).
- The first measurement on the thin extract. Three things changed with the full data: Hartford and International Falls were tendered before their notices, the Roybal laboratory had been tendered in 2018 and 2021, and the T-7A training facility at Randolph was under tender 60 days before its decision.
- Reviews whose title names a programme without a site (Air National Guard beddowns): SAM titles cannot be tied to one notice.
- Pearl Harbor dry dock, Davison airfield, Letcher County prison: no construction solicitation found by title.

### Supplier rule

Read the Federal Register for notices of intent of the Air Force, the Navy and the General Services Administration that name a building project at a site. About half are followed by a solicitation naming the facility, typically 1.5 to 2 years later; almost none has one before. Do not wait for the record of decision: most tenders are out before it.

### Files

usfr/job/ and usfr/job2/ (Federal Register downloads), usfr/projects.json (the 40 projects with both notice dates), usfr/scripts/proj_scan.py and usfr/proj_cand.json (SAM candidates per project, read by hand), usfr/samold/ (archive slimming), usfr/sam_full_slim.parquet, usfr/vjob/v/ (live answers of both ends), usfr/pairs.csv (30 pairs).

---

## Detail: Norway, external quality assurance of large state projects (KS2 and KS1)

### What the trace is

Every Norwegian state investment above 1 billion kroner (300 million for IT projects) must pass two outside reviews before the money is voted. KS1 reviews the choice of concept, years ahead. KS2 reviews the cost and the plan of the worked-out project just before the government asks parliament for the money. The reviews are written by private consultancies under a framework agreement of the Ministry of Finance. Who says yes: an independent reviewer, then parliament.

### Where it is public

The research programme Concept at the university NTNU keeps one public list of all reports, with project name, year, ministry and a link to the report file: https://www.ntnu.no/concept/ks-rapporter (445 reports on 28 Nov 2026). The link of every file carries its upload time stamp, and the server answers with the same Last-Modified date. We use that upload date as the signal date: the report was provably on the public server from that day.

Two things had to be handled. First, the whole archive was uploaded again on 24 to 26 May 2023, so for old reports the stamp is not the first public day; we kept only reports whose upload year is the report year or the year after. Second, the public (redacted) report is released months after it is written: the Grieg Academy report is dated 8 March 2024 in its file name and was uploaded on 28 June 2024; the immigration IT report is dated 25 June 2024 and was uploaded on 20 January 2025. So the public signal comes later than the gate itself.

### How it is joined

One sentence: a tender on TED belongs to the report when its title names the reviewed project and the buyer is the state body that runs it. Each project got a search pattern in Norwegian and English (TED titles of Norwegian notices are mostly English), run over all 45,761 Norwegian notices on TED from 2 January 2023 to 27 November 2026; every hit was read by hand. Framework and running contracts that only mention a place or a system were thrown out. Only competition notices count; market soundings are noted but not counted.

### Numbers, KS2 (the review before the money)

Cohort: 17 single named projects with a KS2 report uploaded between 30 January 2023 and 12 September 2025 (supplementary analyses and financing packages of city toll rings left out). TED was searched from January 2023.

- A tender naming the project within 12 months after the upload: 7 of 17.
- Of these, a first tender (none seen before the upload): 4 of 17 within 12 months, 6 of 17 at any distance. Leads of the six: 8, 24, 46, 73, 471 and 490 days, median 59.5 days.
- Already under tender before the upload: 5 of 17 (56, 95, 38, 121 days before, and one ongoing project). In each case what was bought before the report was the client's own consultants or site managers, not the building contract.
- No tender naming the project found: 6 of 17.
- Baseline, the 10 projects uploaded from January 2024 on (a full 12 months of TED before them): tender within 12 months after 5 of 10, within 12 months before 3 of 10.

Verdict: WEAK, the numbers are small and the edge over the baseline is thin (5 of 10 against 3 of 10). It works for road projects of the state road agency, where the works tender came 24 and 46 days after the report was public and nothing came before, and it is short notice. For state buildings the client's advisers are bought before the report and the report says nothing new. Five more KS2 reports were uploaded in 2026 and have no full year behind them yet: for two (a prison extension and a harbour approach) the main tender was out 673 and 905 days before the report became public; for one IT programme the consultancy tender came 62 days after.

| Project | Report uploaded | First tender naming it | Days | Before the upload |
|---|---|---|---|---|
| County road Kjerringsund link | 2023-01-30 | none found | | none |
| Schengen IT systems | 2023-02-15 | none found | | none |
| E39 Ålesund-Molde, stage 1 | 2023-03-30 | none found | | none |
| NTNU campus consolidation | 2023-10-03 | 2023-11-02 building contract | 30 | consultants 95 days before |
| Arna-Stanghelle road and rail | 2023-10-18 | 2025-01-31 | 471 | none |
| Informed pension choices (IT) | 2023-12-01 | none found | | none |
| New courthouse in Bergen | 2023-12-12 | 2024-06-14 | 185 | consultants 56 days before |
| Altinn modernisation (IT) | 2024-01-24 | none within 12 months | | ministry's own adviser 121 days before |
| Jan Mayen new main building | 2024-05-24 | none after | | construction management 38 days before |
| Grieg Academy | 2024-06-28 | 2025-10-31 | 490 | none |
| Future tax collection, step 2 (IT) | 2024-09-26 | none found | | none |
| National road 13 Lovraeidet-Rødsliane | 2024-10-14 | 2024-11-07 turnkey contract | 24 | none |
| Andenes harbour | 2024-10-30 | none found | | none |
| Immigration administration IT | 2025-01-20 | 2025-01-28 programme assurance | 8 | none |
| New government quarter, stage 2 | 2025-04-09 | 2025-06-24 | 76 | ongoing, many before |
| E45 Kløfta | 2025-05-02 | 2025-06-17 site rig; 2025-10-09 preparatory works | 46 | none |
| Future customs processing (IT) | 2025-09-12 | 2025-11-24 quality assurance | 73 | none |

### Numbers, KS1 (the concept review, years ahead)

Cohort: 19 single named concepts with a KS1 report uploaded between 12 October 2023 and 31 October 2025.

- A tender naming the project within 12 months after the upload: 1 of 19 (Stavanger courthouse, architect for the preliminary project, 319 days).
- At any distance so far: 3 of 19 (319, 392 and 569 days; the last two are the customs and the welfare-payments IT programmes, which meanwhile also passed KS2).
- Within 12 months before the upload: 0 of 19.

Verdict: TOO EARLY for a 12-month window and too thin to call. KS1 is a 1 to 2 year watch signal: it names the concept and the cost range long before anything is bought, and most concepts have not reached a tender yet.

### Three worked examples

- National road 13 Lovraeidet-Rødsliane. Report uploaded 2024-10-14: https://www.ntnu.no/documents/1261860271/1261975586/KS2+av+forprosjekt+for+RV.+13+Lovraeidet-R%C3%B8dsliane_sladdet+sluttrapport.pdf/4a86a857-54bb-ca58-2997-520056e7dbff?t=1728908360604 . Tender 2024-11-07, 24 days later, "National road 13 Lovraeidet – Rødsliane, turnkey contract" (Statens vegvesen): https://ted.europa.eu/en/notice/-/detail/679294-2024
- E45 Kløfta (Alta). Report uploaded 2025-05-02: https://www.ntnu.no/documents/1261860271/1261975586/KS2+Rapport+E4+Kl%C3%B8fta+_Skjult+innhold+25.04.25_Skjult+innhold.pdf/4fb35ad2-1e1b-9573-9b3c-4ce1d757a460?t=1746189416112 . Tender 2025-06-17, 46 days later, "The hire of a housing and construction rig E45 Kløfta Alta." (Statens vegvesen): https://ted.europa.eu/en/notice/-/detail/391464-2025
- Joint road and rail project Arna-Stanghelle (E16 and Vossebanen). Report uploaded 2023-10-18: https://www.ntnu.no/documents/1261860271/1261975586/Rapport+KS2+Arna+Stanghelle_Skjult+innhold.pdf/3771cbc1-cafc-0d38-5a66-cbb20fd10465?t=1697611389390 . Tender 2025-10-02, 715 days later, "Joint project Arna - Stanghelle E01 Preparatory works road and tunnel." (Statens vegvesen): https://ted.europa.eu/en/notice/-/detail/645990-2025

All 19 pairs are in pairs.csv (18 from KS2, 1 from KS1). Each report file was fetched live on 28 Nov 2026 at 20:05 UTC (11 files, all answered 200 as PDF with a Last-Modified equal to the upload date). The tender ends are TED notices.

### What failed

- The upload stamp of old reports is the mass re-upload of May 2023, not the first public day; such reports were left out, which is why the cohort starts in 2023.
- IT programmes are bought mostly through existing framework agreements and dynamic purchasing systems, whose notices do not name the programme: 4 of the 7 IT projects have no tender naming them.
- Defence projects are on the list by name only, with no report file and no date: not measurable.
- The council that reviews state IT projects below the KS threshold (Digitaliseringsrådet): its list of reviewed projects could not be fetched (the site returned an empty page shell to our fetches). Not measured.

---

## Detail: Germany, Bavaria's hospital building programme (health)

### What the trace is

In Germany the federal states pay for hospital buildings. Bavaria does it through a yearly hospital building programme. A building phase of a hospital passes two public yeses of the funder. First the state cabinet admits the project to a future programme year, one to five years ahead; the health ministry publishes the full list the same day (hospital, building phase, eligible cost, programme year). Later, in the year the money starts to flow, the project appears in the yearly programme in the official gazette with the mark NA (new entry). Who says yes: the funder (state cabinet, then the two ministries).

### Where it is public

- Cabinet list: press release of the Bavarian health ministry, for example https://www.stmgp.bayern.de/gerlach-und-fueracker-starkes-investitionspaket-fuer-bayerische-krankenhaeuser-ministerrat/ (16 July 2024, 11 projects) and https://www.stmgp.bayern.de/gerlach-und-fueracker-kraeftiger-investitionsschub-fuer-bayerische-krankenhaeuser/ (8 July 2025, 9 projects).
- Yearly programme: Bayerisches Ministerialblatt, for example https://www.verkuendung-bayern.de/baymbl/2023-411/ (16 August 2023), https://www.verkuendung-bayern.de/baymbl/2024-344/ (24 July 2024), https://www.verkuendung-bayern.de/baymbl/2025-316/ (30 July 2025). Each lists about 100 running projects; 16, 7 and 9 of them carry the mark NA.

### How it is joined

Trade tenders of a hospital building site almost never name the building phase ("Estricharbeiten", "VE 407 Lüftung"), so the measure is taken per hospital site. One sentence: a tender belongs to the signal when it is a building works or building design tender (CPV 45 or 71) whose buyer is the operator of the hospital named in the list, restricted to the named site where the operator runs several. Counted on all 23,562 German hospital and clinic tender notices on TED from January 2023 to November 2026. Eight notices that matched by name but belong to another town or hospital were removed by hand.

### Numbers

Yearly programme, new entries (32 building phases in the programmes 2023, 2024 and 2025):

- A works or design tender of that hospital site within 12 months after the gazette: 18 of 32. First one a median 50.5 days after.
- Within 12 months before the gazette: 15 of 32 (the 2023 programme has only 7.5 months of TED before it). On the 16 entries of 2024 and 2025, which have a full year on both sides: 9 of 16 after, 8 of 16 before.
- 13 of the 32 sites tendered on both sides; 5 only after; 2 only before; 12 not at all (private operators and small projects do not publish on TED).

Cabinet list (20 building phases admitted on 16 July 2024 and 8 July 2025):

- Within 12 months after: 10 of 20. Within 12 months before: 12 of 20.

Verdict: NOT EARLY, at either step. A hospital that gets a new building phase paid is a hospital that is already building: the same site tenders trades for the previous phase before the yes and for the next one after it, and the notices do not say which phase they belong to. Design teams are bought before the cabinet decides, because the application needs a design (Kreisklinik Wörth: four design tenders 351 days before the cabinet list; Neustadt a. d. Aisch: 90 days before). The signal is real only where a tender names the phase, and there are few of those: 6 pairs.

Programme 2023 (gazette 2023-08-16), new entries: tenders of the site in the 12 months before and after, and days to the first one after

| Hospital | Building phase | Before | After | First after (days) |
|---|---|---|---|---|
| Danuvius Klinik Pfaffenhofen | Erweiterung (Neubau u. Bestandsumbau) | 0 | 0 |  |
| Klinikum Starnberg | Anbau und Sanierung Kinderklinik, Neonatologie u. Wöchnerinnen | 0 | 0 |  |
| Marianne-Strauß-Klinik | Bauabschnitt 2 (Anpassung Bestand) | 6 | 10 | 54 |
| Klinikum Landshut | Neubau Allgemeinpflege, Bauabschnitt 2 | 6 | 10 | 20 |
| DONAUISAR Klinikum Dingolfing | Neubau OP-Zentrum | 0 | 0 |  |
| Krankenhaus Barmherzige Brüder Regensburg | Ersatzneubau Berufsfachschulzentrum | 0 | 0 |  |
| Asklepios Klinik Oberviechtach | Ersatzneubau | 0 | 0 |  |
| Bezirkskrankenhaus Bayreuth | Neubau Klinik für Kinder- u. Jugendpsychiatrie | 0 | 2 | 205 |
| REGIOMED Klinikum Coburg | Neubau | 1 | 2 | 54 |
| Krankenhaus Rummelsberg, Schwarzenbruck | Neubau Wichernhaus | 1 | 15 | 44 |
| Kreisklinik Roth | Sanierung, 2. Bauabschnitt (Erweiterung u. Sanierung Mittelbau) | 0 | 8 | 2 |
| Main-Klinik Ochsenfurt | Sanierung, 2. Bauabschnitt (insb. Umbau Südflügel u. Technikzentrale) | 17 | 11 | 16 |
| Klinik Vincentinum Augsburg | Neustrukturierung Bauteil B | 3 | 0 |  |
| Klinikum Memmingen | Ersatzneubau (einschließlich Bezirkskrankenhaus) | 1 | 7 | 299 |
| Stiftungsklinik Weißenhorn | Erweiterungsbau Nord | 0 | 5 | 162 |
| Donau-Ries-Klinik Donauwörth | Erweiterung / Anpassung OP-Bereich u. Intensiv - versorgung | 0 | 0 |  |

Programme 2024 (gazette 2024-07-24), new entries: tenders of the site in the 12 months before and after, and days to the first one after

| Hospital | Building phase | Before | After | First after (days) |
|---|---|---|---|---|
| Klinikum Ingolstadt | Bauabschnitt P 1 (Ersatzneubau Psychiatrie, Teil 1) | 10 | 14 | 16 |
| Artemed Klinikum München Süd, München | Sanierung Bettenstationen | 0 | 0 |  |
| Krankenhaus Landshut-Achdorf | Bauabschnitt 7 (Restausbau Intensivpflege u. Versorgung, AöR -La.KUMed | 0 | 3 | 250 |
| Klinikum Passau | Sanierung und Erweiterung Bettenhaus Bauteil 3 | 5 | 2 | 40 |
| Klinikum am Europakanal Erlangen | Gesamtneustrukturierung, Bauabschnitt 1 (insb. AöR Ersatzneubau Pflege | 5 | 5 | 322 |
| Klinikum Nürnberg | Errichtung Zentrum für seelische Gesundheit, Bauabschnitt 2 (Pflegeber | 1 | 15 | 72 |
| Psychiatrische Tagesklinik am Krankenhaus Aichach | 2,35 NA, nfB - Errichtung | 0 | 0 |  |

Programme 2025 (gazette 2025-07-30), new entries: tenders of the site in the 12 months before and after, and days to the first one after

| Hospital | Building phase | Before | After | First after (days) |
|---|---|---|---|---|
| kbo-Inn-Salzach-Klinikum Wasserburg am Inn | Neustrukturierung, Bauabschnitt 3a (Errichtung Bauteil C mit Verbindun | 4 | 0 |  |
| RoMed Klinik Prien am Chiemsee | Ersatzneubau Funktionstrakt mit Zentral-OP | 2 | 12 | 47 |
| Kinderklinik Dritter Orden Passau | Erweiterung u. Neustrukturierung pädiatrische PSO u. Neubau Berufsfach | 0 | 0 |  |
| Kreiskrankenhaus Freyung | Gesamtsanierung, Bauabschnitt 5 (Pflege, Arzt- dienst) | 10 | 4 | 7 |
| Krankenhaus St. Josef Regensburg | Strukturverbesserung, 1. Bauabschnitt (Errichtung Urologisches Eingrif | 0 | 2 | 317 |
| Klinikum Neumarkt | Strukturverbesserung, 1. Bauabschnitt (Vorab- maßnahmen) | 31 | 18 | 26 |
| Klinikum Bamberg | Neubau Zentrallabor | 0 | 0 |  |
| ANregiomed Klinikum Ansbach | Bauabschnitt 6 (Neubau insb. für Arztdienst, Dialyse u. Verwaltung, Au | 0 | 0 |  |
| Klinik König-Ludwig-Haus, Würzburg | Neustrukturierung Orthopädie, 1. Bauabschnitt (Neubau Südflügel) | 0 | 0 |  |

Cabinet lists: tenders of the site in the 12 months before and after

| Cabinet date | Hospital | Building phase | Before | After | First after (days) |
|---|---|---|---|---|---|
| 2024-07-16 | Kreiskrankenhaus Freyung | Gesamtsanierung, Bauabschnitt 5 (Pflege, Arztdienst) | 0 | 10 | 184 |
| 2024-07-16 | Krankenhaus St. Josef Regensburg | Strukturverbesserung, 1. Bauabschnitt (Urologisches Eingriffszentrum) | 0 | 0 |  |
| 2024-07-16 | Klinikum Ingolstadt | Ertüchtigung Warentransportsystem | 0 | 0 |  |
| 2024-07-16 | München Klinik Bogenhausen | Bauabschnitt 3 (Bestandssanierung Allgemeinpflege) | 6 | 3 | 44 |
| 2024-07-16 | Klinikum Neumarkt | Strukturverbesserung, 2. Bauabschnitt (Notfallzentrum, Herzkatheterlab | 13 | 27 | 97 |
| 2024-07-16 | Bezirkskrankenhaus Günzburg | Neubau Klinik für Psychiatrie, Teilbereich 2 | 7 | 26 | 69 |
| 2024-07-16 | InnKlinikum Altötting | Bauabschnitt 3.2 (Endoskopie, zentrale Notaufnahme) | 0 | 0 |  |
| 2024-07-16 | Klinik Kitzinger Land, Kitzingen | Sanierung, 3. Bauabschnitt (Neubau Bettenhaus) | 1 | 0 |  |
| 2024-07-16 | Sana Klinikum Hof | Sanierung, Bauabschnitt 3 (Intensivpflege, Notaufnahme, Hubschrauberla | 6 | 0 |  |
| 2024-07-16 | Klinik Neustadt a. d. Aisch | Neubau Pflegetrakt mit Labor und Verwaltung | 1 | 1 | 15 |
| 2024-07-16 | Bezirkskrankenhaus Werneck | Neustrukturierung, Bauabschnitt 1 (Ersatzneubau Haus K) | 0 | 0 |  |
| 2025-07-08 | Klinikum Nürnberg, Betriebsstätte Süd | Bauabschnitt 3 (Kinderklinik, Aufnahme Chirurgie, Physiotherapie) | 41 | 27 | 2 |
| 2025-07-08 | Klinikum Freising | Bauabschnitt 4a (Ersatzneubau Bauteil C Ost) | 2 | 0 |  |
| 2025-07-08 | Kreisklinik Wörth a.d. Donau | Strukturverbesserung, 1. Bauabschnitt (Erweiterung Nord) | 4 | 0 |  |
| 2025-07-08 | Klinik Fränkische Schweiz, Ebermannstadt | Erweiterung Psychosomatik | 0 | 0 |  |
| 2025-07-08 | Klinik Mindelheim | Bauabschnitt 2 (Pflegeneubau) | 0 | 4 | 42 |
| 2025-07-08 | Klinikum Landsberg am Lech | Bauabschnitt 7 (Funktionsneubau West) | 10 | 4 | 17 |
| 2025-07-08 | Klinikum St. Marien Amberg | Strukturverbesserung, 1. Bauabschnitt (Kinderklinik, Entbindung, Inten | 20 | 8 | 23 |
| 2025-07-08 | Bezirksklinik Rehau | Gesamtausbau (Neubau Pflegebereiche, Sanierung Bestand) | 0 | 0 |  |
| 2025-07-08 | Klinikum am Europakanal Erlangen | Bauabschnitt 2 (Ersatzneubau psychiatrische Pflegebereiche) | 4 | 1 | 8 |

### Three worked examples (tender names the phase, nothing for that phase before)

- Kreiskrankenhaus Freyung, Gesamtsanierung, Bauabschnitt 5 (Pflege, Arztdienst). Signal 2024-07-16: https://www.stmgp.bayern.de/gerlach-und-fueracker-starkes-investitionspaket-fuer-bayerische-krankenhaeuser-ministerrat/ . Tender 2025-01-16, 184 days later, "420 FreyBA6_ Krankenhaus Freyung – 5. BA BauPr / 6. BA der Gesamtsanierung_3110-01 Baumeister und VM" (Kliniken am Goldenen Steig gGmbH): https://ted.europa.eu/en/notice/-/detail/30027-2025
- Kreisklinik Roth, Sanierung, 2. Bauabschnitt (Erweiterung und Sanierung Mittelbau). Signal 2023-08-16: https://www.verkuendung-bayern.de/baymbl/2023-411/ . Tender 2023-08-18, 2 days later, "Abbruch BA2" (Kreisklinik Roth): https://ted.europa.eu/en/notice/-/detail/501009-2023
- Bezirkskrankenhaus Bayreuth, Neubau Klinik für Kinder- und Jugendpsychiatrie. Signal 2023-08-16: https://www.verkuendung-bayern.de/baymbl/2023-411/ . Tender 2024-03-08, 205 days later, "ZV - Bezirk Oberfranken - Neubau Kinder- und Jugendpsychiatrie am Bezirkskrankenhaus Bayreuth - Fachplanung Technische Ausrüstung" (Bezirk Oberfranken namens und im Auftrag der GeBO): https://ted.europa.eu/en/notice/-/detail/142128-2024

### What failed

- The join by building phase: trade notices carry only the trade name, so most tenders cannot be tied to the phase that was admitted. Measured per hospital site the signal has no edge over the baseline.
- The cabinet list of July 2023 and earlier: the ministry's list files of those years are no longer online (the old links redirect), and the state chancellery pages returned empty answers to our fetches. Only the 2024 and 2025 lists were measured; the 2026 list (13 projects, 21 July 2026) has no full year behind it.
- Private hospital operators on the list (4 of the 32 new entries) publish nothing on TED.

---

## Detail: Germany, Hessen: state grants for fire vehicles and fire stations

### What the trace is

A German municipality buys its fire engines itself, but the state pays part of the price, and state budget law forbids starting the purchase before the grant is decided. So the funder's yes comes first. In Hessen the interior ministry hands the grant decision (Zuwendungsbescheid) to the municipality and publishes a press release the same day: municipality, fire brigade, vehicle type (for example StLF 20, HLF 20, DLAK 23/12, TLF 4000), grant amount, often the planned total cost. Who says yes: the funder (state interior ministry).

### Where it is public

- Press archive of the Hessen interior ministry: https://innen.hessen.de/presse (1,474 releases from 3 January 2024 to 27 November 2026; 304 of them about a fire vehicle).
- Yearly list of all fire-protection grants, published after the grant year on the state fire service portal: https://feuerwehr.hessen.de/sites/feuerwehr.hessen.de/files/2025-01/brandschutzfoerderung-2024-public.pdf (grants of 2024, published 28 January 2025, 229 rows) and https://feuerwehr.hessen.de/sites/feuerwehr.hessen.de/files/2026-03/brandschutzfoerderung_2025_public.pdf (grants of 2025, published 10 March 2026, 192 rows).

### How it is joined

One sentence: a tender belongs to the signal when its buyer is the municipality (or county) named in the press release and it is for the vehicle type named in the press release. Counted on all 10,492 German fire-vehicle tender notices on TED from January 2023 to November 2026 (vehicle code 341442 or a fire-vehicle word in the title), first notice per procedure. Releases about a vehicle that was already delivered (handover, commissioning) are left out: 11 of them. Every matched pair was read by hand; one wrong match (a neighbouring town named in the text) was removed.

### Numbers

Press release on the day of the grant decision (58 releases from 3 January 2024 to 27 November 2025, so each has 12 months behind it):

- A tender for that vehicle type by that municipality within 12 months after: 22 of 58 (38%). First one a median 142 days after.
- Within the 12 months before: 4 of 58 (7%). No release had a tender on both sides.
- Followed at any distance so far: 28 of 58, median 216 days. Releases of 2024: 16 of 26 followed so far, 0 of 26 tendered before; the leads run from 70 to 554 days.
- Not followed: 25 of 58. Vehicles under the EU threshold (command vehicles, small logistics trucks) are tendered nationally and never reach TED; some grants of late 2025 are still inside their window.
- All 106 grant releases to 27 November 2026: 34 followed so far, 7 tendered in the 12 months before.

Verdict: WORKS. Five times the baseline, four to five months of lead, and the release names the exact vehicle type the tender will ask for.

By vehicle type (the 58 releases; followed within 12 months):

| Vehicle type | Releases | Followed |
|---|---|---|
| StLF 20 (crew fire engine) | 21 | 11 |
| DLAK 23/12 (turntable ladder) | 11 | 5 |
| HLF (rescue fire engine) | 10 | 3 |
| TLF (tanker fire engine) | 5 | 1 |
| GW-L (logistics truck) | 3 | 1 |
| GW-G (hazmat truck) | 3 | 0 |
| RW (rescue truck) | 2 | 0 |
| ELW (command vehicle) | 1 | 0 |
| WLF (hook-lift truck) | 1 | 0 |
| LF (fire engine) | 1 | 1 |

Yearly list (the same grants, published once a year after the grant year):

- List of 2024 grants, published 28 January 2025, 55 heavy vehicles bought by the municipality itself: 24 of 55 tendered within 12 months after the list, 12 of 55 in the 12 months before. Median 203 days.
- List of 2025 grants, published 10 March 2026, 62 heavy vehicles: 17 of 62 tendered in the 262 days since, 18 of 62 in the 12 months before.
- Verdict: LATE. The list arrives when a third of the vehicles are already out to tender. It is still the only complete list (the press releases cover about half of the heavy vehicles), and for the 2024 grants it was early for 24 vehicles.
- Vehicles the state buys centrally for the municipalities (marked "Landesbeschaffung" in the list: 60 rows in 2024) are left out; the municipality does not tender them.

Fire stations (41 releases to 27 November 2025 about a grant for building or extending a fire station; all 6,073 German building and design notices that mention a fire brigade):

- Building works tender by that municipality within 12 months after: 4 of 41. Before: 6 of 41.
- Design tender: 4 of 41 after, 2 of 41 in the 12 months before, 12 of 41 at any time before (500 to 1,300 days earlier).
- Verdict: NOT EARLY. The grant application needs a finished design, so the design team is bought years before the grant; the works tenders that follow are mostly below the EU threshold and not on TED.

### Three worked examples

- Kaufungen, rescue fire engine HLF 20. Signal 2024-07-12: https://innen.hessen.de/presse/kaufungen-erhaelt-mehr-als-80000-euro-fuer-ein-neues-einsatzfahrzeug . Tender 2024-11-29, 140 days later, "Lieferung Hilfeleistungslöschgruppenfahrzeug 20" (Gemeinde Kaufungen): https://ted.europa.eu/en/notice/-/detail/728426-2024
- Wetzlar, turntable ladder DLAK 23/12. Signal 2024-09-20: https://innen.hessen.de/presse/neues-drehleiterfahrzeug-fuer-die-freiwillige-feuerwehr-wetzlar . Tender 2025-02-04, 137 days later, "Hubrettungsfahrzeug Typ DLAK 23 12 und feuerwehrtechnische Beladung" (Magistrat der Stadt Wetzlar): https://ted.europa.eu/en/notice/-/detail/75234-2025
- Groß-Gerau, fire engine LF 10 for the Dornheim brigade. Signal 2025-01-17: https://innen.hessen.de/presse/neues-loeschfahrzeug-staerkt-freiwillige-feuerwehr-in-gross-gerau-dornheim . Tender 2025-02-05, 19 days later, "Feuerwehr 1/2025 LF-10 Dornheim" (Magistrat der Kreisstadt Groß-Gerau): https://ted.europa.eu/en/notice/-/detail/79923-2025

### The same gate in Baden-Württemberg

The four district governments publish the yearly fire service grants in a press release with annexes. Only projects of cities and counties are named; the municipal projects are paid through the county as one sum. Karlsruhe district, annex of 30 June 2023 (https://rpk.baden-wuerttemberg.de/fileadmin/RP-Internet/Karlsruhe/_DocumentLibraries/PresseAnhang/230630_Anhang_2_UEbersicht_Projekte_2023_direkt_durch_RPK.pdf): 8 named vehicle rows, 2 tendered within 12 months, 5 so far, 1 in the 12 months before. One row is exact to the count: "14 Hilfeleistungslöschgruppenfahrzeuge" for Mannheim, tender "Liefern von 14 Hilfeleistungslöschfahrzeuge (14 HLF 20)" 367 days later: https://ted.europa.eu/en/notice/-/detail/387141-2024 . The 2024 annex has 6 vehicle rows, 1 tendered within 12 months; its publication day is taken from the file name (8 August 2024) and was not confirmed on a dated page, so it is not in the pairs file. Verdict: too few named rows to measure.

### What failed

- The yearly list as an early signal: it is published after the grant year.
- Fire stations: design bought long before the grant, works below the EU threshold.
- Press releases before 2024: the ministry's archive starts on 3 January 2024.
- Baden-Württemberg, Stuttgart, Tübingen and Freiburg districts: the annexes give one sum per county, no project names.
- The list of 2023 grants in Hessen: not found at the address pattern of the later lists.

---

## Detail: Germany, Bavaria: district-government grants for fire vehicles, roads and fire stations

### What the trace is

The same gate as Hessen (gates 108 to 110), in a second state. In Bavaria the seven district governments (Regierungen) decide the state grant for a municipal fire vehicle; budget law forbids ordering before the grant is decided. Two of them, Unterfranken and Niederbayern, published one press release per grant: municipality, county, fire brigade, vehicle type (for example HLF 10, LF 20 KatS, TLF 3000, DLA(K) 23/12) and the amount. Who says yes: the funder. The Oberfranken district government publishes the same kind of release for road and bridge grants (Straßenbauförderung).

### Where it is public

- Regierung von Unterfranken, press archive: https://www.regierung.unterfranken.bayern.de/presse/pressemitteilungen/archiv/index.php (1,120 releases; fire grants 87 in 2020, 88 in 2021, 64 in 2022, 50 in 2023, 4 in 2024).
- Regierung von Niederbayern, press archive: https://www.regierung.niederbayern.bayern.de/presse/pressemitteilungen/archiv/index.php (912 releases; fire grants 92 in 2021, 41 in 2022, 55 in 2023, 25 in 2024, the last on 15 May 2024).
- Regierung von Oberfranken, press releases: https://www.regierung.oberfranken.bayern.de/presse/pressemitteilungen/index.php (road and bridge grants: 69 releases from 31 March 2023 to 2 November 2026).
- The other four district governments (Oberbayern, Schwaben, Mittelfranken, Oberpfalz) publish no release per fire-vehicle grant (0 to 2 found in each archive since 2023).

### How it is joined

One sentence: a tender belongs to the signal when its buyer is the municipality (or county) named in the press release and it is for the vehicle type named in the press release. Counted on the 10,492 German fire-vehicle tender notices on TED from January 2023 to November 2026, first notice per procedure. Every match was read by hand. Only contract notices count as the tender (one prior information notice, Spiegelau, was replaced by the contract notice 13 days later). Removed: two towns of the same name in another state (Hofheim am Taunus, Bernried am Starnberger See). Added by hand, because the tender title names the municipality but another body is the buyer: one tender for three engines (Aidhausen, Gädheim, Theres) and one for four forest-fire tankers (Landkreis Aschaffenburg and Wörth am Main). Three releases misspell or shorten the municipality (Straßkrichen, Aigslbach, St. Englmar); the correct name was used. Same-name municipalities inside Bavaria (Tiefenbach, Neukirchen, Bernried, Roßbach, Bruckberg) were checked by the buyer's postcode in the federal notice service.

### Numbers

All 84 releases about a vehicle with a named type, 5 January 2023 to 15 May 2024 (each has more than 12 months behind it):

- A tender for that vehicle type by that municipality within 12 months after: 60 of 84 (71%). First one a median 153.5 days after; middle half 97 to 239 days; 15 within 90 days, 35 within 180 days.
- Within the 12 months before, same rule: 3 of 84 (Haßfurt 117 days before, Passau 8 days, Vilsbiburg 6 days). One release (Vilsbiburg) has a tender on both sides.
- The before window of the 2023 releases reaches into 2022, where TED titles show only the product code. Counting every 2022 fire-vehicle tender of the same buyer as a "before", whatever the vehicle: at most 9 of 84.
- Followed at any distance so far: 65 of 84. Not followed: 17 of 84.
- Vehicles above the EU threshold only (without crew buses, multi-purpose vehicles and small pump vehicles): 58 of 73 (79%) after, 2 of 73 before (at most 6).
- Unterfranken: 18 of 30 after, 1 before, median 119.5 days. Niederbayern: 42 of 54 after, 2 before, median 188.5 days.

By vehicle type (releases, followed within 12 months, tendered in the 12 months before):

| Vehicle type | Releases | After | Before |
|---|---|---|---|
| LF (fire engine) | 23 | 20 | 0 |
| HLF (rescue fire engine) | 21 | 19 | 1 |
| TLF (tanker fire engine) | 14 | 11 | 0 |
| DLAK 23/12 (turntable ladder) | 7 | 4 | 1 |
| GW-L (logistics truck) | 6 | 2 | 0 |
| TSF (small pump vehicle) | 5 | 2 | 1 |
| MZF (multi-purpose vehicle) | 4 | 0 | 0 |
| MTW (crew bus) | 2 | 0 | 0 |
| RW (rescue truck) | 2 | 2 | 0 |

Pairs from these releases: 63 (first tender after the release, up to 24 months; the release with a tender on both sides is left out).

### Three worked examples

1. Markt Essenbach, HLF 10 for the Altheim brigade. Signal 23 April 2024: https://www.regierung.niederbayern.bayern.de/presse/pressemitteilungen/archiv/01460/index.html ("124.150 Euro für neues Hilfeleistungs-Löschgruppenfahrzeug der Freiwilligen Feuerwehr Altheim"). Tender 2024-08-09, 108 days later: https://ted.europa.eu/en/notice/-/detail/480345-2024 ("Lieferung eines Hilfeleistungslöschgruppenfahrzeuges HLF 10 mit Beladung für den Markt Essenbach, Lkr. Landshu").
2. Markt Hösbach, turntable ladder. Signal 5 April 2023: https://www.regierung.unterfranken.bayern.de/presse/pressemitteilungen/archiv/2023/074/index.html ("Markt Hösbach erhält 236.300 Euro für die Beschaffung einer Drehleiter für die Freiwillige Feuerwehr"). Tender 2023-05-26, 51 days later: https://ted.europa.eu/en/notice/-/detail/314057-2023 ("Lieferung einer Drehleiter DLAK 23/12 für den Markt Hösbach").
3. Three grants, one tender. On 30 May 2023 the district government granted an HLF 10 each to Gädheim, Aidhausen and Theres (https://www.regierung.unterfranken.bayern.de/presse/pressemitteilungen/archiv/2023/099/index.html and the two releases before it). Tender 2023-09-27, 120 days later: https://ted.europa.eu/en/notice/-/detail/580796-2023 ("Lieferung von drei Hilfeleistungslöschgruppenfahrzeugen HLF10 für die Feuerwehren Aidhausen, Gädheim-Ottendorf, Obertheres"). A supplier who read the three releases knew the lot size four months ahead.

Shortest lead: Landkreis Aschaffenburg, three forest-fire tankers, release 16 May 2023 (https://www.regierung.unterfranken.bayern.de/presse/pressemitteilungen/archiv/2023/091/index.html), tender 6 days later (https://ted.europa.eu/en/notice/-/detail/305471-2023).

### The same gate on the releases of 2021 and 2022 (looser rule)

For tenders before 2023 TED shows only the product code as title, so the vehicle type cannot be matched. Looser rule, the same on both sides: any fire-vehicle contract notice (product code 3414421x) whose buyer is the municipality (or county) named in the release. Tender side: 11,661 German TED notices of 2020 to 2022 with fire-vehicle codes from the TED search API plus the 2023 to 2026 mirror. Wrong buyers of the same name in other states or regions were removed by hand (for example Kirchheim unter Teck, Landau in der Pfalz, Zell (Mosel)); buyers that only share an administrative union with the municipality do not count.

- 205 releases about a vehicle with a named type, 11 January 2021 to 23 December 2022 (Unterfranken 113, Niederbayern 92).
- A fire-vehicle tender of that municipality within 12 months after: 122 of 205 (60%). First one a median 107.5 days after; middle half 49 to 174 days.
- Within the 12 months before: 24 of 205 (12%). 15 releases have one on both sides (cities that buy every year: Würzburg, Passau, Pocking).
- Vehicles above the EU threshold only: 102 of 132 (77%) after, 15 of 132 (11%) before. HLF 39 of 45, LF 30 of 33, turntable ladders 9 of 12.
- Releases of 2021: 64 of 121 after, 17 before. Releases of 2022: 58 of 84 after, 7 before.

Pairs added from this cohort: 91 (vehicles above the EU threshold, tender within 12 months after, none in the 12 months before). Example: https://www.regierung.unterfranken.bayern.de/presse/pressemitteilungen/archiv/2022/176/index.html ("Stadt Marktheidenfeld erhält Förderung für die Beschaffung eines Hilfeleistungs-Löschgruppenfahrzeug", 2022-10-28) → https://ted.europa.eu/en/notice/-/detail/509998-2023 (Stadt Marktheidenfeld, 2023-08-23, 299 days).

### Road and bridge grants (Oberfranken): NOT EARLY

69 releases, each naming the municipality or county, the road or bridge and the amount. The release itself says when building starts:

- 20 of 69 say the works have already begun or are finished ("Die Bauarbeiten haben bereits im März begonnen").
- 5 of 69 announce a start: four within about a month, one for the next spring.
- 44 of 69 give no date.

The works are mostly below the EU threshold and are not on TED. In the federal notice service (57,753 notices of Bavarian buyers, December 2022 to November 2026, almost all EU-level) a loose rule (any road or bridge tender of that buyer) finds 2 of 25 after and 1 of 25 before for the releases from November 2024 to November 2025. In these releases the funder's yes is announced when building has begun. Same kind of funder, opposite order to the fire vehicle.

### What failed

- Fire stations: 30 releases from January 2023 to October 2025 name a grant for building or extending a fire station; 1 of 30 has any fire-station building notice on TED. The buildings are below the EU threshold. Not measurable on TED.
- The signal depends on the funder's press office. Unterfranken published 50 fire-grant releases in 2023 and 4 in 2024; Niederbayern's last is dated 15 May 2024. Both now publish only a yearly total. Five of seven district governments never published per grant. No complete public list of Bavarian fire grants was found.
- The 2022 TED notices could not be read for vehicle type (TED answered 429 to notice downloads from the cloud machine, and the search API returns only the code title for old notices), hence the "at most" baseline.
- No web search was used for this lane (the wave's search budget was used up); the archives were found by probing the district governments' own sites.

### Files

- crawl/ (press archives of the seven district governments, crawled 28 Nov 2026 20:42 to 20:45 UTC from a cloud machine), nbjob/ (Niederbayern release dates), tedold/ (11,661 German TED notices 2020 to 2022 with fire-vehicle codes, TED search API), bkms/ (Bavarian notices of the federal notice service), tedchk/ (spot checks), signals.json (every signal with its matches), pairs.csv.

---

## Detail: Germany, Rheinland-Pfalz: interior-ministry grants for fire vehicles, buildings and roads

### Germany, Rheinland-Pfalz: interior-ministry grant releases (gates 114 and 115)

A third German state, tested to see whether the fire-vehicle grant gate of Hessen (gate 108) and Bavaria (gates 111, 113) holds everywhere. It does not.

**What the trace is.** The interior ministry of Rheinland-Pfalz publishes a press release when it hands a grant decision to a municipality: for fire vehicles, for municipal buildings (Investitionsstock, sports-facility programme), and for rebuilding after the 2021 flood.

**Where it is public.** https://mdi.rlp.de/service/pressemitteilungen (list pages with date, topic and headline; each release has its own page). Crawled live on 28 Nov 2026 from 21:03 to 21:48 UTC from a cloud machine, one request at a time, 1.1 seconds apart: 450 list pages, 4,481 releases (2008 to 2015 and 2020 to 2026; the crawl stopped at 450 list pages and did not reach 2016 to 2019), 1,370 release pages opened, all 200.

### Gate 114: grant for a named fire vehicle. NOT EARLY in this state

- Signals: every release from 15 Dec 2020 to 14 Dec 2021 that names a grantee and a vehicle: 18 releases, 22 grantees.
- Join rule (the looser rule of gate 113): a fire-vehicle contract notice on TED (product code 3414421x) whose buyer is the municipality, administrative union or county named in the release. TED shows no vehicle type for notices before 2023, so the type cannot be checked.
- Result: **9 of 22 (41%) had such a tender in the 12 months after, median 102 days; 9 of 22 (41%) had one in the 12 months before.** 3 had both, 7 had none.
- For comparison, the same rule on the Bavarian releases of the same years: 122 of 205 after, 24 of 205 before.
- What the releases show about the difference: 18 of the 22 grants were handed over in two December weeks (15 to 17 Dec 2020, 9 to 14 Dec 2021), at the end of the funding year, and the Trier release calls its grant a supplementary one.
- The 12 months before the December 2020 releases are short by about two weeks (the TED extract starts on 2 Jan 2020).
- The trace has ended: from 2022 the ministry announces only totals per funding round (releases of 27 Dec 2022, 27 Nov 2023, 13 Aug 2024, 11 Dec 2024), and its release of 6 Oct 2025 says that since 1 Jan 2025 a yearly lump sum replaces grants for single purchases (https://mdi.rlp.de/service/pressemitteilungen/detail/ebling-neue-pauschalfoerderung-staerkt-brand-und-katastrophenschutz-im-landkreis-vulkaneifel-mit-ueber-700000-euro).

| Release | Grantee | Vehicles named | First fire-vehicle tender after (days, TED no.) | Last one before |
|---|---|---|---|---|
| 2020-12-15 | VG Kirchberg (Hunsrück) | HLF | 283 d (481578-2021) | none |
| 2020-12-15 | Landkreis Mainz-Bingen | ELW | none | none |
| 2020-12-15 | Landkreis Bad Kreuznach | WLF | none | none |
| 2020-12-15 | Stadt Bad Kreuznach | vehicle | none | -74 d (461167-2020) |
| 2020-12-17 | VG Rengsdorf-Waldbreitbach | DLK | 102 d (154036-2021) | none |
| 2021-02-25 | Stadt Ludwigshafen | DLK | 190 d (444191-2021) | -76 d (596164-2020) |
| 2021-03-08 | VG Lambsheim-Heßheim | HLF 20 | none | none |
| 2021-03-08 | Stadt Kaiserslautern | HLF, GW-G, 2 MLF, 2 MZF, GW-W | 39 d (186011-2021) | -143 d (487858-2020) |
| 2021-11-30 | Stadt Lahnstein | GW-W | none | none |
| 2021-12-09 | VG Wörrstadt | MLF | none | none |
| 2021-12-09 | VG Schweich | TLF 2000, TLF 3000 | 89 d (121635-2022) | none |
| 2021-12-09 | Stadt Kirchheimbolanden | ELW 2 | 264 d (470850-2022) | none |
| 2021-12-09 | Stadt Alzey | HLF 20, DLK | none | none |
| 2021-12-10 | VG Aar-Einrich | 7 KLF, MZF | none | -274 d (122085-2021) |
| 2021-12-10 | VG Bad Ems-Nassau | 5 KLF, TSF, DLK | none | -58 d (518332-2021) |
| 2021-12-13 | VG Wittlich-Land | 2 MZF | none | -283 d (110483-2021) |
| 2021-12-13 | VG Traben-Trarbach | 2 MLF | none | -45 d (551149-2021) |
| 2021-12-13 | Stadt/VG Weißenthurm | GW-G | 165 d (283068-2022) | -160 d (339024-2021) |
| 2021-12-14 | Stadt/VG Bad Marienberg | DLK | 64 d (84147-2022) | none |
| 2021-12-14 | Stadt Trier | 2 PTLF 4000, 2 MZF 3 | none | -358 d (616410-2020) |
| 2021-12-14 | VG Ruwer | DLK | none | none |
| 2021-12-14 | VG Konz | HLF 20 | 84 d (121624-2022) | none |

### Gate 115: grant for a named municipal building. NOT EARLY

- Signals: the releases from 1 Dec 2023 to 27 Nov 2025 in the families Investitionsstock, sports facilities, flood reconstruction and fire service that give at least 500,000 euros to one named building or structure: 38 releases (20 of at least 1 million euros, 18 between 0.5 and 1 million).
- Join rule: a TED contract notice of a German buyer whose title names the same building, read by hand.
- Result: **9 of 38 (24%) had such a tender in the 12 months after (first one after a median of 38 days); 8 of 38 (21%) had one in the 12 months before**; 4 had both; 25 of 38 had none on TED at all.
- At least 1 million euros: 8 of 20 after, 6 of 20 before. 0.5 to 1 million: 1 of 18 after, 2 of 18 before.
- Five grants had a tender only after, 20 to 133 days later (median 26). These five are in the pairs file.
- Why it is weak: for a building the design team is tendered before the grant is decided (Stadttheater Koblenz, Kita Wibbelstätz, Kreishaus Neuwied, Bürgerhaus Mertloch, Kurt-Kaufmann-Halle Schwegenheim), and 25 of the 38 buildings have no notice on TED.

Three worked examples (grant with a tender only after):
1. Rheinlandhalle, Mülheim-Kärlich: signal 2025-04-04 https://mdi.rlp.de/service/pressemitteilungen/detail/ebling-rund-18-millionen-euro-fuer-rheinlandhalle-in-muelheim-kaerlich → tender 2025-04-24 https://ted.europa.eu/en/notice/-/detail/263508-2025 (20 days; "Generalsanierung Rheinlandhalle, Los 3: Planungs- und Bauüberwachungsleistungen im Leistungsbild Technische Au")
2. Thermal bath, Sinzig: signal 2024-06-05 https://mdi.rlp.de/service/pressemitteilungen/detail/steingass-835-millionen-euro-fuer-thermalbad-in-bad-bodendorf → tender 2024-08-26 https://ted.europa.eu/en/notice/-/detail/510661-2024 (82 days; "Wiederherstellung Thermalbad Sinzig - Objekt-, Tragwerks-, Freianlagenplanung und Technische Ausrüstung als Ge")
3. County building, Wittlich: signal 2025-01-28 https://mdi.rlp.de/service/pressemitteilungen/detail/bernkastel-wittlich-erhaelt-7-millionen-euro-fuer-kreisverwaltungssitz → tender 2025-06-10 https://ted.europa.eu/en/notice/-/detail/371239-2025 (133 days; "Erd-, Maurer u.- Betonarbeiten / Anbau Kreishaus Wittlich")

| Release | Building | Grant (million euros) | Tender | First after | Last before |
|---|---|---|---|---|---|
| 2025-09-01 | Feuerwehrgerätehaus Salmtal | 5.40 | none |  |  |
| 2025-07-10 | KiTa St. Hildegard, Bad Neuenahr-Ahrweiler | 2.87 | none |  |  |
| 2025-07-09 | Schulsporthalle Trier-Ehrang | 2.80 | none |  |  |
| 2025-07-09 | Böschungssicherung Müsch | 1.47 | none |  |  |
| 2025-07-07 | Rheinwelle (Regionalbad Bingen-Ingelheim) | 4.00 | both | 43 d (541527-2025) | -62 d (289044-2025) |
| 2025-04-04 | Rheinlandhalle Mülheim-Kärlich | 1.80 | after | 20 d (263508-2025) |  |
| 2025-01-28 | Kreisverwaltungssitz Bernkastel-Wittlich | 7.00 | after | 133 d (371239-2025) |  |
| 2025-01-17 | Kita Wibbelstätz, Altenahr | 3.98 | before |  | -113 d (578141-2024) |
| 2025-01-06 | Gebäude der Kreisverwaltung Neuwied | 1.25 | before |  | -112 d (554710-2024) |
| 2025-01-06 | Gräfenbachhalle Hargesheim | 1.83 | none |  |  |
| 2024-10-23 | Rathaussanierung Maikammer | 2.24 | none |  |  |
| 2024-10-10 | Dorfgemeinschaftshaus Eichelhardt | 1.10 | none |  |  |
| 2024-09-16 | Stadttheater Koblenz (2,2 Mio.) | 2.20 | both | 231 d (287748-2025) | -48 d (458372-2024) |
| 2024-06-05 | Thermalbad Bad Bodendorf (Sinzig) | 8.35 | after | 82 d (510661-2024) |  |
| 2024-05-29 | Erlebnisbad Zeller Land | 1.12 | after | 26 d (372688-2024) |  |
| 2024-05-15 | Stützmauer Altenahr | 1.50 | after | 20 d (328053-2024) |  |
| 2024-01-03 | Mertloch | 1.68 | before |  | -259 d (232859-2023) |
| 2023-12-22 | Stadttheater Koblenz (16,8 Mio.) | 16.80 | both | 12 d (4090-2024) | -70 d (620772-2023) |
| 2023-12-20 | Dorfgemeinschaftshaus Sülm | 1.07 | none |  |  |
| 2023-12-08 | Bürgerhaus Waxweiler | 1.83 | none |  |  |
| 2025-05-26 | Sporthalle Schwegenheim | 0.63 | before |  | -166 d (758341-2024) |
| 2025-05-23 | Feuerwehren Ahrweiler und Heimersheim | 0.93 | both | 38 d (419030-2025) | -129 d (23942-2025) |
| 2025-05-21 | Rad- und Gehwegbrücke Dorsel | 0.57 | none |  |  |
| 2025-05-02 | Parkplatz Wiesenweg, Bad Neuenahr-Ahrweiler | 0.56 | none |  |  |
| 2025-01-17 | Eifelstadion Adenau | 0.99 | none |  |  |
| 2025-01-06 | Verwaltungsgebäude Landkreis Birkenfeld | 0.84 | none |  |  |
| 2024-12-07 | Jahnturnhalle Hettenleidelheim | 0.54 | none |  |  |
| 2024-11-20 | Sporthalle Ramstein-Miesenbach | 0.59 | none |  |  |
| 2024-10-17 | Straßenausbau Kirchheimbolanden | 0.77 | none |  |  |
| 2024-08-09 | Saarburg (Burganlage) | 0.59 | none |  |  |
| 2024-08-08 | Dorfgemeinschaftshaus Etschberg | 0.72 | none |  |  |
| 2024-07-18 | Böschungssicherung Altenahr | 0.71 | none |  |  |
| 2024-07-05 | Bürgerhaus Billigheim-Ingenheim | 0.50 | none |  |  |
| 2024-06-27 | Dorfgemeinschaftshaus Sinzig-Löhndorf | 0.96 | none |  |  |
| 2024-05-08 | Dreyshalle Dreis | 0.75 | none |  |  |
| 2024-05-08 | Einfeld-Turnhalle Dockweiler | 0.50 | none |  |  |
| 2024-03-05 | Ooser Brücke Gerolstein | 0.88 | none |  |  |
| 2023-12-01 | Sportplatz Niederstadtfeld | 0.83 | none |  |  |

### What failed

- County-road grants (27 releases, 9 Jun to 23 Nov 2026, 24 with a road number): NOT MEASURABLE. All are younger than 12 months, and none of the 24 road numbers appears in the 6,981 contract notices of Rheinland-Pfalz buyers in the federal notice service (which holds only 151 below-threshold notices for the state).
- Urban-development and village-renewal grants (294 and 86 releases from Dec 2022 to Nov 2025): not measured; they fund areas and programmes, not one named purchase.
- An automatic join by place name and building word gave mostly false matches (the same administrative union builds several things); every match above was read by hand.
- No web search was used for this lane (the search budget was used up at 20:37 UTC); only the ministry's own site, the federal notice service and the TED mirror.

Files: crawl/ (crawl.py, items.json, details.json), det2/ (second fetch), bkms/ (10,778 notices of Rheinland-Pfalz buyers from oeffentlichevergabe.de), scripts/ted_obj2.py and ted_obj2.json (2,089 TED notices for the named places), signals.json (every signal with every match), pairs.csv (5 pairs).

---

## Detail: Germany, Thüringen: the ministry list of planned fire-vehicle tenders

### Germany, Thüringen: the ministry's list of planned fire-vehicle tenders (gate 116)

A different kind of yes: not a funder but a planner. To get municipalities to buy fire vehicles together, the Thüringen interior ministry publishes a table headed "Which body wants to tender which vehicle, how many, in which year, for delivery in which year?". Each row names the buyer, the vehicle type, the number and the planned tender year, before any tender exists.

**Where it is public.** https://innen.thueringen.de/staats-und-verwaltungsrecht/brandschutz/zentrale-beschaffung (live on 28 Nov 2026 at 21:58 UTC: 200 through a home connection, 32 rows, page dated "Stand: 16.11.2026"; the site answers cloud addresses with a captcha). The page has no history of its own, so the date a row was public is taken from the Internet Archive: five captures; those of 3 Nov 2023 and 7 Jan 2024 have no table, the capture of 17 Sep 2024 shows 38 rows (page dated 11.09.2024), the captures of 6 Sep and 15 Dec 2025 show 41 rows (page dated 13.06.2025, 6 of them new).

**How joined.** A contract notice from the body named in the row whose title names the same vehicle type, read by hand: on TED, and for purchases below the EU threshold in the federal notice service (oeffentlichevergabe.de, 976 vehicle notices of Thüringen buyers from Sep 2023 to Nov 2026). The state's own rows are tendered by its central procurement office at the state police directorate. Signal date = the first capture that shows the row (strict: the page's own date is 6 days, and for the second list 85 days, earlier).

**Numbers (first list, 38 rows, public by 17 Sep 2024, 24 months observed).**
- **13 of 38 (34%) were followed by a tender for that vehicle type within 24 months, median 323 days; 8 of 38 (21%) within 12 months (median 180.5 days).**
- Baseline, same rule in the 12 months before: 5 of 38 (13%). A 24-month baseline cannot be built (the TED mirror starts in 2023).
- Rows whose stated tender year was 2024 or 2025 (14 rows): **6 of 14 within 12 months (median 117 days), 9 of 14 within 24 months (median 272 days); 2 of 14 before.** Rows planned for 2026 or later, or without a year (24 rows): 4 of 24 within 24 months, 3 of 24 before.
- The state's own rows: of 5 due by 2026, 4 were tendered, each in the year the list gave (2024, 2025, 2025, 2026), 38 to 713 days after the list was public: 15 crew vans, 2 dive-unit vehicles, 22 crew vans, command vehicles.
- Second list (6 new rows, public by 6 Sep 2025, about 15 months observed): 1 of 6 so far (178 days), 0 of 6 before. Too small and too young to judge.
- Small sample: 38 rows. Read it as a worked case of a planner's list, not as a rate.

**Why many rows have no tender.** 22 of the 38 rows have no tender before or after. 7 of them are crew vans and command cars (MTW, KdoW): single vehicles of that kind cost less than the EU threshold, and the federal notice service holds only part of the below-threshold notices (3 of the matches came from it). 12 rows are planned for 2027 or later or carry no year. One row (three turntable ladders for three towns) was already tendered nine months before the list appeared.

Three worked examples:
1. Freistaat Thüringen, 15 x MTW (over 3.5 t), civil protection, listed for 2024: signal 2024-09-17 https://web.archive.org/web/20240917201321/https://innen.thueringen.de/staats-und-verwaltungsrecht/brandschutz/zentrale-beschaffung → tender 2024-10-25 https://ted.europa.eu/en/notice/-/detail/650928-2024 (38 days; "Kauf von bis zu 15 Mannschaftstransportwagen")
2. Stadt Geisa, Gemeinde Buttlar, 2 x LF 10, listed for 2026: signal 2024-09-17 https://web.archive.org/web/20240917201321/https://innen.thueringen.de/staats-und-verwaltungsrecht/brandschutz/zentrale-beschaffung → tender 2025-04-03 https://ted.europa.eu/en/notice/-/detail/216815-2025 (198 days; "Lieferung von 2 Löschgruppenfahrzeugen LF 10 nach DIN 14530-5")
3. Stadt Bleicherode, 1 x TSF-W, listed for 2026: signal 2024-09-17 https://web.archive.org/web/20240917201321/https://innen.thueringen.de/staats-und-verwaltungsrecht/brandschutz/zentrale-beschaffung → tender 2026-04-02 https://oeffentlichevergabe.de/api/notices/067acd5f-0ff5-405f-8488-f157fcb861dc (562 days; "Lieferung eines Tragkraftspritzenfahrzeuges-Wasser (TSF-W) für die Feuerwehr Friedrichsthal/Etzelsrode")

### First list: every row

| Body | Number | Vehicle | Planned tender year | First tender after (days, notice no.) | Tender before | Note |
|---|---|---|---|---|---|---|
| Freistaat Thüringen |  | MTW (under 3.5 t) | 2026 | none | none |  |
| Freistaat Thüringen | 15 | MTW (over 3.5 t), civil protection | 2024 | 38 d (650928-2024) | none |  |
| Freistaat Thüringen | 2 | Gerätewagen-Taucher (dive unit vehicle) | 2025 | 272 d (386061-2025) | none |  |
| Freistaat Thüringen | 22 | MTW PSNV (crew vans, psychosocial support) | 2025 | 391 d (671929-2025) | none |  |
| Freistaat Thüringen | 24 | ELW 1 (command vehicles) | 2026 | 713 d (599097-2026) | none |  |
| Freistaat Thüringen | 4 | KTW-Bergrettung | 2027 | none | none |  |
| Freistaat Thüringen | 4 | Wechselladerfahrzeug | 2027 | none | none |  |
| Landkreis Eichsfeld | 1 | HLF 20 | 2027 | none | none | not counted: the county tender office published HLF 20 tenders (370751-2025, 845397-2025) but also buys for its municipalities |
| Landkreis Schmalkalden-Meiningen | 1 | TLF 4000 | 2026 | none | -109 d (322556-2024) |  |
| Landkreis Schmalkalden-Meiningen | 1 | GW-G | 2026 | none | -109 d (321852-2024) |  |
| Landkreis Gotha | 3 | KdoW | 2025 | 57 d (notice 22998968) | -5 d (notice 22702662) | below the EU threshold, federal notice service; first call five days before the capture, second call after; not used as a pair |
| Landkreis Gotha | 1 | GW-L1 with hazmat module | 2025 | 386 d (notice 24500654) | none | below the EU threshold, federal notice service; prior information notice on TED 527778-2024 on 3 Sep 2024 |
| Landkreis Gotha | 1 | GW-A/S (swap-body vehicle with breathing-protection container) | 2024 | 71 d (724072-2024) | none | prior information notice 526008-2024 on 3 Sep 2024 |
| Stadt Arnstadt | 1 | TSF-W | 2025 | 531 d (142479-2026) | none |  |
| Stadt Arnstadt | 2 | MTW (3.5 t) | 2025/2026 | none | none |  |
| Landkreis Ilm-Kreis | 3 | ELW 1 | 2026 | none | none |  |
| Landkreis Ilm-Kreis | 1 | KdoW | 2026 | none | none |  |
| Landkreis Ilm-Kreis | 1 | GW-Mess | 2028 | none | none |  |
| Landkreis Ilm-Kreis | 1 | RW | 2025 | none | none |  |
| Gemeinde Vogtei | 2 | MTW | 2026, 2027 | none | none |  |
| Stadt Kölleda | 1 | MLF | 2026/2027 | none | none |  |
| Kölleda, Roßleben-Wiehe, Elxleben | 3 | DLA(K) 23/12 (turntable ladders) | 2026/2027 | none | -271 d (776611-2023) | already tendered when the list appeared |
| Stadt Eisenach | 1 | GW-L1 with hazmat module | 2024 | none | none |  |
| Stadt Eisenach | 3 | TSF-W 4x4 | 2024 | 350 d (570116-2025) | none |  |
| Stadt Eisenach | 1 | HLF 20 4x4 | 2024 | 163 d (132657-2025) | -5 d (549206-2024) | vehicle tendered 12 Sep 2024, five days before the capture; the tender after is for its equipment |
| Stadt Geisa, Gemeinde Buttlar | 2 | LF 10 | 2026 | 198 d (216815-2025) | none |  |
| Stadt Amt Creuzburg | 1 | DLA(K) 23/12 |  | none | none |  |
| Stadt Bleicherode | 1 | TSF-W | 2026 | 562 d (notice 067acd5f) | none | below the EU threshold, federal notice service |
| Stadt Bleicherode | 1 | MTW | 2027 | none | none |  |
| Stadt Bleicherode | 1 | LF 10 | 2029 | none | none |  |
| Stadt Bleicherode | 1 | TSF-W | 2029 | none | none |  |
| Stadt Bleicherode | 1 | HLF 10 | 2030 | none | none |  |
| Stadt Lucka | 1 | HLF 10 | 2026 | 323 d (516128-2025) | none |  |
| Braunichswalde | 1 | MTW |  | none | none |  |
| Roßleben-Wiehe | 1 | GW-L1 with roll containers | 2025/2026 | none | none |  |
| Gemeinde Oppurg |  | MTW (up to 3.5 t) |  | none | none |  |
| Gemeinde Oppurg | 1 | LF 10 | 2025 - 2027 | none | none |  |
| Remptendorf |  | HLF 10 |  | none | none |  |

### Second list: the 6 new rows

| Body | Number | Vehicle | Planned tender year | First tender after (days, notice no.) | Tender before | Note |
|---|---|---|---|---|---|---|
| Landkreis Weimarer Land | 1 | GW-A/S | 2025 | 178 d (146117-2026) | none |  |
| Gemeinde Wutha-Farnroda | 1 | MTW | 2025 | none | none |  |
| Gemeinde Wutha-Farnroda | 1 | ELW 1 | 2026 | none | none |  |
| Dreitzsch | 1 | TSF-W | 2025/2026 | none | none |  |
| Dreitzsch | 1 | MTW (over 3.5 t) | 2025/2026 | none | none |  |
| Gemeinde Nobitz | 2 | HLF 10 | 2026 | none | none |  |

### What failed or is open

- The date a row was added cannot be read from the page; only three dated versions exist (Sep 2024, Jun 2025, Nov 2026), so leads are measured from the first capture and are lower bounds.
- Landkreis Gotha, command cars: first call on 12 Sep 2024, one day after the page's own date and five days before the capture; counted as "before" and "after" (second call 13 Nov 2024), not used as a pair.
- Landkreis Eichsfeld HLF 20 not counted: its tender office published HLF 20 tenders after the list, but it also tenders for its municipalities.
- The ministry's press releases on single grant decisions could not be crawled (captcha on the second request), so the Hessen/Bavaria grant gate was not repeated here.
- No web search was used (budget used up at 20:37 UTC): only the ministry page, its archived captures, the federal notice service and the TED mirror.

A by-product worth keeping: every notice of the federal notice service has a direct address, https://oeffentlichevergabe.de/api/notices/<notice id> (the notice as XML, 200 for both old numeric and new ids), so below-threshold German tenders can be linked one by one.

Files: wb/ (get.py, cdx.json, snaps.json: the five captures with every table row), scripts/ted_th.py and ted_th.json (232 vehicle notices of the listed bodies from the TED mirror), bkms/ (pull.py, bkms_th.jsonl.gz: 976 vehicle notices of Thüringen buyers from the federal notice service, pulled 28 Nov 2026 22:04 to 22:06 UTC, one request at a time), ovprobe/v.json (the four below-threshold notices fetched live), signals.json (every row with its match), pairs.csv (13 pairs).

---

## Detail: Germany, Bavaria (Oberpfalz): consent to start a school building before the grant decision

### Germany, Bavaria (Oberpfalz): the funder's consent to start a school building before the grant decision (gate 117)

**What the trace is.** A municipality or county that builds a school with state money (municipal financial equalisation, Art. 10 BayFAG) may not award a contract before the grant is decided, unless the district government gives its consent to start early ("Zustimmung zum vorzeitigen Maßnahmebeginn"). The Oberpfalz district government publishes one press release per consent: the school, the measure, the total cost and the grant to expect. Who says yes: the funder.

**Where it is public.** Press archive of the Regierung der Oberpfalz, https://www.regierung.oberpfalz.bayern.de/presse/pressemeldungen/archiv/ (957 pages crawled on 28 Nov 2026 at 20:43 UTC; the seven releases used in the pairs were fetched again at 23:25 UTC, all 200, each shows its date and the sentence about the consent). 37 such releases: 9 from March to May 2022, 16 from March to July 2023, 12 from May to June 2024; none since.

**How it is joined.** One sentence: a tender belongs to the signal when its title or description names the school building of the press release. Counted on the TED mirror (all notices of the buyers concerned, 2023 to 2026, 4,138 notices, with their descriptions) and the federal notice service (949 notices of Oberpfalz buyers that name one of the places, December 2022 to November 2026). Only contract notices and prior information notices count. Every match was read by hand; removed: other towns with a similar name (Wiesentheid, Wiesenthau, Winsen (Luhe), Markt Rettenbach, Hohenwarthe), cleaning and bus contracts, and other projects at the same school (the workshop replacement at the Wiesau vocational school is not the school yard of the release).

**Numbers.** The 2023 and 2024 releases: 28 releases on 25 school projects (two releases for the same school within a week count as one project).

- 8 of the 25 projects have a total cost above the EU works threshold (EUR 5,538,000). 7 of these 8 have a tender naming the building within 12 months after the consent. First one after: 6, 14, 62, 112, 169, 292 and 293 days, median 112 days.
- Baseline: 5 of the same 8 already had a tender naming the building out in the 12 months before the consent: for 4 a works tender (70, 135, 67 and 68 days before), for 1 the design tender (227 days before, and no works tender on TED within 12 months after).
- So for 4 of the 7 the consent came between the first works tender and its award; for 3 of the 7 no tender naming the building was seen before the consent (Regenstauf triple sports hall: earth works tendered 6 days after; Werner-von-Siemens-Gymnasium: 169 days; Förderzentrum Nabburg: 292 days).
- The other 17 projects (total cost EUR 142,000 to 5,339,000) have no notice on TED at all. They cannot be measured: of the 949 notices pulled from the federal notice service only 5 are below-threshold notices, none of them from these buyers.
- All 25 projects: 7 with a tender after, 5 with a tender before.
- Limits: for the 2023 releases the notice texts could be read only from January 2023 on (81 to 186 days before the consent, not 365), so "before" is a lower bound. The 9 releases of 2022 were not measured (their 12 months after fall in a period whose notice texts we do not hold). Small sample.
- Other Bavarian districts: the same wording was searched in the press archives of the six other district governments crawled tonight. Niederbayern has 3 such school releases (all 2022), Unterfranken 3 for a hospital or a nursing school (2020, 2022, 2024), the other four none. Not measured: too few, and all but one fall before January 2023, the first month whose notice texts we hold.

**Verdict.** NOT EARLY for the main works: the buyer tenders the shell first and asks for the consent in time for the award. EARLY for the later trades: after the consent the same building brought 4 to 17 further TED tenders within 12 months (roofing, windows, lifts, heating, sports floor, sports equipment). A supplier of finishing trades or equipment gets a dated, public start signal; a main contractor does not.

**Three worked examples.**

1. Landkreis Regensburg, triple sports hall for the Realschule Regenstauf (total cost EUR 16,360,000). Consent published 2023-03-30: https://www.regierung.oberpfalz.bayern.de/presse/pressemeldungen/archiv/2023/023_foerderung_regenstauf/index.html → earth works tendered 6 days later, 2023-04-05: https://ted.europa.eu/en/notice/-/detail/204132-2023 ; main works day 46, lift day 99, carpentry day 127, sports floor day 337.
2. Stadt Regensburg, Werner-von-Siemens-Gymnasium, first phase (total cost EUR 42,265,000). Consent published 2023-06-27: https://www.regierung.oberpfalz.bayern.de/presse/pressemeldungen/archiv/2023/052_foerderung_wvsg/index.html → facade tender 169 days later, 2023-12-13: https://ted.europa.eu/en/notice/-/detail/754792-2023
3. A case where the tender came first: Gemeinde Bodenwöhr, new primary school (total cost EUR 10,623,000). Main works tendered 2023-03-30, consent published 2023-06-28: https://www.regierung.oberpfalz.bayern.de/presse/pressemeldungen/archiv/2023/053_foerderung_bodenwoehr/index.html → carpentry and roofing tendered 62 days after the consent, 2023-08-29: https://ted.europa.eu/en/notice/-/detail/520273-2023

**Files.** opfgrant/releases.json (the 42 press releases with text), sites.json (the 34 school projects and the join words), ted2/ted2.json and ted_opf.json (TED search API pulls), mirror_rows.json (TED mirror rows of the buyers), bkms_opf.jsonl.gz (federal notice service), cands3.json (all matches), sig/sig.json (live fetch of the seven releases), pairs.csv (7 pairs).
