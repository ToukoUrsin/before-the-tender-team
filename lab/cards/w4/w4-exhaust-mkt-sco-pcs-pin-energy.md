# PARTIAL: Scotland: prior information and planned-procurement notices on Public Contracts Scotland, then the contract notice for the same object (energy only)

**Idea.** A Scottish buyer that publishes a prior information notice or a site-only "future contract opportunity", often to invite suppliers to market engagement, is preparing the contract notice for the same thing.
**Rule.** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Public Contracts Scotland open notice API (OCDS, no login, no key)

**Verdict: PARTIAL.** fails: enough signals (22 scoreable signals (need 30)); fails: beats the same organisations on random days (lift 5.00 (95% interval 0.96 to 26.17) over a baseline of 4.5%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 6.82 (95% interval 1.00 to 46.31) over a baseline of 2.7%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 28 in the file, 22 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 32%: 7 of 22 (95% interval 16% to 53%) |
| Baseline 1: same organisations, random days away from the signal's own window | 4.5% (organisation level; after the signal: 32%; n=22) |
| Baseline 2: matched organisations without the signal | 2.7% (51 control organisations) |
| Same organisations, same length of time just before the signal | 13% |
| Lift over random days | 5.00 (95% interval 0.96 to 26.17) |
| Lift over matched organisations | 6.82 (95% interval 1.00 to 46.31) |
| Lead time (signal to tender) | median 146.0 days; middle half 129.0 to 232.0; 86% at least 30 days ahead (n=7) |
| Real tenders in scope | 3145; caught 11 (0.4%); missed 3134 |
| Of those in Viran's dataset | 2 in scope, 0 caught |

## What to tune: how long we wait for the contract notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 26 | 19% (5) | 0.2% (5 of 3145) | 2.93 |
| balanced | 365 | 22 | 32% (7) | 0.4% (11 of 3145) | 5.00 |
| wide | 540 | 21 | 29% (6) | 0.4% (11 of 3145) | 4.33 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 22 scoreable signals (need 30)
- PASS **hit rate**: 32%, 95% interval 16% to 53% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 5.00 (95% interval 0.96 to 26.17) over a baseline of 4.5%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 6.82 (95% interval 1.00 to 46.31) over a baseline of 2.7%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 146.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-05-31: before 33% (4 of 12), after 30% (3 of 10)

## Leakage
- Signals with any linked tender: 9. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2023-05-31: before 33% (4 of 12), after 30% (3 of 10). Holds.

## Organisations
- 21 organisations in the signals, 21 found as buyers in the corpus (21 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-07-01: South Lanarkshire Council, Maintenance of Biomass Boilers & Supply & Delivery of Biomass Pellets (JUL452889). [source](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=JUL452889)  
  **Predicted** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days. Window closes 2023-07-01.  
  **Happened** 2022-07-28, 27 days later: South Lanarkshire Council, Maintenance of Biomass Boilers & Supply & Delivery of Biomass Pellets. [pcs:JUL454935](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=JUL454935)
- **Saw** 2023-01-18: City of Edinburgh Council, Heat Network Opportunity at Granton Waterfront, Edinburgh (JAN468841). [source](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=JAN468841)  
  **Predicted** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days. Window closes 2024-01-18.  
  **Happened** 2023-05-17, 119 days later: City of Edinburgh Council, Heat Network Opportunity at Granton Waterfront, Edinburgh. [pcs:MAY478621](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=MAY478621)
- **Saw** 2023-01-23: Scottish Government, Scottish Procurement Framework Agreement for the Supply of Natural Gas (JAN469301). [source](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=JAN469301)  
  **Predicted** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days. Window closes 2024-01-23.  
  **Happened** 2023-10-18, 268 days later: Scottish Government, The Importance of Natural Capital in Scotland. [pcs:OCT490723](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=OCT490723)
- **Saw** 2023-03-14: Scottish Government, Scottish Procurement Framework Agreement for Water and Waste Water Billing Services (MAR473674). [source](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=MAR473674)  
  **Predicted** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days. Window closes 2024-03-13.  
  **Happened** 2023-09-26, 196 days later: Scottish Government, Water and Waste Water Billing Services. [pcs:SEP489119](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=SEP489119)
- **Saw** 2024-06-11: Fife Council, Biomass Boiler Operation, Maintenance and Fuel Supply (JUN507240). [source](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=JUN507240)  
  **Predicted** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days. Window closes 2025-06-11.  
  **Happened** 2024-11-04, 146 days later: Fife Council, Biomass Boiler Operation, Maintenance and Fuel Supply. [pcs:NOV517505](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=NOV517505)

Signals with no tender (false alarms): 2022-03-01 East Lothian Council (MAR442071); 2022-12-20 Highland Council (DEC467288); 2024-05-20 Fife Council (MAY505598).
Tenders with no signal (misses): [pcs:NOV569724](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=NOV569724) 2026-11-27; [pcs:NOV569612](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=NOV569612) 2026-11-26; [pcs:NOV569336](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=NOV569336) 2026-11-23.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-01-05 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-mkt-sco-pcs-calls.jsonl (13996 tenders). Thresholds: lab/bench.py, top of file.
