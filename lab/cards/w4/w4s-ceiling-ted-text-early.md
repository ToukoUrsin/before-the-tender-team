# PARTIAL: Framework ceiling used up (TED text), reached before the planned end only

**Idea.** A buyer writes in a modification or direct-award notice that the maximum value or quantity of its framework is reached or used up. A framework with no headroom left must be tendered again early, before the end date an expiry tracker watches. Variant: only notices that say in words that the ceiling is reached before the planned end of the term.
**Rule.** If a TED modification or direct-award notice says the framework's or contract's maximum value or quantity is reached or used up, expect the same buyer's new call in the same CPV group (first 4 digits) naming the same object within 365 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED modification notices, voluntary ex-ante notices and award notices without prior call (free-text reason fields), 2023-01-02 to 2026-11-27

**Verdict: PARTIAL.** fails: enough signals (28 scoreable signals (need 30)); fails: beats the same organisations on random days (lift 1.92 (95% interval 0.94 to 3.91) over a baseline of 25%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 49 in the file, 28 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 50%: 14 of 28 (95% interval 33% to 67%) |
| Baseline 1: same organisations, random days away from the signal's own window | 25% (organisation level; after the signal: 50%; n=28) |
| Baseline 2: matched organisations without the signal | 3.6% (167 control organisations) |
| Same organisations, same length of time just before the signal | 32% |
| Lift over random days | 1.92 (95% interval 0.94 to 3.91) |
| Lift over matched organisations | 9.67 (95% interval 1.95 to 47.90) |
| Lead time (signal to tender) | median 110.0 days; middle half 27.0 to 268.5; 71% at least 30 days ahead (n=14) |
| Real tenders in scope | 6832; caught 39 (0.6%); missed 6793 |
| Of those in Viran's dataset | 97 in scope, 0 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 42 | 38% (16) | 0.4% (26 of 6832) | 1.63 |
| balanced | 365 | 28 | 50% (14) | 0.6% (39 of 6832) | 1.92 |
| wide | 540 | 21 | 62% (13) | 0.7% (45 of 6832) | 1.58 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- FAIL **enough signals**: 28 scoreable signals (need 30)
- PASS **hit rate**: 50%, 95% interval 33% to 67% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.92 (95% interval 0.94 to 3.91) over a baseline of 25%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 9.67 (95% interval 1.95 to 47.90) over a baseline of 3.6%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 110.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-03-11: before 50% (9 of 18), after 50% (5 of 10)

## Leakage
- Signals with any linked tender: 27. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 0 (0%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 49.

## Out of time
- cut 2025-03-11: before 50% (9 of 18), after 50% (5 of 10). Holds.

## Organisations
- 36 organisations in the signals, 36 found as buyers in the corpus (14 exact name, 0 by name inside name, 0 by key words, 22 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-01-16: Община Варна, modification notice, phrase bg:XW: „Доставка на мляко и млечни продукти за приготвяне на храна за децата от неорганизирания контингент – деца в детските ку | ...по обществена поръчка с уникален номер 0081-2022-0045. да се чете: член 4. (4.1) договорът влиза в сила след изчерпване на финансовия ресур. [source](https://ted.europa.eu/en/notice/-/detail/27218-2023)  
  **Predicted** If a TED modification or direct-award notice says the framework's or contract's maximum value or quantity is reached or used up, expect the same buyer's new call in the same CPV group (first 4 digits) naming the same object within 365 days. Window closes 2024-01-16.  
  **Happened** 2023-09-13, 240 days later: ОБЩИНА ВАРНА, „Доставка чрез покупка на хранителни продукти за приготвяне на храна за децата от неорганизирания контингент ....по обособени позиции”. [ted:552280-2023](https://ted.europa.eu/en/notice/-/detail/552280-2023)
- **Saw** 2023-02-08: Софийска вода АД, modification notice, phrase bg:XW: Доставка на течен хлор | ...грижа възложителят не е могъл да предвиди провеждайки процедурата в края на 2020 г., стойността на договора е изчерпана предсрочно. с оглед и на факта, че възложителят е в процес на обявяване на нова .... [source](https://ted.europa.eu/en/notice/-/detail/82294-2023)  
  **Predicted** If a TED modification or direct-award notice says the framework's or contract's maximum value or quantity is reached or used up, expect the same buyer's new call in the same CPV group (first 4 digits) naming the same object within 365 days. Window closes 2024-02-08.  
  **Happened** 2023-02-20, 12 days later: СОФИЙСКА ВОДА АД, Доставка на течен хлор. [ted:107371-2023](https://ted.europa.eu/en/notice/-/detail/107371-2023)
- **Saw** 2023-04-26: Javno podjetje KOMUNALA Idrija d.o.o., modification notice, phrase sl:XW: LETNO VZDRŽEVANJE GOSPODARSKE JAVNE INFRASTRUKTURE IN IZVEDBA NOVOGRADENJ NA OBMOČJU OBČINE IDRIJA V LETIH 2022 IN 2023 | ...o dodatnih storitvah. naročnik potrebuje dodatne storitve; prvotna vrednost okvirnega sporazuma se je bližala izčrpanju pred iztekom obdobja. [source](https://ted.europa.eu/en/notice/-/detail/248361-2023)  
  **Predicted** If a TED modification or direct-award notice says the framework's or contract's maximum value or quantity is reached or used up, expect the same buyer's new call in the same CPV group (first 4 digits) naming the same object within 365 days. Window closes 2024-04-25.  
  **Happened** 2023-07-28, 93 days later: Javno podjetje KOMUNALA Idrija d.o.o., Letno vzdrževanje cest in ostalih javnih površin v Občini Idrija v obdobju od 1.1.2024 do 31.12.2026. [ted:460276-2023](https://ted.europa.eu/en/notice/-/detail/460276-2023)
- **Saw** 2024-04-18: Gerencia de Fraternidad Muprespa - Mútua Colaboradora con la Seguridad Social nº 275, modification notice, phrase es:XS: Contratación de los servicios de apoyo al traslado de los trabajadores pertenecientes a la plantilla de empresas asociad | ... que ha repercutido con un aumento del flujo de pacientes en todas sus unidades especializadas, provocando el agotamiento anticipado del pr. [source](https://ted.europa.eu/en/notice/-/detail/231811-2024)  
  **Predicted** If a TED modification or direct-award notice says the framework's or contract's maximum value or quantity is reached or used up, expect the same buyer's new call in the same CPV group (first 4 digits) naming the same object within 365 days. Window closes 2025-04-18.  
  **Happened** 2024-05-13, 25 days later: Gerencia de Fraternidad Muprespa - Mútua Colaboradora con la Seguridad Social nº 275, Contratación de los servicios de apoyo al traslado de los trabajadores pertenecientes a la plantilla de empresas asociadas a FRATERNIDAD-MUPRESPA y sus acompañantes.. [ted:278555-2024](https://ted.europa.eu/en/notice/-/detail/278555-2024)
- **Saw** 2025-07-09: sihtasutus Põhja-Eesti Regionaalhaigla, modification notice, phrase et:XW: Microsoft litsentid ja tugiteenus | ... planeeritavusega. microsoft 365 e3 litsentside kolmeaastane maksumus ületab algselt hinnatud summa, mistõttu täitub lepingu rahaline maht üle aasta varem planeeritud perioodist. suurendamine tuleneb .... [source](https://ted.europa.eu/en/notice/-/detail/447594-2025)  
  **Predicted** If a TED modification or direct-award notice says the framework's or contract's maximum value or quantity is reached or used up, expect the same buyer's new call in the same CPV group (first 4 digits) naming the same object within 365 days. Window closes 2026-07-09.  
  **Happened** 2026-04-24, 289 days later: sihtasutus Põhja-Eesti Regionaalhaigla, Microsoft litsentsid. [ted:283649-2026](https://ted.europa.eu/en/notice/-/detail/283649-2026)

Signals with no tender (false alarms): 2023-03-17 atih; 2023-11-03 etablissement Français du Sang; 2024-09-04 Technická univerzita v Košiciach.
Tenders with no signal (misses): [ted:824626-2026](https://ted.europa.eu/en/notice/-/detail/824626-2026) 2026-11-27; [ted:824930-2026](https://ted.europa.eu/en/notice/-/detail/824930-2026) 2026-11-27; [ted:825483-2026](https://ted.europa.eu/en/notice/-/detail/825483-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
