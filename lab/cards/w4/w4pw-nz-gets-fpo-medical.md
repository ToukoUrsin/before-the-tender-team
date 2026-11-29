# PARTIAL: New Zealand: future procurement opportunities on GETS, medical

**Idea.** New Zealand agencies publish a "Future Procurement Opportunity" (FPO) on GETS to warn the market of a tender to come; when the tender is published the agency links it on the FPO page as a related tender.
**Rule.** If a New Zealand agency publishes a future procurement opportunity on GETS, expect the tender that GETS links to it as a related tender within 365 days of the day the opportunity became public.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** GETS (New Zealand Government Electronic Tenders Service), future procurement opportunities

**Verdict: PARTIAL.** fails: complete tender list (only matched tenders exist for this source: no baseline); fails: enough signals (26 scoreable signals (need 30))

| | |
|---|---|
| Signals | 32 in the file, 26 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 38%: 10 of 26 (95% interval 22% to 57%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | n/a (0 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | n/a |
| Placebo: the code in a notice on or before the signal date | 1 of 13 codes ever seen in a notice |
| Lead time (signal to tender) | median 112.5 days; middle half 52.8 to 207.5; 100% at least 30 days ahead (n=10) |
| Real tenders in scope | 32; caught 12 (38%); missed 20 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 27 | 30% (8) | 28% (9 of 32) | n/a |
| balanced | 365 | 26 | 38% (10) | 38% (12 of 32) | n/a |
| wide | 730 | 18 | 28% (5) | 38% (12 of 32) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- FAIL **complete tender list**: only matched tenders exist for this source: no baseline
- FAIL **enough signals**: 26 scoreable signals (need 30)
- PASS **hit rate**: 38%, 95% interval 22% to 57% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 1 of 13 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **signal dates are public dates**: 22 of 32 dates are estimates; scored 7 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 7.7% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 112.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-06-15: before 25% (4 of 16), after 60% (6 of 10)

## Leakage
- Signals with any linked tender: 13. Tender on or before the signal (and none after): 1. Same procedure as the signal: 0. Share not ahead: 7.7%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 32. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 13; already in a notice on or before the signal date: 1; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2024-06-15: before 25% (4 of 16), after 60% (6 of 10). Holds.

## Organisations
- 12 organisations in the signals, 7 found as buyers in the corpus (6 exact name, 0 by name inside name, 1 by key words, 0 by national id); 5 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-09-25: HealthSource New Zealand Limited, ENT & Ophthalmology Microscopes for Northern Region DHBs | 42000000 - Medical Equipment and Accessories and Supplies 85000000 - Healthcare  | open Q3 2021 | indicative release Q4 2021 | value - | Initial development (24851635). [source](https://www.gets.govt.nz/HA/ExternalTenderDetails.htm?id=24851635)  
  **Predicted** If a New Zealand agency publishes a future procurement opportunity on GETS, expect the tender that GETS links to it as a related tender within 365 days of the day the opportunity became public. Window closes 2022-09-25.  
  **Happened** 2021-11-05, 41 days later: HealthSource New Zealand Limited, Appointment of Suppliers to the Panel for the supply of Surgical Microscopes and Maintenance Services to Northern Region District Health Boards (NRDHBs). [gets-nz:25060139](https://www.gets.govt.nz/HA/ExternalTenderDetails.htm?id=25060139)
- **Saw** 2024-08-16: Pharmaceutical Management Agency, Future Procurement Opportunity (FPO) - Supply of Bevacizumab | 51000000 - Drugs and Pharmaceutical Products | open Q3 2024 | indicative release Q3 2024 | value $5M - $10M | Initial development (29939939). [source](https://web.archive.org/web/20240816015335/https://www.gets.govt.nz/FutureProcurementOpportunitiesIndex.htm)  
  **Predicted** If a New Zealand agency publishes a future procurement opportunity on GETS, expect the tender that GETS links to it as a related tender within 365 days of the day the opportunity became public. Window closes 2025-08-16.  
  **Happened** 2024-09-18, 33 days later: Pharmaceutical Management Agency, Request for Tenders - Supply of Bevacizumab. [gets-nz:30182160](https://www.gets.govt.nz/PHARMAC/ExternalTenderDetails.htm?id=30182160)
- **Saw** 2025-03-17: Pharmaceutical Management Agency, Future Procurement Opportunity (FPO) – Supply of various vaccines and seasonal influenza vaccine | 42000000 - Medical Equipment and Accessories and Supplies 51000000 - Drugs and P | open Q1 2025 | indicative release Q2 2026 | value $50M - $100M | Initial development (31239774). [source](https://www.gets.govt.nz/PHARMAC/ExternalTenderDetails.htm?id=31239774)  
  **Predicted** If a New Zealand agency publishes a future procurement opportunity on GETS, expect the tender that GETS links to it as a related tender within 365 days of the day the opportunity became public. Window closes 2026-03-17.  
  **Happened** 2025-08-04, 140 days later: Pharmaceutical Management Agency, Request for Proposals (RFP) - Supply of Various Vaccines and Influenza Vaccine. [gets-nz:32178867](https://www.gets.govt.nz/PHARMAC/ExternalTenderDetails.htm?id=32178867)
- **Saw** 2025-07-12: Health New Zealand (Te Whatu Ora), Distribution of Urology, Ostomy, Continence (UOC) and Other Prescribed Medical Consumables to patients in the community | 42140000 - Patient care and treatment products and supplies | open Q3 2025 | indicative release Q4 2025 | value $25M - $50M | Initial development (31997954). [source](https://www.gets.govt.nz/HEALTHNZ/ExternalTenderDetails.htm?id=31997954)  
  **Predicted** If a New Zealand agency publishes a future procurement opportunity on GETS, expect the tender that GETS links to it as a related tender within 365 days of the day the opportunity became public. Window closes 2026-07-12.  
  **Happened** 2025-10-21, 101 days later: Health New Zealand (Te Whatu Ora), Distribution of Urology, Ostomy, Continence (UOC) and Other Prescribed Medical Consumables to patients in the community. [gets-nz:32824313](https://www.gets.govt.nz/HEALTHNZ/ExternalTenderDetails.htm?id=32824313)
- **Saw** 2025-09-02: Pharmaceutical Management Agency, Supply of Prostate Cancer Medicines | 51000000 - Drugs and Pharmaceutical Products | open Q3 2025 | indicative release Q2 2026 | value $50M - $100M | Initial development (32362872). [source](https://www.gets.govt.nz/PHARMAC/ExternalTenderDetails.htm?id=32362872)  
  **Predicted** If a New Zealand agency publishes a future procurement opportunity on GETS, expect the tender that GETS links to it as a related tender within 365 days of the day the opportunity became public. Window closes 2026-09-02.  
  **Happened** 2026-07-02, 303 days later: Pharmaceutical Management Agency, Request for Proposals - Supply of abiraterone and novel androgen receptor inhibitors (nARIs). [gets-nz:34408606](https://www.gets.govt.nz/PHARMAC/ExternalTenderDetails.htm?id=34408606)

Signals with no tender (false alarms): 2020-10-07 Hutt Valley District Health Board (23369168); 2022-03-03 Capital and Coast District Health Board (25459432); 2023-06-06 Pharmaceutical Management Agency (27480196).
Tenders with no signal (misses): [gets-nz:35143307](https://www.gets.govt.nz/HEALTHNZ/ExternalTenderDetails.htm?id=35143307) 2026-10-08; [gets-nz:34652993](https://www.gets.govt.nz/HEALTHNZ/ExternalTenderDetails.htm?id=34652993) 2026-08-11; [gets-nz:33648267](https://www.gets.govt.nz/HEALTHNZ/ExternalTenderDetails.htm?id=33648267) 2026-03-05.

Corpus: 4,720,359 notices (2,120,847 calls), 2020-10-05 to 2026-11-27; plus lab/corpus_extra/w4pw-nz-gets-related-tenders.jsonl (119 tenders). Thresholds: lab/bench.py, top of file.
