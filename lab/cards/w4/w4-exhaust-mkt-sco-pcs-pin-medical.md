# PROVEN: Scotland: prior information and planned-procurement notices on Public Contracts Scotland, then the contract notice for the same object (medical and lab only)

**Idea.** A Scottish buyer that publishes a prior information notice or a site-only "future contract opportunity", often to invite suppliers to market engagement, is preparing the contract notice for the same thing.
**Rule.** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Public Contracts Scotland open notice API (OCDS, no login, no key)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 150 in the file, 120 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 54%: 65 of 120 (95% interval 45% to 63%) |
| Baseline 1: same organisations, random days away from the signal's own window | 6.2% (organisation level; after the signal: 54%; n=120) |
| Baseline 2: matched organisations without the signal | 1.2% (79 control organisations) |
| Same organisations, same length of time just before the signal | 4.1% |
| Lift over random days | 8.27 (95% interval 4.14 to 16.53) |
| Lift over matched organisations | 34.47 (95% interval 8.33 to 142.65) |
| Lead time (signal to tender) | median 111.0 days; middle half 74.0 to 167.0; 97% at least 30 days ahead (n=65) |
| Real tenders in scope | 2896; caught 92 (3.2%); missed 2804 |
| Of those in Viran's dataset | 4 in scope, 0 caught |

## What to tune: how long we wait for the contract notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 135 | 44% (59) | 2.4% (68 of 2896) | 9.71 |
| balanced | 365 | 120 | 54% (65) | 3.2% (92 of 2896) | 8.27 |
| wide | 540 | 95 | 58% (55) | 3.4% (99 of 2896) | 7.98 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 120 scoreable signals (need 30)
- PASS **hit rate**: 54%, 95% interval 45% to 63% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 8.27 (95% interval 4.14 to 16.53) over a baseline of 6.2%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 34.47 (95% interval 8.33 to 142.65) over a baseline of 1.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 111.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-03-11: before 57% (48 of 84), after 47% (17 of 36)

## Leakage
- Signals with any linked tender: 76. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-03-11: before 57% (48 of 84), after 47% (17 of 36). Holds.

## Organisations
- 34 organisations in the signals, 32 found as buyers in the corpus (32 exact name, 0 by name inside name, 0 by key words, 0 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-01-27: The Common Services Agency (more commonly known as NHS National Services Scotland) ("NSS"), Central Venous Catheters (JAN438882). [source](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=JAN438882)  
  **Predicted** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days. Window closes 2023-01-27.  
  **Happened** 2022-07-13, 167 days later: The Common Services Agency (more commonly known as NHS National Services Scotland) ("NSS"), Central Venous Catheters. [pcs:JUL453882](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=JUL453882)
- **Saw** 2022-03-11: The Common Services Agency (more commonly known as NHS National Services Scotland) ("NSS"), Multi Modality Imaging Equipment and Maintenance Framework (MAR443207). [source](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=MAR443207)  
  **Predicted** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days. Window closes 2023-03-11.  
  **Happened** 2022-06-30, 111 days later: The Common Services Agency (more commonly known as NHS National Services Scotland) ("NSS"), NP167/22 Multi Modality Imaging Equipment and Maintenance Framework. [pcs:JUN452730](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=JUN452730)
- **Saw** 2022-05-03: NHS National Services Scotland, Continence Pads and Garments (MAY447352). [source](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=MAY447352)  
  **Predicted** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days. Window closes 2023-05-03.  
  **Happened** 2022-11-24, 205 days later: The Common Services Agency (more commonly known as NHS National Services Scotland) ("NSS"), Supply and Delivery of Continence Products. [pcs:NOV465184](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=NOV465184)
- **Saw** 2023-01-09: The Common Services Agency (more commonly known as NHS National Services Scotland) ("NSS"), Airways Products (JAN468097). [source](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=JAN468097)  
  **Predicted** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days. Window closes 2024-01-09.  
  **Happened** 2023-03-24, 74 days later: The Common Services Agency (more commonly known as NHS National Services Scotland) ("NSS"), Airways Management Products. [pcs:MAR474612](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=MAR474612)
- **Saw** 2025-02-07: The Common Services Agency (more commonly known as NHS National Services Scotland) (NSS), Flexible Video Endoscopy Consumables (FEB523444). [source](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=FEB523444)  
  **Predicted** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days. Window closes 2026-02-07.  
  **Happened** 2025-03-20, 41 days later: The Common Services Agency (more commonly known as NHS National Services Scotland) (NSS), Flexible Video Endoscopy Consumables. [pcs:MAR526475](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=MAR526475)

Signals with no tender (false alarms): 2022-02-14 Scottish Police Authority (FEB440628); 2023-09-06 The Common Services Agency (more commonly known as NHS National Services Scotland) (NSS) (SEP487638); 2025-03-26 University of Strathclyde (MAR526796).
Tenders with no signal (misses): [pcs:NOV569723](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=NOV569723) 2026-11-27; [pcs:NOV569636](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=NOV569636) 2026-11-26; [pcs:NOV569484](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=NOV569484) 2026-11-24.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-01-05 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-mkt-sco-pcs-calls.jsonl (13996 tenders). Thresholds: lab/bench.py, top of file.
