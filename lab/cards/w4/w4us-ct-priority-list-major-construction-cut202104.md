# PARTIAL: Connecticut: a school project of 5 million dollars or more is put on the state school construction priority list, then the town advertises the constru (audit re-score: tender list cut at 2021-04-01)

**Idea.** Each December the state grants office sends the legislature the list of school building projects it wants to fund, with district, school, type and estimated cost. Construction bids for the named school follow on the state portal, mostly 4 to 15 months later. Designer and construction-manager requests are NOT predicted: for many projects they come before the list. This file keeps only the projects with an estimated cost of 5 million dollars or more: small alterations (heating, ventilation, roofs) are often listed after the work was bid.
**Rule.** If a named school with an estimated project cost of 5 million dollars or more is on the Connecticut school building project priority list, expect a construction invitation to bid naming that school from the town or district on the state contracting portal (CTsource) within 547 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Connecticut Department of Administrative Services, Office of Grants Administration: School Building Project Priority List (one PDF each December)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 2.32 (95% interval 1.17 to 4.59) over a baseline of 22%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 54 in the file, 35 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 54%: 19 of 35 (95% interval 38% to 70%) |
| Baseline 1: same organisations, random days away from the signal's own window | 22% (organisation level; after the signal: 53%; n=34) |
| Baseline 2: matched organisations without the signal | 1.1% (69 control organisations) |
| Same organisations, same length of time just before the signal | 14% |
| Lift over random days | 2.32 (95% interval 1.17 to 4.59) |
| Lift over matched organisations | 21.67 (95% interval 2.76 to 170.34) |
| Lead time (signal to tender) | median 321.0 days; middle half 121.0 to 429.5; 100% at least 30 days ahead (n=19) |
| Real tenders in scope | 2058; caught 72 (3.5%); missed 1986 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the bid
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 35 | 29% (10) | 2.2% (46 of 2058) | 1.51 |
| balanced | 547 | 35 | 54% (19) | 3.5% (72 of 2058) | 2.32 |
| wide | 730 | 31 | 48% (15) | 4.2% (86 of 2058) | 1.38 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 35 scoreable signals (need 30)
- PASS **hit rate**: 54%, 95% interval 38% to 70% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 2.32 (95% interval 1.17 to 4.59) over a baseline of 22%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 21.67 (95% interval 2.76 to 170.34) over a baseline of 1.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 15 of 54 dates are estimates; scored 14 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 321.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-12-15: before 55% (12 of 22), after 54% (7 of 13)

## Leakage
- Signals with any linked tender: 30. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 15. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2022-12-15: before 55% (12 of 22), after 54% (7 of 13). Holds.

## Organisations
- 29 organisations in the signals, 29 found as buyers in the corpus (29 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-12-15: Darien, 2023 school building project priority list: Darien / Hindley Elementary School (Extension/Alteration, project 23DASY035121EA0623, estimated cost 27,550,000 dollars). Date: letter and table dated December 15, 2022; web server stamp of the PDF 15 Dec 2022 (23DASY035121EA0623). [source](https://portal.ct.gov/-/media/das/office-of-grants-administration/task-191---school-construction-property-list-projects/2023-priority-list.pdf)  
  **Predicted** If a named school with an estimated project cost of 5 million dollars or more is on the Connecticut school building project priority list, expect a construction invitation to bid naming that school from the town or district on the state contracting portal (CTsource) within 547 days. Window closes 2024-06-14.  
  **Happened** 2023-03-14, 89 days later: Darien, Town of, [CT-CONSTRUCTION] Phase I Electrical Procurement for Hindley, Holmes & Royle Elementary Schools. [ctsource:110990](https://webprocure.proactiscloud.com/wp-web-public/en/#/bidboard/bid/110990?customerid=51)
- **Saw** 2022-12-15: Cheshire, 2023 school building project priority list: Cheshire / New Norton Elementary School (New, project 23DASY025102N0623, estimated cost 76,656,200 dollars). Date: letter and table dated December 15, 2022; web server stamp of the PDF 15 Dec 2022 (23DASY025102N0623). [source](https://portal.ct.gov/-/media/das/office-of-grants-administration/task-191---school-construction-property-list-projects/2023-priority-list.pdf)  
  **Predicted** If a named school with an estimated project cost of 5 million dollars or more is on the Connecticut school building project priority list, expect a construction invitation to bid naming that school from the town or district on the state contracting portal (CTsource) within 547 days. Window closes 2024-06-14.  
  **Happened** 2024-05-25, 527 days later: Cheshire, Town of, [CT-CONSTRUCTION] NEW NORTON PHASE 1 PURCHASE OF ELECTRICAL EQUIPMENT, ATS AND GENERATORS. [ctsource:125451](https://webprocure.proactiscloud.com/wp-web-public/en/#/bidboard/bid/125451?customerid=51)
- **Saw** 2024-02-08: Newington, 2024 school building project priority list: Newington / John Wallace Middle School (Renovation, project 24DASY094112AB0624, estimated cost 10,717,573 dollars). Date: letter dated December 14, 2023, but the web server stamp of the PDF is 25 Jan 2024 (event carries the later day, so the lead is unders (24DASY094112AB0624). [source](https://portal.ct.gov/-/media/das/office-of-grants-administration/task-191---school-construction-property-list-projects/2024-Priority-List.pdf)  
  **Predicted** If a named school with an estimated project cost of 5 million dollars or more is on the Connecticut school building project priority list, expect a construction invitation to bid naming that school from the town or district on the state contracting portal (CTsource) within 547 days. Window closes 2025-08-08.  
  **Happened** 2025-04-08, 425 days later: Newington, Town of, [CT-CONSTRUCTION] John Wallace Middle School Phase 1 of 2. [ctsource:133967](https://webprocure.proactiscloud.com/wp-web-public/en/#/bidboard/bid/133967?customerid=51)
- **Saw** 2024-12-13: Norwich, 2025 school building project priority list: Norwich / Uncas Elementary School (New, project 104-0120 N, estimated cost 76,468,605 dollars). Date: letter dated December 13, 2024; web server stamp of the PDF 13 Dec 2024 (104-0120 N). [source](https://portal.ct.gov/-/media/das/office-of-grants-administration/task-191---school-construction-property-list-projects/2024-12-13-school-construction-priority-list-governor-lamont.pdf)  
  **Predicted** If a named school with an estimated project cost of 5 million dollars or more is on the Connecticut school building project priority list, expect a construction invitation to bid naming that school from the town or district on the state contracting portal (CTsource) within 547 days. Window closes 2026-06-13.  
  **Happened** 2025-10-30, 321 days later: Norwich, City of, [CT-CONSTRUCTION] Electrical Equipment, ATS & Generator Purchase. [ctsource:139202](https://webprocure.proactiscloud.com/wp-web-public/en/#/bidboard/bid/139202?customerid=51)
- **Saw** 2024-12-13: Greenwich, 2025 school building project priority list: Greenwich / Old Greenwich School (Extension/Alteration, project 057-0115 EA/RR, estimated cost 45,086,000 dollars). Date: letter dated December 13, 2024; web server stamp of the PDF 13 Dec 2024 (057-0115 EA/RR). [source](https://portal.ct.gov/-/media/das/office-of-grants-administration/task-191---school-construction-property-list-projects/2024-12-13-school-construction-priority-list-governor-lamont.pdf)  
  **Predicted** If a named school with an estimated project cost of 5 million dollars or more is on the Connecticut school building project priority list, expect a construction invitation to bid naming that school from the town or district on the state contracting portal (CTsource) within 547 days. Window closes 2026-06-13.  
  **Happened** 2025-04-03, 111 days later: Greenwich Public Schools, [CT-CONSTRUCTION] State Project #057-0115 EA/RR/CVAdditions & Alterations to Old Greenwich School. [ctsource:134446](https://webprocure.proactiscloud.com/wp-web-public/en/#/bidboard/bid/134446?customerid=51)

Signals with no tender (false alarms): 2021-12-16 Stamford (22DASY135280N0622); 2022-12-15 Stamford (23DASY135281N0623); 2024-02-08 Stamford (24DASY135283N0624).
Tenders with no signal (misses): [ctsource:147010](https://webprocure.proactiscloud.com/wp-web-public/en/#/bidboard/bid/147010?customerid=51) 2026-11-24; [ctsource:147000](https://webprocure.proactiscloud.com/wp-web-public/en/#/bidboard/bid/147000?customerid=51) 2026-11-23; [ctsource:146959](https://webprocure.proactiscloud.com/wp-web-public/en/#/bidboard/bid/146959?customerid=51) 2026-11-21.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-04-01 to 2026-11-26; plus lab/corpus_extra/w4us-ct-ctsource-board-from202104.jsonl (15833 tenders). Thresholds: lab/bench.py, top of file.
