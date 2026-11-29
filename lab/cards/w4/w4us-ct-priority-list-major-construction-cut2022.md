# PARTIAL: Connecticut: a school project of 5 million dollars or more is put on the state school construction priority list, then the town advertises the constru (audit re-score: tender list cut at 2022-01-01)

**Idea.** Each December the state grants office sends the legislature the list of school building projects it wants to fund, with district, school, type and estimated cost. Construction bids for the named school follow on the state portal, mostly 4 to 15 months later. Designer and construction-manager requests are NOT predicted: for many projects they come before the list. This file keeps only the projects with an estimated cost of 5 million dollars or more: small alterations (heating, ventilation, roofs) are often listed after the work was bid.
**Rule.** If a named school with an estimated project cost of 5 million dollars or more is on the Connecticut school building project priority list, expect a construction invitation to bid naming that school from the town or district on the state contracting portal (CTsource) within 547 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Connecticut Department of Administrative Services, Office of Grants Administration: School Building Project Priority List (one PDF each December)

**Verdict: PARTIAL.** fails: enough signals (28 scoreable signals (need 30))

| | |
|---|---|
| Signals | 54 in the file, 28 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 57%: 16 of 28 (95% interval 39% to 73%) |
| Baseline 1: same organisations, random days away from the signal's own window | 18% (organisation level; after the signal: 62%; n=26) |
| Baseline 2: matched organisations without the signal | 0.7% (67 control organisations) |
| Same organisations, same length of time just before the signal | 15% |
| Lift over random days | 3.12 (95% interval 1.37 to 7.08) |
| Lift over matched organisations | 23.57 (95% interval 2.28 to 243.67) |
| Lead time (signal to tender) | median 346.0 days; middle half 105.5 to 439.2; 100% at least 30 days ahead (n=16) |
| Real tenders in scope | 1821; caught 59 (3.2%); missed 1762 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the bid
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 28 | 29% (8) | 1.9% (34 of 1821) | 1.67 |
| balanced | 547 | 28 | 57% (16) | 3.2% (59 of 1821) | 3.12 |
| wide | 730 | 24 | 50% (12) | 4.0% (73 of 1821) | 1.67 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 28 scoreable signals (need 30)
- PASS **hit rate**: 57%, 95% interval 39% to 73% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 3.12 (95% interval 1.37 to 7.08) over a baseline of 18%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 23.57 (95% interval 2.28 to 243.67) over a baseline of 0.7%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 15 of 54 dates are estimates; scored 14 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 346.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-12-15: before 60% (9 of 15), after 54% (7 of 13)

## Leakage
- Signals with any linked tender: 29. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 15. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2022-12-15: before 60% (9 of 15), after 54% (7 of 13). Holds.

## Organisations
- 29 organisations in the signals, 29 found as buyers in the corpus (29 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-12-15: Darien, 2023 school building project priority list: Darien / Royle Elementary School (Extension/Alteration, project 23DASY035123EA0623, estimated cost 29,100,000 dollars). Date: letter and table dated December 15, 2022; web server stamp of the PDF 15 Dec 2022 (23DASY035123EA0623). [source](https://portal.ct.gov/-/media/das/office-of-grants-administration/task-191---school-construction-property-list-projects/2023-priority-list.pdf)  
  **Predicted** If a named school with an estimated project cost of 5 million dollars or more is on the Connecticut school building project priority list, expect a construction invitation to bid naming that school from the town or district on the state contracting portal (CTsource) within 547 days. Window closes 2024-06-14.  
  **Happened** 2023-03-14, 89 days later: Darien, Town of, [CT-CONSTRUCTION] Phase I Electrical Procurement for Hindley, Holmes & Royle Elementary Schools. [ctsource:110990](https://webprocure.proactiscloud.com/wp-web-public/en/#/bidboard/bid/110990?customerid=51)
- **Saw** 2022-12-15: Darien, 2023 school building project priority list: Darien / Hindley Elementary School (Extension/Alteration, project 23DASY035121EA0623, estimated cost 27,550,000 dollars). Date: letter and table dated December 15, 2022; web server stamp of the PDF 15 Dec 2022 (23DASY035121EA0623). [source](https://portal.ct.gov/-/media/das/office-of-grants-administration/task-191---school-construction-property-list-projects/2023-priority-list.pdf)  
  **Predicted** If a named school with an estimated project cost of 5 million dollars or more is on the Connecticut school building project priority list, expect a construction invitation to bid naming that school from the town or district on the state contracting portal (CTsource) within 547 days. Window closes 2024-06-14.  
  **Happened** 2023-03-14, 89 days later: Darien, Town of, [CT-CONSTRUCTION] Phase I Electrical Procurement for Hindley, Holmes & Royle Elementary Schools. [ctsource:110990](https://webprocure.proactiscloud.com/wp-web-public/en/#/bidboard/bid/110990?customerid=51)
- **Saw** 2022-12-15: Cheshire, 2023 school building project priority list: Cheshire / New Norton Elementary School (New, project 23DASY025102N0623, estimated cost 76,656,200 dollars). Date: letter and table dated December 15, 2022; web server stamp of the PDF 15 Dec 2022 (23DASY025102N0623). [source](https://portal.ct.gov/-/media/das/office-of-grants-administration/task-191---school-construction-property-list-projects/2023-priority-list.pdf)  
  **Predicted** If a named school with an estimated project cost of 5 million dollars or more is on the Connecticut school building project priority list, expect a construction invitation to bid naming that school from the town or district on the state contracting portal (CTsource) within 547 days. Window closes 2024-06-14.  
  **Happened** 2024-05-25, 527 days later: Cheshire, Town of, [CT-CONSTRUCTION] NEW NORTON PHASE 1 PURCHASE OF ELECTRICAL EQUIPMENT, ATS AND GENERATORS. [ctsource:125451](https://webprocure.proactiscloud.com/wp-web-public/en/#/bidboard/bid/125451?customerid=51)
- **Saw** 2024-12-13: Norwich, 2025 school building project priority list: Norwich / Uncas Elementary School (New, project 104-0120 N, estimated cost 76,468,605 dollars). Date: letter dated December 13, 2024; web server stamp of the PDF 13 Dec 2024 (104-0120 N). [source](https://portal.ct.gov/-/media/das/office-of-grants-administration/task-191---school-construction-property-list-projects/2024-12-13-school-construction-priority-list-governor-lamont.pdf)  
  **Predicted** If a named school with an estimated project cost of 5 million dollars or more is on the Connecticut school building project priority list, expect a construction invitation to bid naming that school from the town or district on the state contracting portal (CTsource) within 547 days. Window closes 2026-06-13.  
  **Happened** 2025-10-30, 321 days later: Norwich, City of, [CT-CONSTRUCTION] Electrical Equipment, ATS & Generator Purchase. [ctsource:139202](https://webprocure.proactiscloud.com/wp-web-public/en/#/bidboard/bid/139202?customerid=51)
- **Saw** 2024-12-13: Plainville, 2025 school building project priority list: Plainville / Middle School of Plainville (Renovation, project 110-0064 RNV, estimated cost 61,915,000 dollars). Date: letter dated December 13, 2024; web server stamp of the PDF 13 Dec 2024 (110-0064 RNV). [source](https://portal.ct.gov/-/media/das/office-of-grants-administration/task-191---school-construction-property-list-projects/2024-12-13-school-construction-priority-list-governor-lamont.pdf)  
  **Predicted** If a named school with an estimated project cost of 5 million dollars or more is on the Connecticut school building project priority list, expect a construction invitation to bid naming that school from the town or district on the state contracting portal (CTsource) within 547 days. Window closes 2026-06-13.  
  **Happened** 2026-02-20, 434 days later: Plainville, Town of, [CT-CONSTRUCTION] Middle School of Plainville Renovations - Enabling Phase - Phase 1 of 2. [ctsource:141465](https://webprocure.proactiscloud.com/wp-web-public/en/#/bidboard/bid/141465?customerid=51)

Signals with no tender (false alarms): 2022-12-15 Madison (23DASY076067N0623); 2022-12-15 Hartford (23DASY064321A0623); 2024-02-08 Danbury (24DASY034154A0624).
Tenders with no signal (misses): [ctsource:147010](https://webprocure.proactiscloud.com/wp-web-public/en/#/bidboard/bid/147010?customerid=51) 2026-11-24; [ctsource:147000](https://webprocure.proactiscloud.com/wp-web-public/en/#/bidboard/bid/147000?customerid=51) 2026-11-23; [ctsource:146959](https://webprocure.proactiscloud.com/wp-web-public/en/#/bidboard/bid/146959?customerid=51) 2026-11-21.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-01-03 to 2026-11-26; plus lab/corpus_extra/w4us-ct-ctsource-board-from2022.jsonl (14021 tenders). Thresholds: lab/bench.py, top of file.
