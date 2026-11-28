# PARTIAL: A medical tender ends with no winner

**Idea.** A tender that ends without a winner (cancelled, no offers, all offers rejected, budget too small) leaves the need in place, so the buyer comes back with a new call.
**Rule.** If a buyer's medical result notice (CPV 33) reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) within 180 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED result notices (eForms) in which no lot got a winner

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.28 (95% interval 1.25 to 1.31) over a baseline of 60%; need 1.5 with the lower end above 1.2); fails: lead time (median 17.0 days (need 30))

| | |
|---|---|
| Signals | 6959 in the file, 6959 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 77%: 5350 of 6959 (95% interval 76% to 78%) |
| Baseline 1: same organisations, random days away from the signal's own window | 60% (organisation level; after the signal: 77%; n=6959) |
| Baseline 2: matched organisations without the signal | 17% (3421 control organisations) |
| Same organisations, same length of time just before the signal | 77% |
| Lift over random days | 1.28 (95% interval 1.25 to 1.31) |
| Lift over matched organisations | 4.45 (95% interval 4.22 to 4.70) |
| Lead time (signal to tender) | median 17.0 days; middle half 6.0 to 43.0; 33% at least 30 days ahead (n=5350) |
| Real tenders in scope | 125539; caught 22775 (18%); missed 102764 |
| Of those in Viran's dataset | 2490 in scope, 405 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 90 | 6959 | 68% (4746) | 12% (15440 of 125539) | 1.36 |
| balanced | 180 | 6959 | 77% (5350) | 18% (22775 of 125539) | 1.28 |
| wide | 365 | 3984 | 86% (3413) | 23% (29422 of 125539) | 1.19 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 6959 scoreable signals (need 30)
- PASS **hit rate**: 77%, 95% interval 76% to 78% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.28 (95% interval 1.25 to 1.31) over a baseline of 60%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 4.45 (95% interval 4.22 to 4.70) over a baseline of 17%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0.1% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- FAIL **lead time**: median 17.0 days (need 30)
- PASS **holds after the cut date**: cut 2026-01-26: before 77% (3776 of 4877), after 76% (1574 of 2082)

## Leakage
- Signals with any linked tender: 5836. Tender on or before the signal (and none after): 0. Same procedure as the signal: 93. Share not ahead: 0.1%.
- Hits inside 7 days: 1508 (28%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 6959.

## Out of time
- cut 2026-01-26: before 77% (3776 of 4877), after 76% (1574 of 2082). Holds.

## Organisations
- 1458 organisations in the signals, 1458 found as buyers in the corpus (1458 exact name, 0 by name inside name, 0 by key words, 0 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2025-02-19: INSTITUTUL DE BOLI CARDIOVASCULARE TIMISOARA, Result notice with no winner: Materiale sanitare specifice procedurilor de cardiologie intervențională. [source](https://ted.europa.eu/en/notice/-/detail/112679-2025)  
  **Predicted** If a buyer's medical result notice (CPV 33) reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) within 180 days. Window closes 2025-08-18.  
  **Happened** 2025-02-25, 6 days later: INSTITUTUL DE BOLI CARDIOVASCULARE TIMISOARA, Dispozitive cardiace electronice implantabile. [ted:125038-2025](https://ted.europa.eu/en/notice/-/detail/125038-2025)
- **Saw** 2025-08-25: МЕДИЦИНСКИ УНИВЕРСИТЕТ, Result notice with no winner: „Доставка на апаратура и оборудване за нуждите на Факултет по дентална медицина при Медицински университет – София по 5 обособени позиции”. [source](https://ted.europa.eu/en/notice/-/detail/552898-2025)  
  **Predicted** If a buyer's medical result notice (CPV 33) reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) within 180 days. Window closes 2026-02-21.  
  **Happened** 2025-09-11, 17 days later: МЕДИЦИНСКИ УНИВЕРСИТЕТ-ВАРНА "ПРОФ. Д-Р ПАРАСКЕВ ИВ.СТОЯНОВ", Доставка на китове, уреди за измерване на физически показатели и консумативи за нуждите на Медицински университет – Варна, по три обособени позиции. [ted:592772-2025](https://ted.europa.eu/en/notice/-/detail/592772-2025)
- **Saw** 2025-11-25: МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ - ШУМЕН АД, Result notice with no winner: „Периодична доставка на лекарствени продукти от анатомо-терапевтична група А за нуждите на “МБАЛ - ШУМЕН” АД по обособени позиции”. [source](https://ted.europa.eu/en/notice/-/detail/782128-2025)  
  **Predicted** If a buyer's medical result notice (CPV 33) reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) within 180 days. Window closes 2026-05-24.  
  **Happened** 2025-11-27, 2 days later: МНОГОПРОФИЛНА БОЛНИЦА ЗА АКТИВНО ЛЕЧЕНИЕ - ШУМЕН АД, „Периодична доставка на лекарствени продукти за нуждите на “МБАЛ - ШУМЕН” АД по обособени позиции”. [ted:789314-2025](https://ted.europa.eu/en/notice/-/detail/789314-2025)
- **Saw** 2025-12-16: Milickie Centrum Medyczne Spółka z ograniczoną odpowiedzialnością w restrukturyzacji, Result notice with no winner: Laser okulistyczny zintegrowany z lampą typu Haag-Streit do laseroterapii siatkówki. [source](https://ted.europa.eu/en/notice/-/detail/834918-2025)  
  **Predicted** If a buyer's medical result notice (CPV 33) reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) within 180 days. Window closes 2026-06-14.  
  **Happened** 2026-01-28, 43 days later: Milickie Centrum Medyczne Spółka z ograniczoną odpowiedzialnością W RESTRUKTURYZACJI, Dostawa  sprzętu  i aparatury  medycznej do  diagnostyki  i leczenia chorób układu krążenia  dla  Milickiego Centrum Medycznego w Miliczu. [ted:63553-2026](https://ted.europa.eu/en/notice/-/detail/63553-2026)
- **Saw** 2026-03-23: Uniwersytet Przyrodniczy we Wrocławiu, Result notice with no winner: Sukcesywna dostawa materiałów laboratoryjnych z podziałem na 3 części:
CZĘŚĆ nr 1 – Szklane wyroby laboratoryjne
CZĘŚĆ nr 2 – Plastikowe wyroby laboratoryjne cz. [source](https://ted.europa.eu/en/notice/-/detail/196572-2026)  
  **Predicted** If a buyer's medical result notice (CPV 33) reports no winner in any lot, expect a new call from the same buyer in the same CPV class (first 4 digits) within 180 days. Window closes 2026-09-19.  
  **Happened** 2026-06-30, 99 days later: Uniwersytet Przyrodniczy we Wrocławiu, Sukcesywna dostawa materiałów laboratoryjnych z podziałem na 2 części:
CZĘŚĆ nr 1 – Szklane wyroby laboratoryjne
CZĘŚĆ nr 2 – Plastikowe wyroby laboratoryjne. [ted:449023-2026](https://ted.europa.eu/en/notice/-/detail/449023-2026)

Signals with no tender (false alarms): 2025-01-02 Rządowa Agencja Rezerw Strategicznych; 2025-07-25 Fakultní nemocnice Bulovka; 2026-01-14 ASL 1 -  AVEZZANO-SULMONA-L'AQUILA.
Tenders with no signal (misses): [ted:824547-2026](https://ted.europa.eu/en/notice/-/detail/824547-2026) 2026-11-27; [ted:824560-2026](https://ted.europa.eu/en/notice/-/detail/824560-2026) 2026-11-27; [ted:824618-2026](https://ted.europa.eu/en/notice/-/detail/824618-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
