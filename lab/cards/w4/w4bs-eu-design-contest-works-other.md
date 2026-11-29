# DEAD: Other EU/EEA countries: design contest for a named building, then the works call

**Idea.** Same rule, all countries except France and Germany.
**Rule.** If a buyer outside France and Germany publishes a design contest naming a building, expect a works call from the same buyer naming the same building within 730 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED notices (design contest notices; architectural service notices, CPV 712)

**Verdict: DEAD.** no better than the same organisations on a random day: lift 0.69, interval 0.52 to 0.91, a lift of 1.5 is ruled out

| | |
|---|---|
| Signals | 2020 in the file, 1350 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 6.4%: 86 of 1350 (95% interval 5.2% to 7.8%) |
| Baseline 1: same organisations, random days away from the signal's own window | 9.8% (organisation level; after the signal: 6.7%; n=1120) |
| Baseline 2: matched organisations without the signal | 1.2% (2171 control organisations) |
| Same organisations, same length of time just before the signal | 7.5% |
| Lift over random days | 0.69 (95% interval 0.52 to 0.91) |
| Lift over matched organisations | 5.18 (95% interval 3.08 to 8.70) |
| Lead time (signal to tender) | median 419.5 days; middle half 202.0 to 600.2; 96% at least 30 days ahead (n=86) |
| Real tenders in scope | 29090; caught 550 (1.9%); missed 28540 |
| Of those in Viran's dataset | 186 in scope, 8 caught |

## What to tune: how long we wait for the works call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 365 | 1690 | 4.0% (68) | 0.8% (242 of 29090) | 0.61 |
| balanced | 730 | 1350 | 6.4% (86) | 1.9% (550 of 29090) | 0.69 |
| wide | 1095 | 1020 | 10% (106) | 2.9% (839 of 29090) | n/a |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 1350 scoreable signals (need 30)
- FAIL **hit rate**: 6.4%, 95% interval 5.2% to 7.8% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 0.69 (95% interval 0.52 to 0.91) over a baseline of 9.8%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 5.18 (95% interval 3.08 to 8.70) over a baseline of 1.2%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 4.2% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 419.5 days (need 30)
- PASS **holds after the cut date**: cut 2023-09-18: before 3.6% (34 of 948), after 13% (52 of 402)

## Leakage
- Signals with any linked tender: 286. Tender on or before the signal (and none after): 0. Same procedure as the signal: 14. Share not ahead: 4.2%.
- Hits inside 7 days: 1 (1.2%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 2020.

## Out of time
- cut 2023-09-18: before 3.6% (34 of 948), after 13% (52 of 402). Holds.

## Organisations
- 1282 organisations in the signals, 1282 found as buyers in the corpus (1282 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2022-05-10: Helsingin kaupunki, Suunnittelutarjouskilpailu, Kruunuvuorenranta asuinkortteli 49338. [source](https://ted.europa.eu/en/notice/-/detail/248535-2022)  
  **Predicted** If a buyer outside France and Germany publishes a design contest naming a building, expect a works call from the same buyer naming the same building within 730 days. Window closes 2024-05-09.  
  **Happened** 2023-12-26, 595 days later: Helsingin kaupunki, kaupunkiympäristön toimiala, asuntotuotanto, SR-urakka, Uudisrakennus, Helsinki, Laajasalo, Kruunuvuorenranta K49295. [ted:787953-2023](https://ted.europa.eu/en/notice/-/detail/787953-2023)
- **Saw** 2023-09-29: Direktion 7 – Infrastruktur, S95510/586-Dion7/2023, REALISIERUNGSWETTBEWERB, „NeuErr Infrastrukturen für Mehrzweckhubschrauber  AW 169M“  FlH FIALA FERNBRUGG, A-8943 Aigen im Ennstal, Ketten 1. [source](https://ted.europa.eu/en/notice/-/detail/585114-2023)  
  **Predicted** If a buyer outside France and Germany publishes a design contest naming a building, expect a works call from the same buyer naming the same building within 730 days. Window closes 2025-09-28.  
  **Happened** 2024-11-15, 413 days later: Direktion 7 – Infrastruktur, S95510/582-Dion7/2024. 8943 Aigen im Ennstal, FlH Fiala Fernbrugg, Neuerrichtung Simolatorgebäude. [ted:696823-2024](https://ted.europa.eu/en/notice/-/detail/696823-2024)
- **Saw** 2023-10-30: Väylävirasto, TAPO RaS ja KS suunnittelu Vammalan liikennepaikan kehittäminen. [source](https://ted.europa.eu/en/notice/-/detail/660556-2023)  
  **Predicted** If a buyer outside France and Germany publishes a design contest naming a building, expect a works call from the same buyer naming the same building within 730 days. Window closes 2025-10-29.  
  **Happened** 2024-05-16, 199 days later: Väylävirasto, Muuramen uuden pääraiteen rakentaminen. [ted:289446-2024](https://ted.europa.eu/en/notice/-/detail/289446-2024)
- **Saw** 2024-01-17: ОБЩИНА СИЛИСТРА, Изготвяне на идеен проект за Благоустрояване на площи за широко обществено ползване затворен между ул. 7 септемвр“, ул. Сере“, ул. К. Кръсте, бул. Македония и ул. Хан Кубрат и ул. Я.Тодоров. [source](https://ted.europa.eu/en/notice/-/detail/31934-2024)  
  **Predicted** If a buyer outside France and Germany publishes a design contest naming a building, expect a works call from the same buyer naming the same building within 730 days. Window closes 2026-01-16.  
  **Happened** 2024-03-21, 64 days later: ОБЩИНА СИЛИСТРА, „Извършване на инженеринг – проектиране, авторски надзор и изпълнение на СМР/СРР в многофамилни жилищни сгради в гр. Силистра“ разделена на обособени позиции с финансовата подкрепа по Механизма за възстановяване и устойчивост“. [ted:171061-2024](https://ted.europa.eu/en/notice/-/detail/171061-2024)
- **Saw** 2024-04-22: Město Jeseník, Smetanovy sady Jeseník. [source](https://ted.europa.eu/en/notice/-/detail/236325-2024)  
  **Predicted** If a buyer outside France and Germany publishes a design contest naming a building, expect a works call from the same buyer naming the same building within 730 days. Window closes 2026-04-22.  
  **Happened** 2026-02-25, 674 days later: Město Jeseník, Obnova chodníku ul. Husova – Smetanovy sady v Jeseníku. [ted:133275-2026](https://ted.europa.eu/en/notice/-/detail/133275-2026)

Signals with no tender (false alarms): 2021-01-11 Bergen kommune — Plan- og bygningsetaten; 2022-05-25 Instituto da Habitação e da Reabilitação Urbana, I. P.; 2023-06-19 UAB "Vilniaus vystymo kompanija".
Tenders with no signal (misses): [ted:824578-2026](https://ted.europa.eu/en/notice/-/detail/824578-2026) 2026-11-27; [ted:824646-2026](https://ted.europa.eu/en/notice/-/detail/824646-2026) 2026-11-27; [ted:824771-2026](https://ted.europa.eu/en/notice/-/detail/824771-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
