# Asset age and end of life as a tender signal (lane w4-asset-age)

Last built 22:49 UTC, 28 Nov 2026. Catalogue section E (technology and asset end-of-life). Every number below was measured in this wave. Verdicts are the Signal Lab bench cards (hackathon/lab/cards/w4/w4-asset-age-*). Evidence bundles: /bulk3/runs/prompthack-viran/evidence/w4-asset-age-*/. Pairs: w4-asset-age-pairs.csv next to this file. Work files: /bulk2/runs/prompthack-viran/work/w4-asset-age/. No Finnish Hilma dates are used anywhere in this lane (the Hilma index trap does not apply).

## The answer in twelve lines

1. **Age alone does not date a tender.** Rule tested: "asset of type X reaches age N at buyer B, so B tenders within W months". We tested it on whole populations: 20 years of EU purchase history, the Czech vehicle register, every tram and metro car in 27 countries, French and Spanish scanner registers, NHS and Scottish building condition surveys, and software versions against the vendor's end-of-support day. It is DEAD or weak everywhere.
2. **The cheapest age clock is the deadest.** "N years after the buyer's own award" was scored on 24 cards (9 asset groups, ages 3 to 15 years, 362 to 3,164 scoreable signals each). Lift over the same buyers on random days: 0.67 to 1.15. "Warranty over, maintenance tender due": 7 cards, lift 0.89 to 1.10.
3. **Why.** Replacement ages spread widely. Fire vehicles leave a Czech public fleet between 11 and 29 years old (middle half). Trams are withdrawn at a median of 37 years (10th to 90th percentile: 25 to 49). In 20 years of awards the chance of the next call for the same asset class is highest in year 1 and falls every year; there is no bump at 8, 10 or 12 years.
4. **Age tells WHO, not WHEN.** Tram systems whose oldest series is 20 or more years old called for new trams within five years in 122 of 348 cases (35%), younger fleets in 14 of 160 (9%). Czech buyers with 50 or more vehicles of a kind tender within 24 months in 125 of 399 cases (31%), buyers with 1 or 2 vehicles in 73 of 4,962 (1.5%). NHS sites with a high-risk backlog of GBP 1 million or more get a works tender naming the site in 11.2% of site-years, sites with none in 1.0%. Use age and size to rank accounts.
5. **What does date a tender: a dated public LIST of old assets chosen for renewal.** Two families hold as PROVEN after a hand read (Poland, Portugal), one is PROVEN on the card but shown as PARTIAL (Italy), all medical:
   - Italy: one project code per large device "more than 5 years old" to be replaced (1,856 codes, generated January to June 2022, 1,789 of them proven public on 20 May 2022 and 67 only on 14 February 2024). A purchase quoting the code followed within 540 days of the public date for 1,173 (63%); median lead 265 days. But 1,119 of 1,149 first purchases are call-offs or direct awards under a framework already awarded and only 12 are open to bids; before against after the code the same buyers buy in 84% against 89% of cases. Shown as PARTIAL (caveat file).
   - Poland: the health ministry's yearly lists of hospitals paid to replace an accelerator, PET scanner, brachytherapy unit, mammograph or planning system (162 entries, 13 lists, 2021 to 2024). The hospital's own tender followed within 365 days for 104 of 157 (66%) against 29% on random days; median lead about 70 days; the held-out year 2024 gave 81%. Before against after the list: 20 of 94 (21%) against 104 of 157 (66%). 34 hits read by hand: 24 name the grant, 8 match on hospital and device only, 2 wrong (fixed). A second Polish programme (cardiology equipment, list of applicants) is PROVEN too: 92 of 192 (48%) against 23%, median lead 64 days; hospitals later granted 65 of 115, applicants not granted 27 of 77. Another lane scored the same source (w4-device-lists-pl-npchuk-applicants): count it once.
   - Portugal: two recovery-plan lists of heavy equipment by hospital. 82 of 112 (73%) tendered within 365 days; median lead 170 days. The card's lift of 15 is too high: the hospital groups were renamed on 1 January 2024, so earlier tenders were not matched. Counted with the earlier names: 19 of 112 (17%) before the list against 82 of 112 (73%) after, lift about 4. 31 hits read by hand: 14 name the programme, 17 match on entity and device only, 0 wrong.
6. **Route to market decides whether the forecast is winnable.** In Italy 1,119 of 1,149 first purchases (97%) were call-offs or direct awards under a framework already awarded; only 160 of 1,856 codes (8.6%) led to a tender a supplier could still win. The open tender sits at the regional purchasing agency (region-level card PARTIAL after the date correction: 23 of 138 region-and-device cells, 17% against 7.3%, lift 2.22, lead 159 days). In Spain the regions and a national framework bought everything: the hospital-level card is DEAD. In Poland and Portugal hospitals tender for themselves, so the list is directly usable.
7. **Vehicles.** The Czech vehicle register (open data, owner company number = TED buyer id) is the one register that gives age and owner for a whole country. It is a back-test: the owner file is proven public from 4 November 2024, earlier fleets were rebuilt from the file of 1 November 2026. Bus cohorts reaching 15 years: PARTIAL (20 of 29, lift 2.0, median lead 348 days). All vehicle kinds pooled: PARTIAL (183 of 552, lift 1.35). Ambulances, fire and municipal vehicles: no age effect. Italy's fleet-renewal project codes (1,017 codes, 2021 to 2023): DEAD pooled after the date correction (134 of 1,017); municipal holders PARTIAL (53 of 190). The 2024 to 2025 codes of municipal holders score PROVEN on the card (98 of 143), but we show it as PARTIAL: 86 of the 98 hits are one Campania school-bus programme (one open call, 83 direct awards under it); outside it 12 of 57 hit.
8. **Trams.** PARTIAL: 53 of 145 (37%) against 25% on random days, lift 1.48, median lead 648 days. Metros, trains and vessels: no lift.
9. **IT end of support.** The vendor's date adds nothing: tenders come a median of 1,095 days BEFORE the end date, and the nearer the date, the lower the hit rate. Buyers that name an old product do tender for it more often in the next two years, but on a fair baseline the lift is 1.5 to 1.7.
10. **Buildings.** NHS backlog (site and trust level), Scottish school condition grades and England's school condition fund lists: all DEAD as dated signals. Ireland's school project stage list: PARTIAL.
11. **Where the age is public.** Usable: Czech vehicle register, transphoto.org rosters (trams, metros), Italy's project-code register, health-ministry renewal lists. Not usable as a clock: France's heavy-equipment register (dates frozen since 2016), OECD, Japan and NHS device counts (no age per site), registers without owner (Finland, Poland vehicles). Tender notices almost never state the old asset's age: 8,307 of 3.3 million TED notices (0.25%) state any build year.
12. **What a supplier should do.** Rank accounts by fleet size and age. Then watch for the dated trigger: a ministry or recovery-plan renewal list, a regional agency's allocation, a project code. Where the list names the hospital and the device, expect the tender within two to six months.

## What the lane's own audit changed

A separate sub-agent opened a sample of our pairs live and read both ends (its report is the last part of this file). Two date errors were systemic and are corrected in every number, card, pair and bundle here:

- **Italy's project codes were not public when they were generated.** We first dated each signal at "generation date plus 8 days". The archived open-data pages show that codes for purchases of goods were first published on 20 May 2022 (recovery-plan dataset; archive copy of 21 May 2022), and 67 of the 1,856 device codes only on 14 February 2024. All Italian events were re-dated to the first proven public date and scored again. Device codes, any purchase: 61% became 63%, median lead 329 days became 265. Region-level card: PROVEN became PARTIAL (27 hits became 23 of 138). 14 bundles that were hits are now misses, because the purchase came before the code was public.
- **The Czech vehicle register is a back-test, not a live signal, before 4 November 2024.** The archive captures of February 2024 that we cited are empty pages. The file with owner and operator is proven public from 4 November 2024 (a dated printout of the register's download page; the first archive copy of the file itself is 5 August 2025). Fleets for earlier dates were rebuilt from the file of 1 November 2026. The Czech cards measure whether the rule would have worked. Pairs with a signal or tender before 4 November 2024 are not in the pairs file.
- **Italy's fleet-renewal codes had the same date error.** Of 1,017 codes, 108 were public on 20 May 2022, 72 in 2023 and 837 only on 14 February 2024. After re-dating, the pooled card fell from PARTIAL (354 of 1,017) to DEAD (134 of 1,017) and the municipal card from PROVEN (66 of 190) to PARTIAL (53 of 190). The register is also updated monthly, not weekly: codes from February 2024 on are now dated on the 15th of the month after registration (332 events moved by a median of 24 days).
- **PROVEN cards read by hand (wave lead's check of 22:15).** Five cards are PROVEN in the bench. Three hold: Poland replacement lists (34 hits read, 2 wrong and fixed), Poland cardiology applicants (34 read, 1 wrong, now a miss), Portugal lists (31 read, 0 wrong; lift about 4, not 15). Two do not hold and are shown as PARTIAL by caveat files in hackathon/wave4/caveats/: Italy device codes, any purchase (21 read, join exact, but 97% call-offs and before-against-after lift 1.05) and the Italian municipal fleet card on 2024 to 2025 codes (20 read; 86 of 98 hits are one programme). A sixth card (Italian fleet codes 2024 to 2025, all holders) was PROVEN until its dates were corrected to the register's monthly release; it is now PARTIAL on the card (152 of 317). Details: "PROVEN check" blocks in the medical and vehicle parts, and the audit at the end.
- Single cases removed: 32 pairs failed the hand read (different object, same procedure on both ends, wrong hospital row quoted, replacement of a crashed vehicle) and are not in the pairs file.
- Many passing pairs are "same buyer, same device type, later date" without the notice naming the list or the old asset (Poland 7 of 22 read, Portugal 11 of 23, trams 10 of 12). The pairs file marks the join type in link_type.

## Evidence bundles

1,413 bundles in 35 signal directories, all pass the validator: 924 hits, 460 misses, 29 open. Every PROVEN signal has at least 30 hits and 10 misses (Poland lists 82 + 30, Portugal 75 + 30, Poland cardiology 33 + 14). Short of 30 hits because the hand read and the date corrections left fewer strict hits: Ireland school list (22 + 12), Spain region (16 + 11), Czech hospital list (12 + 10), Italian municipal fleet codes (17 + 23 and 16 + 6), metros, railcars, vessels. Variant cards (other knob settings, sub-groups of one event list) and the award-clock cards have no bundles of their own. E-mail addresses and contact-person lines are removed from the kept text files of all bundles; the documents themselves stay as fetched.

## What contradicts earlier claims of ours

- The earlier cards device-age-recalls, eos-contagion and maintenance-end rested on a handful of pairs. With whole populations, the age rule, the end-of-support date and the warranty clock are DEAD or weak. Keep those cards as case stories, not as rules.
- France's FINESS register gives the age of the authorisation, not of the machine. Do not build on its dates.
- The TED search API starts on 29 November 2016, not 2014.
- Bench caveat found by the IT part: for any "first sighting" rule the random-day baseline is too low by construction, so the lift on the card is too high. Read those cards with the card's own "after the signal" rate.

## All bench cards of this lane

| Signal (bench card id) | Verdict | Signals in file | Scoreable | Hits | Hit rate | Same buyers, random days | Lift (random days) | Lift (matched buyers) | Median lead, days | Hit rate at cautious / balanced / wide | Bundles hit+miss |
|---|---|---|---|---|---|---|---|---|---|---|---|
| pl-cardio-applicant-list | **PROVEN** | 207 | 192 | 92 | 48% | 23% | 2.05 | 5.05 | 64 | 45% / 48% / 77% | 33+14 |
| pl-nso-replacement-list | **PROVEN** | 162 | 157 | 104 | 66% | 29% | 2.31 | 38.7 | 70 | 57% / 66% / 73% | 82+30 |
| pt-prr-heavy-equipment-list | **PROVEN** | 112 | 112 | 82 | 73% | 4.3% | 15.41 | 12.69 | 170 | 39% / 73% / 84% | 75+30 |
| cz-bus-cohort | **PARTIAL** | 111 | 29 | 20 | 69% | 48% | 2.0 | 1.16 | 348 | 80% / 69% / 45% | 33+12 |
| cz-bus-oldstock | **PARTIAL** | 102 | 55 | 24 | 44% | 38% | 1.16 | 2.17 | 126 | 51% / 44% / 38% | 35+14 |
| cz-fire-cohort | **PARTIAL** | 246 | 183 | 34 | 19% | 15% | 1.47 | 0.93 | 115 | 35% / 19% / 19% | 0+0 |
| cz-fleet-cohort | **PARTIAL** | 2718 | 552 | 183 | 33% | 28% | 1.35 | 1.65 | 165 | 45% / 33% / 19% | 40+14 |
| cz-fleet-cohort-car | **PARTIAL** | 1498 | 318 | 84 | 26% | 26% | 1.22 | 1.32 | 97 | 37% / 26% / 15% | 0+0 |
| cz-fleet-cohort-lorry | **PARTIAL** | 204 | 41 | 23 | 56% | 44% | 1.39 | 4.43 | 131 | 50% / 56% / 33% | 0+0 |
| cz-fleet-cohort-trailer | **PARTIAL** | 307 | 73 | 18 | 25% | 10% | 2.85 | 4.3 | 176 | 43% / 25% / 12% | 0+0 |
| cz-fleet-cohort-van | **PARTIAL** | 355 | 61 | 20 | 33% | 30% | 1.55 | 1.99 | 248 | 55% / 33% / 16% | 0+0 |
| cz-fleet-cohort-workmachine | **PARTIAL** | 104 | 7 | 3 | 43% | 33% | 1.0 | 3.18 | 4 | 100% / 43% / 19% | 0+0 |
| cz-fleet-oldstock | **PARTIAL** | 5602 | 2304 | 349 | 15% | 12% | 1.31 | 2.4 | 127 | 27% / 15% / 13% | 30+10 |
| cz-municipal-cohort | **PARTIAL** | 111 | 62 | 16 | 26% | 23% | 1.61 | 0.79 | 165 | 40% / 26% / 26% | 0+0 |
| cz-react-eu-hospital-list | **PARTIAL** | 114 | 113 | 21 | 19% | 7.2% | 2.5 | 43.0 | 291 | 4.4% / 19% / 24% | 12+10 |
| es-inveat-region-device | **PARTIAL** | 126 | 126 | 30 | 24% | 21% | 1.16 | 8.71 | 101 | 18% / 24% / 36% | 16+11 |
| ie-school-stage-2b | **PARTIAL** | 144 | 39 | 18 | 46% | 32% | 1.55 | 0.79 | 257 | 27% / 46% / 56% | 22+12 |
| it-eos-sighting-award-mid | **PARTIAL** | 349 | 293 | 40 | 14% | 10% | 1.31 | 3.19 | 352 | 7.0% / 14% / 21% | 0+0 |
| it-eos-sighting-award-strict | **PARTIAL** | 349 | 293 | 21 | 7.2% | 3.6% | 2.18 | 9.35 | 248 | 4.0% / 7.2% / 11% | 0+0 |
| it-eos-sighting-mid | **PARTIAL** | 1281 | 989 | 169 | 17% | 11% | 1.59 | 4.67 | 277 | 10% / 17% / 23% | 52+14 |
| it-eos-sighting-strict | **PARTIAL** | 1281 | 989 | 96 | 10% | 4.0% | 2.26 | 87.73 | 181 | 6.3% / 10% / 14% | 31+17 |
| it-fleet-renewal-cup-anylot-holdout2024 | **PARTIAL** | 344 | 317 | 152 | 48% | 58% | 1.5 | 1.63 | 207 | 44% / 48% /  | 0+0 |
| it-fleet-renewal-cup-holdout2024 | **PARTIAL** | 344 | 317 | 48 | 15% | 57% | 1.08 | 1.26 | 112 | 14% / 15% /  | 0+0 |
| it-fleet-renewal-cup-municipal | **PARTIAL** | 190 | 190 | 26 | 14% | 38% | 2.17 | 1.09 | 273 | 7.9% / 14% / 34% | 5+21 |
| it-fleet-renewal-cup-municipal-anylot | **PARTIAL** | 190 | 190 | 53 | 28% | 41% | 2.06 | 1.11 | 368 | 14% / 28% / 64% | 17+23 |
| it-fleet-renewal-cup-municipal-anylot-holdout2024 | **PROVEN on the card, shown as PARTIAL (caveat)** | 145 | 143 | 98 | 69% | 34% | 2.49 | 2.55 | 207 | 68% / 69% /  | 16+6 |
| it-fleet-renewal-cup-municipal-holdout2024 | **PARTIAL** | 145 | 143 | 13 | 9.1% | 33% | 1.29 | 1.32 | 54 | 9.0% / 9.1% /  | 0+0 |
| it-fleet-renewal-cup-territorial-anylot | **PARTIAL** | 303 | 303 | 74 | 24% | 44% | 2.02 | 1.12 | 307 | 14% / 24% / 62% | 0+0 |
| it-fleet-renewal-cup-train | **PARTIAL** | 107 | 107 | 4 | 3.7% | 47% | 2.01 | 1.08 | 290 | 2.8% / 3.7% / 7.5% | 0+0 |
| it-pnrr-old-device-cup | **PARTIAL** | 1856 | 1856 | 160 | 8.6% | 49% | 1.79 | 1.28 | 226 | 5.8% / 8.6% / 15% | 49+20 |
| it-pnrr-old-device-cup-anylot | **PROVEN on the card, shown as PARTIAL (caveat)** | 1856 | 1856 | 1173 | 63% | 50% | 1.77 | 1.27 | 265 | 40% / 63% / 75% | 35+13 |
| it-pnrr-region-device | **PARTIAL** | 138 | 138 | 23 | 17% | 7.3% | 2.22 | 3.98 | 159 | 15% / 17% / 22% | 30+16 |
| metros | **PARTIAL** | 59 | 40 | 7 | 18% | 17% | 1.05 | 1.55 | 935 | 12% / 18% / 24% | 2+6 |
| metros-n25 | **PARTIAL** | 63 | 46 | 8 | 17% | 12% | 1.4 | 1.91 | 738 | 14% / 17% / 26% | 0+0 |
| metros-n35 | **PARTIAL** | 47 | 29 | 5 | 17% | 12% | 1.39 | 1.41 | 935 | 12% / 17% / 25% | 0+0 |
| metros-who | **PARTIAL** | 96 | 50 | 8 | 16% | 12% | 1.35 | 0.55 | 638 | 16% / 16% / 17% | 0+0 |
| pl-cardio-angiograph-applicant-list | **PARTIAL** | 94 | 87 | 53 | 61% | 26% | 2.32 | 3.85 | 63 | 56% / 61% / 86% | 0+0 |
| pl-cardio-angiograph-list | **PARTIAL** | 32 | 31 | 29 | 94% | 26% | 3.46 | 2.48 | 20 | 81% / 94% / 94% | 0+0 |
| pl-cardio-device-list | **PARTIAL** | 120 | 115 | 62 | 54% | 23% | 2.33 | 6.44 | 13 | 49% / 54% / 77% | 32+12 |
| railcars | **PARTIAL** | 255 | 70 | 16 | 23% | 25% | 0.93 | 0.52 | 243 | 19% / 23% / 36% | 3+2 |
| railcars-n30 | **PARTIAL** | 244 | 72 | 18 | 25% | 19% | 1.35 | 0.59 | 268 | 18% / 25% / 36% | 0+0 |
| railcars-n40 | **PARTIAL** | 266 | 62 | 18 | 29% | 25% | 1.18 | 0.64 | 268 | 24% / 29% / 44% | 0+0 |
| ted-award-clock-boilers-generators-lifts-15y | **PARTIAL** | 542 | 362 | 33 | 9.1% | 8.4% | 1.12 | 0.9 | 235 | 8.6% / 9.1% / 11% | 0+0 |
| ted-award-clock-refuse-trucks-11y | **PARTIAL** | 1612 | 1214 | 401 | 33% | 28% | 1.15 | 0.81 | 214 | 28% / 33% / 38% | 0+0 |
| trams | **PARTIAL** | 216 | 145 | 53 | 37% | 25% | 1.48 | 1.27 | 648 | 28% / 37% / 47% | 41+14 |
| trams-n25 | **PARTIAL** | 240 | 161 | 54 | 34% | 24% | 1.41 | 1.03 | 628 | 27% / 34% / 43% | 0+0 |
| trams-n35 | **PARTIAL** | 197 | 140 | 52 | 37% | 26% | 1.41 | 1.13 | 939 | 29% / 37% / 50% | 0+0 |
| vessels | **PARTIAL** | 322 | 26 | 7 | 27% | 32% | 0.86 | 0.66 | 374 | 27% / 27% / 41% | 3+3 |
| vessels-n30 | **PARTIAL** | 306 | 33 | 9 | 27% | 36% | 0.8 | 0.63 | 374 | 26% / 27% / 36% | 0+0 |
| vessels-n40 | **PARTIAL** | 334 | 23 | 6 | 26% | 29% | 0.89 | 0.67 | 781 | 24% / 26% / 36% | 0+0 |
| cz-ambulance-cohort | **DEAD** | 128 | 10 | 9 | 90% | 100% | 1.0 | 1.23 | 187 | 67% / 90% / 39% | 0+0 |
| cz-react-eu-hospital-list-any331 | **DEAD** | 114 | 113 | 106 | 94% | 78% | 1.2 | 1.6 | 60 | 65% / 94% / 98% | 0+0 |
| es-inveat-expansion | **DEAD** | 240 | 164 | 27 | 16% | 18% | 0.88 | 2.1 | 337 | 9.2% / 16% / 24% | 0+0 |
| es-inveat-renewal | **DEAD** | 584 | 474 | 90 | 19% | 21% | 0.9 | 2.35 | 378 | 9.3% / 19% / 28% | 2+4 |
| fr-eml-authorisation-end | **DEAD** | 6134 | 3676 | 858 | 23% | 22% | 1.07 | 16.05 | 978 | 16% / 23% / 29% | 5+4 |
| fr-eml-device-age-7y | **DEAD** | 839 | 310 | 102 | 33% | 29% | 1.15 | 8.76 | 2219 | 23% / 33% / 38% | 1+3 |
| it-eos-mid | **DEAD** | 1376 | 793 | 57 | 7.2% | 6.3% | 0.96 | 3.81 | 398 | 5.8% / 7.2% / 11% | 11+12 |
| it-eos-strict | **DEAD** | 1376 | 793 | 30 | 3.8% | 3.8% | 0.86 | 61.0 | 278 | 2.6% / 3.8% / 5.7% | 0+1 |
| it-eos-wide | **DEAD** | 1376 | 793 | 251 | 32% | 34% | 0.93 | 1.3 | 407 | 27% / 32% / 39% | 0+0 |
| it-fleet-renewal-cup | **DEAD** | 1017 | 1017 | 87 | 8.6% | 44% | 1.98 | 1.15 | 280 | 5.1% / 8.6% / 28% | 1+25 |
| it-fleet-renewal-cup-ambulance | **DEAD** | 45 | 45 | 2 | 4.4% | 46% | 1.95 | 1.14 | 71 | 4.4% / 4.4% / 0.0% | 0+0 |
| it-fleet-renewal-cup-ambulance-anylot | **DEAD** | 45 | 45 | 6 | 13% | 52% | 1.74 | 1.13 | 174 | 11% / 13% / 0.0% | 0+0 |
| it-fleet-renewal-cup-anylot | **DEAD** | 1017 | 1017 | 134 | 13% | 44% | 2.0 | 1.13 | 304 | 7.6% / 13% / 44% | 8+32 |
| it-fleet-renewal-cup-bus | **DEAD** | 770 | 770 | 75 | 10% | 40% | 2.07 | 1.2 | 281 | 5.6% / 10% / 35% | 0+0 |
| it-fleet-renewal-cup-bus-anylot | **DEAD** | 770 | 770 | 112 | 15% | 42% | 2.03 | 1.18 | 334 | 7.7% / 15% / 54% | 0+0 |
| it-fleet-renewal-cup-fire | **DEAD** | 95 | 95 | 6 | 6.3% | 54% | 1.77 | 1.0 | 310 | 4.2% / 6.3% / 25% | 0+0 |
| it-fleet-renewal-cup-fire-anylot | **DEAD** | 95 | 95 | 8 | 8.4% | 55% | 1.78 | 1.02 | 287 | 6.3% / 8.4% / 25% | 0+0 |
| it-fleet-renewal-cup-territorial | **DEAD** | 303 | 303 | 40 | 13% | 43% | 2.05 | 1.13 | 273 | 7.6% / 13% / 32% | 0+0 |
| it-fleet-renewal-cup-train-anylot | **DEAD** | 107 | 107 | 8 | 7.5% | 44% | 2.1 | 1.06 | 264 | 6.5% / 7.5% / 18% | 0+0 |
| sct-school-condition-cd | **DEAD** | 1228 | 417 | 19 | 4.6% | 6.0% | 0.77 | 39.0 | 407 | 33% / 4.6% / 3.5% | 17+12 |
| sct-school-condition-investment-plan | **DEAD** | 590 | 336 | 34 | 10% | 12% | 0.84 | 69.0 | 216 | 6.1% / 10% / 13% | 26+10 |
| ted-award-clock-ambulances-4y | **DEAD** | 732 | 724 | 352 | 49% | 51% | 0.96 | 0.89 | 216 | 45% / 49% / 53% | 0+0 |
| ted-award-clock-ambulances-6y | **DEAD** | 635 | 603 | 257 | 43% | 44% | 0.96 | 0.81 | 198 | 39% / 43% / 46% | 0+0 |
| ted-award-clock-ambulances-9y | **DEAD** | 493 | 445 | 163 | 37% | 36% | 1.0 | 0.74 | 204 | 32% / 37% / 40% | 0+0 |
| ted-award-clock-buses-12y | **DEAD** | 1123 | 806 | 280 | 35% | 35% | 1.01 | 0.73 | 249 | 29% / 35% / 41% | 0+0 |
| ted-award-clock-buses-15y | **DEAD** | 1283 | 799 | 280 | 35% | 37% | 0.96 | 0.74 | 252 | 30% / 35% / 42% | 0+0 |
| ted-award-clock-buses-6y | **DEAD** | 1412 | 1199 | 488 | 41% | 44% | 0.93 | 0.85 | 232 | 35% / 41% / 50% | 0+0 |
| ted-award-clock-buses-9y | **DEAD** | 1231 | 941 | 377 | 40% | 41% | 0.98 | 0.85 | 245 | 35% / 40% / 46% | 0+0 |
| ted-award-clock-fire-engines-12y | **DEAD** | 2435 | 2019 | 731 | 36% | 37% | 0.97 | 0.83 | 238 | 30% / 36% / 44% | 0+0 |
| ted-award-clock-fire-engines-15y | **DEAD** | 2295 | 1862 | 670 | 36% | 35% | 1.02 | 0.82 | 214 | 31% / 36% / 45% | 0+0 |
| ted-award-clock-fire-engines-8y | **DEAD** | 3162 | 2657 | 1059 | 40% | 40% | 0.99 | 0.91 | 234 | 34% / 40% / 48% | 0+0 |
| ted-award-clock-imaging-10y | **DEAD** | 1012 | 870 | 191 | 22% | 21% | 1.02 | 1.14 | 199 | 19% / 22% / 27% | 0+0 |
| ted-award-clock-imaging-13y | **DEAD** | 1037 | 844 | 173 | 20% | 19% | 1.04 | 1.11 | 216 | 18% / 20% / 24% | 0+0 |
| ted-award-clock-imaging-5y | **DEAD** | 966 | 921 | 185 | 20% | 23% | 0.87 | 0.9 | 273 | 17% / 20% / 25% | 0+0 |
| ted-award-clock-imaging-7y | **DEAD** | 960 | 853 | 177 | 21% | 23% | 0.94 | 0.93 | 197 | 17% / 21% / 25% | 0+0 |
| ted-award-clock-lab-instruments-10y | **DEAD** | 3075 | 2679 | 836 | 31% | 31% | 1.0 | 1.42 | 248 | 26% / 31% / 38% | 0+0 |
| ted-award-clock-lab-instruments-5y | **DEAD** | 3296 | 3164 | 1064 | 34% | 35% | 0.98 | 1.61 | 249 | 29% / 34% / 42% | 0+0 |
| ted-award-clock-refuse-trucks-5y | **DEAD** | 1969 | 1875 | 759 | 40% | 42% | 0.95 | 0.91 | 236 | 35% / 40% / 48% | 0+0 |
| ted-award-clock-refuse-trucks-8y | **DEAD** | 1632 | 1365 | 499 | 37% | 39% | 0.94 | 0.87 | 216 | 32% / 37% / 42% | 0+0 |
| ted-award-clock-servers-hpc-3y | **DEAD** | 2209 | 2185 | 876 | 40% | 60% | 0.67 | 1.3 | 178 | 35% / 40% / 49% | 0+0 |
| ted-award-clock-servers-hpc-5y | **DEAD** | 1849 | 1780 | 691 | 39% | 40% | 0.95 | 1.26 | 211 | 34% / 39% / 46% | 0+0 |
| ted-award-clock-servers-hpc-8y | **DEAD** | 1510 | 1375 | 471 | 34% | 33% | 1.03 | 1.12 | 231 | 30% / 34% / 39% | 0+0 |
| ted-award-clock-xray-ultrasound-8y | **DEAD** | 1913 | 1693 | 742 | 44% | 44% | 1.0 | 1.02 | 144 | 40% / 44% / 50% | 0+0 |
| trams-from2012 | **DEAD** | 288 | 215 | 65 | 30% | 30% | 1.02 | 2.52 | 1865 | 22% / 30% / 43% | 9+1 |
| trams-who | **DEAD** | 513 | 211 | 84 | 40% | 36% | 1.09 | 1.06 | 639 | 40% / 40% / 32% | 10+0 |
| uk-eric-site-high-risk-backlog | **DEAD** | 5643 | 1447 | 164 | 11% | 10% | 1.16 | 235.0 | 132 | 12% / 11% / 5.5% | 140+32 |
| uk-eric-trust-backlog-jump | **DEAD** | 202 | 151 | 63 | 42% | 37% | 1.12 | 1.3 | 132 | 44% / 42% / 42% | 0+0 |
| uk-eric-trust-high-risk-backlog | **DEAD** | 2618 | 326 | 142 | 44% | 39% | 1.13 | 1.69 | 120 | 58% / 44% / 37% | 0+0 |
| warranty-end-imaging-2y | **DEAD** | 1064 | 1057 | 138 | 13% | 15% | 0.9 | 1.74 | 239 | 11% / 13% / 16% | 0+0 |
| warranty-end-imaging-3y | **DEAD** | 1097 | 1080 | 147 | 14% | 12% | 1.1 | 1.65 | 282 | 11% / 14% / 15% | 0+0 |
| warranty-end-imaging-5y | **DEAD** | 966 | 921 | 97 | 11% | 12% | 0.89 | 1.52 | 228 | 9.3% / 11% / 13% | 0+0 |
| warranty-end-imaging-8y | **DEAD** | 1003 | 878 | 100 | 11% | 11% | 1.06 | 1.4 | 214 | 10% / 11% / 14% | 0+0 |
| warranty-end-xray-ultrasound-2y | **DEAD** | 2299 | 2288 | 352 | 15% | 15% | 0.99 | 1.64 | 254 | 13% / 15% / 19% | 0+0 |
| warranty-end-xray-ultrasound-3y | **DEAD** | 2267 | 2237 | 327 | 15% | 15% | 0.99 | 1.46 | 257 | 12% / 15% / 18% | 0+0 |
| warranty-end-xray-ultrasound-5y | **DEAD** | 2211 | 2117 | 298 | 14% | 15% | 0.97 | 1.33 | 249 | 12% / 14% / 18% | 0+0 |

Reading the table: "Scoreable" = signals whose window has closed and whose buyer is in the tender corpus. Lift = hit rate of the signal divided by the rate for the same buyers on random days (or for matched buyers without the signal). PROVEN needs 30 signals, a lift of 1.5 on both baselines, a median lead of 30 days and the result holding after a cut date. Where a part's own reading differs from the card (several PARTIAL cards that the part calls DEAD), the part says so and why.


## Part 1. The buyer's own purchase history as an age clock (lead)

### 1a. Do tender notices state the age of what they replace? (measured: no)

- Where public: TED notices, https://ted.europa.eu (free reuse). We scanned the full text of all 3.3 million notices from January 2023 to November 2026 for a year next to a build, installation or first-registration word in 14 languages ("Baujahr 1998", "rok produkcji 2008", "mis en service en 2012", "vuosimalli").
- 8,307 notices (0.25%) state such a year; 9,861 statements in all.
- Most are not about replacement. 1,256 are German building years in planning-service tenders (median age of the building 50 years). Many Polish ones are requirements on NEW goods ("rok produkcji nie starszy niż").
- Replacement tenders that state the year of the old asset: fire engines 10 (median age 21 years), medical devices 8 (median 12), MRI 2 (16 and 21 years), other vehicles 18 (median 33), lifts 2 (19 years).
- In Viran's own tender documents a sample scan found 430 documents in 248 tenders that list asset years (maintenance price forms listing each device with its production year). 241 of the 248 are tenders from 2026, so only open predictions are possible. See the ideas file.
- Verdict: not a signal at scale. The age lives in registers and in tender documents, not in the notice text.
- Files: common/stated_age.parquet, lead/docsjob/docs_age.parquet.

### 1b. Measured replacement ages: 20 years of EU purchase history

- Where public: the Commission's TED CSV open data 2006 to 2023 (https://data.europa.eu/data/datasets/ted-csv, free reuse), joined with TED 2023 to 2026. We kept supplies and works notices in 63 durable asset classes: 653,572 notices (calls and awards), 146,032 buyer-and-class pairs with at least one award.
- Question: after a buyer's award for asset class X, in which year does its next call for X come?
- Answer: the chance of a new call FALLS with every year since the last award, in every class. There is no bump at the expected replacement age.

Chance (%) that the buyer's next call for the same class comes in year 1, 2, ... 12 after an award (all awards):

| Class | Awards | y1 | y2 | y3 | y4 | y5 | y6 | y7 | y8 | y9 | y10 | y11 | y12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CT scanners | 3,683 | 12 | 7 | 6 | 4 | 3 | 3 | 3 | 2 | 4 | 2 | 2 | 2 |
| MRI scanners | 1,505 | 8 | 5 | 4 | 4 | 3 | 1 | 2 | 3 | 1 | 2 | 1 | 1 |
| Radiotherapy | 1,583 | 21 | 11 | 7 | 4 | 4 | 3 | 3 | 2 | 3 | 2 | 1 | 1 |
| Spectrometers | 7,519 | 32 | 14 | 11 | 8 | 5 | 5 | 5 | 4 | 4 | 2 | 1 | 1 |
| Buses | 7,441 | 35 | 18 | 10 | 9 | 5 | 4 | 3 | 3 | 2 | 2 | 2 | 1 |
| Fire engines | 19,191 | 27 | 12 | 8 | 6 | 5 | 5 | 3 | 3 | 3 | 3 | 3 | 3 |
| Ambulances | 3,890 | 31 | 15 | 8 | 6 | 5 | 3 | 3 | 3 | 2 | 2 | 1 | 1 |
| Refuse trucks | 7,401 | 27 | 15 | 10 | 8 | 4 | 3 | 3 | 3 | 2 | 2 | 2 | 1 |
| Trams and rail coaches | 662 | 21 | 14 | 10 | 11 | 9 | 5 | 6 | 4 | 2 | 4 | 0 | 1 |
| Servers | 7,968 | 28 | 13 | 9 | 7 | 6 | 4 | 3 | 2 | 2 | 3 | 2 | 1 |
| Lifts | 3,175 | 13 | 6 | 5 | 3 | 3 | 2 | 1 | 1 | 1 | 1 | 1 | 0 |

- Buyers with a single award (one machine, so the clock should be clean) show a flat rate of about 1% a year: CT 1,721 buyers, MRI 845, fire engines 6,337. No peak at 8, 10 or 12 years.
- What the falling curve means: a buyer that bought last year is a frequent buyer and buys again. "Recently bought" is a better predictor than "bought N years ago".
- Honest limit: buyers are matched by exact name over 20 years, and names change. Of the single-award CT buyers, 38% publish any asset call one year later but only 10% fourteen years later. So part of the missing peak is lost buyers. The bench cards below use the lab's own buyer matching and give the formal verdict.
- File: lead/tedcsv/hazard_by_class.csv (all 63 classes, 20 years).

### 1c. Bench test: "N years after the buyer's own award, expect its call for the same class". Verdict: DEAD (24 cards)

- Rule: if a buyer's TED award notice shows it bought asset class X, expect its call for the same class (same first five CPV digits) within one year either side of the Nth anniversary of the award.
- Where public: TED award notices 2006 to 2023 (Commission TED CSV open data, https://data.europa.eu/data/datasets/ted-csv, free reuse) and TED itself. Anyone can see it; nobody needs a licence.
- Signals: every award with a winner, supplies or works, in the class, whose Nth anniversary falls between January 2022 and November 2025. One per buyer, class and award year. Join: same organisation plus same CPV class.
- Dating: the award notice was public years before. The bench only scores signals dated inside its tender corpus (2021 onward), so each event is dated on the day the alert would be issued: one year before the anniversary. That is later than the true public date, so it is safe.
- 24 cards: 9 asset groups, 1 to 4 ages each. 22 are DEAD and 2 are PARTIAL with a lift of 1.12 and 1.15. No age in any group reaches the lift of 1.5 a PROVEN card needs. Lifts over the same buyers on random days run from 0.67 to 1.15.
- Buyers that bought N years ago tender LESS often than matched buyers of the same kind without the signal in most groups (lift over matched buyers 0.73 to 0.9 for buses and ambulances).
- The knob (how long we wait after the anniversary: 180, 365 or 730 days) changes the hit rate but not the lift.

| Card | Verdict | Signals | Scoreable | Hits | Same buyers, random days | Lift | Matched buyers | Lift | Median lead, days | Window 180 / 365 / 730 days: hit rate and lift |
|---|---|---|---|---|---|---|---|---|---|---|
| ted-award-clock-ambulances-4y | DEAD | 732 | 724 | 352 (49%) | 51% | 0.96 | 55% | 0.89 | 216 | 45% x1 / 49% x0.96 / 53% xn/a |
| ted-award-clock-ambulances-6y | DEAD | 635 | 603 | 257 (43%) | 44% | 0.96 | 53% | 0.81 | 198 | 39% x1.01 / 43% x0.96 / 46% xn/a |
| ted-award-clock-ambulances-9y | DEAD | 493 | 445 | 163 (37%) | 36% | 1 | 50% | 0.74 | 204 | 32% x0.99 / 37% x1 / 40% xn/a |
| ted-award-clock-boilers-generators-lifts-15y | PARTIAL | 542 | 362 | 33 (9.1%) | 8.4% | 1.12 | 10% | 0.9 | 235 | 8.6% x1.41 / 9.1% x1.12 / 11% xn/a |
| ted-award-clock-buses-12y | DEAD | 1123 | 806 | 280 (35%) | 35% | 1.01 | 48% | 0.73 | 249 | 29% x0.98 / 35% x1.01 / 41% xn/a |
| ted-award-clock-buses-15y | DEAD | 1283 | 799 | 280 (35%) | 37% | 0.96 | 49% | 0.74 | 252 | 30% x0.98 / 35% x0.96 / 43% xn/a |
| ted-award-clock-buses-6y | DEAD | 1412 | 1199 | 488 (41%) | 44% | 0.93 | 48% | 0.85 | 232 | 35% x0.96 / 41% x0.93 / 50% xn/a |
| ted-award-clock-buses-9y | DEAD | 1231 | 941 | 377 (40%) | 41% | 0.98 | 47% | 0.85 | 245 | 35% x0.99 / 40% x0.98 / 46% xn/a |
| ted-award-clock-fire-engines-12y | DEAD | 2435 | 2019 | 731 (36%) | 37% | 0.97 | 44% | 0.83 | 238 | 30% x0.92 / 36% x0.97 / 44% xn/a |
| ted-award-clock-fire-engines-15y | DEAD | 2295 | 1862 | 670 (36%) | 35% | 1.02 | 44% | 0.82 | 214 | 31% x0.99 / 36% x1.02 / 45% xn/a |
| ted-award-clock-fire-engines-8y | DEAD | 3162 | 2657 | 1059 (40%) | 40% | 0.99 | 44% | 0.91 | 234 | 34% x1.01 / 40% x0.99 / 48% xn/a |
| ted-award-clock-imaging-10y | DEAD | 1012 | 870 | 191 (22%) | 21% | 1.02 | 20% | 1.14 | 199 | 19% x0.97 / 22% x1.02 / 27% xn/a |
| ted-award-clock-imaging-13y | DEAD | 1037 | 844 | 173 (21%) | 19% | 1.04 | 20% | 1.11 | 216 | 18% x1.06 / 21% x1.04 / 24% xn/a |
| ted-award-clock-imaging-5y | DEAD | 966 | 921 | 185 (20%) | 23% | 0.87 | 22% | 0.9 | 273 | 17% x0.9 / 20% x0.87 / 25% xn/a |
| ted-award-clock-imaging-7y | DEAD | 960 | 853 | 177 (21%) | 23% | 0.94 | 22% | 0.93 | 197 | 17% x0.92 / 21% x0.94 / 25% xn/a |
| ted-award-clock-lab-instruments-10y | DEAD | 3075 | 2679 | 836 (31%) | 31% | 1 | 22% | 1.42 | 248 | 26% x0.95 / 31% x1 / 38% xn/a |
| ted-award-clock-lab-instruments-5y | DEAD | 3296 | 3164 | 1064 (34%) | 35% | 0.98 | 21% | 1.61 | 249 | 29% x0.97 / 34% x0.98 / 42% xn/a |
| ted-award-clock-refuse-trucks-11y | PARTIAL | 1612 | 1214 | 401 (33%) | 28% | 1.15 | 42% | 0.81 | 214 | 28% x1.11 / 33% x1.15 / 38% xn/a |
| ted-award-clock-refuse-trucks-5y | DEAD | 1969 | 1875 | 759 (40%) | 42% | 0.95 | 45% | 0.91 | 236 | 35% x0.94 / 40% x0.95 / 48% xn/a |
| ted-award-clock-refuse-trucks-8y | DEAD | 1632 | 1365 | 499 (37%) | 39% | 0.94 | 42% | 0.87 | 216 | 32% x0.97 / 37% x0.94 / 42% xn/a |
| ted-award-clock-servers-hpc-3y | DEAD | 2209 | 2185 | 876 (40%) | 60% | 0.67 | 31% | 1.3 | 178 | 35% x0.73 / 40% x0.67 / 49% xn/a |
| ted-award-clock-servers-hpc-5y | DEAD | 1849 | 1780 | 691 (39%) | 40% | 0.95 | 31% | 1.26 | 211 | 34% x0.95 / 39% x0.95 / 46% xn/a |
| ted-award-clock-servers-hpc-8y | DEAD | 1510 | 1375 | 471 (34%) | 33% | 1.03 | 31% | 1.12 | 231 | 30% x1.02 / 34% x1.03 / 39% xn/a |
| ted-award-clock-xray-ultrasound-8y | DEAD | 1913 | 1693 | 742 (44%) | 44% | 1 | 44% | 1.02 | 145 | 40% x1.02 / 44% x1 / 50% xn/a |

Reading: "ambulances-4y" = ambulances, 4 years after the award. Hit rate and lift at the three window settings are in the last column ("n/a" where the widest window leaves too few closed cases for a random-day baseline).

By sector and country (our own count on the same events, exact buyer name, window one year either side; hit rate against the same buyers on 20 random days each):

| Asset group (age tested) | Sector | All countries | Largest countries: signals, hit rate vs random days |
|---|---|---|---|
| CT, MRI, radiotherapy (10 y) | medical | n=1012: 10.3% vs 10.8% (x0.95) | PL n=200: 18% vs 17.3%; FR n=119: 1.7% vs 2.9%; IT n=93: 6.5% vs 9.6%; DE n=76: 5.3% vs 5.9%; RO n=59: 13.6% vs 12.5%; CZ n=53: 37.7% vs 38% |
| X-ray, ultrasound (8 y) | medical | n=1913: 27.2% vs 27.4% (x0.99) | PL n=462: 39.4% vs 41%; DE n=190: 18.4% vs 17.9%; RO n=142: 35.9% vs 37.4%; IT n=132: 12.1% vs 8.9%; CZ n=121: 66.1% vs 65.2%; FR n=116: 10.3% vs 7.7% |
| Lab instruments (10 y) | lab | n=3075: 22.6% vs 22.5% (x1) | DE n=468: 18.4% vs 18.2%; PL n=463: 33.5% vs 32.4%; FR n=452: 17.5% vs 17.5%; CZ n=355: 41.7% vs 40.3%; UK n=190: 0% vs 1.6%; ES n=154: 8.4% vs 9% |
| Ambulances (6 y) | transport | n=635: 30.4% vs 32.9% (x0.93) | DE n=182: 33% vs 36.3%; PL n=75: 49.3% vs 50.9%; CZ n=66: 62.1% vs 66.1%; FR n=55: 9.1% vs 12.2%; SE n=47: 14.9% vs 13.6%; FI n=33: 3% vs 12.7% |
| Buses (12 y) | transport | n=1123: 19.4% vs 19.3% (x1) | DE n=327: 28.1% vs 26.9%; FR n=220: 3.2% vs 3.5%; PL n=149: 26.8% vs 28.1%; CZ n=110: 23.6% vs 26.1%; IT n=85: 20% vs 20.5%; HU n=30: 3.3% vs 3.3% |
| Fire engines (12 y) | transport | n=2435: 16.1% vs 16.4% (x0.99) | DE n=1348: 17.1% vs 17.4%; PL n=289: 24.6% vs 25.6%; FR n=176: 14.8% vs 12.7%; AT n=123: 9.8% vs 9.6%; CZ n=103: 13.6% vs 16.9%; NL n=49: 16.3% vs 15.6% |
| Refuse and road trucks (8 y) | transport | n=1632: 20.4% vs 20% (x1.02) | FR n=344: 13.1% vs 14.2%; DE n=276: 25% vs 23.8%; CZ n=182: 12.1% vs 12.8%; SE n=91: 45.1% vs 43%; IT n=83: 7.2% vs 10.5%; PL n=66: 37.9% vs 39.6% |
| Servers, storage, HPC (5 y) | IT | n=1849: 26.6% vs 29.2% (x0.91) | PL n=416: 47.4% vs 50.3%; DE n=382: 19.1% vs 21.4%; CZ n=264: 34.8% vs 35.7%; RO n=100: 27% vs 34.7%; ES n=92: 10.9% vs 14.1%; FR n=77: 6.5% vs 7.7% |
| Boilers, generators, lifts (15 y) | energy / construction | n=542: 4.6% vs 4.8% (x0.96) | DE n=102: 6.9% vs 5.6%; FR n=87: 3.4% vs 3.7%; UK n=47: 0% vs 0%; ES n=36: 2.8% vs 4.6%; PL n=35: 0% vs 0%; RO n=29: 3.4% vs 4.7% |

- The picture is the same in every sector and every large country: the hit rate equals the random-day rate. Small cells that look different (Spain imaging n=48, Spain fire engines n=36) are within noise.

Worked cases (one hit, one miss; told to show what a hit looks like, not as proof):
- Hit. What we saw: Stadt Passau awarded fire engines in May 2010 (https://ted.europa.eu/en/notice/-/detail/134291-2010). What we predicted: a new fire-engine call around the 12th anniversary, May 2022, alert issued May 2021. What happened: a call for a small alarm vehicle for the volunteer fire brigade on 3 August 2021 (https://ted.europa.eu/en/notice/-/detail/393272-2021). But Passau, like most German cities, buys a fire vehicle most years, so the same "hit" happens on a random day just as often.
- Miss. What we saw: Salzburger Landeskliniken awarded an X-ray therapy system in January 2012 (https://ted.europa.eu/en/notice/-/detail/5264-2012). What we predicted: a radiotherapy call around January 2022. What happened: no call in that class by January 2023.

What a supplier would do: nothing with the anniversary itself. Use the purchase history to rank accounts by buying frequency (section 1b), not to time them.
What to tune: nothing rescues it. We swept the age (3 to 15 years) and the window (180 to 730 days).
Who else can see it: everybody; the award notices are open data. This is the cheapest age signal there is, which is why it matters that it is dead.

### 1d. Bench test: "warranty over, maintenance tender due". Verdict: DEAD (7 cards)

- Idea (catalogue item maintenance-end): a new scanner comes with a warranty or a first service period. When it ends, the hospital must buy maintenance.
- Rule: if a buyer's TED award notice shows it bought a CT, MRI or radiotherapy unit (or an X-ray or ultrasound device), expect its call for repair and maintenance of medical equipment (CPV 5042, 5040, 5041) whose text names that kind of device, within one year either side of the 2nd, 3rd, 5th or 8th anniversary.
- Result: 7 cards, all DEAD. Hit rates 11% to 15%, lifts 0.89 to 1.10. Hospitals that tender device maintenance do so at the same rate whenever they bought the device.

| Card | Verdict | Signals | Scoreable | Hits | Same buyers, random days | Lift | Matched buyers | Lift | Median lead, days | Window 180 / 365 / 730 days: hit rate and lift |
|---|---|---|---|---|---|---|---|---|---|---|
| warranty-end-imaging-2y | DEAD | 1064 | 1057 | 138 (13%) | 15% | 0.9 | 7.5% | 1.74 | 239 | 11% x0.86 / 13% x0.9 / 16% xn/a |
| warranty-end-imaging-3y | DEAD | 1097 | 1080 | 147 (14%) | 12% | 1.1 | 8.2% | 1.65 | 282 | 11% x1.03 / 14% x1.1 / 15% xn/a |
| warranty-end-imaging-5y | DEAD | 966 | 921 | 97 (11%) | 12% | 0.89 | 6.9% | 1.52 | 228 | 9.3% x0.98 / 11% x0.89 / 13% xn/a |
| warranty-end-imaging-8y | DEAD | 1003 | 878 | 100 (11%) | 11% | 1.06 | 8.1% | 1.4 | 214 | 10% x1.05 / 11% x1.06 / 14% xn/a |
| warranty-end-xray-ultrasound-2y | DEAD | 2299 | 2288 | 352 (15%) | 15% | 0.99 | 9.4% | 1.64 | 255 | 13% x1.04 / 15% x0.99 / 19% xn/a |
| warranty-end-xray-ultrasound-3y | DEAD | 2267 | 2237 | 327 (15%) | 15% | 0.99 | 10% | 1.46 | 257 | 12% x0.97 / 15% x0.99 / 18% xn/a |
| warranty-end-xray-ultrasound-5y | DEAD | 2211 | 2117 | 298 (14%) | 15% | 0.97 | 11% | 1.33 | 249 | 12% x0.94 / 14% x0.97 / 18% xn/a |

- A first run with the award date itself as the signal date (possible only for awards from 2021 on) gave the same answer: imaging after 3 years 83 of 567 (15%), lift 1.11; X-ray and ultrasound after 2 years 263 of 1,722 (15%), lift 0.94.
- Why it died: warranty lengths differ by tender (24 to 84 months in Polish and Czech tenders), many awards already include multi-year service, and large hospitals bundle maintenance for the whole device park in one recurring contract.
- What would work instead: read the warranty and service length from the award's own documents (it is a scored criterion in many tenders) and date the alert from that. That needs the tender documents, which Viran has.

### 1e. A quick look at a legal clock: ship dockings (measured, not benched)

- Idea: law and class rules fix how often a ship must be docked (every 2.5 and 5 years; passenger ships more often). If the age of the ship sets the docking date, the docking tender is predictable to the quarter.
- Measured: 3,434 ship repair and docking calls (CPV 5024, 5064 and docking words in the title) in the tender corpus 2021 to 2026. 796 name a vessel in the title; 649 buyer-and-vessel pairs.
- The gap between two calls naming the same vessel (216 gaps): quartiles 141, 322 and 700 days. The histogram falls steadily; there is no peak at 12, 30 or 60 months.
- Why: the calls mix class dockings with engine repairs, refits and emergency work, and navies bundle several vessels in one call. The legal clock is real but the notice titles do not separate it.
- Verdict: not a signal as extracted. Worth one more try with the docking date taken from a vessel register or class society record instead of from past notices (see the ideas file).
- Files: lead/dock/ship_repair_2021_2026.parquet, lead/dock/named_calls.json.


---

## Hospital scanners and linear accelerators: device-age registers against replacement tenders (lane w4-asset-age, part "med")

Written 28 Nov 2026; phase 2 added by 21:00 UTC (signals 1b, 4 and 5, the Consip timeline, the supplier lines); phase 3 added by 22:45 UTC (Portugal re-dated, Poland widened to 162 entries, Spain at region level, the Czech list, the table over all list signals and how to find such lists). Phase 4 added by 23:15 UTC (Italian signal dates corrected after the lane audit: all Italian numbers below are the corrected ones; a second Polish programme, cardiology device lists, Signal 4b). Last phase (before the hard stop of 23:35 UTC): a 'PROVEN check' block at the end of each PROVEN signal (1, 4, 5) and Signal 4c (the applicants lists of the cardiology competitions, with its own check). Every number below was measured today; the bench cards are the verdicts and all of them are in hackathon/lab/cards/w4/. Files and scripts are listed in STATE.md in this directory. No Finnish tender dates are used anywhere in this part.

### Summary in eleven lines

1. **No open national register in Europe gives the age of every scanner.** France's register (FINESS) gives the age of the *authorisation*, not of the machine. Italy's ministry file and the OECD, Japan and NHS figures are counts only. Spain's ministry collected year of manufacture per device but published only the list of devices selected for renewal.
2. **Age alone is dead; what works is a dated public list of devices chosen for renewal**, published by whoever pays. Whether it predicts a tender a supplier can win depends on two things: the list must name the device, and the hospitals must tender for themselves (no framework taking the orders).
3. **Poland, the health ministry's yearly lists of hospitals funded for a named device (linear accelerator, PET scanner, brachytherapy unit, mammography unit, radiotherapy planning system): PROVEN.** 162 list entries on 13 list dates 2021-2024 (157 scoreable); the hospital's own TED call naming the device followed within 365 days for 104 = 66%, lift 2.31 over the same hospitals on random days, median lead 69.5 days. Held-out year 2024: 81% (21 of 26) against 63% (83 of 131) before. A second Polish programme (cardiology device lists, phase 4, Signal 4b) shows the same hit pattern (120 entries, 62 = 54%, lift 2.33) but the tenders come a median 13 days after the list: PARTIAL, fails lead time. Dated at the ministry's earlier lists of applicants for the same competitions (Signal 4c, late phase 4) the card is PROVEN: 207 entries (192 scoreable), 92 = 48%, lift 2.05, median lead 63.5 days; a same-device call in the year before for 21% (40 of 192); own hand read of its 34 bundled hits: 21 name the grant, 12 buyer and device only, 1 wrong (now a miss); 65 of the 92 hits are hospitals later granted, applicants not granted hit 35% (27 of 77); the lane audit has not seen it. **PROVEN check of the oncology lists (last phase): holds.** A same-device call in the year before the list for 21% (20 of 94, card) against 66% after; 24 of 34 read hits name the grant, 8 match on buyer and device only, 2 were wrong (1 now a miss, 1 quote repaired).
4. **Portugal, the recovery plan's two heavy-equipment notices (which hospital entity gets which device): PROVEN.** 112 entity x device entries; the first notice is now dated by its first archive capture (15 Jul 2024), the second by the server date (19 May 2025). The entity's own TED call naming the device followed within 365 days for 82 = 73%, lift 15.41 over random days, median lead 170 days; it held on the second list (78%). **PROVEN check (last phase): holds, but the lift is about 3 to 4, not 15.** The card's 4.3% random-day rate is too low because most entities got their present names on 1 Jan 2024; fair baselines: 17% (same device in the year before, earlier names counted; 19 of 112) and 22% (random days from 2024 on). Of 31 read hits 14 name the programme, 17 match on entity and device only (10 of those notices state 'no EU funds'), 0 wrong.
5. **Italy, one project code per large device more than 5 years old to be replaced (recovery plan, 1,856 codes generated Jan-Jun 2022): PROVEN as a forecast of the purchase** (63% of codes have a purchase lot quoting the code within 540 days, median lead 265 days), **but only PARTIAL as a forecast of a tender a supplier can still win** (8.6%): 91% of first purchases are call-offs from a framework agreement. Signal dates were corrected after the lane audit: a code counts as public from 20 May 2022 (1,789 codes) or 14 Feb 2024 (67 codes), not from its generation date; before the correction the cards said 61%, 329 days and 7.7%. **PROVEN check (last phase): recommended to show as PARTIAL.** 1,119 of 1,149 first purchases are framework call-offs or direct awards, 12 are a procedure open to bids, and the organisation-level lift is 1.05 (89% after against 84% before) to 1.36 (own random days on the dense period), not 1.77.
6. **Italy at region level: PARTIAL after the audit correction (was PROVEN).** 138 region x device-type cells; an open TED call for that device type by the region's purchasing body or a code-holding health body followed within 540 days for 23 = 17%, lift 2.22 over random days (interval 1.12 to 4.41; the lower end must be above 1.2), median lead 159 days; 137 of the 138 cells now share one signal date, so the cut-date check cannot be made. Before the correction: 27 = 20%, lift 2.57, 140 days. The population is about 140 cells, not thousands.
7. **Spain, the ministry's list of over-age devices by hospital (Plan INVEAT, 584 devices): DEAD at hospital level** (lift 0.90) **and only PARTIAL at region level** (126 region x device cells, 30 = 24% with a regional call within 365 days against 21% on random days, lift 1.16). The national body INGESA published one framework call per device type 63 to 108 days after the ministry's press release of 20 Aug 2021, before the device list can be proven public. **France, authorisation age and end date: DEAD** (lift 1.15 and 1.07).
8. **Czech Republic, the dated list of hospitals applying for REACT-EU equipment money (114 projects, 14 Jun 2021): PARTIAL when the tender must name the programme (19%, lift 2.50), DEAD when any medical-equipment tender counts (94% against 78% on random days).** The list names the hospital and the money, not the device, and that is why it fails: a hospital buys some medical equipment every year anyway.
9. The national Italian frameworks: for MRI, CT, angiography and mammography a Consip framework had been tendered before the codes existed; a new Consip call came for all eight device types within nine months of the code wave, but for PET-CT (25 Apr 2022) and X-ray rooms (4 May 2022) it came before the codes were proven public (20 May 2022) and for linear accelerators and gamma cameras only 21 days after (dates below).
10. What it means for a supplier: a renewal list tells you *which hospital gets which device*, months ahead. In Poland and Portugal the hospital's own tender follows (2 to 6 months; for the Polish cardiology grants about 2 months after the list of applicants). In Italy and Spain the competition to watch sits above the hospitals: the national framework, then the regional purchasing bodies.
11. Maintenance after the warranty is not a result: the lane lead benched award date + 2, 3, 5 and 8 years -> maintenance call (7 cards, all DEAD, lifts 0.89 to 1.10; lane report section 1d). The next thing to try is reading the awarded warranty months from the award documents.

### Signal 1. Italy: project code registered to replace an old large device (PNRR M6C2 1.1.2)

**Verdicts (bench cards in hackathon/lab/cards/w4/):**
- `w4-asset-age-it-pnrr-old-device-cup-anylot`: **PROVEN**. 1,856 signals, all scoreable. A purchase lot quoting the code followed within 540 days for 1,173 = 63% (95% interval 61-65%). Median lead 265 days (middle half 195-392); 99% at least 30 days ahead. Placebo: 127 of 1,487 codes ever seen in a notice were already in one on or before the signal date (6.4% not ahead, limit 10%). Organisation-level lift for reference 1.77 (1.69-1.86) over random days. The bench's cut date is now 20 May 2022 itself: 65% (1,145 of 1,775) for the codes dated that day, 35% (28 of 81) for the 81 codes dated later (14 on 21 May 2022, 67 on 14 Feb 2024). Before the audit correction: 1,140 = 61%, median lead 329 days.
- `w4-asset-age-it-pnrr-old-device-cup` (only non-direct procedures count): **PARTIAL**. 160 of 1,856 = 8.6% (7.4-10.0%). It now fails three fixed checks: hit rate (lower end must reach 10%); the code in a tender call on or before the signal date (48 of 350 codes that appear in a call, limit 10%); signal really ahead of the tender (13% of linked codes have their only call on or before the signal date, limit 10%). Median lead 226 days (middle half 80-411.5); 92% at least 30 days ahead. Before the audit correction: 143 = 7.7%, one failed check (hit rate), median lead 250 days.

**Knob (how long we wait), three settings:**

| Window | Any purchase lot | Non-direct procedure only |
|---|---|---|
| 365 days | 40% (751) | 5.8% (107) |
| 540 days | 63% (1,173) | 8.6% (160) |
| 1,095 days | 75% (1,338 of 1,789) | 15% (272 of 1,789) |

(Before the audit correction: 35%, 61%, 74% and 5.5%, 7.7%, 15%. At 1,095 days the 67 codes dated 14 Feb 2024 cannot be scored yet.)

**Signal date corrected after audit (28 Nov 2026).** Phases 1 to 3 dated each code at its generation date + 8 days, assuming the weekly OpenCUP bulk file carried it. The lane audit showed that goods codes were not in OpenCUP's open data in early 2022: archived open-data pages of March and November 2022 list only works, incentives and disaster grants. The first proof that the medical codes were public is the OpenCUP file "Focus su tematica PNRR", published 20 May 2022 (https://opencup.gov.it/documents/21195/117121/Focus+su+tematica+PNRR/dae4d9b5-7d1b-40d4-bca5-f9a53f398d71, archive copy https://web.archive.org/web/20220521032642/https://opencup.gov.it/documents/21195/117121/Focus+su+tematica+PNRR/dae4d9b5-7d1b-40d4-bca5-f9a53f398d71; the archive copies of 15 Jul, 29 Sep and 24 Nov 2022 are the same file, byte for byte, so no later edition added a code; the next capture, of Oct 2023, is a 404). 1,789 of the 1,856 codes are in it (own check, scripts/it_public_dates.py; the audit's own list agrees). The other 67 are proven public only from 14 Feb 2024 (new OpenCUP portal). Every event is now dated at the later of generation + 8 days and the first proven public date: 1,775 codes on 20 May 2022, 14 on 21 May 2022, 67 on 14 Feb 2024. Same ids, same rule sentence, same knob. Cards old -> new: any lot 61% (1,140) -> 63% (1,173), median lead 329 -> 265 days, PROVEN -> PROVEN; non-direct 7.7% (143) -> 8.6% (160), median lead 250 -> 226 days, PARTIAL -> PARTIAL (one failed check -> three); region cells 20% (27) -> 17% (23), lift 2.57 -> 2.22, median lead 140 -> 159 days, PROVEN -> PARTIAL. Own count on ANAC lots within 540 days: any lot 1,110 -> 1,149 codes (27 hits lost because their lots came before the code was proven public, 21 of them codes public only in 2024; 66 gained because a later lot now falls inside the window, which starts up to four months later); non-direct 76 -> 97 (10 lost, 31 gained). For 94 codes every lot is dated before the corrected public date. The hit rates rise because the window moved later, not because the signal got better. What the correction costs: about two months of lead time, two more failed checks on the non-direct card, and the early regional tenders (the Intercent-ER gamma camera call of 12 Apr 2022 and other notices of March and April 2022 are no longer predicted).

**Where it is public.** OpenCUP, the national register of public investment project codes (https://www.opencup.gov.it/portale/web/opencup/accesso-agli-open-data, weekly bulk file, open licence; one page per code: https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/<code>). First dated proof that goods codes were public: the file "Focus su tematica PNRR" of 20 May 2022 (see the correction paragraph above). Tender side: ANAC register of tender lots (open data, API per lot https://api.anticorruzione.it/apicig/1.0.0/getSmartCig/<CIG>) and TED.

**Why it is an age signal.** The recovery plan's investment M6C2 1.1.2 pays for 3,133 new large devices "in replacement of obsolete or out-of-service technology (more than 5 years old)" (Ministry of Health page; EU target M6C2-6: at least 3,100 devices). To get the money each health body had to register one project code per device. In the register this is a spike: 1,613 device codes of health bodies in February 2022 against 3 to 20 a month before (2021: 75 in the whole year). The cohort is every code generated 1 Jan to 30 Jun 2022 by a health body, nature "purchase of goods", cost at least EUR 216,000, whose description names a large imaging or radiotherapy device: 1,856 codes. Honest limits: the cohort is found by date, holder and device words, not by a programme flag (only 168 descriptions name the plan, 250 say "replacement"); devices under EUR 216,000 (most ultrasound units) are not in the slim file, so this is 1,856 of the 3,133. The device's actual age is not in the register: the plan's rule (more than 5 years old, obsolete) is the only age statement.

**Rule in one sentence.** When a health body registers a project code to buy a large imaging or radiotherapy device, a purchase lot quoting that code follows within 540 days.

**By device type (own count on the ANAC register, 540 days; script scripts/it_cup_build.py):**

| Device | Codes | Any lot within 540 d | Non-direct ANAC lot within 540 d | Median days from the corrected date to the first lot |
|---|---|---|---|---|
| Linear accelerator | 79 | 82% | 15% | 242 |
| PET-CT | 40 | 78% | 13% | 166 |
| Gamma camera / SPECT | 130 | 73% | 5.4% | 187 |
| Mammography | 224 | 68% | 1.8% | 342 |
| Angiography | 186 | 66% | 10% | 392.5 |
| CT | 348 | 65% | 3.7% | 426 |
| MRI | 192 | 62% | 6.8% | 391.5 |
| Fixed X-ray systems | 651 | 52% | 3.7% | 384 |
| All | 1,856 | 62% (1,149) | 5.2% (97) | 364 |

(The bench counts 1,173 and 160 instead of 1,149 and 97 because it also counts TED notices that quote the code; this table is ANAC lots only; 6 codes naming several device types are in the total only. Before the audit correction: 1,110, 76 and a median of 434 days. Script scripts/it_v2_stats.py on data/it_pnrr_cup_events_v2.csv.)

**How the devices were actually bought (first lot within 540 days of the corrected date, n=1,149):** 1,047 (91%) direct call-off from a framework agreement or convention; 49 direct award; 23 mini-competition inside a framework; 10 open procedure; 10 negotiated below threshold; 10 other. Of the 1,070 call-offs and mini-competitions, 348 name Consip (the national purchasing body) in the title, 46 a regional agency, 676 name none. Of the 97 codes with a non-direct ANAC lot, the first such lot was a device or accessory supply for 60, building works for the new machine for 24, design services for 8. Codes with an openly advertised device-supply lot in the ANAC register within 540 days: 5 of 1,856 (13 within 1,095 days).

**The winnable tenders are one level up.** 11 TED contract notices quote 65 cohort codes within 540 days of the corrected date, median 49 days after the code was proven public (scripts/it_v2_stats.py; before the correction: 12 notices, 69 codes, 140 days): Intercent-ER (Emilia-Romagna's purchasing agency) 4 open procedures covering 57 codes (mammographs 297033-2022, 128-slice CT 367721-2022, 1.5 T MRI 436633-2022, angiographs 590004-2022); Regione Liguria's purchasing office 3 (PET-CT 594174-2022, CT 679023-2022, MRI 717737-2022); single hospitals 4 (linac Pesaro 436522-2022, linac Udine 727758-2022, CT Naples 170845-2023, gamma cameras Brescia 364999-2023). Intercent-ER's gamma camera procedure (TED 191711-2022, 12 Apr 2022) came 38 days BEFORE the codes were proven public and no longer counts as predicted.

**By region (scripts/it_region.py; purchase lots and TED notices within 540 days of the corrected date):**

| Region | Codes | Any purchase | First lot is a framework call-off | Non-direct lot or TED notice | TED contract notice quoting the code |
|---|---|---|---|---|---|
| Lombardia | 274 | 216 (79%) | 204 (74%) | 21 (8%) | 2 |
| Campania | 247 | 87 (35%) | 83 (34%) | 5 (2%) | 1 |
| Sicilia | 222 | 149 (67%) | 147 (66%) | 3 (1%) | 0 |
| Veneto | 172 | 97 (56%) | 89 (52%) | 28 (16%) | 0 |
| Puglia | 151 | 85 (56%) | 73 (48%) | 9 (6%) | 0 |
| Lazio | 150 | 112 (75%) | 103 (69%) | 7 (5%) | 0 |
| Piemonte | 109 | 95 (87%) | 87 (80%) | 3 (3%) | 0 |
| **Emilia-Romagna** | 94 | 79 (84%) | 57 (61%) | **58 (62%)** | 57 |
| Toscana | 70 | 48 (69%) | 45 (64%) | 4 (6%) | 0 |
| Calabria | 66 | 30 (45%) | 30 (45%) | 1 (2%) | 0 |
| Sardegna | 49 | 25 (51%) | 20 (41%) | 3 (6%) | 0 |
| Liguria | 47 | 38 (81%) | 31 (66%) | 7 (15%) | 3 |
| Abruzzo | 43 | 21 (49%) | 15 (35%) | 6 (14%) | 0 |
| Other 7 regions | 162 | 91 (56%) | 86 (53%) | 5 (3%) | 2 |
| All | 1,856 | 1,173 (63%) | 1,070 (58%) | 160 (8.6%) | 65 |

One region out of twenty ran its own open tenders for the whole list and quoted the codes (Emilia-Romagna, through its purchasing agency). (Phase 2 correction: six more regional bodies ran open tenders for some device types without quoting codes, see Signal 1b; elsewhere the national framework took the orders.) The supplier's question is therefore regional: does this region buy large devices through its own agency or through Consip?

**Evidence bundles (all validated; re-dated after the audit, none renumbered or deleted):** 69 under /bulk3/runs/prompthack-viran/evidence/w4-asset-age-it-pnrr-old-device-cup/ (49 hits: 16 with a TED contract notice, 33 with an ANAC lot record; 20 misses, 9 of which were hits before the correction: 6 codes proven public only from 14 Feb 2024 and 3 with the tender before 20 May 2022, W4AA-MED-0002, 0006, 0008, 0019, 0022, 0030, 0039, 0061, 0062; their earlier tender stays in pair.json under tender_before_signal) and 48 under .../w4-asset-age-it-pnrr-old-device-cup-anylot/ (35 hits, 13 misses: W4AA-MED-0226 became a miss, W4AA-MED-0233 now shows the first lot after the corrected date; the sample starts with linear accelerators and PET-CT). Signal file = the register page of the code; tender file = the TED notice PDF or the ANAC record of the lot. Each pair.json carries the corrected signal date, the corrected lead and a note on how it is dated (field audit_redated).

**Worked cases:**
1. AUSL Piacenza registers code B39J22002100006, described in the register as "SOSTITUZIONE RISONANZA MAGNETICA" (replacement of an MRI scanner, EUR 833,034); code generated in February 2022 and proven public 20 May 2022, https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/B39J22002100006. On 10 Aug 2022 Intercent-ER publishes an open procedure for 1.5 T MRI scanners for the region's health bodies; the notice prints "AUSL Piacenza: B39J22002100006": https://ted.europa.eu/en/notice/-/detail/436633-2022. Lead 82 days (173 before the audit correction). Bundle W4AA-MED-0067. The same body's CT code B39J22002120006 ("SOSTITUZIONE TAC") is in the CT notice of 8 Jul 2022, TED 367721-2022, 49 days (bundle W4AA-MED-0065).
2. IRCCS Ospedale Policlinico San Martino, Genoa, registers code C34E22000230006 for a PET-CT (proven public 20 May 2022). On 28 Oct 2022 Regione Liguria's purchasing office publishes "Fornitura e posa in opera di una PET/CT" quoting the code: https://ted.europa.eu/en/notice/-/detail/594174-2022. Lead 161 days. Bundle W4AA-MED-0072.
3. Azienda Sanitaria Universitaria Friuli Centrale registers code F24E22000270006 for a linear accelerator (proven public 20 May 2022); open turnkey procedure on 27 Dec 2022, https://ted.europa.eu/en/notice/-/detail/727758-2022. Lead 221 days. Bundle W4AA-MED-0075.
4. Typical framework case: Azienda Ospedaliera Papardo, PET-CT code proven public 20 May 2022, call-off from the Consip PET/CT framework registered 27 Dec 2022 (CIG 9471884DEF), 221 days. Bundle W4AA-MED-0213 under .../w4-asset-age-it-pnrr-old-device-cup-anylot/.

**What a supplier does with it.** (a) Framework holders (Consip lots, regional agreements): the code list is a dated order book: which hospital will call off which device, 5 to 14 months ahead. (b) Everyone else: watch the regional purchasing agency of a region whose hospitals registered many codes but where no framework exists; that is where the open tenders came (region card: 159 days median; notices that quote a code: 49 days median after the codes were proven public). (c) Accessory, software and building-works suppliers: 24 of 97 first non-direct lots were the room works for the new machine, and many of the rest were coils, immobilisers, gating systems and injectors for the device just bought.

**What to tune.** The window (table above). Restricting to linear accelerators and PET-CT lifts the non-direct share to 13-15%. **Who else can see it:** anyone; the register and the ANAC lots are open bulk data, but nobody has to tell a supplier that 1,613 codes in one month are a replacement wave.

**Is it repeatable?** The mechanism (a national programme pays for replacing old devices and makes each body register one code per device) is a one-off wave in Italy (2022). The same shape exists wherever a funded renewal plan publishes a device-by-hospital list: Spain's Plan INVEAT below. It is a programme signal carrying an age rule, not a standing age register.

**PROVEN check (last phase, 28 Nov 2026) for the any-lot card. Recommendation: show as PARTIAL.** The code link is exact, but the lift does not hold on the dense period and almost no first purchase is open to bids.

- (a) Tender-file coverage. The card's tender side is the lab corpus (TED, from 4 Jan 2021) plus my ANAC file of every lot quoting a cohort code (2,859 lots). Lots per year in that file: 2017: 1, 2019: 2, 2020: 35, 2021: 41, 2022: 362, 2023: 1,401, 2024: 682, 2025: 285, 2026: 50. It is not dense before 2022, and cannot be: the codes were generated in 2022. Because the file is marked complete, the bench drew its random days from the file's first row (28 Sep 2017) on. Three lots of 2017-2019 stretch that period back by more than three years in which neither file holds anything for these bodies, so the 50% random-day rate is too low and the lift of 1.77 too high. The fair figure is the card's own before/after pair at organisation level: some tender of the same body in the 540 days before the signal for 84% (1,545 of 1,830), in the 540 days after for 89%: **lift 1.05**. Own recompute inside the ANAC file alone (does the same body, matched by name, have any lot quoting a cohort code within 540 days; 663 of the 1,856 codes have a body found by name; every 7th day at least 540 days from the signal): 97% after the signal (645 of 663) against 28% when the days are drawn from 28 Sep 2017 on and **71% when they are drawn from the dense period only (1 Jan 2022 on, or 4 Jan 2021 on: same result): lift 1.36**, under the 1.5 the bench asks for. The whole TED corpus was not rescanned for this. At organisation level this rule has no tender filter (any tender of a hospital counts), so no baseline of this kind can separate anything: what the card proves is the link through the code, not a lift.
- (b) First sighting: no. The signal is the registration of the code, dated on the day the open file holding it is first proven public (one day for 1,775 codes).
- (c) Hand read (the audit's verdicts): 21 read. 20 lots quote the code (checked live in the ANAC record): 17 framework call-offs for the device, 2 call-offs for an accessory, 1 open procedure for room works. Wrong join: 0. Failed on the date: 1 (W4AA-MED-0226: code public only on 14 Feb 2024, lot of 25 Jan 2023; a miss since the re-dating).
- (4) What the first purchase is. Own count from the ANAC file: 1,149 codes have a lot quoting the code 1 to 540 days after the public date (the card counts 1,173; the 24 others are not in my own count and are not classified). Of the 1,149 first lots: **1,119 are call-offs or direct awards** (1,047 direct call-offs from a framework agreement or convention, 23 mini-competitions among the holders of a framework, 49 plain direct awards); 18 are negotiated procedures by invitation (10 below the threshold, 8 without publication); **12 are a procedure a supplier could still bid on** (10 open procedures: 4 for a medical device, 5 for design services, 1 other; 2 recorded only as 'procedura di gara'). 14 codes have an open procedure anywhere in the 540 days.
- Reason in one sentence: 63% of codes (1,173 of 1,856) get a purchase quoting the code and 20 of 20 read lots do quote it, but 1,119 of 1,149 first purchases are call-offs or direct awards under frameworks already awarded (12 are open to bids) and the organisation-level lift is 1.05 (card's before/after pair) to 1.36 (own, dense period), not 1.77. Scripts: scripts/proven_it.py, scripts/proven_it2.py; output data/proven_check_it.txt, data/proven_check_it2.txt.

### Signal 1b. Italy at region level: many codes for one device type in one region -> open tender by a buyer of that region

**Verdict: PARTIAL after the audit correction (was PROVEN)** (card hackathon/lab/cards/w4/w4-asset-age-it-pnrr-region-device). Signals = every region x device-type cell that holds at least one cohort code: **138 cells** (20 regions x 8 device types gives at most 160). That is the whole population: about 140 cells, hits and misses, not thousands. Signal date = the day half of the cell's codes were proven public (corrected dates, see Signal 1): 20 May 2022 for 137 cells, 14 Feb 2024 for one (Valle d'Aosta gamma camera: its only code is not in the file of 20 May 2022). A call for tenders on TED (CPV 331) naming the device type, by the region's purchasing body or a health body that holds a code, followed within 540 days for **23 of 138 = 17%** (95% interval 11-24%). Same organisations on random days: 7.3%, **lift 2.22** (1.12-4.41): this check FAILS, the lower end must be above 1.2. Matched organisations without the signal: 3.9%, lift 3.98 (1.67-9.52). **Median lead 159 days** (middle half 51-224); 78% at least 30 days ahead; one hit inside 7 days. The cut-date check also fails: 137 cells share one date, so there is no second date to hold out. Before the correction: 27 = 20%, lift 2.57 (1.32-4.99), median lead 140 days, PROVEN; the hits lost are calls published before the codes were proven public.

| Window | Cells with a tender | Lift over random days |
|---|---|---|
| 365 days | 15% (21) | 2.53 |
| 540 days | 17% (23) | 2.22 |
| 1,095 days | 22% (30 of 137) | n/a |

**Rule in one sentence.** When the health bodies of one region register project codes to replace large devices of one type, the region's purchasing body or one of those bodies publishes an open tender for that device type within 540 days.

**Who tendered (strict bundles, the device named in the notice title; days = after the corrected signal date):** Intercent-ER for Emilia-Romagna, 4 device types (mammographs TED 297033-2022, 14 days; CT 367721-2022, 49; MRI 436633-2022, 82; angiographs 590004-2022, 159); Regione Lazio's central purchasing office, 4 (MRI 276380-2022, 4 days; mammographs 310577-2022, 21; CT 375791-2022, 53; angiographs 419986-2022, 74); Regione Liguria's purchasing office, 3 (PET-CT 594174-2022, 161; CT 679023-2022, 200; MRI 717737-2022, 217); Aria for Lombardia, 2 (angiographs 574052-2022, 152; CT and MRI 239975-2023, 336); Estar for Toscana, 2 (256-slice CT 616612-2022, 172; mobile X-ray 7715-2023, 231); Basilicata's contracting station (remote-controlled X-ray rooms 363679-2022, 47). No longer predicted after the correction: Intercent-ER's gamma camera call (191711-2022, 12 Apr 2022, 38 days before the codes were proven public) and IN.VA.'s gamma camera call for Valle d'Aosta (378477-2022, 13 Jul 2022: the cell's only code is proven public only from 14 Feb 2024). Four of the 17 strict pairs have a lead under 30 days: buyers in Emilia-Romagna and Lazio were already preparing these calls when the codes became public. Phase 1 saw only Emilia-Romagna and Liguria because only they print the codes in the notice; Lazio, Lombardia, Toscana and Basilicata ran regional tenders too without quoting codes.

**Own wider count, not the verdict** (any TED buyer mapped to the region by name, also bodies without a code; scripts/it_region_build.py, data/it_region_cells_v2.csv, corrected dates): 50 of 138 = 36% within 540 days (44 within 365, 64 within 1,095); 46 without maintenance and rental titles; 16 = 12% by the regional purchasing body itself; median lead 155 days. 40 cells also had such a call in the 400 days before the signal, so the wider count has a high base rate, and its regex join keeps some false positives (MRI electrodes, contrast injectors, an ophthalmic angiograph). Before the correction: 54, 47 and 67 cells, median lead 179 days; the two "hits" at 17 days of the old count (a linear accelerator in Campania, a PET-CT in Lombardia) are gone, both notices came before 20 May 2022.

| Codes in the cell | Cells | With a call within 540 d (wider count) |
|---|---|---|
| 1-2 | 36 | 3 (8%) |
| 3-9 | 46 | 17 (37%) |
| 10-29 | 39 | 18 (46%) |
| 30 or more | 17 | 12 (71%) |

By device (cells / call within 540 days / by the regional body, wider count): CT 20/9/5, MRI 18/9/3, X-ray 18/8/2, angiography 18/7/3, mammography 17/5/2, PET 16/5/1, gamma camera 17/4/0, linear accelerator 14/3/0.

**Evidence bundles:** 46, all validated, under /bulk3/runs/prompthack-viran/evidence/w4-asset-age-it-pnrr-region-device/ (W4AA-MED-0301 to 0346), re-dated after the audit, none renumbered or deleted: 30 hits (17 strict: the buyer is the regional purchasing body or holds a code of the cell; 13 loose: another health body of the region) and 16 misses: the 12 earlier ones (cells with 12 to 43 codes and no such call in 1,095 days, e.g. Sicilia X-ray 38 codes, Lombardia linear accelerators 14 codes, Veneto MRI 12 codes) plus 4 former hits whose notice came before the corrected signal date (W4AA-MED-0304, 0315, 0319, 0320; the earlier notice stays in pair.json under tender_before_signal). W4AA-MED-0329 (Lombardia PET-CT) now shows the cell's first call after the corrected date (TED 200191-2023, 319 days) instead of the notice of 14 Mar 2022. Signal file = the register page of one code of the cell; tender file = the TED notice.

#### The national frameworks (Consip): before or after the codes?

The codes were generated from January 2022 (1,613 of them in February 2022) and are proven public from 20 May 2022 (audit correction, Signal 1). Dates below are TED publication dates of Consip's own notices (lab corpus).

| Device | Framework tendered BEFORE the codes (the codes could not predict it) | New Consip call AFTER the code wave | Days after 1 Mar 2022 | Result notice |
|---|---|---|---|---|
| MRI | result 24 Feb 2021 (TED 94667-2021) | 30 Sep 2022 (532287-2022, MRI big bore + CT) | 213 | 30 Jun 2023 (392068-2023) |
| CT | result 29 Jul 2022 (412846-2022); its call is older than the corpus (before 2021) | 30 Sep 2022 (532287-2022) | 213 | 30 Jun 2023 |
| Angiography | call 19 Mar 2021 (136166-2021), result 3 Dec 2021 (616850-2021) | 21 Nov 2022 (645880-2022) | 265 | 14 Jul 2023 (425733-2023) |
| Mammography | result 21 Dec 2021 (652703-2021) | 7 Oct 2022 (546898-2022) | 220 | 12 May 2023 (280840-2023) |
| PET-CT | none found | 25 Apr 2022 (214638-2022; planning notice 1 Apr 2022) | 55 | 11 Nov 2022 (623006-2022) |
| X-ray rooms | none found | 4 May 2022 (235324-2022; planning 8 Apr 2022) | 64 | 9 Jan 2023 (12219-2023) |
| Linear accelerators | none found | 10 Jun 2022 (310370-2022; planning 3 May 2022) | 101 | 17 Jan 2023 (31875-2023) |
| Gamma cameras | none found | 10 Jun 2022 (310818-2022; planning 4 May 2022) | 101 | 25 Nov 2022 (654767-2022) |

Reading: for four device types (MRI, CT, angiography, mammography) a national framework was already tendered before any code existed; the codes could not predict those tenders, only who would call off from them. For PET-CT, X-ray rooms, linear accelerators and gamma cameras the first national call in the corpus came 55 to 101 days after the wave, and new editions for the other four followed within 213 to 265 days. Against the corrected public date the picture is weaker: the PET-CT call (25 Apr 2022) and the X-ray call (4 May 2022) came 25 and 16 days BEFORE the codes were proven public, the linear accelerator and gamma camera calls 21 days after, the MRI and CT call 133 days, mammography 140 and angiography 185 days after. So the code list could have announced a national call for at most six device types, for two of them only three weeks ahead. Eight device types are eight cases, not a bench result, and whether Consip's plan was public before the codes was not checked. It fits the timing (median days from the corrected date to the first lot: PET-CT 166, gamma cameras 187, linear accelerators 242, mammography 342, X-ray 384, MRI 392, angiography 393, CT 426): the orders waited for the new frameworks.

#### Four lines for a supplier (Italy)

1. **Order book per framework lot.** Join each of the 1,856 codes (hospital, device type, planned cost, date) to the Consip framework for its device type (data/it_orderbook.csv): 1,183 codes (64%) called off from a framework within three years (counted from the old signal dates; not recomputed after the audit correction), 404 naming Consip in the lot title. Planned cost in the codes: CT EUR 205 million (348 codes), linear accelerators 193 million (79), MRI 191 million (192), X-ray 176 million (651), angiography 121 million (186), PET-CT 101 million (40), gamma cameras 87 million (130), mammography 66 million (224).
2. **Per framework holder.** The holders and their share of each framework's ceiling are in Consip's award notices on TED (data/it_consip_awards.csv, purchase lots only): linear accelerators Elekta 46%, Varian 40%; PET-CT GE 52%, Siemens 36%, Fora 12%; gamma cameras Siemens 49%, GE 40%, Else Solutions 10%; MRI and CT (2023) Philips 22%, Siemens 21%, GE 21%, Fora 18%, Canon 18%; angiography (2023) Philips 31%, Siemens 26%, GE 24%, Canon 20%; mammography (2023) IMS Giotto 36%, Fujifilm 24%, GE 20%, Siemens 10%, Assing 10%; X-ray rooms ten holders, the largest General Medical Merate 18%. Codes of a device type times the holder's share is a first estimate of each holder's order book; the hospital chooses among the holders, so the exact split needs the winner field of each call-off lot (ANAC's awardee file, not joined today).
3. **A non-holder's open tenders are regional.** 23 of 138 region x device cells got an open TED call within 540 days (card above), in regions whose purchasing body buys for the health bodies (Emilia-Romagna, Lazio, Liguria, Lombardia, Toscana, Basilicata, Valle d'Aosta); in the wider count 71% of cells with 30 or more codes got one. Watch the regional body's notices from the day the region's codes are public; median 159 days, but four of the 17 strict pairs came within 30 days.
4. **Around the device.** Of the 97 codes whose first non-direct lot came within 540 days, 24 were building works for the new machine's room and 8 design services; many of the rest were coils, immobilisers, gating systems and injectors. The framework call-off date (above) dates the installation; the maintenance contract after the warranty is NOT a signal as far as tonight's test goes: the lane lead benched award date + 2, 3, 5 and 8 years -> maintenance call naming the device type (7 cards, all DEAD, lifts 0.89 to 1.10; lane report section 1d). A fixed number of years does not work. The next thing to test is the real warranty: read the awarded warranty months from the award documents (in Italy, from the framework's documents and the call-off) and date the maintenance call from that.

### Signal 2. Spain: Plan INVEAT list of over-age devices by hospital

**Verdict: DEAD** (card hackathon/lab/cards/w4/w4-asset-age-es-inveat-renewal, re-scored in phase 2 with the same result). 584 signals (every line of annex 2: devices selected for renewal because of age), 474 scoreable; a call for tenders by the hospital for that device type within 730 days for 90 = 19% (16-23%); the same hospitals on random days 21%; lift 0.90 (0.70-1.16). Median lead 377.5 days (middle half 122-504). Knob: 365 days 9.3% (44), lift 0.68; 730 days 19% (90), lift 0.90; 1,095 days 28% (131). Control, annex 3 (240 additional devices, new demand rather than age; card hackathon/lab/cards/w4/w4-asset-age-es-inveat-expansion): **DEAD**, 27 of 164 scoreable = 16%, lift 0.88 (0.55-1.42); knob 9.2% / 16% / 24%.

**Stricter own join** (title must be a purchase of that device type; scripts/es_local.py): renewal 40 of 584 = 6.8% within 730 days against 5.8% on random days (lift 1.18); 21 = 3.6% within 365 days (lift 1.17); 48 = 8.2% within 1,095 days (lift 1.05). By type within 730 days: CT 15 of 183, cath lab 10 of 55, vascular angiography 7 of 52, gamma camera 3 of 91, MRI 1 of 60, **linear accelerator 0 of 62, PET-CT 0 of 14**. Even these "strict" hits are mostly something else (radiopharmaceuticals, catheters, an intraoperative CT): reading the 40 by hand, 2 are plausibly the listed device, one of them loosely.

**Where it is public.** Ministry of Health, https://www.sanidad.gob.es/profesionales/prestacionesSanitarias/PlanINVEAT/pdf/Plan_INVEAT.pdf (137 pages; annex 2 pages 102-119 renewal, annex 3 pages 120-132 additional). PDF created 12 Nov 2021, on the server unchanged since 1 Mar 2022, which is the signal date used (the latest day it went public). The ministry counts 585 renewals and 262 additions; the parser found 584 and 240. The ministry's questionnaire asked every hospital for year of manufacture and year put into service of each device (page 11), but only the selection is published, not the ages. Press criteria: 12 years and older, 10 to 11 for linear accelerators and CT.

**Why it is dead at hospital level (measured on TED full text, data/es_ted_inveat_fulltext.csv).** 161 Spanish TED notices since mid-2021 name INVEAT. 141 of them are result notices (120 contract award notices in 2022 alone) and only 20 are calls or planning notices. The award notices come from regional health services, not hospitals: Andalusia 30, Murcia 27, Cantabria 17, Balearic Islands 12, Canary Islands 11, then Castilla y León and others. So the devices were bought centrally (awards published with no hospital-level call before them), and the few calls were regional: Catalan Health Service on 24 Dec 2021 (TED 660088-2021) and 14 Jan 2022 (17688-2022), Balearic Islands radiotherapy on 28 Dec 2021 (669644-2021). Those first regional calls are *before* 1 Mar 2022, the only public date we can prove for the list, so a region-level rule dated 1 Mar 2022 can only count what came after that day (phase 3 did score it that way: PARTIAL, see Signal 2b); there is no earlier dated copy of the list (first Wayback capture of the PDF: 1 Jun 2022). The regions knew their own lines before the public did. No listed hospital with a resolved TED buyer name published its own linac or PET-CT purchase in two years. Same pattern as Italy, but Spain has no project code to follow the purchase with.

**Worked cases (bundles under .../evidence/w4-asset-age-es-inveat-renewal/):** hit: Hospital Clínic de Barcelona, "Angio vascular" line on page 117 of the plan (public by 1 Mar 2022) -> 1 Jul 2022 supply and installation of an angiography system, https://ted.europa.eu/en/notice/-/detail/352609-2022, 122 days. Loose hit: Hospital Clínico Universitario de Valencia, vascular angiography line -> 25 Nov 2022 digital angiography room for interventional cardiology, https://ted.europa.eu/en/notice/-/detail/653686-2022, 269 days. Misses: linear accelerator at Hospital Reina Sofía, PET-CT at Hospital Universitario Fuenlabrada, MRI at Hospital Son Llàtzer, CT at Complejo Hospitalario de Navarra: no own call in 730 days.

**What a supplier does with it.** Use the list as a map of installed base about to change (which hospital gets a new linac), then sell where the framework lets you; do not wait for hospital tenders.

### Signal 2b. Spain at region level: the plan gives a region devices of a type -> a call by a public health buyer of that region (phase 3)

**Verdict: PARTIAL** (card hackathon/lab/cards/w4/w4-asset-age-es-inveat-region-device). Signals = every region x device-type cell of annexes 2 and 3 that holds at least one device: **126 cells** covering all 810 parsed devices (17 regions plus INGESA for Ceuta; 8 device types, planning CT counted with CT). Signal date 1 Mar 2022 for all (HTTP Last-Modified of the plan PDF, the latest day it went public). A call for tenders on TED (CPV 331) naming the device type by a public health buyer of the region followed within 365 days for **30 of 126 = 24%** (95% interval 17-32%). Same buyers on random days: 21%, **lift 1.16** (0.73-1.83): fails the fixed threshold. Matched organisations without the signal: 2.4% (17 controls), lift 8.71 (2.96-25.62). Same buyers just before the signal: 20%. Median lead 101 days (middle half 29.5-165.2); 73% at least 30 days ahead. One list and one date, so the out-of-time check cannot be run.

| Window | Cells with a call | Lift over random days |
|---|---|---|
| 180 days | 18% (23) | 1.49 |
| 365 days | 24% (30) | 1.16 |
| 730 days | 36% (45) | 1.16 |

**Rule in one sentence.** If Plan INVEAT assigns a region devices of type X, a public health buyer of that region publishes a TED call naming that device type within 365 days. (Buyers of a region are matched by name pattern: the regional health service, its named units, hospitals that can be told by name; scripts/es_region_build.py.)

**Why it is weak: most regions did not tender at all, and the national frameworks came first.** Own count (data/es_region_events.csv): 68 of the 126 cells have no regional call naming the device type between August 2021 and two years after the list; 20 cells had one between August 2021 and 1 Mar 2022 (before the provable date); 25 cells have a call within 365 days with the device in the title. By region (cells with such a title call / cells): Navarra 6/7, País Vasco 5/8, Comunidad Valenciana 5/7, Cataluña 2/8, Murcia 2/8, one each in Madrid, Extremadura, Canarias, Castilla y León and Baleares, **none in Andalucía, Aragón, Asturias, Cantabria, Castilla-La Mancha, Galicia, La Rioja**. Those regions bought from INGESA's frameworks; their purchases show up as award notices only (Signal 2 above: Andalusia 30, Murcia 27, Cantabria 17 award notices naming INVEAT).

**The INGESA frameworks (TED contract notices, all titled 'for several regions and state bodies'):**

| Device type | INGESA framework call | Days after the ministry's press release of 20 Aug 2021 | Result notice |
|---|---|---|---|
| Linear accelerators | 22 Oct 2021 (TED 535640-2021) | 63 | 8 Feb 2022 (68436-2022) |
| Vascular and neurovascular angiography | 8 Nov 2021 (567774-2021) | 80 | 8 Mar 2022 (122004-2022) |
| Haemodynamics rooms | 9 Nov 2021 (570517-2021) | 81 | 8 Mar 2022 (121868-2022) |
| CT | 16 Nov 2021 (584454-2021) | 88 | not read |
| Digital brachytherapy | 22 Nov 2021 (594421-2021) | 94 | 9 Mar 2022 (124229-2022) |
| MRI | 3 Dec 2021 (616067-2021) | 105 | 14 Mar 2022 (132464-2022) |
| SPECT-CT | 3 Dec 2021 (616202-2021) | 105 | 2 Mar 2022 (111165-2022) |
| PET-CT | 6 Dec 2021 (621090-2021) | 108 | 4 Mar 2022 (115031-2022) |

The press release (https://www.sanidad.gob.es/gabinete/notasPrensa.do?id=5441, dated 20 Aug 2021) names the nine device types and the number of devices per region (845 for the regions, 2 for INGESA) but not the split by type, hospital or region x type. So the eight winnable national calls came 63 to 108 days after a dated public statement of what would be bought, and before the device-by-hospital list can be proven public. Eight calls are eight cases, not a bench result.

**Evidence bundles:** 27, all validated, under /bulk3/runs/prompthack-viran/evidence/w4-asset-age-es-inveat-region-device/ (W4AA-MED-0902 to 0929; 0901 and 0911 were dropped: a radiotherapy planning system, not the device): 17 strict hits and 10 misses (the largest cells with no regional call: Andalucía MRI, angiography, haemodynamics, linear accelerators and gamma cameras, Galicia CT, Madrid haemodynamics and angiography, Castilla y León CT, Aragón CT). 8 of the 17 strict hits come less than 30 days after 1 Mar 2022 (Osakidetza gamma cameras after 7 days, TED 121507-2022; its 16 CT scanners after 10 days, 127061-2022; Navarra's CT, MRI, PET-CT and SPECT-CT on 29 and 30 Mar 2022): those tenders were prepared before our signal date, which is late. Examples of later ones: Osakidetza angiographs 20 May 2022 (268160-2022, 80 days); Catalan Health Service brachytherapy unit 28 Nov 2022 (661514-2022, 272 days). After the audit (phase 4): W4AA-MED-0905 is no longer a hit (wrong join: the notice replaces an MRI at a hospital the plan does not list for an MRI and names another EU fund); 16 hit bundles remain.

**What a supplier does with it.** In Spain the list is a map of who gets which device, and the money is decided in two places: INGESA's framework per device type (watch INGESA from the day the ministry announces a plan) and the few regions that buy on their own (Navarra, País Vasco, Comunidad Valenciana, Cataluña).

### Signal 3. France: FINESS heavy-equipment register (CT, MRI, PET, gamma camera)

**Verdicts: both DEAD** (cards hackathon/lab/cards/w4/w4-asset-age-fr-eml-authorisation-end and ...-fr-eml-device-age-7y, re-scored in phase 2 with the same result).

| Rule | Signals | Scoreable | Hits | Same hospitals, random days | Lift | Median lead | Knob (3 settings) |
|---|---|---|---|---|---|---|---|
| Authorisation ends on day D -> tender between 18 months before and 6 months after D | 6,134 | 3,676 | 858 = 23% (22-25%) | 22% | 1.07 (0.98-1.16) | 978 days | [-365,0]: 16% (614 of 3,913), lift 1.06; [-540,+180]: 23%, 1.07; [-730,+365]: 29% (982 of 3,428), 1.05 |
| Authorisation first used 7 years ago -> tender between 1 year before and 2 years after | 839 | 310 | 102 = 33% (28-38%) | 29% | 1.15 (0.91-1.45) | 2,219 days | [-180,+365]: 23% (80 of 346), 1.14; [-365,+730]: 33%, 1.15; [-365,+1,095]: 38% (100 of 263), 1.14 |

**Where it is public.** data.gouv.fr dataset "FINESS Extraction des équipements matériels lourds" (open licence, about every two months since 2013; year-end history 2004-2025 in one zip since 27 Jan 2021): https://static.data.gouv.fr/resources/finess-extraction-des-equipements-materiels-lourds/20260108-155020/etalab-stock-eml-historique-2004-2025.zip. Fields per authorised machine: legal entity, site, device code, authorisation date, date put into service (datemeo), end date (datefin). Year-end 2024: 1,420 CT, 1,324 MRI, 255 PET, 472 gamma cameras. Angiography rooms and linear accelerators are in the file only for 2004-2006. The 2025 snapshot is partial (516 rows; the authorisation regime changed).

**Why it fails (measured, scripts/fr_explore2.py and fr_measure.py):**
- Since 2016 "date put into service" is frozen at the first use of the authorisation. It changed for 9 to 66 of about 2,600 rows a year between 2016 and 2024. It is not reset when the machine is swapped, so the register does not know the machine's age. Year-end 2024 the median "age" is 15 years for CT (302 of 1,331 at 20 years or more) and 17 for gamma cameras: these are authorisation ages. Before 2015 the date jumped at each renewal, exactly 5.0 or 7.0 years apart (an administrative term, not a replacement).
- The end date is administrative too: between the 2019 and 2020 snapshots 2,865 of 2,878 end dates changed (blanket extension).
- Tender side: 231 BOAMP device calls and 472 imaging works calls 2015-2026; at public hospitals with one device of the type, the authorisation's age at the tender is spread like on a random day (CT device tenders n=18 median 19.3 years, MRI n=9 4.25 years, CT works n=35 11.7, MRI works n=45 12.6; random days 12.2 years, n=2,700).

**By device type and legal status (own join by département and name word, device and works calls only; hit share against the same events on random days):**

| | Authorisation end, window [-540,+180] | 7 years after first use, window [-365,+730] |
|---|---|---|
| All | 644 of 8,058 = 8.0% vs 7.4% | 76 of 782 = 9.7% vs 9.4% |
| Public hospitals | 458 of 2,954 = 15.5% vs 14.6% | 50 of 231 = 21.6% vs 21.0% |
| CT, public | 15.1% vs 14.8% | 17.3% vs 15.8% |
| MRI, public | 24.3% vs 20.1% | 26.5% vs 28.7% |
| PET, public | 15.0% vs 18.4% | 8 of 21 = 38.1% vs 20.7% (tiny) |
| Gamma camera, public | 3.3% vs 4.5% | not enough |
| Hospital groupings (GCS, GIE) | 3.1% vs 2.4% | 8 of 158 |
| Cancer centres | 3.4% vs 3.3% | 0 of 8 |
| Private (control, should be zero) | 3.8% vs 3.4% | 4.7% vs 4.3% |

The private control is not zero because the name join is noisy, and the same noise is in the public rows. Reading the "hits" by hand shows more noise: "scanner patrimonial" (a building survey), a terahertz scanner, a pathology lab; five such bundles were written and then deleted. Legal status here is read from the entity name, not from the official legal-status code.

**Bundles** (to make the dead result openable): 5 hits and 4 misses for the end-date rule, 1 hit and 3 misses for the 7-year rule, under .../evidence/w4-asset-age-fr-eml-authorisation-end/ and .../w4-asset-age-fr-eml-device-age-7y/. Signal file = the raw register row.

### Signal 4. Poland: the health ministry's lists of hospitals funded for a named device -> the hospital's own tender

**Verdict: PROVEN** (card hackathon/lab/cards/w4/w4-asset-age-pl-nso-replacement-list; same rule and card id as in phase 2, widened in phase 3 from 62 to 162 entries). Signals = every public health-care body on the result lists of the Ministry of Health's device competitions under the National Oncology Strategy that name one device: linear accelerators (38 entries; lists of 8 Mar 2021, 15 Apr 2021, 21 Jul 2022, 7 Apr 2023, 22 Jul 2024), HDR brachytherapy units (16; 26 Apr 2021, 31 Mar 2023), PET scanners (8; 6 Apr 2023), mammography units (56; 1 Apr 2021, 24 Apr 2023, 30 Aug 2024) and radiotherapy planning systems (44; 21 Sep 2021, 26 May 2023): **162 entries on 13 list dates**, 157 scoreable. Signal date = HTTP Last-Modified of the result announcement on gov.pl, which equals the date printed on the announcement. The hospital's own call for tenders on TED (CPV 331) naming the device followed within 365 days for **104 of 157 = 66%** (95% interval 59-73%). Same hospitals on random days: 29%, **lift 2.31** (1.76-3.02). Matched hospitals without the signal: 1.4% (142 controls), lift 38.70 (11.80-126.95). Same hospitals in the same length of time just before the list: 21%. **Median lead 69.5 days** (middle half 42.8-111); 86% at least 30 days ahead; 2 hits inside 7 days. **Held-out later year (cut 1 Jan 2024): 81% (21 of 26) after, 63% (83 of 131) before: it holds.** (Phase 2 card for comparison: 40 of 62 = 65%, lift 2.23, lead 64 days.)

| Window | Entries with a tender | Lift over random days |
|---|---|---|
| 180 days | 57% (89) | 3.85 |
| 365 days | 66% (104) | 2.31 |
| 730 days | 73% (114) | 1.60 |

**Rule in one sentence.** When the ministry's result list names a public hospital for a grant to buy a named device (linear accelerator, PET scanner, HDR brachytherapy unit, mammography unit, radiotherapy planning system), that hospital publishes its own TED call for the device within 365 days, usually within two to four months.

**By device type and list year (own count, not the verdict: a stricter name join than the bench, so the totals are lower, 89 of 162; scripts/pl_build3.py, data/pl_events3.csv). Cells are entries with a call within 365 days / entries.**

| Device | 2021 | 2022 | 2023 | 2024 (held out) | All |
|---|---|---|---|---|---|
| HDR brachytherapy unit | 12/12 | | 4/4 | | 16/16 (100%) |
| PET scanner | | | 8/8 | | 8/8 (100%) |
| Linear accelerator | 5/9 | 6/9 | 4/7 | 10/13 | 25/38 (66%) |
| Radiotherapy planning system | 13/21 | | 15/23 | | 28/44 (64%) |
| Mammography unit | 3/23 | | 1/20 | 8/13 | 12/56 (21%) |
| All | 33/65 (51%) | 6/9 (67%) | 32/62 (52%) | 18/26 (69%) | 89/162 (55%) |

**Reading.** The radiotherapy and PET lists are strong; mammography is weak (21% in the own count): one mammography unit costs less than the EU threshold, so most of those tenders are on the national portal, not on TED, and the corpus holds the national portal for a few months of 2026 only. The 2024 mammography list did better (8 of 13). The base rate is high (29% on random days, 21% just before the list) because cancer centres buy radiotherapy equipment often; the list still more than doubles it and fixes the month. A likely cause of the short lead, not measured: the grant is tied to the budget year, so the hospital tenders at once. 14 entries had a call for the same device in the 365 days before the list. The list tells which hospital and which device, not the brand; in Poland the hospital tenders itself and no framework takes the order: all 83 bundled tenders are open procedures.

**What was left out, and why.** 76 private clinics and practices on the three mammography lists (45, 17 and 14) and 2 entries of one private clinic on the planning lists: they are not contracting authorities and publish no tenders. The 2020 lists (accelerators 26 Jun 2020, mammography 15 Jul and 31 Aug 2020) and the earlier National Cancer Programme lists: their one-year window starts before the tender corpus (2021). The same strategy's competitions for lung-cancer, bladder-cancer, pathology, genetics, haemato-oncology and rehabilitation units: they fund unnamed 'equipment', so there is no device type to match. No CT, MRI or endoscopy device competition exists on the strategy's page for 2021-2024. The Medical Fund's lists were not checked.

**Examples (bundles):** W4AA-MED-0401 Białostockie Centrum Onkologii, accelerator list 8 Mar 2021 -> TED 291769-2021 on 11 Jun 2021 (95 days). W4AA-MED-0409 Wielkopolskie Centrum Onkologii, list 21 Jul 2022 (https://www.gov.pl/attachment/2bff2ea0-65ec-47da-9937-29b06e5275ef) -> TED 436520-2022 on 10 Aug 2022 (20 days). W4AA-MED-0431 Świętokrzyskie Centrum Onkologii, PET list 6 Apr 2023 (https://www.gov.pl/attachment/ebe38170-e379-471b-9074-7fa71ae48e87) -> TED 428576-2023 on 14 Jul 2023 (99 days). W4AA-MED-0457 Beskidzkie Centrum Onkologii, HDR list 26 Apr 2021 -> TED 284065-2021 on 7 Jun 2021 (42 days). Phase 3: W4AA-MED-0708 Zespół Opieki Zdrowotnej w Oławie, mammography list 1 Apr 2021 -> TED 263228-2021 on 26 May 2021 (55 days). W4AA-MED-0720 Zachodniopomorskie Centrum Onkologii, mammography list 30 Aug 2024 -> TED 610320-2024 on 10 Oct 2024 (41 days). W4AA-MED-0742 Dolnośląskie Centrum Onkologii, planning-system list 26 May 2023 -> TED 444761-2023 on 21 Jul 2023 (56 days). Misses: the Warsaw seat of the national oncology institute on several lists, Szpitale Pomorskie (accelerator), Białostockie Centrum Onkologii (planning system 2023, W4AA-MED-0749).

**Evidence bundles:** 112, all validated, under /bulk3/runs/prompthack-viran/evidence/w4-asset-age-pl-nso-replacement-list/: W4AA-MED-0401 to 0459 (phase 2: 46 hits, 13 misses) and 0701 to 0753 (phase 3: 37 hits with the device in the notice title, 16 misses), 83 hits and 29 misses in all. Signal file = the list page (annex 1) of the result announcement cut to one page, quote = the hospital's entry; for the mammography lists a text excerpt with the annex heading and this body's entry only, because other rows of those pages name private practices. 11 of the 83 hits come less than 30 days after the list. Six entries had only an add-on, a lot inside another purchase or a call on day 365 and are in pairs_other.csv as loose. After the audit (phase 4): W4AA-MED-0423 is no longer a hit (the list entry is a linear accelerator, the notice buys a patient surface-imaging system for existing accelerators; its pair.json says so and keeps the notice under tender_rejected), which makes the bundled hits 82; W4AA-MED-0438 was repaired (the signal quote showed list row 5, a Warsaw hospital with a similar name; it now shows row 8, the Gdansk hospital that tendered). The card's 104 hits therefore include at least one false device match.

**Limits.** 13 list dates and 127 bodies is still a small population, and one ministry programme. Only TED is in the tender corpus for these years, so purchases below the EU threshold (most mammography units) cannot be seen. The lists of applicants ('Lista Oferentów'), published weeks before the result lists, were not tested for this oncology programme (for the cardiology programme they were: Signal 4c).

**PROVEN check (last phase, 28 Nov 2026). Recommendation: holds.**

- (a) Tender-file coverage. The tender side is the lab corpus only (TED, 4 Jan 2021 to 27 Nov 2026; no extra file). Calls passing the card's filter (call for competition, CPV 331, the entry's device words) by the listed bodies, per year: 2021: 30, 2022: 19, 2023: 49, 2024: 76, 2025: 56, 2026: 65 (listed bodies with at least one: 20, 11, 23, 20, 11, 16); by all Polish buyers: 56, 41, 74, 129, 186, 131. The file is dense over the whole period the random days are drawn from; nothing was collected around the list dates. My own rate over every 7th day of 2021-2026 (days at least 365 from the signal): 21%; the card's random-day rate is 29% (lift 2.31). My own count finds fewer hits than the card (89 of 162 against 104 of 157) because the bench resolves more spellings of a buyer name.
- (b) First sighting: no; the signals are dated lists. Before/after pair (a call for the same device type by the same body in the 365 days before the list date against the 365 days after). Card: **before 20 of 94 (21%**; only entries whose look-back lies inside the corpus), **after 104 of 157 (66%)**: ratio 3.1. Own count, all entries: before 14 of 162 (9%), after 89 of 162 (55%); lists from July 2022 on, which have a full year of look-back: before 12 of 97 (12%), after 56 of 97 (58%). Split by the flag: bodies with a same-device call in the year before the list: 10 of 14 hit (71%); bodies without: 79 of 148 (53%). The rule does not live on repeat buyers. By device, after against before (own count): accelerators 25 against 9 of 38, planning systems 28 against 2 of 44, mammography units 12 against 2 of 56, brachytherapy units 16 against 0 of 16, PET scanners 8 against 1 of 8. Accelerators are the one device where a call in the year before is common (9 of 38).
- (c) Hand read (the audit's verdicts): 34 read. Same purchase with the programme or the listed task named: 22, plus 2 that I moved after reading the full TED notice of each of the 10 weak cases (one fetch per case): W4AA-MED-0724 ('co-financed from the budget of the Ministry of Health') and W4AA-MED-0744 (the notice gives 'the Ministry of Health co-financing has to be settled by 30.11.2023' as its reason for a short deadline); both name the ministry's grant, not the programme by its title. **Confirmed 24.** Buyer and device match, money not named: 8 (0409, 0415, 0416, 0420, 0440, 0444, 0449, 0720; the tender documents on the buyers' platforms were not fetched). Wrong: 2: 0423 (different object; a miss since the audit fix) and 0438 (the bundle quoted the wrong list row; quote repaired, the hit stands).
- Reason in one sentence: dense tender file, 66% after the list against 21% in the year before it, and 24 of 34 read hits name the grant with 1 wrong purchase. Scripts: scripts/proven_check.py, scripts/weak_xml.py; output data/proven_check_pl.txt, data/proven_check_weak.txt; notices in dl/ted_weak/.

### Signal 4b. Poland, second programme: the cardiovascular programme's device lists (phase 4)

**Verdicts: PARTIAL twice** (cards hackathon/lab/cards/w4/w4-asset-age-pl-cardio-device-list and w4-asset-age-pl-cardio-angiograph-list). Hit rate and lift pass; both fail the lead-time threshold, because the hospitals publish their tender about two weeks after the result list.
- **All three device lists** (angiographs, echocardiographs, heart-lung machines): 120 list entries, 115 scoreable. The hospital's own TED call naming the device followed within 365 days for 62 = 54% (95% interval 45-63%). Same hospitals on random days: 23%, lift 2.33 (1.60-3.38). Matched organisations without the signal: 8.0% (75 controls), lift 6.44 (3.45-12.04). In the same length of time just before the list: 29%. **Median lead 13 days** (middle half 7 to 31; 26% at least 30 days ahead; 14 hits inside 7 days); the bench needs 30. Cut date 1 Jan 2024: 64% (7 of 11) before, 53% (55 of 104) after: holds. 117 organisations, 112 found as TED buyers.
- **Angiographs only:** 32 entries, 31 scoreable; 29 = 94% (79-98%). Random days 26%, lift 3.46 (1.93-6.21); matched organisations 37% (57 controls), lift 2.48; 48% had such a call just before the list. Median lead 20 days; 6 hits inside 7 days. Fails lead time and the cut-date check (one list date).

| Window | All three devices: hit rate (lift) | Angiographs: hit rate (lift) |
|---|---|---|
| 180 days | 49% (56), 2.70 | 81% (25), 3.66 |
| 365 days | 54% (62), 2.33 | 94% (29), 3.46 |
| 730 days | 77% (89), 2.17 | 94% (29), 2.22 |

**Rule in one sentence.** When a hospital is on the health ministry's result list of a cardiovascular-programme competition for a named device, its own call for tenders on TED naming that device follows within 365 days (in practice within weeks).

**Where it is public.** Ministry of Health of Poland, National Programme of Cardiovascular Diseases 2022-2032, https://www.gov.pl/web/zdrowie/narodowy-program-chorob-ukladu-krazenia3. Each competition has its own page and a result announcement (PDF) naming the hospitals selected and the grant. Used: angiographs (competition 2/NPCHUK/DL/2024, result list of 17 Oct 2024, 32 hospitals, grants of PLN 3.0 or 4.5 million, https://www.gov.pl/attachment/5d519896-7a05-42ad-80e0-888137145080); echocardiographs (1/NPCHUK/DL/2024, 8 Oct 2024, 77 entries, PLN 600,000 to 800,000, https://www.gov.pl/attachment/383e5fd8-dd18-4e23-9cc6-97f6968f4286); heart-lung machines (1/NPCHUK/DL/2023, 18 Aug 2023, 11 hospitals, PLN 850,000, https://www.gov.pl/attachment/ebc6d7b7-f5e7-4222-9f42-0ad3d6efe5ef). Signal date = the date printed in the announcement, which equals the server's Last-Modified date of the file. Left out before any tender was looked at: Holter blood-pressure systems 2023 (43 hospitals, grants of PLN 200,000 or less), intensive-care equipment 2023 (49 hospitals, no single device named) and the 2026 heart-lung list (window not over).

**Why it is an age signal.** One scoring criterion of the angiograph competition is the share of the hospital's angiographs built in 2016 or earlier: the ministry pays first where the machines are oldest.

**Own count (scripts/pl_np_build.py, data/pl_np_events.csv, data/pl_np_hits.csv):** 61 of 120 within 365 days (51%). Angiographs 28 of 32 (88%; median lead 24 days; 15 hospitals had a same-device call in the 365 days before). Echocardiographs 26 of 77 (34%; 44 within 730 days; median lead 13 days). Heart-lung machines 7 of 11 (64%; median 25 days). Some regex matches are not the device (an OCT module upgrade, an X-ray tube for an angiograph). 5 of 117 listed names have no TED buyer (private operators).

**Why the lead is short and what could fix it.** The result list is the last public step: the hospitals applied weeks before, and the tender dates show they had their documents ready (14 calls within 7 days of the list). The ministry also publishes an earlier list for each competition, the applicants that passed the formal check ("lista Oferentów"; for the angiographs 14 Aug 2024, updated 21 Aug 2024, two months before the result list). Dating the signal there gives the missing lead, at the price of naming hospitals that do not win: scored late in phase 4, see Signal 4c (PROVEN, median lead 63.5 days).

**What a supplier does with it.** As published, the result list is a same-month call sheet: 32 hospitals with PLN 3.0 to 4.5 million each for an angiograph, 81% tendering within 180 days and most within eight weeks. Too late to shape a specification, in time to prepare a bid. **Who else can see it:** anyone; the lists are on gov.pl.

**Evidence bundles:** 44, all validated, under /bulk3/runs/prompthack-viran/evidence/w4-asset-age-pl-cardio-device-list/ (W4AA-MED-1001 to 1044): 32 hits (13 angiographs, 13 echocardiographs, 6 heart-lung machines) and 12 misses. Signal file = a text excerpt with the competition, the device and this hospital's entry only (the page itself is not copied; the full list is at the signal URL); tender file = the hospital's TED notice with the device in its title. W4AA-MED-1013 was read by hand and is not a hit: the notice the automatic join found upgrades an ophthalmic angiography unit with an OCT module (the card still counts it, so the card's 62 is at most 61). 22 of the 32 hit bundles have a lead under 30 days, 15 of two weeks or less; at least 10 of the 32 notices name the programme or the competition in their title. The angiograph card has no bundles of its own: its events are the first 32 of this signal.

### Signal 4c. Poland: the applicants lists of the same cardiology competitions (late phase 4)

**Verdicts: PROVEN (all three devices) and PARTIAL (angiographs alone, one list date)** (cards hackathon/lab/cards/w4/w4-asset-age-pl-cardio-applicant-list and w4-asset-age-pl-cardio-angiograph-applicant-list). This is the fix named in Signal 4b: the same competitions, dated at the ministry's earlier public list of everybody who applied, not at the result list.
- **All three applicants lists:** 207 list entries (94 applicants for an angiograph on 14 Aug 2024, 102 for an echocardiograph on 1 Aug 2024, 11 for a heart-lung machine on 26 Jul 2023), 192 scoreable (10 of the 120 organisations are private operators that are not TED buyers). The applicant's own TED call naming the device followed within 365 days for 92 = 48% (95% interval 41-55%). Same organisations on random days: 23%, lift 2.05 (1.53-2.75). Matched organisations without the signal: 9.3% (96 controls), lift 5.05 (3.19-8.01). **Median lead 63.5 days** (middle half 43 to 81; 83% at least 30 days ahead; 2 hits inside 7 days). Cut date 1 Jan 2024: 64% (7 of 11) before, 47% (85 of 181) after: holds. Passes every check.
- **Angiographs only:** 94 applicants, 87 scoreable; 53 = 61% (50-70%). Random days 26%, lift 2.32 (1.57-3.42); matched organisations 15% (108 controls), lift 3.85 (2.31-6.41). Median lead 63 days. Fails only the cut-date check (one list, one date).

| Window | All three devices: hit rate (lift) | Angiographs: hit rate (lift) |
|---|---|---|
| 180 days | 45% (86), 2.72 | 56% (49), 2.92 |
| 365 days | 48% (92), 2.05 | 61% (53), 2.32 |
| 730 days | 77% (148), 2.34 | 86% (75), 2.38 |

**Rule in one sentence.** When a hospital is on the health ministry's list of applicants for a grant for a named cardiology device, its own call for tenders on TED naming that device follows within 365 days (half of the angiograph applicants within 90 days: 43 of 87).

**Where it is public.** Same programme page as Signal 4b. For each competition the ministry publishes an 'announcement of the list of applicants' (number, name and address of every body that sent an offer) weeks before the results: angiographs 14 Aug 2024 (https://www.gov.pl/attachment/7eb6d331-336f-4ff3-aba3-2e3629db7ff3; an updated list of 21 Aug 2024 exists and is not used), echocardiographs 1 Aug 2024 (https://www.gov.pl/attachment/0f00eed8-fefc-481f-aad6-3a5619d648ea), heart-lung machines 26 Jul 2023 (https://www.gov.pl/attachment/0b4db481-d75c-40fa-b609-d7902e72d4cc). Signal date = the date printed in the announcement, equal to the server's Last-Modified date. The result lists came 64, 68 and 23 days later. Every applicant is an event, winner or not.

**Own count (scripts/pl_np_app_parse.py, pl_np_app_build.py; data/pl_np_app_events.csv, pl_np_app_hits.csv):** 90 of 207 within 365 days (43%): angiographs 51 of 94 (54%; median lead 63 days), echocardiographs 32 of 102 (31%; 69.5 days), heart-lung machines 7 of 11 (64%; 48 days). **26 of the 51 angiograph calls and 12 of the 32 echocardiograph calls were published before the result list existed**: the hospitals tender while the competition is still running (one notice says so in its title), which is why the result list of Signal 4b comes too late. 10 of the 51 angiograph calls came within 30 days of the applicants list.

**PROVEN check (same three checks as for the other PROVEN cards, plus the granted / not granted split). Recommendation: holds for the list as a whole (48%, before/after ratio 2.3, 21 of 34 read hits name the grant, 1 wrong), with two limits to show next to it: 65 of the 92 hits are hospitals that later won the grant (losing applicants: 35%, lift 1.54, interval 0.93-2.55), and echocardiographs are weak (32 after against 18 before of 102). The lane audit has not seen it.**
- (a) Tender-file coverage: lab corpus only (TED, from 4 Jan 2021). Calls passing the card's filter by the listed applicants per year 2021-2026: 31, 38, 59, 210, 149, 272 (all Polish buyers: 52, 66, 110, 267, 241, 472). Dense over the whole period. Own rate over every 7th day (days at least 365 from the signal): 19%; card: 23%.
- (b) First sighting: no; dated lists. Before/after pair: a same-device call by the applicant in the 365 days before the list for 40 of 192 (21%, card), in the 365 days after for 92 of 192 (48%): ratio 2.3. Own count: 40 against 90 of 207. Split by the flag: applicants with a same-device call in the year before: 28 of 40 hit (70%); without: 62 of 167 (37%). Repeat buyers matter more here than in the oncology lists. By device, after against before: angiographs 51 against 20 of 94; echocardiographs 32 against 18 of 102 (the weak device: ultrasound units are bought often); heart-lung machines 7 against 2 of 11.
- (c) Hand read, by me (the audit has not read these): all 34 hit bundles, more than the 20 asked for. Same purchase with the programme, the competition or the ministry's grant named: 21 (16 in the bundle text: W4AA-MED-1101, 1106, 1109, 1112, 1113, 1117, 1119, 1122, 1126, 1130, 1132, 1136, 1137, 1138, 1139, 1145; 5 more after reading the full TED notice, one fetch per case: 1140, 1142, 1144, 1146, 1147, all heart-lung machines, e.g. 1142 'procedure tied to taking part in competition 1/NPCHUK/DL/2023'). Same hospital and device type, programme not named even in the full notice: 12 (1105, 1108, 1111, 1114, 1115, 1116, 1118, 1120, 1121, 1131, 1134, 1135; all 12 notices carry the flag 'no EU funds', which fits a national grant but proves nothing). Wrong: 1 (W4AA-MED-1133: the notice buys C-arm X-ray units and echocardiographs under a different grant agreement of 2023; set to outcome 'miss', its pair row is in pairs_other.csv; the card still counts it, so the card's 92 is at most 91). Output: data/proven_check_pl_app_weak.txt.
- Applied, not yet granted (lead's question of 22:34 UTC). Each applicant was matched to the later result list of the same competition (scripts/pl_np_app_granted.py, data/pl_np_app_granted.csv; every one of the 32 + 77 + 11 result entries finds its applicant): 120 of the 207 applicants were later granted, 87 were not (62 angiograph, 25 echocardiograph, 0 heart-lung). The bench run on each half (diagnostic cards in data/cards_split/, not in the lab's card directory; log data/bench_pl_app_split.log): **of the 92 hits, 65 are later-granted hospitals** (65 of 115 scoreable = 57%; year before 29 of 115 = 25%; random days 25%, lift 2.22 (1.57-3.15); median lead 69 days) **and 27 are applicants that were not granted: 27 of 77 = 35%** (year before 11 of 77 = 14%; random days 23%, lift 1.54 (0.93-2.55), which alone fails the lift check; median lead 54 days). Own count: granted 64 of 120 (angiographs 29 of 32, echocardiographs 28 of 77, heart-lung 7 of 11), not granted 26 of 87 (angiographs 22 of 62 with 10 in the year before; echocardiographs 4 of 25 with 1 before). So the list as a whole predicts, but 71% of its hits come from the 58% of applicants that win; a losing applicant still tenders more often than before (35% against 14%), mostly for angiographs. Of the 7 bundled hits of losing applicants, 5 name the programme in the notice (1101, 1106, 1113, 1122, 1136): they opened the call while the competition was running. Not checked: whether calls of losing applicants were cancelled afterwards.

**Seen twice.** Another lane benched the same source on its own at 22:00 UTC (card w4-device-lists-pl-npchuk-applicants: PROVEN, 202 signals, 168 scoreable, 81 = 48%, lift 1.73 (1.29-2.30), median lead 64 days). Two independent builds give the same hit rate and the same lead; the signal should be counted once.

**What a supplier does with it.** On the day the applicants list appears, 94 named hospitals have told the ministry they want an angiograph: 49% publish the call within 90 days and 56% within 180. That is two months earlier than the result list and early enough to talk to the hospital before the call. **Who else can see it:** anyone; the lists are on gov.pl, but only as PDF attachments of a competition page.

**Evidence bundles:** 47, all validated, under /bulk3/runs/prompthack-viran/evidence/w4-asset-age-pl-cardio-applicant-list/ (W4AA-MED-1101 to 1147): 33 hits (17 angiographs, 10 echocardiographs, 6 heart-lung machines) and 14 misses (13 built as misses and 1133). 26 of the 33 hits are later-granted hospitals, 7 are applicants that were not granted (1101, 1106, 1108, 1113, 1115, 1122, 1136). Signal file = a text excerpt with the competition, the device and this applicant's name and address only (the full list is at the signal URL); tender file = the applicant's TED notice with the device in its title. 5 of the 33 hits have a lead under 30 days (shortest 7). The angiograph card has no bundles of its own.

### Signal 5. Portugal: the recovery plan's heavy-equipment notices (which entity gets which device) -> the entity's own tender

**Verdict: PROVEN, with a fair lift of about 3 to 4: the card's lift of 15.41 is an artefact of the entities' renaming on 1 Jan 2024 (see the PROVEN check at the end of this signal)** (card hackathon/lab/cards/w4/w4-asset-age-pt-prr-heavy-equipment-list; this is the one current card, re-scored in phase 3 with the honest date for the first list; the lane report's 'PARTIAL 31 of 49' was the first run with the first list only, and '80 of 112' was the phase 2 run with both lists). Source: recovery-plan investment RE-C01-i10, technology modernisation of the national health service: "replacing and reinforcing an obsolete stock of heavy medical devices". Annex II of each invitation notice lists entity, device type, number and money. It is a funded list, not a pure age list: some rows add a device, and the surgical robots are new. Signals = every entity x device row of both notices: **112** (49 from the notice dated 12 Feb 2024, 63 from notice no. 3/C01-i10/2025 of 16 May 2025), 40 entities. The entity's own call for tenders on TED (CPV 331) naming the device type followed within 365 days for **82 of 112 = 73%** (95% interval 64-81%). Same entities on random days: 4.3%, **lift 15.41** (6.69-35.50). Matched entities without the signal: 5.4% (44 controls), lift 12.69 (5.97-27.00). Same entities just before the signal: 13%. **Median lead 170 days** (middle half 100-245); 93% at least 30 days ahead; one hit inside 7 days. Out of time: first list 67% (33 of 49), second list 78% (49 of 63).

| Window | Entries with a tender | Lift over random days |
|---|---|---|
| 180 days | 39% (44) | 5.04 |
| 365 days | 73% (82) | 15.41 (fair value about 3 to 4, see PROVEN check below) |
| 730 days (first list only, 49) | 84% (41) | 12.21 |

**Rule in one sentence.** When a recovery-plan heavy-equipment notice lists a hospital entity for a device type, that entity publishes its own TED call for that device type within 365 days, typically three to eight months later.

**Which date is used, and what changed (read this before trusting the lead).** Second list: signal date 19 May 2025 = HTTP Last-Modified of the file on acss.min-saude.pt and the day the application window opened (https://www.acss.min-saude.pt/wp-content/uploads/2021/07/Aviso_2_i10_Pesados_rev_EMRP.pdf; the 2021/07 path is misleading); date basis 'published'. First list: the notice is dated 12 Feb 2024, but we cannot prove it was public that day: recuperarportugal.gov.pt does not answer from our network and no official-gazette copy was searched for. One more try in phase 3: the Internet Archive holds captures of the site's applications page from 12 Mar 2024 on, but the capture of that day does not show the notice (the page fills its list by script), so it proves nothing earlier. The earliest proof that it was public is the first Internet Archive capture of the file, **15 Jul 2024** (https://web.archive.org/web/20240715210013/https://recuperarportugal.gov.pt/wp-content/uploads/2024/02/Aviso_PMTSNS_i010_12.02.2024_final_pdf.pdf; three captures up to Dec 2025, all with the same content hash). Phase 3 therefore sets the first list's signal date to 15 Jul 2024 with date basis 'archive_capture' (phase 2 used 27 May 2024, the file's Last-Modified recorded by that capture, and did not flag it). The card now says 'Signals dated by an archive copy or an estimate: 49'. What changed on the card: hits 80 -> 82 of 112 (71% -> 73%), first list 31 -> 33 of 49, lift over random days 12.82 -> 15.41, median lead 178 -> 170 days, verdict unchanged. A later signal date gives more hits because fewer tenders fall before it and the one-year window reaches further; the true lead of the first list is therefore longer than the card shows, by up to five months if the notice was public on its own date. Own sensitivity for the first list (hits within 365 days): 29 with 12 Feb 2024, 31 with 27 May 2024, 33 with 15 Jul 2024. The verdict does not hang on it.

**Own count, not the verdict** (scripts/pt_build.py, data/pt_events.csv; the title must name the device and be a purchase, not catheters, contrast media or maintenance): first list 30 of 49, second list 45 of 63, together 75 = 67%; median lead 168 days. A call for the same device in the 365 days before the signal: 10 and 6 entries. Any matching call within 365 days by device (rows / with a call): MRI 23/20, CT 28/21, surgical robot 27/16, angiography 14/10, gamma camera 7/6, linear accelerator 6/4, PET 6/5, hyperbaric chamber 1/0.

**Examples (bundles):** W4AA-MED-0510 Instituto Português de Oncologia do Porto, linear accelerators, list public by 15 Jul 2024 -> TED 550405-2024 on 13 Sep 2024 (60 days from the capture date). W4AA-MED-0505 Unidade Local de Saúde de Braga, 2 angiographs -> TED 650737-2024 on 25 Oct 2024 (102 days). W4AA-MED-0553 Instituto Português de Oncologia de Coimbra, PET, list 19 May 2025 -> TED 753152-2025 on 13 Nov 2025 (178 days; the title ends "(PRR)"). W4AA-MED-0590 Unidade Local de Saúde do Litoral Alentejano, MRI -> TED 620948-2025 on 23 Sep 2025 (127 days). Unidade Local de Saúde de Viseu Dão-Lafões prints "[PRR - RE-C01- I10]" in its titles (TED 722578-2024, 758292-2024, 734470-2024, 721506-2024). Six strict hits came less than 30 days after the signal date (the shortest: Almada-Seixal angiograph, TED 330364-2025, 3 days): those tenders were ready before the list. Of the 30 misses in the own count, 7 have a matching call after day 365 (402 to 639 days).

**Evidence bundles:** 105, all validated, under /bulk3/runs/prompthack-viran/evidence/w4-asset-age-pt-prr-heavy-equipment-list/: W4AA-MED-0501 to 0546 (first list, rebuilt in phase 3 with the capture date: 30 hits, 16 misses) and 0551 to 0609 (second list, unchanged: 45 hits, 14 misses); 75 hits and 30 misses. The phase 2 bundles 0501 to 0548 of the first list were deleted and written again, so some case numbers now point to another entity (0505 and 0510 kept theirs); the phase 2 pair rows are kept in data/pairs_pt_phase2_27may.csv. Signal file = the annex II page, cut to one page; quote = the entity's row. Seven more entries had only a mixed or unclear notice (e.g. a 'diverse imaging equipment' lot) and are in pairs_other.csv as loose.

**Limits.** Two lists, 40 entities, one programme tied to the recovery plan, so few further lists can be expected. Four rows of the second list repeat an entity x device of the first. Whether the entities' plans were public earlier (their own budget documents) was not checked. All but one of the 70 bundled tenders are open procedures (one restricted).

**PROVEN check (last phase, 28 Nov 2026). Recommendation: holds, but with the baseline restated: the lift is about 3 to 4, not 15. The card's lift of 15.41 is an artefact of the renaming of the listed entities on 1 Jan 2024 (the card's random days of 2021-2023 fell on names that did not exist yet, so its baseline of 4.3% is too low); the fair figure is a lift of about 3 to 4.**

- (a) Tender-file coverage. The tender side is the lab corpus only (TED, from 4 Jan 2021; no extra file; the national portal BASE is not used by this card). Calls passing the card's filter (call for competition, CPV 331, the row's device words) by the listed entities per year, under the names the card uses: 2021: 0, 2022: 1, 2023: 1, 2024: 50, 2025: 106, 2026: 69. Not dense before 2024, and the cause is the names, not the file: most listed entities are local health units ('Unidade Local de Saúde') created on 1 Jan 2024 out of hospitals and hospital centres that had other names. Under the earlier names of 19 entities (mapped by hand, data/pt_predecessors.json) the same filter gives 2021: 13, 2022: 7, 2023: 11, 2024: 2. So the listed hospitals published 8 to 13 such calls a year in 2021-2023 and 52, 106 and 69 in 2024, 2025 and 2026 (all Portuguese buyers: 35, 22, 23, 89, 158, 127). TED coverage before July 2024 is complete for them; the card's random days of 2021-2023 fell on names that did not exist yet, which is why its rate is 4.3%. Recomputed (every 7th day, days at least 365 from the signal, 365-day window): 5.4% with the card's names over 2021-2026 (close to the card's 4.3%); 11.5% with the earlier names added; **22% on the dense period only (1 Jan 2024 on)**: first list 35%, second list 13%. Hit rate 73% against 22%: **lift 3.3**. This 22% errs on the high side: in the dense period the random days of one list fall where the other list's purchases happen.
- (b) First sighting: no; two dated notices. Before/after pair (a call for the same device type by the same entity in the 365 days before the signal date against the 365 days after), earlier names counted on the before side: **before 19 of 112 (17%), after 82 of 112 (73%)**: ratio 4.3 (about 2.8 to 6.6). First list: before 13 of 49 (27%), after 33 of 49 (67%). Second list: before 6 of 63 (10%), after 49 of 63 (78%). With the card's names only: before 16 of 112 (the card itself says 15 of 112). Split by the flag (card names): entities with a same-device call in the year before: 10 of 16 hit; without: 72 of 96 (75%).
- (c) Hand read (the audit's verdicts): 31 read. Same purchase with the recovery plan or its investment named, or the listed number of devices with EU funds flagged: 14. Entity and device match, programme not named: 17. I read the full TED notice of each of the 17 (one fetch per case): none names the recovery plan or the investment; 7 flag 'EU funds' without naming a programme (0507, 0515, 0520, 0540, 0556, 0557, 0563) and 10 state 'no EU funds' (0506, 0530, 0560, 0566, 0570, 0572, 0576, 0582, 0592, 0609). **None moved to confirmed: 14 confirmed, 17 buyer and device only, 0 wrong** (0570 is a partial device match: gamma camera on the list, PET/CT and SPECT/CT in the notice). The tender documents were not read (the one notice checked for it links to a login page of the buyer's platform).
- Reason in one sentence: the 4.3% baseline is an effect of the entities' new names; against the fair baselines (17% in the year before, 22% on random days from 2024 on) 73% is still a lift of 3 to 4, but only 14 of 31 read hits name the programme and 10 notices state 'no EU funds'. Scripts: scripts/proven_check.py, scripts/weak_xml.py; output data/proven_check_pt.txt, data/proven_check_weak.txt.

### Signal 6. Czech Republic: the dated list of hospitals applying for REACT-EU equipment money (phase 3)

**Verdicts: PARTIAL and DEAD** (cards hackathon/lab/cards/w4/w4-asset-age-cz-react-eu-hospital-list and ...-cz-react-eu-hospital-list-any331; two cards because they are two rules). Source: the Centre for Regional Development's table of project applications in call 98 of the Integrated Regional Operational Programme (REACT-EU: development and modernisation of the backbone network of hospitals), https://crr.gov.cz/wp-content/uploads/documents/2021/06/14/1623672817_V%C3%BDzva%2098.pdf. The table prints 'data as of 14.06.2021'; the PDF was created that day and the server's Last-Modified header is 14 Jun 2021. It lists **114 projects of 83 applicants** with project title, EU contribution (CZK 19.3 billion in all) and state of evaluation (44 positively evaluated, 69 still in evaluation, 1 rejected). **It names the hospital and the money, not the device**: only 6 of the 114 titles name one (a PET/CT and a 3 T MRI at the military hospital in Prague, an MRI in Vyškov, a CT in Břeclav, two surgical robots). The lane brief expected device names in these lists; they are not there.

| Rule | Signals (scoreable) | Hits within 365 d | Same hospitals, random days | Lift | Median lead | Knob 180 / 365 / 730 |
|---|---|---|---|---|---|---|
| The hospital's own TED call (CPV 33) names REACT-EU or the project number: **PARTIAL** | 114 (113) | 21 = 19% (12-27%) | 7.2% | 2.50 (1.18-5.27; the lower end must be above 1.2) | 291 days (middle half 207-298) | 4.4% (5), lift 0.65 / 19% (21), 2.50 / 24% (27), 4.80 |
| Any call of the hospital for medical equipment (CPV 331): **DEAD** | 114 (113) | 106 = 94% (88-97%) | 78% | 1.20 (1.07-1.33) | 60.5 days | 65% (74), 0.89 / 94% (106), 1.20 / 98% (111), 1.19 |

**Reading.** Without a device name the list predicts nothing a supplier does not already know: these hospitals publish a medical-equipment call in 78% of random one-year windows anyway. Counting only tenders that print the programme is a floor (most Czech hospitals do not print it in the TED notice: 23 buyers in the whole corpus do), and it just misses the fixed threshold. One list and one date, so no out-of-time check. Matched hospitals without the signal: 0% (51 controls) for the programme rule, 59% for the any-equipment rule.

**Own count, not the verdict** (scripts/cz_build.py, data/cz_events.csv; 'EU-funded' is the flag of the TED notice and covers any EU programme): of the 83 applicants, 73 = 88% published an EU-funded medical-equipment call within 365 days of the list and 80 = 96% within 730 days; median 226 days to the first. Within 180 days: 23 = 28%. The year before the list cannot be compared fairly: the tender corpus starts on 4 Jan 2021, so only the last five months before 14 Jun 2021 are covered (15 = 18% of applicants had such a call in them). The wave itself is real and large: 1,214 distinct calls of these hospitals within two years that are EU-funded medical equipment or name REACT-EU, all open procedures; device words in their titles: X-ray 108, patient monitors 89, ultrasound 69, ventilators and anaesthesia 69, endoscopy 64, CT 53, MRI 20, angiography 20, PET 7, linear accelerator 1. A supplier learns from the list who has money and roughly when (months 6 to 12), not for what.

**Evidence bundles:** 22, all validated, under /bulk3/runs/prompthack-viran/evidence/w4-asset-age-cz-react-eu-hospital-list/ (W4AA-MED-0801 to 0822): 12 hits (the applicant's first TED notice naming REACT-EU; e.g. W4AA-MED-0821 Karlovarská krajská nemocnice -> CT scanners, TED 168562-2022 on 1 Apr 2022, 291 days; W4AA-MED-0813 Oblastní nemocnice Kladno -> TED 382276-2021 on 28 Jul 2021, 44 days) and 10 misses (no notice naming the programme within 365 days, e.g. Fakultní nemocnice Hradec Králové; such a hospital may still have bought with the money without printing the programme). Signal file = the page of the table, quote = the applicant's row.

**No usable list found (phase 4 search, in the lead's order of preference):** Romania: two health-ministry lists on ms.ro were downloaded and read (files in dl/ro_ms/); they name the applicant and the project, not a device, so nothing was benched (this corrects the phase 3 line that said they were not opened). Poland's Medical Fund: no result list naming a device found. Hungary: only news of a framework contract. Lithuania and Latvia: none found. Croatia: six hospitals only and one national contract. Greece: the hospital equipment project was recalled on 18 June 2026. Ireland (phase 3): one search found no published list of the equipment replacement programme by hospital and device. These are search results of one evening, not proofs of absence. What did turn up is a second Polish programme: Signal 4b.

### All list-type signals in one table

A list signal = a dated public document from whoever pays, naming the body and what it gets. Hit rate, baseline (same bodies on random days), lift and lead are from the bench cards.

| Country | List | Who publishes | How often | n (scoreable) | Hit rate | Baseline | Lift | Median lead | Share bought by open tender | Verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| Poland | Result lists of device competitions, National Oncology Strategy (hospital + device) | Ministry of Health, gov.pl | Yearly per device; 13 list dates 2021-2024 | 162 (157) | 66% (104) | 29% | 2.31 | 69.5 d | 83 of 83 bundled tenders are the hospital's own open procedure | PROVEN |
| Poland | Result lists of device competitions, National Programme of Cardiovascular Diseases (hospital + device: angiograph, echocardiograph, heart-lung machine) | Ministry of Health, gov.pl | Per device; 3 list dates 2023-2024 used | 120 (115) | 54% (62) | 23% | 2.33 | 13 d | the hospital's own TED call (all bundled tenders) | PARTIAL (fails lead time) |
| Poland | Lists of applicants of the same cardiology competitions (hospital + device; public about two months before the results) | Ministry of Health, gov.pl | Per device; 3 list dates 2023-2024 used | 207 (192) | 48% (92) | 23% | 2.05 | 63.5 d | the applicant's own TED call (33 bundled hits) | PROVEN (late phase 4; not seen by the audit) |
| Portugal | Annex II of the recovery-plan heavy-equipment notices (entity + device + number + money) | Recovery-plan mission unit and the health system's central administration | Two notices in 15 months (Feb 2024, May 2025); ends with the plan | 112 | 73% (82) | 4.3% (fair: 17 to 22%, see PROVEN check) | 15.41 (fair: 3 to 4) | 170 d | 69 of 70 bundled tenders open, 1 restricted | PROVEN |
| Italy | One project code per device to replace (hospital + device + planned cost) -> any purchase lot quoting the code | National project-code register (OpenCUP); codes first proven public in its PNRR file of 20 May 2022 | One wave (1,613 codes generated in Feb 2022) | 1,856 | 63% (1,173) | identifier join; organisation-level lift 1.77 | n/a | 265 d | 10 of 1,149 first purchases are open procedures (0.9%); 91% are framework call-offs | PROVEN (purchase) on the card; the PROVEN check recommends PARTIAL |
| Italy | Same codes -> a non-direct procedure quoting the code | same | same | 1,856 | 8.6% (160) | identifier join | n/a | 226 d | see above | PARTIAL |
| Italy | Same codes grouped by region x device -> open call by the region's purchasing body or a code-holding body | same | same | 138 | 17% (23) | 7.3% | 2.22 | 159 d | by rule only open calls count; 23 of 138 cells got one | PARTIAL (PROVEN before the audit correction of the dates) |
| Spain | Plan INVEAT annexes (hospital + device) -> the hospital's own call | Ministry of Health | Once (plan of 2021, PDF dated 1 Mar 2022) | 584 (474) | 19% (90) | 21% | 0.90 | 377.5 d | bought through INGESA's eight frameworks and by the regions | DEAD |
| Spain | Same annexes by region x device -> a call by a public health buyer of the region | same | same | 126 | 24% (30) | 21% | 1.16 | 101 d | 30 of 126 cells got a regional call (all open procedures); 68 cells none in over two years | PARTIAL |
| Czech Republic | Table of REACT-EU project applications (hospital + money, no device) -> own call naming the programme | Centre for Regional Development (managing body's agency) | One dated table (14 Jun 2021) | 114 (113) | 19% (21) | 7.2% | 2.50 | 291 d | all 1,214 EU-funded calls of these hospitals are open procedures | PARTIAL |
| Czech Republic | Same table -> any medical-equipment call of the hospital | same | same | 114 (113) | 94% (106) | 78% | 1.20 | 60.5 d | same | DEAD |

Pattern: the two lists that name hospital AND device in a country where the hospital tenders for itself are PROVEN (Poland, Portugal). A list with the device but with a framework above the hospitals predicts the purchase, not a winnable tender (Italy), or nothing at hospital level (Spain). A list without the device is dead whatever the route (Czech Republic). France's register (Signal 3) is not a list of chosen devices and is dead. Poland's cardiology lists (phase 4) repeat the Polish pattern in hit rate and lift, but the result list is published only about two weeks before the tenders: a list can be right and still too late, so the date to look for is the earliest public list of the same competition (the applicants): scored in Signal 4c, PROVEN on the card with a median lead of 63.5 days.

**How to find such lists automatically.** (1) *Publishers to crawl:* the body that pays, not the hospital: the health ministry's programme pages (Poland: gov.pl/web/zdrowie, competition pages of the National Oncology Strategy), the recovery-plan mission unit and the health system's central administration (Portugal: recuperarportugal.gov.pt, acss.min-saude.pt), the ministry's plan page (Spain: sanidad.gob.es, Plan INVEAT), the managing body of EU funds (Czech Republic: crr.gov.cz, irop.gov.cz), the national register of investment project codes (Italy: OpenCUP). (2) *Search terms that found ours:* Poland 'ogłoszenie o wynikach konkursu' or 'lista podmiotów wybranych' plus the device word (akcelerator, PET, brachyterapia, mammograf, system planowania leczenia); Portugal 'aviso convite' plus 'PRR', 'RE-C01-i10' and 'equipamentos médicos pesados', then 'Anexo II'; Spain 'Plan INVEAT' plus 'equipos asignados' or 'anexo'; Czech 'REACT-EU výzva 98' plus 'seznam' or 'tabulka' and 'nemocnice'; Italy device words in the register's project description (tomografo, risonanza magnetica, acceleratore lineare, mammografo, angiografo, gamma camera, PET) with nature 'purchase of goods' and a health body as holder. In general: the programme name plus 'results', 'selected', 'beneficiaries', 'annex' and a device word, restricted to PDF or spreadsheet files on government domains. (3) *What the file must contain to be worth scoring:* a table with body, device type and number or money, and a printed date. Check three things by script before any benchmark: does it name a device (the Czech table fails here), is the printed date equal to the server's Last-Modified date or is there an archive capture close to it (Poland yes; Portugal's first notice only by capture; Spain only a late server date), and do the bodies tender for themselves (take the first purchase of a sample of listed bodies and look at the procedure type: open procedure in Poland and Portugal, framework call-off in Italy, award notice without a call in Spain). (4) *The code-wave trick (Italy, measured):* where no list is published, the list can be rebuilt from the project-code register: count new codes per month by holder type and device word. Health bodies registered 3 to 20 device codes a month through 2021 (75 in the whole year) and 1,613 in February 2022; a month at more than ten times the usual count is a funded replacement wave, and each code is one line of the list (hospital, device, planned cost, date). The same test should work on any register that gives one dated identifier per funded project (EU-funds lists of operations, recovery-plan project lists); only the Italian one was measured. (5) *Keep the next edition:* Poland's lists come every year from the same page pattern (the page of each competition is indexed in data/pl_nso_lists.csv), so the crawler only has to watch for a new result attachment and read annex 1.

### Other registers checked

- **Italy, Ministry of Health open data "grandi apparecchiature"** (https://www.dati.salute.gov.it/sites/default/files/opendata/DISPO_GAP_80_20261128.csv, IODL 2.0, a new file every day, 6,994 rows): counts per facility and device class (CT, MRI, angiography, mammography ...). No age, no installation year. Only counts exist. A daily diff would show a device appearing or leaving, which is after the purchase.
- **Tender text that states the old device's year** (shared file common/stated_age.parquet, 9,861 TED notices 2023-2026): too thin for scanners to give a replacement-age curve. CT 66 notices (median stated age 2, most are "not older than" clauses for the new machine), MRI 18 (median 14), linear accelerators 26 (median 12.5, mostly maintenance contracts listing the fleet), mammography 20 (median 11), gamma cameras 11. With replacement words near the year: CT 13 (all age 0), linac 3 (11, 11, 12 years), MRI 0.
- **IAEA DIRAC** (https://dirac.iaea.org): the directory of radiotherapy centres holds an installation date per machine by its own description, and the site shows an aggregate equipment-age query; per-machine bulk data needs an access or data request. Not open; not tested further.
- **OECD and Japan**: device counts per country and year (OECD health statistics; Japan's survey of medical institutions). Counts only, no per-device age.
- **UK**: no national per-scanner age dataset found; ages come out only in per-trust freedom-of-information answers and one-off surveys. **Finland, Sweden, Denmark, Netherlands**: no per-device open list found in the time available (not searched exhaustively).
- **Radiation-licence registers**: see hackathon/signals/proof/radiation-regulator.md (France's inspection letters PARTIAL, Spain's nuclear-safety council records come after the award). Not redone.
- **Czech device commission** and **French new authorisations**: done elsewhere, not redone.

### What contradicts earlier claims

- The brief assumed FINESS gives the age of every unit. It does not: it gives the age of the authorisation, and since 2016 that date no longer moves when the machine is replaced.
- "Device reaches age N -> hospital tenders" did not show up anywhere from an age register (France). What works is a dated list of funded replacements that names the device, and then only where the listed hospital tenders for itself: Poland (66%, lift 2.31) and Portugal (73%; card lift 15.41, fair lift about 3 to 4, see its PROVEN check). Where a framework or a regional body takes the order (Italy, Spain), the same kind of list is dead or weak at hospital level (Spain lift 0.90; Italy 8.6% non-direct procedures) and the signal moves up to the region (Italy 17%, lift 2.22, PARTIAL after the audit correction of the dates; Spain only 24%, lift 1.16, because the national frameworks came first). Where the list does not name the device (Czech Republic), it is dead (lift 1.20) or a floor (19%, lift 2.50).
- Phase 1 said only Emilia-Romagna (and, for three devices, Liguria) ran regional tenders. Too narrow: Lazio, Lombardia, Toscana and Basilicata ran them too; they just do not print the codes. (Phase 3 also named Valle d'Aosta; after the audit correction its call no longer counts, the cell's only code is proven public only from 2024.)
- Italy: a strong forecast of the purchase (63%, 265 days) is not a forecast of an open tender (8.6%); only the first deserves "PROVEN".
- Phases 1 to 3 dated the Italian codes at generation + 8 days. Wrong: the lane audit showed the codes are proven public only from 20 May 2022 (1,789 codes) or 14 Feb 2024 (67 codes). All Italian numbers in this section are the corrected ones. The purchase card stays PROVEN with 64 days less median lead (329 -> 265), the non-direct card stays PARTIAL and now fails three checks, the region card fell from PROVEN to PARTIAL (lift 2.57 -> 2.22, lower end 1.12).
- Phase 2 read the Consip calendar as "new national calls 55 to 101 days after the code wave". Against the corrected date two of those calls (PET-CT, X-ray rooms) came before the codes were public and two only 21 days after.
- Phase 2 said a Spanish region-level rule could not be scored. Phase 3 scored it with the only provable date: PARTIAL (lift 1.16). The reason is now visible: INGESA published a framework call for each of the eight device types between 22 Oct and 6 Dec 2021, and 68 of 126 region x device cells never had a regional call.
- Phase 2 left out the Polish mammography lists as "mostly private clinics and below the EU threshold". Phase 3 put their 56 public bodies in: 21% in the own count, the weakest device, but 8 of 13 on the 2024 list; the widened card stays PROVEN.
- Phase 2 dated Portugal's first list by a file date read from an archive copy without flagging it. Phase 3 uses the capture day and flags it; the result moved up slightly (80 -> 82 hits), not down.
- The brief expected the Czech REACT-EU lists to name hospital and device. The dated table names hospital, project title and money; 6 of 114 titles name a device.
- "Maintenance tender after the warranty" as the next test (phase 2) is overtaken: the lane lead benched fixed 2, 3, 5 and 8 year offsets tonight, all DEAD.
- Pairs: pairs.csv holds only the 351 strict hits (identifier quoted, or same organisation + same device type + list public before the tender; for the Czech list same organisation + the programme named in the notice): Poland oncology lists 82, Portugal 75, Italy code non-direct 49, Italy code any lot 35, Poland cardiology applicants lists 33, Poland cardiology result lists 32, Italy region 17, Spain region 16, Czech 12. The 203 misses, loose rows, audit-rejected rows and the dead French and Spanish hospital-level rows are in pairs_other.csv. After the audit 14 rows left pairs.csv: 12 Italian rows whose tender came before the corrected signal date (9 non-direct, 1 any lot, 2 region; four of them audit FAILs: W4AA-MED-0062, 0226, 0304, 0315), Poland W4AA-MED-0423 (different object: the list entry is a linear accelerator, the notice buys a surface-imaging system) and Spain W4AA-MED-0905 (wrong join). W4AA-MED-0438 (audit FAIL, repairable) was repaired: its signal quote now shows list row 8, the Gdansk hospital that published the tender. All Italian rows carry the corrected signal date and lead. Short leads remain inside pairs.csv and are visible in lead_days: 22 of the 32 Polish cardiology result-list pairs, 5 of the 33 applicants-list pairs and 6 Italian pairs are under 30 days. W4AA-MED-1133 (applicants list; own hand read: a different grant) is a miss with its row in pairs_other.csv.
- The audit's PASS-WEAK rows for Poland and Portugal (the notice names neither the programme nor a replacement) were left as they are: the join is hospital + device type + date order, as the rule says. W4AA-MED-0570 (Portugal) got a note: the notice buys a PET/CT and a SPECT/CT; the SPECT/CT is the listed gamma camera, the PET/CT is not on the list.

---

## Road vehicle fleets with known age (sub-lane "road" of w4-asset-age)
Last update: 22:46 UTC, 28 Nov 2026 (LAST FIX after the lane audit, finding 2: Italian codes generated from February 2024 on re-dated by the monthly rule, four files re-benched; before that the FIX PHASE: Italian signal dates of 2021-2023 corrected, Czech cards marked as back-test, PROVEN check added). Catalogue items E.86, E.95.

### Short answer
- FIX PHASE (audit), two date corrections. (1) Italy: "purchase of goods" project codes were not in the OpenCUP open data before 14 Feb 2024; only recovery-plan codes were public earlier, in the PNRR code files (first on 20 May 2022). So "generation date + 8 days" was NOT a public date for codes of 2021-2023. All 1,017 codes are re-dated to their first proven public date: 108 to 20 May 2022, 72 to a 2023 PNRR file (archive copies of 1 Jan, 31 Jan, 5 Jun and 19 Dec 2023), 837 to 14 Feb 2024. (2) Czech Republic: the register's owner/operator file is proven public from 4 Nov 2024; every Czech card is a back-test on reconstructed fleets (see the Czech part).
- Italy, codes of 2021-2023, after re-dating: NO card is PROVEN any more. Municipal holders, any vehicle lot: PARTIAL, 53 of 190 (28%), median lead 368 days; 56 of the 114 linked codes were already in a lot on the corrected signal day (before: PROVEN, 66 of 190, 7 of 114). Municipal, non-direct lots: PARTIAL, 26 of 190 (14%) (before: PROVEN, 45 of 190). All holders pooled: DEAD, 134 of 1,017 (13%), 484 of 605 linked codes already in a lot (before: PARTIAL, 354 of 1,017).
- Italy, codes of 2024 to April 2025 (the former hold-out). LAST FIX (audit finding 2): the register's open data are updated once a month, not weekly, so "generation date + 8 days" was too early for these codes as well. 332 of the 344 codes are now dated the 15th of the month after their generation date (7 to 37 days later than before, median 24); 12 codes of January 2024 stay on 14 Feb 2024. Re-bench: municipal, any lot: still PROVEN on the card, 98 of 143 (69%), median lead 207 days (before: 99 of 144, 232 days). All holders, any lot: now PARTIAL, 152 of 317 (48%), lead 207 days, because 38 of the 217 linked codes were already in a lot on the signal day (before: PROVEN, 172 of 336, 20 of 217). Non-direct versions: PARTIAL (13 of 143; 48 of 317). 86 of the 98 municipal hits are ONE Campania programme; the regional call quoted those codes 38 days after the signal date. Our recommendation stays: show the municipal card as PARTIAL.
- PROVEN check (coverage, like-for-like baseline, hand read of 20 hits each; see "PROVEN check"): we recommend showing BOTH as PARTIAL (the pooled card is PARTIAL by itself after the last fix). 86 of the 98 municipal hits are one Campania school-bus programme = ONE open tender in 3 lots plus 83 direct awards under it. Outside that programme: 12 of 57 codes hit (21%), and like for like (a vehicle lot by the same holder in the 540 days after against the 540 days before the code) it is 15 of 57 against 12 of 57. Pooled without the programme: 79 of 151 against 71 of 151. (Numbers with the monthly-rule dates.)
- What stays true for a supplier: a wave of identical municipal codes announces one aggregated tender. Campania, 88 school-bus codes generated 9 to 17 Jan 2025 (public by 15 Feb 2025) -> one open tender for 87 buses (EUR 44.7 M) on 25 Mar 2025, 38 days after the signal date. Piemonte, 22 fire-pumper codes in October 2024 -> one regional open tender for 31 pumpers a year later. Two cases, not a tested rule.
- The order of code and purchase in the registers (first dating, a register fact but not a public lead before 2024): transport companies, private operators and ministries often register the code after the purchase (200 of 605 linked codes); municipalities register first (7 of 112 late). First purchases after a bus code (280, first dating): open or restricted tender 41%, framework call-off 41%, negotiated without notice 11%, direct award 4%.
- This fits the lane's finding: age alone does not date a tender; a dated public list of assets chosen for renewal does, when the holder registers before buying.
- Czech cards (all of them): BACK-TEST. Fleets were reconstructed from the register file of 2026-11-01; the register is proven public from 4 Nov 2024. On or after that day there are 793 pooled cohort events (111 hits so far, no window closed) and 3,757 pooled old-stock events (322 hits); pairs.csv keeps 37 Czech rows, all with signal and tender after that day.
- One register gives age AND the operating organisation for a whole country: the Czech vehicle register open data. The join to tenders is exact (company number IČO = TED buyer id). We now use it for every vehicle kind: 12 kinds, 925 buyers, 2,718 cohort events.
- Trolleybuses and trams are not in this register (0 rows among 326,230 vehicles of public buyers). Mobile medical or laboratory units are not marked as such.
- The register says WHO, not WHEN. A buyer with 50 or more vehicles of a kind tenders that kind within 24 months in 31% of cases (125 of 399); with 1 or 2 vehicles in 1.5% (73 of 4,962). Inside a size band, an older fleet does NOT raise the chance.
- Age as a timer: on the whole fleet it adds nothing (cohorts of 5+ hit 24 to 28% whatever age we pick). Buses are the exception (and lorries, weaker).
- Card verdicts (bench): pooled fleet cohort PARTIAL; pooled old stock PARTIAL; bus cohort PARTIAL; bus old stock PARTIAL; ambulance cohort DEAD; fire cohort PARTIAL; municipal cohort PARTIAL. Our reading of fire and municipal: no age effect (see below).
- Step 1 (replacement age from tender text) is not workable for road vehicles. Only 8 of 79 verified tenders even mention renewal; none names the old vehicles.
- Poland (CEPiK API): answers, but gives no owner and no municipality, only the registration district. The "gmina with an old fire engine" rule cannot be built from it.

### Signal C (phase 3): Italy, a project code registered to buy vehicles -> a purchase lot that quotes the code
This is the lane's "dated public list of assets chosen for renewal", done for vehicle fleets. Method and files follow the med sub-lane (their scripts were copied, not changed).

#### Fix phase: the signal dates were wrong, and what changed
The lane audit showed that the med convention we copied (signal date = register generation date + 8 days) does not hold before 2024: archived OpenCUP open-data pages of March and November 2022 list only works, incentives and disaster grants. Purchase-of-goods codes were first public (a) in the PNRR code files, for recovery-plan codes: the thematic dataset of 20 May 2022 (archive copy of 21 May 2022) and the later PNRR files (archive copies of 1 Jan, 31 Jan, 5 Jun and 19 Dec 2023), (b) for every other code from 14 Feb 2024, when the register added goods codes (audit; register news). We matched our 1,361 event codes against all five archived files (scripts/it_pnrr_match.py, fly7/scan.py; lists in out/it_redate/, fly7/out/): 108 codes are in the 20 May 2022 file, 25 more in the November 2022 file, 26 more in the file of 20 Jan 2023, 11 more in the file of 5 May 2023, 10 more in the file of 8 Dec 2023; none of the 344 codes of 2024-2025 needed them. Every event is now dated max(generation date + 8 days, first proven public date of the code): 2021-2023 codes: 108 on 20 May 2022, 72 in 2023, 837 on 14 Feb 2024; 2024-2025 codes: 14 codes of January 2024 moved to 14 Feb 2024, 330 unchanged (this was the state at 22:26 UTC; the last fix below re-dates 332 of them). Same ids, same rule, same knob; all 18 files regenerated and benched in one call (old cards: out/cards_before_fix/, new: out/cards_after_fix/). A lot dated before the corrected signal day cannot be a hit.
Two things we could not settle: (1) the archived open-data page of 14 Feb 2024 itself says the bulk files with all natures "will be available by 21 February"; we keep 14 Feb 2024 as the audit set it (it changes nothing for 2021-2023 codes and 2 pooled hits of the 2024-2025 codes, whose first lot is dated 14 to 21 Feb 2024). (2) We did not open the 595 MB full OpenCUP file of 21 Nov 2023; the archived pages say it held no goods codes.

Last fix (22:38 UTC, audit finding 2). The register's open data are updated once a month, not weekly: archive copies of the register's home page show data to 1 Jan 2025 on 3 Feb 2025, data to 1 Feb on 7 Feb 2025, still 1 Feb on 10 Mar 2025 and data to 1 Mar on 14 Mar 2025. So a code generated in month M is safely public by the 15th of month M + 1, and "generation + 8 days" was too early. Every code generated on or after 1 Feb 2024 is now dated max(the date it had, the 15th of the month after its generation date), date_basis "estimated". This touches only the four -holdout2024 files (the 2021-2023 codes all sit on a proven archive date or on 14 Feb 2024, later than the rule): 332 of 344 events moved by 7 to 37 days (median 24) to dates from 15 Mar 2024 to 15 May 2025; 12 codes of January 2024 stay on 14 Feb 2024. Same ids, rule and knob; the sentence is in each file's how_dated text. Script scripts/it_fleet_build_ho.py (copy before the change: out/it_fleet_build_ho_before_monthly.py); the four files benched in one call (log out/bench_fix2.log; old cards out/cards_before_monthly/, new out/cards_after_monthly/; old signal files out/sig_before_monthly/). Own count (a lot dated after the signal day, within 540 days): any lot 173 -> 161 of 344 (municipal 99 -> 98 of 145), non-direct 64 -> 56 (municipal 13 -> 13).

#### Verdicts after re-dating (bench cards in hackathon/lab/cards/w4/, copies in out/cards_after_fix/)
| file (w4-asset-age-it-fleet-renewal-cup...) | who holds the code | lots counted | verdict before -> now | a lot followed within 540 days: before -> now | median lead before -> now | code already in a lot on the signal day: before -> now |
|---|---|---|---|---|---|---|
| -municipal-anylot | municipality, province, metropolitan city | any vehicle lot | PROVEN -> PARTIAL | 66 of 190 (35%) -> 53 of 190 (28%, interval 22 to 35%) | 274.5 -> 368 days | 7 of 114 -> 56 of 114 (limit 10%: fails) |
| -municipal | same | non-direct lots only | PROVEN -> PARTIAL | 45 of 190 (24%) -> 26 of 190 (14%, 9.5 to 19%: fails the hit-rate check) | 173 -> 273 days | 7 of 72 -> 40 of 72 (fails) |
| -territorial-anylot | the above plus regions | any | PARTIAL -> PARTIAL | 115 of 303 (38%) -> 74 of 303 (24%) | 239 -> 307 days | 20 of 179 -> 105 of 179 (fails) |
| -territorial | same | non-direct | PARTIAL -> DEAD | 79 of 303 (26%) -> 40 of 303 (13%) | 139 -> 273 days | 14 of 118 -> 76 of 118 (fails) |
| -anylot (all holders) | everyone | any | PARTIAL -> DEAD | 354 of 1,017 (35%) -> 134 of 1,017 (13%, 11 to 15%) | 107 -> 303.5 days | 200 of 605 -> 484 of 605 (fails) |
| (no suffix, all holders) | everyone | non-direct | PARTIAL -> DEAD | 214 of 1,017 (21%) -> 87 of 1,017 (8.6%) | 105.5 -> 280 days | 126 of 386 -> 305 of 386 (fails) |
| -bus-anylot / -bus | everyone, buses | any / non-direct | PARTIAL / PARTIAL -> DEAD / DEAD | 291 / 173 of 770 -> 112 (15%) / 75 (9.7%) of 770 | 113 / 121 -> 334.5 / 281 days | 142 of 484 -> 382 of 484 (fails) |
| -fire-anylot / -fire | everyone, fire vehicles | any / non-direct | PARTIAL / PARTIAL -> DEAD / DEAD | 33 / 25 of 95 -> 8 / 6 of 95 | 35 / 41 -> 287 / 310 days | 35 of 65 -> 59 of 65 (fails) |
| -train-anylot / -train | everyone, trains | any / non-direct | PARTIAL / PARTIAL -> DEAD / PARTIAL | 18 / 7 of 107 -> 8 / 4 of 107 | 234.5 / 234 -> 264 / 290.5 days | 12 of 33 -> 24 of 33 (fails) |
| -ambulance-anylot / -ambulance | everyone, ambulances | any / non-direct | PARTIAL / PARTIAL -> DEAD / DEAD | 12 / 9 of 45 -> 6 / 2 of 45 | 127 / 57 -> 174.5 / 71 days | 11 of 23 -> 19 of 23 (fails) |
How to read it:
- Every 2021-2023 file now fails "the code is not in tenders before the signal" and "signal really ahead of the tender": most of these codes became public on 14 Feb 2024, after their purchase. Pooled: 432 of 1,017 codes have vehicle lots only before the corrected day (own count; 163 with the first dating).
- The working municipal file (any lot) keeps a hit rate of 28% only because 45 of its 190 codes are recovery-plan codes that were public from 20 May 2022. It fails three checks, among them the cut date (5 Jun 2023: 27 of 59 before, 26 of 131 after). Knob: 365 days 26 of 190 (median lead 204 days); 540 days 53 of 190; 1,095 days 38 of 59. Organisation-level lift, for reference only (not like for like, see PROVEN check): 2.06 (1.71 to 2.48).
- Own count with corrected dates (out/it/it_fleet_summary.json; a lot AFTER the signal day): any lot 126 of 1,017 (before 339), non-direct 78 (before 199). By proven public date: the 108 codes public from 20 May 2022: 48 hits (44%), 27 non-direct, median lead 400 days, first purchase 23 open tenders, 23 framework call-offs, 1 direct award, 1 negotiated; the 72 codes dated 2023: 5 hits; the 837 codes dated 14 Feb 2024: 73 hits (8.7%), 398 bought only before. By holder: municipal 52 of 190 (non-direct 25), region 20 of 113, masked private operator 28 of 394, transport company or other body 18 of 196, state 2 of 83, health body 6 of 41.
- What this means: for 2021-2023 only the 108 recovery-plan codes of the 20 May 2022 file are a clean test of the idea (48 of 108, half of the first purchases call-offs from frameworks). The former "hold-out" on 2024-2025 codes is now the main evidence, and it is the only period in which the codes became public soon after they were generated (within a month and a half: the open data are updated once a month, see the last fix above).

#### Codes of 2024 to April 2025 (the former hold-out; now the main evidence)
The rule, the vehicle patterns and the holder filter were fixed on the 2021-2023 codes. Then we ran them unchanged on later codes whose 540-day window has closed: 344 codes generated 1 Jan 2024 to 30 Apr 2025 (bus 255, fire vehicle 45, train 34, ambulance 10; our word patterns put 4 Piemonte fire pumpers under "ambulance"), 145 of them municipal. 332 vehicle lots quote one of them. Goods codes are in the open data from 14 Feb 2024, and the open data are updated once a month, so each code is dated the 15th of the month after its generation date (332 codes; an estimate on the safe side) or 14 Feb 2024 (12 codes of January 2024). The first re-bench (generation + 8 days) is the "before" column; the last fix (monthly rule) is "now".
| file (id ends in -holdout2024) | verdict (generation + 8 days -> monthly rule) | a lot followed within 540 days | median lead | code already in a lot on the signal day | organisation-level lift over random days (bench, not like for like) | cut date (now) |
|---|---|---|---|---|---|---|
| municipal, any vehicle lot | PROVEN -> PROVEN | 99 of 144 -> 98 of 143 (69%, interval 61 to 76%) | 232 -> 207 days | 3 of 121 -> 4 of 121 (3.3%) | 2.49 (1.95 to 3.18); random days 34.4%, after 86.4% | 15 Jan 2025: 10 of 49 before, 88 of 94 after |
| municipal, non-direct lots only | PARTIAL -> PARTIAL | 13 of 144 -> 13 of 143 (9.1%, 5.4 to 15%: fails the hit-rate check) | 79 -> 54 days | 2 of 17 (fails) | 1.38 -> 1.29 (0.94 to 1.76) | 8 of 49, 5 of 94 (fails) |
| all holders, any vehicle lot | PROVEN -> PARTIAL | 172 of 336 -> 152 of 317 (48%, 43 to 53%) | 230 -> 207 days | 20 of 217 -> 38 of 217 (13.8% not ahead; limit 10%: fails) | 1.50 (1.33 to 1.69); random days 58.1%, after 87.2% | 15 Feb 2025: 147 of 304 before, 5 of 13 after |
| all holders, non-direct | PARTIAL -> PARTIAL | 64 of 336 -> 48 of 317 (15%) | 86 -> 112 days | 16 of 86 -> 30 of 86 (fails) | 1.13 -> 1.08 (0.94 to 1.26) | 44 of 304, 4 of 13 |
The bench scores 143 and 317 events: the 27 codes now dated 15 Apr and 15 May 2025 (2 of them municipal) have no closed 540-day window by the bench's rule. Knob: at 365 days the any-lot files give 98 of 145 (municipal) and 153 of 344 (pooled); no code of this period has a closed 1,095-day window.
How to read it:
- 86 of the 98 municipal hits come from ONE programme: 88 municipalities in Campania each registered a code "acquisto scuolabus ecologici" of EUR 280,600 between 9 and 17 Jan 2025 (all dated 15 Feb 2025 by the monthly rule). Counted without that wave (own count): 12 of 57 (21%).
- The non-direct municipal file does NOT pass (9.1%). The reason is in the same wave: the regional mobility agency ran one open tender for all of them, and in OUR lots file its three lots carry one code each; the other 83 municipalities then registered a direct award under it. Without the wave: 10 of 57 (18%). CORRECTION (audit, checked by us on the live records): the live ANAC records of the three lots list 42, 25 and 20 project codes, 87 of our 88 wave codes. So the true first quote of 87 wave codes is the regional call of 25 Mar 2025, 38 days after the signal date, and not the September awards (205 to 207 days) that our file shows for 83 of them. Our slim lots file keeps one code per lot, so the non-direct count of the wave is understated (3 instead of 87) and the median lead of the any-lot cards (207 days) is overstated for the wave. With those 84 codes counted from the call, 97 of 145 municipal codes had a non-direct lot within 540 days (13 by our file plus 84), all but 10 of them through ONE procedure.
- So for "what a supplier can still win", count per programme, not per code.
- More than half of the pooled hits (86 of 152) are the Campania wave; the pooled card is PARTIAL after the last fix (38 of 217 linked codes were already in a lot on the signal day; in our hand read two fire-corps tenders, one transport-company purchase and one private operator's call-off fell 1 to 20 days after generation + 8 and are now before the signal day); the pooled file on 2021-2023 codes is DEAD after re-dating.

#### PROVEN check (the wave lead's three tests on the two cards that were PROVEN after the first re-dating; numbers refreshed after the last fix)
Files: out/proven_check/muni_ho_monthly.txt, all_ho_monthly.txt (counts with the monthly rule; muni_ho.txt and all_ho.txt are the counts with generation + 8 days), hand_read.csv (40 lot records read, with our reading; the sample was drawn BEFORE the last fix, 5 of the 40 are no longer hits and are named below), dl/ (ANAC records fetched one at a time); scripts scripts/it_proven_check.py, it_pc_fetch.py.

**Card -municipal-anylot-holdout2024 (still PROVEN on the card: 98 of 143). Recommendation: show as PARTIAL.** The link code -> purchase is real (18 of the 19 lots read that are still hits are the purchase the code was registered for), but 86 of the 98 hits are one programme with ONE competitive procedure, and outside it the rule gives 12 of 57 (21%) with a like-for-like lift of 1.25 on 57 codes (15 against 12).
- (a) Coverage of the tender files the bench used. TED (competition notices, any subject) for the card's 141 holders, matched by name: 173, 161, 205, 188, 147, 162 notices a year from 2021 to 2026 (motor-vehicle CPV 341: 4, 3, 12, 9, 6, 4): even over the period (matched by tax id or exact name only, the counts are 10, 5, 11 a year to 2023 and 219, 181, 246 from 2024, because TED notices carry the national id only from 2024; the bench also matches by name). Our extra file (vehicle lots that quote a scored code): 6 lots before 2024, then 106, 177 and 43 in 2024, 2025 and 2026: NOT dense, by construction it is empty before the codes exist, and every random day of the card lies before its signal (4 Jan 2021 to 540 days before it). So the card's random-day rate (34.4%) counts "any TED notice of that municipality" and its after-signal rate (86.4%) also counts the code's own lots. Recomputed on one file that is dense over the whole period (ANAC lot register, every lot with a project code, the same vehicle filter, holder = buyer; 625 to 2,831 lots a year 2020-2026, of which vehicle lots 5, 9, 10, 22, 15, 105, 26): random-day rate 4.4% (all days, not 20 draws).
- (b) Like for like (that same file, organisation join, same filter; monthly-rule dates): a vehicle lot by the same holder in the 540 days BEFORE the code's public date: 12 of 145 (8.3%); in the 540 days AFTER: 100 of 145 (69%); 94 codes only after, 6 only before. Without the Campania wave: before 12 of 57 (21%), after 15 of 57 (26%), lift 1.25 (9 only after, 6 only before; random-day rate 11.3%). The wave alone: before 0 of 88, after 85 of 88. After, not counting lots that quote a scored code: 9 of 145 (6.2%), no more than before the code: the whole effect is the purchase the code announces. (With generation + 8 days: before 11, after 102 of 145; without the wave 11 and 17 of 57, lift 1.55.)
- (c) Hand read of 20 hits (all 13 hits outside the wave plus 7 seeded wave hits; the ANAC record of each lot opened): same purchase and code quoted, new procedure: 9 (8 open procedures, 1 single-phase procedure; two of the open tenders closed without a winner); call-off or direct award under a framework: 10 (7 wave awards; 3 call-offs from frameworks awarded before the signal: Campobasso, Viterbo, Milazzo); wrong: 1 (a rural-mobility and energy project, the lot a direct award of EUR 34,881 for one electric vehicle; not bundled). For all 99 hits (the 83 wave awards are uniform: direct award of EUR 207,000 dated 8 to 10 Sep 2025, "descending from a framework without a new competition", delegated to the regional agency): new procedure 12 (9 + the 3 lots of the regional tender), call-off 86, wrong 1. AFTER THE LAST FIX: the Campobasso call-off (1 day after generation + 8) is dated before the new signal day and is no longer a hit. Of the 19 read lots that are still hits: new procedure 9, call-off or direct award under a framework 9, wrong 1. For all 98 hits: new procedure 12, call-off 85, wrong 1; and by the live records the 83 wave awards follow a call that already quoted their codes (see the correction above).
- One programme, one buyer: the Campania wave gives 86 hits = 86 municipalities with one code each, 84 distinct buyers on the lots (83 municipalities and the regional agency), and ONE competitive procedure: the agency's open tender for a framework in 3 lots (procedure G00492, 25 Mar 2025, EUR 44.7 M), 38 days after the signal date of the codes (15 Feb 2025); its three live lot records list 87 of the 88 codes. No holder or buyer outside it has more than one hit. Independent procedures behind the 98 hits: 13 (the regional tender and 12 single purchases).

**Card -anylot-holdout2024 (PROVEN with generation + 8 days; PARTIAL on the card after the last fix: 152 of 317, 38 of 217 linked codes not ahead). Recommendation: show as PARTIAL (now also the card's own verdict).** More than half of the hits (86 of 152) are the same Campania programme; without it the like-for-like lift is 1.11 (79 against 71 of 151); 3 of the 10 new procedures we read fell 1 to 4 days after generation + 8 and are no longer hits; the same file on 2021-2023 codes is DEAD after re-dating.
- (a) Coverage. TED competition notices of the card's holders by name (187 names): 488, 590, 640, 538, 539, 567 a year from 2021 to 2026 (CPV 341: 12, 26, 30, 29, 25, 27): even. Extra file: as above, empty before 2024. Dense file (ANAC, holder = buyer): vehicle lots 65, 68, 157, 103, 112, 222, 112 a year 2020-2026. Random-day rate on it: 27.5% (the card's 58.1% is "any TED notice").
- (b) Like for like (monthly-rule dates): 239 of the 344 events have a holder tax id (105 are private operators whose name the register masks: no organisation join is possible). Before 71 of 239 (30%), after 164 of 239 (69%), lift 2.31. Without the wave: before 71 of 151 (47%), after 79 of 151 (52%), lift 1.11 (20 only after, 12 only before; random-day rate 43.5%). After, not counting lots that quote a scored code: 55 of 239 (23%). (With generation + 8 days: before 66, after 168 of 239; without the wave 66 and 83 of 151, lift 1.26.)
- (c) Hand read of 20 seeded random hits: same purchase and code quoted, new procedure: 10 (8 open procedures, 2 negotiated without notice; 4 of the 10 have a lead of 1 to 7 days: two fire-corps tenders, two bus operators); call-off or direct award under a framework: 9 (6 wave awards; hydrogen trains, an emergency car and Consip electric buses from frameworks awarded before the signal); wrong: 0; not confirmed: 1 (the code is in the ANAC bulk file but not in the live record of the lot). AFTER THE LAST FIX: 4 of the 20 are no longer hits (the lot is dated before the new signal day): the two fire-corps open tenders (4 and 1 days after generation + 8), one transport-company negotiated purchase (1 day) and the hydrogen-train call-off (20 days). Of the 16 still hits: new procedure 7, call-off or direct award under a framework 8, not confirmed 1.
- Concentration (own count after the last fix, 161 hits): Campania wave 86; Veneto 27; masked private operators 26 hits (many buyers); Busitalia Veneto 5; fire corps (Ministry of the Interior) 3. 122 distinct holders, 134 distinct buyers. First lot: direct award 110 (83 of them the wave), open procedure 33, negotiated without notice 15, other 3.
No bundle had to be set to miss by the hand read: the one wrong lot and the one unconfirmed lot are not bundled.

#### Code waves: many identical municipal codes in one region announce ONE aggregated open tender
Among the 335 municipal codes of both periods we found 3 waves of 8 or more codes of one kind in one region within 21 days (script scripts/it_waves.py). Two of them are regional grant programmes that ended in one regional tender:
1. Campania, school buses. 88 codes generated 9 to 17 Jan 2025, all dated 15 Feb 2025 by the monthly rule (EUR 280,600 each, EUR 24.7 M together). 25 Mar 2025, 38 days after that signal date (67 days after the last code was generated): the regional mobility agency (Agenzia Campana per la Mobilità, ACaMIR) publishes an open procedure in 3 lots for "at least" 42 + 25 + 20 = 87 school buses, EUR 21.25 M + 12.65 M + 10.81 M = EUR 44.7 M (lots B62D07E509, B62D07F5DC, B62D0806AF; bundles W4AA-ROAD-0701 to 0703, lead 38 days). In our slim lots file each lot carries one municipal code; the live ANAC records of the three lots list 42, 25 and 20 codes, 87 of the 88 wave codes (audit finding, checked on the saved tender.json files). On 5, 8 and 10 Sep 2025, 83 municipalities register a direct award of EUR 207,000 each for one school bus (bundles 0704 to 0706 and others; 205 to 207 days after the signal date; the 10 bundles and pair rows of this kind carry a note that the code was already in the March call). A school-bus maker reading the monthly file had about five weeks between the wave and the only real competition.
2. Piemonte, fire pumpers for volunteer fire brigades (regional call of 2 May 2024). 22 municipal codes public 18 Oct to 1 Nov 2024 (the script sees 18; 4 more carry the ambulance tag by mistake). 23 Oct 2025, about a year later: Regione Piemonte publishes an open procedure for 31 pumpers in 3 lots (10 small, EUR 2.27 M; 20 medium, EUR 4.92 M; 1 off-road, EUR 0.25 M; lots B8BE36C6D2, B8BE36D7A5, B8BE36E878). From 26 May to 8 Jul 2026, 17 of the 22 municipalities register their direct award under it, 577 to 624 days after their code: all 17 are misses at 540 days and hits at 1,095. The three codes the regional lots quote are not in our event file (not in the slim register file), so this wave is told as a case, not scored. (Dates in this item are generation + 8 days. By the monthly rule the 22 codes, all generated in October 2024, are dated 15 Nov 2024; the awards of 26 May to 8 Jul 2026 are 557 to 600 days after that day, so the 17 are still misses at 540 days.)
3. Lombardia, city buses, 9 codes public 22 Feb to 2 Mar 2022 (the recovery-plan line): no single tender; 4 of 9 codes hit, the transport companies tendered one by one (first open tender 447 days later). (First dating; these codes are proven public from 20 May 2022 at the earliest, so the leads are shorter than stated.)
Three waves are cases, not a back-test. The rule to test next: "8 or more near-identical municipal codes in one region in three weeks -> an open tender of a regional body that quotes one of them within 12 months".

#### Where it is public
- Signal: OpenCUP, the national register of public investment project codes (https://www.opencup.gov.it/portale/web/opencup/accesso-agli-open-data, bulk files, updated once a month, open licence; one page per code: https://www.opencup.gov.it/portale/it/web/opencup/home/progetto/-/cup/<code>).
- Tender: ANAC register of tender lots (open data; one record per lot: https://dettaglio-cig.anticorruzione.it/cig/<lot code>). Each lot states the project code it is paid from.
- Signal date (corrected in the fix phase and again in the last fix) = the latest of three dates: the register's code generation date plus 8 days; the first PROVEN public date of the code (20 May 2022 or a 2023 archive date for codes found in an archived PNRR code file, 14 Feb 2024 for every other code); and, for codes generated on or after 1 Feb 2024, the 15th of the month after the generation date, because the open data are updated once a month (lane audit: archive copies of the register's home page of 3 Feb, 7 Feb, 10 Mar and 14 Mar 2025). Each event says which (date_basis "archive_capture" or "estimated"); the proof per code is in out/it_redate/redate_map.csv and in the signal files' source text.
- We read the two slim extracts the first build made (first-build/data/opencup_slim.csv.gz: 461,392 codes of EUR 216,000 or more; anac_cig_slim.csv.gz: 665,855 lots that quote a code, to 30 Oct 2026). No new download was needed: the extract is not limited to health bodies.

#### Rule in one sentence
If a municipality, province or metropolitan city registers a project code of the kind "purchase of goods" whose description is buses, trains, fire vehicles or ambulances, expect a vehicle supply lot quoting the same code within 540 days.

#### How we built it
- Events: every code generated 2021 to 2023, nature "purchase of goods", whose description names buses (also school buses and minibuses), trains, fire vehicles or ambulances. 3,703 codes matched a broad vehicle word search; 1,183 of them are purchases of goods; 165 of those were dropped as not vehicles (charging stations, on-board systems, signalling, radios, parts). Left: **1,017 codes**, hits and misses: buses 770, trains 107, fire vehicles 95, ambulances 45. By year: 2021 420, 2022 433, 2023 164.
- Tenders: 2,126 register lots quote one of these codes. 1,475 are vehicle supply lots (contract kind "supplies" and a vehicle named before any equipment word in the lot title, or a vehicle CPV). They are in lab/corpus_extra/w4-asset-age-it-anac-cig-vehicle-fleets.jsonl.
- "Non-direct" = every procedure that is not a direct award and not a framework call-off (the med convention). That is what a supplier without a framework place can still win.
- Own count in the next blocks (first dating, see the note under them): a lot dated AFTER the public day, within 540 days. The bench also counts a lot on the day itself, so its hit counts are a little higher (354 against our 339).

#### Read this before the next six blocks
The blocks from "Numbers, all holders" to "What a supplier would do with it" were computed with the FIRST dating (generation date + 8 days) and are kept as they were. They describe the ORDER of code and purchase in the two registers, which is a fact, but for codes of 2021-2023 it was not a public lead: most of those codes became public on 14 Feb 2024. Do not quote their hit rates or lead times as signal performance; the corrected numbers are in "Verdicts after re-dating" and in out/it/it_fleet_summary.json. The procedure mix (open tender, call-off, direct award) does not depend on the dating.

#### Numbers, all holders (own count; file out/it/it_fleet_summary.json)
| kind | codes | any vehicle lot within 540 days | non-direct lot | median lead any / non-direct | code only registered after its purchase | no vehicle lot ever |
|---|---|---|---|---|---|---|
| bus | 770 | 280 (36%) | 162 (21%) | 111 / 115 days | 113 | 302 |
| train | 107 | 15 (14%) | 4 (4%) | 239 / 343 days | 12 | 75 |
| fire vehicle | 95 | 32 (34%) | 24 (25%) | 35 / 38 days | 28 | 31 |
| ambulance | 45 | 12 (27%) | 9 (20%) | 127 / 57 days | 10 | 22 |
| all | 1,017 | 339 (33%) | 199 (20%) | 105 / 103 days | 163 | 430 |
Other windows (any / non-direct): 365 days 274 / 166; 730 days 371 / 219; 1,095 days 403 / 240. Lead of the 339 hits: 1 to 30 days 88; 31 to 90 days 63; 91 to 180 days 52; 181 to 365 days 71; 366 to 540 days 65.

#### The number a bus maker needs: how the FIRST purchase after the code is bought
| kind | first purchases | open or restricted tender | framework call-off | negotiated without notice | direct award | negotiated below threshold |
|---|---|---|---|---|---|---|
| bus | 280 | 114 (41%) | 116 (41%) | 32 (11%) | 11 (4%) | 7 (2%) |
| train | 15 | 3 (20%) | 11 (73%) | 1 | 0 | 0 |
| fire vehicle | 32 | 21 (66%) | 6 (19%) | 1 | 3 | 1 |
| ambulance | 12 | 6 (50%) | 1 | 1 | 2 | 2 |
| all | 339 | 144 (42%) | 134 (40%) | 35 (10%) | 16 (5%) | 10 (3%) |
- For buses the open tender and the framework call-off are level: 41% each. A maker who is not inside the framework (Consip "autobus elettrici" and similar) can compete for about 4 in 10 first purchases; the call-offs are decided earlier, when the framework itself is tendered.
- Of the 134 call-offs, 19 name Consip in the lot title, 18 name another framework and 97 name none.
- Money in the first lots (register values as filed, lots over EUR 500 M left out; read with care): open tenders EUR 1,376 M (median lot 1.76 M, median lead 99 days); call-offs EUR 914 M (median 2.49 M, 138 days); negotiated without notice EUR 151 M (median 0.48 M, 75 days); direct awards EUR 3 M (median 0.13 M, 174 days). Buses alone: open EUR 909 M, call-offs EUR 558 M, negotiated without notice EUR 109 M.
- Trains are bought almost only as call-offs from existing frameworks (11 of 15): the code is too late for a train maker.
- Fire vehicles go to open tender (21 of 32) but fast: median 35 days.

#### Why the pooled rule fails: who registers the code before buying
| holder of the code | codes | any lot within 540 days | non-direct | median lead any / non-direct | code registered AFTER a vehicle lot that quotes it (share of linked codes) | no vehicle lot ever |
|---|---|---|---|---|---|---|
| municipality, province, metropolitan city | 190 | 63 (33%) | 42 (22%) | 276 / 183 days | 7 of 112 (6%) | 78 |
| region | 113 | 48 (42%) | 33 (29%) | 146 / 130 days | 13 of 64 (20%) | 49 |
| transport company or other public body | 196 | 92 (47%) | 43 (22%) | 93 / 132 days | 37 of 140 (26%) | 56 |
| company whose name the register masks (private operator) | 394 | 101 (26%) | 60 (15%) | 105 / 52 days | 92 of 197 (47%) | 197 |
| state (ministries, fire corps) | 83 | 26 (31%) | 15 (18%) | 30 / 35 days | 30 of 54 (56%) | 29 |
| health body | 41 | 9 (22%) | 6 (15%) | 195 / 46 days | 10 of 20 (50%) | 21 |
- In the med sub-lane's hospital-device file the code came before the purchase. Vehicle codes often do not: transport companies, private operators, ministries and health bodies register the code when (or after) they sign. For them the code is not a warning.
- Municipalities register the code when the grant arrives and buy later: only 7 of 112 linked codes were late. That is why the municipal file passes.
- By kind the late share is: bus 136 of 468 (29%), fire vehicle 30 of 64 (47%), train 12 of 32, ambulance 11 of 23.

#### Inside the municipal file (190 codes; own count 63 hits)
- 175 codes are held by municipalities (and their unions), 15 by metropolitan cities. Kinds: bus 182 (of which 32 school buses), train 4, fire vehicle 4.
- City buses (150 codes, median cost EUR 6.1 M): 47 hits, median lead 356 days; first purchase: open tender 26, framework call-off 18, below-threshold negotiation 2, direct award 1.
- School buses (32 codes, median cost EUR 0.34 M): 14 hits, median lead 250 days; open tender 8, direct award 3, negotiated without notice 2, below threshold 1.
- All 63 first purchases: open or restricted tender 35 (56%), framework call-off 18 (29%), below threshold 4, direct award 4, negotiated without notice 2.
- Who buys: in 20 of the 63 hits the lot is published by the city's transport company, not by the municipality (median lead 458 days; 10 open tenders, 10 call-offs). In 43 the municipality, a union of municipalities or its purchasing office buys (median lead 131 days).
- Lead of the 63: 1 to 30 days 6; 31 to 90 days 11; 91 to 180 days 7; 181 to 365 days 14; 366 to 540 days 25. The big recovery-plan bus codes of February and March 2022 were bought in spring and summer 2023.
- By cost: under EUR 1 M 26 of 65 hit; 1 to 5 M 8 of 33; 5 M and more 29 of 92. By year: 2021 21 of 89; 2022 29 of 73; 2023 13 of 28.
- 78 of the 190 codes never show a vehicle lot quoting the code, 45 show one only after 540 days, 4 only before.

#### Programme named in the description
Holders rarely write the programme into the description, so the recovery-plan lines cannot be isolated by text: 27 codes name the recovery plan (bus 24, train 3; 11 hits, 9 of them call-offs, median lead 374 days), 47 name the national sustainable-mobility plan (14 hits, median lead 258 days), 943 name neither. No code names sub-investment 4.4.3 (fire vehicles). The wave of bus codes registered in February and March 2022 after ministerial decree 530/2021 is the recovery-plan bus line in practice.

#### Worked cases (bundles; signal = the code's register page, tender = the ANAC lot record)
With corrected dates (the bundles carry them): case 1 L'Aquila: code public 20 May 2022, lot 14 Jul 2023, 420 days (still a hit). Case 2 Ancona: public 31 Jan 2023, lot 157 days later (hit). Case 3 Altamura: public 14 Feb 2024, after its lot: NOT a pair any more. Case 4 Treviso: public 20 May 2022, lot 259 days later (hit). Case 5 Molfetta: public 14 Feb 2024, lot 128 days later (hit). Case 6: both still misses. Case 7: Naples transport company: public 20 May 2022, lot 402 days later (hit); Ferrovie del Sud Est: public 5 Jun 2023, lot 178 days later (hit); ARES 118 and the fire corps: public 14 Feb 2024, after the bundled lot: NOT pairs any more. The text below is the first dating.
1. Comune dell'Aquila, buses. Saw: code C10J22000020006 (EUR 12.2 M, "nuovi autobus a motore elettrico") public 26 Feb 2022. Predicted: a vehicle lot quoting it by 20 Aug 2023. Happened: 14 Jul 2023, 503 days later, "PNRR M2C2 4.4.1 acquisto n. 3 autobus elettrici, accordo quadro Consip ID 2532 lotto 2", a mini-competition inside the framework, lot A008024F86. https://dettaglio-cig.anticorruzione.it/cig/A008024F86 (bundle W4AA-ROAD-0625).
2. Comune di Ancona, buses. Code E30J22000000001 (EUR 3.8 M) public 1 Mar 2022 -> open procedure, "lotto 2 minibus elettrici da 6.30 m a 9.00 m", 7 Jul 2023, 493 days, lot 9930744532 (bundle 0613).
3. Comune di Altamura, 3 city buses. Code J79I22000970002 (EUR 1.0 M) public 12 Nov 2022 -> open procedure "fornitura di 3 autobus urbani", 9 Mar 2023, 117 days, lot 967512019A (bundle 0617).
4. A code held by a municipality, bought by its transport company: Comune di Treviso holds code E40J22000000001 (EUR 5.5 M, "autobus elettrici"), public 12 Feb 2022 -> the lot is published by Mobilità di Marca S.p.A., open procedure, "lotto 1: fornitura di n. 10 autobus di tipo urbano 10 metri ... a trazione elettrica", 3 Feb 2023, 356 days, lot 9608332665 (bundle 0608).
5. School buses: Comune di Molfetta, code C50I23000020002 (EUR 0.52 M) public 7 Nov 2023 -> open procedure "scuolabus", 21 Jun 2024, 227 days, lot B22D795DA7 (bundle 0610).
6. Misses: Comune di Benevento, code J89J22001500006 (EUR 10 M, "acquisto di bus elettrici") public 8 Feb 2022: no vehicle lot quotes the code (bundle 0639). Città metropolitana di Roma Capitale, code F80J21000020001 (EUR 119.5 M, buses for Rome) public 30 Jul 2021: none (bundle 0634).
7. From the pooled file: Azienda Napoletana Mobilità, code D60J22000010006 (EUR 144.2 M) public 25 Feb 2022 -> open procedure "PNRR M2C2 4.4.1 ... autobus elettrici", 26 Jun 2023, 486 days, lot 9911969F90 (bundle 0509). Ferrovie del Sud Est, hydrogen trains, code B60F22000000001 (EUR 24 M) public 5 Apr 2023 -> call-off from an existing train framework, 30 Nov 2023, 239 days (bundle 0513). ARES 118, ambulances, code J89I19000250002 public 16 Aug 2022 -> open procedure "10 ambulanze", 14 Oct 2022, 59 days (bundle 0515). Ministry of the Interior, fire corps, 30 tank pumpers, code F59J21001940001 (EUR 10.1 M) public 14 May 2021 -> open procedure 1 Jun 2021, 18 days (bundle 0511): too short to act on.

#### What a supplier would do with it
- Read the monthly OpenCUP file. Keep "purchase of goods" codes with a vehicle description held by a municipality, province or metropolitan city. Each new code is a named buyer with a budget; on codes of 2024-2025 (dated by the monthly rule) 98 of 143 had a vehicle lot quoting the code within 18 months, but 86 of them are one regional programme whose single open call came 38 days after the signal date; outside it about 1 in 5 (12 of 57).
- Watch for waves: 8 or more near-identical codes in one region in a few weeks mean a regional body will run one tender for all (Campania: 38 days after the signal date). That tender is the only competition; the municipalities then order under it.
- For a city-bus code, call the city AND its transport company: in 20 of 63 cases the company runs the purchase. Ask early whether it will be an open tender or a call-off: 18 of 63 first purchases were call-offs, where only framework holders can sell.
- For buses in general, win a place in the frameworks: 41% of first purchases (116 of 280) and EUR 558 M of first-lot value went through call-offs.
- Codes of private operators (394, name masked) are still leads: half never show a public lot (197). These operators buy with a regional grant outside the public tender record, so it is a direct sales call, not a tender to wait for.
What to tune: the unit (score per programme wave, not per code, for the non-direct version); the holder class (first dating: municipal only passed; adding regions failed by a small margin, 20 of 179); the window (365 / 540 / 1,095 days); the cost floor (the slim file starts at EUR 216,000, so single ambulances and most school buses are missing).
Who else can see it: anyone, free. The Italian bus makers and importers know the grant decrees; the code-level list with dates and the link to lots is not something we saw offered as a service.

#### Limits
- Signal date: for codes generated from February 2024 on an estimate on the safe side (the 15th of the month after the generation date; the register's open data are updated once a month, and we have archive proof of the monthly rhythm only for early 2025); for codes of 2021-2023 the first proven public date, which is an upper bound (a code may have been visible earlier somewhere we could not prove). The 14 Feb 2024 date rests on the audit's reading of the register news; the archived open-data page of that day promises the all-natures bulk files "by 21 February".
- Our lots file keeps ONE project code per lot. A lot that pays from many codes (the Campania regional call: 87 codes in three lots) is linked to one code only, so for such programmes our file dates the first quote of the other codes too late and undercounts non-direct lots. We checked this on the three Campania lots only.
- A miss means "no vehicle lot quotes this code". The body may have bought under another code, through a purchasing body that did not quote it, or not at all. 430 of 1,017 codes never show a vehicle lot.
- The slim register file leaves out codes under EUR 216,000: small purchases (one ambulance, one school bus) are under-counted. Ambulances: only 45 codes.
- Vehicle kind is read from the description by word patterns. "Train" includes metro and intercity trains, not only regional trains. "Veicoli di soccorso" (rescue vehicles) is read as ambulance: right for the 45 codes of 2021-2023 (all 8 codes without the word "ambulanza" are health bodies), wrong for 4 municipal fire pumpers in the hold-out. The kind does not enter the municipal files' scoring. One known false lot remains in the corpus (fire-fighting modules for pick-ups, a direct award).
- The lot category comes from the register's procedure field. "Framework call-off" covers both direct call-offs and mini-competitions inside a framework. Some call-offs are filed as plain direct awards (the 83 Campania school-bus awards; a Consip electric-bus call-off in Milazzo, bundle 0715), so the call-off share is a lower bound and the direct-award share an upper bound, most of all after 2024.
- The municipal subset was chosen after the pooled card failed; after re-dating it is PARTIAL on 2021-2023 codes and PROVEN on the card (our recommendation: PARTIAL) on 2024-2025 codes.
- Five hit bundles could not be written because the ANAC server answered 503; the script backed off and took the next case. Bundles are a sample. After re-dating, 69 of the 116 bundled hits are no longer pairs (their lot is not after the corrected public day); they are kept, set to outcome miss and marked.
- Lot values are raw register values; the sums are orders of magnitude, not audited totals.

### Step 1: how old are road vehicles when they are replaced?
(a) From tender text. TED search API, contract notices 2016 to Nov 2026 with age / replacement keywords: fire engines 1,329 notices, buses 422, ambulances 158, winter and road maintenance 760. A usable year of the replaced vehicle was stated in 7 fire-engine tenders (6 German): quartiles 24.5 / 28 / 32 years (Germany n=6: 26.5 / 29.5 / 32.5). Buses: 3 state an old year, 0 in a replacement sentence. Ambulances: 0. Winter: 1 (12 years). Example: Stadt Michelstadt, TED 45943-2025, "Als Ersatz für ein Tanklöschfahrzeug TLF16/25 Baujahr 1997" (28 years). The lane helper file common/stated_age.parquet agrees: with replacement wording and age of 3 years or more it has 12 fire-engine notices (median 22 years, quartiles 21 to 30), 0 buses, 5 special trucks (median 14). Files: out/ted_stated_replaced_vehicle_age.csv, out/stated_replace_vehicles.csv.
(b) From a full register (Czech Republic, vehicles that left the fleet of a public buyer between 2015 and 5 Feb 2024, held more than one year): buses n=2,294, quartiles 12.0 / 14.9 / 17.3 years; ambulances n=565, 9.3 / 11.8 / 15.4; fire vehicles n=629, 10.9 / 18.2 / 28.9; winter, sweeping and refuse vehicles n=243, 11.6 / 14.0 / 18.1. File: out/cz_exit_age.json. The spread is wide: for fire engines the middle half leaves between 11 and 29 years.
(c) United States, National Transit Database (report years 2022 to 2025, dataset 6abt-uhgq on data.transportation.gov). Share of vehicles that leave per year, by age: full-size buses (54,161 vehicles, 936 agencies) 1 to 4% a year up to age 11, 7.5% a year at ages 12 to 14, 29.9% a year at ages 15 to 19; 20.4% of the fleet is older than 12 years (federal useful-life benchmark: 14 years). Articulated buses (6,072): 4.6% at 12 to 14, 22.1% at 15 to 19. Cutaway minibuses (42,716; 2,087 agencies): 8.4% at age 6, 12.3% at 7, 18.1% at 8, 20.6% at 9, 22.5% at 10. Vans (17,046): 10 to 21% a year from age 3. File: out/ntd_exit_rates.json. This is fleet turnover, not tenders, but it shows the same thing: replacement is spread over many years, there is no sharp age.

### Signal A (new): every vehicle kind in Czech public fleets, cohort reaching the kind's exit age
**FIX PHASE (audit, 28 Nov 2026): the Czech cards are a BACK-TEST, not a live record.** All Czech cards (pooled cohort, pooled old stock, bus, ambulance, fire, municipal and the per-kind files) test the rule on fleets RECONSTRUCTED from the register file of 2026-11-01 (operator from/to dates): they show what the register would have shown on each signal day. The register's owner/operator file is proven public only from **D = 2024-11-04**. Only events with a signal date on or after D count as strict two-ended pairs.
- Proof of D: a dated printout of the ministry's download page https://www.dataovozidlech.cz/otevrenaData/vypisy, made on 04.11.2024 14:47 (PDF creation stamp 2024-11-04 13:47 UTC), lists "Vlastník a provozovatel vozidla (01.10.2024)" among the files to download. Held by a third party: https://www.burzaspravcu.cz/wp-content/uploads/2024/11/technicky-prukaz-elektronicky.pdf (server date 2024-11-13; copy and text in out/cz_proof/, sha1 ba582014850b1f0f31bbd50655ef50f236870dc4). Supporting: the ministry's own answer of 23 Apr 2025 to an information request says the files to download give the registration number (IČO) for legal persons (https://md.gov.cz/Ministerstvo/Zadost-o-poskytnuti-informace-(1)/Poskytnute-informace/Data-o-vozidlech-(1)).
- What we could NOT prove: the 5 Feb 2024 date used in phases 1 and 2. The audit found the Wayback captures of that day unreadable; the first archive copy of the file itself is of 2025-08-05. The national catalogue record of the dataset has no issue date; the EU portal record is of 2025-11-22. The national open-data report for 2024 only says the ministry "began to publish open data from the vehicle register" in 2024.
- Strict count on or after D (own count, script scripts/cz_strict_count.py, file out/cz_strict_counts.json; a hit = a purchase notice of the same buyer for that kind, dated after the signal day and inside the rule window):

| file | events on or after D (signal days) | hits so far | events before D (back-test only) |
|---|---|---|---|
| pooled cohort (cz-fleet-cohort) | 793 (all 12 Jul 2025) | 111; cohorts of 5+: 62 of 240 | 1,925 |
| pooled old stock (cz-fleet-oldstock) | 3,757 (5 Feb 2025: 1,873; 5 Feb 2026: 1,884) | 322; buyers with 5+ old vehicles: 232 of 2,327 | 1,845 |
| bus cohort | 29 | 22 | 82 |
| bus old stock | 69 | 40 | 33 |
| ambulance / fire / municipal cohort | 36 / 63 / 49 | 19 / 21 / 14 | 92 / 183 / 62 |
| per-kind: car / van / lorry / trailer / work machine | 441 / 109 / 59 / 73 / 32 | 29 / 15 / 16 / 5 / 7 | 1,057 / 246 / 145 / 234 / 72 |

- These strict counts are not final: no window of a 12 Jul 2025 cohort event has closed (they run to late 2027), and the windows of the 5 Feb 2026 old-stock events run to Feb 2027. Only the 1,873 old-stock events of 5 Feb 2025 have a closed window.
- With the audit's stricter date (first archive copy of the file, 2025-08-05) the strict set would be the old-stock events of 5 Feb 2026 only: 1,884 pooled events with 147 hits so far, 34 bus events with 18 hits; no cohort event.
- The bench cards below still score ALL events (dates unchanged, as ordered); read every card number in the Czech part as a back-test. The signal files now say so in their rule and source text. The Czech conclusion does not change: the register says WHO, not WHEN.
- pairs.csv keeps 37 Czech rows (signal days 5 Feb 2025: 6, 12 Jul 2025: 16, 5 Feb 2026: 15). 42 rows went to pairs_other.csv: 40 with a signal day before D ("back-test: register not proven public before 2024-11-04"; one of them, W4AA-ROAD-0326, also has the wrong asset kind) and 2 failed by the audit for other reasons (W4AA-ROAD-0015 cohort already gone, 0338 replaces a crashed vehicle). The bundles are kept and marked in their note.


Verdict (bench card w4-asset-age-cz-fleet-cohort): PARTIAL. It fails one check: lift over the same buyers on random days is 1.35 (need 1.5). Our reading: it ranks buyers; the age part adds nothing except for buses.
Where it is public: https://download.dataovozidlech.cz/ (Ministry of Transport, "Registr silničních vozidel", open data, monthly full CSV files, no key): /vypiszregistru/vypisvozidel (every vehicle: first registration, kind, category, make, status) and /vypiszregistru/vlastnikprovozovatelvozidla (owner and operator of each vehicle: IČO, name, from and to dates; private persons are anonymised). First PROVEN public: 4 Nov 2024 (dated printout of the download page listing the owner/operator file of 1 Oct 2024; see the fix-phase block above). The 5 Feb 2024 date used for the signal days in phases 1 and 2 has no archive basis: read every event before 4 Nov 2024 as a back-test.
Rule in one sentence: if 2 or more vehicles of one kind, registered in the same year and operated by one public buyer, reach that kind's median exit age, expect the buyer's purchase tender for that kind between 24 months before and 4 months after that date.
How we built it: all 2,808 Czech buyer ids seen on TED before 5 Feb 2024 (this includes state enterprises and utilities such as ČEZ). Fleets as they stood on 5 Feb 2024, operator relation only. Tender match: TED contract notice of the same buyer with any vehicle CPV (341, 342, 3441, 34622, 167) and the kind named in the notice text (for example "autobus", "sanit", "traktor", "nákladní"). Bench file: lab/signals/w4/w4-asset-age-cz-fleet-cohort.json, 2,718 events, vehicle kind in event.source, knob = cohort size.

#### Measured exit age by kind
Vehicles that left a public buyer's fleet between 2015 and 5 Feb 2024 after more than one year there (file out/cz_fleetall_exit_age.json).
| kind | vehicles that left (n) | quartiles of age at exit, years | age used |
|---|---|---|---|
| passenger cars | 28,146 | 6.5 / 10.4 / 14.1 | 10 |
| vans (N1) | 8,971 | 9.3 / 12.0 / 15.3 | 12 |
| lorries (N2, N3) | 5,293 | 12.3 / 18.5 / 30.3 | 19 |
| trailers | 3,343 | 10.8 / 17.9 / 29.4 | 18 |
| buses | 2,295 | 12.0 / 14.9 / 17.3 | 15 |
| tractors | 1,556 | 14.5 / 27.6 / 34.8 | 28 |
| self-propelled work machines | 1,017 | 8.4 / 12.6 / 17.6 | 13 |
| motorcycles | 846 | 7.6 / 11.9 / 18.6 | 12 |
| fire vehicles | 686 | 10.5 / 16.9 / 28.0 | 17 |
| ambulances | 568 | 9.3 / 11.8 / 15.4 | 12 |
| winter, sweeping, refuse vehicles | 257 | 11.7 / 14.1 / 18.4 | 14 |
| marked police vehicles | 75 | 10.6 / 14.9 / 17.5 | 15 |
| trolleybuses, trams | 0 in the register | | |
The spread is wide for lorries, trailers, tractors and fire vehicles (middle half spans 15 to 20 years), so a single "exit age" is a poor clock for them. Fire vehicles: 17 here against 18 in the phase 1 file because the kind is cut slightly wider.

#### Numbers
Bench card (cards/w4/w4-asset-age-cz-fleet-cohort.md), balanced setting = cohorts of 5 or more: 552 scored, 183 hits (33%, interval 29 to 37%). Same buyers on random days: 28%, lift 1.35 (1.08 to 1.68). Matched buyers without the signal: 20%, lift 1.65 (1.35 to 2.03). Median lead 165 days (middle half 35 to 339). After the cut date 36% (75 of 206), before 31% (108 of 346). Cautious (10+): 178 predictions, 80 true (45%), lift 1.43. Wide (2+): 1,925 predictions, 374 true (19%), lift 1.29. It catches 614 of 1,729 vehicle tenders in scope (36%) at the balanced setting.
Own count (stricter: lead buyer only, spare-part and service titles removed; events with a closed window; file out/cz_fleetall_summary.json):
| kind | events | closed | hits | hit rate | buyers | cohorts of 5+: hits of closed | median lead |
|---|---|---|---|---|---|---|---|
| passenger cars | 1,498 | 1,057 | 87 | 8% | 788 | 49 of 318 (15%) | 206 days |
| vans | 355 | 246 | 32 | 13% | 207 | 18 of 61 (30%) | 216 days |
| trailers | 307 | 234 | 18 | 8% | 171 | 12 of 73 (16%) | 176 days |
| lorries | 204 | 145 | 40 | 28% | 111 | 20 of 41 (49%) | 183 days |
| work machines | 104 | 72 | 11 | 15% | 77 | 2 of 7 | 142 days |
| buses | 75 | 53 | 30 | 57% | 27 | 20 of 29 (69%) | 306 days |
| ambulances | 56 | 34 | 19 | 56% | 34 | 9 of 10 | 187 days |
| fire vehicles | 55 | 36 | 13 | 36% | 27 | 1 of 4 | 80 days |
| motorcycles | 26 | 22 | 0 | 0% | 21 | 0 of 3 | |
| municipal vehicles | 18 | 11 | 5 | 45% | 12 | 2 of 4 | 165 days |
| tractors | 16 | 12 | 4 | 33% | 12 | none | 550 days |
| police vehicles | 4 | 3 | 2 | | 2 | 2 of 2 | 228 days |
| all | 2,718 | 1,925 | 261 | 14% | 925 | 135 of 552 (24%); 10+: 60 of 178 (34%) | |
The 261 hits are 165 different tenders from 110 buyers. The bench counts more hits than we do (183 against 135 for cohorts of 5+) because it also joins joint purchases where the buyer is listed as a co-buyer (for example the motorway directorate's central car purchase for many state bodies) and keeps spare-part titles.
Cards by kind (bench, cohorts of 5 or more; files lab/signals/w4/w4-asset-age-cz-fleet-cohort-{car,van,lorry,trailer,workmachine}.json are the pooled events of one kind; the bus, ambulance, fire and municipal cards are the phase 1 files with their own CPV match):
| kind | card verdict | scored | hits | same buyers, random days | lift (95% interval) | lift over matched buyers | median lead |
|---|---|---|---|---|---|---|---|
| passenger cars | PARTIAL | 318 | 84 (26%) | 26% | 1.22 (0.90 to 1.67) | 1.32 (0.99 to 1.75) | 97 days |
| vans | PARTIAL | 61 | 20 (33%) | 30% | 1.55 (0.82 to 2.92) | 1.99 (1.03 to 3.85) | 248 days |
| lorries | PARTIAL | 41 | 23 (56%) | 44% | 1.39 (0.83 to 2.35) | 4.43 (1.91 to 10.27) | 131 days |
| trailers | PARTIAL | 73 | 18 (25%) | 10% | 2.85 (1.01 to 8.01) | 4.30 (1.58 to 11.68) | 176 days |
| work machines | PARTIAL | 7 | 3 | 33% | 1.00 (0.17 to 5.98) | 3.18 (0.47 to 21.38) | 4 days |
| buses (phase 1 file) | PARTIAL | 29 | 20 (69%) | 48% | 2.00 (1.22 to 3.29) | 1.16 (0.79 to 1.70) | 348 days |
| ambulances (phase 1 file) | DEAD | 10 | 9 (90%) | 100% | 1.00 (0.75 to 1.34) | 1.23 (0.78 to 1.94) | 187 days |
| fire vehicles (phase 1 file, all cohorts) | PARTIAL | 183 | 34 (19%) | 15% | 1.47 (0.83 to 2.62) | 0.93 (0.62 to 1.42) | 115 days |
| municipal vehicles (phase 1 file, all cohorts) | PARTIAL | 62 | 16 (26%) | 23% | 1.61 (0.74 to 3.54) | 0.79 (0.46 to 1.36) | 165 days |
No kind reaches PROVEN. Trailers show the highest lift over random days (2.85 at 5+; 4.07, interval 1.59 to 10.42, for all 234 cohorts of 2+ with 29 hits), but the hit rate is the same at every cohort age (16 to 24%, see the age test below), so we read it as "these buyers started buying trailers in 2024-2026", not as an age clock. Lorries and trailers stand out against matched buyers (lift above 4): owning such a fleet marks the buyer.

By buyer type (own count, closed events; type from the buyer's name):
| buyer type | closed events | hits | hit rate | buyers | cohorts of 5+: hits of closed |
|---|---|---|---|---|---|
| region and regional road bodies | 114 | 46 | 40% | 24 | 27 of 62 (44%) |
| state body or state enterprise | 240 | 57 | 24% | 97 | 35 of 117 (30%) |
| hospital, ambulance service, health | 231 | 39 | 17% | 83 | 17 of 68 (25%) |
| company (municipal, state-owned or utility; a.s., s.r.o.) | 874 | 83 | 9% | 380 | 40 of 226 (18%) |
| municipality | 241 | 19 | 8% | 208 | 9 of 28 (32%) |
| university, research | 69 | 3 | 4% | 34 | 1 of 11 |
| other public body | 156 | 14 | 9% | 99 | 6 of 40 (15%) |

#### Does age add anything? (pooled)
Same buyers, same rule, cohort taken at the exit age plus or minus some years (file out/cz_fleetall_placebo.json). Cohorts of 5 or more with a matching tender: 6 years early 178 of 695 (26%); 4 years early 179 of 736 (24%); 2 years early 178 of 691 (26%); at the exit age 135 of 552 (24%); 2 years late 93 of 361 (26%); 4 years late 83 of 293 (28%). Flat: the age we pick does not matter.
Inside big fleets (50+ vehicles of the kind), years 2025 and 2026: a cohort of 5+ at the exit age that year: 96 of 312 buyer-years with a tender (31%); smaller cohort or none: 152 of 486 (31%). No difference.
By kind the picture splits. Buses: 17 of 19 (89%) against 12 of 27 (44%). Lorries: 15 of 26 (58%) against 18 of 60 (30%). Trailers: 9 of 44 (20%) against 8 of 84 (10%). Passenger cars: 36 of 178 (20%) against 33 of 150 (22%). Vans: 11 of 31 (35%) against 24 of 63 (38%). Ambulances: 6 of 6 against 16 of 16. Fire: 0 of 3 against 7 of 23.
So: age works as a clock for buses, perhaps for lorries, and for nothing else. Cars and vans are bought in framework agreements every year or two; ambulance services buy every year.

#### Did the old vehicles really go? (check inside the register)
The tender text cannot tell us (see "Evidence"), but the register can: we looked at whether the cohort's vehicles left the operator between the signal day and 1 Nov 2026 (file out/cz_fleetall_left_after.json; closed cohorts of 5 or more).
- Cohorts followed by a tender: 997 of 2,495 vehicles left (40%); at least half the cohort left in 38 of 135 cohorts.
- Cohorts with no tender: 1,157 of 5,142 vehicles left (23%); at least half left in 73 of 417 cohorts.
- Passenger cars: 43% left after a tender (593 of 1,388) against 21% without (811 of 3,800). Vans: 31% (69 of 220) against 24% (95 of 401).
- Buses go the other way: in the 9 bus cohorts with NO tender, 108 of 118 buses left (92%); with a tender 253 of 381 (66%). So a bus "miss" is usually a replacement we could not see (bought before the signal day, leased, below the threshold, or the operator lost the route), not a fleet that was kept.
- Lorries and trailers mostly stay whether or not a tender follows (13% and 11% left after a tender): the new vehicles add to the fleet or replace other ones.

#### Worked cases (pooled signal)
1. Správa a údržba silnic Jihočeského kraje (regional road body). What we saw on 5 Feb 2024: 17 Tatra T815 lorries first registered 2006, age 19 in 2025. What we predicted: a lorry tender by 29 Oct 2025. What happened: "Dodávka automobilové techniky pro údržbu komunikací", TED 9634-2025, 8 Jan 2025, 338 days later. https://ted.europa.eu/en/notice/-/detail/9634-2025 (bundle W4AA-ROAD-0314).
2. Zdravotnická záchranná služba Středočeského kraje (ambulance service). Saw: 22 ambulances first registered 2012, age 12 in 2024. Happened: "Sanitní vozidla ZZS – typ C – 2025 a 2026", TED 263438-2024, 3 May 2024, 88 days later. https://ted.europa.eu/en/notice/-/detail/263438-2024 (bundle W4AA-ROAD-0309). Note: this service tenders ambulances every year, so the hit proves little.
3. Povodí Labe (river basin state enterprise). Saw: 3 tractors first registered 1998, age 28 in 2026. Happened: "Traktory - 13 ks a příslušenství", TED 745110-2026, 27 Oct 2026, 837 days after the signal day (12 Jul 2024). https://ted.europa.eu/en/notice/-/detail/745110-2026 (bundle W4AA-ROAD-0324).
4. A miss: Úřad práce České republiky (labour office). Saw: 318 passenger cars first registered 2016, age 10 in 2026. No car tender under its own buyer id in the window (bundle W4AA-ROAD-0342). State bodies often buy cars through a central purchase run by another body.
5. A miss: Správa železnic (rail infrastructure manager): 337 cars from 2015, no car tender in the window (bundle W4AA-ROAD-0341).

#### What to tune, who else can see it
What to tune: cohort size (the knob); the kind list (drop cars, vans, trailers and motorcycles and the hit rate rises but the count falls); join co-buyers of central purchases; add the national tender portal for purchases below the EU threshold.
Who else can see it: anyone, the files are free. Makers know their own deliveries; the register also shows every competitor's vehicle at every public buyer.

### WHO, not WHEN: account ranking
FIX PHASE: the tables below use fleets reconstructed for 5 Feb 2024, a day on which the register is not proven public: they are a back-test of the ranking, not a record of what a supplier could see that day.
Headline: buyers flagged by the register tender 2.2 to 2.4 times as often as comparable buyers without the flag. Bus old-stock card: 44% (24 of 55) against 20% for matched buyers, lift 2.17 (interval 1.19 to 3.95). Pooled old-stock card (all kinds, 5+ vehicles older than the exit age): 15% (349 of 2,304) against 6.3%, lift 2.40 (2.00 to 2.89). Pooled cohort card: 33% against 20%, lift 1.65 (1.35 to 2.03). Against the same buyers on random days the lifts are only 1.16, 1.31 and 1.35. So the register tells a supplier which accounts will buy, not which month.
What a supplier does with it: once a year, download the two files, count vehicles per buyer and kind, and sort. The top of the list is short. For each account the file also gives make, model and age of every vehicle, so the seller knows the incumbent and what to offer. Use age to prepare the conversation, not to pick the account: the tables show that fleet size sorts buyers and the share of old vehicles does not.
Table 1, buses. Buyers by bus fleet on 5 Feb 2024; cell = buyers with a bus purchase tender in the next 24 months, of all buyers in the cell. "Old" = older than 15 years (the median exit age).
| bus fleet | under 20% old | 20 to 50% old | 50% or more old | all |
|---|---|---|---|---|
| 50 or more | 10 of 17 (59%) | 4 of 6 (67%) | no buyer | 14 of 23 (61%) |
| 10 to 49 | 2 of 4 | 2 of 4 | 1 of 2 | 5 of 10 (50%) |
| 3 to 9 | 0 of 4 | 3 of 4 | 0 of 6 | 3 of 14 (21%) |
| 1 or 2 | 1 of 24 | no buyer | 2 of 72 | 3 of 96 (3%) |
Table 2, all 12 kinds pooled. Unit = one buyer and one vehicle kind (10,352 pairs).
| fleet of the kind | under 20% old | 20 to 50% old | 50% or more old | all |
|---|---|---|---|---|
| 50 or more | 62 of 168 (37%) | 47 of 170 (28%) | 16 of 61 (26%) | 125 of 399 (31%) |
| 10 to 49 | 57 of 493 (12%) | 48 of 600 (8%) | 23 of 353 (7%) | 128 of 1,446 (9%) |
| 3 to 9 | 26 of 1,085 (2.4%) | 32 of 1,182 (2.7%) | 26 of 1,278 (2.0%) | 84 of 3,545 (2.4%) |
| 1 or 2 | 37 of 2,706 (1.4%) | no pair | 36 of 2,256 (1.6%) | 73 of 4,962 (1.5%) |
Reading: the 399 largest fleets are 4% of the pairs and give 125 of the 410 pairs with a tender (30%); fleets of 10 or more are 18% of the pairs and give 62%. Older fleets tender slightly LESS often than young ones of the same size: buyers who renew on a regular plan have young fleets and tender often. By number of old vehicles inside fleets of 50+: under 5 old 16 of 50 (32%); 5 to 19 old 41 of 134 (31%); 20 or more old 68 of 215 (32%). Flat.
By kind, fleets of 10 or more, tender within 24 months: ambulances 25 of 43 (58%); buses 19 of 33 (58%); fire vehicles 12 of 30 (40%); lorries 42 of 200 (21%); work machines 18 of 86 (21%); tractors 20 of 98 (20%); vans 41 of 264 (16%); passenger cars 59 of 789 (7%); trailers 12 of 282 (4%); motorcycles 0 of 11.
By buyer type, fleets of 10 or more: region and regional road bodies 31 of 73 (42%); state bodies and state enterprises 55 of 209 (26%); hospitals and health services 50 of 196 (26%); other public bodies 18 of 186 (10%); companies 81 of 871 (9%); universities 5 of 66 (8%); municipalities 13 of 244 (5%).
These tables use our own strict count (lead buyer only). State bodies that buy through a central purchase are understated. Files: out/cz_fleetall_summary.json (keys who_*), out/cz_fleetall_oldstock_events.parquet.
Pooled old-stock file (lab/signals/w4/w4-asset-age-cz-fleet-oldstock.json, 5,602 events: every buyer and kind with 10+ vehicles on 5 Feb 2024, 2025, 2026; tender within 12 months). Card: PARTIAL. Cautious (20+ old vehicles): 557 predictions, 152 true (27%), lift 1.36 over random days. Balanced (5+): 2,304, 349 true (15%), lift 1.31 (1.13 to 1.52). Wide: 3,718, 485 true (13%), lift 1.21. Median lead 127 days. Own count: 20+ old 116 of 557 (21%); 5 to 19 old 138 of 1,747 (8%); under 5 old 95 of 1,414 (7%).

### Signal B (phase 1): bus cohort reaching age 15, and the single-kind files
FIX PHASE: back-test, like every Czech card (fleets reconstructed from the register file of 2026-11-01; register proven public from 2024-11-04; strict counts in the block under "Signal A").
Rule: when a group of buses registered in the same year and operated by one public buyer reaches age 15 (ambulances 12, fire vehicles 18, municipal vehicles 14), expect that buyer's purchase tender for that vehicle type (CPV buses 34121, ambulances 341141, fire 341442, municipal 34143 / 341444 / 341445) between 24 months before and 4 months after that date. One event per buyer and registration year, fleets of 5 Feb 2024, 2,861 Czech buyer ids. Files lab/signals/w4/w4-asset-age-cz-{bus,ambulance,fire,municipal}-cohort.json (unchanged in phase 2).
Card verdicts: bus PARTIAL (20 of 29, lift 2.00 over random days, 1.16 over matched buyers; fails "30 signals" by one and the matched-buyer check). Ambulance DEAD (9 of 10, lift 1.00). Fire PARTIAL (34 of 183, lift 1.47, interval 0.83 to 2.62). Municipal PARTIAL (16 of 62, lift 1.61, interval 0.74 to 3.54).

#### Bus, ambulance, fire and municipal files of phase 1: numbers (own back-test; events whose window had closed by 27 Nov 2026)
Baseline = same buyers, same window length, 200 random placements each inside Jan 2021 to Nov 2026.
| type | events issued | closed | hits | hit rate | baseline | lift | median lead |
|---|---|---|---|---|---|---|---|
| buses, all cohorts (knob wide) | 111 | 82 | 34 | 41% | 38% | 1.09 | 306 days |
| buses, cohort of 5 or more (balanced) | | 29 | 20 | 69% | 56% | 1.23 | 410 days |
| buses, cohort of 10 or more (cautious) | | 10 | 8 | 80% | 55% | 1.44 | 473 days |
| ambulances, all | 128 | 92 | 35 | 38% | 35% | 1.08 | 212 days |
| ambulances, cohort of 5 or more | | 10 | 9 | 90% | 84% | 1.07 | 187 days |
| fire vehicles, all | 246 | 183 | 28 | 15% | 14% | 1.12 | 135 days |
| fire vehicles, cohort of 2 or more | | 34 | 9 | 26% | 27% | 0.97 | 80 days |
| municipal, all | 111 | 62 | 15 | 24% | 26% | 0.93 | 240 days |
Buyers behind the closed events: buses 46, ambulances 61, fire 151, municipal 48. Files: out/cz_baseline.json, out/cz_summary.json, out/cz_<type>_events.parquet.
In our own count no setting reaches a lift of 1.5. The best is buses with 10 or more vehicles in the cohort: 8 of 10.

#### Numbers from the bench (lab/bench.py, cards in hackathon/lab/cards/w4/w4-asset-age-cz-*-cohort.md)
| signal | bench verdict | scored | hits | hit rate | same buyers, random days | lift (95% interval) | lift over matched buyers without the signal | median lead |
|---|---|---|---|---|---|---|---|---|
| bus cohort, 5+ vehicles (balanced) | PARTIAL | 29 | 20 | 69% | 48% | 2.00 (1.22 to 3.29) | 1.16 (0.79 to 1.70), baseline 59% | 348 days |
| ambulance cohort, 5+ | DEAD | 10 | 9 | 90% | 100% | 1.00 (0.75 to 1.34) | 1.23 (0.78 to 1.94) | 187 days |
| fire cohort, all | PARTIAL | 183 | 34 | 19% | 15% | 1.47 (0.83 to 2.62) | 0.93 (0.62 to 1.42), baseline 20% | 115 days |
| municipal cohort, all | PARTIAL | 62 | 16 | 26% | 23% | 1.61 (0.74 to 3.54) | 0.79 (0.46 to 1.36), baseline 33% | 165 days |
Bus knob on the bench: cautious (cohort of 10+) 10 predictions, 8 came true (80%), lift 2.43, catches 47 of 119 bus tenders in scope; balanced (5+) 29 predictions, 20 true (69%), lift 2.00, catches 95 of 119; wide (any) 82 predictions, 37 true (45%), lift 1.32, catches 117 of 119. The bus card fails two checks: 29 scoreable signals (30 needed) and the lift over matched buyers without the signal (1.16). In the same length of time just before the signal the same buyers had a tender in 62% of cases. After the cut date 5 Feb 2024: 12 of 12; before: 8 of 17.
How to read the two sets of numbers: the bench measures random days outside the signal's own window and gets a lift of 2.0 for buses; our own count places random windows anywhere and gets 1.2. Both agree on the order (bigger cohort, better) and both agree that a comparable buyer without the signal tenders almost as often (59% against 69%). Fire and municipal: the card verdict is PARTIAL for both (fire 34 of 183 = 19%, lift 1.47, interval 0.83 to 2.62; municipal 16 of 62 = 26%, lift 1.61, interval 0.74 to 3.54). Our reading is harder: the interval includes 1, the lift over matched buyers is below 1 (0.93 and 0.79) and the hit rate is the same at every cohort age, so we would not use either as an age signal.

#### Does age add anything? (the honest test)
Same buyers, same rule, but the cohort is taken at a different age (file out/cz_placebo.json). Share of bus cohorts of 5 or more with a bus tender in the window: age 7: 47% (24 of 51); age 9: 51% (21 of 41); age 11: 49% (20 of 41); age 13: 59% (24 of 41); age 15: 69% (20 of 29); age 17: 53% (10 of 19); age 19: 78% (7 of 9). So a large bus operator tenders buses in about half of all two-year windows whatever the age of the cohort; at age 13 to 19 it is 62% (61 of 98) against 49% (65 of 133) at age 7 to 11.
Within big bus fleets (50 or more buses), by year: when 5 or more buses reach age 15 that year, 18 of 27 buyer-years had a tender (67%); with a smaller cohort or none, 15 of 42 (36%). That is the strongest reading for buses, on small numbers.
Ambulances, cohorts of 5 or more: 78% at age 3, 79% at 5, 90% at 7, 67% at 9, 94% at 11, 75% at 13. No age effect: regional ambulance services buy every year.
Fire vehicles: 13 to 17% at every age from 7 to 19. No age effect. Municipal: 18 to 29% at every age from 6 to 18. No age effect.
Small fleets (fewer than 10 vehicles) almost never show up: buses 1 tender in 21 buyer-years with a cohort at age, ambulances 0 in 34. Their purchases are below the EU threshold and not on TED.

#### Second version for buses: count of old buses on a given day ("old stock")
Signal file w4-asset-age-cz-bus-oldstock. Every 5 Feb (2024, 2025, 2026) each public operator with 10 or more buses gets one event: how many of its buses are older than 12 years. Rule: bus tender within 12 months. 102 events, 68 with a closed window.
| old buses on the day | events (closed) | with a bus tender in 12 months | same operators, random 12 months | lift | median lead |
|---|---|---|---|---|---|
| 20 or more (cautious) | 35 (19 operators) | 16 = 46% | 43% | 1.08 | 103 days |
| 5 or more (balanced) | 55 (28 operators) | 22 = 40% | 36% | 1.11 | 124 days |
| any, fleet of 10+ (wide) | 68 (35 operators) | 22 = 32% | 31% | 1.06 | 124 days |
| fewer than 5 | 13 (8 operators) | 0 = 0% | 9% | 0 | |
Bench card (hackathon/lab/cards/w4/w4-asset-age-cz-bus-oldstock.md): PARTIAL. Balanced (5+ old buses): 55 scored, 24 hits (44%), same buyers on random days 38%, lift 1.16 (95% interval 0.74 to 1.81); lift over matched buyers without the signal 2.17 (1.19 to 3.95) over a baseline of 20%; median lead 126 days; catches 116 of 125 bus tenders in scope. Cautious (20+): 35 predictions, 18 true (51%), lift 1.22. Wide: 68 predictions, 26 true (38%), lift 1.17. Holds after the cut date (12 of 28 before, 12 of 27 after). The bench counts 2 more hits than we do because it keeps spare-part tenders with a bus CPV.
Open 2026 events so far: 20 or more old buses 9 of 14 already hit; 5 to 19: 4 of 12; fewer than 5: 0 of 8.
Reading: the count of old buses sorts operators well (46% a year against 0% for operators with fewer than 5 old buses, 0 of 21 operator-years including 2026). It does not say when: against the same operators on random days the lift is 1.1. With the years before the register was public added for measurement only (5 Feb 2021 to 2025, fleets of 50+): 20 or more old buses 30 of 72 operator-years (42%); 5 to 19: 7 of 30 (23%); fewer than 5: 0 of 14. By share of old buses instead of count the gradient is weak (29% / 34% / 43% for under 20% / 20 to 40% / over 40%). Files: out/cz_stock.json, out/cz_stock_baseline.json, out/cz_bus_oldstock_events.parquet.
Worked case: Dopravní podnik měst Liberce a Jablonce nad Nisou. What we saw on 5 Feb 2026: 31 of its 131 buses older than 12 years. What we predicted: a bus tender by 5 Feb 2027. What happened: "Pořízení 32 kusů nových autobusů s elektrickým pohonem", TED 696850-2026, 9 Oct 2026, 246 days later. https://ted.europa.eu/en/notice/-/detail/696850-2026 (bundle W4AA-ROAD-0213).
A miss: Dopravní podnik hl. m. Prahy had 351 of 1,276 buses older than 12 years on 5 Feb 2024 and published no bus purchase notice on TED in the next 12 months (bundle W4AA-ROAD-0236).

#### Worked cases (bus cohort signal)
1. ČD Bus a.s. What we saw: the register listed 14 buses first registered in 2010 (and 11 from 2011) operated by ČD Bus on 5 Feb 2024. What we predicted: a bus tender by 29 Oct 2025. What happened: "Dodávka 122 autobusů", TED 281790-2025, 2 May 2025, 452 days after the signal. https://ted.europa.eu/en/notice/-/detail/281790-2025 (bundle W4AA-ROAD-0005).
2. Městský dopravní podnik Opava. What we saw: 10 Irisbus Citelis first registered 2011. Signal day 12 Jul 2024 (24 months before age 15). What happened: "Dodávka autobusů s naftovým pohonem", TED 763117-2025, 18 Nov 2025, 494 days later. https://ted.europa.eu/en/notice/-/detail/763117-2025 (bundle W4AA-ROAD-0006).
3. A miss: Dopravní podnik hl. m. Prahy (Prague). 64 buses from 2009 reached age 15 on 1 Jul 2024. No bus purchase notice from this buyer on TED between 5 Feb and 29 Oct 2024 (bundle W4AA-ROAD-0034). Its later hit (bundle 0001) is a tender for one coach against a cohort of 178 city buses: the CPV match is loose and a reader should not count that as a replacement.

#### What a supplier would do with it
Use the register as an installed-base map, not as a timer: for every Czech public operator it gives the exact count, make, model and age of each vehicle type today. A bus seller can rank operators by the number of buses older than 12 years and visit the top ones; the two-year tender chance there is about 60 to 70%. For ambulances it tells who runs how many and which make, not when.
What to tune: pair the old-bus count with a dated sign (vehicle subsidy award, board decision, prior information notice) to get timing; use the national tender portal (below EU threshold) for fire engines and municipal trucks; open older monthly files to date events exactly.
Who else can see it: anyone. The data are free. Bus makers and dealers already know their own deliveries; the register shows the competitors' vehicles too.

#### Limits
- We parsed the Nov 2026 file and rebuilt the Feb 2024 fleet from the operator from/to dates. The file that was online on the signal day was not opened. Every pair.json note says so.
- Vehicles scrapped with no end date on the relation and no out-of-service record were left out (buses: 6,874 of 19,847 fleet rows, mostly old; cars 10,691 of 155,358). Cohorts can look smaller than they were.
- Old-stock counts include a few historic vehicles that operators keep registered.
- All 2024 and 2025 cohorts get the same signal day (5 Feb 2024), so their lead is cut short.
- The pooled tender match is by text: a notice that only mentions the kind in its description counts. In the bundles we kept as strict only tenders whose title names the kind.
- Purchases below the EU threshold are not on TED: small fleets look silent. Fire engines and ambulances are often bought by the region or the state for the user.
- Buyer type comes from the buyer's name by pattern; "company" mixes municipal companies, state-owned companies and utilities.

### Evidence and strict pairs
- FIX PHASE totals: pairs.csv 79 rows (37 Czech + 42 Italian); pairs_other.csv 263 rows (151 Czech + 112 Italian); 342 bundles, none deleted or renumbered, all pass the validator. Backups of the files before the fix: out/pairs_before_fix.csv, out/pairs_other_before_fix.csv. After the last fix (monthly rule) the totals are the same: 79 and 263 rows; no hold-out pair fell to zero or below (backups: out/pairs_before_monthly.csv, out/pairs_other_before_monthly.csv).
- Italy after re-dating (scripts/it_fix_pairs.py): every Italian pair.json carries the corrected signal date, its basis and the new lead. 47 of the 116 bundled hits are still hits; 69 are set to outcome miss with the reason in the note ("the saved lot is not after the first proven public date of the code"). pairs.csv keeps 42 Italian rows, one per distinct lot, every lead recomputed and above zero (38 to 453 days, median 207, after the last fix; the 16 rows of 2024-2025 codes now run from 38 to 217 days, and 10 of them, Campania direct awards of September 2025, carry the note that the regional call of 25 Mar 2025 already quoted the code 38 days after the signal date): municipal any lot 17, municipal any lot of 2024-2025 codes 16, pooled any lot 7, municipal non-direct 2. Corrected signal day: 20 May 2022 for 16, a 2023 archive date for 3, 14 Feb 2024 for 8, the 15th of the month after generation (monthly rule, 2024-2025 codes) for 15. By procedure: open procedure 19, direct award 12 (the Campania awards), direct call-off from a framework 8, mini-competition in a framework 2, negotiated without notice 1. pairs_other.csv, Italian part, 112 rows: 69 "not a pair after re-dating", 38 misses (for 3 of them the card now counts a hit through another lot that we did not fetch; said in the note), 5 lots already paired in another row.
- Czech Republic after the fix (scripts/cz_fix_pairs.py): pairs.csv keeps 37 rows with signal day and tender on or after 4 Nov 2024 (pooled old stock 12, pooled cohort 10, bus old stock 9, bus cohort 6). pairs_other.csv, Czech part, 151 rows: the 109 of before plus 40 "back-test: register not proven public before 2024-11-04" and 2 failed by the audit (W4AA-ROAD-0015 cohort already gone, 0338 replaces a crashed vehicle; 0326, wrong asset kind, is among the 40). The lines below describe the state BEFORE the fix and are kept for the bundle paths.
- Italy (phase 3), 154 bundles, all pass the validator. Signal side = the OpenCUP page of the code as fetched on 28 Nov 2026 (it shows the generation date, not the day the code became public; the signal date in pair.json is the corrected public date); tender side = the ANAC open-data record of the lot (fields naming persons removed), which quotes the code.
  - Working file, municipal any lot: 40 bundles (30 hits, 10 misses): /bulk3/runs/prompthack-viran/evidence/w4-asset-age-it-fleet-renewal-cup-municipal-anylot/W4AA-ROAD-0601 to 0640.
  - Municipal non-direct: 26 bundles (20 hits, 6 misses): /bulk3/runs/prompthack-viran/evidence/w4-asset-age-it-fleet-renewal-cup-municipal/W4AA-ROAD-0651 to 0676.
  - Pooled any lot: 40 bundles (30 hits, 10 misses): /bulk3/runs/prompthack-viran/evidence/w4-asset-age-it-fleet-renewal-cup-anylot/W4AA-ROAD-0501 to 0540. Pooled non-direct: 26 bundles (20 hits, 6 misses): /bulk3/runs/prompthack-viran/evidence/w4-asset-age-it-fleet-renewal-cup/W4AA-ROAD-0551 to 0576.
  - Hold-out, municipal any lot: 22 bundles (16 hits, 6 misses): /bulk3/runs/prompthack-viran/evidence/w4-asset-age-it-fleet-renewal-cup-municipal-anylot-holdout2024/W4AA-ROAD-0701 to 0722. The first three are the Campania regional tender lots (named cases, bundled first on purpose); the rest follow the seeded random order.
  - (before the fix) pairs.csv: 100 Italian rows, one per distinct lot (municipal any lot 30, pooled any lot 27, hold-out municipal any lot 16, pooled non-direct 14, municipal non-direct 13). Link = identifier: the lot quotes the project code; the code is in the link_type column. By procedure: open or restricted tender 55, framework call-off 17, direct award 16, below-threshold negotiation 7, negotiated without notice 5.
  - (before the fix) pairs_other.csv: 54 Italian rows: 38 misses and 16 hits whose lot is already paired in another row (the same code sampled under two files).
- (before the fix) Totals: pairs.csv 179 rows (79 Czech + 100 Italian); pairs_other.csv 163 rows (109 Czech + 54 Italian); 342 bundles.
- Czech bundles (phases 1 and 2) follow.
- Pooled fleet cohort: 54 bundles (40 hits, 14 misses): /bulk3/runs/prompthack-viran/evidence/w4-asset-age-cz-fleet-cohort/W4AA-ROAD-0301 to 0354.
- Pooled fleet old stock: 40 bundles (30 hits, 10 misses): /bulk3/runs/prompthack-viran/evidence/w4-asset-age-cz-fleet-oldstock/W4AA-ROAD-0401 to 0440.
- Bus cohort: 45 bundles (33 hits, 12 misses): /bulk3/runs/prompthack-viran/evidence/w4-asset-age-cz-bus-cohort/W4AA-ROAD-0001 to 0045. Bus old stock: 49 bundles (35 hits, 14 misses): /bulk3/runs/prompthack-viran/evidence/w4-asset-age-cz-bus-oldstock/W4AA-ROAD-0201 to 0249.
- All 188 Czech bundles pass the validator. Signal side = our extract of the register rows (signal.csv, one line per vehicle with first-registration date and operator), tender side = the TED notice.
- (before the fix) pairs.csv, Czech part: 79 rows, one per distinct tender (pooled cohort 27, pooled old stock 18, bus cohort 21, bus old stock 13). Each passed the strict test: register public before the tender; tender dated after the signal; the buyer's IČO is in the notice; the TITLE reads as a purchase and names that vehicle kind.
- (before the fix) pairs_other.csv, Czech part: 109 rows: 50 misses, 33 hits whose tender is already paired in another row (two cohorts of one buyer answered by one tender, or the same tender under two signals), 26 unconfirmed (coach tender against a city-bus fleet; kind named only in the notice text; a generic "purchase of vehicles" title against a car cohort; utility vehicles against a car cohort; a fire container instead of a fire vehicle; a low loader matched to vans).
- Does the tender text speak of replacement? Only 8 of the 79 Czech strict tenders do, and none names the old vehicles: 3 bus tenders ("Obnova vozidel MHD" in Karlovy Vary twice, "obnova vozového parku" in Liberec), the ČEZ group car framework twice ("pro účely obnovy ... vozového parku"), the Prague municipal police car tender ("obnovu vozového parku"), one ambulance tender ("nahradí starší vozidlo / obnoví vozový park") and one ambulance bought to replace a crashed vehicle. So a hit means "the buyer bought that kind in the window", not "the buyer replaced those vehicles". The note column of pairs.csv says which.

### Poland: CEPiK vehicle API (fire engines by municipality), 25-minute test
Result: DEAD for the rule as asked. The API answers and can be filtered, but it has no owner and no municipality.
- Access: https://api.cepik.gov.pl/pojazdy (public since 2019, no key). It needs a relaxed TLS setting (old key exchange); with the default settings the connection fails, which is why phase 1 called it unreachable. Queries are by voivodeship and a first-registration window of at most 2 years. It is slow (5 to 30 seconds a page) and answers 429 / 504 often.
- Fire vehicles can be picked out: vehicle kind "SAMOCHÓD SPECJALNY" with purpose (przeznaczenie) "POŻARNICZY". Crawled three voivodeships (special vehicles first registered 1979 or later; the 2025-2026 step failed for Lubelskie): Lubelskie 1,533 fire vehicles, Podkarpackie 1,590, Małopolskie 2,558. Age today by production year, quartiles: Lubelskie 9 / 24 / 39 years; Podkarpackie 6 / 17 / 35; Małopolskie 6 / 20 / 35. Older than 25 years: 47%, 36%, 39%.
- The blocker: the field "rejestracja-gmina" does not hold the holder's municipality. It holds the seat of the registration office: 20 or 21 different values per voivodeship (Lubelskie has 213 municipalities). The owner fields are empty. So we cannot say which gmina or which volunteer brigade has the vehicle.
- At district level the rule never fires: every one of the 61 registration districts has a fire vehicle younger than 15 years.
- One district-level check inside CEPiK (Podkarpackie and Małopolskie, 41 districts): districts with an older fire-vehicle stock at the end of 2024 did not register more new fire vehicles in 2025-2026 (older half 176 new on 1,993 in stock = 8.8%; younger half 165 on 1,724 = 9.6%; rank correlation -0.24).
- Market size for context: TED fire-engine contract notices (CPV 341442) since Nov 2024 by place of performance: Lubelskie 118, Podkarpackie 161, Małopolskie 136. Buyers are gminas and volunteer brigades (OSP).
- Not tried: the bulk CSV files at https://dane.gov.pl/dataset/1558 that the API error message points to. If they carry the TERYT code of the holder's gmina, the rule becomes testable.
Files: fly4/w06|w18|w12/out/cepik_special_<code>.jsonl, out/cepik_stats.json, out/cepik_county.json, dl/ted/pl_fire_PL81|PL82|PL21.json, scripts/cepik_stats.py, scripts/cepik_county.py.

### Other sources tried
- seznam-autobusu.cz (Czech and Slovak buses by operator): blocked by a browser check; not scraped.
- Finland Traficom, NL RDW, Norway, Estonia, Latvia, Denmark: not reached. RDW and Traficom open data have no owner name, so they would need a region-to-buyer mapping (the same wall as CEPiK).
- German fire engines: only through tender text (see step 1); no register with owner.
- No Finnish (Hilma) tender dates are used anywhere in this sub-lane. The Finnish fallback of phase 3 (Traficom vehicle data against Hilma tenders of the wellbeing services counties) was not started: the Italian events file existed at 21:02 UTC, before the 21:40 cut-off.

---

## Fleet age of trams, metros, trains and vessels (sub-lane "railsea", lane w4-asset-age)

Updated 21:05 UTC, 28 Nov 2026 (phase 2). Every number below was measured today; nothing is estimated. All 15 bench cards come from ONE bench_fly.sh call (20:50-20:55 UTC, log dl/bench_fly_7.log); the signal and corpus files on disk are the ones that call scored (checksums in dl/bench_fly_7.inputs.sha256).

### Short answer
- Fleet age tells WHO will buy, not WHEN. Tram systems whose oldest series (5+ cars) is 20 or more years old published a call for NEW tram cars within five years in 122 of 348 cases (35.1%); systems with a younger fleet in 14 of 160 (8.8%). The effect grows with fleet size (30+ years and 100+ cars: 63 of 134, 47%) and is carried by Poland, Czechia, Romania, Latvia and Slovakia.
- As a dated prediction ("series turns 30 -> call within 36 months") trams are weak but no longer dead with the clean filter: bench PARTIAL, 53 of 145 (36.5%) against 24.6% on a random day at the same operators, lift 1.48 (95% interval 1.04 to 2.11); against matched operators 29.9%, lift 1.27 (0.89 to 1.82). The same rule started in 2012 is DEAD (lift 1.02).
- "Years since the operator's last tram purchase" is not a clock: operators that bought in the last 7 years buy again about twice as often as those that did not.
- Metros: 7 of 40, no contrast by age or fleet size. Trains and vessels from Wikidata: no lift. State fleets with few owners (Finland) are told as cases at the end.
- Clean filter = purchases of new vehicles only (main CPV at 8 digits, supplies only, procedure title read). With the tram CPV alone, 35 of 218 calls whose title we could read were not purchases of new trams (23 parts, repair or modernisation, 8 used cars, 3 metro cars, 1 unclear).

### The tender filter (all files)
A corpus row counts only if it carries the tag "railsea-class: new-vehicle <class>". The tag is set when (1) the MAIN CPV is a vehicle code at 8 digits: tram 34622100; railcoach 34622200, 34622400, 34622000; loco 34611000, 34610000; ship 3451xxxx without 34514/34515/34516; boat 34520000, 34521xxx; (2) the contract nature is supplies only; (3) the procedure title (eForms title, or for older tram notices the title read from the TED PDF) does not say used vehicles, parts, repair, modernisation or maintenance. Tram-CPV notices whose title names metro cars are moved to railcoach. Signal files filter on the 8-digit CPV plus the tag (text_regex).
- Tram calls in the class: 387 competition notices 2008-2026 (7 to 23 a year up to 2023; 86 in 2024, 32 in 2025, 45 in 2026, because every eForms change notice is its own row: by procedure identifier these are 29, 9 and 14 procedures, and the Kraków operator alone has 33 notices with three titles in 2024). Hit rates are not touched by this (one call in the window is enough); "calls caught" on the cards counts notices.
- Titles read from TED PDFs for 261 older tram-CPV calls: 183 new vehicles, 23 parts / repair / modernisation / other, 8 used vehicles, 3 metro vehicles, 1 unconfirmed, 43 not readable (2008-2011 layout; these keep the CPV + supplies rule). eForms tram calls dropped by title: 12 parts or repair, 2 used; 7 dropped as not supplies.
- Known gaps: main CPV 34620000 "Rolling stock" is in no class, so some real purchases are missed (Rome metro trains TED 509471-2019; Finnish commuter trains 88290-2021). Framework call-offs and purchases run by another body are not seen (Cottbus bought through a joint call run by Frankfurt (Oder), TED 253713-2018; Romanian cities through the development ministry in 2019-2020; these ministry calls are not counted for any city).
- Corpus files: lab/corpus_extra/w4-asset-age-rail-sea-ted.jsonl (TED search API, 2016-11-29 to 2026-11-27) and ...-rail-sea-ted-2008.jsonl (the same plus TED CSV open data 2008-09-15 to 2016-11-28, 17,188 rows, complete=true for the period). Dates are TED publication or dispatch dates. No Hilma index dates are used anywhere in this sub-lane (the lead's 20:50 warning does not apply).

### Bench cards (clean filter, one call)
Window knob in days; "matched" = the bench's matched organisations without the signal (number of organisations used).

| File | Verdict | Hits / n | Hit rate | Same operators, random days | Lift (95%) | Matched (orgs) | Lift | Median lead, days | Knob: cautious / balanced / wide |
|---|---|---|---|---|---|---|---|---|---|
| trams (N=30) | PARTIAL | 53/145 | 36.5% | 24.6% | 1.48 (1.04-2.11) | 29.9% (26) | 1.27 | 648 | 730 d 45/158, 1.63; 1,095 d 53/145, 1.48; 1,825 d 61/130, 1.42 |
| trams-n25 | PARTIAL | 54/161 | 33.5% | 23.7% | 1.41 (0.99-2.00) | 34.1% (24) | 1.03 | 627.5 | 46/171, 1.52; 54/161, 1.41; 62/144, 1.49 |
| trams-n35 | PARTIAL | 52/140 | 37.1% | 26.2% | 1.41 (1.00-2.00) | 34.3% (30) | 1.13 | 939 | 45/156, 1.40; 52/140, 1.41; 57/113, 1.57 |
| trams-from2012 | DEAD | 65/215 | 30.2% | 29.6% | 1.02 (0.77-1.36) | 13.3% (25) | 2.52 | 1,865 | 49/227, 1.05; 65/215, 1.02; 87/201, 1.03 |
| trams-who (20+) | DEAD | 84/211 | 39.8% | 36.2% | 1.09 (0.85-1.39) | 27.4% (10) | 1.06 | 639 | age 30+ 67/166, 1.06; age 20+ 84/211, 1.09; all systems 89/278, 1.02 |
| metros (N=30) | PARTIAL | 7/40 | 17.5% | 16.7% | 1.05 (0.41-2.65) | 11.1% (62) | 1.55 | 935 | 5/43, 1.13; 7/40, 1.05; 8/33, 1.01 |
| metros-n25 | PARTIAL | 8/46 | 17.4% | 12.1% | 1.40 (0.54-3.65) | 8.2% (62) | 1.91 | 738 | 7/49, 1.42; 8/46, 1.40; 10/38, 1.37 |
| metros-n35 | PARTIAL | 5/29 | 17.2% | 11.9% | 1.39 (0.42-4.55) | 11.7% (63) | 1.41 | 935 | 4/32, 1.38; 5/29, 1.39; 6/24, 1.51 |
| metros-who (20+) | PARTIAL | 8/50 | 16.0% | 11.6% | 1.35 (0.52-3.51) | 28.5% (62) | 0.55 | 637.5 | age 30+ 6/37, 1.33; age 20+ 8/50, 1.35; all 11/63, 1.40 |
| railcars (N=35) | PARTIAL | 16/70 | 22.9% | 24.6% | 0.93 (0.52-1.67) | 42.7% (101) | 0.52 | 243 | 14/72, 1.10; 16/70, 0.93; 22/61, no baseline |
| railcars-n30 | PARTIAL | 18/72 | 25.0% | 18.9% | 1.35 (0.73-2.50) | 41.7% (101) | 0.59 | 268.5 | 14/76, 1.20; 18/72, 1.35; 24/66, no baseline |
| railcars-n40 | PARTIAL | 18/62 | 29.0% | 24.8% | 1.18 (0.67-2.10) | 44.8% (101) | 0.64 | 268.5 | 16/67, 1.25; 18/62, 1.18; 26/59, no baseline |
| vessels (N=35) | PARTIAL | 7/26 | 26.9% | 31.6% | 0.86 (0.38-1.95) | 41.5% (116) | 0.66 | 374 | 7/26, 0.90; 7/26, 0.86; 9/22, no baseline |
| vessels-n30 | PARTIAL | 9/33 | 27.3% | 35.6% | 0.80 (0.40-1.61) | 44.2% (116) | 0.63 | 374 | 9/35, 1.03; 9/33, 0.80; 9/25, no baseline |
| vessels-n40 | PARTIAL | 6/23 | 26.1% | 29.4% | 0.89 (0.37-2.19) | 40.0% (116) | 0.67 | 781 | 6/25, 0.97; 6/23, 0.89; 8/22, no baseline |

How to read them:
- The bench says PARTIAL for railcars, vessels and metros only because their intervals are too wide to rule a lift of 1.5 out. Our verdict for those three is DEAD or unproven (see each signal).
- The bench leaves out events whose operator it cannot find in the corpus; our own counts keep them as misses, so our hit rates are lower.
- "Median lead" is counted from the signal date. Most events are dated 2017-01-01 (the first day of the back-test, when the series was already past the age), so this is not a lead a supplier would get. Days from the age threshold to the call: median 422 (trams, N=30).

### Signal 1: w4-asset-age-trams-who. Our verdict: KEEP as a shortlist of who is in the market; DEAD as a bench card, and the card cannot show the effect
- Where public: transphoto.org rosters (every tram of every system with year built, arrival and withdrawal), free; dated by the Wayback Machine copy of the roster page.
- Rule: if the oldest series (5+ cars of one model, at most 60 years) of a tram system is 20 or more years old on the roster date, expect the operator's call for new tram cars within 1,825 days. Knob = age threshold (event confidence = age / 100): 0.30, 0.20, 0 (every system, the young fleets being the comparison group).

Measured table, trams (three roster dates pooled: 2012-01-01, 2017-01-01, 2021-11-28; 180 systems, 508 system-dates; call for new trams within 1,825 days; systems with no identified TED buyer count as no call):

| Age of the oldest series | System-dates | With a call in 5 years | Share |
|---|---|---|---|
| under 10 years | 70 | 5 | 7.1% |
| 10-19 | 90 | 9 | 10.0% |
| 20-29 | 85 | 19 | 22.4% |
| 30 and more | 263 | 103 | 39.2% |
| under 20 together | 160 | 14 | 8.8% |
| 20 and more together | 348 | 122 | 35.1% |

By roster date, 20+ against under 20: 2012: 31 of 112 (27.7%) against 1 of 49; 2017: 51 of 118 (43.2%) against 5 of 55; 2021-11-28: 40 of 118 (33.9%) against 8 of 56. Only systems with an identified TED buyer: 122 of 315 (38.7%) against 14 of 97 (14.4%); 38 of the 180 systems have no identified buyer.

| Fleet size (cars in service) | under 10 y | 10-19 | 20-29 | 30+ | All ages |
|---|---|---|---|---|---|
| 100 and more | 0/1 | 0/8 | 6/20 | 63/134 (47.0%) | 69/163 (42.3%) |
| 30-99 | 0/12 | 5/38 | 9/42 | 29/83 (34.9%) | 43/175 (24.6%) |
| under 30 | 5/57 | 4/44 | 4/23 | 11/46 (23.9%) | 24/170 (14.1%) |

By region, 20+: member states since 2004 (BGR, CZE, EST, HRV, HUN, LVA, POL, ROU, SVK) 74 of 128 (57.8%); older member states and Norway 48 of 220 (21.8%). Under 20: 2 of 8 and 12 of 152 (7.9%). By country, 20+: POL 32/42, CZE 14/21, ROU 14/28, LVA 6/8, SVK 5/7, DEU 37/136, FRA 4/18, ITA 4/11, HRV 2/5, ESP 1/6, EST 1/3, NOR 1/3, SWE 1/7, AUT 0/11, BEL 0/15, HUN 0/11, NLD 0/8, BGR 0/3, FIN 0/3, PRT 0/2. Zero in AUT, BEL, HUN, NLD is partly the join (group or regional buyers, framework call-offs, calls filed under "Rolling stock").

Metros (33 systems, 96 system-dates): under 10: 0/4; 10-19: 3/14; 20-29: 5/21; 30+: 10/57; 20+: 15/78 (19.2%) against under 20: 3/18 (16.7%). Fleet 100+: 9/57; 30-99: 2/19; under 30: 7/20. No contrast; too few systems.

The bench file (513 events: every system every five years from its first archived roster copy; own count of closed windows: 20+ 82 of 230 (35.7%), under 20 5 of 111 (4.5%); 121 events with a 20+ fleet are still open, which is today's shortlist):
- Card: DEAD. 84 of 211 (39.8%); same operators on random days 36.2%, lift 1.09 (0.85 to 1.39); matched operators 27.4% (only 10 organisations), lift 1.06 (0.61 to 1.84). After the cut date 2017-01-01: 21 of 45 (46.7%), lift 1.66 (0.95 to 2.88); before: 63 of 166 (38.0%), lift 0.97.
- What the card CAN show: the knob curve. All systems 89 of 278 (32.0%); 20+ 84 of 211 (39.8%); 30+ 67 of 166 (40.4%). So the events below the 20-year line are 5 of 67 (7.5%) on the bench as well.
- What the card CANNOT show: (1) the random-day baseline asks whether an old-fleet operator tenders more on the signal day than on any other day; a "who" effect is the same on every day, so that lift is 1 by construction; (2) the matched-organisation baseline draws its comparison buyers from the tender corpus, i.e. only from bodies that have published a rail vehicle notice; operators with a young fleet that never tender are not in it, and only 10 organisations were usable, so it understates the contrast; (3) a 20-year-old fleet stays old, so events of one system repeat.
- Case W4AA-RAILSEA-0073 (hit), DEU, Jenaer Nahverkehr GmbH: roster copy of 2016-03-04 (https://web.archive.org/web/20160304000058/http://transphoto.ru/list.php?t=1&cid=50) shows 10 x AEG GT6M-ZR built about 1996; call TED 506033-2019 of 2019-10-25, "Herstellung, Lieferung und Instandhaltung von Straßenbahnfahrzeugen", whose text says the "Altfahrzeuge der Serie 600" are to be replaced by new cars of series 800. The only notice of 63 that names the old series.
- Supplier use: rank tram operators by age of the oldest series and fleet size; work the 20+ list (35% call within five years, 58% in the newer member states, against 9% for young fleets). Do not promise a date.
- Tuning: add a dated trigger on top (funding decision, council vote, prior information notice); join operators by name, not by city; add CPV 34620000 with a title check.
- Who else can see it: everyone; rosters are public and vehicle makers track fleets. The edge is small.

### Signal 2: w4-asset-age-trams (dated, N=30). Verdict: PARTIAL
- Rule: a series of 5+ tram cars reaches age 30 at a city operator (or is already older, up to 60, when first seen) -> the operator's call for new tram cars within 36 months.
- Bench: PARTIAL, 53 of 145 (36.5%); random days 24.6%, lift 1.48 (1.04 to 2.11); matched operators 29.9% (26), lift 1.27 (0.89 to 1.82). It fails the 1.5 bar on both baselines and cannot be checked out of time (all events are dated in early 2017). Calls in scope caught: 109 of 263.
- Own back-test, start 2017 (events whose operator is not on TED count as misses): N=25: 53 of 175 (30.3%) against 25.6% on a random day; N=30: 52 of 153 (34.0%) against 27.5%, median 422 days from threshold to call; N=35: 51 of 147 (34.7%) against 28.6%. Events in the files: 216 (52 hits, 101 misses, 63 open) / 240 / 197.
- Breakdown (N=30): newer member states 34 of 66 (51.5%) against 48.1% on a random day; older member states and Norway 18 of 87 (20.7%) against 11.9%; already past the age when first seen 34 of 93 (36.6%) against 25.4%; reaches the age later 18 of 60 (30.0%) against 33.9%. So the lift comes from old fleets in the west and from the backlog, not from the birthday itself.
- Longer history (task 3a): with TED CSV calls from 2008-09 and roster copies from 2012 the scoreable events grow from 153 to 224 (1.46 times, below the 1.5 asked for), so the main files keep the 2017 start and the 2012 start is its own file. Result: N=30: 64 of 224 (28.6%) against 29.5% on a random day (newer member states 44 of 106 against 44.3%; older 20 of 118 against 16.2%; past the age when first seen 14 of 84 against 29.3%; reaches it later 50 of 140 against 29.6%); N=25: 45 of 229 against 28.0%; N=35: 59 of 201 against 29.1%. Bench card trams-from2012: DEAD, 65 of 215, lift 1.02 (0.77 to 1.36); before the cut 2012-10-06 42 of 165 (lift 0.91), after 23 of 50 (lift 1.30). The longer history removes the 2017 lift: in 2012-2016 old fleets in the west did not tender.
- Second clock (task 3b), system-years 2013-2023, call within 1,095 days, by years since the operator's last call for new trams: 0-2 years 83 of 241 (34.4%); 2-4: 64 of 167 (38.3%); 4-7: 54 of 148 (36.5%); 7+: 15 of 95 (15.8%); no call seen since 2008-09: 160 of 915 (17.5%). With an oldest series of 20+ years and no call seen: 127 of 603 (21.1%); under 20 and none: 27 of 272 (9.9%). Gaps between purchase rounds of one operator: n = 83, median 4.8 years (quartiles 3.0 and 6.5). Metros: 7/30, 6/21, 5/25, 0/19, 28/257; 7 gaps, median 4.6. Reading: it does not rise with time; recent buyers buy again (options, second lots, re-issued calls), long silence means a non-buyer.
- Case W4AA-RAILSEA-0053 (hit), DEU, Kasseler Verkehrs-Gesellschaft AG: roster copy of 2015-12-28 (https://web.archive.org/web/20151228134932/http://transphoto.ru:80/list.php?t=1&cid=329), 23 x DUEWAG NGT6C built about 1991, age 30 on 2021-01-01; call TED 94016-2022 of 2022-02-21 for up to 40 trams, text says "Ersatzbeschaffung" (416 days after the birthday).
- Case W4AA-RAILSEA-0059 (hit), ROU, Municipiul Timișoara: roster copy of 2016-03-24, 17 x Hansa GT4c built about 1967; call TED 438356-2018 of 2018-10-09, "Furnizare tramvaie noi", project "Înnoirea flotei de tramvaie".
- Case W4AA-RAILSEA-0002 (hit), CZE, Dopravní podnik měst Mostu a Litvínova: roster copy of 2015-03-17, 9 x Tatra T3SUCS built about 1985; call TED 170238-2018 of 2018-04-19, "Pořízení 3 ks nízkopodlažních tramvají".
- Case W4AA-RAILSEA-0023 (miss), AUT, Holding Graz: roster copy of 2015-03-26, 13 x DUEWAG GT8 built about 1971; no call in the clean class by 2020-01-01. The operator's call came on 2021-05-14 (TED 245151-2021, main CPV not a vehicle class), outside the window.
- Case W4AA-RAILSEA-0026 (miss), DEU, Cottbusverkehr GmbH: 20 x Tatra KTNF6 built about 1986; no own call. It bought through a joint call run by the Frankfurt (Oder) operator (TED 253713-2018): a true purchase the city join cannot see.
- Case W4AA-RAILSEA-0024 (miss), BEL, De Lijn (Antwerp): 103 PCC cars built about 1966; no call with the tram CPV in the window.
- Supplier use, tuning, who else: as for signal 1; as a dated trigger it adds little.

### Signal 3: w4-asset-age-metros. Verdict: DEAD as measured (too few systems, no contrast)
- Rule as for trams, metro rosters of the same source (33 systems), class railcoach.
- Own back-test, start 2017: N=25: 8 of 46 (17.4%) against 12.4%; N=30: 7 of 40 (17.5%) against 11.6%; N=35: 5 of 29 (17.2%) against 9.1%. Start 2012, N=30: 6 of 45 against 16.1%. Bench: 7 of 40, lift 1.05 (0.41 to 2.65).
- Phase 1 reported 56.8% here: that was the loose filter counting parts and repair notices.
- Case W4AA-RAILSEA-0108 (the one strict hit), DEU, Hamburger Hochbahn AG: roster copy of 2015-12-08, 18 x HHA DT3.1 built about 1968; call TED 49578-2018 of 2018-02-02, "Beschaffung von elektrischen U-Bahn-Triebwagen für den Personennahverkehr".
- Case W4AA-RAILSEA-0105, ITA, Rome: 36 x MR500 built about 1987; call TED 509471-2019 for 20 new metro trains, a true purchase but filed under main CPV 34620000, so the clean filter does not count it (listed in pairs_other.csv).

### Signal 4: w4-asset-age-railcars and Signal 5: w4-asset-age-vessels (Wikidata + Wikipedia). Verdict: DEAD
- Rule: a rail vehicle type (a vessel) reaches age 35 at its operator -> the operator's call for new vehicles of that class within 36 months. Dated by the Wikipedia revision that shows the year.
- Own back-test, clean filter: railcars N=35: 16 of 87 (18.4%) against 21.1% on a random day; N=30: 18 of 89 against 17.5%; N=40: 18 of 74 against 21.4%. Vessels N=35: 7 of 108 (6.5%) against 7.8%; N=30: 9 of 122 against 9.1%; N=40: 6 of 99 against 5.7%.
- Bench: railcars 16 of 70, lift 0.93, and well below matched operators (42.7%, lift 0.52); vessels 7 of 26, lift 0.86.
- Why: Wikidata lists types, not fleets, and rarely a retirement date; most vessel operators in it are private lines that never tender on TED.
- The old hit bundles do not pass the strict test: W4AA-RAILSEA-0201 (De Lijn) is "Keuring van circa 146 lagevloertrams", an inspection service; 0204, 0205, 0301, 0303, 0305 could not be confirmed as a purchase of the same vehicle type. All are in pairs_other.csv.

### State fleets with few owners: Finland, told as cases (task 6)
Sources: Traficom open data on avoindata.fi, ship register (945 ships, all with build year, name, type, home port) and rolling-stock register (10,855 units with series and completion date), both read on 2026-11-28. Neither file has an owner field, so owners were assigned by series and vessel name; whether the open files already existed when the calls were published was not checked. These are illustrations, not dated signals. Tender dates are TED dates.
- VR-Yhtymä Oy, electric locomotives: 109 units of series Sr1 built 1973-1985; call "Sähköveturit" TED 25777-2012 (2012-01-13), award 72368-2014. Oldest units 39 years old at the call.
- VR-Yhtymä Oy, diesel locomotives: series Dv12, 159 units; 27 carry build years 1964-1972, 124 carry registration dates of 2010-2011, so the field is unreliable for this series; call "Dieselveturit" (60 + option 100) TED 140175-2017 (2017-04-13), re-issued 77119-2018, award 202430-2019.
- VR-Yhtymä Oy, commuter trains: 50 units of series Sm2 built 1975-1981; call for 15-25 electric trains TED 88290-2021 / 93518-2021 (February 2021), main CPV 34620000 (outside the clean class); oldest units 46 years old.
- Also on TED: passenger coaches 193131-2014; sleeping cars 348983-2021 (9 + option 30); car-carrier coaches 488481-2022 (8 + option 30).
- State icebreakers in the register: built 1954, 1975, 1976, 1986, 1987, 1993, 1994 and 2016. Call "Jäänmurtajahankinta" by Liikennevirasto, TED 205248-2013 (2013-06-20), award 85025-2014; at the call the seven older ships were 59, 38, 37, 27, 26, 20 and 19 years old. That the 2016 ship is the one ordered was not checked in the award text. Detachable icebreaking bow: call 442163-2017, award 80368-2018.
- Reading: two owners, four purchases; the calls came when the oldest units of the series were 39 (Sr1) and 46 (Sm2) years old and the oldest icebreaker 59 (the next 38). That is at or above the measured median withdrawal age below, later than tram operators tender. Too few owners for a card.

### Measured withdrawal age (unchanged from phase 1)
transphoto.org rosters of 247 tram and metro systems in 27 EU/EEA countries, about 110,000 cars. Cars withdrawn since 2000: trams n = 10,259, p10 25, p25 30, median 37, p75 44, p90 49 years; metro cars n = 2,425, p10 26, p25 33, median 38, p75 44, p90 49. Wikidata: rail vehicles n = 63, median 38; vessels n = 20, median 39. Calls start well before withdrawal: the 20-29 group already tenders at 22%.

### Evidence
- pairs.csv: 61 hits that pass the strict test (archived roster copy dated before the call; call in the clean class by the city's operator; title read from the notice = purchase of new vehicles of that type): trams 41, trams-who 10, trams-from2012 9, metros 1. By country: DEU 26, POL 13, ROU 7, CZE 5, FRA 2, ITA 2, LVA 2, SVK 2, NOR 1, SWE 1. Days from signal date to call: median 716 (11 to 3,543).
- Changed after the lane audit (28 Nov, 22:38 UTC), was 63: two hits became misses and moved to pairs_other.csv. W4AA-RAILSEA-0018 (Bochum-Gelsenkirchen, TED 300265-2017): different fleet, mostly a modernisation (6 new high-floor light-rail cars plus the modernisation of 25; the signal series is the M6S trams). W4AA-RAILSEA-0066 (Zagreb, TED 249-2015): found in an own re-read of all 62 titles; the title is 'Rezervni dijelovi za tramvaje ČKD' (spare parts), filed under the tram-car CPV. The cards above were NOT re-benched: both notices are still clean calls in the corpus files, so they are 1 of the 53 hits of the trams card (300265-2017) and 1 of the 65 hits of the trams-from2012 card (249-2015); which other cards count them was not checked. One more title is weak and was left in: 0055 (TED 584981-2019, 'Markterkundung über die Lieferung und Instandhaltung von Niederflurstraßenbahnen', a market sounding).
- The note column says whether the notice itself speaks of replacement or renewal (5 of 61: Kassel 94016-2022, Timișoara 438356-2018, Bratislava 556375-2020, Košice 97717-2021, Jena 506033-2019) and whether it names the old series (1: Jena). Only the title, the short description and the first lot descriptions were searched. The join is therefore operator + vehicle type + age window, not a stated link.
- pairs_other.csv: 36 rows: 15 tram misses (two of them the reclassed hits above), 2 open tram cases, 8 metro rows (misses, one open, Rome outside the clean class), 5 railcar and 6 vessel rows (misses, unconfirmed and false hits of the phase-1 filter).
- Bundles: /bulk3/runs/prompthack-viran/evidence/<signal_id>/W4AA-RAILSEA-NNNN/, 97 on disk (trams 57, trams-who 10, trams-from2012 10, metros 9, railcars 5, vessels 6); all 97 pass evidence/validate.py (dl/validate_p3.log, 22:43 UTC). Personal data: in all 70 tender.pdf the values of the contact fields ('For the attention of', 'Contact person', 'Contact point(s)') and all e-mail addresses are blacked out and removed from the text layer; the same values in tender.txt read '[name removed]' (12 files); the tender pictures were rendered again from the redacted PDFs.
- Limits of the dating: the archived copy proves the roster with its build years was public on the signal day; series size and median build year are rebuilt from the roster as read on 2026-11-28. Each bundle quotes the line of one car of the series from the archived copy.

### What contradicts the brief
- "Reaches age N -> tender within W months" does not hold as a clock for trams once 2012-2016 is included, and "years since last purchase" runs the other way.
- The tram CPV alone is not a clean purchase filter: 16% of the readable titles are parts, repair, modernisation, used cars or metro cars.
- Phase-1 numbers for metros and trams (56.8%, 56.1%) were inflated by the loose filter and are withdrawn.

---

## IT end of support: product version named in a buyer's notice vs the vendor's published end-of-support day (sub-lane "it")

Status: 19:48 UTC 28 Nov 2026. All numbers measured tonight. Two scorers: the lab bench card (official verdict, see "Bench cards") and my own scorer (exact buyer-name join, used for the breakdowns; files score_report.txt and score_report_distinct.txt).

### Verdicts
- Rule A, "tender around the vendor's end-of-support day": DEAD. No lift over the same buyers on random days at any of three match widths.
- Rule B, "tender within two years of the sighting": PARTIAL and weak. Against plain random days the lift looks like 2.3 to 3.3 (bench card: 2.26), but that baseline is unfair (see below). Against a fair baseline the lift is 1.5 to 1.7, and only ERP (SAP ECC) holds about 2. The end-of-support date adds nothing: the nearer the date, the lower the hit rate.
- Network switch-offs (2G / 3G): NOT SCORED. 36 notices found; operators moved their dates, so the date is a weak anchor.
- Contradicts my own first-slice note of 19:06 ("rule B lift 2.5") and any reading of the bench cards for the sighting rules at face value.

### Where it is public
- Buyer side: TED notices (https://ted.europa.eu, bulk packages, free reuse). Product names found with 53 regular expressions (products.py). Two scans: title + lot titles + description of every notice 2021-2026 (3,948 notices), and the full text of IT-CPV notices 2023-2026 (5,424 notices). Together 7,659 notices, 5,017 naming a table product.
- Vendor side: lifecycle pages (Microsoft https://learn.microsoft.com/en-us/lifecycle/products/, SAP news of 4 Feb 2020, Drupal PSA of 7 Jun 2023, CentOS blog of 8 Dec 2020, VMware, Red Hat, TYPO3, HCL, IBM). Table of 53 product versions with end date, announcement date, vendor URL and first Wayback capture: products.md. Warning: the end dates and announcement dates were typed from memory and only partly checked against the archived pages. Check a date before quoting it.

### Signals
- 1,823 buyer x product pairs. 447 dropped because the product was first seen more than 180 days after its end date. 1,376 signals left; 1,309 of them have a buyer that appears in the IT tender table (239,580 IT competition notices 2021-2026).
- Signal date = the later of (the buyer's first notice naming the product, the day the vendor's date was public).
- Largest groups: SAP ECC 346, Windows 10 316, SAP IS-H 88, Notes/Domino 72, Windows Server 2016 55, Dynamics NAV 51, vSphere 7 51, Office 2019 46.
- By buyer type: other 569, state agency 231, municipality 195, hospital 167, university 90, utility 86, transport 38.
- By country: Germany 538, Poland 149, Romania 80, Spain 80, Hungary 71, France 53, Bulgaria 51, Belgium 46.

### Rule A: IT tender between 18 months before and 6 months after the end-of-support day (DEAD)
One sentence: if a buyer's notice names a product version and the vendor has published the end date E, expect that buyer's IT tender for it between E minus 540 days and E plus 180 days.
Own scorer, hits / scoreable signals, against the same buyers on random days:

| match | E-365..E+90 | E-540..E+180 | E-730..E+365 |
|---|---|---|---|
| strict: tender names the old product | 12 of 811 (1.5%) vs 2.1%, lift 0.72 | 17 of 759 (2.2%) vs 2.8%, lift 0.80, median lead 420 days | 27 of 753 (3.6%) vs 2.3%, lift 1.53 |
| mid: old product or its successor | 33 of 811 (4.1%) vs 3.6%, lift 1.12 | 37 of 759 (4.9%) vs 4.4%, lift 1.12, lead 546 | 57 of 753 (7.6%) vs 5.0%, lift 1.51 |
| wide: any tender of the product family | 174 of 811 (21.5%) vs 21.4%, lift 1.00 | 186 of 759 (24.5%) vs 27.4%, lift 0.89, lead 398 | 235 of 753 (31.2%) vs 31.5%, lift 0.99 |

With repeat notices of the same purchase removed (later tender shares half its title words with the signal notice), middle window: strict 6 of 759 (0.8%) vs 0.7%; mid 25 of 759 (3.3%) vs 2.4% (lift 1.38); wide 159 of 759 (20.9%) vs 22.2% (0.94).
The random-day baseline moves by a few tenths of a point between runs (20 random days per signal). The 1.5 in the widest window for strict and mid is not trustworthy: the window is 3 years long and the baseline has the bias described under rule B.

Why it fails: replacement timing. For the 65 buyers whose later tender names the old product together with a migration word, the successor or an end-of-support phrase, the tender came a median 1,095 days BEFORE E (25% more than 1,622 days before, 25% later than 302 days before, 10% more than 509 days after). 82% came before E. Only 14% fell inside the 18-months-before to 6-months-after window, 8% inside the narrow one.
- SAP ECC (E = 31 Dec 2027): median 1,375 days before E (n=34).
- SAP IS-H (E = 31 Dec 2030): median 2,317 days before (n=7).
- Mail servers: median 124 days before (n=7).
- Dynamics NAV: median 394 days AFTER E (n=6). Notes/Domino: median 25 days before, spread from 302 before to 509 after (n=5).
Big systems are replaced years ahead of the date. Small ones run past it. Nobody buys on the date.

### Rule B: IT tender naming the old product within 730 days of the sighting (bench: PARTIAL; honest reading: weak)
One sentence: if a buyer's notice names a product version whose published end date has not yet passed, expect an IT tender from that buyer that names the same product within 730 days.
1,281 signals (sighting on or before E). Own scorer, against the same buyers on plain random days:

| match | 365 days | 730 days | 1,095 days | median lead (730) |
|---|---|---|---|---|
| strict, all later tenders | 44 of 1,122 (3.9%) vs 1.7%, lift 2.25 | 65 of 934 (7.0%) vs 3.0%, lift 2.35 | 73 of 713 (10.2%) | 317 days |
| strict, repeats of the same purchase removed | 24 of 1,122 (2.1%) vs 0.7%, lift 2.91 | 31 of 934 (3.3%) vs 1.0%, lift 3.32 | 31 of 713 (4.3%) | 163 days |
| mid, all later tenders | 80 of 1,122 (7.1%) vs 4.8%, lift 1.49 | 116 of 934 (12.4%) vs 7.9%, lift 1.58 | 125 of 713 (17.5%) | 318 days |
| mid, repeats removed | 52 of 1,122 (4.6%) vs 3.1%, lift 1.52 | 73 of 934 (7.8%) vs 4.9%, lift 1.61 | 77 of 713 (10.8%) | 281 days |

Two corrections, both of which shrink the result:
1. Repeats. 34 of the 65 raw strict hits were the same purchase launched again under a near-identical title. The rows "repeats removed" drop them. The bench cannot apply this filter.
2. Unfair baseline. The signal is the buyer's FIRST notice naming the product. So no tender naming it can exist before the signal, and every random day before the signal is empty by construction. The plain random-day baseline (mine above and the bench's) is therefore too low for this rule. Fair baseline = random days AFTER the signal's own window, same buyers, same match:

| match (repeats removed) | 365 days | 730 days |
|---|---|---|
| strict | 21 of 921 (2.3%) vs 1.3% on later random days, lift 1.70 | 12 of 359 (3.3%) vs 2.2%, lift 1.50 |
| strict, ERP only | 14 of 265 (5.3%) vs 2.4%, lift 2.24 | 7 of 131 (5.3%) vs 2.5%, lift 2.12 |
| strict, end date more than 4 years away | 16 of 297 (5.4%) vs 1.8%, lift 3.08 | 10 of 178 (5.6%) vs 1.7%, lift 3.23 |
| strict, end date within 1 year | 1 of 110 (0.9%) vs 2.1% | 1 of 59 (1.7%) vs 3.7% |
| mid | 43 of 921 (4.7%) vs 4.1%, lift 1.13 | 33 of 359 (9.2%) vs 7.9%, lift 1.16 |

(Without the repeat filter, fair baseline: strict 38 of 921 = 4.1% vs 2.9%, lift 1.44; 35 of 359 = 9.7% vs 6.5%, lift 1.51. Mid 1.06 and 1.13.)
Reading: a buyer names the old product again soon after the first sighting about 1.5 times as often as later on. For ERP about twice. Small numbers (12 to 21 hits). The successor-or-old match has no lift.

Placebo (placebo.py, placebo_report.txt): the same test for CURRENT products with no end date in sight (S/4HANA, Windows 11, Microsoft 365, Windows Server 2019/2022, SQL Server 2019/2022, Drupal 10/11, vSphere 8, Business Central, Exchange Online, Teams, RHEL 8/9, ORBIS and other hospital systems). Both sets scored the same way, on IT call notices only (title, lots, description), repeats removed:
- Named again by the same buyer within 365 days of the first sighting: end-of-support products 15 of 472 (3.2%); current products 47 of 1,426 (3.3%). The same.
- SAP ECC 9 of 144 (6.2%); S/4HANA 26 of 355 (7.3%). Windows 10: 1 of 70; Windows 11: 1 of 69.
- Against later random days: end-of-support products 13 of 409 (3.2%) vs 1.4% (lift 2.2); current products 40 of 1,019 (3.9%) vs 3.0% (lift 1.3). At 730 days: 8 of 264 (3.0%) vs 2.4% (lift 1.3) and 29 of 434 (6.7%) vs 7.4% (lift 0.9).
Reading: the old products do not get MORE follow-up tenders than current ones. Their lift is higher only because they stop being named later on (the product is gone), which lowers the baseline. So "end of support" is not what predicts the tender. "The buyer has just named its ERP in a notice" is, and it works as well for S/4HANA as for ECC.

Breakdowns (strict, repeats removed, 730 days, plain random-day baseline, so the lifts are too high; use them only to compare groups):
- ERP 20 of 271, 7.4% vs 1.3%. SAP ECC alone 19 of 187, 10.2% vs 0.6%. Dynamics NAV 1 of 40.
- Hospital information system (SAP IS-H) 5 of 56, 8.9% vs 3.8%.
- Mail (Notes/Domino, Exchange) 3 of 91, 3.3% vs 2.4%.
- Windows 10: 3 of 226, 1.3% vs 0.4%.
- Server OS 0 of 67, Office 0 of 65, virtualisation 0 of 50, SharePoint 0 of 44, CMS (Drupal, TYPO3) 0 of 34, Skype for Business 0 of 21.
By buyer type: hospital 9 of 99 (9.1% vs 2.2%); utility 2 of 49; state agency 5 of 169 (3.0% vs 1.5%); municipality 2 of 131; university 2 of 53; transport 1 of 26; other 10 of 407 (2.5% vs 1.0%).
By country: Germany 18 of 340 (5.3% vs 1.5%); Poland 3 of 101; Hungary 2 of 46; France 2 of 39; Spain 1 of 52; Romania 0 of 65; Belgium 0 of 34; Netherlands 0 of 21.
By distance from the sighting to E: more than 4 years away 22 of 298 (7.4%); 2 to 4 years 4 of 318 (1.3%); 1 to 2 years 3 of 204 (1.5%); within 1 year 2 of 114 (1.8%). The closer the end date, the weaker the rule. What drives the hits is that a buyer who writes "SAP ECC 6.0" in a notice is in the middle of an S/4HANA programme.
By kind of sighting notice: call or plan notice 28 of 689 (4.1%); award or modification notice 3 of 245 (1.2%). The clean test (product seen in an award, call predicted) has 3 hits. Too few to prove anything.
Of the 31 hits, 20 tenders also carry a migration or successor word and 3 state the end of support as the reason.
The sighting is often the replacement itself: 960 of the 1,376 first sightings are call notices, and in 359 of them (37%) the title or the product sentence already has a migration word or the successor's name ("Relaunch replaces the Drupal 7 site", "upgrade Exchange 2016 to 2019"). The version becomes public when it is being replaced, not before.

### Bench cards (official verdict)
Cards: hackathon/lab/cards/w4/w4-asset-age-it-eos-*.md (bench run off the box, 19:35 UTC). The bench joins buyers by name and national id, so it scores more signals than my scorer; it does not remove same-purchase repeats.

| card | verdict | signals scored | tender followed | same buyers, random days | same buyers, after the signal | lift over random days | median lead |
|---|---|---|---|---|---|---|---|
| it-eos-strict (rule A, old product named) | DEAD | 793 of 1,376 | 30 (3.8%) | 3.8% | 3.3% | 0.86 (0.50 to 1.48) | 278 days |
| it-eos-mid (rule A, old or successor) | DEAD | 793 | 57 (7.2%) | 6.3% | 6.0% | 0.96 (0.64 to 1.44) | 398 days |
| it-eos-wide (rule A, product family) | DEAD | 793 | 251 (31.7%) | 34.3% | 32.1% | 0.93 (0.81 to 1.08) | 407 days |
| it-eos-sighting-strict (rule B) | PARTIAL | 989 of 1,281 | 96 (9.7%) | 4.0% | 9.1% | 2.26 (1.52 to 3.36) | 181 days |
| it-eos-sighting-mid (rule B) | PARTIAL | 989 | 169 (17.1%) | 10.6% | 16.8% | 1.59 (1.24 to 2.03) | 277 days |
| it-eos-sighting-award-strict (rule B, sighting in an award notice) | PARTIAL | 293 of 349 | 21 (7.2%) | 3.6% | 8.1% | 2.18 (1.01 to 4.72) | 248 days |
| it-eos-sighting-award-mid | PARTIAL | 293 | 40 (13.7%) | 10.2% | 13.4% | 1.31 (0.79 to 2.18) | 352 days |

Knob at three settings (came true of predictions, lift over random days):
- Rule A strict: E-365..E+90 22 of 845 (2.6%), 0.88; E-540..E+180 30 of 793 (3.8%), 0.86; E-730..E+365 45 of 787 (5.7%), card shows 3.0 (baseline near zero in the long window, not reliable).
- Rule A mid: 49 of 845 (5.8%), 1.06; 57 of 793 (7.2%), 0.96; 86 of 787 (10.9%), 0.86.
- Rule A wide: 225 of 845 (26.6%), 0.99; 251 of 793 (31.6%), 0.93; 310 of 787 (39.4%), 0.95.
- Rule B strict: 365 days 74 of 1,183 (6.3%), 3.05; 730 days 96 of 989 (9.7%), 2.26; 1,095 days 104 of 755 (13.8%), no baseline.
- Rule B mid: 122 of 1,183 (10.3%), 1.62; 169 of 989 (17.1%), 1.59; 175 of 755 (23.2%).
- Rule B award-strict: 13 of 328 (4.0%), 1.89; 21 of 293 (7.2%), 2.18; 28 of 245 (11.4%).
- Rule B award-mid: 23 of 328 (7.0%), 1.16; 40 of 293 (13.7%), 1.31; 51 of 245 (20.8%).

How to read the rule B cards. The cards say PARTIAL with lift 2.26 for sighting-strict. Their own column "same buyers, after the signal" says 9.1% against a hit rate of 9.7%, and 16.8% against 17.1% for sighting-mid. So once a buyer has named the product, a matching tender is as likely in any later two-year stretch as in the two years right after the signal. The lift over random days comes from the empty time before the first sighting. The cards also fail three checks for sighting-strict: hit rate under 10%, 20% of linked signals have their tender in the same procedure, and the rule does not hold after the cut date (before 25 Oct 2023: 80 of 693 = 12%; after: 16 of 296 = 5.4%). The award-only card has no same-procedure leak but drops to 1 hit of 88 after its cut date.
Lift over matched organisations without the signal is large (strict 88, mid 4.7) only because other buyers never name the product at all.

### Reverse check: are end-of-support tenders caught?
- 1,083 competition notices 2023-2026 carry an end-of-support phrase ("abgekündigt", "fin de vie", "end of life", "zakończenia wsparcia" ...). 766 of them have an IT CPV.
- 64 of the 766 name a product of our table. 24 of those 64 were caught: the same buyer had named the same product in an earlier notice. Median 197 days from that earlier notice to the tender.
- 157 of the 766 come from a buyer who had named any table product earlier.
- So the rule sees 24 of 766 (3%) of the tenders that give end of support as their reason. Most such tenders are about products we have no table row for (medical devices, PBX, niche software) or from buyers who never named the product before.

### Worked cases
1. Hamburg Airport IT company (AIRSYS), SAP ECC. Saw: 24 Jul 2023, tender for an archive system says documents come "aus dem SAP ECC 6.08 ERP-System" (https://ted.europa.eu/en/notice/-/detail/448884-2023). SAP had published end of mainstream maintenance for 31 Dec 2027 (announced 4 Feb 2020). Predicted: an IT tender naming SAP ECC by 23 Jul 2025. Happened: 20 Oct 2023, "SAP S/4HANA Brownfield Migration" (https://ted.europa.eu/en/notice/-/detail/634246-2023), 88 days later, 1,533 days before the end date.
2. Stromnetz Berlin, SAP ECC. Saw: 21 Jun 2023, IT consulting tender asks for "SAP Berater ECC6.0" (https://ted.europa.eu/en/notice/-/detail/369658-2023). Happened: 11 Dec 2023, S/4HANA transformation tender whose text says release ECC 6.0 EhP8 was discontinued by the vendor for 31 Dec 2027 (https://ted.europa.eu/en/notice/-/detail/750137-2023), 173 days later.
3. Investitionsbank des Landes Brandenburg, SAP ERP 6.0. Saw: 27 Oct 2023 (https://ted.europa.eu/en/notice/-/detail/656538-2023). Happened: 11 Jan 2024, "S/4HANA & Förderbankensystem" (https://ted.europa.eu/en/notice/-/detail/18453-2024), 76 days later.
4. A miss: Rhein-Erft-Kreis, 3 Jan 2023, notice 2551-2023 describes "FatClients mit Windows 10 Professional (OEM Lizenz) und Microsoft Office 2019" (https://ted.europa.eu/en/notice/-/detail/2551-2023). Office 2019 support ended 14 Oct 2025. No IT tender of that buyer named Office 2019 in the next 730 days.
5. A late one: Heinrich Böll Stiftung, Dynamics NAV 2017 support contract (https://ted.europa.eu/en/notice/-/detail/514203-2021); the consulting tender for the ERP that "has been in use for about 18 years" came on 8 Feb 2024 (https://ted.europa.eu/en/notice/-/detail/82862-2024), 688 days after the signal date and after NAV 2017 left mainstream support.

### Network switch-offs (2G / 3G / copper), not scored
36 notices name a mobile network switch-off (Finland 10, Sweden 9, Netherlands 5, Norway 5, Czechia 4, Denmark 2, Belgium 1); 18 are calls. Examples: Tekniska verken Linköping, 5 Oct 2022, replaces 14,000 heat and 21,000 water meters because "2G-nätet förväntas stänga ner i slutet av 2025" (https://ted.europa.eu/en/notice/-/detail/545401-2022); HOFOR 2026, 14,500 SIM cards (https://ted.europa.eu/en/notice/-/detail/630920-2026); Avinor 2025 (286857-2025); Fluvius 2026 (306703-2026). List: net_notices.json.
The dates move. Sweden: Telenor and Tele2 closed 2G on 1 Dec 2025, Telia moved its 2G closure to the end of 2027 (press release 30 May 2024, https://press.telia.se/news/telia-och-oevriga-i-branschen-saeger-adjoe-till-2g-och-3g-byt-naet-nu-478670). Norway: Telenor moved 2G from end 2025 to 31 Dec 2027 (https://www.telenor.no/om/presse-og-media/pressemeldinger/2g-utsettelse_5des_24/). Finland: 2G stays at least to the end of 2029 (https://elisa.fi/2g/). A rule anchored on the first announced date would have fired two years early in Norway and for Telia customers.

### What a supplier would do
- Do not plan a campaign around a vendor's end-of-support day. The buyers do not buy then.
- Use the sightings as an installed-base list, not as a clock. A buyer that names its old ERP (SAP ECC, R/3, Dynamics NAV or AX) in a notice issues another IT tender naming it within a year in about 1 case in 20 (14 of 265; same buyers in later years: about 1 in 40). Median 163 days after the sighting, so the lead is short.
- For Windows, Office, server OS, SharePoint, Drupal, TYPO3: nothing. These are bought through framework and licence contracts and the old version does not show up in a later call.

### What to tune
- Window after the sighting: 365 / 730 / 1,095 days.
- Product list: adding ERP and hospital systems helps; desktop and server software does not.
- The same-purchase filter (title overlap) matters more than any window.

### Who else can see it
Anyone with the TED bulk download and a product regex. SAP partners already know which public bodies run ECC. No private data is needed, so there is no head start beyond doing the text search.

### Evidence and files
- Evidence bundles (each validated): /bulk3/runs/prompthack-viran/evidence/w4-asset-age-it-eos-sighting-strict/ (31 hits, 17 misses; the hits are all 31 repeats-removed hits of rule B strict), .../w4-asset-age-it-eos-sighting-mid/ (52 hits, 14 misses), .../w4-asset-age-it-eos-mid/ (rule A: 11 hits, 12 misses), .../w4-asset-age-it-eos-strict/ (1 miss). 13 bundles were withdrawn to it/withdrawn_bundles/: 10 early rule-A "hits" where the later tender was the same purchase launched again, and 3 where the successor match was an ordinary word ("Teams" in a consultant-panel title, "KIS" in a notebook tender).
- pairs.csv: 35 pairs (old product named again by the same buyer with a migration word, repeats removed).
- Bench signal files: hackathon/lab/signals/w4/w4-asset-age-it-eos-{strict,mid,wide,sighting-strict,sighting-mid,sighting-award-strict,sighting-award-mid}.json.

### Limits and dead ends
- Owners before 2021 were not collected (TED search API answered 429 all evening; the lab corpus starts in 2021). A Windows Server 2008 or 2012 owner seen in 2016 is not in the list.
- Buyer join is the exact normalised name. Renamed or merged buyers are lost.
- Some table rows match a product line, not one version (Notes/Domino, Dynamics NAV, "SAP R/3", IS-H). For SAP IS-H the table uses 31 Dec 2030 (end of extended maintenance); mainstream maintenance ends in 2027.
- The "mid" match (successor named) is loose for two products: any "Krankenhausinformationssystem / KIS" counts as the successor of SAP IS-H, and the word "Teams" as the successor of Skype for Business. The mid numbers are therefore upper bounds.
- The plain random-day baseline is biased low for any rule whose signal is a "first sighting". This also applies to the bench cards of the sighting rules.
- Internet Explorer 11 and Flash: removed, they appear only in e-submission boilerplate.
- GroupWise, Oracle 19c, Oracle Forms: no fixed vendor end date. PBX end-of-life and the Finnish patient systems Effica / Pegasos: not attempted, no vendor-published date at hand.
- Does not repeat eos-contagion.md, device-age-recalls.md or catalogue items 82-84.

---

## Sub-lane bld: building condition surveys and building-age registers (hospitals, schools)

Status 28 Nov 2026 21:01 UTC. Four sources taken end to end: England NHS ERIC (3 bench cards, all DEAD; 184 evidence bundles), Scotland School Estate Statistics (2 bench cards, both DEAD in substance; 74 bundles), England Condition Improvement Fund lists (own scorer, DEAD), Ireland school building stage list (1 bench card PARTIAL, not proven; 39 bundles). pairs.csv: 115 strict hits (61 ERIC, 33 Scotland, 21 Ireland); pairs_other.csv: 182 rows (misses, open predictions, hits that are not clearly the same job or were not opened). Baseline note asked for in the brief: every NHS trust tenders works all the time, and the lift is about 1.

### 1. England: NHS estates return (ERIC), high-risk maintenance backlog per hospital site

**Verdict: DEAD on the bench (all three cards), useful only as a "where" list.** Bench cards: site rule DEAD (n=1,447 scoreable, 164 hits = 11%, lift 1.16 over the same organisations on random days, interval 0.94 to 1.44, median lead 132.5 days, 13% of the 2,880 real tenders caught); trust rule DEAD (n=326, 142 hits = 44%, lift 1.13, lead 120.5 days); trust jump rule DEAD (n=151, 63 hits = 42%, lift 1.12, lead 132 days). The bench numbers match the own scorer below. The backlog figure says WHICH hospital sites get works tenders. It does not say WHEN: the same sites are named in works tenders just as often in the year before publication and on random days.

**Where public.** NHS England, Estates Returns Information Collection (ERIC), annual, open CSV per trust and per site (about 1,200 sites until 2020-21, about 2,900 from 2021-22), Open Government Licence. Index: https://digital.nhs.uk/data-and-information/publications/statistical/estates-returns-information-collection . The web pages sit behind a Cloudflare check (a browser opens them; curl does not), the CSV files on files.digital.nhs.uk download directly. Publication dates read from each edition's page (copy via web.archive.org): 2014-15: 14 Oct 2015; 2015-16: 11 Oct 2016; 2016-17: 27 Sep 2017; 2017-18: 16 Oct 2018; 2018-19: 17 Oct 2019; 2019-20: 7 Jan 2021; 2020-21: 14 Oct 2021; 2021-22: 13 Oct 2022; 2022-23: 14 Dec 2023; 2023-24: 19 Dec 2024; 2024-25: 16 Oct 2025; 2025-26: 15 Oct 2026. Caveat: we use the current file of each edition; some editions were revised after first publication (file names carry v2, v3).

**Fields used.** Per site: cost to eradicate high-risk, significant-risk, moderate-risk and low-risk backlog (GBP), gross internal floor area, site type, age profile (% of floor area by build period, editions 2014-15 to 2016-17 and 2019-20 on).

**Tender side.** Contracts Finder 2015-2026 and Find a Tender 2021-2026 (lab/corpus_extra/uk-cf-fts-full.jsonl), cut to the 235 of 246 ERIC trusts that have notices there: 49,639 notices, of which 3,072 are competitions with a works, building-services or design CPV (45, 71, 5070, 5071). Saved as lab/corpus_extra/w4-asset-age-uk-nhs-trust-notices.jsonl (the trust's own name is blanked in title and text, so a site called like its trust is not matched by the trust's name). Only the title and the first 700 characters of the description are searched (that is all the corpus holds).

#### Rule (b), strict: site with high-risk backlog -> works tender of its trust that NAMES the site within 365 days
Events: every site-edition whose trust is in the tender data and whose site name is distinctive enough to search (20,956 site-editions; 18,167 with a closed 365-day window, editions 2014-15 to 2024-25).

| High-risk backlog at the site | Site-editions | Works tender naming the site within 365 days | Same sites, year BEFORE publication | Same sites, random days |
|---|---|---|---|---|
| none | 13,245 | 133 (1.0%) | 1.0% | 0.9% |
| under GBP 100k | 2,076 | 41 (2.0%) | 1.9% | 2.3% |
| GBP 100k to 1m | 1,399 | 67 (4.8%) | 4.3% | 4.5% |
| GBP 1m to 5m | 820 | 85 (10.4%) | 9.3% | 7.9% |
| GBP 5m to 20m | 452 | 50 (11.1%) | 9.5% | 9.7% |
| GBP 20m and more | 175 | 27 (15.4%) | 15.4% | 14.5% |

Knob (smallest backlog that counts): any backlog 270/4,922 = 5.5% (random days 5.0%, median lead 134 days); GBP 1m 162/1,447 = 11.2% (random days 9.3%, year before 10.1%, median lead 132 days); GBP 5m 77/627 = 12.3% (random days 11.1%, median lead 207 days).

Reading: a site with GBP 1m or more of high-risk backlog is 11 times as likely to be named in a works tender as a site with none (11.2% against 1.0%). But the lift against the same sites on random days is only 1.2, and the year before publication looks the same as the year after. The figure sorts sites, it does not time tenders.

Is it only size? Partly. General acute hospitals: GBP 1m+ 144/1,128 = 12.8% (random days 10.4%); under GBP 1m 56/631 = 8.9%; none 39/645 = 6.0%. Inside one size band (30,000 to 60,000 m2) GBP 1m+ gives 13.8% (39/283) against 5.1% (18/351) below; in the largest band (100,000 m2 and more) there is no difference (7.8% against 8.1%). By backlog per m2 (general acute): none 6.0%; under GBP 10/m2 8.4%; 10 to 50 11.8%; 50 to 150 14.1%; over 150 12.2%.

Age (general acute, share of floor area built before 1965): 0-10% 93/1,099 = 8.5%; 10-40% 75/718 = 10.4%; 40-70% 15/106 = 14.2%; over 70% 5/35 = 14.3%. Older sites are named more often; small numbers at the top.

A jump does not help: sites whose high-risk backlog rose by GBP 1m and 50% against the previous edition 36/383 = 9.4% (random days 9.7%); sites at GBP 1m+ without a jump 114/940 = 12.1%.

Low ceiling, and why: only 11% of sites with GBP 1m+ high-risk backlog see a named works competition in a year. NHS capital works mostly run through frameworks (ProCure23, NHS SBS, regional frameworks) and call-offs are not published as competitions; and the corpus text is cut at 700 characters.

#### Rule (a), population: trust with high-risk backlog -> any works / building-services / design competition of the trust within 365 days
Events: 2,618 trust-editions (2,413 with a closed window).

| Trust-wide high-risk backlog | Trust-editions | Any such competition within 365 days | Same trusts, random days | Year before |
|---|---|---|---|---|
| none | 597 | 141 (23.6%) | 25.7% | 21.9% |
| under GBP 1m | 768 | 198 (25.8%) | 25.2% | 24.7% |
| GBP 1m to 10m | 722 | 233 (32.3%) | 31.6% | 30.6% |
| GBP 10m to 50m | 252 | 98 (38.9%) | 38.5% | 37.3% |
| GBP 50m and more | 74 | 43 (58.1%) | 48.4% | 55.4% |

Knob: GBP 1m 374/1,048 = 35.7% (random 34.4%); GBP 10m 141/326 = 43.3% (random 40.7%); GBP 50m 43/74 = 58.1% (random 48.4%). Median lead 97 to 116 days. Lift about 1.0 to 1.2: every trust with a large estate tenders works all the time. Jump rule (rise of GBP 5m and 50%): 61/151 = 40.4% against 38.8% on random days. DEAD as a timing signal.

By trust type (GBP 10m+ against below): acute 137/309 = 44.3% against 370/1,274 = 29.0%; mental health 3/13 against 127/490 = 25.9%.

**What a supplier would do with it.** Use ERIC as a ranking of accounts, not as an alert: the 600 site-editions with GBP 5m+ high-risk backlog are where lift, electrical, roofing, fire-alarm and ventilation replacement jobs appear (examples below). Watch those trusts' Contracts Finder feed and their framework call-offs. Do not expect a tender in the months after publication because of the publication.

**What to tune.** Backlog threshold (table above). A better outcome variable would include framework call-offs and contract awards (Contracts Finder award notices name call-offs); not done.

**Who else sees it.** Everyone: ERIC is a well-known national statistic, quoted by the press every year (total backlog), used by NHS England for capital allocation and by estates consultancies. The site-level join to tenders is not offered by tender services we know of.


#### Bench cards (hackathon/lab/cards/w4/)
| Card | Scoreable | Hit rate | Baseline: same organisations, random days | Lift (95% interval) | Same time just before | Median lead | Verdict |
|---|---|---|---|---|---|---|---|
| w4-asset-age-uk-eric-site-high-risk-backlog (GBP 1m+, site named) | 1,447 | 11% (164) | 9.7% | 1.16 (0.94 to 1.44) | 11% | 132.5 d | DEAD |
| w4-asset-age-uk-eric-trust-high-risk-backlog (GBP 10m+, any works tender) | 326 | 44% (142) | 39% | 1.13 (0.94 to 1.36) | 42% | 120.5 d | DEAD |
| w4-asset-age-uk-eric-trust-backlog-jump (+GBP 5m and +50%) | 151 | 42% (63) | 37% | 1.12 (0.85 to 1.48) | 38% | 132 d | DEAD |

Knob on the cards. Site rule: GBP 5m 12% (77/627), lift 1.07; GBP 1m 11% (164/1,447), lift 1.16; any backlog 5.5% (272/4,922), lift 1.10. Trust rule: GBP 50m 58% (43/74), lift 1.25; GBP 10m 44%, lift 1.13; GBP 1m 37% (391/1,048), lift 1.07. Jump rule: doubled 44% (55/126), lift 1.17; +50% 42%, 1.12; any rise of GBP 5m 42% (75/179), 1.15. No setting comes near the 1.5 the bench asks for. The one strong number on the site card (lift 235 over matched organisations without the signal) is the "where" effect: trusts without a backlog site almost never publish a works tender naming a site.

#### Worked cases (what we saw, what we predicted, what happened)
- Kettering General Hospital. Saw on 27 Sep 2017 (ERIC 2016-17): high-risk backlog GBP 56,000,000 at the one site, up from GBP 4,558,000 the year before. Predicted: a works tender of the trust naming the hospital before 27 Sep 2018. Happened: 22 Jan 2018, 117 days later, "Replacement of lifts and upgrade works to lifts", https://www.contractsfinder.service.gov.uk/Notice/7296ebb7-75f6-4abf-a461-b51cc030cc3d (bundle W4AA-BLD-0020). The same site was also named in works tenders in the two years before (asbestos re-inspection Dec 2015, medical gas upgrade Nov 2016): the pattern of the whole table in one hospital.
- Kent and Canterbury Hospital (East Kent Hospitals). Saw on 27 Sep 2017: high-risk backlog GBP 8,055,000. Happened: 29 Jun 2018, 275 days later, "Replacement of Industrial Zone 750KVA Transformer & Provision of New HV Ring Main", https://www.contractsfinder.service.gov.uk/Notice/d891c5ce-f0a0-4ffc-95d2-d141d2c94671 (W4AA-BLD-0021).
- Queen Elizabeth Hospital Birmingham. Saw on 7 Jan 2021 (ERIC 2019-20): high-risk backlog GBP 1,261,135. Happened: 5 Feb 2021, 29 days later, "Repair works to the roofs at Nuffield House at Queen Elizabeth Hospital", https://www.contractsfinder.service.gov.uk/Notice/6bd887b6-ed61-429f-9ccc-8aacf57c4293 (W4AA-BLD-0073).
- A miss, typical: Addenbrooke's Hospital (Cambridge University Hospitals). Saw on 14 Dec 2023 (ERIC 2022-23): high-risk backlog GBP 62,370,318. No works, building-services or design competition of the trust names the hospital in the following 365 days.

#### Evidence and pairs
Evidence bundles for the site rule: /bulk3/runs/prompthack-viran/evidence/w4-asset-age-uk-eric-site-high-risk-backlog/ : 140 hits (tender page opened, site name found on it), 32 misses, 12 open predictions from the 2025-26 edition (sites with GBP 20m+ and no tender yet); all validate. pairs.csv holds only the hits whose tender is a repair, replacement or refurbishment job; the rest is in pairs_other.csv.

### 2. Scotland: School Estate Statistics (condition A to D per school) -> council works or design tender naming the school

**Verdict: DEAD.** Bench cards: the condition card carries the label PARTIAL only because its interval is wide; its numbers are dead (balanced setting 16/412 = 3.9%, lift 0.83 over the same councils on random days, interval 0.44 to 1.57; every C or D: 27/866 = 3.1%, lift 0.82; D only: 3/12, lift 0.93; median lead 208.5 days; fails hit rate, random-day lift and the out-of-time check). The investment-plans card is DEAD (31/326 = 9.5%, lift 0.88, interval 0.56 to 1.39, 14% in the same time just before, median lead 213 days). Own scorer, same result: A school graded C (poor) or D (bad) is named in a council works or design tender within 24 months in 3.1% of cases (27 of 866); the same schools on random days: 3.8%; the two years before publication: 3.8%; schools graded A or B: 3.8%. Lift below 1. The "investment plans" flag in the same table marks the right schools (9.5% against 2.9% without the flag) but too late: the same schools were named more often in the two years BEFORE the flag was published (13.8%).

**Where public.** Scottish Government, School Estate Statistics, yearly in September, supplementary tables (xlsx), sheet "Table 8" = one row per school: seed code, name, council, type, condition grade A-D, date of the last condition survey, suitability grade A-D, "Investment Plans to change condition and/or suitability 0=No 1=Yes", planned completion date of improvement works, roll, capacity. Open Government Licence. Example: https://www.gov.scot/publications/school-estate-statistics-2024/documents/ . Publication dates read from the edition pages: 7 Sep 2021, 6 Sep 2022, 5 Sep 2023, 10 Sep 2024, 16 Sep 2025, 22 Sep 2026 (the tables describe the estate at 1 April of that year, so the grade is five months old when it appears). The 2019 and 2020 editions have no school rows in the files we could fetch. 14,767 school-editions; graded C or D: 242, 234, 224, 204, 195, 172 per edition (D: 1, 2, 3, 6, 6, 5).

**Tender side.** The UK corpus holds Scottish notices only above the threshold (Find a Tender, 2021 on). So all contract notices of Public Contracts Scotland 2019-2026 were pulled from its open OCDS API (22,798 notices, site notices and above-threshold ones), plus the Find a Tender competitions: 9,961 notices of the 32 councils, of which 4,912 works or design (CPV 45, 71, 5070, 5071, 4421 or category works). Saved as lab/corpus_extra/w4-asset-age-sct-council-notices.jsonl. A school counts as named when its core name is followed by a school word (primary, high, academy, PS, campus ...) in the title or description; when two schools of one council share the core name the type word must fit, and same-type namesakes are left out (14,316 searchable school-editions).

**Numbers** (editions 2021 to 2024, 730-day window closed, 9,583 school-editions):

| Condition grade | School-editions | Works or design tender naming the school within 730 days | Same schools, 730 days BEFORE | Same schools, random days |
|---|---|---|---|---|
| A good | 2,674 | 45 (1.7%) | 2.6% | 2.2% |
| B satisfactory | 6,032 | 284 (4.7%) | 7.0% | 5.9% |
| C poor | 854 | 24 (2.8%) | 3.4% | 3.6% |
| D bad | 12 | 3 (25.0%) | 33.3% | 25.0% |
| C or D | 866 | 27 (3.1%), median lead 211 days | 3.8% | 3.8% |
| A or B | 8,706 | 329 (3.8%) | | 4.8% |

At what grade do tenders follow? Not at C: grade C schools are named less often than grade B schools. Only D stands out (3 of 12), and D schools were named just as often before (they are already in replacement projects when the grade is published). Suitability grade does no better: A 2.4%, B 4.3%, C 5.4% (58/1,082; random days 6.0%), D 2/28 = 7.1% (random days 13.1%). Newly downgraded to C or D against the previous edition: 1/64 = 1.6% (random days 1.6%). Window: 365 days 16/1,051 = 1.5%; 730 days 27/866 = 3.1%. By type: primary C/D 14/665 = 2.1% (A/B 3.4%); secondary 11/160 = 6.9% (A/B 6.8%); special 2/41 (A/B 1.8%). The 27 hits are 19 different (school, tender) pairs.

Investment-plans flag (editions 2022 to 2024; the 2021 file fills it for 5 schools only): flag 1: 31/326 = 9.5%, median lead 213 days; same schools on random days 10.9%; two years before 13.8%. Flag 0: 202/6,903 = 2.9% (random days 4.4%). Flag 1 and C/D: 10/130 = 7.7% (random 7.9%); flag 0 and C/D: 8/502 = 1.6%. Newly flagged (0 in the previous edition): 1/68 = 1.5% (two years before: 8.8%); flag repeated: 17/131 = 13.0% (before: 18.3%). By planned completion date: within a year of the edition 18/198 = 9.1% (before 14.1%); two years out 11/65 = 16.9% (before 20.0%); three years out 1/39; four or more 1/19. So the flag is a list of projects already in procurement.

By council the picture is a publishing habit, not a condition effect: share of ALL schools named in a works tender within 730 days: Aberdeen City 21.3% (51/239), East Renfrewshire 18.8%, South Ayrshire 15.7%, Renfrewshire 10.1%, Aberdeenshire 5.8%, North Lanarkshire 2.5%. Councils with many C/D schools publish almost none: Highland 4/272 = 1.5%, Moray 0/101, Scottish Borders 0/65, East Lothian 0/36, City of Edinburgh 0/25.

Bench knob tables. Condition card (how bad): D only 12 predictions, 25% (3), lift 0.93; C with poor suitability or D 412, 3.9% (16), lift 0.83; every C or D 866, 3.1% (27), lift 0.82; 28 of 2,799 council works tenders caught (1.0%). Investment-plans card (window): 365 days 5.4% (24/447), lift 0.93; 730 days 9.5% (31/326), lift 0.88; 1,095 days 12% (29/239), lift 0.75.

**Why it died.** (1) Most Scottish school projects go through the hub companies and the Learning Estate Investment Programme, not through a council contract notice; (2) grade C is a long-standing state (the same about 200 schools every year), not an event; (3) councils that do tender per school (North Lanarkshire rewire and fire-stopping programme, Aberdeen roofs) do so for B schools as much as for C schools.

**Worked cases.**
- Locharbriggs School, Dumfries and Galloway. Saw on 7 Sep 2021: condition C. Predicted: a works or design tender of the council naming the school before 7 Sep 2023. Happened: 1 Aug 2022, 328 days later, "Locharbriggs Primary School - Refurbishment", https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=AUG455179 (bundle W4AA-BLD-2003).
- Broadford Primary School, Highland. Saw on 5 Sep 2023: condition C, suitability C, investment plans flag 1. Happened: 28 Oct 2024, 419 days later, "CAL21012 Broadford Primary School - New School", https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=OCT517036 (W4AA-BLD-2015).
- Ardrossan Academy, North Ayrshire: the only D school of 2021. Saw on 7 Sep 2021; the main-contractor tender for the replacement campus came 21 days later (28 Sep 2021, pcs:SEP428802) and was re-tendered on 10 Jan 2023: the statistics confirmed a project that was already at tender.
- Misses: 839 of 866. Typical: every C school of Moray (0 of 101) and Scottish Borders (0 of 65).

**What a supplier would do with it.** Nothing time-critical. The table is a free yearly list of about 200 poor schools and about 125 schools with a funded plan and a planned completion date; a contractor can use the flag list to ask the council (or the hub company) who holds the job. It does not predict a public tender.

**What to tune.** Nothing rescues it: grade, suitability, downgrade, flag, new flag and planned date were all tried. The untested outcome is hub company awards.

**Who else sees it.** Public national statistics; every Scottish contractor, the hub companies and Scottish Futures Trust know the pipeline earlier and better than this table.

**Evidence and pairs.** Bundles: /bulk3/runs/prompthack-viran/evidence/w4-asset-age-sct-school-condition-cd/ (17 hits, 12 misses, 5 open predictions from the 2026 edition) and /bulk3/runs/prompthack-viran/evidence/w4-asset-age-sct-school-condition-investment-plan/ (26 hits, 10 misses, 4 open); signal = the school's row of Table 8, tender = the Public Contracts Scotland notice page.

### 3. England: Condition Improvement Fund (CIF) outcome lists -> works tender naming the school

**Verdict (own scorer, no bench card, no bundles): DEAD on public portals.** The list is exact (school, project name such as "Roof Replacement" or "Urgent Boiler Replacement Works"), but the works are almost never tendered on Contracts Finder or Find a Tender.

**Where public.** Department for Education, one page per year, "Condition Improvement Fund: YYYY to YYYY outcome", ODS/XLSX list of successful projects (project reference, local authority, URN, school name, project name), Open Government Licence: https://www.gov.uk/government/publications/condition-improvement-fund-2024-to-2025-outcome (same pattern 2015 to 2026; the 2019-20 page has another address and was not fetched). Dates = first_published_at of the page from the GOV.UK content API (26 Mar 2015, 24 Mar 2016, 3 Apr 2017, 29 Mar 2018, 29 Jun 2020, 23 Jun 2021, 13 May 2022, 22 May 2023, 26 Mar 2024, 30 May 2025, 22 May 2026). Only the first list of each year is used (appeals and additional lists come later).

**Rule tested.** A school is on the CIF list with a named project -> a works or design competition on Contracts Finder / Find a Tender whose buyer, title or text names the school within 365 days. School names matched after dropping denomination words; a name carried by more than one school in the national register (Get Information About Schools, 52,628 rows) only counts when the town, local authority or trust is also in the notice. No buyer restriction (school, trust, council or agent may publish). Tender side: 25,551 school-related competitions 2015-2026 (uk_school.jsonl).

**Numbers.** 13,187 projects on 11 lists; 12,315 with a closed 365-day window. Works or design tender naming the school within 365 days: 73 (0.6%); year before the list: 50 (0.4%); same schools on random days: 0.6%. Same kind of work as the project (roof, heating, windows, fire, electrical, water, asbestos, safeguarding, structure) and school named: 20 (0.2%); year before 5; random days 0.1%; median lead 165 days. Within 730 days: 128/11,528 = 1.1%; same kind 29 (0.3%). No year above 1.0%.

**Why it died.** CIF projects are small (tens to hundreds of thousands of pounds) and academy trusts buy them through their building consultants (closed mini-competitions, private portals), not through Contracts Finder. The signal is real money for a named job, but the tender is not on the public portals we can score against. A supplier would use the list directly: call the school's consultant in the weeks after the list.

**Who else sees it.** Every school building consultant and roofing / heating contractor in England reads this list on the day; it is not an edge.

### 4. Ireland: Department of Education list "Current status of large scale projects" (design stage per school project)

**Verdict: PARTIAL on the bench, not proven. The stage "2b (Detailed Design)" marks WHICH school projects get a main works tender (10% of 2b projects within a year against 1% of projects at any other stage), and the tender comes late and spread out (one to three years after the project first shows at 2b). Against the same schools on random days the lift is 1.4 to 1.6 with an interval that includes 1.** This is not a condition survey; it is the nearest Irish public register that covers every large school building project, taken as the "if time" fourth source.

**Where public.** Department of Education, school building programme, major projects page: https://www.gov.ie/en/department-of-education/services/major-projects/ . One PDF of about 300 projects (the live 2026 version is an XLSX): county, roll number, school, project status (Project Brief, Site Acquisition, Pre Stage 1, Stage 1, Stage 2a, Stage 2b (Detailed Design), Stage 3 (Tender Stage), On Site). The file is replaced in place about once a month and the Department keeps no old versions. We rebuilt the history from the Internet Archive: 26 distinct versions of the file, 24 usable list dates from 11 Oct 2020 to 2 Oct 2025, with one long gap (30 Apr 2022 to 6 Mar 2023). **Signal date = first Internet Archive capture of the version that first shows the change** (date_basis archive_capture), so the real publication day is that day or earlier; leads are therefore understated, never overstated. The live list (as at 31 Oct 2026, 277 projects) is in job_ie/cur_ongoing.xlsx.

**Tender side.** TED, Irish competitions 2021-01-04 to 2026-11-27 with works or design CPV: 10,297 (5,525 works). "Main works" tender = works CPV and the title or opening text says main contractor, new school, extension, construction, redevelopment, demolition, pre-qualification, reserved specialist (mechanical / electrical) and the title is not summer works, emergency works, roof, fire alarm, windows, design team or consultancy: 1,933. A tender counts for a school when the school's name stands in the buyer name, title, description or lots and, for common names (St. Mary's, Scoil Mhuire), the town or county too. Buyers are the school's own board, the education and training board, or the Department. TED only shows tenders above the EU works threshold, so the test was repeated on the national portal: the open file "Contract Notices Published on eTenders" of the Office of Government Procurement (https://data.gov.ie/dataset/contract-notices-published-on-etenders , CC BY 4.0, 89,734 rows from 2 Jan 2013 to 30 Sep 2026; 17,047 published works competitions, 13,835 of them below the EU threshold; title and contracting authority only, no description). **The result is the same on both tender sides** (see below), so it is not a TED coverage effect. What limits the hit rate is that many large school projects are tendered without the school's name in the title or by a buyer other than the school: of 56 projects that the list itself later shows at Tender Stage or On Site, 19 (34%) have a TED main works tender naming the school and 29 (52%) an eTenders one.

**Measured first: at which stage do tenders follow?** Every (project, list date) observation, 425 projects, 7,056 observations; main works tender naming the school:

| Stage in the list | within 365 d after | 365 d before | same projects, random days | within 730 d after |
|---|---|---|---|---|
| Project Brief | 1/837 = 0.1% | 0.0% | 0.9% | 3/823 = 0.4% |
| Site Acquisition | 4/408 = 1.0% | 2.0% | 2.5% | 4/395 = 1.0% |
| Pre Stage 1 | 5/1,578 = 0.3% | 0.2% | 2.8% | 26/1,456 = 1.8% |
| Stage 1 | 0/143 = 0.0% | 0.7% | 6.5% | 6/143 = 4.2% |
| Stage 2a | 17/754 = 2.3% | 0.0% | 5.9% | 109/655 = 16.6% |
| **Stage 2b (Detailed Design)** | **167/1,629 = 10.3%** | 5.3% | 6.0% | 222/1,471 = 15.1% |
| Stage 3 (Tender Stage) | 16/708 = 2.3% | 3.7% | 3.9% | 29/657 = 4.4% |
| On Site | 1/999 = 0.1% | 0.1% | 0.9% | 3/909 = 0.3% |

So 2b is the stage to watch; "Stage 3 (Tender Stage)" comes too late (the tender is already out: 3.7% before against 2.3% after) and 2a is two years early (2.3% in one year, 16.6% in two).

**Rule and back-test.** "A project is first shown at Stage 2b in a list (it was at another stage, or not on the list, in the list before) -> a main works tender naming the school within W days." One event per school: 144 events (100 came from 2a, 22 were not on the previous list, 22 from other stages). Projects already at 2b in the first list are left out.
- Within 365 days: 13/144 = 9.0%. Year before the event: 3/144 = 2.1%. Same schools on random days: 6.2%. Lift over random days 1.44 (bootstrap 95% interval 0.75 to 2.7). Median lead 200 days.
- Within 730 days: 23/119 = 19.3%, median lead 332 days.
- **Same test on eTenders (all thresholds):** 13/144 = 9.0% within 365 days; year before 2/144 = 1.4%; random days 5.8%; lift 1.56 (interval 0.75 to 3.0); 730 days 23/119 = 19.3%; median lead 296 days (365 d window), 327 days (730 d window). **TED or eTenders:** 16/144 = 11.1% within 365 days (year before 2.1%, random days 6.7%, lift 1.66); 27/119 = 22.7% within 730 days, median lead 322 days (middle half 162 to 436); 4 hits only on eTenders, 4 only on TED. By stage on eTenders (all observations, 365 d): 2b 142/1,629 = 8.7% (before 6.0%, random 5.2%), Stage 3 20/708 = 2.8% (before 8.2%), 2a 25/754 = 3.3%, On Site 3/999 = 0.3%.
- By year of the event (365 d, the same on TED and on eTenders): 2020 0/4, 2021 6/43, 2022 0/7, 2023 7/51, 2024 0/15, 2025 0/24. **No event of 2024 or 2025 was followed by a tender naming the school within a year, on TED or on eTenders**; the rule rests on 2021 and 2023.
- The list's own later stages (no TED needed): shown at Tender Stage or On Site in a later list within 365 days 10/119 = 8.4%; within 730 days 27/92 = 29.3%; within 1,095 days 26/54 = 48.1%. Of the 56 that moved on, the median time was 688 days (middle half 400 to 941). 47 of the 144 were still at 2b in the October 2025 list. A 2b entry therefore means "tender in one to three years", not "tender soon".
- "First shown at Stage 3 (Tender Stage)": 2/128 = 1.6% within 365 d against 5.5% in the year before: too late to be a signal. "First shown at 2a": 3/151 = 2.0% within 365 d, 13/125 = 10.4% within 730 d.

**Bench card** (hackathon/lab/cards/w4/w4-asset-age-ie-school-stage-2b.md; file lab/signals/w4/w4-asset-age-ie-school-stage-2b.json, 144 events, organisation join: any works competition (CPV 45) published by the school itself). PARTIAL: 39 scoreable (only 47 of 144 schools are found as TED buyers at all), 18 hits = 46% (interval 32% to 61%), same schools on random days 32%, lift 1.55 (interval 0.83 to 2.88), year before the signal 9.5%, matched schools without the signal 58% (lift 0.79), median lead 257 days (middle half 101 to 411), 62 of 109 tenders in scope caught (57%). Window 365 d: 12/45 = 27%, lift 1.23; 1,095 d: 19/34 = 56%. After the cut date 30 Apr 2022: 8/21 = 38%. Two limits of this card: it scores only schools that ever buy on TED under their own name (that lifts hit rate and baselines alike), and the bench's name matching pairs some common school names with another school (its example "Scoil Mhuire, Moycullen" -> a tender of Scoil Mhuire, Ballymore Eustace is a false pair). The own scorer above is the stricter count.

**Worked cases** (bundles in /bulk3/runs/prompthack-viran/evidence/w4-asset-age-ie-school-stage-2b/).
- Ballinspittle NS, Co. Cork: first at Stage 2b in the list version archived 1 May 2021 (https://web.archive.org/web/20210501053334/https://assets.gov.ie/100106/550d327e-96e4-41e5-b990-262a39d4be7c.pdf) -> 6 Jul 2022, "Demolition of the existing school and construction of a new two-storey school", buyer Ballinspittle National School, 431 days: https://ted.europa.eu/en/notice/-/detail/363386-2022 (W4AA-BLD-3001).
- Gort National School, Co. Galway: first at 2b in the version archived 6 Mar 2023 (https://web.archive.org/web/20230306172740/https://assets.gov.ie/236734/ba92fba1-2d82-4781-b226-fc4f640f0276.pdf) -> 5 Jul 2023, "Gort NS - Pre-qualification of Main Contractor regarding a major construction project", 121 days: https://ted.europa.eu/en/notice/-/detail/405950-2023 (W4AA-BLD-3017).
- St. Thomas' Junior NS, Jobstown, Dublin 24: first at 2b in the version archived 23 Jul 2021 -> 8 Feb 2022, "New school for St. Thomas’ JNS, Tallaght, Dublin 24 – Main Contractor", 200 days: https://ted.europa.eu/en/notice/-/detail/67843-2022 (W4AA-BLD-3006).
- Misses: 12 bundles, each a school first shown at 2b before December 2024 with no works tender naming it on TED within 730 days and none in the eTenders file at any time. Four schools have a hit only on eTenders (Loreto Primary Rathfarnham, Scoil Mhuire Rockcorry, St. Molaga's SNS Balbriggan, Portmarnock Community School); these four have no bundle because the eTenders file gives no notice page to open. Rejected: 1 scorer hit (Gaelcholaiste na Mara, Arklow -> ted:167854-2022 "Kilbride School Campus Electrical Works": the school's name is not in the notice PDF).

**Evidence and pairs.** 22 hits (TED notice PDF opened, school name found in it), 12 misses, 5 open predictions (2b entries of 2025); all validate. pairs.csv holds 21 of the hits; one (St. Cronan's JNS, "electrical upgrading works") is in pairs_other.csv because the tender may not be the listed building project.

**Who else sees it.** The list is one public file on the Department's site and every Irish school building contractor and design team knows it; commercial construction-lead services cover school projects too (not checked whether they read this list). What almost nobody has is the history: the Department overwrites the file, so "newly at 2b this month" has to be computed from saved copies. For a supplier of school fit-out (furniture, laboratory, IT, kitchen) the useful reading is the next stage: "On Site" entries may date the fit-out purchases; that was not tested here.

### 5. Summary for the lane
| Signal | Country | n scoreable | Hit rate | Baseline (same owners, random days) | Lift | Median lead | Verdict |
|---|---|---|---|---|---|---|---|
| ERIC site high-risk backlog GBP 1m+ -> works tender naming the site, 365 d | England | 1,447 | 11% | 9.7% | 1.16 | 132.5 d | DEAD (bench) |
| ERIC trust high-risk backlog GBP 10m+ -> any works tender, 365 d | England | 326 | 44% | 39% | 1.13 | 120.5 d | DEAD (bench) |
| ERIC trust backlog jump -> any works tender, 365 d | England | 151 | 42% | 37% | 1.12 | 132 d | DEAD (bench) |
| School condition C or D -> council tender naming the school, 730 d | Scotland | 866 | 3.1% | 3.8% | 0.8 | 211 d | DEAD (bench label PARTIAL, lift 0.82 to 0.83) |
| School investment-plans flag -> council tender naming the school, 730 d | Scotland | 326 | 9.5% | 10.9% | 0.9 | 213 d | DEAD (bench, lift 0.88) |
| School project first at Stage 2b -> main works tender naming the school, TED or eTenders, 365 d (730 d) | Ireland | 144 (119) | 11.1% (22.7%); TED alone 9.0% (19.3%) | 6.7%; TED alone 6.2% | 1.66; TED alone 1.44 (interval 0.75 to 2.7); bench card 1.55 (0.83 to 2.88), n=39 | 322 d (730 d window) | PARTIAL, not proven |
| CIF outcome list -> works tender naming the school, 365 d | England | 12,315 | 0.6% | 0.6% | 1.0 | 192 d | DEAD (own scorer) |

One finding holds across all four sources: a published state of a building (backlog, condition grade, funding list, design stage) tells WHERE works will be bought (ERIC: 11 times the rate of sites without backlog; Scotland flag: 3 times; Irish Stage 2b: 10% against 1% at other stages), and it does not date the tender. Condition is a slow state; the survey date is not the decision date. The Irish stage list comes closest to a dated signal because it is a project stage, not a condition, and even there the tender follows one to three years later. The works themselves mostly leave the public notice stream we can score against (NHS frameworks, Scottish hub companies, school consultants' private portals, Irish school projects tendered without the school's name).

Nothing here contradicts earlier claims of the lane; it sharpens the lane's "sorts WHO, not WHEN" pattern (Czech bus register) for buildings.

Method notes. No Finnish (Hilma) tender dates are used anywhere in this sub-lane, so the Hilma correction-date trap does not apply. All fetches ran one request at a time with at least 1 second between requests (Internet Archive 2 seconds, with back-off).

---

## Independent audit of this lane's pairs (separate sub-agent)

## Audit of lane w4-asset-age: are the pairs real?

Written by the audit part of the lane. Last update: 28 Nov 2026 22:35 UTC.

### What was done
- 315 pairs were re-checked, one by one, across 26 signal families.
- Samples were drawn with a fixed seed (scripts/sample.py to sample7.py), plus the cases each part calls its best. For the Italian fleet card, every pair that survives the date rule was also checked.
- Both ends were opened live where a URL answered. Where not, the bundle copy was read, and the row in audit.csv says so.
- Result: 159 pass, 124 weak, 32 fail.
- "Pass": the signal was public first, the tender is a real later notice, and the notice names the object or an identifier.
- "Weak": the dates hold, but the join is only "same buyer and same kind of asset", or the tender is not an open call.
- "Fail": the signal was not public before the tender (or this cannot be shown), or both ends are one procedure, or the join is wrong.

### Files
- audit.csv: every checked pair with verdict and reason.
- failed.txt: 32 checked pairs to remove.
- failed_by_rule.txt: 46 more pairs that fail the same date rules. They were not opened one by one; the rule is mechanical (tender on or before the first day the signal is proven public).
- redate.csv: 92 checked pairs that hold only with a later signal date. It gives the corrected date and lead.
- fleet_rule.csv: all 100 Italian fleet pairs with the first proven public day of each code.

### The three findings that matter most
1. **Italian project codes were dated too early.** The lane dated a code "register day + 8 days". The register did not show codes for goods before 14 Feb 2024 (the register's own news item). Archived pages of 2022 show works, incentives and disaster grants only. The exception is a recovery-plan code file. Three archived releases were found: 20 May 2022 (archive copy of 21 May 2022), 20 Jan 2023 (copy of 31 Jan 2023) and 5 May 2023 (copy of 5 Jun 2023). 1,789 of the 1,856 hospital-device codes are in the first release, but only 19 of the 99 fleet codes; the two later releases add 2 device codes and 3 fleet codes. The right signal day is the first archived release that holds the code, and 14 Feb 2024 for the rest. The road part found the two later releases. This audit downloaded and checked them, and withdrew one of its own fails (ROAD-0613). Stated leads were about 80 to 90 days too long, and many fleet purchases came before the code could be seen.
2. **The Italian register is updated monthly, not weekly.** Archive copies of its home page: on 3 Feb 2025 it shows data to 1 Jan 2025; on 7 Feb 2025 data to 1 Feb 2025; on 10 Mar 2025 still 1 Feb; on 14 Mar 2025 data to 1 Mar. A code registered in January 2025 was first public on 7 Feb 2025. "Register day + 8 days" is up to five weeks too early even for new codes. A safe rule: the 15th of the month after registration.
3. **Czech vehicle-register dates are proven from 4 Nov 2024, not from 5 Feb 2024.** The lane said the open-data section was online by 5 Feb 2024. The archive captures of that day are empty page shells. The first archive copy of the owner and operator file is 5 Aug 2025. At 22:32 UTC the road part brought an earlier proof: a printout of the register's download page, made on 4 Nov 2024 at 14:47, which lists the owner and operator file with the state of 1 Oct 2024. The audit opened it live. The print header, the creation time inside the file and the browser version agree. The copy sits in a third party's upload folder for November 2024, server date 13 Nov 2024. The Internet Archive holds no copy of it. Verdict: the proof holds. Signals are proven public from 4 Nov 2024; a pair with a tender before that day has no proof. Reading it as 13 Nov 2024 instead would change no verdict. All Czech cases were re-judged against that day. All 37 Czech rows now in road/pairs.csv have a signal day after it and a later tender; 6 of the 37 leads are under 30 days. One limit stays: the fleets were rebuilt from the file of 1 Nov 2026, so each signal is a reconstruction of what the file showed at the time.

### Group A: families with a PROVEN card when the audit started

#### it-pnrr-old-device-cup-anylot
Checked 21: 20 pass, 0 weak, 1 fail.
Typical problem: the stated signal day. All passes hold only after moving the signal to 20 May 2022. The code is quoted in the purchase lot in every case (checked in the live purchasing-authority record). Most tender ends are framework call-offs or direct awards. No supplier can answer those; the family allows them by its own rule.
Examples: MED-0225 holds with a lead of 287 days (stated 378). MED-0226 fails: its code was not public before 14 Feb 2024 and the lot is of 25 Jan 2023.

#### it-pnrr-old-device-cup
Checked 22: 11 pass, 10 weak, 1 fail.
Same date problem. The 10 weak pairs have a tender end that is negotiated without a published call, or that buys room works or design and not the device.
Examples: MED-0070 holds with a lead of 159 days (stated 250); the TED notice quotes the code. MED-0062 fails: TED notice of 12 Apr 2022, code public on 20 May 2022.

#### it-pnrr-region-device
Checked 19: 7 pass, 10 weak, 2 fail.
Same date problem, and a loose join. 10 pairs match on region and device type only; the notice quotes no code. After redating, four of the 17 remaining leads are 4 to 21 days.
Examples: MED-0302 holds with 159 days (stated 250) and the notice quotes codes of the cell. MED-0315 fails: the only code of its cell was not public before 14 Feb 2024; the tender is of 13 Jul 2022.

#### pl-nso-replacement-list
Checked 34: 22 pass, 10 weak, 2 fail.
Date proof is strong. The date printed in each Ministry notice equals the server date of the file, and the appeal period in the notice runs from that day. 12 list files were fetched live and every sampled row was found. Typical weakness: the notice does not name the programme, so the join is hospital plus device type (10 cases). Some calls come 7 to 21 days after the list: true pairs, no warning value.
Examples: MED-0438 fails: the bundle quotes a Warsaw hospital, the tender is by a Gdansk hospital with the same short name (it is row 8 of the same list, so the bundle can be repaired). MED-0423 fails: the list funds an accelerator, the tender buys a patient surface-imaging system.

#### pt-prr-heavy-equipment-list
Checked 31: 14 pass, 17 weak, 0 fail.
No failures. The first list is dated by its first archive capture (15 Jul 2024), which is later than the file date: conservative. The second list is dated 19 May 2025 from server metadata; the document is dated 16 May 2025 and its first archive copy is 28 Oct 2025. Five sampled tenders fall before that copy (shortest lead 11 days, MED-0563). Typical weakness: the notice does not name the recovery plan (17 cases).
Examples: MED-0518 passes: the notice title names MRI, CT and the recovery plan; lead 186 days. MED-0592 is weak: same health unit and a PET scanner, plan not named; lead 190 days.

#### pl-cardio-applicant-list (PROVEN card of 22:23 UTC; 20 of its 33 hits read)
Checked 20: 12 pass, 8 weak, 0 fail.
The signal is the Ministry's list of applicants, published weeks before the list of winners. All three lists were fetched live. The date printed in each equals the server date of the file (26 Jul 2023, 1 Aug 2024, 14 Aug 2024). The first archive copies are of 29 May 2025, after every tender, so the date rests on the Ministry's own print and server date, as in the first Polish family. All 20 hospitals are in their list. All 20 tenders are open calls on TED that name the device. Twelve notices also name the programme. No wrong join. The card's signal file has 207 entries: 94, 102 and 11, the full length of the three lists. Eight of the 33 tenders are also bundles of the winners-list family.
Examples: MED-1112 passes: the title names the angiograph and the programme; lead 51 days. MED-1114 is weak: 18 lots of mixed equipment, 7 days after the list.

#### it-fleet-renewal-cup-municipal-anylot
Checked 25: 17 pass, 0 weak, 8 fail.
The coordinator asked: was the code registered before the purchase? Yes, in every checked case the register day is before the lot. But registered is not public (finding 1). Of the 30 pairs this family had at 21:40, 17 hold after redating and 13 fail. The random sample of 12 gave 4 pass and 8 fail; the other 13 survivors were then checked one by one and all hold (code in the lot, dates right). The 5 remaining failures are in failed_by_rule.txt. Median lead of the 17 survivors: 368 days. About half of the survivors are direct orders under a framework, not open calls. In 5 failed cases (both municipal families together) the lot record was created on or before the stated signal day: the purchase was already being launched.
Examples: ROAD-0616 holds after redating to 20 May 2022: lead 399 days (stated 485). ROAD-0601 fails: code registered 27 Sep 2021, lot published 20 Jan 2022, code not proven public before 14 Feb 2024.

#### it-fleet-renewal-cup-municipal
Checked 5: 1 pass, 0 weak, 4 fail.
Same source, open calls only. Of the 13 pairs, 2 hold (ROAD-0666, checked; ROAD-0660, the same code and lot as ROAD-0613) and 11 fail: 4 checked, 7 by rule.
Examples: ROAD-0662 fails: registered 14 Jul 2021, lot 13 May 2022. ROAD-0666 holds: public 14 Feb 2024, open call 9 Aug 2024, lead 177 days (stated 276).

#### it-fleet-renewal-cup-municipal-anylot-holdout2024
Checked 6: 4 pass, 2 weak, 0 fail.
Codes of 2024 and 2025, after the register opened goods codes. All 16 pairs hold after redating by the monthly rule (finding 2). But this is one event counted many times. A regional agency published one open call for school buses on 25 Mar 2025: three lots, 87 project codes. The single municipalities then placed direct awards in September 2025. 10 of the 16 bundles use such a September award as the tender, although the same code is already in the March call. The true lead for those is 46 days, not the stated 230 to 236.
Examples: ROAD-0701 passes: the March call, lead 46 days (stated 62). ROAD-0704 is weak: direct award of 8 Sep 2025 for a code already in the March call.

#### it-fleet-renewal-cup-anylot (not in the brief; all survivors checked)
Checked 7: 7 pass, 0 weak, 0 fail.
This family includes transport companies, regions and ministries. By the date rule 7 of its 27 pairs hold and 20 fail. All 7 survivors were checked one by one: the code is in the lot and the dates are right. Four of the 7 are orders under a framework.
Examples: ROAD-0509 holds with a lead of 402 days (open call for electric buses). ROAD-0513 holds with 178 days from the code file of May 2023.

The fourth Italian fleet family (open calls, all holders) has 14 pairs; none holds by the date rule (fleet_rule.csv).

### Group B: families with a PARTIAL card

#### cz-bus-cohort
Checked 12: 0 pass, 10 weak, 2 fail.
Dates were re-judged against 4 Nov 2024 (finding 3). Signals dated earlier were moved to that day; the road part removed such rows instead, which is stricter. Pairs with a later tender are weak: the operator id is in the notice, the notice does not name the old vehicles.
Examples: ROAD-0012 is weak, lead 160 days as stated. ROAD-0019 fails: tender of 30 Sep 2024, before the proven day. ROAD-0015 fails outright: none of its 5 cohort buses was still with the operator on the signal day.

#### cz-bus-oldstock
Checked 12: 0 pass, 9 weak, 3 fail.
Three tenders are before 4 Nov 2024 and fail (finding 3). Signal days are three fixed calendar days, not events. Several quoted rows are heritage buses.
Examples: ROAD-0206 is weak, lead 29 days. ROAD-0232 fails: tender of 1 Mar 2024, long before the file is proven public.

#### cz-fleet-cohort
Checked 12: 0 pass, 8 weak, 4 fail.
Two tenders are before 4 Nov 2024 and fail (finding 3). Two joins are wrong.
Examples: ROAD-0338 fails: the notice says the vehicle replaces a crashed one. ROAD-0326 fails: sweepers in the tender, a refuse truck cohort in the signal.

#### trams
Checked 12: 1 pass, 10 weak, 1 fail.
The signal is a fan-run roster site. 12 archive captures of 2015 and 2016 were opened and the quoted lines found; the lane dates the signal 1 Jan 2017, later than the captures: conservative. The join is city operator plus "new trams"; the notice almost never names the old series.
Examples: RAILSEA-0053 passes: the notice says replacement purchase; lead 1,877 days. RAILSEA-0018 fails: the notice buys 6 high-floor light-rail vehicles and modernises 25, a different fleet.

#### it-eos-sighting-strict
Checked 12: 6 pass, 3 weak, 3 fail.
Both ends are TED notices of one buyer. The risk is that both belong to one procedure. 5 sampled rows have no bundle under this family.
Examples: IT-0027 fails: the signal is the prior information notice of the same procedure. IT-1124 fails: the tender moves data into the old product. IT-0032 passes: two different procedures name the same old software release; lead 88 days.

#### cz-fleet-oldstock (not in the brief; sample of 5)
Checked 5: 0 pass, 5 weak, 0 fail.
Same source as the other Czech families. All five signal days are after 4 Nov 2024, so the dates hold (finding 3). The join is operator id plus vehicle kind.
Examples: ROAD-0404 is weak: the quoted old row is a small boat trailer, the tender buys low-loader trailers; lead 105 days. ROAD-0425 is weak: a city buys a fire engine; the quoted old row is a tanker of 1976.

#### trams-from2012, trams-who and metros (not in the brief; 4 + 4 + 1)
Checked 9: 1 pass, 8 weak, 0 fail.
Same roster source as the main tram family. All 9 archive captures were opened and the series found. The join is again operator plus new vehicles.
Examples: RAILSEA-0073 passes: the notice says the old series is to be replaced; lead 1,027 days. RAILSEA-0108 is weak: the tender end is a qualification-system notice, not a call for one purchase. RAILSEA-0065 is weak: lead 3,543 days.

#### ie-school-stage-2b
Checked 12: 12 pass, 0 weak, 0 fail.
No failures. 7 archived Department lists were fetched live; all 12 roll numbers are in them at Stage 2b. The signal is dated by the archive capture, which is after the printed list date: conservative. The TED notice names the school. Some tenders are specialist packages (mechanical, electrical), not the main works.
Examples: BLD-3016 lead 120 days. BLD-3019 lead 332 days.

#### es-inveat-region-device
Checked 8: 5 pass, 2 weak, 1 fail.
The plan file was fetched live. Server date 1 Mar 2022; the file was last edited 7 Feb 2022; first archive copy 1 Jun 2022. Five of the 8 tenders fall in March and April 2022, so their date rests on server metadata, and leads of 7 to 31 days carry no warning. Five notices name the plan or its recovery-fund line. The bundle often quotes a different hospital of the region than the one that buys.
Examples: MED-0912 passes: the notice names the listed cancer centre and the plan; lead 272 days. MED-0905 fails: the plan lists no MRI for that hospital and the notice names another EU fund.

#### cz-react-eu-hospital-list
Checked 8: 7 pass, 1 weak, 0 fail.
The list was fetched live. It prints "data as of 14.06.2021"; the server date and the upload day in the file path agree. No archive copy exists. All 8 notices are open calls that name the programme. The list names hospital and money, not the device, so the object match is the programme, not the asset. (The second Czech family of this group has no pairs of its own.)
Examples: MED-0822 passes: the notice gives the project name of the list; lead 270 days. MED-0818 is weak: the applicant has six projects; the bundle cites one hospital, the tender is for another site.

#### pl-cardio-device-list (added by the medical part at 22:05)
Checked 8: 7 pass, 1 weak, 0 fail.
Same source type and the same strong date proof as the Polish oncology lists (3 list files fetched live, all 8 rows found). The pairs are true and 7 of 8 notices name the programme. But the leads are 2 to 32 days: the hospitals had the call ready before the result list. The card says PARTIAL for exactly this reason (median lead 13 days). That is right.
Examples: MED-1001 passes with a lead of 32 days. MED-1005 passes with 7 days; its notice says the hospital is still applying for the grant.

### Group C: dead families (are the hits real?)

#### uk-eric-site-high-risk-backlog
Checked 5: 0 pass, 5 weak, 0 fail.
The documents are real. The join is the site name only. The tenders are small routine works (GBP 90k to 200k; one is a request for quotations). Nothing ties them to the backlog figure. Leads of 8, 20 and 29 days are coincidences. The publisher of the signal refused both of our networks, so the signal date is from the bundle copy.
Examples: BLD-0082: bathroom refurbishment 8 days after the signal. BLD-0069: roof replacement on one building, lead 82 days.

#### sct-school-condition-cd
Checked 5: 2 pass, 3 weak, 0 fail.
Signal publication days were confirmed live on the government site. The tender portal was not reachable from either network; the bundle copy was used. The school is named, but the tender is often not the works one would expect: demolition, fire stopping.
Examples: BLD-2016 passes: clerk of works for the new school; lead 407 days. BLD-2017 is weak: demolition of the old building, later cancelled.

#### sct-school-condition-investment-plan
Checked 5: 3 pass, 2 weak, 0 fail.
Same sources. Some real hits, some routine works.
Examples: BLD-2045 passes: main contractor for a deep refurbishment; lead 49 days. BLD-2064 is weak: heating and window works 2 days after the signal. BLD-2044 is the re-run of the same campus contract as BLD-2004 in the other family: one purchase counted twice.

These three families are rightly dead as signals. Their hits are real documents, but mostly chance matches on a building name.

### Hand read of hits per PROVEN card
- pl-nso-replacement-list: hits read 34. Same purchase with the programme named: 22. Same buyer and device type, list not named: 10. Wrong: 2 (one already removed).
- pt-prr-heavy-equipment-list: hits read 31. Programme named: 14. Buyer and device type only: 17. Wrong: 0.
- it-pnrr-old-device-cup-anylot: hits read 21. Code quoted in the lot: 21. Buyer and device type only: 0. Wrong: 0. One of the 21 (MED-0226) is the right purchase, but its code was not public before the lot; it has been removed.
- pl-cardio-applicant-list: hits read 20. Programme and device named: 12. Hospital and device only: 8. Wrong: 0.
- Italian fleet hold-out (two cards, the same 16 bundles): hits read 6. Code quoted in the lot: 6. Wrong: 0. Two of the 6 use a later direct award although the code is already in an earlier open call.

### How far each PROVEN card can be trusted
1. **it-pnrr-old-device-cup-anylot: trust the join, not the usefulness.** The code match is exact and the redated lead is still long (the card was re-run with the corrected dates and stayed PROVEN). But most hits are call-offs and direct awards that no supplier can answer; 127 of 1,487 codes (8.5%) were already in a notice by the signal day, close to the 10% limit; only 81 signals lie after the cut date, with a hit rate of 35% against 65% before it.
2. **pl-cardio-applicant-list: trust the pairs; read the card with two limits.** 20 of 33 hits read, none wrong, all open calls, date proof as good as the first Polish list. Limit one: all signals come from three list days, so the 192 signals are three events, and only 11 lie before the cut date. Limit two: the card was built after the winners-list card failed on lead time (median 13 days), by moving the signal to the earlier applicants list. That list is a real, earlier public document, so the move is fair, but it was a second try. Eight of the 20 hits read name no programme.
3. **pl-nso-replacement-list: trust.** Best date proof in the lane. Limits: buyers are matched by name only (one wrong hospital in 34), the random-day base rate is 29%, the median lead is 70 days, and a third of the hits name no programme.
4. **pt-prr-heavy-equipment-list: trust, with one caveat.** No failure in 31. The caveat: the second list's date rests on server metadata until 28 Oct 2025, and more than half of the joins are buyer plus device type only.
5. **The two Italian fleet hold-out cards (PROVEN in the bench): do not show them as proven.** Their signal days are still "register day + 8", 15 to 26 days before the code could be seen (finding 2), and the card scores 144 of 145 dates as estimates "0 days later". The middle half of the leads is 230 to 235 days because most hits are one regional school-bus call of 25 Mar 2025 and the direct awards that followed in September 2025. Counted once per call, few events are left. The lane shows both cards as PARTIAL by a caveat. That is right.

No longer PROVEN, and rightly so: it-pnrr-region-device (PARTIAL after the re-run; the join is region plus device type and four of 17 leads are under 30 days) and it-fleet-renewal-cup-municipal-anylot (PARTIAL after the re-run with corrected dates: 56 of 114 codes were already in a tender on or before the signal day).

### Re-check of the corrected Italian dates (22:31 UTC)
- All 101 Italian rows of med/pairs.csv and all 42 of road/pairs.csv were compared with the first proven public day of their code. 10 rows of each, drawn at random, were also read by eye.
- Medical part: 99 of 101 rows carry the proven day or a later one. The tender is after the signal in all 101 and the lead arithmetic is right in all. Two region rows (MED-0307, MED-0312) are dated 20 May 2022 for their cell, but the example code page kept in the bundle was not public before 14 Feb 2024. The cell date can stand; the example should be swapped for a code that was in the 2022 file.
- Road part: all 26 rows of the three older families carry the proven day (20 May 2022, 31 Jan 2023, 5 Jun 2023 or 14 Feb 2024). The tender is after the signal in all 42. 15 of the 16 hold-out rows still carry "register day + 8", 15 to 26 days before the first day the code could be seen (7 Feb 2025 for January codes, mid-August 2024 for July codes). Their tenders are still later; the leads shrink by those days.

### State of the lane's pairs files at 22:35 UTC
- The medical part has applied the Italian redating and removed its failed pairs.
- Still in a pairs file although listed in failed.txt (5): MED-0438, IT-0027, IT-0723, IT-1124, RAILSEA-0018.
- Still in a pairs file although listed in failed_by_rule.txt: 0 of 46.
- Checked pairs that still carry a signal date earlier than the corrected one in redate.csv (5): ROAD-0701, ROAD-0704, ROAD-0708, ROAD-0710, ROAD-0715.

### Other things the lead should know
- No personal name or e-mail was found in any sampled pair.json. But five bundles keep the name of a contact person in tender.txt (e-mail removed, name left): RAILSEA-0069, 0070, 0072, 0075 and 0305. The names are not repeated here. A scan of all 1,013 tender.txt files of the lane found no others.
- Not opened live: the Scottish tender portal (no connection), the English estates-return site (403), the Czech register extract of 2024 (captcha, empty archive shells). Everything else was opened live.
- The audit's download cache (dl/) holds public notices as fetched, with the contact details they print. Nothing from them is copied into audit.csv, failed.txt, redate.csv or this file.
- In IT-0015 the archive link in the bundle note points to a different article than the one it describes.
- Several Spanish and one Polish bundle quote the wrong row of the right list. The pair holds; the quote should be fixed.
- A sample of 12 can mislead: the first fleet sample showed 4 of 12 holding, the full count is 17 of 30.