# PARTIAL: Canada: lobbying report under "Government Procurement" that names a project acronym (exact capitals)

**Idea.** A vendor names a project by its acronym in a lobbying report; the institution later publishes a call quoting that acronym.
**Rule.** If a client reports a communication with federal institution B under the subject "Government Procurement" and the subject text names a project acronym (4 to 8 capitals, rare in tender texts, not an ordinary word), expect a CanadaBuys call by B quoting that acronym in capitals within 365 days of the posting date.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Registry of Lobbyists of Canada, monthly communication reports (open data)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.63 (95% interval 0.77 to 3.46) over a baseline of 15%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 153 in the file, 55 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 25%: 14 of 55 (95% interval 16% to 38%) |
| Baseline 1: same organisations, random days away from the signal's own window | 15% (organisation level; after the signal: 25%; n=55) |
| Baseline 2: matched organisations without the signal | 1.1% (62 control organisations) |
| Same organisations, same length of time just before the signal | 16% |
| Lift over random days | 1.63 (95% interval 0.77 to 3.46) |
| Lift over matched organisations | 13.18 (95% interval 1.97 to 88.37) |
| Lead time (signal to tender) | median 134.0 days; middle half 75.2 to 186.0; 93% at least 30 days ahead (n=14) |
| Real tenders in scope | 6880; caught 7 (0.1%); missed 6873 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 183 | 105 | 14% (15) | 0.1% (6 of 6880) | 1.48 |
| balanced | 365 | 55 | 25% (14) | 0.1% (7 of 6880) | 1.63 |
| wide | 730 | 0 | n/a (0) | 0.1% (8 of 6880) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 55 scoreable signals (need 30)
- PASS **hit rate**: 25%, 95% interval 16% to 38% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.63 (95% interval 0.77 to 3.46) over a baseline of 15%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 13.18 (95% interval 1.97 to 88.37) over a baseline of 1.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 134.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-09-15: before 26% (10 of 39), after 25% (4 of 16)

## Leakage
- Signals with any linked tender: 25. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (7.1%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-09-15: before 26% (10 of 39), after 25% (4 of 16). Holds.

## Organisations
- 24 organisations in the signals, 22 found as buyers in the corpus (22 exact name, 0 by name inside name, 0 by key words, 0 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-03-15: National Defence (DND), Thales Canada Inc.; subject: Discussions about Canadian defence industrial base regarding shipbuilding and acquisition of capabilities by DND and the Canadian Coast Guard for in-service support, C4ISR and networking programs, ground vehicles, optronics, military avionics and related equipment and id. [source](https://lobbycanada.gc.ca/app/secure/ocl/lrs/do/cmmLgPblcVw?comlogId=633605)  
  **Predicted** If a client reports a communication with federal institution B under the subject "Government Procurement" and the subject text names a project acronym (4 to 8 capitals, rare in tender texts, not an ordinary word), expect a CanadaBuys call by B quoting that acronym in capitals within 365 days of the posting date. Window closes 2026-03-15.  
  **Happened** 2025-09-11, 180 days later: National Defence (DND), One (1) Junior Needs Analysis and Research Consultant, two (2) Intermediate Subject Matter Experts and two (2) Intermediate Technical Writers. [canadabuys:cb-393-1711552](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/cb-393-1711552)
- **Saw** 2025-05-15: National Defence (DND), Thales Canada Inc.; subject: Discussions about Canadian defence industrial capabilities regarding shipbuilding and acquisition of new capabilities by DND, and the Canadian Coast Guard for in-service support, continuous capability sustainment, C4ISR and networking programs, ground vehicles, optronics. [source](https://lobbycanada.gc.ca/app/secure/ocl/lrs/do/cmmLgPblcVw?comlogId=635186)  
  **Predicted** If a client reports a communication with federal institution B under the subject "Government Procurement" and the subject text names a project acronym (4 to 8 capitals, rare in tender texts, not an ordinary word), expect a CanadaBuys call by B quoting that acronym in capitals within 365 days of the posting date. Window closes 2026-05-15.  
  **Happened** 2025-09-11, 119 days later: National Defence (DND), One (1) Junior Needs Analysis and Research Consultant, two (2) Intermediate Subject Matter Experts and two (2) Intermediate Technical Writers. [canadabuys:cb-393-1711552](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/cb-393-1711552)
- **Saw** 2025-08-16: National Defence (DND), General Dynamics Land Systems-Canada; subject: Light Armoured Vehicle Special Variant Enhancements
Additional Mechanized Armoured Vehicles (AMAV)
Logistics Vehicle Modernization (LVM) project. [source](https://lobbycanada.gc.ca/app/secure/ocl/lrs/do/cmmLgPblcVw?comlogId=644047)  
  **Predicted** If a client reports a communication with federal institution B under the subject "Government Procurement" and the subject text names a project acronym (4 to 8 capitals, rare in tender texts, not an ordinary word), expect a CanadaBuys call by B quoting that acronym in capitals within 365 days of the posting date. Window closes 2026-08-16.  
  **Happened** 2025-10-27, 72 days later: National Defence (DND), Arctic Mobility Amphibious Vehicle. [canadabuys:cb-654-97078081](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/cb-654-97078081)
- **Saw** 2025-09-15: National Defence (DND), General Dynamics Land Systems-Canada; subject: Light Armoured Vehicle Special Variant Enhancements
Additional Mechanized Armoured Vehicles (AMAV)
Logistics Vehicle Modernization (LVM) project. [source](https://lobbycanada.gc.ca/app/secure/ocl/lrs/do/cmmLgPblcVw?comlogId=646524)  
  **Predicted** If a client reports a communication with federal institution B under the subject "Government Procurement" and the subject text names a project acronym (4 to 8 capitals, rare in tender texts, not an ordinary word), expect a CanadaBuys call by B quoting that acronym in capitals within 365 days of the posting date. Window closes 2026-09-15.  
  **Happened** 2025-10-27, 42 days later: National Defence (DND), Arctic Mobility Amphibious Vehicle. [canadabuys:cb-654-97078081](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/cb-654-97078081)
- **Saw** 2025-10-15: Innovation, Science and Economic Development Canada (ISED), Pfizer Canada ULC; subject: Advocacy on the creation of the Health Emergency Readiness Canada (HERC) Agency. [source](https://lobbycanada.gc.ca/app/secure/ocl/lrs/do/cmmLgPblcVw?comlogId=650978)  
  **Predicted** If a client reports a communication with federal institution B under the subject "Government Procurement" and the subject text names a project acronym (4 to 8 capitals, rare in tender texts, not an ordinary word), expect a CanadaBuys call by B quoting that acronym in capitals within 365 days of the posting date. Window closes 2026-10-15.  
  **Happened** 2026-05-22, 219 days later: Innovation, Science and Economic Development Canada (ISED), TASK AND SOLUTIONS- BASED PROFESSIONAL SERVICES (TSPS) (TASK BASED). [canadabuys:cb-619-91279756](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/cb-619-91279756)

Signals with no tender (false alarms): 2025-11-15 Public Services and Procurement Canada (PSPC); 2025-09-09 Crown-Indigenous Relations and Northern Affairs Canada (CIRNAC); 2025-05-15 Public Services and Procurement Canada (PSPC).
Tenders with no signal (misses): [canadabuys:WS6000474812-Doc6003378623](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/ws6000474812-doc6003378623) 2026-11-23; [canadabuys:cb-794-96635747](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/cb-794-96635747) 2026-11-23; [canadabuys:cb-249-17542922](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/cb-249-17542922) 2026-11-17.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-04-01 to 2026-11-25; plus lab/corpus_extra/w4s-ca-canadabuys.jsonl (32876 tenders). Thresholds: lab/bench.py, top of file.
