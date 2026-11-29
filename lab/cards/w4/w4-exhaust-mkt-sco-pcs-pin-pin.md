# PROVEN: Scotland: prior information and planned-procurement notices on Public Contracts Scotland, then the contract notice for the same object (prior information notices (type 1))

**Idea.** A Scottish buyer that publishes a prior information notice or a site-only "future contract opportunity", often to invite suppliers to market engagement, is preparing the contract notice for the same thing.
**Rule.** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Public Contracts Scotland open notice API (OCDS, no login, no key)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 1855 in the file, 1433 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 54%: 776 of 1433 (95% interval 52% to 57%) |
| Baseline 1: same organisations, random days away from the signal's own window | 8.8% (organisation level; after the signal: 54%; n=1433) |
| Baseline 2: matched organisations without the signal | 1.3% (137 control organisations) |
| Same organisations, same length of time just before the signal | 10% |
| Lift over random days | 6.15 (95% interval 5.17 to 7.31) |
| Lift over matched organisations | 40.23 (95% interval 25.76 to 62.83) |
| Lead time (signal to tender) | median 100.0 days; middle half 50.0 to 176.0; 88% at least 30 days ahead (n=776) |
| Real tenders in scope | 10497; caught 1123 (11%); missed 9374 |
| Of those in Viran's dataset | 21 in scope, 2 caught |

## What to tune: how long we wait for the contract notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1640 | 41% (678) | 7.9% (830 of 10497) | 6.74 |
| balanced | 365 | 1433 | 54% (776) | 11% (1123 of 10497) | 6.15 |
| wide | 540 | 1232 | 58% (719) | 12% (1231 of 10497) | 5.80 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1433 scoreable signals (need 30)
- PASS **hit rate**: 54%, 95% interval 52% to 57% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 6.15 (95% interval 5.17 to 7.31) over a baseline of 8.8%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 40.23 (95% interval 25.76 to 62.83) over a baseline of 1.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 100.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-11-11: before 54% (539 of 1004), after 55% (237 of 429)

## Leakage
- Signals with any linked tender: 1007. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 10 (1.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-11-11: before 54% (539 of 1004), after 55% (237 of 429). Holds.

## Organisations
- 247 organisations in the signals, 233 found as buyers in the corpus (225 exact name, 4 by name inside name, 4 by key words, 0 by national id); 14 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-02-01: Robert Gordon University, Provision of Fitness Equipment (FEB439271). [source](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=FEB439271)  
  **Predicted** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days. Window closes 2023-02-01.  
  **Happened** 2022-05-12, 100 days later: Robert Gordon University, Provision of Fitness Equipment. [pcs:MAY448205](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=MAY448205)
- **Saw** 2022-05-03: The City of Edinburgh Council, Transportation of Food Containers (MAY447302). [source](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=MAY447302)  
  **Predicted** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days. Window closes 2023-05-03.  
  **Happened** 2023-01-12, 254 days later: The City of Edinburgh Council, Transportation of Food Containers. [pcs:JAN468453](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=JAN468453)
- **Saw** 2022-06-30: Scottish Government, Farm Business Survey - PIN (JUN452712). [source](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=JUN452712)  
  **Predicted** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days. Window closes 2023-06-30.  
  **Happened** 2022-07-27, 27 days later: Scottish Government, Farm Business Survey. [pcs:JUL454901](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=JUL454901)
- **Saw** 2022-11-30: Scottish Government, Single Building Assessment(s) for Fire Safety in Scotland (NOV465619). [source](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=NOV465619)  
  **Predicted** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days. Window closes 2023-11-30.  
  **Happened** 2023-01-19, 50 days later: Scottish Government, Single Building Assessment(s) for Fire Safety in Scotland. [pcs:JAN469014](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=JAN469014)
- **Saw** 2023-02-27: East Ayrshire Council, RESTORATIVE PRACTICE FAMILY BASED DECISION MAKING SERVICE (FEB472265). [source](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=FEB472265)  
  **Predicted** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect its contract notice whose title or description contains the two rarest words of the notice's title, on Public Contracts Scotland or Find a Tender within 365 days. Window closes 2024-02-27.  
  **Happened** 2023-08-22, 176 days later: East Ayrshire Council, Restorative Family Support Service. [pcs:AUG486532](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=AUG486532)

Signals with no tender (false alarms): 2022-01-06 The City of Edinburgh Council (JAN437075); 2023-05-18 Dumfries and Galloway Council (MAY478819); 2024-09-09 South Ayrshire Council (SEP513844).
Tenders with no signal (misses): [pcs:NOV569723](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=NOV569723) 2026-11-27; [pcs:NOV569724](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=NOV569724) 2026-11-27; [pcs:NOV569734](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=NOV569734) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-01-05 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-mkt-sco-pcs-calls.jsonl (13996 tenders). Thresholds: lab/bench.py, top of file.
