# DEAD: A contract is extended until the new tender is completed (complete list)

**Idea.** A modification notice that stretches a running contract until the new procurement is finished says the new call is coming or is being repeated.
**Rule.** If a contract modification notice extends a contract until a new tender, expect a new call from the same buyer for the same object within 365 days. The same object = the call's title, lots or description contain the two most distinctive words of the old contract's title, and it shares the CPV division.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED (Tenders Electronic Daily), all contract modification notices and direct-award notices 2023-01-02..2026-11-27 from the bulk packages, full-text classified in 24 languages

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.98, interval 0.86 to 1.12, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 3131 in the file, 712 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 38%: 270 of 712 (95% interval 34% to 42%) |
| Baseline 1: same organisations, random days away from the signal's own window | 39% (organisation level; after the signal: 38%; n=712) |
| Baseline 2: matched organisations without the signal | 6.7% (3495 control organisations) |
| Same organisations, same length of time just before the signal | 47% |
| Lift over random days | 0.98 (95% interval 0.86 to 1.12) |
| Lift over matched organisations | 5.60 (95% interval 4.20 to 7.47) |
| Lead time (signal to tender) | median 83.5 days; middle half 29.2 to 198.8; 75% at least 30 days ahead (n=270) |
| Real tenders in scope | 180126; caught 1261 (0.7%); missed 178865 |
| Of those in Viran's dataset | 1288 in scope, 18 caught |

## What to tune: how explicit the notice is about the new tender
Fewer false alarms: keep only the strictest source. Fewer misses: add the looser sources.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | ["until-wording, call already out"] | 328 | 52% (171) | 0.6% (1027 of 180126) | 0.89 |
| balanced | ["until-wording, call already out", "until-wording, no call yet"] | 712 | 38% (270) | 0.7% (1261 of 180126) | 0.98 |
| wide | ["until-wording, call already out", "until-wording, no call yet", "new tender only mentioned"] | 2166 | 28% (606) | 1.5% (2660 of 180126) | 0.91 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 712 scoreable signals (need 30)
- PASS **hit rate**: 38%, 95% interval 34% to 42% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.98 (95% interval 0.86 to 1.12) over a baseline of 39%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 5.60 (95% interval 4.20 to 7.47) over a baseline of 6.7%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.2% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 83.5 days (need 30)
- PASS **holds after the cut date**: cut 2025-02-20: before 36% (179 of 498), after 43% (91 of 214)

## Leakage
- Signals with any linked tender: 805. Tender on or before the signal (and none after): 0. Same procedure as the signal: 3. Share not ahead: 0.2%.
- Hits inside 7 days: 16 (5.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 3131.

## Out of time
- cut 2025-02-20: before 36% (179 of 498), after 43% (91 of 214). Holds.

## Organisations
- 1351 organisations in the signals, 1351 found as buyers in the corpus (447 exact name, 0 by name inside name, 0 by key words, 904 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-02-08: Софийска вода АД, Contract extended until the new tender ("до сключване на нов договор"): Доставка на течен хлор (82294-2023). [source](https://ted.europa.eu/en/notice/-/detail/82294-2023)  
  **Predicted** If a contract modification notice extends a contract until a new tender, expect a new call from the same buyer for the same object within 365 days. The same object = the call's title, lots or description contain the two most distinctive words of the old contract's title, and it shares the CPV division. Window closes 2024-02-08.  
  **Happened** 2023-02-20, 12 days later: СОФИЙСКА ВОДА АД, Доставка на течен хлор. [ted:107371-2023](https://ted.europa.eu/en/notice/-/detail/107371-2023)
- **Saw** 2024-12-04: ВОДОСНАБДЯВАНЕ И КАНАЛИЗАЦИЯ - ВАРНА ООД, Contract extended until the new tender ("до сключване на нов договор"): Възстановяване на елементи на техническата инфраструктура,разрушени в следствие на ремонти,рехабилитация,реконструкция,благоустрояване и строителство на ВиК про (738779-2024). [source](https://ted.europa.eu/en/notice/-/detail/738779-2024)  
  **Predicted** If a contract modification notice extends a contract until a new tender, expect a new call from the same buyer for the same object within 365 days. The same object = the call's title, lots or description contain the two most distinctive words of the old contract's title, and it shares the CPV division. Window closes 2025-12-04.  
  **Happened** 2025-02-25, 83 days later: ВОДОСНАБДЯВАНЕ И КАНАЛИЗАЦИЯ - ВАРНА ООД, Възстановяване на елементи на техническата инфраструктура, разрушени в следствие на ремонти, рехабилитация, реконструкция, благоустрояване и строителство на ВиК проводи, мрежи, съоръжения и устройства. [ted:124635-2025](https://ted.europa.eu/en/notice/-/detail/124635-2025)
- **Saw** 2025-02-12: МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ - АЙТОС ЕООД, Contract extended until the new tender ("до сключване на нов договор"): „Доставка на лекарствени продукти, включени в приложение № 2 на Позитивния лекарствен списък за нуждите на „МБАЛ– Айтос” ЕООД” (95984-2025). [source](https://ted.europa.eu/en/notice/-/detail/95984-2025)  
  **Predicted** If a contract modification notice extends a contract until a new tender, expect a new call from the same buyer for the same object within 365 days. The same object = the call's title, lots or description contain the two most distinctive words of the old contract's title, and it shares the CPV division. Window closes 2026-02-12.  
  **Happened** 2025-12-15, 306 days later: МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ - АЙТОС ЕООД, Доставка на лекарствени продукти за нуждите на „МБАЛ– Айтос” ЕООД. [ted:832211-2025](https://ted.europa.eu/en/notice/-/detail/832211-2025)
- **Saw** 2025-03-05: УНИВЕРСИТЕТСКА МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ - Д-Р ГЕОРГИ СТРАНСКИ ЕАД, Contract extended until the new tender ("до сключване на нов договор"): ДОСТАВКА НА ЛЕКАРСТВЕНИ ПРОДУКТИ ЗА ЛЕЧЕНИЕ НА ОНКОЛОГИЧНИ И ХЕМАТОЛОГИЧНИ ЗАБОЛЯВАНИЯ ЗА НУЖДИТЕ НА „УМБАЛ Д-Р ГЕОРГИ СТРАНСКИ” ЕАД – ГР. ПЛЕВЕН (145359-2025). [source](https://ted.europa.eu/en/notice/-/detail/145359-2025)  
  **Predicted** If a contract modification notice extends a contract until a new tender, expect a new call from the same buyer for the same object within 365 days. The same object = the call's title, lots or description contain the two most distinctive words of the old contract's title, and it shares the CPV division. Window closes 2026-03-05.  
  **Happened** 2025-04-03, 29 days later: УНИВЕРСИТЕТСКА МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ - Д-Р ГЕОРГИ СТРАНСКИ ЕАД, „Доставка на лекарствени продукти за лечение на онкологични и хематологични заболявания и фактори за кръвосъсирване за нуждите на УМБАЛ „Д-р Георги Странски” ЕАД - Плевен”. [ted:216830-2025](https://ted.europa.eu/en/notice/-/detail/216830-2025)
- **Saw** 2025-05-06: ВОДОСНАБДЯВАНЕ И КАНАЛИЗАЦИЯ ЕООД, Contract extended until the new tender ("до сключване на нов договор"): Избор на изпълнител за строително –монтажни работи (289978-2025). [source](https://ted.europa.eu/en/notice/-/detail/289978-2025)  
  **Predicted** If a contract modification notice extends a contract until a new tender, expect a new call from the same buyer for the same object within 365 days. The same object = the call's title, lots or description contain the two most distinctive words of the old contract's title, and it shares the CPV division. Window closes 2026-05-06.  
  **Happened** 2025-11-20, 198 days later: ВОДОСНАБДЯВАНЕ И КАНАЛИЗАЦИЯ ЕООД, ИЗБОР НА ИЗПЪЛНИТЕЛ ЗА ИЗПЪЛНЕНИЕ НА СМР ЗА ОБЕКТ: „РЕКОНСТРУКЦИЯ И ДОИЗГРАЖДАНЕ НА ВОДОПРОВОДНА И КАНАЛИЗАЦИОННА МРЕЖА В III-ти РАЙОН НА ГР. КОСТИНБРОД, ОБЩ. КОСТИНБРОД. [ted:770748-2025](https://ted.europa.eu/en/notice/-/detail/770748-2025)

Signals with no tender (false alarms): 2023-01-06 МИНИСТЕРСТВО НА КУЛТУРАТА (8411-2023); 2023-12-08 Министерство на вътрешните работи (745172-2023); 2024-12-31 ΔΗΜΟΣ ΦΥΛΗΣ (800139-2024).
Tenders with no signal (misses): [ted:824553-2026](https://ted.europa.eu/en/notice/-/detail/824553-2026) 2026-11-27; [ted:824558-2026](https://ted.europa.eu/en/notice/-/detail/824558-2026) 2026-11-27; [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
