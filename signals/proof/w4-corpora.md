# w4-corpora: complete tender lists for the cards that had no baseline

Lane w4-corpora, wave 4. Updated 2026-11-28 23:04 UTC.

## In short

- Several cards were PARTIAL only because the tender side held matched tenders and nothing else (Canada/Québec, United States DHS, United Kingdom research grants, Taiwan public review, Vietnam selection plans). Others had a list that was too short (Japan, World Bank, Colombia).
- We built 20 complete tender lists from open data (8.6 million rows; the table below also lists five working copies: three of the CanadaBuys list and two of the World Bank list), pointed a copy of each signal file at them and re-ran the bench. No rule was changed in the copies. Tighter or different rules are separate files with a longer id, and the text says when a rule was tuned after reading a card.
- Main finding: a complete list is a hard test. The high hit rates of the "same buyer, same kind of thing" rules were mostly base rate. Two kinds of rule hold up: an identifier printed on both ends, and the same buyer plus three rare title words. The word rule is 87% to 97% the same purchase by hand in Norway and about 90% in the United States, but only 66% on Canada's new portal, so it must be read by hand per source.
- After 21:15 UTC we also wrote new rules on the lists that had no card (Norway, Canada federal, Australia). They are items 9 to 11 below.
- We read hits by hand for every PROVEN card (counts in "Checks asked by the lead"). Eight PROVEN cards do not hold as scored; each has a caveat file in `hackathon/wave4/caveats/` and is shown as PARTIAL here.

Per signal, old verdict → new verdict ("lift" = hit rate against the same organisations on random days; the bench needs 1.5):

1. **World Bank procurement plan lines → notice with the same activity number.** Old card (medical lines): PARTIAL. New, same rule: PARTIAL, 21 of 360 (5.8%), lift 1.64. New all-sector rule for lines marked Pending with an open market approach: PROVEN on the bench, shown as **PARTIAL** after our hand read. 996 of 5,236 (19%) got a call with the same activity number, median lead 92 days, and 20 of 20 hits read are the same purchase. But the Bank's notice date is a posting date: 5 of 20 calls were posted after they had closed, and 3 of 20 were out before the plan line. 142 of the 996 hits have a deadline on or before the posting day; without them 854 of 5,236 (16.3%), median lead 79.5 days. Fixed rule, scored at 22:47 UTC: a notice counts only if it had at least 7 days left when the Bank posted it, one event per activity number. **PROVEN**: 746 of 4,663 (16%), median lead 76 days, 92 of 1,102 linked numbers in a call on or before the plan date; 66 of 72 hits read by hand pass every check (68 are the same purchase; 69 have the call after the plan). The deadline filter was chosen after the hand read (a tuning step); the rule holds on both sides of the cut date (16% before, 17% after). The lift of 2.83 printed on the card is at organisation level and is not evidence: the same organisations had a call in 83% of the windows just before the signal. The status filter was chosen after reading the first card.
2. **Taiwan public review of tender documents → call with the same case number.** PARTIAL → PARTIAL, 114 of 125 (91%). Every check passes except lead time: median 17 days (30 needed).
3. **Japan, Chiba City hospital budget bill → city tender for the same device.** PARTIAL (too few signals): 8 of 9 (89%) against 1.5% on random days. By hand over two bills: 14 of 18 rows followed by a tender for the same device, median 85 days. With proven public dates and both bills: PARTIAL, 16 of 18 (89%), lift 3.38 (1.54 to 7.42), median lead 71 days.
4. **United States DHS forecast → SAM.gov notice.** PARTIAL → PARTIAL for the old rule: exact forecast number 19 of 4,571 (0.4%); officers do not print the number. New two-word title rule: 1,688 of 4,255 (40%), lift 1.40, fails the lift test. With 180 days of waiting the bench says PROVEN (1,597 of 5,463, 29%, lift 1.76, median lead 46 days), but only 37 of 80 hits read by hand are the forecast requirement, so we show it as PARTIAL. New three-rarest-words rule: **PROVEN**, 418 of 3,490 (12%), lift 2.94, median lead 100 days, about 90% of hits right by hand (55 read).
5. **United Kingdom research equipment grants → university tender.** PARTIAL → PARTIAL. 58 of 158 (37%) against 28% on random days, lift 1.31 (0.95 to 1.81). Best variant (both portals, instrument codes): 52 of 164 (32%), lift 1.49 (1.03 to 2.15).
6. **Canada (Québec) innovation foundation grants → Québec tender register.** PARTIAL → **DEAD**. 42 of 46 (91%), but 86% on random days: lift 1.06 (0.91 to 1.24). About 12 of the 42 hits are the funded purchase when read by hand.
7. **Colombia annual purchase plan → process.** DEAD → DEAD. 31 of 85; for 85% of linked lines the process is public on or before the plan line.
8. Not re-scored: Vietnam selection plans (median lead 5 days fails on its own) and Japan national pre-tender notices (the register cannot be read before 2026; lane w4-exhaust-jpkr has its own PROVEN card on that source: 199 of 305, lift 6.69, lead 56 days).

New rules on lists that had no card (not re-scored old cards):

9. **Norway, Doffin planning notice → competition of the same buyer with three object words of the title.** **PROVEN**: 832 of 1,903 (44%), random days 6.7%, lift 6.55 (5.49 to 7.80), median lead 92 days; 27 of 30 hits read are the same purchase. Medical and laboratory part: **PROVEN**, 238 of 443 (54%), lift 6.70 (4.83 to 9.28), median lead 104 days; 26 of 30. Two stricter settings are PROVEN too (623 of 2,749 and 164 of 667). Same family as lane w4-exhaust's Doffin cards: count as one finding. Cancelled competition → new call: PARTIAL, 589 of 1,344 (44%), lift 4.46, median lead 26 days (30 needed).
10. **Canada federal, request for information → call with the same solicitation number root.** **PROVEN**: 671 of 3,345 (20%), median lead 148 days, 3 of 853 linked numbers in a call before the signal; a random call of the same buyer gets a same-root call in 12.8% of cases (own count); 47 of 50 hits read are the same requirement. Word version for the new portal: PROVEN on the bench (98 of 426, lift 3.67), shown as PARTIAL (33 of 50 read are the same requirement). Cancelled call → new call with the same number: 483 of 1,152 (42%) against 10.3% for calls not cancelled, PROVEN on the bench, shown as PARTIAL because the cancellation day is not public (median lead 29 to 39 days depending on the date used).
11. **Australia, planned procurement → approach to market.** PROVEN on the bench (75 of 201, 37%, lift 4.53, median lead 122 days), shown as PARTIAL: one year of an incomplete plan list.

Lists built with no card yet: all federal SAM.gov notices (1,714,205), AusTender contract notices (229,636), Taiwan awards (1,100,530).

## Old and new verdict side by side

Every row is a bench card (same bench.py, same thresholds, run on Fly). "Random days" = the same organisations on random days: how often a matching tender follows anyway. Cards now: 17 PROVEN, 18 PARTIAL, 3 DEAD. These are bench verdicts. 8 of the 17 PROVEN cards are shown as PARTIAL by our own caveat files after reading hits by hand, so 9 PROVEN cards stand.

| Signal file | Old card | New verdict | Hits | Random days | Lift (95% interval) | Median lead, days | Tender list used |
|---|---|---|---|---|---|---|---|
| `au-austender-planned-procurement-title-three-words` | no old card (new rule) | **PROVEN** on the bench; shown as **PARTIAL** (our caveat) | 75 of 201 (37%) | 8.0% | 4.53 (2.77 to 7.42) | 122 | au-austender-atm.jsonl (3295 rows, complete) |
| `ca-canadabuys-cancelled-call-same-solicitation-root` | no old card (new rule) | **PARTIAL** | 977 of 2478 (39%) | 66% | 1.49 (1.45 to 1.53) | 28 | ca-canadabuys-tender-notices-full-ids-cancelled-calls.jsonl (239024 rows, complete) |
| `ca-canadabuys-cancelled-call-same-solicitation-root-new-portal` | no old card (new rule) | **PROVEN** on the bench; shown as **PARTIAL** (our caveat) | 483 of 1152 (42%) | 42% | 2.32 (2.16 to 2.48) | 39 | ca-canadabuys-tender-notices-full-ids-cancelled-calls.jsonl (239024 rows, complete) |
| `ca-canadabuys-rfi-same-solicitation-root` | no old card (new rule) | **PARTIAL** | 771 of 3547 (22%) | 86% | 1.15 (1.13 to 1.16) | 136 | ca-canadabuys-tender-notices-full-ids.jsonl (239024 rows, complete) |
| `ca-canadabuys-rfi-same-solicitation-root-first-document` | no old card (new rule) | **PROVEN** | 671 of 3345 (20%) | 86% | 1.15 (1.14 to 1.17) | 148 | ca-canadabuys-tender-notices-full-ids.jsonl (239024 rows, complete) |
| `ca-canadabuys-rfi-title-three-words-new-portal` | no old card (new rule) | **PROVEN** on the bench; shown as **PARTIAL** (our caveat) | 98 of 426 (23%) | 6.2% | 3.67 (2.45 to 5.5) | 140.5 | ca-canadabuys-tender-notices-new-portal-2022-2026.jsonl (61298 rows, complete) |
| `ca-cfi-quebec-infrastructure-grants` | PARTIAL: 41 of 46 (89%), lead 101 d, no baseline | **DEAD** | 42 of 46 (91%) | 86% | 1.06 (0.91 to 1.24) | 64 | ca-seao-notices-full.jsonl (343576 rows, complete) |
| `ca-cfi-quebec-infrastructure-grants-open-tender` | PARTIAL (parent card): 41 of 46 (89%), lead 101 d, no baseline | **PARTIAL** | 24 of 46 (52%) | 49% | 1.06 (0.71 to 1.58) | 169.5 | ca-seao-notices-full.jsonl (343576 rows, complete) |
| `ca-cfi-quebec-infrastructure-grants-tender-names-grant` | PARTIAL (parent card): 41 of 46 (89%), lead 101 d, no baseline | **DEAD** | 173 of 266 (65%) | 65% | 1 (0.88 to 1.13) | 39 | ca-seao-notices-full.jsonl (343576 rows, complete) |
| `co-annual-purchase-plan-equipment-2026` | DEAD: 20 of 66 (30%), lead 44 d, lift 1.33 | **DEAD** | 31 of 85 (36%) | 77% | 1.28 (1.13 to 1.45) | 46 | co-secop2-processes-2025-2026-competitive-plus-medlab.jsonl (391790 rows, complete) |
| `jp-hospital-budget-device-clauses-kkj-chiba` | PARTIAL (parent card): 14 of 24 (58%), lead 118 d, no baseline | **PARTIAL** | 8 of 9 (89%) | 1.5% | 13.42 (1.22 to 147.61) | 51.5 | jp-kkj-chiba-city-2024-2026.jsonl (1853 rows, complete) |
| `jp-hospital-budget-device-clauses-kkj-chiba-public-dates` | PARTIAL (parent card): 14 of 24 (58%), lead 118 d, no baseline | **PARTIAL** | 16 of 18 (89%) | 24% | 3.38 (1.54 to 7.42) | 71 | jp-kkj-chiba-city-2024-2026.jsonl (1853 rows, complete) |
| `no-doffin-cancelled-competition-relaunch-title-three-words` | no old card (new rule) | **PARTIAL** | 589 of 1344 (44%) | 9.8% | 4.46 (3.75 to 5.3) | 26 | no-doffin-notices.jsonl (64946 rows, complete) |
| `no-doffin-planning-notice-medical-lab-title-three-object-words` | no old card (new rule) | **PROVEN** | 238 of 443 (54%) | 7.9% | 6.7 (4.83 to 9.28) | 104 | no-doffin-notices.jsonl (64946 rows, complete) |
| `no-doffin-planning-notice-medical-lab-title-three-words` | no old card (new rule) | **PROVEN** | 164 of 667 (25%) | 2.8% | 8.49 (5.37 to 13.42) | 121.5 | no-doffin-notices.jsonl (64946 rows, complete) |
| `no-doffin-planning-notice-title-three-object-words` | no old card (new rule) | **PROVEN** | 832 of 1903 (44%) | 6.7% | 6.55 (5.49 to 7.8) | 92 | no-doffin-notices.jsonl (64946 rows, complete) |
| `no-doffin-planning-notice-title-three-words` | no old card (new rule) | **PROVEN** | 623 of 2749 (23%) | 2.6% | 8.68 (6.84 to 11.02) | 90 | no-doffin-notices.jsonl (64946 rows, complete) |
| `tw-public-review-of-tender-documents` | PARTIAL: 102 of 125 (82%), lead 17.5 d, no baseline | **PARTIAL** | 114 of 125 (91%) | 91% | 1.1 (1.04 to 1.16) | 17 | tw-pcc-tenders-full.jsonl (1137880 rows, complete) |
| `uk-research-equipment-grants` | PARTIAL: 32 of 123 (26%), lead 106.5 d, no baseline | **PARTIAL** | 58 of 158 (37%) | 28% | 1.31 (0.95 to 1.81) | 74.5 | uk-contracts-finder-full.jsonl (667157 rows, complete) |
| `uk-research-equipment-grants-cf-fts` | PARTIAL (parent card): 32 of 123 (26%), lead 106.5 d, no baseline | **PARTIAL** | 70 of 164 (43%) | 30% | 1.4 (1.05 to 1.88) | 74.5 | uk-cf-fts-full.jsonl (976797 rows, complete) |
| `uk-research-equipment-grants-cf-fts-cpv38` | PARTIAL (parent card): 32 of 123 (26%), lead 106.5 d, no baseline | **PARTIAL** | 52 of 164 (32%) | 21% | 1.49 (1.03 to 2.15) | 75.5 | uk-cf-fts-full.jsonl (976797 rows, complete) |
| `uk-research-equipment-grants-cpv38` | PARTIAL (parent card): 32 of 123 (26%), lead 106.5 d, no baseline | **PARTIAL** | 46 of 158 (29%) | 20% | 1.43 (0.97 to 2.12) | 75 | uk-contracts-finder-full.jsonl (667157 rows, complete) |
| `us-dhs-acquisition-forecast` | PARTIAL: 17 of 4570 (0.4%), lead 115 d, no baseline | **PARTIAL** | 19 of 4571 (0.4%) | 100% | 1 (1 to 1) | 94 | us-sam-dhs-notices-full.jsonl (43950 rows, complete) |
| `us-dhs-acquisition-forecast-title-three-rarest-words` | PARTIAL (parent card): 17 of 4570 (0.4%), lead 115 d, no baseline | **PROVEN** | 418 of 3490 (12%) | 4.1% | 2.94 (2.44 to 3.53) | 100 | us-sam-dhs-notices-full-titles.jsonl (43950 rows, complete) |
| `us-dhs-acquisition-forecast-title-three-words-other-components` | PARTIAL (parent card): 17 of 4570 (0.4%), lead 115 d, no baseline | **PROVEN** on the bench; shown as **PARTIAL** (our caveat) | 258 of 1809 (14%) | 7.0% | 2.03 (1.66 to 2.48) | 85 | us-sam-dhs-notices-full-titles.jsonl (43950 rows, complete) |
| `us-dhs-acquisition-forecast-title-words` | PARTIAL (parent card): 17 of 4570 (0.4%), lead 115 d, no baseline | **PARTIAL** | 1688 of 4255 (40%) | 28% | 1.4 (1.32 to 1.49) | 85 | us-sam-dhs-notices-full-titles.jsonl (43950 rows, complete) |
| `us-dhs-acquisition-forecast-title-words-180-days` | PARTIAL (parent card): 17 of 4570 (0.4%), lead 115 d, no baseline | **PROVEN** on the bench; shown as **PARTIAL** (our caveat) | 1597 of 5463 (29%) | 17% | 1.76 (1.63 to 1.89) | 46 | us-sam-dhs-notices-full-titles.jsonl (43950 rows, complete) |
| `us-dhs-acquisition-forecast-title-words-180-days-calls-only` | PARTIAL (parent card): 17 of 4570 (0.4%), lead 115 d, no baseline | **PROVEN** on the bench; shown as **PARTIAL** (our caveat) | 1125 of 5463 (21%) | 11% | 1.83 (1.67 to 2) | 57 | us-sam-dhs-notices-full-titles.jsonl (43950 rows, complete) |
| `us-dhs-acquisition-forecast-title-words-coast-guard` | PARTIAL (parent card): 17 of 4570 (0.4%), lead 115 d, no baseline | **PARTIAL** | 1070 of 1914 (56%) | 40% | 1.39 (1.3 to 1.49) | 79.5 | us-sam-dhs-notices-full-titles.jsonl (43950 rows, complete) |
| `us-dhs-acquisition-forecast-title-words-other-components` | PARTIAL (parent card): 17 of 4570 (0.4%), lead 115 d, no baseline | **PARTIAL** | 618 of 2341 (26%) | 19% | 1.4 (1.26 to 1.56) | 92 | us-sam-dhs-notices-full-titles.jsonl (43950 rows, complete) |
| `wb-procurement-plan-lines-all-sectors` | no old card (new rule) | **PARTIAL** | 1065 of 19507 (5.5%) | 31% | 2.27 (2.22 to 2.32) | 89 | wb-procurement-notices-all.jsonl (398912 rows, complete) |
| `wb-procurement-plan-lines-all-sectors-open-market` | no old card (new rule) | **PARTIAL** | 1077 of 5539 (19%) | 30% | 2.82 (2.71 to 2.94) | 86 | wb-procurement-notices-all.jsonl (398912 rows, complete) |
| `wb-procurement-plan-lines-all-sectors-open-market-pending` | no old card (new rule) | **PROVEN** on the bench; shown as **PARTIAL** (our caveat) | 996 of 5236 (19%) | 30% | 2.83 (2.71 to 2.96) | 92 | wb-procurement-notices-all.jsonl (398912 rows, complete) |
| `wb-procurement-plan-lines-all-sectors-open-market-pending-notice-open-a-week-when-posted` | no old card (new rule) | **PROVEN** | 788 of 5236 (15%) | 28% | 2.8 (2.68 to 2.93) | 78 | wb-procurement-notices-all-open-a-week-when-posted.jsonl (398912 rows, complete) |
| `wb-procurement-plan-lines-all-sectors-open-market-pending-notice-open-a-week-when-posted-one-per-activity-number` | no old card (new rule) | **PROVEN** | 746 of 4663 (16%) | 28% | 2.83 (2.7 to 2.97) | 76 | wb-procurement-notices-all-open-a-week-when-posted.jsonl (398912 rows, complete) |
| `wb-procurement-plan-lines-all-sectors-open-market-pending-notice-open-when-posted` | no old card (new rule) | **PROVEN** | 856 of 5236 (16%) | 29% | 2.86 (2.73 to 2.99) | 80 | wb-procurement-notices-all-open-when-posted.jsonl (398912 rows, complete) |
| `wb-procurement-plan-lines-all-sectors-open-market-pending-unannounced` | no old card (new rule) | **PROVEN** on the bench; shown as **PARTIAL** (our caveat) | 991 of 5123 (19%) | 29% | 2.89 (2.77 to 3.02) | 92 | wb-procurement-notices-all.jsonl (398912 rows, complete) |
| `wb-procurement-plan-lines-medical` | PARTIAL: 21 of 360 (5.8%), lead 70 d, lift 1.65 | **PARTIAL** | 21 of 360 (5.8%) | 35% | 1.64 (1.39 to 1.93) | 70 | wb-procurement-notices-all.jsonl (398912 rows, complete) |

New cards and signal copies: `hackathon/lab/cards/w4/<id>.md` and `hackathon/lab/signals/w4/<id>.json`. Old cards: `hackathon/lab/cards/<id>.md`.

## Tender lists built (hackathon/lab/corpus_extra/)

| File | Rows | From | To | Complete? | Source | Licence |
|---|---|---|---|---|---|---|
| `uk-contracts-finder-full.jsonl` | 667157 | 2014-12-17 (complete from 2017-01-01; one stray award dated 2011) | 2026-11-27 | yes: every Contracts Finder notice (opportunity, future opportunity, early engagement, award), all buyers and sectors; non-devolved UK bodies only (that is what the portal covers) | https://data.open-contracting.org/en/publication/128 (yearly .jsonl.gz, retrieved by the registry 4 Nov 2026) + https://www.contractsfinder.service.gov.uk/Published/Notices/OCDS/Search for 1-27 Nov 2026 | Open Government Licence v3.0 |
| `jp-kkj-chiba-city-2024-2026.jsonl` | 1853 | 2024-01-04 | 2026-11-27 | yes for ONE buyer: every notice the Public Demand Information Portal (KKJ) API returns for 千葉県千葉市 (Chiba City), all sectors; checked against the JETRO 2026 local list (58 of 58 Chiba notices present). SLICE: one city | https://www.kkj.go.jp/api/?Organization_Name=千葉市&CFT_Issue_Date=<month> (XML, no key; fetched 2026-11-28 month by month) | open API of the SME Agency portal, no key or login; portal terms of use apply (not read in detail) |
| `jp-kkj-hospital-budget-buyers-2024-2026.jsonl` | 6732 | 2024-01-04 | 2026-11-27 | NO: slice = the 24 cities and prefectures of the hospital budget file; KKJ has rows for only 14 of them and is thin for most (vs JETRO 2026 list: 千葉市 58/58, 仙台市 5/37, さいたま市 7/102, 熊本市 33/82, 群馬県 26/56; zero rows for 川崎市 愛知県 池田市 みよし市 金沢市 庄原市 茅ヶ崎市 茨城県 宇和島市 美郷町). Use only the Chiba file for scoring | https://www.kkj.go.jp/api/?Organization_Name=<buyer>&CFT_Issue_Date=<month> (XML, no key; 840 queries, fetched 2026-11-28) | open API of the SME Agency portal, no key or login; portal terms of use apply (not read in detail) |
| `ca-seao-notices-full.jsonl` | 343576 | 2021-03-01 | 2026-11-22 | yes: every procedure in Québec's register SEAO (one row per OCDS ocid, first publication date; calls for tenders 100,991, direct contracts 198,079 published after signature, contract results 37,968, other 6,538), all buyers and sectors | https://www.donneesquebec.ca/recherche/dataset/systeme-electronique-dappel-doffres-seao (72 monthly/weekly OCDS JSON files; built by w4-corpora/job_ca/run.py) | CC-BY 4.0 |
| `us-sam-dhs-notices-full.jsonl` | 43950 | 2020-10-01 | 2026-11-27 | yes for the Department of Homeland Security: every SAM.gov Contract Opportunities notice of DHS (one row per solicitation number and notice type, first posting date; all sub-agencies and sectors); forecast numbers filled in ids where quoted | https://sam.gov/data-services/Contract%20Opportunities (public extracts FY2021..FY2026 archive + active file; built by w4-corpora/job_us/run.py) | US government work, public domain |
| `wb-procurement-notices-all.jsonl` | 398912 | 2015-01-01 (asked period 2021 on: 322,565 rows; 2015 to 2020 added for the leakage check) | 2026-11-27 | yes: every World Bank procurement notice the API returns, all notice types (contract award 306,519; expressions of interest 50,865; invitation for bids 38,986; general procurement notice 2,100; prequalification 442) and all four procurement groups; monthly counts add up to the API total. ids (bid reference, STEP-<activity number>-<group>) only on the 13,351 rows that match events of the wb-procurement-plan-lines-* signal files, to keep the bench fast | https://search.worldbank.org/api/v2/procnotices (month by month with submission_strdate / submission_enddate; scripts world/scripts/wb_fetch.py and wb_build.py; harvested 28 Nov 2026) | World Bank open data, no key; no licence line on the API itself (the Bank's general dataset terms are CC BY 4.0) |
| `wb-procurement-notices-all-fullids.jsonl` | 398912 | 2015-01-01 | 2026-11-27 | yes: same rows as wb-procurement-notices-all.jsonl, with ids on every row (bid reference without spaces, STEP-<activity number>-<group>, project id): use this one for any other rule that joins on the reference or the project id (1,043,921 id tokens, so the bench loads it more slowly) | same as wb-procurement-notices-all.jsonl (world/scripts/wb_fullids.py) | same as wb-procurement-notices-all.jsonl |
| `co-secop2-processes-2025-2026.jsonl` | 325183 | 2025-01-01 | 2026-11-26 | yes for competitive modalities, every buyer and sector (competition 264,707; requests for information 60,014 as kind consultation; other 462). no for "Contratación directa" and "Contratación régimen especial": left out (about 3.2 million more rows). ids = linked plan line ids of signal co-annual-purchase-plan-equipment-2026 only | https://www.datos.gov.co/resource/p6dx-8zbt.json (Socrata; scripts world/scripts/co_fetch.py and co_build.py; harvested 28 Nov 2026) | CC BY-SA 4.0 (stated on the dataset) |
| `co-secop2-processes-2025-2026-competitive-plus-medlab.jsonl` | 391790 | 2025-01-01 | 2026-11-26 | yes for competitive modalities in every sector and for medical and lab UNSPSC codes in every modality (the 66,607 direct and special-regime rows of the old medical and lab list are added); a direct contract outside medical and lab codes is not in it. 1,193 of the 1,247 linked plan lines of the signal are found | same as co-secop2-processes-2025-2026.jsonl plus the earlier medical and lab list (world/scripts/co_union.py) | CC BY-SA 4.0 |
| `au-austender-contracts-2023-2026.jsonl` | 229636 | 2023-01-02 | 2026-11-27 | yes: every AusTender contract notice published in the period (302,632 releases, amendments folded into the parent notice; limited tender 135,576, open tender 93,884, selective 176), kind result. ids = CN ID; ATM ID and SON ID added for 47,440 notices only (those listed in the weekly spreadsheets, which the site keeps for 79 weeks: publish or amendment dates 26 May 2025 to 27 Nov 2026) | https://api.tenders.gov.au/ocds/findByDates/contractPublished/<from>/<to> and weekly exports https://www.tenders.gov.au/Reports/CnWeeklyExportDownload/<uuid> (scripts world/scripts/au_fetch.py, au_links.py, au_contracts.py; harvested 28 Nov 2026) | CC BY 3.0 AU |
| `au-austender-atm.jsonl` | 3295 | 2023-01-01 | 2026-11-27 | yes for what the public approach-to-market search returns for publish dates 1 Jan 2023 to 28 Nov 2026 (3,550 result rows, 3,295 distinct notices; when a notice is returned under two days the earlier day is kept); not confirmed against a second source. kind competition, ids = ATM ID, date = publish day | https://www.tenders.gov.au/Search/AtmAdvancedSearch?PublishFrom=<day>&PublishTo=<day> day by day, full description from .../AtmAdvancedSearchDownload (scripts world/scripts/au_atm_days.py and au_atm.py; harvested 28 Nov 2026) | CC BY 3.0 AU (AusTender site content) |
| `au-austender-planned-procurements-2025-2026.jsonl` | 952 | 2025-05-27 | 2026-11-27 | no: only planned procurements created or changed in the last 79 weeks (the weekly spreadsheets the site keeps; 1,552 weekly rows, 952 distinct entries). kind planning, ids = agency reference, date = earliest Last Updated date seen, text holds the estimated quarter of the approach to market and the status (As Published 345, Withdrawn 272, Amended 264, To Market 71). Contact names, phones and e-mails are not copied | https://www.tenders.gov.au/Reports/PpWeeklyExportDownload/<uuid> (scripts world/scripts/au_weekly.sh and au_links.py; harvested 28 Nov 2026) | CC BY 3.0 AU (AusTender site content) |
| `tw-pcc-tenders-full.jsonl` | 1137880 | 2023-01-01 | 2026-11-27 | yes for the 72 organisations of tw-public-review-of-tender-documents (+ the parent company 台灣中油股份有限公司): mirror day lists joined with the official tender search of those buyer names. For ALL OTHER buyers (7,463 buyer names in total, every sector) it is the mirror list only: NOT complete, it lacks 13 weekdays the mirror has no list for (2024-12-23, 2025-01-15, 2025-01-22, 2025-02-19..21, 2025-03-17..19, 2025-03-28, 2025-05-27, 2025-09-10, 2026-06-24) and the small e-quotation calls (公開取得電子報價單); measured on the signal buyers the mirror has 244,040 of 254,765 official notices on the same buyer+case+day (95.8%). Rows: 971,865 calls (competition), 67,732 call corrections (other), 98,283 public-review and RFI notices (consultation). ids only on 302 calls of the signal events (152 of 168 case numbers) | https://pcc-api.openfun.app/api/listbydate?date=YYYYMMDD (g0v/OpenFun MIRROR of web.pcc.gov.tw; day lists fetched 2026-11-28 by lane w4-exhaust, read from /bulk2/runs/prompthack-viran/work/w4-exhaust/tw) + https://web.pcc.gov.tw/prkms/tender/common/basic/readTenderBasic (official tender search, by buyer name, half-year windows, fetched 2026-11-28) | public government portal, read as a visitor without login; mirror API open without key (guest rate limit); licence terms not read in detail |
| `tw-pcc-awards-full.jsonl` | 1100530 | 2023-01-01 | 2026-11-27 | NO (mirror only): award notices (決標公告), failed-award notices (無法決標公告, about 381,000), periodic award lists and other notice types of every buyer, as listed by the mirror; same 13 missing weekdays; not checked against the portal. Not a tender list: kind result/other, ids empty. Not used by any card of this lane | https://pcc-api.openfun.app/api/listbydate?date=YYYYMMDD (g0v/OpenFun MIRROR; day lists as saved by lane w4-exhaust) | mirror API open without key; licence terms not read in detail |
| `tw-pcc-tenders-signal-buyers-2023-2026.jsonl` | 254765 | 2023-01-03 | 2026-11-27 | SLICE by buyer, official source only: every row the official PCC tender search lists for the 72 organisations of tw-public-review-of-tender-documents + the parent 台灣中油股份有限公司 (name search, sub-units included: 295 buyer names), 584 of 584 searches complete, 2 rows without a link lost. CAUTION: the search shows a corrected call only as its correction, dated on the correction day (16,245 such rows, kind other), so first-call dates are better in tw-pcc-tenders-full.jsonl | https://web.pcc.gov.tw/prkms/tender/common/basic/readTenderBasic?orgName=<buyer>&tenderStartDate=..&tenderEndDate=.. (fetched 2026-11-28) | public government portal, read as a visitor without login; licence terms not read in detail |
| `uk-fts-full.jsonl` | 346545 | 2021-01-01 | 2026-11-28 | yes: every Find a Tender notice under all regulations (195,276 under the pre-2025 regulations + 151,269 Procurement Act notices UK1-UK17), one row per notice; notice numbers continuous per year except 20 (2021), 8 (2022), 22 (2023), 0 (2024), 109 (2025), 1,700 of 112,827 (2026) that the API did not return | https://www.find-tender.service.gov.uk/api/1.0/ocdsReleasePackages (date paging; the cursor paging loses notices) | Open Government Licence v3.0 |
| `uk-cf-fts-full.jsonl` | 976797 | 2014-12-17 (Contracts Finder complete from 2017-01-01; Find a Tender from 2021-01-01) | 2026-11-28 | yes: Contracts Finder + Find a Tender merged, 36,905 Contracts Finder copies of Find a Tender notices dropped (same buyer, title and kind class within 7 days); ids hold only quoted grant references (no OCID) | uk-contracts-finder-full.jsonl + uk-fts-full.jsonl (script w4-corpora/uk/scripts/merge_cf_fts.py) | Open Government Licence v3.0 |
| `us-sam-notices-full.jsonl` | 1714205 | 2020-10-01 | 2026-11-27 | yes: every SAM.gov Contract Opportunities notice of every federal agency (one row per solicitation number and notice type, first posting date; competition 842,859, result 426,761, planning 150,609, consultation 149,431, other 110,154, direct_award 34,391; text cut to 200 characters of description). 1 GB: for a bench run cut it to the agencies the signal covers, as us-sam-dhs-notices-full.jsonl does | https://sam.gov/data-services/Contract%20Opportunities (public extracts FY2021..FY2026 archive + active file, 2,343,102 notice versions; built by w4-corpora/job_us/run.py) | US government work, public domain |
| `no-doffin-notices.jsonl` | 64946 | 2023-01-02 | 2026-11-28 | yes: every notice Doffin published in the period, all notice types (competition 40,854; contract award 12,932; planning 6,162; cancelled or changed 3,347; notice of intent 1,651), harvested day by day (no day reaches the 1,000-hit cap). 19,579 rows are national only (not sent to TED): flag in the first words of text and in field on_ted; ted_id on 26,418 rows. Full CPV codes from the notice detail on 64,891 rows (the other 55 have the 2-digit division only). ids = Doffin notice id; buyer_org_no = Norwegian organisation number; procedure_id = Doffin procedure id | POST https://api.doffin.no/webclient/api/v2/search-api/search (one query per day) and GET https://api.doffin.no/webclient/api/v2/notices-api/notices/<id> (scripts world/scripts/no_fetch.py, world/fly_no/no_detail.py, world/scripts/no_build.py; harvested 28 Nov 2026) | public web API of doffin.no, no key; no licence line found on the API (check the Doffin terms before redistribution) |
| `ca-canadabuys-tender-notices-full.jsonl` | 239024 | 2012-02-03 (5 stray tender notices dated 2010-2011; tender notices are thin before mid-2012) | 2026-11-28 | yes: every tender notice (102,945: competition 92,728; advance contract award notices 6,262 as direct_award, a PRE-award notice; requests for information 3,955 as consultation) and every award notice (136,079, kind result, tid canadabuys:award:<ref>) in the four CanadaBuys open data files (legacy Buyandsell 2009-2022 + CanadaBuys from 2022-08-08), all buyers and sectors, one row per reference number with its first publication date. Federal departments, agencies and Crown corporations plus the few other bodies that post on CanadaBuys; provinces, cities, hospitals and universities are NOT here (they use MERX, SEAO, Bonfire, bids&tenders) | https://open.canada.ca/data/en/dataset/6abd20d4-7a1c-4b38-baa2-9525d0bb2fd2 (files under https://canadabuys.canada.ca/opendata/pub/; award notices: dataset a1acb126-9ce8-40a9-b889-5da2b1dd20cb) | Open Government Licence - Canada |
| `ca-canadabuys-tender-notices-full-ids.jsonl` | 239024 | 2012-02-03 (5 stray tender notices dated 2010-2011) | 2026-11-28 | yes: the same 239,024 rows as ca-canadabuys-tender-notices-full.jsonl (every federal tender notice and award notice in the four CanadaBuys open data files), in the same order; only the ids value is added: the solicitation number root (the part before "/") on the 11,504 rows whose root is also the root of a request for information (3,828 consultation, 1,111 competition, 6,538 result, 27 direct_award; 3,100 distinct roots). Made for identifier joins on the root (signal files ca-canadabuys-rfi-same-solicitation-root*.json). Text fields are unchanged and, like the source file, still hold some contact names in archive rows | https://open.canada.ca/data/en/dataset/6abd20d4-7a1c-4b38-baa2-9525d0bb2fd2 (files under https://canadabuys.canada.ca/opendata/pub/; award notices: dataset a1acb126-9ce8-40a9-b889-5da2b1dd20cb) | Open Government Licence - Canada |
| `ca-canadabuys-tender-notices-new-portal-2022-2026.jsonl` | 61298 | 2022-08-08 | 2026-11-28 | yes: every row of ca-canadabuys-tender-notices-full.jsonl dated 2022-08-08 or later, unchanged (28,632 competition, 1,126 consultation, 1,877 direct_award, 29,663 result). A slice for bench runs on the new portal only (signal file ca-canadabuys-rfi-title-three-words-new-portal.json) | https://open.canada.ca/data/en/dataset/6abd20d4-7a1c-4b38-baa2-9525d0bb2fd2 (files under https://canadabuys.canada.ca/opendata/pub/; award notices: dataset a1acb126-9ce8-40a9-b889-5da2b1dd20cb) | Open Government Licence - Canada |
| `ca-canadabuys-tender-notices-full-ids-cancelled-calls.jsonl` | 239024 | 2012-02-03 (5 stray tender notices dated 2010-2011) | 2026-11-28 | yes: the same 239,024 rows as ca-canadabuys-tender-notices-full.jsonl (every federal tender notice and award notice in the four CanadaBuys open data files), in the same order; only the ids value is added: the solicitation number root (the part before "/") on the 8,797 rows whose root is the root of a cancelled call for tenders with a usable last amendment date (5,402 competition, 3,335 result, 45 consultation, 15 direct_award; 3,358 distinct roots). Made for identifier joins on the root (signal files ca-canadabuys-cancelled-call-same-solicitation-root.json and ca-canadabuys-cancelled-call-same-solicitation-root-new-portal.json). The status Cancelled is the status in the files downloaded on 28 Nov 2026; the files give no cancellation day | https://open.canada.ca/data/en/dataset/6abd20d4-7a1c-4b38-baa2-9525d0bb2fd2 (files under https://canadabuys.canada.ca/opendata/pub/; award notices: dataset a1acb126-9ce8-40a9-b889-5da2b1dd20cb) | Open Government Licence - Canada |
| `wb-procurement-notices-all-open-when-posted.jsonl` | 398912 | 2015-01-01 | 2026-11-27 | yes: same rows as wb-procurement-notices-all.jsonl. Working copy: a competition notice whose printed deadline is fewer than 1 day after the Bank's posting day has kind "posted-late" instead of "competition" (11,237 rows). No row is removed. 4,914 competition notices with no printed deadline (2015 to 2019, bar 17 rows) stay "competition" | same as wb-procurement-notices-all.jsonl (wbfix/scripts/build_open.py) | same as wb-procurement-notices-all.jsonl |
| `wb-procurement-notices-all-open-a-week-when-posted.jsonl` | 398912 | 2015-01-01 | 2026-11-27 | yes: same rows as wb-procurement-notices-all.jsonl. Working copy: a competition notice whose printed deadline is fewer than 7 days after the Bank's posting day has kind "posted-late" instead of "competition" (17,097 rows). No row is removed. 4,914 competition notices with no printed deadline (2015 to 2019, bar 17 rows) stay "competition" | same as wb-procurement-notices-all.jsonl (wbfix/scripts/build_open.py) | same as wb-procurement-notices-all.jsonl |

## Canada (Québec): Canada Foundation for Innovation decision sheets → Québec tender register (SEAO)

**Old card: PARTIAL. New card: DEAD.** The old 89% was the base rate of big universities, not the signal.

- Signal id: `ca-cfi-quebec-infrastructure-grants` (copy in `lab/signals/w4/`, rule unchanged; aliases re-checked against the buyer names the register prints).
- Where public: decision sheets per round and province on innovation.ca (PDF, free). Tender side: SEAO open data on donneesquebec.ca (OCDS JSON, CC-BY 4.0).
- Rule: if the foundation funds a project whose title names an instrument class, expect a notice from the same institution or its teaching hospital naming that instrument class within 365 days.
- New tender list: `lab/corpus_extra/ca-seao-notices-full.jsonl`. 343,576 procedures, 1 Mar 2021 to 22 Nov 2026, every buyer and sector in Québec. 100,991 calls for tenders, 198,079 direct contracts (published after signature), 37,968 contract results, 6,538 other. Built from 72 monthly and weekly files by `job_ca/run.py` on a Fly machine.

| | old card (matched tenders only) | new card (complete register) |
|---|---|---|
| Verdict | PARTIAL | DEAD |
| Signals scored | 46 | 46 |
| Hit rate | 89% (41 of 46) | 91% (42 of 46), interval 80% to 97% |
| Same institutions on random days | not computable | 86% |
| Lift over random days | none | 1.06 (0.91 to 1.24) |
| Lift over matched institutions without the signal | none | 2.58 (1.73 to 3.84), baseline 35% |
| Median lead | 101 days | 64 days |
| Tenders in scope caught | n/a | 267 of 26,604 (1.0%) |

Knob (which projects count): cautious = balanced = instrument class named: 42 of 46 (91%), lift 1.06. Wide = every funded project: 184 of 266 (69%), lift 1.05 (0.93 to 1.18).
By round: Sept 2022 12 of 14; Sept 2024 7 of 7; Oct 2025 23 of 25; Aug 2026 round (10 projects) still open. By institution (hits of closed): Université de Montréal 12 of 12, Université Laval 10 of 11, Polytechnique Montréal 6 of 6, McGill 4 of 6, Sherbrooke 3 of 3, INRS 3 of 3, Concordia 2 of 2, UQAM 1 of 2, UQTR 1 of 1. All are lab and research instruments; one country.

Why it is dead: these institutions publish a notice with words like "microscope", "imagerie", "serveur" or "robot" almost every year anyway. 86% of random days are followed by one within 365 days. The rule's word test is too loose to tell the funded purchase from routine buying. Example of a false hit the rule counts: a CFI spinning-disc microscopy project at Université de Montréal "matched" a rental and service contract for a urine chemistry analyser.

A tighter rule we tried and dropped: the notice must name the foundation (FCI or CFI) and the project's object word. Only 130 of the 36,468 notices of these institutions name the foundation at all, and the tight rule finds 10 of 266 closed projects (4%). Institutions rarely write the funder into the notice.

What is still true (hand-read, not a bench number): about 10 of the 46 closed projects have a notice that is clearly the funded purchase. Three worked cases:
1. Saw: 10 Oct 2025, decision sheet, Concordia University, "CARBON: Cryo-NMR for Accelerated Research in Biology, Organic chemistry ...". Predicted: an NMR purchase by Concordia before 10 Oct 2026. Happened: 30 Mar 2026, call for tenders "Acquisition et installation d'un spectromètre RMN 500 MHz équipé d'une sonde cryogénique", 171 days later. https://www.innovation.ca/sites/default/files/2025-10/Qu%C3%A9bec.pdf → https://seao.gouv.qc.ca/avis-resultat-recherche/consulter?ItemId=bda4ba37-b24d-4a21-9301-3658d3b4072b (the register's API shows this call was cancelled on 10 Sep 2026: no compliant bid; the earlier report called that date an award).
2. Saw: 10 Oct 2025, Université Laval, "Hybrid stereo-electroencephalography in drug-resistant focal epilepsy ...". Happened: 24 Oct 2025, direct contract "STÉRÉO-ÉLECTROENCÉPHALOGRAPHIE (SEEG) HYBRIDE", 14 days later. A direct contract is published after signature: no supplier could act on it.
3. Saw: 13 Sep 2024, Polytechnique Montréal, "Multifrequency Ultrasound Platform for the Process Intensification ...". Happened: 6 Dec 2024, direct contract "Achat d'un générateur à ultrasons multifréquence et un réacteur ...", 84 days later. Again a direct contract.

Two tighter rules tested as second files (results below when the bench returns): `ca-cfi-quebec-infrastructure-grants-open-tender` (only calls for tenders count) and `ca-cfi-quebec-infrastructure-grants-tender-names-grant` (the notice title must name FCI / CFI).

What a supplier does with it: read the sheet as a lead list (institution, instrument, amount), then call the lab. Do not wait for the register: most funded instruments are bought by direct contract and appear only after signature.
What to tune: replace the instrument-class word by the exact instrument (model class, field strength, technique), by hand or with a language model; count only calls for tenders.
Who else sees it: the sheets are public the day of the announcement and every instrument maker's Canadian sales team reads them. The edge is small.

## United States: Department of Homeland Security acquisition forecast → SAM.gov notices

**Old card: PARTIAL (17 of 4,570, no baseline). New card, same rule: PARTIAL (19 of 4,571). New two-word title rule: PARTIAL at 540 days; PROVEN on the bench at 180 days, but shown as PARTIAL by our own caveat (37 of 80 hits read are the forecast requirement). New three-rarest-words rule: PROVEN (418 of 3,490, 12%, lift 2.94, median lead 100 days) and about 90% right by hand.**

- Where public: the DHS forecast list at https://apfs-cloud.dhs.gov/forecast/ (free; 15 archived copies 2023 to 2026 plus the live list, 6,479 records). Tender side: SAM.gov Contract Opportunities, public bulk extracts (free, no key).
- New tender lists: `lab/corpus_extra/us-sam-dhs-notices-full.jsonl`: every DHS notice posted 1 Oct 2020 to 27 Nov 2026, 43,950 rows (one per solicitation number and notice type, first posting date). `lab/corpus_extra/us-sam-notices-full.jsonl`: the same for every federal agency, 1,714,205 rows built from 2,343,102 notice versions (solicitations 842,859; award notices 426,761; presolicitations 150,609; sources sought 149,431; special notices 110,154; sole-source justifications 34,391). Built on a Fly machine by `work/w4-corpora/job_us/run.py`.

### Rule 1 (the old card's rule): the notice quotes the forecast number

Signal id `us-dhs-acquisition-forecast`. Rule: if DHS publishes a forecast record, expect a SAM.gov notice that quotes its forecast number within 540 days.

| | old card (matched notices only) | new card (complete DHS list) |
|---|---|---|
| Verdict | PARTIAL | PARTIAL |
| Signals scored | 4,570 | 4,571 |
| Hit rate | 0.4% (17 of 4,570) | 0.4% (19 of 4,571), interval 0.3% to 0.7% |
| Number seen in a notice before the signal | not computable | 2 of 21 numbers (passes) |
| Median lead | 115 days | 94 days |
| Notices in scope caught | n/a | 20 of 33,682 |

Knob (days we wait): 180 days 14 of 5,853; 540 days 19 of 4,571; 900 days 15 of 3,065.
Every check passes except the hit rate. The reason is simple: contracting officers do not print the forecast number. Only 44 of the 43,950 DHS notices print one, and only 76 of 1.7 million federal notices print anything that looks like one. A miss means "no notice quoted the number", not "nothing was bought". The complete list did not change the verdict; it shows the join key is the problem.

### Rule 2 (new): same sub-agency, two distinctive title words

Signal id `us-dhs-acquisition-forecast-title-words` (plus `-coast-guard` and `-other-components` as halves). Rule: if DHS publishes a forecast record, expect a SAM.gov notice from the same sub-agency whose title carries two of the record's distinctive title words within 540 days. A word is distinctive when at most 1% of DHS notice titles carry it. 6,063 of the 6,479 records have two such words; 416 are left out. Solicitations, presolicitations, sources-sought and special notices count; award notices do not.

| Card | Verdict | Hits | Random days | Lift (95% interval) | Just before the signal | Median lead | Notices caught |
|---|---|---|---|---|---|---|---|
| all components | PARTIAL | 1,688 of 4,255 (40%, 38% to 41%) | 28% | 1.40 (1.32 to 1.49) | 36% | 85 days | 4,026 of 33,417 (12%) |
| Coast Guard | PARTIAL | 1,070 of 1,914 (56%) | 40% | 1.39 (1.30 to 1.49) | 47% | 79.5 days | 2,680 of 24,903 (11%) |
| all other components | PARTIAL | 618 of 2,341 (26%) | 19% | 1.40 (1.26 to 1.56) | 27% | 92 days | 1,346 of 8,514 (16%) |

All three fail one check only: the lift over the same sub-agencies on random days must reach 1.5. Matched organisations without the signal: 0.2%, lift 149 (passes). Holds after the cut date: 39% before 9 Jul 2024, 41% after.

Knob (days we wait), all components: 180 days 1,597 of 5,463 (29%), lift 1.79; 540 days 1,688 of 4,255 (40%), lift 1.40; 900 days 1,294 of 2,845 (45%), lift 1.18. The lift is in the first months: the forecast says when, more than whether.

Tuning step, chosen after reading that card (same events, same word rule, only the waiting time is 180 days):
- `us-dhs-acquisition-forecast-title-words-180-days`: **PROVEN on the bench, shown as PARTIAL (caveat file)**: 1597 of 5463 (29%), same sub-agencies on random days 17%, lift 1.76 (1.63 to 1.89), median lead 46 days.
- `us-dhs-acquisition-forecast-title-words-180-days-calls-only` (only solicitations count): **PROVEN on the bench, shown as PARTIAL (caveat file)**: 1125 of 5463 (21%), same sub-agencies on random days 11%, lift 1.83 (1.67 to 2), median lead 57 days.

More on the two 180-day cards (both pass every fixed threshold):
- All notice kinds: 29% (28% to 30%), random days 17%, the 180 days just before the signal 24%, lead: median 46 days, middle half 18 to 92, 62% at least 30 days ahead. Knob: 90 days 1,220 of 5,631 (22%), lift 2.00; 180 days lift 1.76; 365 days 1,819 of 5,028 (36%), lift 1.52. After the cut date (31 Mar 2025): 34% (551 of 1,636); before: 27%. 158 hits (9.9%) come inside 7 days.
- Solicitations only: 21% (20% to 22%), random days 11%, just before the signal 12%, median lead 57 days, 69% at least 30 days ahead. Knob: 90 days 831 of 5,631 (15%), lift 2.01; 365 days 1,370 of 5,028 (27%), lift 1.63.

How many of the hits are the same requirement (hand-read sample, not a bench number). A helper drew 80 of the 1,597 hits at random (40 Coast Guard, 40 others) and read both ends:
- Coast Guard: 12 of 40 the same requirement, 10 related (same cutter or site, another job), 18 unrelated (mostly a notice for another cutter).
- Other sub-agencies: 25 of 40 the same, 2 related, 13 unrelated.
- By words matched: two words 14 of 53 the same (26%); three or four words 23 of 27 (85%).
- Weighted to all 1,597 hits: about 41% are true pairs (interval about 30% to 51%). So roughly 12% of forecast records are followed within 180 days by a notice that is really their own requirement, not 29%.
- Of the 37 true pairs, 15 came less than 30 days after the record.

### Rule 3 (new, built because of that sample): same sub-agency, the three rarest title words

Signal id `us-dhs-acquisition-forecast-title-three-rarest-words`. Rule: if DHS publishes a forecast record, expect a SAM.gov notice from the same sub-agency whose title carries all three of the record's rarest distinctive title words within 540 days (the window of the first card). 5,010 of the 6,479 records have three such words; 1,469 are left out.

- Bench: **PROVEN**: 418 of 3490 closed records (12%, interval 10.9% to 13.1%), same sub-agencies on random days 4.1%, lift 2.94 (2.44 to 3.53), the 540 days just before the record 9.3%, median lead 100 days. This card holds when read by hand (below).
- Knob (bench, days we wait): 90 days 264 of 4640 (5.7%), lift 4.44, median lead 37.5 days; 180 days 365 of 4514 (8.1%), lift 4.25, median lead 55 days; 360 days 427 of 4160 (10%), lift 3.39, median lead 79 days; 540 days 418 of 3490 (12%), lift 2.94, median lead 100 days; 720 days 351 of 2828 (12%), lift 2.26, median lead 113 days; 900 days 300 of 2324 (13%), lift 1.68, median lead 125.5 days.
- Lead: middle half 41.2 to 216 days; 82% of hits 30 days or more ahead; 21 hits inside 7 days. Cut date 2024-07-10: before 12% (283 of 2444), after 13% (135 of 1046). Notices caught: 726 of 33417.
- Our own count on the same files agrees: 540 days 418 of 3,490 (12.0%), random days 4.1% (719 of 17,449); 180 days 366 of 4,514 (8.1%), random days 2.1%; 365 days 430 of 4,150 (10.4%), random days 3.0%. Coast Guard 250 of 1,681 (15%); other sub-agencies 168 of 1,809 (9%). Kind of first notice at 540 days: solicitation 199, sources sought 150, special notice 41, presolicitation 28.
- In the 540 days before the record 325 of 3,484 records (9.3%) already had such a notice. So many requirements are already in motion when the record appears; the record adds most for the others. Counting only records with no such notice in the year before: 284 of 3,193 (8.9%), random days 2.0% (own count; under the 10% the bench asks for, so not a card).
- By hand (55 pairs of closed records in two random draws): about 90% of the 418 hits are the forecast requirement itself (interval 84% to 96%). Inside 365 days 37 of 39 are right. Later than 365 days, or after an earlier looser match, only 11 of 20. About 74% of hits are a true pair with 30 days or more of warning. For 291 of the 418 hits an archived copy of the record is earlier than the notice.
- The first version (any three of up to four words) could not be scored: its patterns were too long for the bench machine's memory. Own count for it at 540 days: 618 of 3,490 (17.7%), random days 7.2%; by hand 49 of 60 the same requirement (the wrong ones are notices for another cutter). Its half for all sub-agencies except the Coast Guard could be scored: PROVEN on the bench, shown as PARTIAL by our caveat (the same word test was already true for 14.1% of these records in the 540 days before the signal; 23 of 30 by hand): 258 of 1809 (14%), random days 7.0%, lift 2.03 (1.66 to 2.48), median lead 85 days; the Coast Guard half ran out of memory again.
- Worked case 1 (bundle W4CO-US-0220). Saw: 25 Jan 2024, forecast F2024064617, Immigration and Customs Enforcement, contract detention facility for the Newark, New Jersey area, value band over $100M (archived list of 30 May 2024). Predicted: a notice of that sub-agency with the three words by 18 Jul 2025. Happened: 26 Jun 2024, solicitation "Contract Detention Facility Solicitation - ERO Newark, New Jersey Area of Responsibility", 153 days later. http://web.archive.org/web/20240530010339/https://apfs-cloud.dhs.gov/api/forecast/ → https://sam.gov/opp/c86c2058dfda43e8a41a1624ff96d735/view
- Worked case 2 (bundle W4CO-US-0214). Saw: 13 Apr 2023, forecast F2022058847, FEMA, "NFIP Community Rating System (CRS) Program Services", $50M to $100M (archived 22 Apr 2023). Happened: 18 Sep 2023, solicitation "COMMUNITY RATING SYSTEM (CRS) PROGRAM", 158 days later. http://web.archive.org/web/20230422123109/https://apfs-cloud.dhs.gov/api/forecast/ → https://sam.gov/opp/16117da4eb194c2a90100feb4519b4d8/view
- Evidence: 40 bundles (30 hits read as the same requirement, each with an archived copy earlier than the notice, leads 62 to 315 days; 10 misses) under `evidence/us-dhs-acquisition-forecast-title-three-rarest-words/`; 30 pairs. Full helper text: `work/w4-corpora/report-us3w.txt`; sample tables in `work/w4-corpora/us3w/`.

### Rule 2, more detail

By sub-agency at 540 days (hits of closed): Coast Guard 1,070 of 1,914 (56%); Customs and Border Protection 153 of 562 (27%); Office of Procurement Operations (headquarters, CISA, Science and Technology) 158 of 512 (31%); Immigration and Customs Enforcement 85 of 278 (31%); FEMA 87 of 239 (36%); Citizenship and Immigration Services 44 of 299 (15%); Secret Service 39 of 183 (21%); Transportation Security Administration 38 of 218 (17%); Federal Law Enforcement Training Center 14 of 50 (28%).
By sector of the record (NAICS): manufacturing and parts 649 of 929 (70%); lodging and food 39 of 53 (74%); administrative and support services 170 of 376 (45%); construction 229 of 646 (35%); professional and technical services 400 of 1,719 (23%); information 47 of 187 (25%). Medical, laboratory and instrument records (by NAICS or title word): 74 of 175 (42%). One country, one department.
Kind of first notice: solicitation 788, sources sought 581, special notice 201, presolicitation 118. So about half of the first notices are market research, which is the earlier and better moment for a supplier.

What qualifies the 40% (all counted from our files):
- In the 540 days just before the signal the same word test is already true for 36% of records. After the signal it is 40%. Most records describe recurring work (cutter dockings, spare parts, follow-on service contracts) whose notices repeat with or without the forecast.
- We tried a "new requirement" filter (no notice of that sub-agency with those words in the year before): 704 of 2,800 (25%) got a notice within 540 days. The same filter applied at a fake date 540, 720 and 900 days earlier gives 27%, 21% and 17%. So the filter does not separate the forecast from chance, and we did not send it to the bench (the bench's random-day baseline would be biased low by such a filter).
- For 541 of the 1,688 hits the first archived copy of the record is not earlier than the notice. There the signal date is the publish date printed in the record, with no independent earlier capture.
- A helper read 30 hits with 3 or 4 matching words by hand: 27 are the same requirement. The 3 that are not were taken out of the bundles at 22:15 UTC (cases W4CO-US-0042, 0046, 0069; 27 hit bundles and 10 misses remain for that card).

Worked cases (all three: archived copy of the record earlier than the notice):
1. Saw: 28 Feb 2024, forecast F2024065306, Secret Service, "Precision Bolt Action Rifle System" (archived list of 30 May 2024). Predicted: a Secret Service notice with those words by 21 Aug 2025. Happened: 19 Jul 2024, solicitation "Precision Bolt Action Rifle System", 142 days after the record. http://web.archive.org/web/20240530010339/https://apfs-cloud.dhs.gov/api/forecast/ → https://sam.gov/opp/5c32e13290e840238e1aa555e180585d/view
2. Saw: 24 Jul 2024, forecast F2024066127, Customs and Border Protection, "Cellular Over The Horizon Enforcement Network (COTHEN) Support Services" (archived 26 Jul 2024). Happened: 13 May 2025, sources sought with the same title, 293 days later. http://web.archive.org/web/20240726154739/https://apfs-cloud.dhs.gov/api/forecast/ → https://sam.gov/opp/c5420da17506404389ddc790a10b34eb/view
3. Saw: 24 Mar 2025, forecast F2025069646, Secret Service, "Indoor sUAS multi-use Training Facility" (archived 7 Apr 2025; the record expected the solicitation on 21 Apr 2025). Happened: 31 Jul 2025, solicitation "Indoor Small Unmanned Aircraft Systems Multi-Use Training Facility", 129 days later. http://web.archive.org/web/20250407154318/https://apfs-cloud.dhs.gov/api/forecast/ → https://sam.gov/opp/3162030f9567431b89b4513539124668/view
Exact-number case: forecast F2023061007, Citizenship and Immigration Services, real-time captioning services, record 9 Jan 2023 → sources sought 21 Jun 2023 that quotes the number, 163 days. https://sam.gov/opp/b5574e75dd0a41169dc5b108a51c050a/view

- What a supplier does: read new forecast records of the sub-agency each week; each has an estimated solicitation date, a value range and the contracting office. Use it to prepare for the sources-sought notice, which is where the buyer still listens. Do not treat a record as proof that a notice will come: 6 in 10 have no matching title within 540 days.
- What to tune: the number of matching words first (two words: 1 in 4 hits is right; three or four: 5 in 6), then the waiting time (180 days).
- Who else sees it: everyone. The forecast is a public web list and US bid-intelligence services resell it. The edge is small and lies in reading it weekly.
- Evidence: 17 bundles for rule 1; 40 for rule 2 at 540 days (30 hits, 10 misses); 40 for the 180-day card (30 hits read by hand as the same requirement, leads 35 to 151 days, 28 with an archived copy earlier than the notice; 10 misses) under `evidence/us-dhs-acquisition-forecast-title-words-180-days/`. The hit bundles are true pairs picked by hand, not the average hit. Sample table: `work/w4-corpora/us180/us_precision_sample.csv`.

## United Kingdom: research equipment grants → university tenders (Contracts Finder and Find a Tender)

**Old card: PARTIAL (26%, 32 of 123, no baseline). New cards: PARTIAL. On the merged complete list: 43% (70 of 164) against 30% on random days, lift 1.40 (1.05 to 1.88). The baseline now exists and it is high: the grant adds little on top of "this university buys instruments all the time".**

### Contracts Finder, complete list

- **File:** `hackathon/lab/corpus_extra/uk-contracts-finder-full.jsonl`, 667,157 rows, one per notice.
- **Source:** Open Contracting Data Registry publication 128 (https://data.open-contracting.org/en/publication/128), yearly compiled OCDS files. Days after the registry's last retrieval (4 Nov 2026) come from the Contracts Finder OCDS search API (https://www.contractsfinder.service.gov.uk/Published/Notices/OCDS/Search): 11 pages, 1,099 releases for 1 to 27 Nov 2026. Licence: Open Government Licence v3.0.
- **Reproduce:** download the yearly files 2016 to 2026, run `uk/scripts/cf_convert_part.py` per year, then `cf_merge.py` (one row per notice id, earliest date kept). Raw files are in `w4-corpora/uk/raw/cf` and `uk/raw/cf_api`.
- **Period:** 2014-12-17 to 2026-11-27, complete from 2017-01-01 (one stray 2011 award).
- **Row format:** tid is `cf:<notice GUID>`, url is `https://www.contractsfinder.service.gov.uk/Notice/<id>`, procedure_id is the OCID.
- **Kinds:** competition 210,378; planning 6,931; consultation 18,004; result 379,258; direct_award 52,586. 248 duplicate ids were dropped. 14,086 buyer names.
- **Rows by year:** 2017 45,485; 2018 52,010; 2019 58,478; 2020 52,986; 2021 74,387; 2022 77,827; 2023 85,162; 2024 82,071; 2025 48,124; 2026 30,378.
- **What "complete" covers:** every notice Contracts Finder holds, all buyers and sectors.
- **What it does not cover:**
  - Scottish, Welsh and Northern Irish buyers mostly publish elsewhere.
  - Since 24 Feb 2025 most new tender notices go to Find a Tender. Competition notices fall from about 25,000 a year to 6,297 in 2025 and 2,213 in 2026, so any rule scored on Contracts Finder alone shows a false drop after that date.
- ids are empty except on 2 rows that quote a grant reference. value_eur is GBP x 1.17.

### Find a Tender, complete list 2021 to today, all regulations

- **File:** `hackathon/lab/corpus_extra/uk-fts-full.jsonl`, 346,545 rows, one per notice, 2021-01-01 to 2026-11-28.
- **Row format:** tid is `fts:<NNNNNN-YYYY>`, url is `https://www.find-tender.service.gov.uk/Notice/<id>`, ids = [OCID], procedure_id = OCID. An extra field `notice_type` holds UK1 to UK17 or "pre-2025 regulations".
- **Source:** Find a Tender OCDS release API, https://www.find-tender.service.gov.uk/api/1.0/ocdsReleasePackages, one release per notice. Licence: Open Government Licence v3.0.
- **Why not the registry file:** publication 41 keeps notice-level documents only for Procurement Act notices, so it cannot give the pre-2025-regulation notices.
- **Finding, cursor paging is broken:** the API's cursor paging inside a date window silently loses most notices (344 unique of about 3,472 for July 2023). What works is date paging: ask for the latest 100 up to time T, then move T to the oldest date on the page.
- **Rate limit:** the API answers HTTP 429 (wait 120 s) after about 15 to 40 calls per address, and the box address is blocked.
- **Reproduce:** `uk/scripts/api_crawl_fly2.py SLEEP DEADLINE FROM TO`, one date range per Fly machine (`drun`). We ran 20 ranges; all ended "complete" (3,871 pages, 385,877 releases, 39,332 overlap duplicates dropped). Then `uk/scripts/fts_convert.py`. Pages are in `w4-corpora/uk/fly2/*/pages`.
- **Rows by year:** 2021 32,445; 2022 36,721; 2023 38,028; 2024 41,699; 2025 86,525; 2026 111,127.
- **By regulation:** 195,276 under the pre-2025 regulations, 151,269 Procurement Act notices.
- **Kinds:** competition 78,759 (contract notice, UK4); planning 27,435 (prior information, UK1, UK3); consultation 13,598 (UK2); result 146,420 (award, UK6, UK7); direct_award 39,413 (UK5, awards without a call); other 40,920 (changes, cancellations, other UK types). 12,619 buyer names.
- **Completeness check by notice number:**

| Year | Highest number | Not returned by the API |
|---|---|---|
| 2021 | 32,542 | 20 |
| 2022 | 36,737 | 8 |
| 2023 | 38,048 | 22 |
| 2024 | 41,642 | 0 |
| 2025 | 86,608 | 109 |
| 2026 | 112,827 | 1,700 (1.5%) |

  We did not open the missing numbers one by one; they may be withdrawn notices.

### Merged list

- **File:** `hackathon/lab/corpus_extra/uk-cf-fts-full.jsonl`, 976,797 rows: all 346,545 Find a Tender rows plus 630,252 Contracts Finder rows.
- **Copies dropped:** 36,905 Contracts Finder notices that are also on Find a Tender (same normalised buyer, same title, same kind class, within 7 days). The two portals do not share OCIDs, so title, buyer and date is the only usable test.
- ids hold only quoted grant references, not OCIDs. Script: `uk/scripts/merge_cf_fts.py`.

### uk-research-equipment-grants re-scored

**Rule:** if a research council funds an equipment grant, expect a notice from the same university naming the instrument within 365 days of the grant start. All 176 events were kept in every copy.

| | Old card | Contracts Finder | Contracts Finder or Find a Tender | CF, CPV 38 only | CF or FTS, CPV 38 only |
|---|---|---|---|---|---|
| Verdict | PARTIAL, no baseline | PARTIAL | PARTIAL | PARTIAL | PARTIAL |
| Scoreable | 123 | 158 | 164 | 158 | 164 |
| Hit rate | 26% (32) | 37% (58), 30 to 44% | 43% (70), 35 to 50% | 29% (46), 23 to 37% | 32% (52), 25 to 39% |
| Baseline, same universities, random days | none | 28% | 30% | 20% | 21% |
| Lift over random days | none | 1.31 (0.95 to 1.81) | 1.40 (1.05 to 1.88) | 1.43 (0.97 to 2.12) | 1.49 (1.03 to 2.15) |
| Lift over matched organisations | none | 1.61 (1.13 to 2.29), fails | 1.70 (1.24 to 2.33), passes | 2.14 (1.35 to 3.39), passes | 2.18 (1.42 to 3.35), passes |
| Rate just before the grant | none | 43% | 45% | 34% | 35% |
| Median lead (days) | 106.5 | 74.5 | 74.5 | 75.0 | 75.5 |
| Window 180 days | 17% (21 of 127) | 27% (44 of 162), lift 1.22 | 33% (56 of 168), lift 1.41 | 22% (35), lift 1.41 | 24% (40 of 168), lift 1.50 |
| Window 365 days | 26% (32) | 37% (58), lift 1.31 | 43% (70), lift 1.40 | 29% (46), lift 1.43 | 32% (52), lift 1.49 |
| Window 730 days | 35% (38 of 108) | 45% (63 of 141), lift 1.19 | 49% (72 of 147), lift 1.31 | 35% (50), lift 1.24 | 37% (55 of 147), lift 1.34 |
| Cut date 2023-04-03 | not scored | 42% then 21%, fails | 45% (54/121) then 37% (16/43), holds | 34% then 17%, fails | 36% then 21%, holds |
| Tenders in scope / caught | n/a | 6,920 / 595 (8.6%) | 9,548 / 711 (7.4%) | 1,632 / 230 (14%) | 2,093 / 258 (12%) |
| Universities found as buyers | 40 of 59 | 55 of 59 | 57 of 59 | n/a | 57 of 59 |

The bench needs a lift of 1.5 with the lower end above 1.2.

**What the numbers say:**
- The missing baseline now exists and it is high. These universities publish a matching notice in about 30% of random one-year windows, and in 45% of the year just before the grant. The grant adds little on top of "this university buys instruments all the time".
- Adding Find a Tender removes the false drop after 2023 and brings in Scottish, Welsh and Northern Irish universities. On the merged list the only failing check is lift over random days.
- The CPV 38 rule on the merged list is a hair under the bar: lift 1.49, lower end 1.03, with 164 grants.

**The object test is the loose part.** It runs three word stems from the grant title over notice title plus text, and it errs both ways:
- False hit: a UCL "National Dark Fibre Facility" grant counts on a patient-transport tender of University College London Hospitals NHS Foundation Trust, because the bench finds the university name inside the trust name.
- False hit: a Warwick NMR grant counts on "TCSPC Equipment".
- Missed pair: the Manchester Chemical Ionisation Mass Spectrometer grant is only matched through its third candidate.
- Wrong body in the earlier hand list: "High Field NMR" was credited to University of Manchester but the buyer is Manchester Metropolitan University.
- Our own stricter re-count on Contracts Finder (instrument word in the notice title, buyer really the university) gives 28 of 166 closed windows. Reading those titles, about 10 name the same instrument as the grant.

**University names:** all 59 organisations were checked against the 14,086 Contracts Finder and 12,619 Find a Tender buyer names (`uk/scripts/alias_check.py`).
- Aliases added on 22 events (Contracts Finder copy) and 26 events (merged copy): London School of Hygiene & Tropical Medicine, National Oceanography Centre, UK Centre for Ecology & Hydrology, University of Lancaster, University of Durham, and name variants of Nottingham, Sussex, UK Biobank, Diamond Light Source, Cambridge, Royal Holloway, Newcastle and Northumbria.
- Not aliased on purpose: MRC Laboratory of Molecular Biology (the buyer would be UKRI/MRC, far broader).
- On neither portal as buyers: University College London, Imperial College London, Surrey, Cranfield, Queen Mary, Royal Veterinary College.

**Worked cases** (dates read on the live pages):
1. EP/T02433X/1, University of Huddersfield, Coherence Scanning Interferometer grant (EPSRC), funding start 2020-02-13. Tender "Supply of an Optical Interferometer Microscope" published 2020-03-04, 20 days later: https://www.contractsfinder.service.gov.uk/Notice/d64caa65-23bc-44db-8f17-815487a99004 (bundle W4CO-UK-0003).
2. MC_PC_17223, UK Biobank, Whole Genome Sequencing Vanguard project (MRC), start 2018-03-28. Tender "Whole Genome Sequencing Vanguard Informatics" published 2019-01-28, 306 days later (bundle W4CO-UK-0011).
3. A counter-case: EP/W006340/1, Newcastle University, ultrafast transient absorption facility, funding start 2021-12-01. The tender (NU/1722, which quotes the grant reference) was published 2021-10-14, 48 days before the start. The start date is not the day the university learned of the award.

**Signal date is the weak point.**
- The grant start is not a public date.
- Wayback, all 176 grant pages, three URL forms each: 113 have a capture. The first capture is a median 620 days after the start; 8 are within 90 days, 35 within a year, 4 before the start. One or more of the three lookups failed for 59 grants, so those first-capture dates are upper bounds.
- The API "created" field is a database reload date (2026-09-03 on every record).
- The HTML grant pages answer HTTP 202 with an empty body to scripts. The API record (`https://gtr.ukri.org/gtr/api/projects/<GUID>`, header `Accept: application/vnd.rcuk.gtr.json-v7`) is the usable document.

**What a supplier would do:** an instrument maker reads new equipment grants weekly and calls the facility named on the grant. The money is ring-fenced and must be spent in the grant period, and the tender, when it comes, is open for about 30 days. It is a list of funded named buyers, not a timing signal: fewer than half produce a public tender inside a year.

**What to tune:** the window (table above), the object test (title only, or CPV 38), and a better dated signal source.

**Who else can see it:** everybody. Gateway to Research is open (API, Open Government Licence), and incumbent sales teams already know the facility leads.

### Bundles and pairs

- 15 bundles in `/bulk3/runs/prompthack-viran/evidence/uk-research-equipment-grants/`: 2 hits (W4CO-UK-0003, W4CO-UK-0011) and 13 misses (W4CO-UK-0014 to W4CO-UK-0026), all valid.
- Signal document is the Gateway to Research API record (`signal.json`); tender document is the Contracts Finder page (`tender.html`).
- 11 hand-picked pairs were rejected under the rule "signal date = first Wayback capture, else the start date as an estimate; a hit only if that date is before the tender":
  - Nine have a first capture after the tender: Leeds flow cytometer, Lancaster accelerator mass spectrometer, King's College London calorimeter, UEA Raman microscope, UKAEA focused ion beam, Bristol plasma focused ion beam, Manchester chemical ionisation mass spectrometer, Warwick imaging flow cytometer, Bristol electron microscope.
  - Two have the tender on or before the start date: Warwick NMR probe (same day), Newcastle (48 days before).
- Both hits use the start date as an estimate; for both, no capture was found but one or more of the Wayback lookups failed.
- Each miss is a university that does publish on Contracts Finder, with no instrument notice in 455 days (titles read by hand).
- `pairs-uk.csv` has the 2 hit rows.

### The two PROVEN pipeline cards

uk-pipeline-notices-all and uk-pipeline-notices-medlab would not change, and We did not re-run them.
- Their rule predicts a UK4 tender notice with the same procurement identifier.
- The existing `uk-fts-notices.jsonl` holds 25,803 of the 26,016 procurements with a UK4 notice in our full list. Of the 213 extra, 60 are newer than that file.
- None of the 213 identifiers belongs to any of the 8,526 pipeline events (or the 484 medlab events). Hits stay 739 of 5,210 and 57 of 324.
- The 3,948 competition notices still published under the old regulations after 24 Feb 2025 are not UK4 and carry no pipeline identifier.

### Not done, and how to continue

- **30 hits:** not reachable with a Wayback-dated grant page. Find a dated earlier trace (EPSRC strategic equipment and core equipment award lists, BBSRC ALERT outcome pages, MRC equipment call results, university press releases). Then re-run `uk/scripts/build_bundles.py` with the pairs in `uk/bundles_plan.json`, changing `sigdate()`.
- **Find a Tender tenders in bundles:** the merged-list candidates are in `uk/hits_cffts_late0.json` (for example University of Ulster atomic force microscope, notice 007776-2021, 154 days after the EP/V034359/1 start).
- **Missing 2026 notice numbers:** 1,700 were not returned by the API. Open a sample on the site to see whether they are withdrawn.
- **Grant references quoted in notices:** a regex over the two full lists would give identifier-joined grant-to-tender pairs (see IDEAS.md).

## Taiwan: public review of tender documents → tender call with the same case number

**Old card: PARTIAL (82%, 102 of 125, matched tenders only). New card: PARTIAL (91%, 114 of 125); the only failing check left is lead time (median 17 days, need 30).**

- Signal id: `tw-public-review-of-tender-documents` (copy in `lab/signals/w4/`, rule unchanged: identifier join on the case number, window 90 days).
- Where public: the government procurement portal web.pcc.gov.tw (free). The portal has no bulk download; we used the g0v mirror day lists (pcc-api.openfun.app, 1,427 days saved by lane w4-exhaust) and the portal's own search by buyer (`https://web.pcc.gov.tw/prkms/tender/common/basic/readTenderBasic`, 584 of 584 searches complete).
- New tender list: `lab/corpus_extra/tw-pcc-tenders-full.jsonl`, 1,137,880 rows, 1 Jan 2023 to 27 Nov 2026 (971,865 calls, 67,732 call corrections, 98,283 public-review and information-request notices). Complete for the signal's 72 buyers plus the CPC parent company (mirror joined with the official search: 10,725 official rows were missing in the mirror). For other buyers it is the mirror alone, which lacks 13 weekdays and all small e-quotation calls. Cross-check: 244,040 of 254,765 official notices of the signal buyers (95.8%) are in the mirror with the same buyer, case number and day.
- Two more files: `tw-pcc-awards-full.jsonl` (1,100,530 award and failed-award notices, mirror only) and `tw-pcc-tenders-signal-buyers-2023-2026.jsonl` (254,765 rows, official search only).

| | old card | new card |
|---|---|---|
| Hit rate at 90 days | 82% (102 of 125) | 91% (114 of 125), interval 85% to 95% |
| Case number already in a call on or before the review (leak) | 12 | 0 |
| Placebo (shuffled) | 12 of 140 | 0 of 152 |
| Complete tender list | fails | passes |
| Median lead | 17.5 days | 17.0 days (middle half 12 to 31; 25% at least 30 days ahead) |
| Same buyers on random days (any call) | not computable | 91%: these buyers tender almost daily, so the organisation-level lift (1.10) says little; the join is the case number |

Knob (waiting window): 30 days 71% (108 of 153); 90 days 91% (114 of 125); 180 days 99% (95 of 96). Before the cut date 18 Mar 2026: 97% (84 of 87); after: 79% (30 of 38). All 72 organisations found in the list.

Why the old numbers were off: the official search shows a corrected call only as its correction, dated on the correction day. Of the bundles first built from the old matched file, 5 of 12 "misses" were real hits and 4 of 34 hits had overstated leads (those 9 bundles were withdrawn). 354 calls of other buyers carry an event's case number by coincidence; the new list fills the identifier only for the event's own buyer.

Worked cases:
1. Saw: 1 Aug 2025, Ministry of National Defense (國防部), public review of "生化檢驗全自動軌道系統租賃" (lease of an automated biochemistry track system), case HJ14023L212. https://web.pcc.gov.tw/prkms/urlSelector/common/tpRead?pk=NzAwMTA4MzA= . Predicted: the call with that case number within 90 days. Happened: 17 Sep 2025, 47 days later. https://web.pcc.gov.tw/prkms/urlSelector/common/tpam?pk=NzA5NjYxMzU=
2. Saw: 16 Jan 2023, Taichung Veterans General Hospital (臺中榮民總醫院), review of "生化免疫分析儀試劑6年期單價開口契約" (six-year reagent contract for biochemistry and immunoassay analysers). https://web.pcc.gov.tw/prkms/urlSelector/common/tpRead?pk=NzAwMDI5MTE= . Happened: 23 Feb 2023, 38 days later. https://web.pcc.gov.tw/prkms/urlSelector/common/tpam?pk=NzAyMTMwMjg=

What a supplier does: a public review means the call follows in about two and a half weeks with the same case number. Read the draft documents and comment on the specification during the review. What to tune: the waiting window. Who else sees it: everyone; the register is public. The 7 misses: the case number appears in no call from any buyer.
Evidence: 30 hits and 7 misses, all valid (`/bulk3/runs/prompthack-viran/evidence/tw-public-review-of-tender-documents/`). The tender side of a bundle is the portal's own search-result row, because the notice page sits behind a captcha.

## Japan: hospital budget device clauses and national pre-tender notices

- `jp-hospital-budget-device-clauses`: **old card PARTIAL (58%, 14 of 24, lead 118 days, no random-day baseline). Re-scored as `jp-hospital-budget-device-clauses-kkj-chiba`: PARTIAL.** Only one buyer has a complete open tender list: Chiba City. 9 signals scoreable, 8 came true (89%), baseline 1.5% on random days, lift 13.4 (1.2 to 148), median lead 51.5 days. It fails only on "enough signals" (9, need 30) and on what follows from that.
- Tender list: the Public Demand Information Portal (KKJ) API, https://www.kkj.go.jp/api/ , no key, 840 queries. `jp-kkj-chiba-city-2024-2026.jsonl`: 1,853 rows, complete for Chiba City (58 of 58 notices of the JETRO 2026 list are in it). `jp-kkj-hospital-budget-buyers-2024-2026.jsonl`: 6,732 rows, NOT complete (14 of 24 buyers; Sendai 5 of 37, Saitama 7 of 102, Kumamoto 33 of 82, Gunma 26 of 56, nothing for ten buyers).
- Worked case: Chiba City's hospital budget bill for fiscal 2026 (https://www.city.chiba.jp/zaiseikyoku/zaisei/zaisei/documents/r8yosansho_byouin.pdf ; date estimated, scored from 20 Mar 2026) names "ロボット手術支援装置" (surgical robot). The tender "内視鏡手術支援ロボット" followed on 27 Aug 2026, 160 days later: https://www.kkj.go.jp/d/?D=Y2hpYmEvY2hpYmFfY2l0eS8yMDI2LzIwMjYwODI3XzAzMzAyCg==&L=ja
- What a supplier does: in Chiba the February budget bill names the devices tendered from April to August. Check per city whether KKJ carries its notices before trusting a silence.
- `jp-national-pre-tender-notices`: **not re-scored; stays PARTIAL (90%, 91 of 101, lead 76 days, no baseline).** The JETRO register cannot be read before 5 Jan 2026 (older pages answer 403 and there is no archive copy of the register), so no longer list can be built from open sources. Evidence written anyway: 35 hits and 9 misses, all valid.

## Vietnam: contractor selection plans (not done)

`vn-contractor-selection-plans-medical-equipment` stays PARTIAL (78%, 69 of 89, median lead 5 days). No complete notice list was built: the list of lane w4pw (`w4pw-vn-notices.jsonl`) covers only 4 of the 89 plan numbers. A complete list would not change the verdict: the median lead of 5 days fails the 30-day test on its own. To continue: `/bulk2/runs/prompthack-viran/work/w4-plans-world/asia/scripts/vn_fetch.py`.

## World Bank, Colombia, Norway, Australia

**World Bank medical plan lines: PARTIAL before and after (5.8%, 21 of 360, lift 1.64). A new all-sector rule on Pending open-market lines is PROVEN on the bench and shown as PARTIAL after a hand read (19%, 996 of 5,236: the Bank posts many notices after the call has closed). The fixed rule, which counts a notice only if it had 7 days left when posted, is PROVEN: 16% (746 of 4,663), median lead 76 days, 66 of 72 hits read by hand pass every check; the status filter was chosen after reading the first card, so it is a tuning step. Colombia: DEAD before and after.**

### World Bank

#### Tender list: `wb-procurement-notices-all.jsonl`
- **Where:** https://projects.worldbank.org/en/projects-operations/procurement . API without key: https://search.worldbank.org/api/v2/procnotices .
- **Licence:** we found no licence line on the API itself. The Bank's general terms for open datasets are CC BY 4.0.
- **Reproduce:** `python3 -I scripts/wb_fetch.py raw_wb 2015 2026`, then `scripts/wb_build.py`. Only the date filter `submission_strdate` / `submission_enddate` works. Paging fails past row 100,000, so the script asks month by month.
- **Rows:** 398,912 notices, 1 Jan 2015 to 27 Nov 2026. 322,565 are from 2021 on. we added 2015 to 2020 because the leakage check needs earlier calls.
- **Complete for:** every notice the API returns. Monthly counts add up to the API's own total.
- **By type:** contract award 306,519; expressions of interest 50,865; invitation for bids 38,986; general procurement notice 2,100; prequalification 442.
- **By group:** consulting 158,353; goods 117,912; works 85,048; non-consulting 28,451.
- **Kinds:** bids, expressions of interest and prequalification are competition. General procurement notice is planning. Award is result.
- **Identifiers:** `procedure_id` is project id + ":" + bid reference. `ids` holds the bid reference (no spaces, upper case) and `STEP-<activity number>-<group>`.
- **Two files:** the main file carries ids only on the 13,351 rows our events can match, to keep the bench fast. `wb-procurement-notices-all-fullids.jsonl` has reference, STEP token and project id on every row.
- **Personal data:** contact person, e-mail and phone are not copied. Six e-mail addresses inside titles were removed after the benches ran.

#### Old card re-scored: `wb-procurement-plan-lines-medical`

| | old | new |
|---|---|---|
| Verdict | PARTIAL | PARTIAL |
| Call within 540 days | 5.8% (21 of 360) | 5.8% (21 of 360), interval 3.9 to 8.8% |
| Baseline | 32% | 35% |
| Lift | 1.65 | 1.64 (1.39 to 1.93) |
| Median lead | 70 days | 70 days |
| Code already in a call before the signal | fail | fail: 18 of 48 |
| Not ahead | fail | fail: 38% |

- Knob (window): 365 days 5.4% (27 of 499); 540 days 5.8%; 730 days 2.5% (3 of 119).
- What changed: 195 codes are now seen in some notice, 147 of them only in awards.
- Why the rate is low: most lines are bought by national or limited methods, and those calls are not on the Bank's list. Across all sectors an award notice followed for 6,465 of 25,964 lines (25%).
- "Medical" in the old signal is a keyword match. Six of the 29 hit cases are not medical by their text (example: life-saving appliances for ferries). The pairs file marks them "no".

#### New signal files (same parser, same two plan cohorts: Oct to Dec 2024 and Apr to Jun 2025)

| Signal | Verdict | Hit rate | Lift | Median lead | Leakage |
|---|---|---|---|---|---|
| `…-all-sectors` (exact reference) | PARTIAL | 5.5% (1,065 of 19,507) | 2.27 (2.22 to 2.32) | 89 d | 797 of 2,293 codes already in a call; 35% not ahead |
| `…-all-sectors-open-market` (STEP number; Pending or Under Review) | PARTIAL | 19% (1,077 of 5,539) | 2.82 (2.71 to 2.94) | 86 d | 310 of 1,805 codes; 17% not ahead |
| `…-open-market-pending` (Pending only) | PROVEN on the bench; shown as PARTIAL (our caveat) | 19% (996 of 5,236), interval 18 to 20% | 2.83 (2.71 to 2.96); matched projects 3.04 | 92 d (middle half 40 to 204; 79% at least 30 d) | 129 of 1,512 codes; 8.3% not ahead |
| `…-open-market-pending-unannounced` (no notice with that number yet) | PROVEN on the bench; shown as PARTIAL (our caveat) | 19% (991 of 5,123) | 2.89 (2.77 to 3.02) | 92 d | 0 by construction |

- **Rule of the PROVEN card:** if a plan lists a line as Pending Implementation with an open market approach, expect a World Bank notice with the same STEP activity number within 540 days.
- **Why the number, not the full reference:** the PDF often cuts the method suffix at a line end. The 5 to 7 digit number survives.
- **Why "Under Review" is dropped:** 233 of 701 Under Review lines already had a notice before the plan date. Of Pending lines, 259 of 15,194 (1.7%).
- **Knob (market approach) for the PROVEN card:** open international only 26% (310 of 1,213), lift 3.01. Balanced 19%. Adding limited and "not stated" 9.0% (1,002 of 11,139), lift 2.38.
- **Cut date 4 Apr 2025:** before 19% (695 of 3,685), after 19% (301 of 1,551).
- **Honest limit:** both PROVEN files are tuning steps made after reading the first open-market card. The first card is kept.

#### Hand read of the Pending card (22:40 UTC; table in work file `wbcheck/wb_handread.csv`)

- **Verdict we show: PARTIAL.** Caveat files are written for both PROVEN files. The cards themselves are not changed.
- **The join holds.** We rebuilt the hits from the files: 996 of 5,236, same as the card. 20 hits drawn at random and read against the live notice: 20 are the same purchase, 0 wrong. In 996 of 996 hits the notice is in the same project as the plan.
- **The tender dates do not hold.** The Bank's notice date is the day the Bank posted the notice, not the day of the call. 5 of the 20 were posted after the call had closed. In 3 of the 20 the call was out before our signal date (two had closed 1 to 2 years earlier and were still listed as Pending). The card's own check for this stands at 8.3% with posting dates (limit 10%); with 3 of 20 in a sample it would likely fail.
- **Size of the problem over all hits:** we fetched the deadline of the first notice for all 996 hits. In 142 (14%) the deadline is on or before the posting day (57 of 373 invitations for bids, 85 of 621 requests for expressions of interest). Without them: 854 of 5,236 (16.3%), median lead 79.5 days. That still clears 10% and 30 days, but it is our count, not a bench run.
- **Double count:** the 996 hit lines are 938 activity numbers. 57 numbers are a hit in both plan cohorts.
- **Signal dates:** the plan's disclosure date in the Bank's documents API equals our signal date in 20 of 20. But 7 of the 20 lines were already in an earlier plan in our list (5 to 239 days earlier), so our leads are not first-sighting leads; a supplier could have seen those lines earlier.
- **What fixes it:** drop notices that were closed or nearly closed when posted; date each line by the first plan that holds it; count one hit per activity number. Done in the next block.
- **Bundles:** 30 of 30 hit bundles are the same purchase. W4CO-WBP-0025 was removed (call published 21 Sep 2023, plan 29 Jun 2025) and W4CO-WBP-0015 too (real lead 1 day). W4CO-WBP-0004 and 0030 now carry the call date from the notice text (leads 24 and 238 days, not 102 and 308). 28 hits and 10 misses remain. 8 of the 28 have a plan date after 5 Jun 2025: their window is still open, so they are true hits of the rule but not among the 996.

#### Fixed rule: only notices still open a week when posted (bench run 22:47 UTC)

Signal id of the main card: `wb-procurement-plan-lines-all-sectors-open-market-pending-notice-open-a-week-when-posted-one-per-activity-number`.

- **Verdict: PROVEN.** It passes every fixed threshold, and the hand read holds (66 of 72 hits pass every check).
- **Where the signal is public:** World Bank Documents and Reports, procurement plans (STEP export), free: https://documents.worldbank.org . Tender side: the Bank's notice list.
- **Rule in one sentence:** if a plan lists a line as Pending Implementation with an open market approach, expect a World Bank call with the same activity number within 540 days, counting only calls that had at least 7 days left on the day the Bank posted them.
- **What changed against the caveated card:** (1) the tender list is a copy in which a competition notice with fewer than 7 days between posting and deadline has kind "posted-late" (17,097 of 90,293 competition notices; no row removed); (2) one event per activity number, dated by the earliest plan in our list that holds it (15,194 lines become 12,654).
- **Numbers:** 746 hits of 4,663 lines (16.0%, interval 15.0 to 17.1%). Median lead 76 days (middle half 35 to 176; 76% at least 30 days; 62 hits within 7 days). Of 1,102 lines whose number is in any call, 92 were in one on or before the plan date (8.3%, limit 10%); 8.1% have their only call on or before the plan (limit 10%). Cut date 20 Dec 2024: before 16% (511 of 3,281), after 17% (235 of 1,382).
- **Baseline:** this is an identifier join, so the bench does not judge it on random days. The printed organisation-level lift (2.83) is not evidence: the same projects had some call in 80% of the windows before the signal.
- **Knob 1, how open the notice must be when posted (three bench cards):**

| Setting | Card | Hits | Median lead |
|---|---|---|---|
| any notice (old card, caveated) | `…-open-market-pending` | 996 of 5,236 (19%) | 92 d |
| deadline at least 1 day after posting | `…-pending-notice-open-when-posted` | 856 of 5,236 (16.4%) | 80 d |
| at least 7 days | `…-pending-notice-open-a-week-when-posted` | 788 of 5,236 (15.0%) | 78 d |
| at least 7 days, one per activity number | `…-one-per-activity-number` | 746 of 4,663 (16.0%) | 76 d |

- **Knob 2, market approach (from the main card):** open international only 271 of 1,105 (25%); open international and national 746 of 4,663 (16%); adding limited and "not stated" 752 of 9,879 (7.6%).
- **Breakdown (our count equals the bench: 746 of 4,663):** consulting 485 of 2,669 (18%), median lead 69 days; goods 204 of 1,435 (14%), 98 days; works 24 of 196 (12%), 139 days; non-consulting 33 of 363 (9.1%), 84 days. Open international 271 of 1,105 (25%); open national 475 of 3,558 (13%). Medical or laboratory lines by keyword: 49 of 363 (13.5%), median lead 56 days. The lines of the old medical card that are Pending with an open market approach: 15 of 142 (10.6%, interval 6.5 to 16.7%) against 21 of 360 (5.8%) on the old card; too few for a card of their own (our count, not a bench run). Open international medical lines: 1 of 35. By method: Request for Bids 181 of 1,172 (15%), 110 days; individual consultant 218 of 889 (25%), 57.5 days; Request for Quotations 53 of 621 (8.5%).
- **First call found:** request for expressions of interest 484; invitation for bids 260; prequalification 2.
- **Hand read: 66 of 72 hits pass every check (92%).** Three sets, no overlap: 12 hits of the first sample of 20 that are still hits here; 12 more drawn at random; 48 read by the bundle helper in a random order spread over sectors. Each was read against the live notice text.
  - Same purchase: 68 of 72. 1 number was reused for another job (Mozambique). 2 are not provable (object reworded; another reference number in the notice body). 1 notice has an empty body.
  - Call after the plan date: 69 of 72. 1 call was issued on the plan day (Burundi). 2 print no date at all. Where the text prints a call date (24 notices) it is after the plan date in 23.
  - No notice read had closed before the Bank posted it. That was the fault of the first card (5 of 20).
  - If 66 of 72 held for all hits, about 684 of the 746 would be sound: 14.7% of 4,663. That is an estimate from a sample.
  - The Bank still posts some days after the call: in 7 of the 30 hit bundles the printed call date is 1 to 56 days before the posting day. Those 7 bundles and pairs carry the call date, so their leads are the real ones.
  - Activity numbers are not fully stable: 1 number reused; 1 purchase got a new number (a miss under the old one, a hit under the new one).
- **What is left out:** 181 lines got only a "posted-late" notice in their window. The purchase happened; the Bank's page was no use for bidding. A supplier must watch the borrower's own portal for those.
- **Honest limits:** the status filter and the deadline filter were both chosen after reading earlier cards on the same two plan cohorts, so this is a tuned rule; the out-of-time split above is the only untouched check. Plans before Oct 2024 are not in our list, so some lines were public earlier than our signal date (7 of 20 in the first sample): the true lead is then longer, not shorter.

Worked cases (in the bundles, read by hand; pages returned 200 today):
1. **Madagascar, smartphones with SIM cards and solar chargers for local chiefs** (W4CO-WBQ-0008). Plan 17 Dec 2024, line MG-MEH-PAGOSE-448865-GO-RFB, page 7: https://documents.worldbank.org/curated/en/099121724103532211 . Call issued and posted 10 Sep 2025, bids due 3 Nov 2025: https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00377823 . Lead 267 days.
2. **Ethiopia, electric and hybrid vehicles** (W4CO-WBQ-0022). Plan 29 Apr 2025, line ET-MOLS-490201-GO-RFB, page 3: https://documents.worldbank.org/curated/en/099042925105514880 . Call issued 11 Dec 2025 (posted 14 Dec), bids due 2 Feb 2026: https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00414418 . Lead 226 days.
3. **Mozambique, laboratory equipment for a university faculty** (W4CO-WBQ-0026, the one medical or laboratory equipment line in the bundles). Plan 24 Apr 2025, line MZ-UEM-FA-474115-GO-RFB, page 6: https://documents.worldbank.org/curated/en/099042425055511215 . Call dated 11 Jun 2025, bids due 18 Jun 2025: https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00354621 . Lead 48 days, and only 7 days to answer.
- Also read, not in the bundles: Lebanon health ministry, laboratory and sterilisation equipment, plan 2 Jun 2025 ( https://documents.worldbank.org/curated/en/099060225060531333 ), call 26 Jun 2025, bids due 30 Jul 2025 ( https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00366025 ), lead 24 days.
- **Bundles:** 30 hits (W4CO-WBQ-0001 to 0030) and 10 misses (5001 to 5010), all 40 valid. Hits were taken in a random order spread over sectors, not by lead; 2 of the first 32 candidates were rejected (Burundi, Mozambique above). 21 countries; 18 consulting, 8 goods, 2 works, 2 non-consulting. Median lead of the 30: 95.5 days. The 10 misses have no notice of any kind under their number.
- **Small jobs:** 7 of the 30 bundles are calls for one individual consultant.

- **What a supplier does:** read each new plan on the day the Bank discloses it. Keep Pending lines with an open market approach in its field. Prepare references, local partner and registration for those, and watch the Bank's notice list and the borrower's portal for the activity number. About 1 line in 6 becomes a call it can still answer on the Bank's list, half of them more than 76 days later.
- **What to tune:** market approach (international only gives 1 in 4) and method (individual consultants 25%, quotations 8.5%).
- **Who else sees it:** anyone who reads the plans. They are long PDF tables, one per project, with no alert by line; the notice list has alerts. So the plan line is public but little read.

#### By sector, group and method (first Pending card, before the fix; our count equals the bench: 996 of 5,236)

| Sector | Hit rate | Median lead |
|---|---|---|
| Medical and lab | 15.1% (55 of 365) | 73 d |
| IT | 17.6% (123 of 699) | 97 d |
| Construction | 14.7% (62 of 422) | 135 d |
| Transport | 19.6% (69 of 352) | 123 d |
| Energy | 21.6% (27 of 125) | 93 d |
| Other | 20.2% (660 of 3,273) | 84 d |

- By group: consulting 21.0% (622 of 2,962); goods 17.3% (285 of 1,645); works 17.5% (39 of 223); non-consulting 12.3% (50 of 406).
- By method: individual consultant 29.4%; Request for Bids 19.4% (260 of 1,337); QCBS 17.6%; CQS 12.5%; Request for Quotations 12.0%.
- Limited lines (outside this rule): 1 of 4,153 reached the notice list.

#### Worked cases (in the bundles; public pages returned 200 today)
1. **Gambia, 50 power tillers.** Plan 21 Oct 2024, line GM-CPCU-454602-GO-RFB, page 4: https://documents.worldbank.org/curated/en/099102124092037663 . Notice 6 May 2025: https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00355924 . Lead 197 days.
2. **Kiribati, airport fire vehicles.** Plan 30 Jun 2025, line KI-MICT-457740-GO-RFB, page 6: https://documents.worldbank.org/curated/en/099063025072532789 . Notice 1 Mar 2026: https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00429717 . Lead 244 days.
3. **Liberia, essential medicines for the health ministry.** Plan 26 Jun 2025, line LR-MOHSW-495532-GO-RFB, page 10: https://documents.worldbank.org/curated/en/099062525220026810 . Notice 19 Dec 2025: https://projects.worldbank.org/en/projects-operations/procurement-detail/OP00416323 . Lead 176 days.

#### What a supplier would do
- Read each new plan on the day it is published. Keep lines that are Pending, open market, in the supplier's field.
- Check that no notice carries the activity number yet. Then read the deadline in the notice text, not the posting date: 14% of first notices were posted on or after their deadline.
- Open international lines: one in four reaches the Bank's list, typically one to seven months later. Use the time to find a local agent and prepare the Bank's bid documents.
- Open national lines: ask the project unit named in the plan where the call will be published.
- Ignore Limited and Direct lines.

#### What to tune, and who else sees it
- Tune market approach, method, status and window. A 365-day window catches most hits.
- Stronger still: date each line by the first plan version that holds it. Lane w4df did this for goods and works.
- The plans and notices are public to everyone. we did not check whether paid tender services parse plan lines.

### Colombia

#### Tender list
- **Where:** https://www.datos.gov.co/resource/p6dx-8zbt.json (Socrata, no key). Licence CC BY-SA 4.0, stated on the dataset.
- **Scope decision:** the dataset from 1 Jan 2025 is about 3.5 million rows, over the limit in our task. we kept the competitive modalities.
- **File A,** `co-secop2-processes-2025-2026.jsonl`: 325,183 processes, 1 Jan 2025 to 26 Nov 2026, every buyer and sector. Everything except "Contratación directa" and "Contratación régimen especial". Competition 264,707; requests for information 60,014 (kind consultation); other 462.
- **File B,** `…-competitive-plus-medlab.jsonl`: file A plus 66,607 direct and special-regime rows with medical or lab codes from the old list. 391,790 rows. The re-scored signal uses this one.
- **Reproduce:** `scripts/co_fetch.py`, `co_build.py`, `co_union.py`.
- **Fields:** `nit` (buyer tax number), `modality`, `unspsc`; the url holds `noticeUID`. `ids` are the linked plan line ids of our signal only. 1,193 of 1,247 linked lines are found.

#### Old card re-scored: `co-annual-purchase-plan-equipment-2026`

| | old | new |
|---|---|---|
| Verdict | DEAD | DEAD |
| Process followed | 30% (20 of 66) | 36% (31 of 85), interval 27 to 47% |
| Lift | 1.33 over 74% | 1.28 (1.13 to 1.45) over 77% |
| Tender on or before the signal | 84% | 85% (1,009 of 1,190) |
| Codes already in a call | 1,008 of 1,128 | 1,070 of 1,190 |
| Median lead | 44 d | 46 d |
| Buyers found | 674 of 702 | 690 of 702 |

- Knob (smallest line value): EUR 220,000 gives 41% (14 of 34); EUR 66,000 gives 36%; no minimum gives 27% (47 of 177).
- Cut date 29 Jan 2026: before 30% (20 of 66), after 58% (11 of 19).
- Why nothing changes: the signal date is the date of the latest plan version. Bodies re-publish the plan after opening the process. A bigger tender list cannot repair that.
- The repair is in the signal: date each line by the first plan version. Lane w4pw built that (`w4pw-co-paa-line-link*`).
- No bundles were built for this card.

### Norway: `no-doffin-notices.jsonl`
- **Where:** https://doffin.no . Public web API, no key. we found no licence line on the API.
- **Reproduce:** `scripts/no_fetch.py` (one search per day; no day reaches the 1,000-hit cap), `fly_no/no_detail.py` (one detail call per notice, run on Fly), `scripts/no_build.py`.
- **Rows:** 64,946 notices, 2 Jan 2023 to 28 Nov 2026, every notice type.
- **Kinds:** competition 40,854; result 12,932; planning 6,162; other 3,347 (cancelled or changed, labelled in the text); direct award 1,651.
- **TED flag:** text starts with "also on TED: yes" or "national notice only (not sent to TED)". Field `on_ted` holds the same. 19,579 rows are national only, 15,292 of them competitions. `ted_id` is on 26,418 rows.
- **Other fields:** `ids` = Doffin notice id; `buyer_org_no`; `procedure_id`; full CPV codes on 64,891 rows.
- 262 e-mail addresses inside descriptions were removed.

### Australia
- **Where:** https://www.tenders.gov.au . Licence CC BY 3.0 AU.
- **`au-austender-contracts-2023-2026.jsonl`:** 229,636 contract notices, 2 Jan 2023 to 27 Nov 2026, from https://api.tenders.gov.au/ocds/findByDates/contractPublished/ . Amendments are folded into the parent. Limited 135,576; open 93,884; selective 176. `ids` = CN ID.
- **ATM and SON ids on contracts:** added for 47,440 notices only. They come from the weekly spreadsheets, which the site keeps for 79 weeks (26 May 2025 on).
- **`au-austender-atm.jsonl`:** 3,295 approaches to market, 1 Jan 2023 to 27 Nov 2026. `ids` = ATM ID, date = publish day, url = the notice page. Crawled day by day from the public search, because the export has no publish date.
- **ATM completeness:** the search returns 3,550 rows; 255 are the same notice under a second day. Not confirmed against a second source. 1,173 of the 4,695 distinct ATM ids named on contracts are in the list; we did not check why the rest are missing (older ATMs and panel references are the likely reason).
- **`au-austender-planned-procurements-2025-2026.jsonl`:** 952 planned procurements from the weekly exports. Kind planning, `ids` = agency reference, date = earliest "Last Updated" seen, text holds the estimated quarter and status. Not complete before May 2025. Contact fields are not copied.

### Other lanes and their join identifiers
- **w4df plan-line files** (`w4df-wbplan-goods-rfb*`, `-medlab-goods-rfb`, `-works-rfb*`): join on the full bid reference, against their own `w4df-wb-*-notices.jsonl`. Our fullids file carries the same token on every row. Our main file carries it only where our events match.
- **w4df project-level files** (`wb-gpn-first-bid`, `wb-pipeline-entry-*`, `wb-appraisal-*`, `wb-*-consultant-works`): join on project id, or on buyer "World Bank project Pxxxxxx (Country)". Our buyer field uses the same wording. The fullids file has the project id in `ids`.
- **w4pw Colombia** (`w4pw-co-paa-line-link*`, `w4pw-co-paa-org-unspsc*`): join on plan line id, or buyer plus UNSPSC family. Our list has buyer tax number and UNSPSC on every row. It does not carry their plan line ids and leaves out special-regime processes, which their rule counts. Their own list is the right one for them.
- **Norway budget lines** (`no-framsikt-budget-lines-*`): join on buyer name. Our list has the Doffin buyer names plus the organisation number.
- **Norway advisory notices** (`w4-exhaust-portal-no-doffin-*`): join on organisation number and 3-digit CPV group. Our list now has both.
- **Australia:** no signal file or proof file of this wave names AusTender (checked 19:16 UTC).

## Canada (federal): CanadaBuys complete notice list

No card joins on it yet; the list is built so the next rule has a baseline from day one.

- File: `lab/corpus_extra/ca-canadabuys-tender-notices-full.jsonl`, 239,024 rows, one per notice reference number, 2012 to 27 Nov 2026. Calls for tenders 92,728; advance contract award notices and directed contracts 6,262; requests for information 3,955; award notices 136,079.
- Source: four open CSV files of the federal portal (tender notices from Aug 2022, the 2012 to 2022 archive of the old Buyandsell portal, and the two award files), Open Government Licence - Canada. No row was skipped. The file named "2009-2022" in fact starts in early 2012.
- What "complete" covers: federal departments, agencies and Crown corporations (839 buyer names). It does not cover provinces, cities, hospitals or universities.
- Why it does not rescue the dead Québec card: the foundation's money goes to universities and research hospitals, and they do not tender on CanadaBuys. Outside Québec they use MERX, Bonfire and bids&tenders, which have no open bulk data.
- First candidates for a rule on this list: the Defence Capabilities Blueprint (dated project list with expected request-for-proposal years), federal Departmental Plans, Laboratories Canada; and inside the list itself a request for information followed by the call with the same solicitation number root.
- Reproduce: `work/w4-corpora/extras/job_cb/run.py` on a Fly machine (3 minutes), then `extras/scripts/cb_merge.py`.

## Japan: Chiba City hospital budget bill, read by hand against the complete city list

Card `jp-hospital-budget-device-clauses-kkj-chiba` stays PARTIAL (9 scoreable rows, 30 needed). A second card with the proven public dates, both bills and the repaired kitchen pattern (`jp-hospital-budget-device-clauses-kkj-chiba-public-dates`) is PARTIAL too: 16 of 18 (89%), random days 24%, lift 3.38 (1.54 to 7.42), median lead 71 days; it fails only on the number of signals. A helper read all 18 device rows of the two bills (fiscal 2025 and 2026) against the complete list of 1,853 city notices. This is a hand count, not a bench number.

- 14 of 18 budget rows were followed by a tender notice that names the same device (78%). Median 85 days after the bill was public (43 to 261). 2 more rows had a looser match. 2 had nothing (three general X-ray systems; a surgical video recording system).
- The public date is now proven, not estimated: fiscal 2026 bill public 18 Feb 2026 (budget page stamp; archived copy of the page from 26 Feb 2026), first tender 18 Mar 2026. Fiscal 2025 bill public 26 Feb 2025, first tender 10 Apr 2025.
- Where the hand count differs from the card: (1) the card's one miss (information system terminals) has a notice 28 days after the bill, 2 days before the bench started counting, because the bench scores estimated dates 30 days late. (2) The card's hit for the physiological examination system was a notice for the other city hospital; the right tender came on 6 Nov 2026, 261 days after the bill. (3) The card's hit for patient monitors is a service contract to move existing monitors, not a purchase. (4) The kitchen equipment row of fiscal 2025 has a real tender 43 days later that the bench missed: the pattern in the signal file does not match.
- Big devices of the fiscal 2025 bill, all for the new Makuhari Kaihin hospital: linear accelerator 43 days, hybrid operating room angiography 48 days, MRI 85 days, two CT systems 155 days (the notice says "two sets", as the bill does), cardiac angiography 155 days, SPECT-CT 197 days.
- Worked case. Saw: 18 Feb 2026, Chiba City hospital budget bill, article 12, row "robotic surgery support system". Predicted: a tender for a surgical robot by the city hospital bureau within the fiscal year. Happened: 27 Aug 2026, notice for an endoscopic surgery support robot, 190 days later. https://www.city.chiba.jp/zaiseikyoku/zaisei/zaisei/documents/r8yosansho_byouin.pdf → https://www.kkj.go.jp/d/?D=Y2hpYmEvY2hpYmFfY2l0eS8yMDI2LzIwMjYwODI3XzAzMzAyCg==&L=ja
- Caveat: one city, one new hospital building. The bill lists what the new building needs, which is why it converts so well.
- What a supplier does: read article 12 of the hospital budget bill each February. It names device and hospital 6 to 37 weeks before the notice; the notice then leaves about 6 weeks to bid.
- Bundles: 18 (16 hits, 2 misses) under `evidence/jp-hospital-budget-device-clauses-kkj-chiba/`, all valid. 14 pairs in the pairs file.

## United Kingdom: do notices quote the grant reference? (a count, no card)

We searched every text field of about 1.05 million raw notices (Contracts Finder 2016 to 2026, Find a Tender 2021 to 28 Nov 2026) for research council grant references and looked each one up in Gateway to Research.

- 25 notices quote a grant reference. They are 15 purchases by 9 buyers under 14 grants. Universities almost never print the reference, so an exact identifier join cannot carry the UK card.
- Only 1 of the 14 grants is an equipment grant in the card's signal list. The other 13 are programme grants, fellowships and project grants that pay for one instrument. Grants of every kind lead to instrument tenders; the card's grant category filter misses them.
- Of the 8 purchases with a call a supplier could still bid on: 7 came after the grant start, median 335 days; 3 of 8 inside the card's 365 days. Too few for a rate.
- The funding start date is not a safe signal date. Newcastle University published its call 48 days before the start date of its grant. For that reason the two UK pairs whose signal date was the funding start date were taken out of the pairs file (cases W4CO-UK-0003 and W4CO-UK-0011; their bundles stay, marked as estimated dates).
- One clean exact pair with a dated public signal. Saw: 23 Oct 2021, Gateway to Research page of grant EP/W006413/1, University of Nottingham, structure determination and imaging of molecular materials (archived copy of that day). Happened: 4 Mar 2022, Find a Tender call "1717- Electron Cameras" that quotes EP/W006413/1, 132 days later. https://web.archive.org/web/20211023045856/https://gtr.ukri.org/projects?ref=EP%2FW006413%2F1 → https://www.find-tender.service.gov.uk/Notice/006038-2022
- Table: `work/w4-corpora/extras/uk_grant_ref_notices.csv` (26 rows).

## Norway: Doffin planning notices and cancelled competitions (new rules on the complete list)

List used: hackathon/lab/corpus_extra/no-doffin-notices.jsonl. 64,946 notices, 2 Jan 2023 to 28 Nov 2026. 40,854 of them are competition notices.
All bench numbers come from lab/bench.py run off the box (2 calls, the 2 we were allowed). Numbers marked "own count" are ours, on the Doffin list alone.
No corpus file was added or changed. No CORPORA line is needed.

### Short answer

These are new rules, not re-scored old cards. All five use the complete Doffin list this lane built. Cards A to D are one finding at four settings; lane w4-exhaust has cards of the same family (see "Overlap").

| # | Signal id | Verdict | Signals (closed) | Hits | Random days | Lift (95% interval) | Median lead |
|---|---|---|---|---|---|---|---|
| A | no-doffin-planning-notice-title-three-object-words | PROVEN | 2,690 (1,903) | 44%: 832 of 1,903 | 6.7% | 6.55 (5.49 to 7.80) | 92 days |
| B | no-doffin-planning-notice-medical-lab-title-three-object-words | PROVEN | 623 (443) | 54%: 238 of 443 | 7.9% | 6.70 (4.83 to 9.28) | 104 days |
| C | no-doffin-planning-notice-title-three-words | PROVEN | 3,906 (2,749) | 23%: 623 of 2,749 | 2.6% | 8.68 (6.84 to 11.02) | 90 days |
| D | no-doffin-planning-notice-medical-lab-title-three-words | PROVEN | 929 (667) | 25%: 164 of 667 | 2.8% | 8.49 (5.37 to 13.42) | 121.5 days |
| E | no-doffin-cancelled-competition-relaunch-title-three-words | PARTIAL, fails lead time only | 1,828 (1,344) | 44%: 589 of 1,344 | 9.8% | 4.46 (3.75 to 5.30) | 26 days (need 30) |

- A and C are the same rule (task rule 1). B and D are the same rule (task rule 3). E is task rule 2.
- C and D are the first version. A and B are the tuned version: the words that name the kind of notice ("markedsdialog", "veiledende" and 8 more) no longer count as title words.
- The tuned version finds more purchases with fewer signals: 832 hits from 1,903 signals against 623 hits from 2,749 signals.
- Use A and B as the cards. Keep C and D as the "strict word list" setting, or drop them.
- Signal files: /home/ubuntu/work/prompthack-viran/hackathon/lab/signals/w4/<id>.json. Cards: /bulk2/runs/prompthack-viran/work/w4-corpora/doffin/cards/<id>.md and .json.
- Evidence: 200 bundles (150 hits, 50 misses), 200 valid of 200. Pairs: 150 rows in /bulk2/runs/prompthack-viran/work/w4-corpora/pairs-doffin.csv.

### Which match was benched (task rule 1, order a, b, c)

- (a) An identifier of the planning notice inside the competition notice: not available. The raw harvest keeps no such field. We fetched the full public record of 120 planning pairs and 30 relaunch pairs. 0 of the 150 competition records hold the Doffin id or the eForms id of the earlier notice (108 of the 150 signals have an eForms id). 0 of the 150 timelines, on either side, list the other notice.
- (b) Same buyer and three distinctive title words: this is what all five files use. Buyer is the organisation number. The words go to the bench as one regular expression per event (event_regex_field), in the same form as us-dhs-acquisition-forecast-title-three-words.
- (c) Same buyer and same CPV to 4 digits: not needed. (b) gives 1,903 closed events.

### How the rule works, in plain words

- Take the title of the planning notice. Keep words of four characters or more that are not numbers.
- A word is distinctive when at most 1% of the competition titles carry it (at most 408 of 40,854).
- Use up to the four rarest words. Three of them must stand in the title or the first 700 characters of the description of a competition notice of the same buyer.
- The competition must come 1 to 365 days after the planning notice. A notice of the same procedure never counts.
- Tuned version (A, B): 10 words that stand in more than 2% of the planning titles (more than 116 of 5,806) are not used: markedsdialog, markedsundersøkelse, invitasjon, kunngjøring, veiledende, høring, helseforetakene, informasjon, information, request.
- Why this helps: a title such as "Veiledende kunngjøring: 2599a HAE sykdom" spent two of its four words on the notice type. The competition is titled "2599a HAE sykdom" and was missed. We saw this when we read the misses of the first version: 5 of the 10 medical misses and 2 of the 10 all-sector misses had the competition in the list with only two words in common.
- Technical check: the bench regex engine treats æ, ø, å as word breaks. So a word must start and end with a plain letter or digit. Our word count and the regex agree on 39,876 of 39,876 buyer-notice pairs (first version) and 30,392 of 30,392 (tuned). 200 of 200 sampled hits of the first version matched again in DuckDB, the bench's engine.

### Which notices are in the signal list

- The list has 6,162 planning notices. 319 announce a direct award by their own words and are left out. 37 pre-announcements carry a tender deadline and are left out (they are the call itself). 5,806 are kept: 5,725 advisory notices, 48 pre-announcements, 33 notices on a buyer profile.
- First version: 1,900 of the 5,806 have fewer than three distinctive words and are left out. 3,906 events.
- Tuned version: 3,116 of the 5,806 have fewer than three object words and are left out. 2,690 events. So the rule speaks about 46% of the planning notices (2,690 of 5,806).
- Cancellations: 3,307 notices of the type "cancelled or no contract concluded". 1,479 have fewer than three distinctive words. 1,828 events.
- Every event is in the file, hits and non-hits. The date is the publication date on Doffin.

### Card A: no-doffin-planning-notice-title-three-object-words. PROVEN

Where public: https://doffin.no/notices/<id>. The same record as JSON, no key: https://api.doffin.no/webclient/api/v2/notices-api/notices/<id>. Free to read. We found no licence line in the records.
Rule: if a Norwegian buyer publishes a planning notice on Doffin, expect a competition notice from the same buyer that carries three of the object words of the planning notice's title within 365 days.

Bench:
- Signals: 2,690 in the file. 1,903 have a closed window.
- A matching competition followed: 44% (832 of 1,903; 95% interval 42% to 46%).
- Same buyers on random days: 6.7%. Lift 6.55 (5.49 to 7.80).
- Same buyers, the 365 days just before the signal: 7.9%.
- Matched buyers without the signal: 0.0% (316 control organisations).
- Median lead 92 days. Middle half 50 to 165 days. 90% of the 832 hits are 30 days or more ahead. 7 hits are inside 7 days.
- After the cut date 2025-02-18: 45% (254 of 569). Before: 43% (578 of 1,334). Holds.
- 448 buyers, all found in the corpus.
- Tenders in scope 55,854. Caught 1,504 (2.7%). Of Viran's dataset: 931 in scope, 40 caught.

Knob (how long we wait):
- 180 days: 35% (805 of 2,319), lift 7.06.
- 365 days: 44% (832 of 1,903), lift 6.55.
- 540 days: 46% (735 of 1,585), lift 5.66.

Own count (Doffin list only, buyer by organisation number): 817 of 1,903 (42.9%). At 20 fake dates per event, each at least 365 days from the real date: 5.3% (16,535 draws). Ratio 8.1. Median lead 93 days. 741 of 817 hits are 30 days or more ahead. The bench finds 15 more hits because it also sees TED copies and matches buyers by name.
Lead bands (own count, 817 hits): under 30 days 76; 30 to 89 days 318; 90 to 179 days 262; 180 to 365 days 161.

By buyer type (own count, hits of closed, median lead):
- Health trust: 258 of 501 (51%), 102 days.
- Municipality: 232 of 580 (40%), 77.5 days.
- State body, company or other: 233 of 591 (39%), 95 days.
- County: 73 of 188 (39%), 97 days.
- University or college: 21 of 43 (49%), 79 days.

By CPV division (own count, first CPV code of the planning notice):
- 33 medical equipment and pharmaceuticals: 183 of 313 (58%), 105 days.
- 45 construction work: 88 of 214 (41%), 76.5 days.
- 48 software: 57 of 203 (28%), 99 days.
- 72 IT services: 40 of 116 (34%), 82.5 days.
- 34 transport equipment: 35 of 102 (34%), 116 days.
- 38 laboratory and precision equipment: 28 of 70 (40%), 78.5 days.
- 60 transport services: 23 of 65. 30 office and computing machines: 22 of 59. 31 electrical: 21 of 55. 39 furniture: 28 of 51. 85 health services: 22 of 50. 90 waste and environment: 23 of 49. 79 business services: 24 of 49. 71 engineering services: 21 of 47. 32 telecom equipment: 19 of 43.
By year of the planning notice: 2023: 248 of 584. 2024: 286 of 670. 2025: 283 of 649.
Planning notices also on TED: 708 of 1,555 (46%). National only: 109 of 348 (31%).

Hand reading of 30 random hits (drawn from the 757 own-count hits that were not yet in a bundle, at most 4 per buyer):
- 27 are the same purchase.
- 1 is the same project but another contract (electrical works against outdoor works at one school).
- 2 are another purchase (one is a second request for information published as a competition notice; one is an allergy instrument matched to a sequencing instrument at the same hospital).
- Of 10 further hits read: 10 the same purchase.
Hand reading of 10 misses: 1 has a competition in the list that reads as the same purchase with only two words in common (W4CO-NO-0156, 260 days later). 1 more may be part of the purchase (W4CO-NO-0154). For 8 we found nothing. 0 of the 10 have a TED-side Norwegian competition notice with the three words in the window.

Worked case 1 (bundle W4CO-NO-0131):
- Saw: 2024-03-14, Doffin advisory notice of Statens vegvesen. It said: "Markedsundersøkelse Registreringsløsning for ansattes eierinteresser og verv" (market survey: registration solution for employees' ownership interests and board positions). https://doffin.no/notices/2024-103858
- Predicted: a competition notice from Statens vegvesen with three of the words registreringsløsning, eierinteresser, ansattes, verv, by 2025-03-14.
- Happened: 2024-12-18, competition notice "Registeringsløsning for ansattes eierinteresser og verv", 279 days later. https://doffin.no/notices/2024-118215
Worked case 2 (bundle W4CO-NO-0133):
- Saw: 2024-11-20, Doffin advisory notice of Sykehusinnkjøp HF. It said: "Leverandørkonferanse invasive trykksett til voksen og barn" (supplier conference: invasive pressure sets for adults and children). https://doffin.no/notices/2024-116680
- Predicted: a competition notice from Sykehusinnkjøp HF with three of the words trykksett, invasive, voksen, barn, by 2025-11-20.
- Happened: 2025-05-12, competition notice "Invasive trykksett til voksen og neonatale/pediatrisk/barn til helseforetakene i Helse Vest", 173 days later. https://doffin.no/notices/2025-107272

What a supplier does: on the day of the planning notice, answer the market dialogue or the request for information, ask for a meeting, and put the purchase in the pipeline with an expected call about three months out. In 44 of 100 cases the call comes within a year, and in 9 of 10 of those it is the same purchase by our reading.
What to tune: the window (180, 365, 540 days). The word list (see "Limits"). Buyer type: health trusts hit 51%, software purchases only 28%.
Who else sees it: anyone who reads Doffin. The notices are free and 82% of the closed signals are also on TED (1,555 of 1,903). The edge is not secrecy. It is knowing that 44% turn into a call and when. Lane w4-exhaust has cards on the same notices with other matching (see "Overlap").

### Card B: no-doffin-planning-notice-medical-lab-title-three-object-words. PROVEN

Where public: as card A.
Rule: if a Norwegian buyer publishes a planning notice for a medical or laboratory purchase on Doffin, expect a competition notice from the same buyer that carries three of the object words of the planning notice's title within 365 days.
Which notices: the part of card A where a CPV code starts with 33 or 38, or a CPV code starts with 85 and the buyer is a health trust by its name. 623 events.

Bench:
- Signals: 623 in the file. 443 have a closed window.
- A matching competition followed: 54% (238 of 443; 95% interval 49% to 58%).
- Same buyers on random days: 7.9%. Lift 6.70 (4.83 to 9.28).
- Same buyers, the 365 days just before the signal: 13%.
- Matched buyers without the signal: 0.1% (114 control organisations).
- Median lead 104 days. Middle half 57 to 178.8 days. 89% of the 238 hits are 30 days or more ahead. 2 hits are inside 7 days.
- After the cut date 2025-03-05: 48% (64 of 132). Before: 56% (174 of 311). Holds.
- 79 buyers, all found.
- Tenders in scope 27,830. Caught 428 (1.5%). Of Viran's dataset: 467 in scope, 21 caught.

Knob:
- 180 days: 40% (212 of 525), lift 5.88.
- 365 days: 54% (238 of 443), lift 6.70.
- 540 days: 57% (210 of 366), lift 6.31.

Own count: 234 of 443 (52.8%). Fake dates: 6.8% (3,818 draws). Ratio 7.8. Median lead 104.5 days. 207 of 234 hits are 30 days or more ahead.
By buyer type (own count): health trust 182 of 320 (57%), 98.5 days. State body, company or other 32 of 59 (54%), 137 days. Municipality 17 of 50 (34%), 147 days. County 3 of 11. University or college 0 of 3.
By CPV division (own count): 33 medical: 183 of 313 (58%), 105 days. 38 laboratory: 28 of 70 (40%), 78.5 days. 85 health services: 4 of 10. Other first codes: 19 of 50.
By year: 2023: 69 of 130. 2024: 81 of 150. 2025: 84 of 163. On TED: 223 of 406. National only: 11 of 37.

Hand reading of 30 random hits (drawn from the 193 own-count hits not yet in a bundle):
- 26 are the same purchase.
- 2 are the same building programme but another item (two equipment packages of one new laboratory building; two items of the UiO life science building).
- 2 are another purchase (one matched on the hospital's name and the word for case number; one is the same product for another hospital region).
- Of 10 further hits read: 8 the same purchase, 2 another purchase.
- This is weaker than the first version (29 of 30). The reason: hospital names (olavs, hospital, sørlandet, sykehus, akershus, universitetssykehus) count as object words. See "what to tune".
Hand reading of 10 misses: 2 have a competition with two of the words that may be the same purchase (W4CO-NO-0196, W4CO-NO-0198). For 8 we found nothing. 0 of the 10 have a TED-side match.

Worked case 1 (bundle W4CO-NO-0174):
- Saw: 2024-02-29, Doffin advisory notice of Sykehusinnkjøp HF. It said: "Invitasjon til markedsdialog- Injeksjonsrobot til PET, St. Olavs hospital" (invitation to market dialogue: injection robot for PET). https://doffin.no/notices/2024-102982
- Predicted: a competition notice from Sykehusinnkjøp HF with three of the words injeksjonsrobot, olavs, hospital, by 2025-02-28.
- Happened: 2024-07-12, competition notice "PET injeksjonsrobot til St. Olavs hospital", 134 days later. https://doffin.no/notices/2024-110851
Worked case 2 (bundle W4CO-NO-0166):
- Saw: 2025-03-04, Doffin advisory notice of Sykehusinnkjøp HF. It said: "Invitasjon til markedsdialog- Utstyr til immunfluorescens og ELISA til Akershus universitetssykehus HF" (invitation to market dialogue: equipment for immunofluorescence and ELISA). https://doffin.no/notices/2025-103294
- Predicted: a competition notice from Sykehusinnkjøp HF with three of the words immunfluorescens, elisa, akershus, universitetssykehus, by 2026-03-04.
- Happened: 2025-06-17, competition notice "Utstyr til immunfluorescens og ELISA til Akershus universitetssykehus HF", 105 days later. https://doffin.no/notices/2025-109386

What a supplier does: a medical or laboratory supplier takes part in the dialogue, offers a demonstration, and plans the bid for about three and a half months later. More than half of these notices become a call within a year.
What to tune: the window. Demand that the rarest word (the product word) is one of the three: this would remove the hospital-name matches. We did not bench this.
Who else sees it: as card A. One buyer, Sykehusinnkjøp HF, publishes 356 of the 623 events, so a medical supplier can cover more than half of them by watching one buyer.

### Card C: no-doffin-planning-notice-title-three-words. PROVEN (first version of card A)

Rule: if a Norwegian buyer publishes a planning notice on Doffin, expect a competition notice from the same buyer that carries three of the planning notice's distinctive title words within 365 days. Notice-type words count as title words here.
Bench:
- Signals: 3,906 in the file. 2,749 closed.
- Hits: 23% (623 of 2,749; 21% to 24%). Random days: 2.6%. Lift 8.68 (6.84 to 11.02). Just before the signal: 3.2%. Matched buyers: 0% (333 controls).
- Median lead 90 days. Middle half 51 to 162.5. 91% of the 623 hits at 30 days or more. 4 hits inside 7 days.
- Cut 2025-02-18: before 22% (433 of 1,926), after 23% (190 of 823). Holds. 515 buyers, all found.
- Tenders in scope 57,129. Caught 1,122 (2.0%). Viran's dataset: 940 in scope, 27 caught.
Knob: 180 days: 18% (611 of 3,347), lift 9.37. 365 days: 23% (623 of 2,749), lift 8.68. 540 days: 24% (549 of 2,282), lift 6.16.
Own count: 608 of 2,749 (22.1%). Fake dates 2.3% (23,851 draws). Ratio 9.8. Median lead 91 days. 554 of 608 at 30 days or more.
By buyer type (own count): municipality 187 of 882 (21%), 70 days. State body, company or other 176 of 800 (22%), 94.5 days. Health trust 176 of 777 (23%), 105 days. County 51 of 235 (22%), 96 days. University or college 18 of 55 (33%), 107.5 days.
By CPV division (own count): 33: 134 of 499 (27%), 122 days. 48: 50 of 307 (16%). 45: 65 of 297 (22%), 69 days. 72: 32 of 165. 34: 28 of 144. 38: 14 of 89. 30: 14 of 86. 60: 14 of 84. 79: 18 of 79. 85: 16 of 76. 39: 19 of 73. 31: 14 of 68. 71: 16 of 66. 90: 18 of 62. 32: 17 of 60.
By year: 2023: 185 of 819. 2024: 215 of 985. 2025: 208 of 945. On TED: 524 of 2,266. National only: 84 of 483.
Hand reading of 30 random hits (at most 4 per buyer): 26 the same purchase. 2 the same project, another contract. 2 another purchase. Of 12 further hits: 11 the same purchase, 1 the same project, another contract.
Hand reading of 10 misses: 2 have the competition in the list with only two words in common (W4CO-NO-0032, 179 days later; W4CO-NO-0039, 101 days later). This is what the tuned version repairs.
Worked case 1 (bundle W4CO-NO-0017):
- Saw: 2024-09-11, Doffin advisory notice of Statsbygg. It said: "RFI - Markedsdialog - 1105601 UiO Livsvitenskap brukerutstyr K930.02.02 Interferometer". https://doffin.no/notices/2024-112870
- Predicted: a competition notice from Statsbygg with three of the title's distinctive words, by 2025-09-11.
- Happened: 2025-06-18, competition notice for the same interferometer, 280 days later. https://doffin.no/notices/2025-109464
Worked case 2 (bundle W4CO-NO-0002):
- Saw: 2025-06-17, Doffin advisory notice of Sykehusinnkjøp HF. It said: "Anmodning om informasjon: Immunfargeinstrument til Sykehuset Telemark HF" (request for information: immunostaining instrument). https://doffin.no/notices/2025-109367
- Predicted: a competition notice from Sykehusinnkjøp HF with three of the title's distinctive words, by 2026-06-17.
- Happened: 2025-09-25, competition notice for the same instrument, 100 days later. https://doffin.no/notices/2025-113725
What a supplier does, what to tune, who else sees it: as card A. Card A is the better setting. 583 hit pairs are the same in both own counts (608 first version, 817 tuned).

### Card D: no-doffin-planning-notice-medical-lab-title-three-words. PROVEN (first version of card B)

Rule: as card B, with the first word list.
Bench:
- Signals: 929 in the file. 667 closed.
- Hits: 25% (164 of 667; 21% to 28%). Random days: 2.8%. Lift 8.49 (5.37 to 13.42). Just before the signal: 3.3%. Matched buyers: 0.0% (136 controls).
- Median lead 121.5 days. Middle half 66.8 to 197. 92% of the 164 hits at 30 days or more. 0 hits inside 7 days.
- Cut 2025-03-04: before 25% (118 of 469), after 23% (46 of 198). Holds. 99 buyers, all found.
- Tenders in scope 30,312. Caught 286 (0.9%). Viran's dataset: 511 in scope, 12 caught.
Knob: 180 days: 18% (144 of 800), lift 7.65. 365 days: 25% (164 of 667), lift 8.49. 540 days: 26% (145 of 548), lift 6.62.
Own count: 161 of 667 (24.1%). Fake dates 2.3% (5,820 draws). Ratio 10.5. Median lead 122 days. 147 of 161 at 30 days or more.
By buyer type (own count): health trust 125 of 505 (25%). State body, company or other 19 of 80. Municipality 16 of 63. County 1 of 15. University or college 0 of 4.
By CPV division (own count): 33: 134 of 499 (27%). 38: 14 of 89 (16%). 85: 1 of 15. On TED: 154 of 614. National only: 7 of 53.
Hand reading of 30 random hits: 29 the same purchase. 1 the same hospital project, another contract. Of 12 further hits: 12 the same purchase.
Hand reading of 10 misses: 5 have the competition in the list with the same object and only two words in common (W4CO-NO-0111, 0112, 0118, 0119, 0120). 1 more may be the same (0116). So the 25% is an undercount, and card B shows by how much.
Worked case 1 (bundle W4CO-NO-0101):
- Saw: 2024-05-16, Doffin advisory notice of Sykehusinnkjøp HF. It said: "Invitasjon til markedsdialog - analysesystem klinisk kjemi og immunkjemi - Helse Nord" (invitation to market dialogue: analysis system for clinical chemistry and immunochemistry). https://doffin.no/notices/2024-107260
- Predicted: a competition notice from Sykehusinnkjøp HF with three of the title's distinctive words, by 2025-05-16.
- Happened: 2025-01-31, competition notice (qualification phase) for the same system, 260 days later. https://doffin.no/notices/2025-101367
Worked case 2 (bundle W4CO-NO-0108):
- Saw: 2024-12-19, Doffin advisory notice of Sykehusinnkjøp HF. It said: "CT-maskin til Radiologisk avdeling ved Helse Bergen HF" (CT scanner for the radiology department). https://doffin.no/notices/2024-118284
- Predicted: a competition notice from Sykehusinnkjøp HF with three of the title's distinctive words, by 2025-12-19.
- Happened: 2025-01-20, competition notice (prequalification) for the same scanner, 32 days later. https://doffin.no/notices/2025-100756
What a supplier does, what to tune, who else sees it: as card B. Card D is the high-precision setting: fewer hits (164 against 238), but 29 of 30 read as the same purchase.

### Card E: no-doffin-cancelled-competition-relaunch-title-three-words. PARTIAL, fails one check (lead time)

Where public: as card A. The signal is a Doffin notice of the type "cancelled or no contract concluded".
Rule: if a Norwegian buyer publishes on Doffin that a competition was cancelled or no contract was concluded, expect a new competition notice from the same buyer that carries three of the cancelled title's distinctive words within 365 days. A notice of the cancelled procedure itself never counts.

Bench:
- Signals: 1,828 in the file. 1,344 closed.
- A new competition followed: 44% (589 of 1,344; 41% to 46%).
- Same buyers on random days: 9.8%. Lift 4.46 (3.75 to 5.30).
- Same buyers, the 365 days just before the signal: 26%. This is the cancelled competition itself in many cases, so it is not a fair baseline here.
- Matched buyers without the signal: 0.0% (297 controls).
- Median lead 26 days. The bench needs 30. This is the one failed check. Middle half 7 to 82 days. 46% of the 589 hits at 30 days or more. 136 hits (23%) are inside 7 days.
- Cut 2025-01-11: before 42% (394 of 942), after 49% (195 of 402). Holds. 483 buyers, all found.
- Tenders in scope 56,702. Caught 1,135 (2.0%). Viran's dataset: 975 in scope, 34 caught.

Knob:
- 180 days: 40% (631 of 1,592), lift 5.65.
- 365 days: 44% (589 of 1,344), lift 4.46.
- 540 days: 44% (499 of 1,126), lift 3.61.

Own count: 584 of 1,344 (43.5%). Fake dates 8.8% (11,675 draws). Ratio 4.95. Median lead 27 days.
Lead bands (own count, 584 hits): 7 days or less 151; 8 to 29 days 160; 30 to 89 days 136; 90 to 365 days 137.
Read as a 30-day rule: 273 of 1,344 cancellations (20%) are followed by the new call 30 days or more later.
By buyer type (own count): municipality 231 of 546 (42%). State body, company or other 187 of 450 (42%). County 70 of 135 (52%). Health trust 67 of 132 (51%). University or college 29 of 81 (36%).
By CPV division (own count): 45 construction work: 126 of 297 (42%). 71 engineering services: 41 of 93. 34 transport equipment: 38 of 88. 33 medical: 32 of 71 (45%).
By sector (own count): other 190 of 479. Construction 183 of 425. Transport 68 of 140. IT 67 of 139. Medical 37 of 80. Energy 21 of 48. Laboratory 18 of 33.
On TED: 395 of 863. National only: 189 of 481.
The other match of the task (three words, or two words plus the same CPV to 5 digits), own count only: 961 of 2,007 (47.9%), fake dates 12.4%, ratio 3.85, median lead 25 days. More hits, lower ratio, no better lead. Not benched.

Hand reading of 30 random hits (at most 4 per buyer): 27 the same purchase. 1 unclear. 2 another purchase. Of 12 further hits: 9 the same purchase, 3 another.
Hand reading of 10 misses: 0 have a competition with two of the words that reads as the same purchase. 0 have a TED-side match.

Worked case 1 (bundle W4CO-NO-0051):
- Saw: 2023-09-08, Doffin notice "cancelled or no contract concluded" of Sykehusinnkjøp HF. It said: "Mikroskop til øyeoperasjon, St. Olavs hospital HF" (microscope for eye surgery). https://doffin.no/notices/2023-364338
- Predicted: a new competition notice from Sykehusinnkjøp HF with three of the title's distinctive words, by 2024-09-07.
- Happened: 2023-10-09, new competition notice marked "2.gangs utlysning" (second call), 31 days later. https://doffin.no/notices/2023-682758
Worked case 2 (bundle W4CO-NO-0044):
- Saw: 2025-03-18, Doffin notice "cancelled or no contract concluded" of Tromsø kommune. It said: "Totalentreprise - 7560 Utdyping i Brensholmen havn" (design and build: deepening of Brensholmen harbour). https://doffin.no/notices/2025-104104
- Predicted: a new competition notice from Tromsø kommune with three of the title's distinctive words, by 2026-03-18.
- Happened: 2025-07-08, new competition notice for the same works, 112 days later. https://doffin.no/notices/2025-110804

What a supplier does: a supplier who lost, or did not bid, keeps the bid team and the price file ready. Close to half of the cancelled competitions with a usable title come back within a year, and half of those within a month.
What to tune: the window. A longer window does not help the lead. The lead is short by nature: buyers relaunch fast.
Who else sees it: anyone who reads Doffin. The bidders of the cancelled competition normally hear of the cancellation from the buyer; we did not check how early. So the notice is mainly news for a supplier who did not bid.
Note: lane w3-cancellations found a median of 28 days for relaunches on TED. Our 26 days on the full Doffin list agrees.

### Evidence bundles and pairs

- All under /bulk3/runs/prompthack-viran/evidence/<signal id>/. Lane "w4-corpora". Both ends of every hit were fetched from the public Doffin API on 2026-11-28, one request at a time, 1.2 seconds apart. 353 records fetched.
- Card A: W4CO-NO-0123 to 0152 (30 hits), 0153 to 0162 (10 misses). 40 valid of 40.
- Card B: W4CO-NO-0163 to 0192 (30 hits), 0193 to 0202 (10 misses). 40 valid of 40.
- Card C: W4CO-NO-0001 to 0029 and 0122 (30 hits), 0031 to 0040 (10 misses). 40 valid of 40.
- Card D: W4CO-NO-0081 to 0110 (30 hits), 0111 to 0120 (10 misses). 40 valid of 40.
- Card E: W4CO-NO-0041 to 0070 (30 hits), 0071 to 0080 (10 misses). 40 valid of 40.
- Case ids 0030 and 0121 do not exist (see "date check").
- Every hit bundle is a pair we read by hand as the same purchase. Pairs read as another purchase were not bundled.
- English quotes (quote_en) are filled for the 10 worked cases only.
- Pairs file: /bulk2/runs/prompthack-viran/work/w4-corpora/pairs-doffin.csv. Header as in BRIEF.md. 150 rows, one per hit bundle: 120 with signal_family no-doffin-planning, 30 with no-doffin-relaunch. 150 different signal and tender pairs. 71 rows are medical or laboratory. 122 rows have a lead of 30 days or more.
- No personal name and no e-mail address is in a signal file, a pair.json, a signal.txt or the pairs file. The saved API records are the public records as served.

### Date check

- For 2 of the 353 records the publication date in the detail record is 1 or 2 days earlier than the date in the list (2024-11-05 against 2024-11-06; 2024-12-11 against 2024-12-13). Both cases were left out of the bundles. For the other 351 the dates agree.

### Overlap with other lanes

- Lane w4-exhaust has PROVEN cards on Doffin planning notices with the two rarest words: w4-exhaust-mkt-no-doffin-dialogue (39%, 911 of 2,325, lift 4.73, median lead 107 days) and w4-exhaust-portal-no-doffin-national-advisory-same-object (26%, 261 of 1,018, lift 5.66, lead 83 days). Their CPV-group versions are DEAD.
- Ours differ in three ways: the complete Doffin list as tender side, three words instead of two, and the notice-type words removed. Card A has the higher hit rate (44%) and the higher lift (6.55).
- These cards are the same family. Count them as one finding with several settings, not as several findings.
- An evidence directory doffin-cancelled-relaunch of another lane holds 1,470 bundles for an identical-title relaunch rule. Card E is the looser three-word version of it.

### Limits, said plainly

- The rule covers 46% of the planning notices (2,690 of 5,806) in the tuned version. The others have too few usable title words.
- The 1% word limit and the 10 left-out words were measured on the whole list, 2023 to 2026. A live user would measure them on the titles up to that day. The 10 words are plain notice-type words, so we expect little change, but we did not test this.
- A hit means "three words in common", not "proven the same purchase". By hand, 27 of 30 (card A) and 26 of 30 (card B) are the same purchase.
- Some planning notices are published days before the call (76 of 817 own-count hits of card A come within 30 days).
- Some advisory notices may be small calls themselves. We only removed pre-announcements with a deadline and did not count the others.
- The matched-buyer baseline is near 0% because other buyers almost never use the same three words. The honest baseline is the same buyer on random days (6.7% for card A).
- Bench call 2 was used for the tuned files. No bench call is left.

### Files and how to repeat

- Scripts: /bulk2/runs/prompthack-viran/work/w4-corpora/doffin/scripts/. build.py (first version: events, own counts). build_v2.py (tuned). write_signals.py and write_signals_v2.py (signal files, regex check). sample.py and sample_v2.py (random samples, fixed seeds). bundles.py, bundles_extra.py, bundles_extra2.py, bundles_v2.py (fetch and bundles). miss_read.py, miss_check.py, v2_checks.py, ref_check.py, pairs_check.py (checks). tune.py (the word-list comparison).
- Own counts: doffin/local_counts.json, doffin/local_counts_v2.json, doffin/tune_counts.json. Hit and miss lists: doffin/pairs_*.json. Hand reading: doffin/handread.json, doffin/handread_v2.json. Bench logs: doffin/bench1.log, doffin/bench2.log.
- Fetched records: /bulk3/runs/prompthack-viran/w4-corpora/doffin/raw/.
- Run every script with python3 -I. Heavy steps ran under the lane lock with nice.

### Not done

- Match (a) by identifier: the public record has none, so it cannot be done from Doffin.
- The "rarest word must match" setting for card B was not benched.
- The word lists were not rebuilt year by year.
- English quotes for the other 140 hit bundles.

## Canada (CanadaBuys) and Australia (AusTender): new rules on the complete lists


### Short answer

These are new rules, not re-scored old cards. Our own caveat files (hackathon/wave4/caveats/) show three of the four PROVEN cards below as PARTIAL: the new-portal word card (33 of 50 hits read are the same requirement), the Australia card (one year of an incomplete plan list) and the cancelled-call card (the cancellation day is not public). The 60 cancelled-call pairs are not in the pairs file for that reason (kept in work/w4-corpora/cb-pairs-estimated-date.csv). The request-for-information number card holds: 47 of 50 hits read are the same requirement.

- Six signal files written and benched in two bench calls (2 of 2 used). Four cards are PROVEN, two are PARTIAL.
- PROVEN: Canada, request for information on a file with no call yet, then a call with the same solicitation number root within 540 days. 671 of 3,345 closed signals hit (20%). Median lead 148 days.
- PROVEN: Canada, new portal only, same buyer plus three distinctive title words within 365 days. 98 of 426 hit (23%). Random days 6.2%. Lift 3.67 (95% interval 2.45 to 5.50). Median lead 140.5 days.
- PROVEN: Australia, planned procurement, then an approach to market of the same agency with three distinctive title words within 365 days. 75 of 201 hit (37%). Random days 8.0%. Lift 4.53 (2.77 to 7.42). Median lead 122 days. The list is short and incomplete (starts 27 May 2025).
- PROVEN on the bench, with a date doubt we could not remove: Canada, new portal, cancelled call, then a new call with the same solicitation number root within 365 days. 483 of 1,152 hit (42%). Calls that were not cancelled: 10.3% (936 of 9,091, our count). Median lead 39 days from the last amendment date. The day of the cancellation itself is not public. From the later of the amendment date and the closing date the median lead is 29 days (462 hits of 1,121). Read the rule 2 section before using this card.
- PARTIAL (fails the lead check only): the same rule on all years, 2013 to 2026. 977 of 2,478 hit (39%). Median lead 28 days (need 30). 253 of the 977 new calls come inside 7 days.
- PARTIAL: Canada, every request for information (also on files that already had a call). 771 of 3,547 hit (22%). It fails two checks, so it gets no bundles. Use the first-document card instead.
- 200 evidence bundles written, all 200 valid (40 per card for five cards: 30 hits read by hand as the same requirement, 10 misses). Pairs file: 150 rows.
- Cards: /bulk2/runs/prompthack-viran/work/w4-corpora/cb/cards/ (6 json, 6 md). Bench logs: /bulk2/runs/prompthack-viran/work/w4-corpora/cb/bench1.log and bench2.log.

### Rule 1, the look before the rule: how the numbers work

Source file: hackathon/lab/corpus_extra/ca-canadabuys-tender-notices-full.jsonl, 239,024 rows. 3,955 rows are requests for information (kind consultation). 92,728 rows are calls for tenders (kind competition).

What we found about numbering.
- Archive, 2012 to Aug 2022: the solicitation number is ROOT/LETTER, for example E60PD-10SB01/C. The request for information and the later call keep the root and move the letter. Of 775 linked pairs: A then B 305, B then C 103, A then C 60, C then D 35. No letter on either end: 114. The very same full number on both ends: 118.
- New portal, from 8 Aug 2022: postings by the central buyer (PSPC) carry a workspace number, WS and ten digits. A request for information and a later call posted in the same workspace share that number. 82 workspace numbers have both a request for information and a call. A call posted in a new workspace gets a new number, so the number gives no link there.
- The legacy file number often sits in the title on the new portal: in 7,501 of 11,939 WS rows, and in 109 of 528 WS requests for information. Using it as a second key added only 7 hits (768 to 775). We left it out. The rule uses the root only.
- Other departments use their own numbers (for example BPM022734/28588 at Shared Services Canada).

How many requests for information have a later call with the same root.
- 768 of 3,548 closed requests (21.7%) have a call with the same root 1 to 540 days later. Closed means 540 days have passed by 27 Nov 2026.
- Lead: median 136 days, middle half 72 to 243 days. 701 of 768 hits come 30 days or more later. 527 of 768 come 90 days or more later.
- Leak: 1,061 roots of requests appear in some call. 215 of them (20%) were already in a call on or before the day of the request. Those are requests on running files (re-tenders, second rounds). 167 of 3,955 requests have a same-root call in the 540 days before.
- So we wrote two files: every request (card A) and only requests on a file with no call yet (card A2, 3,740 of 3,955 requests; 215 left out).

Window (all requests, own count): 180 days 492 of 3,817 (12.9%); 365 days 706 of 3,675 (19.2%); 540 days 768 of 3,548 (21.7%); 730 days 824 of 3,454 (23.9%).

The same test at a fake starting point, same buyers (own count).
- A random call of the same buyer and year, then another call with the same root within 540 days: 446 of 3,498 (12.8%). The request for information does 1.7 times that (21.7% against 12.8%).
- An advance contract award notice, then a call with the same root within 540 days: 132 of 5,662 (2.3%). So an advance contract award notice is a "nothing to bid" sign: 5,530 of 5,662 are followed by no call on that file.

By period: archive 671 of 2,829 (24%); new portal 97 of 719 (13%). By year the rate is 21% to 27% in 2012 to 2021, then 12.4% (2022), 18.1% (2023), 14.6% (2024), 6 of 77 (2025).

By buyer (closed, hits, median lead):
- Public Works and Government Services Canada: 2,266, 633 (28%), 132 days.
- Department of Public Works and Government Services (PSPC): 332, 74 (22%), 166.5 days.
- Department of National Defence: 104, 15 (14%), 139 days.
- Shared Services Canada: 92, 8 (9%).
- Canada Revenue Agency: 57, 5. Royal Canadian Mounted Police: 57, 2.
- Public Services and Procurement Canada: 43, 0. Defence Construction Canada: 39, 0.

By goods and services group (GSIN or UNSPSC; closed, hits):
- Other services 846, 165 (20%). IT and electronics goods 458, 99 (22%). Construction and building services 364, 71 (20%).
- Professional services 342, 91 (27%). Other goods 331, 57 (17%). IT services 313, 73 (23%).
- Vehicles, ships, aircraft 296, 61 (21%). Research and studies 202, 43 (21%). Maintenance and repair services 154, 49 (32%).
- Weapons, ammunition, clothing 122, 33 (27%). Medical and lab goods 111, 26 (23%, median lead 139.5 days).

By kind of title (closed, hits):
- "Draft RFP" in the title: 17, 12 (71%).
- "RFI" in the title: 862, 144 (17%). Letter of interest: 153, 21. Industry day or engagement: 145, 20. Other titles: 2,009, 570 (28%).
- Expression of interest for office space to lease: 362, 1. These are filed as requests for information but lead to a lease, not a call.

### Card A2 (best). ca-canadabuys-rfi-same-solicitation-root-first-document: PROVEN

- Where public: CanadaBuys tender notices, canadabuys.canada.ca, notice type Request for Information. Open data CSV files under https://canadabuys.canada.ca/opendata/pub/.
- Rule: if a federal buyer publishes a request for information on a file that has no call for tenders yet, expect a call for tenders with the same solicitation number root within 540 days.
- Signals: 3,740 in the file, 3,345 closed and scoreable. Hits: 671 (20%, 95% interval 19% to 21%).
- Baseline. This is an exact-number join, so the bench baseline is at buyer level and for reference only: the same buyers publish some call in 86% of random windows (lift 1.15, interval 1.14 to 1.17); matched buyers 42% (lift 2.38, interval 2.28 to 2.48). The fair comparison is our own count above: a random call of the same buyer gets a same-root call in 12.8% of cases (446 of 3,498); the request for information gets one in 20% to 22%.
- Leak check passes: 3 of 853 linked roots were already in a call on or before the signal day. Share not ahead 0.2%.
- Median lead 148 days, middle half 83.5 to 253 days. 93% of hits are 30 days or more ahead (n=671). 8 hits come inside 7 days.
- Knob (how long we wait): 180 days 416 of 3,603 (12%); 540 days 671 of 3,345 (20%); 730 days 724 of 3,254 (22%).
- Out of time, cut 2021-04-14: before 22% (526 of 2,341), after 14% (145 of 1,004). It holds, but it is weaker on the new portal, where a call in a new workspace gets a new number.
- Share of all calls caught: 709 of 89,778 (0.8%). The rule is precise but covers few calls.
- Breakdown by buyer, group and title type: see the tables under rule 1 (same events, minus the 215 requests on running files).

Hand reading.
- 30 hits drawn at random from all hits: 30 of 30 are the same file and the same requirement. In one of them the "call" is a notice of planned procurement filed as a request for proposal.
- 20 hits drawn at random from new-portal hits only: 17 are the same requirement. 2 are the same project but another work package (one workspace used for several streams). 1 is false: the later row has an empty notice type, counts as a call in the list, and is in fact a further request for information.

Two worked cases (both pages open to the public):
- Case W4CO-CB-0004. Saw: 2024-06-05, CanadaBuys request for information, Department of Public Works and Government Services (PSPC): "Request for Information for Digital Transformation Enablement Services", solicitation number WS4617601704. Predicted: a call for tenders with the root WS4617601704 by 2025-11-27. Happened: 2024-10-31, "REQUEST FOR PROPOSAL (RFP) FOR DIGITAL TRANSFORMATION ENABLEMENT SERVICES (DTES)" (canadabuys:WS4617601704-Doc4859052792), 148 days later.
  Signal: https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/ws4617601704-doc4619090018
  Tender: https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/ws4617601704-doc4859052792
- Case W4CO-CB-0013. Saw: 2024-07-19, CanadaBuys request for information, Department of Public Works and Government Services (PSPC): "Letter of Interest (LOI) Canada’s Lunar Utility Vehicle - Phase 0 and Rover Technology Development", solicitation number WS4681495251. Predicted: a call for tenders with the root WS4681495251 by 2026-01-10. Happened: 2024-12-02, "RFP - Canada’s Lunar Utility Vehicle Phase 0 and Technology Development" (canadabuys:WS4681495251-Doc4872924014), 136 days later.
  Signal: https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/ws4681495251-doc4683147110
  Tender: https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/ws4681495251-doc4872924014

What a supplier does: when a request for information appears in your field, answer it, note the root of its number, and set an alert on that root. In one case of five the call follows, typically three to eight months later. Use the months to line up partners and references.
What to tune: the window (table above). Drop office-lease expressions of interest (362 closed, 1 hit). Treat titles with "draft RFP" as a strong signal (12 of 17). On the new portal add the word rule of card B, because the number changes when the call gets a new workspace.
Who else sees it: everybody who reads CanadaBuys. The notice is public and suppliers who answered the request know the file. The edge is in watching the root systematically across all 3,740 files, not in secrecy.

### Card A. ca-canadabuys-rfi-same-solicitation-root: PARTIAL (fails two checks, no bundles)

- Rule: if a federal buyer publishes a request for information, expect a call for tenders with the same solicitation number root within 540 days. Same source as A2, every request (3,955 events).
- Signals: 3,547 scoreable. Hits: 771 (22%, interval 20% to 23%). Median lead 136 days, middle half 71 to 242.5; 91% are 30 days or more ahead. 9 hits inside 7 days.
- Fails "the code is not in tenders before the signal": 218 of 1,068 linked roots were already in a call on or before the signal day (limit 10%).
- Fails "signal really ahead of the tender": 110 of 1,068 linked signals have their only call on or before the signal day (10%, limit 10%).
- Knob: 180 days 495 of 3,815 (13%); 540 days 771 of 3,547 (22%); 730 days 825 of 3,452 (24%). Out of time, cut 2021-05-03: before 24% (607 of 2,483), after 15% (164 of 1,064).
- Reading: a request for information on a file that already had a call is a second round or a re-tender. The root alone cannot tell an old call from a new one. Card A2 removes these 215 requests and passes.

### Card B. ca-canadabuys-rfi-title-three-words-new-portal: PROVEN

- Where public: the same CanadaBuys notices, only those published on the new portal from 8 Aug 2022.
- Rule: if a federal buyer publishes a request for information on the new portal, expect a call for tenders from the same buyer whose title or text carries three of the distinctive title words of the request within 365 days.
- Distinctive word: 4 letters or more, not a number, not a generic word, found in the title or text of at most 1% of the calls. Up to four rarest words per request; three must be in the call.
- Signals: 568 of the 1,126 new-portal requests have three such words and are in the file (558 do not and are left out). 426 closed and scoreable. Hits: 98 (23%, interval 19% to 27%).
- Random days, same buyers: 6.2%. Lift 3.67 (interval 2.45 to 5.50). Same length of time just before the signal: 7.3%. Matched buyers without the signal: 0.1% (lift 140.71, interval 13.46 to 1,471.24; 84 control buyers).
- Median lead 140.5 days, middle half 56.2 to 236.5. 89% are 30 days or more ahead (n=98). The bench counts no hit inside 7 days.
- Knob: 180 days 72 of 507 (14%), lift 3.51; 365 days 98 of 426 (23%), lift 3.67; 540 days 90 of 350 (26%), lift 2.80.
- Out of time, cut 2024-11-19: before 23% (69 of 298), after 23% (29 of 128). Holds.
- Share of calls caught: 138 of 23,995 (0.6%).
- Our own count before the bench: 93 of 427 with the exact buyer name (21.8%); random days 219 of 4,120 (5.3%). The bench also joins buyers whose name contains the other name ("National Defence" and "Department of National Defence"); that adds 5 hits and gives 98.
- Overlap with the number rule: of our 93 hits, 36 also share the solicitation number root and 57 are found by the words only.

By buyer (closed, hits, median lead):
- Department of Public Works and Government Services (PSPC): 206, 59, 162 days.
- Public Works and Government Services Canada: 40, 8, 44.5 days. Public Services and Procurement Canada: 25, 9, 48 days.
- Department of National Defence: 11, 2. Department of National Defence (DND): 10, 2. Shared Services Canada: 11, 4.
- Employment and Social Development Canada: 10, 2. Canada Revenue Agency: 7, 0. Parks Canada: 4, 0.
By group (UNSPSC segment of the request; closed, hits):
- Management and business services 84, 16. Legacy numbers with GSIN codes 69, 15. IT goods and software 45, 10.
- Engineering, research and IT services 40, 8. Vehicles, ships, aircraft 24, 6. Segment 24 (material handling) 19, 0.
- Construction and maintenance services 16, 9. Defence and security goods 14, 4. Transport and storage services 13, 3.

Hand reading, said plainly: this card is less clean than the number card.
- 30 hits drawn at random from our 93: 20 are the same requirement. 1 is the same project but another work package. 9 are another purchase, 3 of them office-lease expressions of interest that match each other on city names.
- The 5 hits that come only from the wider buyer-name match: 5 of 5 are the same requirement.
- We read 50 hits in all to fill the bundles: 33 same requirement, 2 other work package, 15 another purchase or doubtful.
- So about two hits in three are the same requirement. The lift is real, but one hit in three is a different purchase of the same buyer with similar words.

Two worked cases (both pages open to the public; the two notices have different numbers, so only the words link them):
- Case W4CO-CB-0043. Saw: 2022-08-12, CanadaBuys request for information, Department of Public Works and Government Services (PSPC): "Canadian Coast Guard (CCG) Communications Portal for Integrated Incident Response (CPIIR)". Predicted: a call for tenders from the same buyer with three of the distinctive title words by 2023-08-12. Happened: 2023-04-12, "Communication Portal for Integrated Incident Response" (canadabuys:WS3597350006-Doc3962374177), 243 days later.
  Signal: https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/ws3458844334-doc3617051177
  Tender: https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/ws3597350006-doc3962374177
- Case W4CO-CB-0044. Saw: 2025-09-29, CanadaBuys request for information, National Capital Commission (NCC): "RFI for Asset-Focused Enterprise Resource Planning (ERP) System". Predicted: a call for tenders from the same buyer with three of the distinctive title words by 2026-09-29. Happened: 2026-01-26, "Asset-Focused ERP" (canadabuys:cb-430-57941776), 119 days later.
  Signal: https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/cb-973-15660115
  Tender: https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/cb-430-57941776

What a supplier does: on the new portal do not rely on the number. When a request for information appears, save its distinctive words and watch the buyer's new calls for them for a year.
What to tune: the window. Drop office-lease expressions of interest. Ask for all four words, or for the legacy file number in the title, to cut the wrong third. Use the number rule first and the words only where the number gives nothing.
Who else sees it: every CanadaBuys reader. Incumbents and those who answered the request see it first.

### Card AU. au-austender-planned-procurement-title-three-words: PROVEN, on a short and incomplete list

Said plainly first: the list of planned procurements is short and incomplete. AusTender keeps 79 weekly export spreadsheets. They start on 27 May 2025. Lines withdrawn before that day are not in the list. A line is dated by the earliest "Last Updated" date seen in those exports; it can have been public earlier. Only lines first seen up to 27 Nov 2025 have a closed 365-day window: 201 events. This is one year of one country, not a long history.

- Where public: AusTender, tenders.gov.au, planned procurements (annual procurement plans): search page https://www.tenders.gov.au/Search/PpAdvancedSearch and the weekly exports. Tenders: AusTender approaches to market.
- Rule: if an Australian federal agency lists a planned procurement, expect an approach to market from the same agency whose title or text carries three of the distinctive title words of the plan line within 365 days.
- Signals: 952 plan lines seen. 390 have three distinctive words and are in the file (562 do not and are left out). 201 closed and scoreable. Hits: 75 (37%, interval 31% to 44%).
- Random days, same agencies: 8.0%. Lift 4.53 (interval 2.77 to 7.42). Same length of time just before the signal: 11%. Matched agencies without the signal: 0.1% (lift 107.86, interval 10.33 to 1,125.74; 51 control agencies).
- Median lead 122 days, middle half 56.5 to 158. 85% are 30 days or more ahead (n=75). 4 hits come inside 7 days.
- Knob: 90 days 53 of 362 (15%), lift 4.36; 365 days 75 of 201 (37%), lift 4.53; 450 days 47 of 136 (35%), lift 3.40.
- Out of time, cut 2025-09-05: before 32% (46 of 142), after 49% (29 of 59). Holds.
- Share of approaches to market caught: 142 of 956 in scope (15%). This is the highest coverage of the four cards.
- Our own count before the bench: 54 of 201 with the exact agency name. The bench also joins agencies whose name contains the other name ("Department of Defence" and "Department of Defence - DSRG"; "Department of Foreign Affairs and Trade" and its longer forms). That adds 21 hits and gives 75. A stricter own variant with the words in the tender title only: 54 of 256 closed, random days 82 of 2,881 (2.8%).

By agency (closed, hits, median lead):
- Department of Defence 58, 16, 77 days. Director of National Parks 21, 9, 152 days. Department of Industry, Science and Resources 21, 3.
- Department of Infrastructure, Transport, Regional Development, Communications, Sport and the Arts 11, 4. Department of Home Affairs 10, 3.
- Department of Foreign Affairs and Trade 6, 5. Department of Health, Disability and Ageing 6, 5. Department of Climate Change, Energy, the Environment and Water 6, 4. Department of Agriculture, Fisheries and Forestry 6, 1.
By category of the plan line (closed, hits):
- Building construction and support and maintenance and repair services 31, 7. Management advisory services 10, 6.
- Facility maintenance and repair services 5, 3. Audit services 4, 4. Civil engineering 4, 4. Community and social services 4, 3. Comprehensive health services 4, 3. Education and training services 4, 1. The other categories have fewer than 4 closed lines each.
By status of the line at last sight (closed, hits): As Published 46, 29. Amended 65, 29. To Market 19, 11. Withdrawn 71, 6. The status is the latest one, not the one on the signal day, so it cannot be used as a filter in advance.

Hand reading.
- 30 hits drawn at random from our 54 exact-name hits: 21 are the same requirement. 3 are uncertain. 6 are another purchase; 4 of those are plan lines of one national park that all match one project on the place name.
- The 21 hits that come only from the wider agency-name match: 21 of 21 are the same requirement.
- Exact check on the 30 bundled hits: the approach-to-market page prints an "APP Reference". In 25 of 30 it equals the reference of the plan line. That is an exact link the rule does not use yet (see IDEAS.md).
- Look-ahead check: the list carries the latest wording of each line but the earliest date. 358 of 390 events never changed wording. Of the 75 hits, 69 have unchanged wording, and in 71 the three matched words were already in the first wording. So at most 4 of 75 hits lean on words added later.

Two worked cases:
- Case W4CO-CB-0091. Saw: 2025-11-14, AusTender planned procurement (weekly export), Department of Health, Disability and Ageing: "Procurement of a Liquid Chromatograph Mass Spectrometer", plan reference Health ID: PH25/10909. Predicted: an approach to market from the same agency with three of the distinctive title words by 2026-11-14. Happened: 2025-12-23, "Procurement of a Liquid Chromatograph Mass Spectrometer" (austender-atm:b2bf7dc6-fb05-40a6-a8b7-575949f1b1f5), 39 days later.
  Signal: https://www.tenders.gov.au/Reports/PpWeeklyExportDownload/84aed334-8261-4a2a-ae5a-c356aeb65414
  Plan page (latest state of the line): https://www.tenders.gov.au/Search/PpAdvancedSearch?AgencyRefId=Health%20ID:%20PH25/10909
  Tender: https://www.tenders.gov.au/Atm/Show/b2bf7dc6-fb05-40a6-a8b7-575949f1b1f5
- Case W4CO-CB-0108. Saw: 2025-10-21, AusTender planned procurement (weekly export), Department of Home Affairs: "Replace the Australian Border Force (ABF) fumigant detection and identification (FDI) equipment", plan reference HOMEAFFAIRS/2199/APP. Predicted: an approach to market from the same agency with three of the distinctive title words by 2026-10-21. Happened: 2026-03-26, "FOR ACQUISITION OF AND SUSTAINMENT OF NEW FUMIGANT DETECTION AND IDENTIFICATION EQUIPMENT" (austender-atm:86f2e3c0-943b-4e95-8e55-b233f01f13d4), 156 days later.
  Signal: https://www.tenders.gov.au/Reports/PpWeeklyExportDownload/5d35bb71-8eec-407d-b197-bf2a89c5eaae
  Plan page (latest state of the line): https://www.tenders.gov.au/Search/PpAdvancedSearch?AgencyRefId=HOMEAFFAIRS/2199/APP
  Tender: https://www.tenders.gov.au/Atm/Show/86f2e3c0-943b-4e95-8e55-b233f01f13d4

What a supplier does: read the plan lines of the agencies you sell to each week. A line in your field means an approach to market in about four months in more than one case in three. Ask the agency early; the plan line names the quarter it expects to go to market.
What to tune: the window. Replace the word match by the APP Reference printed on the approach-to-market page. Date and word each line by its first week. Count a line of a large agency only once per project.
Who else sees it: the plans are public and made to be read by suppliers, so competitors can see them too. The edge is in reading the lines of all 45 agencies every week.

### Rule 2 (Canada: cancelled call, then a new call with the same solicitation number root)

The brief's first form of rule 2 (advance contract award notice means nothing to bid) was to be skipped. Rule 1 was done before 22:15, so we tested the second form: a cancelled call, then a new call with the same root.

Where it is public: the tender notice pages on https://canadabuys.canada.ca/en/tender-opportunities (each shows "Status: Cancelled") and the open CSV files under https://canadabuys.canada.ca/opendata/pub/ (column tenderStatus). Open Government Licence - Canada.

#### The weak point, said first

- Neither the notice page nor the CSV row prints the day a call was cancelled. Both print a "last amendment date". We used that date as the signal date.
- We then tested that choice. It does not hold for every notice. On the new portal 14,003 of 25,790 calls that simply expired carry a last amendment date equal to their closing date, so the portal also stamps that date for things that are no amendment. Of the 2,036 cancelled calls on the new portal, 851 have the last amendment between publication and closing, 404 on the closing date, 506 after the closing date and 263 on the publication date itself.
- 461 of the 482 new calls (new portal card, our count) were published after the closing date of the cancelled call. Only 9 came before it. So most calls ran to their closing date, and the cancellation came at or after it.
- A safer date is the later of the last amendment date and the closing date. With it the new-portal card gives 462 hits of 1,121 closed signals (41.2%), median lead 29 days, quartiles 11 to 76, 223 hits with 30 days or more, 83 inside 7 days. The all-years card gives 842 of 2,328 (36.2%), median 23 days.
- Where the last amendment came after the closing date (the date is then most likely the cancellation itself): new portal 47 hits of 295 (15.9%), median lead 8 days. All years 217 of 613 (35.4%), median lead 3 days.
- The text of at least 195 of the 482 new calls says it cancels and supersedes the earlier solicitation, or calls itself a re-issue or re-tender (348 of 976 on all years; a lower bound, the list holds only part of each text). For those the cancellation may have become public only with the new call.
- What stands: the hit rate. About 4 in 10 cancelled calls come back under the same number within a year, against 1 in 10 for calls that were not cancelled. What does not stand as proven: the lead time. It is somewhere between 8 and 39 days at the median, depending on the date used.
- The status Cancelled is the status in the files downloaded on 28 Nov 2026.

#### Local count (before any bench call)

- 92,728 calls for tenders in the list. 4,393 have status Cancelled (2,357 in the archive file 2009 to 2022, 2,036 in the new-portal file).
- 3,649 of them have a last amendment date on or after the publication date. 744 have none and are left out. 18 have a number root that cannot serve as an identifier. 3,631 events remain, 30 May 2013 to 27 Nov 2026.
- All 3,631 events, window 365 days: 1,176 of 3,097 closed (38.0%) are followed by another call with the same root. Median lead 28 days, quartiles 6 to 69. 566 hits have 30 days or more, 339 come inside 7 days.
- Window 90 days: 1,066 of 3,491 (30.5%), median 20. Window 540 days: 1,091 of 2,835 (38.5%), median 29.
- "Later suffix" form of the brief (the new call must carry a later letter): 604 hits at 365 days. It loses the new portal, where the re-posted call keeps the same workspace number, so we did not use it.
- Control 1 (same test on calls that were not cancelled, same buyers and years, dated by their last amendment): 936 of 9,091 (10.3%). Control 2 (every not-cancelled call with an amendment date): 4,856 of 58,077 (8.4%).
- Leak found in the first count: 540 of 1,378 linked roots already had another call on or before the cancellation date (earlier rounds, or the new call was out before the old one was cancelled). So both signal files keep only cancelled calls whose root is in no other call on or before the signal date. That uses only what is public on the signal day.
- After that filter, 365 days: 976 of 2,476 (39.4%), median lead 28, quartiles 6 to 69, 474 hits with 30 days or more, 275 inside 7 days. New portal only: 482 of 1,150 (41.9%), median 39.5, quartiles 20 to 84, 297 with 30 days or more, 58 inside 7 days. Archive only: 494 of 1,326 (37.3%), median 13.5, 217 inside 7 days.
- We made the new-portal slice after seeing these numbers (archive median 13.5 days, new portal 39.5). It is a time slice cut at the day the portal changed (8 Aug 2022), not a pick of good buyers.

#### Card: ca-canadabuys-cancelled-call-same-solicitation-root-new-portal. Bench verdict PROVEN

Rule: if a federal buyer cancels a call for tenders on the new portal and no other call with the same solicitation number root is public yet, expect a new call for tenders with the same solicitation number root within 365 days.

- Signals: 1,595 in the file, 1,152 with a closed window. 160 buyers, all found in the tender list.
- Hits: 483 of 1,152 (42%, 95% interval 39% to 45%).
- Baseline: the join is an exact number, so the bench's buyer-level baselines are for reference only: random days 42% (lift 2.32, interval 2.16 to 2.48), matched buyers without the signal 14% (lift 6.87, interval 5.96 to 7.92). The like-for-like baseline is our control: 10.3% (936 of 9,091 not-cancelled calls).
- The number in a notice on or before the signal date: 21 of 679 numbers. Leak check passes (2 of 636).
- Median lead: 39.0 days from the last amendment date (middle half 20 to 83.5; 62% of the 483 hits have 30 days or more; 51 hits inside 7 days). From the safer date: 29 days. See the weak point above.
- Knob (how long we wait): 90 days 458 of 1,477 (31%), lift 2.18. 365 days 483 of 1,152 (42%), lift 2.32. 540 days 409 of 937 (44%), lift 2.40.
- Out of time: before 9 Jan 2025 357 of 809 (44%), after 126 of 343 (37%). Holds.
- Share of tenders caught: 718 of 26,401 calls in scope (2.7%).
- By department (closed, hits, median lead): PSPC 688, 402, 43.5 days. National Defence (two spellings) 58, 17. Fisheries and Oceans 28, 0. Public Works and Government Services Canada (old name) 20, 11, 2 days. Environment and Climate Change 20, 1. National Research Council 18, 0. Correctional Service 15, 4. RCMP 14, 5. Parks Canada 12, 6. Natural Resources (two spellings) 24, 2.
- Read this as: the rule works where PSPC posts the call (402 of 688, 58%). Departments that post their own calls give each posting a new number, so the number join finds nothing there.
- By UNSPSC group (closed, hits, median lead): 72 building and maintenance services 164, 74, 40. 25 vehicles 111, 57, 41. 80 management services 81, 14, 26. 41 laboratory and measuring equipment 80, 42, 53. 81 engineering and research services 78, 24, 41.5. 56 furniture 55, 20, 24. 43 IT 44, 10, 18.5. 78 transport services 38, 10, 41. 24 material handling 35, 14, 44.5. 46 defence and safety 30, 15, 51.
- By category: goods 570, 286, median 40. Services 408, 115, median 59. Construction 167, 79, median 29.
- By notice type: request for proposal 814, 349. Request for standing offer 137, 82. RFP against a supply arrangement 118, 23. Invitation to qualify 53, 25.
- By year of the signal: 2022 101, 64. 2023 298, 132. 2024 396, 150. 2025 355, 136.
- 415 of the 482 new calls carry the very same solicitation number as the cancelled call (the workspace number). 99 of the 482 new calls are cancelled again today.

Hand reading of 30 random hits (seed 12, first 30 of 40 drawn): 28 are the same requirement (same title or the same title with "B", "-2", "Re-tender"; same description). 1 is a part of it (three inspection services cancelled, one of the three called again). 1 is next year's edition of a yearly survey under the same number. Of all 40 drawn: 38 the same requirement.

Worked case 1 (W4CO-CB-0141). Saw: Department of National Defence call W6399-24-LQ59/A "Light Over Snow Vehicles - Deep Snow and Utility", published 26 Sep 2024, closing 5 Nov 2024, status Cancelled, last amended 7 Feb 2025 (after the closing date). https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/cb-590-39241775 Predicted: a new call with the root W6399-24-LQ59 by 7 Feb 2026. Happened: call W6399-24-LQ59/B with the same title on 10 Jun 2025, 123 days later. https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/cb-506-58398265

Worked case 2 (W4CO-CB-0128). Saw: PSPC call WS4328596170 "M7594-233692 Handheld High Pressure Mass Spectrometry Detection System" for the RCMP, published 29 Nov 2023, last amended 4 Dec 2023, closing 14 Dec 2023, status Cancelled. https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/ws4328596170-doc4330305714 Predicted: a new call with the root WS4328596170 within 365 days. Happened: "M7594-233692B Handheld High Pressure Mass Spectrometry Detection System" on 4 Jan 2024, 31 days after the last amendment and 21 days after the closing date. https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/ws4328596170-doc4381339129

#### Card: ca-canadabuys-cancelled-call-same-solicitation-root (all years). Bench verdict PARTIAL, fails the lead check only

Rule: if a federal buyer cancels a call for tenders and no other call with the same solicitation number root is public yet, expect a new call for tenders with the same solicitation number root within 365 days.

- Signals: 2,921 in the file, 2,478 with a closed window. 186 buyers, 185 found in the tender list.
- Hits: 977 of 2,478 (39%, interval 38% to 41%).
- Baseline, for reference only (exact-number join): random days 66% at buyer level (lift 1.49, interval 1.45 to 1.53); matched buyers 59% (lift 1.66, interval 1.61 to 1.72). Like-for-like control: 10.3% (936 of 9,091).
- Leak check passes (2 of 1,139). The number in a notice on or before the signal date: 42 of 1,251.
- Median lead 28.0 days (need 30; middle half 6 to 69; 48% of the 977 hits have 30 days or more). 253 hits (26%) come inside 7 days. This is the failed check.
- Knob: 90 days 890 of 2,803 (32%), lift 1.60. 365 days 977 of 2,478 (39%), lift 1.49. 540 days 908 of 2,263 (40%), lift 1.40.
- Out of time: before 11 Jan 2024 694 of 1,736 (40%), after 283 of 742 (38%). Holds.
- By department (closed, hits, median lead): Public Works and Government Services Canada (archive name) 786, 381, 6 days. PSPC 716, 420, 43 days. National Defence 143, 47, 69. Parks Canada 92, 24, 29. Fisheries and Oceans 55, 3. RCMP 53, 13, 58. Correctional Service 49, 8. National Research Council 35, 0. Agriculture and Agri-Food 30, 2. Shared Services Canada 27, 14, 11.
- By group (closed, hits, median lead): GSIN N goods 630, 275, 12. GSIN 5 construction 188, 58, 10. UNSPSC 72 171, 80, 37. UNSPSC 25 113, 57, 41. UNSPSC 41 laboratory and measuring equipment 87, 45, 55. UNSPSC 80 82, 14. UNSPSC 81 78, 24. GSIN R professional services 77, 21, 28. GSIN J maintenance and repair 66, 33, 6. UNSPSC 56 62, 23.
- By category: goods 1,203, 565, median 30. Services 804, 225, median 33. Construction 323, 130, median 26.5.
- By year of the signal (closed, hits, median lead): 2013 32, 4. 2014 62, 20. 2015 109, 27. 2016 102, 34. 2017 134, 37. 2018 126, 35. 2019 138, 56, 35. 2020 158, 58, 18. 2021 306, 147, 4. 2022 260, 140, 26.5. 2023 298, 132, 42. 2024 396, 150, 40.
- In the archive the buyer often cancelled "/A" and posted "/B" the next day. That is why the lead is short there.

Hand reading of 30 random hits (seed 11, first 30 of 40 drawn): 19 have a title and text on both ends: 18 are the same requirement, 1 is next year's edition of a yearly survey. 11 are archive notices whose public copy lost its title and text when it was cancelled (title "Cancelled-<number>", text "This notice has been cancelled."). For 10 of those the new call fits the commodity code of the cancelled notice, or the new call says itself that it supersedes the earlier number. For 1 both ends are blank and nothing can be read. So 28 of 30 read as the same requirement.

A supplier who did not save the archive notice before the cancellation cannot read what was cancelled. On the new portal the cancelled notice keeps its title and text.

Worked case 1 (W4CO-CB-0180). Saw: call E0209-190605/A (commodity code K100A cleaning and janitorial), published 20 Aug 2018, last amended 21 Sep 2018, closing 1 Oct 2018, status Cancelled. https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/pw-wpg-011-10604 Predicted: a new call with the root E0209-190605 within 365 days. Happened: E0209-190605/B "Commercial Cleaning Services - Emerson Port of Entry" on 22 Nov 2018, 62 days after the last amendment and 52 days after the closing date. https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/pw-wpg-010-10707

Worked case 2 (W4CO-CB-0173). Saw: PSPC call WS2979279551 "Parks Canada - Outdoor Furniture" (standing offers), published 25 May 2022, last amended 17 Jun 2022, closing 12 Jul 2022, status Cancelled. https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/ws2979279551-doc3441017356 Predicted: a new call with the root WS2979279551 within 365 days. Happened: "5P004-211234_B Parks Canada - Outdoor Furniture" on 20 Mar 2023, 276 days after the last amendment and 251 days after the closing date. https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/ws2979279551-doc3922495006

#### What a supplier does with it

- When a call shows status Cancelled, keep its number on watch. On calls posted by PSPC 58% come back under the same number (402 of 688), most often within three months.
- A supplier who bid on the first round can ask for a debrief; many new calls say so in their text. A supplier who missed the first round gets a second chance.
- Read the new documents again. The wording, dates and quantities often change (in our sample "barcode printers" became "label printers", a delivery date moved by seven months).
- 99 of 482 new calls were cancelled again. Do not count on the second round ending in a contract.

#### What to tune

- The window: 90, 365 or 540 days (numbers above). At 90 days 458 of 1,477 signals hit (31%); a year adds little.
- Keep only PSPC-posted calls for a sharper card (58% hits). Other departments need a join on buyer plus title words.
- For a sure date, keep only cancellations whose last amendment came after the closing date. That card is small and short: 47 of 295, median 8 days.

#### Who else sees it

- Everyone who follows the notice on the portal (the page has a "Follow this notice" button). Every bidder of the first round. The signal is public and easy; its value is in not losing track of the number.

#### What would make it proven without doubt

- Save the open tender notices CSV every day. The day a row turns to Cancelled is the true signal date. Then bench again.

### New corpus files (lines appended to CORPORA.tsv)

- lab/corpus_extra/ca-canadabuys-tender-notices-full-ids.jsonl: 239,024 rows, first date 2010-03-16 (5 stray notices before 2012-02-03), last date 2026-11-28. Complete for federal tender notices and award notices, as the source file is. Same rows in the same order as ca-canadabuys-tender-notices-full.jsonl. Only the ids value is added: the solicitation number root on the 11,504 rows whose root is also the root of a request for information (3,828 consultation, 1,111 competition, 6,538 result, 27 direct_award; 3,100 roots). Source: https://open.canada.ca/data/en/dataset/6abd20d4-7a1c-4b38-baa2-9525d0bb2fd2 (files under https://canadabuys.canada.ca/opendata/pub/). Open Government Licence - Canada.
- lab/corpus_extra/ca-canadabuys-tender-notices-new-portal-2022-2026.jsonl: 61,298 rows, 2022-08-08 to 2026-11-28. Every row of the full list from 8 Aug 2022, unchanged (28,632 competition, 1,126 consultation, 1,877 direct_award, 29,663 result). Same source and licence.
- lab/corpus_extra/ca-canadabuys-tender-notices-full-ids-cancelled-calls.jsonl: 239,024 rows, same dates, same rows in the same order as the full list. Only the ids value is added: the solicitation number root on the 8,797 rows whose root is the root of a cancelled call with a usable last amendment date (5,402 competition, 3,335 result, 45 consultation, 15 direct_award; 3,358 roots). Same source and licence.
- The existing files in corpus_extra were not touched.

Signal files (new ids, nothing overwritten), in hackathon/lab/signals/w4/:
- ca-canadabuys-rfi-same-solicitation-root-first-document.json (3,740 events)
- ca-canadabuys-rfi-same-solicitation-root.json (3,955 events)
- ca-canadabuys-rfi-title-three-words-new-portal.json (568 events)
- au-austender-planned-procurement-title-three-words.json (390 events)
- ca-canadabuys-cancelled-call-same-solicitation-root.json (2,921 events)
- ca-canadabuys-cancelled-call-same-solicitation-root-new-portal.json (1,595 events)

### Evidence bundles and pairs

All under /bulk3/runs/prompthack-viran/evidence/<signal id>/, lane w4-corpora. Checked with hackathon/evidence/validate.py: 40 of 40 valid in each of the five directories, 200 of 200 in all.

- ca-canadabuys-rfi-same-solicitation-root-first-document: W4CO-CB-0001 to 0030 are hits, 0031 to 0040 are misses. The 30 hits are 20 new-portal pairs and 10 archive pairs (one per year, 2012 to 2021). They are not a plain random draw: from 20 random new-portal hits we dropped the 3 that are not the same requirement and took 3 other hand-read pairs; from the archive we swapped one pair whose call was cancelled.
- ca-canadabuys-rfi-title-three-words-new-portal: W4CO-CB-0041 to 0070 hits, 0071 to 0080 misses. The 30 hits are the first 30 of the 33 pairs we read as the same requirement (20 from the random 30, the rest from 20 further random hits).
- au-austender-planned-procurement-title-three-words: W4CO-CB-0081 to 0110 hits, 0111 to 0120 misses. The 30 hits are the 21 same-requirement pairs of the random 30 plus 9 from 20 further random hits.
- ca-canadabuys-cancelled-call-same-solicitation-root-new-portal: W4CO-CB-0121 to 0150 hits, 0151 to 0160 misses. The 30 hits are the first 30 of the 38 same-requirement pairs among 40 random hits.
- ca-canadabuys-cancelled-call-same-solicitation-root: W4CO-CB-0161 to 0190 hits, 0191 to 0200 misses. From 40 random hits we dropped 4 after reading (1 next year's edition, 2 with both ends blank, 1 where the object could not be read surely), 2 that are already in the new-portal set, and 2 whose new call came before the closing date of the cancelled call; the first 30 of the rest are the bundles. 9 of the 30 are archive notices whose cancelled end is blank; the note of each says so.
- In these 80 bundles the signal date is marked "estimated". It is the later of the last amendment date and the closing date of the cancelled call, because no cancellation day is public. The signal file dates the same event by the last amendment date; each note gives both dates and both leads. Leads in the 60 hit bundles: 1 to 251 days, median 25.5, 27 of 60 with 30 days or more.
- Where a page opened, it prints "Cancelled" and the same last amendment date as the CSV row (54 of 54 opened signal pages print Cancelled; 54 of 54 print the same last amendment date).
- Card A (PARTIAL, two failed checks): no bundles, as the brief says.

How both ends were fetched.
- Canada: the public notice pages on canadabuys.canada.ca, one request at a time, 1.2 seconds apart. 142 pages requested: 87 opened, 55 answered HTTP 403 (37 of 106 new-portal pages and 18 of 36 legacy "PW-" pages). One page that answered 403 was requested a second time and stayed 403. Where the page did not open, the raw file is the row of the open CSV file (header line plus the row), and the note of the bundle says so.
- Rule 2 round: 175 more pages requested, 115 opened, 60 answered HTTP 403. In all 317 pages requested, 202 opened, 115 answered 403.
- Cancelled-call bundles, new portal: signal side 30 pages and 10 CSV rows; tender side 22 pages and 8 CSV rows. All years: signal side 24 pages and 16 CSV rows; tender side 19 pages and 11 CSV rows.
- Card A2 bundles: signal side 22 pages and 18 CSV rows; tender side 19 pages and 11 CSV rows. Card B bundles: signal side 28 pages and 12 CSV rows; tender side 17 pages and 13 CSV rows.
- Australia: tender side is the public approach-to-market page (30 of 30 opened). Signal side is the row of the weekly export spreadsheet in which the line first carries its signal date. The live plan page shows only the latest state, so it cannot prove the first date.
- Privacy: contact person, e-mail and phone fields are removed from every saved page and row. Descriptions in CSV rows are cut to 1,500 characters. A scan of all bundle files for e-mail addresses and for the contact names of the rows (90 names in the first round, 95 in the rule 2 round) found none left.
- Pictures: another process adds pictures to the bundles. 13 bundles of card A2 (W4CO-CB-0021 to 0030 and 0038 to 0040) were rewritten after 9 archive pages turned out to open; their pictures need a new pass.

Pairs file: /bulk2/runs/prompthack-viran/work/w4-corpora/pairs-cb.csv, header as in BRIEF.md, 150 rows, one per hit bundle. signal_family is ca-canadabuys-rfi for the 60 request-for-information rows, ca-canadabuys-cancelled-call for the 60 cancelled-call rows (our own family name; the brief names only the first) and au-austender-planned-procurement for the 30 Australia rows. In the cancelled-call rows signal_date is the estimated date described above. 13 rows are marked medtech or instrument: 5 from the first round (an imaging system, a diluent with sterile vials, a liquid chromatograph mass spectrometer, a coin metrology machine, fumigant detection equipment) and 8 cancelled-call rows (a handheld mass spectrometry detector, an X-ray room ambient system, a laser particle size analyzer, a LiDAR drone, a scanning LiDAR sensor, environmental growth chambers, a lyophilizer, greenhouse gas analyzers).

### Not done, and things the lead should know

- The text fields of archive rows in the four CanadaBuys list files held some labelled contact names. The lead removed them at 22:14 UTC (334 rows changed per full file); names inside running text may remain.
- Card A2's buyer-level baseline in the bench is for reference only (exact-number join). The like-for-like baseline is our own count (12.8%).
- The Australia card rests on one year of data. Run it again when more weeks exist.
- Rule 2, the date doubt: the cancellation day of a federal call is not public. The new-portal card is PROVEN on the bench with the last amendment date as signal date; with the safer date the median lead is 29 days, one day under the line. We could not bench the safer date (no bench call left). Treat the hit rate as proven and the lead time as open.
- Rule 2, first form (advance contract award notice means nothing to bid): not tested; the brief said to skip it.
- Rule 2 does nothing for departments that post their own calls under a new number each time (Fisheries and Oceans 0 of 28, National Research Council 0 of 18).
- Pictures: all 80 cancelled-call bundles had a signal picture at 22:08 UTC (80 of 80). The 13 rewritten bundles of card A2 (W4CO-CB-0021 to 0030, 0038 to 0040) were not checked again.
- Bench calls used: 2 of 2.

# Evidence bundles of lane w4-corpora (helper "bundles")

Update 22:15 UTC: three hit bundles of `us-dhs-acquisition-forecast-title-words` that are not the forecast requirement were removed (W4CO-US-0042, 0046, 0069); 27 hits and 10 misses remain there. Bundle sets written after this section: United States three rarest words 40, United States 180 days 40, Norway 200 (five cards), Canada and Australia 200 (five cards). They are described in their own sections. Update 22:40 UTC: two World Bank hit bundles were removed after the hand read (W4CO-WBP-0025 and 0015) and two were re-dated (0004, 0030; both valid). Update 23:05 UTC: 40 bundles written for the fixed World Bank card (W4CO-WBQ-0001 to 0030 hits, 5001 to 5010 misses; all valid; 7 hits re-dated to the call date printed in the notice). All bundles of this lane: 867 (the 517 of the sets named here were validated again at 22:24 UTC, all valid).

Updated 2026-11-28 20:42 UTC. Every number below is counted from the files named; "read by hand" marks a judgement of mine on one case.

Pairs file: /bulk2/runs/prompthack-viran/work/w4-corpora/pairs-bundles.csv (47 rows: ca-cfi-quebec-infrastructure-grants 13, us-dhs-acquisition-forecast 7, us-dhs-acquisition-forecast-title-words 27).

## 1. ca-cfi-quebec-infrastructure-grants

- Written: 62 bundles: 45 hit, 10 miss, 7 open; 62 of 62 pass validate.py. Rejected: 0. Pairs rows: 13.
- Hits: W4CO-CA-0001 to 0042 are all 42 closed-window hits the bench counts for "instrument class named" (more than the 30 asked, so that every counted hit can be opened); 0043 to 0045 are hits of the open 2026 round. Misses: 0046 to 0049 are the 4 closed misses with an instrument class; 0050 to 0055 are FILL from "no instrument class named" (two per closed round), as the brief allowed. Open: 0056 to 0062 (2026-08-20 round, no notice yet).
- Deviation from "earliest hit": for 6 events (bench indexes 22, 32, 40, 45, 80, 96) the bundle holds a LATER notice inside the window that names the instrument, because the earliest counted notice is a generic word match; each note names the earliest notice and its lead.
- tender.json is the SEAO API answer with the contact-person fields removed (said in every note).

Best two cases (both opened live today):
1. W4CO-CA-0003, Concordia University. Signal 2025-10-10, CFI decision sheet https://www.innovation.ca/sites/default/files/2025-10/Qu%C3%A9bec.pdf , project "On scaling computing infrastructure for foundational modeling in computational pathology". Tender 2025-12-19, "Acquisition d'un serveur", the notice text quotes the CFI project title, 70 days later: https://seao.gouv.qc.ca/avis-resultat-recherche/consulter?ItemId=3bd08478-8505-4bf9-be39-d34b70233f0d
2. W4CO-CA-0006, Concordia University. Signal 2025-10-10, same sheet, project "CARBON: Cryo-NMR ...". Tender 2026-03-30, open call "Acquisition et installation d'un spectromètre RMN 500 MHz équipé d'une sonde cryogénique", says "pour le projet financé par la FCI", 171 days later: https://seao.gouv.qc.ca/avis-resultat-recherche/consulter?ItemId=bda4ba37-b24d-4a21-9301-3658d3b4072b . That call was cancelled 2026-09-10 (no compliant bid) and followed the same day by a direct contract.

What qualifies or contradicts the card (card: 42 of 46 hit, verdict DEAD for lift 1.06):
- Read by hand, about 12 of the 42 counted hits name the instrument of the project title (6 with the earliest notice: bench indexes 151, 94, 153, 192, 243, 54; 6 only with a later notice in the window: 22, 45, 80, 32, 40, 96). About 30 are generic word matches (service contracts, hospital equipment of the same institution). This agrees with the DEAD verdict: the 91% is mostly the institution's normal buying.
- In several counted hits the buying was public BEFORE the announcement: intention notices for bench indexes 108 (2024-08-28), 131 (2024-07-04), 208 (2025-08-25), 329 (2026-03-30); the Polytechnique lunar robotics open call came 2025-10-09, one day before the 2025-10-10 sheet (indexes 189, 190); the Université de Montréal MALDI imaging mass spectrometer contract of 2026-07-07 (intention notice 2026-05-07) fits project 304, announced 2026-08-20. The card's check "signal really ahead of the tender" (0%) does not see these, because it looks at notice dates in the corpus, not at linked intention notices.
- The 2022 round was announced 2022-09-21 (printed on https://www.innovation.ca/news/researchers-across-canada-receive-major-investments-tackle-national-global-challenges ; the sheet itself prints no day). The bench uses the estimate 2022-09-30. Bundles use 2022-09-21 and keep that page as signal_announcement.html.
- One regex miss seen: Université de Montréal "Acquisition d'un microscope confocal à super résolution_FCI", 2023-08-29 (seao:1757686), is not matched by the pattern "super-r.solution" (index 26). One late purchase: the McGill flow cytometer tender for 2022 project index 2 came 744 days later (counted as miss, correctly).
- Pairs file holds only the 13 cases where a reader would agree it is the same purchase (12 closed + 1 of the open round, index 309).

## 2. us-dhs-acquisition-forecast (identifier rule)

- Written: 17 bundles: 7 hit, 10 miss, 0 open; 17 of 17 pass validate.py. Rejected: 0. Pairs rows: 7.
- The rule has 19 hits in the complete DHS notice list (same count as the card). I wrote 7 of them: W4CO-US-0001 (F2022058687), W4CO-US-0002 (F2023061007), W4CO-US-0003 (F2023060623), W4CO-US-0005 (F2023061047), W4CO-US-0006 (F2023061672), W4CO-US-0007 (F2023061649), W4CO-US-0010 (F2023063144). The other 12 were NOT written again because lane w4-evidence already has a valid bundle for the same forecast number and the same notice in this signal folder: F2023061151 (C2519), F2023062768 (C2523), F2023061297 (C2528), F2023062823 (C2527), F2024064594 (C2525), F2024064598 (C2518), F2024066162 (C2537), F2024066351 (C2541), F2024066878 (C2534), F2025068661 (C2540), F2025068999 (C2542), F2024068106 (C2543). So all 19 hits have a bundle; count each forecast number once.
- Misses (closed window, no notice quotes the number): W4CO-US-0020, W4CO-US-0021, W4CO-US-0022, W4CO-US-0023, W4CO-US-0024, W4CO-US-0025, W4CO-US-0026, W4CO-US-0027, W4CO-US-0028, W4CO-US-0029; spread over USCG, CBP, DHS HQ, FEMA, USCIS, ICE, TSA, USSS, FLETC and publish years 2022 to 2025.
- W4CO-US-0001 (F2022058687) holds the EARLIEST notice quoting the number (2023-05-25); lane w4-evidence bundled a later one for the same number (C-case named in the note).
- signal.json is the archived list as fetched live from the Internet Archive (capture time checked against the memento-datetime header), with the contact fields of every record removed; tender.json is the SAM.gov API answer with contact fields removed; sentences with contact details are cut from tender.txt.

Best two cases (both opened live today, forecast number quoted on both ends):
- W4CO-US-0002, forecast F2023061007 "Communication Access Real-Time (CART) Translation Support Services for the Office of Equal Opportunity and Inclusion (OEOI)". Signal 2023-01-09 (publish date in the record; archived copy 2023-04-22, before the notice): http://web.archive.org/web/20230422123109/https://apfs-cloud.dhs.gov/api/forecast/ . Tender 2023-06-21, Sources Sought "USCIS Communication Access Real-time Translation (CART) Services", 163 days later: https://sam.gov/opp/b5574e75dd0a41169dc5b108a51c050a/view
- W4CO-US-0007, forecast F2023061649 "USCG Rescue 21 Western Rivers VHF Communication System Organizational Maintenance - Follow on". Signal 2023-04-19 (publish date in the record; archived copy 2023-04-22, before the notice): http://web.archive.org/web/20230422123109/https://apfs-cloud.dhs.gov/api/forecast/ . Tender 2023-07-20, Sources Sought "United States Coast Guard, Rescue 21 Western Rivers VHF Communication System Organizational Maintenance", 92 days later: https://sam.gov/opp/a984492ae77342e0935224dc3de7eaa1/view

What qualifies or contradicts the card (card: 19 of 4571, 0.4%, PARTIAL):
- In 3 of the 19 hits the notice the bench counts (first posting of the solicitation number) does not print the forecast number; a later version of the same solicitation does: F2023061151 (first posting 2023-11-20, number printed 2023-11-22), F2023063144 (2023-08-31, printed 2023-09-06), F2023062768 (2023-07-20, printed 2023-12-14). For F2023062768 the bench lead is 1 day, but the number was only printed 148 days after the record. Bundles use the version that prints the number.
- For 8 of the 19 hits the first Internet Archive copy that shows the record is NOT earlier than the notice (F2023062768, F2023062823, F2024064594, F2024064598, F2024066878, F2025068661, F2025068999, F2024068106). There the signal date rests on the publish-date field inside the record, not on an independent earlier capture. The notes say so.
- 1,384 of the 6,479 events carry a starred number ("*F..."): these are re-published records. With exact comparison they can never hit; 27 of them have their plain number quoted by a notice. 598 forecast numbers appear as more than one event. So the denominator counts many records twice.
- Only 44 of 43,950 DHS notices print any forecast number, so a miss says "no notice quoted the number", not "nothing was bought" (said in every miss note).

## 3. us-dhs-acquisition-forecast-title-words

- My own count, computed as the bench of 20:41 does (same sub-agency, object_regex on the notice TITLE, i.e. on the titles-only notice list us-sam-dhs-notices-full-titles.jsonl, 4 notice kinds, 1 to 540 days, earliest): 6063 events, 4258 with a closed window, 1689 hit (40%), median lead 85 days. The card says 1688 of 4255, median 85: the same within 3 events. Words matched in the earliest notice: 2 words: 1248, 3 words: 300, 4 words: 141.
- The brief described the rule on title + text. On that wider text (first 450 characters of the description added) I counted 2483 of 4258 (58%) at 19:50; the signal file was rebuilt at 19:41 to "title carries", so all bundles follow the title-only rule of the card.
- By sub-agency (hit of closed): FEDERAL EMERGENCY MANAGEMENT AGENCY 87 of 239; FEDERAL LAW ENFORCEMENT TRAINING CENTER 14 of 50; OFFICE OF PROCUREMENT OPERATIONS 158 of 513; TRANSPORTATION SECURITY ADMINISTRATION 38 of 218; US CITIZENSHIP AND IMMIGRATION SERVICES 44 of 299; US COAST GUARD 1071 of 1915; US CUSTOMS AND BORDER PROTECTION 153 of 563; US IMMIGRATION AND CUSTOMS ENFORCEMENT 85 of 278; US SECRET SERVICE 39 of 183. The Coast Guard alone has 1071 of the 1689 hits.
- Card verdict when this was written: PARTIAL.
- Written: 40 bundles: 30 hit, 10 miss, 0 open; 40 of 40 pass validate.py. Rejected: 0. Pairs rows: 27.
- Hits were picked from closed-window hits, 3 or 4 title words matched first, then spread over the 9 sub-agencies and years (fixed order by hash, no hand picking). Read by hand, 27 of the 30 written hits are clearly the same requirement (same title or same named programme); 3 are not and are left out of the pairs file: W4CO-US-0042 (Flexible Agile Scalable Teams (FAST) - Security Op => Draft Solicitation - Flexible Agile Scalable Teams); W4CO-US-0046 (Procurement of Screening Partnership Program at ST => Screening Partnership Program Follow-On Industry D); W4CO-US-0069 (Construction Inspection Services, CG Academy Chase => Chase Hall Barracks–Annex D Mid-Life Renovations P).
- This sample is the BEST part of the hits (3 or 4 words in the title). It does not say how good the 2-word hits are: 1248 of the 1689 hits match only 2 words.
- 2 of the 30 written hits came within 7 days of the record's publish date (W4CO-US-0048 1 d, W4CO-US-0067 3 d): there the forecast record and the notice appeared almost together, so the forecast gave no real warning.
- Notice types of the 30 written hits: Special Notice 9, Sources Sought 7, Presolicitation 5, Solicitation 5, Combined Synopsis/Solicitation 4. So most first notices are market research (sources sought, special notice, presolicitation), not the solicitation itself.
- For 15 of the 30 written hits the first Internet Archive copy that shows the record is not earlier than the notice (W4CO-US-0040, W4CO-US-0041, W4CO-US-0042, W4CO-US-0045, W4CO-US-0047, W4CO-US-0048, W4CO-US-0052, W4CO-US-0053, W4CO-US-0055, W4CO-US-0057, W4CO-US-0059, W4CO-US-0062, W4CO-US-0063, W4CO-US-0066, W4CO-US-0067): there the signal date rests on the publish-date field inside the record. The notes say so.
- What qualifies the card (PARTIAL, 40%, lift 1.40): the word rule also catches purchases that are related but not the forecast line (W4CO-US-0069: the construction contract instead of its inspection service; W4CO-US-0046: a programme-wide industry day instead of one airport). The card's own first example is of that kind (forecast "USCGC ABBIE BURGESS FY23 Dockside Maintenance Availability", notice 10 days later "Overhauling of Engine room Ventilation Fan on CGC Abbie Burgess": same cutter, another job). The Coast Guard has 1071 of the 1689 hits, and its titles repeat cutter names, so the share of true pairs among 2-word Coast Guard hits is not measured here and is probably lower than the 27 of 30 of this sample.

Best two cases (both opened live today; identical titles; the archived copy is earlier than the notice):
- W4CO-US-0043, forecast F2024066127 "Cellular Over The Horizon Enforcement Network (COTHEN) Support Services" (US CUSTOMS AND BORDER PROTECTION). Signal 2024-07-24: http://web.archive.org/web/20240726154739/https://apfs-cloud.dhs.gov/api/forecast/ . Tender 2025-05-13, Sources Sought "Cellular Over the Horizon Enforcement Network (COTHEN) Support Services", 293 days later: https://sam.gov/opp/c5420da17506404389ddc790a10b34eb/view
- W4CO-US-0056, forecast F2024065306 "Precision Bolt Action Rifle System" (US SECRET SERVICE). Signal 2024-02-28: http://web.archive.org/web/20240530010339/https://apfs-cloud.dhs.gov/api/forecast/ . Tender 2024-07-19, Solicitation "Precision Bolt Action Rifle System", 142 days later: https://sam.gov/opp/5c32e13290e840238e1aa555e180585d/view

## Files

- Bundles: /bulk3/runs/prompthack-viran/evidence/<signal_id>/W4CO-CA-* and W4CO-US-*
- Scripts: /bulk2/runs/prompthack-viran/work/w4-corpora/bundles/scripts/ (ca_build.py, us_build_id.py, us_build_tw.py, uslib.py, us_fetch_wb.py, pairs_write.py, report_write.py; hand judgements in ca_strict.json and us_strict.json)
- Fetched files: /bulk3/runs/prompthack-viran/w4-corpora/bundles/ (cfi, seao, apfs, sam)
- Manifests: /bulk2/runs/prompthack-viran/work/w4-corpora/bundles/ca_manifest.json, us_id_manifest.json, us_tw_manifest.json, us_tw_plan.json, us_id_hits.json

## What contradicts earlier claims

- Canada/Québec: the earlier 89% hit rate (41 of 46) was the base rate of large universities. With the complete register the same institutions show a matching notice after 86% of random days. Verdict DEAD. The Concordia NMR case was reported earlier with an award date; the register shows that call was cancelled on 10 Sep 2026 (no compliant bid). The 2022 round was announced on 21 Sep 2022, not 30 Sep 2022.
- United Kingdom: the funding start date used as the signal date is not safe. One university published its call 48 days before the grant's start date. Two pairs dated that way were taken out of the pairs file.
- United States: the earlier run counted 552 title-matched pairs with no baseline. With the complete notice list the title rule finds 1,688 hits, but only 1.4 times the random-day rate, and 36% of records already had such a notice in the 540 days before. For 541 of the 1,688 hits no archived copy of the record is earlier than the notice. The 180-day version passes the bench (PROVEN), but a hand-read sample of 80 hits shows only about 41% are the forecast requirement itself; a two-word title match is right 1 time in 4.
- Taiwan: of the bundles first built from the old matched file, 5 of 12 "misses" were real hits and 4 of 34 hits had overstated leads. Those bundles were withdrawn and rebuilt from the complete list.
- Japan (Chiba): two of the card's 8 hits are not the budgeted purchase when read by hand (wrong hospital; a relocation service), and its one miss has a tender on day 28. The hand count is in the Japan section.
- World Bank: 6 of the 29 "medical" hit cases of the old keyword rule are not medical by their text.
- World Bank, our own earlier text: we quoted a lift of 2.83 for the Pending card. That figure is at organisation level and proves nothing: the same organisations had a call in 83% of the windows just before the signal (84% after). The notice list also grows from 4,875 rows in 2015 to 63,836 in 2025, which pulls random days down. The card rests on the activity number: 996 of 5,236 lines got a call with their own number, and 129 of 1,512 linked numbers were in a call on or before the plan date (limit 10%).
- United States, 180-day title card: PROVEN on the bench, but 37 of 80 hits read by hand are the forecast requirement. Shown as PARTIAL.

## Checks asked by the lead

- Finnish tender dates: this lane uses no dates from the shared Hilma index, so the correction-date trap does not touch any pair, card or bundle here.
- Persons: e-mail addresses were removed from the text files of 125 bundles (all still valid) and from the text of the tender lists we built. The raw fetched files inside bundles stay as fetched, as the evidence schema says.

- Proof check of 22:15 UTC. Hits read by hand per PROVEN card (same purchase of those read):
  - World Bank Pending card and its "unannounced" twin: 20 of 20 are the same purchase (30 of 30 hit bundles too), but the dates do not hold: 5 of 20 calls were posted by the Bank after they had closed and 3 of 20 were out before the plan line; 142 of the 996 hits have a deadline on or before the posting day (854 of 5,236, 16.3%, median lead 79.5 days without them). Caveat files written for both, shown as PARTIAL. Bundles W4CO-WBP-0025 and 0015 removed; 0004 and 0030 re-dated to the call (24 and 238 days).
  - World Bank, fixed rule (notice open a week when posted, one per activity number; three new cards): 72 hits read, 66 pass every check (92%). Same purchase 68 of 72 (1 number reused for another job, 2 not provable, 1 empty notice). Call after the plan 69 of 72 (1 issued on the plan day, 2 without any date). Holds. The two failing cases found while building bundles were left out of the bundles.
  - United States, three rarest words: about 90% of 55 (37 of 39 inside 365 days, 11 of 20 later or after a looser match). Holds.
  - United States, two words at 180 days (two cards): 37 of 80. Does not hold; caveat files written, shown as PARTIAL. The 30 hit bundles of that card are all pairs read as the same requirement.
  - Norway, four planning-notice cards: 27, 26, 26 and 29 of 30 (plus 10 to 12 further hits each: 10 of 10, 8 of 10, 11 of 12, 12 of 12). Hold. Bundles hold only pairs read as the same purchase.
  - Canada, request for information by number: 47 of 50 (30 of 30 over all years, 17 of 20 on the new portal). Holds.
  - Canada, request for information by words (new portal): 33 of 50. Caveat, shown as PARTIAL.
  - Australia, planned procurement: 42 of 51 (21 of 30 with the exact agency name). Caveat, shown as PARTIAL, mainly for the short and incomplete plan list.
  - Canada, cancelled call (new portal): 38 of 40. Caveat for the date: the cancellation day is not public. Its 60 pairs are not in the pairs file.
  - Trap (a), tender list with a few early rows: the lists behind the word cards start evenly (DHS notices 1 Oct 2020, Doffin 2 Jan 2023, AusTender approaches 2023, Canada new portal 8 Aug 2022). Our own counts with random days inside the list period agree with the bench: United States 4.1% against 4.1%, Norway 5.3% against 6.7%, Canada words 5.3% against 6.2%. The CanadaBuys full list has 5 stray rows from 2010 and 2011 and the World Bank list grows over the years; on both the verdict rests on the printed number, not on random days.
  - Trap (b), first sighting: only the Australia card dates a signal by its first sighting (caveat). United States records are dated by the publish date in the record; for 291 of the 418 hits an archived copy is earlier than the notice.
  - Trap (c), wrong purchase behind a hit: 3 wrong hit bundles of the 540-day United States title card were removed (W4CO-US-0042, 0046, 0069).
- Persons, second pass: labelled contact names were removed from the text of the four CanadaBuys list files (334 rows changed in each full file). Names inside running text of public notices may remain in the lists; none is in the report, the pairs file or the readable bundle files.
- Bench limits met: the "any three of four words" United States file ran out of memory on the bench machine twice (whole, and its Coast Guard half). The three-rarest-words file is the scored version.
- Crawling: one batch of 150 SAM.gov page fetches ran four at a time at 20:47 UTC, before the one-request-at-a-time rule of 20:50. Everything after that ran one request at a time, at least 1 second apart. CanadaBuys answered HTTP 403 for 115 of 317 notice pages; those bundle sides use the row of the open CSV file.

## Not done

- Vietnam: no complete notice list. Japan national register before 2026: not readable.
- The all-agency SAM.gov list, the AusTender contract notices and the Taiwan award list have no rule of ours yet.
- The US title-rule hits were read as a sample of 80, not one by one (see the US section).
