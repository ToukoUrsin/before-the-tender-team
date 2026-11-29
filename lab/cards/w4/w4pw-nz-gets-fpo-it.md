# PARTIAL: New Zealand: future procurement opportunities on GETS, it

**Idea.** New Zealand agencies publish a "Future Procurement Opportunity" (FPO) on GETS to warn the market of a tender to come; when the tender is published the agency links it on the FPO page as a related tender.
**Rule.** If a New Zealand agency publishes a future procurement opportunity on GETS, expect the tender that GETS links to it as a related tender within 365 days of the day the opportunity became public.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** GETS (New Zealand Government Electronic Tenders Service), future procurement opportunities

**Verdict: PARTIAL.** fails: complete tender list (only matched tenders exist for this source: no baseline); fails: the code is not in tenders before the signal (2 of 17 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)); fails: signal really ahead of the tender (12% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)); fails: lead time (median 18.0 days (need 30)); fails: holds after the cut date (cut 2022-10-30: before 38% (10 of 26), after 18% (2 of 11))

| | |
|---|---|
| Signals | 50 in the file, 37 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 32%: 12 of 37 (95% interval 20% to 49%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | n/a (0 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | n/a |
| Placebo: the code in a notice on or before the signal date | 3 of 20 codes ever seen in a notice |
| Lead time (signal to tender) | median 18.0 days; middle half 7.8 to 24.8; 17% at least 30 days ahead (n=12) |
| Real tenders in scope | 57; caught 15 (26%); missed 42 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 41 | 34% (14) | 26% (15 of 57) | n/a |
| balanced | 365 | 37 | 32% (12) | 26% (15 of 57) | n/a |
| wide | 730 | 31 | 39% (12) | 26% (15 of 57) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- FAIL **complete tender list**: only matched tenders exist for this source: no baseline
- PASS **enough signals**: 37 scoreable signals (need 30)
- PASS **hit rate**: 32%, 95% interval 20% to 49% (lower end must reach 10%)
- FAIL **the code is not in tenders before the signal**: 2 of 17 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: 40 of 50 dates are estimates; scored 7 days later, the latest day they can have become public
- FAIL **signal really ahead of the tender**: 12% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 18.0 days (need 30)
- FAIL **holds after the cut date**: cut 2022-10-30: before 38% (10 of 26), after 18% (2 of 11)

## Leakage
- Signals with any linked tender: 17. Tender on or before the signal (and none after): 2. Same procedure as the signal: 0. Share not ahead: 12%.
- Hits inside 7 days: 1 (8.3%). Signals dated by an archive copy or an estimate: 50. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 20; already in a notice on or before the signal date: 3; only ever in awards, direct awards or prior notices (no call): 3.

## Out of time
- cut 2022-10-30: before 38% (10 of 26), after 18% (2 of 11). Does not hold.

## Organisations
- 28 organisations in the signals, 22 found as buyers in the corpus (22 exact name, 0 by name inside name, 0 by key words, 0 by national id); 6 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2020-10-07: Callaghan Innovation, Intranet Replacement | 43230000 - Software | open Q3 2020 | indicative release Q4 2020 | value - | Initial development (23376841). [source](https://www.gets.govt.nz/CI/ExternalTenderDetails.htm?id=23376841)  
  **Predicted** If a New Zealand agency publishes a future procurement opportunity on GETS, expect the tender that GETS links to it as a related tender within 365 days of the day the opportunity became public. Window closes 2021-10-07.  
  **Happened** 2020-11-03, 27 days later: Callaghan Innovation, Intranet Solution - RFP. [gets-nz:23550688](https://www.gets.govt.nz/CI/ExternalTenderDetails.htm?id=23550688)
- **Saw** 2020-10-24: Crown Law Office, Legal Practice, Matter and Finance Management & Reporting System | 43231500 - Business function specific software 43231600 - Finance accounting and | open Q4 2020 | indicative release Q4 2020 | value - | Confirmed (23465313). [source](https://www.gets.govt.nz/CLO/ExternalTenderDetails.htm?id=23465313)  
  **Predicted** If a New Zealand agency publishes a future procurement opportunity on GETS, expect the tender that GETS links to it as a related tender within 365 days of the day the opportunity became public. Window closes 2021-10-24.  
  **Happened** 2020-11-09, 16 days later: Crown Law Office, Legal Practice, Matter and Finance Management & Reporting System. [gets-nz:23577198](https://www.gets.govt.nz/CLO/ExternalTenderDetails.htm?id=23577198)
- **Saw** 2020-11-05: Callaghan Innovation, Electronic Document and Records Management System (EDRMS) | 43230000 - Software | open Q4 2020 | indicative release Q4 2020 | value $250K - $500K | Initial development (23526938). [source](https://www.gets.govt.nz/CI/ExternalTenderDetails.htm?id=23526938)  
  **Predicted** If a New Zealand agency publishes a future procurement opportunity on GETS, expect the tender that GETS links to it as a related tender within 365 days of the day the opportunity became public. Window closes 2021-11-05.  
  **Happened** 2020-11-12, 7 days later: Callaghan Innovation, Electronic Document and Records Management System (EDRMS) - RFP. [gets-nz:23610220](https://www.gets.govt.nz/CI/ExternalTenderDetails.htm?id=23610220)
- **Saw** 2022-08-10: Tertiary Education Commission, Advance Notice of ROI then RFP for Managed Security Services | 43000000 - Information Technology Broadcasting and Telecommunications | open Q3 2022 | indicative release Q3 2022 | value - | Awaiting approval (26146856). [source](https://web.archive.org/web/20220810075849/https://www.gets.govt.nz/FutureProcurementOpportunitiesIndex.htm)  
  **Predicted** If a New Zealand agency publishes a future procurement opportunity on GETS, expect the tender that GETS links to it as a related tender within 365 days of the day the opportunity became public. Window closes 2023-08-10.  
  **Happened** 2022-08-17, 7 days later: Tertiary Education Commission, ROI to shortlist for the Managed Security Services RFP. [gets-nz:26146149](https://www.gets.govt.nz/TEC/ExternalTenderDetails.htm?id=26146149)
- **Saw** 2023-07-14: Regional Software Holdings Limited, National EDMS for Regional Councils of New Zealand | 43000000 - Information Technology Broadcasting and Telecommunications | open Q3 2023 | indicative release Q3 2023 | value $10M - $25M | Initial development (27668485). [source](https://www.gets.govt.nz/RSHL/ExternalTenderDetails.htm?id=27668485)  
  **Predicted** If a New Zealand agency publishes a future procurement opportunity on GETS, expect the tender that GETS links to it as a related tender within 365 days of the day the opportunity became public. Window closes 2024-07-13.  
  **Happened** 2023-08-07, 24 days later: Regional Software Holdings Limited, National EDMS for Regional Councils of New Zealand. [gets-nz:27842957](https://www.gets.govt.nz/RSHL/ExternalTenderDetails.htm?id=27842957)

Signals with no tender (false alarms): 2025-08-05 Department of Internal Affairs (32172402); 2021-06-16 HealthSource New Zealand Limited (24406184); 2022-06-25 Parliamentary Service (25927831).
Tenders with no signal (misses): [gets-nz:35390174](https://www.gets.govt.nz/NZTAHNO/ExternalTenderDetails.htm?id=35390174) 2026-11-02; [gets-nz:35310469](https://www.gets.govt.nz/NZTAHNO/ExternalTenderDetails.htm?id=35310469) 2026-10-23; [gets-nz:35271170](https://www.gets.govt.nz/MEDU/ExternalTenderDetails.htm?id=35271170) 2026-10-20.

Corpus: 4,720,359 notices (2,120,847 calls), 2020-10-05 to 2026-11-27; plus lab/corpus_extra/w4pw-nz-gets-related-tenders.jsonl (119 tenders). Thresholds: lab/bench.py, top of file.
