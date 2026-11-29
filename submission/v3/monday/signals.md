# Signals that work, one sentence each

For a developer at Viran. Each line is one signal that passed our test, written so it can be built: what to read, what to expect, and how long to wait.

How to read a line:

- **Tender followed** is the share of signals that a tender followed, with the count.
- **By chance** is how often the same buyers published such a tender on random days, with no signal. Where the tender must quote a code, a match by chance cannot happen, and the line says what was checked instead.
- **Days early** is the median number of days from the signal to the tender.
- Where the report states a time limit, the sentence has it. Where it does not, the sentence gives the median wait.

Every number is from the report (`../WRITEUP.md`). The section is named at each group. Each signal with its cases and both source documents is in the Explorer: https://before-the-tender.fly.dev/explorer/

## The five headline signals

### 1. The project code (Italy)

**If Italy's project register shows a new code for building works of EUR 5.4 million or more, expect a tender under the same code within 540 days.**

- Where it is public: OpenCUP, Italy's open project register (opencup.gov.it). It puts out a new file every week, and a code shows about 8 days after it is created. The link from code to tender is public too: the code is printed on the tender notice, or the buyer reported it for that tender to Italy's anti-corruption authority, which publishes those reports as open data.
- Tender followed: 19% (562 of 2,901 codes). Mid-sized building works: 14% (809 of 5,762). Supplies, the kind that includes medical devices: 21% (785 of 3,804), and that one works partly, because too many supply codes reach the register after their tender.
- By chance: 0%. A 15-character code cannot match by chance.
- Days early: 202. Half of the tenders come between 64 and 375 days after the code.

### 2. A failed tender comes back (Spain, and Europe)

**If a Spanish review tribunal upholds an appeal against the tender documents, expect the same buyer's new tender for the same thing 30 to 365 days later.**

- Where it is public: the tribunals publish every ruling, within days. Tested on 400 rulings of the tribunals of Andalusia, Madrid and Catalonia.
- Tender followed: 33% (91 of 272).
- By chance: 11%.
- Days early: 145. Half come between 90 and 195 days after the ruling.

**If a result notice on TED says that no winner was chosen, expect the same buyer to tender the same thing again within 180 days.** This one works partly: the wait is short.

- Where it is public: result notices on TED, the EU's tender journal. One field says whether there was a winner.
- Tender followed: 29% (25,283 of 86,504).
- By chance: 9.0%.
- Days early: 25. The requirements are already public, in the papers of the failed tender.

### 3. The list of funded hospitals (Poland)

**If Poland's health ministry marks a hospital's project as supported on one of its ranking lists, expect that hospital's own tender for medical supplies within 365 days.**

- Where it is public: the ministry's pages on gov.pl, one list for each round of funding.
- Tender followed: 37% (185 of 494).
- By chance: 12%, counted at similar hospitals that are not on a list.
- Days early: 98. Half come between 49 and 140 days after the list.

### 4. The design tender of a building (Finland)

**If a buyer publishes a design tender for a named building on Hilma, expect the building tender that names the same building within two years.**

- Where it is public: Hilma, Finland's tender portal (hankintailmoitukset.fi). A notice shows the day it is published.
- Tender followed: 25% (239 of 955).
- By chance: 8.6%.
- Days early: 326. Half come between 180 and 443 days after the design tender.

**If a buyer publishes a tender for temporary premises for a named building, expect the building tender within two years.**

- Tender followed: 36% (27 of 76). By chance: 5.1%. Days early: 170. Tested on only 76 tenders, so the rates are rough.

### 5. Said in a public meeting (8 countries)

**If a council or board meeting hears that a tender is coming, expect that body's tender for the thing named within a year.**

- Where it is public: the video recordings of council, board and committee meetings in Finland, Sweden, Norway, Denmark, Estonia, the United Kingdom, Ireland and the United States. The video sites add captions by machine, and a script searches the captions.
- Tender followed: 68% (32 of 47 statements that a reader could check). Run by script alone, with nobody reading: 21% (602 of 2,916).
- By chance: 0.8% (22 of 2,916 statements matched a tender of a different buyer).
- Days early: 83, from 267 cases in 8 countries.
- This signal was measured by the agents that researched it. It has not been through the common test of the other four.

## The other signals that work, by country

"Code" in the column "By chance" means: the tender quotes the code or number of the signal, so a match by chance cannot happen.

### Europe, on TED (report: the block "Already in Viran's toolbox", sections 7, 9 and 21)

| Signal | Tender followed | By chance | Days early |
|---|---|---|---|
| If a buyer publishes a prior notice with a planned tender date, expect its tender (same product group, title starting the same) within 90 days of that date. [Explorer](https://before-the-tender.fly.dev/explorer/?signal=w4-exhaust-pin-planned-date-all-same-object) | 41% (12,523 of 30,213) | 4.3% | 36 |
| If a contract that cannot be renewed nears its end date, expect the same buyer's new tender with the same first 80 characters in the title. | 21% (12,625 of 60,453) | 12% | 274 |
| If a tender notice states when the buyer's next tender comes, expect a tender from the same buyer in the same product category within 90 days of the stated time. On a re-check of both documents, 47% of the hits (152 of 322) were the same purchase. | 66% (549 of 835) | 41% | 357 |
| If a buyer's first building tender names a building, expect a supply tender for furniture or equipment that names the same building. | 13% (214 of 1,692) | 6.0% | 281 |

### Finland (report: sections 13 and 21)

| Signal | Tender followed | By chance | Days early |
|---|---|---|---|
| If the news names a school or daycare building as damaged, closing or moving out, expect a tender that names the building within a year. [Explorer](https://before-the-tender.fly.dev/explorer/?signal=w4sa-fi-yle-school-unusable) | 34% (50 of 147) | 13.1% | 126 |

### Italy (report: sections 3 and 21)

| Signal | Tender followed | By chance | Days early |
|---|---|---|---|
| If a buyer's purchase programme (serviziocontrattipubblici.it) gains a medical or laboratory line worth EUR 140,000 or more, expect a tender that quotes the line code within a year. | 15% (295 of 1,984) | Code. 91% of the line codes that a tender quotes were public first | 152 |
| If a design contract is signed under a project code, expect a building contract under the same code. | 34% (9,796 of 28,538) | Code | 177 |
| If the ministry's list of funded school projects names a school, expect the building tender for it. [Explorer](https://before-the-tender.fly.dev/explorer/?signal=w4bs-it-school-ranking-works) | 70% (2,631 of 3,777) | not stated | 223 |
| If the university ministry gives a project a recovery-plan code, expect a tender that quotes it. | 55% (42 of 76) | Code | 357 |

### United Kingdom (report: sections 3 and 21)

| Signal | Tender followed | By chance | Days early |
|---|---|---|---|
| If a public body publishes a pipeline notice on Find a Tender, expect a tender notice with the same identifier within a year. | 14% (739 of 5,210). Medical and laboratory: 18% (57 of 324) | Code. In 1,314 of 1,341 cases the pipeline notice came first | 142. Medical and laboratory: 181 |
| England: if a council's forward plan of key decisions lists a purchase, expect the tender. [Explorer](https://before-the-tender.fly.dev/explorer/?signal=w4dt-uk-forward-plan-procure) | 18% (132 of 738) | 3.6% | 112 |
| Scotland: if a buyer opens a market dialogue on the national portal, expect its tender for the same thing. | 45% | 7.1% | not stated |

### Spain (report: section 21)

| Signal | Tender followed | By chance | Days early |
|---|---|---|---|
| If a state water project is put on public display, expect the building tender within two years. [Explorer](https://before-the-tender.fly.dev/explorer/?signal=w4pi-es-boe-statewater-display) | 42% (105 of 252) | 5.4% | 205 |
| If a rail project is put on public display, expect the building tender. | 41% (177 of 436) | 7.4% | 311 |
| If a health research body gets an equipment grant with a code, expect a tender that quotes the code. | 21% (26 of 126) | Code | 283 |

### Portugal (report: section 21)

| Signal | Tender followed | By chance | Days early |
|---|---|---|---|
| If a project gets a favourable environmental impact statement, expect the building tender. | 32% (25 of 79) | 6.1% | 239 |
| If a hospital is on the list of heavy equipment to replace, expect its tender. [Explorer](https://before-the-tender.fly.dev/explorer/?signal=w4-asset-age-pt-prr-heavy-equipment-list) | 73% (82 of 112) | not stated | 170 |

### Poland (report: section 21)

| Signal | Tender followed | By chance | Days early |
|---|---|---|---|
| If the first version of a buyer's yearly purchasing plan has a medical or laboratory line, expect a tender that quotes the line within 240 days. [Explorer](https://before-the-tender.fly.dev/explorer/?signal=pl-plan-first-lines-medlab) | 45% (1,899 of 4,176) | Code | 84 |

### Romania (report: section 21)

| Signal | Tender followed | By chance | Days early |
|---|---|---|---|
| If a hospital is on a recovery-plan list of funded medical devices, expect the hospital's own tender within a year. [Explorer](https://before-the-tender.fly.dev/explorer/?signal=w4-device-lists-ro-pnrr-health-list-org) | 33% (61 of 184) | 2 of 95 hospitals on the unfunded reserve list | 188 |

### Czechia (report: section 21)

| Signal | Tender followed | By chance | Days early |
|---|---|---|---|
| If the review body strikes down the tender documents, expect the buyer to publish the tender again. [Explorer](https://before-the-tender.fly.dev/explorer/?signal=frt-cz-uohs-cancel-procedure) | 54% (36 of 67) | 14% | 70 |
| If a buyer hires a firm to run a tender for it and the contract names that tender, expect that tender. | 33% (342 of 1,034) | 1.9% | 66 |

### France (report: section 21)

| Signal | Tender followed | By chance | Days early |
|---|---|---|---|
| If a tender for an architect names a building, expect the building tender within two years. [Explorer](https://before-the-tender.fly.dev/explorer/?signal=w4bs-fr-architect-call-works) | 26% (3,776 of 14,370) | 4.5% | 435 |
| If a council decides to launch a purchase, expect the tender. | 20% (81 of 413) | 4% | 31 |

### Germany (report: section 21)

| Signal | Tender followed | By chance | Days early |
|---|---|---|---|
| If a council paper authorises a tender, expect the tender. | 26% (57 of 220) | 12% | 58 |
| If the first building tender for a building is out, expect a separate tender for its technical systems within a year. | 51% (410 of 803) | 12% | 80 |
| If the first building tender for a building is out, expect a tender for the finishing works. | 42% | not stated | 153 |

### Norway, Denmark, Sweden, the Netherlands (report: the block "Already in Viran's toolbox" and section 21)

| Signal | Tender followed | By chance | Days early |
|---|---|---|---|
| Norway: if a buyer publishes a planning notice on the national tender portal, expect its tender within a year (same buyer, and three words of the title that name the thing bought). [Explorer](https://before-the-tender.fly.dev/explorer/?signal=no-doffin-planning-notice-title-three-object-words) | 44% (832 of 1,903) | 6.7% | 92 |
| Norway: if a buyer opens a market dialogue on the national portal, expect its tender for the same thing. [Explorer](https://before-the-tender.fly.dev/explorer/?signal=w4-exhaust-mkt-no-doffin-dialogue) | 39% (911 of 2,325). Medical and laboratory: 52% (160 of 309) | 8.3% | 107 |
| Denmark: the same signal. | 48% (347 of 724) | 6.7% | 75 |
| Sweden: the same signal. | 42% | 5.9% | not stated |
| The Netherlands: the same signal. | 24% | 5.0% | 145 |

### Greece (report: section 21)

| Signal | Tender followed | By chance | Days early |
|---|---|---|---|
| If a project gets a public investment code, expect a tender that quotes it. | 36% (497 of 1,385) | Code | 117 |
| If a project gets a funding code, expect a tender that quotes it. | 23% (1,437 of 6,218) | Code | 160 |

### Japan (report: sections 4 and 21)

| Signal | Tender followed | By chance | Days early |
|---|---|---|---|
| If a national body publishes a draft specification or a request for product information, expect the tender with the same item name, from the same group of agencies in the same prefecture, within 100 days. | 59% (577 of 982). Medical and scientific equipment: 65% (199 of 305) | 7.7%. Medical and scientific: 9.7% | 59 |
| If a hospital budget names a device, expect the tender for it. [Explorer](https://before-the-tender.fly.dev/explorer/?signal=jp-hospital-budget-lines-wide) | 49% (37 of 75) | 7% | 105 |
| If the order forecast for building works lists a job, expect the tender. | 58% (1,366 of 2,336) | 0.5% | 50 |

### United States (report: sections 11, 14 and 21)

| Signal | Tender followed | By chance | Days early |
|---|---|---|---|
| Veterans' health department: if a notice seeks a designer for a numbered project, expect the building tender within a year. Counted on a list frozen on 28 November 2025 and checked a year later. | 128 of 999 | In reverse order (building tender first, designer notice after): 2 of 2,109 | not stated |
| Massachusetts: if the state invites a school into a feasibility study, expect the district's notice that seeks a designer. | 93% (133 of 143) | 3.5% | 70 |
| Massachusetts: if a town votes to borrow for a named building, expect the tender. After a lost vote: 8 of 45. [Explorer](https://before-the-tender.fly.dev/explorer/?signal=w4us-ma-debt-exclusion-construction) | 46% (197 of 433) | 9.1% | 231 |
| Indiana: if a road project gets a project number, expect a tender that quotes it. | 33% (653 of 1,971) | Code | 497 |

One US signal passed the test on past data and did not hold on the frozen list: a New York City public hospital files for a state permit for a named unit or machine. On past data 34% (23 of 67) against 8.0%, 240 days. On the frozen list 4 of 17 against 3 of 17. Do not build on it yet.

### China, Australia, Brazil, Peru, World Bank borrowers (report: section 21)

| Signal | Tender followed | By chance | Days early |
|---|---|---|---|
| China, two provinces: if a buyer publishes a notice of intent, expect the tender. | 56% (12,357 of 21,947) and 55% (3,982 of 7,289) | 9.0% and 7.9% | 55 |
| Australia: if a purchasing plan has a line with a reference, expect the tender that quotes the reference. | 28% (292 of 1,029) | Code | 113 |
| Brazil: if the register of federal grant agreements shows a new agreement, expect a tender that quotes it. | 66% | Code | 289 |
| Peru: if a project gets an investment code, expect a tender that quotes it. | 29% (13,379 of 46,525) | Code | 247 |
| World Bank borrowers: if the borrower's purchasing plan gains a medical or laboratory line for goods with open bidding, expect the tender. [Explorer](https://before-the-tender.fly.dev/explorer/?signal=w4df-wbplan-medlab-goods-rfb) | 31% (201 of 647) | not stated | 47 |

## Works partly, and still worth reading

- **A building tender, then equipment and furniture.** If a buyer's building tender names a building, expect the tenders for what goes inside within three years. 10% (1,592 of 15,910 named public buildings in Europe). Such a tender is 3.2 times as common in the three years after the building tender as in the three years before it. The first one comes a median 428.5 days after the building tender. Many buyers order furniture from a contract they already have, with no new tender.
- **Seen from orbit.** At 10 of 11 hospital buildings the first tender for imaging equipment came after the start of works was seen from orbit, a median 12 months later. The building tender is the earlier signal. The satellite confirms that the works started.

## What does not work

269 of the 1,633 tested signals do not work, and they stay on the list in the Explorer. Three to skip: a cyber attack on a public body (13 of 16 bodies tendered IT in the year after, 14 of 16 in the year before), a grant matched by buyer alone (98% against 98% by chance), and the age of a device, a vehicle or a building as a date (0.67 to 1.15 times as often as on random days).
