# PROVEN: Scotland: prior information and planned-procurement notices on Public Contracts Scotland, then the contract notice for the same object (notices that name no market engagement)

**Idea.** A Scottish buyer that publishes a prior information notice or a site-only "future contract opportunity", often to invite suppliers to market engagement, is preparing the contract notice for the same thing.
**Rule.** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Public Contracts Scotland open notice API (OCDS, no login, no key)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 2926 in the file, 2294 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 48%: 1100 of 2294 (95% interval 46% to 50%) |
| Baseline 1: same organisations, random days away from the signal's own window | 7.0% (organisation level; after the signal: 48%; n=2294) |
| Baseline 2: matched organisations without the signal | 1.0% (132 control organisations) |
| Same organisations, same length of time just before the signal | 8.5% |
| Lift over random days | 6.85 (95% interval 5.86 to 8.00) |
| Lift over matched organisations | 45.66 (95% interval 30.63 to 68.08) |
| Lead time (signal to tender) | median 77.0 days; middle half 37.0 to 153.0; 80% at least 30 days ahead (n=1100) |
| Real tenders in scope | 11345; caught 1511 (13%); missed 9834 |
| Of those in Viran's dataset | 23 in scope, 5 caught |

## What to tune: how long we wait for the contract notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 2599 | 40% (1032) | 11% (1200 of 11345) | 8.25 |
| balanced | 365 | 2294 | 48% (1100) | 13% (1511 of 11345) | 6.85 |
| wide | 540 | 1964 | 50% (991) | 14% (1625 of 11345) | 5.61 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2294 scoreable signals (need 30)
- PASS **hit rate**: 48%, 95% interval 46% to 50% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 6.85 (95% interval 5.86 to 8.00) over a baseline of 7.0%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 45.66 (95% interval 30.63 to 68.08) over a baseline of 1.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 77.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-10-17: before 46% (733 of 1606), after 53% (367 of 688)

## Leakage
- Signals with any linked tender: 1432. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 43 (3.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-10-17: before 46% (733 of 1606), after 53% (367 of 688). Holds.

## Organisations
- 312 organisations in the signals, 289 found as buyers in the corpus (276 exact name, 8 by name inside name, 5 by key words, 0 by national id); 23 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-05-01: The Highland Council, Time Limited Housing Support Framework Agreement - 2024 (MAY504366). [source](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=MAY504366)  
  **Predicted** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days. Window closes 2025-05-01.  
  **Happened** 2024-10-01, 153 days later: The Highland Council, Time Limited Housing Support Framework Agreement - 2024 - HC. [pcs:OCT515250](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=OCT515250)
- **Saw** 2025-03-31: Scottish Government, Scotland’s Maternity Care Survey 2025 (MAR527206). [source](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=MAR527206)  
  **Predicted** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days. Window closes 2026-03-31.  
  **Happened** 2025-04-15, 15 days later: Scottish Government, Scotland’s Maternity Care Survey 2025. [pcs:APR528353](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=APR528353)
- **Saw** 2025-04-01: Renfrewshire Council, Framework for Social Work Training Courses (APR527296). [source](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=APR527296)  
  **Predicted** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days. Window closes 2026-04-01.  
  **Happened** 2025-05-08, 37 days later: Renfrewshire Council, Framework for Social Work Training Courses. [pcs:MAY529881](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=MAY529881)
- **Saw** 2025-06-17: Scottish Government, Project Gigabit in Scotland - Lot 4 - Fife, Perth and Kinross (JUN532704). [source](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=JUN532704)  
  **Predicted** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days. Window closes 2026-06-17.  
  **Happened** 2026-02-09, 237 days later: Scottish Government, Gigabit Infrastructure Subsidy scheme Lot 4 (Scotland): Fife Perth and Kinross. [pcs:FEB549175](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=FEB549175)
- **Saw** 2025-06-19: Dumfries and Galloway College, Framework Agreement for the Provision of Associate Trainers (JUN532929). [source](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=JUN532929)  
  **Predicted** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days. Window closes 2026-06-19.  
  **Happened** 2025-09-04, 77 days later: Dumfries and Galloway College, Framework Agreement for the Provision of Associate Trainers. [pcs:SEP538529](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=SEP538529)

Signals with no tender (false alarms): 2022-01-05 South Ayrshire Council (JAN436952); 2023-07-18 Scottish Prison Service (JUL484009); 2024-07-31 Laing O'Rourke Delivery Ltd (JUL511071).
Tenders with no signal (misses): [pcs:NOV569723](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=NOV569723) 2026-11-27; [pcs:NOV569724](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=NOV569724) 2026-11-27; [pcs:NOV569734](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=NOV569734) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-01-05 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-mkt-sco-pcs-calls.jsonl (13996 tenders). Thresholds: lab/bench.py, top of file.
