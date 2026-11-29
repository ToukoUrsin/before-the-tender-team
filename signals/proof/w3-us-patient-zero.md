# The United States as patient zero: the whole chain before a tender (wave 3)

Researcher lane w3-us-patient-zero, 28 Nov 2026. Every number was counted today from files on disk; nothing is estimated. Organisations only.

**The idea in one line.** In the US almost every step before a public tender is printed in an open register with a date: the grant, the plan, the board vote, the design contract, the old contract's end date and option years, the buyer's own pre-notice. We take each step as a link, join it to the later solicitation, and measure the same four things for each: how early, how often right, against what baseline, and how many real tenders it would have caught.

Pairs: `w3-us-patient-zero-pairs.csv` (columns of `submission/proof_table.csv`). Data, scripts and pictures: `/bulk2/runs/prompthack-viran/work/w3-us-patient-zero/`.

## The result in short

- **Scope.** 11 links measured (the target was 8), each with lead, hit rate, a placebo or baseline, and the share of real tenders caught. 4,233 pairs in the pairs file, 4,228 with both ends fetched live today (the target was 200); 515 concern medical or laboratory equipment or services.
- **Works with an exact identifier.** Capital plan project ID (New York City: median 579 days, 228 of 307 tenders of one department). University board project number (Texas A&M: 174 days, 117 of 123 tenders; Georgia: 166 of 230). Design contract before the building contract (VA: 876 days, 162 of 539 construction projects).
- **Works with a one-sentence rule.** Council or county board item that authorises the bid (Madison 126 of 175, against 4 of 175 the year before; San Diego County 46 of 85 against 6). Contract final end with no renewal left (schools 16,309 of 20,334; Illinois universities 283 of 847 against 52 of 766 in the placebo; Montgomery County 167 of 352 against 8 of 174).
- **Closest to medical equipment.** The hospital permit application: for New York City's public hospitals 22 of 62 were followed by a tender naming the same unit (9 of 62 in the placebo), a median 305.5 days later, and 21 of 38 clinical tenders had one first; Virginia repeats it on a small sample (4 of 7). In the fixed-date test below it did not beat its placebo (4 of 17 against 3 of 17), so read it as proven on history with a small N. The federal instrument grant: 15 of 66 in Illinois, median 116 days, but it covers only 11 of 195 instrument notices.
- **Viran's question: what do option periods add?** Almost everything. The first end date in the record is wrong by a median of two and a half to four years. A re-tender at the base-period end while options remain is no more frequent than chance (Illinois 25 of 657; placebo 52 of 766). Counted from the final end date, a window of 365 days before to 90 after catches 52 to 87% of federal re-tenders (15 to 17% from the base-period end); 180 days before to 90 after is enough for state and county buyers (260 of the 283 Illinois hits).
- **Fixed-date test.** Frozen on 28 Nov 2025 and checked a year later, seven of eight links beat their comparison group: for example Texas A&M 11 of 25 open predictions against 2 of 21, VA design notices 128 of 999 against 2 of 2,109. 1,447 predictions are open today and on file.
- **Dead.** Federal grant numbers in grantee tenders (1 of 80,522 notices). Four federal forecasts (each matches earlier tenders as often as later ones). Bond votes as a timer. Donor namings. Councils and school boards that only vote on the award.
- **The floor.** The buyer's own pre-notice comes a median 19 days ahead and exists for 8.4% of 310,045 federal solicitations (medical and laboratory: 11.0%). Every proven link above is earlier.
- **Largest misses.** Orders under existing frameworks never become a tender (61 of 225 NASA forecast lines). Like-for-like equipment replacement needs no permit (Kentucky: 0 of 5 imaging and radiotherapy tenders had one). 95% of New York permit applications come from private hospitals. Equipment purchases do not print the board's project number.

![The US chain before a tender: lead, hit rate and coverage for each link](/bulk2/runs/prompthack-viran/work/w3-us-patient-zero/img/us-chain.png)

## The chain, from the money to the notice

| # | Link | Status | Join | Lead (median) | Of N signals, tendered | Baseline | Of real tenders, caught | Carries over to |
|---|---|---|---|---|---|---|---|---|
| 1 | Federal grant number quoted in the grantee's tender | DEAD | exact award number | 697 d (one case) | 1 of 80,522 notices quotes an award number | not meaningful | 1 of 35,633 Texas tenders; 0 in New York City, Georgia, Illinois | EU fund project codes in TED notices: works there (Czechia, Slovakia, Poland, measured by sibling lanes) |
| 2 | Federal instrument grant, then the university's purchase notice | PROVEN in Illinois; DEAD in Texas | same institution, notice names the instrument (hand-checked) | 116 d | Illinois 15 of 66; Georgia 4 of 37; Texas 0 of 39 | word rule alone: 9 after vs 6 before | 11 of 195 Illinois instrument sole-source notices | UK, Germany, Finland, Japan research-equipment grants |
| 3 | State permit for hospital equipment and building work (Certificate of Need: New York in depth, Virginia, Kentucky, North Carolina) | PROVEN on history, small N (New York City public hospitals), not confirmed in the forward year; PARTIAL (other New York public hospitals, Virginia, Kentucky); DEAD (Illinois; North Carolina, Georgia, Hawaii for lack of a tender list) | same hospital, tender names the same unit or equipment (hand-checked); bid-package prefix for one new building | 305.5 d from the application (182 d from the decision); Virginia 381 d | 22 of 62 within 36 months; 18 of 28 for 2022 to 2024 applications; other hospitals 34 of 93; Virginia 4 of 7 | same match in the 36 months before: 9 of 62; 4 of 28; other hospitals 20 of 93; Virginia 0 of 11 | 21 of 38 clinical tenders 2022 to 2026 (imaging and radiotherapy 5 of 9); other hospitals 91 of 189 (upper bound); Virginia imaging tenders 3 of 4 | heavy-equipment permits: France (ARS authorisations), Germany (state hospital plans), Japan, Portugal |
| 4 | Capital plan with project IDs (New York City); buying plans, forecasts | PROVEN (New York City); PARTIAL (Cook County, Texas roads); DEAD (four federal forecasts: GSA, Homeland Security, NASA, State Department; concept papers) | exact capital project ID quoted in the notice | 579 d | 172 of 4,815 flagged IDs; 122 of 725 for the design-and-construction department | forward 226 of 1,932 vs backwards 124 of 1,932; forecasts: NASA 15 forward vs 17 backward of 232 | 228 of 307 (74%) of that department's tenders; 129 (42%) with the near-bid flag | yearly procurement plans (Poland, Spain, Portugal), UK capital programmes |
| 5 | University board papers: project number, capital request, gifts (Texas A&M, Georgia, Texas Tech) | PROVEN (project number, capital request); DEAD (gift naming); gift funding makes no difference | exact project number in the tender ID | 174 d Texas A&M; Georgia 311 d capital request, 77 d first agenda mention | 47 of 85; Georgia 79 of 124 and 99 of 200 | year before: 5 of 85; Georgia 2 of 124 and 43 of 200 | 117 of 123 Texas A&M tenders; Georgia 166 of 230 Regents tenders, 54 of 666 campus tenders | board and council investment decisions (Finland, Nordics, UK) |
| 6 | Council or county board agenda item that authorises the bid (Legistar) | PROVEN in two bodies (Madison; San Diego County); DEAD where the council only sees the award (El Paso, McKinney, Dallas) or votes on issue day | same project title (strict word rule); contract or job number where printed | 32.5 d Madison; 140 d San Diego County; 134 d intent resolution; 129 d project list | Madison 126 of 175 (72%); San Diego County 46 of 85 (54%) | title match in the year before: 4 of 175; 6 of 85 | Madison 174 of 228 (76%), with the project list 151 of 158; San Diego County 89 of 2,431 (bids 54 of 376) | council information systems (Germany, Netherlands, Finland, Nordics, UK) |
| 7 | Bond referendums and school boards (Texas, Georgia) | PROVEN narrow (tender names the bond or a bond project; board design contract); DEAD (buyer-level timing; "authorise to advertise" in school boards) | tender title names the bond year; project name from the bond list; project named in the board item | 1,148.5 d bond-named; 1,129 d project list; 176 d board design item | 5 of 61 passed bonds (5 of 44 at USD 100m+); 62 of 188 bond projects; 15 of 33 design items | failed bonds 0; no referendum 1 of 258; project names of the older bond 5 of 150; design placebo 0 of 34 | 37 of 871 capital tenders name the bond; 70 of 392 city capital tenders; 20 of 51 district capital tenders | municipal investment programmes and voted loans (Switzerland, Nordics); UK school capital programmes |
| 8 | Design contract before the building contract (VA project number) | PROVEN | exact project number in both titles | 876 d | 212 of 571 (37%) for designs of fiscal 2020 to 2022 | order check: 380 after design, 36 before | 162 of 539 (30%) numbered construction projects | design (CPV 71) before works (CPV 45) everywhere |
| 9 | Contract end date and option years (federal: VA in depth, all agencies by exact number; Illinois universities; Montgomery County) | MEASURED | exact: notice quotes the old contract number (194 VA, 1,062 all agencies); rule: same office, code and words, then the successor's solicitation number (397) | end date public a median 1,422 d ahead; VA notice a median 39 d before the ultimate end, all agencies 140.5 d before | 18% of 5,953 due VA contracts had a matched successor, 6.7% a SAM notice (floors); Illinois final ends 283 of 847; Montgomery 167 of 352 | VA contracts not due: 9.7% and 2.9%; Illinois end date moved two years: 52 of 766; base end with renewals left: 25 of 657 | window of 365 d before to 90 d after: base-period end 15 to 17%, ultimate end 52 to 87%; coverage of all tenders: Illinois 206 of 797, Montgomery 301 of 786 | any contract register that prints option periods (TED, UK, Finland) |
| 10 | Contract expiry and extensions left (schools and libraries, E-Rate) | PROVEN | same entity number, same service, next funding year | 288 to 306 d | no extension left 80% (16,309 of 20,334); extensions left 43% | nothing expiring: 17% | 41% of 39,746 tenders (54% with "extensions left") | any register that prints renewals left |
| 11 | The buyer's own pre-notice on SAM.gov | MEASURED (the floor the others must beat) | exact solicitation number | 19 d | sources sought 15% by number, 37% with the same-office title rule; presolicitation 51% | title rule in the year before the notice: 5.7% | 8.4% of 310,045 solicitations (medical and lab 11.0%) | EU prior information notice, Japan request for materials |

Also measured by earlier lanes: VA budget Volume IV imaging projects (5 of about 34, 1.3 to 4 years ahead) and military construction budget lines (lane w3-gates-wide). The Homeland Security forecast (us-forecasts.md: 12% of 4,623 lines matched a notice by title) is re-checked here with a placebo in section 4F and fails it.

## The fixed-date test: what the chain predicted on 28 Nov 2025, and what happened

One more check, the way a monitor would have run it. We froze each proven link on 28 Nov 2025: every signal public by that day with no tender yet is an open prediction. Then we counted the tenders that came in the next 12 months. Same matching rules, nothing loosened. All 236 tenders counted were fetched live on both ends.

| Link | Open on 28 Nov 2025 | Tender came by 28 Nov 2026 | Comparison group, same 12 months | Real tenders in the 12 months | Of which on the list |
|---|---|---|---|---|---|
| Illinois universities: final contract end within a year | 30 | 6 | contracts with renewals left: 4 of 70 | 70 | 6 |
| Montgomery County: expiration, nothing left to extend | 162 | 38 (7 more after the window) | contracts with room to extend: 18 of 317 | 173 | 37 |
| Texas A&M: Board project number | 25 | 11 | signals older than a year: 2 of 21 | 43 | 17 (4 more on the older list) |
| Georgia: capital request line | 21 | 8 | requests older than two years: 0 of 35 | 28 | 9 |
| Madison: council item "advertise and receive bids" | 27 | 7 (1 more later) | same title in the year before: 0 of 27 | 53 | 7 |
| San Diego County: Board item that authorises a solicitation | 13 | 5 (3 more later) | same title in the year before: 0 of 13 | 596 (bids 73, proposals 91) | 9 (bids 5, proposals 4) |
| New York City public hospitals: permit application | 17 | 4 (equipment applications: 0 of 4) | same match before the application: 3 of 17 | 8 clinical tenders | 4 |
| VA: design notice with a project number | 999 | 128 | reverse order: 2 of 2,109 | 437 construction projects | 128 |

**How to read it.**
- The shares are lower than the long-run hit rates because the list holds only signals still open on the day (the fast ones are gone) and the outcome window is 12 months.
- Seven of the eight links beat their comparison group. The hospital permit does not in this one year: 4 of 17 against 3 of 17, and none of the 4 equipment applications got a tender. Three equipment suites at the city's public hospitals (linear accelerator, CT scanner, nuclear camera) were tendered in 2026 with no permit application. The long-run count for this link (22 of 62 against 9 of 62) stands, but one year of forward data does not confirm it: treat it as PROVEN on history, weak on the forward year, small N.
- A list frozen on one day misses short-lead links: for Madison 30 of the 53 tenders had their council item after the cut-off (lead about one month). These links need a monitor that runs daily, not a yearly list.
- The largest miss by count: 304 of 437 VA construction projects had no earlier design notice with the same number (designed in-house or under a multi-project design contract).
- Not back-testable at this cut-off: the New York City capital plan (editions on disk end in October 2023).

**Three cases that were open on 28 Nov 2025.**
- Saw: VA design notice for project 675-CSI-134, "Construct LINAC Room and Support Space", 18 Oct 2023 ([notice](https://sam.gov/opp/f8bd443ae75e4ac59f422e43d4a21c32/view)). Predicted: a construction notice with the same number. Happened: 36C24826Q0946 on 14 Jul 2026, 228 days after the cut-off ([notice](https://sam.gov/opp/5a4ff668942140878055cc674c34c850/view)).
- Saw: VA design notice for project 657-24-102JC, "Prepare Site for New PET/CT", 21 Oct 2025 ([notice](https://sam.gov/opp/77c3bef72b15481fb2aed9d3c46517ed/view)). Predicted: the same. Happened: 36C25527Q0050 on 2 Nov 2026, 339 days after the cut-off ([notice](https://sam.gov/opp/9a1baee2c76a4817ae09396bb9d376af/view)).
- Saw: permit application 251273, home dialysis training suite at Queens Hospital Center, 3 Jun 2025 ([register](https://health.data.ny.gov/resource/h343-jwie.json?con_project_number=251273)). Predicted: a tender for that unit. Happened: "Dialysis Space Construction" on 17 Sep 2026, 293 days after the cut-off ([tender](https://a856-cityrecord.nyc.gov/RequestDetail/20260917021)).

**Open today (28 Nov 2026): 1,447 predictions on file**, to be checked later. VA design notices 974 (120 with a medical room or equipment word), Montgomery County 189, Texas A&M 59, Georgia 114, Illinois 39, Madison 32, San Diego County 21, hospital permits 19 (New York 16, Virginia 3). 133 Texas A&M and Georgia rows are marked stale (older than the horizon of their rule), and for 569 VA rows the usual window has already passed. Examples: VA project 558-22-155 "Replace MRI 1.5T" (design notice 28 Dec 2023, [notice](https://sam.gov/opp/cbde323ef04342e38ccb067cc82fd074/view)); permit application 262137, new MRI suite at a county medical centre, 12 Oct 2026 ([register](https://health.data.ny.gov/resource/h343-jwie.json?con_project_number=262137)).

Files: `openpred/RESULT.md`, `openpred/backtest_2025.csv` (6,066 rows), `openpred/open_predictions.csv`.

## Which link carries over to which country

"Measured" means a sibling lane of this project counted it today (file named, in `signals/proof/`); everything else is a pointer to the same kind of register and is not measured.

| US link | What makes it work | Same register elsewhere | Measured there? |
|---|---|---|---|
| Grant number in the tender (dead in the US) | the buyer must print the funding code | EU cohesion-fund project codes on TED | Yes, and it works there: Czechia 807 exact-code pairs, median 90 days (cee-fund-registers.md); Slovakia 203 projects, median 211 days (kohesio-eu.md); Poland 180 pairs (poland-ids.md). EU rules force the code into the notice; US buyers write "federally funded" |
| Instrument grant, then the university's purchase | a dated grant list that names the instrument | Spain, Finland, Ireland, Germany, UK, France | Spain: 205 tenders, all after the grant list (es-aei-equipment.md); Finland: 13 cases, median 300 days (nordic-research-infra.md); Ireland 9 of 15 (grant-registers-europe.md); Germany and France partial; UK too late (median 76 days after grant start, uk-research-equipment.md) |
| Hospital permit (Certificate of Need) | the state must approve big equipment before it is bought | Czechia, France, Portugal, Austria | Czechia: 47% within 12 months against a 26% placebo, median 175 days (permission-registers.md); France: 23 cases, median 220 days, 13% followed (fr-heavy-equipment.md); Portugal weak (permission-registers-2.md) |
| Capital or buying plan with a line ID | the tender repeats the plan's ID | Italy, UK, Sweden, Finland, Colombia, Poland | Italy: exact plan code (statutory-plans-europe.md); UK: pipeline notice and tender share one ID, 108 of 484 medical and lab lines, median 185 days (anglo-pipelines.md); Sweden: 65 pairs, median 247 days (nordic-device-plans.md); Finland: 16 pairs, median 400 days (fi-device-investments.md); Colombia (global-plans.md) |
| University or hospital board papers with project numbers | the buyer reuses the board's number in the tender ID | Nordic and UK university and hospital boards | Not measured with a number join. Japan's municipal hospital budget clause is the nearest proven case (japan-upstream.md) |
| Council agenda item that authorises the bid | the council votes before the advert, not at award | Finland, Estonia, Germany, Netherlands, UK | Partly: written agendas and meeting recordings give 3 to 230 days (council-audio.md, w3-meetings-wide.md). The US lesson carries: check first whether the body votes before the advert or only at award |
| Bond or credit vote | the tender names the voted programme | Swiss credit votes, Nordic investment programmes | Not measured |
| Design contract before the building contract | one project number on both | every country (design services, then works) | TED: 49 new health or research buildings linked to 57 equipment tenders (facility-pipeline.md); works for schools and sports halls, not for hospital devices in Finland (w3-construction-chain.md) |
| Contract end date with option periods | the register prints base period and options | TED and national registers (Finland, UK) | Finland: same finding, the stated end date alone points at the wrong year when options exist (w3-finland-deep.md); on TED the end date does nothing for works (w3-forward-all-sector.md) |
| Contract expiry with "extensions left" (schools) | a field says whether renewals remain | any register with that field | Not measured elsewhere |
| The buyer's own pre-notice | same number on both notices | EU prior information notice, Taiwan, Japan | Finland: covers 8% of calls (w3-finland-deep.md); Taiwan: 89 of 98, median 18 days (east-asia-prespec.md) |

**What the US adds as patient zero.** It is the one country where every step is in an open register with a date, so each link can be measured against a placebo and against the full set of real tenders. Three things learned here apply everywhere: (1) a link only works where the buyer repeats an identifier or a fixed name, so check that first; (2) run the time-reversed placebo before believing a title match (it killed both federal forecasts and the bond-vote timer); (3) check whether a body votes before the advert or only at award (it decides whether council and board agendas are a signal or a record).

## What to copy first, and how to tune it (misses first)

| Rank | Link | Why | To miss fewer tenders | To raise fewer false alarms |
|---|---|---|---|---|
| 1 | Contract end date, corrected for option periods | largest volume, same result at four levels (federal, state universities, county, schools); Viran already has the end dates | use the final end, not the first one; window 365 days before to 90 after (federal: 180 after); re-read the register, because buyers extend past the printed limit | fire only when no renewal is left (schools 80% against 43%); keep service contracts with two or more options used; drop one-off orders |
| 2 | Board and council papers where the body votes before the advert | best coverage: 117 of 123 tenders (Texas A&M), 174 of 228 (Madison), 166 of 230 (Georgia) | read every agenda book on upload day; add the project list and plan-approval items | exact project numbers or exact titles only; first check whether the body votes before the advert or only at award |
| 3 | Capital plan with a line ID the tender repeats | 228 of 307 tenders, median 579 days | use every plan line, not only the near-bid flag (74% against 42%) | keep the departments that quote the ID and a bid milestone within 12 months |
| 4 | Hospital permit application | the link closest to medical equipment: 21 of 38 clinical tenders, imaging 5 of 9 | pair with equipment age and contract end, because like-for-like replacements need no permit | applications of USD 1m and more; drop withdrawn ones and ones with no decision after 12 months |
| 5 | Design contract before the building contract | longest exact lead, 876 days | read the project number in the text and attachments; add in-house designs | wait for the design award; keep titles that name the equipment |
| 6 | Instrument grant, then the university's notice | names the product and often the vendor | harvest the portal where each state's universities really post | amount within 10% of the award, or product name on both sides |

Do not copy: agency forecasts as a join, grant numbers in US notices, bond votes as a timer, donor namings, exemption letters, "bridge contract" wording.

## The method: how each link was tested (reusable for any country)

1. **Harvest the whole tender side first.** Every tender of one buyer or portal, not a search for hits. Without the full list there is no count of misses. (The earlier lane found 0 instrument pairs by web search; full harvests of the state portals gave 20.)
2. **Write the join as one sentence.** An identifier both sides print (project number, contract number, plan line ID) or a fixed rule (same buyer, 75% of title words).
3. **Count forwards.** Of N signals, how many were followed by a tender, and how many days later.
4. **Count the same rule backwards.** Move the signal date (one or two years, or look before the signal instead of after). If the backward count is as large as the forward count the link is noise. This step killed four federal forecasts, the bond-vote timer and the donor-naming signal, each of which looked alive on forward counts alone.
5. **Count from the tender side.** Of all real tenders, how many had the signal first. This is the miss rate, the number Viran cares about most.
6. **Fetch both ends live** and keep the tender-first cases in a separate file (`negative.csv` in each folder).
7. **Spot check from a second network.** Two random pairs from each of the 43 signal families (85 pairs, 170 URLs) were fetched again from a cloud machine: 167 answered HTTP 200; 2 tender pages of one county portal refused the cloud address (403) and 1 archive page was rate-limited (429). Result: `chain/spot_result.json`.

## Dead ends (tested, with the count that killed each)

| Idea | Result | Why |
|---|---|---|
| The grantee's tender quotes the federal grant number | 1 of 80,522 notices in four portals | US buyers write "federally funded" and do not print the number |
| Agency forecasts joined to later solicitations (GSA, Homeland Security, NASA, State Department) | forward against backward: 11 vs 12 of 80; 250 vs 197 of 2,115; 15 vs 17 of 232; 24 vs 31 of 280 | title matches are repeat buys; many lines are orders under existing frameworks; the forecast copy is not earlier than the tender |
| A passed bond makes the buyer tender sooner (Texas) | passed 18 of 39, failed 3 of 10, no referendum 158 of 378 | a buyer that builds regularly tenders with or without a vote |
| County sales-tax referendum (Georgia) | 62 of 90 after, 68 of 90 before | same |
| A building named after a donor (Georgia) | 6 of 72 matched a later tender, 4 an earlier one | buildings are named when they exist |
| Gift money against other money (Georgia) | 25 of 60 against 65 of 182 | the board step is the signal, not the gift |
| Council item names the solicitation (El Paso, McKinney, Dallas) | 0 named before issue | these councils vote on the award |
| School board "authorise to advertise" (four Texas districts) | 0 of 158 bid numbers named before posting | boards vote on the award |
| Board approves release of the request for proposals (one transport authority) | 19 of 25 issued the same day | no lead |
| Hospital permit in Illinois, North Carolina, Georgia, Hawaii | 0 to 2 pairs each | public hospitals there do not post tenders on a list that can be read in full |
| Exemption letter for a like-for-like replacement (North Carolina) | tender came first in 3 of 5 cases | the hospital already has its quote |
| Permit request for a big hospital building | designer tenders 811 and 587 days before the request (Virginia) | the hospital hires the designer first |
| Base-period end date while options remain | Illinois 25 of 657; Montgomery 30 of 631; federal 15 to 17% | options are used: 2,411 of 2,943 option periods in Illinois |
| A missing option record as an early warning (VA) | successor starts a median 1 day after the stop | the replacement is already arranged |
| "Any notice from the same office with the same product code" | 70% for due contracts, 73% for contracts not due | too loose |
| "Bridge contract" wording (Montgomery County) | 2 of 211 after, 4 of 211 before | noise |
| City concept papers before human-services requests for proposals (New York City) | 7 of 121 | the tenders are released in another portal |

## Not measured

- Attached bid documents (PDF) were not scanned for grant numbers.
- Veterans Affairs and Health and Human Services forecasts: behind a login, no dated copy.
- Purchases by private hospitals after a permit (95% of New York applications): no public tender exists.
- Gift press releases outside board papers; University of Illinois board papers (the site refused the box).
- Federal airport and transit grants against the grantee's tenders by rule (not tried).
- Hospital permits in Mississippi, Michigan, South Carolina, Connecticut, Alabama (pages blocked or timed out), Washington, West Virginia, Tennessee (not tried).
- Federal contract-end coverage counted from all solicitations (the exact route only sees notices that quote the old number; the VA rule match is a floor).
- Carry-over to other countries: this lane measured nothing outside the US; the table above cites sibling lanes.

## Detail for each link

### 1. Does the grantee's tender quote the federal grant number? (Route A)

**Status: DEAD. 1 of 80,522 notices.**

- **Rule tested.** A state, city or university solicitation that quotes a federal award number is joined to the USAspending award with the same number.
- **Corpora, harvested in full.** New York City Record (procurement section, full notice text, 2019 to 27 Nov 2026): 34,882 notices, 434 mention federal funding, 0 quote an award number. Texas ESBD titles (Sep 2022 to Nov 2026): 35,633 solicitations, 1 quotes one. Georgia Procurement Registry (titles and descriptions): 9,064, 0. Illinois higher-education bulletin: 943, 0.
- **The one case.** Saw: Economic Development Administration grant 08-79-05468, USD 3.5m, obligated 15 Apr 2021 ([award](https://www.usaspending.gov/award/ASST_NON_087905468_013)). Predicted: the college tenders the building work the grant pays for. Happened: Texas State Technical College published "EDA Award no. 08-79-05468 EEC and TSC Renovations" on 13 Mar 2023, 697 days later ([tender](https://www.txsmartbuy.gov/esbd/Event1889)).
- **Why dead.** US local buyers describe the money in words ("federally funded", "CDBG", "FEMA") and do not print the award number in the notice. Attached bid documents (PDF) were not scanned: not measured.
- **Carries over.** The EU notice form has a field for the EU-funded project, so the same route may live on TED; not measured here.
- Detail and rerun: `/bulk2/runs/prompthack-viran/work/w3-us-patient-zero/grants/RESULT.md` (Trace A).

### 2. A federal instrument grant, then the university buys the instrument

**Status: PROVEN in Illinois, PARTIAL in Georgia, DEAD in Texas. The earlier lane found 0 pairs by web search; a full harvest of the right portal finds them.**

- **Rule.** When a public university receives a federal instrument grant (NIH S10, NSF Major Research Instrumentation "acquisition", DoD DURIP), expect that university to publish a purchase notice naming the instrument within about a year.
- **Sources.** Signals: NIH RePORTER (1,696 S10 awards 2014 to 2026), NSF award search (1,650 acquisition awards), USAspending (DoD equipment grants). Signal date = award date; the public record follows within an assumed 30 days (not measured), so read each lead as "minus 30". Tenders: Illinois Higher Education Procurement Bulletin (4,249 notices of 8 institutions, every notice page fetched), Georgia Procurement Registry (30,334 events), Texas ESBD (35,633).
- **Join.** Same institution and the notice names the funded instrument; candidates by word overlap, each accepted by hand (one reviewer).

**Numbers.**
- **Illinois:** 15 of 66 awards followed by a notice naming the instrument (S10 4 of 11, NSF 2 of 24, DoD 9 of 31); 51 misses. Median lead 116 days (59 to 323); 15 of 15 at 30+ days, 9 of 15 at 90+ days.
- **Baseline.** A mechanical two-shared-title-words rule matches 9 of 66 awards in the year after the award and 6 of 66 in the year before: words alone are noise, the hand check or an amount check makes the signal.
- **Coverage (misses).** 195 Illinois sole-source notices since 2014 have an instrument word in the title; 11 had a matched award behind them, 184 had none.
- **Georgia:** 4 of 37 (all four at small colleges; 0 of 27 at the four research universities), median 68.5 days. **Texas:** 0 of 39; Texas universities do not post instrument sole sources on the state portal.
- **Tender first:** 4 rows (a wind tunnel was bought 92 to 127 days before the grant was obligated; two further cases are uncertain).

**Three cases (signal, prediction, outcome).**
- Saw: NIH S10 grant 1S10OD032242-01A1, "timsTOF fleX with MALDI-2 mass spectrometer", USD 1.25m, award notice 17 Feb 2023 ([grant](https://reporter.nih.gov/project-details/1S10OD032242-01A1)). Predicted: a sole-source notice for this mass spectrometer. Happened: University of Illinois Urbana-Champaign published it on 25 Apr 2023, 67 days later, giving as reason "the Federal or State grant requires a contract with the vendor" ([notice](https://www.procure.stateuniv.state.il.us/viewNotice.cfm?mName=findNotice&i=UIUC&p=1JXS23169511269)).
- Saw: DoD equipment grant FA95502210514 for an additive manufacturing machine, USD 499,500, 27 Sep 2022 ([grant](https://www.usaspending.gov/award/ASST_NON_FA95502210514_097)). Happened: the same university posted "Additive manufacturing machine", USD 499,500, on 21 Mar 2023, 175 days later ([notice](https://www.procure.stateuniv.state.il.us/viewNotice.cfm?mName=findNotice&i=UIUC&p=1RMJ23R168304915)).
- Saw: NIH S10 grant 1S10GM158742-01, "Typhoon 5 biomolecular imager", USD 220,799, 25 Jul 2025 ([grant](https://reporter.nih.gov/project-details/1S10GM158742-01)). Happened: Northern Illinois University posted the imager, USD 217,017, on 18 Nov 2025, 116 days later ([notice](https://www.procure.stateuniv.state.il.us/viewNotice.cfm?mName=findNotice&i=NIU&p=PSCMAMR39292)).

**What to tune.** Fewer false alarms: require the notice amount within 10% of the award, or a product name in both texts. Fewer misses: add the portal where each state's universities really post, and other equipment programmes. The grant title often names the product, so the signal can name the vendor.

**Carries over.** UK (UKRI Gateway to Research equipment grants, then Find a Tender), Germany (DFG major instrumentation in GEPRIS, then university tenders on TED), Finland (Research Council infrastructure funding decisions, then Hilma), Japan (KAKEN, then university notices). Not measured.

Detail, limits and rerun: `/bulk2/runs/prompthack-viran/work/w3-us-patient-zero/grants/RESULT.md` (Trace B). 20 pairs in the pairs file.

### 3. The state permit before the scanner: Certificate of Need (New York, then four more states)

**Status: PROVEN with small N for New York City's public hospitals; PARTIAL for the other New York public hospitals; DEAD in Illinois. This is the link closest to medical technology.**

- **Rule.** When a public hospital files a Certificate of Need application (at least USD 100,000) for a named clinical unit or machine, expect a tender from the same hospital naming the same unit or machine within 36 months.
- **Sources.** Signal: New York State Department of Health register of applications (open data, 31,836 applications, updated daily; signal date = application received). Tenders: City Record (all 5,823 solicitation notices of NYC Health + Hospitals) and the New York State Contract Reporter (SUNY hospitals, Roswell Park, Erie County, Nassau, Westchester). Links hand-checked by one reviewer, forward and backward with the same standard.

**Numbers.**
- **NYC Health + Hospitals.** Applications 2014 to Nov 2023: 22 of 62 followed by a matching tender within 36 months (18 on the strict reading); the same match in the 36 months before: 9 of 62. Applications 2022 to 2024, 24 months: 18 of 28 against 4 of 28. Median lead 305.5 days from the application (35 to 1,003; 22 of 22 at 30+ days), 182 days from the state decision.
- **By size:** under USD 1m 1 of 16; USD 1m to 5m 15 of 33; USD 5m and above 6 of 13. Imaging and other equipment applications: 6 of 19 (baseline 2).
- **Coverage (misses).** Of 38 clinical construction and equipment tenders in 2022 to 2026, 21 had an application before, 3 only after, 14 none. Imaging and radiotherapy: 5 of 9 before, 1 after, 3 none. Known misses: two linear accelerator suites, a CT suite and a nuclear camera suite were tendered with no application found.
- **Other New York public hospitals (State Contract Reporter).** 34 of 93 followed (21 strict) against 20 of 93 before: a small lift (37% against 22%), because these hospitals often tender the design or the machine before they file. Median lead 289.5 days. Best: SUNY Upstate 13 of 17 (baseline 6), Westchester 7 of 15 (2). Coverage: 91 of 189 capital-like clinical tenders had an application before (automatic rule, upper bound; 47 hand-confirmed).
- **One new hospital building.** One application for a USD 738m new building (2017) was followed by 101 separate fit-out bid packages (2019 to 2022, median 1,566 days later), 66 of them medical equipment. One project: scale, not a hit rate.
- **Illinois: DEAD.** 8 of 1,695 permit projects come from public buyers whose tenders we hold; 0 pairs.
- **Blind spot.** Public operators filed 407 of New York's 8,223 applications since 2015 (4.9%). The other 95% are private hospitals and clinics: the permit is visible, the purchase is not a public tender (it is still a sales lead).

**Three New York cases (signal, prediction, outcome).**
- Saw: application 231383, received 21 Jun 2023, "Install a second MRI machine and perform requisite renovations", Jacobi Medical Center ([register](https://health.data.ny.gov/resource/h343-jwie.json?con_project_number=231383)). Predicted: a tender from that hospital for the MRI suite. Happened: "JACOBI MRI SUITE EXPANSION GC WORK" published 24 Jan 2024, 217 days later ([tender](https://a856-cityrecord.nyc.gov/RequestDetail/20240124131)).
- Saw: application 232115, received 2 Oct 2023, "Replace an existing MRI machine and perform renovations", Queens Hospital Center ([register](https://health.data.ny.gov/resource/h343-jwie.json?con_project_number=232115)). Predicted: an MRI purchase tender. Happened: "Queens MRI Purchase & renovation" published 15 May 2024, 226 days later ([tender](https://a856-cityrecord.nyc.gov/RequestDetail/20240515103)).
- Saw: application 231278, received 5 Jun 2023, relocate an MRI suite, Lincoln Medical Center ([register](https://health.data.ny.gov/resource/h343-jwie.json?con_project_number=231278)). Predicted: an MRI tender. Happened: "Lincoln Hospital Center MRI Purchase & Suite Construction" published 9 Jul 2025, 765 days later ([tender](https://a856-cityrecord.nyc.gov/RequestDetail/20250709002)).

**More states (repeat of the New York measurement).**

| State | Status | What was counted |
|---|---|---|
| Virginia (letters of intent to the state health department, University of Virginia tenders on eVA) | PARTIAL, small N | 11 requests since Oct 2018; followed within 36 months by a tender naming the same unit: 4 of 7 with full follow-up (4 of 11 in all); same match in the 36 months before: 0 of 11; 7 pairs, median 381 days from the letter, all 30 days or more; 3 of 4 imaging tenders had a request first, 3 of 11 of all health-system project tenders |
| Virginia, 2009 to 2017 (monthly report in the Internet Archive) | PARTIAL, weak date proof | 3 capture-dated pairs (10, 10, 20 days); 0 of 11 later requests confirmed; for one building project the designer and construction-manager tenders came 811 and 587 days before the permit request |
| North Carolina (decisions and exemption letters, state portal eVP) | DEAD as a monitor | 38 signals from the state university hospital against 3 solicitations on the portal; 2 pairs (166 and 1,210 days); 3 cases where the tender came 1, 14 and 35 days before the exemption letter |
| Kentucky (monthly permit newsletter, state university hospital bid page; both dated by Internet Archive captures) | PARTIAL, N of 3 | 1 of 3 applications followed by a tender naming the same unit (2 of 3 with a loose link); same words before the signal: 0 of 3; 6 pairs, median 493 days; 4 of 103 hospital-unit tenders had an application first, and 0 of the 5 imaging, radiotherapy and cath-lab tenders |
| Georgia | DEAD (tender side) | 1 hospital-authority notice among 40,057 local notices |
| Hawaii | DEAD (tender side) | 508 applications, 35 by the public hospital corporation; its tenders are not listed to a visitor |
| Mississippi, Michigan, South Carolina, Connecticut, Alabama | not measured | pages refused scripts or timed out |

- Saw: letter of intent VA-8630, "add one MRI scanner at University Hospital", posted 28 Feb 2022 ([letter](https://www.vdh.virginia.gov/content/uploads/sites/96/2022/02/VA-8630-University-of-Virginia-Medical-Center-2-28-2022.pdf)). Predicted: a design or construction tender for a new MRI room. Happened: "RFP 22-02 Focused Ultrasound & MRI Expansion" on 24 Apr 2022, 55 days later, and the construction-manager tender on 12 Dec 2022, 287 days later ([tender](https://mvendor.cgieva.com/Vendor/public/IVDetails.jsp?PageTitle=SO%20Details&rfp_id_lot=4390&rfp_id_round=1)).
- **What carries from New York.** A request for one more scanner at a public hospital is followed months later by a tender that names it; the application is the signal (in Virginia one tender came 365 days before the decision). **What does not.** For big building projects the hospital hires its designer before it files the request, so the permit is late for the first tenders and early only for trade packages and equipment. An exemption letter for a like-for-like replacement is written when the hospital already has its quote: too late.
- **Why so few pairs outside New York.** Only two other public hospital systems (the state universities of Virginia and Kentucky) both file in a dated public permit register and post all tenders on a page that can be read in full. Public bodies filed 40 of Virginia's 551 requests; 29 of those 40 are by two hospital authorities that do not post on the state portal.
- Detail: `vcon/RESULT.md`; 18 pairs (PZV), 5 tender-first rows in `vcon/negative.csv`, 62 register-dated Virginia rows kept out of the pairs file because their public date cannot be proven.

**What to tune.** Use the application, not the decision: in 10 of 35 pairs the tender came out before the state decided. Fewer false alarms: keep applications of USD 1m and more, drop withdrawn ones. Fewer misses: like-for-like replacements need no permit, so pair this link with equipment age and the contract end date.

**Fixed-date test.** Frozen on 28 Nov 2025, 17 applications by the city's public hospitals were open; 4 got a tender in the next 12 months, against 3 of 17 in the placebo, and none of the 4 equipment applications did. Three equipment suites (linear accelerator, CT scanner, nuclear camera) were tendered in 2026 with no application. The long-run count stands, but the forward year does not confirm it.

**Limits.** Small N; one reviewer; the public date is proven for the dataset (daily posting, archive captures), not row by row. 11 open predictions are recorded in `health/open_predictions.csv`.

**Carries over.** Countries that license heavy equipment or hospital capacity: France (regional health agency authorisations for MRI, CT and PET), Germany (state hospital plans), Portugal, Japan. Not measured here.

Detail and rerun: `/bulk2/runs/prompthack-viran/work/w3-us-patient-zero/health/RESULT.md`. 206 New York pairs in the pairs file; 41 tender-first rows in `health/negative.csv`.

### 4. The capital plan names the project before the tender (New York City), and what other plans and forecasts give

**Status: PROVEN for the New York City capital plan (exact project ID, median 579 days). Cook County's buying plan and the Texas road letting schedule are PARTIAL. Four federal forecasts (GSA, Homeland Security, NASA, State Department) and New York City concept papers are DEAD.**

**A. New York City Capital Commitment Plan.**
- **Rule.** When an edition of the plan's project data shows a capital project ID with its "bid" milestone starting within 12 months, expect a City Record solicitation that quotes the same project ID.
- **Sources.** Signal: NYC Open Data "Capital Project Detail Data - Milestones" (14 dated editions, Apr 2019 to Oct 2023; signal date = the edition's publication date, checked against Internet Archive metadata for two editions). Tender: City Record Online open data (every city solicitation, with page `https://a856-cityrecord.nyc.gov/RequestDetail/<id>`). Join: exact project ID in the notice title, PIN or text.
- **Hit rate.** 172 of 4,815 flagged project IDs were followed by a solicitation quoting the ID. By managing agency: Design and Construction 122 of 725, Environmental Protection 32 of 258, Transportation 10 of 315, Parks 2 of 1,669. The low total is a join problem: most agencies advertise under their own contract numbers and do not print the plan ID.
- **Lead.** Median 579 days (quartiles 359 to 1,044); 171 of 172 at 30+ days. The tender came a median 341.5 days after the plan's own bid month: add a year to the planned date.
- **Baseline.** Design and Construction plus Environmental Protection projects flagged in an edition: a tender in the next 24 months for 226 of 1,932 (11.7%); the same rows looking 24 months backwards: 124 of 1,932 (6.4%). A looser flag (bid within 24 months) gives no lift: 358 against 349 of 4,443.
- **Coverage (misses).** Of 307 Design and Construction procurements first advertised Oct 2019 to Oct 2024, 228 (74%) had the project in an earlier plan edition and 129 (42%) had the near-bid flag before the tender. Parks: 0 of 509.
- **Case.** Saw: edition of 14 Jan 2021 lists project HWK100SBC "South Brooklyn Crosstown SBS", bid planned for January 2022 ([plan row](https://data.cityofnewyork.us/resource/s7yh-frbm.json?pub_date=20210114&project_id=HWK100SBC)). Predicted: a construction tender for this bus corridor, about a year after the planned month. Happened: "85023B0044-HWK100SBC Reconstruction of Southern Brooklyn Crosstown SBS" on 1 Mar 2023, 776 days after the signal ([notice](https://a856-cityrecord.nyc.gov/RequestDetail/20230127114)).
- **Case.** Saw: edition of 5 Aug 2021, project PO79BMAJU "26th Precinct roof, windows and facade", bid planned March 2022. Happened: tender quoting PO79BMAJU on 23 Jan 2023, 536 days later ([notice](https://a856-cityrecord.nyc.gov/RequestDetail/20230117105)).
- No pair is medical: this department builds roads, sewers, libraries and precincts. The value is the method, a dated plan with an ID that reappears in the tender.

**B. Cook County (Illinois) yearly Buying Plan. PARTIAL.** A dated public list of what the county intends to buy, with the planned advertising quarter. Title join (75% of words): 192 of 1,061 plan lines matched a county tender; fiscal 2023 to 2026: 134 of 692 forward against 79 of 692 time-reversed (the county re-buys the same things, so titles alone cannot tell a new tender from last cycle's). Coverage: 130 of 737 tenders (18%). Only the bid closing date is public (median 191 days after the plan), so these rows are not in the pairs file. Medical cases: plan line "Stroger MRI Center Expansion" published 21 Feb 2023, then "RFQ for A/E services for JHS Hospital MRI Center Expansion", bids closed 17 Jul 2024; "Autopsy Supplies" with its current contract number in the 2025 and 2026 plans, re-tendered with bids closing 5 Aug 2026. From 2026 the county prints the plan line number in the tender title, which will make this an exact join.

**C. Texas road letting schedule (TxDOT open data). PARTIAL.** Exact project ID. Of 465 projects planned to let in the next 30 days, 434 were let (93%), against 2 of 948 planned for the following three months; coverage 455 of 461 lettings. But the only archived copy is 30 days old, so the measured lead is 6 days. The register is accurate; proving long lead needs monthly copies saved from now.

**D. GSA Acquisition Gateway forecast. DEAD for back-testing.** The Internet Archive holds 25 rows per capture out of 4,542 to 14,142, and the live call returns none today. Of 80 archived rows 11 matched a SAM notice by title, against 12 in the time-reversed placebo: no lift. 9 hand-checked pairs are kept (two are instruments, for example "Noise Dosimeters", 219 days).

**E. New York City concept papers before human-services RFPs. DEAD on City Record data.** 7 of 121 matched; the RFPs are released in another portal (PASSPort), which was not read.

**F. Homeland Security forecast (DHS), re-checked with a placebo. DEAD as a join.** An earlier lane (us-forecasts.md) found 12% of 4,623 forecast lines matched a later SAM notice by title. We re-ran it on ten archived copies of the feed (5,243 lines, April 2023 to November 2026) with a time-reversed placebo: 250 of 2,115 lines matched a later solicitation (same industry code, 75% of title words) against 197 matched to an earlier one. So most title matches are repeat buys (ship repairs with similar names), not the forecast coming true. Exact joins are rare: 141 of 34,803 DHS notices quote a forecast number, 7 of them after the archived copy and none in a solicitation; the replaced contract number was quoted for 3 of 144 re-compete lines. Coverage: 471 of 9,832 DHS solicitations since June 2024 (5%), nearly all through the noisy rule. Why: more than half of the forecast lines are ordered under existing frameworks and never reach SAM.gov, and solicitations do not repeat the forecast number. One clean case: forecast line F2024065526 (re-compete of a detention services contract, in the copy archived 30 May 2024, `http://web.archive.org/web/20240530010339/https://apfs-cloud.dhs.gov/api/forecast/`) → solicitation 70CDCR24R00000013 on 30 Sep 2024, joined by the old contract number. The feed closed on 30 Oct 2026. Numbers: `dhs/dhs_numbers.json`.

**G. More federal forecasts (NASA, State Department, Veterans Affairs, Health and Human Services). DEAD.**

| Forecast | Forward | Same rule backwards | Exact join | Coverage |
|---|---|---|---|---|
| NASA Acquisition Forecast (two archived copies, 2024 and 2025) | 15 of 232 lines and 2 of 119 matched a later solicitation | 17 of 232 and 12 of 119 matched an earlier one | 36 lines chain to a solicitation through the awarded contract number: 7 after the archived copy, 29 on or before it | 20 of 1,490 NASA solicitation numbers; 2 of 333 with medical or laboratory codes |
| State Department forecast (fiscal 2025 file) | 24 of 280 | 31 of 280 | 1 line with a solicitation quoting the old contract number | 3 of 6,664 |
| Veterans Affairs forecast | not measured: no dated copy of any row exists (the archive holds an empty viewer, the live report asks for a login) | | | |
| Health and Human Services forecast | not measured: behind a login | | | |

- The title rule itself is sound: on the 36 chained NASA lines it finds the right solicitation in 21 and a wrong one in 0. The forecast copy is simply not earlier than the tender.
- The forecast's own date is late: the 7 exact NASA cases came a median 255 days after the first day of the quarter the forecast named.
- 61 of 225 NASA lines are orders under existing frameworks and never become an open tender.
- So four federal forecasts (GSA, Homeland Security, NASA, State) fail the same test. A forecast is a list to read by hand, not a signal to join. 23 pairs kept (7 exact, 16 read by hand), 30 tender-first rows in `fcast/negative.csv`. Detail: `fcast/RESULT.md`.

**What to tune (A).** Fewer false alarms: keep the two agencies that quote the ID and a bid milestone within 6 to 12 months. Fewer misses: use every plan line, not only the near-bid flag (74% against 42%).

**Carries over.** Any plan that publishes a project code the buyer repeats in the tender: yearly procurement plans are mandatory in Poland, Spain and Portugal; UK council capital programmes; Finnish municipal investment programmes usually carry no code. Not measured.

Detail, limits and rerun: `/bulk2/runs/prompthack-viran/work/w3-us-patient-zero/plans/RESULT.md`. 172 + 9 + 5 pairs in the pairs file, plus 23 from the NASA and State Department forecasts.

### 5. University board papers name the project number before the tender

**Status: PROVEN in two university systems (Texas A&M, Georgia), PARTIAL in a third (Texas Tech). Best coverage of any link: 117 of 123 Texas A&M tenders had an earlier board signal. Gifts: measured, the gift itself adds nothing; the board step is the signal.**

**Texas A&M University System.**

- **Rule.** When a capital project number first appears in a Texas A&M University System Board of Regents document, expect a design or construction solicitation with the same number in its ID on the Texas state portal (ESBD).
- **Sources.** Signals: 133 Board PDFs (agenda books with the capital plan, agenda indexes, minutes); signal date = the upload time of the PDF on the Regents site (public media API; agenda books go up 5 to 7 days before the meeting). Tenders: Texas ESBD, full harvest Sep 2022 to Nov 2026.
- **Join.** Exact shared identifier (member prefix and four-digit number, as in RFQ-09-3426).

**Numbers.**
- **Hit rate.** 85 project numbers first appeared May 2022 to Nov 2025; 47 were followed by a first tender with the same number, 5 had been tendered already, 33 have no tender yet (they include private developments on System land and projects marked unfunded).
- **Lead.** Median 174 days to the first tender (5 to 873); 41 of 47 at 30+ days, 34 of 47 at 90+ days. All 127 pairs (every later tender with the number, construction after design included): median 201 days.
- **Baseline.** Same-number tender in the year before first appearance: 5 of 85; in the year after: 35 of 85.
- **Coverage (misses).** 70 project numbers had their first ESBD tender from Dec 2022: 65 were in a Board document first, 4 only after the tender (14 to 64 days late), 1 never. By tender: 117 of 123.
- **What does the work.** The full agenda book. Indexes and minutes alone: 21 of 70 signals followed, median lead 41 days, coverage 32 of 70.

**Three cases (signal, prediction, outcome).**
- Saw: agenda book uploaded 4 Nov 2022 lists project 23-3400 ([PDF](https://hub.tamus.edu/regents/wp-content/uploads/sites/28/2022/11/RegularAgendaBinderNov2022.pdf)). Predicted: a solicitation numbered 23-3400. Happened: RFP-23-3400 "Health Science Center dentistry main building renovation, Dallas" on 14 Mar 2023, 130 days later ([tender](https://www.txsmartbuy.gov/esbd/RFP-23-3400)).
- Saw: agenda book uploaded 22 May 2025 lists project 02-3457 ([PDF](https://hub.tamus.edu/regents/wp-content/uploads/sites/28/2025/05/Regular-Binder-May-29-2025.pdf)). Happened: TAMUS-RFQ-02-3457 "West Campus Vivarium" (architect-engineer) on 13 Oct 2026, 509 days later ([tender](https://www.txsmartbuy.gov/esbd/TAMUS-RFQ-02-3457)).
- Saw: agenda book uploaded 11 Aug 2023 lists project 28-3419 ([PDF](https://hub.tamus.edu/regents/wp-content/uploads/sites/28/2023/08/RegularBinderAugust-17-2023.pdf)). Happened: RFQ-28-3419 "Hypersonic wind tunnel" on 8 Jan 2024, 150 days later ([tender](https://www.txsmartbuy.gov/esbd/RFQ-28-3419)); the construction tender CSP-28-3419 followed.

**University System of Georgia (Board of Regents agendas 2013 to 2026, 130 with text; tenders: Georgia Procurement Registry, 11,892 university events).**

| Signal | Join | Pairs | Median lead | Followed | Placebo (before vs after) | Projects caught |
|---|---|---|---|---|---|---|
| Line in the yearly capital request (design or small projects) | name to the Board's project number, then exact number | 299 | 311 d | 79 of 124 (design section 37 of 47) | 2 vs 74 of 124 | 63 of 118 state-funded projects |
| Project number first printed in an agenda | exact number | 325 | 77 d | 99 of 200 | 43 vs 125 of 200 | 111 of 168 |
| Board authorises a project (states the funding source) | exact number, or name by hand | 159 | 31 d | 94 of 253 | 25 vs 66 of 253 | 52 of 125 |

- **Coverage of real tenders since Jul 2014.** Regents office capital tenders: 166 of 230 had an earlier Board signal (112 at 180+ days). State construction agency tenders printing a university project number: 133 of 148. The institutions' own capital tenders: 54 of 666; small works never go to the Board.
- **Case.** Saw: capital request of 8 Sep 2022 lists "College of Coastal Georgia - Nursing and Health Science Addition" ([agenda](https://pxl-usgedu.terminalfour.net/prod01/channel_4/media/usg/regents/board-meetings/BoR_Agenda_September_8_2022.pdf)). Predicted: a design tender numbered by the Board within a year. Happened: J-406 "Nursing and Health Science Addition" published 7 Jun 2023, 272 days later ([tender](https://ssl.doas.state.ga.us/gpr/eventDetails?eSourceNumber=2347200J-406&sourceSystemType=doas)).

**Do gifts predict the tender? (the brief asked)**
- **Georgia, gift-funded against other funding** (the authorisation states the source): gift, donor or foundation money 25 of 60 followed by a tender, median 35 days; other funding 65 of 182, median 31 days. No difference.
- **Georgia, the Board names a building after a donor: DEAD.** Of 72 namings, 6 matched a later tender by name (2 real) and 4 an earlier one; in 3 cases the design tender was out 49 to 183 days before the naming. Buildings are named when they exist or are already under construction.
- **Texas Tech University System** (49 agenda books; 40 project tenders on the Texas portal). First Facilities Committee item for a project: 18 of 30 followed, median 101 days, placebo 8 before against 16 after; gift-funded 10 of 11, others 7 of 15 (small numbers). The item comes after the design tender (design tenders caught 1 of 8) and before the builder tender (17 of 21). The five-year capital plan line is the only signal ahead of the design tender: 3 of 44 new lines followed so far, a watch list.
- **Reading.** The gift is not the signal; the board step is. The earliest useful paper is the yearly capital request (about ten months before the design tender). Gift press releases were not harvested: not measured. University of Illinois board papers could not be read (the site refuses the box): not measured.

**What to tune.** Fewer false alarms: drop rows marked unfunded or to be decided, or wait for the item "amend the capital plan to add the project and appropriate pre-construction funding" (effect not measured). Fewer misses: read every agenda book on its upload day.

**Carries over.** Any public university or hospital system whose board papers carry project numbers the buyer reuses in tender IDs (University of Texas System, Ohio, Iowa, California: not measured). In Finland the wellbeing-county and municipal board investment decisions play this part.

**Limits.** Three university systems; buildings, not instruments (equipment purchases do not print the project number). Detail and rerun: `/bulk2/runs/prompthack-viran/work/w3-us-patient-zero/grants/RESULT.md` (Trace C) and `ugifts/RESULT.md`. 127 + 828 pairs in the pairs file (584 distinct Georgia and Texas Tech tenders; a tender can follow two kinds of signal); 267 tender-first rows in `ugifts/negative.csv`.

### 6. The council agenda item that authorises the bid

**Status: PROVEN in two bodies in depth (Madison, Wisconsin; San Diego County, California). DEAD where the council only sees the award (three Texas cities) or votes on the day of issue (Orange County Transportation Authority). A habit of some bodies, not a general rule.**

- **What the trace is.** Some councils put "approve plans and authorise the Board of Public Works to advertise and receive bids" on the agenda before the tender is advertised. Agendas are open through the Legistar API. Of 82 Legistar bodies that answered, most large cities have no such items: the first agenda appearance is the award.
- **Sources (Madison).** Signal: Legistar item; signal date = the first meeting that carried it (the agenda itself is posted a median 5 days earlier, not used, so leads are understated). Tender: the city's public works bid results and contract books; tender date = the first newspaper advertisement date printed in the contract book. Join: same project title (strict rule).

**Numbers (Madison).**
- **Hit rate.** 126 of 175 signals old enough to judge were followed by a tender within 12 months (72%); 47 found no tender by title.
- **Lead.** 118 pairs with a read advertisement date: median 32.5 days (quartiles 22 to 57), 59 of 118 at 30+ days.
- **Baseline.** The same title match in the year before the signal: 4 of 175.
- **Coverage (misses).** 174 of 228 public works tenders (76%) had an earlier agenda item; 54 missed (yearly programme contracts, merged street districts).
- **Two earlier signals in the same city.** The "intent to establish an assessment district" resolution names the street and the construction year: 26 pairs, median 134 days, 20 of 42 followed, placebo 0, covers street works only (25 of 228). The city's own "All Projects" list shows the contract number before it is advertised (dates from Internet Archive captures): 102 pairs, median 129 days, 133 of 266 followed within 12 months, coverage 191 of 247 (77%); 56 were captured too late.
- **Together.** Agenda item or project list saw 151 of 158 tenders (96%) before they were advertised.

**Three cases (signal, prediction, outcome).**
- Saw: agenda item 78780 at the Board of Public Works on 19 Jul 2023 ([item](https://madison.legistar.com/gateway.aspx?m=l&id=/matter.aspx?key=88834)). Predicted: a construction tender for the PFAS water treatment plant at Well 15 within 12 months. Happened: advertised 21 Dec 2023, 155 days later, contract 9342 ([contract book](https://www.cityofmadison.com/business/pw/contracts/documents/9342%20Contract.pdf)).
- Saw: item 78073 on 7 Jun 2023 ([item](https://madison.legistar.com/gateway.aspx?m=l&id=/matter.aspx?key=88252)). Predicted: a construction tender for the Madison Public Market. Happened: advertised 20 Jul 2023, 43 days later, contract 8595 ([contract book](https://www.cityofmadison.com/business/pw/contracts/documents/8595%20Contract.pdf)).
- Saw: intent resolution "Hammersley Road Resurfacing Assessment District - 2024" on 20 Jul 2022 ([item](https://madison.legistar.com/gateway.aspx?m=l&id=/matter.aspx?key=84263)). Predicted: a resurfacing tender in the named year. Happened: advertised 9 Nov 2023, 477 days later, contract 8762 ([contract book](https://www.cityofmadison.com/business/pw/contracts/documents/8762%20Contract.pdf)).

**Second body: San Diego County (Board of Supervisors, Legistar; tenders from the county's open BuyNet register, 3,211 rows).**
- **Rule.** A Board item that authorises staff to "advertise and award" a construction contract or to issue a "competitive solicitation" for a named service; a tender with the same name follows (three shared distinctive words, 75% of the shorter name; 57 pairs by that rule, 10 after reading both titles).
- **Hit rate.** 46 of 85 signals old enough to judge were followed within 12 months (54%), 10 more later. Construction 30 of 43; services 16 of 42.
- **Lead.** 67 pairs, median 140 days (quartiles 71 to 265), 59 of 67 at 30+ days.
- **Baseline.** The same match in the 12 months before the item: 6 of 85, against 47 of 85 after.
- **Coverage (misses).** 89 of 2,431 tenders begun since March 2023 had an earlier Board item (4%): construction bids 54 of 376, proposals 34 of 490, quotes 0 of 1,329. The Board sees the large named purchases, not the everyday ones.
- **Case (medical).** Saw: Board item 23-194 on 4 Apr 2023 ([item](https://sdcounty.legistar.com/gateway.aspx?m=l&id=/matter.aspx?key=6206)). Predicted: a county tender for the named molecular diagnostics system with reagents. Happened: tender BPM011756 "BD MAX system, preventative maintenance, and as needed reagents, supplies and consumables" published 2 Jun 2023, 59 days later ([tender](https://sdbuynet.sandiegocounty.gov/page.aspx/en/bpm/process_manage_extranet/11978)).

**Other bodies.**

| Body | What the item is | Result |
|---|---|---|
| Redondo Beach, California | council authorises advertising, by job number | PARTIAL: 5 pairs, median 9 days, 2 of 5 at 30+ days; 6 of 8 bid-table rows had an earlier item; archive too thin for 11 items |
| Napa County, California | board authorises advertising, by project number | PARTIAL: 51 of 55 authorise items reached an award item with the same number within a year; 2 pairs in the first wave and 4 from archived bid pages have an advertisement date (median 4.5 days, 0 of 4 at 30+ days) |
| San Mateo County, California | board calls for sealed bids, title prints the due date | same weeks: due date a median 23 days after the meeting (23 of 47 items); no pairs |
| El Paso, Texas | council item names the solicitation number | DEAD: of 121 solicitations, 66 named by the council, 0 before issue; first item a median 133 days after issue |
| McKinney, Texas | same | DEAD: 49 solicitations, 8 named, 0 before issue; 107 days after |
| Dallas, Texas | same | DEAD: 26 named, all after bid close (median 127 days) |
| Orange County Transportation Authority | board approves release of the request for proposals | DEAD: of 25 items with a stated issue date, 19 issued the same day, 5 within a week |
| St. Paul, Minnesota | phrase hits | no signal: 466 of 468 hits set hearing dates, not purchases |

Not measured: Hayward, Santa Barbara County, Culver City, Phoenix, Monterey (their bid portals stop at a human-verification step, which we did not operate by machine).

**What to tune.** Fewer misses: add plan-approval items and the project list (64% to 76% to 96%), join on the city project number in the fiscal note. Fewer false alarms: exact titles only. More lead: the agenda posting time (5 days) and the intent resolution.

**Carries over.** Council information systems with open interfaces: Germany (OParl), the Netherlands (Open Raadsinformatie), Finland and the Nordics (board agendas and decisions), the UK (cabinet reports asking for "approval to procure"). Not measured here.

**Limits.** Two bodies in depth; mostly public works, one medical pair. The join is by name where the body prints no number. Detail and rerun: `/bulk2/runs/prompthack-viran/work/w3-us-patient-zero/council/RESULT.md` and `xcouncil/RESULT.md`. 254 + 76 pairs in the pairs file; 109 award-stage or tender-first rows in `xcouncil/negative.csv`.

### 7. Bond referendums and school boards (Texas, Georgia)

**Status: PROVEN but narrow for "what will be tendered"; DEAD for "when". A passed bond does not move the buyer's tender rate; it names the projects for years ahead.**

- **Sources.** Signals: Texas Bond Review Board register of local bond elections (open data, 4,679 issuer elections; since 2021: 787 passed, 325 failed); Georgia Secretary of State results (173 county sales-tax and bond questions, 148 passed); City of San Antonio bond project layer (188 projects of the 2022 bond); BoardBook agendas of four Texas school districts (616 meetings, 32,924 items). Tenders: Texas ESBD (35,633 postings, 1,946 local capital tenders), Georgia Procurement Registry (40,057 local events).

**Numbers.**

| Trace | Rule | Pairs | Median lead | How often right | Baseline | Real tenders caught |
|---|---|---|---|---|---|---|
| A. Tender names the bond | title says "<year> Bond", same buyer passed a bond that year | 76 | 1,148.5 d (first tender per programme: 2, 14, 87, 277, 706 d) | 5 of 61 passed bonds; 5 of 44 at USD 100m or more; 0 of 17 smaller | failed bonds 0; no referendum 1 of 258 | 37 of 871 capital tenders from buyers with a recent bond |
| B. Tender names a bond project (San Antonio) | every distinctive word of the project name is in the tender title | 70 | 1,129 d | 62 of 188 projects | names from the 2017 bond 5 of 150; other cities' tenders 3 of 188 | 70 of the city's 392 capital tenders |
| C. Board approves the design agreement (Pasadena school district) | later tender names the same project | 20 | 176 d | 15 of 33 | tender in the year before: 0 of 34 | 20 of 51 capital tenders |
| D. Board orders the bond election (Fort Bend school district) | tenders naming the proposed bond appear before the vote | 5 | 66 d | one programme | not measured | not measured |
| E. Georgia tender cites the sales tax just passed | title cites the tax, same county | 7 | 99 d | 5 of 90 | not measured | 7 of 54 tax-citing tenders |

**DEAD, with the reason.**
- **Any capital tender after a passed bond (Texas, buyer level).** Within 12 months: passed 18 of 39, failed 3 of 10, no referendum 158 of 378. Best case (buyers that post capital tenders at all): 25 of 35 against 158 of 258. A buyer that builds regularly tenders with or without a vote. Only 64 of 787 bond issuers post on the state portal, so the sample is thin.
- **Georgia county sales-tax referendums (buyer level).** Passed: 62 of 90 had a capital tender after and 68 of 90 before; counties with no vote 653 of 893. No rise.
- **School board "authorise to advertise".** In four Texas districts the boards vote on the award, not the advert: 1,100 award items against 3 pre-procurement items; of 158 bid numbers named by a board, 0 were named before posting (first mention 48 to 135 days after).

**Three cases (signal, prediction, outcome).**
- Saw: Hays County voters carried a USD 439.6m road bond on 5 Nov 2024 ([register](https://data.texas.gov/resource/kbmc-qmvg.json?governmentname=Hays+County&electiondate=2024-11-05T00:00:00.000)). Predicted: engineering tenders for the road programme. Happened: "RFQ 2025-Q02 General Engineering Consultant - 2024 Road Bond" posted 7 Nov 2024, 2 days later ([tender](https://www.txsmartbuy.gov/esbd/RFQ2025-Q02)).
- Saw: San Antonio's 2022 bond, carried 7 May 2022, lists "Fire Station #33 Facility Replacement", USD 12.5m. Predicted: a construction tender with that name. Happened: RFCSP2026071 posted 15 Jun 2026, 1,500 days later ([tender](https://www.txsmartbuy.gov/esbd/RFCSP2026071)).
- Saw: Pasadena school board item of 25 Oct 2022, design agreement for "2022 Bond Program - New Parks Elementary" ([agenda](https://meetings.boardbook.org/Public/Agenda/1894?meeting=552481)). Predicted: a construction tender for the school. Happened: "2022 Bond - New Parks Elementary School Replacement", 24P-012LP, posted 21 Feb 2024, 484 days later ([tender](https://www.txsmartbuy.gov/esbd/24P-012LP)).

**What to tune.** Fewer false alarms: require the bond year in the title and a bond of USD 100m or more (all 5 hits were that size); drop survey and soil-testing agreements from the board rule. Fewer misses: add the bond project list (34 of the 70 San Antonio tenders do not say "bond" in the title) and the districts' own bid portals, because most large-bond districts do not post on the state portal.

**Limits.** The signal date is the election date; the day the register row appeared is not proven, and 4 pairs with a lead under 15 days depend on it. The San Antonio project list is today's copy; that the names were public before the vote is not proven. Trace A rests on 5 programmes, B on one city, C on one district. None of these rows is medical technology.

**Carries over.** Where voters or a council approve a named investment programme: Swiss cantonal and municipal credit votes, Nordic municipal investment programmes, UK school rebuilding programmes. Not measured.

Detail and rerun: `/bulk2/runs/prompthack-viran/work/w3-us-patient-zero/bonds/RESULT.md`. 178 pairs in the pairs file (125 distinct tenders; a tender can sit under two rules); 161 tender-first rows in `bonds/negative.csv`.

### 8. The design contract comes before the building contract (VA project numbers)

**Status: PROVEN. Longest exact-identifier lead in the federal data: a median of 2.4 years.**

- **What the trace is.** A VA hospital that will renovate a room for a new scanner first hires an architect-engineer. That design notice and the later construction notice both carry the hospital's own project number in the title (for example 553-CSI-022). Medical equipment for the room is bought around the construction.
- **Source.** SAM.gov notices of the Department of Veterans Affairs, fiscal year 2020 to 27 Nov 2026 (244,138 notices; yearly public extracts). Notice URL `https://sam.gov/opp/<NoticeId>/view`; date = posted date.
- **Join.** Exact project number in both titles. Signal = first notice in the design phase (product code C, or the words A/E, design, SF 330); tender = first construction notice (product codes Y or Z; presolicitation, solicitation or sources sought).

**Numbers (script `chain/l4_design_build.py`).**
- 4,479 distinct project numbers; 1,390 with a design notice, 2,824 with a construction notice, 416 with both.
- **Order check (the placebo).** Of the 416, construction came after design in 380 and on the same day or before in 36.
- **Lead.** Median 876 days (quartiles 575 to 1,192). 372 of 380 at 30 days or more; 344 of 380 at one year or more.
- **Hit rate (forward).** Design notices first seen in fiscal 2020: 51 of 135 followed by a construction notice with the same number so far (25 within 24 months). Fiscal 2021: 66 of 184. Fiscal 2022: 95 of 252. Fiscal 2023: 86 of 332. Fiscal 2024: 57 of 197. Fiscal 2025: 15 of 138 (still open). For the three oldest years together: 212 of 571 (37%).
- **Coverage (misses).** Construction projects whose number first appeared from 1 Oct 2025: 539; 162 (30%) had an earlier design notice with the same number, 159 of them 30 or more days earlier. The year before: 75 of 366 (20%); our copy starts in Oct 2019, so older designs are unseen. Of all 1,480 VA construction solicitation numbers since 1 Oct 2025, 986 (67%) carry a project number in the title at all.
- **Medical rooms.** 40 of the 380 pairs name a clinical room or system in the title (X-ray, CT, PET/CT, linear accelerator, cath lab, sterile processing, pharmacy, laboratory).

**Three cases (signal, prediction, outcome).**
- Saw: "First floor X-ray room CC157, A/E, 553-CSI-022" posted 22 Jan 2024 ([design notice](https://sam.gov/opp/7874f159ba49413abfa7f9926e5a6254/view)). Predicted: a construction tender for the X-ray room, and the X-ray system with it. Happened: construction presolicitation 553-CSI-022 posted 17 Nov 2026, 1,030 days later ([notice](https://sam.gov/opp/2cb4a6354be04cc89c5d6125945b1892/view)).
- Saw: "A/E construct LINAC room and support space, project 675-CSI-134" posted 18 Oct 2023 ([design notice](https://sam.gov/opp/f8bd443ae75e4ac59f422e43d4a21c32/view)). Predicted: a construction tender for a linear accelerator room. Happened: construction notice for 675-CSI-134 posted 14 Jul 2026, 1,000 days later ([notice](https://sam.gov/opp/5a4ff668942140878055cc674c34c850/view)).
- Saw: "589A7-25-503 Prepare site for cath lab equipment" (design) posted 5 Mar 2025 ([design notice](https://sam.gov/opp/c24bd2cc8dff45ec86ce399a2cabfdaa/view)). Happened: construction notice with the same number posted 29 Apr 2026, 420 days later ([notice](https://sam.gov/opp/1b2d4bfbf8fc4b17b9dbd8e5938a0060/view)).

**What to tune.** Fewer false alarms: wait for the design *award* (the design is then funded), or keep titles that name the equipment. Fewer misses: read the project number from the notice text and attachments, not the title only; add projects designed in-house (no design tender exists for them).

**Carries over.** Every country tenders design before works. Where the buyer reuses a project name or number: EU notices with CPV 71 (architect and engineering services) before CPV 45 (works) from the same buyer, Finland's Hilma (design, then contractor), Japan (design commission, then construction order). Not measured outside the US.

**Limits.** One agency; the equipment tender itself is not joined, only the room it goes into. All 380 pairs are in the pairs file (`us-va-design-then-build`), both notices fetched live today.

### 9. Contract end date and option years (Viran asked: what do the renewals add, how wide must the window be?)

**Status: MEASURED on the Department of Veterans Affairs (the largest federal buyer of medical equipment and hospital services), then checked on all agencies with exact pairs (section E).**

- **What the trace is.** Every federal contract record carries three dates from the day it is signed: start, *current* end (the base period, moved forward each time an option is exercised) and *potential* end (the "ultimate" date if every option is used). Each option exercise is its own dated record.
- **Source.** USAspending award data archive, VA contracts, fiscal years 2018 to 2026 (1,201,640 transactions, 618,840 awards; files `FY20xx_036_Contracts_Full_20261106.zip` from files.usaspending.gov). Award page: `https://www.usaspending.gov/award/<id>`. A record is public within days of signing (VA is not under the 90-day defence delay).
- **Tender side.** SAM.gov notices (109,854 VA notices, Oct 2023 to 27 Nov 2026).

**A. Which end date is right? (no tender join needed)** VA contracts with at least one option exercised whose ultimate date, as stated at award, fell between Oct 2022 and Mar 2026: 11,884.
- 6,771 (57%) ended within 30 days of the ultimate date.
- 2,500 (21%) ended more than 30 days early, i.e. options were left unused (2,341 of them more than 180 days early). The re-buy comes early for these, and the only warning is an option that is not exercised on its anniversary.
- 2,613 (22%) ran more than 30 days past the ultimate date (bridge extensions); 745 of them more than 200 days past.
- Median distance from the base-period end to the ultimate date: 1,461 days (four option years).

**B. When does the re-tender appear? Exact pairs.** 194 VA notices quote the number of an existing VA contract (for example a title "Replaces contract: 36C24719P0788"; 138 of the 194 also carry words such as incumbent, follow-on, current contract or expires), joined to that contract's record by the exact number. The 138 give the same picture: 17%, 54% and 70% for the three dates below.
- Notice date minus **base-period end**: median +892 days (quartiles +168 to +1,435). A watcher that only has the first end date is two and a half years early.
- Notice date minus **ultimate end date**: median minus 22 days (quartiles minus 111 to plus 128).
- Notice date minus **current end date as it stood on the notice day** (updated with each option): median minus 22 days (quartiles minus 68 to plus 165).
- Share of the 194 notices inside a window of 365 days before to 90 days after: base-period end 17% (33); ultimate date 52% (100); current end date updated with every option 68% (132).

**C. Forward test.** Take the 5,953 VA contracts (definitive contracts and orders with at least one option exercised) whose ultimate date fell between Oct 2024 and Jun 2026. Rule: the successor is the next award from the same contracting office under the same product or service code whose description shares most of its words with the old one and that starts between 60 days before and 200 days after the ultimate date; its tender is the SAM notice with the successor's own solicitation number (exact).
- Successor award found: 1,067 of 5,953 (18%). Same supplier won again: 599 of the 1,067 (56%).
- Successor solicited openly on SAM (a notice before the award): 397 of 5,953 (6.7%).
- **Baseline (contracts not due):** 2,804 VA contracts with the same properties whose ultimate date is three years later, tested with the date moved back three years: successor 271 (9.7%), SAM notice 80 (2.9%). So being due roughly doubles the rate; the match itself is a floor (renamed requirements, moved offices and orders under schedules are missed).
- A cruder rule, "any notice from the same office with the same product code in the window", is DEAD: 70% for due contracts and 73% for contracts not due.
- **Timing of the 397 SAM notices against the ultimate date:** median 39 days before; 10% came more than 162 days before, 10% more than 99 days after. 87% (344) fall between 365 days before and 90 days after; 71% (283) between 270 days before and 30 days after. Against the base-period end only 15% (58) fall in the same window.

**D. Is an option that is not exercised a warning? Measured: it confirms the re-buy but rarely gives lead.**
- Option exercises are recorded a median 13 days before the end date they replace: 31,238 of 42,017 (74%) by that date, 36,255 (86%) within 30 days after it. So 30 days after an end date with options left and no new record, the option was most likely skipped.
- 2,021 VA contracts stopped between Oct 2024 and Mar 2026 with at least 180 days of options unused. A matched successor award: 654 (32%), against 1,464 of 12,787 (11%) for contracts that passed an end date in the same months and did exercise the option. In 522 of the 654 the same supplier got the new contract.
- Openly solicited on SAM: 94 of 2,021 (4.7%) against 466 of 12,787 (3.6%). Of the 94 notices, 67 were posted on or before the stop date and only 16 more than 30 days after it; the median notice came 46 days before the stop.
- Reading: when a buyer drops an option the replacement is usually already arranged (the successor starts a median 1 day after the stop). As an early warning the missing option record is DEAD. Its use is to correct the end date: for these 2,021 contracts the ultimate date was wrong by 180 days or more.

**E. All agencies, exact pairs.** SAM notices of every agency quote 5,509 distinct contract numbers; 5,061 contract records were found in USAspending (fetched today), 4,633 with one unambiguous record. 2,001 are quoted with incumbent or follow-on wording at least 30 days after signing: 1,062 contracts and orders, 939 framework contracts.
- **Contracts and orders (1,062).** First such notice minus the ultimate end date: median 140.5 days before (quartiles 472 before to 19 before). 340 (32%) came more than a year before the end, 165 (16%) more than 90 days after it.
- **Window (days before .. 90 after the ultimate date):** 90: 279 (26%); 180: 402 (38%); 365: 557 (52%); 730: 744 (70%); 1,095: 818 (77%).
- **By buyer, 365-day and 730-day window:** VA 96 and 104 of 142 (68%, 73%); Defense 383 and 507 of 757 (51%, 67%); other civilian agencies 78 and 133 of 163 (48%, 82%). VA re-tenders late and close to the end; the others start market research a year or two ahead, so a 12-month window loses half of them.
- **Medical and laboratory codes:** 47 of 61 (77%) inside the 365-day window; median 60 days before the end.
- **Framework contracts (date = end of the ordering period):** 373 of 939 (40%) inside 365 days, 577 (61%) inside 730; median 369 days before. Frameworks are re-competed a year earlier than single contracts.
- The end date had been public for a median of 1,422 days when the notice appeared (889 of 1,062 for more than a year).
- Limit: the ultimate date is the one recorded today, which may have been changed after the notice; the base-period end cannot be rebuilt here without each agency's transaction history.

**F. State and county registers (Illinois public universities; Montgomery County, Maryland).** Same bench: sort each end date into "final" or "renewals remain", look for a later same-title tender by the same buyer (75% of title words), repeat with the end date moved two years (placebo).

| | Illinois universities (1,429 bid contracts with an end date) | Montgomery County (archived contracts register) |
|---|---|---|
| Final end, no renewal left: re-tendered inside 365 d before .. 90 d after | 283 of 847 (33%); bid contracts 218 of 482 | 167 of 352 (47%) |
| Placebo, end date moved by two years | 52 of 766 and 58 of 674 | 8 of 174 and 21 of 352 |
| Base-period end while renewals remain | 25 of 657 (4%), below the placebo | 30 of 631 (5%) |
| Are renewals used? | 2,411 of 2,943 option periods; the real end comes a median 1,096 days after the base end | 852 of 922 contracts with room were extended |
| When the re-tender comes | median 90 days before the final end (quartiles 150 to 37 before) | median 86 days before |
| Window 180 d before .. 90 d after | 260 of the 283 hits | 116 of the 167 hits |
| Coverage: tenders that had the signal first | 206 of 797 (26%); 147 of 384 tenders that led to a term contract | 301 of 786 (38%); bids 123 of 207 |
| Pairs | 371, median lead 392 days | 421, median lead 197 days (lower bound: archive capture dates) |

- Going from 365 to 730 days before adds nothing in Illinois (259 of 761) and doubles the placebo (109 of 766).
- A field called "extend date" is not a hard stop: in Montgomery County 206 of 347 contracts whose extend date equalled the expiration were extended anyway. Re-read the register; the rule fires for good when the contract leaves it.
- Sole-source renewals with the same vendor (Illinois): 409 of 1,342 against 111 of 1,227 in the placebo; a notice, not a tender, so not in the pairs file. "Bridge contract" as a sign of a late re-tender (Montgomery): DEAD, 2 of 211 against 4 of 211 before.

**How wide must the window be?** State and county buyers: 180 days before to 90 after the final end is enough (section F). VA: 12 months before to 3 months after the ultimate date catches 52 to 87%, depending on the join. Other agencies: 24 months before is needed to reach 67 to 82% (section E). Share of VA notices caught, by window around the date (days before .. days after):

| Window | Exact pairs, ultimate date (194) | Exact pairs, current end date (194) | Rule pairs, ultimate date (397) | Any of these on the base-period end |
|---|---|---|---|---|
| 90 before .. 30 after | 64 (33%) | 89 (46%) | 204 (51%) | 15 of 194; 26 of 397 |
| 180 before .. 90 after | 93 (48%) | 120 (62%) | 320 (81%) | 28 of 194; 50 of 397 |
| 365 before .. 90 after | 100 (52%) | 132 (68%) | 344 (87%) | 33 of 194; 58 of 397 |
| 365 before .. 180 after | 130 (67%) | 146 (75%) | 386 (97%) | 48 of 194; 76 of 397 |
| 730 before .. 365 after | 157 (81%) | 177 (91%) | 397 (100%) | 71 of 194; 88 of 397 |

![Which end date tells you when the re-tender comes](/bulk2/runs/prompthack-viran/work/w3-us-patient-zero/img/option-periods.png)

**Three cases (signal, prediction, outcome).**
- Surgical table maintenance, VA Nebraska-Western Iowa. Saw: purchase order 36C26324P0005 signed 1 Oct 2023, base period to 30 Sep 2024, ultimate end 30 Sep 2026 ([contract record](https://www.usaspending.gov/award/CONT_AWD_36C26324P0005_3600_-NONE-_-NONE-/)). Predicted: a new notice in the months before 30 Sep 2026, not in 2024. Happened: notice quoting the old number posted 17 Sep 2026, 13 days before the ultimate end ([notice](https://sam.gov/opp/0cc4dfc9461449e4988d00e7a68cefcb/view)).
- Microscope maintenance. Saw: order 36C24721P0257 signed 31 Dec 2020, base period to 30 Dec 2021, ultimate end 30 Dec 2025 ([contract record](https://www.usaspending.gov/award/CONT_AWD_36C24721P0257_3600_-NONE-_-NONE-/)). Happened: notice "replaces contract 36C247-21-P0257" posted 25 Mar 2025, 280 days before the ultimate end and more than three years after the base-period end ([notice](https://sam.gov/opp/9c69a8beafa744f3a8f28a422d008584/view)).
- Patient ceiling lifts maintenance: the miss an end date alone cannot fix. Saw: contract 36C24721C0003, ultimate end 30 Sep 2025; the last option was not exercised, so the current end stayed at 30 Sep 2024 ([contract record](https://www.usaspending.gov/award/CONT_AWD_36C24721C0003_3600_-NONE-_-NONE-/)). Happened: "replacement contract for 36C24721C0003" posted 21 Jul 2025, 294 days after the contract had already ended ([notice](https://sam.gov/opp/64df79d85d96468ca2469b8f21f13cb1/view)). Here the missing option record in October 2024 came nine months before the notice; section D measures how often that helps (16 of 94).

**What the option periods add, in one line.** The first end date in the record is wrong by a median of two and a half to four years (federal) or three years (Illinois), and a re-tender at that date is no more frequent than chance. The ultimate date puts 52 to 87% of re-tenders inside a 15-month window. Updating the end date with each option exercise lifts the exact-pair figure from 52% to 68% because it also catches the fifth of contracts that stop early.

**What to tune.** Fewer misses: widen the window to 365 days before and 180 after, and move the expected date to the current end date as soon as an option is not exercised (section D). Fewer false alarms: keep contracts with two or more options exercised and a service code; drop one-off orders.

**Limits.** Sections A to D are one agency; section E covers all agencies but only notices that quote the old number; section F is two registers joined by title. The successor rule is word matching and misses renamed requirements. Notices before Oct 2023 are outside our SAM copy.

Pairs file: 194 exact pairs (`us-contract-end-quoted`) and 389 rule pairs with a signal date before the notice (`us-contract-end-successor`); plus 391 all-agency exact pairs outside VA (`us-contract-end-quoted-all-agencies`, one per notice, notice inside 730 days before to 90 days after the ultimate date); and 792 state and county pairs (`us-il-univ-contract-end`, Montgomery County); all notices and contract records were fetched live today (5 federal notices failed the check and are marked).

Files: `chain/l3_va_awards.py`, `l3_va_join.py`, `l3_va_forward.py`, `l3_va_successor_tight.py`, `l3_va_skipped_option.py`, numbers in `chain/l3_va_*.json`; all agencies: `usasp/lookup2/lookup2.py`, `chain/l3_all_agency.py`, `chain/l3_all_agency_ctx.json`; state and county: `kstate/RESULT.md`.

### 10. Schools and libraries: contract expiry and the number of extensions left (FCC E-Rate)

**Status: PROVEN. The cleanest answer we found to "how much do the renewals add".**

- **What the trace is.** Every US school district and library that takes the federal E-Rate discount files a Form 471 each spring. For each contract it states the **contract expiration date**, whether it has **voluntary extensions** and **how many are left**. To buy again it must post a Form 470 (the tender, open for at least 28 days) on the federal portal. Both forms are open data with the entity's number.
- **Source.** USAC open data (Socrata, no key): Form 471 funding requests `opendata.usac.org/resource/qdmp-ygft` (676,342 rows, funding years 2021 to 2026; we use the "Original" version, the values as first filed), Form 470 tenders `jp7a-89nd` (about 25,000 a year) and their service lines `39tn-hjzv`. Signal date = the day the Form 471 was certified (dataset `9s6i-myen`); tender date = the day the Form 470 was certified.
- **Rule.** If an entity's internet or data contract (Category 1) expires by 30 September after the funding year and has no extension left, expect its Form 470 for the next funding year. Join: same entity number, same service category, next funding year.

**Numbers (four cohorts pooled: contracts filed in 2022, 2023, 2024, 2025; tenders for 2023 to 2026; script `erate/erate_link.py`, `erate_pairs.py`).**

| What the filing said | Entities | Posted a tender for the next year | Share |
|---|---|---|---|
| A contract expires, **no extension left** | 20,334 | 16,309 | **80%** |
| A contract expires, **extensions left** | 11,720 | 5,043 | **43%** |
| Nothing expires (baseline) | 36,852 | 6,268 | **17%** |

- Stable year by year: entities whose contracts all expire with no extension: 82% (2022), 80%, 78%, 77% (2025). Baseline 18%, 18%, 18%, 14%.
- **Lead.** Median 288 to 306 days from the filing to the tender. The tender is posted a median 178 to 196 days before the contract expires.
- **Coverage (misses).** Of 39,746 entity-years with a Category 1 tender, 16,312 (41%) were flagged "expires, no extension left"; 5,044 (13%) had an expiring contract with extensions left; 6,273 (16%) had nothing expiring (they re-tendered early); 12,117 (30%) had no contract on file the year before (month-to-month service, new applicants, consortium members).
- Recurring Category 2 services (maintenance, managed Wi-Fi): no extension left 71% (6,478 of 9,062); extensions left 47% (891 of 1,912); nothing expiring 29% (1,425 of 4,967).

**What the extension count adds.** An end date alone mixes two groups: 80% and 43%. With the count of extensions left, the same end date becomes a sure thing or a coin toss. A buyer with extensions left still re-tenders 43% of the time, two and a half times the baseline, so it should stay on the watchlist at lower confidence.

**What to tune.** Fewer false alarms: act only on "no extension left" (80%). Fewer misses: add "extensions left" (coverage 41% to 54%, precision falls to 67% overall).

**Three cases (signal → prediction → outcome).**
- Iditarod Area School District (Alaska). Saw: Form 471 certified 22 Mar 2024, internet contract of USD 12.8m a year expiring 30 Jun 2025, no extension left ([filing](https://opendata.usac.org/resource/qdmp-ygft.json?funding_request_number=2499039703&form_version=Original)). Predicted: a tender for funding year 2025. Happened: Form 470 no. 250019804 certified 7 Feb 2025, 322 days later ([tender](https://opendata.usac.org/resource/jp7a-89nd.json?application_number=250019804)).
- Hawaii Department of Education. Saw: filing certified 22 Mar 2024, contract of USD 3.9m expiring 30 Jun 2025, no extension ([filing](https://opendata.usac.org/resource/qdmp-ygft.json?funding_request_number=2499039602&form_version=Original)). Happened: Form 470 no. 250005831 on 18 Nov 2024, 241 days later ([tender](https://opendata.usac.org/resource/jp7a-89nd.json?application_number=250005831)).
- BAISD Consortium (Michigan). Saw: filing 25 Mar 2024, USD 10.5m contract expiring 30 Jun 2025 ([filing](https://opendata.usac.org/resource/qdmp-ygft.json?funding_request_number=2499039821&form_version=Original)). Happened: Form 470 no. 250019303 on 12 Feb 2025, 324 days later ([tender](https://opendata.usac.org/resource/jp7a-89nd.json?application_number=250019303)).

90 pairs fetched live today (both the filing row and the tender row, HTTP 200, dates present) are in the pairs file; the full cohort is 16,309 pairs.

**Limits.** Telecom and network contracts only, a programme with one national tender portal. The sector is not medical; the value is the measured effect of the extension field.

### 11. The buyer's own pre-notice on SAM.gov

**Status: MEASURED. Short and thin: this is why the upstream links matter.**

- **What the trace is.** Before a federal solicitation the contracting office may post a "Sources Sought" (market research), a "Presolicitation" (the legal synopsis, normally 15 days before) or a "Special Notice" under the same solicitation number.
- **Source.** SAM.gov Contract Opportunities public extracts (no key): all 1,246,487 notices from 1 Oct 2023 to 27 Nov 2026. Notice URL `https://sam.gov/opp/<NoticeId>/view`. Date = PostedDate of the notice.
- **Join.** Exact solicitation number (punctuation removed). Tender = first "Solicitation" or "Combined Synopsis/Solicitation" with that number; signal = first earlier notice of the three kinds with the same number.

**Numbers (measured 28 Nov 2026, script `chain/l1_chain.py`).**
- **Coverage (misses).** Of 310,045 solicitations first published from 1 Oct 2024 (so each has at least 12 months of look-back), **25,913 (8.4%) had an earlier notice under the same number**; 8,479 (2.7%) had it 30 or more days before. Median lead 19 days (quartiles 13 to 41). Medical and lab (product codes 65, 66; industry codes 3391, 3345): 2,630 of 24,012 (11.0%), median 18 days, 796 at 30+ days.
- By tender kind: full "Solicitation" 22,428 of 76,520 (29%) had a pre-notice; "Combined Synopsis/Solicitation" (the quick form used for most commercial buys) 3,485 of 233,525 (1.5%).
- **Hit rate (forward), notices posted Oct 2023 to Sep 2025.** Sources Sought: 50,843 signals, 7,470 (15%) followed by a solicitation with the same number, median 39 days later (quartiles 20 to 88). Presolicitation: 49,173 signals, 25,016 (51%), median 16 days. Special Notice: 29,257 signals, 956 (3%).
- Medical and lab: Sources Sought 950 of 6,121 (16%), median 28 days; Presolicitation 1,538 of 4,374 (35%), median 14 days.
- **When the number changes (rule join, script `chain/l1_title_match.py`).** Sources-sought notices posted Oct 2024 to Sep 2025 with a usable title: 23,167. Followed under the same number: 3,307 (14%). Followed by a solicitation with a new number from the same contracting office, under the same product code, sharing at least 75% of the title words, within a year: another 5,239 (23%), median lead 51 days (quartiles 24 to 116), 3,520 of them at 30+ days. **Placebo**, the same match in the year *before* the notice: 1,319 (5.7%). Medical and lab: 253 of 2,156 (12%) by number plus 690 (32%) by rule, placebo 106 (4.9%), median lead 36 days. So a sources-sought notice is followed by a tender in more than a third of cases, not 15%.
- **Limits.** The exact join counts a notice that got a new number as a miss; the rule join above measures how many those are, so a sources-sought notice that got a new number at solicitation is counted as a miss: the hit rates are floors. (Earlier lane, DHS: the forecast number is quoted mostly at this stage too.)
- **What to tune.** Fewer misses: add the rule join (14% to 37% at a placebo rate of 6%). Fewer false alarms: keep presolicitations only (51% vs 15%).
- **Carries over.** Same legal object as the EU prior information notice (545 of 8,615 tenders in Viran's dataset had one, 6.3%) and Japan's request for materials. The US figure is the same size: about one tender in twelve announces itself.

## Files

- Pairs: `w3-us-patient-zero-pairs.csv` (4,233 rows; case IDs start with PZ; `chain/pairs_summary.json` gives count, verified count and median lead for each signal family).
- Per part, under `/bulk2/runs/prompthack-viran/work/w3-us-patient-zero/`: `grants/`, `health/`, `vcon/`, `plans/`, `fcast/`, `dhs/`, `ugifts/`, `council/`, `xcouncil/`, `bonds/`, `kstate/`, `erate/`, `chain/`, `usasp/`, `openpred/`. Each has RESULT.md with the rerun steps, `pairs.csv` and `negative.csv` (cases where the tender came first).
- Pictures: `img/us-chain.png`, `img/option-periods.png`.
