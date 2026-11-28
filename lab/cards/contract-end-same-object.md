# PARTIAL: Contract end date, and the same object comes back

**Idea.** An award notice says when the contract ends. The buyer has to re-tender before that date, unless the contract can be renewed.
**Rule.** If an award notice states the contract's end date, expect the same buyer's new call in the same CPV group (first 4 digits) with the same title start between 12 months before and 3 months after that date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED award notices (eForms): contract start, duration or end date, and maximum number of renewals (fields BT-536, BT-36, BT-537, BT-58)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.33 (95% interval 1.17 to 1.51) over a baseline of 27%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 3000 in the file, 1052 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 36%: 383 of 1052 (95% interval 34% to 39%) |
| Baseline 1: same organisations, random days away from the signal's own window | 27% (organisation level; after the signal: 36%; n=1052) |
| Baseline 2: matched organisations without the signal | 1.2% (5592 control organisations) |
| Same organisations, same length of time just before the signal | 32% |
| Lift over random days | 1.33 (95% interval 1.17 to 1.51) |
| Lift over matched organisations | 27.99 (95% interval 16.44 to 47.66) |
| Lead time (signal to tender) | median 229.0 days; middle half 90.0 to 299.5; 86% at least 30 days ahead (n=383) |
| Real tenders in scope | 286637; caught 2222 (0.8%); missed 284415 |
| Of those in Viran's dataset | 2311 in scope, 6 caught |

## What to tune: which contracts count: only those that state no renewal, or also those that say nothing, or also those with option periods
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["no renewal"] | 504 | 37% (184) | 0.4% (1045 of 286637) | 1.39 |
| balanced | ["no renewal", "not stated"] | 1052 | 36% (383) | 0.8% (2222 of 286637) | 1.33 |
| wide | ["no renewal", "not stated", "renewals allowed"] | 1526 | 28% (425) | 0.9% (2452 of 286637) | 1.29 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1052 scoreable signals (need 30)
- PASS **hit rate**: 36%, 95% interval 34% to 39% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.33 (95% interval 1.17 to 1.51) over a baseline of 27%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 27.99 (95% interval 16.44 to 47.66) over a baseline of 1.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.6% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 229.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-05-08: before 38% (277 of 737), after 34% (106 of 315)

## Leakage
- Signals with any linked tender: 988. Tender on or before the signal (and none after): 295. Same procedure as the signal: 8. Share not ahead: 0.6%.
- Hits inside 7 days: 14 (3.7%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 3000.

## Out of time
- cut 2025-05-08: before 38% (277 of 737), after 34% (106 of 315). Holds.

## Organisations
- 2196 organisations in the signals, 2196 found as buyers in the corpus (2196 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-05-24: УНИВЕРСИТЕТСКА МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ "ЦАРИЦА ЙОАННА-ИСУЛ" ЕАД, Award notice: Доставка на медицински изделия за Хемодиализа и Перитонеална диализа за нуждите на УМБАЛ "Царица Йоанна - ИСУЛ" ЕАД. Term 24 months, ends 2026-05-21; no renewal.. [source](https://ted.europa.eu/en/notice/-/detail/307634-2024)  
  **Predicted** If an award notice states the contract's end date, expect the same buyer's new call in the same CPV group (first 4 digits) with the same title start between 12 months before and 3 months after that date. Window closes 2026-08-19.  
  **Happened** 2025-08-21, 454 days later: УНИВЕРСИТЕТСКА МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ "ЦАРИЦА ЙОАННА-ИСУЛ" ЕАД, Доставка на медицински изделия за Клиника по ортопедия и травматология в УМБАЛ "Царица Йоанна-ИСУЛ" ЕАД, подлежащи на частично реимбурсиране от НЗОК - 1-ва част. [ted:547475-2025](https://ted.europa.eu/en/notice/-/detail/547475-2025)
- **Saw** 2024-08-09: Samodzielny Publiczny Zespół Opieki Zdrowotnej w Hrubieszowie, Award notice: DOSTAWA IMPLANTÓW I WYROBÓW ORTOPEDYCZNYCH. Term 12 months, ends 2025-07-12; not stated.. [source](https://ted.europa.eu/en/notice/-/detail/479998-2024)  
  **Predicted** If an award notice states the contract's end date, expect the same buyer's new call in the same CPV group (first 4 digits) with the same title start between 12 months before and 3 months after that date. Window closes 2025-10-10.  
  **Happened** 2025-03-26, 229 days later: Samodzielny Publiczny Zespół Opieki Zdrowotnej w Hrubieszowie, Dostawy implantów i wyrobów ortopedycznych. [ted:195204-2025](https://ted.europa.eu/en/notice/-/detail/195204-2025)
- **Saw** 2024-10-17: Zentralstelle der Forstverwaltung, Award notice: Aviotechnische Bodenschutzkalkung mit Hubschrauber in Rheinland- Pfalz 2024, Vergabe-Nr.: BK -02-ZdF-2024. Term 6 months, ends 2025-03-21; not stated.. [source](https://ted.europa.eu/en/notice/-/detail/627948-2024)  
  **Predicted** If an award notice states the contract's end date, expect the same buyer's new call in the same CPV group (first 4 digits) with the same title start between 12 months before and 3 months after that date. Window closes 2025-06-19.  
  **Happened** 2024-11-06, 20 days later: Zentralstelle der Forstverwaltung, Aviotechnische Bodenschutzkalkung in Rheinland-Pfalz Winter 2025. [ted:675880-2024](https://ted.europa.eu/en/notice/-/detail/675880-2024)
- **Saw** 2025-01-17: Gmina Puławy, Award notice: Odbiór i zagospodarowanie odpadów komunalnych z terenu Gminy Puławy. Term 12 months, ends 2025-12-31; not stated.. [source](https://ted.europa.eu/en/notice/-/detail/32919-2025)  
  **Predicted** If an award notice states the contract's end date, expect the same buyer's new call in the same CPV group (first 4 digits) with the same title start between 12 months before and 3 months after that date. Window closes 2026-03-31.  
  **Happened** 2025-11-11, 298 days later: Gmina Puławy, Odbiór i zagospodarowanie odpadów komunalnych z terenu Gminy Puławy. [ted:746882-2025](https://ted.europa.eu/en/notice/-/detail/746882-2025)
- **Saw** 2025-05-28: МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ ПО НЕВРОЛОГИЯ И ПСИХИАТРИЯ "СВ.НАУМ" ЕАД, Award notice: Доставка на лекарствени продукти за нуждите на МБАЛНП "Свети Наум" ЕАД, гр. София. Term 12 months, ends 2026-05-12; not stated.. [source](https://ted.europa.eu/en/notice/-/detail/345150-2025)  
  **Predicted** If an award notice states the contract's end date, expect the same buyer's new call in the same CPV group (first 4 digits) with the same title start between 12 months before and 3 months after that date. Window closes 2026-08-10.  
  **Happened** 2025-08-25, 89 days later: МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ ПО НЕВРОЛОГИЯ И ПСИХИАТРИЯ "СВ.НАУМ" ЕАД, Доставка на лекарствени продукти за нуждите на МБАЛНП „Свети Наум” ЕАД, гр. София. [ted:552670-2025](https://ted.europa.eu/en/notice/-/detail/552670-2025)

Signals with no tender (false alarms): 2023-08-09 sihtasutus Tartu Ülikooli Kliinikum; 2024-09-20 1 Wojskowy Szpital Kliniczny z Polikliniką SPZOZ w Lublinie; 2025-04-29 PARCHETUL DE PE LANGA INALTA CURTE DE CASATIE SI JUSTITIE.
Tenders with no signal (misses): [ted:824547-2026](https://ted.europa.eu/en/notice/-/detail/824547-2026) 2026-11-27; [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27; [ted:824591-2026](https://ted.europa.eu/en/notice/-/detail/824591-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
