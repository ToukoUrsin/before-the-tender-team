# PROVEN: Scotland: prior information and planned-procurement notices on Public Contracts Scotland, then the contract notice for the same object (it only)

**Idea.** A Scottish buyer that publishes a prior information notice or a site-only "future contract opportunity", often to invite suppliers to market engagement, is preparing the contract notice for the same thing.
**Rule.** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Public Contracts Scotland open notice API (OCDS, no login, no key)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 368 in the file, 267 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 25%: 66 of 267 (95% interval 20% to 30%) |
| Baseline 1: same organisations, random days away from the signal's own window | 4.2% (organisation level; after the signal: 25%; n=267) |
| Baseline 2: matched organisations without the signal | 1.0% (155 control organisations) |
| Same organisations, same length of time just before the signal | 6.4% |
| Lift over random days | 5.67 (95% interval 3.12 to 10.30) |
| Lift over matched organisations | 21.45 (95% interval 6.96 to 66.15) |
| Lead time (signal to tender) | median 122.0 days; middle half 61.2 to 197.2; 89% at least 30 days ahead (n=66) |
| Real tenders in scope | 7883; caught 96 (1.2%); missed 7787 |
| Of those in Viran's dataset | 10 in scope, 1 caught |

## What to tune: how long we wait for the contract notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 308 | 19% (58) | 0.9% (70 of 7883) | 6.35 |
| balanced | 365 | 267 | 25% (66) | 1.2% (96 of 7883) | 5.67 |
| wide | 540 | 222 | 29% (65) | 1.4% (108 of 7883) | 4.68 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 267 scoreable signals (need 30)
- PASS **hit rate**: 25%, 95% interval 20% to 30% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 5.67 (95% interval 3.12 to 10.30) over a baseline of 4.2%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 21.45 (95% interval 6.96 to 66.15) over a baseline of 1.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 122.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-09: before 27% (51 of 189), after 19% (15 of 78)

## Leakage
- Signals with any linked tender: 93. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (3.0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-01-09: before 27% (51 of 189), after 19% (15 of 78). Holds.

## Organisations
- 104 organisations in the signals, 101 found as buyers in the corpus (99 exact name, 1 by name inside name, 1 by key words, 0 by national id); 3 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-01-07: CalMac Ferries Limited, Asset Management Technology Project (JAN437199). [source](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=JAN437199)  
  **Predicted** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days. Window closes 2023-01-07.  
  **Happened** 2022-07-12, 186 days later: CalMac Ferries Limited, ASSET MANAGEMENT TECHNOLOGY SOFTWARE SOLUTION (CMMS). [pcs:JUL453761](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=JUL453761)
- **Saw** 2023-06-23: Scottish Government, Heat in Buildings Scotland National Scheme Quality Assurance and Audit Contract (JUN481868). [source](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=JUN481868)  
  **Predicted** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days. Window closes 2024-06-22.  
  **Happened** 2023-08-23, 61 days later: Scottish Government, THE PROVISION OF A HEAT IN BUILDINGS SCOTLAND NATIONAL SCHEME QUALITY ASSURANCE AND AUDIT (QAA). [pcs:AUG486652](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=AUG486652)
- **Saw** 2024-02-07: Loch Lomond & The Trossachs National Park Authority, New Website, Hosting, Annual Support and Maintenance (FEB498246). [source](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=FEB498246)  
  **Predicted** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days. Window closes 2025-02-06.  
  **Happened** 2024-03-07, 29 days later: Loch Lomond & The Trossachs National Park Authority, New Website, Hosting, Annual Support and Maintenance. [pcs:MAR500395](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=MAR500395)
- **Saw** 2024-12-03: Angus Council, Provision of Election Services (DEC519476). [source](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=DEC519476)  
  **Predicted** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days. Window closes 2025-12-03.  
  **Happened** 2025-04-01, 119 days later: Angus Council, Provision of Election Services. [pcs:APR527276](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=APR527276)
- **Saw** 2025-10-21: NHS 24, NHS24 Workforce Management Solution – Market Review PIN (OCT541881). [source](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=OCT541881)  
  **Predicted** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days. Window closes 2026-10-21.  
  **Happened** 2026-07-03, 255 days later: NHS 24, NHS24 Workforce Management Solution. [pcs:JUL559405](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=JUL559405)

Signals with no tender (false alarms): 2022-01-18 East Ayrshire Council (JAN438002); 2023-10-17 Scottish Courts and Tribunals Service (OCT490655); 2025-01-07 Scottish Prison Service (JAN521238).
Tenders with no signal (misses): [pcs:NOV569723](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=NOV569723) 2026-11-27; [pcs:NOV569724](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=NOV569724) 2026-11-27; [pcs:NOV569737](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=NOV569737) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-01-05 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-mkt-sco-pcs-calls.jsonl (13996 tenders). Thresholds: lab/bench.py, top of file.
