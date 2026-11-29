# PROVEN: EU: first works call for a named building without completion lots, then the interior-finishing call

**Idea.** When the first works procedure for a named building carries no building completion lot, the floors, joinery, painting and plastering lots are tendered apart, later.
**Rule.** If a buyer publishes the first works call naming a building and that procedure has no building completion lot (CPV 454), expect a separate later call for building completion work (CPV 454) from the same buyer naming the same building within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED notices (first works call for a building named earlier in a design contest or architect call)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 2536 in the file, 1906 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 12%: 225 of 1906 (95% interval 10% to 13%) |
| Baseline 1: same organisations, random days away from the signal's own window | 2.9% (organisation level; after the signal: 12%; n=1906) |
| Baseline 2: matched organisations without the signal | 0.2% (1699 control organisations) |
| Same organisations, same length of time just before the signal | 0.4% |
| Lift over random days | 4.01 (95% interval 3.01 to 5.33) |
| Lift over matched organisations | 57.82 (95% interval 21.29 to 157.02) |
| Lead time (signal to tender) | median 141.0 days; middle half 58.0 to 241.0; 88% at least 30 days ahead (n=225) |
| Real tenders in scope | 19593; caught 657 (3.4%); missed 18936 |
| Of those in Viran's dataset | 25 in scope, 0 caught |

## What to tune: how long after the first works call we wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 2192 | 7.8% (171) | 1.8% (343 of 19593) | 3.00 |
| balanced | 365 | 1906 | 12% (225) | 3.4% (657 of 19593) | 4.01 |
| wide | 730 | 1299 | 17% (218) | 6.6% (1285 of 19593) | 5.49 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1906 scoreable signals (need 30)
- PASS **hit rate**: 12%, 95% interval 10% to 13% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 4.01 (95% interval 3.01 to 5.33) over a baseline of 2.9%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 57.82 (95% interval 21.29 to 157.02) over a baseline of 0.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 141.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-12-17: before 11% (153 of 1335), after 13% (72 of 571)

## Leakage
- Signals with any linked tender: 388. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 12 (5.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 2536.

## Out of time
- cut 2024-12-17: before 11% (153 of 1335), after 13% (72 of 571). Holds.

## Organisations
- 1447 organisations in the signals, 1447 found as buyers in the corpus (1447 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-06-14: Bundesimmobiliengesellschaft m.b.H., 1030 Wien, Anton-von-Webern-Platz 1, Hauptgebäude Universität für Musik und darstellende Kunst, Dachgeschoßausbau - Elektrotechnik. [source](https://ted.europa.eu/en/notice/-/detail/317101-2022)  
  **Predicted** If a buyer publishes the first works call naming a building and that procedure has no building completion lot (CPV 454), expect a separate later call for building completion work (CPV 454) from the same buyer naming the same building within 365 days. Window closes 2023-06-14.  
  **Happened** 2022-11-02, 141 days later: Bundesimmobiliengesellschaft m.b.H., 1030 Wien, Anton-von-Webern Platz 1, Hauptgebäude MDW; Dachgeschoßausbau - Trockenbauarbeiten. [ted:605892-2022](https://ted.europa.eu/en/notice/-/detail/605892-2022)
- **Saw** 2023-11-29: ville de strasbourg, restructuration et extension de la Laiterie salle de musiques actuelles à Strasbourg. [source](https://ted.europa.eu/en/notice/-/detail/723978-2023)  
  **Predicted** If a buyer publishes the first works call naming a building and that procedure has no building completion lot (CPV 454), expect a separate later call for building completion work (CPV 454) from the same buyer naming the same building within 365 days. Window closes 2024-11-28.  
  **Happened** 2023-12-19, 20 days later: ville de strasbourg, restructuration et extension de la Laiterie, salle de musiques actuelles à Strasbourg (67) - lot Tce. [ted:768611-2023](https://ted.europa.eu/en/notice/-/detail/768611-2023)
- **Saw** 2023-12-26: Stadt Nürnberg – Hochbauamt, Zeppelinstraße 10, Lernort Zeppelinfeld, Bautafel. [source](https://ted.europa.eu/en/notice/-/detail/788578-2023)  
  **Predicted** If a buyer publishes the first works call naming a building and that procedure has no building completion lot (CPV 454), expect a separate later call for building completion work (CPV 454) from the same buyer naming the same building within 365 days. Window closes 2024-12-25.  
  **Happened** 2024-08-23, 241 days later: Stadt Nürnberg Hochbauamt, Zeppelinstraße, Lernort Zeppelinfeld - ehemaliger Bahnhof Dutzendteich - 2_1_107 Zimmerer und Dachdeckerarbeiten. [ted:507948-2024](https://ted.europa.eu/en/notice/-/detail/507948-2024)
- **Saw** 2024-12-03: Stadt Göttingen, Erd- und Rohbauarbeiten. [source](https://ted.europa.eu/en/notice/-/detail/738055-2024)  
  **Predicted** If a buyer publishes the first works call naming a building and that procedure has no building completion lot (CPV 454), expect a separate later call for building completion work (CPV 454) from the same buyer naming the same building within 365 days. Window closes 2025-12-03.  
  **Happened** 2025-01-30, 58 days later: Stadt Göttingen, Holzbauarbeiten. [ted:64648-2025](https://ted.europa.eu/en/notice/-/detail/64648-2025)
- **Saw** 2025-04-10: OPAC SAVOIE, TIGNES Le Glattier - Réhabilitation et extension du logement-foyer - Marchés de travaux. [source](https://ted.europa.eu/en/notice/-/detail/232056-2025)  
  **Predicted** If a buyer publishes the first works call naming a building and that procedure has no building completion lot (CPV 454), expect a separate later call for building completion work (CPV 454) from the same buyer naming the same building within 365 days. Window closes 2026-04-10.  
  **Happened** 2026-02-03, 299 days later: OPAC SAVOIE, TIGNES Le Glattier - Réhabilitation et extension du logement-foyer - Marchés de travaux. [ted:77657-2026](https://ted.europa.eu/en/notice/-/detail/77657-2026)

Signals with no tender (false alarms): 2021-06-25 Agentur für die Verfahren und die Aufsicht im Bereich öffentliche Bau- Dienstleistungs- und Lieferaufträge; 2023-05-15 Zarząd Zasobu Komunalnego Jednostka Budżetowa Gminy Wrocław; 2024-08-06 Consejería de Hacienda de la Ciudad Autónoma de Melilla.
Tenders with no signal (misses): [ted:824647-2026](https://ted.europa.eu/en/notice/-/detail/824647-2026) 2026-11-27; [ted:824822-2026](https://ted.europa.eu/en/notice/-/detail/824822-2026) 2026-11-27; [ted:825037-2026](https://ted.europa.eu/en/notice/-/detail/825037-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
