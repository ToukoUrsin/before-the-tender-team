# PARTIAL: Netherlands: Utrecht University tender calendar

**Idea.** A buyer lists on its own website what it will tender and in which quarter; the tender for that item follows.
**Rule.** If the calendar lists an item, expect a TED notice (contract notice or direct-award notice) from Utrecht University for that item within 365 days of the first capture showing it.
**Kind of demand.** re-tender and new demand. **Join.** same organisation plus the rule. **Source.** Utrecht University aanbestedingskalender (HTML table on uu.nl)

**Verdict: PARTIAL.** fails: enough signals (27 scoreable signals (need 30))

| | |
|---|---|
| Signals | 80 in the file, 27 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 89%: 24 of 27 (95% interval 72% to 96%) |
| Baseline 1: same organisations, random days away from the signal's own window | 31% (organisation level; after the signal: 89%; n=27) |
| Baseline 2: matched organisations without the signal | 32% (5 control organisations) |
| Same organisations, same length of time just before the signal | 41% |
| Lift over random days | 2.79 (95% interval 1.58 to 4.91) |
| Lift over matched organisations | 2.69 (95% interval 1.55 to 4.68) |
| Lead time (signal to tender) | median 103.0 days; middle half 77.2 to 164.8; 96% at least 30 days ahead (n=24) |
| Real tenders in scope | 85; caught 67 (79%); missed 18 |
| Of those in Viran's dataset | 5 in scope, 3 caught |

## What to tune: the buyer's own reliability label for the planned date
Fewer false alarms: raise the confidence threshold: keep only the signals the source or the extraction is sure about. Fewer misses: lower the confidence threshold.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 0.9 | 5 | 40% (2) | 13% (11 of 85) | 2.64 |
| balanced | 0.6 | 27 | 89% (24) | 79% (67 of 85) | 2.79 |
| wide | 0.0 | 44 | 77% (34) | 88% (75 of 85) | 2.57 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 27 scoreable signals (need 30)
- PASS **hit rate**: 89%, 95% interval 72% to 96% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.79 (95% interval 1.58 to 4.91) over a baseline of 31%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.69 (95% interval 1.55 to 4.68) over a baseline of 32%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 103.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-12-06: before 87% (13 of 15), after 92% (11 of 12)

## Leakage
- Signals with any linked tender: 52. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 80. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2024-12-06: before 87% (13 of 15), after 92% (11 of 12). Holds.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-12-06: Universiteit Utrecht, Verhuisdiensten | D/L | Europees | planned Q1 2025 | reliability Midden. [source](https://web.archive.org/web/20241206225829/https://www.uu.nl/organisatie/praktische-zaken/informatie-voor-leveranciers/aanbestedingskalender)  
  **Predicted** If the calendar lists an item, expect a TED notice (contract notice or direct-award notice) from Utrecht University for that item within 365 days of the first capture showing it. Window closes 2025-12-06.  
  **Happened** 2025-03-19, 103 days later: Universiteit Utrecht, Verhuisdiensten. [ted:177230-2025](https://ted.europa.eu/en/notice/-/detail/177230-2025)
- **Saw** 2024-12-06: Universiteit Utrecht, Multireactor Test Systeem | D/L | Europees | planned Q4 2024 | reliability Midden. [source](https://web.archive.org/web/20241206225829/https://www.uu.nl/organisatie/praktische-zaken/informatie-voor-leveranciers/aanbestedingskalender)  
  **Predicted** If the calendar lists an item, expect a TED notice (contract notice or direct-award notice) from Utrecht University for that item within 365 days of the first capture showing it. Window closes 2025-12-06.  
  **Happened** 2025-05-13, 158 days later: Universiteit Utrecht, Research Equipment (SOFC/SOEC Test Station). [ted:307291-2025](https://ted.europa.eu/en/notice/-/detail/307291-2025)
- **Saw** 2024-12-06: Universiteit Utrecht, Isolatoren voor nieuwe onderwijs- en onderzoeksfaciliteit faculteit DGK | D/L | Europees | planned Q4 2024 | reliability Midden. [source](https://web.archive.org/web/20241206225829/https://www.uu.nl/organisatie/praktische-zaken/informatie-voor-leveranciers/aanbestedingskalender)  
  **Predicted** If the calendar lists an item, expect a TED notice (contract notice or direct-award notice) from Utrecht University for that item within 365 days of the first capture showing it. Window closes 2025-12-06.  
  **Happened** 2025-01-13, 38 days later: Universiteit Utrecht, Mediadiensten. [ted:19828-2025](https://ted.europa.eu/en/notice/-/detail/19828-2025)
- **Saw** 2025-02-14: Universiteit Utrecht, Veevoer | D/L | Europees | planned Q2 2025 | reliability Hoog | first seen on the English page of the calendar as "Animal feed". [source](https://web.archive.org/web/20250214054224/https://www.uu.nl/en/organisation/practical-matters/information-for-suppliers/tender-calendar)  
  **Predicted** If the calendar lists an item, expect a TED notice (contract notice or direct-award notice) from Utrecht University for that item within 365 days of the first capture showing it. Window closes 2026-02-14.  
  **Happened** 2025-04-18, 63 days later: Universiteit Utrecht, Veevoer voor varkens. [ted:257644-2025](https://ted.europa.eu/en/notice/-/detail/257644-2025)
- **Saw** 2025-02-14: Universiteit Utrecht, Groenonderhoud buitenruimte | D/L | Europees | planned Q2 2025 | reliability Midden | first seen on the English page of the calendar as "Park maintenance". [source](https://web.archive.org/web/20250214054224/https://www.uu.nl/en/organisation/practical-matters/information-for-suppliers/tender-calendar)  
  **Predicted** If the calendar lists an item, expect a TED notice (contract notice or direct-award notice) from Utrecht University for that item within 365 days of the first capture showing it. Window closes 2026-02-14.  
  **Happened** 2025-09-05, 203 days later: Universiteit Utrecht, Groenonderhoud. [ted:582289-2025](https://ted.europa.eu/en/notice/-/detail/582289-2025)

Signals with no tender (false alarms): 2024-12-06 Universiteit Utrecht; 2024-12-06 Universiteit Utrecht; 2025-05-16 Universiteit Utrecht.
Tenders with no signal (misses): [ted:782277-2026](https://ted.europa.eu/en/notice/-/detail/782277-2026) 2026-11-10; [ted:771050-2026](https://ted.europa.eu/en/notice/-/detail/771050-2026) 2026-11-05; [ted:765614-2026](https://ted.europa.eu/en/notice/-/detail/765614-2026) 2026-11-04.

## Earlier claim
- {"where": "signals/proof/portal-lag-exhaust.md Part 2; WRITEUP.md section 2 row Netherlands and section 3 (69%)", "n_signals": 49, "hit_rate": 0.69, "median_lead_days": 122, "baseline": null, "verdict": "PROVEN", "text": "34 of about 49 listed items got a UU TED notice after the listing, median 122 days; matches were made by hand (same buyer, same object), several by English titles and direct-award notices; 4 of 7 \"Hoog\" rows had their notice before the first capture"}

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
