# PARTIAL: EU: first works call for a named building, then the building-systems lot

**Idea.** Once the first works lot for a named building is out, the lots for heating, ventilation, plumbing and electrical installations follow.
**Rule.** If a buyer publishes the first works call naming a building, expect a separate later call for building installation work (CPV 453) from the same buyer naming the same building within 365 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED notices (first works call for a building named earlier in a design contest or architect call)

**Verdict: PARTIAL.** fails: signal really ahead of the tender (19% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%))

| | |
|---|---|
| Signals | 3381 in the file, 2519 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 19%: 467 of 2519 (95% interval 17% to 20%) |
| Baseline 1: same organisations, random days away from the signal's own window | 2.9% (organisation level; after the signal: 19%; n=2519) |
| Baseline 2: matched organisations without the signal | 0.4% (2127 control organisations) |
| Same organisations, same length of time just before the signal | 1.2% |
| Lift over random days | 6.39 (95% interval 5.03 to 8.13) |
| Lift over matched organisations | 41.37 (95% interval 22.99 to 74.45) |
| Lead time (signal to tender) | median 127.0 days; middle half 54.5 to 230.0; 86% at least 30 days ahead (n=467) |
| Real tenders in scope | 29081; caught 1431 (4.9%); missed 27650 |
| Of those in Viran's dataset | 72 in scope, 0 caught |

## What to tune: how long after the first works call we wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 2908 | 12% (357) | 2.7% (783 of 29081) | 5.00 |
| balanced | 365 | 2519 | 19% (467) | 4.9% (1431 of 29081) | 6.39 |
| wide | 730 | 1692 | 25% (418) | 7.4% (2152 of 29081) | 9.45 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2519 scoreable signals (need 30)
- PASS **hit rate**: 19%, 95% interval 17% to 20% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 6.39 (95% interval 5.03 to 8.13) over a baseline of 2.9%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 41.37 (95% interval 22.99 to 74.45) over a baseline of 0.4%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- FAIL **signal really ahead of the tender**: 19% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 127.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-12-30: before 19% (339 of 1765), after 17% (128 of 754)

## Leakage
- Signals with any linked tender: 862. Tender on or before the signal (and none after): 0. Same procedure as the signal: 199. Share not ahead: 19%.
- Hits inside 7 days: 22 (4.7%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 3381.

## Out of time
- cut 2024-12-30: before 19% (339 of 1765), after 17% (128 of 754). Holds.

## Organisations
- 1913 organisations in the signals, 1913 found as buyers in the corpus (1913 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-02-04: SBH | Schulbau Hamburg, Dacharbeiten, Bekassinenau 32. [source](https://ted.europa.eu/en/notice/-/detail/59582-2022)  
  **Predicted** If a buyer publishes the first works call naming a building, expect a separate later call for building installation work (CPV 453) from the same buyer naming the same building within 365 days. Window closes 2023-02-04.  
  **Happened** 2022-02-23, 19 days later: SBH | Schulbau Hamburg, Heizung, Bekassinenau 32. [ted:97124-2022](https://ted.europa.eu/en/notice/-/detail/97124-2022)
- **Saw** 2024-06-06: Stiftung Preußische Schlösser und Gärten Berlin-Brandenburg, Elektrotechnische Anlagen (Stark- und Schwachstrom), Schloss Cecilienhof im Neuen Garten Potsdam. [source](https://ted.europa.eu/en/notice/-/detail/336070-2024)  
  **Predicted** If a buyer publishes the first works call naming a building, expect a separate later call for building installation work (CPV 453) from the same buyer naming the same building within 365 days. Window closes 2025-06-06.  
  **Happened** 2024-10-11, 127 days later: Stiftung Preußische Schlösser und Gärten Berlin-Brandenburg, Stark- und Schwachstromarbeiten Besucherempfang Neues Palais. [ted:613693-2024](https://ted.europa.eu/en/notice/-/detail/613693-2024)
- **Saw** 2024-08-28: ОБЩИНА СИЛИСТРА, Основен ремонт и обновяване на сградата на Младежки дом, внедряване на мерки за енергийна ефективност, достъпна архитектурна среда и благоустрояване на двора в пи с идентификатор 66425.500.3975 по КК . [source](https://ted.europa.eu/en/notice/-/detail/514704-2024)  
  **Predicted** If a buyer publishes the first works call naming a building, expect a separate later call for building installation work (CPV 453) from the same buyer naming the same building within 365 days. Window closes 2025-08-28.  
  **Happened** 2025-04-15, 230 days later: ОБЩИНА СИЛИСТРА, Основен ремонт и обновяване на сградата на Драматичен театър „Сава Доброплодни“, внедряване на мерки за енергийна ефективност, достъпна архитектурна среда в ПИ с идентификатор 66425.500.3698 по КК и КР на гр. Силистра – промяна по чл.154 от ЗУТ. [ted:244181-2025](https://ted.europa.eu/en/notice/-/detail/244181-2025)
- **Saw** 2024-10-02: DB InfraGO AG – Geschäftsbereich Fahrweg (Bukr 16), Ausführung und Planung Tiefbau HST Projekte. [source](https://ted.europa.eu/en/notice/-/detail/591250-2024)  
  **Predicted** If a buyer publishes the first works call naming a building, expect a separate later call for building installation work (CPV 453) from the same buyer naming the same building within 365 days. Window closes 2025-10-02.  
  **Happened** 2024-11-25, 54 days later: DB InfraGO AG – Geschäftsbereich Fahrweg (Bukr 16), Ausführung und Planung Tiefbau HST Projekte. [ted:715682-2024](https://ted.europa.eu/en/notice/-/detail/715682-2024)
- **Saw** 2024-12-06: NEOTOA, VITRÉ « La Mélinais » – N° 2022CN11 / 1167AC01 – Travaux de construction de 42 logements en accession et d’une salle associative et communale. [source](https://ted.europa.eu/en/notice/-/detail/745720-2024)  
  **Predicted** If a buyer publishes the first works call naming a building, expect a separate later call for building installation work (CPV 453) from the same buyer naming the same building within 365 days. Window closes 2025-12-06.  
  **Happened** 2025-09-16, 284 days later: NEOTOA, VITRÉ « La Mélinais » – N° 2022CN11 / 1167AC01 – Travaux de construction de 42 logements en accession et d’une salle associative et communale - Relance des lots Plomberie et Electricité. [ted:605243-2025](https://ted.europa.eu/en/notice/-/detail/605243-2025)

Signals with no tender (false alarms): 2021-06-25 Agentur für die Verfahren und die Aufsicht im Bereich öffentliche Bau- Dienstleistungs- und Lieferaufträge; 2022-10-28 Kölner Sportstätten GmbH; 2023-05-05 Jēkabpils novada pašvaldība.
Tenders with no signal (misses): [ted:824566-2026](https://ted.europa.eu/en/notice/-/detail/824566-2026) 2026-11-27; [ted:824647-2026](https://ted.europa.eu/en/notice/-/detail/824647-2026) 2026-11-27; [ted:824705-2026](https://ted.europa.eu/en/notice/-/detail/824705-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
