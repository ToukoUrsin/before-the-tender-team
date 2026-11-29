# w4-devfinance: development banks, from project pipeline to tender (the code route)

Lane lead report, written 28 Nov 2026 22:51 UTC. Every number below was computed on 28 Nov 2026 from the banks' own open data. Bench verdicts are the cards in `hackathon/lab/cards/w4/`. Work files: `/bulk2/runs/prompthack-viran/work/w4-devfinance/`.

## What this lane shows

A development bank gives every project a number years before anything is bought, and the bank files every tender notice of the project under that number. At the World Bank, IDB and EBRD the number is in the notice record or text itself; at ADB and AfDB the bank's tender list files the notice under the project number and the notice text usually prints the loan number instead. So the join is exact, and the question is only: once the number is public, how likely is a tender, and when. We measured that on complete project lists, bank by bank.

### The short version

**Where the code route works.** World Bank, Inter-American Development Bank (IDB), EBRD, Asian Development Bank (ADB) and, more weakly, the African Development Bank. The bank files every tender notice under the project number, so one number links the first public sign to the tender with no guessing. At the World Bank, IDB and EBRD the number is in the notice itself. At ADB the tender list files the notice under the project number; only 85 of 1,081 notice files we read print it (839 print the loan or grant number). At the African Development Bank (AfDB) the notice is tied to the project by the bank's own document link or by the loan number printed in the notice; 244 of 1,551 calls could not be tied to a project.

**Where it does not.** EIB inside the EU: the tender on TED does not quote the EIB project, and at organisation level the borrower tenders as often on random days (68% against 64%). Council of Europe Development Bank: 85% against 89% on random days. Green Climate Fund: no project code in tenders. Nordic Investment Bank: weak (52% against 40%). KfW: no open archive of notices, not measurable. UN Development Business stopped on 31 March 2025.

**The countdown on one project number (World Bank, complete project lists from 2016).**

| What becomes public | What follows | How often | Median lead |
|---|---|---|---|
| Project enters the pipeline | first tender of any kind within 3 years | 39% (957 of 2,471) | 690 days |
| Project enters the pipeline | first works tender within 3 years | 16% (405 of 2,471) | 762 days |
| Board approval (appraisal document) | first tender of any kind within 2 years | 50% (933 of 1,861) | 403 days |
| Board approval | first works tender within 2 years | 22% (402 of 1,861) | 447.5 days |
| General procurement notice, project with no tender yet | first tender within 1 year | 37% (536 of 1,446); any approved project with no tender yet: 30% | 172.5 days |
| Call for a design or feasibility consultant | works tender of the project within 2 years | 59% (554 of 943); 35% already in the same span before | 170.5 days |
| Procurement plan line, goods, open bidding | that tender within 1 year | 40% (2,321 of 5,794) | 54 days |
| Procurement plan line sent for the bank's review | that tender within 180 days | 58% (344 of 590) | 34 days |

We read 298 hits of these cards by hand (section "Hand read of the PROVEN cards"). The pipeline, approval and plan-line rows hold (plan lines: 20 of 20 and 17 of 20 hits read). The general-notice row and the design row do not add much to what the project stage already tells, and we show them as PARTIAL.

The same ladder holds at the other banks. IDB: approval to first works tender 33% (195 of 596), median 522 days; pipeline entry to first works or goods tender 30% (148 of 499), median 660 days. EBRD: general procurement notice to first works or goods tender 56% (210 of 372), median 50.5 days; project summary of a project with no notice yet 25% (84 of 330), median 367.5 days (shown as PARTIAL after our hand read). ADB: infrastructure project enters the pipeline, number not yet tendered, 27% (93 of 345), median 392 days; ADB project approved with no call yet, 32% (117 of 370), median 284 days (shown as PARTIAL after our hand read). AfDB: project approved, first call on the bank's notice list, 17% (141 of 839), median 390 days.

**Medical and laboratory.** The old card `wb-procurement-plan-lines-medical` stays PARTIAL at 6% (21 of 360): it dates the plan line by the latest plan and mixes all purchase methods. A new rule, `w4df-wbplan-medlab-goods-rfb`, dates the line by the first plan that shows it and keeps only lines under open bidding: 31% (201 of 647), median 47 days, PROVEN; 19 of 20 hits read hold and all 20 objects are medical or laboratory. Counting every record with a doubtful date as zero lead, the median is still 34 days. World Bank health project approved: the card says a medical or laboratory goods tender follows in 19% within 2 years (28 of 149). Read by hand, 23 of 149 (15%) are medical or laboratory equipment; the rest are ambulances, medicines and IT, so we show the card as PARTIAL. Health project enters the pipeline: 33 of 174 (19%) within 3 years after the same hand read (card: 42 of 174), median 787.5 days. IDB health and science project approved: 19% (21 of 111), median 665 days (shown as PARTIAL after our hand read). Medical and laboratory goods are bought well outside health projects: of 1,731 such World Bank invitations (an upper bound: the word list also catches ambulances and medicines), only 372 come from projects listed in the Health sector; agriculture (217) and education (167) projects buy laboratories too.

**Read every rate as a lower bound.** The bank sites do not carry every tender. Of 1,306 World Bank projects approved from 2018, 36% show a works invitation on the bank site within 3 years, but 53% show a works contract award within 4 years. The rest were tendered on national portals only.

**The control.** Any consultant call from a live World Bank project is followed by a works tender in 35% of cases, six times random days. A project only buys during a few years of its life. So the consultant rules must beat the project life cycle, not random days. Neither does cleanly. The supervision call (64%) comes with the works it supervises, not before them. The design call (59%) is ahead of the works it designs two to one, but only one design call in five is followed by that works tender within two years (19.6%, against 9.6% before). Both are PROVEN on the bench and shown as PARTIAL after our hand read.

**Open predictions a supplier can act on now** are listed in `/bulk3/runs/prompthack-viran/w4-devfinance/`: `open_predictions_wb.csv`, `open_predictions_wbplan.csv`, `open_predictions_wbplan_medlab.csv`, `open_predictions_ebrd.csv`.

## Summary of every signal (bench verdicts)

How to read the baseline column. For a rule joined by the exact project number, the bench checks that the number was not already in a tender before the signal ("number seen before"); the two percentages after it are for reference only: how often the same organisations publish a tender of that kind after the signal, and on random days. We print no lift for these rules: random days before the project existed are empty by construction, so the lift printed on the card is too high. For a rule joined by organisation, the three percentages are the same organisations on random days, similar organisations without the signal, and the same span just before the signal.

| Signal | Bank | What it predicts | Verdict (bench card) | Signals scored | Followed by the tender | Baseline | Lift over random days | Median lead | Bundles (hit / miss) |
|---|---|---|---|---|---|---|---|---|---|
| `wb-pipeline-entry-works` | World Bank | World Bank: project enters the pipeline, then the first works tender | **PROVEN** | 2,471 | 16% (405 of 2,471) | number seen before: 4 of 900; same organisations 72% after, 43% on random days | not used (exact number) | 762 d | 34 / 12 |
| `wb-pipeline-entry-any-bid` | World Bank | World Bank: project enters the pipeline, then the first tender of any kind | **PROVEN** | 2,471 | 39% (957 of 2,471) | number seen before: 14 of 1556; same organisations 70% after, 21% on random days | not used (exact number) | 690 d | 34 / 12 |
| `wb-appraisal-doc-works` | World Bank | World Bank: appraisal document at board approval, then the first works tender | **PROVEN** | 1,861 | 22% (402 of 1,861) | number seen before: 45 of 955; same organisations 62% after, 34% on random days | not used (exact number) | 447.5 d | 34 / 12 |
| `wb-appraisal-doc-goods` | World Bank | World Bank: appraisal document at board approval, then the first goods tender | **PROVEN** | 1,861 | 39% (717 of 1,861) | number seen before: 47 of 1293; same organisations 65% after, 26% on random days | not used (exact number) | 418 d | 34 / 12 |
| `wb-appraisal-doc-any-bid` | World Bank | World Bank: appraisal document at board approval, then the first tender | **PROVEN** | 1,861 | 50% (933 of 1,861) | number seen before: 101 of 1552; same organisations 65% after, 16% on random days | not used (exact number) | 403 d | 34 / 12 |
| `wb-gpn-first-bid` | World Bank | World Bank: general procurement notice, then the first tender | **PARTIAL** | 1,686 | 41% (686 of 1,686) | number seen before: 274 of 1347; same organisations 55% after, 16% on random days | not used (exact number) | 154.5 d | 34 / 12 |
| `wb-gpn-first-works` | World Bank | World Bank: general procurement notice, then the first works tender | **PARTIAL** | 1,503 | 27% (408 of 1,503) | number seen before: 101 of 779; same organisations 71% after, 35% on random days | not used (exact number) | 322.5 d | 34 / 12 |
| `wb-gpn-fresh-first-bid` | World Bank | World Bank: general procurement notice, then the first tender (projects with no earlier tender) | **PROVEN** on the bench; **shown as PARTIAL** after our hand read | 1,446 | 37% (536 of 1,446) | number seen before: 0 of 1073; same organisations 54% after, 16% on random days | not used (exact number) | 172.5 d | 34 / 12 |
| `wb-gpn-fresh-first-works` | World Bank | World Bank: general procurement notice, then the first works tender (projects with no earlier tender) | **PROVEN** on the bench; **shown as PARTIAL** after our hand read | 1,295 | 24% (317 of 1,295) | number seen before: 0 of 605; same organisations 71% after, 36% on random days | not used (exact number) | 342 d | 34 / 12 |
| `wb-design-consultant-works` | World Bank | World Bank: call for a design or feasibility consultant, then the works tender | **PROVEN** on the bench; **shown as PARTIAL** after our hand read | 943 | 59% (554 of 943) | 6% on random days, 36% for similar organisations, 35% in the same span before | 9.0 | 170.5 d | 20 / 12 |
| `wb-supervision-consultant-works` | World Bank | World Bank: call for a works supervision consultant, then the works tender | **PROVEN** on the bench; **shown as PARTIAL** after our hand read | 2,875 | 64% (1,847 of 2,875) | 9% on random days, 18% for similar organisations, 43% in the same span before | 6.77 | 86 d | 25 / 12 |
| `wb-site-safeguard-doc-works` | World Bank | World Bank: site-level environmental or resettlement document, then the works tender | **PROVEN** on the bench; **shown as DEAD** after our hand read | 572 | 39% (223 of 572) | 11% on random days, 21% for similar organisations, 45% in the same span before | 3.54 | 84 d | 0 / 0 |
| `wb-appraisal-health-medlab-goods` | World Bank | World Bank: health project approved, then the first medical or laboratory goods tender | **PROVEN** on the bench; **shown as PARTIAL** after our hand read | 149 | 19% (28 of 149) | number seen before: 2 of 81; same organisations 46% after, 31% on random days | not used (exact number) | 527.5 d | 20 / 12 |
| `wb-pipeline-health-medlab-goods` | World Bank | World Bank: health project enters the pipeline, then the first medical or laboratory goods tender | **PROVEN** | 174 | 24% (42 of 174) | number seen before: 0 of 80; same organisations 59% after, 31% on random days | not used (exact number) | 787.5 d | 28 / 12 |
| `wb-appraisal-doc-medlab-goods` | World Bank | World Bank: any project approved, then the first medical or laboratory goods tender | **PARTIAL** | 1,670 | 9% (143 of 1,670) | number seen before: 2 of 315; same organisations 69% after, 45% on random days | not used (exact number) | 665 d | 19 / 12 |
| `wb-appraisal-health-facility-works` | World Bank | World Bank: health project approved, then the first hospital, clinic or laboratory works tender | **PARTIAL** | 148 | 12% (18 of 148) | number seen before: 1 of 34; same organisations 51% after, 31% on random days | not used (exact number) | 811 d | 15 / 12 |
| `wb-other-consultant-works-control` | World Bank | World Bank control: any other consultant call, then a works tender | **PROVEN** on the bench; **shown as PARTIAL** after our hand read | 35,272 | 35% (12,218 of 35,272) | 6% on random days, 9% for similar organisations, 25% in the same span before | 6.04 | 118 d | 0 / 0 |
| `idb-approval-first-goods` | IDB | IDB: investment loan approved, then the first goods tender quoting the project number | **PROVEN** | 1,091 | 20% (219 of 1,091) | number seen before: 5 of 375; same organisations 42% after, 30% on random days | not used (exact number) | 599 d | 215 / 13 |
| `idb-approval-first-works` | IDB | IDB: investment loan approved, then the first works tender quoting the project number | **PROVEN** | 596 | 33% (195 of 596) | number seen before: 20 of 352; same organisations 55% after, 35% on random days | not used (exact number) | 522 d | 188 / 12 |
| `idb-approval-health-science-first-medlab-goods` | IDB | IDB: health or science operation approved, then the first tender for medical or laboratory equipment quoting the project number | **PROVEN** on the bench; **shown as PARTIAL** after our hand read | 111 | 19% (21 of 111) | number seen before: 0 of 36; same organisations 54% after, 46% on random days | not used (exact number) | 665 d | 18 / 16 |
| `idb-design-consultant-first-works` | IDB | IDB: the project hires a design or studies consultant, then the first works tender of the project | **PROVEN** on the bench; **shown as PARTIAL** after our hand read | 390 | 15% (57 of 390) | number seen before: 0 of 93; same organisations 23% after, 12% on random days | not used (exact number) | 278 d | 43 / 12 |
| `idb-gpn-first-works-goods` | IDB | IDB: general procurement notice, then the first works or goods tender of the project | **PARTIAL** | 929 | 33% (310 of 929) | number seen before: 75 of 575; same organisations 44% after, 24% on random days | not used (exact number) | 125 d | 309 / 13 |
| `idb-gpn-health-science-first-medlab-goods` | IDB | IDB: general procurement notice of a health or science project with no tender yet, then the first tender for medical or laboratory equipment | **PARTIAL** | 81 | 14% (11 of 81) | number seen before: 0 of 27; same organisations 39% after, 30% on random days | not used (exact number) | 179 d | 10 / 16 |
| `idb-gpn-no-prior-call-first-works-goods` | IDB | IDB: general procurement notice while no works or goods tender exists yet, then the first works or goods tender of the project | **PROVEN** on the bench; **shown as PARTIAL** after our hand read | 847 | 32% (270 of 847) | number seen before: 0 of 495; same organisations 42% after, 23% on random days | not used (exact number) | 133 d | 269 / 13 |
| `idb-pipeline-entry-first-works-goods` | IDB | IDB: project appears in the pipeline (before Board approval), then the first works or goods tender quoting the project number | **PROVEN** | 499 | 30% (148 of 499) | number seen before: 2 of 259; same organisations 53% after, 39% on random days | not used (exact number) | 660 d | 140 / 29 |
| `w4df-adb-approval-first-call` | ADB | ADB: investment project approved, then the first invitation for bids filed under the project number | **PARTIAL** | 510 | 37% (191 of 510) | number seen before: 174 of 358; same organisations 66% after, 38% on random days | not used (exact number) | 260 d | 35 / 13 |
| `w4df-adb-approval-first-goods-w1095` | ADB | ADB: investment project approved, then the first goods notice filed under the project number (1,095-day window) | **PARTIAL** | 419 | 16% (65 of 419) | number seen before: 36 of 137; same organisations 76% after, 64% on random days | not used (exact number) | 500 d | 0 / 0 |
| `w4df-adb-approval-first-goods` | ADB | ADB: investment project approved, then the first goods notice filed under the project number | **PARTIAL** | 508 | 12% (60 of 508) | number seen before: 36 of 137; same organisations 71% after, 61% on random days | not used (exact number) | 362 d | 0 / 0 |
| `w4df-adb-approval-first-works` | ADB | ADB: investment project approved, then the first works notice filed under the project number | **PARTIAL** | 502 | 27% (134 of 502) | number seen before: 132 of 283; same organisations 68% after, 43% on random days | not used (exact number) | 277.5 d | 0 / 0 |
| `w4df-adb-approval-new-first-call` | ADB | ADB: investment project approved and its number not yet on the tender list, then the first invitation for bids filed under the project number | **PROVEN** on the bench; **shown as PARTIAL** after our hand read | 370 | 32% (117 of 370) | number seen before: 0 of 184; same organisations 72% after, 44% on random days | not used (exact number) | 284 d | 0 / 0 |
| `w4df-adb-approval-new-first-goods-w1095` | ADB | ADB: investment project approved and its number not yet on the tender list, then the first goods notice filed under the project number (1,095-day wind | **PROVEN** on the bench; **shown as PARTIAL** after our hand read | 300 | 14% (43 of 300) | number seen before: 0 of 81; same organisations 77% after, 61% on random days | not used (exact number) | 500 d | 0 / 0 |
| `w4df-adb-approval-new-first-goods` | ADB | ADB: investment project approved and its number not yet on the tender list, then the first goods notice filed under the project number | **PARTIAL** | 368 | 11% (40 of 368) | number seen before: 0 of 81; same organisations 70% after, 58% on random days | not used (exact number) | 406 d | 0 / 0 |
| `w4df-adb-approval-new-first-works` | ADB | ADB: investment project approved and its number not yet on the tender list, then the first works notice filed under the project number | **PROVEN** on the bench; **shown as PARTIAL** after our hand read | 363 | 22% (81 of 363) | number seen before: 0 of 140; same organisations 75% after, 52% on random days | not used (exact number) | 280 d | 0 / 0 |
| `w4df-adb-pam-goods-project-call` | ADB | ADB: the project administration manual lists goods packages planned ahead, then the first goods invitation under the project | **PROVEN** | 40 | 32% (13 of 40) | number seen before: 0 of 20; same organisations 88% after, 52% on random days | not used (exact number) | 425 d | 12 / 14 |
| `w4df-adb-pam-package-call` | ADB | ADB: a goods or works package named in the project administration manual, then the invitation for bids under the same project that quotes that package | **PARTIAL** | 555 | 7% (38 of 555) | number seen before: 2 of 56; same organisations 91% after, 15% on random days | not used (exact number) | 567 d | 30 / 10 |
| `w4df-adb-pam-package-intl-call` | ADB | ADB: a package planned for international or open competitive bidding in the project administration manual, then the invitation quoting that package nu | **PARTIAL** | 397 | 7% (28 of 397) | number seen before: 2 of 46; same organisations 96% after, 10% on random days | not used (exact number) | 413 d | 0 / 0 |
| `w4df-adb-pam-package-medgoods-call` | ADB | ADB health projects: a goods package named in the project administration manual, then the invitation quoting that package number | **PARTIAL** | 171 | 6% (10 of 171) | number seen before: 0 of 16; same organisations 79% after, 16% on random days | not used (exact number) | 719.5 d | 0 / 0 |
| `w4df-adb-pam-package-medtech-call` | ADB | ADB: a medical or laboratory equipment package named in the project administration manual, then the invitation quoting that package number | **PARTIAL** | 43 | 5% (2 of 43) | number seen before: 0 of 4; same organisations 83% after, 19% on random days | not used (exact number) | 772 d | 0 / 0 |
| `w4df-adb-pam-works-project-call` | ADB | ADB: the project administration manual lists works packages planned ahead, then the first works invitation under the project | **PROVEN** | 34 | 32% (11 of 34) | number seen before: 0 of 17; same organisations 78% after, 45% on random days | not used (exact number) | 249 d | 11 / 16 |
| `w4df-adb-pipeline-first-call` | ADB | ADB: project enters the pipeline (first concept-stage document), then the first invitation for bids filed under the project number | **PARTIAL** | 666 | 18% (118 of 666) | number seen before: 18 of 175; same organisations 74% after, 56% on random days | not used (exact number) | 363 d | 36 / 12 |
| `w4df-adb-pipeline-infra-first-call` | ADB | ADB: infrastructure project enters the pipeline (first concept-stage document), then the first invitation for bids filed under the project number | **PARTIAL** | 363 | 29% (105 of 363) | number seen before: 18 of 141; same organisations 75% after, 45% on random days | not used (exact number) | 343 d | 0 / 0 |
| `w4df-adb-pipeline-infra-new-first-call-d140` | ADB | ADB: infrastructure project enters the pipeline and its number is not yet on the tender list (dates scored 140 days late), then the first invitation f | **PROVEN** | 307 | 24% (73 of 307) | number seen before: 0 of 101; same organisations 75% after, 50% on random days | not used (exact number) | 535 d | 26 / 12 |
| `w4df-adb-pipeline-infra-new-first-call` | ADB | ADB: infrastructure project enters the pipeline and its number is not yet on the tender list, then the first invitation for bids filed under the proje | **PROVEN** | 345 | 27% (93 of 345) | number seen before: 0 of 123; same organisations 75% after, 47% on random days | not used (exact number) | 392 d | 36 / 12 |
| `w4df-afdb-approval-first-call` | AfDB | AfDB: project approved, then the first invitation for bids or specific procurement notice AfDB links to the project | **PARTIAL** | 788 | 10% (80 of 788) | number seen before: 13 of 161; same organisations n/a after, n/a on random days | not used (exact number) | 347.5 d | 36 / 12 |
| `w4df-afdb-approval-site-first-call` | AfDB | AfDB: project approved, then the first invitation for bids or specific procurement notice on the AfDB site list matched to the project | **PROVEN** | 839 | 17% (141 of 839) | number seen before: 18 of 256; same organisations n/a after, n/a on random days | not used (exact number) | 390 d | 31 / 10 |
| `w4df-afdb-approval-site-first-goods` | AfDB | AfDB: project approved, then the first goods notice on the AfDB site list matched to the project | **PARTIAL** | 838 | 9% (74 of 838) | number seen before: 4 of 146; same organisations n/a after, n/a on random days | not used (exact number) | 435.5 d | 0 / 0 |
| `w4df-afdb-approval-site-first-works` | AfDB | AfDB: project approved, then the first works notice on the AfDB site list matched to the project | **PARTIAL** | 830 | 9% (72 of 830) | number seen before: 11 of 154; same organisations n/a after, n/a on random days | not used (exact number) | 391.5 d | 0 / 0 |
| `w4df-ceb-approval-works` | CEB | CEB: project approved for a named public or non-profit borrower in the EU -> works tender from that borrower on TED | **DEAD** | 61 | 85% (52 of 61) | 89% on random days, 81% for similar organisations, 90% in the same span before | 0.98 | 35.5 d | 0 / 0 |
| `w4df-ebrd-approval-works-goods` | EBRD | EBRD: board approval -> first works or goods tender on ECEPP with the same project number | **PARTIAL** | 350 | 31% (109 of 350) | number seen before: 56 of 207; same organisations 65% after, 25% on random days | not used (exact number) | 354 d | 0 / 0 |
| `w4df-ebrd-gpn-contract-line` | EBRD | EBRD: a contract named on its own line in a general procurement notice -> the tender for that contract, same project number | **PROVEN** on the bench; **shown as PARTIAL** after our hand read | 453 | 18% (80 of 453) | number seen before: 2 of 141; same organisations 91% after, 21% on random days | not used (exact number) | 67.5 d | 69 / 49 |
| `w4df-ebrd-gpn-works-goods` | EBRD | EBRD: general procurement notice -> first works or goods tender for the same project number | **PROVEN** | 372 | 56% (210 of 372) | number seen before: 10 of 324; same organisations 92% after, 19% on random days | not used (exact number) | 50.5 d | 85 / 39 |
| `w4df-ebrd-psd-consultancy` | EBRD | EBRD: project summary document -> first consultancy tender on ECEPP with the same project number | **PARTIAL** | 374 | 36% (133 of 374) | number seen before: 24 of 207; same organisations 61% after, 27% on random days | not used (exact number) | 313 d | 0 / 0 |
| `w4df-ebrd-psd-eu-org-works-goods` | EBRD | EBRD: project summary for a state-sector client in an EU member state -> works or goods tender from that client on TED | **DEAD** | 28 | 96% (27 of 28) | 89% on random days, 96% for similar organisations, 89% in the same span before | 1.12 | 28 d | 0 / 0 |
| `w4df-ebrd-psd-fresh-works-goods` | EBRD | EBRD: project summary document of a project with no notice yet -> first works or goods tender on ECEPP with the same project number | **PROVEN** on the bench; **shown as PARTIAL** after our hand read | 330 | 25% (84 of 330) | number seen before: 0 of 157; same organisations 58% after, 26% on random days | not used (exact number) | 367.5 d | 72 / 29 |
| `w4df-ebrd-psd-goods` | EBRD | EBRD: project summary document -> first goods tender on ECEPP with the same project number | **PARTIAL** | 374 | 14% (52 of 374) | number seen before: 12 of 91; same organisations 61% after, 26% on random days | not used (exact number) | 308.5 d | 0 / 0 |
| `w4df-ebrd-psd-works-goods` | EBRD | EBRD: project summary document -> first works or goods tender on ECEPP with the same project number | **PARTIAL** | 374 | 29% (108 of 374) | number seen before: 28 of 201; same organisations 61% after, 27% on random days | not used (exact number) | 337 d | 85 / 31 |
| `w4df-ebrd-psd-works` | EBRD | EBRD: project summary document -> first works tender on ECEPP with the same project number | **PARTIAL** | 374 | 18% (67 of 374) | number seen before: 19 of 153; same organisations 61% after, 25% on random days | not used (exact number) | 361 d | 0 / 0 |
| `w4df-eib-pipeline-eu-health-edu-works` | EIB | EIB: pipeline entry inside the EU (health, education) -> works tender from the promoter on TED | **DEAD** | 66 | 74% (49 of 66) | 70% on random days, 71% for similar organisations, 74% in the same span before | 1.07 | 75 d | 0 / 0 |
| `w4df-eib-pipeline-eu-public-works` | EIB | EIB: pipeline entry inside the EU (public promoters, all sectors) -> works tender from the promoter on TED | **DEAD** | 349 | 68% (239 of 349) | 64% on random days, 71% for similar organisations, 65% in the same span before | 1.06 | 46 d | 0 / 0 |
| `w4df-eib-pipeline-noneu-ted` | EIB | EIB: pipeline entry outside the EU -> TED tender from the promoter that names the EIB | **PARTIAL** | 20 | 45% (9 of 20) | n/a on random days, 54% for similar organisations, n/a in the same span before | n/a | 199 d | 2 / 10 |
| `w4df-nib-loan-works` | NIB | NIB: loan agreed with a public-sector or utility borrower -> works tender from that borrower on TED | **PARTIAL** | 67 | 52% (35 of 67) | 40% on random days, 40% for similar organisations, 47% in the same span before | 1.3 | 125 d | 0 / 0 |
| `w4df-wbplan-cancelled-then-back-works` | World Bank (procurement plans) | World Bank procurement plans: a works line is cancelled after its notice was published, then comes back under a new number | **PROVEN** on the bench; **shown as PARTIAL** after our hand read | 866 | 15% (128 of 866) | number seen before: 12 of 170; same organisations 78% after, 29% on random days | not used (exact number) | 92 d | 19 / 12 |
| `w4df-wbplan-cancelled-then-back` | World Bank (procurement plans) | World Bank procurement plans: a line is cancelled after its notice was published, then comes back under a new number | **PROVEN** on the bench; **shown as PARTIAL** after our hand read | 2,030 | 11% (233 of 2,030) | number seen before: 18 of 326; same organisations 85% after, 21% on random days | not used (exact number) | 64 d | 23 / 12 |
| `w4df-wbplan-date-moved-near` | World Bank (procurement plans) | World Bank procurement plans: planned notice date re-set to within 60 days | **PROVEN** on the bench; **shown as PARTIAL** after our hand read | 1,421 | 36% (508 of 1,421) | number seen before: 0 of 642; same organisations 79% after, 11% on random days | not used (exact number) | 39 d | 32 / 12 |
| `w4df-wbplan-first-plan-goods` | World Bank (procurement plans) | World Bank: first procurement plan of a project, then the first goods tender | **PROVEN** on the bench; **shown as PARTIAL** after our hand read | 3,327 | 23% (777 of 3,327) | number seen before: 50 of 1907; same organisations 53% after, 25% on random days | not used (exact number) | 183 d | 30 / 12 |
| `w4df-wbplan-first-plan-works` | World Bank (procurement plans) | World Bank: first procurement plan of a project, then the first works tender | **PARTIAL** | 3,327 | 10% (336 of 3,327) | number seen before: 48 of 1249; same organisations 54% after, 34% on random days | not used (exact number) | 186.5 d | 0 / 0 |
| `w4df-wbplan-goods-rfb-int` | World Bank (procurement plans) | World Bank procurement plans: new goods lines, Request for Bids, Open - International | **PROVEN** | 1,106 | 50% (555 of 1,106) | number seen before: 7 of 743; same organisations 91% after, 13% on random days | not used (exact number) | 69 d | 32 / 12 |
| `w4df-wbplan-goods-rfb` | World Bank (procurement plans) | World Bank procurement plans: new goods lines under Request for Bids | **PROVEN** | 5,794 | 40% (2,321 of 5,794) | number seen before: 29 of 3214; same organisations 84% after, 16% on random days | not used (exact number) | 54 d | 35 / 12 |
| `w4df-wbplan-medlab-goods-rfb` | World Bank (procurement plans) | World Bank procurement plans: new medical and laboratory goods lines under Request for Bids (repaired join) | **PROVEN** | 647 | 31% (201 of 647) | number seen before: 3 of 273; same organisations 84% after, 15% on random days | not used (exact number) | 47 d | 34 / 12 |
| `w4df-wbplan-under-review` | World Bank (procurement plans) | World Bank procurement plans: a line turns Under Review before any notice | **PROVEN** | 590 | 58% (344 of 590) | number seen before: 0 of 442; same organisations 91% after, 11% on random days | not used (exact number) | 34 d | 30 / 12 |
| `w4df-wbplan-works-rfb-all` | World Bank (procurement plans) | World Bank procurement plans: every new works line under Request for Bids | **PARTIAL** | 5,992 | 42% (2,525 of 5,992) | number seen before: 65 of 3461; same organisations 88% after, 15% on random days | not used (exact number) | 24 d | 30 / 12 |
| `w4df-wbplan-works-rfb-int` | World Bank (procurement plans) | World Bank procurement plans: new works lines, Request for Bids, Open - International | **PROVEN** | 476 | 47% (224 of 476) | number seen before: 6 of 349; same organisations 82% after, 12% on random days | not used (exact number) | 90 d | 33 / 12 |
| `w4df-wbplan-works-rfb` | World Bank (procurement plans) | World Bank procurement plans: new works lines under Request for Bids, by estimated value | **PROVEN** on the bench; **shown as PARTIAL** after our hand read | 3,744 | 37% (1,399 of 3,744) | number seen before: 65 of 3461; same organisations 87% after, 16% on random days | not used (exact number) | 33 d | 28 / 12 |

Cards this lane shows lower than the bench verdict (caveat files in `hackathon/wave4/caveats/`):

- `idb-approval-health-science-first-medlab-goods`: PROVEN on the bench, shown as **PARTIAL**. All 21 hits read; 18 hold (3 are consumables: medical supplies, PCR test kits, rapid tests). 18 of 111 is 16.2% (interval from 10.5%), and the same health ministries buy medical goods all the time: for agencies already buying, 78.0% after against 75.1% on random days, lift 1.04.
- `idb-design-consultant-first-works`: PROVEN on the bench, shown as **PARTIAL**. Of all 57 hits read, 43 hold: in 13 the signal notice is not a design for works (IT systems, plans, training) and 1 tender is filed under another grant. That leaves 43 of 390 (11.0%, interval 8.3% to 14.5%), under the 10% line, and no fair lift is distinguishable from 1 (1.10 and 1.19).
- `idb-gpn-no-prior-call-first-works-goods`: PROVEN on the bench, shown as **PARTIAL**. 19 of 20 hits read hold, but the rule keeps only projects with no call yet, so the code check (0 of 495) is empty by construction. The same projects on a random day between approval and first call score 29.8% against 31.8% on the notice day (lift 1.07); agencies that already buy show a lift of 1.27.
- `w4df-adb-approval-new-first-call`: PROVEN on the bench, shown as **PARTIAL**. All 20 hits read hold and the 32% (117 of 370) stands. But the rule keeps only projects with no call yet, so the code check (0 of 184) is empty by construction. Against every day of the same projects' life with no call yet the rate is 22% (14,798 of 67,376): lift 1.44, under the 1.5 bar. It reaches 1.94 only if the days before approval are left out.
- `w4df-adb-approval-new-first-goods-w1095`: PROVEN on the bench, shown as **PARTIAL**. 4 of 43 first tenders are not goods calls; 41 of 300 projects have a real goods call (13.7%). The fair lift over the same projects' days with no call yet is 1.28 (1.00 to 1.61), and the 1,095-day window was chosen after the 730-day card was read.
- `w4df-adb-approval-new-first-works`: PROVEN on the bench, shown as **PARTIAL**. 80 of 81 hits are works calls (one is a goods supply). It is a first-sighting rule: the code check (0 of 140) is empty by construction. The fair baseline, days of the same projects with no call yet, is 14.8% (11,783 of 79,365), so the lift is 1.48 with the corrected count: at the 1.5 bar, not over it.
- `w4df-ebrd-gpn-contract-line`: PROVEN on the bench, shown as **PARTIAL**. 19 of 20 hits read are the same contract (1 double count), so the object join is right. But the contract codes come from our own word match, so the check that the code is not in tenders before (2 of 141) is empty by construction and no line-level baseline exists. Clean hit rate 78 of 453 (17%).
- `w4df-ebrd-psd-fresh-works-goods`: PROVEN on the bench, shown as **PARTIAL**. All 20 hits read are right, but the lift is a first-sighting effect: only 18 of 330 signals come from organisations already seen on the portal, and there the lift is 1.18 (13 of 18 after against 61% before). The same projects on a random later day with no call yet do at least as well (36% against 25.5%, 84 of 330). It is an early list (median 367.5 days), not a proven lift.
- `w4df-wbplan-cancelled-then-back`: PROVEN on the bench, shown as **PARTIAL**. 17 of 20 hits read are the cancelled purchase coming back; 3 are a different lot or package. The 233 hits are only 156 distinct tenders. That leaves about 10% of 2,030 lines, at the 10% line, though cancelled lines do come back more often than signed ones (11.5% against 2.3%, 86 of 3,767).
- `w4df-wbplan-cancelled-then-back-works`: PROVEN on the bench, shown as **PARTIAL**. 14 of 20 hits read are the cancelled works coming back; 5 are a different lot or district and 1 shows the old call. The 128 hits are 76 distinct tenders. It is a subset of w4df-wbplan-cancelled-then-back and should be read with it (works lines: 14.8% against 2.9% of signed lines, 56 of 1,904).
- `w4df-wbplan-date-moved-near`: PROVEN on the bench, shown as **PARTIAL**. 17 of 20 hits read hold (1 request for quotations, 2 calls that were already out). 222 of 508 hits come less than 30 days after the plan change and 92 within a week: the plan is often updated when the call goes out. At project level the lift over a random day of the plan's life is 1.43.
- `w4df-wbplan-first-plan-goods`: PROVEN on the bench, shown as **PARTIAL**. A project-level first-sighting rule. 19 of 20 hits read are real, but the first plan adds nothing to knowing the project is live: 22.7% (691 of 3,039) at the first plan against 40.2% on a random later day with no goods call yet. 185 of the 777 hits are requests for quotations.
- `w4df-wbplan-works-rfb`: PROVEN on the bench, shown as **PARTIAL**. 19 of 20 hits read hold and the reference match is exact, but the lead does not: the median is 33 days and 214 of 1,399 hit records are dated within 3 days of their own deadline, so the call opened earlier than the date used. With those counted as zero lead the median is 21 days, under the 30-day line. Use w4df-wbplan-works-rfb-int (median 90 days).
- `wb-appraisal-health-medlab-goods`: PROVEN on the bench, shown as **PARTIAL**. All 28 hits read. In 10 the first matching tender is not medical or laboratory equipment (4 ambulances, 3 medicines or vaccines, 1 office IT, 1 oxygen trucks, 1 incinerators); 5 of those projects have a real one later in the window. Corrected: 23 of 149 (15%), or 20 of 149 (13%, lower end of the interval 9%) without three lots of teaching equipment for medical schools.
- `wb-design-consultant-works`: PROVEN on the bench, shown as **PARTIAL**. Joined at project level: 59% after the call (554 of 943), but the same span before the call already holds a works tender in 35%. Of 20 hits read, 4 are the works the consultant was hired to design and 6 of the 20 calls are not about physical works. When the works tender must name the designed object, 19.6% follow within two years against 9.6% before: a real precursor, but a thin one.
- `wb-gpn-fresh-first-bid`: PROVEN on the bench, shown as **PARTIAL**. All 20 hits read are real tenders of the same project, but the lift is not real: the card's 3.31 counts random days before the project existed. The rule gives 37% (536 of 1,446); a random day of an approved project with no tender yet gives 30% (5,754 of 19,479) and the approval day itself 21% (401 of 1,941), so the fair lift is 1.1 to 1.25.
- `wb-gpn-fresh-first-works`: PROVEN on the bench, shown as **PARTIAL**. All 20 hits read are real works tenders of the same project, but there is no lift over the project life cycle: 24.5% (317 of 1,295) against 24.4% (5,805 of 23,801) for a random day of an approved project with no works tender yet.
- `wb-other-consultant-works-control`: PROVEN on the bench, shown as **PARTIAL**. This is the control, not a signal: any consultant call from a live project (35%, 12,218 of 35,272). It passes on the project life cycle alone, against a random-day baseline that is too low because the works tender file is thin before 2017 (256 of 16,562 rows).
- `wb-site-safeguard-doc-works`: PROVEN on the bench, shown as **DEAD**. The works tender usually comes first: 39% after the document (223 of 572) against 45% in the same span before it. The card passes only on a random-day baseline that is too low, because the works tender file is thin before 2017 (256 of 16,562 rows).
- `wb-supervision-consultant-works`: PROVEN on the bench, shown as **PARTIAL**. Joined at project level: the same span before the call already holds a works tender in 43% of cases, and at object level the supervised works are tendered almost as often before the call (22.9%) as after it (30.5%). Of 34 evidence cases read, 9 were a different works contract of the same project. It confirms timing and gives little lead (median 86 days).

Cards on the same World Bank plan lines made by another lane, not judged here: `wb-procurement-plan-lines-medical` (PARTIAL, 6% (21 of 360)), `wb-procurement-plan-lines-all-sectors-open-market-pending` (PROVEN, 19% (996 of 5,236), median 92 days).

A verdict of PARTIAL names the check that failed; it is quoted under each signal. Hit rates for the World Bank are lower bounds: a tender advertised only on a national portal is not on the bank site.

## Hand read of the PROVEN cards (check asked by the wave lead at 22:15 UTC)

A PROVEN card must survive someone opening its cases. For every PROVEN card of this lane we read hits by hand and checked two traps: (a) a tender file with a few early rows, which lowers the random-day baseline, and (b) "first sighting" rules, where random days before the first sighting are empty by construction. Where a card does not hold we did not touch the card: we wrote a caveat file in `hackathon/wave4/caveats/`, took the wrong cases out of the evidence bundles, and say so here. The other banks' hand reads are in their own sections below.

**One standard for all banks.**

- A rule that starts the project's public life (pipeline entry, board approval) and uses no filter holds when its hits hold. Its code check is real. It is a base rate with a long lead: a chance and a waiting time for a tender under that project number. We claim no lift for it, and print none.
- A rule that comes later in the project's life, or keeps only projects "with no call yet", must beat the same projects on their other days with no call yet by 1.5. Its code check is empty by construction. If it does not beat that, we show it as PARTIAL.
- A rule joined by organisation must beat the project life cycle (the control and the span before the signal), not random days.
- A hit must be the promised kind of purchase when read. Where the count left after the read brings the lower end of the interval under 10%, we show PARTIAL.

**Result for the lane.** 40 cards of this lane are PROVEN on the bench. After the hand read 20 hold and 20 are shown lower (19 PARTIAL, 1 DEAD). Hits read by hand: 298 at the World Bank, 200 on procurement plan lines (and all 341 hit bundles checked for the same faults), 60 at EBRD, 228 at ADB and AfDB (144 in full, 84 by title), 157 at IDB (120 in full, 37 by title).

The 20 that hold, with the card numbers: `wb-pipeline-health-medlab-goods` 24% (42 of 174), median 787.5 days [33 of 174 after the read]; `wb-pipeline-entry-works` 16% (405 of 2,471), median 762 days; `wb-appraisal-doc-works` 22% (402 of 1,861), median 447.5 days; `wb-appraisal-doc-any-bid` 50% (933 of 1,861), median 403 days; `wb-appraisal-doc-goods` 39% (717 of 1,861), median 418 days; `wb-pipeline-entry-any-bid` 39% (957 of 2,471), median 690 days; `idb-approval-first-goods` 20% (219 of 1,091), median 599 days [about 197 of 1,091 after the read]; `idb-approval-first-works` 33% (195 of 596), median 522 days [188 of 596 after the read]; `idb-pipeline-entry-first-works-goods` 30% (148 of 499), median 660 days [146 of 499 after the read]; `w4df-adb-pam-goods-project-call` 32% (13 of 40), median 425 days [12 of 40 after the read; thin]; `w4df-adb-pam-works-project-call` 32% (11 of 34), median 249 days [thin]; `w4df-adb-pipeline-infra-new-first-call-d140` 24% (73 of 307), median 535 days [fair lift 1.52]; `w4df-adb-pipeline-infra-new-first-call` 27% (93 of 345), median 392 days [fair lift 1.61]; `w4df-afdb-approval-site-first-call` 17% (141 of 839), median 390 days [fair lift 1.50]; `w4df-ebrd-gpn-works-goods` 56% (210 of 372), median 50.5 days [207 of 372 after the read; fair lift 1.8 to 2.0]; `w4df-wbplan-goods-rfb-int` 50% (555 of 1,106), median 69 days; `w4df-wbplan-goods-rfb` 40% (2,321 of 5,794), median 54 days; `w4df-wbplan-medlab-goods-rfb` 31% (201 of 647), median 47 days; `w4df-wbplan-under-review` 58% (344 of 590), median 34 days [17 of 20 hits read hold]; `w4df-wbplan-works-rfb-int` 47% (224 of 476), median 90 days [18 of 20 hits read hold].

**World Bank cards: 298 hits read.** 20 random hits (fixed seed) for each of eight cards, all 28 and all 42 hits of the two health cards, and all 68 hit bundles of the two consultant rules.

| Card | Hits read | Same project and the promised kind of tender | Outcome |
|---|---|---|---|
| `wb-pipeline-entry-works`, `wb-pipeline-entry-any-bid` | 20 + 20 | 20 of 20 each | **Holds.** The number was in a tender before the signal for 4 of 900 and 14 of 1,556 numbers. |
| `wb-appraisal-doc-works`, `-goods`, `-any-bid` | 20 + 20 + 20 | 20 of 20 each | **Holds.** Number seen before: 45 of 955. |
| `wb-gpn-fresh-first-bid` | 20 | 20 of 20 | **Shown as PARTIAL.** Trap (b): 37% (536 of 1,446) against 30% (5,754 of 19,479) for a random day of an approved project with no tender yet, and 21% (401 of 1,941) on the approval day. Fair lift 1.1 to 1.25, not the card's 3.31. |
| `wb-gpn-fresh-first-works` | 20 | 20 of 20 | **Shown as PARTIAL.** Trap (b): 24.5% (317 of 1,295) against 24.4% (5,805 of 23,801) for a random day of an approved project with no works tender yet. No lift. |
| `wb-design-consultant-works` | 20 random + 34 bundles | 4 of 20 are the works the consultant designs; 6 of the 20 calls are not about physical works | **Shown as PARTIAL.** Project-level join. The span before the call already has a works tender in 35%. With the designed object named in the tender: 19.6% after, 9.6% before. |
| `wb-supervision-consultant-works` | 34 bundles | 25 of 34 are the supervised works | **Shown as PARTIAL.** 43% already in the span before; at object level 30.5% after against 22.9% before. Median lead 86 days. |
| `wb-site-safeguard-doc-works` | none needed | | **Shown as DEAD.** 39% after (223 of 572) against 45% in the span before. Traps (a) and (b) made the pass. |
| `wb-other-consultant-works-control` | none needed | | **Shown as PARTIAL.** It is the control: the project life cycle, not a signal. |
| `wb-appraisal-health-medlab-goods` | all 28 | 18 of 28 first tenders are medical or laboratory equipment; 5 more projects have one later in the window | **Shown as PARTIAL.** Corrected 23 of 149 (15%); 20 of 149 (13%) without three lots of teaching equipment for medical schools, and then the lower end of the interval is 9%. |
| `wb-pipeline-health-medlab-goods` | all 42 | 25 of 42 first tenders are medical or laboratory equipment; 8 more projects have one later in the window | **Holds, with a lower count.** Corrected 33 of 174 (19%, interval from 14%); 30 of 174 (17%) without three lots of waste-treatment equipment. The card says 24% (42 of 174). |

**What the hand read found.**

- **The project-number cards hold as stated: a chance and a waiting time.** Every hit read is an invitation for bids of the same project, published after the signal. They pass on the exact-number check. The "lift over random days" printed for them is for reference only and is too high, for both reasons (a) and (b): read the hit rate as the plain chance that the bank site shows a tender.
- **What the tenders are.** About 11 of 20 "any tender" and "goods" hits are vehicles, office IT or furniture for the project unit. 3 to 4 of 20 works hits are small (office refurbishment, prefabricated offices, plantations). A supplier of a specific product should use the plan-line rules, which name the object.
- **Trap (a) is real in our tender files.** The works file has 16,562 invitations, but only 256 before 2017 (the first in 2011). The goods file: 607 of 18,280 before 2017. So random days are too rarely "hit", and every lift over random days in this lane's World Bank cards is inflated. It decides the verdict only on the organisation-joined cards (design, supervision, safeguard, control), and those are the ones we show lower.
- **The medical word list is too wide.** It also catches ambulances, medicines, vaccines and IT "for laboratories": 10 of 28 and 17 of 42 first hits read. The same applies to the count of 1,731 "medical or laboratory" invitations: read it as an upper bound. In the bundles of the already PARTIAL card `wb-appraisal-doc-medlab-goods`, 16 of 34 hit cases were not medical or laboratory equipment.
- **Bundles cleaned.** Removed as a different purchase or the wrong kind of goods: 14 of 34 design cases, 9 of 34 supervision cases, 5 + 10 + 15 cases of the three medical rules. In 11 more medical cases the tender was replaced by the first real medical or laboratory tender of the same project inside the window, and 4 cases were added to the pipeline health rule (28 hit cases now, of 33 real hits; the other notices carry a date we do not trust). The pairs file follows the bundles.

## World Bank: the countdown on one project ID

Source for all of these: World Bank Documents and Reports API (`https://search.worldbank.org/api/v3/wds`), projects API (`/api/v2/projects`, 22,497 projects) and procurement notices API (`/api/v2/procnotices`: 46,634 invitations for bids, 3,490 general procurement notices, 61,742 requests for expressions of interest, 192,347 works, goods and non-consulting award notices). No key. World Bank open data, CC BY 4.0. Signal date = the document's disclosure date or the notice date as the API gives it. Tender = an invitation for bids on the bank site that quotes the same project ID. The tender list is complete for the bank site (46,431 published or revised invitations, 2005 to 27 Nov 2026).

The same project ID, read at five moments. The later the moment, the higher the chance and the shorter the wait:

| Moment the ID is seen | Predicted | Followed (bench card, lower bound) | Median wait |
|---|---|---|---|
| Pipeline entry | first works tender within 1095 days | 405 of 2471 (16%) | 762 d |
| Pipeline entry | first tender of any kind within 1095 days | 957 of 2471 (39%) | 690 d |
| Appraisal document at board approval | first works tender within 730 days | 402 of 1861 (22%) | 447.5 d |
| Appraisal document at board approval | first goods tender within 730 days | 717 of 1861 (39%) | 418 d |
| General procurement notice | first tender of any kind within 365 days | 686 of 1686 (41%) | 154.5 d |
| General procurement notice | first works tender within 730 days | 408 of 1503 (27%) | 322.5 d |
| Call for a design or feasibility consultant | a works tender of the project within 730 days | 554 of 943 (59%) (shown as PARTIAL) | 170.5 d |
| Call for a works supervision consultant | a works tender of the project within 365 days | 1847 of 2875 (64%) (shown as PARTIAL) | 86 d |

### Pipeline entry, then the first works tender (`wb-pipeline-entry-works`)

**Verdict: PROVEN.** passes every fixed threshold

**Rule.** If the first project information document of a World Bank investment project is disclosed, expect an invitation for bids for civil works quoting the project ID within 1,095 days.

**What it is.** The first project information document (PID) is the day a planned project becomes public, a median 197 days before board approval (2,283 projects). It carries the project ID that every later notice quotes.

**Signals issued.** every investment project (Investment Project Financing, additional financings left out) whose FIRST project information document was disclosed from 2016 on, including projects later dropped (status_now); 2778 events (2778 in the file).

**Numbers (bench).** Scored 2471 of 2778 signals. Followed by the tender inside the window: 405 of 2471 (16%, 95% interval 15% to 18%). Median lead 762 days (middle half 507 to 958).
Baseline: a hit needs the exact project number in the tender. So the check is that the number was not already in a tender on or before the signal date: 4 of 900 numbers were. For reference only, the same organisations publish a tender of this kind in 72% of cases after the signal and in 43% on random days (lift 1.7); in 43% in the same span just before the signal.
Out of time (cut 2021-03-01): before 15% (252 of 1730), after 21% (153 of 741).

| Knob: how long we wait for the first works tender | Days | Predictions | Came true | Lift over random days | Median lead |
|---|---|---|---|---|---|
| cautious | 730 | 2679 | 8% (216) | 1.41 | 488.5 d |
| balanced | 1095 | 2471 | 16% (405) | 1.7 | 762 d |
| wide | 1460 | 2243 | 24% (548) | 2.14 | 972.5 d |

**By sector, country and year (own count with the same rule; the tender must be of the kind the rule names).**



Signals in the file: 2778. Knob (window): cautious 730 d: 216 of 2679 (8%), median lead 488 d; balanced 1095 d: 405 of 2471 (16%), median lead 762 d; wide 1460 d: 548 of 2243 (24%), median lead 972 d

| Project sector (World Bank major sector) | Followed by the tender within 1095 days |
|---|---|
| other (sector not stated) / not stated | 40 of 543 (7%), median lead 723 d |
| other (public administration) / Public Administration | 33 of 253 (13%), median lead 700 d |
| other (agriculture) / Agriculture, Fishing and Forestry | 46 of 250 (18%), median lead 825 d |
| energy / Energy and Extractives | 52 of 218 (24%), median lead 733 d |
| other (education) / Education | 19 of 187 (10%), median lead 794 d |
| other (social protection) / Social Protection | 23 of 184 (12%), median lead 706 d |
| medical / Health | 25 of 174 (14%), median lead 771 d |
| IT / Information and Communications Technologies | 15 of 155 (10%), median lead 871 d |
| transport / Transportation | 66 of 152 (43%), median lead 658 d |
| other (industry, trade) / Industry, Trade and Services | 28 of 134 (21%), median lead 835 d |
| construction (water) / Water, Sanitation and Waste Management | 54 of 128 (42%), median lead 801 d |
| other (finance) / Financial Sector | 4 of 93 (4%), median lead 614 d |

| Country (10 with most signals) | Followed within 1095 days |
|---|---|
| India | 32 of 80 (40%), median lead 375 d |
| Brazil | 3 of 45 (7%), median lead 813 d |
| Bangladesh | 9 of 54 (17%), median lead 970 d |
| Pakistan | 9 of 56 (16%), median lead 690 d |
| Eastern and Southern Africa | 12 of 51 (24%), median lead 562 d |
| Western and Central Africa | 13 of 50 (26%), median lead 824 d |
| Turkiye | 8 of 47 (17%), median lead 846 d |
| Indonesia | 0 of 52 (0%), median lead n/a d |
| China | 10 of 43 (23%), median lead 1004 d |
| Afghanistan | 9 of 46 (20%), median lead 684 d |

By signal year: 2016: 41 of 256 (16%); 2017: 39 of 422 (9%); 2018: 69 of 344 (20%); 2019: 54 of 320 (17%); 2020: 43 of 341 (13%); 2021: 64 of 322 (20%); 2022: 49 of 262 (19%); 2023: 46 of 204 (23%)


**Worked cases** (bundles in `/bulk3/runs/prompthack-viran/evidence/wb-pipeline-entry-works/`).

- W4DFN0001. **Saw** 2016-08-05: World Bank project P158522 (India): First project information document: Concept Project Information Document-Integrated Safeguards Document - Tamil Nadu Irrigated Agriculture Modernization Project - P158522 ([signal](https://documents.worldbank.org/curated/en/536291470383761198)). **Predicted** a tender quoting the project ID inside the window. **Happened** 2018-10-01, 787 days later: Construction of Pureline Brood stock at Mettur ([OP00058940](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00058940)).
- W4DFN0017. **Saw** 2022-10-23: World Bank project P178985 (Bangladesh): First project information document: Concept Project Information Document (PID) - Bangladesh Resilient Urban and Territorial Development Project - P178985 ([signal](https://documents.worldbank.org/curated/en/099440010232211284)). **Predicted** a tender quoting the project ID inside the window. **Happened** 2025-06-19, 970 days later: 1. Improvement of RCC Drain with footpath starting from New Tawon railghunti to City college more to Moharaja more to Gabura bazar at Shaikhpura UP - 2. Improve ([OP00364665](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00364665)).
- W4DFN0035, a miss. **Saw** 2017-04-11: World Bank project P159735 (Ghana): First project information document: Project Information Document (Concept Stage) - Improved Feeding Practices for first 1,000 Days - P159735 ([signal](https://documents.worldbank.org/curated/en/780951491922109639)). **Predicted** the same. **Happened**: no such invitation on the bank site inside the window.

**What a supplier does with it.** Put the project ID on a watch list the day the PID appears. Transport, water and energy projects are the ones that reach a works tender on the bank site; health, education, IT and finance projects mostly do not (see the sector table). Use the two years to find the implementing agency and its design consultant.

### Pipeline entry, then the first tender of any kind (`wb-pipeline-entry-any-bid`)

**Verdict: PROVEN.** passes every fixed threshold

**Rule.** If the first project information document of a World Bank investment project is disclosed, expect an invitation for bids (works, goods or non-consulting services) quoting the project ID within 1,095 days.

**Signals issued.** every investment project (Investment Project Financing, additional financings left out) whose FIRST project information document was disclosed from 2016 on, including projects later dropped (status_now); 2778 events (2778 in the file).

**Numbers (bench).** Scored 2471 of 2778 signals. Followed by the tender inside the window: 957 of 2471 (39%, 95% interval 37% to 41%). Median lead 690 days (middle half 464 to 882).
Baseline: a hit needs the exact project number in the tender. So the check is that the number was not already in a tender on or before the signal date: 14 of 1556 numbers were. For reference only, the same organisations publish a tender of this kind in 70% of cases after the signal and in 21% on random days (lift 3.32); in 16% in the same span just before the signal.
Out of time (cut 2021-03-01): before 36% (624 of 1730), after 45% (333 of 741).

| Knob: how long we wait for the first tender | Days | Predictions | Came true | Lift over random days | Median lead |
|---|---|---|---|---|---|
| cautious | 730 | 2679 | 22% (595) | 1.99 | 491 d |
| balanced | 1095 | 2471 | 39% (957) | 3.32 | 690 d |
| wide | 1460 | 2243 | 48% (1085) | 4.6 | 789 d |

**By sector, country and year (own count with the same rule; the tender must be of the kind the rule names).**



Signals in the file: 2778. Knob (window): cautious 730 d: 595 of 2679 (22%), median lead 491 d; balanced 1095 d: 957 of 2471 (39%), median lead 690 d; wide 1460 d: 1085 of 2243 (48%), median lead 789 d

| Project sector (World Bank major sector) | Followed by the tender within 1095 days |
|---|---|
| other (sector not stated) / not stated | 89 of 543 (16%), median lead 717 d |
| other (public administration) / Public Administration | 97 of 253 (38%), median lead 671 d |
| other (agriculture) / Agriculture, Fishing and Forestry | 114 of 250 (46%), median lead 694 d |
| energy / Energy and Extractives | 85 of 218 (39%), median lead 662 d |
| other (education) / Education | 88 of 187 (47%), median lead 766 d |
| other (social protection) / Social Protection | 89 of 184 (48%), median lead 705 d |
| medical / Health | 82 of 174 (47%), median lead 721 d |
| IT / Information and Communications Technologies | 70 of 155 (45%), median lead 727 d |
| transport / Transportation | 86 of 152 (57%), median lead 615 d |
| other (industry, trade) / Industry, Trade and Services | 60 of 134 (45%), median lead 670 d |
| construction (water) / Water, Sanitation and Waste Management | 72 of 128 (56%), median lead 696 d |
| other (finance) / Financial Sector | 25 of 93 (27%), median lead 611 d |

| Country (10 with most signals) | Followed within 1095 days |
|---|---|
| India | 44 of 80 (55%), median lead 381 d |
| Brazil | 10 of 45 (22%), median lead 874 d |
| Bangladesh | 24 of 54 (44%), median lead 676 d |
| Pakistan | 30 of 56 (54%), median lead 835 d |
| Eastern and Southern Africa | 23 of 51 (45%), median lead 583 d |
| Western and Central Africa | 33 of 50 (66%), median lead 658 d |
| Turkiye | 15 of 47 (32%), median lead 592 d |
| Indonesia | 7 of 52 (13%), median lead 735 d |
| China | 12 of 43 (28%), median lead 984 d |
| Afghanistan | 19 of 46 (41%), median lead 504 d |

By signal year: 2016: 90 of 256 (35%); 2017: 102 of 422 (24%); 2018: 151 of 344 (44%); 2019: 142 of 320 (44%); 2020: 125 of 341 (37%); 2021: 136 of 322 (42%); 2022: 121 of 262 (46%); 2023: 90 of 204 (44%)


**Worked cases** (bundles in `/bulk3/runs/prompthack-viran/evidence/wb-pipeline-entry-any-bid/`).

- W4DFY0021. **Saw** 2017-05-01: World Bank project P162902 (Solomon Islands): First project information document: Concept Integrated Safeguards Data Sheet-Integrated Safeguards Document - Electricity Access and Renewable Energy Expansion Project (P ([signal](https://documents.worldbank.org/curated/en/332821493639183346)). **Predicted** a tender quoting the project ID inside the window. **Happened** 2019-03-15, 683 days later: Supply and installation for a solar plant (SP roof) ([OP00069161](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00069161)).
- W4DFY0001. **Saw** 2022-08-03: World Bank project P178831 (Tajikistan): First project information document: Concept Project Information Document (PID) - Millati Solim: Tajikistan Healthy Nation Project - P178831 ([signal](https://documents.worldbank.org/curated/en/099600008032222546)). **Predicted** a tender quoting the project ID inside the window. **Happened** 2024-10-18, 807 days later: Equipment of the MOHSPP Building Lot 1: Server equipment and protection system, Lot 2: computers, office equipment and video conference system, Lot 3: Furniture ([OP00316572](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00316572)).
- W4DFY0035, a miss. **Saw** 2020-02-11: World Bank project P171658 (Mali): First project information document: Concept Project Information Document (PID) - Bamako Engine of Inclusive Resilient Growth - P171658 ([signal](https://documents.worldbank.org/curated/en/859571581445722278)). **Predicted** the same. **Happened**: no such invitation on the bank site inside the window.

### Appraisal document at board approval, then the first works tender (`wb-appraisal-doc-works`)

**Verdict: PROVEN.** passes every fixed threshold

**Rule.** If the project appraisal document of a World Bank investment project is disclosed, expect an invitation for bids for civil works quoting the project ID within 730 days.

**What it is.** The project appraisal document (PAD) is disclosed when the board approves the project. It describes each component, often building by building, and has a procurement section.

**Signals issued.** every investment project (additional financings left out) whose first project appraisal document was disclosed from 2016 on (the appraisal document goes public at board approval); 2074 events (2074 in the file).

**Numbers (bench).** Scored 1861 of 2074 signals. Followed by the tender inside the window: 402 of 1861 (22%, 95% interval 20% to 24%). Median lead 447.5 days (middle half 286.2 to 574.5).
Baseline: a hit needs the exact project number in the tender. So the check is that the number was not already in a tender on or before the signal date: 45 of 955 numbers were. For reference only, the same organisations publish a tender of this kind in 62% of cases after the signal and in 34% on random days (lift 1.81); in 35% in the same span just before the signal.
Out of time (cut 2022-03-31): before 20% (266 of 1306), after 24% (136 of 555).

| Knob: how long we wait for the first works tender | Days | Predictions | Came true | Lift over random days | Median lead |
|---|---|---|---|---|---|
| cautious | 365 | 2036 | 8% (169) | 1.41 | 248 d |
| balanced | 730 | 1861 | 22% (402) | 1.81 | 447.5 d |
| wide | 1095 | 1674 | 34% (572) | 2.38 | 627 d |

**By sector, country and year (own count with the same rule; the tender must be of the kind the rule names).**



Signals in the file: 2074. Knob (window): cautious 365 d: 169 of 2036 (8%), median lead 248 d; balanced 730 d: 402 of 1861 (22%), median lead 448 d; wide 1095 d: 571 of 1674 (34%), median lead 627 d

| Project sector (World Bank major sector) | Followed by the tender within 730 days |
|---|---|
| other (sector not stated) / not stated | 42 of 186 (23%), median lead 388 d |
| other (agriculture) / Agriculture, Fishing and Forestry | 49 of 224 (22%), median lead 454 d |
| other (education) / Education | 17 of 172 (10%), median lead 496 d |
| other (public administration) / Public Administration | 36 of 167 (22%), median lead 494 d |
| energy / Energy and Extractives | 51 of 167 (31%), median lead 445 d |
| other (social protection) / Social Protection | 21 of 157 (13%), median lead 523 d |
| transport / Transportation | 58 of 155 (37%), median lead 398 d |
| medical / Health | 16 of 149 (11%), median lead 526 d |
| construction (water) / Water, Sanitation and Waste Management | 66 of 139 (47%), median lead 479 d |
| other (industry, trade) / Industry, Trade and Services | 29 of 133 (22%), median lead 449 d |
| IT / Information and Communications Technologies | 12 of 129 (9%), median lead 534 d |
| other (finance) / Financial Sector | 5 of 83 (6%), median lead 538 d |

| Country (10 with most signals) | Followed within 730 days |
|---|---|
| India | 31 of 72 (43%), median lead 333 d |
| Brazil | 5 of 36 (14%), median lead 610 d |
| Bangladesh | 13 of 49 (27%), median lead 663 d |
| Pakistan | 10 of 43 (23%), median lead 483 d |
| China | 13 of 44 (30%), median lead 495 d |
| Turkiye | 7 of 36 (19%), median lead 447 d |
| Western and Central Africa | 14 of 39 (36%), median lead 506 d |
| Eastern and Southern Africa | 12 of 37 (32%), median lead 360 d |
| Mozambique | 13 of 35 (37%), median lead 528 d |
| Indonesia | 0 of 31 (0%), median lead n/a d |

By signal year: 2016: 20 of 165 (12%); 2017: 42 of 203 (21%); 2018: 42 of 203 (21%); 2019: 54 of 206 (26%); 2020: 46 of 266 (17%); 2021: 48 of 207 (23%); 2022: 62 of 253 (25%); 2023: 51 of 197 (26%); 2024: 37 of 161 (23%)


**Worked cases** (bundles in `/bulk3/runs/prompthack-viran/evidence/wb-appraisal-doc-works/`).

- W4DFB0028. **Saw** 2018-06-09: World Bank project P164295 (Central African Republic): Project appraisal document: Central African Republic - Emergency Basic Education Support Project ([signal](https://documents.worldbank.org/curated/en/719581528515202632)). **Predicted** a tender quoting the project ID inside the window. **Happened** 2019-09-16, 464 days later: Extension et Rehabilitation du Fondamental 1(salle d classe,latrine, puits avec pompe, aire de jeux/installation sportive,et article de classe- GROUPE BANGUI ([OP00077503](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00077503)).
- W4DFB0014. **Saw** 2019-06-08: World Bank project P158215 (China): Project appraisal document: China - Gansu Revitalization and Innovation Project ([signal](https://documents.worldbank.org/curated/en/708201559959281495)). **Predicted** a tender quoting the project ID inside the window. **Happened** 2020-12-09, 550 days later: Housing construction and infrastructure construction of Jiuquan Silk Road Cultural Heritage Research Center Sub-Project ([OP00108414](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00108414)).
- W4DFB0035, a miss. **Saw** 2016-12-27: World Bank project P152528 (Eswatini): Project appraisal document: Swaziland - Improving Public Sector Performance Project ([signal](https://documents.worldbank.org/curated/en/806771482850897035)). **Predicted** the same. **Happened**: no such invitation on the bank site inside the window.

**What a supplier does with it.** Read the PAD components for the named buildings and plants, then wait for the notice with the project ID. The works tender comes a median 15 months later; the goods tender a median 14 months later.

### Appraisal document at board approval, then the first goods tender (`wb-appraisal-doc-goods`)

**Verdict: PROVEN.** passes every fixed threshold

**Rule.** If the project appraisal document of a World Bank investment project is disclosed, expect an invitation for bids for goods quoting the project ID within 730 days.

**Signals issued.** every investment project (additional financings left out) whose first project appraisal document was disclosed from 2016 on (the appraisal document goes public at board approval); 2074 events (2074 in the file).

**Numbers (bench).** Scored 1861 of 2074 signals. Followed by the tender inside the window: 717 of 1861 (39%, 95% interval 36% to 41%). Median lead 418 days (middle half 284 to 555).
Baseline: a hit needs the exact project number in the tender. So the check is that the number was not already in a tender on or before the signal date: 47 of 1293 numbers were. For reference only, the same organisations publish a tender of this kind in 65% of cases after the signal and in 26% on random days (lift 2.5); in 20% in the same span just before the signal.
Out of time (cut 2022-03-31): before 36% (467 of 1306), after 45% (250 of 555).

| Knob: how long we wait for the first goods tender | Days | Predictions | Came true | Lift over random days | Median lead |
|---|---|---|---|---|---|
| cautious | 365 | 2036 | 15% (312) | 1.5 | 234.5 d |
| balanced | 730 | 1861 | 39% (717) | 2.5 | 418 d |
| wide | 1095 | 1674 | 52% (869) | 3.31 | 526 d |

**By sector, country and year (own count with the same rule; the tender must be of the kind the rule names).**



Signals in the file: 2074. Knob (window): cautious 365 d: 312 of 2036 (15%), median lead 234 d; balanced 730 d: 717 of 1861 (39%), median lead 418 d; wide 1095 d: 868 of 1674 (52%), median lead 526 d

| Project sector (World Bank major sector) | Followed by the tender within 730 days |
|---|---|
| other (sector not stated) / not stated | 81 of 186 (44%), median lead 378 d |
| other (agriculture) / Agriculture, Fishing and Forestry | 98 of 224 (44%), median lead 404 d |
| other (education) / Education | 71 of 172 (41%), median lead 416 d |
| other (public administration) / Public Administration | 71 of 167 (43%), median lead 445 d |
| energy / Energy and Extractives | 58 of 167 (35%), median lead 432 d |
| other (social protection) / Social Protection | 66 of 157 (42%), median lead 434 d |
| transport / Transportation | 54 of 155 (35%), median lead 410 d |
| medical / Health | 51 of 149 (34%), median lead 455 d |
| construction (water) / Water, Sanitation and Waste Management | 48 of 139 (35%), median lead 449 d |
| other (industry, trade) / Industry, Trade and Services | 40 of 133 (30%), median lead 438 d |
| IT / Information and Communications Technologies | 61 of 129 (47%), median lead 431 d |
| other (finance) / Financial Sector | 18 of 83 (22%), median lead 424 d |

| Country (10 with most signals) | Followed within 730 days |
|---|---|
| India | 24 of 72 (33%), median lead 354 d |
| Brazil | 4 of 36 (11%), median lead 612 d |
| Bangladesh | 21 of 49 (43%), median lead 454 d |
| Pakistan | 25 of 43 (58%), median lead 412 d |
| China | 7 of 44 (16%), median lead 520 d |
| Turkiye | 9 of 36 (25%), median lead 375 d |
| Western and Central Africa | 31 of 39 (79%), median lead 372 d |
| Eastern and Southern Africa | 21 of 37 (57%), median lead 330 d |
| Mozambique | 28 of 35 (80%), median lead 375 d |
| Indonesia | 7 of 31 (23%), median lead 408 d |

By signal year: 2016: 30 of 165 (18%); 2017: 53 of 203 (26%); 2018: 74 of 203 (36%); 2019: 90 of 206 (44%); 2020: 102 of 266 (38%); 2021: 95 of 207 (46%); 2022: 115 of 253 (45%); 2023: 88 of 197 (45%); 2024: 70 of 161 (43%)


**Worked cases** (bundles in `/bulk3/runs/prompthack-viran/evidence/wb-appraisal-doc-goods/`).

- W4DFO0014. **Saw** 2020-09-13: World Bank project P171339 (Uganda): Project appraisal document: Uganda - Roads and Bridges in the Refugee Hosting Districts/Koboko-Yumbe-Moyo Road Corridor Project ([signal](https://documents.worldbank.org/curated/en/834931600048847296)). **Predicted** a tender quoting the project ID inside the window. **Happened** 2021-10-07, 389 days later: Supply, delivery, training and commissioning of in situ pollution monitoring equipment ([OP00149639](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00149639)).
- W4DFO0008. **Saw** 2023-03-28: World Bank project P178684 (Congo, Democratic Republic of): Project appraisal document: Congo, Democratic Republic of - Girls Learning and Empowerment Project ([signal](https://documents.worldbank.org/curated/en/099000503102331114)). **Predicted** a tender quoting the project ID inside the window. **Happened** 2024-11-27, 610 days later: Acquisition des Nouveaux Manuels de l'élève et Guides de l'enseignant du Domaine d'Apprentissage des Sciences pour les écoles publiques ciblées du PAAF (7e et 8 ([OP00325362](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00325362)).
- W4DFO0035, a miss. **Saw** 2016-09-06: World Bank project P150991 (West Bank and Gaza): Project appraisal document: West Bank and Gaza - Integrated Cities and Urban Development Project ([signal](https://documents.worldbank.org/curated/en/362471473187991734)). **Predicted** the same. **Happened**: no such invitation on the bank site inside the window.

### Appraisal document at board approval, then the first tender of any kind (`wb-appraisal-doc-any-bid`)

**Verdict: PROVEN.** passes every fixed threshold

**Rule.** If the project appraisal document of a World Bank investment project is disclosed, expect an invitation for bids for works, goods or non-consulting services quoting the project ID within 730 days.

**Signals issued.** every investment project (additional financings left out) whose first project appraisal document was disclosed from 2016 on (the appraisal document goes public at board approval); 2074 events (2074 in the file).

**Numbers (bench).** Scored 1861 of 2074 signals. Followed by the tender inside the window: 933 of 1861 (50%, 95% interval 48% to 52%). Median lead 403 days (middle half 252 to 540).
Baseline: a hit needs the exact project number in the tender. So the check is that the number was not already in a tender on or before the signal date: 101 of 1552 numbers were. For reference only, the same organisations publish a tender of this kind in 65% of cases after the signal and in 16% on random days (lift 4.09); in 11% in the same span just before the signal.
Out of time (cut 2022-03-31): before 47% (616 of 1306), after 57% (317 of 555).

| Knob: how long we wait for the first tender | Days | Predictions | Came true | Lift over random days | Median lead |
|---|---|---|---|---|---|
| cautious | 365 | 2036 | 22% (452) | 1.99 | 225.5 d |
| balanced | 730 | 1861 | 50% (933) | 4.09 | 403 d |
| wide | 1095 | 1674 | 65% (1088) | 6.08 | 487.5 d |

**By sector, country and year (own count with the same rule; the tender must be of the kind the rule names).**



Signals in the file: 2074. Knob (window): cautious 365 d: 452 of 2036 (22%), median lead 226 d; balanced 730 d: 933 of 1861 (50%), median lead 403 d; wide 1095 d: 1088 of 1674 (65%), median lead 488 d

| Project sector (World Bank major sector) | Followed by the tender within 730 days |
|---|---|
| other (sector not stated) / not stated | 108 of 186 (58%), median lead 322 d |
| other (agriculture) / Agriculture, Fishing and Forestry | 118 of 224 (53%), median lead 404 d |
| other (education) / Education | 81 of 172 (47%), median lead 421 d |
| other (public administration) / Public Administration | 90 of 167 (54%), median lead 428 d |
| energy / Energy and Extractives | 83 of 167 (50%), median lead 410 d |
| other (social protection) / Social Protection | 73 of 157 (46%), median lead 397 d |
| transport / Transportation | 83 of 155 (54%), median lead 359 d |
| medical / Health | 58 of 149 (39%), median lead 446 d |
| construction (water) / Water, Sanitation and Waste Management | 87 of 139 (63%), median lead 396 d |
| other (industry, trade) / Industry, Trade and Services | 61 of 133 (46%), median lead 340 d |
| IT / Information and Communications Technologies | 67 of 129 (52%), median lead 427 d |
| other (finance) / Financial Sector | 24 of 83 (29%), median lead 413 d |

| Country (10 with most signals) | Followed within 730 days |
|---|---|
| India | 48 of 72 (67%), median lead 292 d |
| Brazil | 9 of 36 (25%), median lead 610 d |
| Bangladesh | 29 of 49 (59%), median lead 461 d |
| Pakistan | 29 of 43 (67%), median lead 432 d |
| China | 16 of 44 (36%), median lead 508 d |
| Turkiye | 12 of 36 (33%), median lead 377 d |
| Western and Central Africa | 34 of 39 (87%), median lead 376 d |
| Eastern and Southern Africa | 24 of 37 (65%), median lead 311 d |
| Mozambique | 30 of 35 (86%), median lead 401 d |
| Indonesia | 10 of 31 (32%), median lead 474 d |

By signal year: 2016: 46 of 165 (28%); 2017: 86 of 203 (42%); 2018: 99 of 203 (49%); 2019: 119 of 206 (58%); 2020: 123 of 266 (46%); 2021: 111 of 207 (54%); 2022: 145 of 253 (57%); 2023: 111 of 197 (56%); 2024: 93 of 161 (58%)


**Worked cases** (bundles in `/bulk3/runs/prompthack-viran/evidence/wb-appraisal-doc-any-bid/`).

- W4DFZ0015. **Saw** 2019-09-02: World Bank project P167588 (Grenada): Project appraisal document: Grenada - Digital Government for Resilience Project ([signal](https://documents.worldbank.org/curated/en/370621567389621226)). **Predicted** a tender quoting the project ID inside the window. **Happened** 2020-10-06, 400 days later: Procurement of Computer Equipment and Accessories for Digitization of records ([OP00098536](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00098536)).
- W4DFZ0025. **Saw** 2019-04-02: World Bank project P157141 (India): Project appraisal document: India - Second Rajasthan State Highways Development Program Project ([signal](https://documents.worldbank.org/curated/en/955001554170616135)). **Predicted** a tender quoting the project ID inside the window. **Happened** 2020-10-22, 569 days later: Development & Upgradation of Khood- Dataramgarh- Renwal Highway (SH-08A), Manglana- Makrana- Borawad Highway (SH-2B) including Makrana - Bidiyad- Parbatsar High ([OP00101120](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00101120)).
- W4DFZ0035, a miss. **Saw** 2022-06-03: World Bank project P176543 (Nepal): Project appraisal document: Nepal - Digital Nepal Acceleration (DNA) Project ([signal](https://documents.worldbank.org/curated/en/995101654266502751)). **Predicted** the same. **Happened**: no such invitation on the bank site inside the window.

### General procurement notice, then the first tender (`wb-gpn-first-bid`)

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (274 of 1347 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 3.44 (95% interval 3.03 to 3.91) over a baseline of 16%; need 1.5 with the lower end above 1.2)

**Lane lead caveat.** It fails one check only: one project in five had already published a tender before its general procurement notice (the notice came late). The variant below drops those projects with a condition that is visible on the day.

**Rule.** If a World Bank project publishes its general procurement notice, expect an invitation for bids (works, goods or non-consulting services) quoting the project ID within 365 days.

**What it is.** Each project must publish one general procurement notice listing what it will buy. It is the last project-wide notice before the individual tenders.

**Signals issued.** the first general procurement notice of every project that published one from 2016 on; 1870 events (1870 in the file).

**Numbers (bench).** Scored 1686 of 1870 signals. Followed by the tender inside the window: 686 of 1686 (41%, 95% interval 38% to 43%). Median lead 154.5 days (middle half 70 to 248).
Baseline: a hit needs the exact project number in the tender. So the check is that the number was not already in a tender on or before the signal date: 274 of 1347 numbers were. For reference only, the same organisations publish a tender of this kind in 55% of cases after the signal and in 16% on random days (lift 3.44); in 19% in the same span just before the signal.
Out of time (cut 2022-09-12): before 37% (440 of 1181), after 49% (246 of 505).

| Knob: how long we wait for the first tender | Days | Predictions | Came true | Lift over random days | Median lead |
|---|---|---|---|---|---|
| cautious | 180 | 1783 | 24% (427) | 2.68 | 77 d |
| balanced | 365 | 1686 | 41% (686) | 3.44 | 154.5 d |
| wide | 730 | 1503 | 57% (864) | 4.59 | 247 d |

**By sector, country and year (own count with the same rule; the tender must be of the kind the rule names).**



Signals in the file: 1870. Knob (window): cautious 180 d: 427 of 1783 (24%), median lead 77 d; balanced 365 d: 686 of 1686 (41%), median lead 154 d; wide 730 d: 864 of 1503 (57%), median lead 247 d

| Project sector (World Bank major sector) | Followed by the tender within 365 days |
|---|---|
| other (sector not stated) / not stated | 132 of 340 (39%), median lead 158 d |
| other (agriculture) / Agriculture, Fishing and Forestry | 79 of 172 (46%), median lead 153 d |
| other (public administration) / Public Administration | 65 of 160 (41%), median lead 189 d |
| energy / Energy and Extractives | 61 of 143 (43%), median lead 140 d |
| other (education) / Education | 58 of 136 (43%), median lead 127 d |
| transport / Transportation | 59 of 126 (47%), median lead 162 d |
| construction (water) / Water, Sanitation and Waste Management | 51 of 125 (41%), median lead 152 d |
| other (social protection) / Social Protection | 39 of 116 (34%), median lead 165 d |
| IT / Information and Communications Technologies | 44 of 110 (40%), median lead 154 d |
| medical / Health | 46 of 108 (43%), median lead 148 d |
| other (industry, trade) / Industry, Trade and Services | 40 of 99 (40%), median lead 171 d |
| other (finance) / Financial Sector | 12 of 51 (24%), median lead 142 d |

| Country (10 with most signals) | Followed within 365 days |
|---|---|
| India | 45 of 89 (51%), median lead 140 d |
| China | 10 of 51 (20%), median lead 238 d |
| Turkiye | 11 of 47 (23%), median lead 281 d |
| Pakistan | 22 of 50 (44%), median lead 170 d |
| Bangladesh | 21 of 45 (47%), median lead 258 d |
| Kenya | 10 of 40 (25%), median lead 274 d |
| Western and Central Africa | 22 of 39 (56%), median lead 120 d |
| Eastern and Southern Africa | 18 of 33 (55%), median lead 88 d |
| Ethiopia | 19 of 32 (59%), median lead 175 d |
| Tanzania | 25 of 35 (71%), median lead 139 d |

By signal year: 2016: 35 of 182 (19%); 2017: 65 of 207 (31%); 2018: 51 of 146 (35%); 2019: 52 of 138 (38%); 2020: 101 of 234 (43%); 2021: 62 of 140 (44%); 2022: 93 of 190 (49%); 2023: 78 of 155 (50%); 2024: 62 of 124 (50%); 2025: 87 of 170 (51%)


**Worked cases** (bundles in `/bulk3/runs/prompthack-viran/evidence/wb-gpn-first-bid/`).

- W4DFG0009. **Saw** 2020-08-03: World Bank project P172631 (Maldives): General procurement notice: Maldives Learning Advancement and Measurement Project ([signal](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00093255)). **Predicted** a tender quoting the project ID inside the window. **Happened** 2021-02-18, 199 days later: Provision of tablets for students in KS1 (grades 1 & 2) in islands under monitoring and SEN children in other islands ([OP00117535](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00117535)).
- W4DFG0016. **Saw** 2021-09-03: World Bank project P168119 (Romania): General procurement notice: Improving Resilience and Emergency Response Project ([signal](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00145182)). **Predicted** a tender quoting the project ID inside the window. **Happened** 2022-06-22, 292 days later: Procurement of DNA automated technological work-line for disaster victim identification by judicial genetic methods ([OP00184842](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00184842)).
- W4DFG0035, a miss. **Saw** 2017-10-16: World Bank project P153604 (China): General procurement notice: Poyang Lake Basin Town Water Environment Management Project ([signal](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00046282)). **Predicted** the same. **Happened**: no such invitation on the bank site inside the window.

**What a supplier does with it.** A general procurement notice says the project unit now exists and is staffed. Four in ten projects publish their first invitation for bids within a year (686 of 1,686).

### General procurement notice, then the first works tender (`wb-gpn-first-works`)

**Verdict: PARTIAL.** fails: the code is not in tenders before the signal (101 of 779 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 2.06 (95% interval 1.89 to 2.23) over a baseline of 35%; need 1.5 with the lower end above 1.2)

**Lane lead caveat.** Same failure as above: the general procurement notice came after the first tender for 101 of 779 projects.

**Rule.** If a World Bank project publishes its general procurement notice, expect an invitation for bids for civil works quoting the project ID within 730 days.

**Signals issued.** the first general procurement notice of every project that published one from 2016 on; 1870 events (1870 in the file).

**Numbers (bench).** Scored 1503 of 1870 signals. Followed by the tender inside the window: 408 of 1503 (27%, 95% interval 25% to 29%). Median lead 322.5 days (middle half 172 to 503.5).
Baseline: a hit needs the exact project number in the tender. So the check is that the number was not already in a tender on or before the signal date: 101 of 779 numbers were. For reference only, the same organisations publish a tender of this kind in 71% of cases after the signal and in 35% on random days (lift 2.06); in 38% in the same span just before the signal.
Out of time (cut 2022-01-25): before 25% (264 of 1052), after 32% (144 of 451).

| Knob: how long we wait for the first works tender | Days | Predictions | Came true | Lift over random days | Median lead |
|---|---|---|---|---|---|
| cautious | 365 | 1686 | 16% (262) | 1.69 | 187 d |
| balanced | 730 | 1503 | 27% (408) | 2.06 | 322.5 d |
| wide | 1095 | 1383 | 35% (484) | 2.33 | 441.5 d |

**By sector, country and year (own count with the same rule; the tender must be of the kind the rule names).**



Signals in the file: 1870. Knob (window): cautious 365 d: 262 of 1686 (16%), median lead 187 d; balanced 730 d: 408 of 1503 (27%), median lead 322 d; wide 1095 d: 483 of 1383 (35%), median lead 440 d

| Project sector (World Bank major sector) | Followed by the tender within 730 days |
|---|---|
| other (sector not stated) / not stated | 32 of 205 (16%), median lead 380 d |
| other (agriculture) / Agriculture, Fishing and Forestry | 45 of 164 (27%), median lead 305 d |
| other (public administration) / Public Administration | 36 of 155 (23%), median lead 266 d |
| energy / Energy and Extractives | 53 of 137 (39%), median lead 304 d |
| other (education) / Education | 23 of 134 (17%), median lead 443 d |
| transport / Transportation | 58 of 121 (48%), median lead 310 d |
| construction (water) / Water, Sanitation and Waste Management | 72 of 120 (60%), median lead 379 d |
| other (social protection) / Social Protection | 14 of 112 (12%), median lead 313 d |
| IT / Information and Communications Technologies | 16 of 103 (16%), median lead 437 d |
| medical / Health | 23 of 103 (22%), median lead 305 d |
| other (industry, trade) / Industry, Trade and Services | 30 of 98 (31%), median lead 290 d |
| other (finance) / Financial Sector | 6 of 51 (12%), median lead 330 d |

| Country (10 with most signals) | Followed within 730 days |
|---|---|
| India | 34 of 80 (42%), median lead 200 d |
| China | 15 of 49 (31%), median lead 383 d |
| Turkiye | 7 of 40 (18%), median lead 472 d |
| Pakistan | 18 of 44 (41%), median lead 404 d |
| Bangladesh | 11 of 36 (31%), median lead 553 d |
| Kenya | 4 of 34 (12%), median lead 469 d |
| Western and Central Africa | 10 of 34 (29%), median lead 234 d |
| Eastern and Southern Africa | 11 of 27 (41%), median lead 235 d |
| Ethiopia | 8 of 30 (27%), median lead 336 d |
| Tanzania | 10 of 29 (34%), median lead 352 d |

By signal year: 2016: 28 of 182 (15%); 2017: 46 of 207 (22%); 2018: 37 of 146 (25%); 2019: 39 of 138 (28%); 2020: 68 of 234 (29%); 2021: 42 of 140 (30%); 2022: 57 of 190 (30%); 2023: 48 of 155 (31%); 2024: 43 of 111 (39%)


**Worked cases** (bundles in `/bulk3/runs/prompthack-viran/evidence/wb-gpn-first-works/`).

- W4DFW0021. **Saw** 2018-02-01: World Bank project P164498 (Niger): General procurement notice: Rural Mobility and Connectivity Project ([signal](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00049049)). **Predicted** a tender quoting the project ID inside the window. **Happened** 2019-04-16, 439 days later: Travaux d'aménagement de 175,96 km de routes revêtues 1ère phase ([OP00070476](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00070476)).
- W4DFW0030. **Saw** 2024-06-04: World Bank project P178654 (South Sudan): General procurement notice: Building Skills for Human Capital Development in South Sudan ([signal](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00293902)). **Predicted** a tender quoting the project ID inside the window. **Happened** 2025-11-25, 539 days later: Renovation of the MOHEST Headquarters Office Building and Three (3) Digital Skills Training Centers ([OP00411503](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00411503)).
- W4DFW0035, a miss. **Saw** 2022-07-31: World Bank project P176272 (Samoa): General procurement notice: Samoa Aviation and Roads Investment Project ([signal](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00189368)). **Predicted** the same. **Happened**: no such invitation on the bank site inside the window.

### General procurement notice of a project with no earlier tender, then the first tender (`wb-gpn-fresh-first-bid`)

**Verdict: PROVEN.** passes every fixed threshold

**Shown as PARTIAL after our hand read.** All 20 hits read are real tenders of the same project, but the lift is not real: the card's 3.31 counts random days before the project existed. The rule gives 37% (536 of 1,446); a random day of an approved project with no tender yet gives 30% (5,754 of 19,479) and the approval day itself 21% (401 of 1,941), so the fair lift is 1.1 to 1.25.

**Rule.** If a World Bank project that has not yet published any invitation for bids on the bank site publishes its general procurement notice, expect an invitation for bids (works, goods or non-consulting services) quoting the project ID within 365 days.

**What it is.** The same rule with one condition a watcher can check on the day: the project has not yet published any invitation for bids on the bank site (1,596 of the 1,870 notices).

**Signals issued.** the first general procurement notice of every project that published one from 2016 on; kept only projects with no invitation for bids on the bank site on or before the notice date (1596 of 1870); 1596 events (1596 in the file).

**Numbers (bench).** Scored 1446 of 1596 signals. Followed by the tender inside the window: 536 of 1446 (37%, 95% interval 35% to 40%). Median lead 172.5 days (middle half 87.8 to 254.2).
Baseline: a hit needs the exact project number in the tender. So the check is that the number was not already in a tender on or before the signal date: 0 of 1073 numbers were. For reference only, the same organisations publish a tender of this kind in 54% of cases after the signal and in 16% on random days (lift 3.31); in 8% in the same span just before the signal.
Out of time (cut 2022-08-23): before 34% (342 of 1012), after 45% (194 of 434).

| Knob: how long we wait for the first tender | Days | Predictions | Came true | Lift over random days | Median lead |
|---|---|---|---|---|---|
| cautious | 180 | 1526 | 20% (306) | 2.41 | 91 d |
| balanced | 365 | 1446 | 37% (536) | 3.31 | 172.5 d |
| wide | 730 | 1295 | 54% (702) | 4.59 | 260 d |

**Worked cases** (bundles in `/bulk3/runs/prompthack-viran/evidence/wb-gpn-fresh-first-bid/`).

- W4DFJ0027. **Saw** 2025-02-26: World Bank project P179519 (Caribbean): General procurement notice: Caribbean Efficient and Green-Energy Buildings Project ([signal](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00246412)). **Predicted** a tender quoting the project ID inside the window. **Happened** 2025-08-28, 183 days later: Supply and delivery of One (1) Electric Vehicle for the Guyana Energy Agency ([OP00372082](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00372082)).
- W4DFJ0007. **Saw** 2022-03-31: World Bank project P164906 (Tanzania): General procurement notice: Land Tenure Improvement Project ([signal](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00173083)). **Predicted** a tender quoting the project ID inside the window. **Happened** 2022-12-22, 266 days later: Procurement of 15 units of GNSS GPS Receiver and 50 units of GNSS Tablets ([OP00209660](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00209660)).
- W4DFJ0035, a miss. **Saw** 2017-03-05: World Bank project P132119 (Marshall Islands): General procurement notice: MH: ICT Technical Assistance Project ([signal](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00023945)). **Predicted** the same. **Happened**: no such invitation on the bank site inside the window.

### General procurement notice of a project with no earlier tender, then the first works tender (`wb-gpn-fresh-first-works`)

**Verdict: PROVEN.** passes every fixed threshold

**Shown as PARTIAL after our hand read.** All 20 hits read are real works tenders of the same project, but there is no lift over the project life cycle: 24.5% (317 of 1,295) against 24.4% (5,805 of 23,801) for a random day of an approved project with no works tender yet.

**Rule.** If a World Bank project that has not yet published any invitation for bids on the bank site publishes its general procurement notice, expect an invitation for bids for civil works quoting the project ID within 730 days.

**Signals issued.** the first general procurement notice of every project that published one from 2016 on; kept only projects with no invitation for bids on the bank site on or before the notice date (1596 of 1870); 1596 events (1596 in the file).

**Numbers (bench).** Scored 1295 of 1596 signals. Followed by the tender inside the window: 317 of 1295 (24%, 95% interval 22% to 27%). Median lead 342 days (middle half 193 to 521).
Baseline: a hit needs the exact project number in the tender. So the check is that the number was not already in a tender on or before the signal date: 0 of 605 numbers were. For reference only, the same organisations publish a tender of this kind in 71% of cases after the signal and in 36% on random days (lift 1.97); in 36% in the same span just before the signal.
Out of time (cut 2021-11-05): before 23% (208 of 906), after 28% (109 of 389).

| Knob: how long we wait for the first works tender | Days | Predictions | Came true | Lift over random days | Median lead |
|---|---|---|---|---|---|
| cautious | 365 | 1446 | 13% (191) | 1.64 | 196 d |
| balanced | 730 | 1295 | 24% (317) | 1.97 | 342 d |
| wide | 1095 | 1190 | 33% (391) | 2.22 | 488 d |

**Worked cases** (bundles in `/bulk3/runs/prompthack-viran/evidence/wb-gpn-fresh-first-works/`).

- W4DFK0004. **Saw** 2018-08-09: World Bank project P156797 (Nepal): General procurement notice: Nepal Livestock Sector Innovation Project ([signal](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00056667)). **Predicted** a tender quoting the project ID inside the window. **Happened** 2019-05-28, 292 days later: Construction of Bull Mother Shed in National Livestock Breeding Centre, Pokhara ([OP00073344](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00073344)).
- W4DFK0031. **Saw** 2016-11-03: World Bank project P153544 (Vietnam): General procurement notice: Mekong Delta Integrated Climate Resilience and Sustainable Livelihoods Project ([signal](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00039772)). **Predicted** a tender quoting the project ID inside the window. **Happened** 2018-02-28, 482 days later: Tan Dinh and Bong Bot sluices construction and gate manufacturing and installation (Lot 1: Tan Dinh USD 5,431,000 - Lot 2: Bong Bot USD 8,165,000) ([OP00050016](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00050016)).
- W4DFK0035, a miss. **Saw** 2020-07-24: World Bank project P167992 (Belarus): General procurement notice: Belarus Higher Education Modernization Project ([signal](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00092989)). **Predicted** the same. **Happened**: no such invitation on the bank site inside the window.

### Call for a design or feasibility consultant, then the works tender (`wb-design-consultant-works`)

**Verdict: PROVEN.** passes every fixed threshold

**Shown as PARTIAL after our hand read.** Joined at project level: 59% after the call (554 of 943), but the same span before the call already holds a works tender in 35%. Of 20 hits read, 4 are the works the consultant was hired to design and 6 of the 20 calls are not about physical works. When the works tender must name the designed object, 19.6% follow within two years against 9.6% before: a real precursor, but a thin one.

**Lane lead caveat.** The pass is at project level. At object level (works tender names the designed object) the design call is ahead two to one, but only 20% are followed within two years. See the checks below.

**Rule.** If a World Bank project publishes a request for expressions of interest for a design or feasibility consultant, expect an invitation for bids for civil works quoting the same project ID within 730 days.

**What it is.** The project unit asks for a consultant to design the road, school or plant. The works cannot be tendered before that design exists.

**Signals issued.** every request for expressions of interest from 2017 on whose description matches a design word list (detailed design, engineering design, feasibility study, etudes techniques, diseno, architectur*) and not the supervision list; 1451 events (1451 in the file).

**Numbers (bench).** Scored 943 of 1451 signals. Followed by the tender inside the window: 554 of 943 (59%, 95% interval 56% to 62%). Median lead 170.5 days (middle half 50.5 to 356.8).
Baseline: the same projects on random days 6% (lift 9.0); matched projects without the signal 36% (lift 1.6); the same span just before the signal 35%. Share of signals whose only tender is on or before the signal: 0%.
Out of time (cut 2023-06-12): before 57% (377 of 660), after 63% (177 of 283).

| Knob: how long we wait for the works tender | Days | Predictions | Came true | Lift over random days | Median lead |
|---|---|---|---|---|---|
| cautious | 365 | 1130 | 46% (517) | 6.4 | 97 d |
| balanced | 730 | 943 | 59% (554) | 9.0 | 170.5 d |
| wide | 1095 | 746 | 65% (486) | 9.71 | 214 d |

**By sector, country and year (own count with the same rule; the tender must be of the kind the rule names).**



Signals in the file: 1451. Knob (window): cautious 365 d: 508 of 1211 (42%), median lead 97 d; balanced 730 d: 546 of 1015 (54%), median lead 171 d; wide 1095 d: 477 of 804 (59%), median lead 218 d

| Project sector (World Bank major sector) | Followed by the tender within 730 days |
|---|---|
| other (sector not stated) / not stated | 35 of 96 (36%), median lead 186 d |
| construction (water) / Water, Sanitation and Waste Management | 123 of 152 (81%), median lead 144 d |
| other (industry, trade) / Industry, Trade and Services | 94 of 125 (75%), median lead 226 d |
| IT / Information and Communications Technologies | 25 of 97 (26%), median lead 315 d |
| transport / Transportation | 60 of 103 (58%), median lead 128 d |
| other (public administration) / Public Administration | 57 of 95 (60%), median lead 153 d |
| other (agriculture) / Agriculture, Fishing and Forestry | 55 of 106 (52%), median lead 171 d |
| energy / Energy and Extractives | 34 of 99 (34%), median lead 166 d |
| other (education) / Education | 25 of 62 (40%), median lead 104 d |
| other (social protection) / Social Protection | 30 of 41 (73%), median lead 128 d |
| medical / Health | 7 of 16 (44%), median lead 297 d |
| other (finance) / Financial Sector | 1 of 23 (4%), median lead 46 d |

| Country (10 with most signals) | Followed within 730 days |
|---|---|
| Western and Central Africa | 54 of 96 (56%), median lead 98 d |
| Eastern and Southern Africa | 28 of 46 (61%), median lead 235 d |
| Cote d'Ivoire | 38 of 41 (93%), median lead 182 d |
| Ethiopia | 14 of 20 (70%), median lead 45 d |
| Burundi | 25 of 29 (86%), median lead 258 d |
| Rwanda | 19 of 31 (61%), median lead 133 d |
| Mozambique | 14 of 25 (56%), median lead 187 d |
| Kenya | 5 of 8 (62%), median lead 125 d |
| Cameroon | 9 of 23 (39%), median lead 242 d |
| Peru | 10 of 22 (45%), median lead 56 d |

By signal year: 2017: 16 of 41 (39%); 2018: 39 of 82 (48%); 2019: 45 of 92 (49%); 2020: 55 of 135 (41%); 2021: 72 of 127 (57%); 2022: 95 of 157 (61%); 2023: 113 of 197 (57%); 2024: 111 of 184 (60%)


**Worked cases** (bundles in `/bulk3/runs/prompthack-viran/evidence/wb-design-consultant-works/`).

- W4DFD0014. **Saw** 2022-09-01: World Bank project P175356 (Tajikistan): Preparation of feasibility study, detailed engineering designs, environmental and social impact assessments, and bidding documents for performance improvement in the Vakh ([signal](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00193538)). **Predicted** a tender quoting the project ID inside the window. **Happened** 2023-11-24, 449 days later: Rehabilitation of the subsystem of the Northern branch in the system of the Vakhsh main canal ([OP00259620](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00259620)).
- W4DFD0032. **Saw** 2017-08-12: World Bank project P146933 (Congo, Republic of): Etudes techniques des travaux phase1et DAO des travaux de construction des voiries urbaines et assainissement à Brazzaville et Pointe-Noire phase1 | CG-001-SC-SFQC ([signal](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00044601)). **Predicted** a tender quoting the project ID inside the window. **Happened** 2019-02-18, 555 days later: Travaux de construction des voiries urbaines et assainissement à Brazzaville Phase 1 ([OP00067113](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00067113)).
- W4DFD0035, a miss. **Saw** 2024-08-15: World Bank project P180801 (Zambia): Feasibility Study, Preliminary Engineering Studies, Environmental and Social Impact Studies and Detailed Designs for the Rehabilitation of approximately 212km of the Livi ([signal](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00305600)). **Predicted** the same. **Happened**: no such invitation on the bank site inside the window.

**What a supplier does with it.** The design call names the object. Follow that project ID, but do not read the next works tender of the project as the designed object: of 20 hits read by hand, 4 were. A works tender of the project follows in six of ten cases within two years (554 of 943); a works tender that names the designed object in two of ten (19.6%). The word list is wide: 6 of 20 calls read were not about physical works. The evidence bundles keep only cases where a hand read found the same object on both ends (20 cases).

### Call for a works supervision consultant, then the works tender (`wb-supervision-consultant-works`)

**Verdict: PROVEN.** passes every fixed threshold

**Shown as PARTIAL after our hand read.** Joined at project level: the same span before the call already holds a works tender in 43% of cases, and at object level the supervised works are tendered almost as often before the call (22.9%) as after it (30.5%). Of 34 evidence cases read, 9 were a different works contract of the same project. It confirms timing and gives little lead (median 86 days).

**Lane lead caveat.** The pass is at project level. The same span before the call already has a works tender in 43% of cases, and the object-level check below shows the supervised works are tendered at the same time. It confirms timing; it gives little lead.

**Rule.** If a World Bank project publishes a request for expressions of interest for a works supervision consultant, expect an invitation for bids for civil works quoting the same project ID within 365 days.

**What it is.** The project unit asks for an engineer to supervise construction. The works contract is tendered at about the same time.

**Signals issued.** every request for expressions of interest from 2017 on whose description matches a supervision word list (supervis*, surveillance, controle des travaux, fiscalizacion, interventoria, owner's engineer, construction management); 3433 events (3433 in the file).

**Numbers (bench).** Scored 2875 of 3433 signals. Followed by the tender inside the window: 1847 of 2875 (64%, 95% interval 62% to 66%). Median lead 86 days (middle half 28 to 179.5).
Baseline: the same projects on random days 9% (lift 6.77); matched projects without the signal 18% (lift 3.55); the same span just before the signal 43%. Share of signals whose only tender is on or before the signal: 0%.
Out of time (cut 2023-10-18): before 63% (1274 of 2012), after 66% (573 of 863).

| Knob: how long we wait for the works tender | Days | Predictions | Came true | Lift over random days | Median lead |
|---|---|---|---|---|---|
| cautious | 180 | 3093 | 49% (1521) | 6.04 | 54 d |
| balanced | 365 | 2875 | 64% (1847) | 6.77 | 86 d |
| wide | 730 | 2469 | 78% (1929) | 8.71 | 124 d |

**By sector, country and year (own count with the same rule; the tender must be of the kind the rule names).**



Signals in the file: 3433. Knob (window): cautious 180 d: 1514 of 3173 (48%), median lead 54 d; balanced 365 d: 1837 of 2945 (62%), median lead 85 d; wide 730 d: 1919 of 2526 (76%), median lead 124 d

| Project sector (World Bank major sector) | Followed by the tender within 365 days |
|---|---|
| construction (water) / Water, Sanitation and Waste Management | 347 of 490 (71%), median lead 82 d |
| other (sector not stated) / not stated | 159 of 268 (59%), median lead 87 d |
| transport / Transportation | 297 of 460 (65%), median lead 90 d |
| other (agriculture) / Agriculture, Fishing and Forestry | 178 of 279 (64%), median lead 68 d |
| other (industry, trade) / Industry, Trade and Services | 163 of 288 (57%), median lead 96 d |
| other (public administration) / Public Administration | 175 of 267 (66%), median lead 75 d |
| other (education) / Education | 152 of 215 (71%), median lead 84 d |
| energy / Energy and Extractives | 89 of 192 (46%), median lead 123 d |
| IT / Information and Communications Technologies | 89 of 161 (55%), median lead 137 d |
| other (social protection) / Social Protection | 108 of 163 (66%), median lead 63 d |
| medical / Health | 68 of 122 (56%), median lead 75 d |
| other (finance) / Financial Sector | 12 of 40 (30%), median lead 133 d |

| Country (10 with most signals) | Followed within 365 days |
|---|---|
| Tanzania | 138 of 178 (78%), median lead 88 d |
| Mozambique | 99 of 136 (73%), median lead 55 d |
| Western and Central Africa | 83 of 126 (66%), median lead 55 d |
| Eastern and Southern Africa | 66 of 106 (62%), median lead 64 d |
| Nigeria | 94 of 104 (90%), median lead 64 d |
| Armenia | 72 of 101 (71%), median lead 35 d |
| Congo, Democratic Republic of | 47 of 65 (72%), median lead 89 d |
| Pakistan | 42 of 83 (51%), median lead 80 d |
| Cote d'Ivoire | 46 of 63 (73%), median lead 140 d |
| Angola | 36 of 64 (56%), median lead 139 d |

By signal year: 2017: 56 of 117 (48%); 2018: 87 of 180 (48%); 2019: 147 of 265 (55%); 2020: 171 of 290 (59%); 2021: 202 of 333 (61%); 2022: 298 of 423 (70%); 2023: 352 of 519 (68%); 2024: 269 of 440 (61%); 2025: 255 of 378 (67%)


**Worked cases** (bundles in `/bulk3/runs/prompthack-viran/evidence/wb-supervision-consultant-works/`).

- W4DFS0001. **Saw** 2024-07-26: World Bank project P168386 (Western and Central Africa): Recrutement d'un consultant pour le contrôle et la surveillance des travaux d’aménagement et de bitumage de la route nationale n°29 (RN29) Zabre –frontière du Ghana dans  ([signal](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00302395)). **Predicted** a tender quoting the project ID inside the window. **Happened** 2024-12-02, 129 days later: Travaux de réhabilitation et de bitumage de la route nationale n°29, tronçon Zabré – Zoaga – Frontière du Ghana dans le cadre du PCE-LON ([OP00325908](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00325908)).
- W4DFS0010. **Saw** 2024-09-23: World Bank project P169677 (El Salvador): SUPERVISIÓN – CONSTRUCCIÓN CENTRO DE MATERNIDAD NACER CON CARIÑO “EL NIDO” | CSJ-161-MINSAL-CS-QCBS-BIS ([signal](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00311928)). **Predicted** a tender quoting the project ID inside the window. **Happened** 2025-02-24, 154 days later: CONSTRUCCIÓN DEL CENTRO DE MATERNIDAD NACER CON CARIÑO “EL NIDO” ([OP00313611](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00313611)).
- W4DFS0035, a miss. **Saw** 2020-02-04: World Bank project P164330 (Ghana): Consulting Services for Preparation of Community Facilitation, Planning, Preliminary and Detailed Engineering Design and Construction Supervision and Contract Management  ([signal](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00083941)). **Predicted** the same. **Happened**: no such invitation on the bank site inside the window.

**What a supplier does with it.** Treat it as a last call: the works tender of the same project is out within weeks, or is already out. It is a timing confirmation, not an early warning.

### Site-level environmental or resettlement document, then the works tender (`wb-site-safeguard-doc-works`)

**Verdict: PROVEN.** passes every fixed threshold

**Shown as DEAD after our hand read.** The works tender usually comes first: 39% after the document (223 of 572) against 45% in the same span before it. The card passes only on a random-day baseline that is too low, because the works tender file is thin before 2017 (256 of 16,562 rows).

**Lane lead caveat.** The bench passes it because a project has few works tenders on random days across 13 years. But the bench also shows more works tenders in the same span BEFORE the document than after it (see the baseline line), and the named-site check below finds the tender usually comes first. We treat it as NOT ahead of the tender: do not use it as an early signal.

**Rule.** If a World Bank project discloses a site-level environmental and social management plan, impact assessment or resettlement action plan (title names a construction site), expect an invitation for bids for civil works quoting the same project ID within 365 days.

**What it is.** A project discloses the environmental and social management plan, impact assessment or resettlement plan for one named site.

**Signals issued.** every environmental and social management plan, environmental assessment, social assessment and resettlement plan disclosed from 2017 on in the World Bank document API whose title has site wording (for the construction, rehabilitation, bridge, substation, hospital and so on) and is not a framework; one event per project and day; 626 events (207 dropped: project not in the investment project list) (626 in the file).

**Numbers (bench).** Scored 572 of 626 signals. Followed by the tender inside the window: 223 of 572 (39%, 95% interval 35% to 43%). Median lead 84 days (middle half 30.5 to 199).
Baseline: the same projects on random days 11% (lift 3.54); matched projects without the signal 21% (lift 1.87); the same span just before the signal 45%. Share of signals whose only tender is on or before the signal: 0%.
Out of time (cut 2022-04-16): before 40% (160 of 400), after 37% (63 of 172).

| Knob: how long we wait for the works tender | Days | Predictions | Came true | Lift over random days | Median lead |
|---|---|---|---|---|---|
| cautious | 180 | 588 | 28% (166) | 3.4 | 50.5 d |
| balanced | 365 | 572 | 39% (223) | 3.54 | 84 d |
| wide | 730 | 540 | 53% (286) | 4.15 | 174.5 d |

**What a supplier does with it.** Do not use it as an early warning: see the object-level check below. It does confirm which site is being built.

### Health project approved, then the first medical or laboratory goods tender (`wb-appraisal-health-medlab-goods`)

**Verdict: PROVEN.** passes every fixed threshold

**Shown as PARTIAL after our hand read.** All 28 hits read. In 10 the first matching tender is not medical or laboratory equipment (4 ambulances, 3 medicines or vaccines, 1 office IT, 1 oxygen trucks, 1 incinerators); 5 of those projects have a real one later in the window. Corrected: 23 of 149 (15%), or 20 of 149 (13%, lower end of the interval 9%) without three lots of teaching equipment for medical schools.

**Rule.** If the appraisal document of a World Bank health-sector project is disclosed, expect an invitation for bids for medical or laboratory goods quoting the project ID within 730 days.

**What it is.** The medical slice of the approval signal: only health-sector projects, and only goods tenders whose description is medical or laboratory equipment (1,731 such invitations on the bank site).

**Signals issued.** every investment project (additional financings left out) whose first project appraisal document was disclosed from 2016 on (the appraisal document goes public at board approval); kept only projects whose World Bank major sector is Health; 149 events (149 in the file).

**Numbers (bench).** Scored 149 of 149 signals. Followed by the tender inside the window: 28 of 149 (19%, 95% interval 13% to 26%). Median lead 527.5 days (middle half 354.8 to 602.2).
Baseline: a hit needs the exact project number in the tender. So the check is that the number was not already in a tender on or before the signal date: 2 of 81 numbers were. For reference only, the same organisations publish a tender of this kind in 46% of cases after the signal and in 31% on random days (lift 1.48); in 20% in the same span just before the signal.
Out of time (cut 2021-07-02): before 20% (21 of 105), after 16% (7 of 44).

| Knob: how long we wait for the first medical or laboratory goods tender | Days | Predictions | Came true | Lift over random days | Median lead |
|---|---|---|---|---|---|
| cautious | 365 | 149 | 5% (8) | 0.83 | 297 d |
| balanced | 730 | 149 | 19% (28) | 1.48 | 527.5 d |
| wide | 1095 | 148 | 32% (48) | 2.13 | 688.5 d |

**Worked cases** (bundles in `/bulk3/runs/prompthack-viran/evidence/wb-appraisal-health-medlab-goods/`).

- W4DFH0009. **Saw** 2018-06-30: World Bank project P167000 (Egypt, Arab Republic of): Project appraisal document: Egypt - Transforming Egypt's Healthcare System Project ([signal](https://documents.worldbank.org/curated/en/796381530329773770)). **Predicted** a tender quoting the project ID inside the window. **Happened** 2020-01-06, 555 days later: Purchase of Medical equipment for hospitals (1), including lot 1 for Purchase of (Audiology) Equipment for hospitals, lot 2 for Purchase of parasitology LAB Equ ([OP00082644](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00082644)).
- W4DFH0018. **Saw** 2022-07-29: World Bank project P178587 (Lebanon): Project appraisal document: Lebanon - Strengthening Lebanon's COVID-19 Response under the COVID-19 Strategic Preparedness and Response Program (SPRP) ([signal](https://documents.worldbank.org/curated/en/099410007282239961)). **Predicted** a tender quoting the project ID inside the window. **Happened** 2024-03-22, 602 days later: Proc. of Oxygen Installments, Helium for MRI, CT Scan Detector ([OP00280865](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00280865)).
- W4DFH0026, a miss. **Saw** 2020-04-20: World Bank project P173806 (Malawi): Project appraisal document: Malawi - COVID-19 Emergency Response and Health Systems Preparedness Project ([signal](https://documents.worldbank.org/curated/en/569721587417745602)). **Predicted** the same. **Happened**: no such invitation on the bank site inside the window.

**What a supplier does with it.** A health project approved today tenders its first medical or laboratory goods a median of about 17 months later. Read the appraisal document for the equipment list and the implementing agency, and register with that agency before the tender.

### Health project enters the pipeline, then the first medical or laboratory goods tender (`wb-pipeline-health-medlab-goods`)

**Verdict: PROVEN.** passes every fixed threshold

**Lane lead caveat.** All 42 hits read by hand. In 17 the first matching tender is not medical or laboratory equipment (ambulances and other vehicles, medicines, vaccines, IT, solar systems); 8 of those projects have a real one later in the window. Corrected count: 33 of 174 (19%), or 30 of 174 (17%) without three lots of waste-treatment equipment. The rule still holds, at the lower rate.

**Rule.** If the first project information document of a World Bank health-sector project is disclosed, expect an invitation for bids for medical or laboratory goods quoting the project ID within 1,095 days.

**Signals issued.** every investment project (Investment Project Financing, additional financings left out) whose FIRST project information document was disclosed from 2016 on, including projects later dropped (status_now); kept only projects whose World Bank major sector is Health; 174 events (174 in the file).

**Numbers (bench).** Scored 174 of 174 signals. Followed by the tender inside the window: 42 of 174 (24%, 95% interval 18% to 31%). Median lead 787.5 days (middle half 586.8 to 966).
Baseline: a hit needs the exact project number in the tender. So the check is that the number was not already in a tender on or before the signal date: 0 of 80 numbers were. For reference only, the same organisations publish a tender of this kind in 59% of cases after the signal and in 31% on random days (lift 1.88); in 19% in the same span just before the signal.
Out of time (cut 2020-12-10): before 23% (28 of 123), after 27% (14 of 51).

| Knob: how long we wait for the first medical or laboratory goods tender | Days | Predictions | Came true | Lift over random days | Median lead |
|---|---|---|---|---|---|
| cautious | 730 | 174 | 10% (18) | 1.2 | 500 d |
| balanced | 1095 | 174 | 24% (42) | 1.88 | 787.5 d |
| wide | 1460 | 166 | 33% (54) | 2.62 | 910.5 d |

**Worked cases** (bundles in `/bulk3/runs/prompthack-viran/evidence/wb-pipeline-health-medlab-goods/`).

- W4DFQ0029. **Saw** 2022-04-06: World Bank project P178587 (Lebanon): First project information document: Project Information Document - Strengthening Lebanon?s Covid-19 Response - P178587 ([signal](https://documents.worldbank.org/curated/en/099550104062212387)). **Predicted** a tender quoting the project ID inside the window. **Happened** 2024-03-22, 716 days later: Proc. of Oxygen Installments, Helium for MRI, CT Scan Detector ([OP00280865](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00280865)).
- W4DFQ0022. **Saw** 2021-01-22: World Bank project P174177 (Peru): First project information document: Project Information Document - Peru: Strengthening of the Public Health Emergency Preparedness and Response - P174177 ([signal](https://documents.worldbank.org/curated/en/454041611322305362)). **Predicted** a tender quoting the project ID inside the window. **Happened** 2023-04-24, 822 days later: ADQUISICIÓN DE EQUIPOS PARA PCR PARA LABORATORIO DE BIOLOGÍA MOLECULAR DE LOS LABORATORIOS REFERENCIALES REGIONALES DE SALUD PÚBLICA ([OP00224592](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00224592)).
- W4DFQ0035, a miss. **Saw** 2022-06-20: World Bank project P175583 (Rwanda): First project information document: Project Information Document (PID) - Rwanda JSDF - Support to Community Health Workers Project - P175583 ([signal](https://documents.worldbank.org/curated/en/099600006202242478)). **Predicted** the same. **Happened**: no such invitation on the bank site inside the window.

### Any project approved, then the first medical or laboratory goods tender (`wb-appraisal-doc-medlab-goods`)

**Verdict: PARTIAL.** fails: hit rate (8.6%, 95% interval 7.3% to 10% (lower end must reach 10%))

**Lane lead caveat.** The 9% is an upper bound: of the 34 hit cases first put in the evidence bundles, 16 were not medical or laboratory equipment when read (ambulances, veterinary vaccines, school desks, medicines). They were removed or replaced.

**Rule.** If the appraisal document of a World Bank investment project is disclosed, expect an invitation for bids for medical or laboratory goods quoting the project ID within 1,095 days.

**What it is.** Medical and laboratory goods are bought by projects in every sector: of the 1,731 medical or laboratory goods invitations, only 372 come from health-sector projects in the appraisal list; agriculture projects (217), education (167) and others buy laboratories too.

**Signals issued.** every investment project (additional financings left out) whose first project appraisal document was disclosed from 2016 on (the appraisal document goes public at board approval); all sectors; 2074 events (2074 in the file).

**Numbers (bench).** Scored 1670 of 2074 signals. Followed by the tender inside the window: 143 of 1670 (9%, 95% interval 7% to 10%). Median lead 665 days (middle half 401.5 to 906).
Baseline: a hit needs the exact project number in the tender. So the check is that the number was not already in a tender on or before the signal date: 2 of 315 numbers were. For reference only, the same organisations publish a tender of this kind in 69% of cases after the signal and in 45% on random days (lift 1.54); in 43% in the same span just before the signal.
Out of time (cut 2021-06-25): before 8% (88 of 1172), after 11% (55 of 498).

| Knob: how long we wait for the first medical or laboratory goods tender | Days | Predictions | Came true | Lift over random days | Median lead |
|---|---|---|---|---|---|
| cautious | 730 | 1860 | 5% (94) | 1.36 | 458 d |
| balanced | 1095 | 1670 | 9% (143) | 1.54 | 665 d |
| wide | 1460 | 1472 | 11% (169) | 1.72 | 857 d |

**Worked cases** (bundles in `/bulk3/runs/prompthack-viran/evidence/wb-appraisal-doc-medlab-goods/`).

- W4DFM0016. **Saw** 2020-10-13: World Bank project P173287 (Gambia, The): Project appraisal document: Gambia - Essential Health Services Strengthening Project ([signal](https://documents.worldbank.org/curated/en/837501602554428775)). **Predicted** a tender quoting the project ID inside the window. **Happened** 2022-05-31, 595 days later: NCD Survey Equipment, Reagents and Consumables ([OP00182032](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00182032)).
- W4DFM0018. **Saw** 2019-11-30: World Bank project P169064 (Western and Central Africa): Project appraisal document: Benin, Niger, Nigeria, The Gambia, Togo and Association of African Universities - Second Africa Higher Education Centers of Excellence for Dev ([signal](https://documents.worldbank.org/curated/en/803471575082860585)). **Predicted** a tender quoting the project ID inside the window. **Happened** 2022-06-30, 943 days later: Procurement of equipment for classrooms and Laboratories (SMART) ([OP00186045](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00186045)).
- W4DFM0035, a miss. **Saw** 2018-08-02: World Bank project P163383 (Ethiopia): Project appraisal document: Ethiopia - Resilient Landscapes and Livelihoods Project ([signal](https://documents.worldbank.org/curated/en/671621533180654816)). **Predicted** the same. **Happened**: no such invitation on the bank site inside the window.

**By sector (own count).**

| Project sector | Medical or laboratory goods tender within 1,095 days of approval |
|---|---|
| Health | 48 of 148 (32%) |
| Agriculture, Fishing and Forestry | 25 of 220 (11%) |
| Industry, Trade and Services | 14 of 133 (11%) |
| Education | 14 of 171 (8%) |
| Public Administration | 10 of 166 (6%) |
| not stated | 1 of 17 (6%) |
| Information and Communications Technologies | 7 of 126 (6%) |
| Water, Sanitation and Waste Management | 7 of 138 (5%) |
| Social Protection | 7 of 156 (4%) |
| Transportation | 5 of 153 (3%) |
| Energy and Extractives | 4 of 164 (2%) |
| Financial Sector | 0 of 82 (0%) |

**What a supplier does with it.** An instrument supplier should watch agriculture, industry and education projects as well as health: see the sector table.

### Health project approved, then the first hospital, clinic or laboratory works tender (`wb-appraisal-health-facility-works`)

**Verdict: PARTIAL.** fails: hit rate (12%, 95% interval 7.8% to 18% (lower end must reach 10%))

**Rule.** If the appraisal document of a World Bank health-sector project is disclosed, expect an invitation for bids for civil works on a hospital, health centre, clinic or laboratory quoting the project ID within 1,095 days.

**Signals issued.** every investment project (additional financings left out) whose first project appraisal document was disclosed from 2016 on (the appraisal document goes public at board approval); kept only projects whose World Bank major sector is Health; 149 events (149 in the file).

**Numbers (bench).** Scored 148 of 149 signals. Followed by the tender inside the window: 18 of 148 (12%, 95% interval 8% to 18%). Median lead 811 days (middle half 644.2 to 974.8).
Baseline: a hit needs the exact project number in the tender. So the check is that the number was not already in a tender on or before the signal date: 1 of 34 numbers were. For reference only, the same organisations publish a tender of this kind in 51% of cases after the signal and in 31% on random days (lift 1.62); in 33% in the same span just before the signal.
Out of time (cut 2021-06-29): before 10% (10 of 103), after 18% (8 of 45).

| Knob: how long we wait for the first health facility works tender | Days | Predictions | Came true | Lift over random days | Median lead |
|---|---|---|---|---|---|
| cautious | 730 | 149 | 5% (7) | 1.06 | 548 d |
| balanced | 1095 | 148 | 12% (18) | 1.62 | 811 d |
| wide | 1460 | 129 | 16% (20) | 2.28 | 974.5 d |

**Worked cases** (bundles in `/bulk3/runs/prompthack-viran/evidence/wb-appraisal-health-facility-works/`).

- W4DFF0014. **Saw** 2022-04-04: World Bank project P176306 (Kiribati): Project appraisal document: Kiribati - Health Systems Strengthening Project ([signal](https://documents.worldbank.org/curated/en/643411649085425281)). **Predicted** a tender quoting the project ID inside the window. **Happened** 2024-08-13, 862 days later: Renovation of North Tarawa Clinics (Abaokoro and Tearinibai) ([OP00305242](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00305242)).
- W4DFF0003. **Saw** 2020-07-03: World Bank project P173766 (Kyrgyz Republic): Project appraisal document: Kyrgyz Republic - Emergency COVID-19 Response Project ([signal](https://documents.worldbank.org/curated/en/991111585949024204)). **Predicted** a tender quoting the project ID inside the window. **Happened** 2023-04-14, 1015 days later: Repairs in the Republican Clinical Infectious Diseases Hospital ([OP00223483](https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00223483)).
- W4DFF0016, a miss. **Saw** 2019-09-30: World Bank project P162042 (Senegal): Project appraisal document: Senegal - Investing in Maternal, Child, and Adolescent Health Project ([signal](https://documents.worldbank.org/curated/en/469001569808857911)). **Predicted** the same. **Happened**: no such invitation on the bank site inside the window.

### Control: any other consultant call, then a works tender (`wb-other-consultant-works-control`)

**Verdict: PROVEN.** passes every fixed threshold

**Shown as PARTIAL after our hand read.** This is the control, not a signal: any consultant call from a live project (35%, 12,218 of 35,272). It passes on the project life cycle alone, against a random-day baseline that is too low because the works tender file is thin before 2017 (256 of 16,562 rows).

**Lane lead caveat.** This is the control, and it passes too: any consultant call from a live project beats random days about six times, because a project only tenders during a few years of its life. So read the two consultant rules against this control, not against random days: supervision call 64% against 35% for any other consultant call inside 365 days.

**Rule.** If a World Bank project publishes a request for expressions of interest that is neither for supervision nor for design, expect an invitation for bids for civil works quoting the same project ID within 365 days.

**Signals issued.** every request for expressions of interest from 2017 on that matches neither word list; 43262 events (43262 in the file).

**Numbers (bench).** Scored 35272 of 43262 signals. Followed by the tender inside the window: 12218 of 35272 (35%, 95% interval 34% to 35%). Median lead 118 days (middle half 42 to 226).
Baseline: the same projects on random days 6% (lift 6.04); matched projects without the signal 9% (lift 3.98); the same span just before the signal 25%. Share of signals whose only tender is on or before the signal: 0%.
Out of time (cut 2023-12-04): before 31% (7763 of 24691), after 42% (4455 of 10581).

| Knob: how long we wait for the works tender | Days | Predictions | Came true | Lift over random days | Median lead |
|---|---|---|---|---|---|
| cautious | 180 | 37745 | 24% (8901) | 4.91 | 62 d |
| balanced | 365 | 35272 | 35% (12218) | 6.04 | 118 d |
| wide | 730 | 29953 | 45% (13594) | 8.52 | 201 d |

**By sector, country and year (own count with the same rule; the tender must be of the kind the rule names).**



Signals in the file: 43262. Knob (window): cautious 180 d: 8343 of 40307 (21%), median lead 63 d; balanced 365 d: 11571 of 37524 (31%), median lead 119 d; wide 730 d: 13011 of 31669 (41%), median lead 205 d

| Project sector (World Bank major sector) | Followed by the tender within 365 days |
|---|---|
| other (sector not stated) / not stated | 1004 of 4141 (24%), median lead 138 d |
| other (agriculture) / Agriculture, Fishing and Forestry | 1903 of 4674 (41%), median lead 114 d |
| other (public administration) / Public Administration | 1290 of 4386 (29%), median lead 100 d |
| other (social protection) / Social Protection | 948 of 3551 (27%), median lead 117 d |
| IT / Information and Communications Technologies | 747 of 3217 (23%), median lead 161 d |
| other (education) / Education | 821 of 3316 (25%), median lead 146 d |
| other (industry, trade) / Industry, Trade and Services | 1230 of 3304 (37%), median lead 110 d |
| energy / Energy and Extractives | 755 of 2648 (29%), median lead 127 d |
| transport / Transportation | 1000 of 2443 (41%), median lead 131 d |
| construction (water) / Water, Sanitation and Waste Management | 1238 of 2309 (54%), median lead 97 d |
| medical / Health | 556 of 2115 (26%), median lead 110 d |
| other (finance) / Financial Sector | 79 of 1420 (6%), median lead 171 d |

| Country (10 with most signals) | Followed within 365 days |
|---|---|
| Western and Central Africa | 818 of 1855 (44%), median lead 95 d |
| Eastern and Southern Africa | 862 of 1683 (51%), median lead 74 d |
| Pakistan | 349 of 1528 (23%), median lead 120 d |
| Mozambique | 526 of 1442 (36%), median lead 170 d |
| Madagascar | 870 of 1317 (66%), median lead 108 d |
| India | 693 of 1450 (48%), median lead 81 d |
| Somalia | 226 of 1005 (22%), median lead 41 d |
| Bangladesh | 253 of 919 (28%), median lead 141 d |
| Congo, Democratic Republic of | 227 of 781 (29%), median lead 143 d |
| Burundi | 248 of 805 (31%), median lead 155 d |

By signal year: 2017: 220 of 1130 (19%); 2018: 584 of 2459 (24%); 2019: 844 of 3258 (26%); 2020: 956 of 4043 (24%); 2021: 1484 of 5215 (28%); 2022: 1573 of 5049 (31%); 2023: 1866 of 5417 (34%); 2024: 1953 of 5543 (35%); 2025: 2091 of 5410 (39%)


**Who else can already see it.** The notices themselves are public on the bank site and are carried by tender aggregators; UN Development Business, which republished them, stopped on 31 March 2025. We did not measure what each aggregator carries. What the tables above add is the odds and the waiting time per project stage and sector.

### How much the bank site misses (appraisal cohort 2018 on, 3-year window)


Projects: 1306. With a works invitation for bids on the bank site within 1,095 days: 469 (36%). With a works contract award notice within 1,460 days: 695 (53%); with a works award under an open bidding method (RFB, ICB, NCB): 507 (39%).
So the hit rates above understate real purchases: about one project in six has a works contract awarded with no invitation on the bank site.

### Checks that cut a signal down (own counts, same data)

**Supervision call is not ahead of the works tender it supervises.** At project level the supervision call is followed by a works tender in 64% of cases within a year (bench: 1,847 of 2,875, median 86 days). But when the works tender must name the same object as the supervision call (two shared rare words in the two descriptions), 875 of 2,867 calls (30.5%) have that works tender in the 365 days after, and 657 (22.9%) already had it in the 365 days before. So the supervision call and the works tender come out together. Use it as confirmation that works are being bought now, not as lead time.

**Design call is a real precursor, but a thin one.** Same named-object test for design and feasibility calls: 12.1% have the named works tender in the year after against 9.2% in the year before; over two years 19.6% after against 9.6% before. The order is right (two to one), the rate is low, because design calls are worded by study and works tenders by lot.

**Site-level environmental and resettlement documents: dead as an early signal.** A site-level environmental and social management plan is followed by a works tender of the same project within 365 days in 692 of 2,890 cases (24%), against 13.6% for the same project on a shifted date. Resettlement plans 25.7% against 20.1%; environmental assessments 23.5% against 18.6%; social assessments 32.4% against 16.4%. But when the works tender must name the same site as the document title (1,267 documents with site wording): 13.9% have it in the year after and 18.4% already had it in the year before. The documents are disclosed around the tender, often after it. Bench file: `wb-site-safeguard-doc-works` (626 documents with site wording): 39% after against 45% in the same span before.

**Date caveat found on the way.** The notice date in the World Bank API can be later than the real tender. Example: the invitation OP00325920 (regional agricultural research centre, Bouaké) carries the API date 2 Dec 2024, and its own text is dated 28 Dec 2023. All bundles here keep only tenders whose bid deadline is after the API notice date.

**Prequalification, mention only.** An invitation for prequalification is followed by the works invitation of the same project within 730 days in 207 of 280 cases (74%, median 101 days). It is the first step of the same procedure, so it is not an independent signal, and only 737 exist.

**No award notice after the deadline, then re-advertised: weak.** Works invitations from 2019 on with no award notice 180 days after the bid deadline were re-advertised (same reference, or a new reference with a near-identical description) within the next 365 days in 306 of 3,539 cases (8.6%), against 120 of 2,526 (4.8%) when an award notice had been published. Goods: 147 of 3,246 (4.5%) against 45 of 2,119 (2.1%). Median 55 to 92 days. The direction matches the no-winner signal found on TED, the rate is too low to act on. Not benched.

### Where this contradicts earlier claims

- Earlier: "supervision consultant call, then works tender, median 370 days (44 pairs)". On all 2,875 calls the bench card scores, the median is 86 days at project level, and at object level the two are concurrent. The 44 pairs were picked from the long tail.
- Earlier: "concept stage to first works tender, median 769 days (150 projects)". The lead holds on the full list (median 762 days over 405 hits), but only 16% of projects reach a works tender on the bank site within three years, and 24% within four.
- Earlier card `wb-procurement-plan-lines-medical` (5.8%): see the procurement plan section below for the repaired join.

### Open predictions on World Bank project IDs, as of 27 Nov 2026

The list a supplier can act on tomorrow: every signal whose window is still open and whose tender has not appeared on the bank site. File: `/bulk3/runs/prompthack-viran/w4-devfinance/open_predictions_wb.csv` (organisations and project IDs only).

| Signal | Window | Open today | Hit rate in that window (bench) | Back-test: open on 27 Nov 2025 | Of those, tender by 27 Nov 2026 |
|---|---|---|---|---|---|
| `wb-gpn-fresh-first-bid` | 365 d | 100 | 37% | 108 | 26 (24%) |
| `wb-design-consultant-works` | 730 d | 244 | 59% | 225 | 64 (28%) |
| `wb-appraisal-doc-works` | 730 d | 163 | 22% | 315 | 42 (13%) |
| `wb-appraisal-health-medlab-goods` | 1095 d | 20 | 32% | 46 | 15 (33%) |
| `wb-pipeline-health-medlab-goods` | 1095 d | 16 | 24% | 40 | 10 (25%) |

The back-test reads: the same list cut one year ago, and how many entries got their tender in the following 12 months (entries whose window closed earlier count as misses). It is lower than the full-window rate because the easy cases have already left the list. For `wb-appraisal-health-medlab-goods` the open list uses the 1,095-day setting of the knob (32%); the card itself is scored at 730 days (19%).

| Open today, by sector | medical | lab | construction | IT | transport | energy | other |
|---|---|---|---|---|---|---|---|
| `wb-gpn-fresh-first-bid` | 0 | 0 | 1 | 0 | 0 | 1 | 98 |
| `wb-design-consultant-works` | 3 | 0 | 16 | 0 | 8 | 14 | 182 |
| `wb-appraisal-doc-works` | 0 | 0 | 0 | 0 | 0 | 1 | 162 |
| `wb-appraisal-health-medlab-goods` | 20 | 0 | 0 | 0 | 0 | 0 | 0 |
| `wb-pipeline-health-medlab-goods` | 16 | 0 | 0 | 0 | 0 | 0 | 0 |

Countries with the most open entries: INT 57, KEN 20, BRA 20, UZB 17, IDN 15, PHL 14, CIV 13, MNG 12, TUR 11, NGA 10, DOM 10, MOZ 10.

The bank API gives no sector for projects approved from mid-2023 on. For those, a health project is one whose name or implementing agency carries a health word (health, hospital, santé, salud, medical, nutrition, pandemic, disease, vaccine). Checked on the older projects that do carry a sector: approval: 134 of 182 word-matched projects are in the Health sector, and 61 of 180 (34%) had a medical or laboratory goods invitation within 1,095 days; pipeline entry: 152 of 213 word-matched projects are in the Health sector, and 51 of 213 (24%) had a medical or laboratory goods invitation within 1,095 days.

Open medical and laboratory entries (health projects, no medical or laboratory goods invitation yet), newest first:

| Fired | Project | Object | Window closes | Source |
|---|---|---|---|---|
| 2025-11-27 | P508811 (Indonesia) | Indonesia - Collaborative Approach for Resilient Surveillance and Pandemic Preparedness in Indonesia Project | 2028-11-26 | http://documents.worldbank.org/curated/en/099112625134047691 |
| 2025-09-30 | P508003 (Nigeria) | Nigeria - Second Phase of Health Security Program in Western and Central Africa Project | 2028-09-29 | http://documents.worldbank.org/curated/en/099091125141034382 |
| 2025-05-29 | P508089 (Myanmar) | Myanmar - Health Assistance and Nutrition Support (HANS) Project | 2028-05-28 | http://documents.worldbank.org/curated/en/099050925163012884 |
| 2025-03-05 | P503763 (Philippines) | Philippines - Health System Resilience Project | 2028-03-04 | http://documents.worldbank.org/curated/en/099021325095518810 |
| 2025-01-16 | P504281 (Ethiopia) | Ethiopia - Innovative Systems to Promote Integrated, Resilient, and Enhanced Responses to Women and Girls’ Hea | 2028-01-16 | http://documents.worldbank.org/curated/en/099122024154026689 |
| 2024-12-13 | P179509 (Guinea-Bissau) | Guinea-Bissau - Human Capital Project | 2027-12-13 | http://documents.worldbank.org/curated/en/099121324145524291 |
| 2024-12-13 | P504629 (Sudan) | Sudan - Health Assistance and Response to Emergencies Project | 2027-12-13 | http://documents.worldbank.org/curated/en/099120424170039438 |
| 2024-12-05 | P180781 (Turkiye) | Türki̇ye - Preparedness for Public Health Emergencies Project | 2027-12-05 | http://documents.worldbank.org/curated/en/099111424105520535 |
| 2024-12-03 | P500764 (Indonesia) | Indonesia - Supporting Health Transformation Project | 2027-12-03 | http://documents.worldbank.org/curated/en/099112724172514004 |
| 2024-08-08 | P505188 (Zambia) | Zambia - Health Emergency Preparedness, Response and Resilience Project Using the Multiphase Programmatic Appr | 2027-08-08 | http://documents.worldbank.org/curated/en/099061324101011818 |
| 2024-06-21 | P181564 (Sri Lanka) | Sri Lanka - Primary Healthcare System Enhancing Project | 2027-06-21 | http://documents.worldbank.org/curated/en/099060324170517133 |
| 2024-03-28 | P181391 (Zambia) | Zambia - Girls’ Education and Women’s Empowerment and Livelihoods for Human Capital Project | 2027-03-28 | http://documents.worldbank.org/curated/en/099031124175537463 |
| 2024-03-21 | P179558 (Mauritania) | Mauritania - Health System Support Project | 2027-03-21 | http://documents.worldbank.org/curated/en/099030424183528681 |
| 2024-03-05 | P180306 (Moldova) | Moldova - Modernization and Improvement of Rehabilitation Services Project | 2027-03-05 | http://documents.worldbank.org/curated/en/099022024175021916 |
| 2024-02-23 | P179233 (Gambia, The) | The Gambia - Resilience, Inclusion, Skills, and Equity Project | 2027-02-22 | http://documents.worldbank.org/curated/en/099020524150530714 |

Open design calls that name a building or a facility (works invitation expected within 730 days), newest first:

| Fired | Project | Design call | Window closes | Source |
|---|---|---|---|---|
| 2026-11-25 | P180076 (Ethiopia) | Consultancy service for Feasibility Study & Detail Designs for Small Dam for Water Supply and Sanitation Purpose for El-ogaden, Mu | 2028-11-24 | https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00483618 |
| 2026-10-08 | P168551 (Rwanda) | Consultancy services for the feasibility Study for Construction of 16 Model schools | 2028-10-07 | https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00108149 |
| 2026-10-01 | P517244 (Nepal) | Feasibility Study and Detail Design of the Dam | 2028-09-30 | https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00468924 |
| 2026-08-28 | P176682 (Tanzania) | Consultancy Services for undertaking Field Assessment, Detailed Engineering Design and Preparation of Procurement Documents for Re | 2028-08-27 | https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00464838 |
| 2026-08-19 | P171099 (Cabo Verde) | Feasibility Study and Procurement Preparation for School and Municipalities Connectivity | 2028-08-18 | https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00463589 |
| 2026-08-07 | P514903 (Ghana) | Engagement of an Individual Road Safety Expert to undertake Road Safety Audit on the Feasibility Study and Detailed Engineering De | 2028-08-06 | https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00461243 |
| 2026-08-06 | P514903 (Ghana) | Engagement of an Independent Individual Consultant to review the Detailed Design Report for the Ghana Market Access and Connectivi | 2028-08-05 | https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00460996 |
| 2026-08-04 | P514903 (Ghana) | Engagement of an Independent Individual Consultant to review the Feasibility Study Report for the Ghana Market Access and Connecti | 2028-08-03 | https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00460419 |
| 2026-07-29 | P180228 (Rwanda) | Feasibility study and detailed engineering designs for the development of two modern markets and four selling points along KLP-Bug | 2028-07-28 | https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00459538 |
| 2026-06-01 | P176763 (Benin) | Recrutement d'un consultant pour la réalisation d'une étude de faisabilité relative à la mise en place d’un mécanisme de contrôle  | 2028-05-31 | https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00448249 |
| 2026-03-02 | P181958 (Caribbean) | Dam Safety Assessment, Pre-Feasibility Study for Rehabilitation/Retrofitting | 2028-03-01 | https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00429919 |
| 2026-03-02 | P182116 (Rwanda) | Feasibility studies for rehousing, rent-to-own, guarantee schemes, capital market instruments and other models to attract private  | 2028-03-01 | https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00429827 |

After the hand read: the 37% of the general-notice rule is close to what any approved project with no tender yet shows (30%); the 59% of the design call is a works tender of the project, not always of the designed object; and the two health rows count some ambulance and medicine tenders (corrected rates 15% within 2 years and 19% within 3 years). Use the open lists as watch lists, not as odds.

## World Bank procurement plans (STEP lines), all sectors, and agreements that name the purchase

**Lane lead decision on the plan-line hand read.** The reader of this section recommends PARTIAL for every card whose project-level lift over a random day of the plan's life is under 1.5. That test asks whether the project tenders anything of the class. A plan-line rule promises more: the tender that quotes that line's own reference, for the object named in the line. So we judge these rules on three things: the hits hold when read, the hit rate stays over 10%, and the median lead stays at 30 days or more when every hit record with a doubtful date is counted as zero lead. On that test five cards hold: `goods-rfb` (20 of 20 hits hold; median lead 54 days, 40 with doubtful dates at zero), `goods-rfb-int` (20 of 20; 69; 68), `medlab-goods-rfb` (19 of 20; 47; 34), `works-rfb-int` (18 of 20; 90; 82.5) and `under-review` (17 of 20; 34; 32). `works-rfb` does not (33; 21) and is shown as PARTIAL. So are `date-moved-near` (222 of 508 hits under 30 days), the two cancelled-line cards and `first-plan-goods`, which is a project-level rule. We print no lift for the cards we keep; at project level it is 1.2 to 1.6.

## REPORT: World Bank procurement plans (STEP) as early signals, lane w4-devfinance / wb-plans

State: phase 5 final (after the audit), 28 Nov 2026 21:35 UTC. Every verdict and headline number is the bench card's (cards of the phase 5 run, one batched call, references without spaces). My own counts stand beside them, labelled "own count"; they use my own fetch of the notice list, which holds a few more notices than the lane's list. Own counts were recomputed on the corrected dates unless a line says otherwise.

### What the audit changed
- **Medical filter.** The audit found that the medical filter let in non-medical lines. I read 150 random old events by eye: 69.3% were a medical or laboratory object. The signal is rebuilt on the object words of the line; the card moves from 303/906 = 33.4% to 201/647 = 31.1% and stays PROVEN.
- **Dates.** Signal dates are now the latest of disclosure date, document date and the upload stamp inside the document id. 661 events moved and no verdict changed.
- **Bundles.** 23 medical bundles whose object was not medical or laboratory were replaced; 3 hits whose tender was no longer after the signal were removed, as was one agreement pair with a services tender.
- **Names.** Person names on attention and contact lines and after professional titles were removed from all saved texts.
- **Pairs.** `is_medtech_or_instrument` is set per object.

### Verdicts (verdict = bench card verdict)

| Signal | Verdict (= card) | Card hits / scoreable | Card lift over random days | Card median lead | Own count |
|---|---|---|---|---|---|
| `w4df-wbplan-works-rfb-all` | PARTIAL (median lead under 30 d) | 2,525 / 5,992 = 42.1% | 5.66 | 24 d | 2,645 / 5,992 = 44.1% |
| `w4df-wbplan-works-rfb` (estimate at least USD 200,000) | PROVEN | 1,399 / 3,744 = 37.4% | 5.42 | 33 d | 1,417 / 3,744 = 37.8% |
| `w4df-wbplan-works-rfb-int` | PROVEN | 224 / 476 = 47.1% | 6.82 | 90 d | 240 / 476 = 50.4% |
| `w4df-wbplan-goods-rfb` | PROVEN | 2,321 / 5,794 = 40.1% | 5.32 | 54 d | 2,337 / 5,794 = 40.3% |
| `w4df-wbplan-goods-rfb-int` | PROVEN | 555 / 1,106 = 50.2% | 7.23 | 69 d | 558 / 1,106 = 50.5% |
| `w4df-wbplan-medlab-goods-rfb` (cleaned) | PROVEN | 201 / 647 = 31.1% | 5.56 | 47 d | 202 / 647 = 31.2% |
| `w4df-wbplan-under-review` (180 d) | PROVEN | 344 / 590 = 58.3% | 8.22 | 34 d | works 165 / 246 = 67.1%, goods 144 / 276 = 52.2% |
| `w4df-wbplan-date-moved-near` (180 d) | PROVEN | 508 / 1,421 = 35.8% | 7.27 | 39 d | works 228 / 595 = 38.3%, goods 225 / 663 = 33.9% |
| `w4df-wbplan-cancelled-then-back` | PROVEN | 233 / 2,030 = 11.5% | 4.11 | 64 d | works 128 / 866, goods 74 / 828 |
| `w4df-wbplan-cancelled-then-back-works` | PROVEN | 128 / 866 = 14.8% | 2.69 | 92 d | 128 / 866 = 14.8% |
| `w4df-wbplan-first-plan-goods` | PROVEN | 777 / 3,327 = 23.4% | 2.15 | 183 d | 777 / 3,327 = 23.4% |
| `w4df-wbplan-first-plan-works` | PARTIAL (hit 10.1%, lower end 9.1%, need 10%) | 336 / 3,327 = 10.1% | 1.60 | 186.5 d | 336 / 3,327 = 10.1% |
| `w4df-wb-agreement-object-cohort` | not benched (hand-judged cohort of 150) | 30 / 65 named objects followed | n/a | 1,236.5 d | same |
| `w4df-wb-agreement-names-object` | not benched (30 hand-picked pairs) | n/a | n/a | 1,514 d | same |

All 12 cards hold out of time (signals after the cut date score about the same as before it).

**Old and new cards (phase 2 run against the phase 5 run):**

| Signal | Old hits / n, rate, lead | New hits / n, rate, lead | Verdict |
|---|---|---|---|
| works-rfb-all | 2,530 / 5,992, 42.2%, 24 d | 2,525 / 5,992, 42.1%, 24 d | PARTIAL, same |
| works-rfb | 1,400 / 3,744, 37.4%, 33 d | 1,399 / 3,744, 37.4%, 33 d | PROVEN, same |
| works-rfb-int | 225 / 476, 47.3%, 90 d | 224 / 476, 47.1%, 90 d | PROVEN, same |
| goods-rfb | 2,322 / 5,789, 40.1%, 54 d | 2,321 / 5,794, 40.1%, 54 d | PROVEN, same |
| goods-rfb-int | 555 / 1,105, 50.2%, 69 d | 555 / 1,106, 50.2%, 69 d | PROVEN, same |
| medlab-goods-rfb | 303 / 906, 33.4%, 49 d | 201 / 647, 31.1%, 47 d | PROVEN, same |
| under-review | 345 / 591, 58.4%, 34 d | 344 / 590, 58.3%, 34 d | PROVEN, same |
| date-moved-near | 509 / 1,426, 35.7%, 39 d | 508 / 1,421, 35.8%, 39 d | PROVEN, same |
| cancelled-then-back | 237 / 2,030, 11.7%, 63 d | 233 / 2,030, 11.5%, 64 d | PROVEN, same |
| cancelled-then-back-works | 132 / 866, 15.2%, 87.5 d | 128 / 866, 14.8%, 92 d | PROVEN, same |
| first-plan-goods | 772 / 3,327, 23.2%, 183.5 d | 777 / 3,327, 23.4%, 183 d | PROVEN, same |
| first-plan-works | 334 / 3,327, 10.0%, 186.5 d | 336 / 3,327, 10.1%, 186.5 d | PARTIAL, same |

### Source and cohort
- **Where public:** World Bank Documents and Reports API v3, `https://search.worldbank.org/api/v3/wds?format=json&docty_exact=Procurement%20Plan`. Each plan version is a PDF plus a text version; the page is `https://documents.worldbank.org/curated/en/<guid>`. No login, no key; World Bank open terms (CC BY 4.0).
- **Notices:** `https://search.worldbank.org/api/v2/procnotices`; the page is `https://projects.worldbank.org/en/projects-operations/procurement-detail/<OP id>`.
- **Cohort:** every project with a plan document 2022–2026 (2,998 projects, 76,290 documents, every version). 184 documents failed to download.
- **Lines:** 146,176 works, goods and non-consulting lines, of which 92,978 had a Pending version.
- **Scored cohort:** 64,636 lines in 1,532 projects, first seen Pending between 2023-01-01 and 2026-11-27. Dropped: 13,684 left-censored lines and 24,980 first seen before 2023.
- **Join:** the STEP activity number plus category (for example 462813-GO), printed in both the plan row and the notice. The bench joins on the exact string with all spaces removed.

**Date basis (changed in phase 5).**
- The signal document is the first plan version that shows the line as not yet launched (or, for the diff signals, the version in which the change appears). It was never a later version.
- The signal date is the latest of three days: the API's disclosure date, the API's document date, and the upload stamp inside the document id.
- Before phase 5 it was the later of the first two. The stamp is later for 295 of 26,842 plan document ids from 2023 on (1.1%): 245 by more than 7 days, 46 by 2 to 7 days, 4 by one day. They are batch re-uploads, for example on 2023-06-29 and 2026-02-12.
- Ids of documents older than July 2016 carry the day of the World Bank's archive migration (July 2016), not first publication. I still use the later day in bundles and pairs, so those leads are understated (W4DFP0703: 2014-11-17 becomes 2016-07-12). This touches only the agreement families and the first-plan signals.
- For the first-plan signals the cohort and the order of plans stay on the original date; only the event date moves.

**Events moved by the date correction:**

| File | Events moved | Of | Median move | Largest |
|---|---|---|---|---|
| Works lines under Request for Bids | 148 | 8,643 | 31 d | 93 d |
| Goods lines under Request for Bids | 204 | 8,239 | 30.5 d | 182 d |
| of which medical and laboratory | 15 | 872 | 37 d | 44 d |
| Under review | 19 | 715 | not computed | not computed |
| Date moved near | 32 | 1,593 | not computed | not computed |
| Cancelled then back | 62 | 2,495 | not computed | not computed |
| First plan of a project | 196 | 3,684 | not computed | not computed |

- A notice on or before the new date no longer counts as a hit; it counts as already out.
- Card rates moved by at most 0.4 points outside the medical card (see the old and new table). No verdict changed.

### Baselines
- **Card, organisation level:** the same project on random days 10.8–33.8%; matched projects without the signal 20.4–44.7%; lift over random days 1.60–8.22.
- **Card placebo** (reference already in a notice on or before the signal date): works 65 of 3,461; goods 29 of 3,214; medical and lab 3 of 273; under review 0 of 442; date moved 0 of 642. Share of signals not ahead: 0–7.1% (highest for cancelled works, 7.1%).
- **Own count (made before the date correction, not recomputed):** any pending Request for Bids line at any plan version with no notice yet gets a notice within 90 d in 5,824/22,743 = 25.6% and within 180 d in 6,774/21,246 = 31.9%.

### Signal 1: new works line under Request for Bids
- **Verdicts:** `works-rfb-all` PARTIAL; `works-rfb` PROVEN; `works-rfb-int` PROVEN (all = card).
- **Rule:** if a works line under Request for Bids first appears as not yet launched in a published plan, expect an invitation for bids quoting the same reference on the World Bank notice list within 365 days.
- **Signals issued:** 8,643.
- **Card, market approach (365 d):**

| Setting | Card hits / scoreable | Card median lead | Own count |
|---|---|---|---|
| Open-International | 224 / 476 = 47.1% | 90 d | 240 / 476 = 50.4%, 87 d |
| International + National | 2,525 / 5,992 = 42.1% | 24 d | 2,645 / 5,992 = 44.1%, 24 d |
| All incl. Limited, Direct, not read | 2,532 / 6,507 = 38.9% | 25 d | 2,652 / 6,507 = 40.8%, 24 d |

- **Card, estimate (365 d):** at least EUR 920,000 (USD 1M) 859/1,999 = 43.0%, lead 30 d; at least EUR 184,000 (USD 200,000) 1,399/3,744 = 37.4%, lead 33 d. Own count: 875/1,999 = 43.8% and 1,417/3,744 = 37.8%.
- **Card, window (Open-International):** 180 d 222/554 = 40.1%; 365 d 47.1%; 540 d 196/388 = 50.5%.
- **Lead (card, all lines):** median 24 d, quarter 11 d, three-quarter 73 d; 46% of hits are at least 30 d ahead. This is why the all-lines signal stays PARTIAL.
- **Own count, slip:** the notice comes a median 20 d after the planned notice date (n=3,513).
- **Own count, by works type (365 d):** school 280/612 = 45.8%; health facility 179/435 = 41.1% (lead 43 d); water 40.2%; energy 38.7%; road 34.4%; other 42.2%.
- **Own count, by year (365 d):** 2023 47.6%; 2024 38.2%; 2025 680/1,872 = 36.3%.
- **Own count, other methods:** Limited 0/494; works under Request for Quotations 811/7,453 = 10.9%; works Direct Selection 2/946.

### Signal 2: new goods line under Request for Bids
- **Verdicts:** `goods-rfb` PROVEN; `goods-rfb-int` PROVEN; `medlab-goods-rfb` PROVEN (all = card).
- **Signals issued:** 8,239.
- **Card, market approach (365 d):**

| Setting | Card hits / scoreable | Card median lead | Own count |
|---|---|---|---|
| Open-International | 555 / 1,106 = 50.2% | 69 d | 558 / 1,106 = 50.5%, 70 d |
| International + National | 2,321 / 5,794 = 40.1% | 54 d | 2,337 / 5,794 = 40.3%, 54 d |
| All | 2,324 / 6,284 = 37.0% | 54 d | 2,340 / 6,284 = 37.2%, 59.5 d |

- **Card, window (Open-International):** 180 d 550/1,291 = 42.6%; 365 d 50.2%; 540 d 479/928 = 51.6%.
- **Own count, other methods:** Limited 0/444; Direct Selection 7/2,289; Request for Quotations 1,079/17,814 = 6.1%.
- **Own count, estimate (365 d):** under USD 200,000 31.1%; 200,000–1M 38.4%; 1M–5M 43.0% (lead 67 d); 5M and over 42.1% (lead 82 d).
- **Own count, non-consulting services:** 480/1,590 = 30.2%, lead 46 d.

### Medical and laboratory lines (the repaired old card)

**Two cards, two ids.** The old card `wb-procurement-plan-lines-medical` stays PARTIAL at 5.8% (21 of 360). The repaired signal is a different card, `w4df-wbplan-medlab-goods-rfb`: PROVEN, 201/647 = 31.1% within 365 d, lift 5.56, median lead 47 d (own count 202/647 = 31.2%).

**Why the old card failed.** It took 499 lines from the latest plan of 172 projects in two quarters (2024 Q4 and 2025 Q2).
- **Stale date.** It dated each line by that latest plan, not by the version in which the line first appeared. For the 447 old lines I could find in my table, the old date was a median 227 days after the line first appeared as Pending (quartiles 52 and 643 days).
- **Mixed methods.** Only 170 of the 499 were under Request for Bids. 231 were Requests for Quotations, which reach the World Bank list in 7.1% of cases (52/728 medical and laboratory goods lines in my data), and 64 were direct contracts (0/221).
- **Re-count of the old events:** 30 of 499 had a notice after the old date; 406 had no notice at all.

**The audit: the word filter was not clean.** The phase 2 version of the new card (303/906 = 33.4%) chose lines by words that also matched the project or agency name.
- **Hand-read sample.** I drew 150 of the 906 scored events at random (Python `random.Random(20261128)`) and read each object. 104 are a medical or laboratory object and 46 are not: precision 69.3%.
- **The 46 errors by kind:**

| Kind of error | Lines |
|---|---|
| IT, office equipment, software | 15 |
| Vehicles (5 ambulances, 4 other) | 9 |
| Veterinary drugs, vaccines, clinics, vehicles | 9 |
| Energy, solar, generators, air conditioning | 4 |
| Waste incinerators | 2 |
| Printing and teaching materials | 2 |
| Object unclear or store equipment | 2 |
| Construction materials | 1 |
| Nutrition products | 1 |
| Customs X-ray scanner | 1 |

- 25 of the 104 are laboratories outside health (school, university, environment, soil, veterinary, engineering). They stay, labelled lab.
- **The wrong lines had inflated the rate.** Inside the sample, true medical or laboratory lines hit in 27/104 = 26.0%; the wrong lines in 21/46 = 45.7%.

**The cleaned classifier** (`scripts/medclass.py`) reads only the object words of the line.
- **Out:** vehicles including ambulances, IT and office goods, printing, energy, construction, nutrition, waste incinerators, customs scanners, veterinary drugs and vaccines, and computer, language or GIS "laboratories".
- **In:** medical devices, equipment, furniture, supplies and medicines; laboratory instruments and consumables of any field.
- **On the same 150:** 104 kept, 0 wrong, 0 lost. This is in-sample, because the rules were tuned on it.
- **Out of sample, three readings:**
  - A second random 100 from the rebuilt set (seed 20261129): 90 correct. The ten error patterns were then added to the rules. The keys of that sample were not kept.
  - The 21 replacement bundles: 19 correct (a thermal camera line and a virtual-reality training line slipped in and were removed).
  - All 96 open medical and laboratory lines on the live list: all name a medical or laboratory object.
- **Reading:** expect roughly nine in ten of the rebuilt events to be true medical or laboratory objects, not all.

**The rebuilt signal.** 872 signals in 214 projects and 73 countries (457 medical, 415 laboratory). 789 were also in the old set; 438 old events were dropped and 83 are new.
- **Card:** PROVEN, 201/647 = 31.1% (95% interval 27.6–34.7%), lift 5.56, median lead 47 d (quartiles 15 and 93 d); 59% of hits are at least 30 d ahead.
- **Card, window:** 180 d 216/765 = 28.2% (lead 42.5 d); 365 d 31.1%; 540 d 170/520 = 32.7% (lead 48.5 d).
- **By kind (scored lines, counted before the date correction):** 546 equipment, 101 consumables or drugs.

**Own count, subsets (365 d):**

| Subset | n | Hits / scoreable | Rate | Median lead |
|---|---|---|---|---|
| Medical only | 457 | 119 / 347 | 34.3% | 30 d |
| Lab only | 415 | 83 / 300 | 27.7% | 53 d |
| Medical + lab, Open-International | 188 | 77 / 131 | 58.8% | 49 d |
| Medical + lab, every method | 2,125 | 255 / 1,599 | 15.9% | 43 d |

- **Own count, by year:** 2023 68/197 = 34.5%; 2024 64/200 = 32.0%; 2025 70/250 = 28.0%.

**By country, medical and lab goods under Request for Bids (own count, top 15 by signals, 365 d):**

| Country or region | Signals | Hits / scoreable | Rate | Median lead |
|---|---|---|---|---|
| Indonesia | 104 | 4 / 56 | 7.1% | 180.5 d |
| Eastern and Southern Africa (regional) | 73 | 9 / 46 | 19.6% | 93 d |
| Pakistan | 64 | 23 / 56 | 41.1% | 21 d |
| Western and Central Africa (regional) | 57 | 19 / 50 | 38.0% | 47 d |
| Ethiopia | 42 | 13 / 36 | 36.1% | 78 d |
| Rwanda | 41 | 3 / 22 | 13.6% | 74 d |
| Nigeria | 38 | 11 / 27 | 40.7% | 34 d |
| India | 34 | 3 / 26 | 11.5% | 2 d |
| Sri Lanka | 28 | 2 / 24 | 8.3% | 114.5 d |
| Uganda | 22 | 0 / 19 | 0.0% | none |
| Kenya | 21 | 5 / 19 | 26.3% | 85 d |
| Moldova | 20 | 2 / 17 | 11.8% | 147.5 d |
| Malawi | 19 | 4 / 13 | 30.8% | 15 d |
| Honduras | 19 | 4 / 17 | 23.5% | 58 d |
| Tanzania | 19 | 9 / 16 | 56.2% | 40 d |

- **Evidence:** 45 bundles (30 hits, 12 misses, 3 open), every object read by eye.
  - 23 bundles were moved out: 17 of the 32 old hits, 3 misses, 1 open, and 2 of the replacements. Among them are flipcharts, buses, tablets, office IT, ambulances, waste treatment units and veterinary drugs.
  - 30 pairs; 27 carry `is_medtech_or_instrument=y`. The other three are medicines only.

### By country (works + goods under Request for Bids, own count, 365 d)

| Country | n | Hits / scoreable | Rate | Median lead |
|---|---|---|---|---|
| India | 1,961 | 714 / 1,577 | 45.3% | 13 d |
| Pakistan | 1,220 | 454 / 979 | 46.4% | 25 d |
| Nigeria | 810 | 219 / 594 | 36.9% | 48 d |
| Tanzania | 774 | 263 / 715 | 36.8% | 30 d |
| Ethiopia | 772 | 217 / 595 | 36.5% | 77.5 d |
| Malawi | 373 | 173 / 296 | 58.4% | 20.5 d |
| Kenya | 196 | 78 / 139 | 56.1% | 50 d |
| Burundi | 248 | 102 / 188 | 54.3% | 56 d |
| Mozambique | 235 | 82 / 161 | 50.9% | 66 d |
| Madagascar | 268 | 97 / 194 | 50.0% | 48.5 d |
| Sri Lanka | 577 | 57 / 214 | 26.6% | 71 d |
| Indonesia | 508 | 71 / 312 | 22.8% | 37 d |
| Rwanda | 415 | 73 / 328 | 22.3% | 62 d |
| Mali | 197 | 31 / 156 | 19.9% | 89 d |
| Burkina Faso | 178 | 20 / 106 | 18.9% | 86 d |
| Cameroon | 286 | 34 / 222 | 15.3% | 133 d |
| Argentina | 173 | 17 / 156 | 10.9% | 58 d |
| Honduras | 222 | 16 / 168 | 9.5% | 71.5 d |

The list covers 123 countries and 1,074 projects. The low countries advertise on national portals rather than the World Bank list. The full table is in `out/stats_v2.txt`.

### Signal 3: plan version diffs
- **Under Review before any notice** (`w4df-wbplan-under-review`): PROVEN (= card). 715 signals.
  - Card: 344/590 = 58.3% within 180 d, lift 8.22, median lead 34 d.
  - Card, window: 90 d 324/658 = 49.2% (lead 27 d); 365 d 311/493 = 63.1% (lead 36 d).
  - Own count, 180 d: works 165/246 = 67.1%; goods 144/276 = 52.2%; non-consulting 39/68 = 57.4%.
- **Planned notice date re-set to 0–60 days ahead while pending** (`w4df-wbplan-date-moved-near`): PROVEN (= card). 1,593 signals.
  - Card: 508/1,421 = 35.8% within 180 d, lift 7.27, median lead 39 d.
  - Card, window: 90 d 409/1,533 = 26.7% (lead 21 d); 365 d 488/1,218 = 40.1% (lead 44 d).
  - Own count, 180 d: works 228/595 = 38.3%; goods 225/663 = 33.9%.
  - Own count, the reverse: a date moved more than 60 days ahead gives a works notice within 90 d in 18/488 = 3.7%.
- **Cancelled after a published notice, then back under a new number** (`w4df-wbplan-cancelled-then-back`, `-works`): PROVEN (= card) for both.
  - A successor is a new line in the same project and category, first seen 30 d before to 365 d after the cancellation, with a description at least 60% alike.
  - Card, all categories: 233/2,030 = 11.5% within 365 d, lift 4.11, median lead 64 d.
  - Card, works only: 128/866 = 14.8%, lift 2.69, median lead 92 d; 180 d 101/936 = 10.8%.
  - Own count: works 128/866 = 14.8%; goods 74/828 = 8.9%.
  - Own count, any cancelled works line (made before the date correction, not recomputed): 546/2,495 = 21.9% get a similar new line, against 4.0% (123/3,109) for lines that were signed.

### Signal 4: first procurement plan of a project (project level)
- **Verdicts:** `first-plan-goods` PROVEN; `first-plan-works` PARTIAL (both = card).
- **Rule:** when the first procurement plan document of a project is disclosed, expect the project's first invitation for bids (works and goods scored separately) within 365 days. Join = project ID.
- **Cohort:** plan documents of all years (144,578 documents, 6,041 projects with a plan). Signals are the 3,684 projects whose first plan was disclosed from 2016-01-01 on. 196 of them have an event date moved to the upload stamp.
- **Card:**

| Window | Works hits / scoreable | Works median lead | Goods hits / scoreable | Goods median lead |
|---|---|---|---|---|
| 180 d | 173 / 3,508 = 4.9% | 78 d | 411 / 3,508 = 11.7% | 86 d |
| 365 d | 336 / 3,327 = 10.1% | 186.5 d | 777 / 3,327 = 23.4% | 183 d |
| 730 d | 629 / 3,038 = 20.7% | 374 d | 1,142 / 3,038 = 37.6% | 285.5 d |

- **Card lift over random days (365 d):** works 1.60; goods 2.15. Projects that already had a notice on or before the plan date (own count): works 48, goods 50.
- **Against the appraisal-document signals** (22% works and 39% goods in 730 d): the first plan gives 20.7% and 37.6%. It is no better a clock than the appraisal document.
- **First plan against board approval** (own count, 2,204 projects with an approval date): median 190 d after approval, quartiles 18 and 496 d.

| First plan is disclosed | Projects | Share |
|---|---|---|
| Before approval | 507 | 23.0% |
| 0–90 d after | 273 | 12.4% |
| 91–365 d after | 698 | 31.7% |
| More than 365 d after | 726 | 32.9% |

  - 1,480 projects have no approval date (838 are in the project file without a date, 642 are not in the file).
- **Own count, plan no later than 365 d after approval (n=1,478):** works 181/1,478 = 12.2% in 365 d and 394/1,419 = 27.8% in 730 d; goods 388/1,478 = 26.3% and 644/1,419 = 45.4%.
- **Own count, plan more than 365 d after approval (n=726):** works 88/709 = 12.4%; goods 201/709 = 28.3% (365 d).
- **Own count, by major sector (365 d):**

| Sector | Projects | Works | Goods |
|---|---|---|---|
| Transportation | 219 | 53 / 219 = 24.2% (lead 140 d) | 18.3% |
| Water, sanitation and waste | 193 | 41 / 193 = 21.2% (lead 168 d) | 21.2% |
| Energy | 258 | 13.2% | 19.0% |
| Industry and trade | 170 | 11.2% | 20.7% |
| Public administration | 335 | 9.9% | 23.3% |
| Agriculture | 342 | 8.5% | 27.3% |
| Financial sector | 99 | 7.1% | 20.2% |
| Health | 218 | 15 / 218 = 6.9% | 67 / 218 = 30.7% (lead 158 d) |
| Education | 268 | 12 / 268 = 4.5% | 71 / 268 = 26.5% |
| Social protection | 226 | 4.9% | 27.0% |
| ICT | 184 | 3.3% | 24.5% |
| No sector in the project file | 1,172 | 76 / 817 = 9.3% | 177 / 817 = 21.7% |

- **Own count, by year of first plan (365 d, works / goods):** 2016 11.0% / 14.3%; 2019 10.2% / 22.2%; 2022 8.9% / 29.6%; 2023 10.6% / 31.8%; 2024 12.4% / 26.6%; 2025 29/266 = 10.9% / 71/266 = 26.7%.
- **Reading:** useful only for transport and water works (about one in four to five within a year). The value of a plan is in its lines, not in its existence.

### Signal 5: agreements and appraisal documents that name the object (cohort)
- **Verdict:** not benched (`w4df-wb-agreement-object-cohort`); a hand-judged cohort. It tells what will be bought, years ahead, not when.
- **Frame:** 514 projects approved 2015-01-01 to 2021-12-31, first major sector health, education, transport or water, investment project financing, not additional financing, with at least one legal agreement or appraisal document listed.
- **Sample:** 150 drawn with Python `random.Random(20261128).sample` from the frame sorted by project ID. Education 42, health 37, water 36, transport 35.
- **Documents read:** per project the two earliest legal agreements and the earliest appraisal document (325 listed, 324 fetched).
- **Rule for "specific":** the text says the project will build, rehabilitate, extend, equip or buy either
  - a structure identified by a proper name (a named road section, plant, dam, station, college), or
  - an equipment item from a fixed list (angiography, X-ray machines, CT, MRI, incinerators, cold chain equipment, GeneXpert or PCR machines, ambulances, SCADA, weigh bridges, buses, rolling stock).
  - Not counted: a name only in an acronym list, design-only work, or an object financed by another lender.
- **Followed:** a later works or goods notice of the same project on the World Bank list that names the same object (shared rare word plus project ID). 128 of the 150 projects have any notice on the list.
- **Method:** a script proposed candidates in 103 projects; I read each passage and the project's notices by hand.

| Count | Result |
|---|---|
| Projects | 150 |
| Name a specific object | 65 = 43.3% |
| of those, followed by a notice naming it | 30 = 46.2% |
| Structures by proper name: named / followed | 39 / 25 = 64.1% |
| Listed equipment items: named / followed | 26 / 5 = 19.2% |
| Named, project has at least one notice on the list: named / followed | 54 / 30 = 55.6% |

- **By sector (projects / named / followed):** transport 35 / 22 / 12; water 36 / 21 / 10; health 37 / 18 / 6; education 42 / 4 / 2.
- **Date basis:** the document's disclosure date, or the upload stamp in its id when that is later. 15 cohort bundles (5 hits, 10 misses) were re-dated, mostly to the July 2016 archive stamp, which understates their lead. No hit was lost.
- **Lead (30 hits):** median 1,236.5 d; quartiles 614.5 and 1,535.5 d; minimum 45 d; maximum 1,789 d. Two are under a year; 17 are over three years.
- **Signal document:** appraisal document 21 (median lead 1,141 d); legal agreement 9 (eight financing agreements, median 1,152 d, and one loan agreement, 1,513 d). Notices: 25 works, 5 goods.
- **Worked cases** (exact quotes, line breaks removed):
  1. **Mozambique, Water and Sanitation Infrastructure Administration (project P161777).**
     - Saw: appraisal document of 2019-05-26 (`documents.worldbank.org/curated/en/556331558836037864`): "Priority sewerage works for Maputo, including the (i) rehabilitation and expansion of the Infulene Wastewater Treatment Plant (WWTP)".
     - Happened: notice OP00094938 of 2020-08-24: "Infulene Wastewater Treatment Plant Detailed Design and Construction". Lead 456 d.
  2. **Tonga, Ministry of Infrastructure (P176208).**
     - Saw: financing agreement of 2022-02-01 (`.../802171643727032855`): "Carrying out of a detailed design and resurfacing of the runway at the Kaufana Airport in 'Eua".
     - Happened: notice OP00313144 of 2024-09-30: "Resurfacing of Kaufana Airport, 'Eua". Lead 972 d.
  3. **Uzbekistan, Project Implementation Bureau "Emergency Services Project" (P159544).**
     - Saw: appraisal document of 2018-04-28 (`.../155621524880909139`): "(1) Procurement of Computer Scanners and Angiography Systems; (2) Procurement of X‐Ray and Ultrasound machines".
     - Happened: notice OP00184281 of 2022-06-17: "Procurement of angiography system". Lead 1,511 d.
- **Misses kept:** 35 bundles (signal side only), for example the Pagla Sewage Treatment Plant in Bangladesh, the Peshawar–Torkham Expressway in Pakistan and cold chain equipment in six health projects.
  - 11 of the 35 are projects with no notice at all on the list.
  - One (India, Hamirpur–Rath road) had its tenders before the document.
- **Caveats:**
  - One reader made the judgments.
  - Two hits are borderline: Madagascar incinerators (the passage may describe a waste measure), and a Uganda road that is also named in the project title.
  - Three projects were moved to "not named" after reading: Albania (name only in an acronym list), Malawi (dam financed by another lender), Western Balkans (design only).
- **Earlier hand-picked set** (`w4df-wb-agreement-names-object`, not benched): 30 strict pairs in 22 countries, median lead 1,514 d, minimum 226 d, maximum 2,484 d. Kept as examples, not as a rate. One pair was removed after the audit (W4DFP0705: the tender was for hotel management services, not works or goods). Ten were re-dated to the id stamp.

### Worked cases for the plan signals (saw / predicted / happened)
1. **Burundi, Ministry of Health and Fight against Aids.**
   - Saw: plan disclosed 2024-11-29 (`documents.worldbank.org/curated/en/099112924023038725`) with new line BI-MOH-462813-GO-RFB, an MRI machine, Open-International, estimate USD 3.2M, planned notice 2024-12-21.
   - Predicted: invitation for bids with that reference by 2025-11-29.
   - Happened: notice OP00339293 on 2025-02-13, 76 d later.
2. **Philippines, Department of Public Works and Highways.**
   - Saw: plan of 2024-01-02 (`.../099010124213016793`) with new line PH-DPWH-400261-CW-RFB, a pumping station, estimate USD 9.1M, planned notice 2024-02-02.
   - Happened: notice OP00285933 on 2024-04-23, 112 d later and 81 d after the planned date.
3. **Rwanda, Rwanda Biomedical Center.**
   - Saw: plan of 2026-05-11 (`.../099051126061022545`) with new line RW-RBC-549626-GO-RFB, ambulances, Open-International, USD 12.0M, planned notice 2026-05-13. This is a goods line; ambulances are vehicles and are no longer counted as medical.
   - Happened: notice OP00482046 on 2026-11-19, 192 d later.
4. **Ethiopia, under review.**
   - Saw: plan of 2026-03-19 (`.../099031926112510198`) with ET-EEP-533130-GO-RFB, transformers and bay equipment, USD 57.5M, turning Under Review.
   - Happened: notice OP00439432 on 2026-04-22, 34 d later.
5. **Pakistan, cancelled then back.**
   - Saw: plan of 2026-07-31 (`.../099073126030089779`) with PK-KP-C&W-525850-CW-RFB, Package-5 District Complex at Khar, cancelled after notice OP00415859 of 2025-12-16. A new line 565326 "Re-Bidding - Package-5" appears in the same version.
   - Happened: notice OP00460110 on 2026-08-01.

The id stamps of these five plan documents agree with the dates given (none is later).

### What a supplier does
- Poll the plan feed daily and diff each new version against the last.
- For each new Pending line under Request for Bids in your category, note the buyer agency (on the plan header), the estimate, the market approach and the planned notice date.
- Add the usual slip to the planned date: +20 d for works and +36 d for goods overall, +54 to +58 d for Open-International.
- Use the 2–3 months (Open-International) to find a local partner, check the qualification criteria of the buyer's earlier tenders, and register on the buyer's portal.
- Treat "Under Review" as "tender in about 5 weeks".
- Treat a planned date pushed more than 60 days out as "stand down".
- When a line is cancelled after its notice, watch the project for a new number.
- Limited and Direct lines will not be advertised, so do not wait for them.
- For medical and laboratory lines, read the object itself. One in three lines picked by health words was IT, a vehicle or a veterinary purchase.
- For named works (a road section, a treatment plant), read the appraisal document at approval: two in three get a tender naming them, a median three years later. Then watch that project's plan for the line.
- Do not act on a project's first plan as such; act on its lines.

### Who else sees it
- Anyone can: the plans are public. But they are PDF tables per agency with no feed of lines.
- Aggregators such as dgMarket and DevelopmentAid list the notices, not the plan lines.
- The World Bank's own text versions of plans have been unusable since May 2026.
- Low competition for the signal itself; high for the notice once it is published.

### Evidence and files
- **Bundles:** `/bulk3/runs/prompthack-viran/evidence/<signal_id>/<case_id>/`, 592 in total (401 hits, 167 misses, 24 open), recounted from disk, all valid.

| Signal | Hits | Misses | Open |
|---|---|---|---|
| works-rfb-all, works-rfb, works-rfb-int, goods-rfb, goods-rfb-int, under-review, date-moved-near (each) | 32 | 12 | 3 |
| medlab-goods-rfb | 30 | 12 | 3 |
| first-plan-goods | 30 | 12 | 0 |
| cancelled-then-back | 29 | 12 | 0 |
| cancelled-then-back-works | 28 | 12 | 0 |
| agreement-object-cohort | 30 | 35 | 0 |
| agreement-names-object | 30 | 0 | 0 |

  - `first-plan-works` (PARTIAL) has no bundles.
  - 27 bundles were moved out after the audit and are kept in `out/removed_bundles/`: 23 medical, 3 hits whose tender is not after the corrected signal date (W4DFP0920, W4DFP1309, W4DFP1323), and W4DFP0705. I did not top up the two cancelled signals.
  - 31 bundles carry a corrected signal date (19 hits, 12 misses); the old date is kept in `date_before_fix`.
  - **Names:** e-mail addresses and personal names were removed from the saved texts. The patterns are names after titles (Mr, Ms, Dr, Dra, Eng, Ing, Arq, Lic, Abog, Sr, Sra and others) and the rest of lines starting Attention, Atención, Atenção, Contact, Contacto, Name, or "Bidders should contact". The widened run changed 47 of 598 bundles. The seven files the audit named are clean. In about 12 notice texts an early repeat-run fault cut extra text after the attention label; the quotes are intact.
- **Pairs:** `/bulk2/runs/prompthack-viran/work/w4-devfinance/wb-plans/pairs.csv` (same file in `/bulk3/runs/prompthack-viran/w4-devfinance/wb-plans/`): 401 strict pairs, one per hit bundle, 18 columns, 102 countries, case IDs `W4DFP…`. 341 are plan-signal rows and 60 are agreement rows.
  - **`is_medtech_or_instrument`** is set per object: `y` for a medical device, equipment, furniture or supply, or a laboratory instrument or consumable of any field; `n` for everything else, including medicines only. 40 rows carry `y` (medical signal 27, agreement families 7, other plan signals 6). I read every `y` row and every `n` row with a medical word.
  - The two cohort hits the audit missed (W4DFP1003, W4DFP1028) were left out because the same document and notice were already a row of the other agreement family. They are now rows, with a note.
  - No row has a signal date earlier than the upload stamp of its document id, and none has a tender on or before the signal date.
  - Notes no longer say "est USD 0.0"; they say the plan gives no estimate.
- **Short leads:** 29 of the 401 rows lead by under 7 days (9 of them by one day) and 112 by under 30 days.

| Family | Rows | Under 7 d | Under 30 d |
|---|---|---|---|
| works-rfb-all | 32 | 5 | 10 |
| works-rfb | 32 | 5 | 14 |
| works-rfb-int | 32 | 1 | 6 |
| goods-rfb | 32 | 2 | 11 |
| goods-rfb-int | 32 | 0 | 4 |
| medlab-goods-rfb | 30 | 2 | 8 |
| under-review | 32 | 2 | 19 |
| date-moved-near | 32 | 4 | 12 |
| cancelled-then-back | 29 | 1 | 10 |
| cancelled-then-back-works | 28 | 6 | 16 |
| first-plan-goods | 30 | 1 | 2 |
| agreement-object-cohort | 30 | 0 | 0 |
| agreement-names-object | 30 | 0 | 0 |

- **Signal files:** `/home/ubuntu/work/prompthack-viran/hackathon/lab/signals/w4/w4df-wbplan-*.json`, 12 files with every signal, hits and misses.
- **Cards:** `/home/ubuntu/work/prompthack-viran/hackathon/lab/cards/w4/w4df-wbplan-*.json|md`; copy and one-line summary in `/bulk2/runs/prompthack-viran/work/w4-devfinance/wb-plans/out/cards_v6/SUMMARY.txt` (the phase 2 cards are in `out/cards_v5/`).
- **Tables:** in `/bulk2/runs/prompthack-viran/work/w4-devfinance/wb-plans/out/`: `stats_v2.txt`, `medlab_v2.txt`, `diff_recount_v2.txt`, `first_plan_v2.log`, `signals.csv`, `medlab_sample150_judged.json`, `agrc_sample.json`, `agrc_judged.json`. The tables before the date correction are in `out/pre_datefix/`.
- **Handoff and ideas:** `NOTES.md` and `IDEAS.md` in `/bulk3/runs/prompthack-viran/w4-devfinance/wb-plans/`.

### Open issues
- 184 plan documents failed to download and were not retried.
- About 115 of my works hits use notices that are not in the lane's notice list; this is the gap between card and own count.
- National-market lines mostly go to national portals, which are not joined here.
- The medical classifier is about nine in ten right out of sample, not perfect; the card was benched on its output as it stood, including the thermal camera and virtual-reality patterns found afterwards.
- For documents older than July 2016 the id stamp is the archive migration day, so the true first publication day is not shown by the id; I use the later day.
- Short leads: under-review and cancelled-works pairs lead by under 30 days in more than half the rows.
- The agreement cohort is hand-judged by one reader and is not benched.
- 1,480 of the 3,684 first-plan projects have no board approval date, so the approval timing covers 2,204.

### Open predictions from World Bank procurement plans, as of 27 Nov 2026

**What the list is.** Every plan line that fired one of the PROVEN plan signals since 2023, has no notice yet, and whose window is still open. A line is listed only if it is still Pending or Under Review in the latest plan of its project and agency. Limited and Direct lines are left out. A line that fired two signals has two rows. The list was rebuilt in phase 5 on the corrected dates and the cleaned medical classifier.

- Full list: `/bulk3/runs/prompthack-viran/w4-devfinance/open_predictions_wbplan.csv`
- Medical and laboratory only: `/bulk3/runs/prompthack-viran/w4-devfinance/open_predictions_wbplan_medlab.csv`

**Size.** 1,686 rows, 1,509 unique lines, 95 countries, 416 projects, 497 buyer organisations. The estimates sum to USD 2,823,890,405 over the 1,402 lines that carry one.

**Expected date.** This is the planned notice date plus the measured median slip. For cancelled lines it is the cancel date plus the median lead of the card: 92 days for works, 64 days for the rest.

| Category | All | Open international | Open national |
|---|---|---|---|
| Works | +20 d | +54 d | +18 d |
| Goods | +36 d | +58 d | +31 d |

- 490 rows have an expected date from 28 Nov 2026 on.
- 1,186 rows have an expected date already in the past; the line is late but still Pending.
- 10 rows have no expected date.
- 351 unique lines are expected within the next 90 days.
- 546 unique lines fired in the last 90 days.

**Rows by signal**

| Signal | Rows | Fired in last 90 d | Card hit rate |
|---|---|---|---|
| w4df-wbplan-goods-rfb | 513 | 225 | 40.1% in 365 d |
| w4df-wbplan-works-rfb | 427 | 129 | 37.4% in 365 d (43.0% from USD 1M) |
| w4df-wbplan-cancelled-then-back | 281 | 64 | 11.5% in 365 d |
| w4df-wbplan-cancelled-then-back-works | 107 | 23 | 14.8% in 365 d |
| w4df-wbplan-date-moved-near | 94 | 38 | 35.8% in 180 d |
| w4df-wbplan-goods-rfb-int | 90 | 40 | 50.2% in 365 d |
| w4df-wbplan-medlab-goods-rfb | 80 | 41 | 31.1% in 365 d |
| w4df-wbplan-works-rfb-int | 68 | 32 | 47.1% in 365 d |
| w4df-wbplan-under-review | 26 | 23 | 58.3% in 180 d |

Of the 388 cancelled rows, 37 already have a new line in the plan. The other 351 expect a re-tender under a reference that is not in the plan yet.

**By sector**

| Sector | Rows | Unique lines | Estimate, USD |
|---|---|---|---|
| Construction | 636 | 593 | 1,048,982,099 |
| Other | 571 | 488 | 889,864,708 |
| IT | 220 | 196 | 293,111,947 |
| Energy | 79 | 68 | 194,304,645 |
| Transport | 73 | 68 | 64,452,413 |
| Laboratory | 63 | 56 | 218,542,114 |
| Medical | 44 | 40 | 114,632,479 |

**Under Review now.** 31 unique lines (63 rows) are Under Review in the latest plan. Four of them are medical or laboratory.

**Medical and laboratory.** 96 unique lines (107 rows) in 31 countries: 40 medical and 56 laboratory. I read all 96 descriptions; each names a medical or laboratory object. Ambulances and other vehicles are no longer on this list.

- **Total estimate:** USD 333,174,593 over the 92 lines with an estimate.
- **By kind:** 82 equipment, 14 consumables or drugs. Equipment carries USD 313,663,941.
- **Rows by signal:** medlab-goods-rfb 80, date-moved-near 13, cancelled-then-back 10, under-review 4.
- **Market approach:** 21 lines are open international.
- **Freshness:** 46 lines fired in the last 90 days.
- **Top countries by lines:** Indonesia 18, Rwanda 11, Mozambique 10, India 6, Burkina Faso 6, Eastern and Southern Africa (regional) 6.
- **Sector cleaning:** laboratories that are not medical (soil, seed, water quality, school, veterinary) stay under laboratory.

**The 10 largest open medical or laboratory lines**

| # | Country | Agency | Object (reference) | Estimate, USD | Expected notice |
|---|---|---|---|---|---|
| 1 | Indonesia | Directorate General of Public Health, Ministry of Health | Respiratory diagnostic equipment, 4 lots: CO analyzers and spirometers (ID-PMU SOPHI-554181-GO-RFB) | 40,958,682 | 2026-09-01, late |
| 2 | Ethiopia | Ministry of Health | Diagnostic and operating room equipment (ET-MOH-537671-GO-RFB) | 23,454,928 | 2026-07-30, late |
| 3 | Indonesia | Directorate General of Public Health, Ministry of Health | Laboratory supporting devices 2: fume hoods, microwave digesters, dehumidifiers (ID-PMU INPULS-569334-GO-RFB) | 22,722,532 | 2026-09-27, late, Under Review |
| 4 | Indonesia | Directorate General of Public Health, Ministry of Health | Storage equipment: freezers, laboratory refrigerators, reagent cabinets (ID-PMU INPULS-573191-GO-RFB) | 17,900,309 | 2026-12-05 |
| 5 | Indonesia | Directorate General of Public Health, Ministry of Health | Molecular laboratory support equipment: refrigerated centrifuges (ID-PMU INPULS-576437-GO-RFB) | 17,202,565 | 2026-12-05 |
| 6 | Indonesia | Directorate General of Public Health, Ministry of Health | Clinical pathology 2: flow cytometers, hematology and chemistry analyzers (ID-PMU INPULS-569333-GO-RFB) | 17,129,147 | 2026-12-05 |
| 7 | Indonesia | Directorate General of Health Services, Ministry of Health | Diagnostic laboratory equipment and neurosurgery microscopes (ID-PMU SIHREN-578443-GO-RFB) | 14,614,258 | 2026-12-10 |
| 8 | Indonesia | Directorate General of Public Health, Ministry of Health | Temperature monitoring system for laboratory equipment (ID-PMU INPULS-526023-GO-RFB) | 9,609,375 | 2026-02-07, late |
| 9 | Indonesia | Directorate General of Health Services, Ministry of Health | Patient monitors (neonatal and pediatric) and holmium units, 2 lots (ID-PMU SIHREN-563786-GO-RFB) | 9,600,385 | 2026-10-04, late, Under Review |
| 10 | Rwanda | Rwanda Biomedical Center, Ministry of Health | Operating room, surgical towers, neonatal and maternity equipment (RW-RBC-574965-GO-RFB) | 9,034,077 | 2027-01-23 |

Lines 1, 2 and 10 are open international; the other seven are open national.

The next lines are:
- Indonesia, Directorate General of Public Health, Ministry of Health: 4,616 infusion pumps (ID-PMU SOPHI-513295-GO-RFB), USD 8,061,267, expected 2026-10-15 and now late, Under Review, open national.
- Burkina Faso, Strengthening Health System Performance and Resilience Project: medical equipment for a neurosurgery centre (BF-PRPRSS-571372-GO-RFB), USD 7,978,723, expected 2026-12-04, open international.
- Pakistan, Sindh Integrated Health and Population Project: medical, biomedical and surgical equipment, phase 2 (PK-SIHPP-582540-GO-RFB), USD 7,831,984, expected 2027-01-28, open international.
- Ethiopia, Ministry of Health, under a regional project: two lines for laboratory equipment for the National Reference Laboratory (ET-MOH-561735-GO-RFB and ET-MOH-556257-GO-RFB), USD 7,300,000 each, expected in October 2026 and now late, open international.

**Back-test in one line.** Had the same list been cut on 2025-11-27, it would have held 1,889 unique lines (2,254 rows), and 387 of them (20.5%) got a notice by 2026-11-27; this does not match the card rates.

The reason is that the card measures from the day a signal fires, while the list holds lines that have already waited without a notice. Lines that fired in the 90 days before the cut come close to the card rates; older lines fall well below.

| Signal | Card rate | All on the list | Fired up to 90 d before cut | Older |
|---|---|---|---|---|
| under-review | 58.3% | 14/30 = 46.7% | 11/25 = 44.0% | 3/5 |
| works-rfb-int | 47.1% | 32/84 = 38.1% | 16/37 = 43.2% | 16/47 = 34.0% |
| goods-rfb-int | 50.2% | 43/122 = 35.2% | 27/56 = 48.2% | 16/66 = 24.2% |
| date-moved-near | 35.8% | 45/139 = 32.4% | 34/103 = 33.0% | 11/36 = 30.6% |
| works-rfb | 37.4% | 153/588 = 26.0% | 74/240 = 30.8% | 79/348 = 22.7% |
| goods-rfb | 40.1% | 115/580 = 19.8% | 69/228 = 30.3% | 46/352 = 13.1% |
| medlab-goods-rfb | 31.1% | 17/133 = 12.8% | 9/40 = 22.5% | 8/93 = 8.6% |
| cancelled-then-back | 11.5% | 11/321 = 3.4% | 6/57 = 10.5% | 5/264 = 1.9% |
| cancelled-then-back-works | 14.8% | 3/257 = 1.2% | 2/32 = 6.2% | 1/225 = 0.4% |

- Without the cancelled rows, 373 of 1,583 unique lines (23.6%) got a notice.
- Of the 387 lines with a notice, 306 got it inside their own window.
- Medical and laboratory lines on that list: 17 of 144 (11.8%).

**How to use the list.** Sort by `backtest_hit_rate`, not by the card rate. That column gives each row the back-test rate for its signal and age (fired up to 90 days ago, or older).

- **Work first:** lines that fired in the last 90 days on the open-international, Under Review and date-moved signals; these ran at 33% to 48% in the back-test.
- **Medical and laboratory:** fresh lines ran at 22.5% in the back-test, older ones at 8.6%. The large Indonesian packages are the weak spot: Indonesia's medical and laboratory lines reached the World Bank list in 4 of 56 cases.
- **Low priority:** cancelled lines older than 90 days; these ran at 2% or less.

## Hand read of the PROVEN cards

**How the numbers were made**
- "Card lift" is the lift printed on the card.
- "Signal period" lift draws random days only from the card's first signal date on. This isolates check (a).
- "Plan life" lift draws random days between the project's first and last plan document, at project level. This is the fair baseline for check (b). The range is by project, 1,000 re-draws.

**Check (a), the three tender files**

| Tender file | Rows | Starts | Thin early rows | Rows before the first line signal (Jan 2023) |
|---|---|---|---|---|
| Goods | 18,280 | 2011-01 | 1 in 2011, 1 in 2012, 46 in 2013 | 8,757 (47.9%) |
| Works | 16,562 | 2011-03 | 3 in 2011, 0 in 2012, 15 in 2013 | 8,381 (50.6%) |
| All notices | 46,431 | 2005-08 | none; 15 in 2005, then rising | 26,706 (57.5%) |

- The few stray early rows are not the problem. The problem is that 80 to 86% of the random-day span lies before the first signal.
- The line rules only exist from January 2023, so those early days are close to empty for the signal projects.
- For first-plan-goods the first signal is 2016-01-24: 516 rows (2.8%) and 34% of the span lie before it.

**Check (b), first sighting**
- All eight line rules are first-sighting rules. A plan reference cannot appear in a notice before the line exists. The card's "code not seen before the signal" check is therefore empty by construction.
- The two cancelled cards promise a new reference, which is also new by construction.
- First-plan-goods is a first-sighting rule at project level.

| Card | Read | Hold | Check (a): baseline, whole file vs signal period | Check (b): plan-life baseline vs at signal | Recommendation |
|---|---|---|---|---|---|
| works-rfb | 20 | 19 | 12.1% vs 55.0% (17,493/32,506 draws). Card lift 5.42, signal period 1.43 | 56.1% (21,932/40,304) vs 80.0%. Lift 1.43 (1.29–1.60, 407 projects) | PARTIAL |
| works-rfb-int | 20 | 18 | 9.4% vs 46.3% (1,923/4,220). Card lift 6.82, signal period 1.67 | 48.3% (2,188/4,680) vs 78.6%. Lift 1.63 (1.45–1.90, 167 projects) | Holds, lift restated to about 1.6 |
| goods-rfb | 20 | 20 | 13.6% vs 54.6% (26,368/49,605). Card lift 5.32, signal period 1.45 | 65.7% (37,858/59,436) vs 79.8%. Lift 1.21 (1.16–1.26, 721 projects) | PARTIAL |
| goods-rfb-int | 20 | 20 | 12.2% vs 54.5% (5,183/9,737). Card lift 7.23, signal period 1.64 | 68.2% (7,061/10,720) vs 90.1%. Lift 1.32 (1.24–1.43, 314 projects) | PARTIAL |
| medlab-goods-rfb | 20 | 19 | 12.9% vs 48.1% (2,645/5,662). Card lift 5.56, signal period 1.61 | 64.8% (4,085/6,525) vs 78.2%. Lift 1.21 (1.10–1.33, 158 projects) | PARTIAL |
| under-review | 20 | 17 | 10.4% vs 54.0% (4,736/8,741). Card lift 8.22, signal period 1.68 | 59.9% (5,176/8,736) vs 90.9%. Lift 1.52 (1.40–1.67, 240 projects) | Holds narrowly, lift restated to 1.5 |
| date-moved-near | 20 | 17 | 9.7% vs 47.3% (9,787/20,754). Card lift 7.27, signal period 1.58 | 52.3% (11,003/21,251) vs 74.7%. Lift 1.43 (1.30–1.57, 355 projects) | PARTIAL |
| cancelled-then-back | 20 | 17 | 20.5% vs 73.4% (11,988/16,504). Card lift 4.11, signal period 1.15 | 83.0% (21,115/25,918) vs 84.7%. Lift 1.02 (0.96–1.07, 350 projects) | PARTIAL |
| cancelled-then-back-works | 20 | 14 | 29.7% vs 69.9% (4,759/6,824). Card lift 2.69, signal period 1.12 | 77.5% (8,768/11,499) vs 78.3%. Lift 1.01 (0.94–1.16, 135 projects) | DEAD as a separate card |
| first-plan-goods | 20 | 19 | 7.1% vs 11.3% (6,071/53,705). Card lift 2.15, signal period 2.07 | 34.1% (12,742/36,063) vs 25.0%. Lift 0.73 (0.69–0.79, 2,658 projects) | DEAD |

**Reasons, one per card**
- **works-rfb:** 19 of 20 hold and the reference match is exact. The fair lift is 1.43, under the 1.5 bar.
- **works-rfb-int:** 18 of 20 hold. The fair lift is 1.63 on 430 events, with the lower end at 1.45.
- **goods-rfb:** 20 of 20 hold. The fair lift is only 1.21, because goods projects tender all the time (65.7% on a random plan-life day).
- **goods-rfb-int:** 20 of 20 hold. The fair lift is 1.32.
- **medlab-goods-rfb:** 19 of 20 hold and all 20 objects are medical or laboratory. The fair lift is 1.21, with the lower end at 1.10.
- **under-review:** 17 of 20 hold; the 3 failures are all date or re-advertisement cases. The fair lift is 1.52, with the lower end at 1.40.
- **date-moved-near:** 17 of 20 hold. The fair lift is 1.43.
- **cancelled-then-back:** 17 of 20 hold; 3 are a different purchase.
  - At project level the lift is 1.02, because these projects tender all the time.
  - At line level the effect is real: 233 of 2,030 cancelled lines (11.5%) get a near-identical new call, against 86 of 3,767 signed lines (2.3%).
  - The 233 hits are only 156 distinct tenders. Counted once per line it is 153 of 1,007 (15.2%).
- **cancelled-then-back-works:** 14 of 20 hold; 5 are a different purchase and 1 shows the old call's text.
  - The 14 holds are 11 distinct tenders, and the 128 hits are 76 distinct tenders.
  - Project-level lift is 1.01. At line level it is 128 of 866 (14.8%) against 56 of 1,904 signed works lines (2.9%).
  - It is a subset of cancelled-then-back, so fold it into that card.
- **first-plan-goods:** 19 of 20 hold on the page, but 3 of the 19 are requests for quotations (185 of all 777 hits are).
  - The rule fails the fair test. Projects with no goods call yet get one within 365 days in 40.2% of random later days (24,431/60,780 draws, 3,039 projects), against 22.7% (691/3,039) at the first plan.
  - 50 projects already had a goods notice on or before their "first plan" date.
  - 369 "first plans" came more than 2 years after project approval.

**One date problem across all cards**
- The World Bank notice date is the date of the record's latest publication. It is not always the day the call opened.
- Some records hold a call issued on or before the plan was published, an extension, or a re-advertisement.
- On the cancelled cards some records hold the text of the earlier cancelled call.
- The table below counts hits whose record is dated within 3 days of its own deadline. For those, the call opened earlier than the date used.
- Hits with a lead of 7 days or less are suspect for the same reason.

| Card | Hits | Record within 3 days of deadline | Of those, signal under 30 days before | Lead of 7 days or less |
|---|---|---|---|---|
| works-rfb | 1,399 | 214 | 40 | 182 |
| works-rfb-int | 224 | 9 | 0 | 13 |
| goods-rfb | 2,317 | 247 | 48 | 240 |
| goods-rfb-int | 555 | 12 | 1 | 39 |
| medlab-goods-rfb | 200 | 21 | 6 | 34 |
| under-review | 344 | 15 | 7 | 46 |
| date-moved-near | 508 | 34 | 10 | 92 |
| cancelled-then-back | 233 | 30 | 6 | 28 |
| cancelled-then-back-works | 128 | 21 | 6 | 16 |
| first-plan-goods | 777 | 122 | 12 | 25 |

My rebuilt hit counts equal the cards except goods-rfb (2,317 against 2,321) and medlab (200 against 201); I did not find the cause of these small gaps.

**Failures by id (20 of 200)**
- **works-rfb (1)**
  - ET-MOH-480628-CW-RFB (OP00349454): the notice says it was issued 14 March 2025; the signal is 2025-03-17.
- **works-rfb-int (2)**
  - SO-MOEWR-522988-CW-RFB (OP00421735): the text is only an amendment (deadline extension); the first call date is not shown.
  - PK-PEDO-344261-CW-RFB (OP00230338): a re-bid of an earlier call.
- **medlab-goods-rfb (1)**
  - CI-PDC2V-438750-GO-RFB (OP00303252): the text is the call issued 22 April 2024 under another reference (401471); the signal is 2024-07-18.
- **under-review (3)**
  - NG-EKITI L-PRES-529864-CW-RFB (OP00445125): a re-advertisement under a new reference (547248); the first advert date is not shown.
  - PK-PSHD-497436-GO-RFB (OP00376056): the call was in the press on 27 Aug 2025 and bids were due 9 then 14 Oct 2025; the signal is 2025-10-21.
  - IN-RSHA-462440-CW-RFB (OP00343184): the notice is dated 16 Dec 2024; the signal is 2025-01-08.
- **date-moved-near (3)**
  - SX-NRPB-360385-NC-RFQ (OP00300938): a request for quotations, not a request for bids.
  - MR-WARDIP-MR-489196-NC-RFB (OP00374587): an archive version; offers were due 28 May 2025; the signal is 2025-08-11.
  - KE-KIHBT-357249-GO-RFB (OP00277974): the advert "cancels and replaces" one of 6 Feb 2024; the signal is 2024-02-27.
- **cancelled-then-back (3, all a different purchase)**
  - PK-BOR PUNJAB-446992-NC-RFB (OP00315940): Package XII was cancelled, Package VII was called.
  - IN-PWD (R & B)-461346-CW-RFB (OP00353451): another block and division.
  - IN-PWD (R & B)-510279-CW-RFB (OP00376903): group I was cancelled, group II was called.
- **cancelled-then-back-works (6)**
  - TD-PROLAC-360881-CW-RFB (OP00229227): the text is the 2022 call (bids due 27 Sept 2022); the signal is 2023-05-12.
  - IN-PWD (R & B)-510279-CW-RFB (OP00376903), drawn 3 times (signals 2025-04-04, 2025-04-05, 2025-08-26): group I was cancelled, group II was called.
  - IN-PWD (R & B)-526277-CW-RFB (OP00422800): another block and division.
  - IN-IWAI-449811-CW-RFB (OP00311965): West Bengal instead of Bihar.
- **first-plan-goods (1)**
  - P160223 (OP00065626): documents were on sale from 17 Jan 2019; the signal is 2019-01-30.

Four hits hold but with a shorter lead than recorded, because the record date is an extension or addendum:
- OP00328621: 44 days, not 87.
- OP00372416: 18 days, not 60.
- SO-MOF-374369 and NG-KEBBI STATE ACRESAL-503081: revised notices.

**What I removed**
I read all 341 hit bundles of the plan cards against the same failure kinds, and moved 35 to `out/removed_bundles/`. Each is logged with its reason in the rejected list.

| Reason | Count | Case ids |
|---|---|---|
| Call text dated on or before the signal, or the text of the earlier call | 16 | W4DFP0902, 0913, 1308, 1321, 1322, 1324, 1325, 1327, 0312, 0500, 0800, 0831, 0102 (issued on the signal day itself), 0117, 0124, 0015 |
| Cannot show the call came after the signal (record dated at its own deadline, text old or empty) | 5 | W4DFP0929, 1317, 1302, 0328, 0026 |
| Different purchase | 2 | W4DFP0922, 1304 |
| Not a first call (re-advertisement, re-bid, re-tender, amendment only, system re-entry) | 6 | W4DFP0900, 0923, 0526, 0118, 0206, 0213 |
| Wrong class | 6 | Requests for quotations: W4DFP0315, 0317. Invitations for prequalification: W4DFP0319, 0205, 0216, 0222 |

- **By card:** cancelled-then-back 6, cancelled-then-back-works 9, goods-rfb 5, medlab-goods-rfb 2, under-review 2, works-rfb 4, works-rfb-all 2, works-rfb-int 5.
- **Sample failures with a bundle:** four of the failed sample tenders had one (W4DFP0118, 0206, 0922, 1304). All four are among the 35.
- **Evidence before and after:** 592 bundles (401 hits) before; 557 bundles (366 hits, 167 misses, 24 open) after. All 557 pass validation.
- **`pairs.csv`:** 401 rows before, 366 after, in both sub-lane directories. The 401-row copy is kept as `out/handread/pairs_before_phase6.csv`.
- **Hit rows left per card:** works-rfb 28, works-rfb-int 27, works-rfb-all 30, goods-rfb 27, goods-rfb-int 32, medlab 28, under-review 30, date-moved-near 32, cancelled-then-back 23, cancelled-then-back-works 19, first-plan-goods 30. The two agreement signals keep 30 each.

**Kept, with a note**
- 6 first-plan-goods bundles are requests for quotations (W4DFP1201, 1204, 1205, 1206, 1212, 1229). That rule works at project level, so I kept them.
- 9 bundles have an empty or very short notice text and could not be read (W4DFP1326, 1329, 0852, 1202, 0331, 0101, 0106, 0029, 0032).
- W4DFP0002 holds, but its call was issued 14 Nov 2025, so the true lead is 93 days, not the 272 in the bundle.
- No prequalification notice is among the card hits (0 of 6,685). The four removed ones were only in bundles.

**Personal names in saved notice texts**
- I found five signatory names in saved notice texts and removed them (2 live bundles, 3 removed copies).
- The pattern scrub does not catch every signature block, so other saved notice texts may still carry a signatory name.
- Screenshots of the notices are untouched.

Files are in `/bulk2/runs/prompthack-viran/work/w4-devfinance/wb-plans`:
- `scripts/h3.py` to `h20.py`
- `out/handread/sample.json`
- `out/handread/all_hits.json`
- `out/handread/fair_baselines2.json`
- `out/removed_bundles/`
- `pairs.csv`
- `NOTES.md`

## EBRD, EIB, Nordic Investment Bank, Council of Europe Development Bank

## EBRD, EIB, NIB, CEB — project pipelines to tenders

All numbers are from the bench cards in `hackathon/lab/cards/w4/` or from my own scripts, named where used.

### 1. EBRD general procurement notice → first works or goods tender — KEEP (PROVEN)

- **Where public:** the EBRD client e-procurement portal, `https://ecepp.ebrd.com/delta/noticeSearchResults.html`. It is one open page listing all 4,166 notices with project number, type, client and date; no login, no stated open licence. The site blocks an IP after about 9 quick requests.
- **Rule:** if a client publishes its first general procurement notice for an EBRD project that lists works or goods, expect the first works or goods tender quoting that project number on the same portal within 365 days.
- **Signals issued:** 410 (every first notice since 2019-01-01 that lists works, goods or supply-and-install); 372 scoreable.
- **Followed by the tender in window:** 56% (210/372, interval 51-61%).
- **Baseline:** same organisations on random days 19% (lift 4.91); matched organisations 27% (lift 3.43); same time just before the signal 19%.
- **Median lead:** 50.5 days (middle half 12 to 127); 61% at least 30 days ahead; 32 hits (15%) inside 7 days.
- **Knob (how long we wait):** 180 d 48% (191/395); 365 d 56% (210/372); 730 d 73% (237/326).
- **Out of time:** 62% (162/260) before 2023-03-23, 43% (48/112) after; holds.

| Sector (730 d) | Hit | Median lead |
|---|---|---|
| Municipal infrastructure | 124/180 = 69% | 56 d |
| Transport | 47/58 = 81% | 87 d |
| Energy | 27/37 = 73% | 294 d |

- **By country (730 d):** Ukraine 28/35, Kyrgyz Republic 24/28, Serbia 19/24, Kazakhstan 15/24, Bosnia and Herzegovina 16/23, Tajikistan 20/21, Uzbekistan 8/19, Georgia 9/17, Jordan 13/15, North Macedonia 9/13, Montenegro 9/13, Moldova 7/11, Egypt 7/10, Türkiye 8/8.
- **The notice's own "estimated start date"** (all 410 pages read, 348 give one, a median 6 days after the notice):
  - The first works or goods tender came a median 113 days after that estimate (n=261, middle half 22 to 444).
  - 24 came on or before it, 97 within 90 days after, 81 more than a year late.
  - The phase 1 figure of 51 days came from 237 pages that were mostly pages of hits.
- **Worked cases:**
  - Hit, W4DFE1002: on 2019-03-28 the Mailuu-Suu water company (Kyrgyz Republic) published a notice for project 47608 listing goods and works. Predicted a works/goods tender by 2020-03-27. On 2019-05-11, 44 days later, "Supply of pumps & other water system equipment" appeared.
  - Hit, W4DFE1166 (pairs row): on 2021-02-19 a notice appeared for project 52199, Türkiye COVID-19 equipment. On 2021-05-27, 97 days later, "PP 3: COVID-19 Medical Equipment for Public Hospitals" appeared.
  - Miss, W4DFE1047: Karakol water company notice on 2019-09-09; the first works/goods tender came on 2022-05-11, 975 days later.
- **Bundles:** 124 (85 hits, 39 misses). Misses by notice year: 2019 8, 2020 6, 2021 7, 2022 6, 2023 6, 2024 4, 2025 2; 28 countries.
- **What a supplier does with it:** reads the notice, which lists the planned contracts; registers on the portal, finds a local partner and prepares references in the roughly 7 weeks before the call.
- **Who else sees it:** everyone who watches the portal or the aggregators that copy it. The signal is itself a notice on the procurement portal (the bench did not count it as one), so it is early notice of a tender already being prepared, not a hidden source.

### 1a. EBRD general procurement notice, one planned contract per line → the tender for that contract — KEEP as the "what exactly" layer (PROVEN, low hit rate)

- **Where public:** the same notice pages, `https://ecepp.ebrd.com/delta/viewNotice.html?displayNoticeId=<id>`.
- **Pages read:** all 410 first general notices since 2019-01-01 that list works or goods. The event list is complete for those pages.
  - 229 pages carry lines: 62 old-format bullet lists, 80 new-format lists, and 103 with a one-paragraph description that I took as one line.
  - 181 pages are running text with no lines.
  - 594 lines in all; 499 are works or goods lines on 220 pages; 95 are services lines, left out of the signal.
- **Rule:** if a general procurement notice names a works or goods contract on its own line, expect a tender with the same project number whose title names that contract within 365 days.
- **How a line is tied to a tender (my rule, the portal has no line numbers):**
  - Same project number.
  - Works/goods lines are compared only with works/goods tenders.
  - Shared title words are weighted by rarity across 1,753 tender titles (rare = in at most 35 titles).
  - Each tender goes only to its best line on the page.
- **Card (`w4df-ebrd-gpn-contract-line`):** 499 signals, 453 scoreable, 18% (80/453, interval 14-21%).
- **Baseline (organisation level):** random days 21%, lift 4.24 (3.55-5.07); matched organisations 26%, lift 3.52; same time just before 15%.
- **Median lead:** 67.5 days (middle half 16 to 145.5); 65% at least 30 days ahead; 12 hits (15%) inside 7 days.
- **Knob:** 180 d 14% (64/472); 365 d 18% (80/453); 730 d 23% (93/411, median lead 110 d in my script).
- **Out of time:** 19% (60/317) before 2021-07-16, 15% (20/136) after; holds.
- **Own breakdowns (730 d):**
  - By sector: municipal 51/236, transport 17/57, energy 3/31, not in the EBRD project list 18/77.
  - By country: Ukraine 25/92, Uzbekistan 2/54, Kyrgyz Republic 6/34, Kazakhstan 7/30, Bosnia and Herzegovina 11/27, Montenegro 2/18, Belarus 8/17, Bulgaria 2/16, Jordan 3/14, Moldova 2/13, Serbia 5/11, Romania 4/11.
  - By notice year: 2019 19/99, 2020 40/156, 2021 22/80, 2022 4/35, 2023 6/28, 2024 2/13.
  - By line type (365 d): list lines 62/365 = 17% (median lead 76 d); one-line descriptions 18/88 = 20% (19.5 d).
  - Per page: of 179 pages with a closed 730-day window, 72 had at least one line matched and 38 had all lines matched.
  - Services lines: 16/87 within 365 d.
- **How good the match is:** on 40 matched lines read by eye, about 37 were the same contract, 2 doubtful, 1 wrong. The rule also misses real ones (abbreviations, renamed packages). So 18% is a floor for "the line came back in nearly the same words", not the share of contracts tendered; at project level the same notices reach 56%.
- **Caveat on the verdict:** the line code is one this lane assigned to tenders by the word match, so the card's "exact identifier" and "code not seen before" checks pass partly by construction.
- **Worked lines:**
  - Hit, W4DFE3059, Türkiye, project 52199:
    - Saw, 2021-02-19: the line "Purchase of emergency hospital equipment, including ventilators, ICU monitors, CT Scanners, X-ray equipment, Endoscopy equipment…".
    - Predicted: a tender naming it by 2022-02-19.
    - Happened, 2021-05-27, 97 days later: "PP 3: COVID-19 Medical Equipment for Public Hospitals".
  - Hit, W4DFE3067, Ukraine, Ukrenergo, project 54138:
    - Saw, 2022-12-07: the line "Autotransformers 330 kV - 220 kV 125-250 MVA (three-phase)".
    - Predicted: a tender by 2023-12-07.
    - Happened, 2023-06-06, 181 days later: "Supply of 330kV autotransformers".
  - Hit, W4DFE3007, Ukraine, Lutsk heating company, project 40858:
    - Saw, 2020-04-09: the line "Monitoring and dispatching system - SCADA".
    - Predicted: a tender by 2021-04-09.
    - Happened, 2021-04-01, 357 days later: a tender with the same title.
  - Miss, W4DFE3800, Jordan, National Electric Power Company:
    - Saw, 2025-02-12: the line "Construction of the 400/132/33 kV substation: Civil works and switchgears (Works)".
    - Predicted: a tender by 2026-02-12.
    - Happened: no tender with a matching title up to 2026-11-27; two other tenders under the project number came after the notice.
- **Bundles:** 119 (70 hits from 2019 to 2026 in 20 countries; 49 misses: 2019 16, 2020 8, then 5 for each year 2021 to 2025). Four matched lines were left out of the bundles after reading them (one wrong match, one tender tied to two lines, one crossed pair).
- **What a supplier does with it:** knows the object (15 electric buses, 330 kV autotransformers, a SCADA system) about two months before the call, not just that the client will buy.
- **Who else sees it:** the same readers as signal 1; the lines sit in the notice text, not in a data field, so few tools index them.

### 2. EBRD project summary, project with no notice yet → first works or goods tender — KEEP (PROVEN)

- **Where public:** `https://www.ebrd.com/content/dam/ebrd_dxp/projectsData.csv` (full export) and one page per project, `https://www.ebrd.com/home/work-with-us/projects/psd/<id>.html`. Open, no login, EBRD website terms.
- **Rule:** if the EBRD discloses a summary for a state-sector project and no portal notice quotes that project number yet, expect the first works or goods tender quoting it within 730 days.
- **Signals issued:** 431 of the 485 state-sector summaries disclosed 2019-01-01 to 2026-11-27 (54 already had a notice); 330 scoreable.
- **Followed:** 25% (84/330, interval 21-30%).
- **Baseline:** organisation level 26% on random days (lift 2.23); matched organisations 45% (lift 1.31); same time just before 23%.
- **Median lead:** 367.5 days (middle half 189 to 570); 96% at least 30 days ahead.
- **Knob:** 365 d 13% (50/385); 730 d 25% (84/330); 1,095 d 37% (101/272).
- **Out of time:** 28% (64/232) before 2022-11-24, 20% (20/98) after; holds.

The breakdowns below are from my script on all summaries 2019-2023 with a 1,095-day window, not from the card.

| Sector | Hit | Median lead |
|---|---|---|
| Municipal infrastructure | 68/167 = 41% | 356 d |
| Transport | 26/54 = 48% | 431 d |
| Energy | 20/60 = 33% | 690 d |
| Financial institutions | 0/8 | — |

- **By country:** Uzbekistan 8/26, Ukraine 12/25, Serbia 14/23, Georgia 8/20, Kyrgyz Republic 10/17, Romania 2/16, Bosnia and Herzegovina 8/15, Moldova 5/14, Kazakhstan 5/14, Tajikistan 6/11, North Macedonia 6/11, Morocco 2/10, Jordan 7/10, Türkiye 7/10, Kosovo 1/8, Bulgaria 0/8.
- **By status:** cancelled 4/52 = 8%, repaying 62/108, disbursing 28/61, signed 19/41.
- **Worked cases:**
  - Hit, W4DFE0002: on 2020-05-22 the summary for project 52199 described a loan of up to EUR 130 million to Türkiye "to finance the purchase of ventilators and ICU monitors, and other emergency medical equipment". Predicted a tender by 2022-05-22. On 2021-05-27, 370 days later, "PP 3: COVID-19 Medical Equipment for Public Hospitals" appeared. An archived copy of the page from 2020-06-21 shows the project number and the same disclosure date.
  - Hit, W4DFE0123: on 2021-12-07 the summary for project 51421 described energy-efficiency works in four Belgrade public buildings including the Emergency Medical Institute. On 2023-05-31, 540 days later, "Belgrade Medical Emergency Health Centre" appeared.
  - Miss, W4DFE0502: the Kyrgyz railway summary of 2021-06-22; the project was cancelled and no works/goods tender followed.
- **Proof the summary was public before the tender (Wayback Machine, old and new page address, all 98 hits in pairs.csv):**
  - 97 have an archived copy; 71 have one dated before the tender.
  - All 71 were opened: every one shows the project number, 70 show the same disclosure date as today's page.
  - The one exception, project 56077 (W4DFE0165), was archived on 2025-07-11 showing a disclosure date of 08 May 2025, while the page today says 30 July 2025. The bank moved the date later, so the real lead is longer than counted.
  - Earliest copy: 2019-06-11. The copy is a median 82 days after the disclosure day (23 within 30 days, 39 within 90 days). No copy is from the disclosure day itself except two (lag 0).
  - 26 hits have a copy only after the tender and 1 has none: for those the disclosure date rests on the EBRD's own page.
  - The note is in all 72 fresh-rule hit bundles: 53 with a copy before the tender, 19 with only a later copy.
- **Does the summary name the thing bought?** Rarely precisely. Of 114 summary-to-tender hits, the tender title shares at least one object word with the summary in 26 and at least two in 19. Only 43 of 485 summaries state a counted thing (km, MW).
- **What a supplier does with it:** a one-year early list of which utility or city will buy, and roughly what; then watch that project number for the general notice (signal 1), which gives the last 7 weeks, and its contract lines (signal 1a).
- **Who else sees it:** development-business aggregators and large contractors' bid desks; it is free but few suppliers join the summary to the portal by project number.
- **Caveat:** the summary page is today's copy; the EBRD edits these pages after disclosure. Case W4DFE0501 quotes a December 2021 event on a page dated June 2021. Bundle notes say so; the join does not depend on the text.

### 3. EBRD project summary, all projects, and board approval — PARTIAL

- **Summary → first works/goods:** 485 signals, 374 scoreable, 29% (108/374), median lead 337 d. Knob 365 d 16% (68/433), 730 d 29%, 1,095 d 39% (119/305). Fails one check: 28 of 201 project numbers were already in a call on or before the summary day.
- **Split:** works only 18% (67/374, lead 361 d); goods only 14% (52/374, lead 308.5 d); consultancy 36% (133/374, lead 313 d).
- **Board approval → first works/goods:** 456 signals, 350 scoreable, 31% (109/350), median lead 354 d. Knob 365 d 18% (71/400), 730 d 31%, 1,095 d 40% (108/273). Fails because 56 of 207 project numbers were already in a call on or before board day, and 18% of linked signals have their only tender on or before it.
- **Lead of the first notice, 2019-24 summary cohort (my script):**

| First notice | From summary | From board approval | Before approval |
|---|---|---|---|
| Works | 662 d (n=138) | 506 d | 28 of 136 |
| Goods | 453 d (n=87) | 379 d | 19 of 86 |
| Works or goods | 502 d | 358 d | 43 of 181 |
| General notice | — | 50 d | 88 of 221 |
| Consultancy | — | 172 d | — |

- **What the portal buys, by title words (1,080 works/goods calls):** water and waste 233, other 189, other construction 182, energy 150, transport works 143, transport equipment 121, IT 44, medical/lab 18.
- **Medical and lab is thin:** 81 of 4,166 notices and 34 calls, almost all from three projects (Türkiye COVID-19 equipment, Zenica hospital, Darkhan hospital).

### 4. EIB pipeline → TED — DEAD inside the EU, PARTIAL and thin outside

- **Where public:** the EIB pipeline API behind `https://www.eib.org/en/projects/pipelines/` (4,795 items saved); open, EIB website terms.
- **EU public promoters, works** (`w4df-eib-pipeline-eu-public-works`): 349 scoreable, 68% (239/349) vs 64% baseline, lift 1.06, lead 46 d. DEAD: these buyers tender works all the time.
- **EU health and education promoters, works** (`w4df-eib-pipeline-eu-health-edu-works`): 66 scoreable, 74% (49/66), lift 1.07, lead 75 d. DEAD.
- **Outside the EU** (`w4df-eib-pipeline-noneu-ted`): 228 signals, only 20 scoreable, 9/20 = 45% vs 54% matched baseline, lift 0.99, median lead 199 d. PARTIAL.
- **Own strict matching:** of 1,218 non-EU TED notices naming the EIB, 431 link strictly to a project; only 43 quote the operation number. 64 projects have a linked call.
- **Cohort of 275 non-EU public projects released since 2022-07-01:** any call within 365 d 5/217, within 730 d 8/148 (median 387 d), within 1,095 d 8/89.
  - By type at 730 d: works 5/148, goods 1/148.
  - By sector at 730 d: construction 3/24, transport 4/33, energy 0/38, medical 0/10, other 1/37.
- **Leads among linked projects** (the TED copy starts in 2023, so early tenders are invisible): first works a median 1,137 d from release (n=24), 614 d from approval (n=15), 299 d from first signature (n=13); first goods 1,693 d from release (n=13).
- **Worked cases:**
  - North Macedonia, Corridor VIII rail (operation 20230032): released 2023-04-13; TED 269090-2023 on 2023-05-05 carries the reference "EIB-GtP/MOB 20230032-01"; the construction notice 659550-2026 came on 2026-09-24.
  - Bosnia and Herzegovina, Corridor Vc (operation 20190751): released 2020-06-29; construction call 235130-2023 on 2023-04-21, 1,026 days later (bundle W4DFE2002, kept as a late tender).
- **What a supplier does with it:** nothing inside the EU; outside the EU, a watch-list of a few large transport projects with a wait of years.
- **Who else sees it:** every large contractor.

### 5. CEB approvals → works tender — DEAD

- **Where public:** `https://coebank.org/en/project-financing/projects-approved-administrative-council/` (694 approvals from 2010-01-29 to 2026-11-20, all saved).
- **Rule tested:** a CEB approval since 2021 to an EU borrower that is not a bank or national government is followed by a works tender from that borrower on TED within 730 days.
- **Result:** 104 signals, 61 scoreable, 85% (52/61) vs 89% for the same organisations on random days, lift 0.98; 90% in the same time just before. Median lead 35.5 d. Knob 82% (64/78) / 85% / 88% (42/48).
- **Why:** of 290 approvals since 2021, 118 go through intermediaries and 64 to states; the direct borrowers are big cities and regions that tender works constantly.
- **TED mentions of "CEB"** are mostly other things; real ones are few (Serbia quoting a loan number, Türkiye health ministry 22 notices, Moldova 14, Poland).

### 6. NIB loans → works tender — PARTIAL, weak

- **Where public:** `https://www.nib.int/sitemap.xml` lists 990 loan pages (2007-03-06 to 2026-11-26), each with date, borrower, country, sector and text.
- **Rule tested:** an NIB loan to a public-sector or utility borrower in a Nordic or Baltic country is followed by a works tender from that borrower on TED within 365 days.
- **Result:** 100 signals, 67 scoreable, 52% (35/67, interval 40-64%) vs 40% on random days (lift 1.30, interval 0.90-1.88); 47% in the same time just before the loan. Median lead 125 d.
- **Knob:** 180 d 38% (28/74); 365 d 52%; 730 d 70% (37/53).
- **Out of time:** 54% (26/48) before 2024-05-15, 47% (9/19) after.
- **Timing problem:** 19 of 317 loan texts since 2021 say building has started or is done; 8 say it will start. The loan often comes after the tender.
- **Who else sees it:** the borrowers are regular TED buyers; the loan adds little.

### 7. EBRD clients in EU member states: are their tenders on TED instead? — not by project number

- **Why asked:** EU members score low on the portal. Of 485 state-sector summaries since 2019, 56 are in EU members (Romania 22, Croatia 8, Bulgaria 8, Lithuania 6, Latvia 3, Estonia 2, Slovenia 2, Greece 2, Poland 2, Cyprus 1). Only 15 of the 56 have any portal notice and 12 a works/goods call; outside the EU it is 259 and 189 of 429. Many of the EU ones are bonds or liquidity loans with nothing to tender.
- **EBRD project numbers found in TED notices: 0.**
  - Lab corpus 2021+ (title, description, lots): 44 notices name the EBRD, 21 from EU-member buyers (Romania 11, Poland 7, Luxembourg 2, France 1).
  - TED copy 2023+ (every text field, EU-member buyers, the bank's name in each EU language): 116 notices (Bulgaria 62, Romania 26, Poland 9, Slovakia 5, Croatia 3, Germany 3, France 2, Czechia 2, Latvia 2, Greece 1, Hungary 1).
  - None prints a project number next to the bank's name.
- **Most mentions are not EBRD purchases:** 58 of the 62 Bulgarian notices ask bidders for experience under "EBRD or FIDIC" contract conditions; the German hits are a rescue-service abbreviation; one French hit is a place name.
- **Case 1, Poland, City of Wałbrzych:** EBRD summaries 51556 and 51552 were disclosed on 2020-07-07. TED 520361-2023 (2023-08-29) and 552740-2023 (2023-09-13) are calls for investor supervision of the thermal modernisation of buildings "financed by the EBRD": 1,148 days after the summary, with no project number and no portal notice.
- **Case 2, Latvia, Riga airport:**
  - 2023-10-24: general notice on the portal (line "Construction Works for Stage 6 of Riga Airport Terminal Expansion", bundle W4DFE3068).
  - 2023-11-03: portal tender.
  - 2023-10-30 and 2023-11-08: TED 658814-2023 (planning) and 678189-2023 (competition), "financed by EBRD, subject to the EBRD's Procurement Policies and Rules".
  - 2024-04-09: summary 54196 disclosed, after the tender, so the summary gave no lead here.
- **Also seen:** Ruse water company, Bulgaria (result notice 652862-2024 "awarded under the rules of the EBRD"; project 50878, summary 2019-04-02); Constanta South Container Terminal (3 calls in 2026), Rovinari PV park (2023) and the Bucharest heating company (2023), Romania.
- **Conclusion:** in EU members the tender is on TED but can only be tied to the EBRD project by the client's name. That organisation-level join was not measured (IDEAS.md).

### What the route shows overall

- The exact project number is what makes EBRD work: the same number is printed in the summary, the general notice and every tender.
- EIB, CEB and NIB have no such number in the tender, and their borrowers buy all the time, so the loan adds nothing measurable.
- The EBRD signals chain: the summary gives about a year, the general notice gives the last 7 weeks, and its contract lines say what will be bought (in nearly the same words for about one line in five).
- Inside the EU the chain breaks: no project number on TED.
- For medical and lab equipment the EBRD route is real but tiny (three projects carry almost all of it).

### Verdict per signal (verdict = bench card verdict)

- `w4df-ebrd-gpn-works-goods`: verdict = PROVEN
- `w4df-ebrd-gpn-contract-line`: verdict = PROVEN
- `w4df-ebrd-psd-fresh-works-goods`: verdict = PROVEN
- `w4df-ebrd-psd-works-goods`: verdict = PARTIAL
- `w4df-ebrd-psd-works`: verdict = PARTIAL
- `w4df-ebrd-psd-goods`: verdict = PARTIAL
- `w4df-ebrd-psd-consultancy`: verdict = PARTIAL
- `w4df-ebrd-approval-works-goods`: verdict = PARTIAL
- `w4df-eib-pipeline-eu-public-works`: verdict = DEAD
- `w4df-eib-pipeline-eu-health-edu-works`: verdict = DEAD
- `w4df-eib-pipeline-noneu-ted`: verdict = PARTIAL
- `w4df-ceb-approval-works`: verdict = DEAD
- `w4df-nib-loan-works`: verdict = PARTIAL

Everything is in `/bulk2/runs/prompthack-viran/work/w4-devfinance/ebrd-eib/` (`pairs.csv` with 417 strict pairs, `NOTES.md`, `IDEAS.md`, `scripts/`); bundles are under `/bulk3/runs/prompthack-viran/evidence/w4df-*/`. Bundle counts: summary 116, fresh summary 101, general notice 124, contract line 119, EIB 12, all valid.

### Open predictions for EBRD, as of 27 Nov 2026

File: `/bulk3/runs/prompthack-viran/w4-devfinance/open_predictions_ebrd.csv` (112 rows, 80 projects, 67 client organisations). Columns: signal_id, fired_date, country, client_organisation, project_number, sector, object, window_closes, card_hit_rate, source_url. Windows close between 2026-12-13 and 2028-10-01. Built by `scripts/open_predictions.py` from the portal's notice list of 2026-11-27 and the EBRD project export.

#### What is in the list

- **General notices, no works or goods tender yet** (`w4df-ebrd-gpn-works-goods`, card rate 56%, 210 of 372, within 365 days): 24 rows.
  - 38 first notices have an open 365-day window; 14 already have their tender.
  - The object is the project name, what the notice lists, and the notice's description where it has one.
- **Unmatched contract lines** (`w4df-ebrd-gpn-contract-line`, card rate 18%, 80 of 453): 41 rows.
  - 46 works or goods lines sit on notices with an open window; 3 are already matched by a tender and 2 were left out as services (experts, secondment).
  - 28 of the 41 are on notices with no works or goods tender yet; 13 are on notices where another contract has already been tendered.
- **Fresh summaries, no portal notice of any type yet** (`w4df-ebrd-psd-fresh-works-goods`, card rate 25%, 84 of 330, within 730 days): 47 rows.
  - 111 state-sector summaries have an open 730-day window; 10 had a notice on the disclosure day, 38 have had one since, 63 are still without.
  - Left out of the 63: 15 financing-only projects (emergency liquidity loans, bonds, credit lines, frameworks) and 1 cancelled project.
  - The object is the project title and the first lines of the summary.

#### Counts

| Sector | All | Notices | Lines | Summaries |
|---|---|---|---|---|
| Energy | 45 | 10 | 16 | 19 |
| Construction (water, waste, buildings) | 28 | 6 | 11 | 11 |
| Transport | 27 | 6 | 8 | 13 |
| IT | 7 | 1 | 2 | 4 |
| Medical | 5 | 1 | 4 | 0 |
| Lab | 0 | 0 | 0 | 0 |
| Other | 0 | 0 | 0 | 0 |

- **By country, all rows:** Ukraine 14, Kyrgyz Republic 12, Serbia 7, Armenia 7, Bosnia and Herzegovina 7, Montenegro 7, Tunisia 6, Kazakhstan 5, Tajikistan 5, Lithuania 4, Moldova 4, Jordan 4, Romania 4, North Macedonia 4, Morocco 4, Türkiye 3, Mongolia 3, Uzbekistan 3, Benin 3, Croatia 2, Azerbaijan 1, Kosovo 1, Albania 1, Regional 1.
- **Notices by country:** Ukraine 3, Kyrgyz Republic 3, Serbia 2, Tunisia 2, Bosnia and Herzegovina 2, Montenegro 2, Uzbekistan 2, and one each in Lithuania, Moldova, Armenia, Jordan, Türkiye, Mongolia, Azerbaijan, Croatia.
- **Lines by country:** Ukraine 9, Kyrgyz Republic 7, Kazakhstan 5, Armenia 5, Lithuania 2, Serbia 2, Tunisia 2, Jordan 2, and one each in Tajikistan, Romania, Montenegro, Türkiye, Mongolia, Uzbekistan, Croatia.
- **Summaries by country:** Bosnia and Herzegovina 5, Montenegro 4, North Macedonia 4, Tajikistan 4, Morocco 4, Moldova 3, Romania 3, Benin 3, Serbia 3, Kyrgyz Republic 2, Tunisia 2, Ukraine 2, and one each in Mongolia, Türkiye, Jordan, Kosovo, Armenia, Lithuania, Albania, Regional.
- **Medical rows:** the Ulaanbaatar hospital (one notice row, one line row) and three lines for energy works at medical sites in Rivne. No lab row.
- **Sector rule:** set from the words of the object first, then from the EBRD sector.

#### The 10 most concrete open lines

| # | Country, client | Project | Notice day | Line | Window closes |
|---|---|---|---|---|---|
| 1 | Serbia, Srbijavoz (railway passenger company) | 56092 | 2026-02-19 | Purchase of 12 new modern railway sleeping cars compatible with the EU standards | 2027-02-19 |
| 2 | Kyrgyz Republic, National Electric Grid | 55367 | 2026-01-13 | Construction of the 500 kV Kemin-Balykchy transmission line (53 km) and a 500 kV substation in Balykchy | 2027-01-13 |
| 3 | Mongolia, Ministry of Health | 55677 | 2026-07-31 | Construction of a new energy-efficient cardiovascular healthcare facility of around 120 beds in Ulaanbaatar | 2027-07-31 |
| 4 | Croatia, Hrvatska elektroprivreda | 56674 | 2026-03-11 | Wind Power Plant Zelovo (30 MW connecting power, 36 MW installed power) | 2027-03-11 |
| 5 | Kazakhstan, KazAvtoZhol | 53298 | 2026-07-31 | Main highway km 0 to 40 (Mangystau) with a control arch at km 1+720; the km 40 to 80 lot is a second open line | 2027-07-31 |
| 6 | Armenia, Water Committee | 54673 | 2026-09-22 | Design and construction of a water reservoir of about 10 million m3 with dam and spillway in Kasakh; four smaller reservoirs (Yelpin, Lichkh, Astghadzor, Artik) are separate open lines | 2027-09-22 |
| 7 | Kazakhstan, Alatau Zharyk Company | 56504 | 2026-05-16 | Construction of new 110/10 kV substations and related 110 kV and 220 kV transmission lines | 2027-05-16 |
| 8 | Kyrgyz Republic, Bishkekteploenergo | 56980 | 2026-04-08 | Six lines: boiler house modernisation, renewable heat sources, individual heating substations, district heating network, SCADA, specialised vehicles | 2027-04-08 |
| 9 | Ukraine, Rivne city capital construction department | 56242 | 2026-07-21 | Thermal modernisation of 4 medical facilities including heating substations, solar power plant and battery storage (one of nine open lines) | 2027-07-21 |
| 10 | Tunisia, Compagnie des Phosphates de Gafsa | 55930 | 2026-04-09 | Purchase of water filter presses and mining equipment | 2027-04-09 |

- For rows 4 and 5 a sister line on the same notice has already been tendered (the Sukošan solar plant after 20 days, the km 80 to 125 road lot after 28 days), so the client is actively tendering.
- Concrete objects among the summaries with no notice yet:
  - Kyiv metro cars with spare parts and diagnostic equipment (56620, window to 2027-07-28).
  - Up to ten sleeping cars for Montenegrin Railways (57783, to 2028-09-27).
  - An air traffic management system for the Serbia and Montenegro air traffic agency (49477, to 2027-06-04).
  - Border control equipment for Armenia (56160, to 2027-09-02).

#### Back-test: the same lists cut on 2025-11-27

- **General notices:** 31 entries; 9 got their works or goods tender by 2026-11-27 (7 inside their own 365-day window).
- **Contract lines:** 36 entries; 2 were matched by a tender by 2026-11-27 (1 inside the window).
- **Fresh summaries:** 61 entries; 4 got a works or goods tender by 2026-11-27 (all inside the window) and 16 got some portal notice; most of the 730-day windows are still open.
- **Reading the gap to the card rates:** an open list holds only what has not been tendered yet. Of the general notices that are followed by a tender, half are followed within 50 days, so the quick hits have already left it.
- **Filters in the back-test:** the 12 financing-only summaries left out of the 2025 list got no tender. The cancelled-status filter was not applied, because the status on the cut day is not known; 5 of the 61 are cancelled today.

#### EBRD clients in EU member states, joined to TED by organisation — DEAD

- **Signal:** `w4df-ebrd-psd-eu-org-works-goods`; verdict = DEAD.
- **Rule tested:** an EBRD summary for a state-sector client in an EU member state is followed by a works or goods tender from that client on TED within 730 days.
- **Matching:** the 56 summaries have 48 distinct clients; 44 were matched by hand to their buyer names in the lab corpus. Not found: the Smolyan water company, the Karlovac heating company, the Zadar drainage company and Vejas LT.
- **Result:** 56 signals, 28 scoreable, 96% (27 of 28) against 89% for the same buyers on random days (lift 1.12, interval 0.93 to 1.36) and 96% for matched buyers (lift 1.01). Median lead 28 days.
- **Knob:** 365 d 84% (26 of 31); 730 d 96% (27 of 28); 1,095 d 96% (22 of 23).
- **Why:** these clients (large cities, national utilities, water companies) publish works or goods tenders all the time, so the summary adds nothing at organisation level.
- **Conclusion:** inside the EU the EBRD summary only becomes useful if a tender can be tied to the project itself, and TED notices do not print the project number.

## Hand read of the PROVEN cards

**Method.** For each hit I read the signal text and the tender page. A hit holds only if the tender is an original works or goods call, is published after the signal, and belongs to the same project (or the same contract line).

| Card | Hits read | Hits that hold | Check (a): date spread of the tender file | Check (b): first sighting | Recommendation |
|---|---|---|---|---|---|
| `w4df-ebrd-gpn-works-goods` | 20 of 210 | 19 | Thin early years lower the baseline: 11.0% with all days, 18.1% with days from 2019. Lift falls from 5.42 to 3.30. | Yes, in practice. 369 of 372 notices are the first portal notice of their project. 307 of 372 organisations are first seen on the signal day. Fair lift is 1.82 to 2.05. | Holds, with the lift restated as about 1.8 to 2.0, not 4.91. |
| `w4df-ebrd-gpn-contract-line` | 20 of 80 | 19 (1 double count) | Same file content: 13.9% with all days, 23.0% from 2019. Lift falls from 4.47 to 2.71. | Yes. The line codes come from this lane's word match, so the check "code not in tenders before" (2 of 141) is empty by construction. No line-level baseline exists. | PARTIAL. |
| `w4df-ebrd-psd-fresh-works-goods` | 20 of 84 | 20 | Strongest effect: 9.5% with all days, 18.2% from 2019. Lift falls from 3.16 to 1.65. | Yes, by design. The code check (0 of 215) is empty by construction. 302 of 330 organisations are not on the portal before the signal day. Fair lift is 1.18. | PARTIAL. |

**Check (a) in detail.**
- The tender file has 4,166 rows from 2015-07-27 to 2026-11-27.
- Only 193 rows (4.6%) lie before 2019, and only 72 of the 1,753 calls.
- Those years are 1,254 of 4,142 days (30%). Rows per year: 7, 47, 45, 94 for 2015 to 2018, then 259 in 2019 and 470 to 570 after.
- So it is a thin tail over 3.4 years, not a few stray rows. All signals start in 2019, so random days before 2019 are nearly empty.

**Check (b) in detail.**
- **General notice card.**
  - Same projects, random day between first sighting of the project and the day before the notice, no call yet: 28.9% get a works or goods call within 365 days. On the notice day it is 52.7% (148 of 281 projects that have such days). Lift 1.82, 95% interval 1.63 to 2.06.
  - Organisations with portal days before the signal: 77.8% (35 of 45) after the signal against 37.9% before. Lift 2.05, interval 1.52 to 2.91.
  - Both pass the 1.5 threshold with the lower end above 1.2.
  - After removing the 3 wrong hits the rate is 207 of 372, 55.6%.
  - Head start is short for many: 40 of 210 hits come within 7 days and 82 within 30 days.
- **Contract line card.**
  - The 453 lines come from 200 notices, so the organisation-level lift is the same evidence as the general notice card.
  - 365 of 453 lines are from organisations first seen on the signal day.
  - Organisations with earlier portal days: 71.7% (33 of 46 lines, 17 organisations) against 36.2%. Lift 1.98, interval 1.53 to 2.59. This measures any works or goods call of the organisation, not the line's own contract.
  - A matching title in the 365 days before the notice: 2 of 453 (0.4%), empty by construction.
  - What the card does prove is the object join: every sampled line names the same contract as its tender.
  - Clean hit rate: 78 of 453, 17.2%.
  - Line hits come from 65 of 200 projects; 121 of those 200 projects have a general notice hit.
- **Fresh summary card.**
  - Only 18 signals (13 organisations) have portal days before the signal: 72.2% (13 of 18) after against 61.4% before. Lift 1.18, interval 0.79 to 1.76.
  - Same projects on a random later day with no call yet: 36.0% as project average (21.8% pooled over 278,970 project-days), against 25.5% (84 of 330) on the disclosure day. The disclosure day is not better than a later day; it is only earlier.
  - The card's own lift over matched organisations is 1.31.
  - What stays true: all 20 links read are right, 25% of summaries lead to a works or goods tender within 730 days, and the median head start is 367.5 days.
  - It is an early-warning list; a lift over a fair baseline is not shown.

**Failures by id.**
- `EBRD-50973-WG` (general notice card, in the sample): the counted tender ecepp:27181641 of 2023-07-21 is the second stage of a prequalification published on the notice day itself, 2023-03-28. Not an original call after the signal.
- `EBRD-44175-WG` (general notice card, found by the scan): tender ecepp:14195624 of 2021-01-05 is a re-tender; the title says so.
- `EBRD-50006-WG` (general notice card, found by the scan): tender ecepp:12498810 of 2020-08-04 is "Procurement of civil works (re-tender)", 7 days after the notice.
- `EBRD-50006-L01` (contract line card, found by the scan): the same re-tender.
- `EBRD-55163-L01` (contract line card, in the sample): double count. Lines 01 and 02 of one notice point to the same tram tender, ecepp:31641866. The content is right. It is the only double count: 80 hits, 79 distinct tenders.
- Fresh summary card: no failure in the sample, and none in the scan of all 84 hits.
- Two more general notice hits are weak but pass the three tests: `EBRD-39989-WG` and `EBRD-52149-WG`. Their first works calls came out on the notice day, and a later original call is counted. Neither is in `pairs.csv` or in a bundle.

**What was removed.**
- `pairs.csv`: 13 rows out, 417 to 404.
  - W4DFE1114 (project 44175) and W4DFE1141 (project 50006) from the general notice card.
  - W4DFE3036 (line `EBRD-50006-L01`) from the contract line card.
  - The 10 EIB rows with bundle outcome "miss": W4DFE2001, 2002, 2004, 2005, 2007 to 2012. W4DFE2003 and 2006 stay.
- Rows now: 219 general notice, 98 fresh summary, 69 contract line, 16 wider summary rule, 2 EIB; 263 distinct tenders.
- The exclusion list sits in `scripts/ebrd_pairs.py`, so a re-run keeps the rows out. The old file is kept as `pairs.before_phase4.csv`.
- Evidence store: bundle W4DFE3036 moved from `w4df-ebrd-gpn-contract-line` to `/bulk3/runs/prompthack-viran/w4-devfinance/ebrd-eib/removed_bundles/w4df-ebrd-gpn-contract-line/W4DFE3036`. That directory now has 118 bundles.
- `EBRD-50973-WG` had no pairs row and no bundle. The double-count line `EBRD-55163-L01` was already dropped in phase 2 (W4DFE3071). W4DFE1114 and W4DFE1141 had no bundle.
- The `index.json` files in the evidence store were not touched; the contract line one still counts 119 until it is rebuilt.

Files are in `/bulk2/runs/prompthack-viran/work/w4-devfinance/ebrd-eib/`:
- `pairs.csv`
- `pairs.before_phase4.csv`
- `NOTES.md`
- `scripts/hr_lib.py`
- `scripts/hr_read.py`
- `scripts/hr_checks.py`
- `scripts/hr_q4.py`

## Asian Development Bank, African Development Bank, Green Climate Fund

## Development banks, sub-lane adb-afdb-gcf: final report (replaces the phase 1 report)

### 1. How the joins work

**ADB.** The tender end is a row of the ADB tender list (adb.org/projects/tenders). ADB files each row under a project number (NNNNN-NNN), and that list field is the join key. The notice PDF itself usually prints the loan or grant number (839 of 1,081 PDFs read) and the project number in only 85. The signal end (approval, concept document, manual) carries the same project number. Package-level joins add the package number (for example G-01, CW1), which must be quoted in the list title or the notice PDF of a row under the same project.

**AfDB.** A row of the AfDB notice lists (invitations for bids, specific procurement notices) is tied to a project by, in this order:
- AfDB's own IATI document link to the same file: 648 calls;
- the 13-digit loan or grant number printed in the notice, which is the transaction reference in AfDB's IATI file: 576;
- the project id printed in the notice: 42;
- the project name in the notice: 41.

244 of the 1,551 calls are not tied to any project. On 154 notices that AfDB itself links, the printed loan number leads to the same project in 103 of 106 and the printed project id in 52 of 52. One number is given in IATI to a different project than the notice names; it had tied 19 rows and is now left out.

**The tender is the first original invitation.**
- ADB: of 4,248 invitation rows, 3,737 are originals. 49 corrigenda or addenda print "original IFB publication date is D" and are dated to D (median 41 days before the list posting day). 176 later versions without that day and 286 re-bids are not counted as invitations, but still block the "no call yet" filters.
- AfDB: 241 rows are later versions (revised, v2, extension, avis modificatif, prorogation, report) and are left out. 9 are kept and dated to a printed first-issue day more than 7 days before the posting day.

### 2. One line per signal (verdict = bench card verdict)

ADB approval, only projects with no call on or before approval (496 of 672 investment projects approved 2018 on):
- `w4df-adb-approval-new-first-call`: verdict = PROVEN. 32% (117/370, 27% to 37%) within 730 days; lift 1.64 against random days (1.41 to 1.92) and 2.00 against matched organisations; 0 of 184 project numbers in a call on or before approval; median lead 284 days (146 to 467). Cut 2022-12-01: 76/259 before, 41/111 after.
- `w4df-adb-approval-new-first-works`: verdict = PROVEN. 22% (81/363, 18% to 27%); lift 1.42 (1.24 to 1.64) and 2.19; median lead 280 days. Cut 2022-09-27: 48/254 before, 33/109 after.
- `w4df-adb-approval-new-first-goods` (730 days): verdict = PARTIAL. 11% (40/368, 8.1% to 14%); the only failed check is the lower end of the hit rate under 10%. Median lead 406 days.
- `w4df-adb-approval-new-first-goods-w1095`: verdict = PROVEN. 14% (43/300, 11% to 19%); lift 1.26 (1.11 to 1.43); median lead 500 days. This variant was written after the 730-day card was read and is not a pre-registered setting.

ADB approval, all investment projects (672):
- `w4df-adb-approval-first-call`: verdict = PARTIAL. 37% (191/510), but 174 of 358 project numbers were already in a call on or before approval.
- `w4df-adb-approval-first-works`: verdict = PARTIAL. 27% (134/502); 132 of 283 already in a call.
- `w4df-adb-approval-first-goods`: verdict = PARTIAL. 12% (60/508); 36 of 137 already in a call.
- `w4df-adb-approval-first-goods-w1095`: verdict = PARTIAL. 16% (65/419).

ADB concept document (initial poverty and social analysis):
- `w4df-adb-pipeline-infra-new-first-call`: verdict = PROVEN. 27% (93/345, 23% to 32%) within 1,095 days; lift 1.61 (1.36 to 1.89) and 1.74; 0 of 123 numbers in a call before the signal; median lead 392 days (127 to 723). Cut 2022-01-22: 62/241 before, 31/104 after.
- `w4df-adb-pipeline-infra-new-first-call-d140` (every signal date scored 140 days late): verdict = PROVEN. 24% (73/307, 19% to 29%); lift 1.51 (1.27 to 1.79) and 1.69; median lead 535 days. Cut 2022-03-03: 45/215 before, 28/92 after.
- `w4df-adb-pipeline-first-call`: verdict = PARTIAL. 18% (118/666); 18 of 175 numbers already in a call.
- `w4df-adb-pipeline-infra-first-call`: verdict = PARTIAL. 29% (105/363); 18 of 141 already in a call.

ADB project administration manual, package level:
- `w4df-adb-pam-package-call`: verdict = PARTIAL. 6.9% (38/555, 5.0% to 9.3%) within 1,095 days; lift 6.09 against random days; median lead 567 days. Fails after the cut 2023-01-27: 36/425 before, 2/130 after.
- `w4df-adb-pam-package-intl-call` (international or open bidding only): verdict = PARTIAL. 7.0% (28/397); median lead 413 days; same failure after the cut (26/278, then 2/119).
- `w4df-adb-pam-package-medgoods-call` (goods packages of health projects): verdict = PARTIAL. 5.9% (10/171); median lead 720 days.
- `w4df-adb-pam-package-medtech-call` (medical and laboratory equipment, read per object): verdict = PARTIAL. 4.7% (2/43, 1.3% to 15%); median lead 772 days.

ADB project administration manual, project level:
- `w4df-adb-pam-goods-project-call`: verdict = PROVEN. 32% (13/40, 20% to 48%) within 730 days; lift 1.68 (1.19 to 2.37); 0 of 20 numbers in a goods call before; median lead 425 days. Small sample.
- `w4df-adb-pam-works-project-call`: verdict = PROVEN. 32% (11/34, 19% to 49%); lift 1.72 (1.05 to 2.82); median lead 249 days. Small sample; the lower end of the matched-organisation lift is 0.87.

AfDB approval:
- `w4df-afdb-approval-site-first-call`: verdict = PROVEN. 17% (141/839, 14% to 19%) within 730 days; 18 of 256 project ids in a call on or before approval (7%); median lead 390 days (215 to 579). Cut 2023-03-08: 90/589 before, 51/250 after. The card has no lift figure for this list, so it is proven on the identifier route alone.
- `w4df-afdb-approval-site-first-works`: verdict = PARTIAL. 8.7% (72/830, 7.0% to 11%); median lead 392 days.
- `w4df-afdb-approval-site-first-goods`: verdict = PARTIAL. 8.8% (74/838, 7.1% to 11%); median lead 436 days.
- `w4df-afdb-approval-first-call` (only the notices AfDB links in IATI): verdict = PARTIAL. 10% (80/788); the list is incomplete by construction.

GCF: DEAD as an identifier route, no signal file. Of 31 World Bank notices that mention the fund, none quotes a funded-proposal number.

### 3. The PROVEN signals by sector and country

**ADB approval, no call on or before approval, 730 days** (own count 117/370; works 84/370; goods 40/370 — the card counts works at 81/363; median lead 288 days).

| Sector | Any call | Works | Goods | Median lead (days) |
|---|---|---|---|---|
| Medical | 13/53 | 5/53 | 10/53 | 260 |
| Lab | 0/1 | 0/1 | 0/1 | none |
| Construction | 38/128 | 31/128 | 14/128 | 276 |
| IT | 0/2 | 0/2 | 0/2 | none |
| Transport | 26/86 | 22/86 | 4/86 | 239 |
| Energy | 20/42 | 10/42 | 5/42 | 258 |
| Other | 20/58 | 16/58 | 7/58 | 373 |

By country, any call:
- Stronger: Cambodia 12/20, Tajikistan 8/12, Indonesia 7/14, Viet Nam 6/12, Uzbekistan 5/11.
- Middle: China 13/35, Bangladesh 10/28, Mongolia 9/24, Pakistan 8/23, Philippines 6/18, Laos 3/8, Kyrgyz Republic 3/10, Nepal 2/6.
- Weak: India 1/28, Sri Lanka 2/9, Vanuatu 1/10, Tonga 0/13, Afghanistan 0/9.

Goods at 1,095 days (the variant; own count 44/307): medical 11/48, construction 17/102, transport 5/74, energy 4/31, other 7/50. By country: China 8/32, Bangladesh 5/27, Cambodia 5/19, Tajikistan 5/7, Pakistan 3/18, Uzbekistan 3/10.

**ADB concept document, infrastructure title, number not yet in a call, 1,095 days** (93/345; works 73/345; goods 24/345).

| Sector | Any call | Works | Goods | Median lead (days) |
|---|---|---|---|---|
| Medical | 3/23 | 3/23 | 3/23 | 280 |
| Lab | 0/0 | 0/0 | 0/0 | none |
| Construction | 34/107 | 29/107 | 9/107 | 403 |
| IT | 0/4 | 0/4 | 0/4 | none |
| Transport | 26/70 | 25/70 | 1/70 | 379 |
| Energy | 27/102 | 13/102 | 10/102 | 296 |
| Other | 3/39 | 3/39 | 1/39 | 802 |

By country: India 19/53 (median lead 82 days), Uzbekistan 11/26, Nepal 9/16, Bangladesh 7/19, Tajikistan 5/9, Bhutan 5/5, China 5/34, Mongolia 4/14, Cambodia 4/12, Pakistan 4/9, Kyrgyz Republic 4/6, Philippines 3/15, Indonesia 1/21, Viet Nam 0/19, Timor-Leste 0/7, Laos 0/6. 274 of the 365 projects were later approved; among those the rate is 83/257, among the rest 10/88.

**ADB manual, project level, 730 days.**
- Goods (13/40): medical projects 8/24, other sectors 5/16. China 2/7, Tajikistan 2/4, Laos 1/4, Uzbekistan 1/3, Bangladesh 1/2.
- Works (11/34): medical projects 5/20, other sectors 6/14. Philippines 3/3, Bangladesh 2/4, Tajikistan 2/2, China 1/7, Pakistan 1/2.
- The sample is too thin for a finer sector table.

**AfDB approval to first call on the site list, 730 days** (141/839). AfDB sectors have no laboratory class.

| Sector | Any call | Works | Goods | Median lead (days) |
|---|---|---|---|---|
| Medical | 1/22 | 0/22 | 1/22 | 833 |
| Construction | 26/126 | 16/126 | 14/126 | 575 |
| IT | 3/9 | 0/9 | 3/9 | 606 |
| Transport | 35/83 | 31/83 | 5/83 | 354 |
| Energy | 20/100 | 9/100 | 16/100 | 363 |
| Other | 56/499 | 16/499 | 35/499 | 565 |

By country: multinational 28/227, DR Congo 6/15, Mozambique 5/20, Tanzania 5/18, Zimbabwe 5/17, Burkina Faso 5/15, Senegal 4/26, Central African Republic 4/16, Rwanda 4/13, Burundi 4/11, Morocco 3/26, Benin 3/14, Somalia 3/13, Niger 3/13, Chad 3/12, Kenya 2/21, Côte d'Ivoire 1/27, Nigeria 1/24, Madagascar 0/20, Egypt 0/17. By approval year: 2019 32/151, 2020 5/121, 2021 20/127, 2022 32/183, 2023 29/152, 2024 23/105. The same projects in the 730 days before approval: 12 of 831.

### 4. Task 1: ADB documents that name the equipment

**Set.** All 66 ADB health investment projects approved 2018 on, plus a fixed random sample of 60 of the 606 other investment projects (seed 20261128): 126 projects.
- First document on adb.org: 97 project administration manuals, 7 procurement plans, 22 with none reachable.
- 78 documents hold package tables: 1,015 packages (521 goods, 429 works, 65 non-consulting services).
- 768 packages were still planned ahead on the document day.
- Document date: 10 are firm upload days; 68 are estimated as the later of the approval day and the cover month, and are scored 30 days late.

**Share of packages followed by an invitation under the same project that quotes the package number.**

| Group | Within 365 days | Within 730 days | Within 1,095 days | Median lead (days) |
|---|---|---|---|---|
| All planned-ahead packages | 12/707 (2%) | 29/654 (4%) | 37/555 (7%) | 402 (quartiles 260, 402, 501) |
| Goods | 2/327 | 9/293 (3%) | 21/231 (9%) | 454 |
| Works | 10/337 | 20/324 (6%) | 16/298 (5%) | 384 |
| International or open bidding | 12/490 | 28/456 (6%) | 27/397 (7%) | 400 |
| Medical projects, all packages | 5/338 | 17/315 (5%) | 19/264 (7%) | 421 |
| Medical projects, goods | 2/220 | 7/203 (3%) | 10/171 (6%) | 434 |
| Medical and laboratory equipment, per object (68 packages) | 0/59 | 2/59 (3%) | 2/43 (5%) | 454 |

- Counting object words as well as the number, the all-package rate is 18/707 at 365 days and 36/654 (6%) at 730.
- Small or direct purchases: 0/129 at 730 days. Estimate of USD 1 million or more: 25/345 (7%); under: 4/269 (1%).
- The 68 medical-technology packages carry about USD 288 million of estimates. Four were followed by an invitation quoting the number: sterilisation equipment with medical furniture and laboratory equipment in Uzbekistan (454 days each), medical bags for general practitioners and nurses (800 days), and hospital medical equipment upgrades in China (804 days).
- Number spelling: 67 matches are exact, 7 differ only in separator or leading zero. 21 packages have numbers that cannot be searched.

**Planned quarter against the real invitation (51 packages).** The invitation came a median 455 days after the first day of the planned quarter (quartiles 261, 455, 519). 3 fell inside the planned quarter, none earlier, 44 more than 180 days late, 34 more than a year late. The planned quarter is a floor, not a forecast.

**Why the package rate is low.**
- ADB's list carries only what ADB advertises itself. Packages of the 36 projects with no invitation on adb.org after the document day: 0/270.
- Packages of the 42 projects that did get an invitation: 29/384 (8%) at 730 days and 37/337 (11%) at 1,095; goods 21/137 (15%) at 1,095; medical-technology goods 2/27 (7%).
- By country at 730 days: Philippines 5/14, Maldives 3/10, Pakistan 3/16, Uzbekistan 4/31, Tajikistan 4/31, against China 6/241, Bangladesh 2/136, Laos 0/44, Sri Lanka 0/25, Mongolia 0/20, Viet Nam 0/17.
- The rate is a lower bound. Of 278 invitations after the document day, 125 were read as PDF and 56 of them (45%) quote a plan package number; 153 are known by list title only and 33 (22%) quote one.
- The package cards fail after the 2023 cut (2/130); I did not establish why.

**What works today.** Read the manual as a project-level signal and as the list of what will be bought. Where the manual lists a planned goods package and no goods invitation is yet filed under the project, a goods invitation follows within 730 days in 13/40 cases; for works 11/34. Without that filter the own counts are goods 15/43 (median lead 444 days) and works 16/39 (289 days).

**Worked cases** (evidence `w4df-adb-plan-names-object`):
- W4DFA3001, Mongolia: the loan agreement names a district hospital building; the original invitation was published 25 June 2026, lead 569 days. The list posted the addendum version on 19 August 2026.
- W4DFA3002: an equipment list with quantities in the manual; invitation 368 days later.

### 5. Task 2: ADB approval

- Of 672 investment projects approved 2018 on, 176 already had a call filed under their number on or before approval (advance contracting). For the 126 approved 2018 to 2023 whose first call came before approval, it came a median 239 days before.
- For the other 496 the watcher's rule on approval day holds: own counts 88/429 within 365 days, 117/370 within 730, 111/307 within 1,095; median lead 288 days (146 to 524).
- Works 84/370 at 730 days (median lead 294). Goods 40/370 at 730 and 44/307 at 1,095 (median lead 427). The works / goods class comes from the notice PDF where read (1,081 PDFs, including the 349 added in phase 2), otherwise from the list title.
- Policy-based loans: 7/196 at 730 days. Private-sector and other non-investment projects: 3/309.
- The concept document comes a median 576 days before approval (quartiles 390, 833) and is the earlier signal.
- 140-day robustness card: PROVEN. With every concept-document date scored 140 days late the rule still gives 24% (73/307), lift 1.51 (1.27 to 1.79), 0 of 101 numbers in a call before the signal, median lead 535 days, 92% of leads 30 days or more. By waiting time: 730 days 58/333, 1,095 days 73/307, 1,460 days 64/243.

### 6. Task 3: AfDB site list

- 1,942 rows dated 2019 on in the two lists; 127 left out by title as consultant calls or general notices; all 1,815 others read through the browser route, paced at one request per 1.2 seconds.
- 1,551 are calls for goods or works: 757 goods, 590 works, 204 without a class (class comes from the list title).
- 1,307 (84%) are tied to a project; 244 are not, so the hit rates are lower bounds.
- 1,103 projects approved 2019 on; own counts 74/988 within 365 days, 141/839 within 730, 156/685 within 1,095; 18 had a call on or before approval.
- Against the IATI-linked notices alone the same rule gave 10%; the site list lifts it to 17% and the card to PROVEN.

### 7. Evidence and pairs

275 valid bundles under `/bulk3/runs/prompthack-viran/evidence/`, exact quotes on both sides, names and e-mails scrubbed:

| Signal | Hits | Misses |
|---|---|---|
| `w4df-adb-approval-first-call` | 35 | 13 |
| `w4df-adb-pipeline-first-call` | 36 | 12 |
| `w4df-adb-pipeline-infra-new-first-call` | 36 | 12 |
| `w4df-adb-pam-package-call` | 30 | 10 |
| `w4df-adb-plan-names-object` | 2 | 0 |
| `w4df-afdb-approval-first-call` | 36 | 12 |
| `w4df-afdb-approval-site-first-call` | 31 | 10 |

- pairs.csv: 206 hit rows, 18 columns. `is_medtech_or_instrument` = y on 6 rows, set per object; vehicles, vaccines, IT platforms, communication gear and training equipment are n.
- Bundles set aside are kept outside the evidence store with the reason in each.
- The approval and pipeline bundles were built before the "no call yet" filter and serve both the filtered and unfiltered files.

### 8. Limits

- adb.org rate limit: HTTP 429 from 20:28 (browser route) and 20:36 (box) after about 630 files in 35 minutes, still 429 at 21:29. Not fetched again.
- 2,764 of the 3,737 original ADB invitations are known by list title only, so a later version that does not say so in its title is still counted as an original there.
- 68 of 78 manual dates and all concept-document dates are estimated. The concept rule survives a 140-day shift; the manual rules were not tested with a larger shift.
- The two project-level manual cards are PROVEN on 40 and 34 scored events with wide intervals.
- The goods rule at 1,095 days is a variant chosen after the 730-day card was read.
- AfDB: the IATI-link file marks later versions by file name only; two of the 52 notices opened were later versions not visible in the name.

### 9. Files

Under `/bulk2/runs/prompthack-viran/work/w4-devfinance/adb-afdb-gcf/`:
- pairs.csv
- NOTES.md
- IDEAS.md
- scripts/
- dl/adb_analyse.out
- dl/adb_approval_new_tables.out
- dl/adb_new_tables.out
- dl/adb_packages.out
- dl/adb_packages_extra.out
- dl/afdb_site_match.out
- dl/bench7.log, dl/bench8.log, dl/bench9.log

Signal files and cards are in `/home/ubuntu/work/prompthack-viran/hackathon/lab/signals/w4/` and `lab/cards/w4/` (prefix `w4df-a`); tender lists are in `lab/corpus_extra/` (prefix `w4df-`).

## Hand read of the PROVEN cards

| Card | Hits read | Hits that hold | Check (a) | Check (b) | Recommendation |
|---|---|---|---|---|---|
| `w4df-adb-approval-new-first-call` | 20 | 20 | No early rows | First-sighting by filter; fair lift 1.44 (1.28 to 1.62) | Show as PARTIAL (borderline) |
| `w4df-adb-approval-new-first-works` | 20 (all 81 by title) | 19 (80 of 81) | No early rows | First-sighting by filter; fair lift 1.50 (1.28 to 1.74), 1.48 after the correction | Show as PARTIAL (borderline) |
| `w4df-adb-approval-new-first-goods-w1095` | 20 (all 43 by title) | 18 (39 of 43) | No early rows | First-sighting by filter; fair lift 1.28 (1.00 to 1.61) | Show as PARTIAL |
| `w4df-adb-pipeline-infra-new-first-call` | 20 | 20 | No early rows | Signal is the first appearance of the number; fair lift 1.61 (1.35 to 1.94) | Holds |
| `w4df-adb-pipeline-infra-new-first-call-d140` | 20 | 20 | No early rows | Same; fair lift 1.52 (1.25 to 1.88) | Holds |
| `w4df-adb-pam-goods-project-call` | 13 (all) | 12 | No early rows | First-sighting by filter; fair lift 1.99 (1.31 to 2.99), 1.84 after the correction | Holds, thin; show 12/40 |
| `w4df-adb-pam-works-project-call` | 11 (all) | 11 | No early rows | First-sighting by filter; fair lift 2.74 (1.56 to 4.62) | Holds, thin |
| `w4df-afdb-approval-site-first-call` | 20 | 20 | No early rows | Not first-sighting; code check is real (18 of 256); fair lift 1.50 (1.36 to 1.65) | Holds |

### Check (a): date spread of the tender files

No file has a few rows far earlier than the rest, so the random-day baseline is not lowered this way.

| Tender file | Calls | First call | Calls in first year | Range per year |
|---|---|---|---|---|
| `w4df-adb-notices.jsonl` | 3,786 | 6 Jan 2017 | 382 | 293 to 458 |
| `w4df-adb-works-notices.jsonl` | 1,517 | 9 Feb 2017 | 115 | 108 to 206 |
| `w4df-adb-goods-notices.jsonl` | 943 | 23 Feb 2017 | 117 | 63 to 117 |
| `w4df-afdb-site-notices.jsonl` | 1,551 | 2 Jan 2019 | 186 | 166 to 243 |

The largest gap among the 40 earliest calls is 34 days (all ADB calls), 13 (works), 17 (goods) and 7 (AfDB).

### Check (b): first-sighting rules and a fair baseline

**What the cards rest on.** Seven of the eight cards carry a "no call yet" filter or start at the first appearance of the project number.
- Their check "code not in a call before the signal" (0 of 184, 0 of 140, 0 of 81, 0 of 123, 0 of 101, 0 of 20, 0 of 17) is empty by construction.
- Their random-day baseline includes days before approval or before the project existed, which are empty for the same reason.
- The ADB lift figures also compare generated names ("ADB project N"): on the first card 139 of 496 were matched by key words to other projects and 139 were not found. Do not rely on them.

**Fair baseline.** I scored every 7th day of each project's active life on which no call had yet been filed under its number. Life runs from the first public day to the closing date in IATI, or six years if there is none. The first public day is the concept document or else approval for the ADB approval and manual cards, the document day for the concept-document cards, and 730 days before approval for AfDB (my assumption). The population is all projects of the kind (for the approval cards all 672, not only the 496 that pass the filter).

| Card | Rule | Fair baseline (project-days) | Lift |
|---|---|---|---|
| approval-new, any call | 117/370 = 31.6% | 14,798/67,376 = 22.0% | 1.44 (1.28 to 1.62) |
| approval-new, works | 81/363 = 22.3% | 11,783/79,365 = 14.8% | 1.50 (1.28 to 1.74) |
| approval-new, goods, 1,095 days | 43/300 = 14.3% | 8,938/79,880 = 11.2% | 1.28 (1.00 to 1.61) |
| concept document | 93/345 = 27.0% | 7,493/44,662 = 16.8% | 1.61 (1.35 to 1.94) |
| concept document, 140 days late | 73/307 = 23.8% | 6,181/39,573 = 15.6% | 1.52 (1.25 to 1.88) |
| manual, goods | 13/40 = 32.5% | 1,060/6,495 = 16.3% | 1.99 (1.31 to 2.99) |
| manual, works | 11/34 = 32.4% | 649/5,501 = 11.8% | 2.74 (1.56 to 4.62) |
| AfDB approval | 141/839 = 16.8% | 20,081/179,202 = 11.2% | 1.50 (1.36 to 1.65) |

**The lift depends on what counts as the project's life.**
- ADB approval, any call:
  - Days in the 730 days before approval score 41.0% (6,523/15,907), higher than approval day itself, because 176 of 672 projects tender before approval.
  - Days 1 to 730 after approval score 22.9% (6,335/27,668); later days 6.5% (1,210/18,631).
  - Against days after approval only, the baseline is 16.3% (7,545/46,299) and the lift 1.94.
- ADB approval, works and goods: against days after approval only, works is 10.8% (lift 2.07) and goods 10.1% (lift 1.42).
- Concept document: life starts at the signal, so the baseline can only be later days of the same projects. Days more than 1,095 after the document score 7.6% (722/9,454). A second control: pipeline projects without an infrastructure title, 13/303 = 4.3% on their own document day.
- Manual cards: any day in the two years after the manual scores about the same as the manual day (goods 874/2,878 = 30.4%, works 505/2,288 = 22.1%). The signal is a two-year state, not a day. Outside those two years it is 5.1% (186/3,617) and 4.5% (144/3,213).
- AfDB:
  - A window wholly before approval scores 12/829 = 1.4%.
  - Against days after approval only, the baseline is 14.2% (12,742/89,967) and the lift 1.19. Approval day is barely better than a later day without a call; the signal is the state "approved, no call yet".

### Reasons for the recommendations

- **approval-new, any call: PARTIAL (borderline).** All 20 hits hold and the 32% rate stands. But the pass rested on an empty code check, and the fair lift is 1.44, under the 1.5 bar. It would hold (1.94) only if pipeline days before approval are left out of the baseline.
- **approval-new, works: PARTIAL (borderline).** 80 of 81 hits hold (22.0%, 18.1% to 26.6%). The fair lift is 1.50, and 1.48 with the corrected count.
- **approval-new, goods, 1,095 days: PARTIAL.** The fair lift is 1.28 with a lower end of 1.00. 4 of 43 first tenders are not goods calls; 41 of 300 projects have a real goods call (13.7%, 10.2% to 18.0%). The window was also chosen after the 730-day card was read.
- **concept document and its 140-day copy: hold.** 40 of 40 hits hold. The fair lifts of 1.61 and 1.52 clear the bar with lower ends of 1.35 and 1.25.
- **manual, goods: holds, thin.** 12 of 13 hits hold, so 12/40 = 30.0% (18.1% to 45.4%). The lift is 1.84 with the corrected count. One hit has a lead of 2 days on an estimated document day.
- **manual, works: holds, thin.** 11 of 11 hits hold on 34 scored events. Two leads are 23 and 31 days on estimated document days.
- **AfDB approval: holds.** 20 of 20 hits hold, 15 read in the notice file and 5 in the page summary. The code check is real: there is no filter, and 18 of 256 projects had a call before approval. The fair lift is 1.50; say plainly that it is a state signal.

### Failures by id

All six are class failures on works or goods cards. No hit failed on date, project or notice type.

- **Works card, 51418-001, adb:503391.** Supply and installation of 30,000 heat pump units: a goods call, not works. No other works call in the window.
- **Goods card, 51240-001, adb:792536.** Package CW-03, construction and rehabilitation of transmission mains: works. No other goods call in the window.
- **Goods card, 54430-001, adb:1080056.** Design, supply and installation of a battery energy storage system: a plant contract, not a goods supply. No other goods call in the window.
- **Goods card, 51077-002, adb:606566.** Design, supply and installation of a waste processing plant: a plant contract. A later goods package (G/04, adb:686081, day 945, title only) keeps the project a hit.
- **Goods card, 55134-001, adb:1069676.** Package CW-02, renovation of classrooms: works. A later goods call (adb:1074366, computer lab equipment, day 965) keeps the project a hit.
- **Manual goods card, 51271-001, adb:734216.** Water treatment plant and pipeline: works. No other goods call in the window.

**Cause of 3 of the 6** (adb:792536, adb:606566, adb:734216): where no notice text was on disk, the class was read from the whole list title, which contains the project name. "Water Supply ... Project" reads as goods and "Irrigation Project" as works. 709 of 943 goods rows and 935 of 1,517 works rows carry a title-only class. Almost all first hits had notice text (39 of 43 goods hits, 78 of 81 works hits), so the hit counts move little, but the works and goods baselines use these labels. The tender lists are not fixed, because a fix needs a re-bench and the cards are frozen.

**Held, with a note:**
- 54173-001, adb:612021 is a request for quotations (an original call for goods).
- 56151-001, adb:996696 is an invitation for bids for a non-consulting service; the any-call rule does not promise a class.
- Design, supply and install contracts for substations and solar plants are counted as works.
- Notices named "extended" or "revised" print the original date, which equals the list date.
- adb:1069636 and adb:1007481 are corrigenda dated to the original day they print.

### What I removed

Nothing. None of the six wrong-class notices backs a bundle of a works or goods card; those cards have no bundles. adb:503391 stays in W4DFA0021 as an any-call hit, with the object quoted as supply and installation and the medical-technology flag n.

## Inter-American Development Bank, KfW, UN Development Business

**Lane lead decision on the IDB hand read.** The reader of this section recommends showing all six PROVEN cards as PARTIAL. We follow that for three (`idb-gpn-no-prior-call-first-works-goods`, `idb-design-consultant-first-works`, `idb-approval-health-science-first-medlab-goods`; caveat files written). We keep the two approval cards and the pipeline card as they are, with the corrected counts (works 188 of 596, goods about 197 of 1,091, pipeline 146 of 499): they start the project clock with no filter, their code check is real (20 of 352, 5 of 375, 2 of 259), and every hit read but three is the same project. They are base rates with a long lead. They show no lift over an agency that already buys (1.05 to 1.19), and we claim none.

## REPORT text: w4-devfinance / iadb-kfw (phase 3, after the audit and the hand read)

State 22:30 UTC, 28 Nov 2026. Every number is measured from the files named at the end; verdicts are the bench cards' verdicts. Cards are from one batched bench call after the last tender-list fix (`bench_p3c.log`) and were not touched by the hand read.

**What the audit changed.**
- **Tender lists:** cleaned in three passes; the third came from reading all 643 distinct hit tender titles by eye.
  - Consultancy, supervision and expression-of-interest notices are out of works and goods.
  - Amendments, extensions and cancellations are no longer tenders; the tender is the first original notice of a procedure.
  - Service contracts, titles that are only the programme name, and general notices or information requests typed as specific are out.
  - 72 notices filed under another country's project number are dropped.
- **Dates:** 5 operations with a 1 January placeholder approval date are dropped (1,425 to 1,420). Approval dates are now marked estimated and scored 30 days late.
- **Cards:** all eight were re-benched; every hit count fell, and idb-gpn-health-science-first-medlab-goods went from PROVEN to PARTIAL.
- **pairs.csv:** cut from 1,547 to 1,246 rows, holding only rule hits (1,231 card hits plus 15 document pairs).
  - W4DFI-P-AR-L1391 now has signal 2023-03-25, first original notice 2023-11-09, lead 229 d.
  - W4DFI-D-CO-T1457 and the other rows the audit named are gone.
  - The medical or instrument flag is set per object: 162 to 84 rows flagged y (vehicles, refrigerated trucks, furniture and linen are n).
- **Bundles:** those with an excluded or re-dated tender were deleted and rebuilt, 520 to 1,376, all valid.
- **Names:** the scrub was widened to titles plus name and to contact lines. A team-leader name printed on old-layout archived IDB pages was removed from 36 pipeline bundles; the builder now removes it at build time.

**What the hand read changed (22:15 UTC task).**
- 120 hits of the six PROVEN cards were read by eye; 107 hold. Section 13 has the table.
- 33 wrong cases were removed from the evidence store and from `pairs.csv` (1,246 to 1,213 rows; 80 flagged y).
- Bundles: 1,376 to 1,343, all valid.
- Cards are unchanged. My recommendation is to show all six PROVEN cards as PARTIAL: they pass on a check that is empty by construction, and no fair baseline gives a lift of 1.5.
- One worked case was replaced (W4DFI-D-GY-L1080, whose signal notice is an IT system).

### 0. Data base (IDB)

- **Source:** IDB open data at `data.iadb.org` (CKAN, CC BY 4.0).
  - Projects: resource `814b7b54-477a-4c25-b3bf-6be05412069d`, 28,198 operations.
  - Procurement notices: resource `856aabfd-2c6a-48fb-a8b8-19f3ff443618`, 38,056 rows, of which 33,360 fall in 2010-02-26 to 2026-11-26.
  - Awards: resource `dd09c605-9cd8-49c5-92dc-191ff6ecdd58`, 159,528 contracts.
  - Per-record URL: `datastore_search` with a filter on `oper_num` or `noticeid`.
- **Join:** the IDB project number (for example GY-L1080) is quoted in every notice; the join is exact.
  - The hand read found 2 of 120 hits where the source files the notice under the wrong project (NI-L1115, HA-T1150).
- **Works/goods split:** only a minority of notices carry the IDB's own category, so the rest are classified from the title.
  - The 20,600 specific notices split into consulting 7,778, amendment/extension/cancellation 3,519, goods 3,308, other 2,927, works 2,514 and services 554.
  - Only the 5,822 original works and goods notices can be a tender.
  - Checked on 645 labelled notices with the label hidden: works precision 0.96, recall 0.82; goods precision 0.96, recall 0.84.
  - Hit rates are lower bounds: some goods titles that mention supervision are lost to the consultancy rule.
  - The hand read found 4 hits whose lead is overstated because an earlier call was classed "other".
- **Bench tender list:** 29,624 rows after cleaning; the medical and laboratory list has 396 rows.
- **Cohort:** 1,420 sovereign investment operations approved 2012-01-01 to 2026-11-27.
- **Placebo:** 273 policy-based loans, which buy nothing.
- **Coverage limit:** the tender list is the IDB's own. Tenders advertised only on a national portal are missing, which is why Mexico, Chile and Colombia look weak.
- **Mis-tagged notices:** 72 specific notices carry a country different from their project's country (neither side regional), for example BA-L1043 with a Bolivian works title. They are dropped.
- **Date basis per family:**
  - Approval families (signals 1, 2, 7): estimated. The date is the Board approval date in the open-data file; publication on that very day is not shown per operation, so the bench scores each signal 30 days later.
  - General-notice and design families (signals 3, 4, 5, 8): published (the notice's publication date).
  - Pipeline family (signal 6): archive capture, an upper bound of publication.
  - Document family (section 9): published, the date printed in the archived document list.
- **Two lead figures for the approval families:** the card counts the lead from the approval date plus 30 days. `pairs.csv` and the worked cases count from the approval date itself, 30 days longer.

### 1. idb-approval-first-works — card PROVEN; reader recommends PARTIAL; kept as a base rate by the lane lead

- **Where public:** the IDB projects dataset, field `apprvl_dt`.
- **Rule:** if the IDB Board approves a sovereign investment operation in a works-heavy sector, expect a works tender quoting the project number within 1,095 days.
- **Signals issued:** 1,420 (all).
- **Followed by tender:** 195 of 596 scoreable in the balanced sector set, 32.7% (CI 29.1–36.6%).
- **Baseline (agency level, card):** 54.5% after the signal, 34.9% on random days for the same agencies, 24.3% for matched agencies, 34.3% in the window before. Lift 1.56 (1.35–1.80) vs random days and 2.28 (1.91–2.73) vs matched.
- **Fair baselines (hand read):**
  - Agencies that already had a works call for another project (n=216): 81.9% after, 68.6% random days, lift 1.19 (1.11–1.29).
  - The same projects on a random day with no call yet: 40.8% against the 32.7% hit rate.
- **Leak:** 20 of 352 codes appear in a call before the signal.
- **Placebo:** 0 of 227 policy-based loans.
- **Out of time (cut 2019-10-25):** 146/418 (34.9%) before, 49/178 (27.5%) after.
- **Median lead:** 522 d on the card (p10 138, p25 310, p75 752, p90 947); 552 d from the approval date itself. Without a window cap the median is 712 d (n=346).
- **Hand read:** 20 of 20 hold. Across all 195 hits, 7 are not the project's first works call (a works call predates the approval); they are removed, leaving 188 (31.5%, CI 27.9–35.4%).
- **Pairs:** 188, all with a bundle; none under 30 d from the approval date.

| Knob: sectors | Hits | Rate | Median lead |
|---|---|---|---|
| Cautious (Transport + Water) | 117/219 | 53.4% | 441 d |
| Balanced | 195/596 | 32.7% | 522 d |
| Wide (all sectors) | 215/1,091 | 19.7% | 543 d |

| Window, all sectors, own count from the approval date | Hits | Rate |
|---|---|---|
| 365 d | 70/1,312 | 5% |
| 730 d | 169/1,207 | 14% |
| 1,095 d | 215/1,104 | 19% |
| 1,460 d | 229/998 | 23% |

- **By sector (card set):** Transport 68/108 (63%), Water 49/111 (44%), Regional integration 3/7, Energy 26/91 (29%), Education 13/58 (22%), Health 16/86 (19%), Tourism 3/17, Urban 9/59 (15%), Agriculture 8/59 (14%).
- **By country (the 14 with most signals):** NI 13/24 (54%), BO 16/32 (50%), PR 10/23 (43%), EC 11/26 (42%), BR 35/84 (42%), PE 8/22, AR 19/53 (36%), HA 15/45 (33%), PN 6/19, UR 7/28 (25%), HO 6/24, RG 5/23, DR 4/19, CO 5/41 (12%).
- **By approval year (works, all sectors):** 2012 25%, 2013 24%, 2014 26%, 2015 25%, 2016 22%, 2017 20%, 2018 19%, 2019 13%, 2020 5%, 2021 9%, 2022 25%, 2023 16%.
- **Awards cross-check:** a works contract within 1,095 d for 293/1,104 (27%).

Worked cases (all bundled):
- **W4DFI-W-GY-L1080:** approved 2022-12-07, "Health Care Network Strengthening in Guyana", Ministry of Health. Predicted a works tender by 2025-12-06. Notice idb:32702 on 2024-04-04, "Design and Build Lethem Hospital in Region No. 9", 484 d.
- **W4DFI-W-UR-L1094:** approved 2014-07-23, Obras Sanitarias del Estado. Notice idb:9009 on 2014-11-20, sanitation works Ciudad de la Costa, 120 d.
- **Miss, W4DFI-W-HO-G1003:** approved 2014-10-06, no works notice.

**Supplier use:** a contractor or building-equipment maker gets about 17 months' notice of a named executing agency's first works package. It is a base rate of about one in three, not a lift over what active agencies do anyway. **Who else sees it:** anyone reading IDB approvals (press releases, open data); not exclusive.

### 2. idb-approval-first-goods — card PROVEN; reader recommends PARTIAL; kept as a base rate by the lane lead

- **Where public:** same dataset and field as signal 1.
- **Rule:** same approval; expect a goods tender quoting the project number within 1,095 days.
- **Signals issued:** 1,420 (all).
- **Followed by tender:** 219 of 1,091, 20.1% (CI 17.8–22.6%).
- **Baseline (card):** 41.7% after, 30.3% random days, 17.8% matched, 27.8% before. Lift 1.38 (1.21–1.57) vs random days and 2.33 (1.96–2.76) vs matched. The lift vs random days is below 1.5; the card passes on the code route, where 5 of 375 codes leak.
- **Fair baselines (hand read):**
  - Agencies already buying goods for another project (n=309): 71.2% after, 67.6% random days, lift 1.05 (0.97–1.14).
  - Same projects, random no-call-yet day: 28.0% against 20.1%.
- **Placebo:** 1 of 227.
- **Out of time (cut 2020-02-28):** 164/765 (21.4%) before, 55/326 (16.9%) after.
- **Median lead:** 599 d on the card (p10 246, p25 379, p75 859, p90 963); 629 d from the approval date. Uncapped median 915 d (n=373).
- **Hand read:** 18 of 20 hold. The failures are a software dashboard on a project with earlier goods calls, and a software-as-a-service licence. With 2 more not-first calls found across all hits, 4 are removed. Projected true hits: about 197 of 1,091 (18%).
- **Pairs:** 215, all with a bundle; none under 30 d. 19 are flagged medical or laboratory.

| Knob: window | Hits | Rate | Median lead |
|---|---|---|---|
| 730 d | 144/1,186 | 12.1% | 455.5 d |
| 1,095 d | 219/1,091 | 20.1% | 599 d |
| 1,460 d | 257/986 | 26.1% | 748 d |

Outside the knob: 365 d gives 54/1,286 (4.2%) and 2,190 d gives 266/811 (32.8%).

- **By sector (the 14 largest):** Science and technology 10/25 (40%), Health 32/86 (37%), Energy 29/91 (32%), State reform 44/145 (30%), Agriculture 16/59 (27%), Water 21/111 (19%), Trade 4/22, Social 21/122 (17%), Education 10/58 (17%), Transport 14/108 (13%), Environment 8/63, Urban 7/59, Private firms 1/34, Financial 0/82.
- **By country (the 14 with most signals):** HO 19/51 (37%), PN 12/36 (33%), PE 16/49 (33%), ES 10/31 (32%), EC 18/58 (31%), BO 13/46 (28%), AR 22/95 (23%), HA 13/57 (23%), DR 8/36, BR 14/154 (9%), UR 5/62 (8%), PR 3/41, ME 3/47, CO 4/79 (5%).

Worked cases (bundled):
- **W4DFI-G-BO-L1078:** approved 2012-11-01, Ministerio de Salud, Bolivia. Notice idb:16470 on 2013-09-12, medical gases plant for Hospital El Alto Norte, 315 d.
- **W4DFI-G-HO-L1105:** approved 2016-09-01. Notice idb:2141 on 2018-08-27, hospital medical equipment for three hospitals, 725 d.
- **W4DFI-G-UR-L1096:** approved 2014-11-12. Notice idb:3421 on 2017-10-18, nuclear magnetic resonance spectrometer, 1,071 d.
- **Miss, W4DFI-G-BR-L1605:** approved 2023-10-13, no goods notice.

**Supplier use:** medical and laboratory makers get the strongest version of this (Science 40%, Health 37%), with one to three years to reach the executing agency before specifications are fixed. Signal 7 narrows it to medical and laboratory titles. **Who else sees it:** same as signal 1.

### 3. idb-gpn-first-works-goods — PARTIAL

- **Where public:** the IDB notices dataset, notice type GENERAL.
- **Rule:** a project's first general procurement notice predicts a works or goods tender with the same project number within 365 days.
- **Signals issued:** 967 (all).
- **Followed by tender:** 310 of 929, 33.4% (CI 30.4–36.5%); 157 goods, 153 works.
- **Baseline:** 43.7% after, 24.4% random days, 12.3% matched, 24.3% before. Lift 1.79 (1.56–2.04) and 3.62 (2.99–4.37).
- **Why PARTIAL:** 75 of 575 codes (13%) were already in a works or goods call on or before the general notice; the limit is 10%. Of the 310 hits, 39 have such an earlier call.
- **Out of time (cut 2020-10-20):** 213/650 (32.8%) before, 97/279 (34.8%) after.
- **Median lead:** 125 d (p10 17, p25 49, p75 237, p90 299). The general notice itself comes a median 350 d after approval (721 projects).
- **Pairs:** 309, all with a bundle; 46 (15%) have a lead under 30 d. One pair (W4DFI-N-NI-L1115) was removed with its twin in signal 4.

| Knob: window | Hits | Rate | Median lead |
|---|---|---|---|
| 180 d | 201/946 | 21.2% | 72 d |
| 365 d | 310/929 | 33.4% | 125 d |
| 730 d | 399/861 | 46.3% | 211 d |

- **By sector (the 14 largest):** Health 36/71 (51%), Transport 54/109 (50%), Energy 39/81 (48%), Education 19/48 (40%), Agriculture 18/46 (39%), Water 45/119 (38%), Science 7/23 (30%), State reform 38/153 (25%), Social 22/89 (25%), Urban 11/48, Environment 10/44, Tourism 3/15, Trade 5/26, Private firms 3/34 (9%).
- **By country (the 14 with most signals):** HO 22/41 (54%), ES 15/28 (54%), PR 16/31 (52%), BO 26/53 (49%), EC 27/56 (48%), HA 15/32 (47%), NI 19/41 (46%), PE 20/44 (45%), AR 31/81 (38%), PN 8/31 (26%), BR 23/126 (18%), RG 5/31, UR 7/45 (16%), CO 5/63 (8%).

Worked cases (bundled):
- **W4DFI-N-EC-L1250:** general notice 2023-11-08, Ministerio de Salud Pública, Ecuador. Notice idb:33754 on 2024-08-27, anthropometric equipment for health facilities, 293 d.
- **W4DFI-N-BH-L1027:** general notice 2012-07-12. Notice idb:22422 on 2013-02-20, aviation security equipment, 223 d.
- **W4DFI-N-AR-L1408:** general notice 2025-09-15, Ministerio de Salud de la CABA. Notice idb:37338 on 2026-04-07, CT scanners (32 and 64 slice), 204 d.
- **Miss, W4DFI-N-HA-L1080:** general notice 2015-04-16.

**Supplier use:** use signal 4, the clean version. **Who else sees it:** readers of the IDB procurement notices page. UN Development Business, which used to republish these, closed on 31 March 2025. I did not verify what commercial aggregators carry.

### 4. idb-gpn-no-prior-call-first-works-goods — card PROVEN; hand read: show as PARTIAL

- **Where public:** as signal 3.
- **Rule:** if a project that has had no works or goods call or award publishes its first general procurement notice, expect a works or goods tender with the same project number within 365 days.
- **Signals issued:** 883 (all).
- **Followed by tender:** 270 of 847, 31.9% (CI 28.8–35.1%); 137 goods, 133 works.
- **Baseline (card):** 42.2% after, 23.1% random days, 13.9% matched, 19.3% before. Lift 1.83 (1.58–2.12) and 3.06 (2.54–3.69).
- **Fair baselines (hand read):**
  - Same projects, a random day between approval and first call with no call yet: 29.8% (244 expected of 820) against 31.8% (261 of 820), lift 1.07.
  - Agencies already buying for another project (n=359): 71.6% after, 56.6% random days, lift 1.27 (1.18–1.36).
- **Leak:** 0 of 495 codes, empty by construction, since the rule filters on "no call yet".
- **Out of time (cut 2020-11-16):** 182/593 (30.7%) before, 88/254 (34.6%) after.
- **Median lead:** 133 d (p10 24, p25 58.5, p75 241, p90 303).
- **Hand read:** 19 of 20 hold. The failure is W4DFI-Q-NI-L1115, a notice filed under the wrong project. Projected true hits: about 257 of 847 (30%).
- **Pairs:** 269, all with a bundle; 35 (13%) have a lead under 30 d.

| Knob: window | Hits | Rate | Median lead |
|---|---|---|---|
| 180 d | 173/863 | 20.1% | 79 d |
| 365 d | 270/847 | 31.9% | 133 d |
| 730 d | 352/781 | 45.1% | 225 d |

- **By sector (the 14 largest):** Transport 48/93 (52%), Energy 34/72 (47%), Health 27/60 (45%), Water 40/105 (38%), Education 17/46 (37%), Agriculture 15/42 (36%), Science 6/21, Social 22/86 (26%), State reform 31/139 (22%), Urban 10/46, Environment 9/43, Trade 5/25, Tourism 3/15, Private firms 3/33 (9%).
- **By country (the 14 with most signals):** ES 15/27 (56%), BO 24/47 (51%), NI 19/40 (48%), HO 17/36 (47%), HA 14/30 (47%), EC 25/54 (46%), AR 30/73 (41%), PE 15/39 (38%), SU 10/26 (38%), PN 5/27, BR 21/115 (18%), RG 5/29, UR 6/41 (15%), CO 5/63 (8%).

Worked cases (bundled):
- **W4DFI-Q-BO-L1028:** general notice 2012-08-27, Gobierno Autónomo Municipal de La Paz. Notice idb:22485 on 2013-06-26, river vaulting works, 303 d.
- **W4DFI-Q-NI-G1002:** general notice 2015-10-02, the Nicaraguan water utility. Notice idb:6670 on 2016-02-03, 36 km of water mains, 124 d.
- **W4DFI-Q-HO-L1072:** general notice 2014-01-24, Honduran health ministry. Notice idb:24486 on 2014-02-07, five pick-ups, 14 d (flag n: vehicles).
- **Miss, W4DFI-Q-BR-L1422:** general notice 2016-02-02, Campo Grande.

**Supplier use:** about four months' warning that a named agency starts buying. This is the "get on the bidder list now" trigger. Against a random day of an approved project that has not tendered yet it adds little (lift 1.07). **Who else sees it:** as signal 3.

### 5. idb-design-consultant-first-works — card PROVEN; hand read: show as PARTIAL, at the border to DEAD

- **Where public:** IDB notices dataset, consulting notices whose title names design, feasibility or engineering studies.
- **Rule:** if a project with no works call publishes its first design or studies consulting notice, expect a works tender with the same project number within 730 days.
- **Signals issued:** 427 (all).
- **Followed by tender:** 57 of 390, 14.6% (CI 11.5–18.5%) on the card.
- **Baseline (card):** 22.7% after, 11.8% random days, 19.5% matched, 10.3% before. Lift 1.92 (1.38–2.66) vs random days; 1.15 (0.86–1.53) vs matched agencies, which is not distinguishable from 1.
- **Fair baselines (hand read):**
  - Same projects, random no-works-call-yet day: 13.2% (50 expected of 379) against 14.5% (55 of 379), lift 1.10.
  - Agencies already tendering works for another project (n=101): 59.4% after, 50.0% random days, lift 1.19 (0.98–1.41).
- **Leak:** 0 of 93, empty by construction.
- **Out of time (cut 2020-04-28):** 39/273 (14.3%) before, 18/117 (15.4%) after.
- **Median lead:** 278 d (p10 99, p25 175, p75 465, p90 535).
- **Hand read:** 14 of 20 hold; the other 37 hits were read by title.
  - Of all 57 hits, 43 hold: 43 of 390, 11.0% (CI 8.3–14.5%). The lower end is under the 10% gate.
  - In 13 failures the signal notice is not a design for works (IT systems, plans, training, a baseline).
  - In 1 the tender is filed under a studies-only grant.
  - The title filter on the signal side is too loose: the word "design" also catches system design.
- **Pairs:** 43, all with a bundle; 3 (7%) have a lead under 30 d.

| Knob: window | Hits | Rate | Median lead |
|---|---|---|---|
| 365 d | 38/412 | 9.2% | 199 d |
| 730 d | 57/390 | 14.6% | 278 d |
| 1,095 d | 70/369 | 19.0% | 432.5 d |

- **By sector (the 14 largest, card counts):** Agriculture 3/8, Tourism 4/13, Education 4/13, Transport 10/36 (28%), Health 6/26 (23%), Urban 3/13, Water 11/49 (22%), Energy 6/45 (13%), Social 3/28, State reform 3/64 (5%), Science 1/22, Environment 0/26, Private firms 0/20, Trade 0/14.
- **By country (the 14 with most signals, card counts):** EC 5/17, HO 5/20 (25%), BO 6/26 (23%), NI 4/18, SU 3/15, PE 6/34 (18%), BA 2/14, GY 2/16, PN 2/18, BL 1/14, CO 2/31, RG 2/33, PR 1/17, JA 0/15.

Worked cases (bundled; all three hold in the hand read):
- **W4DFI-D-HO-L1063:** design notice 2013-03-06, Honduran security ministry, designs for the police technology institute. Notice idb:9599 on 2014-08-15, construction and remodelling works of the same installations, 527 d.
- **W4DFI-D-EC-L1125:** design notice 2016-07-15, Banco de Desarrollo del Ecuador. Notice idb:4319 on 2017-04-10, road widening Lodana–Sucre, 269 d.
- **W4DFI-D-NI-L1083 (replaces GY-L1080):** design notice 2016-07-29, Ministerio de Hacienda y Crédito Público, Nicaragua, design of the market building at the Peña Blanca border crossing. Notice idb:3012 on 2018-01-26, construction of the same building, 546 d.
- **Miss, W4DFI-D-ME-X1011:** design notice 2015-09-19.

**Supplier use:** when the design notice names a building and a works tender follows, the pair is useful: find out who designs it and get specified. As a rule it is thin: about nine in ten such notices do not lead to a works tender on the IDB list inside two years, and no fair lift is distinguishable from 1. **Who else sees it:** consulting firms reading the same list.

### 6. idb-pipeline-entry-first-works-goods — card PROVEN; reader recommends PARTIAL; kept as a base rate by the lane lead (the "before approval" answer)

- **Where public:** the project page on iadb.org is published while the operation is in preparation. Dated here by the first Internet Archive copy, via the Wayback CDX API (27 country codes plus 7 older URL forms). The capture date is an upper bound of publication, so the real lead is at least what is measured.
- **Rule:** if an IDB sovereign investment operation is listed on iadb.org before Board approval, expect a works or goods tender quoting the project number within 1,095 days of the first archived copy.
- **Signals issued:** 703 (all operations first archived before approval, or with no approval yet). Their status now: Implementation 437, Closed 205, Cancelled 44, Preparation 17.
- **Capture precedes approval** by a median 163 d (p25 86, p75 294; n=686).
- **Followed by tender:** 148 of 499, 29.7% (CI 25.8–33.8%); 85 works, 63 goods. First works 99/499 (20%, median 676 d); first goods 81/499 (16%, median 724 d).
- **Baseline (card):** 52.9% after, 39.0% random days, 32.0% matched, 35.3% before. Lift 1.36 (1.16–1.59) and 1.65 (1.39–1.96). The lift vs random days is below 1.5; the card passes on the code route, where 2 of 259 codes leak.
- **Fair baselines (hand read):**
  - Agencies already buying for another project (n=146): 87.0% after, 78.5% random days, lift 1.11 (1.02–1.21).
  - Same projects, random no-call-yet day: 40.8% against 29.7%.
- **Placebo:** 0 of 47 policy-based loans in the pipeline.
- **Out of time (cut 2022-01-22):** 106/350 (30.3%) before, 42/149 (28.2%) after.
- **Median lead:** 660 d (p10 238, p25 465, p75 868, p90 998).
- **Hand read:** 19 of 20 hold. In W4DFI-P-HO-G1006 a works call came 43 days before the first archived page. The all-hits check found one more such case (P-JA-L1072). Both are removed, leaving 146.
- **Pairs:** 146, of which 140 have a bundle; 1 has a lead under 30 d. The six without a bundle are AR-L1339, BL-L1042, BL-L1043, BL-L1044, HA-L1058 and PN-L1147: their archived page does not print the project number, so no exact quote exists.

| Knob: window | Hits | Rate | Median lead |
|---|---|---|---|
| 730 d | 90/571 | 15.8% | 492 d |
| 1,095 d | 148/499 | 29.7% | 660 d |
| 1,460 d | 144/379 | 38.0% | 744 d |

A 2,190 d window gives 136/250 (54.4%).

- **By sector (the 14 largest):** Transport 33/50 (66%), Water 29/61 (48%), Science 5/11, Energy 13/32 (41%), Health 11/28 (39%), Urban 8/32 (25%), State reform 18/73 (25%), Education 9/37 (24%), Agriculture 9/42 (21%), Environment 4/26, Trade 1/8, Social 5/48 (10%), Private firms 1/12, Financial 1/25.
- **By country (the 14 with most signals):** BO 14/26 (54%), BL 8/16, ES 8/17 (47%), HO 8/20 (40%), HA 7/18, AR 18/48 (38%), EC 11/30 (37%), PR 6/18, PE 6/24 (25%), DR 4/16, UR 3/14, BR 16/89 (18%), CO 7/44 (16%), ME 1/14.

Worked cases (bundled; the signal document is the archived page itself):
- **W4DFI-P-NI-G1002:** page archived 2013-05-14, the Nicaraguan water utility. Notice idb:6670 on 2016-02-03, water mains and distribution network, 995 d.
- **W4DFI-P-CO-L1225:** page archived 2017-11-11, Procuraduría General de la Nación. Notice idb:544 on 2019-08-29, end-user computing equipment, 656 d.
- **W4DFI-P-EC-L1289:** page archived 2023-07-19, Banco de Desarrollo del Ecuador. Notice idb:35858 on 2025-08-13, improvement of the Dolores Cacuango – El Quinche road, 756 d.
- **W4DFI-P-AR-L1391 (re-dated by the audit):** page archived 2023-03-25. First original notice idb:31824 on 2023-11-09, prequalification for a new bridge over the Paraná, 229 d.
- **Miss, W4DFI-P-AR-G1002:** page archived 2012-11-25.
- AR-L1408 (CT scanners), a phase-2 worked case, is no longer a card hit here: its 1,095-day window is still open, so the bench does not score it.

Caveats:
- Operations dropped before approval may be missing from the projects dataset; only 1 never-approved operation is in the eligible set.
- For 63 of the 169 bundled pages (old layout) the status line is not shown on the page.
- Old-layout pages print the IDB team leader; that line is removed from every bundle.

**Supplier use:** the earliest public sign (about five months before approval, about 22 months before the first tender) that an agency will get money for a hospital, laboratory or water plant. The value is the lead, not a lift over the agency's normal buying. **Who else sees it:** anyone watching the IDB pipeline pages; no open dated feed of pipeline entries exists, so the dating is the scarce part.

### 7. idb-approval-health-science-first-medlab-goods — card PROVEN; hand read: show as PARTIAL (medical and laboratory slice)

- **Where public:** the IDB projects dataset, field `apprvl_dt`, sector Health or Science and technology.
- **Rule:** if the IDB Board approves a sovereign investment operation in Health or Science and technology, expect a goods tender quoting the project number whose title is medical or laboratory equipment within 1,095 days.
- **Tender list:** 396 original goods notices whose title names a medical or laboratory object (237 medical, 159 laboratory) on 119 projects. It was 802 before the audit.
- **Word list, now per object** (full lists in `scripts/idb_med.py`):
  - Medical: named devices (CT scanners, X-ray, ultrasound, ventilators, incubators, autoclaves, dental units, medical gases and the like). "Medical", "clinical" or "hospital" count only next to an equipment word. Cold chain counts.
  - Laboratory: laboratory equipment, microscopes, spectrometers, chromatographs, analysers, reagents, rapid tests and test kits.
  - Excluded: vehicles, refrigerated trucks, ambulances on their own, hospital furniture, linen, IT equipment, waste and waste water.
- **Limit of the list:** it works on titles. Two flagged objects are loose: digital fabrication laboratories (PE-L1227) and seismic stations (EC-L1285). The list also counts consumables (supplies, reagents, test kits), which the rule text does not promise.
- **Signals issued:** 133 (all Health and Science and technology approvals in the cohort).
- **Followed by tender:** 21 of 111 scoreable, 18.9% (CI 12.7–27.2%) on the card: 15 medical, 6 laboratory.
- **Baseline (agency level, card):** 54.1% after, 46.2% on random days, 36.2% matched, 51.9% in the window before. Lift 1.17 (0.82–1.66) vs random days and 1.48 (0.95–2.33) vs matched agencies; neither is distinguishable from 1. The same health ministries buy medical goods all the time, so the approval adds little over their normal rhythm. The card passes on the code route.
- **Fair baselines (hand read):**
  - Agencies already buying such goods for another project (n=41): 78.0% after, 75.1% random days, 92.7% in the window before, lift 1.04 (0.86–1.27).
  - Same projects, random no-call-yet day: 26.7% against 18.9%.
- **Leak:** 0 of 36 codes, empty by construction.
- **Placebo:** 0 of 12 policy-based loans in the two sectors.
- **Out of time (cut 2020-01-15):** 16/78 before, 5/33 after.
- **Median lead:** 665 d on the card (p10 282, p25 493, p75 886, p90 993); 695 d from the approval date. Every hit is 30 d or more.
- **Hand read:** all 21 hits read (20 in full, 1 by title). 18 hold: 18 of 111, 16.2% (CI 10.5–24.2%). The 3 failures are consumables: medical supplies, PCR test kits and malaria rapid tests.
- **Pairs:** 18, all with a bundle; none under 30 d.

| Knob: window | Hits | Rate | Median lead |
|---|---|---|---|
| 730 d | 13/119 | 10.9% | 493 d |
| 1,095 d | 21/111 | 18.9% | 665 d |
| 1,460 d | 27/102 | 26.5% | 825 d |

Outside the knob: 365 d gives 5/122 and 2,190 d gives 28/85 (32.9%).

- **By sector (card counts):** Health 18/86 (21%), Science and technology 3/25 (12%).
- **By country (card counts):** BO 3/3, GU 3/5, NI 3/10, AR 3/13, HO 2/9, BL 1/4, PN 1/5, ES 1/9, one hit each in GY, JA, PE and UR; none in BR 0/13, CO 0/6, DR 0/4, ME 0/4, BH 0/3, CR 0/3. After the hand read AR has 1 hit that holds and GU 2.
- **By approval year (own count from the approval date, 21/112):** 2012 5/13, 2013 0/6, 2014 2/13, 2015 2/9, 2016 2/6, 2017 1/3, 2018 3/13, 2019 1/15, 2020 2/11, 2021 2/9, 2022 1/8, 2023 0/6.
- **All sectors, same tender list (own count):** 39/1,104 (4%), median lead 740 d. Outside Health the hits sit in Social 5/124, State reform 4/145 and Agriculture 4/60.

Worked cases (bundled, 18 hits and 16 misses):
- **W4DFI-MA-NI-L1143:** approved 2017-12-01, Ministerio de Salud, Nicaragua. Notice idb:639 on 2019-08-09, replacement microscopes for the national network, 616 d.
- **W4DFI-MA-AR-L1181:** approved 2015-06-25. Notice idb:2792 on 2018-03-12, scientific equipment for a dating and archaeometry institute, 991 d.
- **W4DFI-MA-PE-L1068:** approved 2012-01-12. Notice idb:9830 on 2014-07-15, "ADQUISICIÓN DE EQUIPOS DIVERSOS PARA LABORATORIOS", 915 d.
- **Miss, W4DFI-MA-AR-L1312:** approved 2019-07-02, health networks of the Province of Buenos Aires, no medical or laboratory goods notice.
- Other bundled hits: ES-L1144 specialised medical and imaging equipment (523 d), HO-L1195 mobile and fixed ultrasound units (953 d), UR-L1096 NMR spectrometer (1,071 d), BO-L1078 medical gases plant (315 d).

**Supplier use:** about one in six Health or Science approvals leads to a medical or laboratory equipment tender on the IDB list, about 22 months later. That is long enough to reach the executing agency before the specification, but five in six do not appear on the list at all, and agencies that already buy show no lift. **Who else sees it:** as signal 1.

### 8. idb-gpn-health-science-first-medlab-goods — PARTIAL (medical and laboratory slice; was PROVEN)

- **Where public:** the IDB notices dataset, notice type GENERAL, for Health and Science and technology projects.
- **Rule:** if a Health or Science and technology project with no works or goods call or award publishes its first general procurement notice, expect a medical or laboratory equipment goods tender with the same project number within 365 days.
- **Tender list and word list:** as signal 7.
- **Signals issued:** 84 (all).
- **Followed by tender:** 11 of 81 scoreable, 13.6% (CI 7.8–22.7%): 9 medical, 2 laboratory.
- **Why PARTIAL:** the lower end of the hit-rate interval must reach 10% and is 7.8%. With vehicles, furniture and amended notices removed, three of the 14 phase-2 hits fell away.
- **Baseline:** 38.8% after, 29.9% random days, 10.4% matched, 22.5% before. Lift 1.29 (0.75–2.22) vs random days, not distinguishable from 1; lift 3.33 (1.26–8.82) vs matched agencies.
- **Leak:** 0 of 27 codes.
- **Out of time (cut 2021-10-21):** 8/57 before, 3/24 after.
- **Median lead:** 179 d (p10 48, p25 104, p75 240.5, p90 285).
- **Pairs:** 10, all with a bundle; 1 has a lead under 30 d (W4DFI-MG-BO-L1198, 6 d). W4DFI-MG-AR-L1326 (PCR test kits) was removed with its twin in signal 7; 10 of 81 is 12.3% (CI 6.8–21.3%).

| Knob: window | Hits | Rate | Median lead |
|---|---|---|---|
| 180 d | 6/81 | 7.4% | 104 d |
| 365 d | 11/81 | 13.6% | 179 d |
| 730 d | 13/73 | 17.8% | 261 d |

A 1,095 d window gives 21/69 (30.4%).

- **By sector:** Health 11/60 (18%), Science and technology 0/21.
- **By country:** BO 2/3, ES 3/8, GU 1/3, AR 2/9, PN 1/5, HO 1/7, NI 1/8; none in RG 0/7, BR 0/6, CO 0/4, PR 0/3, EC 0/3 and eight more countries with 1–2 signals each.
- **All sectors, same tender list (own count):** 22/847 (3%), median lead 169 d.

Worked cases (bundled, 10 hits and 16 misses; 30 was not possible):
- **W4DFI-MG-BO-L1078:** general notice 2013-06-04. Notice idb:16470 on 2013-09-12, medical gases plant, 100 d.
- **W4DFI-MG-GU-G1002:** general notice 2017-04-04, Guatemalan health ministry. Notice idb:3338 on 2017-11-10, medical equipment for obstetric and neonatal emergencies, 220 d.
- **W4DFI-MG-ES-L1095:** general notice 2018-09-13, Ministerio de Salud, El Salvador. Notice idb:909 on 2019-06-25, supply and installation of dental equipment, 285 d.
- **W4DFI-MG-AR-L1408:** general notice 2025-09-15. Notice idb:37338 on 2026-04-07, CT scanners (32 and 64 slice), 204 d.
- **Miss, W4DFI-MG-NI-L1082:** general notice 2015-06-02, hospitals of the western region.

**Supplier use:** a health project's first general notice gives about six months before the first medical equipment tender, in roughly one case in eight. For Science and technology projects it gave nothing (0 of 21). The sample is too small to rely on. **Who else sees it:** as signal 3.

### 9. Point (7): documents that name the equipment or building before the tender — idb-document-names-object (measured, hand-read sample, no bench card)

- **Where public:** the document list on the IDB project page (Project Profile, Loan Proposal), each row with a publication date. The files were read as Internet Archive copies of the `idbdocs.iadb.org` links; the live host does not resolve.
- **Date basis:** published, the date printed in the document list; the archived page that carries the list proves it was public before the tender.
- **Rule:** if a Project Profile or Loan Proposal published on the IDB project page before any works or goods tender names a building or a piece of equipment, expect a works or goods notice quoting the project number whose title repeats those object words within 1,825 days of the document date.
- **Sample:** 132 operations have a document list on their first archived page (1,000 document rows). With the cleaned tender list, 56 have a Project Profile or Loan Proposal dated before a later works or goods notice (62 before the audit). Text was obtained for 54 (51 Project Profiles, 3 Loan Proposals).
- **Background, as measured in phase 1:** of 218 first archived pipeline pages, 97 list at least one dated document, and the first document precedes approval by a median 224 d.

| Does the document share object words with the first tender title? | Operations | Share of 54 |
|---|---|---|
| At least one object word | 45 | 83% |
| At least two object words anywhere | 34 | 63% |
| A two-word phrase of the title | 20 | 37% |
| Phrase, or two words inside one 250-character passage | 26 | 48% |
| By reading: the object itself is named | 17 | 31% |

- **What the rest of the word matches are:** they name only the programme, the organisation or the sector, or match by chance. Word overlap overstates the result.
- **Buildings versus equipment:** the word rule holds for 19 of 28 first tenders that are works and 7 of 26 that are goods. By reading, the object is named for 15 of the 28 works and 2 of the 26 goods. Project Profiles name the hospital, road or network; they rarely name the equipment.
- **Lead, document to first tender, in the 17 named cases:** median 946 d (range 187 to 2,159).

| Knob: window | Named cases inside the window |
|---|---|
| 1,095 d | 9 of 17 |
| 1,460 d | 12 of 17 |
| 1,825 d | 15 of 17 |

- **Proof of publication before the tender:** in all 15 bundled hits the archived project page that lists the document is dated before the tender.
- **Base rate:** of 118 operations with a listed Project Profile or Loan Proposal and a closed 1,095-day window, 32 (27%) had a works or goods notice inside it. At 730 d it is 11 of 118, at 1,460 d 29 of 76, at 2,190 d 17 of 34.
- **Miss side:** 28 operations with such a document and no works or goods notice within 1,825 days were read. In 12 the document does name a building or equipment; in 16 it names none. Naming an object does not guarantee a tender on the IDB list.
- **Not a hit rate:** the hit sample was chosen from operations that did get a tender, so 15 hits against 12 misses is a count of bundles, not a rate.
- **Pairs:** 15, all with a bundle; none under 30 d; median lead 799 d. Leads: DR-L1147 187, HA-L1143 336, PR-L1164 582, CO-L1242 627, PR-L1190 660, PE-L1279 754, EC-L1283 781, PE-L1268 799, PE-L1252 946, BA-L1053 1,294, BR-L1583 1,300, BO-L1209 1,337, PR-L1162 1,558, CR-J0002 1,574, GU-L1170 1,711.
- **By sector (word rule, 26 of 54):** Energy 5/5, Transport 7/10, Water 4/6, Science 2/3, Agriculture 2/3, Education 2/5, Health 2/5, State reform 2/8, Social 0/4.
- **By country (word rule):** PE 3/3, PR 3/5, RG 2/2, BO 2/3, CO 2/3, GU 2/3, HA 2/4, EC 2/5, ES 2/6, BR 2/8, DR 1/3, GY 1/2, HO 0/2, PN 0/2.

Worked cases (bundled, exact quotes from both sides):
- **W4DFI-X-EC-L1283**, Banco de Desarrollo del Ecuador. Project Profile published 2023-06-16, page 14: "Construcción del subsistema de alcantarillado separado". Notice idb:35788 on 2025-08-05: "Construcción del Subsistema de Alcantarillado Separado S5 y S6 de la Ciudad de Macas, Cantón Morona, Provincia de Morona Santiago". Lead 781 d.
- **W4DFI-X-PR-L1190**, Ministerio de Obras Públicas y Comunicaciones, Paraguay. Project Profile published 2023-07-18, page 1: "FORTALECIMIENTO DE LA RED DE SERVICIOS DEL HOSPITAL SAN ESTANISLAO" (the line breaks after "SAN" in the file). Notice idb:35314 on 2025-05-08: "Diseño y Construcción del Hospital de San Estanislao". Lead 660 d.
- **W4DFI-X-DR-L1147**, Instituto Dominicano de las Telecomunicaciones. Loan Proposal published 2021-06-24, page 14: "adquisición de decodificadores y receptores de la señal digital, su distribución a". Notice idb:27816 on 2021-12-28: "Adquisición, Almacenaje y Distribución de Cajas Convertidoras de Señal Digital a Análoga". Lead 187 d.
- **Closest to medical technology, W4DFI-X-BR-L1583**, Fundo Estadual de Saúde (Sergipe). Project Profile published 2022-03-11, page 4: "(i) la construcción y equipamientos para la Maternidad de embarazo de alto riesgo; (ii) equipamientos para cuatro maternidades en el". Notice idb:36166 on 2025-10-01, construction of the "Maternidade de Alto Risco (Nossa Senhora de Lourdes), em Aracaju/SE". Lead 1,300 d.
- **Outside the window, bundled as misses:** GU-L1171 (distribution networks and lines, tender after 1,848 d) and RG-L1140 (Ecuador–Peru 500 kV interconnection, tender after 2,159 d).
- **Dropped by the audit:** CO-L1271, whose tender was an amendment notice.

**Supplier use:** for buildings, the Project Profile names the hospital, plant or line two to four years before the works tender. An equipment maker can use it to learn which building will need fitting out, not which equipment. The procurement plan would name the equipment, but it sits behind a login. **Who else sees it:** anyone who opens the documents on the project page; the files are no longer reachable on their original host, so the archived copies are the practical route.

### 10. Colombia SECOP II (side result, not a bench rule)

- 2,064 SECOP II processes quote an IDB loan number (41 loans, 36 projects): 1,578 consulting, 282 other, 39 goods, 27 works.
- Of 58 Colombian investment operations approved 2016 or later with a closed 3-year window, 18 had any SECOP II process within 1,095 d and 7 a works or goods one. The IDB list showed a works or goods notice for 13 (phase-2 count, before the tender list was cleaned).
- Median approval → first SECOP II process is 222 d (n=21); → first works or goods process 686.5 d (n=12).

### 11. KfW, GTAI, TED, UNDB

- **KfW project database:** the export has 3,051 projects and no dates. Whole archived copies exist only for 2022-10-20 (2,119 projects) and 2023-06-02 (2,307). Of the current projects, 2,105 were in the 2022 copy, 195 first appear in the 2023 copy and 751 after it.
- **GTAI, recovered from Internet Archive copies:**
  - First archived copy fetched for all 902 KfW tender pages; 898 carry a notice date.
  - 169 were open (deadline shown) at their first copy; 729 already showed an award or cancellation, so they give one stage only.
  - **117 procedures give two dated stages:** an open notice on the first archived copy and an award on the live page.
  - **Lead, first open notice to award shown:** median 314 d (p25 225, p75 465.5, min 46, max 1,125); 102 of 117 are 180 d or more.
  - By kind: works, goods and other 65 procedures, median 286 d; consulting 52, median 358.5 d.
  - By country: Ukraine 8 (214 d), India 7 (367 d), Georgia 7 (461 d), Turkey 5 (199 d), Benin 5 (228 d), Jordan 5 (311 d), China 4 (216 d).
  - By first-notice year: 2022 16 (356 d), 2023 10 (348 d), 2024 43 (379 d), 2025 46 (252 d), 2026 2.
  - The archive's first copy comes a median 19 d after the notice date; notice to deadline is a median 44 d.
  - Of the 169 open at first copy, 48 now show a cancellation notice (28%) and 4 are still open or at another stage.
  - No first notice among the 169 is titled as a prequalification or expression of interest, so GTAI gives no early-notice stage before the tender.
- **Does the project-database first-seen step precede the first tender? NOT MEASURABLE.**
  - There is no shared identifier: GTAI prints a BMZ number on 760 of 898 pages and a KfW reference on 607; the KfW export has neither.
  - Linking by country plus executing-agency name connects 11 of the 117 procedures to a KfW project, 3 of them to exactly one. That is below the 30 asked for.
  - Of the 11: in 5 every linked project was already in the 2022 copy and the notice came later (a lower bound of 1,047 d, median); 5 are mixed; 1 links only to a project first seen after the 2023 copy.
  - Even with a join, 2,119 of 3,051 projects sit in the earliest copy, so the step could only date the minority first seen after 2022-10-20.
- **Verdict:** notice to award is a tender-to-award interval, not a signal before a tender. No signal file, no bench card and no pairs for KfW. As a pre-tender signal, KfW first-seen is not measurable with public data today.
- **Side figure:** in 84 of the 117 procedures the BMZ number starts with a year; the first notice comes a median 5 years after it.
- **TED:** only 25 notices mention KfW, 3 of them outside Germany.
- **UNDB:** DEAD. `devbusiness.un.org` states it "phased down its operations and ceased all activity on its website" on 31 March 2025.

### 12. Blocked, with what was tried

- `www.iadb.org`: HTTP 403 (Cloudflare) by curl from the box and the home IP, and also in a real Chrome on the box.
- `idbdocs.iadb.org`: no DNS record; the documents were read from Internet Archive copies instead.
- `projectprocurement.iadb.org`: 503.
- SEPA procurement plans: `sepa.iadb.org` does not resolve; `iniciativasepa.org` redirects to a login. No procurement plan text was obtained.
- IATI datastore: only 2,007 IDB activities, not used.
- Internet Archive: refuses connections under parallel fetching. One paced worker (at least 1.5 s between requests, back-off on errors) succeeds almost every time. Since the crawling rule of 20:50 UTC only one worker has run.
- GTAI and UNDB by curl: blocked, read in Chrome; GTAI history read from the Internet Archive.
- Six pipeline hits cannot be bundled: the archived page does not print the project number (listed in section 6).

### 13. Hand read of the PROVEN cards (22:15 UTC task)

Seed 20261128, 20 hits per card from all card hits. The failures by id, the two fair baselines in full and the removal list are in the section "Hand read of the PROVEN cards" delivered with this report, and in `removed.json`.

| Card | Hits read | Hits that hold | Check (a): early rows | Check (b): fair lift (agencies already buying) | Recommendation |
|---|---|---|---|---|---|
| idb-approval-first-works | 20 of 195 | 20 | None | 1.19 (1.11–1.29), n=216 | reader recommends PARTIAL; kept as a base rate by the lane lead |
| idb-approval-first-goods | 20 of 219 | 18 | None | 1.05 (0.97–1.14), n=309 | reader recommends PARTIAL; kept as a base rate by the lane lead |
| idb-gpn-no-prior-call-first-works-goods | 20 of 270 | 19 | None | 1.27 (1.18–1.36), n=359; 1.07 vs same projects | Show as PARTIAL |
| idb-design-consultant-first-works | all 57 (20 in full) | 43 | None | 1.19 (0.98–1.41), n=101; 1.10 vs same projects | Show as PARTIAL, at the border to DEAD |
| idb-pipeline-entry-first-works-goods | 20 of 148 | 19 | None | 1.11 (1.02–1.21), n=146 | reader recommends PARTIAL; kept as a base rate by the lane lead |
| idb-approval-health-science-first-medlab-goods | all 21 (20 in full) | 18 | None | 1.04 (0.86–1.27), n=41 | Show as PARTIAL |

- All six are first-sighting rules and pass on "the code is not in tenders before the signal", which is empty by construction.
- For the approval and pipeline rules, a random later day with no call yet scores higher than the signal day (40.8% vs 32.7% for works). These cards are base rates with a long lead, not lifts.
- 33 cases were removed: 13 sample failures, 8 more design signals read by title, 10 hits that are not the project's first call, and 2 twins in the PARTIAL cards.

### Verdicts (verdict = bench card verdict; hand-read recommendation beside it)

The eight IDB signals:
- idb-approval-first-works: PROVEN on the card (195/596, 32.7%, lead 522 d). reader recommends PARTIAL; kept as a base rate by the lane lead (20/20 hold; fair lift 1.19).
- idb-approval-first-goods: PROVEN on the card (219/1,091, 20.1%, lead 599 d). reader recommends PARTIAL; kept as a base rate by the lane lead (18/20 hold; fair lift 1.05).
- idb-gpn-first-works-goods: PARTIAL (310/929, 33.4%, lead 125 d; 13% of codes already in a call).
- idb-gpn-no-prior-call-first-works-goods: PROVEN on the card (270/847, 31.9%, lead 133 d). Hand read: show as PARTIAL (19/20 hold; fair lifts 1.07 and 1.27).
- idb-design-consultant-first-works: PROVEN on the card (57/390, 14.6%, lead 278 d). Hand read: show as PARTIAL, at the border to DEAD (43 of 57 hold, 11.0%; no lift distinguishable from 1).
- idb-pipeline-entry-first-works-goods: PROVEN on the card (148/499, 29.7%, lead 660 d). reader recommends PARTIAL; kept as a base rate by the lane lead (19/20 hold; fair lift 1.11).
- idb-approval-health-science-first-medlab-goods: PROVEN on the card (21/111, 18.9%, lead 665 d). Hand read: show as PARTIAL (18 of 21 hold, 16.2%; fair lift 1.04).
- idb-gpn-health-science-first-medlab-goods: PARTIAL (11/81, 13.6%, lead 179 d; interval lower end 7.8%; 10 hits hold after the hand read).

Others:
- idb-document-names-object: no bench card (hand-read sample of 54 operations; 15 hit and 12 miss bundles)
- KfW project-database first-seen before tender: NOT MEASURABLE (11 of 117 procedures linkable)
- UNDB: DEAD

Pairs and bundles per family after the hand read:

| Family | Card hits | Pairs | With a bundle | Under 30 d | Miss bundles |
|---|---|---|---|---|---|
| idb-approval-first-works | 195 | 188 | 188 | 0 | 12 |
| idb-approval-first-goods | 219 | 215 | 215 | 0 | 13 |
| idb-gpn-first-works-goods | 310 | 309 | 309 | 46 (15%) | 13 |
| idb-gpn-no-prior-call-first-works-goods | 270 | 269 | 269 | 35 (13%) | 13 |
| idb-design-consultant-first-works | 57 | 43 | 43 | 3 (7%) | 12 |
| idb-pipeline-entry-first-works-goods | 148 | 146 | 140 | 1 | 29 |
| idb-approval-health-science-first-medlab-goods | 21 | 18 | 18 | 0 | 16 |
| idb-gpn-health-science-first-medlab-goods | 11 | 10 | 10 | 1 | 16 |
| idb-document-names-object | no card | 15 | 15 | 0 | 12 |
| Total | 1,231 | 1,213 | 1,207 | 86 | 136 |

### Files

- Work dir: `/bulk2/runs/prompthack-viran/work/w4-devfinance/iadb-kfw/` — `scripts/`, `dl/`, `pairs.csv` (1,213 rows, 18 columns), `NOTES.md` (phase-3 and hand-read sections added), `IDEAS.md`
- Phase-3 scripts there: `scripts/idb_common.py` (classifier), `scripts/idb_med.py` (medical and laboratory word lists), `scripts/p3_all.py` (case table, prune, build, pairs, numbers, title scan), `scripts/p3_pipefix.py`, `scripts/p3_pipe_more.py`, `scripts/p3_redact.py`, `scripts/p3_names.py`, `scripts/p3_validate_all.sh`
- Hand-read scripts there: `scripts/hr_info.py`, `scripts/hr_sample.py`, `scripts/hr_base.py`, `scripts/hr_more.py`, `scripts/hr_remove.py`, `scripts/hr_counts.py`
- Hand-read outputs: `/bulk2/runs/prompthack-viran/work/w4-devfinance/iadb-kfw/handread/` — `sample_<card>.txt` (the six reading sheets), `sample_ids.json`, `baselines.json`, `pairs_before_handread.csv`
- Removed bundles: `/bulk3/runs/prompthack-viran/w4-devfinance/iadb-kfw/removed-bundles/` (33 bundles under `<signal_id>/<case_id>/`, plus `removed.json` with a reason per case)
- Outputs in the work dir: `idb_measure.out`, `idb_pipeline.out`, `idb_med.out`, `doc_match.out`, `p3_hit_titles.tsv` (the 643 hit tender titles read by eye), `p3_pairs_summary.json` (state before the hand read), `bench_p3c.log` (final bench), `gtai_stages.json`, `gtai_two_stage.json`, `gtai_kfw_link.json`
- Phase-2 backups there: `cards_phase2/`, `pairs_phase2.csv`, `doc_*_phase2.*`
- Fetched documents: `/bulk2/runs/prompthack-viran/work/w4-devfinance/iadb-kfw/flydocs/docs/` (hits) and `flydocs2/`, `flydocs3/`, `flydocs4/` (misses); archived GTAI pages in `flygtai/pages/`
- Cached archived IDB pages (scratch, raw, never to be shown: they still carry staff names): `/bulk3/runs/prompthack-viran/w4-devfinance/iadb-kfw/wbpages/`
- Signal files: `/home/ubuntu/work/prompthack-viran/hackathon/lab/signals/w4/idb-*.json` (8)
- Tender lists: `/home/ubuntu/work/prompthack-viran/hackathon/lab/corpus_extra/w4df-idb-notices.jsonl` (29,624 rows) and `w4df-idb-medlab-notices.jsonl` (396 rows)
- Cards: `/home/ubuntu/work/prompthack-viran/hackathon/lab/cards/w4/idb-*.json` (8, not edited by the hand read)
- Bundles: `/bulk3/runs/prompthack-viran/evidence/idb-*/W4DFI-*/` (9 signal ids, 1,343 bundles, all valid at 22:24 UTC). The `W4FC-*` folders in the same directories are not from this sub-lane. The `index.json` files there are rebuilt by the evidence lane's loop and listed the 33 removed cases until its next pass.
- Audit file answered: `/bulk2/runs/prompthack-viran/work/w4-devfinance/audit/findings.csv`

## Hand read of the PROVEN cards, in full

Seed 20261128, 20 hits per card drawn from all card hits sorted by case id. Each sheet shows the signal record, the tender record and the project's earlier notices.

| Card | Hits read | Hits that hold | Check (a): early rows | Check (b): first-sighting rule | Recommendation |
|---|---|---|---|---|---|
| idb-approval-first-works | 20 of 195 | 20 | None | Yes; pass rests on an empty check. Fair lift 1.19 | reader recommends PARTIAL; kept as a base rate by the lane lead |
| idb-approval-first-goods | 20 of 219 | 18 | None | Yes. Fair lift 1.05 | reader recommends PARTIAL; kept as a base rate by the lane lead |
| idb-gpn-no-prior-call-first-works-goods | 20 of 270 | 19 | None | Yes ("no call yet" filter). Fair lifts 1.07 and 1.27 | Show as PARTIAL |
| idb-design-consultant-first-works | 20 of 57 (other 37 by title) | 14 of 20; 43 of all 57 | None | Yes ("no works call yet" filter). Fair lifts 1.10 and 1.19 | Show as PARTIAL, at the border to DEAD |
| idb-pipeline-entry-first-works-goods | 20 of 148 | 19 | None | Yes. Fair lift 1.11 | reader recommends PARTIAL; kept as a base rate by the lane lead |
| idb-approval-health-science-first-medlab-goods | 20 of 21 (21st by title) | 17 of 20; 18 of all 21 | None | Yes. Fair lift 1.04 | Show as PARTIAL |

**Check (a), date spread of the tender files.**
- `w4df-idb-notices.jsonl` has 29,624 rows from 2010-02-26 to 2026-11-26.
- Works and goods calls per year: 98 in 2010, 179 in 2011, 534 in 2012, 774 in 2013, then 214 to 462 a year.
- `w4df-idb-medlab-notices.jsonl` has 396 rows, 8 to 51 a year from 2010 to 2026.
- No handful of rows lies far earlier than the rest in either file.
- The two thinner years, 2010 and 2011, come before the first signal (2012). I found no effect on the baseline.

**Check (b), what the pass rests on.**
- All six are first-sighting rules. The approval and pipeline rules start the project's clock; the general-notice and design rules filter on "no call yet".
- All six pass on "the code is not in tenders before the signal". That check is nearly empty by construction: 20 of 352 codes for works, 5 of 375 goods, 0 of 495 general notice, 0 of 93 design, 2 of 259 pipeline, 0 of 36 medical and laboratory.
- The card's agency-level lift has the same flaw: many executing agencies have no call before their first project, so their random days are empty.
- Fair baseline B1: the same projects on a random day of their life with no call yet, same window.
- Fair baseline B2: agency level, only agencies that already had a call of the class for another project before the signal. Random days run from that agency's first call; 20 draws per signal.

| Card | B1: random no-call-yet day vs hit rate | B2: after vs random days (n) | B2 lift |
|---|---|---|---|
| approval-first-works | 40.8% (243 expected of 596) vs 32.7% (195) | 81.9% vs 68.6% (216) | 1.19 (1.11–1.29) |
| approval-first-goods | 28.0% (306 of 1,091) vs 20.1% (219) | 71.2% vs 67.6% (309) | 1.05 (0.97–1.14) |
| gpn-no-prior | 29.8% (244 of 820) vs 31.8% (261 of 820), lift 1.07 | 71.6% vs 56.6% (359) | 1.27 (1.18–1.36) |
| design | 13.2% (50 of 379) vs 14.5% (55 of 379), lift 1.10 | 59.4% vs 50.0% (101) | 1.19 (0.98–1.41) |
| pipeline | 40.8% (204 of 499) vs 29.7% (148) | 87.0% vs 78.5% (146) | 1.11 (1.02–1.21) |
| med/lab approval | 26.7% (30 of 111) vs 18.9% (21) | 78.0% vs 75.1% (41) | 1.04 (0.86–1.27) |

- For the approval and pipeline rules B1 cannot be beaten: the signal is the first day of the clock, and every later no-call-yet day is closer to the call. These cards measure a base rate, not a lift.
- B2 covers only part of each card. The other signals (380 of 596 for works) come from agencies with no earlier call to compare with.
- No fair lift reaches the 1.5 threshold. Three have an interval that includes 1: goods, design, medical and laboratory.

**Recommendation per card.**
- **idb-approval-first-works: reader recommends PARTIAL; kept as a base rate by the lane lead.** 20 of 20 read hits hold and 188 of 195 hits are a true first works call. The fair lift is 1.19 (n=216), not 1.5; it is a base rate of about one in three with a 17-month lead.
- **idb-approval-first-goods: reader recommends PARTIAL; kept as a base rate by the lane lead.** 18 of 20 hold, which projects to about 197 of 1,091 (18%). The card's own lift is 1.38 and the fair lift is 1.05 with an interval that includes 1.
- **idb-gpn-no-prior-call-first-works-goods: show as PARTIAL.** 19 of 20 hold. The fair lifts are 1.07 (same projects, n=820) and 1.27 (agencies already buying, n=359). This is the strongest of the six.
- **idb-design-consultant-first-works: show as PARTIAL, at the border to DEAD.** 43 of 57 hits hold, so the rate is 43 of 390, 11.0% (8.3–14.5%), with the lower end under the 10% gate. In 13 of the 14 failures the signal notice is not a design for works, and no fair lift is distinguishable from 1.
- **idb-pipeline-entry-first-works-goods: reader recommends PARTIAL; kept as a base rate by the lane lead.** 19 of 20 hold and 146 of 148 hits remain. The fair lift is 1.11 (n=146); the value is the lead (660 d), not a lift.
- **idb-approval-health-science-first-medlab-goods: show as PARTIAL.** 18 of 21 hold, 16.2% (10.5–24.2%). The fair lift is 1.04 (0.86–1.27, n=41): the same ministries buy medical goods all the time.

**Failures by id (13 in the samples).**
- W4DFI-G-BA-L1046: the project had goods calls (idb:1252, 2019-04-18) before the approval date 2019-11-27, and the tender is a software dashboard.
- W4DFI-G-BR-L1553: tender idb:32980 is a software-as-a-service licence with implementation services, not goods.
- W4DFI-Q-NI-L1115: tender idb:1961 is water storage tanks for two towns, filed under a crop-diversification project. It is a different purchase; the project number is probably mis-keyed in the source.
- W4DFI-D-AR-L1007: the signal notice is an institutional strengthening plan, not a design for works.
- W4DFI-D-DR-L1035: the signal notice is a tourism quality system.
- W4DFI-D-ES-L1066: the signal notice is the design of a national system.
- W4DFI-D-GY-L1080: the signal notice is an electronic health record system. This was a worked case in my report and is replaced.
- W4DFI-D-PR-L1011: the signal notice is an integrated IT system.
- W4DFI-D-HA-T1150: tender idb:24367 is a transmission line rehabilitation filed under a studies-only grant, so a different line.
- W4DFI-P-HO-G1006: a works call (idb:3525, 2017-09-22) came 43 days before the first archived page (2017-11-04). It passes your three tests literally, but the signal was not ahead of the project's first call.
- W4DFI-MA-AR-L1142: tender idb:8439 is medical supplies, consumables rather than equipment.
- W4DFI-MA-AR-L1326: tender idb:26042 is PCR test kits.
- W4DFI-MA-GU-G1014: tender idb:31224 is malaria rapid tests.

My medical and laboratory word list counts reagents, rapid tests and test kits. The rule text says equipment, so I count those three as failures.

**Found outside the samples (20 more).**
- Design, title read of the other 37 hits: 8 more signal notices are not a design for works.
  - W4DFI-D-ES-L1151 (intranet), D-NI-L1067 (veterinary products control system), D-VE-L1033 (training programme), D-VE-L1036 (organisation model).
  - D-NI-L1049 (programme baseline), D-PE-L1003 (information system model), D-NI-L1039 (land-use plan concept), D-CR-L1032 (port master plan; the tender is a road).
- All-hits check, "the project already had a call of the class on or before the signal date": 10 more.
  - Works: W4DFI-W-BR-L1336, W-BR-L1532, W-GY-G1007, W-HA-L1143, W-NI-L1143, W-PN-L1109, W-PR-L1092.
  - Goods: W4DFI-G-EC-L1155, G-JA-L1072.
  - Pipeline: W4DFI-P-JA-L1072.
  - These pass your three tests literally, but the tender is not the first call the rule promises.
- Rows in the two PARTIAL cards that share a failed tender: W4DFI-N-NI-L1115 (idb:1961) and W4DFI-MG-AR-L1326 (idb:26042).

**Held with a note.**
- Lead overstated because an earlier call was classed "other": W4DFI-W-AR-L1144 (by 142 d), G-HA-L1107, Q-NI-L1068, P-DR-L1141.
- First works call inside the 30-day shift after approval, so the card counts a later one: W4DFI-W-PN-L1147 (19 d), W-HA-L1091.
- Borderline object: W4DFI-G-AR-L1279 (supply and installation of rockfall protection), P-SU-L1070 (datacentre under a census project).
- Not touched: 39 of the 310 hits of idb-gpn-first-works-goods have a call on or before the general notice. That card is already PARTIAL for exactly this, so I left them in.

**What I removed.**
- 33 cases: works 7, goods 4, general notice 1, general notice no-prior 1, design 14, pipeline 2, medical and laboratory approval 3, medical and laboratory general notice 1.
- The bundles moved to `/bulk3/runs/prompthack-viran/w4-devfinance/iadb-kfw/removed-bundles/<signal_id>/<case_id>/`. The list with a reason per case is `removed.json` in that directory.
- The same 33 rows are cut from `pairs.csv`. The backup is `/bulk2/runs/prompthack-viran/work/w4-devfinance/iadb-kfw/handread/pairs_before_handread.csv`.
- Re-validated: all nine evidence directories are valid, 0 invalid.
- `pairs.csv` now holds fewer rows than the cards have hits: 188 vs 195, 215 vs 219, 309 vs 310, 269 vs 270, 43 vs 57, 146 vs 148, 18 vs 21, 10 vs 11.

## About the pairs file

`signals/proof/w4-devfinance-pairs.csv` holds 2,691 pairs from 52 rules. Each row is one signal with the tender that followed it, joined by the rule of its family.

- 2,522 of the 2,691 rows have an evidence bundle with both documents archived (`/bulk3/runs/prompthack-viran/evidence/[signal_family]/[case_id]/`). The other rows come from the same data and the same join, with the two links, but with no archived copy.
- Rows are not additive across rules. Several rules watch the same project at different stages, so 569 tender ids appear in more than one row (1,775 distinct tenders in all). Count pairs per rule, not in total.
- 322 rows have a lead under 30 days, 29 of them 1 day. Those are the plan-line, general-notice and supervision rules, where the signal is a last confirmation and not an early warning.
- Signal dates: a World Bank document carries its disclosure date on the bank site; a World Bank or IDB notice its publication date; a procurement plan line the date of the first plan document that shows it; a pipeline entry at the World Bank the disclosure date of the first project information document, at the other banks the date each bank section states (often the first archived copy of the project page, which can be later than the true day, so those leads are lower bounds). Board approval dates are the bank's own dates; where a row uses one, the note says so.
- Country codes INT, XLA and XXX mark regional projects that cover several countries.
- The medical flag is set per tender object by a word list (medical, laboratory, diagnostic, imaging, sterilisation and similar words), not per rule.

## What to tune, and what to remember

- **Window.** Every card carries the knob at three settings. Pipeline and approval signals need 2 to 4 years; the plan-line and notice signals need 6 to 12 months.
- **Works or goods.** Goods and "any tender" follow approval more often and sooner than works. Works need design first.
- **Open bidding only.** Plan lines under other methods (shopping, direct contracting) never reach the bank site. Leaving them in is what broke the old medical card.
- **"No call yet" filters.** Dropping projects that already published a tender turns a PARTIAL card into PROVEN at four banks (general notice at the World Bank and IDB, project summary at EBRD, approval at ADB). The condition is visible on the day, but it makes a first-sighting rule: against the same projects on their other days with no call yet the gain is small (lift 1.07 to 1.5). We show all of these as PARTIAL. Two rules keep a fair lift over 1.5: the ADB concept document (1.61) and the EBRD general notice (1.8 to 2.0).
- **Plan-line dates.** The World Bank notice date is the date of the record's latest publication, not always the day the call opened. Treat a hit as doubtful when its record is dated within 3 days of its own deadline (247 of 2,317 goods hits, 214 of 1,399 works hits). Where lead matters, use the international-bidding variants (median 69 and 90 days).
- **Sector.** The World Bank API gives no sector for projects approved from mid-2023 on. In the by-sector tables those projects sit under "other". For the open lists we classify health projects by words in the project name and implementing agency (134 of 182 word-matched older projects are in the Health sector).
- **Dates.** A World Bank notice date can be the date of a later revision. Bundles keep only tenders whose bid deadline is after the notice date.
- **Persons.** Notice texts in the evidence bundles had contact lines and names with a title removed by pattern. The archived originals are kept as fetched, so a name can remain inside an original file.
- **Design and supervision word lists.** They are wide. Read by eye, about one design call in seven is not about physical works. Tighten the words before use; the evidence bundles already keep only calls about physical works whose works tender shares at least two rare place or object words with the call (68 of 546 design hits, 403 of 1,837 supervision hits).

## Where this lane contradicts earlier claims

- "Supervision consultant call, then works tender, median 370 days (44 pairs)": on all 2,875 calls the median is 86 days, and at object level the works tender is as often before the call as after it. Confirmation, not lead time.
- "Concept stage to first works tender, median 769 days (150 projects)": the lead holds (762 days), but only 16% of projects show a works tender on the bank site within 3 years.
- Card `wb-procurement-plan-lines-medical`, PARTIAL at 5.8%: that card stays PARTIAL (6% (21 of 360)). Its join was dated by the latest plan (median 227 days late) and mixed all purchase methods. The repaired rule is a new card, `w4df-wbplan-medlab-goods-rfb`: 31% (201 of 647), PROVEN.
- Our own first version of the repaired medical card (33.4%, 303 of 906, reported at the 20:30 checkpoint) was too wide. Read by eye, 104 of 150 sampled lines were a medical or laboratory object (69%); the rest were office IT, vehicles and veterinary goods. Rebuilt on the object words of the line, the card is 31% (201 of 647), median lead 47 days, still PROVEN.
- This lane's own count of PROVEN cards: 40 on the bench, 20 after the hand read. Lowered: every "no call yet" variant except the ADB concept document, the consultant rules, the two health-approval medical cards, and five of the ten plan-line cards (works under any open bidding, date moved nearer, the two cancelled-line cards, first plan).
- Our own earlier claims in this report, cut down by the hand read of 298 hits: the general procurement notice of a fresh project (37%, lift 3.31 on the card) has a fair lift of 1.1 to 1.25; the design call (59%) is the designed works in 4 of 20 hits read; the health-project medical card (19%, 28 of 149) is 15% (23 of 149) once ambulances, medicines and IT are taken out. All three are PROVEN on the bench and shown as PARTIAL. The pipeline health card drops from 24% to 19% (33 of 174) and holds.
- The bench passes the site-level environmental documents (39%) and the any-consultant control (35%). Both pass on the project life cycle alone. The span before the environmental document already holds a works tender in 45% of cases, so we show it as DEAD.
- EIB "pipeline published before board approval" does not lead to a measurable tender signal inside the EU (lift 1.06). The EIB project is not quoted in TED notices.
- UN Development Business is not a usable source any more (stopped 31 March 2025).
