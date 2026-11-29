# PARTIAL: Nobody bid, in Poland, Bulgaria or Latvia, and the buyer then buys the same thing without a call

**Idea.** In Poland, Bulgaria and Latvia a no-bid tender is followed by a direct award for the same thing more often than anywhere else.
**Rule.** If a result notice of a buyer in Poland, Bulgaria or Latvia reports no winner in any lot because no tenders were received, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED result notices (eForms) with no winner; tender side: TED award notices without a call (reason: no tenders received; Poland, Bulgaria, Latvia)

**Verdict: PARTIAL.** fails: hit rate (7.5%, 95% interval 6.8% to 8.3% (lower end must reach 10%))

| | |
|---|---|
| Signals | 4627 in the file, 4627 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 7.5%: 346 of 4627 (95% interval 6.8% to 8.3%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0.7% (organisation level; after the signal: 7.5%; n=4627) |
| Baseline 2: matched organisations without the signal | 0.1% (571 control organisations) |
| Same organisations, same length of time just before the signal | 2.1% |
| Lift over random days | 10.37 (95% interval 7.29 to 14.75) |
| Lift over matched organisations | 128.33 (95% interval 38.78 to 424.70) |
| Lead time (signal to tender) | median 42.0 days; middle half 19.0 to 75.5; 62% at least 30 days ahead (n=346) |
| Real tenders in scope | 12815; caught 512 (4.0%); missed 12303 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the award without a call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 4627 | 6.0% (278) | 3.2% (405 of 12815) | 12.89 |
| balanced | 180 | 4627 | 7.5% (346) | 4.0% (512 of 12815) | 10.37 |
| wide | 365 | 3538 | 8.0% (284) | 4.6% (589 of 12815) | 6.30 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 4627 scoreable signals (need 30)
- FAIL **hit rate**: 7.5%, 95% interval 6.8% to 8.3% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 10.37 (95% interval 7.29 to 14.75) over a baseline of 0.7%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 128.33 (95% interval 38.78 to 424.70) over a baseline of 0.1%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 3.6% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 42.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-10-17: before 7.1% (231 of 3240), after 8.3% (115 of 1387)

## Leakage
- Signals with any linked tender: 413. Tender on or before the signal (and none after): 0. Same procedure as the signal: 19. Share not ahead: 3.6%.
- Hits inside 7 days: 28 (8.1%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 4627.

## Out of time
- cut 2025-10-17: before 7.1% (231 of 3240), after 8.3% (115 of 1387). Holds.

## Organisations
- 1492 organisations in the signals, 1492 found as buyers in the corpus (1492 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-04-17: Uniwersytecki Szpital Dziecięcy w Lublinie, Result notice, no winner in any lot (no tenders received): Dostawy leków. [source](https://ted.europa.eu/en/notice/-/detail/228158-2024)  
  **Predicted** If a result notice of a buyer in Poland, Bulgaria or Latvia reports no winner in any lot because no tenders were received, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days. Window closes 2024-10-14.  
  **Happened** 2024-05-06, 19 days later: Uniwersytecki Szpital Dziecięcy w Lublinie, Dostawy leków. [tednc:266008-2024](https://ted.europa.eu/en/notice/-/detail/266008-2024)
- **Saw** 2024-12-23: Komenda Wojewódzka Policji w Opolu, Result notice, no winner in any lot (no tenders received): Dostawa pojazdów osobowych typu SUV w policyjnej wersji nieoznakowanej. [source](https://ted.europa.eu/en/notice/-/detail/788822-2024)  
  **Predicted** If a result notice of a buyer in Poland, Bulgaria or Latvia reports no winner in any lot because no tenders were received, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days. Window closes 2025-06-21.  
  **Happened** 2024-12-31, 8 days later: Komenda Wojewódzka Policji w Opolu, Dostawa pojazdów osobowych typu SUV w policyjnej wersji nieoznakowanej. [tednc:801096-2024](https://ted.europa.eu/en/notice/-/detail/801096-2024)
- **Saw** 2025-09-24: Uniwersytecki Szpital Dziecięcy w Lublinie, Result notice, no winner in any lot (no tenders received): Postępowanie o udzielenie zamówienia publicznego prowadzone w trybie z wolnej ręki na dostawę leków. [source](https://ted.europa.eu/en/notice/-/detail/625504-2025)  
  **Predicted** If a result notice of a buyer in Poland, Bulgaria or Latvia reports no winner in any lot because no tenders were received, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days. Window closes 2026-03-23.  
  **Happened** 2026-01-23, 121 days later: Uniwersytecki Szpital Dziecięcy w Lublinie, Postępowanie o udzielenie zamówienia publicznego prowadzone w trybie z wolnej ręki na dostawę leków. [tednc:49860-2026](https://ted.europa.eu/en/notice/-/detail/49860-2026)
- **Saw** 2025-10-07: ТЕРИТОРИАЛНО ПОДЕЛЕНИЕ "ДЪРЖАВНО ГОРСКО СТОПАНСТВО СВИЛЕНГРАД", Result notice, no winner in any lot (no tenders received): „Основен и текущ ремонт и профилактика на МПС, включително доставка на резервни части, аксесоари, автоконсумативи и смазочни масла за МПС – предоставени за полз. [source](https://ted.europa.eu/en/notice/-/detail/654071-2025)  
  **Predicted** If a result notice of a buyer in Poland, Bulgaria or Latvia reports no winner in any lot because no tenders were received, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days. Window closes 2026-04-05.  
  **Happened** 2025-11-18, 42 days later: ТЕРИТОРИАЛНО ПОДЕЛЕНИЕ "ДЪРЖАВНО ГОРСКО СТОПАНСТВО СВИЛЕНГРАД", „Основен и текущ ремонт и профилактика на МПС, включително доставка на резервни части, аксесоари, автоконсумативи и смазочни масла за МПС – предоставени за ползване на ТП „ДГС Свиленград за срок от 24 месеца”.. [tednc:762678-2025](https://ted.europa.eu/en/notice/-/detail/762678-2025)
- **Saw** 2026-05-08: Instytut Metalurgii i Inżynierii Materiałowej im. A. Krupkowskiego PAN, Result notice, no winner in any lot (no tenders received): Aparatura do wysokociśnieniowej syntezy zaawansowanych materiałów konstrukcyjnych i funkcjonalnych –system nr II dostawa interferometru. [source](https://ted.europa.eu/en/notice/-/detail/319377-2026)  
  **Predicted** If a result notice of a buyer in Poland, Bulgaria or Latvia reports no winner in any lot because no tenders were received, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days. Window closes 2026-11-04.  
  **Happened** 2026-07-21, 74 days later: Instytut Metalurgii i Inżynierii Materiałowej im. A. Krupkowskiego PAN, Aparatura do wysokociśnieniowej syntezy zaawansowanych materiałów konstrukcyjnych i funkcjonalnych –system nr II dostawa interferometru. [tednc:501736-2026](https://ted.europa.eu/en/notice/-/detail/501736-2026)

Signals with no tender (false alarms): 2024-01-03 SOLPARK KLESZCZÓW SP. Z O.O.; 2024-12-04 СПЕЦИАЛИЗИРАНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ НА ОНКОЛОГИЧНИ ЗАБОЛЯВАНИЯ Д-Р МАРКО АНТОНОВ МАРКОВ-ВАРНА ЕООД; 2025-09-24 Szpital Neuropsychiatryczny im. Prof. Mieczysława Kaczyńskiego Samodzielny Publiczny Zakład Opieki Zdrowotnej w Lublinie.
Tenders with no signal (misses): [tednc:824739-2026](https://ted.europa.eu/en/notice/-/detail/824739-2026) 2026-11-27; [tednc:824779-2026](https://ted.europa.eu/en/notice/-/detail/824779-2026) 2026-11-27; [tednc:824858-2026](https://ted.europa.eu/en/notice/-/detail/824858-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/w4fd-nocall-awards.jsonl (177178 tenders). Thresholds: lab/bench.py, top of file.
