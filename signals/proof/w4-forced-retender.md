# w4-forced-retender: the buyer loses its supplier or its legal basis and must tender again

State: 28 Nov 2026, 22:23 UTC. Lane w4-forced-retender, catalogue section A. Bench cards: 73 (39 PARTIAL, 27 DEAD, 7 PROVEN; 1 PROVEN card shown as PARTIAL by our own caveat). Evidence bundles: 2031 (1057 hits, 691 misses, 283 open). Strict pairs: 835 (663 with the tender PDF opened, 121 medical or instrument).

How to read this file. "Card" numbers come from the bench (lab/bench.py, fixed thresholds, run on Fly). "Own count" numbers come from our own scripts and say so. A sentence about one named buyer is one case, not a measurement. Verdict = card verdict. Organisations only.

## Short answer

1. **When a review body strikes down the tender documents or the whole procedure, the buyer publishes the call again. PROVEN in two separate sources.** Czechia (the review body UOHS cancels the procedure): 36 of 67 (54%) against 14% on random days, lift 3.72 (2.00 to 6.91), median lead 70 days. Spain (three regional tribunals uphold an appeal against the tender documents): 96 of 272 (35%) against 11%, lift 3.17 (2.19 to 4.60), median lead 144 days. Both hold after the cut date.
2. **The control is as clear: when only the award is annulled, the buyer scores the bids again and no new call comes.** Spain, award annulled: 36 of 550 (7%) against 11%, DEAD. Poland, "evaluate again": 131 of 512 (26%) against 22%, DEAD. So the supplier reads one thing in the ruling: did the documents fall, or only the scoring.
3. **Pooled across countries it holds; country by country it is uneven.** Five central European countries: 60 of 130 (46%) against 17%, lift 2.74, PROVEN, median lead 36 days. Finland, Denmark, Norway and Spain: 171 of 472 (36%) against 17%, lift 2.07, PROVEN (Spain is 400 of the 645 events). Slovenia: 20 of 43 (47%), lift 2.44, fails only because the new call comes after a median of 21 days. Finland's Market Court: 45 of 73 (62%) against 38%, lift 1.61 (1.14 to 2.26), PARTIAL. Slovakia: 5 of 12. Poland: the chamber orders a whole procedure annulled in 26 of 2,896 upheld rulings and the text is public about 40 days late. Denmark, Norway and Sweden show no signal. Germany blacks out the buyer.
4. **Bridge contracts: the complete list kills the old card and finds one narrower signal.** Extensions "until the new tender" (3,131 signals): 38% against 39% on random days, DEAD. Direct awards that bridge (1,924 signals): 23% against 16%, lift 1.41, PARTIAL. Direct awards that bridge when the buyer has had no call out for a year: 51 of 403 (13%) against 4.7%, lift 2.68 (1.62 to 4.44), median lead 81 days; PARTIAL by a hair (hit-rate interval starts at 9.8%, needs 10%).
5. **Terminated contracts: no signal in general, a real one for construction works.** On TED, 653 modification notices and 690 direct awards with termination wording: 23 to 24% against 21 to 30% on random days, DEAD. In national registers the works contracts stand out:
   - Poland, works contract reported "not performed" in the national bulletin (public the same day): 46 of 125 (37%) against 20%, lift 2.25 (1.32 to 3.83), median lead 59 days. The card says PROVEN; we show it as PARTIAL (caveat file written). Read by hand, 9 of the 31 bundled hits are a next stage or another object of the same buyer; with a tight object test it is 34 of 125 (27%) against 20% for finished works (own count, ratio 1.40, 1.02 to 1.91). The works split was also found in the first month, which is inside the file; the three fresh months alone are PARTIAL (22 of 73, 30%). All contract types: 139 of 322 (43%) against 41%, DEAD.
   - Portugal, works contract reported terminated: 31 of 57 (54%) against 26%, lift 2.09 (1.28 to 3.43), median lead 126 days. PARTIAL: dates are the reported end day, not a public day, and the subset was chosen after seeing the split. All types: 41% against 34%.
   - Italy, works of 150,000 EUR or more: 79 of 511 (15.5%) get a new competitive tender on the same project code within a year, against 4% on random days (lift 3.77). But the register publishes a termination a median of 184 days late; counted from the public day it is 3 of 257 (1.2%), DEAD.
   - United Kingdom, the new termination notices: 4 of 32 (12%) against 1.5%, PARTIAL, too few. Plain expiry: 3 of 221, DEAD.
6. **Why most forced needs never become a call.** The replacement is bought by invitation (Italy: 3% open procedures), by direct award within days (UK), or is not published at all (France: after 83% of liquidations nothing appears on TED or the national bulletin).
7. **Insolvency registers are DEAD as a call signal.** 593 French court liquidations of sole contract holders: 31 of 252 (12%) new calls for the same lot against 22% on random days. Norway and Finland: no hits to speak of. Notices on TED that name an insolvency: 31 of 216 (14%) against 18%.

## What a supplier would watch (from the cards above)

1. **Review-body rulings, daily, in Czechia, Spain, Slovenia, Slovakia and Finland.** Read one thing: did the documents or the whole procedure fall (act), or only the award (ignore). Czechia about 13 such rulings a year, Spain's three regional tribunals about 70, Slovenia about 13 (own count: 88, 400 and 81 over the years covered). The ruling names the clause that fell; the new call comes in 1 to 5 months.
2. **Failed construction contracts, weekly.** Poland's "not performed" works notices (30 to 40 a month, public the same day), Portugal's terminated works contracts, in Italy the buyer's own notice board (the national register is half a year late). Write to the buyer in the first week: many replacements are bought by invitation.
3. **Direct awards on TED that say they bridge the time to a new tender, where the buyer has no call out.** About 150 a year in Europe; one in eight is followed by the call within a year, three times the buyer's normal rate. The notice gives the incumbent, the price and the end date of the bridge.
4. **Not worth watching as a call signal:** insolvency registers, termination and insolvency wording on TED, extension notices "until the new tender", rulings that only annul an award.

## Method notes that apply to the whole file

- **Finnish tender dates (wave lead, 20:50 UTC).** Checked in every part. No Finnish tender date in this lane is a correction date. The lab's Hilma list left out calls that were later corrected; they were added back dated by first publication (12,952 calls) and the five Finnish Market Court cards and the Finnish bankruptcy card were scored again. New competition ordered: 40 of 73 (lift 1.42) became 45 of 73 (lift 1.61); verdicts unchanged. Two wrong miss bundles were removed and one lead corrected from 70 to 45 days. The TED text signals use TED publication dates only.
- **A language model was used once:** 1,982 Catalan contract titles were put into Spanish so that the object words match Spanish TED notices. No number or case comes from a model.
- **Crawling.** Some crawls ran with 2 to 8 parallel workers before the 20:50 rule; all later requests ran one at a time, at least 1 second apart.
- **Estimated signal dates** are marked in each part: Portugal and Hungary's breach register (reported end day, not public day), Hungary's and Slovenia's review bodies (assumed 7-day lag), Poland's chamber (40 days after the ruling).

## Audit of the PROVEN cards (wave lead, 22:15 UTC)

Seven cards say PROVEN. Before the final we read 168 of their hit bundles by hand (buyer on both ends, object on both ends, dates) and checked the two baseline traps. Wrong cases were moved out of the bundles and the pairs file (17 cases, kept in the lane's work directory); no card was edited by hand.

| Card | Hits read | Same purchase | Result |
|---|---|---|---|
| frt-cz-uohs-cancel-procedure (and its TED-only twin, same cases) | 39 (all) | 36; 2 more are the same need under a narrower title; 1 is the next stage of the project (removed) | Holds. Scored again on a shorter tender file, see below. |
| frt-es-pliegos-annulled | 20 of 30 | 20 | Holds. |
| frt-es-pliegos-inadmitted | 38 (all) | 33; 1 had a wrong date in the tribunal's list, 4 are another lot or a neighbouring contract of the same buyer (all 5 removed) | Holds. Date corrected and scored again: 58 of 305 (lift 2.99) became 57 of 305 (19%) against 6.2%, lift 2.94 (1.81 to 4.79). |
| frt-cee-review-cancel-procedure-5 | 20 of 37 outside Czechia (Czech cases are the 39 above) | 19; 1 other object, Hungary (removed) | Holds. |
| frt-review-new-competition-ordered | 20 of 31 from Finland, Norway and Denmark (Spanish cases are the 20 above) | 19; 1 is the next regular two-year round, Finland (removed) | Holds. Two Norwegian complaints about one procurement count as two signals with the same call. |
| frt-pl-bzp-works-not-performed-4m | 31 (all) | 22; 2 are the next stage of the project, 7 another object of the same buyer (all 9 removed) | **Does not hold as scored. Caveat written: show as PARTIAL.** |

- **Tender file that starts earlier than the rest (trap a).** Found once. The Czech national bulletin file started in 2019, the TED corpus on 2021-01-04, so random days in 2019 and 2020 could only see national calls. Rows before 2021-01-04 were left out and the three Czech cards scored again: the main card went from 36 of 68 (13.6% on random days, lift 3.76) to 36 of 67 (13.9%, lift 3.72), still PROVEN. Its control (single acts cancelled) went from lift 1.59 to 1.14, a cleaner control. The Finnish and Norwegian national file has 11,000 to 12,000 calls a year for each country in every year 2021 to 2026: no thin early part. The Spanish and pooled central European cards use TED only, 2021-01-04 to 2026-11-27. The Polish national file covers 14 months, so the bench could compute a random-day baseline for only 67 of the 125 signals: part of the caveat.
- **TED itself grows.** In all our countries the corpus has about twice as many competition notices a year from 2024 on as in 2021 to 2023 (for example Czechia 7,261 in 2021 and 19,153 in 2025). That is a gradual change of the whole corpus, not a thin early part; the signals of these cards are spread over 2021 to 2026 and every card also holds on the signals after its cut date.
- **First-sighting rules (trap b).** None of the seven. Every signal date is the day of the ruling, the day it became final or the day the notice was published; no rule depends on when we first saw a record.
- **Poland, works "not performed" (caveat file hackathon/wave4/caveats/frt-pl-bzp-works-not-performed-4m.json).** The card joins on the two rarest title words. Read by hand, 9 of 31 bundled hits are not the same purchase. With a tight object test (own count) it is 34 of 125 (27%) against 20% for finished works of the same kind, ratio 1.40 (1.02 to 1.91): a real but modest effect, PARTIAL. 22 hit bundles and 18 miss bundles remain.
- **Spain, one wrong date.** Resolution 12/2024 of the Andalusian tribunal is dated 9 January 2023 in the tribunal's list but was issued in January 2024, so the "new call" was the call under appeal. We checked every Andalusian event whose file link carries its upload month (231 in this file, 243 in the annulled file) against its date. Seven more differ, all files uploaded again in July 2025, and their resolution-number year agrees with the date. This is the only wrong one.

## What contradicts our earlier claims

- **Finnish supplier bankruptcy (old card, lift 1.38):** does not survive a same-object join. DEAD.
- **"A bankrupt supplier forces a re-tender" (catalogue A):** measured on a complete list of 593 French liquidations and 90 Norwegian bankruptcies, the new call comes less often than on a random day.
- **Old bridge-extension card (matched pairs only, PARTIAL, lift 1.10):** on the complete list of 3,131 signals the lift is 0.98 (0.86 to 1.12). DEAD. The matched pairs were real, but the same buyers publish such calls just as often without a bridge notice.
- **"A terminated contract must be tendered again" (catalogue A):** not as a general rule. On 1,343 TED notices with termination wording and on a full month of Polish performance notices the new call is no more frequent than on a random day. It holds for construction works only (Poland, Portugal, Italy).
- **Old market-court card (Finland only):** the family now covers ten countries. The rule is PROVEN in Czechia and Spain and in two pooled files; these cards held when 168 hits were read by hand. Finland itself stays PARTIAL (62% against 38% on random days). "A court ruling forces a re-tender" is true only for rulings against the documents or the whole procedure; rulings against the award (the large majority) predict nothing.
- **Spain, "appeal not admitted" (meant as a control) also passes:** 57 of 305 (19%) against 6%. Reading the reasons explains it: in 129 of them the buyer had already withdrawn or corrected the call, and those are followed by a new call in 34% (own count). The other reasons stay near chance.

## Scoreboard (bench cards)

Hit = a new competition notice from the same buyer for the same object inside the window, after the signal was public. "Same buyers, random days" = the same rule on 20 random days per signal.

**Bridge awards and extensions (TED, complete list)**

| Signal file | Card verdict | Signals in file | Hits of scoreable (rate) | Same buyers, random days | Lift over random days (95% interval) | Lift over matched buyers | Median lead |
|---|---|---|---|---|---|---|---|
| frt-ted-bridge-direct-award | PARTIAL | 1924 | 133 of 571 (23%) | 16% | 1.41 (1.11 to 1.79) | 6.10 | 80 d |
| frt-ted-bridge-direct-award-no-call-yet | PARTIAL | 603 | 51 of 403 (13%) | 5% | 2.68 (1.62 to 4.44) | 8.17 | 81 d |
| frt-ted-bridge-extension | DEAD | 3131 | 270 of 712 (38%) | 39% | 0.98 (0.86 to 1.12) | 5.60 | 84 d |
| frt-ted-bridge-extension-no-call-yet | DEAD | 572 | 99 of 384 (26%) | 22% | 1.15 (0.89 to 1.47) | 7.83 | 119 d |
| frt-ted-bridge-medical | DEAD | 780 | 101 of 240 (42%) | 40% | 1.06 (0.86 to 1.32) | 3.01 | 57 d |
| frt-ted-bridge-mention-no-call-yet | DEAD | 2131 | 209 of 1535 (14%) | 15% | 0.88 (0.75 to 1.05) | 7.40 | 119 d |

**Terminated contracts**

| Signal file | Card verdict | Signals in file | Hits of scoreable (rate) | Same buyers, random days | Lift over random days (95% interval) | Lift over matched buyers | Median lead |
|---|---|---|---|---|---|---|---|
| frt-pl-bzp-works-not-performed-4m | PROVEN on the card; shown as PARTIAL (our caveat, see the audit) | 125 | 46 of 125 (37%) | 20% | 2.25 (1.32 to 3.83) | 93.00 | 58 d |
| frt-hu-ekr-contract-breach | PARTIAL | 41 | 5 of 14 (36%) | 32% | 1.10 (0.41 to 2.93) | 3.67 | 99 d |
| frt-it-anac-works-termination-fresh | PARTIAL | 105 | 3 of 53 (6%) | 2% | 2.42 (0.36 to 16.23) | 7.00 | 53 d |
| frt-it-works-termination-legal-date | PARTIAL | 518 | 79 of 511 (15%) | 4% | 3.77 (2.37 to 5.99) | 159.00 | 120 d |
| frt-pl-bzp-works-not-performed | PARTIAL | 52 | 24 of 52 (46%) | 21% | 2.16 (1.18 to 3.94) | 49.00 | 66 d |
| frt-pl-bzp-works-not-performed-test | PARTIAL | 73 | 22 of 73 (30%) | 8% | 5.67 (1.18 to 27.23) | 45.00 | 42 d |
| frt-pt-base-contract-terminated | PARTIAL | 463 | 79 of 191 (41%) | 34% | 1.22 (0.94 to 1.58) | 13.03 | 90 d |
| frt-pt-base-works-terminated | PARTIAL | 125 | 31 of 57 (54%) | 26% | 2.09 (1.28 to 3.43) | 28.64 | 126 d |
| frt-sk-uvo-reference-unsatisfactory | PARTIAL | 42 | 4 of 32 (12%) | 15% | 0.86 (0.27 to 2.77) | 6.43 | 234 d |
| frt-uk-fts-change-extension | PARTIAL | 11 | 0 of 2 (0%) | 0% | 1.00 (0.03 to 35.82) | 1.00 | - |
| frt-uk-fts-contract-terminated-early | PARTIAL | 74 | 4 of 32 (12%) | 2% | 4.58 (0.55 to 38.42) | 5.00 | 86 d |
| frt-uk-fts-poor-performance | PARTIAL | 19 | 0 of 1 (0%) | 0% | 1.00 (0.03 to 29.81) | 1.00 | - |
| frt-it-anac-early-end-cup | DEAD | 626 | 3 of 257 (1%) | 2% | 0.62 (0.16 to 2.31) | 7.00 | 53 d |
| frt-pl-bzp-contract-not-performed | DEAD | 323 | 139 of 322 (43%) | 41% | 1.07 (0.89 to 1.30) | 20.82 | 65 d |
| frt-pl-bzp-not-performed-strict | DEAD | 264 | 117 of 263 (44%) | 39% | 1.11 (0.90 to 1.38) | 17.03 | 65 d |
| frt-ted-direct-award-after-termination | DEAD | 690 | 117 of 493 (24%) | 21% | 1.14 (0.90 to 1.44) | 7.78 | 93 d |
| frt-ted-terminated-contract | DEAD | 653 | 110 of 480 (23%) | 30% | 0.77 (0.62 to 0.96) | 8.57 | 100 d |
| frt-ted-terminated-no-call-yet | DEAD | 919 | 83 of 654 (13%) | 14% | 0.93 (0.70 to 1.22) | 7.52 | 111 d |
| frt-uk-fts-contract-expired | DEAD | 502 | 3 of 221 (1%) | 1% | 0.99 (0.23 to 4.29) | 3.18 | 103 d |

**Review-body and court annulments**

| Signal file | Card verdict | Signals in file | Hits of scoreable (rate) | Same buyers, random days | Lift over random days (95% interval) | Lift over matched buyers | Median lead |
|---|---|---|---|---|---|---|---|
| frt-cee-review-cancel-procedure-5 | PROVEN | 144 | 60 of 130 (46%) | 17% | 2.74 (1.80 to 4.18) | 26.30 | 36 d |
| frt-cz-uohs-cancel-procedure | PROVEN | 75 | 36 of 67 (54%) | 14% | 3.72 (2.00 to 6.91) | 52.14 | 70 d |
| frt-cz-uohs-cancel-procedure-ted | PROVEN | 56 | 25 of 49 (51%) | 18% | 2.72 (1.44 to 5.14) | 36.43 | 65 d |
| frt-es-pliegos-annulled | PROVEN | 400 | 96 of 272 (35%) | 11% | 3.17 (2.19 to 4.60) | 107.22 | 144 d |
| frt-es-pliegos-inadmitted | PROVEN | 457 | 57 of 305 (19%) | 6% | 2.94 (1.81 to 4.79) | 38.33 | 152 d |
| frt-review-new-competition-ordered | PROVEN | 645 | 171 of 472 (36%) | 17% | 2.07 (1.65 to 2.61) | 22.87 | 144 d |
| frt-cee-review-cancel-procedure | PARTIAL | 88 | 34 of 81 (42%) | 19% | 2.16 (1.30 to 3.60) | 16.43 | 24 d |
| frt-cz-uohs-cancel-act | PARTIAL | 170 | 29 of 150 (19%) | 17% | 1.14 (0.71 to 1.84) | 19.67 | 85 d |
| frt-cz-uohs-contract-ban | PARTIAL | 12 | 2 of 10 (20%) | 13% | 1.38 (0.25 to 7.66) | 3.57 | 48 d |
| frt-dk-klfu-annulled | PARTIAL | 40 | 8 of 37 (22%) | 21% | 1.02 (0.44 to 2.37) | 17.00 | 102 d |
| frt-es-pliegos-dismissed | PARTIAL | 252 | 22 of 161 (14%) | 13% | 1.07 (0.62 to 1.86) | 17.31 | 110 d |
| frt-fi-mao-annul-all | PARTIAL | 156 | 63 of 125 (50%) | 32% | 1.57 (1.15 to 2.13) | 9.77 | 121 d |
| frt-fi-mao-cancel-upheld | PARTIAL | 29 | 8 of 20 (40%) | 15% | 2.47 (0.82 to 7.38) | 12.14 | 70 d |
| frt-fi-mao-newcall | PARTIAL | 87 | 45 of 73 (62%) | 38% | 1.61 (1.14 to 2.26) | 7.98 | 126 d |
| frt-fi-mao-reeval | PARTIAL | 49 | 14 of 36 (39%) | 28% | 1.36 (0.71 to 2.60) | 4.68 | 71 d |
| frt-hu-kdb-annul-call | PARTIAL | 19 | 6 of 19 (32%) | 24% | 1.27 (0.48 to 3.38) | 4.33 | 138 d |
| frt-hu-kdb-annul-closing-decision | PARTIAL | 56 | 10 of 54 (19%) | 20% | 0.93 (0.44 to 1.98) | 9.55 | 124 d |
| frt-no-kofa-brudd-call | PARTIAL | 132 | 29 of 104 (28%) | 24% | 1.15 (0.73 to 1.81) | 12.83 | 98 d |
| frt-no-kofa-brudd-eval | PARTIAL | 121 | 27 of 94 (29%) | 24% | 1.20 (0.75 to 1.93) | 7.86 | 81 d |
| frt-no-kofa-ida-rejected | PARTIAL | 82 | 4 of 61 (7%) | 1% | 5.47 (0.54 to 55.93) | 9.00 | 352 d |
| frt-no-kofa-illegal-direct-award | PARTIAL | 68 | 8 of 50 (16%) | 10% | 1.54 (0.57 to 4.19) | 3.15 | 109 d |
| frt-pl-kio-annul-procedure | PARTIAL | 9 | 3 of 7 (43%) | 35% | 1.19 (0.36 to 3.97) | 5.00 | 25 d |
| frt-pl-kio-annul-procedure-rulingday | PARTIAL | 14 | 8 of 12 (67%) | 37% | 1.70 (0.77 to 3.76) | 17.00 | 40 d |
| frt-pl-kio-docs-change | PARTIAL | 180 | 29 of 121 (24%) | 23% | 1.04 (0.66 to 1.62) | 14.05 | 79 d |
| frt-pl-kio-uncancel | PARTIAL | 104 | 23 of 78 (29%) | 24% | 1.25 (0.74 to 2.09) | 18.08 | 53 d |
| frt-se-kkv-illegal-direct-award | PARTIAL | 88 | 7 of 67 (10%) | 12% | 0.87 (0.35 to 2.18) | 1.60 | 208 d |
| frt-se-kkv-supervision | PARTIAL | 53 | 2 of 46 (4%) | 6% | 0.76 (0.15 to 3.73) | 2.27 | 288 d |
| frt-si-dkom-annul-award | PARTIAL | 123 | 29 of 99 (29%) | 22% | 1.35 (0.84 to 2.19) | 17.35 | 84 d |
| frt-si-dkom-annul-procedure | PARTIAL | 47 | 20 of 43 (47%) | 18% | 2.44 (1.23 to 4.83) | 22.78 | 21 d |
| frt-sk-uvo-cancel-procedure | PARTIAL | 13 | 5 of 12 (42%) | 15% | 2.34 (0.63 to 8.77) | 11.00 | 16 d |
| frt-sk-uvo-remove-unlawful-state | PARTIAL | 182 | 24 of 150 (16%) | 18% | 0.91 (0.55 to 1.50) | 9.80 | 79 d |
| frt-cee-review-reevaluate | DEAD | 1111 | 199 of 815 (24%) | 21% | 1.18 (0.99 to 1.42) | 22.93 | 108 d |
| frt-dk-klfu-dismissed | DEAD | 134 | 12 of 102 (12%) | 26% | 0.47 (0.25 to 0.87) | 5.00 | 158 d |
| frt-es-award-annulled | DEAD | 796 | 36 of 550 (7%) | 11% | 0.61 (0.41 to 0.91) | 40.56 | 172 d |
| frt-es-award-dismissed | DEAD | 2056 | 83 of 1472 (6%) | 10% | 0.55 (0.42 to 0.71) | 30.93 | 167 d |
| frt-fi-mao-dismissed | DEAD | 322 | 49 of 268 (18%) | 31% | 0.58 (0.43 to 0.79) | 3.46 | 124 d |
| frt-no-kofa-no-brudd | DEAD | 230 | 41 of 178 (23%) | 25% | 0.94 (0.65 to 1.36) | 8.47 | 108 d |
| frt-pl-kio-reevaluate | DEAD | 750 | 131 of 512 (26%) | 22% | 1.15 (0.92 to 1.43) | 29.22 | 116 d |
| frt-review-reevaluation-ordered | DEAD | 980 | 80 of 696 (11%) | 13% | 0.88 (0.66 to 1.16) | 12.78 | 110 d |

**Supplier insolvency**

| Signal file | Card verdict | Signals in file | Hits of scoreable (rate) | Same buyers, random days | Lift over random days (95% interval) | Lift over matched buyers | Median lead |
|---|---|---|---|---|---|---|---|
| frt-no-brreg-konkurs | PARTIAL | 90 | 0 of 4 (0%) | 25% | 0.33 (0.02 to 6.27) | 1.00 | - |
| frt-fi-prh-bankruptcy | DEAD | 119 | 0 of 13 (0%) | 10% | 0.29 (0.01 to 6.06) | 1.00 | - |
| frt-fr-bodacc-liquidation | DEAD | 593 | 31 of 252 (12%) | 22% | 0.57 (0.38 to 0.85) | 24.23 | 98 d |
| frt-fr-bodacc-liquidation-any-replacement | DEAD | 593 | 36 of 252 (14%) | 30% | 0.49 (0.34 to 0.69) | 33.18 | 67 d |
| frt-fr-bodacc-liquidation-early | DEAD | 302 | 22 of 132 (17%) | 24% | 0.70 (0.43 to 1.14) | 25.00 | 118 d |
| frt-fr-bodacc-liquidation-no-cession | DEAD | 463 | 23 of 178 (13%) | 20% | 0.66 (0.41 to 1.06) | 18.08 | 63 d |
| frt-fr-bodacc-liquidation-services-supplies | DEAD | 396 | 22 of 169 (13%) | 21% | 0.61 (0.38 to 0.99) | 25.00 | 99 d |
| frt-fr-bodacc-redressement | DEAD | 847 | 42 of 338 (12%) | 23% | 0.54 (0.38 to 0.76) | 28.33 | 117 d |
| frt-ted-insolvency-in-notice | DEAD | 307 | 31 of 216 (14%) | 18% | 0.79 (0.52 to 1.22) | 8.08 | 71 d |

## Evidence bundles

Each bundle holds both ends as saved files (signal page and tender notice) with the quoted line. Directory: /bulk3/runs/prompthack-viran/evidence/<signal>/<case>/.

| Signal | Bundles | Hits | Misses | Open |
|---|---|---|---|---|
| frt-cee-review-cancel-procedure | 87 | 36 | 47 | 4 |
| frt-cee-review-cancel-procedure-5 | 142 | 63 | 71 | 8 |
| frt-cee-review-reevaluate | 120 | 70 | 38 | 12 |
| frt-cz-uohs-cancel-act | 43 | 28 | 10 | 5 |
| frt-cz-uohs-cancel-procedure | 74 | 38 | 32 | 4 |
| frt-cz-uohs-cancel-procedure-ted | 55 | 27 | 24 | 4 |
| frt-cz-uohs-contract-ban | 12 | 4 | 8 | 0 |
| frt-dk-klfu-annulled | 19 | 7 | 10 | 2 |
| frt-es-award-annulled | 10 | 5 | 5 | 0 |
| frt-es-pliegos-annulled | 46 | 30 | 10 | 6 |
| frt-es-pliegos-dismissed | 8 | 4 | 4 | 0 |
| frt-es-pliegos-inadmitted | 48 | 33 | 10 | 5 |
| frt-fi-mao-cancel-upheld | 16 | 10 | 4 | 2 |
| frt-fi-mao-newcall | 55 | 35 | 12 | 8 |
| frt-fi-mao-reeval | 14 | 10 | 4 | 0 |
| frt-fr-bodacc-liquidation | 54 | 34 | 10 | 10 |
| frt-fr-bodacc-redressement | 26 | 16 | 5 | 5 |
| frt-hu-ekr-contract-breach | 22 | 7 | 10 | 5 |
| frt-hu-kdb-annul-call | 18 | 5 | 13 | 0 |
| frt-hu-kdb-annul-closing-decision | 22 | 10 | 10 | 2 |
| frt-it-anac-early-end-cup | 20 | 4 | 10 | 6 |
| frt-it-anac-works-termination-fresh | 35 | 3 | 12 | 20 |
| frt-it-works-termination-legal-date | 43 | 32 | 11 | 0 |
| frt-no-brreg-konkurs | 41 | 5 | 14 | 22 |
| frt-no-kofa-brudd-call | 27 | 12 | 10 | 5 |
| frt-no-kofa-illegal-direct-award | 17 | 2 | 10 | 5 |
| frt-pl-bzp-contract-not-performed | 35 | 27 | 8 | 0 |
| frt-pl-bzp-works-not-performed-4m | 40 | 22 | 18 | 0 |
| frt-pl-bzp-works-not-performed-test | 18 | 12 | 6 | 0 |
| frt-pl-kio-annul-procedure | 9 | 5 | 4 | 0 |
| frt-pl-kio-annul-procedure-rulingday | 14 | 8 | 6 | 0 |
| frt-pl-kio-docs-change | 10 | 5 | 5 | 0 |
| frt-pl-kio-reevaluate | 18 | 10 | 8 | 0 |
| frt-pl-kio-uncancel | 10 | 5 | 5 | 0 |
| frt-pt-base-contract-terminated | 45 | 30 | 10 | 5 |
| frt-review-new-competition-ordered | 118 | 60 | 37 | 21 |
| frt-review-reevaluation-ordered | 22 | 12 | 10 | 0 |
| frt-si-dkom-annul-award | 44 | 29 | 10 | 5 |
| frt-si-dkom-annul-procedure | 47 | 21 | 23 | 3 |
| frt-sk-uvo-cancel-procedure | 13 | 5 | 7 | 1 |
| frt-sk-uvo-reference-unsatisfactory | 12 | 2 | 10 | 0 |
| frt-sk-uvo-remove-unlawful-state | 36 | 21 | 10 | 5 |
| frt-ted-bridge-direct-award | 62 | 40 | 12 | 10 |
| frt-ted-bridge-direct-award-no-call-yet | 56 | 36 | 12 | 8 |
| frt-ted-bridge-extension | 71 | 47 | 14 | 10 |
| frt-ted-bridge-extension-no-call-yet | 54 | 34 | 12 | 8 |
| frt-ted-direct-award-after-termination | 50 | 32 | 12 | 6 |
| frt-ted-insolvency-in-notice | 41 | 23 | 12 | 6 |
| frt-ted-terminated-contract | 53 | 35 | 12 | 6 |
| frt-uk-fts-change-extension | 11 | 1 | 2 | 8 |
| frt-uk-fts-contract-expired | 9 | 0 | 7 | 2 |
| frt-uk-fts-contract-terminated-early | 43 | 5 | 15 | 23 |
| frt-uk-fts-poor-performance | 16 | 0 | 0 | 16 |
| **Total** | **2031** | **1057** | **691** | **283** |

Pairs file: hackathon/signals/proof/w4-forced-retender-pairs.csv, 835 rows. Every row has a signal dated before the tender and the same buyer and object.

---


---

## Part 2a. Review-body annulments in Central and Eastern Europe (sub-lane W4FRA)

"Card" numbers come from `lab/bench.py`, run on Fly through `wave4/bench_fly.sh`, and were re-read from the final cards in `hackathon/lab/cards/w4/`. "Own count" numbers come from `scripts/analyze_*.py` and the evidence bundles; they include windows that are still open. A sentence about one named case is one case, not a measurement. This text merges round 1 and round 2.

### Result

1. **Czechia works, and is now firmer.** When UOHS cancels a whole tender procedure, the same buyer publishes a new call for the same object within 240 days in 36 of 67 cases (54%), against 13.9% on random days (card, lift 3.72). The control from the same source (only single acts cancelled) gets 29 of 150 (19%) against 17% on random days.
2. **The rule holds as a pooled card.** Five countries together (PL, SK, HU, SI and the Czech TED-numbered events): 60 of 130 (46%), lift 2.74, PROVEN. Without Czechia: 34 of 81 (42%), lift 2.16, and the only failed check is the median lead of 24 days.
3. **Slovenia behaves like Czechia but faster.** 20 of 43 (47%), lift 2.44. The only failed check is the median lead of 21 days: the new call comes about three weeks after the decision.
4. **Slovakia is scoreable now but small.** 5 of 12 (42%), lift 2.34 with a wide interval.
5. **Hungary is weak on TED.** 6 of 19 (32%), lift 1.27. 114 of the 133 "call annulled" decisions are national procedures that are not on TED.
6. **Poland stays PARTIAL.** KIO orders a whole procedure annulled in 26 of 2,896 upheld rulings, and the text is public about 40 days late. Dated from the ruling day the file gets 8 of 12 (67%), but on that day only "upheld / dismissed" is public, not the order.
7. **The controls behave as controls.** "Re-evaluate" orders get 16 to 29% with lift 0.91 to 1.35 and no interval above the threshold. The pooled control is DEAD: 199 of 815 (24%), lift 1.18.
8. **Why the countries differ.** In Czechia, Slovenia and Slovakia a successful challenge of the tender documents ends in cancellation. In Poland KIO orders the documents changed and the procedure continues.

### Scoreboard (cards)

| Signal file | Verdict | Events | Hit, closed windows (95% interval) | Baseline, random days | Lift (interval) | Matched buyers: rate / lift | Median lead |
|---|---|---|---|---|---|---|---|
| frt-cz-uohs-cancel-procedure | PROVEN | 75 | 36 of 67 (54%; 42 to 65%) | 13.9% | 3.72 (2.00 to 6.91) | 0.3% / 52.14 | 70 d |
| frt-cz-uohs-cancel-procedure-ted | PROVEN | 56 | 25 of 49 (51%; 37 to 64%) | 18.1% | 2.72 (1.44 to 5.14) | 0.4% / 36.43 | 65 d |
| frt-cz-uohs-cancel-act (control) | PARTIAL | 170 | 29 of 150 (19%; 14 to 26%) | 16.9% | 1.14 (0.71 to 1.84) | 0.7% / 19.67 | 85 d |
| frt-cz-uohs-contract-ban | PARTIAL | 12 | 2 of 10 (20%; 6 to 51%) | 13.2% | 1.38 (0.25 to 7.66) | 2.0% / 3.57 | 48.5 d |
| frt-si-dkom-annul-procedure | PARTIAL | 47 | 20 of 43 (47%; 33 to 61%) | 18.4% | 2.44 (1.23 to 4.83) | 0.9% / 22.78 | 21 d |
| frt-si-dkom-annul-award (control) | PARTIAL | 123 | 29 of 99 (29%; 21 to 39%) | 21.5% | 1.35 (0.84 to 2.19) | 1.2% / 17.35 | 84 d |
| frt-sk-uvo-cancel-procedure | PARTIAL | 13 | 5 of 12 (42%; 19 to 68%) | 15.4% | 2.34 (0.63 to 8.77) | 0.0% / 11.0 | 16 d |
| frt-sk-uvo-remove-unlawful-state (control) | PARTIAL | 182 | 24 of 150 (16%; 11 to 23%) | 17.6% | 0.91 (0.55 to 1.50) | 1.3% / 9.8 | 79 d |
| frt-hu-kdb-annul-call | PARTIAL | 19 | 6 of 19 (32%; 15 to 54%) | 24.3% | 1.27 (0.48 to 3.38) | 5.3% / 4.33 | 137.5 d |
| frt-hu-kdb-annul-closing-decision (control) | PARTIAL | 56 | 10 of 54 (19%; 10 to 31%) | 20.0% | 0.93 (0.44 to 1.98) | 1.1% / 9.55 | 124.5 d |
| frt-pl-kio-annul-procedure | PARTIAL | 9 | 3 of 7 (43%; 16 to 75%) | 34.8% | 1.19 (0.36 to 3.97) | 2.9% / 5.0 | 25 d |
| frt-pl-kio-annul-procedure-rulingday | PARTIAL | 14 | 8 of 12 (67%; 39 to 86%) | 37.5% | 1.70 (0.77 to 3.76) | 0.0% / 17.0 | 39.5 d |
| frt-pl-kio-reevaluate (control) | DEAD | 750 | 131 of 512 (26%; 22 to 30%) | 22.2% | 1.15 (0.92 to 1.43) | 0.8% / 29.22 | 116 d |
| frt-pl-kio-docs-change | PARTIAL | 180 | 29 of 121 (24%; 17 to 32%) | 23.1% | 1.04 (0.66 to 1.62) | 1.3% / 14.05 | 79 d |
| frt-pl-kio-uncancel (control 2) | PARTIAL | 104 | 23 of 78 (29%; 21 to 40%) | 23.5% | 1.25 (0.74 to 2.09) | 1.0% / 18.08 | 53 d |
| frt-cee-review-cancel-procedure-5 (pooled, 5 countries) | PROVEN | 144 | 60 of 130 (46%; 38 to 55%) | 16.6% | 2.74 (1.80 to 4.18) | 1.4% / 26.3 | 36 d |
| frt-cee-review-cancel-procedure (pooled, 4 countries) | PARTIAL | 88 | 34 of 81 (42%; 32 to 53%) | 19.1% | 2.16 (1.30 to 3.60) | 2.0% / 16.43 | 24 d |
| frt-cee-review-reevaluate (pooled control) | DEAD | 1,111 | 199 of 815 (24%; 22 to 27%) | 20.6% | 1.18 (0.99 to 1.42) | 1.0% / 22.93 | 108 d |

### Knob: how long we wait for the new call

Each cell is hits of predictions, hit rate and lift over random days (card numbers).

| Signal | 120 d | 240 d | 365 d |
|---|---|---|---|
| cz cancel-procedure | 26 of 69 (38%), lift 4.00 | 36 of 67 (54%), lift 3.72 | 36 of 62 (58%), lift 3.14 |
| cz cancel-procedure-ted | 20 of 51 (39%), lift 3.88 | 25 of 49 (51%), lift 2.72 | 26 of 45 (58%), lift 2.25 |
| cz cancel-act | 18 of 161 (11%), lift 1.13 | 29 of 150 (19%), lift 1.14 | 29 of 133 (22%), lift 0.90 |
| cz contract-ban | 2 of 10 (20%), lift 2.23 | 2 of 10 (20%), lift 1.38 | 1 of 7 (14%), lift 0.95 |
| si annul-procedure | 19 of 46 (41%), lift 4.15 | 20 of 43 (47%), lift 2.44 | 20 of 38 (53%), lift 2.38 |
| si annul-award | 18 of 108 (17%), lift 1.26 | 29 of 99 (29%), lift 1.35 | 35 of 90 (39%), lift 1.39 |
| sk cancel-procedure | 5 of 12 (42%), lift 3.88 | 5 of 12 (42%), lift 2.34 | 5 of 10 (50%), lift 2.06 |
| sk remove-unlawful-state | 18 of 166 (11%), lift 1.17 | 24 of 150 (16%), lift 0.91 | 27 of 134 (20%), lift 0.83 |
| hu annul-call | 2 of 19 (11%), lift 0.78 | 6 of 19 (32%), lift 1.27 | 8 of 18 (44%), lift 1.54 |
| hu annul-closing-decision | 4 of 54 (7%), lift 0.67 | 10 of 54 (19%), lift 0.93 | 13 of 54 (24%), lift 0.89 |
| pl annul-procedure | 3 of 8 (38%), lift 1.35 | 3 of 7 (43%), lift 1.19 | 4 of 6 (67%), lift 1.53 |
| pl annul-procedure-rulingday | 7 of 13 (54%), lift 1.80 | 8 of 12 (67%), lift 1.70 | 8 of 11 (73%), lift 1.49 |
| pl reevaluate | 86 of 633 (14%), lift 0.99 | 131 of 512 (26%), lift 1.15 | 131 of 412 (32%), lift 1.06 |
| pl docs-change | 25 of 148 (17%), lift 1.24 | 29 of 121 (24%), lift 1.04 | 33 of 94 (35%), lift 1.10 |
| pl uncancel | 20 of 88 (23%), lift 1.53 | 23 of 78 (29%), lift 1.25 | 22 of 64 (34%), lift 1.13 |
| cee cancel-procedure-5 | 49 of 136 (36%), lift 3.09 | 60 of 130 (46%), lift 2.74 | 63 of 116 (54%), lift 2.52 |
| cee cancel-procedure | 29 of 85 (34%), lift 2.98 | 34 of 81 (42%), lift 2.16 | 37 of 72 (51%), lift 2.17 |
| cee reevaluate | 127 of 959 (13%), lift 1.06 | 199 of 815 (24%), lift 1.18 | 205 of 690 (30%), lift 1.07 |

Lower end of the lift interval at 120 days (card): cz cancel-procedure 2.15, cz -ted 1.62, si annul-procedure 1.65, cee -5 1.85, cee 4-country 1.55.

After the cut date (card):
- **cz cancel-procedure:** 27 of 47 before 2024-09-01, 9 of 20 after; holds.
- **cz cancel-procedure-ted:** 19 of 34 before 2025-01-30, 6 of 15 after; holds.
- **cz cancel-act:** 12 of 105 before, 17 of 45 after.
- **si annul-procedure:** 13 of 30 before 2025-01-24, 7 of 13 after; holds.
- **si annul-award:** 23 of 69 before, 6 of 30 after.
- **cee cancel-procedure-5:** 45 of 91 before 2025-02-01, 15 of 39 after; holds.
- **cee cancel-procedure:** 25 of 57 before 2025-01-24, 9 of 24 after; holds.
- **cee reevaluate:** 137 of 570 before, 62 of 245 after.
- **pl reevaluate:** 89 of 358 before, 42 of 154 after.
- **pl docs-change:** 21 of 85 before, 8 of 36 after; does not hold. 37% of linked notices are not ahead of the signal.
- **sk remove-unlawful-state:** 19 of 105 before, 5 of 45 after; does not hold.
- **sk cancel-procedure, hu annul-call, pl annul-procedure (both files), cz contract-ban:** fewer than 10 on one side; too few to say.

### How the lists were built

- **Poland.** Every KIO judgment with outcome "uwzględnione" and a ruling day 2023-01 to 2026-10 from orzeczenia.uzp.gov.pl: 3,051 documents, 2,896 after merging duplicate uploads. Classes by operative part (own count):
  - A, "nakazuje unieważnienie postępowania": 26. Every automatic match was read and 5 removed.
  - B, annul the award and evaluate again: 2,189.
  - C, change the tender documents: 306.
  - U, the chamber reverses the buyer's own cancellation: 325.
  - Other: 50.
- **Czechia.** Two crawls of the UOHS decision collection, merged: 6,712 decisions. First-instance decisions that stand (own count): A "ruší zadávací řízení" 88; B single acts only 211; Z "ukládá zákaz plnění smlouvy" 16.
  - Second instance: no chairman's decision cancels a procedure itself. 280 chairman's decisions quash a first-instance decision; those first-instance decisions were removed by file number. 9 round-1 events fell out for that reason.
  - Of the 88 class A decisions, 75 were tied to a notice: 56 by the TED number in the decision, 16 by the national bulletin number in the decision, 2 by buyer id and title in the national bulletin, 1 by buyer id and object words. 13 could not be tied.
- **Czech national bulletin as extra corpus.** `lab/corpus_extra/w4frt-cz-vvz.jsonl` holds 8,265 calls published only in Věstník veřejných zakázek (vvz.nipez.cz API), 2019-01 to 2026-11. Buyers whose id never appears on TED are left out. The rows carry organisations only, no person fields. The main Czech file uses it; the "-ted" file does not.
- **Slovakia.** UVO list of upheld objections: 640 since 2016, 312 with legal force from 2022-12. Of those, 15 order the procedure cancelled (§ 175(1)(b)), 275 order the unlawful state removed (§ 175(1)(a)), 22 other.
  - The list gives the national bulletin mark. The UVO bulletin page of that notice gives the eForms procedure identifier, which ties it to TED; where it does not, buyer id and title words are used. (The bulletin page does not show the TED number itself.)
  - Tied: 14 of 15 class A (13 procedures; two decisions concern the same one) and 225 of 275 remedy orders (182 procedures in the file). 27 remedy orders concern below-threshold calls that are not on TED; 23 more could not be tied.
- **Hungary.** All 3,720 decisions of the Public Procurement Arbitration Board decided from 2020-12-01, with the decision file text (dontobizottsag.kozbeszerzes.hu). 541 have an annulling operative part: A, the call itself annulled, 133; B, the closing decision annulled, 268; other 140. Only 19 class A decisions are on TED (18 quote the TED number, 1 found by buyer name and object words). 114 are national procedures in the EKR system; 128 of the 133 name an EKR number.
- **Slovenia.** All 1,237 decisions of the review commission from 2020-07-01 (dkom.si). 477 have an annulling operative part: A, the procedure annulled as a whole, 81; B, the award decision annulled, 247; other 149. 47 of the 81 quote a TED number; 34 name only a national portal number. 10 of the 47 annul single lots, not the whole call. The site's own outcome filter is a loose tag, so the class is read from the operative part.
- **Classes are regular expressions on the operative parts** in every country (see `scripts/analyze_*.py`). Only the 26 Polish class A matches were all read by hand.
- **Join.** The challenged notice is looked up by its number, which gives buyer id, CPV, title and procedure id. A hit is a competition notice of the same buyer, in a different procedure, containing the three rarest word stems of the challenged title, published after the decision was public. Each event also carries the TED spellings of the buyer's name as aliases.
- **Bench behaviour with procedure ids (bench.py was not edited).** A signal that carries a procedure id never matches a tender whose procedure id is empty, because the "same procedure" test compares with an empty value. National bulletin calls and old-format TED notices have no procedure id.
  - First Czech run: 28 of 68, lift 3.29. I then left the national procedure number out of the events tied through the bulletin (none of them has a later form of the same procedure). Final card: 36 of 68, equal to my own count on closed windows. Audit of 28 Nov 22:15 UTC: the national bulletin file behind the three Czech cards started in 2019, two years before the TED corpus, which lowers the random-day baseline. Rows before 2021-01-04 were left out (6,166 of 8,265 kept) and the three cards scored again: cancel-procedure 36 of 68, 13.6%, lift 3.76 became 36 of 67, 13.9%, lift 3.72; cancel-act 29 of 153, 11.8%, lift 1.59 became 29 of 150, 16.9%, lift 1.14; contract-ban 2 of 10, 9.7%, lift 1.70 became 2 of 10, 13.2%, lift 1.38. Verdicts unchanged. All numbers in this part are the new cards. The first-run cards are kept in `data/cards_first_r2/`.
  - The opposite error also exists: an event without a procedure id lets the bench count a re-publication of the old procedure as a new call. `scripts/diag_repub.py` re-counts every file against the lab corpus. It flags none in the cancel-procedure files after the Slovak correction below. It flags 4 of 25 hits in the Czech control, 4 of 23 in the Slovak control and 11 of 184 in the pooled control. So the controls look slightly better than they are, which makes the contrast conservative. The check cannot see an old-format notice re-published in the new format for the first time (see Hungary).
- **Hand corrections.**
  - KIO class A: 5 automatic matches removed after reading all snippets.
  - UOHS: the object pattern for challenged notice 188074-2023 is the full title phrase (the three-stem pattern matched a call-centre purchase).
  - Bundle W4FRA0002 (KIO 3006/24) was changed from miss to hit to follow the bench.
  - Slovakia: decision 12514-6000/2025-OD concerns an order inside a dynamic purchasing system first published as 367756-2022. The event now carries the system's procedure id, so the bench no longer counts the 2026 re-publication as a new call. This moved the Slovak card from 6 to 5 of 12 and each pooled card down by one hit.
  - Slovakia: two bulletin TED numbers resolve to a notice without buyer data; those two control decisions are left out.
- **Dates, Poland.** KIO shows only the ruling day. Public day = ruling day + 40 d: the newest ruling online on the crawl day was 38 days old, and two archive captures show 42 and 45 days. Rulings uploaded more than 90 days late (the 2025 back-fill) are excluded. Scored 5 days later. The ruling-day file uses the day after the ruling was read out, scored 1 day later.
- **Dates, Czechia.** UOHS shows the legal-force day; that day, or a later upload day shown by the document id, is the public day. The newest final decision online on the crawl day was 6 days old. Scored 5 days later.
- **Dates, Slovakia.** The day the decision became final, as shown on the UVO list. Scored 5 days later.
- **Dates, Hungary and Slovenia: an assumed 7-day publication lag.** Hungary: public day = decision day, scored 7 days later; the only evidence is that on 2026-11-28 the newest listed decision was dated 2026-11-27. Slovenia: public day = the later of the decision day and the timestamp in the page id (same day for 957 of 1,237 pages), scored 7 days later; that the page is visible from its timestamp is an assumption. Neither lag was measured.
- All signal dates are marked "estimated".
- **No Hilma dates are used.** The countries are PL, CZ, SK, HU and SI. Every tender date comes from TED or the Czech national bulletin.
- **Crawling.** All crawls ended before the wave lead's rule of 20:50 UTC. The crawler scripts are now set to one worker; a 1-second pause between requests must be added before any re-run (only `sijob5/retry2.py` has it).

### frt-cz-uohs-cancel-procedure (PROVEN)

- **Where public:** https://uohs.gov.cz/cs/verejne-zakazky/sbirky-rozhodnuti.html, free, no login. One page per decision gives the operative part, the buyer with its company number, the TED or national bulletin number and the legal-force day. The median class A decision becomes final 18 days after it is issued (own count, 88 decisions).
- **Rule:** if UOHS cancels a tender procedure ("ruší zadávací řízení"), expect a new competition notice from the same buyer for the same object, in a new procedure, within 240 days of the decision becoming final.
- **Card:** 36 of 67 (54%), baseline 13.9%, lift 3.72 (2.00 to 6.91); matched buyers 0.3%; median lead 70 days (quartiles 25.5 and 134.5); 69% of hits come 30 days or more after the signal; 2 hits within 7 days. Holds after the cut date.
- **Own count (all 75):** 39 hits, 32 misses, 4 open. Median lead 75 days from the public day; 25 of the 39 came within 120 days, 10 within 30 days, 5 within 15 days. 3 hits are calls that exist only in the national bulletin. Audit read of all 39 hit bundles: same buyer in all; 36 are the same purchase, 2 are the same need under a narrower title (W4FRA0317, W4FRA0065), 1 is the next stage of the same project (W4FRA0067, taken out of the bundles).
- **By link (own count):** tied by TED number 28 hits of 56 (4 open); tied through the national bulletin 11 of 19.
- **Sector (own count, hits of all events):** construction 7 of 15; IT 4 of 12; medical 2 of 2; laboratory 1 of 1; transport 2 of 5; energy 0 of 1; other 23 of 39. Medical-device or instrument CPV (33, 38): 3 of 3, which is three cases, not a rate.
- **Year of the signal (own count):** 2020: 0 of 1; 2021: 8 of 10; 2022: 8 of 20; 2023: 5 of 8; 2024: 8 of 12; 2025: 6 of 15; 2026: 4 of 9 with 4 still open.
- **Round 1 finding, not recounted:** 42 of the 45 cancellations scored then fault the tender documents.
- **What a supplier would do:** read the decision, which names the unlawful tender condition. The buyer must fix that condition and publish again, typically in two to four months. Call the buyer when the decision becomes final.
- **What to tune:** the window. At 120 days the lift is 5.24 on 26 of 70; at 365 days the hit rate is 57%.
- **Who else can see it:** the parties get the first-instance decision about 18 days before it is final and public; everyone else reads the public collection. It is not on any tender portal.
- **What weakens it:**
  - Five own-count hits came less than 15 days after the public day; if the collection were two weeks slow, 34 of 75 would remain.
  - One hit is doubtful: S0233/2025/VZ, where "IV. etapa" was cancelled and "V. etapa" tendered (bundle W4FRA0067).
  - Decisions final before Feb 2024 are dated by legal-force day because the site was migrated then.
  - Whether matched-control buyers get their national-bulletin calls counted was not checked in detail; their rate is 0.3%, so it cannot change the verdict.

Worked cases:
1. **Fakultní nemocnice Hradec Králové, biochemical analyser line (hit, medical device).**
   - Saw: UOHS S0644/2024/VZ of 2024-11-18, final 2024-12-04, cancels the procedure for TED 254284-2024. https://uohs.gov.cz/cs/verejne-zakazky/sbirky-rozhodnuti/detail-22398.html
   - Predicted: a new call before 2025-08-01.
   - Happened: TED 96296-2025 on 2025-02-12, 70 days later. https://ted.europa.eu/en/notice/-/detail/96296-2025 (bundle W4FRA0061)
2. **Klatovská nemocnice, X-ray fluoroscopy and radiography unit (hit, medical device).**
   - Saw: S0341/2025/VZ of 2025-08-22, final 2025-09-09, cancels the procedure for TED 141286-2025. https://uohs.gov.cz/cs/verejne-zakazky/sbirky-rozhodnuti/detail-23164.html
   - Happened: TED 629196-2025 "… - II. vyhlášení" on 2025-09-25, 16 days later. https://ted.europa.eu/en/notice/-/detail/629196-2025 (bundle W4FRA0066)
3. **Město Studénka, modernisation of a community hall (hit, call only in the national bulletin).**
   - Saw: S0600/2022/VZ of 2023-02-07, final 2023-02-24, cancels the procedure for bulletin notice F2022-044611. https://uohs.gov.cz/cs/verejne-zakazky/sbirky-rozhodnuti/detail-18732.html
   - Happened: bulletin notice F2023-012449 "… - opakované řízení" on 2023-03-28, 32 days later. https://api.vvz.nipez.cz/api/submissions/search?formGroup=vz&data.evCisloZakazkyVvz=Z2023-012449 (bundle W4FRA0332)
4. **Národní muzeum, exhibition lighting (miss).** S0366/2020/VZ, final 2021-03-29. https://uohs.gov.cz/cs/verejne-zakazky/sbirky-rozhodnuti/detail-17244.html No new call in the corpus within 240 days (bundle W4FRA0307).
5. **Open prediction: Fakultní nemocnice u sv. Anny v Brně, continuous glucose monitoring sensors.** S0432/2026/VZ, final 2026-09-10, cancels the procedure for TED 285759-2026. https://uohs.gov.cz/cs/verejne-zakazky/sbirky-rozhodnuti/detail-24296.html No new call by 2026-11-27; the window closes 2027-05-08 (bundle W4FRA0089). Three more open: Hlavní město Praha (Smíchov terminal safety coordinator, W4FRA0090), Krajské ředitelství policie Středočeského kraje (network switches, W4FRA0091), Ministerstvo pro místní rozvoj (NIPEZ operation, W4FRA0092).

### frt-cz-uohs-cancel-procedure-ted (PROVEN)

The same rule on the 56 events tied by a TED number, scored without the extra corpus. Card: 25 of 49 (51%), baseline 18.1%, lift 2.72 (1.44 to 5.14), median lead 65 days, holds after the cut date. Own count: 28 hits, 24 misses, 4 open. It shows the Czech result does not depend on the national bulletin rows.

### frt-cz-uohs-cancel-act (control, PARTIAL)

Same collection, 170 procedures where only single acts were cancelled. Card: 29 of 150 (19%), baseline 16.9%, lift 1.14 (0.71 to 1.84). Own count: 28 hits. The procedure continues, so a new call is not clearly more likely than on a random day. Four of the card's hits are later notices of a procedure the buyer had already published (own check).

### frt-cz-uohs-contract-ban (PARTIAL)

16 decisions, 12 tied to a notice. Card: 2 of 10. Own count: 4 of 12. Keep as a watch list, not a signal. One case: Psychiatrická nemocnice Bohnice, cleaning services, S0298/2025/VZ final 2025-07-15 (https://uohs.gov.cz/cs/verejne-zakazky/sbirky-rozhodnuti/detail-23028.html), new call TED 604247-2025 on 2025-09-16 (https://ted.europa.eu/en/notice/-/detail/604247-2025), bundle W4FRA0113.

### frt-si-dkom-annul-procedure (PARTIAL)

- **Where public:** https://www.dkom.si/sl/revizijske-zadeve/odlocitve-dkom/, free, no login. One page per decision with the full text and the TED or national portal number.
- **Rule:** if the Slovenian review commission annuls a procedure as a whole, expect a new competition notice from the same buyer for the same object within 240 days.
- **Card:** 20 of 43 (47%), baseline 18.4%, lift 2.44 (1.23 to 4.83); matched buyers 0.9%; holds after the cut date. The only failed check is lead time: median 21 days (quartiles 12 and 31.5); 30% of hits come 30 days or more after the signal; 3 hits within 7 days.
- **Own count (all 47):** 21 hits, 23 misses, 3 open. 12 of the 21 came within 30 days of the public day.
- **Sector (own count):** medical 3 of 8; laboratory 1 of 2; IT 5 of 13; construction 3 of 6; energy 1 of 1; transport 1 of 5; other 7 of 12.
- **What a supplier would do:** be ready at once. Half of the new calls come within about four weeks, so the useful moment is the review application, not the decision (see `IDEAS.md`).
- **What to tune:** a 120-day window gives lift 4.15 on 19 of 46; the lead does not change.
- **Who else can see it:** the parties, then anyone reading dkom.si. Not on a tender portal.
- **What weakens it:** the 7-day lag is assumed; with a longer real lag several of the fast hits would not be ahead. 10 of the 47 events annul single lots. 34 whole-procedure annulments are national-portal procedures and are not scored.

Worked cases:
1. **Splošna bolnišnica Slovenj Gradec, dialysis equipment rental with consumables (hit, medical device).**
   - Saw: DKOM 018-056/2022 of 2022-06-28, annuls the procedure for TED 40145-2022. https://www.dkom.si/sl/revizijske-zadeve/odlocitve-dkom/2022062811134995/
   - Predicted: a new call before 2023-02-23.
   - Happened: TED 405839-2022 on 2022-07-26, 28 days later. https://ted.europa.eu/en/notice/-/detail/405839-2022 (bundle W4FRA0538)
2. **Open prediction: Agencija Republike Slovenije za okolje, air-quality measuring equipment (instrument).** DKOM 018-109/2026 of 2026-08-19, TED 273444-2026. https://www.dkom.si/sl/revizijske-zadeve/odlocitve-dkom/2026081914163886/ The window closes 2027-04-16 (bundle W4FRA0575).

### frt-si-dkom-annul-award (control, PARTIAL)

247 decisions annul only the award decision; 127 tied to TED, 123 procedures in the file. Card: 29 of 99 (29%), baseline 21.5%, lift 1.35 (0.84 to 2.19), median lead 84 days. Own count: 29 hits.

### frt-sk-uvo-cancel-procedure (PARTIAL)

- **Where public:** https://www.uvo.gov.sk/dohlad/namietky/prehlad-rozhodnuti-o-namietkach-vseobecna-agenda, free, no login. The list gives buyer, object, bulletin mark, legal basis and the day the decision became final, with the decision file.
- **Rule:** if UVO orders a buyer to cancel the procedure used (§ 175(1)(b)), expect a new competition notice from the same buyer for the same object within 240 days of the decision becoming final.
- **Card:** 5 of 12 (42%), baseline 15.4%, lift 2.34 (0.63 to 8.77); median lead 16 days. Failed checks: fewer than 30 signals, both lift intervals, lead time, and 25% of linked signals have their only tender on or before the signal.
- **Own count (all 13):** 5 hits, 7 misses, 1 open; equal to the card on closed windows.
- **Sector (own count):** medical 1 of 1; transport 1 of 2; IT 0 of 4; construction 0 of 1; other 3 of 5.
- **What a supplier would do:** the same as in Czechia, but faster: three of the five new calls came within 30 days.
- **What to tune:** nothing yet; the list grows by about four decisions a year.
- **Who else can see it:** the parties; then anyone reading the UVO list.
- **What weakens it:** n=12. The final day is late for some buyers (see the open case).

Worked cases:
1. **Ministerstvo zdravotníctva Slovenskej republiky, stationary angiography X-ray system and ultrasound device (hit, medical device).**
   - Saw: UVO 5896-6000/2024-OD, final 2024-04-23, challenged notice TED 672946-2023. https://www.uvo.gov.sk/dohlad/namietky/prehlad-rozhodnuti-o-namietkach-vseobecna-agenda/rozhodnutie-download/14017?cHash=c9a394905ea90c1f51dde60f9d895279
   - Predicted: a new call before 2024-12-19.
   - Happened: TED 327597-2024 on 2024-06-04, 42 days later. https://ted.europa.eu/en/notice/-/detail/327597-2024 (bundle W4FRA0424)
2. **Open, one case: Obec Sačurov, school kitchen equipment.** UVO 14559-6000/2026, final 2026-09-17, challenged notice TED 491250-2026. The buyer published the new procedure on 2026-09-09, eight days before the decision became final, so the signal was late for it. The bench will count a later notice of that procedure (TED 710612-2026 of 2026-10-14) as a hit when the window closes (bundle W4FRA0420).

### frt-sk-uvo-remove-unlawful-state (control, PARTIAL)

Card: 24 of 150 (16%), baseline 17.6%, lift 0.91 (0.55 to 1.50); does not hold after the cut date; 24% of linked signals are not ahead. Own count: 21 hits. Four of the card's hits are later notices of an already published procedure (own check).

### frt-hu-kdb-annul-call (PARTIAL)

- **Where public:** https://dontobizottsag.kozbeszerzes.hu/, free, no login. The list gives the day received and the day decided for each case, with the decision file.
- **Rule:** if the Hungarian Arbitration Board annuls the call itself, expect a new competition notice from the same buyer for the same object within 240 days.
- **Card:** 6 of 19 (32%), baseline 24.3%, lift 1.27 (0.48 to 3.38); median lead 137.5 days; at 365 days 8 of 18, lift 1.54.
- **Own count (all 19):** 6 hits, 13 misses.
- **Sector (own count):** medical 2 of 3; construction 0 of 5; transport 0 of 1; other 4 of 10.
- **What a supplier would do:** nothing on this evidence. The new call, where it comes, comes after four to five months.
- **What to tune:** the corpus, not the window: the EKR notice list would lift n from 19 to about 130 (see Not done).
- **Who else can see it:** the parties; anyone reading the Board's site. The Board also publishes its hearing calendar and the list of review applications before it decides.
- **What weakens it:**
  - Two of the six hits are doubtful on reading the titles (own reading). Bundle W4FRA0495 is a 2021 dynamic purchasing system that appears again in 2024 with the same title and no deadline; it is probably a re-publication, not a new call. Bundle W4FRA0483 has a different object title.
  - The 7-day lag is assumed.
  - Court challenges of the decisions were not followed.

Worked case:
- **Érd Megyei Jogú Város Önkormányzata, joint IT purchase (hit).**
  - Saw: decision D.489/2023 of 2024-01-09, challenged notice TED 512937-2023. https://dontobizottsag.kozbeszerzes.hu/adatbazis/keresesek/dontobizottsag/13574/reszletek/
  - Predicted: a new call before 2024-09-05.
  - Happened: TED 319695-2024 on 2024-05-30, 142 days later. https://ted.europa.eu/en/notice/-/detail/319695-2024 (bundle W4FRA0494)
- One medical case: decision D.398/2024 of 2024-08-06 on a teaching hospital's laboratory reagents (TED 433141-2023); a new call for one lot, TED 563777-2024, on 2024-09-19, 44 days later (bundle W4FRA0497).

### frt-hu-kdb-annul-closing-decision (control, PARTIAL)

268 decisions annul the closing decision; 63 tied to TED, 56 procedures in the file. Card: 10 of 54 (19%), baseline 20.0%, lift 0.93 (0.44 to 1.98). Own count: 10 hits in the bundle sample.

### frt-pl-kio-annul-procedure (PARTIAL)

- **Where public:** https://orzeczenia.uzp.gov.pl/, free, no login. The text appears about 40 days after the ruling day; the site shows no upload day.
- **Rule:** if KIO orders a procedure annulled, expect a new competition notice from the same buyer for the same object within 240 days of the ruling text being public.
- **Card:** 3 of 7 (43%), baseline 34.8%, lift 1.19 (0.36 to 3.97), median lead 25 days.
- **Own count (all 9):** 5 buyers have a notice of a new procedure after the estimated public day, 4 do not.
- **Timing (own count):** counted from the ruling day, 6 of 9 re-tendered within 240 days. Four of those 6 published before the text was online, 11 to 45 days after the ruling.
- **One bench hit is of that kind.** For KIO 3006/24 the new procedure's first notice came 5 days after the estimated public day; the bench counts a later notice of the same new procedure.
- **Sector (own count):** other 3 of 6 (waste, cleaning, catering); IT 1 of 2; transport 0 of 1. No medical-device case.
- **What a supplier would do:** nothing with the ruling text, which is too late.
- **Who else can see it:** the parties on the ruling day; the public about 40 days later.

### frt-pl-kio-annul-procedure-rulingday (PARTIAL)

- **Where public:** the case-progress page https://wokanda.uzp.gov.pl/odwolania/kio-N-YY shows buyer, object, day filed, hearing day, the day the ruling is read out and, from the next day, "upheld / dismissed". The order itself is not on a public page until the text.
- **Rule:** if KIO orders a procedure annulled, expect a new competition notice from the same buyer for the same object within 240 days of the day after the ruling was read out.
- **Card:** 8 of 12 (67%), baseline 37.5%, lift 1.70 (0.77 to 3.76); median lead 39.5 days. Failed checks: fewer than 30 signals and both lift intervals.
- **Own count (all 14):** 8 hits, 6 misses. The file has 14 events because rulings whose text was uploaded late are kept.
- **Live check of the 14 progress pages (own count, `data/pl_progress_check.json`):** 13 show "upheld" (10 in full, 3 in part). 1 shows "dismissed" (KIO 3006/24) although the text orders annulment. Rulings came 11 to 52 days after filing (median 32) and 1 to 11 days after the hearing.
- **Sector (own count):** IT 2 of 3; laboratory 1 of 1; transport 0 of 1; other 5 of 9.
- **What a supplier would do:** read the hearing list daily. "Appeal upheld against buyer X on object Y" is visible about 40 days before the text. An appeal filed before the bid deadline is an appeal against the tender documents, the type that ends in annulment or a changed call.
- **What to tune:** nothing; n=12.
- **Who else can see it:** the parties know the order on the day; others see only the outcome word.
- **What weakens it:** the class (annul the procedure) is known only from the later text, so this card is an upper bound for what the progress page gives. One of 14 pages was wrong. One own-count hit has a different object title (bundle W4FRA0473).

Worked cases:
1. **Wielospecjalistyczny Szpital Powiatowy S.A., Tarnowskie Góry, hospital cleaning (hit).**
   - Saw: KIO 264/23 read out on 2023-02-14 (signal day 2023-02-15), orders the procedure for TED 693134-2022 annulled. https://orzeczenia.uzp.gov.pl/Home/Details/19069
   - Happened: TED 175232-2023 on 2023-03-24, 37 days after the signal day and before the text was online. https://ted.europa.eu/en/notice/-/detail/175232-2023 (bundle W4FRA0469)
2. **Izba Administracji Skarbowej w Olsztynie, modernisation of a large X-ray scanner for vehicles and containers (hit, instrument).**
   - Saw: KIO 3684/23 read out on 2023-12-28 (signal day 2023-12-29), TED 534286-2023. https://orzeczenia.uzp.gov.pl/Home/Details/24693
   - Happened: TED 367738-2024 on 2024-06-21, 175 days later. https://ted.europa.eu/en/notice/-/detail/367738-2024 (bundle W4FRA0472)

### Polish controls

- **frt-pl-kio-reevaluate (DEAD):** card 131 of 512 (26%), baseline 22.2%, lift 1.15. Own count 142 of 750. Sector (own count): construction 23 of 216; IT 10 of 71; medical (CPV 33, 85) 9 of 43; laboratory 1 of 5; transport 9 of 27; energy 2 of 11; other 88 of 377.
- **frt-pl-kio-docs-change (PARTIAL):** card 29 of 121 (24%), lift 1.04. Own count 25 of 180. The call is corrected and continues; the useful fact for a bidder is the new deadline, not a new tender.
- **frt-pl-kio-uncancel (PARTIAL):** card 23 of 78 (29%), lift 1.25. Own count 25 of 104. The 120-day setting reaches lift 1.53 on 20 of 88, with a lower end of 0.82.

### Pooled cards

- **frt-cee-review-cancel-procedure-5 (PROVEN).** Rule: if a review body in PL, CZ, SK, HU or SI cancels a whole procedure, expect a new call from the same buyer for the same object within 240 days. Card: 60 of 130 (46%), baseline 16.6%, lift 2.74 (1.80 to 4.18); matched buyers 1.4%; median lead 36 days; 55% of hits come 30 days or more after the signal; 8 hits within 7 days; holds after the cut date.
- **frt-cee-review-cancel-procedure (PARTIAL).** The same without Czechia. Card: 34 of 81 (42%), baseline 19.1%, lift 2.16 (1.30 to 3.60); holds after the cut date. The only failed check is the median lead of 24 days.
- **frt-cee-review-reevaluate (DEAD, control).** PL, SK, HU, SI "re-evaluate" orders. Card: 199 of 815 (24%), baseline 20.6%, lift 1.18 (0.99 to 1.42).
- **Scoring dates:** all pooled events are scored 7 days after the public day.
- **What weakens the pooled cards:** the Czech events carry the PROVEN verdict; the two doubtful Hungarian hits are inside both cancel-procedure counts.

Country split of the pooled cancel-procedure files (own count, hits of all events, open windows included):

| Country | Body | Decisions with an annulling order | "Cancel the whole procedure" | Tied to a notice | Own count | Country card |
|---|---|---|---|---|---|---|
| Czechia | UOHS | 315 | 88 | 75 (56 by TED number) | 39 of 75 (28 of 56 by TED number) | PROVEN, 54% vs 13.9% |
| Slovenia | DKOM | 477 | 81 | 47 | 21 of 47 | PARTIAL, 47% vs 18.4% |
| Slovakia | UVO | 312 since 2022-12 | 15 | 13 procedures | 5 of 13 | PARTIAL, 42% vs 15.4% |
| Hungary | KDB | 541 | 133 | 19 | 6 of 19 | PARTIAL, 32% vs 24.3% |
| Poland | KIO | 2,896 upheld | 26 | 9 timely (14 from the ruling day) | 5 of 9 (8 of 14) | PARTIAL, 43% vs 34.8% |

### Evidence bundles and pairs

All 780 bundles pass `evlib.validate_bundle` (own check). Bundle outcomes follow the own count, so they include open windows and can differ from the card's closed-window count.

| Signal | Bundles | Hits | Misses | Open | Coverage |
|---|---|---|---|---|---|
| frt-cz-uohs-cancel-procedure | 74 | 38 | 32 | 4 | every event but one hit taken out in the audit (W4FRA0067, next stage of the project) |
| frt-cz-uohs-cancel-procedure-ted | 55 | 27 | 24 | 4 | every event (copies); the same hit taken out |
| frt-cz-uohs-cancel-act | 43 | 28 | 10 | 5 | all hits + sample |
| frt-cz-uohs-contract-ban | 12 | 4 | 8 | 0 | every event |
| frt-si-dkom-annul-procedure | 47 | 21 | 23 | 3 | every event |
| frt-si-dkom-annul-award | 44 | 29 | 10 | 5 | all hits + sample |
| frt-sk-uvo-cancel-procedure | 13 | 5 | 7 | 1 | every event |
| frt-sk-uvo-remove-unlawful-state | 36 | 21 | 10 | 5 | all hits + sample |
| frt-hu-kdb-annul-call | 18 | 5 | 13 | 0 | every event but one hit taken out in the audit (another object: ammunition clearance against an earthworks framework) |
| frt-hu-kdb-annul-closing-decision | 22 | 10 | 10 | 2 | sample |
| frt-pl-kio-annul-procedure | 9 | 5 | 4 | 0 | every event |
| frt-pl-kio-annul-procedure-rulingday | 14 | 8 | 6 | 0 | every event |
| frt-pl-kio-reevaluate | 18 | 10 | 8 | 0 | sample |
| frt-pl-kio-docs-change | 10 | 5 | 5 | 0 | sample |
| frt-pl-kio-uncancel | 10 | 5 | 5 | 0 | sample |
| frt-cee-review-cancel-procedure-5 | 142 | 63 | 71 | 8 | every event (copies); 2 hits taken out in the audit |
| frt-cee-review-cancel-procedure | 87 | 36 | 47 | 4 | every event (copies); 1 hit taken out in the audit |
| frt-cee-review-reevaluate | 120 | 70 | 38 | 12 | copies of the country samples |

- Bundles are under `/bulk3/runs/prompthack-viran/evidence/<signal>/<case>/`; the case-id registry is `data/case_ids.json`.
- Bundle W4FRA0002 (KIO 3006/24) was changed from miss to hit to follow the bench; the note inside explains it.
- `pairs.csv` has 368 pairs, all own-count hits of the 14 country files: Poland 205, Czechia 71, Slovenia 50, Slovakia 26, Hungary 16. 36 rows are medical-device or instrument purchases. `tender_verified` is "yes" for the 196 whose tender text was opened for a bundle.

### Not done

- **Croatia, Romania, Lithuania, Estonia:** mapped, not crawled. Croatia's outcome sits only inside the decision files; cnsc.ro did not answer; Lithuania returned HTTP 403; Estonia is a single-page application.
- **National corpora that would raise n:** Hungary's EKR notice list (114 of 133 "call annulled" decisions), Slovenia's national portal (34 of 81), the Slovak bulletin (27 control decisions and 1 cancel decision below threshold), Poland's BZP (12 of 26 class A rulings quote no TED notice found in the corpus).
- **Czechia:** 13 of 88 cancel decisions could not be tied to any notice.
- **Dating:** the 7-day lag for Hungary and Slovenia is assumed, not measured.
- **Doubtful hits** (two Hungarian, one Czech, one Polish ruling-day) were flagged by reading titles; they were not removed and the cards were not re-run.
- **Polish ruling day:** no file was built from the progress pages alone, so the lift of "appeal upheld" without knowing the order is not measured.
- **Controls:** the re-publication hits found by `scripts/diag_repub.py` were not removed from the control files.


---

## Part 2b. Review-body annulments, Nordics and West (sub-lane W4FRB)

"Card" means scored by the bench with baselines (final cards in hackathon/lab/cards/w4/, written 19:33 to 21:21 UTC on 28 Nov 2026). "Own count" means my stricter matcher (exact buyer or national id, 365 closed days, no baseline). Nothing is estimated.

### Result (short)

- A review body ends a tender in one of two ways. Either the call documents were unlawful and the buyer must publish again, or only the scoring was wrong and the buyer may re-score the bids it has.
- The first class predicts a new call. The second does not.
- Spain proves it. Card: documents annulled 96 of 272 = 35% against 11% for the same buyers on random days, lift 3.17, median lead 144 days. Card: award or exclusion annulled 36 of 550 = 7%, lift 0.61.
- The rule travels. Card, four countries pooled: 171 of 472 = 36% against 17%, lift 2.07, lead 144 days. The pooled control is dead: 80 of 696 = 11%, lift 0.88. Spain is 400 of the 645 pooled events.
- Finland shows the same split at a higher level but stays PARTIAL: card 45 of 73 = 62% against 38%, lift 1.61 (lower end 1.14; the bar is 1.2).
- Denmark is too small to tell (card 8 of 37). Norway does not separate the classes on its complete national list. Sweden's fines for illegal direct awards do not beat chance on TED. Germany has no file.
- One Spanish control also passed: "documents appeal not admitted" (card 57 of 305 = 19% against 6%). The reason is in section 9.

### Scoreboard (all card numbers, 365-day setting)

| File | Verdict | n | Came true | Same buyers, random days | Lift (95% range) | Median lead |
|---|---|---|---|---|---|---|
| frt-es-pliegos-annulled | PROVEN | 272 | 96 = 35% | 11.0% | 3.17 (2.19-4.60) | 144 d |
| frt-es-pliegos-inadmitted | PROVEN | 305 | 57 = 19% | 6.2% | 2.94 (1.81-4.79) | 152 d |
| frt-es-pliegos-dismissed (control) | PARTIAL | 161 | 22 = 14% | 12.8% | 1.07 (0.62-1.86) | 110 d |
| frt-es-award-annulled (control) | DEAD | 550 | 36 = 7% | 10.7% | 0.61 (0.41-0.91) | 172.5 d |
| frt-es-award-dismissed (control) | DEAD | 1,472 | 83 = 6% | 10.3% | 0.55 (0.42-0.71) | 167 d |
| frt-review-new-competition-ordered | PROVEN | 472 | 171 = 36% | 17.4% | 2.07 (1.65-2.61) | 144 d |
| frt-review-reevaluation-ordered (control) | DEAD | 696 | 80 = 11% | 13.1% | 0.88 (0.66-1.16) | 110.5 d |
| frt-fi-mao-newcall | PARTIAL | 73 | 45 = 62% | 38.1% | 1.61 (1.14-2.26) | 126 d |
| frt-fi-mao-reeval (control) | PARTIAL | 36 | 14 = 39% | 28.1% | 1.36 (0.71-2.60) | 71 d |
| frt-fi-mao-cancel-upheld | PARTIAL | 20 | 8 = 40% | 14.7% | 2.47 (0.82-7.38) | 70.5 d |
| frt-fi-mao-annul-all | PARTIAL | 125 | 63 = 50% | 32.0% | 1.57 (1.15-2.13) | 121 d |
| frt-fi-mao-dismissed (control) | DEAD | 268 | 49 = 18% | 31.4% | 0.58 (0.43-0.79) | 124 d |
| frt-dk-klfu-annulled | PARTIAL | 37 | 8 = 22% | 21.1% | 1.02 (0.44-2.37) | 102.5 d |
| frt-dk-klfu-dismissed (control) | DEAD | 102 | 12 = 12% | 25.6% | 0.47 (0.25-0.87) | 158 d |
| frt-no-kofa-brudd-call | PARTIAL | 104 | 29 = 28% | 24.2% | 1.15 (0.73-1.81) | 98 d |
| frt-no-kofa-brudd-eval (control) | PARTIAL | 94 | 27 = 29% | 23.8% | 1.20 (0.75-1.93) | 81 d |
| frt-no-kofa-no-brudd (control) | DEAD | 178 | 41 = 23% | 24.6% | 0.94 (0.65-1.36) | 108 d |
| frt-no-kofa-illegal-direct-award | PARTIAL | 50 | 8 = 16% | 10.0% | 1.54 (0.57-4.19) | 109 d |
| frt-no-kofa-ida-rejected (TED only, not re-scored) | PARTIAL | 61 | 4 = 7% | 0.5% | 5.47 (0.54-55.93) | 351.5 d |
| frt-se-kkv-illegal-direct-award | PARTIAL | 67 | 7 = 10% | 12.1% | 0.87 (0.35-2.18) | 208 d |
| frt-se-kkv-supervision (control) | PARTIAL | 46 | 2 = 4% | 6.1% | 0.76 (0.15-3.73) | 288.5 d |

The random-day baseline is high in Finland because the join asks for the words of one specific purchase. A random year of the same buyer often contains the original call or the re-tender itself. The class-to-class comparison is the cleaner one.

### Knob: how long we wait for the new call (card numbers)

| File | 180 days | 365 days | 540 days |
|---|---|---|---|
| frt-es-pliegos-annulled | 68 of 310 = 22%, lift 3.56, lead 96.5 d | 96 of 272 = 35%, lift 3.17 | 89 of 243 = 37%, lift 2.19 |
| frt-es-pliegos-inadmitted | 41 of 347 = 12%, lift 2.44 | 57 of 305 = 19%, lift 2.94 | 61 of 279 = 22%, lift 2.61 |
| frt-es-pliegos-dismissed | 14 of 190 = 7%, lift 1.00 | 22 of 161 = 14%, lift 1.07 | 17 of 135 = 13%, lift 0.90 |
| frt-es-award-annulled | 23 of 624 = 4%, lift 0.66 | 36 of 550 = 7%, lift 0.61 | 42 of 491 = 9%, lift 0.57 |
| frt-es-award-dismissed | 55 of 1,645 = 3%, lift 0.60 | 83 of 1,472 = 6%, lift 0.55 | 93 of 1,273 = 7%, lift 0.51 |
| frt-review-new-competition-ordered | 126 of 533 = 24%, lift 2.38, lead 94 d | 171 of 472 = 36%, lift 2.07 | 155 of 414 = 37%, lift 1.42 |
| frt-review-reevaluation-ordered | 59 of 792 = 7%, lift 1.10 | 80 of 696 = 11%, lift 0.88 | 87 of 620 = 14%, lift 0.76 |
| frt-fi-mao-newcall | 30 of 82 = 37%, lift 1.52, lead 86 d | 45 of 73 = 62%, lift 1.61 | 41 of 64 = 64%, lift 1.17 |
| frt-fi-mao-reeval | 14 of 45 = 31%, lift 1.77 | 14 of 36 = 39%, lift 1.36 | 13 of 28 = 46%, lift 1.29 |
| frt-fi-mao-cancel-upheld | 8 of 25 = 32%, lift 2.30 | 8 of 20 = 40%, lift 2.47 | 8 of 15 = 53%, lift 2.45 |
| frt-fi-mao-annul-all | 48 of 147 = 33%, lift 1.74 | 63 of 125 = 50%, lift 1.57 | 58 of 106 = 55%, lift 1.26 |
| frt-fi-mao-dismissed | 42 of 298 = 14%, lift 0.76 | 49 of 268 = 18%, lift 0.58 | 48 of 225 = 21%, lift 0.57 |
| frt-dk-klfu-annulled | 8 of 39 = 21%, lift 2.09 | 8 of 37 = 22%, lift 1.02 | 9 of 35 = 26%, lift 0.72 |
| frt-dk-klfu-dismissed | 7 of 121 = 6%, lift 0.44 | 12 of 102 = 12%, lift 0.47 | 13 of 90 = 14%, lift 0.42 |
| frt-no-kofa-brudd-call | 28 of 116 = 24%, lift 1.53 | 29 of 104 = 28%, lift 1.15 | 22 of 86 = 26%, lift 0.95 |
| frt-no-kofa-brudd-eval | 21 of 108 = 19%, lift 1.30 | 27 of 94 = 29%, lift 1.20 | 28 of 85 = 33%, lift 0.98 |
| frt-no-kofa-no-brudd | 30 of 203 = 15%, lift 0.88 | 41 of 178 = 23%, lift 0.94 | 39 of 159 = 25%, lift 0.72 |
| frt-no-kofa-illegal-direct-award | 6 of 54 = 11%, lift 1.44 | 8 of 50 = 16%, lift 1.54 | 9 of 50 = 18%, lift 1.36 |
| frt-no-kofa-ida-rejected | 0 of 72 | 4 of 61 = 7%, lift 5.47 | 3 of 52 = 6%, lift 2.06 |
| frt-se-kkv-illegal-direct-award | 2 of 77 = 3%, lift 0.55 | 7 of 67 = 10%, lift 0.87 | 9 of 61 = 15%, lift 0.91 |
| frt-se-kkv-supervision | 0 of 47 | 2 of 46 = 4%, lift 0.76 | 2 of 44 = 5%, lift 0.67 |

For the two proven Spanish cards and the pooled card the lift is highest at 180 days and the hit rate highest at 365 to 540 days. 365 days is the balanced setting.

### How the lists were built

**Class.** The class is always the review body's own remedy or its own structured field, never my guess about the outcome.

**Finland.** Market Court rulings from markkinaoikeus.fi (2025-26) and finlex.fi (2021-24): 719 procurement rulings. The court says in one sentence how the error can be corrected ("new competition" or "new evaluation"). Finlex lists only 11 procurement rulings for 2022, so 2022 is missing at the source. 128 rulings have no object the parser could read and are left out.

**Finland, the Hilma index trap.**
- Check: none of my Finnish tender dates is a correction date. The lab Hilma file (56,946 calls) holds no corrected version at all. All 70 Hilma tenders my matcher used are first publications, dated by their publication date (own count).
- The other side of the trap did apply. The lab file leaves out every call that was later corrected. I added them back, dated by their first publication: 12,952 calls 2021-2026, recovered by lane w3-finland-deep. The file is lab/corpus_extra/w4frt-fi-hilma-calls-all.jsonl. The object rule did not change.
- I re-scored the five Finnish cards on it. Before and after (card numbers):
  - New competition: 40 of 73, lift 1.42 (1.00-2.03), lead 139 d → 45 of 73, lift 1.61 (1.14-2.26), lead 126 d.
  - New evaluation: 14 of 36, lift 1.44 → 14 of 36, lift 1.36.
  - Cancellation upheld: 8 of 20, lift 2.35 → 8 of 20, lift 2.47.
  - All annulments: 58 of 125, lift 1.49 → 63 of 125, lift 1.57.
  - Dismissed: 46 of 267, lift 0.58 → 49 of 268, lift 0.58.
- Bundles: two "miss" bundles were wrong after this and were removed (MAO:575/2025, MAO:49/2021; a first publication shows the call). One hit (W4FRBFAO1442023) had its call first published 25 days before the notice in the bundle: lead 45 days, not 70; noted in the bundle and in pairs.csv. In 21 other Finnish pairs the bundle shows the TED notice, published 1 to 3 days after Hilma; left as they are.

**Denmark.** Klagenævnet for Udbud, klfu.naevneneshus.dk, full text: 233 material rulings since 2021. Scored on TED only. udbud.dk has an open API, but its history starts in 2023 and paging stops near 8,000 of 26,446 rows, so there is no complete 2021-2026 national list and the Danish cards were not re-scored.

**Norway.** KOFA, klagenemndssekretariatet.no: all 5,043 cases from the site's open feed; case pages for the 917 cases from 2020-2026 that mention a breach, fine, direct award or cancellation. Round 2 added Doffin as an extra corpus: lab/corpus_extra/w4frt-no-doffin.jsonl, 62,984 national calls 2021-2026, marked complete. Four of the five KOFA cards are scored on Doffin plus TED. The fifth (ida-rejected) is still TED only.

**Sweden.** Konkurrensverket lists 488 supervision cases. 88 court applications for a fine for an illegal direct award and 53 supervision decisions carry a public buyer and an object. Scored on TED only. Sweden has no open national list of calls below the EU thresholds, and I found no open list of administrative-court review rulings.

**Spain.**
- TACRC, the central tribunal, could not be reached: its site timed out or refused from the box, from three proxy exits, from Fly and through the fetch tool. Nothing from TACRC is in any file.
- In the files: three regional tribunals, every resolution they list for 2021-2026. TARCJA (Andalusia) 4,331 resolutions. TACP (Community of Madrid) 2,717 listed, 2,711 texts read. TCCSP (Catalonia) 2,766 listed, 2,331 with a readable opening paragraph.
- Class for Andalusia comes from the tribunal's own fields "Acto recurrido" and "Tipo de resolución". For Madrid and Catalonia it is read from the opening paragraph and the operative part. On Andalusia, where both exist, my reading agrees with the tribunal's fields for 3,495 of 4,150 on the act and 4,032 of 4,331 on the outcome (own count).
- One event per procurement and class: 6,479 resolutions with a buyer and an object became 5,657 events (Andalusia 3,016, Catalonia 1,855, Madrid 786). A procurement whose documents were annulled is taken out of the control classes.
- Object join: every one of the up to three rarest word stems of the contract title must be in the call text. Generic administrative words and the buyer's own name are not used. An earlier looser rule gave one false pair; I deleted those bundles and rebuilt them.
- Catalan titles. The Catalan tribunal writes in Catalan; the same buyers' TED notices are in Spanish. With Catalan words the matcher found the original call for 7 of 114 annulled-documents cases. A language model (Claude Haiku) put the 1,982 Catalan contract titles into Spanish. Only the object words come from that wording; the event text is the tribunal's own. After that the original call is found for 35 of 91 (Andalusia: 97 of 162). Own counts.
- Scored on TED only, so follow-up calls below the EU thresholds are missed. The hit rates are lower bounds.

**Germany: no file.** The Bundeskartellamt database lists 1,795 procurement decisions of the federal chambers with the outcome. The published texts black out the buyer and the notice number. Without the buyer there is no organisation join. I did not check the state chambers.

**Crawl manners.** Until 20:51 UTC the Madrid crawl ran two workers. After the wave lead's rule I stopped it and finished it one request at a time, one second apart, with back-off. The Andalusia, Catalonia, Konkurrensverket and udbud.dk crawls had finished before the rule and ran with 4 to 8 parallel workers; rerun them one request at a time. Heavy runs used the lane lock with 4 threads. Scoring ran only through bench_fly.sh.

**People.** The appellant is never stored in any Spanish file. The Spanish bundle text is my own extract from the word "contra" on, which leaves out who appealed. All files were scanned for names, initials and e-mail addresses: none found.

### Finland: the classes side by side (2021 to Nov 2026)

| Class | Card: hits of n | Card: same buyers, random days | Own count |
|---|---|---|---|
| New competition ordered | 45 of 73 = 62% | 38% | 40 of 73 = 55% |
| New evaluation ordered | 14 of 36 = 39% | 28% | 15 of 38 = 39% |
| Buyer's own cancellation upheld | 8 of 20 = 40% | 15% | 9 of 20 = 45% |
| Appeal dismissed | 49 of 268 = 18% | 31% | 55 of 269 = 20% |
| Lapsed or inadmissible | not scored | – | 9 of 34 = 26% |
| Direct award annulled or penalised | not scored | – | 1 of 11 = 9% |

### 1. `frt-fi-mao-newcall`

- **Verdict:** PARTIAL. It fails only the random-day lift check (lower end 1.14; the bar is 1.2).
- **Where public:** markkinaoikeus.fi and finlex.fi, free, published the day the ruling is given.
- **Rule:** if the court annuls an award and says only a new competition can correct the error, expect a new call from the same buyer for the same object within 365 days.
- **Signals:** 108 rulings; 87 have a readable object; 73 have a closed window.
- **Result (card):** 45 of 73 = 62%. Baselines 38.1% (random days) and 7.1% (matched buyers); lifts 1.61 and 7.98. Median lead 126 days (middle half 81-216).
- **Time split (card)** at 20 Dec 2024: before 35 of 52, after 10 of 21; holds.
- **Sectors (own count, 40 of 73):** medical 6 of 8, lab 0 of 1, construction 12 of 17, IT 5 of 10, transport 5 of 7, services 10 of 21, energy 1 of 1, other 1 of 8. Finland only.
- **By year (own count):** 2021 8 of 13, 2023 8 of 17, 2024 16 of 22, 2025 8 of 21.
- **Worked case 1 (bundle W4FRBFAO4892024):**
  - Saw: 5 Sep 2024, MAO:489/2024, Sansia Oy, medicine-dispensing robot service (https://www.finlex.fi/fi/oikeuskaytanto/markkinaoikeus/2024/489).
  - Happened: 18 Mar 2025, TED 174161-2025 (https://ted.europa.eu/en/notice/-/detail/174161-2025), 194 days later.
- **Worked case 2 (bundle W4FRBFAO5462024):**
  - Saw: 2 Oct 2024, MAO:546/2024, NordLab hyvinvointiyhtymä, blood-centre information system (https://www.finlex.fi/fi/oikeuskaytanto/markkinaoikeus/2024/546).
  - Happened: 6 May 2025, TED 288791-2025 (https://ted.europa.eu/en/notice/-/detail/288791-2025), 216 days later.
- **Open (bundle W4FRBFAO5702026):** 23 Nov 2026, MAO:570/2026, Tuomi Logistiikka Oy, patient monitors and supplies (https://www.markkinaoikeus.fi/ratkaisut/ratkaisujen-arkisto/mao570-2026/). Predicted: a new call before 23 Nov 2027. It is one of 14 open predictions; 8 have bundles.
- **What a supplier does:** read the ruling the day it appears, because it names the requirement the court struck down. Ask the buyer for a market dialogue within weeks. The new call comes about four months later.
- **What to tune:** use the Hilma procedure history and CPV to separate a re-run from the next routine call. Add 2022 from another source.
- **Who else sees it:** everyone in principle; the parties and law firms in practice.
- **What weakens it:** small n. The baseline is high because the join is narrow. 2022 is missing.

### 2. `frt-fi-mao-reeval` (control)

- **Verdict:** PARTIAL. 67 rulings, 49 with an object, 36 closed.
- **Result (card):** 14 of 36 = 39%, baseline 28.1%, lift 1.36 (0.71-2.60); matched buyers 7.2%, lift 4.68. Lead 71 days.
- **Sectors (own count, 15 of 38):** medical 3 of 4, lab 1 of 1, construction 4 of 7, IT 3 of 6, transport 1 of 3, energy 1 of 2, furniture 1 of 1, services 0 of 7, other 1 of 7.
- **Reading:** lower than the new-competition class but not zero. About four buyers in ten publish again anyway, and sooner.

### 3. `frt-fi-mao-cancel-upheld`

- **Verdict:** PARTIAL, n 20 against a bar of 30. 34 rulings, 29 with an object.
- **Rule:** if the court dismisses an appeal against a buyer's decision to cancel a procurement, expect a new call for the same object within 365 days.
- **Result (card):** 8 of 20 = 40%, baseline 14.7%, lift 2.47 (0.82-7.38); matched buyers 1.0%, lift 12.14. Lead 70.5 days. Time split at 24 May 2024: 2 of 10 before, 6 of 10 after.
- **Sectors (own count, 9 of 20):** medical 1 of 2, construction 2 of 7, transport 2 of 2, energy 1 of 1, services 1 of 2, other 2 of 6.
- **Worked case (bundle W4FRBFAO4382024):** 6 Aug 2024, MAO:438/2024, Teknologian tutkimuskeskus VTT Oy, removal services (https://www.finlex.fi/fi/oikeuskaytanto/markkinaoikeus/2024/438) → 13 Nov 2024, TED 689541-2024 (https://ted.europa.eu/en/notice/-/detail/689541-2024), 99 days.
- **Why it matters:** this class was hidden inside "dismissed", which as a whole is dead.
- **What to tune:** about six such rulings arrive a year. Add the buyer's own cancellation decision as the first signal.
- **What weakens it:** n is under the bar.

### 4. `frt-fi-mao-annul-all` and 5. `frt-fi-mao-dismissed`

- **Annul-all (card):** PARTIAL. 63 of 125 = 50%, baseline 32.0%, lift 1.57 (1.15-2.13); matched buyers 4.8%, lift 9.77. Lead 121 days. Time split at 16 Jan 2025: 47 of 87 before, 16 of 38 after; holds.
- **Dismissed (card):** DEAD. 49 of 268 = 18%, baseline 31.4%, lift 0.58 (0.43-0.79).

### 6. Finland, direct awards (own count only)

22 rulings annul or penalise a direct award; 11 have an object and a closed window; 1 was followed by a call. On this count it is not a new-tender signal.

### 7. `frt-dk-klfu-annulled` and `frt-dk-klfu-dismissed`

- **Verdict:** PARTIAL (annulled); DEAD (dismissed).
- **Where public:** klfu.naevneneshus.dk, full text, free. For 204 of 234 rulings the board's publication date is within 7 days of the ruling.
- **Rule:** if the board annuls an award or declares a contract ineffective, expect a new call from the same buyer for the same object within 365 days.
- **Signals:** 233 material rulings since 2021: 145 dismissed, 27 annulled for a defect in the documents, 15 annulled for a defect in the evaluation, 2 declared ineffective, 23 violation without annulment, 21 other. The file holds the 40 annulments with a readable object.
- **Result (card):** 8 of 37 = 22%, baseline 21.1%, lift 1.02 (0.44-2.37). Lead 102.5 days. The time split at 4 Dec 2023 does not hold (6 of 26, then 2 of 11).
- **Dismissed (card):** 12 of 102 = 12%, baseline 25.6%, lift 0.47.
- **Two classes (own count, TED only):** documents 5 of 21 = 24%; evaluation 3 of 14 = 21%; ineffective 0 of 2; dismissed 8 of 87 = 9%. The two annulment classes cannot be told apart at this size.
- **Sectors (card hits by my sector tag, 8 of 37):** medical 3 of 6, lab 0 of 1, construction 0 of 4, IT 2 of 8, transport 2 of 3, furniture 0 of 2, other 1 of 13.
- **Worked case 1 (bundle W4FRBDFU1906361):** 9 Nov 2021, KLFU 19/06361, Region Nordjylland and Region Syddanmark, tube-feeding supplies (https://klfu.naevneneshus.dk/afgoerelse/c9f1ddab-f991-4918-8f81-c5f4cec1cdf2) → 2 Feb 2022, TED 56830-2022 (https://ted.europa.eu/en/notice/-/detail/56830-2022), 85 days.
- **Worked case 2 (bundle W4FRBDFU2107807):** 26 Nov 2021, KLFU 21/07807, Greve Kommune, care home (https://klfu.naevneneshus.dk/afgoerelse/afce5b6d-3fc4-41fe-b473-bbd9c7bc0968) → 18 Jan 2022, TED 27707-2022 (https://ted.europa.eu/en/notice/-/detail/27707-2022), 53 days.
- **Open (bundle W4FRBDFU2504989):** 5 Feb 2026, KLFU 25/04989, Region Hovedstaden and other regions, examination gloves (https://klfu.naevneneshus.dk/afgoerelse/b1f74a95-52a0-4560-97ed-d998d5783bf0). Predicted: a new call before 5 Feb 2027.
- **What a supplier does:** read the ruling for the struck-down requirement; expect the re-tender in two to four months.
- **What to tune:** use the TED notice number the ruling quotes (found for 134 of 233), the board's rulings on suspensive effect, and udbud.dk calls.
- **Who else sees it:** the parties, law firms, the trade press.
- **What weakens it:** TED calls only; small n; it does not hold after the cut.

### 8. Norway, KOFA

- **Where public:** klagenemndssekretariatet.no, free, open feed.
- **Rule tested:** if KOFA finds a breach in the call documents or an unlawful cancellation, expect a new call from the same buyer for the same object 14 to 365 days after the decision.
- **Result (cards, Doffin plus TED):** the classes do not separate.
  - Breach in the call: 29 of 104 = 28%, baseline 24.2%, lift 1.15.
  - Breach in the evaluation: 27 of 94 = 29%, lift 1.20.
  - No breach: 41 of 178 = 23%, lift 0.94.
  - Illegal direct award found or fined: 8 of 50 = 16%, baseline 10.0%, lift 1.54 (0.57-4.19).
- **Before Doffin (round-1 cards, TED only):** 2 of 95, 6 of 81, 8 of 166 and 0 of 43. 26,912 of 39,472 Norwegian TED call titles are in English, so Norwegian object words rarely matched. The Doffin corpus fixed the measurement; it did not create a signal.
- **Own count on Doffin (stricter, days 14-365):** breach in call documents or cancellation 12 of 111 = 11%; breach in evaluation 7 of 97 = 7%; no breach 10 of 191 = 5%; fine for illegal direct award 0 of 38.
- **Sectors, call-defect class (own count on Doffin):** construction 2 of 18, services 4 of 30, transport 1 of 3, medical 0 of 4, other 5 of 53.
- **Reading:** KOFA is advisory and often decides after the contract is signed. A KOFA decision is not a re-tender signal in Norway.
- **Worked case 1 (bundle W4FRBNA20250516):** 6 May 2025, KOFA 2025/0516, Sykehusinnkjøp HF, framework for consultancy in purchasing and logistics (https://www.klagenemndssekretariatet.no/sak/2025-0516) → 25 Jun 2025, Doffin 2025-109916 (https://www.doffin.no/notices/2025-109916), 50 days.
- **Worked case 2 (bundle W4FRBNFA2021487):** 29 Apr 2021, KOFA 2021/487, Nome kommune, floating jetties (https://www.klagenemndssekretariatet.no/sak/2021-487) → 8 Jun 2021, Doffin 2021-373100 (https://www.doffin.no/notices/2021-373100), 40 days.
- **What a supplier does:** watch only the prioritised advisory cases, where the buyer waits for the board, with themes "Feil i/uklart konkurransegrunnlag" or "Avlysning".
- **What to tune:** split out those prioritised cases; the signal, if any, sits there.
- **What weakens it:** every class sits at the same level as the baseline.

### 9. Spain

Own count, all three tribunals, calls 14 to 365 days after the resolution:

| Class | Own count | Andalusia | Catalonia | Madrid |
|---|---|---|---|---|
| Documents annulled | 118 of 277 = 43% | 80 of 162 | 29 of 91 | 9 of 24 |
| Documents appeal not admitted | 63 of 300 = 21% | 37 of 144 | 25 of 134 | 1 of 22 |
| Documents appeal dismissed | 23 of 153 = 15% | 15 of 78 | 7 of 45 | 1 of 30 |
| Award or exclusion annulled | 40 of 530 = 8% | 24 of 288 | 15 of 208 | 1 of 34 |
| Award appeal dismissed | 51 of 928 = 5% | | | |
| Award appeal not admitted | 34 of 481 = 7% | | | |

The split between documents annulled and award annulled shows in each of the three tribunals.

#### 9a. `frt-es-pliegos-annulled`

- **Verdict:** PROVEN. It passes every fixed threshold.
- **Where public:** the three tribunals' sites, free. The text appears some days after the resolution date, so the rule counts calls only from day 30.
- **Rule:** if a Spanish review tribunal upholds an appeal against the tender documents (pliegos) or the notice, expect the same buyer to publish a call for the same object 30 to 365 days after the resolution.
- **Signals:** 400 events in the file (Andalusia 243, Catalonia 114, Madrid 43); 272 scoreable.
- **Result (card):** 96 of 272 = 35%. Baselines 11.0% (random days) and 0.1% (matched buyers); lifts 3.17 (2.19-4.60) and 107. Median lead 144 days (middle half 83-195).
- **Time split (card)** at 18 Sep 2024: 61 of 190 before, 35 of 82 after; holds.
- **Fully or partly upheld (own count):** fully 61 of 161 = 38%; partly 57 of 116 = 49%.
- **Sectors (own count, 118 of 277):** medical 40 of 69, transport 30 of 46, IT 7 of 11, construction 4 of 19, energy 1 of 3, furniture 1 of 2, lab 0 of 1, other 35 of 126.
- **By year (own count):** 2021 24 of 56, 2022 8 of 46, 2023 23 of 47, 2024 38 of 71, 2025 25 of 57.
- **Worked case 1 (bundle W4FRBEC1352025):**
  - Saw: 26 Mar 2025, TCCSP 135/2025, Servei Català de la Salut (CatSalut), outpatient haemodialysis for all Catalonia (https://contractacio.gencat.cat/ca/contacte/tccsp/cercador-resolucions/resolucio/Resolucio-num.-135-2025-de-26-de-marc).
  - Happened: 10 Sep 2025, TED 591995-2025 (https://ted.europa.eu/en/notice/-/detail/591995-2025), 168 days later. The notice carries the same file number as the resolution, SCS-2025-23.
- **Worked case 2 (bundle W4FRBEM3692025):**
  - Saw: 11 Sep 2025, TACP Madrid 369/2025, Agencia de Contratación Sanitaria de la Comunidad de Madrid, framework for perioperative normothermia products, 11 lots (https://www.comunidad.madrid/tacp/sites/default/files/resolucion_369-2025_expediente_347-2025.pdf).
  - Happened: 11 Feb 2026, TED 99700-2026 (https://ted.europa.eu/en/notice/-/detail/99700-2026), 153 days later.
- **Worked case 3 (bundle W4FRBEC1522026):**
  - Saw: 9 Apr 2026, TCCSP 152/2026, Institut Català de la Salut, framework for medicinal nitric oxide (https://contractacio.gencat.cat/ca/contacte/tccsp/cercador-resolucions/resolucio/Resolucio-num.-152-2026-de-9-dabril).
  - Happened: 18 May 2026, TED 337036-2026 (https://ted.europa.eu/en/notice/-/detail/337036-2026), 39 days later, same file number.
- **Open (bundle W4FRBEM5632026):** 5 Nov 2026, TACP Madrid 563/2026, Hospital Clínico San Carlos, framework for pre-filled enoxaparin syringes (https://www.comunidad.madrid/tacp/sites/default/files/resolucion_563-2026_expediente_532-2026_.pdf). Predicted: a new call before 5 Nov 2027. Six open predictions have bundles.
- **What a supplier does:** the resolution names the clause that fell (solvency, award criteria, lot split, technical specification). The corrected documents will differ in exactly that clause. Prepare for that change; the call returns in about three to five months.
- **What to tune:** add TACRC and the other regional tribunals. Use the buyer's file number, which the new notice often repeats (7 of 30 bundles), as an exact key. Score against the national platform to catch calls below the thresholds.
- **Who else sees it:** the appellant, the incumbent and procurement lawyers. Most suppliers do not read tribunal lists.
- **What weakens it:** TED only. Three of Spain's tribunals, not TACRC. For Madrid and Catalonia the class is read from the text, and mixed outcomes can land in the wrong class. Catalan object words depend on a machine translation. The card shows 51% of events with a matching call in the window before the signal: that is the original call, and it confirms the join finds the same purchase.

#### 9b. `frt-es-pliegos-inadmitted` (meant as a control; it passed)

- **Verdict:** PROVEN.
- **Rule:** if a Spanish review tribunal does not admit an appeal against the tender documents, expect a new call from the same buyer for the same object 30 to 365 days later.
- **Signals:** 457 events in the file (Andalusia 231, Catalonia 187, Madrid 39); 305 scoreable.
- **Result (card, scored again on 28 Nov 22:19 UTC):** 57 of 305 = 19%. Baseline 6.2%, lift 2.94 (1.81-4.79); matched buyers 0.3%. Median lead 152 days. Time split at 8 May 2024: 44 of 213 before, 13 of 92 after; holds by the card's test, but the rate falls (own count by year: 2021 22 of 66, 2022 20 of 68, 2023 5 of 48, 2024 9 of 53, 2025 7 of 65).
- **Audit of 28 Nov 22:15 UTC.** All 38 hit bundles were read by hand: 33 are the same purchase. One (resolution 12/2024 of the Andalusian tribunal) carried the date 9 January 2023 in the tribunal's list although it was issued in January 2024, so the matched call was the call under appeal; the date was corrected in the signal file and the card scored again (58 of 305, lift 2.99 before). Four others matched another lot or a neighbouring contract of the same buyer (a sibling forestry block, 16 care places instead of 24, one of many bus concessions, the works contract instead of the technical assistance). The five were taken out of the bundles and the pairs file. Every Andalusian event whose file link carries its upload month was checked against its date (231 here, 243 in the annulled file): no other date is off. The own counts below were made before the correction and include that one event.
- **Why a "not admitted" appeal is followed by a new call.** I sorted the events by the reason in the tribunal's list summary (own count, keyword reading):
  - Call already withdrawn, corrected or void when the tribunal decided (the appeal lost its object): 44 of 129 = 34%.
  - Late appeal: 6 of 49 = 12%.
  - No standing: 2 of 31 = 6%.
  - Contract or act not open to this appeal: 2 of 35 = 6%.
  - Tribunal not competent: 6 of 24 = 25%.
  - Other or not stated: 3 of 32 = 9%.
- **What that means for reading the annulled card.** The common cause is not "someone appealed against the documents": dismissed documents appeals stay at the baseline (card 14% against 13%). The common cause is "the documents fell". Either the tribunal annulled them (card 35%), or the buyer withdrew or corrected the call itself after the appeal and the tribunal then closed the case as not admitted (own count 34%). The other reasons for non-admission stay near chance. So the annulled card is not inflated by appeals as such, and the "withdrawn after appeal" sub-class is a second route to the same event.
- **Sectors (own count, 63 of 300):** medical 18 of 70, transport 19 of 47, construction 6 of 31, IT 4 of 14, energy 3 of 8, services 0 of 9, other 13 of 116.
- **Worked case 1 (bundle W4FRBEC2472021):** 28 Jul 2021, TCCSP 247/2021, Banc de Sang i Teixits, reagents and consumables with equipment on loan (https://contractacio.gencat.cat/ca/contacte/tccsp/cercador-resolucions/resolucio/Resolucio-num.-247-2021-de-28-de-juliol) → 17 Sep 2021, TED 468664-2021 (https://ted.europa.eu/en/notice/-/detail/468664-2021), 51 days.
- **Worked case 2 (bundle W4FRBEA6712026):** 9 Oct 2026, TARCJA 671/2026, Ayuntamiento de Huelva, waste collection and street cleaning (https://www.juntadeandalucia.es/sites/default/files/2026-10/Resoluci%C3%B3n_671_2026_Recurso_642_2026.pdf) → 23 Nov 2026, TED 811022-2026 (https://ted.europa.eu/en/notice/-/detail/811022-2026), 45 days, same file number.
- **What a supplier does:** when the summary says the appeal lost its object because the buyer withdrew the call, treat it like an annulment.
- **What to tune:** split the file by reason and keep only "withdrawn, corrected or void".
- **Who else sees it:** as for 9a.
- **What weakens it:** the reason is read by keyword from a short summary. The rate has fallen since 2023.

#### 9c. Spanish controls

- **`frt-es-pliegos-dismissed`:** PARTIAL. Card 22 of 161 = 14%, baseline 12.8%, lift 1.07. No signal.
- **`frt-es-award-annulled`:** DEAD. Card 36 of 550 = 7%, baseline 10.7%, lift 0.61. The buyer re-evaluates; no new call.
- **`frt-es-award-dismissed`** (dismissed or not admitted): DEAD. Card 83 of 1,472 = 6%, baseline 10.3%, lift 0.55.

### 10. Pooled: `frt-review-new-competition-ordered` and `frt-review-reevaluation-ordered`

- **Verdict:** PROVEN (new competition); DEAD (re-evaluation control).
- **Rule:** if a procurement review body (Finland, Denmark, Norway, Spain) rules that the tender documents or the call were unlawful, expect the same buyer to publish a call for the same object 30 to 365 days later.
- **Events:** 645 in the file: Spain 400, Norway 132, Finland 87, Denmark 26. Spain is 400 of 645, so the pooled result leans on Spain. The events and object words are the same as in the country files.
- **Result (card):** 171 of 472 = 36%. Baselines 17.4% (random days) and 1.5% (matched buyers); lifts 2.07 (1.65-2.61) and 22.87. Median lead 144 days (middle half 81-195). Time split at 24 Oct 2024: 114 of 330 before, 57 of 142 after; holds.
- **Control (card):** 980 events (Spain 796, Norway 121, Finland 49, Denmark 14); 80 of 696 = 11%, baseline 13.1%, lift 0.88 (0.66-1.16).
- **By country:** see the country cards. Spain passes alone. Finland points the same way and is PARTIAL. Norway and Denmark do not add to it.
- **Scored on:** TED plus the national lists of Finland and Norway. Denmark and Spain are TED only.
- **What weakens it:** it is mostly a Spanish result. The window starts at day 30, while the Finnish country card starts at day 0.

### 11. Sweden: `frt-se-kkv-illegal-direct-award` and `frt-se-kkv-supervision`

- **Verdict:** PARTIAL for both; neither beats chance.
- **Where public:** konkurrensverket.se, free.
- **Rule tested:** if Konkurrensverket applies to court for a fine for an illegal direct award, expect the buyer to publish a call for that object 14 to 365 days later.
- **Result (card):** fines 7 of 67 = 10%, baseline 12.1%, lift 0.87 (0.35-2.18), lead 208 days; it does not hold after the cut (5 of 47, then 2 of 20). Supervision decisions 2 of 46 = 4%, baseline 6.1%.
- **Own count:** fines 7 of 77; the mandatory-fine sub-class 0 of 17; supervision 2 of 85.
- **Sectors:** not split; too few hits.
- **Reading:** on TED an illegal direct award fine is not followed by a call. The corpus may be the reason: many of these purchases are below the thresholds, and Sweden has no open national list.
- **What to tune:** a national call list; court review rulings, if an open source appears.

### Bundles and pairs

All bundles were validated; none is invalid. Counts are hits / misses / open.

| Signal | Bundles |
|---|---|
| frt-es-pliegos-annulled | 30 / 10 / 6 (Andalusia 12, Catalonia 12, Madrid 6 hits; 15 medical; 7 with the same file number) |
| frt-es-pliegos-inadmitted | 33 / 10 / 5 (after the audit: all 38 hit bundles read, 5 taken out) |
| frt-es-award-annulled | 5 / 5 / 0 |
| frt-es-pliegos-dismissed | 4 / 4 / 0 |
| frt-fi-mao-newcall | 17 strict + 19 weaker-join / 12 / 8 (one hit bundle, W4FRBFAO2252024, taken out in the audit) |
| frt-fi-mao-cancel-upheld | 5 + 5 weaker / 4 / 2 |
| frt-fi-mao-reeval | 5 + 5 weaker / 4 / 0 |
| frt-dk-klfu-annulled | 7 / 10 / 2 |
| frt-no-kofa-brudd-call | 12 / 10 / 5 |
| frt-no-kofa-illegal-direct-award | 2 / 10 / 5 |
| frt-review-new-competition-ordered | 60 / 37 / 21 (copies of the country bundles: Spain 30, Finland 15, Norway 11, Denmark 4 hits; one Finnish hit taken out in the audit) |
| frt-review-reevaluation-ordered | 12 / 10 / 0 (copies) |

- Hits with a lead under 30 days or the weaker join are left out of the pooled copies.
- One open Spanish bundle (TACP Madrid 579/2026) was removed: its outcome is mixed and my reader had put it in the wrong class.
- **pairs.csv:** 117 strict pairs, both ends opened, 41 of them medical or lab. Spain 69, Finland 27, Norway 14, Denmark 7. By file: Spain documents annulled 30, Spain not admitted 30, Finland new competition 17, Norway call defect 12, Denmark 7, Finland cancellation upheld 5, Finland re-evaluation 5, Spain award annulled 5, Spain documents dismissed 4, Norway illegal direct award 2.

### Caveats

- Bundle hits marked WEAKER JOIN have the object words in the notice text, not the title. They are counted by the card but are not in pairs.csv.
- Finnish signal.html and Hilma tender.json are the published originals and can contain officials' names inside the raw file. signal.txt is scrubbed.
- The appellant field in data/fi_events.json can hold a sole trader's name and must not be published. No Spanish file has such a field.
- Card and own count differ because the card matches buyers more loosely and counts windows its own way. Both are given where both exist.

### Not done

- TACRC: not reached. It needs a Spanish address.
- The other Spanish regional tribunals (Basque Country, Galicia, Castilla y León, Aragón, Canarias, Navarra, Extremadura).
- Spain against the national platform: no complete 2021-2026 pull exists.
- The "not admitted" file split by reason as its own scored file.
- Germany: buyers are blacked out; recovering them by matching the decision text to TED notices was not tried.
- Sweden: no national call list, no court review rulings.
- Denmark: no complete udbud.dk pull; the Danish cards are still TED only.
- Norway: `frt-no-kofa-ida-rejected` was not re-scored on Doffin; prioritised advisory cases were not split out.
- Finland: 2022 rulings from another source; daily capture of the pending-cases list.
- The four early crawls should be rerun one request at a time before any reuse.

Files are in /bulk2/runs/prompthack-viran/work/w4-forced-retender/sub-annul-west:
- pairs.csv
- IDEAS.md
- NOTES.md

Signal files are in /home/ubuntu/work/prompthack-viran/hackathon/lab/signals/w4/ (`frt-fi-mao-*`, `frt-dk-klfu-*`, `frt-no-kofa-*`, `frt-se-kkv-*`, `frt-es-*`, `frt-review-*`), cards in /home/ubuntu/work/prompthack-viran/hackathon/lab/cards/w4/, bundles in /bulk3/runs/prompthack-viran/evidence/.


---

## Part 4 and part 1a. TED notices that say it themselves (complete lists)

**Where public:** TED, free bulk download (https://ted.europa.eu/packages/monthly/). We read every contract modification notice and every direct-award notice (voluntary ex-ante notices and award notices without prior call) from 2023-01-02 to 2026-11-27 and classified the free text in 24 languages (word lists in work/w4-forced-retender/scripts/patterns.py).

**Join, the same for all five signals:** same buyer (registration number, else exact name) + same object (the new call's title, lots or description contain the two most distinctive words of the old contract's title, and it shares the CPV division) + a different procedure. One signal per buyer and object per 180 days.

| Signal file | What the notice says | Notices found | Signals after merging repeats |
|---|---|---|---|
| frt-ted-bridge-extension | a modification stretches the contract until the new tender, or mentions a new tender | 6,317 | 3,131 |
| frt-ted-bridge-direct-award | a direct award bridges the time until the new tender, or mentions one | 2,562 | 1,924 |
| frt-ted-bridge-medical | both of the above, medical and laboratory CPV only (33, 38, 85) | - | 780 |
| frt-ted-terminated-contract | a modification notice has termination wording | 912 | 653 |
| frt-ted-direct-award-after-termination | a direct award gives a terminated contract as its reason | 847 | 690 |
| frt-ted-insolvency-in-notice | a modification or direct-award notice names the contractor's insolvency | 521 | 307 |

### Card numbers at three knob settings

Bridge signals: the knob is the wording class. Cautious = until-wording and the buyer already had a call out for the object in the last 365 days. Balanced = all until-wording. Wide = also notices that only mention a new tender. Termination and insolvency signals: the knob is how long we wait (180, 365, 730 days).

| Signal | Knob | Cautious | Balanced | Wide |
|---|---|---|---|---|
| frt-ted-bridge-direct-award-no-call-yet |  | 180 d 44 of 503 (9%), lift 3.07, lead 62 d | 365 d 51 of 403 (13%), lift 2.68, lead 81 d | 730 d 45 of 281 (16%), lift 2.06, lead 130 d |
| frt-ted-bridge-direct-award |  |  82 of 168 (49%), lift 1.07, lead 79 d |  133 of 571 (23%), lift 1.41, lead 80 d |  297 of 1326 (22%), lift 1.23, lead 93 d |
| frt-ted-bridge-extension-no-call-yet |  | 180 d 95 of 461 (21%), lift 1.73, lead 73 d | 365 d 99 of 384 (26%), lift 1.15, lead 119 d | 730 d 65 of 230 (28%), lift 0.82, lead 161 d |
| frt-ted-bridge-extension |  |  171 of 328 (52%), lift 0.89, lead 72 d |  270 of 712 (38%), lift 0.98, lead 84 d |  606 of 2166 (28%), lift 0.91, lead 102 d |
| frt-ted-bridge-medical |  |  74 of 114 (65%), lift 0.97, lead 49 d |  101 of 240 (42%), lift 1.06, lead 57 d |  162 of 480 (34%), lift 0.98, lead 56 d |
| frt-ted-bridge-mention-no-call-yet |  | 180 d 149 of 1833 (8%), lift 1.03, lead 56 d | 365 d 209 of 1535 (14%), lift 0.88, lead 119 d | 730 d 209 of 1017 (21%), lift 0.73, lead 247 d |
| frt-ted-direct-award-after-termination |  | 180 d 106 of 590 (18%), lift 1.24, lead 48 d | 365 d 117 of 493 (24%), lift 1.14, lead 93 d | 730 d 105 of 327 (32%), lift 0.94, lead 147 d |
| frt-ted-insolvency-in-notice |  | 180 d 26 of 264 (10%), lift 1.01, lead 44 d | 365 d 31 of 216 (14%), lift 0.79, lead 71 d | 730 d 29 of 144 (20%), lift 0.53, lead 128 d |
| frt-ted-terminated-contract |  | 180 d 86 of 568 (15%), lift 0.88, lead 56 d | 365 d 110 of 480 (23%), lift 0.77, lead 100 d | 730 d 100 of 317 (32%), lift 0.64, lead 183 d |
| frt-ted-terminated-no-call-yet |  | 180 d 69 of 790 (9%), lift 1.23, lead 68 d | 365 d 83 of 654 (13%), lift 0.93, lead 111 d | 730 d 85 of 417 (20%), lift 0.80, lead 176 d |

### Own count: sector, country, wording, year

Own count, closed 365-day windows (signals up to 2025-11-27). Each cell: new calls for the same object, of signals issued.

| Signal | Signals issued (all years) | Closed windows | New call within 365 d | Median lead | Buyer had a call for the object out in the year before |
|---|---|---|---|---|---|
| frt-ted-bridge-extension | 3131 | 2166 | 590 (27%) | 99 d | 32% |
| frt-ted-bridge-direct-award | 1924 | 1326 | 287 (22%) | 99 d | 36% |
| frt-ted-terminated-contract | 653 | 480 | 106 (22%) | 96 d | 28% |
| frt-ted-direct-award-after-termination | 690 | 493 | 112 (23%) | 91 d | 37% |
| frt-ted-insolvency-in-notice | 307 | 216 | 27 (12%) | 109 d | 20% |

**By sector** (CPV division of the old contract)

- frt-ted-bridge-extension: medical 101 of 255 (40%) · lab 4 of 9 (44%) · construction 142 of 825 (17%) · it 52 of 208 (25%) · transport 27 of 104 (26%) · energy 52 of 130 (40%) · other 212 of 635 (33%)
- frt-ted-bridge-direct-award: medical 47 of 204 (23%) · lab 3 of 12 (25%) · construction 28 of 161 (17%) · it 22 of 195 (11%) · transport 25 of 111 (23%) · energy 27 of 78 (35%) · other 135 of 565 (24%)
- frt-ted-terminated-contract: medical 7 of 22 (32%) · lab 0 of 2 (0%) · construction 45 of 259 (17%) · it 4 of 25 (16%) · transport 8 of 28 (29%) · energy 10 of 22 (45%) · other 32 of 122 (26%)
- frt-ted-direct-award-after-termination: medical 16 of 49 (33%) · lab 0 of 5 (0%) · construction 18 of 118 (15%) · it 5 of 71 (7%) · transport 8 of 27 (30%) · energy 12 of 32 (38%) · other 53 of 191 (28%)
- frt-ted-insolvency-in-notice: medical 4 of 10 (40%) · lab 0 of 3 (0%) · construction 7 of 118 (6%) · it 2 of 16 (12%) · transport 8 of 22 (36%) · energy 2 of 3 (67%) · other 4 of 44 (9%)

**By country** (ten largest)

- frt-ted-bridge-extension: DEU 75 of 583 (13%) · BGR 171 of 376 (45%) · POL 79 of 242 (33%) · ESP 56 of 228 (25%) · HUN 54 of 154 (35%) · HRV 28 of 78 (36%) · CZE 25 of 63 (40%) · SVN 17 of 53 (32%) · FIN 11 of 50 (22%) · SVK 12 of 44 (27%)
- frt-ted-bridge-direct-award: DEU 43 of 284 (15%) · POL 128 of 257 (50%) · NLD 15 of 181 (8%) · FIN 14 of 122 (11%) · ITA 7 of 82 (9%) · ESP 12 of 70 (17%) · ROU 15 of 53 (28%) · FRA 6 of 46 (13%) · BGR 10 of 38 (26%) · DNK 3 of 32 (9%)
- frt-ted-terminated-contract: DEU 16 of 149 (11%) · BGR 17 of 51 (33%) · POL 13 of 39 (33%) · ROU 15 of 35 (43%) · ESP 8 of 31 (26%) · SVK 8 of 30 (27%) · HUN 5 of 27 (19%) · CZE 9 of 26 (35%) · PRT 5 of 18 (28%) · LVA 4 of 12 (33%)
- frt-ted-direct-award-after-termination: DEU 28 of 194 (14%) · POL 44 of 89 (49%) · FRA 6 of 39 (15%) · ROU 9 of 23 (39%) · ESP 4 of 20 (20%) · BGR 5 of 16 (31%) · FIN 2 of 16 (12%) · ITA 0 of 15 (0%) · NLD 1 of 15 (7%) · HRV 1 of 11 (9%)
- frt-ted-insolvency-in-notice: DEU 11 of 95 (12%) · DNK 2 of 23 (9%) · POL 4 of 13 (31%) · FIN 0 of 12 (0%) · FRA 0 of 9 (0%) · ROU 2 of 8 (25%) · NLD 1 of 8 (12%) · BGR 3 of 8 (38%) · HUN 2 of 7 (29%) · SWE 0 of 5 (0%)

**By wording** (bridge signals: the knob) 

- frt-ted-bridge-extension: until-wording, call already out 171 of 328 (52%) · until-wording, no call yet 92 of 384 (24%) · new tender only mentioned 327 of 1454 (22%)
- frt-ted-bridge-direct-award: until-wording, call already out 80 of 168 (48%) · until-wording, no call yet 47 of 403 (12%) · new tender only mentioned 160 of 755 (21%)

**By year of the signal**

- frt-ted-bridge-extension: 2023 172 of 742 (23%) · 2024 209 of 734 (28%) · 2025 209 of 690 (30%)
- frt-ted-bridge-direct-award: 2023 112 of 568 (20%) · 2024 90 of 371 (24%) · 2025 85 of 387 (22%)
- frt-ted-terminated-contract: 2023 38 of 175 (22%) · 2024 36 of 154 (23%) · 2025 32 of 151 (21%)
- frt-ted-direct-award-after-termination: 2023 39 of 203 (19%) · 2024 42 of 149 (28%) · 2025 31 of 141 (22%)
- frt-ted-insolvency-in-notice: 2023 13 of 86 (15%) · 2024 8 of 66 (12%) · 2025 6 of 64 (9%)

### What the cards say, in plain words

- **The wording by itself does not beat the buyer's own rhythm.** A buyer that extends a contract "until the new tender" publishes a new call for the same object within a year in 38% of cases. The same buyers publish such a call in 39% of random 365-day windows. These are things the buyer buys again and again (medicines, consumables, cleaning, maintenance), so a call for "the same object" is never far away.
- **Direct awards that bridge are the one list with a lift:** 23% against 16% (lift 1.41, interval 1.11 to 1.79). PARTIAL: the lower end misses the 1.2 threshold.
- **The lift sits where the buyer has no call out yet.** Bridge direct award and no call for the object in the year before: 13% against 4.7% (lift 2.68, interval 1.62 to 4.44), median lead 81 days. PARTIAL by a hair (hit-rate interval starts at 9.8%, needs 10%). Two control lists with the same restriction show no lift (0.88 and 0.93).
- **Termination and insolvency wording is DEAD against the same test.** After a termination notice the same buyer publishes a new call for the object less often (23%) than in a random year (30%). Reading the notices explains it: the rest of the work is handed to the next bidder, to firms already on site or to a direct award, and the notice often belongs to a neighbouring trade.
- **All five lists beat matched buyers by a wide margin** (lift 3 to 9 over similar buyers on the same days). That only says these are buyers who buy this object; it does not date the call.
- **Medical and laboratory subset:** 42% against 40%, DEAD. Hospitals re-tender the same supplies every year with or without a bridge notice.

### frt-ted-bridge-direct-award (PARTIAL)

- **Where public:** TED direct-award notices: voluntary ex-ante transparency notices and award notices without prior call, free text of the justification.
- **Rule:** if a direct-award notice says the award bridges the time until a new tender, expect a new call from the same buyer for the same object within 365 days.
- **Numbers (card, balanced):** 133 of 571 (23%), random days 16%, lift 1.41 (1.11 to 1.79), matched buyers lift 6.1, median lead 80 days, 75% of hits 30 days or more ahead. Holds after the cut date (96 of 401 before, 37 of 170 after).
- **Where the lift sits:** in the notices of buyers with no call out yet (next section). With a call already out the rate is 49% against 46% on random days.
- **What to tune:** the wording class (table above). Countries differ: see the country line.
- **Who else can see it:** everyone who reads TED award notices; they are not in tender alerts, which carry calls only.

### frt-ted-bridge-extension (DEAD on the complete list)

- **Where public:** TED contract modification notices, description of and reason for the change.
- **Rule:** if a modification notice extends a contract until a new tender, expect a new call from the same buyer for the same object within 365 days.
- **Numbers (card, balanced):** 270 of 712 (38%), random days 39%, lift 0.98 (0.86 to 1.12), median lead 84 days. Cautious (a call was already out): 171 of 328 (52%) against 59% on random days. Wide: 606 of 2,166 (28%) against 31%.
- **Why it fails:** 503 of the 1,083 until-wording signals are Bulgarian, 381 of them with the standard clause "until a new contract is concluded" in hospital and municipal supply contracts; such buyers publish a call for the same supplies every year. The notice is true, and it predicts nothing the calendar does not.
- **Worked cases (one case each; they show the rule can be right without being a signal):**
  1. Uniwersyteckie Centrum Kliniczne (Poland), single-use anaesthesia devices. The notice raises the contract scope by 30% "until the new tender procedure for supplies is decided".
   - Saw: TED 688769-2023, published 2023-11-14: "...ł zwiększony o 30% przy utrzymaniu cen na niezmienionym poziomie, celem zapewnienie ciągłości pracy Szpitala, do czasu rozstrzygnięcia nowego postępowania przetargowego na dostawy. Rozeznanie rynku wyrobów medycznych o profilu anestezjologicznym pokazuje, że c..." https://ted.europa.eu/en/notice/-/detail/688769-2023
   - Happened: TED 762620-2023 "331/PN/2023 - Dostawa wyrobów medycznych  jednorazowego użytku o profilu anestezjologicznym dla UCK" on 2023-12-15, 31 days later. https://ted.europa.eu/en/notice/-/detail/762620-2023 (bundle W4FREH9001)
  2. 5 Wojskowy Szpital Kliniczny z Polikliniką (Poland), lease of two immunochemistry analysers with reagents. The notice secures supplies "until the next public contract is concluded".
   - Saw: TED 51840-2024, published 2024-01-26: "...Warszawa Mają na uwadze konieczność czasowego zabezpieczenia ciągłości dostaw i zwiększonego zapotrzebowania do czasu zawarcia kolejnej umowy o udzielenie zamówienia publicznego, a także przez wzgląd na czynnik ekonomiczny, z którym z kolei jest związana możl..." https://ted.europa.eu/en/notice/-/detail/51840-2024
   - Happened: TED 384482-2024 "Dostawa odczynników   do oznaczeń immunochemicznych  wraz z dzierżawą dwóch kompatybilnych analizatorów" on 2024-06-28, 154 days later. https://ted.europa.eu/en/notice/-/detail/384482-2024 (bundle W4FREH9002)
- **What a supplier would do:** use the notice as a list of buyers and objects with a running bridge (who buys what, from whom, at what price), not as a date.
- **Who else can see it:** everyone who reads TED modification notices.

### frt-ted-bridge-direct-award-no-call-yet (PARTIAL, the strongest of the text signals)

- **Rule:** if a direct-award notice says the award bridges the time until a new tender, and the buyer has published no call for that object in the 365 days before, expect a new call from the same buyer for the same object within 365 days.
- **Numbers (card, 365 days):** 51 of 403 (13%), random days 4.7%, lift 2.68 (1.62 to 4.44), matched buyers lift 8.2, median lead 81 days. Holds after the cut date (39 of 282 before, 12 of 121 after).
- **Why PARTIAL:** one threshold fails by a hair: the lower end of the hit-rate interval is 9.8% and must reach 10%. At 730 days every threshold is met (45 of 281, 16%, lift 2.06, interval 1.22 to 3.50, lead 130 days), but the verdict is read at the setting fixed in advance.
- **Knob (how long we wait):** 180 days: 44 of 503 (9%), lift 3.07. 365 days: 51 of 403 (13%), lift 2.68. 730 days: 45 of 281 (16%), lift 2.06.
- **Controls with the same restriction (no call in the year before):** notices that only mention a new tender get 209 of 1,535 (14%) against 15% on random days (lift 0.88); termination notices get 83 of 654 (13%) against 14% (lift 0.93). So the restriction does not create the lift; the bridge wording in a direct award does.
- **Plain reading:** one such notice in eight is followed by the call within a year. That is low, but it is almost three times the buyer's normal rate, and the notice names the incumbent, the price and the end date of the bridge.
- **Worked cases (one case each):**
  1. Pohjois-Pohjanmaan hyvinvointialue (Finland), insulin pumps and glucose sensing systems. The notice says the direct purchase ends when the contracts of the new tender come into force, at the latest on 30 April 2025.
   - Saw: TED 265054-2024, published 2024-05-03: "...ainuun hyvinvointialueille). Hankintakausi alkaa hankinnan tultua lainvoimaiseksi (17.5.2024) ja päättyy, kun uuden kilpailutuksen sopimukset tulevat voimaan, kuitenkin viimeistään 30.4.2025. Suorahankinnalla jatketaan insuliinipumput ja glukoosisensorointijär..." https://ted.europa.eu/en/notice/-/detail/265054-2024
   - Happened: TED 166895-2025 "Insuliinipumput ja glukoosisensorointijärjestelmät" on 2025-03-14, 315 days later. https://ted.europa.eu/en/notice/-/detail/166895-2025 (bundle W4FRJH0021)
  2. Keski-Suomen hyvinvointialue (Finland), anaesthesia, intensive-care and pain-care supplies. The notice calls it a temporary extension for the time the new purchase is prepared.
   - Saw: TED 286117-2026, published 2026-04-27: "...Kyseessä on väliaikainen sopimuksen jatkaminen hankinnan valmistelun ja valmistumisen ajaksi. Hankintaan sovelletaan laki julkisista hankinnoista ja käyttöoikeussopimuksista (1397/2016) 136 § 2 momentin 2..." https://ted.europa.eu/en/notice/-/detail/286117-2026
   - Happened: TED 677506-2026 "Anestesia-, teho- ja kivunhoitotarvikkeet" on 2026-10-01, 157 days later. https://ted.europa.eu/en/notice/-/detail/677506-2026 (bundle W4FRJH0015)
- **What a supplier would do:** read the end date of the bridge; the regular call must be out some months before it. Ask the buyer for the market dialogue now.
- **Who else can see it:** everyone who reads TED award notices; tender alerts carry calls only, so few do.

### frt-ted-bridge-extension-no-call-yet (DEAD at 365 days, a lift in the first 180)

- **Numbers (card):** 365 days: 99 of 384 (26%) against 22% on random days, lift 1.15 (0.89 to 1.47). 180 days: 95 of 461 (21%) against 12%, lift 1.73 (1.27 to 2.34), median lead 73 days. 730 days: 65 of 230 (28%), lift 0.82.
- **Plain reading:** the extension pulls the call into the next six months; over a full year the buyer's routine catches up. Use it with a six-month window or not at all.

### frt-ted-terminated-contract and frt-ted-direct-award-after-termination (DEAD)

- **Where public:** TED modification notices (653 signals) and direct-award notices (690 signals) with termination wording.
- **Rule:** if the notice says the contract was terminated, expect a new call from the same buyer for the same object within 365 days.
- **Numbers (cards):** modification notices 110 of 480 (23%) against 30% on random days, lift 0.77 (0.62 to 0.96), lead 101 days. Direct awards 117 of 493 (24%), lift 1.14, lead 93 days.
- **Reading 32 random signals:** about half state a real termination of this contract. The rest are clause wording, a termination in a neighbouring trade, or a hand-over to another firm. The confidence score we gave the wording does not separate hits from misses (own count, modification notices: 37 of 173 where the termination is stated as done, 66 of 294 for the rest; direct awards: 43 of 169 and 69 of 322).
- **Worked cases (one case each):**
  1. FREMAP (Spain), diagnostic imaging services. The contract for magnetic resonance imaging in Valdepeñas ended early on 30 November 2025 because the awarded centre closed.
   - Saw: TED 289307-2026, published 2026-04-28: "...Modificación del contrato LICT/99/139/2022/0032/L4 Con fecha de 30 de noviembre de 2025 se produce la resolución anticipada del contrato de diagnóstico por la imagen mediante Resonancia Magnética en Valdepeñas por cese de actividad del centro adjudicatario y c..." https://ted.europa.eu/en/notice/-/detail/289307-2026
   - Happened: TED 628598-2026 "Contratación del servicio de Diagnóstico por la Imagen en las Comunidades Autónomas de Castilla La Mancha, And" on 2026-09-11, 136 days later. https://ted.europa.eu/en/notice/-/detail/628598-2026 (bundle W4FRGH9001)
  2. Vodohospodárska výstavba (Slovakia), footbridge Dobrohošť to Dunakiliti. The buyer withdrew from the works contract for part II.
   - Saw: TED 400092-2024, published 2024-07-04: "...ele „Výstavba mosta pre.peších a cyklistov Dobrohošť - Dunakiliti - II. časť"; • dňa 03.02.2024 objednávateľ odstúpil od Zmluvy o dielo č. 2020/2300/4403 „Výstavba mosta pre peších a cyklistov Dobrohošť - Dunakiliti - II. časť" bez toho, aby boli zhotovené s..." https://ted.europa.eu/en/notice/-/detail/400092-2024
   - Happened: TED 542305-2024 "Výstavba mosta pre peších a cyklistov Dobrohošť - Dunakiliti - II. časť" on 2024-09-10, 68 days later. https://ted.europa.eu/en/notice/-/detail/542305-2024 (bundle W4FRGH0028)
  3. Porin kaupunki (Finland), lawn care and cleaning contract. Signed 28 April 2025, terminated 16 June 2025 because the supplier could not serve the northern area; a direct award covers the gap.
   - Saw: TED 413983-2025, published 2025-06-26: "...ä ajoin toimittajalle. Hankintasopimus Jupen Puutarhapalvelu Oy:n kanssa allekirjoitettiin 28.4.2025. Sopimus on irtisanottu 16.6.2025, koska toimittaja ei kyennyt hoitamaan Pohjois-Porin aluetta sopimusvelvoitteiden mukaisesti. Irtisanomisen jälkeen alueen ho..." https://ted.europa.eu/en/notice/-/detail/413983-2025
   - Happened: TED 796076-2025 "Porin kaupungin nurmikoiden ja puhtaanapidon hoitourakka 2026 - 2027 + mahdollinen optio 2028" on 2025-12-01, 158 days later. https://ted.europa.eu/en/notice/-/detail/796076-2025 (bundle W4FRHH0011)
- **What a supplier would do:** the useful reading is the direct award itself: it names who got the rest of the work and until when. Call the buyer the week the termination shows; most replacements are bought by invitation, not by a new call.
- **Who else can see it:** the terminated supplier and the firms on site know first; TED shows it weeks to months later.

### frt-ted-insolvency-in-notice (DEAD)

- **Numbers (card):** 31 of 216 (14%) against 18% on random days, lift 0.79, lead 71 days. 156 of the 307 signals are German, 96 of them works: the notice explains extra cost in another trade because a contractor went insolvent.
- **Worked case (one case):** Fraunhofer-Gesellschaft (Germany), window works. The notice refers to the insolvency proceedings of the facade and window firm.
   - Saw: TED 694469-2025, published 2025-10-22: "...70,00 lfm Brandsperre und ca. 100,00 m² UK PV-Anlage Ostfassade Nach Mitteilung der Firma Omeras (VE 343) zum Insolvenzverfahren in Eigenverwaltung und der späteren vom 07.08.2025 war eine mögliche Nutzungsaufnahme des Neubaus elementar aufgrund einer fehlende..." https://ted.europa.eu/en/notice/-/detail/694469-2025
   - Happened: TED 783070-2025 "Fassaden- und Fensterarbeiten 70-00212-3900-09 - PR1109573 -3900-B" on 2025-11-26, 35 days later. https://ted.europa.eu/en/notice/-/detail/783070-2025 (bundle W4FRIH0008)
- **What a supplier would do:** nothing with the call date. For builders: the notice names the site and the failed trade; the replacement is usually bought fast and directly.

### What weakens the TED text signals

- The lists are complete for the word lists used, not for every way a buyer can phrase it. Boilerplate we found by reading and removed with fixed word lists: the Polish data-protection clause and exclusion grounds, German exclusion self-declarations, the succession wording of Art. 72, three words that only look like the pattern.
- 2023 notices in the old TED format put the whole notice into the modification text; clause wording from there stays in as misses.
- The object join (two title words and the CPV division) also matches the buyer's routine purchases of the same thing. That raises both the hit rate and the random-day baseline; it is why the bench finds no lift where a reader sees a correct prediction.
- Italy ("proroga tecnica": 68 signals, 5 new calls on TED) and the Netherlands ("overbrugging" wording: 105 signals, 12 new calls) are probably undercounted, because the follow-up call is often national.



---

## Part 1b. National registers of terminated contracts (sub-lane W4FRD)

### Summary
- **Italy** (ANAC, complete national list, exact join on the project code CUP): the mechanism is real for construction and absent elsewhere. After a works contract of 150,000 EUR or more is terminated, 81 of 524 (15.5%) get a new competitive works tender of the same buyer on the same CUP within a year; normally finished works: 204 of 11,880 (1.7%). But ANAC publishes the termination a median of 184 days after it happens. Counted from the day ANAC shows it, the signal is dead for all contract types (3 of 267, the same 1% as normal ends) and thin for fresh works terminations (3 of 55 against 0.7%).
- **Poland** (BZP contract performance notices, exact publication day): measured on every notice of January 2025, then on works contracts of February to April 2025. For all contract types there is no lift (card DEAD, 43% against 41%). For works there is a modest one: 42 of 125 failed works contracts (34%) get a same-title call within 180 days, against 230 of 1,012 (23%) normally finished ones. The bench card for the four months says PROVEN (lift 2.25 over random days); after the audit read of its hits we show it as PARTIAL (caveat file written, see 2c). The fresh months alone are PARTIAL.
- **United Kingdom** (Find a Tender, Procurement Act 2023 notices): the termination notice is mostly administrative. Of 749 notices, 74 state a real early end. Of those with a closed 180-day window, 4 of 32 (12%; 3 on reading) get a new tender, against 3 of 221 (1.4%; 0 on reading) after plain expiry. PARTIAL: too few cases. Buyers replace by direct award just as often.
- **Portugal, Hungary, Slovakia**: measured by sub-lane W4FRC in round 2 (see Part 1c). **Czechia, Spain, Romania, Croatia**: not measured.
- **Common finding in all three countries here**: a terminated contract leads to a new call mainly in construction, and often by a route that is not an open tender (invitation in Italy, direct award in the UK).

### 1. Italy: ANAC's register of contract ends, joined to the next tender by CUP

**Where it is public.** ANAC open data, dataset "fine-contratto" (https://dati.anticorruzione.it/opendata/dataset/fine-contratto, CC BY-SA 4.0): one row per ended contract (CIG), with the reason for an early end and its legal date. There is a full file plus a monthly update file. The site refuses non-browser clients. It is joined with ANAC's "cup" file (CIG to CUP, 7.2 million rows) and the "cig" files.

**The join is an exact identifier.** Signal: an early end of CIG A on CUP X. Predicted tender: a new competitive CIG B (not a direct award, another tender number) of the same buyer (tax code), same contract type, on the same CUP.

**The signal becomes public late.** The dataset's own log gives every publication day. Of 1,757 early ends newly reported in the eight update files of 2026, ANAC published them a median of 184 days after the termination (a quarter within 53 days, a quarter later than 525). Only 35% are public within 90 days.

#### 1a. Strict test, public date = day ANAC published the row. Verdict: DEAD (card)
- **Rule:** "If ANAC's monthly file first shows an early end of a contract on a CUP, expect a new competitive CIG of the same buyer, same contract type, on the same CUP within 120 days."
- **Signals issued:** 2,345 early ends first published 15 Jan to 3 Nov 2026. Of these, 722 have a CUP (works 337 of 414; services 234 of 1,116; supplies 88 of 630). That leaves 626 events after merging lots, and 267 with a closed 120-day window (tender list complete to 30 Sep 2026).
- **Followed:** 3 of 267 (1.1%). Contracts in the same files that ended normally: 319 of 31,398 (1.0%).
- **Card:** 3 of 257 (1.2%, interval 0.4 to 3.4%), random-day baseline 2.0%, lift 0.62 (0.16 to 2.31), median lead 53 days; 3 of 204 before the cut of 2 Apr 2026, 0 of 53 after.
- **Knob (window):** 60 days 4 of 398; 120 days 3 of 267; 180 days 3 of 214.
- **Sector at 120 days (early / normal):**

| Sector | Early ends | Normal ends |
|---|---|---|
| Construction | 3 of 205 | 112 of 18,712 |
| Other | 0 of 57 | 144 of 7,851 |
| IT | 0 of 12 | n/a |
| Medical | 0 of 5 | n/a |
| Transport | 0 of 5 | n/a |
| Lab | 0 of 2 | n/a |
| Energy | 0 of 1 | n/a |

- **What happens instead:** a direct award on the same CUP follows 37 of 287 early ends (12.9%) inside 120 days, about the same as after normal ends (10.7%).

#### 1b. Strict test, fresh works terminations. Verdict: PARTIAL (card), too few cases
- **Rule:** "If ANAC's monthly file first shows an early end of a works contract of 150,000 EUR or more on a CUP, legally dated at most 180 days before the file, expect a new competitive works CIG of the same buyer on the same CUP within 120 days."
- **Signals issued:** 105, of which 55 have a closed window.
- **Followed:** 3 of 55 (5.5%), leads 26, 53 and 71 days. Normally ended works of 150,000 EUR or more in the same files: 10 of 1,396 (0.7%). That is about 8 times the baseline, on 3 cases.
- **Card:** 3 of 53 (5.7%, interval 1.9 to 15%), random-day baseline 1.8%, lift 2.42 (0.36 to 16.2), matched buyers 0%, median lead 53, holds after the cut (1 of 24, 2 of 29).
- **Knob (window):** 60 days 2 of 72; 120 days 3 of 55; 180 days 3 of 53.
- All 105 are construction. 50 fresh works terminations are still open, and 20 are saved as live predictions.

#### 1c. Mechanism test on the legal date of the termination. Verdict: PARTIAL (card), only because the dates are not public dates
This is what the buyer does after the termination itself, so it is the ceiling a faster source could reach. It is not a tested signal.
- **Cohort:** every early end legally dated Jan 2023 to Sep 2025: 3,053, of which 1,142 have a CUP and CIG details. Works of 150,000 EUR or more: 524 (518 after merging lots).
- **Followed within 365 days:** 81 of 524 (15.5%), against 204 of 11,880 (1.7%) for normally ended works of the same buyers. Lift 9.0. Lead: quarter 45 days, median 117, three quarters 173.
- **Card:** 79 of 511 (15.5%, interval 12.6 to 18.9%), random-day baseline 4.0%, lift 3.77 (2.37 to 5.99), matched buyers 0%, median lead 120, holds after the cut of 2 Oct 2024 (56 of 358 before, 23 of 153 after).
- **Knob (window):** 90 days 32 of 524 (6.1%) against 0.9%; 180 days 62 (11.8%) against 1.2%; 365 days 81 (15.5%) against 1.7%.
- **By year:** 2023 36 of 222; 2024 29 of 197; 2025 16 of 105.
- **By reason:** risoluzione contrattuale 61 of 354 (17%); revoca dell'aggiudicazione 13 of 105; recesso dell'appaltatore 5 of 32; recesso della stazione appaltante 1 of 19; fallimento 0 of 6.
- **By value (works):** below 150,000 EUR 6 of 159; 150,000 to 1 million 49 of 323; 1 million and up 32 of 201.
- **By contract type, all values (365 days):** the effect is a construction effect.

| Type | Early end | Normal end |
|---|---|---|
| Works | 87 of 683 (12.7%) | 612 of 24,940 (2.5%) |
| Services | 20 of 372 (5.4%) | 1,047 of 13,816 (7.6%) |
| Supplies | 17 of 85 (20%) | 2,320 of 12,130 (19%) |

- **By sector (365 days):**

| Sector | Early end | Normal end |
|---|---|---|
| Construction | 95 of 901 (10.5%) | 1,013 of 31,075 (3.3%) |
| Other | 12 of 120 | 1,348 of 11,145 |
| IT | 4 of 59 | 193 of 1,705 |
| Transport | 3 of 23 | 59 of 1,254 |
| Medical | 6 of 22 | 346 of 2,652 |
| Lab | 4 of 12 | 1,011 of 2,844 |

- **Procedure of the new call:** only 17 of 524 (3.2%) get an open or restricted procedure; most are negotiated procedures without a published notice (invited firms). A direct award on the same CUP follows 71 of 524 (13.5%), against 14.7% after normal ends.
- **Bundles:** 43 (32 hits over 2023 to 2025, 11 misses), marked "not a strict pair". One case: Città Metropolitana di Firenze, cycle and foot bridge at Compiobbi, contract ended 19 Apr 2024 (legal date); new open procedure for the completion works, CIG B4EE370F02, 2.92 million EUR, published 20 Dec 2024 (245 days). Bundle W4FRD0211.

**Worked cases (strict, both ends in ANAC's files; three cases, not a rate).**
1. **Comune di Gubbio**, seismic upgrade of the Padule nursery school, 1.47 million EUR, CUP G38I20003600005.
   - Saw: file of 2 Apr 2026 shows CIG 98471930BC ended by "risoluzione contrattuale" (legal date 28 Jan 2026).
   - Predicted: a new works CIG on that CUP by 31 Jul 2026.
   - Happened: CIG BB6F26DF48, same school, 257,798 EUR, negotiated procedure, 28 Apr 2026 (26 days). Bundle W4FRD0003.
2. **Comune di Delebio**, school gym, 719,000 EUR, CUP H85F22000270006.
   - Saw: base file of 15 Jan 2026, CIG A038602D12 terminated (legal date 1 Oct 2025).
   - Happened: CIG BAC138BD5A, completion works, 27,801 EUR, 9 Mar 2026 (53 days). Bundle W4FRD0001.
3. **Comune di Arquata del Tronto**, 625,516 EUR, CUP J24E21003040006.
   - Saw: file of 2 Apr 2026, CIG 9412476CE7 terminated (27 Jan 2026).
   - Happened: CIG BBFED60670, 424,831 EUR, 12 Jun 2026 (71 days). Bundle W4FRD0002.

Three bundles marked "hit" are rule-level only and are not in `pairs.csv`: W4FRD0004 (Bolognola, 5 days' lead to a request for offers for a direct award), and W4FRD0006 and W4FRD0007 (Regione Puglia and CIRA, same CUP but a different object).

**What a supplier does.** A construction firm watches terminations of works contracts above 150,000 EUR. One in six gets a new call on the same project within a year, usually by invitation, so the action is to write to the buyer at once and ask to be invited. ANAC's file is too slow for that: watch the buyer's notice board (albo pretorio, "determina di risoluzione") and use ANAC's CUP and CIG data to find the project and its value.

**What to tune.** Works only; value 150,000 EUR and up; freshness of the termination; window.

**Who else sees it.** Anyone, since the files are open. Whoever waits for ANAC's file is not early.

### 2. Poland: BZP contract performance notices that say "not performed" or "ended early"

**Where it is public.** Every Polish below-threshold contract ends with an "ogłoszenie o wykonaniu umowy" in the Biuletyn Zamówień Publicznych. Section 5.1 says whether the contract was performed (Tak/Nie); the free text says why (rozwiązanie, odstąpienie, wypowiedzenie). The open API is https://ezamowienia.gov.pl/mo-board/api/v1/notice (`NoticeType=ContractPerformingNotice`), with an exact publication timestamp and the buyer's tax number. The public page is https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/<objectId>. The public date is exact and immediate, unlike Italy.

**Rule.** "If a BZP contract performance notice says the contract was not performed or was ended early, expect a new BZP contract notice from the same buyer whose title shares the two rarest words of the old title within 180 days." The new notice must belong to another procedure. My own count also uses a tight match (at least 3 shared title words and 60% overlap).

#### 2a. First reading on a slice (round 1). Card: PARTIAL, superseded by 2b
- **Data:** 12,804 performance notices of 14 to 22 Jan 2025 (a slice), 108 buyers, 127 scoreable early ends.
- **Own count:** 180 days loose 25 of 127 (19.7%) against 177 of 824 (21.5%) normally performed contracts of the same buyers; tight 22 of 127 against 201 of 824.
- **Card on the slice:** 36 of 126 (29%, interval 21 to 37%), random-day baseline 28%, lift 1.18 (0.74 to 1.88), median lead 63.5 days.
- **Flaw found in round 2:** the class "performed in part, ended early" (57 of the 129 slice events) was polluted. The word rule matched "rozwiązania", which also means "solutions". The slice numbers for that class are not reliable. 2b uses the corrected rule.

#### 2b. Complete month, all contract types. Verdict: DEAD (card `frt-pl-bzp-contract-not-performed`)
- **Signals issued:** every first-version performance notice of 2 to 31 Jan 2025 was read (49,415 notices). 429 say "not performed" (0.9%). After merging lots and keeping buyers whose full list of contract notices could be fetched (342 buyers, 14,953 contract notices from 1 Jan 2025 to 28 Feb 2026), there are 328 early ends, 323 with a usable title.
  - 268 are "not performed" in section 5.1: 181 without a stated reason, 57 withdrawal, 24 dissolved, 6 notice.
  - 60 are "performed in part" with the contract ended early in the text.
- **Card:** 139 of 322 followed (43%, interval 38 to 49%). Baseline, same buyers on random days: 41%. Lift 1.07 (0.89 to 1.30); a lift of 1.5 is ruled out. Matched buyers without the signal: 1.9% (667). Median lead 65 days (middle half 27.5 to 106.5). Holds after the cut of 23 Jan 2025 (100 of 230, 39 of 92).
- **Knob (window), card:** 90 days 90 (28%, lift 1.01); 180 days 139 (43%, lift 1.07); 365 days 192 (60%).
- **Only section 5.1 = "not performed"** (card `frt-pl-bzp-not-performed-strict`, 264 signals): DEAD. 117 of 263 (44%, interval 39 to 51%), baseline 39%, lift 1.11 (0.90 to 1.38), median lead 65 days. Knob: 90 days 75 (29%); 180 days 117 (44%); 365 days 162 (62%).
- **Own count against normally performed contracts of the same buyers:**

| Match | Window | Early ends | Normal ends |
|---|---|---|---|
| Loose | 90 days | 53 of 323 (16.4%) | 914 of 5,859 (15.6%) |
| Loose | 180 days | 90 of 323 (27.9%) | 1,253 of 5,859 (21.4%) |
| Loose | 365 days | 132 of 323 (40.9%) | 1,930 of 5,859 (32.9%) |
| Tight | 90 days | 35 of 323 (10.8%) | 630 of 5,859 (10.8%) |
| Tight | 180 days | 54 of 323 (16.7%) | 841 of 5,859 (14.4%) |
| Tight | 365 days | 108 of 323 (33.4%) | 1,531 of 5,859 (26.1%) |

- **By type (loose, 180 days):**

| Type | Early ends | Normal ends |
|---|---|---|
| Works | 20 of 52 (38.5%) | 145 of 631 (23.0%) |
| Services | 39 of 144 (27.1%) | 478 of 2,289 (20.9%) |
| Supplies | 31 of 127 (24.4%) | 630 of 2,939 (21.4%) |

- **By sector (loose, 180 days, early ends only):** construction 30 of 79 (38%); medical 17 of 66 (26%); other 39 of 149 (26%); IT 2 of 9; transport 1 of 7; energy 1 of 13; lab none.
- **By what the notice says (loose, 180 days):** not performed, no reason 47 of 177; withdrawal 20 of 57 (35%); dissolved 6 of 24; notice 3 of 6. Performed in part: dissolved 7 of 31; withdrawal 5 of 18; notice 2 of 10.
- **Reading:** for supplies and services the performance notice is a "contract ended" clock for recurring purchases. A failed contract is re-bought barely more often than a finished one.

#### 2c. Works contracts only. Card verdict: PROVEN on four months (card `frt-pl-bzp-works-not-performed-4m`); shown as PARTIAL after the audit
The works split was found in the January data. So I fetched three fresh months (every performance notice of 1 Feb to 30 Apr 2025: 46,637 notices) and tested works only.

| Card | Signals | Followed | Random-day baseline | Lift | Median lead | Verdict |
|---|---|---|---|---|---|---|
| January 2025 (`frt-pl-bzp-works-not-performed`) | 52 | 24 (46%, 33 to 60%) | 21% | 2.16 (1.18 to 3.94) | 66 days | PARTIAL |
| Feb to Apr 2025, fresh (`frt-pl-bzp-works-not-performed-test`) | 73 | 22 (30%, 21 to 41%) | 7.7% (13 buyers) | 5.67 (1.18 to 27.23) | 42.5 days | PARTIAL |
| Four months (`frt-pl-bzp-works-not-performed-4m`) | 125 | 46 (37%, 29 to 46%) | 20% (67 buyers) | 2.25 (1.32 to 3.83) | 58.5 days | PROVEN |

- **Four-month card detail:** matched buyers without the signal 0% (385). Middle half of leads 21 to 108 days; 67% at least 30 days ahead; 5 of 46 hits inside 7 days. Holds after the cut of 11 Mar 2025, but lower: 36 of 87 (41%) before, 10 of 38 (26%) after.
- **Knob (window), four months:** 90 days 30 of 125 (24%, lift 1.70); 180 days 46 (37%, lift 2.25); 365 days 38 of 72 (53%).
- **Own count against normally finished works contracts of the same buyers (180 days):**

| Period | Match | Failed works | Finished works | Ratio |
|---|---|---|---|---|
| January | Loose | 20 of 52 (38.5%) | 145 of 631 (23.0%) | 1.67 (1.15 to 2.43) |
| Feb to Apr | Loose | 22 of 73 (30.1%) | 85 of 381 (22.3%) | 1.35 (0.91 to 2.01) |
| Four months | Loose | 42 of 125 (33.6%) | 230 of 1,012 (22.7%) | 1.48 (1.13 to 1.94) |
| January | Tight | 15 of 52 (28.8%) | 112 of 631 (17.7%) | 1.63 (1.03 to 2.57) |
| Feb to Apr | Tight | 19 of 73 (26.0%) | 85 of 381 (22.3%) | 1.17 (0.76 to 1.79) |
| Four months | Tight | 34 of 125 (27.2%) | 197 of 1,012 (19.5%) | 1.40 (1.02 to 1.91) |

- **Only section 5.1 = "not performed", loose, 180 days:** January 17 of 45; February to April 20 of 66; four months 37 of 111 (33%).
- **Audit of 28 Nov 22:15 UTC.** All 31 bundled hits of the four-month card were read by hand: 22 are the same works (same title or a "completion" title), 2 are the next stage of the same project, 7 are another object of the same buyer. So 9 of 31 (29%) are not the same purchase. With a tight object test the own count is 34 of 125 (27%) against 20% for finished works, ratio 1.40 (1.02 to 1.91). The bench could compute a random-day baseline for only 67 of the 125 signals, because the national tender file covers 14 months. We wrote hackathon/wave4/caveats/frt-pl-bzp-works-not-performed-4m.json (show as PARTIAL) and took the 9 bundles out, here and in the two sibling signals.
- **Cautions.**
  - January, where the split was found, is inside the PROVEN file. The fresh months alone do not pass.
  - The bench compares with random days of the same buyers (20%). Against finished works contracts the ratio is about 1.4 to 1.5.
  - The match is on title words. Of 26 bundled hits, 17 are the same title or a "completion" title; 9 are word matches only (a next stage, another object in the same place).
  - The text class "performed in part, ended early" still catches clauses that are not terminations (penalties waived, an employment contract ended). Section 5.1 is clean.
- **How rare:** 46 of 5,880 works notices in January say "not performed" (0.8%); 73 of 4,962 in February to April (1.5%). About 30 to 40 signals a month for the whole country.

**Worked cases (strict pairs, both notices read from the BZP API; single cases).**
1. **Powiat Opatowski**, construction of an industrial incubator at Włostów.
   - Saw: performance notice of 3 Jan 2025, "not performed" (https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd2bd5-0c4c-a0bf-aa0d-d80001d3c519).
   - Predicted: a new call for the same works by 2 Jul 2025.
   - Happened: 12 Jun 2025, "Dokończenie budowy Inkubatora Przemysłowego" (completion of the construction), notice 2025/BZP 00276381/01 (https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dda9ab-ddf9-b3d8-e710-760001decfd3). 160 days. Bundle W4FRD0128.
2. **Miasto Bielsko-Biała**, columbarium at the municipal cemetery.
   - Saw: 2 Jan 2025, "not performed" (https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd2b07-e45d-353b-aa0d-d80001d3b16f).
   - Happened: 14 Apr 2025, "Dokończenie budowy kolumbarium", notice 2025/BZP 00189425/01 (https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd7b3b-f819-c959-8f1b-b600017e5edb). 102 days. Bundle W4FRD0129.
3. **Gmina Kwilcz**, modernisation of the therapy workshop building.
   - Saw: 3 Jan 2025, "not performed" (https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd2bf9-5fa6-b9a1-aa0d-d80001d3cee1).
   - Happened: 15 May 2025, same title, notice 2025/BZP 00232638/01 (https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08dd939a-08ed-4785-eaaa-350001a45a0a). 132 days. Bundle W4FRD0103.

A fast case from the fresh months, where the notice gives no head start: Zamek Królewski na Wawelu, renovation of the manor in Stryszów, "not performed" on 20 Feb 2025, new call "dokończenie robót rozpoczętych w roku 2024" on 24 Feb 2025 (4 days; bundle W4FRD0613). The strict-pair leads for works run from 2 to 160 days; 6 of 17 are under 30 days.

**Bundles and pairs.**
- All-types signal: 35 bundles (27 hits, 8 misses; W4FRD0101 to 0139) after the audit.
- Four-month works signal: 40 bundles (22 hits, 18 misses) after the audit; it had 49 (31 hits), of which 9 were taken out on reading (W4FRD0111, 0123, 0611, 0614, 0704, 0705, 0707, 0709, 0718). The 22 that stay are the same works on both ends. 15 more bench hits are not bundled: 13 name a sole trader or civil partnership as contractor, 2 have the new call on the same day.
- Fresh-month works signal: 18 bundles (12 hits, 6 misses; W4FRD0601 to 0622) after the audit.
- Every bundle is a notice whose contractor is a company; notices of sole traders are left out, and e-mail addresses are removed from the saved notices.
- 29 Polish strict pairs are in `pairs.csv` (same buyer tax number, same title or a completion title, another procedure).

**What a supplier does.** A construction firm reads the "not performed" works notices each week (30 to 40 a month). About one in three is called again within six months, usually under the same title, and the old notice names the project, the value and the buyer. Half of the re-calls come within about two months, so the first week matters. For supplies and services the notice only tells when a recurring contract ended.

**What to tune.** Works only; section 5.1 = "not performed" only; the window (90 days catches 24%, 180 days 37%, 365 days 53%); a same-title or "dokończenie" match for fewer false hits.

**Who else sees it.** Anyone: the API is open and immediate. The notices are many (16,000 to 49,000 a month) and the failed ones are about 1% of them, so few will filter them.

### 3. United Kingdom: Find a Tender notices under the Procurement Act 2023

**Where it is public.** Find a Tender (https://www.find-tender.service.gov.uk/Notice/<id>). Since 2025 a buyer must publish a contract termination notice (UK11) when a contract ends for any reason, a contract performance notice (UK9) with ratings, and a contract change notice (UK10). The public date is the publication day. Detail (reason, dates, CPV) is in the open OCDS bulk files.

**What the notices are.** Tender list to 27 Nov 2026.
- UK11: 749 notices from 30 Apr 2025. After reading the reason and the dates:
  - 502 (67%) plain expiry or completion;
  - 114 (15%) only correct an earlier notice;
  - 46 ended early by date, with no reason;
  - 29 mutual agreement; 22 "other", early, no reason given; 16 other reason with text, early; 7 breach;
  - 13 on time or without detail.
- UK9: 77 notices from 26 Jan 2026: 37 met target, 13 slightly below, 3 below, 3 significantly below, 20 other or no score.
- UK10: 566 notices; 11 say the change is an extension until a new procurement is finished.

#### 3a. Contract terminated early. Verdict: PARTIAL (card `frt-uk-fts-contract-terminated-early`)
- **Rule:** "If a UK11 notice states an early end (breach, mutual agreement, or another stated or unstated reason with an early end date), expect a new competition notice of the same buyer for the same object, in another procedure, within 180 days."
- **Signals issued:** 74 (6 in 2025, 68 from February to November 2026), from 50 buyers. 32 have a closed window.
- **Followed (card):** 4 of 32 (12%, interval 5.0 to 28%). Random-day baseline 1.5%; matched buyers 1.2% (196). Lift 4.58 (0.55 to 38.42) and 5.00 (0.55 to 45.63). Median lead 86 days (67 to 110). Holds after the cut of 13 Apr 2026 (2 of 18, 2 of 14). It fails only on the hit-rate lower bound and the lift intervals.
- **On reading:** one of the 4 hits is another object (on-site catering against "Off Site Catering"). So 3 of 32 (9.4%).
- **Knob (window):** 90 days 2 of 48 (4.2%, lift 2.19); 180 days 4 of 32 (12%, lift 4.58); 365 days 1 of 5 (20%).
- **Splits of the 74:**
  - Sector: other 26, medical 23, construction 9, IT 8, transport 4, energy 4, lab 0.
  - Category: services 42, goods 25, works 7.
  - Value: quartiles about 90,000 / 292,000 / 1.06 million EUR.
  - How the ended contract was awarded: direct award 20, open procedure 17, below-threshold 31, other 6.
  - 17 of the 23 medical ones are single-medicine homecare lines of one health trust, without reason text.
  - None of the confirmed re-tenders is medical or laboratory.
- **Own count by title words (180 days):** 3 of 31. With a stated reason: 2 of 21. Above 100,000 EUR: 3 of 21, against 0 of 110 for plain expiry.
- **Timing:** the contracts were cut short by a median of 462 days. The notice appears a median of 14 days after the actual end (quartiles 3 and 33.5 days; 28% later than 30 days).
- **What the buyer does instead (closed 180-day windows):**

| Next step for the same object | After an early end | After plain expiry |
|---|---|---|
| New competition notice | 3 of 31 | 0 on reading |
| Direct award (UK5 transparency notice) | 4 of 31 (13%) | 13 of 217 (6%) |
| New contract notice in another procurement, no call seen | 4 of 31 (13%) | 31 of 217 (14%) |
| Contracts Finder call | 0 of 31 | 0 of 217 |

  Five UK5 notices follow an early end at any time, 4 to 47 days after the termination notice.

#### 3b. Control: contract expired or completed. Verdict: DEAD (card `frt-uk-fts-contract-expired`)
- 502 signals, 221 scoreable. 3 of 221 followed (1.4%, interval 0.5 to 3.9%); random-day baseline 1.4%; lift 0.99 (0.23 to 4.29); median lead 103 days.
- Knob: 90 days 2 of 376 (0.5%); 180 days 3 of 221; 365 days 2 of 47 (4.3%).
- The 3 hits are other needs by title (for example valuation against asset manager). A normal end does not show up as a new call under the same title; the re-tender was run before the contract ended.

#### 3c. Poor performance (UK9). Verdict: PARTIAL, too young (card `frt-uk-fts-poor-performance`)
- 19 notices with a rating below target; 1 has a closed window; 0 of 1. 16 are saved as open predictions.

#### 3d. Extension until re-procurement (UK10). Verdict: PARTIAL, too young (card `frt-uk-fts-change-extension`)
- 11 notices (a word rule gave 21; 10 were removed on reading). 2 have a closed window; 0 of 2 (90 days: 0 of 4). 8 are open.
- One hit in an open window with 1 day of lead (case 6 below).
- The two closed misses: Transport for London detection and enforcement infrastructure (the new procurement had already begun) and South Gloucestershire waste site insurance.

**Worked cases (strict pairs, pages read; single cases).**
1. **Leicester City Council**, fuel management system. UK11 of 5 Feb 2026, contract terminated before its start date (https://www.find-tender.service.gov.uk/Notice/010551-2026). New tender notice 20 Apr 2026 (https://www.find-tender.service.gov.uk/Notice/035700-2026). 74 days. Bundle W4FRD0306.
2. **Derbyshire County Council**, supply and lay of bond coat. UK11 of 18 May 2026 (https://www.find-tender.service.gov.uk/Notice/045196-2026). New tender 12 Oct 2026 (https://www.find-tender.service.gov.uk/Notice/096264-2026). 147 days. Bundle W4FRD0315.
3. **Staffordshire County Council**, emergency lighting inspection and maintenance framework. UK11 of 1 Jun 2026 (https://www.find-tender.service.gov.uk/Notice/051152-2026). New tender 7 Sep 2026 (https://www.find-tender.service.gov.uk/Notice/084613-2026). 98 days. Bundle W4FRD0316.
4. **Lichfield District Council**, Beacon Park irrigation. UK11 of 26 Oct 2026 (https://www.find-tender.service.gov.uk/Notice/100881-2026). New tender 25 Nov 2026 (https://www.find-tender.service.gov.uk/Notice/111489-2026). 30 days. Bundle W4FRD0336.
5. **The Industrial Dwellings Society (1885) Ltd**, door entry service. UK11 of 14 Jul 2026 (https://www.find-tender.service.gov.uk/Notice/066366-2026). New tender the next day, which says "this is a retender" (https://www.find-tender.service.gov.uk/Notice/066670-2026). 1 day: no head start. Bundle W4FRD0324.
6. **Police and Crime Commissioner for South Wales**, planned and reactive mechanical maintenance. UK10 of 5 Nov 2026 says the extension is "to allow time to complete the new tender process. This will be published by 6th Nov 2026" (https://www.find-tender.service.gov.uk/Notice/105387-2026). Tender 6 Nov 2026 (https://www.find-tender.service.gov.uk/Notice/105556-2026). 1 day. Bundle W4FRD0509.

**Direct award instead of a tender (two read cases).**
- Derby Homes, home removals: UK11 on 16 Feb 2026, UK5 on 20 Feb 2026. "Termination of previous contract was unforeseeable. This is to award a short-term contract ... without conducting a competitive tender procedure." Bundle W4FRD0308.
- Bournemouth, Christchurch and Poole Council, falconry: UK11 on 18 Mar 2026, UK5 on 24 Mar 2026, "Switching to direct award", 223,976 GBP. Bundle W4FRD0310.

**Bundles.** 79, all valid: early termination 43 (5 hits, 15 misses, 23 open), expiry control 9 (7 misses, 2 open), poor performance 16 open, extension 11 (1 hit, 2 misses, 8 open). Saved pages have e-mail addresses and contact names removed. Contracts with natural-person suppliers, care placements and interim staff are not bundled. 6 UK strict pairs are in `pairs.csv`.

**What a supplier does.** Read the reason text of each UK11, not the notice type: about 7 real early ends a month. Write to the buyer in the first week, because the replacement is as likely to be a direct award within days as a tender within three to five months. Contracts that failed before or just after their start are the best sub-class: 3 of the 5 verified re-tenders.

**What to tune.** The class of reason (breach, mutual agreement, failed start); value above 100,000 EUR; the window (90 days is too short: 4% against 12% at 180).

**Who else sees it.** Anyone on Find a Tender. But the notice type is 82% administrative, so a watcher of "UK11" alone drowns; the reading of the reason is the edge.

### 4. Other countries
Portugal, Hungary and Slovakia: see Part 1c (sub-lane W4FRC). Czechia, Spain, Romania, Croatia: not measured.

### 5. Data and method notes
- **Finnish dates:** this sub-lane uses no Finnish tender dates and no Hilma index. Sources are ANAC (Italy), BZP (Poland) and Find a Tender (UK) only. Nothing had to be re-counted.
- **Crawling:** BZP was read from the box with one request at a time, 1.2 seconds apart, backing off 60 seconds on 403, 429 or 5xx (Fly is refused). Find a Tender pages were fetched from Fly with back-off on 429. Two UK fetches ran in parallel before the 20:50 rule; none after.
- **Scoring:** every card was produced with `wave4/bench_fly.sh`; `bench.py` was not edited or run on the box.
- **Bench against own count:** the bench's hit rates are higher than my own counts in Poland because it matches differently. Both are given.
- **Class-rule fixes in round 2 (Poland):** "rozwiązania" as "solutions" (482 events fell to 329), and "odstąpiono od naliczenia kar umownych" (penalties waived; 1 more event in January, 2 in the fresh months). The cards above are from the corrected lists.


---

## Part 1c and 3c. Round 2 of sub-lane W4FRC: breach and termination registers (Portugal, Hungary, Slovakia) and what French buyers do after a liquidation

### Method statements (dates, crawling, persons)
- **Finnish dates:** `frt-fi-prh-bankruptcy` used the shared Hilma list, where a corrected call carries the correction date. It now points to `lab/corpus_extra/w4frt-fi-hilma-calls-2021-firstpub.jsonl` (63,110 rows: the 56,946 old rows plus 6,164 rows dated on the recovered first publication). Re-benched at 21:03 UTC, the card is unchanged: DEAD, 13 scoreable, 0 followed, lift 0.29. With all winner counts it is 55 predictions, 13% (7), lift 0.72 (before 0.73). No Finnish pair or bundle existed, and no other card of mine uses Hilma dates.
- **Crawling:** before 20:50 the Slovak register was read with 4 to 6 parallel workers. All were stopped at 20:52 and about 5,000 supplier pages already read were lost with the machines. The replacement (`jobs/sk_ref4/fetch.py`) made 2,009 requests with no errors, one at a time, 1.1 s apart, with back-off on 429 and 5xx. Every other fetch of this sub-lane was sequential.
- **Disk:** 2 MB of my probe pages were moved from /tmp to `work/probe_html/`. Nothing of mine is in ~/.cache.
- **Persons:** BASE masks the tax number of a natural person as '-'. I dropped 46 contracts with a natural-person supplier and 8 whose object is personal support to an office holder, then rebuilt the signal file, events and bundles. The first bench run, which still held them, was stopped before it scored. Slovak suppliers without a legal form are dropped (3 rows). Slovak reference PDFs carry a contact person and e-mail, so bundles hold only the text with those lines removed plus the row as JSON.

### 1. France: what does the buyer do instead?
Measured within 365 days at the same buyer for the same object:

| Group | n | New call | Award to another winner, no prior call | Direct award | Modification notice | Nothing on TED or BOAMP |
|---|---|---|---|---|---|---|
| Sole-winner liquidations | 219 | 14.2% | 2.7% | 0 | 0 | 83.1% |
| Control lots | 317 | 10.7% | not kept | not kept | not kept | 85.5% |
| Same events, random days | 2,190 | 15.0% | not kept | not kept | not kept | 81.7% |

The replacement of a liquidated contractor is not published as a direct award or as an Art. 72 modification. The source is BODACC "Procédures collectives" (Licence Ouverte / Etalab 2.0), https://bodacc-datadila.opendatasoft.com/explore/dataset/annonces-commerciales/.

All four extra cards are DEAD. The knob is the number of winners on the contract.

| Card | Scoreable | Followed | Random days | Lift | Median lead | Cautious | Balanced | Wide |
|---|---|---|---|---|---|---|---|---|
| `frt-fr-bodacc-liquidation-any-replacement` | 252 | 14% | 30% | 0.49 | 67 d | 216 → 15%, 0.50 | 252 → 14%, 0.49 | 282 → 14%, 0.46 |
| `frt-fr-bodacc-liquidation-early` | 132 | 17% | 24% | 0.70 | 118.5 d | 112 → 18%, 0.80 | 132 → 17%, 0.70 | 146 → 16%, 0.66 |
| `frt-fr-bodacc-liquidation-no-cession` | 178 | 13% | 20% | 0.66 | 63 d | 149 → 13%, 0.73 | 178 → 13%, 0.66 | 200 → 12%, 0.63 |
| `frt-fr-bodacc-liquidation-services-supplies` | 169 | 13% | 21% | 0.61 | 99 d | 144 → 13%, 0.61 | 169 → 13%, 0.61 | 193 → 13%, 0.61 |

- The any-replacement card counts awards and direct-award pre-notices too, so it is a demand signal, not a call prediction.
- The no-cession card uses hindsight: whether a sale of the business followed is known only later.
- A supplier should not act on a French liquidation notice alone.
- The next source to test is council decisions ("résiliation du marché", "marché de substitution").

### 2. Unreliable-supplier and breach lists

**Lithuania: not obtained.** The two lists on vpt.lrv.lt sit behind an interactive Cloudflare check. I tried the box, the fetch tool, the home connection and a home browser. I did not solve the check. No open dataset was found, so there is no signal file.

**Hungary: `frt-hu-ekr-contract-breach`, PARTIAL.**
- Source: EKR public register "Szerződésszegések", https://ekr.gov.hu/nyilvantartasok/hu/szerzodesszegesek (no licence text found on the page).
- Rule: if a Hungarian buyer reports a supplier to the register of serious contract breaches, expect a new competition notice from that buyer for the same object within 365 days.
- Result: 41 events, 14 scoreable, 36% (5 of 14) followed. Random days 32%, lift 1.10 (0.41 to 2.93). Matched organisations 7.1%, lift 3.67. Median lead 99 days.
- Knob (how hard the consequence was): 9 → 44%, 1.04; 14 → 36%, 1.10; 27 → 26%, 0.94.
- Limits: dates are estimated (the register shows the breach day, not the publication day), and the tender side is TED only. It is too small to carry a claim.
- Cases:
  - Fővárosi Vízművek, cleaning: breach entry 2024-04-04 (https://ekr.gov.hu/nyilvantartasok/api/szerzodesszeges/71161), call on 2024-07-16, 103 days later (https://ted.europa.eu/en/notice/-/detail/426176-2024).
  - Encs, bread: entry 2023-03-20, call 382046-2023 on 2023-06-27, 99 days later.
- Bundles: W4FRC0127–0148.

**Portugal: `frt-pt-base-contract-terminated`, PARTIAL.**
- Source: IMPIC open data of Portal BASE on dados.gov.pt, https://dados.gov.pt/pt/datasets/contratos-publicos-portal-base-impic-contratos-de-2012-a-2026/ (licence as stated on the dataset page). Field `tipoFimContrato` is 'Resolução do Contrato' (termination) or 'Revogação' (mutual agreement).
- Rule: if a Portuguese buyer reports a contract as terminated, expect a new call from that buyer for the same object within 365 days.
- Tender side: TED plus every Diário da República call 2023 to 2026 (105,055 rows, `lab/corpus_extra/w4frt-pt-base-anuncios.jsonl`). Value floor 75,000 EUR.
- Result: 463 events, 191 scoreable, 41% (79) followed. Random days 34%, lift 1.22 (0.94 to 1.58). Matched organisations 2.9%, lift 13.03. Same length of time just before the signal 41%. Median lead 90 days (middle half 36.5 to 181.5).
- Knob (how it ended and how it was first awarded): 156 → 47%, 1.25; 191 → 41%, 1.22; 333 → 38%, 1.23.
- Fails: lift over random days, estimated dates, cut date.
- Split by contract type, my own count on closed windows (termination of a contract first awarded by competition):

| Type | Followed | Random days |
|---|---|---|
| Works | 30 of 53 (56.6%) | 36.8% |
| Services | 32 of 74 (43.2%) | 42.0% |
| Supplies | 12 of 31 (38.7%) | 34.2% |

- Other classes: mutual agreement 31.7% against 26.1%; other procedures 15.8% against 14.5%.

**Portugal, works only: `frt-pt-base-works-terminated`, PARTIAL (subset chosen after seeing the split above).**
- Result: 125 events, 57 scoreable, 54% (31) followed. Random days 26%, lift 2.09 (1.28 to 3.43). Matched organisations 1.1%, lift 28.64. Just before the signal 24%. Median lead 126 days (46.5 to 191.5).
- Knob: 52 → 58%, 2.02; 57 → 54%, 2.09; 95 → 47%, 1.83.
- Fails only: estimated dates, and the cut-date check (23 of 40 before 2025-03-31, 8 of 17 after).
- Dates: the signal date is the contract end day the buyer reported. The day the closing report became public is not in the open data, nor on the BASE detail page (checked once).
- Lag sensitivity, if the report became public L days later:

| L (days) | Works: followed vs random days | All types: followed vs random days |
|---|---|---|
| 0 | 56.6% vs 37.2% | 46.8% vs 39.9% |
| 30 | 48.1% vs 39.8% | 40.9% vs 38.0% |
| 60 | 51.0% vs 36.3% | 39.7% vs 38.8% |
| 90 | 51.1% vs 37.7% | 37.4% vs 36.7% |
| 180 | 42.1% vs 33.4% | not computed |

  Works keep an edge at every lag; the general lift lives in the first 30 days.
- Cases:
  - IAMA (Azores), security services: contract closed 2023-02-01, call in Diário da República 2075/2023 on 2023-02-13 and on TED on 2023-02-15 (https://ted.europa.eu/en/notice/-/detail/97847-2023), 14 days. W4FRC0149.
  - Montemor-o-Velho, "Edifício Letra" works: terminated 2024-08-21, call 20377/2024 "… Conclusão dos Trabalhos" on 2024-10-01 (https://files.diariodarepublica.pt/cp_hora/2024/10/190/418180478.pdf), 41 days. W4FRC0177.
  - Aveiro, Escola Básica do Solposto: terminated 2024-05-16, call 22410/2024 "… - Novo Concurso" on 2024-10-24 (https://files.diariodarepublica.pt/cp_hora/2024/10/207/418257882.pdf), 161 days. W4FRC0168.
  - Medtech: ULS Baixo Mondego, ophthalmology lenses with equipment: revoked 2025-07-04, call on 2025-08-25 (https://ted.europa.eu/en/notice/-/detail/551189-2025), 52 days. W4FRC0161.
- What a supplier would do: watch works terminations at municipalities and prepare for a "conclusão dos trabalhos" call within about four months.
- What to tune: works only, value floor, breach words in the free text.
- Who else sees it: anyone who reads BASE; the terminated contractor and its subcontractors know earlier.
- To fix the dates: keep a weekly copy of the open-data zips; the first week a closing appears is a public date.

**Slovakia: `frt-sk-uvo-reference-unsatisfactory`, no lift in the sample (card label PARTIAL).**
- Source: ÚVO Evidencia referencií, https://www.uvo.gov.sk/udaje-o-hospodarskych-subjektoch-vedene-uradom/evidencia-referencii (no licence statement found). It has one page per supplier (15,047) and one PDF per reference.
- The PDF holds the rule word for word: "contract ended early by the buyer for the supplier's material breach: Áno / Nie". It also has the buyer's IČO and a public publication day, so no dates are estimated.
- Sample: 1,788 supplier pages (11.9%, seeded random order). A full polite crawl takes about five hours with the same script.
- About 0.9% of references are unsatisfactory, so the whole register should hold about 400 since 2023.
- Events: 42 (17 ended early for breach, 25 not).
- Card: 32 scoreable, 12% (4) followed. Random days 15%, lift 0.86 (0.27 to 2.77). Matched organisations 0.6%, lift 6.43 (0.54 to 76.12). Median lead 233.5 days (n=4).
- Knob: ended early for breach 11 → 0%, 0.47; plus not ended early 32 → 12%, 0.86; wide the same.
- The card's line "only signals already matched to a tender" is the bench's fixed text for an incomplete list. Here the file holds every unsatisfactory reference of the sample, hits and misses.
- My own count: 4 of 33 (12.1%) against 11.8% on random days. Satisfactory references of the same buyers: 17 of 117 (14.5%) against 14.0%.
- The 4 hits, read one by one, are not forced re-tenders:
  - two are change notices inside a dynamic purchasing system opened before the reference;
  - one is a different object;
  - one is the next yearly round (Vyšné Hágy, surgical staplers, medtech, https://ted.europa.eu/en/notice/-/detail/555990-2024, 328 days; a call for the same object was already out before the reference). W4FRC0195.
- One real case, window still open: Ústredná vojenská nemocnica SNP Ružomberok, new hospital in Prešov.
  - Contract of 550.8 million EUR, signed 2025-09-09, ended early on 2026-05-15 for the contractor's material breach.
  - Reference published 2026-05-19.
  - Call "… PREŠOV - ETAPA 2" published on 2026-05-20 (https://ted.europa.eu/en/notice/-/detail/345958-2026); it had been sent to TED on 2026-05-18.
  - Lead 1 day: the reference comes out when the replacement call is already written. W4FRC0194.
- Limits: the tender side is TED only (the national Vestník is not in the corpus), and many references are small marketplace orders.
- What a supplier would do: nothing with this register alone.
- What to test next: withdrawal notices in the Central Register of Contracts (crz.gov.sk) as the earlier signal, with this register as confirmation.

**Other countries**
- Estonia: no breach field in the open data.
- Latvia, Romania: no open list found.
- Czech Republic: the old register ended with the 2016 act.
- Spain: the Ministry of Finance page did not answer from the box or the fetch tool; not tested.
- Italy: left to the lane member on ANAC.
- Slovak ban register: 7 entries, too few.

### 3. UK Gazette x Find a Tender: not done
The corpus has Find a Tender only from 2026-06-30 (126 competition notices) and 791 UK TED competitions since 2021. The French code cannot be reused until the Find a Tender OCDS history is loaded as `corpus_extra`.

### One case versus measured
- **Measured:** the French shares, the Portuguese cards and lag table, the Hungarian card, the Slovak sample.
- **Single cases:** every worked case above, and the Slovak hospital.
- **Estimated dates:** Hungary and Portugal throughout.


---

## Part 3b. Supplier insolvency registers joined to current contract holders (sub-lane W4FRC)
Sub-agent sub-insolvency, lane w4-forced-retender, case ids W4FRC. State: 28 Nov 2026, 19:45 UTC.

### Short answer
- The idea was: when the only supplier of a running contract goes bankrupt, the buyer must tender again, so the insolvency register predicts a call.
- Measured on France with 1,440 events: it does NOT work as a tender alert. Both French cards are DEAD. After a liquidation the same buyer publishes a new call for the same object in 12% of cases (31 of 252). On random days the same buyers reach 22%. Lift 0.57.
- Narrowing to sole winners does not help (12%, 27 of 216, lift 0.58). Works contracts alone do not help. Receivership (redressement) is the same (12%, 42 of 338, lift 0.54).
- The forced re-tenders are real, but rare and hard to see in advance. 21 of our 50 French hit bundles are calls that say in words that they are a relaunch or follow a default. These are worked cases, not a measured effect.
- Norway: 90 events, but only 20 have a closed 365-day window. Too young to judge. Two clean worked cases. Card: PARTIAL (4 scoreable at the default setting, 0 followed).
- Finland: re-test of the old card with a tight same-object join. Card: DEAD (13 scoreable, 0 followed; with all winner counts 55 scoreable, 13%, lift 0.73).
- This contradicts the hope behind the old Finnish card (incumbent-distress-bankruptcy, n=18, lift 1.38). With a tight same-object join and a large sample the lift is below 1.

### Signal 1: frt-fr-bodacc-liquidation (France, liquidation judiciaire)
**Verdict (card): DEAD.** Card: hackathon/lab/cards/w4/frt-fr-bodacc-liquidation.md. Signal file: hackathon/lab/signals/w4/frt-fr-bodacc-liquidation.json.

**Where it is public.** BODACC, the French official bulletin of commercial announcements, family "procédures collectives". Open data API: https://bodacc-datadila.opendatasoft.com/api/explore/v2.1/catalog/datasets/annonces-commerciales/ . Free, no key, Licence Ouverte 2.0 (DILA). Daily. The announcement comes 1 to 3 weeks after the court judgment.

**Rule.** If BODACC announces the liquidation of a winner of a French buyer's running contract, expect a new competition notice from the same buyer for the same object within 365 days.

**How the list was built.**
- 706,365 BODACC announcements, January 2023 to November 2026.
- 55,013 French TED award notices carry a valid winner SIREN (first 9 digits of the SIRET, checksum tested): 43,726 firms.
- 2,798 announcements match a winner by exact SIREN. 11 records of natural persons were dropped. 1,101 firms have a classed proceeding.
- An event needs: award notice published before the BODACC date, and contract end after it.
- Contract end, lot level (1,440 events): lot period from the award notice 724, award + 24 months (nothing given) 674, award + stated duration 34, stated end date 8.
- Winners are counted per lot from the award notice XML. Liquidation: 593 events, 433 with a sole winner on the lot. Redressement: 847 events, 646 sole.
- Same object = the new call contains both operation word stems AND one lot word stem (or the three rarest title stems). Same buyer = same SIREN, or same name for national notices.
- Tender side: TED plus 155,359 national BOAMP calls (hackathon/lab/corpus_extra/w4frt-fr-boamp-national.jsonl).

**Numbers from the card (lot level, TED + BOAMP).**
- Signals: 593 in the file, 252 scoreable (window closed).
- Followed by a matching call: 12% (31 of 252), interval 8.8% to 17%.
- Baseline, same buyers on random days: 22%. Lift 0.57 (interval 0.38 to 0.85).
- Baseline, matched organisations without the signal: 0.3%. Lift 24. This only says these buyers tender often; it is not evidence for the signal.
- Same buyers in the 365 days BEFORE the signal: 18%.
- Median lead 98 days (middle half 30 to 194; n=31).
- Knob, number of winners: sole winner 216 predictions, 12% (27), lift 0.58. Plus 2-3 winners: 252, 12% (31), lift 0.57. All: 282, 12% (34), lift 0.55.
- First version (notice level, TED only, looser object match; cards kept in cards_v1_notice_level/): 103 scoreable, 33% (34), random days 39%, lift 0.86. Also DEAD.

**Our own comparison against contracts whose supplier did NOT go insolvent** (same buyers, sole-winner lots, running on the same day, supplier never in BODACC; script scripts/fr_lot.py, result work/fr_measure_lot.json).
- 365 days: liquidation, sole winner 13.8% (30 of 218). Random days 15.4%. Control lots 10.7% (34 of 317).
- 180 days: 11.9% (35 of 294). Random days 10.3%. Control lots 6.9% (32 of 462).
- So against control lots there is a small edge (about 1.3 times at 365 days, 1.7 times at 180 days). Against random days at the same buyer there is none. We did not compute an interval for the control comparison; treat it as weak.
- Calls that say "relaunch/default" in words and match the object: 2.3% (5 of 218) after a liquidation, 2.0% on random days.

**Works separately.** Sole-winner works lots: 11.0% (8 of 73) against 9.9% on random days. No lift.

**Sector split (liquidation, sole winner, 365 days).** Construction 10.5% (12 of 114) vs 9.6% random. Other 16.3% (22 of 135) vs 17.6%. Medical 1 of 18 (too few).
**Country.** France only.

**All 593 events today, any window state.** 69 followed by a same-object call, 248 not, 276 still open. Median lead of the 69: 66 days.

**Reverse check (recall).** 133 French calls from June 2023 to November 2026 say in words that they follow a liquidation or a default (94 are works). Of the 94 published from July 2024 on, the buyer had an earlier event on our list in 20 (21%). So the register join sees about one in five of the real forced re-tenders. The rest involve firms without a SIRET in the award notice, contracts below the EU threshold, or sub-contractors.

**Why it fails, as far as the data shows.**
- Many hits are routine renewals, not forced ones. Example: W4FRC0018, CHU Montpellier dental prostheses. Liquidation published 2025-12-23, contract end 2026-03-03, new call 2026-03-19. The call would have come anyway.
- A works lot is often finished, or taken over by the buyer of the failed firm (plan de cession), or relaunched as a small national procedure that is not in TED.
- Buyers with many lots tender similar objects all the time, so the random-day baseline is high.

**Worked cases (each is ONE case, not a measured effect).**
1. W4FRC0002, metalwork lot of a training building. Saw: BODACC 2026-04-19, Société Prouin, conversion to liquidation (https://www.bodacc.fr/pages/annonces-commerciales-detail/?q.id=id:A202600752840). The firm was sole winner of the lot in TED award 2743-2025 (https://ted.europa.eu/en/notice/-/detail/2743-2025). Predicted: a new call from CCI Rouen Métropole for the metalwork lot before 2027-04-19. Happened: 2026-05-06, TED 310387-2026 (https://ted.europa.eu/en/notice/-/detail/310387-2026), which says "Relance du lot après liquidation judiciaire du titulaire initial du marché". Lead 17 days.
2. W4FRC0005, partitions and ceilings lot of a care home extension. Saw: BODACC 2025-10-10, Buecher & Fils, liquidation opened (https://www.bodacc.fr/pages/annonces-commerciales-detail/?q.id=id:A202501953269); award TED 727944-2024. Predicted: a new call from EHPAD Marcel Krieg for lot 10. Happened: 2026-07-02, TED 455335-2026 (https://ted.europa.eu/en/notice/-/detail/455335-2026), "Marché de reprise de travaux du lot n°10". Lead 265 days.
3. W4FRC0001, stage lighting. Saw: BODACC 2025-12-02, Alterlite, conversion to liquidation (https://www.bodacc.fr/pages/annonces-commerciales-detail/?q.id=id:A202502314084). Happened: 2026-02-12, TED 102000-2026 (https://ted.europa.eu/en/notice/-/detail/102000-2026), same buyer (Communauté de Communes Porte Océane du Limousin), same lot. Lead 72 days.

**What a supplier would do with it.** Do not use it as a general alert. Use it as a watch list for one's own trade: when a direct competitor on the list is liquidated, call the buyers named in its award notices the same week. One BODACC line gives all its public buyers by SIRET.
**What to tune.** Number of winners (no effect here). Window 180 vs 365 days. Better candidates, not tested: liquidation early in the lot period; drop events followed by a plan de cession; supplies and services only where the contract has more than 12 months left.
**Who else can see it.** Everyone: BODACC is free and daily. Credit agencies and company-data sites sell insolvency alerts. We did not check whether a tender service already joins them to contract holders.

### Signal 2: frt-fr-bodacc-redressement (France, receivership as early warning)
**Verdict (card): DEAD.** Card: hackathon/lab/cards/w4/frt-fr-bodacc-redressement.md. Same source, same join, same licence.
**Rule.** If BODACC announces the opening of redressement judiciaire for a winner of a French buyer's running contract, expect a new competition notice from the same buyer for the same object within 365 days.
- Signals: 847 in the file, 338 scoreable. Followed: 12% (42 of 338), interval 9.3% to 16%.
- Random days at the same buyers: 23%. Lift 0.54 (0.38 to 0.76). Matched organisations: 0.3%.
- Median lead 117 days (middle half 52 to 232; n=42).
- Knob: sole winner 299 predictions, 13% (39), lift 0.57. Plus 2-3 winners 338, 12% (42), lift 0.54. All 380, 12% (45), lift 0.50.
- Own measurement, sole winner, 365 days: 15.1% (45 of 298) vs 17.5% on random days.
- Sectors (own measurement): construction 9.6% (15 of 157) vs 14.5% random; IT 4 of 13; transport 2 of 21; medical 1 of 10.
- All 847 events today: 83 followed, 329 not, 435 open.
- Worked case (one case): W4FRC0056, SIDR (La Réunion), works; Delgabat in redressement published 2025-07-25; new call 2026-02-02, TED 73559-2026 (https://ted.europa.eu/en/notice/-/detail/73559-2026), a "re consultation". Lead 192 days.
- Also in the data, not scored: sauvegarde 184 and plan de cession 145 events at notice level (work/fr_events_rx.json).

### Signal 3: frt-no-brreg-konkurs (Norway, Brønnøysund)
**Verdict (card): PARTIAL (too few signals to judge).** Signal file: hackathon/lab/signals/w4/frt-no-brreg-konkurs.json.
**Where it is public.** Enhetsregisteret open API, https://data.brreg.no/enhetsregisteret/api/enheter/<org number>. Free, no key, Norwegian open data licence (NLOD). Fields konkurs and konkursdato.
**Rule.** If a winner of a Norwegian buyer's running contract is declared bankrupt or forcibly dissolved, expect a new competition notice from the same buyer for the same object within 365 days.
- 10,051 Norwegian TED award notices; 6,587 winner organisation numbers looked up (checksum tested). 475 sole-trader winner mentions were skipped.
- 55 winners are in bankruptcy today with a date. About 301 are deleted and carry no date in the open API. That is a survivorship gap: older bankruptcies whose estate is closed are missing.
- 90 events: 79 bankruptcies (18 sole winner, 16 with 2-3 winners, 45 with 4 or more) and 11 forced dissolutions. The date is the register date; the public announcement follows within days (date basis "estimated").
- Only 20 events have a closed window. Own measurement: 30% (6 of 20) vs 35% on random days; control contracts of the same buyers 18% (12 of 68). Too few to conclude.
- Card (hackathon/lab/cards/w4/frt-no-brreg-konkurs.md): 90 signals in the file. Default setting (sole + 2-3 winners): 4 scoreable, 0 followed; random days 25%; lift 0.33 (interval 0.02 to 6.27). Sole winner only: 4, 0 followed. All winner counts: 20 scoreable, 35% (7), lift 0.81. No lead time at the default setting (no hits).
- Title reading of all 90: the word-stem match found a later call for 17. Only 5 are the same object. Those 5 are the hit bundles; the 12 others are other tenders of the same buyer.
- Worked case 1 (one case): W4FRC0086. Saw: Bertelsen & Garpestad AS, bankruptcy 2026-03-04 (https://data.brreg.no/enhetsregisteret/api/enheter/939015159); winner of E39 lot K3 Stormyra-Staurset, Statens vegvesen. Happened: 2026-06-24, TED 430990-2026 (https://ted.europa.eu/en/notice/-/detail/430990-2026), "K30 E39 Stormyra – Staurset: Completion". Lead 112 days.
- Worked case 2 (one case): W4FRC0090. Saw: Norsk Bibliotektransport AS, bankruptcy 2026-04-15 (https://data.brreg.no/enhetsregisteret/api/enheter/984704828); letter-post transport for Sykehusinnkjøp HF. Happened: 2026-05-05, TED 305112-2026 (https://ted.europa.eu/en/notice/-/detail/305112-2026). Lead 20 days. The same bankruptcy was followed by a new call from Politiets fellestjenester on 2026-07-07 (W4FRC0082, TED 465301-2026, lead 83 days).
- Open, live predictions (22 bundles). Medical: W4FRC0111, HECO Laboratorieutstyr AS, bankruptcy 2026-08-14, sole supplier of large steam sterilisers to Oslo University Hospital (award TED 66289-2025); window open to 2027-08-14. Works: W4FRC0113 and W4FRC0114, bankruptcy 2026-11-02, two school turnkey contracts of Oslobygg (awards TED 3830-2025 and 653978-2025).
- What to tune: number of winners; kind (bankruptcy vs forced dissolution). Re-score in six months: 70 of 90 windows are still open.
- Who else sees it: everyone, the register is free. Bankruptcies are also announced on the Brønnøysund announcement pages.

### Signal 4: frt-fi-prh-bankruptcy (Finland, re-test of the old card)
**Verdict (card): DEAD (on 13 scoreable signals).** Signal file: hackathon/lab/signals/w4/frt-fi-prh-bankruptcy.json.
- The 119 bankruptcy events of the old lane (work/incumbent-distress/fi_pairs.csv; Finnish trade register entries joined to award winners by business ID). No new register download was made here.
- Tightened: competition notices only, same buyer, same object (both of the two rarest title stems), 365 days, Hilma added as second tender list.
- Winners: 26 sole, 5 with 2-3 winners, 88 with 4 or more.
- Card (hackathon/lab/cards/w4/frt-fi-prh-bankruptcy.md): 119 in the file, 13 scoreable at the default setting, 0 followed (interval 0% to 23%). Random days 9.6%; lift 0.29 (0.01 to 6.06). Matched organisations 1.5%.
- Knob: sole winner 10 predictions, 0 came true. Plus 2-3 winners: 13, 0. All winner counts: 55, 13% (7), lift 0.73. No lead time (no hits at the default setting).
- The old lift of 1.38 does not survive the tight join. The sample is small; the verdict says "no evidence", not "proven absent".
- No bundles were written for Finland in this pass.

### Bundles (all validated with evlib.validate_bundle)
- /bulk3/runs/prompthack-viran/evidence/frt-fr-bodacc-liquidation/: 34 hits, 10 misses, 10 open (W4FRC0001 to W4FRC0054).
- /bulk3/runs/prompthack-viran/evidence/frt-fr-bodacc-redressement/: 16 hits, 5 misses, 5 open (W4FRC0055 to W4FRC0080).
- /bulk3/runs/prompthack-viran/evidence/frt-no-brreg-konkurs/: 5 hits, 14 misses, 22 open (W4FRC0081 to W4FRC0126; 5 numbers were removed after title reading showed a different object).
- pairs.csv: 55 hit rows (50 France, 5 Norway).
- Hit bundles are a chosen sample (calls that say relaunch first, then closest titles). They illustrate; the rates above are the measurement.
- French signal file in each bundle = the BODACC API record without the free-text judgment complement and without person fields. No person is named anywhere.

### What is measured and what is one case
- Measured: the four card verdicts, the control-lot comparison, the reverse check (20 of 94).
- One case each: every worked case above. The "relaunch" wording is strong evidence for that case only.

### Not done
- Czech ISIR, UK Gazette, Dutch CIR, Germany, Belgium, Sweden, Denmark, Baltics, Italy: not started. work/awards_small.parquet already holds the winner ids for CZE, SWE, NLD, DNK, EST, LVA, LTU, BEL.
- The Norway register lookup finished after the event list was built (6,502 of 6,587 looked up at that time; the missing ones were deleted entities without dates). scripts/no_events.py was not rerun.

