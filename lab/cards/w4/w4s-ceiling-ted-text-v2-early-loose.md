# PARTIAL: Framework ceiling used up before the end of the term (TED text), round-1 object join

**Idea.** A buyer writes in a modification or direct-award notice that the maximum value or quantity of its framework is reached or used up. A framework with no headroom left must be tendered again early, before the end date an expiry tracker watches.
**Rule.** If a TED modification or direct-award notice says the framework's or contract's maximum value or quantity will be used up before the end of its term, expect the same buyer's new call in the same CPV group (first 4 digits) naming the same object within 365 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED modification notices, voluntary ex-ante notices and award notices without prior call (free-text reason fields), 2023-01-02 to 2026-11-27

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.45 (95% interval 0.86 to 2.43) over a baseline of 30%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 96 in the file, 50 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 44%: 22 of 50 (95% interval 31% to 58%) |
| Baseline 1: same organisations, random days away from the signal's own window | 30% (organisation level; after the signal: 44%; n=50) |
| Baseline 2: matched organisations without the signal | 2.8% (243 control organisations) |
| Same organisations, same length of time just before the signal | 32% |
| Lift over random days | 1.45 (95% interval 0.86 to 2.43) |
| Lift over matched organisations | 11.84 (95% interval 2.84 to 49.43) |
| Lead time (signal to tender) | median 103.0 days; middle half 27.0 to 239.8; 73% at least 30 days ahead (n=22) |
| Real tenders in scope | 8464; caught 67 (0.8%); missed 8397 |
| Of those in Viran's dataset | 113 in scope, 1 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 73 | 34% (25) | 0.5% (44 of 8464) | 1.66 |
| balanced | 365 | 50 | 44% (22) | 0.8% (67 of 8464) | 1.45 |
| wide | 540 | 35 | 51% (18) | 0.9% (80 of 8464) | 1.15 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 50 scoreable signals (need 30)
- PASS **hit rate**: 44%, 95% interval 31% to 58% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.45 (95% interval 0.86 to 2.43) over a baseline of 30%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 11.84 (95% interval 2.84 to 49.43) over a baseline of 2.8%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 103.0 days (need 30)
- PASS **holds after the cut date**: cut 2025-06-04: before 46% (16 of 35), after 40% (6 of 15)

## Leakage
- Signals with any linked tender: 45. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (4.5%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 96.

## Out of time
- cut 2025-06-04: before 46% (16 of 35), after 40% (6 of 15). Holds.

## Organisations
- 59 organisations in the signals, 59 found as buyers in the corpus (24 exact name, 0 by name inside name, 0 by key words, 35 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-02-08: Софийска вода АД, modification notice, phrase bg:XW: Доставка на течен хлор | ...грижа възложителят не е могъл да предвиди провеждайки процедурата в края на 2020 г., стойността на договора е изчерпана предсрочно. с оглед и на факта, че възложителят е в процес на обявяване на нова .... [source](https://ted.europa.eu/en/notice/-/detail/82294-2023)  
  **Predicted** If a TED modification or direct-award notice says the framework's or contract's maximum value or quantity will be used up before the end of its term, expect the same buyer's new call in the same CPV group (first 4 digits) naming the same object within 365 days. Window closes 2024-02-08.  
  **Happened** 2023-02-20, 12 days later: СОФИЙСКА ВОДА АД, Доставка на течен хлор. [ted:107371-2023](https://ted.europa.eu/en/notice/-/detail/107371-2023)
- **Saw** 2023-04-26: Javno podjetje KOMUNALA Idrija d.o.o., modification notice, phrase sl:XW: LETNO VZDRŽEVANJE GOSPODARSKE JAVNE INFRASTRUKTURE IN IZVEDBA NOVOGRADENJ NA OBMOČJU OBČINE IDRIJA V LETIH 2022 IN 2023 | ...o dodatnih storitvah. naročnik potrebuje dodatne storitve; prvotna vrednost okvirnega sporazuma se je bližala izčrpanju pred iztekom obdobja. [source](https://ted.europa.eu/en/notice/-/detail/248361-2023)  
  **Predicted** If a TED modification or direct-award notice says the framework's or contract's maximum value or quantity will be used up before the end of its term, expect the same buyer's new call in the same CPV group (first 4 digits) naming the same object within 365 days. Window closes 2024-04-25.  
  **Happened** 2023-07-28, 93 days later: Javno podjetje KOMUNALA Idrija d.o.o., Letno vzdrževanje cest in ostalih javnih površin v Občini Idrija v obdobju od 1.1.2024 do 31.12.2026. [ted:460276-2023](https://ted.europa.eu/en/notice/-/detail/460276-2023)
- **Saw** 2024-04-18: Gerencia de Fraternidad Muprespa - Mútua Colaboradora con la Seguridad Social nº 275, modification notice, phrase es:XS: Contratación de los servicios de apoyo al traslado de los trabajadores pertenecientes a la plantilla de empresas asociad | ... que ha repercutido con un aumento del flujo de pacientes en todas sus unidades especializadas, provocando el agotamiento anticipado del pr. [source](https://ted.europa.eu/en/notice/-/detail/231811-2024)  
  **Predicted** If a TED modification or direct-award notice says the framework's or contract's maximum value or quantity will be used up before the end of its term, expect the same buyer's new call in the same CPV group (first 4 digits) naming the same object within 365 days. Window closes 2025-04-18.  
  **Happened** 2024-05-13, 25 days later: Gerencia de Fraternidad Muprespa - Mútua Colaboradora con la Seguridad Social nº 275, Contratación de los servicios de apoyo al traslado de los trabajadores pertenecientes a la plantilla de empresas asociadas a FRATERNIDAD-MUPRESPA y sus acompañantes.. [ted:278555-2024](https://ted.europa.eu/en/notice/-/detail/278555-2024)
- **Saw** 2025-05-21: ОБЩИНА БЛАГОЕВГРАД, modification notice, phrase bg:XS: ,,Текущ ремонт по Обособени позиции: Обособена позиция №1 Ремонт на тротоари, бордюри, асфалтови настилки и пътища на зе | ...-6/06.01.25 г. не е изтекъл,но максималния финансов ресурс за изпълнение на дейностите, предмет на договора,е изчерпан,поради което е налиц. [source](https://ted.europa.eu/en/notice/-/detail/328940-2025)  
  **Predicted** If a TED modification or direct-award notice says the framework's or contract's maximum value or quantity will be used up before the end of its term, expect the same buyer's new call in the same CPV group (first 4 digits) naming the same object within 365 days. Window closes 2026-05-21.  
  **Happened** 2026-02-23, 278 days later: ОБЩИНА БЛАГОЕВГРАД, „Текущ ремонт по поддържане на улици, подпорни стени, алеи и други обществени пространства на територията на Община Благоевград по обособени позиции:. [ted:125129-2026](https://ted.europa.eu/en/notice/-/detail/125129-2026)
- **Saw** 2025-11-27: Kiskunsági Víziközmű-Szolgáltató Korlátolt Felelősségű Társaság, modification notice, phrase hu:H2: Polielektrolit beszerzése 4 részben | ... vált szükségessé, tekintettel arra, hogy a szerződésben meghatározott keretmennyiség a tervezettnél korábban kimerülne az előre nem tervezhető és látható igénybevétele miatt. vevő már 52 000 kg polie.... [source](https://ted.europa.eu/en/notice/-/detail/786688-2025)  
  **Predicted** If a TED modification or direct-award notice says the framework's or contract's maximum value or quantity will be used up before the end of its term, expect the same buyer's new call in the same CPV group (first 4 digits) naming the same object within 365 days. Window closes 2026-11-27.  
  **Happened** 2026-07-24, 239 days later: Soproni Vízmű Zártkörűen Működő Részvénytársaság, Polielektrolit beszerzése 6 részben. [ted:514577-2026](https://ted.europa.eu/en/notice/-/detail/514577-2026)

Signals with no tender (false alarms): 2023-03-17 atih; 2024-06-07 Nemzeti Koncessziós Iroda; 2025-06-04 Magyar Közút Nonprofit Zártkörűen Működő Részvénytársaság.
Tenders with no signal (misses): [ted:824626-2026](https://ted.europa.eu/en/notice/-/detail/824626-2026) 2026-11-27; [ted:824781-2026](https://ted.europa.eu/en/notice/-/detail/824781-2026) 2026-11-27; [ted:824930-2026](https://ted.europa.eu/en/notice/-/detail/824930-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
