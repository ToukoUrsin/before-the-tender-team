# DEAD: Scotland: schools flagged 'investment plans' in the School Estate Statistics, then a council works or design tender naming the school

**Idea.** The same yearly table flags each school that has a funded plan for major investment; the flag should be followed by a design-team or main-contractor tender naming the school.
**Rule.** If a school carries the 'investment plans' flag in the yearly School Estate Statistics, expect a works or design tender (CPV 45, 71, 5070, 5071, 4421) of its council that names the school within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Scottish Government, School Estate Statistics, supplementary tables (school level data: condition, suitability, investment plans)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.84, interval 0.55 to 1.28, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 590 in the file, 336 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 10%: 34 of 336 (95% interval 7.3% to 14%) |
| Baseline 1: same organisations, random days away from the signal's own window | 12% (organisation level; after the signal: 10%; n=336) |
| Baseline 2: matched organisations without the signal | 0% (5 control organisations) |
| Same organisations, same length of time just before the signal | 14% |
| Lift over random days | 0.84 (95% interval 0.55 to 1.28) |
| Lift over matched organisations | 69.00 (95% interval 4.25 to 1120.91) |
| Lead time (signal to tender) | median 215.5 days; middle half 104.2 to 416.0; 94% at least 30 days ahead (n=34) |
| Real tenders in scope | 3046; caught 40 (1.3%); missed 3006 |
| Of those in Viran's dataset | 1 in scope, 0 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 461 | 6.1% (28) | 1.3% (39 of 3046) | 0.93 |
| balanced | 730 | 336 | 10% (34) | 1.3% (40 of 3046) | 0.84 |
| wide | 1095 | 246 | 13% (32) | 1.4% (41 of 3046) | 0.80 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 336 scoreable signals (need 30)
- FAIL **hit rate**: 10%, 95% interval 7.3% to 14% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.84 (95% interval 0.55 to 1.28) over a baseline of 12%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 69.00 (95% interval 4.25 to 1120.91) over a baseline of 0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 215.5 days (need 30)
- FAIL **holds after the cut date**: cut 2023-09-05: before 11% (26 of 246), after 8.9% (8 of 90)

## Leakage
- Signals with any linked tender: 52. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (2.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-09-05: before 11% (26 of 246), after 8.9% (8 of 90). Does not hold.

## Organisations
- 29 organisations in the signals, 29 found as buyers in the corpus (29 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-09-06: South Ayrshire Council, Girvan Primary School (South Ayrshire, Primary): condition B, suitability B, investment plan flag 1 (School Estate Statistics 2022) (SES-2022-8233322). [source](https://www.gov.scot/publications/school-estate-statistics-2022/documents/)  
  **Predicted** If a school carries the 'investment plans' flag in the yearly School Estate Statistics, expect a works or design tender (CPV 45, 71, 5070, 5071, 4421) of its council that names the school within 730 days. Window closes 2024-09-05.  
  **Happened** 2024-04-10, 582 days later: South Ayrshire Council, Boiler Replacement: Girvan Academy & Coylton Primary School. [pcs:APR502780](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=APR502780)
- **Saw** 2023-09-05: Renfrewshire Council, Our Lady Of Peace Primary School (Renfrewshire, Primary): condition B, suitability B, investment plan flag 1 (School Estate Statistics 2023) (SES-2023-8623724). [source](https://www.gov.scot/publications/school-estate-statistics-2023/documents/)  
  **Predicted** If a school carries the 'investment plans' flag in the yearly School Estate Statistics, expect a works or design tender (CPV 45, 71, 5070, 5071, 4421) of its council that names the school within 730 days. Window closes 2025-09-04.  
  **Happened** 2023-12-18, 104 days later: Renfrewshire Council, Our Lady of Peace Primary School Rewire. [pcs:DEC495096](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=DEC495096)
- **Saw** 2023-09-05: The Highland Council, Nairn Academy (Highland, Secondary): condition C, suitability C, investment plan flag 1 (School Estate Statistics 2023) (SES-2023-5153131). [source](https://www.gov.scot/publications/school-estate-statistics-2023/documents/)  
  **Predicted** If a school carries the 'investment plans' flag in the yearly School Estate Statistics, expect a works or design tender (CPV 45, 71, 5070, 5071, 4421) of its council that names the school within 730 days. Window closes 2025-09-04.  
  **Happened** 2024-10-16, 407 days later: The Highland Council, Nairn Academy - New School - Clerk of Works. [pcs:OCT516334](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=OCT516334)
- **Saw** 2024-09-10: South Ayrshire Council, Doonfoot Primary School (South Ayrshire, Primary): condition B, suitability B, investment plan flag 1 (School Estate Statistics 2024) (SES-2024-8233020). [source](https://www.gov.scot/publications/school-estate-statistics-2024/documents/)  
  **Predicted** If a school carries the 'investment plans' flag in the yearly School Estate Statistics, expect a works or design tender (CPV 45, 71, 5070, 5071, 4421) of its council that names the school within 730 days. Window closes 2026-09-10.  
  **Happened** 2025-04-11, 213 days later: South Ayrshire Council, Doonfoot PS ASN Base Classes and Associated Spaces. [pcs:APR528196](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=APR528196)
- **Saw** 2024-09-10: The Highland Council, Nairn Academy (Highland, Secondary): condition D, suitability C, investment plan flag 1 (School Estate Statistics 2024) (SES-2024-5153131). [source](https://www.gov.scot/publications/school-estate-statistics-2024/documents/)  
  **Predicted** If a school carries the 'investment plans' flag in the yearly School Estate Statistics, expect a works or design tender (CPV 45, 71, 5070, 5071, 4421) of its council that names the school within 730 days. Window closes 2026-09-10.  
  **Happened** 2024-10-16, 36 days later: The Highland Council, Nairn Academy - New School - Clerk of Works. [pcs:OCT516334](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=OCT516334)

Signals with no tender (false alarms): 2021-09-07 North Ayrshire Council (SES-2021-8217742); 2022-09-06 Perth & Kinross Council (SES-2022-5352029); 2023-09-05 Perth & Kinross Council (SES-2023-5350131).
Tenders with no signal (misses): [pcs:NOV569723](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=NOV569723) 2026-11-27; [fts:112583-2026](https://www.find-tender.service.gov.uk/Notice/112583-2026) 2026-11-27; [pcs:NOV569612](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=NOV569612) 2026-11-26.

Corpus: 4,720,359 notices (2,120,847 calls), 2019-01-03 to 2026-11-27; plus lab/corpus_extra/w4-asset-age-sct-council-notices.jsonl (9961 tenders). Thresholds: lab/bench.py, top of file.
