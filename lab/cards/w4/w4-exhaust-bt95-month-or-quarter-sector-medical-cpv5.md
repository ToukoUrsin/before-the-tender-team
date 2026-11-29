# PARTIAL: TED next-notice field (day, month or quarter stated), sector medical (same 5-digit CPV)

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 5-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.18 (95% interval 1.13 to 1.23) over a baseline of 63%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 2536 in the file, 2258 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 74%: 1672 of 2258 (95% interval 72% to 76%) |
| Baseline 1: same organisations, random days away from the signal's own window | 63% (organisation level; after the signal: 74%; n=2258) |
| Baseline 2: matched organisations without the signal | 31% (1361 control organisations) |
| Same organisations, same length of time just before the signal | 66% |
| Lift over random days | 1.18 (95% interval 1.13 to 1.23) |
| Lift over matched organisations | 2.42 (95% interval 2.26 to 2.58) |
| Lead time (signal to tender) | median 391.0 days; middle half 304.0 to 666.0; 99% at least 30 days ahead (n=1672) |
| Real tenders in scope | 64035; caught 4291 (6.7%); missed 59744 |
| Of those in Viran's dataset | 476 in scope, 4 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 2295 | 63% (1448) | 5.2% (3311 of 64035) | 1.15 |
| balanced | 90 | 2258 | 74% (1672) | 6.7% (4291 of 64035) | 1.18 |
| wide | 270 | 2148 | 82% (1760) | 9.5% (6078 of 64035) | 1.07 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2258 scoreable signals (need 30)
- PASS **hit rate**: 74%, 95% interval 72% to 76% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.18 (95% interval 1.13 to 1.23) over a baseline of 63%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.42 (95% interval 2.26 to 2.58) over a baseline of 31%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 391.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-03-13: before 76% (1194 of 1581), after 71% (478 of 677)

## Leakage
- Signals with any linked tender: 1922. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 4 (0.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 2536.

## Out of time
- cut 2023-03-13: before 76% (1194 of 1581), after 71% (478 of 677). Holds.

## Organisations
- 599 organisations in the signals, 599 found as buyers in the corpus (284 exact name, 0 by name inside name, 0 by key words, 315 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-05-25: Regionalne Centrum Krwiodawstwa i Krwiolecznictwa w Gdańsku Samodzielny Publiczny Zakład Opieki Zdrowotnej, Dzierżawa zgrzewarek do jałowego łączenia drenów wraz z dostawą materiałów zużywalnych (nożyków/zgrzewów) do ww. | Estimated timing for further notices: Maj 2023 | parsed window 2023-05-01..2023-05-31 (month) (260557-2021). [source](https://ted.europa.eu/en/notice/-/detail/260557-2021)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 5-digit CPV within 90 days either side of the stated date. Window closes 2023-08-14.  
  **Happened** 2023-03-22, 666 days later: Samodzielny Publiczny Zakład Opieki Zdrowotnej, Dostawa sprzętu 1x użytku, szwów, opatrunków, endoprotez, implantów, narzędzi chirurgicznych i ortopedycznych dla SP ZOZ w Obornikach. [ted:170350-2023](https://ted.europa.eu/en/notice/-/detail/170350-2023)
- **Saw** 2022-06-07: Wielospecjalistyczny Szpital Wojewódzki w Gorzowie Wlkp. Spółka z ograniczoną odpowiedzialnością, Dostawa leków stosowanych w chemioterapii i programach lekowych, immunoglobulin oraz środków stymulujących erytropoezę. | Estimated timing for further notices: II kwartał 2023 r. | parsed window 2023-04-01..2023-06-30 (quarter) (304417-2022). [source](https://ted.europa.eu/en/notice/-/detail/304417-2022)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 5-digit CPV within 90 days either side of the stated date. Window closes 2023-08-14.  
  **Happened** 2023-02-20, 258 days later: Wielospecjalistyczny Szpital Wojewódzki w Gorzowie Wlkp. Spółka z ograniczoną odpowiedzialnością, Dostawa leków, płynów infuzyjnych, preparatów do żywienia oraz preparatów farmaceutycznych. [ted:106013-2023](https://ted.europa.eu/en/notice/-/detail/106013-2023)
- **Saw** 2023-01-24: Szpital Powiatowy im. Jana Pawła II w Bartoszycach, „Sukcesywna dostawa endoprotez i implantów ortopedycznych” | Estimated timing for further notices: styczeń 2025 r. | parsed window 2025-01-01..2025-01-31 (month) (45792-2023). [source](https://ted.europa.eu/en/notice/-/detail/45792-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 5-digit CPV within 90 days either side of the stated date. Window closes 2025-04-16.  
  **Happened** 2025-04-14, 811 days later: Szpital Powiatowy im. Jana Pawła II w Bartoszycach, „Sukcesywna dostawa endoprotez i implantów ortopedycznych”. [ted:239139-2025](https://ted.europa.eu/en/notice/-/detail/239139-2025)
- **Saw** 2023-05-15: МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ-Д-Р АТАНАС ДАФОВСКИ АД, "Доставка на лекарствени продукти по Приложение №2 от Позитивния лекарствен списък за нуждите на МБАЛ "Д-р Атанас Дафовски" АД гр.Кърджали". | Estimated timing for further notices: м.март 2024г. - м.април 2024г. | parsed window 2024-03-01..2024-03-31 (month) (288055-2023). [source](https://ted.europa.eu/en/notice/-/detail/288055-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 5-digit CPV within 90 days either side of the stated date. Window closes 2024-06-14.  
  **Happened** 2024-03-14, 304 days later: МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ-Д-Р АТАНАС ДАФОВСКИ АД, "Доставка на допълнителни лекарствени продукти по Приложение №2 от Позитивния лекарствен списък за нуждите на МБАЛ "Д-р Атанас Дафовски" АД гр.Кърджали". [ted:154111-2024](https://ted.europa.eu/en/notice/-/detail/154111-2024)
- **Saw** 2023-05-26: Szpital Specjalistyczny Ducha Świętego, Dostawa leków | Estimated timing for further notices: Maj 2024 rok | parsed window 2024-05-01..2024-05-31 (month) (312849-2023). [source](https://ted.europa.eu/en/notice/-/detail/312849-2023)  
  **Predicted** If a buyer's notice states when the next call comes, expect a new competition notice from the same buyer with the same 5-digit CPV within 90 days either side of the stated date. Window closes 2024-08-14.  
  **Happened** 2024-06-20, 391 days later: Szpital Specjalistyczny Ducha Świętego w Sandomierzu, Dostawa leków. [ted:364787-2024](https://ted.europa.eu/en/notice/-/detail/364787-2024)

Signals with no tender (false alarms): 2023-01-09 ctre hospitalier univers pontchaillou (13561-2023); 2023-10-27 Szpital Specjalistyczny Ducha Świętego (652649-2023); 2021-12-15 Uniwersytet Warmińsko-Mazurski w Olsztynie (639923-2021).
Tenders with no signal (misses): [ted:824574-2026](https://ted.europa.eu/en/notice/-/detail/824574-2026) 2026-11-27; [ted:824618-2026](https://ted.europa.eu/en/notice/-/detail/824618-2026) 2026-11-27; [ted:824677-2026](https://ted.europa.eu/en/notice/-/detail/824677-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
