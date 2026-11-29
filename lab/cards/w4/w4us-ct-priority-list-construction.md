# PARTIAL: Connecticut: a named school is put on the state school construction priority list, then the town advertises the construction bids

**Idea.** Each December the state grants office sends the legislature the list of school building projects it wants to fund, with district, school, type and estimated cost. Construction bids for the named school follow on the state portal, mostly 4 to 15 months later. Designer and construction-manager requests are NOT predicted: for many projects they come before the list.
**Rule.** If a named school is on the Connecticut school building project priority list sent to the Governor and the General Assembly each December, expect a construction invitation to bid naming that school from the town or district on the state contracting portal (CTsource) within 547 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Connecticut Department of Administrative Services, Office of Grants Administration: School Building Project Priority List (one PDF each December)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.80 (95% interval 1.15 to 2.81) over a baseline of 29%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 69 in the file, 63 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 52%: 33 of 63 (95% interval 40% to 64%) |
| Baseline 1: same organisations, random days away from the signal's own window | 29% (organisation level; after the signal: 52%; n=63) |
| Baseline 2: matched organisations without the signal | 2.2% (67 control organisations) |
| Same organisations, same length of time just before the signal | 21% |
| Lift over random days | 1.80 (95% interval 1.15 to 2.81) |
| Lift over matched organisations | 17.63 (95% interval 4.26 to 72.95) |
| Lead time (signal to tender) | median 321.0 days; middle half 115.0 to 443.0; 97% at least 30 days ahead (n=33) |
| Real tenders in scope | 2398; caught 79 (3.3%); missed 2319 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the bid
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 63 | 29% (18) | 2.1% (50 of 2398) | 1.35 |
| balanced | 547 | 63 | 52% (33) | 3.3% (79 of 2398) | 1.80 |
| wide | 730 | 55 | 53% (29) | 4.0% (95 of 2398) | 1.54 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 63 scoreable signals (need 30)
- PASS **hit rate**: 52%, 95% interval 40% to 64% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.80 (95% interval 1.15 to 2.81) over a baseline of 29%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 17.63 (95% interval 4.26 to 72.95) over a baseline of 2.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 17 of 69 dates are estimates; scored 14 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 321.0 days (need 30)
- PASS **holds after the cut date**: cut 2022-12-15: before 57% (25 of 44), after 42% (8 of 19)

## Leakage
- Signals with any linked tender: 37. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 17. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2022-12-15: before 57% (25 of 44), after 42% (8 of 19). Holds.

## Organisations
- 35 organisations in the signals, 35 found as buyers in the corpus (35 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2020-12-15: Danbury, 2021 school building project priority list: Danbury / Ellsworth Avenue School Annex (Expansion/Alteration, project 21DASY034150EA0621, estimated cost 8,600,000 dollars). Date: letter and table dated December 15, 2020; web server stamp of the PDF 15 Dec 2020 (21DASY034150EA0621). [source](https://portal.ct.gov/-/media/das/office-of-grants-administration/task-191---school-construction-property-list-projects/2021-priority-list.pdf)  
  **Predicted** If a named school is on the Connecticut school building project priority list sent to the Governor and the General Assembly each December, expect a construction invitation to bid naming that school from the town or district on the state contracting portal (CTsource) within 547 days. Window closes 2022-06-15.  
  **Happened** 2021-04-09, 115 days later: Danbury, City of, [CT-CONSTRUCTION] ELLSWORTH AVENUE SCHOOL ADDITION. [ctsource:89454](https://webprocure.proactiscloud.com/wp-web-public/en/#/bidboard/bid/89454?customerid=51)
- **Saw** 2020-12-15: Newington, 2021 school building project priority list: Newington / Anna Reynolds Elementary School (Renovation, project 21DASY094108RNV0621, estimated cost 35,500,000 dollars). Date: letter and table dated December 15, 2020; web server stamp of the PDF 15 Dec 2020 (21DASY094108RNV0621). [source](https://portal.ct.gov/-/media/das/office-of-grants-administration/task-191---school-construction-property-list-projects/2021-priority-list.pdf)  
  **Predicted** If a named school is on the Connecticut school building project priority list sent to the Governor and the General Assembly each December, expect a construction invitation to bid naming that school from the town or district on the state contracting portal (CTsource) within 547 days. Window closes 2022-06-15.  
  **Happened** 2022-03-03, 443 days later: Newington, Town of, [CT-CONSTRUCTION] Anna Reynolds School Renovations. [ctsource:98099](https://webprocure.proactiscloud.com/wp-web-public/en/#/bidboard/bid/98099?customerid=51)
- **Saw** 2020-12-15: Killingly, 2021 school building project priority list: Killingly / Killingly Memorial School (Renovation, project 21DASY069069RNV0621, estimated cost 34,000,000 dollars). Date: letter and table dated December 15, 2020; web server stamp of the PDF 15 Dec 2020 (21DASY069069RNV0621). [source](https://portal.ct.gov/-/media/das/office-of-grants-administration/task-191---school-construction-property-list-projects/2021-priority-list.pdf)  
  **Predicted** If a named school is on the Connecticut school building project priority list sent to the Governor and the General Assembly each December, expect a construction invitation to bid naming that school from the town or district on the state contracting portal (CTsource) within 547 days. Window closes 2022-06-15.  
  **Happened** 2022-05-05, 506 days later: Killingly, Town of, [CT-CONSTRUCTION] Killingly Memorial School Expansion/Renovation Project - Phase I. [ctsource:101295](https://webprocure.proactiscloud.com/wp-web-public/en/#/bidboard/bid/101295?customerid=51)
- **Saw** 2022-12-15: Darien, 2023 school building project priority list: Darien / Hindley Elementary School (Extension/Alteration, project 23DASY035121EA0623, estimated cost 27,550,000 dollars). Date: letter and table dated December 15, 2022; web server stamp of the PDF 15 Dec 2022 (23DASY035121EA0623). [source](https://portal.ct.gov/-/media/das/office-of-grants-administration/task-191---school-construction-property-list-projects/2023-priority-list.pdf)  
  **Predicted** If a named school is on the Connecticut school building project priority list sent to the Governor and the General Assembly each December, expect a construction invitation to bid naming that school from the town or district on the state contracting portal (CTsource) within 547 days. Window closes 2024-06-14.  
  **Happened** 2023-03-14, 89 days later: Darien, Town of, [CT-CONSTRUCTION] Phase I Electrical Procurement for Hindley, Holmes & Royle Elementary Schools. [ctsource:110990](https://webprocure.proactiscloud.com/wp-web-public/en/#/bidboard/bid/110990?customerid=51)
- **Saw** 2024-12-13: Norwich, 2025 school building project priority list: Norwich / Uncas Elementary School (New, project 104-0120 N, estimated cost 76,468,605 dollars). Date: letter dated December 13, 2024; web server stamp of the PDF 13 Dec 2024 (104-0120 N). [source](https://portal.ct.gov/-/media/das/office-of-grants-administration/task-191---school-construction-property-list-projects/2024-12-13-school-construction-priority-list-governor-lamont.pdf)  
  **Predicted** If a named school is on the Connecticut school building project priority list sent to the Governor and the General Assembly each December, expect a construction invitation to bid naming that school from the town or district on the state contracting portal (CTsource) within 547 days. Window closes 2026-06-13.  
  **Happened** 2025-10-30, 321 days later: Norwich, City of, [CT-CONSTRUCTION] Electrical Equipment, ATS & Generator Purchase. [ctsource:139202](https://webprocure.proactiscloud.com/wp-web-public/en/#/bidboard/bid/139202?customerid=51)

Signals with no tender (false alarms): 2020-12-15 West Haven (21DASY156142N0621); 2022-12-15 Madison (23DASY076067N0623); 2024-02-08 Stamford (24DASY135284N0624).
Tenders with no signal (misses): [ctsource:147010](https://webprocure.proactiscloud.com/wp-web-public/en/#/bidboard/bid/147010?customerid=51) 2026-11-24; [ctsource:147000](https://webprocure.proactiscloud.com/wp-web-public/en/#/bidboard/bid/147000?customerid=51) 2026-11-23; [ctsource:146959](https://webprocure.proactiscloud.com/wp-web-public/en/#/bidboard/bid/146959?customerid=51) 2026-11-21.

Corpus: 4,720,359 notices (2,120,847 calls), 2020-09-16 to 2026-11-26; plus lab/corpus_extra/w4us-ct-ctsource-board.jsonl (16027 tenders). Thresholds: lab/bench.py, top of file.
