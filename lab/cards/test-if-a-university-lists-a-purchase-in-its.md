# DEAD: If a university lists a purchase in its tender calendar, expect a call from it within 12 m

**Idea.** If a university lists a purchase in its tender calendar, expect a call from it within 12 months
**Rule.** If a university lists a purchase in its tender calendar, expect a call from it within 12 months
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** idea-test.csv

**Verdict: DEAD.** no better than the same organisations on a random day: lift 1.00, interval 0.96 to 1.05, a lift of 1.5 is ruled out; these organisations publish such a tender anyway: 100% of random days are followed by one inside the window, so the best possible lift is 1.00 and the measured one is 1.00

| | |
|---|---|
| Signals | 79 in the file, 43 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 100%: 43 of 43 (95% interval 92% to 100%) |
| Baseline 1: same organisations, random days | 100% (organisation level; after the signal: 100%; n=43) |
| Baseline 2: matched organisations without the signal | 100% (5 control organisations) |
| Same organisations, same length of time just before the signal | 100% |
| Lift over random days | 1.00 (95% interval 0.96 to 1.05) |
| Lift over matched organisations | 1.00 (95% interval 0.96 to 1.05) |
| Lead time (signal to tender) | median 7.0 days; middle half 3.0 to 35.0; 42% at least 30 days ahead (n=43) |
| Real tenders in scope | 60; caught 60 (100%); missed 0 |
| Of those in Viran's dataset | 4 in scope, 4 caught |

## What to tune: how long we wait for the tender
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 67 | 100% (67) | 93% (56 of 60) | 1.00 |
| balanced | 360 | 43 | 100% (43) | 100% (60 of 60) | 1.00 |
| wide | 540 | 31 | 100% (31) | 100% (60 of 60) | 1.00 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 43 scoreable signals (need 30)
- PASS **hit rate**: 100%, 95% interval 92% to 100% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.00 (95% interval 0.96 to 1.05) over a baseline of 100%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.00 (95% interval 0.96 to 1.05) over a baseline of 100%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 7.0 days (need 30)
- FAIL **holds after the cut date**: cut 2025-05-16: before 100% (31 of 31), after 100% (12 of 12)

## Leakage
- Signals with any linked tender: 67. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 13 (30%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 0.

## Out of time
- cut 2025-05-16: before 100% (31 of 31), after 100% (12 of 12). Does not hold.

## Organisations
- 1 organisations in the signals, 1 found as buyers in the corpus (1 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-12-06: Universiteit Utrecht, Renovatie Academiegebouw - ontwerpdiensten | D/L | Europees | planned Q1 2025 | reliability Midden. [source](https://web.archive.org/web/20241206225829/https://www.uu.nl/organisatie/praktische-zaken/informatie-voor-leveranciers/aanbestedingskalender)  
  **Predicted** If a university lists a purchase in its tender calendar, expect a call from it within 12 months. Window closes 2025-12-01.  
  **Happened** 2025-01-10, 35 days later: Universiteit Utrecht, Dagelijks onderhoud natte koeltorens. [ted:14995-2025](https://ted.europa.eu/en/notice/-/detail/14995-2025)
- **Saw** 2024-12-06: Universiteit Utrecht, Mediadiensten | D/L | Europees | planned Q1 2025 | reliability Midden. [source](https://web.archive.org/web/20241206225829/https://www.uu.nl/organisatie/praktische-zaken/informatie-voor-leveranciers/aanbestedingskalender)  
  **Predicted** If a university lists a purchase in its tender calendar, expect a call from it within 12 months. Window closes 2025-12-01.  
  **Happened** 2025-01-10, 35 days later: Universiteit Utrecht, Dagelijks onderhoud natte koeltorens. [ted:14995-2025](https://ted.europa.eu/en/notice/-/detail/14995-2025)
- **Saw** 2025-05-16: Universiteit Utrecht, Onderhoud camerabewakingssystemen | D/L | Europees | planned Q3 2025 | reliability Laag. [source](https://web.archive.org/web/20250516043353/https://www.uu.nl/organisatie/praktische-zaken/informatie-voor-leveranciers/aanbestedingskalender)  
  **Predicted** If a university lists a purchase in its tender calendar, expect a call from it within 12 months. Window closes 2026-05-11.  
  **Happened** 2025-05-19, 3 days later: Universiteit Utrecht, Uitvoering ERD WGA en ZW. [ted:321520-2025](https://ted.europa.eu/en/notice/-/detail/321520-2025)
- **Saw** 2025-05-16: Universiteit Utrecht, Veevoer | D/L | Europees | planned Q2 2025 | reliability Hoog. [source](https://web.archive.org/web/20250516043353/https://www.uu.nl/organisatie/praktische-zaken/informatie-voor-leveranciers/aanbestedingskalender)  
  **Predicted** If a university lists a purchase in its tender calendar, expect a call from it within 12 months. Window closes 2026-05-11.  
  **Happened** 2025-05-19, 3 days later: Universiteit Utrecht, Uitvoering ERD WGA en ZW. [ted:321520-2025](https://ted.europa.eu/en/notice/-/detail/321520-2025)
- **Saw** 2025-07-08: Universiteit Utrecht, ERM | D/L | Europees | planned Q3 2025 | reliability Midden. [source](https://web.archive.org/web/20250708163833/https://www.uu.nl/organisatie/praktische-zaken/informatie-voor-leveranciers/aanbestedingskalender)  
  **Predicted** If a university lists a purchase in its tender calendar, expect a call from it within 12 months. Window closes 2026-07-03.  
  **Happened** 2025-07-15, 7 days later: Universiteit Utrecht, Dagelijks onderhoud PV-installaties. [ted:459296-2025](https://ted.europa.eu/en/notice/-/detail/459296-2025)

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
