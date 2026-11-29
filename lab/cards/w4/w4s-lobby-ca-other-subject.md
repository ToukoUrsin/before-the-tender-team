# DEAD: Canada: monthly communication report, subject not procurement (control)

**Idea.** Control: the same join for communications whose subject is not coded procurement.
**Rule.** If a client reports a communication with federal institution B whose subject matter is NOT coded "Government Procurement", expect a CanadaBuys call with B as buyer or end user whose text contains at least two of the three most distinctive words of the reported subject within 365 days of the posting date.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Registry of Lobbyists of Canada, monthly communication reports (open data, Open Government Licence - Canada)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.01, interval 0.92 to 1.11, a lift of 1.5 is ruled out; almost never followed by a tender: 3.2% of 28842, interval tops out at 3.5%

| | |
|---|---|
| Signals | 64841 in the file, 28842 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 3.2%: 933 of 28842 (95% interval 3.0% to 3.5%) |
| Baseline 1: same organisations, random days away from the signal's own window | 3.2% (organisation level; after the signal: 3.2%; n=24972) |
| Baseline 2: matched organisations without the signal | 0.4% (94 control organisations) |
| Same organisations, same length of time just before the signal | 3.0% |
| Lift over random days | 1.01 (95% interval 0.92 to 1.11) |
| Lift over matched organisations | 8.65 (95% interval 7.09 to 10.55) |
| Lead time (signal to tender) | median 118.0 days; middle half 49.0 to 237.0; 83% at least 30 days ahead (n=933) |
| Real tenders in scope | 12224; caught 638 (5.2%); missed 11586 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 183 | 49013 | 1.8% (894) | 4.3% (523 of 12224) | 1.03 |
| balanced | 365 | 28842 | 3.2% (933) | 5.2% (638 of 12224) | 1.01 |
| wide | 730 | 3405 | 5.7% (193) | 5.7% (691 of 12224) | 0.98 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 28842 scoreable signals (need 30)
- FAIL **hit rate**: 3.2%, 95% interval 3.0% to 3.5% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.01 (95% interval 0.92 to 1.11) over a baseline of 3.2%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 8.65 (95% interval 7.09 to 10.55) over a baseline of 0.4%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 118.0 days (need 30)
- FAIL **holds after the cut date**: cut 2025-09-21: before 3.4% (694 of 20218), after 2.8% (239 of 8624)

## Leakage
- Signals with any linked tender: 1728. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 44 (4.7%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-09-21: before 3.4% (694 of 20218), after 2.8% (239 of 8624). Does not hold.

## Organisations
- 98 organisations in the signals, 86 found as buyers in the corpus (84 exact name, 0 by name inside name, 2 by key words, 0 by national id); 12 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-01-15: Fisheries and Oceans Canada (DFO), Watershed Watch Salmon Society told the registry it communicated with this institution; subject: Implementation of Canada's Policy for the Conservation of Wild Pacific Salmon; DFO�s Allocation Policy for Pacific Salmon; DFO�s Salmonid Enhancement Program; DFO�s Policy for Selective Fishing in Canada. [source](https://lobbycanada.gc.ca/app/secure/ocl/lrs/do/cmmLgPblcVw?comlogId=629199)  
  **Predicted** If a client reports a communication with federal institution B whose subject matter is NOT coded "Government Procurement", expect a CanadaBuys call with B as buyer or end user whose text contains at least two of the three most distinctive words of the reported subject within 365 days of the posting date. Window closes 2026-01-15.  
  **Happened** 2025-05-13, 118 days later: Fisheries and Oceans Canada (DFO), Salmonid Adipose Fin Clipping at Conuma Hatchery. [canadabuys:cb-117-48815711](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/cb-117-48815711)
- **Saw** 2025-01-15: Natural Resources Canada (NRCan), FPX Nickel Corporation told the registry it communicated with this institution; subject: Critical Minerals Infrastructure Fund, with respect to FPX Nickel Corp.'s application to advance the Baptiste Nickel Project.. [source](https://lobbycanada.gc.ca/app/secure/ocl/lrs/do/cmmLgPblcVw?comlogId=628967)  
  **Predicted** If a client reports a communication with federal institution B whose subject matter is NOT coded "Government Procurement", expect a CanadaBuys call with B as buyer or end user whose text contains at least two of the three most distinctive words of the reported subject within 365 days of the posting date. Window closes 2026-01-15.  
  **Happened** 2025-01-29, 14 days later: Natural Resources Canada (NRCan), ACAN - Critical mineral extraction from battery black mass leach solutions. [canadabuys:cb-767-80982447](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/cb-767-80982447)
- **Saw** 2025-08-15: Natural Resources Canada (NRCan), The Pollution Probe Foundation told the registry it communicated with this institution; subject: Reduce pollution and GHG emissions from shipping.. [source](https://lobbycanada.gc.ca/app/secure/ocl/lrs/do/cmmLgPblcVw?comlogId=643472)  
  **Predicted** If a client reports a communication with federal institution B whose subject matter is NOT coded "Government Procurement", expect a CanadaBuys call with B as buyer or end user whose text contains at least two of the three most distinctive words of the reported subject within 365 days of the posting date. Window closes 2026-08-15.  
  **Happened** 2026-04-09, 237 days later: Natural Resources Canada (NRCan), Learning Management Systems (LMS) Host for SmartDriver Training Suite. [canadabuys:cb-373-90332422](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/cb-373-90332422)
- **Saw** 2025-10-09: Natural Sciences and Engineering Research Council (NSERC), ONTARIO HOSPITAL ASSOCIATION told the registry it communicated with this institution; subject: Tri-Council - Canadian Institutes of Health Research (CIHR) Natural Sciences and Engineering Research Council (NSERC) Social Sciences and Humanities Research Council (SSHRC) with respect to research fundin. [source](https://lobbycanada.gc.ca/app/secure/ocl/lrs/do/cmmLgPblcVw?comlogId=648815)  
  **Predicted** If a client reports a communication with federal institution B whose subject matter is NOT coded "Government Procurement", expect a CanadaBuys call with B as buyer or end user whose text contains at least two of the three most distinctive words of the reported subject within 365 days of the posting date. Window closes 2026-10-09.  
  **Happened** 2025-11-27, 49 days later: Natural Sciences and Engineering Research Council (NSERC), Service Maintenance and Inspection Agreement including Alarm Monitoring. [canadabuys:cb-45-57378878](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/cb-45-57378878)
- **Saw** 2025-11-12: Agriculture and Agri-Food Canada (AAFC), Saskatchewan Association of Rural Municipalities told the registry it communicated with this institution; subject: Trade and tariffs: With regards to the impact that tariffs are having on Saskatchewan agricultural producers and the importance of trade markets for the agriculture industry and rural S. [source](https://lobbycanada.gc.ca/app/secure/ocl/lrs/do/cmmLgPblcVw?comlogId=655146)  
  **Predicted** If a client reports a communication with federal institution B whose subject matter is NOT coded "Government Procurement", expect a CanadaBuys call with B as buyer or end user whose text contains at least two of the three most distinctive words of the reported subject within 365 days of the posting date. Window closes 2026-11-12.  
  **Happened** 2026-09-17, 309 days later: Agriculture and Agri-Food Canada (AAFC), Field-Scale Simulation Modelling and Agrohydrologic Assessment Services for Prairie Cropping Systems. [canadabuys:cb-665-32442666](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/cb-665-32442666)

Signals with no tender (false alarms): 2025-11-21 Innovation, Science and Economic Development Canada (ISED); 2025-09-15 Housing, Infrastructure and Communities Canada (HICC); 2025-03-15 Canadian Institutes of Health Research (CIHR).
Tenders with no signal (misses): [canadabuys:MX-243100889325](https://www.merx.com/public/solicitations/4219338653/abstract?language=EN) 2026-11-25; [canadabuys:WS6000474812-Doc6003378623](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/ws6000474812-doc6003378623) 2026-11-23; [canadabuys:cb-794-96635747](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/cb-794-96635747) 2026-11-23.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-04-01 to 2026-11-25; plus lab/corpus_extra/w4s-ca-canadabuys.jsonl (32876 tenders). Thresholds: lab/bench.py, top of file.
