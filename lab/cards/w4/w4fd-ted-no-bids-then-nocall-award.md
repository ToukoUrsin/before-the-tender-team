# PARTIAL: Nobody bid, and the buyer then buys the same thing without a call

**Idea.** When nobody bids, the directive allows a negotiated procedure without a new call on the same terms; the supplier who phones first gets the talk.
**Rule.** If a buyer's result notice reports no winner in any lot because no tenders were received, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED result notices (eForms) with no winner; tender side: TED award notices without a call (reason: no tenders received)

**Verdict: PARTIAL.** fails: hit rate (4.8%, 95% interval 4.3% to 5.3% (lower end must reach 10%))

| | |
|---|---|
| Signals | 6000 in the file, 6000 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 4.8%: 286 of 6000 (95% interval 4.3% to 5.3%) |
| Baseline 1: same organisations, random days away from the signal's own window | 0.3% (organisation level; after the signal: 4.8%; n=6000) |
| Baseline 2: matched organisations without the signal | 0.0% (2870 control organisations) |
| Same organisations, same length of time just before the signal | 0.8% |
| Lift over random days | 17.39 (95% interval 10.60 to 28.53) |
| Lift over matched organisations | 150.79 (95% interval 36.22 to 627.71) |
| Lead time (signal to tender) | median 62.0 days; middle half 29.0 to 112.0; 74% at least 30 days ahead (n=286) |
| Real tenders in scope | 29255; caught 387 (1.3%); missed 28868 |
| Of those in Viran's dataset | 0 in scope, 0 caught |

## What to tune: how long we wait for the award without a call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 6000 | 3.2% (190) | 0.9% (264 of 29255) | 15.97 |
| balanced | 180 | 6000 | 4.8% (286) | 1.3% (387 of 29255) | 17.39 |
| wide | 365 | 4751 | 5.5% (261) | 1.6% (463 of 29255) | 13.52 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 6000 scoreable signals (need 30)
- FAIL **hit rate**: 4.8%, 95% interval 4.3% to 5.3% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 17.39 (95% interval 10.60 to 28.53) over a baseline of 0.3%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 150.79 (95% interval 36.22 to 627.71) over a baseline of 0.0%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 2.3% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 62.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-09-25: before 4.8% (202 of 4203), after 4.7% (84 of 1797)

## Leakage
- Signals with any linked tender: 343. Tender on or before the signal (and none after): 0. Same procedure as the signal: 10. Share not ahead: 2.3%.
- Hits inside 7 days: 17 (5.9%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 6000.

## Out of time
- cut 2025-09-25: before 4.8% (202 of 4203), after 4.7% (84 of 1797). Holds.

## Organisations
- 3535 organisations in the signals, 3535 found as buyers in the corpus (3535 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-04-10: Komenda Wojewódzka Policji w Krakowie, Result notice, no winner in any lot (no tenders received): Dostawa Centralnego Pojazdu Wspomagania Akcji Policyjnej. [source](https://ted.europa.eu/en/notice/-/detail/211742-2024)  
  **Predicted** If a buyer's result notice reports no winner in any lot because no tenders were received, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days. Window closes 2024-10-07.  
  **Happened** 2024-09-03, 146 days later: Komenda Wojewódzka Policji w Krakowie, Dostawa Centralnego Pojazdu Wspomagania Akcji Policyjnej. [tednc:527365-2024](https://ted.europa.eu/en/notice/-/detail/527365-2024)
- **Saw** 2024-10-02: Technische Universität Dortmund, Result notice, no winner in any lot (no tenders received): Planungsleistungen Technische Ausrüstung - Bauliche Herrichtung von Labor- und Büroflächen CCB. [source](https://ted.europa.eu/en/notice/-/detail/592439-2024)  
  **Predicted** If a buyer's result notice reports no winner in any lot because no tenders were received, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days. Window closes 2025-03-31.  
  **Happened** 2024-12-03, 62 days later: Technische Universität Dortmund, Planungsleistungen Technische Ausrüstung - Bauliche Herrichtung von Labor- und Büroflächen CCB. [tednc:738607-2024](https://ted.europa.eu/en/notice/-/detail/738607-2024)
- **Saw** 2024-11-28: УНИВЕРСИТЕТ ПО АРХИТЕКТУРА, СТРОИТЕЛСТВО И ГЕОДЕЗИЯ, Result notice, no winner in any lot (no tenders received): Доставка на специализирано лабораторно оборудване за експериментални изследвания по договори БН-ИФ 312/24 г. и БН-ИФ 309/24 г. на ЦНИП – УАСГ по две обособени п. [source](https://ted.europa.eu/en/notice/-/detail/727571-2024)  
  **Predicted** If a buyer's result notice reports no winner in any lot because no tenders were received, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days. Window closes 2025-05-27.  
  **Happened** 2025-03-20, 112 days later: УНИВЕРСИТЕТ ПО АРХИТЕКТУРА, СТРОИТЕЛСТВО И ГЕОДЕЗИЯ, „Доставка на специализирано лабораторно оборудване за експериментални изследвания по договори БН-ИФ 312/24 г. и БН-ИФ 309/24 г. на ЦНИП – УАСГ в 2 обособени позиции ”. [tednc:179614-2025](https://ted.europa.eu/en/notice/-/detail/179614-2025)
- **Saw** 2024-12-04: Gmina Skórzec, Result notice, no winner in any lot (no tenders received): Udzielenie kredytu długoterminowego na sfinansowanie planowanego deficytu budżetu Gminy Skórzec w roku 2024 oraz spłatę wcześniej zaciągniętych zobowiązań z tyt. [source](https://ted.europa.eu/en/notice/-/detail/740344-2024)  
  **Predicted** If a buyer's result notice reports no winner in any lot because no tenders were received, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days. Window closes 2025-06-02.  
  **Happened** 2025-01-02, 29 days later: Gmina Skórzec, Udzielenie kredytu długoterminowego na sfinansowanie planowanego deficytu budżetu Gminy Skórzec w roku 2024 oraz spłatę wcześniej zaciągniętych zobowiązań z tytułu kredytów i pożyczek. [tednc:1155-2025](https://ted.europa.eu/en/notice/-/detail/1155-2025)
- **Saw** 2025-11-07: Górnośląskie Centrum Medyczne im. prof. Leszka Gieca Śląskiego Uniwersytetu Medycznego w Katowicach, Result notice, no winner in any lot (no tenders received): Dostawa wyposażenia medycznego. [source](https://ted.europa.eu/en/notice/-/detail/738953-2025)  
  **Predicted** If a buyer's result notice reports no winner in any lot because no tenders were received, expect an award without a call (negotiated procedure without prior publication or a voluntary ex-ante notice) from the same buyer in the same CPV class (first 4 digits) with the same title (its first 100 characters) within 180 days. Window closes 2026-05-06.  
  **Happened** 2025-11-17, 10 days later: Górnośląskie Centrum Medyczne im. prof. Leszka Gieca Śląskiego Uniwersytetu Medycznego w Katowicach, Dostawa wyposażenia medycznego:
Projekt współfinansowany w ramach Programu  „Narodowy Program Transplantacyjny. Zakup sprzętu i aparatury” - poprzez zakup sprzętu i aparatury dla oddziałów anestezjologii i intensywnej terapii z największą aktywnością donacyjną w 2024 r.”
Zad. 1– Aparat USG dla Oddziału Anestezjologii i Intensywnej Terapii. [tednc:761637-2025](https://ted.europa.eu/en/notice/-/detail/761637-2025)

Signals with no tender (false alarms): 2024-01-02 Bundesagentur für Arbeit (BA), vertreten durch den Vorstand, hier vertreten durch den Leiter des Geschäftsbereiches Einkauf im BA-Service-Haus; 2024-11-29 Wojskowy Ośrodek Farmacji i Techniki Medycznej; 2025-09-03 JUDETUL CLUJ (CONSILIUL JUDETEAN).
Tenders with no signal (misses): [tednc:824707-2026](https://ted.europa.eu/en/notice/-/detail/824707-2026) 2026-11-27; [tednc:824779-2026](https://ted.europa.eu/en/notice/-/detail/824779-2026) 2026-11-27; [tednc:824858-2026](https://ted.europa.eu/en/notice/-/detail/824858-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27; plus lab/corpus_extra/w4fd-nocall-awards.jsonl (177178 tenders). Thresholds: lab/bench.py, top of file.
