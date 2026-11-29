# PARTIAL: Nobody bid, in a country where buyers then negotiate directly (Poland, Bulgaria, Latvia, Estonia, Slovenia, Germany, Austria)

**Idea.** In seven countries a no-bid tender is followed by a direct award for the same thing clearly more often than elsewhere.
**Rule.** If a result notice of a buyer in Poland, Bulgaria, Latvia, Estonia, Slovenia, Germany or Austria reports no winner in any lot because no tenders were received, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED result notices (eForms) with no winner; tender side: TED award notices without a call (reason: no tenders received; seven countries)

**Verdict: PARTIAL.** fails: hit rate (7.1%, 95% interval 6.5% to 7.7% (lower end must reach 10%))

| | |
|---|---|
| Signals | 6000 in the file, 6000 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 7.1%: 424 of 6000 (95% interval 6.5% to 7.7%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0.5% (organisation level; after the signal: 7.1%; n=6000) |
| Baseline 2: matched organisations without the signal | 0.0% (1164 control organisations) |
| Same organisations, same length of time just before the signal | 1.4% |
| Lift over random days | 14.13 (95% interval 9.78 to 20.43) |
| Lift over matched organisations | 184.57 (95% interval 50.53 to 674.11) |
| Lead time (signal to tender) | median 56.0 days; middle half 27.0 to 96.0; 72% at least 30 days ahead (n=424) |
| Real tenders in scope | 23018; caught 588 (2.5%); missed 22430 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the award without a call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 6000 | 5.1% (307) | 1.8% (425 of 23018) | 14.64 |
| balanced | 180 | 6000 | 7.1% (424) | 2.5% (588 of 23018) | 14.13 |
| wide | 365 | 4794 | 7.8% (376) | 3.0% (686 of 23018) | 10.07 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 6000 scoreable signals (need 30)
- FAIL **hit rate**: 7.1%, 95% interval 6.5% to 7.7% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 14.13 (95% interval 9.78 to 20.43) over a baseline of 0.5%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 184.57 (95% interval 50.53 to 674.11) over a baseline of 0.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 2.5% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 56.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-09-19: before 6.8% (287 of 4217), after 7.7% (137 of 1783)

## Leakage
- Signals with any linked tender: 510. Tender on or before the signal (and none after): 0. Same procedure as the signal: 17. Share not ahead: 2.5%.
- Hits inside 7 days: 24 (5.7%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 6000.

## Out of time
- cut 2025-09-19: before 6.8% (287 of 4217), after 7.7% (137 of 1783). Holds.

## Organisations
- 2537 organisations in the signals, 2537 found as buyers in the corpus (2537 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-02-13: БЪЛГАРСКИ СТРЕЛКОВИ СЪЮЗ Сдружение, Result notice, no winner in any lot (no tenders received): „Доставка и инсталация на електронни мишени за 10 метрова и 50 метрова стрелба за нуждите на Български стрелкови съюз“. [source](https://ted.europa.eu/en/notice/-/detail/91197-2024)  
  **Predicted** If a result notice of a buyer in Poland, Bulgaria, Latvia, Estonia, Slovenia, Germany or Austria reports no winner in any lot because no tenders were received, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days. Window closes 2024-08-11.  
  **Happened** 2024-03-11, 27 days later: БЪЛГАРСКИ СТРЕЛКОВИ СЪЮЗ Сдружение, „Доставка и инсталация на електронни мишени за 10 метрова и 50 метрова стрелба за нуждите на Български стрелкови съюз“. [tednc:147502-2024](https://ted.europa.eu/en/notice/-/detail/147502-2024)
- **Saw** 2024-05-17: Magistrat der Universitätsstadt Gießen - Hochbauamt -, Result notice, no winner in any lot (no tenders received): Neukonzeption Oberhessisches Museum Gießen, Kirchenplatz 6, 35390 Gießen. [source](https://ted.europa.eu/en/notice/-/detail/292500-2024)  
  **Predicted** If a result notice of a buyer in Poland, Bulgaria, Latvia, Estonia, Slovenia, Germany or Austria reports no winner in any lot because no tenders were received, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days. Window closes 2024-11-13.  
  **Happened** 2024-08-21, 96 days later: Magistrat der Universitätsstadt Gießen - Hochbauamt -, Neukonzeption Oberhessisches Museum Gießen, Kirchenplatz 6, 35390 Gießen; Erweiterte Rohbauarbeiten. [tednc:502786-2024](https://ted.europa.eu/en/notice/-/detail/502786-2024)
- **Saw** 2024-08-28: 28 Wojskowy Oddział Gospodarczy, Result notice, no winner in any lot (no tenders received): Usługa polegająca na wykonaniu przeglądu technicznego, konserwacji, usuwanie awarii i dokonanie napraw instalacji i urządzeń gazowych znajdujących się na terena. [source](https://ted.europa.eu/en/notice/-/detail/516754-2024)  
  **Predicted** If a result notice of a buyer in Poland, Bulgaria, Latvia, Estonia, Slovenia, Germany or Austria reports no winner in any lot because no tenders were received, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days. Window closes 2025-02-24.  
  **Happened** 2024-09-09, 12 days later: 28 WOJSKOWY ODDZIAŁ GOSPODARCZY, Usługa polegająca na wykonaniu przeglądu technicznego, konserwacji, usuwanie awarii i dokonanie napraw instalacji i urządzeń gazowych znajdujących się na terenach kompleksów wojskowych będących na zaopatrzeniu 28 Wojskowego Oddziału Gospodarczego w latach 2024-2025. [tednc:538513-2024](https://ted.europa.eu/en/notice/-/detail/538513-2024)
- **Saw** 2025-01-15: ОБЩИНА ДОЛНА МИТРОПОЛИЯ, Result notice, no winner in any lot (no tenders received): „Упражняване на строителен надзор по време на изпълнение на СМР по две обособени позиции“. [source](https://ted.europa.eu/en/notice/-/detail/27104-2025)  
  **Predicted** If a result notice of a buyer in Poland, Bulgaria, Latvia, Estonia, Slovenia, Germany or Austria reports no winner in any lot because no tenders were received, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days. Window closes 2025-07-14.  
  **Happened** 2025-03-12, 56 days later: ОБЩИНА ДОЛНА МИТРОПОЛИЯ, „Упражняване на строителен надзор по време на изпълнение на СМР по две обособени позиции“. [tednc:159965-2025](https://ted.europa.eu/en/notice/-/detail/159965-2025)
- **Saw** 2025-04-11: DB InfraGO AG – Geschäftsbereich Fahrweg (Bukr 16), Result notice, no winner in any lot (no tenders received): Allianz Siemensbahn - Vergabepaket 4 (Gleichrichterunterwerke). [source](https://ted.europa.eu/en/notice/-/detail/237580-2025)  
  **Predicted** If a result notice of a buyer in Poland, Bulgaria, Latvia, Estonia, Slovenia, Germany or Austria reports no winner in any lot because no tenders were received, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days. Window closes 2025-10-08.  
  **Happened** 2025-08-21, 132 days later: DB InfraGO AG – Geschäftsbereich Fahrweg (Bukr 16), Allianz Siemensbahn - Vergabepaket 4 (Gleichrichterunterwerke). [tednc:547251-2025](https://ted.europa.eu/en/notice/-/detail/547251-2025)

Signals with no tender (false alarms): 2024-01-02 Bundesagentur für Arbeit (BA), vertreten durch den Vorstand, hier vertreten durch den Leiter des Geschäftsbereiches Einkauf im BA-Service-Haus; 2024-11-14 Messe Berlin GmbH; 2025-08-25 Stadt Coburg - Beschaffungsamt.
Tenders with no signal (misses): [tednc:824707-2026](https://ted.europa.eu/en/notice/-/detail/824707-2026) 2026-11-27; [tednc:824739-2026](https://ted.europa.eu/en/notice/-/detail/824739-2026) 2026-11-27; [tednc:824779-2026](https://ted.europa.eu/en/notice/-/detail/824779-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/w4fd-nocall-awards.jsonl (177178 tenders). Thresholds: lab/bench.py, top of file.
