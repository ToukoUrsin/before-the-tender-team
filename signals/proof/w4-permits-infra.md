# w4-permits-infra: permits, impact assessments and plans as early signals for public works tenders

Lane w4-permits-infra, wave 4. Updated 00:30 UTC, 29 Nov 2026. Verdict per signal = the bench card's verdict (cards in hackathon/lab/cards/w4, files w4pi-*), except where the lane's own hand reading does not support the card: those rows say so and have a caveat file in hackathon/wave4/caveats. Pairs: w4-permits-infra-pairs.csv. Evidence bundles: /bulk3/runs/prompthack-viran/evidence/w4pi-*/ (1664 hits, 866 misses, 417 open predictions).

**In one paragraph.** A public works project leaves dated public records before its tender: the impact assessment, the plan on display, the land notice, the permit, the approval. We took complete lists from the registers below (Spain, Portugal, Czechia, Germany, Austria, Denmark, Finland, Sweden, France, United Kingdom, Ireland, Italy, Netherlands, Slovakia, Belgium, Poland) and looked for the works tender of the same project. Result: the step where the project is put on public DISPLAY leads the works tender by 6 to 15 months in every country where both ends could be joined, and passes the bench where both ends print the same project key or name (Spanish rail and roads, Spanish state water works, Catalan water works, Portuguese consultations; the strongest card is the Spanish state water display notice: 105 of 252 followed by the works call within two years against 5.4% on random days, median lead 205 days). 9 cards stand as PROVEN after a hand check of 316 hits and the baseline checks; 8 more that the bench marked PROVEN are shown as PARTIAL (see the check below). The FINAL step (plan adopted, permit granted, expropriation) is coincident in Denmark, France and for Spanish expropriations, but it leads in Finland and Germany, where the builder waits for the approval and then tenders within days to months (Finland with a strict name join: display 39 of 188 followed against 8.1% on random days, median lead 291 days; approval 43 of 169 against 7.4%, median lead 114 days; hand reading keeps 15 and 16 of 20 hits as the same job, so both are shown as PARTIAL). The Netherlands repeats the pattern on a small scale (display announcements: 26 of 447 followed by a named works call within a year against 6 of 295 in the year before; final announcements: 14 of 930 against 19 of 625), and no Dutch card is above PARTIAL because most water-board works never reach TED. The earliest step (impact assessment) is 1 to 5 years ahead and names the project, but only about 1 signal in 10 is followed by an open works call (Czechia, Finland, Germany, Flanders; Slovakia is the best of them with 51 of 377 screening notices followed against 3.5% on random days and a median lead of 293 days, PARTIAL because the rate falls after the cut date), and nationally significant projects in the United Kingdom are not followed more often after the application than before it. In Ireland the planning-board application names the scheme a median of more than two years before the works tender, too long for a two-year window; a hospital planning application names the department about a year before its works tender, and a school planning application names the extension about 17 months before its works call (60 hand-read pairs), but neither beats random days on the bench. A regional gazette repeats the Spanish pattern: Andalusian water projects on display are followed by the works call in 29 of 70 cases against 3.9% on random days, median lead 342 days (PARTIAL: 26 of 49 before the cut date, 3 of 21 after, partly because the gazette withdraws notice texts after six months). Polish hospital building permits (2,068 permits from 2021 in a register of 5.2 million rows) do not lead the works call (a works call within 180 days: 61.5% after the permit, 61.8% before) and give equipment sellers an account list rather than a date (equipment calls grow about 1.3 times faster at hospitals with a permit for a larger job, mostly in years 2 and 3). Grid links are the weak spot: the German grid register and the Dutch gazette list every permission step of every line, but three of the four German operators and TenneT in the Netherlands award line works inside closed qualification systems, so only 50Hertz shows the pattern (6 of 10 display signals followed by a works call naming the section within 36 to 210 days, none in the window before). Most of the works tenders that follow are below the EU threshold: adding the national notice lists (Finland, Spain, Germany) raised the hit rates by half to double.

## Check of the PROVEN cards (lead's instruction of 22:15 UTC)

The bench marked 17 cards of this lane PROVEN. For each one that leads on the window before I read 20 hits by hand (all hits where fewer), and for all of them I checked whether early stray rows in the tender file lower the random-day baseline and whether a first-sighting rule makes the baseline empty by construction. 316 hits were read in all. 9 cards stand as PROVEN. 8 do not hold on this lane's check; 4 cards scored without a baseline also have a caveat. The caveat files are in `hackathon/wave4/caveats/`; the card files are unchanged.

**Cards that do not hold (shown as PARTIAL), this lane's check.**

| Card | On the card | Why it does not hold |
|---|---|---|
| w4pi-es-boe-rail-expropriation-placsp | PROVEN | The step comes after the tender, not before it: 40 of 193 expropriation notices (20.7%) are followed by the works call within the window, but 74 of 189 (39.2%) already had the matching works call in the same window before the notice. Use the public display step (w4pi-es-boe-rail-land-display-placsp) instead. |
| w4pi-es-boe-statewater-approval | PROVEN | Too few cases to show the lift once the thin early part of the tender list is left out: 15 of 45 followed, 3 of 30 in the same window before, so the lower end of the lift is about 1.0 (the matrix lane estimates 12.0 against random days with a lower end of 1.03, against 24.1 on the card). All 15 hits read by hand are the same purchase, but 4 of them come less than 30 days after the approval. |
| w4pi-fi-roadplan-approval | PROVEN | The join is too loose: of 20 hits read by hand, 16 are the same job, 2 are doubtful and 2 are another contract. With the strict join (w4pi-fi-roadplan-approval-strict) the bench gives PARTIAL: 43 of 169 (25%), lift 3.3, but the rule does not hold after the cut date (36 of 119 before 2023-10-11, 7 of 50 after). 7 of the 33 bundled hits come 9 days or less after the approval. |
| w4pi-fi-roadplan-consultation | PROVEN | The join is too loose: of 20 hits read by hand, 14 are the same job, 1 is doubtful and 5 are another contract. 61 of 331 (18.4%) on the card becomes about 13%, against 9.7% on random days and 9.2% in the same window before, so the lift does not hold. The stricter file w4pi-fi-roadplan-consultation-strict replaces it. |
| w4pi-fi-roadplan-display | PROVEN | The join is too loose: of 20 hits read by hand, 11 are the same job, 2 are doubtful and 7 are another contract that shares a general phrase (level-crossing safety, timber loading site). 54 of 188 (28.7%) on the card becomes about 16%, below the 17.9% found in the same window before. The stricter file w4pi-fi-roadplan-display-strict replaces it. |
| w4pi-fi-roadplan-display-strict | PROVEN | Of 20 hits read by hand, 15 are the same job, 4 are another contract of the same road or rail project (neighbouring stretch, signalling or track contract) and 1 is wrong. Counting only the same job, 39 of 188 (21%) becomes about 29 of 188 (16%) against 8.1% on random days and 8.7% in the same window before: it still leads, but the lift (about 1.9) can no longer be shown to clear the bar. |
| w4pi-fi-roadplan-start-design | PROVEN | Coincident, not leading: 42 of 296 start-of-planning notices (14.2%) are followed by the matching design call, and 40 of 296 (13.5%) had one in the same window before the notice. The lift on the card is against random days only. |
| w4pi-fr-permit-site-works | PROVEN | Coincident, not leading: 382 of 1,645 permits (23.2%) are followed by a works call at the same site, and 370 of 1,645 (22.5%) had one in the same window before the permit. 69 buyers were also matched by one name inside another. |

**Other cards with a caveat (not PROVEN on the bench, scored without a baseline).**

| Card | On the card | Shown as | Why |
|---|---|---|---|
| w4pi-pl-gunb-hospital-application-equipment | PARTIAL | DEAD | Same as the decision file: per hospital an equipment call is as frequent before the permit as after it (71.0% after against 71.8% before within 730 days), and the application date is only known in hindsight. |
| w4pi-pl-gunb-hospital-application-works | PARTIAL | DEAD | Same result as the decision file, and the application date is only known in hindsight from the decision row: works call of the hospital within 730 days on TED 33.3% after against 25.0% before, and a call naming the permitted project is as frequent before as after (14 against 9 of 617 for the decision date). |
| w4pi-pl-gunb-hospital-decision-equipment | PARTIAL | DEAD | The card has no baseline and hospitals publish equipment calls all the time: 71.0% have one within 730 days after the permit and 71.8% in the 730 days before (379 permits for larger jobs, TED). The permit list is an account list (equipment call counts grow about 1.3 times faster than at hospitals without a permit), not a dated signal. |
| w4pi-pl-gunb-hospital-decision-works | PARTIAL | DEAD | The card has no baseline and its hit rate counts any works call of the hospital. In the lane's own count a works call is as frequent before the permit as after it: 61.5% after against 61.8% before within 180 days (400 permits, TED plus national notices), and a call that names the permitted project follows 14 of 617 permits within 730 days against 9 before. |

**Cards that hold.**

| Card | What the check found |
|---|---|
| w4pi-cat-dogc-water-display | 19 of 20 hits read are the same purchase (1 other job at the same town). The tender file is thin before 2021; with random days drawn from 2021 on, the random-day rate is 13.4% and the lift about 2.3 (roughly 1.2 to 4.4), not 15.5. Window before: 0 of 32. |
| w4pi-cat-dogc-water-approval | 20 of 20 read are the same purchase. Random-day rate stays 0% with random days from 2021 on; window before: 0 of 33. The matrix lane shows its own cell for this card as PARTIAL, because random days can hardly catch a named project's own tender; that holds for every name-joined card here, which is why the window before and the hand reading are given beside the lift. |
| w4pi-es-boe-statewater-display | 20 of 20 read are the same purchase (4 of them certain at project level, not at lot level). The tender file is thin before mid-2020; corrected random-day rate 5.4% and lift about 7.7, not 21.6. Window before: 10 of 182. |
| w4pi-es-boe-rail-land-display | 20 of 20 read are the same project and section. Window before: 2 of 171. |
| w4pi-es-boe-rail-land-display-placsp | 20 of 20 read are the same project and section; 3 leads are 6 days or less. Window before: 4 of 171. |
| w4pi-es-boe-road-display-newkey | 20 of 20 read carry the same project key; 17 are the works call and 3 the works-supervision call for it. This is a first-sighting rule, so it has no random-day baseline. Mirrored count on the unfiltered file (96 notices with both 730-day windows covered): call after 17, call before 1. |
| w4pi-es-boe-road-approval-newkey | 20 of 20 read carry the same project key; 17 are the works call and 3 the works-supervision call. First-sighting rule, no random-day baseline. Mirrored count on the unfiltered file (93 notices): call after 28, call before 5. |
| w4pi-pt-aia-consultation | 20 of 21 hits read are the same project (1 wrong: an industrial-estate plan matched to street paving in the same municipality). Window before: 1 of 74. |
| w4pi-pt-aia-dia | 18 of 20 read are the same works; 1 is wrong (a roundabout for another industrial estate) and 1 is a concession call for the same line, not a works call. Window before: 8 of 67. |

**What changed against the cards.**
- **Thin early tender rows (Catalonia, Spanish state water).** The Catalan water agency file has 35 rows before 2021 out of 873 and the state water file 101 rows before 2020 out of 3,640. Random days drawn in those years find nothing, so the lifts printed on the four cards (15.5, 59, 21.6, 24.1) are too high. With random days drawn only where the file is dense, the two display cards still hold (corrected figures in the tables) and the Catalan approval card keeps a random-day rate of 0% with none in the window before. The state-water approval card (45 notices) is shown as PARTIAL: against the window before (3 of 30) the lower end of the lift is about 1.0, the matrix lane's estimate against random days is 12.0 with a lower end of 1.03, and 4 of its 15 leads are under 30 days.
- **First-sighting rules (Spanish road project keys).** The two cards drop the notices whose key was already in a call (13 of 259 display notices), so "key not seen before" is true by construction. The mirrored count on the unfiltered files is the honest test, and it holds: 17 against 1 and 28 against 5.
- **Loose name joins (Finland).** The first Finnish road-plan files let one general phrase satisfy both halves of the match. Hand reading found 11 of 20, 16 of 20 and 14 of 20 hits to be the same job (display, approval, consultation). I rebuilt the three files with a strict rule: road number plus a place name that is not a general word, or two different name parts. Hand reading of the strict files: 15 of 20, 16 of 20 and 15 of 20 the same job; most of the rest are the neighbouring stretch or another contract of the same project.
- **Coincident cards.** Three cards beat random days but show the same rate, or a higher one, in the window before the signal (French permits, Finnish start of planning, Spanish rail expropriation). They are shown as PARTIAL.
- **Bundles.** I read all 66 hit bundles of the two Finnish cards and removed 3 where the tender is the neighbouring stretch or a signalling contract (W4PI-FIP-D004, W4PI-FIP-A007, W4PI-FIP-A001), from the bundles and from the pairs file. The wrong joins found in the Catalan and Portuguese samples were not among the bundles or pairs.
- **Not read by hand:** the three coincident cards, which fail on the window before whatever the join quality.

## All signals measured

| Signal file | Verdict | Scored | Followed | Same bodies, random days | Same bodies, window before | Lift | Median lead | Bundles hit / miss / open |
|---|---|---|---|---|---|---|---|---|
| w4pi-es-and-water-approval | PARTIAL | 18 | 11 (61.1%) | 7.5% | 11.1% | 6.19 | 311 d | 11 / 6 / 3 |
| w4pi-es-and-water-display | PARTIAL | 70 | 29 (41.4%) | 3.9% | 12.9% | 9.22 | 342 d | 30 / 14 / 10 |
| w4pi-es-boe-rail-expropriation | PARTIAL | 193 | 22 (11.4%) | 3.1% | 22.8% | 3.48 | 95.5 d | 23 / 14 / 9 |
| w4pi-es-boe-rail-expropriation-placsp | PARTIAL (card says PROVEN; see the check) | 193 | 40 (20.7%) | 5.7% | 39.1% | 3.54 | 87 d | 0 / 0 / 0 |
| w4pi-es-boe-rail-land-display | PROVEN | 437 | 115 (26.3%) | 2.5% | 1.2% | 9.03 | 253 d | 127 / 14 / 6 |
| w4pi-es-boe-rail-land-display-placsp | PROVEN | 436 | 177 (40.6%) | 7.4% | 2.3% | 5.3 | 311 d | 77 / 0 / 0 |
| w4pi-es-boe-road-approval | PARTIAL | 147 | 53 (36.0%) | n/a | n/a | n/a | 272 d | 61 / 14 / 6 |
| w4pi-es-boe-road-approval-newkey | PROVEN | 141 | 52 (36.9%) | n/a | n/a | n/a | 274.5 d | 58 / 14 / 6 |
| w4pi-es-boe-road-approval-placsp | PARTIAL | 147 | 56 (38.1%) | n/a | n/a | n/a | 271.5 d | 0 / 0 / 0 |
| w4pi-es-boe-road-display | PARTIAL | 146 | 51 (34.9%) | n/a | n/a | n/a | 471 d | 60 / 13 / 5 |
| w4pi-es-boe-road-display-newkey | PROVEN | 144 | 51 (35.4%) | n/a | n/a | n/a | 471 d | 60 / 13 / 5 |
| w4pi-es-boe-road-display-placsp | PARTIAL | 146 | 52 (35.6%) | n/a | n/a | n/a | 446.5 d | 0 / 0 / 0 |
| w4pi-es-boe-road-expropriation | PARTIAL | 147 | 48 (32.6%) | n/a | n/a | n/a | 45 d | 50 / 13 / 4 |
| w4pi-es-boe-statewater-approval | PARTIAL (card says PROVEN; see the check) | 45 | 15 (33.3%) | 0.3% | 13.3% | 24.11 | 90 d | 18 / 12 / 10 |
| w4pi-es-boe-statewater-display | PROVEN | 252 | 105 (41.7%) | 1.7% | 5.2% | 21.6 | 205 d | 45 / 12 / 10 |
| w4pi-es-boe-statewater-expropriation | PARTIAL | 160 | 13 (8.1%) | 2.6% | 42.5% | 2.86 | 42 d | 0 / 0 / 0 |
| w4pi-es-boe-water-display | PARTIAL | 20 | 2 (10.0%) | n/a | n/a | n/a | 374 d | 2 / 14 / 6 |
| w4pi-cat-dogc-water-approval | PARTIAL (card says PROVEN; caveat by lane w4-matrix) | 95 | 29 (30.5%) | 0.0% | 0.0% | 59 | 281 d | 36 / 12 / 8 |
| w4pi-cat-dogc-water-display | PROVEN | 100 | 33 (33.0%) | 1.7% | 0.0% | 15.49 | 406 d | 37 / 12 / 8 |
| w4pi-cat-dogc-water-expropriation | PARTIAL | 53 | 4 (7.5%) | 0.0% | 0.0% | 9 | 134.5 d | 0 / 0 / 0 |
| w4pi-pt-aia-consultation | PROVEN | 89 | 22 (24.7%) | 7.9% | 1.4% | 2.99 | 338.5 d | 18 / 12 / 8 |
| w4pi-pt-aia-dia | PROVEN | 79 | 25 (31.6%) | 6.1% | 11.9% | 4.78 | 239 d | 25 / 12 / 8 |
| w4pi-pt-aia-recape | PARTIAL | 27 | 7 (25.9%) | 17.3% | 18.2% | 1.45 | 478 d | 6 / 12 / 2 |
| w4pi-cz-eia-documentation | PARTIAL | 112 | 15 (13.4%) | 8.9% | 7.7% | 1.59 | 581 d | 12 / 12 / 0 |
| w4pi-cz-eia-notification | PARTIAL | 527 | 45 (8.5%) | 7.7% | 4.8% | 1.06 | 389 d | 50 / 12 / 0 |
| w4pi-cz-eia-notification-public-bodies | PARTIAL | 250 | 37 (14.8%) | 14.8% | 8.6% | 1 | 406 d | 0 / 0 / 0 |
| w4pi-cz-eia-notification-regional-municipal | PARTIAL | 136 | 22 (16.2%) | 10.0% | 6.2% | 1.48 | 392.5 d | 0 / 0 / 0 |
| w4pi-cz-eia-opinion | PARTIAL | 90 | 14 (15.6%) | 6.4% | 8.1% | 1.83 | 492 d | 15 / 12 / 0 |
| w4pi-cz-eia-screening | PARTIAL | 464 | 41 (8.8%) | 6.9% | 3.6% | 1.24 | 346 d | 49 / 12 / 0 |
| w4pi-cz-eia-screening-public-bodies | PARTIAL | 228 | 32 (14.0%) | 13.4% | 5.2% | 1.05 | 361 d | 0 / 0 / 0 |
| w4pi-cz-eia-screening-regional-municipal | PARTIAL | 120 | 17 (14.2%) | 9.3% | 5.2% | 1.47 | 189 d | 0 / 0 / 0 |
| w4pi-de-nabeg-application | PARTIAL | 33 | 2 (6.1%) | 1.9% | 0.0% | 2.27 | 592 d | 2 / 12 / 0 |
| w4pi-de-nabeg-decision | PARTIAL | 24 | 1 (4.2%) | 14.3% | 14.3% | 0.43 | 707 d | 1 / 12 / 0 |
| w4pi-de-nabeg-decision-supply | PARTIAL | 24 | 1 (4.2%) | 14.3% | 23.8% | 0.39 | 174 d | 1 / 12 / 0 |
| w4pi-de-nabeg-display | PARTIAL | 50 | 6 (12.0%) | 0.0% | 0.0% | 13 | 82.5 d | 6 / 13 / 0 |
| w4pi-de-nabeg-display-supply | DEAD | 50 | 4 (8.0%) | 20.3% | 35.1% | 0.38 | 126.5 d | 4 / 12 / 0 |
| w4pi-de-uvp-decision | PARTIAL | 185 | 15 (8.1%) | 3.5% | 1.0% | 1.65 | 159 d | 0 / 0 / 0 |
| w4pi-de-uvp-decision-national | PARTIAL | 104 | 15 (14.4%) | n/a | n/a | n/a | 290 d | 26 / 12 / 0 |
| w4pi-de-uvp-decision-road-bodies | PARTIAL | 76 | 8 (10.5%) | 5.9% | 0.0% | 1.62 | 218.5 d | 0 / 0 / 0 |
| w4pi-de-uvp-display | PARTIAL | 249 | 17 (6.8%) | 2.6% | 1.8% | 2.34 | 353 d | 0 / 0 / 0 |
| w4pi-de-uvp-display-national | PARTIAL | 116 | 18 (15.5%) | n/a | n/a | n/a | 339.5 d | 20 / 12 / 0 |
| w4pi-de-uvp-screening | DEAD | 1392 | 37 (2.7%) | 1.7% | 1.4% | 1.51 | 221 d | 0 / 0 / 0 |
| w4pi-de-uvp-screening-national | PARTIAL | 673 | 41 (6.1%) | n/a | n/a | n/a | 203 d | 61 / 12 / 0 |
| w4pi-de-uvp-screening-road-bodies | PARTIAL | 216 | 19 (8.8%) | 6.3% | 6.6% | 1.43 | 309 d | 0 / 0 / 0 |
| w4pi-sk-eia-final | PARTIAL | 17 | 2 (11.8%) | 12.6% | 33.3% | 1.05 | 227.5 d | 0 / 4 / 0 |
| w4pi-sk-eia-intent | PARTIAL | 418 | 45 (10.8%) | 5.0% | 3.7% | 2.17 | 375 d | 40 / 12 / 0 |
| w4pi-sk-eia-intent-national | PARTIAL | 93 | 18 (19.4%) | n/a | n/a | n/a | 459.5 d | 12 / 0 / 0 |
| w4pi-sk-eia-report | PARTIAL | 16 | 3 (18.8%) | 13.3% | 10.0% | 1.4 | 237 d | 2 / 6 / 0 |
| w4pi-sk-eia-scoping | PARTIAL | 29 | 1 (3.5%) | 17.2% | 5.6% | 0.11 | 320 d | 0 / 0 / 0 |
| w4pi-sk-eia-screening | PARTIAL | 377 | 51 (13.5%) | 3.5% | 4.5% | 3.73 | 293 d | 48 / 12 / 0 |
| w4pi-sk-eia-screening-national | PARTIAL | 94 | 17 (18.1%) | n/a | n/a | n/a | 492 d | 13 / 0 / 0 |
| w4pi-sk-eia-screening-road-rail | PARTIAL | 122 | 35 (28.7%) | 9.8% | 10.2% | 2.93 | 284 d | 0 / 0 / 0 |
| w4pi-uk-nsip-accepted | PARTIAL | 39 | 5 (12.8%) | 6.4% | 12.9% | 1.84 | 140 d | 5 / 36 / 6 |
| w4pi-uk-nsip-application | PARTIAL | 40 | 5 (12.5%) | 5.8% | 12.9% | 1.96 | 158 d | 5 / 37 / 6 |
| w4pi-uk-nsip-decision | PARTIAL | 37 | 1 (2.7%) | 11.3% | 9.7% | 0.32 | 131 d | 2 / 37 / 9 |
| w4pi-ie-acp-application | PARTIAL | 160 | 16 (10.0%) | 7.5% | 2.7% | 1.19 | 309.5 d | 24 / 15 / 30 |
| w4pi-ie-acp-cpo | PARTIAL | 172 | 13 (7.6%) | 7.1% | 1.3% | 1.17 | 395 d | 22 / 15 / 0 |
| w4pi-ie-acp-decision | PARTIAL | 183 | 22 (12.0%) | 9.0% | 9.3% | 1.47 | 309.5 d | 0 / 0 / 0 |
| w4pi-ie-acp-decision-design | PARTIAL | 183 | 20 (10.9%) | 5.8% | 7.6% | 1.91 | 251 d | 0 / 0 / 0 |
| w4pi-ie-npad-hospital-clinical-works | PARTIAL | 61 | 18 (29.5%) | 17.0% | 29.4% | 1.55 | 261 d | 0 / 0 / 0 |
| w4pi-ie-npad-hospital-project-design | DEAD | 112 | 7 (6.3%) | 9.9% | 14.5% | 0.51 | 360 d | 0 / 0 / 0 |
| w4pi-ie-npad-hospital-project-equipment | PARTIAL | 112 | 5 (4.5%) | 5.2% | 5.8% | 0.97 | 188 d | 0 / 0 / 0 |
| w4pi-ie-npad-hospital-project-works | PARTIAL | 112 | 24 (21.4%) | 18.4% | 23.2% | 1.19 | 348 d | 29 / 13 / 20 |
| w4pi-ie-npad-hospital-works | DEAD | 185 | 76 (41.1%) | 36.6% | 41.8% | 1.12 | 180 d | 0 / 0 / 0 |
| w4pi-ie-npad-school-fitout | DEAD | 615 | 9 (1.5%) | 1.1% | 0.7% | 1.44 | 430 d | 0 / 0 / 0 |
| w4pi-ie-npad-school-project-design | DEAD | 509 | 11 (2.2%) | 4.7% | 2.1% | 0.55 | 342 d | 0 / 0 / 0 |
| w4pi-ie-npad-school-project-works | PARTIAL | 509 | 36 (7.1%) | 6.7% | 1.3% | 1.05 | 349 d | 60 / 15 / 15 |
| w4pi-ie-npad-school-works | PARTIAL | 615 | 58 (9.4%) | 7.1% | 3.5% | 1.28 | 285.5 d | 0 / 0 / 0 |
| w4pi-nl-dike-display | PARTIAL | 78 | 9 (11.5%) | 3.0% | 11.1% | 3.4 | 119 d | 12 / 10 / 2 |
| w4pi-nl-dike-final | PARTIAL | 148 | 4 (2.7%) | 2.4% | 4.3% | 1.29 | 101.5 d | 6 / 13 / 0 |
| w4pi-nl-national-display | PARTIAL | 7 | 2 (28.6%) | 16.7% | 33.3% | 1.67 | 339 d | 3 / 5 / 7 |
| w4pi-nl-national-final | PARTIAL | 7 | 2 (28.6%) | 13.3% | 0.0% | 1.92 | 257 d | 2 / 5 / 7 |
| w4pi-nl-province-display | PARTIAL | 69 | 8 (11.6%) | 3.5% | 7.4% | 3.4 | 175 d | 11 / 12 / 0 |
| w4pi-nl-province-final | PARTIAL | 82 | 2 (2.4%) | 8.2% | 5.9% | 0.42 | 105 d | 5 / 13 / 0 |
| w4pi-nl-tennet-display | PARTIAL | 19 | 2 (10.5%) | 0.0% | 0.0% | 5 | 437 d | 2 / 11 / 1 |
| w4pi-nl-tennet-final | PARTIAL | 19 | 2 (10.5%) | 6.3% | 12.5% | 1.67 | 279.5 d | 2 / 10 / 2 |
| w4pi-nl-waterboard-display | PARTIAL | 342 | 15 (4.4%) | 1.8% | 3.4% | 2.82 | 167 d | 18 / 13 / 0 |
| w4pi-nl-waterboard-final | DEAD | 797 | 8 (1.0%) | 0.9% | 3.8% | 1.28 | 216.5 d | 10 / 14 / 0 |
| w4pi-se-trafikverket-plan-display | PARTIAL | 17 | 3 (17.6%) | 17.9% | 0.0% | 0.94 | 347 d | 3 / 14 / 5 |
| w4pi-se-trafikverket-plan-final | PARTIAL | 13 | 3 (23.1%) | 28.7% | 0.0% | 0.96 | 79 d | 4 / 10 / 11 |
| w4pi-pl-gunb-hospital-application-equipment | DEAD (card says PARTIAL; see the check) | 810 | 724 (89.4%) | n/a | n/a | n/a | 36 d | 0 / 0 / 0 |
| w4pi-pl-gunb-hospital-application-works | DEAD (card says PARTIAL; see the check) | 1298 | 934 (72.0%) | n/a | n/a | n/a | 217 d | 0 / 0 / 0 |
| w4pi-pl-gunb-hospital-decision-equipment | DEAD (card says PARTIAL; see the check) | 771 | 684 (88.7%) | n/a | n/a | n/a | 37 d | 34 / 12 / 0 |
| w4pi-pl-gunb-hospital-decision-furniture | PARTIAL | 771 | 533 (69.1%) | n/a | n/a | n/a | 154 d | 0 / 0 / 0 |
| w4pi-pl-gunb-hospital-decision-works | DEAD (card says PARTIAL; see the check) | 1253 | 891 (71.1%) | n/a | n/a | n/a | 224 d | 20 / 12 / 0 |
| w4pi-dk-localplan-adopted | PARTIAL | 446 | 25 (5.6%) | 2.7% | 5.7% | 2.01 | 202 d | 0 / 0 / 0 |
| w4pi-dk-localplan-display | PARTIAL | 519 | 31 (6.0%) | 2.8% | 2.9% | 2.09 | 209 d | 30 / 19 / 0 |
| w4pi-dk-localplan-display-any | PARTIAL | 519 | 50 (9.6%) | 6.6% | 9.3% | 1.46 | 182.5 d | 11 / 0 / 0 |
| w4pi-dk-localplan-display-named | PARTIAL | 208 | 19 (9.1%) | 2.0% | 4.0% | 4.27 | 205 d | 0 / 0 / 0 |
| w4pi-dk-localplan-technical | DEAD | 278 | 4 (1.4%) | 2.1% | 2.5% | 0.7 | 256.5 d | 0 / 0 / 0 |
| w4pi-fi-roadplan-approval | PARTIAL (card says PROVEN; see the check) | 169 | 49 (29.0%) | 10.5% | 13.8% | 2.73 | 119 d | 32 / 15 / 0 |
| w4pi-fi-roadplan-approval-strict | PARTIAL | 169 | 43 (25.4%) | 7.4% | 12.6% | 3.3 | 114 d | 0 / 0 / 0 |
| w4pi-fi-roadplan-consultation | PARTIAL (card says PROVEN; see the check) | 331 | 61 (18.4%) | 9.7% | 9.2% | 1.88 | 380 d | 0 / 0 / 0 |
| w4pi-fi-roadplan-consultation-strict | PARTIAL | 331 | 50 (15.1%) | 7.9% | 6.5% | 1.9 | 410 d | 0 / 0 / 0 |
| w4pi-fi-roadplan-display | PARTIAL (card says PROVEN; see the check) | 188 | 54 (28.7%) | 12.2% | 17.9% | 2.33 | 338 d | 31 / 15 / 0 |
| w4pi-fi-roadplan-display-strict | PARTIAL (card says PROVEN; see the check) | 188 | 39 (20.7%) | 8.1% | 8.7% | 2.51 | 291 d | 0 / 0 / 0 |
| w4pi-fi-roadplan-start | PARTIAL | 175 | 38 (21.7%) | 9.5% | 9.2% | 1.73 | 418.5 d | 0 / 0 / 0 |
| w4pi-fi-roadplan-start-design | PARTIAL (card says PROVEN; see the check) | 296 | 42 (14.2%) | 5.0% | 13.5% | 2.77 | 114 d | 0 / 0 / 0 |
| w4pi-fi-yva-grid-line-contract | PARTIAL | 4 | 3 (75.0%) | n/a | n/a | n/a | 372 d | 8 / 5 / 0 |
| w4pi-fi-yva-public-works | PARTIAL | 23 | 14 (60.9%) | n/a | n/a | n/a | 129 d | 5 / 19 / 0 |
| w4pi-fr-ae-national-works | PARTIAL | 43 | 15 (34.9%) | 26.9% | 37.2% | 1.29 | 113 d | 0 / 0 / 0 |
| w4pi-fr-ae-opinion-works | PARTIAL | 39 | 12 (30.8%) | 30.4% | 17.9% | 1.01 | 47 d | 5 / 5 / 0 |
| w4pi-fr-permit-site-fitout | DEAD | 962 | 68 (7.1%) | 8.4% | 8.3% | 0.87 | 410 d | 19 / 10 / 74 |
| w4pi-fr-permit-site-works | PARTIAL (card says PROVEN; see the check) | 1645 | 382 (23.2%) | 12.1% | 22.5% | 1.92 | 85.5 d | 36 / 10 / 48 |
| w4pi-fr-permit-works | DEAD | 5955 | 4372 (73.4%) | 69.0% | 75.9% | 1.06 | 33 d | 0 / 0 / 0 |
| w4pi-fr-screening-any-works | DEAD | 330 | 234 (70.9%) | 69.0% | 69.4% | 1.03 | 23.5 d | 0 / 0 / 0 |
| w4pi-fr-screening-works | PARTIAL | 239 | 83 (34.7%) | 23.2% | 28.0% | 1.5 | 83 d | 30 / 10 / 23 |
| w4pi-at-uvp-application | PARTIAL | 38 | 7 (18.4%) | 10.8% | 8.7% | 1.4 | 352 d | 11 / 10 / 8 |
| w4pi-at-uvp-decision | PARTIAL | 31 | 11 (35.5%) | 37.5% | 21.1% | 1.21 | 274 d | 17 / 10 / 8 |
| w4pi-at-uvp-display | PARTIAL | 14 | 7 (50.0%) | 27.7% | 12.5% | 1.59 | 206 d | 12 / 4 / 7 |
| w4pi-be-mer-decision | PARTIAL | 55 | 6 (10.9%) | 17.9% | 18.9% | 0.63 | 277.5 d | 13 / 10 / 7 |
| w4pi-be-mer-display | DEAD | 133 | 14 (10.5%) | 14.7% | 16.9% | 0.65 | 590.5 d | 19 / 10 / 7 |

Notes on the table: "Followed" is at the balanced setting of each file. "Window before" is the same bodies in the window of the same length before the signal: when it equals "Followed", the step does not lead. n/a for the Spanish road files: the road directorate tenders every week, so a random-day baseline on the buyer is always 100%; there the join is the exact project key (see the Spain section and the check of the PROVEN cards).

## Signals that pass the bench and the hand check (PROVEN), strongest first

| Country | Sector | Signal | Followed within the window | Same bodies, random days | Lift (95% interval) | Median lead | Hand check | File |
|---|---|---|---|---|---|---|---|---|
| Spain | other (water works, dikes) | Catalonia: water agency project approved (notice in the official gazette) | 29 of 95 (30.5%) | 0.0% (as on the card) | no random-day hits; 0 of 33 in the window before (card: 59) | 281 d | 20 of 20 read are the same purchase. Random-day rate stays 0% with random days from 2021 on; window before: 0 of 33. The matrix lane shows its own cell for this card as PARTIAL, because random days can hardly catch a named project's own tender; that holds for every name-joined card here, which is why the window before and the hand reading are given beside the lift. | w4pi-cat-dogc-water-approval |
| Spain | transport | Spain: rail project put on public display for land occupation in the official gazette (named project) | 115 of 437 (26.3%) | 2.5% | 9.03 (4.71 to 17.33) | 253 d | 20 of 20 read are the same project and section. Window before: 2 of 171. | w4pi-es-boe-rail-land-display |
| Spain | other (water works, dikes) | Spain: state water body puts a construction project on public display (BOE) | 105 of 252 (41.7%) | 5.4% (card: 1.7%) | about 7.7 (card: 21.6) | 205 d | 20 of 20 read are the same purchase (4 of them certain at project level, not at lot level). The tender file is thin before mid-2020; corrected random-day rate 5.4% and lift about 7.7, not 21.6. Window before: 10 of 182. | w4pi-es-boe-statewater-display |
| Spain | transport | Spain: rail project put on public display for land occupation in the official gazette (named project) (tender  | 177 of 436 (40.6%) | 7.4% | 5.3 (3.61 to 7.77) | 311 d | 20 of 20 read are the same project and section; 3 leads are 6 days or less. Window before: 4 of 171. | w4pi-es-boe-rail-land-display-placsp |
| Portugal | mixed infrastructure | Portugal: favourable environmental impact statement (DIA) for a public body's project | 25 of 79 (31.6%) | 6.1% | 4.78 (1.98 to 11.52) | 239 d | 18 of 20 read are the same works; 1 is wrong (a roundabout for another industrial estate) and 1 is a concession call for the same line, not a works call. Window before: 8 of 67. | w4pi-pt-aia-dia |
| Portugal | mixed infrastructure | Portugal: environmental impact public consultation opened for a public body's project | 22 of 89 (24.7%) | 7.9% | 2.99 (1.38 to 6.46) | 338.5 d | 20 of 21 hits read are the same project (1 wrong: an industrial-estate plan matched to street paving in the same municipality). Window before: 1 of 74. | w4pi-pt-aia-consultation |
| Spain | other (water works, dikes) | Catalonia: water agency project put on public display in the official gazette | 33 of 100 (33.0%) | 13.4% (card: 1.7%) | about 2.3 (card: 15.5) | 406 d | 19 of 20 hits read are the same purchase (1 other job at the same town). The tender file is thin before 2021; with random days drawn from 2021 on, the random-day rate is 13.4% and the lift about 2.3 (roughly 1.2 to 4.4), not 15.5. Window before: 0 of 32. | w4pi-cat-dogc-water-display |
| Spain | transport | Spain: state road project finally approved in the official gazette (project key not yet seen in any tender) | 52 of 141 (36.9%) | not meaningful (one buyer, tenders every week) | first-sighting rule: see the mirrored count | 274.5 d | 20 of 20 read carry the same project key; 17 are the works call and 3 the works-supervision call. First-sighting rule, no random-day baseline. Mirrored count on the unfiltered file (93 notices): call after 28, call before 5. | w4pi-es-boe-road-approval-newkey |
| Spain | transport | Spain: state road project put on public display in the official gazette (project key not yet seen in any tende | 51 of 144 (35.4%) | not meaningful (one buyer, tenders every week) | first-sighting rule: see the mirrored count | 471 d | 20 of 20 read carry the same project key; 17 are the works call and 3 the works-supervision call for it. This is a first-sighting rule, so it has no random-day baseline. Mirrored count on the unfiltered file (96 notices with both 730-day windows covered): call after 17, call before 1. | w4pi-es-boe-road-display-newkey |

8 more cards are PROVEN on the bench but do not hold when read by hand or against the window before; they are shown as PARTIAL and listed in the check below: w4pi-es-boe-rail-expropriation-placsp, w4pi-es-boe-statewater-approval, w4pi-fi-roadplan-approval, w4pi-fi-roadplan-consultation, w4pi-fi-roadplan-display, w4pi-fi-roadplan-display-strict, w4pi-fi-roadplan-start-design, w4pi-fr-permit-site-works.

## By country and sector

Verdicts as shown after the lane's caveats.

| Country | Sector | Signal files | PROVEN | PARTIAL | DEAD | Best card (followed; lift; median lead) |
|---|---|---|---|---|---|---|
| Austria | mixed infrastructure | 3 | 0 | 3 | 0 | w4pi-at-uvp-display: 7 of 14 (50.0%); lift 1.59; 206 d |
| Belgium | mixed infrastructure | 2 | 0 | 1 | 1 | w4pi-be-mer-decision: 6 of 55 (10.9%); lift 0.63; 277.5 d |
| Czechia | mixed infrastructure | 8 | 0 | 8 | 0 | w4pi-cz-eia-opinion: 14 of 90 (15.6%); lift 1.83; 492 d |
| Denmark | construction (public buildings) | 5 | 0 | 4 | 1 | w4pi-dk-localplan-display-named: 19 of 208 (9.1%); lift 4.27; 205 d |
| Finland | energy | 1 | 0 | 1 | 0 | w4pi-fi-yva-grid-line-contract: 3 of 4 (75.0%); lift n/a; 372 d |
| Finland | mixed infrastructure | 1 | 0 | 1 | 0 | w4pi-fi-yva-public-works: 14 of 23 (60.9%); lift n/a; 129 d |
| Finland | transport | 8 | 0 | 8 | 0 | w4pi-fi-roadplan-approval-strict: 43 of 169 (25.4%); lift 3.3; 114 d |
| France | construction (public buildings) | 5 | 0 | 2 | 3 | w4pi-fr-permit-site-works: 382 of 1645 (23.2%); lift 1.92; 85.5 d |
| France | transport | 2 | 0 | 2 | 0 | w4pi-fr-ae-national-works: 15 of 43 (34.9%); lift 1.29; 113 d |
| Germany | energy | 5 | 0 | 4 | 1 | w4pi-de-nabeg-display: 6 of 50 (12.0%); lift 13; 82.5 d |
| Germany | mixed infrastructure | 6 | 0 | 5 | 1 | w4pi-de-uvp-display: 17 of 249 (6.8%); lift 2.34; 353 d |
| Germany | transport | 2 | 0 | 2 | 0 | w4pi-de-uvp-decision-road-bodies: 8 of 76 (10.5%); lift 1.62; 218.5 d |
| Ireland | construction (public buildings) | 4 | 0 | 2 | 2 | w4pi-ie-npad-school-works: 58 of 615 (9.4%); lift 1.28; 285.5 d |
| Ireland | medical (hospital buildings) | 5 | 0 | 3 | 2 | w4pi-ie-npad-hospital-clinical-works: 18 of 61 (29.5%); lift 1.55; 261 d |
| Ireland | mixed infrastructure | 4 | 0 | 4 | 0 | w4pi-ie-acp-decision-design: 20 of 183 (10.9%); lift 1.91; 251 d |
| Netherlands | energy | 2 | 0 | 2 | 0 | w4pi-nl-tennet-display: 2 of 19 (10.5%); lift 5; 437 d |
| Netherlands | other (water works, dikes) | 8 | 0 | 7 | 1 | w4pi-nl-dike-display: 9 of 78 (11.5%); lift 3.4; 119 d |
| Poland | medical (hospital buildings) | 5 | 0 | 1 | 4 | w4pi-pl-gunb-hospital-decision-furniture: 533 of 771 (69.1%); lift n/a; 154 d |
| Portugal | mixed infrastructure | 3 | 2 | 1 | 0 | w4pi-pt-aia-dia: 25 of 79 (31.6%); lift 4.78; 239 d |
| Slovakia | mixed infrastructure | 7 | 0 | 7 | 0 | w4pi-sk-eia-screening: 51 of 377 (13.5%); lift 3.73; 293 d |
| Slovakia | transport | 1 | 0 | 1 | 0 | w4pi-sk-eia-screening-road-rail: 35 of 122 (28.7%); lift 2.93; 284 d |
| Spain | other (water works, dikes) | 9 | 3 | 6 | 0 | w4pi-cat-dogc-water-approval: 29 of 95 (30.5%); lift no random-day hits; 0 of 33 in the window before (card: 59); 281 d |
| Spain | transport | 11 | 4 | 7 | 0 | w4pi-es-boe-rail-land-display: 115 of 437 (26.3%); lift 9.03; 253 d |
| Sweden | transport | 2 | 0 | 2 | 0 | w4pi-se-trafikverket-plan-final: 3 of 13 (23.1%); lift 0.96; 79 d |
| United Kingdom | energy and transport | 3 | 0 | 3 | 0 | w4pi-uk-nsip-application: 5 of 40 (12.5%); lift 1.96; 158 d |

No lab or IT signal exists in this lane: permits announce works. Medical is covered only through hospital buildings (Ireland, France, Poland), where the works follow or run alongside and named equipment calls do not; the Polish permit list is an account list for equipment sellers, not a dated signal.

## What we learned
1. **Display leads; the final step leads only where the tender must wait for it.** Denmark, same plans, same rule: after the display 6.0% have a named works tender against 2.9% in the same window before; after the adoption 5.6% against 5.7%. France, permit granted: 23% after, 22% before. Spain roads, expropriation notice: median lead 45 days and 53 of 98 keys already in a call. Finland road and rail plans (own count on titles): display 17.3% after against 5.9% before (median 240 days), and the approval also leads, 21.2% against 10.0% (median 170.5 days): 9 of the 51 approval matches had the works call out within 30 days of the approval notice. On the bench the first Finnish files came out PROVEN, but hand reading found 4 to 9 of 20 hits to be another contract, so they carry a caveat. With a strict name join the display gives 39 of 188 (21%) against 8.1% on random days and 8.7% in the window before, the approval 43 of 169 (25%) against 7.4% and 12.6% before, the invitation to comment 50 of 331 (15%) against 7.9% and 6.5% before; all three are shown as PARTIAL. Slovakia: the first screening notice leads (median 293 days) and the final opinion lags (the works call for the D3 motorway came 31 and 196 days before the final opinion). Flanders: neither step separates before from after (display 10 after against 8 before, decision 8 against 5), except sewerage (5 after, 1 before). Netherlands, official gazettes: display 26 of 447 after against 6 of 295 before; final 14 of 930 against 19 of 625. Spain, state water bodies: display 86 after against 6 before (one-year mirror), expropriation 11 after against 50 before. Germany is like Finland: the approval decision leads the works call (13 after against 7 before in a fair one-year test), the display has no lift inside the first year and needs two to three years.
2. **The join decides.** Exact project key on both ends (Spain roads, Catalan water works) or a quoted project name of a single buyer (Spain rail): 26% to 41% followed, lift 5 to 15 where a baseline exists. Road number plus a place name that is not a general word (Finland): 15% to 25%, and 15 or 16 of 20 automatic matches are the same job; most of the rest are another contract of the same road or rail project. Buyer plus place name (Denmark, France, Germany): 6% to 23% and about half of the automatic matches are another job in the same town. Hospital name alone (Ireland): no signal; hospital name plus the department named in the application: a lead of about a year. School name plus the kind of project (Ireland, 1,179 applications): 60 hand-read true pairs with a median lead of 17 months, but no lift over random days on the bench (PARTIAL), because a named school tenders so rarely that the name carries the information and the date adds little.
3. **Who builds is often not who plans.** In Denmark 9 of 44 true pairs had another buyer than the municipality (housing association, utility, grid operator, state). In Finland the grid company awards line works inside a closed qualification list. In the United Kingdom most nationally significant projects are private or are built under frameworks. German and Dutch grid operators: in six years Amprion published no works call at all, TransnetBW 15, TenneT Netherlands 8; the main trades (overhead lines, 525 kV cable, drilling, substations) go through qualification systems (41, 84 and 48 qualification notices at TransnetBW, TenneT Germany and TenneT Netherlands). Where the operator does tender openly (50Hertz, 81 works calls) the display step leads by one to seven months and the decision comes after the call (8 of 9 sections).
4. **Design is bought before the permit step; works and fit-out after.** Finland: after the start-of-planning notice 11.6% have a design tender, and 12.9% in the same window before. Czechia: for state agencies a design call was already out before the notification in 43 cases, against 13 in the year after. The Finnish design card is PROVEN against random days but has 13.5% in the window before against 14.2% after: coincident, shown as PARTIAL. Irish hospitals: 3 design tenders in the two years after the planning application against 9 in the two years before. Ireland's planning board is the exception on the other side: after it approves, a named design or supervision services tender follows in 9.2% of cases within a year against 2.4% in the year before. The signal is for contractors and equipment suppliers, and in Ireland also for the engineering firms that supervise.
5. **Impact assessments are a watch list, not a forecast, unless the register prints a display or consultation step.** Czechia: about 1 notification in 12 is followed by a call on TED inside two years (1 in 6 for regions and municipalities), no card above PARTIAL. Finland: 7 of 42 public developers' cases followed within four years. Germany: negative screenings 2.7% on TED (DEAD), 6.1% with national notices. Austria: all three steps PARTIAL (first public notice 7 of 14, decision 11 of 31 against 38% on random days); the signal is carried by federal rail projects (8 of 10 decisions followed), wind and other energy projects almost never show a works call on TED. The exceptions are Portugal (consultation opened: 22 of 89, lift 2.99, median lead 338.5 days; PROVEN) and the Catalan water agency (project on display: 33 of 100, none in the window before, median lead 406 days; PROVEN, with a lift of about 2.3 once the thin early tender rows are left out, not the 15.5 on the card). Slovakia: screening notices 51 of 377 (14%) against 3.5% on random days, road and rail 35 of 122 (29%), but the rate falls from 17% before the cut date to 6.2% after (PARTIAL). Flanders: first EIA document 14 of 133, below random days (DEAD).
6. **The tenders that follow are mostly national, not on TED.** Finland: most road jobs are only on the national portal. Spain: with the national portal the rail display signal rises from 115 of 437 (26%) to 177 of 436 (41%). Germany: with the open national list the rates roughly double (display 6.8% to 15.5%). A supplier who watches only TED sees half of the outcome. Andalusia adds a second lesson: the works calls are packages titled by province, and the project names stand only in the lot titles (10 of 29 display hits were found only there).
7. **Fit-out is not predictable from the building permit alone.** France: 18 named equipment calls for 208 new hospital and school buildings. Ireland: 4 medical equipment tenders naming hospital and department after 68 applications, 3 before. Irish schools: 9 furniture or equipment tenders naming the school after 615 applications (DEAD), none naming school and project. Fit-out WORKS do follow (four of the 29 Irish hospital pairs are fit-out contracts), equipment is bought through frameworks that do not name the building. Poland, hospital building permits: per hospital an equipment call is as frequent before the permit as after (71.0% against 71.8% within 730 days), but by volume hospitals with a permit for a larger job raise their equipment call count 1.32 times faster than hospitals without one (interval 1.18 to 1.47; 154 against 77 hospitals), with no effect in the first year: an account list for years 2 and 3, not a dated signal.


## Spain: display, approval and expropriation notices in the official gazette (BOE) for rail, roads and state water works, against the national tender portal; Italy EIA portal; Portugal consultation portal; Catalonia water agency; Andalusia water projects (BOJA)

Period: BOE issues 2021-01-01 to 2026-11-28. Tender side: TED 2021-01-04 to 2026-11-27, plus all 16,372 BOE section V-A tender announcements of the two ministries. Verdict = the bench card's verdict (scored on Fly, 28 Nov 2026).

### Where it is public
- BOE open data API, one JSON summary per day: https://www.boe.es/datosabiertos/api/boe/sumario/YYYYMMDD (header `Accept: application/json`). No key, no login.
- Each notice: https://www.boe.es/diario_boe/txt.php?id=BOE-B-YYYY-NNNNN. Section V-B carries the permit steps; section V-A carries the ministries' tenders.
- Licence: the BOE legal notice allows reuse with the source named (https://www.boe.es/informacion/aviso_legal/). I did not re-read it today.
- Signal date is the BOE issue date. It was read back on the page for every bundle.

### 1. Rail: project on public display for land occupation — PROVEN
- **Rule:** if ADIF or ADIF Alta Velocidad puts a named construction project on public display in the BOE for the declaration of need of occupation, expect its works tender naming the same project within 730 days.
- **Join:** same buyer plus the distinctive words of the quoted project name, in the same order, in the tender title. These notices carry no shared number.
- **Numbers:** 530 signals, 437 scored, 116 hits (27%, interval 23% to 31%). Random days 2.8%, lift 8.3 (4.5 to 15.4); the same length of time just before the signal 1.2%.
- **Lead:** median 253 days, middle half 153 to 408.
- **Coverage:** 156 of 640 ADIF works tenders on TED caught (24%).
- **Out of time:** 28% (85 of 306) before 2023-05-05, 24% (31 of 131) after.
- **Already out:** 23 of 530 had a works tender naming the project on or before the notice, 18 of them only before. The bench shows 0.
- **Left out, counted:** 110 notices on modified or complementary projects, 138 without a quoted name, 18 with names too short, 107 repeats, 72 studies, 60 other.
- **Hand-read of all 128 matches:** 124 same project, 3 another section or contract, 1 related contract.
- **Lower bound:** the tender side is TED only; ADIF works below the EU threshold are not seen.
- **Tuning (wait):**

| Window | Scored | Hits |
|---|---|---|
| 365 d | 514 | 89 (17%) |
| 730 d | 437 | 116 (27%) |
| 1095 d | 360 | 108 (30%) |

- **Cases:**
  - Saw 2023-01-21: Atocha phase 2 through station on display (https://www.boe.es/diario_boe/txt.php?id=BOE-B-2023-2042). Predicted a works tender by 2025-01-20. Happened 2023-06-20, 150 days later, about EUR 497 million (https://ted.europa.eu/en/notice/-/detail/367524-2023).
  - Saw 2022-06-14: burying of the R2 line in Montcada i Reixac (https://www.boe.es/diario_boe/txt.php?id=BOE-B-2022-19109). Happened 2022-12-14, 183 days later, about EUR 516 million (https://ted.europa.eu/en/notice/-/detail/695551-2022).
  - Saw 2021-09-13: Fuente de San Luis station, track and catenary (https://www.boe.es/diario_boe/txt.php?id=BOE-B-2021-38288). Happened 2022-05-24, 253 days later (https://ted.europa.eu/en/notice/-/detail/275714-2022).
  - Open today: Murcia–Cartagena section El Reguerón–Riquelme (https://www.boe.es/diario_boe/txt.php?id=BOE-B-2025-3942), window to 2027-02-05.
- **Supplier use:** about 8 months of notice on a named rail job, and the notice lists the municipalities; enough time to line up partners and subcontractors.
- **Who else sees it:** anyone reading the BOE. I did not check whether alert services link these land notices to later tenders.

### 2. Roads: project on public display — PROVEN for keys not yet in a tender, PARTIAL unfiltered
- **Rule:** if a BOE V-B notice puts a state road project on public display and prints its project key (Clave), and no tender notice quoting that key has been published before, expect a tender quoting the key within 1095 days.
- **Join:** the exact key, for example 12-SO-3220. A layout key T2-SO-3220 is always looked up as works key 12-SO-3220.
- **Signals:** 259 keys; the filtered file keeps 246. A further 209 display notices print no key; I fetched their bodies and 322 of the 343 keyless display and approval notices have none there either.
- **Bench, filtered:** 51 of 144 (35%, interval 28% to 44%), median lead 471 days (middle half 301 to 783). Out of time 37% (37 of 101) before 2023-02-21, 33% (14 of 43) after.
- **Bench, unfiltered:** 51 of 146; fails because 12 of 77 keys were in an earlier call, mostly the design contract.
- **Tuning (wait):** 730 d 22% (41 of 184); 1095 d 35%; 1460 d 39% (35 of 89).
- **Works tenders only (my count):**

| Window | Scored | Works tender followed |
|---|---|---|
| 365 d | 233 | 19 (8%) |
| 730 d | 190 | 38 (20%) |
| 1095 d | 146 | 48 (33%) |
| 1460 d | 89 | 34 (38%) |

  62 ever followed, median lead 514.5 days. A works call or award was already out for 7 of 259.
- **By document, at 1095 d:** layout project 32 of 86 (37%); construction project 16 of 45; preliminary project 0 of 9; route study 0 of 5.
- **By key class:** 3x (local improvements) 33 of 77 (43%) at 1095 d and 22 of 34 (65%) at 1460 d, median lead 472 days. Classes 1x, 2x, 4x (motorways) 15 of 44, median lead 824 days.
- **Coverage:** of 295 road works tenders with a key in BOE V-A since 2022-07, 68 (23%) had an earlier display or approval notice. Most resurfacing and repair works need no public display.
- **Cases:**
  - Saw 2021-02-01: key 12-SO-3220 on display (https://www.boe.es/diario_boe/txt.php?id=BOE-B-2021-4316). Happened 2023-07-26, 905 days later, about EUR 100 million (https://ted.europa.eu/en/notice/-/detail/454323-2023).
  - Saw 2021-03-09: key 41-O-5670, access to the port of El Musel (https://www.boe.es/diario_boe/txt.php?id=BOE-B-2021-11631). Happened 2023-05-26, 808 days later, about EUR 236 million (https://ted.europa.eu/en/notice/-/detail/313133-2023).
  - Saw 2022-07-30: key 14-S-6050, A-67 Polanco–Santander (https://www.boe.es/diario_boe/txt.php?id=BOE-B-2022-24060). Happened 2023-05-26, 300 days later (https://ted.europa.eu/en/notice/-/detail/313819-2023).
  - Open today: key 12-Z-4340 (https://www.boe.es/diario_boe/txt.php?id=BOE-B-2024-39395), window to 2027-10-31. 93 display predictions are open.
- **Supplier use:** one to three years of notice on a named road section; watch for the key in tender feeds, form the joint venture, price local quarries and asphalt.
- **What to tune:** the window; drop preliminary projects and route studies; class 3x keys convert fastest.

### 3. Roads: final approval — PROVEN for keys not yet in a tender, PARTIAL unfiltered
- **Rule:** as in section 2, for the notice that approves the public-display file and gives final approval; window 730 days.
- **Signals:** 218 keys; the filtered file keeps 204. A further 134 approval notices print no key.
- **Bench, filtered:** 52 of 141 (37%, interval 29% to 45%), median lead 274.5 days. Out of time 39% (39 of 99) before 2024-01-09, 31% (13 of 42) after.
- **Bench, unfiltered:** 53 of 147; fails because 13 of 81 keys were in an earlier call.
- **Tuning (wait):** 365 d 21% (39 of 182); 730 d 37%; 1095 d 44% (40 of 91).
- **Works only (my count):** 365 d 38 of 193; 730 d 51 of 147; 1095 d 39 of 94; layout projects 33 of 68 (49%) at 1095 d. Already out for 8 of 218.
- **Sequence:** 162 keys have both steps; the approval comes a median 246.5 days after the display.
- **Cases:**
  - Saw 2022-08-10: key 12-BU-4290, A-73 Quintanaortuño–Montorio (https://www.boe.es/diario_boe/txt.php?id=BOE-B-2022-24820). Happened 2023-01-04, 147 days later, about EUR 106 million (https://ted.europa.eu/en/notice/-/detail/6430-2023).
  - Saw 2022-03-22: key 29-CA-4140, Tres Caminos junction (https://www.boe.es/diario_boe/txt.php?id=BOE-B-2022-9044). Happened 2022-09-20, 182 days later (https://ted.europa.eu/en/notice/-/detail/510928-2022).

### 4. Roads: expropriation notices — PARTIAL, too late
- 171 keys. 48 of 147 (33%) within 365 days, median lead 45 days.
- 53 of 98 keys were already in a call; 43% of linked signals have their only tender before the signal.
- Case: saw 2022-08-26, key 12-CC-3590 (https://www.boe.es/diario_boe/txt.php?id=BOE-B-2022-25724); works tender 19 days later, 2022-09-14 (https://ted.europa.eu/en/notice/-/detail/499721-2022).
- Use it as a last-call check, not an early warning.

### 5. Rail expropriation notices — PARTIAL
- 214 signals, 193 scored, 23 hits (12%, interval 8.1% to 17%; the lower end must reach 10%). Lift 3.4, median lead 107 days.
- By my count 52 of 214 had a works tender before the notice.

### 6. Water projects on display — dead in practice
- 51 keys, 20 scored, 2 hits. Water tenders rarely quote the key printed in the display notice.

### 7. Italy, EIA portal va.mite.gov.it — dead for now
- Public pages: the notice list at https://va.mite.gov.it/it-IT/Comunicazione/AvvisiAlPubblico and one page per project (https://va.mite.gov.it/it-IT/Oggetti/Info/<id>). Plain HTML, no API.
- Crawled 1,275 notices for 913 projects, 2017-06-01 to 2026-11-23. Most are private wind and solar; roads 27, ports 19, water works 11, rail 8, airports 5.
- 66 projects have a public or publicly owned proponent: ANAS 18, RFI 14, airports 9, Terna 8, SNAM 7, motorway concessionaires 4, port authorities 4, Acquedotto Pugliese 2.
- A CUP appears on 7 of 913 pages, so there is no exact join.
- Name match to the same buyer's TED tenders: 5 of 53 within 730 days, 6 of 43 within 1095; 7 of 66 had a matching tender before the notice. Two of the matches are a different lot or contract when read.
- Too few per buyer to score (largest group 18).

### What failed or was not done
- PLACSP (the national platform) was not checked for misses, so all hit rates are lower bounds; the gap is largest for rail.
- Spanish impact statements (BOE section III) print no key. Rough name-join measure: 61 road or rail statements and reports since 2021; 2 of 21 statements and 0 of 25 reports were followed by a works tender within 730 days. Too few and too early.
- Ports, coast and airport notices in V-B carry no keys and are mostly concessions; not measured.
- From 2026 road tender titles lead with a new file number (OC-J-26006) with the old key behind it. The join still works; re-check in 2027.
- The rail bench file still contains the 4 land-display matches the hand-read rejected (3%).
- Layout-key cases (T2-… against 12-…) have no bundle, because the two documents print different strings.
- Portugal was not started.

### Round 2 (2026-11-28): clean-up, national platform check, Portugal, Catalonia

#### 1. Clean-up of the rail join
- Rule tightened: the section words of the project name must appear in the tender title in the same order and the same section. Re-scored on TED only: land display PROVEN, 115 of 437 = 26% (round 1: 116 of 437 = 27%), lift 9.03 (interval 4.71 to 17.33), median lead 253 days, 150 of 640 tenders caught (23%). Knob 365 / 730 / 1095 days: 17% (87 of 514) / 26% / 30% (107 of 360). Before the cut date 27%, after 24%.
- Of the 4 matches rejected by hand in round 1, 3 now match the right tender and 1 is gone. One further wrong match is gone. One true match was lost (BOE-B-2022-3091). One pair (Antequera-Granada electrification) cannot be told apart by name and is kept out of the bundles.
- Late expropriation, TED only: PARTIAL, 22 of 193 = 11%, lift 3.48, lead 95.5 days.
- Layout-key road cases: 3 bundles written; the common string (for example "2-SO-3220") is printed in both documents.

#### 2. Miss check on the national platform (PLACSP)
- Harvest: 9,209 folders of ADIF, ADIF Alta Velocidad and the state road directorate from the open syndication files; 1,851 works tender calls since 2021 (rail 1,385, of which 436 are also on TED; roads 466, of which 174 on TED). File: lab/corpus_extra/w4pi-es-placsp-works.jsonl.
- Rail land display, TED + PLACSP: PROVEN, 177 of 436 = 41% (interval 36% to 45%), lift 5.30 (3.61 to 7.77), median lead 311 days, 97% at least 30 days ahead. Knob: 23% (116 of 513) / 41% / 48% (171 of 359). Before the cut 41%, after 39%. Tenders caught: 228 of 1,589 (14%).
- My own count with the same rule is 191 of 437 (44%); the bench counts 14 fewer and I did not trace why.
- 78 matches exist only on PLACSP; 69 of them are below the EU works threshold (median EUR 2.13M). Read by hand: 77 the same project, 1 wrong (phase 0 against phase 1).
- Coverage, own count: 199 of 1,251 ADIF works calls were preceded by a display notice (16%); at or above EUR 5.382M, 127 of 428 (30%).
- Already out, own count: 21 of 530 on TED only, 44 of 530 (8.3%) with PLACSP.
- Rail late expropriation, TED + PLACSP: 40 of 193 = 21%, lift 3.54, lead 87 days. It passes the thresholds but is a late signal: 39% of the notices have a matching tender in the same length of time BEFORE the notice; own count already out 96 of 214 (45%).
- Roads: almost no change, because the road directorate's tenders were already covered by BOE section V-A and TED. Display 52 of 146 = 36% (TED only 51), lead 446.5 days; approval 56 of 147 = 38% (TED only 53), lead 271.5 days. Both stay PARTIAL on the "key already in an earlier tender" check (12 of 78 and 13 of 82 keys). Already out, own count: display 12 to 15 of 259, approval 13 to 15 of 218.
- Exact key on rail: not possible. PLACSP gives the ADIF file number, but 0 of 530 display notices and 0 of 343 notice bodies print one. The name rule stays the only join.

#### 3. Portugal
- Signal lists: participa.pt (every environmental impact consultation, first day of the consultation period) and the APA SIAIA register (every process, proponent, decision date). Public proponents 2019-2025: 104 consultations, 101 favourable or conditionally favourable DIA decisions, 30 RECAPE consultations (conformity of the execution project).
- Tender side: TED plus the BASE open data of procedure announcements in the official journal: 6,253 works announcements 2018-2026 of the 66 signal buyers (486 also on TED). File: lab/corpus_extra/w4pi-pt-base-works.jsonl.
- Join: same buyer, and the most distinctive word plus 3 of the 4 most distinctive words of the project name in the tender title (whole words).
- Consultation step: PROVEN, 22 of 89 = 25% (interval 17% to 35%), lift 2.99 (1.38 to 6.46), median lead 338.5 days, all at least 30 days ahead. Knob: 14% (13 of 96) / 25% / 31% (23 of 75). Before the cut 27%, after 19%. Same time before the signal: 1.4%.
- DIA step: PROVEN, 25 of 79 = 32% (22% to 43%), lift 4.78 (1.98 to 11.52), median lead 239 days. Knob: 23% (21 of 93) / 32% / 38% (25 of 65). Before the cut 35%, after 25%. The decision date is not a proven public day, so the bench scores it 21 days late. Same time before the signal: 12%.
- RECAPE step: PARTIAL, 7 of 27 = 26%, lift 1.45 (0.54 to 3.89), lead 478 days; too few.
- Already out, own count: consultation 3 of 104 (3%), DIA 10 of 101 (10%), RECAPE 5 of 30 (17%).
- Mirror window, own count (year before against year after): consultation 2 against 12; DIA 6 against 20.
- By sector at 730 days, own count. Consultation: road and rail 6 of 17, water 6 of 20, municipal 6 of 23, metro 2 of 3, grid 0 of 18, ports 0 of 5. DIA: municipal 10 of 24 (8 of them already out), road and rail 7 of 19, water 4 of 13, metro 3 of 6, grid 0 of 15.
- The grid operator never matches: its works are bought through qualification systems, not named tenders.
- Hand reading of the automatic matches: consultation 26 read, 23 the same project, 3 wrong; DIA 32 read, 28 the same, 2 unclear, 2 wrong; RECAPE 6 of 6. About one in nine automatic matches is wrong, so the bench hit rates are slightly high.
- Cases: Metro do Porto Linha Rubi (consultation 2022-10-06, DIA 2023-03-10, tender 2023-05-11); Metropolitano de Lisboa Linha Vermelha (consultation 2022-04-21, DIA 2022-08-26, announcement 1252/2023 on 2023-01-30, 284 and 157 days); Infraestruturas de Portugal Algarve line electrification Faro – Vila Real de Santo António (consultation 2019-12-05, DIA 2020-05-29, announcement 12407/2020 on 2020-10-30, 330 and 154 days).

#### 4. Catalonia: water agency projects in the regional gazette
- Why this one: the Catalan Water Agency prints a project key (LSA sanitation, LAB supply and dams, LME river works) in every gazette notice. Road and rail notices of the regional department with a key are only a few dozen, mostly studies; Infraestructures.cat tenders do print that key, but there are too few events for a card.
- Signal list: all 1,541 gazette issues from 2020-12-21 to 2026-11-27 read through the gazette's own summary service (132,710 documents). One event per key and step from 2021: display 129, approval 129, land occupation 64 (140 distinct keys).
- Tender side: the Catalan procurement platform open data: 873 tender calls of the agency, 116 of them works.
- Date trap: the open data dates a tender by the last corrected version of the announcement. I read the first publication from the platform record for all 116 works tenders; 37 were 4 to 113 days earlier. The first publication is used everywhere.
- Join: the key printed in the tender text (fewer than one in ten works tenders), otherwise the same name rule as Portugal.
- Display step: PROVEN, 33 of 100 = 33% (25% to 43%), lift 15.49 (4.03 to 59.57), median lead 406 days, all at least 30 days ahead. Knob: 14% (16 of 117) / 33% / 41% (33 of 81). Before the cut 27%, after 47%. Same time before: 0%. It catches 40 of the agency's 118 works tenders (34%).
- Approval step: PROVEN, 29 of 95 = 31% (22% to 40%), lift 59.0 over a baseline of 0% (interval 3.66 to 951.88), median lead 281 days. Knob: 22% (26 of 116) / 31% / 27% (20 of 75). Before the cut 21%, after 52%. Catches 39 of 118 (33%).
- Land occupation step: PARTIAL, 4 of 53 = 7.5% at 365 days. Dead.
- Already out, own count: display 2 of 129, approval 1 of 129, land occupation 0 of 64. Counting contracts of any type (project drafting, press notices, expropriation assistance), 56% of display notices have an earlier agency contract with the key or name.
- Mirror window, own count: display 1 before against 16 after (117 closed years); approval 1 against 26 (116).
- By kind at 730 days, own count. Display: supply and dams 17 of 35 (49%), river works 10 of 21 (48%), sanitation 6 of 44 (14%). Approval: 15 of 30, 9 of 22, 5 of 43.
- Sanitation check: other bodies do not tender these projects under the same name. Against 22,595 works tenders of 1,436 other Catalan bodies, only the brine collector projects (tendered by Infraestructures.cat under its own key) match, 2 real cases.
- Hand reading: display 48 matches read, 47 the same project, 1 wrong (Igualada treatment plant matched to the Igualada collector tender); approval 38 read, 37 the same, 1 wrong (the same case).
- Case: Calafell treatment plant extension, key LSA.00166/01 in both documents: display 2021-05-21, approval 2021-08-09, works tender first published 2021-11-19, EUR 6.65M. Largest: Castelldefels storm-water pumping station, display 2024-06-20, approval 2024-10-02, works tender 2025-04-23, EUR 12.1M (307 and 203 days).

#### What this adds up to
- The first display step works in three registers with public bodies as owners: Spanish rail 41% within two years, Portugal 25% to 32%, Catalan water 31% to 33%, with median leads of 8 to 13 months and almost no tender already out.
- Late steps do not: rail late expropriation, Portuguese RECAPE and Catalan land occupation mostly come after the tender or are followed by nothing.
- Scoring on TED alone understates a national signal: adding PLACSP moved rail from 26% to 41%.
- An exact key exists only for Spanish state roads and for a minority of Catalan tenders; everywhere else the join is by project name and needs hand reading (1 wrong in 78 for rail, about 1 in 9 for Portugal, 1 in 48 for Catalonia).

#### Evidence and files
- Bundles, all valid, no e-mail address in any text: rail PLACSP 77 hits; layout-key 3; Portugal consultation 18 hits + 12 misses + 8 open; DIA 25 + 12 + 8; RECAPE 6 + 12 + 2; Catalonia display 37 + 12 + 8; approval 36 + 12 + 8.
- The 30-hit target is met for rail PLACSP and both Catalan signals. Portugal has fewer hits than 30 because that is all the hand-confirmed matches there are.
- Catalan bundles keep only the heading of the gazette notice (the body lists private landowners) and only the tender fields of the platform record.
- pairs.csv: 521 pairs (round 1: 319; plus 3 layout-key, 77 rail PLACSP, 49 Portugal, 73 Catalonia).
- Open predictions bundled: 8 per Portuguese and Catalan step (2 for RECAPE), for example the Darnius-Boadella dam valve rehabilitation (display 2026-06-19, approval 2026-09-28) and the Leixões north container terminal (consultation 2025-12-19).
- Not done: Spanish state water bodies (confederations, ACUAES, SEIASA); Andalusia.

### Spain: project notices of the state water bodies (round 3)

**Question.** Do project notices of the Spanish state water bodies in the state gazette (BOE) come before the works call for the same project?

**Answer.** Yes for public display and for approval; no for expropriation.

#### Sources

- **Signal side:** BOE section V-B, 2021-01-01 to 2026-11-27 (231,869 BOE items read, 97,000 in V-B).
  - 713 notices of the state water bodies name a construction project: 403 public display, 72 approval, 238 expropriation.
  - One event per project and step: display 352, approval 69, expropriation 195.
- **Tender side:** the national platform PLACSP, 71 monthly archives read again for these bodies.
  - 3,640 dated tenders, 991 works calls, 886 of them dated 2021 or later.
  - Tender date is the first tender announcement on the platform.
- **TED adds nothing:** 58 of 60 TED works calls of these bodies since 2021-03 are on PLACSP; the other two are service contracts filed as works.
- **BOE section V-A adds nothing:** all 389 tender announcements naming works are on PLACSP, and the BOE date is later in all 389 (median 11 days).

#### Who publishes and who tenders

Display events by body:

| Body | Display events |
|---|---|
| DG Desarrollo Rural (state irrigation) | 65 |
| CH Miño-Sil | 64 |
| Dirección General del Agua | 51 |
| Canales del Taibilla | 48 |
| CH Segura | 34 |
| CH Guadiana | 29 |
| CH Júcar | 22 |
| CH Cantábrico | 17 |
| CH Ebro | 10 |
| CH Guadalquivir | 7 |
| CH Duero | 5 |

- Display events by year: 2021 52, 2022 62, 2023 93, 2024 47, 2025 46, 2026 52.
- ACUAES, ACUAMED and SEIASA publish no project notices of their own (0 events). They appear only as tendering bodies.
- The body that displays is often not the body that tenders: 46 of the 100 right display hits.
  - DG Desarrollo Rural to SEIASA: 19.
  - DG Agua to ACUAES: 13.
  - A confederation to ACUAES, DG Agua or ACUAMED: 14.
- For that reason all state water bodies are scored as one buyer group.

#### Join

- **Key rule:** the project key (clave, such as 01.415-0039/2111) printed in the notice and in the tender title or file number. The Dirección General del Agua uses the clave as its platform file number. Punctuation differs between gazette and platform, so digits are compared.
- **Name rule:** otherwise the same rule as for my road and rail notices (most distinctive word plus at least 3 of the 4 most distinctive words of the project name, whole words, in the tender title).
- The bench regex and my offline rule agree on all 610,456 (event, works tender) pairs.
- Every automatic match was read by hand: 162 display, 21 approval, 27 expropriation. Wrong project in 10, 2 and 8.

#### Public display (PROVEN)

- **Card:** 42% (105/252, interval 36 to 48%) within 730 days; random-days baseline 1.7%; same window before 5.2%; lift 21.60 (8.87 to 52.62).
- **Lift over matched organisations:** 211 (13.18 to 3377.22).
- **Lead:** median 205 days, middle half 132 to 353; every hit at least 30 days ahead; 0% not ahead.
- **Other windows:** 365 days 35% (104/298), lift 20.68; 1095 days 46% (91/197), lift 21.11.
- **Cut date 2023-08-14:** 43% (76/176) before, 38% (29/76) after; holds.
- **Share of tenders caught:** 180 of 1,003 in scope (18%).
- **Own mirror count:**
  - 365 days, 246 events with both windows inside the data: 6 before against 86 after.
  - 730 days, 138 events: 9 before against 52 after.
- **Already out:** a matching works call on or before the notice day for 27 of 352 (8%).
- **After hand reading:** 100/252 = 40%; median lead 193 days.
  - Lead 30 to 89 days: 12; 90 to 364 days: 66; 365 to 730 days: 22; none under 30 days.
  - Key printed on both ends: 8.
- **Value of matched calls:** median 3,243,547 EUR; 73 of 100 are below the EU works threshold, so they never reach TED.

Right hits by notice body, window 730 days:

| Notice body | Right hits / scored |
|---|---|
| CH Miño-Sil | 32/46 |
| Canales del Taibilla | 18/27 |
| DG Agua | 15/25 |
| DG Desarrollo Rural | 19/61 |
| CH Duero | 3/4 |
| CH Júcar | 5/20 |
| CH Guadiana | 4/21 |
| CH Segura | 2/24 |
| CH Cantábrico | 2/14 |
| CH Ebro | 0/8 |
| CH Guadalquivir | 0/2 |

The signal lives in four bodies (Miño-Sil, Taibilla, DG Agua, DG Desarrollo Rural: 84/159). The other confederations give 16/93.

#### Approval (PROVEN, small)

- **Card:** 33% (15/45, interval 21 to 48%); baseline 0.3%; same window before 13%; lift 24.11 (2.06 to 282.51). The interval is wide because only 45 events are scored.
- **Lead:** median 90 days, middle half 44 to 121; 73% at least 30 days ahead; 1 hit inside 7 days.
- **Other windows:** 365 days 32% (20/62), lift 30.45; 1095 days 37% (14/38).
- **Cut date 2023-05-12:** 34% (11/32) before, 31% (4/13) after; holds.
- **Own mirror count:** 365 days (56 events) 6 before against 19 after; 730 days (20 events) 0 against 9.
- **Already out:** 9 of 69 (13%).
- **By body:** DG Agua 13/28, Taibilla 2/7, the rest 0/10.
- **After hand reading:** all 15 scored hits are right; the two wrong matches fall outside the scored window. 4 right hits have a lead under 30 days.
- **Value of matched calls:** median 8,193,070 EUR.

#### Expropriation (PARTIAL, dead as a lead signal)

- **Card:** 8.1% (13/160, interval 4.8 to 13%) within 365 days; baseline 2.6%; same window before 42%; lift 2.86 (1.03 to 7.97); median lead 42 days.
- **Fails:** hit rate, random-days lift and cut date (9.8% (11/112) before, 4.2% (2/48) after).
- **Own count:** a matching works call was already out for 102 of 195 notices (52%).
- **Mirror:** 365 days 50 before against 11 after; 730 days 27 against 8.
- **After hand reading:** 11/160 = 7%.
- The land step comes after the tender. Use display and approval only.

#### Recall

Of the 592 works calls of the state water bodies on PLACSP since 2023-01-01:

| Size of call | n | Display notice first (within 730 d) | Display or approval first |
|---|---|---|---|
| All | 592 | 119 (20%) | 127 (21%) |
| At least 1M EUR | 251 | 74 (29%) | 81 (32%) |
| At least 5.382M EUR | 98 | 35 (36%) | 38 (39%) |

Calls of at least 1M EUR with a display or approval notice first, by tendering body: ACUAES 15/31, Taibilla 18/42, DG Agua 10/25, SEIASA 22/65, Miño-Sil 6/11, ACUAMED 3/10, Segura 2/19, Ebro 3/18, Guadalquivir 1/15, Duero 1/5, Guadiana 0/4, Júcar 0/3, Tajo 0/2, Cantábrico 0/1.

#### Best cases

- **Río Saja:** CH Cantábrico display 2021-02-25 (BOE-B-2021-9099, clave 01.415-0039/2111); DG Agua works call 2022-11-04, file 01.415-0039/2111, 5,480,830.16 EUR; lead 617 days; same key on both ends.
- **EDAR de Torrent:** CH Júcar display 2021-09-30 (BOE-B-2021-40347, clave 08.346.683/2111); DG Agua works call 2022-11-04, file 08.346-0683/2111, 26,665,417.47 EUR; lead 400 days.
- **Río Adra:** display 2023-02-07 (BOE-B-2023-3920); works call 2024-08-23, file 06.435-0190/2111, 3,631,868.68 EUR; lead 563 days; identical key.
- **Argamasilla de Alba:** display 2022-11-16 (BOE-B-2022-35772); works call 2023-12-29, file 04.313-0382/2111, 5,141,938.31 EUR; lead 408 days.

#### Evidence

- **Bundles:** display 45 hits, 12 misses, 10 open; approval 18 hits, 12 misses, 10 open; 107 of 107 valid.
- **Tender date:** read on the platform page in all 63 hits.
- **Join type in the hit bundles:** identifier 14 (7 display, 7 approval), organisation plus object 49 (38 and 11).
- **Lead in the hit bundles:** display median 239 days (84 to 694); approval median 94 days (2 to 301).
- **Texts:** `signal.txt` keeps the heading block of the BOE page only; `tender.txt` keeps the tender fields, with winner and contact lines removed. All texts were scrubbed before quoting.
- **Pairs:** `pairs3.csv`, 63 rows.
- **Open predictions:** 57 display and 19 approval notices with an open window and no call yet.

#### Limits

- **Name rule false matches:** twin projects and phases, left and right bank, related projects in the same town, two-word names. 10 of 162 display matches are wrong; 5 of them sit inside the scored window and stay in the bench file.
- **Poor extracted names:** a few events have one, and key digits or plan codes sometimes enter the distinctive words. Those events can match only by key.
- **True misses:** emergency works and in-house orders have no tender.
- **Other confederations:** they hit rarely (16/93). The reason was not traced notice by notice.
- **Irrigation:** several SEIASA calls come 800 to 1,200 days after the display, outside the 730-day window.
- **Crawl:** one request at a time, at least 1.2 s apart for the BOE and 4.6 s for the platform, with back-off. No Hilma dates used.

#### Not done

- Splitting the display file by body family (the four working bodies against the other confederations).
- Dropping code-like words from the name rule.
- Reading the platform's in-house order feed to explain the confederation misses.
- Andalusia (BOJA against the regional platform): not needed and not started.

### Andalusia: water projects on display and approved in the regional gazette (BOJA) (round 5)

**Verdict.** Both Andalusian signals come back PARTIAL on the bench. Only Andalusia was measured; no second region was done. The effect is strong for notices from 2022 and falls for notices from 2023.

| Signal | Bench verdict | Hit rate at 730 days | Baseline (random days) | Before-window | Lift | Median lead |
|---|---|---|---|---|---|---|
| `w4pi-es-and-water-display` | PARTIAL | 29 of 70 = 41% (interval 31% to 53%) | 3.9% | 13% | 9.22 (3.05 to 27.86) | 342 days |
| `w4pi-es-and-water-approval` | PARTIAL | 11 of 18 = 61% (interval 39% to 80%) | 7.5% | 11% | 6.19 (1.51 to 25.41) | 311 days |

- **Why PARTIAL (display):** it fails the out-of-time check. Before the cut date 2023-02-13 it scores 26 of 49 (53%), after it 3 of 21 (14%).
- **Why PARTIAL (approval):** only 18 scoreable signals (30 needed), and it also fails the out-of-time check (10 of 12 before 2023-08-07, 1 of 6 after).
- **Matched organisations without the signal:** 0.3% for display, 1.1% for approval.
- **Leakage:** every hit is at least 30 days ahead, and the bench finds 0% of linked signals with their only tender on or before the signal.

**Where public.** The signal is in the Boletín Oficial de la Junta de Andalucía (BOJA), section 5.2 "Otros anuncios oficiales", at https://www.juntadeandalucia.es/boja/. The notices are published by the provincial delegations of the water ministry for the Dirección General de Infraestructuras del Agua. The tender side is the Junta de Andalucía contracting portal, as aggregated by the national platform (monthly archives 2021-01 to 2026-11), plus TED.

**Signals issued.**
- **Display:** 92 events, 2022-01-03 to 2026-11-27 (2022: 44, 2023: 22, 2024: 6, 2025: 8, 2026: 12).
- **Approval after display:** 21 events (2022: 8, 2023: 8, 2024: 2, 2025: 1, 2026: 2).
- **Hits and misses:** all are in the signal files. Open predictions with no call yet: 20 display, 3 approval.
- **Roads directorate:** only 4 display and 2 approval notices name a project in five years, with no hit, so no signal file was written.

**Rule.** If the water directorate puts a named construction project on public display in the BOJA (or approves it after display), expect a works tender from the Junta's water bodies that names the same town(s) within 730 days.
- **Buyer group:** the Junta's water bodies are scored as one organisation.
- **Join:** the place words of the project name must appear in the tender title, lot titles or description. Two are required when the name has two or more; one plus a works word (EDAR, depuración, colector, abastecimiento) when it has one. The printed project key (e.g. A5.323.1154/2111) also counts.
- **Tender date:** the earliest of first announcement, first appearance in the feed, and bid deadline.

**Numbers.**
- **Lot titles matter.** My first join on platform titles found 19 display and 9 approval hits. The bench found 10 and 2 more, because the works calls are packages titled by province and the project names are only in the lot titles, which the TED notices print. I read all 12 by hand and all are right. After attaching the platform record of the same call, my counts equal the card at all three knob settings.
- **Wrong matches:** 0 found among the matches read by hand. That covers the 28 automatic matches at any lead from the first join and the 12 lot-title hits.
- **Tender already out:** 17 of 92 display events have a matching works call on or before the notice (10 of them with none after); for approval it is 3 of 21 (1 with none after). Part of these are design-and-build packages tendered before the projects were displayed.
- **Mirror windows (own count):**

| Signal | Window | Events with both windows in the data | Call before | Call after |
|---|---|---|---|---|
| Display | 365 days | 79 | 7 | 16 |
| Display | 730 days | 26 | 0 | 7 |
| Approval | 365 days | 19 | 0 | 8 |
| Approval | 730 days | 10 | 0 | 5 |

- **By cohort (display, 730 days):** 2022 H1 14 of 29, 2022 H2 8 of 15, 2023 H1 4 of 15, 2023 H2 2 of 7, 2024 1 of 4. Four of the later misses did get a call, 735 to 1,218 days after display.
- **Lead:** all 29 display hits are at least 196 days ahead. Approval hits are at least 102 days ahead, 8 of 11 at least 180 days.
- **Value of matched calls:** median 9.6 M EUR for display (6 of 29 below the EU works threshold of 5.382 M), 7.0 M EUR for approval (3 of 11 below).
- **Coverage:** display catches 26 of 275 works calls in scope (9.4%), approval 9 of 280 (3.2%). The scope is every works call of the whole ministry group, not only water projects.

**Knob (how long we wait for the tender).**

| Setting | Display: came true | Display: lift | Approval: came true | Approval: lift |
|---|---|---|---|---|
| 365 days | 16 of 79 = 20% | 4.32 | 8 of 19 = 42% | 8.85 |
| 730 days | 29 of 70 = 41% | 9.22 | 11 of 18 = 61% | 6.19 |
| 1,095 days | 31 of 65 = 48% | 9.71 | 10 of 13 = 77% | 3.71 |

**Worked cases.**
1. **El Cerrillo to Cerro Muriano (Córdoba), bulk water supply, key A5.314.1078/2111.**
   - Display: 2023-11-13, https://www.juntadeandalucia.es/boja/2023/217/54
   - Works call: 2025-06-25, file CONTR 2023 0001040050, https://www.juntadeandalucia.es/haciendayadministracionpublica/apl/pdc-front-publico/perfiles-licitaciones/detalle-licitacion?idExpediente=832118
   - Lead 590 days; estimated value 15.2 M EUR.
2. **Escañuela (Jaén), wastewater plant; one of three projects in one call.**
   - Display: 2022-04-18, https://www.juntadeandalucia.es/boja/2022/72/55 (Montizón the same day, Begíjar-Lupión on 2022-04-22).
   - Approval: 2022-08-24, https://www.juntadeandalucia.es/boja/2022/162/28
   - Works call: 2023-01-13, "Obras Depuración Municipios de Escañuela, Montizón y Begíjar-Lupión (Jaén)", three lots, file CONTR 2022 0000819750, TED 20386-2023, https://www.juntadeandalucia.es/haciendayadministracionpublica/apl/pdc-front-publico/perfiles-licitaciones/detalle-licitacion?idExpediente=467320
   - Lead 270 days from display, 142 from approval; estimated value 10.8 M EUR.
3. **El Guijo (Córdoba), wastewater plant, key A5.315.1043/2111; a lot-title case.**
   - Display: 2022-06-23, https://www.juntadeandalucia.es/boja/2022/119/46
   - Works call: 2023-02-01, "Obras de AA.VV. y EDAR en varios Municipios de Córdoba II", lot 2 "Obra de AA.VV. y EDAR de El Guijo", file CONTR 2022 0000861972, TED 66103-2023, https://www.juntadeandalucia.es/haciendayadministracionpublica/apl/pdc-front-publico/perfiles-licitaciones/detalle-licitacion?idExpediente=514068
   - Lead 223 days; 7.99 M EUR without VAT.

**Supplier use.** A water-works contractor or equipment supplier (treatment plants, collectors, pumps, pipes) sees the named town projects 7 to 17 months before the call. Projects displayed in the same province in the same quarter are tendered together as one call of two to four lots, 7 to 17 M EUR. The approval notice is the later, surer step. The 23 open predictions are a live list.

**What to tune.**
- Match on lot titles from the start; the portal's open search index has lot titles for every file.
- Test a 1,095-day or longer window on the 2023 cohort.
- Drop projects already inside a design-and-build package.
- Read the gazette daily (see the withdrawal limit below).

**Who else sees it.** BOJA is free and public, so affected landowners, town councils and local firms see it. Tender-alert services index the tender, not the display notice. A latecomer cannot rebuild the list, because the texts are withdrawn after six months.

**What failed.**
- **Second region:** not done. Galicia was dropped because xunta.gal did not answer from the box; Basque Country, Madrid and Valencia were not started.
- **Withdrawn notice texts:** BOJA withdraws the text of notices with personal data (land lists) six months after publication, on the page and in the PDF. 2022 is complete. From March 2023, 41 display and 10 approval notices titled only "el proyecto que se cita" can no longer be read and are not in the files. Another 24 delegation notices could not be assigned to a body. This is stated in the signal file note and may be part of the post-2023 fall.
- **Gazette coverage:** 2021 was not parsed (older page layout) and section 3 was not read.
- **Feed dates:** the portal date is 1 to 7 days earlier than the feed date in 16 of 41 checked calls. Bundles use the portal date; no hit changed.
- **Hosted-profile feed:** the harvest was cut off with no output. It was not needed, since the Junta bodies are in the aggregated feed.
- **Crawl rule slips:** three single requests to juntadeandalucia.es overlapped the running crawl, and my own stop signal froze the crawl for about 10 minutes.
- **Bundles:** 74 valid. Display has 30 hits, 14 misses and 10 open; approval has 11 hits (all the data has), 6 misses and 3 open. No personal names, e-mails or phone words were found in 193 scanned files.


## Czechia, Germany, Slovakia: EIA registers (Poland and the Dutch commission portal could not be listed)

### w4-permits-infra / central: Czech EIA register (Germany, Poland, Netherlands probed)

Round 1, Sat 28 Nov 2026. All figures measured. Organisations only.

#### Where it is public
Czech EIA information system (CENIA for the Ministry of the Environment). Open, no key; public-sector information under Act 106/1999, no licence statement on the site.
- List: `https://portal.cenia.cz/eiasea/view/eia100_cr?p=N` (23,031 procedures).
- One page per procedure: `https://portal.cenia.cz/eiasea/detail/EIA_<code>?lang=cs`.
- Each page gives the project name, the proponent, its company number (IČO, the same number TED uses as buyer id) and, per step, the date it was posted on the official board of the region.

#### The rule
If a body that buys through TED (same IČO) has a step of its project published in the EIA register, expect its call for tenders for the design (CPV 71) or the works (CPV 45) naming the same project within 730 days. Each step is its own signal: notification, screening conclusion, documentation on display, opinion.

#### How the list was built
- All 4,859 procedures changed since 1 Jan 2020 were read; 4,378 give an IČO.
- 1,161 procedures belong to 390 organisations whose IČO is a TED buyer 2021–2026.
- Biggest proponents: road directorate (175 procedures), rail administration (93), waterways directorate (17), grid operator (17), Prague transport company (16).
- 408 of 789 notifications come from companies that once published on TED; they are kept and labelled.
- Join: same IČO, and the notice text contains all of up to four distinguishing words of the project name, each within 80 characters of the next.
- Signal date is the board posting date. Against the document upload time on 4,536 notifications the median difference is 0 days; 1.7% were uploaded more than 7 days later.

#### Verdicts (bench cards, 730 days)
| Bench file | Signals in file | Verdict | Followed | Random days, same bodies | Lift (95% interval) | Median lead |
|---|---|---|---|---|---|---|
| w4pi-cz-eia-notification | 789 | no card yet | own count 45 of 527 | | | 389 d |
| w4pi-cz-eia-notification-public-bodies | 381 | PARTIAL | 37 of 250 (14.8%) | 14.8% | 1.0 (0.64–1.57) | 406 d |
| w4pi-cz-eia-notification-regional-municipal | 205 | PARTIAL | 22 of 136 (16.2%) | 10.0% | 1.48 (0.74–2.95) | 392 d |
| w4pi-cz-eia-screening | 706 | no card yet | own count 41 of 464 | | | 346 d |
| w4pi-cz-eia-screening-public-bodies | 351 | PARTIAL | 32 of 228 (14.0%) | 13.4% | 1.05 (0.63–1.74) | 361 d |
| w4pi-cz-eia-screening-regional-municipal | 186 | PARTIAL | 17 of 120 (14.2%) | 9.3% | 1.47 (0.69–3.16) | 189 d |
| w4pi-cz-eia-documentation | 159 | PARTIAL | 15 of 112 (13.4%) | 8.9% | 1.59 (0.73–3.48) | 581 d |
| w4pi-cz-eia-opinion | 139 | PARTIAL | 14 of 90 (15.6%) | 6.4% | 1.83 (0.62–5.38) | 492 d |

Every lift interval includes 1. The screening regional-municipal card also fails after the cut date (14 of 84 before, 3 of 36 after).

#### The knob (card values)
| Bench file | 365 d: followed, lift | 730 d: followed, lift | 1095 d: followed |
|---|---|---|---|
| notification-public-bodies | 21 of 319, 0.70 | 37 of 250, 1.00 | 40 of 200 |
| notification-regional-municipal | 13 of 171, 0.95 | 22 of 136, 1.48 | 21 of 108 |
| screening-public-bodies | 22 of 288, 0.74 | 32 of 228, 1.05 | 40 of 184 |
| screening-regional-municipal | 13 of 153, 1.06 | 17 of 120, 1.47 | 18 of 94 |
| documentation | 5 of 132, 0.62 | 15 of 112, 1.59 | 11 of 82 |
| opinion | 8 of 119, 1.18 | 14 of 90, 1.83 | 13 of 69 |

At 365 days nothing beats random days; the tender comes in the second year.

#### Own count (TED only; full table in `data/cz/tables.md`)
"Mirrored" is the same test on the same number of days before the signal. "Already out" means a matching call was published before the signal date.

| Step | 365 d | 730 d | 1095 d | Mirrored at 730 d | Already out (730 d set) | Median lead at 730 d |
|---|---|---|---|---|---|---|
| Notification | 25 of 677 (3.7%) | 45 of 527 (8.5%) | 45 of 393 (11.5%) | 12 of 252 (4.8%) | 26 | 389 d |
| Screening | 28 of 595 (4.7%) | 41 of 464 (8.8%) | 47 of 353 (13.3%) | 8 of 224 (3.6%) | 21 | 346 d |
| Documentation | 5 of 132 (3.8%) | 15 of 112 (13.4%) | 11 of 82 (13.4%) | 4 of 52 (7.7%) | 6 | 581 d |
| Opinion | 8 of 119 (6.7%) | 14 of 90 (15.6%) | 12 of 69 (17.4%) | 2 of 37 (5.4%) | 3 | 492 d |

Notification at 730 days, by group:
- **Proponent:** state bodies 15 of 114 (13.2%) against 5 of 39 before, no lift. Regions, municipalities and their companies 22 of 136 (16.2%) against 4 of 65 (6.2%). Companies 8 of 277 (2.9%).
- **Sector:** transport 25 of 159 (15.7%) against 5 of 62. Energy 4 of 44 against 0 of 23. Other construction 15 of 322 (4.7%) against 7 of 166. Medical 1 of 2.
- **Design or works:** 26 notifications were followed by a works call and 27 by a design call.
- **Country:** Czechia only.

#### Hand check, pairs, bundles
- 102 distinct automatic matches read: 81 are the same project with a design or works call, 10 are doubtful or only a preparatory service (archaeology, ground survey), 11 are wrong (neighbouring rail section, another object in the same town).
- The bench counts all automatic matches; pairs and bundles keep only the 81.
- `pairs.csv`: 160 pairs (notification 66, screening 64, opinion 16, documentation 14), 126 with the tender PDF opened; median lead 454 days.
- Bundles under `/bulk3/runs/prompthack-viran/evidence/w4pi-cz-eia-<step>/`, all valid: notification 50 hits + 12 misses, screening 49 + 12, opinion 15 + 12, documentation 12 + 12. Opinion and documentation have fewer than 30 true pairs.

#### Worked cases (both ends opened 28 Nov 2026)
1. **Brno trolleybus line.**
   - Saw: on 2025-01-23 the EIA notification "Trolejbusová trať Černovické terasy" of Dopravní podnik města Brna, a.s. (JHM1833, https://portal.cenia.cz/eiasea/detail/EIA_JHM1833?lang=cs); screening conclusion 2025-03-05.
   - Predicted: a design or works call naming the line before 2027-01-23.
   - Happened: works call 2026-05-27, TED 359724-2026 (https://ted.europa.eu/en/notice/-/detail/359724-2026), 489 days after the notification.
2. **Jihlava trolleybus tangent.**
   - Saw: notification 2023-09-05 by Dopravní podnik města Jihlavy, a.s. (VYS1243, https://portal.cenia.cz/eiasea/detail/EIA_VYS1243?lang=cs).
   - Predicted: a call naming the tangent before 2025-09-05.
   - Happened: works call 2024-09-10, TED 542735-2024 (https://ted.europa.eu/en/notice/-/detail/542735-2024), 371 days.
3. **Hospital site.**
   - Saw: notification 2022-02-03, "Parkovací dům v areálu Masarykovy nemocnice v Ústí nad Labem", Krajská zdravotní, a.s. (ULK1181, https://portal.cenia.cz/eiasea/detail/EIA_ULK1181?lang=cs).
   - Predicted: a call naming the parking house before 2024-02-03.
   - Happened: concession call for building it 2023-05-15, TED 288681-2023 (https://ted.europa.eu/en/notice/-/detail/288681-2023), 466 days.
   - One case only: the register has 7 hospital-site notifications in six years.
4. **Rail pattern.** Správa železnic, "Rekonstrukce ŽST Batelov včetně DOZ výhybny Spělov" (OV7214): notification 2022-06-29, works call 2024-06-27 (TED 383326-2024), 729 days. The design contract was awarded in 2021, before the EIA (result notice 101130-2021, seen in the tender table, not opened).

#### Second tender side: Czech national register (first pass, not benched)
Open data at https://isvz.nipez.cz/sites/default/files/content/opendata-rvz/ (JSON per year and month, all regimes including small contracts, buyer IČO in every record). Filtered to the 390 organisations: 184,345 procedures. Only signals from Feb 2024 can be scored, so only the 365-day window has enough cases.

| Step, 365 d | Signals | TED | TED or national | 365 d before |
|---|---|---|---|---|
| Notification | 241 | 12 (5.0%) | 20 (8.3%) | 7 of 110 (6.4%) |
| Screening | 210 | 12 (5.7%) | 20 (9.5%) | 6 of 100 |
| Documentation | 42 | 3 | 7 (16.7%) | 1 of 15 |
| Opinion | 44 | 5 | 9 (20.5%) | 4 of 20 |

40 national matches read: 28 are the same project, 8 are not, 4 are doubtful. Most of the 28 are small preparatory services of the road directorate (surveys, studies, even the contract to write the EIA notification); about 10 are a design or works contract proper. A stricter filter is needed before benching.

#### What a supplier does with it
- An engineering firm watches notifications of regions, cities and their transport companies; about half of the calls that followed were design calls, median lead about 13 months.
- A contractor or equipment supplier (traction power, signalling, boilers, water technology) watches screening conclusions and opinions; the works call names the project word for word.
- The notification file gives the size (line length, capacity) before any tender does.
- Limit: about 1 signal in 12 is followed by a TED call inside two years (1 in 6 for regional and municipal bodies). It is a watch list, not a forecast.

#### What to tune
- **Window:** 365 / 730 / 1095 days.
- **Proponent class:** dropping companies halves the list and loses 8 of 45 hits; dropping state bodies raises the lift from 1.0 to 1.48.
- **Step:** later steps have a higher rate and a smaller list.
- **Name pattern:** all four words now; the earlier "any two words" version was about 1 in 3 right and was thrown away.

#### Who else can see it
The register is public and searchable by IČO, and every Czech EIA consultancy knows it. I found no sign of a tender service joining it to tenders by company number; commercial Czech construction-lead services were not tested.

#### What failed or stays open
- Poland (bazaoos / soos.gdos.gov.pl): Liferay portlets, needs a browser session.
- Germany (uvp-verbund.de): open and searchable, but the developer is free text only; not started.
- Netherlands (commissiemer.nl): 403 from the box and from Fly.
- For state agencies the design tender is not led by the EIA: a design call was already out before the notification in 43 cases, against 13 in the year after (677 notifications).
- The bench tender side is TED only, so municipal works below the EU threshold are missing.
- Medical: not a signal (7 hospital-site notifications).
- Cards for the two full lists (789 and 706 signals) did not finish in the round.

#### Files
- Bench files: `/home/ubuntu/work/prompthack-viran/hackathon/lab/signals/w4/w4pi-cz-eia-*.json` (8)
- Cards: `/home/ubuntu/work/prompthack-viran/hackathon/lab/cards/w4/w4pi-cz-eia-*.md` (6)
- Lane directory `/bulk2/runs/prompthack-viran/work/w4-permits-infra/central/`: `NOTES.md`, `pairs.csv`, `scripts/`, `data/cz/tables.md`, `data/cz/event_rows.json`, `data/cz_nat/nat_stats.json`
- Bundles: `/bulk3/runs/prompthack-viran/evidence/w4pi-cz-eia-{notification,screening,opinion,documentation}/`

### Germany: joint EIA portal of the states (round 2)

**Verdict.** Germany's joint state EIA portal gives two usable early signals for public works, but neither is proven. Both the public display and the approval decision of a public developer's scheme come before the works tender, not with it. Hit rates stay low (7 to 8% on TED, 14 to 16% once national notices are added), so every card is PARTIAL. The negative screening is DEAD on TED alone and PARTIAL with national notices. The largest finding is on the tender side: most German works tenders of these developers are below the EU threshold and not on TED, and an open national list exists that roughly doubles the hits.

**Where it is public.** UVP-Portal der Länder, https://www.uvp-verbund.de. The search needs `toggle_procedure=` in the URL, otherwise only the 943 current procedures show instead of 4,321.
- Approval procedures: `https://www.uvp-verbund.de/freitextsuche?action=doSearch&q=&toggle_procedure=&procedure=obj_class_zv&page=N`
- Negative screenings: the same with `obj_class_nv` (21,329 records).
- Procedure page: `https://www.uvp-verbund.de/trefferanzeige?docuuid=<id>`, with the dated steps "Zeitraum der Auslegung" and "Datum der Entscheidung".
- The portal has no developer field and no registration number. The developer is read from title and description and matched by name to tender buyers.
- National tender list: `https://oeffentlichevergabe.de/api/notice-exports?pubDay=YYYY-MM-DD&format=csv.zip` (also `eforms.zip`), one file per day, no key. Saved as `hackathon/lab/corpus_extra/w4pi-de-oev-works.jsonl`: 256,040 works calls under national law, 2022-12-01 to 2026-11-27, complete for that source.

**What was read.**
- 4,321 approval procedures, all 16 states, 2017 to 2026-11-27.
  - 720 have a public developer that buys through TED. State road bodies are 339 of them, 182 inferred from road class and state because the page names nobody. The rest: energy utilities 69, municipalities 65, state or federal bodies 47, flood and water bodies 42, transport operators 41, counties 32, others 85.
  - 12 federal rail procedures were skipped (measured in wave 3).
  - 3,589 of 4,321 are private or name no public developer and were dropped; 1,956 of those are in the energy category, mostly wind farms.
- 21,329 negative screenings: 2,673 with a public developer (municipalities 765, state road bodies 396, flood and water bodies 363, energy utilities 342, counties 119, transport operators 106), 11 federal rail skipped, 18,645 private or unnamed.
- A few events of public developers have no usable TED buyer name and are not in the files: 6 displays, 10 decisions, 23 screenings.

**Rule.** If a German public developer has step X of an EIA procedure on the portal, expect its call for works (CPV 45) naming the same scheme within 730 days. The join is the developer's buyer names plus a two-part name of the scheme: road number and place, two place names for motorways, or facility and place. Events without a usable name carry the never-matching pattern.

Signal dates:
- **Display:** first day of the display period. The page is online by then: of 916 pages with only a display step, 618 were last changed on or before that day, median 0 days.
- **Decision:** the decision date, treated as an estimate and scored 78 days later. Where measurable, the page's last change is a median 29 days after the decision, 75th percentile 78.
- **Screening:** the day the list showed the record as last changed, an upper bound of first publication.

**Numbers from the cards (730-day window).**

| Signal file | Signals | Scoreable | Followed by works call | Random days | Lift (95% interval) | Window before | Median lead | Verdict |
|---|---|---|---|---|---|---|---|---|
| w4pi-de-uvp-display | 374 | 249 | 17 (6.8%) | 2.6% | 2.34 (0.93 to 5.88) | 1.8% | 353 d | PARTIAL |
| w4pi-de-uvp-decision | 305 | 185 | 15 (8.1%) | 3.5% | 1.65 (0.60 to 4.54) | 1.0% | 159 d | PARTIAL |
| w4pi-de-uvp-screening | 2,270 | 1,392 | 37 (2.7%) | 1.7% | 1.51 (0.87 to 2.64) | 1.4% | 221 d | DEAD |
| w4pi-de-uvp-display-national | 374 | 116 | 18 (15.5%) | not computed | none | none | 339.5 d | PARTIAL |
| w4pi-de-uvp-decision-national | 305 | 104 | 15 (14.4%) | not computed | none | none | 290 d | PARTIAL |
| w4pi-de-uvp-screening-national | 2,270 | 673 | 41 (6.1%) | not computed | none | none | 203 d | PARTIAL |
| w4pi-de-uvp-decision-road-bodies | 121 | 76 | 8 (10.5%) | 5.9% | 1.62 (0.49 to 5.36) | 0% | 218.5 d | PARTIAL |
| w4pi-de-uvp-screening-road-bodies | 316 | 216 | 19 (8.8%) | 6.3% | 1.43 (0.71 to 2.89) | 6.6% | 309 d | PARTIAL |

- The national files are scored only inside the period the national list exists (from 2022-12-13), which is why fewer signals are scoreable.
- The decision-road-bodies file fails after its cut date: 13% before, 4.3% after.
- Matched organisations without the signal publish such a tender in 0 to 0.3% of cases, so the name join itself is selective.

**The knob (how long we wait).**

| File | 365 days | 730 days | 1,095 days |
|---|---|---|---|
| display | 9 of 305 (2.9%), lift 1.10 | 17 of 249 (6.8%), lift 2.34 | 17 of 197 (8.6%) |
| decision | 14 of 244 (5.7%), lift 1.86 | 15 of 185 (8.1%), lift 1.65 | 17 of 141 (12.1%) |
| screening | 32 of 1,824 (1.8%), lift 1.62 | 37 of 1,392 (2.7%), lift 1.51 | 33 of 1,051 (3.1%) |
| display-national | 12 of 172 (7.0%), lift 0.78 | 18 of 116 (15.5%) | 13 of 64 (20.3%) |
| decision-national | 18 of 163 (11.0%), lift 1.23 | 15 of 104 (14.4%) | 12 of 60 (20.0%) |
| screening-national | 46 of 1,105 (4.2%), lift 1.41 | 41 of 673 (6.1%) | 28 of 332 (8.4%) |

**Own counts, TED plus national list.**
- Works call within 730 days: display 35 of 252, decision 31 of 202, screening 74 of 1,412.
- Mirrored 730 days before the signal: display 21 of 242, decision 15 of 206, screening 55 of 1,550. This comparison flatters the signal, because the national list has no tenders before December 2022.
- Fair test inside the national list's period (signals December 2023 to November 2025, 365 days each side): display 7 after and 7 before; decision 13 after and 7 before; screening 25 after and 15 before.
- A works call was already out before the signal: display 27 of 380, decision 27 of 315, screening 74 of 2,293. On TED alone: 14, 11 and 50.
- Design calls (CPV 71) are not frequent after the display: 14 of 252 within 730 days against 11 of 242 before, on TED. No design file was written.

**Hit rate by class, 730 days, TED plus national: signals / automatic hits / hand-confirmed.**

| Class | Display | Decision | Screening |
|---|---|---|---|
| State road bodies | 117 / 22 / 9 | 84 / 21 / 14 | 235 / 34 / 23 |
| Municipalities | 23 / 2 / 1 | 20 / 3 / 2 | 411 / 9 / 8 |
| Counties | 11 / 1 / 1 | 13 / 0 / 0 | 71 / 4 / 4 |
| Flood and water bodies | 14 / 0 / 0 | 18 / 0 / 0 | 175 / 10 / 4 |
| Energy utilities | 20 / 2 / 2 | 17 / 1 / 1 | 165 / 2 / 0 |
| Transport operators | 16 / 2 / 2 | 10 / 1 / 1 | 55 / 3 / 3 |

On TED alone, municipalities and counties had 0 hits of 411 and 71 screenings.

**By sector.** Transport carries the signal: display 12 confirmed of 149, decision 18 of 101, screening 32 of 326. Water: 4 of 40, 1 of 40, 7 of 573. Energy: 1 of 34, 0 of 37, 3 of 177. Waste: 0 confirmed in all three.

**Hand reading.** Every first works hit within 1,095 days was read, 225 in all.
- Display: 23 true, 3 doubtful, 24 false of 50. On TED tenders alone, 11 true of 16.
- Decision: 35 true, 5 doubtful, 18 false of 58. On TED alone, 14 true of 19.
- Screening: 71 true, 20 doubtful, 26 false of 117. On TED alone, 27 true of 44.
- The false hits are mostly a road body's maintenance job on the same road and place (resurfacing, guard rails, markings), or a utility's framework contract.
- Confirmed hit rates at 730 days: display 18 of 252 (7.1%), decision 20 of 202 (9.9%), screening 49 of 1,412 (3.5%). For decisions of state road bodies: 14 of 84 (16.7%).
- Median lead of confirmed hits: display 261 days, decision 413 days, screening 309 days.
- I also read the matches in the 730 days before the signal: about 15 of 22 before the display are real and about 11 of 17 before the decision. They are advance measures (species protection areas, tree felling, ordnance search), and pipe-laying for the 2026 gas and hydrogen pipelines.

**Test of the lane finding.** In Germany the display leads, as in Spain, Denmark, Finland and Czechia, but slowly. The decision follows the first display by a median 510 days (middle half 287 to 854), and the main works come after the decision. Within one year the display has no lift (1.10 on TED, 0.78 with national notices, 7 against 7 in the fair test). The final step is not coincident as in Denmark and France: it leads, as in Finland, with a median of 159 to 290 days and 13 against 7 in the fair test. Exceptions: ports and pipelines tender before the decision, and road bodies tender advance measures between display and decision.

**Worked cases** (both ends opened on 2026-11-28).
1. Display, then works.
   - Saw: "Neubau der Nordmole in Bremerhaven", Freie Hansestadt Bremen, display from 2024-03-13. https://www.uvp-verbund.de/trefferanzeige?docuuid=0eda162e-bce9-4f9b-b8f9-af19613cdef4
   - Predicted: a works call naming the Nordmole before 2026-03-13.
   - Happened: TED 294735-2024 on 2024-05-21, 69 days later. https://ted.europa.eu/en/notice/-/detail/294735-2024
   - The decision came on 2025-07-04, after the tender. Bundle W4PI-DE-0052.
2. Decision, then works.
   - Saw: "Königsbrücker Straße (Süd) zwischen Albertplatz und Stauffenbergallee", Landeshauptstadt Dresden, decision 2024-05-16, page last changed 2024-05-30. https://www.uvp-verbund.de/trefferanzeige?docuuid=D874AE8E-2171-46D3-AEEA-8F31113ABD37
   - Predicted: a works call naming Königsbrücker Straße before 2026-05-16.
   - Happened: TED 24599-2026 on 2026-01-14, 608 days later. https://ted.europa.eu/en/notice/-/detail/24599-2026
   - Four more lots followed as national notices in July and August 2026. Bundle W4PI-DE-0020.
3. The full chain for a state road, with a miss at 730 days.
   - Saw: "B 110 Ortsumgehung Dargun", Straßenbauamt Schwerin, display from 2021-07-21, decision 2023-09-28. https://www.uvp-verbund.de/trefferanzeige?docuuid=5EFCDAC8-D1FB-4C64-B064-D36F4DC9E797
   - Happened first: a national notice for the species protection measures on 2023-02-17, 576 days after the display and before the decision.
   - Happened later: the main road works on TED 58697-2026 on 2026-01-27, 852 days after the decision. https://ted.europa.eu/en/notice/-/detail/58697-2026
   - This is outside the 730-day window; only the wide setting catches it.
4. Screening, then works.
   - Saw: "Ersatzneubau der Schloßbrücke Ritterhude im Verlauf der Landesstraße L 151", record last changed 2023-03-02. https://www.uvp-verbund.de/trefferanzeige?docuuid=ef668317-2659-44c0-9d53-93b2ae583077
   - Happened: TED 738102-2023 on 2023-12-05, 278 days later. https://ted.europa.eu/en/notice/-/detail/738102-2023
   - Bundle W4PI-DE-0093.

**What a supplier does.** Watch the portal for the approval decision of road, bridge, tram and flood schemes of state road bodies and cities. A decision means the main works are typically 5 to 14 months away. The display says the scheme is real about two years ahead. For small municipal and county works (cycle paths, small bridges, stream restoration), the negative screening is the only dated step, and the tender appears only in the national list, so watch that list, not TED. Read the buyer's national notices for advance measures: they come first and name the scheme.

**What to tune.**
- The window: 365 days suits the decision; the display needs 730 to 1,095.
- The road rule: require a scheme word next to road number and place, or exclude maintenance words. That would lift precision from about 60%.
- The developer class: road bodies carry the signal; water bodies and energy utilities add almost nothing.

**Who else sees it.** The portal is open and easy to read, the same for everybody. The edge is small: joining it to the national notice list and to the right buyer names, which no portal does.

**What failed.**
- Hit rates are below the 10% lower bound on TED in every file.
- The national files have no random-day baseline on the card.
- The developer is unnamed in 83% of procedures and 87% of screenings; the attached announcement PDFs were not read.
- The screenings' detail pages were not crawled.
- Decision dates are estimates. Two true pairs with under 79 days of lead were left out of the bundles for that reason.
- One bundle (W4PI-DE-0087) was deleted because the scheme is a street named after a person.
- Buyer names on TED and in the national list sometimes contain contact persons or e-mail addresses. They were scrubbed from the signal files and the national list.

**Files.**
- Signal files: `/home/ubuntu/work/prompthack-viran/hackathon/lab/signals/w4/w4pi-de-uvp-{display,decision,screening}.json`, the same three with `-national`, and `w4pi-de-uvp-decision-road-bodies.json`, `w4pi-de-uvp-screening-road-bodies.json`
- Cards: `/home/ubuntu/work/prompthack-viran/hackathon/lab/cards/w4/w4pi-de-uvp-*.json` and `.md`
- National tender list: `/home/ubuntu/work/prompthack-viran/hackathon/lab/corpus_extra/w4pi-de-oev-works.jsonl`
- Bundles: `/bulk3/runs/prompthack-viran/evidence/w4pi-de-uvp-{decision,display,screening}-national/`
- Pairs: `/bulk2/runs/prompthack-viran/work/w4-permits-infra/central/pairs2.csv`
- Handover: `/bulk2/runs/prompthack-viran/work/w4-permits-infra/central/NOTES.md` (round-2 section)
- Scripts and data: `/bulk2/runs/prompthack-viran/work/w4-permits-infra/central/scripts2/` and `/bulk2/runs/prompthack-viran/work/w4-permits-infra/central/data/de/`, `data/de_oev/`
- Ideas: 6 lines appended to `/bulk2/runs/prompthack-viran/work/w4-permits-infra/IDEAS.md`

### Slovakia: national EIA register (Enviroportál) (round 3)

**Verdict.** PARTIAL, with one usable signal. When a Slovak public body gets the screening decision of an EIA procedure published in the national register, its works call for the same named scheme follows on TED within two years in 14% of cases (51 of 377). The same bodies score 3.5% on random days, so the lift is 3.73 (interval 1.99 to 6.99), and the median lead is 293 days. For the road administration, the railways and the motorway company alone it is 29% (35 of 122), lift 2.93. Both cards pass every check except "holds after the cut date". The first notice also leads (11%, lift 2.17, median 375 days) but misses the hit-rate floor. The full-EIA steps (scope, report, final opinion) have too few cases, and the final opinion does not lead.

**Lane finding tested.** Slovakia follows the lane finding, not Finland and Germany.
- The first notice leads: for the 82 projects with a works call read as the same scheme, the call came a median 456 days after the first notice.
- The screening decision leads too: it comes a median 73 days after the first notice and a median 354 days before the call. It is the last EIA step for four in five projects (658 of 805).
- The final opinion does not lead: 17 closed windows, 2 pattern hits, neither the same scheme.
- In the two motorway cases with a confirmed works call, the call was published 31 and 196 days before the final opinion.

**Where public.**
- Register: Enviroportál, central information system EIA/SEA, https://www.enviroportal.sk/eia-sea/informacny-system.
- It is a web app over an open data interface:
  - list: `https://www.enviroportal.sk/api/eia_projects?page=N&itemsPerPage=1000` (18,680 records);
  - search by the proponent's organisation number: `?ico=<number>`;
  - detail: `/api/eia_projects/<record>`, with the proponent and its number (IČO), every step, and a date beside each document.
- Human page: `https://www.enviroportal.sk/eia/detail/<record>`.
- National tenders: Vestník verejného obstarávania, one page per issue, `https://www.uvo.gov.sk/vestnik-a-registre/vestnik?order=N&year=YYYY`.

**What was read.**
- The complete register list: 18,680 records, 11,927 of them EIA projects, 5,064 changed since 2019.
- The register was searched for each of the 1,435 Slovak buyer numbers on TED 2021 to 2026 (421 with a works call, 1,014 others).
- 812 project details were read; 805 projects have such a buyer as proponent.

| Buyer class | Projects |
|---|---|
| state road or rail body | 201 |
| municipality | 172 |
| other buyer on TED | 133 |
| energy or heat utility | 103 |
| water company or river basin body | 80 |
| ministry or state body | 35 |
| self-governing region | 28 |
| hospital or university | 26 |
| regional road administration | 19 |
| transport operator | 8 |

- Tender side: 4,408 works calls on TED from Slovak buyers, plus 4,220 below-threshold works calls from 752 bulletin issues 2024 to 27 Nov 2026.
- Events dated 2021-01-04 to 2026-11-27: 539 first notices (349 of the 805 projects start with an intent, 441 with a notice of change, 10 with the 2025-law information notice), 489 screening decisions, 44 scopes, 27 reports, 37 final opinions.

**Rule.** If a Slovak public buyer has the step published in the register, expect its call for tenders for works (CPV 45) naming the same scheme within 730 days.
- The join is the organisation number, which is the same on TED, plus two or three name parts of the project title in the tender (road number, place, bridge or object number).
- Events whose title gives no usable name carry a never-matching pattern and count as misses (151 of 539 first notices, 132 of 489 decisions).
- The signal date is the date beside the first document of the step.

**Cards (one bench call, 22:14 to 22:18 UTC).**

| Signal file | Scoreable | Followed | Random days | Lift | Median lead | Verdict and failing checks |
|---|---|---|---|---|---|---|
| w4pi-sk-eia-screening | 377 | 14% (51) | 3.5% | 3.73 | 293 d | PARTIAL: cut date (17% before 2023-10-17, 6.2% after) |
| w4pi-sk-eia-screening-road-rail | 122 | 29% (35) | 9.8% | 2.93 | 284 d | PARTIAL: cut date (38% before, 8.1% after) |
| w4pi-sk-eia-intent | 418 | 11% (45) | 5.0% | 2.17 | 375 d | PARTIAL: hit-rate floor (interval 8.1% to 14%), cut date |
| w4pi-sk-eia-scoping | 29 | 3.5% (1) | 17% | 0.11 | 320 d | PARTIAL: too few, no lift |
| w4pi-sk-eia-report | 16 | 19% (3) | 13% | 1.40 | 237 d | PARTIAL: too few |
| w4pi-sk-eia-final | 17 | 12% (2) | 13% | 1.05 | 228 d | PARTIAL: too few, no lift |
| w4pi-sk-eia-screening-national | 94 | 18% (17) | n/a | n/a | 492 d | PARTIAL: no random-day baseline |
| w4pi-sk-eia-intent-national | 93 | 19% (18) | n/a | n/a | 460 d | PARTIAL: no random-day baseline |

- No leakage on any card: no linked tender on or before the signal, none in the same procedure.
- The two national files are scored only for events from 2024-01-02, because the bulletin list starts there.

**Knob (how long we wait).**

| Window | Screening | Screening lift | Road and rail | Intent |
|---|---|---|---|---|
| 365 days | 9.0% (40 of 444) | 2.81 | 19% (25 of 131) | 5.2% (25 of 481) |
| 730 days | 14% (51 of 377) | 3.73 | 29% (35 of 122) | 11% (45 of 418) |
| 1095 days | 17% (48 of 275) | n/a | 38% (35 of 91) | 13% (43 of 319) |

**Own counts (hand reading, TED plus bulletin 2024 to 2026, 730 days).** I read 104 project and tender pairs by comparing titles: 85 the same scheme, 11 doubtful, 8 another scheme.

| Step | Closed windows | Same scheme | On TED / bulletin | Not already out before | Median lead |
|---|---|---|---|---|---|
| Screening decision | 377 | 58 (15.4%) | 46 / 12 | 55 | 330 d (middle half 205 to 516) |
| First notice | 418 | 53 (12.7%) | 40 / 13 | 51 | 412 d (middle half 250 to 590) |
| Scope | 29 | 0 | | | |
| Report | 16 | 2 | 2 / 0 | 2 | 139 and 270 d |
| Final opinion | 17 | 0 | | | |

- One screening lead was under 30 days.
- Both report hits are motorway sections.
- Window before the signal, same length, TED: 15 of 291 before the decision against 51 of 377 after.
- Design calls (CPV 71) are as frequent before the decision (24 of 291) as after it (22 of 377), so there is no design signal.

Screening decisions followed, by buyer class and by sector:

| Buyer class | Closed windows | Same scheme |
|---|---|---|
| state road or rail body | 122 | 43 (35%) |
| self-governing regions | 15 | 4 |
| energy and heat utilities | 40 | 4 |
| other buyers on TED | 68 | 6 |
| water companies | 23 | 1 |
| municipalities | 72 | 0 |
| hospitals and universities | 14 | 0 |
| regional road administrations | 12 | 0 |
| ministries and state bodies | 11 | 0 |

| Sector | Closed windows | Same scheme |
|---|---|---|
| transport | 178 | 48 (27%) |
| energy | 33 | 4 |
| water | 45 | 3 |
| buildings | 55 | 3 |
| waste | 53 | 0 |
| medical | 13 | 0 |

- By buyer: Slovenská správa ciest 31 of 86, Železnice Slovenskej republiky 10 of 20, Národná diaľničná spoločnosť 2 of 16, Banskobystrický samosprávny kraj 3 of 7. Only 13 of 142 buyers have any hit.
- By first step (TED, 730 days): notice of change 14.4% (35 of 243), intent proper 5.7% (10 of 175).

Screening decisions followed, by year of decision:

| Year | Closed windows | Same scheme | Of which bulletin |
|---|---|---|---|
| 2021 | 104 | 21 | 0 |
| 2022 | 94 | 14 | 0 |
| 2023 | 85 | 8 | 3 |
| 2024 | 94 | 15 | 9 |

**Worked cases (both ends opened 28 Nov 2026).**

1. Železnice Slovenskej republiky, "ŽST Trnovec nad Váhom – ŽST Tvrdošovce, rekonštrukcia koľaje č. 1 a koľaje č. 2".
   - Notice of change 2020-12-16, screening decision 2021-02-10: https://www.enviroportal.sk/eia/detail/zst-trnovec-nad-vahom-zst-tvrdosovce-rekonstrukcia-kolaje-c-1-kolaje-c
   - Works call with the identical title on TED 2021-10-29, 261 days later: https://ted.europa.eu/en/notice/-/detail/556634-2021
   - Bundle: w4pi-sk-eia-screening/W4PI-SK-0028.
2. Národná diaľničná spoločnosť, "Diaľnica D2 - križovatka Rohožník".
   - Notice of change 2023-05-11, screening decision 2024-12-12: https://www.enviroportal.sk/eia/detail/dialnica-d2-krizovatka-rohoznik-oznamenie-o-zmene-navrhovanej-cinnosti
   - Works call "D2 križovatka Rohožník" on TED 2025-03-03, 81 days after the decision and 662 after the notice: https://ted.europa.eu/en/notice/-/detail/139750-2025
   - Bundle: W4PI-SK-0010.
3. Slovenská správa ciest, "I/14 Harmanec – rekonštrukcia mosta ev. č. 14-001" (below threshold).
   - Screening decision 2024-09-19: https://www.enviroportal.sk/eia/detail/i-14-harmanec-rekonstrukcia-mosta-ev-c-14-001
   - Works call in Vestník 159/2026, notice 11388 - WYP, 2026-08-07, 687 days later, not on TED: https://www.uvo.gov.sk/vestnik-a-registre/vestnik/oznamenie/detail/1410345
   - Bundle: w4pi-sk-eia-screening-national/W4PI-SK-0111.
4. Lane-finding case: Národná diaľničná spoločnosť, "Diaľnica D3 Žilina (Brodno) - Kysucké Nové Mesto".
   - First notice 2021-02-26, scope 2021-08-24, EIA report 2024-03-01: https://www.enviroportal.sk/eia/detail/dialnica-d3-zilina-brodno-kysucke-nove-mesto-
   - Works call on TED 2024-11-26, 270 days after the report: https://ted.europa.eu/en/notice/-/detail/719899-2024
   - Final opinion 2024-12-27, 31 days after the call.
   - Bundle: w4pi-sk-eia-report/W4PI-SK-0156.
5. Second lane-finding case: the neighbouring section D3 Kysucké Nové Mesto – Oščadnica.
   - Report 2024-06-14; works call 2024-10-31: https://ted.europa.eu/en/notice/-/detail/664804-2024
   - Final opinion 2025-05-15, 196 days after the call.

**What a supplier does.**
- Watch the register by organisation number rather than by name: `?ico=00003328` for the road administration, `31364501` for the railways, `35919001` for the motorway company, plus the regions.
- A new record of type "Zmena navrhovanej činnosti" with a screening decision is the trigger.
- The notice of change carries the technical description and the object list; the works call follows under the same name, typically 6 to 18 months later.
- Look for the call on TED and in the Vestník: bridge and road jobs under the EU threshold appear only there.

**What to tune.**
- The window: 365 days gives 9%, 730 gives 14%, 1095 gives 17%.
- Restrict to road and rail bodies for 29%.
- Count national calls: this lifts 2024 decisions from 6% to 16%.
- Drop municipalities, hospitals and waste projects, which scored zero.
- Treat an intent proper as weak (5.7%) and a notice of change as the real signal (14.4%).

**Who else sees it.** Everyone: the register and the document dates are open, and the EIA documents are written by engineering consultancies who know the schemes long before. Contractors already follow the two big buyers. The edge is only the date and the exact scheme name several months ahead of the call.

**What failed.**
- **Cut date:** neither working card holds after 2023 on TED alone.
- **Full-EIA steps:** scope, report and final opinion have 16 to 29 closed windows each.
- **National files:** they have no random-day baseline, and the bulletin before 2024 was not crawled.
- **Coverage:** proponents that never bought on TED are missing.
- **Unusable titles:** about 28% of events have no usable name in the title and count as misses.
- **Design variant:** the CPV 71 file was not benched.
- **Already-out bundles:** ten hit bundles where the scheme's call was already out before the signal were removed.
- **Crawler fault:** a stopped crawler left 27 bulletin pages cut; they were fetched again.


## United Kingdom: national infrastructure planning register; Ireland: EIA portal; Netherlands: plan announcements in the official gazettes; Sweden: Trafikverket plan steps; grid links in Germany and the Netherlands; Poland: hospital building permits

**Verdict.** w4pi-uk-nsip-application PARTIAL, w4pi-uk-nsip-accepted PARTIAL, w4pi-uk-nsip-decision PARTIAL. Not a predictor: the same window just before the step holds as many calls as the window after it.

**Bench.** Application: 5 of 40 scoreable (12%), random days 5.8%, lift 1.96 (0.50 to 7.75), window before 13%, median lead 158 days. Accepted: 5 of 39 (13%), random days 6.4%, lift 1.84, window before 13%, lead 140 days. Decision: 1 of 37 (2.7%), random days 11%, lift 0.32. 40 of 53 projects never get a call naming the scheme (26 are national roads schemes bought through frameworks); the big one-off schemes tender before they apply. Ports and councils: 3 of 9 followed, against 2 of 28 for the roads company.

**Worked case 1, Tilbury2.** What we saw: application received 2017-10-31 (https://national-infrastructure-consenting.planninginspectorate.gov.uk/projects/TR030003). What we predicted: a works call from the port naming the scheme within 730 days. What happened: works call 2018-04-10, 161 days later (https://ted.europa.eu/en/notice/-/detail/153697-2018); consent came only on 2019-02-20.

**Worked case 2, Immingham Green Energy Terminal.** Application 2023-09-21 (https://national-infrastructure-consenting.planninginspectorate.gov.uk/projects/TR030008); works call 2023-10-31, 40 days later (https://www.find-tender.service.gov.uk/Notice/032076-2023).

**Source.** Planning Inspectorate register of national infrastructure applications, one open CSV (Open Government Licence): https://national-infrastructure-consenting.planninginspectorate.gov.uk/api/applications-download. It held 295 projects on 28 Nov 2026. Each scheme has a page at `.../projects/<reference>`, which answers 200.

**Signal dates.** "Accepted" and "decision" are public the same or next working day. "Date of application" is the day of receipt, so that step is scored 3 days late. The register has no date for the pre-application stage.

**Rule.** If a public applicant's project reaches the step (application received, accepted for examination, or decision issued), expect a call for tenders from that applicant naming the scheme within 730 days.

**Join.** The tender buyer is in the applicant's organisation group, and the notice's own title or description names the scheme.

**Scope.**
- Signals: 103 of the 295 rows have an applicant that must tender publicly; 53 of those have a step dated 2017 or later. Earlier steps cannot be scored because TED full text starts 2016-11-29.
- Tender side: TED Dec 2016 to Dec 2020 and Find a Tender Jan 2021 to 26 Nov 2026 (bulk copy, 219,559 procedures scanned).
- After the hand check: 347 notices and 321 scheme matches, of which 51 are calls in scoreable projects.

**Own numbers, any call naming the scheme:**

| Step | 365 days | 730 days | 1095 days | Median lead | Call in the 730 days before |
|---|---|---|---|---|---|
| Application | 5 of 44 | 5 of 42 | 5 of 38 | 161 days | 6 of 39 |
| Accepted | 5 of 44 | 5 of 41 | 5 of 38 | 140 days | 5 of 39 |
| Decision | 2 of 46 | 1 of 38 | 1 of 31 | 131 days | 5 of 42 |

**Works calls only.**
- Application: 4 of 44, 5 of 42, 5 of 38 at the three windows; median lead 253 days; a works call was already out for 7 of 48.
- Decision: 0 of 38 inside 730 days.

**By sector at 730 days.**
- Application: transport 5 of 37, energy 0 of 4 (8 signals), water 0 of 1 (3 signals).
- Decision: transport 0 of 31, energy 1 of 7.
- Medical, lab and IT do not occur in this register. Country is Great Britain only.

**By applicant, application step.**

| Applicant kind | Hits | Misses | Still open |
|---|---|---|---|
| National roads company | 2 | 26 | 0 |
| Ports and airports | 2 | 3 | 0 |
| Councils and local bodies | 1 | 3 | 0 |
| Grid and gas | 0 | 3 | 4 |
| Water | 0 | 1 | 2 |
| Other | 0 | 1 | 0 |

**Undated awards.** Three misses per step have an award after the step whose call could not be dated (M42 Junction 6, A57 Link Roads, MetroWest). All three awards were published more than 730 days after the step.

**Worked case 3, A303 Stonehenge.** Application 2018-10-19 (https://national-infrastructure-consenting.planninginspectorate.gov.uk/projects/TR010025). The main works call, estimated at GBP 1.25 billion, came on 2019-07-15, 269 days later (https://ted.europa.eu/en/notice/-/detail/328673-2019). One advisers call was already out in 2017.

**Counter-case, Lower Thames Crossing.** Application 2022-10-31. The tunnels call was out on 2020-11-16 (https://ted.europa.eu/en/notice/-/detail/549440-2020) and the roads calls on 2021-04-01 (https://www.find-tender.service.gov.uk/Notice/006746-2021). The only call inside 730 days after the application is a hydrogen supply call on 2023-07-11.

**Supplier use.** Not a lead source on its own.
- Ports and councils with one scheme: expect the works call within about 12 months of the application, often before consent.
- National roads: watch the framework, not the scheme.
- Megaprojects: the call precedes the application.

**What to tune.**
- Keep only one-off promoters.
- Add the pre-application stage from archived copies of the register.
- Treat operation and maintenance calls after opening as a separate, slower signal.

**Who else sees it.** Everyone: one open CSV plus national and trade press.

**What failed.**
- Find a Tender API limits. For unfetched 2021–2024 procedures the compiled date is used when the status is "active"; awards are counted as "call date unknown".
- The 21 unread TED XML are 14 for North London Heat and Power and 7 old "Sea Link" candidates. They cannot change a first-call outcome.
- Ireland: the EIA portal has 471 records, all 2025–2026, 76 by public bodies. Saved in `data/ie/eia_portal.json`.

**Files.**
- Lane directory `/bulk2/runs/prompthack-viran/work/w4-permits-infra/ukie/`: `NOTES.md`, `pairs.csv`, `own_stats.json`, `project_table.csv`, `review.txt`, `exclusions.txt`, and `scripts/` (`build.py`, `schemes.py`, `bundles.py`).
- Bench files: `/home/ubuntu/work/prompthack-viran/hackathon/lab/signals/w4/w4pi-uk-nsip-{application,accepted,decision}.json`
- Cards: `/home/ubuntu/work/prompthack-viran/hackathon/lab/cards/w4/w4pi-uk-nsip-*.md`
- Tender notices sent with the bench files: `/home/ubuntu/work/prompthack-viran/hackathon/lab/corpus_extra/w4pi-uk-nsip-scheme-notices.jsonl`
- Evidence: `/bulk3/runs/prompthack-viran/evidence/w4pi-uk-nsip-{application,accepted,decision}/`

### Netherlands: plan announcements in the official gazettes; Sweden: Trafikverket plan steps (round 2)

**Verdict.** In the Netherlands the public-display step leads the same body's works tender and the final step does not, which confirms the lane finding. The display signals are still only PARTIAL: hit rates are 4% to 12% and the lower end of every lift interval is below 1.2. In Sweden the list of signals is incomplete and small (22 display, 25 final), so both cards are PARTIAL and no verdict is possible.

| Signal | Card | Hits within 730 days | Same bodies on random days | Lift (interval) | Median lead |
|---|---|---|---|---|---|
| NL water board, display | PARTIAL | 15 of 342 (4.4%) | 1.8% | 2.82 (1.08 to 7.35) | 167 days |
| NL water board, final | DEAD | 8 of 797 (1.0%) | 0.9% | 1.28 (0.47 to 3.52) | 216.5 days |
| NL province, display | PARTIAL | 8 of 69 (11.6%) | 3.5% | 3.40 (0.87 to 13.28) | 175 days |
| NL province, final | PARTIAL | 2 of 82 (2.4%) | 8.2% | 0.42 (0.10 to 1.79) | 105 days |
| NL dike plans, display | PARTIAL | 9 of 78 (11.5%) | 3.0% | 3.40 (0.86 to 13.37) | 119 days |
| NL dike plans, final | PARTIAL | 4 of 148 (2.7%) | 2.4% | 1.29 (0.33 to 5.09) | 101.5 days |
| NL national, display | PARTIAL, too few | 2 of 7 | not meaningful | 1.67 | 106 and 572 days |
| NL national, final | PARTIAL, too few | 2 of 7 | not meaningful | 1.92 | 250 and 264 days |
| SE Trafikverket, display | PARTIAL | 3 of 17 (18%) | 18% | 0.94 (0.20 to 4.43) | 347 days |
| SE Trafikverket, final | PARTIAL | 3 of 13 (23%) | 29% | 0.96 (0.28 to 3.27) | 79 days |

#### Netherlands (Task A)

**Where it is public.** Every announcement is in the official gazettes on officielebekendmakingen.nl, readable by script through the open SRU interface at `https://repository.overheid.nl/sru`. The signal date is the gazette publication date, so all dates are true public dates. The list is complete for 2021 to 2025 for the kinds of announcement used.

**Rule.** A signal is a gazette announcement that a draft plan is on display (display step) or that the plan is adopted or approved (final step). A hit is a works call for tenders (competition, CPV starting 45) from the same organisation group whose text carries the plan's name, published 0 to 730 days after the signal.
- Organisation group: the water board itself; ProRail for rail route decisions; Rijkswaterstaat; the province, and for dike plans published by a province also that province's water boards.
- Name match: two name words within 80 characters, or one name word next to the kind-of-work word.
- Hand check: I read all 207 automatic pairs (98 tenders). 32 tenders were false and were removed by tightening 20 names, leaving 160 pairs on 67 tenders.

**Display against final, with the mirrored baseline (365 days after against 365 days before the signal).**

| Signal | Signals | Works call within 365 days after | Works call within 365 days before | Works call already out before the signal |
|---|---|---|---|---|
| Water board, display | 353 | 16 of 353 (4.5%) | 4 of 222 (1.8%) | 9 |
| Water board, final | 813 | 8 of 813 (1.0%) | 11 of 533 (2.1%) | 20 |
| Province, display | 79 | 8 of 78 (10.3%) | 2 of 60 (3.3%) | 6 |
| Province, final | 101 | 4 of 101 | 6 of 78 | 10 |
| Dike plans, display | 89 | 11 of 89 (12.4%) | 3 of 54 (5.6%) | 7 only before |
| Dike plans, final | 159 | 6 of 159 | 5 of 107 | 10 only before |
| National, display | 16 | 2 of 16 | 0 of 13 | not counted |
| National, final | 16 | 2 of 16 | 2 of 14 | not counted |

- All display signals together: 26 of 447 after against 6 of 295 before.
- All final signals together: 14 of 930 after against 19 of 625 before.
- So the display step is followed by a works call two to three times more often than it is preceded by one; the final step is at or below that baseline.

**Knob (window after the signal), water-board display:** 365 days gives 16 of 353, 730 days gives 15 of 342, 1095 days gives 11 of 307. A longer window adds nothing: the leads are 25, 32, 53, 99, 106, 119, 160, 167, 184, 193, 251, 266, 337, 469 and 728 days.

**By sector (signals / hits within 730 days).**
- Water-board display: dike 80 / 10, water and nature 100 / 5, other 90 / 3, water works 71 / 0, road 12 / 0.
- Province display: dike 32 / 7, water and nature 18 / 2, road 13 / 2, other 8 / 0, energy 6 / 0, rail 1 / 0, water works 1 / 0.
- National display: 6 rail, 9 water and nature, 1 dike.
- Dike reinforcement is where the signal works; plain water works and water-board roads never reached TED.

**Other card checks.**
- Water-board display: lift against matched bodies is 31 (1.86 to 516); the rate just before the signal is 3.4%; in scope there are 523 tenders, of which 22 (4.2%) were caught.
- Water-board signals fall off sharply after 2023 (131, 93, 111, 9, 9 for 2021 to 2025) because the new planning law changed the instrument.
- Province display after the cut date: 1 of 21, against 7 of 48 before. Dike display: 2 of 24 against 7 of 54.

**Why the hit rate is low.**
- Most water-board plans are small works that never appear on TED; the corpus has only 175 TenderNed notices from these bodies.
- Big dike works are often tendered before the display step, as two-phase contracts where the contractor helps write the plan.

**Worked cases (both ends fetched on 2026-11-28, bundles valid).**
1. Nieuw Bergen dike, Waterschap Limburg. Display 2021-03-11: https://zoek.officielebekendmakingen.nl/wsb-2021-2846.html. Works call 2022-02-11: https://ted.europa.eu/en/notice/-/detail/73363-2022. Lead 337 days. The final step (wsb-2022-2247, 2022-03-03) came 20 days after the tender.
2. Rijnkade Arnhem, published by the province, tendered by Waterschap Rijn en IJssel. Display 2021-04-07: https://zoek.officielebekendmakingen.nl/prb-2021-2550.html. Works call 2022-05-16: https://ted.europa.eu/en/notice/-/detail/258330-2022. Lead 404 days.
3. Nijmegen rail programme, draft route decision, tendered by ProRail. Display 2021-06-30: https://zoek.officielebekendmakingen.nl/stcrt-2021-32896.html. Works call 2023-01-23: https://ted.europa.eu/en/notice/-/detail/44315-2023. Lead 572 days.

Two more display hits:
- Belfeld: display 2022-06-23 (https://zoek.officielebekendmakingen.nl/wsb-2022-7150.html), works call 2023-03-01 (https://ted.europa.eu/en/notice/-/detail/125029-2023), lead 251 days; the final step came 7 days after the tender.
- Stad Tiel: display 2021-07-26 (https://zoek.officielebekendmakingen.nl/prb-2021-6257.html), works call 2021-09-20 (https://ted.europa.eu/en/notice/-/detail/472529-2021), lead 56 days.

Miss example:
- Buggenum: the works call (TED 616100-2022) was published 2022-11-08, and the display announcement (wsb-2024-22525) came 2024-10-24, 716 days after the tender.
- The same "already out" pattern holds for Arcen, Neder-Betuwe, Thorn-Wessem, IJsselmeerdijk and Cuijk-Ravenstein.

**Supplier use.** A dike or civil contractor watching draft dike plans gets about 4 to 13 months of notice on roughly one plan in nine. The display announcement names the stretch and links the plan documents. The final-step announcement is useless as a lead: it lands within days of the tender or after it.

**What to tune.**
- Restrict to dike reinforcement plans.
- Add TenderNed below-threshold notices as the tender side, so small water-board works can count.
- Test the earlier steps: the national flood-protection programme book, and the notice of intent under the new law. There are 50 such notices in 2021 to 2025, 35 of them in 2024 to 2025; they were not scored because their windows are still open.

**Who else sees it.** Everyone: the gazette is free and has e-mail alerts by postcode. The edge is only in joining it to the tender history.

**What failed.**
- National signals are too few to score (7 scoreable each).
- Province final is below its own baseline.
- Water-board final is DEAD.

#### Sweden (Task B)

**Where it is public, and what failed.** I found no complete, dated, script-readable list of Trafikverket plan steps.
- The official announcement journal (Post- och Inrikes Tidningar) answers a script with a bot challenge.
- trafikverket.se keeps only recent news: its sitemap has 3,359 addresses, with 10 display news items all from 2025 to 2026 and 25 confirmation items from 2024 to 2026.
- The open-data interface carries traffic data only.

I used the Internet Archive index of trafikverket.se project news whose address contains a step word (gransk, staller, faststal, laga-kraft). It gave 221 distinct pages, of which 217 were fetched. The list is not complete, and the card says so. One index query (faststal under the newer address prefix) failed four times with a 502.

**Dates.** Of the 47 scored signals, 35 carry the publication date printed on the page and 12 carry only a "last updated" stamp. The stamped ones are marked estimated, with no lateness bound.

**Rule.** A signal is a Trafikverket news item saying a road or rail plan is on display (granskning), or is confirmed or has gained legal force (fastställd, laga kraft). A hit is a Trafikverket works call whose text names the same stretch, 0 to 730 days later.
- Stretch match: two place names within 80 characters, or the road number next to the place name, or the programme name next to a place name, or one place name next to a kind-of-works word.
- Six names were set by hand and one duplicated news item was dropped.
- Every signal and every matched call was read by hand.

**Numbers.** Of the 217 pages, 102 are dated 2021-01-04 or later; after dropping repeats and other news, 22 display and 25 final signals were scored.

| | Display | Final |
|---|---|---|
| Signals (rail / road) | 22 (17 / 5) | 25 (15 / 10) |
| Works call within 365 days | 2 of 20 | 3 of 23 |
| Works call within 730 days | 3 of 17 | 3 of 13 |
| Works call within 1095 days | 2 of 14 | 3 of 8 |
| Works call within 365 days before | 0 of 16 | 1 of 20 |
| Works call already out before the signal | 1 | 3 |
| Leads of the hits | 343, 347, 440 days (all rail) | 77, 79, 112 days (all road) |

- The card baseline is not useful here: Trafikverket is one buyer with about 930 works calls in the corpus, so "any works call on a random day" is near certain and only the stretch name carries information.
- Cards fail on: incomplete list, fewer than 30 signals, hit rate, both lift checks, estimated dates (7 of 22 and 5 of 25), and the cut-date check.
- In scope there are 931 and 918 tenders, of which 3 and 4 were caught.

**Long view (signals from 2018, any distance; the tender corpus starts in 2021, so short leads of 2018 to 2020 signals are invisible).**
- Display: 44 named signals, 15 with a later works call, leads 343 to 2088 days, median 1016.
- Final: 43 named signals, 11 with a later works call, leads 77 to 1714 days, median 735.

**Pattern read by hand (too few cases to call it measured).**
- Roads: the confirmed or legal-force step is 2.5 to 6.5 months ahead of the works call, and the display step 1.5 to 2.5 years ahead. This is the opposite timing to the lane finding.
- Rail programmes with early-contractor contracts: the works call comes about a year after display and before legal force.

**Worked cases (signal is the archive capture; bundles valid).**
1. Road 562 Nolby to Sundsvall. Legal force 2021-05-21: https://web.archive.org/web/20210802091113/https://www.trafikverket.se/nara-dig/Vasternorrland/vi-bygger-och-forbattrar/vag-562-njurunda-sundsvall-ombyggnad/Nyheter/2021/vagplanen-for-strackan-nolby---sundsvalls-resecentrum-har-vunnit-laga-kraft. Works call 2021-09-10: https://ted.europa.eu/en/notice/-/detail/455513-2021. Lead 112 days; display was 2019-11-18, 662 days before the call.
2. E22 Söderköping bypass. Confirmed 2021-09-14: https://web.archive.org/web/20211022184528/https://www.trafikverket.se/nara-dig/ostergotland/vi-bygger-och-forbattrar/E22-forbi-Soderkoping/nyheter-forbifart-soderkoping/2021/vagplanen-ar-nu-faststalld-for-e22-forbifart-soderkoping. Works call 2021-11-30: https://ted.europa.eu/en/notice/-/detail/610175-2021. Lead 77 days; display was 2019-06-26, 888 days before the call.
3. Pilekrogen stabling tracks (rail). Display 2024-04-04: https://web.archive.org/web/20240519015710/https://www.trafikverket.se/vara-projekt/projekt-i-vastra-gotalands-lan/uppstallningsspar-pilekrogen/nyheter-for-projekt-xxx/jarnvagsplanen-for-pilekrogen-uppstallningsspar-ute-pa-granskning. Works call 2025-03-17: https://ted.europa.eu/en/notice/-/detail/169726-2025. Lead 347 days; legal force came 2025-05-28, 72 days after the call.

Other hits in `pairs2.csv`:
- Duvbo to Spånga: display 2021-11-29 (estimated date), TED 615553-2022, lead 343 days.
- Nyköping branch line: display 2023-04-04, TED 354742-2024, lead 440 days; legal force only on 2025-05-16.
- Östra infarten Nyköping: legal force 2023-12-05, TED 111901-2024, lead 79 days.
- Lundbyleden plan change: legal force 2025-04-10, TED 714814-2026, lead 553 days.

Long chains and a non-event:
- E18 Köping to Västjädra: display 2019-09-16, confirmed 2020-08-27, works call TED 122257-2021 on 2021-03-12 (543 and 197 days).
- Tvärförbindelse Södertörn: display 2021-01-24, first works call 2026-08-07 (2021 days).
- Kongberget to Gnarp: display 2021-06-21, legal force 2025-03-19, no works call by 2026-11-27.

**Supplier use.** Not usable as built. If the road pattern holds on a complete list, a road contractor would watch for "plan confirmed" or "legal force" on a named stretch and expect the works call in about 3 to 6 months.

**What to tune.**
- Get the complete announcement list from the official journal with a real browser.
- Score roads and rail separately.
- Set a lateness bound for the stamped dates.
- Fetch the 4 missing archive pages and repeat the failed index query.

**Who else sees it.** Every Swedish contractor follows Trafikverket's project pages and its published procurement plan, so the edge is small even if the timing holds.

#### Not done
- Sweden on a complete list.
- TenderNed below-threshold notices as the tender side.
- Dutch municipal gazette draft zoning plans.
- The notice-of-intent step.

### Grid links: Germany (Bundesnetzagentur grid-expansion register) and the Netherlands (TenneT projects in the Staatscourant) (round 3)

**Verdict.** Grid permission steps are a weak tender signal, with one exception. At 50Hertz, the start of the public display of a section's plan documents is followed by an open works call naming that section 36 to 210 days later. The approval decision is too late: where a section-named works call exists, it came before the decision in 8 of 9 sections. The other three German operators and TenneT in the Netherlands award grid works inside qualification systems, so no public step predicts a call.

| Signal | Card | Scoreable | Hits (730 d) | 95% interval | Random-day baseline | Mirrored window before | Median lead |
|---|---|---|---|---|---|---|---|
| w4pi-de-nabeg-display | PARTIAL | 50 | 6 (12%) | 5.6% to 24% | 0% | 0 of 37 | 82.5 d |
| w4pi-de-nabeg-decision | PARTIAL | 24 | 1 (4.2%) | 0.7% to 20% | 14% | 3 of 21 | 707 d |
| w4pi-de-nabeg-application | PARTIAL | 33 | 2 (6.1%) | 1.7% to 20% | 1.9% | 0 of 11 | 592 d |
| w4pi-de-nabeg-display-supply | DEAD | 50 | 4 (8%) | 3.2% to 19% | 20% | 13 of 37 | 126.5 d |
| w4pi-de-nabeg-decision-supply | PARTIAL | 24 | 1 (4.2%) | 0.7% to 20% | 14% | 5 of 21 | 174 d |
| w4pi-nl-tennet-display | PARTIAL | 19 | 2 (11%) | 2.9% to 31% | 0% | 0 of 8 | 437 d |
| w4pi-nl-tennet-final | PARTIAL | 19 | 2 (11%) | 2.9% to 31% | 6.2% | 1 of 8 | 279.5 d |

PARTIAL here means "not proven", not "half works". No card passes the hit-rate test (lower end must reach 10%).

**Where public.**
- **Germany:** netzausbau.de, the Bundesnetzagentur grid-expansion register, open and without a key. Each project page lists dated items per section. Only 41 of 135 project pages carry dated items: the projects the Bundesnetzagentur approves itself. The other 94 (lines approved by state authorities, the older expansion-act lines, offshore links) show quarters only and are not covered.
- **Netherlands:** Staatscourant through the open SRU interface. 857 records from 2019 to 2026 name a voltage, a substation, TenneT or "net op zee"; 235 come from the energy ministry.
- **Signal date:** Germany uses the date the register prints (for a display item, the first day of the display period); the Netherlands uses the gazette publication date.

**Rule.** If the register shows a plan-approval step for a named section, expect a works call (CPV 45) from that section's operator naming the same stretch within 730 days. Join: operator plus the stretch named in the call, read by hand. The supply files use CPV 44/31 and the project name instead of the section. The Dutch rule is the same with the project name.

**Numbers, Germany.** 832 distinct register items; from 2021-01-04 there are 67 display, 47 decision and 37 application signals.

| Works call names the section | 365 d after | 365 d before | 730 d after | 730 d before |
|---|---|---|---|---|
| Display | 6 of 56 | 2 of 66 | 6 of 50 | 0 of 54 |
| Decision | 0 of 46 | 5 of 46 | 1 of 24 | 6 of 44 |
| Application | 0 of 37 | 0 of 22 | 2 of 33 | 0 of 15 |

- **Tender already out:** display 2 of 67, decision 8 of 47, application 0.
- **Distinct tenders behind the six display hits:** 5.
- **By operator, display at 730 d:** 50Hertz 6 of 10 after against 0 of 9 before; TenneT 0 of 15; TransnetBW 0 of 12; Amprion 0 of 14.
- **By operator, decision at 730 d:** 50Hertz 1 of 6 after against 5 of 8 before; the other three 0.
- **By technology, display at 730 d:** overhead AC lines 5 of 14; DC cable corridors 1 of 36 (an overhead stretch of SuedOstLink).
- **Loose join, call names only the project (not benched):** display 20 of 50 after against 15 of 54 before; decision 6 of 24 against 16 of 44. This is no signal. These calls are side jobs: archaeology earthworks, ecological preparation, cable storage yards, station buildings.
- **Supply at project level:** display 4 of 50 after against 13 of 54 before. Cable ducts and station parts are bought before the display.
- **Hand reading:** the automatic project-name rule matched 30 notices. I rejected 4 (dismantling of another line twice, a temporary line at a substation twice) and added 1 it missed.

**Numbers, Netherlands.** 30 display and 22 final notices from 2021-01-04 name one of 18 projects.
- **Display:** 1 of 22 after against 1 of 26 before at 365 d; 2 of 19 against 0 of 19 at 730 d.
- **Final:** 1 of 21 against 1 of 17 at 365 d; 2 of 19 against 1 of 11 at 730 d.
- **Tenders behind the hits:** all four hits rest on two calls.
- **Supply:** one supply call names a project (insulators for Rilland–Tilburg, 459 days after display).

**Knob (window in days), from the cards.**

| Signal | 365 | 730 | 1095 |
|---|---|---|---|
| DE display | 6 of 56 | 6 of 50 | 4 of 35 |
| DE decision | 0 of 46 | 1 of 24 | 0 of 13 |
| DE application | 0 of 37 | 2 of 33 | 2 of 27 |
| DE display-supply | 4 of 56 | 4 of 50 | 4 of 35 |
| DE decision-supply | 1 of 46 | 1 of 24 | 1 of 13 |
| NL display | 1 of 22 | 2 of 19 | 2 of 18 |
| NL final | 1 of 21 | 2 of 19 | 1 of 16 |

A year is enough for the display step; a longer window adds nothing.

**Worked cases.** Both ends were fetched today.
1. **50Hertz, project 44, section Süd (Wolkramshausen–Vieselbach).**
   - Application: 2022-09-02.
   - Display from 2024-02-14: https://www.netzausbau.de/SharedDocs/Termine/Fristen/240214_Anhoerung22_44-S.html
   - Works call 36 days later, 2024-03-21: https://ted.europa.eu/en/notice/-/detail/171035-2024
   - Decision: 2025-03-18, 362 days after the call.
2. **50Hertz, project 14, section West (Weida–Remptendorf).**
   - Display from 2021-09-27: https://www.netzausbau.de/SharedDocs/Termine/Fristen/210910_PF-Unterlagen_14-West.html
   - Works call 67 days later, 2021-12-03: https://ted.europa.eu/en/notice/-/detail/619798-2021
   - Decision: 2022-06-27, 206 days after the call.
3. **TenneT Netherlands, Net op zee IJmuiden Ver Alpha.**
   - Draft decisions on display, 2022-01-13: https://zoek.officielebekendmakingen.nl/stcrt-2022-664.html
   - Final decisions, 2022-06-09.
   - Works call 2022-07-29, 197 days after display and 50 after final: https://ted.europa.eu/en/notice/-/detail/415964-2022
   - The call is raising and preloading the land-station site, not the main works.

A counter-case: SuedLink section A2. The Elbe crossing works call came on 2022-08-03, 19 days before the display started.

**Supplier use.** An overhead-line builder can watch netzausbau.de for 50Hertz sections entering display and expect the call within one to seven months. That is about one or two sections a year. For everyone else the entry point is the qualification system, not the permit.

**Closed lists.** Calls in six years, qualification-system notices excluded:

| Operator | Calls | Works calls | Qualification-system notices |
|---|---|---|---|
| 50Hertz | 341 | 81 | 16 |
| TenneT Germany | 473 | 62 | 84 |
| TransnetBW | 52 | 15 | 41 |
| Amprion | 11 (joint notices included) | 0 | 0 |
| TenneT Netherlands | 172 | 8 (main CPV 45) | 48 |

- The qualification systems cover the main trades: overhead-line construction, 525 kV cable projects, horizontal drilling, cable civil works, substation building and fitting.
- No open works call names a cable-laying lot of SuedLink, SuedOstLink, A-Nord or Ultranet.
- What is published per section there are service calls for site supervision per construction lot.

**What to tune.**
- Restrict the display signal to 50Hertz; today that is only 10 scoreable signals.
- Add the state authorities' own display announcements to cover the 94 uncovered lines.
- Measure the site-supervision service calls as the visible trace of the closed works awards.
- Measure "operator opens or renews a qualification system" as a signal of its own.

**Who else sees it.** Everyone: the register and the gazette are open, and the large line builders are already on the operators' lists. The edge is small.

**What failed.**
- No dated steps for 94 of 135 German project pages.
- Two Dutch final-step cases have no bundle because the gazette page names an official.
- The card's lift figures for display (13.0, interval 0.75 to 224) rest on a 0% baseline and six hits, so they prove nothing.
- Dutch municipal and provincial plans for 110/150 kV links were not joined.

### Poland: building permits of hospitals (GUNB register RWDZ) (round 4)

**Verdict.** PARTIAL on all five bench cards, and only because the bench computed no baseline; my own counts say the works signal is dead as a lead signal, and equipment gives an account list, not a tender date.

- **Works:** a works call that repeats the permit's project name is found before the permit decision as often as after it.
- **Equipment, per hospital:** no signal; hospitals publish equipment calls all the time (about 7 in 10 have one in any two years).
- **Equipment, by volume:** hospitals with a permit for a larger job raise their equipment call count about 1.3 times faster than hospitals without one, mostly in years 2 and 3 after the decision.

**Where public.**
- **Source:** GUNB register RWDZ, bulk CSV per voivodeship at https://wyszukiwarka.gunb.gov.pl/pobranie.html, open, no key. All 16 files downloaded 2026-11-28: 5,184,190 rows, rebuilt every night (Last-Modified 2026-11-27 22:35 GMT).
- **Columns:** authority, application date, decision date, investor name (filled for organisations), place, building category, type of works, description, parcels, designer. Designer columns were dropped at download and never stored.
- **Format:** the real separator is `;` with quotes; the page says `#`.
- **Applications:** the bulk files hold decided cases only (0 rows without a decision date) and no column for the outcome. Pending applications appear only in the search form, which needs a CAPTCHA; I did not query it. The application signal is therefore read in hindsight from the later decision row.
- **Publication date:** there is no stamp. The latest four weeks hold 17 to 20 hospital-related rows a week against 25 to 53 in the same weeks of 2025, and week five back is near normal. I set `source.date_late_by_days` to 35 and marked every date as estimated.

**Signals issued.** 6,796 hospital permit rows remain after dropping demolition-only and veterinary rows. Of these, 3,931 were joined to a hospital buyer; 2,497 with an organisation investor and 368 without an investor name were not. After removing repeats and permit changes:

| | Events | Hospitals |
|---|---|---|
| All years 2016 to 2026 | 3,713 | not counted |
| From 2021 (in the bench files) | 2,068 | 581 |
| Larger jobs (new build, extension, block, ward, pavilion, emergency department) | 1,296 | 480 |

- **Join:** 3,931 rows joined in total; 2,948 by name (exact, same tokens, or same without patron clause), 928 by town plus name overlap, 55 by county or city as investor with one hospital in the town.
- **Join quality:** I read a sample of 34 joins (14 from each of the two larger fallback tiers, 6 from the smallest) and found two wrong: one hospital in a city with several, and one street-lighting job on "Szpitalna" street. The second pattern is fixed; the first is not.
- **Timing:** median application to decision is 39 days.

**Rule.** Same hospital, decision date plus 35 days, call for tenders from that hospital afterwards:
- works: CPV starting 45, within 730 days;
- medical equipment: CPV 3311, 3312, 3315 to 3319, within 1095 days;
- furniture: CPV starting 39, within 1095 days.

Tender data is TED 2021-01-04 to 2026-11-27 plus the national BZP notices, which cover 2025-01-02 to 2026-11-27 only.

**Numbers: bench cards.** The cards score at the knob's balanced setting (730 days), also for the equipment and furniture files.

| Card | 365 days | 730 days | 1095 days | Median lead at 730 |
|---|---|---|---|---|
| decision-works | 59% (1001/1684) | 71% (891/1253) | 77% (709/919) | 224 d |
| application-works | 60% (1033/1718) | 72% (934/1298) | 77% (706/919) | 217 d |
| decision-equipment | 83% (883/1058) | 89% (684/771) | 92% (511/557) | 37 d |
| application-equipment | 84% (909/1081) | 89% (724/810) | 93% (520/561) | 36 d |
| decision-furniture | 62% (656/1058) | 69% (533/771) | 73% (404/557) | 154 d |

- **No baseline:** the bench refuses one when the extra corpus is not flagged complete, and I did not flag another lane's file.
- **Overstated hit rates:** the bench's name matcher also joins buyers whose whole name sits inside the hospital's name ("Szpital Powiatowy" without a town). My counts exclude those.
- **Coverage effect:** decision-works scores 62% before the bench's cut date and 93% after, because national notices exist only from 2025.

**Numbers: own counts, works (decision signal, after versus same-length window before).**

| Test | Scoreable | After | Before | Median lead |
|---|---|---|---|---|
| TED only, 365 d | 1,397 | 23.8% | 18.6% | 127 d |
| TED only, 730 d | 617 | 32.7% | 26.3% | 246 d |
| TED + BZP, 90 d | 579 | 48.2% | 46.3% | 22 d |
| TED + BZP, 180 d | 400 | 61.5% | 61.8% | 37.5 d |
| TED + BZP, 270 d | 206 | 69.9% | 72.8% | 67.5 d |
| Project named, TED, 365 d | 1,397 | 2.1% (29) | 1.9% (26) | 100 d |
| Project named, TED, 730 d | 617 | 2.3% (14) | 1.5% (9) | 127 d |
| Project named, TED + BZP, 180 d | 400 | 5.2% (21) | 5.8% (23) | 84 d |

- "Project named" means the call title repeats four consecutive words of the permit description that are not the hospital's name.
- Larger jobs only, TED: 25.2% after against 17.2% before at 365 days; 36.9% against 26.1% at 730.
- Application date instead of decision date gives the same picture: 23.2% against 19.2% at 365 days, 33.3% against 25.0% at 730.
- A 1095-day window with an equal before-window does not fit into 2021 to 2026.

**Numbers: own counts, equipment.**
- **Per hospital, larger jobs, TED:** 62.0% after against 58.7% before at 365 days (889 signals); 71.0% against 71.8% at 730 days (379). Median lead is 49 to 62 days, which is just the normal buying rhythm.
- **By volume:** first decision per hospital public between 2023-01-04 and 2024-11-27, TED only, 730 days before against 730 after. The control is 77 hospital buyers never joined to a permit row.

| Group | Hospitals | Before | After | Growth | Control growth | Ratio (95% bootstrap) |
|---|---|---|---|---|---|---|
| Larger jobs, equipment calls | 154 | 14.8 | 26.6 | 1.80 | 1.36 | 1.32 (1.18 to 1.47) |
| Block or ward, new build or extension | 34 | 19.8 | 35.2 | 1.78 | 1.36 | 1.30 (1.06 to 1.61) |
| Larger jobs, furniture calls | 154 | 2.0 | 4.5 | 2.25 | 1.49 | 1.52 (1.25 to 1.97) |

- **When:** in the first year there is no effect (ratio 1.06, interval 0.92 to 1.19). By year, for decisions from 2022-01 to 2023-11, permit hospitals stand at 1.66 times the control level in the year before, 1.65 in year 1, 1.94 in year 2 and 2.39 in year 3. For block or ward jobs (39 hospitals) the series is 1.27, 1.65, 1.84, 2.56.
- **Caveats:** the control group is small and made of smaller hospitals (7.6 equipment calls in two years against 14.8). The rise already starts in the half-year before the decision. Calls titled as fit-out ("wyposażenie") do not grow faster than at control hospitals (ratio 0.98). This is an association, not proof.

**Knob at three settings.** Bench: see the card table. Own TED-only works: 23.8% at 365 days and 32.7% at 730, against 18.6% and 26.3% before; 1095 is not scoreable with a before-window.

**Hand-read matches.**
- Loose link (shared word stems): 24 read, 14 same project, 4 related, 6 different.
- Project-named link: 20 read, 16 same project, 4 related, 0 different.
- Equipment bundles link on the same hospital plus the same ward or specialty word; the first batch I read (about 16, from the selection before a final tightening) split roughly evenly between calls naming the permitted ward and calls sharing only a specialty word.

**Worked cases.** The signal side is the register row in the file downloaded today; the tender side is the TED notice fetched today.
1. **Works, Brzesko hospital (SPZOZ w Brzesku).**
   - Permit: conversion of the delivery suite into an operating block; register number ST-MA-BR/WNIOSEK/13522/2025; application 2025-07-18, decision 2025-08-26, treated as public 2025-09-30. Source: https://wyszukiwarka.gunb.gov.pl/pobranie.html
   - Tender: works call with the same title, 2026-01-23, 115 days later, https://ted.europa.eu/en/notice/-/detail/52425-2026
   - No named works call before the decision.
2. **Works, Szpital Grochowski, Warsaw.**
   - Permit: rebuilding, extension and added storey of Pavilion III; ST-MZ-PA/WNIOSEK/29703/2024; application 2024-09-30, decision 2025-02-10, public 2025-03-17.
   - Tender: works call with the same title, 2025-11-21, 249 days later, https://ted.europa.eu/en/notice/-/detail/773514-2025
3. **Equipment, Szpital Zachodni, Grodzisk Mazowiecki.**
   - Permit: extension of the operating block; ST-MZ-GR/WNIOSEK/28593/2025; application 2025-09-16, decision 2025-09-26, public 2025-10-31.
   - Tender: fit-out, medical furniture and trolleys for the operating block, 2026-08-25, 298 days later, https://ted.europa.eu/en/notice/-/detail/586274-2026
   - A second case of the same kind is the Puszczykowo hospital: endoscopy ward rebuild, decision 2025-08-22, then an endoscopy tower call on 2026-03-06, 161 days later, https://ted.europa.eu/en/notice/-/detail/159028-2026

**Supplier use.**
- **Medical equipment sellers:** use the register as an account list, not a dated tender alert. There are 161 permits from 2021 to 2026 for a new or extended block, ward, pavilion or emergency department, about 30 a year; those hospitals buy more equipment and furniture in years 2 and 3.
- **Construction firms:** no use as a lead signal; the works call is usually already out or comes within weeks.

**What to tune.**
- Rerun the same five files on TED only to get bench baselines.
- Filter equipment calls by title: the CPV groups 3316 and 3319 let consumables, implants and workwear through.
- Drop "zmiana ostatecznej decyzji" rows (permit changes my filter missed).
- Tighten the town-plus-name join in cities with several hospitals.
- Archive the nightly files daily to get a true first-seen date per row.

**Who else sees it.** The register is free and updated nightly, so anyone can read it; I did not check which commercial lead services resell it.

**What failed.**
- Application date as a public date: not verifiable, because of the CAPTCHA and the decided-only bulk files.
- Bench baselines: not computed.
- National notices before 2025: not in the corpus, so below-threshold works calls are invisible before then and misses dated 2024 are uncertain.
- A 1095-day before-and-after test: not possible in the data.
- The run was first parsed with the documented `#` separator and kept nothing; fixed and rerun.

**Evidence.** 78 bundles, all valid, no e-mail addresses:
- works: 20 hits and 12 misses. The data has only 20 project-named TED hits with at least 30 days lead, so the 30-hit target was not reachable.
- equipment: 34 hits and 12 misses.
- `pairs.csv` has 54 rows (the hits), 34 of them marked medtech.
- Hits use TED notices only; BZP notice pages were not fetched.


## Denmark: local plans for public buildings (Plandata.dk)

**Verdict: PARTIAL** (cards `w4pi-dk-localplan-display`, `-display-named`, `-display-any`, `-adopted`; `w4pi-dk-localplan-technical` is DEAD).

### Where it is public
- Every Danish local plan (lokalplan) is entered in the state register Plandata.dk when it goes on public display. Open WFS, no key: `https://geoserver.plandata.dk/geoserver/wfs?service=WFS&version=2.0.0&request=GetFeature&typeNames=pdk:theme_pdk_lokalplan_forslag&outputFormat=application/json` (layers `_forslag` = proposals on display, `_vedtaget` = adopted, `_aflyst` = cancelled).
- One record per plan: municipality, plan name, use class (71 = public purposes, 7xxx = school, care home, day care, sports hall ...; 81 = technical plant), proposal date, display period, adoption date, the time stamp the record was created, link to the plan PDF.
- Signal date = the later of the proposal date and the day the record was created in the register (median difference 1 day).
- Pulled 28 Nov 2026: 44,588 plans. With a proposal date from 1 Jan 2021: 678 for public purposes (596 adopted, 44 still on display or waiting, 38 cancelled) and 377 for technical plants.

### Rule
If a municipality puts a local plan for public purposes on display, expect its works tender (CPV 45) naming the same place or building within 730 days. Join: same municipality as buyer + a distinctive word of the plan name (and the building type, when the plan name has one) in the tender text. No shared number exists.

### Numbers (bench, tenders = TED copy, 4 Jan 2021 to 27 Nov 2026)
| Signal | Scored | Followed | Same bodies, random days | Same bodies, the window before | Lift | Median lead |
|---|---|---|---|---|---|---|
| Plan on display, works tender (540 d) | 519 | 31 (6.0%) | 2.8% | 2.9% | 2.1 (1.1 to 3.8) | 209 d |
| Same, plans naming a building type | 208 | 19 (9.1%) | 2.0% | 4.0% | 4.3 | 205 d |
| Plan on display, works or design or equipment tender | 519 | 50 (9.6%) | 6.6% | 9.3% | 1.5 | 183 d |
| Plan ADOPTED, works tender | 446 | 25 (5.6%) | 2.7% | 5.7% | 2.0 | 202 d |
| Technical-plant plan on display | 278 | 4 (1.4%) | 2.1% | 2.5% | 0.7 | 257 d |

- The display step leads: twice as many works tenders in the window after it as in the same window before it (6.0% against 2.9%). The adoption step does not: 5.6% after, 5.7% before. Same lesson as wave 3 (final approval comes too late), now measured on a full register.
- Knob (how long we wait), display signal: 365 d 26 of 569 (4.6%, lift 1.9); 540 d 31 of 519 (6.0%, lift 2.1); 730 d 34 of 459 (7.4%, lift 1.7). Holds after the cut date (6.0% of 364 before 27 Nov 2023, 5.8% of 155 after).
- It fails the bench on size, not direction: the hit rate must reach 10% at the lower end. Reason: most Danish municipal building works are below the EU threshold and never reach TED, and a good part is built by housing associations, utilities or the state, not by the municipality.
- By building type (our count, 730-day window closed, after against before): care homes 5 against 1 of 31; sports halls 5 against 1 of 37; schools 5 against 5 of 56; day care 3 against 3 of 30; culture 2 against 0 of 16. Schools and day care are tendered as often before the plan as after (design-and-build contracts go out first).
- By year of display (after, any window length reached): 2021 10 of 133; 2022 13 of 122; 2023 11 of 117; 2024 6 of 100; 2025 8 of 109; 2026 5 of 97.
- Cancelled plans: 2 of 33 still had a works tender after.

### Hand reading
- All 194 plans with any candidate tender were read. 44 true pairs on 40 plans where the tender came after the display: 32 works, 11 design or client-adviser, 1 furniture. Works tenders: median lead 188 days (11 to 692; two more at 771 and 889 days, outside the window).
- Of the 53 automatic matches behind the bench count, 28 are the planned building or site when read, 2 probably, 23 are another job in the same town. So the true rate for "works tender by the municipality itself, on TED, within two years" is about 4% of all public-purpose plans (28 of 678) and about 9% for care homes and sports halls.
- 9 of the 44 true pairs have another buyer than the municipality (housing associations building the care home, the district heating company, the grid operator, the prison service): the organisation join misses them; the name join finds them.
- Design comes first: in 11 cases the design tender was out 37 to 865 days BEFORE the plan went on display; in 6 of them the works tender then followed the display. In 17 plans some tender for the building was already out before the display (12 works or design-and-build: schools, stadiums, energy plants; 5 design only).

### Worked cases
1. **Care home in Snejbjerg (Herning Kommune).** Saw: plan 11276649 "Nyt plejecenter ved Studsgårdvej i Snejbjerg" on display 10 Oct 2023. Predicted: works tender naming Snejbjerg before 9 Oct 2025. Happened: "EU-Udbud vedr. Nyt plejecenter i Snejbjerg", TED 500197-2024, 21 Aug 2024, 316 days later. https://ted.europa.eu/en/notice/-/detail/500197-2024
2. **New remand prison south of Slagelse.** Saw: plan 11285347 "Ny arrest/nyt fængsel syd for Slagelse" on display 23 Sep 2024. Happened: site management tender 13 Jan 2025 (TED 21520-2025, 112 days), main works tender 3 Aug 2026 (TED 535388-2026, 679 days). The buyer is the prison service, not the municipality. https://ted.europa.eu/en/notice/-/detail/535388-2026
3. **Hornslet school and hall (Syddjurs Kommune).** Saw: plan 11234690 on display 6 Mar 2023. Happened: main works tender 12 Jun 2023 (TED 346990-2023, 98 days), furniture tender 28 Oct 2024 (TED 654972-2024, 602 days). The design tender had been out 703 days before the plan. https://ted.europa.eu/en/notice/-/detail/654972-2024
4. **Miss:** plan 9675170 "Valhøj Skole" (Rødovre), display 26 Jan 2021: design tender 2 days later, works tender only after 771 days (TED 141608-2023), outside the window.

### What a supplier does
Works contractors and fit-out suppliers (kitchens, furniture, nurse-call, sports equipment) get the building, the site and the municipality about seven months before the works call, and one to two years before fit-out. Design firms get nothing: their tender is usually out before the plan. The register is free and complete, so it is best used as a filter on top of other signals: a care-home or sports-hall plan on display with no works call yet.

### What to tune
The window (365, 540, 730 days) and the plan type (plans naming a building type double the lift). Not worth tuning: adoption date (too late), technical-plant plans (private solar and wind parks; the public ones are bought by utilities under their own names).

### Who else sees it
Everyone: the register is open and has a map viewer. Danish project-lead services (paid) track local plans. The join to tenders by plan name is the part done here.

## Finland 1: environmental impact assessments (ymparisto.fi YVA register)

**Verdict.** w4pi-fi-yva-public-works PARTIAL; w4pi-fi-yva-grid-line-contract PARTIAL. The assessment names the project 2 to 6 years before construction, but it is not a usable trigger for an open works call: the assessment and design consultancy is tendered before the register entry, and the grid operator buys its lines inside a qualification list.

**Earlier wave.** Wave 3 counted this register on all developers and found it dead (2 of 286 followed, 0.7%, against 0.5%). This round keeps only the 87 cases of public developers and reads each one by hand.

**Where it is public.** https://www.ymparisto.fi/fi/osallistu-ja-vaikuta/ymparistovaikutusten-arviointi lists every assessment case with its documents (public notice, authority statement, reasoned conclusion). We read all 1,366 case pages from the site map and kept the 87 cases whose developer is a public body or a public company (grid operator 23; road and rail agencies, ports, municipal energy and water companies, municipalities 64). The "published" date on a page is the day the page was moved to the new site, so the signal date is the date printed on the first notice or statement PDF of the case (347 PDFs read; 86 of 87 cases have one).

**Rule (public works file).** If a public body or public company opens an assessment, expect its design or works tender naming the same place within 1,460 days. Join: same organisation plus a place word of the project.
Bench: PARTIAL: 14 of 23 scoreable followed (60.9%); no random-day baseline could be computed (windows of 3 to 5 years leave no free days); against matched bodies without the signal 11.3% (lift 4.68); median lead 129 d. Knob: cautious 730: 13/26 = 50.0%, lift 0.94, lead 120, caught 139/2178 ; balanced 1095: 14/23 = 60.9%, lead 129, caught 232/2178 ; wide 1460: 11/16 = 68.8%, lead 120, caught 304/2178.
Read with care: only 23 signals are scoreable (the tender table starts in 2021 and the window is 3 years), and the machine join accepts any design or works tender of the developer that names the municipality. The card's own examples show it (scaffolding works counted for a methane plant). The hand reading below is the real rate.

**Rule (grid file).** If the assessment of a new 400 kV line opens, expect a contract notice of the grid operator naming a section of the same line within 1,825 days (call or award).
Bench: PARTIAL: 3 of 4 scoreable followed (75.0%); no random-day baseline could be computed (windows of 3 to 5 years leave no free days); against matched bodies without the signal 0.0% (lift 7); median lead 372 d. Knob: cautious 730: 7/9 = 77.8%, lift 1.25, lead 373, caught 18/215 ; balanced 1460: 3/4 = 75.0%, lead 372, caught 27/215 ; wide 1825: 1/1 = 100.0%, lead 1535, caught 29/215.

**Hand reading, grid lines (23 cases).** 14 cases are old enough to judge. 10 were followed by a notice naming a section of the same line (9 confirmed; for Nuojuankangas the notice names the other end point differently, so that one is unconfirmed and has no bundle): 5 construction contracts (868 to 2,238 days after the first assessment document, median 1,472) and 5 general design contracts (263 to 803 days, median 714). None of the 10 was an open call: line design and construction are published only as award notices under the operator's qualification systems. 4 had no named notice (one project cancelled). 9 are open. So the assessment tells a contractor which line comes and when, but the door is the qualification list, not a tender notice. These pairs are bundles with award notices and are NOT in the strict pairs file.

| Assessment case, first document | Contract notice naming the line | Days |
|---|---|---|
| Pyhänselkä–Nuojua, 2017-11-09 | construction, TED 144916-2020, 2020-03-26 | 868 |
| Pyhänselkä–Keminmaa, 2017-12-12 | construction Herva–Pyhänselkä, TED 61089-2024 | 2,238 |
| Petäjäskoski–Nuojuankangas, 2021-01-25 | construction Herva–Nuojuankangas, TED 851382-2025, 2025-12-22 | 1,792 |
| Jylkkä–Alajärvi, 2021-12-08 | construction Ullava–Alajärvi, TED 848707-2025, 2025-12-19 | 1,472 |
| Alajärvi–Hikiä, 2022-05-05 | construction Alajärvi–Petäjävesi, TED 778150-2025, 2025-11-24 | 1,299 |
| Kristiinankaupunki–Nokia, 2022-11-04 | general design Honkajoki–Nokia, TED 682031-2024, 2024-11-08 | 735 |
| Metsälinja, 2023-04-26 | general design, TED 228687-2025, 2025-04-09 | 714 |
| Nuojuankangas–Seitenoikea, 2023-03-09 | general design "Nuojuankangas–Seitenjärvi", TED 324810-2025, 2025-05-20 (unconfirmed: end point named differently) | 803 |
| Sipoo–Hausjärvi, 2023-11-09 | general design Hausjärvi–Anttila, TED 678325-2025, 2025-10-15 | 706 |
| Juurikkaperä–Toivila, 2025-08-29 | general design, TED 341264-2026, 2026-05-19 | 263 |

**Hand reading, other public developers (42 cases opened by 2022-11-27).** 7 were followed within 1,460 days by an open call naming the project (17%): 4 on TED, 3 national. 4 more came later (1,536 to 2,538 days). A re-check with the calls that the Hilma index holds only as corrected versions (taken at their first publication, 28 Nov 21:00 UTC) added no new case inside the window: it added the fourth late one (sewer works at a waste centre, 1,932 days) and one more works call for the heat storage below. In 7 road and rail cases the "assessment and general plan" consultancy was tendered 5 to 18 months BEFORE the first register document, so for design firms the register is late.

**Worked cases.**
- What we saw: public notice of 2021-04-01, assessment programme for a seasonal heat storage of the Vantaa energy company (https://www.ymparisto.fi/sites/default/files/documents/Kuulutus_Vantaan_Energia_Oy_01042021.pdf). What we predicted: a design or works call naming the storage within four years. What happened: design and construction management call 2023-10-19 (https://ted.europa.eu/en/notice/-/detail/633230-2023, +931 days), tunnel portal works call 2024-03-29 (https://ted.europa.eu/en/notice/-/detail/188593-2024, +1,093 days), excavation works call 2024-05-28 (https://ted.europa.eu/en/notice/-/detail/312799-2024, +1,153 days), then 110 kV cabling (TED 619708-2025) and valves (TED 797700-2025).
- What we saw: public notice of 2022-10-17, assessment programme for the extension of the West Harbour of the Helsinki port company. What happened: area design call 2023-02-14 (https://ted.europa.eu/en/notice/-/detail/92619-2023, +120 days), quay design calls in late 2023, market consultations for the tunnel and quays in 2023 and 2024; no works call by 2026-11-27.
- Miss: Helsinki–Turku fast rail link, first document 2019-11-25: the only named call (assessment and rail design, TED 285656-2019) is from 2019-06-18, five months before.

**What a supplier does.** Use the register as a map of what will be built in three to six years and by whom. For grid lines: get on the operator's qualification list when the assessment opens. For plant suppliers (heat storage, waste plants): the equipment calls come one to two years after the works call.

**What to tune.** Window (730 / 1,095 / 1,460 days); which document starts the clock (programme notice, report, reasoned conclusion: the conclusion is one to two years closer to the tender); developer type; a tighter name join (project word instead of municipality).

**Who else sees it.** The register is open and in Finnish; every large contractor follows it. The edge is the dated chain, not the access.

## Finland 2: road and rail plan notices of the transport agency (wave 3 gates 29 and 30, now through the bench)

**Verdict.** All five shown as PARTIAL. The bench marks four of the first files PROVEN (display, approval, invitation to comment, start-of-planning design) and the strict display file PROVEN; none of these holds fully under the hand check, and each has a caveat file. The display notice and the approval notice of a road or rail plan do lead the works tender of the same road and place, but at a same-job rate of about 16% to 25%, not the 29% on the first cards; the start-of-planning notice does not lead the design tender.

**Hand check and strict files (28 Nov, 22:40 UTC).** I read 20 hits of each of the three first cards. Same job: display 11 of 20, approval 16 of 20, invitation to comment 14 of 20. The wrong ones share a general phrase with the plan (level-crossing safety, timber loading site, junction arrangements) and belong to another contract of the same buyer. I rebuilt the three files with a strict rule (road number plus a place name that is not a general word, or two different name parts of which one is not the municipality) and ran them through the bench:

| Strict file | Bench verdict | Followed | Random days | Lift (95% interval) | Window before | Median lead | Cut date | Hand read, same job |
|---|---|---|---|---|---|---|---|---|
| w4pi-fi-roadplan-display-strict | PROVEN on the card, shown as PARTIAL | 39 of 188 (20.7%) | 8.1% | 2.51 (1.45 to 4.34) | 8.7% | 291 d | holds (31 of 131 before 2024-02-21, 8 of 57 after) | 15 of 20 (4 another contract of the same project, 1 wrong) |
| w4pi-fi-roadplan-approval-strict | PARTIAL | 43 of 169 (25.4%) | 7.4% | 3.3 (1.84 to 5.93) | 12.6% | 114 d | fails (36 of 119 before 2023-10-11, 7 of 50 after) | 16 of 20 (3 doubtful, 1 wrong) |
| w4pi-fi-roadplan-consultation-strict | PARTIAL | 50 of 331 (15.1%) | 7.9% | 1.9 (1.22 to 2.97) | 6.5% | 410 d | fails (43 of 231 before 2023-09-15, 7 of 100 after) | 15 of 20 (2 doubtful, 3 wrong) |

The figures in the rest of this section are those of the first (loose) cards and are kept for the record. The evidence bundles are hand-read true pairs; 3 doubtful ones were removed.

**Re-count after the Hilma index trap (28 Nov, 21:00 UTC).** The shared Hilma index shows a corrected call only in its corrected version, dated at the correction. Our first run left corrected notices out, so no tender date was too late, but 492 calls of the road buyers (13%) were missing. They are now in, each at its first-publication date as recovered by the Finland lane (median 22 days before the date in the index). The own counts below, the bench corpus and the five cards were redone. Cards before → after: Display: PROVEN 52/188 (27.7%), lift 2.25, lead 350 d → PROVEN 54/188 (28.7%), lift 2.33, lead 338 d; Approval: PROVEN 48/169 (28.4%), lift 2.68, lead 123.5 d → PROVEN 49/169 (29.0%), lift 2.73, lead 119 d; Invitation to comment: PROVEN 57/331 (17.2%), lift 1.83, lead 323 d → PROVEN 61/331 (18.4%), lift 1.88, lead 380 d; Start of planning, works: PARTIAL 35/175 (20.0%), lift 1.63, lead 394 d → PARTIAL 38/175 (21.7%), lift 1.73, lead 418.5 d; Start of planning, design tender: PROVEN 42/296 (14.2%), lift 2.83, lead 114 d → PROVEN 42/296 (14.2%), lift 2.77, lead 114 d. Pairs and bundles did not change: their tender dates were read from the notice itself, and all of them are notices that were never corrected.

**Where it is public.** https://vayla.fi/tietoa-meista/ajankohtaista/kuulutukset is the legal place of publication for every road plan and rail plan notice of the state (Road Act and Railways Act): start of planning, invitation to comment on the draft, plan on display for 30 days, approval decision. The list holds all notices since 1 February 2020: 2,040 notices on 102 pages, each with a title, a publication date and a link (about 290 a year). We read all of them and sorted them by step from the title: start 378, invitation to comment 506, display 360, approval 332, other 464. Wave 3 measured this list by hand (w3-gates-wide.md, gates 29 and 30): approval 26 of 97 (27%) with a works tender within 24 months against 10% on other dates, 18 of the 26 kept after reading; display 22 of 114 (19%) against 11%. This round re-measures it for the bench: the national tender list as bench corpus, a stricter join, every step as its own file, first notice per project, the same window before the notice as baseline, every match read, and evidence bundles.

**Tender side.** All 3,774 calls of the transport agency and the regional road authorities in the national portal Hilma from 2019 to 2026-11-27: 3,282 notices that were never corrected and 492 calls that the index holds only as a corrected version, taken at their first publication. Most road jobs are below the EU threshold and never reach TED, so the national notices are added to the bench as an extra corpus (lab/corpus_extra/w4pi-fi-road-buyers-hilma.jsonl).

**Rule.** If the transport agency or a regional road authority puts a road or rail plan on display (or announces its approval), expect its works tender (CPV 45) naming the same road number AND a place name of the plan that is not just the municipality, within 730 days. For rail plans (no road number): two place names. First notice per project and step.

**Bench.**
- Display: PROVEN on the card, shown as PARTIAL: 54 of 188 followed (28.7%); same bodies on random days 12.2% (lift 2.33); same bodies in the window before 17.9%; median lead 338 d. Knob: cautious 365: 34/264 = 12.9%, lift 1.65, lead 202.5, caught 68/968 ; balanced 730: 54/188 = 28.7%, lift 2.33, lead 338, caught 104/968 ; wide 1095: 35/112 = 31.3%, lift 2.03, lead 308, caught 112/968.
- Approval: PROVEN on the card, shown as PARTIAL: 49 of 169 followed (29.0%); same bodies on random days 10.5% (lift 2.73); same bodies in the window before 13.8%; median lead 119 d. Knob: cautious 365: 47/246 = 19.1%, lift 3.26, lead 88, caught 85/981 ; balanced 730: 49/169 = 29.0%, lift 2.73, lead 119, caught 110/981 ; wide 1095: 42/124 = 33.9%, lift 3.18, lead 108.5, caught 116/981.
- Invitation to comment: PROVEN on the card, shown as PARTIAL: 61 of 331 followed (18.4%); same bodies on random days 9.7% (lift 1.88); same bodies in the window before 9.2%; median lead 380 d. Knob: cautious 365: 34/378 = 9.0%, lift 1.47, lead 166.5, caught 51/1083 ; balanced 730: 61/331 = 18.4%, lift 1.88, lead 380, caught 107/1083 ; wide 1095: 63/256 = 24.6%, lift 1.89, lead 419, caught 122/1083.
- Start of planning, works within 1,095 days: PARTIAL: 38 of 175 followed (21.7%); same bodies on random days 9.5% (lift 1.73); same bodies in the window before 9.2%; median lead 418.5 d. Knob: cautious 730: 30/234 = 12.8%, lift 1.63, lead 344.5, caught 73/1034 ; balanced 1095: 38/175 = 21.7%, lift 1.73, lead 418.5, caught 83/1034 ; wide 1460: 32/107 = 29.9%, lift undefined, lead 531.5, caught 89/1034.
- Start of planning, design tender within 365 days: PROVEN on the card, shown as PARTIAL (coincident): 42 of 296 followed (14.2%); same bodies on random days 5.0% (lift 2.77); same bodies in the window before 13.5%; median lead 114 d. Knob: cautious 180: 36/334 = 10.8%, lift 2.73, lead 101.5, caught 46/760 ; balanced 365: 42/296 = 14.2%, lift 2.77, lead 114, caught 59/760 ; wide 730: 47/234 = 20.1%, lift 2.18, lead 140, caught 68/760.

**Reading the cards.** The bench matches the road number and the place in the whole notice text (title, description, lot names); our own count below matches the title only. The text match finds about twice as many pairs, and also more in the window before the notice (display 28.7% after against 17.9% before; approval 29.0% after against 13.8% before; invitation to comment 18.4% after against 9.2% before). The design-tender card for the start-of-planning notice is PROVEN against random days, but 14.2% after against 13.5% before in the same window: read it as coincident, the designer is hired around the start notice, not after it.

**Own count on the same rule (first notice per project, window fully closed by 2026-11-27, works tenders).**

| Step | Window | Projects | Followed | Same window before the notice | Median lead |
|---|---|---|---|---|---|
| Display | 365 d | 263 | 25 (9.5%) | 8 (3.0%) | 202 d |
| Display | 730 d | 185 | 32 (17.3%) | 11 (5.9%) | 240 d |
| Display | 1,095 d | 111 | 20 (18.0%) | 11 (9.9%) | 233 d |
| Approval | 365 d | 249 | 30 (12.0%) | 15 (6.0%) | 107 d |
| Approval | 730 d | 170 | 36 (21.2%) | 17 (10.0%) | 170.5 d |
| Invitation to comment | 730 d | 331 | 43 (13.0%) | 15 (4.5%) | 410 d |
| Start of planning | 730 d | 233 | 14 (6.0%) | 5 (2.1%) | 427 d |
| Start of planning → DESIGN tender | 730 d | 233 | 27 (11.6%) | 30 (12.9%) | dead |

With the municipality name accepted as the place the rates double but so does the noise (display 730 d: 58 of 185 = 31.4% against 28 before). Design tenders come before every step: within 730 days after the display 10 projects had a design tender, before it 20; after the invitation to comment 17, before it 57.

**Hand reading (done before the corrected calls were added; with them the projects with a match after the notice rose from 33 to 45 for the display and from 42 to 51 for the approval, and the added ones were not re-read).** We read every strict match. Display (33 matches, any window state): 28 are the same job, 2 probably (same programme and section, other wording), 3 are another job on the same road (the neighbouring section, a school path at the same junction). Approval (42 matches): 34 the same job (3 of them the enabling works: tree clearing or demolition on the site), 3 probably, 3 another job, 1 not an approval (extension of an old decision), 1 repeat notice. So about 9 in 10 automatic matches are right, and the true rate is close to the table. Why the rate is not higher: most plans are small (walking and cycling paths, junctions, underpasses) and are built inside area maintenance or framework contracts, or by the municipality, without a works notice of their own; the largest are built years later when the state budget names them.

**Approval is a release gate here.** 9 of the 51 approval matches had the works tender out within 30 days of the approval notice (4 to 25 days). In Finland the tender waits for the approval, so the approval notice still leads (21.2% after against 10.0% before), unlike Denmark and France where the final step is coincident. For a supplier the display notice is the better trigger: about 8 months median before the works call instead of 6, and the plan documents (drawings, quantities) are public during the display.

**Worked cases.**
- What we saw: notice of 2020-10-28, the road plan for a walking and cycling path on main road 62 between Kartiokuusenkatu and the border in Imatra is on display (https://vayla.fi/-/ilmoitus-kantatien-62-parantaminen-rakentamalla-kevyen-liikenteen-vayla-valille-kartiokuu-senkatu-venajan-raja-imatra-tiesuunnitelma.). What we predicted: a works tender naming road 62 and Kartiokuusenkatu before 2022-10-28. What happened: works tender of the regional road authority on 2021-05-19 (Hilma 2021-073784, https://www.hankintailmoitukset.fi/fi/public/procurement/53721/notice/73784/overview), 203 days later; the approval notice came on 2021-04-27, 22 days before the tender.
- What we saw: notice of 2023-08-17, the road plan for the Puukallio underpass on highway 13 in Veteli is on display (https://vayliensuunnittelu.fi/s/4ecb/nahtavillaolo). What happened: approval notice 2024-02-01, works tender 2024-03-28 (Hilma 2024-144375, https://www.hankintailmoitukset.fi/fi/public/procurement/98468/notice/144375/overview), 224 days after the display.
- What we saw: notice of 2024-07-10, the road plan for the new link of regional road 180 between Kurkela and Kuusisto in Kaarina is on display (https://vayliensuunnittelu.fi/s/crw5/nahtavillaolo). What happened: approval notice 2025-06-25; call for requests to participate for the works 2025-07-02 (https://ted.europa.eu/en/notice/-/detail/428066-2025), 357 days after the display and 7 days after the approval.
- Miss: highway 8 at Laitila town centre, plan on display in 2020: no works tender naming it in 730 days.

**What a supplier does.** A civil contractor, or a supplier of bridges, guard rails, road lighting, traffic signals, noise barriers or rail signalling, reads the list weekly. A display notice gives the road, the section and the full plan with quantities about 8 months before the works call; the approval notice says the call can come within days. Most of these calls are national (Hilma) notices that foreign suppliers never see on TED.

**What to tune.** Window (365 / 730 / 1,095 days); which step starts the clock; strict place name or municipality; plan size (plans with bridges or grade-separated junctions get their own works tender more often than paths); include the works bought through area contracts by reading the contract award notices.

**Against wave 3.** Same direction, lower and cleaner numbers: with the strict join 21.2% (approval) and 17.3% (display) are followed within two years, where wave 3 had 27% and 19% with a looser join of which about two thirds survived reading (18 of 26). The approval is still the stronger step by rate; the display is the earlier one.

**Who else sees it.** The list is open, Finnish and Swedish only, with no feed or export; local contractors know it, suppliers from outside Finland do not. The same law-bound list exists in Sweden (Trafikverket) and Norway (Statens vegvesen).

## Ireland: public bodies' own projects before the planning board (weekly lists of An Coimisiún Pleanála)

**Verdict (bench cards).** application PARTIAL, cpo PARTIAL, decision PARTIAL, decision-design PARTIAL. Read with the hand count below: the step is real and names the project, but the works tender comes a median of more than two years later, so most true pairs fall outside a two-year window.

**What it is.** An Irish council or State body cannot approve its own larger project. Roads, bridges, flood schemes, housing schemes beside protected nature sites, railway orders and compulsory purchase orders go to the national planning board. The board lists every new case in a weekly list with case type, place, description, date lodged and the applicant.

**Where it is public.** https://www.pleanala.ie/en-ie/lists/cases?list=I (weekly lists of new cases, 2016 to today; one page per week; each case links to https://www.pleanala.ie/en-ie/case/<reference>). The list for a week goes online in the following week (on 28 Nov 2026 the newest list was the week ending 20 Nov). We date the signal as week ending plus 8 days and mark it "estimated". We read 386 weekly pages (2019 to Nov 2026): 1,565 cases, of which 700 have a public body as applicant: 239 applications for own development, 402 compulsory purchase orders, 59 scoping or direction requests (too few to score).

**Tender side.** All 24,851 Irish competition notices on TED from Jan 2021 to 27 Nov 2026 (national notices that are only on eTenders are not in this corpus). Works = CPV 45.

**Rule.** Same body (the applicant is matched to its buyer names on TED), and the works tender names two of the place or scheme names of the case (for example "Assaranca" and "Ardara"; road numbers count). Window 730 days; the knob is the window (365, 730, 1,095 days).

**Bench.**
- `w4pi-ie-acp-application` (application lodged, works tender): **PARTIAL**. 16 of 160 followed (10.0%); same bodies on random days 7.5%, lift 1.19 (0.54 to 2.61); same window before 2.7%; median lead 309.5 days. Knob: 365 days: 11 of 193 (5.7%), lift 1.34, median lead 304 d; 730 days: 16 of 160 (10.0%), lift 1.19, median lead 309.5 d; 1095 days: 19 of 132 (14.4%), lift n/a, median lead 342 d.
- `w4pi-ie-acp-cpo` (purchase order lodged, works tender): **PARTIAL**. 13 of 172 followed (7.6%); same bodies on random days 7.1%, lift 1.17 (0.52 to 2.65); same window before 1.3%; median lead 395 days. Knob: 365 days: 5 of 220 (2.3%), lift 0.88, median lead 300 d; 730 days: 13 of 172 (7.6%), lift 1.17, median lead 395 d; 1095 days: 15 of 132 (11.4%), lift n/a, median lead 531 d.
- `w4pi-ie-acp-decision` (approval or confirmation, works tender): **PARTIAL**. 22 of 183 followed (12.0%); same bodies on random days 9.0%, lift 1.47 (0.79 to 2.76); same window before 9.3%; median lead 309.5 days. Knob: 365 days: 14 of 233 (6.0%), lift 1.34, median lead 195 d; 730 days: 22 of 183 (12.0%), lift 1.47, median lead 309.5 d; 1095 days: 22 of 93 (23.7%), lift n/a, median lead 690.5 d.
- `w4pi-ie-acp-decision-design` (approval or confirmation, design and supervision services tender): **PARTIAL**. 20 of 183 followed (10.9%); same bodies on random days 5.8%, lift 1.91 (0.91 to 4.03); same window before 7.6%; median lead 251 days. Knob: 365 days: 19 of 233 (8.2%), lift 1.87, median lead 221 d; 730 days: 20 of 183 (10.9%), lift 1.91, median lead 251 d; 1095 days: 16 of 93 (17.2%), lift n/a, median lead 742.5 d.

**Own count on the same rule** (events with the whole window and the same window before inside the tender data; "before" = same rule in the window before the signal):

| Step and tender | Window | Events | After | Before | Median lead |
|---|---|---|---|---|---|
| Application, works | 365 d | 165 | 7 (4.2%) | 1 (0.6%) | 251 d |
| Application, works | 730 d | 75 | 4 (5.3%) | 0 | 266 d |
| Purchase order, works | 365 d | 181 | 3 (1.7%) | 2 (1.1%) | 307 d |
| Purchase order, works | 730 d | 77 | 3 (3.9%) | 1 (1.3%) | 402 d |
| Approval, works | 730 d | 117 | 14 (12.0%) | 10 (8.5%) | 302 d |
| Approval, design services | 365 d | 207 | 19 (9.2%) | 5 (2.4%) | 233 d |
| Approval, design services | 730 d | 117 | 15 (12.8%) | 5 (4.3%) | 233 d |

The direction is right in every row, the counts are small. The clearest row is the last two: after the board approves, the body buys archaeology, detailed design and site supervision for the scheme.

**Hand reading: the real lead is long.** We read every automatic match of any age. 24 applications and 22 purchase orders have a works tender for the same scheme on TED. Median lead 795 days for applications (40 to 2407) and 819 days for purchase orders. Only 11 of the 24 application pairs and 9 of the 22 purchase-order pairs fall inside 730 days; 9 and 8 come after more than three years. Of the applications listed in 2019 to 2021, 9 of 46 (20%) had a named works tender on TED by Nov 2026; of those listed in 2022 and 2023, 10 of 103 so far. Purchase orders: 13 of 164 and 8 of 99; most purchase orders are single vacant houses with no works above the TED threshold, and the water utility (99 purchase orders) buys works through qualification systems and frameworks whose notices do not name the plant. By case type: road development 4 of 31, railway orders 3 of 7, foreshore 3 of 9, non-road development 3 of 23, development with nature assessment 10 of 148, road purchase orders 3 of 23.

**Worked cases.**
- *Donegal County Council, replacement of Assaranca Bridge.* Saw: case 317294 lodged 8 Jun 2023, in the list for the week ending 9 Jun 2023 (https://www.pleanala.ie/en-ie/case/317294). Predicted: a works tender naming Assaranca and Ardara within two years. Happened: approved 25 Sep 2023; works tender TED 240152-2024 on 23 Apr 2024, 311 days after the list (https://ted.europa.eu/en/notice/-/detail/240152-2024).
- *Land Development Agency, housing at Cherry Orchard, Dublin.* Saw: case 318607 in the list for the week ending 1 Dec 2023 (https://www.pleanala.ie/en-ie/case/318607). Happened: approved 9 Jul 2024; design-and-build tender "Cherry Orchard Point Phase 1A", TED 424119-2024, on 16 Jul 2024, one week after the approval and 220 days after the list (https://ted.europa.eu/en/notice/-/detail/424119-2024).
- *Sligo County Council, N16 Lugatober road project (late).* Saw: case 303731 in the list for the week ending 22 Feb 2019. Happened: main works tender TED 197653-2022 on 15 Apr 2022, 1,140 days later: true pair, outside every window on the card.
- *Miss.* Dublin City Council, capacity increase of the Poolbeg waste-to-energy plant (case 309812, 2021): approved; no works tender of the council naming the plant followed.

**What a supplier does with it.** Read the weekly list (about 2 public-body cases a week). For road, bridge, rail, flood and harbour schemes, put the scheme on a three-to-five-year watch and re-check at the approval date: the design, archaeology and supervision tenders come in the year after approval, the main works after that. For housing schemes of councils and the Land Development Agency the works tender comes within about a year. 30 open leads are bundled (applications listed since Dec 2024 with no named works tender yet).

**What to tune.** The window (the card's widest setting is 1,095 days; the real median is longer). Anchor on the approval date for works and services. Drop single-house purchase orders and the water utility. Add eTenders for works below the TED threshold.

**Bundles.** Application: 24 hits, 15 misses, 30 open. Purchase order: 22 hits, 15 misses. Hits include the late pairs; each late pair says so in its note.

**Who else sees it.** The lists are public and plain HTML, but there is no feed and no applicant filter. We did not check which commercial lead services cover it.

## Ireland 2: planning applications on public hospital sites (National Planning Application Database)

**Verdict.** w4pi-ie-npad-hospital-project-works PARTIAL; w4pi-ie-npad-hospital-clinical-works PARTIAL; w4pi-ie-npad-hospital-works DEAD; w4pi-ie-npad-hospital-project-equipment PARTIAL; w4pi-ie-npad-hospital-project-design DEAD. A planning application that names a hospital and a department comes about a year before the works tender for that department, and we hold 29 such pairs read by hand. As a forecast it is weak: the bench card, which matches whole notice texts, finds no lift over random days or over the window before; at hospital-name level there is no signal at all (large hospitals tender works all the time), medical equipment tenders do not follow, and the design team is bought before the application.

**Where it is public.** The National Planning Application Database is one open table of the planning registers of all 31 Irish councils: https://services.arcgis.com/NzlPQPKn5QF9v2US/arcgis/rest/services/IrishPlanningApplications/FeatureServer/0 (514,022 applications; planning authority, application number, description, site address, received, decision and grant dates, link to the council's planning file; no key). The two applicant-name fields are blank in the open service, so "all applications of the health service" cannot be listed by applicant. We listed by site instead: every application received from 2019 whose address or description names a hospital or the health service (1,066 rows), then kept the 344 on a named public hospital site (left out: 186 retention or extension-of-duration applications, 22 declared invalid, 330 with no hospital name, 69 private or veterinary hospitals, 31 names that are not a public hospital, 18 former hospital sites, 17 residential schemes, 49 received before 2019). The list is machine-filtered: of 15 misses we sampled, 2 were not the hospital's own project (housing beside a hospital, a retention application) and were dropped from the bundles. Signal date: received date plus 7 days (estimated; each council puts received applications in its weekly list and online planning file in the days after receipt).

**Tender side.** 1,776 competitions of the health service and of the hospitals that publish their own tenders (54 buyer names) in the lab corpus, 2021 to 2026-11-27: 338 works, 280 design and engineering services, 255 medical equipment.

**Rule.** If a planning application for a named Irish public hospital describes a department or building type, expect a works tender (CPV 45) naming the same hospital and the same department within 730 days. Join: named building plus one of 28 department words found in both texts (emergency department, ward block, theatre, radiology, endoscopy, intensive care, pharmacy, mortuary, car park, energy centre and so on).

**Bench.**
- Hospital + department, works: PARTIAL: 24 of 112 followed (21.4%); same buyers on random days 18.4% (lift 1.19, 0.68 to 2.07); same buyers in the window before 23.2%; median lead 348 d. Knob: cautious 365: 19/137 = 13.9%, lift 1.43, lead 243, caught 22/374 ; balanced 730: 24/112 = 21.4%, lift 1.19, lead 348, caught 34/374 ; wide 1095: 17/67 = 25.4%, lift undefined, lead 427, caught 43/374.
- Hospital + clinical department only (22 words; car park, energy centre, kitchen, modular left out), works: PARTIAL: 18 of 61 followed (29.5%); same buyers on random days 17.0% (lift 1.55, 0.75 to 3.22); same buyers in the window before 29.4%; median lead 261 d. Knob: cautious 365: 16/80 = 20.0%, lift 1.76, lead 235, caught 18/374 ; balanced 730: 18/61 = 29.5%, lift 1.55, lead 261, caught 28/374 ; wide 1095: 13/41 = 31.7%, lift undefined, lead 427, caught 37/374.
- Hospital name only, works: DEAD: 76 of 185 followed (41.1%); same buyers on random days 36.6% (lift 1.12, 0.85 to 1.48); same buyers in the window before 41.8%; median lead 180 d. Knob: cautious 365: 76/225 = 33.8%, lift 1.28, lead 138, caught 93/374 ; balanced 730: 76/185 = 41.1%, lift 1.12, lead 180, caught 116/374 ; wide 1095: 48/111 = 43.2%, lift undefined, lead 528.5, caught 129/374.
- Hospital + department, medical equipment (CPV 33): PARTIAL: 5 of 112 followed (4.5%); same buyers on random days 5.2% (lift 0.97, 0.31 to 3.04); same buyers in the window before 5.8%; median lead 188 d. Knob: cautious 365: 4/137 = 2.9%, lift 0.97, lead 179.5, caught 7/349 ; balanced 730: 5/112 = 4.5%, lift 0.97, lead 188, caught 11/349 ; wide 1095: 6/67 = 9.0%, lift undefined, lead 610.5, caught 14/349.
- Hospital + department, design services (CPV 71): DEAD: 7 of 112 followed (6.3%); same buyers on random days 9.9% (lift 0.51, 0.19 to 1.38); same buyers in the window before 14.5%; median lead 360 d. Knob: cautious 365: 4/137 = 2.9%, lift 0.54, lead 35.5, caught 4/376 ; balanced 730: 7/112 = 6.3%, lift 0.51, lead 360, caught 7/376 ; wide 1095: 8/67 = 11.9%, lift undefined, lead 456.5, caught 18/376.

The bench matches the hospital and the department word anywhere in the notice text, where a phrase like "beside the emergency department" is common, so it finds as many matches before the application as after. Our own count below matches the title and the first 3,000 characters of the description only.

**Own count (applications with a full window on both sides inside 2021-01-04 to 2026-11-27).**

| Rule | Tender type | Window | Applications | Followed | Same window before | Median lead |
|---|---|---|---|---|---|---|
| Hospital name only | works | 365 d | 191 | 66 (34.6%) | 72 (37.7%) | dead |
| Hospital name only | works | 730 d | 119 | 59 (49.6%) | 48 (40.3%) | 189 d |
| Hospital name only | medical equipment | 365 d | 191 | 29 (15.2%) | 21 (11.0%) | 75 d |
| Hospital name only | medical equipment | 730 d | 119 | 27 (22.7%) | 26 (21.8%) | dead |
| Hospital name only | design services | 730 d | 119 | 37 (31.1%) | 39 (32.8%) | dead |
| Hospital + department | works | 365 d | 113 | 17 (15.0%) | 10 (8.8%) | 245 d |
| Hospital + department | works | 730 d | 68 | 19 (27.9%) | 7 (10.3%) | 315 d |
| Hospital + clinical department | works | 365 d | 66 | 15 (22.7%) | 10 (15.2%) | 239 d |
| Hospital + clinical department | works | 730 d | 33 | 16 (48.5%) | 7 (21.2%) | 261 d |
| Hospital + department | medical equipment | 730 d | 68 | 4 (5.9%) | 3 (4.4%) | dead |
| Hospital + department | design services | 730 d | 68 | 3 (4.4%) | 9 (13.2%) | design comes first |

**Hand reading.** We read every hospital + department match that came after the application. 29 application and tender pairs are the same project (22 projects; seven were lodged twice). 22 of the 29 tenders came inside 730 days, 7 later (885 to 2,062 days); median lead 377 days. Thrown out: another project at the same hospital that shares a generic word (car park, modular, theatre); the genomics laboratory at one Dublin hospital, where the design-and-build tender (March 2026) came before the application (April 2026). Four of the 29 tenders are fit-out works named as such (an outpatient fit-out 40 days after a change-of-use application; a second outpatient fit-out 668 days after; a theatre fit-out framework 415 days after; the fit-out of an empty floor of a ward block 1,540 days after). Medical equipment tenders naming both the hospital and the department are rare on either side of the application (2 after, 2 before within a year): the health service buys equipment through national frameworks that do not name the building.

**Worked cases.**
- What we saw: application 21/536, received by Cork County Council on 2021-07-29 (public about 2021-08-05), for a single-storey endoscopy unit and a 16-bed stroke rehabilitation extension at Bantry General Hospital (https://planning.agileapplications.ie/corkcoco/application-details/?ref=21/536). What we predicted: a works tender naming Bantry General Hospital and the endoscopy or stroke unit before 2023-08-05. What happened: works tender "Bantry General Hospital, Clinical Capacity Expansion" on 2022-01-11 (https://ted.europa.eu/en/notice/-/detail/13169-2022), 159 days later, five weeks before the council's decision of 2022-02-17.
- What we saw: application 2360530, public about 2023-12-18, for a two-storey extension of the emergency department with an acute medical admissions unit at Mayo University Hospital (http://www.eplanning.ie/MayoCC/AppFileRefDetails/2360530/0). What happened: works tender "Mayo University Hospital, Emergency Department Extension and Medical Admissions Unit" on 2024-08-13 (https://ted.europa.eu/en/notice/-/detail/488026-2024), 239 days later.
- Fit-out: application 3598/24 to Dublin City Council, public about 2024-05-03, change of use of vacant commercial units at Dominick Street Lower to an outpatient centre of the Rotunda Hospital. What happened: works tender "Fitout - Rotunda, Dominick St Lower" on 2026-03-02 (https://ted.europa.eu/en/notice/-/detail/143593-2026), 668 days later.
- Miss: application FW23A/0006 to Fingal County Council, public about 2023-01-23, three-storey extension for radiology and education at the National Orthopaedic Hospital Cappagh (https://planning.agileapplications.ie/fingal/application-details/?ref=FW23A/0006): no works tender naming the hospital and radiology by 2026-11-27.

**By sector.** Construction (works): the only row with a lead. Medical equipment: dead. Design services: come before the application.

**What a supplier does.** A building contractor, a modular-building or clean-room supplier, or a fit-out firm watches the table weekly for hospital names and reads the description: it gives the department, the floor area and the storeys about a year before the works call. A medical equipment supplier gets the room programme (number of theatres, scanner rooms, beds) but no named tender to wait for; the use is account planning, not a tender alert.

**What to tune.** The department word list (clinical words only: fewer signals, higher rate); the window (365 / 730 / 1,095 days); a floor-area threshold; the grant date instead of the received date as trigger (works rarely start before the grant, but the Bantry tender did come before it).

**Who else sees it.** The table is open and nobody needs to register, but a search by applicant finds nothing because the field is blank; the hospital has to be found in the address text. Each council's own planning site shows the same application within days.

**Evidence.** 63 bundles in /bulk3/runs/prompthack-viran/evidence/w4pi-ie-npad-hospital-project-works (29 hits, 13 misses, 20 open); the 29 pairs are in the pairs file. Below the 30 hits asked for a working signal: there are no more true pairs in the list.

## Ireland 3: planning applications on school sites (National Planning Application Database)

**Verdict.** Name of the school plus the kind of project: PARTIAL on the bench. Name of the school alone: PARTIAL. Design services after the application: DEAD. Furniture and equipment after the application: DEAD. On the bench the rule does not beat random days for the same schools: a school that publishes a named works call at all does so in 2023 to 2026, whatever day the count starts from. Against the window before the application the direction is right (see the own count), but the tender list grows every year, so that comparison flatters the signal. What holds is the hand-read set: 60 true pairs with a median lead of about 17 months. Same register and same method as the hospital sites above, on a list four times as long.

**Where it is public.** The open national database of all 31 council planning registers (https://services.arcgis.com/NzlPQPKn5QF9v2US/arcgis/rest/services/IrishPlanningApplications/FeatureServer/0). Each row has the council, the application number, the site address, the description, the received date and a link to the council's own planning file. The applicant field is blank, so the join is the school named in the address or description. The public date is the received date plus 7 days (councils publish a weekly list of received applications); it is an estimate and the bench scores it as 7 days late.

**Signals issued.** 6,523 rows since 2018-07 mention a school or college. Left out: 2,394 with no school name that can be read, 1,023 retention or extension-of-duration applications, 526 whose description does not mention a school use, 525 with residential units, 366 received before 2019, 102 universities, private colleges, pre-schools and other non-schools, 87 declared invalid, 35 former school buildings, 21 names too short, 10 housing. That leaves 1,434 applications, 1,179 of which describe one of six kinds of project (extension or classrooms 992, modular or temporary building 351, roof, windows or solar 258, pitch or court 163, new school building 126, sports hall 86).

**Rule.** If a planning application names a school and a kind of project, expect a works call (CPV 45) from the school board, the education and training board or the Department of Education that names the same school and the same kind of project within 300 characters, 0 to 730 days later. A name shared by several schools (saints' names, Scoil Mhuire) must stand within 120 characters of a town word from the site address.

**Bench cards (whole notice text).**

- Name plus project, works: PARTIAL: 36 of 509 followed (7.1%); same buyers on random days 6.7% (lift 1.05, 0.64 to 1.71); same buyers in the window before 1.3%; median lead 349 d. Knob: cautious 365: 27/678 = 4.0%, lift 1.17, lead 261, caught 50/751 ; balanced 730: 36/509 = 7.1%, lift 1.05, lead 349, caught 81/751 ; wide 1095: 45/384 = 11.7%, lift undefined, lead 706, caught 112/751.
- Name alone, works: PARTIAL: 58 of 615 followed (9.4%); same buyers on random days 7.1% (lift 1.28, 0.85 to 1.91); same buyers in the window before 3.5%; median lead 285.5 d. Knob: cautious 365: 55/810 = 6.8%, lift 1.69, lead 221, caught 98/775 ; balanced 730: 58/615 = 9.4%, lift 1.28, lead 285.5, caught 148/775 ; wide 1095: 63/470 = 13.4%, lift undefined, lead 487, caught 195/775.
- Name plus project, design services: DEAD: 11 of 509 followed (2.2%); same buyers on random days 4.7% (lift 0.55, 0.27 to 1.1); same buyers in the window before 2.1%; median lead 342 d. Knob: cautious 365: 7/678 = 1.0%, lift 0.57, lead 196, caught 24/649 ; balanced 730: 11/509 = 2.2%, lift 0.55, lead 342, caught 39/649 ; wide 1095: 19/384 = 5.0%, lift undefined, lead 580, caught 53/649.
- Name alone, furniture and equipment (CPV 39, 30, 32, 37, 38): DEAD: 9 of 615 followed (1.5%); same buyers on random days 1.1% (lift 1.44, 0.51 to 4.09); same buyers in the window before 0.7%; median lead 430 d. Knob: cautious 365: 7/810 = 0.9%, lift 1.12, lead 299, caught 12/725 ; balanced 730: 9/615 = 1.5%, lift 1.44, lead 430, caught 17/725 ; wide 1095: 9/470 = 1.9%, lift undefined, lead 784, caught 33/725.

**Own count (title, first 3,000 characters of the description and buyer name; both windows inside the tender list).**

| Rule | Window | Applications | Works call after | Works call in the same window before | Median lead |
|---|---|---|---|---|---|
| Name alone | 365 d | 641 | 47 (7.3%) | 20 | 228 d |
| Name alone | 730 d | 282 | 36 (12.8%) | 10 | 286.5 d |
| Name plus project | 365 d | 545 | 21 (3.9%) | 10 | 270 d |
| Name plus project | 730 d | 239 | 23 (9.6%) | 4 | 361 d |
| Name plus project, extension, new building or hall only | 730 d | 212 | 19 (9.0%) | 4 | 379 d |
| Name plus project, applications from 2024 only | 365 d | 276 | 14 | 5 | 254.5 d |

- **Design services (CPV 71), name plus project:** 365 days 3 after against 2 before; 730 days 6 against 5. No lead, as for hospitals: the design team is hired before the application.
- **Furniture and equipment, name alone:** 365 days 7 after against 4 before; 730 days 3 against 1. With the project word: none. Schools do not tender fit-out by name.
- **Caution on the "before" column:** the list of Irish education works calls grows every year (41 in 2021, 57, 144, 202, 232, 281 in 2026), so a window after any date holds more calls than the window before it. The 2024-only row compares windows of similar density (14 against 5).

**Hand reading.** 133 applications have an automatic name-plus-project works match after the application. All were read. 60 pairs (56 different tenders) are the same school and the same project and are in the pairs file; the rest are another school with the same name, unrelated works at the same school (roof repair, emergency works, solar panels on six schools) or could not be confirmed and were left out. Of the 60 pairs, 40 fall inside 730 days and 20 are later (up to 1,621 days); median lead 507.5 days for all 60 and 384.5 days for the 40; 19 inside one year; none under 30 days.

**Worked cases.**

1. **Rush National School (Fingal).** Saw: application F21A/0261, public about 2021-05-14, amending the approved new two-storey school (https://planning.agileapplications.ie/fingal/application-details/?ref=F21A/0261). Predicted: the works call for the new school building by 2023-05. Happened: main contract call 2021-08-24, TED 428008-2021 (https://ted.europa.eu/en/notice/-/detail/428008-2021), 102 days later.
2. **Ballymahon Vocational School (Longford).** Saw: application 21256, public about 2021-09-08, for a single-storey extension with new toilets (http://www.eplanning.ie/LongfordCC/AppFileRefDetails/21256/0). Happened: Longford and Westmeath Education and Training Board works call 2022-02-25, TED 100148-2022 (https://ted.europa.eu/en/notice/-/detail/100148-2022), 170 days later; the tender title repeats the application's wording.
3. **Coláiste Dún an Rí, Kingscourt (Cavan).** Saw: application 2460211, public about 2024-05-24, for a two-to-four-storey extension (http://www.eplanning.ie/CavanCC/AppFileRefDetails/2460211/0). Happened: Cavan and Monaghan Education and Training Board works call 2025-02-18, TED 107936-2025 (https://ted.europa.eu/en/notice/-/detail/107936-2025), 270 days later.
4. **Misses.** 15 bundled: extension applications of 2021 to 2023 with no works call naming the school by 2026-11-27 (small jobs are let by the school board without a published call, or the project waits for department funding).

**What a supplier does.** A building contractor or a modular-classroom supplier reads the weekly planning lists for a school name plus "extension", "classroom", "special educational needs" or "new school". About one in ten such applications is followed by a published works call for that project within two years, typically 6 to 18 months later, and most of these calls are small.

**What to tune.** The window (many calls come in year three: 20 of 60 pairs). The project words (extension and new building carry it; roof, pitch and modular add noise). The floor-area field, to drop single-room jobs that are never tendered publicly. The tender side: school boards publish small works on the national portal only since 2023.

**Who else sees it.** Everyone: the registers are free and each council publishes a weekly list. Another lane scores the Department of Education's own building-programme stage list (card w4-asset-age-ie-school-stage-2b), which is the earlier and more complete signal for large school projects; the planning application adds the small extensions that list does not carry.

**Evidence.** `/bulk3/runs/prompthack-viran/evidence/w4pi-ie-npad-school-project-works`: 90 bundles, all valid: 60 hits (40 within 730 days, 20 late and marked as misses on the card), 15 misses, 15 open predictions. Signal file in each bundle is the register record fetched on 2026-11-28; tender file is the TED notice.

## France: building permits of public bodies (Sitadel) and environmental authority decisions; Austria: EIA database; Belgium (Flanders): EIA register

Written 28 Nov 2026. All numbers are counts from files in /bulk2/runs/prompthack-viran/work/w4-permits-infra/fr/ (scripts in scripts/, results in study_A.json, study_strict.json, cards in hackathon/lab/cards/w4).

### In one paragraph
France publishes every granted building permit, with the applicant's registration number (SIREN) when the applicant is a legal person, in one open file renewed every month (Sitadel). We took every permit of a public body for a public building (12,335 permits, 2022 to Sept 2025). We looked for the works tender and the fit-out tender of the same body in all French works and supply calls (BOAMP 2021 to 2026: 146,890 works calls and 108,913 supply calls, plus TED). Result: **the permit is not a leading signal for the works tender. It is a coincident one.** The works call sits symmetrically around the day the permit becomes public: as many calls come in the six months before as in the six months after. The strict rule passes the bench (PROVEN, lift 1.92 over random days) because the bench compares with random days; against the year just before the signal it shows no gain (23% after, 22% before). For fit-out (furniture, teaching, medical equipment) there is no measurable rise at all, although single cases are real and have long leads (median 425 days in our 19 checked pairs).

### Where the signal is public
- File: "Liste des autorisations d'urbanisme créant des locaux non résidentiels", SDES (statistics office of the ecology ministry). Page: https://www.statistiques.developpement-durable.gouv.fr/catalogue?page=datafile&datafileRid=f8f0700f-806c-40a7-83b1-f21cf507e7c4 . Licence Ouverte. 802,474 rows since 2013, CSV 375 MB.
- API, one row per call, no key: https://data.statistiques.developpement-durable.gouv.fr/dido/api/v1/datafiles/f8f0700f-806c-40a7-83b1-f21cf507e7c4/json?NUM_DAU=eq:00932423A0007
- Per permit: number, grant date, month it entered the file (DPC_AUT), site-opening date and month (DATE_REELLE_DOC, DPC_DOC), applicant name, SIREN/SIRET and legal category, commune, street, floor area by use, kind of public service (transport, education, health, social, special works, culture), new build or extension.
- When is a row public? The SDES dictionary says a permit taken into Sitadel in month M is released at the end of month M+1. The API confirms the calendar: the release covering to 31 Oct 2026 was published 27 Nov 2026, the one before on 28 Oct 2026. We date each signal at the LAST day of month M+1 (latest possible day). That is a median 50 days after the real grant date; 90% within 146 days. The page has existed since at least June 2021 (Wayback capture 20210601150923).
- Only granted permits are in the file. The earlier step (application filed) is posted at the town hall only; there is no national list. This is the main weakness.

### Tender side built for this
- lab/corpus_extra/w4pi-fr-boamp-works.jsonl: every BOAMP works call (first version), 1 Jan 2021 to 27 Nov 2026: 146,890. lab/corpus_extra/w4pi-fr-boamp-supplies.jsonl: every BOAMP supply call, same period: 108,913. Both complete for BOAMP.
- The buyer's SIRET is read from the notice itself in 86% to 95% of works calls from 2022 on (10% in 2021; raised to 72% by exact buyer name + postcode). First 9 digits = SIREN = the join key to the permit.
- Limit that matters: BOAMP is not all French tenders. Between 90,000 EUR and the EU threshold a buyer may publish in BOAMP or in a local legal-notice paper. For communes under 2,000 inhabitants, only 192 of 2,012 permits (9.5%) are followed by ANY works call of that commune in BOAMP or TED within a year.

### Signal 1: permit, then the works call (same body). Verdict: DEAD (card w4pi-fr-permit-works)
Rule: if a public body is granted a building permit with at least 300 m2 of public-service floor area, expect a building works call from the same body (same SIREN) within 365 days.
- Bench card: 12,335 signals in the file, 5,955 scoreable; followed 73% (4,372); same bodies on random days 69%; lift 1.06 (1.04 to 1.09); matched bodies without signal 62%; the year just before the signal 76%; median lead 33 days. Knob: 1,000 m2 82% (1,952 of 2,393), lift 1.06; 100 m2 70% (7,317 of 10,498), lift 1.05. Fails the two baseline tests and the cut-date test (75% before, 70% after).
- Our own count with building-works calls only and a mirror window: 4,696 of 9,481 (49.5%) in the 365 days after; 4,970 (52.4%) in the 365 days before. Median lead 45 days.
- Tender already out: with the call matched by the permit's street name (2,037 permits), the nearest call was at or before the signal for 1,165 and after it for 872; median 21 days BEFORE the signal. Measured from the real grant date: median 11 days after, middle half from 74 days before to 128 days after.
- By applicant (365 days, after against before): communes 37.9% against 41.4% (n=5,829); communes under 2,000 inhabitants 9.5% against 12.0% (n=2,012); 2,000 to 10,000: 34.3% against 39.5% (n=2,164); inter-municipal bodies 62.8% against 64.3% (n=1,343); departments 92.7% against 97.5% (n=519); regions 94.6% against 98.0% (n=202); hospitals 53.8% against 50.9% (n=403); care and social bodies 38.4% against 29.5% (n=112); universities 72.9% against 83.9% (n=118).
- By sector of the building: health 43.5% against 44.5% (n=930); education 57.6% against 62.0% (n=2,157); culture and sport 45.6% against 48.4% (n=2,702); social 43.1% against 45.8% (n=1,862); special works (fire stations, depots, plants) 54.4% against 56.9% (n=1,291); transport 73.6% against 76.1% (n=159). Only hospitals and care homes are above 1, on small counts.

### Signal 2: permit outside the owner's seat town, then a works call naming that town and the kind of building. Verdict: PROVEN on the card (w4pi-fr-permit-site-works); read it as "project is in its tender phase now", not as advance notice
Rule: if a public body other than the commune itself (department, region, inter-municipal body, hospital, fire service, state) is granted a permit in a named commune, expect a building works call from the same body naming that commune and the kind of building within 365 days. Join: registration number + named place + named kind of building.
- Bench card: 2,890 signals, 1,645 scoreable at 300 m2; followed 23% (382; 21% to 25%); same bodies on random days 12%; lift 1.92 (1.64 to 2.25); matched bodies without the signal 0.1%; median lead 85.5 days (middle half 35 to 173); 77% at least 30 days ahead; holds after the cut date (23% of 1,196 before, 23% of 449 after); catches 857 of 35,226 tenders in scope (2.4%). Knob: 1,000 m2 29% (211 of 724), lift 1.91; 100 m2 19% (550 of 2,827), lift 1.88.
- The caveat, on the card itself: the same bodies in the year just BEFORE the signal: 22%. Our own count: 390 of 2,158 after (18.1%), 422 before (19.6%); 168 of the 390 already had a matching call out in the year before (other lots of the same project).
- The shape, share of permits with such a call per half-year around the day the permit is public: 5.7%, 4.6%, 7.3%, 14.8% before; **13.5%** in the first half-year after, then 7.9%, 6.2%, 4.5%, 2.3%. A quiet half-year is about 5%.
- By sector (after against before, 365 days): health 46 against 39 of 249; education 165 against 175 of 591; culture and sport 59 against 71 of 318; social 38 against 54 of 434; special works 77 against 76 of 517; transport 13 against 18 of 86. By owner: regions 54 against 42 of 183; departments 88 against 97 of 412; inter-municipal 130 against 160 of 747.
- Hand check: 75 automatic matches read (cases with no call out before the signal): 58 are the works of the permitted building (77%). The 17 failures are maintenance jobs at the same site (fire-alarm replacement, roof repair, outdoor works).

### Signal 3: permit, then the fit-out supply call naming the same town and kind of building. Verdict: DEAD (card w4pi-fr-permit-site-fitout)
Rule: same permits as signal 2; expect a supply call (furniture, medical, laboratory, sports, IT, audio-visual: CPV 39, 33, 38, 37, 30, 32) from the same body naming the commune and the kind of building 120 to 900 days later.
- Bench card: 962 scoreable, 68 followed (7.1%), lift 0.87, median lead 410 days, catches 0.8% of such tenders.
- Our own count: flat at about 1% of permits per half-year from two years before to three years after. 120 to 540 days after: 27 of 1,561; mirror before: 29.
- Likely reason (not measured): fit-out is mostly bought through standing framework agreements and central buyers, without a call naming the building.
- Hand check: 44 automatic matches read, 22 are the fit-out of the permitted building; 19 saved as pairs, median lead 425 days. Anchoring on the site-opening record (DPC_DOC) gives the same flat line.

### Worked cases
1. **New lycée at Saint-Philbert-de-Grand-Lieu (Région des Pays de la Loire, 18,319 m2).** Saw: permit 04418822B1056, granted 20 Jul 2023, public by 31 Aug 2023. https://data.statistiques.developpement-durable.gouv.fr/dido/api/v1/datafiles/f8f0700f-806c-40a7-83b1-f21cf507e7c4/json?NUM_DAU=eq:04418822B1056 . Predicted: a works call and later equipment calls naming the lycée. Happened: the main works call was ALREADY OUT (BOAMP 23-28217, 3 Mar 2023, 181 days before the permit was public). After the signal came re-tendered works lots and the teaching-equipment tender: BOAMP 26-3071, 13 Jan 2026, 866 days after the signal. https://www.boamp.fr/pages/avis/?q=idweb:%2226-3071%22 . One lot was relaunched on 5 Apr 2026. Bundle W4PI-FR-F003.
2. **Fire station at Varilhes (Département de l'Ariège, 651 m2).** Saw: permit 00932423A0007, granted 5 Oct 2023, public by 30 Nov 2023. https://data.statistiques.developpement-durable.gouv.fr/dido/api/v1/datafiles/f8f0700f-806c-40a7-83b1-f21cf507e7c4/json?NUM_DAU=eq:00932423A0007 . Predicted: a works call from the department naming Varilhes within a year. Happened: "Construction d'une caserne de pompiers à Varilhes, 14 lots", BOAMP 24-26843, 5 Mar 2024, 96 days later. https://www.boamp.fr/pages/avis/?q=idweb:%2224-26843%22 . The file later shows the site opened on 2 Sep 2024. Bundle W4PI-FR-W002.
3. **New school at Mommenheim (Communauté d'agglomération de Haguenau, 2,491 m2).** Saw: permit 06730122R0002, granted 16 Aug 2022, public by 30 Sep 2022. https://data.statistiques.developpement-durable.gouv.fr/dido/api/v1/datafiles/f8f0700f-806c-40a7-83b1-f21cf507e7c4/json?NUM_DAU=eq:06730122R0002 . Predicted: a fit-out call naming Mommenheim. Happened: furniture and equipment call for the new school, BOAMP 24-50045, 26 Apr 2024, 574 days later. https://www.boamp.fr/pages/avis/?q=idweb:%2224-50045%22 . Bundle W4PI-FR-F004.

### What a supplier does with it
- Works contractors: little as a forecast; half the time the call is already out. As a check-list it works: a department or region permit in a named town with no call seen yet means the call is due within about six months (13.5% per half-year against 5% normally), and re-tendered lots keep coming for two years.
- Fit-out suppliers (school and library furniture, kitchens, sports, teaching and medical equipment): the permit gives the building, its size, its owner's registration number and later the site-opening date. It is a lead list for sales calls 1 to 2.5 years ahead, not a tender forecast.
- For Viran: the file is the only national list of public building projects of small communes, whose tenders mostly never reach BOAMP or TED. Fresh permits (public since Sept 2026, hospitals first) are listed in NOTES.md as live leads.

### What to tune
Floor area (the knob in the bench files), owner type (regions and hospitals are the only groups above 1 against the mirror window), and the window (180 days holds most of the after-signal works calls). None turns the signal into a leading one. The filing date would; it is not published nationally with day precision.

### Who else can already see it
Everyone: open licence, monthly, with an API. The join by SIREN to tenders is the part that is not off the shelf.

### What failed or was dropped
- "Same body, any works call" for big owners: departments, regions and towns over 50,000 publish building works calls in 89% to 98% of all years, so the rule is true and empty.
- projets-environnement.gouv.fr (national impact-study portal): open API (6,515 projects, Licence Ouverte), consultation dates for 3,651 projects, but the project-owner field is empty in all 6,515 rows and the commune is given for 2,204 only. Not measured. Ae and MRAe opinions were not reached.
- Housing permits file and "permis d'aménager": not used.
- Bundles: 75 written and validated (36 works hits, 19 fit-out hits, 20 misses) in /bulk3/runs/prompthack-viran/evidence/w4pi-fr-permit-site-works/ and /bulk3/runs/prompthack-viran/evidence/w4pi-fr-permit-site-fitout/. Tender documents are the BOAMP API record without the contact block, so the buyer's SIRET is stated in the bundle note, not highlighted.

#### France, round 2: the earlier steps (screening decisions, environmental authority opinions, fit-out by hand)

**Question.** Round 1 found that the granted building permit comes at the same time as the works call (nearest call: median 21 days before the permit is public). Round 2 tests the steps that come earlier and are publicly listed.

**A. Screening decisions ("examen au cas par cas")**

*What it is.* Before a permit, a project above certain sizes must ask the regional authority whether it needs an impact study. The form and the decision are published.

*Where the lists are.* Three regions publish an open list with the applicant's name:
- Pays de la Loire, 2021 to June 2026
- Île-de-France, 2021 to mid-2024
- Bourgogne-Franche-Comté, 2021 to 2025

Normandie publishes opinions with the owner. Other regions (Bretagne, Auvergne-Rhône-Alpes, Nouvelle-Aquitaine, PACA) and the national portal (12,435 files since December 2024, exact public day) have no owner field; the owner is only in the attached form.

*Events.* 11,061 raw rows gave 782 events of public bodies found by registration number (478 bodies), 11 Jan 2021 to 26 Jun 2026:

| List | Events |
|---|---|
| Pays de la Loire screening | 333 |
| Île-de-France screening | 172 |
| Bourgogne-Franche-Comté screening | 128 |
| Normandie opinions | 79 |
| Île-de-France opinions | 61 |
| Bourgogne-Franche-Comté opinions | 9 |

By owner type: commune 344, intercommunal body 218, département 71, public developer 37, syndicate 23, network operator 23, social housing 19, hospital 10, region 6, State 5, other 26.

*Rule.* Same registration number, the works call names the kind of works in the title (15 word families), and it names the commune when the owner is not the commune itself. Tender corpus: 146,890 BOAMP works calls from 1 Jan 2021 to 27 Nov 2026, plus TED France.

*Mirror test (year after against year before, all events with both windows inside the corpus).*

| Rule | n | After | Before | Median lead |
|---|---|---|---|---|
| Strict, 365 days | 400 | 66 (16.5%) | 49 (12.2%) | 109 d |
| Strict, 180 days | 517 | 52 (10.1%) | 41 (7.9%) | 58.5 d |
| Body + commune named, 365 days | 400 | 149 (37.2%) | 133 (33.2%) | 71 d |
| Any works call of the body, 365 days | 400 | 252 (63.0%) | 246 (61.5%) | 28 d |

- Under the strict 365-day rule the ratio is 1.35: 39 events had a call only after, 22 only before (p about 0.03).
- Screening decisions alone: 52 (16.0%) after against 39 (12.0%) before of 324, median lead 98 days.

*Timeline.* For a fixed panel of 365 events dated Jan 2023 to Jun 2025, the share with a strict call per half-year was:

| Half-year from the decision | −720 | −540 | −360 | −180 | 0 | +180 | +360 |
|---|---|---|---|---|---|---|---|
| Strict call | 5.8% | 6.6% | 6.0% | 8.5% | 11.2% | 9.6% | 9.0% |
| Any works call | 49.0% | 51.5% | 53.4% | 53.7% | 61.4% | 57.0% | 53.4% |

The level roughly doubles and stays up, but the rise starts in the half-year before the decision.

*Position in the project.* The nearest strict call lies a median 41 days after the decision (quartiles −49 and +245.5; 125 after, 74 before). For the granted permit in round 1 it was 21 days before. Screening therefore sits about two months earlier than the permit.

*Receipt date.* In Île-de-France the file is received a median 35 days before the decision (quartiles 33 to 37, n=781). The form goes online on receipt, so dating by receipt would add about 35 days of lead.

*By region (strict, 365 days).*

| Region | n | After | Before |
|---|---|---|---|
| Pays de la Loire | 203 | 35 | 29 |
| Île-de-France | 84 | 16 | 9 |
| Bourgogne-Franche-Comté | 65 | 5 | 5 |
| Normandie (opinions) | 48 | 10 | 6 |

*By owner (strict, 365 days).*

| Owner | n | After | Before |
|---|---|---|---|
| Commune | 193 | 31 | 24 |
| Intercommunal body | 115 | 24 | 20 |
| Département | 26 | 3 | 3 |
| Public developer | 13 | 4 | 1 |
| Syndicate | 13 | 3 | 0 |

Intercommunal bodies have the longest median lead, 150.5 days. Hospitals, social housing, network operators and State bodies had no strict call after the decision.

*By kind of works (strict, 365 days).*

| Kind | n | After | Before |
|---|---|---|---|
| Port | 15 | 8 | 3 |
| Sewage | 12 | 3 | 1 |
| Sport | 47 | 19 | 17 |
| Zone | 120 | 15 | 12 |
| Building | 30 | 9 | 8 |
| Road | 34 | 6 | 5 |
| Water | 25 | 5 | 4 |
| River | 24 | 6 | 7 |

Ports and sewage plants carry the signal; zones and sports grounds are noise.

*Bench card `w4pi-fr-screening-works`: PARTIAL.*
- 390 events, 239 scoreable; a matching tender followed 35% (83 of 239, interval 29% to 41%).
- Same organisations on random days: 23%, lift 1.50 (interval 1.12 to 1.99). The card needs the lower end above 1.2; this is the only failed check.
- Matched organisations without the signal: 9.9%, lift 3.46 (2.28 to 5.25).
- Same length of time just before the signal: 28%.
- Median lead 83 days (middle half 41 to 213); 83% of hits at least 30 days ahead; 3 hits inside 7 days.
- Caught 307 of 10,942 tenders in scope (2.8%). Viran dataset: 14 in scope, 0 caught.
- Out of time (cut 19 Feb 2024): 35% of 167 before, 33% of 72 after. Holds.
- Knob:

| Setting | Predictions | Came true | Lift |
|---|---|---|---|
| Cautious (named structure only) | 183 | 37% | 1.48 |
| Balanced | 239 | 35% | 1.50 |
| Wide | 330 | 28% | 1.47 |

*Caveat on the card's hit rate.* The card matches buyers by name as well as by registration number, and its 35% is about twice my number-only count (16%). Part of that is real: calls without a registration number. Part is noise: 16 of 390 events carry generic aliases such as "COMMUNE" or "MAIRIE", and 2 of the 5 examples printed on the card are calls of another body with a generic name. The random-days baseline uses the same matching, so the lift is less affected than the hit rate. The conservative figures are the mirror test above.

*Control card `w4pi-fr-screening-any-works`: DEAD.* 330 scoreable, 71% followed by any works call, against 69% on random days (lift 1.03, interval 0.93 to 1.14), median lead 23.5 days. These bodies tender works all the time; only the named-object rule carries anything.

*Hand reading.* About half of the automatic strict matches are true by reading. 30 true pairs are bundled: median lead 124.5 days, range 12 to 343. 10 misses are bundled.

*Open predictions.* 23 open bundles: Pays de la Loire decisions of 5 Dec 2025 to 10 Jun 2026 with no strict call yet. Example: Département de la Sarthe, overtaking lane and roundabout at Saint-Mars-la-Brière, decision 10 Jun 2026, window closes 10 Jun 2027. Six other recent decisions already had a strict call and are not listed as open.

*Side finding.* Screening decisions and opinions on a ZAC (development zone) are followed by a concession call for the developer, not a works call. Two were read by hand: 250 and 99 days later.

**B. Environmental authority opinions on projects**

*Regional opinions (Île-de-France, Normandie, Bourgogne-Franche-Comté).*
- Mirror test, strict, 365 days: 14 (18.4%) after against 10 (13.2%) before of 76; median lead 113.5 days.
- Card `w4pi-fr-ae-opinion-works`: PARTIAL. 89 events, 39 scoreable, hit 31% (12 of 39). Random days 30%, lift 1.01 (0.53 to 1.94). Matched organisations 12%, lift 2.36 (0.94 to 5.90). Median lead 47 days. Caught 115 of 3,702 (3.1%).
- Too few events to tell, and no sign of an edge over the same bodies on random days.
- Normandie "owners" include the State service that instructs solar permits; that is noise.
- 5 hits and 10 misses are bundled. Example: CA Lisieux Normandie, aquatic centre at Saint-Pierre-en-Auge, opinion 1 Apr 2022, works call BOAMP 22-75364 on 26 May 2022, 55 days.

*National authority (Ae, IGEDD).*
- 616 items listed 2022 to 2026: 420 opinions on projects (414 dated), 196 on plans dropped.
- The owner is not in the list. It was read from the opinion text for 307 and resolved to a registration number for 82 (39 bodies). The grid operator has 14, the rail network 11, a Paris-region State developer 5. State road services were mostly not resolved.
- Mirror test, 365 days, n=55: strict (kind of works + place word) 11 after against 11 before (6 both), median lead 91 days; any works call 51 against 52.
- Card `w4pi-fr-ae-national-works`: PARTIAL. 69 events, 43 scoreable, hit 35% (15 of 43). Random days 27%, lift 1.29 (0.69 to 2.40). Same time just before 37%. Median lead 113 days. Fails "complete signal list", "hit rate" and "beats random days".
- Reading: flat. Many opinions are the 2nd or 3rd on a project whose works are already tendered. Examples: the RN7 Orange deviation had calls 42 and 28 days before the opinion; the Maubeuge bypass 207 days before; Fort d'Aubervilliers 216 and 142 days before.
- True later calls exist but are slow. Rennes Métropole, removal of level crossing 4 at Saint-Grégoire: opinion 21 Sep 2023, works call BOAMP 25-16340 about 510 days later. RN 147 north of Limoges: 207 and 529 days later.

**C. Fit-out after a recorded site opening: hospitals/care and lycées/universities, by hand**

*Sample.* 208 past permits of 1,000 m2 and more with a site opening recorded between mid-2021 and Nov 2024: care 132, lycée 48, university 28.

*Automatic candidates.* A supply call of the same body naming the place or building within 900 days after the site opening was found for 70 permits (34%). The same test over the 900 days before the permit gave 51 (25%).

| Type | Permits with a candidate after | Candidate calls | Permits with a candidate before |
|---|---|---|---|
| Care | 42 | 196 | 33 |
| Lycée | 13 | 23 | 5 |
| University | 15 | 48 | 13 |

*By hand.* 9 clear named equipment calls and 9 plausible, so 18 of 208 (8.7%).

Clear:
- CHRU Tours, new Trousseau hospital: sterilisation washers and autoclaves, BOAMP 26-66847, 7 Jul 2026.
- CCAS Pontivy, care home: furniture and beds, BOAMP 26-99447, 15 Oct 2026.
- Région PACA, Cité scolaire internationale Marseille: first equipment, TED 60373-2024 (two permits).
- Région Bretagne, lycée at Douarnenez: BOAMP 25-9558.
- Région Centre-Val de Loire, agricultural lycée at Fondettes: TED 399446-2024.
- Région Auvergne-Rhône-Alpes, lycée at Saint-Romain-en-Gal: temporary kitchen, BOAMP 23-78110.
- Université Clermont Auvergne, Learning Centre: furniture, BOAMP 23-3524.
- Université de Toulon, IUT: first furniture, BOAMP 23-74353.

Plausible:
- Caen odontology furniture, BOAMP 23-66489.
- Dijon regulation centre furniture, BOAMP 25-66189.
- Creil sterilisation, BOAMP 24-92112.
- Cayenne hospital building, TED 525407-2024.
- Quinze-Vingts operating block, BOAMP 24-68514.
- Amiens dental centre, BOAMP 25-14444.
- Orléans simulation centre, BOAMP 23-38051.
- Bordeaux Sciences Agro technology hall, BOAMP 23-24810.
- Lille cytometers, BOAMP 23-52868.

*Reading.* Medical or lab equipment is about 7 of the 18, with 1 clear. Fit-out of new hospital and school buildings is mostly bought through frameworks and purchasing centres without naming the building. The named calls are sterilisation, dental, and "premier équipement" furniture bought by regions for new lycées. The round-1 verdict stands: fit-out is DEAD as a general signal.

*Open leads for the site.*
- 74 open fit-out bundles: site opening recorded in 2026, 2,000 m2 and more, no named supply call yet. They sit under a DEAD signal and are labelled leads, not forecasts.
- 48 open works bundles: 2026 permits of care, lycée and university bodies outside their seat town, granted since 1 Nov 2025, no works call naming the site. They sit under the round-1 signal `w4pi-fr-permit-site-works`.

**What a supplier can use**
- A daily watch on screening decisions for ports, sewage plants, aquatic centres and other named structures of communes and intercommunal bodies. Expect a named works call in about one case in six to one in three within a year, typically 3 to 4 months after the decision; add a month if the receipt date is used.
- Do not use: any-works-call rules, national Ae opinions, or building-level fit-out predictions for hospitals.

**Limits**
- Three regions only for screening.
- Decision dates are the signing day, scored 7 days late.
- BOAMP does not hold all below-threshold calls.
- Name-to-number matching made a few wrong-body matches; these were removed by hand from the bundles but not from the bench files.
- The screening card's lift interval (1.12 to 1.99) cannot separate "works" from "does not" at this volume.

**Next steps**
1. Parse the owner from the national portal's form attachments. That gives all regions with an exact public day and about four times the events, and two scoreable years from December 2026.
2. Date by receipt of the file, not the decision.
3. Drop generic aliases and rerun the screening card.
4. Test ZAC decisions against concession notices.
5. For the national Ae, keep only the first opinion per project and add a name table for State road services.
6. Check the 23 open screening leads in June 2027.

### Austria: EIA database of the Umweltbundesamt (round 3)

**Question.** Does a dated step in the Austrian environmental impact procedure of a public body announce that body's works tender?

**Result.** Not as a general signal: all three cards are PARTIAL. It does work for federal rail projects, and the first public notice is a better trigger than the decision.

**Source.** The UVP-Datenbank of the Umweltbundesamt (https://secure.umweltbundesamt.at/uvpdb/public) lists 672 approval procedures with applicant, project type, authority and dated steps. It has no API. I crawled it completely, one request at a time, 1.2 seconds apart. Each record has a deep link (https://secure.umweltbundesamt.at/uvpdb/?servicehandler=vorhabenInfo&v2id=N) that returns title, type, status, communes and summary, but not the step dates. The step dates were read in the detail view on 28 Nov 2026 and are listed in each bundle (date_on_page false).

**Signals.** 284 records have a public body or public company as applicant (44 body groups, 290 record-body events). Steps dated 2019 to 2026:
- Application: 81 events (72 in the bench file). This is the filing day, not a public day, so it is scored 151 days late.
- First public notice (Kundmachung): 36 events (31). This is a public day.
- Decision: 72 events (62). The decision is laid open a median 7 days later, so it is scored 19 days late.

**Tender side.** 71,377 Austrian notices in the lab corpus, 2021-01-04 to 2026-11-27, almost all TED. A match is a works call from the same body group that names two distinctive project words from different word families within 730 days.

**Benchmark cards (one call, automatic two-word rule).**

| Signal | Verdict | Scored n | Hit rate (95% interval) | Random-days baseline | Same window before | Lift over random days | Median lead |
|---|---|---|---|---|---|---|---|
| w4pi-at-uvp-application | PARTIAL | 38 | 18%, 7 of 38 (9.2% to 33%) | 11% | 8.7% | 1.40 (0.42 to 4.64) | 352 d |
| w4pi-at-uvp-display | PARTIAL | 14 | 50%, 7 of 14 (27% to 73%) | 28% | 12% | 1.59 (0.59 to 4.26) | 206 d |
| w4pi-at-uvp-decision | PARTIAL | 31 | 35%, 11 of 31 (21% to 53%) | 38% | 21% | 1.21 (0.63 to 2.33) | 274 d |

- Application fails on the hit-rate lower end (must reach 10%) and on lift.
- Display fails on too few signals (14, need 30) and on lift.
- Decision fails on lift over random days.
- Share of the bodies' works calls caught: 0.9%, 0.7% and 1.2% of about 2,600.
- Shorter windows do not rescue it: decision at 365 days is 18% (7 of 38) with lift 1.32; display at 365 days is 26% (5 of 19) with lift 1.49; application at 365 days is 8% (4 of 50) with lift 0.94.

**Hand reading.** I read every automatic match. Of 103 automatic works-call pairs (25 events), 64 pairs (20 events) are the same project. The other 39 are not confirmed as the same project, typically a neighbouring section (S10 Nord A against B, Nordbahn north against south) or station works in a commune on the line.

I then ran a one-word search over the same bodies' works calls and read the results. It found true calls the two-word rule had missed for 8 events (16 pairs), 6 of them projects with no two-word match at all. Typical titles name one project word only, for example "Ebenfurth; Errichtung Schleife, Bau" or "Bludenz; Adaptierung Ausfahrt Richtung Arlberg". These pairs are in my counts and bundles, flagged as such, and are not on the cards.

**Own count (closed windows fully inside the corpus).**

| Step | n | Works call followed | Rate (95% interval) | Median lead | Leads (days) |
|---|---|---|---|---|---|
| Application | 39 | 8 | 21% (10.8% to 35.5%) | 506 | 66, 203, 256, 503, 508, 565, 567, 706 |
| First public notice | 14 | 9 | 64% (38.8% to 83.7%) | 271 | 172, 172, 198, 206, 271, 425, 470, 492, 629 |
| Decision | 31 | 14 | 45% (29.2% to 62.2%) | 276 | 43 to 709 |

All events in the bench files:
- Application (72): 11 hits, 31 misses, 10 with the window partly before the corpus, 19 open, 1 tendered before.
- First public notice (31): 12 hits, 5 misses, 5 partly before the corpus, 7 open, 2 tendered before.
- Decision (62): 17 hits, 17 misses, 9 partly before the corpus, 16 open, 3 tendered before.

**Mirror count (same window before against after, both inside the corpus, hand-confirmed).**

| Step | 365 d: n | after | before | 730 d: n | after | before |
|---|---|---|---|---|---|---|
| Application | 48 | 3 | 1 | 24 | 3 | 0 |
| First public notice | 15 | 3 | 2 | 8 | 5 | 1 |
| Decision | 38 | 6 | 5 | 22 | 8 | 3 |

With the automatic rule alone the 730-day counts are 4 after against 2 before (application), 4 against 1 (display) and 6 against 3 (decision). The direction is right, but the numbers are too small to carry a lift.

**Breakdown, decision step, closed windows.**
- By body: federal rail 8 of 10, energy companies 3 of 12, federal roads 1 of 3, city utilities 0 of 2, grid 1 of 1, other 1 of 1, Land 0 of 1, commune 0 of 1.
- By project type: rail lines 8 of 10, energy 1 of 8, infrastructure 2 of 5, water 2 of 4, federal roads 1 of 2, waste 0 of 1, other plant 0 of 1.

**Breakdown, application step, closed windows.**
- By body: federal rail 4 of 8, energy companies 2 of 22.
- By project type: rail lines 4 of 8, energy 0 of 14, infrastructure 3 of 8, water 1 of 5.

**Breakdown, first public notice, closed windows.** Rail 6 of 8, hydro 3 of 5.

**What the data says.**
- The signal is carried by ÖBB-Infrastruktur. Wind farms and other energy projects, the largest group of records, almost never show a matching works call on TED. I did not establish why. One wind-farm works call was found (Energie Steiermark, Freiländeralm 2, 388 days after the decision), so it is not a blanket absence.
- The decision is often not the first tender moment. In 6 of 31 closed decision cases a works call was already out before it (78 to 347 days before for hydro, rail and a power line). The first public notice is the better trigger, but only about 5 public-body records a year carry one.
- The procedure is slow: application to first public notice takes a median 393 days (n 89), application to decision a median 593 days (n 175).

**Best cases.**
- ÖBB-Infrastruktur, Pyhrnbahn Hinterstoder – Pießling-Vorderstoder (https://secure.umweltbundesamt.at/uvpdb/?servicehandler=vorhabenInfo&v2id=565): application 2022-11-02, first public notice 2023-08-28, decision 2024-03-28. The works call TED 753594-2024 came on 2024-12-10 (https://ted.europa.eu/en/notice/-/detail/753594-2024), 257 days after the decision and 470 after the notice.
- VERBUND, raising of the Limberg dam (https://secure.umweltbundesamt.at/uvpdb/?servicehandler=vorhabenInfo&v2id=548): application 2021-04-20, first public notice 2023-03-22, decision 2023-06-05. The works call TED 603102-2023 came on 2023-10-06 (https://ted.europa.eu/en/notice/-/detail/603102-2023), 123 days after the decision.
- Freshest, found by the one-word search: ÖBB-Infrastruktur, Bings – Bludenz double track (v2id 663), decision 2026-08-07, works call TED 693345-2026 on 2026-10-08, 62 days later.

**Evidence.** 87 bundles, all valid, no e-mail or person flags: decision 17 hits, 10 misses, 8 open; display 12, 4, 7; application 11, 10, 8. Every miss and open bundle was also checked with the one-word search. `pairs3.csv` has 40 hit rows with case ids W4PI-AT-.... A first set of 78 bundles from before the correction is parked and superseded.

**Limits.**
- The cards use the automatic rule and could not be rerun after the one-word correction.
- Three records are unresolved and counted as not matched: Verbindungsbahn (two interlocking-related works calls inside the window), Raaberbahn at Wulkaprodersdorf (station works) and a second Kaprun works call.
- The one-word search was read for rare words only, so some true calls with common place names may still be missed.
- The corpus starts in 2021 and is TED only: below-threshold calls and projects under Land law are in neither source.

**Next steps.**
1. Bench a rail-only file with the hand-confirmed pairs.
2. Replace the two-word rule by body plus one rare project word plus reading of the notice text.
3. Test the planning-service tenders the same bodies publish before filing as an earlier signal (one example: a call for coordination of the impact statement, 686 days before the application).
4. Check the 23 open bundles from mid 2027.

### Belgium (Flanders): EIA register of the environment department (round 4)

**Question.** Does a dated permission step of a Flemish public body (first public EIA document, EIA decision) announce that body's works tender?

**Result.** No, not as a general signal. About one dossier in ten is followed by a named works call of the same body within two years, and a works call is found about as often in the same window before the step. Sewerage is the one family where calls come after the step more often than before.

**Registers tried.**
- **MER-register (used).** The web app is at https://merregister.omgeving.vlaanderen.be/ and its open JSON API at https://dmvb.omgeving.vlaanderen.be/api/v1/dossier. It gives a complete list of 3,093 dossiers (1,905 project EIAs, 1,188 exemption requests) with the initiating body, its company number and dated documents. I crawled it one request at a time, at least 1 second apart.
- **Permit desk open-data layer (not used).** The layer `lu:lu_omv_gd_v2` is readable and holds 799,483 projects with applicant company number, filing day and current state. It has no project name and no public-inquiry date, and the project link needs a login, so it cannot be joined by project words.
- **Public viewing desk of the permit desk (failed).** https://omgevingsloketinzage.omgeving.vlaanderen.be sits behind a proof-of-work bot challenge. I did not read it and did not bypass it.
- **Regional plan layer (not built).** `lu:lu_gewrup_ct` lists 296 regional plans with only the current phase and no promoter body.
- **Belgisch Staatsblad (not built).** The search is readable, but a title search for 2024 gives 10 notices for expropriation and 10 for regional plans, with no promoter body field. That is too thin for a measurement.

**Signals.** 835 dossiers belong to a public body, giving 863 dossier-body events.
- **Display** (`w4pi-be-mer-display`): the first public document of the dossier (notification or exemption request). This is not the public inquiry proper, which runs in the permit desk. 326 events are dated 2019 to 2026, of which 248 are in the bench file.
- **Decision** (`w4pi-be-mer-decision`): the exemption decision or the approved or rejected EIA review. 175 events are dated 2019 to 2026, of which 130 are in the bench file.
- **Dating.** The date is the day the document entered the register, scored 7 days late. I dropped 147 display dates loaded more than 30 days after receipt and 328 decision dates that fall on bulk-load days (17 and 18 April 2023, 19 to 26 October 2023), because their public day is unknown.

**Tender side.** The lab corpus holds 107,408 Belgian notices, of which 9,533 are TED works competition notices from 2021-01-08 to 2026-11-27. The national bulletin (e-Procurement) is almost absent: 192 competition notices, 10 of them works, all from 2026. The share of below-threshold calls that is missing cannot be measured from the corpus. Only 832 of the 9,533 TED works notices carry an estimated value, and 274 of those (33%) are below EUR 5.38 million, so some bodies do publish smaller calls on TED. One web search gave about 20,000 national bulletin notices a year of all kinds, with no works split.

**Join.** Same body group plus two distinctive project words from different word families in the notice, within 730 days; every automatic pair was read by hand. One procedure counts once, at its first notice.

**Benchmark cards (one call, automatic two-word rule).**

| Signal | Verdict | Scored n | Hit rate (95% interval) | Random-days baseline | Same window before | Lift over random days | Median lead |
|---|---|---|---|---|---|---|---|
| w4pi-be-mer-display | DEAD | 133 | 11%, 14 of 133 (6.4% to 17%) | 15% | 17% | 0.65 (0.32 to 1.30) | 590.5 d |
| w4pi-be-mer-decision | PARTIAL | 55 | 11%, 6 of 55 (5.1% to 22%) | 18% | 19% | 0.63 (0.25 to 1.56) | 277.5 d |

- The display card fails on hit rate, lift over random days and the cut date (before 2023-12-27: 12 of 93; after: 2 of 40).
- The decision card passes the cut date (before 2024-07-26: 3 of 38; after: 3 of 17).
- Both cards catch under 2% of the tenders in scope (43 of 2,406 and 41 of 2,167) and none of the 12 Viran dataset tenders in scope.
- Card and own count differ: the card counts automatic pairs that hand reading rejected and does not count pairs found by the one-word search.

**Hand reading.** 177 automatic pairs for 63 events were read; 110 pairs for 39 events were confirmed and 24 events rejected. A one-word search (one rare project word, read by hand) over 102 events confirmed 17 more dossiers.

**Own count (closed windows fully inside the corpus, step dated 2021-01-04 to 2024-11-27).**

| Step | n | Works call followed | Rate (95% interval) | Median lead | Leads (days) | Works call on or before the step |
|---|---|---|---|---|---|---|
| Display | 135 | 13 | 9.6% (5.7% to 15.8%) | 472 | 22, 115, 181, 269, 298, 330, 472, 583, 612, 624, 660, 674, 680 | 8 |
| Decision | 57 | 6 | 10.5% (4.9% to 21.1%) | 398.5 | 44, 303, 329, 468, 525, 574 | 7 |

Five of the display hits and two of the decision hits were found only by the one-word search.

**Display against decision, mirrored count (same window before and after, both inside the corpus, hand-confirmed).**

| Step | 365 d: n | after | before | 730 d: n | after | before |
|---|---|---|---|---|---|---|
| Display | 188 | 6 | 9 | 103 | 10 | 8 |
| Decision | 130 | 10 | 6 | 73 | 8 | 5 |

**Breakdown by family, 730 days (n / after / before).**

| Family | Display | Decision |
|---|---|---|
| Roads | 11 / 1 / 4 | 9 / 1 / 2 |
| Waterways | 8 / 2 / 2 | 4 / 1 / 1 |
| Sewerage | 27 / 4 / 0 | 19 / 5 / 1 |
| Rail | 1 / 1 / 0 | 1 / 1 / 0 |
| Other | 56 / 2 / 2 | 40 / 0 / 1 |

Closed forward windows by family (n / hits):
- **Display:** roads 17/1, waterways 15/5, sewerage 36/3, rail 3/1, other 64/3.
- **Decision:** roads 8/1, waterways 4/1, sewerage 16/3, rail 2/1, other 27/0.

**Supplement (not benchmarked).** For 81 of the bulk-day dossiers I read the decision day from the decision document itself; the day it became public is unknown. With these added, the decision mirror at 730 days is n 81, after 9, before 7. Closed forward windows are 99 with 8 hits (8.1%, 4.2% to 15.1%), median lead 316 days.

**What the data says.**
- Neither step separates "before" from "after". The decision step looks slightly better than the display step at 365 days (10 after against 6 before), but the numbers are small.
- Sewerage is the exception. Aquafin puts its project number in both the register title and the tender title, and the works call follows the exemption decision (5 after, 1 before, of 19).
- Roads and large waterway works are often tendered before the EIA step, as design-and-build or DBFM calls. For De Vlaamse Waterweg's weir and lock at Pollare the works call came 1,703 days before the first EIA document.
- Most dossiers of water companies, grid operators and the nature agency never show a named works call on TED (other: 3 of 64 display, 0 of 27 decision).

**Best cases.**
1. **Aquafin, Winge Fase 4 – deel B (project 20.676B).**
   - Signal: first document 2024-12-19, exemption decision 2025-05-06. https://merregister.omgeving.vlaanderen.be/dossier/PR2935
   - Tender: works call TED 266124-2026 on 2026-04-20, 349 days after the decision and 487 after the first document. https://ted.europa.eu/en/notice/-/detail/266124-2026
   - Bundles W4PI-BE-D01 and K03.
2. **Infrabel, sidings Dendermonde-Lebbeke.**
   - Signal: decision 2024-08-28. https://merregister.omgeving.vlaanderen.be/dossier/PR2895
   - Tender: works call TED 616244-2024 on 2024-10-11, 44 days later; the notice text names the two new sidings. Found by the one-word search. https://ted.europa.eu/en/notice/-/detail/616244-2024
   - Bundle W4PI-BE-D05.
3. **De Vlaamse Waterweg, Seine-Schelde, Leie Doortocht Menen.**
   - Signal: decision 2023-09-01. https://merregister.omgeving.vlaanderen.be/dossier/PR3203
   - Tender: works call TED 452076-2024 on 2024-07-26, 329 days later. https://ted.europa.eu/en/notice/-/detail/452076-2024
   - Bundle W4PI-BE-D12.

The shortest display lead is De Watergroep, renovation of reservoir I at Kluizen (PR3400): first document 2022-10-20, works call TED 622688-2022 on 2022-11-11, 22 days later (bundle K15).

**Bundle counts (66 of 66 valid, 0 e-mail or person flags).**

| Signal | Hits | Misses | Open |
|---|---|---|---|
| w4pi-be-mer-decision | 13 | 10 | 7 |
| w4pi-be-mer-display | 19 | 10 | 7 |

This is short of the 30 hits aimed for; there are no more confirmed hits to bundle. `pairs.csv` holds the 32 hit rows with the exact lane header.

**Limits.**
- The display step is the first EIA document, not the public inquiry; public-inquiry dates were not reachable.
- Signal dates are register entry days, scored 7 days late. One decision hit (PR3676, works call 1 day after the entry day) would fall before the step under that scoring.
- Below-threshold works calls are missing from the corpus, so the miss counts are upper bounds.
- Three pairs carry a caveat after reading the notice text (PR2762, PR2902, PR2889).
- The rail family has 3 closed display windows and 2 closed decision windows; nothing can be said about it.

**Next steps.**
1. Build a sewerage-only file that joins Aquafin dossiers to tenders by project number, and bench it.
2. Test the permit desk open-data layer with a join by body, commune and permit day.
3. Check the 14 open bundles when their windows close.
4. Read the roughly 10 regional plan adoptions a year in the official journal by hand as a small case list.


## What failed or was dropped (lane level)
- Denmark, technical-plant plans: DEAD (4 of 278; private solar and wind parks dominate; public plants are bought by utilities).
- United Kingdom, national infrastructure register: not a predictor (the same share of projects has a named tender before the application as after it).
- France: permit granted and national environmental authority opinions are coincident or flat; fit-out of new hospital and school buildings is DEAD as a general signal (18 named equipment calls for 208 buildings).
- France, national impact-study portal (projets-environnement.gouv.fr): owner field empty in all 6,515 rows; not usable without reading the attached forms.
- Ireland, hospital-site planning applications at hospital-name level: DEAD (41% followed, 42% in the window before); medical equipment after the application: flat.
- Ireland, school-site planning applications: design services after the application DEAD (11 of 509, below random days), furniture and equipment DEAD (9 of 615).
- Germany, negative screenings on TED alone: DEAD (37 of 1,392).
- Netherlands: final-step announcements of water boards DEAD (8 of 797); national route decisions too few to score (7 each).
- Sweden, Trafikverket plan steps: no complete dated list could be read by script (the official journal answers with a bot challenge); 22 display and 25 final news items from the Internet Archive, both cards PARTIAL, no verdict.
- Austria, EIA database: no card above PARTIAL; the cards score the automatic two-word rule and could not be re-run after 6 more true calls were found by hand.
- Spain, state water bodies, expropriation notice: comes after the tender (a works call was already out for 102 of 195 notices).
- Italy, EIA portal: no project code on the pages (CUP on 7 of 913); 5 of 53 name matches.
- Finland, start-of-planning notice against design tenders: coincident (the designer is hired around the notice).
- Finland, first road-plan files (display, approval, invitation to comment): PROVEN on the cards, but 4 to 9 of 20 hits read by hand are another contract; replaced by strict files, all shown as PARTIAL.
- Belgium (Flanders), EIA register: first document DEAD (14 of 133, 15% on random days), decision PARTIAL (6 of 55); only Aquafin sewerage projects show calls after the step. The permit desk viewing site sits behind a bot challenge and was not read.
- Slovakia, final EIA opinion: lags the works call; the national-bulletin variants (17 of 94, 18 of 93) have no baseline.
- Spain, rail expropriation notices with the national portal: PROVEN on the card, but 39.2% already had the works call in the window before; shown as PARTIAL.
- Finland, one grid-line pair (Nuojuankangas) left out: the tender names another end point; unconfirmed.
- Finland, regional permit service (water and environmental permits): the server did not answer from our machines; wave 3 already measured water permits (5.6%).
- Germany, federal rail authority lists of plan approvals: a captcha blocks the list after two requests; wave 3 measured them by hand (gates 59 and 60).
- Spain, regional gazettes: only Andalusia was measured (both cards PARTIAL: strong for 2022 notices, 3 of 21 after the cut date; 41 display notices from March 2023 can no longer be read because the gazette withdraws texts with land lists after six months); the roads directorate names a project in only 6 notices in five years; Galicia did not answer from our machines; Basque Country, Madrid and Valencia were not started.
- Poland, hospital building permits (GUNB register): the works call is as frequent before the permit as after (project-named call: 14 after against 9 before of 617); the bulk files hold decided cases only and no publication stamp, so the application step cannot be dated; the five cards have no baseline and four are shown as DEAD.
- Poland (GDOS database): needs a browser session; not measured. Netherlands, Commissie m.e.r.: refused our requests (HTTP 403); the Dutch official announcements were used instead (see the Netherlands section).
- Ireland EIA portal: only 2025 and 2026 records; too young for a works window. The planning board's weekly lists were used instead (see the Ireland section).
- Ireland, councils' own developments (Part 8) in the national planning database: only 90 rows typed Part 8 and 182 mentioning it since 2019; the list is incomplete, so no signal file was made.
- Germany, grid register: 94 of 135 project pages (lines approved by state authorities, older expansion-act lines, offshore links) show quarters only, no dated steps; not covered. Display against supply calls: DEAD (4 of 50 after, 13 of 54 before; ducts and station parts are bought before the display).
- Netherlands, TenneT projects: 2 of 19 for both steps, both resting on site-preparation calls; no signal.

