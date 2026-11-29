# PROVEN: Scotland: prior information and planned-procurement notices on Public Contracts Scotland, then the contract notice for the same object (notices that name market engagement, a supplier event, an RFI or expressions of interest in title or description)

**Idea.** A Scottish buyer that publishes a prior information notice or a site-only "future contract opportunity", often to invite suppliers to market engagement, is preparing the contract notice for the same thing.
**Rule.** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Public Contracts Scotland open notice API (OCDS, no login, no key)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 648 in the file, 472 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 31%: 147 of 472 (95% interval 27% to 35%) |
| Baseline 1: same organisations, random days away from the signal's own window | 6.1% (organisation level; after the signal: 31%; n=472) |
| Baseline 2: matched organisations without the signal | 1.4% (149 control organisations) |
| Same organisations, same length of time just before the signal | 10% |
| Lift over random days | 5.00 (95% interval 3.44 to 7.27) |
| Lift over matched organisations | 20.21 (95% interval 9.72 to 42.02) |
| Lead time (signal to tender) | median 119.0 days; middle half 73.5 to 189.5; 92% at least 30 days ahead (n=147) |
| Real tenders in scope | 8277; caught 240 (2.9%); missed 8037 |
| Of those in Viran's dataset | 15 in scope, 0 caught |

## What to tune: how long we wait for the contract notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 537 | 22% (117) | 2.0% (164 of 8277) | 5.10 |
| balanced | 365 | 472 | 31% (147) | 2.9% (240 of 8277) | 5.00 |
| wide | 540 | 392 | 35% (139) | 3.2% (265 of 8277) | 4.25 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 472 scoreable signals (need 30)
- PASS **hit rate**: 31%, 95% interval 27% to 35% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 5.00 (95% interval 3.44 to 7.27) over a baseline of 6.1%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 20.21 (95% interval 9.72 to 42.02) over a baseline of 1.4%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 119.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-12-19: before 33% (109 of 330), after 27% (38 of 142)

## Leakage
- Signals with any linked tender: 193. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-12-19: before 33% (109 of 330), after 27% (38 of 142). Holds.

## Organisations
- 137 organisations in the signals, 128 found as buyers in the corpus (124 exact name, 1 by name inside name, 3 by key words, 0 by national id); 9 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-12-07: Angus Council, Community Recovery Service - Request for Information (DEC466254). [source](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=DEC466254)  
  **Predicted** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days. Window closes 2023-12-07.  
  **Happened** 2023-06-12, 187 days later: Angus Council, Community Recovery Service. [pcs:JUN480885](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=JUN480885)
- **Saw** 2023-01-18: City of Edinburgh Council, Heat Network Opportunity at Granton Waterfront, Edinburgh (JAN468841). [source](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=JAN468841)  
  **Predicted** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days. Window closes 2024-01-18.  
  **Happened** 2023-05-17, 119 days later: City of Edinburgh Council, Heat Network Opportunity at Granton Waterfront, Edinburgh. [pcs:MAY478621](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=MAY478621)
- **Saw** 2024-03-13: University of Strathclyde, Supply Delivery and Installation of a High-Performance Orbital TIG Welding System for In-Process Ultrasonic Inspection (MAR500836). [source](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=MAR500836)  
  **Predicted** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days. Window closes 2025-03-13.  
  **Happened** 2024-05-24, 72 days later: University of Strathclyde, Supply Delivery and Installation of a High-Performance Orbital TIG Welding System for In-Process Ultrasonic Inspection. [pcs:MAY505906](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=MAY505906)
- **Saw** 2024-07-09: Inverclyde Council, Design, Fabrication & Installation of Full Scale Replica PS. Comet Replica Boat (JUL509478). [source](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=JUL509478)  
  **Predicted** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days. Window closes 2025-07-09.  
  **Happened** 2025-03-27, 261 days later: Inverclyde Council, COMET Replacement Replica. [pcs:MAR526979](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=MAR526979)
- **Saw** 2024-08-09: North Ayrshire Council, Provision of Corporate Banking Services (AUG511819). [source](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=AUG511819)  
  **Predicted** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days. Window closes 2025-08-09.  
  **Happened** 2024-09-12, 34 days later: North Ayrshire Council, Provision of Corporate Banking Services. [pcs:SEP514163](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=SEP514163)

Signals with no tender (false alarms): 2022-01-12 Scottish Police Authority (JAN437542); 2023-07-27 Renfrewshire Council (JUL484724); 2024-11-25 North Ayrshire Council (NOV519009).
Tenders with no signal (misses): [pcs:NOV569723](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=NOV569723) 2026-11-27; [pcs:NOV569724](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=NOV569724) 2026-11-27; [pcs:NOV569737](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=NOV569737) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-01-05 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-mkt-sco-pcs-calls.jsonl (13996 tenders). Thresholds: lab/bench.py, top of file.
