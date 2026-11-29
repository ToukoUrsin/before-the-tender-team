# PARTIAL: New Zealand: future procurement opportunities dated by an archive copy

**Idea.** New Zealand agencies publish a "Future Procurement Opportunity" (FPO) on GETS to warn the market of a tender to come; when the tender is published the agency links it on the FPO page as a related tender.
**Rule.** If a New Zealand agency publishes a future procurement opportunity on GETS, expect the tender that GETS links to it as a related tender within 365 days of the day the opportunity became public.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** GETS (New Zealand Government Electronic Tenders Service), future procurement opportunities

**Verdict: PARTIAL.** fails: complete tender list (only matched tenders exist for this source: no baseline); fails: lead time (median 28.5 days (need 30))

| | |
|---|---|
| Signals | 103 in the file, 57 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 42%: 24 of 57 (95% interval 30% to 55%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | n/a (0 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | n/a |
| Placebo: the code in a notice on or before the signal date | 0 of 34 codes ever seen in a notice |
| Lead time (signal to tender) | median 28.5 days; middle half 13.8 to 71.5; 50% at least 30 days ahead (n=24) |
| Real tenders in scope | 78; caught 33 (42%); missed 45 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 70 | 43% (30) | 40% (31 of 78) | n/a |
| balanced | 365 | 57 | 42% (24) | 42% (33 of 78) | n/a |
| wide | 730 | 29 | 34% (10) | 42% (33 of 78) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- FAIL **complete tender list**: only matched tenders exist for this source: no baseline
- PASS **enough signals**: 57 scoreable signals (need 30)
- PASS **hit rate**: 42%, 95% interval 30% to 55% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 0 of 33 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 28.5 days (need 30)
- PASS **holds after the cut date**: cut 2025-03-26: before 38% (15 of 40), after 53% (9 of 17)

## Leakage
- Signals with any linked tender: 33. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 5 (21%). Signals dated by an archive copy or an estimate: 103. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 34; already in a notice on or before the signal date: 0; only ever in awards, direct awards or prior notices (no call): 1.

## Out of time
- cut 2025-03-26: before 38% (15 of 40), after 53% (9 of 17). Holds.

## Organisations
- 41 organisations in the signals, 31 found as buyers in the corpus (30 exact name, 0 by name inside name, 1 by key words, 0 by national id); 10 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-03-20: Callaghan Innovation, Lean Consultancy Services Panel - Generation Two. Future Procurement Opportunity (FPO) | 80100000 - Management advisory services 80160000 - Business administration servi | open Q1 2021 | indicative release Q1 2021 | value - | Confirmed (24103078). [source](https://web.archive.org/web/20210320220211/https://www.gets.govt.nz/FutureProcurementOpportunitiesIndex.htm)  
  **Predicted** If a New Zealand agency publishes a future procurement opportunity on GETS, expect the tender that GETS links to it as a related tender within 365 days of the day the opportunity became public. Window closes 2022-03-20.  
  **Happened** 2021-04-16, 27 days later: Callaghan Innovation, Lean Consultancy Services Panel - Generation Two. Request for Proposals (RFP). [gets-nz:24156495](https://www.gets.govt.nz/CI/ExternalTenderDetails.htm?id=24156495)
- **Saw** 2021-04-20: Callaghan Innovation, Intangible Asset (IA) Strategy Consultancy Services - FPO | 80100000 - Management advisory services 80121600 - Business law services 8016000 | open Q2 2021 | indicative release Q2 2021 | value - | Confirmed (24219013). [source](https://web.archive.org/web/20210420094953/https://www.gets.govt.nz/FutureProcurementOpportunitiesIndex.htm)  
  **Predicted** If a New Zealand agency publishes a future procurement opportunity on GETS, expect the tender that GETS links to it as a related tender within 365 days of the day the opportunity became public. Window closes 2022-04-20.  
  **Happened** 2021-04-23, 3 days later: Callaghan Innovation, Intangible Asset (IA) Strategy Consultancy Services - RFP. [gets-nz:24236003](https://www.gets.govt.nz/CI/ExternalTenderDetails.htm?id=24236003)
- **Saw** 2022-08-10: Tertiary Education Commission, Advance Notice of ROI then RFP for Managed Security Services | 43000000 - Information Technology Broadcasting and Telecommunications | open Q3 2022 | indicative release Q3 2022 | value - | Awaiting approval (26146856). [source](https://web.archive.org/web/20220810075849/https://www.gets.govt.nz/FutureProcurementOpportunitiesIndex.htm)  
  **Predicted** If a New Zealand agency publishes a future procurement opportunity on GETS, expect the tender that GETS links to it as a related tender within 365 days of the day the opportunity became public. Window closes 2023-08-10.  
  **Happened** 2022-08-17, 7 days later: Tertiary Education Commission, ROI to shortlist for the Managed Security Services RFP. [gets-nz:26146149](https://www.gets.govt.nz/TEC/ExternalTenderDetails.htm?id=26146149)
- **Saw** 2023-03-31: Māori Health Authority - Te Aka Whai Ora, Kaupapa Māori Prevention and Minimisation of Gambling Harm Services | 85000000 - Healthcare Services | open Q1 2023 | indicative release Q3 2023 | value $5M - $10M | Initial development (27174944). [source](https://web.archive.org/web/20230331055422/https://www.gets.govt.nz/FutureProcurementOpportunitiesIndex.htm)  
  **Predicted** If a New Zealand agency publishes a future procurement opportunity on GETS, expect the tender that GETS links to it as a related tender within 365 days of the day the opportunity became public. Window closes 2024-03-30.  
  **Happened** 2023-07-26, 117 days later: Māori Health Authority - Te Aka Whai Ora, Māori Specific Preventing and Minimising Gambling harm – Clinical and Public Health Services. [gets-nz:27774772](https://www.gets.govt.nz/MHA/ExternalTenderDetails.htm?id=27774772)
- **Saw** 2025-02-03: KiwiRail Group, Wellington Metro Upgrade Programme - Procurement Pipeline | 72000000 - Building and Facility Construction and Maintenance Services 78110000  | open Q1 2025 | indicative release Q3 2025 | value $100M + | Initial development (30972786). [source](https://web.archive.org/web/20250203080821/https://www.gets.govt.nz/FutureProcurementOpportunitiesIndex.htm)  
  **Predicted** If a New Zealand agency publishes a future procurement opportunity on GETS, expect the tender that GETS links to it as a related tender within 365 days of the day the opportunity became public. Window closes 2026-02-03.  
  **Happened** 2025-04-10, 66 days later: KiwiRail Group, Regional Rail Lotted Interactive Procurement Opportunity - civil and track design services. [gets-nz:31381852](https://www.gets.govt.nz/KRG/ExternalTenderDetails.htm?id=31381852)

Signals with no tender (false alarms): 2025-08-05 Department of Internal Affairs (32172402); 2023-02-23 Health New Zealand (Te Whatu Ora) (26984777); 2025-01-13 Health New Zealand (Te Whatu Ora) (30866780).
Tenders with no signal (misses): [gets-nz:35709239](https://www.gets.govt.nz/DOC/ExternalTenderDetails.htm?id=35709239) 2026-11-27; [gets-nz:35587403](https://www.gets.govt.nz/DOC/ExternalTenderDetails.htm?id=35587403) 2026-11-20; [gets-nz:35464616](https://www.gets.govt.nz/DC/ExternalTenderDetails.htm?id=35464616) 2026-11-10.

Corpus: 4,720,359 notices (2,120,847 calls), 2020-10-05 to 2026-11-27; plus lab/corpus_extra/w4pw-nz-gets-related-tenders.jsonl (119 tenders). Thresholds: lab/bench.py, top of file.
