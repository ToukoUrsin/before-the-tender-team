# PARTIAL: Nobody bid, in a country where the re-run takes long (Spain, Bulgaria, Poland, Romania, Hungary, Croatia)

**Idea.** After a tender with no bids the buyer reworks the terms; in these six countries that takes six weeks or more.
**Rule.** If a result notice of a buyer in Spain, Bulgaria, Poland, Romania, Hungary or Croatia reports no winner in any lot because no tenders were received, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED result notices (eForms), no winner in any lot, stated reason 'no tenders received', six countries

**Verdict: PARTIAL.** fails: lead time (median 28.0 days (need 30))

| | |
|---|---|
| Signals | 6000 in the file, 6000 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 39%: 2352 of 6000 (95% interval 38% to 40%) |
| Baseline 1: same organisations, random days away from the signal's own window | 16% (organisation level; after the signal: 39%; n=6000) |
| Baseline 2: matched organisations without the signal | 0.9% (2749 control organisations) |
| Same organisations, same length of time just before the signal | 36% |
| Lift over random days | 2.39 (95% interval 2.24 to 2.55) |
| Lift over matched organisations | 41.93 (95% interval 32.26 to 54.51) |
| Lead time (signal to tender) | median 28.0 days; middle half 9.0 to 74.0; 49% at least 30 days ahead (n=2352) |
| Real tenders in scope | 189976; caught 5588 (2.9%); missed 184388 |
| Of those in Viran's dataset | 1011 in scope, 39 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 6000 | 32% (1897) | 2.0% (3810 of 189976) | 2.70 |
| balanced | 180 | 6000 | 39% (2352) | 2.9% (5588 of 189976) | 2.39 |
| wide | 365 | 4603 | 48% (2189) | 4.3% (8202 of 189976) | 2.07 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 6000 scoreable signals (need 30)
- PASS **hit rate**: 39%, 95% interval 38% to 40% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.39 (95% interval 2.24 to 2.55) over a baseline of 16%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 41.93 (95% interval 32.26 to 54.51) over a baseline of 0.9%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.5% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 28.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-10-15: before 39% (1657 of 4202), after 39% (695 of 1798)

## Leakage
- Signals with any linked tender: 2945. Tender on or before the signal (and none after): 0. Same procedure as the signal: 29. Share not ahead: 0.5%.
- Hits inside 7 days: 434 (18%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 6000.

## Out of time
- cut 2025-10-15: before 39% (1657 of 4202), after 39% (695 of 1798). Holds.

## Organisations
- 2448 organisations in the signals, 2448 found as buyers in the corpus (2448 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-05-19: Samodzielny Publiczny Szpital Kliniczny im. Prof. A. Grucy CMKP, Result notice, no winner in any lot (no tenders received): Zawarcie umowy ramowej na dostawę implantów ortopedycznych typu custom made. [source](https://ted.europa.eu/en/notice/-/detail/318491-2025)  
  **Predicted** If a result notice of a buyer in Spain, Bulgaria, Poland, Romania, Hungary or Croatia reports no winner in any lot because no tenders were received, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2025-11-15.  
  **Happened** 2025-08-01, 74 days later: Samodzielny Publiczny Szpital Kliniczny im. Prof. A. Grucy CMKP, Zawarcie umowy ramowej na dostawę implantów ortopedycznych typu custom made. [ted:504836-2025](https://ted.europa.eu/en/notice/-/detail/504836-2025)
- **Saw** 2025-07-09: SPITALUL CLINIC JUDETEAN DE URGENTA BRASOV, Result notice, no winner in any lot (no tenders received): Soluții perfuzabile II. [source](https://ted.europa.eu/en/notice/-/detail/445090-2025)  
  **Predicted** If a result notice of a buyer in Spain, Bulgaria, Poland, Romania, Hungary or Croatia reports no winner in any lot because no tenders were received, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2026-01-05.  
  **Happened** 2025-07-18, 9 days later: SPITALUL CLINIC JUDETEAN DE URGENTA BRASOV, Soluții perfuzabile III. [ted:471760-2025](https://ted.europa.eu/en/notice/-/detail/471760-2025)
- **Saw** 2025-11-04: Gerencia de la Fundación Tutelar Canaria para la Acción Social, M.P. (FuCAS), Result notice, no winner in any lot (no tenders received): El objeto del contrato será la realización de los servicios complementarios y auxiliares del CPEE La Casita de la Fundación Tutelar Canaria para La Acción Socia. [source](https://ted.europa.eu/en/notice/-/detail/728168-2025)  
  **Predicted** If a result notice of a buyer in Spain, Bulgaria, Poland, Romania, Hungary or Croatia reports no winner in any lot because no tenders were received, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2026-05-03.  
  **Happened** 2025-12-02, 28 days later: Gerencia de la Fundación Tutelar Canaria para la Acción Social, M.P. (FuCAS), El objeto del contrato será la realización de los servicios complementarios y auxiliares del CPEE La Casita de la Fundación Tutelar Canaria para La Acción Social, M.P.. [ted:799061-2025](https://ted.europa.eu/en/notice/-/detail/799061-2025)
- **Saw** 2025-12-01: TGSS-Dirección provincial de Alicante, Result notice, no winner in any lot (no tenders received): Servicios de gestión global de reparaciones en los inmuebles e instalaciones dependientes de la Dirección Provincial de la TGSS en Alicante.. [source](https://ted.europa.eu/en/notice/-/detail/793713-2025)  
  **Predicted** If a result notice of a buyer in Spain, Bulgaria, Poland, Romania, Hungary or Croatia reports no winner in any lot because no tenders were received, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2026-05-30.  
  **Happened** 2025-12-04, 3 days later: TGSS-Dirección provincial de Alicante, Servicios de gestión global de reparaciones en los inmuebles e instalaciones dependientes de la Dirección Provincial de la TGSS en la provincia de Alicante. [ted:803742-2025](https://ted.europa.eu/en/notice/-/detail/803742-2025)
- **Saw** 2025-12-10: CAMERA DEPUTATILOR, Result notice, no winner in any lot (no tenders received): Servicii de reparare (prin înlocuire) și de întreținere la echipamentele de încălzire centrală din Punctul termic
(5 loturi). [source](https://ted.europa.eu/en/notice/-/detail/817859-2025)  
  **Predicted** If a result notice of a buyer in Spain, Bulgaria, Poland, Romania, Hungary or Croatia reports no winner in any lot because no tenders were received, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2026-06-08.  
  **Happened** 2026-04-15, 126 days later: CAMERA DEPUTATILOR, Servicii de reparare (prin înlocuire) și de întreținere la echipamentele de încălzire centrală din cadrul punctului termic. [ted:256576-2026](https://ted.europa.eu/en/notice/-/detail/256576-2026)

Signals with no tender (false alarms): 2024-01-02 Junta de Gobierno del Ayuntamiento de A Coruña; 2024-12-03 Uniwersytecki Szpital Kliniczny w Poznaniu; 2025-09-22 Gmina Ogrodzieniec.
Tenders with no signal (misses): [ted:824547-2026](https://ted.europa.eu/en/notice/-/detail/824547-2026) 2026-11-27; [ted:824566-2026](https://ted.europa.eu/en/notice/-/detail/824566-2026) 2026-11-27; [ted:824612-2026](https://ted.europa.eu/en/notice/-/detail/824612-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
