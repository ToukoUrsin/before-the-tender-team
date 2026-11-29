# PROVEN: Delaware: a school is named in the yearly bond act, then the district advertises renovation or construction work at that school (filter and window chosen after the first count)

**Idea.** Delaware pays 60 to 80 percent of school construction through the yearly Bond and Capital Improvements Act. Its project schedule lists each school project by district and school with the dollars for the year. School districts must advertise public works on the state bid portal. Third state for the same pattern as Massachusetts and Connecticut: a state funding list names the school, the local buyer then advertises. This file keeps only bids whose title has a renovation or construction word (renovation, addition, bid pack, new, construction, demolition, site work, foundation, mechanical, MEP) and waits 730 days. Both choices were made after the first count of the plain rule, so read it as a tuned variant.
**Rule.** If a Delaware school is named for the first time in the school project lines of the yearly Bond and Capital Improvements Act, expect a renovation or construction bid from that school district naming the school on the state bid portal within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Delaware General Assembly, Bond and Capital Improvements Acts for fiscal years 2020 to 2026, Section 1 Addendum (capital project schedule)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 45 in the file, 36 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 53%: 19 of 36 (95% interval 37% to 68%) |
| Baseline 1: same organisations, random days away from the signal's own window | 6.3% (organisation level; after the signal: 53%; n=36) |
| Baseline 2: matched organisations without the signal | 0% (3 control organisations) |
| Same organisations, same length of time just before the signal | 14% |
| Lift over random days | 7.06 (95% interval 2.18 to 22.84) |
| Lift over matched organisations | 39.00 (95% interval 2.44 to 622.35) |
| Lead time (signal to tender) | median 606.0 days; middle half 521.5 to 647.0; 95% at least 30 days ahead (n=19) |
| Real tenders in scope | 159; caught 28 (18%); missed 131 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the bid
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 547 | 36 | 19% (7) | 7.5% (12 of 159) | 2.50 |
| balanced | 730 | 36 | 53% (19) | 18% (28 of 159) | 7.06 |
| wide | 912 | 20 | 55% (11) | 23% (37 of 159) | 7.16 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 36 scoreable signals (need 30)
- PASS **hit rate**: 53%, 95% interval 37% to 68% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 7.06 (95% interval 2.18 to 22.84) over a baseline of 6.3%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 39.00 (95% interval 2.44 to 622.35) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 606.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-06-30: before 45% (9 of 20), after 62% (10 of 16)

## Leakage
- Signals with any linked tender: 23. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (5.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-06-30: before 45% (9 of 20), after 62% (10 of 16). Holds.

## Organisations
- 15 organisations in the signals, 15 found as buyers in the corpus (15 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2020-06-30: Christina School District, Delaware Bond and Capital Improvements Act for fiscal year 2021, school project line: Christina, Leasure ES HVAC Renovation, 2,264,600 dollars. (FY2021|CHR|LEASURE). [source](https://legis.delaware.gov/SessionLaws/Chapter/GetPdfDocument?fileAttachmentId=353525)  
  **Predicted** If a Delaware school is named for the first time in the school project lines of the yearly Bond and Capital Improvements Act, expect a renovation or construction bid from that school district naming the school on the state bid portal within 730 days. Window closes 2022-06-30.  
  **Happened** 2021-11-16, 504 days later: Christina School District, [DE-CONTRACT] Leasure Elementary School MEP Renovations. [de-contract:5444](https://mmp.delaware.gov/Contracts/Details/5444)
- **Saw** 2020-06-30: Christina School District, Delaware Bond and Capital Improvements Act for fiscal year 2021, school project line: Christina, Christina Early Education Center Mechanical and, 683,100 dollars. (FY2021|CHR|EARLY EDUCATION). [source](https://legis.delaware.gov/SessionLaws/Chapter/GetPdfDocument?fileAttachmentId=353525)  
  **Predicted** If a Delaware school is named for the first time in the school project lines of the yearly Bond and Capital Improvements Act, expect a renovation or construction bid from that school district naming the school on the state bid portal within 730 days. Window closes 2022-06-30.  
  **Happened** 2022-03-11, 619 days later: Christina School District, [DE-BID] Christina Early Education Center MEP Renovations. [de-bid:6825](https://mmp.delaware.gov/Bids/Details/6825)
- **Saw** 2022-06-30: Appoquinimink School District, Delaware Bond and Capital Improvements Act for fiscal year 2023, school project line: Appoquinimink, Louis L. Redding Reconstruction/Addition, 12,636,800 dollars. (FY2023|ASD|LOUIS REDDING). [source](https://legis.delaware.gov/SessionLaws/Chapter/GetPdfDocument?fileAttachmentId=573032)  
  **Predicted** If a Delaware school is named for the first time in the school project lines of the yearly Bond and Capital Improvements Act, expect a renovation or construction bid from that school district naming the school on the state bid portal within 730 days. Window closes 2024-06-29.  
  **Happened** 2023-01-09, 193 days later: Appoquinimink School District, [DE-CONTRACT] New Louis L. Redding Middle School MEP Equipment Pre-Purchase. [de-contract:6247](https://mmp.delaware.gov/Contracts/Details/6247)
- **Saw** 2024-07-01: Red Clay Consolidated School District, Delaware Bond and Capital Improvements Act for fiscal year 2025, school project line: Red Clay, AI duPont MS Renovations, 349,322 dollars. (FY2025|RCCD|AI DUPONT). [source](https://legis.delaware.gov/json/BillDetail/GetPdfDocument?fileAttachmentId=644284)  
  **Predicted** If a Delaware school is named for the first time in the school project lines of the yearly Bond and Capital Improvements Act, expect a renovation or construction bid from that school district naming the school on the state bid portal within 730 days. Window closes 2026-07-01.  
  **Happened** 2026-02-27, 606 days later: Red Clay Consolidated School District, [DE-CONTRACT] AI Dupont Middle School Renovations. [de-contract:7532](https://mmp.delaware.gov/Contracts/Details/7532)
- **Saw** 2024-07-01: Red Clay Consolidated School District, Delaware Bond and Capital Improvements Act for fiscal year 2025, school project line: Red Clay, McKean HS Renovations, 1,080,144 dollars. (FY2025|RCCD|MCKEAN). [source](https://legis.delaware.gov/json/BillDetail/GetPdfDocument?fileAttachmentId=644284)  
  **Predicted** If a Delaware school is named for the first time in the school project lines of the yearly Bond and Capital Improvements Act, expect a renovation or construction bid from that school district naming the school on the state bid portal within 730 days. Window closes 2026-07-01.  
  **Happened** 2026-05-11, 679 days later: Red Clay Consolidated School District, [DE-CONTRACT] Renovations - McKean High School. [de-contract:7565](https://mmp.delaware.gov/Contracts/Details/7565)

Signals with no tender (false alarms): 2020-06-30 Capital School District (FY2021|CSD|COUNTY COMMUNITY); 2021-07-01 Capital School District (FY2022|CSD|WILLIAM HENRY); 2023-06-30 Colonial School District (FY2024|COL|LEACH).
Tenders with no signal (misses): [de-bid:9391](https://mmp.delaware.gov/Bids/Details/9391) 2026-11-05; [de-bid:9381](https://mmp.delaware.gov/Bids/Details/9381) 2026-10-20; [de-bid:9369](https://mmp.delaware.gov/Bids/Details/9369) 2026-10-16.

Corpus: 4,720,359 notices (2,120,847 calls), 2017-10-17 to 2026-11-12; plus lab/corpus_extra/w4us-de-state-bid-portal-districts.jsonl (703 tenders). Thresholds: lab/bench.py, top of file.
