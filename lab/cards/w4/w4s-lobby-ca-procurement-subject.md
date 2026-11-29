# DEAD: Canada: monthly communication report under subject "Government Procurement"

**Idea.** A vendor tells the lobbying registry it talked to institution B about procurement of X; B should publish a call for X.
**Rule.** If a client reports a communication with federal institution B whose subject matter is coded "Government Procurement", expect a CanadaBuys call with B as buyer or end user whose text contains at least two of the three most distinctive words of the reported subject within 365 days of the posting date.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Registry of Lobbyists of Canada, monthly communication reports (open data, Open Government Licence - Canada)

**Verdict: DEAD.** almost never followed by a tender: 2.8% of 2440, interval tops out at 3.5%

| | |
|---|---|
| Signals | 6362 in the file, 2440 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 2.8%: 68 of 2440 (95% interval 2.2% to 3.5%) |
| Baseline 1: same organisations, random days away from the signal's own window | 2.4% (organisation level; after the signal: 2.8%; n=2438) |
| Baseline 2: matched organisations without the signal | 0.3% (94 control organisations) |
| Same organisations, same length of time just before the signal | 2.0% |
| Lift over random days | 1.14 (95% interval 0.81 to 1.60) |
| Lift over matched organisations | 7.70 (95% interval 3.84 to 15.44) |
| Lead time (signal to tender) | median 177.5 days; middle half 49.0 to 254.8; 84% at least 30 days ahead (n=68) |
| Real tenders in scope | 12034; caught 92 (0.8%); missed 11942 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 183 | 4444 | 2.0% (89) | 0.6% (74 of 12034) | 1.38 |
| balanced | 365 | 2440 | 2.8% (68) | 0.8% (92 of 12034) | 1.14 |
| wide | 730 | 193 | 4.2% (8) | 0.9% (106 of 12034) | 1.86 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2440 scoreable signals (need 30)
- FAIL **hit rate**: 2.8%, 95% interval 2.2% to 3.5% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.14 (95% interval 0.81 to 1.60) over a baseline of 2.4%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 7.70 (95% interval 3.84 to 15.44) over a baseline of 0.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 177.5 days (need 30)
- PASS **holds after the cut date**: cut 2025-10-09: before 2.5% (42 of 1709), after 3.6% (26 of 731)

## Leakage
- Signals with any linked tender: 179. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 2 (2.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-10-09: before 2.5% (42 of 1709), after 3.6% (26 of 731). Holds.

## Organisations
- 71 organisations in the signals, 64 found as buyers in the corpus (64 exact name, 0 by name inside name, 0 by key words, 0 by national id); 7 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-01-15: Natural Resources Canada (NRCan), Alberta Ecotrust Foundation on behalf of Trottier Family Foundation told the registry it communicated with this institution; subject: Engage the government on the benefits of virtual audits for retrofits aimed at low-income households.. [source](https://lobbycanada.gc.ca/app/secure/ocl/lrs/do/cmmLgPblcVw?comlogId=628697)  
  **Predicted** If a client reports a communication with federal institution B whose subject matter is coded "Government Procurement", expect a CanadaBuys call with B as buyer or end user whose text contains at least two of the three most distinctive words of the reported subject within 365 days of the posting date. Window closes 2026-01-15.  
  **Happened** 2025-11-27, 316 days later: Natural Resources Canada (NRCan), Analyzing Cost Pass-Through Dynamics in the Retrofit Supply Chain. [canadabuys:cb-89-11069502](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/cb-89-11069502)
- **Saw** 2025-03-15: Shared Services Canada (SSC), Evvo told the registry it communicated with this institution; subject: Working on obtaining potential future government contracts for mobile device management.. [source](https://lobbycanada.gc.ca/app/secure/ocl/lrs/do/cmmLgPblcVw?comlogId=631919)  
  **Predicted** If a client reports a communication with federal institution B whose subject matter is coded "Government Procurement", expect a CanadaBuys call with B as buyer or end user whose text contains at least two of the three most distinctive words of the reported subject within 365 days of the posting date. Window closes 2026-03-15.  
  **Happened** 2025-11-24, 254 days later: Shared Services Canada (SSC), Hardware – Mobile Laboratory Information Technology Equipment and Rack Mount UPS (or equivalent) - DND. [canadabuys:SSC-25-00032159:T](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/ssc-25-00032159-t)
- **Saw** 2025-06-16: Public Health Agency of Canada (PHAC), GlaxoSmithKline Inc. told the registry it communicated with this institution; subject: Antimicrobial Resistance (AMR) - Seek funding and support for pilot projects making anti-infective medications available to equity seeking populations, helping to combat AMR.. [source](https://lobbycanada.gc.ca/app/secure/ocl/lrs/do/cmmLgPblcVw?comlogId=635470)  
  **Predicted** If a client reports a communication with federal institution B whose subject matter is coded "Government Procurement", expect a CanadaBuys call with B as buyer or end user whose text contains at least two of the three most distinctive words of the reported subject within 365 days of the posting date. Window closes 2026-06-16.  
  **Happened** 2025-08-01, 46 days later: Public Health Agency of Canada (PHAC), Canadian Integrated Program for Antimicrobial Resistance Surveillance (CIPARS) Farm Dairy Cattle Sample Collection in Ontario. [canadabuys:cb-46-93547587](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/cb-46-93547587)
- **Saw** 2025-08-19: Privy Council Office (PCO), ServiceNow told the registry it communicated with this institution; subject: ServiceNow is a leading digital services and software company. They are interested in working to support the federal government's digital transformation efforts including the adoption of leading technologies such as Artific. [source](https://lobbycanada.gc.ca/app/secure/ocl/lrs/do/cmmLgPblcVw?comlogId=644151)  
  **Predicted** If a client reports a communication with federal institution B whose subject matter is coded "Government Procurement", expect a CanadaBuys call with B as buyer or end user whose text contains at least two of the three most distinctive words of the reported subject within 365 days of the posting date. Window closes 2026-08-19.  
  **Happened** 2026-02-12, 177 days later: Privy Council Office (PCO), Technology Architect – Level 3. [canadabuys:cb-864-70152628](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/cb-864-70152628)
- **Saw** 2025-09-15: National Defence (DND), Raytheon Company told the registry it communicated with this institution; subject: Defence Procurement with respect to Canadian involvement in the North America Air Defence Modernization. [source](https://lobbycanada.gc.ca/app/secure/ocl/lrs/do/cmmLgPblcVw?comlogId=644696)  
  **Predicted** If a client reports a communication with federal institution B whose subject matter is coded "Government Procurement", expect a CanadaBuys call with B as buyer or end user whose text contains at least two of the three most distinctive words of the reported subject within 365 days of the posting date. Window closes 2026-09-15.  
  **Happened** 2025-10-06, 21 days later: National Defence (DND), Halifax class spares - VALVE,VACUUM REGULATING. [canadabuys:cb-47-48204417](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/cb-47-48204417)

Signals with no tender (false alarms): 2025-11-14 National Defence (DND); 2025-09-15 Correctional Service of Canada (CSC); 2025-04-15 Shared Services Canada (SSC).
Tenders with no signal (misses): [canadabuys:MX-243100889325](https://www.merx.com/public/solicitations/4219338653/abstract?language=EN) 2026-11-25; [canadabuys:WS6000474812-Doc6003378623](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/ws6000474812-doc6003378623) 2026-11-23; [canadabuys:cb-794-96635747](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/cb-794-96635747) 2026-11-23.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-04-01 to 2026-11-25; plus lab/corpus_extra/w4s-ca-canadabuys.jsonl (32876 tenders). Thresholds: lab/bench.py, top of file.
