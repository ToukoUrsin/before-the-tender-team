# Mandated purchase plans, Europe (lane w4-plans-europe)

Status: FINAL, built Sat 28 Nov 2026 22:34 UTC. Lane verdict: **KEEP**. 24 countries looked at, 15 measured, 107 bench cards.
Work files: /bulk2/runs/prompthack-viran/work/w4-plans-europe/ (lead/, pl/, east/, west/, north/). Bundles: /bulk3/runs/prompthack-viran/evidence/<signal_id>/ (2,010 valid bundles of this lane: 1,433 hits, 576 misses, 1 still open). Pairs: hackathon/signals/proof/w4-plans-europe-pairs.csv (1,285 pairs, both ends opened; 1,060 are exact identifier joins, 225 are word or name matches and say so in the link_type column). Signal files: hackathon/lab/signals/w4/. Cards: hackathon/lab/cards/w4/. Caveats: hackathon/wave4/caveats/.

## The idea in one line
Many countries force buyers to publish what they will buy before they tender. Where the tender repeats an identifier of the plan line, the join is exact and a whole country can be scored: every plan line, hits and misses.

## Headline: how many tenders were in a plan first, and how many days ahead

| Country, source | Join | Tenders that were in a plan first | Days ahead (median) | Supplier's view: plan line seen, tender followed | Best card |
|---|---|---|---|---|---|
| Serbia, national portal plans | exact (plan-line id on the procedure) | 99.65% of 45,268 public-call procedures in 2025; construction 3,648 of 3,664 | 84 from the line's last change; 133 for lines never changed; construction 44 | 69% (35,346 of 51,519) in 365 days, lead 67; construction 61% (3,170 of 5,157), lead 38 | rs-plan-lines PROVEN |
| Poland, plan postępowań in BZP | exact (plan number and position quoted in the notice) | 77.8% of 142,424 BZP notices in 2025 quote a plan line; 68% had the line public 1+ day before, 46% 30+ days before; construction 85.4% of 42,028 (74% / 48%) | 53 (middle half 7 to 161); 128 for lines in the first plan version; construction 47 | first-version lines: 45% (37,230 of 81,885) in 240 days, lead 84; construction 52% (13,941 of 27,020), lead 87; medical and lab 45%, lead 84 | pl-plan-first-lines PROVEN |
| Croatia, EOJN plans | exact (reference number and plan-line link) | 76% of 19,179 public-call tenders in 2025 had the line before the tender day (80% linked); construction 80% of 4,438 | between 40 and 167 (last change / first version) | 49% (1,161 of 2,376) in 365 days, lead 64; construction 44% (276 of 627), lead 52 | hr-plan-lines PROVEN |
| Lithuania, CVP IS plan list (2023 and 2024 only) | words (same buyer, CPV at 4 digits, three title words) | 66.5% of 11,668 TED notices 2023 to 2024; construction 62.1% of 818 | 50; construction 75 | 18.3% (7,454 of 40,698), lead 50; lines planned as international procedure 30.3%; about 11% of hits are a sister purchase | lt-plan-cvpis-line PROVEN |
| Netherlands, Rijkswaterstaat purchase plan | exact (case number in the notice title) | 53.5% (54 of 101) of its TenderNed contract notices, Mar 2025 to Mar 2026; works 32 of 37 | 184 | 27% (80 of 300), 25% after the hand check, lead 164; works 40% (53 of 134), lead 202 | nl-plan-rws-inkoopplanning PROVEN |
| Hungary, EKR annual plans (sample of buyers) | words (same buyer, title words) | 50% of 847 calls of the sample buyers in 2025; construction 37 of 89 | 105 | 19% (488 of 2,582) on the card, lead 126; 31 of 40 hits read are the same purchase | hu-plan-lines PROVEN on the card, shown as PARTIAL |
| Latvia, EIS purchase plans | exact (the tender links back to the plan line) | 13.9% of all EIS tenders in 2025 by the buyer's own link; 42.5% by link or word match; construction 15.8% / 40.2% | 61 by link | 21% (5,448 of 26,397), lead 61; construction 23% (1,044 of 4,446), lead 41; signal date is estimated from the record-version clock | lv-plan-eis-line PROVEN |
| Italy, three-year works programmes | exact (line code CUI or project code CUP) | 29.6% (8,101 of 27,346) of works lots of EUR 150,000 or more, Jul 2025 to Jun 2026; 51.5% for buyers with a programme on the national portal | 388 from the first programme holding the line | first-year line not yet tendered: 14% (5,761 of 40,487) in 2024, 16% (5,916 of 36,301) in 2025, lead 170 and 157 | it-plan-works-lines-not-yet-tendered PROVEN |
| Italy, two-year purchase programmes | exact (line code CUI) | 10.6% (3,814 of 36,105) of competitive lots of EUR 140,000 or more, 2024 H2; a floor; laboratory 31.4% (197 of 628) | 187 | laboratory instruments (CPV 38): 25% (310 of 1,235), lead 118; all sectors 9.3% | it-plan-purchase-lines-lab PROVEN |
| Sweden, Trafikverket schedule | words (three words of the job name in one sentence) | 27.5% of its TED notices in 2025 (253 of 919); works 46.8% (125 of 267) | 151 | all lines 14.5% (370 of 2,549); works marked decided and 50 Mkr or more: 41% (93 of 225), lead 154 | se-plan-trafikverket-schedule-works-firm PROVEN |
| United Kingdom, pipeline notices | exact (procurement identifier) | 5.6% of 23,232 tender notices since June 2025; 20.7% (1,054 of 5,094) of those of GBP 2m or more; construction 16.4% of 1,017 at GBP 2m or more | 136 | 14.3% (744 of 5,210) in 365 days; around the planned date first printed 17% (153 of 921), lead 121; construction 12% (112 of 947), lead 127 | uk-pipeline-planned-date PROVEN (sample) |
| Norway, Statens vegvesen yearly contract list | by hand, project name | 12 of 64 works notices after the 2025 list | 148 | 43% (16 of 37), lead 148 | no-plan-vegvesen-contract-list PROVEN (small) |
| Spain, Catalonia 2026 plan | words | 19.6% (1,333 of 6,806) | 109 | 12% (784 of 6,731) in 270 days | PARTIAL (one list date) |
| Romania, SEAP annual plans (52 buyers) | exact where filled (17.5% of notices) | 17% of 248 notices | 20 | 16% (41 of 256), lead 22 | PARTIAL |
| France, APProch | exact where a PLACE link exists | 7.9% (677 of 8,587) of BOAMP calls with a PLACE link; a floor | 91 | 1.6% (605 of 36,844); a join floor | PARTIAL |
| Ukraine, Prozorro plans | exact (plan id on the tender) | 7.0% of 5,708 tenders cite a plan from an earlier day; 0.7% had 30+ days | 111 for the filtered rule | any plan: DEAD (86% published the same day as the tender). Plan published 30+ days before its start month: 69% (223 of 324), two buyers give 60% of the hits | ua-plan-ahead30 PROVEN, narrow |

Not measurable: Bulgaria (duty starts with the 2027 plans, due 30 Nov 2026), Slovenia, Slovakia, Czechia, Ireland (no statutory line-level plan found), Portugal (voluntary, no line-level list found), Estonia (open file for 2026 only, no dates), Denmark (plan apps behind a captcha or script-only pages), Belgium (no calendar found), Madrid (portal answers 403).

**Volume.** These are the largest signals of the hackathon by count: in Poland 110,855 tender notices a year quote a plan line, in Serbia 45,110, in Croatia 14,609, in Italy 8,101 works lots. A national exact join exists in Poland, Serbia, Croatia, Latvia, Italy, Ukraine and the United Kingdom.

**What decides the lead everywhere.** A line that sits in the first version of the year's plan gives months (Poland median 128 days, Serbia 111, Croatia 121). A line added in a later update gives one to three weeks (Poland 8, Serbia 20, Croatia 23): buyers amend the plan just before they launch. Withdrawn lines and direct-award lines give no tender.

## Hand check of the PROVEN cards (lead's rule of 22:15 UTC)

Every PROVEN card of the lane was checked: about 1,650 randomly drawn hits read at both ends (20 or more per card), plus the date spread of each tender file and the first-sighting question. Detail per card is in the country sections.

- Exact-identifier cards (Poland, Serbia, Croatia, Latvia, Italy, Rijkswaterstaat, Ukraine, United Kingdom): hold. Wrong purchases under a correct code are rare (Poland 0 of 110, Serbia 0 of 180, Croatia 0 of 80, Latvia 0 of 274, Italy 2 of 140 with 3 doubtful, United Kingdom 1 of 22). For all of them "the code is not in a tender before the signal" passes by construction; the cards prove a conversion rate and a lead time, not news beyond the buyer's routine, and the organisation-level lift on these cards is near 1.
- Word-join cards: sister purchases inflate the hit counts (Lithuania about 11%, Sweden 16%, Hungary 6 of 40 wrong, Poland above-threshold lines to TED 6 of 30 wrong or generic).
- Five cards say PROVEN but are shown as PARTIAL through caveat files: pl-plan-eu-lines-ted, hu-plan-lines, ua-plan-ahead30-construction, lt-plan-cvpis-line-intl-construction, lt-plan-cvpis-line-design. No card was edited.
- 17 bundle cases were moved out of the evidence tree in this check (Poland 5, Serbia 1, Italy 6, Rijkswaterstaat 4, United Kingdom 1) and dropped from the pairs file; north had already removed 28 by its own reading.

## What contradicts an earlier claim

- United Kingdom: the planned tender date in the public files is the latest value, and buyers edit it (181 of 1,150 sampled, median 90 days later). Our own first card for the planned-date rule (18%, lead 121, PROVEN) used edited dates and is withdrawn; on the date first printed it is 17% (153 of 921) on a one-in-five sample. "Median 18 days late, 80% inside 90 days" was wrong: it is 42 days late and 67%. The forecast lane's W4FC cases in the same evidence folder were built from the edited-date file.
- Poland: "80% of medical and lab notices cite a plan" is 62 to 63% (medical) and 59 to 63% (lab); 78% holds only across all sectors. Lines added in updates, not the buyer's habit, explain the 0 to 3 day leads.
- Croatia was "found, not measured"; it is now measured and PROVEN. Serbia was not on the list and is the best source in the lane.
- Ukraine: plans are same-day paperwork; the plain rule is DEAD.
- Italy: the earlier card it-cui-programme-lines dated signals by the buyer-declared date; the portal shows the programme a median 26 to 27 days later. The plain first-year list leaks (a quarter to a third of codes are already on a tender); only "not yet tendered" lines are PROVEN.
- Lithuania: bench lines reported at 20:24 UTC (construction 29%, design 39%, international 42%) came from a stale run and are withdrawn; the cards in the table below are current.
- Latvia: the pairs file holds only the 76 Latvian pairs opened live; the other 7,352 linked pairs (tender date from the open-data file) stay in work/w4-plans-europe/north/pairs.csv.
- No Finnish (Hilma) dates are used anywhere in this lane.

## Best two cases

- Laboratory instrument, Italy (W4PEIT0723): Università di Verona listed an LC-MS triple quadrupole in its purchase programme, visible on the national portal on 23 December 2024 (https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=106775). The open tender quoting the same line code came on 22 October 2025, EUR 315,000, 303 days later (https://dettaglio-cig.anticorruzione.it/cig/B8BA8B1F89).
- Construction, Poland (W4PEPL0308): Powiat Łęczyński published its 2025 plan on 28 January 2025 with position 1.1.3, a school sports hall, PLN 4.06 million (https://ezamowienia.gov.pl/mo-board/api/v1/Board/GetNoticeQuery?noticeNumber=2025%2FBZP%2000070959%2F01%2FP). The BZP notice quoting that plan and position came on 23 June 2025, 146 days later (https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08ddb22e-656e-4cb5-e710-760001df1848).

## Bench verdicts (60 proven, 45 partial, 1 dead, 1 not scored; 5 cards carry a lane caveat and are counted as the caveat says)
The verdict is the bench card's verdict. "Lift" is the organisation-level comparison with the same buyers on random days; for exact-identifier joins the hit itself needs the exact code, so a low lift there says only that these buyers tender all the time. lv-plan-eis-line-loose has no card: the bench ran out of memory on its control step; its six sector files stand in for it.

| Signal file (card) | Verdict | Signals scored | Tender followed | Same organisations, random days | Lift | Median lead (days) | Share of in-scope tenders caught | Why not proven |
|---|---|---|---|---|---|---|---|---|
| es-plan-cat-programada-2026 | PARTIAL | 7676 | 865 of 7676 (11.3%) | 95.8% | 1.0 | 69.0 | 12.4% | the code is not in tenders before the signal; signal really ahead of the tender; holds after the cut date |
| es-plan-cat-programada-2026-construction | PARTIAL | 918 | 112 of 918 (12.2%) | 97.7% | 0.99 | 66.5 | 2.0% | the code is not in tenders before the signal; signal really ahead of the tender; holds after the cut date |
| es-plan-cat-programada-2026-medlab | PARTIAL | 1171 | 93 of 1171 (7.9%) | 99.7% | 0.99 | 69.0 | 3.5% | hit rate; the code is not in tenders before the signal; signal really ahead of the tender; holds after the cut date |
| es-plan-cat-programada-2026-no-earlier-tender | PARTIAL | 6731 | 784 of 6731 (11.7%) | 96.0% | 1.01 | 109.0 | 11.2% | holds after the cut date |
| fr-plan-approch-projects | PARTIAL | 36844 | 605 of 36844 (1.6%) | n/a | n/a | 64.0 | 0.5% | complete tender list; hit rate; holds after the cut date |
| fr-plan-approch-projects-construction | PARTIAL | 8417 | 126 of 8417 (1.5%) | n/a | n/a | 48.0 | 0.1% | complete tender list; hit rate |
| fr-plan-approch-projects-design | PARTIAL | 3173 | 114 of 3173 (3.6%) | n/a | n/a | 59.0 | 0.2% | complete tender list; hit rate |
| hr-plan-lines | PROVEN | 2376 | 1161 of 2376 (48.9%) | 56.5% | 1.32 | 64.0 | 19.0% |  |
| hr-plan-lines-construction | PROVEN | 627 | 276 of 627 (44.0%) | 68.2% | 1.23 | 52.0 | 23.9% |  |
| hr-plan-lines-design | PROVEN | 170 | 68 of 170 (40.0%) | 42.4% | 1.5 | 59.5 | 25.8% |  |
| hr-plan-lines-medlab | PROVEN | 244 | 129 of 244 (52.9%) | 73.3% | 1.23 | 70.0 | 17.5% |  |
| hr-plan-lines-simple | PARTIAL | 16428 | 100 of 16428 (0.6%) | 20.8% | 1.06 | 98.0 | 3.6% | hit rate |
| hu-plan-lines | PROVEN on the card, shown as PARTIAL after the hand check | 2582 | 488 of 2582 (18.9%) | 2.1% | 8.98 | 126.0 | 29.5% | hand check: Word join without an identifier: of 40 random hits read by hand 31 are the same purchase, 6 are a different purchase of the same buyer and 3 are unclear. The card's lift of 8.98 over random days (2.1%) is too high because the tender file reaches back to 2018 w |
| hu-plan-lines-construction | PARTIAL | 430 | 47 of 430 (10.9%) | 1.4% | 7.5 | 119.0 | 4.8% | hit rate |
| it-plan-purchase-lines-all | PARTIAL | 45234 | 4056 of 45234 (9.0%) | 92.1% | 1.0 | 136.0 | 7.4% | hit rate; the code is not in tenders before the signal; signal really ahead of the tender |
| it-plan-purchase-lines-construction | PARTIAL | 3666 | 164 of 3666 (4.5%) | 88.5% | 1.0 | 123.0 | 0.3% | hit rate |
| it-plan-purchase-lines-it | PARTIAL | 6714 | 423 of 6714 (6.3%) | 96.1% | 0.99 | 160.0 | 0.5% | hit rate |
| it-plan-purchase-lines-lab | PROVEN | 1235 | 310 of 1235 (25.1%) | 98.7% | 1.01 | 118.0 | 1.3% |  |
| it-plan-purchase-lines-lab-2025 | PROVEN | 718 | 155 of 718 (21.6%) | 98.9% | 1.01 | 112.0 | 1.6% |  |
| it-plan-purchase-lines-medlab | PARTIAL | 8865 | 877 of 8865 (9.9%) | 98.2% | 0.99 | 143.0 | 6.3% | hit rate |
| it-plan-purchase-lines-not-yet-tendered | PARTIAL | 41932 | 3884 of 41932 (9.3%) | 92.6% | 1.0 | 137.0 | 6.7% | hit rate |
| it-plan-works-lines | PARTIAL | 45796 | 6279 of 45796 (13.7%) | 87.7% | 1.0 | 168.0 | 8.6% | the code is not in tenders before the signal; signal really ahead of the tender |
| it-plan-works-lines-1m | PROVEN | 12300 | 1750 of 12300 (14.2%) | 90.1% | 1.0 | 181.5 | 3.0% |  |
| it-plan-works-lines-2025 | PARTIAL | 41119 | 6421 of 41119 (15.6%) | 86.4% | 1.04 | 152.0 | 11.3% | the code is not in tenders before the signal; signal really ahead of the tender |
| it-plan-works-lines-2025-not-yet-tendered | PROVEN | 36301 | 5916 of 36301 (16.3%) | 86.2% | 1.04 | 157.0 | 10.6% |  |
| it-plan-works-lines-health | PARTIAL | 1742 | 147 of 1742 (8.4%) | 93.9% | 1.01 | 198.0 | 1.3% | hit rate |
| it-plan-works-lines-later-years | PARTIAL | 37642 | 698 of 37642 (1.8%) | 86.6% | 0.98 | 203.5 | 1.1% | hit rate; the code is not in tenders before the signal; signal really ahead of the tender |
| it-plan-works-lines-new | PARTIAL | 21929 | 3393 of 21929 (15.5%) | 88.0% | 1.0 | 155.0 | 5.0% | the code is not in tenders before the signal; signal really ahead of the tender |
| it-plan-works-lines-not-yet-tendered | PROVEN | 40487 | 5761 of 40487 (14.2%) | 87.3% | 1.0 | 170.0 | 8.1% |  |
| it-plan-works-lines-schools | PROVEN | 6070 | 960 of 6070 (15.8%) | 88.1% | 1.0 | 142.5 | 2.7% |  |
| it-plan-works-lines-transport | PROVEN | 12650 | 1948 of 12650 (15.4%) | 88.5% | 1.0 | 173.0 | 3.9% |  |
| lt-plan-cvpis-line | PROVEN | 40698 | 7454 of 40698 (18.3%) | 7.0% | 2.6 | 50.0 | 33.3% |  |
| lt-plan-cvpis-line-construction | PARTIAL | 5559 | 342 of 5559 (6.2%) | 2.0% | 3.13 | 64.5 | 25.1% | hit rate |
| lt-plan-cvpis-line-design | PROVEN on the card, shown as PARTIAL after the hand check | 5190 | 595 of 5190 (11.5%) | 2.9% | 3.87 | 60.0 | 25.5% | hand check: 22 hits read by hand: 18 are the planned purchase itself, 4 are a different purchase (another street, or an umbrella design contract). The card says 11.5%; corrected it is about 9.4% (lower end 8.7%), under the 10% bar. |
| lt-plan-cvpis-line-energy | PARTIAL | 1988 | 173 of 1988 (8.7%) | 3.7% | 2.36 | 47.0 | 20.8% | hit rate |
| lt-plan-cvpis-line-intl | PROVEN | 21359 | 6481 of 21359 (30.3%) | 9.8% | 3.09 | 43.0 | 31.6% |  |
| lt-plan-cvpis-line-intl-construction | PROVEN on the card, shown as PARTIAL after the hand check | 1867 | 274 of 1867 (14.7%) | 2.9% | 4.98 | 51.5 | 23.4% | hand check: 54 hits read by hand: 42 are the planned purchase itself, 12 are a sister purchase (neighbouring road section, other building or stage) or an umbrella notice. The card says 14.7%; corrected it is about 11.4% with the lower end at 10.2%, on the 10% bar, so it i |
| lt-plan-cvpis-line-intl-design | PROVEN | 2745 | 481 of 2745 (17.5%) | 3.8% | 4.66 | 49.0 | 24.1% |  |
| lt-plan-cvpis-line-intl-energy | PROVEN | 1111 | 151 of 1111 (13.6%) | 4.8% | 2.83 | 39.0 | 20.1% |  |
| lt-plan-cvpis-line-intl-it | PROVEN | 2772 | 870 of 2772 (31.4%) | 6.7% | 4.65 | 42.0 | 29.4% |  |
| lt-plan-cvpis-line-intl-medlab | PROVEN | 4543 | 1877 of 4543 (41.3%) | 19.4% | 2.13 | 41.0 | 37.4% |  |
| lt-plan-cvpis-line-intl-transport | PROVEN | 1168 | 425 of 1168 (36.4%) | 10.8% | 3.36 | 48.0 | 32.7% |  |
| lt-plan-cvpis-line-it | PROVEN | 5112 | 960 of 5112 (18.8%) | 4.9% | 3.85 | 46.0 | 30.1% |  |
| lt-plan-cvpis-line-medlab | PROVEN | 6968 | 2265 of 6968 (32.5%) | 17.9% | 1.82 | 48.0 | 38.4% |  |
| lt-plan-cvpis-line-nonintl | PARTIAL | 19339 | 973 of 19339 (5.0%) | 4.0% | 1.27 | 124.0 | 5.7% | hit rate; beats the same organisations on random days |
| lt-plan-cvpis-line-transport | PROVEN | 1885 | 460 of 1885 (24.4%) | 8.0% | 3.04 | 53.5 | 32.7% |  |
| lv-plan-eis-line | PROVEN | 26397 | 5448 of 26397 (20.6%) | 97.2% | 1.03 | 61.0 | 10.4% |  |
| lv-plan-eis-line-all | PARTIAL | 28591 | 5448 of 28591 (19.1%) | 97.1% | 1.03 | 61.0 | 10.4% | the code is not in tenders before the signal; signal really ahead of the tender |
| lv-plan-eis-line-construction | PROVEN | 4446 | 1044 of 4446 (23.5%) | 95.2% | 1.04 | 41.0 | 11.0% |  |
| lv-plan-eis-line-design | PROVEN | 2773 | 618 of 2773 (22.3%) | 93.1% | 1.04 | 43.0 | 9.7% |  |
| lv-plan-eis-line-energy | PROVEN | 1463 | 291 of 1463 (19.9%) | 90.9% | 1.06 | 76.0 | 8.2% |  |
| lv-plan-eis-line-it | PROVEN | 1914 | 353 of 1914 (18.4%) | 88.8% | 1.07 | 88.0 | 11.3% |  |
| lv-plan-eis-line-loose | no card (bench ran out of memory) | | | | | | | |
| lv-plan-eis-line-loose-construction | PROVEN | 4436 | 1879 of 4436 (42.4%) | 13.1% | 3.24 | 48.0 | 34.0% |  |
| lv-plan-eis-line-loose-design | PROVEN | 2768 | 1067 of 2768 (38.6%) | 9.9% | 3.87 | 55.0 | 28.9% |  |
| lv-plan-eis-line-loose-energy | PROVEN | 1450 | 773 of 1450 (53.3%) | 33.3% | 1.6 | 96.0 | 32.4% |  |
| lv-plan-eis-line-loose-it | PROVEN | 1911 | 601 of 1911 (31.4%) | 10.8% | 2.92 | 81.0 | 30.0% |  |
| lv-plan-eis-line-loose-medlab | PROVEN | 2537 | 1205 of 2537 (47.5%) | 21.6% | 2.2 | 77.0 | 39.4% |  |
| lv-plan-eis-line-loose-transport | PROVEN | 1200 | 581 of 1200 (48.4%) | 18.6% | 2.59 | 64.0 | 33.0% |  |
| lv-plan-eis-line-medlab | PROVEN | 2537 | 446 of 2537 (17.6%) | 96.4% | 1.02 | 66.0 | 8.8% |  |
| lv-plan-eis-line-transport | PROVEN | 1213 | 265 of 1213 (21.9%) | 86.0% | 1.09 | 52.0 | 8.6% |  |
| nl-plan-prorail-aanbestedingskalender | PARTIAL | 175 | 17 of 175 (9.7%) | 100.0% | 1.0 | 88.0 | 3.0% | complete signal list; hit rate; the code is not in tenders before the signal; signal really ahead of the tender; holds after the cut date |
| nl-plan-rws-inkoopplanning | PROVEN | 300 | 80 of 300 (26.7%) | 100.0% | 1.0 | 164.0 | 14.3% |  |
| nl-plan-rws-inkoopplanning-construction | PROVEN | 134 | 53 of 134 (39.6%) | 100.0% | 1.0 | 202.0 | 9.3% |  |
| no-plan-vegvesen-contract-list | PROVEN | 37 | 16 of 37 (43.2%) | 8.0% | 4.76 | 148.0 | 6.4% |  |
| pl-plan-early-lines | PROVEN | 47886 | 20909 of 47886 (43.7%) | 97.6% | 1.02 | 180.0 | 7.3% |  |
| pl-plan-early-lines-construction | PROVEN | 16280 | 5480 of 16280 (33.7%) | 92.2% | 1.03 | 135.0 | 7.5% |  |
| pl-plan-eu-lines-ted | PROVEN on the card, shown as PARTIAL after the hand check | 28642 | 14713 of 28642 (51.4%) | 23.3% | 2.21 | 66.0 | 35.6% | hand check: The link is by words (same buyer plus the plan line's three rarest words), not by an identifier: of 30 random card hits read by hand, 24 are the same purchase, 2 are a different purchase and 4 are generic lines (drugs, medical equipment, a project name, electr |
| pl-plan-first-lines | PROVEN | 81885 | 37230 of 81885 (45.5%) | 98.7% | 1.01 | 84.0 | 13.3% |  |
| pl-plan-first-lines-construction | PROVEN | 27020 | 13941 of 27020 (51.6%) | 96.0% | 1.02 | 87.0 | 18.1% |  |
| pl-plan-first-lines-medlab | PROVEN | 4176 | 1899 of 4176 (45.5%) | 96.1% | 1.01 | 84.0 | 4.6% |  |
| pl-plan-lines-all | PARTIAL | 133036 | 61191 of 133036 (46.0%) | 98.3% | 1.01 | 31.0 | 21.4% | the code is not in tenders before the signal; signal really ahead of the tender |
| pl-plan-lines-construction | PARTIAL | 45843 | 23218 of 45843 (50.6%) | 93.8% | 1.03 | 36.0 | 27.8% | the code is not in tenders before the signal; signal really ahead of the tender |
| pl-plan-lines-medlab | PARTIAL | 6873 | 3069 of 6873 (44.6%) | 93.4% | 1.03 | 28.0 | 6.5% | the code is not in tenders before the signal; signal really ahead of the tender; lead time |
| pl-plan-reliable-buyer-lines | PARTIAL | 8912 | 5370 of 8912 (60.3%) | 99.7% | 1.0 | 83.0 | 7.4% | complete signal list; hit rate |
| ro-plan-lines | PARTIAL | 256 | 41 of 256 (16.0%) | n/a | n/a | 22.0 | 10.0% | the code is not in tenders before the signal; signal really ahead of the tender; lead time |
| ro-plan-lines-construction | PARTIAL | 86 | 15 of 86 (17.4%) | n/a | n/a | 27.0 | 4.3% | the code is not in tenders before the signal; signal really ahead of the tender; lead time |
| ro-plan-lines-cpv | PARTIAL | 256 | 117 of 256 (45.7%) | n/a | n/a | 39.0 | 36.5% | beats the same organisations on random days |
| ro-plan-lines-design | PARTIAL | 29 | 5 of 29 (17.2%) | n/a | n/a | 6.0 | 1.8% | enough signals; hit rate; lead time; holds after the cut date |
| ro-plan-lines-medlab | PARTIAL | 34 | 5 of 34 (14.7%) | n/a | n/a | 12.0 | 2.8% | hit rate; lead time |
| rs-plan-lines | PROVEN | 51519 | 35346 of 51519 (68.6%) | 71.1% | 1.3 | 67.0 | 40.4% |  |
| rs-plan-lines-2026 | PROVEN | 41307 | 20110 of 41307 (48.7%) | 57.7% | 1.27 | 54.0 | 41.5% |  |
| rs-plan-lines-2026-construction | PROVEN | 3387 | 1618 of 3387 (47.8%) | 59.8% | 1.24 | 42.0 | 73.1% |  |
| rs-plan-lines-construction | PROVEN | 5157 | 3170 of 5157 (61.5%) | 68.9% | 1.34 | 38.0 | 52.3% |  |
| rs-plan-lines-design | PROVEN | 3276 | 1791 of 3276 (54.7%) | 72.4% | 1.24 | 62.0 | 55.4% |  |
| rs-plan-lines-energy | PROVEN | 5493 | 4259 of 5493 (77.5%) | 63.4% | 1.37 | 58.0 | 49.4% |  |
| rs-plan-lines-it | PROVEN | 4612 | 3052 of 4612 (66.2%) | 73.0% | 1.25 | 94.0 | 50.7% |  |
| rs-plan-lines-medlab | PROVEN | 5738 | 3396 of 5738 (59.2%) | 86.5% | 1.09 | 42.0 | 49.7% |  |
| rs-plan-lines-transport | PROVEN | 3164 | 2189 of 3164 (69.2%) | 61.0% | 1.49 | 60.0 | 52.6% |  |
| se-plan-trafikverket-schedule | PROVEN | 2549 | 370 of 2549 (14.5%) | 4.8% | 3.04 | 151.0 | 18.3% |  |
| se-plan-trafikverket-schedule-firm | PROVEN | 579 | 211 of 579 (36.4%) | 6.9% | 5.25 | 112.0 | 11.1% |  |
| se-plan-trafikverket-schedule-services-firm | PROVEN | 314 | 115 of 314 (36.6%) | 5.3% | 6.73 | 63.0 | 5.9% |  |
| se-plan-trafikverket-schedule-works | PARTIAL | 1627 | 164 of 1627 (10.1%) | 4.0% | 2.52 | 167.5 | 28.2% | hit rate |
| se-plan-trafikverket-schedule-works-big | PROVEN | 621 | 128 of 621 (20.6%) | 8.5% | 2.41 | 167.0 | 23.6% |  |
| se-plan-trafikverket-schedule-works-firm | PROVEN | 225 | 93 of 225 (41.3%) | 6.5% | 6.16 | 154.0 | 17.5% |  |
| ua-plan-ahead | PARTIAL | 324 | 223 of 324 (68.8%) | n/a | n/a | 111.0 | 0.5% | the code is not in tenders before the signal; signal really ahead of the tender |
| ua-plan-ahead-construction | PARTIAL | 34 | 22 of 34 (64.7%) | n/a | n/a | 161.0 | 46.8% | the code is not in tenders before the signal; signal really ahead of the tender |
| ua-plan-ahead-medlab | PARTIAL | 21 | 16 of 21 (76.2%) | n/a | n/a | 122.0 | 24.6% | enough signals; the code is not in tenders before the signal; signal really ahead of the tender; holds after the cut date |
| ua-plan-ahead-open | PROVEN | 240 | 205 of 240 (85.4%) | n/a | n/a | 111.0 | 0.5% |  |
| ua-plan-ahead30 | PROVEN | 324 | 223 of 324 (68.8%) | n/a | n/a | 111.0 | 2.2% |  |
| ua-plan-ahead30-construction | PROVEN on the card, shown as PARTIAL after the hand check | 34 | 22 of 34 (64.7%) | n/a | n/a | 161.0 | 0.6% | hand check: The join is exact (20 of 20 hits read by hand are the same purchase and the tender cites the plan id), but all 22 hits of 34 plans come from only 2 buyers (15 and 7) on two publication days; the other 4 buyers' 12 plans had no tender. Two buyers do not prove a |
| ua-plan-ahead30-medlab | PARTIAL | 21 | 16 of 21 (76.2%) | n/a | n/a | 122.0 | 1.0% | enough signals; holds after the cut date |
| ua-plan-competitive | DEAD | 9293 | 929 of 9293 (10.0%) | 2.6% | 5.62 | 6.0 | 0.1% | not ahead of the tender: 89% of linked signals have the tender on or before the signal or in the same procedure |
| uk-pipeline-notices-construction | PARTIAL | 947 | 112 of 947 (11.8%) | n/a | n/a | 127.0 | 7.1% | hit rate |
| uk-pipeline-planned-date | PROVEN | 921 | 153 of 921 (16.6%) | 93.7% | 1.0 | 121.0 | 1.6% |  |
| uk-pipeline-planned-date-construction | PARTIAL | 184 | 24 of 184 (13.0%) | 74.9% | 0.92 | 133.0 | 2.1% | hit rate |
| uk-pipeline-planned-within-12-months | PROVEN | 920 | 153 of 920 (16.6%) | 93.2% | 1.0 | 121.0 | 1.6% |  |


## Poland: plan postępowań (sub-report pl)

All work is finished and no background job is running. Six of the ten bench files are PROVEN and four are PARTIAL.

### 1. The two headline numbers

**Share of ALL tenders announced in a plan first (2025, all 142,424 BZP contract notices):**
- 77.8% quote a plan number and position (110,855 notices).
- About 68% were visible as a plan line at least 1 day before the notice.
- About 46% were visible at least 30 days before.

**Days ahead (167,497 notices linked to a plan we read):** p25 / median / p75 = 7 / 53 / 161 days, and 59.3% are 30 or more days ahead.

**Construction works (CPV 45), 2025:** 85.4% of 42,028 notices quote a plan line; 74% were visible 1+ day before and 48% 30+ days before. Lead is 5 / 44 / 129 days.

### 2. Where it is public

- **Source:** "Plan postępowań o udzielenie zamówień" (Pzp art. 23), published in the Biuletyn Zamówień Publicznych on e-Zamówienia. Human page: https://ezamowienia.gov.pl/mo-client-board/bzp/list
- **API, no login** (base `https://ezamowienia.gov.pl/mo-board/api/v1/`):
  - List of plans: `Board/Search?NoticeType=TenderPlanNotice&PublicationDateFrom=..&PublicationDateTo=..&PageSize=10&PageNumber=N&SortingColumnName=PublicationDate&SortingDirection=ASC`
  - Any plan version as HTML: `Board/GetNoticeQuery?noticeNumber=<version number>`
  - Same version as PDF: `Board/GetTenderPlanFile?bzpNoticeNumber=<version number>`
  - Contract notices: `notice?NoticeType=ContractNotice&PublicationDateFrom=D&PublicationDateTo=D&PageSize=500`
- **Version history:** every update is a new version (`/01/P`, `/02/P`, …), and each stays readable. The first version that holds a position gives its first public date.
- **Join:** a contract notice quotes the plan number in field 2.9 and the position in 2.10. Token = `<plan base number>/P/<position>`, for example `2025/BZP 00079828/P/1.3.1`.
- **Licence:** official public bulletin of the Public Procurement Office (UZP). I found no explicit re-use licence text for plan data.
- **Listing trap:** `Board/Search` caps the page size at 10 and pages unstably without an explicit sort. My first list silently lost about 18% of plans. The sort parameters above plus the `X-Pagination` TotalCount header fix it.
- **API change:** UZP says that from 11.01.2027 the maximum page size is 100 and invalid parameters return 404. The API stays public.

### 3. What was built

- **Plans numbered 2025:** 12,961 exist. 12,939 were read with all versions (58,267 versions). 22 have a version that returns HTTP 404 for good.
- **Plans numbered 2026:** 7,234 of 12,038 read. This is a content-blind sample (hash order of the plan number), not the full register. The 1 request per second rule stopped the rest.
- **Plan lines:** 307,388 lines from 21,844 plans (97,809 versions).
- **Tender side:** all 259,647 BZP contract notices from 2025-01-02 to 2026-11-28, with 2.8/2.9/2.10, CPV, order type, buyer and national id parsed. They are in `/home/ubuntu/work/prompthack-viran/hackathon/lab/corpus_extra/w4pe-pl-bzp-notices.jsonl`.
- **Shape of the 2025 plans:**
  - Versions per plan are 1 / 2 / 6 (p25 / median / p75). 36.0% were never updated and 31.3% have 5 or more versions.
  - 6,541 were first published in January and 2,024 in February.
  - 38.0% of all lines were added in an update.
- **Buyers:** 14,248 had a BZP notice in 2025; 79.9% of them quote a plan line at least once.

### 4. Bench cards (final, scored 21:45–21:49 UTC)

Cards are in `/home/ubuntu/work/prompthack-viran/hackathon/lab/cards/w4/pl-plan-*.md`. Every signal file holds every line issued, hits and non-hits.

| Signal | Verdict | Signals issued | Tender followed in window | Median lead | Code already in a notice on or before the signal |
|---|---|---|---|---|---|
| pl-plan-first-lines | PROVEN | 81,949 | 45% (37,230 of 81,885) | 84 d | 1,955 of 49,748 |
| pl-plan-first-lines-construction | PROVEN | 27,027 | 52% (13,941 of 27,020) | 87 d | 461 of 15,933 |
| pl-plan-first-lines-medlab | PROVEN | 4,189 | 45% (1,899 of 4,176) | 84 d | 63 of 2,418 |
| pl-plan-early-lines | PROVEN | 48,494 | 44% (20,909 of 47,886) | 180 d | 58 of 26,851 |
| pl-plan-early-lines-construction | PROVEN | 16,361 | 34% (5,480 of 16,280) | 135 d | 17 of 7,816 |
| pl-plan-eu-lines-ted | PROVEN | 31,172 | 51% (14,713 of 28,642) | 66 d | not an identifier join; lift 2.21 over random days (baseline 23%) |
| pl-plan-lines-all | PARTIAL | 134,190 | 46% (61,191 of 133,036) | 31 d | 14,291 of 91,354 (fails the 10% limit) |
| pl-plan-lines-construction | PARTIAL | 46,233 | 51% (23,218 of 45,843) | 36 d | 5,005 of 31,627 (fails) |
| pl-plan-lines-medlab | PARTIAL | 6,940 | 45% (3,069 of 6,873) | 28 d (fails 30) | 694 of 4,556 (fails) |
| pl-plan-reliable-buyer-lines | PARTIAL | 33,004 | 60% (5,370 of 8,912) | 83 d | 245 of 19,106 |

**Why the PARTIAL ones are partial:**
- The three "every line" files fail because lines added in updates often appear on the day of the notice. 13–14% of linked signals are not ahead.
- The reliable-buyer file fails only the "complete signal list" check. I set `events_complete` to false because the 2026 plans are a 60% sample. The file is not hits-only: it holds every line of the sampled plans. Every other check on its card passes.

**Baseline.** For the identifier files the bench's organisation baseline is 92–100%: these buyers tender something anyway. The meaningful test is the exact code, shown in the last column. My own placebo: a random other buyer matches a line's words 0.5% of the time.

**Out of time.** Every card holds after its cut date. Examples: first-lines 46% before and 44% after; first-lines-construction 53% and 47%; early-lines 44% and 42%.

**Viran's dataset.** The TED card catches 64 of 564 in-scope tenders. The BZP cards catch 0 of about 600.

#### Rule sentences and the knob at three settings

**pl-plan-first-lines** — If a below-threshold line is in the first published version of a Polish buyer's procurement plan, expect a BZP contract notice quoting that plan number and position within 240 days of the plan's publication.
- Knob (window): 120 d → 29% (23,905); 240 d → 45% (37,230); 365 d → 59% (46,423 of 78,789).
- Lead: middle half 35 to 149 days; 78% at least 30 days.

**pl-plan-first-lines-construction** — Same, for works lines 1.1.x and a works notice with CPV 45.
- Knob: 120 d → 33% (9,010); 240 d → 52% (13,941); 365 d → 57% (14,939 of 26,040).
- Lead: middle half 41 to 146 days; 81% at least 30 days.

**pl-plan-first-lines-medlab** — Same, for supplies lines 1.2.x with medical or laboratory words and a notice with CPV 33 or 38.
- Knob: 120 d → 29% (1,202); 240 d → 45% (1,899); 365 d → 57% (2,294 of 4,024).
- Lead: middle half 34 to 151 days; 77% at least 30 days.

**pl-plan-early-lines (the cautious supplier rule)** — If a below-threshold plan line was first public at least 30 days before its planned start, expect a BZP contract notice quoting that plan number and position between 30 days before and 120 days after the first day of the planned month or quarter.
- Knob (days after planned start): +60 → 27% (13,003 of 47,903); +120 → 44% (20,909); +240 → 52% (24,563 of 47,287).
- Lead: middle half 121 to 273 days; 99% at least 30 days.

**pl-plan-early-lines-construction** — Same, for works lines and CPV 45.
- Knob: +60 → 20% (3,271); +120 → 34% (5,480); +240 → 43% (6,878 of 16,051).
- Lead: middle half 92 to 174 days.

**pl-plan-lines-all** — If a below-threshold line appears in a Polish buyer's procurement plan, expect a BZP contract notice quoting that plan number and position within 180 days of the day the line first appeared.
- Knob: 90 d → 36% (47,465); 180 d → 46% (61,191); 365 d → 60% (75,215 of 126,122).
- 22% of hits come inside 7 days.

**pl-plan-lines-construction** — Same, for works lines 1.1.x and CPV 45.
- Knob: 90 d → 38% (17,651); 180 d → 51% (23,218); 365 d → 59% (25,861 of 43,852).

**pl-plan-lines-medlab** — Same, for medical or laboratory supplies lines and CPV 33 or 38.
- Knob: 90 d → 34% (2,369); 180 d → 45% (3,069); 365 d → 58% (3,745 of 6,510).

**pl-plan-reliable-buyer-lines (second supplier rule)** — If a below-threshold line is in the first version of a Polish buyer's 2026 plan and the buyer tendered at least 60% of the first-version lines of its 2025 plan, expect a BZP contract notice quoting that plan number and position within 240 days of the plan's publication.
- Knob (buyer's 2025 record): 80%+ → 66% (1,209 of 1,821); 60%+ → 60% (5,370 of 8,912); 40%+ → 54% (11,410 of 21,181).
- All first-version 2026 lines without the filter: 47.4% (18,052 of 38,067).
- The record is known before the 2026 plan exists, so this is a true out-of-time test.

**pl-plan-eu-lines-ted** — If an above-threshold line (2.x.x) appears in a Polish buyer's procurement plan, expect a TED contract notice from the same buyer whose text holds the line's three rarest object words within 365 days of the day the line first appeared.
- Knob: 120 d → 33% (10,094 of 30,860); 365 d → 51% (14,713); 540 d → 52% (11,235 of 21,766).
- Matched organisations without the signal: 2.4%.
- This is NOT an identifier link (see section 7).

### 5. Sector tables

Sectors here come from the words of the plan line. A hit is any notice quoting the line. Rates differ slightly from the cards, which also require the CPV on the notice.

**First-version lines, 240 days from plan publication (2025 plans):**

| Sector | Signals | Tender within 240 d | Lead p25 / median / p75 | 30+ days |
|---|---|---|---|---|
| ALL | 81,949 | 45.0% (36,894) | 35 / 84 / 150 | 77.9% |
| construction | 27,027 | 51.3% (13,865) | 41 / 88 / 146 | 80.9% |
| design | 3,644 | 43.6% (1,588) | 29 / 66 / 126 | 74.7% |
| medical | 4,120 | 45.3% (1,867) | 35 / 84 / 154 | 77.3% |
| lab | 1,161 | 44.0% (511) | 29 / 79 / 146 | 74.6% |
| IT | 4,377 | 41.6% (1,822) | 46 / 96 / 159 | 83.4% |
| transport | 4,456 | 53.9% (2,400) | 35 / 118 / 175 | 77.2% |
| energy | 3,373 | 31.3% (1,057) | 25 / 97 / 181 | 73.3% |
| other | 33,791 | 40.8% (13,784) | 30 / 79 / 146 | 75.1% |

**Every line, 180 days from first appearance (2025 plans):**

| Sector | Signals | Tender within 180 d | Lead p25 / median / p75 | 30+ days |
|---|---|---|---|---|
| ALL | 134,190 | 44.3% (59,016 of 133,100) | 7 / 32 / 86 | 51.4% |
| construction | 46,233 | 49.4% (22,628 of 45,850) | 8 / 36 / 91 | 53.9% |
| design | 6,512 | 46.5% | 8 / 32 / 75 | 51.5% |
| medical | 6,586 | 42.8% | 7 / 29 / 86 | 49.8% |
| lab | 1,921 | 44.6% | 7 / 30 / 85 | 50.1% |
| IT | 7,125 | 41.7% | 9 / 38 / 94 | 54.8% |
| transport | 8,090 | 47.7% | 5 / 21 / 86 | 44.1% |
| energy | 5,239 | 31.2% | 4 / 18 / 71 | 40.9% |
| other | 52,484 | 41.0% | 7 / 31 / 83 | 50.6% |

**Lines public 30+ days before planned start, window to planned start +120 days:**

| Sector | Signals | Tender in window | Lead p25 / median / p75 |
|---|---|---|---|
| ALL | 48,494 | 43.1% (20,643 of 47,919) | 122 / 180 / 273 |
| construction | 16,361 | 33.2% (5,405 of 16,283) | 92 / 135 / 174 |
| design | 1,569 | 22.7% | 83 / 129 / 173 |
| medical | 2,472 | 44.0% | 128 / 181 / 259 |
| lab | 601 | 39.3% | 110 / 161 / 229 |
| IT | 2,248 | 27.8% | 105 / 151 / 224 |
| transport | 2,887 | 66.6% | 152 / 188 / 288 |
| energy | 2,501 | 51.0% | 195 / 263 / 305 |
| other | 19,855 | 50.3% | 139 / 238 / 293 |

**Reliable-buyer rule, 2026 first-version lines, 240 days:**

| Sector | All lines | Buyer record 60%+ | Buyer record 80%+ | Lead (60%+) |
|---|---|---|---|---|
| ALL | 47.4% (18,052 of 38,067) | 60.1% (5,356 of 8,912) | 66.2% (1,206 of 1,821) | 39 / 83 / 148 |
| construction | 54.7% | 65.3% (2,604 of 3,987) | 68.1% (563 of 827) | 42 / 82 / 139 |
| medical | 47.1% | 62.3% (208 of 334) | 64.6% (31 of 48) | 38 / 104 / 166 |
| lab | 45.1% | 64.9% (61 of 94) | 73.9% (17 of 23) | 32 / 71 / 126 |
| design | 44.0% | 53.9% | 64.4% | 26 / 65 / 133 |
| IT | 43.4% | 54.7% | 53.5% | 32 / 66 / 134 |
| transport | 51.2% | 61.6% | 72.4% | 52 / 141 / 175 |
| energy | 26.9% | 36.5% | 45.8% | 63 / 122 / 175 |
| other | 42.3% | 56.2% | 66.0% | 35 / 77 / 150 |

### 6. The numbers asked for

#### (a) Share of all BZP contract notices quoting a plan line

| Sector (main CPV) | 2025 | 2026 |
|---|---|---|
| ALL | 77.8% (110,855 of 142,424) | 79.3% (92,942 of 117,223) |
| medical (33) | 62.2% | 63.3% |
| lab (38) | 59.4% | 62.5% |
| construction works (45) | 85.4% | 86.8% |
| design (71) | 82.8% | 84.9% |
| IT | 77.8% | 74.7% |
| transport | 74.8% | 74.5% |
| energy | 76.6% | 75.0% |
| other | 75.3% | 76.3% |

- By order type: works 86.1%, services 78.2%, supplies 71.9%.
- 2025 notices quote 2025 plans 105,013 times and 2024 plans 5,588 times.
- 4,262 notices quote more than one position.

**Visible in a plan line before the notice, as a share of ALL notices:**

| Sector | 2025: 1+ day / 30+ days | 2026 (61% of quoting notices linked): 1+ day / 30+ days |
|---|---|---|
| ALL | 68% / 46% | 70% / 48% |
| construction | 74% / 48% | 76% / 52% |
| design | 73% / 49% | 75% / 49% |
| medical | 56% / 39% | 57% / 41% |
| lab | 52% / 31% | 57% / 32% |
| IT | 70% / 50% | 67% / 47% |
| transport | 63% / 38% | 63% / 41% |
| energy | 64% / 40% | 64% / 44% |

#### (b) Lead from the first public appearance of the position to the notice

| Group | Notices | p25 / median / p75 | 30+ days | 0–3 days |
|---|---|---|---|---|
| ALL | 167,497 | 7 / 53 / 161 | 59.3% | 20.8% |
| medical | 9,373 | 10 / 73 / 190 | 64.0% | 18.2% |
| lab | 1,970 | 6 / 33 / 116 | 52.2% | 21.0% |
| construction | 57,725 | 6 / 47 / 131 | 57.5% | 22.0% |
| design | 12,005 | 8 / 45 / 120 | 58.6% | 19.0% |
| IT | 10,376 | 12 / 67 / 176 | 64.0% | 17.3% |
| transport | 9,750 | 3 / 34 / 155 | 51.9% | 25.9% |
| energy | 7,642 | 3 / 41 / 226 | 54.0% | 25.3% |
| other | 58,656 | 8 / 64 / 205 | 61.8% | 19.5% |
| line in first version | 94,496 | 50 / 128 / 229 | 82.9% | 5.7% |
| line added in update | 73,001 | 1 / 8 / 36 | 28.8% | 40.3% |
| construction, first version | 30,638 | 49 / 110 / 182 | 83.7% | 4.5% |
| construction, added in update | 27,087 | 0 / 7 / 35 | 27.9% | 41.9% |
| medical, first version | 5,797 | 59 / 142 / 240 | 85.8% | 3.8% |
| lab, first version | 829 | 43 / 114 / 206 | 81.1% | 6.0% |

- 12.4% of linked notices come on the same day as the line or earlier.
- By year: 2025 is 6 / 51 / 163; 2026 (sample) is 7 / 56 / 157.

#### (c) Plan line → tender (2025 plans, 134,190 below-threshold lines)

- A quoting notice comes within 90 / 180 / 365 days for 35.5% / 46.0% / 59.6% of lines.
- 10.6% of lines get their notice on the same day or before. 8.9% are later withdrawn.
- By kind: works 38.3 / 50.6 / 59.0; supplies 37.1 / 46.6 / 61.9; services 31.0 / 40.5 / 58.1.
- Lines planned as direct award: 0.7 / 1.0 / 1.8. They almost never give a notice.
- Lines not quoted within 365 days: another 11.0% were tendered in BZP by the same buyer under matching words without quoting the line. Quoted or word-matched total: 70.6% (construction 70.5%).

**Planned start as anchor:**
- It is readable for 99.6% of lines.
- 71.2% of notices fall inside the planned period, 5.3% before it and 23.5% after its end (median 38 days late).
- The notice comes a median 58 days after the first day of the planned period.

#### (d) Which lines give long lead

| Group | Lines | Tender within 90 / 180 / 365 d | Lead of hits p25 / median / p75 | Same day or before |
|---|---|---|---|---|
| in first version | 81,949 | 24.0% / 38.6% / 58.9% | 48 / 122 / 229 | 2.4% |
| added in update | 52,241 | 53.9% / 57.8% / 60.8% | 3 / 12 / 36 | 23.6% |
| value under PLN 500k | 95,247 | 35.0% / 45.0% / 58.3% | 12 / 54 / 161 | 11.0% |
| PLN 500k–2M | 29,957 | 36.2% / 47.6% / 63.8% | 14 / 65 / 178 | 10.2% |
| PLN 2M–10M | 7,850 | 39.5% / 51.1% / 60.8% | 14 / 52 / 127 | 9.1% |
| PLN 10M+ | 1,136 | 36.4% / 47.4% / 58.2% | 19 / 58 / 135 | 7.7% |
| local government | 71,067 | 37.4% / 47.8% / 61.6% | 11 / 54 / 160 | 12.7% |
| hospital / health | 15,772 | 27.9% / 38.3% / 51.9% | 17 / 76 / 184 | 7.2% |
| university / research | 7,965 | 33.7% / 42.1% / 48.4% | 11 / 39 / 117 | 6.1% |
| central / state | 9,961 | 37.8% / 48.6% / 61.7% | 14 / 50 / 147 | 5.0% |

- First-version lines give months. Lines added in updates give about one to two weeks.
- Bigger lines give a little more lead. Hospitals convert less often but earlier.

### 7. Above-threshold lines and TED

- Polish TED notices almost never quote the plan number: 219 of 61,146 in 2025. So there is no identifier link.
- The link I used: same buyer by national id, plus the line's rarest object words in the TED notice. Buyer-name and town words are left out. This is a word match, and I say so in every bundle.
- Hand check of 30 random matches: 29 clearly the same object, 1 doubtful.
- Under a stricter 60% title-word rule, of 24,775 scoreable 2.x.x lines 47.9% get a TED notice within 365 days. A random other buyer matches 1.9%. The same match in the 365 days before the line is 9.3% (recurring purchases).
- Lead 16 / 69 / 189 days; 65.9% are 30+ days.
- By sector: works 38.0%, medical 55.3%, lab 55.1%.
- First-version lines: 45.2% with lead 40 / 123 / 232. Added in update: 53.5% with lead 6 / 20 / 69.
- Reverse view: of 21,280 Polish TED procedures in 2025 from buyers with a read plan, 56.8% had a matching plan line 1+ day before and 43.9% 30+ days before. Construction 58.4% / 41.0%; medical 56.2% / 46.1%; lab 37.6% / 28.5%.

### 8. What contradicts the earlier claim

- **"80% of CPV 33/38 notices cite a plan."** Measured: medical 62–63%, lab 59–63%. The 78% figure holds only across all sectors.
- **"Version 01 median 38 days."** What matters is the first version that holds the position. All notices: median 53 days. First-version lines: 128 days.
- **"Many buyers add the line 0 to 3 days before the notice."** It is 20.8% of notices. It is concentrated in lines added in updates (40.3%), not first-version lines (5.7%). Only 12.2% of buyers have a median lead of 0–3 days; 63.5% have 30+ days.
- **"Only buyers who publish in January–February give months of lead."** Sharpened: first-version lines give months when the plan is first published January–April or September–December. Plans first published May–August are weak.

| First-version lines, plan first published | Lead p25 / median / p75 | 30+ days |
|---|---|---|
| Jan–Feb | 59 / 137 / 237 | 86.2% |
| Mar–Apr | 32 / 98 / 195 | 75.9% |
| May–Aug | 2 / 29 / 94 | 49.1% |
| Sep–Dec | 16 / 112 / 225 | 70.3% |

### 9. Worked cases (both ends fetched live today, dates read from the saved pages)

**Construction hit (W4PEPL0308, pl-plan-first-lines-construction).**
- Saw: on 2025-01-28 Powiat Łęczyński published plan 2025/BZP 00070959/01/P. Position 1.1.3 is a school sports hall, PLN 4,055,354, planned "I kwartał". https://ezamowienia.gov.pl/mo-board/api/v1/Board/GetNoticeQuery?noticeNumber=2025%2FBZP%2000070959%2F01%2FP
- Predicted: a BZP notice quoting that plan and position by 2025-09-25.
- Happened: notice 2025/BZP 00287841/01 on 2025-06-23, 146 days later. https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08ddb22e-656e-4cb5-e710-760001df1848

**Medical hit (W4PEPL0361, pl-plan-first-lines-medlab).**
- Saw: on 2025-12-30 Szpital Powiatowy im. Prałata J. Glowatzkiego w Strzelcach Opolskich published plan 2025/BZP 00626298/01/P. Position 1.2.2 is two ultrasound devices, PLN 908,000, planned "I kwartał". https://ezamowienia.gov.pl/mo-board/api/v1/Board/GetNoticeQuery?noticeNumber=2025%2FBZP%2000626298%2F01%2FP
- Predicted: a notice by 2026-08-27.
- Happened: notice 2026/BZP 00191130/01 on 2026-04-09, 100 days later. https://ezamowienia.gov.pl/mo-client-board/bzp/notice-details/id/08de9627-ad8f-f2db-5fad-950001196be9

**Construction miss (W4PEPL0342, pl-plan-first-lines-construction).**
- Saw: on 2025-01-17 Gmina Pasym published plan 2025/BZP 00044975/01/P. Position 1.1.5 is thermal modernisation of a health centre, PLN 3,147,967, planned "III kwartał". https://ezamowienia.gov.pl/mo-board/api/v1/Board/GetNoticeQuery?noticeNumber=2025%2FBZP%2000044975%2F01%2FP
- Predicted: a notice by 2025-09-14.
- Happened: no BZP notice quoting this line up to 2026-11-28.

**Extra, TED word match (W4PEPL1010).** Uniwersytecki Szpital Kliniczny im. Jana Mikulicza-Radeckiego, lab reagents line 2.2.118 in plan version 2025/BZP 00078485/13/P on 2025-07-15. TED notice 372210-2026 on 2026-06-01, 321 days later. https://ted.europa.eu/en/notice/-/detail/372210-2026

### 10. What a supplier does with it

- In January and February, read every new plan of the buyers you sell to. Each first-version line has about a 45% chance of a tender within 240 days (construction 52%), with a median 84 days of warning.
- Rank buyers by last year's record. Lines from buyers who delivered 60%+ of last year's plan convert at 60%; from buyers at 80%+, 66%.
- Use the planned quarter as the diary date. The notice usually comes inside the planned period or about 38 days late.
- Watch plan updates daily. A newly added line means a tender in about 1–2 weeks (54% within 90 days).
- Skip direct-award lines. Treat a withdrawn line as cancelled.
- For above-threshold lines, watch TED for the same buyer and object words; about half appear within a year.

**Who else can already see it.** BZP's own search covers plans. Ofertowa.pl, PlatformaOfertowa.pl and Atlas Przetargów say they show procurement plans; Procuro, SellWith and Przetargpilot do tender alerts. These are vendor claims I did not test.

### 11. Evidence bundles

485 bundles, all valid under `validate.py`: 358 hits and 127 misses. Directory: `/bulk3/runs/prompthack-viran/evidence/<signal_id>/<case_id>/`.

| Signal | Hits | Misses |
|---|---|---|
| pl-plan-lines-all | 48 | 16 |
| pl-plan-lines-construction | 31 | 12 |
| pl-plan-lines-medlab | 32 | 12 |
| pl-plan-first-lines | 42 | 14 |
| pl-plan-first-lines-construction | 33 | 12 |
| pl-plan-first-lines-medlab | 32 | 12 |
| pl-plan-early-lines | 40 | 12 |
| pl-plan-early-lines-construction | 31 | 12 |
| pl-plan-reliable-buyer-lines | 33 | 12 |
| pl-plan-eu-lines-ted | 36 | 13 |

- Hits are spread over sectors and over 2025 and 2026 tender years.
- Case ids W4PEPL0001–0469 are identifier cases. W4PEPL1001–1049 are the TED word-match cases.
- `pairs.csv` has 322 rows, identifier pairs only (TED word matches are left out). Median lead 88.5 days; 148 tenders in 2025 and 174 in 2026; 98 medical or lab.

### 12. Dead or blocked

- 2026 plans: only 7,234 of 12,038 read. The rest would need about 20,000 requests at 1 per second.
- 22 plans numbered 2025 cannot be read (a version returns 404).
- TED identifier join: dead. Polish TED notices do not quote the plan.
- The `notice` endpoint rejects `NoticeType=TenderPlanNotice`; plans come only through `Board/Search`.
- No explicit licence text for plan data was found.
- Not written, as instructed: REPORT.md and IDEAS.md.

### 13. Extra ideas (one line each)

- Daily diff of plan updates: a newly added line is a 1–2 week warning with 54% conversion in 90 days.
- Planned-start slip per buyer: score how late each buyer usually is and shift the diary date.
- Withdrawn lines as a negative signal: 8.9% of lines are later marked withdrawn.
- Direct-award lines as a "do not chase" list, or as a lead for subcontracting: 1.8% ever get a notice.
- The 11% tendered without quoting the line: a word match recovers them and lifts the 365-day rate from 59.6% to 70.6%.
- Plans published in December for the next year (558 in 2025) give the earliest view of next year's works.
- Lines carried over from last year's plan: 5,472 notices in 2026 quote a 2025 plan.
- Above-threshold lines of hospitals convert best on TED (medical 55.3%).

### Files written

Work dir `/bulk2/runs/prompthack-viran/work/w4-plans-europe/pl/`:
- `pairs.csv`
- `stats.txt`, `stats.json`
- `stats_signals.json`
- `stats_buyer_habit.json`
- `stats_cards.json`, `stats_cards.csv`
- `data/` — plans, lines, links and tables: `sector_tables.txt`, `ted_join.txt`, `hidden_hits.txt`, `buyer_habit.txt`, `habit_sectors.txt`
- `scripts/`

Elsewhere:
- Signal files: `/home/ubuntu/work/prompthack-viran/hackathon/lab/signals/w4/pl-plan-*.json` (10 files)
- Tender corpus: `/home/ubuntu/work/prompthack-viran/hackathon/lab/corpus_extra/w4pe-pl-bzp-notices.jsonl`
- Cards: `/home/ubuntu/work/prompthack-viran/hackathon/lab/cards/w4/pl-plan-*.md` and `.json`
- Evidence: `/bulk3/runs/prompthack-viran/evidence/pl-plan-*/`


## Poland: hand check of the PROVEN cards (sub-report pl)

### Hand check of PROVEN cards

Five identifier cards hold. The word-join card `pl-plan-eu-lines-ted` does not hold as scored, so I wrote a caveat showing it as PARTIAL. No card was edited or re-scored.

| signal id | hits read | same purchase | wrong | (a) result | (b) result | caveat file or "holds" |
|---|---|---|---|---|---|---|
| `pl-plan-first-lines` | 22 | 22 | 0 | No early rows; nothing stretches the baseline. | First-sighting rule. The code baseline is empty by construction. | holds |
| `pl-plan-first-lines-construction` | 22 | 22 | 0 | Same file, same result. | Same as above. | holds |
| `pl-plan-first-lines-medlab` | 22 | 22 | 0 | Same file, same result. | Same as above. | holds, with a note on bucket lines |
| `pl-plan-early-lines` | 22 | 22 | 0 | Same file, same result. | Same as above. | holds |
| `pl-plan-early-lines-construction` | 22 | 22 | 0 | Same file, same result. | Same as above. | holds |
| `pl-plan-eu-lines-ted` | 30 | 24 | 2, plus 4 generic lines | Uses the main TED corpus from 2021; no file of mine sets its baseline. | First-sighting rule, but the baseline is not empty. | `hackathon/wave4/caveats/pl-plan-eu-lines-ted.json`, show as PARTIAL |

**Identifier join (five cards)**
- **Both ends:** in all 110 hits read, the notice prints the plan number in field 2.9 and the position with the plan line's text in field 2.10, and the plan came before the notice.
- **Bundles:** 321 of the 322 identifier hit bundles repeat the plan line's text in the notice. I read the last one (W4PEPL0283) and it is the same purchase; the plan line was reworded in a later version.
- **Reuse of the identifier:** 78% to 87% of hit positions are quoted by one procedure and 10% to 14% by two, mostly a re-tender. Five or more procedures quote 0.4% to 2.2% of them.
- **Bucket lines in medlab:** 2 of the 22 read are category lines of one hospital, each quoted by 11 to 12 procedures. The notice still fits the line, so I counted them as the same purchase.
- **Signal not before the first tender:** about 1% of first-lines card hits are re-tenders of a purchase first tendered on the plan's own day: 361 of 37,255 in my rebuild of the card's hit list. For the other cards it is 78, 21, 5 and 0.

**Check (a)**
- `w4pe-pl-bzp-notices.jsonl` has 259,647 rows over 23 months, January 2025 to November 2026, with 6,142 to 16,006 rows a month.
- Events for the first-lines cards run through 2025. Events for the early-lines cards run to November and August 2026.

**Check (b)**
- **Identifier cards:** a notice cannot quote a plan number that does not exist yet, so the "code before the signal" test passes by construction. At organisation level the lift is only 1.01 to 1.03, because these buyers tender anyway. What the cards show is the counted share of named plan lines that reach a notice (34% to 52%) and the lead (84 to 180 days), not a lift.
- **TED card:** the same buyers match 28.7% in the same window before the signal and 23% on random days, against 51% after. The lift is 2.21 over random days and about 1.79 over the window before.

**TED word join**
- **Wrong (2):** a military logistics base's plan line for repair of catering vehicles matched a tender for repair of water tanks. For the environment inspectorate the first match was an equipment-service tender; the right analyser tender came later inside the window.
- **Generic (4):** lines such as "drugs", "medical equipment", a project name and "electricity" match up to 33 notices and cannot be tied to one tender.
- **Effect on the card:** the 51% (14,713 of 28,642) is an upper bound, about 41% if only the 24 of 30 count. 2,046 hits (14%) come within 7 days.
- **First 20 of the draw:** 17 same, 2 wrong, 1 generic.

### Bundle cases removed

The five folders were moved out of the evidence tree to `/bulk2/runs/prompthack-viran/work/w4-plans-europe/pl/data/removed_bundles/`.

- **W4PEPL1032** (`pl-plan-eu-lines-ted`): wrong. The plan line is waste collection for Wrocław "Sektor 5"; the TED notice is "Sektor 1".
- **W4PEPL1015** (`pl-plan-eu-lines-ted`): likely a different purchase. The plan line is collection and transport of municipal waste; the TED notice is treatment of waste.
- **W4PEPL0284** (`pl-plan-first-lines`): the signal was not before the first tender. The first notice came out on the plan's own day; the bundle showed a re-tender 16 days later.
- **W4PEPL0279** (`pl-plan-first-lines`): bucket line ("study trips") quoted by 8 different procedures.
- **W4PEPL0003** (`pl-plan-lines-all`, a PARTIAL card): bucket line ("property valuations") quoted by 5 different procedures.

One label was fixed rather than removed: W4PEPL1027 is the same purchase (cars for the sea rescue service) but was tagged "medical"; it is now "transport".

After removal there are 480 valid bundles (353 hits, 127 misses), and `pairs.csv` has 319 rows, down from 322. The two TED cases were never in `pairs.csv`. `stats_cards.json` and `stats_cards.csv` are refreshed, and no background job is running.


## Central and Eastern Europe: Serbia, Croatia, Ukraine, Hungary, Romania (sub-report east)

All five measurable countries are scored, with cards, pairs and evidence bundles in place; Serbia is the strongest result of the lane and Romania is only partial because my own crawl got the box blocked. REPORT.md and IDEAS.md were not written (harness refusal, as you ruled), so the full text is below.

### 0. Overview

| Country | Main signal | Verdict (card) | Signals scored | Tender followed | Baseline | Median lead | Tenders that were in a plan first | Construction row |
|---|---|---|---|---|---|---|---|---|
| Serbia | `rs-plan-lines` | PROVEN | 51,519 | 69% (35,346) | matched organisations 8.1%; same organisations on random days 71% | 67 days | 99.65% of 45,268 public-call procedures in 2025 | PROVEN, 61% (3,170 of 5,157), lead 38 |
| Croatia | `hr-plan-lines` | PROVEN | 2,376 | 49% (1,161) | matched organisations 28%; random days 57% | 64 days | 76% to 80% of 19,179 public-call tenders in 2025 | PROVEN, 44% (276 of 627), lead 52 |
| Hungary | `hu-plan-lines` | PROVEN | 2,582 | 19% (488) | random days 2.1% (lift 8.98) | 126 days | 50% of 847 calls of the sample buyers in 2025 | PARTIAL, 11% (47 of 430), lead 119 |
| Ukraine | `ua-plan-ahead30` | PROVEN | 324 | 69% (223) | matched organisations 1.9% | 111 days | 7.0% of 5,708 tenders; 0.7% with 30+ days | PROVEN, 65% (22 of 34), lead 161 |
| Ukraine | `ua-plan-competitive` (plain rule) | DEAD | 9,293 | 10% (929) | n/a | 6 days | 89% of plans are not ahead of their tender | n/a |
| Romania | `ro-plan-lines` | PARTIAL | 256 | 16% (41) | matched organisations 18% | 22 days | 17% of 248 notices (48% with the looser join) | PARTIAL, 17% (15 of 86), lead 27 |
| Bulgaria, Slovenia, Slovakia | none | not measurable | | | | | | |

- **Bundles:** 366 evidence bundles, all valid: 239 hits and 127 misses.
- **Pairs:** 239 pairs passing the strict test (RS 80, HR 44, UA 43, HU 37, RO 35).
- **Cards:** 29 cards.
- **Organisation-level baselines:** for the exact-identifier signals (Serbia, Croatia, Ukraine) the "same organisations on random days" baseline is high because these buyers tender all the time. The bench passes them on the identifier test: the code is almost never in a tender before the signal.

### 1. Serbia (not in the first list of measurable countries; the strongest result)

**Verdict: PROVEN** for `rs-plan-lines` and all seven sector and year files.

**Where public.**
- Portal javnih nabavki, https://jnportal.ujn.gov.rs.
- Plans: https://jnportal.ujn.gov.rs/planovi-nabavki-svi; one plan at `/plan-eo/<id>`; one procedure at `/tender-eo/<id>`.
- The public grids answer as JSON without login (`api/searchgrid/<Grid>/get`).
- It is the same software as Croatia's EOJN.
- No licence text found on the pages read.
- The law requires the plan and every change on the portal within 10 days of adoption.

**Rule.** If a Serbian buyer's published procurement plan gains or changes a line with a public procedure type, expect that buyer's procedure on the portal linked to that plan line within 365 days.

**Join.** Exact identifier: the procedure row carries the plan line's Id (`PlanItemId`), the portal's own link.

**Signal date.** The publication day of the plan version that added or last changed the line. For lines unchanged since version 1 this is the exact first publication.

**Signals issued.** All of them, whole country, plan year 2025:
- 3,950 plans, 54,411 lines.
- 53,066 lines have a public procedure type; these are the signals.
- 1,345 lines planned as negotiated without a call are left out.

**Result at 365 days.**
- 51,519 scoreable, 35,346 followed by the linked tender: 69% (interval 68% to 69%).
- Lead: median 67 days, middle half 18 to 172; 67% of hits have 30+ days.
- Placebo: 25 of 36,386 codes were in a notice on or before the signal day.
- After the cut date (2025-04-01): 70% (10,830 of 15,438); before: 68%.

**Baselines.**
- Matched organisations without the signal: 8.1% (lift 10.7).
- Same organisations on random days: 71% (lift 1.30).

**Knob: how long we wait.**

| Window | Predictions | Came true | Median lead |
|---|---|---|---|
| 180 days | 53,065 | 53% (27,928) | 37 |
| 365 days | 51,519 | 69% (35,346) | 67 |
| 540 days | 40,621 | 68% (27,798) | 98 |

**Sector table (365 days).**

| Sector | Scoreable | Hits | Rate | Lead p25 / median / p75 | Card |
|---|---|---|---|---|---|
| Construction works (45) | 5,157 | 3,170 | 61.5% | 10 / 38 / 108 | PROVEN |
| Design and engineering (71) | 3,276 | 1,791 | 54.7% | 21 / 62 / 153 | PROVEN |
| Medical (33) | 4,923 | 2,914 | 59.2% | 10 / 36 / 105 | PROVEN (medical+lab file: 3,396 of 5,738) |
| Lab (38) | 815 | 482 | 59.1% | 32 / 98 / 232 | in the medical+lab file |
| IT (48, 72, 30) | 4,612 | 3,052 | 66.2% | 34 / 94 / 197 | PROVEN |
| Transport (34, 60) | 3,164 | 2,189 | 69.2% | 14 / 60 / 158 | PROVEN |
| Energy (09, 31, 65) | 5,493 | 4,259 | 77.5% | 12 / 58 / 163 | PROVEN |
| Other | 24,080 | 17,489 | 72.6% | 21 / 79 / 192 | |

- Construction detail: 1,772 hits have 30+ days and 942 have 90+ days. The card counts 52% of the construction tenders in scope as caught.
- Lines unchanged since the first plan version: 34,794 scoreable, 23,495 hits (67.5%), lead 40 / 111 / 220.
- Lines added or changed in a later version: 16,726 scoreable, 11,851 hits (70.9%), lead 6 / 20 / 61. Buyers often amend the plan just before they launch.
- Withdrawn lines: 2,226 scoreable, 0 tenders.
- Tender date against the planned quarter: median 70 days after the quarter's first day; 21,533 of 36,311 fall in the planned quarter.

**Other years.**
- Plan year 2024, own count at 365 days: 36,213 of 53,141 (68.2%), median 61. Construction: 3,341 of 5,627 (59.4%), median 35.
- Plan year 2026, card `rs-plan-lines-2026`, 180-day window: PROVEN, 20,110 of 41,307 (48.7%), median 54. Its knob: 90 days 35.7%, 180 days 48.7%, 270 days 58.1%.
- `rs-plan-lines-2026-construction`: PROVEN, 1,618 of 3,387 (47.8%), median 42, 73% of tenders caught.

**Share of all tenders that were in a plan first.**
- 2025: 45,268 procedures opened with a public call. 45,135 carry a plan line (99.7%). 45,110 (99.65%) have the line last changed before the tender day; 22 on or after.
- Lead from the line's last change: 22 / 84 / 195 days; 32,046 with 30+ days.
- Exact lead for 30,440 unchanged lines: 52 / 133 / 240.
- Other years: 2023 99.5%, 2024 99.6%, 2026 99.6%.
- Construction 2025: 3,648 of 3,664 (99.6%), lead 11 / 44 / 123; exact for 1,538 unchanged lines 43 / 112 / 217.
- Medical 2025: 5,009 of 5,037, median 74. Lab: 751 of 752, median 146.
- The card's own "40% of tenders caught" is lower because it counts every tender of 2.5 years against the lines of one plan year.

**Worked cases** (pages and grids read live on 2026-11-28):
- **Construction, public utility in Kruševac.** Saw: plan version 1 published 2025-01-31 with the line "Радови на партерном уређењу дворишта Управне зграде" (line Id 262995), https://jnportal.ujn.gov.rs/plan-eo/19269. Predicted: an open procedure from this line by 2026-01-31. Happened: public call on 2025-08-30, 211 days later, https://jnportal.ujn.gov.rs/tender-eo/318390.
- **Construction, Belgrade district heating company.** Saw: line Id 280560 (repair of load-bearing structures) in plan version 1, published 2025-03-13, https://jnportal.ujn.gov.rs/plan-eo/20537. Happened: open procedure on 2025-12-30, 292 days later, https://jnportal.ujn.gov.rs/tender-eo/344860.
- **Medical, gynaecology clinic in Belgrade.** Saw: line "Медицинска и лабораторијска опрема" (Id 262238) published 2025-01-30, https://jnportal.ujn.gov.rs/plan-eo/19143. Happened: open procedure on 2025-06-05, 126 days later, https://jnportal.ujn.gov.rs/tender-eo/303129.

**What a supplier does with it.**
- Pull all plan lines once a day; the portal returns up to 50,000 rows a call.
- Filter by CPV and buyer; read the planned quarter and value.
- Watch for lines added in a later version: they are the hot ones, median 20 days to tender.
- Drop withdrawn lines.
- Today's forward list for plan year 2026 holds 15,635 public lines with no procedure yet. Of these, 1,857 are construction works at 556 buyers, 1,567 design, 1,269 medical and 325 lab.

**Who else can see it.** Anyone; no login. I did not check commercial alert services.

### 2. Croatia

**Verdict: PROVEN** for `hr-plan-lines`, `-construction`, `-design` and `-medlab`. `hr-plan-lines-simple` (below-threshold lines) is PARTIAL: 0.6% (100 of 16,428), because simple purchases rarely get a public call.

**Where public.**
- EOJN RH, https://eojn.hr. Plans at https://eojn.hr/procurement-plans-all and `/plan-eo/<id>`; tenders at `/tender-eo/<id>`.
- Public JSON grids, no login.
- The portal blocks the box's datacenter address, so reads went through the home proxy.
- No licence text found.
- The plan and each change must be published within 8 days of adoption.

**Rule.** If a Croatian buyer's published plan gains a line with a public procedure, expect that buyer's tender with the same reference number (evidencijski broj) and plan-line link within 365 days.

**Join.** Exact identifier.

**Signals issued.** A complete sample: 301 buyers, 600 plans of 2024 to 2026 with every version, 24,453 lines.
- 2,994 public-procedure lines are the signals.
- 803 more public lines are run by another buyer and are left out.
- 20,424 are simple purchases.

**Result at 365 days.**
- 2,376 scoreable, 1,161 hits: 49% (interval 47% to 51%).
- Lead: median 64 days, middle half 18 to 168; 67% with 30+ days.
- Placebo: 1 of 1,455.
- After the cut date: 53% (366 of 691); before: 47%.

**Baselines.**
- Matched organisations: 28% (lift 2.66).
- Same organisations on random days: 57% (lift 1.32).

**Knob.**

| Window | Predictions | Came true |
|---|---|---|
| 180 days | 2,921 | 38% (1,102) |
| 365 days | 2,376 | 49% (1,161) |
| 540 days | 2,145 | 47% (1,016) |

**Sector table (sample, 365 days).**

| Sector | Scoreable | Hits | Rate | Median lead |
|---|---|---|---|---|
| Construction | 627 | 276 | 44% | 52 (card: PROVEN, 24% of tenders caught) |
| Design | 170 | 68 | 40% | 59.5 (PROVEN) |
| Medical | 209 | 110 | 52.6% | 65 |
| Lab | 35 | 19 | 54% | 88 |
| IT | 183 | 82 | 44.8% | 87 |
| Transport | 150 | 101 | 67.3% | 69 |
| Energy | 163 | 63 | 38.7% | 110 |
| Other | 839 | 442 | 52.7% | 68 |

- The medical+lab card: PROVEN, 53% (129 of 244), lead 70.
- Lines in the first plan version: 664 of 1,588 (41.8%), median lead 121.
- Lines added later: 497 of 788 (63.1%), median 23.

**Share of all tenders in a plan first (whole country).**
- 2025: 19,179 public-call tenders; 15,323 linked to a plan line (80%); 14,609 (76%) with the line last changed before the tender day.
- Lead: at least 12 / 40 / 120 days (from the last change), at most 81 / 167 / 264 (from the plan's first version).
- Line last changed before the tender day in other years: 2024 71% (11,833 of 16,763); 2026 73% (14,556 of 19,859).

| Sector, 2025 | Tenders | Line surely before | Median lead, lower / upper |
|---|---|---|---|
| Construction | 4,438 | 3,547 (80%) | 29 / 155 |
| Medical | 1,883 | 1,462 | 70 / 181 |
| Lab | 310 | 219 | 63 / 186 |
| Design | 1,605 | 1,208 | 42 / 176.5 |
| IT | 1,593 | 1,224 | 65 / 176 |
| Transport | 1,329 | 1,038 | 26 / 157 |
| Energy | 1,090 | 730 | 53.5 / 161 |

- In the exact sample: of 5,990 calls by the sample buyers, 5,328 are linked (89%). Of 1,850 with an exactly dated line, 1,846 were public before the tender (99.8%), lead 21 / 69 / 169.

**Worked cases** (read live 2026-11-28):
- **Construction, Koprivnica-Križevci county.** Saw: plan published 2024-12-20 with line NMV 1/2025 "Radovi rekonstrukcije školskih igrališta", EUR 340,000, https://eojn.hr/plan-eo/5812. Predicted: an open tender by 2025-12-20. Happened: notice 2025/S F02-0004977 on 2025-04-29, 130 days later, https://eojn.hr/tender-eo/45200.
- **Construction, county health centre.** Saw: line 49-MV/2024 (demolition and new dental and radiology building in Križevci) published 2023-12-28, https://eojn.hr/plan-eo/731. Happened: tender on 2024-04-26, 120 days later, https://eojn.hr/tender-eo/7646.
- **Medical, orthopaedic clinic in Lovran.** Saw: line E-MV-5/25 "Artroskopski stup - 1 kom", EUR 43,500, published 2025-01-14, https://eojn.hr/plan-eo/7262. Happened: tender on 2025-06-11, 148 days later, https://eojn.hr/tender-eo/49184.

**Supplier use.** A daily diff of plan lines by CPV; the reference number in the line is the tender's number, so the match is certain.

**Who else.** Anyone, no login.

### 3. Ukraine

**Verdicts.**
- `ua-plan-competitive` (any competitive plan): DEAD.
- `ua-plan-ahead30` (plan published 30+ days before its planned start month): PROVEN.
- `ua-plan-ahead30-construction`: PROVEN.
- `ua-plan-ahead-open`: PROVEN.
- `ua-plan-ahead` (all gaps in one file): PARTIAL.
- `ua-plan-ahead30-medlab`, `ua-plan-ahead-construction`, `ua-plan-ahead-medlab`: PARTIAL (too few signals or too many not ahead).

**Where public.**
- Prozorro, https://prozorro.gov.ua/plan/<id> and https://prozorro.gov.ua/tender/<id>.
- Public API at https://public-api.prozorro.gov.ua/api/2.5/plans and `/tenders`.
- The licence was not confirmed.
- Plans and changes are due within 5 working days of approval.

**Join.** Exact identifier: the tender lists the plan id and the plan carries the tender id.

**Complete sample.** Every competitive plan created on 4 seeded days: 9,293 plans.

**The plain rule is dead.**
- 86% of plans are published on the same day as their tender; the median gap is 16 minutes.
- Card: 10% hit (929 of 9,293), 89% not ahead, median lead 6 days.

**The rule that works.** If a plan is published at least 30 days before the first day of its planned start month, expect the tender that cites it within 365 days.
- 324 signals, 223 hits: 69% (interval 64% to 74%).
- Lead: median 111 days, middle half 76.5 to 172.5.
- Placebo: 0 of 224.
- Matched-organisation baseline: 1.9%.

**Knob: the gap between publication and planned start.**

| Setting | Predictions | Came true | Median lead |
|---|---|---|---|
| Cautious, 60+ days | 270 | 67% (182) | 144 |
| Balanced, 30+ days | 324 | 69% (223) | 111 |
| Wide, 1+ days | 626 | 68% (427) | 41 |

- The wide setting is where same-day pairs leak in: 62 of 490.
- Open procedure above the threshold only: 85% (205 of 240), lead 111.

**Sector table (all 626 plans with a future start month).**

| Sector | Plans | Later-day hits | Median lead |
|---|---|---|---|
| Construction | 63 | 35 (56%) | 78 (30+ day card: 22 of 34, 65%, lead 161) |
| Design | 12 | 9 | 77 |
| Medical | 46 | 33 (72%) | 20 |
| Lab | 13 | 8 | 90 |
| IT | 70 | 56 (80%) | 20 |
| Transport | 26 | 17 | 47 |
| Energy | 84 | 53 (63%) | 55 |
| Other | 312 | 216 (69%) | 34 |

**Share of all tenders in a plan first.**
- 5,708 tenders created on 4 seeded days: 4,895 cite a plan; 400 (7.0%) cite a plan from an earlier day; 39 (0.7%) had 30+ days.
- Construction: 34 of 359 (9.5%) on an earlier day, 8 with 30+ days.
- Medical: 38 of 885, 2 with 30+ days. Lab: 10 of 94, none with 30+ days.

**Worked cases** (API read live 2026-11-28):
- **Construction, Zhytomyr regional power distribution company.** Saw: plan published 2025-10-31, CPV 45317000-2 (reconstruction of a distribution point in Zhytomyr), UAH 9.46 million, planned start 2026-04, https://prozorro.gov.ua/plan/UA-P-2025-10-31-012637-a. Predicted: an open tender by 2026-10-31. Happened: tender created 2026-04-10, 161 days later, https://prozorro.gov.ua/tender/UA-2026-04-10-005603-a.
- **IT, Ministry of Economy.** Saw: plan published 2025-01-23, planned start 2025-06, https://prozorro.gov.ua/plan/UA-P-2025-01-23-014817-a. Happened: tender on 2025-07-24, 182 days later, https://prozorro.gov.ua/tender/UA-2025-07-24-004706-a.

**Supplier use.** Ignore plans whose start month is the current month. Keep only plans published a month or more ahead; that is about 3% of competitive plans, and two in three of them become a tender about four months later.

**Who else.** Anyone; the API is open.

### 4. Hungary

**Verdicts.** `hu-plan-lines`: PROVEN. `hu-plan-lines-construction`: PARTIAL (the lower end of the hit-rate interval is 8.3%, below the 10% bar).

**Where public.**
- EKR, plan search at https://ekr.gov.hu/portal/kozbeszerzes/terv-kereses.
- Public API: `https://ekr.gov.hu/api/publikus/kozbeszerzesi-tervek` (list, versions per buyer and year, PDF export per version) and `https://ekr.gov.hu/api/publikus/kozbeszerzesi-hirdetmenyek` (notices).
- No licence text found.

**Join.** Hungarian plans carry no identifier and no CPV. The join is same buyer plus key words of the title, so this is a fuzzy join. Some matches on the card are loose.

**Rule.** If a Hungarian buyer's annual plan in EKR gains a line whose procedure type starts with a published notice, expect a call notice of the same buyer whose title shares the line's key words within 365 days.

**Complete sample.** 400 seeded buyers of the 2,794 with a 2025 plan; 654 published versions; 4,498 distinct lines.
- 2,662 notice-class lines are the signals.
- 1,584 are framework call-offs and 244 need no notice.

**Result at 365 days.**
- 2,582 scoreable, 488 hits: 19% (interval 17% to 20%).
- Lead: median 126 days, middle half 53.5 to 234; 85% with 30+ days.
- 0% not ahead.
- After the cut date: 21% (98 of 472); before: 18%.

**Baselines.**
- Same organisations on random days: 2.1% (lift 8.98).
- Same organisations, same span just before the signal: 8.0%.
- Matched organisations: 0%.

**Knob.**

| Window | Predictions | Came true | Tenders caught |
|---|---|---|---|
| 180 days | 2,605 | 12% (316) | 19% |
| 365 days | 2,582 | 19% (488) | 30% |
| 540 days | 2,280 | 22% (501) | 39% |

**Sector table (from title key words; own count, 365 days).**

| Sector | Scoreable | Hits | Rate | Median lead |
|---|---|---|---|---|
| Construction | 432 | 47 | 10.9% | 119 |
| Design | 79 | 10 | 12.7% | 63.5 |
| Medical | 73 | 16 | 21.9% | 80.5 |
| Lab | 33 | 3 | 9% | 93 |
| IT | 103 | 17 | 16.5% | 112 |
| Transport | 209 | 65 | 31.1% | 101 |
| Energy | 101 | 14 | 13.9% | 107 |
| Other | 1,610 | 315 | 19.6% | 136 |

**Share of tenders in a plan first** (sample buyers' call procedures first published in 2025).
- 847 calls; 426 (50.3%) match a plan line that was public before the call; lead 42 / 105 / 200.
- Construction: 37 of 89 (41.6%), median 99.
- Medical: 18 of 33. Transport: 51 of 89.
- Only procedures with a published call notice can be seen.

**Worked cases** (PDF and notice read live 2026-11-28):
- **Construction, village of Nézsa.** Saw: plan version 1 published 2025-06-05 with the line "Magtár étterem kivitelezése", open procedure, planned for the second quarter, https://ekr.gov.hu/api/publikus/kozbeszerzesi-tervek/8801697068340/exportalas. Predicted: a call by 2026-06-05. Happened: call notice EKR001005712025/H001 on 2025-10-19, 136 days later, https://ekr.gov.hu/portal/kozbeszerzes/eljarasok/EKR001005712025/reszletek.
- **Medical, Semmelweis University.** Saw: line "Fogászati kezelőegység" first present in plan version 3, published 2025-03-31, https://ekr.gov.hu/api/publikus/kozbeszerzesi-tervek/8801578906932/exportalas. Happened: call on 2025-07-31, 122 days later, https://ekr.gov.hu/portal/kozbeszerzes/eljarasok/EKR001272152025/reszletek.

**Supplier use.** Read new plan versions per buyer, search titles for your product words, and expect a call about four months later in one case in five. For works it is one in nine.

**Who else.** Anyone, no login.

### 5. Romania (partial)

**Verdict: PARTIAL** for `ro-plan-lines`, `-construction`, `-design`, `-medlab` and the looser `ro-plan-lines-cpv`.

**Where public.**
- SEAP, https://www.e-licitatie.ro. Plan page at `/pub/acquisition-plan/view/<id>`; public API under `/api-pub/`.
- Licence not checked.

**Why partial.**
- I ran five parallel streams against SEAP. At about 20:41 UTC it began answering 403 to the box.
- It was still 403 at 21:45, and I did not route around the block.
- Data in hand: 131 of 160 seeded plan chains, notices for 66 buyers, 4 of 6 seeded days.
- The numbers below are a complete sub-sample of 52 buyers.

**Rule.** If a Romanian buyer's annual plan (PAAP) in SEAP gains a line with a published procedure type, expect that buyer's contract notice naming this plan line within 365 days.

**Join.** SEAP's own link: the notice names the plan and the plan line.

**Result.**
- 266 signals, 256 scoreable, 41 hits: 16% (interval 12% to 21%).
- Lead: median 22 days, middle half 6 to 65.
- It fails the bench because 9 of 51 linked lines were already in a notice on or before the signal day.
- Matched organisations: 18%.

**Knob.**

| Window | Predictions | Came true |
|---|---|---|
| 180 days | 265 | 13.6% (36) |
| 365 days | 256 | 16.0% (41) |
| 540 days | 152 | 17.8% (27) |

**Sectors.**

| Sector | Scoreable | Hits | Median lead |
|---|---|---|---|
| Construction | 86 | 15 (17.4%) | 27 |
| Design | 29 | 5 | 6 |
| Medical | 29 | 2 | |
| Lab | 5 | 3 | |
| IT | 13 | 4 | |
| Transport | 17 | 0 | |
| Energy | 9 | 2 | |
| Other | 69 | 10 | |

Direct-purchase lines: 0 of 296.

**Two findings.**
- The plan link in a notice is optional. On 4 random days of 2025 it is filled in for 119 of 682 notices (17.5%); construction 31 of 189.
- For 168 of 266 lines the planned start had already passed when the line was published. Lines published 1 to 29 days before planned start hit 44% (15 of 34), median lead 8 days. Lines published 90+ days ahead hit 0 of 37.

**Looser join** (same buyer plus the same 8-digit CPV; card `ro-plan-lines-cpv`, PARTIAL).
- 117 of 256 (46%), median lead 39.
- No random-day baseline could be computed, and my own check shows repeat purchases match by chance (69 lines have the same kind of match in the 180 days before the signal).

**Share of tenders in a plan first** (sample buyers' 248 notices of 2025).
- 42 (17%) by SEAP's link, lead 6 / 19.5 / 65.
- 120 (48%) by the looser join.
- Construction: 17 of 87 by the link.

**Worked cases.** These were read from the API between 19:57 and 20:43 UTC by the crawl, not re-read at bundle time.
- **Construction, Bacău municipality.** Saw: plan version published 2025-07-01 with a line for site systematisation works at a youth housing project, simplified procedure, https://www.e-licitatie.ro/pub/acquisition-plan/view/100194794. Predicted: a notice naming this line by 2026-07-01. Happened: notice SCN1170410 on 2025-11-24, 146 days later, https://www.e-licitatie.ro/pub/notices/simplified-notice/v2/view/100234160. This buyer republishes its plan as a new plan per revision, so the line may have been public earlier.
- **Energy, Midia Green Energy.** Saw: line for a 2.15 MWh battery store, published 2025-04-07, https://www.e-licitatie.ro/pub/acquisition-plan/view/100190626. Happened: notice CN1086394 on 2025-10-14, 190 days later, https://www.e-licitatie.ro/pub/notices/c-notice/v2/view/100201279.

**Supplier use.** Weak as a lead signal: most lines appear days before the notice. It is useful as a same-week alert and for the value and CPV.

**Who else.** Anyone.

### 6. Countries with nothing to measure

**Bulgaria.**
- The duty is new (Art. 230a of the procurement act).
- The first plan-schedules, for 2027, are due in CAIS EOP by 30 November 2026.
- There is no history to score. `app.eop.bg` reset the connection from the box, the home proxy and headless Chrome today, so I could not read the first ones.

**Slovenia.**
- I found no duty in ZJN-3 to publish an annual plan.
- There is only a yearly list of contracts already awarded.
- So there is no national plan list.

**Slovakia.**
- I found no general duty under Act 343/2015 to publish a plan.
- The procurement office publishes only its own plan; preliminary notices exist.
- So there is no national plan list.

### 7. Ideas

1. Serbia and Croatia run the same portal software, with the same grids and the same plan-line link. Check which other countries use it and reuse the same puller.
2. Withdrawn plan lines are a clean negative signal. In Serbia 2,226 withdrawn lines gave 0 tenders.
3. Lines added in a later plan version are near-term alerts: Serbia median 20 days, Croatia 23. First-version lines give the long lead: Serbia 111, Croatia 121.
4. A daily diff of all plan lines is cheap. Serbia has 341,114 lines and returns up to 50,000 rows a call; past row 50,000 it needs paging by Id.
5. Croatia: 803 of 3,797 public lines in the sample are run by another buyer; they point to the central buyer's tender. Join them to that buyer.
6. Croatia and Serbia both have market-consultation grids on the same portals. Not tested.
7. Ukraine: the only useful filter is the gap between publication and planned start month.
8. Romania: the same gap is a knob. 1 to 29 days ahead gives 44%; 90+ days gives nothing.
9. Hungary: 1,584 of 4,498 plan lines are framework call-offs. They announce mini-competitions that never get a notice.
10. Hungary also has a public list of prior market consultations in EKR. Not tested.
11. Bulgaria: start collecting the 2027 plan-schedules now. The buyer profiles reportedly show them with an Excel export; that comes from a search result, not from a page I opened.
12. Serbia's forward list is live today: 15,635 open lines for 2026, of which 1,857 are construction.

### 8. What contradicts earlier claims

- Croatia was "found, not measured" in `signals/proof/statutory-plans-europe.md`. It is now measured and PROVEN.
- Ukraine plans are mostly same-day paperwork. The plain rule is DEAD; only the 30-day filter is PROVEN.
- One test-buyer plan (EDR 00000000) sits in the Ukraine sample as a miss.
- Hungary has no identifier or CPV in plans. Its PROVEN verdict rests on a word join, and construction is only PARTIAL.
- Serbia was not in the first list of measurable countries and is the best source: national, complete, exact link.
- Romania's own plan link is filled in for about one notice in six. My crawl was cut short by a block I caused.
- Romania's bundles were built from copies fetched earlier the same day, not re-read at bundle time.
- No Finnish (Hilma) dates are used anywhere here.

### 9. Evidence bundles

| Signal | Hits | Misses | Construction hits | Directory |
|---|---|---|---|---|
| `hr-plan-lines` | 44 | 15 | 11 | `/bulk3/runs/prompthack-viran/evidence/hr-plan-lines` |
| `ua-plan-ahead` | 43 | 15 | 10 | `/bulk3/runs/prompthack-viran/evidence/ua-plan-ahead` |
| `hu-plan-lines` | 37 | 28 | 10 | `/bulk3/runs/prompthack-viran/evidence/hu-plan-lines` |
| `rs-plan-lines` | 56 | 30 | 14 | `/bulk3/runs/prompthack-viran/evidence/rs-plan-lines` |
| `rs-plan-lines-2026` | 24 | 9 | 7 | `/bulk3/runs/prompthack-viran/evidence/rs-plan-lines-2026` |
| `ro-plan-lines` | 35 | 30 | 13 | `/bulk3/runs/prompthack-viran/evidence/ro-plan-lines` |

All 366 pass `validate.py`. Every set covers construction, design, medical, lab, IT, energy and other; Romania has no transport hit.

**Best two cases.**
- Serbia, Kruševac utility: plan 2025-01-31 (https://jnportal.ujn.gov.rs/plan-eo/19269) to tender 2025-08-30 (https://jnportal.ujn.gov.rs/tender-eo/318390), 211 days.
- Croatia, Koprivnica-Križevci county: plan 2024-12-20 (https://eojn.hr/plan-eo/5812) to tender 2025-04-29 (https://eojn.hr/tender-eo/45200), 130 days.

### 10. Files written

Everything of mine is under `/bulk2/runs/prompthack-viran/work/w4-plans-europe/east/` unless a full path is given.

- **Pairs:** `pairs.csv` (239 rows).
- **Checkpoint summary:** `out/summary_east.json` (all cards, all country stats, bundle counts).
- **Stats:**
  - `data/hr/national.json`, `out/hr_sample_stats.json`
  - `out/ua_stats.json`
  - `out/hu_stats.json`
  - `out/ro_stats.json`
  - `out/rs_stats.json`, `out/rs_stats_2024.json`, `out/rs_stats_2026.json`, `out/rs_open_2026.json`
- **Scripts:** `scripts/`; raw data: `data/`.
- **Signal files** in `/home/ubuntu/work/prompthack-viran/hackathon/lab/signals/w4/`:
  - `hr-plan-lines`, `-construction`, `-design`, `-medlab`, `-simple`
  - `ua-plan-competitive`, `ua-plan-ahead`, `ua-plan-ahead-open`, `-construction`, `-medlab`, `ua-plan-ahead30`, `-construction`, `-medlab`
  - `hu-plan-lines`, `-construction`
  - `rs-plan-lines`, `-construction`, `-design`, `-medlab`, `-it`, `-transport`, `-energy`, `rs-plan-lines-2026`, `-2026-construction`
  - `ro-plan-lines`, `-construction`, `-design`, `-medlab`, `-cpv`
- **Tender lists** in `/home/ubuntu/work/prompthack-viran/hackathon/lab/corpus_extra/`:
  - `w4pe-hr-eojn-tenders.jsonl`
  - `w4pe-ua-prozorro-tenders.jsonl`
  - `w4pe-hu-ekr-calls.jsonl`
  - `w4pe-rs-portal-tenders.jsonl`
  - `w4pe-ro-seap-notices.jsonl`
- **Cards:** `/home/ubuntu/work/prompthack-viran/hackathon/lab/cards/w4/` (29 cards, `.md` and `.json`).

Nothing of mine is still running, and I have nothing large in `/tmp` or `~/.cache`.


## Central and Eastern Europe: hand check of the PROVEN cards (sub-report east)

### Hand check of PROVEN cards

Of my 17 PROVEN cards, 15 hold and 2 now carry a caveat file that shows them as PARTIAL. I read 340 random hits (20 per card, 40 for the Hungarian word join) plus 161 bundle hits at both ends. One bundle case was removed.

| signal id | hits read | same purchase | wrong | (a) early rows in tender file | (b) first-sighting rule | result |
|---|---|---|---|---|---|---|
| hu-plan-lines | 40 random (+37 bundle hits) | 31 (bundles 37 of 37) | 6, plus 3 unclear | Applies. The file reaches back to 2018 with 30 to 421 rows a year before 2024, while signals run 2024-12 to 2025-12. The random-day rate of 2.1% and lift of 8.98 are too favourable. | Yes. The fair baseline is the same buyers in the window just before the signal: 8.0% (206 of 2,582), which gives a lift of about 2.4. | caveat written, show as PARTIAL |
| hr-plan-lines | 20 (+44 bundle hits) | 20 (bundles 44 of 44) | 0 | 51 of 62,712 rows fall in 2023-09 to 2023-12, the rest are even from 2024. No effect: the verdict does not rest on the random-day lift (1.32). | Yes. The "code not in tenders before the signal" check is true by construction. | holds |
| hr-plan-lines-construction | 20 | 20 | 0 | as above | as above | holds |
| hr-plan-lines-design | 20 | 20 | 0 | as above | as above | holds |
| hr-plan-lines-medlab | 20 | 20 | 0 | as above | as above | holds |
| ua-plan-ahead30 | 20 | 20 | 0 | None: 716,174 rows, even over 2025 to 2026. | Yes, and the card has no random-day baseline at all. | holds |
| ua-plan-ahead-open | 20 | 20 | 0 | none | as above; 30 of 390 codes (7.7%) were in a tender on or before the signal, limit 10% | holds |
| ua-plan-ahead30-construction | 20 of 22 | 20 | 0 | none | as above | caveat written, show as PARTIAL |
| rs-plan-lines | 20 (+56 bundle hits) | 20 (bundles 55 of 56) | 0 random, 1 loose bundle | None: 117,748 rows, even from 2024-06-01. | Yes, true by construction. Buyer-level lift over random days is only 1.30 over a 71% baseline. | holds |
| rs-plan-lines-construction | 20 | 20 | 0 | none | as above | holds |
| rs-plan-lines-design | 20 | 20 | 0 | none | as above | holds |
| rs-plan-lines-medlab | 20 | 20 | 0 | none | as above | holds |
| rs-plan-lines-it | 20 | 20 | 0 | none | as above | holds |
| rs-plan-lines-transport | 20 | 20 | 0 | none | as above | holds |
| rs-plan-lines-energy | 20 | 20 | 0 | none | as above | holds |
| rs-plan-lines-2026 | 20 (+24 bundle hits) | 20 (bundles 24 of 24) | 0 | none | as above | holds |
| rs-plan-lines-2026-construction | 20 | 20 | 0 | none | as above | holds |

#### The two cards that do not hold

- **hu-plan-lines:** the join is same buyer plus title words, with no identifier.
  - The 6 wrong hits are a different purchase of the same buyer, for example washer construction matched to washer maintenance, and Scania parts matched to Scania repair.
  - Three more hits are yearly routines whose title recurs every year.
  - The signal was public before the tender in all 40.
- **ua-plan-ahead30-construction:** the join itself is exact, but all 22 hits of 34 plans come from 2 buyers (15 and 7) on two publication days. The other 4 buyers' 12 plans had no tender.

#### What "holds" means for the identifier cards

- **Claim that holds:** which plan line gets tendered and how many days later. The placebo check proves the link and the order in time, not news beyond the buyer's routine.
- **Identifier on both ends:**
  - Croatia: the reference number is printed on both ends in 80 of 80, and the tender row lists the plan-line id in 80 of 80.
  - Ukraine: the tender cites the plan id in 60 of 60.
  - Serbia: the tender row carries the plan-line id in 180 of 180.
- **Identifier reuse:**
  - Croatia: 54 of 1,161 hit lines have more than one tender, all repeats of the same purchase.
  - Ukraine: no plan is cited by a second tender.
  - Serbia: 13% of hit lines have two or more tenders (4,651 of 35,346 in 2025; 3,184 of 20,110 in 2026). These are repeats or a broad line split into parts; one hospital line has 13.
- **Serbia, different buyer on the tender:** 235 of 36,276 linked hits in 2025 (0.65%) and 174 of 25,825 in 2026 (0.67%). A central body or city department runs the procedure for another body.

#### Limits to state next to the cards that hold

- **Ukraine concentration:**
  - ua-plan-ahead30: two buyers give 134 of 223 hits (60%), over three publication days; 55 of the 223 hit tenders ended unsuccessful or cancelled.
  - ua-plan-ahead-open: the same two buyers give 134 of 205 hits (65%).
- **Sector labels are CPV divisions, not a hand-checked sector:**
  - Serbia: design 5 of 20 are not design, transport 5 of 20 are spare parts or containers, medlab 2 of 20, IT 2 of 20.
  - Croatia: medlab 3 to 4 of 20 are not medical.
- **Short leads (7 days or less unless stated):**
  - Croatia: main 2 of 20, construction 2 of 20, design 5 of 20 (1 to 3 days), medlab 2 of 20.
  - Serbia: main 4 of 20, energy 8 of 20 at 8 days or less (yearly electricity and fuel routines).

#### Bundle cases removed

- **rs-plan-lines / W4PERS0020:** the plan line is project documents for legalising buildings of one forest unit; the tender under the same plan-line id is project documents for repair of a building at another site.
- It was moved, not deleted, to `/bulk2/runs/prompthack-viran/work/w4-plans-europe/east/out/removed_bundles/rs-plan-lines/W4PERS0020`.
- `pairs.csv` was rebuilt and now has 238 rows (was 239); the case is no longer in it.
- The shared `/bulk3/runs/prompthack-viran/evidence/index.json` (generated 22:17 UTC) still lists the case until the shared indexer runs again; I did not run it.
- No Hungary, Croatia or Ukraine bundle case needed removal.

No card was edited or re-scored.

Files are in `/home/ubuntu/work/prompthack-viran/hackathon/wave4/caveats`:
- hu-plan-lines.json
- ua-plan-ahead30-construction.json


## Western Europe: Italy, Netherlands, France, Spain (sub-report west)

All nine PROVEN cards hold after the hand check, and no caveat file was written. Ten bundle cases were removed as wrong or unconfirmed. No job of mine is still running.

### 1. Headline numbers

| Country / source | Share of tenders that were in a plan first | Days ahead (quartiles) | Supplier's view: plan line seen, tender within 365 days | Card |
|---|---|---|---|---|
| Italy, works programmes (national portal, programme years 2024 and 2025) | 29.6% (8,101 of 27,346) of works lots of EUR 150,000 or more under a non-direct procedure, Jul 2025 to Jun 2026; 51.5% for buyers that have a programme on the portal | 196 / 388 / 605 from the first programme holding the line | 14.2% (5,760 of 40,487) in 2024; 16.3% (5,915 of 36,301) in 2025; lead 78/170/266 and 70.5/157/252 | PROVEN, both years |
| Italy, purchase programmes 2024 | 10.6% (3,814 of 36,105) of competitive lots of EUR 140,000 or more, 2024 H2; a floor, since only 5,576 lots quote a line code | 95 / 187 / 274 | all sectors 9.2% (3,857 of 41,932); laboratory 25.0% (309 of 1,235) | laboratory PROVEN; all sectors PARTIAL |
| Italy, laboratory lines 2025 (defined sample, 179 buyers) | not measured | 50 / 112 / 203 | 21.6% (155 of 718) | PROVEN |
| Netherlands, Rijkswaterstaat purchase plan | 53.5% (54 of 101) of TenderNed contract notices, 21 Mar 2025 to 20 Mar 2026; works 32 of 37 | 84 / 184 / 256 (TenderNed); 82 / 164 / 236 (TED) | 27% (80 of 300) on the card, 25% after the hand check; works 40% (53 of 134), 37% after the hand check | PROVEN, both |
| Netherlands, ProRail calendar | not measurable: 44 of 305 calls carry a project number | 88 median | 9.7% (17 of 175) | PARTIAL |
| France, APProch | 7.9% (677 of 8,587) of BOAMP calls with a PLACE link since 2023; a join floor | 29.5 / 91 / 256 | 1.6% (605 of 36,844); a join floor | PARTIAL |
| Spain, Catalonia 2026 plan | 19.6% (1,333 of 6,806), word match | 53.8 / 109 / 194 | 12% (784 of 6,731) at 270 days | PARTIAL (one list date) |

### 2. Hand check of PROVEN cards

For each card I read 20 hits drawn at random from all its hits (ordered by md5 of code plus signal id). Both ends were read side by side from the downloaded source records. Samples are in `/bulk2/runs/prompthack-viran/work/w4-plans-europe/west/handcheck/<signal_id>.json`.

| Signal id | Hits read | Same purchase | Wrong | (a) date spread | (b) first sighting | Result |
|---|---|---|---|---|---|---|
| it-plan-works-lines-not-yet-tendered | 20 | 20 | 0 | 363 of 40,959 events before Oct 2023 | by construction | holds |
| it-plan-works-lines-2025-not-yet-tendered | 20 | 19 (1 doubtful) | 0 | 471 of 41,152 events before Oct 2024 | by construction | holds |
| it-plan-works-lines-1m | 20 | 20 | 0 | 119 of 12,457 early events | by construction | holds |
| it-plan-works-lines-transport | 20 | 20 | 0 | 114 of 12,799 early events | by construction | holds |
| it-plan-works-lines-schools | 20 | 18 | 1, plus 1 other lot of the same project | 55 of 6,136 early events | by construction | holds, about 14% instead of 16% |
| it-plan-purchase-lines-lab | 20 | 19 | 1 | no early tail | by construction | holds, about 24% instead of 25% |
| it-plan-purchase-lines-lab-2025 | 20 | 19 (1 umbrella line) | 0 | no early tail | by construction | holds (defined sample) |
| nl-plan-rws-inkoopplanning | 20 | 20 | 0 in the sample; 4 of all 80 hits not ahead | three edition dates only | not empty | holds, 25% (76 of 300) |
| nl-plan-rws-inkoopplanning-construction | 20 | 20 | 2 not ahead (3 of all 53) | three edition dates only | not empty | holds, 37% (50 of 134) |

Across the nine cards: 180 hits read, 175 the same purchase, 3 doubtful, 2 with a wrong code on the tender.

**Identifier on both ends.** In every Italian sample case the code is printed on both ends: the line code (CUI) or project code (CUP) in the programme line, and in the register lot. In all 40 Rijkswaterstaat cases the case number is in the TED notice title, with one procedure per number.

**Code reuse.** It does occur:
- A project code can sit on several lots of one project (up to 7 tenders in the samples).
- Buyers sometimes quote a wrong line code on a tender. The two clear errors are Comune di Statte (CIG B3FA442D88, an athletics track quoting the code of a disability-services building) and Politecnico di Milano (CIG B1043DE36A, a network analyser quoting the code of a gas sorption instrument).
- 74 of 5,760 works hits in 2024 and 57 of 5,915 in 2025 are linked only by a project code the buyer added to the plan line in a later version.

**Other notes from the samples.**
- The doubtful 2025 works case is a housing agency (CIG B7ECAF0811): same project code and place, but plan and tender name different funding laws.
- The "schools" category is really social and school buildings: 4 of the 20 are social buildings.
- Two lines under CPV 38 are not instruments (survey software, a hydrogen refuelling station).

**Check (a).**
- The register files I wrote run from 2023-01-01 to 2026-10-31, with 35,000 to 56,000 rows a year and no thin early tail.
- A few early programme versions stretch the event period by 3 months (2024 cards) and 9 months (2025 card), about 1% of events.
- The register file starts 9 and 21 months before the first busy month. This does not move the hit rate, but it makes the cards' "share of tenders caught" (8.1%, 11%, 1.6%) too low; use the fixed-period shares in section 1 instead.
- Rijkswaterstaat events sit on three dates (101 on 8 Dec 2023, 153 on 20 Mar 2025, 95 in Jun and Nov 2025). The three 2024 editions are missing, so real leads may be longer.
- File: `handcheck/check_a_date_spread.json`.

**Check (b).**
- All nine are first-sighting rules: one event per code at the first version or edition that holds it.
- The seven Italian rules require that no lot quoting the code exists on the signal day, so the bench check "code not in tenders before the signal" passes by construction. In 2024, 5,518 of 46,477 first-year works lines were left out for that reason.
- The verdict therefore rests on the exact code, not on a before/after comparison. The organisation-level baselines on the cards (86% to 100%, lift about 1.0) are for reference only.
- What these cards prove is a conversion rate and a lead time: about one first-year works line in seven becomes a competitive tender within a year.
- Rijkswaterstaat has no such precondition: 10 of 80 hits had an earlier planning notice or consultation on TED, and 4 had the contract notice itself out.

**Bundle cases removed (10).** They are kept in `west/removed_bundles/` and taken out of pairs.csv. I found them by reading every hit bundle's plan text against its tender title.

| Case | Signal | Why |
|---|---|---|
| W4PEIT0212 | it-plan-purchase-lines-lab | plan line is pipette tips; the tender quoting the code is an audit service |
| W4PEIT0204 | it-plan-purchase-lines-lab | cryostat line, tender titled vacuum chamber; not confirmed |
| W4PEIT0111 | it-plan-purchase-lines-not-yet-tendered | same pair as W4PEIT0204 |
| W4PEIT0614 | it-plan-works-lines-schools | nursery outdoor areas against a secondary-school energy retrofit |
| W4PEIT0617 | it-plan-works-lines-schools | sports facilities against a framework agreement for other buildings |
| W4PEIT0315 | it-plan-works-lines-2025-not-yet-tendered | one building against a tender titled with the whole village project; not confirmed |
| W4PENL0003 | nl-plan-rws-inkoopplanning | contract notices already on TED on 2023-10-25 and 2023-11-24, before the edition of 2023-12-08 |
| W4PENL0036 | nl-plan-rws-inkoopplanning | contract notice already on TED on 2025-07-03, before the edition of 2025-11-27 |
| W4PENL0118 | nl-plan-rws-inkoopplanning-construction | contract notice already on TED on 2025-02-21, before the edition of 2025-03-20 |
| W4PENL0122 | nl-plan-rws-inkoopplanning-construction | same case number as W4PENL0036 |

One case is kept but should not be used as a showcase: W4PEIT0325 (Azienda USL di Bologna). Its tender is a framework lot covering five project codes, not a dedicated tender.

### 3. Italy, works programmes

**Verdicts (cards).**

| Card | Verdict | Scoreable | Hits | Lead median (middle half) |
|---|---|---|---|---|
| it-plan-works-lines-not-yet-tendered | PROVEN | 40,487 | 14% (5,761); interval 14 to 15% | 170 (78 to 266) |
| it-plan-works-lines-2025-not-yet-tendered | PROVEN | 36,301 | 16% (5,916); interval 16 to 17% | 157 (70.8 to 252) |
| it-plan-works-lines-1m | PROVEN | 12,300 | 14% (1,750) | 181.5 |
| it-plan-works-lines-transport | PROVEN | 12,650 | 15% (1,948) | 173 |
| it-plan-works-lines-schools | PROVEN | 6,070 | 16% (960) | 142.5 |
| it-plan-works-lines-health | PARTIAL | 1,742 | 8.4% (147) | |
| it-plan-works-lines / -2025 (no precondition) | PARTIAL | 45,796 / 41,119 | 14% / 16% | leak: 5,531 of 18,449 and 4,408 of 13,083 codes already on a tender |
| it-plan-works-lines-later-years | PARTIAL | | 1.8% | |

it-plan-works-lines-new is also PARTIAL.

**Where public.**
- Programmes: MIT Servizio Contratti Pubblici, `https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/` (`Lista` and `Xml?id=`), no key. I found no licence statement; publication is required by law.
- Tenders: ANAC register, `https://dettaglio-cig.anticorruzione.it/cig/<CIG>`. The dataset pages say CC BY-SA 4.0; the ANAC site says CC BY 4.0.

**Rule.** If a buyer lists a works project for the first year of its three-year programme and no works lot quoting its codes exists yet, expect a works lot under a non-direct procedure quoting the same line code or project code within 365 days of the programme being visible on the portal.

**Signals issued.**
- 2024: 9,306 dated programme versions of 5,132 buyers, 84,920 line codes; 40,959 events in the PROVEN file.
- 2025: 10,251 versions of 5,351 buyers, 88,964 line codes; 41,152 events.

**Baseline.** There is none at code level by construction. The placebo is 13 of 12,931 codes (2024) and 7 of 11,042 (2025). The organisation-level baseline is 86 to 87%, with lift about 1.0.

**Knob (window in days).**

| Year | 180 | 365 | 540 |
|---|---|---|---|
| 2024 | 7.45% (3,035 of 40,750) | 14.2% (5,760 of 40,487) | 18.5% (7,378 of 39,925) |
| 2025 | 9.6% (3,885 of 40,501) | 16.3% (5,915 of 36,301) | 20.7% (4,956 of 23,971) |

**Out of time.** 2024, cut 2024-06-17: 13% before, 17% after. 2025, cut 2025-05-30: 16% (4,150 of 25,479) before, 16% (1,766 of 10,822) after.

**Sectors (first-year lines, 365 days).**

| Sector | 2024 | 2025 |
|---|---|---|
| Transport | 14.7% (2,076 of 14,143) | 18.3% (2,225 of 12,143) |
| Social infrastructure | 12.6% (2,698 of 21,359) | 14.8% (2,935 of 19,881) |
| Schools | 14.5% (1,025 of 7,079) | 16.8% (1,054 of 6,261) |
| Health buildings | 7.8% (172 of 2,215) | 9.5% (224 of 2,348) |
| Environment | 14.8% | 13.2% |
| Energy | 9.5% (67 of 703) | 10.9% |

**What sharpens it (2024).**
- Design stage 4 or 5 with a project code: 22.3% (1,293 of 5,796), and 26.5% at 540 days.
- Regions 24.4%, universities 21.0%, municipalities 13.1%.
- With a project code 16.65%, without 4.5%.
- New first-year lines 15.5%; second-year lines 5.0%; third-year lines under 1%.

**Share of tenders in a plan first** (works lots of EUR 150,000 or more, non-direct procedure).

| Period | Share | Buyers with a programme on the portal |
|---|---|---|
| 2024 H2 | 24.2% (3,646 of 15,053) | 50.8% |
| 2025 H1 | 27.1% (3,697 of 13,653) | 55.4% |
| 2025 H2 | 31.4% (4,464 of 14,218) | 55.7% |
| Jul 2025 to Jun 2026 | 29.6% (8,101 of 27,346) | 51.5% |

For Jul 2025 to Jun 2026, by procedure and size:
- advertised 31.9%; negotiated without notice 28.2% (4,731 of 16,784);
- EUR 5.38M or more 16.8% (264 of 1,568).

**Worked cases** (both ends fetched live today).
- **Provincia di Brescia, bridge on SP BS 573.** Programme visible 2023-11-10 (`https://www.serviziocontrattipubblici.it/WSConsultProg/rest/Programmi/Xml?id=87989`). Tender CIG B1AD0C91A1 on 2024-05-16, open procedure, EUR 14,063,505 (`https://dettaglio-cig.anticorruzione.it/cig/B1AD0C91A1`). 188 days.
- **Azienda ULSS n. 4 Veneto Orientale, San Donà di Piave hospital seismic and fire works.** Visible 2025-03-26 (`.../Xml?id=112125`). CIG BAE31097DA on 2026-03-19, open, EUR 25,760,575 (`https://dettaglio-cig.anticorruzione.it/cig/BAE31097DA`). 358 days.
- **Comune di Milano, primary school via Vallarsa** (2025 programme). Visible 2024-12-04 (`.../Xml?id=105773`). CIG B7BF97DC3A on 2025-07-24, open, EUR 1,953,984 (`https://dettaglio-cig.anticorruzione.it/cig/B7BF97DC3A`). 232 days.

**Supplier use.**
- Run a daily watcher on `Lista` for new programme versions, keeping first-year lines with a project code at design stage 4 or 5.
- Expect the tender about 5 to 6 months later.
- Ignore the "planned month": the tender comes a median 162 to 217 days after it.
- Negotiated procedures without notice are 28% of the catch, and there the plan line is the only public warning.

**Who else sees it.** Everything is public. The portal offers no join to tenders, and about half of the buyers that tender works are not on it (they file with regional observatories).

### 4. Italy, purchase programmes (goods and services)

**Verdicts.**
- it-plan-purchase-lines-lab: PROVEN. 1,235 scoreable; 25% (310); interval 23 to 28%; lead 118 (55 to 203); placebo 3 of 368.
- it-plan-purchase-lines-lab-2025: PROVEN. 718 scoreable; 22% (155); interval 19 to 25%; lead 112 (50 to 203); 82% at least 30 days ahead; placebo 0 of 180.
- PARTIAL: -not-yet-tendered at 9.3% (3,884 of 41,932), -medlab 9.9%, -it 6.3%, -construction 4.5%, -all.

**Rule.** If a buyer lists a laboratory or measuring instrument purchase (CPV 38) for the first year of its purchase programme and no lot quotes the code yet, expect a competitive goods or services lot quoting the same line code within 365 days.

**Signals issued.**
- 2024: 6,769 programme versions of 4,111 buyers, 63,082 line codes.
- Laboratory file: 1,236 events.
- 2025 sample: 803 events from 507 programme versions of 179 buyers.

**Knob (180 / 365 / 540 days).**
- Laboratory 2024: 18% (218 of 1,236) / 25% / 27% (334 of 1,219).
- Laboratory 2025: 14% (116 of 802) / 22% / 23% (123 of 546).

**Out of time.** 2024, cut 2024-06-24: 23% before, 31% after. 2025, cut 2025-04-15: 20% (105 of 514) before, 25% (50 of 204) after.

**Sectors, 2024, first-year lines not yet tendered, 365 days.**

| Sector | Lines | Hits | Rate | Lead median |
|---|---|---|---|---|
| Medical (33) | 7,630 | 563 | 7.4% | 160 |
| Laboratory (38) | 1,235 | 309 | 25.0% | 118 |
| Construction (45) | 335 | 25 | 7.5% | |
| Design (71) | 3,331 | 134 | 4.0% | 112 |
| IT | 6,714 | 421 | 6.3% | 160 |
| Transport | 1,702 | 174 | 10.2% | 121.5 |
| Energy | 2,570 | 67 | 2.6% | |
| Other | 18,415 | 2,164 | 11.8% | 133 |

**Share of tenders in a plan first** (2024 H2, competitive lots of EUR 140,000 or more).
- Overall: 10.6% (3,814 of 36,105).
- Laboratory 31.4% (197 of 628); IT 17.1%; medical 8.0%.
- Among buyers with a programme: laboratory 50.3%, IT 34.9%, medical 13.6%.
- These are floors, because only 15% of competitive lots quote a line code.

**Worked cases (laboratory).**
- **Università di Verona, LC-MS triple quadrupole.** Visible 2024-12-23 (`.../Xml?id=106775`). CIG B8BA8B1F89 on 2025-10-22, open, EUR 315,000 (`https://dettaglio-cig.anticorruzione.it/cig/B8BA8B1F89`). 303 days.
- **Università di Ferrara, LC-MS triple quadrupole.** Visible 2024-03-07 (`.../Xml?id=94919`). CIG B259BD985B on 2024-07-05, open, EUR 294,000. 120 days.
- **Agenzia delle Dogane e dei Monopoli, LC-MS for the chemical laboratory.** Visible 2024-11-04 (`.../Xml?id=103987`). CIG B7298D6780 on 2025-06-11, open, EUR 250,000. 219 days.

**Supplier use (this is the Viran-relevant result).** One in four to five laboratory lines becomes a competitive tender within a year, at a median of about four months. `it_lab_open_leads.csv` lists 594 laboratory lines of 97 buyers (EUR 445.0M, median EUR 301,150) that are visible, still inside their window, and have no lot yet in the register up to 31 Oct 2026.

**Not done.** National purchase programmes for 2025 were not loaded: the 20:50 crawl rule stopped the download. The 2025 laboratory card is a defined sample of the buyers that had a laboratory line in 2024, not the whole country.

### 5. Netherlands

#### Rijkswaterstaat purchase plan

**Verdicts.**
- nl-plan-rws-inkoopplanning: PROVEN. 349 events, 300 scoreable; 27% (80); interval 22 to 32%; lead 164 (81.8 to 236.2).
- nl-plan-rws-inkoopplanning-construction: PROVEN. 143 events, 134 scoreable; 40% (53); interval 32 to 48%; lead 202 (146 to 264).
- After the hand check these read 25% and 37%.

**Where public.** Spreadsheet per edition on `https://open.rijkswaterstaat.nl/zoeken/?zoeken_term=inkoopplanning`; text CC0. Tenders on TED and TenderNed.

**Rule.** If a purchase appears in the plan with a case number, expect a TED contract notice quoting the same number within 365 days of the edition.

**Knob (180 / 365 / 540 days).**
- All domains: 14% (42) / 27% / 33% (59 of 181).
- Works: 16% / 40% / 46% (44 of 96).

**Out of time.** All domains, cut 2025-06-19: 28% before, 22% after. Works, cut 2025-03-20: 42% before, 34% after.

**By sheet.**

| Sheet | Hits |
|---|---|
| Works | 40% (53 of 134) |
| Supplies and services for infrastructure | 43% (21 of 49) |
| IT | 7% (2 of 30) |
| Framework contracts | 5% (4 of 87) |

**By stated procedure and reliability.**
- EU open 49% (36 of 74); EU restricted 54% (20 of 37).
- "Redelijk zeker" 37% (39 of 106); "Onzeker" 14% (7 of 49).

**Share of tenders in a plan first.**
- TenderNed, 21 Mar 2025 to 20 Mar 2026: 53.5% (54 of 101).
- TED notices, same period: 52.5% (96 of 183).
- 9 Dec 2023 to 8 Dec 2024, when only one edition is available: 21.9% (25 of 114).

**Worked cases.**
- **Uiterwaarden Wamel, Dreumel en Heerewaarden, case 31150496.** Edition 2023-12-08 (`https://open.rijkswaterstaat.nl/overige-publicaties/2023/inkoopplanning-rijkswaterstaat-december/`). TED 738817-2024 on 2024-12-04 (`https://ted.europa.eu/en/notice/-/detail/738817-2024`). 362 days.
- **Storm-surge barriers maintenance, case 31177807.** TED 517105-2024 on 2024-08-28. 264 days.

**Supplier use.** Diff each new edition and keep lines with an EU open or restricted procedure. Expect the notice about a quarter later than the planned quarter (median 77.5 days after its start).

**Who else sees it.** It is published for the market, so Dutch contractors know it. The value is for outsiders and for automatic matching by case number.

#### ProRail calendar

PARTIAL: 9.7% (17 of 175), lead 88 days. Only 44 of 305 calls carry a project number, only two archived editions exist, and word matching proved unreliable. No bundles.

#### Belgium

No comparable calendar was found for Infrabel or SOFICO. The Flemish investment lists are untested.

### 6. France (APProch)

**Verdicts.** All PARTIAL.
- fr-plan-approch-projects: 44,346 events, 36,844 scoreable; 1.6% (605); lead 64 (25 to 138).
- -construction: 1.5% (126 of 8,417); lead 48.
- -design: 3.6% (114 of 3,173); lead 59.

**Where public.** `https://projets-achats.marches-publics.gouv.fr` (no licence statement found); BOAMP under Licence Ouverte 2.0.

**Rule.** If a state buyer posts a planned purchase on APProch, expect the BOAMP call for the linked PLACE consultation within 365 days.

**Knob (cautious / balanced / wide).** 1.3% / 1.6% / 2.7%.

**Why PARTIAL.** The join is a floor. Only 6,742 projects carry a PLACE link, and only BOAMP notices with a PLACE deep link can be dated.

**What does hold.** The planned publication date is accurate: for 868 dated pairs the actual date is −1 / +2 / +9 days from the plan, and 750 are within 30 days.

**Tender side.** 7.9% (677 of 8,587), lead 29.5 / 91 / 256. No CPV on those rows, so no sector split.

**Sectors (hits of projects).** Medical 5 of 146; laboratory 6 of 186; IT 62 of 1,679; transport 25 of 753.

**Worked case.** Project 30024, A14 tunnel fire network: posted 2022-11-10 (`https://projets-achats.marches-publics.gouv.fr/project/30024`); BOAMP 23-38488 on 2023-03-24 (`https://www.boamp.fr/pages/avis/?q=idweb:23-38488`). 134 days.

**Who else sees it.** It is a state portal built for suppliers.

### 7. Spain

**Catalonia verdicts.** All PARTIAL.
- es-plan-cat-programada-2026: 7,676 lines; 15.2% (1,168) at 270 days; leak 945 of 1,754.
- -no-earlier-tender: 6,731 events; 12% (784); interval 11 to 12%; lead 109 (53.8 to 194.2); placebo 0 of 809. It fails only the out-of-time check, because there is one list date (2026-02-20).

**Where public.** Socrata datasets `u9d7-egbx` (plan) and `ybgg-dgi6` (tenders); "See Terms of Use".

**Join.** Same body plus contract words. This is a stated word match, not an identifier.

**Knob (90 / 270 / 280 days).** 4.9% (332) / 12% / 12% (809).

**Sectors (no earlier match, 270 days).**

| Sector | Rate |
|---|---|
| Medical | 8.1% |
| Laboratory | 14.9% |
| Construction | 13.7% (112 of 820) |
| Design | 18.4% |
| IT | 7.0% |
| Transport | 8.5% |
| Energy | 8.5% |
| Other | 13.1% |

**Tender side.** 19.6% (1,333 of 6,806).

**Worked case.** Ens d'Abastament d'Aigua Ter-Llobregat: plan row 2026-02-20; PSCP 2026-0091-OOB on 2026-04-10 (`https://contractaciopublica.cat/ca/detall-publicacio/4ed9bfe9-5c85-4af2-a167-506cbd1552c2/300845634`). 49 days.

**Madrid: blocked.** The portal answers HTTP 403 to scripts from the box and the home line, and the transparency link is 404. Not tested.

### 8. Portugal, Ireland, Czechia

- **Portugal.** Planning notices on BASE are voluntary (Portaria 318-B/2023), and health-service purchase plans exist for 2025 to 2027 above EUR 750,000. I found no live line-level list. Untested.
- **Ireland.** There is no statutory line-level plan. The construction pipeline spreadsheet under the national development plan is the nearest source. Untested.
- **Czechia.** There is no statutory plan list; the national tool and bulletin publish open data on tenders only. Untested.

### 9. Evidence, pairs, files

**Bundles.** 432 hits and 143 misses, all valid, in `/bulk3/runs/prompthack-viran/evidence/<signal_id>/`.

| Signal | Hits / misses |
|---|---|
| it-plan-works-lines-not-yet-tendered | 38 / 12 |
| it-plan-works-lines-2025-not-yet-tendered | 37 / 12 |
| it-plan-works-lines-1m | 37 / 12 |
| it-plan-works-lines-transport | 32 / 11 |
| it-plan-works-lines-schools | 30 / 11 |
| it-plan-purchase-lines-not-yet-tendered | 40 / 13 |
| it-plan-purchase-lines-lab | 30 / 11 |
| it-plan-purchase-lines-lab-2025 (new) | 34 / 11 |
| nl-plan-rws-inkoopplanning | 38 / 12 |
| nl-plan-rws-inkoopplanning-construction | 34 / 12 |
| fr-plan-approch-projects | 44 / 13 |
| es-plan-cat-programada-2026 | 38 / 13 |

For the Italian bundles, the signal date is the day the portal's listing first showed the programme (saved in `signal.json`); it is not printed on the programme record itself.

**pairs.csv.** 432 rows with the 18 required columns, 378 distinct tenders.
- By country: Italy 278, Netherlands 72, France 44, Spain 38.
- 92 rows are flagged medtech or instrument.
- 394 are identifier joins; the 38 Catalonia rows are a stated word match.
- Lead quartiles: 61 / 160.5 / 237.75.

**Best two cases.**
1. Università di Verona, LC-MS triple quadrupole, 303 days (W4PEIT0723).
2. Azienda ULSS n. 4 Veneto Orientale, hospital works of EUR 25.8M, 358 days (W4PEIT0026).

**Files are in `/bulk2/runs/prompthack-viran/work/w4-plans-europe/west/`:**
- HEADLINES.json
- pairs.csv
- bundles_index.json
- it_lab_open_leads.csv
- it_works_stats_2024.json
- it_works_stats_2025.json
- it_works_tender_side_2024_2025.json
- it_purchase_stats_2024.json
- it_purchase_lab_buyers_2025_2026.json
- nl_rws_stats.json
- nl_prorail_stats.json
- fr_approch_stats.json
- fr_tender_side.json
- es_cat_stats.json
- handcheck/SUMMARY.json

Signal files (27) are in `hackathon/lab/signals/w4/` and cards in `hackathon/lab/cards/w4/`. The corpus_extra files I wrote are `w4pe-it-anac-*.jsonl`, `w4pe-nl-rws-ted.jsonl`, `w4pe-nl-prorail-ted.jsonl`, `w4pe-fr-boamp-place.jsonl` and `w4pe-es-cat-pscp.jsonl`.

### 10. Contradictions of earlier claims

- The earlier card it-cui-programme-lines dated Italian signals by the buyer-declared date. The portal date is a median 26 to 27 days later, and more than 30 days later for 47% of programmes.
- The plain first-year works list leaks: about a quarter to a third of codes are already on a tender on the signal day. Only the "not yet tendered" precondition makes it PROVEN, and that makes the bench placebo pass by construction.
- A supplier can only check that precondition with the register's publication lag (my estimate, not measured: up to about a month).
- Line codes and project codes are not always one purchase: several lots per project code, wrong codes on tenders, and umbrella lines.
- The cards' "share of tenders caught" understates, because the register file starts before the events.
- For Italian purchases only 15% of competitive lots quote a line code, so shares are floors.
- The APProch hit rate is a join floor, not a real conversion rate.
- The ProRail calendar is barely joinable.

### 11. IDEAS

- Run a daily watcher on the Italian portal's programme list for new first-year lines not yet tendered, filtered to design stage 4 or 5 with a project code.
- Turn `it_lab_open_leads.csv` into a standing CPV-38 lead list from the 2025 and 2026 programmes, and score it as the windows close.
- Use hospital works lines as a cue for later medical equipment purchases under the same project code.
- Use the national project-code register for earlier funding dates than the programme.
- Load the regional observatories for the half of Italian works buyers missing from the national portal.
- Load national purchase programmes for 2025 to turn the laboratory sample into a whole-country card.
- Shift the Italian "planned month" by about six months when forecasting.
- Watch Italian below-threshold and negotiated-without-notice awards, where the plan line is the only public signal.
- Use second-year lines as a long-range pipeline for design firms.
- Diff Rijkswaterstaat editions with procedure and reliability filters (49 to 54% for EU procedures).
- Test Rijkswaterstaat market consultations and planning notices as an earlier signal than the plan.
- Archive ProRail editions from now on and join by the TenderNed reference field.
- Capture PLACE consultation numbers daily to lift the APProch join floor; its planned publication date is accurate to within 30 days for 86% of pairs.
- Archive the Catalonia plan monthly and score the 2027 plan for the missing out-of-time check.
- Try Madrid and the Spanish state platform's planning notices through a browser session.
- Test Portugal's planning notices on BASE and the health-service purchase plans.
- Test Ireland's construction pipeline spreadsheet and the Flemish investment lists.


## Baltics and Nordics: Latvia, Lithuania, Sweden, Norway (sub-report north)

All bench runs are finished and no background job is running. No REPORT.md or IDEAS.md was written. Every bench number below is read from the card file; "own count" means my own script.

### Headline: was the tender in a plan first, and how early

| Country | Share of all tenders that were in a plan first | Days ahead (median, quartiles) |
|---|---|---|
| Latvia (EIS, all tenders) | By the buyer's own link: 12.2% (2023), 12.7% (2024), 13.9% (2025), 14.4% (2026 to date). By link or word match: 31.3%, 39.1%, 42.5%, 44.4% | Link: 61 (19–151). Link or words: 72 to 127 by year |
| Lithuania (TED notices 2023–2024) | 7,761 of 11,668 = 66.5% (word match; own count). Construction 508 of 818 = 62.1% | 50 (15–130). Construction 75 (26–185) |
| Sweden (Trafikverket only, TED) | 20.2% (2023), 34.4% (2024), 27.5% (2025), 38.3% (2026). Works: 35.5%, 57.2%, 46.8%, 66.1% | Signals: 151 (60–210) |
| Norway (Statens vegvesen works, TED) | 9 of 63 works notices (2024 list), 12 of 64 (2025 list) | 148 (103–261) |

### Latvia: lv-plan-eis-line

**Verdict:** PROVEN. The hand check holds.

**Where public:**
- Plan lines: https://www.eis.gov.lv/EKEIS/ProcurementPlan, one page per line at /EKEIS/ProcurementPlan/View/<id>, no login.
- Tenders: the EIS open data on data.gov.lv ("izsludinato-iepirkumu-datu-grupa", CC0).
- My tender list for the bench is `hackathon/lab/corpus_extra/w4pe-lv-eis-tenders.jsonl` (67,662 tenders).

**Rule:** if a Latvian buyer puts a line in its EIS purchase plan, expect the EIS tender that links back to that line within 365 days.

**Join:** exact. The tender page has a field "Iepirkuma plāna ieraksts" with a link to the plan line.

**Results:**
- Signals issued: 37,075 lines (plan years 2023 to 2026), of which 26,397 are old enough to score.
- Followed by the predicted tender: 5,448 = 21% (interval 20–21%).
- Baseline: 0 of 7,595 link codes were in a tender on or before the signal date. Buyer-level lift is 1.03, because these buyers tender all the time; the proof here is the link, not the lift.
- Lead: median 61 days (19–151); 66% are 30 days or more; 769 hits (14%) are inside 7 days.
- Holds after the cut date 2025-01-09: 20% (3,780 of 18,622) before, 21% (1,668 of 7,775) after.
- Weak point: EIS prints no publication date per line. The signal date is estimated from the record-version clock. Without the 769 hits inside 7 days the rate is still 17.7%.
- The 21% is a floor: many buyers buy the planned thing without setting the link.

**Knob (how long we wait):**

| Window | Predictions | Hits | Hit rate | Median lead (own count) | Tenders caught |
|---|---|---|---|---|---|
| 180 days | 35,273 | 5,662 | 16% | 44 | 8.4% |
| 365 days | 26,397 | 5,448 | 21% | 61 (card) | 10% |
| 540 days | 25,196 | 5,194 | 21% | 71 | 11% |

**Sector cards (exact link, all PROVEN):**

| Sector | Scoreable | Hits | Rate | Median lead | Tenders caught |
|---|---|---|---|---|---|
| Construction works (45) | 4,446 | 1,044 | 23% | 41 | 11% |
| Design/engineering (71) | 2,773 | 618 | 22% | 43 | 9.7% |
| Medical + lab (33, 38) | 2,537 | 446 | 18% | 66 | 8.8% |
| IT (48, 72, 30) | 1,914 | 353 | 18% | 88 | 11% |
| Transport (34, 60) | 1,213 | 265 | 22% | 52 | 8.6% |
| Energy (09, 31, 65) | 1,463 | 291 | 20% | 76 | 8.2% |

Own count for the rest: medical alone 332 of 2,144 (15.5%, 76 days); lab alone 117 of 404 (29.0%, 41 days); other 2,461 of 12,184 (20.2%, 71 days).

**Share of all EIS tenders in a plan first, 2025, by sector (own count):**

| Sector | Tenders | By link | By link or words | Median days ahead (link or words) |
|---|---|---|---|---|
| Medical | 948 | 12.9% | 54.5% | 143 |
| Lab | 276 | 19.2% | 45.7% | 102 |
| Construction | 2,606 | 15.8% | 40.2% | 92 |
| Design | 1,362 | 16.2% | 41.0% | 102 |
| IT | 841 | 15.6% | 38.9% | 112 |
| Transport | 782 | 13.9% | 41.3% | 107 |
| Energy | 916 | 10.9% | 43.9% | 182 |
| Other | 7,235 | 12.9% | 42.4% | 140 |

**Worked cases:**
- W4PELV0007: we saw the Latvijas Valsts ceļi plan line "road V1222 Nīca–Otaņķi–Grobiņa, km 2.2–2.53 rebuild", public by 2024-12-06 (estimate), https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/82639. We predicted a linked tender by 2025-12-06. Tender LVC 2025/42/AC came on 2025-04-11, https://www.eis.gov.lv/EKEIS/Supplier/Procurement/143166, 126 days later.
- W4PELV0025: Vidzemes slimnīca, large-joint endoprostheses. Plan line 2023-02-01 (estimate), https://www.eis.gov.lv/EKEIS/ProcurementPlan/View/62242. Tender VS 2024/1/SP on 2024-01-16, https://www.eis.gov.lv/EKEIS/Supplier/Procurement/115345, 349 days later.
- W4PELV0003: Tukuma novads streets. Plan .../ProcurementPlan/View/86658 on 2025-02-12 (estimate); tender .../Supplier/Procurement/151160 on 2025-07-16, 154 days later.

**What a supplier does:** filter new plan lines by CPV and buyer each week, call the buyer before the specification is fixed, and watch that line's page for the linked tender.

**Who else sees it:** anyone, free and without login. No tender-alert service shows these lines as far as I found.

#### Latvia, word join: lv-plan-eis-line-loose-*

**Rule:** same buyer, same CPV at 4 digits, and the three most distinctive title words of the line in the tender, within 365 days. This is not an identifier.

All six sector cards are PROVEN. The all-sector file has no card: the bench ran out of memory on its control step.

| Sector | Hits / scoreable | Rate (interval) | Random days | Lift | Median lead | 180 / 365 / 540 day hit rate | Caught at 180 / 365 / 540 |
|---|---|---|---|---|---|---|---|
| Construction | 1,879 / 4,436 | 42.4% (40.9–43.8) | 13.1% | 3.24 | 48 (15–112) | 34.6 / 42.4 / 44.1% | 27.2 / 34.0 / 36.9% |
| Design | 1,067 / 2,768 | 38.6% (36.8–40.4) | 9.9% | 3.87 | 55 (17–124) | 31.5 / 38.6 / 40.6% | 22.8 / 28.9 / 30.8% |
| Medical + lab | 1,205 / 2,537 | 47.5% (45.6–49.4) | 21.6% | 2.20 | 77 (30–162) | 36.3 / 47.5 / 50.4% | 28.9 / 39.4 / 42.4% |
| IT | 601 / 1,911 | 31.4% (29.4–33.6) | 10.8% | 2.92 | 81 (27–193) | 21.6 / 31.4 / 33.5% | 21.4 / 30.0 / 32.5% |
| Transport | 581 / 1,200 | 48.4% (45.6–51.2) | 18.6% | 2.59 | 64 (20–167) | 36.5 / 48.4 / 51.4% | 24.6 / 33.0 / 35.4% |
| Energy | 773 / 1,450 | 53.3% (50.7–55.9) | 33.3% | 1.60 | 96 (32–197) | 38.0 / 53.3 / 57.4% | 22.9 / 32.4 / 35.4% |

- All six hold after their cut date.
- Checked against the buyers' own links: on 7,428 truly linked pairs the word join finds a tender for 76.7%, and its first pick is the linked tender in 90.1% of those.
- By hand, medical + lab is the weakest: 15 of 20 were the same purchase. The wrong ones were "round 1" versus "round 2" of a repeated purchase, and generic lines such as "Instrumentu iegāde".

### Lithuania: lt-plan-cvpis-line and its parts

**Where public:** https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/List. Each row prints "Paskelbimo data" (publication date). No login. The portal froze on 2024-12-02, so only plan years 2023 and 2024 exist there. Tenders are TED only.

**Rule:** if a Lithuanian buyer publishes a plan line, expect a TED contract notice from the same buyer with the same CPV (4 digits) and the three most distinctive title words within 365 days.

**Join:** not an identifier.

| Card | Verdict | Hits / scoreable | Rate (interval) | Random days | Lift | Median lead | Caught |
|---|---|---|---|---|---|---|---|
| lt-plan-cvpis-line (all 44,236 lines) | PROVEN | 7,454 / 40,698 | 18.3% (17.9–18.7) | 7.0% | 2.60 | 50 (13–135) | 8,634 / 25,905 = 33.3% |
| -intl (22,896 lines planned as international procedure) | PROVEN | 6,481 / 21,359 | 30.3% (29.7–31.0) | 9.8% | 3.09 | 43 (11–117) | 31.6% |
| -nonintl (21,340 other lines) | PARTIAL | 973 / 19,339 | 5.0% | 4.0% | 1.27 | 124 | 5.7% |

- The one useful filter is the planned procedure: lines planned as international are followed 30% of the time, the rest 5%.
- The card's "caught" counts these buyers' TED notices up to November 2026, but plans stop in December 2024. Restricted to 2023–2024 the share is 66.5%.
- 1,240 of the 7,454 hits are inside 7 days: the line is often published days before the notice.
- By hand: 39 of 44 hits on the main card are the planned purchase itself (89%).

**Knob:**

| Card | 180 days | 365 days | 540 days |
|---|---|---|---|
| Main | 6,155 hits, 15.1%, lead 35, caught 26.1% | 7,454, 18.3%, lead 50, caught 33.3% | 8,096, 19.9%, lead 60, caught 38.0% |
| -intl | 5,541, 25.9%, lead 33, caught 25.1% | 6,481, 30.3%, lead 43, caught 31.6% | 6,864, 32.1%, lead 49, caught 35.5% |

**Sector cards, international lines only (365 days):**

| Sector | Hits / scoreable | Rate | Lift | Median lead | Caught | 180 / 540 day rate | Shown as |
|---|---|---|---|---|---|---|---|
| Construction | 274 / 1,867 | 14.7% (13.1–16.4) | 4.98 | 51.5 | 23.4% | 12.5 / 16.2% | PARTIAL by my caveat (card says PROVEN) |
| Design | 481 / 2,745 | 17.5% | 4.66 | 49 | 24.1% | 14.8 / 18.7% | PROVEN |
| Medical + lab | 1,877 / 4,543 | 41.3% | 2.13 | 41 | 37.4% | 36.1 / 43.5% | PROVEN |
| IT | 870 / 2,772 | 31.4% | 4.65 | 42 | 29.4% | 26.4 / 32.7% | PROVEN |
| Transport | 425 / 1,168 | 36.4% | 3.36 | 48 | 32.7% | 30.3 / 38.3% | PROVEN |
| Energy | 151 / 1,111 | 13.6% (11.7–15.7) | 2.83 | 39 | 20.1% | 12.0 / 14.8% | PROVEN |

**Sector cards, all lines (365 days):**

| Sector | Hits / scoreable | Rate | Lift | Median lead | Caught | Shown as |
|---|---|---|---|---|---|---|
| Construction | 342 / 5,559 | 6.2% | 3.13 | 64.5 | 25.1% | PARTIAL (fails hit rate) |
| Design | 595 / 5,190 | 11.5% (10.6–12.4) | 3.87 | 60 | 25.5% | PARTIAL by my caveat (card says PROVEN) |
| Medical + lab | 2,265 / 6,968 | 32.5% | 1.82 | 48 | 38.4% | PROVEN |
| IT | 960 / 5,112 | 18.8% | 3.85 | 46 | 30.1% | PROVEN |
| Transport | 460 / 1,885 | 24.4% | 3.04 | 53.5 | 32.7% | PROVEN |
| Energy | 173 / 1,988 | 8.7% | 2.36 | 47 | 20.8% | PARTIAL (fails hit rate) |

**Share of TED notices 2023–2024 in a plan first (own count):**

| Sector | In a plan first | Share | Median days ahead |
|---|---|---|---|
| Medical | 1,722 / 2,259 | 76.2% | 39 |
| Lab | 245 / 357 | 68.6% | 41 |
| Construction | 508 / 818 | 62.1% | 75 |
| Design | 576 / 959 | 60.1% | 46 |
| IT | 1,096 / 1,757 | 62.4% | 52 |
| Transport | 578 / 909 | 63.6% | 69 |
| Energy | 181 / 327 | 55.4% | 56 |
| Other | 2,855 / 4,282 | 66.7% | 56 |

By year: 2023 66.7% (median 36 days), 2024 66.4% (median 63 days).

**Worked cases:**
- W4PELT0201 (construction): we saw the Via Lietuva plan line "district road 2511 Lazdijai–Galiniai, km 1.510–8.921, major repair", published 2024-01-08, https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/List?PurchaseType=1&AnnualProcurementYear=2024&PageSize=100&Query=Rajoninio%20kelio%20Nr.%202511%20Lazdijai-Galiniai%20ruo%C5%BEo%20nuo%201%2C510%20iki%208%2C921%20km%20kapitali. We predicted a TED notice by 2025-01-07. TED 410331-2024 came on 2024-07-09 with the identical title, https://ted.europa.eu/en/notice/-/detail/410331-2024, 183 days later.
- W4PELT0603: UAB Visagino energija, cogeneration plant works. Plan line 2024-01-12; TED 520564-2024 on 2024-08-30, https://ted.europa.eu/en/notice/-/detail/520564-2024, 231 days later.
- W4PELT0010 (medical): Kauno klinikos, "Fibroendoskopai". Plan line 2024-08-23, https://cvpp.eviesiejipirkimai.lt/PlannedProcurement/List?PurchaseType=1&AnnualProcurementYear=2024&PageSize=100&Query=Fibroendoskopai. TED 797581-2024 on 2024-12-30, https://ted.europa.eu/en/notice/-/detail/797581-2024, 129 days later.
- W4PELT0104: Lietuvos oro uostai, Kaunas north apron. Plan line 2023-03-17; TED 344881-2023 on 2023-06-09, 84 days later.

**What a supplier does:** read only the lines planned as international procedures in your CPV. Expect the notice in about six weeks (median), sometimes within days. For construction, check the exact road section or building, because buyers plan many sister jobs.

**Who else sees it:** anyone. It is a live source only for 2023–2024; plans for 2025 onward sit in the new portal, which I did not open.

### Sweden: se-plan-trafikverket-schedule

**Where public:** Trafikverket's "Planerade upphandlingar" Excel schedule, monthly, at https://bransch.trafikverket.se/for-dig-i-branschen/upphandling/Planerade-upphandlingar/. I used 10 dated web-archive copies from 2022-04-06 to 2026-10-28 (3,457 lines). Tenders are TED.

**Rule:** if a job is on the schedule, expect a Trafikverket TED notice with the three most distinctive words of the job name in one sentence within 365 days.

**Join:** not an identifier. The signal date is the day of the first archive copy that holds the line.

| Card | Verdict | Hits / scoreable | Rate (interval) | Random days | Lift | Median lead | Caught |
|---|---|---|---|---|---|---|---|
| Main (all lines) | PROVEN | 370 / 2,549 | 14.5% (13.2–15.9) | 4.8% | 3.04 | 151 (60–210) | 533 / 2,911 = 18.3% |
| -firm (decided; service or 50 Mkr and over) | PROVEN | 211 / 579 | 36.4% (32.6–40.4) | 6.9% | 5.25 | 112 (40–191) | 11.1% |
| -works (all works) | PARTIAL | 164 / 1,627 | 10.1% (8.7–11.6) | 4.0% | 2.52 | 167.5 | 229 / 812 = 28.2% |
| -works-firm (works, decided, 50 Mkr and over) | PROVEN | 93 / 225 | 41.3% (35.1–47.9) | 6.5% | 6.16 | 154 (79–197) | 142 / 812 = 17.5% |
| -works-big (works 50 Mkr and over, any status) | PROVEN | 128 / 621 | 20.6% (17.6–24.0) | 8.5% | 2.41 | 167 (96–207) | 23.6% |
| -services-firm (decided services) | PROVEN | 115 / 314 | 36.6% (31.5–42.1) | 5.3% | 6.73 | 63 (23–165) | 5.9% |

**Knob:**

| Card | 180 days | 365 days | 540 days |
|---|---|---|---|
| Main | 302 hits, 9.6%, lead 73.5, caught 11.3% | 370, 14.5%, lead 151, caught 18.3% | 436, 17.1%, lead 177.5, caught 21.0% |
| -works-firm | 66, 23.0%, lead 94.5, caught 9.6% | 93, 41.3%, lead 154, caught 17.5% | 103, 45.8%, lead 168, caught 20.1% |
| -firm | 188, 25.8%, lead 53 | 211, 36.4%, lead 112 | 230, 39.7%, lead 133.5 |

**Splits (own count, 365 days):**
- By kind: works 186 of 1,627 (11.4%, median 170 days); services 174 of 745 (23.4%, 119 days); goods 5 of 159.
- By status on the schedule: decided 23.0%, preliminary 11.7%, very preliminary 4.2%.
- By size, works: 50 Mkr and over 22.1%; under 50 Mkr 4.9%. Small works go below the EU threshold and never reach TED.
- Slip: the notice comes a median 32 days after the planned month; a third come more than 60 days late.

**Share of Trafikverket TED notices on the schedule first (own count):**

| Year | All notices | Works (CPV 45) | Design (CPV 71) |
|---|---|---|---|
| 2023 | 96 / 475 = 20.2% | 50 / 141 = 35.5% | 16.6% |
| 2024 | 176 / 511 = 34.4% | 79 / 138 = 57.2% | 31.0% |
| 2025 | 253 / 919 = 27.5% | 125 / 267 = 46.8% | 23.3% |
| 2026 | 261 / 682 = 38.3% | 115 / 174 = 66.1% | 33.8% |

**Worked cases:**
- W4PESE0204: we saw "Upprustning Almedal Borås Tunnelentreprenad" in the archive copy of 2026-02-27, http://web.archive.org/web/20260227053152/https://bransch.trafikverket.se/contentassets/ed80734abecc4d819894d2cdb6e42676/inkopstidsplan-260201.xlsx. We predicted a TED notice within 365 days. TED 616508-2026 came on 2026-09-08, https://ted.europa.eu/en/notice/-/detail/616508-2026, 193 days later.
- W4PESE0009: Häggvik new south station entrance. Copy of 2024-06-13, http://web.archive.org/web/20240613022705/https://bransch.trafikverket.se/contentassets/ed80734abecc4d819894d2cdb6e42676/inkopstidsplan-240601.xlsx. TED 77469-2025 on 2025-02-05, https://ted.europa.eu/en/notice/-/detail/77469-2025, 237 days later.
- W4PESE0015: E20 Trafikplats Marieberg norra. Copy of 2022-10-03; TED 252713-2023 on 2023-04-28, 207 days later.

**What a supplier does:** read the monthly file and act on works lines marked decided and 50 Mkr or more. Four in ten reach TED within a year, about five months ahead. Plan for a month of slip.

**Who else sees it:** the Swedish contractor trade knows this file. Nobody scores it by status and size as far as I found.

**Stockholm city (not scored):** committee plan PDFs are dated (Fastighetsnämnden 2024-01-23, 59 construction lines), and https://upphandling.stockholm/planerade-upphandlingar/ has 19 Excel files. The city's tenders are not in the corpus (about 6 notices since mid-2023), so it cannot be scored.

### Norway: no-plan-vegvesen-contract-list

**Verdict:** PROVEN, on small numbers.

**Where public:** the Statens vegvesen yearly list of contracts to be advertised.
- 2025: NTB press release of 2025-01-14, 25 lines, https://kommunikasjon.ntb.no/pressemelding/18385158/her-er-kontraktene-vegvesenet-lyser-ut-i-2025?publisherId=17847490&lang=no.
- 2024: the TU.no report of the market day, dated 2024-01-16, 12 named projects, https://www.tu.no/samferdsel/vegvesenet-lyser-ut-disse-nye-veikontraktene-i-ar-relativt-labert-na/2175070.

**Rule:** if a project is on the yearly list, expect a Statens vegvesen TED works notice naming it within 365 days.

**Join:** by hand, on project or place name. Every match was read.

**Results:**
- 37 signals; 16 followed = 43.2% (28.7–59.1%).
- Random days 8.0%, lift 4.76 (1.64–13.84).
- Lead: median 148 days (103–261); 94% are 30 days or more; none inside 7 days.
- Holds across the two lists: 6 of 12 (2024) and 10 of 25 (2025).
- Size, 2025 list: lines of 50 million NOK and over 9 of 17; smaller 1 of 8.
- One sector only: construction works.

**Knob:** 180 days 10 hits (27.0%, lead 104, caught 3.1%); 365 days 16 (43.2%, lead 148, caught 6.4%); 540 days 17 (46.0%, lead 154, caught 6.4%).

**Share of tenders in the list first:** 9 of 63 works notices in the year after the 2024 list (14.3%), and 12 of 64 after the 2025 list (18.8%). The card says 27 of 424 = 6.4% over all notice kinds.

**Worked cases:**
- W4PENO0101: we saw "Del 2 av Oslofjordtunnelen" (7.1 bn NOK) in the report of 2024-01-16. We predicted a notice by 2025-01-15. TED 502178-2024 came on 2024-08-21, https://ted.europa.eu/en/notice/-/detail/502178-2024, 218 days later.
- W4PENO0021: Rogfast Elektro on the list of 2025-01-14; TED 641917-2025 on 2025-10-01, https://ted.europa.eu/en/notice/-/detail/641917-2025, 260 days later.
- W4PENO0008: Rv. 80 Sandvika–Sagelva on the 2025 list; TED 294113-2025 on 2025-05-07, 113 days later. It was also on the 2024 list and missed that year (477 days).

**What a supplier does:** take the January list and plan bids for contracts of 50 million NOK and over. Expect about half inside the year and some to slip a year.

**Who else sees it:** the whole Norwegian contractor trade.

**Bane NOR (weak, no card):** one archive copy (2023-04-14); 9 of 82 lines had a TED notice within 365 days (11%, leads 186–340, median 215); 9 of 38 notices were in the plan first.

### Estonia, Denmark, Finland

**Estonia: weak.**
- The open plan file exists only for 2026 (431 lines) and has no per-line date.
- The plan search API answers 401, and TED notices carry no plan reference.
- Another lane's card (ee-rkik-hankeplaan) covers it.

**Denmark: blocked.**
- Banedanmark's Udbudsplan is an app behind a recaptcha.
- Vejdirektoratet's lists render only through JavaScript.
- Neither has dated archive copies, so only live predictions are possible.

**Finland:** not done here; other lanes cover it. I used no Hilma dates.

### Hand check of PROVEN cards

**Method:**
- Bundle cases were opened live at both ends. Rejected bundles count as wrong.
- Top-ups were drawn at random from each card's hits and read from the plan record and the tender record (title, buyer, dates), not from live pages.
- "Corrected" is the card value times the share that were the same purchase.
- Data: `data/handcheck/handcheck.json`.

**(a) for all cards:**
- The only tender file I wrote is the Latvian one: 67,662 rows from 2023-01-01 to 2026-11-28, with the 1% point at 2023-02-03 and 15 to 18.5 thousand rows per year. There are no early stragglers.
- All other cards use TED only (2021-01-04 to 2026-11-27).
- The bench draws random days inside the tender period, so the 373 Latvian lines dated before 2023 do not stretch it.

**(b) for all cards:**
- No rule is "first time a buyer is seen". Lithuania uses the printed publication date, Latvia an estimated entry date, Norway the list date.
- Sweden dates each line by the first archive copy that holds it, so real publication was earlier and leads are understated. 1,100 lines carry the first copy's date.
- For every word-join card the random-day lift flatters: a one-off job is tendered once, so days far from the plan are empty by construction.
- The robust comparison is the same buyer and words in the 365 days before the line: Lithuania main 8.2% versus 18.3% after; Lithuania -intl 11.8% versus 30.3%; Sweden main 5.2% versus 14.5%; Sweden -works-firm 9.3% versus 41.3%; Latvia loose construction 21.4% versus 42.4%; Norway 8.1% versus 43.2%.

| Signal id | Hits read | Same purchase | Wrong | (a) | (b) | Result |
|---|---|---|---|---|---|---|
| lv-plan-eis-line | 140 (76 live, 29 from records, 35 identical title) | 140 | 0 | clean | no | holds |
| lv-plan-eis-line-construction | 34 | 34 | 0 | clean | no | holds |
| lv-plan-eis-line-design / -energy / -it / -medlab / -transport | 20 each | 20 each | 0 | clean | no | holds |
| lv-plan-eis-line-loose-construction | 20 | 18 | 2 | clean | no | holds (38.1%) |
| lv-plan-eis-line-loose-design | 20 | 18 | 2 | clean | no | holds (34.7%) |
| lv-plan-eis-line-loose-medlab | 20 | 15 | 5 | clean | no | holds, lift near the bar (35.6%, lift 1.65) |
| lv-plan-eis-line-loose-it | 20 | 20 | 0 | clean | no | holds |
| lv-plan-eis-line-loose-transport | 20 | 19 | 1 | clean | no | holds |
| lv-plan-eis-line-loose-energy | 20 | 20 | 0 | clean | no | holds (the card's own lift interval starts at 1.47) |
| lt-plan-cvpis-line | 44 | 39 | 5 | TED only | no | holds (16.2%) |
| lt-plan-cvpis-line-intl | 37 | 34 | 3 | TED only | no | holds (27.9%) |
| lt-plan-cvpis-line-intl-construction | 54 | 42 | 12 | TED only | no | caveat written: PARTIAL (11.4%, lower end 10.2%) |
| lt-plan-cvpis-line-intl-design | 20 | 16 | 4 | TED only | no | holds (14.0%, lower end 12.9%) |
| lt-plan-cvpis-line-intl-medlab | 20 | 19 | 1 | TED only | no | holds |
| lt-plan-cvpis-line-intl-it | 20 | 20 | 0 | TED only | no | holds |
| lt-plan-cvpis-line-intl-transport | 20 | 19 | 1 | TED only | no | holds |
| lt-plan-cvpis-line-intl-energy | 20 | 20 | 0 | TED only | no | holds |
| lt-plan-cvpis-line-design | 22 | 18 | 4 | TED only | no | caveat written: PARTIAL (9.4%, lower end 8.7%) |
| lt-plan-cvpis-line-medlab | 26 | 25 | 1 | TED only | no | holds |
| lt-plan-cvpis-line-it | 21 | 20 | 1 | TED only | no | holds |
| lt-plan-cvpis-line-transport | 20 | 19 | 1 | TED only | no | holds |
| se-plan-trafikverket-schedule | 77 | 65 | 12 | TED only | first archive copy | holds (12.3%, lower end 11.1%) |
| se-plan-trafikverket-schedule-firm | 57 | 51 | 6 | TED only | same | holds (32.6%) |
| se-plan-trafikverket-schedule-works-firm | 36 | 32 | 4 | TED only | same | holds (36.7%) |
| se-plan-trafikverket-schedule-works-big | 43 | 36 | 7 | TED only | same | holds (17.3%) |
| se-plan-trafikverket-schedule-services-firm | 20 | 18 | 2 | TED only | same | holds (33.0%) |
| no-plan-vegvesen-contract-list | 16 (all) | 16 | 0 | TED only | no | holds |

**Latvian identifier:**
- The 7,428 hit lines point to 7,428 different tenders; no tender is linked from two lines.
- The link is printed on both ends in all 76 bundles.
- The title is identical in 64.1% of pairs.

**Caveat files written (22:19 UTC):**
- `hackathon/wave4/caveats/lt-plan-cvpis-line-intl-construction.json`
- `hackathon/wave4/caveats/lt-plan-cvpis-line-design.json`

The first one is my own call: its corrected lower end sits at 10.2%, a coin flip against the 10% bar, so I chose not to show it as proven.

**Bundle cases removed:**
- Sweden: W4PESE0003, 0013, 0016, 0018, 0019, 0028, 0030, 0031, 0103, 0107, 0109, 0405.
- Lithuania main: W4PELT0003, 0007, 0101, 0105, 0116.
- Lithuania international construction: W4PELT0205, 0207, 0209, 0305, 0404, 0504, 0507, 0601, 0602, 0701, and 0407 (duplicate plan line, not wrong).
- All were removed earlier by my own reading and are logged in `/bulk3/runs/prompthack-viran/evidence/_rejected.csv`.
- This check removed none. The 15 new wrong pairs were never bundles and are not in `pairs.csv`.

### Evidence bundles

All are valid per validate.py, under `/bulk3/runs/prompthack-viran/evidence/`.

| Signal | Hits | Misses | Notes |
|---|---|---|---|
| lv-plan-eis-line | 76 | 19 | 51 construction; signal years 2022–2026 |
| lv-plan-eis-line-construction | 34 | 10 | copies of the construction cases above |
| lt-plan-cvpis-line | 39 | 18 | all sectors; 2023 and 2024 |
| lt-plan-cvpis-line-intl-construction | 33 | 14 | construction only |
| se-plan-trafikverket-schedule | 62 | 37 | 80 construction; 2022–2026 |
| se-plan-trafikverket-schedule-firm | 48 | 20 | copies |
| se-plan-trafikverket-schedule-works-firm | 32 | 12 | copies |
| no-plan-vegvesen-contract-list | 16 | 21 | all 37 list lines |

`pairs.csv` has 7,578 rows: 7,428 Latvian (76 verified live), 62 Swedish, 72 Lithuanian, 16 Norwegian.

**Best cases:** W4PENO0101 (Oslofjordtunnelen, 218 days), W4PESE0009 (Häggvik, 237 days), W4PESE0204 (Almedal tunnel, 193 days), W4PELT0201 (road 2511, 183 days, identical title), W4PELV0007 (road V1222, 126 days, exact link), W4PELV0025 (endoprostheses, 349 days).

### What contradicts an earlier claim

- **Lithuanian bench lines from 20:24 are withdrawn.** Construction 29%, design 39%, international 42% and the rest came from a stale run on looser files. The current cards agree with my own counts.
- **Two Lithuanian cards say PROVEN but should be shown as PARTIAL:** international construction and design (all lines). Caveat files are written.
- **Norway went from PARTIAL to PROVEN** only after adding the 2024 list. That list comes from a press report naming 12 of about 22 contracts; the small ones are missing.
- **Sweden:** the bench rule is "three words in the same sentence"; my own counts use "within 120 characters". The two give 370 versus 368 hits, with 365 pairs identical.
- **Word-join hit counts include sister purchases:** about 11% in Lithuania overall, 22% in Lithuanian international construction, 16% in Sweden, and up to 25% in Latvian medical + lab.
- **My own Lithuanian counts are a floor.** Buyer names vary on TED; Via Lietuva appears under four names.
- **The Latvian all-sector word-join file has no card** (bench out of memory); the six sector cards stand in for it.

### Ideas (not tested unless said)

1. Latvia: EIS supplier consultations ("Apspriede ar piegādātājiem") as an earlier signal than the tender.
2. Latvia: status changes of a plan line as a second, firmer signal.
3. The record-version clock as a way to date other undated registers.
4. Lithuania: plan summaries for 2025 onward in the new portal, and the separate low-value plan list.
5. Lithuania: join buyers by legal-entity code instead of name.
6. Estonia: plan reference numbers, if the search API opens.
7. Trafikverket: track each JournalID across monthly files (the change to "decided", and the "Försenad" and "Utgått" flags), and use the yearly outcome workbooks.
8. Archive the Trafikverket and Bane NOR files ourselves every month; the next Trafikverket file is due 7 December 2026.
9. Bane NOR: the planned-procedure column and Procurement ID as an exact join.
10. Statens vegvesen: the 2026 list (20 contracts, published as pictures) as live predictions, and earlier years from market-day press reports.
11. Doffin notices for Norwegian contracts below the EU threshold, which would lift the small-contract hit rate.
12. Stockholm and Malmö: committee plan PDFs dated by meeting, plus Stockholm's 19 Excel files; this needs the city's own tender portal as the tender list.
13. Denmark: the Banedanmark and Vejdirektoratet plan apps as live-only signals.

### Files

Everything is under `/bulk2/runs/prompthack-viran/work/w4-plans-europe/north/` unless a full path is given.

- `summary_north.json` (all cards, hand check, bundle counts; refreshed 22:27 UTC)
- `stats_lv.json`, `stats_lt.json`, `stats_se_trafikverket.json`, `stats_no_vegvesen.json`, `stats_no_banenor.json`
- `pairs.csv`
- `data/handcheck/handcheck.json`, `data/handcheck/samples.json`, `data/handcheck/date_spread.json`
- `scripts/` (new this round: `lv_evidence_con.py`, `lv_ev_mirror.py`, `split_files.py`, `lt_nonintl.py`, `hc_sample.py`, `hc_table.py`, `summary_refresh.py`, `final_check.py`)
- Signal files and cards: `/home/ubuntu/work/prompthack-viran/hackathon/lab/signals/w4/` and `/home/ubuntu/work/prompthack-viran/hackathon/lab/cards/w4/`, ids starting `lv-plan-eis-line`, `lt-plan-cvpis-line`, `se-plan-trafikverket-schedule`, `no-plan-vegvesen-contract-list`. That is 37 signal files: 31 cards say PROVEN (29 after my two caveats), 5 PARTIAL, 1 without a card.
- New signal files this round: `lv-plan-eis-line-loose-{design,energy,it,medlab,transport}.json` and `lt-plan-cvpis-line-nonintl.json`
- Tender list: `/home/ubuntu/work/prompthack-viran/hackathon/lab/corpus_extra/w4pe-lv-eis-tenders.jsonl`
- Caveats: `/home/ubuntu/work/prompthack-viran/hackathon/wave4/caveats/lt-plan-cvpis-line-intl-construction.json` and `/home/ubuntu/work/prompthack-viran/hackathon/wave4/caveats/lt-plan-cvpis-line-design.json`


## United Kingdom: pipeline notices by sector, and the planned date as the anchor

Source: Find a Tender, notice type UK1 (pipeline notice, Procurement Act 2023; mandatory for buyers spending over GBP 100m a year, for each contract over GBP 2m). Open Government Licence. Complete OCDS files, 26 Feb 2025 to 26 Nov 2026: 8,526 pipeline notices. Tender side: every UK4 tender notice in the same files. Join: the procurement identifier (OCID) is printed on both notices; it is an exact shared identifier. Scripts: work/w4-plans-europe/lead/ (uk_sector.py, uk_orig3.py).

### Bench verdicts

| Signal | Verdict | Signals scored | Tender followed | Median lead | Note |
|---|---|---|---|---|---|
| uk-pipeline-planned-date | PROVEN | 921 | 17% (153; interval 14 to 19%) | 121 days (middle half 49 to 190) | window 60 days before to 180 days after the planned date first printed; cut 2025-05-23: 14% before (93 of 651), 22% after (60 of 270) |
| uk-pipeline-planned-within-12-months | PROVEN | 920 | 17% (153) | 121 days | same hits as the card above: only one notice in the sample had a closed window and a date more than a year out |
| uk-pipeline-planned-date-construction | PARTIAL | 184 | 13% (24; interval 8.9 to 19%) | 133 days | fails only the hit-rate floor (lower end must reach 10%) |
| uk-pipeline-notices-construction | PARTIAL | 947 | 12% (112; interval 9.9 to 14%) | 127 days | every construction pipeline notice, 365 days from publication; misses the same floor by a hair |

The two planned-date cards are scored on a sample, not the full list: every fifth pipeline notice with a planned date, in date order, 26 Feb 2025 to 5 May 2026 (1,150 notices, hits and non-hits). The reason is below.

### The planned date must be read from the FIRST notice (this corrects our own earlier number)

Buyers edit the planned tender date after publishing, and the public bulk files keep only the latest value. We fetched the original release of 1,151 pipeline notices one by one from the Find a Tender API (ocdsReleasePackages/<notice id>, one request a second). In 181 of 1,150 (16%) the date now in the files differs from the date first printed: 158 moved later, 23 earlier, 145 by more than 30 days, median 90 days later. A rule scored on the latest date looks into the future. Our first card for this rule did that (18%, 825 of 4,496, PROVEN); it is withdrawn and replaced by the cards above, which use only the date first printed. On the 630-notice first batch the honest rate was 12.7% (69 of 545); with the second batch it is 17% (153 of 921).

On the date first printed (sample of 1,150):

| Window around the planned date | Notices with closed window | Tender came | Median lead from the pipeline notice |
|---|---|---|---|
| 60 days before to 90 days after | 1,014 | 132 (13.0%) | 98 days |
| 60 days before to 180 days after | 921 | 153 (16.6%) | 121 days |
| 60 days before to 365 days after | 624 | 120 (19.2%) | 127 days |

Where a tender came at all (n=213), it came a median 42 days after the date first printed (middle half 7 to 126 days late); 142 of 213 (67%) inside 90 days either side, 36 more than 180 days late, 6 more than 60 days early. An earlier draft of this section said "median 18 days late, 80% inside 90 days": that was measured on edited dates and is wrong.

How far ahead the buyer plans decides the odds (tender within 365 days of the pipeline notice, closed windows, date first printed):

| Planned date is | Notices | Tender inside 365 days |
|---|---|---|
| up to 90 days ahead | 402 | 84 (20.9%) |
| 91 to 180 days ahead | 245 | 30 (12.2%) |
| 181 to 365 days ahead | 214 | 25 (11.7%) |
| more than a year ahead | 130 | 2 (1.5%) |

So about five in six pipeline lines slip, are bought another way (a framework call-off has no UK4 notice) or are dropped. That is the false-alarm rate a supplier must expect.

### By sector: every pipeline notice, 365 days from publication (complete list, no sample)

Rule: if a buyer publishes a pipeline notice, expect the UK4 tender notice with the same procurement identifier within 365 days. Sector is the first CPV code of the pipeline notice; only notices whose window has closed.

| Sector | Pipeline notices | Window closed | Tender followed | Median lead (days) | Middle half |
|---|---|---|---|---|---|
| Construction works (45) | 1,647 | 947 | 113 (11.9%) | 126 | 64 to 189 |
| Design and engineering (71) | 334 | 179 | 28 (15.6%) | 138 | 52 to 242 |
| Medical (33) | 351 | 246 | 37 (15.0%) | 209 | 74 to 300 |
| Lab (38) | 61 | 40 | 5 (12.5%) | 84 | 28 to 192 |
| IT (48, 72, 30) | 930 | 540 | 45 (8.3%) | 133 | 58 to 208 |
| Transport (34, 60) | 520 | 341 | 42 (12.3%) | 160 | 109 to 274 |
| Energy (09, 31, 65) | 331 | 206 | 33 (16.0%) | 93 | 25 to 219 |
| Other | 4,352 | 2,711 | 441 (16.3%) | 142 | 65 to 229 |
| All | 8,526 | 5,210 | 744 (14.3%) | 140 | 64 to 229 |

The knob (window from publication): 180 days 731 of 7,723 (9.5%), median lead 79; 365 days 744 of 5,210 (14.3%), median 140; 540 days 697 of 4,461 (15.6%), median 182. The all-sector rule is the card uk-pipeline-notices-all of an earlier wave; this lane adds the sector split, the construction card and the planned-date cards.

Buyer class (365 days): sub-central government 506 of 3,250 (15.6%); central government 205 of 1,832 (11.2%); public undertakings 32 of 127 (25.2%).

### How many UK tenders were announced in a pipeline notice first

Of the 23,232 UK4 tender notices published since 1 June 2025, 1,292 (5.6%) had a pipeline notice first, a median 136 days ahead. Among tenders of GBP 2m or more (the size the duty covers): 1,054 of 5,094 (20.7%), median 148 days ahead.

| Sector | All tenders | GBP 2m or more | Median days ahead |
|---|---|---|---|
| Construction works | 205 of 4,070 (5.0%) | 167 of 1,017 (16.4%) | 137 |
| Medical | 67 of 539 (12.4%) | 60 of 224 (26.8%) | 216 |
| Lab | 10 of 319 (3.1%) | | |
| IT | 81 of 1,675 (4.8%) | | |
| Transport | 75 of 963 (7.8%) | | |
| Energy | 57 of 877 (6.5%) | | |

### Worked cases (both ends opened, dates read from the pages)

- Hit, defence equipment (W4PEUK0078). Saw: 9 May 2025, Defence Equipment and Support, pipeline notice "Explosive Material Identification Procurement Project", planned tender date 1 August 2025. https://www.find-tender.service.gov.uk/Notice/020053-2025 Predicted: a UK4 tender notice under ocds-h6vhtk-050fb0 between 2 June 2025 and 28 January 2026. Happened: tender notice on 1 August 2025, 84 days later, on the planned day. https://www.find-tender.service.gov.uk/Notice/045386-2025
- Hit, medical (W4PEUK0071). Saw: 29 January 2026, Supply Chain Coordination Limited (NHS Supply Chain), pipeline notice "External Defibrillation Equipment, Consumables and Support Services 2027", planned 30 August 2026. https://www.find-tender.service.gov.uk/Notice/008202-2026 Happened: tender notice 16 October 2026, 260 days after the pipeline notice and 47 days after the planned date. https://www.find-tender.service.gov.uk/Notice/097737-2026
- Hit, construction (W4PEUK0072). Saw: 24 March 2026, North Northamptonshire Council, "Housing Roofing Renewals & Maintenance Contract", planned 24 June 2026. https://www.find-tender.service.gov.uk/Notice/026866-2026 Happened: tender notice 31 July 2026, 129 days later. https://www.find-tender.service.gov.uk/Notice/072655-2026
- Miss, construction (W4PEUK0040). Saw: 21 May 2025, East Suffolk and North Essex NHS Foundation Trust, "Construction Works for Paediatric Surgery Theatre & Recovery", planned 1 October 2025. https://www.find-tender.service.gov.uk/Notice/024070-2025 Predicted: a UK4 tender notice under ocds-h6vhtk-051b45 before 21 May 2026. Happened: none in the complete files to 26 November 2026.

### Hand check of the PROVEN cards (lead's rule of 22:15 UTC)

- Read by hand: 22 random hit bundles of uk-pipeline-planned-date, both pages. 20 are the same purchase, 1 is unclear (a tunnel operations centre re-tender in the pipeline notice, a tunnel control system in the tender, same buyer), 1 is wrong: North Lincolnshire Council's pipeline notice is a highways framework, the tender under the same procurement identifier is a home-adaptations framework. The buyer reused the identifier. That bundle (W4PEUK0058) was moved out of the evidence tree to work/w4-plans-europe/lead/removed_bundles/ and out of the pairs file. One wrong in 22 would take 17% to about 16%; the card holds. uk-pipeline-planned-within-12-months has the same 153 hits, so the same reading covers it.
- Early rows in the tender file: not relevant. The hit needs the exact identifier, and the verdict does not rest on the random-day lift (1.00: these buyers tender all the time).
- First-sighting: yes, the signal is the first pipeline notice of a procurement, so "the code is not in tenders before the signal" is close to true by construction (2 of 215). What the card proves is the share of pipeline lines that reach a tender and the days of warning, not news beyond the buyer's routine.

### Supplier use, and who else sees it

Sort the pipeline by the planned date first printed, work the lines planned inside the next 6 months, expect the tender about 6 weeks after the planned date, and treat a line planned more than a year out as a watch item only. Save the first notice the day it appears: the buyer may edit the date later and the public files will not show the first one. Who else sees it: anyone reading Find a Tender; the notices are free, but the first-printed date and the follow-through rate are shown nowhere.

Bundles: /bulk3/runs/prompthack-viran/evidence/uk-pipeline-planned-date/ (lane cases W4PEUK*: 35 hits, 14 misses, 1 still open, outcomes judged on the date printed on the first notice page; the W4FC-* cases in the same folder belong to the forecast lane and were built from the earlier, edited-date file) and /uk-pipeline-notices-construction/ (W4PEUK*: 35 hits, 14 misses).
