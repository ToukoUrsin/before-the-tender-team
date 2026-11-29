# Follow the money and the designers (lane w3-construction-money)

Status: FINAL, written 20:52 UTC 28 Nov 2026

**The idea in one paragraph.** A public building leaves a paper trail long before its works tender: someone agrees to pay (a bank appraisal, a ministry permit, a budget line, a grant list) and someone is hired to draw it (a design contest, an architect, engineers, a specialist planner). Each step is public, dated, and names the building. We measured how many months each step comes before the works call and before each kind of fit-out call, and how often the chain really completes. A furniture, AV, lab or medical supplier reads the clock backwards: "the loan for this hospital entered the state budget this autumn, so its first equipment call comes in about three years".

**What we found, in six lines.**
1. Money is late for the builder and early for the equipment. Banks and budgets usually speak after the works call, but 7 to 36 months before the first equipment call.
2. The best single trace: Norway's hospital loan in the state budget, 36 months before the first equipment call, right for 10 of 10 hospitals.
3. The best-tested trace: Poland's health-ministry grant ranking list, 8 months before the equipment call; 71 of 110 funded hospitals tendered, none before the list, against 5 of 32 hospitals on the same list without money.
4. The trace almost nobody watches: a German owner tendering a specialist planner (medical technology 37 months, laboratory 42, kitchen 34 before the first equipment call); the award notice names the firm that will write the specification.
5. The widest net: any design-stage notice on Hilma, 14 months before the works call, right for about half.
6. For lab instruments: the research-infrastructure grant list, 5 to 7 months before the tender in Finland, Sweden and Denmark, right for 53 of 144.

**Proof.** 1,845 verified pairs (signal public first, tender published later, same building or instrument, both ends linked) in `/home/ubuntu/work/prompthack-viran/hackathon/signals/proof/w3-construction-money-pairs.csv`, same columns as the main proof table. Seven building life stories with every dated step linked. Pictures under `/bulk2/runs/prompthack-viran/work/w3-construction-money/img/` and in each sub-study folder. Three more rows are in the file marked not verified. The pairs span 23 countries and 53 signal families; 893 are medical equipment or lab instruments.

## The ideas, ranked

Ranked by (how early) x (how sure) x (how few others can see it). The rank is our judgement; every number in the table is a count from this lane's own pairs. "Sure" is always "how many of the signals we found were followed by the tender", never a guess.

| # | Idea | How early | How often right | False alarms | Who else sees it | What a supplier does | Verdict |
|---|---|---|---|---|---|---|---|
| 1 | Norway: hospital loan in the state budget → first equipment call | 36 months (median 1,090 days; middle half 979 to 1,479) | 10 of 10 hospitals | none for equipment. For the works call the same loan is right 11 of 17 times; 6 times works had already started | Everyone can read the budget; nobody we found joins it to equipment calls. The loan list is one table a year | Put each new loan on a three-year calendar. Year 1: meet the project organisation's equipment team. Year 2: get into the market dialogue. Nine loans on the watchlist below have no equipment call yet | **WORKS. Best in the lane** |
| 2 | Poland: Health Ministry grant ranking list (Medical Fund) → equipment and works calls for the funded department | 8 months to the first equipment call (median 241 days; middle half 169 to 391); 9 months to the works notice | 71 of 110 funded hospitals, 0 before the list; same list but not funded 5 of 32. Works notices: 6 in the year before, 52 in the year after (not funded 3 and 3) | 39 of the 110 funded hospitals seen on TED had no call naming the department there (counting the national bulletin too: 85 of 152 funded had one); 2 of 27 strategic projects tendered before the list | Free PDF on gov.pl, Polish only, hospital names as text; in no tender feed | The list is a to-buy list with amounts: on list day, sort it by department and call every funded hospital; 47 strategic projects are open now | **WORKS, with a control group** |
| 3 | Germany: the owner tenders a specialist planner (medical technology, lab, kitchen, stage) → first fit-out or equipment call | hospital equipment 37 months (median 1,125 days); lab 42 months; kitchen 34; stage 17 | hospitals 11 of 46 planner calls (24%); labs 20 of 63 (32%); stage 9 of 17 (53%); kitchens 10 of 57 (18%). All floors: fit-out under the EU threshold is not on TED | 6 of 18 hospital chains and 7 lab chains were the wrong building and were thrown out by the name check; 1 kitchen case in the wrong order | Very few: it is a services notice, outside the medical CPV codes a supplier watches | The award notice names the planning firm that writes the specification: public a median 144 days after the call and before the first fit-out call in 51 of 51 buildings. Meet that firm in the first year. 54 open cases listed | **WORKS. The trace nobody watches, and it names who writes the spec** |
| 4 | Bavaria: yearly hospital building list names the project as a commitment for a later year → works call, then medical equipment | 28 months to the works call (median 849 days; middle half 394 to 1,178); 68 months to medical equipment; works call to equipment 23.5 months | Order right 21 of 21 (works) and 5 of 5 (equipment); a works call found for 21 of 51 so far, 13 of 23 listed 2018 to 2021 | Not a signal for designers or the medical-technology planner: 44 of 53 of those calls came before the list. In Baden-Württemberg and Lower Saxony the works call is a coin flip (16 of 32) | Free gazette PDF, German only; anyone, but nobody joins it to TED | Builder: two years of warning with the budget. Equipment supplier: start the clock again at the works call, 2 years to the equipment call (9 of 9) | **WORKS** |
| 5 | Norway: start grant for a state building (universities, labs, museums) → first equipment call | 24 months (median 742 days) | 5 of 5 buildings | none seen; small sample | Few | Same calendar as the hospital loan, one year shorter | **WORKS, small sample** |
| 6 | Lender names the building (EIB project sheet, NIB loan release) → first equipment or fit-out call | 13 months after an EIB sheet (median 384 days; middle half 145 to 539); 7 months after a NIB release (208 days; 124 to 429) | EIB 10 of 18 (hospitals 7 of 8, schools and universities 3 of 10); NIB 9 of 13 (hospitals 9 of 11) | Order check: 76 equipment calls after an EIB sheet and 11 before; NIB 98 after, 9 before. As a WORKS signal it fails: the bank came first for 5 of 29 buildings | Anyone can read eib.org and nib.int, but they are in no tender feed | The sheet gives the budget and the promoter. For a hospital, start the equipment conversation the week the sheet appears; 11 open cases are listed below | **WORKS for equipment, dead for works** |
| 7 | Research-infrastructure grant list (Finland, Norway, Sweden, Denmark) → the lab instrument tender | 6.4 months in Finland, 7.0 in Sweden, 4.7 in Denmark, 18.7 in Norway (medians to the first tender) | 53 of 144 funded infrastructures reached a named tender (Finland 13 of 29, Norway 14 of 38, Sweden 7 of 24, Denmark 19 of 53) | 1 of 144 tendered before the news; the rest buy under the threshold or have no instrument to buy. In Denmark 18 of 25 tender ends are direct awards | Anyone the next day, but nobody joins grants to tenders. The vendor who quoted for the application knows earlier | On decision day read the grant text for the instrument and call the lab within four months; 33 live predictions listed | **WORKS** |
| 8 | Finland: Government raises a wellbeing county's borrowing limit for a named building → works call | 8 months (median 253 days; middle half 148 to 381) | 23 of 44 buildings | 3 wrong order; the rest had no named works call yet or a framework | Few: the building names sit in a PDF annex of a Government decision | Read each new decision the day it is published; the 2026 watchlist is below | **WORKS. The best Finnish money signal now that ministry permits have ended** |
| 9 | Finland: architect or engineering designers tendered on Hilma → works call | 13 to 14 months (median 430 days after the architect, 382 after the engineers) | 85 of 220 fresh signals (39%); schools 61 of 133 (46%). Read by hand the true rate is about 51 to 56% | About half: project shelved, built under a framework or alliance, or the name changed | Anyone on Hilma, but suppliers watch supply notices, not design services | Fit-out suppliers add 12 to 24 more months for their own call; start with the designer, who writes the room schedule | **WORKS at volume; the widest net** |
| 10 | The designers' clock abroad: design-stage notice on TED → works call, 18 countries | 18 months (median 546 days; middle half 395 to 697); Sweden, Norway, Denmark 16 months | 113 of 1,144 buildings on TED (10%); Sweden + Norway + Denmark 31 of 133, Netherlands 21 of 70; the Finnish window caught 67 of 113 | Nine in ten signals show no works call on TED (works under the EU threshold go to national portals). Join by rule is the same building in 174 of 227 pairs read; name-only matching 23 of 105 | Anyone reading TED, but TED does not link a design contract to the later works contract | Open an account on the building the day the designer notice appears; expect the works call 13 to 23 months later and watch the national portal too. 925 open signals | **WORKS as a clock, weak coverage** |
| 11 | Finland: design contest → works call | 16.5 months (median 502 days; middle half 416 to 677) | 14 of 21 contests | 7 of 21: no works call yet, or built by another route | Architects see it; suppliers do not | The contest brief already lists rooms and floor area: size the opportunity then | **WORKS** |
| 12 | Denmark, Norway, Sweden: design contest on TED → works call | 22.5 months (median 687 days, range 112 to 1,073) | 10 matched buildings; no rate (matched by hand, the automatic join failed) | not measured | Architects | As above | **WORKED CASES ONLY** |
| 13 | Finland: life-cycle or PPP adviser tendered → works call | 6 months (median 196 days) | 9 of 13 buildings | 4 of 13 | Few | The works call will be one big design-build-maintain contract: fit-out is bought by the winning consortium, so sell to the bidders | **WORKS, short lead** |
| 14 | Contractor's stock-exchange release → fit-out and equipment calls | 17.5 months in Finland (median 534 days; middle half 338 to 872); 9 months for Nordic hospitals (271 days) | Finnish hospitals 10 of 12; all Finnish buildings 26 of 57; Nordic hospitals 10 of 13 | Half of non-hospital buildings never show a named fit-out call | Investors read it; suppliers rarely | The release gives the handover date. Count back: furniture is tendered about 20 months before handover, medical equipment about 13 | **WORKS for hospitals** |
| 15 | "Ready in" date written in the works notice → fit-out calls | Furniture call comes 618 days before that date, medical equipment 393 days before (medians) | 100 of 122 fit-out notices came before the stated date | 22 of 122 came after it | Anyone reading the works notice | Turns every works notice into a fit-out calendar | **WORKS** |
| 16 | Finland: hospital works call → first equipment call | 14 months (median 437 days) | 8 of 11 hospital projects | 3 of 11: equipment bought through county-wide frameworks | Contractors see it; equipment suppliers often do not | Ask the county which rooms are bought per project and which from frameworks | **WORKS** |
| 17 | Foundation-stone news → fit-out calls | 11 months (median 338 days) | 10 of 12 buildings | 2 of 12 | Local press readers | A late reminder, not a first signal | **WORKS, late** |
| 18 | Sweden: regional property board's decisions → works call | 11.5 months after the final decision (350 days); 40 months after the first study decision (1,222 days, 12 matched) | final decision: 11 of 13 where a call was found; 20 of 35 decisions had no call | Most work is called off frameworks | Local | Use for the largest buildings only | **WEAK** |
| 19 | Denmark: quality-fund hospital commitment → equipment calls | about 10 years (3,562 days) | matched cases only | not measured | Everyone | Too early to act on; a list, not a signal | **TOO EARLY** |
| 20 | Finland: ministry hospital investment permit (2021 to 2022) → works and equipment | 6.5 months to works (199 days); 26 months to equipment (785 days, 8 cases) | 15 of 18 to works | 3 of 18 | Few | Historic: permits ended when the counties took over in 2023; replaced by the borrowing-limit decision above | **WORKED, now historic** |
| 21 | Finland: specialist fit-out designer tendered (interior, kitchen, AV) → fit-out call | 6, 13 and 22 months in the three cases that worked | 3 of 13 building-specific calls 2019 to 2024 (interior 2 of 2, kitchen 1 of 4, AV 0 of 7) | Kitchen and AV equipment are bought inside the works contracts, not by the owner | Few | An AV or kitchen designer call means "sell to the electrical or main contractor", not "wait for a tender" | **WEAK as a tender signal, useful as a route-to-market signal** |
| 22 | Finland: state lease decision → works or fit-out | 3 months to works; 25 months to fit-out (5 cases) | 11 of 50 to works, 23 in the wrong order | Most | Few | None | **WEAK** |

## The money-and-design clock

![the money-and-design clock](/bulk2/runs/prompthack-viran/work/w3-construction-money/img/clock_money.png)

Picture: `/bulk2/runs/prompthack-viran/work/w3-construction-money/img/clock_money.png`. Every row is measured; "of" counts are how many signals were followed by the tender. Months are medians (days divided by 30.44). Where a row has fewer than 5 cases it says so.

### Hospitals and health buildings

| public trace | country | months to the works call | months to the first equipment call | how often the tender followed |
|---|---|---|---|---|
| Hospital property board, first study decision | Sweden (Stockholm) | 40 (12 matched cases) | none found: Swedish equipment calls do not name the building (0 of 449) | no rate (cases found from the tender side) |
| Medical-technology planner tendered | Germany | not measured | **37** (n=12) | 11 of 46 planner calls, a floor |
| First loan in the state budget | Norway | 13 (11 cases) | **36** (n=10) | works 11 of 17 (6 wrong order); equipment **10 of 10** |
| Designer or project manager tendered | Finland | 11 (n=6, read by hand) | | 6 of 11 big hospital projects had the call on Hilma |
| Hospital property board, final decision | Sweden (Stockholm) | 11 (n=11) | none found | 11 of 13 found; 20 of 35 decisions with no named call |
| Government raises the county's borrowing limit | Finland | **8** (n=23) | 15 (n=3) | **23 of 44** buildings; 3 wrong order |
| Ministry exemption permit (2021 to Feb 2022, law ended) | Finland | 7 (n=15) | 26 (n=8) | 15 of 18 |
| Lender names the building: EIB project sheet | Finland, Sweden, Ireland | works came first (sheet first in 0 of 8 hospitals) | **13** (n=7) | equipment **7 of 8** hospitals; 71 equipment calls after the sheet, 10 before |
| Lender names the building: NIB loan release | Finland, Estonia | works came first (0 of 9) | 7 (n=9) | equipment **9 of 11** hospitals; 98 calls after, 9 before |
| Grant ranking list (Medical Fund, emergency departments 2023) | Poland | 9 (works notice, national bulletin; 81 of 152) | **8** (n=71) | equipment **71 of 110 funded** against 5 of 32 not funded; 0 before the list |
| Yearly hospital building list (commitment for a later year) | Germany (Bavaria) | **28** (n=21) | 68 (n=5); from the works call 23.5 (n=9) | works order right 21 of 21, found 21 of 51; equipment 5 of 5 |
| Yearly capital plan row | Ireland | 19 when the plan is first (n=37) | none: equipment calls do not name the project | plan first 37 of 55; 18 already out |
| Design-stage notice naming a hospital, on TED | 18 countries outside Finland | 15 (n=15) | 4 cases: 20, 21, 40 and 42 months | 15 of 93 (16%) |
| The works call itself | Finland | 0 | 14 to built-in equipment (n=8); 39 to loose furniture (n=3) | 8 of 11 projects |
| Contractor's stock-exchange release | Finland; Sweden, Norway, Denmark | comes after the works call | 18 in Finland; 9 in the other Nordics | Finland **10 of 12** hospitals; Nordic 10 of 13 |
| Foundation-stone news | Finland | after | 11 (all building types, n=12) | 10 of 12 |

Earliest reliable trace for a hospital: **in Norway the loan line in the state budget (3 years before the first equipment call, never wrong in 10)**; in Germany the planner call (3 years, but only seen for a quarter) and in Bavaria the yearly building list (28 months before the works call, order never wrong in 21); in Poland the ministry's grant ranking list (8 months before the equipment call, 71 of 110 funded hospitals against 5 of 32 unfunded); in Finland the borrowing-limit report for the works call (8 months, right about half the time) and the contractor's release for the equipment (18 months, 10 of 12).

### Schools and kindergartens (Finland)

| public trace | months to the works call | how often the works call followed | then, months from the works call to fit-out |
|---|---|---|---|
| Needs study or project plan tendered | 25 (n=9) | 8 of 23 fresh signals (all building types) | |
| Design contest | 16.5 (n=14) | **14 of 21 (67%)** | |
| Architect or main designer tendered | 16 (n=36) | 35 of 72 (49%, all building types) | |
| Engineering designers tendered | 14.5 (n=47) | 43 of 101 (43%, all building types) | |
| Owner's project manager tendered | 9 (n=14) | 14 of 41 (34%, all building types) | |
| Adviser for a life-cycle contract tendered | 6.4 (n=9) | 9 of 13 | |
| Abroad, on TED (18 countries): design-stage notice naming a school | 18 (n=29) | 29 of 353 (8%; works under the EU threshold are not on TED) | |
| Abroad, on TED: design-stage notice naming a kindergarten | 20 (n=22) | 22 of 124 (18%) | |
| Any design-stage notice naming a school | 14 (median 424 days) | **61 of 133 (46%)** | furniture 12 (n=12), cleaning 13 (n=5), AV and IT 22 (n=5), sports equipment 49 (n=2) |

From a school's first design notice to its first fit-out call: 21 months (median 631 days), seen for 21 of 133 schools (16%); the whole chain design, works, fit-out completes on Hilma for 13. Most school furniture is bought through framework contracts and never names the school: that is why the fit-out share is low, and it is a limit of tender data, not of the clock. Earliest reliable trace for a school: **the architect or design-team tender** (about 14 to 16 months, right for about half; with the wider name rule and an eye-check, 51 to 56%).

### Universities, colleges and lab buildings

| public trace | country | months to the works call | months to equipment or fit-out | how often |
|---|---|---|---|---|
| Design team tendered | Finland | 9.5 (n=5) | | 10 of 22 fresh signals had a works call (45%), median 11.4 months |
| Engineering designers tendered | Finland | 8 (n=5) | | |
| Design-stage notice naming a university or college, on TED | 18 countries outside Finland | 15 (n=11) | | 11 of 110 (10%) |
| Start grant for a state building in the budget | Norway | 4 (n=3) | **24** to the first user-equipment call (n=5) | works 3 of 4; equipment **5 of 5** |
| The works call itself | Finland | 0 | furniture 34 (n=3), AV and IT 35 (n=3), medical and teaching devices 24.5 (n=2) | 5 of 22 had a named fit-out call |
| EIB project sheet names the campus or school | Finland, Sweden, Baltics | sheet first in 2 of 10 (12 and 15 months) | 7 (n=3: 4, 7 and 18) | equipment 3 of 10 |
| Lab planner tendered | Germany | not measured | **42** to the first lab fit-out call (n=22; middle half 36 to 56) | 20 of 63 planner calls, a floor |
| Research-infrastructure grant list published | Finland, Sweden, Denmark, Norway | not a building signal | to the first instrument call: Finland **6.4**, Sweden 7.0, Denmark 4.7, Norway 18.7 | **53 of 144** funded infrastructures; Finland 10 of 19 for the 2022 call |
| Investment news of the state university landlord | Sweden | minus 5: the contractor call comes first | | dead: 2 of 9 |

Earliest reliable trace for a state university or lab building: **Norway's start grant** (2 years before the first equipment call, 5 of 5, and the project number in the tender title makes the join exact). In Finland universities build through their own property companies, with no public money decision per building; the design-team tender is the first trace.

## The designers' clock, measured on all of Hilma

![The designers' clock](/bulk2/runs/prompthack-viran/work/w3-construction-money/img/clock_design.png)

Picture: `/bulk2/runs/prompthack-viran/work/w3-construction-money/img/clock_design.png`

What we did. Hilma (the Finnish notice portal) holds 164,075 notices from 2018 to 27 Nov 2026. We took every notice that buys design-stage services for a building (4,395 notices: needs studies, architects, engineering designers, owner's project managers, BIM and cost consultants, alliance partners, design contests). 876 of them name a building; they describe 384 buildings. For each building we looked for a later works call and later fit-out calls from the same buyer with the same building name in the title.

**Forward test (signal first, then look what happened).** Design-stage notices published by the end of 2023, so each has had at least 35 months to play out:

| What we saw first | Buildings | Already had a works call (wrong order, dropped) | Fresh | Works call followed | Share | Median days to works call | Middle half |
|---|---|---|---|---|---|---|---|
| Any design-stage notice | 279 | 59 | 220 | 85 | 39% | 424 | 269 to 673 |
| Architect or main designer tendered | | | 72 | 35 | 49% | 425 | 264 to 635 |
| Design team tendered (type not stated) | | | 53 | 26 | 49% | 358 | |
| Engineering designers tendered | | | 101 | 43 | 43% | 378 | |
| Needs study or project plan tendered | | | 23 | 8 | 35% | 673 | |
| Owner's project manager or supervisor tendered | | | 41 | 14 | 34% | 319 | |
| BIM, cost or safety consultant tendered | | | 7 | 4 | | | |

By building type (first design-stage notice, fresh buildings only):

| Building type | Fresh buildings | Works call followed | Median days | Fit-out call followed | Median days signal to fit-out | Whole chain (design, works, fit-out) |
|---|---|---|---|---|---|---|
| Schools and kindergartens | 133 | 61 (46%) | 424 (middle half 269 to 679) | 21 (16%) | 631 | 13 |
| Universities, colleges and labs | 22 | 10 (45%) | 348 | 5 (23%) | 861 | |
| Other public buildings | 41 | 12 (29%) | 434 | | | |
| Hospitals and health centres | 16 | 2 | | | | |
| Care homes | 8 | 0 | | | | |
| All | 220 | 85 (39%) | 424 | 31 (14%) | 822 | 21 |

Read it like this: when a Finnish municipality tenders the architect for a named school, a works call for that school follows in about one case in two, a median 14 months later, and a furniture call a median 12 months after the works call. The architect notice is the earliest reliable procurement trace for schools; the needs study is earlier (22 to 25 months before works) but only one in three becomes a works call under the strict rule.

**The 39% is a floor, not the true rate.** The strict rule needs the same name in both titles. Loosening it (name stem in the works title, same buyer or same municipality) gives 109 of 179 fresh buildings = 61%. We read 39 of the extra matches by hand: 22 clearly the same building, 9 clearly not, 8 unclear. Taking the wrong ones out leaves 92 to 100 of 179, so the true follow-through is about 51% to 56%. This is the knob to tune: strict name match gives few false pairs and misses real ones; the loose rule finds more and about one in four of the extra ones is wrong.

**Hospitals do not work with the name rule.** Hospital projects carry brand names (Nova, Assi, Bridge hospital, Future hospital) and the equipment calls rarely repeat the design notice's wording. They are handled one by one below.

**The other direction (coverage).** Of the sister lane's new-build projects with a works call since 2020, 46 of 274 had a design-stage notice on Hilma that our rule finds (17%); renovations 27 of 384. Most small buildings buy design under the national threshold or through framework designers, so the design notice sees about one building in six. When it is there it is early; it is not a complete radar.

**Pairs.** 277 pairs from this test are in the CSV (208 design notice to works call, 69 design notice to fit-out call: furniture 24, IT and AV 12, sports and play 7, cleaning 6, kitchen 6, medical 5, security 3, lab 2, signage 2, textiles and art 2). Both ends of all 277 were re-read live from Hilma's public API on 28 Nov 2026: the building name and the date were found on every one.

A bug worth knowing for the sister lane: the chain lane's matcher (fi_chain.py) looks names up by 6-letter prefix but stores 5-letter stems, so names like "Tuiran" never match. Fixing it here raised strict hits from 74 to 85. Its counts are therefore slightly low, not wrong.

## The designers' clock by country: does the Finnish clock hold abroad?

Sub-study folder: `/bulk2/runs/prompthack-viran/work/w3-construction-money/eudesign/` (RESULT.md, 222 hand-confirmed pairs in 17 countries, 925 open signals). The Finnish result (a design-stage notice comes a median 424 days before the works call, 39% of the time on Hilma) was re-measured on TED for 18 other countries. Rule: a design-services call, prior notice or design contest whose title names a public building; then a works call by the same buyer whose title carries that building's name and its building-type word. Every pair was read by eye.

![the designers' clock by country](/bulk2/runs/prompthack-viran/work/w3-construction-money/eudesign/img/clock_by_country.png)

| What was measured | How early (median; middle half) | How often right | Verdict |
|---|---|---|---|
| Design-stage notice → works call, 18 countries outside Finland (first notice 2023 to 2024) | **18 months** (546 days; 395 to 697; shortest 112, longest 1,182) | **113 of 1,144** buildings (10%) on TED; within 24 months 85 of 1,095 | **WORKS as a clock, WEAK as coverage** |
| Same, Sweden + Norway + Denmark | 16 months (493 days; 373 to 631) | 31 of 133 (23%) | **WORKS** |
| Same, the Netherlands | 19 months (581 days; 468 to 796) | 21 of 70 (30%) | **WORKS** |
| Finland measured the same way on TED alone | 14 months (426 days; 304 to 731) | 19 of 63 (30%) against 39% on Hilma | check: TED alone finds about three quarters of what the national portal finds |
| The Finnish window (269 to 673 days) used unchanged abroad | | 67 of 113 works calls fall inside it; 10 earlier, 36 later | **WORKS**; keep the window open to about 700 days |
| First notice hires a project manager or client adviser | 11 months (332.5 days; 274 to 430) | 8 of 36 (22%) | WORKS, 8 cases |
| First notice is a design contest | 22 months (656.5 days; 482 to 759) | 8 of 146 (5%) | WEAK outside Finland |
| Hospitals only | 15 months (464 days; 300 to 670) | 15 of 93 (16%) | WORKS |
| Schools only | 18 months (546 days; 416 to 674) | 29 of 353 (8%) | WEAK coverage |
| Kindergartens only | 20 months (603 days; 486 to 679) | 22 of 124 (18%) | WORKS |
| University or college | 15 months (447 days; 400 to 692) | 11 of 110 (10%) | WEAK coverage |
| Fit-out call found by the same name rule | | 9 of 82 rule pairs are the same building | **DEAD as an automatic rule** |
| Fit-out, searched and read by hand | 23 months (704 days; 640 to 1,177) | 25 pairs on 12 buildings: a list of cases, not a rate | cases only |
| Supervision-of-works notice as the signal | 58 days (16.5 to 191.5) | 27 of 127 | **DEAD**: comes with the works call, not before |

What this means. The timing is the same everywhere we looked: about a year and a half from the first designer notice to the works call, close to the Finnish figure, and the Finnish window caught 59% of foreign works calls without any tuning. What changes is how much of it one can see. TED carries only works above the EU threshold, so outside the Nordics and the Netherlands nine in ten design signals never show a works call there. The clock travels; the coverage needs the national portal of each country. Low counts are not dead projects: 1,031 of 1,144 have no works call on TED yet, and the window for 2024 signals is still open.

False alarms. Reading every pair: the strict rule's pairs are the same building in 174 of 227 (77%; 84% without Latvia, where village names repeat). Matching on name alone is right in 23 of 105. Wrong order (works before the designer notice): 25 of 1,169 buildings, 8 of them Norwegian state projects that run design and early works side by side.

![six buildings](/bulk2/runs/prompthack-viran/work/w3-construction-money/eudesign/img/worked_cases.png)

Worked cases (each is one case; what the Finnish clock would have said on the day of the notice, then what happened).

1. **Gdynia Oncology Centre (Poland).** What we saw: design documentation tendered 18 Jun 2024, [358909-2024](https://ted.europa.eu/en/notice/-/detail/358909-2024). Predicted: works call 269 to 673 days later. What happened: works call [448693-2025](https://ted.europa.eu/en/notice/-/detail/448693-2025) after 387 days; five medical-equipment calls from 20 Mar 2026, after 640 days ([193233-2026](https://ted.europa.eu/en/notice/-/detail/193233-2026), [193351-2026](https://ted.europa.eu/en/notice/-/detail/193351-2026), [203921-2026](https://ted.europa.eu/en/notice/-/detail/203921-2026), [204286-2026](https://ted.europa.eu/en/notice/-/detail/204286-2026), [213550-2026](https://ted.europa.eu/en/notice/-/detail/213550-2026)).
2. **Campus Quantum Cube, University of Vienna (Austria).** General planner tendered 6 Aug 2024, [472744-2024](https://ted.europa.eu/en/notice/-/detail/472744-2024). Works lots from 27 Mar 2026, after 598 days ([214052-2026](https://ted.europa.eu/en/notice/-/detail/214052-2026), [216041-2026](https://ted.europa.eu/en/notice/-/detail/216041-2026), [214871-2026](https://ted.europa.eu/en/notice/-/detail/214871-2026)). Inside the window.
3. **Narva hospital, new ward block (Estonia).** Design tendered 23 May 2024, [305194-2024](https://ted.europa.eu/en/notice/-/detail/305194-2024). Works call [254482-2026](https://ted.europa.eu/en/notice/-/detail/254482-2026) after 692 days: 19 days after the window closed.
4. **New hospital in Kiruna (Sweden).** Programme design tendered 29 May 2024, [315522-2024](https://ted.europa.eu/en/notice/-/detail/315522-2024). Works call [778354-2025](https://ted.europa.eu/en/notice/-/detail/778354-2025) (stated value SEK 3.5 billion) after 544 days. Inside the window.
5. **Patient and maternity hotel, Hospitalsbyen, Aalborg (Denmark).** Client adviser tendered 3 Jun 2024, [325020-2024](https://ted.europa.eu/en/notice/-/detail/325020-2024). Turnkey works call [590710-2025](https://ted.europa.eu/en/notice/-/detail/590710-2025) after 464 days.
6. **New secondary school at Krøderen (Norway).** Engineering design group tendered 18 Oct 2024, [632127-2024](https://ted.europa.eu/en/notice/-/detail/632127-2024). Turnkey works call [817319-2025](https://ted.europa.eu/en/notice/-/detail/817319-2025) after 417 days.
7. **Hospital at Barska street, Warsaw (Poland).** Client's project manager tendered 22 Feb 2023, [110570-2023](https://ted.europa.eu/en/notice/-/detail/110570-2023). Works calls after 314 and 671 days ([2049-2024](https://ted.europa.eu/en/notice/-/detail/2049-2024), [792347-2024](https://ted.europa.eu/en/notice/-/detail/792347-2024)); first-equipment call [592565-2026](https://ted.europa.eu/en/notice/-/detail/592565-2026) after 1,282 days.
8. **Dental health centre, Linz (Austria).** Project management tendered 26 Jul 2023, [452531-2023](https://ted.europa.eu/en/notice/-/detail/452531-2023). X-ray equipment [206085-2025](https://ted.europa.eu/en/notice/-/detail/206085-2025) and instrument reprocessing [205497-2025](https://ted.europa.eu/en/notice/-/detail/205497-2025) after 614 days; furniture [387351-2025](https://ted.europa.eu/en/notice/-/detail/387351-2025), [341752-2026](https://ted.europa.eu/en/notice/-/detail/341752-2026). No works call on TED.
9. **NTNU campus co-location, Trondheim (Norway).** Consultancy tendered 30 Jun 2023, [390758-2023](https://ted.europa.eu/en/notice/-/detail/390758-2023). Works contracts after 125, 145 and 637 days; scanning electron microscope call [761694-2026](https://ted.europa.eu/en/notice/-/detail/761694-2026) after 1,222 days.

Open predictions: 925 buildings outside Finland have a first design-stage notice from 2025 onward and no works call yet (expected window: notice date plus 395 to 697 days). The ten largest per country are listed in `/bulk2/runs/prompthack-viran/work/w3-construction-money/eudesign/RESULT.md`. That list comes from the rule and was not read by eye, and on the 2023 to 2024 cohort only one in ten such signals surfaced on TED.

How the ends were checked: ted.europa.eu refused the notice XML downloads on 28 Nov 2026 (rate limit), so both ends of every pair were checked live through the official TED search API instead: tender date seen for 222 of 222, tender date and building name for 219 of 222. Those 219 are marked verified in the pairs file; the other 3 (two Irish, one Latvian notice in the 2023 format, where the API returns no title) are in the file marked not verified. Not covered: Germany, France, Italy, Spain. More pictures: `/bulk2/runs/prompthack-viran/work/w3-construction-money/eudesign/img/clock_by_building_type.png`, `/bulk2/runs/prompthack-viran/work/w3-construction-money/eudesign/img/lead_distribution.png`.

## Design contests in Finland: read by hand, 21 building contests 2019 to 2023

A design contest is the first procurement notice a building ever gets. Hilma has no separate notice type for it, so we took every notice 2019 to 2023 whose title says architecture or design contest for a named building (21 buildings), and read each building's later notices by hand.

**Result: 14 of 21 had a works call for the same building by 27 Nov 2026 (67%). Median 502 days (16.5 months) from contest notice to works call; range 91 to 1,088 days.** Seven have not had a works call yet (Kumpulanmäki 2019, Vuosaari senior centre 2020, Lintulammenpuisto kindergarten 2021, Oulu museum and science centre 2022, Espoolaistentalo 2022 where the design team was tendered in March 2024, Kotka town hall 2.0 2023, Turku Museum of History and the Future 2023). That is the false-alarm rate a supplier should expect: one contest in three is still not a building site three to seven years later.

| Building | Contest notice | Works call | Days | First fit-out call naming the building |
|---|---|---|---|---|
| Kruunuvuorenranta service block, Helsinki | [2020-04-30](https://www.hankintailmoitukset.fi/fi/public/procurement/35270/notice/45292/overview) | [2023-04-23](https://www.hankintailmoitukset.fi/fi/public/procurement/86768/notice/126542/overview) | 1088 | none yet |
| Karstula fire station | [2020-11-27](https://www.hankintailmoitukset.fi/fi/public/procurement/44350/notice/59334/overview) | [2022-04-11](https://www.hankintailmoitukset.fi/fi/public/procurement/68372/notice/98379/overview) | 500 | [2022-10-18](https://www.hankintailmoitukset.fi/fi/public/procurement/76881/notice/110898/overview) fit-out: other supply or service (690 days after the contest) |
| Kaijonharju kindergarten, Oulu | [2021-04-14](https://www.hankintailmoitukset.fi/fi/public/procurement/51373/notice/70261/overview) | [2022-07-14](https://www.hankintailmoitukset.fi/fi/public/procurement/73563/notice/105407/overview) | 456 | [2023-08-27](https://www.hankintailmoitukset.fi/fi/public/procurement/91987/notice/135212/overview) fit-out: cleaning (865 days after the contest) |
| Turku ferry terminal | [2021-11-12](https://www.hankintailmoitukset.fi/fi/public/procurement/59185/notice/83501/overview) | [2022-02-11](https://www.hankintailmoitukset.fi/fi/public/procurement/64844/notice/92212/overview) | 91 | none yet |
| Tuira multi-purpose school, Oulu | [2021-11-18](https://www.hankintailmoitukset.fi/fi/public/procurement/60354/notice/85284/overview) | [2023-02-24](https://www.hankintailmoitukset.fi/fi/public/procurement/83182/notice/120949/overview) | 463 | [2024-11-06](https://www.hankintailmoitukset.fi/fi/public/procurement/103523/notice/150738/overview) fit-out: other supply or service (1084 days after the contest) |
| Karhula school centre, Kotka | [2022-02-25](https://www.hankintailmoitukset.fi/fi/public/procurement/64413/notice/91623/overview) | [2025-01-22](https://www.hankintailmoitukset.fi/fi/public/procedure/13386/enotice/19438/) | 1062 | [2026-02-06](https://www.hankintailmoitukset.fi/fi/public/procedure/26786/enotice/40170/) fit-out: furniture (1442 days after the contest) |
| Alakylä school, Oulu | [2022-03-23](https://www.hankintailmoitukset.fi/fi/public/procurement/67608/notice/96424/overview) | [2023-09-13](https://www.hankintailmoitukset.fi/fi/public/procurement/92750/notice/136479/overview) | 539 | none yet |
| Aleksinkulma, Oulu | [2023-04-28](https://www.hankintailmoitukset.fi/fi/public/procurement/85709/notice/124867/overview) | [2024-06-04](https://www.hankintailmoitukset.fi/fi/public/procurement/100513/notice/146927/overview) | 403 | none yet |
| Kouvola theatre | [2023-05-04](https://www.hankintailmoitukset.fi/fi/public/procurement/87358/notice/127387/overview) | [2025-02-12](https://www.hankintailmoitukset.fi/fi/public/procedure/13988/enotice/20367/) | 650 | none yet |
| Puolivälinkangas multi-purpose school, Oulu | [2023-05-12](https://www.hankintailmoitukset.fi/fi/public/procurement/84327/notice/122715/overview) | [2025-03-28](https://www.hankintailmoitukset.fi/fi/public/procurement/107470/notice/155709/overview) | 686 | none yet |
| Meri-Rastila multi-purpose school, Helsinki | [2023-11-28](https://www.hankintailmoitukset.fi/fi/public/procedure/1188/enotice/1319/) | [2025-11-06](https://www.hankintailmoitukset.fi/fi/public/procedure/22410/enotice/33469/) | 709 | none yet |
| Karstula library | [2023-12-05](https://www.hankintailmoitukset.fi/fi/public/procurement/95091/notice/140128/overview) | [2024-05-31](https://www.hankintailmoitukset.fi/fi/public/procurement/100426/notice/146826/overview) | 178 | none yet |
| Pöllönkangas kindergarten, Oulu | [2023-12-22](https://www.hankintailmoitukset.fi/fi/public/procedure/2936/enotice/3461/) | [2025-05-09](https://www.hankintailmoitukset.fi/fi/public/procedure/16571/enotice/24533/) | 504 | none yet |

Join rule: same buyer and the building's name in both titles. Both ends of every row were re-read live from Hilma's public API on 28 Nov 2026 (name and date found).

Two things to know. The Turku ferry terminal works call 91 days after the contest was for the pier, not the building, so the short end of the range is site works. And the contest does not tell you the size of the fit-out: it tells you that a named building with a named owner has entered the pipe.

## Design contests elsewhere in the Nordics (TED): worked cases only, no rate

TED carries 9,260 design-contest notices for 2015 to 2022 in the whole EU (query `notice-type=cn-desg`). We pulled the 288 Nordic ones with a building in the title and looked for a later works call by the same buyer. The automatic match was too loose (same town, different building: a hospital contest matched a church), so only pairs read by eye are kept. **This gives a clock, not a hit rate**: old TED notices carry no title in the search API and the API returns at most 100 hits per buyer, so a missing works call proves nothing.

10 Nordic buildings outside Finland, contest call to first works call: median **686.5 days (23 months)**, shortest 112, longest 1073. That is slower than the Finnish contests on Hilma (median 502 days), and slower than a plain architect tender (about 14 months).

| building | country | contest call | first works call | days | fit-out call |
|---|---|---|---|---|---|
| Bytoften day-care centre, Hvidovre | DNK | [2017-01-10](https://ted.europa.eu/en/notice/-/detail/8873-2017) | [2019-12-19](https://ted.europa.eu/en/notice/-/detail/601834-2019) | 1073 |  |
| Hogsnes nursing home, Tønsberg | NOR | [2017-10-06](https://ted.europa.eu/en/notice/-/detail/395112-2017) | [2019-10-03](https://ted.europa.eu/en/notice/-/detail/465308-2019) | 727 | [2021-12-20 medical equipment](https://ted.europa.eu/en/notice/-/detail/651681-2021) (+1536 d) |
| Finnish-Russian School new building, Helsinki | FIN | [2017-10-27](https://ted.europa.eu/en/notice/-/detail/428979-2017) | [2018-09-01](https://ted.europa.eu/en/notice/-/detail/381790-2018) | 309 |  |
| Fjelltun school, Strand | NOR | [2018-04-27](https://ted.europa.eu/en/notice/-/detail/185896-2018) | [2020-05-15](https://ted.europa.eu/en/notice/-/detail/228226-2020) | 749 |  |
| New Dybkær school, Silkeborg | DNK | [2019-06-18](https://ted.europa.eu/en/notice/-/detail/283300-2019) | [2021-03-15](https://ted.europa.eu/en/notice/-/detail/127475-2021) | 636 | [2023-03-17 furniture](https://ted.europa.eu/en/notice/-/detail/160438-2023) (+1368 d) |
| Lagmansgården reform school, Pedersöre | FIN | [2019-12-06](https://ted.europa.eu/en/notice/-/detail/579828-2019) | [2023-04-24](https://ted.europa.eu/en/notice/-/detail/241323-2023) | 1235 |  |
| Vordingborg town hall (Borgernes Hus) | DNK | [2020-02-21](https://ted.europa.eu/en/notice/-/detail/88298-2020) | [2021-06-01](https://ted.europa.eu/en/notice/-/detail/272751-2021) | 466 |  |
| New Vendelbo centre, Sindal | DNK | [2020-04-07](https://ted.europa.eu/en/notice/-/detail/164943-2020) | [2022-01-25](https://ted.europa.eu/en/notice/-/detail/39624-2022) | 658 |  |
| Maatulli school and day-care, Helsinki | FIN | [2020-06-25](https://ted.europa.eu/en/notice/-/detail/297083-2020) | [2020-11-06](https://ted.europa.eu/en/notice/-/detail/528943-2020) | 134 |  |
| New church at Højvangen, Skanderborg | DNK | [2020-12-11](https://ted.europa.eu/en/notice/-/detail/599130-2020) | [2022-10-07](https://ted.europa.eu/en/notice/-/detail/545838-2022) | 665 |  |
| Oceanbadet swimming hall, Helsingborg | SWE | [2021-09-17](https://ted.europa.eu/en/notice/-/detail/471361-2021) | [2023-10-18](https://ted.europa.eu/en/notice/-/detail/631844-2023) | 761 |  |
| Tårnet centre, Bærum | NOR | [2022-05-27](https://ted.europa.eu/en/notice/-/detail/287507-2022) | [2022-09-16](https://ted.europa.eu/en/notice/-/detail/508101-2022) | 112 |  |
| Kiiminkipuisto school extension, Oulu | FIN | [2024-10-23](https://ted.europa.eu/en/notice/-/detail/642808-2024) | [2025-12-23](https://ted.europa.eu/en/notice/-/detail/858151-2025) | 426 |  |
| NEXT Campus Nørrebro new building, Copenhagen | DNK | [2024-12-16](https://ted.europa.eu/en/notice/-/detail/767242-2024) | [2026-11-24](https://ted.europa.eu/en/notice/-/detail/815212-2026) | 708 |  |
| New museum building at Domkirkeodden, Hamar | NOR | [2021-04-19](https://ted.europa.eu/en/notice/-/detail/193176-2021) | not found in this run | | [2025-03-20 furniture](https://ted.europa.eu/en/notice/-/detail/180496-2025) (+1431 d), [2025-03-20 AV equipment](https://ted.europa.eu/en/notice/-/detail/181870-2025) (+1431 d) |

What we saw, predicted, got, for one of them. **Saw:** 18 June 2019, Silkeborg municipality opens a design contest for the new Dybkær school. **Predicted:** a main works call about two years later, loose furniture about two years after that. **Happened:** works call 15 March 2021 (+636 days), loose furniture call 17 March 2023 (+1,368 days), same buyer, the school's name in both titles.

The freshest one is a prediction that just came true: NEXT Campus Nørrebro contest 16 December 2024, demolition call 24 November 2026 and main contract call 26 November 2026 (+708 and +710 days), two days before this was written. By this clock the furniture and workshop-equipment calls fall in 2028.

All 19 pairs were checked by fetching both notices from ted.europa.eu on 28 November 2026 (script `/bulk2/runs/prompthack-viran/work/w3-construction-money/scripts/nordic_pairs.py`).

## The life-cycle adviser: a small notice that says "a big works call is six months away"

Rule in one sentence: when a Finnish city tenders an adviser or consultant "for the life-cycle project" (elinkaarihanke: one firm designs, builds and maintains the building for about 20 years), the life-cycle works call for the same building follows.

Source: Hilma index, services notices whose title has "elinkaari" plus adviser words (script `/bulk2/runs/prompthack-viran/work/w3-construction-money/scripts/fin_notices.py`). 13 such adviser notices name a building, 2018 to 2025.

- **How often right: 9 of 13** had the life-cycle works call found afterwards. 2 clear false alarms (Lappeenranta arena and Hiedanranta: no call), 1 went ahead but the call was not found (Vääksy), 1 unclear (Spesia).
- **How early: median 196 days (6 months)**, shortest 62, longest 540 (n=9).
- **Who else sees it:** anyone reading Hilma, but it is a 100,000 euro services notice with no CPV for construction; a works alert never fires on it.
- **What a supplier does:** these are the biggest school contracts in the country and the life-cycle firm buys the furniture, kitchen and AV itself for 20 years of service. So the customer is not the city but the three or four bidding consortia: get specified by them during the call, which this notice dates six months ahead.

| building | adviser tender | life-cycle works call | days |
|---|---|---|---|
| Lauritsala new school, Lappeenranta | [2018-09-21](https://www.hankintailmoitukset.fi/fi/public/procurement/9065/notice/10697/overview) | [2018-11-22](https://www.hankintailmoitukset.fi/fi/public/procurement/11201/notice/35578/overview) | 62 |
| Language and adult upper secondary school, Helsinki | [2019-04-04](https://www.hankintailmoitukset.fi/fi/public/procurement/17298/notice/19997/overview) | [2019-10-31](https://www.hankintailmoitukset.fi/fi/public/procurement/27159/notice/29528/overview) | 210 |
| Renkomäki multi-purpose building, Lahti | [2019-04-18](https://www.hankintailmoitukset.fi/fi/public/procurement/17642/notice/20414/overview) | [2019-10-31](https://www.hankintailmoitukset.fi/fi/public/procurement/24198/notice/29141/overview) | 196 |
| Myllypuro campus of Helsinki Vocational College | [2019-10-07](https://www.hankintailmoitukset.fi/fi/public/procurement/27528/notice/34063/overview) | [2020-04-19](https://www.hankintailmoitukset.fi/fi/public/procurement/34533/notice/44169/overview) | 195 |
| Valkeala multi-purpose school, Kouvola | [2020-01-24](https://www.hankintailmoitukset.fi/fi/public/procurement/29827/notice/37140/overview) | [2020-06-26](https://www.hankintailmoitukset.fi/fi/public/procurement/38232/notice/49786/overview) | 154 |
| Roihupelto campus of Helsinki Vocational College | [2020-04-02](https://www.hankintailmoitukset.fi/fi/public/procurement/32359/notice/43017/overview) | [2020-12-03](https://www.hankintailmoitukset.fi/fi/public/procurement/40568/notice/59562/overview) | 245 |
| Melkinlaituri school and kindergarten, Helsinki | [2022-01-21](https://www.hankintailmoitukset.fi/fi/public/procurement/63815/notice/90745/overview) | [2023-04-14](https://www.hankintailmoitukset.fi/fi/public/procurement/86217/notice/125649/overview) | 448 |
| Kindergarten renewal programme, Turku | [2022-11-03](https://www.hankintailmoitukset.fi/fi/public/procurement/77599/notice/112042/overview) | [2024-04-26](https://www.hankintailmoitukset.fi/fi/public/procedure/6819/enotice/8854/) | 540 |
| Nissniku school, Kirkkonummi | [2023-05-28](https://www.hankintailmoitukset.fi/fi/public/procurement/88756/notice/129515/overview) | [2023-12-10](https://www.hankintailmoitukset.fi/fi/public/procedure/2490/enotice/2900/) | 196 |

## The specialist fit-out designer: mostly a route-to-market signal

Idea: before furniture, kitchen or AV equipment is bought, the owner sometimes hires a specialist designer for exactly that. On Hilma 138 notices since 2018 have such a designer in the title (script `scripts/spec_designers.py`). Most are frameworks with no building. We followed 13 building-specific calls from 2019 to 2024 by name.

| Kind of designer | Calls followed | Named fit-out call later | What happened instead |
|---|---|---|---|
| Interior and furniture designer | 2 | 2 | both universities bought furniture in their own name |
| Kitchen-equipment designer | 4 | 1 | one state school home bought its kitchen equipment 189 days after the designer call (case in the planner section below); the other three have no call in the owner's name yet; at Juuka school (2020) kitchen equipment was a sub-contract of the works call, published the same day as the plumbing and electrical contracts |
| AV designer (usually bundled with the electrical designer) | 7 | 0 | AV goes into the electrical works contract, for example "Halkokarin koulun ja päiväkodin Sähkö ja AV-urakka", 11 Jun 2026 |

Two of the three that worked (the third, a kitchen case, is in the planner section below):

- **Metropolia Arabia campus, Helsinki.** What we saw: interior and loose-furniture designer tendered 6 Aug 2019 ([notice](https://www.hankintailmoitukset.fi/fi/public/procurement/26930/notice/33031/overview)). What we predicted: furniture calls about a year later. What happened: fixed furniture 8 Sep 2020 (+399 days, [notice](https://www.hankintailmoitukset.fi/fi/public/procurement/40529/notice/53550/overview)), instruments 15 Feb 2021 (+559, [notice](https://www.hankintailmoitukset.fi/fi/public/procurement/47875/notice/64979/overview)), made-to-measure furniture 31 May 2021 (+664, [notice](https://www.hankintailmoitukset.fi/fi/public/procurement/54433/notice/74801/overview)).
- **University of Helsinki main building.** Interior designer tendered 28 Mar 2019 ([notice](https://www.hankintailmoitukset.fi/fi/public/procurement/17350/notice/20059/overview)); loose furniture 30 Jan 2021 (+674 days, [notice](https://www.hankintailmoitukset.fi/fi/public/procurement/46827/notice/63415/overview)) and again 27 Jan 2023 (+1,401, [notice](https://www.hankintailmoitukset.fi/fi/public/procurement/81530/notice/118397/overview)).

Verdict: three cases, not a rate. For AV and kitchen suppliers the designer call says who to sell to (the electrical or main contractor and the named designer), not when a public tender comes.

## Hospitals: read one by one

Hospitals are the building type Viran cares about most and the one where automatic name matching fails, so we read the notices of each big Finnish hospital project by hand on Hilma (2018 on) and on TED (older notices), keeping only notices that carry the project's own name.

| Hospital project | Designer or project manager tendered | Main works or alliance call | First equipment call naming the project | Days after works call | First loose-furniture call | Days after works call |
|---|---|---|---|---|---|---|
| Lapland central hospital extension | before 2018 or not found | [2019-01-03](https://www.hankintailmoitukset.fi/fi/public/procurement/12780/notice/14608/overview) | [2020-03-19](https://www.hankintailmoitukset.fi/fi/public/procurement/33010/notice/41848/overview) instrument washers (prior notice) | 441 | [2021-06-25](https://www.hankintailmoitukset.fi/fi/public/procurement/55604/notice/77623/overview) | 904 |
| Päijät-Häme central hospital, phase RV7 | before 2018 or not found | [2018-09-24](https://www.hankintailmoitukset.fi/fi/public/procurement/9358/notice/10759/overview) | [2020-01-12](https://www.hankintailmoitukset.fi/fi/public/procurement/28723/notice/35790/overview) cart washers | 475 |  |  |
| Ratamo centre, Kouvola | before 2018 or not found | [2019-05-17](https://www.hankintailmoitukset.fi/fi/public/procurement/18755/notice/23032/overview) | [2020-01-12](https://www.hankintailmoitukset.fi/fi/public/procurement/28451/notice/35788/overview) kitchen equipment and furniture | 240 |  |  |
| Bridge hospital, Helsinki | [2018-03-23](https://ted.europa.eu/en/notice/-/detail/128211-2018) (after the works call) | [2016-12-30](https://ted.europa.eu/en/notice/-/detail/464028-2016) | [2019-07-03](https://www.hankintailmoitukset.fi/fi/public/procurement/13900/notice/15875/overview) fixed hospital equipment lots 1-2 | 915 | [2021-06-04](https://ted.europa.eu/en/notice/-/detail/279252-2021) | 1617 |
| New Heart main hospital renewal, Kuopio | [2017-03-23](https://ted.europa.eu/en/notice/-/detail/107949-2017) (156 days before) | [2017-08-26](https://ted.europa.eu/en/notice/-/detail/336404-2017) | [2018-11-02](https://www.hankintailmoitukset.fi/fi/public/procurement/10725/notice/12299/overview) bed washing machines | 433 |  |  |
| Future hospital OYS 2030, Oulu | before 2018 or not found | [2018-09-26](https://www.hankintailmoitukset.fi/fi/public/procurement/9439/notice/10857/overview) | [2018-12-19](https://www.hankintailmoitukset.fi/fi/public/procurement/26410/notice/32134/overview) pneumatic tube system | 84 | [2021-12-12](https://www.hankintailmoitukset.fi/fi/public/procurement/61283/notice/88196/overview) | 1173 |
| Laakso joint hospital, Helsinki | [2018-03-03](https://ted.europa.eu/en/notice/-/detail/96395-2018) (1000 days before) | [2020-11-27](https://www.hankintailmoitukset.fi/fi/public/procurement/40931/notice/59082/overview) | [2025-04-03](https://www.hankintailmoitukset.fi/fi/public/procedure/15456/enotice/22765/) dose boxes | 1588 |  |  |
| ESPER hospital renewal, Mikkeli | before 2018 or not found | [2018-12-17](https://www.hankintailmoitukset.fi/fi/public/procurement/12638/notice/31785/overview) | [2019-04-12](https://www.hankintailmoitukset.fi/fi/public/procurement/17646/notice/20419/overview) fixed hospital equipment | 116 |  |  |
| Psychiatry new building, Turku (phase 1) | [2020-10-07](https://www.hankintailmoitukset.fi/fi/public/procurement/41436/notice/54905/overview) (368 days before) | [2021-10-10](https://www.hankintailmoitukset.fi/fi/public/procurement/59246/notice/83594/overview) | not yet |  |  |  |
| Psychiatry new building, Turku (phase 2) | [2024-10-10](https://www.hankintailmoitukset.fi/fi/public/procedure/10626/enotice/15021/) (244 days before) | [2025-06-11](https://www.hankintailmoitukset.fi/fi/public/procedure/17410/enotice/25886/) | not yet |  |  |  |
| Malmi new hospital, Helsinki | [2022-11-14](https://ted.europa.eu/en/notice/-/detail/631255-2022) (1215 days before) | [2026-03-13](https://ted.europa.eu/en/notice/-/detail/177746-2026) | not yet |  |  |  |

**The hospital clock, from these cases:**
- Designer tendered to main works call: median 334 days (11 months), 6 cases, range 156 to 1215 days. Big new hospitals take 33 to 40 months (Laakso, Malmi); extensions and second phases 5 to 12 months.
- Main works call to the first equipment call that names the project: median 437 days (14 months), 8 hospitals, middle half 209 to 585 days. What comes first is always equipment that is built into the walls: pneumatic tube, instrument washers, fixed hospital equipment lots, kitchen machines.
- Main works call to loose furniture: 3 hospitals, 904, 1173, 1617 days (30 to 53 months).
- These are counts on 11 projects read by hand, not a sample of all hospitals. Projects whose main works call was before 2017 (Nova, Kainuu, Turku T3, Assi) are left out because their start is outside the data we could read; their equipment calls are in the Finland lane's files.

**What a medical supplier does with it.** When the main works or alliance call for a named hospital appears, put the first built-in equipment call in the diary 7 to 19 months out (the middle half of cases) and the loose equipment and furniture 2.5 to 4.5 years out, then watch that one buyer and its property company. The project name is the search key: every one of the 31 Lapland equipment notices starts with the same four words.

All 37 hospital pairs are in the CSV; every Hilma end was re-read live on 28 Nov 2026 and every TED end came from the TED search API the same day.

## Finland: who must say yes with money, and when (measured on the Government's own decision register)

A subagent crawled all 740 Government sessions from January 2021 to 27 November 2026 (10,967 decisions, https://valtioneuvosto.fi/paatokset) and paired every money decision that names a building with the Hilma tenders for that building. 100 pairs, every tender end re-fetched live. Full report: `/bulk2/runs/prompthack-viran/work/w3-construction-money/fistate/RESULT.md`.

![order check](/bulk2/runs/prompthack-viran/work/w3-construction-money/fistate/img/01_order_check.png)
![lead times](/bulk2/runs/prompthack-viran/work/w3-construction-money/fistate/img/02_lead_times.png)

| money decision | verdict | buildings named | decision came first | months to works call | months to first equipment or fit-out call |
|---|---|---|---|---|---|
| Government raises a wellbeing county's borrowing authority; the attached report names each building with euros | **WORKS, live** | 44 | 23 of 44 (3 wrong order, 18 no tender found) | **8.3** (median 253 days, middle half 148 to 381, n=23) | 14.7 (n=3: 147, 446, 693 days) |
| Ministry exemption permit for a hospital or care building (2021 to Feb 2022; the law has ended) | **WORKED, now historic** | 18 | 15 of 18 | **6.5** (median 199 days, 35 to 563, n=15) | **25.8** (median 785 days, n=8) |
| Government finance committee lease decision for a state building (police, courts, labs, state schools) | **WEAK for works, usable for fit-out** | 50 | 11 of 50 (23 tender first, 16 none found) | 3.0 when right (n=11) | 25.0 (median 760 days, n=5) |
| City loan guarantee for a building company | **DEAD** | 11 | 1 of 11 | the guarantee comes a median 90 days after the works call | |
| ARA special-group housing grant | **DEAD** | 7 | 0 of 7 | the grant comes a median 185 days after the works call | |
| Financing tendered on Hilma | **DEAD by rarity** | 2 notices in 8 years | 1 of 2 | | |

**The live one, in plain words.** Since 2023 a wellbeing county cannot borrow for a hospital, health centre or fire station beyond its limit without the Government saying yes. The yes is a public decision, about 15 a year, and its attached report lists each building with its cost and judges it "necessary" or not. The building name is only inside the PDF, not in the decision title, so a keyword alert on the register never sees it.

- **How early:** works call a median 8.3 months later; equipment a year or more after that.
- **How often right:** 23 of 44 buildings (52%). The 18 "nothing found" are mostly small works bought under framework contracts, buildings a municipality or private lessor builds, and conditional approvals.
- **False alarms, and the knob:** all 3 wrong-order cases were described in the report itself as already running; dropping those leaves 23 of 41.
- **What a supplier does:** read each report the day it is published. It names device and ICT money per building (for example "ICT fit-out 2026 to 2032, 2.03 million euro" for two HUS renovations).

**Worked case: Peijas hospital operating department (HUS).** Saw: 14 November 2024, the Government raises HUS's borrowing authority and the report names the extension and renovation of the Peijas operating department ([decision](https://valtioneuvosto.fi/paatokset/paatos?decisionId=2505)). Predicted: works call within a year, fixed hospital equipment after it. Happened: [works call 26 January 2025](https://www.hankintailmoitukset.fi/fi/public/procedure/13517/enotice/19664/) (+73 days), [fixed hospital equipment call 3 February 2026](https://www.hankintailmoitukset.fi/fi/public/procedure/26542/enotice/39822/) (+446 days). Caveat: a works prior notice was out 48 days before the decision.

**Worked case: HUS Naistenklinikka.** Permit 18 February 2021, works call +91 days, fixed hospital equipment call +736 days; then wing B: borrowing decision 4 September 2025, works call +348 days. Picture: `/bulk2/runs/prompthack-viran/work/w3-construction-money/fistate/img/04_story_hospital_naistenklinikka.png`

![Naistenklinikka](/bulk2/runs/prompthack-viran/work/w3-construction-money/fistate/img/04_story_hospital_naistenklinikka.png)

**Worked case: Lagmansgården state school home.** Design contest on TED 6 December 2019, lease decision 8 April 2021, works call +743 days, kitchen +1,009, furniture +1,146. Picture: `/bulk2/runs/prompthack-viran/work/w3-construction-money/fistate/img/05_story_state_school_lagmansgarden.png`

**Open predictions from 2026 decisions (no works call on Hilma by 27 November 2026):** Mäntsälä new fire station (decision 19 February 2026), Lohja hospital wing C renovation (11 June), OYS psychiatric inpatient centre (3 September), Pirkkala housing unit for the elderly, 17.7 million euro (8 October), Kitee 120-place housing unit and Uuro fire station (8 October), helicopter landing place at Kymenlaakso central hospital (15 October), Sukeva fire station (29 October), Vainikkala fire station (12 November), Kolari health and social centre, 20.6 million euro (26 November). By the measured clock their works calls fall 5 to 13 months after each date.

**One case, not a rule: the hospital asks banks for the loan in a public tender.** Lapland central hospital tendered "arranging the financing of the investment" on Hilma on [11 December 2018](https://www.hankintailmoitukset.fi/fi/public/procurement/12691/notice/14510/overview), 23 days before the alliance works call and 15 to 30 months before 31 medical-equipment notices that carry the project's name. Only 2 such notices exist in 8 years, so it is a curiosity.

## Odd public traces of a building: the contractor's stock-exchange release, the foundation stone, the project's own web domain and company

A subagent tested the strange ones on real records (95 pairs, both ends checked live). Full report with all cases, wrong-way cases and a survey of what the best commercial products do: `/bulk2/runs/prompthack-viran/work/w3-construction-money/mad/RESULT.md`.

![scoreboard](/bulk2/runs/prompthack-viran/work/w3-construction-money/mad/img/07_scoreboard.png)

| idea | verdict | n | how early | how often right | who else can see it |
|---|---|---|---|---|---|
| Contractor stock-exchange / press release names the building -> buyer's equipment and fit-out notices | **WORKS** for hospitals, **WEAK** for schools | Finland: 89 buildings, 57 testable. Nordic: 13 hospital projects | Finland: median 534 days to the first fit-out notice (quartiles 338 / 872, min 86, max 1,817). Nordic: median 270.5 days (139 / 574.5, min 9, max 1,084) | Finland hospitals 10 of 12, schools and other 16 of 45, all 26 of 57. Nordic hospitals 10 of 13 | Anyone can read the release. Paid project databases record the contractor. We found no one selling the link to the buyer's later equipment tenders |
| "Ready in ..." date in that release, used as a clock | **WORKS** | 21 buildings, 122 notices | First furniture notice a median 618 days before the stated date (n=8), first medical 393 days (n=6), first notice of any kind 186 days (n=21) | 100 of 122 fit-out notices came before the stated date, 68 in its last 24 months, 40 in its last 12 | Same as above |
| Foundation-stone news | **WORKS**, small n | 18 ceremonies, 12 with a named equipment notice | Median 338 days (256 / 435, min -570, max 466) | First equipment notice came after the stone in 10 of 12 | Local press and the contractor's feed. No vendor found using it as a timer |
| Project .fi domain | **WEAK** | 28 project domains, 21 testable, 7 hospitals | Hospitals: median 1,284 days to the first fit-out notice (n=5). All: 692 days (n=12). To the first works call after it: 642 days (n=10) | A fit-out notice followed in 10 of 21 (hospitals 5 of 7). The works call came BEFORE the domain in 3 of 21 | The registry is open data. We found no one watching it for buildings |
| Building gets its own company (trade register) | **WEAK**: exact when it happens, rare | 16 named single-building companies; 72 property companies among Hilma buyers; blind watch list 138 | Median 194 days to the company's first notice (16 named); 440 days (72) | Registered before its first notice: 15 of 16 (71 of 72). Blind keyword watch: only 7 of 138 ever tender under their own ID | Register is free. Credit bureaus sell new-company alerts. Who owns the company is paid data |
| Topping-out news | **WEAK**: too late | 11 ceremonies, 5 with a named notice | Median 69 days (5 / 100, min -620, max 147) | 4 of 5 | Same as foundation stone |
| Designer's own release | **ONE CASE** each way | 3 releases | 231 days to the works prior notice, 652 days to the first medical prior notice (Lapland) | 2 right, 1 wrong way | Paid project databases record the designers |
| Elevator order release (KONE) | **ONE CASE** | 1 | 632 days to the first medical prior notice | 1 of 1, but the buyer's lift works call was 337 days BEFORE the release | Public news |
| Domain shows the building's name before the press does | **ONE CASE** | 1 | 15 days before the national broadcaster reported the name | 1 of 1 | Open registry |
| TLS certificate logs (crt.sh) | **DEAD** | 12 project domains | Never earlier than the domain itself: same day 1, next day 1, 85 to 1,576 days later 5, no certificate at all 5 | 0 of 12 add any lead | Free |
| Moving, signage, art, locking notices on Hilma | **DEAD** | 11 buildings | Late | Such a notice was the first fit-out notice in 1 of 11 buildings. Only 17 moving, 7 signage, 12 art and 25 locking notices exist among 8,981 notices that name a building | Everyone on Hilma |
| Norway: building company in Bronnoysund | **ONE CASE**, not usable | 1 | - | The company is the operator; tenders go out under the municipality | Free |
| Crane / aviation-obstacle permits, grid and district-heat connections, project EPDs, trademarks | **UNTESTED** | 0 | - | No open, dated, per-building register found today (details in section 2.9) | - |

**The one that works: the listed contractor says it will build a named hospital.** A stock-exchange release is dated to the minute, names the building, the price and the "ready in" date. It comes after the works tender is won, so it says nothing about the works call, but it leads the buyer's equipment tenders: Finnish hospitals 10 of 12, first fit-out notice a median 534 days later; Sweden, Norway and Denmark 10 of 13 on TED. Order check: 151 fit-out notices after the release against 7 before in Finland. The "ready in" date in the release is a clock of its own: the first furniture notice comes a median 618 days before it (n=8), the first medical one 393 days before (n=6).

**Worked case: Assi hospital, Hämeenlinna.** Saw: 16 October 2018 the hospital district registered [ahvenistonsairaala.fi](https://rdap.fi/rdap/rdap/domain/ahvenistonsairaala.fi); 29 January 2021 [Skanska's release](https://mfn.se/cis/a/skanska/skanska-builds-hospital-in-hameenlinna-finland-for-eur-272m-about-sek-2-8-billion-d3c63efc): 272 million euro, ready by the end of 2025. Predicted: imaging, monitoring, beds and furniture calls naming the hospital 1 to 4 years before the end of 2025. Happened: [imaging prior notice 22 April 2022](https://www.hankintailmoitukset.fi/fi/public/procurement/69354/notice/98976/overview) (+1,284 days from the domain, +448 from the release), then [PET and SPECT cameras 29 November 2023](https://www.hankintailmoitukset.fi/fi/public/procedure/2169/enotice/2500/), [MRI and CT 30 November 2023](https://www.hankintailmoitukset.fi/fi/public/procedure/2208/enotice/2552/), [mammography 6 March 2024](https://www.hankintailmoitukset.fi/fi/public/procedure/5177/enotice/6495/).

![Assi](/bulk2/runs/prompthack-viran/work/w3-construction-money/mad/img/01_case_assi_hospital.png)

**Worked case, Sweden: Västerås new emergency hospital.** [NCC release 19 May 2022](https://mfn.se/cis/a/ncc/ncc-to-construct-new-emergency-hospital-in-vasteras-planning-now-initiated-0ad5a852), [medical equipment prior notice 28 September 2022](https://ted.europa.eu/en/notice/-/detail/528465-2022) (+132 days), [MRI call 3 March 2023](https://ted.europa.eu/en/notice/-/detail/129156-2023) (+288 days). Picture: `/bulk2/runs/prompthack-viran/work/w3-construction-money/mad/img/06_case_vasteras_sweden.png`

Other pictures: `/bulk2/runs/prompthack-viran/work/w3-construction-money/mad/img/02_case_kirkkonummi.png`, `/bulk2/runs/prompthack-viran/work/w3-construction-money/mad/img/03_case_oys_hospital.png`, `/bulk2/runs/prompthack-viran/work/w3-construction-money/mad/img/04_lead_time_distributions.png`, `/bulk2/runs/prompthack-viran/work/w3-construction-money/mad/img/05_completion_date_clock.png`.

**What a supplier does:** subscribe to the release feeds of the ten listed Nordic contractors (free), keep only releases naming a hospital or campus, and put the buyer on a call list with the "ready in" date minus 13 to 20 months as the tender window.

**Open predictions from this sub-study (signal seen, equipment tender not yet out):**

- Pori hospital building: Skanska release 2026-11-02 (https://mfn.se/cis/a/skanska/skanska-to-build-hospital-building-in-pori-finland-for-eur-78m-about-sek-850m-acf605e3).
- Oulu, new hospital building: NCC release 2025-10-08 (https://mfn.se/cis/a/ncc/ncc-to-construct-new-hospital-building-in-oulu-finland-e58fdd75).
- Turku hospital project, second phase: Skanska release 2026-01-21 (https://mfn.se/cis/a/skanska/skanska-builds-the-second-phase-of-a-hospital-project-in-turku-finland-for-eur-50m-about-sek-540m-3647d773).
- Tampere university hospital, new building complex: SRV release 2026-09-25 (https://news.cision.com/fi/srv-yhtiot-oyj/r/srv-ja-pirkanmaan-hyvinvointialue-allekirjoittaneet-toteutussopimuksen-tampereen-yliopistollisen-sai,c4400666).
- Hyvinkaa Areena: foundation stone 2025-08-28, topping out 2026-09-09, completion stated for spring 2027 (https://news.cision.com/fi/srv-yhtiot-oyj/r/hyvinkaa-areena-saavutti-harjakorkeutensa---rakentaminen-etenee-kohti-kevaan-2027-valmistumista,c4393660).
- Rovaniemi main police station: foundation stone 2026-09-28 (https://news.cision.com/fi/srv-yhtiot-oyj/r/rovaniemen-uuden-paapoliisiaseman-rakentaminen-etenee---rakennuksen-peruskivi-muurattiin-tanaan,c4401475).
- Kiruna new hospital: NCC release 2026-04-15 (https://mfn.se/cis/a/ncc/ncc-awarded-contract-for-new-hospital-in-kiruna-4c89cd4b). Karlstad emergency hospital: Skanska release 2026-06-15 (https://mfn.se/cis/a/skanska/skanska-builds-emergency-hospital-and-associated-buildings-at-karlstad-central-hospital-for-about-sek-4-4-billion-1d3a31db).
- Domains with no named tender yet: hipposareena.fi (2026-02-05), kuusamokampus.fi (2026-03-24), kauhajoenkampus.fi (2026-06-01), levikampus.fi (2025-03-10), keskustakampus.fi (2024-11-07), riihimaensotekeskus.fi (2024-02-29). Each grant date can be read at https://rdap.fi/rdap/rdap/domain/<name>.

## Norway, Sweden, Denmark: the national budget as an equipment calendar

A subagent measured the money gates of the other Nordic countries against Doffin (Norway's tender portal), TED and Hilma: 189 strict pairs, 79 of them medical or lab equipment. Full report: `/bulk2/runs/prompthack-viran/work/w3-construction-money/nordic/RESULT.md`. Across everything, 36 pairs ran the wrong way, and **none of them was an equipment tender**: the designer and the partnering contractor are sometimes hired before the money, the equipment never is.

![how early is the money](/bulk2/runs/prompthack-viran/work/w3-construction-money/nordic/img/lead_days_by_gate.png)

| idea | verdict | n | how early | how often right | who else can see it |
|---|---|---|---|---|---|
| 1. Norway: state hospital loan in the budget -> named equipment tenders (medical, lab, furniture, AV) | WORKS | 10 hospitals with a first equipment call; 43 equipment pairs | first equipment call: median 1,090 days after the loan (quartiles 979 and 1,479; min 694, max 2,045) | 10 of 10 after the loan; of 18 loans older than 5 years, 13 have a named equipment call | Anyone: the budget is public. Few read the loan table as a 3-year equipment calendar |
| 2. Norway: state hospital loan -> named works call | WEAK | 17 hospitals with a works call since 2017 | median 91 days over all 17; median 393 days over the 11 that ran loan-first (min 72, max 1,211) | 11 of 17; 6 works calls came 35 to 307 days before the loan | Anyone; contractors already follow the health trusts' own plans |
| 4. Norway: Statsbygg start grant -> works call and user-equipment tenders (universities, labs, museum) | WORKS, small n | 6 buildings, 35 pairs | works call 39, 126 and 267 days after; first equipment call median 742 days (min 66, max 941) | works 3 of 4; equipment 5 of 5 | Anyone; the project number in the tender title makes the join exact |
| 7. Denmark: quality-fund final commitment -> equipment tenders | WORKS, very long | 3 hospitals, 29 pairs (26 equipment) | equipment calls median 3,562 days (about 10 years) after the commitment was public | 3 of 3 hospitals have named equipment calls; order check not possible before 2017 | Anyone; the 16 projects are a closed, known list |
| 10. Sweden: Locum board implementation decision -> named works call | WORKS for the call date, WEAK for coverage | 13 buildings (15 of 35 decisions) | median 278 days over 13; 350 days over the 11 decision-first (min 14, max 1,555) | 11 of 13; 20 of 35 decisions have no named call | Anyone; PDFs sit in a board archive nobody indexes |
| 11. Sweden: Locum early gates (study, direction, planning decision) -> named works call | WORKS on matched cases | 12 buildings | median 1,222 days (3.3 years); min 336, max 2,182 | 12 of 12 matched cases; cases were found from the tender side, so this is not a hit rate | Anyone |
| 12. Sweden: Akademiska Hus investment news -> named works call | DEAD (runs backwards) | 9 buildings | median -146 days: the contractor call comes first | 2 of 9 | - |
| 13. Sweden: equipment tenders that name a new hospital building | DEAD | 449 Region Stockholm equipment calls 2023-2026 checked | - | 0 name a building under construction | - |

| country | building type | gate | where it is published | n projects | gate -> first works call | gate -> first equipment call | chain complete |
|---|---|---|---|---|---|---|---|
| Norway | hospital | first loan frame in the state budget (Kap. 732 post 82) | Prop. 1 S of the health ministry, or the revised budget in May; regjeringen.no, dates on stortinget.no | 27 loans 2012-2026 (20 since 2017) | 17 projects: 11 after, 6 before; median 3.0 months over all, 12.9 months over the 11 after | 10 projects: 10 after; median 35.8 months (first medical or lab call: 44.6 months) | 13 of 27 |
| Norway | hospital | regional health board approval of concept or pre-project | board papers of Helse Sør-Øst, Helse Vest, Helse Nord | 4 | 4 projects: 3 after, 1 before; median 2.2 months | 4 projects: 4 after; median 21.4 months | 4 of 4 |
| Norway | university, lab, museum | Statsbygg start grant in the state budget | budget proposal and ministry press release on budget day | 6 (5 since 2017) | 4 projects: 3 after, 1 before; median 2.7 months | 5 projects: 5 after; median 24.4 months | 4 of 6 |
| Denmark | hospital (quality fund) | final commitment (endeligt tilsagn) | ministry letter, reported in region agendas and press; all letter dates in the ministry evaluation of May 2024 | 3 | not observable (TED search starts December 2016); named works calls 507 to 1,902 days after the proven-public date | 3 projects: 3 after; 1,719, 1,894 and 3,287 days (median 62.2 months) | 3 of 3 |
| Denmark | hospital (quality fund) | payment request approved | ministry press release | 1 | 9.0 months | 20.0 months | 1 of 1 |
| Sweden | hospital (Region Stockholm) | implementation decision of the property company board | Locum AB board papers | 13 | 13 projects: 11 after, 2 before; median 9.1 months | none found | 0 of 13 |
| Sweden | hospital (Region Stockholm) | early gate: study, direction or planning decision | Locum AB board papers | 12 | 12 projects: 12 after; median 40.1 months | none found | 0 of 12 |
| Sweden | university | investment announcement | Akademiska Hus press releases | 9 | 9 projects: 2 after, 7 before; median -4.8 months | none found | 0 of 9 |
| Finland | state building (labs, police, prisons, courts) | government finance committee approval of the lease | valtioneuvosto.fi decisions | 13 | 13 projects: 4 after, 9 before; median -2.0 months over all; 1.2 to 3.3 months over the 4 after | 1 project: 24.4 months (gym equipment, one case) | - |

**Norway, in plain words.** No Norwegian hospital is built without a state loan, and the loan first appears as one line in a table of the health ministry's budget (Prop. 1 S, chapter 732 post 82), with the hospital's name and the kroner. From that line to the first equipment call naming the hospital: a median 36 months, 10 of 10 after. It is useless for the builder (6 of 17 works calls came before the loan) and exact for the scanner seller. For state university and lab buildings the same holds for the start grant: first user-equipment call a median 24 months later, 5 of 5, and the Statsbygg project number in the tender title makes the join exact.

**Worked case: Drammen hospital.** Saw: 11 May 2017, the revised national budget gives the new hospital a loan frame of 8,460 million kroner ([Prop. 129 S](https://www.regjeringen.no/no/dokumenter/prop.-129-s-20162017/id2553020/)). Predicted: equipment calls from about year 3, medical from year 4. Happened: [transport robots 24 February 2020](https://doffin.no/notices/2020-339908) (+1,019 days), [first medical equipment 18 February 2022](https://doffin.no/notices/2022-375469) (+1,744), [lab automation 5 March 2022](https://doffin.no/notices/2022-307533), [PET-CT 10 July 2023](https://doffin.no/notices/2023-626926) (+2,251), [ophthalmoscopes 4 February 2025](https://doffin.no/notices/2025-101503) (+2,826). A scanner supplier who noted the loan had 6 years and 2 months before the PET-CT call.

![Drammen](/bulk2/runs/prompthack-viran/work/w3-construction-money/nordic/img/timeline_drammen_hospital.png)

**Worked case: Livsvitenskapsbygget (life science building), University of Oslo.** Saw: 12 October 2017, start grant in the 2018 state budget ([university news](https://www.uio.no/forskning/satsinger/livsvitenskap/aktuelt/aktuelle-saker/2017/livsvitenskapsbygget_statsbudsjettet.html)). Happened: [main contractor call 6 July 2018](https://doffin.no/notices/2018-403511) (+267 days), [AV equipment 6 December 2019](https://doffin.no/notices/2019-370285) (+785), [safety cabinets 1 July 2020](https://doffin.no/notices/2020-376724), and instrument calls still arriving this month: [super-resolution microscope 6 October 2026](https://doffin.no/notices/2026-115466), [freeze-substitution system 13 November 2026](https://doffin.no/notices/2026-117664).

![Livsvitenskap](/bulk2/runs/prompthack-viran/work/w3-construction-money/nordic/img/timeline_livsvitenskap_lab_building.png)

Other pictures: `/bulk2/runs/prompthack-viran/work/w3-construction-money/nordic/img/norway_hospital_loans_ladder.png`, `/bulk2/runs/prompthack-viran/work/w3-construction-money/nordic/img/locum_decision_ladder.png`, `/bulk2/runs/prompthack-viran/work/w3-construction-money/nordic/img/timeline_nordsjaelland_hospital.png`.

**Sweden.** Stockholm's hospital property company (Locum) decides each building in three public board steps. The last one (implementation decision) is followed by a named works call in 11 of 13 found, median 9 months, but 20 of 35 decisions have no named call at all, and no Swedish equipment call names a building (0 of 449), so the chain to equipment cannot be closed from tender text in Sweden. **Denmark.** The 16 quality-fund hospitals are a closed list; equipment calls come about 10 years after the commitment, which is too long to act on.

**Open predictions, Norway (loans first shown in the budgets of 2024 to 2026; window = the middle half of the measured clock, 979 to 1,479 days):**

- Akuttbygg Kristiansand (Sørlandet sykehus): first loan frame public 2024-10-07 ([budget](https://www.regjeringen.no/contentassets/6aa02b79155b44278bf5bf9e817fbfc5/no/pdfs/prp202420250001hoddddpdfs.pdf)); first equipment call expected 2027-06 to 2028-10.
- Årstadhuset, Haukeland universitetssjukehus: first loan frame public 2024-10-07 ([budget](https://www.regjeringen.no/contentassets/6aa02b79155b44278bf5bf9e817fbfc5/no/pdfs/prp202420250001hoddddpdfs.pdf)); first equipment call expected 2027-06 to 2028-10.
- Nye Stavanger universitetssjukehus byggetrinn 2, fase 1: first loan frame public 2024-10-07 ([budget](https://www.regjeringen.no/contentassets/6aa02b79155b44278bf5bf9e817fbfc5/no/pdfs/prp202420250001hoddddpdfs.pdf)); first equipment call expected 2027-06 to 2028-10.
- Mjøssykehuset (Sykehuset Innlandet): first loan frame public 2025-10-15 ([budget](https://www.regjeringen.no/contentassets/a0340b65b5bf46aea7ba280a0c3f4059/no/pdfs/prp202520260001hoddddpdfs.pdf)); first equipment call expected 2028-06 to 2029-11.
- Stråle- og somatikkbygg Kalnes (Sykehuset Østfold): first loan frame public 2025-10-15 ([budget](https://www.regjeringen.no/contentassets/a0340b65b5bf46aea7ba280a0c3f4059/no/pdfs/prp202520260001hoddddpdfs.pdf)); first equipment call expected 2028-06 to 2029-11.
- Nytt somatikkbygg (KSB), Akershus universitetssykehus: first loan frame public 2025-10-15 ([budget](https://www.regjeringen.no/contentassets/a0340b65b5bf46aea7ba280a0c3f4059/no/pdfs/prp202520260001hoddddpdfs.pdf)); first equipment call expected 2028-06 to 2029-11.
- Nye UNN Åsgård, psykisk helse og rus (Tromsø): first loan frame public 2025-10-15 ([budget](https://www.regjeringen.no/contentassets/a0340b65b5bf46aea7ba280a0c3f4059/no/pdfs/prp202520260001hoddddpdfs.pdf)); first equipment call expected 2028-06 to 2029-11.
- Sunnaas sykehus byggetrinn 3: first loan frame public 2025-10-15 ([budget](https://www.regjeringen.no/contentassets/a0340b65b5bf46aea7ba280a0c3f4059/no/pdfs/prp202520260001hoddddpdfs.pdf)); first equipment call expected 2028-06 to 2029-11.
- Senter for psykisk helse, St. Olavs hospital: first loan frame public 2026-10-07 ([budget](https://www.regjeringen.no/contentassets/c36fce3c607444e89d5d40c5695f420f/no/pdfs/prp202620270001hoddddpdfs.pdf)); first equipment call expected 2029-06 to 2030-10.

**What a supplier does:** each October read one table (Norway's hospital loans) and one list (Statsbygg start grants): about 3 to 5 new names a year, each a dated 2-to-4-year equipment forecast with the budget printed next to it.

## The lender's clock: banks are late for the building contract, early for what goes inside

Sub-study folder: `/bulk2/runs/prompthack-viran/work/w3-construction-money/banks/` (full write-up `RESULT.md`, 303 pairs, scripts). We read every health and education project sheet of the European Investment Bank (EIB) for Finland, Sweden, Denmark and the Baltics (83 projects), the Nordic Investment Bank's (NIB) agreed-loans list and press releases, the Council of Europe Development Bank's (CEB) approved-project pages, and the yearly project lists of the municipal lenders. A signal counts only if the lender's text names a building. 49 buildings were followed by hand; 34 have a signal from 2017 on.

![The lender's clock](/bulk2/runs/prompthack-viran/work/w3-construction-money/banks/img/01_lenders_clock.png)

| Lender signal | To the works call | To the first equipment or fit-out call | How often an equipment call followed | Order check (equipment calls after / before the signal) | Verdict |
|---|---|---|---|---|---|
| EIB project sheet (first published date) | works came first: median 875 days BEFORE the sheet; sheet first in 2 of 18 | median 384 days after (middle half 145 to 539; 3 to 804) | 10 of 18; hospitals 7 of 8; schools and universities 3 of 10 | 76 / 11 | **WORKS for equipment** |
| NIB loan release | works first in 9 of 9 | median 208 days after (middle half 124 to 429; 19 to 990) | 9 of 13; hospitals 9 of 11 | 98 / 9 | **WORKS for equipment** |
| CEB approved-project page | signal first in 2 of 4 (321 and 367 days) | 342 and 2,260 days (2 cases) | 2 of 5 | 5 / 0 | WEAK: five signals, and the page has no publication date (we used the first Internet Archive copy) |
| MuniFin yearly list, hospital rows | works first in 11 of 12 | median 450 days where one followed | 6 of 13 | 34 / 48 | DEAD: more equipment calls before the list than after |
| Any lender, earliest signal per building | signal first for 5 of 29 buildings | median 317 days after (124 to 537; n=16) | 16 of 34; 13 of 24 for signals at least three years old | 127 / 30 | |

In plain words: by the time a bank publishes, the builder is usually chosen. But the equipment is not bought yet: after an EIB sheet 87% of the equipment calls naming the building were still to come, after a NIB release 92%. The sheet also states the budget. Anyone can read these pages, but they are in no tender feed.

![Order check](/bulk2/runs/prompthack-viran/work/w3-construction-money/banks/img/04_order_check.png)

**Worked cases** (both ends re-fetched 28 Nov 2026; all tender ends are calls for tenders):

![Equipment cases](/bulk2/runs/prompthack-viran/work/w3-construction-money/banks/img/02_equipment_cases.png)

1. **Assi hospital, Hämeenlinna.** What we saw: [EIB sheet 20180496](https://www.eib.org/en/projects/all/20180496), published 16 Sep 2021, EUR 175 million of a EUR 350 million project. What the rule says: equipment calls naming the hospital will follow. What happened: PET/CT and SPECT/CT call 29 Nov 2023, 804 days later ([TED 725037-2023](https://ted.europa.eu/en/notice/-/detail/725037-2023)); MRI and CT the next day ([727330-2023](https://ted.europa.eu/en/notice/-/detail/727330-2023)). 16 equipment calls after the sheet, none before.
2. **Lapland central hospital, Rovaniemi.** Saw: [NIB press release 26 Jun 2019](https://www.nib.int/news/nib-funds-the-expansion-of-central-hospital-in-finnish-lapland), EUR 69 million. Happened: pharmacy automation call 28 Aug 2020, 429 days later ([TED 402729-2020](https://ted.europa.eu/en/notice/-/detail/402729-2020)); operating tables 1 Sep 2020 ([408616-2020](https://ted.europa.eu/en/notice/-/detail/408616-2020)). 24 after, none before. The works call had been 301 days before the release.
3. **New hospital area Malmö, Skåne University Hospital.** Saw: [EIB sheet 20180825](https://www.eib.org/en/projects/all/20180825), 3 Oct 2019. Happened: washer-disinfectors 22 Mar 2021, 536 days later ([TED 140822-2021](https://ted.europa.eu/en/notice/-/detail/140822-2021)); angiography 5 May 2021 ([224356-2021](https://ted.europa.eu/en/notice/-/detail/224356-2021)). 12 after, none before.
4. **Bridge Hospital, Helsinki.** Saw: NIB release 31 Jan 2019, EUR 147 million. Happened: imaging suite and sliding-gantry CT call 4 Jun 2019, 124 days later ([TED 258352-2019](https://ted.europa.eu/en/notice/-/detail/258352-2019)); MRI 26 May 2021 ([263238-2021](https://ted.europa.eu/en/notice/-/detail/263238-2021)). 24 after, none before.
5. **The rare works case: Lahela campus, Tuusula.** Saw: [EIB sheet 20230578](https://www.eib.org/en/projects/all/20230578), 3 Jun 2024, naming three campuses; two were already tendered. Rule says: the third is still to come. Happened: life-cycle works call for Lahela 22 May 2025, 353 days later ([TED 330358-2025](https://ted.europa.eu/en/notice/-/detail/330358-2025)).
6. **Outside the Nordics.** New Children's Hospital, Dublin: [EIB sheet 20140107](https://www.eib.org/en/projects/all/20140107) 21 Sep 2017 → first call naming the hospital 25 Sep 2018 (+369 days, [TED 416503-2018](https://ted.europa.eu/en/notice/-/detail/416503-2018)), 13 after, none before. Grand Hôpital de Charleroi: [sheet 20150118](https://www.eib.org/en/projects/all/20150118) 29 Jan 2016 → structural works 7 Oct 2017 (+617, [TED 395233-2017](https://ted.europa.eu/en/notice/-/detail/395233-2017)) → two linear accelerators 13 Jun 2022 (+2,327, [314914-2022](https://ted.europa.eu/en/notice/-/detail/314914-2022)). Toruń regional hospital: [sheet 20150207](https://www.eib.org/en/projects/all/20150207) 20 Apr 2016 → equipment for the rebuilt hospital 7 Oct 2017 (+535, [TED 395521-2017](https://ted.europa.eu/en/notice/-/detail/395521-2017)).
7. **Counter-case, Gdańsk University Clinical Centre.** The EIB sheet (25 Sep 2018) names the hospital but not the building: works were 349 days before it and 7 of 9 equipment calls too. A sheet that names only the organisation is not a building signal; seven such sheets were kept out.

**Open predictions from lender signals (dated 28 Nov 2026, no outcome claimed).** Base rate to hold them against: hospitals 7 of 8 after an EIB sheet, 9 of 11 after a NIB release; schools and universities 3 of 10.

| Building | Signal | What the rule predicts | State on 28 Nov 2026 |
|---|---|---|---|
| Oulu University Hospital logistics and support centre with medical cyclotron | [NIB release 6 Nov 2026](https://www.nib.int/news/nib-and-wellbeing-services-county-of-north-ostrobothnia-agree-on-financing-for-oulu-university-hospital), EUR 63.5 million, ready by end 2030 | works call, then cyclotron, radiopharmacy, warehouse automation, kitchen and sterile-supply equipment | no tender naming the centre |
| Laakso joint hospital, Helsinki | [EIB 20220092](https://www.eib.org/en/projects/all/20220092), 29 Feb 2024, EUR 480 million of 975 million | the large calls: imaging, fixed equipment, monitoring, furniture, AV | two small calls so far (dose boxes Apr 2025, psychiatric beds Apr 2026) |
| OSAO vocational campus, Oulu | [EIB 20250489](https://www.eib.org/en/projects/all/20250489), 28 Apr 2026 | furniture, AV and workshop equipment | contractor calls out since Sep 2025; no equipment call |
| Lahela campus, Tuusula | EIB 20230578, 3 Jun 2024 | furniture, AV, kitchen equipment unless inside the life-cycle contract | works call May 2025; no fit-out call |
| Kuopio University Hospital, new heart centre and psychiatry | [NIB release 15 May 2024](https://www.nib.int/news/nib-continues-to-finance-healthcare-services-in-north-savo-finland), EUR 100 million | more fixed equipment and furniture | two calls in mid-2024, none since |
| Gällivare multi-activity centre | [EIB 20250653](https://www.eib.org/en/projects/all/20250653), 25 Feb 2026 | sports, pool, library, stage equipment, furniture | no fit-out call |
| Klaipėda University: lab and medical simulation centre | [EIB 20250500](https://www.eib.org/en/projects/all/20250500), 5 Mar 2026 | lab and simulation equipment | dormitory furniture already called 13 Oct 2026 (+222 days, in the pairs file) |
| University of Tartu, new academic and research buildings | [CEB page](https://coebank.org/en/project-financing/projects-approved-administrative-council/university-of-tartu/) archived 26 Nov 2024; NIB 9 Jun 2025 | works call, then lab equipment | only the architecture contest so far |
| University of Latvia, House of Health and House of Sports | [EIB 20230245](https://www.eib.org/en/projects/all/20230245), 29 Sep 2023 | House of Health works; equipment for both | House of Sports works called Sep 2023 |
| North Estonia Medical Centre psychiatric clinic, Tallinn | [CEB page](https://coebank.org/en/project-financing/projects-approved-administrative-council/psychiatric-clinic-estonia/) archived 19 Dec 2019 | equipment once a builder holds | works called three times since Nov 2020; no equipment |
| Cliniques universitaires Saint-Luc, Brussels, new tower | [EIB 20260570](https://www.eib.org/en/projects/all/20260570), 10 Nov 2026, EUR 297 million of 600 million | structural works call, then equipment | only a prior notice (Jul 2026) |

**Dead here:** Norway's KBN green list (an entry appears 3 to 11 months after the loan and carries no date; 11 of 19 works calls were before the loan). Denmark's KommuneKredit list is anonymised. Sweden's Kommuninvest pages could not be read from this box (9 of 97 reachable). Tender texts that quote the EIB: 8 in the whole Nordic region out of 1,670 on TED since 2023; outside the EU 1,033, but with zero lead because it is the tender itself. EBRD, KfW and World Bank: links only, no lead times measured.

## Research labs: the infrastructure grant is the instrument tender's early warning

Sub-study folder: `/bulk2/runs/prompthack-viran/work/w3-construction-money/grants/` (RESULT.md, 115 pairs, a watchlist of 33 live predictions). Idea: a lab instrument is paid for by a research-infrastructure grant, and the funder publishes the grant list. Rule: same organisation, and the later tender names the funded infrastructure or the instrument the grant text names. 104 pairs name the infrastructure or instrument; 11 match on the object only and are flagged.

![grant clock](/bulk2/runs/prompthack-viran/work/w3-construction-money/grants/img/grant_clock.png)

| Country and funder | Months from grant to the first tender (median; middle half) | How often a funded infrastructure reached a named tender | What the tender end is | Verdict |
|---|---|---|---|---|
| Finland: Research Council infrastructure decisions (open data on research.fi, 485 grants) → Hilma | 6.4 (4.8 to 10.0), n=32 | 10 of 19 (call decided Dec 2022); 3 of 10 after 12 months (call of Nov 2025) | 33 calls, 11 direct-award or prior notices, 4 awards, 3 market consultations | **WORKS** |
| Norway: Research Council infrastructure award lists → Doffin | 18.7 (13.9 to 24.7), n=14 | 14 of 38 | 26 calls, 1 market dialogue | **WORKS, slow** |
| Sweden: Research Council infrastructure decisions → TED | 7.0 (4.7 to 8.5), n=8 | 7 of 24 | calls | WORKS, small |
| Denmark: Novo Nordisk Foundation infrastructure grants and the ministry pool → TED | 4.7 (3.4 to 10.3), n=19 | 19 of 53 | 18 of 25 are direct-award or award notices: the supplier is often already chosen | WORKS, but often too late to compete |
| All four | 8.2 (4.7 to 13.6), n=73 | **53 of 144**, 1 tendered before the news | 77 calls, 26 direct awards, 7 awards, 5 prior notices | |

"None found" is a floor here too: purchases under the notice threshold never reach Hilma, Doffin or TED. Wrong order: 1 clear case in Finland (a direct-award notice 18 days before the decision, saying "if the funding is realised"), 1 in Denmark. Who else sees it: anyone, the day after the decision, but nobody joins it to tenders; the vendor who quoted for the grant application knows earlier.

![worked cases](/bulk2/runs/prompthack-viran/work/w3-construction-money/grants/img/worked_cases.png)

- **Tampere University, micro-CT.** What we saw: on 24 Nov 2025 the Research Council [announced](https://www.aka.fi/en/about-the-rcf/whats-new/press-releases/2025/significant-funding-package-by-research-council-of-finland-to-strengthen-regional-rd/) ten local infrastructures; [grant 373041](https://research.fi/en/results/funding/86344), EUR 1,309,227, describes X-ray microtomography. What we predicted: a micro-CT tender by the university between 18 Apr and 25 Sep 2026. What happened: call "Micro-CT system" on 7 Jul 2026, 225 days later ([Hilma](https://www.hankintailmoitukset.fi/fi/public/procedure/35113/enotice/53171/), [TED 467158-2026](https://ted.europa.eu/en/notice/-/detail/467158-2026)). The join is by instrument: the tender does not print the grant name.
- **NTNU, electron microscopes.** Saw: [the list of 22 funded infrastructures](https://www.khrono.no/har-fordelt-14-milliarder-her-er-lista-over-22-utvalgte/640216) on 10 Dec 2021, with the Norwegian Centre for Transmission Electron Microscopy II on it. Happened: call "Elektronmikroskop til NORTEM II" on 12 Jul 2022, 214 days later ([Doffin 2022-318725](https://doffin.no/notices/2022-318725)); then concrete works for the microscope annex 2 Jun 2024 ([Doffin](https://doffin.no/notices/2024-108203)) and shielding 20 Sep 2024 ([Doffin](https://doffin.no/notices/2024-113435)). Here the instrument was tendered before its room.
- **Karolinska Institutet, on-scalp MEG.** Saw: [decision list](https://www.vr.se/english/applying-for-funding/decisions/2021-06-07-grant-for-investment-in-existing-research-infrastructure.html) public 30 Jun 2021, grant 2021-00315, SEK 8,240,000. Predicted: a call between 19 Nov 2021 and 15 Mar 2022. Happened: call for an optically-pumped MEG instrument on 8 Mar 2022, 251 days later ([TED 121446-2022](https://ted.europa.eu/en/notice/-/detail/121446-2022)).
- **University of Southern Denmark, preclinical PET and 7 Tesla MR.** [Foundation news 9 Oct 2023](https://novonordiskfonden.dk/en/news/dkk-158-million-for-research-infrastructure-to-boost-danish-life-science-communities/), DKK 16,527,000 → call 28 days later, 6 Nov 2023 ([TED 673099-2023](https://ted.europa.eu/en/notice/-/detail/673099-2023)).

The predicted windows use the clock measured on all pairs including the case itself; no leave-one-out test was run.

**Live predictions (33 rows in `/bulk2/runs/prompthack-viran/work/w3-construction-money/grants/watchlist.csv`; picture `/bulk2/runs/prompthack-viran/work/w3-construction-money/grants/img/watchlist.png`).** Window = the day the grant became public plus the middle half of that country's clock.

| Organisation | Infrastructure | Amount | Public | Expected first tender |
|---|---|---|---|---|
| Tampere University | AI Factory | EUR 1,999,364 | 17 Nov 2026 | 11 Apr to 18 Sep 2027 |
| JAMK University of Applied Sciences | health and wellbeing research infrastructure | EUR 1,999,997 | 17 Nov 2026 | 11 Apr to 18 Sep 2027 |
| Tampere University | pilot line for sustainable polymer processing | EUR 1,795,161 | 17 Nov 2026 | 11 Apr to 18 Sep 2027 |
| Oulu University of Applied Sciences | Nuvelab test facility | EUR 1,399,923 | 17 Nov 2026 | 11 Apr to 18 Sep 2027 |
| Savonia with partners | Hearing Valley | EUR 1,253,909 | 17 Nov 2026 | 11 Apr to 18 Sep 2027 |
| University of Jyväskylä with partners | chemically-specific imaging | EUR 1.94 million in three grants | 17 Nov 2026 | 11 Apr to 18 Sep 2027 |
| NTNU as coordinator | NorFab IV B and three more | not stated | 24 Sep 2026 | 22 Nov 2027 to 16 Oct 2028 |
| Uppsala University | spatial molecular imaging | SEK 9.6 million | register date 4 Nov 2026 | 26 Mar to 20 Jul 2027 (rough: register date, not decision date) |
| Karolinska Institutet | deep visual proteomics | SEK 8.9 million | register date 4 Nov 2026 | 26 Mar to 20 Jul 2027 (rough) |
| Aarhus University and University of Copenhagen | national cryo-EM infrastructure, remaining purchases | DKK 215 million | 5 Oct 2026 | 15 Jan to 13 Aug 2027 |

Seven Finnish infrastructures of the Nov 2025 call are already past their window with no named tender: that is the miss rate at work (7 of 10 so far), not hidden.

**Dead here:** Germany's DFG major-instrument register (it shows the funding year only, so there is no dated signal); Sweden's Wallenberg equipment grants (no dated instrument-level list); "the tender names the funder" as a filter (true but visible only once the tender is out). Not tested: Business Finland, CORDIS, ESFRI roadmaps.

## The programme list: state hospital-building lists and grant ranking lists

Sub-study folder: `/bulk2/runs/prompthack-viran/work/w3-construction-money/progs/` (RESULT.md, 252 pairs of which 101 medical, two watchlists). Idea: before a public hospital can tender, a ministry puts the project on a list: a yearly building programme, a capital plan, or the ranking list of a grant round. The list is a free PDF that names the hospital, the project and the money. Rule: same hospital, and the later tender names the listed project or department.

![Poland grant list](/bulk2/runs/prompthack-viran/work/w3-construction-money/progs/img/06_poland_medical_fund.png)

![Bavaria list clock](/bulk2/runs/prompthack-viran/work/w3-construction-money/progs/img/01_bavaria_clock.png)

| List → tender | How early (median; middle half) | How often right | Verdict |
|---|---|---|---|
| **Poland: Medical Fund ranking list for emergency departments (19 Sep 2023) → first equipment call naming the department** (TED) | **7.9 months** (241 days; 169 to 391; shortest 29, longest 758) | **71 of 110 funded hospitals**, 0 before the list; 52 of 110 within a year. Same list, not funded: **5 of 32** (1 of 32 within a year) | **WORKS, and it has a control group** |
| Same list, TED plus the national bulletin (purchases under the EU threshold) | 8.6 months (262 days; 176 to 542) | 85 of 152 funded; within a year 57 of 152 funded against 7 of 52 not funded | WORKS, smaller gap |
| Same list → building-works notice for the department (national bulletin; not in the pairs file) | 9.3 months (283 days; 216 to 408) | 81 of 152. Year before the list 6 of 152, year after 52. Not funded: 3 and 3 of 52 | **WORKS** |
| Poland: strategic-project lists (psychiatry 1 Jul 2025, oncology 1 Oct 2025) → first call naming the project | psychiatry 337 days (n=20), oncology 311 (n=6); lists are only 17 and 14 months old | 26 of 73 so far; 25 after the list, 2 before | WORKS, early days; 47 open |
| **Bavaria: project first named in the yearly hospital building list as a commitment for a later year → first works call** | **28 months** (849 days; 394 to 1,178; shortest 86, longest 1,903) | order right **21 of 21**; found for 21 of 51 so far (13 of the 23 listed 2018 to 2021) | **WORKS** |
| Bavaria: same list → first medical-equipment call | 68 months (2,056 days; 1,041 to 2,354) | 5 of 5 in order; found for 4 of 23 listed 2018 to 2021 | WORKS, 5 cases |
| Bavaria: first works call → first medical-equipment call | 23.5 months (716 days; 528 to 888) | 9 of 9 in order | WORKS, 9 cases |
| Baden-Württemberg and Lower Saxony lists → medical-equipment call | 71 to 874 days | 9 of 9 list first | WORKS, 9 cases |
| Baden-Württemberg and Lower Saxony lists → works call | 294 and 349 days when the list is first | list first 16 of 32, tender first 16 of 32 | WEAK: a coin flip |
| Ireland: project row in the yearly HSE Capital Plan → works call | 19 months (590 days; 205 to 1,001) when the plan is first | plan first for 37 of 55 calls; 18 already out | WEAK |
| Bavaria: list → design-team call or medical-technology planner call | none: they come first | 44 of 53 calls came before the list (design median 875 days before, planner 742) | **DEAD** |
| Ireland: the stage label in the plan ("Tender") as a clock | none | said "Tender" before the call for 5 of 53 projects; for 17 it said so only after the call was out | **DEAD** |
| Ireland: plan row → medical-equipment tender | none | equipment tenders do not name the building project | **DEAD** |

What this means. The Polish result is the cleanest test in this lane, because the same list names hospitals that got the money and hospitals that did not: 65% of the funded ones tendered equipment for the department afterwards and 16% of the unfunded ones did, and nobody tendered before the list. A grant ranking list is a to-buy list with a date on it. The Bavarian list is slower but longer: it tells a builder two years ahead and an equipment supplier five years ahead, and in 21 cases it was never wrong about the order. It also shows where a list is the wrong tool: the designers and the medical-technology planner are hired about two years before the project reaches the list, so for them the designer notices are the signal, not the list.

![three projects as timelines](/bulk2/runs/prompthack-viran/work/w3-construction-money/progs/img/02_worked_cases.png)

Worked cases.

1. **Klinikum Nürnberg Süd, parent-and-child centre (Germany).** What we saw: the project named in the Bavarian list of [19 Jun 2019](https://www.verkuendung-bayern.de/baymbl/2019-228/). What the rule says: works call 13 to 39 months later, medical equipment 3 to 6.5 years later. What happened: design team [306120-2019](https://ted.europa.eu/en/notice/-/detail/306120-2019) 13 days later; works call [287807-2022](https://ted.europa.eu/en/notice/-/detail/287807-2022) after 1,076 days; medical-equipment call [72725-2025](https://ted.europa.eu/en/notice/-/detail/72725-2025) after 2,056 days; furniture [182126-2026](https://ted.europa.eu/en/notice/-/detail/182126-2026).
2. **Września county hospital, emergency department (Poland).** What we saw: the hospital on the funded part of the [ranking list of 19 Sep 2023](https://www.gov.pl/attachment/ad7f2fed-db84-4645-90b9-e1f53430fbc2). What the rule says: an equipment call for the department within about 8 months. What happened: X-ray call [773646-2023](https://ted.europa.eu/en/notice/-/detail/773646-2023) after 92 days, works call [112499-2024](https://ted.europa.eu/en/notice/-/detail/112499-2024) after 157 days.
3. **Poznań university hospital, "OnkoPlus" oncology centre with nuclear medicine (Poland).** What we saw: the project on the [oncology list of 1 Oct 2025](https://www.gov.pl/attachment/9be15ee4-8f22-49fe-9dc6-ee57f63cfd79). What the rule says: a call whose title repeats the project title; with nuclear medicine in the title, imaging equipment. What happened: PET/CT scanner call [606574-2026](https://ted.europa.eu/en/notice/-/detail/606574-2026) after 337 days, the title ending with the project name.
4. **GRN-Klinik Sinsheim (Baden-Württemberg).** Ministry list of 18 Apr 2023 → works call [489453-2023](https://ted.europa.eu/en/notice/-/detail/489453-2023) after 115 days → medical-technology call [363741-2024](https://ted.europa.eu/en/notice/-/detail/363741-2024) after 428 days.
5. **Klinikum Altmühlfranken, Weißenburg (Bavaria).** List of 19 Jun 2019 → medical-technology planner [220091-2020](https://ted.europa.eu/en/notice/-/detail/220091-2020) after 328 days → works [755394-2023](https://ted.europa.eu/en/notice/-/detail/755394-2023) after 1,638 days → equipment [789919-2025](https://ted.europa.eu/en/notice/-/detail/789919-2025) after 2,354 days.
6. **Klinikum Ansbach (Bavaria).** List of 15 Jul 2020 → works [629081-2021](https://ted.europa.eu/en/notice/-/detail/629081-2021) after 513 days → equipment [305449-2023](https://ted.europa.eu/en/notice/-/detail/305449-2023) after 1,041 days.

These rules were read off the past and then checked on the same past, except in Poland, where the unfunded hospitals are a real comparison. The forward test is the watchlist: Bavarian projects first listed in 2024 to 2026 (works call expected 394 to 1,178 days after the list date) and 47 Polish strategic projects with no named call yet (33 psychiatry, 14 oncology; both lists are now inside the window in which the others called). Pictures and rows: `/bulk2/runs/prompthack-viran/work/w3-construction-money/progs/img/05_live_watchlist.png`, `/bulk2/runs/prompthack-viran/work/w3-construction-money/progs/data/pl_pairs.json` (key "watch"), and the watchlist tables in `/bulk2/runs/prompthack-viran/work/w3-construction-money/progs/RESULT.md`. Also: `/bulk2/runs/prompthack-viran/work/w3-construction-money/progs/img/07_poland_works_bulletin.png` (works notices before and after the list), `/bulk2/runs/prompthack-viran/work/w3-construction-money/progs/img/04_order_check.png`, `/bulk2/runs/prompthack-viran/work/w3-construction-money/progs/img/03_ireland_plan_to_works_call.png`.

Limits of this part: the Bavarian back-search covers 60 of 123 listed projects; the Polish bulletin pairs (works and under-threshold equipment) are counted here but are not in the pairs file; hospital names were matched by text, so "not found" can be a missed name; other German states, Austria, Czechia, the Netherlands and Denmark were not tested. A commercial tender archive with full Polish bulletin history and clean buyer IDs would close the name-matching gap.

## Germany: the hospital hires its medical-technology planner (new idea, measured on TED)

German hospitals do not write their own equipment lists for a new building. They tender a specialist planner ("Fachplanung Medizintechnik", fee group 7 of the German fee scale), and that firm writes every equipment specification. The planner call is a services notice (CPV 71) that names the building. **The planner being hired is the earliest dated proof that an equipment list will be tendered, and the award notice names the firm that will write it.**

Rule in one sentence: a call for a medical-technology planner that names a building is followed by medical-equipment calls from the same hospital naming the same building.

Source: TED search API, full text `Medizintechnikplanung`, `"Fachplanung Medizintechnik"` and 10 similar terms with CPV 71, 2015 onward (script `/bulk2/runs/prompthack-viran/work/w3-construction-money/scripts/planner_pull.py`): 1,298 notices, 769 of them calls. 83 calls up to mid-2025 have medical-technology planning in the title (66 buyers). For each buyer we pulled every later supply call with a medical CPV (33) and kept a pair only when the full text of both notices names the same project (`planner_chain.py`, `planner_verify.py`, then read by hand).

- **How often right:** of 46 building-specific planner calls from 2016 to 2022 (old enough to judge; 4 framework agreements left out), **11 had a later equipment call on TED naming the same project (24%)**. This is a floor: 7 of the 46 hospitals have no medical supply notice on TED at all and 12 more have five or fewer (church and private hospitals buy outside TED), and an equipment call that does not repeat the project's words is not counted.
- **How early:** planner call to first equipment call, **median 1125 days (37 months)**, middle half 874 to 1263, shortest 301, longest 1706 (n=12 projects, 32 pairs).
- **False alarms:** 6 candidate pairs were thrown out by hand: the same hospital bought the same kind of device for a different building (Düsseldorf: planner for one new building, equipment calls for another), or the project word was missing from the supply notice. So 6 of 18 candidate projects failed the name check: a join on "same hospital later bought medical equipment" alone would be wrong for a third of them.
- **Who else sees it:** anyone can read TED, but the notice is a planning service; a medical-equipment alert (CPV 33) never fires on it. We found no product that uses it.
- **What a supplier does:** two things. Put the building on the forecast with a window of about 2.5 to 3.5 years after the planner call (the middle half; 4.5 years at the longest). And read the planner's award notice: it names the firm that will write the specifications. For the new Heidekreis hospital the [award notice](https://ted.europa.eu/en/notice/-/detail/381016-2021) names SANA-Medizintechnisches Servicezentrum GmbH; for Ortenau's Agenda 2030 the [award notice](https://ted.europa.eu/en/notice/-/detail/310858-2021) names Hospitaltechnik Planungsgesellschaft mbH. A supplier who wants to be in the specification talks to that firm, not to the hospital's purchasing desk.

| building | planner call | first equipment call naming it | days | equipment calls found |
|---|---|---|---|---|
| Hybrid operating rooms, Carl-Thiem-Klinikum Cottbus | [2016-12-03](https://ted.europa.eu/en/notice/-/detail/426586-2016) | [2019-07-02](https://ted.europa.eu/en/notice/-/detail/305030-2019) H65/M/1 | 941 | 1 |
| Bone-marrow transplant centre extension, University Hospital Münster | [2017-02-04](https://ted.europa.eu/en/notice/-/detail/44782-2017) | [2019-12-18](https://ted.europa.eu/en/notice/-/detail/599111-2019) Universitätsklinikum Münster — Gebäude 7610 — Knochenmarktransplantati | 1047 | 1 |
| Extension and restructuring of the operating department, Klinikum Osnabrück | [2017-05-27](https://ted.europa.eu/en/notice/-/detail/201761-2017) | [2018-10-19](https://ted.europa.eu/en/notice/-/detail/458043-2018) Erw. u. Neustrukturierung OP, ITS, ZSVA – Wandversorgungseinheiten | 510 | 7 |
| New building parts 1A and 1B (phase 1, north), Klinikum Traunstein | [2017-11-24](https://ted.europa.eu/en/notice/-/detail/471028-2017) | [2021-04-02](https://ted.europa.eu/en/notice/-/detail/163185-2021) Klinikum Traunstein, BA 1 Neubau Nord, Stahlblechmöbel | 1225 | 1 |
| New building A5 (second construction phase), University Hospital Jena | [2018-11-15](https://ted.europa.eu/en/notice/-/detail/503814-2018) | [2022-03-02](https://ted.europa.eu/en/notice/-/detail/111070-2022) Patientenmonitoring OP/ITS/IMC - Erweiterung A5 / Erneuerung-Ergänzung | 1203 | 2 |
| Vocational school "Alexander Schmorell" extension, Rostock | [2020-08-19](https://ted.europa.eu/en/notice/-/detail/390221-2020) | [2022-06-22](https://ted.europa.eu/en/notice/-/detail/334633-2022) Erweiterung der Beruflichen Schule "A. Schmorell", Schleswiger Str. 5, | 672 | 2 |
| New hospital building Achern (Agenda 2030), Ortenau Klinikum | [2020-12-09](https://ted.europa.eu/en/notice/-/detail/593610-2020) | [2024-09-02](https://ted.europa.eu/en/notice/-/detail/525561-2024) Ortenau Klinikum Achern - Neubau Klinikgebäude 81022 (AC 20-30), VE515 | 1363 | 5 |
| New Heidekreis hospital, Bad Fallingbostel | [2021-01-04](https://ted.europa.eu/en/notice/-/detail/1072-2021) | [2025-05-13](https://ted.europa.eu/en/notice/-/detail/305159-2025) Neubau GESAMTKLINIKUM Heidekreis in Bad Fallingbostel - Patientenhebes | 1590 | 3 |
| New Mindelheim hospital, Klinikverbund Allgäu | [2021-04-23](https://ted.europa.eu/en/notice/-/detail/202714-2021) | [2025-12-24](https://ted.europa.eu/en/notice/-/detail/860682-2025) Med. Großgeräte | 1706 | 1 |
| New heart centre, University Hospital Bonn | [2022-06-03](https://ted.europa.eu/en/notice/-/detail/300266-2022) | [2023-03-31](https://ted.europa.eu/en/notice/-/detail/191544-2023) Neubau Herzzentrum HM - medizinische Funktionsschrankanlagen | 301 | 4 |
| Nuclear medicine centralisation in Haus 3, University Hospital Leipzig | [2022-07-20](https://ted.europa.eu/en/notice/-/detail/395004-2022) | [2025-12-01](https://ted.europa.eu/en/notice/-/detail/793467-2025) Lieferung, Montage und Integration Radiopharmazeutischer Anlagen am Un | 1230 | 1 |
| Extension building, Klinikum Bad Salzungen | [2023-05-19](https://ted.europa.eu/en/notice/-/detail/296963-2023) | [2026-01-08](https://ted.europa.eu/en/notice/-/detail/10145-2026) Medizinische Geräte und Mobiliar | 965 | 4 |

**Worked case: the new Heidekreis hospital, Bad Fallingbostel.** Saw: 4 January 2021, [call for the medical-technology planner, all phases, "for the new building of the Heidekreis-Klinikum"](https://ted.europa.eu/en/notice/-/detail/1072-2021); 27 July 2021, award to the planning firm. Predicted: equipment calls naming the new hospital about 2.5 to 4.5 years later. Happened: [patient lifting systems 13 May 2025](https://ted.europa.eu/en/notice/-/detail/305159-2025) (+1,590 days), [bedpan washers 5 June 2025](https://ted.europa.eu/en/notice/-/detail/364083-2025) (+1,613), [two angiography systems 18 September 2025](https://ted.europa.eu/en/notice/-/detail/610859-2025) (+1,718).

**Worked case: Ortenau Klinikum, new hospital building in Achern.** Saw: 9 December 2020, [planner call "Agenda 2030, medical-technology planning"](https://ted.europa.eu/en/notice/-/detail/593610-2020). Happened: in September 2024 five calls in three weeks, each titled with the Achern new building and cost group 474 (medical equipment): [supply units](https://ted.europa.eu/en/notice/-/detail/525561-2024), [angiography system](https://ted.europa.eu/en/notice/-/detail/551060-2024), [operating lights](https://ted.europa.eu/en/notice/-/detail/551351-2024), [operating tables](https://ted.europa.eu/en/notice/-/detail/581432-2024), [cabinets and worktops](https://ted.europa.eu/en/notice/-/detail/582085-2024) (+1,363 to +1,388 days).

**Open predictions (planner called, no equipment call naming the building yet):** new women's clinic of Evangelisches Krankenhaus Oldenburg ([4 October 2023](https://ted.europa.eu/en/notice/-/detail/596860-2023)), construction stage 2 of Universitätsmedizin Göttingen ([8 May 2024](https://ted.europa.eu/en/notice/-/detail/273672-2024)), new ward building of Thüringen-Klinik Saalfeld ([1 July 2024](https://ted.europa.eu/en/notice/-/detail/390283-2024)), the new hospital in Lübbecker Land of Mühlenkreiskliniken ([12 July 2024](https://ted.europa.eu/en/notice/-/detail/419791-2024)), second phase of the pathology centre at Universitätsklinikum Münster ([25 November 2024](https://ted.europa.eu/en/notice/-/detail/718093-2024)). By the measured clock their equipment calls fall about 2.5 to 3.5 years after each date (4.5 at the longest).

Not done: the same test for laboratory planners (170 calls with lab planning in the title were found; the buyer is usually a state building office and the equipment buyer a university, so the join needs more work), and the same idea in other languages. Where paid data would do better: the planning firms' reference lists and commercial project databases show which planner works on which hospital without waiting for an award notice.

![planner to equipment](/bulk2/runs/prompthack-viran/work/w3-construction-money/img/planner_ladder.png)

Picture: `/bulk2/runs/prompthack-viran/work/w3-construction-money/img/planner_ladder.png`

## The specialist planner beyond hospitals: labs, theatres and kitchens (Germany and nine more countries)

Sub-study folder: `/bulk2/runs/prompthack-viran/work/w3-construction-money/planners/` (RESULT.md, 152 pairs on 72 buildings in 10 countries, a table of 70 planning firms, 54 open predictions). Same idea as the hospital planner above, for every trade a fit-out supplier cares about: the owner tenders a specialist planner by name, as an engineering service, years before the fit-out is bought.

![The planner's clock](/bulk2/runs/prompthack-viran/work/w3-construction-money/planners/img/planner_clock.png)

| Trade and country | Building-specific planner calls 2017 to 2022 | Followed by a named fit-out call on TED | Months to the first fit-out call (median; middle half) | Wrong order | Verdict |
|---|---|---|---|---|---|
| Lab planner, Germany | 63 | 20 (32%) | 42 (36 to 56); shortest 25 | 0 | **WORKS** |
| Stage-technology planner, Germany | 17 | 9 (53%) | 17 (15 to 33) | 0 | **WORKS, best hit rate** |
| Kitchen planner, Germany | 57 | 10 (18%) | 34 (23 to 45) | 1 | WORKS, low hit rate |
| Furnishing planner, Germany | 11 | 3 | 40 (4 buildings) | 0 | WEAK, too few |
| Media and AV planner, Germany | 14 | 1 | 11 and 49 | 0 | WEAK: AV is bought under the EU threshold or inside the electrical contract |
| Medical-technology planner, Austria | 5 | 2 | 16 and 31 | 0 | WEAK, two buildings |
| Denmark, Spain, Ireland, Netherlands, Switzerland, France | single cases | | 24 to 89 | 0 | cases only |
| Poland, Czechia, Italy, Sweden, Norway, Belgium | role not tendered on its own | | | | DEAD as a feed: the role sits inside the building design contract, a framework or the owner's own staff |

All shares are floors: fit-out under the EU threshold, inside a general contractor's contract or under a title without the building name is not counted. Seven automatic lab matches were thrown out by the name check (for example a fit-out call for the neighbouring building on the same campus).

**Who writes the specification.** For 54 of the 72 buildings the planner's award notice was found, and 52 name the winning firm. It is public a median 144 days after the planner call and, in all 51 buildings where both dates exist, before the first fit-out call, by a median 858 days (28 months). Seventy planning firms appear; 13 won two or more of the contracts. Stage planning sits with very few firms, lab planning with about ten, kitchen planning with many small offices. The firm table is Appendix A of the sub-study's RESULT.md.

![Twelve chains](/bulk2/runs/prompthack-viran/work/w3-construction-money/planners/img/planner_ladder.png)

**Worked cases** (both ends checked 28 Nov 2026; the windows use the clock that includes these buildings, so they illustrate the rule, they do not test it):

- **Biotech centre of a Leibniz institute, Jena (lab).** What we saw: lab planner call 6 Apr 2017 ([128459-2017](https://ted.europa.eu/en/notice/-/detail/128459-2017)); award 26 Sep 2017 names HI Bauprojekt GmbH ([377358-2017](https://ted.europa.eu/en/notice/-/detail/377358-2017)). What the rule says: lab fit-out calls from April 2020. What happened: lab fit-out call 24 Apr 2019, 748 days later and earlier than the window ([191242-2019](https://ted.europa.eu/en/notice/-/detail/191242-2019)); autoclaves and safety cabinets 30 Jul 2021 ([385849-2021](https://ted.europa.eu/en/notice/-/detail/385849-2021), [385903-2021](https://ted.europa.eu/en/notice/-/detail/385903-2021)).
- **Mainfranken Theater, Würzburg (stage).** Saw: stage-technology planner call 1 Mar 2017 ([76865-2017](https://ted.europa.eu/en/notice/-/detail/76865-2017)); award 28 Jul 2017 ([295321-2017](https://ted.europa.eu/en/notice/-/detail/295321-2017)). Rule says: stage lots between May 2018 and Dec 2019. Happened: stage machinery 1 Aug 2019, 883 days later ([360965-2019](https://ted.europa.eu/en/notice/-/detail/360965-2019)), stage lighting 26 Aug 2019 ([399814-2019](https://ted.europa.eu/en/notice/-/detail/399814-2019)), audio and video 30 Oct 2019 ([512326-2019](https://ted.europa.eu/en/notice/-/detail/512326-2019)).
- **Klinikum Deggendorf, central kitchen.** Saw: kitchen planner call 16 Jan 2018 ([18372-2018](https://ted.europa.eu/en/notice/-/detail/18372-2018)); award 22 Sep 2018 names GIEL Planungsgesellschaft mbH ([414672-2018](https://ted.europa.eu/en/notice/-/detail/414672-2018)). Rule says: kitchen equipment between Dec 2019 and Oct 2021. Happened: food-regeneration equipment 7 Aug 2020, 934 days later ([369414-2020](https://ted.europa.eu/en/notice/-/detail/369414-2020)); cooking equipment 26 Aug 2022 ([462850-2022](https://ted.europa.eu/en/notice/-/detail/462850-2022)); dishwashing 5 May 2023 ([268527-2023](https://ted.europa.eu/en/notice/-/detail/268527-2023)). One planner call opened almost three years of purchases.
- **Klinikum Schärding, Austria (medical technology).** Saw: planner call 29 Aug 2022 ([469318-2022](https://ted.europa.eu/en/notice/-/detail/469318-2022)); award 28 Dec 2022 names MTP Medizintechnik Planungs GmbH ([732241-2022](https://ted.europa.eu/en/notice/-/detail/732241-2022)). Rule says, with the German hospital clock: first equipment call from Jan 2025. Happened: supply units and operating lights 22 Dec 2023, 480 days later ([784487-2023](https://ted.europa.eu/en/notice/-/detail/784487-2023)). The rule held; the German clock was too slow for an extension project.
- **Canton of Lucerne offices, Switzerland (AV and furniture).** Saw: AV planner call 2 Mar 2023 ([127839-2023](https://ted.europa.eu/en/notice/-/detail/127839-2023)) and office planner call 9 Jun 2023 ([345778-2023](https://ted.europa.eu/en/notice/-/detail/345778-2023)). Happened: AV call 10 Mar 2025, 739 days later ([154943-2025](https://ted.europa.eu/en/notice/-/detail/154943-2025)); furniture 27 May 2025, 718 days later ([340441-2025](https://ted.europa.eu/en/notice/-/detail/340441-2025)).
- **University lab building in Jena (instruments).** The chain reaches instruments, not only furniture: 14 instrument lots (rotary evaporators, glove boxes, potentiostats, ultrapure water) were published about 1,560 days after the lab-planner call (cases PLN0021 to PLN0037 in the pairs file).
- **Finland, one more for the section above.** Sairila school home, Mikkeli: kitchen designer tendered 2 May 2019 ([notice](https://www.hankintailmoitukset.fi/fi/public/procurement/18721/notice/21785/overview)) → kitchen equipment call 7 Nov 2019, 189 days later ([notice](https://www.hankintailmoitukset.fi/fi/public/procurement/27706/notice/34532/overview)).

**Open predictions.** 54 specialist-planner calls from 2023 to 2026 have no fit-out call yet: 28 are inside their window today, 23 not yet, 3 overdue (all theatres; the longest stage case measured took 77 months). The planning firm is already public for 28 of them. Full list with links: Appendix B of `/bulk2/runs/prompthack-viran/work/w3-construction-money/planners/RESULT.md` and `/bulk2/runs/prompthack-viran/work/w3-construction-money/planners/data/open_windows.json`.

Limits of this part: the local TED copy holds almost no German supply notices before 2021, and only the lab trade got a second, full-text pass (it added 4 buildings and 20 pairs), so kitchen, stage, AV and furnishing shares are more understated than the lab share. Every non-German row is one or two buildings.

## Building life stories, every dated step linked

Each step below is a public notice re-read live on 28 Nov 2026. Pictures are in `/bulk2/runs/prompthack-viran/work/w3-construction-money/img/story_*.png`.

### Lapland central hospital extension, Rovaniemi

The hospital district of Lapland extended its central hospital in Rovaniemi. **What we saw:** on 11 Dec 2018 the district published a call for lenders to finance the investment. A buyer does not shop for a loan for a building it is not going to build. **What happened:** the alliance works call came 23 days later, the first equipment notice (instrument washers) 15 months after the loan call, operating tables at 16 months, lab cabinets at 24 months, loose furniture at 30 months. 31 medical-equipment notices carry the project name.

![Lapland central hospital extension, Rovaniemi](/bulk2/runs/prompthack-viran/work/w3-construction-money/img/story_lapland.png)

| Date | Step | Months from first trace | Source |
|---|---|---|---|
| 2018-10-12 | Request for information: parking house and laundry | 0 | [Hilma: Tietopyyntö: Lapin keskussairaalan pysäköintitalon ja pesulan rakentam](https://www.hankintailmoitukset.fi/fi/public/procurement/10342/notice/11860/overview) |
| 2018-12-11 | Lenders asked to bid: financing for the investment | 2 | [Hilma: Lapin keskussairaalan laajennushanke, investointihankkeen rahoituksen ](https://www.hankintailmoitukset.fi/fi/public/procurement/12691/notice/14510/overview) |
| 2019-01-02 | Acoustic designer tendered | 3 | [Hilma: Lapin keskussairaalan laajennushanke, akustiikkasuunnittelu](https://www.hankintailmoitukset.fi/fi/public/procurement/12824/notice/14662/overview) |
| 2019-01-03 | Works: alliance contract for the extension | 3 | [Hilma:  Lapin keskussairaalan laajennushanke, allianssiurakka](https://www.hankintailmoitukset.fi/fi/public/procurement/12780/notice/14608/overview) |
| 2019-03-12 | Works: parking house, turnkey | 5 | [Hilma: Lapin keskussairaalan laajennushanke / Pysäköintitalo KVR-urakkana](https://www.hankintailmoitukset.fi/fi/public/procurement/13582/notice/18758/overview) |
| 2019-04-12 | Site supervision tendered | 6 | [Hilma: Lapin keskussairaalan laajennushanke / Työmaavalvontatyöt](https://www.hankintailmoitukset.fi/fi/public/procurement/17892/notice/20726/overview) |
| 2020-03-19 | Instrument washers and disinfectors, prior notice | 17 | [Hilma: Lapin keskussairaalan laajennushanke / Välinehuollon istrumenttienpesu](https://www.hankintailmoitukset.fi/fi/public/procurement/33010/notice/41848/overview) |
| 2020-03-22 | Pharmacy picking automation, prior notice | 17 | [Hilma: ENNAKKOTIETOILMOITUS: Lapin keskussairaalan laajennushanke / Sairaala-](https://www.hankintailmoitukset.fi/fi/public/procurement/33225/notice/42164/overview) |
| 2020-04-22 | Operating tables, prior notice | 18 | [Hilma: ENNAKKOTIETOILMOITUS: Lapin keskussairaalan laajennushanke / Leikkaust](https://www.hankintailmoitukset.fi/fi/public/procurement/34744/notice/44512/overview) |
| 2020-12-11 | Biosafety cabinets and fume cupboards, prior notice | 26 | [Hilma: Lapin keskussairaalan laajennushanke / Biologiset suojakaapit ja vetok](https://www.hankintailmoitukset.fi/fi/public/procurement/44816/notice/60106/overview) |
| 2021-06-25 | Loose furniture, prior notice | 32 | [Hilma: ENNAKKOTIETOILMOITUS: Lapin keskussairaalan laajennushanke / Irtokalus](https://www.hankintailmoitukset.fi/fi/public/procurement/55604/notice/77623/overview) |
| 2022-01-21 | Office and waiting-area furniture, prior notice | 39 | [Hilma: ENNAKKOTIETOILMOITUS: Lapin keskussairaalan laajennushanke / Toimistok](https://www.hankintailmoitukset.fi/fi/public/procurement/63849/notice/90800/overview) |

The loan call is not early against the works call (three weeks), but it is 15 to 30 months early against every equipment call, and it is a harder commitment than a design notice: the money is being arranged.

### Karhula school centre, Kotka

A new school centre for about 1,000 pupils in Kotka. **What we saw:** an architecture contest notice on 25 Feb 2022. **What we would have predicted** from the contest clock: works call in 14 to 22 months, fit-out a year after that. **What happened:** the main contract was tendered 35 months after the contest (slower than the median; the design was tendered in two more rounds first), and the kitchen machines, equipment and furniture call came 12 months after the main contract, from the city's catering company rather than the city.

![Karhula school centre, Kotka](/bulk2/runs/prompthack-viran/work/w3-construction-money/img/story_karhula.png)

| Date | Step | Months from first trace | Source |
|---|---|---|---|
| 2022-02-25 | Architecture contest announced | 0 | [Hilma: Arkkitehtuurikilpailu Karhulan keskustaan rakennettavan koulukeskuksen](https://www.hankintailmoitukset.fi/fi/public/procurement/64413/notice/91623/overview) |
| 2023-04-01 | Main and architect design, prior notice | 13 | [Hilma: Karhulan koulukeskuksen pää- ja arkkitehtisuunnittelu](https://www.hankintailmoitukset.fi/fi/public/procurement/85541/notice/124614/overview) |
| 2023-11-03 | Structural, HVAC and electrical designers tendered | 20 | [Hilma: Karhulan koulukeskuksen rakenne-, LVIA- ja sähkösuunnittelu, Kotka](https://www.hankintailmoitukset.fi/fi/public/procedure/1287/enotice/1443/) |
| 2024-06-13 | Works: surrounding streets and pipes | 28 | [Hilma: Karhulan koulukeskuksen ympäröivän infran saneeraus](https://www.hankintailmoitukset.fi/fi/public/procurement/100755/notice/147222/overview) |
| 2024-10-20 | Sports hall design tendered | 32 | [Hilma: Karhulan koulukeskuksen liikuntahallin kokonaissuunnittelu](https://www.hankintailmoitukset.fi/fi/public/procedure/11069/enotice/15662/) |
| 2025-01-22 | Works: main contract (with electrical and HVAC contracts the same day) | 35 | [Hilma: Karhulan Koulukeskus, pääurakka](https://www.hankintailmoitukset.fi/fi/public/procedure/13386/enotice/19438/) |
| 2026-02-01 | Works: sports hall contracts | 47 | [Hilma: Karhulan Koulukeskuksen liikuntahalli, LVIA-urakka](https://www.hankintailmoitukset.fi/fi/public/procedure/26393/enotice/39644/) |
| 2026-02-06 | Kitchen machines, equipment and furniture for the school centre | 47 | [Hilma: Palvelukeittiön koneet ja laitteet  sekä kalusteet Karhulan koulukesku](https://www.hankintailmoitukset.fi/fi/public/procedure/26786/enotice/40170/) |

Lesson: the fit-out buyer is not always the building's owner. Here the kitchen came from the municipal catering company, so a watch on the city alone would have missed it; the building name in the title caught it.

### Alakylä school renovation and extension, Seinäjoki

A school renovation and extension in Seinäjoki. **What we saw:** the architect tendered on 4 Feb 2025 and the engineers five weeks later. **Predicted:** works call about 14 months later (school median), furniture call about 12 months after the works call. **What happened:** works call 11 months later (16 Jan 2026), a furniture request for information 8 months after that and the furniture call on 6 Nov 2026, 21 months after the first trace.

![Alakylä school renovation and extension, Seinäjoki](/bulk2/runs/prompthack-viran/work/w3-construction-money/img/story_alakyla.png)

| Date | Step | Months from first trace | Source |
|---|---|---|---|
| 2025-02-04 | Architect and main designer tendered | 0 | [Hilma: Alakylän koulu ARK ja PS suunnittelu](https://www.hankintailmoitukset.fi/fi/public/procurement/105502/notice/153240/overview) |
| 2025-03-14 | HVAC, electrical and structural designers tendered | 1 | [Hilma: Alakylän koulu, LVIA suunnittelu](https://www.hankintailmoitukset.fi/fi/public/procurement/106898/notice/154999/overview) |
| 2026-01-16 | Works: main building contract (with four trade contracts) | 11 | [Hilma: Alakylän koulun peruskorjaus ja laajennus, RAKENNUSURAKKA pääurakkana](https://www.hankintailmoitukset.fi/fi/public/procedure/25478/enotice/38196/) |
| 2026-05-15 | Works: main contract tendered again | 15 | [Hilma: Alakylän koulun peruskorjaus ja laajennus, RAKENNUSURAKKA pääurakkana](https://www.hankintailmoitukset.fi/fi/public/procedure/25478/enotice/48954/) |
| 2026-09-16 | Loose furniture: request for information | 19 | [Hilma: TIETOPYYNTÖ: Alakylän koulun irtokalusteet 26086](https://www.hankintailmoitukset.fi/fi/public/procedure/37322/enotice/57241/) |
| 2026-11-06 | Loose furniture: call for tenders | 21 | [Hilma: 26068 Alakylän koulun irtokalusteet](https://www.hankintailmoitukset.fi/fi/public/procedure/39822/enotice/61411/) |

This is the whole chain inside two years, and the furniture call is three weeks old today. A furniture supplier who read the architect notice had 19 months of warning before the request for information.

### Kotka campus of the South-Eastern Finland University of Applied Sciences

A new campus for a university of applied sciences in Kotka, owned by a campus property company and used by the university. **What we saw:** the architect tendered on 5 Oct 2018, eight more design lots on 8 Apr 2019. **Predicted** from the university clock: works call 9 to 14 months after the design team, fit-out about three years after the works call. **What happened:** the works call took 30 months (2 Apr 2021, and the main contract was tendered again in June). The first fit-out call was medical: ceiling supply units, care pillars and patient panels for the nursing-teaching wards on 11 Apr 2023, 24 months after the works call. Gym equipment and library shelving followed.

![Kotka campus of the South-Eastern Finland University of Applied Sciences](/bulk2/runs/prompthack-viran/work/w3-construction-money/img/story_kotkacampus.png)

| Date | Step | Months from first trace | Source |
|---|---|---|---|
| 2018-10-05 | Architect tendered by the campus property company | 0 | [Hilma: Arkkitehtisuunnittelu, Kotkan kampushanke](https://www.hankintailmoitukset.fi/fi/public/procurement/9028/notice/11404/overview) |
| 2019-04-08 | HVAC designer tendered (with seven other design lots) | 6 | [Hilma: LVIA-suunnittelu, Kotkan kampushanke](https://www.hankintailmoitukset.fi/fi/public/procurement/16336/notice/20358/overview) |
| 2020-01-17 | Clean-construction designer tendered | 15 | [Hilma: P1-puhtaussuunnittelu, Kotkan kampushanke](https://www.hankintailmoitukset.fi/fi/public/procurement/29222/notice/36358/overview) |
| 2021-04-02 | Works: main building contract (with nine trade contracts) | 30 | [Hilma: Rakennusurakka, pääurakka, Kotkan kampushanke](https://www.hankintailmoitukset.fi/fi/public/procurement/49934/notice/69478/overview) |
| 2021-06-18 | Works: main contract tendered again | 32 | [Hilma: Rakennusurakka, pääurakka, Kotkan kampushanke](https://www.hankintailmoitukset.fi/fi/public/procurement/55249/notice/76038/overview) |
| 2023-04-11 | Ceiling supply units, care pillars and patient panels for the nursing-teaching wards | 54 | [Hilma: Kotkan kampuksen kattokeskusten, hoitopilarien, potilaspaneelien ja va](https://www.hankintailmoitukset.fi/fi/public/procurement/86188/notice/125607/overview) |
| 2023-08-16 | Gym equipment for the campus | 58 | [Hilma: Kuntosalilaitteet, Kotkan kampus](https://www.hankintailmoitukset.fi/fi/public/procurement/91601/notice/134513/overview) |
| 2024-02-08 | Library shelving and service points for the new campus | 64 | [Hilma: Kirjaston kirjahyllyt, lehtihylly, palautuspisteet ja tiedonhakupistee](https://www.hankintailmoitukset.fi/fi/public/procurement/96660/notice/142048/overview) |

Two lessons. The owner (a property company) buys the design and the works; the user (the university) buys the fit-out, so a watch keyed on the buyer alone breaks at exactly the point where the supplier's tender appears. And a teaching building can carry a medical-equipment call: nursing schools build simulated wards.

### Laakso joint hospital, Helsinki

A joint hospital of the City of Helsinki and the HUS hospital district, the biggest hospital site in Finland this decade. **What we saw:** architect and main design tendered in early 2018 (TED 96395-2018, 3 Mar 2018), hospital logistics design in Oct 2018. **What happened:** the main contractor (alliance) call came on 27 Nov 2020, 33 months after the architect call. A project company, Kiinteistöosakeyhtiö Laakson yhteissairaala, appeared as a buyer in Nov 2021 and tendered its own finance and cost experts. The first equipment calls naming the hospital came in Apr 2025 (dose boxes) and Apr 2026 (psychiatric beds), 52 and 65 months after the works call.

![Laakso joint hospital, Helsinki](/bulk2/runs/prompthack-viran/work/w3-construction-money/img/story_laakso.png)

| Date | Step | Months from first trace | Source |
|---|---|---|---|
| 2018-10-10 | Hospital logistics design tendered | 0 | [Hilma: Laakson yhteissairaalan logistiikkasuunnittelun hankinta](https://www.hankintailmoitukset.fi/fi/public/procurement/10195/notice/11696/overview) |
| 2020-09-19 | Market dialogue for the main contractor | 23 | [Hilma: MARKKINAVUOROPUHELU: Laakson yhteissairaalan päätoteuttajan hankinta](https://www.hankintailmoitukset.fi/fi/public/procurement/40931/notice/54124/overview) |
| 2020-11-27 | Works: main contractor sought (alliance) | 26 | [Hilma: Laakson yhteissairaalan päätoteuttajan hankinta](https://www.hankintailmoitukset.fi/fi/public/procurement/40931/notice/59082/overview) |
| 2021-04-20 | Works: temporary substation | 30 | [Hilma: Laakson yhteissairaalan väliaikaismuuntamo, kokonaisurakka](https://www.hankintailmoitukset.fi/fi/public/procurement/51880/notice/70988/overview) |
| 2021-11-20 | Alliance: finance expert tendered by the new property company | 37 | [Hilma: LYS Laakson yhteissairaalan allianssi; talousasiantuntija](https://www.hankintailmoitukset.fi/fi/public/procurement/60443/notice/86432/overview) |
| 2022-04-13 | Alliance: cost expert tendered | 42 | [Hilma: LYS Laakson yhteissairaalan allianssi; kustannusasiantuntija](https://www.hankintailmoitukset.fi/fi/public/procurement/68692/notice/98053/overview) |
| 2024-09-08 | Geothermal energy for the hospital, prior notice | 71 | [Hilma: Geotermisen energian hankinta Koy Laakson yhteissairaalalle](https://www.hankintailmoitukset.fi/fi/public/procedure/9691/enotice/13603/) |
| 2025-04-03 | Dose boxes for the hospital | 78 | [Hilma: Laakson yhteissairaalan annosrasiat](https://www.hankintailmoitukset.fi/fi/public/procedure/15456/enotice/22765/) |
| 2026-04-14 | Psychiatric beds for the hospital | 90 | [Hilma: Laakson yhteissairaalan psykiatrian sängyt](https://www.hankintailmoitukset.fi/fi/public/procedure/30864/enotice/46292/) |

A big hospital runs on a slower clock than the median: 33 months design to works and more than five years works to beds. The appearance of a new project company as a buyer is itself a dated signal (see the project-company idea below).

### Psychiatry new building, Turku University Hospital

A new psychiatric hospital on the Turku university hospital campus, built in two phases. **What we saw:** the whole design team, including the designer of fixed hospital equipment, tendered on 7 Oct 2020. **What happened:** phase 1 works call 12 months later; phase 2 designers tendered 10 Oct 2024 and phase 2 works call 8 months later, with trade contracts still being tendered in Aug 2026. No equipment call naming the building has appeared yet.

![Psychiatry new building, Turku University Hospital](/bulk2/runs/prompthack-viran/work/w3-construction-money/img/story_tykspsy.png)

| Date | Step | Months from first trace | Source |
|---|---|---|---|
| 2020-10-07 | Whole design team tendered (incl. fixed hospital equipment design) | 0 | [Hilma: TYKS PSYKIATRIAN UUDISRAKENNUHANKKEEN ARKKITEHTI-, RAKENNE-, LVIA-, SÄ](https://www.hankintailmoitukset.fi/fi/public/procurement/41436/notice/54905/overview) |
| 2021-10-10 | Works: phase 1 construction management contract | 12 | [Hilma: TYKS PSYKIATRIAN UUDISRAKENNUSHANKKEEN 1.VAIHEEN RAKENNUSTEKNISET  TYÖ](https://www.hankintailmoitukset.fi/fi/public/procurement/59246/notice/83594/overview) |
| 2022-06-24 | Works: phase 1 trade contracts (plumbing first) | 21 | [Hilma: TYKS Psykiatrian uudisrakennus 1.vaihe putkiurakka](https://www.hankintailmoitukset.fi/fi/public/procurement/63962/notice/104159/overview) |
| 2024-10-10 | Phase 2 design team tendered | 48 | [Hilma: Psykiatrian uudisrakennuksen II-vaiheen arkkitehti-, pää-, paloteknine](https://www.hankintailmoitukset.fi/fi/public/procedure/10626/enotice/15021/) |
| 2025-06-11 | Works: phase 2 construction management contract | 56 | [Hilma: Psykiatrian uudisrakennuksen II-vaiheen projektinjohtourakka](https://www.hankintailmoitukset.fi/fi/public/procedure/17410/enotice/25886/) |
| 2025-12-05 | Works: phase 2 trade contracts | 62 | [Hilma: Psykiatrian uudisrakennuksen II-vaiheen sprinkleriurakka](https://www.hankintailmoitukset.fi/fi/public/procedure/23823/enotice/35529/) |
| 2026-08-20 | Works: phase 2 building automation | 70 | [Hilma: Psykiatrian uudisrakennuksen II-vaiheen rakennusautomaatiourakka, tarj](https://www.hankintailmoitukset.fi/fi/public/procedure/36025/enotice/55021/) |

The same building gives the signal twice: the phase 2 design notice repeated the pattern with a shorter gap (8 months instead of 12). Equipment for phase 2 is an open prediction for 2027.

### Unioninkatu 37 renovation, University of Helsinki

A renovation of a University of Helsinki building. **What we saw:** architect and three engineering lots tendered in Oct 2019 by the university's property company. **What happened:** construction management contract call 7 months later, loose furniture call from the university itself 28 months after that.

![Unioninkatu 37 renovation, University of Helsinki](/bulk2/runs/prompthack-viran/work/w3-construction-money/img/story_unioninkatu.png)

| Date | Step | Months from first trace | Source |
|---|---|---|---|
| 2019-10-15 | Architect and main designer tendered | 0 | [Hilma: Unioninkatu 37 peruskorjaus, pää- ja arkkitehtisuunnittelu](https://www.hankintailmoitukset.fi/fi/public/procurement/23780/notice/28607/overview) |
| 2020-05-27 | Works: construction management contract | 7 | [Hilma: Unioninkatu 37 peruskorjaus, projektinjohtourakka](https://www.hankintailmoitukset.fi/fi/public/procurement/22735/notice/47417/overview) |
| 2022-09-16 | Loose furniture | 35 | [Hilma: Unioninkatu 37 irtokalusteet](https://www.hankintailmoitukset.fi/fi/public/procurement/75234/notice/108365/overview) |

Short and complete: design, works, furniture in 35 months, with the same owner-then-user switch of buyer.

## Open predictions: contests and designer selections with no works call yet

These are live. Each is a design contest or designer selection published on Hilma with no works call for the building as of 27 Nov 2026. From the 14 completed Finnish cases the works call comes a median 16.5 months after the contest (middle half 14 to 22 months), and for schools the furniture call a median 12 months after the works call.

| Building | Signal | Date | What we expect |
|---|---|---|---|
| Kurikkatalo (Kurikka) | [open architecture contest](https://www.hankintailmoitukset.fi/fi/public/procedure/8110/enotice/10819/) | 2024-06-09 | works call by mid 2026 was the median; now overdue, watch |
| Malmi new hospital, Helsinki | [designer selection, prior notice](https://www.hankintailmoitukset.fi/fi/public/procedure/23629/enotice/35255/) | 2025-12-04 | designer chosen 2026-06-07; alliance or works call 2027; medical equipment planning 2028 on |
| University of Oulu new campus | [architecture contest](https://www.hankintailmoitukset.fi/fi/public/procedure/33149/enotice/49808/) | 2026-05-27 | works call around autumn 2027 to spring 2028; lab and teaching fit-out from 2029 |
| Häme University of Applied Sciences city campus | [invited architecture contest](https://www.hankintailmoitukset.fi/fi/public/procedure/39334/enotice/60608/) | 2026-10-29 | works call around early to mid 2028 |

Kurikkatalo is already past the median, which is the honest picture: a third of contests stall.

## What is dead, and why

| Idea | What we measured | Why it fails |
|---|---|---|
| Finland: ARA (housing fund) grants and reservations | 0 of 7 | care-home grants name the owner, the works are bought by private or municipal companies outside Hilma |
| Finland: city loan guarantees | 1 of 11 | the guarantee comes after the contractor is chosen |
| Finland: financing tendered on Hilma | 2 notices in eight years | loans are not tendered publicly |
| Finland: state lease decision as a works signal | 11 of 50, 23 in the wrong order | the decision is taken when works are already running |
| Any bank signal as a WORKS signal | bank came first for 5 of 29 buildings; EIB sheet a median 875 days after the works call | banks publish when the builder is already chosen (the same signal is good for equipment, see above) |
| MuniFin yearly project list | 34 equipment calls after the list, 48 before; works 1 of 12 | a yearly report of loans already drawn |
| Norway KBN green list, Denmark KommuneKredit list, Sweden Kommuninvest pages | KBN: 11 of 19 works calls before the loan date; KommuneKredit: no names at all; Kommuninvest: 9 of 97 pages reachable | late, anonymised, or unreadable from here |
| Tender text that quotes the EIB (Nordics) | 8 of 1,670 such TED notices since 2023 are Nordic | Nordic buyers do not cite the bank; elsewhere it is the tender itself, zero lead |
| Sweden: Akademiska Hus news | 2 of 9 | built under long partnering frameworks |
| Sweden: equipment calls that name the building | 0 of 449 | regions buy equipment by product, not by building |
| Denmark: local hospitals ("nærhospitaler") | no chain | too new, no equipment calls yet |
| Finland: SYK university property company news | no chain | project-management contractors buy the packages |
| Norway: hospital loan as a design signal | wrong order | designers are hired before the loan |
| Certificate-transparency logs for a project web domain (crt.sh) | 0 of 12 | projects sit on the owner's existing domain |
| Moving, signage, art and locking calls as a fit-out clock | 1 of 11 | too few, too late |
| Topping-out news | 4 of 5, but only 69 days ahead | true but too late to act on |
| Project .fi domain registration | 10 of 21 | half of projects have no own domain |
| Building-company name in the trade register | 15 of 16 when the name is known, 7 of 138 blind | works only if you already know the project |
| Automatic matching of Nordic design contests to works calls | failed | titles are translated and renamed; matched by hand instead |
| Germany: DFG major-instrument register | 0 strict pairs | shows the funding year only, no dated signal |
| Sweden: Wallenberg equipment grants | 0 | no dated instrument-level list |
| Specialist planner calls outside the German-speaking countries (Poland, Czechia, Italy, Sweden, Norway, Belgium) | 0 to 2 usable calls per country | the role is inside the building design contract, a framework or the owner's own staff |
| Media and AV planner call as an AV tender signal (Germany, Finland) | Germany 1 of 14; Finland 0 of 7 | AV is bought under the threshold or inside the electrical contract |
| Bavaria: hospital building list as a signal for the design team or the medical-technology planner | 44 of 53 calls came before the list | they are hired about two years before the project is listed |
| Baden-Württemberg and Lower Saxony hospital lists → works call | list first 16 of 32 | a coin flip; the equipment call does follow (9 of 9) |
| Ireland: stage label in the HSE Capital Plan ("Tender") as a clock | 5 of 53 | the yearly plan is updated after the call is already out |
| Ireland: HSE Capital Plan row → medical-equipment tender | no chain | equipment tenders do not name the building project |
| Supervision-of-works notice as an early signal (19 countries) | 27 of 127, median 58 days | it comes with the works call, not before it |
| Automatic join of a design notice to a fit-out call on TED | 9 of 82 pairs are the same building | hospitals and universities buy equipment under the same name all the time; 25 pairs were confirmed by hand instead |
| Matching a design notice to a works call on name words alone | 23 of 105 the same building | village and parish names repeat; the building-type word is needed too |
| Design contest as a works signal outside Finland | 8 of 146 | slow (22 months) and rarely followed on TED |

## Limits, said plainly

- **The join is by name.** Every pair is the same building named at both ends, same owner or user, read by hand or by a name rule plus a hand check. Where a rate is given, the denominator is every signal of that kind we found, not only the ones that worked. Where only matched cases exist, the table says "no rate".
- **Frameworks hide fit-out.** Furniture, AV and much medical equipment is bought from standing frameworks with no building in the title. Every "how often right" figure for fit-out is therefore a floor.
- **Short windows.** Signals from 2024 onward have had less time to complete; they are counted as misses only where stated, otherwise listed as open predictions.
- **Germany** was measured through the TED search service only (no local copy), so the planner chain could be followed for 83 calls, not all 769. Lab planners (170 calls) were not chained.
- **Old TED notices have no title in the search service.** We read the notice XML instead; a few were unreadable and dropped.
- **Blocked sites.** regjeringen.no and ft.dk refuse scripts; the Norway and Denmark budget pages were read from Internet Archive copies, linked as such.
- **Re-checks.** Tender ends were re-fetched on 28 Nov 2026 for all hand-built pairs; in the Nordic budget study not every end was re-fetched in the last pass (the pairs file marks which).
- **One bug we found in an earlier lane's script:** the Finnish chain script compared 6 characters of the building code on one side and 5 on the other; numbers built on it were not used here.
- **Programme lists.** The Bavarian back-search covers 60 of 123 listed projects; the Polish national-bulletin counts (works, under-threshold equipment) are reported but are not rows in the pairs file; Polish and Irish hospitals were matched by name text.
- **The designers' clock abroad is TED only.** Works under the EU threshold are missing, so its shares are a floor; Germany, France, Italy and Spain were not covered. TED refused notice XML downloads on 28 Nov 2026, so those pairs were checked through the official TED search API instead.
- **Where paid data would do better:** commercial project databases (for the planned handover date and the named designers of every project), planner firms' reference lists (to tell which planner calls led to equipment calls outside TED), and county contract registers (to see framework call-offs per building). None was used.

## Files and how to rerun

- Pairs: `/home/ubuntu/work/prompthack-viran/hackathon/signals/proof/w3-construction-money-pairs.csv` (written by `scripts/mkcsv.py` from the hand-built JSON files and each sub-study's `pairs.csv`).
- Pictures: `/bulk2/runs/prompthack-viran/work/w3-construction-money/img/` (clock_money.png, clock_design.png, planner_ladder.png, story_*.png) and `img/` inside each sub-study folder.
- Scripts: `/bulk2/runs/prompthack-viran/work/w3-construction-money/scripts/`
  - designers' clock on Hilma: design_clock.py, design_stats.py, mkpairs_design.py, verify_hilma.py (live check of both ends), dossier.py (every notice of a named project)
  - specialist designers: spec_designers.py, spec_follow.py
  - TED: ted_contests.py, ted_hospitals.py, nordic_pairs.py (reads the notice XML and checks name and date)
  - German planner chain: planner_pull.py, planner_chain.py, planner_verify.py, award_winner.py
  - pictures: lead_chart.py (the clock), ladder_chart.py, clock_chart.py, story_chart.py
  - mkcsv.py (pairs file), fam_stats.py (lead statistics per signal family)
- Data: `/bulk2/runs/prompthack-viran/work/w3-construction-money/design/`, `contests/`, `hospitals/`, `planner/`, and one folder per sub-study, each with its own RESULT.md, pairs.csv, scripts and data: `fistate` (Finnish money decisions), `mad` (odd traces), `nordic` (budget gates), `banks` (lenders), `grants` (research-infrastructure grants), `progs` (hospital building programmes), `eudesign` (designers' clock by country), `planners` (specialist planners by trade and country).
- Hilma index used: `/bulk2/runs/prompthack-viran/work/w3-finland-deep/hilma/index.parquet` (from the Finland lane). TED: the public search service and notice XML; local copies from the satellite lane for the country comparison.
- To rerun one study: run the scripts in the order listed in that folder's RESULT.md; every script takes its input and output paths as arguments.
