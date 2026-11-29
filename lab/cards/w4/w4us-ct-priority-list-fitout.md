# PARTIAL: Connecticut: a named school is put on the state school construction priority list, then the furniture, equipment and technology bids follow

**Idea.** The same yearly list, read for the later purchases: bids for furniture, fixtures, equipment and technology that name the school come about two years after the list, when the building nears completion.
**Rule.** If a named school is on the Connecticut school building project priority list, expect a furniture, equipment or technology solicitation naming that school from the town or district on the state contracting portal (CTsource) within 1,095 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Connecticut Department of Administrative Services, Office of Grants Administration: School Building Project Priority List (one PDF each December)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window))

| | |
|---|---|
| Signals | 69 in the file, 44 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 34%: 15 of 44 (95% interval 22% to 49%) |
| Baseline 1: same organisations, random days away from the signal's own window | n/a (organisation level; after the signal: n/a; n=0) |
| Baseline 2: matched organisations without the signal | 1.4% (37 control organisations) |
| Same organisations, same length of time just before the signal | n/a |
| Lift over random days | n/a |
| Lift over matched organisations | 14.09 (95% interval 2.13 to 93.21) |
| Lead time (signal to tender) | median 702.0 days; middle half 597.5 to 850.0; 100% at least 30 days ahead (n=15) |
| Real tenders in scope | 259; caught 28 (11%); missed 231 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the bid
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 730 | 55 | 16% (9) | 7.0% (18 of 259) | 9.50 |
| balanced | 1095 | 44 | 34% (15) | 11% (28 of 259) | n/a |
| wide | 1280 | 44 | 41% (18) | 14% (37 of 259) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 44 scoreable signals (need 30)
- PASS **hit rate**: 34%, 95% interval 22% to 49% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: no baseline could be computed (organisations not found in the corpus, no complete tender list, or a window so long that no random day lies outside the signal's own window)
- PASS **beats matched organisations without the signal**: lift 14.09 (95% interval 2.13 to 93.21) over a baseline of 1.4%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: 17 of 69 dates are estimates; scored 14 days later, the latest day they can have become public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 702.0 days (need 30)
- PASS **holds after the cut date**: cut 2021-12-16: before 42% (10 of 24), after 25% (5 of 20)

## Leakage
- Signals with any linked tender: 19. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 17. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2021-12-16: before 42% (10 of 24), after 25% (5 of 20). Holds.

## Organisations
- 35 organisations in the signals, 35 found as buyers in the corpus (35 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2020-12-15: North Branford, 2021 school building project priority list: North Branford / North Branford High School (New, project 21DASY099053N0621, estimated cost 66,242,390 dollars). Date: letter and table dated December 15, 2020; web server stamp of the PDF 15 Dec 2020 (21DASY099053N0621). [source](https://portal.ct.gov/-/media/das/office-of-grants-administration/task-191---school-construction-property-list-projects/2021-priority-list.pdf)  
  **Predicted** If a named school is on the Connecticut school building project priority list, expect a furniture, equipment or technology solicitation naming that school from the town or district on the state contracting portal (CTsource) within 1,095 days. Window closes 2023-12-15.  
  **Happened** 2022-07-16, 578 days later: North Branford, Town of, [CT-FFE] Furniture, Fixtures and Equipment - North Branford High School Project. [ctsource:102699](https://webprocure.proactiscloud.com/wp-web-public/en/#/bidboard/bid/102699?customerid=51)
- **Saw** 2020-12-15: Norwalk, 2021 school building project priority list: Norwalk / Naramake Elementary School (Extension/Alteration, project 21DASY103253EA0621, estimated cost 3,500,000 dollars). Date: letter and table dated December 15, 2020; web server stamp of the PDF 15 Dec 2020 (21DASY103253EA0621). [source](https://portal.ct.gov/-/media/das/office-of-grants-administration/task-191---school-construction-property-list-projects/2021-priority-list.pdf)  
  **Predicted** If a named school is on the Connecticut school building project priority list, expect a furniture, equipment or technology solicitation naming that school from the town or district on the state contracting portal (CTsource) within 1,095 days. Window closes 2023-12-15.  
  **Happened** 2021-06-01, 168 days later: Norwalk, City of, [CT-FFE] Naramake Elementary School Kitchen Addition and Interior Alterations FFE State. [ctsource:90757](https://webprocure.proactiscloud.com/wp-web-public/en/#/bidboard/bid/90757?customerid=51)
- **Saw** 2021-12-16: Manchester, 2022 school building project priority list: Manchester / Keeney Elementary School (Renovation, project 22DASY077241RNV0622, estimated cost 23,800,000 dollars). Date: letter and table dated December 15, 2021; web server stamp of the PDF 16 Dec 2021 (event carries the later day) (22DASY077241RNV0622). [source](https://portal.ct.gov/-/media/DAS/Office-of-Grants-Administration/Task-191---School-Construction-Property-List-Projects/2021-12-15-School-Construction-Priority-List---Governor.pdf)  
  **Predicted** If a named school is on the Connecticut school building project priority list, expect a furniture, equipment or technology solicitation naming that school from the town or district on the state contracting portal (CTsource) within 1,095 days. Window closes 2024-12-15.  
  **Happened** 2023-11-18, 702 days later: Manchester, Town of, [CT-FFE] KEENEY ELEMENTARY SCHOOL FURNITURE, FIXTURES AND EQUIPMENT (FF&E). [ctsource:119315](https://webprocure.proactiscloud.com/wp-web-public/en/#/bidboard/bid/119315?customerid=51)
- **Saw** 2022-12-15: Cromwell, 2023 school building project priority list: Cromwell / Central Administration (New, project 23DASY033056BE0623, estimated cost 2,670,683 dollars). Date: letter and table dated December 15, 2022; web server stamp of the PDF 15 Dec 2022 (23DASY033056BE0623). [source](https://portal.ct.gov/-/media/das/office-of-grants-administration/task-191---school-construction-property-list-projects/2023-priority-list.pdf)  
  **Predicted** If a named school is on the Connecticut school building project priority list, expect a furniture, equipment or technology solicitation naming that school from the town or district on the state contracting portal (CTsource) within 1,095 days. Window closes 2025-12-14.  
  **Happened** 2025-03-28, 834 days later: Cromwell Public Schools, [CT-FFE] Technology Equipment - Cromwell Middle School & Central Administration Offices. [ctsource:134214](https://webprocure.proactiscloud.com/wp-web-public/en/#/bidboard/bid/134214?customerid=51)
- **Saw** 2022-12-15: ACES, 2023 school building project priority list: ACES / ACES at Bassett (Alteration, project 23DASY244043SP0623, estimated cost 65,533,047 dollars). Date: letter and table dated December 15, 2022; web server stamp of the PDF 15 Dec 2022 (23DASY244043SP0623). [source](https://portal.ct.gov/-/media/das/office-of-grants-administration/task-191---school-construction-property-list-projects/2023-priority-list.pdf)  
  **Predicted** If a named school is on the Connecticut school building project priority list, expect a furniture, equipment or technology solicitation naming that school from the town or district on the state contracting portal (CTsource) within 1,095 days. Window closes 2025-12-14.  
  **Happened** 2025-04-29, 866 days later: Area Coop Ed. Services (ACES), [CT-FFE] ACES Bassett Rd Alterations Furniture, Fixtures & Equipment/Technology Package. [ctsource:135430](https://webprocure.proactiscloud.com/wp-web-public/en/#/bidboard/bid/135430?customerid=51)

Signals with no tender (false alarms): 2020-12-15 Torrington (21DASY143076N0621); 2021-12-16 Stamford (22DASY135281N0622); 2022-12-15 Stamford (23DASY135281N0623).
Tenders with no signal (misses): [ctsource:147009](https://webprocure.proactiscloud.com/wp-web-public/en/#/bidboard/bid/147009?customerid=51) 2026-11-19; [ctsource:146486](https://webprocure.proactiscloud.com/wp-web-public/en/#/bidboard/bid/146486?customerid=51) 2026-10-21; [ctsource:146195](https://webprocure.proactiscloud.com/wp-web-public/en/#/bidboard/bid/146195?customerid=51) 2026-10-09.

Corpus: 4,720,359 notices (2,120,847 calls), 2020-09-16 to 2026-11-26; plus lab/corpus_extra/w4us-ct-ctsource-board.jsonl (16027 tenders). Thresholds: lab/bench.py, top of file.
