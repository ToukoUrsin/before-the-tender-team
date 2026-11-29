# PROVEN: Scotland: prior information and planned-procurement notices on Public Contracts Scotland, then the contract notice with the same procurement identifier

**Idea.** A Scottish buyer that publishes a prior information notice or a site-only "future contract opportunity", often to invite suppliers to market engagement, is preparing the contract notice for the same thing.
**Rule.** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect a contract notice with the same procurement identifier (OCID) on Public Contracts Scotland within 365 days.
**Kind of demand.** re-tender and new demand. **Join.** exact identifier. **Source.** Public Contracts Scotland open notice API (OCDS, no login, no key)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 3574 in the file, 2799 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 20%: 547 of 2799 (95% interval 18% to 21%) |
| Baseline 1: same organisations, random days away from the signal's own window | 92% (organisation level; after the signal: 96%; n=2766) |
| Baseline 2: matched organisations without the signal | 83% (131 control organisations) |
| Same organisations, same length of time just before the signal | 96% |
| Lift over random days | 1.04 (95% interval 1.03 to 1.06) organisation level, for reference: the hit above needs the exact code |
| Lift over matched organisations | 1.16 (95% interval 1.14 to 1.18) organisation level, for reference: the hit above needs the exact code |
| Placebo: the code in a notice on or before the signal date | 1 of 709 codes ever seen in a notice |
| Lead time (signal to tender) | median 72.0 days; middle half 33.0 to 139.0; 77% at least 30 days ahead (n=547) |
| Real tenders in scope | 11526; caught 698 (6.1%); missed 10828 |
| Of those in Viran's dataset | 23 in scope, 0 caught |

## What to tune: how long we wait for the contract notice
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 3171 | 17% (534) | 5.2% (600 of 11526) | 1.06 |
| balanced | 365 | 2799 | 20% (547) | 6.1% (698 of 11526) | 1.04 |
| wide | 540 | 2382 | 20% (477) | 6.2% (717 of 11526) | 1.04 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2799 scoreable signals (need 30)
- PASS **hit rate**: 20%, 95% interval 18% to 21% (lower end must reach 10%)
- PASS **the code is not in tenders before the signal**: 1 of 709 codes that appear in a tender call were already in one on or before the signal date (limit 10%). For reference, organisation level: lift 1.04 (95% interval 1.03 to 1.06) over a baseline of 92%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 72.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-10-30: before 19% (370 of 1961), after 21% (177 of 838)

## Leakage
- Signals with any linked tender: 709. Tender on or before the signal (and none after): 1. Same procedure as the signal: 0. Share not ahead: 0.1%.
- Hits inside 7 days: 23 (4.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.
- Codes seen in any notice: 709; already in a notice on or before the signal date: 1; only ever in awards, direct awards or prior notices (no call): 0.

## Out of time
- cut 2024-10-30: before 19% (370 of 1961), after 21% (177 of 838). Holds.

## Organisations
- 344 organisations in the signals, 313 found as buyers in the corpus (297 exact name, 9 by name inside name, 7 by key words, 0 by national id); 31 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-02-08: Scotland Excel, Security Services and Cash Collection (OCDS-R6EBE6-0000719266). [source](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=FEB470780)  
  **Predicted** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect a contract notice with the same procurement identifier (OCID) on Public Contracts Scotland within 365 days. Window closes 2024-02-08.  
  **Happened** 2023-09-22, 226 days later: Scotland Excel, Security Services and Cash Collection. [pcs:SEP488867](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=SEP488867)
- **Saw** 2023-07-20: Scottish Prison Service, SPS-10885 The Provision of Health Centre Hot Water at HMP Glenochil (OCDS-R6EBE6-0000739214). [source](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=JUL484214)  
  **Predicted** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect a contract notice with the same procurement identifier (OCID) on Public Contracts Scotland within 365 days. Window closes 2024-07-19.  
  **Happened** 2023-08-22, 33 days later: Scottish Prison Service, SPS-10885 The Provision of Health Centre Hot Water at HMP Glenochil. [pcs:AUG486489](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=AUG486489)
- **Saw** 2024-03-13: University of Strathclyde, Supply Delivery and Installation of a High-Performance Orbital TIG Welding System for In-Process Ultrasonic Inspection (OCDS-R6EBE6-0000760958). [source](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=MAR500836)  
  **Predicted** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect a contract notice with the same procurement identifier (OCID) on Public Contracts Scotland within 365 days. Window closes 2025-03-13.  
  **Happened** 2024-05-24, 72 days later: University of Strathclyde, Supply Delivery and Installation of a High-Performance Orbital TIG Welding System for In-Process Ultrasonic Inspection. [pcs:MAY505906](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=MAY505906)
- **Saw** 2024-03-22: Angus Council, Support Services re Microsoft Products (OCDS-R6EBE6-0000761713). [source](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=MAR501545)  
  **Predicted** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect a contract notice with the same procurement identifier (OCID) on Public Contracts Scotland within 365 days. Window closes 2025-03-22.  
  **Happened** 2024-08-08, 139 days later: Angus Council, Support Services re Microsoft Products. [pcs:AUG511658](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=AUG511658)
- **Saw** 2024-10-01: Scottish Government, Trends in International Mathematics and Science Study (OCDS-R6EBE6-0000778766). [source](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=OCT515275)  
  **Predicted** If a Scottish buyer publishes a prior information notice or a site-only planned-procurement notice on Public Contracts Scotland, expect a contract notice with the same procurement identifier (OCID) on Public Contracts Scotland within 365 days. Window closes 2025-10-01.  
  **Happened** 2024-10-16, 15 days later: Scottish Government, Trends in International Mathematics and Science Study. [pcs:OCT516351](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=OCT516351)

Signals with no tender (false alarms): 2022-01-05 Scottish Legal Complaints Commission (OCDS-R6EBE6-0000676936); 2023-06-29 Tighean Innse Gall (OCDS-R6EBE6-0000736990); 2024-09-02 Argyll and Bute Council (OCDS-R6EBE6-0000776799).
Tenders with no signal (misses): [pcs:NOV569723](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=NOV569723) 2026-11-27; [pcs:NOV569724](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=NOV569724) 2026-11-27; [pcs:NOV569734](https://www.publiccontractsscotland.gov.uk/search/show/search_view.aspx?ID=NOV569734) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-01-05 to 2026-11-27; plus lab/corpus_extra/w4-exhaust-mkt-sco-pcs-calls.jsonl (13996 tenders). Thresholds: lab/bench.py, top of file.
