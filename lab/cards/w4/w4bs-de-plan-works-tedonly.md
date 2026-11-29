# DEAD: Germany: planning-service call for a named building -> works calls on TED only (no national list)

**Idea.** Same rule as w4bs-de-plan-works, scored against TED alone, to show what the national list adds.
**Rule.** If a German public buyer publishes a planning-service call (CPV 71) on TED whose title names a building, expect a works call (CPV 45) on TED from the same buyer naming the same building within 24 months.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED contract notices and oeffentlichevergabe.de (German federal notice service), planning services CPV 710/712/713/714/715 and design contests

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.93, interval 0.80 to 1.08, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 2823 in the file, 2745 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 11%: 313 of 2745 (95% interval 10% to 13%) |
| Baseline 1: same organisations, random days away from the signal's own window | 12% (organisation level; after the signal: 12%; n=2414) |
| Baseline 2: matched organisations without the signal | 0.1% (870 control organisations) |
| Same organisations, same length of time just before the signal | 3.8% |
| Lift over random days | 0.93 (95% interval 0.80 to 1.08) |
| Lift over matched organisations | 165.00 (95% interval 39.67 to 686.22) |
| Lead time (signal to tender) | median 385.0 days; middle half 125.0 to 545.0; 90% at least 30 days ahead (n=313) |
| Real tenders in scope | 89363; caught 2689 (3.0%); missed 86674 |
| Of those in Viran's dataset | 75 in scope, 2 caught |

## What to tune: how long we wait for the works call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 2822 | 5.3% (149) | 1.2% (1040 of 89363) | 0.55 |
| balanced | 730 | 2745 | 11% (313) | 3.0% (2689 of 89363) | 0.93 |
| wide | 1095 | 1950 | 20% (381) | 5.5% (4941 of 89363) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2745 scoreable signals (need 30)
- PASS **hit rate**: 11%, 95% interval 10% to 13% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.93 (95% interval 0.80 to 1.08) over a baseline of 12%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 165.00 (95% interval 39.67 to 686.22) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 385.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-11-16: before 12% (227 of 1921), after 10% (86 of 824)

## Leakage
- Signals with any linked tender: 615. Tender on or before the signal (and none after): 0. Same procedure as the signal: 1. Share not ahead: 0%.
- Hits inside 7 days: 9 (2.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 2823.

## Out of time
- cut 2023-11-16: before 12% (227 of 1921), after 10% (86 of 824). Holds.

## Organisations
- 1922 organisations in the signals, 1921 found as buyers in the corpus (1917 exact name, 4 by name inside name, 0 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-06-15: Landeshauptstadt Stuttgart, 14080101 – Grundschule Kaltental 2. BA, Architektenleistungen. [source](https://ted.europa.eu/en/notice/-/detail/299928-2021)  
  **Predicted** If a German public buyer publishes a planning-service call (CPV 71) on TED whose title names a building, expect a works call (CPV 45) on TED from the same buyer naming the same building within 24 months. Window closes 2023-06-15.  
  **Happened** 2021-10-18, 125 days later: Landeshauptstadt Stuttgart -, 14080401 - Grundschule Kaltental Neubau Mensa mit Schulräumen, Neubau Aufzuganlage. [ted:526566-2021](https://ted.europa.eu/en/notice/-/detail/526566-2021)
- **Saw** 2023-06-22: Stadt Pforzheim - Zentrale Vergabestelle, Sanierung Nagoldfreibad - Generalplanung. [source](https://ted.europa.eu/en/notice/-/detail/377882-2023)  
  **Predicted** If a German public buyer publishes a planning-service call (CPV 71) on TED whose title names a building, expect a works call (CPV 45) on TED from the same buyer naming the same building within 24 months. Window closes 2025-06-21.  
  **Happened** 2024-12-18, 545 days later: Stadt Pforzheim - Zentrale Vergabestelle, Sanierung Nagoldfreibad - Rohbau Technikgebäude. [ted:776464-2024](https://ted.europa.eu/en/notice/-/detail/776464-2024)
- **Saw** 2023-06-28: Stadt Weinheim, Neubau Kita Kuhweid und MGH Weinheim, Fachplanung Technische Ausrüstung ELT. [source](https://ted.europa.eu/en/notice/-/detail/385189-2023)  
  **Predicted** If a German public buyer publishes a planning-service call (CPV 71) on TED whose title names a building, expect a works call (CPV 45) on TED from the same buyer naming the same building within 24 months. Window closes 2025-06-27.  
  **Happened** 2025-05-02, 674 days later: Stadt Weinheim, Neubau Kita Kuhweid und MGH Weinheim, Erdbauarbeiten und Entwässerungskanalarbeiten. [ted:281628-2025](https://ted.europa.eu/en/notice/-/detail/281628-2025)
- **Saw** 2023-12-26: Kreis Düren, Projektsteuerungsleistungen Neubau Nelly-Pütz-Berufskolleg. [source](https://ted.europa.eu/en/notice/-/detail/787673-2023)  
  **Predicted** If a German public buyer publishes a planning-service call (CPV 71) on TED whose title names a building, expect a works call (CPV 45) on TED from the same buyer naming the same building within 24 months. Window closes 2025-12-25.  
  **Happened** 2024-01-26, 31 days later: Kreis Düren, GÜ-Vertrag Neubau Nelly-Pütz-Berufskolleg. [ted:55277-2024](https://ted.europa.eu/en/notice/-/detail/55277-2024)
- **Saw** 2024-08-01: Verbandsgemeindeverwaltung Trier-Land, Ingenieurleistung der Tragwerksplanung der Generalsanierung der Grundschule Kordel. [source](https://ted.europa.eu/en/notice/-/detail/463102-2024)  
  **Predicted** If a German public buyer publishes a planning-service call (CPV 71) on TED whose title names a building, expect a works call (CPV 45) on TED from the same buyer naming the same building within 24 months. Window closes 2026-08-01.  
  **Happened** 2025-08-21, 385 days later: Verbandsgemeindeverwaltung Trier-Land, Gerüstarbeiten im Rahmen der Generalsanierung der Grundschule Kordel. [ted:545787-2025](https://ted.europa.eu/en/notice/-/detail/545787-2025)

Signals with no tender (false alarms): 2021-01-08 Zweckverband Staatliche weiterführende Schulen im Süden des Landkreises München; 2022-04-11 Flecken Steyerberg; 2023-10-03 Gebäudemanagement Wuppertal der Stadt Wuppertal.
Tenders with no signal (misses): [ted:824593-2026](https://ted.europa.eu/en/notice/-/detail/824593-2026) 2026-11-27; [ted:824597-2026](https://ted.europa.eu/en/notice/-/detail/824597-2026) 2026-11-27; [ted:824659-2026](https://ted.europa.eu/en/notice/-/detail/824659-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
