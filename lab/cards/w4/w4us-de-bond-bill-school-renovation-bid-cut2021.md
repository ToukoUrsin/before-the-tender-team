# PARTIAL: Delaware: a school is named in the yearly bond act, then the district advertises renovation or construction work at that school (filter and window cho (audit re-score: tender list cut at 2021-01-01)

**Idea.** Delaware pays 60 to 80 percent of school construction through the yearly Bond and Capital Improvements Act. Its project schedule lists each school project by district and school with the dollars for the year. School districts must advertise public works on the state bid portal. Third state for the same pattern as Massachusetts and Connecticut: a state funding list names the school, the local buyer then advertises. This file keeps only bids whose title has a renovation or construction word (renovation, addition, bid pack, new, construction, demolition, site work, foundation, mechanical, MEP) and waits 730 days. Both choices were made after the first count of the plain rule, so read it as a tuned variant.
**Rule.** If a Delaware school is named for the first time in the school project lines of the yearly Bond and Capital Improvements Act, expect a renovation or construction bid from that school district naming the school on the state bid portal within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Delaware General Assembly, Bond and Capital Improvements Acts for fiscal years 2020 to 2026, Section 1 Addendum (capital project schedule)

**Verdict: PARTIAL.** fails: enough signals (26 scoreable signals (need 30)); fails: beats the same organisations on random days (lift 2.90 (95% interval 1.18 to 7.16) over a baseline of 17%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 45 in the file, 26 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 54%: 14 of 26 (95% interval 35% to 71%) |
| Baseline 1: same organisations, random days away from the signal's own window | 17% (organisation level; after the signal: 52%; n=25) |
| Baseline 2: matched organisations without the signal | 0% (3 control organisations) |
| Same organisations, same length of time just before the signal | 18% |
| Lift over random days | 2.90 (95% interval 1.18 to 7.16) |
| Lift over matched organisations | 29.00 (95% interval 1.82 to 462.02) |
| Lead time (signal to tender) | median 609.0 days; middle half 541.0 to 675.8; 100% at least 30 days ahead (n=14) |
| Real tenders in scope | 156; caught 27 (17%); missed 129 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the bid
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 547 | 26 | 19% (5) | 7.0% (11 of 156) | 1.42 |
| balanced | 730 | 26 | 54% (14) | 17% (27 of 156) | 2.90 |
| wide | 912 | 10 | 50% (5) | 23% (36 of 156) | 3.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 26 scoreable signals (need 30)
- PASS **hit rate**: 54%, 95% interval 35% to 71% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 2.90 (95% interval 1.18 to 7.16) over a baseline of 17%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 29.00 (95% interval 1.82 to 462.02) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 609.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-06-30: before 40% (4 of 10), after 62% (10 of 16)

## Leakage
- Signals with any linked tender: 22. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-06-30: before 40% (4 of 10), after 62% (10 of 16). Holds.

## Organisations
- 15 organisations in the signals, 15 found as buyers in the corpus (15 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-06-30: New Castle County Vo-Tech School District, Delaware Bond and Capital Improvements Act for fiscal year 2023, school project line: NCCVT, Paul M. Hodgson Replacement, 29,910,500 dollars. (FY2023|NCC|PAUL HODGSON). [source](https://legis.delaware.gov/SessionLaws/Chapter/GetPdfDocument?fileAttachmentId=573032)  
  **Predicted** If a Delaware school is named for the first time in the school project lines of the yearly Bond and Capital Improvements Act, expect a renovation or construction bid from that school district naming the school on the state bid portal within 730 days. Window closes 2024-06-29.  
  **Happened** 2023-07-24, 389 days later: New Castle County Vo-Tech School District, [DE-BID] Hodgson Votech High School Sitework & Utilities. [de-bid:7704](https://mmp.delaware.gov/Bids/Details/7704)
- **Saw** 2024-07-01: Red Clay Consolidated School District, Delaware Bond and Capital Improvements Act for fiscal year 2025, school project line: Red Clay, Stanton MS Renovations, 805,449 dollars. (FY2025|RCCD|STANTON). [source](https://legis.delaware.gov/json/BillDetail/GetPdfDocument?fileAttachmentId=644284)  
  **Predicted** If a Delaware school is named for the first time in the school project lines of the yearly Bond and Capital Improvements Act, expect a renovation or construction bid from that school district naming the school on the state bid portal within 730 days. Window closes 2026-07-01.  
  **Happened** 2026-02-27, 606 days later: Red Clay Consolidated School District, [DE-CONTRACT] Stanton Middle School Renovations. [de-contract:7557](https://mmp.delaware.gov/Contracts/Details/7557)
- **Saw** 2024-07-01: Red Clay Consolidated School District, Delaware Bond and Capital Improvements Act for fiscal year 2025, school project line: Red Clay, Heritage ES Renovations, 3,418,310 dollars. (FY2025|RCCD|HERITAGE). [source](https://legis.delaware.gov/json/BillDetail/GetPdfDocument?fileAttachmentId=644284)  
  **Predicted** If a Delaware school is named for the first time in the school project lines of the yearly Bond and Capital Improvements Act, expect a renovation or construction bid from that school district naming the school on the state bid portal within 730 days. Window closes 2026-07-01.  
  **Happened** 2025-12-22, 539 days later: Red Clay Consolidated School District, [DE-CONTRACT] Heritage Elementary Renovations. [de-contract:7551](https://mmp.delaware.gov/Contracts/Details/7551)
- **Saw** 2024-07-01: Red Clay Consolidated School District, Delaware Bond and Capital Improvements Act for fiscal year 2025, school project line: Red Clay, Dickinson HS Renovations, 668,677 dollars. (FY2025|RCCD|DICKINSON). [source](https://legis.delaware.gov/json/BillDetail/GetPdfDocument?fileAttachmentId=644284)  
  **Predicted** If a Delaware school is named for the first time in the school project lines of the yearly Bond and Capital Improvements Act, expect a renovation or construction bid from that school district naming the school on the state bid portal within 730 days. Window closes 2026-07-01.  
  **Happened** 2026-05-07, 675 days later: Red Clay Consolidated School District, [DE-CONTRACT] Dickinson High School Renovations. [de-contract:7491](https://mmp.delaware.gov/Contracts/Details/7491)
- **Saw** 2024-07-01: Red Clay Consolidated School District, Delaware Bond and Capital Improvements Act for fiscal year 2025, school project line: Red Clay, McKean HS Renovations, 1,080,144 dollars. (FY2025|RCCD|MCKEAN). [source](https://legis.delaware.gov/json/BillDetail/GetPdfDocument?fileAttachmentId=644284)  
  **Predicted** If a Delaware school is named for the first time in the school project lines of the yearly Bond and Capital Improvements Act, expect a renovation or construction bid from that school district naming the school on the state bid portal within 730 days. Window closes 2026-07-01.  
  **Happened** 2026-05-11, 679 days later: Red Clay Consolidated School District, [DE-CONTRACT] Renovations - McKean High School. [de-contract:7565](https://mmp.delaware.gov/Contracts/Details/7565)

Signals with no tender (false alarms): 2021-07-01 Capital School District (FY2022|CSD|WILLIAM HENRY); 2022-06-30 Sussex Tech School District (FY2023|SUS|SUSSEX TECH); 2024-07-01 Colonial School District (FY2025|COL|GUNNING BEDFORD).
Tenders with no signal (misses): [de-bid:9391](https://mmp.delaware.gov/Bids/Details/9391) 2026-11-05; [de-bid:9381](https://mmp.delaware.gov/Bids/Details/9381) 2026-10-20; [de-bid:9369](https://mmp.delaware.gov/Bids/Details/9369) 2026-10-16.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-14 to 2026-11-12; plus lab/corpus_extra/w4us-de-state-bid-portal-districts-from2021.jsonl (668 tenders). Thresholds: lab/bench.py, top of file.
