# PARTIAL: Canada: lobbying report under "Government Procurement" that names a project acronym

**Idea.** A vendor names a project by its acronym in a lobbying report; the institution later publishes a call quoting that acronym.
**Rule.** If a client reports a communication with federal institution B under the subject "Government Procurement" and the subject text names a project acronym (4 to 8 capitals, rare in tender texts), expect a CanadaBuys call by B quoting that acronym within 365 days of the posting date.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** Registry of Lobbyists of Canada, monthly communication reports (open data)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.15 (95% interval 0.74 to 1.79) over a baseline of 27%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 250 in the file, 93 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 31%: 29 of 93 (95% interval 23% to 41%) |
| Baseline 1: same organisations, random days away from the signal's own window | 27% (organisation level; after the signal: 31%; n=93) |
| Baseline 2: matched organisations without the signal | 14% (66 control organisations) |
| Same organisations, same length of time just before the signal | 28% |
| Lift over random days | 1.15 (95% interval 0.74 to 1.79) |
| Lift over matched organisations | 2.22 (95% interval 1.24 to 3.96) |
| Lead time (signal to tender) | median 58.0 days; middle half 10.0 to 161.0; 66% at least 30 days ahead (n=29) |
| Real tenders in scope | 7433; caught 808 (11%); missed 6625 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 183 | 171 | 24% (41) | 8.5% (630 of 7433) | 1.07 |
| balanced | 365 | 93 | 31% (29) | 11% (808 of 7433) | 1.15 |
| wide | 730 | 0 | n/a (0) | 11% (840 of 7433) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 93 scoreable signals (need 30)
- PASS **hit rate**: 31%, 95% interval 23% to 41% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.15 (95% interval 0.74 to 1.79) over a baseline of 27%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.22 (95% interval 1.24 to 3.96) over a baseline of 14%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 58.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-09-15: before 29% (19 of 66), after 37% (10 of 27)

## Leakage
- Signals with any linked tender: 67. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 5 (17%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-09-15: before 29% (19 of 66), after 37% (10 of 27). Holds.

## Organisations
- 27 organisations in the signals, 25 found as buyers in the corpus (25 exact name, 0 by name inside name, 0 by key words, 0 by national id); 2 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-03-16: National Defence (DND), General Dynamics Land Systems-Canada; subject: Light Armoured Vehicle Special Variant Enhancements
Additional Mechanized Armoured Vehicles (AMAV)
Logistics Vehicle Modernization (LVM) project. [source](https://lobbycanada.gc.ca/app/secure/ocl/lrs/do/cmmLgPblcVw?comlogId=633775)  
  **Predicted** If a client reports a communication with federal institution B under the subject "Government Procurement" and the subject text names a project acronym (4 to 8 capitals, rare in tender texts), expect a CanadaBuys call by B quoting that acronym within 365 days of the posting date. Window closes 2026-03-16.  
  **Happened** 2025-10-27, 225 days later: National Defence (DND), Arctic Mobility Amphibious Vehicle. [canadabuys:cb-654-97078081](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/cb-654-97078081)
- **Saw** 2025-06-13: Agriculture and Agri-Food Canada (AAFC), Fruit & Vegetable Growers of Canada; subject: AGRICULTURE AND AGRI-FOOD CANADA, Market Access, with respect to access for Canadian horticultural products to international markets.. [source](https://lobbycanada.gc.ca/app/secure/ocl/lrs/do/cmmLgPblcVw?comlogId=637203)  
  **Predicted** If a client reports a communication with federal institution B under the subject "Government Procurement" and the subject text names a project acronym (4 to 8 capitals, rare in tender texts), expect a CanadaBuys call by B quoting that acronym within 365 days of the posting date. Window closes 2026-06-13.  
  **Happened** 2025-06-16, 3 days later: Agriculture and Agri-Food Canada (AAFC), 01587-260102 - Rotary Cutter. [canadabuys:WS5198647606-Doc5198656425](https://discovery.ariba.com/rfx/23239779?extsite=MjMyMzk3NzlfQU4wMTQ4NDA1MDk5Mg==)
- **Saw** 2025-07-15: National Defence (DND), Thales Canada Inc.; subject: Discussions about Canadian defence industrial capabilities regarding shipbuilding and acquisition of new capabilities by DND, and the Canadian Coast Guard for in-service support, continuous capability sustainment, C4ISR and networking programs, ground vehicles, optronics. [source](https://lobbycanada.gc.ca/app/secure/ocl/lrs/do/cmmLgPblcVw?comlogId=640174)  
  **Predicted** If a client reports a communication with federal institution B under the subject "Government Procurement" and the subject text names a project acronym (4 to 8 capitals, rare in tender texts), expect a CanadaBuys call by B quoting that acronym within 365 days of the posting date. Window closes 2026-07-15.  
  **Happened** 2025-09-11, 58 days later: National Defence (DND), One (1) Junior Needs Analysis and Research Consultant, two (2) Intermediate Subject Matter Experts and two (2) Intermediate Technical Writers. [canadabuys:cb-393-1711552](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/cb-393-1711552)
- **Saw** 2025-09-22: Public Services and Procurement Canada (PSPC), Greater Toronto Airports Authority; subject: Engagement with respect to planning, development and construction of Pearson LIFT. [source](https://lobbycanada.gc.ca/app/secure/ocl/lrs/do/cmmLgPblcVw?comlogId=645264)  
  **Predicted** If a client reports a communication with federal institution B under the subject "Government Procurement" and the subject text names a project acronym (4 to 8 capitals, rare in tender texts), expect a CanadaBuys call by B quoting that acronym within 365 days of the posting date. Window closes 2026-09-22.  
  **Happened** 2026-03-02, 161 days later: Public Services and Procurement Canada (PSPC), Request for Proposal (RFP) for In-Service Support for Equipment at the French River and Latchford Dams. [canadabuys:WS5531836690-Doc5531857381](https://portal.us.bn.cloud.ariba.com/dashboard/public/appext/comsapsbncdiscoveryui#/RfxEvent/preview/1110006630?anId=ANONYMOUS)
- **Saw** 2025-10-07: Innovation, Science and Economic Development Canada (ISED), Canadian Construction Association; subject: MODERNIZE PUBLIC PROCUREMENT: The federal government�s procurement strategy is outdated, leaving little room for creative solutions and fair risk sharing. Contactors shouldering the majority of project risk is becoming an untenable model for many smaller c. [source](https://lobbycanada.gc.ca/app/secure/ocl/lrs/do/cmmLgPblcVw?comlogId=648296)  
  **Predicted** If a client reports a communication with federal institution B under the subject "Government Procurement" and the subject text names a project acronym (4 to 8 capitals, rare in tender texts), expect a CanadaBuys call by B quoting that acronym within 365 days of the posting date. Window closes 2026-10-07.  
  **Happened** 2025-10-17, 10 days later: Innovation, Science and Economic Development Canada (ISED), Low Noise Amplifier Kits - RFP. [canadabuys:WS5289586991-Doc5367055268](https://discovery.ariba.com/rfx/23512621)

Signals with no tender (false alarms): 2025-11-15 Public Services and Procurement Canada (PSPC); 2025-09-03 Women and Gender Equality (WAGE); 2025-03-16 Innovation, Science and Economic Development Canada (ISED).
Tenders with no signal (misses): [canadabuys:WS6000474812-Doc6003378623](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/ws6000474812-doc6003378623) 2026-11-23; [canadabuys:cb-794-96635747](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/cb-794-96635747) 2026-11-23; [canadabuys:cb-249-17542922](https://canadabuys.canada.ca/en/tender-opportunities/tender-notice/cb-249-17542922) 2026-11-17.

Corpus: 4,720,359 notices (2,120,847 calls), 2022-04-01 to 2026-11-25; plus lab/corpus_extra/w4s-ca-canadabuys.jsonl (32876 tenders). Thresholds: lab/bench.py, top of file.
