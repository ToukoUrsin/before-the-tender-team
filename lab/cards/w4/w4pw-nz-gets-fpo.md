# PARTIAL: New Zealand: future procurement opportunities on GETS (all sectors)

**Idea.** New Zealand agencies publish a "Future Procurement Opportunity" (FPO) on GETS to warn the market of a tender to come; when the tender is published the agency links it on the FPO page as a related tender.
**Rule.** If a New Zealand agency publishes a future procurement opportunity on GETS, expect the tender that GETS links to it as a related tender within 365 days of the day the opportunity became public.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** GETS (New Zealand Government Electronic Tenders Service), future procurement opportunities

**Verdict: PARTIAL.** fails: complete tender list (only matched tenders exist for this source: no baseline)

| | |
|---|---|
| Signals | 326 in the file, 186 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 33%: 61 of 186 (95% interval 26% to 40%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | n/a (0 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | n/a |
| Placebo: the code in a notice on or before the signal date | 7 of 114 codes ever seen in a notice |
| Lead time (signal to tender) | median 32.0 days; middle half 16.0 to 88.0; 54% at least 30 days ahead (n=61) |
| Real tenders in scope | 111; caught 105 (95%); missed 6 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 220 | 33% (72) | 90% (100 of 111) | n/a |
| balanced | 365 | 186 | 33% (61) | 95% (105 of 111) | n/a |
| wide | 730 | 130 | 27% (35) | 96% (106 of 111) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- FAIL **complete tender list**: only matched tenders exist for this source: no baseline
- PASS **enough signals**: 186 scoreable signals (need 30)
- PASS **hit rate**: 33%, 95% interval 26% to 40% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 5 of 108 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: 223 of 326 dates are estimates; scored 7 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 4.6% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 32.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-11-02: before 27% (35 of 130), after 46% (26 of 56)

## Leakage
- Signals with any linked tender: 108. Tender on or before the signal (and none after): 5. Same procedure as the signal: 0. Share not ahead: 4.6%.
- Hits inside 7 days: 7 (12%). Signals dated by an archive copy or an estimate: 326. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 114; already in a notice on or before the signal date: 7; only ever in awards, direct awards or prior notices (no call): 6.

## Out of time
- cut 2024-11-02: before 27% (35 of 130), after 46% (26 of 56). Holds.

## Organisations
- 94 organisations in the signals, 56 found as buyers in the corpus (55 exact name, 0 by name inside name, 1 by key words, 0 by national id); 38 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-02-13: Criminal Cases Review Commission, Specialist Advisory including Investigators, Lawyers, Psychiatrists / Clinical Psychologists, Forensic Scientists and Pathologists and Forensic IT Specialists | 80101500 - Business and corporate management consultation services 80120000 - Le | open Q1 2021 | indicative release Q1 2021 | value $1M -  (23941560). [source](https://www.gets.govt.nz/CCRC/ExternalTenderDetails.htm?id=23941560)  
  **Predicted** If a New Zealand agency publishes a future procurement opportunity on GETS, expect the tender that GETS links to it as a related tender within 365 days of the day the opportunity became public. Window closes 2022-02-13.  
  **Happened** 2021-03-01, 16 days later: Criminal Cases Review Commission, ROI: Specialist Advisory including Investigators, Lawyers, Psychiatrists / Clinical Psychologists, Forensic Scientists and Pathologists and Forensic IT Specialists. [gets-nz:24027981](https://www.gets.govt.nz/CCRC/ExternalTenderDetails.htm?id=24027981)
- **Saw** 2022-01-10: Wellington Water Limited, Water Treatment Chemicals Supply | 12000000 - Chemicals including Bio Chemicals and Gas Materials | open Q4 2021 | indicative release Q1 2022 | value $10M - $25M | Confirmed (25258655). [source](https://www.gets.govt.nz/WWL/ExternalTenderDetails.htm?id=25258655)  
  **Predicted** If a New Zealand agency publishes a future procurement opportunity on GETS, expect the tender that GETS links to it as a related tender within 365 days of the day the opportunity became public. Window closes 2023-01-10.  
  **Happened** 2022-02-11, 32 days later: Wellington Water Limited, Water Treatment Chemicals Supply. [gets-nz:25408633](https://www.gets.govt.nz/WWL/ExternalTenderDetails.htm?id=25408633)
- **Saw** 2023-02-28: Health New Zealand (Te Whatu Ora), Healthy Homes Initiative | 85000000 - Healthcare Services 86000000 - Education and Training Services | open Q1 2023 | indicative release Q1 2023 | value - | Initial development (27007797). [source](https://web.archive.org/web/20230228001853/https://www.gets.govt.nz/FutureProcurementOpportunitiesIndex.htm)  
  **Predicted** If a New Zealand agency publishes a future procurement opportunity on GETS, expect the tender that GETS links to it as a related tender within 365 days of the day the opportunity became public. Window closes 2024-02-28.  
  **Happened** 2023-03-06, 6 days later: Health New Zealand (Te Whatu Ora), Healthy Homes Initiative Project 30512. [gets-nz:27041233](https://www.gets.govt.nz/HEALTHNZ/ExternalTenderDetails.htm?id=27041233)
- **Saw** 2025-03-17: Pharmaceutical Management Agency, Future Procurement Opportunity (FPO) – Supply of various vaccines and seasonal influenza vaccine | 42000000 - Medical Equipment and Accessories and Supplies 51000000 - Drugs and P | open Q1 2025 | indicative release Q2 2026 | value $50M - $100M | Initial development (31239774). [source](https://www.gets.govt.nz/PHARMAC/ExternalTenderDetails.htm?id=31239774)  
  **Predicted** If a New Zealand agency publishes a future procurement opportunity on GETS, expect the tender that GETS links to it as a related tender within 365 days of the day the opportunity became public. Window closes 2026-03-17.  
  **Happened** 2025-08-04, 140 days later: Pharmaceutical Management Agency, Request for Proposals (RFP) - Supply of Various Vaccines and Influenza Vaccine. [gets-nz:32178867](https://www.gets.govt.nz/PHARMAC/ExternalTenderDetails.htm?id=32178867)
- **Saw** 2025-05-24: Pharmaceutical Management Agency, Future Procurement Opportunity (FPO) – Supply of permanent coronary drug eluting stents under a market share arrangement | 42000000 - Medical Equipment and Accessories and Supplies | open Q2 2025 | indicative release Q3 2025 | value $10M - $25M | Initial development (31681233). [source](https://web.archive.org/web/20250524000349/https://www.gets.govt.nz/FutureProcurementOpportunitiesIndex.htm)  
  **Predicted** If a New Zealand agency publishes a future procurement opportunity on GETS, expect the tender that GETS links to it as a related tender within 365 days of the day the opportunity became public. Window closes 2026-05-24.  
  **Happened** 2025-08-20, 88 days later: Pharmaceutical Management Agency, Supply of Permanent Coronary Drug Eluting Stents under a market share arrangement. [gets-nz:32289372](https://www.gets.govt.nz/PHARMAC/ExternalTenderDetails.htm?id=32289372)

Signals with no tender (false alarms): 2025-08-05 Department of Internal Affairs (32172402); 2022-03-26 Capital and Coast District Health Board (25556556); 2024-04-12 Health New Zealand (Te Whatu Ora) (29140096).
Tenders with no signal (misses): [gets-nz:35143307](https://www.gets.govt.nz/HEALTHNZ/ExternalTenderDetails.htm?id=35143307) 2026-10-08; [gets-nz:34926159](https://www.gets.govt.nz/NZBS/ExternalTenderDetails.htm?id=34926159) 2026-09-14; [gets-nz:32656415](https://www.gets.govt.nz/HEALTHNZ/ExternalTenderDetails.htm?id=32656415) 2025-10-01.

Corpus: 4,720,359 notices (2,120,847 calls), 2020-10-05 to 2026-11-27; plus lab/corpus_extra/w4pw-nz-gets-related-tenders.jsonl (119 tenders). Thresholds: lab/bench.py, top of file.
