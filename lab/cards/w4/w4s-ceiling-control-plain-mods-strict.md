# DEAD: Control for the ceiling signal: modification notices of the same buyers that do not mention the ceiling (strict object join)

**Idea.** Control group, not a signal: any other modification notice of the buyers that issued a ceiling notice. Shows what the same join gives without the ceiling sentence.
**Rule.** CONTROL, strict join: if the same buyers publish a modification notice that does not mention the ceiling, the same buyer's new call in the same CPV class (5 digits) with both distinctive title words within 365 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED modification notices, voluntary ex-ante notices and award notices without prior call (free-text reason fields), 2023-01-02 to 2026-11-27

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.59, interval 0.49 to 0.71, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 1500 in the file, 1266 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 12%: 148 of 1266 (95% interval 10% to 14%) |
| Baseline 1: same organisations, random days away from the signal's own window | 20% (organisation level; after the signal: 12%; n=1266) |
| Baseline 2: matched organisations without the signal | 1.5% (651 control organisations) |
| Same organisations, same length of time just before the signal | 18% |
| Lift over random days | 0.59 (95% interval 0.49 to 0.71) |
| Lift over matched organisations | 7.86 (95% interval 4.90 to 12.60) |
| Lead time (signal to tender) | median 125.0 days; middle half 56.0 to 238.5; 86% at least 30 days ahead (n=148) |
| Real tenders in scope | 42985; caught 310 (0.7%); missed 42675 |
| Of those in Viran's dataset | 271 in scope, 0 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 1370 | 7.2% (99) | 0.4% (172 of 42985) | 0.70 |
| balanced | 365 | 1266 | 12% (148) | 0.7% (310 of 42985) | 0.59 |
| wide | 540 | 1143 | 14% (158) | 1.0% (440 of 42985) | 0.46 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1266 scoreable signals (need 30)
- PASS **hit rate**: 12%, 95% interval 10% to 14% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.59 (95% interval 0.49 to 0.71) over a baseline of 20%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 7.86 (95% interval 4.90 to 12.60) over a baseline of 1.5%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 125.0 days (need 30)
- FAIL **holds after the cut date**: cut 2024-08-20: before 10% (93 of 886), after 14% (55 of 380)

## Leakage
- Signals with any linked tender: 212. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 7 (4.7%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 1500.

## Out of time
- cut 2024-08-20: before 10% (93 of 886), after 14% (55 of 380). Does not hold.

## Organisations
- 250 organisations in the signals, 250 found as buyers in the corpus (126 exact name, 0 by name inside name, 0 by key words, 124 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-06-30: МЕДИЦИНСКИ УНИВЕРСИТЕТ-ВАРНА "ПРОФ. Д-Р ПАРАСКЕВ ИВ.СТОЯНОВ", modification notice without ceiling phrase: „Доставка, монтаж и инсталация на мрежово и сървърно оборудване и софтуер за осигуряване на облачна инфраструктура за нуждите на Медицински университет „Проф. д-р Параскев Стоянов“ – Варна“. [source](https://ted.europa.eu/en/notice/-/detail/394891-2023)  
  **Predicted** CONTROL, strict join: if the same buyers publish a modification notice that does not mention the ceiling, the same buyer's new call in the same CPV class (5 digits) with both distinctive title words within 365 days. Window closes 2024-06-29.  
  **Happened** 2024-02-23, 238 days later: МЕДИЦИНСКИ УНИВЕРСИТЕТ-ВАРНА "ПРОФ. Д-Р ПАРАСКЕВ ИВ.СТОЯНОВ", Доставка, монтаж и инсталация на мрежово и сървърно оборудване и софтуер за осигуряване на облачна инфраструктура за нуждите на Медицински университет „Проф. д-р Параскев Стоянов“ – Варна. [ted:112963-2024](https://ted.europa.eu/en/notice/-/detail/112963-2024)
- **Saw** 2023-08-11: Magyar Közút Nonprofit Zártkörűen Működő Részvénytársaság, modification notice without ceiling phrase: Téli-nyári adapterek, gépek karbantartása. [source](https://ted.europa.eu/en/notice/-/detail/490870-2023)  
  **Predicted** CONTROL, strict join: if the same buyers publish a modification notice that does not mention the ceiling, the same buyer's new call in the same CPV class (5 digits) with both distinctive title words within 365 days. Window closes 2024-08-10.  
  **Happened** 2023-10-06, 56 days later: Magyar Közút Nonprofit Zártkörűen Működő Részvénytársaság, Útfenntartás eszközeinek karbantartása - 2023. [ted:604132-2023](https://ted.europa.eu/en/notice/-/detail/604132-2023)
- **Saw** 2024-05-14: МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ "СВЕТА АННА" СОФИЯ АД, modification notice without ceiling phrase: Осигуряване на транспорт на пациенти, нуждаещи се от диализно лечение от домовете им до Отделение по диализно лечение при УМБАЛ "Света Анна" – София АД и обратно. [source](https://ted.europa.eu/en/notice/-/detail/283521-2024)  
  **Predicted** CONTROL, strict join: if the same buyers publish a modification notice that does not mention the ceiling, the same buyer's new call in the same CPV class (5 digits) with both distinctive title words within 365 days. Window closes 2025-05-14.  
  **Happened** 2024-06-03, 20 days later: МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ "СВЕТА АННА" СОФИЯ АД, Осигуряване на транспорт на пациенти, нуждаещи се от диализно лечение от домовете им до Отделение по диализно лечение при УМБАЛ „Света Анна“ – София АД и обратно. [ted:324719-2024](https://ted.europa.eu/en/notice/-/detail/324719-2024)
- **Saw** 2025-01-07: МЕДИЦИНСКИ УНИВЕРСИТЕТ-ВАРНА "ПРОФ. Д-Р ПАРАСКЕВ ИВ.СТОЯНОВ", modification notice without ceiling phrase: Доставка на оборудване за изграждане на микрофокусна рентгенова система за научна група 3.1.5 по Договор № BG-RRP-2.004-0009-C02, финансиран от ЕС - NEXTGENERATIONEU, чрез НПВУ. [source](https://ted.europa.eu/en/notice/-/detail/7451-2025)  
  **Predicted** CONTROL, strict join: if the same buyers publish a modification notice that does not mention the ceiling, the same buyer's new call in the same CPV class (5 digits) with both distinctive title words within 365 days. Window closes 2026-01-07.  
  **Happened** 2025-05-12, 125 days later: МЕДИЦИНСКИ УНИВЕРСИТЕТ-ВАРНА "ПРОФ. Д-Р ПАРАСКЕВ ИВ.СТОЯНОВ", Доставка на допълнително оборудване за изграждане на микрофокусна рентгенова система“ за научна група 3.1.5 по Договор № BG-RRP-2.004-0009-C02, финансиран от ЕС - NEXTGENERATIONEU, чрез НПВУ. [ted:299276-2025](https://ted.europa.eu/en/notice/-/detail/299276-2025)
- **Saw** 2025-04-23: MVM Paksi Atomerőmű Zártkörűen Működő Részvénytársaság, modification notice without ceiling phrase: VELAN gyártmányú armatúra alkatrészek beszerzése. [source](https://ted.europa.eu/en/notice/-/detail/261494-2025)  
  **Predicted** CONTROL, strict join: if the same buyers publish a modification notice that does not mention the ceiling, the same buyer's new call in the same CPV class (5 digits) with both distinctive title words within 365 days. Window closes 2026-04-23.  
  **Happened** 2026-02-09, 292 days later: MVM Paksi Atomerőmű Zártkörűen Működő Részvénytársaság, Flowserve gyártm-ú armatúra alkatrészek szállítása. [ted:91383-2026](https://ted.europa.eu/en/notice/-/detail/91383-2026)

Signals with no tender (false alarms): 2023-01-03 Director Gerente de FREMAP; 2023-09-11 DB Netz AG (Bukr 16); 2024-06-28 DB Netz AG (Bukr 16).
Tenders with no signal (misses): [ted:824566-2026](https://ted.europa.eu/en/notice/-/detail/824566-2026) 2026-11-27; [ted:824626-2026](https://ted.europa.eu/en/notice/-/detail/824626-2026) 2026-11-27; [ted:824640-2026](https://ted.europa.eu/en/notice/-/detail/824640-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
