# w4-law-deadlines: a law sets a deadline, every covered buyer must buy before it

Lane of wave 4 (catalogue section D). Written 28 Nov 2026. All numbers come from the files named in each section; nothing is estimated. Organisations only.

## The idea in three sentences

A law or directive gives a date. Everyone the law covers must have bought something by then: a system, a study, a building, a service. If an official list NAMES the covered bodies, a supplier knows the buyer and the object months or years before the tender, and the bodies that have not tendered yet are the open predictions.

## What we learned (short)

1. **The wave is real and it is visible on TED.** Hospital digitalisation in Germany (KHZG, award deadline 31 Dec 2024): 13 tender procedures in the second half of 2021, 91 in 2022, 315 in 2023, 311 in 2024, then 110 in 2025 and 12 in 2026 (748 procedures from 2023 on, 318 buyers). French bio-waste sorting (deadline 1 Jan 2024): 108 procedures in 2021, 163 in 2022, 287 in 2023, 323 in 2024.
2. **The law alone is a weak signal. The list of names is the signal.** A pair "nationwide law, some buyer bought later" failed the earlier audit. Every rule below therefore starts from an official document that names the body: a ministry list, a grant list, an annex of a regulation, a register.
3. **Buyers are late: the wave peaks AFTER the deadline.** This contradicts the lane's premise ("every covered buyer must buy before it"). France, bio-waste (deadline 1 Jan 2024): of the waste authorities with no call 12 months before, 46 of 840 (5.5%) tendered before the deadline; of those with no call on the deadline day, 84 of 794 (10.6%) tendered in the year after it. A normal year gives 2.5%. The Dutch Environment Act wave peaked in the half-year after its start date, most Spanish towns missed 1 Jan 2023, and seven of the 25 shore-power purchases came more than two years after the law. Sell "deadline + 12 months".
4. **A list of names beats the calendar only when it says more than the law does.** Against the same bodies on random days the named lists work (lift 1.4 for the German and 2.8 to 4.7 for the Finnish, French and Spanish lists). Against matched bodies without the signal most lists add nothing, because the law covers the matched bodies too: French grant list 42% against 39%, Finnish employment areas 73% against 80%, German hospital deadline 15% against 12%. The exception is the Spanish ministry grant list, which gives each town a dated duty to start its tender: 49 of 108 named towns (45%) tendered within 312 days, against 12% of matched towns (lift 3.6), and lift 4.7 over random days. It is still PARTIAL: the first list scored 58% (36 of 62), the second 28% (13 of 46), just under the bench's bar of half. The strongest list is one that carries its own date per buyer, not the law's date for everyone.
5. **The product is the open list.** For each law we give the covered bodies with no matching tender so far (files `open-*.csv`, see "Open predictions").

## Catalogue: obligations, deadlines and the tender wave

Wave = distinct tender procedures (repeated notices of one procedure counted once) whose notice text names the obligation, by half-year. 2021 and 2022 are counted on title and description only, 2023 to Nov 2026 on the full notice text, so the step between 2022 and 2023 is partly a counting effect; compare within each period. Source: TED mirror, extract `data/ted_hits.parquet` (30,723 notices) and `data/lab_hits.parquet`, script `scripts/waves2.py`, table `data/waves_dedup.json` in the work directory.

| # | Obligation (law) | Deadline | Who is named, and where | Wave on TED (procedures per half-year, 2021H1 to 2026H2) | Top CPV divisions | Result |
|---|---|---|---|---|---|---|
| 1 | Germany: hospital digitalisation (KHZG, funded projects must be awarded) | 31 Dec 2024 | hospitals on the state grant lists | 1, 13, 41, 50, 163, 152, 130, 181, 54, 56, 7, 5 | 48 software, 72 IT services, 30, 33 | benched, see section DE |
| 2 | France: bio-waste sorting at source for all households (AGEC law) | 1 Jan 2024 | every waste authority; ADEME grant lists name the early ones | 48, 60, 83, 80, 138, 149, 174, 149, 134, 108, 109, 79 | 90 waste, 39, 34, 44 | benched, see section FR |
| 3 | France: solar canopies on car parks (APER law art. 40) | 1 Jul 2026 (over 10,000 m2), 1 Jul 2028 (1,500 to 10,000 m2) | owners of large car parks (hospitals, councils, airports) | 14, 8, 12, 8, 25, 31, 39, 54, 36, 32, 36, 24 | 45 works, 71 design, 09 energy | see section FR |
| 4 | Spain: low-emission zones in towns over 50,000 inhabitants (Ley 7/2021) | 1 Jan 2023 (missed by most; grants ran to 2025) | the 149 municipalities over 50,000 (INE register) and the ministry's grant lists | 0, 1, 40, 22, 17, 28, 21, 9, 5, 8, 3, 3 | 34 transport equipment, 72 IT, 71 | see section ES |
| 5 | Poland: compulsory e-invoicing through KSeF | 1 Feb 2026 (large firms), 1 Apr 2026 (others) | every VAT payer incl. public bodies | 0, 0, 0, 0, 0, 2, 1, 3, 6, 21, 187, 220 | mixed (34, 90, 09) | mostly an invoicing clause in other tenders, not a purchase: see section ES/PL |
| 6 | Finland: employment services move to municipal employment areas (Act 380/2023) | 1 Jan 2025 | the 45 lead municipalities on the ministry's list | benched on Hilma + TED | 80 training, 85, 79 | benched, see section FI |
| 7 | Germany: municipal heat plans (Waermeplanungsgesetz) | 30 Jun 2026 (over 100,000 inh.), 30 Jun 2028 (others) | every municipality; state lists of funded plans | 0, 0, 1, 0, 9, 21, 23, 30, 15, 26, 13, 12 | 71 engineering | see section DE (most plans are below the EU threshold) |
| 8 | Germany: legal right to all-day primary school places (GaFoeG) | 1 Aug 2026 (grade 1), one grade more each year to 2029 | school authorities; state funding lists | 196, 156, 218, 202, 482, 432, 608, 542, 655, 539, 650, 545 | 71 design, 45 works, 85, 55 catering | see section DE |
| 9 | EU: shore-side electricity in TEN-T sea ports (AFIR, Reg. (EU) 2023/1804 art. 9) | 31 Dec 2029 | 320 ports named in TEN-T Annex II | 7, 11, 8, 26, 24, 30, 14, 16, 23, 24, 20, 16 | 45 works, 71 design, 31 electrical | benched, see section "Shore power" |
| 10 | EU: electricity for parked aircraft at TEN-T airports (AFIR art. 12) | 31 Dec 2024 (contact stands), 31 Dec 2029 (remote stands) | 310 airports named in TEN-T Annex II | 1, 2, 7, 6, 3, 10, 4, 7, 4, 6, 7, 7 (title and description only) | 31, 34, 45 | DEAD as a wave: 11 procedures in the deadline year 2024 against 13 in 2023 and 13 in 2022 |
| 11 | EU: fourth treatment stage for micropollutants (Urban Wastewater Directive (EU) 2024/3019) | plants of 150,000 p.e. and more: 20% by 31 Dec 2033, 60% by 2039, all by 2045 | plants over 150,000 p.e. (national registers, EEA UWWTD database) | 17, 32, 27, 23, 54, 52, 42, 45, 43, 50, 44, 42 | 45 works, 71 design, 24 chemicals | catalogue only: Germany 227, France 73, Switzerland 33 procedures; national programmes run ahead of the EU dates |
| 12 | EU: cybersecurity duties for essential and important entities (NIS2, Dir. (EU) 2022/2555) | national law due 17 Oct 2024 | no public list of entities (they register with the national authority) | 0, 0, 0, 1, 4, 7, 26, 48, 60, 95, 136, 100 | 72 IT services, 48 software, 79 | wave is clear (476 procedures, 361 buyers; DE 107, PL 67, BE 66, CZ 38, ES 34) but no named list, so no rule |
| 13 | EU: PFAS and PFHxA limits (Reg. (EU) 2024/2462; foams for training and public fire services from 10 Apr 2026) | 10 Apr 2026, 10 Oct 2026, 10 Oct 2029 (civil aviation foams) | fire services, airports | "PFAS" in the notice: 4, 8, 8, 14, 29, 37, 43, 43, 54, 55, 76, 71 | 71, 90, 38 lab equipment, 45 | rising wave (408 procedures, 297 buyers), mostly soil and water testing and clean-up; fluorine-free foam itself is a small buy, see section FR |
| 14 | EU: clean vehicle quotas for public fleets (Clean Vehicles Directive (EU) 2019/1161) | second period 1 Jan 2026 to 31 Dec 2030 | every contracting authority | cited in 959 procedures since 2023 (DE 716, FI 119) | 60 transport services, 34 vehicles, 90 | no separate wave: the directive is a clause inside every vehicle and transport tender |
| 15 | EU digital identity wallet (Reg. (EU) 2024/1183) | each state offers a wallet by end 2026 | one national body per state | 0, 0, 1, 0, 0, 0, 1, 2, 2, 7, 17, 22 | 72, 48 | young wave: 51 procedures, 29 buyers (DE 24, HU 8, FI 5, DK 5) |
| 16 | EU AI Act (Reg. (EU) 2024/1689) | staged 2025 to 2027 | users of high-risk AI in the public sector | 0, 0, 0, 0, 2, 2, 4, 9, 8, 19, 14, 17 | 72, 48, 79 | young wave: 75 procedures, 55 buyers |
| 17 | Netherlands: Environment and Planning Act (Omgevingswet) | in force 1 Jan 2024 | all 342 municipalities, provinces, water boards | 11, 5, 4, 5, 10, 13, 19, 33, 21, 15, 16, 16 | 71, 77, 72 | wave peaks in the half-year AFTER the start date (33 in 2024H2) |
| 18 | UK (England): weekly food-waste collection from every household (Simpler Recycling) | 31 Mar 2026 | every English waste collection authority; Defra's allocation list | on Find a Tender | 34 vehicles, 44 caddies, 90 | see section FI/UK |

Weak or dead as a text wave (measured, not benched): European Accessibility Act (348 procedures but only 51 buyers, 201 of them in Estonia and 126 in Bulgaria: a standard clause); whistleblower directive (811, of which 715 in Finland: a standard clause); European Health Data Space (28 procedures); next-generation 112 (12); smart tachograph retrofit (37, the fleets are mostly private); Drinking Water Directive (12); Energy Efficiency Directive 3% renovation rule (93, of which 81 in Hungary) and EPBD (18): these two are cited by number in almost no tender, the renovation tenders exist but do not name the law.


## Bench results (Signal Lab, hackathon/lab/bench.py, unchanged thresholds)

One row per rule. "Hit" = a matching tender call from the named body inside the window. Baseline 1 = the same bodies on random days outside the signal window. Baseline 2 = matched bodies without the signal. The verdict is the bench verdict, copied. Read PARTIAL with the hit rate next to it: three PARTIAL cards have hit rates of 0% to 4% and are of no practical use (law-de-wpg-deadline-100k, law-fi-ryhti-permits, law-uk-food-waste); the bench only says DEAD when its interval rules out a lift of 1.5.

| Signal file | Verdict | Signals scored | Hit rate | Baseline 1 (random days) | Baseline 2 (matched bodies) | Lift 1 | Lift 2 | Median lead, days | Knob at three settings (hit rate) |
|---|---|---|---|---|---|---|---|---|---|
| law-de-khzg-deadline | **PARTIAL** | 543 | 15% (82 of 543) | 8% | 12% | 1.86 | 1.23 | 160 | cautious 183: 8% (44 of 543), lift 1.74; balanced 366: 15% (82 of 543), lift 1.86; wide 731: 18% (95 of 543), lift 1.01 |
| law-de-khzg-nrw-grant-list | **PARTIAL** | 133 | 23% (31 of 133) | 17% | 82% | 1.43 | 0.29 | 169 | cautious 365: 17% (23 of 133), lift 2.07; balanced 637: 23% (31 of 133), lift 1.43; wide 1002: 25% (33 of 133) |
| law-de-wpg-deadline-100k | **PARTIAL** | 55 | 0% (0 of 55) | 1% | 0% | 0.43 | 1.00 | n/a | cautious 183: 0% (0 of 55), lift 0.74; balanced 365: 0% (0 of 55), lift 0.43; wide 516:  (0 of 0) |
| law-de-wpg-in-force | **PARTIAL** | 172 | 9% (16 of 172) | 0% | 1% | 13.08 | 6.11 | 192 | cautious 183: 3% (6 of 172), lift 4.02; balanced 366: 9% (16 of 172), lift 13.08; wide 731: 10% (17 of 172), lift 12.38 |
| law-es-zbe-grant-list | **PARTIAL** | 108 | 45% (49 of 108) | 9% | 12% | 4.70 | 3.56 | 118 | cautious 112: 16% (17 of 108), lift 3.62; balanced 312: 45% (49 of 108), lift 4.70; wide 676: 52% (56 of 108), lift 2.82 |
| law-es-zbe-population | **PARTIAL** | 149 | 33% (49 of 149) | 10% | 38% | 3.16 | 0.87 | 180 | cautious 374: 25% (37 of 149), lift 2.77; balanced 739: 33% (49 of 149), lift 3.16; wide 1104: 41% (61 of 149) |
| law-eu-afir-shore-power-ports | **PARTIAL** | 162 | 22% (36 of 162) | 16% | 48% | 1.38 | 0.47 | 328 | cautious 365: 12% (19 of 162), lift 1.18; balanced 730: 22% (36 of 162), lift 1.38; wide 1095: 28% (43 of 154) |
| law-fi-ev-charging | **PARTIAL** | 290 | 6% (17 of 290) | 1% | 0% | 4.66 | 10.29 | 148 | cautious 183: 4% (11 of 290), lift 2.89; balanced 366: 6% (17 of 290), lift 4.66; wide 731: 8% (22 of 290), lift 5.67 |
| law-fi-ryhti-permits | **PARTIAL** | 268 | 4% (12 of 268) | 3% | 60% | 1.51 | 0.08 | 252 | cautious 365: 3% (7 of 268), lift 1.26; balanced 730: 4% (12 of 268), lift 1.51; wide 1060: 8% (22 of 268), lift 1.57 |
| law-fi-te2024 | **PARTIAL** | 45 | 73% (33 of 45) | 26% | 80% | 2.75 | 0.92 | 357 | cautious 406: 53% (24 of 45), lift 1.80; balanced 771: 73% (33 of 45), lift 2.75; wide 1100: 79% (34 of 43) |
| law-fr-biowaste-grant | **PARTIAL** | 317 | 42% (134 of 317) | 12% | 39% | 3.36 | 1.09 | 283 | cautious 181: 16% (52 of 317), lift 1.93; balanced 365: 42% (134 of 317), lift 3.36; wide 730: 55% (175 of 317), lift 3.06 |
| law-fr-biowaste-late | **PARTIAL** | 731 | 18% (133 of 731) | 3% | 19% | 7.03 | 0.97 | 84 | cautious 181: 14% (99 of 731), lift 7.33; balanced 365: 18% (133 of 731), lift 7.03; wide 730: 25% (180 of 731), lift 7.01 |
| law-fr-biowaste | **PARTIAL** | 777 | 8% (63 of 777) | 3% | 29% | 2.35 | 0.28 | 165 | cautious 181: 4% (35 of 777), lift 1.81; balanced 365: 8% (63 of 777), lift 2.35; wide 730: 24% (187 of 777), lift 7.82 |
| law-fr-foam-sdis | **DEAD** | 91 | 4% (4 of 91) | 19% | 14% | 0.26 | 0.33 | 186 | cautious 181: 2% (2 of 91), lift 0.31; balanced 365: 4% (4 of 91), lift 0.26; wide 590:  (0 of 0) |
| law-fr-ombriere-hospitals | **DEAD** | 465 | 3% (13 of 465) | 3% | 4% | 1.09 | 0.73 | 24 | cautious 181: 2% (10 of 465), lift 1.47; balanced 365: 3% (13 of 465), lift 1.09; wide 500: 3% (16 of 465), lift 1.08 |
| law-uk-food-waste | **PARTIAL** | 238 | 3% (6 of 238) | 3% | 41% | 0.78 | 0.07 | 18 | cautious 90: 3% (6 of 238), lift 1.92; balanced 175: 3% (6 of 238), lift 0.78; wide 417:  (0 of 0) |

Why each is not PROVEN (bench wording):

- **law-de-khzg-deadline** (PARTIAL): fails: beats matched organisations without the signal (lift 1.23 (95% interval 0.91 to 1.66) over a baseline of 12%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2023-12-31: before 15% (82 of 543), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))
- **law-de-khzg-nrw-grant-list** (PARTIAL): fails: beats the same organisations on random days (lift 1.43 (95% interval 0.87 to 2.35) over a baseline of 17%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 0.29 (95% interval 0.21 to 0.39) over a baseline of 82%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2023-04-04: before 23% (31 of 133), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))
- **law-de-wpg-deadline-100k** (PARTIAL): fails: hit rate (0%, 95% interval 0% to 6.5% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 0.43 (95% interval 0.02 to 11.53) over a baseline of 1.2%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.00 (95% interval 0.02 to 49.52) over a baseline of 0%; need 1.5 with the lower end above 1.2); fails: lead time (median None days (need 30)); fails: holds after the cut date (cut 2025-06-30: before 0% (0 of 55), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score th
- **law-de-wpg-in-force** (PARTIAL): fails: hit rate (9.3%, 95% interval 5.8% to 15% (lower end must reach 10%)); fails: holds after the cut date (cut 2024-01-01: before 9.3% (16 of 172), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))
- **law-es-zbe-grant-list** (PARTIAL): fails: holds after the cut date (cut 2023-01-01: before 58% (36 of 62), after 28% (13 of 46))
- **law-es-zbe-population** (PARTIAL): fails: beats matched organisations without the signal (lift 0.87 (95% interval 0.64 to 1.18) over a baseline of 38%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2021-12-23: before 33% (49 of 149), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))
- **law-eu-afir-shore-power-ports** (PARTIAL): fails: beats the same organisations on random days (lift 1.38 (95% interval 0.85 to 2.22) over a baseline of 16%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 0.47 (95% interval 0.33 to 0.65) over a baseline of 48%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2023-09-22: before 23% (35 of 154), after 12% (1 of 8); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))
- **law-fi-ev-charging** (PARTIAL): fails: hit rate (5.9%, 95% interval 3.7% to 9.2% (lower end must reach 10%)); fails: holds after the cut date (cut 2023-12-31: before 5.9% (17 of 290), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))
- **law-fi-ryhti-permits** (PARTIAL): fails: hit rate (4.5%, 95% interval 2.6% to 7.7% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 1.51 (95% interval 0.64 to 3.58) over a baseline of 2.9%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 0.08 (95% interval 0.04 to 0.13) over a baseline of 60%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2024-01-01: before 4.5% (12 of 268), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))
- **law-fi-te2024** (PARTIAL): fails: beats matched organisations without the signal (lift 0.92 (95% interval 0.73 to 1.16) over a baseline of 80%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2023-11-22: before 77% (33 of 43), after 0% (0 of 2); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))
- **law-fr-biowaste-grant** (PARTIAL): fails: beats matched organisations without the signal (lift 1.09 (95% interval 0.90 to 1.31) over a baseline of 39%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2023-05-16: before 42% (134 of 317), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))
- **law-fr-biowaste-late** (PARTIAL): fails: beats matched organisations without the signal (lift 0.97 (95% interval 0.78 to 1.20) over a baseline of 19%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2024-01-01: before 18% (133 of 731), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))
- **law-fr-biowaste** (PARTIAL): fails: hit rate (8.1%, 95% interval 6.4% to 10% (lower end must reach 10%)); fails: beats matched organisations without the signal (lift 0.28 (95% interval 0.22 to 0.36) over a baseline of 29%; need 1.5 with the lower end above 1.2); fails: holds after the cut date (cut 2023-01-01: before 8.1% (63 of 777), after n/a (0 of 0); fewer than 10 signals on one side of the cut (one list or one date: score the next list when it is published))
- **law-fr-foam-sdis** (DEAD): no better than the same organisations on a random day: lift 0.26, interval 0.10 to 0.70, a lift of 1.5 is ruled out
- **law-fr-ombriere-hospitals** (DEAD): almost never followed by a tender: 2.8% of 465, interval tops out at 4.7%
- **law-uk-food-waste** (PARTIAL): fails: hit rate (2.5%, 95% interval 1.2% to 5.4% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 0.78 (95% interval 0.26 to 2.36) over a baseline of 2.8%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 0.07 (95% interval 0.03 to 0.14) over a baseline of 41%; need 1.5 with the lower end above 1.2); fails: lead time (median 18.5 days (need 30)); fails: holds after the cut date (cut 2025-10-07: before 2.6% (6 of 233), after 0% (0 of 5); fewer than 10 signals on one side of the cut (one list or one date: sco


## Back-test across the laws: who tendered in the last 12 months before the deadline

Cohort = covered bodies with no matching call 12 months before the deadline. Hit = first matching call before the deadline. Baseline = the same test in years before the law, or a group the deadline does not cover. Sources: the country sections below this table's rows (helper files in the work directory).

| Law (deadline) | Sector | Tendered in the last 12 months | Baseline | Lift | First call in the 12 months AFTER the deadline |
|---|---|---|---|---|---|
| Germany, hospital digitalisation KHZG (31 Dec 2024) | medical IT | 51 of 543 (9.4%) | 2 of 765 in 2019 (0.26%) | about 36 | 6 |
| France, bio-waste sorting (1 Jan 2024) | waste | 46 of 840 (5.5%) | 48 of 1,894 in 2019 and 2020 (2.5%) | 2.2 | 84 of 794 (10.6%) |
| Spain, low-emission zones (1 Jan 2023) | transport, IT | 34 of 149 (22.8%) | 0 of 265 towns of 20,000 to 50,000 | no number (baseline is zero) | 9, then 19 later |
| Finland, employment areas (1 Jan 2025) | services | 6 of 20 (30%) | 9 of 82 in 2021 to 2023 (11.0%) | 2.7 | 3 |
| Finland, charging points at non-residential buildings (31 Dec 2024) | energy | 13 of 277 (4.7%) | 9 of 859 (1.0%) | about 4.5 | 5 |
| England, weekly food-waste collection (31 Mar 2026) | waste | calls 10 of 213 (4.7%); calls or awards 36 of 186 (19.4%) | 15 of 946 (1.6%); 21 of 924 (2.3%) | 3.0; 8.5 | 5 in 8 months |
| Germany, heat plans, cities over 100,000 (30 Jun 2026) | engineering | 0 of 57 | 5 of 82 cities of 50,000 to 100,000, due 2028 (6.1%) | none | 0 |
| France, solar canopies, 32 regional hospitals (1 Jul 2026) | energy, construction | 2 of 26 | 1 of 31 four years earlier | too small | not yet known |
| France, fluorine-free foam, 97 fire services (10 Apr 2026) | other | 4 of 91 (4.4%) | 27 of 698 (3.9%) | 1.1 | not yet known |
| EU, shore power in TEN-T ports (31 Dec 2029) | energy | deadline not reached: 40 of 261 bodies have tendered since the law | 17% of the same bodies in the equal period before the law (bench) | 1.38 (bench) | not yet known |

Reading. A deadline lifts first-time buying by a factor of 2 to 5 where the law makes a new purchase (and by far more for German hospitals, where almost nobody bought such systems before). The absolute share stays low: in most laws under one covered body in ten tenders in the last year. The rest bought earlier, buy later, or buy by a route that leaves no notice.

## What contradicts the lane's premise or earlier claims

1. **"Every covered buyer must buy before the deadline" is false in the data.** French waste authorities tendered twice as often in the year after the date as in the year before (10.6% against 5.5%). The Dutch Environment Act wave and the Spanish bio-waste wave peak after their dates. The German heat-plan wave came when the law took effect (peak 159 calls in the second half of 2024), 18 to 24 months before the deadline, and the deadline year brought nothing.
2. **"Covered and no call" is not "has not bought".** Spot-checks by web search of the open lists: Germany 0 of 22 confirmed as not bought; France 2 of 10; Finland 0 of 12; England 0 of 12 with neither purchase nor plan; Spain 40 of 74 (the 18 Spanish towns found to have bought elsewhere are removed from the file). The open lists are lists of bodies to ask "by which route", not lists of certain tenders. Spain's is the only one where most names are real open demand.
3. **A grant list does not beat the law by itself.** France 42% against 39% for matched bodies; Finland 73% against 80%; German NRW list 23% against 82%. Only the Spanish list, which gives each town its own tender-start date, beats matched towns (lift 3.6).
4. **Dates in the brief that turned out different.** German hospitals: the first proof day is 31 Dec 2025 and "ordered" is enough for 2025 and 2026 (agreement of 20 Aug 2024); the calls followed the statutory date 1 Jan 2025 all the same. Finland: the employment areas were decided on 22 Feb 2024; the list naming the lead municipalities is dated 22 Nov 2023. Finland's building-data duty (Ryhti) now runs to January 2029. The EU foam date for PFOA moved to 3 Dec 2025 (web search only). England: the per-council grant list is public only from 7 Oct 2025; before that the figures went out by letter.
5. **Citation counts overstate demand.** Poland's e-invoicing mandate is cited in 750 calls, but only 91 from 28 buyers are IT purchases; the rest is an invoicing clause. The same holds for the Accessibility Act, the whistleblower directive and the Clean Vehicles Directive.
6. **A deadline with no wave.** AFIR art. 12 (electricity for parked aircraft, 31 Dec 2024): 13, 13 and 11 procedures in 2022, 2023 and 2024.
7. **Our own first Finnish count was wrong and is replaced.** It left out every Hilma call that the shared index shows only as a corrected version (one call procedure in six). Re-counted at 21:10 UTC on first-publication dates: employment areas with a matching call 29 to 31 of 45, median lead 496 to 431 days, 12-month back-test 8 of 22 (lift 4.0) to 6 of 20 (lift 2.7), bench lift 3.45 to 2.75; charging points 10 of 280 (lift about 5) to 13 of 277 (lift about 4.5); Ryhti grant lists 2 of 60 to 5 of 60. The effect got weaker, no verdict changed.


## Shore power in sea ports (EU, AFIR): the lead's own deep dive

**Verdict: PARTIAL** (bench card law-eu-afir-shore-power-ports).

**The law.** Regulation (EU) 2023/1804 (AFIR), published in the Official Journal on 22 Sep 2023, article 9: by 31 Dec 2029 every TEN-T core and comprehensive maritime port above a ship-call threshold (100 container-ship calls, 40 ro-ro passenger calls or 25 cruise calls a year) must be able to supply shore-side electricity for 90% of those calls. The ports are named one by one in Annex II of the TEN-T regulation (Reg. (EU) No 1315/2013; replaced by Reg. (EU) 2024/1679 on 28 Jun 2024).

**Where it is public.** Both texts are on EUR-Lex: https://eur-lex.europa.eu/eli/reg/2023/1804/oj and https://eur-lex.europa.eu/eli/reg/2024/1679/oj (Annex II, column "maritime port"). We parsed the annex: 320 maritime ports in 22 coastal EU states, 91 of them core. Each port was matched to the body that manages it by a fixed rule (a buyer in the tender data whose name holds a port word and the port name, plus a table for bodies that manage several ports, such as the 16 Italian port system authorities). That gives 261 bodies; 161 appear as buyers in the tender data, 100 do not (private, municipal or very small ports).

**Rule.** If a port body manages a TEN-T maritime port, expect its call for shore-side electricity within 730 days of the day the law and the list named the port (22 Sep 2023; 28 Jun 2024 for the 51 bodies whose ports are new on the 2024 list). Join: same body, and the notice names shore power in one of 12 languages (onshore power supply, OPS, Landstrom, walstroom, landstrøm, maasähkö, cold ironing, courant de quai ...).

**Numbers (bench).**

| | |
|---|---|
| Signals issued | 261 bodies (all); 162 can be scored |
| Hits in the window (730 days) | 36 of 162 = 22% |
| Baseline: same bodies, random days before the law | 16% (lift 1.38) |
| Same bodies, same length of time just before the law | 17% |
| Baseline: matched bodies without the signal | 48% (lift 0.47) |
| Median lead (law to call) | 327.5 days |
| Knob "how long we wait": cautious = 365 days | 19 of 162 = 12% |
| Knob "how long we wait": balanced = 730 days | 36 of 162 = 22% |
| Knob "how long we wait": wide = 1095 days | 43 of 154 = 28% |

**Why only PARTIAL, in plain words.** The ports were already buying shore power before the EU law: 17% of the same bodies had such a call in an equally long period just before it (Italy paid for it from its recovery plan in 2022 and 2023, Germany and the Nordic ports from national programmes). The law lifted that to 22%. The deadline is three years away, so most of the wave is still to come. All bodies got the signal on one of two days, so the bench cannot test a later cohort.

**Read by hand.** We opened all 39 calls that the rule linked (TED PDF, date read from the notice). 25 are a new shore-power purchase at least 30 days after the law: design, works or equipment. 5 Italian calls were published 7 days after the law and were prepared before it (recovery-plan money). 8 only mention shore power: electricity supply, maintenance of an existing plant, a battery store, ferry ramps. 1 was a wrong port match and was removed. So about two thirds of the hits are the purchase a supplier wants; only those 25 are in the pairs file. 7 of the 25 came after the 730-day window (up to 923 days), which is why the wide setting is the realistic one for a law with a six-year deadline.

**Our own count, by body (TED 2021-01-04 to 2026-11-27; a call counts if the body is the buyer or the notice names the port).**

| Group | Bodies | Call after the law | Of these: first call since 2021 | Call only before the law | No call at all |
|---|---|---|---|---|---|
| All bodies | 261 | 40 | 20 | 9 | 212 |
| Bodies found in the tender data | 161 | 39 | 19 | 9 | 113 |
| ... with a core port | 85 | 33 | 14 | 8 | 44 |
| ... comprehensive ports only | 76 | 6 | 5 | 1 | 69 |

First call after the law, by year: 2023: 8, 2024: 12, 2025: 14, 2026: 6. Median 500 days after the signal (n=40).

By country (sector: energy and transport infrastructure; all buyers are port bodies):

| Country | Bodies | Call after the law | No call at all |
|---|---|---|---|
| GRC | 41 | 1 | 40 |
| ESP | 32 | 3 | 29 |
| FRA | 25 | 3 | 22 |
| SWE | 25 | 0 | 24 |
| ITA | 22 | 10 | 7 |
| DEU | 18 | 5 | 13 |
| DNK | 17 | 4 | 13 |
| HRV | 15 | 1 | 14 |
| FIN | 15 | 3 | 11 |
| PRT | 13 | 2 | 11 |
| NLD | 11 | 1 | 8 |
| IRL | 6 | 0 | 6 |
| EST | 5 | 0 | 5 |
| LVA | 3 | 0 | 3 |
| POL | 3 | 1 | 2 |
| BEL | 3 | 2 | 1 |
| ROU | 2 | 1 | 1 |
| LTU | 1 | 1 | 0 |
| SVN | 1 | 0 | 1 |
| MLT | 1 | 1 | 0 |
| CYP | 1 | 1 | 0 |
| BGR | 1 | 0 | 1 |

**Worked cases (both ends opened; bundles in /bulk3/runs/prompthack-viran/evidence/law-eu-afir-shore-power-ports/).**

- **Aarhus Havn (DNK).** Signal 2023-09-22: the port is on the TEN-T list and AFIR art. 9 orders shore power by 31 Dec 2029 (https://eur-lex.europa.eu/eli/reg/2023/1804/oj). Tender 2024-03-19, 179 days later: "Onshore Power Supply System (OPS) – Port of Aarhus" (https://ted.europa.eu/en/notice/-/detail/164761-2024). No shore-power call from this body since 2021 before it.
- **Akcinė bendrovė Klaipėdos valstybinio jūrų uosto direkcija (LTU).** Signal 2023-09-22: the port is on the TEN-T list and AFIR art. 9 orders shore power by 31 Dec 2029 (https://eur-lex.europa.eu/eli/reg/2023/1804/oj). Tender 2023-11-28, 67 days later: "Elektros energijos tiekimo nuo kranto (onshore power supply) įrangos, skirtos ro-ro ir ro-pax terminalams, adresu Baltijos pr. 40A ir Minijo" (https://ted.europa.eu/en/notice/-/detail/721746-2023). No shore-power call from this body since 2021 before it.
- **Lučka uprava Rijeka (HRV).** Signal 2023-09-22: the port is on the TEN-T list and AFIR art. 9 orders shore power by 31 Dec 2029 (https://eur-lex.europa.eu/eli/reg/2023/1804/oj). Tender 2025-08-04, 682 days later: "Projektiranje i izgradnja OPS na AGCT i RGWCT" (https://ted.europa.eu/en/notice/-/detail/507836-2025). No shore-power call from this body since 2021 before it.

**Open predictions.** 221 bodies with no shore-power call after the law (file open-lead-afir.csv); 122 of them were found as buyers in the tender data, and 44 of those manage a core port and have had no call at all since 2021. Examples: ПРИСТАНИЩНА ИНФРАСТРУКТУРА ДП (BGR: Burgas); Niedersachsen Ports GmbH & Co. KG (DEU: Wilhelmshaven); aktsiaselts TALLINNA SADAM (EST: Tallinn); Port of Cork Company (IRL: Corcaigh or Cork); Dublin Port Company_411 (IRL: Baile Átha Cliath or Dublin); Shannon Foynes Port Company (IRL: Luimneach or Limerick); ΟΡΓΑΝΙΣΜΟΣ ΛΙΜΕΝΟΣ ΗΡΑΚΛΕΙΟΥ ΑΕ (GRC: Heraklion); Οργανισμός Λιμένος Πατρών Α.Ε. (GRC: Patras); Presidencia de la Autoridad Portuaria de A Coruña (ESP: A Coruña); Presidencia de la Autoridad Portuaria de la Bahía de Algecir (ESP: Algeciras); Consejo de Administración de la Autoridad Portuaria de Las P (ESP: Las Palmas de Gran Canaria Metropolitan Area); Autoridad Portuaria de Cartagena (ESP: Cartagena); Presidencia de la Autoridad Portuaria de Castellón (ESP: Castellón); Consejo de Administración de la Autoridad Portuaria de Santa (ESP: Santa Cruz de Tenerife Metropolitan Area).

**What a supplier does.** Take the open list, drop the ports below the ship-call thresholds (Eurostat port-call statistics; the regulation gives the three thresholds), and call the port body now: a first shore-power tender is usually a design or feasibility contract (Marseille, Cyprus, North Sea Port), the works follow a year or two later. In Greece 41 listed ports have no call from the port body; there the grid operator (HEDNO) tenders shore power for the ports, so watch the grid operator too.

**What to tune.** The window. 365 days is too short for a law with a six-year deadline; 730 days is the bench setting; at 1095 days 28% (43 of 154) of the bodies had tendered. A second useful knob outside the bench: core ports only (core bodies: 33 of 85 with a call after the law, comprehensive-only: 6 of 76).

**Who else sees it.** Everyone can read the regulation. Few have the port-by-port list joined to the tender history; shore-power makers know the big ports, less so the 229 comprehensive ones.

**Limits.** Port names are matched by text; a call that names neither the port nor the body is missed, and a body that bought through a utility or a city shows as open. 2021 and 2022 are searched on title and description only. The ship-call thresholds are not applied. Private terminal operators do not publish on TED.

## Law radar: finding the next deadline automatically

Tender notices quote the law they answer to. We pulled every EU act number ("Regulation (EU) 2023/1804" and the like) and every Finnish statute number from the full text of all TED tender calls from 2023 to Nov 2026 (script `scripts/radar_scan.py`; tables `data/radar_eu_acts.parquet`, 401,229 citations of 668 acts, and `data/radar_fi_acts.parquet`, 11,670 citations). An act whose citations start from zero and rise is a deadline wave in the making. No keyword list is needed: the act number is the key.

Acts of 2019 or later, cited in 40 or more tender calls, at least four times as often in 2025 and 2026 as in 2023 (counts are tender calls per year 2023, 2024, 2025, 2026 to 27 Nov):

| Act | What it is | Calls 2023 / 2024 / 2025 / 2026 | Buyers | Countries | Reading |
|---|---|---|---|---|---|
| (EU) 2024/573 | F-gas regulation (phase-out of fluorinated refrigerants) | 0 / 34 / 47 / 60 | 36 | 12 | **real demand**: cooling and heat-pump tenders now name it; a replacement wave for old chillers |
| (EU) 2023/1791 | Energy Efficiency Directive recast (3% renovation of public buildings a year, energy audits) | 0 / 6 / 12 / 57 | 36 | 5 | **real demand, just starting** (national laws were due Oct 2025) |
| (EU) 2022/2555 | NIS2 | 1 / 9 / 30 / 33 by act number; 476 procedures by name | 31 | 9 | **real demand** (see catalogue row 12) |
| (EU) 2022/2554 | DORA (IT resilience of financial bodies) | 0 / 7 / 13 / 38 | 19 | 6 | real demand in public banks and insurers |
| (EU) 2024/1735 | Net-Zero Industry Act (resilience criteria in tenders for solar, wind, batteries, heat pumps) | 0 / 7 / 23 / 35 | 16 | 5 | a rule on HOW to buy, from 30 Dec 2025 |
| (EU) 2023/1115 | Deforestation regulation | 0 / 4 / 4 / 51 | 23 | 7 | a clause for wood, paper and food tenders |
| (EU) 2024/1610, 2019/1242 | CO2 limits for heavy vehicles | 0 / 9 / 59 / 61 | 23 | 4 | bus and truck tenders |
| (EU) 2022/2560, 2023/1441 | Foreign Subsidies Regulation | 156 / 711 / 1189 / 1287 | 272 | 20 | procurement boilerplate, no demand |
| (EU) 2022/1031, 2025/1197 | International Procurement Instrument and its measure on medical devices from China | 1 / 6 / 574 / 1707 | 159 | 14 | **who may bid**: from June 2025 Chinese medical devices are shut out of large tenders; a market-access signal for European makers, mostly cited in Poland (medical CPV 33) |

So the radar separates three kinds of act: (a) acts that create a purchase (F-gas, energy efficiency, NIS2, DORA): the ones to build named-buyer lists for next; (b) acts that change how to buy (Net-Zero Industry Act, deforestation, vehicle CO2); (c) boilerplate. The same scan on Finnish statute numbers puts the employment-services act 380/2023 (1 / 13 / 22 / 27 calls, CPV 80 training) and the health and social care supervision act 741/2023 (4 / 67 / 18 / 4, CPV 85) at the top of the risers: the first is the reform we benched in section FI, found here without knowing about it; the second peaked in the year the act came into force (1 Jan 2024). The integration act 681/2023 (in force 1 Jan 2025) is the next riser: 1 / 6 / 9 / 11.

Direct citations of the acts in the catalogue: European Accessibility Act 2019/882: 92 calls but 8 buyers; EU digital identity 2024/1183: 28 calls, 6 buyers; AFIR 2023/1804: 23 calls, 9 buyers; AI Act 2024/1689: 14 calls, 8 buyers. Most buyers do not quote the act, so the radar finds the wave early but undercounts it; the named-buyer lists do the counting.


## Section DE: Germany

#### Headlines

1. **KHZG hospitals: PARTIAL** (both bench cards PARTIAL). The wave is real: 1,431 calls on TED, peaking at 338 in 2024H2 and falling to 101 in 2025H1.
2. KHZG back-test at 31 Dec 2024, N=12: 51 of 543 hospitals (9.4%) published their first KHZG-type call, median 153 days before the date. Counting only the five mandated services: 56 of 609 (9.2%). Pre-law baseline: 2 of 765 in 2019 (0.26%).
3. KHZG bench: the deadline rule scores 82/543 (15%), lift 1.86 over random days, median lead 159.5 days. The NRW grant-list rule scores 31/133 (23%), lift 1.43.
4. **Heat planning: no use as a deadline rule (bench card PARTIAL in name, 0 of 55 hits).** Of 80 cities over 100,000, 23 show a call (10 in 2023, 13 in 2024). In the 12 months before 30 Jun 2026: 0 of 57. For N=24: 5 of 62 (8.1%), against 23 of 100 for cities of 50-100k, which are not due until 2028.
5. Heat planning, variant "law takes effect 1 Jan 2024, call within 366 days": bench PARTIAL, 16/172 (9.3%) against 0.4% on random days, lift 13.08, median lead 192.5 days. The national wave was 59, 105, 159, 94, 38 calls per half-year from 2023H2.
6. **All-day school: wave measured, no bench.** 5,184 calls on TED, of which 2,957 planning and 1,494 works; 464 cite the legal right. Planning buyers with a later works call: 40 of 312 (12.8%) on TED, median 646.5 days; 25 of 159 (15.7%) on the national service.
7. **Bundles: 51 written, 51 valid.** NRW grant list: 22 hits and 14 misses. Deadline rule via the Bavarian hospital plan: 2 hits and 13 misses. Four were rejected and logged (0012, 0050, 0052, 0054). `pairs-de.csv` has 24 rows.
8. **Open predictions: 131 rows in `open-de.csv`, all KHZG.** Eight were removed after the national service showed a notice. Spot-check of 12: 0 confirmed "not bought", 7 bought by another route, 5 undetermined. None written for heat planning: all 10 cities spot-checked had a plan started or finished.
9. **Best case 1:** Kreiskliniken Günzburg-Krumbach. Bavarian hospital plan (file dated 18 Apr 2023), then a call on 13 Nov 2024 that cites "§ 19 Abs. 1 Nr. 3" and "Nr. 5 KHSFV": https://ted.europa.eu/en/notice/-/detail/689673-2024
10. **Best case 2:** Klinikum Lippe GmbH. NRW Landtag list of 4 Apr 2023 (5 grants, EUR 9,817,043), then a patient-portal call on 24 Jul 2024, 477 days later: https://ted.europa.eu/en/notice/-/detail/444841-2024
11. **Contradicts the brief:** the first proof day is 31 Dec 2025, not 31 Dec 2024, and "beauftragt" is enough for 2025-26 (GKV-SV/DKG agreement of 20 Aug 2024, § 6). The law's deduction period starts 1 Jan 2025. The calls followed the statutory date, not the proof day.
12. **Contradicts the lane premise:** "covered and no call on TED" is not an open prediction (0 of 22 spot-checks confirmed). For heat planning the wave came when the law took effect, 18-24 months before the deadline.
13. **Unfinished:** There is no nationwide hospital-naming list, only NRW and Bavaria. Heat planning has no bundles, because no dated document names the buyer. The Baden-Württemberg deadline (31 Dec 2023, 104 cities) is from search summaries only and is not testable on our data.
14. **Also unfinished:** the KWW and BBSR status registers were not machine-readable in the time. The Bavarian plan's signal date is the PDF's last-modified date, not a printed one. All-day school has no bench or bundles.
15. **One slip:** I ran `validate.py --help`, which validated the whole evidence root and rewrote `validate.json` in other lanes' bundles before stopping at a bundle with no `pair.json`. Nothing was deleted.

Everything is in `/bulk2/runs/prompthack-viran/work/w4-law-deadlines`. Seven idea lines are appended to `IDEAS.md`.


#### 1. Hospitals, KHZG 2% deduction: PARTIAL

**Law.** § 5 Abs. 3h KHEntgG: "für die Zeit ab dem 1. Januar 2025 einen Abschlag in Höhe von bis zu 2 Prozent des Rechnungsbetrags für jeden voll- und teilstationären Fall, sofern ein Krankenhaus nicht sämtliche in § 19 Absatz 1 Satz 1 Nummer 2 bis 6 der Krankenhausstrukturfonds-Verordnung aufgezählten digitalen Dienste bereitstellt."
- Law: https://www.gesetze-im-internet.de/khentgg/__5.html
- The five services (patient portal, care and treatment documentation, decision support, medication management, service requests): https://www.gesetze-im-internet.de/khsfv/__19.html

**Correction to the brief.** The GKV-SV/DKG agreement of 20 Aug 2024, § 6(1), says proof is due "jeweils zum 31.12. eines Jahres, erstmalig zum 31.12.2025". For 2025 and 2026 the answer "beauftragt" is enough. From 2027 use is measured too (this last point is from a search summary).
- Agreement: https://www.gkv-spitzenverband.de/media/dokumente/krankenversicherung_1/krankenhaeuser/abrechnung/zu___abschlaege/digitalisierung/DigitalisierungsabschlagsVb_mit_Anhaengen_1-4_20.08.2024.pdf

**Covered buyers and lists.** Every hospital billing under KHEntgG or BPflV is covered. Two dated documents name hospitals:
- Landtag NRW Drucksache 18/3846, "Ausgegeben: 04.04.2023": 242 operators, 1,099 grant lines, EUR 880.5M. https://www.landtag.nrw.de/portal/WWW/dokumentenarchiv/Dokument/MMD18-3846.pdf
- Krankenhausplan des Freistaates Bayern, Stand 1 Jan 2023; PDF created 27 Feb 2023, modified 18 Apr 2023. https://regierung.oberfranken.bayern.de/mam/service/gesundheit_verbraucherschutz/gesundheit/krankenhaeuser/2023_bayerischer-krankenhausplan.pdf
- No nationwide naming list was found; the Destatis hospital directory URLs returned 404.
- The nationwide cohort is therefore 765 hospital-named TED buyers with a call in 2021-2023.

**Rules.**
- Deadline rule: no KHZG-type call by 31 Dec 2023, so expect the first one within 366 days.
- Grant-list rule: named in the NRW list of 4 Apr 2023, so expect a KHZG call within 637 days.

**Tender side.** TED full text, Germany, Oct 2020 to 27 Nov 2026. A notice matches if it cites KHZG, or names an object word and has an IT CPV (48 or 72).
- 3,054 notices in total: 1,431 calls, 1,183 results, 238 direct-award pre-notices.
- Of the calls, 1,228 come from 313 hospital-named buyers and 203 from groups, holdings and districts.
- On the national Bekanntmachungsservice (exports Dec 2022 to Nov 2026), 143 of 872 hospital KHZG calls (16%) carry no EU legal basis, so TED misses about one in six.

**Wave.**

| Half-year | Calls | Buyers | Patient-portal calls |
|---|---|---|---|
| 2021H2 | 38 | 30 | 11 |
| 2022H1 | 87 | 58 | 16 |
| 2022H2 | 110 | 83 | 26 |
| 2023H1 | 182 | 120 | 43 |
| 2023H2 | 189 | 114 | 38 |
| 2024H1 | 221 | 104 | 56 |
| 2024H2 | 338 | 142 | 77 |
| 2025H1 | 101 | 47 | 35 |
| 2025H2 | 100 | 50 | 19 |
| 2026H1 | 36 | 19 | 18 |

- By month: Jul-Nov 2024 had 59 to 67 calls a month; Dec 2024 had 24; Jan 2025 had 14.
- Before the law: 13 object-word IT calls in all of Germany from Jan 2016 to Sep 2020.

**By object** (first calls per buyer per year, 2021 to 2025):

| Object | Calls | Buyers | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|
| Patient portal | 342 | 190 | 10 | 37 | 54 | 67 | 17 |
| Care documentation | 183 | 114 | 13 | 19 | 44 | 31 | 5 |
| Medication management | 141 | 89 | 12 | 22 | 32 | 17 | 5 |
| Decision support | 76 | 53 | 4 | 10 | 11 | 11 | 9 |

- The patient portal peaks in the deadline year; documentation and medication peak a year earlier; decision support is flat.
- Service requests (counted only when the notice also cites KHZG): 89 calls from 49 buyers, 48 of the calls in 2024.

**Back-test** (cohort of 765; hit = first call in (D-N, D]):

| D | N | Broad (any KHZG-type call) | Strict (five mandated services) |
|---|---|---|---|
| 31 Dec 2024 | 6 | 30/522 (5.7%) | 30/583 (5.1%) |
| 31 Dec 2024 | 12 | 51/543 (9.4%) | 56/609 (9.2%) |
| 31 Dec 2024 | 24 | 154/646 (23.8%) | 136/689 (19.7%) |
| 31 Dec 2025 | 12 | 6/492 (1.2%) | 6/553 (1.1%) |
| 31 Dec 2025 | 24 | 57/543 (10.5%) | 62/609 (10.2%) |

- Tail (D, D+12 months] for 31 Dec 2024: 6 hospitals.
- Median for N=12: 213 days from the start of the window, which is 153 days before D.
- Of the 51 broad hits, 40 name one of the five services; 11 only cite KHZG.
- Baseline (a), same buyers before the law: 2 of 765 in 2019 (0.26%); 4 of 765 in 2018-2019. Lift is about 36 (N=12) to 46 (N=24).
- First-call share per year (broad): 2021 4.3%, 2022 11.6%, 2023 15.9%, 2024 9.4%, 2025 1.2%. The year before the date is not the best year; 2024 is the peak in calls because early starters came back for the next module.
- 485 of 765 never show a KHZG-type call on TED. By size: 62% of buyers with 20 or more calls tendered, 39% with 5-19 calls, 24% with fewer than 5.
- Sector: medical IT only. Country: Germany only.

**Bench cards** (in `cards/`):
- `law-de-khzg-deadline`: PARTIAL. 82/543 (15%); random days 8.1%, lift 1.86 (1.32 to 2.62), passes; matched organisations 12%, lift 1.23, fails; median lead 159.5 days. Knob: 183 days 8.1% (44), 366 days 15% (82), 731 days 18% (95). One date, so no out-of-time check.
- `law-de-khzg-nrw-grant-list`: PARTIAL. 31 of 133 scoreable (23%); random days 17%, lift 1.43 (0.87 to 2.35); median lead 169 days. Knob: 365 days 17% (23), 637 days 23% (31), 1,002 days 25% (33). 109 of 242 operators never appear on TED.
- My own strict name match for the NRW list: 24 of 242 (9.9%) between list and deadline; 17 had tendered before the list.

**Worked cases** (bundles):
- Klinikum Lippe GmbH: list 4 Apr 2023 (5 grants, EUR 9,817,043), patient-portal call 24 Jul 2024, 444841-2024, 477 days.
- Kliniken der Stadt Köln gGmbH: 4 grants, EUR 11,997,761, digital care and treatment documentation call 2 Apr 2024, 191695-2024, 364 days.
- Kreiskliniken Günzburg-Krumbach: plan hospital in the Bavarian plan, no KHZG call up to 31 Dec 2023, call 13 Nov 2024, 689673-2024. The text names "Fördertatbestand 3 … §19 Abs. 1 Nr. 3 KHSFV" and "Fördertatbestand 5 … § 19 Abs. 1 Nr. 5 KHSFV".

**Evidence.**
- `law-de-khzg-nrw-grant-list`: 36 bundles (22 hits, 14 misses), all valid.
- `law-de-khzg-deadline`: 15 bundles (2 hits, 13 misses), all valid. Only 17 at-risk cohort hospitals matched a plan entry by strict name.
- Rejected and logged: 0012 (same name, different Land), 0050 (duplicate name variant), 0052 (archive storage, not a mandated service), 0054 (IT security, not required by the deduction).

**Open predictions.** `open-de.csv` has 131 TED-active hospitals with no KHZG-type notice on TED or under their name in the national service; 13 are on the NRW grant list.
- Spot-check of 12 by web search: 7 already have a portal or bought by a non-TED route (group rollout, below-threshold procedure, own build); 5 undetermined; 0 confirmed "not bought".
- The national re-check then removed 8 more.
- Treat the list as "ask which route", not "has not bought".
- Object-level lead: 110 of 233 still-active hospitals with a KHZG notice never named a patient portal.

**Supplier use.**
- Staff bids for the last five months before a statutory date (twice the 2023 monthly rate).
- Use the object order: documentation and medication come first, the portal last.
- Where a grant list names operators and amounts, call those with no call yet and ask about the route.
- Next dated step: use-based measurement from 2027.

**Knob.** N=6 gives 5.7%, N=12 gives 9.4%, N=24 gives 23.8%. Longer is better, because buying started two years early.

**Who else sees it.** Every hospital-IT vendor knows the law. Less used: the Landtag list with amounts per operator, and the measured object order.

**Why only PARTIAL.**
- Purchases go through group calls (203), incumbent-vendor modules (238 direct-award pre-notices), sub-threshold procedures and in-house builds.
- A law "deadline" is several dates.
- The match by words has false positives: 2 of 4 Bavarian hit candidates were rejected on reading.

#### 2. Municipal heat planning (WPG): bench PARTIAL in name, 0 hits, no use as a deadline rule

**Law (verified).** § 4 Abs. 2 WPG: "spätestens bis zum Ablauf des 30. Juni 2026" for municipal areas with more than 100,000 inhabitants on 1 Jan 2024; "30. Juni 2028" for the rest. https://www.gesetze-im-internet.de/wpg/__4.html
- Baden-Württemberg (old § 27 KlimaG: Stadtkreise and Große Kreisstädte by 31 Dec 2023; 104 per the ministry, 103 in another source) comes from search summaries only; the law text was not opened.

**List.** Destatis city list: 2,059 cities, 80 over 100,000, 115 with 50-100k. Population is as of 31 Dec 2024, not 1 Jan 2024; two cities sit within 500 of the line.

**Tender side.** "Wärmeplan" in the title, from two sources:
- TED: 81 calls.
- National Bekanntmachungsservice monthly exports: 520 calls from 495 buyers after de-duplication. At least 125 are under national rules; 299 state no legal basis.
- Completeness: the 2022-10 and 2022-11 exports returned HTTP 400, and sub-threshold publication there is not complete.

**Wave** (national service, calls per half-year): 2022H2 7; 2023H1 5; 2023H2 59; 2024H1 105; 2024H2 159; 2025H1 94; 2025H2 38; 2026H1 26; 2026H2 26. The peak is the year the law took effect.

**Back-test, D = 30 Jun 2026.** After manual review of all 26 matches for cities over 100,000 (3 false ones removed), 23 of 80 have a call: 10 in 2023, 13 in 2024, none after Sep 2024.

| N | Cities over 100k (due 2026) | Cities 50-100k (due 2028, baseline b) |
|---|---|---|
| 6 | 0/57 | 2/79 (2.5%) |
| 12 | 0/57 | 5/82 (6.1%) |
| 24 | 5/62 (8.1%) | 23/100 (23%) |

- Tail after the deadline: 0.
- First-call share in 2024: 13/70 (18.6%) for cities over 100k against 19/108 (17.6%) for 50-100k. The deadline does not separate the groups.
- 57 of the 80 large cities show no call at all (city states, Baden-Württemberg cities done by 2023, municipal utilities).
- Baden-Württemberg deadline: not testable. Only 4 of 106 BW cities over 20k show a call, and the tenders would predate our data.

**Bench.**
- `law-de-wpg-deadline-100k`: 0 of 55, lift 0.43. The bench labels it PARTIAL (its DEAD label needs the interval to rule out a lift of 1.5); with zero hits it is of no use.
- `law-de-wpg-in-force` (cities over 50k, 1 Jan 2024, 366 days): PARTIAL. 16/172 (9.3%); random days 0.4%, lift 13.08 (2.17 to 79.03); matched organisations 1.3%, lift 6.11; median lead 192.5 days; 19 of 23 real tenders caught. Knob: 183 days 3.5% (6), 366 days 9.3% (16), 731 days 9.9% (17). It fails on the hit-rate interval and has a single date.

**Worked cases** (one case each, both before the law took effect):
- Landeshauptstadt Düsseldorf, 522777-2023, 30 Aug 2023.
- Bundesstadt Bonn, 567677-2023, 20 Sep 2023.
- Stadt Wuppertal, 116912-2024, 26 Feb 2024, is 56 days after the law took effect.

**Open predictions for 2028: none written.** 77 cities of 50-100k show no call. All 10 spot-checked had a plan started or finished by a route with no notice in our data: the municipal utility or a city-owned company, an in-house contract, or an external firm with no notice found. KWW reports that in early 2026, 45% of municipalities were in process and 8% done; its atlas and the BBSR map were not machine-readable in the time.

**Supplier use.** Plan capacity for the 12 months after a planning law takes effect, and sell to municipal utilities as much as to city halls. The deadline year brings nothing.

**No bundles.** The law covers every municipality, and the city-list edition we hold was published after the tenders.

#### 3. All-day school (GaFöG): wave measured, no buyer list, no bench

**TED, Germany, calls with "ganztag":** 5,184 from 1,249 buyers.

| Half-year | Planning | Works | Care staff | Catering | Furniture | All |
|---|---|---|---|---|---|---|
| 2023H1 | 187 | 216 | 31 | 20 | 9 | 482 |
| 2023H2 | 247 | 158 | 14 | 9 | 3 | 449 |
| 2024H1 | 438 | 164 | 42 | 37 | 14 | 713 |
| 2024H2 | 449 | 115 | 21 | 14 | 13 | 631 |
| 2025H1 | 521 | 152 | 48 | 36 | 23 | 810 |
| 2025H2 | 382 | 180 | 49 | 4 | 10 | 646 |
| 2026H1 | 389 | 218 | 65 | 48 | 15 | 773 |
| 2026H2 | 344 | 291 | 21 | 7 | 6 | 680 |

- Totals: planning 2,957, works 1,494, care 291, catering 175, furniture 93.
- Planning peaks in 2025H1; works are highest in 2026H2, after the right starts on 1 Aug 2026.
- National service: 5,244 calls from 1,144 buyers (overlap with TED not removed). 596 are under VOB national rules. The category split there is by title words and is rough.

**Calls citing the legal right or GaFöG:** 464 on TED (403 of them planning; 156 with 2026-2029 next to the citation). Per half-year from 2023H1: 13, 14, 26, 43, 85, 85, 116, 82.

**Do planning buyers tender works later?**
- TED: 61 of 805 (7.6%), median 517 days. With a planning call up to 30 Jun 2024: 40 of 312 (12.8%), median 646.5 days.
- National service: 53 of 526 (10.1%), median 424 days. Up to 30 Jun 2024: 25 of 159 (15.7%), median 592 days.
- This is an undercount: works lots rarely repeat the word "Ganztag". Of 45 buyers whose planning call cites the 2026 right, 1 has a later works call tagged that way.

**Worked cases:**
- Samtgemeinde Nord-Elm, 422126-2023, 12 Jul 2023, canteen planning: "Kinder, die ab dem Schuljahr 2026/27 eingeschult werden, einen gesetzlichen Rechtsanspruch auf Ganztagsbetreuung".
- Stadt Overath, 627363-2023, 17 Oct 2023: "besteht ab 2026 ein Rechtsanspruch auf ganztägige Betreuung". Followed by works call 170676-2026 on 11 Mar 2026, 876 days later, for the same renovation. One case.
- Gemeinde Bad Essen, 541792-2024, 10 Sep 2024: "Durch das Ganztagsförderungsgesetz (GaFöG) vom 11.10.2021 hat der Bundestag zum 01.08.2026 einen Rechtsanspruch".

**Supplier use.** A planning call that cites the right names the school and the project about two years before the works lots; follow the works on the national service.


## Section FR: France


#### Headlines

- **Bio-waste (deadline 1 Jan 2024): PARTIAL.** Bench is PARTIAL on all three rule files. Cohort is the 1,083 collection authorities in ADEME SINOE 2021.
- Back-test at the deadline, 12 months before: 46/840 (5.5%), median 185 days, against 48/1,894 (2.5%) pooled for 2019 and 2020, lift 2.2. At 6 months 23/817 (2.8%), lift about 2.3; at 24 months 81/875 (9.3%), lift 1.9.
- **Contradicts the lane premise:** the buying peaks after the deadline. Of 794 authorities with no call on 1 Jan 2024, 84 (10.6%) published their first one in 2024, median 132 days late, lift 4.2. First-ever calls were 23 in H1 2023 and 51 in H1 2024.
- Grant-list rule (ADEME list dated 16 May 2023, 446 bodies), own count: 83/446 (18.6%) within 365 days, median lead 143 days, against 20/446 (4.5%) from 16 May 2019, lift 4.2. **Second contradiction:** on the bench, matched organisations without the grant score 39% against 42%, so the grant adds almost nothing over the law.
- **Solar canopies on hospital car parks: DEAD** (bench 13/465, 2.8%, lift 1.09). Own count for the 32 CHR at 12 months before 1 Jul 2026: 2/26, against 1/31 four years earlier. The overall BOAMP canopy wave is real (41 calls in 2019, 204 in 2025) but comes from local authorities and energy bodies.
- **Fluorine-free foam, 97 SDIS: DEAD** (bench 4/91, 4.4%, lift 0.26). Own count: 4/91 in the year to 10 Apr 2026 against 27/698 (3.9%) pooled for earlier years, lift 1.1.
- **Defibrillators: wave only, no rule built.** Commune and intercommunal calls rose from 4 in H2 2017 to 42 in H2 2019, then 21 to 31 per half-year to 2021 and 12 in H1 2022. Hospitals show no wave.
- **Bundles:** 98 written, 98 validate (re-run at 19:31). Grant rule: 75 hits and 12 misses. Bio-waste: 11 opens. None for canopies, foam or defibrillators, because no dated official document names those buyers.
- **Pairs:** 75 rows, W4LD-FR-0001 to 0075, all grant-list row to BOAMP call. 17 of the 75 tenders cite the duty or its date; a few have leads of only 1 to 3 days.
- **Open predictions:** 744 rows (635 bio-waste, 24 CHR canopy, 85 SDIS foam). Spot check of 10 bio-waste rows: 2 show no purchase, 6 bought outside BOAMP (3 through the treatment syndicate), 2 had tendered. Of 7 CHR checked by web search, none shows a canopy call.
- **Best case 1:** CU Le Creusot Montceau-les-Mines, on the grant list 16 May 2023, call BOAMP 23-162923 on 25 Nov 2023 (193 days), https://www.boamp.fr/pages/avis/?q=idweb:23-162923. The notice cites the AGEC duty "d'ici le 31/12/23". Bundle W4LD-FR-0043.
- **Best case 2:** Thonon Agglomération, same list, call BOAMP 23-127234 on 14 Sep 2023 (121 days), https://www.boamp.fr/pages/avis/?q=idweb:23-127234. Bundle W4LD-FR-0034.
- **Brief is out of date on PFOA:** the foam date moved from 4 Jul 2025 to 3 Dec 2025 (Delegated Regulation (EU) 2025/1399). APER art. 40 was amended by Loi n° 2025-1129 of 26 Nov 2025, and sources disagree on the postponed dates. Both come from web search only; Legifrance returned 403 and I did not open the EUR-Lex text.
- **Also open:** the 10,000 m² car-park size for the 24 CHR is assumed, not from a register. The SINOE list on data.ademe.fr is dated 18 Sep 2026, so it cannot serve as a dated signal document.

Tender side for all four obligations is the BOAMP open API next to our TED extracts. Each `corpus_extra` list is complete for one slice only: every BOAMP notice, all kinds, 1 Jan 2015 to 27 Nov 2026, whose full text matches the term. It is not complete for other BOAMP tenders.

| Term | Notices |
|---|---|
| biodéchet(s) / composteur(s) / déchets alimentaires | 10,584 |
| ombrière(s) | 1,525 |
| émulseur(s) | 140 |

A "call" is a BOAMP `APPEL_OFFRE` (or TED competition notice) whose object text matches the term.

##### 1. Bio-waste sorting at source — PARTIAL

- **Law:** Loi n° 2020-105 (AGEC) art. 88, Code de l'environnement L. 541-21-1. From 1 Jan 2024 the duty covers every producer, including local authorities running the waste service. The date was confirmed through the mayors' association note (https://www.amf.asso.fr/documents-biodechets-quelles-sont-obligations-au-1er-janvier-2024-/41814) and is quoted in the tenders themselves.
- **Covered list:** 1,083 collection authorities in ADEME SINOE 2021 (https://data.ademe.fr/datasets/indicateurs-collecte-tonnage-des-flux); 323 already collected bio-waste separately.
- **Dated list that names buyers:** ADEME "PDR - Bilan tri à la source et valorisation des biodéchets" (https://data.ademe.fr/datasets/pdr-bilan-tri-a-la-source-et-valorisation-des-biodechets), 446 grant beneficiaries, created and last changed 16 May 2023.
- **Rules:**
  - A: no call by 1 Jan 2023, so first call within 365 days.
  - C: no call by 1 Jan 2024, so first call within 365 days.
  - B: on the grant list, so a call within 365 days.
- **Wave, BOAMP calls by year:** 2015 127, 2016 113, 2017 120, 2018 160, 2019 193, 2020 175, 2021 254, 2022 306, 2023 452, 2024 568, 2025 400, 2026 (to 27 Nov) 298.
- **First-ever calls of covered authorities by half-year:** 2023H1 23, 2023H2 23, 2024H1 51, 2024H2 33, 2025H1 20, 2025H2 17, 2026H1 7, 2026H2 10.
- **Calls citing the duty or its date:** 12/193 in 2019, 65/452 in 2023, 113/568 in 2024.

Back-test at 1 Jan 2024. Cohort is covered authorities with no call from 2015 to the deadline minus N months; buyers are joined by normalised name plus département. 427 of the 1,083 have any call 2015-2026.

| N months | Hits / cohort | Rate | Median days | Baseline (same buyers, before the law) | Lift |
|---|---|---|---|---|---|
| 6 | 23/817 | 2.8% | 61 | H2 2019 13/945 (1.4%); H2 2020 10/924 (1.1%) | about 2.3 |
| 12 | 46/840 | 5.5% | 185 | 2019 30/962; 2020 18/932; pooled 48/1,894 (2.5%) | 2.2 |
| 24 | 81/875 | 9.3% | 428 | 2019-2020 48/962 (5.0%) | 1.9 |

- **After the deadline:** 84/794 (10.6%) in 2024, median 132 days, lift 4.2; 37/710 (5.2%) in 2025.
- **With a fixed 4-year look-back:** 55/869 (6.3%) for 2023 and 97/832 (11.7%) for 2024.
- **Grant rule knob, own count:** 181 days 48 (10.8%) against 8 (1.8%); 365 days 83 (18.6%) against 20 (4.5%); 730 days 119 (26.7%) against 47 (10.5%). Intercommunal bodies only: 75/274 (27.4%) against 19 (6.9%).

Bench cards (the bench joins names more loosely, so its counts are higher). All three fail the matched-organisations check and the cut-date check, since each has one date.

| Rule | Verdict | Hit rate | Lift over random days | Matched organisations | Median lead | Knob 181 / 365 / 730 |
|---|---|---|---|---|---|---|
| A | PARTIAL | 8.1% (63/777) | 2.35 | 29% | 165 days | 4.5% / 8.1% / 24% |
| C | PARTIAL | 18% (133/731) | 7.03 (4.40 to 11.25) | 19% | 84 days | 14% / 18% / 25% |
| B | PARTIAL | 42% (134/317) | 3.36 | 39% (lift 1.09) | 283 days | 16% / 42% / 55% |

- **Worked cases** (signal is the grant-list row of 16 May 2023):
  1. CU Le Creusot Montceau-les-Mines: BOAMP 23-162923, 25 Nov 2023, 193 days, cites the law. Bundle W4LD-FR-0043.
  2. Thonon Agglomération: BOAMP 23-127234, 14 Sep 2023, 121 days, composters and bin shelters "pour le tri à la source des biodéchets". Bundle W4LD-FR-0034.
  3. CA Rochefort Océan: BOAMP 23-102897, 21 Jul 2023, 66 days, https://www.boamp.fr/pages/avis/?q=idweb:23-102897. Bundle W4LD-FR-0019.
- **Open predictions:** 635 authorities with no call on BOAMP (2015 on) or TED (2021 on); 489 of them reported zero separately collected bio-waste in 2021.
- **Spot check of 10:**
  - No purchase found: CC Causses et Vallée de la Dordogne; CC du Pays de Stenay et du Val Dunois (preliminary study only).
  - Bought outside BOAMP: 3 through the treatment syndicate (Evolis 23, SYVADEC, SYDED 87) and 3 by small own purchase.
  - Had tendered: CC du Centre Haut-Rhin (BOAMP 22-78516, the name join is now fixed) and CC Gâtine-Racan (a composter lot in a 2024 contract).
  - So "no call on BOAMP" means "not bought" for about 2 in 10.
- **Supplier use:** take the authorities without a call, drop those served by a syndicate framework, and call the rest. About one in ten tendered in the year after the deadline, against one in forty in a normal year.
- **Who else sees it:** anyone reading BOAMP sees the calls; nobody publishes the "covered but not yet tendered" list.

##### 2. Solar canopies on car parks — DEAD for hospitals

- **Law:** Loi APER n° 2023-175 art. 40. Base deadlines of 1 Jul 2026 (over 10,000 m²) and 1 Jul 2028 (1,500 to 10,000 m²) agree across secondary sources. The article was modified by Loi n° 2025-1129 of 26 Nov 2025 (mixed vegetation option, conditional extra delay); the official paragraph was not opened.
- **Covered list:** FINESS legal entities, 32 CHR and 490 CH (https://www.data.gouv.fr/datasets/finess-extraction-des-entites-juridiques/). The register gives no car-park area.
- **Wave, BOAMP canopy calls by year:** 2015 6, 2016 23, 2017 31, 2018 56, 2019 41, 2020 51, 2021 83, 2022 85, 2023 123, 2024 202, 2025 204, 2026 150. Medical buyers account for 0 to 9 per half-year.
- **Any canopy call 2015-2026:** 8 of 32 CHR and 18 of 490 CH.
- **Back-test, CHR, deadline 1 Jul 2026:** 6 months 1/25; 12 months 2/26 (7.7%); 24 months 5/29 (17.2%). Baseline at 1 Jul 2022: 1/31 for both 12 and 24 months.
- **CHR plus CH at 12 months:** 6/506 (1.2%) against 2/518 (0.4%). The numbers are too small to claim anything.
- **Bench:** DEAD, 2.8% (13/465), lift 1.09, matched organisations 3.9%, median lead 24 days. Knob 181 / 365 / 500 days: 2.1% / 2.8% / 3.4%.
- **False joins in the card:** the bench credits one CHI Elbeuf-Louviers concession (BOAMP 25-84432) to several other hospitals.
- **One real case:** Assistance Publique-Hôpitaux de Paris, design-build canopy at Louis Mourier, BOAMP 25-140629, 21 Dec 2025.
- **Open predictions:** 24 CHR with no canopy call.

##### 3. Fire services and fluorine-free foam — DEAD

- **Law:** Regulation (EU) 2024/2462 (PFHxA), 10 Apr 2026 for public fire services, confirmed by search. Regulation (EU) 2025/1988 is in force from 23 Oct 2025, with a general ban on 23 Oct 2030 and fire-brigade training use until 23 Apr 2027.
- **Covered list:** exactly 97 SDIS with a 2024 or later budget in the OFGL accounts (https://www.data.gouv.fr/datasets/comptes-des-sdis-2012-2025).
- **Wave:** none. 65 SDIS foam calls in 12 years, from 31 distinct services, 3 to 10 a year.
- **Back-test:** of the SDIS with no call in the 24 months to 10 Apr 2025, 4/91 (4.4%) tendered by 10 Apr 2026 (départements 08, 30, 51, 72). Earlier years pooled: 27/698 (3.9%). Lift 1.1.
- **Bench:** DEAD, 4.4% (4/91), against 19% for the same organisations on random days (lift 0.26) and 14% for matched organisations. Knob: 181 days 2.2%, 365 days 4.4%, 590 days not scoreable yet.
- **What the rules do create:** a new tender type for disposal of fluorinated foam (SDIS 76 in 2024, SDIS 08 in Oct 2025, SDIS 35 in Sep 2026) and "sans fluor" supply (Pas-de-Calais Mar 2024, Sarthe Oct 2025, SIS Bas-Rhin Sep 2026).
- **Open predictions:** 85 SDIS with no foam call since 10 Apr 2023.

##### 4. Defibrillators — wave only

- **BOAMP calls by year:** 2015 51, 2016 26, 2017 27, 2018 52, 2019 84, 2020 74, 2021 87, 2022 43, 2023 62, 2024 67, 2025 60, 2026 41.
- **Commune and intercommunal calls by half-year:** 2017H2 4, 2018H2 11, 2019H1 14, 2019H2 42, 2020H1 21, 2020H2 27, 2021H1 31, 2021H2 26, 2022H1 12.
- There is a wave before each date of décret n° 2018-1186, strongest before 1 Jan 2020. No covered list and no bench file were built.


## Section ES: Spain and Poland

#### Headlines

1. **Spain ZBE, grant-list rule: PARTIAL (bench card).** Both lists: 49 of 108 hit (45%), lift 4.7 over random days and 3.6 over matched buyers, median lead 118 days, 81 of 127 tenders caught. The one failed check is "holds after the cut date": first list 36 of 62 (58%), second list 13 of 46 (28%).
2. **Same rule, my stricter test** (title names the zone, object is not vehicles). First list, 23 Feb 2022: 32 of 60 (53%) within 312 days, median lead 114 days, against 2 of 90 covered towns without a zone grant (lift 24). Second list, 27 Apr 2023: 12 of 46 (26%), median lead 265 days, against 0 of 58.
3. **Spain ZBE, law rule: PARTIAL (bench card).** 149 towns over 50,000. The card shows 37 hits (25%) at 374 days and 49 (33%) at 739 days, lift 3.2 over random days; it fails the matched-buyers check (0.87, only 12 controls). My strict back-test at 1 Jan 2023: N=6 gives 11 of 126 (8.7%), N=12 and N=24 give 34 of 149 (22.8%); baseline 20,000 to 50,000 is 0 of 265.
4. **The wave follows the grant dates, not the legal deadline.** Strict calls per half-year: 2022 H1 32, 2022 H2 20, 2023 H1 6, 2023 H2 8, 2024 H1 22. The peak month is June 2022 (20 calls), the grant's "start the tender before 15 Jun 2022" date.
5. **Open predictions: `open-es.csv`, 56 rows.** 74 covered towns have no call on TED. I ran one web search for each of the 74 (not just 10): 40 not bought, 18 bought outside TED, 16 not conclusive. The 18 are removed. 15 of the 56 are also named with a zone action in a grant list.
6. **Subsidy link checked in the BOE.** Real Decreto-ley 17/2025 (BOE-A-2025-26459) and 45/2026 (BOE-A-2026-24703) make the 2026 and 2027 transport aid depend on a zone in operation.
7. **Bundles: 255 written, 255 validate.** `law-es-zbe-grant-list` has 106 (44 hits, 62 misses); `law-es-zbe-population` has 149 (34 hits, 59 misses, 56 open). `pairs-es.csv` has 46 rows, one per tender.
8. **Best case 1:** Ayuntamiento de Málaga, in the list of 23 Feb 2022 with "Zona bajas emisiones Málaga", 3,749,296.62 EUR. Call on 13 Apr 2022, 49 days later: https://ted.europa.eu/en/notice/-/detail/194560-2022
9. **Best case 2:** Ayuntamiento de Palencia, in the second list of 27 Apr 2023 with a zone access-control action. Call on 27 Sep 2023, 153 days later: https://ted.europa.eu/en/notice/-/detail/581998-2023
10. **Spain bio-waste: no pre-deadline wave (measured, not benched).** Ley 7/2022 art. 25.2 read on boe.es (30 Jun 2022 over 5,000 inhabitants, 31 Dec 2023 the rest). Calls were 6 in 2022 H1 and peaked at 64 in 2025 H2, so the wave trails the deadline. No cohort back-test, bench file or bundles.
11. **Poland KSeF: no purchase wave on TED (measured, not benched).** Of 750 calls citing KSeF (136 buyers), only 91 calls from 28 buyers are IT purchases; the rest are invoice clauses. Before the January 2024 postponement there were 2 calls, so the postponement shows no drop. Of 181 buyers with an earlier accounting or ERP call, 4 (2.2%) later published an IT call citing KSeF.
12. **Contradicts earlier claims:** "about 149" is exactly 149; the KSeF tag overstates purchases about eightfold; a TED-only open list was wrong for 18 of 74 names.
13. **Unfinished:** the national platform (PLACSP) refused our requests, so sub-threshold contracts are missing. The second definitive grant list is parsed but not used. Bio-waste and KSeF have no bench file, bundles or open rows.
14. **Caveats:** the web checks are one search each from secondary sources. The bench counts description mentions, so its hit counts sit slightly above my strict ones.

Written 2026-11-28. The tender side is TED calls only, 2021-01-01 to 2026-11-27. Counts are measured unless a line says "web search" or "one case".

#### 1. Spain, low-emission zones (ZBE)

**Verdict: PARTIAL (bench card) for both rules.** The grant list predicts tenders well in the first call and less well in the second. The law alone is a weak timing rule but gives a real list of open buyers.

##### The law
- Ley 7/2021, art. 14.3: municipalities over 50,000 inhabitants and island territories must set up low-emission zones "antes de 2023". Deadline 1 Jan 2023. https://www.boe.es/buscar/act.php?id=BOE-A-2021-8447
- The same article covers municipalities over 20,000 when air-quality limits are exceeded. So the 20,000 to 50,000 group is not a perfectly clean baseline.
- Real Decreto 1052/2022 (BOE-A-2022-22689) sets the minimum content of a zone. Real Decreto 953/2026 changed its art. 10.3 (BOE 6 Nov 2026): https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-23268
- Money is tied to it, read in the BOE text. Real Decreto-ley 17/2025 makes the 2026 public-transport aid for municipalities over 50,000 depend on a declaration that a zone is active or will run during 2026. Real Decreto-ley 45/2026 repeats this for 2027. https://www.boe.es/diario_boe/txt.php?id=BOE-A-2025-26459 and https://www.boe.es/diario_boe/txt.php?id=BOE-A-2026-24703

##### Who is covered, and where the list is public
- 149 municipalities had more than 50,000 inhabitants on 1 Jan 2021 (figures made official by Real Decreto 1065/2021, BOE-A-2021-21293, 23 Dec 2021). List: https://www.ine.es/pob_xls/pobmun21.xlsx (INE; reuse with the source named).
- Baseline: 265 municipalities with 20,000 to 50,000 inhabitants, same file.
- Second official source that names buyers: the Transport Ministry grant programme for low-emission zones (recovery plan). Reuse terms of the ministry PDFs were not checked.
  - First call: provisional resolution of 17 Feb 2022, announced in BOE-B-2022-5596 on 23 Feb 2022. It has 169 municipal beneficiaries and 656 actions. 60 municipalities have a zone action (59 over 50,000, plus Soria), plus 2 groupings. https://cdn.transportes.gob.es/portal-web-transportes/recursos-web/transportes/media/document/2022-02-17_resolucion_provisional_prtr_eell_2021-f.pdf
  - Second call: provisional resolution of 18 Apr 2023, announced in BOE-B-2023-12396 on 27 Apr 2023. It has 139 applicants; 46 municipalities have a zone action (45 over 50,000), 13 of them also in the first list. https://cdn.transportes.gob.es/portal-web-sede/documentos/230414_resolucion_provisional_2a_convocatoria_v5_v.pdf
- The first call's final order (20 May 2022, BOE-B-2022-16300) gives each action three dates: start the tender before 15 Jun 2022, award 60% of the grant by the end of Nov 2022, finish before 31 Dec 2023 (567 actions) or 31 Dec 2024 (89).
- Not covered by us: island councils.

##### The rules, one sentence each
- Rule A (law): if a Spanish municipality has more than 50,000 inhabitants, expect its tender call naming the low-emission zone before 1 Jan 2023.
- Rule B (grant list): if a municipality is named with a low-emission-zone action in a ministry grant list, expect its tender call naming the zone within 312 days.

##### What counts as a matching tender
- Strict test: a TED call (not an award or prior notice) from the municipality or its municipal company, whose title names the zone after the grant programme's name is removed, and whose object is not buses, bicycles or other vehicles. 118 calls pass; 107 of them come from 64 municipalities in our two groups.
- Looser tests for comparison: "description" (zone named in title, lots or description: 146 calls) and "full text" (220 calls). The bench uses the description test.

##### The wave (strict test, TED calls)
| Half-year | Calls | Buyers | Municipalities |
|---|---|---|---|
| 2021 H2 | 0 | 0 | 0 |
| 2022 H1 | 32 | 24 | 22 |
| 2022 H2 | 20 | 18 | 16 |
| 2023 H1 | 6 | 4 | 3 |
| 2023 H2 | 8 | 8 | 8 |
| 2024 H1 | 22 | 16 | 15 |
| 2024 H2 | 8 | 8 | 7 |
| 2025 H1 | 7 | 4 | 4 |
| 2025 H2 | 9 | 4 | 3 |
| 2026 H1 | 2 | 1 | 1 |
| 2026 H2 (to 27 Nov) | 4 | 3 | 2 |

- Months of 2022: Apr 9, May 3, Jun 20, Jul 2, Aug 5, Sep 1, Oct 5, Nov 5, Dec 2. The peak is the month of the grant's tender-start date.
- The second wave (2023 H2 to 2024 H1) follows the second grant list.
- Sector of the 118 calls by first CPV code: IT and electronics 57, transport 40, other 10, services 6, energy 3, construction 2.

##### Back-test, rule A (law), deadline D = 1 Jan 2023
"At D minus N months, take every covered town that has not tendered yet. How many tender before D?"

| N | Covered, strict test | Baseline 20,000 to 50,000 | Median days from the cut | Description test |
|---|---|---|---|---|
| 6 | 11 of 126 (8.7%) | 0 of 265 | 112 | 11 of 123 vs 0 of 264 |
| 12 | 34 of 149 (22.8%) | 0 of 265 | 167 | 37 of 149 (24.8%) vs 1 of 265, lift 65 |
| 24 | 34 of 149 (22.8%) | 0 of 265 | 532 | 37 of 149 vs 1 of 265 |

- At the strict test the baseline is zero, so no lift number can be given. At the full-text test: 44 of 148 (29.7%) against 4 of 264 (1.5%), lift 20.
- N = 24 equals N = 12 because no town tendered in 2021.
- After the deadline (strict): 9 more towns tendered within 12 months, 19 later, 87 never on TED.
- No "before the law" comparison is possible: our text starts in January 2021 and the law is from May 2021.

##### Back-test, rule B (grant list), strict test
First list, signal date 23 Feb 2022:

| Wait | Towns with a zone action | Covered towns without one | 20,000 to 50,000 | Median lead | Lift |
|---|---|---|---|---|---|
| 112 days (to 15 Jun 2022) | 13 of 60 (21.7%) | 1 of 90 (1.1%) | 0 of 265 | 65 days | 20 |
| 312 days (to 1 Jan 2023) | 32 of 60 (53.3%) | 2 of 90 (2.2%) | 0 of 265 | 114 days | 24 |
| 676 days (to 31 Dec 2023) | 35 of 60 (58.3%) | 8 of 90 (8.9%) | 0 of 265 | 117 days | 6.6 |

Second list, signal date 27 Apr 2023 (the out-of-time test):

| Wait | Towns with a zone action | Covered towns with no zone action in either list | Median lead |
|---|---|---|---|
| 112 days | 0 of 46 | 0 of 58 | none |
| 312 days | 12 of 46 (26.1%) | 0 of 58 | 265 days |
| 676 days | 17 of 46 (37.0%) | 2 of 58 (3.4%) | 274 days |

- Of the 34 second-list towns with no earlier zone call, 10 (29%) tendered within 312 days.
- Four towns with a zone action were rejected for lack of budget in the first list: 0 of 4 tendered.
- Reading: the law alone does not move towns; the grant does. The second list worked more slowly and less often than the first. The first-list calls bunch at 112 to 119 days, around the grant's tender-start date of 15 Jun 2022; we did not read the second call's dates.

##### The bench cards (Signal Lab, run on Fly)
- `law-es-zbe-grant-list`, both lists: **PARTIAL**.
  - 108 signals, 49 hits (45%, interval 36% to 55%).
  - Lift 4.7 over the same buyers on random days; 3.6 over matched buyers without the signal (baseline 12%).
  - Median lead 118 days. 81 of 127 tenders in scope caught (64%).
  - Nine of ten checks pass. It fails "holds after the cut date" (cut 1 Jan 2023): before 36 of 62 (58%), after 13 of 46 (28%).
  - Knob: 112 days gives 17 (16%), 312 days 49 (45%), 676 days 56 (52%).
- First run with the first list only: PARTIAL, 36 of 62 (58%), lift 6.4 and 4.1, lead 114 days. Its only failure was that one date cannot be tested out of time.
- `law-es-zbe-population`: **PARTIAL**.
  - 149 signals. Hits: 37 (25%) at 374 days, 49 (33%) at 739 days, 61 (41%) at 1,104 days.
  - Lift 3.2 over random days.
  - It fails "beats matched organisations" (0.87, with only 12 control buyers at 38%) and the cut-date check (one date).
- The bench uses the description test, so its counts sit slightly above our strict ones (36 against 32 and 13 against 12 for the lists; 37 against 34 for the law).
- Cards: `/bulk2/runs/prompthack-viran/work/w4-law-deadlines/cards/law-es-zbe-grant-list.md` and `law-es-zbe-population.md`. Signal files: `hackathon/lab/signals/w4/law-es-zbe-grant-list.json` and `law-es-zbe-population.json`.

##### Where the covered towns stand today (open predictions)
- Of the 149 covered towns, 62 have a strict call on TED and 75 have a call that mentions the zone anywhere. 74 have none.
- We ran one web search for each of the 74 on 2026-11-28. Sources were press and zone guides; the contracting platform itself was not opened.
  - 18 had bought outside our TED match: national or regional platform, small contracts, a municipal company, or other wording. Examples from the search: Torrejón de Ardoz (contract of 199,337 EUR signed 3 Dec 2024), Zamora (camera supply at about 18,000 EUR), Bilbao, Sevilla, Zaragoza.
  - 40 had not bought: no zone in force and no camera tender found.
  - 16 were not conclusive.
- So about one in four TED-only "open" names was false.
- `open-es.csv` holds the 56 towns left. 15 of them are also named with a zone action in a grant list (5 in the first, 10 in the second). Examples from the second list: Marbella 2,974,316.03 EUR, Gandia 691,817.14 EUR, Eivissa 653,385.00 EUR.
- The first 14 spot-checks alone gave 6 not bought, 6 bought, 2 unclear.

##### Worked cases
1. **Hit, first list.** Saw on 23 Feb 2022: Ayuntamiento de Málaga with the action "Zona bajas emisiones Málaga", 3,749,296.62 EUR. Predicted: a call naming the zone before 1 Jan 2023. Happened: 13 Apr 2022, 49 days later, a call for the zone's access control system. https://ted.europa.eu/en/notice/-/detail/194560-2022
2. **Hit, second list.** Saw on 27 Apr 2023: Ayuntamiento de Palencia with an action for access control, signs and management of the zone. Happened: 27 Sep 2023, 153 days later. https://ted.europa.eu/en/notice/-/detail/581998-2023
3. **Miss for the law, hit for the second list.** Albacete has 172,722 inhabitants, so it was covered from 23 Dec 2021. It published no zone call before 1 Jan 2023. It was named with a zone action on 27 Apr 2023, and its first call naming the zone came on 27 Sep 2023, 153 days later. https://ted.europa.eu/en/notice/-/detail/580882-2023
4. **Open (one case, web search, not verified at the source).** Barakaldo, 100,907 inhabitants. Press in June 2026: zone map approved, about 2 million EUR and 18 camera points foreseen. No call on TED to 27 Nov 2026.

##### What a supplier would do with it
- A seller of plate-reading cameras, traffic control software, signs or air-quality sensors takes the 56 open towns and watches their buyer profile on the national platform.
- Pressure dates now: the 2026 and 2027 transport aid needs a zone in operation during the year, and Real Decreto 953/2026 asks towns to show the zone works.
- Sizes seen: from about 18,000 EUR (web search) to 3.7 million EUR (grant amount). Many contracts are under the EU threshold, so TED alone is not enough.
- For timing, use the grant lists, not the law. After the first list the median lead was 114 days; after the second, 265 days.

##### The knob
- Rule A, N months before the deadline: 6 gives 11 of 126 (8.7%); 12 gives 34 of 149 (22.8%); 24 gives 34 of 149 (22.8%). Baseline 0 of 265 each time.
- Rule B, days after the list: 112 gives 13 of 60 then 0 of 46; 312 gives 32 of 60 then 12 of 46; 676 gives 35 of 60 then 17 of 46.

##### Who else can see it
- Everyone. The law, the population list and the grant lists are public, and the press prints lists of towns without a zone.
- The edge is small: we found nobody publishing the joined table (town, grant action, dates, "has it tendered yet").

##### Limits
- TED only. The national platform's open data refused our requests from this machine and from Fly.
- Buyer matching is by name and tax number, with a short hand-made list of municipal companies. Others can be missed.
- The grant programme also pays for buses, bicycles and street works. The strict test removes 6 such calls by object, 11 that only name the programme, and 11 that name the zone only in the description.
- The web checks are one search each from secondary sources.
- In second-list bundles the quoted line is the action text; the town name and tax number are on the same page in `signal.txt`.

##### Files
- Pairs: `pairs-es.csv` (46 rows, one per tender: 32 first list, 12 second list, 2 law only).
- Evidence: `/bulk3/runs/prompthack-viran/evidence/law-es-zbe-grant-list` (106 bundles: 44 hits, 62 misses; all valid) and `/bulk3/runs/prompthack-viran/evidence/law-es-zbe-population` (149 bundles: 34 hits, 59 misses, 56 open; all valid).
- Open predictions: `open-es.csv` (56 rows).
- Working data in `/bulk2/runs/prompthack-viran/work/w4-law-deadlines/es/`: `per_muni.csv`, `mitma_grants.csv`, `mitma_second_call.json`, `second_cohort.json`, `zbe_calls_strict.json`, `backtest_strict.json`, `webcheck.json`, `scripts/`, `cards_run1/`.

#### 2. Spain, bio-waste (wave only)

**Result: no "tender before the deadline" wave. Measured only: no cohort back-test, bench file or bundles were made.**

- Law: Ley 7/2022, art. 25.2 b: separate collection of household bio-waste before 30 Jun 2022 for local bodies over 5,000 inhabitants, before 31 Dec 2023 for the rest. https://www.boe.es/buscar/act.php?id=BOE-A-2022-5809
- Covered: every local body. There is no finite list and no clean baseline group.
- Spanish TED calls citing bio-waste terms, per half-year (calls / buyers): 2021 H1 8/8; 2021 H2 18/15; 2022 H1 6/5; 2022 H2 14/13; 2023 H1 15/14; 2023 H2 21/20; 2024 H1 28/20; 2024 H2 42/31; 2025 H1 51/34; 2025 H2 64/45; 2026 H1 36/27; 2026 H2 23/17.
- Reading: there was no wave before 30 Jun 2022. The wave grows after the second date and peaks two years later, so the deadline does not time the tenders.

#### 3. Poland, KSeF (wave and cohort only)

**Result: no purchase wave on TED. Measured only: no bench file, bundles or open rows were made.**

- Law: act of 16 Jun 2023 (Dz.U. 2023 poz. 1598) made the national e-invoice system mandatory. The act of 9 May 2024 (Dz.U. 2024 poz. 852) moved the start; the register now shows 1 Feb 2026. A further act of 5 Aug 2025 is Dz.U. 2025 poz. 1203. https://api.sejm.gov.pl/eli/acts/DU/2023/1598 and https://api.sejm.gov.pl/eli/acts/DU/2024/852
- The original start date of 1 Jul 2024 was not re-read in the act text today.
- 750 calls from 136 buyers cite KSeF, but only 91 calls from 28 buyers have an IT main code and only 30 name it in the title. The rest are payment clauses ("invoices through KSeF"); one mining group alone has 162 calls.
- Wave of all calls:
  - 2023: 2 calls.
  - 2024: 11 calls, 3 of them IT, all from one university.
  - First half of 2025: 9 calls.
  - July to December 2025: 44 calls, 25 of them IT.
  - 2026 by month, January to November: 9, 37, 61, 61, 87, 74, 67, 54, 55, 87, 92.
- The big wave starts in the month the duty began and is the invoice clause.
- Postponement experiment: before January 2024 there were 2 calls and no IT call. There was no wave to interrupt, so nothing can be read from it. IT calls start in July 2025, seven months before the new date.
- Covered cohort: Polish buyers with an accounting or ERP software call on TED (CPV 48440000 and 48450000 families, 72260000): 356 buyers, 1,876 calls, 2023 to 2026.
  - 87 had such a call before 19 Jan 2024; 2 (2.3%) later published an IT call citing KSeF.
  - 181 had one before 1 Jul 2025; 4 (2.2%) did.
  - 262 had one before 1 Feb 2026; 7 ever did.
  - Among all 10,506 Polish buyers with a call: 28 (0.27%).
- Reading: the lift is about 8, but a 2% hit rate is useless as a prediction. We did not check where the KSeF work is actually bought (inside existing ERP contracts or under the threshold); TED does not show it.
- Buyers are matched by exact name only.


## Section FI: Finland and United Kingdom

#### Headlines

1. **Finland TE2024: PARTIAL (bench card); worth keeping as a named-buyer wave.** 45 employment areas, named in a ministry list of 22 Nov 2023. 31 of 45 (69%) published a matching call within 771 days; median lead 431 days (28 to 749).
2. TE2024 back-test (first-time buyers, 12 months before 1 Jan 2025): 6 of 20 (30%) against 9 of 82 (11.0%) for the same bodies in 2021 to 2023, lift 2.7. Bench: 73%, lift 2.75, median lead 357 days; fails the matched-organisations and cut-date checks.
3. **Finland Ryhti: no wave (bench card PARTIAL in name, 4.1% hits).** 28 of 268 municipalities (10%) show a call since the act, so 90% show none; no wave. Ministry grant lists do not predict either: 5 of 60 within 365 days against 7 of 60 in the 365 days before. Bench: 4.5%, lift 1.51.
4. **Finland charging points: PARTIAL.** Cohort 290. First-time buyers in the deadline year: 13 of 277 (4.7%) against 9 of 859 (1.0%), lift about 4.5, median 131 days. 255 of 290 (88%) never published a call. Bench: 5.9%, lift 4.66, median lead 148 days.
5. **England food waste: PARTIAL, not finished.** 251 councils named in four Defra grant determinations. Calls in the 12 months before 31 Mar 2026: 10 of 213 (4.7%) against 15 of 946 (1.6%), lift 3.0. Calls or awards: 36 of 186 (19.4%) against 21 of 924 (2.3%), lift 8.5.
6. England, dated signal: the one public list appeared on GOV.UK only on 7 Oct 2025, after most of the wave. Bench from that date: 6 of 238 (2.5%), lift 0.78, median lead 18.5 days.
7. **Bundles:** `law-fi-te2024` has 45 written, 45 validate (31 hits, 14 misses). `law-uk-food-waste` has 12 written, 12 validate, all misses.
8. **Pairs:** `pairs-fi.csv` has 43 rows: 31 Finland, verified; 12 England, of which 8 were opened live later and 4 were not.
9. **Open predictions:** `open-fi.csv` has 165 rows: 13 Finnish employment areas and 152 English councils. Web spot-checks: 12 Finnish areas and 12 English councils; none was confirmed as "bought nothing, no plan".
10. **Best case 1:** Riihimäen kaupunki, named lead of Etelä-Häme on 22 Nov 2023; call 10 Oct 2024 for integration training for the area (323 days). https://www.hankintailmoitukset.fi/fi/public/procedure/10729/enotice/15160/
11. **Best case 2:** Hollolan kunta, named lead of Päijät-Häme on 22 Nov 2023; call 15 Aug 2024 for a booking and video system (267 days), cancelled and re-published 7 Oct 2024. https://www.hankintailmoitukset.fi/fi/public/procurement/101449/notice/148397/overview
12. **Unfinished:** England hit bundles. Find a Tender and Contracts Finder answered 429 or 403 from the box, from Fly, to the fetch tool and through the home proxy. The Defra letter of 9 Jan 2024 (403) was not obtained. Vehicle calls are under-counted, because the corpus text is cut at 300 characters.
13. **Also unfinished:** Finlex law texts were not read directly (script-rendered pages); 25 of 293 mainland municipalities were not matched to a Hilma buyer; the 21 Oct 2024 Ryhti grant round was not parsed.
14. **Contradictions:** the employment areas were decided on 22 Feb 2024, not 29 Feb. TE2024 moved the buyer from the state to municipalities and total calls fell. The Ryhti deadline is now January 2029. The per-council food-waste list is public from 7 Oct 2025, not early 2024.
15. **Ideas:** 7 lines appended to `IDEAS.md`. No Ryhti or charging-point open rows were added, because their measured hit rates are 3% to 4%.

Written 28 Nov 2026. Finland is measured on the full Hilma index (164,075 notices; calls are contract notices, first notice per procedure). **Re-counted at 21:10 UTC on first-publication dates.** The first count left out every call that the Hilma index shows only as a corrected version (16,975 call procedures, one in six). They are now back in, dated by their first publication as recovered by lane w3-finland-deep (16,972 of them). All Finnish counts, pairs, bundles and the three Finnish bench cards below are from the re-count; where a headline number moved, the old one is in "Contradictions". All numbers are measured unless marked "one case". Organisations only.

#### 1. Finland TE2024: employment services move from the state to 45 employment areas

**Law.** Act on the organisation of employment services 380/2023, given 23 Mar 2023, in force 1 Jan 2025. https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2023/380. The Finlex page is script-rendered and was not read directly; dates come from ministry pages and from tender texts that cite the act.

**Covered list.** Ministry of Economic Affairs and Employment summary of employment areas, dated 22.11.2023, 8 pages. It names each area, its municipalities and its lead municipality or joint authority (43 of 45 areas).
- URL: https://tem.fi/documents/1410877/187397111/Yhteenveto_+Ty%C3%B6llisyysalueiden+muodostaminen_22.11.2023_.pdf/540b6803-d539-26cd-e0ee-92eafbd62269/Yhteenveto_+Ty%C3%B6llisyysalueiden+muodostaminen_22.11.2023_.pdf?t=1700638868740
- The Government confirmed 45 areas on 22 Feb 2024: https://valtioneuvosto.fi/-/1410877/te-palvelut-2024-uudistus-suomeen-tulossa-45-tyollisyysaluetta
- Machine list (293 municipalities to 45 areas): Excel linked from https://tem.fi/tyollisyysalueet

**Rule.** If a municipality is named lead of an employment area in the ministry list, expect its first call for labour-market training, job coaching, work-ability assessment, integration training or a client system for the area within 771 days of the list.

**Filter.** Text pattern in `fi/te_regex.txt` on title, lot titles and description; buyer is the area's lead body. 31 calls were dropped by title as unrelated (guards, cleaning, translation, newspaper ads).

**Wave: matching calls per half-year.**

| Half-year | 45 lead bodies | State (ELY, KEHA, TE offices) |
|---|---|---|
| 2021H1 | 7 | 98 |
| 2021H2 | 12 | 49 |
| 2022H1 | 12 | 42 |
| 2022H2 | 1 | 73 |
| 2023H1 | 4 | 32 |
| 2023H2 | 11 | 71 |
| 2024H1 | 5 | 12 |
| 2024H2 | 33 | 9 |
| 2025H1 | 27 | 1 |
| 2025H2 | 41 | 0 |
| 2026H1 | 33 | 3 |
| 2026H2 (to 28 Nov) | 25 | 0 |

- Areas with at least one call per year: 2021 13, 2022 9, 2023 9, 2024 20, 2025 26, 2026 22.
- In the 12 months before 1 Jan 2025: 20 of 45. In the 12 months after: 26 of 45. Either: 31 of 45.
- The law moved the buyer; it did not add demand. Total matching calls per half-year fell from 36 to 105 (2021 to 2023) to 25 to 41 (2025 to 2026).
- Small areas buy below the Hilma notice threshold or produce the service themselves.

**Back-test.** Deadline D is 1 Jan 2025. The cohort is lead bodies with no matching call before D minus N; a hit is a first call in (D minus N, D].

| N months | Cohort | Hits | Rate | Median days from D minus N | First call in 12 months after D | Baseline, same bodies, D = 2021, 2022, 2023 | Lift |
|---|---|---|---|---|---|---|---|
| 6 | 19 | 5 | 26% | 101 | 3 | 2/30, 2/25, 0/22 = 4 of 77 (5.2%) | about 5 |
| 12 | 20 | 6 | 30% | 275 | 3 | 3/31, 5/28, 1/23 = 9 of 82 (11.0%) | 2.7 |
| 24 | 22 | 8 | 36% | 592 | 3 | 12/40, 8/31, 6/28 = 26 of 99 (26.3%) | 1.4 |

- N = 12 hits: Etelä-Häme, Etelä-Satakunta, Kirkkonummi-Vihti-Siuntio, Läntinen Pirkanmaa, Rovaseutu, Savonlinna. (Päijät-Häme and Seinäjoki-Isokyrö-Ilmajoki left the cohort: the recovered calls show they had bought before.)
- Tail (first call within 12 months after the start): Kouvola, Kymppi, Raahe.

**Bench card** (`cards/law-fi-te2024.md`): PARTIAL.
- 45 signals, hit rate 73% (33 of 45). The bench cannot apply the title filter, so about 2 of these are unrelated; the verified count is 31.
- Random-day baseline 26%, lift 2.75 (1.65 to 4.60), median lead 357 days, caught 139 of 213 tenders (65%).
- Fails "matched organisations without the signal" (80%, lift 0.92) and "holds after the cut date" (one list date).
- Knob (window after the list): 406 days gives 53% (24), lift 1.80; 771 days gives 73%; 1,100 days gives 79% (34 of 43).

**Worked cases.** In each, the list of 22 Nov 2023 names the municipality as lead.
1. Riihimäen kaupunki (Etelä-Häme): call 10 Oct 2024, "Kotoutumiskoulutuksen hankinta Etelä-Hämeen työllisyysalueelle", 323 days. https://www.hankintailmoitukset.fi/fi/public/procedure/10729/enotice/15160/
2. Hollolan kunta (Päijät-Häme): call 15 Aug 2024 for a booking and video system, 267 days; cancelled and re-published 7 Oct 2024. https://www.hankintailmoitukset.fi/fi/public/procurement/101449/notice/148397/overview
3. Porvoon kaupunki: call 12 Dec 2024 for work-ability assessments, 386 days. https://www.hankintailmoitukset.fi/fi/public/procedure/9481/enotice/17932/

13 of the 31 tender texts cite the act or the transfer themselves.

**Pairs and bundles.** 31 pairs in `pairs-fi.csv`. 45 bundles in `/bulk3/runs/prompthack-viran/evidence/law-fi-te2024/` (W4LD-FI-0001 to 0045), 45 validate: 31 hits and 14 misses. Each tender date is read from the notice itself (first publication).

**Open predictions.** 13 areas have no matching Hilma call since 2024. Web spot-check of 12:
- 3 use contracted private providers without a Hilma notice (Salo, Ylivieska, Sodankylä; Sodankylä's training contract ends 31 Dec 2026).
- 5 use education consortia they own or produce in-house (Keski-Pohjanmaa, Etelä-Kymenlaakso, Ylä-Savo, Tunturi-Lappi, Suupohja).
- 1 buys through Jyväskylä (Eteläinen Keski-Suomi).
- Pietarsaari says its procurements are only now being tendered.
- 2 are unclear (Etelä-Karjala, Meri-Lappi).
- Lohja, the one not spot-checked, bought through Kirkkonummi's joint call of 5 Jul 2024.

This is a list of places to phone, not of certain tenders.

**What a supplier would do.** On the list date, a training or coaching provider that sold to ELY centres knows its 45 new customers and has 1 to 25 months before each first call (median 14). System calls came sooner, 8 to 9 months after the list.

**Who else can see it.** Everyone; the edge is acting per area and knowing which areas buy below the threshold.

#### 2. Finland Ryhti: building-permit and plan data to the national system

**Law.** Act 431/2023 on the built environment information system, in force 1 Jan 2024 (https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2023/431), and Building Act 751/2023. The Finnish Environment Institute's schedule page today says: machine-readable data from 1 Jan 2026, transition to the end of 2028, direct delivery by all municipalities from January 2029. The deadline has moved.

**Covered.** All municipalities; 268 of 293 mainland ones were matched to a Hilma buyer.

**Wave.** Municipal calls matching `fi/ryhti_regex.txt`, per half-year:
- 2019H1 3, 2020H1 3, 2020H2 2, 2021H1 6, 2021H2 1, 2022H1 9, 2022H2 2, 2023H1 7, 2023H2 4
- 2024H1 9, 2024H2 5, 2025H1 2, 2025H2 8, 2026H1 9, 2026H2 6

First-call rate per 12 months to 28 Nov: 2021 6/260, 2022 8/254, 2023 3/246, 2024 9/243, 2025 2/234, 2026 6/232. There is no wave. 42 of 268 ever published a matching call, 28 (10%) since 23 Mar 2023; 90% show no call at all.

**Grant-list test.** The Ministry of the Environment published six rounds of Ryhti grants naming municipalities (6 Oct 2023 to 17 Jun 2026; the last is 25 projects, EUR 3,014,100). Five rounds were parsed, giving 105 grant-municipality pairs.
- Matching call within 365 days: 5 of 60 closed windows; in the 365 days before: 7 of 60.
- Within 540 days: 4 of 29; before: 5 of 29.
- The ministry's 19 Jun 2024 release says grantees make the changes together with their existing system suppliers, so the money goes to the incumbent.

**Cases (each one case).**
- Paimio: grant 6 Oct 2023, call 15 Dec 2023 (70 days); grant 17 Jun 2026, call 25 Jun 2026.
- Sodankylä: grant 17 Feb 2025, call 3 Jul 2026 (501 days).
- Turku: grant 17 Jun 2026, call 12 Nov 2026 for a municipal data system (148 days).

**Bench** (`cards/law-fi-ryhti-permits.md`): PARTIAL in name only. 4.5% (12 of 268), lift 1.51 (0.64 to 3.58), fails four checks. Knob: 365 days 2.6%, 730 days 4.5%, 1,060 days 8.2%. No pairs or bundles.

**Supplier use.** None from the deadline; the useful object is each municipality's incumbent contract end.

#### 3. Finland charging points at existing non-residential buildings

**Law.** Act 733/2020, published 3 Nov 2020 (https://www.finlex.fi/fi/lainsaadanto/saadoskokoelma/2020/733). Existing non-residential buildings with more than 20 parking spaces need at least one charging point by 31 Dec 2024. The section and deadline rest on secondary sources.

**Covered.** No list names buildings. Taken as covered: 268 matched municipalities plus 22 wellbeing counties, 290 in all.

**Wave.** 206 calls match `fi/ev_regex.txt` after removing vehicle purchases and leasing.

| Half-year | Municipalities | Wellbeing counties | Other buyers |
|---|---|---|---|
| 2019H1 | 1 | 0 | 5 |
| 2019H2 | 0 | 0 | 5 |
| 2020H1 | 1 | 0 | 8 |
| 2020H2 | 2 | 0 | 1 |
| 2021H1 | 1 | 0 | 5 |
| 2021H2 | 1 | 2 | 3 |
| 2022H1 | 2 | 0 | 15 |
| 2022H2 | 3 | 0 | 12 |
| 2023H1 | 2 | 0 | 10 |
| 2023H2 | 6 | 0 | 5 |
| 2024H1 | 12 | 5 | 7 |
| 2024H2 | 14 | 0 | 7 |
| 2025H1 | 10 | 1 | 24 |
| 2025H2 | 6 | 0 | 6 |
| 2026H1 | 6 | 1 | 9 |
| 2026H2 | 4 | 0 | 1 |

Distinct covered buyers with a call per year: 2019 1, 2020 3, 2021 3, 2022 4, 2023 4, 2024 20, 2025 11, 2026 7.

**Back-test (D = 31 Dec 2024).**

| N months | Test | Baseline (D = end 2020, 2021, 2022) | Lift |
|---|---|---|---|
| 6 | 3 of 267 (1.1%) | 5 of 855 (0.6%) | about 2 |
| 12 | 13 of 277 (4.7%), median 131 days | 9 of 859 (1.0%) | about 4.5 |
| 24 | 16 of 280 (5.7%) | 15 of 865 (1.7%) | about 3.3 |

There were 5 more first calls in the 12 months after the deadline. 255 of 290 (88%) never published a call.

**Why so thin (not tested).** Chargers at municipal buildings are probably bought through property and energy companies, frameworks, or below the threshold.

**Bench** (`cards/law-fi-ev-charging.md`): PARTIAL. 5.9% (17 of 290), random-day baseline 1.1%, lift 4.66 (1.55 to 14.02), matched-organisations lift 10.29, median lead 148 days, caught 26 of 53 tenders. Knob: 183 days 3.8%, 366 days 5.9%, 731 days 7.6%. No pairs or bundles, because no official document names a buyer.

**Supplier use.** Treat the deadline year as market timing; do not wait for a call per municipality.

#### 4. England: weekly food-waste collections by 31 Mar 2026

**Law.** Environment Act 2021, "Simpler Recycling"; the deadline is as given in the task and the legislation was not fetched today.

**Covered list.** GOV.UK collection "Food waste collections - additional funding for local authorities", first published 7 Oct 2025, updated 17 Oct 2025. https://www.gov.uk/government/publications/food-waste-collections-additional-funding-for-local-authorities

| Determination | Type | Authorities | Total |
|---|---|---|---|
| No 31/7220 | capital 2023/24 | 90 | GBP 28.9 M |
| No 31/7654 | revenue 2024/25 | 244 | GBP 56.2 M |
| No 31/7655 | capital 2024/25 | 36 | GBP 3.3 M |
| No 31/7989 | revenue 2025/26 | 243 | GBP 23.2 M |

The union is 251 distinct authorities. Councils got their own figures earlier by letter (9 Jan 2024 capital; 4 Mar 2025 for No 31/7654), visible only in individual council papers.

**Tender data.** Contracts Finder full dump 2017 to 27 Nov 2026 plus the Find a Tender lab file for 2025 to 2026; "food waste" or caddy in the title or first 300 characters. Check against raw Find a Tender 2021 to 2024: only 1 council call was missing from Contracts Finder.

**Wave by listed councils.**

| Half-year | Calls | Awards |
|---|---|---|
| 2017 to 2020 | 1 to 3 | 0 to 5 |
| 2021H1 | 6 | 3 |
| 2021H2 | 4 | 4 |
| 2022H1 | 2 | 2 |
| 2022H2 | 1 | 4 |
| 2023H1 | 4 | 3 |
| 2023H2 | 7 | 1 |
| 2024H1 | 5 | 5 |
| 2024H2 | 2 | 19 |
| 2025H1 | 9 | 41 |
| 2025H2 | 18 | 40 |
| 2026H1 | 5 | 31 |
| 2026H2 | 3 | 23 |

- Listed councils with a call per year: 2021 10, 2022 3, 2023 11, 2024 7, 2025 19, 2026 8.
- With a call or award: 2021 13, 2022 7, 2023 15, 2024 24, 2025 66, 2026 40.
- The wave shows mostly in award notices; whether these are framework call-offs was not checked.

**Back-test (D = 31 Mar 2026; baseline D = 31 Mar of 2020 to 2023).**

| Measure | N months | Test | Baseline | Lift |
|---|---|---|---|---|
| Calls | 6 | 2 of 205 (1.0%) | 10 of 941 (1.1%) | 0.9 |
| Calls | 12 | 10 of 213 (4.7%), median 271.5 days before D | 15 of 946 (1.6%) | 3.0 |
| Calls | 24 | 16 of 219 (7.3%) | 32 of 963 (3.3%) | 2.2 |
| Calls or awards | 6 | 11 of 161 (6.8%) | 15 of 918 (1.6%) | 4.2 |
| Calls or awards | 12 | 36 of 186 (19.4%) | 21 of 924 (2.3%) | 8.5 |
| Calls or awards | 24 | 58 of 208 (27.9%) | 41 of 944 (4.3%) | 6.4 |

In the 8 months after the deadline there were 5 more first calls, or 11 counting awards. 152 of 251 (61%) show no matching call or award since 1 Jan 2024.

**Bench** (`cards/law-uk-food-waste.md`, signals dated 7 Oct 2025, Find a Tender corpus only): PARTIAL, failing five checks. 6 of 238 (2.5%), lift 0.78 (0.26 to 2.36), median lead 18.5 days. Knob: 90 days gives lift 1.92. The public list came after the wave had started.

**Cases (from the corpus, not re-fetched).**
- Wyre Forest District Council: named in the annex of No 31/7654 (GBP 216,010); call 4 Nov 2025 "Joint Food Waste Collection Service", 28 days. https://www.find-tender.service.gov.uk/Notice/071051-2025
- Luton: call 22 Dec 2025 "AT1377 Food Waste Contract", 76 days. https://www.find-tender.service.gov.uk/Notice/085239-2025

**Pairs and bundles.** 12 pairs (W4LD-FI-0101 to 0113, without 0102) are flagged unverified in `pairs-fi.csv`. A Derby pair was dropped because its first call (3 Oct 2025) precedes the list. 12 miss bundles in `/bulk3/runs/prompthack-viran/evidence/law-uk-food-waste/` validate; there are no hit bundles.

**Spot-check of 12 open councils.**
- 2 delayed (Shropshire says April 2026 is not achievable; Kirklees).
- 1 plans it inside a collection contract from 2028 (Leicester).
- 3 use the existing contractor or in-house service (Cornwall, Wirral, Brighton and Hove).
- 2 buy jointly through the Liverpool City Region (Sefton, Wirral).
- 1 awarded caddy contracts by officer decision without a notice (Newham).
- 1 is still in procurement (Newcastle).
- 1 uses the existing bin (East Riding).
- 2 rolled out with no notice found (Liverpool, Tower Hamlets).

**Supplier use.** If the awards are framework call-offs (not checked), the place to be is on the purchasing consortia's frameworks before the wave (one opened its refuse and recycling products framework call on 17 Oct 2024). The councils that say they will be late are the remaining named buyers.

**Who else can see it.** Everyone in the waste trade.

#### Contradictions with earlier claims

- The Government decided the employment areas on 22 Feb 2024, not 29 Feb; the ministry summary naming the lead municipalities is dated 22 Nov 2023.
- TE2024 moved the buyer from the state to municipalities; total matching calls fell.
- Ryhti: direct delivery is now due from January 2029, not the end of 2027 or 2028.
- Charging points: wellbeing counties published 9 calls in 8 years.
- Re-count on first-publication dates (21:10 UTC): the first count left out calls shown only as corrected versions. Employment areas with a call in the window went from 29 to 31 of 45, the median lead from 496 to 431 days, the 12-month back-test from 8 of 22 (lift 4.0) to 6 of 20 (lift 2.7). Charging points went from 10 of 280 to 13 of 277. Ryhti grant lists from 2 of 60 to 5 of 60 (still below the 7 of 60 in the year before). Bench cards re-run on a corpus with the 12,952 recovered calls since 2021 added: employment areas stay at 33 of 45 but the random-day baseline rises from 20% to 26% (lift 3.45 to 2.75) and the median lead falls from 377 to 357 days; charging points 16 to 17 of 290; Ryhti 11 to 12 of 268. No verdict changed.
- England: the per-council list is public on GOV.UK only from 7 Oct 2025; the January 2024 figures went out by letter.

#### Files

Everything is under `/bulk2/runs/prompthack-viran/work/w4-law-deadlines/` unless a full path is given.
- `open-fi.csv`, `pairs-fi.csv`, `IDEAS.md`
- `cards/law-fi-te2024.md`, `cards/law-fi-ev-charging.md`, `cards/law-fi-ryhti-permits.md`, `cards/law-uk-food-waste.md`
- Signal files in `/home/ubuntu/work/prompthack-viran/hackathon/lab/signals/w4/`: `law-fi-te2024.json`, `law-fi-ev-charging.json`, `law-fi-ryhti-permits.json`, `law-uk-food-waste.json`
- Bundles: `/bulk3/runs/prompthack-viran/evidence/law-fi-te2024/` and `/bulk3/runs/prompthack-viran/evidence/law-uk-food-waste/`
- Scripts in `fi/scripts/`, raw downloads in `fi/raw/`
- Results: `fi/te_result.json`, `fi/ob23_result.json`, `fi/ryhti_grant_events.json`, `fi/uk_result.json`, `fi/uk_determinations.json`


## Open predictions (covered bodies with no matching tender yet)

| File | Law | Rows | Countries |
|---|---|---|---|
| open-de.csv | KHZG / § 5 Abs. 3h KHEntgG (2% digitalisation deduction) | 131 | DEU 131 |
| open-es.csv | Ley 7/2021 art. 14.3 (BOE-A-2021-8447); rules in Real Decreto 1052/2022 | 56 | ESP 56 |
| open-fi.csv | FI Act 380/2023 (employment services to municipalities, TE2024) | 13 | FIN 13 |
| open-fi.csv | Environment Act 2021 s.57 (weekly food-waste collections, Simpler Recycling) | 152 | UK 152 |
| open-fr.csv | Loi AGEC n° 2020-105 art. 88 / Code de l'environnement L. 541-21-1 | 635 | FRA 635 |
| open-fr.csv | Loi APER n° 2023-175 art. 40 | 24 | FRA 24 |
| open-fr.csv | Regulation (EU) 2024/2462 (PFHxA in firefighting foams, REACH Annex XVII) | 85 | FRA 85 |
| open-lead-afir.csv | Regulation (EU) 2023/1804 (AFIR) art. 9: shore-side electricity in TEN-T maritime ports | 221 | GRC 40, ESP 29, SWE 25, FRA 22, HRV 14, DNK 13 |

Total open rows: 1317. Files are in /bulk2/runs/prompthack-viran/work/w4-law-deadlines/ ; columns: law, deadline, country, buyer, buyer_id, sector, why_covered, covered_source_url, what_they_must_buy, searched_where, last_matching_tender, checked_on. "No matching tender" means none in the tender data we searched (named in searched_where); a body can have bought below the publication threshold or through a framework.

## Pairs and evidence bundles

Pairs file hackathon/signals/proof/w4-law-deadlines-pairs.csv: 203 pairs, each an official document that names the buyer and a later tender call of that buyer for the object the document names. Median lead 259 days (shortest 8, longest 923); 162 pairs have a lead of 90 days or more. By country: FRA 72, ESP 47, FIN 33, DEU 25, GBR 8, ITA 5, DNK 3, PRT 2, BEL 1, GRC 1, HRV 1, CYP 1, LTU 1, MLT 1, NLD 1, ROU 1. Pairs with a lead under 7 days were left out.

Evidence bundles (both ends saved, quote on the page, validated with hackathon/evidence/validate.py), in /bulk3/runs/prompthack-viran/evidence/(signal)/(case)/:

| Signal | Hits | Misses | Open | Sectors of the bundled cases | Countries |
|---|---|---|---|---|---|
| law-de-khzg-deadline | 2 | 13 | 0 | it 15 | DEU 15 |
| law-de-khzg-nrw-grant-list | 22 | 14 | 0 | it 35, construction 1 | DEU 36 |
| law-es-zbe-grant-list | 44 | 62 | 0 | transport 76, it 21, services 5, construction 2 | ESP 106 |
| law-es-zbe-population | 34 | 59 | 56 | transport 125, it 20, other 2, construction 2 | ESP 149 |
| law-eu-afir-shore-power-ports | 31 | 39 | 0 | energy 70 | ITA 12, DEU 6, FRA 6, ESP 6, FIN 5, HRV 5 |
| law-fi-te2024 | 31 | 14 | 0 | services 41, it 4 | FIN 45 |
| law-fr-biowaste | 0 | 0 | 11 | other 11 | FRA 11 |
| law-fr-biowaste-grant | 75 | 12 | 0 | other 87 | FRA 87 |
| law-uk-food-waste | 0 | 12 | 0 | other 12 | GBR 12 |
| **Total** | **239** | **225** | **67** | | |


## Limits of the whole lane

- No rule reaches PROVEN. Most rules have one signal date, so the bench cannot test a later cohort; where a second list exists (Spain) the second list held 28% against 58%, just under the bench's bar of half.
- The bench joins buyer names more loosely than the helpers' own strict counts; each section gives both where they differ.
- Tender data: TED for all, plus BOAMP (France), Hilma (Finland), the German Bekanntmachungsservice exports, Contracts Finder and Find a Tender (England). Purchases under the notice thresholds, through frameworks, through a utility or with the incumbent supplier leave no call. Spain's national platform refused our requests.
- England: Find a Tender and Contracts Finder rate-limited us all evening. 8 of the 12 English tender ends were opened live at about 20:10 UTC (buyer, title and date read) and are in the pairs file; the other 4 are left out. There are no English hit bundles, and the English rule itself scores at baseline (bench lift 0.78), so read those 8 pairs as examples, not as proof of a rule.
- Web spot-checks are one search per body from secondary sources.
- Check asked by the lead at 22:15 UTC: this lane has no PROVEN card, so there was no PROVEN card to read by hand. The two known ways a baseline comes out too low do not apply: every tender file the cards use is spread evenly over its years (Hilma 10,784 to 11,974 calls a year 2021 to 2026; BOAMP bio-waste 703 to 1,292 a year 2015 to 2026), with no stray early rows, and no rule is a "first sighting" rule (each signal date is the date of a law or of a published list). Three PARTIAL cards that the lane reads as dead have a caveat file asking for DEAD: `hackathon/wave4/caveats/law-de-wpg-deadline-100k.json`, `law-fi-ryhti-permits.json`, `law-uk-food-waste.json`. The cards themselves are unchanged.
- Finland: all tender dates are first-publication dates. Calls that the shared Hilma index shows only as a corrected version were recovered (16,972 procedures, method of lane w3-finland-deep) and the Finnish counts, pairs, bundles and three bench cards were re-run on them at 21:10 UTC; the bench corpus file for the three Finnish rules is `lab/corpus_extra/w4-law-deadlines-fi-hilma-calls-2021-firstpub.jsonl` (the shared file plus 12,952 recovered calls since 2021). The dates in the 31 Finnish pairs are read from the notices themselves.
- One slip to report: a helper ran the evidence validator with "--help", which re-validated bundles of other lanes and rewrote their validation files before stopping. Nothing was deleted.

## What to do next

- Score the next list when it is published (third Spanish grant call, the Spanish transport-aid declarations for 2026 and 2027, the next ADEME lists, further German state grant lists): a second date is what separates PARTIAL from PROVEN here.
- Add the national platforms below the EU threshold (Spain, Germany) before selling an open list.
- For ports, apply the ship-call thresholds from Eurostat so that only ports truly under the duty stay on the open list.
- Use the law radar (section above) to find the next wave without keywords: an EU act whose citations go from zero to dozens of buyers within two years.

