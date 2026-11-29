# PARTIAL: New Zealand: future procurement opportunities on GETS, medical and lab together

**Idea.** New Zealand agencies publish a "Future Procurement Opportunity" (FPO) on GETS to warn the market of a tender to come; when the tender is published the agency links it on the FPO page as a related tender.
**Rule.** If a New Zealand agency publishes a future procurement opportunity on GETS, expect the tender that GETS links to it as a related tender within 365 days of the day the opportunity became public.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** GETS (New Zealand Government Electronic Tenders Service), future procurement opportunities

**Verdict: PARTIAL.** fails: complete tender list (only matched tenders exist for this source: no baseline)

| | |
|---|---|
| Signals | 44 in the file, 35 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 34%: 12 of 35 (95% interval 21% to 51%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | n/a (0 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | n/a |
| Placebo: the code in a notice on or before the signal date | 1 of 16 codes ever seen in a notice |
| Lead time (signal to tender) | median 94.5 days; middle half 38.2 to 162.5; 83% at least 30 days ahead (n=12) |
| Real tenders in scope | 43; caught 15 (35%); missed 28 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 36 | 28% (10) | 28% (12 of 43) | n/a |
| balanced | 365 | 35 | 34% (12) | 35% (15 of 43) | n/a |
| wide | 730 | 26 | 23% (6) | 35% (15 of 43) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- FAIL **complete tender list**: only matched tenders exist for this source: no baseline
- PASS **enough signals**: 35 scoreable signals (need 30)
- PASS **hit rate**: 34%, 95% interval 21% to 51% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 1 of 16 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: 30 of 44 dates are estimates; scored 7 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 6.2% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 94.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-06-15: before 21% (5 of 24), after 64% (7 of 11)

## Leakage
- Signals with any linked tender: 16. Tender on or before the signal (and none after): 1. Same procedure as the signal: 0. Share not ahead: 6.2%.
- Hits inside 7 days: 1 (8.3%). Signals dated by an archive copy or an estimate: 44. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 16; already in a notice on or before the signal date: 1; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2024-06-15: before 21% (5 of 24), after 64% (7 of 11). Holds.

## Organisations
- 16 organisations in the signals, 10 found as buyers in the corpus (9 exact name, 0 by name inside name, 1 by key words, 0 by national id); 6 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-08-19: Pharmaceutical Management Agency, Future Procurement Opportunity (FPO) - Supply of transdermal oestradiol product(s) | 51000000 - Drugs and Pharmaceutical Products | open Q3 2023 | indicative release Q2 2024 | value $1M - $5M | Initial development (27882850). [source](https://www.gets.govt.nz/PHARMAC/ExternalTenderDetails.htm?id=27882850)  
  **Predicted** If a New Zealand agency publishes a future procurement opportunity on GETS, expect the tender that GETS links to it as a related tender within 365 days of the day the opportunity became public. Window closes 2024-08-18.  
  **Happened** 2024-04-05, 230 days later: Pharmaceutical Management Agency, Request for Proposals (RFP) - Supply of oestradiol gel. [gets-nz:29136389](https://www.gets.govt.nz/PHARMAC/ExternalTenderDetails.htm?id=29136389)
- **Saw** 2024-05-06: Ministry of Defence, Future Procurement Opportunity - Ministry of Defence - ASMP Training Device Qualification Solution | 41000000 - Laboratory and Measuring and Observing and Testing Equipment 46200000 | open Q2 2024 | indicative release Q2 2024 | value - | Awaiting approval (29315887). [source](https://web.archive.org/web/20240506020215/https://www.gets.govt.nz/FutureProcurementOpportunitiesIndex.htm)  
  **Predicted** If a New Zealand agency publishes a future procurement opportunity on GETS, expect the tender that GETS links to it as a related tender within 365 days of the day the opportunity became public. Window closes 2025-05-06.  
  **Happened** 2024-05-22, 16 days later: Ministry of Defence, Ministry of Defence - ASMP Training Device Qualification Solution. [gets-nz:29448983](https://www.gets.govt.nz/MD/ExternalTenderDetails.htm?id=29448983)
- **Saw** 2024-08-16: Pharmaceutical Management Agency, Future Procurement Opportunity (FPO) - Supply of Bevacizumab | 51000000 - Drugs and Pharmaceutical Products | open Q3 2024 | indicative release Q3 2024 | value $5M - $10M | Initial development (29939939). [source](https://web.archive.org/web/20240816015335/https://www.gets.govt.nz/FutureProcurementOpportunitiesIndex.htm)  
  **Predicted** If a New Zealand agency publishes a future procurement opportunity on GETS, expect the tender that GETS links to it as a related tender within 365 days of the day the opportunity became public. Window closes 2025-08-16.  
  **Happened** 2024-09-18, 33 days later: Pharmaceutical Management Agency, Request for Tenders - Supply of Bevacizumab. [gets-nz:30182160](https://www.gets.govt.nz/PHARMAC/ExternalTenderDetails.htm?id=30182160)
- **Saw** 2025-03-17: Pharmaceutical Management Agency, Future Procurement Opportunity (FPO) – Supply of various vaccines and seasonal influenza vaccine | 42000000 - Medical Equipment and Accessories and Supplies 51000000 - Drugs and P | open Q1 2025 | indicative release Q2 2026 | value $50M - $100M | Initial development (31239774). [source](https://www.gets.govt.nz/PHARMAC/ExternalTenderDetails.htm?id=31239774)  
  **Predicted** If a New Zealand agency publishes a future procurement opportunity on GETS, expect the tender that GETS links to it as a related tender within 365 days of the day the opportunity became public. Window closes 2026-03-17.  
  **Happened** 2025-08-04, 140 days later: Pharmaceutical Management Agency, Request for Proposals (RFP) - Supply of Various Vaccines and Influenza Vaccine. [gets-nz:32178867](https://www.gets.govt.nz/PHARMAC/ExternalTenderDetails.htm?id=32178867)
- **Saw** 2025-05-24: Pharmaceutical Management Agency, Future Procurement Opportunity (FPO) – Supply of permanent coronary drug eluting stents under a market share arrangement | 42000000 - Medical Equipment and Accessories and Supplies | open Q2 2025 | indicative release Q3 2025 | value $10M - $25M | Initial development (31681233). [source](https://web.archive.org/web/20250524000349/https://www.gets.govt.nz/FutureProcurementOpportunitiesIndex.htm)  
  **Predicted** If a New Zealand agency publishes a future procurement opportunity on GETS, expect the tender that GETS links to it as a related tender within 365 days of the day the opportunity became public. Window closes 2026-05-24.  
  **Happened** 2025-08-20, 88 days later: Pharmaceutical Management Agency, Supply of Permanent Coronary Drug Eluting Stents under a market share arrangement. [gets-nz:32289372](https://www.gets.govt.nz/PHARMAC/ExternalTenderDetails.htm?id=32289372)

Signals with no tender (false alarms): 2020-10-20 HealthSource New Zealand Limited (23444012); 2021-09-09 Pharmaceutical Management Agency (24782287); 2021-10-27 Wairarapa District Health Board (24996407).
Tenders with no signal (misses): [gets-nz:35390174](https://www.gets.govt.nz/NZTAHNO/ExternalTenderDetails.htm?id=35390174) 2026-11-02; [gets-nz:35310469](https://www.gets.govt.nz/NZTAHNO/ExternalTenderDetails.htm?id=35310469) 2026-10-23; [gets-nz:35143307](https://www.gets.govt.nz/HEALTHNZ/ExternalTenderDetails.htm?id=35143307) 2026-10-08.

Corpus: 4,720,359 notices (2,120,847 calls), 2020-10-05 to 2026-11-27; plus lab/corpus_extra/w4pw-nz-gets-related-tenders.jsonl (119 tenders). Thresholds: lab/bench.py, top of file.
