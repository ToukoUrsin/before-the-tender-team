# PARTIAL: Europe: an emergency award without competition that names a flood or fire, then a proper tender from the same body

**Idea.** A body that had to buy without a tender because of a disaster will later tender the reconstruction properly; its own emergency award in TED is the early sign.
**Rule.** If a body publishes an award without competition justified by urgency after a flood, storm or wildfire, expect a competitive notice from the same body that names the disaster within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED: award notices of procedures negotiated without prior call for competition whose title or justification names a flood, storm or wildfire and gives urgency as the reason

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 3.75 (95% interval 0.85 to 16.57) over a baseline of 4.5%; need 1.5 with the lower end above 1.2); fails: beats matched organisations without the signal (lift 0.53 (95% interval 0.29 to 0.96) over a baseline of 51%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 69 in the file, 38 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 26%: 10 of 38 (95% interval 15% to 42%) |
| Baseline 1: same organisations, random days away from the signal's own window | 4.5% (organisation level; after the signal: 21%; n=33) |
| Baseline 2: matched organisations without the signal | 51% (123 control organisations) |
| Same organisations, same length of time just before the signal | 11% |
| Lift over random days | 3.75 (95% interval 0.85 to 16.57) |
| Lift over matched organisations | 0.53 (95% interval 0.29 to 0.96) |
| Lead time (signal to tender) | median 245.0 days; middle half 152.0 to 377.0; 90% at least 30 days ahead (n=10) |
| Real tenders in scope | 398; caught 167 (42%); missed 231 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 58 | 21% (12) | 17% (67 of 398) | 2.93 |
| balanced | 730 | 38 | 26% (10) | 42% (167 of 398) | 3.75 |
| wide | 900 | 21 | 24% (5) | 55% (219 of 398) | 0.33 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 38 scoreable signals (need 30)
- PASS **hit rate**: 26%, 95% interval 15% to 42% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 3.75 (95% interval 0.85 to 16.57) over a baseline of 4.5%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 0.53 (95% interval 0.29 to 0.96) over a baseline of 51%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 245.0 days (need 30)
- PASS **holds after the cut date**: cut 2024-10-11: before 23% (6 of 26), after 33% (4 of 12)

## Leakage
- Signals with any linked tender: 18. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 69.

## Out of time
- cut 2024-10-11: before 23% (6 of 26), after 33% (4 of 12). Holds.

## Organisations
- 69 organisations in the signals, 69 found as buyers in the corpus (69 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-01-06: Państwowe Gospodarstwo Wodne Wody Polskie, Utrzymanie wałów przeciwpowodziowych na terenie NW Kozienice – II koszenie. [source](https://ted.europa.eu/en/notice/-/detail/11865-2023)  
  **Predicted** If a body publishes an award without competition justified by urgency after a flood, storm or wildfire, expect a competitive notice from the same body that names the disaster within 730 days. Window closes 2025-01-05.  
  **Happened** 2023-02-03, 28 days later: Państwowe Gospodarstwo Wodne Wody Polskie, Przebudowa Polderu Żelazna. Etap I. Dokończenie zadania: Część 1 „Budowa i przebudowa wałów przeciwpowodziowych wraz z budową i przebudową obiektów towarzyszących. [ted:69925-2023](https://ted.europa.eu/en/notice/-/detail/69925-2023)
- **Saw** 2023-09-05: MINISTRSTVO ZA NARAVNE VIRE IN PROSTOR, Izvajanje nalog tehnične pisarne za obnovo - strokovno tehničnega svetovanja in pomoči oškodovancem pri odpravi posledic naravnih nesreč povzročenih v letu 2023. [source](https://ted.europa.eu/en/notice/-/detail/533994-2023)  
  **Predicted** If a body publishes an award without competition justified by urgency after a flood, storm or wildfire, expect a competitive notice from the same body that names the disaster within 730 days. Window closes 2025-09-04.  
  **Happened** 2024-01-19, 136 days later: Ministrstvo za naravne vire in prostor Direkcija Republike Slovenije za vode, Izdelava ocen poplavne nevarnosti za dele porečij Drave, Save, Kolpe, Soče in jadranskih rek. [ted:36684-2024](https://ted.europa.eu/en/notice/-/detail/36684-2024)
- **Saw** 2024-10-30: Gmina Stronie Śląskie, Transport odpadów o kodzie 16 82 02-odpady inne niż wymienione w 16 82 01 (pochodzące z powodzi). [source](https://ted.europa.eu/en/notice/-/detail/661518-2024)  
  **Predicted** If a body publishes an award without competition justified by urgency after a flood, storm or wildfire, expect a competitive notice from the same body that names the disaster within 730 days. Window closes 2026-10-30.  
  **Happened** 2025-08-07, 281 days later: Gmina Stronie Śląskie, ODBIÓR I ZAGOSPODAROWANIE ODPADÓW POPOWODZIOWYCH. [ted:517720-2025](https://ted.europa.eu/en/notice/-/detail/517720-2025)
- **Saw** 2024-11-25: Miasto Jelenia Góra, Odbiór i zagospodarowanie odpadów powstałych w wyniku powodzi, od właścicieli nieruchomości położonych na terenie Miasta Jelenia Góra, w okresie od 16.09.2024 r. do 16.10.2024 r.. [source](https://ted.europa.eu/en/notice/-/detail/718048-2024)  
  **Predicted** If a body publishes an award without competition justified by urgency after a flood, storm or wildfire, expect a competitive notice from the same body that names the disaster within 730 days. Window closes 2026-11-25.  
  **Happened** 2025-06-24, 211 days later: Miasto Jelenia Góra, USUWANIE SKUTKÓW POWODZI W MIEŚCIE JELENIA GÓRA POPRZEZ UDROŻNIENIE I ODMULENIE KANALIZACJI DESZCZOWEJ WRAZ Z SEPARATORAMI SUBSTANCJI ROPOPOCHODNYCH I OSADNIKAMI. [ted:402420-2025](https://ted.europa.eu/en/notice/-/detail/402420-2025)
- **Saw** 2024-11-26: Dirección General de Labora Servicio Valenciano de Empleo y Formación, Servicio de alquiler de cuatro unidades móviles para municipios afectados por la DANA para Labora Servicio Valenciano de Empleo y Formación. [source](https://ted.europa.eu/en/notice/-/detail/720094-2024)  
  **Predicted** If a body publishes an award without competition justified by urgency after a flood, storm or wildfire, expect a competitive notice from the same body that names the disaster within 730 days. Window closes 2026-11-26.  
  **Happened** 2026-02-09, 440 days later: Dirección General de Labora Servicio Valenciano de Empleo y Formación, Suministro, montaje e instalación, puesta en marcha y formación del equipamiento para la dotación del aula taller de formación nº 4, de la especialidad madera y mueble, en el CIPFP Catarroja, afectado por la DANA, dependiente de la Dirección General de LABORA, Servicio Valenciano de Empleo y Formación.. [ted:89433-2026](https://ted.europa.eu/en/notice/-/detail/89433-2026)

Signals with no tender (false alarms): 2023-02-17 ОБЩИНА КАРЛОВО; 2023-09-06 ОБЩИНА БЕРКОВИЦА; 2024-09-25 Miasto Bielsko-Biała Urząd Miejski w Bielsku-Białej.
Tenders with no signal (misses): [ted:826798-2026](https://ted.europa.eu/en/notice/-/detail/826798-2026) 2026-11-27; [ted:816450-2026](https://ted.europa.eu/en/notice/-/detail/816450-2026) 2026-11-24; [ted:812552-2026](https://ted.europa.eu/en/notice/-/detail/812552-2026) 2026-11-23.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
