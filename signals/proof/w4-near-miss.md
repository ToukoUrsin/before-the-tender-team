# Lane w4-near-miss: the near-miss cards, settled with more data

Status: 28 Nov 2026 22:31 UTC. Lane lead plus four sub-teams (Sweden and Netherlands; Finland; Japan and China; Czechia and Spain).

What this lane did. Sixteen lab cards missed PROVEN by a small margin or by sample size. For each we went back to the same source, took more of it (more years, the complete list instead of a sample, sister lists) and ran the unchanged bench. No threshold and no bench code was changed. Where we also tried a stricter rule, it has a new id and stands beside the old one.

Short answer.
- **More data rescued none of the near misses on its own rule. It settled them.** Every lift that sat near the bar on a small sample moved to about 1.4 with a narrow interval: Skåne 1.50 to 1.42, Halland 1.46 to 1.38, Västra Götaland 1.27 to 1.38 (the three regions pooled: 1.38, interval 1.22 to 1.56), Market Court 1.21 to 1.37, Zhejiang 1.31 to 1.42, recurrence text 1.32 to 1.38, wide contract-end 1.33 to 1.33, Czech device commission 1.27 to 1.22. These are real signals of modest strength. They stay PARTIAL.
- **Two cards die.** New-build notices (lift 1.71 on 239 signals, 1.09 on 509) and incumbent bankruptcy in Finland (1.38 on 18 signals, 1.05 on 108). Both earlier lifts were small-sample noise.
- **The two no-winner cards fail on lead time for good.** On the complete lists the median lead is 25 days over 25,283 hits (cancelled tenders, 86,504 notices) and 20 days over 36,536 hits (lots without a winner, 166,529 notices). The lifts are strong and certain (3.25 and 2.32). The "29 days against 30" of the old card was a property of its small sample.
- **One near miss is now PROVEN, in the way the brief asked for: the Spanish equipment grants with a second list.** Lists of 2018 and 2019, complete TED list, one-year window: 148 of 1,070 codes (14%) quoted in a TED call, 12% for the first list and 15% for the second, median lead 243 days (card es-eqc-grants-2018-2019-one-year). The rate is low on TED alone; with the national platform it is 46% at 18 months.
- **Contract end date as a date: both cards say PROVEN, only the whole-title one survives our own check.** Loose title start: card lift 1.55 over 60,453 notices; by hand 10 of 20 hits are the same purchase, and with a fair baseline the lift is 1.39 (1.34 to 1.44). We show it as PARTIAL (caveat file hackathon/wave4/caveats/contract-end-same-object-timing.json). Whole title: card lift 1.78, corrected 1.62 (1.55 to 1.70), 15 of 20 hits the same purchase; it holds. The rule is carried by yearly medical supply contracts in Poland, Bulgaria and Romania; for laboratory instruments it comes true in 7% of cases.
- **Two cards are still short of signals, not of effect:** the Utrecht University calendar (24 of 27, lift 2.79; three signals short, the next windows close on 21 January 2027) and the Japanese hospital budget bills (20 of 25 in the one city with a tender list of several years, lift 5.07).
- **A weakness we found in the same-object cards:** about one hit in six shares only a generic title start with the earlier notice (by title comparison; by hand it is 8 of 20 for the loose contract-end card). The whole-title variants remove most of them.
- **Check of the cards that say PROVEN (28 November, 22:15 to 22:45 UTC).** Three cards. We read 20 random hits of each by hand (60 in all), and all 40 of our contract-end hit bundles. Spanish grants: 20 of 20 are the listed institute quoting the exact code. Whole-title contract end: 15 the same purchase, 3 unclear, 2 different; holds at a lower lift. Loose contract end: 10, 2 and 8; does not hold, shown as PARTIAL. We then compared every hit bundle of the four same-title cards lot by lot with the earlier notice: 36 of 152 are a different or unclear purchase and are removed (contract end 14 of 40, lots without a winner 13 of 40, cancelled tenders 6 of 40, recurrence text 3 of 32). 116 hit bundles remain for these four cards.


## Old verdict against new verdict

Rows in bold are the cards named in the lane brief. The other rows are sister files and stricter variants this lane made as checks.

| Signal | Old card | New card (more data) | Change |
|---|---|---|---|
| **winners-curse-no-winner** | PARTIAL; n=395; hit 30% (119 of 395); random days 7.8%; lift 3.83 (2.65 to 5.53); median lead 29.0 d | PARTIAL; n=151057; hit 24% (36536 of 151057); random days 10%; lift 2.32 (2.28 to 2.36); median lead 20.0 d | same verdict |
| winners-curse-no-winner-whole-title | none (new id) | PARTIAL; n=18152; hit 16% (2870 of 18152); random days 4.9%; lift 3.25 (3.03 to 3.50); median lead 20.0 d | new id |
| **cancelled-tenders-same-object** | PARTIAL; n=3000; hit 32% (954 of 3000); random days 9.5%; lift 3.33 (2.95 to 3.76); median lead 25.0 d | PARTIAL; n=86504; hit 29% (25283 of 86504); random days 9.0%; lift 3.25 (3.17 to 3.33); median lead 25.0 d | same verdict |
| cancelled-tenders-same-object-whole-title | none (new id) | PARTIAL; n=86504; hit 22% (18791 of 86504); random days 4.5%; lift 4.85 (4.69 to 5.01); median lead 22.0 d | new id |
| **contract-end-same-object** | PARTIAL; n=1052; hit 36% (383 of 1052); random days 27%; lift 1.33 (1.17 to 1.51); median lead 229.0 d | PARTIAL; n=56455; hit 36% (20494 of 56455); random days 27%; lift 1.33 (1.31 to 1.35); median lead 241.0 d | same verdict |
| **contract-end-same-object-timing** | PROVEN; n=1119; hit 32% (360 of 1119); random days 21%; lift 1.52 (1.32 to 1.75); median lead 258.0 d | PROVEN; n=60453; hit 32% (19522 of 60453); random days 21%; lift 1.55 (1.52 to 1.58); median lead 267.0 d | same verdict; **shown as PARTIAL** after our hand read (caveat file) |
| contract-end-same-object-timing-whole-title | none (new id) | PROVEN; n=60453; hit 21% (12625 of 60453); random days 12%; lift 1.78 (1.73 to 1.83); median lead 274.0 d | new id |
| **recurrence-bt95-any-dated-text** | PARTIAL; n=4315; hit 51% (2200 of 4315); random days 39%; lift 1.32 (1.25 to 1.38); median lead 331.0 d | PARTIAL; n=12045; hit 50% (5988 of 12045); random days 36%; lift 1.38 (1.34 to 1.42); median lead 365.0 d | same verdict |
| **facility-pipeline-new-build-notices** | PARTIAL; n=239; hit 24% (57 of 239); random days 15%; lift 1.71 (1.16 to 2.52); median lead 235.0 d | DEAD; n=509; hit 17% (88 of 509); random days 16%; lift 1.09 (0.82 to 1.44); median lead 204.5 d | **PARTIAL -> DEAD** |
| **se-skane-procurement-plan** | PARTIAL; n=56; hit 64% (36 of 56); random days 43%; lift 1.50 (1.05 to 2.14); median lead 200.5 d | PARTIAL; n=172; hit 58% (99 of 172); random days 40%; lift 1.42 (1.14 to 1.77); median lead 182.0 d | same verdict |
| **se-halland-procurement-plan** | PARTIAL; n=134; hit 48% (64 of 134); random days 33%; lift 1.46 (1.08 to 1.97); median lead 246.0 d | PARTIAL; n=183; hit 48% (88 of 183); random days 35%; lift 1.38 (1.08 to 1.77); median lead 245.5 d | same verdict |
| **se-vgr-procurement-plan-2026** | PARTIAL; n=69; hit 61% (42 of 69); random days 48%; lift 1.27 (0.93 to 1.73); median lead 110.0 d | PARTIAL; n=251; hit 61% (152 of 251); random days 44%; lift 1.38 (1.16 to 1.64); median lead 70.0 d | same verdict |
| se-regions-procurement-plans-pooled | none (new id) | PARTIAL; n=537; hit 59% (315 of 537); random days 42%; lift 1.38 (1.22 to 1.56); median lead 121.0 d | new id |
| **nl-utrecht-university-tender-calendar** | PARTIAL; n=26; hit 81% (21 of 26); random days 30%; lift 2.56 (1.41 to 4.63); median lead 103.0 d | PARTIAL; n=27; hit 89% (24 of 27); random days 31%; lift 2.79 (1.58 to 4.91); median lead 103.0 d | same verdict |
| **market-court-annulments** | PARTIAL; n=62; hit 56% (35 of 62); random days 47%; lift 1.21 (0.86 to 1.70); median lead 62.0 d | PARTIAL; n=240; hit 71% (171 of 240); random days 52%; lift 1.37 (1.19 to 1.59); median lead 58.0 d | same verdict |
| market-court-annulments-hilma | none (new id) | PARTIAL; n=240; hit 78% (188 of 240); random days 56%; lift 1.40 (1.23 to 1.59); median lead 49.5 d | new id |
| market-court-annulments-cleanobj | none (new id) | PARTIAL; n=196; hit 68% (134 of 196); random days 49%; lift 1.39 (1.17 to 1.66); median lead 68.0 d | new id |
| review-body-annulments-dk | none (new id) | PARTIAL; n=37; hit 49% (18 of 37); random days 43%; lift 1.14 (0.69 to 1.86); median lead 60.0 d | new id |
| review-body-annulments-pooled | none (new id) | PARTIAL; n=277; hit 68% (189 of 277); random days 50%; lift 1.36 (1.18 to 1.57); median lead 58.0 d | new id |
| **incumbent-distress-bankruptcy** | PARTIAL; n=18; hit 67% (12 of 18); random days 48%; lift 1.38 (0.78 to 2.43); median lead 80.0 d | DEAD; n=108; hit 47% (51 of 108); random days 45%; lift 1.05 (0.79 to 1.40); median lead 42.0 d | **PARTIAL -> DEAD** |
| incumbent-distress-bankruptcy-hilma | none (new id) | DEAD; n=109; hit 53% (58 of 109); random days 51%; lift 1.04 (0.81 to 1.34); median lead 28.0 d | new id |
| **infra-failures-fi-buildings** | PARTIAL; n=11; hit 91% (10 of 11); random days 48%; lift 1.82 (0.97 to 3.41); median lead 199.5 d | PARTIAL; n=89; hit 27% (24 of 89); random days 19%; lift 1.42 (0.83 to 2.44); median lead 138.5 d | same verdict |
| infra-failures-fi-buildings-hilma | none (new id) | PARTIAL; n=89; hit 44% (39 of 89); random days 37%; lift 1.19 (0.83 to 1.69); median lead 123.0 d | new id |
| **jp-hospital-budget-device-clauses** | PARTIAL; n=24; hit 58% (14 of 24); random days n/a; lift n/a; median lead 118.0 d | PARTIAL; n=27; hit 59% (16 of 27); random days n/a; lift n/a; median lead 118.0 d | same verdict |
| jp-hospital-budget-device-clauses-multiyear | none (new id) | PARTIAL; n=25; hit 80% (20 of 25); random days 14%; lift 5.07 (2.02 to 12.68); median lead 90.0 d | new id |
| **cn-zhejiang-procurement-intentions** | PARTIAL; n=1859; hit 68% (1270 of 1859); random days 52%; lift 1.31 (1.25 to 1.39); median lead 57.0 d | PARTIAL; n=3363; hit 72% (2435 of 3363); random days 51%; lift 1.42 (1.36 to 1.47); median lead 47.0 d | same verdict |
| **cz-device-commission** | PARTIAL; n=456; hit 50% (226 of 456); random days 39%; lift 1.27 (1.10 to 1.48); median lead 132.5 d | PARTIAL; n=872; hit 46% (399 of 872); random days 38%; lift 1.22 (1.09 to 1.36); median lead 149.0 d | same verdict |
| cz-device-commission-positive | none (new id) | PARTIAL; n=144; hit 51% (74 of 144); random days 45%; lift 1.15 (0.90 to 1.46); median lead 115.5 d | new id |
| **es-eqc-grants-all-calls** | PARTIAL; n=532; hit 29% (156 of 532); exact code, no chance baseline; median lead 319.0 d | PARTIAL; n=1621; hit 24% (389 of 1621); exact code, no chance baseline; median lead 315.0 d | same verdict |
| es-eqc-grants-2018-2019-one-year | none (new id) | PROVEN; n=1070; hit 14% (148 of 1070); exact code, no chance baseline; median lead 243.5 d | new id |
| es-eqc-grants-all-calls-placsp | none (new id) | PARTIAL; n=1621; hit 46% (747 of 1621); exact code, no chance baseline; median lead 287.0 d | new id |
| es-eqc-grants-2018 | none (new id) | PARTIAL; n=518; hit 19% (97 of 518); exact code, no chance baseline; median lead 275.0 d | new id |
| es-eqc-grants-2019 | none (new id) | PARTIAL; n=552; hit 22% (123 of 552); exact code, no chance baseline; median lead 310.0 d | new id |
| **es-eqc-grants-2021** | PARTIAL; n=217; hit 58% (125 of 217); exact code, no chance baseline; median lead 340.0 d | PARTIAL; n=217; hit 57% (124 of 217); exact code, no chance baseline; median lead 348.5 d | same verdict |
| **es-eqc-grants-2024** | PARTIAL; n=315; hit 19% (60 of 315); exact code, no chance baseline; median lead 329.0 d | PARTIAL; n=334; hit 20% (66 of 334); exact code, no chance baseline; median lead 329.0 d | same verdict |
| **es-eqc-grants-2025** | PARTIAL; nothing can be scored yet | PARTIAL; nothing can be scored yet | same verdict |
| es-eqc-grants-2018-placsp | none (new id) | PARTIAL; n=518; hit 44% (227 of 518); exact code, no chance baseline; median lead 265.0 d | new id |
| es-eqc-grants-2019-placsp | none (new id) | PARTIAL; n=552; hit 42% (231 of 552); exact code, no chance baseline; median lead 272.0 d | new id |
| es-eqc-grants-2021-placsp | none (new id) | PARTIAL; n=217; hit 64% (139 of 217); exact code, no chance baseline; median lead 335.0 d | new id |
| es-eqc-grants-2024-placsp | none (new id) | PARTIAL; n=334; hit 52% (173 of 334); exact code, no chance baseline; median lead 301.0 d | new id |

40 cards in all: 3 DEAD, 34 PARTIAL, 3 PROVEN. All cards: hackathon/lab/cards/w4/<id>.md. All signal files: hackathon/lab/signals/w4/<id>.json. bench.py and its thresholds are unchanged.

Of the PROVEN cards, 1 is shown as PARTIAL after this lane's own check (contract-end-same-object-timing; caveat file in hackathon/wave4/caveats/). So this lane stands behind 2 PROVEN.


Evidence bundles written by this lane, all checked by validate.py (under /bulk3/runs/prompthack-viran/evidence/<signal id>/W4NM...):

| Signal | Hits | Misses |
|---|---|---|
| winners-curse-no-winner | 27 | 14 |
| cancelled-tenders-same-object | 34 | 14 |
| contract-end-same-object-timing | 26 | 14 |
| recurrence-bt95-any-dated-text | 29 | 12 |
| se-skane-procurement-plan | 31 | 10 |
| se-halland-procurement-plan | 31 | 10 |
| se-vgr-procurement-plan-2026 | 37 | 10 |
| nl-utrecht-university-tender-calendar | 25 | 4 |
| market-court-annulments | 40 | 12 |
| incumbent-distress-bankruptcy | 6 | 5 |
| infra-failures-fi-buildings | 5 | 10 |
| jp-hospital-budget-device-clauses | 9 | 8 |
| jp-hospital-budget-device-clauses-multiyear | 15 | 5 |
| cn-zhejiang-procurement-intentions | 30 | 10 |
| cz-device-commission | 11 | 4 |
| es-eqc-grants-2018-2019-one-year | 38 | 12 |
| es-eqc-grants-all-calls-placsp | 41 | 10 |
| es-eqc-grants-2018 | 9 | 4 |
| es-eqc-grants-2019 | 10 | 3 |
| all | 454 | 171 |

---

# Lane lead: the cards built on TED


## TED: a lot closes with no winner -> same buyer relaunches the same object

**Verdict: PARTIAL** (bench: PARTIAL). Signal id winners-curse-no-winner.

- Rule: If a TED result notice reports a lot with no winner, expect a new competition notice from the same buyer in the same CPV group (3 digits) with the same title start within 90 days.
- Where public: TED result notices (eForms), all of TED: lot result BT-142 = no winner (clos-nw) or still open (open-nw) (https://ted.europa.eu/en/search/result?search-scope=ALL&form-type=result). Open data, free reuse (EU open data licence).
- Signals issued: 166529 (all of them, hits and misses); 151057 can be scored.
- Followed by the predicted tender inside the window: 36536 of 151057 (24%).
- Baseline, the same organisations on random days: 10%. Lift 2.32 (2.28 to 2.36). Matched organisations without the signal: 0.2%.
- Median lead: 20.0 days (middle half 7.0 to 43.0; 38% of hits come 30 days or more after the signal).
- Share of all tenders in scope that the signal caught: 5.4% (56229 of 1032884).
- After the cut date 2025-12-04: before 25% (26030 of 105775), after 23% (10506 of 45282).
- Why this verdict: fails: lead time (median 20.0 days (need 30))
- Old card: PARTIAL; n=395; hit 30% (119 of 395); random days 7.8%; lift 3.83 (2.65 to 5.53); median lead 29.0 d.

Knob: how long we wait for the new call

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 161423 | 15% (24809) | 3.0% (30958 of 1032884) | 2.96 |
| balanced | 90 | 151057 | 24% (36536) | 5.4% (56229 of 1032884) | 2.32 |
| wide | 180 | 135769 | 30% (41153) | 7.1% (73783 of 1032884) | 1.94 |

Evidence bundles written by this lane (/bulk3/runs/prompthack-viran/evidence/winners-curse-no-winner/W4NM...): 27 hits, 14 misses.

What changed. The old card held only the 857 no-winner notices that are in Viran's dataset sample (about 2% of TED; 395 scoreable; 3 notices were in it several times as language versions, 817 distinct notices). The new file is the complete list: every TED result notice with at least one lot without a winner, 1 January 2024 to 27 November 2026: 166,529 notices from 35,399 buyers. The 857 old events are kept verbatim.

Result. The lift is certain (2.32, interval 2.28 to 2.36; 24% against 10% on random days) and it holds after the cut date (25% before 4 December 2025, 23% after). But the card does not miss by a hair any more. **This contradicts the earlier reading** ("lead 29 days against 30"): on all of TED the median lead is 20.0 days over 36,536 hits; 38% of hits come 30 days or more after the notice and 22% (7,983) inside 7 days. The 29 days were a property of the small Viran sample. The hit rate is also lower than on that sample (24% against 30%).

Sector and country (a 20,000-notice random sample of the full list, stricter buyer match than the bench: exact name or the same national id; 4,533 hits of 18,458 with a closed window, 25%):

| Sector of the failed lot | Notices | New call followed | Median lead (days) |
|---|---|---|---|
| medical (CPV 33, 85) | 5,608 | 1,543 (28%) | 23 |
| lab (CPV 38) | 441 | 110 (25%) | 15 |
| construction (CPV 44, 45, 71) | 2,921 | 731 (25%) | 17 |
| IT (CPV 30, 48, 72) | 1,361 | 317 (23%) | 20 |
| transport (CPV 34, 60) | 1,336 | 295 (22%) | 20 |
| furniture (CPV 39) | 617 | 145 (24%) | 19 |
| energy (CPV 09, 31, 65) | 513 | 109 (21%) | 17 |
| other | 5,661 | 1,283 (23%) | 20 |

| Country | Notices | New call followed | Median lead (days) |
|---|---|---|---|
| Poland | 3,986 | 1,338 (34%) | 20 |
| Romania | 3,020 | 758 (25%) | 26 |
| Germany | 1,922 | 418 (22%) | 18 |
| France | 1,439 | 181 (13%) | 21 |
| Czechia | 916 | 264 (29%) | 19 |
| Bulgaria | 844 | 261 (31%) | 21 |
| Spain | 747 | 164 (22%) | 23.5 |
| Italy | 682 | 95 (14%) | 29 |
| Latvia | 355 | 140 (39%) | 21 |
| Sweden | 435 | 93 (21%) | 15 |
| Finland | 357 | 67 (19%) | 11 |

Medical supply is the largest single sector of failed lots (5,608 of 18,458 in the sample, 30%): hospitals buy in many lots and single lots fail.

The same weakness as in the cancelled-tender card: of the 4,533 hits in the sample, 2,757 (61%) have the same full title, 960 (21%) a close one, 816 (18%) only the same generic title start. Counting only same or close titles the hit rate is 20% (3,717 of 18,458).

What a supplier does. The notice arrives late, so the value is not the warning time but the fact: this buyer has an open need and a failed attempt. One in four posts a new call within 90 days, half of those within 20 days. A supplier who did not bid the first time gets a second chance and can ask the buyer why the lot failed.

What to tune. The waiting window: 30 days gives 15% coming true at lift 2.96, 180 days gives 30% at lift 1.94.

Who else sees it. The lot result code is a structured TED field; no alert service we know of sells "failed lots at your buyers".

Worked cases (each has an evidence bundle with both notices saved):
1. Hit. Fakultná nemocnica Trenčín (Slovakia). Result notice of 2024-12-18: "USG prístroj pre Urologické oddelenie" (ultrasound unit for the urology ward), no winner chosen (https://ted.europa.eu/en/notice/-/detail/775775-2024). Predicted: a new call for the same object by 2025-03-18. Happened: the same title on 2025-02-17, 61 days later (https://ted.europa.eu/en/notice/-/detail/105193-2025). Bundle W4NMWC-775775-2024.
2. Hit. Nemocnice Pardubického kraje (Czechia), "Expertní kolposkop": no winner on 2024-04-24 (https://ted.europa.eu/en/notice/-/detail/244013-2024); new call on 2024-06-06, 43 days later (https://ted.europa.eu/en/notice/-/detail/335584-2024). Bundle W4NMWC-244013-2024.
3. Miss. Медицински университет - Пловдив (Bulgaria), medical equipment in lots: a lot without a winner on 2025-02-19 (https://ted.europa.eu/en/notice/-/detail/112301-2025). No new call with this title in the next 90 days. Bundle W4NMWC-112301-2025.

Hand read of the bundles (28 November, 22:30 UTC). We compared each of the 40 hit bundles lot by lot with the earlier notice. 13 are a different or unclear purchase (a hospital's next drug or supply call in a numbered series, not the lots that found no winner) and are removed; 27 hits and 14 misses remain. The bundles are not a random sample, so this does not correct the card's hit rate, but it shows the rate is an upper bound: a same-title call from a buyer that publishes many calls a year under one title is often not the re-launch.


## A tender ends with no winner, and the same object comes back

**Verdict: PARTIAL** (bench: PARTIAL). Signal id cancelled-tenders-same-object.

- Rule: If a buyer's result notice reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days.
- Where public: TED result notices (eForms) in which no lot got a winner (https://ted.europa.eu/). Open data, free reuse (EU open data licence).
- Signals issued: 86504 (all of them, hits and misses); 86504 can be scored.
- Followed by the predicted tender inside the window: 25283 of 86504 (29%).
- Baseline, the same organisations on random days: 9.0%. Lift 3.25 (3.17 to 3.33). Matched organisations without the signal: 0.2%.
- Median lead: 25.0 days (middle half 8.0 to 65.0; 45% of hits come 30 days or more after the signal).
- Share of all tenders in scope that the signal caught: 4.6% (42393 of 918066).
- After the cut date 2025-08-20: before 28% (17118 of 60553), after 31% (8165 of 25951).
- Why this verdict: fails: lead time (median 25.0 days (need 30))
- Old card: PARTIAL; n=3000; hit 32% (954 of 3000); random days 9.5%; lift 3.33 (2.95 to 3.76); median lead 25.0 d.

Knob: how long we wait for the new call

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 86504 | 24% (21009) | 3.5% (31704 of 918066) | 4.08 |
| balanced | 180 | 86504 | 29% (25283) | 4.6% (42393 of 918066) | 3.25 |
| wide | 365 | 69641 | 34% (23600) | 6.0% (54857 of 918066) | 2.45 |

Evidence bundles written by this lane (/bulk3/runs/prompthack-viran/evidence/cancelled-tenders-same-object/W4NM...): 34 hits, 14 misses.

What changed. The old card scored 3,000 notices. Its note said "January 2025 to May 2026"; in fact the 3,000 were the earliest by date of a 6,000 sample and ran only from 2 January to 19 September 2025. The new file is the complete list: every TED result notice with no winner in any lot from 1 January 2024 to 31 May 2026 whose title has 12 characters or more, 86,504 notices from 23,921 buyers. All 3,000 old events are in it.

Result. The verdict does not move. 29% come back within 180 days against 9.0% on random days (lift 3.25, interval 3.17 to 3.33). The only failing check is still lead time: the median is 25.0 days, the same as on the small sample, and now over 25,283 hits. This is not a sampling accident. A no-winner notice is published late: 20% of the hits (5,103) come inside 7 days of it. 45% of hits (about 11,400) come 30 days or more after the notice.

Sector and country (a 20,000-notice random sample of the full list, stricter buyer match than the bench: exact name or the same national id; 5,620 hits of 20,000, 28%):

| Sector of the failed tender | Notices | New call followed | Median lead (days) |
|---|---|---|---|
| medical (CPV 33, 85) | 3,111 | 922 (30%) | 30 |
| lab (CPV 38) | 487 | 150 (31%) | 25.5 |
| construction (CPV 44, 45, 71) | 4,679 | 1,307 (28%) | 22 |
| IT (CPV 30, 48, 72) | 1,992 | 499 (25%) | 22 |
| transport (CPV 34, 60) | 1,635 | 455 (28%) | 23 |
| furniture (CPV 39) | 563 | 204 (36%) | 23 |
| energy (CPV 09, 31, 65) | 727 | 184 (25%) | 22 |
| other | 6,806 | 1,899 (28%) | 26 |

| Country | Notices | New call followed | Median lead (days) |
|---|---|---|---|
| Germany | 3,513 | 726 (21%) | 23.5 |
| Poland | 3,107 | 1,240 (40%) | 23 |
| Bulgaria | 1,329 | 495 (37%) | 30 |
| Italy | 1,285 | 134 (10%) | 52.5 |
| Czechia | 1,207 | 472 (39%) | 22 |
| Spain | 1,160 | 330 (28%) | 39.5 |
| France | 1,061 | 205 (19%) | 24 |
| Romania | 930 | 438 (47%) | 35 |
| Portugal | 649 | 69 (11%) | 61 |
| Sweden | 570 | 154 (27%) | 20 |
| Finland | 473 | 110 (23%) | 12.5 |

The deeper sector split is lane w4-cancel-deep's; these two tables only show that the grown file behaves the same in every sector.

A weakness we found while building the bundles. "Same object" in this rule means the new call's text contains the first 30 characters of the failed tender's title. We compared the two full titles for all 5,620 hits of the sample: 3,587 (64%) have the same title (similarity 0.9 or more), 1,160 (21%) a close title, 873 (16%) a different title that only shares a generic start such as "Framework agreement for the purchase of". So about one hit in six is the same buyer and the same CPV class, but not provably the same purchase. Counting only same or close titles, the hit rate on the sample is 24% (4,747 of 20,000). Our evidence bundles for this card show only pairs whose full titles agree.

What a supplier does. Watch result notices with no winner at the buyers you sell to. Three in ten come back within six months, most within two. Call the buyer the day the notice appears and ask what failed (price ceiling, specification, no bids): the new call is being written at that moment. Italy, Portugal, Spain and Romania give the longest warning.

What to tune. The waiting window (table above). A stricter object match (the whole title, not its first 30 characters) removes the one-in-six doubtful hits.

Who else sees it. Anyone reading TED result notices: the no-winner code is a structured field. Tender alert services show the new call when it comes; none we know of alerts on the failed one.

Worked cases (each has an evidence bundle with both notices saved):
1. Hit. Ústřední vojenská nemocnice - Vojenská fakultní nemocnice Praha (Czechia). Result notice of 2025-12-18: the tender "zdravotnická technika 2025 - nákup - endoskopický systém pro operativu báze lební" (endoscopy system for skull-base surgery) closed with no winner (https://ted.europa.eu/en/notice/-/detail/841108-2025). Predicted: a new call for the same object by 2026-06-16. Happened: the same title with "II." on 2026-05-12, 145 days later (https://ted.europa.eu/en/notice/-/detail/324214-2026). Bundle W4NMCAN-841108-2025.
2. Hit. Sieć Badawcza Łukasiewicz – Instytut Metali Nieżelaznych (Poland), pilot line for lithium cell prototyping: no winner on 2024-05-27 (https://ted.europa.eu/en/notice/-/detail/309678-2024); new call on 2024-09-09, 105 days later (https://ted.europa.eu/en/notice/-/detail/537595-2024). Bundle W4NMCAN-309678-2024.
3. Hit. Dārzkopības institūts (Latvia), laboratory equipment: no winner on 2025-05-12 (https://ted.europa.eu/en/notice/-/detail/299297-2025); new call with the same title on 2025-07-24, 73 days later (https://ted.europa.eu/en/notice/-/detail/483730-2025). Bundle W4NMCAN-299297-2025.
4. Miss. LUFA-Nord-West (Germany), "HPLC-MS/MS Triple Quad System": result notice without a winner on 2025-12-15 (https://ted.europa.eu/en/notice/-/detail/829221-2025). No new call from this buyer with this title in the next 180 days. Bundle W4NMCAN-829221-2025.

Hand read of the bundles (28 November, 22:30 UTC). We compared each of the 40 hit bundles lot by lot with the earlier notice. 6 are a different or unclear purchase (another batch of lots under the same title, not the cancelled ones) and are removed; 34 hits and 14 misses remain. The bundles are not a random sample, so this does not correct the card's hit rate, but it shows the rate is an upper bound: a same-title call from a buyer that publishes many calls a year under one title is often not the re-launch.


## Contract end date, and the same object comes back

**Verdict: PARTIAL** (bench: PARTIAL). Signal id contract-end-same-object.

- Rule: If an award notice states the contract's end date, expect the same buyer's new call in the same CPV group (first 4 digits) with the same title start between 12 months before and 3 months after that date.
- Where public: TED award notices (eForms): contract start, duration or end date, and maximum number of renewals (fields BT-536, BT-36, BT-537, BT-58) (https://ted.europa.eu/packages/monthly/). Open data, free reuse (EU open data licence).
- Signals issued: 124281 (all of them, hits and misses); 56455 can be scored.
- Followed by the predicted tender inside the window: 20494 of 56455 (36%).
- Baseline, the same organisations on random days: 27%. Lift 1.33 (1.31 to 1.35). Matched organisations without the signal: 0.4%.
- Median lead: 241.0 days (middle half 95.0 to 309.0; 87% of hits come 30 days or more after the signal).
- Share of all tenders in scope that the signal caught: 4.5% (41349 of 914834).
- After the cut date 2025-04-11: before 38% (15007 of 39578), after 33% (5487 of 16877).
- Why this verdict: fails: beats the same organisations on random days (lift 1.33 (95% interval 1.31 to 1.35) over a baseline of 27%; need 1.5 with the lower end above 1.2)
- Old card: PARTIAL; n=1052; hit 36% (383 of 1052); random days 27%; lift 1.33 (1.17 to 1.51); median lead 229.0 d.

Knob: which contracts count: only those that state no renewal, or also those that say nothing, or also those with option periods

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ['no renewal'] | 14138 | 39% (5480) | 1.0% (8903 of 914834) | 1.37 |
| balanced | ['no renewal', 'not stated'] | 56455 | 36% (20494) | 4.5% (41349 of 914834) | 1.33 |
| wide | ['no renewal', 'not stated', 'renewals allowed'] | 65416 | 33% (21355) | 4.7% (43207 of 914834) | 1.31 |

What changed. The old card scored a fixed sample of 3,000 award notices (1,052 scoreable). The new file is every usable eForms award notice on TED from June 2023 with one clear end date: 124,281 notices (27,902 state no renewal, 76,657 say nothing about renewal, 19,722 allow renewals). The sampled events of the old file are reproduced identically.

Result. The verdict does not move, and now it is settled: lift 1.33 with an interval of 1.31 to 1.35 (old: 1.33, interval 1.17 to 1.51). A lift of 1.5 is ruled out for the wide window of 12 months before to 3 months after the end date. The same buyers publish a same-object call in a window of that length on 27% of random days, so the wide window is too easy to hit.

What a supplier does. Use the timing version below (6 months before to 2 months after the end date, no-renewal contracts first), which passes every check.

Who else sees it. The end date is a structured field of every eForms award notice; contract-expiry lists are a standard product of tender data vendors.


## Contract end date as a date: the same object, close to the stated end

**Verdict: PARTIAL** (bench card: PROVEN; lowered by this lane's own check, caveat file hackathon/wave4/caveats/contract-end-same-object-timing.json). Signal id contract-end-same-object-timing.

- Rule: If an award notice states the contract's end date and no renewal, expect the same buyer's new call in the same CPV group (first 4 digits) with the same title start between 6 months before and 2 months after that date.
- Where public: TED award notices (eForms): contract start, duration or end date, and maximum number of renewals (fields BT-536, BT-36, BT-537, BT-58) (https://ted.europa.eu/packages/monthly/). Open data, free reuse (EU open data licence).
- Signals issued: 104559 (all of them, hits and misses); 60453 can be scored.
- Followed by the predicted tender inside the window: 19522 of 60453 (32%).
- Baseline, the same organisations on random days: 21%. Lift 1.55 (1.52 to 1.58). Matched organisations without the signal: 0.3%.
- Median lead: 267.0 days (middle half 196.0 to 336.0; 97% of hits come 30 days or more after the signal).
- Share of all tenders in scope that the signal caught: 3.9% (32378 of 841186).
- After the cut date 2025-04-24: before 34% (14222 of 42366), after 29% (5300 of 18087).
- Why this verdict: passes every fixed threshold
- Old card: PROVEN; n=1119; hit 32% (360 of 1119); random days 21%; lift 1.52 (1.32 to 1.75); median lead 258.0 d.

Knob: how far around the end date we look

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | [-120, 30] | 64421 | 28% (18009) | 3.1% (26056 of 841186) | 1.78 |
| balanced | 60 | 60453 | 32% (19522) | 3.9% (32378 of 841186) | 1.55 |
| wide | [-365, 90] | 56455 | 36% (20494) | 4.9% (41349 of 841186) | 1.33 |

Evidence bundles written by this lane (/bulk3/runs/prompthack-viran/evidence/contract-end-same-object-timing/W4NM...): 26 hits, 14 misses.

What changed. This card was already PROVEN on a sample (lift 1.52). We re-ran it on the complete list as a check, because the wide-window sister card was a near miss: 104,559 award notices, 60,453 with a closed window.

Result on the card. PROVEN, with a tight interval: 32% (19,522 of 60,453) against 21% on random days, lift 1.55 (1.52 to 1.58), median lead 267 days, 97% of hits 30 days or more ahead. It holds after the cut date (34% before 24 April 2025, 29% after).

Our own check lowers it to PARTIAL (28 November, 22:15 to 22:45 UTC). The card is not edited; the caveat file is hackathon/wave4/caveats/contract-end-same-object-timing.json. Two things fail when the cases are opened:
- Hand read. Of 20 hits drawn at random, 10 are the same purchase coming back, 2 are unclear and 8 are a different purchase that shares only the first 30 characters of the title. Examples of the 8: ready-mixed concrete for another district, road 175 instead of roads 105 and 109, lot number 020 instead of 002, another equipment project published days after the award. Scaled, the real rate is about 16% to 19%, not 32%.
- Baseline. The bench draws random days from 2022 to 2026. For more than half of the notices (4,602 of 8,000 in our sample) the buyer had never used the title before the contract's own call, so random days before that call are empty by construction and the baseline is too low. We counted again with only those random windows that start after the buyer first published the object (8,000 notices drawn by hash, the bench's own buyer groups, 80 random days per notice; 6,202 notices have five or more such windows): 35.7% against 25.6%, lift 1.39 (1.34 to 1.44). That is under the 1.5 bar. Random days of 2024 to 2026 only, the years where the end dates fall, give 21.7% and lift 1.43 (1.38 to 1.48).
- The buyer match is not the problem: in 24 of 2,484 hits (1.0%) the call carries another buyer name than the award, and all but one of those are the same body written differently.

What stays true. A stated end date does move the timing of the buyer's next call with the same title start: lift 1.39, interval clear of 1.2. It is a real signal of modest strength, like the other near misses in this report. The whole-title version further down is the one that holds.

Bundles. After the hand read we removed 14 of our 40 hit bundles: 7 a different purchase and 7 unclear, all from hospitals that publish many drug or supply calls under one title. They are moved to /bulk3/runs/prompthack-viran/w4-near-miss/removed_bundles/ and logged in the evidence reject list. 26 hits and 14 misses remain; each of the 26 was compared lot by lot with the ended contract's own call.

What a supplier does. For each award at a target buyer, note the stated end date. Start the conversation 9 to 12 months before it; a call with the same title start appears on TED between 6 months before and 2 months after that date in one case out of three, and by hand about half of those are the same purchase. For alerts use the whole-title rule.

What to tune. The window around the end date. The narrow window (4 months before to 1 month after) gives lift 1.78 with 28% coming true; the wide one (12 months before to 3 after) gives 36% coming true but lift 1.33.

Where it works (a 20,000-notice random sample of the full list; our own count with a stricter buyer match, 5,080 hits of 13,176 notices with a closed window). The rule is carried by yearly supply contracts in a few countries:

| Country | Notices | New call followed |
|---|---|---|
| Poland | 5,340 | 2,968 (56%) |
| Romania | 1,710 | 745 (44%) |
| Bulgaria | 1,046 | 536 (51%) |
| Czechia | 783 | 184 (23%) |
| Germany | 1,507 | 230 (15%) |
| Spain | 413 | 71 (17%) |
| France | 477 | 28 (6%) |
| Sweden | 167 | 6 (4%) |
| Greece | 180 | 3 (2%) |

| Sector | Notices | New call followed |
|---|---|---|
| medical (CPV 33, 85) | 3,327 | 1,820 (55%) |
| energy (CPV 09, 31, 65) | 834 | 361 (43%) |
| transport (CPV 34, 60) | 1,114 | 251 (23%) |
| IT (CPV 30, 48, 72) | 887 | 179 (20%) |
| construction (CPV 44, 45, 71) | 1,198 | 233 (19%) |
| lab (CPV 38) | 334 | 24 (7%) |
| other | 5,197 | 2,165 (42%) |

Read this before selling the rule: for medical supplies in Poland, Romania and Bulgaria more than half of the stated end dates are followed by the same call; for laboratory instruments (7%) and in France, Sweden or Greece almost none are. Instruments are bought once, not on a yearly contract.

Title check: of the 5,080 hits, 2,615 (51%) have the same full title as the ended contract, 1,376 (27%) a close one, 1,089 (21%) only the same title start.

Worked cases (each has an evidence bundle with both notices saved):
1. Hit. Uniwersytecki Szpital Kliniczny w Poznaniu (Poland). Award notice of 2024-07-03 for "Systemy implantów ślimakowych" (cochlear implant systems) states "Duration end date: 31/12/2025" (https://ted.europa.eu/en/notice/-/detail/396823-2024). Predicted: the same buyer's new call for the same object between 2025-07-04 and 2026-03-01. Happened: 2026-01-29, 575 days after the award notice (https://ted.europa.eu/en/notice/-/detail/66611-2026). Bundle W4NMCE-396823-2024.
2. Hit. Instytut Ekspertyz Sądowych (forensic research institute, Poland), reagents and laboratory materials for DNA analysis. Award notice of 2024-04-25 states "Duration end date: 31/12/2024" (https://ted.europa.eu/en/notice/-/detail/248164-2024). New call with the same title on 2025-02-13, 44 days after the end date and 294 days after the award notice (https://ted.europa.eu/en/notice/-/detail/98300-2025). Bundle W4NMCE-248164-2024.
3. Removed after the hand read. Warszawski Uniwersytet Medyczny (Poland), "laboratory materials and accessories, in packages". Award notice of 2025-09-30, new call with the same title on 2026-07-23. The buyer published 19 calls under this title in two years and the packages differ (test accessories in the award, consumables for one maker's pipetting station in the new call). The bench counts it as a hit; we do not.


## TED BT-95: any recurrence text that contains a date or period

**Verdict: PARTIAL** (bench: PARTIAL). Signal id recurrence-bt95-any-dated-text.

- Rule: If a buyer's notice has a recurrence text (BT-95) with a future date or period, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date.
- Where public: TED notices, recurrence statement: eForms field BT-95 (RecurringProcurementDescription) and, before November 2023, the same statement in the older form (section VI.1, estimated timing for further notices) (https://ted.europa.eu/packages/monthly/). Open data, free reuse (EU open data licence).
- Signals issued: 31875 (all of them, hits and misses); 12045 can be scored.
- Followed by the predicted tender inside the window: 5988 of 12045 (50%).
- Baseline, the same organisations on random days: 36%. Lift 1.38 (1.34 to 1.42). Matched organisations without the signal: 15%.
- Median lead: 365.0 days (middle half 281.0 to 638.0; 95% of hits come 30 days or more after the signal).
- Share of all tenders in scope that the signal caught: 3.3% (13173 of 403233).
- After the cut date 2024-03-06: before 50% (4189 of 8442), after 50% (1799 of 3603).
- Why this verdict: fails: beats the same organisations on random days (lift 1.38 (95% interval 1.34 to 1.42) over a baseline of 36%; need 1.5 with the lower end above 1.2)
- Old card: PARTIAL; n=4315; hit 51% (2200 of 4315); random days 39%; lift 1.32 (1.25 to 1.38); median lead 331.0 d.

Knob: how far from the stated date we still count the call

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 12598 | 40% (5091) | 2.4% (9741 of 403233) | 1.39 |
| balanced | 90 | 12045 | 50% (5988) | 3.3% (13173 of 403233) | 1.38 |
| wide | 270 | 9541 | 60% (5741) | 4.7% (19022 of 403233) | 1.14 |

Evidence bundles written by this lane (/bulk3/runs/prompthack-viran/evidence/recurrence-bt95-any-dated-text/W4NM...): 29 hits, 12 misses.

What changed. The old file started on 1 November 2023 (eForms only, 16,434 notices, 4,315 scoreable). The same statement exists in the older TED form (section VI.1, estimated timing for further notices), and our TED copy keeps it in the same column. We read every notice of 2 January to 31 October 2023 with such a text (19,208 notices) through the same date parser: 15,441 more events, 31,875 in all, 12,045 with a closed window.

Result. Stays PARTIAL. 50% (5,988 of 12,045) are followed by a new call of the same buyer in the same 4-digit CPV within 90 days either side of the stated date, against 36% on random days: lift 1.38 (interval 1.34 to 1.42; old 1.32, interval 1.25 to 1.38). A lift of 1.5 is ruled out. It beats matched buyers clearly (lift 3.42), the median lead is 365 days, and it holds after the cut date (50% before 6 March 2024, 50% after). The one failing check is the same as before: buyers that write a recurrence date are frequent buyers in that CPV anyway.

What a supplier does. Treat a stated recurrence date as a calendar entry for an account you already follow, one year ahead. It tells you when, not whether: the same buyer would publish such a call in the window on one random day in three.

What to tune. The distance from the stated date: 30 days either side gives 40% coming true (lift 1.39), 270 days gives 60% (lift 1.14).

Who else sees it. The field is public in every TED notice; few suppliers read it because it is free text in 24 languages.

Title check (our own count on a 6,000-notice random sample with closed windows, stricter buyer match than the bench). The rule asks only for the same buyer and the same 4-digit CPV. 2,592 of the 6,000 (43%) have such a call in the window. We compared its title with the title of the notice that carried the recurrence text, taking the closest call: 1,117 (43% of the hits) have the same title, 587 (23%) a close one, 888 (34%) a different one. So in about one signal in five (1,117 of 6,000) the same contract provably came back in the stated window. The evidence bundles show only such pairs.

Worked cases (each has an evidence bundle with both notices saved; 29 hits and 12 misses in all; 3 more hits were removed after a lot-by-lot read at 22:30 UTC because the new call bought other items under the same title):
1. Hit. Szpitale Tczewskie S.A. (hospital, Poland), pharmaceuticals, sutures and dressings. Notice of 2024-06-11 says "CO 12 MIESIECY" (every 12 months) (https://ted.europa.eu/en/notice/-/detail/343215-2024). Predicted: a new call in the same CPV class between 2025-03-13 and 2025-09-09. Happened: 2025-06-11, 365 days later, same title (https://ted.europa.eu/en/notice/-/detail/375136-2025). Bundle W4NMBT-343215-2024.
2. Hit. Szpital Kliniczny MSWiA z Warmińsko-Mazurskim Centrum Onkologii w Olsztynie (hospital, Poland), contrast media for imaging. Notice of 2025-02-03 says "Przewidywany termin kolejnego postępowania w 2026 roku" (next procedure expected in 2026) (https://ted.europa.eu/en/notice/-/detail/72374-2025). Predicted: between 2026-04-03 and 2026-09-30. Happened: 2026-07-06, 518 days later, same title (https://ted.europa.eu/en/notice/-/detail/462163-2026). Bundle W4NMBT-72374-2025.
3. Miss. ZZOZ w Ostrowie Wielkopolskim (hospital, Poland), disinfectants and cleaning supplies. Notice of 2023-04-12 says "2024" (https://ted.europa.eu/en/notice/-/detail/220248-2023). No competition notice of this buyer in the same CPV class between 2024-04-02 and 2024-09-29. Bundle W4NMBT-220248-2023.


## TED: a works or design notice for a new hospital, clinic or lab building

**Verdict: DEAD** (bench: DEAD). Signal id facility-pipeline-new-build-notices.

- Rule: If a buyer publishes a works or design notice for a new hospital, clinic or lab building, expect a competition notice from the same buyer for medical, lab or furnishing equipment that mentions the new building within 730 days.
- Where public: TED works and design notices whose title names a new hospital, clinic, laboratory or research building, January 2021 to November 2026 (local TED mirror from 2023, lab corpus for 2021 and 2022) (https://ted.europa.eu/). Open data, free reuse (EU open data licence).
- Signals issued: 692 (all of them, hits and misses); 509 can be scored.
- Followed by the predicted tender inside the window: 88 of 509 (17%).
- Baseline, the same organisations on random days: 16%. Lift 1.09 (0.82 to 1.44). Matched organisations without the signal: 38%.
- Median lead: 204.5 days (middle half 77.8 to 463.5; 85% of hits come 30 days or more after the signal).
- Share of all tenders in scope that the signal caught: 42% (387 of 925).
- After the cut date 2023-02-28: before 16% (58 of 356), after 20% (30 of 153).
- Why this verdict: no better than the same organisations on a random day: lift 1.09, interval 0.82 to 1.44, a lift of 1.5 is ruled out
- Old card: PARTIAL; n=239; hit 24% (57 of 239); random days 15%; lift 1.71 (1.16 to 2.52); median lead 235.0 d.

Knob: how long after the building notice we wait

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 609 | 12% (71) | 20% (187 of 925) | 1.18 |
| balanced | 730 | 509 | 17% (88) | 42% (387 of 925) | 1.09 |
| wide | 1100 | 387 | 21% (83) | 60% (551 of 925) | n/a |

What changed. The old card took each buyer's first new-build notice in our TED copy of 2023 to 2026 (437 buyers, 239 scoreable). A buyer that had been building since 2021 was dated by a late trade lot, so its equipment calls looked like they followed the "first" notice. We ran the same filters over 2021 and 2022 as well: 692 buyers (231 first seen in 2021, 121 in 2022, 54 in 2023, 120 in 2024, 87 in 2025, 79 in 2026). Of the old 437 buyers, 337 keep their date, 101 move to an earlier first notice.

Result. The lift disappears. 88 of 509 buyers (17%) publish an equipment call that names the new building within two years; the same buyers do so on 16% of random days (lift 1.09, interval 0.82 to 1.44). Matched hospitals and universities without a building notice do it more often (38%). The old lift of 1.71 came from the cut at January 2023. **This contradicts the earlier claim** (lab card facility-pipeline-new-build-notices, PARTIAL, lift 1.71).

What still stands. The lead is long when the call does come (median 204.5 days, 85% of hits 30 days or more ahead), and after February 2023 the hit rate is 20% (30 of 153) with a lift of 1.76 (interval 1.02 to 3.03): weak evidence, small sample. The building notice is useful as context for one named project (the worked cases of wave 3 are real), not as a rule that beats chance across buyers. The judge's remark that the construction tender is a clear signal for a hospital is about a single project; as a mass rule on "first works notice of a buyer" it does not beat the buyer's normal buying rhythm.

What a supplier does. Do not buy a list of "buyers with a new-build notice". Follow named projects instead (the project-code and named-building signals of the other lanes).

Left-censoring remains for buyers building before 2021; more years before 2021 would only push more first notices earlier.


## Stricter check of "same object": the whole title

Why. In the three same-object cards above, "same object" means that the new call's text contains the first 30 characters of the earlier title. While building the evidence bundles we found that about one hit in six shares only a generic title start. So we ran the three cards again with a stricter pattern, the first 80 characters of the title, and nothing else changed. These are new ids; the cards above are untouched.

| Card | Signals scored | Came true | Random days | Lift | Median lead | Verdict |
|---|---|---|---|---|---|---|
| cancelled-tenders-same-object-whole-title (complete list) | 86,504 | 18,791 (22%) | 4.5% | 4.85 (4.69 to 5.01) | 22 days | PARTIAL: lead time |
| winners-curse-no-winner-whole-title (20,000-notice random sample) | 18,152 | 2,870 (16%) | 4.9% | 3.25 (3.03 to 3.50) | 20 days | PARTIAL: lead time |
| contract-end-same-object-timing-whole-title (complete list) | 60,453 | 12,625 (21%) | 12% | 1.78 (1.73 to 1.83) | 274 days | PROVEN |

What it shows.
- The stricter match removes about a quarter to a third of the hits (cancelled 29% to 22%, lots without a winner 24% to 16%, contract end 32% to 21%). It removes more of the chance matches: every lift goes up (3.25 to 4.85, 2.32 to 3.25, 1.55 to 1.78).
- It does not change any verdict on the cards. The two no-winner cards still fail on lead time only (22 and 20 days). Both contract-end timing cards say PROVEN (1.55 loose, 1.78 whole title); our own check below shows the loose one as PARTIAL and puts the whole-title one at 1.62.
- Contract-end timing, whole title, at the three knob settings: 4 months before to 1 month after the end date 18% come true (lift 2.20); 6 months before to 2 after 21% (1.78); 12 months before to 3 after 23% (1.43). It holds after the cut date (22% before 24 April 2025, 18% after).
- Cancelled, whole title: 90 days 19% (lift 6.44), 180 days 22% (4.85), 365 days 25% (3.15).

Check of the PROVEN whole-title contract-end card (28 November, 22:15 to 22:45 UTC).
- Hand read of 20 random hits: 15 are the same purchase coming back, 3 are unclear (yearly drug supply of hospitals that publish 5 to 16 calls under the same title) and 2 are a different purchase (IT equipment: printers in the award, PCs in the new call; a drug framework for other drugs). Scaled, about 16% to 19% of the end dates bring the same purchase back, where the card says 21%.
- Baseline, counted as for the loose card (random windows only after the buyer first published the object; 5,775 of 8,000 sampled notices): 24.0% against 14.8%, lift 1.62 (1.55 to 1.70). Random days of 2024 to 2026 only: lift 1.66 (1.58 to 1.75). For buyers that had published the object before (2,126 notices): 49.1% against 32.5%, lift 1.51 (1.44 to 1.58).
- Buyer match: 14 of 1,622 hits (0.9%) carry another buyer name, nearly all the same body written differently.
- Verdict: it holds, at lift 1.62 and not the card's 1.78. No caveat file. The lift is at the bar for repeat buyers (1.51), so treat it as a narrow pass.

What a supplier does. Use the whole-title version for alerts: fewer alerts, and three in four of them the same purchase (15 of 20 read by hand). Use the loose version only to count how often a buyer comes back at all.

Limits. The complete no-winner-lot list (166,529 notices) with the 80-character pattern did not fit on the bench machine (it ran out of temporary disk), so that card is scored on the 20,000-notice random sample; the hit rate and lift are unbiased, the share of tenders caught is not comparable. The evidence bundles of the three base cards were chosen with full-title agreement (similarity 0.9 or more), so they show this stricter rule too. Even so, a lot-by-lot read of the 152 hit bundles of the four same-title cards found 36 that are a different or unclear purchase (contract end 14 of 40, lots without a winner 13 of 40, cancelled tenders 6 of 40, recurrence text 3 of 32). They are removed. Nearly all are hospitals that publish many drug or supply calls a year under one title.


---

# National sources: where each is public, what a supplier does with it, who else sees it

The sub-team sections below give the numbers, knob tables and worked cases. This table adds what they leave out. Where we write "no licence printed", the source is an official public document or page with no reuse terms on it; we did not find a licence text.

| Signal | Where public | What a supplier does | Who else sees it |
|---|---|---|---|
| Region Skåne procurement plan (se-skane-procurement-plan) | Yearly PDF on skane.se (https://www.skane.se/siteassets/gora_affarer/dokument/upphandlingsplan_2026.pdf); older years only in the Internet Archive. No licence printed. | Read the plan when it comes out early in the year. A named device row is on TED within 18 months in 58% of cases (99 of 172), half a year ahead on median. Use it as a calendar for the account: the region tenders the same class anyway on 40% of random days. | Any supplier who reads Swedish. The plan is written for suppliers. |
| Region Halland procurement plan (se-halland-procurement-plan) | PDF on regionhalland.se, one or two versions a year. No licence printed. | Same use. 48% (88 of 183) come within 18 months, eight months ahead on median. | Same. |
| Västra Götaland procurement plans (se-vgr-procurement-plan-2026) | PDFs in the region's public records archive (https://www.vgregion.se/om-vgr/organisation-och-verksamhet/inkop/inkopsorganisation/). No licence printed. | Same use, shorter warning: 61% (152 of 251) within 285 days, 70 days ahead on median. | Same. |
| Utrecht University tender calendar (nl-utrecht-university-tender-calendar) | HTML table on uu.nl (https://www.uu.nl/organisatie/praktische-zaken/informatie-voor-leveranciers/aanbestedingskalender). The page has no date and no licence; rows are dated by Internet Archive captures. | Check the page every month and keep your own dated copy. 24 of 27 listed items came on TED within a year (89%), 103 days ahead on median, against 31% on random days. The best lift in this lane, on a sample three signals short of the bar. | The page is written for suppliers. No alert service carries it. |
| Japanese hospital budget bills (jp-hospital-budget-device-clauses and its multi-year sister) | Budget bill PDFs on each city's or prefecture's own site, every February and March. Tender lists: JETRO register and the KKJ portal API (https://www.kkj.go.jp/api/), both free. No licence printed on the bills. | Read the important-asset clause of each hospital bill. A named device (CT, linear accelerator) is tendered inside the fiscal year in 6 to 8 cases of 10, three to four months after the bill. | Local dealers who follow council papers. No service in English. |
| Zhejiang procurement intentions (cn-zhejiang-procurement-intentions) | Provincial procurement portal (https://zfcg.czt.zj.gov.cn/), free, no login; one POST endpoint serves every page. No licence printed. | An intention notice names buyer, device and budget before the tender. At device-keyword level 72% (2,435 of 3,363) are followed within 180 days, 47 days ahead on median, but half of these buyers tender such a device anyway. Match by project name instead: lane w4-plans-world scored that rule on the same portal (cards w4pw-cn-zj-intent-name and w4pw-cn-zj-intent-name-medical, both PROVEN). | Every bidder in the province: the portal exists for this. |
| Czech device commission opinions (cz-device-commission) | Opinion PDFs of the Ministry of Health's commission (ppo.mzcr.cz). The live site did not answer; the file list and the files came from the Internet Archive. No licence printed. | Use it as a list of hospitals that got permission for a named expensive device, not as a timing signal: 46% (399 of 872) are followed on TED within a year against 38% on random days, and in an eye check of 73 hits only 40 were the same device. | Czech device vendors know the commission. |
| Spanish equipment grants, EQC codes (es-eqc-grants and sisters) | Proposal and resolution PDFs of the State Research Agency (aei.gob.es; copies at uma.es). Tenders: TED and the national platform's open feeds (contrataciondelestado.es). No licence printed on the lists. | Take the list the day it is published. Each code is one funded instrument at a named institute. 24% (389 of 1,621) quote the code in a TED call within 540 days and 46% (747) counting the national platform, ten months ahead on median. The code in the tender text makes the match exact. | Instrument vendors in Spain know the call. We know of no alert service that joins grant codes to tenders. |


---

# Sub-team: Sweden and Netherlands

# REPORT.md text (w4-near-miss, part se-nl, 28 Nov 2026)

All numbers come from the bench cards in `hackathon/lab/cards/w4/`. No rule was changed: same sentence, join, window, tender filter and knob. Only more rows from the same source were added. With three times the rows, the Swedish lift over random days settled near 1.4, and the intervals are now narrow.

## se-skane-procurement-plan

- **Old:** PARTIAL. 74 in file, 56 scoreable. 64% (36/56) vs 43%. Lift 1.50 (1.05–2.14). Matched lift 1.95 (1.28–2.97). Median lead 200.5 d. Cut 2024-04-25: 63% (19/30) before, 65% (17/26) after.
- **New:** PARTIAL. 190 in file, 172 scoreable. 58% (99/172; interval 50–65%) vs 40%. Lift 1.42 (1.14–1.77). Matched lift 2.06 (1.57–2.70) over 28%, passes. Median lead 182 d (middle half 60.5–295; 83% at least 30 d). Cut 2024-04-25: 56% (82/146) before, 65% (17/26) after, holds. Tenders in scope 481, caught 334 (69%).
- **Still failing:** lift over random days only.
- **Extra data:** 116 rows (47 + 47 + 22) from Internet Archive copies of the region's plan PDFs. Old rows are unchanged.
  - 2021: http://web.archive.org/web/20210511065158/https://www.skane.se/siteassets/gora_affarer/dokument/upphandlingsplan_2021.pdf
  - 2022: http://web.archive.org/web/20220308111115/https://www.skane.se/siteassets/gora_affarer/dokument/upphandlingsplan_2022.pdf
  - 2023: http://web.archive.org/web/20230306112521/https://www.skane.se/siteassets/gora_affarer/dokument/upphandlingsplan_2023.pdf

| Setting | Window (days) | Predictions | Came true | Tenders caught | Lift |
|---|---|---|---|---|---|
| cautious | 365 | 172 | 47% (81) | 60% (290/481) | 1.30 |
| balanced | 540 | 172 | 58% (99) | 69% (334/481) | 1.42 |
| wide | 730 | 146 | 62% (91) | 81% (388/481) | 1.37 |

Worked cases:
1. Plan 2022, public by 2022-03-08, row "Flödescytometer". Predicted a TED contract notice by 2023-08-30. Happened 2023-02-27, 356 d: https://ted.europa.eu/en/notice/-/detail/119863-2023 (bundle W4NMSE0020).
2. Plan 2022, row "Lågtemperatursterilisator". Happened 2022-12-28, 295 d: https://ted.europa.eu/en/notice/-/detail/730485-2022 (W4NMSE0014).
3. Plan 2023, public by 2023-03-06, row "MR injektorer". Happened 2024-05-28, 449 d: https://ted.europa.eu/en/notice/-/detail/315011-2024 (W4NMSE0021).

What would settle it: it is settled as PARTIAL; six plan years are in.

## se-halland-procurement-plan

- **Old:** PARTIAL. 210 in file, 134 scoreable. 48% (64/134) vs 33%. Lift 1.46 (1.08–1.97). Matched lift 1.39 (1.04–1.86). Median lead 246 d.
- **New:** PARTIAL. 335 in file, 183 scoreable. 48% (88/183; 41–55%) vs 35%. Lift 1.38 (1.08–1.77). Matched lift 1.46 (1.13–1.89) over 33%. Median lead 245.5 d (72–346; 84% at least 30 d). Cut 2024-05-24: 46% (53/116) before, 52% (35/67) after, holds. In scope 225, caught 160 (71%). Viran's dataset: 25 in scope, 25 caught.
- **Still failing:** lift over random days; lift over matched organisations.
- **Extra data:**
  - Plan 2022/23, 49 rows: http://web.archive.org/web/20220302185808/https://www.regionhalland.se/app/uploads/2022/01/Upphandlingsplan_2022-23.pdf
  - Plan 2026/27 version 1.1, 76 rows, published 2026-11-12, windows still open: https://www.regionhalland.se/download/18.28e2b6431a1ce30d478540d/1794483774271/Upphandlingsplan_2026_27%201.1.pdf
  - Not found: plans 2021 and 2023/24. The Internet Archive holds only "not found" captures.

| Setting | Window (days) | Predictions | Came true | Tenders caught | Lift |
|---|---|---|---|---|---|
| cautious | 365 | 183 | 39% (71) | 65% (146/225) | 1.27 |
| balanced | 540 | 183 | 48% (88) | 71% (160/225) | 1.38 |
| wide | 730 | 116 | 52% (60) | 81% (183/225) | 1.23 |

Worked cases:
1. Plan 2022/23, public by 2022-03-02, row "Operationstextilier". Happened 2023-02-03, 338 d: https://ted.europa.eu/en/notice/-/detail/71369-2023 (W4NMSE0069).
2. Same plan, row "Gynekologiska implantat". Happened 2022-10-31, 243 d: https://ted.europa.eu/en/notice/-/detail/600891-2022 (W4NMSE0053).
3. Plan 2024/25, public 2024-05-24, row "Disk- och Spoldesinfektorer". Happened 2025-01-24, 245 d: https://ted.europa.eu/en/notice/-/detail/50322-2025 (W4NMSE0066).

What would settle it: the two missing plans, asked from the region's registry as public documents, would add about 100 scoreable rows. Expect the lift to stay near 1.4.

## se-vgr-procurement-plan-2026

- **Old:** PARTIAL. 69 scoreable from one plan. 61% (42/69) vs 48%. Lift 1.27 (0.93–1.73). Matched lift 1.71. Median lead 110 d. No out-of-time check was possible.
- **New:** PARTIAL. 310 in file, 251 scoreable. 61% (152/251; 54–66%) vs 44%. Lift 1.38 (1.16–1.64). Matched lift 1.86 (1.52–2.28), passes. Median lead 70 d (28–121; 72% at least 30 d). Cut 2024-02-12: 60% (110/182) before, 61% (42/69) after, holds. In scope 526, caught 250 (48%). Viran's dataset: 13 in scope, 10 caught.
- **Still failing:** lift over random days only.
- **Extra data:** 241 rows from the region's public records archive. The archive base is `https://mellanarkiv-offentlig.vgregion.se/alfresco/s/archive/stream/public/v1/source/available/sofia/`.
  - Plan 2023, filed 2023-02-10, 80 rows: `https://web.archive.org/web/20240706132046/` + base + `rs6082-777419440-473/native/Upphandlingsplan%20VGR%202023.pdf`
  - Plan 2024, filed 2024-02-12, 102 rows: `https://web.archive.org/web/20250504030715/` + base + `rs6082-777419440-708/surrogate/Upphandlingsplan%20VGR%202024.pdf`
  - Plan June 2026 to Dec 2027, filed 2026-09-03, 59 rows, windows open: base + `rs6082-777419440-1349/native`
  - Not obtained: the two 2025 plans (403, no archive copy); plans 2021 and 2022 were not looked for.
- The 2023 and 2024 plans list the quarter a procurement is planned to be finished, not started. That explains the shorter lead. The title dropped "2026"; the id is the same.

| Setting | Plan rows that count | Predictions | Came true | Tenders caught | Lift |
|---|---|---|---|---|---|
| cautious | spring 2026, autumn 2026 | 35 | 74% (26) | 15% (78/526) | 1.49 |
| balanced | all six source labels | 251 | 61% (152) | 48% (250/526) | 1.38 |
| wide | all six source labels | 251 | 61% (152) | 48% (250/526) | 1.38 |

Worked cases:
1. Plan 2024, filed 2024-02-12, row "Mediaberedare och plattgjutare". Predicted a TED notice by 2024-11-23. Happened 2024-05-22, 100 d: https://ted.europa.eu/en/notice/-/detail/299572-2024 (W4NMSE0090).
2. Same plan, row "Snittrobot för patologi". Happened 2024-05-14, 92 d: https://ted.europa.eu/en/notice/-/detail/284000-2024 (W4NMSE0106).
3. Plan 2026–2027, filed 2026-02-11, row "Kirurgiska instrument och haksystem". Happened 2026-06-18, 127 d: https://ted.europa.eu/en/notice/-/detail/419800-2026 (W4NMSE0087).

What would settle it: it is settled as PARTIAL. The 2025 plans would only narrow the interval.

## se-regions-procurement-plans-pooled (new)

- **Result:** PARTIAL. 835 in file (Skåne 190, Halland 335, VGR 310), 537 scoreable, all at the 540-day Skåne rule. 59% (315/537; 54–63%) vs 42%. Lift 1.38 (1.22–1.56). Matched lift 1.81 (1.57–2.08), passes. Median lead 121 d (52.5–290; 81% at least 30 d). Cut 2024-04-25: 62% (234/377) before, 51% (81/160) after, holds. In scope 1300, caught 813 (63%). Viran's dataset: 49 in scope, 37 caught.
- **Still failing:** lift over random days. The lower end is now above 1.2, but the lift itself is below 1.5.
- **Worked cases:** the same as the three region sections above; the pool holds the same rows.

| Setting | Window (days) | Predictions | Came true | Tenders caught | Lift |
|---|---|---|---|---|---|
| cautious | 365 | 537 | 51% (272) | 53% (690/1300) | 1.40 |
| balanced | 540 | 537 | 59% (315) | 63% (813/1300) | 1.38 |
| wide | 730 | 444 | 64% (282) | 74% (962/1300) | 1.34 |

What would settle it: it is settled. These regions tender medical goods so often that a random 540 days already has a match 42% of the time; the plan adds about 17 points.

Sister regions: none built. Region Stockholm's plan 2026–2029 is at https://www.regionstockholm.se/dokument/organisation-och-styrning/informationsmaterial/region-stockholms-upphandlingsplan-for-perioden-20262029/. It is the only one found, and it has 0 scoreable rows today.

## nl-utrecht-university-tender-calendar

- **Old:** PARTIAL. 79 in file, 26 scoreable. 81% (21/26) vs 30%. Lift 2.56 (1.41–4.63). Median lead 103 d. Fails "enough signals".
- **New:** PARTIAL. 80 in file, 27 scoreable. 89% (24/27; 72–96%) vs 31%. Lift 2.79 (1.58–4.91). Matched lift 2.69 (1.55–4.68). Median lead 103 d (77–165; 96% at least 30 d). Cut 2024-12-06: 87% (13/15) before, 92% (11/12) after, holds. In scope 85, caught 67 (79%).
- **Still failing:** "enough signals" only (27, need 30).
- **Extra data:** the English calendar page, which has 13 Internet Archive captures of its own, the first on 2024-12-06: https://web.archive.org/web/20250214054224/https://www.uu.nl/en/organisation/practical-matters/information-for-suppliers/tender-calendar
  - It gave 1 new row ("Waste water sampling", 2025-02-14).
  - It showed 7 rows already on 2025-02-14 that the old file dated 2025-05-16. I redated them and say so in the file.
  - No capture of either page exists before 2024-12-06.
- **Caveat on the 89%:** the hit rate rose from 81% because the new row and two redated rows now count as hits. The new row's hit is a loose word match ("water" in a drain-maintenance tender), not the same purchase.

| Setting | Reliability threshold | Predictions | Came true | Tenders caught | Lift |
|---|---|---|---|---|---|
| cautious | 0.9 | 5 | 40% (2) | 13% (11/85) | 2.64 |
| balanced | 0.6 | 27 | 89% (24) | 79% (67/85) | 2.79 |
| wide | 0.0 | 44 | 77% (34) | 88% (75/85) | 2.57 |

Worked cases:
1. Capture 2024-12-06 (https://web.archive.org/web/20241206225829/https://www.uu.nl/organisatie/praktische-zaken/informatie-voor-leveranciers/aanbestedingskalender), row "Verhuisdiensten", planned Q1 2025. Predicted a TED notice by 2025-12-06. Happened 2025-03-19, 103 d: https://ted.europa.eu/en/notice/-/detail/177230-2025 (W4NMSE0170).
2. Capture 2026-04-17 (https://web.archive.org/web/20260417024217/https://www.uu.nl/organisatie/praktische-zaken/informatie-voor-leveranciers/aanbestedingskalender), row "X-ray Microscope". Happened 2026-05-29, 42 d, a direct-award notice: https://ted.europa.eu/en/notice/-/detail/368476-2026 (W4NMSE0182).
3. Capture 2025-07-08, row "Onderhoud gasdetectie- en gasdistributiesystemen". Happened 2026-03-09, 244 d: https://ted.europa.eu/en/notice/-/detail/162994-2026 (W4NMSE0178).

What would settle it: re-bench after 21 Jan 2027. Five more rows at "Midden" reliability close their 365-day window then, giving 32 scoreable rows with no new data.

Sister Dutch bodies and the Dutch pool: not done.

## Evidence and pairs

- Bundles are in `/bulk3/runs/prompthack-viran/evidence/<signal id>/W4NMSE....`. E-mail addresses and contact lines are blanked in the text files.
- Bundle counts after round 2 (20:50 UTC), all valid, 0 invalid: Skåne 31 hits + 10 misses; Halland 31 + 10; VGR 37 + 10; Utrecht 25 + 4. Total 158.
- Round 2 added 21 hit bundles: VGR W4NMSE0189 to W4NMSE0198 (10), Utrecht W4NMSE0199 to W4NMSE0203, W4NMSE0205 to W4NMSE0209 and W4NMSE0211 (11). In these the tender is the TED PDF, fetched through evlib.ted_side.
- Utrecht against the bench (24 hits, 3 misses at the balanced setting): 16 of the 24 bench hits have a hit bundle. For the other 8 no notice names the same item (Multireactor Test Systeem, Janskerkhof design services, Academiegebouw design services, Realisatie Van Unnik, NEN3140 inspecties, Waste water sampling, Inrichting Fytotron, ERM); their bench hit is a loose word match, so no hit bundle was written. Of the other 9 hit bundles, 8 are rows scored only at the wide setting or with open windows, and 1 is Heupimplantaten (next line).
- Two places where reading by hand differs from the bench. "Heupimplantaten" is a bench miss, but a notice in English for hip implants followed 20 days later (362862-2025); it is now hit bundle W4NMSE0211 and the old miss bundle W4NMSE0186 was removed. "ERM" is a bench hit only because the row has no match word; no notice names it, so it stays a miss bundle (W4NMSE0188) and its note says so.
- Utrecht miss bundles: Binnenbewegwijzering and Hotels (bench misses), Onderhoud PV panelen (scored only at the wide setting), ERM (see above).
- Each of the 124 pairs in pairs.csv was read by eye: the row and the tender name the same purchase. Deleted case ids are in `dropped_pairs.txt`.
- The bench counts a hit when any row word appears in the notice, which is looser than the pairs. Random days are scored the same loose way, so the lift is fair. The hit rate should not be read as "58% of rows got their own tender".

Files are in `/bulk2/runs/prompthack-viran/work/w4-near-miss/se-nl/`:
- NOTES.md
- IDEAS.md
- pairs.csv
- dropped_pairs.txt
- scripts/

Signal files are in `/home/ubuntu/work/prompthack-viran/hackathon/lab/signals/w4/` and cards in `/home/ubuntu/work/prompthack-viran/hackathon/lab/cards/w4/`.

---

# Sub-team: Finland

The Finland sub-team could not save its report file, so this section is built by the lane lead from the bench cards, the sub-team's notes (work/w4-near-miss/fi/NOTES.md) and its evidence bundles. Three cards from the lane brief, six cards in all. None reaches PROVEN; one dies.

Finnish tender dates (checked at 20:50 UTC after the wave lead's note on the Hilma index). The Hilma search index shows a corrected call under its correction date, not its first publication. What that means for this lane:
- The three base cards score against TED only. They use no Hilma dates.
- The three "-hilma" variants used the shared list of national calls (lab/corpus_extra/fi-hilma-calls-2021.jsonl). We checked every row: the list holds only calls that were never corrected, so none of its dates is a correction date. But it leaves out every corrected call, about one national call in six in the period (6,164 of 36,879).
- We added them at their first publication date (recovered by lane w3-finland-deep): 6,164 calls first published between 4 January 2021 and 27 November 2026. Of the 8,543 corrected national calls in the index (all years), 2,030 were first published outside that period, for 345 no first publication was recovered and for 4 the recovered date was later than the index date; those are not added. The index dated the added calls a median 12 days too late (27 days or more for one in ten). New list: lab/corpus_extra/w4-near-miss-fi-hilma-calls-2021-firstpub.jsonl (63,110 rows). Script: work/w4-near-miss/ted/hilma_fix.py. After scoring we removed 1,152 e-mail addresses from the notice texts in this list; nothing else changed.
- The three variants were scored again on the new list. No verdict changed: Market Court 78% (188 of 240, was 186) against 56%, lift 1.40 (1.23 to 1.59); bankruptcy 53% (58 of 109) against 51%, lift 1.04 (0.81 to 1.34), DEAD; building failures 44% (39 of 89, was 37) against 37%, lift 1.19 (0.83 to 1.69).
- Pairs and bundles: four of the lane's Finnish pairs have a Hilma tender (W4NMFI0103, 0104, 0105, 0206). All four notices are uncorrected in the index, so their dates are first publications. Nothing had to be re-dated.
- Bankruptcy events: 73 of the 30,066 Hilma award notices behind the events are corrected versions and carry the correction date. We did not re-date them; the card is DEAD at lift 1.05 and 73 notices cannot change that.


## Finland: Market Court annuls a procurement award

**Verdict: PARTIAL** (bench: PARTIAL). Signal id market-court-annulments.

- Rule: If the Market Court annuls a Finnish buyer's award, expect a new competition notice from the same buyer for the same object (title or description shares a word stem with the ruling's object) within 240 days.
- Where public: Finnish Market Court procurement rulings: the court's own archive (markkinaoikeus.fi, 2025 on) and the same rulings on Finlex, the state's legal database (2021 to 2024, which the court's site no longer holds) (https://www.finlex.fi/fi/oikeuskaytanto/markkinaoikeus). Free, no login, no key. Court rulings are official documents, which Finnish copyright law leaves free to reuse.
- Signals issued: 260 (all of them, hits and misses); 240 can be scored.
- Followed by the predicted tender inside the window: 171 of 240 (71%).
- Baseline, the same organisations on random days: 52%. Lift 1.37 (1.19 to 1.59). Matched organisations without the signal: 31%.
- Median lead: 58.0 days (middle half 15.0 to 100.0; 66% of hits come 30 days or more after the signal).
- Share of all tenders in scope that the signal caught: 8.5% (1614 of 19022).
- After the cut date 2024-10-02: before 78% (131 of 168), after 56% (40 of 72).
- Why this verdict: fails: beats the same organisations on random days (lift 1.37 (95% interval 1.19 to 1.59) over a baseline of 52%; need 1.5 with the lower end above 1.2)
- Old card: PARTIAL; n=62; hit 56% (35 of 62); random days 47%; lift 1.21 (0.86 to 1.70); median lead 62.0 d.

Knob: how long we wait for the new call

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 120 | 245 | 56% (137) | 4.3% (815 of 19022) | 1.37 |
| balanced | 240 | 240 | 71% (171) | 8.5% (1614 of 19022) | 1.37 |
| wide | 365 | 221 | 74% (163) | 12% (2274 of 19022) | 1.26 |

Evidence bundles written by this lane (/bulk3/runs/prompthack-viran/evidence/market-court-annulments/W4NM...): 40 hits, 12 misses.

What changed. The old card had the 78 annulments in the court's own archive (January 2025 to November 2026; 62 could be scored). The court's site no longer holds older rulings, but Finlex, the state's legal database, does. We fetched all 974 Market Court rulings of 2021 to 2024 there, kept the 675 procurement rulings and ran the same keyword classifier: 182 more annulments, 260 in all, 240 with a closed window. The rule is unchanged.

Result. Stays PARTIAL, on four times the data. 71% (171 of 240) of annulled awards are followed by a new call of the same buyer for the same object within 240 days, against 52% on random days: lift 1.37 (interval 1.19 to 1.59; old 1.21, interval 0.86 to 1.70). The check against matched buyers, which the old card failed, now passes (lift 2.28, interval 1.86 to 2.79). Median lead 58 days. Before the cut date 2 October 2024: 78%; after: 56%. One check still fails: the lift over the same buyers on random days. Buyers that end up in court are large buyers; they publish a call of the same kind after one random day in two.

Three checks of that result (all in hackathon/lab/cards/w4):

| Variant | Signals scored | Came true | Random days | Lift | Verdict |
|---|---|---|---|---|---|
| market-court-annulments-hilma: tender side is TED plus every Hilma call from 2021 | 240 | 188 (78%) | 56% | 1.40 (1.23 to 1.59) | PARTIAL |
| market-court-annulments-cleanobj: the 49 rulings whose object text is court boilerplate left out | 196 | 134 (68%) | 49% | 1.39 (1.17 to 1.66) | PARTIAL |
| review-body-annulments-dk: sister body, 39 Danish complaints-board annulments (rulings collected by lane w4-forced-retender, our rule) | 37 | 18 (49%) | 43% | 1.14 (0.69 to 1.86) | PARTIAL |
| review-body-annulments-pooled: Finland and Denmark together | 277 | 189 (68%) | 50% | 1.36 (1.18 to 1.57) | PARTIAL |

So national tenders, a cleaner object match and a sister body all give the same answer: a real effect of about 1.4, not 1.5.

What a supplier does. An annulment names the buyer, the object and the bidders. Seven in ten come back within eight months, half of them within two. The losing bidder already knows; everyone else can read the ruling the day it is given. Use it to prepare a bid, and expect the same specification with the defect removed.

What to tune. The waiting window (table above). The object match is by word stems; a hand check of "same object" would be stricter.

Who else sees it. The parties to the case. Rulings are public on the day they are given, but no tender alert service we know of carries them.

Known weakness. 49 of the 260 events have an object pattern built from boilerplate words (hankintayksikkö, hankintailmoitus). That is how the old file's stem function behaves; we did not change it, and the cleanobj variant shows the answer is the same without them. Lane w4-forced-retender counts 156 Finnish annulments for 2021 to 2026 with its own classifier; ours counts 260 (145 are in both). We did not find the cause of the difference.

Not done. Sister bodies in Norway, Estonia and Sweden.

Worked cases (each has an evidence bundle with the ruling and the notice saved; 40 hits and 12 misses in all):
1. Hit. Pohjois-Pohjanmaan sairaanhoitopiirin kuntayhtymä (hospital district, Finland). Ruling MAO:37/2021 of 2021-02-04 annuls the award of a speech-recognition system (https://www.finlex.fi/fi/oikeuskaytanto/markkinaoikeus/2021/37). Predicted: a new call for the same object before 2021-10-02. Happened: 2021-07-16, 162 days later (https://ted.europa.eu/en/notice/-/detail/359571-2021). Bundle W4NMFI0001.
2. Hit. Espoon kaupunki, harbour equipment: ruling MAO:127/2021 of 2021-04-22 (https://www.finlex.fi/fi/oikeuskaytanto/markkinaoikeus/2021/127); new call on 2021-11-24, 216 days later (https://ted.europa.eu/en/notice/-/detail/599500-2021). Bundle W4NMFI0003.
3. Miss. Imatran kaupunki, musical instruments: ruling MAO:22/2021 of 2021-01-20 annuls the award (https://www.finlex.fi/fi/oikeuskaytanto/markkinaoikeus/2021/22). No call for this object from the buyer within 240 days (35 calls of this buyer are in the corpus). Bundle W4NMFI0042.


## Finland: the incumbent supplier goes bankrupt

**Verdict: DEAD** (bench: DEAD). Signal id incumbent-distress-bankruptcy.

- Rule: If a winner of a Finnish buyer's contract gets a bankruptcy entry in the trade register, expect a competition or direct-award notice from the same buyer in the same CPV group (3 digits) within 180 days.
- Where public: Finnish Trade Register / YTJ open data (PRH), bankruptcy entries, joined by business ID to winners of Finnish award notices: all of Hilma 2021 to 2026 (EU and national awards) plus the old file's TED eForms awards (https://avoindata.prh.fi/opendata-ytj-api/v3/all_companies). Open data of the Finnish Patent and Registration Office: one bulk file and an API, no key, licence CC BY 4.0.
- Signals issued: 327 (all of them, hits and misses); 108 can be scored.
- Followed by the predicted tender inside the window: 51 of 108 (47%).
- Baseline, the same organisations on random days: 45%. Lift 1.05 (0.79 to 1.40). Matched organisations without the signal: 15%.
- Median lead: 42.0 days (middle half 11.5 to 94.5; 59% of hits come 30 days or more after the signal).
- Share of all tenders in scope that the signal caught: 1.2% (260 of 21568).
- After the cut date 2025-08-07: before 43% (33 of 76), after 56% (18 of 32).
- Why this verdict: no better than the same organisations on a random day: lift 1.05, interval 0.79 to 1.40, a lift of 1.5 is ruled out
- Old card: PARTIAL; n=18; hit 67% (12 of 18); random days 48%; lift 1.38 (0.78 to 2.43); median lead 80.0 d.

Knob: how exposed the buyer is (number of winners on the contract)

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ['sole winner'] | 70 | 51% (36) | 0.9% (194 of 21568) | 1.15 |
| balanced | ['sole winner', '2-3 winners'] | 108 | 47% (51) | 1.2% (260 of 21568) | 1.05 |
| wide | ['sole winner', '2-3 winners', '4+ winners'] | 253 | 43% (110) | 3.7% (798 of 21568) | 0.98 |

Evidence bundles written by this lane (/bulk3/runs/prompthack-viran/evidence/incumbent-distress-bankruptcy/W4NM...): 6 hits, 5 misses.

What changed. The old card joined bankruptcy entries of the Finnish trade register to winners named in TED award notices from late 2023: 119 events, only 18 with a closed window. We joined the same register to every Hilma award notice from 2021 (30,066 notices, 17,692 winner business IDs, EU and national awards): 208 more events, 327 in all, 108 with a closed window.

Result. **The card dies.** 47% (51 of 108) are followed by a call of the same buyer in the same CPV group within 180 days, against 45% on random days: lift 1.05 (interval 0.79 to 1.40). A lift of 1.5 is ruled out. With every Hilma call on the tender side the answer is the same: 53% (58 of 109) against 51%, lift 1.04 (0.81 to 1.34). **This contradicts the earlier reading**: the old lift of 1.38 (interval 0.78 to 2.43) was noise from 18 signals. The sole-winner cases, the ones the idea is about, fell from 77% (10 of 13) to 51% (36 of 70).

Limit of the source. The register's open data cannot show a bankruptcy once the estate is closed and the company struck off. We asked the register one by one for all 5,926 winner IDs missing from its bulk file: 855 came back as struck off, none with a bankruptcy entry; 5,071 are not companies in the register at all (sole traders, associations, public bodies, foreign firms). So events before 2023 are thin. The right source for closed bankruptcies is the insolvency register or the official gazette; we did not build that.

What a supplier does. Do not use a bankruptcy entry alone as a tender signal. It is still a fact worth a phone call when the bankrupt firm ran a service that cannot stop (waste haulage, school transport): one waste haulier's bankruptcy on 13 February 2023 touched five municipal waste companies, and three of them published a new call within 112 days.

Who else sees it. The register is open and daily; credit-information firms sell the same entries.

Not done. Sister registers (Norway, Estonia, Denmark, Sweden). Norway's open register drops struck-off companies in the same way.

Worked cases (winners are named by business ID only; bundles: 6 hits, 5 misses):
1. Hit. Kiertokapula Oy (municipal waste company): the sole winner of its waste-haulage contract for Mäntsälä (business ID 1524220-5) got a bankruptcy entry on 2023-02-13 (https://avoindata.prh.fi/opendata-ytj-api/v3/companies?businessId=1524220-5). New call with the same title on 2023-06-05, 112 days later (https://ted.europa.eu/en/notice/-/detail/334272-2023). Bundle W4NMFI0201.
2. Hit. Lakeuden Etappi Oy, same bankruptcy: new call for waste transport on 2023-04-21, 67 days later (https://ted.europa.eu/en/notice/-/detail/238153-2023). Bundle W4NMFI0202.
3. Miss. Kymenlaakson Jäte Oy, same bankruptcy, the sole winner of its collection contract: no call or direct award in the same CPV group within 180 days. Bundle W4NMFI0207.
4. Miss. Siun sote (wellbeing county body), surgical masks: the sole winner (business ID 2356248-7) got a bankruptcy entry on 2025-03-27; no notice in the same CPV group within 180 days. Bundle W4NMFI0210.


## Finland: a public building has to be vacated (indoor air, structure, fire)

**Verdict: PARTIAL** (bench: PARTIAL). Signal id infra-failures-fi-buildings.

- Rule: If a Finnish public body reports that a building must be vacated, expect a competition or direct-award notice from the same body for temporary or modular premises within 365 days.
- Where public: Yle news search, one fixed query: 'väistötila' (temporary premises), articles 2021-01-01 to 2025-12-31 (https://haku.yle.fi/?query=v%C3%A4ist%C3%B6tila&type=article). Yle's public search endpoint, free, no key. The articles are Yle's copyright: we keep only headline, date and link.
- Signals issued: 89 (all of them, hits and misses); 89 can be scored.
- Followed by the predicted tender inside the window: 24 of 89 (27%).
- Baseline, the same organisations on random days: 19%. Lift 1.42 (0.83 to 2.44). Matched organisations without the signal: 26%.
- Median lead: 138.5 days (middle half 64.8 to 210.2; 92% of hits come 30 days or more after the signal).
- Share of all tenders in scope that the signal caught: 56% (39 of 70).
- After the cut date 2024-04-29: before 29% (18 of 62), after 22% (6 of 27).
- Why this verdict: fails: beats the same organisations on random days (lift 1.42 (95% interval 0.83 to 2.44) over a baseline of 19%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.05 (95% interval 0.65 to 1.71) over a baseline of 26%; need 1.5 with the lower end above 1.2)
- Old card: PARTIAL; n=11; hit 91% (10 of 11); random days 48%; lift 1.82 (0.97 to 3.41); median lead 199.5 d.

Knob: how long we wait for the premises tender

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 89 | 15% (13) | 40% (28 of 70) | 1.22 |
| balanced | 365 | 89 | 27% (24) | 56% (39 of 70) | 1.42 |
| wide | 600 | 78 | 35% (27) | 73% (51 of 70) | 1.31 |

Evidence bundles written by this lane (/bulk3/runs/prompthack-viran/evidence/infra-failures-fi-buildings/W4NM...): 5 hits, 10 misses.

What changed. The old card was not a test: 14 failure notices, 11 of them found by starting from the tender, so "10 of 11" could not be a hit rate. We replaced it with a complete list built forwards: every article the public broadcaster Yle published from 2021 to 2025 for the word "väistötila" (temporary premises), 973 articles. An article is a signal when its headline or lead names a failure (indoor air, mould, water damage, ban on use, fire), a municipality and a public building type. The rules were fixed before scoring. 89 signals, hits and misses alike. The 14 hand-picked events are not in the new file.

Result. Stays PARTIAL, and weaker than it looked. 27% (24 of 89) are followed by a call of the same municipality for temporary or modular premises within 365 days, against 19% on random days: lift 1.42 (interval 0.83 to 2.44, not significant). Against matched municipalities the lift is 1.05. Median lead 138.5 days. **This contradicts the earlier claim** ("10 of 11, lift 1.82"), which came from pairs matched backwards. Temporary-premises tenders are mostly national: with every Hilma call on the tender side the rate is 44% (39 of 89) against 37%, lift 1.19 (0.83 to 1.69; card infra-failures-fi-buildings-hilma). The tender names the same building as the article in only 5 of the 89 cases.

What a supplier does. A news report of a school or daycare closed for indoor air is a reason to call the municipality's premises unit, not a forecast of a tender. One in four posts a call for temporary premises on TED within a year (four in ten counting national notices), about four and a half months after the article; many others rent directly or move into buildings they own.

What to tune. The waiting window (table above). We did not test a stricter signal (a formal ban on use only).

Who else sees it. Local news readers. Modular-building suppliers follow these stories already.

Worked cases (bundles: 5 hits where the tender names the same building, 10 misses):
1. Hit. Salon kaupunki. Yle, 2023-12-12: the Torikatu daycare is banned from use for indoor air problems (https://yle.fi/a/74-20063811). Predicted: a call for temporary premises before 2024-12-11. Happened: "Torikadun päiväkodin väistötilojen hankinta" on 2024-02-16, 66 days later (https://ted.europa.eu/en/notice/-/detail/98046-2024). Bundle W4NMFI0101.
2. Hit. Sastamalan kaupunki, Muistola school: article of 2025-03-12 (https://yle.fi/a/74-20149227); call "Muistolan koulun väistötilat" on 2025-04-17, 36 days later (https://ted.europa.eu/en/notice/-/detail/254194-2025). Bundle W4NMFI0102.
3. Miss. Akaan kaupunki: the town hall was emptied for indoor air problems, article of 2021-02-08 (https://yle.fi/uutiset/3-11779282). No temporary-premises call from the town within 365 days on TED or Hilma. Bundle W4NMFI0107.


---

# Sub-team: Japan and China

# REPORT jp-cn (lane w4-near-miss), 28 Nov 2026

Three cards were scored again with more data from the same sources. No threshold and no rule was changed. None reached PROVEN. One sister file shows a large lift on a small sample.

| Card | Old | New | Scoreable | Hit rate | Baseline, same buyers on random days | Lift (95% interval) | Median lead |
|---|---|---|---|---|---|---|---|
| cn-zhejiang-procurement-intentions | PARTIAL | PARTIAL | 3,363 (was 1,859) | 72%, 2,435 of 3,363 (was 68%) | 51% (was 52%) | 1.42 (1.36 to 1.47) (was 1.31) | 47 d (was 57 d) |
| jp-hospital-budget-device-clauses | PARTIAL | PARTIAL | 27 (was 24) | 59%, 16 of 27 (was 58%, 14 of 24) | none possible | none; over matched buyers 4.46 (1.64 to 12.10) (was 4.68) | 118 d (was 118 d) |
| jp-hospital-budget-device-clauses-multiyear (new sister file, 千葉市 only) | none | PARTIAL | 25 | 80%, 20 of 25 | 14% | 5.07 (2.02 to 12.68) | 90 d |

## 1. jp-hospital-budget-device-clauses

**Old.** PARTIAL. 87 rows in the file, 24 scoreable. Hit rate 58% (14 of 24). No baseline on random days: the tender list covered 2026 only. Lift over matched buyers 4.68 (1.57 to 13.97). Median lead 118 days. Failed checks: enough signals, beats the same buyers on random days.

**New.** PARTIAL. 270 rows in the file, 27 scoreable. Hit rate 59%, 16 of 27 (95% interval 41% to 75%). Baseline on random days: still none. Lift over matched buyers 4.46 (1.64 to 12.10) over a baseline of 12% (34 control buyers). Median lead 118 d (middle half 45 to 185 days; 81% at least 30 days). Tenders in scope 1,600, caught 53 (3.3%). Out-of-time cut 2026-03-18: before 33% (5 of 15), after 92% (11 of 12); the bench says it holds. Failed checks: enough signals (27, need 30); beats the same buyers on random days (no baseline can be computed).

**Why it cannot pass.** The buyers' tender register (JETRO) serves 2026 only. There is no older file on the site and no copy in the Wayback Machine. So only fiscal-2026 rows can be scored, and no random day outside the signal's own window exists. More bills do not fix this. 183 new rows went in; only 3 of them are scoreable (仙台市, read by hand), and all 3 are misses. The 2 extra hits come from the tender side: 千葉市 notices below the WTO threshold, added from the KKJ portal (ventilators; monitor relocation).

**By hand check.** Of the 16 hits the bench counts, 11 are the same device (さいたま市 1, 熊本市 2, 愛知県 2, 千葉市 6; two of these under a wider name: 熊本市 "surgical microscope" for an ophthalmic one, 愛知県 "SPECT with CT" for a gamma camera), 1 is plausible (茨城県, hospital information system) and 4 are not the same purchase (川崎市 finance system, 熊本市 help-desk service, 千葉市 monitor relocation service, 千葉市 lab system for the other hospital). The device-class match is loose.

**Where the extra data came from.**
- Budget bills: 197 web searches (450 were planned; the search budget of the session refused 253). 644 more PDFs read by the same parser (list: scripts/round_w4_pdfs.tsv). 56 clauses gave 183 new rows. Three clauses were read by hand: 千葉市 FY2022 (a scan, https://www.city.chiba.jp/zaiseikyoku/zaisei/zaisei/documents/r4byouin.pdf), 仙台市 FY2026 (https://www.city.sendai.jp/yosandaichi/shise/zaise/zaimu/zaise/sendaishi/yosan/r8terekai/r8-1/index/documents/05_r8byouinn_giann.pdf), 函館市 FY2026 (https://www.city.hakodate.hokkaido.jp/docs/2026021700055/file_contents/gian-14.pdf).
- Tender list: the JETRO local register (https://www.jetro.go.jp/XiProcurementSearch/xi_proc_local_ja.json, 7,187 notices, 2026 only) plus 681 notices of 千葉市 from the national KKJ portal (https://www.kkj.go.jp/api/). File: lab/corpus_extra/w4-near-miss-jp-local-notices-2026.jsonl.
- The signal list is complete for the PDFs read (1,384 candidates). It is not complete for Japan: about 125 operators on the list were never searched.

**Knob (which budget rows count).**

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["FY2026 covered"] | 27 | 59% (16) | 3.3% (53 of 1600) | n/a |
| balanced | ["FY2026 covered", "FY2026 not covered"] | 27 | 59% (16) | 3.3% (53 of 1600) | n/a |
| wide | ["FY2025 covered", "FY2025 not covered", "FY2026 covered", "FY2026 not covered"] | 27 | 59% (16) | 3.3% (53 of 1600) | n/a |

The three settings give the same result, as on the old card: rows before fiscal 2026 and rows of buyers outside the register cannot be scored.

**Worked cases.**
- Hit. さいたま市 put "CT装置" in its fiscal-2026 hospital budget bill, sent to the council on 2026-02-03 (https://www.city.saitama.lg.jp/006/007/002/001/018/p127761_d/fil/R8-2_R8yosan-byouin.pdf). Predicted: a CT tender from the city within 260 days. Happened: notice "コンピューター断層診断装置の購入" on 2026-07-15, 162 days later (https://www.jetro.go.jp/gov_procurement/local/articles/f8f82998a971929c.html). Bundle W4NMJCJP0001.
- Hit. 愛知県 put "人工心肺装置 一式" in its fiscal-2026 bill (https://www5.pref.aichi.jp/kofu/8-g6.pdf; date set to 2026-03-01, the bill's own day is not on the page). Happened: notice "人工心肺装置 一式" on 2026-11-10, 254 days later (https://www.jetro.go.jp/gov_procurement/local/articles/6bc251587cc6313d.html). Bundle W4NMJCJP0004.
- Miss. 川崎市 named a heart-lung machine, a whole-body CT and a multi-purpose X-ray fluoroscopy unit in its fiscal-2026 bill of 2026-02-12 (https://www.city.kawasaki.jp/830-1/cmsfiles/contents/0000173/173696/r8_yosan.pdf). No matching notice from the city in the register up to 2026-11-27. The register lists only purchases above the WTO threshold, so a smaller tender may exist. Bundles W4NMJCJP0010 to 0012.

**What would settle it.** A tender list for the same buyers that starts before 2026: none is online today, so either wait until the fiscal-2027 bills (February 2027) can be scored against two years of register, or build the list per buyer from each hospital's own notice archive.

## 2. jp-hospital-budget-device-clauses-multiyear (sister file)

Same rule, same parser, same device patterns. Another tender list: the national KKJ portal, 2021-04-01 to 2026-11-27. Of 39 budget-bill buyers tried, only 千葉市 has its hospital's goods notices on KKJ in every fiscal year 2022 to 2026 (test: at least 20 goods notices and at least 10 hospital notices each year, chosen before looking at outcomes). So this file is one city.

**Result.** PARTIAL. 25 rows, all scoreable: every device row of the fiscal-2022 to fiscal-2026 bills (5, 1, 1, 9, 9). Hit rate 80% (20 of 25; 95% interval 61% to 91%). Baseline, same buyer on random days: 14%. Lift 5.07 (2.02 to 12.68). Same length of time just before the signal: 28%. Matched buyers: 0% (5 controls; lift 41, interval 2.6 to 643, too wide to mean anything). Median lead 90 days (middle half 38 to 172; 85% at least 30 days). Tenders in scope 2,946, caught 47 (1.6%). Failed checks: enough signals (25, need 30); out-of-time (no split possible: the last 9 rows share one date).

**By hand check.** Of the 20 hits the bench counts, 15 are the same device. 5 are looser: lab system for the other hospital, monitor relocation service, room works for the angiography unit, and two rows of "hospital information system" matched to peripherals for that system. Strict hit rate: 60% (15 of 25).

**Where the data came from.** Bills: https://www.city.chiba.jp/zaiseikyoku/zaisei/zaisei/r4yosan.html to r8yosan.html (hospital account PDFs). The 38 supplementary budget documents on those pages were checked: none of the 32 with readable text has the clause; 6 are scans and were not read. Tender list: https://www.kkj.go.jp/api/ (Organization_Name=千葉市, 3,351 notices). File: lab/corpus_extra/w4-near-miss-jp-local-notices.jsonl. KKJ is a crawl of the city's own notice pages; it can miss a notice.

**Knob (how long we wait for the tender).**

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 120 | 25 | 44% (11) | 0.7% (20 of 2946) | 3.48 |
| balanced | 238 | 25 | 80% (20) | 1.6% (47 of 2946) | 5.07 |
| wide | 365 | 16 | 81% (13) | 1.7% (49 of 2946) | 4.37 |

**Worked cases.**
- Hit. The fiscal-2025 bill, sent to the council on 2025-02-05 (https://www.city.chiba.jp/zaiseikyoku/zaisei/zaisei/documents/03_r7yosansho_byoin.pdf), names a linear accelerator and an MRI for the new 幕張海浜病院. Predicted: tenders for both within 260 days. Happened: "放射線治療装置（リニアック）" on 2025-04-10, 64 days later (https://www.city.chiba.jp/somu/somu/somu/kojibunsyo/documents/07byokk0006.pdf) and "MRI（超電導磁気共鳴診断装置）" on 2025-05-22, 106 days later (https://www.city.chiba.jp/somu/somu/somu/kojibunsyo/documents/07byokk0009.pdf). Bundles W4NMJCJM0001 and 0004.
- Hit. The fiscal-2024 bill of 2024-02-21 (https://www.city.chiba.jp/zaiseikyoku/zaisei/zaisei/documents/byouinnzigyoukaikei.pdf) has one row: a superconducting whole-body MR unit for 青葉病院. Happened: "超電導磁石式全身用ＭＲ装置 一式" on 2024-09-09, 201 days later (https://www.city.chiba.jp/somu/somu/somu/kojibunsyo/documents/06byokk09.pdf). Bundle W4NMJCJM0014.
- Miss, then hit a year later. The fiscal-2022 bill of 2022-02-18 (https://www.city.chiba.jp/zaiseikyoku/zaisei/zaisei/documents/r4byouin.pdf) names a whole-body CT for 青葉病院. No tender came in the window. The same row is in the fiscal-2023 bill of 2023-02-16 (https://www.city.chiba.jp/zaiseikyoku/zaisei/zaisei/documents/r5_byouin-yosansho.pdf), and the tender came on 2023-10-16, 242 days later (https://www.city.chiba.jp/somu/somu/somu/kojibunsyo/documents/05byokk012.pdf). Bundles W4NMJCJM0020 (miss) and W4NMJCJM0013 (hit).

**What would settle it.** Five more scoreable rows with a second date: the fiscal-2027 bill of 千葉市 (February 2027), or one more buyer with a multi-year list (大崎市: 31 parsed rows wait for the hospital's own e-bidding archive).

## 3. cn-zhejiang-procurement-intentions

**Old.** PARTIAL. 2,336 events, 1,859 scoreable. Hit rate 68% against 52% on random days. Lift 1.31 (1.25 to 1.39). Median lead 57 days. Failed check: beats the same buyers on random days.

**New.** PARTIAL. 3,845 events in the file (2023-01-02 to 2026-11-27), 3,363 scoreable. Hit rate 72% (2,435 of 3,363; 95% interval 71% to 74%). Baseline, same buyers on random days: 51%. Lift 1.42 (1.36 to 1.47). Same length of time just before the signal: 52%. Matched buyers without the signal: 29% (134 controls), lift 2.47 (2.33 to 2.61). Median lead 47 days (middle half 23 to 90; 69% at least 30 days). Tenders in scope 6,798, caught 2,825 (42%). Out-of-time cut 2025-08-14: before 73% (1,723 of 2,355), after 71% (712 of 1,008): holds. 418 buyers, 386 found. Failed check: beats the same buyers on random days (lift 1.42, need 1.5). Every other check passes.

**Why it stays PARTIAL.** These buyers tender something with a device keyword on half of all random 180-day windows. More months made the estimate tighter, not bigger. The honest reading: a real but modest signal at keyword level (the interval sits fully between 1.36 and 1.47).

**Strict own count (not the bench).** Same buyer, tender after the intention inside 180 days, and the intention's project name inside the tender title: 661 of 3,422 intentions (19%), median lead 66 days. 71% (2,432) are followed at keyword level. So most keyword hits are another purchase by the same buyer.

**Where the extra data came from.** The same portal and the same 20 keywords: POST https://zfcg.czt.zj.gov.cn/portal/category, category 110-175885 (intentions) and 110-978863 (tender notices), all pages back to 2023-01-01. The old build stopped at 1,000 rows per keyword and at 2025-01-01. Every event keeps its detail URL (https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=...). Tender list: 12,667 notices, lab/corpus_extra/w4-near-miss-cn-zhejiang-tender-notices.jsonl.

**Sister province: not built.** Guangxi and Anhui run the same platform but refuse foreign addresses (403 "The region has been denied", from the box and from Fly Amsterdam). Guizhou answers (http://www.ccgp-guizhou.gov.cn/portal/category, 150,539 intention notices), but its titles are "buyer + month" and do not name the device: the same keyword list finds 31 notices for CT, the latest of 2023-11-17. No pooled file was made.

**Knob (how long we wait for the tender notice).**

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 3610 | 55% (1998) | 31% (2095 of 6798) | 1.47 |
| balanced | 180 | 3363 | 72% (2435) | 42% (2825 of 6798) | 1.42 |
| wide | 365 | 2616 | 84% (2191) | 47% (3170 of 6798) | 1.29 |

**Worked cases.**
- Hit. 开化县人民医院 published an intention to buy a digital X-ray system (DR) on 2026-03-05 (https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=WTC58ExzHuVXNz5Kc2lJgQ%3D%3D). Predicted: a tender from the hospital naming the device within 180 days. Happened: tender notice for the same project on 2026-06-03, 90 days later (https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=U%2BHc6J%2Bc1fSqQhZMj3dKhg%3D%3D). Bundle W4NMJCZJ0009.
- Hit. 浙江大学医学院附属邵逸夫医院 published an intention for a neurosurgery operating microscope on 2024-03-12 (https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=tV1NCOavc0PYAVl7su6kFA%3D%3D). Happened: tender notice on 2024-07-04, 114 days later (https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=nqKLBbaCcWGvLRPPrCq5yg%3D%3D). Bundle W4NMJCZJ0019.
- Miss. 平湖市第一人民医院 published an intention for a spiral CT of 256 rows or more on 2025-09-19 (https://zfcg.czt.zj.gov.cn/site/detail?parentId=600007&articleId=myPAkBAOx9E59VDtRRN6rg%3D%3D). No tender notice from this buyer with a device keyword up to 2026-11-27. Bundle W4NMJCZJ0040.

**What would settle it.** A join by project name instead of device keyword (the 661 strict pairs), scored against the same buyers' random days: that is a different rule, so it needs its own card. At keyword level the answer is in: lift 1.42, below the bar.

## Evidence bundles and pairs

| Signal id | Hits | Misses | Valid |
|---|---|---|---|
| cn-zhejiang-procurement-intentions | 30 | 10 | 40 of 40 |
| jp-hospital-budget-device-clauses | 9 | 8 | 17 of 17 |
| jp-hospital-budget-device-clauses-multiyear | 15 | 5 | 20 of 20 |

Bundles: /bulk3/runs/prompthack-viran/evidence/<signal id>/W4NMJC... . Japan bundles hold only pairs checked by hand as the same device, so they are fewer than the bench hits. The 千葉市 FY2022 budget is a scan: its signal.txt was typed from the page.

pairs.csv: 48 strict pairs (30 Zhejiang with the same project name on both ends; 18 Japan with the same device). A 千葉市 fiscal-2026 row is in both Japan files and is listed once. Two 熊本市 pairs have bundles but are not in pairs.csv: the notice came 261 days after the bill, inside the bench window but one day past the 260 days of the rule sentence. Two Zhejiang pairs are marked not medtech (see below).

## What contradicts earlier claims

- The old Zhejiang file said its tender list was complete. It was not: it held at most 1,000 rows per keyword and nothing before 2025. With the full list the lift went from 1.31 to 1.42. Still below 1.5.
- The Japan device-class match counts purchases that are not the same device: 4 of 16 hits on the main card and 5 of 20 on the 千葉市 card.
- The first w4 run of the Japan card (18:59 UTC) counted one row twice (さいたま市 CT, the same bill found under a second URL). The row was removed and the card benched again.
- The Japan rule sentence says 260 days; the bench window is the bill date plus 30 plus 238 days (268). Two 熊本市 hits fall at day 261.
- The Chinese keyword "CT" also matches "CCTV": one of the 30 strict Zhejiang pairs is a sewer-pipe inspection (W4NMJCZJ0005). One more is a software maintenance service (W4NMJCZJ0026). The keyword list was kept as it was.
- KKJ, the national Japanese portal, looked like a multi-year tender list for all buyers. It is not: of 39 buyers only 千葉市 has its hospital notices there for every year. 大崎市 has goods notices on KKJ but not the hospital's; its first "hits" were water meters.

---

# Sub-team: Czechia and Spain

# w4-near-miss / cz-es : report (28 Nov 2026)

Two near-miss cards, settled with more data from the same source. No threshold moved, no rule sentence changed for an existing id. Where the tender list was widened to the national platform, that is a NEW id (suffix -placsp) and is reported beside the unchanged TED rule.

## Short answer

- es-eqc-grants (Spain, AEI equipment grant codes): the out-of-time failure of the first card is gone, but the level is lower than the first card suggested. With the 2018 and 2019 lists added (1,070 more codes) and the 19 codes of the 2024 concession order, the TED-only rule comes true for 24% of 1,621 codes (390): 25% before the cut of 2022-12-31 (324 of 1,287) and 20% after it (66 of 334), so the out-of-time check now holds; the 2021 list (57%) was the outlier, not the 2024 list. With the national platform PLACSP added as tender list (new ids) the pooled rate is 46% (748 of 1,621; interval 44% to 49%), 45% before the cut (575 of 1,287) and 52% after it (173 of 334); per list 44% (2018), 42% (2019), 64% (2021, 730-day window as before), 52% (2024). Median lead 287 days. All these cards stay PARTIAL in the bench for a formal reason only: the added tender list cannot be flagged complete without the bench scoring the added period alone (see "Why still PARTIAL").
- cz-device-commission (Czechia): more data CONFIRMS PARTIAL. 666 more opinions (2020 to mid 2022) nearly double the scoreable set (456 to 872) and the lift over the same hospitals on random days stays where it was (1.27 before, 1.22 now, interval 1.09 to 1.36; needs 1.5 with the lower end above 1.2). The signal is real but weak on TED: these hospitals tender CPV 33/38 goods so often that the opinion adds little.
- cz-device-commission-positive (new card, positive opinions only): PARTIAL, and no sharper. 191 opinions read as recommended, 144 scoreable, 51% (74) against 45% for the same hospitals on random days, lift 1.15 (interval 0.90 to 1.46). Only 223 of the 1,212 opinion PDFs could be read (the rest are scans or were not returned by the Internet Archive), and 86% of those read are positive, so the filter removes little.

## Spain: es-eqc-grants

Rule (unchanged): identifier join, the tender quotes the grant code; window 540 days from the list (730 for the 2021 card, as before); signal dated on the signing day with 14 days allowed for upload.

### es-eqc-grants-all-calls : five lists pooled, TED rule (old id, same rule)

- Old: PARTIAL. Signals 798 in file, 532 scoreable. Hit 29% (156 of 532; 95% interval 26% to 33%). Same organisations on random days 96%; lift 1.01 (interval 0.99 to 1.03). Matched organisations 82%; lift 1.18 (1.13 to 1.24). Median lead 319.0 days (n=156). Cut 2022-12-31: before 44% (96 of 217), after 19% (60 of 315), holds: False. Failing checks: holds after the cut date.
- New: PARTIAL. Signals 1887 in file, 1621 scoreable. Hit 24% (389 of 1621; 95% interval 22% to 26%). Same organisations on random days n/a; lift None (interval None to None). Matched organisations n/a; lift None (None to None). Median lead 315.0 days (n=389). Cut 2022-12-31: before 25% (323 of 1287), after 20% (66 of 334), holds: True. Failing checks: complete tender list.
  - failing check "complete tender list": only matched tenders exist for this source: no baseline

Knob (copied from the card):

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 1621 | 16% (258) | 6.2% (205 of 3299) | n/a |
| balanced | 540 | 1621 | 24% (389) | 9.9% (326 of 3299) | n/a |
| wide | 730 | 1602 | 30% (473) | 12% (408 of 3299) | n/a |

### es-eqc-grants-2018 : new list, TED rule

- Old: no card before (new id).
- New: PARTIAL. Signals 518 in file, 518 scoreable. Hit 19% (97 of 518; 95% interval 16% to 22%). Same organisations on random days n/a; lift None (interval None to None). Matched organisations 14%; lift 4.99 (3.98 to 6.24). Median lead 275.0 days (n=97). Cut 2018-10-29: before 19% (96 of 515), after 33% (1 of 3), holds: None. Failing checks: holds after the cut date.
  - failing check "holds after the cut date": cut 2018-10-29: before 19% (96 of 515), after 33% (1 of 3); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

Knob (copied from the card):

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 518 | 12% (63) | 5.3% (30 of 567) | 0.98 |
| balanced | 540 | 518 | 19% (97) | 11% (60 of 567) | n/a |
| wide | 730 | 518 | 23% (120) | 14% (78 of 567) | n/a |

### es-eqc-grants-2019 : new list, TED rule

- Old: no card before (new id).
- New: PARTIAL. Signals 552 in file, 552 scoreable. Hit 22% (123 of 552; 95% interval 19% to 26%). Same organisations on random days n/a; lift None (interval None to None). Matched organisations n/a; lift None (None to None). Median lead 310.0 days (n=123). Cut 2019-10-30: before 22% (123 of 552), after n/a (0 of 0), holds: None. Failing checks: complete tender list; holds after the cut date.
  - failing check "complete tender list": only matched tenders exist for this source: no baseline
  - failing check "holds after the cut date": cut 2019-10-30: before 22% (123 of 552), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

Knob (copied from the card):

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 552 | 15% (85) | 2.0% (50 of 2556) | n/a |
| balanced | 540 | 552 | 22% (123) | 3.0% (78 of 2556) | n/a |
| wide | 730 | 552 | 29% (160) | 4.5% (115 of 2556) | n/a |

### es-eqc-grants-2021 : refreshed, TED rule

- Old: PARTIAL. Signals 217 in file, 217 scoreable. Hit 58% (125 of 217; 95% interval 51% to 64%). Same organisations on random days 98%; lift 1.01 (interval 0.98 to 1.03). Matched organisations 85%; lift 1.16 (1.1 to 1.23). Median lead 340.0 days (n=125). Cut 2021-11-08: before 58% (125 of 217), after n/a (0 of 0), holds: None. Failing checks: holds after the cut date.
- New: PARTIAL. Signals 217 in file, 217 scoreable. Hit 57% (124 of 217; 95% interval 50% to 64%). Same organisations on random days n/a; lift None (interval None to None). Matched organisations n/a; lift None (None to None). Median lead 348.5 days (n=124). Cut 2021-11-08: before 57% (124 of 217), after n/a (0 of 0), holds: None. Failing checks: complete tender list; holds after the cut date.
  - failing check "complete tender list": only matched tenders exist for this source: no baseline
  - failing check "holds after the cut date": cut 2021-11-08: before 57% (124 of 217), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

Knob (copied from the card):

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 540 | 217 | 47% (103) | 5.7% (103 of 1794) | n/a |
| balanced | 730 | 217 | 57% (124) | 7.0% (125 of 1794) | n/a |
| wide | 1825 | 217 | 60% (130) | 7.4% (132 of 1794) | n/a |

### es-eqc-grants-2024 : refreshed, TED rule, 19 codes of the concession order added

- Old: PARTIAL. Signals 315 in file, 315 scoreable. Hit 19% (60 of 315; 95% interval 15% to 24%). Same organisations on random days 96%; lift 0.99 (interval 0.96 to 1.03). Matched organisations 85%; lift 1.12 (1.07 to 1.18). Median lead 329.0 days (n=60). Cut 2024-11-21: before 19% (60 of 315), after n/a (0 of 0), holds: None. Failing checks: holds after the cut date.
- New: PARTIAL. Signals 334 in file, 334 scoreable. Hit 20% (66 of 334; 95% interval 16% to 24%). Same organisations on random days n/a; lift None (interval None to None). Matched organisations n/a; lift None (None to None). Median lead 329.0 days (n=66). Cut 2024-11-21: before 21% (65 of 315), after 5% (1 of 19), holds: False. Failing checks: complete tender list; holds after the cut date.
  - failing check "complete tender list": only matched tenders exist for this source: no baseline
  - failing check "holds after the cut date": cut 2024-11-21: before 21% (65 of 315), after 5.3% (1 of 19)

Knob (copied from the card):

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 334 | 13% (43) | 6.3% (50 of 788) | n/a |
| balanced | 540 | 334 | 20% (66) | 9.9% (78 of 788) | n/a |
| wide | 730 | 315 | 22% (69) | 11% (83 of 788) | n/a |

### es-eqc-grants-2025 : refreshed, TED rule (window still open)

- Old: PARTIAL. Signals 266 in file, 0 scoreable. Hit n/a (0 of 0; 95% interval n/a to n/a). Same organisations on random days n/a; lift None (interval None to None). Matched organisations n/a; lift None (None to None). Median lead None days (n=0). Failing checks: enough signals; hit rate; lead time; holds after the cut date.
- New: PARTIAL. Signals 266 in file, 0 scoreable. Hit n/a (0 of 0; 95% interval n/a to n/a). Same organisations on random days n/a; lift None (interval None to None). Matched organisations n/a; lift None (None to None). Median lead None days (n=0). Failing checks: complete tender list; enough signals; hit rate; lead time; holds after the cut date.
  - failing check "complete tender list": only matched tenders exist for this source: no baseline
  - failing check "enough signals": 0 scoreable signals (need 30)
  - failing check "hit rate": n/a, 95% interval n/a to n/a (lower end must reach 10%)
  - failing check "lead time": median None days (need 30)
  - failing check "holds after the cut date": no cut possible

Knob (copied from the card):

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 0 | n/a (0) | 3.1% (7 of 227) | n/a |
| balanced | 540 | 0 | n/a (0) | 3.1% (7 of 227) | n/a |
| wide | 730 | 0 | n/a (0) | 3.1% (7 of 227) | n/a |

#### Sister ids: same rule, tender = TED or national platform PLACSP (new ids)

### es-eqc-grants-all-calls-placsp

- Old: no card before (new id).
- New: PARTIAL. Signals 1887 in file, 1621 scoreable. Hit 46% (747 of 1621; 95% interval 44% to 49%). Same organisations on random days n/a; lift None (interval None to None). Matched organisations n/a; lift None (None to None). Median lead 287.0 days (n=747). Cut 2022-12-31: before 45% (574 of 1287), after 52% (173 of 334), holds: True. Failing checks: complete tender list.
  - failing check "complete tender list": only matched tenders exist for this source: no baseline

Knob (copied from the card):

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 1621 | 33% (533) | 14% (573 of 4011) | n/a |
| balanced | 540 | 1621 | 46% (747) | 22% (865 of 4011) | n/a |
| wide | 730 | 1602 | 55% (877) | 27% (1088 of 4011) | n/a |

### es-eqc-grants-2018-placsp

- Old: no card before (new id).
- New: PARTIAL. Signals 518 in file, 518 scoreable. Hit 44% (227 of 518; 95% interval 40% to 48%). Same organisations on random days n/a; lift None (interval None to None). Matched organisations n/a; lift None (None to None). Median lead 265.0 days (n=227). Cut 2018-10-29: before 44% (225 of 515), after 67% (2 of 3), holds: None. Failing checks: complete tender list; holds after the cut date.
  - failing check "complete tender list": only matched tenders exist for this source: no baseline
  - failing check "holds after the cut date": cut 2018-10-29: before 44% (225 of 515), after 67% (2 of 3); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

Knob (copied from the card):

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 518 | 31% (163) | 4.3% (145 of 3334) | n/a |
| balanced | 540 | 518 | 44% (227) | 6.9% (231 of 3334) | n/a |
| wide | 730 | 518 | 53% (276) | 9.2% (307 of 3334) | n/a |

### es-eqc-grants-2019-placsp

- Old: no card before (new id).
- New: PARTIAL. Signals 552 in file, 552 scoreable. Hit 42% (231 of 552; 95% interval 38% to 46%). Same organisations on random days n/a; lift None (interval None to None). Matched organisations n/a; lift None (None to None). Median lead 272.0 days (n=231). Cut 2019-10-30: before 42% (231 of 552), after n/a (0 of 0), holds: None. Failing checks: complete tender list; holds after the cut date.
  - failing check "complete tender list": only matched tenders exist for this source: no baseline
  - failing check "holds after the cut date": cut 2019-10-30: before 42% (231 of 552), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

Knob (copied from the card):

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 552 | 30% (166) | 5.3% (165 of 3116) | n/a |
| balanced | 540 | 552 | 42% (231) | 8.2% (254 of 3116) | n/a |
| wide | 730 | 552 | 52% (289) | 11% (350 of 3116) | n/a |

### es-eqc-grants-2021-placsp

- Old: no card before (new id).
- New: PARTIAL. Signals 217 in file, 217 scoreable. Hit 64% (139 of 217; 95% interval 57% to 70%). Same organisations on random days n/a; lift None (interval None to None). Matched organisations n/a; lift None (None to None). Median lead 335.0 days (n=139). Cut 2021-11-08: before 64% (139 of 217), after n/a (0 of 0), holds: None. Failing checks: complete tender list; holds after the cut date.
  - failing check "complete tender list": only matched tenders exist for this source: no baseline
  - failing check "holds after the cut date": cut 2021-11-08: before 64% (139 of 217), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published)

Knob (copied from the card):

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 540 | 217 | 53% (116) | 8.8% (179 of 2023) | n/a |
| balanced | 730 | 217 | 64% (139) | 11% (213 of 2023) | n/a |
| wide | 1825 | 217 | 70% (152) | 11% (229 of 2023) | n/a |

### es-eqc-grants-2024-placsp

- Old: no card before (new id).
- New: PARTIAL. Signals 334 in file, 334 scoreable. Hit 52% (173 of 334; 95% interval 46% to 57%). Same organisations on random days n/a; lift None (interval None to None). Matched organisations n/a; lift None (None to None). Median lead 301.0 days (n=173). Cut 2024-11-21: before 52% (165 of 315), after 42% (8 of 19), holds: True. Failing checks: complete tender list.
  - failing check "complete tender list": only matched tenders exist for this source: no baseline

Knob (copied from the card):

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 334 | 38% (127) | 14% (132 of 914) | n/a |
| balanced | 540 | 334 | 52% (173) | 21% (188 of 914) | n/a |
| wide | 730 | 315 | 55% (173) | 22% (205 of 914) | n/a |

Own count beside the bench (script scripts/bundles_es.py, first call quoting the code after list date + 14 days, 540-day window for every list, TED and PLACSP together):

- 2018: 518 codes, 228 with a call quoting the code inside 540 days (34 first seen on TED, 194 first seen on PLACSP), 290 without, 0 still open
- 2019: 552 codes, 231 with a call quoting the code inside 540 days (23 first seen on TED, 208 first seen on PLACSP), 321 without, 0 still open
- 2021: 217 codes, 116 with a call quoting the code inside 540 days (30 first seen on TED, 86 first seen on PLACSP), 101 without, 0 still open
- 2024: 334 codes, 171 with a call quoting the code inside 540 days (44 first seen on TED, 127 first seen on PLACSP), 163 without, 0 still open
- 2025: 266 codes, 17 with a call quoting the code inside 540 days (5 first seen on TED, 12 first seen on PLACSP), 0 without, 249 still open

### Where the extra data came from
- 2018 list: AEI provisional proposal signed 2018-10-15 (515 codes) and definitive proposal of 2018-11-20 (512 codes; 3 not on the provisional list, 6 dropped): https://www.aei.gob.es/sites/default/files/stfls/MICINN/Ayudas/PE_2017_2020/PE_Generacion_Conocimiento_Fortalecimiento_Cientifico_Tecnologico/Subprograma_Infraestructuras_Investigacion_Equipamiento/FICHEROS/AECT/RPRP_DECA_EQC2018_F.pdf and .../AECT/RPRP_EQC2018_F.pdf. 518 events (every code on either Annex I).
- 2019 list: provisional proposal 2019-10-16 and definitive proposal 2019-11-11 (same 552 codes): https://www.aei.gob.es/sites/default/files/convocatory_info/assistants/2025-10/RPRP_EQC2019_f.pdf and .../RPRD_EQC2019_f.pdf. Dates from the AEI call pages https://www.aei.gob.es/en/announcements/announcements-finder/equipamiento-cientifico-tecnico-2018/tramitacion-ayuda (and -2019, -2024).
- 2024 final resolution: partial concession order published 2024-12-27 (https://www.aei.gob.es/sites/default/files/convocatory_info/assistants/2025-09/Orden_concesion_parcial_EQC2024_.pdf): Annex I funds 329 actions = 310 of the 315 provisional codes + 19 codes that were not on the provisional list; 5 provisional codes are absent (EQC2024-008186, -008217, -008306, -008551, -008616); Annex II refuses 421. A second order of 2025-03-25 (flood-affected applicants) refuses one more code. The 19 added codes are in the 2024 and pooled files, dated 2024-12-27 (published). The 315 old events are unchanged.
- TED before 2021: every Spanish contract notice of 2018-10-01 to 2021-01-03 from the TED search API (https://api.ted.europa.eu/v3/notices/search), 35,201 notices; 222 quote a code. With the lab corpus (from 2021-01-04) the TED side is complete for the whole period. File: lab/corpus_extra/w4-near-miss-es-eqc-notices.jsonl (complete for TED).
- PLACSP: monthly ATOM archives of the national platform, both feeds, every month 2018-10 to 2026-11 (98 months each): https://contrataciondelsectorpublico.gob.es/sindicacion/sindicacion_643/licitacionesPerfilesContratanteCompleto3_YYYYMM.zip (own profiles) and https://contrataciondelsectorpublico.gob.es/sindicacion/sindicacion_1044/PlataformasAgregadasSinMenores_YYYYMM.zip (regional platforms). Kept: every entry whose text quotes an EQC code (1,187 entries: 1,128 with a contract notice, 59 with award notices only, which are kept as kind "result" and never count as a call). Tender date = earliest contract-notice date in the entry. File: lab/corpus_extra/w4-near-miss-es-eqc-notices-placsp.jsonl. NOT a complete tender list (only code-quoting entries), and said so in the file.

### Why still PARTIAL (formal, not a weakness of the signal)
The bench marks "complete tender list" as failed when a corpus_extra file is not flagged complete, and when it IS flagged complete it scores only the period of the added rows. The TED list here is complete (lab corpus + every earlier Spanish notice), but flagging it complete would cut the scored period to 2018-10 to 2021-01 and drop the lists of 2019 to 2025. Only es-eqc-grants-2018 lies wholly inside the added period, so only that file carries the flag; it then fails only "holds after the cut date" because one list has one date. So no file can pass every check in this bench, and I did not bend a flag to get PROVEN.

What would settle it: let the bench accept "corpus + complete extra list" as one complete list (then es-eqc-grants-all-calls passes every check on the numbers above), or load all Spanish PLACSP notices of 2018-2026 as a full national corpus so the -placsp cards get a baseline.

### What contradicts the first card
- The first card read the drop from 44% (2021 list) to 19% (2024 list) as decay. With two earlier lists it is the 2021 list that is unusual on TED: 2018 19%, 2019 22%, 2021 57%, 2024 20%. On TED the rule is a steady one-in-four to one-in-five signal.
- TED alone misses most of these tenders. With PLACSP about half of the codes of every list are quoted in a call within 540 days. A code not on TED is usually on the national or a regional platform, not unbought.
- The 2021 card loses one hit (125 to 124): EQC2021-007031-P is quoted in TED 567815-2021 of 2021-11-08, which is exactly the last day of the 14-day date allowance after the list of 2021-10-25 (and in a PLACSP notice of 2021-11-05), so it no longer counts as ahead. One 2018 code (EQC2018-004477-P) was likewise tendered on PLACSP on 2018-10-16, the day after the provisional list.
- The 2024 provisional list was not final: the concession order added 19 codes and left out 5. On TED the 19 added codes do badly (1 of 19 quoted in a notice), which makes the refreshed es-eqc-grants-2024 card fail its own in-file cut (21% before 2024-11-21, 5% after); see the -placsp card for the same split on the wider tender list.

### Worked cases (bundles in /bulk3/runs/prompthack-viran/evidence/)
1. TED, 2018 list. Saw: code EQC2018-004038-P for Universidade da Coruña on Annex I of the AEI provisional proposal signed 2018-10-15 (https://www.aei.gob.es/sites/default/files/stfls/MICINN/Ayudas/PE_2017_2020/PE_Generacion_Conocimiento_Fortalecimiento_Cientifico_Tecnologico/Subprograma_Infraestructuras_Investigacion_Equipamiento/FICHEROS/AECT/RPRP_DECA_EQC2018_F.pdf). Predicted: a contract notice quoting the code by 2020-04-21. Happened: TED 359261-2019 on 2019-07-31, 289 days later, "Identification of the project: EQC2018-004038-P" (https://ted.europa.eu/en/notice/-/detail/359261-2019). Bundle es-eqc-grants-2018/W4NMCE-ES-2018004038.
2. PLACSP, 2024 list (after the cut). Saw: EQC2024-008061-P for Universidad de Granada on the provisional list of 2024-11-07 (https://www.uma.es/media/files/Propuesta_Resolucion_provisional_EQC2024_vf.pdf). Predicted: a call quoting the code by 2026-05-15. Happened: PLACSP entry 17060919, contract notice 2025-04-04, 148 days later, title "FEDER-EQC2024-008061-P Espectrofotómetro de emisión polarizada circular en el NIR" (https://contrataciondelestado.es/wps/poc?uri=deeplink:detalle_licitacion&idEvl=qeNbdofYz%2F5LAIVZdUs8KA%3D%3D). The code is in no TED notice at all, so the TED-only card counts it as a miss. Bundle es-eqc-grants-all-calls-placsp/W4NMCE-ES-2024008061.
3. Miss, 2018 list: see the miss bundles under es-eqc-grants-2018 (code on the list, no call quoting it on TED or PLACSP inside the window).

Bundles written: es-eqc-grants-2018 9 hits, 4 misses; es-eqc-grants-2019 10 hits, 3 misses; es-eqc-grants-all-calls-placsp 41 hits, 10 misses. All of this sub-agent's bundles (92 with the Czech ones) pass python3 -I evidence/validate.py, 0 invalid (scripts/validate_mine.sh).

## Czechia: cz-device-commission

### cz-device-commission : all opinions, same rule

- Old: PARTIAL. Signals 546 in file, 456 scoreable. Hit 50% (226 of 456; 95% interval 45% to 54%). Same organisations on random days 39%; lift 1.27 (interval 1.1 to 1.48). Matched organisations 5%; lift 9.4 (6.3 to 14.01). Median lead 132.5 days (n=226). Cut 2024-10-03: before 50% (158 of 319), after 50% (68 of 137), holds: True. Failing checks: beats the same organisations on random days.
- New: PARTIAL. Signals 1212 in file, 872 scoreable. Hit 46% (399 of 872; 95% interval 42% to 49%). Same organisations on random days 38%; lift 1.22 (interval 1.09 to 1.36). Matched organisations 5%; lift 8.52 (6.39 to 11.36). Median lead 149.0 days (n=399). Cut 2023-09-17: before 44% (272 of 617), after 50% (127 of 255), holds: True. Failing checks: beats the same organisations on random days.
  - failing check "beats the same organisations on random days": lift 1.22 (95% interval 1.09 to 1.36) over a baseline of 38%; need 1.5 with the lower end above 1.2

Knob (copied from the card):

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 270 | 889 | 36% (321) | 4.0% (623 of 15498) | 1.12 |
| balanced | 365 | 872 | 46% (399) | 5.9% (912 of 15498) | 1.22 |
| wide | 730 | 735 | 71% (523) | 11% (1742 of 15498) | 1.47 |

### cz-device-commission-positive : NEW card: only opinions whose PDF text says "doporučeno" (recommended)

- Old: no card before (new id).
- New: PARTIAL. Signals 191 in file, 144 scoreable. Hit 51% (74 of 144; 95% interval 43% to 59%). Same organisations on random days 45%; lift 1.15 (interval 0.9 to 1.46). Matched organisations 11%; lift 4.75 (2.9 to 7.77). Median lead 115.5 days (n=74). Cut 2024-07-04: before 54% (57 of 106), after 45% (17 of 38), holds: True. Failing checks: complete signal list; hit rate; beats the same organisations on random days.
  - failing check "complete signal list": only signals already matched to a tender: no hit rate can be computed
  - failing check "hit rate": 51%, 95% interval 43% to 59% (lower end must reach 10%); not a hit rate, the list holds only signals someone already matched
  - failing check "beats the same organisations on random days": lift 1.15 (95% interval 0.90 to 1.46) over a baseline of 45%; need 1.5 with the lower end above 1.2

Knob (copied from the card):

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 270 | 157 | 41% (65) | 1.6% (213 of 13385) | 1.13 |
| balanced | 365 | 144 | 51% (74) | 2.2% (296 of 13385) | 1.15 |
| wide | 730 | 106 | 75% (79) | 3.6% (476 of 13385) | 1.24 |

### Where the extra data came from
- Same source, same index: Wayback CDX list of ppo.mzcr.cz/upload/files (https://web.archive.org/cdx/search/cdx?url=ppo.mzcr.cz/upload/files/*&output=json&fl=original,timestamp,statuscode&collapse=urlkey&limit=50000). The first build dropped every upload before 2022-06-01 by an explicit line in the script; that is the whole reason the first file started in mid 2022. Re-read without that line: 1,212 opinion files, uploads 2018-07-19 to 2026-05-21; 666 new events (2020: 149, 2021: 492, 2022: 25) with the same parsing; the 546 old events are kept unchanged. Medicine and ethics opinions are left out.
- After May 2026: nothing newer in the index. The live site now redirects to ppo.mzd.gov.cz, which did not answer from the box or the home IP on 2026-11-28.
- Tender side below the EU threshold (Vestnik / NEN): NOT built. So the tender list is still TED only.
- Positive opinions: PDF text read from the Internet Archive copies. Counts over the 1,212 files: negative 17, no pdf 718, positive 191, postponed 14, scan 271, unclear 1. "scan" = PDF without a text layer (no OCR run); "no pdf" = the Internet Archive did not return the file in the time available. The positive card therefore covers only part of the positive opinions and says so (events_complete false).
- Does the opinion's direction matter? Among the first file's 514 events with a closed window, using the first lane's own match file: opinions read as recommended 153, of which 60 matched a tender (39%); not recommended 15, of which 1 (7%); postponed 11, of which 6; PDF not read 335, of which 109 (33%). So a negative opinion does kill the tender, but negative opinions are only about 8% of those read, which is too few to move the pooled rate.

### Verdict
PARTIAL confirmed by more data. Hit rate 46% against 38% for the same hospitals on random days. The out-of-time check holds; the only failing check is the lift over the same organisations on random days. The positive-only card is PARTIAL too: lift 1.15 (0.90 to 1.46), lower than for all opinions; its "complete signal list" and "hit rate" checks fail because I flagged the file as incomplete (readable PDFs only), which is the honest flag; among the readable positive opinions hits and non-hits are all kept. What would settle it: a tender list below the EU threshold (Vestnik / NEN) with device words, so that the object match rather than the hospital's general buying carries the signal; or OCR of the scanned opinions so the positive-only card can be scored on every opinion.

### Worked cases
1. Hit. Saw: opinion for Krajská nemocnice T. Bati (Zlín), "EXOSKOP PRO NEUROCHIRURGII – OBNOVA", "Stanovisko komise: DOPORUČENO", uploaded 2023-09-17 (https://web.archive.org/web/2/https://ppo.mzcr.cz/upload/files/jednani-6-9-2023-obnovy-13-stanovisko-krajska-nemocnice-t-bati-a-s-exoskop-pro-neurochrurgii-obnova-6506d1e9bcdd0.pdf). Predicted: a TED contract notice (CPV 33 or 38) from the same hospital naming the device by 2024-09-16. Happened: TED 478785-2024 on 2024-08-08, 326 days later, "Exoskop – digitální operační mikroskop" (https://ted.europa.eu/en/notice/-/detail/478785-2024). Bundle cz-device-commission/W4NMCE-CZ-6506d1e9bcdd0.
2. Miss. Saw: opinion for a private spa company (Thermal Pasohlávky, gait-rehabilitation robot, recommended) uploaded 2025-07-02. Predicted: a TED notice by 2026-07-02. Happened: none; a private applicant does not publish on TED. Bundle cz-device-commission/W4NMCE-CZ-6864e8b154e6b.
3. Miss with a negative opinion. Saw: opinion for Nemocnice Pardubického kraje, new CT capacity in Ústí nad Orlicí, "Stanovisko komise: NEDOPORUČENO", uploaded 2022-07-30. Happened: no matching tender. Bundle cz-device-commission/W4NMCE-CZ-62e4fa3f08950.

### Eye check that contradicts an earlier claim
The first write-up said "eye check 29 of 35 hits true". I read the 73 hits of the first lane's strict match file (permission-registers/cz_matched_strict.json) for which the opinion PDF text was available, comparing the device in the opinion with the title of the matched TED notice: 40 are clearly the same device, 10 are unclear (for example four opinions for combined X-ray units against one tender for two plain X-ray units), 23 are clearly a different purchase (for example an MR 1.5T opinion matched to a pacemaker supply tender, a spine-surgery robot matched to an ultrasound device, a hematology line matched to a blood gas analyser). That is 55% clearly true, not 83%. The loose matches come from short device words (MR, CT, robot, laser). Four of my first six sampled hit bundles were such false matches; I removed them and wrote bundles only for hits I had read as the same device. The bench hit rate of 46% therefore overstates the true rate; the random-day baseline has the same looseness, so the lift is less affected than the level.

Bundles written: cz-device-commission 11 hits, 4 misses. The opinion PDFs carry a signature name, so the bundles keep the text of the PDF without those lines and not the PDF itself.

## Files
- Signal files: lab/signals/w4/es-eqc-grants-{2018,2019,2021,2024,2025,all-calls}.json, es-eqc-grants-{2018,2019,2021,2024,all-calls}-placsp.json, cz-device-commission.json, cz-device-commission-positive.json
- Tender lists: lab/corpus_extra/w4-near-miss-es-eqc-notices.jsonl (TED side complete), lab/corpus_extra/w4-near-miss-es-eqc-notices-placsp.jsonl (PLACSP side: code-quoting entries only, not complete). lab/corpus_extra/w4-near-miss-cz-notices.jsonl was NOT built.
- pairs.csv: every strict Spanish pair (first call quoting the code after the list; the note says inside or outside the window) and the Czech bundle hits.
- Scripts in scripts/, downloads in dl/ and drun_*/.

## Spain: research agency equipment grants (EQC code), lists of 2018 and 2019, TED notice within one year, complete TED list

**Verdict: KEEP** (bench: PROVEN). Signal id es-eqc-grants-2018-2019-one-year.

- Rule: If a research body is on the AEI equipment grant list, expect its tender (TED contract notice) quoting the same EQC code within 365 days of the list.
- Where public: AEI "Adquisición de equipamiento científico-técnico" proposal and resolution PDFs (2018, 2019: aei.gob.es; 2021, 2024, 2025: copies hosted by Universidad de Málaga) (https://www.uma.es/media/files/Propuesta_Resolucion_provisional_EQC2024_vf.pdf). Public PDFs of the Spanish State Research Agency, free, no login. No licence is printed on them; they are official documents.
- Signals issued: 1070 (all of them, hits and misses); 1070 can be scored.
- Followed by the predicted tender inside the window: 148 of 1070 (14%).
- Baseline: none. The tender is joined by an exact code, so chance is ruled out by the code itself (see the check on codes seen before the signal below).
- Median lead: 243.5 days (middle half 198.0 to 295.8; 100% of hits come 30 days or more after the signal).
- Share of all tenders in scope that the signal caught: 13% (80 of 632).
- After the cut date 2019-06-30: before 12% (63 of 518), after 15% (85 of 552).
- Why this verdict: passes every fixed threshold

Knob: how long we wait for the tender

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 270 | 1070 | 8.8% (94) | 8.7% (55 of 632) | 1.00 |
| balanced | 365 | 1070 | 14% (148) | 13% (80 of 632) | 1.00 |
| wide | 425 | 1070 | 17% (178) | 16% (99 of 632) | n/a |

Evidence bundles written by this lane (/bulk3/runs/prompthack-viran/evidence/es-eqc-grants-2018-2019-one-year/W4NM...): 38 hits, 12 misses.

Why this card exists. The lane brief said of the Spanish grant card: "needs a second list for the out-of-time check". The sub-team found two older lists (2018 and 2019) and fetched every Spanish TED contract notice of October 2018 to January 2021. Its pooled card passes every check except a formal one: the bench only accepts an added tender list as complete if it then scores that period alone, and a 540-day window from the 2019 list runs past it. The lane lead therefore made this card: the two lists, the complete TED list for their period, and a 365-day window so that both lists can be scored inside it. No threshold and no bench code was changed. The window is a setting of the rule, and 365 days was already the cautious setting of the first card.

Result. **PROVEN.** 148 of 1,070 codes (14%, interval 12% to 16%) are quoted in a TED contract notice within a year of the list. None of the 291 codes that appear in a call was in a notice before the list. The median lead is 243.5 days. The second list confirms the first: 12% (63 of 518) for the 2018 list, 15% (85 of 552) for the 2019 list.

Read it with these three facts.
- 14% is a low rate. It counts TED only and one year only. At 540 days the same two lists give 19% and 22% on TED, and 44% and 42% when the national platform is counted (cards es-eqc-grants-2018, -2019 and their -placsp sisters, all PARTIAL for the formal reason above).
- A hit is exact: the notice quotes the grant code. There is no chance baseline to beat; the bench instead checks that codes are never seen before the list (0 of 292).
- The lists of 2021 and 2024 are not in this card (their period is scored in es-eqc-grants-all-calls). 2021 is the outlier at 57%; 2024 gives 20%.

What a supplier does. Take the list on the day it is published. Each line is a funded instrument at a named institute, with the budget. One in seven is on TED within a year and more than four in ten on TED or the national platform within 18 months, eight to ten months after the list. Start with the institute before the tender is written.

What to tune. The waiting time: 270 days 8.8% (94 of 1,070), 365 days 14% (148), 425 days 17% (178).

Who else sees it. Instrument vendors in Spain know the call. We know of no alert service that joins the grant codes to tenders.

One false hit found and removed. While writing the evidence bundles the sub-team found that TED notice 224268-2019 prints a code with seven digits (a typing error in the notice). Our reader had taken its first six digits for the code of another institute. We emptied that row's codes in the tender list and scored the five cards that use the 2018 codes again: this card went from 149 to 148 hits, still PROVEN; the others lost one hit each and keep their verdicts.

How the year is counted. The list is dated at its signing day and the bench scores from 14 days later, when we assume it is public. So the window ends 379 days after signing. 8 of the 148 hits fall in those last 14 days.

Evidence bundles: 38 hits (19 per list, one per institute and list, leads 134 to 360 days) and 12 misses (6 per list: 2 with a later TED call, 2 found only on the national platform, 2 with no notice found). All 50 pass the validator. Folder /bulk3/runs/prompthack-viran/evidence/es-eqc-grants-2018-2019-one-year/.

Worked cases (dates of the list are the signing day; the bench scores from 14 days later):
1. Hit. Agencia Estatal Consejo Superior de Investigaciones Científicas (CSIC), code EQC2018-004598-P, equipment for chemical characterisation of aerosols, on the 2018 list signed 2018-10-15 (https://www.aei.gob.es/sites/default/files/stfls/MICINN/Ayudas/PE_2017_2020/PE_Generacion_Conocimiento_Fortalecimiento_Cientifico_Tecnologico/Subprograma_Infraestructuras_Investigacion_Equipamiento/FICHEROS/AECT/RPRP_DECA_EQC2018_F.pdf). TED contract notice "Espectrómetros de masas" quoting the code on 2019-04-17, 184 days later (https://ted.europa.eu/en/notice/-/detail/180169-2019).
2. Hit. Instituto Nacional de Investigación y Tecnología Agraria y Alimentaria (INIA), code EQC2019-006640-P, autoclave for the high-security animal health centre, on the 2019 list signed 2019-10-16 (https://www.aei.gob.es/sites/default/files/convocatory_info/assistants/2025-10/RPRP_EQC2019_f.pdf). TED contract notice "Autoclaves" on 2020-06-29, 257 days later (https://ted.europa.eu/en/notice/-/detail/301128-2020).
3. Hit. Fundación IMDEA Energía, code EQC2018-005050-P, field-emission scanning electron microscope, on the 2018 list signed 2018-10-15 (same list URL as case 1). TED contract notice "Scanning electron microscopes" on 2019-06-26, 254 days later (https://ted.europa.eu/en/notice/-/detail/295969-2019).

Check of this PROVEN card (28 November, 22:15 to 22:45 UTC).
- Tender list. The 35,201 TED rows added for this card are dense in every month from October 2018 to December 2020 (338 to 1,721 rows a month). There are no stray early rows, and the card uses no random-day baseline that such rows could lower: the join is the exact grant code.
- First sighting. The signal date is the publication of the grant list, not a first sighting in the tender data. None of the 291 codes that appear in any tender appears before its list.
- Hand read. 20 hits drawn at random from the 110 without a bundle: in all 20 the TED call quotes the exact code, the buyer is the institute on the list and the purchase fits the instrument where the list names one (for example a nano-CT scanner, an ICP mass spectrometer, a single-crystal diffractometer). With the 38 hit bundles the sub-team read, 58 of the 148 hits are read; one false hit (a mistyped code) was found earlier and removed. A scan of all 148 hits finds no code with an extra digit.
- One thing to know: the 148 hits are 128 different tenders. Ten calls quote more than one code (one call for microscopes quotes six), and each code counts as one signal that came true.
- Verdict: holds.


---

# What contradicts earlier claims

1. Lots without a winner. The old card's "median lead 29 days against 30" suggested a hair's miss. On all of TED the median is 20.0 days (36,536 hits) and the hit rate 24%, not 30%.
2. Cancelled tenders. The old card's note said its 3,000 notices ran from January 2025 to May 2026. They ran from 2 January to 19 September 2025. The result is the same on the complete list.
3. New-build notices. Lift 1.71 was an effect of where the data started. With 2021 and 2022 added it is 1.09 and the card is DEAD.
4. Incumbent bankruptcy, Finland. Lift 1.38 on 18 signals is 1.05 on 108; sole-winner cases fell from 77% (10 of 13) to 51% (36 of 70). DEAD. The trade register's open data also cannot show closed bankruptcies.
5. Building failures, Finland. "10 of 11, lift 1.82" came from pairs found by starting at the tender. Built forwards from a complete article list it is 27% against 19%, not significant.
6. Spanish equipment grants. The fall from 44% to 19% between the 2021 and 2024 lists was read as decay. With 2018 and 2019 added, the 2021 list is the outlier (TED, 540 days: 19%, 22%, 57%, 20%). TED alone misses about half of the tenders that quote a code.
7. Czech device commission. The earlier eye check said 29 of 35 hits were the same device. Of 73 hits read now, 40 are the same device, 10 unclear and 23 a different purchase.
8. Swedish plans. Skåne (1.50) and Halland (1.46) looked like the nearest misses. With two to three times the rows they moved away from the bar, to 1.42 and 1.38.
9. Same-object cards (cancelled, no-winner lots, contract end). 16% to 21% of the hits share only a generic title start with the earlier notice (our count on 20,000-notice samples). Earlier hit rates for these cards include them.
10. Contract end date as a date. Not the same everywhere: 56% in Poland, 51% in Bulgaria, 44% in Romania, 6% in France, 4% in Sweden; 55% for medical supplies, 7% for laboratory instruments.
11. Japanese budget bills. Of the 16 hits the bench counts, a hand check finds 11 the same device, 1 plausible and 4 another purchase.
12. Zhejiang. At device-keyword level 72% are followed; with the project name required it is 19% (661 of 3,422). Most keyword hits are another purchase by the same buyer.
13. Market Court. This lane counts 260 annulments for 2021 to 2026, lane w4-forced-retender counts 156 with its own classifier (145 in both). The cause is not checked.
14. Spanish equipment grants, one false hit. A TED notice with a mistyped code was read as another institute's code. Found while writing the bundles; removed; five cards scored again (one hit less each, no verdict changed).
15. Finnish national tender list. The shared list of Hilma calls leaves out every corrected call, about one national call in six. Its dates are first publications, so no lead was too long, but "every Hilma call" in our three -hilma variants was wrong. We added 6,164 corrected calls at their first publication date and scored the three variants again: no verdict changed (lifts 1.40, 1.04, 1.19).
16. Contract end date as a date, loose title start. The card says PROVEN at lift 1.55 and this report said so until 22:15 UTC. By hand 8 of 20 random hits are a different purchase, and with random days counted only after the buyer first published the object the lift is 1.39 (1.34 to 1.44). We show it as PARTIAL (caveat file). The whole-title card holds, at 1.62 and not 1.78. One of our own worked cases and 14 of our 40 hit bundles for this card did not survive the hand read and are removed.
17. "Chosen with full-title agreement" was not enough. Of our 152 hit bundles for the four same-title cards, all picked with a title similarity of 0.9 or more, 36 are a different or unclear purchase: contract end 14 of 40, lots without a winner 13 of 40, cancelled tenders 6 of 40, recurrence text 3 of 32. Only a lot-by-lot comparison finds them. The bundles are not a random sample (medical buyers first), so these shares do not correct the cards' hit rates; they do say that the hit rates of these four cards are upper bounds.

# Not done

- Sister calendars of other Dutch universities: the session's web-search budget was used up before we could look for them. Utrecht stays at 27 signals; a re-run after 21 January 2027 gives 32.
- The whole-title variant of the no-winner-lot card on the complete list (it did not fit on the bench machine; a 20,000-notice random sample is scored).
- Sister review bodies in Norway, Estonia and Sweden; sister bankruptcy registers.
- A Czech below-threshold tender list; reading the 271 scanned opinions.
- More Japanese buyers with a tender list of several years (39 were tried, one qualifies).
- Region Halland's plans for 2021 and 2023/24 (not on the site, not in the Internet Archive). Sister provinces of Zhejiang (Guangxi and Anhui refuse foreign addresses).

# Files

- Cards: hackathon/lab/cards/w4/<id>.md and .json. Signal files: hackathon/lab/signals/w4/<id>.json. Added tender lists: hackathon/lab/corpus_extra/w4-near-miss-*.jsonl.
- Pairs that pass the strict test: hackathon/signals/proof/w4-near-miss-pairs.csv.
- Caveat written by this lane: hackathon/wave4/caveats/contract-end-same-object-timing.json. Checks behind it: work/w4-near-miss/ted/ce_check.py, ce_check2.py, ce_check3.py, ce_check4.py, ce_bundle_read.py.
- Evidence bundles: /bulk3/runs/prompthack-viran/evidence/<signal id>/W4NM...
- Work files and scripts: /bulk2/runs/prompthack-viran/work/w4-near-miss/ (ted/ for the lane lead, se-nl/, fi/, jp-cn/, cz-es/ for the sub-teams; IDEAS.md in each).

