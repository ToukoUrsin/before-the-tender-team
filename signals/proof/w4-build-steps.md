# w4-build-steps: construction chains step by step (design -> works -> building systems -> fit-out)

Lane w4-build-steps, wave 4. Status: final, 23:04 UTC, 28 Nov 2026. Every number is counted from the files named in each section; "card" means the Signal Lab bench card. The verdict given here is the card's verdict, except where the hand check below found that the card does not hold: those are shown as PARTIAL, with a caveat file in hackathon/wave4/caveats/.

## In short

- Six construction chains were scored as complete lists, hits and misses: 63 bench cards; 26 say PROVEN, and after the hand check 14 are shown as PROVEN, 33 as PARTIAL, 16 as DEAD (12 caveat files). Every card that said PROVEN was then read by hand (20 hits drawn at random per card) and checked for two baseline traps (thin early rows in the tender file; "first sighting" rules, where days before the signal are empty by construction).
- **PROVEN and still standing after the hand check:**
  - France, architect call for a named building on BOAMP -> works call within 24 months: 26% (3,776 of 14,370) against 4.5% for the same buyers on random days, median lead 435 days. 19 of 20 hits read are the same building. Fair count without the first-sighting filter: 25.8% in the two years after the call against 6.3% in the two years before. The cuts for schools (31%) and for sports halls and pools (33%) stand too.
  - France, first works call -> a further works call 15 to 365 days later: 41% (1,778 of 4,381), median 90 days. 18 of 20 right. Fair count: 37.7% in days 15 to 365 against 10.8% in days 366 to 730.
  - France, design contest on TED -> works call in months 18 to 36: 13% (115 of 863) against 7.8%, median lead 861 days. 18 of 20 right. A narrow pass: lift 1.69 with the interval starting at 1.24, and the window was set after seeing the leads (it holds on the later half of the contests: 16%).
  - World Bank, prequalification notice -> contract award notice for the same contract within 3 years: 22% (93 of 431; 89 after the hand read), median 643 days. 19 of 20 right.
  - Italy, ministry school ranking lists -> works lot under the listed project code within 24 months: 70% (2,631 of 3,777), median lead 223 days. 20 of 20 hits read are right; of the unfunded rows of the same lists 3 of 146 and 96 of 729 got a works lot. Design lot under a project code -> works lot under the same code within 24 months: 34% for buildings (9,796 of 28,538), median 177 days; 20 of 20 right. It is a first sighting, so it proves the share and the lead, not a lift; counted fairly the first works lot comes in year 1 for 28.1%, in year 2 for 6.9%, in year 3 for 3.0%. Hospital device order -> room works under the device's code within 24 months: 31% (470 of 1,536), median 340 days; 19 of 20 right; about three in four are direct awards.
- **The first works call opens a two-year season; it does not date the next lot.** The cards say PROVEN (Germany: systems lot within 12 months 51%, finishing lot 42%; EU-wide on TED where the first works procedure has no such lot: systems 16%, finishing 12%), but the signal is a first sighting, so the card's baseline is empty by construction. Counted fairly, year 1 against year 2 after the first works call: Germany, systems lot 52% against 34% (278 and 183 of 534), finishing lot 44% against 37%; EU-wide, systems call 15% against 12% (194 and 153 of 1,253), Germany on TED 33% against 31% (of 371), finishing call 11% against 12% (of 1,299). Shown as PARTIAL. As a watch list it is good: within 24 months a separate systems call comes for 21% of the buildings EU-wide (261 of 1,253) and 45% in Germany (167 of 371).
- **Fit-out: no dated rule stands.** The EU-wide card (13% within 24 months of the first works call) does not survive reading: 6 of 20 hits are fit-out for that building, so the real rate is about 4%; shown as PARTIAL. Germany 19% (99 of 534; PARTIAL), France 2.6% (DEAD), Ireland after "On Site" 14% (14 of 101), post-primary schools 36% (12 of 33; PARTIAL on small numbers), Italy nursery furniture grant list -> furniture lot under the same code within 150 days 46% (306 of 666; PARTIAL).
- **DEAD:** Germany planning call -> works call (16% against 18% on random days); EU-wide TED design contest, architect call and architect award watched from day 0 (lift 0.26 to 1.09); Ireland "Stage 3 (Tender)" (the tender is already out).
- **PARTIAL:** Ireland "Stage 2b" -> main works tender within 24 months: 21% (24 of 113), median 330 days, fair lift about 1.5. World Bank works prequalification -> any works invitation of the same project: 64% on the card, but 16 of 20 hits are another contract of the project and other works projects of the same age reach 60% too.

## Hand check of the PROVEN cards

Per card: 20 hits drawn at random and read (signal text against tender text). (a) = are there thin early rows in the tender file; (b) = is the signal a first sighting by construction, and what does a fair count show. Details in each chain's section and in /bulk2/runs/prompthack-viran/work/w4-build-steps/eu/handread.md.

| Card | Hits read, right | (a) early rows | (b) first sighting, fair count | Shown as |
|---|---|---|---|---|
| w4bs-fr-architect-call-works | 19 of 20 | none (19,342 to 35,004 rows a year, 2017 to 2026) | yes; 25.8% after against 6.3% in the 730 days before, ratio 4.1 | PROVEN |
| w4bs-fr-architect-call-works-school | 19 of 20 | none | ratio 5.9 | PROVEN |
| w4bs-fr-architect-call-works-sports-pool | 20 of 20 | none | ratio 7.6 | PROVEN |
| w4bs-fr-architect-call-works-college-lycee | 11 of 20 | none | 27.0% after against 12.8% before, ratio 2.1 | PARTIAL |
| w4bs-fr-architect-call-works-hospital-ehpad | 17 of 20 | none | ratio 5.1 | PARTIAL (on the line of 15% wrong) |
| w4bs-fr-architect-call-works-housing | 17 of 20 | none | ratio 2.4 | PARTIAL (on the line) |
| w4bs-fr-architect-call-works-public-other | 17 of 20 | none | ratio 4.0 | PARTIAL (on the line) |
| w4bs-fr-works-call-more-works | 18 of 20 (37 of 40) | none | yes; 37.7% in days 15 to 365 against 10.8% in days 366 to 730, ratio 3.5 | PROVEN |
| w4bs-de-works-tga | 16 of 20 same building, 13 the right trade | none (first row 2022-04-09, 3,535 to 9,301 rows a month) | yes; 52% in year 1 against 34% in year 2, ratio 1.5 | PARTIAL |
| w4bs-de-works-finishing | 19 of 20 same building, 12 interior finishing | none | yes; 44% against 37%, ratio 1.2 | PARTIAL |
| w4bs-iewb-wb-prequal-contract-award | 19 of 20 | not relevant (exact contract reference) | run backwards: 1 of 529 notices has an earlier award, 158 a later one | PROVEN |
| w4bs-iewb-wb-prequal-works-project-invitation | 16 of 20 are another contract of the project | fails: 257 of 16,563 works rows are before 2017 | 60% after, 46% in the two years after the window, 60% for other works projects of the same age | PARTIAL |
| w4bs-eu-design-contest-works-fra-m18-36 | 18 of 20 | none (shared TED corpus from 2021-01-04) | no | PROVEN |
| w4bs-eu-design-contest-works-fra-kind-m18-36 | same sample: 18 of 20 | none | no | PROVEN |
| w4bs-eu-first-works-fitout | 6 of 20 | none | year 1 131, year 2 130 of 1,692 | PARTIAL |
| w4bs-eu-first-works-systems-apart | 16 of 20 | none | yes; year 1 194 (15%), year 2 153 (12%) of 1,253 | PARTIAL |
| w4bs-eu-first-works-systems-apart-deu | 17 of 20 | none | yes; year 1 123 (33%), year 2 115 (31%) of 371 | PARTIAL |
| w4bs-eu-first-works-finishing-apart | 19 of 20 | none | yes; year 1 147 (11%), year 2 150 (12%) of 1,299 | PARTIAL |
| w4bs-it-school-ranking-works | 20 of 20 | none (71,351 works-lot rows in 2019 up to 165,728 in 2025) | exact code from a dated list; unfunded rows of the same lists: 3 of 146 and 96 of 729 got a works lot, against 82.9% and 89.7% of the funded rows | PROVEN |
| w4bs-it-school-ranking-works-anylot | 20 of 20 | none | same | PROVEN |
| w4bs-it-design-lot-works-buildings | 20 of 20 | none | yes: proves share and lead, not a lift; first works lot in year 1 / 2 / 3: 28.1% / 6.9% / 3.0% | PROVEN |
| w4bs-it-design-lot-works-buildings-anylot | 19 of 20 | none | same | PROVEN |
| w4bs-it-design-lot-works-schools | 20 of 20 | none | same | PROVEN |
| w4bs-it-design-lot-works-infrastructure | 19 of 20 | none | same | PROVEN |
| w4bs-it-design-lot-works-health | 63 of 66 the same project, but 14 not works on a health building | none | same | PARTIAL |
| w4bs-it-device-order-room-works | 19 of 20 | none | yes: share and lead only; by year 15.9% / 14.3% / 2.4% | PROVEN |

Wrong cases found were taken out of the evidence bundles and the pairs file (Germany 22, World Bank 38, Italy 17, France 1, EU 13).

## When to move, by kind of supplier

| Chain | What to watch | Works contractor | Technical building systems | Fit-out |
|---|---|---|---|---|
| 1. Germany (TED + federal notice service) | planning-service call naming a building, then the first works lot | works call for 9.6% within 12 months, 19.9% within 24, 29.0% within 36; median 545 days (277 to 782). A watch list, not a date. | once the first works lot is out: systems lot the same day or later within 12 months for 61.3%, on a later day for 51.1% (median 121 days). Card: 51% within 12 months, median lead 80 days, but shown PARTIAL: on the fair count the lot comes in year 1 for 52% and in year 2 for 34%, so watch for 24 months. Finishing lot: card 42%, median lead 153 days; year 1 44%, year 2 37% | once the first works lot is out: supply call for 16.3% within 12 months, 30.8% within 24, 41.8% within 36; median 336 days |
| 2. France (BOAMP) | architect call naming a building (the council's programme approval comes a median 16 days before it, 12 cases) | works call for 10.1% within 12 months, 26.3% within 24, 33.9% within 36; median 505 days (334 to 702) | lots are in the works call itself; a further works call (later or relaunched lots) follows for 41.1% within a year, median 91 days | separate supply call for 3.1% within 36 months of the works call; median 484 days |
| 3. Ireland (Department of Education school list) | "Stage 2b" first shown, then "On Site" | main works tender for 12.3% within 1 year and 22.4% within 2 (median 330 days). "Stage 3 (Tender)" is printed after the tender is out. | inside the main works contract (one contractor) | after "On Site": supply call for 8.7% within 1 year, 15.1% within 2; median 309 days; post-primary schools 12 of 33 (36%). It comes before "Completed". |
| 4. World Bank | prequalification notice for a works contract | a works invitation in the same project follows for 120 of 188 (64%), median 276 days, but 16 of 20 are another contract and other works projects of the same age reach 60% too (shown PARTIAL). The invitation for the same contract is public for only 32 of 463 (6.9%): it goes to the prequalified firms. Award notice for the same contract: 93 of 431 within 3 years, median 643 days. | subcontract: the prequalification notice is the last public moment to join a bidder | not timed |
| 5. Italy (national tender register, project code) | first lot under a project code is a design service | works lot under the same code for 41.9% within 12 months, 52.5% within 24; median 172 days (not counting direct awards: 30.0% within 24 months, median 253 days) | separate systems lot under the same code for 3.2% within 24 months; median 352 days | supply lot under the same code for 3.0% within 24 months of the works lot; median 750 days. Best: community health houses 17.2%, canteens 11.0%, hospitals 10.0% |
| 6. EU-wide (TED) | design contest (France) or architect call naming a building, then the first works lot | France, design contest: works call in months 18 to 36 for 13% (card PROVEN, lift 1.69, median lead 861 days; 18 of 20 hits read are right). All countries: contest 9.6% within 3 years, median 774 days; architect call 15.7% within 2 years, 23.5% within 4, median 602 days | systems lot around day 700 (architect call) or 900 (contest). After the first works lot, where that procedure has no systems lot: a separate systems call in year 1 for 15% and in year 2 for 12% (Germany 33% and 31%); a finishing call 11% and 12%. Watch the buyer for 24 months (21% of buildings, Germany 45%); the card's 12-month rule is shown PARTIAL. Title-only count on all buildings: 10.4% within 12 months (Germany 26.5%, Austria 29.7%), median 191 days | no lead from the design step. After the first works lot: the card says 13% within 24 months, but only 6 of 20 hits read are fit-out for that building: about 4% (shown PARTIAL); median 327 days (furniture 496) |

## All bench cards of this lane

| Signal file | Verdict | Signals | Scoreable | Came true | Same buyers, random days | Lift | Lead |
|---|---|---|---|---|---|---|---|
| w4bs-de-plan-fitout | **PARTIAL** | 3225 | 1293 | 5.8%: 75 of 1293 | n/a | n/a | median 575.0 days |
| w4bs-de-plan-works | **DEAD** | 3225 | 2210 | 16%: 356 of 2210 | 18% | 0.88 (0.71 to 1.10) | median 344.5 days |
| w4bs-de-plan-works-tedonly | **DEAD** | 2823 | 2745 | 11%: 313 of 2745 | 12% | 0.93 (0.80 to 1.08) | median 385.0 days |
| w4bs-de-tgaplan-tgaworks | **PARTIAL** | 1230 | 896 | 11%: 99 of 896 | 12% | 1.10 (0.74 to 1.64) | median 461.0 days |
| w4bs-de-works-finishing | **PARTIAL** (card says PROVEN; see hand check) | 1036 | 803 | 42%: 338 of 803 | 13% | 3.21 (2.64 to 3.90) | median 153.0 days |
| w4bs-de-works-fitout | **PARTIAL** | 1036 | 534 | 19%: 99 of 534 | 12% | 1.64 (1.02 to 2.63) | median 301.0 days |
| w4bs-de-works-tga | **PARTIAL** (card says PROVEN; see hand check) | 1036 | 803 | 51%: 410 of 803 | 12% | 4.34 (3.55 to 5.31) | median 80.0 days |
| w4bs-eu-architect-award-works | **DEAD** | 21720 | 13363 | 11%: 1518 of 13363 | 13% | 0.86 (0.79 to 0.95) | median 407.0 days |
| w4bs-eu-architect-call-works-deu | **DEAD** | 6595 | 4240 | 11%: 451 of 4240 | 12% | 0.90 (0.79 to 1.02) | median 427.0 days |
| w4bs-eu-architect-call-works-first-sight | **DEAD** | 16898 | 10973 | 7.8%: 854 of 10973 | 7.3% | 1.09 (0.96 to 1.23) | median 497.0 days |
| w4bs-eu-architect-call-works-fra | **DEAD** | 3860 | 2611 | 8.4%: 219 of 2611 | 9.2% | 0.93 (0.77 to 1.12) | median 511.0 days |
| w4bs-eu-architect-call-works-late | **DEAD** | 19757 | 9109 | 15%: 1346 of 9109 | 13% | 0.91 (0.65 to 1.26) | median 730.0 days |
| w4bs-eu-architect-call-works | **DEAD** | 19757 | 12649 | 11%: 1391 of 12649 | 12% | 0.87 (0.79 to 0.95) | median 434.0 days |
| w4bs-eu-design-contest-works-deu | **DEAD** | 871 | 649 | 2.9%: 19 of 649 | 11% | 0.26 (0.15 to 0.44) | median 438.0 days |
| w4bs-eu-design-contest-works-first-sight | **DEAD** | 4060 | 2922 | 3.8%: 112 of 2922 | 7.1% | 0.54 (0.42 to 0.69) | median 560.5 days |
| w4bs-eu-design-contest-works-fra-kind-m18-36 | **PROVEN** | 1063 | 579 | 15%: 84 of 579 | 7.7% | 1.80 (1.24 to 2.62) | median 836.0 days |
| w4bs-eu-design-contest-works-fra-m12-36 | **PARTIAL** | 1544 | 863 | 14%: 119 of 863 | 6.3% | 1.80 (1.15 to 2.83) | median 860.0 days |
| w4bs-eu-design-contest-works-fra-m18-36 | **PROVEN** | 1544 | 863 | 13%: 115 of 863 | 7.8% | 1.69 (1.24 to 2.31) | median 861.0 days |
| w4bs-eu-design-contest-works-fra | **DEAD** | 1544 | 1149 | 5.8%: 67 of 1149 | 8.6% | 0.64 (0.46 to 0.90) | median 591.0 days |
| w4bs-eu-design-contest-works-late-fra | **PARTIAL** | 1544 | 553 | 17%: 93 of 553 | n/a | n/a | median 941.0 days |
| w4bs-eu-design-contest-works-late | **PARTIAL** | 4435 | 1518 | 15%: 222 of 1518 | n/a | n/a | median 971.0 days |
| w4bs-eu-design-contest-works-m18-36 | **PARTIAL** | 4435 | 2375 | 11%: 257 of 2375 | 8.6% | 1.23 (1.02 to 1.49) | median 859.0 days |
| w4bs-eu-design-contest-works | **DEAD** | 4435 | 3148 | 5.5%: 172 of 3148 | 9.5% | 0.56 (0.46 to 0.68) | median 501.5 days |
| w4bs-eu-design-contest-works-other | **DEAD** | 2020 | 1350 | 6.4%: 86 of 1350 | 9.8% | 0.69 (0.52 to 0.91) | median 419.5 days |
| w4bs-eu-first-works-finishing-apart | **PARTIAL** (card says PROVEN; see hand check) | 2536 | 1906 | 12%: 225 of 1906 | 2.9% | 4.01 (3.01 to 5.33) | median 141.0 days |
| w4bs-eu-first-works-finishing | **PARTIAL** | 3381 | 2519 | 16%: 391 of 2519 | 2.9% | 5.35 (4.20 to 6.83) | median 126.0 days |
| w4bs-eu-first-works-fitout | **PARTIAL** (card says PROVEN; see hand check) | 3381 | 1692 | 13%: 214 of 1692 | 6.0% | 2.19 (1.71 to 2.81) | median 281.0 days |
| w4bs-eu-first-works-systems-apart-deu | **PARTIAL** (card says PROVEN; see hand check) | 741 | 539 | 33%: 178 of 539 | 6.3% | 5.19 (3.68 to 7.33) | median 161.0 days |
| w4bs-eu-first-works-systems-apart-fra | **PARTIAL** | 471 | 377 | 12%: 44 of 377 | 1.0% | 10.32 (3.88 to 27.44) | median 95.0 days |
| w4bs-eu-first-works-systems-apart | **PARTIAL** (card says PROVEN; see hand check) | 2464 | 1839 | 16%: 286 of 1839 | 3.0% | 5.17 (3.91 to 6.84) | median 156.5 days |
| w4bs-eu-first-works-systems | **PARTIAL** | 3381 | 2519 | 19%: 467 of 2519 | 2.9% | 6.39 (5.03 to 8.13) | median 127.0 days |
| w4bs-fr-architect-call-works-college-lycee | **PARTIAL** (card says PROVEN; see hand check) | 1224 | 1209 | 27%: 324 of 1209 | 9.6% | 2.79 (2.29 to 3.40) | median 495.0 days |
| w4bs-fr-architect-call-works-hospital-ehpad | **PARTIAL** (card says PROVEN; see hand check) | 1171 | 1128 | 26%: 298 of 1128 | 3.1% | 8.33 (5.95 to 11.67) | median 426.5 days |
| w4bs-fr-architect-call-works-housing | **PARTIAL** (card says PROVEN; see hand check) | 1251 | 1207 | 13%: 162 of 1207 | 2.6% | 5.12 (3.53 to 7.43) | median 433.0 days |
| w4bs-fr-architect-call-works | **PROVEN** | 14800 | 14370 | 26%: 3776 of 14370 | 4.5% | 5.80 (5.35 to 6.29) | median 435.0 days |
| w4bs-fr-architect-call-works-public-other | **PARTIAL** (card says PROVEN; see hand check) | 6997 | 6802 | 25%: 1710 of 6802 | 4.4% | 5.72 (5.08 to 6.44) | median 418.5 days |
| w4bs-fr-architect-call-works-school | **PROVEN** | 2626 | 2526 | 31%: 790 of 2526 | 4.4% | 7.03 (5.82 to 8.50) | median 454.0 days |
| w4bs-fr-architect-call-works-sports-pool | **PROVEN** | 1531 | 1498 | 33%: 492 of 1498 | 4.4% | 7.40 (5.79 to 9.46) | median 422.5 days |
| w4bs-fr-programme-approval-architect-call | **PARTIAL** | 96 | 73 | 16%: 12 of 73 | 0.8% | 11.93 (1.67 to 85.26) | median 16.0 days |
| w4bs-fr-programme-approval-works-call | **PARTIAL** | 96 | 48 | 10%: 5 of 48 | 1.0% | 5.50 (0.68 to 44.63) | median 592.0 days |
| w4bs-fr-works-call-fit-out | **DEAD** | 4663 | 3671 | 2.6%: 94 of 3671 | 0.3% | 7.37 (4.12 to 13.18) | median 408.0 days |
| w4bs-fr-works-call-more-works | **PROVEN** | 4663 | 4381 | 41%: 1778 of 4381 | 2.2% | 18.15 (14.88 to 22.15) | median 90.0 days |
| w4bs-iewb-ie-completed-fitout | **PARTIAL** | 103 | 103 | 2.9%: 3 of 103 | 2.8% | 1.03 (0.24 to 4.46) | median 175.0 days |
| w4bs-iewb-ie-onsite-fitout | **PARTIAL** | 113 | 101 | 14%: 14 of 101 | 1.3% | 8.13 (1.76 to 37.59) | median 292.5 days |
| w4bs-iewb-ie-onsite-fitout-post-primary | **PARTIAL** | 36 | 33 | 36%: 12 of 33 | 3.1% | 8.25 (1.64 to 41.63) | median 334.5 days |
| w4bs-iewb-ie-prestage1-design-team | **PARTIAL** | 144 | 134 | 3.0%: 4 of 134 | 0.6% | 3.38 (0.50 to 23.05) | median 178.0 days |
| w4bs-iewb-ie-stage2a-main-works | **PARTIAL** | 146 | 118 | 9.3%: 11 of 118 | 2.9% | 2.91 (0.96 to 8.87) | median 564.0 days |
| w4bs-iewb-ie-stage2b-main-works | **PARTIAL** | 135 | 113 | 21%: 24 of 113 | 2.1% | 8.35 (2.56 to 27.26) | median 329.5 days |
| w4bs-iewb-ie-stage3-main-works | **DEAD** | 116 | 116 | 0.9%: 1 of 116 | 3.6% | 0.32 (0.05 to 1.99) | median 144.0 days |
| w4bs-iewb-wb-prequal-contract-award | **PROVEN** | 529 | 431 | 22%: 93 of 431 | 15% | 2.65 (2.04 to 3.44) organisation level, for reference: the hit above needs the exact code | median 643.0 days |
| w4bs-iewb-wb-prequal-same-contract-invitation | **PARTIAL** | 529 | 463 | 6.9%: 32 of 463 | 16% | 4.35 (3.47 to 5.45) organisation level, for reference: the hit above needs the exact code | median 352.5 days |
| w4bs-iewb-wb-prequal-works-project-invitation | **PARTIAL** (card says PROVEN; see hand check) | 241 | 188 | 64%: 120 of 188 | 8.6% | 7.20 (4.50 to 11.53) | median 276.0 days |
| w4bs-it-design-lot-works-buildings-anylot | **PROVEN** | 39018 | 28538 | 57%: 16390 of 28538 | 98% | 1.02 (1.01 to 1.02) organisation level, for reference: the hit above needs the exact code | median 139.0 days |
| w4bs-it-design-lot-works-buildings | **PROVEN** | 39018 | 28538 | 34%: 9796 of 28538 | 88% | 1.03 (1.02 to 1.04) organisation level, for reference: the hit above needs the exact code | median 177.0 days |
| w4bs-it-design-lot-works-health | **PARTIAL** (card says PROVEN; see hand check) | 3949 | 3116 | 28%: 878 of 3116 | 92% | 1.05 (1.04 to 1.07) organisation level, for reference: the hit above needs the exact code | median 269.0 days |
| w4bs-it-design-lot-works-infrastructure | **PROVEN** | 44304 | 30026 | 30%: 8878 of 30026 | 86% | 1.04 (1.03 to 1.04) organisation level, for reference: the hit above needs the exact code | median 238.0 days |
| w4bs-it-design-lot-works-schools | **PROVEN** | 26632 | 19232 | 37%: 7105 of 19232 | 89% | 1.03 (1.02 to 1.04) organisation level, for reference: the hit above needs the exact code | median 152.0 days |
| w4bs-it-device-order-room-works | **PROVEN** | 1577 | 1536 | 31%: 470 of 1536 | 99% | 1.01 (1.01 to 1.02) organisation level, for reference: the hit above needs the exact code | median 339.5 days |
| w4bs-it-nursery-furniture-ranking-fitout | **PARTIAL** | 666 | 666 | 46%: 306 of 666 | 23% | 3.05 (2.63 to 3.54) organisation level, for reference: the hit above needs the exact code | median 90.5 days |
| w4bs-it-room-works-device-supplies | **DEAD** | 577 | 534 | 14%: 77 of 534 | 61% | 1.54 (1.43 to 1.65) organisation level, for reference: the hit above needs the exact code | median 118.0 days |
| w4bs-it-school-ranking-works-anylot | **PROVEN** | 3777 | 3777 | 85%: 3218 of 3777 | 98% | 1.02 (1.01 to 1.02) organisation level, for reference: the hit above needs the exact code | median 229.0 days |
| w4bs-it-school-ranking-works | **PROVEN** | 3777 | 3777 | 70%: 2631 of 3777 | 91% | 1.06 (1.05 to 1.08) organisation level, for reference: the hit above needs the exact code | median 223.0 days |
| w4bs-it-works-lot-fitout-buildings | **PARTIAL** | 23436 | 15236 | 4.6%: 694 of 15236 | 62% | 1.29 (1.27 to 1.31) organisation level, for reference: the hit above needs the exact code | median 457.5 days |

Evidence bundles written (folder /bulk3/runs/prompthack-viran/evidence/<signal>/):

| Signal | Hit | Miss | Open |
|---|---|---|---|
| w4bs-de-plan-fitout | 26 | 12 | 4 |
| w4bs-de-plan-works | 34 | 12 | 4 |
| w4bs-de-tgaplan-tgaworks | 34 | 12 | 4 |
| w4bs-de-works-finishing | 34 | 11 | 3 |
| w4bs-de-works-fitout | 27 | 11 | 2 |
| w4bs-de-works-tga | 31 | 11 | 3 |
| w4bs-eu-design-contest-works-fra-m18-36 | 56 | 14 | 8 |
| w4bs-eu-design-contest-works-late | 43 | 12 | 0 |
| w4bs-eu-first-works-finishing-apart | 30 | 10 | 2 |
| w4bs-eu-first-works-fitout | 46 | 13 | 6 |
| w4bs-eu-first-works-systems-apart | 34 | 11 | 4 |
| w4bs-eu-first-works-systems-apart-deu | 30 | 8 | 3 |
| w4bs-fr-architect-call-works | 40 | 12 | 6 |
| w4bs-fr-programme-approval-architect-call | 13 | 12 | 4 |
| w4bs-fr-programme-approval-works-call | 7 | 12 | 4 |
| w4bs-fr-works-call-fit-out | 40 | 12 | 5 |
| w4bs-fr-works-call-more-works | 33 | 12 | 5 |
| w4bs-iewb-ie-onsite-fitout | 11 | 12 | 5 |
| w4bs-iewb-ie-stage2b-main-works | 22 | 12 | 5 |
| w4bs-iewb-wb-prequal-contract-award | 33 | 12 | 4 |
| w4bs-iewb-wb-prequal-same-contract-invitation | 20 | 12 | 4 |
| w4bs-iewb-wb-prequal-works-project-invitation | 0 | 12 | 4 |
| w4bs-it-design-lot-works-buildings | 81 | 28 | 10 |
| w4bs-it-design-lot-works-buildings-anylot | 81 | 28 | 10 |
| w4bs-it-design-lot-works-health | 36 | 12 | 4 |
| w4bs-it-design-lot-works-infrastructure | 38 | 11 | 3 |
| w4bs-it-design-lot-works-schools | 32 | 12 | 4 |
| w4bs-it-device-order-room-works | 33 | 12 | 4 |
| w4bs-it-nursery-furniture-ranking-fitout | 32 | 12 | 0 |
| w4bs-it-school-ranking-works | 46 | 21 | 0 |
| w4bs-it-school-ranking-works-anylot | 46 | 21 | 0 |

## What contradicts an earlier claim

- w4-asset-age said the German planning tender dates the later works tender for the same building. Measured: it names the building but does not date the works call (middle half 277 to 782 days; card lift below 1). Chain 1.
- w4-asset-age said that in Italy the room works for a new scanner are tendered under the device's project code months before delivery, so a works notice quoting a device code tells which hospital is about to install what. On the complete list of 1,856 device codes, 542 have a works lot under the code; for 24 of them it came on or before the device order, for the rest after it, a median 340 days later, and only 7% of device codes get a works lot that is not a direct award. So the works notice is no early sign of the device purchase; the device order is the early sign of the room works. Chain 5.
- w4-devfinance said a World Bank prequalification notice is followed by the invitation within two years for 74%, median 101 days. 126 of the 737 notices filed as prequalification are ordinary bid invitations. For real works prequalifications: an invitation in the same project for 64% (120 of 188), median 276 days; a public invitation for the same contract for 6.9% (32 of 463). Chain 4.
- w4-asset-age gave Ireland "Stage 2b" -> works tender as 9.0% within one year and 19.3% within two on TED alone, and placed fit-out after completion. With eTenders added it is 12.3% and 22.4%, and the fit-out call comes while the project is "On Site", before "Completed". Chain 3.
- The Irish list's "Stage 3 (Tender)" is not a warning: 11.0% of projects had their works tender in the year before the list first showed Stage 3, 1.0% in the year after. The warning is "Stage 2b". Chain 3.
- w4-decisions-text said the French architect call comes a median 52 days after the council act and the works call about a year later. Measured on the Brittany acts: the architect call comes a median 16 days after the act and the works call about two years after it (5 of 52 within 730 days, median 675 days). Chain 2.
- The fit-out step measured on TED (10.0%) and in Finland (12.2%) does not carry to BOAMP: 3.1% within 36 months of the works call. Chain 2.
- Design contests and architect awards were expected to be the natural early signal for works. On the bench the EU-wide versions are DEAD (lift 0.26 to 1.09): the works call comes in years two to four, so a random later day of the same buyer catches it as often. Only France, watched in months 18 to 36 after the contest, passes. Chain 6.
- w3-construction-chain gave Germany 13.2% of buildings with a fit-out call after a works call. With the federal notice service added it is 30.8% within 24 months of the first works call. Chain 1.


## Chain 1. Germany

## Germany: planning call for a named building -> works calls, trade by trade

Helper "de" of lane w4-build-steps. Written 2026-11-28 22:23 UTC. Every number below is counted from the files named at the end. "Card" means the Signal Lab bench card.

### In short
- We listed every German planning-service call from 2021 to 2024 that names one building. Headline list: 3225 buildings (2823 first seen on TED, 402 first seen on the national notice service).
- A works call from the same buyer naming the same building followed within 12 months for 308 of 3225 (9.6%), within 24 months for 625 of 3138 (19.9%), within 36 months for 643 of 2221 (29.0%). Median 545 days, middle half 277 to 782 days.
- The planning call tells you WHICH building will be built. It does not tell you WHEN. The bench marks the three planning rules DEAD or PARTIAL for that reason: for the same buyer and building, a random day is followed by a works call as often as the planning day.
- The first works call is the better clock, but weaker than the bench says. The bench marks two rules that start there PROVEN (first works call -> building-systems works within 12 months; first works call -> interior-finishing works within 12 months). We show both as PARTIAL after our own hand check: the signal is by construction the first notice of the building site, so the bench baseline is too low; counted fairly the first year beats the second year 1.5 times (systems) and 1.2 times (finishing), and 13 and 12 of 20 hits read by hand are the predicted trade for the same building. First works call -> fit-out supply call within 24 months is PARTIAL on the card.
- Our own count: once the first works call is out, a building-systems lot follows within 12 months for 515 of 840 (61.3%) (strictly later than that first call: 429 of 840 (51.1%)), an interior-finishing lot for 444 of 840 (52.9%), a fit-out supply call for 137 of 840 (16.3%) (24 months: 176 of 571 (30.8%)).
- The national list matters. Of 636 buildings with a works call within 24 months, 319 had one on TED and 317 had one only on the national list. Scored on TED alone the 24-month odds are 10.0% instead of 19.9%.
- The year-built statement is not a useful knob here (see "Year built").

### Verdicts (bench cards)

| signal | verdict | signals in file | scoreable | came true | random-day baseline | lift (95% interval) | same time before | matched buyers | median lead |
|---|---|---|---|---|---|---|---|---|---|
| w4bs-de-plan-works | **DEAD** | 3225 | 2210 | 356 (16.1%) | 18.4% (n=768) | 0.88 (0.71 to 1.10) | 9.4% | 0.1% | 344.5 days |
| w4bs-de-plan-works-tedonly | **DEAD** | 2823 | 2745 | 313 (11.4%) | 12.4% (n=2414) | 0.93 (0.80 to 1.08) | 3.8% | 0.1% | 385.0 days |
| w4bs-de-tgaplan-tgaworks | **PARTIAL** | 1230 | 896 | 99 (11.1%) | 12.4% (n=316) | 1.10 (0.74 to 1.64) | 4.5% | 0.0% | 461.0 days |
| w4bs-de-plan-fitout | **PARTIAL** | 3225 | 1293 | 75 (5.8%) | n/a (n=0) | not measurable | n/a | 0.1% | 575.0 days |
| w4bs-de-works-tga | **PARTIAL (card says PROVEN; we do not trust it, caveat written)** | 1036 | 803 | 410 (51.1%) | 11.7% (n=803) | 4.34 (3.55 to 5.31) | 5.3% | 0.1% | 80.0 days |
| w4bs-de-works-finishing | **PARTIAL (card says PROVEN; we do not trust it, caveat written)** | 1036 | 803 | 338 (42.1%) | 13.1% (n=803) | 3.21 (2.64 to 3.90) | 3.0% | 0.1% | 153.0 days |
| w4bs-de-works-fitout | **PARTIAL** | 1036 | 534 | 99 (18.5%) | 11.6% (n=199) | 1.64 (1.02 to 2.63) | 5.9% | 0.1% | 301.0 days |

How to read it. "Came true" counts signals whose window is closed and inside the tender list (from 9 April 2022). "Random-day baseline" is the same buyer and the same building name on random days outside the signal window. "Same time before" is the same length of time just before the signal. "Matched buyers" is similar buyers without the signal, tested with the same building name.

- w4bs-de-plan-works: **DEAD**. no better than the same organisations on a random day: lift 0.88, interval 0.71 to 1.10, a lift of 1.5 is ruled out
- w4bs-de-plan-works-tedonly: **DEAD**. no better than the same organisations on a random day: lift 0.93, interval 0.80 to 1.08, a lift of 1.5 is ruled out
- w4bs-de-tgaplan-tgaworks: **PARTIAL**. fails: hit rate (11%, 95% interval 9.2% to 13% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.10 (95% interval 0.74 to 1.64) over a baseline of 12%; need 1.5 with the lower end above 1.2)
- w4bs-de-plan-fitout: **PARTIAL**. fails: hit rate (5.8%, 95% interval 4.7% to 7.2% (lower end must reach 10%)); fails: beats the same organisations on random days (no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window))
- w4bs-de-works-tga: **PARTIAL (card says PROVEN; we do not trust it, caveat written)**. Card: passes every fixed threshold. Our caveat: The signal is by construction the first works call naming the building, so the card's baselines (12% on random days, 5% before) are too low and the lift of 4.3 cannot be trusted: counted on our own list, 278 of 534 buildings (52%) got a building-systems call in days 1-365 after the first works call against 183 (34%) in days 366-730, a ratio of 1.5. Read by hand, 16 of 20 random hits name the same building project and 13 of 20 are really a building-systems call for it; 3 of the 20 came on the same day as the signal.
- w4bs-de-works-finishing: **PARTIAL (card says PROVEN; we do not trust it, caveat written)**. Card: passes every fixed threshold. Our caveat: The signal is by construction the first works call naming the building, so the card's lift of 3.2 cannot be trusted: counted on our own list, 237 of 534 buildings (44%) got a finishing call in days 1-365 after the first works call against 195 (37%) in days 366-730, a ratio of 1.2. Read by hand, 19 of 20 random hits are the same building project, but only 12 of 20 are an interior finishing call (the rest are carpentry, window or shell calls caught by the word filter).
- w4bs-de-works-fitout: **PARTIAL**. fails: beats the same organisations on random days (lift 1.64 (95% interval 1.02 to 2.63) over a baseline of 12%; need 1.5 with the lower end above 1.2)

Why the planning rules fail the random-day test. Works calls for one building are spread over one to five years. A random day for the same buyer and building therefore also has a works call inside the next 24 months. The signal still beats "same time before" and beats matched buyers by a very wide margin. So: the planning call is a good list of buildings and a poor date.

### Where the data is public
- TED, the EU notice site: https://ted.europa.eu . Notice page https://ted.europa.eu/en/notice/-/detail/NUMBER-YEAR . Free search API https://api.ted.europa.eu/v3/notices/search . Reuse is free (EU reuse notice, source to be named).
- German federal notice service: https://oeffentlichevergabe.de . Free monthly export https://oeffentlichevergabe.de/api/notice-exports?pubMonth=YYYY-MM&format=csv.zip . One notice as XML: https://oeffentlichevergabe.de/api/notices/ID . Notices from 9 April 2022 on. Open data; check the terms on the site before resale.
- No login, no fee, no key for either.

### The rules in one sentence each
- w4bs-de-plan-works: If a German public buyer publishes a planning-service call (CPV 71) whose title names a building, expect a works call (CPV 45) from the same buyer naming the same building within 24 months.
- w4bs-de-plan-works-tedonly: If a German public buyer publishes a planning-service call (CPV 71) on TED whose title names a building, expect a works call (CPV 45) on TED from the same buyer naming the same building within 24 months.
- w4bs-de-tgaplan-tgaworks: If a German public buyer publishes a planning-service call for technical building systems (TGA: HLS, ELT) naming a building, expect a works call (CPV 45) for heating, ventilation, sanitary, electrical, lift or building-automation works from the same buyer naming the same building within 24 months.
- w4bs-de-plan-fitout: If a German public buyer publishes a planning-service call (CPV 71) whose title names a building, expect a supply call for furniture, kitchen, AV/IT, lab, medical or sports equipment (CPV 39, 33, 38, 30, 32, 37, 4221) from the same buyer naming the same building within 36 months.
- w4bs-de-works-tga: If a German public buyer publishes the first works call (CPV 45) naming a building it tendered planning services for, expect a works call for heating, ventilation, sanitary, electrical, lift or building-automation works from the same buyer naming the same building within 12 months.
- w4bs-de-works-finishing: If a German public buyer publishes the first works call (CPV 45) naming a building it tendered planning services for, expect a works call for interior finishing (drywall, screed, flooring, painting, joinery, doors) from the same buyer naming the same building within 12 months.
- w4bs-de-works-fitout: If a German public buyer publishes the first works call (CPV 45) naming a building it tendered planning services for, expect a supply call for furniture, kitchen, AV/IT, lab, medical or sports equipment (CPV 39, 33, 38, 30, 32, 37, 4221) from the same buyer naming the same building within 24 months.

How a building is recognised. The planning title must hold a kind-of-building word (Schule, Kita, Feuerwehr, Sporthalle ...) and a name word next to it that at most 5 German buyers use in notice titles (a place, a street, a school name). The later call counts when the same buyer uses that name word and the kind of building again. Code reused from w3-construction-chain (ted_chain.py).

### Step table: first planning call -> next step (TED + national list)

Odds are counted only over buildings whose window is closed on 27 Nov 2026. Median and middle half are days from the planning call to the first such call, for calls inside 36 months.

| next step | within 12 months | within 24 months | within 36 months | median days | middle half |
|---|---|---|---|---|---|
| any works call | 308 of 3225 (9.6%) | 625 of 3138 (19.9%) | 643 of 2221 (29.0%) | 545 | 277 to 782 |
| (a) shell and structure | 198 of 3225 (6.1%) | 431 of 3138 (13.7%) | 493 of 2221 (22.2%) | 643 | 357 to 828 |
| (b) technical building systems | 150 of 3225 (4.7%) | 337 of 3138 (10.7%) | 406 of 2221 (18.3%) | 624 | 355 to 849 |
| (c) interior finishing | 127 of 3225 (3.9%) | 286 of 3138 (9.1%) | 357 of 2221 (16.1%) | 677 | 391 to 886 |
| (d) fit-out supplies | 71 of 3225 (2.2%) | 144 of 3138 (4.6%) | 168 of 2221 (7.6%) | 645 | 324 to 849 |

Same, counted on TED alone (what a TED-only reader sees):

| next step | within 12 months | within 24 months | within 36 months | median days | middle half |
|---|---|---|---|---|---|
| any works call | 152 of 3225 (4.7%) | 315 of 3138 (10.0%) | 385 of 2221 (17.3%) | 644 | 330 to 847 |
| (a) shell and structure | 109 of 3225 (3.4%) | 244 of 3138 (7.8%) | 319 of 2221 (14.4%) | 682 | 397 to 858 |
| (b) technical building systems | 82 of 3225 (2.5%) | 168 of 3138 (5.4%) | 245 of 2221 (11.0%) | 735 | 396 to 906 |
| (c) interior finishing | 66 of 3225 (2.0%) | 146 of 3138 (4.7%) | 211 of 2221 (9.5%) | 729 | 420 to 941 |
| (d) fit-out supplies | 39 of 3225 (1.2%) | 81 of 3138 (2.6%) | 95 of 2221 (4.3%) | 556 | 292 to 857 |

Only planning calls from 9 April 2022 on (the national list covers their whole window): any works within 24 months 430 of 2213 (19.4%) with both lists, 205 of 2213 (9.3%) on TED alone; within 36 months 362 of 1296 (27.9%) against 209 of 1296 (16.1%).

Planning call -> first works call: median 619 days, middle half 298 to 889 days (1036 buildings reached a works call).
Chain, buildings with a closed 36-month window: 2221 planning calls -> 643 reach a works call -> 464 of those get a building-systems works call -> 227 get a fit-out supply call after the first works call.

### Step table: first works call -> next step

1036 buildings of the list reached a works call. Clock starts at the first works call naming the building. "Same day or later" counts lots published together with the first one. "Strictly later" counts only later days; that is the usable warning.

| next step | reading | within 6 months | within 12 months | within 24 months | within 36 months | median days | middle half |
|---|---|---|---|---|---|---|---|
| (a) shell and structure | same day or later | 654 of 934 (70.0%) | 617 of 840 (73.5%) | 445 of 571 (77.9%) | 269 of 328 (82.0%) | 0 | 0 to 22 |
| (a) shell and structure | strictly later | 464 of 934 (49.7%) | 503 of 840 (59.9%) | 384 of 571 (67.3%) | 238 of 328 (72.6%) | 67 | 21 to 197 |
| (b) technical building systems | same day or later | 459 of 934 (49.1%) | 515 of 840 (61.3%) | 387 of 571 (67.8%) | 244 of 328 (74.4%) | 45 | 0 to 175 |
| (b) technical building systems | strictly later | 350 of 934 (37.5%) | 429 of 840 (51.1%) | 337 of 571 (59.0%) | 215 of 328 (65.5%) | 121 | 30 to 248 |
| (c) interior finishing | same day or later | 366 of 934 (39.2%) | 444 of 840 (52.9%) | 362 of 571 (63.4%) | 223 of 328 (68.0%) | 110 | 2 to 278 |
| (c) interior finishing | strictly later | 304 of 934 (32.5%) | 400 of 840 (47.6%) | 337 of 571 (59.0%) | 210 of 328 (64.0%) | 162 | 58 to 312 |
| (d) fit-out supplies | same day or later | 82 of 934 (8.8%) | 137 of 840 (16.3%) | 176 of 571 (30.8%) | 137 of 328 (41.8%) | 311 | 88 to 516 |
| (d) fit-out supplies | strictly later | 66 of 934 (7.1%) | 124 of 840 (14.8%) | 168 of 571 (29.4%) | 132 of 328 (40.2%) | 336 | 152 to 527 |

Is that more than chance? Buildings whose first works call lies between 9 April 2023 and 27 Nov 2025 (n=636): number with such a call in the 12 months AFTER the first works call against the 12 months BEFORE it. (a) shell and structure 377 after, 33 before; (b) technical building systems 308 after, 26 before; (c) interior finishing 298 after, 24 before; (d) fit-out supplies 79 after, 18 before. The first works call is by definition the first works call after the planning call, so the three works lines are low before it by construction. The fair line is fit-out: supply calls are about four times as frequent after as before.

First works call -> next step by kind of building (strictly later days; our own count):

| kind of building | buildings with a first works call | systems lot within 12 months | finishing lot within 12 months | fit-out supply call within 12 months | within 24 months |
|---|---|---|---|---|---|
| school | 481 | 198 of 391 (50.6%) | 177 of 391 (45.3%) | 59 of 391 (15.1%) | 80 of 272 (29.4%) |
| sports hall or pool | 117 | 52 of 102 (51.0%) | 56 of 102 (54.9%) | 10 of 102 (9.8%) | 16 of 64 (25.0%) |
| kindergarten | 115 | 46 of 93 (49.5%) | 51 of 93 (54.8%) | 19 of 93 (20.4%) | 25 of 65 (38.5%) |
| fire or rescue station | 81 | 41 of 58 (70.7%) | 43 of 58 (74.1%) | 3 of 58 (5.2%) | 6 of 27 (22.2%) |
| library or culture | 69 | 27 of 52 (51.9%) | 25 of 52 (48.1%) | 12 of 52 (23.1%) | 12 of 35 (34.3%) |
| laboratory or research | 40 | 14 of 32 (43.8%) | 10 of 32 (31.2%) | 2 of 32 (6.2%) | 3 of 21 (14.3%) |
| hospital | 28 | 14 of 26 (53.8%) | 10 of 26 (38.5%) | 11 of 26 (42.3%) | 13 of 23 (56.5%) |
| town hall or office | 28 | 9 of 22 (40.9%) | 8 of 22 (36.4%) | 3 of 22 (13.6%) | 2 of 14 (14.3%) |
| university or college | 27 | 12 of 23 (52.2%) | 4 of 23 (17.4%) | 3 of 23 (13.0%) | 5 of 18 (27.8%) |
| police, court or prison | 24 | 6 of 18 (33.3%) | 7 of 18 (38.9%) | 1 of 18 (5.6%) | 3 of 14 (21.4%) |
| all kinds, new build or extension | 556 | 233 of 438 (53.2%) | 216 of 438 (49.3%) | 64 of 438 (14.6%) | 95 of 298 (31.9%) |
| all kinds, renovation | 240 | 102 of 199 (51.3%) | 102 of 199 (51.3%) | 28 of 199 (14.1%) | 35 of 140 (25.0%) |
| all kinds, type not stated | 240 | 94 of 203 (46.3%) | 82 of 203 (40.4%) | 32 of 203 (15.8%) | 38 of 133 (28.6%) |
| first works call on TED | 487 | 218 of 370 (58.9%) | 192 of 370 (51.9%) | 56 of 370 (15.1%) | 83 of 237 (35.0%) |
| first works call on national list | 549 | 211 of 470 (44.9%) | 208 of 470 (44.3%) | 68 of 470 (14.5%) | 85 of 334 (25.4%) |

Re-published lots: 485 of 6473 later works calls inside 12 months carry the same title as the first works call. For 56 of 759 buildings every later call repeats that title, so at most that many "followed" buildings are only a repeat of the same lot.

### Before against after the planning call
- 12 months each side, both lists, planning calls 9 Apr 2023 to 31 Dec 2024 (n=1542): any works call 156 after, 97 before; (a) shell and structure 100 after, 52 before; (b) technical building systems 71 after, 45 before; (c) interior finishing 58 after, 39 before; (d) fit-out supplies 29 after, 30 before.
- 24 months each side, TED only, planning calls Jan 2023 to Nov 2024 (n=1676): any works call 167 after, 57 before; (a) shell and structure 135 after, 46 before; (b) technical building systems 80 after, 32 before; (c) interior finishing 73 after, 35 before; (d) fit-out supplies 35 after, 31 before.
- Half-years around the planning call, TED only (n=1676): buildings with a works call in half-years -4, -3, -2, -1: 27, 24, 27, 33. In half-years +1, +2, +3, +4: 52, 60, 88, 107. The count rises steadily; there is no sharp step.
- 209 of 3225 buildings already had a works call naming them before the planning call (running sites, repairs). Fit-out supply calls are as frequent before as after the planning call: the planning call does not time fit-out.

### The knob at three settings

Knob 1, how long we wait (bench cards):

| signal | setting | window days | came true | hit rate | lift over random days | median lead |
|---|---|---|---|---|---|---|
| w4bs-de-plan-works | cautious | 365 | 192 of 2297 | 8.4% | 0.60 (0.50 to 0.71) | 133.0 days |
| w4bs-de-plan-works | balanced | 730 | 356 of 2210 | 16.1% | 0.88 (0.71 to 1.10) | 344.5 days |
| w4bs-de-plan-works | wide | 1095 | 366 of 1293 | 28.3% | not measurable (window too long for a random-day test) | 551.5 days |
| w4bs-de-plan-works-tedonly | cautious | 365 | 149 of 2822 | 5.3% | 0.55 (0.45 to 0.67) | 111.0 days |
| w4bs-de-plan-works-tedonly | balanced | 730 | 313 of 2745 | 11.4% | 0.93 (0.80 to 1.08) | 385.0 days |
| w4bs-de-plan-works-tedonly | wide | 1095 | 381 of 1950 | 19.5% | not measurable (window too long for a random-day test) | 632.0 days |
| w4bs-de-tgaplan-tgaworks | cautious | 365 | 43 of 931 | 4.6% | 0.51 (0.36 to 0.72) | 126.0 days |
| w4bs-de-tgaplan-tgaworks | balanced | 730 | 99 of 896 | 11.1% | 1.10 (0.74 to 1.64) | 461.0 days |
| w4bs-de-tgaplan-tgaworks | wide | 1095 | 99 of 451 | 21.9% | not measurable (window too long for a random-day test) | 579.0 days |
| w4bs-de-plan-fitout | cautious | 730 | 71 of 2210 | 3.2% | 0.94 (0.60 to 1.45) | 328.0 days |
| w4bs-de-plan-fitout | balanced | 1095 | 75 of 1293 | 5.8% | not measurable (window too long for a random-day test) | 575.0 days |
| w4bs-de-plan-fitout | wide | 1460 | 45 of 471 | 9.6% | not measurable (window too long for a random-day test) | 696.0 days |
| w4bs-de-works-tga | cautious | 180 | 329 of 897 | 36.7% | 3.46 (2.81 to 4.26) | 47.0 days |
| w4bs-de-works-tga | balanced | 365 | 410 of 803 | 51.1% | 4.34 (3.55 to 5.31) | 80.0 days |
| w4bs-de-works-tga | wide | 730 | 318 of 534 | 59.6% | 4.23 (2.97 to 6.03) | 98.0 days |
| w4bs-de-works-finishing | cautious | 180 | 219 of 897 | 24.4% | 2.05 (1.66 to 2.53) | 63.0 days |
| w4bs-de-works-finishing | balanced | 365 | 338 of 803 | 42.1% | 3.21 (2.64 to 3.90) | 153.0 days |
| w4bs-de-works-finishing | wide | 730 | 295 of 534 | 55.2% | 3.86 (2.65 to 5.61) | 196.0 days |
| w4bs-de-works-fitout | cautious | 365 | 84 of 803 | 10.5% | 1.62 (1.16 to 2.25) | 174.5 days |
| w4bs-de-works-fitout | balanced | 730 | 99 of 534 | 18.5% | 1.64 (1.02 to 2.63) | 301.0 days |
| w4bs-de-works-fitout | wide | 1095 | 76 of 291 | 26.1% | not measurable (window too long for a random-day test) | 441.0 days |

Knob 2, how strictly the building is named (our own count, any works call):

| setting | buildings | within 24 months | within 36 months | TED, 12 months after / before |
|---|---|---|---|---|
| cautious (used in the bench files): name word used by at most 5 buyers, and the kind of building also in the later call | 3225 | 625 of 3138 (19.9%) | 643 of 2221 (29.0%) | 112 / 56 of 2475 |
| name word used by at most 5 buyers, kind of building not required | 3225 | 864 of 3138 (27.5%) | 805 of 2221 (36.2%) | 146 / 85 of 2475 |
| balanced: name word used by at most 30 buyers + kind of building | 4867 | 996 of 4745 (21.0%) | 991 of 3399 (29.2%) | 192 / 115 of 3723 |
| wide: kind of building only (any "Grundschule" of the buyer) | 2647 | 651 of 2587 (25.2%) | 641 of 1885 (34.0%) | 159 / 127 of 1979 |

Reading: the wide setting finds more calls, but before and after are nearly equal there. It mostly finds other buildings of the same buyer. The cautious setting keeps a 2 to 1 ratio.

### Year built as a knob
- Only 157 of 3225 planning calls state a year of construction in the title or the first 700 characters of the description (the part the bench reads). The earlier count of 1,256 statements (w4-asset-age) used the full notice text of 2023 to 2026.
- built 50+ years before (n=96): any works within 24 months 14 of 90 (15.6%), within 36 months 16 of 67 (23.9%); median 528 days.
- built 25-49 years before (n=45): any works within 24 months 8 of 44 (18.2%), within 36 months 10 of 29 (34.5%); median 732 days.
- built under 25 years before (n=16): any works within 24 months 4 of 15 (26.7%), within 36 months 4 of 11 (36.4%); median 603 days.
- no year stated (n=3068): any works within 24 months 599 of 2989 (20.0%), within 36 months 613 of 2114 (29.0%); median 545 days.
- Renovations only: with a year stated (n=52) 10 of 51 (19.6%) within 24 months; without (n=641) 140 of 624 (22.4%).
- Result: an old stated year does not raise the odds and does not shorten the wait. Small groups; read as "no effect seen", not as "proven none".

### Split by planning discipline

A building counts under every discipline tendered in its first planning procedure.

| discipline of the first planning call | buildings | any works 24 m | any works 36 m | (a) shell 36 m | (b) systems 36 m | (c) finishing 36 m | (d) fit-out 36 m |
|---|---|---|---|---|---|---|---|
| building design (Objektplanung) | 1909 | 369 of 1857 (19.9%) | 394 of 1330 (29.6%) | 24% | 19% | 17% | 8% |
| building systems (TGA) | 925 | 196 of 896 (21.9%) | 193 of 578 (33.4%) | 25% | 23% | 19% | 8% |
| other planning | 734 | 122 of 716 (17.0%) | 109 of 492 (22.2%) | 16% | 14% | 12% | 7% |
| structural (Tragwerk) | 643 | 127 of 625 (20.3%) | 131 of 396 (33.1%) | 26% | 22% | 19% | 6% |
| landscape (Freianlagen) | 424 | 90 of 410 (22.0%) | 86 of 256 (33.6%) | 25% | 22% | 20% | 10% |
| design contest | 209 | 19 of 205 (9.3%) | 28 of 156 (17.9%) | 13% | 11% | 8% | 1% |
| general planning | 203 | 41 of 192 (21.4%) | 45 of 130 (34.6%) | 23% | 18% | 15% | 8% |
| project control (Projektsteuerung) | 179 | 45 of 175 (25.7%) | 44 of 128 (34.4%) | 24% | 17% | 13% | 7% |

Building-systems planning seen for the building (n=1230, clock from that call): systems works within 24 months 175 of 1195 (14.6%), within 36 months 181 of 750 (24.1%), median 610 days. No building-systems planning call seen (n=1910): 175 of 1868 (9.4%) and 206 of 1384 (14.9%). So a building-systems planning call raises the odds of systems works by about half. But it raises shell works just as much (27.5% against 19.4% at 36 months): it marks buildings that are really going ahead, not one trade.
Design contests are the slowest start: see the table. New build or extension (n=1682): 340 of 1169 (29.1%) within 36 months. Renovation (n=693): 153 of 486 (31.5%). Type not stated (n=850): 150 of 566 (26.5%).

### Split by kind of building (36 months, both lists)

| kind of building | buildings | any works | median days | (a) shell | (b) systems | (c) finishing | (d) fit-out supplies |
|---|---|---|---|---|---|---|---|
| school | 1141 | 292 of 780 (37.4%) | 494 | 220 of 780 (28.2%) | 185 of 780 (23.7%) | 160 of 780 (20.5%) | 78 of 780 (10.0%) |
| kindergarten | 473 | 78 of 334 (23.4%) | 528 | 66 of 334 (19.8%) | 47 of 334 (14.1%) | 56 of 334 (16.8%) | 20 of 334 (6.0%) |
| sports hall or pool | 327 | 73 of 230 (31.7%) | 659 | 55 of 230 (23.9%) | 45 of 230 (19.6%) | 38 of 230 (16.5%) | 14 of 230 (6.1%) |
| fire or rescue station | 286 | 47 of 166 (28.3%) | 719 | 41 of 166 (24.7%) | 36 of 166 (21.7%) | 30 of 166 (18.1%) | 5 of 166 (3.0%) |
| library or culture | 263 | 44 of 187 (23.5%) | 655 | 32 of 187 (17.1%) | 25 of 187 (13.4%) | 25 of 187 (13.4%) | 15 of 187 (8.0%) |
| laboratory or research | 157 | 20 of 115 (17.4%) | 474 | 12 of 115 (10.4%) | 11 of 115 (9.6%) | 5 of 115 (4.3%) | 3 of 115 (2.6%) |
| university or college | 150 | 17 of 104 (16.3%) | 415 | 14 of 104 (13.5%) | 12 of 104 (11.5%) | 7 of 104 (6.7%) | 8 of 104 (7.7%) |
| town hall or office | 134 | 18 of 96 (18.8%) | 503 | 10 of 96 (10.4%) | 11 of 96 (11.5%) | 10 of 96 (10.4%) | 4 of 96 (4.2%) |
| hospital | 112 | 20 of 78 (25.6%) | 456 | 17 of 78 (21.8%) | 14 of 78 (17.9%) | 11 of 78 (14.1%) | 12 of 78 (15.4%) |
| depot | 80 | 12 of 56 (21.4%) | 544 | 8 of 56 (14.3%) | 6 of 56 (10.7%) | 2 of 56 (3.6%) | 4 of 56 (7.1%) |
| police, court or prison | 76 | 15 of 56 (26.8%) | 489 | 13 of 56 (23.2%) | 8 of 56 (14.3%) | 7 of 56 (12.5%) | 3 of 56 (5.4%) |
| care home | 23 | 6 of 17 (35.3%) | 339 | 5 of 17 (29.4%) | 5 of 17 (29.4%) | 5 of 17 (29.4%) | 2 of 17 (11.8%) |

Schools lead (37% reach a works call in 36 months, 10% a fit-out supply call). Hospitals have the highest fit-out share (12 of 78 (15.4%), small group). Universities, laboratories and offices are lowest. A likely reason, not measured: their works are tendered by state building agencies under another buyer name or on platforms outside the two lists.

### How clean is the link (hand check of sampled hits)

The helper read the titles of both notices for 302 sampled hits. 186 (62%) are clearly the same building project and the predicted kind of call. The rest are another project at the same building, another building with a similar name, a re-published lot, a works lot carrying a supply code, a carpentry, window or facade lot counted as finishing, or unclear from the titles. This sample was drawn for the bundles (spread over the years), not at random; the random sample of the two PROVEN cards is in the next but one part.

| signal | sampled hits read | clearly the same building project and the predicted kind of call |
|---|---|---|
| w4bs-de-plan-works | 48 | 38 of 48 (79.2%) |
| w4bs-de-tgaplan-tgaworks | 48 | 37 of 48 (77.1%) |
| w4bs-de-plan-fitout | 56 | 27 of 56 (48.2%) |
| w4bs-de-works-tga | 54 | 36 of 54 (66.7%) |
| w4bs-de-works-finishing | 54 | 20 of 54 (37.0%) |
| w4bs-de-works-fitout | 42 | 28 of 42 (66.7%) |

Read every "followed" share in this file as an upper bound: about six in ten sampled hits are the same project and the predicted kind of call (three in four for the planning rules to works calls). Fit-out is the weakest: half of the sampled fit-out hits after a planning call are another purchase for the same school or clinic (computers, network gear, presentation media, furniture for another school of the buyer) or a works lot that carries a supply code. Only pairs that passed this check are in pairs.csv and in the hit bundles.

### Worked cases (both ends opened, dates read from the pages)

- Rennbahngemeinde Hoppegarten (case W4BSDE1007, rule w4bs-de-plan-works). Saw: planning call "Neubau Feuerwehrgerätehaus Ortswehr Hönow", published 2021-06-22, https://ted.europa.eu/en/notice/-/detail/314890-2021 . Predicted: a works call for this building within 24 months. Happened: "Rohbau (Massivbau) für Neubau Feuerwehrgerätehaus FFW Hoppegarten / Ortswehr Hönow", published 2022-12-22, https://oeffentlichevergabe.de/ui/de/search/details?noticeId=19173904 , 548 days later.
- Amt Barnim-Oderbruch (case W4BSDE1019, rule w4bs-de-plan-works). Saw: planning call "Architektenleistungen Erweiterung Kita Prötzel", published 2022-09-07, https://oeffentlichevergabe.de/ui/de/search/details?noticeId=18551074 . Predicted: a works call for this building within 24 months. Happened: "Erweiterung Kita Prötzel-Bauleistungen Erdbau und Beton", published 2024-08-02, https://oeffentlichevergabe.de/ui/de/search/details?noticeId=22486848 , 695 days later.
- Verbandsgemeinde Kirchberg (case W4BSDE4035, rule w4bs-de-works-tga). Saw: first works call "Neubau eines Feuerwehrgerätehauses in Sohren-Büchenbeuren - Erd-Maurer-Betonbauarbeiten", published 2026-06-03, https://oeffentlichevergabe.de/ui/de/search/details?noticeId=25420190 . The planning call for the same building was published 2023-12-13, https://ted.europa.eu/en/notice/-/detail/755063-2023 . Predicted: a building-systems works call for this building within 12 months. Happened: "Neubau eines Feuerwehrgerätehauses in Sohren-Büchenbeuren - Heizungsinstallation", published 2026-11-12, https://oeffentlichevergabe.de/ui/de/search/details?noticeId=26019390 , 162 days later.
- Stadtverwaltung Worms, Abt. 6.4 Zentrale Ausschreibungsstelle und Dienste (case W4BSDE5033, rule w4bs-de-works-finishing). Saw: first works call "Neubau Kita in der Carl-Villinger-Straße - Geschlossener Rohbau in Holzbauweise", published 2025-07-22, https://ted.europa.eu/en/notice/-/detail/477646-2025 . The planning call for the same building was published 2024-01-23, https://ted.europa.eu/en/notice/-/detail/44512-2024 . Predicted: an interior-finishing works call for this building within 12 months. Happened: "Germany – Plasterboard works – Neubau Kita in der Carl-Villinger-Straße - Trockenbauarbeiten", published 2026-02-19, https://ted.europa.eu/en/notice/-/detail/119672-2026 , 212 days later.

These are single cases. The tables above are the measurement.

### Hand check of the PROVEN cards

The bench marked two of our cards PROVEN: w4bs-de-works-tga and w4bs-de-works-finishing. We do not trust either as scored. Both are shown as PARTIAL. One caveat file per card is written in /home/ubuntu/work/prompthack-viran/hackathon/wave4/caveats/. The cards are not edited.

How the sample was drawn. The card file does not list its hits. We rebuilt each hit list with the bench filter on our saved matches (same buyer, CPV 45, the word filter of the rule, the building name word, days 0 to 365 after the first works call). 20 hits per card were then drawn at random with a fixed seed, not from our bundles. Both notices were read (title and description).

| card | hits on the card | hits in our rebuild | hits read | same building project | same building and the predicted trade | on the same day as the signal | (a) extra list | (b) first sighting | caveat written | shown as |
|---|---|---|---|---|---|---|---|---|---|---|
| w4bs-de-works-tga | 410 | 445 | 20 | 16 of 20 | 13 of 20 | 3 of 20 | clean | yes, lift not trusted | yes | PARTIAL |
| w4bs-de-works-finishing | 338 | 369 | 20 | 19 of 20 | 12 of 20 | 1 of 20 | clean | yes, lift not trusted | yes | PARTIAL |

- w4bs-de-works-tga, the 4 of 20 that are not the same building project: ventilation units for the existing schools, sister lot on the same day; car-park lighting at the same hospital; other part of the pool complex, cash-desk system; programme for 6 schools, later call is painting works. Another 3 are the same building but another trade (shell works, shell works, WC partitions). 8 of the 20 came within 3 days of the signal: sister lots of the same batch, no real lead.
- w4bs-de-works-finishing, the 1 of 20 that is not the same project: window replacement in the existing building, first call was demolition for the extension. Another 7 are the same building but not an interior finishing call (shell works; trade not shown in the text read; carpentry with windows; sun shading and windows; windows and sun shading; aluminium windows and doors; timber structure, roof and windows). The word filter of the rule ("türen", "sonnenschutz", "schlosser") and CPV 4542 let carpentry and window lots in.

Check (a), date spread of the tender list we fed the bench (w4bs-de-national-works-supply.jsonl). 322,916 rows, first date 2022-04-09, last month 2026-11. Every one of the 56 months holds between 3,535 and 9,301 rows (2022: 58,552, 2023: 80,046, 2024: 67,575, 2025: 65,832, 2026: 50,911). There are no early stray rows, so (a) does not apply.

Check (b), first sighting. Both signals are by construction the first works call that names the building. Before that day no works call for the building can exist. The random-day and same-time-before baselines of the cards (11.7% and 5.3% for systems, 13.1% and 3.0% for finishing) are therefore too low, and the card lifts (4.34 and 3.21) cannot be trusted.

Fair comparison, counted by us: the first year after the first works call against the second year, same buildings (first works call on or after 9 April 2022, two full years of follow-up).

| later call | buildings | days 1 to 365 | days 366 to 730 | first year / second year | in both years | days 0 to 365 (same day counted) | buildings with a call, by quarter 1 to 8 |
|---|---|---|---|---|---|---|---|
| building-systems works call | 534 | 278 of 534 (52.1%) | 183 of 534 (34.3%) | 1.52 | 134 | 291 of 534 (54.5%) | 161, 121, 116, 99, 100, 92, 64, 65 |
| finishing works call (word filter of the rule) | 534 | 237 of 534 (44.4%) | 195 of 534 (36.5%) | 1.22 | 125 | 243 of 534 (45.5%) | 86, 86, 120, 116, 116, 100, 85, 77 |

Reading. A building site keeps publishing lots for two years and more. The first works call raises the odds of a systems lot in the next 12 months 1.5 times over the year after, and of a finishing lot 1.2 times. That is the honest lift, not 4.3 and 3.2. Systems lots come early (most in the first quarter). Finishing lots peak in quarters 3 to 5, six to fifteen months after the first works call.

Window from day 0. In our rebuild the first hit is on the same day as the first works call for 52 of 445 (11.7%) of the building-systems hits and 28 of 369 (7.6%) of the finishing hits; within 7 days for 101 of 445 (22.7%) and 51 of 369 (13.8%). The cards count 56 of 410 and 25 of 338 hits within 7 days. A same-day hit is a sister lot of the same batch and gives a supplier no lead.

What still stands. About half of the buildings with a first works call get a building-systems lot within the next 12 months, and four in ten a lot the finishing filter catches. That is a useful list of live building sites. It is not a proven early signal: the lift is 1.5 and 1.2, one hit in five (systems) points at another project, and only 13 and 12 of 20 hits are the predicted trade for the same building.

Bundles after this check. Every hit bundle of the two cards was read again by title. Removed: 3 building-systems bundles (site power, cable relocation, another project) and 19 finishing bundles (carpentry, roof, window, facade and metalwork lots, one fit-out lot). The finishing bundles were filled up again only with later calls whose title is a drywall, plaster, screed, flooring, tile, painting, joinery or interior-door lot naming the same building.

### Evidence bundles
- w4bs-de-plan-works: 34 hit, 12 miss, 4 open bundles written and validated. Built hits removed after the hand read (not clearly the same building project, or not the predicted trade): 8. Cases that could not be built (document not fetched or name not found on the page): 0. Folder /bulk3/runs/prompthack-viran/evidence/w4bs-de-plan-works/
- w4bs-de-tgaplan-tgaworks: 34 hit, 12 miss, 4 open bundles written and validated. Built hits removed after the hand read (not clearly the same building project, or not the predicted trade): 1. Cases that could not be built (document not fetched or name not found on the page): 0. Folder /bulk3/runs/prompthack-viran/evidence/w4bs-de-tgaplan-tgaworks/
- w4bs-de-plan-fitout: 26 hit, 12 miss, 4 open bundles written and validated. Built hits removed after the hand read (not clearly the same building project, or not the predicted trade): 0. Cases that could not be built (document not fetched or name not found on the page): 1. Folder /bulk3/runs/prompthack-viran/evidence/w4bs-de-plan-fitout/
- w4bs-de-works-tga: 31 hit, 11 miss, 3 open bundles written and validated. Built hits removed after the hand read (not clearly the same building project, or not the predicted trade): 4. Cases that could not be built (document not fetched or name not found on the page): 0. Folder /bulk3/runs/prompthack-viran/evidence/w4bs-de-works-tga/
- w4bs-de-works-finishing: 34 hit, 11 miss, 3 open bundles written and validated. Built hits removed after the hand read (not clearly the same building project, or not the predicted trade): 19. Cases that could not be built (document not fetched or name not found on the page): 0. Folder /bulk3/runs/prompthack-viran/evidence/w4bs-de-works-finishing/
- w4bs-de-works-fitout: 27 hit, 11 miss, 2 open bundles written and validated. Built hits removed after the hand read (not clearly the same building project, or not the predicted trade): 1. Cases that could not be built (document not fetched or name not found on the page): 1. Folder /bulk3/runs/prompthack-viran/evidence/w4bs-de-works-fitout/

### What each kind of supplier does with it
- Works contractors (shell, structure, general building): use the planning calls as a watch list of named buildings. Expect the first works lot a median of 619 days later, but only 19.9% of buildings show one within 24 months. Do not plan capacity on the date. Watch the buyer on the national list as well as TED; half of the buildings show their works calls only there.
- Technical building systems (heating, ventilation, sanitary, electrical, lifts, automation): the first works lot of a watched building is your trigger (rule w4bs-de-works-tga, shown as PARTIAL: read the hand check). A systems lot is published the same day or later within 12 months for 61.3%; strictly later for 51.1%, median 121 days after. A building-systems planning call earlier lifts the 36-month odds from 14.9% to 24.1%.
- Fit-out suppliers (furniture, kitchens, AV and IT, lab and medical equipment): the planning call is too early and too weak (7.6% within 36 months). Start the clock at the first works lot: a fit-out supply call follows within 12 months for 16.3%, 24 months for 30.8%, 36 months for 41.8%; median 336 days. Best kinds: hospitals and schools.

### Who else can already see it
- Everyone. Both lists are public and free, so any contractor or tender alert service can read the same notices on the same day. The notices do not link the planning call to the later lots of the same building. That link is the work done here (buyer + building name).
- The planning offices that win the planning call work out the lot schedule. They see it before any works notice.

### What contradicts an earlier claim
- w4-asset-age said: "the planning tender dates the later works tender for the same building; score it as a two-step pipeline". Measured: it names the building but does not date the works call. Middle half 277 to 782 days; lift over a random day for the same buyer and building is below 1 on the card. From the first works call on the timing is better, but only modestly: the first year after it holds a systems lot 1.5 times and a finishing lot 1.2 times as often as the second year.
- w4-asset-age also said planning calls "often" state the year built. In the title and first 700 characters only 157 of 3225 do, and the year does not change the odds.
- w3-construction-chain gave Germany 13.2% of 5,781 buildings with a fit-out call after a works call (547 after against 133 before). Here, starting from the planning call, only 168 of 2221 (7.6%) get a fit-out supply call within 36 months, and such calls are as frequent before the planning call as after. Starting from the first works call we see 176 of 571 (30.8%) within 24 months, which agrees with w3 in direction. The bases differ: w3 counted every building with a works call on TED, we count buildings with a planning call and add the national list.
- The brief expected a building-systems planning call to predict building-systems works best. It predicts all trades about equally.
- Our own first reading of the two first-works-call cards (PROVEN, lift 4.3 and 3.2) does not hold. The fair lift is 1.5 and 1.2 and the hand read finds 13 and 12 of 20 hits right. Both are shown as PARTIAL.

### Limits
- The national list starts on 9 April 2022. Works calls before that date are seen on TED only, so 2021 planning calls are undercounted.
- 11942 of 310040 national works and supply notices are also on TED (same buyer, same title, within 10 days). They are counted once.
- State building agencies and buyers that tender on regional platforms not mirrored to the federal service are missed. The true odds are higher than measured.
- A building is matched by a name word. Buildings named only by a common word ("Grundschule") are left out of the headline list. A works call that names the building only by its street is missed.
- Trade classes come from title words and CPV codes. A call can count in more than one class. The class "interior finishing" (CPV 4541 to 4545 and title words) also lets in carpentry, window and exterior-door lots: on the hand read 12 of 20 hits were interior finishing in the strict sense. Read every finishing number in this file as "finishing, carpentry and windows".

### Files
- Scripts: /bulk2/runs/prompthack-viran/work/w4-build-steps/de/scripts/ (01 extract, 02 build, 03 match, 04 and 04b statistics, 05 bench files, 06 case choice, 07 bundles, 08 this file, 09 pairs, 10 hand review, 13 check of the PROVEN cards).
- Numbers: /bulk2/runs/prompthack-viran/work/w4-build-steps/de/data/stats.json, stats_more.json, stats_w1.json; printed in /bulk2/runs/prompthack-viran/work/w4-build-steps/de/logs/stats.txt. Hand check: /bulk2/runs/prompthack-viran/work/w4-build-steps/de/data/review.json, proven_check.json (the 20 + 20 sampled hits with both URLs), proven_handcheck.json. Caveats: /home/ubuntu/work/prompthack-viran/hackathon/wave4/caveats/w4bs-de-works-tga.json and w4bs-de-works-finishing.json.
- Bench files: /home/ubuntu/work/prompthack-viran/hackathon/lab/signals/w4/w4bs-de-*.json; cards: /home/ubuntu/work/prompthack-viran/hackathon/lab/cards/w4/w4bs-de-*.md; national tender list: /home/ubuntu/work/prompthack-viran/hackathon/lab/corpus_extra/w4bs-de-national-works-supply.jsonl.
- Pairs: /bulk2/runs/prompthack-viran/work/w4-build-steps/de/pairs.csv. Ideas: /bulk2/runs/prompthack-viran/work/w4-build-steps/de/IDEAS.md.


## Chain 2. France

## France: programme approval -> architect call -> works call -> further works and fit-out calls (BOAMP). Helper "fr", lane w4-build-steps

Status 22:24 UTC Sat 28 Nov 2026: FINAL, with the hand check of the PROVEN cards. Verdicts are the bench cards' (hackathon/lab/cards/w4/w4bs-fr-*.md), except four cuts by kind of building that a caveat file now shows as PARTIAL. "Own count" = my complete list with a closed window; "card" = the bench.

### Verdicts in one look
| Signal (bench id) | Verdict | Scoreable | Followed | Random-day baseline | Lift | Median lead |
|---|---|---|---|---|---|---|
| Architect call -> works call, 730 days (w4bs-fr-architect-call-works) | KEEP | 14370 | 3776 (26.3%) | 4.5% | 5.80 on the card; 4.1 counted fairly | 435 days |
| First works call -> further works call for the same building, 15 to 365 days (w4bs-fr-works-call-more-works) | KEEP | 4381 | 1778 (40.6%; 37.3% without correction notices) | 2.2% | 18.15 on the card; 3.5 counted fairly | 90 days |
| First works call -> separate fit-out supplies call, 730 days (w4bs-fr-works-call-fit-out) | DEAD | 3671 | 94 (2.6%) | 0.3% | 7.37 | 408 days |
| Programme approval (Brittany) -> architect call, 365 days (w4bs-fr-programme-approval-architect-call) | PARTIAL | 73 | 12 (16.4%) | 0.8% | 11.93 | 16 days |
| Programme approval (Brittany) -> works call, 730 days (w4bs-fr-programme-approval-works-call) | PARTIAL | 48 | 5 (10.4%) | 1.0% | 5.50 | 592 days |

The six cuts of the architect-call card by kind of building: schools and crèches KEEP, sports halls and pools KEEP; collèges and lycées, hospitals and care homes, housing, other public buildings shown as PARTIAL after the hand check below.

### Hand check of the PROVEN cards (binding step of 22:15 UTC)
Eight cards say PROVEN: the architect-call card, its six cuts by kind of building, and the further-works card. Each got its own random draw of 20 hits (scripts/fair.py, seed 20261128, drawn from my own rebuild of the card's hit list, not from the bundles; samples in data/handread.json). I read the signal object against the tender object and answered: same building job, yes or no.

| PROVEN card | Card says | Hits read by hand, same building | What the wrong ones were | (a) tender file | (b) fair comparison, all architect calls 2019 to 28 Nov 2024 with nothing dropped: matching works call | Caveat file |
|---|---|---|---|---|---|---|
| w4bs-fr-architect-call-works | 3776 of 14370 (26.3%), lift 5.8 | 19 of 20 | a works call for another hangar on the same air base | passes | 841 of 13354 (6.3%) in the 730 days before against 3444 (25.8%) in the 730 days after, ratio 4.1 | no: holds, but read the lift as about 4, not 5.80 |
| w4bs-fr-architect-call-works-school | 790 of 2526 (31.3%), lift 7.03 | 19 of 20 | a lift in another building of the same site | passes | 120 of 2353 (5.1%) in the 730 days before against 707 (30.0%) in the 730 days after, ratio 5.9 | no: holds |
| w4bs-fr-architect-call-works-college-lycee | 324 of 1209 (26.8%), lift 2.79 | 11 of 20 | 6 other works at the same school; 3 service notices (site scheduling, delegated client role) counted as works | passes | 153 of 1196 (12.8%) in the 730 days before against 323 (27.0%) in the 730 days after, ratio 2.1 | YES, shown as PARTIAL |
| w4bs-fr-architect-call-works-hospital-ehpad | 298 of 1128 (26.4%), lift 8.33 | 17 of 20 | a service notice counted as works; a car park; earthworks called 8 days after the architect call | passes | 54 of 1054 (5.1%) in the 730 days before against 277 (26.3%) in the 730 days after, ratio 5.1 | YES, shown as PARTIAL (3 of 20 is the 15% line) |
| w4bs-fr-architect-call-works-sports-pool | 492 of 1498 (32.8%), lift 7.4 | 20 of 20 | none (1 doubtful) | passes | 56 of 1326 (4.2%) in the 730 days before against 426 (32.1%) in the 730 days after, ratio 7.6 | no: holds |
| w4bs-fr-architect-call-works-housing | 162 of 1207 (13.4%), lift 5.12 | 17 of 20 | two other addresses and another batch of dwellings of the same landlord | passes | 70 of 1122 (6.2%) in the 730 days before against 170 (15.2%) in the 730 days after, ratio 2.4 | YES, shown as PARTIAL (3 of 20 is the 15% line; ratio only 2.4) |
| w4bs-fr-architect-call-works-public-other | 1710 of 6802 (25.1%), lift 5.72 | 17 of 20 | a service notice counted as works; a maintenance contract for all sites; a cancelled contest notice counted as works | passes | 388 of 6303 (6.2%) in the 730 days before against 1541 (24.4%) in the 730 days after, ratio 4.0 | YES, shown as PARTIAL (3 of 20 is the 15% line) |
| w4bs-fr-works-call-more-works | 1778 of 4381 (40.6%), lift 18.15 | 18 of 20 (37 of 40 in the longer read) | a cancellation notice and a correction notice of the first call (no other building in 40) | passes | further fresh works call: 1449 of 3840 (37.7%) in days 15 to 365 against 413 (10.8%) in days 366 to 730, ratio 3.5 | no: holds at a ratio of 3.5, not 18.15 |

- (a) Date spread of the tender file fed to the bench (hackathon/lab/corpus_extra/w4bs-fr-boamp-works.jsonl), rows per year: 2017: 25625, 2018: 33979, 2019: 35004, 2020: 26278, 2021: 28280, 2022: 26318, 2023: 26433, 2024: 26583, 2025: 26272, 2026: 19342 (2026 runs to 28 Nov). First row 2017-01-01; every month of 2017 has 1,556 to 2,711 rows; the signals start in 2018. No thin early rows, so (a) does not lower the baseline here.
- (b) Both rules are first sightings by construction, so the card lifts cannot be trusted. Architect call: I had dropped 1017 calls that had a matching works call in the 730 days before, so random days before a kept call hold fewer matching tenders than they should. Fair count with nothing dropped: 841 of 13354 (6.3%) in the 730 days before against 3444 (25.8%) in the 730 days after, ratio 4.1. The signal holds at about 4 times, not 5.80. Second look, calls of 2019 to 28 Nov 2022 (8584): 632 had a matching works call in the 730 days before, 2454 in days 1 to 730 after, 1483 in days 731 to 1,460 after.
- (b) Further works: the rule fires on the first works call, so days before it hold no matching works call at all. Fair count: of the 3840 first works calls with 730 days of follow-up, a fresh further works call came for 1449 of 3840 (37.7%) in days 15 to 365 against 413 (10.8%) in days 366 to 730, ratio 3.5. With correction notices counted as the card does: 1577 against 416, ratio 3.8. The signal holds at about 3.5 times, not 18.15.
- Found while reading: the BOAMP works file also holds 13784 correction and 488 cancellation notices. For the further-works rule 232 of my 1775 hits (13.1%) rest on such a notice; with fresh calls only the rate is 1633 of 4381 (37.3%), not 40.6%. For the architect call it hardly matters: 26 of 3713 hits; fresh calls only give 3692 of 14650.
- All architect-call reads together: 140 read, 120 right. Weighted by each cut's share of the hits, about 13.5% of the hits are not the works call for the designed building (my estimate from the six cut samples; the card's own draw gave 1 wrong in 20). So read 26.3% as about 23% to 25% true pairs. 6 of the 20 wrong hits are service notices that BOAMP left without a contract type and my key-word rule counted as works; most of the rest are other works at the same site.
- Why collèges and lycées fail: the same school gets works calls year after year. For calls of 2019 to 28 Nov 2022: 111 of 789 had a matching works call in the 730 days before, 222 in days 1 to 730 after and 210 in days 731 to 1,460 after.
- Caveat files written (cards not edited): hackathon/wave4/caveats/w4bs-fr-architect-call-works-college-lycee.json, -hospital-ehpad.json, -housing.json, -public-other.json, each "show_as": "PARTIAL". No caveat for the main card, schools, sports and pools, and further works.
- Bundles: I re-read all 40 hit bundles of the architect-call rule and all 34 of the further-works rule. None is one of the 23 wrong sample cases (20 architect-call, 3 further-works). One further-works bundle (W4BSFR0129) was removed, and its row in pairs.csv, because its tender is a correction notice of the same call.

### The chain: step -> next step (own counts, complete lists, hits and misses)
| Step -> next step | Signals with a closed window | Reached the next step | Median days | Middle half |
|---|---|---|---|---|
| Council approves the building programme or launches the design contest (Brittany) -> architect call on BOAMP, 180 days | 88 | 12 (13.6%) | 12 | 4 to 23 |
| same, 365 days | 81 | 12 (14.8%) | 16 | 5 to 27 |
| Programme approval -> works call on BOAMP, 365 days | 81 | 1 (1.2%) | 220 | one case, a doubtful match |
| same, 730 days | 52 | 5 (9.6%) | 675 | 592 to 695 |
| same, 1,095 days | 21 | 4 (19.0%) | 653 | 581 to 788 |
| Architect call for a named building (all France) -> works call, 12 months | 12373 | 1246 (10.1%) | | |
| same, 24 months | 12373 | 3257 (26.3%) | | |
| same, 36 months | 12373 | 4200 (33.9%) | 505 | 334 to 702 |
| First works call -> further works call for the same building (later lots, relaunched lots), 15 to 180 days | 3840 | 1285 (33.5%) | 77 | 43 to 112 |
| same, 15 to 365 days | 3840 | 1577 (41.1%) | 91 | 51 to 153 |
| of which the later call itself says "relance" or "lots infructueux" | 3840 | 537 (14.0%) | 105 | 70 to 163 |
| First works call -> separate supplies call for furniture or equipment naming the building, 12 months | 3275 | 37 (1.1%) | 192 | 99 to 272 |
| same, 24 months | 3275 | 81 (2.5%) | 414 | 221 to 550 |
| same, 36 months | 3275 | 101 (3.1%) | 484 | 266 to 684 |

Whole chain in Brittany: 13 programme approvals got an architect call within 365 days; for 9 of them the architect call is over 730 days old; 2 of those 9 then got a works call, 559 and 708 days after the architect call (two cases, not a rate).
From the architect call to the fit-out supplies call (the 101 buildings that got one): median 1043 days, middle half 748 to 1249.

### Signal 1. Architect call -> works call. KEEP
- Where public: BOAMP open data, https://boamp-datadila.opendatasoft.com/explore/dataset/boamp/ (API /api/explore/v2.1/catalog/datasets/boamp/records, no key, Licence Ouverte 2.0). Notice page: https://www.boamp.fr/pages/avis/?q=idweb:"NN-NNNNN".
- Rule: if a French public buyer publishes on BOAMP a call for a designer (maîtrise d'oeuvre or design contest) for a named building operation, expect a works call from the same buyer whose object holds the operation's distinctive words within 730 days.
- First-step list (complete): 41596 BOAMP services calls for a designer, 2018 to 2024. Left out: 10564 roads, networks, frameworks, project-management help; 6705 with no operation word (construction, réhabilitation, extension ...); 7092 with no building word; 168 with no distinctive word; 1250 repeats; 1017 where a matching works call was already out in the 730 days before. Left: 14800 architect calls; 12373 have a closed 36-month window.
- Second step: 274114 BOAMP works calls 2017 to 28 Nov 2026 (own tender list hackathon/lab/corpus_extra/w4bs-fr-boamp-works.jsonl). Same buyer = same name (Commune / Ville / Mairie de X merged) in the same département. Same operation = the works object holds at least 3 of the 4 rarest words of the architect call's object (all of them when it has fewer than 3).
- Card: in the file 14800, scoreable 14370, followed 3776 (26.3%; 95% interval 25.6% to 27.0%), same buyers on random days 4.5%, same buyers in the same span just before the signal 0.1%, lift 5.8 (95% interval 5.35 to 6.29), median lead 435.0 days (middle half 294.0 to 568.0). After the cut date: 2881 of 10065 before, 895 of 4305 after.
- Precision, read by hand: 140 random hits read (20 for the card, 20 for each cut), 120 right; weighted by each cut's share of hits about 13.5% are not the works call for the designed building (see "Hand check of the PROVEN cards"). An earlier read of 56 pairs gave 4 wrong and 4 to 5 doubtful.
- First sighting: the card lift of 5.80 is too high, because calls with a matching works call in the 730 days before were dropped. Counted with nothing dropped: 841 of 13354 (6.3%) in the 730 days before against 3444 (25.8%) in the 730 days after, ratio 4.1.
- The first six months are empty: within 182 days only 378 of 14513 (2.6%) get a works call, which is LESS than the same buyers on random days (3.1%, lift 0.85). The works call is a 10-to-23-month event.

Knob: how long we wait for the works call (card).
| Setting | Window (days) | Predictions | Came true | Random-day baseline | Lift | Median lead (days) |
|---|---|---|---|---|---|---|
| cautious | 365 | 14513 | 1437 (9.9%) | 4.4% | 2.24 | 253.0 |
| balanced | 730 | 14370 | 3776 (26.3%) | 4.5% | 5.8 | 435.0 |
| wide | 1095 | 12165 | 4273 (35.1%) | 4.9% | 7.1 | 507.0 |

By kind of building (own counts, closed 36-month window).
| Kind of building | Architect calls | Works call in 12 months | 24 months | 36 months | Median days | Middle half | Further works call within a year of the first | Fit-out supplies call within 36 months |
|---|---|---|---|---|---|---|---|---|
| Sports hall, stadium | 1024 | 133 (13.0%) | 336 (32.8%) | 426 (41.6%) | 482 | 326 to 682 | 147 of 393 (37.4%) | 5 of 335 (1.5%) |
| School (primary, groupe scolaire, canteen) | 1659 | 169 (10.2%) | 525 (31.6%) | 675 (40.7%) | 529 | 366 to 704 | 279 of 608 (45.9%) | 15 of 492 (3.0%) |
| Swimming pool | 274 | 31 (11.3%) | 90 (32.8%) | 105 (38.3%) | 463 | 339 to 631 | 56 of 104 (53.8%) | 1 of 88 (1.1%) |
| Collège or lycée | 1030 | 91 (8.8%) | 278 (27.0%) | 387 (37.6%) | 589 | 387 to 762 | 157 of 342 (45.9%) | 6 of 291 (2.1%) |
| Crèche | 511 | 52 (10.2%) | 148 (29.0%) | 189 (37.0%) | 519 | 359 to 703 | 66 of 174 (37.9%) | 9 of 145 (6.2%) |
| University or laboratory | 461 | 70 (15.2%) | 138 (29.9%) | 169 (36.7%) | 399 | 257 to 648 | 70 of 160 (43.8%) | 8 of 149 (5.4%) |
| Fire or police station | 414 | 41 (9.9%) | 111 (26.8%) | 142 (34.3%) | 536 | 340 to 678 | 55 of 131 (42.0%) | 0 of 125 (0.0%) |
| Other named building | 2590 | 281 (10.8%) | 683 (26.4%) | 861 (33.2%) | 485 | 319 to 676 | 311 of 776 (40.1%) | 22 of 665 (3.3%) |
| Hospital or care home (EHPAD) | 943 | 96 (10.2%) | 250 (26.5%) | 307 (32.6%) | 475 | 321 to 669 | 116 of 282 (41.1%) | 1 of 255 (0.4%) |
| Library, culture | 697 | 61 (8.8%) | 153 (22.0%) | 222 (31.9%) | 547 | 352 to 802 | 88 of 204 (43.1%) | 21 of 167 (12.6%) |
| Church, château, heritage | 583 | 46 (7.9%) | 127 (21.8%) | 181 (31.0%) | 588 | 360 to 786 | 57 of 164 (34.8%) | 0 of 139 (0.0%) |
| Town hall, offices | 873 | 93 (10.7%) | 219 (25.1%) | 270 (30.9%) | 445 | 308 to 647 | 79 of 256 (30.9%) | 6 of 216 (2.8%) |
| Community hall | 271 | 21 (7.7%) | 60 (22.1%) | 76 (28.0%) | 480 | 332 to 654 | 28 of 72 (38.9%) | 4 of 53 (7.5%) |
| Housing | 1043 | 61 (5.8%) | 139 (13.3%) | 190 (18.2%) | 514 | 305 to 774 | 68 of 174 (39.1%) | 3 of 155 (1.9%) |

Bench cuts by kind (each its own card, all at 730 days; verdict after the hand check).
| Bench cut (730 days) | Scoreable | Followed | Random-day baseline | Lift | Median lead | Verdict |
|---|---|---|---|---|---|---|
| Schools and crèches | 2526 | 790 (31.3%) | 4.4% | 7.03 | 454.0 | KEEP |
| Collèges and lycées | 1209 | 324 (26.8%) | 9.6% | 2.79 | 495.0 | PARTIAL (caveat file; the card says PROVEN) |
| Hospitals and care homes | 1128 | 298 (26.4%) | 3.1% | 8.33 | 426.5 | PARTIAL (caveat file; the card says PROVEN) |
| Sports halls and pools | 1498 | 492 (32.8%) | 4.4% | 7.4 | 422.5 | KEEP |
| Housing | 1207 | 162 (13.4%) | 2.6% | 5.12 | 433.0 | PARTIAL (caveat file; the card says PROVEN) |
| Other public buildings | 6802 | 1710 (25.1%) | 4.4% | 5.72 | 418.5 | PARTIAL (caveat file; the card says PROVEN) |

Other cuts (own counts, 36 months): design contest ("concours"): 608 of 1914 (31.8%), median 674 days (529 to 834); ordinary architect call: 3592 of 10459 (34.3%), median 473 (313 to 668). EU-level notice (JOUE): 1699 of 5701 (29.8%), median 620; national (FNS): 1614 of 4359 (37.0%), median 447; small procedure (MAPA): 885 of 2299 (38.5%), median 405.
By year of the architect call (36 months): 2018: 868 of 2137 (40.6%), 2019: 750 of 2047 (36.6%), 2020: 570 of 1569 (36.3%), 2021: 776 of 2211 (35.1%), 2022: 700 of 2301 (30.4%), 2023: 536 of 2108 (25.4%). The rate falls year by year. I did not measure why; one candidate is more works calls published only on the buyer's own profile, which BOAMP does not hold.
Why two thirds show no works call: the works call is not on BOAMP (small works go to the buyer profile and the local press), the works title names lots and not the building, or the project stopped. The hit rate is a floor.

### Signal 2. First works call -> further works call for the same building. KEEP
- Where public: BOAMP, as above.
- Rule: if the first works call for a named building operation is published on BOAMP, expect a further works call from the same buyer naming the same operation 15 to 365 days later (later lots, or lots that got no valid bid and are put out again).
- Signals: the 4663 first works calls that followed an architect call of signal 1 (every one, hits and misses); 3840 have 730 days of follow-up.
- Card: in the file 4663, scoreable 4381, followed 1778 (40.6%; 95% interval 39.1% to 42.0%), same buyers on random days 2.2%, same buyers in the same span just before the signal 0.1%, lift 18.15 (95% interval 14.88 to 22.15), median lead 90.0 days (middle half 49.0 to 151.0). After the cut date: 1331 of 3068 before, 447 of 1313 after.
- Labelled relaunches (the later call itself says "relance", "infructueux", "reconsultation"): 537 of 3840 (14.0%) within a year, median 105 days (70 to 163).
- Trades: the object of the first works call names lots in 378 of 4663 cases and a technical trade (heating, ventilation, electricity, plumbing, lift) in 96; a LATER works call names a technical trade in 174.
- Precision, read by hand: random draw, 18 of 20 right and 37 of 40 in the longer read; the 3 wrong are correction or cancellation notices of the first call, none is another building. (An earlier, not random, read: 0 of 24 labelled relaunches wrong; 4 of 20 unlabelled further calls judged another operation at the same site.)
- First sighting: the card lift of 18.15 is too high, because nothing can match before a first works call. Fair count, fresh calls only: 1449 of 3840 (37.7%) in days 15 to 365 against 413 (10.8%) in days 366 to 730, ratio 3.5. Hit rate with fresh calls only: 1633 of 4381 (37.3%).

Knob: the window after the first works call (card).
| Setting | Window (days) | Predictions | Came true | Random-day baseline | Lift | Median lead (days) |
|---|---|---|---|---|---|---|
| cautious | 14 to 180 | 4558 | 1507 (33.1%) | 1.7% | 19.55 | 76.0 |
| balanced | 14 to 365 | 4381 | 1778 (40.6%) | 2.2% | 18.15 | 90.0 |
| wide | 14 to 730 | 3840 | 1751 (45.6%) | 2.8% | 16.33 | 102.0 |

### Signal 3. First works call -> separate fit-out supplies call. DEAD
- Where public: BOAMP, as above (supplies calls: own tender list hackathon/lab/corpus_extra/w4bs-fr-boamp-supplies.jsonl, 201201 calls).
- Rule: if the first works call for a named building operation is published on BOAMP, expect a supplies call for furniture or equipment from the same buyer naming the same operation within 1,095 days (card headline at 730 days).
- Card: in the file 4663, scoreable 3671, followed 94 (2.6%; 95% interval 2.1% to 3.1%), same buyers on random days 0.3%, same buyers in the same span just before the signal 0.4%, lift 7.37 (95% interval 4.12 to 13.18), median lead 408.0 days (middle half 228.5 to 552.2). After the cut date: 72 of 2572 before, 22 of 1099 after. Verdict DEAD because under 10% are followed. The few that come are far above chance and late.
- Own count, 36 months: 101 of 3275 (3.1%), median 484 days after the works call (266 to 684). Best kinds: libraries and culture 21 of 167 (12.6%), crèches 9 of 145 (6.2%), community halls 4 of 53, universities 8 of 149, schools 15 of 492 (3.0%); fire and police 0 of 125, heritage 0 of 139, hospitals 1 of 255.
- Without the furniture-or-equipment word filter the count is 151 of 3275 (4.6%), but those include consumables, insurance and temporary modular buildings. Read by hand after the filter: 7 of 60 wrong and about 5 doubtful.

Knob (card).
| Setting | Window (days) | Predictions | Came true | Random-day baseline | Lift | Median lead (days) |
|---|---|---|---|---|---|---|
| cautious | 365 | 4190 | 48 (1.1%) | 0.3% | 4.0 | 222.0 |
| balanced | 730 | 3671 | 94 (2.6%) | 0.3% | 7.37 | 408.0 |
| wide | 1095 | 3137 | 101 (3.2%) | 0.4% | 6.98 | 484.0 |

### Signal 4. Programme approval -> architect call (Brittany). PARTIAL
- Where public: Mégalis Bretagne open data, SCDL "Délibérations", https://www.data.gouv.fr/datasets/deliberations-des-organismes-adherents-de-megalis-bretagne/ (dataset 60645c94e2bfd21cdc16c0be, Licence Ouverte); each act is a PDF on data.megalis.bretagne.bzh. Signal date = the later of the meeting date and the day the prefecture received the act.
- Rule: if a Breton local authority approves the programme of a named building or launches its design contest, expect its call for a designer for that building on BOAMP within 365 days.
- Signals: 502 acts 2021 to Nov 2026 whose object says programme approval, design contest or launch of the designer consultation. Left out: 192 not a building programme (housing plans, road programmes, awards, amendments), 132 no building word, 58 without both dates, 5 no document link, 19 repeats. Left: 96 acts; 62 are from bodies that ever published a works or designer call on BOAMP. For 11 the architect call was already out before the act (jury and candidate acts come mid-contest).
- Card: in the file 96, scoreable 73, followed 12 (16.4%; 95% interval 9.7% to 26.6%), same buyers on random days 0.8%, same buyers in the same span just before the signal 9.6%, lift 11.93 (95% interval 1.67 to 85.26), median lead 16.0 days (middle half 5.2 to 27.0). After the cut date: 10 of 51 before, 2 of 22 after. PARTIAL: the hit-rate interval starts at 9.7% (needs 10%), the median lead is 16 days (needs 30), and it weakens after the cut date.
- Own count: 12 of 81 (14.8%) within 365 days; among bodies that use BOAMP 12 of 53 (22.6%). Of the 13 architect calls found (one act is younger than 365 days), 12 came 2 to 36 days after the act and one after 259 days. The act gives two to four weeks of notice for architects, not for builders.

Knob (card).
| Setting | Window (days) | Predictions | Came true | Random-day baseline | Lift | Median lead (days) |
|---|---|---|---|---|---|---|
| cautious | 180 | 78 | 12 (15.4%) | 0.8% | 11.34 | 12.0 |
| balanced | 365 | 73 | 12 (16.4%) | 0.8% | 11.93 | 16.0 |
| wide | 730 | 48 | 11 (22.9%) | 2.7% | 6.45 | 13.0 |

### Signal 5. Programme approval -> works call (Brittany). PARTIAL
- Source and signals as signal 4. Rule: ... expect its works call for that building on BOAMP within 1,095 days (card headline at 730 days).
- Card: in the file 96, scoreable 48, followed 5 (10.4%; 95% interval 4.5% to 22.2%), same buyers on random days 1.0%, same buyers in the same span just before the signal 4.2%, lift 5.5 (95% interval 0.68 to 44.63), median lead 592.0 days (middle half 547.0 to 695.0). After the cut date: 5 of 34 before, 0 of 14 after. PARTIAL: only 5 hits, so every interval is wide; none after the cut date yet (those windows are young).
- Own count: within 365 days 1 of 81 (a doubtful match); within 730 days 5 of 52, median 675 days after the act (middle half 592 to 695). The works call comes about two years after the programme approval, not one.

Knob (card).
| Setting | Window (days) | Predictions | Came true | Random-day baseline | Lift | Median lead (days) |
|---|---|---|---|---|---|---|
| cautious | 365 | 73 | 1 (1.4%) | 2.6% | 0.63 | 220.0 |
| balanced | 730 | 48 | 5 (10.4%) | 1.0% | 5.5 | 592.0 |
| wide | 1095 | 20 | 4 (20.0%) | 5.6% | 3.0 | 653.0 |

### Worked cases (both ends opened today through the open API or the open-data server; dates read from the records)
1. Whole chain, Ville de Rennes, crèche du Bois Perrin. Saw: council act "Crèche Bois Perrin - Construction neuve - Programme et enveloppe financière prévisionnelle - Concours", public 2023-10-16, https://data.megalis.bretagne.bzh/OpenData/213502388/Deliberation/2023/496698/bb7ad32b1fe33f7ef1cb3cabf8556c7a562675b72e5de6ff098acec0ff03c1df.pdf . Predicted: architect call within 365 days, works call within 1,095. Happened: design contest https://www.boamp.fr/pages/avis/?q=idweb:"23-147772" on 2023-10-22 (6 days), works call "Construction neuve de la crèche municipale du Bois Perrin" https://www.boamp.fr/pages/avis/?q=idweb:"25-107927" on 2025-09-29 (714 days after the act, 708 after the contest notice). Bundles W4BSFR0304 and W4BSFR0403.
2. Architect call -> works call, Métropole de Lyon, collège Elsa Triolet in Vénissieux. Saw: "Mission de maîtrise d'oeuvre pour la réhabilitation du collège Elsa Triolet à Vénissieux", https://www.boamp.fr/pages/avis/?q=idweb:"23-9706", 2023-01-22. Predicted: works call naming the collège by 2025-01-21. Happened: "Réhabilitation et extension du Collège Elsa Triolet à Vénissieux", https://www.boamp.fr/pages/avis/?q=idweb:"24-121444", 2024-10-25, 642 days later. Bundle W4BSFR0001.
3. Three steps, Ville de Chécy, médiathèque and maison des associations. Architect contest https://www.boamp.fr/pages/avis/?q=idweb:"22-97484" on 2022-07-13; first works call https://www.boamp.fr/pages/avis/?q=idweb:"24-6745" on 2024-01-23 (559 days); supplies call "Fournitures de mobiliers Médiathèque et maison des associations" https://www.boamp.fr/pages/avis/?q=idweb:"25-42026" on 2025-04-13 (446 days after the works call). Bundle W4BSFR0206. One case; the fit-out step is rare (see signal 3).
A relaunch case: Eurométropole de Strasbourg, Médiathèque Nord in Schiltigheim: first works call https://www.boamp.fr/pages/avis/?q=idweb:"21-55016" on 2021-04-23, "Reconsultation des lots 04 et 08" https://www.boamp.fr/pages/avis/?q=idweb:"21-87621" on 2021-06-25, 63 days later (bundle W4BSFR0110).

### What each kind of supplier does with it
- (a) Works contractors: put the building on a watch list the day the architect call appears. Expect nothing for six months. One in four gets a matching works call on BOAMP within 24 months and one in three within 36 (about 13% of the matches are other works at the same site); the typical date is 14 to 17 months out (card median 435 days inside 730; own median 505 inside 36 months, middle half 334 to 702). Add about 200 days when the architect call is a design contest (median 674 against 473). Best kinds: sports halls, schools, pools (38% to 42% within 36 months). Weakest: housing (18%).
- (b) Technical building systems (heating, ventilation, electricity, lifts): the lots sit inside the works call, so the same dates apply. The extra opening is the second round: 37% of first works calls are followed by a fresh further works call for the same building within a year (41% on the card, which also counts correction notices), card median 90 days, and 14% say outright that lots got no valid bid and are put out again (median 105 days). Later calls name a technical trade more often than first calls (174 against 96). A firm that missed the first deadline, or saw no bid on its lot, should watch that buyer for three to five months.
- (c) Fit-out suppliers (furniture, kitchens, AV, signage): do not wait for a named supplies call on BOAMP; it comes for 3 in 100 buildings. Libraries and cultural buildings are the exception (1 in 8), then crèches (1 in 16). When it comes it is about 16 months after the first works call (median 484 days) and about 34 months after the architect call. For the other 97 the buyer furnishes through a standing framework or a small purchase: use the works call date plus 12 to 24 months as the date to phone the buyer.

### Who else can see it
Every notice is free on boamp.fr and by API, and commercial tender-alert services resell the same notices. They alert on the notice of the day. The link from an architect call to the works call 14 months later needs the join over time, by buyer and building name; I did not check whether any alert vendor sells it. The Mégalis acts are open too but arrive as PDFs, many of them scans (24 of the 54 PDFs I fetched had no text layer and needed OCR).

### What contradicts an earlier claim
- Lane w4-decisions-text said the programme approval is followed by "the architect call (median 52 days) and the works call about a year later". Measured here by building name: the architect call comes a median 16 days after the act (12 cases, middle half 5 to 27). The works call comes about two years after it: within 365 days 1 of 81 (a doubtful match), within 730 days 5 of 52, at 592 to 695 days. The earlier card counted any call for the project after programme, final-design (APD) and contest acts together (29 of 305, median 52 days, lift 1.81); split by step, the architect call sits at about 16 days and the works call at about 590 to 700 days.
- Lane w4-precursors scored all designer calls: 18.5% at 730 days, baseline 2.8%, lift 6.57, median 409. For named buildings only, with Commune / Ville / Mairie spellings merged: 26.3% at 730 days, baseline 4.5%, lift 5.80 (4.1 counted fairly, see the hand check), median 435. Same signal, higher odds, not a contradiction.
- The European fit-out step (10.0% of buildings on TED, 12.2% in Finland within 36 months, hackathon/signals/proof/w3-construction-chain.md) does not carry to BOAMP: 3.1% within 36 months. The timing does agree (median 484 days here, 422 to 428 there).

### Limits
- BOAMP only. Buyer profiles and the regional press are not in it, so every hit rate is a floor. A third of the Breton acts (34 of 96) are from bodies never seen on BOAMP.
- Buyers are matched by name and département, not by SIREN (the BOAMP records used here carry none).
- Signals 4 and 5 are one region, three years, 96 acts: small numbers, wide intervals.

### Files
- Bench signal files: hackathon/lab/signals/w4/w4bs-fr-*.json (11 files); own tender lists: hackathon/lab/corpus_extra/w4bs-fr-boamp-works.jsonl, w4bs-fr-boamp-supplies.jsonl, w4bs-fr-boamp-bretagne.jsonl; cards: hackathon/lab/cards/w4/w4bs-fr-*.md.
- Evidence bundles (all valid): /bulk3/runs/prompthack-viran/evidence/w4bs-fr-architect-call-works (40 hits, 12 misses, 6 open), w4bs-fr-works-call-more-works (33, 12, 5; one hit removed in the hand check), w4bs-fr-works-call-fit-out (40, 12, 5), w4bs-fr-programme-approval-architect-call (13, 12, 4), w4bs-fr-programme-approval-works-call (7, 12, 4).
- pairs.csv: 133 pairs, every one a bundle with both ends fetched. Hand check: scripts/fair.py, scripts/fair2.py, scripts/fair3.py, scripts/bcheck.py; data/fair.json, data/fair2.json, data/handread.json; caveats in hackathon/wave4/caveats/w4bs-fr-*.json. Scripts: scripts/build3.py (signal 1 to 3), scripts/fit.py, scripts/part2.py (signal 4 and 5), scripts/bundles.py, scripts/bundles2.py, scripts/pairs.py, scripts/section.py. Numbers: data/stats1.json, data/stats_fit.json, data/stats2.json, data/cards.json.


## Chains 3 and 4. Ireland and World Bank

## Helper iewb: Ireland school stage ladder; World Bank prequalification -> invitation -> award

Final, 28 Nov 2026, with the hand check of the PROVEN cards (part C, 22:30 UTC). Ten bench cards (ids w4bs-iewb-*), 168 evidence bundles (86 hit / 60 miss / 22 open), 86 strict pairs. Verdict words are the bench card's (PROVEN is written KEEP), except one card shown as PARTIAL by a caveat file after the hand check. "Own scorer" = this helper's script on the same data; where it differs from the card, both numbers are given and the reason.

| Signal (card id) | Verdict | Scoreable | Followed | Baseline (random days / matched organisations) | Lift | Median lead |
|---|---|---|---|---|---|---|
| IE Stage 2b -> main works tender naming the school (w4bs-iewb-ie-stage2b-main-works) | PARTIAL | 113 of 135 | 24 = 21% | 2.1% / 14% | 8.35 / 1.47 | 330 d |
| IE Stage 2a -> main works (…-ie-stage2a-main-works) | PARTIAL (too early) | 118 of 146 | 11 = 9.3% | 2.9% / 30% | 2.91 / 0.32 | 564 d |
| IE Stage 3 "Tender Stage" -> main works (…-ie-stage3-main-works) | DEAD | 116 | 1 = 0.9% | 3.6% / 12% | 0.32 / 0.11 | n/a |
| IE On Site -> fit-out supply call naming the school (…-ie-onsite-fitout) | PARTIAL | 101 of 113 | 14 = 14% | 1.3% / 5.3% | 8.13 / 2.46 | 293 d |
| IE On Site -> fit-out, post-primary schools only (…-ie-onsite-fitout-post-primary) | PARTIAL | 33 of 36 | 12 = 36% | 3.1% / 18% | 8.25 / 1.98 | 335 d |
| IE Completed -> fit-out (…-ie-completed-fitout) | PARTIAL on the card, useless in practice | 103 | 3 = 2.9% | 2.8% / 15% | 1.03 / 0.22 | 175 d |
| IE Pre Stage 1 -> design-team call (…-ie-prestage1-design-team) | PARTIAL (4 hits) | 134 of 144 | 4 = 3.0% | 0.6% / 2.7% | 3.38 / 1.10 | 178 d |
| WB prequalification notice -> contract award notice, same contract (w4bs-iewb-wb-prequal-contract-award) | KEEP (hand check: 19 of 20 right; card holds) | 431 of 529 | 93 = 22% (2018 on: 65%); after the hand check 89 = 21% (2018 on: 62%) | code never seen before the signal (0 of 158) | organisation level 2.65 | 643 d |
| WB works prequalification -> any works invitation of the same project (…-wb-prequal-works-project-invitation) | PARTIAL (card says PROVEN; caveat written: 16 of 20 hits read are another contract) | 188 of 241 | 120 = 64% | card: 8.6% / 28%; fair: 46% to 60% | card: 7.20 / 2.34; fair: 1.0 to 1.3 | 276 d |
| WB prequalification -> public invitation for the same contract (…-wb-prequal-same-contract-invitation) | PARTIAL | 463 of 529 | 32 = 6.9% | code never seen before (0 of 39) | organisation level 4.35 | 353 d |

---

### A. Ireland: the Department of Education stage list as a chain

**Where public.** Department of Education, "Current status of large scale projects being delivered under the school building programme", https://www.gov.ie/en/department-of-education/services/major-projects/ (PDF, replaced in place about monthly; Irish public sector information, reuse under CC BY 4.0 as stated for gov.ie content). No old versions on the site: history rebuilt from 24 Internet Archive versions, 11 Oct 2020 to 2 Oct 2025, plus the live file as at 31 Oct 2026. Every signal date is the first archive capture of the version that first shows the change (date_basis archive_capture): the true day is that day or earlier, so leads are understated. Gaps between versions: 30 Apr 2022 to 6 Mar 2023, 8 Dec 2024 to 2 Oct 2025, and 2 Oct 2025 to the live file. A search of the archive index for more versions timed out; not extended.
Tender side: TED Irish competitions 2021 to 27 Nov 2026 (24,851; full description and lot text from 2023, first 700 characters before) and the eTenders open file of the Office of Government Procurement (data.gov.ie, CC BY 4.0; 74,670 published competitions 2013 to 30 Sep 2026; titles only), all contract types. eTenders notices from mid-2023 on open at https://www.etenders.gov.ie/epps/cft/prepareViewCfTWS.do?resourceId=<Tender ID>; older ones are no longer public.

**Join (named building).** A notice counts for a school when the school's roll number, or its name with a fitting school word and its town, stands in the buyer, title, description or lots. 752 notices name one of the 430 listed projects (778 school-notice pairs: main works 205, small works 138, fit-out supplies 115, design team 47, other 273). Bundle tenders: only 21 notices name two or more listed schools and none names five or more, so the Department / NDFA / education and training board bundles are mostly NOT readable by school name; that is the main reason for misses.

**Event.** First list version in which a project stands at a stage it was not at in the version before; one event per project and stage; projects already at the stage in the first version are left out.

#### Step table (own scorer; windows closed against 30 Sep 2026; "random" = same school, 20 random days)

| Stage first shown | Events closed 1 y / 2 y | Design-team call | Main works tender 1 y (year before; random) | Main works 2 y (random) | Fit-out call 1 y (year before; random) | Fit-out 2 y (random) |
|---|---|---|---|---|---|---|
| Pre Stage 1 | 134 / 126 | 1 y 3 = 2.2%; 2 y 4 = 3.2%; median 178 d | 2 = 1.5% (0.7%; 1.2%) | 3 = 2.4% (2.3%) | 3 = 2.2% | 5 = 4.0% (2.7%) |
| Stage 1 | 132 / 124 | 1 y 3 = 2.3% (year before 3.8%) | 3 = 2.3% (1.5%; 1.7%) | 3 = 2.4% (3.6%) | 2 = 1.5% | 3 = 2.4% (2.6%) |
| Stage 2a | 119 / 112 | 0 | 2 = 1.7% (2.5%; 4.5%) | 11 = 9.8% (10.2%); median 564 d, middle half 412 to 638 | 1 = 0.8% | 1 = 0.9% |
| **Stage 2b** | 114 / 107 | 0 | **14 = 12.3% (0.9%; 6.1%)** | **24 = 22.4% (14.5%); median 330 d, middle half 263 to 420** | 1 = 0.9% | 3 = 2.8% (2.9%) |
| Stage 3 (Tender Stage) | 100 / 89 | 0 | 1 = 1.0% (**11.0% in the year before**; 3.6%) | 2 = 2.2% (5.8%) | 1 = 1.0% | 5 = 5.6% (7.3%) |
| **On Site** | 103 / 86 | 0 | 0 | 0 | **9 = 8.7% (1.0%; 4.1%)** | **13 = 15.1% (9.4%); median 309 d, middle half 253 to 468** |
| Completed / left the list | 86 / 76 | 1 | 0 | 0 | 2 = 2.3% (**12.8% in the year before**; 3.7%) | 3 = 3.9% (9.0%) |

Why the card's lift (8.35) and the own scorer's (1.54 at two years) differ for Stage 2b: the card's random days stay away from the signal's own window (2.1%); the own scorer draws random two-year windows anywhere in 2021 to 2026, which often contain the school's one tender (14.5%). The honest reading is the middle one on the card: against matched schools without the signal the lift is 1.47 (interval 0.83 to 2.58), below the bar.

The list's own ladder (days between first sightings, same project): Stage 1 -> 2a median 599 d (103 of 139 reached it; middle half 300 to 838); 2a -> 2b 394 d (97 of 173; 228 to 674); 2b -> Stage 3 854 d (59 of 144; 496 to 942); Stage 3 -> On Site 432 d (103 of 124; 346 to 688); On Site -> completed 780 d (90 of 140; 593 to 1,033).
Tender chain per school: design-team call -> main works within 3 years 4 of 21 = 19% (median 1,042 d, n=7); main works -> fit-out call within 3 years 5 of 71 = 7% (median 1,173 d, n=19). Design-team calls naming the school exist for only 23 of 430 projects (the Department appoints design teams from frameworks).

#### A1. Stage 2b -> main works tender. PARTIAL
- **Rule.** If a school project is first shown at Stage 2b (Detailed Design) in the Department's list, expect a main works tender naming the school on TED or eTenders within 730 days.
- **Numbers (card).** 135 signals issued, 113 scoreable, 24 followed = 21% (interval 15% to 30%); random days 2.1% (lift 8.35, interval 2.56 to 27.3); matched schools without the signal 14% (lift 1.47: FAILS); same schools in the two years before 6.2%; median lead 330 d (middle half 263 to 420), 96% at least 30 days ahead. Holds after the cut date: NO (cut 6 Mar 2023: before 25% = 21 of 84, after 10% = 3 of 29).
- **Knob (how long we wait).** 365 d: 10% (14 of 135), catches 43% of the named main works tenders; 730 d: 21% (24 of 113), catches 72%; 1,095 d: 27% (26 of 96), catches 83%.
- **By kind of school (own scorer, two years).** Special schools 5 of 9 = 56%; primary 9 of 36 = 25%; post-primary 10 of 62 = 16%. By period: first shown 2020 to 2022: 14 of 48 = 29%; 2023 to 2024: 10 of 59 = 17%.
- **Cases (measured, both ends opened 28 Nov 2026).**
  - Saw 24 Dec 2021 (archive capture): St. Corban's NS, Naas, roll 17254C, "Stage 2b (Detailed Design)" https://web.archive.org/web/20211224184536/https://assets.gov.ie/100106/550d327e-96e4-41e5-b990-262a39d4be7c.pdf . Predicted: main works tender naming the school before 24 Dec 2023. Happened 14 Feb 2023, 417 days later: TED 94157-2023, "Construction of new 2 Storey School at Naas Co. Kildare" https://ted.europa.eu/en/notice/-/detail/94157-2023 .
  - Saw 22 May 2021: Kolbe Special School, Portlaoise, roll 20100P, Stage 2b https://web.archive.org/web/20210522093524/https://assets.gov.ie/100106/550d327e-96e4-41e5-b990-262a39d4be7c.pdf . Happened 15 Jul 2022, 419 days later: TED 381910-2022 "New School Building for Kolbe Special School, Portlaoise, Co. Laois" https://ted.europa.eu/en/notice/-/detail/381910-2022 .
  - A miss: Dun Laoghaire ETNS, roll 20503O, Stage 2b first seen 22 May 2021; no works tender names the school up to Nov 2026 (bundle W4BSIEWB-2B-20503O).
- **Open predictions from the live file (as at 31 Oct 2026, not yet in the archive, not in the card):** newly at Stage 2b: St Teresa's Special School Ballinasloe (20328W), Cuan na Gaillimhe NS Knocknacarra (20462D), St Vincent's Special School Lisnagry (19200M), GS Chnoc na Ré Sligo (20044I), St. Canice's Rosbercon (01840C), Holy Family School for the Deaf Cabra (20495S), Gaelscoil de hÍde Roscommon (20126K), Gaelcholáiste Phort Láirge (68078U), Roscommon Community College (72290R).

#### A2. Stage 2a and Stage 3: one too early, one too late
- Stage 2a -> main works within 730 d: PARTIAL on the card (11 of 118 = 9.3%; random days 2.9%; matched schools 30%, lift 0.32; nothing after the cut date). Knob: 365 d 1.4%, 730 d 9.3%, 1,095 d 17% (15 of 86). Median 564 d. It is Stage 2b seen a year earlier with a third of the yield.
- Stage 3 -> main works within 365 d: DEAD (1 of 116 = 0.9%; same schools in the year BEFORE 12%). The list prints "Stage 3 (Tender Stage)" after the tender notice is out. Knob: 183 d 0.9%, 365 d 0.9%, 730 d 2.0%. What does follow Stage 3 is small works by the school (6.0% in a year against 1.9% on random days, median 37 d): enabling works, not the contract.

#### A3. On Site -> fit-out supply call. PARTIAL; real only for post-primary schools
- **Rule.** If a school project is first shown On Site, expect a supply call for furniture or room equipment naming the school on TED or eTenders within 730 days.
- **Numbers (card, all schools).** 113 issued, 101 scoreable, 14 followed = 14% (interval 8.4% to 22%: FAILS the 10% lower bound); random days 1.3% (lift 8.13, interval 1.76 to 37.6); matched schools 5.3% (lift 2.46, interval 0.98 to 6.15: FAILS); two years before 2.0%; median lead 293 d (middle half 241 to 453), all at least 30 days ahead. Holds after the cut date (15% = 12 of 79 before 14 Nov 2023, 9.1% = 2 of 22 after).
- **Knob.** 365 d: 8.0% (9 of 113), catches 51% of the named fit-out calls of these schools; 730 d: 14%, catches 79%; 1,095 d: 16% (13 of 79), catches 92%.
- **By kind of school (own scorer, two years): post-primary 11 of 27 = 41%; primary 2 of 50 = 4%; special schools 0 of 9.** The post-primary card: 36 issued, 33 scoreable, 12 = 36% (interval 22% to 53%), random days 3.1% (lift 8.25), matched schools 18% (lift 1.98, interval 0.86 to 4.56: the one failed check, small numbers), median lead 335 d (255 to 473); knob 365 d 19%, 730 d 36%, 1,095 d 38%; holds after the cut date (41% before, 27% after).
- **What is bought** (115 fit-out notices naming a listed school, 2013 to 2026): loose furniture and lockers 34; woodwork, engineering and technology room equipment 30; science laboratory 19; PE and sports 10; IT and audio-visual 6; art and music 6; home economics and kitchen 3; other 7. 80 of the 115 are on eTenders only (below the EU threshold). Buyer on the notice: the school itself 48, an education and training board 23, other 44.
- **Completed is too late**: 12.8% of schools had their fit-out call in the year before the list says Completed, 2.3% in the year after (card: 3 of 103, lift 1.03).
- **Cases.**
  - Saw 6 Mar 2023: St Joseph's College, Lucan, roll 60263V, "On Site" https://web.archive.org/web/20230306172740/https://assets.gov.ie/236734/ba92fba1-2d82-4781-b226-fc4f640f0276.pdf . Happened 16 Apr 2024, 407 days later: TED 223434-2024, supply and delivery of science laboratory equipment to St. Joseph's College, Lucan (60263V) https://ted.europa.eu/en/notice/-/detail/223434-2024 .
  - Saw 6 Mar 2023 (same list version): Scoil Mhuire Naofa, Carrigtwohill, roll 18000W, "On Site". Happened 18 Sep 2023, 196 days later: eTenders call 2426142, classroom loose furniture, office, staffroom and library furniture in 3 lots, estimated EUR 118,000, "to be supplied and installed in November, once the building has been handed over" https://www.etenders.gov.ie/epps/cft/prepareViewCfTWS.do?resourceId=2426142 . One of the two primary-school hits.
- Open from the live file (as at 31 Oct 2026), post-primary projects newly On Site: St Colman's Fermoy (62260C), St Francis College Rochestown (62460K), Gaelcholaiste Mhuire Cork (62531H), Portmarnock Community School (91324P), Coláiste Cholmcille Inverin (71250A), Coláiste an Eachraidh Athenry (76102K), Newtown School Waterford (65010R), Coláiste Chraoibh Abhainn Kilcoole (76076M), Gaelcholáiste na Mara Arklow (76106S), Presentation/De La Salle Bagenalstown (61150N), Patrician Newbridge (61681V), Cross and Passion Kilcullen (61690W), St Mary's Naas (61730I), Franciscan College Gormanston (64420I), Sacred Heart Clonakilty (62170B), Curragh Post Primary (70660O), Coláiste Ríoga (76614O).

#### A4. Pre Stage 1 -> design-team call. PARTIAL on the card, 4 hits
134 scoreable, 4 = 3.0% (random days 0.6%; lift 3.38 with interval 0.5 to 23). Design teams come from frameworks; a call naming the school is the exception. Not usable.

#### What each supplier does (Ireland)
- **(a) Works contractors.** Diff the list monthly and act on "Stage 2b": 12% of projects have a notice naming the school within a year and 22% within two (median 11 months), usually first as the prequalification of the main contractor. Do not wait for "Stage 3": by then the notice has been out (11% in the year before, 1% after). Four of five Stage 2b projects show no named notice in two years (bundles and frameworks that name no school, or delay: the list's own 2b -> Stage 3 median is 854 d), and the yield fell to 10% for projects first shown after March 2023, so treat a Stage 2b line as a watch-list entry, not a forecast.
- **(b) Technical building systems (mechanical, electrical, lifts).** Same clock as (a): 84 of the 205 main-works notices naming a listed school are separate mechanical or electrical specialist contracts, published with the main contractor notice (13 of the 24 Stage 2b hits have three or more main-works notices naming the school within the two years). A building-systems maker sells to those specialists: the Stage 2b line gives the school about 11 months before they are named in a prequalification.
- **(c) Fit-out (furniture, room equipment).** Trigger is "On Site", and only post-primary schools: 4 in 10 publish a named supply call within two years (median 10 to 11 months after first On Site), mostly on eTenders below the EU threshold, bought by the school's board itself. Primary and special schools almost never run a named open call (2 of 59). "Completed" is too late.

#### Who else can already see it
The list is a well-known public PDF; any Irish contractor can read the current version. What is not public is the change: the Department keeps no old versions and prints no date of change, so "first shown at Stage 2b / On Site" needs a monthly copy. Tender-alert services start at the notice, 10 to 11 months later.

#### Limits
Named-notice join only (bundles naming no school are invisible). TED text 2021 to 2022 is cut at 700 characters; eTenders is titles only and ends 30 Sep 2026. List gaps of 10 months twice: events first seen on 6 Mar 2023 and 2 Oct 2025 are dated late (example: Scoil Iosa Ballina, tender 9 days after the capture). Five hits rest on an eTenders row whose page is no longer public (old platform): they count in the rates, have no bundle and are not in pairs.csv. Small numbers: 24 and 14 hits.

---

### B. World Bank: prequalification notice -> invitation -> contract award

**Where public.** World Bank procurement notices API, no key: https://search.worldbank.org/api/v2/procnotices?format=json&notice_type_exact=Invitation%20for%20Prequalification (737 notices, 2005 to 27 Nov 2026; 735 with a date and project); one notice: ...procnotices?format=json&id=OP00237647; page: https://projects.worldbank.org/en/projects-operations/procurement-detail/<id>. World Bank open data terms (CC BY 4.0). Tender side: all 46,526 dated invitations for bids on the same API and all contract award notices (lane w4-devfinance harvest of 28 Nov 2026).

**First finding: the notice type is dirty.** Full text of all 737 read: 529 are real prequalifications or initial selections; 126 are ordinary bid invitations filed under the type (84 of them one Indian project, P177876, in 2024); 63 have no text (2005 to 2016); 17 unclear. All numbers below are for the 529 (241 civil works, 49 goods and non-consulting, 239 without a group, mostly before 2017).

**Join.** Same project, dated after the notice, and (i) the same bid reference, or (ii) the same reference after dropping a trailing procedure code, with two shared object words, or (iii) the reference changed: every content word of one description inside the other (at least three) and the same numbers. Invitations found: 39, of which 2 by reference, 7 by reference stem, 30 by object words. Award notices found: 158, of which 113 by the same reference, 7 by stem, 38 by object words. With object words a sister lot can still be taken for the contract; bundles use only reference joins and near-identical descriptions.

#### Step table (own scorer; windows closed against 27 Nov 2026)

| Step | 6 months | 12 months | 24 months | 36 months | Median days (middle half) |
|---|---|---|---|---|---|
| Project approved by the board -> prequalification notice | | | | | 568 (168 to 1,302), n=488; 57 notices before approval |
| General procurement notice -> prequalification notice | | | | | 291 (47 to 718), n=366; 62 before it |
| Procurement-plan line with the same reference (w4-devfinance lists, 2023 on) -> notice | | | | | 44; found for 29 of 126 notices, 28 of them before the notice |
| Notice -> deadline for applications | | | | | 40 (22 to 49), n=239 |
| Notice -> PUBLIC invitation for the same contract | 6 of 516 = 1.2% | 18 of 504 = 3.6% | 32 of 463 = 6.9% | 33 of 431 = 7.7% | 371 (272 to 570), n=39 |
| Works notice -> any works invitation of the same project | 48 of 230 = 20.9% | 82 of 222 = 36.9% | 117 of 196 = 59.7% | 112 of 168 = 66.7% | 345 (131 to 593), n=175 |
| Notice -> contract award notice, same contract, all years | 5 of 516 = 1.0% | 19 of 504 = 3.8% | 75 of 463 = 16.2% | 93 of 431 = 21.6% | 648 (486 to 914), n=158 |
| the same, notices 2019 to 2026 | 5 of 199 = 2.5% | 18 of 187 = 9.6% | 66 of 146 = 45.2% | 72 of 114 = 63.2% | 552 (449 to 752), n=116 |
| the same, civil works only | 3 of 230 = 1.3% | 12 of 222 = 5.4% | 62 of 196 = 31.6% | 76 of 168 = 45.2% | 631 (494 to 828), n=115 |
| Public invitation -> award notice (the 39 with an invitation) | | | | | 343 (205 to 442), n=17 |
| For comparison: ANY works invitation -> award notice with the same reference, 2022 to 2024 | 41.9% | 66.4% | 76.5% of 6,008 | | 174 (110 to 284) |
| the same, 2017 to 2021 | 24.9% | 43.7% | 52.6% of 6,329 | | 201 (118 to 327) |

Reading: after a real prequalification the invitation goes to the prequalified firms and is NOT published as a notice in 93% of cases. The next public document for the same contract is the award notice, about 18 to 21 months later. 141 of the 490 notices with no public invitation still have an award notice (median 631 d after the notice).
The notice itself says when the invitation is expected in 320 of 529 cases (median 84 d after the notice, middle half 61 to 118). Where a public invitation exists it came a median 291 d after that stated month (n=17); the award notice came a median 584 d after the stated month (n=93).

#### B1. Prequalification notice -> contract award notice, same contract. KEEP
- **Rule.** If a World Bank borrower publishes a prequalification (or initial selection) notice, expect a contract award notice for the same contract on the bank's notice list within 1,095 days.
- **Numbers (card).** 529 issued, 431 scoreable, 93 followed = 22% (interval 18% to 26%; after the hand check 89 of 431 = 21%, and 80 of 129 = 62% for notices from 2018 on, see part C); the linked code is never in a notice before the signal (0 of 158; true by construction, the fair count is 1 of 529); organisation level for reference: 41% of projects after the signal against 15% on random days (lift 2.65) and 13% for matched projects (lift 3.23); median lead 643 d (middle half 491 to 823). After the cut date (18 Dec 2017) 65% (84 of 129), before it 3.0% (9 of 302): award notices only carry matching references from 2018 on, so read the rule as "about two in three, for notices from 2018".
- **Knob.** 730 d: 16% (75 of 463); 1,095 d: 22% (93 of 431); 1,460 d: 20% (81 of 403).
- **Case.** Saw 20 Jul 2023: Croatia, Ministry of Physical Planning, Construction and State Assets, prequalification for "Reconstruction Works for Clinical Hospital Center Zagreb - Rebro III Phase", reference MOPPCSA/ER&PHPP/C1.2.2/W-RFB https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00237647 . Predicted: award notice for the same contract before 19 Jul 2026. Happened 20 Nov 2024, 489 days later, same reference https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00323932 . No public invitation for bids in between.

#### B2. Works prequalification -> any works invitation of the same project. PARTIAL (the card says PROVEN; caveat file written, see part C)
- **Rule.** If a borrower publishes a prequalification notice for a works contract, expect an invitation for bids for works of the same project within 730 days.
- **Numbers (card).** 241 issued, 188 scoreable, 120 followed = 64% (interval 57% to 70%); random days 8.6% (lift 7.20, interval 4.50 to 11.5); matched projects 28% (lift 2.34, interval 1.81 to 3.04); the two years before 26%; median lead 276 d (middle half 131 to 404); after the cut date (24 Aug 2022) 75% (43 of 57), before 59% (77 of 131).
- **Knob.** 365 d: 40% (85 of 214); 730 d: 64%; 1,095 d: 71% (114 of 160).
- It says "this project is now tendering works", not "this contract is out": read by hand, 16 of 20 random hits are another works package of the project. Counted fairly the notice adds little: 59.7% in the two years after the notice, 46.2% in the two years after that window (52.4% in the window for the same 145 events), 59.8% for other works projects of the same region and age. The 32 hit bundles were taken out (none showed the prequalified contract); the 12 miss and 4 open bundles stay. Nothing of this rule is in pairs.csv.

#### B3. Prequalification -> public invitation for the same contract. PARTIAL
- 463 scoreable, 32 = 6.9% (interval 4.9% to 9.6%: fails the 10% bound; of the 25 hit bundles 5 did not survive the hand read and were taken out, so the true rate is nearer 5 to 6%); code never seen before the signal (0 of 39); median lead 353 d (240 to 470). Knob: 365 d 3.6%, 730 d 6.9%, 1,095 d 7.7%. After the cut date 9.3%, before 5.9%.
- **Case (a building).** Saw 10 Jan 2024: Guyana, Ministry of Education, prequalification for "The Construction of Christianburg Multilateral School", GY-MOE-394118-CW-RFB https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00267400 . Happened 18 Dec 2024, 343 days later: invitation for bids, same description, new reference GY-MOE-465937-CW-RFB https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00329447 .

#### By kind of works and by region (the 529; two-year windows unless said)

| Kind | Notices | Public invitation, same contract | Any works invitation of the project | Award notice 2 y / 3 y | Median days to award notice |
|---|---|---|---|---|---|
| Roads and bridges | 136 | 12 of 124 = 9.7% | 35.5% | 15.3% / 15.9% | 575 (505 to 749) |
| Water, sanitation, irrigation, dams | 158 | 9 of 147 = 6.1% | 32.7% | 10.9% / 16.9% | 798 (502 to 1,436) |
| Power | 100 | 3 of 86 = 3.5% | 27.9% | 12.8% / 25.3% | 783 (666 to 961) |
| Buildings: hospitals and schools | 9 | 1 of 7 | 2 of 7 | 1 of 7 / 1 of 6 | 737 (n=3) |
| Other buildings | 25 | 2 of 19 | 3 of 19 | 5 of 19 / 3 of 16 | 502 (436 to 674) |
| Rail, ports, airports | 37 | 0 of 33 | 36.4% | 27.3% / 27.6% | 518 (474 to 614) |
| Other (IT systems, operators, equipment) | 64 | 5 of 47 = 10.6% | 40.4% | 29.8% / 41.3% | 600 (364 to 791) |

Notices from 2019 on, award notice within three years: roads 14 of 20, water 16 of 31, power 16 of 25, rail/ports/airports 6 of 9, other buildings 3 of 4, hospitals and schools 1 of 2.

| Region | Notices | Public invitation | Any works invitation of the project | Award notice 3 y | Median days to award notice |
|---|---|---|---|---|---|
| South Asia | 115 | 6.4% | 46.4% | 21.1% | 914 |
| Eastern and Southern Africa | 100 | 2.3% | 36.8% | 32.9% | 656 |
| Europe and Central Asia | 89 | 9.6% | 6.0% | 6.2% | 646 |
| Western and Central Africa | 82 | 13.3% | 50.0% | 53.1% | 538 |
| East Asia and Pacific | 67 | 6.5% | 25.8% | 5.2% | 424 |
| Middle East and North Africa | 32 | 0 of 30 | 23.3% | 14.8% | 764 |
| Latin America and Caribbean | 22 | 3 of 12 | 7 of 12 | 5 of 10 | 482 |

Buildings are a marginal use of prequalification at the World Bank: 9 hospital or school notices and 25 other buildings in 20 years. It is a tool for roads, water and power. Only 183 of 3,281 investment projects approved 2010 to 2022 (5.6%) ever published one.

#### What it is worth, and to whom
- **(a) Works contractors.** The notice is the tender for them: applications close a median 40 days after it, and only prequalified firms may bid. A contractor who first sees the contract at the invitation is too late in 93% of cases, because there is no public invitation. So the gain is to watch the prequalification type itself (16 to 38 real notices a year since 2019) and the step before it: board approval (median 568 d earlier, very wide) and the general procurement notice (median 291 d earlier). The plan line gives only about 6 weeks.
- **(b) Technical building systems and equipment suppliers.** They sell to the shortlisted contractors, who price their bids between the invitation and the bid deadline. That window opens some 3 to 12 months after the notice (stated month: median 84 d after the notice; real slip where measurable: median 291 d more) and the contract is signed about 18 months after the notice. The catch: the list of prequalified firms is not published as a notice. The API has no notice type for prequalification results and none was found on the bank's list; bidders appear only in the contract award notice (all 34 award notices in the bundles carry a bidders section), that is after signature. Before that the shortlist has to come from the borrower's agency or from the applicants themselves (the notice names the agency and the place where applications are handed in).
- **(c) Fit-out suppliers.** Nothing here: 9 hospital or school notices in 20 years. The award notice (winner, price, date) is their usable signal, as for any World Bank works contract: any works invitation -> award notice within a year 66%, median 174 d (2022 to 2024).
- **Who else sees it.** Everyone who reads the bank's notice list or its paid mirrors (UNDB, dgMarket) sees the notice the same day; the edge is only in cleaning the type, in the award clock and in knowing that no public invitation will follow.

#### Not done
ADB and AfDB two-step (lists w4df-adb-*, w4df-afdb-*): no time. Procurement-plan step only through lane w4-devfinance's plan-line lists (2023 on).

---

---

### C. Hand check of the PROVEN cards (28 Nov 2026, 22:15 to 22:35 UTC)

Two cards came out PROVEN. For each: 20 hits drawn at random from all card hits (fixed seed, not from the bundles), signal against tender, then check (a) the date spread of the tender file and (b) whether the signal is a first sighting by construction.

| Card | Hits read | Right | (a) early rows in the tender file | (b) first sighting by construction | Caveat |
|---|---|---|---|---|---|
| w4bs-iewb-wb-prequal-contract-award | 20 of 93 at random, then all 21 hits not joined by the same reference, then the signature date of all 93 | 19 of 20 the same contract | 32 of 16,429 award rows are dated before 2017. They do not feed the code join; they only mean notices before 2018 cannot hit (9 of 302), which lowers the card's rate | Yes: the join only looks at award notices dated after the prequalification notice, so the card's placebo (0 of 158) is true by construction. Fair count, the same join run backwards: 1 of 529 notices has a matching award notice dated before it (a re-tender), against 158 after | none, the card holds |
| w4bs-iewb-wb-prequal-works-project-invitation | 20 of 117 at random (own count of the card's 120) | 4 of 20 are works the prequalification could lead to; 16 of 20 are another contract of the project | 257 of 16,563 works invitations are dated before 2017 (the group code is nearly absent before), so random days before 2017 cannot contain one: the card's random-day baseline of 8.6% is too low | No (23% of the projects had a works invitation in the two years before; card: 26%), but the project is a works project anyway | written, show as PARTIAL |

**Award card, detail.** In the random 20: 15 with the same reference and the same description; 2 with the same description under a new reference (Dominica east road, Grand-Lahou coastal protection); 2 where the award is for part of the prequalified works or the works were merged into a larger contract (Dhaka sewer networks WD5 -> WD 5A; Antananarivo sludge site -> canal C3 and sludge site); 1 wrong (West African power interconnector: the lot 1A line in Nigeria joined to the award for the lines in Niger, Burkina Faso and Benin). Two of the 19 are the same contract but no lead: the award notice came 24 and 84 days after a prequalification notice that was uploaded late or issued a second time. Reading all 21 card hits that are not same-reference joins: 3 wrong (the one above; Dominica east road lots 1 and 3 joined to the award for lots 2 and 4; Senegal "Marché B" joined to the award for "Marché A"). Contract signature date, given in 45 of the 93 award notices: after the prequalification notice in 44, a median 659 days after it (middle half 539 to 808); in 1 the contract was signed three years before the notice date on the site (Pakistan, Guddu barrage: late upload). The award notice follows the signature by a median 16 days. So 89 of the 93 hits stand: 89 of 431 = 21% over all years, 80 of 129 = 62% for notices from 2018 on. All 93 award notices have a bidders section. The one wrong-order case was in a bundle and in pairs.csv: taken out of both. The three wrong-contract hits were never in a bundle.

**Project-level card, detail.** In the random 20 the first works invitation of the project after the notice (and the others in the window) was read against the prequalified contract. Could be the prequalified works, 4: Kazakhstan Jezqazgan - Karagandy road contract (same reference stem), Pakistan Akram Wah canal, Niger RN 11 corridor (a section of it, after the main award), Senegal family latrines. Another contract, 16: for example a grain silo prequalification followed by the rehabilitation of a seed station, a wastewater plant followed by a water network lot, a transmission-line lot followed by a telecommunications contract. Fair comparisons, own count on the same data: works invitation of the project in the two years after the notice 117 of 196 = 59.7%; in the two years before 45 of 196 = 23.0%; in the two years after the window 67 of 145 = 46.2% (the same 145 events in the window: 52.4%); other investment projects of the same region approved within a year of it, at the same project age: 20.7% of all, 59.8% of those that ever published a works invitation. For notices from 2019 on: 66.9% in the window (83 of 124), 58.9% in the two years after it (43 of 73). Against a fair baseline the lift is between 1.0 and 1.3, and the hit is mostly not the prequalified contract. The 32 hit bundles (all read: none shows the prequalified contract itself) were taken out of the evidence folder.

**Not PROVEN, checked on the way.** The invitation rule (PARTIAL): all 25 hit bundles read, 5 taken out of the bundles and of pairs.csv (a second near-identical notice for one invitation; an invitation one day after a late notice; a corrigendum filed as an invitation; two doubtful sister-lot joins in one Ivorian roads programme). The Irish cards are PARTIAL or DEAD. Their tender file has eTenders rows from 2013 but TED rows only from 2021, so the cards' random-day lifts (8.35 for Stage 2b, 8.13 for On Site) are too high for reason (a); the own scorer's 1.5 to 1.6 at two years (random days inside 2021 to 2026) and the matched-schools lifts (1.47, 2.46) are the fair figures. The Irish signals are not first sightings by construction: events are kept when a tender came before, and the "year before" columns show those. The Irish hits were not re-read by hand tonight beyond the 33 bundles made earlier, where both ends were opened.

### What contradicts an earlier claim
1. **World Bank "prequalification notice -> works invitation of the same project: 74% within two years, median 101 days" (lane w4-devfinance)** is inflated by the 126 bid invitations filed under the type: for those the project's next works invitation comes within two years in 91% and after a median 6 days. For real works prequalifications it is 60% within two years, median 345 d (card: 64% of 188, median 276 d), it is a project-level link, and by the hand check 16 of 20 such invitations are another contract (card shown as PARTIAL). For the SAME contract a public invitation follows in 6.9%.
2. **Ireland Stage 2b "9.0% of 144 in a year, 19.3% in two, random days 6.2%" (lane w4-asset-age, part bld, section 4, TED only)**: with eTenders, roll numbers, full text and stricter name matching it is 12.3% of 114 in a year and 22.4% of 107 in two; the card says 21% of 113. Same verdict (PARTIAL), new reasons: lift over matched schools 1.47, and only 10% (3 of 29) for projects first shown after March 2023.
3. **"Stage 3 (Tender Stage) announces the tender"**: false, the tender is out before the list says so (11.0% in the year before, 1.0% in the year after).
4. **"Fit-out follows completion"** (w4-asset-age left it as a guess): false. The supply calls come while the school is On Site and before "Completed" (12.8% in the year before Completed, 2.3% after), and only post-primary schools run them.

### Files
- Scripts: scripts/ie_chain.py (matcher and scorer), ie_bench.py, ie_bundles.py, wb_chain.py (classification, join, scorer, bench files), wb_bundles.py, wb_planstep.py, make_pairs.py. Data: data/ie_events.json, data/ie_named_notices.json, data/ie_chain_stats.txt, data/wb_events.json, data/wb_chain_stats.txt, data/wb_preq_full/ (the 737 notices as fetched), data/wb_planstep.txt.
- Tender lists: hackathon/lab/corpus_extra/w4bs-iewb-ie-school-named-notices.jsonl (1,194 rows, 416 schools), w4bs-iewb-wb-notices.jsonl (46,526 invitations and 16,429 award notices).
- Bundles (/bulk3/runs/prompthack-viran/evidence/<signal id>/, all valid, after the hand check): ie-stage2b-main-works 22 hit / 12 miss / 5 open; ie-onsite-fitout 11 / 12 / 5 (also the evidence for the post-primary card); wb-prequal-contract-award 33 / 12 / 4; wb-prequal-same-contract-invitation 20 / 12 / 4; wb-prequal-works-project-invitation 0 / 12 / 4. Five Irish hits without a bundle are in _rejected.csv. The 38 bundles taken out are kept outside the evidence folder (/bulk3/runs/prompthack-viran/w4-build-steps/iewb/removed_bundles/), with the reason per case in data/hc_removed_bundles.json.
- pairs.csv: 86 strict pairs (22 + 11 Irish, 20 + 33 World Bank), all with both ends opened on 28 Nov 2026.
- Caveat: hackathon/wave4/caveats/w4bs-iewb-wb-prequal-works-project-invitation.json. Hand-check scripts and outputs: scripts/hc_*.py, logs/hc_wb.log, data/hc_samples.json, data/hc_award_sig.json.


## Chain 5. Italy

## Italy: one project code (CUP) from design to works to furniture

Helper "it", lane w4-build-steps. State: Sat 28 Nov 2026, 22:50 UTC. All 11 bench cards are in. The PROVEN cards were read by hand (20 random hits each, plus every evidence pair); see "Hand check of the PROVEN cards". One card, w4bs-it-design-lot-works-health, is shown as PARTIAL after that read (caveat file written); the other seven PROVEN cards stand.

### Short answer

- In Italy every public investment gets a project code (CUP). Every tender lot on the national register (ANAC) must quote it. So the design lot, the works lot and the furniture lot of one building can be joined by the exact code, with no guessing.
- Best signal: **the Ministry of Education's ranking list of funded school projects**. 3,777 funded projects on five lists. 85% got a works lot quoting the same code within two years (3,218 of 3,777). 70% got one that was not a direct award (2,631). Median lead 223 to 229 days. Unfunded rows of the same lists: 2% (3 of 146) and 13% (96 of 729).
- Second signal: **the design-service lot**. 28,538 building codes whose first lot was a design service. 57% got a works lot under the same code within two years, 34% one that was not a direct award. Median lead 139 and 177 days.
- Furniture does **not** follow under the building's works code: 2 to 5% within three years for most kinds of building. Schools and nurseries buy furniture under a new code. The ministry's furniture-grant list of 2026 gives that code: 46% of 666 funded rows got a furniture lot within 150 days (median 90 days).
- Scanner rooms: the order is the other way round from the earlier claim. The device is ordered first (framework call-off), the room works lot under the same code comes after it: 31% within two years (470 of 1,536), median 340 days, and about three quarters of those works lots are direct awards.
- What these cards prove and what they do not: they prove the share and the lead time of the next lot under the same code. They do not prove a lift at buyer level (it is 1.0: these buyers tender works all the time). The one real control is on the school lists: funded rows 83 to 90%, unfunded rows 2 to 13%.

### Where the data is public

| What | Where | Licence | Date used |
|---|---|---|---|
| All tender lots (CIG) with procedure, value, CPV, dates | ANAC open data, https://dati.anticorruzione.it/opendata (monthly CSV files "cig") | CC BY 4.0 | the later of "publication date" and "record completed" |
| Which code each lot quotes | same site, file "cup" (CIG to CUP) | CC BY 4.0 | |
| One lot, live | https://api.anticorruzione.it/apicig/1.0.0/getSmartCig/CIG (JSON, no key); page for people https://dettaglio-cig.anticorruzione.it/cig/CIG | public | |
| Funded school projects with code | Ministry of Education and Merit, https://pnrr.istruzione.it (ranking lists, PDF annexes of the decrees) | public acts, no licence stated | first day the list is in the Internet Archive |
| Scanner codes (recovery plan M6C2 1.1.2) | list built by lane w4-asset-age/med from the public project register | public | day the code was public |

What I loaded: 6,474,896 lots from January 2018 to October 2026. 925,742 are works lots. 1,508,408 quote a project code. All counts below stop at 30 September 2026, because October is not complete yet.

A note on dates. 37% of design lots (46,973 of 128,239) were completed on the register later than their stated publication date, 15% more than 30 days later. I therefore use the later of the two dates as "public". In the 549 lot records opened live for the evidence, the creation date was never after that date.

A note on the baseline. The bench compares with "does this buyer publish any works tender in a random window". For an Italian municipality that is 91 to 98%, so the organisation-level lift is about 1.0. That number says nothing here. The signal does not say "this town will tender works". It says "this town will tender **this project, with this budget, under this code**". The fair controls are code-level: (1) was the code already in a works lot before the signal (the bench's placebo), and (2) what happens to rows of the same list that were not funded.

### Signal 1. School on the ministry's funded list -> works lot with the same code. Verdict: KEEP

Bench cards: w4bs-it-school-ranking-works (not a direct award) and w4bs-it-school-ranking-works-anylot (any procedure). Both pass every threshold.

**Rule.** If the ministry's ranking list shows a school, canteen or nursery project as funded, expect a works lot quoting the same project code within 730 days.

| | not a direct award | any procedure |
|---|---|---|
| Signals issued | 3,777 | 3,777 |
| Followed | 70% (2,631; 95% interval 68 to 71%) | 85% (3,218; 84 to 86%) |
| Baseline, same buyers, any works tender | 91% | 98% |
| Lift at organisation level (reference only) | 1.06 | 1.02 |
| Code already in a works lot before the list | 2 of 2,652 | 6 of 3,239 |
| Median lead | 223 days (middle half 142 to 253) | 229 days (174 to 309) |
| At least 30 days ahead | 100% | 100% |
| After the cut date (2024 list, 887 rows) | 67% (598) vs 70% before | 76% (674) vs 88% before |

Knob (how long we wait):

| Wait | not a direct award | any procedure |
|---|---|---|
| 365 days | 59% (2,222 of 3,777) | 66% (2,488 of 3,777) |
| 730 days | 70% (2,631 of 3,777) | 85% (3,218 of 3,777) |
| 1,095 days (2022 lists only) | 71% (2,041 of 2,890) | 88% (2,553 of 2,890) |

Control, same lists, rows that were **not** funded: new schools 2.1% (3 of 146) got a works lot in two years, preschools 13.2% (96 of 729). Unfunded nursery rows got one in 80% (126 of 157), because later decrees funded most of them.

Step table by list (funded rows; works lot = any procedure):

| List (day it was public) | Rows | List -> design lot in 12 months | List -> works lot in 12 months | in 24 months | Median days (middle half) | Not a direct award, 24 months |
|---|---|---|---|---|---|---|
| New schools (6 May 2022) | 216 | 27% (median 388 days) | 1.4% | 82.9% (179) | 530 (462 to 656) | 36.1% |
| School canteens (8 June 2022) | 600 | 71% (median 184) | 32.0% | 88.7% (532) | 386 (293 to 425) | 76.2% |
| Nurseries 0-2 (28 Sept 2022) | 1,516 | 78% (median 125) | 78.8% | 87.8% (1,331) | 231 (212 to 252) | 72.0% |
| 0-6 centres (28 Sept 2022) | 194 | | 80.4% | 93.8% (182) | 231 (205 to 256) | 78.4% |
| Preschools (28 Sept 2022) | 290 | | 77.2% | 89.7% (260) | 231 (208 to 258) | 69.3% |
| Nurseries, south (28 Sept 2022) | 74 | | 73.0% | 81.1% (60) | 242 | |
| New nursery plan (9 July 2024) | 887 | 66% (median 76) | 74.9% (664) | 76.0% (674) | 99 (87 to 111) | 67.4% |

The days cluster because each programme had one deadline for awarding the works. The 2024 plan had about four months, so the works lots came 87 to 111 days after the list.

How the first works lot was bought (3,218 lots): open procedure 20.8% (median value EUR 894,000), negotiated without notice 21.3% (EUR 619,000), other negotiated 35.6% (EUR 646,000), direct award 20.0% (642 lots; 343 of them are direct call-offs from a framework agreement, median EUR 1.34 million, and 297 are plain direct awards, median EUR 112,000), competitive framework call-off 1.0%. In 406 of 3,218 cases another body ran the tender for the municipality (a province, a central purchasing body, the national agency). So watch the code, not the buyer name.

By kind of intervention on the list (works lot within 24 months; median days): new nursery building 87.4% of 977; 233 | new build or extension, 2024 plan 76.2% of 538; 98 | demolish and rebuild nursery 91.7% of 384; 227 | new canteen 89.9% of 347; 386 | refit existing building 88.7% of 335; 236 | conversion, 2024 plan 74.9% of 243; 100 | extension 87.0% of 207; 225 | new school, demolish and rebuild on site 81.4% of 183; 572.5 (median grant EUR 4.2 million).

What follows the works lot under the same code:
- A separate technical-systems lot (heating, electrical, lifts, PV): 124 of 3,235 codes (3.8%). New schools 17 of 190, canteens 23 of 535, nurseries 58 of 1,332.
- A furniture or equipment lot within 24 months: nurseries 13 of 1,323, 0-6 centres 1 of 181, new schools 2 of 180, preschools 2 of 259, **canteens 56 of 531 (10.5%)**. When it comes it is late: median 742 to 1,148 days after the works lot.

**Older buildings first?** I did not need the school building register. The new-schools list itself prints the year each building was built, for all 362 candidates. Funded buildings are a little older: median 1967 (middle half 1960 to 1975) against 1971.5 (1962 to 1978) for the unfunded. Among the funded, age does not order the tenders:

| Year built | Funded | Works lot in 24 months | Median days |
|---|---|---|---|
| before 1950 | 8 | 100% | 498.5 |
| 1950 to 1964 | 86 | 84.9% | 590 |
| 1965 to 1974 | 66 | 74.2% | 532 |
| 1975 to 1984 | 45 | 86.7% | 537 |
| 1985 or later | 11 | 90.9% | 458.5 |

So: age helps a little to get on the list. The programme deadline, not age, sets when the tender comes.

Worked cases (both ends opened today, dates read from the documents):
1. Saw: Provincia di Salerno on the new-schools list, code H51B22000440006, built 1970, EUR 6,827,880 asked, "FINANZIATO". List public 6 May 2022: https://pnrr.istruzione.it/wp-content/uploads/2022/05/Avviso-48048_2021_Allegato_1_Scuole-Nuove.pdf (page 7). Predicted: a works lot with this code by 5 May 2024. Happened: works lot CIG A0001FE5AF, EUR 5,698,375, negotiated without notice, published 11 August 2023, 462 days later: https://dettaglio-cig.anticorruzione.it/cig/A0001FE5AF (record: https://api.anticorruzione.it/apicig/1.0.0/getSmartCig/A0001FE5AF).
2. Saw: Comune di Bergamo on the nursery list, code H11B22001630006, EUR 1,799,210, demolish and rebuild, "AMMESSO". List public 28 September 2022: https://pnrr.istruzione.it/wp-content/uploads/2021/11/m_pi.AOOGABMI.Decreti-DirettorialiR.zip (annex 1). Happened: works lot CIG 9549904E13, EUR 1,679,502, open procedure, published 23 December 2022, 86 days later: https://dettaglio-cig.anticorruzione.it/cig/9549904E13.
3. Saw: Comune di Sorrento on the 2024 nursery list, code E18G24000020006. List public 9 July 2024: https://pnrr.istruzione.it/wp-content/uploads/2024/05/DDG-23_13-06-2024_Graduatorie-Decreto-e-Allegato-1-1.zip. Happened: works lot CIG B35F6A88AD, EUR 689,790, open procedure, published 10 October 2024, 93 days later: https://dettaglio-cig.anticorruzione.it/cig/B35F6A88AD.

What each kind of supplier does with it:
- (a) Works contractors: the list is the sales list. Each row has the town, the budget and the kind of job. 57% of first works lots are negotiated procedures by invitation, so the contractor must be on the town's supplier roll and known to the technical office before the invitation goes out. The list gives 7 months of warning (3 months on the 2024 plan).
- (b) Building-systems firms: almost never a separate lot (3.8%). Their customer is the general contractor who wins the works lot. Use the list to know which projects exist, then the works award to know who to call.
- (c) Fit-out firms: not under this code. See signal 3. Canteens are the exception (10.5% buy kitchen equipment under the works code, two to three years later).

Who else can see it: everyone. The lists are on the ministry's site. But they are PDFs inside zip files, and no tender alert service joins them to lots by code. Italian contractors know the programmes; a foreign or regional supplier usually does not have the row-level list.

### Signal 2. Design-service lot -> works lot with the same code. Verdict: KEEP for buildings, buildings any procedure, schools and infrastructure; PARTIAL for health

Bench cards, all pass every threshold. The health card is shown as PARTIAL after my hand read: the code join holds, but one hit in five (14 of 66 read) is not works on a health building (see "Hand check of the PROVEN cards"). What all five prove is the share and the lead, not a lift.

| Card | Signals scored | Followed in 730 days | Code already in a works lot before | Median lead | Share of tenders in scope caught |
|---|---|---|---|---|---|
| w4bs-it-design-lot-works-buildings (not a direct award) | 28,538 | 34% (9,796) | 1,794 of 24,937 | 177 days | 6.3% |
| w4bs-it-design-lot-works-buildings-anylot (any procedure) | 28,538 | 57% (16,390) | 1,794 of 24,937 | 139 days | 4.0% |
| w4bs-it-design-lot-works-schools | 19,232 | 37% (7,105) | 1,265 of 17,121 | 152 days | 5.3% |
| w4bs-it-design-lot-works-health (shown as PARTIAL) | 3,116 | 28% (878) | 111 of 2,835 | 269 days | 1.5% |
| w4bs-it-design-lot-works-infrastructure | 30,026 | 30% (8,878) | 1,729 of 24,573 | 238 days | 5.5% |

Baseline and lift on the cards (buyer level, for reference only): the same buyers publish a matching works tender in a random window in 88% (buildings), 98% (any procedure), 89% (schools), 92% (health), 86% (infrastructure) of cases. Lift 1.02 to 1.05. So there is no lift at buyer level. The cards pass on the exact-code checks. Middle half of the lead: buildings 84 to 328 days, any procedure 55 to 285, schools 74 to 299, health 161 to 427, infrastructure 116 to 394. After the cut date (spring 2023) the share holds: buildings 30.7% (2,621 of 8,531) against 35.9% before; any procedure 64.3% against 54.5%; schools 33.5% against 38.4%; health 23.8% against 30.0%; infrastructure 30.7% against 29.1%.

Knob (how long we wait), share of signals followed:

| Card | 365 days | 730 days | 1,095 days |
|---|---|---|---|
| buildings, not a direct award | 29% (9,723 of 33,783) | 34% (9,796 of 28,538) | 38% (9,015 of 23,848) |
| buildings, any procedure | 49% (16,705 of 33,783) | 57% (16,390 of 28,538) | 60% (14,376 of 23,848) |
| schools | 32% (7,483 of 23,027) | 37% (7,105 of 19,232) | 40% (6,489 of 16,113) |
| health | 19% (671 of 3,495) | 28% (878 of 3,116) | 32% (885 of 2,776) |
| infrastructure | 22% (8,057 of 37,003) | 30% (8,878 of 30,026) | 32% (7,641 of 23,944) |

**Rule.** If the first lot quoting a project code is a design or engineering service (CPV 71), expect a works lot quoting the same code within 730 days. The signal is the design lot. The predicted tender is a different procedure with a different lot number.

The complete first-step list: 128,239 codes whose first lot is a design service (2018 to 2026). About 75,000 of them have the design lot in 2019 to 2023. My own count on these (all kinds of project):

| Step -> next step | within 12 months | 24 months | 36 months | Median days (middle half) |
|---|---|---|---|---|
| Design lot -> works lot, any procedure | 37.4% (28,151 of 75,174) | 47.1% (35,267 of 74,942) | 51.0% (35,145 of 68,965) | 171 (58 to 364) |
| Design lot -> works lot, not a direct award | 20.7% | 28.3% (21,213 of 74,942) | 31.4% | 240 (112 to 453) |
| Works lot -> furniture or equipment lot, same code | 1.6% (612 of 38,183) | 3.3% (1,140 of 34,872) | 4.7% (1,307 of 27,728) | 708 (369 to 946) |
| Works lot -> separate technical-systems lot, same code | 2.1% | 3.2% | 4.1% | 356 (103 to 749) |

By kind of building (design lot 2019 to 2023):

| Kind | Codes | Works lot 12 / 24 / 36 months | Not direct, 24 months | Median days | Furniture lot after works, 24 months | Systems lot, 24 months |
|---|---|---|---|---|---|---|
| Nursery | 2,194 | 76.4 / 80.3 / 83.5% | 59.2% | 113 | 1.9% | 2.6% |
| Community health house | 1,311 | 77.8 / 92.0 / 94.2% | 25.9% | 225 | 20.8% | 2.1% |
| School canteen | 758 | 74.8 / 78.0 / 81.6% | 60.7% | 125 | 11.4% | 3.3% |
| Social housing | 938 | 57.0 / 70.1 / 74.2% | 57.8% | 185 | 2.4% | 3.6% |
| Gym, sports hall | 4,033 | 49.3 / 57.7 / 61.9% | 37.9% | 146 | 2.7% | 4.6% |
| Library, culture | 1,526 | 40.7 / 54.5 / 59.7% | 36.3% | 217 | 7.8% | 7.5% |
| Hospital | 1,461 | 34.6 / 53.8 / 62.7% | 29.0% | 326 | 9.8% | 4.6% |
| Roads, bridges | 13,228 | 41.2 / 51.4 / 55.5% | 27.3% | 153 | 0.7% | 1.8% |
| School | 10,172 | 36.9 / 46.2 / 50.4% | 30.0% | 166.5 | 1.9% | 3.8% |
| Town hall, offices | 2,729 | 38.2 / 44.4 / 47.7% | 15.6% | 75 | 1.3% | 4.0% |
| University | 218 | 36.9 / 48.8 / 61.1% | 41.0% | 280 | 6.3% | 7.2% |
| Care home | 167 | 37.7 / 52.7 / 57.4% | 31.7% | 236 | 4.5% | 7.9% |
| Parks, urban space | 1,716 | 39.5 / 50.5 / 54.2% | 38.9% | 232 | 3.6% | 4.2% |
| Land safety | 8,632 | 32.0 / 42.5 / 44.3% | 31.0% | 238 | 1.5% | 1.5% |
| Water, sewer | 1,371 | 29.5 / 42.9 / 48.0% | 32.5% | 267 | 1.3% | 3.4% |
| Cemetery | 1,236 | 37.5 / 45.4 / 50.9% | 17.8% | 121.5 | 0.9% | 1.6% |
| Other or unclear | 23,608 | 27.9 / 36.8 / 40.3% | 20.9% | 209 | 3.9% | 3.8% |

The kinds are set by keywords in the lot title, so the labels are rough. The "Hospital" row is the weakest: of 27 hits with that label that I opened and read, 10 were not hospital works (the word also sits in street names and in the names of other bodies). The 14 community health houses and 5 care homes I opened were all what the label says.

What moves the odds:
- **Recovery-plan money.** Design lots flagged as recovery plan: 67.2% get the works lot in 24 months, median 123 days. Not flagged: 31.9%, median 240 days.
- **Year of the design lot** (12 / 24 / 36 months): 2019 35.7 / 47.1 / 51.8% | 2020 20.6 / 30.9 / 37.3% | 2021 28.3 / 40.4 / 44.2% | 2022 46.1 / 54.2 / 57.6% | 2023 42.1 / 50.9 / 55.4% | 2024 45.4 / 60.9% | 2025 47.7%.
- **Design fee** (buildings; not-direct works lot in 24 months; median days; median works value): under EUR 40,000: 24.3%; 119; EUR 345,000 | 40,000 to 140,000: 45.7%; 197; EUR 823,000 | 140,000 to 215,000: 32.5%; 262; EUR 1.78 million | 215,000 and more: 24.3%; 357; EUR 3.25 million. The middle band is the best: the job is big enough to be tendered and small enough to go fast.
- **How the first works lot is bought** (buildings, 14,228 first works lots within 730 days): direct award 40.6% (median EUR 72,800; 92 days after the design lot), open procedure 15.6% (EUR 1.16 million; 188 days), negotiated without notice 9.4% (EUR 581,000; 210 days), other negotiated 32.3% (EUR 630,000; 163 days). 1,233 of the 14,228 were run by another body than the one that bought the design.
- The lead is sometimes short: of 8,738 not-direct hits on buildings, 669 came within 30 days, 1,438 within 60, 2,244 within 90.

Worked cases:
1. Saw: Comune di Falciano del Massico, design lot CIG 8602748C38 (open procedure, architectural design, CPV 71220000-6) for the town stadium, code I96J20000530004, published 25 January 2021, record complete 24 February 2021: https://dettaglio-cig.anticorruzione.it/cig/8602748C38. Predicted: a works lot with this code by February 2023. Happened: works lot CIG 88042633AB, EUR 521,070, open procedure, published 2 July 2021, 128 days later: https://dettaglio-cig.anticorruzione.it/cig/88042633AB.
2. Saw: Comune di Massa, technical-support lot CIG 97524139CB for the demolition and rebuilding of a nursery, code C61B21002530001, record complete 4 April 2023: https://dettaglio-cig.anticorruzione.it/cig/97524139CB. Happened: works lot CIG 98484340D7, EUR 2,391,582, open procedure, published 31 May 2023, 57 days later: https://dettaglio-cig.anticorruzione.it/cig/98484340D7.

What each kind of supplier does with it:
- (a) Works contractors: a daily list of codes with a paid designer. For nurseries, canteens, housing and health houses the works lot follows in 4 to 7 months in three cases out of four. Use the design fee to size the job: the works lot is worth a median of 11 times the design fee (middle half 7 to 19 times; 8,904 building codes).
- (b) Building-systems firms: a separate systems lot under the same code is rare (3 to 4% in 24 months; libraries, universities and care homes 7 to 8%). The design lot tells them who the designer is. That is the person who writes the systems specification, months before the works tender.
- (c) Fit-out firms: do not wait for a furniture lot under this code (2 to 5%). Exceptions worth a watch list: community health houses (20.8% in 24 months), canteens (11.4%), hospitals (9.8%), libraries (7.8%).

Who else can see it: the register is open and Italian tender services resell it. They sell the lot, not the chain. Nobody shows "design lot bought, works lot not yet out" as a list. The join is free to build from the two open files.

### Signal 3. Nursery on the ministry's furniture-grant list -> furniture lot with the same code. Verdict: PARTIAL

Bench card w4bs-it-nursery-furniture-ranking-fitout. It fails one check only: "holds after the cut date". There is one list date (9 April 2026), so there is nothing to compare before and after. Score the next list when it comes.

**Rule.** If the ministry's furniture-grant ranking (calls of 3 February 2026, n. 22870 and n. 22871) shows a nursery or preschool project as admitted, expect a furniture or equipment supply lot quoting the same project code within 150 days.

- Signals 666. Followed 46% (306; 95% interval 42 to 50%).
- Baseline, same buyers, any furniture lot with a code in a random window: 23%. Lift 3.05 (2.63 to 3.54). Matched buyers without the signal: 31%, lift 2.32.
- Code already in a supply lot before the list: 1 of 357.
- Median lead 90.5 days (middle half 71 to 117). 97% at least 30 days ahead.
- It catches 27% of all coded furniture lots of these buyers in the period (449 of 1,654).

Knob: 90 days 23% (153) | 150 days 46% (306) | 170 days 52% (345).

By list and status (furniture lot within 90 / 150 / 170 days): complementary programme, admitted, 340 rows: 136 / 227 / 242, median 88.5 days | same, admitted with reservation, 58: 9 / 31 / 33 | national programme, admitted, 121: 7 / 32 / 47, median 161 days | same, with reservation, 147: 1 / 16 / 23. Control, rows not funded: 16 of 867 within 150 days (1.8%) and 0 of 164.

How they buy (306 lots within 150 days): direct award 77.8% (median EUR 48,700), open procedure 12.1% (EUR 280,000), negotiated without notice 7.2% (EUR 181,000). So three in four are small direct awards: the supplier must reach the town before the order, and the list says which towns have the money.

Worked cases:
1. Saw: Comune di Misterbianco on the list of the national programme, code G24D25004400007, EUR 772,000, "AMMESSO". List first archived 9 April 2026: https://pnrr.istruzione.it/wp-content/uploads/2025/03/26-03-22-Allegato-1-Graduatorie_arredi_PN_signed.pdf. Happened: supply lot CIG BC6F9ADB32, furniture for preschools, EUR 323,260, open procedure, published 20 July 2026, 102 days later: https://dettaglio-cig.anticorruzione.it/cig/BC6F9ADB32.
2. Saw: Comune di Fucecchio on the list of the complementary programme, code G34D26000430007, EUR 458,000, "AMMESSO": https://pnrr.istruzione.it/wp-content/uploads/2025/03/26-03-22-Allegato-1-Graduatorie_arredi_POC_signed.pdf. Happened: supply lot CIG BC5A04A589, outdoor furniture for a nursery and a preschool, EUR 163,075, open procedure, published 13 July 2026, 95 days later: https://dettaglio-cig.anticorruzione.it/cig/BC5A04A589.

Supplier kinds: (a) and (b) nothing. (c) fit-out firms: this is their list. 666 towns with a furniture grant and a code, four months before most orders.
Who else can see it: public PDF on the ministry's site; not in any tender feed.

### Signal 4. Works lot -> furniture or equipment lot with the same code. Verdict: PARTIAL

Bench card w4bs-it-works-lot-fitout-buildings. It fails two checks: the hit rate is too low (4.6%: 694 of 15,236; the lower end must reach 10%) and 276 of 2,212 codes already had a supply lot before the works lot (12%; limit 10%).

**Rule.** If a building's works lot quotes a project code, expect a furniture or equipment supply lot quoting the same code within 730 days.

- Signals 23,436, of which 15,236 can be scored. Followed 4.6% (694). Baseline at buyer level 62%, lift 1.29. Median lead 457.5 days (middle half 239 to 622).
- Knob: 365 days 2.7% (521 of 19,196) | 730 days 4.6% (694 of 15,236) | 1,095 days 7.8% (893 of 11,458).
- My own count on the design-first chain: 3.3% within 24 months (1,140 of 34,872), 4.7% within 36 months, median 708 days.
- Too rare to use as a general rule. It is worth a watch list only for some kinds: community health houses 20.8% in 24 months, canteens 11.4%, hospitals 9.8%, libraries 7.8%.
- Supplier kinds: (c) fit-out firms can list the works lots of health houses, canteens, hospitals and libraries and call the buyer about 18 months later. (a) and (b): nothing.

### Signal 5. Scanner: device order -> room works lot with the device's code. Verdict: KEEP (share and lead only; small direct jobs)

Bench card w4bs-it-device-order-room-works passes every threshold. And the reverse rule, card w4bs-it-room-works-device-supplies (room works lot -> a supply lot under the same code within 365 days), is **DEAD**: 14% followed (77 of 534), and 554 of 562 codes already had a supply lot before the room works. The device is bought first.

**Rule.** If a hospital's device supply lot (CPV 331) quotes a device project code of the recovery plan, expect a works lot (room works for the installation) quoting the same code within 730 days, any procedure.

- Signals 1,577, of which 1,536 can be scored. Followed 31% (470; 95% interval 28 to 33%).
- Baseline at buyer level 99% (hospitals tender works all the time), lift 1.01: no lift at buyer level.
- Code already in a works lot before the device order: 24 of 542.
- Median lead 339.5 days (middle half 182.5 to 564). 99% at least 30 days ahead.
- Knob: 365 days 17% (266 of 1,571) | 730 days 31% (470 of 1,536) | 1,095 days 33% (444 of 1,361).
- After the cut date (9 Aug 2023): 34.6% (159 of 460) against 28.9% before (311 of 1,076).
- 363 of the 470 works lots are direct awards (77%). Median value EUR 86,700.

Supplier kinds: (a) small local builders and (b) electrical, HVAC and shielding firms: the device order names the hospital and the machine a year before the room works. Three in four jobs are direct awards, so the firm must be known to the hospital's technical office or to the device vendor (in some regions the vendor does the room works inside the device contract). (c) nothing.
Who else can see it: the device vendors know first. The call-off is on the public register, but nobody lists "device ordered, room works not yet awarded".

The complete list: 1,856 device codes of the recovery-plan line for large hospital equipment (M6C2 1.1.2). 1,577 have a device supply lot (CPV 331) after the code was public. 1,465 of those are call-offs from a framework agreement.

| Step -> next step | 12 months | 24 months | 36 months | Median days (middle half) |
|---|---|---|---|---|
| Device order -> works lot, same code, any procedure | 16.9% (266 of 1,571) | 30.6% (470 of 1,536) | 32.6% (444 of 1,361) | 365 (189 to 596) |
| Device order -> works lot, not a direct award | | 7.0% (107 of 1,536) | | |
| Room works lot -> another supply lot, same code | 6 months: 10.2% (58 of 569) | 12 months: 14.7% (80 of 544) | | 139.5 (62 to 243) |

- 542 device codes have a works lot at all. In 24 of them a works lot came on or before the device order. In the others it came after.
- Median works value EUR 86,700. 34 works lots were run by another body.
- By device (works lot within 24 months of the order): X-ray 36.7% (204 of 556), CT 34.6% (103 of 298), linear accelerator 33.3% (20 of 60), MRI 25.5% (37 of 145), mammography 23.8% (45 of 189), gamma camera 23.2% (26 of 112), angiography 21.4% (31 of 145), PET 13.8% (4 of 29).
- By region: Molise 83%, Basilicata 71%, Piemonte 67%, Sardegna 61% ... Lombardia 6.1% (16 of 262). Some regions book the room works under the device code, others under the hospital's own maintenance contract. The rule is regional.
- After the room works, the supply lots under the same code are the device itself where it was not yet ordered (55 of 544) and accessories (30 of 544): coils, injectors, UPS, shielded doors, patient positioning, control-room furniture.
- Same hospital, any medical-equipment supply lot in the 12 months after the room works: 543 of 544. And 543 of 544 in the 12 months before. At hospital level it says nothing.

### What contradicts an earlier claim

1. w4-asset-age/med said room works for a new scanner "are tendered by the hospital under the device's project code months before delivery: 22 of 76 first non-direct lots". On the complete list the works lot comes **after the device order**, not before it (24 of 542 codes with a works lot had one on or before the order), a median of 340 days later. Only 7% of device codes get a works lot that is not a direct award. So it is not an early warning of the device purchase. It is a late, small, mostly direct job for a builder, known from the device order.
2. The earlier card on the registration of the code (it-cup-works-design, 14% within 540 days) undersold the chain. Taking the design lot, not the registration, as the signal gives 34% (not direct) and 57% (any procedure) within 730 days. Taking the ministry's funded list gives 70% and 85%.
3. "Furniture follows the building under the same code" is wrong for Italy: 3.3% within 24 months. Schools and nurseries get a new code for furniture, published on a separate ministry list.
4. Organisation-level lift is not a usable measure for municipal works in Italy (baseline 91 to 98%). Exact-code controls are.

### Hand check of the PROVEN cards (sample read 22:20 UTC, evidence pairs read and caveat written 22:45 UTC)

How. I rebuilt each card's hits from its signal file and the tender file with the card's own rule (code, window, kind of procedure, CPV 45). My counts match the cards: 2,631, 3,218 and 470 exactly; 9,820 against 9,796 for buildings (the card drops 27 buyers it cannot resolve). From these hits I drew 20 per card at random (fixed seed), not from my evidence cases. I read the signal text against the tender text. The sample is in data/handcheck_sample.json. Each card has its own sample of 20.

| Card (w4bs-it-...) | Hits read | Same building or purchase | What was wrong | Caveat file |
|---|---|---|---|---|
| school-ranking-works | 20 | 20 of 20 | nothing | no |
| school-ranking-works-anylot | 20 | 20 of 20 | nothing | no |
| design-lot-works-buildings | 20 | 20 of 20 | nothing | no |
| design-lot-works-buildings-anylot | 20 | 19 of 20 | one EUR 19,970 direct award on the day of the signal, for another building under a shared energy-grant code (gym against town hall) | no |
| design-lot-works-schools | 20 | 20 of 20 | nothing wrong in the join. In 3 of 20 the text does not show a school (a sports complex, a villa, former barracks): the keyword label is rough | no |
| design-lot-works-health | 20 (and 46 evidence hits) | 19 of 20; 63 of 66 with the evidence hits | one EUR 9,369 ground-survey lot filed as works. In 3 of 20 the building is not a health building (university lecture rooms, a museum palace, a cycle path to a hospital). With the evidence hits: 11 of 66 are not health buildings, so 14 of 66 (21%) are not works on a health building | **yes, shown as PARTIAL** |
| design-lot-works-infrastructure | 20 | 19 of 20 | one EUR 78,734 ground-survey lot filed as works | no |
| device-order-room-works | 20 | 19 of 20 | one EUR 600,000 general maintenance contract that quotes the device code among three. 17 of the 20 are direct awards | no |

In the random samples no card reaches 15% wrong purchases. None of the four wrong sample hits is in my evidence bundles or in pairs.csv.

Then I read every hit pair of my own evidence bundles (they were drawn at random too, with a fixed seed, before reading). Result by group:

| Evidence group | Hits drawn | Different purchase | Right project but wrong kind of building | Other removals |
|---|---|---|---|---|
| school lists -> works | 46 | 0 | 0 | 0 |
| furniture list -> furniture | 32 | 0 | 0 | 0 |
| design -> works, schools | 34 | 1 (umbrella code; the works lot is a footbridge in another town) | 1 (a community hospital labelled school) | 0 |
| design -> works, health | 48 | 2 (a court building; a power cabin against network works) | 8 (urban programme, park, trail, social housing, municipal hall, cycle path, pedestrian path, river embankment) | 2 (works lot dated October 2026, after the end of the tender file) |
| design -> works, other buildings | 10 | 0 | 0 | 0 |
| design -> works, infrastructure | 40 | 0 | 0 (4 are buildings or sites filed under a rough infrastructure label: an ice rink, an archaeological site, a former mill, a palace; kept) | 2 (the lot title names persons; the join is right) |
| device order -> room works | 34 | 1 (a EUR 8,527 design service for the rooms, filed as works) | 0 | 0 |

- **Health card: caveat written.** File /home/ubuntu/work/prompthack-viran/hackathon/wave4/caveats/w4bs-it-design-lot-works-health.json, shown as PARTIAL. Sample and evidence hits together: 66 read, 63 the same project, but 11 not health buildings (the label is a keyword match; "ospedale" also sits in street names and the names of other bodies). So 14 of 66 (21%) are not works on a health building. The 28% and the 269 days are a rough share for health and no more. The same codes are also in the buildings cards. All 10 mislabelled or wrong evidence cases carry my "hospital" keyword (10 of 27 read); the 14 community health houses and 5 care homes read were all right.
- **Other cards: no caveat.** Schools: 54 hits read (20 + 34), 1 different purchase and 3 not a school-type building: 4 of 54 (7%). Buildings, both cards: the sample (20 of 20 and 19 of 20) and 92 evidence hits with 3 different purchases and 6 that are not buildings (9 of 92, 10%). Infrastructure: 60 read, 1 wrong. Device: 54 read, 2 wrong. School lists: 40 sample hits and 46 evidence hits, none wrong.
- All removed cases are gone from my bundle folders and from pairs.csv; the list with reasons is data/drop_cases.json (14 cases removed fully, 3 removed from one signal's folder only). To keep 30 hits I drew 14 more health hits and 8 more infrastructure hits at random (fixed seed) before reading them; the counts above include them.
- A slip of mine found in this read: 3 of the 132 design-to-works hits I drew have a works lot dated October 2026. My case draw used the register up to its last day and did not cut at 30 September 2026, where the tender file fed to the bench ends. These three are not card hits. They are removed, and the bundle script now refuses any tender dated after 30 September 2026.

The same two faults counted over all hits (by words in the title, so a lower bound). Only survey-type lots in the window (ground investigations, load tests, ordnance clearance filed as works): buildings 57 of 9,820 (0.6%), any procedure 136 of 16,510 (0.8%), schools 31 of 7,122 (0.4%), health 14 of 879 (1.6%), infrastructure 65 of 8,903 (0.7%), school ranking 8 of 2,631 and 13 of 3,218, device 0 of 470. Only same-day lots: buildings 24, any procedure 120, schools 17, health 1, infrastructure 25, the others 0. The list rows of the ministry do not name the building, only the town, the kind of job and the grant; in all 40 ranking hits town, kind and size agree with the works lot.

Check (a), early rows in my tender file. The works-lot file has no stragglers. Rows by year: 2019 71,351; 2020 74,298; 2021 87,665; 2022 93,432; 2023 114,478; 2024 144,788; 2025 165,728; 2026 (to 30 September) 117,493. It starts on 1 January 2019, where the signals start. All PROVEN cards use this file only. The fit-out file (PARTIAL cards) also starts in 2019: 3,512 rows in 2019, 51,935 in 2023. The small device-code supply file has 5 early rows (1 from 2018, 4 from 2019, of 1,975); it feeds only the DEAD card.

Check (b), first sighting.
- **Design-lot cards: yes, by construction.** The signal is the first lot under the code. So "the code was not in a works lot before the signal" (1,794 of 24,937 on the card) is nearly automatic and proves little. The buyer-level lift on the cards is 1.02 to 1.05, which is no lift. What these five cards prove: the share of design-first codes that get a works lot under the same code (34%, 57%, 37%, 28%, 30% in 730 days) and the lead (median 139 to 269 days). What they do not prove: a lift over chance.
- Fair comparison, counted by me, using only days after the signal, on codes with three full years of follow-up. First works lot in year 1 / year 2 / year 3: buildings, not direct (23,848 codes) 28.1% (6,693) / 6.9% (1,636) / 3.0% (707; that is 4.6% of the 15,519 still waiting). Any procedure 48.4% / 8.9% / 3.4% (8.1% of those still waiting). Schools (16,113) 31.3% / 6.4% / 2.7%. Health (2,776) 18.9% / 9.0% / 4.0%. Infrastructure (23,944) 20.6% / 8.2% / 3.2%. So the design lot does carry timing: the works tender is about six times more likely in the first year after it than in the third.
- **School-ranking cards: not by my construction** (every funded row is a signal, none dropped). But the codes were opened for the application early in 2022, so "no works lot before the list" (6 of 3,239) is also nearly automatic. Buyer-level lift 1.06 and 1.02: none. The fair control is a real one here: rows of the same lists that were not funded. 2.1% (3 of 146, new schools) and 13.2% (96 of 729, preschools) got a works lot within 24 months, against 82.9% and 89.7% of the funded rows. By year after the list (2,890 rows): 56.5% / 13.8% / 0.3% (not a direct award).
- **Device card: not by construction** (no code dropped). 17 codes had a works lot in the 730 days before the order, 470 in the 730 days after. But most codes were under a year old at the order, so the "before" side is short. Buyer-level lift 1.01: none. The card proves the share (31%) and the lead (340 days), not a lift. By year after the order (1,361 codes): 15.9% / 14.3% / 2.4%.

### Evidence and files

- Evidence bundles (/bulk3/runs/prompthack-viran/evidence/<signal_id>/<case_id>/), final state 22:50 UTC, 617 bundles, all valid under the validator. Hits / misses / still open:
  - w4bs-it-school-ranking-works 46 / 21 / 0; w4bs-it-school-ranking-works-anylot 46 / 21 / 0
  - w4bs-it-nursery-furniture-ranking-fitout 32 / 12 / 0
  - w4bs-it-design-lot-works-buildings 81 / 28 / 10; w4bs-it-design-lot-works-buildings-anylot 81 / 28 / 10
  - w4bs-it-design-lot-works-schools 32 / 12 / 4; w4bs-it-design-lot-works-health 36 / 12 / 4; w4bs-it-design-lot-works-infrastructure 38 / 11 / 3
  - w4bs-it-device-order-room-works 33 / 12 / 4
  - No bundles for w4bs-it-works-lot-fitout-buildings (PARTIAL, 4.6%) and w4bs-it-room-works-device-supplies (DEAD).
- Each bundle holds the two documents as fetched. For a lot: ANAC's record from its public API, without the block that names officials. For a list row: the page cut from the ministry's PDF, with the hash of the full file. The quote is the project code as printed in each document.
- No person's name or e-mail: the bundles were scanned for titles and name patterns; two cases with names in the lot title were removed.
- pairs.csv: 230 verified pairs (both ends opened live on 28 Nov 2026, dates read from the records, the code printed in both). Leads 25 to 708 days.
- Caveat file: /home/ubuntu/work/prompthack-viran/hackathon/wave4/caveats/w4bs-it-design-lot-works-health.json.
- Signal files: /home/ubuntu/work/prompthack-viran/hackathon/lab/signals/w4/w4bs-it-*.json (11 files). Tender lists: /home/ubuntu/work/prompthack-viran/hackathon/lab/corpus_extra/w4bs-it-anac-works-lots.jsonl (869,233 works lots, complete 2019-01-01 to 2026-09-30), w4bs-it-anac-fitout-lots.jsonl (172,164), w4bs-it-anac-device-code-supply-lots.jsonl (1,975).
- Scripts and tables: /bulk2/runs/prompthack-viran/work/w4-build-steps/it/scripts and /data (tables_2019.txt, schools_tables.txt, dev3_tables.txt, extra1.txt, extra2.txt, extra3.txt, handcheck_sample.json, drop_cases.json).
- Extra ideas: /bulk2/runs/prompthack-viran/work/w4-build-steps/it/IDEAS.md.


## Chain 6. EU-wide on TED: design contest or architect call naming a building -> works call naming the same building

**Where it is public.** TED, the EU notice site, https://ted.europa.eu (notice page https://ted.europa.eu/en/notice/-/detail/NUMBER-YEAR; free search API https://api.ted.europa.eu/v3/notices/search, no key). Reuse is free with the source named. Everyone can read it; what a reader does not get is the link from the design step to the later works call of the same building. That link (same buyer + the building's name word) is the work done here.

**The signals, one sentence each.**
- Design contest: if a buyer publishes a design contest naming a building, expect a works call from the same buyer naming the same building (windows tested: 0 to 2 years, 1 to 4 years, months 18 to 36).
- Architect call: if a buyer publishes a call for architectural design services (main CPV 712) naming a building, expect a works call from the same buyer naming the same building.
- Architect award or design contest result: same, starting from the award notice.
- First works call: if a buyer publishes the first works call naming a building, expect a separate later call for building installation work (CPV 453), for building completion work (CPV 454), or for furniture and equipment, naming the same building.

**How a building is recognised.** A name word from the notice title: at least 5 letters, no digits, not part of the buyer's own name, used by at most 5 buyers in the country and 12 in all countries, and not in more than a fifth of the buyer's own titles. Up to four such words per notice. A later call counts when the same buyer uses one of them. "Two-word" below means at least two of them match. Contests and calls with no such word (a contest titled only "new primary school") cannot be joined and are left out: 5,891 of 13,278 design contests 2017 to Nov 2026 have a name word.

**The complete lists (own count, true works calls only: contract nature "works" or CPV 45; service calls counted apart).**

| Signal | Signals | Works call within 1 year | 2 years | 3 years | 4 years | 5 years | Days to the first works call | After vs before (same length of time) |
|---|---|---|---|---|---|---|---|---|
| Design contest, 2017 to Nov 2026 | 5,891 | 178 of 5,307 (3.4%) | 300 of 4,604 (6.5%) | 368 of 3,831 (9.6%) | 327 of 2,974 (11.0%) | 213 of 2,107 (10.1%) | median 774, middle half 429 to 1,127 (n=213) | 3 years: 310 after, 128 before (of 2,686) |
| same, two name words match | 5,891 | 21 | 35 of 4,604 (0.8%) | 44 of 3,831 (1.1%) | 41 of 2,974 (1.4%) | 19 of 2,107 (0.9%) | median 944 (n=19) | 3 years: 42 after, 7 before |
| Architect design call, 2021 to Nov 2026 | 19,757 | 1,455 of 16,154 (9.0%) | 1,991 of 12,649 (15.7%) | 1,822 of 9,109 (20.0%) | 1,367 of 5,828 (23.5%) | not yet closed | median 602, middle half 276 to 1,014 (n=703) | 2 years: 1,991 after, 1,260 before |
| Architect award or contest result, 2021 to Nov 2026 | 21,721 | 1,666 of 17,451 (9.5%) | 2,198 of 13,364 (16.4%) | 1,992 of 9,538 (20.9%) | 1,432 of 6,044 (23.7%) | not yet closed | median 562.5, middle half 272 to 898 (n=692) | 2 years: 2,198 after, 1,473 before |

Each share is counted only over signals old enough for that window to be closed on 27 Nov 2026. "Days" are for signals whose 5-year window is closed. Reading: the design step names the building two to three years before the works call. The award notice is no sharper than the call for the architect (median 562 against 602 days).

**Days by trade (when each supplier's lot is published).**

| Step | Lot naming the building | Within 2 years | 3 years | 4 years | Median days | Middle half | After vs before, 3 years |
|---|---|---|---|---|---|---|---|
| Design contest -> | planning and site-supervision services | 548 of 4,604 (11.9%) | 12.4% | 12.4% | 383 | 119 to 769 | 428 vs 266 |
| Design contest -> | general contractor or whole building | 176 of 4,604 (3.8%) | 4.9% | 5.8% | 748.5 | 376 to 1,141 | 152 vs 72 |
| Design contest -> | site, shell, envelope | 59 (1.3%) | 2.3% | 3.0% | 973.5 | 654 to 1,285 | 77 vs 34 |
| Design contest -> | building systems (heating, ventilation, plumbing, electrical, lifts) | 65 (1.4%) | 2.6% | 3.2% | 901 | 678 to 1,221 | 87 vs 37 |
| Design contest -> | interior finishing | 74 (1.6%) | 3.1% | 3.5% | 803.5 | 611 to 1,089 | 103 vs 28 |
| Design contest -> | fit-out supplies (furniture, kitchen, IT and AV, medical, lab) | 94 (2.0%) | 2.9% | 3.6% | 590 | 160 to 1,000 | 63 vs 42 (2 years: 70 vs 68) |
| Architect call -> | general contractor or whole building | 1,315 of 12,649 (10.4%) | 13.1% | 15.6% | 600.5 | 294 to 1,099 | 1,190 vs 743 |
| Architect call -> | site, shell, envelope | 641 (5.1%) | 6.8% | 8.2% | 719 | 314 to 1,103 | 620 vs 289 |
| Architect call -> | building systems | 489 (3.9%) | 5.9% | 7.4% | 703 | 397 to 1,047 | 538 vs 260 |
| Architect call -> | interior finishing | 381 (3.0%) | 4.8% | 5.8% | 790.5 | 433 to 1,211 | 437 vs 196 |
| Architect call -> | fit-out supplies, any | 350 (2.8%) | 3.7% | 4.6% | 696 | 305 to 1,183 | 335 vs 272 |
| Architect call -> | furniture | 98 (0.8%) | 1.2% | 1.6% | 1,171 | 577 to 1,418 | 109 vs 73 |

Trade lots are a lower bound: many buyers publish one notice for all lots, and the trade is then only visible inside the lot list. Fit-out supply calls naming the building are as frequent before the design step as after it: the design step does not time fit-out.

**Where it holds (design contest -> works call).**

| Country | Contests | Works call within 3 years | within 5 years | 3 years after vs before | Median days |
|---|---|---|---|---|---|
| France | 1,750 | 194 of 1,069 (18%) | 99 of 433 (23%) | 172 vs 66 | 720 (518 to 983) |
| Germany | 1,275 | 28 of 896 (3%) | 24 of 576 (4%) | 25 vs 9 | 1,214 (966 to 1,437) |
| Austria | 328 | 22 of 229 (10%) | 10 of 152 (7%) | 20 vs 6 | 653 |
| Italy | 258 | 2 of 224 (1%) | 5 of 113 (4%) | 2 vs 1 | 1,134 |
| Czechia | 252 | 16 of 166 (10%) | 13 of 109 (12%) | 12 vs 6 | 792 |
| Spain | 211 | 7 of 88 (8%) | 1 of 25 | 7 vs 1 | too few |
| Poland | 203 | 3 of 139 (2%) | 2 of 98 (2%) | 3 vs 4 | too few |
| Greece | 188 | 14 of 134 (10%) | 11 of 67 (16%) | 7 vs 4 | 654 |
| Portugal | 153 | 13 of 103 (13%) | 5 of 53 (9%) | 13 vs 0 | 897 |
| Estonia | 86 | 5 of 58 (9%) | 6 of 36 (17%) | 4 vs 1 | 1,007 |
| Finland | 79 | 15 of 49 (31%) | 9 of 27 (33%) | 7 vs 8 (no lift) | 197 |
| Ireland | 64 | 7 of 38 (18%) | too few | 7 vs 3 | too few |
| Hungary | 53 | 6 of 40 (15%) | 5 of 30 (17%) | 4 vs 3 | 420 |

France carries the rule: more than half of all linked contests. Germany's works lots are mostly below the EU threshold and are published nationally (see chain 1), so TED alone shows 3% to 4%.

By kind of building (all countries, contests 2017 on): school 67 of 378 (18%) within 3 years and 29 of 108 (27%) within 5 years, 67 after vs 22 before; hospital 12 of 61 (20%) and 6 of 25 (24%), 12 vs 5; care home 8 of 37 (22%), 8 vs 0; sports hall or pool 19 of 121 (16%), 19 vs 8; housing 16 of 85 (19%), 16 vs 8; kindergarten 10 of 55 (18%), 10 vs 3; library or culture 14 of 145 (10%), 14 vs 4.

**Where it holds (architect call -> works call, 2 years after vs 2 years before).** Holds: France 368 vs 148 (14% within 2 years, 21% within 3, median 602 days); Germany 580 vs 323 (14%, 18%, 595 days); Netherlands 37 vs 15 (29%, 36%); Hungary 33 vs 15 (24%); Austria 57 vs 35 (27%, 35%, 508 days); Ireland 35 vs 18 (18%, 22%); Spain 89 vs 49 (15%, 19%); Finland 130 vs 79 (56%, 65%, 341 days); Estonia 33 vs 21 (35%, 40%); Luxembourg 21 vs 11 (36%, 42%, 224 days). No lift: Poland 98 vs 107; Lithuania 50 vs 52; Latvia 116 vs 108; Czechia 59 vs 49; Italy 67 vs 50; Portugal 9 vs 21; Switzerland 19 vs 15; Sweden 30 vs 25; Belgium 20 vs 15.

**Second step: after the first works call (own count, TED only).** 3,381 buildings named in a design contest, architect call or award whose first works call on TED was published 2021 to Nov 2026 (no works call named them before). The first works call is a general-contractor or whole-building call for 1,777, a shell lot for 721, a finishing lot for 525, a building-systems lot for 443. Clock starts on the day of that first works call. "Later" counts only calls published on a later day in another notice: that is the usable warning.

| After the first works call | same day or later, 12 months | later, 6 months | later, 12 months | later, 24 months | Days (later calls inside 24 months) |
|---|---|---|---|---|---|
| building-systems lot | 599 of 2,519 (23.8%) | 193 of 2,908 (6.6%) | 263 of 2,519 (10.4%) | 243 of 1,692 (14.4%) | median 191, middle half 83 to 364 |
| interior-finishing lot | 583 of 2,519 (23.1%) | 139 of 2,908 (4.8%) | 194 of 2,519 (7.7%) | 194 of 1,692 (11.5%) | median 251, middle half 126 to 438 |
| fit-out supply call (any) | | 53 of 2,908 (1.8%) | 87 of 2,519 (3.5%) | 103 of 1,692 (6.1%) | median 327, middle half 147 to 560 |
| furniture call | | 18 of 2,908 (0.6%) | 28 of 2,519 (1.1%) | 47 of 1,692 (2.8%) | median 496, middle half 283 to 565 |

By country, later building-systems lot within 12 months: Germany 165 of 622 (26.5%; 24 months 149 of 421, 35.4%; median 214 days), Austria 19 of 64 (29.7%; median 56 days), France 58 of 747 (7.8%; same day or later 237 of 747, 31.7%: French buyers publish all trade lots in one notice), Spain 3 of 129, Italy 0 of 89, Poland 5 of 118 (single general contracts). Later interior-finishing lot within 12 months: Germany 120 of 622 (19.3%; median 308 days), Austria 19 of 64 (29.7%; median 128 days), France 47 of 747 (6.3%).
By kind of building, later building-systems lot within 12 months: school 82 of 350 (23.4%), university or research 19 of 99 (19.2%), kindergarten 10 of 56 (17.9%), sports hall or pool 7 of 65 (10.8%). Fit-out supply call within 24 months: university or research 12 of 71 (16.9%), hospital 6 of 44 (13.6%), school 21 of 220 (9.5%); Estonia 9 of 30 (30.0%, median 542 days) and Czechia 5 of 30 (16.7%) are the countries where furniture is tendered apart from the works.

**What a supplier does with it.**
- Works contractor (general, shell): use French design contests and German, Dutch, Austrian, Finnish and Spanish architect calls as a list of named buildings. Start talking to the buyer and the chosen architect in year one; expect the works call around day 600 to 780 (middle half 276 to 1,127 days). Only 1 building in 6 (architect call, 2 years) to 1 in 4 (4 years) shows a works call on TED under the same name, so treat it as a watch list, not a forecast date.
- Technical building systems: the systems lot comes around day 700 after an architect call and day 900 after a design contest. The sharper trigger is the first works lot: in Germany and Austria a separate systems lot follows within 12 months for 26% to 30% of buildings, median 2 to 7 months later. In France the systems lots are in the first works notice itself, so watch the design contest and be ready about two years later.
- Fit-out (furniture, kitchens, AV and IT, lab and medical equipment): the design step gives no usable date. After the first works call a fit-out supply call naming the building follows for 3.5% within 12 months and 6.1% within 24 months on TED (median 327 days; furniture median 496 days). Best where furniture is bought apart from the works: universities, hospitals, schools; Estonia and Czechia.

**Who else can already see it.** Every notice is on TED and in every tender alert service. The architects and engineers who win the design step know the real schedule; a supplier who asks them is ahead of any notice. The link between the design notice and the later lots is not shown by TED.

**Limits.** One name word can match another project of the same buyer on the same street or campus; checked by hand on the first 125 one-word hits with a works call one to four years later, 20 were such false matches (16%). Works calls below the EU threshold are not on TED (Germany: about half, see chain 1). TED grew from 42 thousand works calls in 2021 to 79 thousand in 2025, which lifts every "after" count a little against "before". Service notices (site supervision, specialist planning) were wrongly counted as works in the first pass of this lane and are now counted apart; no number here comes from that first pass.

**Bench cards (verdict = the card's verdict).** The bench reads notice titles, lot titles and the first 700 characters of the description, so its counts are a little above the title-only counts in the tables above.

| Signal file | Verdict | Signals | Scoreable | Came true | Same buyers, random days | Lift | Lead |
|---|---|---|---|---|---|---|---|
| w4bs-eu-architect-award-works | **DEAD** | 21720 | 13363 | 11%: 1518 of 13363 | 13% | 0.86 (0.79 to 0.95) | median 407.0 days |
| w4bs-eu-architect-call-works-deu | **DEAD** | 6595 | 4240 | 11%: 451 of 4240 | 12% | 0.90 (0.79 to 1.02) | median 427.0 days |
| w4bs-eu-architect-call-works-first-sight | **DEAD** | 16898 | 10973 | 7.8%: 854 of 10973 | 7.3% | 1.09 (0.96 to 1.23) | median 497.0 days |
| w4bs-eu-architect-call-works-fra | **DEAD** | 3860 | 2611 | 8.4%: 219 of 2611 | 9.2% | 0.93 (0.77 to 1.12) | median 511.0 days |
| w4bs-eu-architect-call-works-late | **DEAD** | 19757 | 9109 | 15%: 1346 of 9109 | 13% | 0.91 (0.65 to 1.26) | median 730.0 days |
| w4bs-eu-architect-call-works | **DEAD** | 19757 | 12649 | 11%: 1391 of 12649 | 12% | 0.87 (0.79 to 0.95) | median 434.0 days |
| w4bs-eu-design-contest-works-deu | **DEAD** | 871 | 649 | 2.9%: 19 of 649 | 11% | 0.26 (0.15 to 0.44) | median 438.0 days |
| w4bs-eu-design-contest-works-first-sight | **DEAD** | 4060 | 2922 | 3.8%: 112 of 2922 | 7.1% | 0.54 (0.42 to 0.69) | median 560.5 days |
| w4bs-eu-design-contest-works-fra-kind-m18-36 | **PROVEN** | 1063 | 579 | 15%: 84 of 579 | 7.7% | 1.80 (1.24 to 2.62) | median 836.0 days |
| w4bs-eu-design-contest-works-fra-m12-36 | **PARTIAL** | 1544 | 863 | 14%: 119 of 863 | 6.3% | 1.80 (1.15 to 2.83) | median 860.0 days |
| w4bs-eu-design-contest-works-fra-m18-36 | **PROVEN** | 1544 | 863 | 13%: 115 of 863 | 7.8% | 1.69 (1.24 to 2.31) | median 861.0 days |
| w4bs-eu-design-contest-works-fra | **DEAD** | 1544 | 1149 | 5.8%: 67 of 1149 | 8.6% | 0.64 (0.46 to 0.90) | median 591.0 days |
| w4bs-eu-design-contest-works-late-fra | **PARTIAL** | 1544 | 553 | 17%: 93 of 553 | n/a | n/a | median 941.0 days |
| w4bs-eu-design-contest-works-late | **PARTIAL** | 4435 | 1518 | 15%: 222 of 1518 | n/a | n/a | median 971.0 days |
| w4bs-eu-design-contest-works-m18-36 | **PARTIAL** | 4435 | 2375 | 11%: 257 of 2375 | 8.6% | 1.23 (1.02 to 1.49) | median 859.0 days |
| w4bs-eu-design-contest-works | **DEAD** | 4435 | 3148 | 5.5%: 172 of 3148 | 9.5% | 0.56 (0.46 to 0.68) | median 501.5 days |
| w4bs-eu-design-contest-works-other | **DEAD** | 2020 | 1350 | 6.4%: 86 of 1350 | 9.8% | 0.69 (0.52 to 0.91) | median 419.5 days |
| w4bs-eu-first-works-finishing-apart | **PARTIAL** (card says PROVEN; see hand check) | 2536 | 1906 | 12%: 225 of 1906 | 2.9% | 4.01 (3.01 to 5.33) | median 141.0 days |
| w4bs-eu-first-works-finishing | **PARTIAL** | 3381 | 2519 | 16%: 391 of 2519 | 2.9% | 5.35 (4.20 to 6.83) | median 126.0 days |
| w4bs-eu-first-works-fitout | **PARTIAL** (card says PROVEN; see hand check) | 3381 | 1692 | 13%: 214 of 1692 | 6.0% | 2.19 (1.71 to 2.81) | median 281.0 days |
| w4bs-eu-first-works-systems-apart-deu | **PARTIAL** (card says PROVEN; see hand check) | 741 | 539 | 33%: 178 of 539 | 6.3% | 5.19 (3.68 to 7.33) | median 161.0 days |
| w4bs-eu-first-works-systems-apart-fra | **PARTIAL** | 471 | 377 | 12%: 44 of 377 | 1.0% | 10.32 (3.88 to 27.44) | median 95.0 days |
| w4bs-eu-first-works-systems-apart | **PARTIAL** (card says PROVEN; see hand check) | 2464 | 1839 | 16%: 286 of 1839 | 3.0% | 5.17 (3.91 to 6.84) | median 156.5 days |
| w4bs-eu-first-works-systems | **PARTIAL** | 3381 | 2519 | 19%: 467 of 2519 | 2.9% | 6.39 (5.03 to 8.13) | median 127.0 days |

Reading of the cards, after the hand check (samples and counts in eu/handread.md).

- PROVEN and standing: France, design contest -> works call in months 18 to 36: 115 of 863 (13%) against 7.8% for the same buyers on random days, lift 1.69 (interval 1.24 to 2.31), median lead 861 days; 18 of 20 hits read are the same building (wrong: a hospital-site word matched to routine maintenance works; a building-type word matched to another address). The window was set after seeing the leads; the rule holds on the later half of the contests (16% after January 2023 against 12% before). Kept to contests that state the kind of building: 84 of 579 (15%), lift 1.80 (its cases are the France bundles; no bundles of its own).
- Card says PROVEN, shown as PARTIAL: first works call -> supply call for furniture or equipment within 24 months: 214 of 1,692 (13%) against 6.0%. Read by hand, 6 of 20 hits are fit-out for the building of the works call; the other 14 are other supplies of the same buyer sharing a hospital, faculty or place word (microscopes, an MRI system, analyzer consumables, an HR system). The real rate is about 4%, and the call is as likely in year 2 as in year 1 (130 against 131). By country (title-only count, buildings whose first works call is at least 24 months old; fit-out supply call on a later day within 24 months): Estonia 9 of 30 (30.0%), Croatia 6 of 28 (21.4%), Czechia 5 of 30 (16.7%), Romania 5 of 36 (13.9%), Hungary 4 of 34, Latvia 5 of 45, Austria 5 of 49 (10.2%), Poland 6 of 76 (7.9%), Germany 30 of 421 (7.1%), Spain 5 of 89, France 8 of 491 (1.6%), Italy 0 of 69. All: 103 of 1,692 (6.1%). File: eu/stats_fit_by_country.txt. These country counts carry the same join error.
- Card says PROVEN, shown as PARTIAL: first works call without a systems lot -> separate building-systems call within 12 months: 286 of 1,839 (16%), card lift 5.17; Germany 178 of 539 (33%); and without a finishing lot -> separate finishing call: 225 of 1,906 (12%), card lift 4.01. The join is sound (16, 17 and 19 of 20 hits read are the same building), but the signal is the first works call naming the building, so random days before it cannot hold a matching call and the lift is too high. Fair count on buildings old enough for two years: systems call in year 1 for 194 of 1,253 (15%), in year 2 for 153 (12%); Germany 123 and 115 of 371 (33% and 31%); finishing call 147 and 150 of 1,299 (11% and 12%). So the first works call tells that systems and finishing calls will come over the next two years (within 24 months: systems 261 of 1,253, 21%; Germany 167 of 371, 45%; finishing 218 of 1,299, 17%), not that they come in the next twelve months.
- PARTIAL on the card: the same two rules on all buildings (467 of 2,519, 19%; 391 of 2,519, 16%): for a fifth of the linked buildings the only such lot sits in the same procedure as the first works call.
- PARTIAL: design contest -> works call in months 12 to 48, all countries (222 of 1,518, 15%, median lead 971 days): the window is too long for a random-day comparison. All countries in months 18 to 36: 257 of 2,375 (11%) against 8.6%, lift 1.23.
- DEAD: every EU-wide design contest, architect call and architect award rule with a window that starts on day 0.


**The knob at three settings.**

| Signal file | Setting | Window (days) | Predictions | Came true | Share of real tenders caught | Lift over random days |
|---|---|---|---|---|---|---|
| w4bs-eu-design-contest-works-fra-m18-36 | cautious | [730, 1095] | 863 | 11% (97) | 1.3% (182 of 14054) | 2.02 |
| w4bs-eu-design-contest-works-fra-m18-36 | balanced | 1095 | 863 | 13% (115) | 1.8% (250 of 14054) | 1.69 |
| w4bs-eu-design-contest-works-fra-m18-36 | wide | [365, 1095] | 863 | 14% (119) | 2.0% (285 of 14054) | 1.74 |
| w4bs-eu-design-contest-works-fra-kind-m18-36 | cautious | [730, 1095] | 579 | 12% (68) | 1.2% (130 of 10869) | 1.82 |
| w4bs-eu-design-contest-works-fra-kind-m18-36 | balanced | 1095 | 579 | 15% (84) | 1.7% (186 of 10869) | 1.80 |
| w4bs-eu-design-contest-works-fra-kind-m18-36 | wide | [365, 1095] | 579 | 15% (87) | 2.0% (216 of 10869) | 1.51 |
| w4bs-eu-first-works-fitout | cautious | 365 | 2519 | 7.3% (185) | 1.2% (595 of 48808) | 1.92 |
| w4bs-eu-first-works-fitout | balanced | 730 | 1692 | 13% (214) | 2.0% (964 of 48808) | 2.19 |
| w4bs-eu-first-works-fitout | wide | 1095 | 1048 | 14% (147) | 2.5% (1194 of 48808) | n/a |
| w4bs-eu-first-works-systems-apart | cautious | 180 | 2133 | 9.7% (206) | 2.2% (524 of 23620) | 3.78 |
| w4bs-eu-first-works-systems-apart | balanced | 365 | 1839 | 16% (286) | 4.4% (1041 of 23620) | 5.17 |
| w4bs-eu-first-works-systems-apart | wide | 730 | 1253 | 21% (261) | 6.8% (1604 of 23620) | 8.46 |
| w4bs-eu-first-works-systems-apart-deu | cautious | 180 | 636 | 20% (126) | 2.9% (369 of 12510) | 3.22 |
| w4bs-eu-first-works-systems-apart-deu | balanced | 365 | 539 | 33% (178) | 6.5% (811 of 12510) | 5.19 |
| w4bs-eu-first-works-systems-apart-deu | wide | 730 | 371 | 45% (167) | 10.0% (1250 of 12510) | 9.26 |
| w4bs-eu-first-works-finishing-apart | cautious | 180 | 2192 | 7.8% (171) | 1.8% (343 of 19593) | 3.00 |
| w4bs-eu-first-works-finishing-apart | balanced | 365 | 1906 | 12% (225) | 3.4% (657 of 19593) | 4.01 |
| w4bs-eu-first-works-finishing-apart | wide | 730 | 1299 | 17% (218) | 6.6% (1285 of 19593) | 5.49 |
| w4bs-eu-first-works-systems | cautious | 180 | 2908 | 12% (357) | 2.7% (783 of 29081) | 5.00 |
| w4bs-eu-first-works-systems | balanced | 365 | 2519 | 19% (467) | 4.9% (1431 of 29081) | 6.39 |
| w4bs-eu-first-works-systems | wide | 730 | 1692 | 25% (418) | 7.4% (2152 of 29081) | 9.45 |
| w4bs-eu-first-works-finishing | cautious | 180 | 2908 | 11% (311) | 2.3% (555 of 23991) | 4.37 |
| w4bs-eu-first-works-finishing | balanced | 365 | 2519 | 16% (391) | 4.2% (997 of 23991) | 5.35 |
| w4bs-eu-first-works-finishing | wide | 730 | 1692 | 21% (355) | 7.0% (1683 of 23991) | 7.50 |
| w4bs-eu-design-contest-works | cautious | 365 | 3851 | 2.7% (103) | 0.4% (325 of 89479) | 0.42 |
| w4bs-eu-design-contest-works | balanced | 730 | 3148 | 5.5% (172) | 0.9% (806 of 89479) | 0.56 |
| w4bs-eu-design-contest-works | wide | 1095 | 2375 | 11% (273) | 1.9% (1696 of 89479) | n/a |
| w4bs-eu-architect-call-works | cautious | 365 | 16154 | 6.1% (990) | 2.0% (3807 of 193337) | 0.71 |
| w4bs-eu-architect-call-works | balanced | 730 | 12649 | 11% (1391) | 3.8% (7309 of 193337) | 0.87 |
| w4bs-eu-architect-call-works | wide | 1095 | 9109 | 15% (1362) | 5.5% (10614 of 193337) | n/a |
| w4bs-eu-architect-award-works | cautious | 365 | 17449 | 6.4% (1124) | 2.2% (4262 of 192995) | 0.74 |
| w4bs-eu-architect-award-works | balanced | 730 | 13363 | 11% (1518) | 4.2% (8073 of 192995) | 0.86 |
| w4bs-eu-architect-award-works | wide | 1095 | 9537 | 15% (1465) | 6.0% (11603 of 192995) | n/a |

**Worked cases (both notices opened; dates read from the notice PDFs).**
- cacp (FRA, W4BSEUF015). Saw: design contest "21sf12 - marché de maitrise d'oeuvre pour la construction du groupe scolaire des Marjoberts à Cergy", published 2021-10-15, https://ted.europa.eu/en/notice/-/detail/525257-2021 . Predicted: A works call from cacp naming 'Marjoberts' between 2023-04-13 and 2024-10-14. Happened: "France-Cergy-Pontoise: Construction work for school buildings", published 2023-12-04, https://ted.europa.eu/en/notice/-/detail/732839-2023 , 780 days later.
- conseil départemental de l'orne (FRA, W4BSEUF044). Saw: design contest "mission de maîtrise d'oeuvre pour la reconstruction du collège Arlette Hée Fergant à Vimoutiers (61)", published 2022-03-02, https://ted.europa.eu/en/notice/-/detail/112340-2022 . Predicted: A works call from conseil départemental de l'orne naming 'Fergant' between 2023-08-29 and 2025-03-01. Happened: "France – Construction work – Reconstruction du collège Arlette Hée-Fergant à Vimoutiers (61)", published 2024-09-17, https://ted.europa.eu/en/notice/-/detail/557138-2024 , 930 days later.
- Commune de Nantes (FRA, W4BSEUF001). Saw: design contest "Concours restreint de maîtrise d'œuvre sur esquisse pour l'extension et la restructuration de la piscine des Dervallières", published 2021-02-03, https://ted.europa.eu/en/notice/-/detail/56447-2021 . Predicted: A works call from Commune de Nantes naming 'Dervallières' between 2022-08-02 and 2024-02-03. Happened: "France-Nantes: Construction work for swimming pool", published 2023-05-31, https://ted.europa.eu/en/notice/-/detail/325132-2023 , 847 days later.
- SBH | Schulbau Hamburg (DEU, W4BSEUX016). Saw: first works call "Germany-Hamburg: Roof insulation work", published 2022-02-04, https://ted.europa.eu/en/notice/-/detail/59582-2022 . Predicted: A supply call for furniture or equipment from SBH | Schulbau Hamburg naming 'Oldenfelde' between 2022-02-05 and 2024-02-04. Happened: "Germany-Hamburg: Kitchen furniture and equipment", published 2022-09-06, https://ted.europa.eu/en/notice/-/detail/483915-2022 , 214 days later.
- SBH | Schulbau Hamburg (DEU, W4BSEUX024). Saw: first works call "Germany – Excavating and earthmoving work – Erdbau, Grellkamp 38-40", published 2024-01-16, https://ted.europa.eu/en/notice/-/detail/29665-2024 . Predicted: A supply call for furniture or equipment from SBH | Schulbau Hamburg naming 'Grellkamp' between 2024-01-17 and 2026-01-15. Happened: "Germany – Laboratory furniture – Fachraumausstattung, Grellkamp 38-40", published 2024-09-27, https://ted.europa.eu/en/notice/-/detail/583334-2024 , 255 days later.
- Tallinna Linnavaraamet (EST, W4BSEUX003). Saw: first works call "Estonia – Building construction work – Tallinna Reaalkooli ja juurdeehituse ehitustööd", published 2024-03-22, https://ted.europa.eu/en/notice/-/detail/172762-2024 . Predicted: A supply call for furniture or equipment from Tallinna Linnavaraamet naming 'Reaalkooli' between 2024-03-23 and 2026-03-22. Happened: "Estonia – Furniture – Tallinna Reaalkooli (Estonia pst 6) sisustuse hankimine ja paigaldus", published 2026-03-19, https://ted.europa.eu/en/notice/-/detail/189706-2026 , 727 days later.
- Stadt Nürnberg – Hochbauamt (DEU, W4BSEUS008). Saw: first works call "Germany – Siteworks – Zeppelinstraße 10, Lernort Zeppelinfeld, Bautafel", published 2023-12-26, https://ted.europa.eu/en/notice/-/detail/788578-2023 . Predicted: A separate call for building installation work (heating, ventilation, plumbing, electrical; CPV 453) from Stadt Nürnberg – Hochbauamt naming 'Zeppelinfeld' between 2023-12-27 and 2024-12-25. Happened: "Germany – Ventilation installation work – Zeppelinstr. 5, Lernort Zeppelinfeld,", published 2024-12-23, https://ted.europa.eu/en/notice/-/detail/786721-2024 , 363 days later.
- Universitätsklinikum Münster (DEU, W4BSEUS005). Saw: first works call "Germany-Münster: Structural shell work", published 2023-05-03, https://ted.europa.eu/en/notice/-/detail/265967-2023 . Predicted: A separate call for building installation work (heating, ventilation, plumbing, electrical; CPV 453) from Universitätsklinikum Münster naming 'Studienhospital' between 2023-05-04 and 2024-05-02. Happened: "Germany – Central-heating installation work – Universitätsklinikum Münster - Gebäude 2320", published 2024-01-23, https://ted.europa.eu/en/notice/-/detail/45635-2024 , 265 days later.
- ÖBB-Infrastruktur AG (AUT, W4BSEUS034). Saw: first works call "Austria-Vienna: Engineering works and construction works", published 2022-12-05, https://ted.europa.eu/en/notice/-/detail/674468-2022 . Predicted: A separate call for building installation work (heating, ventilation, plumbing, electrical; CPV 453) from ÖBB-Infrastruktur AG naming 'Warenversorgung' between 2022-12-06 and 2023-12-05. Happened: "Austria-Vienna: Heating, ventilation and air-conditioning installation work", published 2023-08-07, https://ted.europa.eu/en/notice/-/detail/478281-2023 , 245 days later.
- Universitätsklinikum Münster (DEU, W4BSEUI004). Saw: first works call "Germany-Münster: Structural shell work", published 2023-05-03, https://ted.europa.eu/en/notice/-/detail/265967-2023 . Predicted: A separate call for building completion work (floors, joinery, painting, plastering; CPV 454) from Universitätsklinikum Münster naming 'Studienhospital' between 2023-05-04 and 2024-05-02. Happened: "Germany – Facade work – Universitätsklinikum Münster - Gebäude 2320 Studienhospital -", published 2023-10-27, https://ted.europa.eu/en/notice/-/detail/657567-2023 , 177 days later.
- Administration des bâtiments publics (LUX, W4BSEUI026). Saw: first works call "Luxembourg – Site preparation and clearance work – Travaux d’installation de chantier à", published 2026-06-11, https://ted.europa.eu/en/notice/-/detail/400919-2026 . Predicted: A separate call for building completion work (floors, joinery, painting, plastering; CPV 454) from Administration des bâtiments publics naming 'Stability' between 2026-06-12 and 2027-06-11. Happened: "Luxembourg – Building completion work – Travaux de parachèvement avant technique (lot 06) à", published 2026-08-31, https://ted.europa.eu/en/notice/-/detail/596699-2026 , 81 days later.
- Kreis Minden-Lübbecke (DEU, W4BSEUI033). Saw: first works call "Germany-Minden: Demolition work", published 2022-11-25, https://ted.europa.eu/en/notice/-/detail/652833-2022 . Predicted: A separate call for building completion work (floors, joinery, painting, plastering; CPV 454) from Kreis Minden-Lübbecke naming 'Rodenbeck' between 2022-11-26 and 2023-11-25. Happened: "Germany-Minden: Construction work for school buildings", published 2023-10-16, https://ted.europa.eu/en/notice/-/detail/623880-2023 , 325 days later.

**Files.** Scripts and numbers: /bulk2/runs/prompthack-viran/work/w4-build-steps/eu/ (chain2.py the join, stats2.py and stats_chain2.txt the tables, step2.py and stats_step2.txt the second step, step2b.py the buildings whose first works procedure has no systems or finishing lot, stats_fit_by_country.txt, mk_bench2.py, mk_bench4.py the bench files, bundles2.py, bundles3.py and bundles4.py the evidence). Bench files: hackathon/lab/signals/w4/w4bs-eu-*.json; cards: hackathon/lab/cards/w4/w4bs-eu-*.md.


## Files

- Pairs (strict test only): hackathon/signals/proof/w4-build-steps-pairs.csv
- Work files: /bulk2/runs/prompthack-viran/work/w4-build-steps/ (eu, de, fr, iewb, it), ideas in IDEAS.md there
- Bench files hackathon/lab/signals/w4/w4bs-*.json, cards hackathon/lab/cards/w4/w4bs-*.md
- Evidence bundles /bulk3/runs/prompthack-viran/evidence/w4bs-*/
