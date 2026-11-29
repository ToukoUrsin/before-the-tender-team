# PARTIAL: Framework ceiling used up (TED text), frameworks and stated maximums only

**Idea.** A buyer writes in a modification or direct-award notice that the maximum value or quantity of its framework is reached or used up. A framework with no headroom left must be tendered again early, before the end date an expiry tracker watches. Variant: only framework agreements and contracts with a stated maximum; one-off contracts dropped.
**Rule.** If a TED modification or direct-award notice says the framework's or contract's maximum value or quantity is reached or used up, expect the same buyer's new call in the same CPV group (first 4 digits) naming the same object within 365 days.
**Kind of demand.** re-tender. **Join.** same organisation plus the rule. **Source.** TED modification notices, voluntary ex-ante notices and award notices without prior call (free-text reason fields), 2023-01-02 to 2026-11-27

**Verdict: PARTIAL.** fails: beats the same organisations on random days (lift 1.28 (95% interval 0.81 to 2.02) over a baseline of 25%; need 1.5 with the lower end above 1.2)

| | |
|---|---|
| Signals | 141 in the file, 95 can be scored (window closed, source link present, inside the corpus) |
| A matching tender followed | 32%: 30 of 95 (95% interval 23% to 41%) |
| Baseline 1: same organisations, random days away from the signal's own window | 25% (organisation level; after the signal: 32%; n=95) |
| Baseline 2: matched organisations without the signal | 2.5% (409 control organisations) |
| Same organisations, same length of time just before the signal | 29% |
| Lift over random days | 1.28 (95% interval 0.81 to 2.02) |
| Lift over matched organisations | 10.52 (95% interval 3.26 to 33.91) |
| Lead time (signal to tender) | median 69.5 days; middle half 30.0 to 146.8; 73% at least 30 days ahead (n=30) |
| Real tenders in scope | 18853; caught 113 (0.6%); missed 18740 |
| Of those in Viran's dataset | 157 in scope, 0 caught |

## What to tune: how long we wait for the new call
Fewer false alarms: shorten the window: only tenders that come soon count, so fewer predictions stay open and unconfirmed. Fewer misses: widen the window: wait longer for the tender.

| Setting | Knob | Predictions | Came true | Share of tenders caught | Lift over random days |
|---|---|---|---|---|---|
| cautious | 180 | 124 | 28% (35) | 0.4% (76 of 18853) | 1.70 |
| balanced | 365 | 95 | 32% (30) | 0.6% (113 of 18853) | 1.28 |
| wide | 540 | 80 | 36% (29) | 0.8% (141 of 18853) | 1.04 |

## Checks
- PASS **complete signal list**: every signal the source issued, hits and non-hits
- PASS **complete tender list**: tender corpus covers the whole period
- PASS **enough signals**: 95 scoreable signals (need 30)
- PASS **hit rate**: 32%, 95% interval 23% to 41% (lower end must reach 10%)
- FAIL **beats the same organisations on random days**: lift 1.28 (95% interval 0.81 to 2.02) over a baseline of 25%; need 1.5 with the lower end above 1.2
- PASS **beats matched organisations without the signal**: lift 10.52 (95% interval 3.26 to 33.91) over a baseline of 2.5%; need 1.5 with the lower end above 1.2
- PASS **signal dates are public dates**: every date is the day the signal was public
- PASS **signal really ahead of the tender**: 0% of linked signals have their only tender on or before the signal or in the same procedure (limit 10%)
- PASS **lead time**: median 69.5 days (need 30)
- PASS **holds after the cut date**: cut 2025-01-07: before 29% (19 of 66), after 38% (11 of 29)

## Leakage
- Signals with any linked tender: 59. Tender on or before the signal (and none after): 0. Same procedure as the signal: 0. Share not ahead: 0%.
- Hits inside 7 days: 1 (3.3%). Signals dated by an archive copy or an estimate: 0. Signals that are themselves tender-portal notices: 141.

## Out of time
- cut 2025-01-07: before 29% (19 of 66), after 38% (11 of 29). Holds.

## Organisations
- 98 organisations in the signals, 98 found as buyers in the corpus (42 exact name, 0 by name inside name, 0 by key words, 56 by national id); 0 not found.

## Examples: what we saw, what we predicted, what happened
- **Saw** 2023-02-27: INSTITUTUL CLINIC FUNDENI, result notice, phrase ro:XS: Diverse medicamente | ... a fost atisa cantitatea maxima estimata; produse nou intrate in schemele de tratament ; din cauza stocurilor epuizate;imposibilitatea desfasurarii activitatilor medicale.... [source](https://ted.europa.eu/en/notice/-/detail/119290-2023)  
  **Predicted** If a TED modification or direct-award notice says the framework's or contract's maximum value or quantity is reached or used up, expect the same buyer's new call in the same CPV group (first 4 digits) naming the same object within 365 days. Window closes 2024-02-27.  
  **Happened** 2023-03-28, 29 days later: INSTITUTUL CLINIC FUNDENI, Diverse medicamente-PN Oncologie. [ted:183790-2023](https://ted.europa.eu/en/notice/-/detail/183790-2023)
- **Saw** 2023-06-27: Spitalul Clinic de Pneumoftiziologie Victor Babes Craiova, modification notice, phrase ro:XS: Acord - cadru furnizare reactivi laborator | ...rin care se solicita aprovizionarea spitalului in regim de urgenta cu reactivi pentru analizele pacientilor;- epuizarea cantitatilor maxime prevazute in acordurile cadru de furnizare de reactivi atrib.... [source](https://ted.europa.eu/en/notice/-/detail/382025-2023)  
  **Predicted** If a TED modification or direct-award notice says the framework's or contract's maximum value or quantity is reached or used up, expect the same buyer's new call in the same CPV group (first 4 digits) naming the same object within 365 days. Window closes 2024-06-26.  
  **Happened** 2024-04-03, 281 days later: Spitalul Clinic de Pneumoftiziologie Victor Babes Craiova, ACORD CADRU FURNIZARE REACTIVI DE LABORATOR. [ted:195668-2024](https://ted.europa.eu/en/notice/-/detail/195668-2024)
- **Saw** 2024-10-07: Magyar Közút Nonprofit Zártkörűen Működő Részvénytársaság, modification notice, phrase hu:XS: Téli- és nyári adapterek, gépek karbantartása | ...changereason/reasondescription: a keretösszeg kimerülése okán annak emelése történt nettó 54.950.000 ft-tal. a keretösszeg ilyen mértékű.... [source](https://ted.europa.eu/en/notice/-/detail/600851-2024)  
  **Predicted** If a TED modification or direct-award notice says the framework's or contract's maximum value or quantity is reached or used up, expect the same buyer's new call in the same CPV group (first 4 digits) naming the same object within 365 days. Window closes 2025-10-07.  
  **Happened** 2025-02-24, 140 days later: Magyar Közút Nonprofit Zártkörűen Működő Részvénytársaság, Téli- és nyári adapterek, gépek karbantartása 2025. [ted:122789-2025](https://ted.europa.eu/en/notice/-/detail/122789-2025)
- **Saw** 2024-12-04: Moravskoslezský kraj, modification notice, phrase cs:XS: Centrální pojištění nemovitého, movitého majetku, vozidel a odpovědnosti kraje a jeho organizací | ...okoupení limitu pojistného plnění pro pojistné nebezpečí povodeň a záplava ve výši 100 mil. kč, a to z důvodu vyčerpání sjednaného limitu plnění pro uvedené pojist. [source](https://ted.europa.eu/en/notice/-/detail/739683-2024)  
  **Predicted** If a TED modification or direct-award notice says the framework's or contract's maximum value or quantity is reached or used up, expect the same buyer's new call in the same CPV group (first 4 digits) naming the same object within 365 days. Window closes 2025-12-04.  
  **Happened** 2024-12-20, 16 days later: Moravskoslezský kraj, Centrální pojištění nemovitého, movitého majetku a obecné odpovědnosti kraje a jeho příspěvkových organizací. [ted:783763-2024](https://ted.europa.eu/en/notice/-/detail/783763-2024)
- **Saw** 2025-10-31: Gerencia Sector Sanitario de Zaragoza 3, modification notice, phrase es:RS: Suministro de material diverso sanitario | ...changereason/reasondescription: los suministros alcanzarán previsiblemente el importe máximo previsto antes de la finalización del plazo d.... [source](https://ted.europa.eu/en/notice/-/detail/720530-2025)  
  **Predicted** If a TED modification or direct-award notice says the framework's or contract's maximum value or quantity is reached or used up, expect the same buyer's new call in the same CPV group (first 4 digits) naming the same object within 365 days. Window closes 2026-10-31.  
  **Happened** 2026-01-06, 67 days later: Gerencia Sector Sanitario de Zaragoza 3, Material sanitario general diverso. [ted:4384-2026](https://ted.europa.eu/en/notice/-/detail/4384-2026)

Signals with no tender (false alarms): 2023-01-03 Nemzeti Kommunikációs Hivatal; 2023-10-13 Belváros-Lipótváros Budapest Főváros V. kerület Önkormányzat; 2024-12-04 АЕЦ КОЗЛОДУЙ ЕАД.
Tenders with no signal (misses): [ted:824626-2026](https://ted.europa.eu/en/notice/-/detail/824626-2026) 2026-11-27; [ted:824930-2026](https://ted.europa.eu/en/notice/-/detail/824930-2026) 2026-11-27; [ted:824943-2026](https://ted.europa.eu/en/notice/-/detail/824943-2026) 2026-11-27.

Corpus: 4,720,359 notices (2,120,847 calls), 2021-01-04 to 2026-11-27. Thresholds: lab/bench.py, top of file.
