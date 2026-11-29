# PROVEN: Canada (federal), new portal: cancelled call for tenders, then a new call with the same solicitation number root

**Idea.** On the new federal portal a cancelled call comes back as a new posting under the same workspace or file number.
**Rule.** If a federal buyer cancels a call for tenders on the new portal and no other call with the same solicitation number root is public yet, expect a new call for tenders with the same solicitation number root within 365 days.
**Kind of demand.** re-tender. **Join.** exact identifier. **Source.** CanadaBuys tender notices, open data (calls for tenders with status Cancelled)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1595 in the file, 1152 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 42%: 483 of 1152 (95% interval 39% to 45%) |
| Baseline 1: same organisations, random days away from the signal's own window | 42% (organisation level; after the signal: 97%; n=1152) |
| Baseline 2: matched organisations without the signal | 14% (120 control organisations) |
| Same organisations, same length of time just before the signal | 99% |
| Lift over random days | 2.32 (95% interval 2.16 to 2.48) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 6.87 (95% interval 5.96 to 7.92) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 21 of 679 codes ever seen in a notice |
| Lead time (signal to tender) | median 39.0 days; middle half 20.0 to 83.5; 62% at least 30 days ahead (n=483) |
| Real tenders in scope | 26401; caught 718 (2.7%); missed 25683 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 1477 | 31% (458) | 2.0% (531 of 26401) | 2.18 |
| balanced | 365 | 1152 | 42% (483) | 2.7% (718 of 26401) | 2.32 |
| wide | 540 | 937 | 44% (409) | 2.8% (732 of 26401) | 2.40 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1152 scoreable signals (need 30)
- PASS **hit rate**: 42%, 95% interval 39% to 45% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 2 of 636 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 2.32 (95% interval 2.16 to 2.48) over a baseline of 42%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.2% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 39.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-09: before 44% (357 of 809), after 37% (126 of 343)

## Leakage
- Signals with any linked tender: 636. Tender on or before the signal (and none after): 1. Same procedure as the signal: 0. Share not ahead: 0.2%.
- Hits inside 7 days: 51 (11%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 679; already in a notice on or before the signal date: 21; only ever in awards, direct awards or prior notices (no call): 43.

## Out of time
- cut 2025-01-09: before 44% (357 of 809), after 37% (126 of 343). Holds.

## Organisations
- 160 organisations in the signals, 160 found as buyers in the corpus (160 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-01-19: Department of Public Works and Government Services (PSPC), EJ196-240698_Gounds Maintenance_DND Gatineau | call for tenders (Request for Proposal) cancelled; solicitation number WS4324156461, published 2023-11-29, closing date 2024-01-19 | UNSPSC 72000000 Building and Facility Construction and Maintenance Services; 72102905 Exterior grounds maintenance (WS4324156461). [source](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/ws4324156461-doc4324208022)  
  **Predicted** If a federal buyer cancels a call for tenders on the new portal and no other call with the same solicitation number root is public yet, expect a new call for tenders with the same solicitation number root within 365 days. Window closes 2025-01-18.  
  **Happened** 2024-04-11, 83 days later: Department of Public Works and Government Services (PSPC), EJ196-240698B_Gounds Maintenance_DND Gatineau. [canadabuys:WS4324156461-Doc4523044003](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/ws4324156461-doc4523044003)
- **Saw** 2024-03-11: Department of Public Works and Government Services (PSPC), W0134-23A001-24R019 Snow Clearing and Sanding Services CFB Cold Lake | call for tenders (Request for Proposal) cancelled; solicitation number WS4245597657, published 2024-02-19, closing date 2024-03-11 | UNSPSC 72102903 Snow removal services (WS4245597657). [source](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/ws4245597657-doc4245630347)  
  **Predicted** If a federal buyer cancels a call for tenders on the new portal and no other call with the same solicitation number root is public yet, expect a new call for tenders with the same solicitation number root within 365 days. Window closes 2025-03-11.  
  **Happened** 2024-08-28, 170 days later: Department of Public Works and Government Services (PSPC), W0134-23A001-24R019 Snow Clearing and Sanding Services - Cold Lake, AB - B. [canadabuys:WS4245597657-Doc4573006395](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/ws4245597657-doc4573006395)
- **Saw** 2025-02-13: Employment and Social Development, PSIB, Purchase of office furniture under the SA for Winnipeg | call for tenders (RFP against Supply Arrangement) cancelled; solicitation number 100027861, published 2025-01-30, closing date 2025-02-18 | UNSPSC 56101700 Office furniture (100027861). [source](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/cb-561-53029938)  
  **Predicted** If a federal buyer cancels a call for tenders on the new portal and no other call with the same solicitation number root is public yet, expect a new call for tenders with the same solicitation number root within 365 days. Window closes 2026-02-13.  
  **Happened** 2025-03-05, 20 days later: Employment and Social Development Canada, PSIB, Purchase of office furniture under the SA for Winnipeg MB. [canadabuys:cb-942-47287731](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/cb-942-47287731)
- **Saw** 2025-09-03: Department of Public Works and Government Services (PSPC), PR20181 - W3330-269747 - ElasticSearch for Department of National Defence | call for tenders (RFP against Supply Arrangement) cancelled; solicitation number WS5317629096, published 2025-08-20, closing date 2025-09-03 | UNSPSC 43230000 Software (WS5317629096). [source](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/ws5317629096-doc5317641511)  
  **Predicted** If a federal buyer cancels a call for tenders on the new portal and no other call with the same solicitation number root is public yet, expect a new call for tenders with the same solicitation number root within 365 days. Window closes 2026-09-03.  
  **Happened** 2025-09-09, 6 days later: Department of Public Works and Government Services (PSPC), PR20181 - W3330-269747 - ElasticSearch for Department of National Defence.v2. [canadabuys:WS5317629096-Doc5345875844](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/ws5317629096-doc5345875844)
- **Saw** 2025-10-16: Department of National Defence (DND), HEADSET | call for tenders (Request for Proposal) cancelled; solicitation number W8482-264077/A, published 2025-10-14, closing date 2025-10-29 | UNSPSC 43191600 Personal communications device accessories or parts (W8482-264077). [source](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/cb-267-98855974)  
  **Predicted** If a federal buyer cancels a call for tenders on the new portal and no other call with the same solicitation number root is public yet, expect a new call for tenders with the same solicitation number root within 365 days. Window closes 2026-10-16.  
  **Happened** 2025-11-24, 39 days later: Department of National Defence (DND), HEADSET. [canadabuys:cb-601-65062136](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/cb-601-65062136)

Signals with no tender (false alarms): 2023-02-12 Public Works and Government Services Canada (31034-208398); 2024-02-01 Correctional Service Canada (21820-23-0075); 2024-11-25 Department of Public Works and Government Services (PSPC) (WS4735918429).
Tenders with no signal (misses): [canadabuys:MX-243100906764](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/mx-243100906764) 2026-11-27; [canadabuys:WS5195525785-Doc6010822905](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/ws5195525785-doc6010822905) 2026-11-27; [canadabuys:WS5971608661-Doc6010681790](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/ws5971608661-doc6010681790) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2010-03-16 to 2026-11-28; plus lab/corpus_extra/ca-canadabuys-tender-notices-full-ids-cancelled-calls.jsonl (239024 tenders). Thresholds: lab/bench.py, top of file.
