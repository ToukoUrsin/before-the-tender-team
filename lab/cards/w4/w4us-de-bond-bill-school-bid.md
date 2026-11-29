# PARTIAL: Delaware: a school is named in the yearly bond act, then the district advertises work at that school on the state bid portal

**Idea.** Delaware pays 60 to 80 percent of school construction through the yearly Bond and Capital Improvements Act. Its project schedule lists each school project by district and school with the dollars for the year. School districts must advertise public works on the state bid portal. Third state for the same pattern as Massachusetts and Connecticut: a state funding list names the school, the local buyer then advertises.
**Rule.** If a Delaware school is named for the first time in the school project lines of the yearly Bond and Capital Improvements Act, expect a bid from that school district naming the school on the state bid portal within 547 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Delaware General Assembly, Bond and Capital Improvements Acts for fiscal years 2020 to 2026, Section 1 Addendum (capital project schedule)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.84 (95% interval 0.81 to 4.15) over a baseline of 18%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 45 in the file, 36 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 33%: 12 of 36 (95% interval 20% to 50%) |
| Baseline 1: same organisations, random days away from the signal's own window | 18% (organisation level; after the signal: 33%; n=36) |
| Baseline 2: matched organisations without the signal | 0% (4 control organisations) |
| Same organisations, same length of time just before the signal | 36% |
| Lift over random days | 1.84 (95% interval 0.81 to 4.15) |
| Lift over matched organisations | 25.00 (95% interval 1.54 to 406.94) |
| Lead time (signal to tender) | median 235.5 days; middle half 197.5 to 318.5; 92% at least 30 days ahead (n=12) |
| Real tenders in scope | 663; caught 23 (3.5%); missed 640 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the bid
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 45 | 20% (9) | 1.8% (12 of 663) | 1.33 |
| balanced | 547 | 36 | 33% (12) | 3.5% (23 of 663) | 1.84 |
| wide | 730 | 36 | 61% (22) | 7.2% (48 of 663) | 3.12 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 36 scoreable signals (need 30)
- PASS **hit rate**: 33%, 95% interval 20% to 50% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.84 (95% interval 0.81 to 4.15) over a baseline of 18%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 25.00 (95% interval 1.54 to 406.94) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 235.5 days (need 30)
- PASS **holds after the cut date**: cut 2023-06-30: before 35% (7 of 20), after 31% (5 of 16)

## Leakage
- Signals with any linked tender: 26. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (8.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-06-30: before 35% (7 of 20), after 31% (5 of 16). Holds.

## Organisations
- 15 organisations in the signals, 15 found as buyers in the corpus (15 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2020-06-30: Christina School District, Delaware Bond and Capital Improvements Act for fiscal year 2021, school project line: Christina, Leasure ES HVAC Renovation, 2,264,600 dollars. (FY2021|CHR|LEASURE). [source](https://legis.delaware.gov/SessionLaws/Chapter/GetPdfDocument?fileAttachmentId=353525)  
  **Predicted** If a Delaware school is named for the first time in the school project lines of the yearly Bond and Capital Improvements Act, expect a bid from that school district naming the school on the state bid portal within 547 days. Window closes 2021-12-29.  
  **Happened** 2021-03-23, 266 days later: Christina School District, [DE-CONTRACT] May B Leasure Elementary School - Roof Replacement. [de-contract:5128](https://mmp.delaware.gov/Contracts/Details/5128)
- **Saw** 2020-06-30: Smyrna School District, Delaware Bond and Capital Improvements Act for fiscal year 2021, school project line: Smyrna, North Smyrna ES Roof & Mechanical Renovation, 2,234,100 dollars. (FY2021|SSD|NORTH SMYRNA). [source](https://legis.delaware.gov/SessionLaws/Chapter/GetPdfDocument?fileAttachmentId=353525)  
  **Predicted** If a Delaware school is named for the first time in the school project lines of the yearly Bond and Capital Improvements Act, expect a bid from that school district naming the school on the state bid portal within 547 days. Window closes 2021-12-29.  
  **Happened** 2020-09-24, 86 days later: Smyrna School District, [DE-CONTRACT] Architectural / Engineering Services – North Smyrna Elementary School. [de-contract:6511](https://mmp.delaware.gov/Contracts/Details/6511)
- **Saw** 2022-06-30: Appoquinimink School District, Delaware Bond and Capital Improvements Act for fiscal year 2023, school project line: Appoquinimink, Louis L. Redding Reconstruction/Addition, 12,636,800 dollars. (FY2023|ASD|LOUIS REDDING). [source](https://legis.delaware.gov/SessionLaws/Chapter/GetPdfDocument?fileAttachmentId=573032)  
  **Predicted** If a Delaware school is named for the first time in the school project lines of the yearly Bond and Capital Improvements Act, expect a bid from that school district naming the school on the state bid portal within 547 days. Window closes 2023-12-29.  
  **Happened** 2023-01-09, 193 days later: Appoquinimink School District, [DE-CONTRACT] New Louis L. Redding Middle School MEP Equipment Pre-Purchase. [de-contract:6247](https://mmp.delaware.gov/Contracts/Details/6247)
- **Saw** 2022-06-30: Christina School District, Delaware Bond and Capital Improvements Act for fiscal year 2023, school project line: Christina, Brennen Renovations, 3,476,800 dollars. (FY2023|CHR|BRENNEN). [source](https://legis.delaware.gov/SessionLaws/Chapter/GetPdfDocument?fileAttachmentId=573032)  
  **Predicted** If a Delaware school is named for the first time in the school project lines of the yearly Bond and Capital Improvements Act, expect a bid from that school district naming the school on the state bid portal within 547 days. Window closes 2023-12-29.  
  **Happened** 2023-10-19, 476 days later: Christina School District, [DE-CONTRACT] Brennen School Purple Pod Renovations. [de-contract:6611](https://mmp.delaware.gov/Contracts/Details/6611)
- **Saw** 2024-07-01: Red Clay Consolidated School District, Delaware Bond and Capital Improvements Act for fiscal year 2025, school project line: Red Clay, Mote ES Renovations, 622,760 dollars. (FY2025|RCCD|MOTE). [source](https://legis.delaware.gov/json/BillDetail/GetPdfDocument?fileAttachmentId=644284)  
  **Predicted** If a Delaware school is named for the first time in the school project lines of the yearly Bond and Capital Improvements Act, expect a bid from that school district naming the school on the state bid portal within 547 days. Window closes 2025-12-30.  
  **Happened** 2025-02-03, 217 days later: Red Clay Consolidated School District, [DE-CONTRACT] Anna P. Mote Elementary School Pavement Rehabilitation. [de-contract:7015](https://mmp.delaware.gov/Contracts/Details/7015)

Signals with no tender (false alarms): 2020-06-30 Capital School District (FY2021|CSD|COUNTY COMMUNITY); 2021-07-01 Brandywine School District (FY2022|BSD|BUSH); 2024-07-01 Red Clay Consolidated School District (FY2025|RCCD|JOHNSON).
Tenders with no signal (misses): [de-bid:9399](https://mmp.delaware.gov/Bids/Details/9399) 2026-11-12; [de-bid:9400](https://mmp.delaware.gov/Bids/Details/9400) 2026-11-12; [de-bid:9401](https://mmp.delaware.gov/Bids/Details/9401) 2026-11-12.

Corpus: 4,720,359 notices (2,120,847 calls), 2017-10-17 to 2026-11-12; plus lab/corpus_extra/w4us-de-state-bid-portal-districts.jsonl (703 tenders). Thresholds: lab/bench.py, top of file.
