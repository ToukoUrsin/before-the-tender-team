# PROVEN: Scotland: prior information and planned-procurement notices on Public Contracts Scotland, then the contract notice for the same object (construction only)

**Idea.** A Scottish buyer that publishes a prior information notice or a site-only "future contract opportunity", often to invite suppliers to market engagement, is preparing the contract notice for the same thing.
**Rule.** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Public Contracts Scotland open notice API (OCDS, no login, no key)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 856 in the file, 669 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 47%: 312 of 669 (95% interval 43% to 50%) |
| Baseline 1: same organisations, random days away from the signal's own window | 7.4% (organisation level; after the signal: 47%; n=669) |
| Baseline 2: matched organisations without the signal | 1.1% (149 control organisations) |
| Same organisations, same length of time just before the signal | 9.5% |
| Lift over random days | 6.21 (95% interval 4.71 to 8.20) |
| Lift over matched organisations | 41.67 (95% interval 20.36 to 85.28) |
| Lead time (signal to tender) | median 56.0 days; middle half 25.0 to 132.2; 71% at least 30 days ahead (n=312) |
| Real tenders in scope | 8584; caught 430 (5.0%); missed 8154 |
| Of those in Viran's dataset | 11 in scope, 1 caught |

## What to tune: how long we wait for the contract notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 745 | 41% (303) | 4.1% (353 of 8584) | 8.21 |
| balanced | 365 | 669 | 47% (312) | 5.0% (430 of 8584) | 6.21 |
| wide | 540 | 571 | 50% (283) | 5.5% (469 of 8584) | 4.62 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 669 scoreable signals (need 30)
- PASS **hit rate**: 47%, 95% interval 43% to 50% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 6.21 (95% interval 4.71 to 8.20) over a baseline of 7.4%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 41.67 (95% interval 20.36 to 85.28) over a baseline of 1.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 56.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-09-27: before 45% (209 of 468), after 51% (103 of 201)

## Leakage
- Signals with any linked tender: 409. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 23 (7.4%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-09-27: before 45% (209 of 468), after 51% (103 of 201). Holds.

## Organisations
- 162 organisations in the signals, 149 found as buyers in the corpus (145 exact name, 2 by name inside name, 2 by key words, 0 by national id); 13 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-01-26: Renfrewshire Council, Refurbishment of Primary School Kitchens (JAN469577). [source](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=JAN469577)  
  **Predicted** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days. Window closes 2024-01-26.  
  **Happened** 2023-03-23, 56 days later: Renfrewshire Council, Refurbishment of Primary School Kitchens. [pcs:MAR474405](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=MAR474405)
- **Saw** 2023-09-28: Argyll and Bute Council, Surface Dressing Works – Dynamic Purchasing System 2024-2034 (SEP489298). [source](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=SEP489298)  
  **Predicted** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days. Window closes 2024-09-27.  
  **Happened** 2023-10-23, 25 days later: Argyll and Bute Council, Surface Dressing Works – Dynamic Purchasing System 2024-2034. [pcs:OCT491035](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=OCT491035)
- **Saw** 2024-06-21: University Of Edinburgh, Painting and Decorating Framework (JUN508058). [source](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=JUN508058)  
  **Predicted** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days. Window closes 2025-06-21.  
  **Happened** 2025-01-08, 201 days later: University Of Edinburgh, Painting and Decorating Framework. [pcs:JAN521275](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=JAN521275)
- **Saw** 2024-11-25: The City of Edinburgh Council, Contractor Works Framework Agreement (NOV518932). [source](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=NOV518932)  
  **Predicted** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days. Window closes 2025-11-25.  
  **Happened** 2024-12-02, 7 days later: The City of Edinburgh Council, New Build Housing Framework Agreement. [pcs:DEC519415](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=DEC519415)
- **Saw** 2025-06-10: LHC Procurement Group for the Scottish Procurement Alliance (SPA), Scottish Procurement Alliance - Pre-tender Engagement for upcoming - Public Buildings & Infrastructure Framework (PB4) (JUN532188). [source](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=JUN532188)  
  **Predicted** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days. Window closes 2026-06-10.  
  **Happened** 2025-10-20, 132 days later: LHC Procurement Group for the Scottish Procurement Alliance (SPA), Public Buildings Construction and Infrastructure. [pcs:OCT541813](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=OCT541813)

Signals with no tender (false alarms): 2022-01-05 South Ayrshire Council (JAN436952); 2023-09-07 Hillcrest (SEP487808); 2024-07-31 Laing O'Rourke Delivery Ltd (JUL511060).
Tenders with no signal (misses): [pcs:NOV569723](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=NOV569723) 2026-11-27; [pcs:NOV569724](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=NOV569724) 2026-11-27; [pcs:NOV569753](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=NOV569753) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-01-05 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-mkt-sco-pcs-calls.jsonl (13996 tenders). Thresholds: lab/bench.py, top of file.
