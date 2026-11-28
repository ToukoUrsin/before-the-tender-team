# DEAD: Finland: Research Council infrastructure grants that name an instrument class

**Idea.** When the Research Council of Finland funds a research infrastructure and the grant text names an instrument, a member university tenders that instrument.
**Rule.** If an infrastructure grant names an instrument class, expect a TED notice (contract notice, direct-award notice or prior information notice, CPV 38/33/31/35/48/30) from the same organisation naming that class within 1,100 days of the decision.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** research.fi funding API (Research Council of Finland, funding type 80 Research infrastructure)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.71, interval 0.43 to 1.17, a lift of 1.5 is ruled out; these organisations publish such a tender anyway: 68% of random days are followed by one inside the window, so the best possible lift is 1.47 and the measured one is 0.71

| | |
|---|---|
| Signals | 147 in the file, 43 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 70%: 30 of 43 (95% interval 55% to 81%) |
| Baseline 1: same organisations, random days away from the signal's own window | 68% (organisation level; after the signal: 48%; n=23) |
| Baseline 2: matched organisations without the signal | 1.9% (30 control organisations) |
| Same organisations, same length of time just before the signal | 42% |
| Lift over random days | 0.71 (95% interval 0.43 to 1.17) |
| Lift over matched organisations | 23.46 (95% interval 4.27 to 129.05) |
| Lead time (signal to tender) | median 230.5 days; middle half 113.0 to 415.0; 93% at least 30 days ahead (n=30) |
| Real tenders in scope | 800; caught 66 (8.2%); missed 734 |
| Of those in Viran's dataset | 111 in scope, 3 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 73 | 60% (44) | 4.9% (39 of 800) | 1.16 |
| balanced | 730 | 43 | 70% (30) | 8.2% (66 of 800) | 0.71 |
| wide | 1100 | 24 | 92% (22) | 9.9% (79 of 800) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 43 scoreable signals (need 30)
- PASS **hit rate**: 70%, 95% interval 55% to 81% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.71 (95% interval 0.43 to 1.17) over a baseline of 68%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 23.46 (95% interval 4.27 to 129.05) over a baseline of 1.9%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 230.5 days (need 30)
- FAIL **holds after the cut date**: cut 2022-12-13: before 88% (21 of 24), after 47% (9 of 19)

## Leakage
- Signals with any linked tender: 99. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2022-12-13: before 88% (21 of 24), after 47% (9 of 19). Does not hold.

## Organisations
- 13 organisations in the signals, 13 found as buyers in the corpus (13 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-01-31: Helsingin yliopisto, Facility for Antiproton and Ion Research | instrument classes named: accelerator | FIRI 2021 call: Research infrastructures on 2021–2024 roadmap and Finland's inte (345726). [source](https://research.fi/en/results/funding/69271)  
  **Predicted** If an infrastructure grant names an instrument class, expect a TED notice (contract notice, direct-award notice or prior information notice, CPV 38/33/31/35/48/30) from the same organisation naming that class within 1,100 days of the decision. Window closes 2024-01-31.  
  **Happened** 2022-04-25, 84 days later: University of Helsinki / Department of Physics, Ultra-high-vacuum chamber for thin-film synthesis. [ted:214777-2022](https://ted.europa.eu/en/notice/-/detail/214777-2022)
- **Saw** 2022-12-13: Helsingin yliopisto, Finnish Thermal Ionisation Mass Spectrometer and  metal-free cleanroom facility (FINTIMS) | instrument classes named: ms | FIRI: call for local research infrastructures (353018). [source](https://research.fi/en/results/funding/71217)  
  **Predicted** If an infrastructure grant names an instrument class, expect a TED notice (contract notice, direct-award notice or prior information notice, CPV 38/33/31/35/48/30) from the same organisation naming that class within 1,100 days of the decision. Window closes 2024-12-12.  
  **Happened** 2023-06-02, 171 days later: University of Helsinki, Proton-transfer-reaction mass spectrometer for field measurements. [ted:329522-2023](https://ted.europa.eu/en/notice/-/detail/329522-2023)
- **Saw** 2022-12-13: Ruokavirasto, Finnish Thermal Ionisation Mass Spectrometer and    metal-free cleanroom facility (FINTIMS) | instrument classes named: ms | FIRI: call for local research infrastructures (352843). [source](https://research.fi/en/results/funding/77882)  
  **Predicted** If an infrastructure grant names an instrument class, expect a TED notice (contract notice, direct-award notice or prior information notice, CPV 38/33/31/35/48/30) from the same organisation naming that class within 1,100 days of the decision. Window closes 2024-12-12.  
  **Happened** 2023-04-05, 113 days later: Ruokavirasto, Markkinakartoitus, Nestekromatografi-kolmoiskvadrupoli-massaspektrometri (LC-MS/MS – laite). [ted:204726-2023](https://ted.europa.eu/en/notice/-/detail/204726-2023)
- **Saw** 2022-12-13: Luonnonvarakeskus, Thermal Ionisation Mass Spectrometer (TIMS) and metal-free clean room facility | instrument classes named: ms | FIRI: call for local research infrastructures (352841). [source](https://research.fi/en/results/funding/71205)  
  **Predicted** If an infrastructure grant names an instrument class, expect a TED notice (contract notice, direct-award notice or prior information notice, CPV 38/33/31/35/48/30) from the same organisation naming that class within 1,100 days of the decision. Window closes 2024-12-12.  
  **Happened** 2024-02-01, 415 days later: Luonnonvarakeskus, Kaasukromatografi-massaspektrometri. [ted:67238-2024](https://ted.europa.eu/en/notice/-/detail/67238-2024)
- **Saw** 2022-12-13: Geologian tutkimuskeskus, Finnish Thermal Ionisation Mass Spectrometer and    metal-free cleanroom facility (FINTIMS) | instrument classes named: ms | FIRI: call for local research infrastructures (352843). [source](https://research.fi/en/results/funding/77882)  
  **Predicted** If an infrastructure grant names an instrument class, expect a TED notice (contract notice, direct-award notice or prior information notice, CPV 38/33/31/35/48/30) from the same organisation naming that class within 1,100 days of the decision. Window closes 2024-12-12.  
  **Happened** 2024-06-14, 549 days later: Geologian tutkimuskeskus, INVITATION TO TENDER FOR A TIME-OF-FLIGHT INDUCTIVELY COUPLED PLASMA MASS SPECTROMETER FOR GEOLOGICAL APPLICATIONS. [ted:354467-2024](https://ted.europa.eu/en/notice/-/detail/354467-2024)

Signals with no tender (false alarms): 2021-12-07 CSC - Tieteen tietotekniikan keskus Oy (345560); 2023-12-04 Itä-Suomen yliopisto (358614); 2023-12-04 CSC - Tieteen tietotekniikan keskus Oy (359845).
Tenders with no signal (misses): [ted:814443-2026](https://ted.europa.eu/en/notice/-/detail/814443-2026) 2026-11-24; [ted:812997-2026](https://ted.europa.eu/en/notice/-/detail/812997-2026) 2026-11-23; [ted:807537-2026](https://ted.europa.eu/en/notice/-/detail/807537-2026) 2026-11-20.

## Earlier claim
- {"where": "signals/proof/nordic-research-infra.md Measured numbers; WRITEUP.md section 3 (Finnish research grants 61%)", "n_signals": 23, "hit_rate": 0.61, "median_lead_days": 171, "baseline": 0.35, "verdict": "PROVEN", "text": "FIRI2021 to FIRI2024 cohort: 105 infrastructures, 23 name an instrument class, 14 (61%) followed within 1,100 days by a same-class TED notice from a consortium member, median 171 days; baseline 8 of 23 (35%) in the 1,100 days before; 13 hand-checked cases median 300 days"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
