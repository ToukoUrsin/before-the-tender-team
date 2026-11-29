# DEAD: A service is handed in-house: the in-house company then tenders its own inputs

**Idea.** When a town hands a service to its own company without a tender, that company now has to deliver, so it should come to market for trucks, fuel, treatment and insurance.
**Rule.** If a buyer publishes an in-house direct award on TED, expect a call for tenders from the in-house company that got the work within 180 days.
**Kind of demand.** new demand. **Join.** same organisation plus the rule. **Source.** TED direct-award notices whose justification is an in-house award (Art. 12 Directive 2014/24; Poland: art. 214 ust. 1 pkt 11-14 Pzp)

**Verdict: DEAD.** these organisations publish such a tender anyway: 68% of random days are followed by one inside the window, so the best possible lift is 1.47 and the measured one is 1.08

| | |
|---|---|
| Signals | 867 in the file, 635 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 74%: 467 of 635 (95% interval 70% to 77%) |
| Baseline 1: same organisations, random days away from the signal's own window | 68% (organisation level; after the signal: 74%; n=635) |
| Baseline 2: matched organisations without the signal | 57% (783 control organisations) |
| Same organisations, same length of time just before the signal | 72% |
| Lift over random days | 1.08 (95% interval 1.01 to 1.16) |
| Lift over matched organisations | 1.28 (95% interval 1.18 to 1.39) |
| Lead time (signal to tender) | median 20.0 days; middle half 7.0 to 65.5; 44% at least 30 days ahead (n=467) |
| Real tenders in scope | 13890; caught 3236 (23%); missed 10654 |
| Of those in Viran's dataset | 79 in scope, 16 caught |

## What to tune: how long we wait for the in-house company's call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 657 | 60% (397) | 13% (1861 of 13890) | 1.04 |
| balanced | 180 | 635 | 74% (467) | 23% (3236 of 13890) | 1.08 |
| wide | 365 | 489 | 83% (404) | 39% (5434 of 13890) | 1.09 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 635 scoreable signals (need 30)
- PASS **hit rate**: 74%, 95% interval 70% to 77% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.08 (95% interval 1.01 to 1.16) over a baseline of 68%; need 1.5 with the lower end above 1.2
- FAIL **beats matched organisations without the signal**: lift 1.28 (95% interval 1.18 to 1.39) over a baseline of 57%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 20.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-06-04: before 71% (315 of 444), after 80% (152 of 191)

## Leakage
- Signals with any linked tender: 570. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 99 (21%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 867.

## Out of time
- cut 2025-06-04: before 71% (315 of 444), after 80% (152 of 191). Holds.

## Organisations
- 470 organisations in the signals, 374 found as buyers in the corpus (164 exact name, 61 by name inside name, 23 by key words, 126 by national id); 96 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-01-02: Gospodarka Komunalna Sp. z o.o., In-house award by Gmina Boguchwała: Odbiór i zagospodarowanie odpadów komunalnych z zamieszkałych nieruchomości w budownictwie jednorodzinnym i wielolokalowym znajdujących się na terenie Gminy Bog. [source](https://ted.europa.eu/en/notice/-/detail/1039-2023)  
  **Predicted** If a buyer publishes an in-house direct award on TED, expect a call for tenders from the in-house company that got the work within 180 days. Window closes 2023-07-01.  
  **Happened** 2023-03-08, 65 days later: Przemyska Gospodarka Komunalna Sp. z o.o., Zagospodarowanie odpadów komunalnych zebranych w ramach usług świadczonych przez Zamawiającego. [ted:141579-2023](https://ted.europa.eu/en/notice/-/detail/141579-2023)
- **Saw** 2023-01-02: Regionalne Centrum Sportowe Sp. z o.o., In-house award by Gmina Miejska Lubin: Wykonanie Uchwały nr XII/93/19 Rady Miejskiej w Lubinie o powierzeniu Spółce realizacji zadania własnego Gminy Miejskiej Lubin z zakresu promocji miasta. [source](https://ted.europa.eu/en/notice/-/detail/1695-2023)  
  **Predicted** If a buyer publishes an in-house direct award on TED, expect a call for tenders from the in-house company that got the work within 180 days. Window closes 2023-07-01.  
  **Happened** 2023-05-08, 126 days later: Regionalne Centrum Sportowe Sp. z o.o., Modernizacja stadionu sportowo-lekkoatletycznego przewidzianego dla stadionów III Kategorii, ustalonych przez Komisję Obiektów i Urządzeń PZLA według klasyfikacji WA i PZLA w Lubinie.. [ted:270219-2023](https://ted.europa.eu/en/notice/-/detail/270219-2023)
- **Saw** 2026-01-16: Aplikacje Krytyczne Sp. z o.o., In-house award by Ministerstwo Finansów: Świadczenie usług rozbudowy systemu e-Urząd Skarbowy 2.0, w tym realizacja prac wytwórczych, zapewnienie transparentności procesu wytwarzania, raportowanie post. [source](https://ted.europa.eu/en/notice/-/detail/31983-2026)  
  **Predicted** If a buyer publishes an in-house direct award on TED, expect a call for tenders from the in-house company that got the work within 180 days. Window closes 2026-07-15.  
  **Happened** 2026-01-19, 3 days later: Aplikacje Krytyczne sp. z o.o., Świadczenie kompleksowych usług z zakresu zapewnienia zasobów ludzkich z branży IT. [ted:36784-2026](https://ted.europa.eu/en/notice/-/detail/36784-2026)
- **Saw** 2026-01-20: Zakład Gospodarki Komunalnej i Mieszkaniowej Sp. z o.o., In-house award by Gmina Piecki: Odbiór odpadów komunalnych z terenu gminy Piecki. Część I odbiór odpadów komunalnych z nieruchomości zamieszkałych. [source](https://ted.europa.eu/en/notice/-/detail/39482-2026)  
  **Predicted** If a buyer publishes an in-house direct award on TED, expect a call for tenders from the in-house company that got the work within 180 days. Window closes 2026-07-19.  
  **Happened** 2026-02-09, 20 days later: Miejski Zakład Gospodarki Komunalnej i Mieszkaniowej Sp. z o.o., Transport i zagospodarowanie odpadów komunalnych. [ted:92800-2026](https://ted.europa.eu/en/notice/-/detail/92800-2026)
- **Saw** 2026-04-02: Piastowskie Przedsiębiorstwo Usług Komunalnych sp. z o.o., In-house award by Miasto Piastów: Utrzymanie terenów zieleni miejskiej na terenie Miasta Piastów – prace ogrodniczo-porządkowe. [source](https://ted.europa.eu/en/notice/-/detail/228041-2026)  
  **Predicted** If a buyer publishes an in-house direct award on TED, expect a call for tenders from the in-house company that got the work within 180 days. Window closes 2026-09-29.  
  **Happened** 2026-04-09, 7 days later: Przedsiębiorstwo Usług Komunalnych Sp. z o.o., „Rozbudowa i modernizacja oczyszczalni ścieków w m. Bytkowo, gm. Rokietnica". [ted:243416-2026](https://ted.europa.eu/en/notice/-/detail/243416-2026)

Signals with no tender (false alarms): 2023-01-04 Zakład Komunalny w Pobiediskach Sp. Z o.o.; 2023-11-24 TPBUS Sp. z.o.o.; 2025-01-03 Gminna Spółka Komunalna Bierkom Sp. z o.o..
Tenders with no signal (misses): [ted:824910-2026](https://ted.europa.eu/en/notice/-/detail/824910-2026) 2026-11-27; [ted:824993-2026](https://ted.europa.eu/en/notice/-/detail/824993-2026) 2026-11-27; [ted:825087-2026](https://ted.europa.eu/en/notice/-/detail/825087-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
