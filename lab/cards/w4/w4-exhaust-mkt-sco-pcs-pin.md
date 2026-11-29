# PROVEN: Scotland: prior information and planned-procurement notices on Public Contracts Scotland, then the contract notice for the same object

**Idea.** A Scottish buyer that publishes a prior information notice or a site-only "future contract opportunity", often to invite suppliers to market engagement, is preparing the contract notice for the same thing.
**Rule.** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Public Contracts Scotland open notice API (OCDS, no login, no key)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 3574 in the file, 2766 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 45%: 1247 of 2766 (95% interval 43% to 47%) |
| Baseline 1: same organisations, random days away from the signal's own window | 7.1% (organisation level; after the signal: 45%; n=2766) |
| Baseline 2: matched organisations without the signal | 1.1% (131 control organisations) |
| Same organisations, same length of time just before the signal | 8.7% |
| Lift over random days | 6.34 (95% interval 5.51 to 7.30) |
| Lift over matched organisations | 38.62 (95% interval 27.34 to 54.55) |
| Lead time (signal to tender) | median 83.0 days; middle half 40.5 to 156.0; 82% at least 30 days ahead (n=1247) |
| Real tenders in scope | 11526; caught 1729 (15%); missed 9797 |
| Of those in Viran's dataset | 23 in scope, 5 caught |

## What to tune: how long we wait for the contract notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 3136 | 37% (1149) | 12% (1352 of 11526) | 7.56 |
| balanced | 365 | 2766 | 45% (1247) | 15% (1729 of 11526) | 6.34 |
| wide | 540 | 2356 | 48% (1130) | 16% (1861 of 11526) | 5.53 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2766 scoreable signals (need 30)
- PASS **hit rate**: 45%, 95% interval 43% to 47% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 6.34 (95% interval 5.51 to 7.30) over a baseline of 7.1%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 38.62 (95% interval 27.34 to 54.55) over a baseline of 1.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 83.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-10-30: before 44% (844 of 1937), after 49% (403 of 829)

## Leakage
- Signals with any linked tender: 1625. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 43 (3.4%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-10-30: before 44% (844 of 1937), after 49% (403 of 829). Holds.

## Organisations
- 344 organisations in the signals, 313 found as buyers in the corpus (297 exact name, 9 by name inside name, 7 by key words, 0 by national id); 31 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-04-18: Scottish Prison Service, 10821 Main Boiler Replacement at HMP Castle Huntly (APR446272). [source](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=APR446272)  
  **Predicted** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days. Window closes 2023-04-18.  
  **Happened** 2022-05-06, 18 days later: Scottish Prison Service, 10821 Main Boiler Replacement at HMP Castle Huntly. [pcs:MAY447786](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=MAY447786)
- **Saw** 2023-11-27: University of Strathclyde, Provision of Scheduling and Workflow Software for CMAC Data Lab (NOV493593). [source](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=NOV493593)  
  **Predicted** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days. Window closes 2024-11-26.  
  **Happened** 2024-07-26, 242 days later: University of Strathclyde, Supply, Delivery and Installation of Collaborative Robots for CMAC. [pcs:JUL510751](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=JUL510751)
- **Saw** 2024-10-29: Forestry and Land Scotland, Supply of Tree Nursery & Glasshouse Growing Sundry Items (OCT517118). [source](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=OCT517118)  
  **Predicted** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days. Window closes 2025-10-29.  
  **Happened** 2025-01-20, 83 days later: Forestry and Land Scotland, Supply of Tree Nursery & Glasshouse Growing Sundry Items. [pcs:JAN522071](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=JAN522071)
- **Saw** 2025-01-08: The City of Edinburgh Council, Whistleblowing Hotline Service (JAN521281). [source](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=JAN521281)  
  **Predicted** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days. Window closes 2026-01-08.  
  **Happened** 2025-06-13, 156 days later: The City of Edinburgh Council, Whistleblowing Hotline Service. [pcs:JUN532527](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=JUN532527)
- **Saw** 2025-08-01: Kingdom Housing Association Limited, Insurance and Related Services 2026 for Kingdom Housing Association Limited (AUG535992). [source](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=AUG535992)  
  **Predicted** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days. Window closes 2026-08-01.  
  **Happened** 2025-09-10, 40 days later: Kingdom Housing Association Limited, Insurance and Related Services 2026 for Kingdom Housing Association and Subsidaries. [pcs:SEP538866](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=SEP538866)

Signals with no tender (false alarms): 2022-01-05 South Ayrshire Council (JAN436952); 2023-07-18 Scottish Prison Service (JUL484009); 2024-08-21 Glasgow Life (AUG512529).
Tenders with no signal (misses): [pcs:NOV569723](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=NOV569723) 2026-11-27; [pcs:NOV569724](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=NOV569724) 2026-11-27; [pcs:NOV569734](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=NOV569734) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-01-05 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-mkt-sco-pcs-calls.jsonl (13996 tenders). Thresholds: lab/bench.py, top of file.
