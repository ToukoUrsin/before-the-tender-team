# DEAD: Ireland: lobbying return naming a purchase, contract or tender

**Idea.** A lobbying return says someone talked to public body B about a purchase; B should publish a call for that thing.
**Rule.** If a return on the Irish lobbying register names a procurement, tender, contract or purchase and lists public body B among the bodies lobbied, expect a call from B whose text contains at least two of the return's three most distinctive object words within 365 days of the return's publication.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Ireland Register of Lobbying (lobbying.ie), returns export

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.79, interval 0.46 to 1.34, a lift of 1.5 is ruled out; almost never followed by a tender: 1.5% of 1588, interval tops out at 2.2%

| | |
|---|---|
| Signals | 1992 in the file, 1588 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 1.5%: 23 of 1588 (95% interval 1.0% to 2.2%) |
| Baseline 1: same organisations, random days away from the signal's own window | 1.8% (organisation level; after the signal: 1.5%; n=1588) |
| Baseline 2: matched organisations without the signal | 0.1% (138 control organisations) |
| Same organisations, same length of time just before the signal | 1.7% |
| Lift over random days | 0.79 (95% interval 0.46 to 1.34) |
| Lift over matched organisations | 12.37 (95% interval 2.82 to 54.15) |
| Lead time (signal to tender) | median 123.0 days; middle half 32.0 to 166.5; 83% at least 30 days ahead (n=23) |
| Real tenders in scope | 7647; caught 53 (0.7%); missed 7594 |
| Of those in Viran's dataset | 77 in scope, 0 caught |

## What to tune: how long we wait for the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 183 | 1803 | 1.1% (20) | 0.5% (37 of 7647) | 1.12 |
| balanced | 365 | 1588 | 1.5% (23) | 0.7% (53 of 7647) | 0.79 |
| wide | 730 | 1192 | 2.4% (28) | 1.0% (79 of 7647) | 0.68 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1588 scoreable signals (need 30)
- FAIL **hit rate**: 1.5%, 95% interval 1.0% to 2.2% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.79 (95% interval 0.46 to 1.34) over a baseline of 1.8%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 12.37 (95% interval 2.82 to 54.15) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 123.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-09-20: before 1.4% (16 of 1180), after 1.7% (7 of 408)

## Leakage
- Signals with any linked tender: 57. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (4.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-09-20: before 1.4% (16 of 1180), after 1.7% (7 of 408). Holds.

## Organisations
- 80 organisations in the signals, 75 found as buyers in the corpus (68 exact name, 2 by name inside name, 5 by key words, 0 by national id); 5 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-09-19: Department of Agriculture, Food and the Marine, Lobbying return 87838: Public policy or programme / Finance; object stems: farmers, aquacul, suckler. [source](https://www.lobbying.ie/return/87838)  
  **Predicted** If a return on the Irish lobbying register names a procurement, tender, contract or purchase and lists public body B among the bodies lobbied, expect a call from B whose text contains at least two of the return's three most distinctive object words within 365 days of the return's publication. Window closes 2023-09-19.  
  **Happened** 2023-06-14, 268 days later: Department of Agriculture Food and the Marine, Training required to participate in the Suckler Carbon Efficiency Programme (SCEP) 2023 under the CAP 2023 - 2027. [ted:352723-2023](https://ted.europa.eu/en/notice/-/detail/352723-2023)
- **Saw** 2023-09-20: Department of Transport, Lobbying return 99968: Legislation / Transport; object stems: search, rescue, pilots. [source](https://www.lobbying.ie/return/99968)  
  **Predicted** If a return on the Irish lobbying register names a procurement, tender, contract or purchase and lists public body B among the bodies lobbied, expect a call from B whose text contains at least two of the return's three most distinctive object words within 365 days of the return's publication. Window closes 2024-09-19.  
  **Happened** 2023-10-20, 30 days later: Department of Transport, Request for Tender for the Provision of Air Accident Investigation Insurance. [ted:635581-2023](https://ted.europa.eu/en/notice/-/detail/635581-2023)
- **Saw** 2025-01-18: Department of Agriculture, Food and the Marine, Lobbying return 118848: Matters involving public funds / Agriculture; object stems: farmers, slurry, agricul. [source](https://www.lobbying.ie/return/118848)  
  **Predicted** If a return on the Irish lobbying register names a procurement, tender, contract or purchase and lists public body B among the bodies lobbied, expect a call from B whose text contains at least two of the return's three most distinctive object words within 365 days of the return's publication. Window closes 2026-01-18.  
  **Happened** 2025-05-21, 123 days later: Department of Agriculture Food and the Marine, Recruitment Services. [ted:327670-2025](https://ted.europa.eu/en/notice/-/detail/327670-2025)
- **Saw** 2025-05-16: Clare County Council, Lobbying return 123499: Public policy or programme / Agriculture; object stems: moher, cliffs, compuls. [source](https://www.lobbying.ie/return/123499)  
  **Predicted** If a return on the Irish lobbying register names a procurement, tender, contract or purchase and lists public body B among the bodies lobbied, expect a call from B whose text contains at least two of the return's three most distinctive object words within 365 days of the return's publication. Window closes 2026-05-16.  
  **Happened** 2025-10-22, 159 days later: Clare County Council, Cliffs of Moher, Coastal Walk Trail Maintenance, Repair and Replacement Works. [ted:694956-2025](https://ted.europa.eu/en/notice/-/detail/694956-2025)
- **Saw** 2025-09-22: Department of Climate, Energy and the Environment, Lobbying return 129823: Public policy or programme / Marine; object stems: offshor, renewab, payment. [source](https://www.lobbying.ie/return/129823)  
  **Predicted** If a return on the Irish lobbying register names a procurement, tender, contract or purchase and lists public body B among the bodies lobbied, expect a call from B whose text contains at least two of the return's three most distinctive object words within 365 days of the return's publication. Window closes 2026-09-22.  
  **Happened** 2025-10-01, 9 days later: Department of Climate Energy and the Environment, Fisheries Liaison Services for National Offshore Renewable Energy Designated Maritime Area Plan (National ORE DMAP). [ted:640573-2025](https://ted.europa.eu/en/notice/-/detail/640573-2025)

Signals with no tender (false alarms): 2021-01-04 Department of Finance; 2022-09-21 Department of Environment, Climate and Communications; 2024-08-26 Department of Housing, Local Government and Heritage.
Tenders with no signal (misses): [ted:824601-2026](https://ted.europa.eu/en/notice/-/detail/824601-2026) 2026-11-27; [ted:825429-2026](https://ted.europa.eu/en/notice/-/detail/825429-2026) 2026-11-27; [ted:826130-2026](https://ted.europa.eu/en/notice/-/detail/826130-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
