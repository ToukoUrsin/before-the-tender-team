# PARTIAL: TED prior notices: planned date at least 90 days ahead

**Idea.** A prior information notice in the new TED forms can carry the planned publication date of the contract notice. Almost nobody reads that field. If buyers keep it, a supplier knows the month of the call from the day of the prior notice.
**Rule.** If a prior information notice states a planned date of the contract notice at least 90 days ahead, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED search API, field future-notice (eForms BT-127, planned date of the future contract notice) on planning notices

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.42 (95% interval 1.37 to 1.47) over a baseline of 43%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 8528 in the file, 6492 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 61%: 3945 of 6492 (95% interval 60% to 62%) |
| Baseline 1: same organisations, random days away from the signal's own window | 43% (organisation level; after the signal: 61%; n=6492) |
| Baseline 2: matched organisations without the signal | 16% (4613 control organisations) |
| Same organisations, same length of time just before the signal | 48% |
| Lift over random days | 1.42 (95% interval 1.37 to 1.47) |
| Lift over matched organisations | 3.81 (95% interval 3.59 to 4.04) |
| Lead time (signal to tender) | median 126.0 days; middle half 70.0 to 198.0; 91% at least 30 days ahead (n=3945) |
| Real tenders in scope | 196227; caught 13897 (7.1%); missed 182330 |
| Of those in Viran's dataset | 3140 in scope, 430 caught |

## What to tune: how far from the planned date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 7134 | 51% (3673) | 5.4% (10555 of 196227) | 1.37 |
| balanced | 90 | 6492 | 61% (3945) | 7.1% (13897 of 196227) | 1.42 |
| wide | 270 | 5469 | 73% (3974) | 9.8% (19185 of 196227) | 1.40 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 6492 scoreable signals (need 30)
- PASS **hit rate**: 61%, 95% interval 60% to 62% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.42 (95% interval 1.37 to 1.47) over a baseline of 43%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 3.81 (95% interval 3.59 to 4.04) over a baseline of 16%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 126.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-04-16: before 61% (2762 of 4555), after 61% (1183 of 1937)

## Leakage
- Signals with any linked tender: 5376. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 41 (1.0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 8528.

## Out of time
- cut 2025-04-16: before 61% (2762 of 4555), after 61% (1183 of 1937). Holds.

## Organisations
- 2047 organisations in the signals, 2047 found as buyers in the corpus (790 exact name, 0 by name inside name, 0 by key words, 1257 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-03-21: AUTOROUTES DU SUD DE LA FRANCE (ASF), France – Surface work for highways – Autoroute A61 - Section Carcassonne-Ouest/Castelnaudary - Entretien des chaussées | planned date of the contract notice (BT-127): 2024-06-26 | notice type pin-only (170693-2024). [source](https://ted.europa.eu/en/notice/-/detail/170693-2024)  
  **Predicted** If a prior information notice states a planned date of the contract notice at least 90 days ahead, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2024-09-24.  
  **Happened** 2024-05-30, 70 days later: AUTOROUTES DU SUD DE LA FRANCE (ASF), A61 REFECTION DES CHAUSSEES DES AIRES DE PORT LAURAGAIS ET DE RENNEVILLE. [ted:319351-2024](https://ted.europa.eu/en/notice/-/detail/319351-2024)
- **Saw** 2024-03-22: Ministerstwo Spraw Wewnętrznych i Administracji, Poland – Technical computer support services – Świadczenie usług utrzymaniowych oraz rekonfiguracyjnych dla aplikacji ST CRP oraz aplikacji mobilnej Alarm112 przez okres 24 miesięcy | planned date of the contract notice (BT-127): 2024-08-15 | notice type pin-rtl (173248-2024). [source](https://ted.europa.eu/en/notice/-/detail/173248-2024)  
  **Predicted** If a prior information notice states a planned date of the contract notice at least 90 days ahead, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2024-11-13.  
  **Happened** 2024-07-26, 126 days later: Ministerstwo Spraw Wewnętrznych i Administracji, Świadczenie usługi wsparcia technicznego dla sprzętu HPE. [ted:449889-2024](https://ted.europa.eu/en/notice/-/detail/449889-2024)
- **Saw** 2024-03-27: Adif-Alta Velocidad, Spain – Engineering works and construction works – Obras de Renovación de traviesas (Fase 4) en la Línea de Alta Velocidad Madrid-Sevilla. | planned date of the contract notice (BT-127): 2024-12-31 | notice type pin-only (183310-2024). [source](https://ted.europa.eu/en/notice/-/detail/183310-2024)  
  **Predicted** If a prior information notice states a planned date of the contract notice at least 90 days ahead, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-03-31.  
  **Happened** 2024-10-11, 198 days later: Adif-Alta Velocidad, Ejecución de las obras del proyecto de adecuación de pasos superiores y túneles para la instalación de detectores de caída de objetos y de mejora de pasos superiores de la línea 600 (Valencia-Estación del Nord – cambiador de la Boella). [ted:616429-2024](https://ted.europa.eu/en/notice/-/detail/616429-2024)
- **Saw** 2025-01-31: SYKEHUSINNKJØP HF, Norway – Hotel meeting and conference services – Prior information notice, courses and conference services for the health authorities in Norway | planned date of the contract notice (BT-127): 2025-10-01 | notice type pin-only (67181-2025). [source](https://ted.europa.eu/en/notice/-/detail/67181-2025)  
  **Predicted** If a prior information notice states a planned date of the contract notice at least 90 days ahead, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2025-12-30.  
  **Happened** 2025-10-29, 271 days later: SYKEHUSINNKJØP HF, Courses and conference services for the health authorities in Norway. [ted:715346-2025](https://ted.europa.eu/en/notice/-/detail/715346-2025)
- **Saw** 2025-11-07: Amgros I/S, Denmark – Pharmaceutical products – Amgros' udbud 2027 | planned date of the contract notice (BT-127): 2026-03-01 | notice type pin-only (739928-2025). [source](https://ted.europa.eu/en/notice/-/detail/739928-2025)  
  **Predicted** If a prior information notice states a planned date of the contract notice at least 90 days ahead, expect a competition notice from the same buyer with the same 4-digit CPV within 90 days either side of that date. Window closes 2026-05-30.  
  **Happened** 2025-12-08, 31 days later: Amgros I/S, Amgros 2026 1.1462.a. [ted:813901-2025](https://ted.europa.eu/en/notice/-/detail/813901-2025)

Signals with no tender (false alarms): 2023-10-02 Etelä-Karjalan hyvinvointialue (593100-2023); 2024-07-03 Chu de Grenoble alpe (393979-2024); 2025-03-21 Photovoltaikanlage Heidenheim (183750-2025).
Tenders with no signal (misses): [ted:824549-2026](https://ted.europa.eu/en/notice/-/detail/824549-2026) 2026-11-27; [ted:824558-2026](https://ted.europa.eu/en/notice/-/detail/824558-2026) 2026-11-27; [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
