# PARTIAL: The framework ran out of money before it ran out of time (TED notice text)

**Idea.** A buyer writes in a modification or direct-award notice that the maximum value or quantity of its framework is reached or used up. A framework with no headroom left must be tendered again early, before the end date an expiry tracker watches.
**Rule.** If a TED modification or direct-award notice says the framework's or contract's maximum value or quantity is reached or used up, expect the same buyer's new call in the same CPV group (first 4 digits) naming the same object within 365 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED modification notices, voluntary ex-ante notices and award notices without prior call (free-text reason fields), 2023-01-02 to 2026-11-27

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.15 (95% interval 0.87 to 1.52) over a baseline of 35%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 217 in the file, 157 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 41%: 64 of 157 (95% interval 33% to 49%) |
| Baseline 1: same organisations, random days away from the signal's own window | 35% (organisation level; after the signal: 41%; n=157) |
| Baseline 2: matched organisations without the signal | 5.3% (608 control organisations) |
| Same organisations, same length of time just before the signal | 38% |
| Lift over random days | 1.15 (95% interval 0.87 to 1.52) |
| Lift over matched organisations | 7.25 (95% interval 3.73 to 14.10) |
| Lead time (signal to tender) | median 87.5 days; middle half 25.0 to 227.2; 70% at least 30 days ahead (n=64) |
| Real tenders in scope | 36158; caught 291 (0.8%); missed 35867 |
| Of those in Viran's dataset | 213 in scope, 2 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 192 | 30% (58) | 0.5% (179 of 36158) | 1.32 |
| balanced | 365 | 157 | 41% (64) | 0.8% (291 of 36158) | 1.15 |
| wide | 540 | 135 | 44% (60) | 1.1% (385 of 36158) | 1.04 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 157 scoreable signals (need 30)
- PASS **hit rate**: 41%, 95% interval 33% to 49% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.15 (95% interval 0.87 to 1.52) over a baseline of 35%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 7.25 (95% interval 3.73 to 14.10) over a baseline of 5.3%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 87.5 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-07: before 39% (43 of 110), after 45% (21 of 47)

## Leakage
- Signals with any linked tender: 105. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 5 (7.8%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 217.

## Out of time
- cut 2025-01-07: before 39% (43 of 110), after 45% (21 of 47). Holds.

## Organisations
- 161 organisations in the signals, 161 found as buyers in the corpus (54 exact name, 0 by name inside name, 0 by key words, 107 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-02-08: Софийска вода АД, modification notice, phrase bg:XW: Доставка на течен хлор | ...грижа възложителят не е могъл да предвиди провеждайки процедурата в края на 2020 г., стойността на договора е изчерпана предсрочно. с оглед и на факта, че възложителят е в процес на обявяване на нова .... [source](https://ted.europa.eu/en/notice/-/detail/82294-2023)  
  **Predicted** If a TED modification or direct-award notice says the framework's or contract's maximum value or quantity is reached or used up, expect the same buyer's new call in the same CPV group (first 4 digits) naming the same object within 365 days. Window closes 2024-02-08.  
  **Happened** 2023-02-20, 12 days later: СОФИЙСКА ВОДА АД, Доставка на течен хлор. [ted:107371-2023](https://ted.europa.eu/en/notice/-/detail/107371-2023)
- **Saw** 2023-03-13: Director Gerente de FREMAP, modification notice, phrase es:XW: Contratación del servicio de representación procesal y de defensa jurídica de aquellos procedimientos judiciales de pres | ...l contrato. estimando que se sigan derivando al despacho externo el mismo número de asuntos, estimamos que se agotará el crédito en aproxim. [source](https://ted.europa.eu/en/notice/-/detail/150153-2023)  
  **Predicted** If a TED modification or direct-award notice says the framework's or contract's maximum value or quantity is reached or used up, expect the same buyer's new call in the same CPV group (first 4 digits) naming the same object within 365 days. Window closes 2024-03-12.  
  **Happened** 2023-04-07, 25 days later: Director Gerente de FREMAP, Contratación del servicio de representación procesal y de defensa jurídica de aquellos procedimientos judiciales de prestaciones en que FREMAP, Mutua Colaboradora con la Seguridad Social nº 61 sea parte, en Gijón, Zaragoza, La Rioja, Bizkaia, Lanzarote, Málaga, Badajoz, Cáceres, Zamora y Álava. [ted:209815-2023](https://ted.europa.eu/en/notice/-/detail/209815-2023)
- **Saw** 2023-07-24: Europe’s Rail Joint Undertaking (EU-RAIL), modification notice, phrase en:RS: Strategic Support to the Shift2Rail Joint Undertaking – Provision of Services to the S2R JU in the fields of Lot 1 – Str | ...info_modifications/additional_need: the maximum amount of the fwc has been reached and the work performed to support the eu-rail in the fie. [source](https://ted.europa.eu/en/notice/-/detail/447107-2023)  
  **Predicted** If a TED modification or direct-award notice says the framework's or contract's maximum value or quantity is reached or used up, expect the same buyer's new call in the same CPV group (first 4 digits) naming the same object within 365 days. Window closes 2024-07-23.  
  **Happened** 2024-03-07, 227 days later: SESAR3 Joint Undertaking, Legal and operational support to data protection activities. [ted:140312-2024](https://ted.europa.eu/en/notice/-/detail/140312-2024)
- **Saw** 2024-04-05: Miasto Poznań - Urząd Miasta Poznania, modification notice, phrase pl:XW: Odbiór, transport i zagospodarowanie odpadów z nieruchomości położonych na terenie Miasta Poznania | ...changereason/reasondescription: konieczność zmiany umowy nastąpiła w związku z wyczerpywaniem się całkowitej wartości umowy uwzględniającej opcję oraz waloryzacj. [source](https://ted.europa.eu/en/notice/-/detail/201254-2024)  
  **Predicted** If a TED modification or direct-award notice says the framework's or contract's maximum value or quantity is reached or used up, expect the same buyer's new call in the same CPV group (first 4 digits) naming the same object within 365 days. Window closes 2025-04-05.  
  **Happened** 2024-06-26, 82 days later: Miasto Poznań - Urząd Miasta Poznania, Odbiór, transport i zagospodarowanie odpadów z nieruchomości będących w zorganizowanym przez Miasto Poznań systemie odbioru odpadów komunalnych w ramach Sektora II – Jeżyce. [ted:377497-2024](https://ted.europa.eu/en/notice/-/detail/377497-2024)
- **Saw** 2025-05-21: ОБЩИНА БЛАГОЕВГРАД, modification notice, phrase bg:XS: ,,Текущ ремонт по Обособени позиции: Обособена позиция №1 Ремонт на тротоари, бордюри, асфалтови настилки и пътища на зе | ...-6/06.01.25 г. не е изтекъл,но максималния финансов ресурс за изпълнение на дейностите, предмет на договора,е изчерпан,поради което е налиц. [source](https://ted.europa.eu/en/notice/-/detail/328940-2025)  
  **Predicted** If a TED modification or direct-award notice says the framework's or contract's maximum value or quantity is reached or used up, expect the same buyer's new call in the same CPV group (first 4 digits) naming the same object within 365 days. Window closes 2026-05-21.  
  **Happened** 2026-02-23, 278 days later: ОБЩИНА БЛАГОЕВГРАД, „Текущ ремонт по поддържане на улици, подпорни стени, алеи и други обществени пространства на територията на Община Благоевград по обособени позиции:. [ted:125129-2026](https://ted.europa.eu/en/notice/-/detail/125129-2026)

Signals with no tender (false alarms): 2023-01-03 Nemzeti Kommunikációs Hivatal; 2023-10-27 СТОЛИЧНА ОБЩИНА; 2024-12-13 Die Autobahn des Bundes GmbH.
Tenders with no signal (misses): [ted:824566-2026](https://ted.europa.eu/en/notice/-/detail/824566-2026) 2026-11-27; [ted:824626-2026](https://ted.europa.eu/en/notice/-/detail/824626-2026) 2026-11-27; [ted:824705-2026](https://ted.europa.eu/en/notice/-/detail/824705-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
