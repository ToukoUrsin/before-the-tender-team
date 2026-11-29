# DEAD: TED next-notice field, sector medical (stated date at most 26 months ahead)

**Idea.** When a buyer writes in its own tender notice when the next call for the same thing will be published, the next call comes then.
**Rule.** If a buyer's notice states that the next call comes within 26 months, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED notices 2021 to 2026: the old form field 'Estimated timing for further notices to be published' (recurrent procurement, section VI.1) and its eForms successor BT-95 (RecurringProcurementDescription)

**Verdict: DEAD.** these organisations publish such a tender anyway: 70% of random days are followed by one inside the window, so the best possible lift is 1.43 and the measured one is 1.13

| | |
|---|---|
| Signals | 3036 in the file, 2927 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 79%: 2325 of 2927 (95% interval 78% to 81%) |
| Baseline 1: same organisations, random days away from the signal's own window | 70% (organisation level; after the signal: 79%; n=2927) |
| Baseline 2: matched organisations without the signal | 39% (1371 control organisations) |
| Same organisations, same length of time just before the signal | 75% |
| Lift over random days | 1.13 (95% interval 1.10 to 1.17) |
| Lift over matched organisations | 2.05 (95% interval 1.95 to 2.15) |
| Lead time (signal to tender) | median 374.0 days; middle half 292.0 to 645.0; 99% at least 30 days ahead (n=2325) |
| Real tenders in scope | 75129; caught 6719 (8.9%); missed 68410 |
| Of those in Viran's dataset | 613 in scope, 7 caught |

## What to tune: how far from the stated date we still count the call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 30 | 2935 | 72% (2106) | 6.9% (5171 of 75129) | 1.13 |
| balanced | 90 | 2927 | 79% (2325) | 8.9% (6719 of 75129) | 1.13 |
| wide | 270 | 2878 | 85% (2452) | 13% (9992 of 75129) | 1.05 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 2927 scoreable signals (need 30)
- PASS **hit rate**: 79%, 95% interval 78% to 81% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.13 (95% interval 1.10 to 1.17) over a baseline of 70%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 2.05 (95% interval 1.95 to 2.15) over a baseline of 39%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 374.0 days (need 30)
- PASS **holds after the cut date**: cut 2023-04-07: before 82% (1677 of 2053), after 74% (648 of 874)

## Leakage
- Signals with any linked tender: 2565. Tender on or before the signal (and none after): 1. Same procedure as the signal: 1. Share not ahead: 0%.
- Hits inside 7 days: 6 (0.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 3036.

## Out of time
- cut 2023-04-07: before 82% (1677 of 2053), after 74% (648 of 874). Holds.

## Organisations
- 679 organisations in the signals, 679 found as buyers in the corpus (310 exact name, 0 by name inside name, 0 by key words, 369 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2021-06-01: Smodzielny Publiczny Zakład Opieki Zdrowotnej MSWiA, Dostawa wyrobów i sprzętu diagnostycznego dla Pracowni Radiologii Zabiegowej | Estimated timing for further notices: II kwartał 2022 r. | parsed window 2022-04-01..2022-06-30 (quarter) (273249-2021). [source](https://ted.europa.eu/en/notice/-/detail/273249-2021)  
  **Predicted** If a buyer's notice states that the next call comes within 26 months, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2022-08-14.  
  **Happened** 2022-06-10, 374 days later: Smodzielny Publiczny Zakład Opieki Zdrowotnej MSWiA, Dostawa materiałów do krioablacji. [ted:310358-2022](https://ted.europa.eu/en/notice/-/detail/310358-2022)
- **Saw** 2021-10-08: Wojewódzki Szpital Specjalistyczny im.J.Gromkowskiego, dostawa drobnego sprzętu medycznego - uzupełnienie | Estimated timing for further notices: czerwiec2022 | parsed window 2022-06-01..2022-06-30 (month) (507748-2021). [source](https://ted.europa.eu/en/notice/-/detail/507748-2021)  
  **Predicted** If a buyer's notice states that the next call comes within 26 months, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2022-09-13.  
  **Happened** 2022-06-03, 238 days later: Wojewódzki Szpital Specjalistyczny im. J. Gromkowskiego, PN 25/22 - DOSTAWA SPRZĘTU JEDNORAZOWEGO UŻYTKU II. [ted:296693-2022](https://ted.europa.eu/en/notice/-/detail/296693-2022)
- **Saw** 2022-08-12: Samodzielny Publiczny Zakład Opieki Zdrowotnej Ministerstwa Spraw Wewnętrznych i Administracji w Poznaniu , im. prof. Ludwika Bierkowskiego, Dostawa produktów leczniczych w tym leków stosowanych w leczeniu chorób hematologicznych i leków stosowanych w leczeniu stwardnienia rozsianego oraz n | Estimated timing for further notices: 08.2023 | parsed window 2023-08-01..2023-08-31 (month) (440428-2022). [source](https://ted.europa.eu/en/notice/-/detail/440428-2022)  
  **Predicted** If a buyer's notice states that the next call comes within 26 months, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2023-11-14.  
  **Happened** 2023-05-31, 292 days later: SAMODZIELNY PUBLICZNY ZAKŁAD OPIEKI ZDROWOTNEJ, Dostawa produktów leczniczych. [ted:325238-2023](https://ted.europa.eu/en/notice/-/detail/325238-2023)
- **Saw** 2023-07-12: Szpital Miejski w Rudzie Śląskiej Sp. z o. o., Dostawa wyrobów medycznych | Estimated timing for further notices: II kwartał 2025 r. - III kwartał 2025 r. | parsed window 2025-04-01..2025-06-30 (quarter) (419649-2023). [source](https://ted.europa.eu/en/notice/-/detail/419649-2023)  
  **Predicted** If a buyer's notice states that the next call comes within 26 months, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2025-08-14.  
  **Happened** 2025-04-17, 645 days later: Szpital Miejski w Rudzie Śląskiej Sp. z o.o., Dostawa wyrobów medycznych. [ted:253502-2025](https://ted.europa.eu/en/notice/-/detail/253502-2025)
- **Saw** 2023-10-24: Wielospecjalistyczny Szpital - Samodzielny Publiczny Zespół Opieki Zdrowotnej w Zgorzelcu, Sukcesywne dostawy soczewek wewnątrzgałkowych oraz innych materiałów okulistycznych wraz z dzierżawą urządzenia do fakoemulsyfikacji oraz użyczeniem u | Estimated timing for further notices: IV kwartał 2025r. | parsed window 2025-10-01..2025-12-31 (quarter) (645890-2023). [source](https://ted.europa.eu/en/notice/-/detail/645890-2023)  
  **Predicted** If a buyer's notice states that the next call comes within 26 months, expect a new competition notice from the same buyer with the same 4-digit CPV within 90 days either side of the stated date. Window closes 2026-02-13.  
  **Happened** 2025-09-18, 695 days later: Wielospecjalistyczny Szpital - Samodzielny Publiczny Zespół Opieki Zdrowotnej w Zgorzelcu, Sukcesywne dostawy soczewek wewnątrzgałkowych oraz innych materiałów okulistycznych wraz z dzierżawą urządzenia do fakoemulsyfikacji.. [ted:609805-2025](https://ted.europa.eu/en/notice/-/detail/609805-2025)

Signals with no tender (false alarms): 2023-01-09 ctre hospitalier univers pontchaillou (13561-2023); 2023-09-18 DUNAÚJVÁROSI SZENT PANTALEON KÓRHÁZ - RENDELŐINTÉZET (559451-2023); 2021-11-03 Uniwersytet Warmińsko-Mazurski w Olsztynie (560885-2021).
Tenders with no signal (misses): [ted:824574-2026](https://ted.europa.eu/en/notice/-/detail/824574-2026) 2026-11-27; [ted:824618-2026](https://ted.europa.eu/en/notice/-/detail/824618-2026) 2026-11-27; [ted:824677-2026](https://ted.europa.eu/en/notice/-/detail/824677-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
