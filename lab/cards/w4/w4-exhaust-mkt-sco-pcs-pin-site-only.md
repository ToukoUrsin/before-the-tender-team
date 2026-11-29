# PROVEN: Scotland: prior information and planned-procurement notices on Public Contracts Scotland, then the contract notice for the same object (site-only planned-procurement notices (type 101, not on Find a Tender))

**Idea.** A Scottish buyer that publishes a prior information notice or a site-only "future contract opportunity", often to invite suppliers to market engagement, is preparing the contract notice for the same thing.
**Rule.** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Public Contracts Scotland open notice API (OCDS, no login, no key)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1719 in the file, 1333 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 35%: 471 of 1333 (95% interval 33% to 38%) |
| Baseline 1: same organisations, random days away from the signal's own window | 5.5% (organisation level; after the signal: 35%; n=1333) |
| Baseline 2: matched organisations without the signal | 1.1% (142 control organisations) |
| Same organisations, same length of time just before the signal | 7.0% |
| Lift over random days | 6.42 (95% interval 5.08 to 8.11) |
| Lift over matched organisations | 32.52 (95% interval 19.39 to 54.53) |
| Lead time (signal to tender) | median 61.0 days; middle half 26.5 to 128.0; 72% at least 30 days ahead (n=471) |
| Real tenders in scope | 10119; caught 664 (6.6%); missed 9455 |
| Of those in Viran's dataset | 18 in scope, 3 caught |

## What to tune: how long we wait for the contract notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1496 | 31% (471) | 5.5% (553 of 10119) | 8.93 |
| balanced | 365 | 1333 | 35% (471) | 6.6% (664 of 10119) | 6.42 |
| wide | 540 | 1124 | 37% (411) | 6.9% (702 of 10119) | 4.89 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1333 scoreable signals (need 30)
- PASS **hit rate**: 35%, 95% interval 33% to 38% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 6.42 (95% interval 5.08 to 8.11) over a baseline of 5.5%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 32.52 (95% interval 19.39 to 54.53) over a baseline of 1.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 61.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-10-15: before 33% (311 of 933), after 40% (160 of 400)

## Leakage
- Signals with any linked tender: 618. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 33 (7.0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-10-15: before 33% (311 of 933), after 40% (160 of 400). Holds.

## Organisations
- 225 organisations in the signals, 208 found as buyers in the corpus (200 exact name, 5 by name inside name, 3 by key words, 0 by national id); 17 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-07-01: Scottish Prison Service, Replacement Kitchen Gate and Vehicle Gate Control Panels at HMP Glenochil (JUL452953). [source](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=JUL452953)  
  **Predicted** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days. Window closes 2023-07-01.  
  **Happened** 2022-08-31, 61 days later: Scottish Prison Service, Replacement Kitchen Gate and Vehicle Gate Control Panels at HMP Glenochil. [pcs:AUG457804](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=AUG457804)
- **Saw** 2024-11-13: Loch Lomond & The Trossachs National Park Authority, Loch Lomond Rainforest - Surveys (NOV518187). [source](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=NOV518187)  
  **Predicted** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days. Window closes 2025-11-13.  
  **Happened** 2025-03-21, 128 days later: Loch Lomond & The Trossachs National Park Authority, Loch Lomond Rainforest - site surveys and habitat management plans. [pcs:MAR526568](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=MAR526568)
- **Saw** 2025-04-09: East Lothian Council, Community Support Framework (APR528047). [source](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=APR528047)  
  **Predicted** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days. Window closes 2026-04-09.  
  **Happened** 2025-05-05, 26 days later: East Lothian Council, Therapeutic Intervention Services. [pcs:MAY529571](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=MAY529571)
- **Saw** 2025-08-20: Scottish Prison Service, SPS-10990 Window Hinge Replacements at HMP Perth Phase 2 (AUG537350). [source](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=AUG537350)  
  **Predicted** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days. Window closes 2026-08-20.  
  **Happened** 2025-08-28, 8 days later: Scottish Prison Service, SPS-10990 Window Hinge Replacements at HMP Perth Phase 2. [pcs:AUG537994](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=AUG537994)
- **Saw** 2025-11-06: Aberdeenshire Council, Collection, Treatment and Recycling of Street Sweepings and Gully Waste (NOV542968). [source](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=NOV542968)  
  **Predicted** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days. Window closes 2026-11-06.  
  **Happened** 2026-06-01, 207 days later: Aberdeenshire Council, Collection, Treatment and Recycling of Street Sweepings and Gully Waste. [pcs:JUN556910](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=JUN556910)

Signals with no tender (false alarms): 2022-01-05 South Ayrshire Council (JAN436952); 2023-09-12 South Lanarkshire Council (SEP488122); 2024-08-06 Scottish Parliamentary Corporate Body (AUG511421).
Tenders with no signal (misses): [pcs:NOV569723](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=NOV569723) 2026-11-27; [pcs:NOV569724](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=NOV569724) 2026-11-27; [pcs:NOV569734](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=NOV569734) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-01-05 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-mkt-sco-pcs-calls.jsonl (13996 tenders). Thresholds: lab/bench.py, top of file.
