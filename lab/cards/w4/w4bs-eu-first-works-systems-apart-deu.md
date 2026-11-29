# PROVEN: Germany: first works call for a named building without installation lots, then the building-systems call

**Idea.** Same rule, one country.
**Rule.** If a buyer in Germany publishes the first works call naming a building and that procedure has no building installation lot (CPV 453), expect a separate later call for building installation work (CPV 453) from the same buyer naming the same building within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED notices (first works call for a building named earlier in a design contest or architect call)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 741 in the file, 539 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 33%: 178 of 539 (95% interval 29% to 37%) |
| Baseline 1: same organisations, random days away from the signal's own window | 6.3% (organisation level; after the signal: 33%; n=539) |
| Baseline 2: matched organisations without the signal | 0.2% (462 control organisations) |
| Same organisations, same length of time just before the signal | 0.8% |
| Lift over random days | 5.19 (95% interval 3.68 to 7.33) |
| Lift over matched organisations | 105.00 (95% interval 23.30 to 473.26) |
| Lead time (signal to tender) | median 161.0 days; middle half 67.8 to 251.8; 88% at least 30 days ahead (n=178) |
| Real tenders in scope | 12510; caught 811 (6.5%); missed 11699 |
| Of those in Viran's dataset | 15 in scope, 0 caught |

## What to tune: how long after the first works call we wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 636 | 20% (126) | 2.9% (369 of 12510) | 3.22 |
| balanced | 365 | 539 | 33% (178) | 6.5% (811 of 12510) | 5.19 |
| wide | 730 | 371 | 45% (167) | 10.0% (1250 of 12510) | 9.26 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 539 scoreable signals (need 30)
- PASS **hit rate**: 33%, 95% interval 29% to 37% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 5.19 (95% interval 3.68 to 7.33) over a baseline of 6.3%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 105.00 (95% interval 23.30 to 473.26) over a baseline of 0.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 161.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-12-10: before 34% (127 of 379), after 32% (51 of 160)

## Leakage
- Signals with any linked tender: 283. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 7 (3.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 741.

## Out of time
- cut 2024-12-10: before 34% (127 of 379), after 32% (51 of 160). Holds.

## Organisations
- 389 organisations in the signals, 389 found as buyers in the corpus (389 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-10-20: Staatsbetrieb Sächsisches Immobilien- und Baumanagement, Zentrale,  SSC VVM, Zentrale Vergabestelle, 21O40419_Landesdirektion Sachsen, Servicestelle Dresden, Sanierung und Brandschutz. [source](https://ted.europa.eu/en/notice/-/detail/531904-2021)  
  **Predicted** If a buyer in Germany publishes the first works call naming a building and that procedure has no building installation lot (CPV 453), expect a separate later call for building installation work (CPV 453) from the same buyer naming the same building within 365 days. Window closes 2022-10-20.  
  **Happened** 2021-11-12, 23 days later: Staatsbetrieb Sächsisches Immobilien- und Baumanagement, Zentrale,  SSC VVM, Zentrale Vergabestelle, 21O50305   TUD Willersbau, Gesamtsanierung. [ted:575740-2021](https://ted.europa.eu/en/notice/-/detail/575740-2021)
- **Saw** 2022-06-10: Landkreis Rosenheim - Kreiseigener Hochbau, Gerüstarbeiten. [source](https://ted.europa.eu/en/notice/-/detail/309827-2022)  
  **Predicted** If a buyer in Germany publishes the first works call naming a building and that procedure has no building installation lot (CPV 453), expect a separate later call for building installation work (CPV 453) from the same buyer naming the same building within 365 days. Window closes 2023-06-10.  
  **Happened** 2022-11-18, 161 days later: Landkreis Rosenheim - Kreiseigener Hochbau, Elektroinstallationsarbeiten. [ted:642351-2022](https://ted.europa.eu/en/notice/-/detail/642351-2022)
- **Saw** 2024-09-20: GMH | Gebäudemanagement Hamburg GmbH, GaLa-Bau, Heubergredder 38. [source](https://ted.europa.eu/en/notice/-/detail/568126-2024)  
  **Predicted** If a buyer in Germany publishes the first works call naming a building and that procedure has no building installation lot (CPV 453), expect a separate later call for building installation work (CPV 453) from the same buyer naming the same building within 365 days. Window closes 2025-09-20.  
  **Happened** 2025-07-15, 298 days later: GMH | Gebäudemanagement Hamburg GmbH, Heubergredder 38 - Blitzschutz. [ted:459343-2025](https://ted.europa.eu/en/notice/-/detail/459343-2025)
- **Saw** 2024-09-23: Stadt Würzburg, M0056 Umbau Bauhaus Würzburg - BA III - Südflügel und Kopfbau - 24BO0017 013.1 Baumeisterarbeiten nach DIN ATV 18299, 18300, 18330, 18331, 18335, 18336, 18459. [source](https://ted.europa.eu/en/notice/-/detail/569623-2024)  
  **Predicted** If a buyer in Germany publishes the first works call naming a building and that procedure has no building installation lot (CPV 453), expect a separate later call for building installation work (CPV 453) from the same buyer naming the same building within 365 days. Window closes 2025-09-23.  
  **Happened** 2024-11-29, 67 days later: Stadt Würzburg, M0056 Umbau Bauhaus Würzburg - BA III - Südflügel und Kopfbau - 24BO0033 042 Sanitärtechnische Anlagen inkl. Instandhaltung nach ATV DIN 18299 und 18381. [ted:731077-2024](https://ted.europa.eu/en/notice/-/detail/731077-2024)
- **Saw** 2025-10-13: Landkreis Bad Kissingen, 003.2 - 2.BA Entwässerung Erdbau. [source](https://ted.europa.eu/en/notice/-/detail/668448-2025)  
  **Predicted** If a buyer in Germany publishes the first works call naming a building and that procedure has no building installation lot (CPV 453), expect a separate later call for building installation work (CPV 453) from the same buyer naming the same building within 365 days. Window closes 2026-10-13.  
  **Happened** 2026-06-15, 245 days later: Landkreis Bad Kissingen, 400_040.1 Eisspeicheranlage zur Wärme- und Kälteversorgung inkl. MSR Technik. [ted:407083-2026](https://ted.europa.eu/en/notice/-/detail/407083-2026)

Signals with no tender (false alarms): 2025-05-26 Interkommunale Vergabestelle des Landkreise Fulda im Auftrag der Stadt Hünfeld; 2024-11-07 Vergabe und Beschaffungszentrum Dortmund; 2025-04-30 Stadt Hemau.
Tenders with no signal (misses): [ted:825210-2026](https://ted.europa.eu/en/notice/-/detail/825210-2026) 2026-11-27; [ted:825901-2026](https://ted.europa.eu/en/notice/-/detail/825901-2026) 2026-11-27; [ted:825907-2026](https://ted.europa.eu/en/notice/-/detail/825907-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
