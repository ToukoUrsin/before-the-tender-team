# PROVEN: Canada (federal), new portal: request for information, then a call from the same buyer with three of its distinctive title words

**Idea.** On the new federal portal each posting gets its own number, so the number often gives no link; the call for tenders of the same buyer still repeats the distinctive words of the request for information.
**Rule.** If a federal buyer publishes a request for information on the new portal, expect a call for tenders from the same buyer whose title or text carries three of the distinctive title words of the request within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** CanadaBuys tender notices, open data (notice type Request for Information; includes letters of interest and expressions of interest filed under that type)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 568 in the file, 426 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 23%: 98 of 426 (95% interval 19% to 27%) |
| Baseline 1: same organisations, random days away from the signal's own window | 6.2% (organisation level; after the signal: 23%; n=426) |
| Baseline 2: matched organisations without the signal | 0.1% (84 control organisations) |
| Same organisations, same length of time just before the signal | 7.3% |
| Lift over random days | 3.67 (95% interval 2.45 to 5.50) |
| Lift over matched organisations | 140.71 (95% interval 13.46 to 1471.24) |
| Lead time (signal to tender) | median 140.5 days; middle half 56.2 to 236.5; 89% at least 30 days ahead (n=98) |
| Real tenders in scope | 23995; caught 138 (0.6%); missed 23857 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 507 | 14% (72) | 0.4% (91 of 23995) | 3.51 |
| balanced | 365 | 426 | 23% (98) | 0.6% (138 of 23995) | 3.67 |
| wide | 540 | 350 | 26% (90) | 0.7% (161 of 23995) | 2.80 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 426 scoreable signals (need 30)
- PASS **hit rate**: 23%, 95% interval 19% to 27% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.67 (95% interval 2.45 to 5.50) over a baseline of 6.2%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 140.71 (95% interval 13.46 to 1471.24) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 140.5 days (need 30)
- PASS **holds after the cut date**: cut 2024-11-19: before 23% (69 of 298), after 23% (29 of 128)

## Leakage
- Signals with any linked tender: 159. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-11-19: before 23% (69 of 298), after 23% (29 of 128). Holds.

## Organisations
- 92 organisations in the signals, 91 found as buyers in the corpus (91 exact name, 0 by name inside name, 0 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-06-01: Destination Canada, Brand Love Research and Measurement | request for information, solicitation number DC-2023-CD-06 | UNSPSC 80141500 Market research (DC-2023-CD-06). [source](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/cb-6061-88304553)  
  **Predicted** If a federal buyer publishes a request for information on the new portal, expect a call for tenders from the same buyer whose title or text carries three of the distinctive title words of the request within 365 days. Window closes 2024-05-31.  
  **Happened** 2023-10-19, 140 days later: Destination Canada, Brand Love Research and Measurement Framework. [canadabuys:cb-567-71245357](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/cb-567-71245357)
- **Saw** 2023-06-09: Public Works and Government Services Canada, Parliamentary and Conference interpretation services | request for information, solicitation number EN960-231030/A | GSIN R109B Language Interpretation Services (EN960-231030). [source](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/pw-zf-500-41460)  
  **Predicted** If a federal buyer publishes a request for information on the new portal, expect a call for tenders from the same buyer whose title or text carries three of the distinctive title words of the request within 365 days. Window closes 2024-06-08.  
  **Happened** 2023-07-05, 26 days later: Public Works and Government Services Canada, RFP/Parliamentary and Conference interpretation Services. [canadabuys:PW-__ZF-500-41477](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/pw-zf-500-41477)
- **Saw** 2023-10-05: Canadian Heritage, Development of Canada’s Second State of Youth Report (SOYR) | request for information, solicitation number 10230017 | UNSPSC 80171504 Stakeholder analysis (10230017). [source](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/cb-669-60333050)  
  **Predicted** If a federal buyer publishes a request for information on the new portal, expect a call for tenders from the same buyer whose title or text carries three of the distinctive title words of the request within 365 days. Window closes 2024-10-04.  
  **Happened** 2024-05-27, 235 days later: Canadian Heritage, Development of Canada’s second State of Youth Report. [canadabuys:cb-288-42323840](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/cb-288-42323840)
- **Saw** 2024-04-29: Department of Public Works and Government Services (PSPC), Amendment 005 to RFI Automatic Identification Technology (AIT) Project Materiel Management (MM) Stream W6381-180019.E | request for information, solicitation number WS3383645811 | UNSPSC 43230000 Software; 81111503 Systems integration design; 81111508 Application implementation services (+1 more) (WS3383645811). [source](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/ws3383645811-doc4558466237)  
  **Predicted** If a federal buyer publishes a request for information on the new portal, expect a call for tenders from the same buyer whose title or text carries three of the distinctive title words of the request within 365 days. Window closes 2025-04-29.  
  **Happened** 2025-01-31, 277 days later: Department of Public Works and Government Services (PSPC), Automatic Identification Technology (AIT) Project - Materiel Management (MM) Software W8474-258579. [canadabuys:WS4994732492-Doc5001431232](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/ws4994732492-doc5001431232)
- **Saw** 2025-01-16: Public Services and Procurement Canada, INVITATION TO SUBMIT AN EXPRESSION OF INTEREST (EOI) AS TO THE AVAILABILITY OF SPACE FOR LEASE IN THE CITIES OF KITCHENER AND WATERLOO, ONTARIO FILE NUMBER 81003183 | request for information, solicitation number 81003183 | UNSPSC 80130000 Real estate services (81003183). [source](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/cb-501-85016531)  
  **Predicted** If a federal buyer publishes a request for information on the new portal, expect a call for tenders from the same buyer whose title or text carries three of the distinctive title words of the request within 365 days. Window closes 2026-01-16.  
  **Happened** 2025-03-13, 56 days later: Public Services and Procurement Canada, INVITATION TO SUBMIT AN EXPRESSION OF INTEREST (EOI) AS TO THE AVAILABILITY OF SPACE FOR LEASE IN THE CITIES OF KITCHENER, WATERLOO AND CAMBRIDGE, ONTARIO FILE NUMBER 81003272. [canadabuys:cb-637-75782459](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/cb-637-75782459)

Signals with no tender (false alarms): 2022-08-10 Canada Revenue Agency (1000405070); 2023-11-03 Department of Public Works and Government Services (PSPC) (WS4289123408); 2024-10-23 TPSGC (EDI).
Tenders with no signal (misses): [canadabuys:MX-243100906764](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/mx-243100906764) 2026-11-27; [canadabuys:WS5195525785-Doc6010822905](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/ws5195525785-doc6010822905) 2026-11-27; [canadabuys:WS5784017105-Doc6009171943](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/ws5784017105-doc6009171943) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-08-08 to 2026-11-28; plus lab/corpus_extra/ca-canadabuys-tender-notices-new-portal-2022-2026.jsonl (61298 tenders). Thresholds: lab/bench.py, top of file.
