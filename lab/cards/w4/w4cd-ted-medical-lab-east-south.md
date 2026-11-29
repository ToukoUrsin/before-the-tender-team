# PARTIAL: A medical or laboratory tender ends with no winner in central, eastern Europe or Spain

**Idea.** Hospitals and laboratories in central and eastern Europe and Spain re-run a failed equipment or supplies tender often, and not at once.
**Rule.** If a medical or laboratory result notice (CPV 33, 38) of a buyer in one of twelve central, eastern European countries or Spain reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED result notices (eForms), medical (CPV 33) and laboratory (CPV 38), twelve countries, no lot got a winner

**Verdict: PARTIAL.** fails: lead time (median 22.0 days (need 30))

| | |
|---|---|
| Signals | 6000 in the file, 6000 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 43%: 2607 of 6000 (95% interval 42% to 45%) |
| Baseline 1: same organisations, random days away from the signal's own window | 18% (organisation level; after the signal: 43%; n=6000) |
| Baseline 2: matched organisations without the signal | 0.9% (2608 control organisations) |
| Same organisations, same length of time just before the signal | 36% |
| Lift over random days | 2.39 (95% interval 2.25 to 2.54) |
| Lift over matched organisations | 48.38 (95% interval 37.03 to 63.20) |
| Lead time (signal to tender) | median 22.0 days; middle half 8.0 to 65.0; 45% at least 30 days ahead (n=2607) |
| Real tenders in scope | 163586; caught 5838 (3.6%); missed 157748 |
| Of those in Viran's dataset | 1585 in scope, 46 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 6000 | 37% (2196) | 2.6% (4186 of 163586) | 2.84 |
| balanced | 180 | 6000 | 43% (2607) | 3.6% (5838 of 163586) | 2.39 |
| wide | 365 | 4653 | 50% (2339) | 4.8% (7900 of 163586) | 1.95 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 6000 scoreable signals (need 30)
- PASS **hit rate**: 43%, 95% interval 42% to 45% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 2.39 (95% interval 2.25 to 2.54) over a baseline of 18%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 48.38 (95% interval 37.03 to 63.20) over a baseline of 0.9%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.6% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 22.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-10-01: before 44% (1829 of 4204), after 43% (778 of 1796)

## Leakage
- Signals with any linked tender: 3092. Tender on or before the signal (and none after): 0. Same procedure as the signal: 25. Share not ahead: 0.6%.
- Hits inside 7 days: 535 (20%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 6000.

## Out of time
- cut 2025-10-01: before 44% (1829 of 4204), after 43% (778 of 1796). Holds.

## Organisations
- 1423 organisations in the signals, 1423 found as buyers in the corpus (1423 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-12-09: Fakultní nemocnice Hradec Králové, Result notice, no winner in any lot (review body decision): Výpůjčka biochemické linky, včetně dodávky spotřebního materiálu a servisního zabezpečení. [source](https://ted.europa.eu/en/notice/-/detail/749512-2024)  
  **Predicted** If a medical or laboratory result notice (CPV 33, 38) of a buyer in one of twelve central, eastern European countries or Spain reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2025-06-07.  
  **Happened** 2025-02-12, 65 days later: Fakultní nemocnice Hradec Králové, Výpůjčka biochemické linky, včetně dodávky spotřebního materiálu a servisního zabezpečení. [ted:96296-2025](https://ted.europa.eu/en/notice/-/detail/96296-2025)
- **Saw** 2024-12-10: Uniwersytecki Szpital Kliniczny im. Fryderyka Chopina w Rzeszowie, Result notice, no winner in any lot (no tenders received): Zakup i sukcesywna dostawa leków onkologicznych oraz różnych.. [source](https://ted.europa.eu/en/notice/-/detail/754343-2024)  
  **Predicted** If a medical or laboratory result notice (CPV 33, 38) of a buyer in one of twelve central, eastern European countries or Spain reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2025-06-08.  
  **Happened** 2024-12-18, 8 days later: Uniwersytecki Szpital Kliniczny im. Fryderyka Chopina w Rzeszowie, Zakup i sukcesywna dostawa leków onkologicznych oraz leków różnych.. [ted:773952-2024](https://ted.europa.eu/en/notice/-/detail/773952-2024)
- **Saw** 2025-06-11: Szpital Powiatu Bytowskiego Sp. z o.o., Result notice, no winner in any lot (no tenders received): Dostawa produktów leczniczych - umowa ramowa ZP13/A/7/2025. [source](https://ted.europa.eu/en/notice/-/detail/375063-2025)  
  **Predicted** If a medical or laboratory result notice (CPV 33, 38) of a buyer in one of twelve central, eastern European countries or Spain reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2025-12-08.  
  **Happened** 2025-10-02, 113 days later: Szpital Powiatu Bytowskiego Sp. z o.o., Dostawa produktów leczniczych - umowa ramowa ZP29/A/15/2025. [ted:646545-2025](https://ted.europa.eu/en/notice/-/detail/646545-2025)
- **Saw** 2026-03-09: ВТОРА МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ-СОФИЯ ЕАД, Result notice, no winner in any lot (no tenders received): Доставка на лекарства за нуждите на „Втора МБАЛ - София“ ЕАД, по обособени позиции. [source](https://ted.europa.eu/en/notice/-/detail/163126-2026)  
  **Predicted** If a medical or laboratory result notice (CPV 33, 38) of a buyer in one of twelve central, eastern European countries or Spain reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2026-09-05.  
  **Happened** 2026-03-31, 22 days later: ВТОРА МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ-СОФИЯ ЕАД, Доставка на лекарства за нуждите на „ВТОРА МБАЛ - СОФИЯ“ ЕАД, по обособени позиции – част 1. [ted:220742-2026](https://ted.europa.eu/en/notice/-/detail/220742-2026)
- **Saw** 2026-05-13: Valsts sabiedrība ar ierobežotu atbildību "Nacionālais rehabilitācijas centrs "Vaivari"", Result notice, no winner in any lot (review body decision): Tehnisko palīglīdzekļu – gultas galdu, spilvenu un pielāgotu virtuves dēlīšu piegāde. [source](https://ted.europa.eu/en/notice/-/detail/328801-2026)  
  **Predicted** If a medical or laboratory result notice (CPV 33, 38) of a buyer in one of twelve central, eastern European countries or Spain reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2026-11-09.  
  **Happened** 2026-05-15, 2 days later: Valsts sabiedrība ar ierobežotu atbildību "Nacionālais rehabilitācijas centrs "Vaivari"", Tehnisko palīglīdzekļu – gultas galdu, spilvenu un pielāgotu virtuves dēlīšu piegāde. [ted:334262-2026](https://ted.europa.eu/en/notice/-/detail/334262-2026)

Signals with no tender (false alarms): 2024-01-03 sihtasutus Põhja-Eesti Regionaalhaigla; 2024-11-29 Uniwersyteckie Centrum Kliniczne; 2025-09-10 Wojewódzki Szpital Specjalistyczny im. Św. Rafała w Czerwonej Górze.
Tenders with no signal (misses): [ted:824547-2026](https://ted.europa.eu/en/notice/-/detail/824547-2026) 2026-11-27; [ted:824549-2026](https://ted.europa.eu/en/notice/-/detail/824549-2026) 2026-11-27; [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
