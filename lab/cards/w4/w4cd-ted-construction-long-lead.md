# PARTIAL: A construction tender (works, materials or machinery) ends with no winner in a country where the re-run takes a month or more

**Idea.** Construction buyers in Romania, Czechia, Bulgaria, Hungary, Spain, Croatia, Slovenia and Estonia need a new approval before calling again, so the gap is longer than in Germany or Poland.
**Rule.** If a construction result notice (CPV 45, 44, 43) of a buyer in Romania, Czechia, Bulgaria, Hungary, Spain, Croatia, Slovenia or Estonia reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED result notices (eForms), construction works (CPV 45) and construction materials or machinery (CPV 44, 43), eight countries, no lot got a winner

**Verdict: PARTIAL.** fails: lead time (median 27.0 days (need 30))

| | |
|---|---|
| Signals | 2230 in the file, 2230 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 36%: 814 of 2230 (95% interval 35% to 39%) |
| Baseline 1: same organisations, random days away from the signal's own window | 7.5% (organisation level; after the signal: 36%; n=2230) |
| Baseline 2: matched organisations without the signal | 0.1% (2100 control organisations) |
| Same organisations, same length of time just before the signal | 23% |
| Lift over random days | 4.83 (95% interval 4.14 to 5.64) |
| Lift over matched organisations | 354.13 (95% interval 97.20 to 1290.19) |
| Lead time (signal to tender) | median 27.0 days; middle half 10.0 to 69.8; 47% at least 30 days ahead (n=814) |
| Real tenders in scope | 83454; caught 1606 (1.9%); missed 81848 |
| Of those in Viran's dataset | 679 in scope, 9 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 2230 | 30% (658) | 1.4% (1161 of 83454) | 5.96 |
| balanced | 180 | 2230 | 36% (814) | 1.9% (1606 of 83454) | 4.83 |
| wide | 365 | 1792 | 41% (735) | 2.4% (2022 of 83454) | 3.31 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2230 scoreable signals (need 30)
- PASS **hit rate**: 36%, 95% interval 35% to 39% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 4.83 (95% interval 4.14 to 5.64) over a baseline of 7.5%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 354.13 (95% interval 97.20 to 1290.19) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.7% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 27.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-09-10: before 36% (560 of 1561), after 38% (254 of 669)

## Leakage
- Signals with any linked tender: 951. Tender on or before the signal (and none after): 0. Same procedure as the signal: 12. Share not ahead: 0.7%.
- Hits inside 7 days: 129 (16%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 2230.

## Out of time
- cut 2025-09-10: before 36% (560 of 1561), after 38% (254 of 669). Holds.

## Organisations
- 1001 organisations in the signals, 1001 found as buyers in the corpus (1001 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-08-19: ОБЩИНА ХАРМАНЛИ, Result notice, no winner in any lot (no tenders received): „ИЗПЪЛНЕНИЕ НА ИНЖЕНЕРИНГ (ПРОЕКТИРАНЕ, СТРОИТЕЛСТВО И АВТОРСКИ НАДЗОР) ЗА ВЪВЕЖДАНЕ НА МЕРКИ ЗА ЕЕ В АДМИНИСТРАТИВНА СГРАДА НА ОБЩИНА ХАРМАНЛИ, НАХОДЯЩА СЕ НА . [source](https://ted.europa.eu/en/notice/-/detail/497040-2024)  
  **Predicted** If a construction result notice (CPV 45, 44, 43) of a buyer in Romania, Czechia, Bulgaria, Hungary, Spain, Croatia, Slovenia or Estonia reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2025-02-15.  
  **Happened** 2024-08-29, 10 days later: ОБЩИНА ХАРМАНЛИ, „ИЗПЪЛНЕНИЕ НА ИНЖЕНЕРИНГ (ПРОЕКТИРАНЕ, СТРОИТЕЛСТВО И АВТОРСКИ НАДЗОР) ЗА ВЪВЕЖДАНЕ НА МЕРКИ ЗА ЕЕ В АДМИНИСТРАТИВНА СГРАДА НА ОБЩИНА ХАРМАНЛИ, НАХОДЯЩА СЕ НА ПЛ. ,,ВЪЗРАЖДАНЕ" 1, С ИДЕНТИФИКАТОР 77181.11.120.2“. [ted:519520-2024](https://ted.europa.eu/en/notice/-/detail/519520-2024)
- **Saw** 2025-01-20: Електроразпределителни мрежи Запад ЕАД, Result notice, no winner in any lot (other reason): „Строително-монтажни работи за реконструкция и новo изграждане на въздушни електропроводни линии средно напрежение (СрН) и други съоръжения СрН и ниско напрежен. [source](https://ted.europa.eu/en/notice/-/detail/36417-2025)  
  **Predicted** If a construction result notice (CPV 45, 44, 43) of a buyer in Romania, Czechia, Bulgaria, Hungary, Spain, Croatia, Slovenia or Estonia reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2025-07-19.  
  **Happened** 2025-05-21, 121 days later: Електроразпределителни мрежи Запад ЕАД, Строително-монтажни работи за реконструкция и новo изграждане на въздушни електропроводни линии средно напрежение, ниско напрежение и други съоръжения 20 kV и 0,4 kV на територията на региони: Благоевград, Перник, Кюстендил, Плевен, Монтана, Видин, Ботевград и Пирдоп, реф. № РРС 25-046. [ted:328935-2025](https://ted.europa.eu/en/notice/-/detail/328935-2025)
- **Saw** 2025-04-17: DISTRIBUTIE ENERGIE OLTENIA S.A., Result notice, no winner in any lot (technical or procedural error): Pr DDE, As Built si ex lucrarii de investitii: Creșterea eficienței energetice și a calității energiei furnizate clientilor, prin modernizarea transformatoarelo. [source](https://ted.europa.eu/en/notice/-/detail/252522-2025)  
  **Predicted** If a construction result notice (CPV 45, 44, 43) of a buyer in Romania, Czechia, Bulgaria, Hungary, Spain, Croatia, Slovenia or Estonia reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2025-10-14.  
  **Happened** 2025-05-14, 27 days later: DISTRIBUTIE ENERGIE OLTENIA S.A., Pr DDE, As Built si ex lucrarii de investitii: Creșterea eficienței energetice și a calității energiei furnizate clientilor, prin modernizarea transformatoarelor 110/20 kv din statia de transformare Costești, modernizarea grupurilor de tratare neutru, modernizarea rețelei de mt, modernizarea posturilor de transformare, modernizarea rețelei de jt t și a branșamentelor,oras Costesti,jud. [ted:308987-2025](https://ted.europa.eu/en/notice/-/detail/308987-2025)
- **Saw** 2025-10-14: Město Říčany, Result notice, no winner in any lot (only one admissible tender): Park Komenského náměstí, Říčany. [source](https://ted.europa.eu/en/notice/-/detail/672881-2025)  
  **Predicted** If a construction result notice (CPV 45, 44, 43) of a buyer in Romania, Czechia, Bulgaria, Hungary, Spain, Croatia, Slovenia or Estonia reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2026-04-12.  
  **Happened** 2025-12-22, 69 days later: Město Říčany, Park Komenského náměstí, Říčany – II.. [ted:851573-2025](https://ted.europa.eu/en/notice/-/detail/851573-2025)
- **Saw** 2026-01-22: S.C. AQUACARAS S.A., Result notice, no winner in any lot (all tenders rejected): CS-CL-01 „Reabilitarea și extinderea facilităților de captare, de tratare apă și a conductelor de aducțiune în Reșița și Bocșa și a facilității de tratare a năm. [source](https://ted.europa.eu/en/notice/-/detail/48784-2026)  
  **Predicted** If a construction result notice (CPV 45, 44, 43) of a buyer in Romania, Czechia, Bulgaria, Hungary, Spain, Croatia, Slovenia or Estonia reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) with the same title start within 180 days. Window closes 2026-07-21.  
  **Happened** 2026-01-26, 4 days later: S.C. AQUACARAS S.A., CS-CL-01 „Reabilitarea și extinderea facilităților de captare, de tratare apă și a conductelor de aducțiune în Reșița și Bocșa și a facilității de tratare a nămolului”. [ted:54561-2026](https://ted.europa.eu/en/notice/-/detail/54561-2026)

Signals with no tender (false alarms): 2024-01-08 Szalánta Községi Önkormányzat; 2024-10-22 Община Троян; 2025-08-01 ОБЩИНА БЛАГОЕВГРАД.
Tenders with no signal (misses): [ted:824612-2026](https://ted.europa.eu/en/notice/-/detail/824612-2026) 2026-11-27; [ted:824615-2026](https://ted.europa.eu/en/notice/-/detail/824615-2026) 2026-11-27; [ted:824629-2026](https://ted.europa.eu/en/notice/-/detail/824629-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
