# PROVEN: Scotland: prior information and planned-procurement notices on Public Contracts Scotland, then the contract notice for the same object (other only)

**Idea.** A Scottish buyer that publishes a prior information notice or a site-only "future contract opportunity", often to invite suppliers to market engagement, is preparing the contract notice for the same thing.
**Rule.** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Public Contracts Scotland open notice API (OCDS, no login, no key)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 2045 in the file, 1583 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 47%: 743 of 1583 (95% interval 44% to 49%) |
| Baseline 1: same organisations, random days away from the signal's own window | 7.0% (organisation level; after the signal: 47%; n=1583) |
| Baseline 2: matched organisations without the signal | 1.4% (131 control organisations) |
| Same organisations, same length of time just before the signal | 9.1% |
| Lift over random days | 6.69 (95% interval 5.55 to 8.06) |
| Lift over matched organisations | 32.47 (95% interval 21.55 to 48.92) |
| Lead time (signal to tender) | median 85.0 days; middle half 46.0 to 160.5; 84% at least 30 days ahead (n=743) |
| Real tenders in scope | 10536; caught 1063 (10%); missed 9473 |
| Of those in Viran's dataset | 21 in scope, 3 caught |

## What to tune: how long we wait for the contract notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1805 | 38% (680) | 7.7% (816 of 10536) | 8.09 |
| balanced | 365 | 1583 | 47% (743) | 10% (1063 of 10536) | 6.69 |
| wide | 540 | 1361 | 49% (672) | 11% (1151 of 10536) | 5.96 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1583 scoreable signals (need 30)
- PASS **hit rate**: 47%, 95% interval 44% to 49% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 6.69 (95% interval 5.55 to 8.06) over a baseline of 7.0%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 32.47 (95% interval 21.55 to 48.92) over a baseline of 1.4%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 85.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-10-14: before 44% (493 of 1108), after 53% (250 of 475)

## Leakage
- Signals with any linked tender: 973. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 18 (2.4%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-10-14: before 44% (493 of 1108), after 53% (250 of 475). Holds.

## Organisations
- 246 organisations in the signals, 233 found as buyers in the corpus (222 exact name, 6 by name inside name, 5 by key words, 0 by national id); 13 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-06-30: North Ayrshire Council, Measured Term Contract for the Provision of Aluminium Door and Window Repairs to Non-Domestic Properties (JUN482541). [source](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=JUN482541)  
  **Predicted** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days. Window closes 2024-06-29.  
  **Happened** 2023-08-15, 46 days later: North Ayrshire Council, Measured Term Contract for the Provision of Aluminium Door and Window Repairs to Non-Domestic Properties. [pcs:AUG486009](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=AUG486009)
- **Saw** 2024-05-28: East Lothian Council, Services to support breaks for carers (MAY506094). [source](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=MAY506094)  
  **Predicted** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days. Window closes 2025-05-28.  
  **Happened** 2025-01-27, 244 days later: East Lothian Council, Adult Carer Services. [pcs:JAN522557](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=JAN522557)
- **Saw** 2024-09-12: Scottish Government, Publishing, Print, Design & Associated Services (PPDAS) 2025 (SEP514142). [source](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=SEP514142)  
  **Predicted** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days. Window closes 2025-09-12.  
  **Happened** 2025-02-19, 160 days later: Scottish Government, SPPD - Publishing, Print, Design & Associated Services (PPDAS) 2025. [pcs:FEB524298](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=FEB524298)
- **Saw** 2024-10-22: The Common Services Agency (more commonly known as NHS National Services Scotland) (NSS), NP57025 Pulp Products (OCT516663). [source](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=OCT516663)  
  **Predicted** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days. Window closes 2025-10-22.  
  **Happened** 2024-11-13, 22 days later: The Common Services Agency (more commonly known as NHS National Services Scotland) (NSS), NP50825 Hygiene Paper Products. [pcs:NOV518238](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=NOV518238)
- **Saw** 2025-01-16: Fife Council, CFM0331 - Supply of Sandwiches and Food to Go 2025 (JAN521946). [source](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=JAN521946)  
  **Predicted** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days. Window closes 2026-01-16.  
  **Happened** 2025-04-11, 85 days later: Fife Council, CFM0331 - Supply of Sandwiches and Food to Go 2025. [pcs:APR528217](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=APR528217)

Signals with no tender (false alarms): 2022-01-10 Scottish Natural Heritage (JAN437294); 2023-06-15 Glasgow City Council (JUN481199); 2024-07-31 Laing O'Rourke Delivery Ltd (JUL511058).
Tenders with no signal (misses): [pcs:NOV569723](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=NOV569723) 2026-11-27; [pcs:NOV569724](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=NOV569724) 2026-11-27; [pcs:NOV569734](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=NOV569734) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-01-05 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-mkt-sco-pcs-calls.jsonl (13996 tenders). Thresholds: lab/bench.py, top of file.
