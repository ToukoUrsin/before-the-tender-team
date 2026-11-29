# PARTIAL: Some lots of a medical tender get no winner, and the buyer calls again for them

**Idea.** When only some lots of a medical tender fail, the failed lots come back in a later call, months rather than weeks later.
**Rule.** If a medical result notice (CPV 33) reports no winner for some lots while other lots are awarded, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED result notices (eForms), medical equipment and supplies (CPV 33), at least one lot with a winner and at least one without

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.27 (95% interval 1.20 to 1.35) over a baseline of 23%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 6000 in the file, 6000 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 30%: 1787 of 6000 (95% interval 29% to 31%) |
| Baseline 1: same organisations, random days away from the signal's own window | 23% (organisation level; after the signal: 30%; n=6000) |
| Baseline 2: matched organisations without the signal | 0.4% (2750 control organisations) |
| Same organisations, same length of time just before the signal | 33% |
| Lift over random days | 1.27 (95% interval 1.20 to 1.35) |
| Lift over matched organisations | 65.48 (95% interval 44.94 to 95.39) |
| Lead time (signal to tender) | median 40.0 days; middle half 14.0 to 90.0; 58% at least 30 days ahead (n=1787) |
| Real tenders in scope | 157248; caught 5512 (3.5%); missed 151736 |
| Of those in Viran's dataset | 1956 in scope, 42 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 6000 | 23% (1351) | 2.1% (3282 of 157248) | 1.35 |
| balanced | 180 | 6000 | 30% (1787) | 3.5% (5512 of 157248) | 1.27 |
| wide | 365 | 4670 | 41% (1910) | 5.5% (8572 of 157248) | 1.22 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 6000 scoreable signals (need 30)
- PASS **hit rate**: 30%, 95% interval 29% to 31% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.27 (95% interval 1.20 to 1.35) over a baseline of 23%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 65.48 (95% interval 44.94 to 95.39) over a baseline of 0.4%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.2% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 40.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-09-26: before 31% (1307 of 4204), after 27% (480 of 1796)

## Leakage
- Signals with any linked tender: 2484. Tender on or before the signal (and none after): 0. Same procedure as the signal: 10. Share not ahead: 0.2%.
- Hits inside 7 days: 229 (13%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 6000.

## Out of time
- cut 2025-09-26: before 31% (1307 of 4204), after 27% (480 of 1796). Holds.

## Organisations
- 1517 organisations in the signals, 1517 found as buyers in the corpus (1517 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-05-24: УНИВЕРСИТЕТСКА МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ "ЦАРИЦА ЙОАННА-ИСУЛ" ЕАД, Result notice, some lots without a winner (no tenders received): Доставка на медицински изделия за Хемодиализа и Перитонеална диализа за нуждите на УМБАЛ "Царица Йоанна - ИСУЛ" ЕАД. [source](https://ted.europa.eu/en/notice/-/detail/307634-2024)  
  **Predicted** If a medical result notice (CPV 33) reports no winner for some lots while other lots are awarded, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2024-11-20.  
  **Happened** 2024-08-22, 90 days later: УНИВЕРСИТЕТСКА МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ "ЦАРИЦА ЙОАННА-ИСУЛ" ЕАД, Доставка на медицински изделия за Клиника по ортопедия и травматология, подлежащи на частично реимбурсиране от НЗОК. [ted:503410-2024](https://ted.europa.eu/en/notice/-/detail/503410-2024)
- **Saw** 2025-05-19: Uniwersyteckie Centrum Kliniczne Warszawskiego Uniwersytetu Medycznego, Result notice, some lots without a winner (insufficient funds): Dostawa sprzętu medycznego jednorazowego użytku do Magazynu UCK WUM w lokalizacji CSK ul. Banacha 1a oraz SKDJ ul. Lindleya 4. [source](https://ted.europa.eu/en/notice/-/detail/321386-2025)  
  **Predicted** If a medical result notice (CPV 33) reports no winner for some lots while other lots are awarded, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2025-11-15.  
  **Happened** 2025-06-02, 14 days later: Uniwersyteckie Centrum Kliniczne Warszawskiego Uniwersytetu Medycznego, „Dostawa sprzętu medycznego jednorazowego użytku w podziale na 19 części”. [ted:354176-2025](https://ted.europa.eu/en/notice/-/detail/354176-2025)
- **Saw** 2025-08-11: Szpital Wojewódzki w Opolu sp. z o.o., Result notice, some lots without a winner (no tenders received): Zakup wraz z dostawą produktów leczniczych. [source](https://ted.europa.eu/en/notice/-/detail/525694-2025)  
  **Predicted** If a medical result notice (CPV 33) reports no winner for some lots while other lots are awarded, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2026-02-07.  
  **Happened** 2025-12-24, 135 days later: Szpital Wojewódzki w Opolu Sp. z o. o., PNE.D.AS.73.25. [ted:860940-2025](https://ted.europa.eu/en/notice/-/detail/860940-2025)
- **Saw** 2025-09-19: 10 Wojskowy Szpital Kliniczny z Polikliniką Samodzielny Publiczny Zakład Opieki Zdrowotnej, Result notice, some lots without a winner (several reasons): Dostawy sukcesywne sprzętu jednorazowego użytku dla Oddziału Gastrologii i Oddziału Pulmonologii oraz dzierżawa 2 polisomnografów i 4 aparatów CPAP na okres 12 . [source](https://ted.europa.eu/en/notice/-/detail/614729-2025)  
  **Predicted** If a medical result notice (CPV 33) reports no winner for some lots while other lots are awarded, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2026-03-18.  
  **Happened** 2025-09-24, 5 days later: 10 Wojskowy Szpital Kliniczny z Polikliniką Samodzielny Publiczny Zakład Opieki Zdrowotnej, Dostawy sukcesywne sprzętu jednorazowego dla Pracowni Genetyki Klinicznej  i Patologii Molekularnej Zakładu Analityki Lekarskiej na okres 12 miesięcy. [ted:625026-2025](https://ted.europa.eu/en/notice/-/detail/625026-2025)
- **Saw** 2025-12-03: Uniwersytecki Szpital Kliniczny nr 1 im. prof. Tadeusza Sokołowskiego PUM w Szczecinie, Result notice, some lots without a winner (several reasons): Dostawa produktów leczniczych, wyrobu medycznego i leków do programów lekowych dla USK-1 w Szczecinie. [source](https://ted.europa.eu/en/notice/-/detail/802236-2025)  
  **Predicted** If a medical result notice (CPV 33) reports no winner for some lots while other lots are awarded, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2026-06-01.  
  **Happened** 2026-01-12, 40 days later: Uniwersytecki Szpital Kliniczny nr 1 im. prof. Tadeusza Sokołowskiego PUM w Szczecinie, Dostawa produktów leczniczych, leków do chemioterapii oraz programów lekowych dla USK-1 w Szczecinie. [ted:15305-2026](https://ted.europa.eu/en/notice/-/detail/15305-2026)

Signals with no tender (false alarms): 2024-01-03 Samodzielny Publiczny Zespół Opieki Zdrowotnej; 2024-11-19 Samodzielny Publiczny Zakład Opieki Zdrowotnej; 2025-09-10 Groupement Hospitalier de Territoire d'Eure-et-Loir.
Tenders with no signal (misses): [ted:824547-2026](https://ted.europa.eu/en/notice/-/detail/824547-2026) 2026-11-27; [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27; [ted:824573-2026](https://ted.europa.eu/en/notice/-/detail/824573-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
