# PROVEN: Scotland: prior information and planned-procurement notices on Public Contracts Scotland, then the contract notice for the same object (transport only)

**Idea.** A Scottish buyer that publishes a prior information notice or a site-only "future contract opportunity", often to invite suppliers to market engagement, is preparing the contract notice for the same thing.
**Rule.** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Public Contracts Scotland open notice API (OCDS, no login, no key)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 127 in the file, 105 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 51%: 54 of 105 (95% interval 42% to 61%) |
| Baseline 1: same organisations, random days away from the signal's own window | 9.6% (organisation level; after the signal: 51%; n=105) |
| Baseline 2: matched organisations without the signal | 3.2% (110 control organisations) |
| Same organisations, same length of time just before the signal | 10% |
| Lift over random days | 5.17 (95% interval 2.83 to 9.44) |
| Lift over matched organisations | 13.97 (95% interval 5.18 to 37.66) |
| Lead time (signal to tender) | median 86.0 days; middle half 38.0 to 202.8; 82% at least 30 days ahead (n=54) |
| Real tenders in scope | 5626; caught 84 (1.5%); missed 5542 |
| Of those in Viran's dataset | 3 in scope, 0 caught |

## What to tune: how long we wait for the contract notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 117 | 38% (44) | 1.0% (57 of 5626) | 5.74 |
| balanced | 365 | 105 | 51% (54) | 1.5% (84 of 5626) | 5.17 |
| wide | 540 | 86 | 57% (49) | 1.7% (94 of 5626) | 4.58 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 105 scoreable signals (need 30)
- PASS **hit rate**: 51%, 95% interval 42% to 61% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 5.17 (95% interval 2.83 to 9.44) over a baseline of 9.6%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 13.97 (95% interval 5.18 to 37.66) over a baseline of 3.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 86.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-12-12: before 56% (41 of 73), after 41% (13 of 32)

## Leakage
- Signals with any linked tender: 65. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-12-12: before 56% (41 of 73), after 41% (13 of 32). Holds.

## Organisations
- 59 organisations in the signals, 58 found as buyers in the corpus (56 exact name, 1 by name inside name, 1 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-02-08: West Lothian Council, WLC Large Vehicle Transport DPS (FEB440063). [source](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=FEB440063)  
  **Predicted** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days. Window closes 2023-02-08.  
  **Happened** 2022-03-18, 38 days later: West Lothian Council, WLC Large Vehicle Transport DPS. [pcs:MAR443832](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=MAR443832)
- **Saw** 2022-04-26: Scottish Ambulance Service, Procurement of a National Air Ambulance Service for The Scottish Ambulance Service (APR446784). [source](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=APR446784)  
  **Predicted** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days. Window closes 2023-04-26.  
  **Happened** 2022-07-19, 84 days later: Scottish Ambulance Service, National Air Ambulance Service for The Scottish Ambulance Service. [pcs:JUL454212](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=JUL454212)
- **Saw** 2022-07-08: The City of Edinburgh Council, The Manufacturing, Installation and Maintenance of Street Naming Signage (JUL453553). [source](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=JUL453553)  
  **Predicted** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days. Window closes 2023-07-08.  
  **Happened** 2023-01-26, 202 days later: The City of Edinburgh Council, The Manufacturing, Installation and Maintenance of Street Naming Signage. [pcs:JAN469580](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=JAN469580)
- **Saw** 2024-05-15: East Lothian Council, Provision of Taxi and Private Hire Passenger Transport Service (East Lothian Council) (MAY505269). [source](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=MAY505269)  
  **Predicted** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days. Window closes 2025-05-15.  
  **Happened** 2024-06-11, 27 days later: East Lothian Council, Provision of Taxi and Private Hire Passenger Transport Service (East Lothian Council). [pcs:JUN507213](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=JUN507213)
- **Saw** 2024-07-09: Glasgow City Council, Glasgow Bike Hire Scheme 2025 (JUL509446). [source](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=JUL509446)  
  **Predicted** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days. Window closes 2025-07-09.  
  **Happened** 2025-04-01, 266 days later: Glasgow City Council, Glasgow Bike Hire Scheme 2025. [pcs:APR527269](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=APR527269)

Signals with no tender (false alarms): 2022-03-25 Fife Council (MAR444520); 2023-12-22 Dumfries and Galloway Council (DEC495539); 2025-02-21 East Lothian Council (FEB524472).
Tenders with no signal (misses): [pcs:NOV569724](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=NOV569724) 2026-11-27; [pcs:NOV569751](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=NOV569751) 2026-11-27; [pcs:NOV569752](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=NOV569752) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-01-05 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-mkt-sco-pcs-calls.jsonl (13996 tenders). Thresholds: lab/bench.py, top of file.
