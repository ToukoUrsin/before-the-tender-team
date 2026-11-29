# PARTIAL: New Zealand: future procurement opportunities on GETS, other

**Idea.** New Zealand agencies publish a "Future Procurement Opportunity" (FPO) on GETS to warn the market of a tender to come; when the tender is published the agency links it on the FPO page as a related tender.
**Rule.** If a New Zealand agency publishes a future procurement opportunity on GETS, expect the tender that GETS links to it as a related tender within 365 days of the day the opportunity became public.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** GETS (New Zealand Government Electronic Tenders Service), future procurement opportunities

**Verdict: PARTIAL.** fails: complete tender list (only matched tenders exist for this source: no baseline)

| | |
|---|---|
| Signals | 140 in the file, 72 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 38%: 27 of 72 (95% interval 27% to 49%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | n/a (0 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | n/a |
| Placebo: the code in a notice on or before the signal date | 3 of 55 codes ever seen in a notice |
| Lead time (signal to tender) | median 31.0 days; middle half 17.0 to 72.5; 56% at least 30 days ahead (n=27) |
| Real tenders in scope | 84; caught 52 (62%); missed 32 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 93 | 38% (35) | 60% (50 of 84) | n/a |
| balanced | 365 | 72 | 38% (27) | 62% (52 of 84) | n/a |
| wide | 730 | 45 | 29% (13) | 63% (53 of 84) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- FAIL **complete tender list**: only matched tenders exist for this source: no baseline
- PASS **enough signals**: 72 scoreable signals (need 30)
- PASS **hit rate**: 38%, 95% interval 27% to 49% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 2 of 52 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: 101 of 140 dates are estimates; scored 7 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 3.8% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 31.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-02-26: before 34% (17 of 50), after 45% (10 of 22)

## Leakage
- Signals with any linked tender: 52. Tender on or before the signal (and none after): 2. Same procedure as the signal: 0. Share not ahead: 3.8%.
- Hits inside 7 days: 5 (18%). Signals dated by an archive copy or an estimate: 140. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 55; already in a notice on or before the signal date: 3; only ever in awards, direct awards or prior notices (no call): 3.

## Out of time
- cut 2025-02-26: before 34% (17 of 50), after 45% (10 of 22). Holds.

## Organisations
- 57 organisations in the signals, 39 found as buyers in the corpus (38 exact name, 0 by name inside name, 1 by key words, 0 by national id); 18 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-02-13: Criminal Cases Review Commission, Specialist Advisory including Investigators, Lawyers, Psychiatrists / Clinical Psychologists, Forensic Scientists and Pathologists and Forensic IT Specialists | 80101500 - Business and corporate management consultation services 80120000 - Le | open Q1 2021 | indicative release Q1 2021 | value $1M -  (23941560). [source](https://www.gets.govt.nz/CCRC/ExternalTenderDetails.htm?id=23941560)  
  **Predicted** If a New Zealand agency publishes a future procurement opportunity on GETS, expect the tender that GETS links to it as a related tender within 365 days of the day the opportunity became public. Window closes 2022-02-13.  
  **Happened** 2021-03-01, 16 days later: Criminal Cases Review Commission, ROI: Specialist Advisory including Investigators, Lawyers, Psychiatrists / Clinical Psychologists, Forensic Scientists and Pathologists and Forensic IT Specialists. [gets-nz:24027981](https://www.gets.govt.nz/CCRC/ExternalTenderDetails.htm?id=24027981)
- **Saw** 2021-02-13: Callaghan Innovation, Future Operating Model Implementation - Ways of Working (Phase 3) | 80100000 - Management advisory services 80160000 - Business administration servi | open Q1 2021 | indicative release Q1 2021 | value $500K - $1M | Confirmed (23941029). [source](https://www.gets.govt.nz/CI/ExternalTenderDetails.htm?id=23941029)  
  **Predicted** If a New Zealand agency publishes a future procurement opportunity on GETS, expect the tender that GETS links to it as a related tender within 365 days of the day the opportunity became public. Window closes 2022-02-13.  
  **Happened** 2021-02-16, 3 days later: Callaghan Innovation, Future Operating Model Implementation - Ways of Working (Phase 3) - ROI. [gets-nz:23980029](https://www.gets.govt.nz/CI/ExternalTenderDetails.htm?id=23980029)
- **Saw** 2025-07-28: New Zealand Transport Agency (Waka Kotahi) - HISTORIC, Community Driver Testing Officer Services | 80000000 - Management and Business Professionals and Administrative Services 850 | open Q3 2025 | indicative release Q3 2025 | value - | Awaiting approval (32116043). [source](https://www.gets.govt.nz/NZTAHNO/ExternalTenderDetails.htm?id=32116043)  
  **Predicted** If a New Zealand agency publishes a future procurement opportunity on GETS, expect the tender that GETS links to it as a related tender within 365 days of the day the opportunity became public. Window closes 2026-07-28.  
  **Happened** 2025-08-28, 31 days later: New Zealand Transport Agency (Waka Kotahi) - HISTORIC, Community Driver Testing Officers and Support Services. [gets-nz:32373428](https://www.gets.govt.nz/NZTAHNO/ExternalTenderDetails.htm?id=32373428)
- **Saw** 2025-09-17: Accident Compensation Corporation, Vocational Rehabilitation Services | 85000000 - Healthcare Services | open Q3 2025 | indicative release Q1 2026 | value - | Confirmed (32449947). [source](https://www.gets.govt.nz/ACC/ExternalTenderDetails.htm?id=32449947)  
  **Predicted** If a New Zealand agency publishes a future procurement opportunity on GETS, expect the tender that GETS links to it as a related tender within 365 days of the day the opportunity became public. Window closes 2026-09-17.  
  **Happened** 2026-01-20, 125 days later: Accident Compensation Corporation, Vocational Rehabilitation Services. [gets-nz:33321183](https://www.gets.govt.nz/ACC/ExternalTenderDetails.htm?id=33321183)
- **Saw** 2025-10-12: Auckland Transport, ADVANCE NOTICE Takapuna Cycleway Connection | 81100000 - Professional engineering services | open Q4 2025 | indicative release Q4 2025 | value $500K - $1M | Awaiting approval (32690702). [source](https://www.gets.govt.nz/AT/ExternalTenderDetails.htm?id=32690702)  
  **Predicted** If a New Zealand agency publishes a future procurement opportunity on GETS, expect the tender that GETS links to it as a related tender within 365 days of the day the opportunity became public. Window closes 2026-10-12.  
  **Happened** 2025-12-04, 53 days later: Auckland Transport, Takapuna Cycling Connection – Single Stage Business Case (Part 1). [gets-nz:33162708](https://www.gets.govt.nz/AT/ExternalTenderDetails.htm?id=33162708)

Signals with no tender (false alarms): 2025-11-18 Health New Zealand (Te Whatu Ora) (32970635); 2023-01-26 NZ Health Partnerships Limited (26869098); 2023-11-08 Accident Compensation Corporation (28374035).
Tenders with no signal (misses): [gets-nz:35587403](https://www.gets.govt.nz/DOC/ExternalTenderDetails.htm?id=35587403) 2026-11-20; [gets-nz:35501509](https://www.gets.govt.nz/WSL/ExternalTenderDetails.htm?id=35501509) 2026-11-13; [gets-nz:35359312](https://www.gets.govt.nz/PNCC/ExternalTenderDetails.htm?id=35359312) 2026-10-30.

Corpus: 4,720,359 notices (2,120,847 calls), 2020-10-05 to 2026-11-27; plus lab/corpus_extra/w4pw-nz-gets-related-tenders.jsonl (119 tenders). Thresholds: lab/bench.py, top of file.
