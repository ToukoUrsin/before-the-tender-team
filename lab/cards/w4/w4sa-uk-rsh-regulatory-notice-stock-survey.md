# PARTIAL: England: regulatory notice from the Regulator of Social Housing for a consumer standard breach (2021 to March 2024) -> stock condition survey or housing improvement consultancy notice

**Idea.** Before the 2024 grading regime the housing regulator published a regulatory notice when a council or housing association breached the consumer (home) standard, mostly overdue fire, electrical, gas, asbestos and water safety checks or non-decent homes. Same rule as the failed-grade signal, tested on the older list.
**Rule.** If the Regulator of Social Housing publishes a regulatory notice for a consumer standard breach, expect a notice (open call, planning notice or award) from that landlord whose title names stock condition or HHSRS surveys, asset inspections, decent homes, or housing improvement, transformation, compliance or regulatory consultancy within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Regulator of Social Housing: archived regulatory judgements and notices table (gov.uk, published 27 Jun 2024)

**Verdict: PARTIAL.** fails: hit rate (10%, 95% interval 3.5% to 26% (lower end must reach 10%)); fails: beats the same organisations on random days (lift 2.34 (95% interval 0.37 to 14.85) over a baseline of 3.3%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 1.06 (95% interval 0.26 to 4.38) over a baseline of 9.3%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 31 in the file, 30 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 10%: 3 of 30 (95% interval 3.5% to 26%) |
| Baseline 1: same organisations, random days away from the signal's own window | 3.3% (organisation level; after the signal: 10%; n=30) |
| Baseline 2: matched organisations without the signal | 9.3% (9 control organisations) |
| Same organisations, same length of time just before the signal | 3.3% |
| Lift over random days | 2.34 (95% interval 0.37 to 14.85) |
| Lift over matched organisations | 1.06 (95% interval 0.26 to 4.38) |
| Lead time (signal to tender) | median 303.0 days; middle half 197.5 to 317.5; 100% at least 30 days ahead (n=3) |
| Real tenders in scope | 21; caught 5 (24%); missed 16 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 30 | 3.3% (1) | 9.5% (2 of 21) | 1.10 |
| balanced | 365 | 30 | 10% (3) | 24% (5 of 21) | 2.34 |
| wide | 540 | 30 | 13% (4) | 38% (8 of 21) | 4.32 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 30 scoreable signals (need 30)
- FAIL **hit rate**: 10%, 95% interval 3.5% to 26% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 2.34 (95% interval 0.37 to 14.85) over a baseline of 3.3%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.06 (95% interval 0.26 to 4.38) over a baseline of 9.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 303.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-01-30: before 10% (2 of 20), after 10% (1 of 10)

## Leakage
- Signals with any linked tender: 6. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-01-30: before 10% (2 of 20), after 10% (1 of 10). Holds.

## Organisations
- 31 organisations in the signals, 30 found as buyers in the corpus (30 exact name, 0 by name inside name, 0 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-05-25: East Suffolk Council, Regulator of Social Housing regulatory notice: breach of the consumer standards and rent standard (RSHN-5070-2022-05-25). [source](https://www.gov.uk/government/publications/archived-regulatory-judgements-and-notices-table)  
  **Predicted** If the Regulator of Social Housing publishes a regulatory notice for a consumer standard breach, expect a notice (open call, planning notice or award) from that landlord whose title names stock condition or HHSRS surveys, asset inspections, decent homes, or housing improvement, transformation, compliance or regulatory consultancy within 365 days. Window closes 2023-05-25.  
  **Happened** 2023-03-24, 303 days later: East Suffolk Council, Stock Condition Surveys. [cf:ocds-b5fd17-94ed383e-80ba-4e70-8038-32d740febeef](https://www.contractsfinder.service.gov.uk/Published/OCDS/Record/ocds-b5fd17-94ed383e-80ba-4e70-8038-32d740febeef)
- **Saw** 2022-12-15: Rochdale Boroughwide Housing Limited, Regulator of Social Housing regulatory notice: breach of the consumer standards (RSHN-4607-2022-12-15). [source](https://www.gov.uk/government/publications/archived-regulatory-judgements-and-notices-table)  
  **Predicted** If the Regulator of Social Housing publishes a regulatory notice for a consumer standard breach, expect a notice (open call, planning notice or award) from that landlord whose title names stock condition or HHSRS surveys, asset inspections, decent homes, or housing improvement, transformation, compliance or regulatory consultancy within 365 days. Window closes 2023-12-15.  
  **Happened** 2023-03-17, 92 days later: Rochdale Boroughwide Housing Limited, ITT for the Provision of RBH Stock Condition Survey and Cost Validation Report. [fts:ocds-h6vhtk-03b409](https://www.find-tender.service.gov.uk/api/1.0/ocdsRecordPackages/ocds-h6vhtk-03b409)
- **Saw** 2024-03-26: London Borough of Lewisham, Regulator of Social Housing regulatory notice: breach of the consumer standards (RSHN-00AZ-2024-03-26). [source](https://www.gov.uk/government/publications/archived-regulatory-judgements-and-notices-table)  
  **Predicted** If the Regulator of Social Housing publishes a regulatory notice for a consumer standard breach, expect a notice (open call, planning notice or award) from that landlord whose title names stock condition or HHSRS surveys, asset inspections, decent homes, or housing improvement, transformation, compliance or regulatory consultancy within 365 days. Window closes 2025-03-26.  
  **Happened** 2025-02-21, 332 days later: London Borough of Lewisham, School Minor Works Programme 2025 - Professional Services and Condition Survey. [cf:ocds-b5fd17-2cc223ee-692a-4e9b-92a3-f53504fa369e](https://www.contractsfinder.service.gov.uk/Published/OCDS/Record/ocds-b5fd17-2cc223ee-692a-4e9b-92a3-f53504fa369e)

Signals with no tender (false alarms): 2021-02-17 South Kesteven District Council (RSHN-32UG-2021-02-17); 2022-05-11 London Borough of Ealing (RSHN-00AJ-2022-05-11); 2023-03-06 London Borough of Haringey (RSHN-00AP-2023-03-06).
Tenders with no signal (misses): [fts:ocds-h6vhtk-07b3e8](https://www.find-tender.service.gov.uk/api/1.0/ocdsRecordPackages/ocds-h6vhtk-07b3e8) 2026-11-05; [fts:ocds-h6vhtk-07b562](https://www.find-tender.service.gov.uk/api/1.0/ocdsRecordPackages/ocds-h6vhtk-07b562) 2026-11-05; [fts:ocds-h6vhtk-069d1e](https://www.find-tender.service.gov.uk/api/1.0/ocdsRecordPackages/ocds-h6vhtk-069d1e) 2026-05-20.

Corpus: 4,720,359 notices (2,120,847 calls), 2016-12-06 to 2026-11-26; plus lab/corpus_extra/w4sa-uk-rsh-notice-landlord-housing-notices.jsonl (3683 tenders). Thresholds: lab/bench.py, top of file.
