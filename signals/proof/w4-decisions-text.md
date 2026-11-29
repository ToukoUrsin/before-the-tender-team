# Written decision registers: a body decides to buy, then the tender (w4-decisions-text)

Status: final, 28 Nov 2026 22:41 UTC. All four sub-lanes and the lane lead's own part (Nordic) are complete.

## The idea
Before most public tenders a body formally decides to buy: a council cabinet approves the procurement, a municipal officer signs the decision to contract, a council votes the launch of the procedure, a committee approves the tender strategy. These decisions are published in written registers, often structured and open (England's statutory Forward Plans of key decisions, Italy's determine a contrarre on the albo pretorio, France's open-data deliberations, the Dutch Open Raadsinformatie, German OParl council systems, Danish and Norwegian committee agendas). Rule shape: a published decision that approves a purchase, its procurement or its budget -> the tender for it follows. Wave 3 heard such decisions spoken in meetings (w3-meetings-wide) and measured budget and project gates (w3-gates-wide); this lane reads the written registers at scale, with complete lists per body, on the bench.

## What the lane found
Measured on complete lists (every decision of the sampled bodies, hits and misses), six countries, 36 bench files, 1,194 evidence bundles, 674 strict pairs.

- **A written decision that STARTS a purchase runs ahead of the tender. One that awards it runs behind.** This split is the main result and it shows in every country with a control group: France, award decisions 5.7% with a matching call after against 18.4% before; Netherlands 3.9% after against 21.8% before; Germany (Dresden, by procurement number) the tender was out first in 265 of 265 award papers; England, award and extension items 5.8% followed against 18% for procure items. A rule that reads "any council decision naming a purchase" mixes both directions.
- **Rules that hold as PROVEN after a hand read of the hits:**
  - England, forward-plan item to procure or commission: 132 of 738 (18%) followed by the council's tender within a year, 3.6% on random days, median 112 days ahead; 117 the same purchase by hand. Best in public health and social care (28%).
  - France, decision to launch a procurement: 81 of 413 (20%), 4.3% on random days, median 31 days ahead; about 4 in 5 matches are the same purchase.
  - Germany, council paper that authorises a tender: 57 of 220 (26%), 12% on random days, median 58 days ahead; 50 the same purchase.
  - Italy, town executive approves a design and quotes a project code not yet tendered: 414 of 1,687 (25%) get a tender with that exact code within a year, median 56 days ahead (officer decisions: 51 of 200, 43 days). Works only.
- **PROVEN on the card but shown as PARTIAL by our own caveat files** (the hand read took too many hits away): Denmark committee agendas (card 41 of 82, by hand 36), Netherlands tender strategy papers (20 hits, 15 by hand, 7 within a week), Germany purchase approved, Germany transport and other sectors, Germany TED-only variant.
- **Too late to be a signal:** Italy's decision to contract, the source the lane was sent to read: the tender is out 13 days after it in the middle case (Regione Lazio register 5.5 days), and a tender code quoted in a decision is no warning at all (DEAD). The Dutch decision to tender: median 25.5 days, as often behind the tender as ahead.
- **Norway:** word match 44 of 91 against 41% on random days (PARTIAL); by hand only 11 of 91 are the same purchase.
- **By sector.** These registers are about services, works and vehicles. Medical devices and lab instruments are almost absent: Germany 15 of 832 signals; Denmark 8 device or supply items, 1 followed by a competition (big named devices went by direct award, the notice out with or before the political item); France 13 medical launch decisions, 1 hit; Italy 13 health buildings, 3 hits; England has the one health result, and it is services: 30 of 97 medical and health service items were followed by the same purchase (31%). Construction: Italy's project code rule and Danish hospital building (9 of 14); weak in England (8 of 109). Transport: weak everywhere the decider is not the buyer (Denmark 0 of 10). Each section below has its own table.
- **Dates.** The day a decision is public is not always the day printed on it. Netherlands: one paper in three with a file date went on line after the meeting it is filed under. Italy: the files give the adoption day, so signals are scored 7 or 15 days later. England, France, Denmark and Norway: the public day is on the page or in the data. No Finnish (Hilma) dates are used in this lane.
- **Corrected tonight:** England's lift is 4.9, not the 8 to 11.6 of earlier runs (old rows in the tender file thinned the baseline); Italy's first lifts (13.5, 13.9, 7.9) fell to about 6 for the same reason; the Danish card went PARTIAL, then PROVEN with Copenhagen added, and is shown as PARTIAL after the hand read.

## All signals of this lane at a glance
Every row is a bench card (hackathon/lab/cards/w4/). "Hit" = signals followed inside the window by a tender that passes the rule's own join (same body and object words, or the same project or tender code). The next three columns are the bench's comparison at the level of the body: the share of signals after which the same body published any tender passing the rule's filter, the same share on random days, and the share for similar bodies on the same days; the lift is the first of these over the others. Where the join is a code (Italy's project code rows) the hit column is much lower than the body-level share, because the body tenders something almost every year; read the hit column as the rule's yield. For those code rows the bench does not use the lift as its test (it prints it for reference); its test is that the code is not already in a tender on the signal day. Rows with "control" in the name are award or result decisions, kept as controls: they should NOT run ahead of a tender. Details, reader-checked counts and worked cases are in the sections below.

| signal | verdict (bench card) | country | hit (rule's join) | same body, after the signal | same body, random days | similar bodies, same days | median lead, days |
|---|---|---|---|---|---|---|---|
| w4dt-de-award-decision-control | **PARTIAL** | DEU | 42 of 255 (16%) | 16% | 11% (lift 1.52) | 2% (lift 9.44) | 113 |
| w4dt-de-fire-rescue-purchase | **PARTIAL** | DEU | 15 of 59 (25%) | 25% | 10% (lift 2.48) | 2% (lift 10.33) | 66 |
| w4dt-de-need-established | **PARTIAL** | DEU | 25 of 82 (30%) | 30% | 17% (lift 1.79) | 4% (lift 6.89) | 151 |
| w4dt-de-preaward-construction | **PARTIAL** | DEU | 17 of 79 (22%) | 22% | 12% (lift 1.7) | 1% (lift 15.91) | 41 |
| w4dt-de-preaward-energy | **PARTIAL** | DEU | 2 of 19 (11%) | 11% | 4% (lift 2.08) | 2% (lift 2.78) | 158 |
| w4dt-de-preaward-it | **PARTIAL** | DEU | 9 of 31 (29%) | 29% | 7% (lift 3.4) | 1% (lift 13.57) | 151 |
| w4dt-de-preaward-other | **PROVEN**, shown as **PARTIAL** | DEU | 62 of 314 (20%) | 20% | 8% (lift 2.34) | 1% (lift 14.53) | 62.5 |
| w4dt-de-preaward-transport | **PROVEN**, shown as **PARTIAL** | DEU | 21 of 98 (21%) | 21% | 7% (lift 2.78) | 0% (lift 23.89) | 82 |
| w4dt-de-purchase-approved | **PROVEN**, shown as **PARTIAL** | DEU | 56 of 332 (17%) | 17% | 7% (lift 2.41) | 1% (lift 11.53) | 93.5 |
| w4dt-de-purchase-approved-ted-only | **PARTIAL** | DEU | 25 of 352 (7%) | 7% | 3% (lift 2.24) | 1% (lift 11.09) | 136 |
| w4dt-de-tender-authorised | **PROVEN** | DEU | 57 of 220 (26%) | 26% | 12% (lift 2.23) | 0% (lift 38.33) | 58 |
| w4dt-de-tender-authorised-ted-only | **PROVEN**, shown as **PARTIAL** | DEU | 35 of 239 (15%) | 15% | 6% (lift 2.51) | 1% (lift 16.9) | 60 |
| w4dt-frnl-fr-award-control | **DEAD** | FRA | 108 of 1886 (6%) | 6% | 6% (lift 0.94) | 1% (lift 6.42) | 143 |
| w4dt-frnl-fr-groupement-commandes | **PARTIAL** | FRA | 47 of 504 (9%) | 9% | 4% (lift 2.59) | 1% (lift 8.05) | 45 |
| w4dt-frnl-fr-launch-deliberation | **PROVEN** | FRA | 81 of 413 (20%) | 20% | 4% (lift 4.44) | 2% (lift 12.16) | 31 |
| w4dt-frnl-fr-programme-approval | **PARTIAL** | FRA | 29 of 305 (10%) | 10% | 5% (lift 1.81) | 0% (lift 17.35) | 52 |
| w4dt-frnl-nl-gunning-control | **DEAD** | NLD | 9 of 234 (4%) | 4% | 9% (lift 0.44) | 2% (lift 2.02) | 186 |
| w4dt-frnl-nl-procurement-strategy | **PROVEN**, shown as **PARTIAL** | NLD | 20 of 116 (17%) | 17% | 5% (lift 3.13) | 2% (lift 7.59) | 41 |
| w4dt-frnl-nl-tender-decision | **PARTIAL** | NLD | 32 of 205 (16%) | 16% | 5% (lift 3.29) | 4% (lift 3.57) | 25.5 |
| w4dt-frnl-nl-tender-mention | **PARTIAL** | NLD | 47 of 455 (10%) | 10% | 6% (lift 1.82) | 2% (lift 5.59) | 88 |
| w4dt-it-contrarre-cig | **DEAD** | ITA | 74 of 2986 (2%) | 78% | 79% (lift 0.99) | 58% (lift 1.35) | 8 |
| w4dt-it-contrarre-cup | **DEAD** | ITA | 288 of 1722 (17%) | 76% | 75% (lift 1) | 60% (lift 1.26) | 12 |
| w4dt-it-contrarre-explicit | **PARTIAL** | ITA | 251 of 1641 (15%) | 15% | 2% (lift 6.95) | 0% (lift 44.12) | 13 |
| w4dt-it-contrarre-object | **PARTIAL** | ITA | 493 of 6457 (8%) | 8% | 1% (lift 6.05) | 0% (lift 26.39) | 13 |
| w4dt-it-direct-award-control | **PARTIAL** | ITA | 43 of 5748 (1%) | 1% | 1% (lift 1.49) | 0% (lift 6.49) | 27 |
| w4dt-it-giunta-indirizzo | **DEAD** | ITA | 10 of 426 (2%) | 2% | 1% (lift 2.21) | 0% (lift 9.55) | 51.5 |
| w4dt-it-giunta-project-cup-fresh-d30 | **PROVEN** | ITA | 325 of 1556 (21%) | 94% | 95% (lift 1) | 81% (lift 1.17) | 68 |
| w4dt-it-giunta-project-cup-fresh | **PROVEN** | ITA | 414 of 1687 (25%) | 95% | 95% (lift 1) | 81% (lift 1.17) | 56 |
| w4dt-it-giunta-project-cup | **PARTIAL** | ITA | 509 of 2076 (25%) | 95% | 95% (lift 1) | 83% (lift 1.15) | 56 |
| w4dt-it-lazio-contrarre-register | **PARTIAL** | ITA | 38 of 123 (31%) | 31% | 5% (lift 6.12) | 1% (lift 29.62) | 5.5 |
| w4dt-it-project-approval-cup-fresh | **PROVEN** | ITA | 51 of 200 (26%) | 89% | 89% (lift 0.99) | 79% (lift 1.12) | 43 |
| w4dt-it-project-approval-cup | **PARTIAL** | ITA | 72 of 325 (22%) | 89% | 93% (lift 0.96) | 81% (lift 1.09) | 43 |
| w4dt-nordic-dk-udbud-start | **PROVEN**, shown as **PARTIAL** | DNK | 41 of 82 (50%) | 50% | 25% (lift 2.01) | 6% (lift 7.28) | 78 |
| w4dt-nordic-no-einnsyn-start | **PARTIAL** | NOR | 44 of 91 (48%) | 48% | 41% (lift 1.16) | 15% (lift 3.07) | 52.5 |
| w4dt-uk-forward-plan-award-control | **PARTIAL** | GBR | 85 of 1479 (6%) | 6% | 4% (lift 1.52) | 1% (lift 6.84) | 137 |
| w4dt-uk-forward-plan-procure | **PROVEN** | GBR | 132 of 738 (18%) | 18% | 4% (lift 4.89) | 1% (lift 13.66) | 112 |

## Hand check of every PROVEN card (asked by the wave lead at 22:15 UTC)
For each card the bench calls PROVEN we read hits by hand and checked two traps: a tender list with a few rows far earlier than the rest (it thins the random-day baseline), and first-sighting rules (random days before the first sighting are empty by construction). Where the card does not hold we did not touch the card; a caveat file in hackathon/wave4/caveats/ says how to show it.
- w4dt-de-preaward-other: 54 of 72 hits the same purchase by hand; the lower end of the lift falls to about 1.15. SHOWN AS PARTIAL (caveat file written).
- w4dt-de-preaward-transport: 12 of 23 hits the same purchase by hand; 12 of 103 = 12% with the lower end under the 10% line. SHOWN AS PARTIAL (caveat file written).
- w4dt-de-purchase-approved: All 56 hits read: 30 the same purchase, 15 another, 11 unclear. 30 of 332 = 9%, under the 10% line. SHOWN AS PARTIAL (caveat file written).
- w4dt-de-tender-authorised: All 57 hits read: 50 the same purchase, 5 another purchase, 2 unclear. With 50: 23% and a lift of about 1.96 with the lower end about 1.28. Tender lists even over time; not a first-sighting rule. HOLDS, with little room.
- w4dt-de-tender-authorised-ted-only: 30 of 35 hits read, 28 the same purchase; the lower end of the hit rate is on or under the 10% line. SHOWN AS PARTIAL (caveat file written).
- w4dt-frnl-fr-launch-deliberation: 96 automatic matches read, 76 the same purchase (about 4 in 5). Cut by that share the rate is about 15% against 4.3% on random days. Tender list even over time (6,311 to 8,510 notices a year); not a first-sighting rule. HOLDS.
- w4dt-frnl-nl-procurement-strategy: 20 card hits; stricter hand-read join 15 of 117; 7 of the 20 within a week; 9 of 117 had the call in the year before. SHOWN AS PARTIAL (caveat file written).
- w4dt-it-giunta-project-cup-fresh-d30: The same rule with the signal counted public 30 days after adoption instead of 15; the same hand read applies. HOLDS.
- w4dt-it-giunta-project-cup-fresh: 20 random hits read: 20 of 20 are the works of the approved design (exact project code). Trap (a) was present in the first run (tender list back to 2016, thin before 2023): the list was cut at 1 Jan 2023 and the bench run again, same verdict and rates. Trap (b) applies by design ("not yet tendered"): the card does not rest on a random-day baseline for a code join; its test is that the code is not already out (7 of 629). Like for like: 25.5% tendered in the first year after the approval against 6.6% in the second. Not measured: how often a code with no design approval reaches a tender. HOLDS on the card's own tests.
- w4dt-it-project-approval-cup-fresh: 20 random hits read: 18 the works of the approved design, 1 a supervision service of the same project, 1 unclear (both out of the bundles). Thin: 200 signals, two bodies give 24 of the 51 hits; without them 27 of 155 (17%). HOLDS, weakly.
- w4dt-nordic-dk-udbud-start: All 41 card hits read: 36 the same purchase, 5 another purchase with the same words. With 36 the lower end of the lift falls to about 1.1 (our estimate), under the bar. Tender list even over time; not a first-sighting rule. SHOWN AS PARTIAL (caveat file written).
- w4dt-uk-forward-plan-procure: All 151 machine pairs read: 135 the same purchase; of the 132 card hits 117 are (15.9%, above the 10% line). Trap (a) WAS present: 338 tender rows from 2016 to 2021 thinned the random-day baseline (1.4%); with them cut the baseline is 3.6% and the lift 4.9 instead of 11.6, same verdict. Not a first-sighting rule; buyers matched by exact name. HOLDS.

## Sub-lanes
- UK: Forward Plans of key decisions (Modern.gov), tender side Find a Tender and Contracts Finder.
- Italy: determine a contrarre and project approvals, joined on CIG and CUP codes, tender side ANAC and TED.
- France and the Netherlands: deliberations open data and Open Raadsinformatie decisions on procurement itself.
- Germany: council papers in OParl systems, many bodies.
- Nordic: Danish committee agendas (regions and municipalities) and Norway's national eInnsyn meeting items.

Pairs: w4-decisions-text-pairs.csv. Bench files: hackathon/lab/signals/w4/w4dt-*.json. Evidence bundles: /bulk3/runs/prompthack-viran/evidence/w4dt-*/. Extra ideas: /bulk2/runs/prompthack-viran/work/w4-decisions-text/IDEAS.md.

---

# England: council Forward Plans of key decisions (w4dt-uk)

Status: 28 Nov 2026, 22:45 UTC. All figures come from the last bench run (run 7, 22:38 UTC; cards in `hackathon/lab/cards/w4/`) and from our own count on the same data. Run 6 and 7 correct a baseline error in runs 1 to 5: see "Checks before the final".

## Verdicts (as on the bench cards)
- `w4dt-uk-forward-plan-procure`: **PROVEN**. 18% followed (132 of 738), baseline 3.6%, lift 4.9, median lead 112 days.
- `w4dt-uk-forward-plan-award-control` (control group): **PARTIAL**. 5.8% followed (85 of 1,479), baseline 3.8%, lift 1.5. It fails the hit-rate floor, the random-day check and the cut-date check. It is meant to be low.

## What the source is
English councils must publish a notice at least 28 clear days before a "key decision" (Local Authorities (Executive Arrangements) Regulations 2012, reg 9). Most councils run the Modern.gov committee system. It prints the list as a "Forward Plan". Every item has its own page with the line "Notice of proposed decision first published: dd/mm/yyyy". That line is our signal date.

- Where: `https://<council site>/mgPlansHome.aspx?bcr=1` (plan list), `mgListPlanItems.aspx?PlanId=N` (items), `mgIssueHistoryHome.aspx?IId=N` (one item). Example: https://democracy.brent.gov.uk/mgPlansHome.aspx?bcr=1
- Access: plain web pages, no login, no API key, no bulk file. Licence: council copyright, public statutory notices; no open licence is stated on the pages. Tenders: Contracts Finder and Find a Tender, Open Government Licence v3.0.
- Sample: 29 councils with plan history 2022 to 2026 (11 unitary, 5 London, 5 metropolitan, 4 district, 3 county, 1 combined authority). 15,145 forward-plan items first published 1 Jan 2022 to 27 Nov 2026. All were read and classified by title.
- Not reachable by script: about half of the Modern.gov sites we tried sit behind a browser check (all *.moderngov.co.uk hosts, Hampshire, Manchester, Camden and others). Six more councils publish plans but keep no history or too few items (Leeds, Hounslow, Hillingdon, Elmbridge, Herefordshire, Cheshire East).

## Classes (15,145 items)
- Signal, "procure": title says approval to procure, tender, re-tender, procurement strategy, Gateway 1: 686.
- Signal, "commission": commissioning or recommissioning of a service: 218.
- Signal, "procure+award": one decision covers procurement and award: 28.
- Loose signal, "contract-unspecified": names a contract or framework, step not said: 453.
- Control, "award": contract award, appointment of contractor, Gateway 2 or 3: 1,271.
- Control, "extension": extension, variation, direct award, waiver: 600.
- Other (budgets, policies, property, grants): 11,869. Annual procurement pipeline items: 20.

## Rule 1: w4dt-uk-forward-plan-procure. Verdict: PROVEN (bench card)
Rule: if an English council lists a key decision to procure, tender or commission a named service or works on its forward plan, expect a tender notice from that council naming the same object within 365 days of the day the item first appeared.

Join: same council, and the tender TITLE carries the object words of the item title (up to 4 rarest words; the pattern is stored per signal). The tender must be published after the item first appeared.

Bench card, last run:
- Signals issued: 1,385 (all, hits and misses; 28 councils have at least one). Scoreable (365-day window closed): 738 at the balanced setting.
- Followed by a matching tender: 18%, 132 of 738 (95% interval 15% to 21%).
- Baseline, same councils on random days: 3.6%. Lift 4.9 (interval 3.3 to 7.3).
- Baseline, matched organisations without the signal: 1.2%. Lift 13.7 (interval 7.2 to 26.0).
- Same councils, same length of time just BEFORE the signal: 4.6%.
- Median lead 112 days; middle half 57 to 181 days; 88% at least 30 days ahead.
- Holds after the cut date (8 Nov 2024): before 18% (93 of 516), after 18% (39 of 222).
- Hits inside 7 days: 3 (2.3%).
- Share of the councils' tenders this catches: 3.2% (184 of 5,679). The rule is precise, not broad.

The knob: service area and how explicit the title is (last card run)
| Setting | Items kept | Predictions | Came true | Tenders caught | Lift |
|---|---|---|---|---|---|
| cautious | procure and commission items in public health and social care | 243 | 28% (69) | 1.8% (101 of 5,679) | 4.0 |
| balanced | all procure and commission items | 738 | 18% (132) | 3.2% (184) | 4.9 |
| wide | plus contract items with no step named | 1,092 | 16% (172) | 4.0% (225) | 4.6 |
The cautious setting has the best hit rate but not the best lift: health and care services are also tendered more often on a random day.

Our own count by hand (same data; 932 balanced signals, 738 scoreable):
- We read every machine-matched pair. Of 151 pairs (all windows), 135 are the same purchase (89%). 16 are a different purchase that shares words, or could not be shown to be the same.
- Scoreable signals: the machine says 132 of 738 (17.9%). Of those, 117 are the same purchase by hand (15.9%). Adding 12 real pairs the title match missed (found through the tender description), 129 of 738 (17.5%) were followed by their own tender.
- So the card figure and the hand figure agree: about 1 in 6.
- 148 hand-verified pairs in total (135 by title, 13 through the description). Lead: median 113.5 days, middle half 62 to 190 days; 136 of 148 at least 30 days; 87 at least 90 days; 40 at least 180 days; 3 inside 14 days.
- Misses are real. We took 22 misses at random: none had a tender that shared even one title word. 2 of the 22 were titles we had classed wrongly.
- No usable object words: 141 of 738 (for example "Gateway 1: Print management services"). They count as misses.
- Among the scoreable misses the council page itself marks 8 items as abandoned and 8 as withdrawn. A plan item is an intention, not a promise.
- Open predictions today: 174 signals whose window is still open and no tender yet.

Tender BEFORE the decision (the premise test):
- Tender before the plan item: 36 of 738 scoreable signals (4.9%) had a title-matching tender in the 365 days before the item first appeared; for 26 (3.5%) that was the only match. Example: Greater Manchester Combined Authority listed "Tender for Dual Diagnosis service" on 7 Apr 2022 (https://democracy.greatermanchester-ca.gov.uk/mgIssueHistoryHome.aspx?IId=14358); the tender was already out on 30 Mar 2022.
- Tender before the decision DAY: 60 of the 148 verified pairs print a "decision due" date. In 10 of the 60 the tender came out before that day; in 50 on or after it (median 46 days after). The other 88 print no due date.
- The item appears a median 32 days before the decision is due. So the signal is the notice of the decision, about a month earlier than the decision itself.

By service area (scoreable balanced signals; matched by machine / same purchase by hand)
| Area | Signals | Matched | Same purchase | Median lead |
|---|---|---|---|---|
| public health | 81 | 26 (32%) | 27 (33%) | 112 d |
| social care | 162 | 43 (27%) | 41 (25%) | 88 d |
| highways and transport | 39 | 6 (15%) | 7 (18%) | 87 d |
| facilities | 38 | 6 (16%) | 6 (16%) | 142 d |
| other | 194 | 33 (17%) | 32 (16%) | 130 d |
| waste | 24 | 2 (8%) | 3 (12%) | 199 d |
| IT | 36 | 3 (8%) | 3 (8%) | 329 d |
| construction | 86 | 6 (7%) | 6 (7%) | 225 d |
| corporate | 53 | 6 (11%) | 3 (6%) | 39 d |
| energy | 25 | 1 (4%) | 1 (4%) | 329 d |

By sector (same purchase by hand / scoreable): medical and health services 30 of 97 (31%), median lead 118 d; other services 78 of 403 (19%), 103 d; transport 9 of 66 (14%), 87 d; IT 3 of 38 (8%); construction 8 of 109 (7%), 170 d; energy 1 of 25 (4%). Lab: no signals. Country: England only.
Medical here means commissioned health services (sexual health, substance misuse, health checks, community equipment, telecare). Only 4 of the 148 pairs are about equipment or devices (community equipment twice, telecare, assistive technology). Councils do not buy hospital or lab instruments.

By council type (same purchase / scoreable): unitary 44 of 197 (22%), county 19 of 93 (20%), metropolitan 16 of 100 (16%), London 46 of 292 (16%), district 3 of 42 (7%), combined authority 1 of 14.
Best councils: Medway 16 of 32 (50%, "Gateway 1" items), Brent 25 of 82 (30%, "Authority to tender"), Kent 10 of 34, Stoke-on-Trent 11 of 44, Sefton 7 of 30, York 5 of 24. Weakest large one: Southwark 11 of 151 (7%); few of its tenders appear as open notices.

By year the rule is stable (same purchase / scoreable): 23 of 155 in 2022 (15%), 33 of 168 in 2023 (20%), 34 of 216 in 2024 (16%), 39 of 199 in 2025 (20%).

By kind of item (scoreable; title-matching tender after / before): procure 540: 98 after (18%), 22 before. Commission 176: 31 after (18%), 13 before. Procure+award 22: 3 after, 1 before.

Worked cases (both pages opened on 28 Nov 2026, dates read on the pages)
1. Brent, homelessness. Saw: "Authority to Tender for Rough Sleeper Services", first published 10 Sep 2024, https://democracy.brent.gov.uk/mgIssueHistoryHome.aspx?IId=75918 . Predicted: a Brent tender for rough sleeper services before 10 Sep 2025. Happened: Contracts Finder notice published 20 Feb 2025, 163 days later, GBP 2.5 million, https://www.contractsfinder.service.gov.uk/Notice/b64abfa5-275e-4f7c-b0c5-bcd35c5db21e (case W4DT-UK-0014).
2. Medway, community equipment (aids and equipment for people at home). Saw: "Gateway 1 Procurement Commencement - Medway Integrated Community Equipment Service Contract Recommissioning", first published 2 Sep 2024, https://democracy.medway.gov.uk/mgIssueHistoryHome.aspx?IId=39398 . Happened: tender on 4 Nov 2024, 63 days later, https://www.contractsfinder.service.gov.uk/Notice/56bd61c9-5384-4f60-8d18-f7c08655ba39 (W4DT-UK-0071).
3. Medway, construction. Saw: "Gateway 1 Procurement Commencement - Gun Wharf Reinforced Autoclaved Aerated Concrete (RAAC) and Refurbishment Works", first published 7 Apr 2025, https://democracy.medway.gov.uk/mgIssueHistoryHome.aspx?IId=41247 . Happened: Find a Tender notice 2 Oct 2025, 178 days later, https://www.find-tender.service.gov.uk/Notice/061740-2025 (W4DT-UK-0073).

What a supplier does with it: watch the forward plans of target councils once a month. A "procure" or "recommission" item in public health or social care means roughly a 1 in 4 chance of an open tender for that service within a year, typically 2 to 6 months out. That is the time to meet the commissioner, study the incumbent and line up partners. For IT, construction and energy the titles are a weak guide: fewer than 1 in 10 is followed by an open tender. We did not measure where those purchases go instead.

Who else can already see it: anyone; the plans are public and statutory. Aggregators of council papers exist (for example opencouncil.network, civico.net). One web search found no tender-intelligence product that sells forward-plan items as a tender forecast; that is one search, not proof.

## Rule 2 (control group): w4dt-uk-forward-plan-award-control. Verdict: PARTIAL (bench card)
Idea: an item that awards or extends a contract comes after the tender, so no new tender should follow.
- Last card run: 1,871 signals, 1,479 scoreable, followed 5.8% (85 of 1,479; interval 4.7% to 7.0%), random-day baseline 3.8%, lift 1.5 (1.1 to 2.1). Matched organisations 0.8%, lift 6.8. Median lead 137 days.
- It fails the 10% hit-rate floor, the random-day check (the lower end of the lift is 1.09; 1.2 is needed) and the cut-date check (7.0% of 1,035 before 14 Nov 2024, 2.9% of 444 after). For a control group that is the expected result.
- Knob: award items only: 986 predictions, 6.6% (65), lift 1.6. Award plus extension: 1,479, 5.8% (85), lift 1.5.
- Reading: procure items are followed 3 times as often as award and extension items (18% against 5.8%). An award item is followed barely more often than a random day (5.8% against 3.8%). A procure item is followed 4.9 times as often. So the lift of Rule 1 is the decision to procure, not "same topic, same council".
- Direction check (own count): award items have a title-matching tender BEFORE them in 134 of 986 cases (14%) and after them in 65 (7%). Procure items are the mirror image: before 22 of 540 (4%), after 98 (18%). In the card, the control's "just before the signal" rate (11%) is higher than its "after" rate (5.8%); for Rule 1 it is the other way round (4.6% before, 18% after).

## Tender list used, and its holes
`hackathon/lab/corpus_extra/w4dt-uk-council-notices.jsonl`: 18,411 notices, of them 7,155 competitions, 4 Jan 2022 to 26 Nov 2026, for 35 councils (the 29 sampled and 6 we later dropped on the signal side).
- Contracts Finder tender notices 2022 to 2026: 5,355.
- Procurement Act tender notices on Find a Tender from Feb 2025: 1,392.
- Old-rules Find a Tender tender notices that were never copied to Contracts Finder: 408. Their publication date is not in the bulk files. We fetched it per procurement from the Find a Tender record API, and from the API's monthly listing of tender-stage notices (Jan 2022 to Mar 2025, one request at a time).
Is it complete? Nearly, not fully. Stated plainly:
- 56 old-rules procurements with a tender deadline (51 outside Haringey, 5 in Haringey) are missing: the record API answers with an empty body and the monthly listing does not carry them. That is under 1% of the competitions.
- Haringey has 1,681 more old-rules records with no tender deadline in the data (passenger-transport mini-competitions). We fetched 243 of them: all 243 are award notices with no tender notice. Across all councils, 6 of 498 fetched records of this kind had a tender notice (1.2%). The other 1,438 were not fetched; by that rate they hide about 17 tenders.
- The monthly listing is not a complete list by itself: 36,328 rows came back but only 25,403 different notices (pages repeat). We used it only to add dates, never to rule a tender out.
- A missing tender can only turn a hit into a miss, so the rates above are a little low, not high. Filling the holes tonight added 172 tenders and 6 hits (126 to 132).

## Evidence
- 385 bundles in `/bulk3/runs/prompthack-viran/evidence/w4dt-uk-forward-plan-procure/`: 148 hits, 96 misses, 141 open predictions. All pass validate.py. Hits cover 24 councils, 2022 to 2026.
- Pairs: `pairs.csv` in this directory, 148 rows, only pairs where both pages were fetched on 28 Nov 2026 and both dates were read on the page. 13 of them were found through the tender description, not the title; the note in the bundle's pair.json says so.
- Organisations only: contact lines, personal names and e-mail addresses are blanked in signal.txt and tender.txt and are in no pair or quote. The saved raw pages (signal.html, tender.html) are as fetched, as the bundle schema asks.
- Caveat on the signal page: it is the council's live issue page. The first-published date is printed on it, but the page also shows later steps, and a council can edit a title afterwards. We tried the Wayback Machine for 4 item pages: 1 had a capture, and it was made after the tender. So the signal date rests on the page's own "first published" line. One check supports it: for 147 of the 148 pairs the first forward plan that lists the item starts on or before the tender date.

## Checks before the final (asked by the wave lead, 22:17 UTC)
(a) Early rows in the tender file. Found, and it mattered. Our tender file held 338 rows dated before 2022 (back to June 2016), because the yearly Contracts Finder files carry some older notices. The bench draws its random days over the whole span of the file, so it drew most of them from 2016 to 2021, where the file is almost empty. That made the random-day baseline too low: 1.4%. We removed the old rows (the list is complete from 2022 only; 342 rows after tonight's additions) and ran the bench again: baseline 3.6%, lift 4.9 instead of 11.6. The hit rate, the lead and the verdict did not change because of this. Every figure in this file is from the corrected run.
Per council, after the fix: 33 of the 35 councils in the file have tenders in every year 2022 to 2026. Tonbridge and Malling has none before Aug 2024 (7 scoreable signals) and Bury none in 2026. We left both in.
(b) First sighting. This is not a first-sighting rule. A council lists new items all through the period (155 to 216 scoreable signals per year), and the tender list and the signals both start in January 2022. So random days before a signal are not empty by construction.
(c) Hand read. We read all 151 machine-matched pairs, not 20. 135 are the same purchase (89%), 16 are not (a different purchase that shares title words; one is unclear and counted as not the same). Of the 132 hits on the card, 117 are the same purchase and 15 are not. With only the 117 the hit rate is 15.9%, still above the 10% floor. The random-day baseline is machine-matched too and would also fall. The 16 wrong pairs are not hits in the bundles and not in pairs.csv. No name-inside-name join: all 28 councils match the buyer by exact name.
Result: the card holds as PROVEN after the correction. No caveat file was written.

## What changed against earlier runs
- Runs 1 to 5 reported a random-day baseline of 1.4% to 2.3% and a lift of 8 to 11.6. That was wrong, see (a) above. Corrected: baseline 3.6%, lift 4.9. For the control group: baseline 3.8%, lift 1.5 (was 4.0).
- Run 1 matched on tender title plus description: 19% (135 of 707), median lead 121 days. By hand only 72% of those pairs were the same purchase.
- From run 3 the match is on the tender title only, and about 90% of pairs are the same purchase by hand.
- The knob changed: it was "how explicit the title is"; it now puts public health and social care first, because that is where the hit rate is best (28% against 18%).
- Run 7 adds 172 old-rules Find a Tender tenders (111 of them Haringey): 132 hits instead of 126.

## Files
- Signals: `hackathon/lab/signals/w4/w4dt-uk-forward-plan-procure.json`, `w4dt-uk-forward-plan-award-control.json`. Cards: `hackathon/lab/cards/w4/` (same names, .md and .json).
- Work: `/bulk2/runs/prompthack-viran/work/w4-decisions-text/uk/` (items_cls.jsonl = all 16,578 items with class; scored_365.json; judged.json = hand verdict per matched pair; bundle_plan.json; scripts/; bench_run1.log to bench_run7.log).

---

# Italy: the decision to contract (determina a contrarre) and what comes before it

Lane w4-decisions-text, sub-lane IT. Results of 28 Nov 2026 (UTC), final bench run of 22:25 on the tender list cut at 1 Jan 2023 (see "Proof check"). Every verdict below is the verdict of the bench card (hackathon/lab/cards/w4/w4dt-it-*.md). Numbers marked "our count" come from our own script, built the same way as the bench.

## The short version

- Italian law (d.lgs. 36/2023 art. 17) makes every buyer sign a "decision to contract" before a purchase. We collected 585,086 officer decisions of 107 towns and provinces and the 953-row register of Regione Lazio, and joined them to the national contract register (ANAC).
- **The decision to contract itself comes too late.** The tender is out 13 days after it in the middle case. For about one decision in ten the tender was already out. Verdict PARTIAL.
- **The tender code (CIG) written in a decision is no warning at all.** Since 2024 the code is issued when the tender is published. Verdict DEAD.
- **What works is one step earlier: the town executive approves the design of a public work and quotes the project code (CUP).** When the code has not been tendered yet, a tender with that exact code follows within a year in 25% of cases (414 of 1,687), in the middle case 56 days later. Verdict **PROVEN**. The same rule on the officers' registers: 26% (51 of 200), 43 days. Verdict **PROVEN**. We read 20 hits of each by hand: 20 of 20 and 18 of 20 are the works of the approved design.
- 473 such predictions are open today (design approved, no tender with the code yet).

## Where the decisions are public, in bulk

1. **Maggioli open-data portal.** https://www.opendata.maggioli.cloud (CKAN; API /api/3/action/package_search and /api/3/action/datastore_search; no key, no login). 194 bodies, 6,384 datasets. Each body has a register of officers' decisions ("Provvedimenti dei dirigenti") and a register of the decisions of the town executive and council ("Provvedimenti organi di indirizzo politico"). Refreshed almost daily: on 28 Nov 2026 the newest row was 1 to 5 days old for 33 bodies and 7 to 24 days old for 42 more. Licence: open data as stated on each dataset page (check that page before re-publishing rows). We took 189 officer registers and 204 political registers. 103 of the 107 bodies with rows since mid-2022 could be matched to a buyer in the national register.
2. **Regione Lazio, register of decisions to contract.** https://www.regione.lazio.it/amministrazione-trasparente/delibere-a-contrarre (one page per decision with the PDF; the whole list as a spreadsheet at https://www.regione.lazio.it/determinazioni/export). 953 rows 2016 to 2026; 252 since 2023, of which 128 are real decisions to contract and 117 are direct awards, renewals or in-house orders. Regione Lazio buys centrally for the region's health bodies.
3. **Tender side.** The national contract register of ANAC (open data, CC BY 4.0, https://dati.anticorruzione.it/opendata): every tender code (CIG) with its publication date and project code (CUP), loaded to 31 Oct 2026. One record per code is open at https://api.anticorruzione.it/apicig/1.0.0/getSmartCig/<CIG>.

**Dates.** The Maggioli files give the day a decision was adopted, not the day it went on the notice board. Two bodies give both days: the gap is 3 days in the middle and 7 days at the third quartile (415 decisions). So we count every officer decision as public 7 days after adoption. For executive decisions the files give no second date; we count them as public 15 days after adoption. That 15 is an assumption, not a measurement. What we can measure: on 28 Nov 2026 the newest executive decision in the file was at most 15 days old for 57 of 111 bodies and at most 30 days old for 79. We also ran the main rule with 30 days instead of 15 as its own bench card (w4dt-it-giunta-project-cup-fresh-d30): still PROVEN, 325 of 1,556 (21%), median lead 68 days. The Lazio date is the day the row entered the public register.

**The bulk tender file has holes.** 3,231 tender codes that ANAC's own code-to-project table links to our signals' project codes are not in the bulk file (most are from 2024 on). The per-code API has them. We asked the API for 1,022 of them (one request a second, the codes of the PROVEN rules first) and got 1,020 records: 933 direct awards (most under 5,000 euro) and 87 other procedures. 63 competitive procedures from 2023 on went into the tender list. They add 25 hits to rule 1 and 2 hits to rule 2 that the bulk file alone would have missed. After that, 13 of the 1,696 scoreable rule-1 signals still have a code we could not check (3 of them are hits anyway) and none of rule 2 (our count). The other 2,209 codes belong mostly to the unfiltered and decision-to-contract rules.

## Rule by rule

### 1. Town executive approves a design for a project code not yet tendered: PROVEN (w4dt-it-giunta-project-cup-fresh)

- **Rule.** If a giunta or council decision approves a design and quotes a CUP that has not yet appeared in any competitive procedure in the national register, expect a competitive procedure quoting that exact CUP within 365 days.
- **Signals.** 2,297 (Jan 2023 to Oct 2026, 91 bodies). 1,687 have a closed window.
- **Followed in the window.** 414 of 1,687 = 24.5% (95% interval 22.6% to 26.7%).
- **Baseline.** There is no clean random-day baseline for a "not yet tendered" rule: days before the approval are empty by construction. The card's test for an identifier rule is that the code is not already out, and it passes (7 of 629 codes). The card's organisation-level lift is 1.00 and is for reference only: these bodies publish some tender in 95% of all one-year windows. Fair comparison (our count): of the signals with a full second year, 258 of 1,011 (25.5%) get their tender in the first year; of those still without one, 50 of 753 (6.6%) get it in the second year.
- **Median lead.** 56 days; middle half 21 to 146; 68% of hits at least 30 days ahead.
- **Knob, how long we wait.** 180 days: 20% (405 of 2,002), median lead 40. 365 days: 24.5% (414 of 1,687), 56. 540 days: 28% (370 of 1,321), 62.5.
- **Second knob, design stage (our count, 365 days).** Final design 28 of 64 (44%, median lead 37 days). Feasibility design 106 of 345 (31%, 68.5 days). Executive design 242 of 1,018 (24%, 50 days). Design brief 23 of 130 (18%, 98 days). Stage not stated 15 of 139 (11%).
- **By sector (our count).** Construction 411 of 1,668. Health buildings (community health houses, clinics) 3 of 13. This is a works signal.
- **By body (our count).** Municipalities 356 of 1,573 (23%, median lead 43 days). Provinces and metropolitan cities 58 of 120 (48%, median lead 161 days). Italy only.
- **Stable.** Before 3 Jan 2025: 25% (295 of 1,184). After: 24% (119 of 503). Not driven by a few towns: 69 of 89 bodies have at least one hit; without the five largest bodies the rate is 21% (271 of 1,273); the median body with 10 or more signals is at 20.5% (our count). The 414 hits are 359 different projects and 359 different tenders.
- **What follows (our count).** Median value 462,000 euro; 72 of 414 above 1 million. 221 + 78 of the 414 tenders are negotiated procedures by invitation, with no public call; 73 are open procedures. 92 of 414 were published by another body (a joint purchasing office), which a name match would miss and the code catches.
- **Why it misses.** Of the 1,696 scoreable signals (our count), 743 have a code that only ever appears on direct awards (small works) and 454 a code that never appears in the register in the period.
- **Without the "not yet tendered" filter** (w4dt-it-giunta-project-cup): PARTIAL. 509 of 2,076 (24.5%), median lead 56 days, but 415 of the 1,066 codes that reach a tender were already in one on or before the signal day, and for 30% of the linked signals the tender was not after the signal. The filter uses only what is public on the signal day. If the register is read 30 days late the filtered rule still gives 23% (459 of 1,963; our count).
- **Worked case 1 (one case).** Comune di Andria. Saw: executive decision no. 188 of 2 Nov 2023 approves the feasibility design of "A.R.I.A., sustainable housing, urban renewal, infrastructure and green areas for Andria Nord", CUP B81B21000790001, 15 million euro (counted public 17 Nov 2023). Signal: https://www.opendata.maggioli.cloud/api/3/action/datastore_search?resource_id=595643cb-8fa7-4cfb-9a38-8c1df1060cf7&filters=%7B%22Numero_Provvedimento%22%3A+%22188%22%2C+%22Data_Approvazione%22%3A+%222023-11-02%22%7D . Predicted: a tender with that code by 16 Nov 2024. Happened: open procedure CIG A03C0B803C published 28 Dec 2023, 11.57 million euro, 41 days later. https://dettaglio-cig.anticorruzione.it/cig/A03C0B803C (bundle W4DT-IT-0072).
- **Worked case 2 (one case).** Comune di Formigine. Saw: executive decision no. 83 of 22 May 2025 approves the feasibility design for the restoration of the "Pieve di San Giacomo Maggiore e Canonica", CUP E17B24000090005 (counted public 6 Jun 2025). Signal: https://www.opendata.maggioli.cloud/api/3/action/datastore_search?resource_id=bd7b7822-6245-4b6b-8880-7a45797678ed&filters=%7B%22Numero_Provvedimento%22%3A+%2283%22%2C+%22Data_Approvazione%22%3A+%222025-05-22%22%7D . Predicted: a tender with that code by 6 Jun 2026. Happened: open procedure CIG B925CB0540 published 19 Nov 2025, 1.0 million euro, 166 days later. https://dettaglio-cig.anticorruzione.it/cig/B925CB0540 (bundle W4DT-IT-0053).
- **What a supplier does.** Pull the registers once a day. On a design approval, note the code, the building and the budget. Check the code in the national register (per-code API, not only the bulk file): if no tender yet, the clock runs. Seven in ten of these tenders are by invitation only, so ask the body's works office to be on its list of firms now. For fit-out and equipment suppliers the works tender is itself the early sign of the later purchase.
- **Who else sees it.** Anyone reading that one town's notice board. As a feed across 190 bodies it exists only if you pull the open-data files. We did not check which commercial tender services do that.
- **Open predictions.** 473 codes have an approved design and no tender in the register yet: out/live_predictions.csv. Ten are saved as "open" bundles.

### 2. Officer approves a design for a project code not yet tendered: PROVEN (w4dt-it-project-approval-cup-fresh)

- **Rule.** If an officer's decision approves a definitive or executive design and quotes a CUP not yet in any competitive procedure, expect a competitive procedure quoting that CUP within 180 days.
- 233 signals of 44 bodies, 200 scoreable. Followed: 51 = 25.5% (95% interval 20% to 32%). Median lead 43 days (middle half 11.5 to 84); 61% of hits at least 30 days ahead. Code already tendered: 2 of 68 (card).
- Baseline: same caution as rule 1. Fair comparison (our count): 44 of 164 (26.8%) get the tender in the first 180 days; of those still without one, 6 of 120 (5.0%) get it in the next 180 days.
- Knob: 90 days 19% (41 of 219), median lead 32; 180 days 25.5% (51 of 200), 43; 365 days 31% (50 of 162), 50.
- Municipalities 41 of 186; provinces 10 of 15 (our count). Before 27 Jun 2025: 29% (41 of 141); after: 17% (10 of 59); the card says it holds, the later sample is small.
- Concentrated (our count): 17 of 41 bodies have a hit; Comune di Alghero and Provincia di Foggia give 24 of the 51 hits. Without those two: 27 of 155 (17.4%), median lead 43 days. Treat rule 2 as a thinner copy of rule 1.
- What follows (our count): 18 open procedures, 29 by invitation without a call, 4 negotiated with a call; median value 516,000 euro. 26 predictions are open today.
- Without the filter (w4dt-it-project-approval-cup): PARTIAL. 72 of 325 (22%), median lead 43 days, but 103 of 178 codes were already in a tender and for 47% of the linked signals the tender was out on or before the signal day. The filter is what makes this a signal. (The earlier run, with tenders back to 2016 in the list, said DEAD at 54%.)
- Worked case (one case): Provincia di Foggia. Saw: officer decision no. 369 of 14 Mar 2023 approving the design for the upgrade of the technical plants of the "G. Marconi" high school in Foggia, CUP F74E21001190002 (counted public 21 Mar 2023). Happened: open procedure CIG 9860936DCD published 1 Jun 2023, 1.02 million euro, 72 days later. https://dettaglio-cig.anticorruzione.it/cig/9860936DCD (bundle W4DT-IT-0130).
- Smaller and later than rule 1: the executive votes first, the officer's decision follows.

### 3. Decision to contract, same body and same object words: PARTIAL (w4dt-it-contrarre-object)

- **Rule.** If a register shows a decision to contract that names no supplier, expect a competitive procedure of the same body with the same object words within 60 days.
- 6,678 signals, 6,457 scoreable. Followed: 493 = 7.6%. Same bodies on random days 1.3%; lift 6.05. Median lead 13 days (middle half 5 to 28). Fails on hit rate and on lead time.
- Tender first: in the 60 days BEFORE the signal a matching tender was already out for 11% of the signals (card). Our count: for 665 of 6,461 (10.3%) the only matching tender was on or before the signal day.
- Knob: 30 days 6.0% (396 of 6,552), lift 8.4; 60 days 7.6% (493 of 6,457), lift 6.05; 120 days 9.0% (567 of 6,266), lift 4.1.
- By sector (our count, 60 days, a slightly stricter match than the card: 447 hits): construction 270 of 2,547 (10.6%); transport 30 of 231; energy 5 of 88; IT 2 of 267; lab 3 of 25; medical 6 of 152; other 131 of 3,151. Municipalities 411 of 6,153 (6.7%); provinces 36 of 308 (11.7%).
- Worked case (one case, from the card): Comune di Garbagnate Milanese signed the decision to contract for the concession of the residential community "Casa Le Scie" on 21 Jun 2023; the open procedure CIG 9816907FEB was published 26 Jun 2023, 5 days later. https://dettaglio-cig.anticorruzione.it/cig/9816907FEB
- Use: a 13-day head start to assemble a bid team, no more. Not a pre-tender signal.

### 4. Decision to contract that names a competitive procedure: PARTIAL (w4dt-it-contrarre-explicit)

- 1,711 signals, 1,641 scoreable. Followed: 251 = 15.3%; same bodies on random days 2.2%, lift 6.95; median lead 13 days (middle half 5 to 27). Fails on lead time.
- Tender first (our count): 393 of 1,643 (23.9%). Knob 30 / 60 / 120 days: 12.4% (207 of 1,672) / 15.3% (251 of 1,641) / 17.9% (282 of 1,576).

### 5. Regione Lazio register of decisions to contract: PARTIAL (w4dt-it-lazio-contrarre-register)

- 128 signals, 123 scoreable. Followed in 60 days: 38 = 31%; lift 6.12 over random days (4.7%); median lead 5.5 days. Fails on lead time only.
- Knob: 30 days 32 of 124 (26%); 60 days 38 of 123 (31%); 120 days 40 of 118 (34%). Tender first (our count): 14 of 123 (11.4%).
- By sector (our count): medical 8 of 43; construction 9 of 34; transport 3 of 6; other 16 of 39. This is the one health-care source here.
- Worked case (one case): Regione Lazio entered on 26 Jun 2026 the decision to contract for the "technological multi-service for the maintenance of the plants of the buildings used by the health bodies of Regione Lazio, edition 4" (https://www.regione.lazio.it/amministrazione-trasparente/delibere-a-contrarre/2032). The open procedure, lot ASL Roma 1, CIG BC74752E36, 252 million euro, was published 21 Jul 2026, 25 days later. https://dettaglio-cig.anticorruzione.it/cig/BC74752E36 (bundle W4DT-IT-0308).
- Use: a few days' notice that a regional framework is coming, with the full specification attached as PDF.

### 6. Decision to contract quoting a CUP: DEAD (w4dt-it-contrarre-cup)

- 1,777 signals; 288 of 1,722 followed (17%); median lead 12 days.
- Why it died: the signal is not ahead. For 57% of the signals that link to a tender, the tender was out on or before the signal day. The decision is signed with, or after, the tender.

### 7. Tender code (CIG) quoted in the decision: DEAD (w4dt-it-contrarre-cig)

- 74 of 2,986 (2.5%).
- Why it died: the code is created when the tender is published. The card: for 87% of the linked signals the tender was out on or before the signal day. Of 579 decisions whose code we found on a competitive procedure from 2023 on, 155 were adopted after the tender, 103 the same day and 246 one to seven days before (our count). 1,903 codes are not in our tender list at all; 505 are only on direct awards.

### 8. Executive "direction to procure" (atto di indirizzo): DEAD (w4dt-it-giunta-indirizzo)

- 489 signals; 10 of 426 followed in 180 days (2.4%).
- Why it died: almost none lead to a tender of the same body with the same object words. The same rule on shifted days gives 6 of 371 and 3 of 279 (our count), so the 2.4% is close to chance.

### 9. Direct-award decisions, counted apart (control, w4dt-it-direct-award-control)

- 14,425 direct-award decisions in the sample; 6,000 scored. 43 of 5,748 (0.8%) are followed by a competitive procedure for the same object. Card verdict PARTIAL (lift 1.49 over a baseline of 0.5%, not clearly above chance), which for a control means: a direct-award decision is the purchase itself, not a forerunner. In Regione Lazio: 13 of 109 direct or renewal rows were followed (our count).

## How often the tender came first

- Decision to contract, object match: about 1 in 10 (11% card, 10.3% our count). Naming a competitive procedure: 23.9% (our count). Quoting a CUP: 57% of linked signals. Quoting the CIG: 87% of linked signals.
- Design approval by the executive, all codes: 30% of linked signals. Design approval by an officer, all codes: 47%. With the "not yet tendered" filter: 0% and 3%.

## Coverage

Of 3,957 competitive procedures the sampled bodies published since March 2023, 1,016 (25.7%) had a matching decision to contract in the register in the 120 days before (our count). The design-approval rule caught 461 of 4,624 competitive procedures of its bodies (10.0%, card). The rest: purchases through joint offices, supplies and services (no CUP), and wording that does not match.

## What contradicts earlier belief

- "The determina a contrarre is the early signal": not in these data. It is a 13-day signal and often late.
- The early, joinable signal is the design approval with a CUP, and it is a works signal, not a supplies signal.
- "The ANAC bulk file is the whole register": no. Codes are missing from it that the per-code API returns, real competitive procedures among them.

- Our own first run tonight: lifts of 13.5, 13.9 and 7.9 for the decision-to-contract rules and a "0.9% on random days" baseline for rule 1. Both were too favourable and are withdrawn (see "Proof check"). The verdicts did not change, except the unfiltered officer rule (DEAD then, PARTIAL now).

## Proof check of the PROVEN cards (asked 22:17 UTC)

- **(a) Early rows in the tender list.** Our first run used a tender list with rows back to 2016, thin before 2023. The bench scores over the list's whole date range, so the random-day baselines were too low. We cut the list at 1 Jan 2023 (41,406 rows: 6,501 in 2023, 10,841 in 2024, 13,865 in 2025, 10,199 in Jan to Oct 2026) and ran the bench again. The three PROVEN cards stayed PROVEN with the same rates. The lifts of the object rules fell: 13.5 to 6.05, 13.9 to 6.95, 7.9 to 6.12; the direct-award control 3.5 to 1.49. The "not yet tendered" filter still checks the full register back to 2016.
- **(b) First-sighting bias.** Rules 1 and 2 are "not yet tendered" rules, so random days before the approval are empty by construction. Our earlier baseline lines (0.9% and 0.8% for "the same codes on random days") had this fault and are withdrawn. The cards do not rest on a baseline: their tests are code not already out (7 of 629; 2 of 68), signal ahead (0%; 3%), hit rate, lead time and the cut date. The like-for-like comparison is in each rule above (25.5% in the first year against 6.6% in the second; 26.8% against 5.0%). Not measured: how often a project code with no design approval reaches a tender in a year. We have no such control group.
- **(c) Hand read, rule 1.** 20 random hits, 15 bodies, 2023 to 2025. 20 of 20: the tender is the works of the approved design (same code, same building or road). All 414 hits by main object of the tender: 388 works, 21 services, 5 supplies.
- **(c) Hand read, rule 2.** 20 random hits, 7 bodies. 18 of 20: the works of the approved design. 1 is the works-supervision service of the same project (Comune di Alghero, museum "Casa Manno", 93,500 euro). 1 is unclear (Provincia di Foggia: the decision is an agreement with the rail operator on road works; the open tender 10 days later is a bridge repair under the same code). Both are out of the bundles. All 51 hits by main object: 49 works, 2 services.
- The 30-day card (w4dt-it-giunta-project-cup-fresh-d30) is rule 1 with a later public date; the same hand read applies.
- No caveat file: the three PROVEN cards hold on the card's own tests. Rule 2 is the weak one (200 signals, two bodies give 24 of 51 hits).

## Evidence and files

- Bundles: /bulk3/runs/prompthack-viran/evidence/w4dt-it-*/ . Signal end = the live open-data row (datastore API) or the Lazio register page; tender end = the ANAC record of the tender code, person fields removed. All valid (validate.py): giunta-project-cup-fresh 32 hits, 12 misses, 10 open; giunta-project-cup 32 hits, 12 misses; project-approval-cup-fresh 30 and 18; project-approval-cup 32 and 12; lazio-contrarre-register 30 and 12; contrarre-explicit 32 and 12; contrarre-object 32 and 12. Misses include cases where the tender came first.
- Pairs: /bulk2/runs/prompthack-viran/work/w4-decisions-text/it/pairs.csv (220 pairs, both ends opened live).
- Signal files: hackathon/lab/signals/w4/w4dt-it-*.json (12). Tender list: hackathon/lab/corpus_extra/w4dt-it-anac-sample.jsonl (41,406 tender codes, 1 Jan 2023 to 31 Oct 2026). Cards: hackathon/lab/cards/w4/w4dt-it-*.md
- Scripts: /bulk2/runs/prompthack-viran/work/w4-decisions-text/it/scripts/ ; our counts: out/analysis.txt, out/fresh_stats.txt, out/robust.txt, out/handread.txt (the 2 x 20 hits read by hand) ; open predictions: out/live_predictions.csv
- Personal data: names with a title, e-mail addresses and personal tax codes are replaced by "[name removed]" and the like in every signal text, tender title, pair and bundle text; supplier names are cut from direct-award texts. The raw register downloads (dl/) and two raw working files (out/determine.jsonl, out/classified*.jsonl) keep the registers' public wording and are not deliverables.
- Limits: municipal dates are adoption dates plus an allowance; the national register ends 31 Oct 2026; the tender list still lacks codes we could not fetch in time (see "The bulk tender file has holes"); 103 bodies are those on one vendor's portal, not a random sample of Italy.

---

# Lane w4-decisions-text, sub-lane FRNL: written decisions about the procurement itself (France, Netherlands)

Status: final numbers, 28 Nov 2026 20:48 UTC. Lane lead, 22:15 UTC, after the wave lead asked for a hand check of every PROVEN card: NL-1 keeps its bench card (PROVEN) but is SHOWN AS PARTIAL (caveat file hackathon/wave4/caveats/w4dt-frnl-nl-procurement-strategy.json): 20 card hits, 15 the same purchase under the stricter hand-read join, 7 of the 20 within a week, 9 of 117 with the call in the year before; with 15 hits our estimate of the lower end of the lift is about 1.0. FR-1 holds: 96 of its automatic matches were read, 76 are the same purchase (about 4 in 5); with the hit count cut by that share the rate is still about 15% against 4.3% on random days (lift about 3.5). The tender lists are even over time (BOAMP Brittany 6,311 to 8,510 notices a year 2021 to 2026; TenderNed 22,362 to 25,902 a year 2022 to 2026) and neither rule is a first-sighting rule. Every rule below is scored on the bench (cards in hackathon/lab/cards/w4/w4dt-frnl-*). Verdicts are the bench verdicts.

The rule shape: a public body publishes a written decision that says "we will now tender X". The tender for X follows.
The join is strict: same body, same named object, tender published after the day the decision was public.

## Short answer

| Rule | Verdict | Signals in file (scored) | Tender followed | Same bodies, random days | Same bodies, same time before | Lift over random days | Median lead |
|---|---|---|---|---|---|---|---|
| FR-1 France: decision to launch a procurement | PROVEN | 694 (413) | 81 of 413 = 19.6% | 4.3% | 7.3% | 4.44 (2.73 to 7.23) | 31 days |
| FR-2 France: programme or final design approved | PARTIAL | 505 (305) | 29 of 305 = 9.5% | 5.2% | 8.5% | 1.81 (1.01 to 3.24) | 52 days |
| FR-3 France: joint purchasing group voted | PARTIAL | 856 (504) | 47 of 504 = 9.3% | 3.5% | 3% | 2.59 (1.53 to 4.38) | 45 days |
| FR-4 France control: award decisions | DEAD | 2,993 (1,886) | 108 of 1,886 = 5.7% | 6.1% | 18.4% | 0.94 (0.73 to 1.21) | not a lead |
| NL-1 Netherlands: tender strategy or tender documents on the agenda | PROVEN | 211 (116) | 20 of 116 = 17.2% | 5.2% | 11.2% | 3.13 (1.35 to 7.25) | 41 days |
| NL-2 Netherlands: decision or proposal to tender | PARTIAL | 274 (205) | 32 of 205 = 15.6% | 4.6% | 16.1% | 3.29 (1.66 to 6.54) | 25.5 days |
| NL-3 Netherlands: any other paper titled with a tender | PARTIAL | 648 (455) | 47 of 455 = 10.3% | 5.6% | 13% | 1.82 (1.15 to 2.89) | 88 days |
| NL-4 Netherlands control: papers about an award | DEAD | 325 (234) | 9 of 234 = 3.9% | 9.1% | 21.8% | 0.44 (0.21 to 0.92) | not a lead |

- The French launch decision is the one clean result. One in five is followed by the body's own call, about a month later.
- The Dutch papers are weaker than the bench verdict suggests. For NL-2 and NL-3 a matching tender is as common in the year before the paper as in the year after it. For NL-1 it is 11.2% before against 17.2% after, on 20 hits. 30 of the 99 Dutch hits come inside a week.
- Both controls behave as they should: after an award paper the tender is behind, not ahead.
- Hand-checked pairs: 159 (France 120, Netherlands 39). Evidence bundles: 227 (France 152, Netherlands 75).

## France: what the source is

- Source: Mégalis Bretagne open data, the national "Délibérations" (SCDL) format. https://www.data.gouv.fr/datasets/deliberations-des-organismes-adherents-de-megalis-bretagne/ . One CSV per year, one row per act, with a link to the stamped PDF. Licence Ouverte 2.0. No key, no login.
- Sample: every act of every member body, 2023-01-01 to 2026-11-27: 409,292 acts of 1,983 bodies (communes, inter-communal bodies, syndicates). One region (Brittany).
- Signal date: the later of the meeting date and the day the prefecture received the act. Both are in the open data and stamped on the PDF.
- We checked that this is the public day. The open-data server gives a file date for each PDF. For the 2,610 acts of the three rule classes it is the same day as our signal date in 2,596 (99.5%), one day earlier in 4, up to a week later in 6, more than 30 days later in 4. For the 8 of these that are in the bench files we use the later date.
- Tender side: every BOAMP notice of the four Breton departments since 2021 (46,971 notices, 31,827 calls for tenders; BOAMP open-data API, Licence Ouverte) plus the TED mirror (2,595 calls of these bodies).
- Classes are set by fixed word rules on the object line, before any tender was looked at. 410 bodies whose name is not unique (for example "CCAS") are left out (230 acts). Acts whose object line names nothing are left out by a fixed rule (1,310 of 6,358).
- Limits. BOAMP is not all French publicity: small tenders can be published only on the buyer platform or in a local paper, so the measured hit rate is a floor. One region only. Large cities do not vote each launch: Brest (city and metropole, own open-data file) has 22,989 acts since 2023 and only 7 distinct launch-type decisions. The rule lives in small and mid-sized bodies.

## Rule FR-1: decision to launch a procurement. Verdict PROVEN

- Rule: if a local authority votes or signs a decision to launch a consultation, a tender procedure or a design contest for a named object, expect its call for tenders for that object within 365 days.
- Signals issued: 856 launch acts; 694 in the bench file; 413 can be scored (window closed, body found as a buyer).
- Followed by a tender in the window: 81 of 413 = 19.6% (95% interval 16.1% to 23.7%).
- Baseline: the same bodies on random days 4.3%. Matched bodies without the signal 1.5%. Same bodies in the same length of time before the signal 7.3%. Lift over random days 4.44 (2.73 to 7.23).
- Lead: median 31 days, middle half 9 to 82 days. 16 of the 81 hits come inside 7 days. 51.9% give 30 days or more.
- Knob (how long we wait): Cautious 180 days: 17.3% (83 of 480), lift 6.7. Balanced 365 days: 19.6% (81 of 413), lift 4.44. Wide 540 days: 21.7% (73 of 336), lift 3.12.
- Holds over time: before 2025-03-18 20.1% (58 of 289), after 18.6% (23 of 124).
- Our own count with a stricter join (title words only; made before the 8 date corrections above): 79 of 523 = 15.1%; 22.8% among bodies that publish any call on BOAMP or TED. The matching tender came in the year BEFORE the decision in 23 of 523 (4.4%).
- By sector (own count, n / hits / tender came first): construction 282 / 34 / 8; other 194 / 34 / 13; energy 16 / 2 / 0; transport 14 / 7 / 2; medical 13 / 1 / 0; IT 3 / 0 / 0; lab 1 / 1 / 0. Country: France only (Brittany).
- By year (n / hits): 2023 124 / 16; 2024 200 / 32; 2025 199 / 31.
- Checked by reading: we read 96 automatic matches. 76 are the same purchase, 20 are not or are doubtful. So about 4 in 5 automatic hits are real. 73 are in pairs.csv. 3 were dropped when the evidence was built; one of them because the PDF on the server is dated after the tender.
- Worked case 1. Saw 2023-05-31: Golfe du Morbihan - Vannes agglomération, decision "transport des scolaires dans le cadre d'activités sportives, culturelles ... : lancement du marché" (https://data.megalis.bretagne.bzh/OpenData/200067932/Deliberation/2023/420811/e6741b368342e381b704d1df0c0554c5d089f7bcc4e5200715a2ccc8252f2cec.pdf). Predicted: its call for school transport within 365 days. Happened 2023-07-01, 31 days later: BOAMP 23-89511, framework for exactly this transport (https://www.boamp.fr/pages/avis/?q=idweb:23-89511).
- Worked case 2 (medical waste). Saw 2024-07-04: SMITRED Ouest d'Armor, "Transport et traitement DASRI - lancement consultation" (https://data.megalis.bretagne.bzh/OpenData/252203161/Deliberation/2024/674135/94756fbc4ba5cf2c938d1612aa6e6eb2932b0c3d3f08b68873853f4037ed58f2.pdf). Predicted: its call for this waste service within 365 days. Happened 2024-09-24, 82 days later: TED 572486-2024, transport and treatment of infectious care waste, 2 lots (https://ted.europa.eu/en/notice/-/detail/572486-2024).
- What a supplier does with it: watch the yearly CSV (it is refreshed often) for the launch words. On a hit there is about a month, sometimes three, to read the decision (it gives the object, often the budget and the procedure), call the buyer and prepare.
- Who else can already see it: anyone. The file is open, but it is a list of all acts of all kinds (409,292 in the period); only 856 are launch decisions. We found no tender-alert service that reads it.

## Rule FR-2: approval of the programme or final design. Verdict PARTIAL

- Rule: if a local authority approves the programme, the final design (APD) or a design contest for a named project, expect its call for tenders for that project within 365 days.
- Signals issued: 605; 505 in the bench file; 305 can be scored (window closed, body found as a buyer).
- Followed by a tender: 29 of 305 = 9.5% (95% interval 6.7% to 13.3%).
- Baseline: the same bodies on random days 5.2%. Matched bodies without the signal 0.4%. Same bodies in the same length of time before the signal 8.5%. Lift over random days 1.81 (1.01 to 3.24).
- Lead: median 52 days, middle half 26 to 129 days. 2 of the 29 hits come inside 7 days. 69% give 30 days or more.
- Knob: Cautious 180 days: 8.3% (30 of 360), lift 3.36. Balanced 365 days: 9.5% (29 of 305), lift 1.81. Wide 540 days: 9.2% (24 of 262), lift 1.21.
- Holds over time: before 2025-01-28 7.9% (17 of 214), after 13.2% (12 of 91).
- Why only partial (bench: fails: hit rate (9.5%, 95% interval 6.7% to 13% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.81 (95% interval 1.01 to 3.24) over a baseline of 5.2%; need 1.5 with the lower end above 1.2)). A programme approval is followed first by the design contract and only later by the works. The works call often names the building differently. And 26 of 390 (6.7%, own count) already had a matching call in the year before: the design tender came first.
- By sector (own count, n / hits / tender first): construction 269 / 20 / 20; other 100 / 5 / 3; medical 13 / 0 / 1; energy 6 / 1 / 1; IT 1 / 0 / 0; transport 1 / 1 / 1.
- Checked by reading: 36 automatic matches read, 25 are the same project. 24 are in pairs.csv (all we could confirm; fewer than 30 exist).
- Worked case. Saw 2024-02-05: Lorient Agglomération, "Modernisation du parc des expositions, approbation du programme" (https://data.megalis.bretagne.bzh/OpenData/200042174/Deliberation/2024/564643/468b44c8f0ee63efe3d3030476d6e9c09017796c94f5b1c616fd9678405005ed.pdf). Predicted: a call for this project within 365 days. Happened 2024-03-28, 52 days later: BOAMP 24-36174, design team for the modernisation of the Parc des Expositions (https://www.boamp.fr/pages/avis/?q=idweb:24-36174).
- What a supplier does with it: a good early list of building projects with a named site. Expect the architect call first, the works later.
- Who else can already see it: same open file as FR-1.

## Rule FR-3: joint purchasing group (groupement de commandes). Verdict PARTIAL

- Rule: if a local authority votes a joint purchasing group for a named purchase, expect its own call for tenders for that purchase within 365 days.
- Signals issued: 1,149; 856 in the bench file; 504 can be scored (window closed, body found as a buyer).
- Followed by a tender: 47 of 504 = 9.3% (95% interval 7.1% to 12.2%).
- Baseline: the same bodies on random days 3.5%. Matched bodies without the signal 1.1%. Same bodies in the same length of time before the signal 3%. Lift over random days 2.59 (1.53 to 4.38).
- Lead: median 45 days, middle half 20.5 to 135 days. 6 of the 47 hits come inside 7 days. 66% give 30 days or more.
- Knob: Cautious 180 days: 8% (48 of 604), lift 4.16. Balanced 365 days: 9.3% (47 of 504), lift 2.59. Wide 540 days: 10.7% (46 of 431), lift 2.24.
- Holds over time: before 2025-01-06 9.6% (34 of 354), after 8.7% (13 of 150).
- Why only partial (bench: fails: hit rate (9.3%, 95% interval 7.1% to 12% (lower end must reach 10%))). In a group one member (the coordinator) publishes the tender. Every member votes the same convention, so most signals are from members that never publish. The signal is real but the buyer to watch is the coordinator named in the convention.
- By sector (own count, n / hits / tender first): other 363 / 18 / 6; construction 169 / 5 / 5; transport 44 / 4 / 1; IT 36 / 1 / 0; energy 30 / 3 / 0; lab 1 / 0 / 0; medical 1 / 0 / 0.
- Checked by reading: 44 automatic matches read, 25 are the same purchase. 23 are in pairs.csv (all we could confirm; fewer than 30 exist).
- Worked case. Saw 2024-07-02: Saint-Brieuc Armor Agglomération, "Renouvellement du groupement de commandes pour la fourniture de denrées alimentaires biologiques" (https://data.megalis.bretagne.bzh/OpenData/200069409/Deliberation/2024/671811/44bbe1e83d16e7e31a6b3e589dfa9d2e00eb3a4a5aa0baf936602c62fa189152.pdf). Predicted: its call for organic food supply within 365 days. Happened 2024-10-13, 103 days later: BOAMP 24-115771 (https://www.boamp.fr/pages/avis/?q=idweb:24-115771).
- What a supplier does with it: recurring supplies (food, fuel, meal vouchers, cleaning) bought together by a town and its satellites. The vote says who joins and when the old contract ends.
- Who else can already see it: same open file as FR-1.

## Control FR-4: decisions that award or sign a contract. Verdict DEAD (as it should be)

- Rule tested: after an award decision, a call for the same object within 365 days.
- 3,748 award acts; 2993 in the bench file; 1886 can be scored (window closed, body found as a buyer). 108 of 1886 = 5.7% (95% interval 4.8% to 6.9%) had a call after. the same bodies on random days 6.1%. Matched bodies without the signal 0.9%. Same bodies in the same length of time before the signal 18.4%. Lift over random days 0.94 (0.73 to 1.21).
- The tender came FIRST: 18.4% had the matching call in the year before the decision (bench), 12.8% in our stricter count (307 of 2,400), against 4.1% after.
- What it tells: the join is not fooled by the calendar. Award decisions look back; launch decisions look forward. A rule that reads any council decision naming a purchase mixes both and loses most of the lead.

## Netherlands: what the source is

- Source: openbesluitvorming.nl (council papers of municipalities, provinces and water boards, collected from iBabs, Notubiz, GemeenteOplossingen and Parlaeus). Search API https://openbesluitvorming.nl/api/search , record API https://openbesluitvorming.nl/api/entities/<id> . Open, no key, 60 requests a minute. We did not find a licence line on the site.
- Sample: every document found by full-text search for nine tender words, 2022-01 to 2026-11-28: 7,877 documents of 311 bodies (7,605 municipal, 142 provincial, 130 water board). We did not redo the wave-3 budget ("krediet") titles.
- Signal: documents whose TITLE carries a tender word, in four fixed classes set before any tender was looked at: tender strategy or tender documents (561 titles), decision or proposal to tender (597), other paper titled with a tender (1,160), award (602, control). Titles about questions, motions, policy, evaluation or results are left out.
- 2,117 of these 2,920 titles name an object. Several papers of one decision are merged (same body, same class, shared object word, within 90 days; first one kept): 1,458 signals from 286 bodies.
- Tender side: every TenderNed publication 2022-01-01 to 2026-11-28 (122,355, of which 38,535 calls; open API, CC-0 on data.overheid.nl) plus the TED mirror. Built as hackathon/lab/corpus_extra/w4dt-frnl-tenderned.jsonl. 269 of the 286 bodies have at least one call.
- Signal date, and a finding about it. The site shows the date of the meeting the paper is attached to. That is NOT always the day the paper was public. We fetched the record of every signal (1,530 records). 854 carry a file date. In 287 of these (34%) the file was put on line only after the meeting date: median 12 days later, 105 more than 30 days, 43 more than 180 days. We use the later of the two dates. For Notubiz the bound comes from the running document number (a file with a higher number already existed on that day). 676 records have no file date; there the meeting date stands, and each signal says which basis it has.
- Example of the date problem: Gemeente Tilburg, "Collegenota Aanbesteding Huurteam" is attached to the meeting of 2025-03-31, but the file was added about six months later (not before 2025-10-02 by its number; last changed 2026-09-01). With the meeting date the lead to TED 155079-2026 (2026-03-05) would read 339 days. We count 154.
- No Finnish (Hilma) dates are used anywhere in this sub-lane.
- Limits. Title words only. Regional purchases tendered by a lead municipality or a regional body are missed (the join needs the same body). TenderNed buyers were mapped for municipalities, provinces and water boards only.

## Rule NL-1: tender strategy or tender documents on the council agenda. Verdict PROVEN

- Rule: if a Dutch municipality, province or water board puts a tender strategy, purchasing strategy or tender documents for a named purchase on its agenda, expect its call for tenders for that purchase (TenderNed or TED) within 365 days.
- Signals issued: 211 in the bench file; 116 can be scored (window closed, body found as a buyer). 117 bodies.
- Followed by a tender: 20 of 116 = 17.2% (95% interval 11.5% to 25.1%).
- Baseline: the same bodies on random days 5.2%. Matched bodies without the signal 1.9%. Same bodies in the same length of time before the signal 11.2%. Lift over random days 3.13 (1.35 to 7.25).
- Lead: median 41 days, middle half 3 to 170.2 days. 7 of the 20 hits come inside 7 days. 55% give 30 days or more.
- Knob: Cautious 180 days: 16.1% (23 of 143), lift 6.88. Balanced 365 days: 17.2% (20 of 116), lift 3.13. Wide 540 days: 21.4% (19 of 89), lift 2.69.
- Holds over time: before 2025-04-15 17.1% (14 of 82), after 17.7% (6 of 34).
- How strong really: it passes every threshold, but thinly. 20 hits; the lower end of the lift is 1.35. Our own stricter count: 15 of 117 = 12.8% after, 9 of 117 = 7.7% with the matching call in the year BEFORE. 6 of the 15 hits come inside 14 days.
- With the meeting date instead of the public date the bench gave 21 of 117 = 17.9%, lift 3.05, lead 39 days: the same picture.
- By sector (own count, n / hits / tender first): other 103 / 13 / 8; transport 6 / 0 / 0; construction 5 / 1 / 1; medical 2 / 0 / 0; energy 1 / 1 / 0. 55 of the 117 are social-care purchasing (4 hits): these are bought per region, so the own-body join misses them.
- By body (n / hits): municipalities 115 / 15; water boards 2 / 0. By year: 2023 31 / 6; 2024 37 / 2; 2025 49 / 7.
- Worked case. Saw 2026-02-24: Hoogheemraadschap van Delfland, "Voorstel: Inkoopstrategie project Waterzuivering Vergulde Hand" (https://openbesluitvorming.nl/api/entities/document:ibabs:waterschap:hoogheemraadschap_van_delfland:6382497e-0902-4b74-8f96-b34fe5ff79ea). The paper says the tender should start at the end of the second quarter. Predicted: its call for this treatment plant within 365 days. Happened 2026-07-01, 127 days later: TED 451776-2026 "Project Waterzuivering Vergulde Hand" (https://ted.europa.eu/en/notice/-/detail/451776-2026).
- What a supplier does with it: the strategy paper gives lots, award criteria, the planning and often the budget months before the notice. Worth reading for every body you sell to. Do not expect it to be early every time.
- Who else can already see it: anyone; the site has a public full-text search. It is not a tender portal, and we did not check whether tender-alert services read it.

## Rule NL-2: decision or proposal to tender. Verdict PARTIAL

- Rule: if a Dutch municipality, province or water board publishes a decision or proposal titled with the tendering of a named purchase, expect its call for tenders for that purchase within 365 days.
- Signals issued: 274 in the bench file; 205 can be scored (window closed, body found as a buyer). 111 bodies.
- Followed by a tender: 32 of 205 = 15.6% (95% interval 11.3% to 21.2%).
- Baseline: the same bodies on random days 4.6%. Matched bodies without the signal 4.2%. Same bodies in the same length of time before the signal 16.1%. Lift over random days 3.29 (1.66 to 6.54).
- Lead: median 25.5 days, middle half 4 to 101.8 days. 11 of the 32 hits come inside 7 days. 43.8% give 30 days or more.
- Knob: Cautious 180 days: 12.4% (30 of 243), lift 4.12. Balanced 365 days: 15.6% (32 of 205), lift 3.29. Wide 540 days: 15.7% (27 of 172), lift 1.6.
- Holds over time: before 2025-01-28 14% (20 of 143), after 19.4% (12 of 62).
- Why only partial (bench: fails: lead time (median 25.5 days (need 30))). The college often decides in the same week the notice goes out, so the paper is no warning. And the paper is as often behind the tender as ahead of it: our own count is 25 of 207 = 12.1% with a call in the year after, 27 of 207 = 13.0% with a call in the year BEFORE (the bench says 15.6% after, 16.1% before).
- The title does not tell the direction. We read the text: of 199 such papers with text, 66 use award words (provisional award, award advice). Those had the tender before in 16 cases and after in 9. The other 133 had it after in 15 and before in 10. One of our first pairs was such a paper: Gemeente Nijmegen, "Collegevoorstel Aanbesteding Warme drankenvoorzieningen" (2023-04-04) is the award of a finished tender; the call 201 days later was a new tender. We removed it.
- 31 of the 207 are about choosing the council's accountant: 0 hits (bought through another channel or below our view).
- By sector (own count, n / hits / tender first): other 152 / 20 / 18; construction 21 / 3 / 5; energy 13 / 0 / 1; transport 8 / 0 / 1; IT 7 / 1 / 1; medical 6 / 1 / 1.
- By body (n / hits): municipalities 201 / 25; provinces 3 / 0; water boards 3 / 0. By year: 2023 81 / 9; 2024 61 / 7; 2025 65 / 9.
- Worked case 1 (IT). Saw 2023-05-09: Gemeente Elburg, "Collegevoorstel Aanbesteding van licenties voor systeemsoftware en standaard gemeentelijke software" (https://openbesluitvorming.nl/api/entities/document:ibabs:gemeente:elburg:9fdfd420-47cb-4510-b479-63bc5451c025). Predicted: its call for these licences within 365 days. Happened 2023-07-07, 59 days later: TenderNed 303206 (https://www.tenderned.nl/aankondigingen/overzicht/303206).
- Worked case 2 (IT). Saw 2025-03-25: Gemeente Katwijk, college paper "Europese aanbesteding financieel systeem" (https://openbesluitvorming.nl/api/entities/document:notubiz:gemeente:katwijk:15274042); it lists the steps up to the notice on TenderNed. Happened 2025-07-09, 106 days later: TED 447224-2025 "Financieel systeem" (https://ted.europa.eu/en/notice/-/detail/447224-2025).
- What a supplier does with it: use it as a trigger to look, not as a forecast. If the text says "start" or gives a planning, a notice follows; if it says "gunning", the chance is gone.
- Who else can already see it: same as NL-1.

## Rule NL-3: any other council paper titled with a tender. Verdict PARTIAL

- Rule: if any other council document (letter to the council, annex, planning) is titled with the tendering of a named purchase, expect the body's call for that purchase within 365 days.
- Signals issued: 648 in the bench file; 455 can be scored (window closed, body found as a buyer). 219 bodies.
- Followed by a tender: 47 of 455 = 10.3% (95% interval 7.9% to 13.5%).
- Baseline: the same bodies on random days 5.6%. Matched bodies without the signal 1.8%. Same bodies in the same length of time before the signal 13%. Lift over random days 1.82 (1.15 to 2.89).
- Lead: median 88 days, middle half 6.5 to 171.5 days. 12 of the 47 hits come inside 7 days. 63.8% give 30 days or more.
- Knob: Cautious 180 days: 7.5% (41 of 548), lift 2.37. Balanced 365 days: 10.3% (47 of 455), lift 1.82. Wide 540 days: 11.8% (45 of 380), lift 1.59.
- Holds over time: before 2025-02-03 9.8% (31 of 318), after 11.7% (16 of 137).
- Why only partial (bench: fails: hit rate (10%, 95% interval 7.9% to 13% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.82 (95% interval 1.15 to 2.89) over a baseline of 5.6%; need 1.5 with the lower end above 1.2)). Many of these papers report on a tender that is running or finished. Own count: 34 of 458 = 7.4% after, 41 of 458 = 9.0% BEFORE.
- By sector (own count, n / hits / tender first): other 313 / 22 / 30; transport 54 / 2 / 0; construction 46 / 6 / 10; medical 22 / 0 / 1; energy 16 / 1 / 0; IT 7 / 3 / 0.
- By body (n / hits): municipalities 430 / 32; provinces 18 / 1; water boards 10 / 1. By year: 2023 145 / 10; 2024 169 / 14; 2025 144 / 10.
- Worked case (energy). Saw 2024-04-26: Gemeente Utrecht, letter to the council "Aanbesteding warmtesysteem Papendorp en Groenewoud" (https://openbesluitvorming.nl/api/entities/document:ibabs:gemeente:utrecht:b8630d37-7c89-4bad-8f33-2f1a436e54b6): the college has decided to start the tender of the heat system. Happened 2024-09-29, 156 days later: TenderNed 351156 "Warmtesysteem Papendorp" (https://www.tenderned.nl/aankondigingen/overzicht/351156).
- What a supplier does with it: when it is early it is very early (a quarter of the hits give more than 170 days). But only one paper in ten is followed at all.
- Who else can already see it: same as NL-1.

## Control NL-4: papers titled with an award (gunning). Verdict DEAD (as it should be)

- 325 signals in the bench file; 234 can be scored (window closed, body found as a buyer). 9 of 234 = 3.9% (95% interval 2% to 7.2%) had a call after. the same bodies on random days 9.1%. Matched bodies without the signal 1.8%. Same bodies in the same length of time before the signal 21.8%. Lift over random days 0.44 (0.21 to 0.92).
- The tender came FIRST: 47 of 237 = 19.8% had the matching call in the year before (own count), against 9 of 237 = 3.8% after.

## What we checked by reading (Netherlands)

- First build: 130 automatic matches read (strategy 43, decision 35, mention 52). 49 had a lead under 14 days; we left those out of the pairs. Of the other 81 we judged 47 to be the same purchase.
- Then we read the document text of each: 3 were papers about an award or about trouble with a finished tender, not a decision to tender. 44 left.
- After merging repeated papers and correcting the dates, 39 are in pairs.csv (strategy 10, decision 12, mention 17). They point to 34 different tenders of 27 bodies: one tender is often announced by several papers. Fewer than 30 true hits per rule exist in this sample.

## Evidence

- Bundles under /bulk3/runs/prompthack-viran/evidence/ , all pass validate.py:
  - w4dt-frnl-fr-launch-deliberation: 85 (73 hits, 12 misses)
  - w4dt-frnl-fr-programme-approval: 34 (24 hits, 10 misses)
  - w4dt-frnl-fr-groupement-commandes: 33 (23 hits, 10 misses)
  - w4dt-frnl-nl-procurement-strategy: 22 (10 hits, 12 misses)
  - w4dt-frnl-nl-tender-decision: 24 (12 hits, 12 misses)
  - w4dt-frnl-nl-tender-mention: 29 (17 hits, 12 misses)
- pairs.csv: 159 pairs, each read by hand, both ends opened on 28 Nov 2026, dates read from the page or record. Median lead of the pairs: FR-1 24 days, FR-2 74.5, FR-3 56, NL-1 125, NL-2 82, NL-3 106. The pairs are the cleaner cases; the bench numbers above are the full lists.
- French signals are scanned PDFs; the quotes come from OCR of the stamped act. Dutch signals are the saved API records. No personal names in quotes or pairs.

## Things that contradict or sharpen earlier claims

- "A council decision naming a purchase predicts the tender" is only true for decisions that START the purchase. Award-type decisions are behind the tender in both countries (France 18% before against 5.7% after; Netherlands 20% before against 4% after).
- In the Netherlands the meeting date is not a safe public date: one paper in three with a file date went on line after the meeting it is filed under. Wave-3 style leads computed from meeting dates are too long for those.
- A Dutch title "Aanbesteding X" does not say whether the tender is coming or done; one third of such papers are about the award.
- In France the date is safe: the stamped date and the file date agree in 99.5% of acts.

---

# Germany: council papers that approve a purchase or its tender (lane w4-decisions-text, sub-lane DE)

Status FINAL, 22:31 UTC, 28 Nov 2026 (all final bench cards in). The signal lists are complete: every paper of every body named below, hits and misses. One exception: the control file (award decisions) leaves Dresden out, see that section.

## Short answer

- Bench verdicts (the bench card is the verdict; PROVEN is the bench's word for a rule that passes every fixed threshold):
  - **Tender authorised: PROVEN**. 57/220 = 26% followed by a matching tender within a year; the same bodies on random days 12%; lift 2.23 (95% 1.46 to 3.41); median lead 58 days.
  - **Purchase approved: PROVEN** on the card, **shown as PARTIAL by our own caveat** (see proof check). 56/332 = 17% followed by a matching tender within a year; the same bodies on random days 7%; lift 2.41 (95% 1.53 to 3.8); median lead 93.5 days.
  - **Need established (Bedarfsfeststellung): PARTIAL**. 25/82 = 30% followed by a matching tender within a year; the same bodies on random days 17%; lift 1.79 (95% 1.01 to 3.18); median lead 151 days. Why not proven: beats the same organisations on random days (lift 1.79 (95% interval 1.01 to 3.18) over a baseline of 17%; need 1.5 with the lower end above 1.2).
  - **Fire and rescue purchases (subset of the first two): PARTIAL**. 15/59 = 25% followed by a matching tender within a year; the same bodies on random days 10%; lift 2.48 (95% 1.05 to 5.85); median lead 66 days. Why not proven: beats the same organisations on random days (lift 2.48 (95% interval 1.05 to 5.85) over a baseline of 9.7%; need 1.5 with the lower end above 1.2).
  - **Control, award decision: PARTIAL**. 42/255 = 16% followed by a matching tender within a year; the same bodies on random days 11%; lift 1.52 (95% 0.98 to 2.38); median lead 113 days. Why not proven: beats the same organisations on random days (lift 1.52 (95% interval 0.98 to 2.38) over a baseline of 11%; need 1.5 with the lower end above 1.2).
  - By sector, rules 1 to 3 together: construction PARTIAL (17/79), transport PROVEN (21/98), it PARTIAL (9/31), energy PARTIAL (2/19), other PROVEN (62/314). Medical and lab: too few signals for a file. Our caveats show transport and other as PARTIAL (see proof check).
- The bench counts automatic matches. Checked by eye, the same-object rate is lower: tender authorised 50/220, purchase approved 30/332, need established 14/82. The random-day baseline has the same kind of chance matches in it, so the lift suffers less than the raw hit rate; the raw hit rate is an upper reading. Where the checked numbers fall under a bench line we filed a caveat (see proof check).
- The control group (papers that award the contract) behaves as expected: the tender was usually already out.
- Medical and laboratory purchases are almost absent: 15 of 832 pre-tender signals. German municipal hospitals are separate companies and do not put purchases before the council. The signal is about vehicles (fire and rescue, municipal fleet), construction, school and office IT, services.
- Country: Germany only. All numbers are for Germany.

## Proof check of the PROVEN cards (done 22:20 UTC, before the final)

- Read by hand: every automatic hit of rules 1 to 3 (57 + 56 + 25 = 138) and the 42 "tender only before" cases, paper title against tender title and buyer. The pairs in pairs.csv were read a second time (paper title against the tender title, the doubtful ones against the saved tender text); one was taken out as unclear (W4DT-DE-0114: paper says 16 vehicles, tender says 10).
- `w4dt-de-tender-authorised`: **PROVEN holds.** 50 of 57 hits are the same purchase (88%), 5 a different purchase, 2 unclear. Counting only the 50: 50/220 = 23% (95% interval 18% to 29%; the line is 10%). Lift with the wrong matches taken out of the hits and left in the baseline: about 1.96, lower end about 1.28 (the line is 1.2). It holds, with little room on the lift.
- `w4dt-de-purchase-approved`: card says PROVEN, **show as PARTIAL**. 17% on the card (56/332). Read by hand, 30 of the 56 hits are the same purchase, 15 are a different purchase and 11 are unclear. That leaves 30/332 = 9% (95% interval 6% to 13%), so the lower end is under the 10% line. Caveat file: `hackathon/wave4/caveats/w4dt-de-purchase-approved.json`.
- `w4dt-de-preaward-transport`: card says PROVEN, **show as PARTIAL**. 21% on the card (21/98). In the lane's own join of the same signals 12 of 23 hits are the same purchase when read by hand, 7 are a different purchase and 4 are unclear. That leaves 12/103 = 12% (95% interval 7% to 19%), lower end under the 10% line. Caveat file: `hackathon/wave4/caveats/w4dt-de-preaward-transport.json`.
- `w4dt-de-preaward-other`: card says PROVEN, **show as PARTIAL**. 20% on the card (62/314). In the lane's own join of the same signals 54 of 72 hits are the same purchase when read by hand, 13 are a different purchase and 5 are unclear. The hit rate still passes (54/342 = 16%), but with the wrong matches taken out the lower end of the lift over random days falls from 1.53 to about 1.15, under the 1.2 line. Caveat file: `hackathon/wave4/caveats/w4dt-de-preaward-other.json`.
- `w4dt-de-tender-authorised-ted-only`: card says PROVEN, **show as PARTIAL**. 15% on the card (35/239). 30 of the 35 hits were read by hand: 28 same purchase, 1 different, 1 unclear; the rest could not be read. With 28 to 33 true hits the lower end of the hit rate is 8% to 10%, on or under the 10% line. The full rule w4dt-de-tender-authorised (TED plus national register) holds. Caveat file: `hackathon/wave4/caveats/w4dt-de-tender-authorised-ted-only.json`.
- Trap (a), a few early rows in the tender file: not present. The national register file starts on 2022-04-09 at full volume: 84,727 notices in 2022 (from 9 April), 116,076 in 2023, 99,227 in 2024, 96,203 in 2025, 74,391 in 2026 (to 27 November). German TED notices: 58,444 / 68,625 / 88,077 / 88,042 / 84,173. Tenders of our 41 bodies per year (national + TED): 2022 about 4,400, 2023 4,900, 2024 4,700, 2025 5,500, 2026 3,700. The random days are drawn over the same period as the signals.
- Trap (b), first-sighting rules: does not apply. Each paper is its own dated event and a body has many of them over the whole period, so random days before and after are equally possible. The bench's mirror check agrees: for rule 1 the same window BEFORE the paper holds a matching tender in 14% of cases, against 26% after.
- Trap (c), names: the bench matched all 38 bodies of rule 1 by exact name, none by a name inside another name. The wrong matches found by hand are wrong objects (a place name or a generic word pair shared with an unrelated tender of the same body), mostly Dresden district budget papers and long Köln and Düsseldorf project titles.
- Bundles: they hold only hits read as the same purchase. One bundle was removed (W4DT-DE-0114, see above). No wrong case was found in the rest.

## What was measured

- Source: the council information systems (Ratsinformationssysteme) of 41 German public bodies, read through their open OParl interfaces (list of endpoints: https://dev.oparl.org/api/endpoints; no key, no login). Each body states its own licence in the API; we did not check each one. Bodies: solingen, krefeld, kerpen, bruehl, erftstadt, willich, bergheim, kreis-guetersloh, kreis-viersen, kreis-euskirchen, pulheim, rheda-wiedenbrueck, gronau, emsdetten, wesseling, bad-muenstereifel, juelich, bedburg, lahr, herford, wallenhorst, steinhagen, stemwede, goch, linnich, weilerswist, magdeburg, dresden, duesseldorf, neuss, moenchengladbach, grevenbroich, rhein-kreis-neuss, darmstadt, freiburg, rvr, castrop-rauxel, bad-kreuznach, koeln, muenster, bochum.
- Every paper created 2022-01 to 2026-11 was read: 146,506 papers. Papers were picked by title words only. Questions, motions, minutes, staff matters, grants and land sales were dropped. 2100 papers were kept as signals (after removing repeats of the same paper).
- Four groups: (1) the paper authorises or prepares a tender, (2) the paper approves a purchase or its budget, (3) the paper establishes the need (Bedarfsfeststellung), (4) control: the paper awards the contract.
- Signal date: the date of the first committee or council meeting whose agenda carried the paper. The paper is online with the agenda about a week earlier, so the real lead is a little longer than reported.
- Tender side: German competition notices on TED (lab corpus) plus the federal notice register for tenders below the EU threshold (open export of oeffentlichevergabe.de, 470,624 competition notices 2022-04-09 to 2026-11-27), built as `hackathon/lab/corpus_extra/w4dt-de-national-notices.jsonl`. It is the whole register for that period, not a selection, so the bench scores on 2022-04-09 to 2026-11-27. It is NOT every German below-threshold tender: bodies that advertise only on a local platform are missing. Some misses are tenders we cannot see, so the hit rates are lower bounds.
- Join: same body (buyer name contains the body's name) and the tender text names the object of the paper (rare object words from the paper title; two-word combinations when no single word is rare). A tender counts only if published after the signal date. Papers whose title names no object count as misses.
- "Scoreable" = the signal is inside the tender data period and its 365 days have passed.
- The join was checked by eye, hit by hit. Wrong matches are not in pairs.csv or in the bundles. They are still inside the automatic rates and the bench rates; the checked rate is given per rule.

## Rule 1: tender authorised (`w4dt-de-tender-authorised`)

Bench verdict: **PROVEN** (passes every fixed threshold). Bench numbers: 57/220 scoreable signals followed by a matching tender = 26% (95% interval 21% to 32%). Baseline: the same bodies on random days 12%, lift 2.23 (95% 1.46 to 3.41); similar bodies without the signal 0.4%; same window BEFORE the signal 14%. Median lead 58 days (quarter under 21, quarter over 146). Hits within 7 days: 5. After the cut date 2024-09-17: 25/66 = 38%; before: 32/154 = 21%. Card: `hackathon/lab/cards/w4/w4dt-de-tender-authorised.md`.

- Rule: if a council paper authorises or prepares a tender for a named object (title words Ausschreibung, Vergabeermächtigung, Vergabeverfahren, Eckpunkte der Leistungsinhalte, Leistungsverzeichnis, Leistungsbeschreibung), expect a competition notice of the same body naming that object within 365 days.
- Where public: the body's council information system, the day the agenda goes online. API: OParl (`/papers`, `/meetings`). Free, no login.
- Signals issued: 285 papers from 38 bodies (39 of them name no object in the title and count as misses).
- Followed by a tender (own join, same data as the bench): cautious 120 d: 42/254 = 17%, median lead 30 d | balanced 365 d: 57/220 = 26%, median lead 58 d | wide 540 d: 57/200 = 28%, median lead 87 d.
- Of the 57 hits at 365 days, 27 were found only in the national register; 20 came less than 30 days after the meeting.
- Eye check of the 57 automatic hits: 50 same object, 5 wrong match, 2 unclear. Counting only the checked-true ones: 50/220 = 23%.
- Lead days, quartiles: 21 / 58 / 146.
- By year of the signal (hits/scoreable): 2022: 9/48, 2023: 8/64, 2024: 21/59, 2025: 19/49. Largest bodies: bad-muenstereifel 17/48, bergheim 12/30, dresden 4/14, krefeld 4/13, moenchengladbach 1/13, koeln 1/11, gronau 3/7, wesseling 2/7.

Knob: how long we wait for the tender (bench).

| setting | window | hits/signals | hit rate | lift over random days (95%) | median lead days |
|---|---|---|---|---|---|
| cautious | 120 days | 42/254 | 17% | 3.09 (1.73 to 5.53) | 28.5 |
| balanced | 365 days | 57/220 | 26% | 2.23 (1.46 to 3.41) | 58 |
| wide | 540 days | 57/200 | 28% | 1.9 (1.27 to 2.84) | 87 |

| sector (country: Germany only) | scoreable | tender within 365 d | rate | tender only BEFORE the paper |
|---|---|---|---|---|
| medical | 3 | 0 | 0% | 0 |
| lab | 0 | 0 | n/a | 0 |
| construction | 44 | 11 | 25% | 4 |
| it | 8 | 1 | 13% | 1 |
| transport | 17 | 5 | 29% | 0 |
| energy | 9 | 2 | 22% | 0 |
| other | 139 | 38 | 27% | 7 |
| fire&rescue | 11 | 6 | 55% | 0 |

Worked cases:
- **Kreisstadt Bergheim** (W4DT-DE-0026). Saw: paper "Freigabe der wesentlichen Eckpunkte der Leistungsinhalte zur Beschaffung eines Notarzteinsatzfahrzeuges" on the agenda of 2026-01-29 (https://sdnetrim.kdvz-frechen.de/rim4800/vorgang/?__=UGhVM0hpd2NXNFdFcExjZV_dRExxj3FRG8JpO49FlsA). Predicted: a competition notice from the same body naming the object within 365 days. Happened: notice "Beschaffung eines Notarzteinsatzfahrzeuges nach DIN 75079" published 2026-07-01, 153 days later (https://oeffentlichevergabe.de/ui/de/search/details?noticeId=25534612).
- **Stadt Münster** (W4DT-DE-0063). Saw: paper "Bedarfsfeststellung Ausschreibung Dolmetscherdienstleistungen" on the agenda of 2025-05-06 (https://oparl.stadt-muenster.de/bodies/0001/papers/vo/2004054907). Predicted: a competition notice from the same body naming the object within 365 days. Happened: notice "Germany – Interpretation services – Rahmenvereinbarung über Dolmetscherdienstleistungen für" published 2025-05-22, 16 days later (https://ted.europa.eu/en/notice/-/detail/329163-2025).
- **Stadt Wesseling** (W4DT-DE-0069). Saw: paper "Bildungspark Urfeld Hier: Festlegung der Wertungskriterien für die TU-Vergabe" on the agenda of 2024-09-24 (https://ratsinfo.wesseling.de/vorgang/?__=UGhVM0hpd2NXNFdFcExjZcuPM1Wb2j-PbwGKQizm0TE). Predicted: a competition notice from the same body naming the object within 365 days. Happened: notice "Germany – Construction work – Planung und Neubau Bildungspark Urfeld" published 2024-12-20, 87 days later (https://ted.europa.eu/en/notice/-/detail/782428-2024).

What a supplier does with it: watch the agenda feeds of the bodies in its region for these title words. The paper names the object, often the number of units, the budget and the planned procedure, weeks before the notice. For vehicles and equipment that is enough to prepare a bid or to ask for the specification. Two bodies issue these papers as a standing routine: Kreisstadt Bergheim ("Freigabe der wesentlichen Eckpunkte der Leistungsinhalte zur Beschaffung ...") and Stadt Bad Münstereifel ("hier: Festlegung der Ausschreibungskriterien / Leistungsverzeichnis").

Who else can see it: anyone. The systems are public and some cities have open-data apps on top. We know of no tender alert service that reads council agendas; that is an assumption, not a measurement.

## Rule 2: purchase approved (`w4dt-de-purchase-approved`)

Bench verdict: **PROVEN** on the card; **shown as PARTIAL by our own caveat** after the hand read (see proof check) (passes every fixed threshold). Bench numbers: 56/332 scoreable signals followed by a matching tender = 17% (95% interval 13% to 21%). Baseline: the same bodies on random days 7%, lift 2.41 (95% 1.53 to 3.8); similar bodies without the signal 1.3%; same window BEFORE the signal 14%. Median lead 93.5 days (quarter under 28, quarter over 220.8). Hits within 7 days: 2. After the cut date 2024-09-26: 15/99 = 15%; before: 41/233 = 18%. Card: `hackathon/lab/cards/w4/w4dt-de-purchase-approved.md`.

- Rule: if a council paper approves a purchase of a named object or its budget (title words Beschaffung, Ersatzbeschaffung, Neubeschaffung, Anschaffung, Ankauf, Rahmenvertrag), expect a competition notice of the same body naming that object within 365 days.
- Where public: same systems and API as rule 1.
- Signals issued: 437 papers from 39 bodies (30 name no object).
- Followed by a tender (own join): cautious 120 d: 35/392 = 9%, median lead 35 d | balanced 365 d: 56/332 = 17%, median lead 94 d | wide 540 d: 54/295 = 18%, median lead 136 d.
- Of the 56 hits at 365 days, 37 came from the national register; 16 came less than 30 days after the meeting.
- Eye check of the 56 automatic hits: 30 same object, 15 wrong match, 11 unclear. Counting only the checked-true ones: 30/332 = 9%. The join is noisier here than in rule 1: budget papers of city districts (Dresden) share place names with unrelated tenders.
- Lead days, quartiles: 28 / 94 / 223.
- By year (hits/scoreable): 2022: 11/65, 2023: 19/95, 2024: 14/98, 2025: 12/74. Largest bodies: dresden 12/76, bad-muenstereifel 9/38, koeln 7/31, bad-kreuznach 0/27, kerpen 3/24, duesseldorf 3/14, bochum 0/10, krefeld 3/9.
- Why weaker than rule 1: many of these purchases are small and are bought without a public notice (direct order or restricted call), and vehicles are often bought from framework contracts.

Knob: how long we wait for the tender (bench).

| setting | window | hits/signals | hit rate | lift over random days (95%) | median lead days |
|---|---|---|---|---|---|
| cautious | 120 days | 35/392 | 9% | 2.38 (1.32 to 4.29) | 35 |
| balanced | 365 days | 56/332 | 17% | 2.41 (1.53 to 3.8) | 93.5 |
| wide | 540 days | 54/295 | 18% | 1.81 (1.16 to 2.81) | 120 |

| sector (country: Germany only) | scoreable | tender within 365 d | rate | tender only BEFORE the paper |
|---|---|---|---|---|
| medical | 8 | 2 | 25% | 0 |
| lab | 0 | 0 | n/a | 0 |
| construction | 35 | 6 | 17% | 4 |
| it | 23 | 8 | 35% | 2 |
| transport | 81 | 16 | 20% | 0 |
| energy | 10 | 0 | 0% | 0 |
| other | 175 | 24 | 14% | 15 |
| fire&rescue | 48 | 9 | 19% | 4 |

Worked cases:
- **Kreis Euskirchen** (W4DT-DE-0056). Saw: paper "Kreisbauhof hier: Beschaffung eines kleinen Asphaltfertigers" on the agenda of 2022-11-16 (https://sdnetrim.kdvz-frechen.de/rim4520/vorgang/?__=UGhVM0hpd2NXNFdFcExjZWL5sZIwYynwXdC7YF4tgLo). Predicted: a competition notice from the same body naming the object within 365 days. Happened: notice "Lieferung eines Asphaltfertigers" published 2022-12-22, 36 days later (https://oeffentlichevergabe.de/ui/de/search/details?noticeId=19176856).
- **Stadt Krefeld** (W4DT-DE-0054). Saw: paper "Bereitstellung einer Verpflichtungsermächtigung im Teilfinanzplan 2022 hier: Beschaffung eines Hilfeleistungslöschbootes" on the agenda of 2022-06-21 (https://ris.krefeld.de/vorgang/?__=UGhVM0hpd2NXNFdFcExjZSVG_EGsxHP3ydC56Y3jwaw). Predicted: a competition notice from the same body naming the object within 365 days. Happened: notice "Germany-Krefeld: Fire vessels" published 2022-12-23, 185 days later (https://ted.europa.eu/en/notice/-/detail/724976-2022).
- **Kreis Euskirchen** (W4DT-DE-0057). Saw: paper "Ersatzbeschaffung eines Infektions-Krankentransportwagens (I-KTW) für den Rettungsdienst des Kreises Euskirchen" on the agenda of 2022-11-15 (https://sdnetrim.kdvz-frechen.de/rim4520/vorgang/?__=UGhVM0hpd2NXNFdFcExjZb9ct-OYBRX5n7mo7s5nH70). Predicted: a competition notice from the same body naming the object within 365 days. Happened: notice "Beschaffung eines Infektions-Krankentransportwagens" published 2022-11-30, 15 days later (https://oeffentlichevergabe.de/ui/de/search/details?noticeId=19026364).

What a supplier does with it: the paper gives the object, the number of units and the budget. Call the department before the specification is fixed. Expect a public notice of the same purchase in about one case in ten (hand-checked) to one in six (automatic); the rest is bought without a notice we can see.

Who else can see it: as rule 1.

## Rule 3: need established (`w4dt-de-need-established`)

Bench verdict: **PARTIAL** (fails: beats the same organisations on random days (lift 1.79 (95% interval 1.01 to 3.18) over a baseline of 17%; need 1.5 with the lower end above 1.2)). Bench numbers: 25/82 scoreable signals followed by a matching tender = 30% (95% interval 22% to 41%). Baseline: the same bodies on random days 17%, lift 1.79 (95% 1.01 to 3.18); similar bodies without the signal 3.9%; same window BEFORE the signal 19%. Median lead 151 days (quarter under 58, quarter over 265). Hits within 7 days: 1. After the cut date 2024-08-29: 6/25 = 24%; before: 19/57 = 33%. Card: `hackathon/lab/cards/w4/w4dt-de-need-established.md`.

- Rule: if a council paper establishes the need for a named object (title words Bedarfsfeststellung, Bedarfsfeststellungsbeschluss, Bedarfsbeschluss, Bedarfsanerkennung), expect a competition notice of the same body naming that object within 365 days.
- Where public: same systems and API as rule 1.
- Signals issued: 110 papers from 6 bodies (2 name no object). This is a habit of a few big cities: koeln 15/52, duesseldorf 9/24, krefeld 1/4, bergheim 0/1, muenster 0/1 (hits/scoreable). Small towns do not write such papers.
- Followed by a tender (own join): cautious 120 d: 11/97 = 11%, median lead 54 d | balanced 365 d: 25/82 = 31%, median lead 151 d | wide 540 d: 26/73 = 36%, median lead 173 d.
- Of the 25 hits at 365 days, 21 came from the national register; 3 came less than 30 days after the meeting.
- Eye check of the 25 automatic hits: 14 same object, 9 wrong match, 2 unclear. Counting only the checked-true ones: 14/82 = 17%. The automatic join is weak for this rule: long project titles give many chance word matches. Trust the checked number.
- Lead days, quartiles: 58 / 151 / 265. This is the earliest of the three signals.
- By year (hits/scoreable): 2022: 3/16, 2023: 13/25, 2024: 5/24, 2025: 4/17.

Knob: how long we wait for the tender (bench).

| setting | window | hits/signals | hit rate | lift over random days (95%) | median lead days |
|---|---|---|---|---|---|
| cautious | 120 days | 11/97 | 11% | 1.49 (0.63 to 3.55) | 54 |
| balanced | 365 days | 25/82 | 30% | 1.79 (1.01 to 3.18) | 151 |
| wide | 540 days | 26/73 | 36% | 1.7 (0.94 to 3.06) | 170.5 |

| sector (country: Germany only) | scoreable | tender within 365 d | rate | tender only BEFORE the paper |
|---|---|---|---|---|
| medical | 0 | 0 | n/a | 0 |
| lab | 0 | 0 | n/a | 0 |
| construction | 45 | 12 | 27% | 5 |
| it | 1 | 0 | 0% | 0 |
| transport | 5 | 2 | 40% | 1 |
| energy | 3 | 1 | 33% | 0 |
| other | 28 | 10 | 36% | 3 |
| fire&rescue | 0 | 0 | n/a | 0 |

Worked cases:
- **Stadt Köln** (W4DT-DE-0119). Saw: paper "Bedarfsfeststellungsbeschluss zur Erneuerung des Parkleitsystems Köln West/Stadion" on the agenda of 2022-11-22 (https://ratsinformation.stadt-koeln.de/oparl/bodies/stadtverwaltung_koeln/papers/vo/110625). Predicted: a competition notice from the same body naming the object within 365 days. Happened: notice "Erneuerung des Parkleitsystems Köln West/Stadion" published 2023-07-24, 244 days later (https://oeffentlichevergabe.de/ui/de/search/details?noticeId=20554934).
- **Stadt Köln** (W4DT-DE-0122). Saw: paper "Bedarfsfeststellungsbeschluss zur Aufstellung von 10 weiteren Variotafeln sowie Freigabe einer Auszahlungsermächtigung für das Haushaltsjahr 2023" on the agenda of 2023-01-24 (https://ratsinformation.stadt-koeln.de/oparl/bodies/stadtverwaltung_koeln/papers/vo/111480). Predicted: a competition notice from the same body naming the object within 365 days. Happened: notice "Aufstellung 10+1 Variotafeln" published 2023-10-20, 269 days later (https://oeffentlichevergabe.de/ui/de/search/details?noticeId=21047152).
- **Stadt Köln** (W4DT-DE-0117). Saw: paper "Bedarfsfeststellungsbeschluss für einen Kinderschutzentwicklungsplan für die Stadt Köln" on the agenda of 2023-06-06 (https://ratsinformation.stadt-koeln.de/oparl/bodies/stadtverwaltung_koeln/papers/vo/114737). Predicted: a competition notice from the same body naming the object within 365 days. Happened: notice "Entwicklung eines Kinderschutzentwicklungsplans (KSEP)" published 2023-08-14, 69 days later (https://oeffentlichevergabe.de/ui/de/search/details?noticeId=20687798).

What a supplier does with it: in Köln and Düsseldorf the need decision is the formal start of a purchase above the council's value limit. The paper and its annexes give scope, cost estimate and timetable months before the notice.

Who else can see it: as rule 1.

## Control: award decision (`w4dt-de-award-decision-control`)

Bench verdict: **PARTIAL** (fails: beats the same organisations on random days (lift 1.52 (95% interval 0.98 to 2.38) over a baseline of 11%; need 1.5 with the lower end above 1.2)). Bench numbers: 42/255 scoreable signals followed by a matching tender = 16% (95% interval 12% to 22%). Baseline: the same bodies on random days 11%, lift 1.52 (95% 0.98 to 2.38); similar bodies without the signal 1.6%; same window BEFORE the signal 20%. Median lead 113 days (quarter under 30, quarter over 202.2). Hits within 7 days: 2. After the cut date 2024-09-10: 11/74 = 15%; before: 31/181 = 17%. Card: `hackathon/lab/cards/w4/w4dt-de-award-decision-control.md`.

- These papers award the contract (Auftragsvergabe, Zuschlag, "Vergabe von ..."). The tender should already be out.
- The bench card covers 40 bodies (352 papers). Dresden's 916 award papers are not in the bench file: with them the bench run did not finish in two hours and was stopped. The own-join numbers in the next line cover all 41 bodies, and Dresden is measured apart by its procurement numbers (below). Full list: `.../de/out/award-decision-control.full-41-bodies.json`.
- Own join, all bodies: 1268 papers from 40 of the 41 bodies. Of 919 scoreable: a matching tender only in the 365 days BEFORE the paper 266, before and after 331, only after 45, none found 277.
- An award paper is not a lead signal. A tender "after" it is mostly a further lot or the next stage of the same project (construction: 266/507). Do not sell this as a prediction.
- Exact check with an identifier (Dresden only): 880 Dresden award papers print the procurement number (Vergabenummer) in the title. For 265 of them the same number stands in a tender notice in our data. In 265 of 265 the tender was published before the paper, in 0 after. Median: tender 85 days before the award paper. Example: number 2023-65-00069, tender 2023-05-23 (https://oeffentlichevergabe.de/ui/de/search/details?noticeId=20054896), award paper 2023-09-20. No word matching is involved here, so this is the cleanest "tender came first" number in the section. File: `.../de/out/vnr_check.json`.

## How often did the tender come first?

| group | scoreable | tender only after | before and after | tender only before | no tender found |
|---|---|---|---|---|---|
| tender authorised | 220 | 43 | 14 | 12 | 151 |
| purchase approved | 332 | 37 | 19 | 21 | 255 |
| need established | 82 | 20 | 5 | 9 | 48 |
| award decision (control) | 919 | 45 | 331 | 266 | 277 |

Read: where we found any matching tender within a year either side, the tender had come first (and none followed) for 12 of 69 (17%) of the tender-authorised papers, 21 of 77 (27%) of the purchase-approved papers, 9 of 34 (26%) of the need papers and 266 of 642 (41%) of the award papers. "Before and after" means the body tendered the same object on both sides (lots, repeats, next stage). The title words separate "before the tender" from "after the tender" well, not perfectly.

Eye check of the "tender only before" cases (42 cases, file `.../de/out/first_verdicts.json`): the earlier tender is really the same object in 5 of 12 tender-authorised cases (two of them published on the meeting day itself), 14 of 21 purchase-approved cases and 1 of 9 need cases. Ten of the 14 purchase-approved cases are one Dresden framework tender whose papers are in fact award papers (they carry a procurement number). Three more are Bad Kreuznach "Beschaffung eines ..." papers, which in that town are the award decision, 42 to 55 days after the tender.

Checked cases only, tender first against tender after: tender authorised 5 first, 50 after (9% first). Purchase approved 14 first, 30 after (32% first; 12% without the Dresden framework). Need established 1 first, 14 after (7% first). Award papers with an exact number (Dresden): 265 first, 0 after (100% first). The "before and after" cases were not checked one by one.

## By sector on the bench (rules 1 to 3 together, one signal file per sector)

| sector | bench verdict | hits/scoreable | same bodies, random days | lift (95%) | median lead days |
|---|---|---|---|---|---|
| construction | PARTIAL | 17/79 = 22% | 12% | 1.7 (0.84 to 3.45) | 41 |
| transport | PROVEN on the card, PARTIAL by our caveat | 21/98 = 21% | 7% | 2.78 (1.28 to 6.01) | 82 |
| it | PARTIAL | 9/31 = 29% | 7% | 3.4 (0.98 to 11.76) | 151 |
| energy | PARTIAL | 2/19 = 11% | 4% | 2.08 (0.26 to 16.79) | 158 |
| other | PROVEN on the card, PARTIAL by our caveat | 62/314 = 20% | 8% | 2.34 (1.53 to 3.58) | 62.5 |
| medical, lab | no file | fewer than 20 signals in 41 bodies | | | |

## Fire and rescue purchases (`w4dt-de-fire-rescue-purchase`)

Bench verdict: **PARTIAL** (fails: beats the same organisations on random days (lift 2.48 (95% interval 1.05 to 5.85) over a baseline of 9.7%; need 1.5 with the lower end above 1.2)). Bench numbers: 15/59 scoreable signals followed by a matching tender = 25% (95% interval 16% to 38%). Baseline: the same bodies on random days 10%, lift 2.48 (95% 1.05 to 5.85); similar bodies without the signal 1.7%; same window BEFORE the signal 11%. Median lead 66 days (quarter under 19.5, quarter over 250). Hits within 7 days: 2. After the cut date 2024-09-24: 5/18 = 28%; before: 10/41 = 24%. Card: `hackathon/lab/cards/w4/w4dt-de-fire-rescue-purchase.md`.

Rules 1 and 2 restricted to papers about fire brigade or rescue service purchases (vehicles, equipment, stations). Ambulances and emergency doctor cars are the nearest thing to medical equipment in these registers.

Knob: how long we wait for the tender (bench).

| setting | window | hits/signals | hit rate | lift over random days (95%) | median lead days |
|---|---|---|---|---|---|
| cautious | 120 days | 9/73 | 12% | 2.93 (0.87 to 9.89) | 21 |
| balanced | 365 days | 15/59 | 25% | 2.48 (1.05 to 5.85) | 66 |
| wide | 540 days | 14/54 | 26% | 1.71 (0.78 to 3.78) | 136.5 |

## What the national register adds

Rule 1 scored on TED alone (`w4dt-de-tender-authorised-ted-only`). Bench verdict: **PROVEN** on the card; **shown as PARTIAL by our own caveat** (see proof check) (passes every fixed threshold). Bench numbers: 35/239 scoreable signals followed by a matching tender = 15% (95% interval 11% to 20%). Baseline: the same bodies on random days 6%, lift 2.51 (95% 1.39 to 4.52); similar bodies without the signal 0.7%; same window BEFORE the signal 7%. Median lead 60 days (quarter under 28, quarter over 145.5). Hits within 7 days: 3. After the cut date 2024-09-11: 17/72 = 24%; before: 18/167 = 11%. Card: `hackathon/lab/cards/w4/w4dt-de-tender-authorised-ted-only.md`.

Rule 2 scored on TED alone (`w4dt-de-purchase-approved-ted-only`). Bench verdict: **PARTIAL** (fails: hit rate (7.1%, 95% interval 4.9% to 10% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 2.24 (95% interval 1.13 to 4.43) over a baseline of 3.1%; need 1.5 with the lower end above 1.2)). Bench numbers: 25/352 scoreable signals followed by a matching tender = 7% (95% interval 5% to 10%). Baseline: the same bodies on random days 3%, lift 2.24 (95% 1.13 to 4.43); similar bodies without the signal 0.5%; same window BEFORE the signal 3%. Median lead 136 days (quarter under 65, quarter over 203). Hits within 7 days: 2. After the cut date 2024-09-17: 7/105 = 7%; before: 18/247 = 7%. Card: `hackathon/lab/cards/w4/w4dt-de-purchase-approved-ted-only.md`.

Own join: 27 of 57 rule 1 hits, 37 of 56 rule 2 hits and 21 of 25 rule 3 hits exist only in the national register. Without it the signal looks about half as good as it is.

## Against the earlier claim (wave 3)

Wave 3 found for Köln "Vergabe/Ausschreibung" papers 1 hit in 10, and 5 to 8% for need and planning papers in Köln, Münster and Bochum. That mixed papers before and after the tender and scored on TED only. With 41 bodies, title words that separate authorisation from award, and the national register added: tender authorised 26% (57/220), need established 31% (25/82). Hand-checked: tender authorised 50/220 = 23%, need established 14/82 = 17%, purchase approved 30/332 = 9%. So the earlier 5 to 10% was right for purchase papers and too low by a factor of two to three for papers that authorise a tender. Köln alone in this run: tender authorised 1/11, purchase approved 7/31, need established 15/52. Small and mid-size towns carry most of rules 1 and 2; the big cities carry rule 3.

## Limits

- 41 bodies, mostly North Rhine-Westphalia, because that is where open OParl interfaces are common. Not a random sample of German buyers.
- Titles only. The paper text and annexes (budget, units, timetable) were not read for the selection.
- The join needs an object word in the title. 71 pre-tender papers name none and count as misses.
- Below-threshold tenders outside the federal register are invisible, so some real follow-up tenders are missed. Against that, 12% (rule 1) to 46% (rule 2) of the automatic hits are wrong or unclear matches. The hand-checked rates are the safe numbers.

## Files

- Bench signal files: `hackathon/lab/signals/w4/w4dt-de-*.json` (12 files, every signal); cards: `hackathon/lab/cards/w4/w4dt-de-*.md`.
- National tender list: `hackathon/lab/corpus_extra/w4dt-de-national-notices.jsonl`.
- Pairs (both ends opened live, dates read from the pages): `/bulk2/runs/prompthack-viran/work/w4-decisions-text/de/pairs.csv` (96 pairs).
- Evidence bundles under `/bulk3/runs/prompthack-viran/evidence/`: `w4dt-de-tender-authorised/` 53 hits and 14 misses, `w4dt-de-purchase-approved/` 29 hits and 14 misses, `w4dt-de-need-established/` 14 hits and 14 misses (all checked-true hits of that rule; there are fewer than 30). Purchase approved has 29 hit bundles because one was removed in the proof check (moved to `/bulk3/runs/prompthack-viran/w4-decisions-text/de/removed/`).
- Caveat files: `hackathon/wave4/caveats/w4dt-de-*.json` (4 files).
- All scored signals with the matched tender or none: `/bulk2/runs/prompthack-viran/work/w4-decisions-text/de/out/signals_scored.jsonl`; eye-check verdicts: `.../de/out/hit_verdicts.json`.

---

# Nordic committee agendas: Denmark and Norway (w4dt-nordic)

Two signals. Both are complete lists: every agenda item whose title matches the word list is in the bench file, hits and misses alike. In both, a reader then opened every word match and decided whether the notice is the SAME purchase; those reader-checked counts are given next to the bench numbers, because a word match on the same buyer is not yet the same purchase.

## Signal 1: a Danish committee agenda item that starts a tender (w4dt-nordic-dk-udbud-start)

**Verdict: the bench card says PROVEN; we show it as PARTIAL** (caveat file hackathon/wave4/caveats/w4dt-nordic-dk-udbud-start.json). Reason: we read all 41 hits of the card by hand. 36 are the same purchase, 5 are another purchase with the same words. With 36 real hits (44%) against the unchanged 25% on random days the lift is about 1.8, and our estimate of the lower end of its interval is about 1.1 (the card has 1.30; the bar is 1.2). The card was also PARTIAL on the first 42 items and passed only when Copenhagen was added. The signal is real and useful (44% followed by the same purchase, median 86.5 days ahead), but the proof is not yet strong enough for PROVEN: more bodies are needed.

Checks asked for PROVEN cards: (a) the tender list is even over time (Danish competition notices per year 2021 to 2026: 2,875 to 3,776; for the five largest bodies here 252 to 384), so no early rows thin the random-day baseline; (b) the rule is not a first-sighting rule: the bodies tender in every year and random days are drawn from 2021 on; (c) all 41 hits read, 5 wrong, and those 5 are marked as misses in the bundles.

**Where it is public.** Danish municipalities and regions publish the agendas and minutes of every political committee on their own sites. 76 of them use the same publication system with an open JSON interface (stable link per item: https://HOST/vis?id=MEETING&punktid=ITEM); Copenhagen has its own site (www.kk.dk/dagsordener-og-referater, one page per item). We read 2,665 meetings of 47 bodies:
- Copenhagen, complete from January 2022 to November 2026: 750 meetings of the city council and the standing committees (12,153 agenda items).
- Three regions and one city, complete for 2022 to 2024: Region Midtjylland 432 meetings, Region Nordjylland 434, Aarhus 427; Region Sjælland to October 2023 (176).
- 42 other municipalities: only some weeks of 2022. The shared system's vendor limits each address to about 1,000 requests a day and answered "come back in 24 hours"; we stopped there and did not go around the limit.

**The rule in one sentence.** If a Danish municipality's or region's committee agenda has an item whose title starts or approves a tender or purchase of X ("Udbud af ...", "Udbudsstrategi ...", "Igangsætning af udbud ...", "Indkøb af ..."), expect a competition notice from that body naming X within 365 days. The signal day is the later of the meeting day and the day the item was released on the site (for Copenhagen the meeting day). Items that only report on a tender, award one, or set general purchasing policy are left out by the word list. Only the first reading of each title counts.

**Numbers from the bench** (the join is the body plus object words written by a reader from the item title alone, before looking at the tenders; 4 of 88 items name no object and can never hit):
- Signals in the file: 88, scored (window closed): 82. Organisations: 11, all found in the tender data: yes.
- Followed by a matching tender of the same body within 365 days: **41 of 82 (50%**, 95% interval 39% to 61%).
- Baseline 1, the same bodies on random days with the same words: 25%; lift 2.01 (interval 1.3 to 3.09).
- Baseline 2, similar bodies that had no such item, same days: 6%; lift 7.28 (interval 3.2 to 16.55).
- The same window BEFORE the item: 24%.
- Lead time of the hits: median 78 days (middle half 35 to 205); 78% of hits come 30 days or more after the item.
- Tender on or before the signal day: 0%. Hits within 7 days: 1.
- Earlier against later signals (cut 2024-01-11): 47% (27 of 57) before, 56% (14 of 25) after: holds.
- The knob, how long we wait: 180 days 36% (31 of 86; random days 16%, lift 2.22); 365 days 50% (41 of 82; random days 25%, lift 2.01); 540 days 51% (40 of 78; random days 27%, lift 1.87).
- Share of these bodies' tenders that the signal announces: 73 of 2297 (3.2%).
- Why this verdict (the card's words): passes every fixed threshold.
- How the card got here: with the first 42 items (without Copenhagen) the same rule scored PARTIAL: 21 of 42 (50%) against 27% on random days, lift 1.82 with the lower end at 1.03, below the bar of 1.2. Adding Copenhagen's complete list (46 items, same word list, object words again written from the titles before any tender was looked at) brought the lower end to 1.30. With object words taken automatically from the title's head word instead of a reader, the first 42 gave 20 of 42 (48%) against 33% (lift 1.42).

**Numbers after a reader opened every match** (measured, not on the bench): of the 82 items with a closed window
- The same purchase really followed within 365 days: **36 of 82 (44%)**. Lead 10 to 341 days, median 86.5; 29 of the 36 came 30 days or more after the item. One more hit sits in a window still open (37 of 88).
- By waiting time: 18 of 82 within 90 days, 25 within 180, 36 within 365.
- By sector (labelled by hand from the object): other services (social and employment services, waste, cleaning, venues) 21 of 39; construction, mostly hospital building, 9 of 14; energy (car chargers, power purchase, carbon capture) 3 of 6; medical 3 of 10 (devices and supplies 1 of 8, health services 2 of 2); transport 0 of 10; IT 0 of 3. No lab item appeared.
- By body: Copenhagen 17 of 40; Region Midtjylland 10 of 16; Region Sjælland 2 of 9; Region Nordjylland 2 of 6; Aarhus 2 of 4; Ballerup 1 of 2; Gentofte 1 of 1; Frederiksberg 1 of 1; Allerød, Silkeborg, Middelfart 0 of 1 each.
- By year of the item: 2022 6 of 19; 2023 16 of 37; 2024 10 of 19; 2025 4 of 7.
- Closed items, where only the title is public: 3 of 8. Open items: 33 of 74.
- Word match alone, before reading (this is what the bench counts): 41 of 82 in the 365 days after the item, 20 of 82 in the 365 days before it. Five word matches were another purchase.
- Misses with one cause, the body that decides does not buy: all 10 transport items (buses are tendered by the regional transport companies, battery trains by the local railway company), 5 Copenhagen items on medical aids (diabetes and urology aids are tendered by the national purchasing body for municipalities) and 2 on a state tender in which the city's utility only bids.
- Tender first: for 3 items the tender was already out before the item (Allerød home care 69 days, Copenhagen booking system 269 days, one Copenhagen follow-up item).
- Was the agenda the first public trace? For 8 of the 36 hits a prior information, market dialogue or advance notice for the same purchase was already on TED before the item (3 in the regions: Høfde 42 by 5 days, the laundry service by 8 days, the PET-CT by five months; 5 in Copenhagen, where the city publishes an advance notice between the first committee item and the later ones). For the other 28 we found no earlier TED notice of the same body with the same object words.
- Medical supplies through the national purchasing body, two cases, not counted as hits because the buyer differs: Copenhagen's social committee had "kommende udbud af diabetes-hjælpemidler" on 12 Oct 2022, and the purchasing body's competition for diabetes products followed on 22 Feb 2023 (TED 113096-2023), 133 days later; for urology aids the item of 18 Jan 2023 was followed on 11 Aug 2023 (TED 486506-2023), 205 days later. In both the purchasing body's own prior information notice was on TED before the committee item (7 Oct 2022 and 2 Sep 2022).
- Medical devices named in a title, a small complete list read by hand (not on the bench; the word list has "indkøb af" but not "køb af" or "bevilling til", so only the last of these is in the signal file). In the two regions with complete lists for 2022 to 2024, eight items name a device. One was followed by a competition (Region Nordjylland's imaging equipment, worked case 3). Three were direct awards, where the notice came with or before the political item: Region Midtjylland's whole-body PET/CT scanner for Aarhus Universitetshospital was on a committee agenda for the meeting of 9 Jan 2023 (https://dagsorden.rm.dk/vis?id=8193ed6e-6661-48c3-b355-7c485fc70880&punktid=07f45276-5ae4-411e-b40c-bd70f4b4de40), the item text itself says the contract goes to a named supplier "uden udbud mod indrykning af en profylaksebekendtgørelse" (without a tender, against a notice of intended direct award), and that notice was on TED on 18 Jan 2023 (TED 34379-2023), nine days after that meeting and a week before the regional council met on 25 Jan (we cannot show the day the first agenda page went on line; the executive committee's page with the same text was released on 18 Jan, the day of the notice); Region Nordjylland's closed item of 17 Apr 2023 on more PET/CT capacity in Aalborg came 12 days AFTER the direct-award notice for that scanner (TED 203825-2023); and Region Midtjylland's "Aarhus Universitetshospital: Køb af sekventeringsapparatur" (9 Oct 2024, https://dagsorden.rm.dk/vis?id=d7d9f174-f458-408b-b783-42c7d48950f8&punktid=ade2a4bb-0517-4446-9e4a-1a673dcc50a1) says the equipment comes from the only supplier on terms agreed with an earlier purchase in 2023, and no notice for it followed (the direct-award notice TED 80173-2025 of 5 Feb 2025 is for two smaller instruments for the pathology department, a different purchase). For the other four (an MR-guided ultrasound device, equipment for electroconvulsive treatment, fixed scanners in forensic psychiatry wards, equipment to produce radioactive tracer) we found no notice under the device's name. What this shows: for big named devices in these regions the supplier is chosen before the politicians see the case, so the item is no lead on a competition; it does state the purchasing route in plain words, days before the notice that opens the short objection period.
- The yearly item on the medical equipment budget (Region Midtjylland: "Godkendelse af indkøb af medicoteknisk udstyr for prioriteringsår 2023", DKK 279.5 million; the next one covers 2024 and 2025) gives the money per hospital in the item text; the named devices over DKK 1 million are in an attached list that we did not fetch (vendor limit). It is in the signal file as one of the four items that name no object, so it counts as a miss (case W4DT-NORDIC-0011).

**Worked cases** (each opened live on 28 Nov 2026; all 88 bundles under /bulk3/runs/prompthack-viran/evidence/w4dt-nordic-dk-udbud-start/):
1. What we saw: on 19 Jan 2022 the agenda of Ballerup's health and elderly committee carried the item "Udbud af madservice til hjemmeboende visiterede borgere" (tender for meal service for citizens living at home), marked closed, so only the title was public: https://dagsorden.ballerup.dk/vis?id=68ee55a1-1807-4751-8fac-497959c7bfc2&punktid=8168f348-35c2-4041-8bde-b2855d7fa9a7 . What we predicted: a meal service competition from Ballerup Kommune within a year. What happened: TED 76085-2022, "Udbud af rammeaftaler vedrørende levering af madservice til hjemmeboende visiterede borgere", published 11 Feb 2022, 23 days later: https://ted.europa.eu/en/notice/-/detail/76085-2022 (case W4DT-NORDIC-0002).
2. What we saw: on 11 Mar 2024 Copenhagen's technical and environment committee had "Krav i udbud af behandlingen af tekstilaffald" (requirements in the tender for treatment of textile waste): https://www.kk.dk/dagsordener-og-referater/Teknik-%20og%20Milj%C3%B8udvalget/m%C3%B8de-11032024/referat/punkt-16 . Predicted: a textile waste treatment competition from Københavns Kommune. Happened: TED 458155-2024, "Udbud af behandling af tekstilaffald - København og Frederiksberg", 30 Jul 2024, 141 days later: https://ted.europa.eu/en/notice/-/detail/458155-2024 (W4DT-NORDIC-0226).
3. Medical device, a looser join: on 18 Jun 2024 Region Nordjylland's executive committee had "Godkendelse - Indkøb af billeddannede apparatur" (approval of the purchase of imaging equipment): https://dagsordener.rn.dk/vis?id=cd0fd209-6373-43e7-aec8-e85e917b1a69&punktid=76aeb998-c4f3-4631-89b1-a5ae1ef5e449 . Predicted: an imaging equipment competition from the region. Happened: TED 404800-2024, "PET-CT til Nyt Aalborg Universitetshospital", 8 Jul 2024, 20 days later: https://ted.europa.eu/en/notice/-/detail/404800-2024 (W4DT-NORDIC-0038). The item title names the device family, not the device, and the agenda was not the first trace here: a prior information notice "PET-CT til NAU" (TED 45621-2024) was already on TED on 23 Jan 2024. One case.
4. A miss: Region Sjælland had four items between February and July 2023 on the purchase of battery trains; no notice came under the region's name, because the local railway company buys them (W4DT-NORDIC-0012, -0017, -0018, -0022).

**What a supplier does with it.** Follow the committee agendas of the regions and of the municipalities you sell to. When an item titled "Igangsætning af udbud ...", "Udbudsstrategi ..." or "Udbud af ..." appears, read the case text (it gives scope, budget and often the planned month of the notice), talk to the purchasing unit while the documents are still being written, and line up partners. Half of the real tenders came within three months, three quarters of them at least a month after the item. Strongest for regional hospital building and for municipal service contracts (employment and social services, waste, venues). For buses and trains watch the transport company instead; for medical aids bought by municipalities watch the national purchasing body's prior information notices, which come earlier.

**What to tune.** The waiting time (table above): 180 days keeps the lift and loses a third of the hits. The word list: the "udbudsstrategi" and "igangsætning af udbud" items carry most of the hospital building hits; adding "køb af" would catch device purchases of the regions. The join: body plus object words is weak where a body tenders the same kind of thing every year; the name of a place, a venue or a project in the title joins best.

**Who else can see it.** Everyone: the pages are public and free. One crawler covers the 76 bodies on the shared system, but the vendor's daily limit makes a full history slow; Copenhagen's site took 800 page requests. We did not check which commercial tender services already read these agendas.

**Limits, stated plainly.** 88 items from 11 bodies, 46 of them from Copenhagen and 31 from three regions; small numbers per sector, and medical devices are almost absent (8 items, 1 hit). The object words were written by a reader. Two of them were tightened after the first pass, both in the direction of fewer hits (one matched hip implants through the word for audit, one matched a place name). The bench counts a word match as a hit; the reader count is five lower.

## Signal 2: a Norwegian meeting item in eInnsyn that starts a purchase (w4dt-nordic-no-einnsyn-start)

**Verdict (bench card): PARTIAL.** Read with the reader-checked numbers below: for most items the word match is not the same purchase.

**Where it is public.** eInnsyn (einnsyn.no) is Norway's national public-records portal; its open interface (api.einnsyn.no) lists the meeting items of the municipalities and counties that deliver meeting papers to it. We searched 34 purchase words since June 2021 (4,046 items) and kept the items whose title starts a purchase or a tender: 119 items from 16 bodies (Vestland county 40, Oslo 25, Stavanger 14, Bodø 7, Agder 6, and 11 smaller ones). The signal day is the day the item was published in eInnsyn, a median 7 days before the meeting. Items loaded into eInnsyn more than 45 days away from their meeting are archive imports and are left out.

**The rule in one sentence.** If a Norwegian municipality or county publishes a meeting item in eInnsyn whose title starts a purchase or a tender of X ("Anskaffelse av ...", "Konkurranseutsetting ...", "Utlysing av ...", "Anbud ...", "Mandat for konkurranseutsetjing ..."), expect a competition notice from that body naming X within 365 days.

**Numbers from the bench** (join: the body plus object words written by a reader from the title, in Norwegian and English, because Norwegian notices on TED carry English titles):
- Signals in the file: 119, scored (window closed): 91. Organisations: 16, all found in the tender data: yes.
- Followed by a matching tender of the same body within 365 days: **44 of 91 (48%**, 95% interval 38% to 58%).
- Baseline 1, the same bodies on random days with the same words: 41%; lift 1.16 (interval 0.84 to 1.61).
- Baseline 2, similar bodies that had no such item, same days: 15%; lift 3.07 (interval 1.83 to 5.15).
- The same window BEFORE the item: 39%.
- Lead time of the hits: median 52.5 days (middle half 23.2 to 133.2); 73% of hits come 30 days or more after the item.
- Tender on or before the signal day: 0%. Hits within 7 days: 4.
- Earlier against later signals (cut 2024-09-12): 44% (28 of 63) before, 57% (16 of 28) after: holds.
- The knob, how long we wait: 180 days 43% (43 of 101; random days 31%, lift 1.36); 365 days 48% (44 of 91; random days 41%, lift 1.16); 540 days 49% (41 of 84; random days 44%, lift 1.1).
- Share of these bodies' tenders that the signal announces: 179 of 2779 (6.4%).
- Why this verdict (the card's words): fails: beats the same organisations on random days (lift 1.16 (95% interval 0.84 to 1.61) over a baseline of 41%; need 1.5 with the lower end above 1.2).

**Numbers after a reader opened every match** (measured, not on the bench):
- Items with a closed 365-day window: 91. The same purchase really followed: **11 of 91 (12%)**. With the 28 items whose window is still open: 14 of 119 so far.
- Lead of the 14 real hits: 27 to 274 days, median 71.5.
- Word match alone on the 91: 44 had a matching notice in the 365 days after, 35 in the 365 days before. Most word matches are other purchases: vehicle tenders of other city agencies, road contracts in the same district.
- By sector, real hits of items (word matches in brackets): other 4 of 39 (8); transport 2 of 33 (25); construction, mostly road operating contracts, 3 of 10 (4); nursing homes and care housing 1 of 6 (4); IT 0 of 2 (2); energy 1 of 1 (1). No medical device or lab item appeared.
- By body: Vestland county 7 of 32; Oslo 1 of 23; Stavanger 1 of 11; Fredrikstad 1 of 3; Bodø 1 of 1 (three more Bodø items hit in windows still open); the other nine bodies 0 of 21.
- By waiting time: 7 of 91 within 90 days, 10 within 180, 11 within 365.
- Was the item the first public trace? For 1 of the 14 hits it was not: Oslo's nursing home item of 25 Jun 2024 (competition TED 436908-2024 followed 27 days later) came six months after a supplier conference notice on TED (788004-2023, 26 Dec 2023). A later Oslo item on one of the same homes (21 Oct 2024) came 91 days after the competition notice and is counted as a miss.
- Why so many misses: many items are talk about purchasing (policy, loans for cars, statements), probably small purchases that need no notice (not checked one by one), or purchases made by another organisation (the metro cars for Oslo's new line are bought by the city's transport company).

**Worked cases** (opened live on 28 Nov 2026; bundles under /bulk3/runs/prompthack-viran/evidence/w4dt-nordic-no-einnsyn-start/):
1. What we saw: on 13 Sep 2023 Vestland county published the committee item "Utlysing av driftskontraktar for Voss, Midthordland og Sunnhordland" (announcing road operating contracts for three districts): https://api.einnsyn.no/moetesak/ms_01j76y13qxfzxs6khngdkecy9v?expand=moetemappe . Predicted: a road operating contract competition from the county naming one of the districts. Happened: TED 693980-2023, "4612 Midthordland 2024-2029", 15 Nov 2023, 63 days later: https://ted.europa.eu/en/notice/-/detail/693980-2023 (W4DT-NORDIC-0135).
2. What we saw: on 28 Oct 2025 Bodø municipality published an item on purchases for the operation of street lights, then two more on 12 Dec 2025 and 30 Jan 2026 ("Gatelys - anskaffelse driftsavtale"): https://api.einnsyn.no/moetesak/ms_01k8mwcbzbev3rgdhpy5rmz4m9?expand=moetemappe . Predicted: a street light operation competition from Bodø. Happened: TED 240742-2026, "Procurement of operation of street lights", 9 Apr 2026, 163 days after the first item: https://ted.europa.eu/en/notice/-/detail/240742-2026 (W4DT-NORDIC-0190, -0192, -0196).
3. What we saw: on 16 May 2024 Fredrikstad's business committee papers for the meeting of 28 May carried "Kjøp av destinasjonstjenester" (purchase of destination services): https://api.einnsyn.no/moetesak/ms_01j76y43xvfhasn1t0sdgca176?expand=moetemappe . Predicted: a competition for destination or tourism services from Fredrikstad. Happened: TED 670575-2024, "Tourism, destination development and destination profiling", 5 Nov 2024, 173 days later: https://ted.europa.eu/en/notice/-/detail/670575-2024 (W4DT-NORDIC-0158).
4. A miss: Oslo's item of 20 Jan 2022 on new cars for the Fornebu metro line: no notice under the city's name; the transport company buys them (W4DT-NORDIC-0104).

**What a supplier does with it.** Do not use it as a broad feed. Use it for named contracts of the counties: an item titled "Utlysing av driftskontrakt NNNN ...", "Mandat for konkurranseutsetjing ..." or "kontraktsstrategi" for a named road, boat or bus contract comes one to nine months before the notice and names the contract. For those, read the attached case paper for scope and timing.

**What to tune.** Keep only items with a contract number or a named route, place or building in the title; drop "Anskaffelse av" items about vehicles and policy. Map the deciding body to the organisation that really buys (the transport companies). The waiting time matters little: 10 of the 11 hits came within 180 days.

**Who else can see it.** Everyone, free, through the national portal and its open interface (about one request every two seconds).

**Limits, stated plainly.** eInnsyn holds the meeting papers of only some municipalities and counties; this is the list for those. The first automatic word join used Norwegian words only and found almost nothing, because the notices are titled in English; the object words were then rewritten in both languages. Wave 3 (w3-gates-wide) hand-counted 8 of 11 for Vestland's tender mandates; our complete list for the same county gives 7 of 32 with a closed window, because it also holds the county's many preparatory and follow-up items on the same contracts.
