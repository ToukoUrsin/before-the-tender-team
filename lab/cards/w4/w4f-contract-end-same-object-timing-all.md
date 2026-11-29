# PROVEN: Contract end date as a date: the same object, close to the stated end. Every award notice without renewals

**Idea.** An award notice says when the contract ends. The buyer has to re-tender before that date, unless the contract can be renewed.
**Rule.** If an award notice states the contract's end date and no renewal, expect the same buyer's new call in the same CPV group (first 4 digits) with the same title start between 6 months before and 2 months after that date.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED award notices (eForms): contract start, duration or end date, and maximum number of renewals (fields BT-536, BT-36, BT-537, BT-58)

**Verdict: PROVEN.** passes every fixed threshold

| | |
|---|---|
| Signals | 152616 in the file, 60453 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 32%: 19522 of 60453 (95% interval 32% to 33%) |
| Baseline 1: same organisations, random days away from the signal's own window | 21% (organisation level; after the signal: 32%; n=59341) |
| Baseline 2: matched organisations without the signal | 0.3% (10034 control organisations) |
| Same organisations, same length of time just before the signal | 24% |
| Lift over random days | 1.55 (95% interval 1.52 to 1.58) |
| Lift over matched organisations | 116.14 (95% interval 99.82 to 135.12) |
| Lead time (signal to tender) | median 267.0 days; middle half 196.0 to 336.0; 97% at least 30 days ahead (n=19522) |
| Real tenders in scope | 924083; caught 32378 (3.5%); missed 891705 |
| Of those in Viran's dataset | 7417 in scope, 249 caught |

## What to tune: how far around the end date we look
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | [-120, 30] | 64421 | 28% (18009) | 2.8% (26056 of 924083) | 1.78 |
| balanced | 60 | 60453 | 32% (19522) | 3.5% (32378 of 924083) | 1.55 |
| wide | [-365, 90] | 56455 | 36% (20494) | 4.5% (41880 of 924083) | 1.35 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 60453 scoreable signals (need 30)
- PASS **hit rate**: 32%, 95% interval 32% to 33% (lower end must reach 10%)
- PASS **beats the same organisations on random days**: lift 1.55 (95% interval 1.52 to 1.58) over a baseline of 21%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 116.14 (95% interval 99.82 to 135.12) over a baseline of 0.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 1.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 267.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-04-24: before 34% (14222 of 42366), after 29% (5300 of 18087)

## Leakage
- Signals with any linked tender: 51357. Tender on or before the signal (and none after): 15452. Same procedure as the signal: 661. Share not ahead: 1.1%.
- Hits inside 7 days: 138 (0.7%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 152616.

## Out of time
- cut 2025-04-24: before 34% (14222 of 42366), after 29% (5300 of 18087). Holds.

## Organisations
- 24869 organisations in the signals, 24868 found as buyers in the corpus (24868 exact name, 0 by name inside name, 0 by key words, 0 by national id); 1 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2024-03-27: Miejski Zarząd Ulic i Mostów, Award notice: Dostawa betonu asfaltowego na warstwy ścieralne, warstwy wiążące, warstwy ścieralne – kolor czerwony poprzez odbiór samochodami Zamawiającego z wytwórni Wykonawcy. Term 12 months, ends 2025-02-27; not stated.. [source](https://ted.europa.eu/en/notice/-/detail/182602-2024)  
  **Predicted** If an award notice states the contract's end date and no renewal, expect the same buyer's new call in the same CPV group (first 4 digits) with the same title start between 6 months before and 2 months after that date. Window closes 2025-04-28.  
  **Happened** 2024-12-19, 267 days later: Miejski Zarząd Ulic i Mostów, Dostawa betonu asfaltowego na warstwy ścieralne, warstwy wiążące, warstwy ścieralne – kolor czerwony poprzez odbiór samochodami Zamawiającego z wytwórni Wykonawcy. [ted:780048-2024](https://ted.europa.eu/en/notice/-/detail/780048-2024)
- **Saw** 2024-07-04: Górnośląskie Centrum Medyczne im. prof. Leszka Gieca Śląskiego Uniwersytetu Medycznego w Katowicach, Award notice: Dostawa implantów chirurgii ogólnej i naczyniowej. Term 24 months, ends 2026-07-03; not stated.. [source](https://ted.europa.eu/en/notice/-/detail/399879-2024)  
  **Predicted** If an award notice states the contract's end date and no renewal, expect the same buyer's new call in the same CPV group (first 4 digits) with the same title start between 6 months before and 2 months after that date. Window closes 2026-09-01.  
  **Happened** 2026-01-27, 572 days later: Górnośląskie Centrum Medyczne im. prof. Leszka Gieca Śląskiego Uniwersytetu Medycznego w Katowicach, Dostawa implantów chirurgii ogólnej i naczyniowej. [ted:59033-2026](https://ted.europa.eu/en/notice/-/detail/59033-2026)
- **Saw** 2024-10-11: Zakład Gospodarki Odpadami Komunalnymi Spółka z ograniczoną odpowiedzialnością, Award notice: Odbiór i zagospodarowanie odpadów budowlanych o kodzie 17 01 07 oraz 17 01 01,  17 01 02, 17 01 03, 17 01 80, 17 08 02. Term 15 months, ends 2026-01-08; not stated.. [source](https://ted.europa.eu/en/notice/-/detail/615883-2024)  
  **Predicted** If an award notice states the contract's end date and no renewal, expect the same buyer's new call in the same CPV group (first 4 digits) with the same title start between 6 months before and 2 months after that date. Window closes 2026-03-09.  
  **Happened** 2025-09-12, 336 days later: Zakład Gospodarki Odpadami Komunalnymi Spółka z ograniczoną odpowiedzialnością, „Odbiór i zagospodarowanie odpadów o kodzie 19 12 12 (frakcja nadsitowa >80 mm) wytworzonych w Zakładzie Gospodarki Odpadami Komunalnymi Sp. z o.o. w Rzędowie”. [ted:595884-2025](https://ted.europa.eu/en/notice/-/detail/595884-2025)
- **Saw** 2024-11-07: 5 Wojskowy Szpital Kliniczny z Polikliniką SP ZOZ w Krakowie, Award notice: Dostawy leków. Term 12 months, ends 2025-10-01; not stated.. [source](https://ted.europa.eu/en/notice/-/detail/678874-2024)  
  **Predicted** If an award notice states the contract's end date and no renewal, expect the same buyer's new call in the same CPV group (first 4 digits) with the same title start between 6 months before and 2 months after that date. Window closes 2025-11-30.  
  **Happened** 2025-05-22, 196 days later: 5 Wojskowy Szpital Kliniczny z Polikliniką SP ZOZ w Krakowie, Dostawy leków. [ted:330421-2025](https://ted.europa.eu/en/notice/-/detail/330421-2025)
- **Saw** 2025-09-26: Wojewódzkie Wielospecjalistyczne Centrum Onkologii i Traumatologii im. M. Kopernika w Łodzi, Award notice: Postępowanie o udzielenie zamówienia publicznego o wartości powyżej 10 000 000 euro na dostawę niskoenergetycznego akceleratora radioterapeutycznego dla Zakładu Teleradioterapii Wojewódzkiego Wielospe. Term 5 months, ends 2026-02-20; not stated.. [source](https://ted.europa.eu/en/notice/-/detail/631748-2025)  
  **Predicted** If an award notice states the contract's end date and no renewal, expect the same buyer's new call in the same CPV group (first 4 digits) with the same title start between 6 months before and 2 months after that date. Window closes 2026-04-21.  
  **Happened** 2026-01-15, 111 days later: Wojewódzkie Wielospecjalistyczne Centrum Onkologii i Traumatologii im. M. Kopernika w Łodzi, Postępowanie o udzielenie zamówienia publicznego o wartości powyżej 10 000 000 euro na dostawę doposażenia 2 akceleratorów oraz tomografu do planowania radioterapii dla  dla Wojewódzkiego Wielospecjalistycznego Centrum Onkologii i Traumatologii im. M. Kopernika w Łodzi.. [ted:29358-2026](https://ted.europa.eu/en/notice/-/detail/29358-2026)

Signals with no tender (false alarms): 2023-06-08 Eesti Energia AS; 2024-09-13 Győr-Sopron-Ebenfurti Vasút Zártkörűen Működő Részvénytársaság; 2025-04-10 SPMS, EPE - Serviços Partilhados do Ministério da Saúde, EPE.
Tenders with no signal (misses): [ted:824547-2026](https://ted.europa.eu/en/notice/-/detail/824547-2026) 2026-11-27; [ted:824549-2026](https://ted.europa.eu/en/notice/-/detail/824549-2026) 2026-11-27; [ted:824552-2026](https://ted.europa.eu/en/notice/-/detail/824552-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
